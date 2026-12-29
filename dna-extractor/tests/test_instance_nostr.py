import json, sys, unittest
from datetime import datetime, timezone, timedelta
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent.parent))
import instance_qr as iq
import nostr_card as nc
import protocol as pr

HASH = "sha256:" + "a" * 64
HASH2 = "sha256:" + "b" * 64
SIGNER = pr.HmacSigner(b"demo-key-not-a-real-secret", kid="mock-1")
NOW = datetime(2026, 12, 25, tzinfo=timezone.utc)
PUBKEY = "c" * 64


def mint(**kw):
    args = dict(parent_card_id="vending-1", parent_record_hash=HASH,
                kind="purchase", grants=["receipt", "dispute"],
                resolver="https://cards.example.com/i/x", signer=SIGNER,
                record={"items_ref": "pos:ticket-42",
                        "rail_ref": "stripe:pi_mock"},
                instance_id="inst-1", issued_at=NOW, nonce="nonce-1")
    args.update(kw)
    return iq.mint_instance(**args)


class TestInstanceMintVerify(unittest.TestCase):
    def test_roundtrip_and_parent_chain(self):
        m = mint()
        self.assertTrue(m["payload"].startswith("INST1."))
        r = iq.verify_instance(m["payload"], SIGNER, grant="receipt",
                               expected_parent_card_id="vending-1",
                               expected_parent_record_hash=HASH,
                               record=m["record"], now=NOW)
        self.assertTrue(r["valid"], r["errors"])
        self.assertEqual(r["body"]["instance_hash"],
                         iq.instance_hash(HASH, "inst-1", m["record"]))

    def test_tamper_and_parent_mismatch(self):
        m = mint()
        head, body, sig = m["payload"].split(".")
        forged = json.loads(pr._b64d(body)); forged["grants"] = ["unlock"]
        bad = f"{head}.{pr._b64e(pr._canon(forged))}.{sig}"
        r = iq.verify_instance(bad, SIGNER, grant="unlock", now=NOW)
        self.assertIn("bad_signature", r["errors"])
        r = iq.verify_instance(m["payload"], SIGNER,
                               expected_parent_card_id="scooter-9",
                               expected_parent_record_hash=HASH2, now=NOW)
        self.assertTrue(any(e.startswith("parent_mismatch")
                            for e in r["errors"]))
        self.assertTrue(any(e.startswith("parent_hash_mismatch")
                            for e in r["errors"]))

    def test_record_tamper_hash_mismatch(self):
        m = mint()
        r = iq.verify_instance(m["payload"], SIGNER,
                               record={"items_ref": "pos:other"}, now=NOW)
        self.assertTrue(any(e.startswith("instance_hash_mismatch")
                            for e in r["errors"]))

    def test_expiry_mandatory_and_grant_capped(self):
        m = mint(grants=["unlock"], ttl_seconds=600)
        r = iq.verify_instance(m["payload"], SIGNER, grant="unlock",
                               now=NOW + timedelta(seconds=601))
        self.assertIn("instance_expired", r["errors"])
        with self.assertRaises(ValueError):
            mint(grants=["unlock"], ttl_seconds=7200)  # over 1h cap
        with self.assertRaises(ValueError):
            mint(ttl_seconds=0)
        with self.assertRaises(ValueError):
            mint(grants=["warranty", "unlock"])  # warranty read/claim only

    def test_money_and_personal_data_forbidden(self):
        for rec in ({"amount": 12.5}, {"card_number": "4242"},
                    {"buyer": {"email": "x@example.com"}},
                    {"note": "nsec1qqqqqqqqqqqqqqqqqqqqqqqqqqqqqq"}):
            with self.assertRaises(ValueError):
                mint(record=rec)

    def test_grant_not_held_and_session_binding(self):
        m = mint(session_binding="sess-abc")
        r = iq.verify_instance(m["payload"], SIGNER, grant="unlock",
                               session_binding="sess-abc", now=NOW)
        self.assertTrue(any(e.startswith("grant_not_held")
                            for e in r["errors"]))
        r = iq.verify_instance(m["payload"], SIGNER, grant="receipt",
                               session_binding="sess-other", now=NOW)
        self.assertTrue(any(e.startswith("session_binding_mismatch")
                            for e in r["errors"]))

    def test_prev_instance_chain(self):
        m1 = mint()
        m2 = mint(instance_id="inst-2", nonce="nonce-2",
                  prev_instance_hash=m1["body"]["instance_hash"])
        self.assertNotEqual(m1["body"]["instance_hash"],
                            m2["body"]["instance_hash"])
        r = iq.verify_instance(m2["payload"], SIGNER,
                               record=m2["record"], now=NOW)
        self.assertTrue(r["valid"], r["errors"])


