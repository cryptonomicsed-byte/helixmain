# Cue / OmoKoda Disk Cleanup Safety Plan — 2026-12-23

Status: TEMPLATE awaiting numbers. No deletions, installs, or external actions authorized by this file.

## Scope correction (2026-12-23 12:24 EST)

- **Cue OpenBot** — coordinate with Bino agent. Disk space only for this check.
- **OmoKoda instance** — different agent group / different ecosystem. Coordinate only with the repos agent there, disk space only.
- **OpenBot HQ** — leave alone for this check. Contabo VPS, access already covered separately.
- Do not merge findings across instances. Report Cue and OmoKoda separately.

## Known numbers so far

### Cue (Bino shell, 2026-12-23 11:34 EST)

- Host: `vmi3441156`, 8 vCPU, 23 GiB RAM, 17 GiB available, cgroup cap ~18.1 GiB, full KVM VM (not sandbox).
- Disk: `/dev/sda1` 72G total, 62G used, **7.3G free, 90% used**.
- Inodes: **99% used**, ~4.7M total, ~41K free.
- Conclusion so far: Paperclip/Herdr are **not RAM-blocked** on Cue. Real constraint is disk + inodes.
- The earlier `cue-01` 7.6 GiB / 1.6 GiB available / disk 92% preflight does **not** describe this host.

### OmoKoda (awaiting repos agent)

- Host: _TBD_
- RAM total / available: _TBD_
- Disk total / used / free / %: _TBD_
- Inodes total / used / free / %: _TBD_
- Largest consumers: _TBD_
- Safe cleanup candidates: _TBD_
- Never-delete list for that ecosystem: _TBD_

### OpenBot HQ (for reference only, not in scope)

- Host: `vmi3841448.contaboserver.net`, 4 vCPU, 7.8 GiB RAM, 2.8 GiB available.
- Disk: 96G total, 46G used, 51G free, 48% used.
- No cleanup action from this plan.

## Why inodes matter here

Cue has 7.3G bytes free but only ~41K inodes free. A cleanup that frees large files but leaves millions of tiny files will not unblock installs that create many small files (node_modules, package caches, build artifacts, git objects). Both gates must pass:

- Bytes gate: enough free space for install + working headroom.
- Inode gate: enough free inodes for install + normal repo churn.

## Likely inode culprits to check first

Check counts, not just sizes. Typical many-small-files sources:

1. `node_modules/` trees across repos — often 50k–500k files per large repo.
2. Package manager caches: `~/.npm`, `~/.cache/pnpm`, `~/.local/share/pnpm/store`, yarn cache, `~/.cache/yarn`.
3. Python caches/venvs: `__pycache__/`, `.venv/`, `~/.cache/pip`, `~/.cache/uv`.
4. Build outputs: `.next/`, `dist/`, `build/`, `target/` (Rust), `.turbo/`, `.cache/` inside repos.
5. Git internals: `.git/objects/` loose objects, old worktrees, stale clones/backups of repos.
6. Logs: journal, app logs, OpenBot/agent logs, rotated logs not compressed/pruned.
7. Backups/snapshots: dated repo backups, `cue-20261222`-style backup trees, tarballs extracted twice.
8. Browser/tool caches: Playwright browsers, Chromium profiles, `~/.cache/ms-playwright`, puppeteer.
9. Container/image leftovers if present: unused images/layers, build cache.
10. Temp files: `/tmp`, agent scratch dirs, failed install leftovers.
11. Model/asset downloads duplicated across repos.
12. `lost+found`, core dumps, crash reports.

## Read-only verification commands

Run per instance, save output verbatim with timestamp. Read-only only until cleanup list is approved.

### Baseline

```bash
hostname; uname -a; nproc
free -h
df -h /
df -i /
uptime
```

### Largest directories by bytes

```bash
du -xhd1 / 2>/dev/null | sort -h
du -xhd2 ~ 2>/dev/null | sort -h | tail -50
du -xhd1 ~/.cache 2>/dev/null | sort -h | tail -30
```

### Largest directories by file/inode count

```bash
# Top dirs by file count under home (adjust path per instance)
find ~ -xdev -type d -print0 2>/dev/null | while IFS= read -r -d '' d; do
  c=$(find "$d" -maxdepth 1 -type f 2>/dev/null | wc -l)
  [ "$c" -gt 1000 ] && echo "$c $d"
done | sort -nr | head -50
```

Simpler targeted counts:

```bash
find ~ -xdev -type d -name node_modules -prune -print 2>/dev/null | head -100
find ~ -xdev -type d -name __pycache__ 2>/dev/null | wc -l
find ~ -xdev -type f -name '*.log' -size +10M 2>/dev/null | head -50
journalctl --disk-usage 2>/dev/null || true
du -sh ~/.npm ~/.cache/pnpm ~/.cache/pip ~/.cache/uv ~/.cache/ms-playwright 2>/dev/null
```

### Repo safety snapshot before any cleanup

```bash
# For each repo that might be touched:
git -C <repo> status --porcelain
git -C <repo> branch --show-current
git -C <repo> log -1 --oneline
git -C <repo> remote -v
```

Record dirty/untracked files. Cleanup must never be the reason uncommitted work disappears.

### Process / open-file check

