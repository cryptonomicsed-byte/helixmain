# Disk Cleanup Approval Packet — 2026-12-23

Status: **APPROVAL REQUEST ONLY. No deletions have been made under this packet.**
Approval is per category. A category is not approved by approving another category.
Exact paths must be re-verified with the read-only commands below immediately before deletion; if a path, size, owner, or running-process state differs materially, stop and re-report instead of deleting.

## Current state from Bino checks, 2026-12-23

### Helixmain (formerly Cue)

- Hostname reported by Bino shell: `51e0c7edd107`
- RAM: 23 GiB total, 6.3 GiB used, 17 GiB free/available, swap 0
- Root `/`: 72G total, 57G used, **15G free, 80% used**
- Inodes: 1,868,096 total, **378,291 free, 80% used**
- OpenBot storage UI: 6.2GB used by OpenBot, 15.5GB free
- Largest reported: `/var/lib/openbot` 17G, `/workspace` 6.9G, `/opt/manus` 4.5G, Rust `target` 1.9G, journal 855M, Playwright 719M
- Inside `/var/lib/openbot`: provider-runtimes 4.5G, acp-registry 2.4G, npm `_cacache` 2.4G, Copilot package 2.2G, `openbot.db` 507M
- Safe candidates reported: **~7.7GiB**, plus optional journal vacuum reclaim ~655M

Note: this differs from the earlier 11:34 EST host check (7.3G free, 90%, inodes 99%). Treat the later Bino numbers as the approval baseline, but re-run `df` before any deletion and reconcile if the old numbers reappear.

### Techgnosis (formerly OmoKoda)

- Hostname reported by Bino shell: `046b262ac98b`
- RAM: 23GiB total, 6.6GiB used, 16GiB free, swap 0
- Root `/`: 71GB total, 66GB used, **5.3GB free, 93% used**
- Inodes: 1,868,096 total, **638,200 free, 68% used**
- OpenBot storage UI: 6.3GB used by OpenBot, 5.6GB free
- Largest visible: `/var/lib/openbot` ~19GB, `/usr` 9.1GB, `/opt` 7.2GB
- `/root` unreadable without root; about 10GB gap unexplained. Do not delete anything in `/root` under this packet.
- Safe candidates reported: **~4.1GB**

### NostLink HQ

Out of scope for this packet. No cleanup there.

## Universal pre-flight, both instances

Run and record verbatim before the first approved category, and after each category:

```bash
hostname; date -Is
df -h /
df -i /
free -h
journalctl --disk-usage 2>/dev/null || true
```

For every candidate path, before deletion:

```bash
# Replace CANDIDATE with the exact verified absolute path. No globs in approval.
CANDIDATE='/exact/path/from/du/output'
test -e "$CANDIDATE" && du -sh "$CANDIDATE"
find "$CANDIDATE" -xdev -type f 2>/dev/null | wc -l
# Confirm no running process is using it:
command -v lsof >/dev/null && lsof +D "$CANDIDATE" 2>/dev/null | head -50 || true
```

Stop conditions:

- Path is a symlink to somewhere unexpected.
- Path contains dirty git work, credentials, databases, agent state, or unknown files.
- A running agent/service has files open in the candidate.
- Size differs materially from the approved estimate.
- `df` baseline differs materially from the numbers above.

Deletion form, only after the exact path is verified and that category is approved:

```bash
# Example shape only; CANDIDATE must be the exact approved absolute path.
rm -rf -- "$CANDIDATE"
df -h /; df -i /
```

Never run a broad sweep such as `rm -rf /tmp/*`, `rm -rf ~/.cache`, or wildcard deletion across version directories without listing and approving the exact version paths first.

## Helixmain categories

### H1. npm cache `_cacache` — expected reclaim ~2.4G

- Reported location: npm `_cacache` under the OpenBot data area; exact absolute path to be confirmed by Bino with `du` output before approval is executed.
- Verify:

```bash
find /var/lib/openbot "$HOME" -xdev -type d -name _cacache 2>/dev/null | while read -r d; do du -sh "$d"; done
```

- Delete only the verified `_cacache` directory itself, not its parent.
- Risk: low. npm re-downloads packages; next installs are slower and need network.
- Rollback: none needed; cache regenerates. No source, lockfile, or `node_modules` is touched.
- Approval: [ ] Approve H1

### H2. Old Copilot package versions 1.0.124–1.0.128 — expected reclaim ~1.8G

- Reported: Copilot package total 2.2G; old versions 1.0.124 through 1.0.128 about 1.8G.
- Verify exact version directories and which version is current/active before deletion:

```bash
find /var/lib/openbot "$HOME" -xdev -type d \( -iname '*copilot*' -o -name '1.0.12*' \) 2>/dev/null | sort | while read -r d; do du -sh "$d"; done
ps aux | grep -i copilot | grep -v grep || true
```

- Delete only the exact old version directories listed in the verification output. Keep the current/active version.
- Risk: medium-low. If an agent is pinned to an old version, it may need reinstall or fail to start.
- Rollback: reinstall the removed Copilot version from its normal package source; record version numbers before deletion.
- Approval: [ ] Approve H2

