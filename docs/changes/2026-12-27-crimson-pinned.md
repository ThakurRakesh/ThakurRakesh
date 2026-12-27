# 2026-12-27: Crimson theme and pinned projects only

## Change
- New crimson banner, divider and footer from `tools/gen_banner.py`: a sun behind mountain ridges with rising embers.
- `tools/gen_cards.py` now makes 21 crimson cards, for the pinned apps only. Cards of other apps are deleted.
- New cards: DevForge Studio, MasterDomains, QuantumShield API, GitHaven, HomeDrive, PDF Fillable, TV Launcher, SkyFire-ZeroDrop, Tunnel Dart Overdrive, Tunnel Dart: Iron Ambush.
- Renamed: OrbiQ Studio Player is now OrbiQ LiveTV Player. MyPanditG is now Kundali Companion Pro.
- Cards show "Private repo" or "Public repo". Only public repos have links, so visitors do not get 404 pages.
- Badges, stats, snake and 3D chart use crimson colours (`tools/crimson-3d.json`).
- Removed three stats images that no longer load (trophies, GitHub stats, top languages) and the profile summary card, which cannot use crimson.
- Added a live activity card (`tools/sync_stats.py`): contributions, commits and pull requests. The workflow refreshes it every 30 minutes. The optional read-only secret `PROFILE_TOKEN` lets it count private repos. Without it, commits and pull requests use `tools/stats.json`. Totals only, no private repo names.

## Flow
```mermaid
flowchart LR
  C[tools/gen_cards.py] --> P[assets/projects/*.svg] --> R[README.md]
  B[tools/gen_banner.py] --> A[banner, divider, footer] --> R
  J[tools/crimson-3d.json] --> W[profile-graphs.yml] --> O[output branch] --> R
```

## Impact
Profile page only. No code in other repos changed.
