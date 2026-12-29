# Buffer X Jan 2–4 local media verification — 2026-12-23

Scope: local files/manifests only. No posting, scheduling, or external access.

## Verdict

- **Jan 2 / Day 12:** image draft media verified locally: `social-assets/days2-14/day12.jpg`, 1080×1350, 138,988 bytes, sha256 `ee29bfbbd315afeaeb7b766d0c5d07d9c18f75f59809f03f061be3dd7c794259`. No audio.
- **Jan 3 / Day 13 X video:** the correct silent file is verified silent. `social-assets/days2-14/silent-backup/day13.mp4` is h264 1080×1350, 6.0s, **video stream only, no audio stream** (ffprobe), 1,653,591 bytes, sha256 `e9e2e559ad6e2cab71792f3ed4fa0dc6a279d5e82e7ca1687e532158f9c2a0df` — exactly matching `buffer-silent-slots-manifest.json`.
- **Jan 4 / Day 14:** image draft media verified locally: `social-assets/days2-14/day14.jpg`, 1080×1350, 139,096 bytes, sha256 `79097e373d2f828bfc86985aace4871a1a7725ce2051f2c5facf46dc59f51c64`. No audio. Do **not** use `day14.mp4` while audio is held: it has AAC audio, 5.2s.

## Critical distinction

Top-level `social-assets/days2-14/day13.mp4` is **not silent**: h264 1080×1350, 6.5s, plus AAC audio stream, 1,423,247 bytes, sha256 `6fbf55cbc3b4bd9f4043c4b9ba7040d7766d2420a7bc8e4754090da14ffaa889`.

Local verification proves the silent file exists and matches the manifest. It does **not** prove which file Buffer currently has attached to the X Jan 3 draft, because Buffer preview does not expose the audio track/file hash. Before scheduling X Jan 3, the browser lane must confirm/replace attachment with `silent-backup/day13.mp4` specifically, not top-level `day13.mp4`.

## Manifest alignment

- `buffer-silent-slots-manifest.json`: Day 13 Instagram/Facebook silent MP4 entries match the probed silent file hash/bytes; overflow note says X Day 13 draft was media-complete but silent-vs-audio version must be verified in Buffer before scheduling.
- `buffer-queue-days2-14.json`: Day 12 media `day12.jpg` image; Day 13 media listed as top-level `day13.mp4` video with `day13.jpg` poster; Day 14 media `day14.jpg` image. The queue JSON therefore does not by itself prove the X attachment is the silent-backup file.
- Captions: Day 12 “You own your card, your instance, your accounts. We host and manage. No lock-in.” Day 13 “Content without the grind: daily posts and short clips from your destinations and offers.” Day 14 “See it on your business first: free demo packet from your public info. Reply DEMO. swibe.techgnosis@gmail.com”.

## Safe scheduling inputs

| Date | X draft | Use this local media | Avoid |
|---|---|---|---|
| 2027-01-02 | Day 12 image | `social-assets/days2-14/day12.jpg` | — |
| 2027-01-03 | Day 13 video | `social-assets/days2-14/silent-backup/day13.mp4` | `social-assets/days2-14/day13.mp4` (AAC audio) |
| 2027-01-04 | Day 14 image | `social-assets/days2-14/day14.jpg` | `social-assets/days2-14/day14.mp4` (AAC audio) |
