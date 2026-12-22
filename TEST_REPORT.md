# ChapChap Device & Feature Test Report

_Last updated: 2026-12-22 (bc3 build, working tree on `dev` after v1.0.0-dev.7)_

Test device: Samsung SM-S948B (Android 17/API 37) · Snapchat `com.snapchat.android` `14.37.0.56` (versionCode `335872`) · installed over existing app data with the same Morphe keystore signature.

## Build under test

- Patch bundle: `patches-1.0.0-dev.7.mpp` — 2,457,907 bytes — SHA-256 `030897619660e796c955fcae6160fa95b84b4339cb4926dc77f15d853130c1d5` — embedded `MorpheSig1` signature matches `morphe-signing.pub`.
- Patched APK: `Snapchat-14.37.0.56-ChapChap-bc3.apk` — 276,846,147 bytes — SHA-256 `3b19c10d6f9ca7a889dd78df3c719437635323f8d7f6c0dab73296e0f72a4554`.
- Patching result: `success=true`, **58 applied patches, 0 failed** (all default-on structural + feature patches; default-off patches remain opt-in). Patching time 19.4s.
- Manifest verification: 43 `fr.josselinonduty.snapchat.opt.*` meta-data defaults are written into the patched APK matching the 43 selected feature patches with defaults. `crash_safe_mode=true`, `disable_ads=true`, `keep_deleted_msgs=true`, `bc_panel_wallpaper=0` are present; opt-in patches such as `performance_mode`, `bc_inapp_branding` and the 244 label-hide rules are absent until selected.
- Option-selection control test: rebuilding with `-d "Crash-loop safe mode" -d "Panel wallpaper"` applied 56 patches (58 → 56) and produced 41 opt defaults (43 → 41), with both keys absent and `disable_ads` still present. Separate feature patches therefore control both manifest defaults and effective defaults.

## Automated in-app self-tests

All **26 self-test suites** completed with internal `failed=0` (154 individual `PASS` assertion lines captured in OCR across message vault/deleted renderer, composer/drafts, translators, quick replies/macros, quiet hours, link tools, friend extras, streaks, vault audio player, final extras, chat extras, wide chat, chat jump, call tools, call guard, unread inbox, audience check, photo draft recovery, camera presets, icon pack, image editor, chat feed tools, recipient review, vault tools, attachment tools, diagnostics, and message tools).

> Note: the OCR result parser flagged five suites (`link tools`, `call tools`, `image editor`, `vault tools`, `attachment tools`) as `failed=5` because the dialog rendered `failed=0` and OCR read the zero as capital `O` (`failed-O`). Every individual assertion line in those five dialogs is `PASS` and the summary is `failed=0`.

Raw evidence: `bc3_selftests_results.json`, `bc3_selftests_run.log` (research workspace).

## Live Bettercord-inspired feature tests (bc3)

| Test | Result | Evidence |
|---|---|---|
| Welcome onboarding card | PASS | Visible on first hub open with `Welcome to ChapChap`; dismissed from hub; reappears via Tools → Show welcome card again.
| Style screen & Quick Jump | PASS | Jump search opens Extensions & Styling with appearance, branding, wallpaper and performance rows.
| Panel wallpaper (Aurora) | PASS | Detail shows Off/Aurora/Midnight/Ember/Ocean/Sunset; selecting Aurora logs `Applied panel wallpaper style=1 light=false`; cards render translucent; reset to Off.
| Performance mode | PASS | Detail toggle logs `Performance mode active: wallpaper bypassed, panel blur and motion skipped`; card/wallpaper bypass verified; reset off.
| Custom in-app branding | PASS | Dialog saves custom title/subtitle; hub header shows `ChapChapTest` + `BetterUI` (OCR read final UI glyph as `Ul`); log `Saved custom branding title=...`; Reset restores default `ChapChap`.
| Troubleshooting report | PASS | Dialog shows dynamic `Snapchat 14.37.0.56 (335872)`, `Manifest patch defaults loaded: 43`, registry entries, hooks and memory report; replaces previous hard-coded 14.33.1.0 string.
| Chat transcript export | PASS | Export writes `chapchap-transcript-20261222-014359.txt` (376,363 bytes) under `Android/data/com.snapchat.android/files/ChatExports/`; log `ChapChapExporter: Exported ... rows -> ...`.
| Crash-loop safe mode | PASS | Three starts within 45 s without surviving 15 s log `ChapChapSafeMode: Crash-loop detected (3 starts within 45s): paused optional effects`; hub shows paused banner; Resume restores normal state.
| Branding reset | PASS | Log `ChapChapBranding: Reset to default hub branding`; title returns to `ChapChap`.