```bash
ps aux --sort=-%mem | head -20
# Deleted-but-open files still holding space:
lsof +L1 2>/dev/null | head -50 || true
```

## Safe vs never-delete

### Generally safe candidates (still list sizes/counts first, approve, then delete)

- Package caches that can be re-downloaded: npm/pnpm/yarn/pip/uv caches.
- Playwright/puppeteer browser downloads not currently needed.
- `__pycache__/` and `.pyc` files.
- Build outputs that are reproducible from source: `.next/`, `dist/`, `build/`, `.turbo/` — only if repo is clean or output is gitignored and regenerable.
- Rotated/compressed old logs beyond retention, after confirming no incident investigation needs them.
- `/tmp` files older than agreed age, not owned by running processes.
- Core dumps / crash reports after noting date/size.
- Duplicate extracted archives where the original tarball is retained and verified.
- `node_modules/` in repos that are clean, have lockfiles committed, and are not actively running — reinstallable. Prefer keeping the active repo's modules.

### Never delete without explicit owner decision

- Any repo working tree with dirty/untracked changes.
- `.git/` directories, loose objects, stashes, worktrees with unmerged work.
- Backups that are the only copy of anything (`cue-20261222` backups, dated snapshots) until a verified second copy exists.
- Agent memory/state dirs, OpenBot data, session stores, databases (SQLite/Postgres files, WAL).
- `CARD.md`, `SID.md`, client-kit, brand/social assets, media originals.
- Credentials, vaults, `.env` files, keys — never print, never delete as “cleanup.”
- License files, including untracked ones under dispute (agent-voice MIT vs Private) — resolve wording, do not delete evidence.
- OmoKoda ecosystem data beyond what its repos agent explicitly lists as safe.
- Anything whose owner/purpose is unknown. Unknown = keep, list it, ask.

### Gray area — decide case by case

- Old repo clones that duplicate Cue/Contabo truth: archive list first, confirm canonical copy, then decide.
- Large media/video renders: keep masters, delete only verified duplicates/intermediates.
- Model weights: keep if re-download is slow/paid/rate-limited; delete duplicates.
- Docker images/volumes: list first; volumes are never “cache.”

## Cleanup procedure (when approved)

1. Capture baseline: `df -h /`, `df -i /`, top bytes, top inode counts, timestamp.
2. Produce candidate list: path, bytes, file count, category (cache/build/log/backup/unknown), regenerable yes/no, repo dirty yes/no.
3. Owner/agent approval per category. No blanket `rm -rf` sweeps.
4. Delete smallest-risk first: caches → pycache → old logs → build outputs → inactive node_modules.
5. Re-measure after each category: `df -h /` and `df -i /`. Stop if numbers do not move as expected; investigate deleted-but-open files or wrong filesystem.
6. Verify repos still open, agents still run, no service restart unless separately approved.
7. Record before/after numbers in this file with date/time and who approved.

## Paperclip / Herdr install gates after cleanup

Neither is installed. Verification verdicts (2026-12-23): Paperclip GO for bounded Cue pilot, NO-GO adoption/replacing OpenBot; Herdr GO for pinned no-plugin Cue pilot, NO-GO HQ/client until piloted.

Install only when **all** gates pass:

### Shared gates

- [ ] Cue disk free ≥ 15G after cleanup (target headroom, not bare minimum).
- [ ] Cue inodes free ≥ 500K, or inode use ≤ 85%.
- [ ] Baseline + candidate list + approval recorded above.
- [ ] No dirty repo work in paths to be touched.
- [ ] Rollback/removal plan written before install.

### Paperclip gates

- [ ] Reconcile exact Node requirement from verification packet/docs (packet said Node 24.11+; preflight noted Node v22.22.0 / Node 20+ — confirm before install).
- [ ] Confirm port 3100 still free.
- [ ] Confirm no existing `paperclipai` package/instance/process/systemd unit/Docker container; `~/.paperclip` etc. absent or intentionally reused.
- [ ] Bounded Cue pilot only; no OpenBot replacement; no direct HQ/Cue seat control claim until shim/bridge proven.
- [ ] Budget/approval governance configured before agents run under it.

### Herdr gates

- [ ] Pinned version, checksum verified, root-owned binary.
- [ ] Dedicated non-login `herdr-pilot` user; restricted config/socket dirs; hardened systemd unit.
- [ ] No plugins. No network listener. Access only via `sudo -u herdr-pilot`.
- [ ] Socket permissions reviewed (socket can read panes/send input/prompt agents/stop server).
- [ ] Owner sudo/approval for user/directories/unit.
- [ ] Cue pilot only; no HQ/client instances until piloted.

## Awaiting inputs

| Item | From | Status |
|---|---|---|
| Cue disk/inode recheck + top consumers | Bino (Cue) | Awaiting |
| OmoKoda disk/inode + top consumers | Repos agent (OmoKoda) | Awaiting |
| Safe candidate list with bytes + file counts | Bino / repos agent | Awaiting |
| Cleanup approval per category | Owner | Not requested yet |
| Paperclip Node version reconciliation | Verification packet/docs | Open |
| Herdr sudo/user/unit approval | Owner | Not requested yet |

## Result log

- 2026-12-23: Template created. No deletions, installs, or external actions.
- _Add before/after numbers here when cleanup is approved and run._