### H3. Rust build output `target` — expected reclaim ~1.9G

- Reported: Rust `target` 1.9G. Exact repo path to be confirmed.
- Verify repo is clean or that `target` is gitignored build output:

```bash
find /workspace "$HOME" -xdev -type d -name target -prune 2>/dev/null | while read -r d; do du -sh "$d"; done
# For the repo containing the approved target:
git -C /exact/repo/path status --porcelain
git -C /exact/repo/path check-ignore -v target || true
```

- Delete only the verified `target` directory.
- Risk: low if source is intact. Next Rust build is a full rebuild and takes longer.
- Rollback: rebuild with Cargo. Do not delete `Cargo.lock`, source, or `.cargo` credentials/config.
- Approval: [ ] Approve H3

### H4. Stale temp database `/tmp/cue-db-1040.db` — expected reclaim ~503M

- Exact reported path: `/tmp/cue-db-1040.db`
- Verify age, size, and no open process:

```bash
ls -lh /tmp/cue-db-1040.db
stat /tmp/cue-db-1040.db
command -v lsof >/dev/null && lsof /tmp/cue-db-1040.db 2>/dev/null || true
```

- Safer execution: move to a dated quarantine name first, verify agents still run, then delete in a second approved step. Moving within `/tmp` does not reclaim space until final deletion.
- Risk: medium. If this is the only copy of a database snapshot, deletion is irreversible.
- Rollback: none after deletion. Quarantine step is the rollback protection.
- Approval: [ ] Approve H4 quarantine only  [ ] Approve H4 delete after quarantine check

### H5. pip cache — expected reclaim ~194M

- Verify:

```bash
du -sh ~/.cache/pip 2>/dev/null || true
python3 -m pip cache dir 2>/dev/null || true
python3 -m pip cache info 2>/dev/null || true
```

- Preferred delete form:

```bash
python3 -m pip cache purge
df -h /; df -i /
```

- Risk: low. Packages re-download.
- Rollback: cache regenerates.
- Approval: [ ] Approve H5

### H6. `/tmp` scratch — expected reclaim ~810M

- This is not approval for `/tmp/*`. Bino must list exact scratch paths, sizes, ages, and owners first:

```bash
du -xhd1 /tmp 2>/dev/null | sort -h | tail -50
find /tmp -maxdepth 1 -mindepth 1 -printf '%TY-%Tm-%Td %TH:%TM %s %p\n' 2>/dev/null | sort | head -100
```

- Delete only exact listed paths older than the agreed age and not open by a running process.
- Risk: medium. Scratch can contain the only copy of an agent artifact or a live socket/session file.
- Rollback: none after deletion; quarantine exact paths first if contents are uncertain.
- Approval: [ ] Approve H6 exact list to be attached before execution

### H7. Partial download — expected reclaim ~164M

- Exact path not yet named in the Bino report. Bino must identify it before execution:

```bash
find /tmp "$HOME" /workspace -xdev -type f \( -name '*.part' -o -name '*.partial' -o -name '*.crdownload' -o -name '*.download' \) -printf '%s %p\n' 2>/dev/null | sort -n | tail -50
```

- Risk: low if truly partial and no downloader is running.
- Rollback: restart the download.
- Approval: [ ] Approve H7 exact path to be attached before execution

### H8. Cargo/node caches — expected reclaim ~242M

- Verify exact cache paths; do not delete Cargo registry source needed for offline builds without noting it:

```bash
du -sh ~/.cargo/registry/cache ~/.cargo/git/db ~/.cache/node-gyp ~/.node-gyp 2>/dev/null || true
```

- Risk: low to medium. Offline Rust/node builds may need network after cache removal.
- Rollback: caches re-download on next build.
- Approval: [ ] Approve H8

### H9. Journal vacuum 855M to 200M — expected reclaim ~655M, root required

- Verify:

```bash
journalctl --disk-usage
```

- Command, only with root/sudo approval:

```bash
sudo journalctl --vacuum-size=200M
df -h /; df -i /
```

- Risk: low for operations, medium for forensics. Older logs are permanently removed.
- Rollback: none for vacuumed logs.
- Approval: [ ] Approve H9

### Helixmain expected result

- H1–H8: about **7.7GiB** reclaim if estimates hold, taking free space from ~15G to ~22–23G and use from 80% toward ~70%.
- H9 adds about **655M** more.
- Inode improvement must be measured, not assumed: record `df -i /` after each category. Cache and build-output deletions should help inodes, but the packet does not claim a specific inode count.

## Techgnosis categories

Techgnosis is the tightest disk: 5.3GB free, 93% used. Cleanup here has the most operational value, but `/root` is unreadable and excluded.

### T1. npm cache — expected reclaim ~1.4GB

- Verify exact `_cacache` path as in H1, on Techgnosis only.
- Risk: low. npm re-downloads; next installs slower and need network.
- Rollback: cache regenerates.
- Approval: [ ] Approve T1

### T2. Old Copilot versions — expected reclaim ~1.4GB