class TestInstanceRegistry(unittest.TestCase):
    def test_one_time_unlock_burns_nonce(self):
        reg = iq.InstanceRegistry()
        m = reg.mint(parent_card_id="charger-1", parent_record_hash=HASH,
                     kind="rental", grants=["unlock", "return"],
                     resolver="https://cards.example.com/i/c1",
                     signer=SIGNER, instance_id="inst-c1",
                     issued_at=NOW, nonce="nonce-c1", ttl_seconds=900)
        first = reg.redeem(m["payload"], SIGNER, grant="unlock", now=NOW)
        self.assertTrue(first["redeemed"], first["errors"])
        self.assertTrue(first["nonce_burned"])
        replay = reg.redeem(m["payload"], SIGNER, grant="unlock", now=NOW)
        self.assertFalse(replay["redeemed"])
        self.assertIn("nonce_spent", replay["errors"])

    def test_reusable_receipt_and_state_chain(self):
        reg = iq.InstanceRegistry()
        m = reg.mint(parent_card_id="vending-1", parent_record_hash=HASH,
                     kind="purchase", grants=["receipt", "dispute"],
                     resolver="https://cards.example.com/i/v1",
                     signer=SIGNER, instance_id="inst-v1",
                     issued_at=NOW, nonce="nonce-v1")
        for _ in range(2):
            r = reg.redeem(m["payload"], SIGNER, grant="receipt", now=NOW)
            self.assertTrue(r["redeemed"], r["errors"])
            self.assertFalse(r["nonce_burned"])
        reg.append_state("inst-v1", "closed", at=NOW)
        self.assertTrue(reg.verify_state_log("inst-v1")["valid"])
        reg._state_log["inst-v1"][0]["state"] = "edited"
        self.assertFalse(reg.verify_state_log("inst-v1")["valid"])

    def test_revoked_and_unknown_instance(self):
        reg = iq.InstanceRegistry()
        m = mint()
        r = iq.verify_instance(m["payload"], SIGNER, registry=reg, now=NOW)
        self.assertTrue(any(e.startswith("unknown_instance")
                            for e in r["errors"]))
        reg.register(m)
        reg.revoke("inst-1")
        r = reg.redeem(m["payload"], SIGNER, grant="receipt", now=NOW)
        self.assertIn("instance_revoked", r["errors"])

    def test_parent_tombstone_kills_child_warranty_survives(self):
        chain = pr.changelog_append([], card_id="vending-1",
                                    entry_type="publish", version=1,
                                    record_hash=HASH, at=NOW)
        chain = pr.changelog_append(chain, card_id="vending-1",
                                    entry_type="tombstone", version=1,
                                    record_hash=HASH,
                                    reason="machine retired", at=NOW)
        r = iq.verify_instance(mint()["payload"], SIGNER, now=NOW,
                               changelog=chain)
        self.assertIn("parent_tombstoned", r["errors"])
        w = mint(grants=["warranty", "receipt"],
                 warranty_survives_tombstone=True)
        r = iq.verify_instance(w["payload"], SIGNER, grant="warranty",
                               now=NOW, changelog=chain)
        self.assertTrue(r["valid"], r["errors"])


class TestNostrPointer(unittest.TestCase):
    def pointer(self, **kw):
        args = dict(card_id="vending-1", record_hash=HASH,
                    resolver="https://cards.example.com/c/vending-1",
                    card_version=3, pubkey=PUBKEY,
                    relays=["wss://relay.example.com"],
                    created_at=int(NOW.timestamp()))
        args.update(kw)
        return nc.build_pointer(**args)

    def test_build_verify_unsigned_honest(self):
        ev = self.pointer()
        self.assertEqual(ev["kind"], 30078)
        self.assertIsNone(ev["sig"])
        self.assertTrue(ev["unsigned"])
        r = nc.verify_pointer(ev, expected_card_id="vending-1",
                              expected_record_hash=HASH,
                              expected_pubkey=PUBKEY, min_card_version=3,
                              allowed_resolver_hosts={"cards.example.com"})
        self.assertTrue(r["valid"], r["errors"])
        self.assertEqual(r["signature_status"], "unsigned")
        self.assertEqual(r["coordinate"],
                         f"30078:{PUBKEY}:vending-1")

    def test_no_pubkey_template(self):
        ev = self.pointer(pubkey=None)
        self.assertIsNone(ev["id"])
        self.assertTrue(nc.verify_pointer(ev)["valid"])

    def test_tamper_breaks_event_id_and_tags(self):
        ev = self.pointer()
        ev["content"] = ev["content"].replace(HASH, HASH2)
        r = nc.verify_pointer(ev, expected_record_hash=HASH)
        self.assertFalse(r["valid"])
        self.assertTrue(any(e.startswith("event_id_mismatch")
                            for e in r["errors"]))
        self.assertTrue(any(e.startswith("tag_content_mismatch")
                            for e in r["errors"]))

    def test_stale_and_wrong_owner(self):
        r = nc.verify_pointer(self.pointer(), min_card_version=4,
                              expected_pubkey="d" * 64)
        self.assertTrue(any(e.startswith("stale_pointer")
                            for e in r["errors"]))
        self.assertTrue(any(e.startswith("pubkey_mismatch")
                            for e in r["errors"]))

    def test_tombstone_reason_and_secret_rejection(self):
        with self.assertRaises(ValueError):
            self.pointer(pointer_type="tombstone")
        ev = self.pointer(pointer_type="tombstone",
                          reason="business closed")
        self.assertTrue(nc.verify_pointer(ev)["valid"])
        with self.assertRaises(ValueError):
            self.pointer(pubkey="nsec1qqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq")
        with self.assertRaises(ValueError):
            self.pointer(relays=["https://relay.example.com"])

    def test_naddr_roundtrip_and_checksum(self):
        s = nc.encode_naddr(card_id="vending-1", pubkey=PUBKEY,
                            relays=["wss://relay.example.com"])
        self.assertTrue(s.startswith("naddr1"))
        d = nc.decode_naddr(s)
        self.assertEqual(d, {"card_id": "vending-1",
                             "relays": ["wss://relay.example.com"],
                             "pubkey": PUBKEY, "kind": 30078})
        bad = s[:-1] + ("q" if s[-1] != "q" else "p")
        with self.assertRaises(ValueError):
            nc.decode_naddr(bad)


if __name__ == "__main__":
    unittest.main()