Raw evidence: `bc2_new_features_results.json`, `bc2_wallpaper.png`, `patch_bc3.log`, `patch-result-bc3.json`, `opt_test_manifest.txt` (research workspace).

## Earlier live tests on the same 14.37 codebase (dev234, carried forward)

The dev234 verification run on `14.37.0.56` covered the legacy menu and hooks that bc3 keeps unchanged: 19/19 live navigation/glass checks, tab hide/restore, account backup, SnapVault on-demand save, Device Spoofer, Snapchat+ state spoof, Fake Snapscore, Settings V3 footer, privacy/extra toggles, Auto Spotlight content filter and live posting, Valdi Location Spoofer rail button and teleport/reset, and glass tab switcher ON/OFF. New code paths added in bc3 were re-tested live as listed above. Full old report: `snapchat-research/dev234_verification_summary.md`.

## Static wiring audit (413 feature patches)

- 434 patches total = 413 feature patches + 21 core/module patches; 413 options (one per feature patch).
- FeatureRegistry: 157 toggles + 12 choices + 244 HiderRules rules = 413 features. All 169 toggle/choice keys have runtime references outside the UI registry/Prefs/panel; the 244 label rules run through `HiderRules.matches()` from `UpsellHider.matches()`.
- `PatchManagedPrefs` lists 400 patch-managed boolean keys. Unselected managed toggles default off; selected feature patches write manifest defaults; saved SharedPreferences values always override both.
- Fixed during this pass: `anim_toggle_bounce` now drives the ToggleView scale bounce (skipped in reduce-motion/performance mode); `developer_mode` gates the offline password/wordlist audits; `conversation_toolbox` gates its Tools row; dynamic Snapchat version in About and DiagnosticsReport.

## Known gaps / honest limits

- **14.37-only gaps:** Auto Snap Streak injection into the 14.37 Valdi friend/group long-press sheet is not ported; COF Override and Old Bitmoji Selfie remain 14.33-only; native row-binder decoration for deleted messages is partial (constructor caching, inline presentation and self-tests work).
- **Preview/guard scope:** Reaction confirm, sticker confirm, friend-action guard, group-leave guard and voice-note cancel guard have self-tested state machines/config dialogs; native confirmation interception is not wired for all stock paths.
- **Panel-scoped appearance:** UI font, icon packs, animation speed, panel wallpaper, branding and performance mode style ChapChap's panel/dialog; they do not replace every Snapchat surface globally.
- **Network-dependent features:** Fake Traveler map tiles/routes, Auto Spotlight downloads and translation endpoints require connectivity when used; all other new UI/QoL features in this pass are fully offline.
- **Not device-tested in this pass:** live voice calls, real DM sends, screenshare capture prompts, and long-duration background scheduling. Those remain manual-only checks.
- **Inventory provenance:** The 409-entry baseline still retains its original AUDIT/PREVIEW/REVIEW/MAP/PROTECT provenance in `registry-baseline.json` / `REGISTRY_COVERAGE.md`; some entries are inventory-only by design. See `BETTERCORD_PORT.md` for the Bettercord-to-ChapChap mapping and remaining non-applicable Discord-only features.