- Verify exact old version directories and current/active version as in H2, on Techgnosis only.
- Delete only exact old versions; keep current.
- Risk: medium-low. Pinned agents may need reinstall.
- Rollback: reinstall removed versions; record versions first.
- Approval: [ ] Approve T2

### T3. acp-registry duplicate versions — expected reclaim ~1.2GB

- Verify exact duplicate version paths and which version is current/active:

```bash
find /var/lib/openbot -xdev -maxdepth 4 -type d -iname '*acp*' 2>/dev/null | sort | while read -r d; do du -sh "$d"; done
ps aux | grep -i acp | grep -v grep || true
```

- Delete only exact duplicate/old version directories confirmed not active. Never delete the whole acp-registry.
- Risk: medium. Removing the wrong version can break agent provider/runtime startup.
- Rollback: reinstall/re-download the removed registry version; record exact versions and paths before deletion. Test one agent start after deletion before any further category.
- Approval: [ ] Approve T3

### T4. pip cache — expected reclaim ~86MB

- Verify and purge as in H5, on Techgnosis only.
- Risk: low.
- Rollback: cache regenerates.
- Approval: [ ] Approve T4

### T5. Journal — expected reclaim ~37MB

- Verify `journalctl --disk-usage` first. At 37MB this is optional and may not justify root action.
- If approved:

```bash
sudo journalctl --vacuum-size=50M
df -h /; df -i /
```

- Risk: low operationally; older logs permanently removed.
- Rollback: none for vacuumed logs.
- Approval: [ ] Approve T5

### Techgnosis expected result

- T1–T5: about **4.1GB** reclaim if estimates hold, taking free space from ~5.3GB to ~9.4GB and use from 93% toward ~87%.
- Still not roomy. The unreadable `/root` gap (~10GB) needs a separate root-approved read-only inventory before any further cleanup claim.
- Inodes are not the constraint here (68% used, 638,200 free); bytes are.

## Protected list — never delete under this packet

Both instances:

- Live OpenBot database and sidecars: `openbot.db`, `openbot.db-wal`, `openbot.db-shm`
- Provider runtimes and current provider accounts/keys: `provider-runtimes`, current `acp-registry` version, `provider-accounts`, `agent-api-keys`
- `.ssh`, credentials, vaults, `.env` files, tokens, keys of any kind
- Agent workspaces, Shared folders, agent memory/state, session stores
- Any repo working tree with dirty or untracked changes; all `.git` directories
- `CARD.md`, `SID.md`, client-kit, brand/social/media originals
- License files and license-decision records
- Backups that are the only copy of anything
- Playwright/Chromium browser installs (`ms-playwright`) and moonshine assets, unless a separate category is approved
- `/opt/OpenBot` application and staged update files
- `/workspace` and `/opt/manus` as whole trees; only exact approved subpaths such as a verified Rust `target`
- System directories: `/usr`, `/etc`, `/var/lib` as whole trees
- Techgnosis `/root` — unreadable, excluded entirely
- Anything whose owner or purpose is unknown. Unknown means keep, list, ask.

## Execution order if approved

1. Baseline `df -h /` and `df -i /` on the instance.
2. Lowest risk first: pip cache, npm cache, cargo/node caches.
3. Then old Copilot versions, Rust `target`, partial download.
4. Then acp-registry duplicates on Techgnosis, with an agent-start test after.
5. Quarantine-then-delete for `/tmp/cue-db-1040.db` and uncertain `/tmp` scratch.
6. Journal vacuum last, root approval separate.
7. After each category: `df -h /`, `df -i /`, confirm agents still respond, record actual reclaim vs estimate.
8. Stop immediately if reclaim does not match estimate, an agent fails, or a protected path appears in a candidate list.

## Approval summary

Reply with category codes, for example: `Approve H1 H5 T1 T4` or `Approve all except H4 H6 H9`.

| Code | Instance | Category | Expected reclaim | Risk |
|---|---|---|---:|---|
| H1 | Helixmain | npm `_cacache` | ~2.4G | Low |
| H2 | Helixmain | Old Copilot 1.0.124–128 | ~1.8G | Medium-low |
| H3 | Helixmain | Rust `target` | ~1.9G | Low |
| H4 | Helixmain | `/tmp/cue-db-1040.db` | ~503M | Medium |
| H5 | Helixmain | pip cache | ~194M | Low |
| H6 | Helixmain | `/tmp` scratch exact list | ~810M | Medium |
| H7 | Helixmain | Partial download exact path | ~164M | Low |
| H8 | Helixmain | Cargo/node caches | ~242M | Low-medium |
| H9 | Helixmain | Journal vacuum to 200M | ~655M | Low/medium |
| T1 | Techgnosis | npm cache | ~1.4GB | Low |
| T2 | Techgnosis | Old Copilot versions | ~1.4GB | Medium-low |
| T3 | Techgnosis | acp-registry duplicates | ~1.2GB | Medium |
| T4 | Techgnosis | pip cache | ~86MB | Low |
| T5 | Techgnosis | Journal vacuum | ~37MB | Low |

No deletions, installs, restarts, pushes, spending, outreach, or publishing are authorized by this packet itself. Execution requires explicit category approval plus the pre-flight verification above.
