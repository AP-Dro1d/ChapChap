# ChapChap Device & Feature Test Report

_Last updated: 2026-12-22 (bc5 build, English / Türkçe language support, working tree on `dev` after v1.0.0-dev.9)_

## Batch 3 additions (bc5 build — English / Türkçe language support)

- Patch bundle: `patches-1.0.0-dev.9.mpp` — 2,561,477 bytes — SHA-256 `a29423e4f2357097f9fb63c9e1557752fe9de2bc280c1f0878f91906d59e64f4` — `MorpheSig1` signature matches `morphe-signing.pub`.
- Patched APK: `Snapchat-14.37.0.56-ChapChap-bc5.apk` — 276,977,219 bytes — SHA-256 `56b942be64fb4295fd62d58fdca7a1dfd14ca1f03129203c1064cb935f7e91cb`; **61 applied patches, 0 failed**.
- **1 new selectable feature patch:** **Panel language** (`panel_language`, choice `English` / `Türkçe`, default English) → bundle now **439 patches / 418 options** (418 feature patches = 404 boolean + 14 choice + 21 core/module patches; 419 live FeatureRegistry entries incl. synthetic stealth).
- Implementation:
  - `Loc.java` runtime translator + generated `TrStrings.java` (**4,259 English→Turkish entries**, 53 packed chunks, generated from `tr_cache.json` + curated overrides by `generate_tr_dict.py`; not editable by hand).
  - Language is stored in `Prefs.APP_LANGUAGE` (`app_language`: 0 English, 1 Turkish); it is excluded from Pause-all suspension and survives `resetTweaks`, backup/import and app restarts.
  - Selectors: dedicated **Dil / Language** row directly on the hub, Quick Jump (`Language`), System & diagnostics row, and the standalone **Panel language** feature patch under Themes & Look. Switching re-renders the panel immediately.
  - All 65 UI Java files route dialog titles, messages, hints, buttons, toasts, text views and content descriptions through `Loc.t`/`Loc.arr`; `BC.text`/`BC.badge` translate centrally; settings search and Quick Jump search match both English and Turkish; ValdiHost pages and injected native chat-menu labels (`Yama menüsü`, `Sahte Konum`, `Mesaj kasası`, `Otomatik Snap Serisi`) follow the same setting.
  - **Entire-app translation:** `Loc.syncAppLocale()` runs on process init and on every `app_language` change. On Android 13+ (device API 37) it calls framework `android.app.LocaleManager.setApplicationLocales(LocaleList.forLanguageTags("tr"|"en"))`; Snapchat itself then renders its complete native UI from its bundled `split_config.tr` / `split_config.en` resources (chat list, camera home, menus, settings, action sheets, permission prompts, etc.). The app-side call worked without a manifest `localeConfig`: logcat `ChapChapLocale: Per-app locale set to tr (was en)` / `set to en (was tr)` and `cmd locale get-app-locales com.snapchat.android` reported `[tr]` / `[en]`. Pre-Android-13 devices fall back to process default locale + application `Resources.updateConfiguration`.
  - Native chat-sheet detection in `Hooks.onChatOptionsSheetBuilt` and `ChatMenuInjector` now recognises both English and official Turkish option labels (`Yeni Sohbet`, `Yeni Grup`, `Yeni Sesli Not`, `Sohbetleri Yönet`, `Yeni Kısayol`, `Arkadaşlıkları Yönet`), so injected rows stay present in both locales. `SnapStrings.java` carries 238 official Snapchat EN→TR labels extracted from `split_config.tr` (`aapt2 dump resources`), used by `HiderRules.matches()` for alternate localized label/prefix matching and by `UpsellHider` chip hiders (`New Reactions`/`Yeni Tepkiler`, `Unreplied`/`Yanıtlanmayan`, `Calls`/`Aramalar`, `Best Friends`/`Kankalar`, `Streaks`/`Seriler`, `New`/`Yeni`, `Games`/`Oyunlar`, `Groups`/`Gruplar`, `Near me`/`Yakınımda`, etc.).
- Live device results on the final bc5 APK (SM-S948B, Snapchat 14.37.0.56, Android 17/API 37):
  - **Hub (Turkish):** `ChapChap`, `Git`, `Ön ayarlar`, `40 / 405 etkin`, `Tüm Yamalar`, `Tümünü duraklat`, account row `2 hesap · manuel giriş kasası`, dedicated `Dil / Arayüz dili · Türkçe` row, `Kısayollar` with Turkish shortcut titles and summaries (`Seri Hatırlatıcıları · 0 hatırlatıcı`, `Temalar ve Görünüm · Koyu`, `Otomatik Snap · Her 12 saatte bir`, `Kamera Kalitesi · Standart kalite`, `Hızlı Ön Ayarlar · 12 ön ayar`, `Her şeyi kaldır · 0 kontrol gizli`, `Gizlilik Kontrolleri · 2 / 34 etkin`); lower hub sections `Sabitlenen favoriler`, `Araçlar ve arşivler`, `Sistem ve tanılama` all Turkish.
  - **Language picker:** dialog title `Dil`, options `English` and `Türkçe`, `İptal`; selecting English re-renders the hub in English instantly (`Language / Interface language · English`), selecting Türkçe switches back; choice **persists after force-stop + relaunch** (verified after cold start).
  - **Features screen:** `Özellikler`, `Ara`, `40/405 etkin`, filter chips `Tümü / Açık / Kapalı`, `Düzenle`, `Kategoriler`, `Tümünü genişlet`, `Tümünü daralt`; all 8 categories translated with counts (`Mesajlar 9 / 46 etkin`, `Gizlilik ve Hayalet 2 / 34 etkin`, `Akış ve Arayüz 6 / 279 etkin`, `Medya ve Kasa 6 / 13 etkin`, `Temalar ve Görünüm 9 / 15 etkin`, `Otomatik ve Puan 6 / 13 etkin`, `Sahte Konum 1 / 2 etkin`).
  - **Feature detail (Raw data inspector):** `Ham veri denetçisi`, `Geliştirici`, `Etkin`, `v3.36.0`, Turkish feature description + scope line, `Bu özellik`, `Sıfırla: Ham veri denetçisi`; Raw data inspector dialog title/buttons (`Kapat`, `JSON'u kopyala`) and JSON `note` translated (JSON keys stay technical English).
  - **Presets:** `Ön ayarlar`, `Snapchat odaklı ön ayarlar`, `12 yerleşik · 0 özel · 40 / 405 etkin`, Turkish intro, visible titles and descriptions (`Temeller`, `Temiz Sohbet`, `Okuyucu Konforu`, `AMOLED Gece`, `Azaltılmış Hareket`, `Kompakt Düzen`, `Kamera Kalitesi`); preview dialog shows `Değişiklikler (3):`, `Değişmeyen: 1 ayar zaten hedefte.`, `Uygula` / `İptal`.
  - **Extensions & Styling / About:** style rows and subtitles translated (`Uzantılar ve Görünüm`, `Diğer görünüm`, `Sıvı cam gezinme çubuğu`, `Performans modu`, `Özel uygulama içi markalama`, `Panel duvar kağıdı`, `Tema JSON`); About body, `Kancalar`/manifest-defaults line and the full GPL credits paragraph are Turkish.
  - **Tools:** `Araçlar ve Arşivler`, `Kasa ve günlükler`, `Mesaj kasası`, `Sohbet metnini dışa aktar`, `HTML transkriptini dışa aktar`, `Tersine görsel arama`, `Yerel sohbet göndereni`, `SnapVault tarayıcısı`, `Bağlantı Kasası`, `Otomasyon ve arka plan`; link shortener dialog title/description/hint/buttons (`Bağlantıyı kısalt`, `İptal`, `Devam et`) verified.
  - **Entire Snapchat app (native Turkish):** with Türkçe selected, Snapchat's own UI is Turkish — camera home shows `Yapay Zeka`, `Anılar`; chat list/tabs show `Sohbet`, `Oyunlar`, `Yakınımdakiler`; the Chat ⋮ options sheet shows native `Yeni Sohbet`, `Yeni Grup`, `Yeni Sesli Not`, `My AI ile Yeni Grup`, `Yeni Kısayol`, `Sohbetleri Yönet`, `Arkadaşlıkları Yönet`, `Kanka Emojilerini Özelleştir`, `Tamamlandı` alongside injected `Yama menüsü`, `Sahte Konum`, `Mesaj kasası`, `Otomatik Snap Serisi`. After switching from Turkish to English via the hub picker, the same sheet becomes native `New Chat`, `New Group`, `New Voice Note`, `New Group With My AI`, `New Shortcut`, `Manage Chats`, `Manage Friendships`, `Customize Best Friend Emojis`, `Done` with injected `Patch menu`, `Fake Traveler`, `Message vault`, `Auto Snap Streak`; switching back restores Turkish across both native and injected rows. Per-app locale was `[tr]` finally.
  - **Native screens verified via OS state and OCR:** `cmd locale get-app-locales com.snapchat.android` → `[en]` / `[tr]`; logcat `ChapChapLocale: Per-app locale set to en (was tr)` and `set to tr (was en)`; language selection also persisted across cold restarts.
  - **All 26 in-app self-test suites re-run on the final bc5 build (English UI):** every suite internal `failed=0`, 154 `PASS` assertion lines, same 5 OCR O-vs-0 summary misreads as earlier batches.
- Batch 3 raw evidence: `bc5_language_results.json` (10/10 final checks), `bc5_selftests_results.json`, `hub_tr2.png`, `hub_tr2_crop.png`, `tr_native.png`, `patch_bc5.log`, `patch-result-bc5.json` (research workspace).

## Batch 2 additions (bc4 build, retained below)

- Patch bundle: `patches-1.0.0-dev.8.mpp` — 2,463,409 bytes — SHA-256 `ef5606c6db84cacdeb5e6f8d19121cfe93393d5e76f8ea709cf995f3194a125a` — `MorpheSig1` signature matches `morphe-signing.pub`.
- Patched APK: `Snapchat-14.37.0.56-ChapChap-bc4.apk` — 276,862,531 bytes — SHA-256 `8692f404547cc3cf2f99378905bbacc032d816ba23a38c8bfd226444f9886d85`; **60 applied patches, 0 failed** (45 manifest option defaults verified by Raw data inspector).
- **4 new selectable feature patches:** Link shortener, HTML transcript export, Reverse image search, Raw data inspector → bundle now **438 patches / 417 options** (417 feature patches + 21 core modules; 404 boolean + 13 choice feature patches).
- Live device results on bc4:
  - **Raw data inspector** — opens copyable redacted JSON (`panel_version`, `snapchat`, `active_toggles`, `registry_entries: 418` incl. stealth, `manifest_patch_defaults: 45`, `manifest_opt_metadata`, `recent_vault_rows`); log `ChapChapRawData: Raw data inspector opened json_bytes=2935`.
  - **HTML transcript export** — Tools row + export creates `chapchap-transcript-20261222-021244.html` (736,576 bytes) with valid `<!doctype html>`; log `ChapChapExporter: Exported ... -> ...html`.
  - **Link shortener** — opt-in feature enabled in Features; consent dialog showed “Send URL to shortener?”; confirmed `is.gd`; live request logged `Request provider=is.gd host=example.com` → `Shortened provider=is.gd result=https://is.gd/jGamH3` and “Short link ready” dialog.
  - **Reverse image search** — opt-in feature enabled; dialog accepts image URL; provider list shows Google Lens, TinEye, SauceNAO, Yandex; tapping TinEye logged `ChapChapReverseImage: Opened provider=1 target_host=tineye.com` and opened Chrome/TinEye.
  - **Preserved live behaviour:** Hub opens with 38 of 405 counted toggles active after upgrade over bc3 data; no fatal crashes or ANRs during the run.
  - **Re-ran all 26 in-app self-test suites on bc4:** all internal `failed=0` (154 `PASS` assertion lines; same 5 OCR letter-O summary misreads as batch 1).
- Batch 2 raw evidence: `bc4_batch2_results.json`, `patch_bc4.log`, `patch-result-bc4.json`, `bc4_selftests_results.json` (research workspace).

## Batch 1 (bc3 build, retained below)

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

## Static wiring audit (418 feature patches)

- 439 patches total = 418 feature patches + 21 core/module patches; 418 options (one per feature patch).
- FeatureRegistry: 160 toggles + 14 choices + 244 HiderRules rules + synthetic stealth entry (419 live entries). All 174 toggle/choice keys have runtime references outside the UI registry/Prefs/panel; the 244 label rules run through `HiderRules.matches()` from `UpsellHider.matches()`.
- `PatchManagedPrefs` lists 404 patch-managed boolean keys. Unselected managed toggles default off; selected feature patches write manifest defaults; saved SharedPreferences values always override both.
- Fixed during this pass: `anim_toggle_bounce` now drives the ToggleView scale bounce (skipped in reduce-motion/performance mode); `developer_mode` gates the offline password/wordlist audits; `conversation_toolbox` gates its Tools row; dynamic Snapchat version in About and DiagnosticsReport.

## Known gaps / honest limits

- **14.37-only gaps:** Auto Snap Streak injection into the 14.37 Valdi friend/group long-press sheet is not ported; COF Override and Old Bitmoji Selfie remain 14.33-only; native row-binder decoration for deleted messages is partial (constructor caching, inline presentation and self-tests work).
- **Preview/guard scope:** Reaction confirm, sticker confirm, friend-action guard, group-leave guard and voice-note cancel guard have self-tested state machines/config dialogs; native confirmation interception is not wired for all stock paths.
- **Panel-scoped appearance:** UI font, icon packs, animation speed, panel wallpaper, branding and performance mode style ChapChap's panel/dialog; they do not replace every Snapchat surface globally.
- **Turkish translation scope:** Snapchat's own native UI is translated on Android 13+ by switching the app's per-app locale to Snapchat's bundled official Turkish resources via `LocaleManager`, so native screens are fully Turkish; Android <13 uses a best-effort process/Resources locale fallback that was not device-tested. Snapchat system-following UI that has no Turkish translation, plus third-party brand names, user content and technical identifiers, stay as provided by Snapchat. ChapChap's own 4,259 EN→TR entries are machine-assisted with curated overrides for hub, categories, buttons, feature titles and verified screens; some long dynamic/technical strings (config examples, SQL/diagnostic error text, self-test summaries, log-like statuses) intentionally stay English. Native label-hiding and chip-hiding recognise official Turkish labels from `SnapStrings.java` (238 labels), but rules whose English label has no official Turkish match fall back to the curated dictionary, and `RemoveAnythingEditor` screen auto-detection plus `UpsellHider`'s structural/regex upsell filters remain keyed to English labels, so those heuristics can be less accurate in Turkish mode. Valdi host pages and the Settings-section injector are translated in code but were not separately opened on device in this pass.
- **Network-dependent features:** Fake Traveler map tiles/routes, Auto Spotlight downloads and translation endpoints require connectivity when used; all other new UI/QoL features in this pass are fully offline.
- **Not device-tested in this pass:** live voice calls, real DM sends, screenshare capture prompts, and long-duration background scheduling. Those remain manual-only checks.
- **Inventory provenance:** The 409-entry baseline still retains its original AUDIT/PREVIEW/REVIEW/MAP/PROTECT provenance in `registry-baseline.json` / `REGISTRY_COVERAGE.md`; some entries are inventory-only by design. See `BETTERCORD_PORT.md` for the Bettercord-to-ChapChap mapping and remaining non-applicable Discord-only features.
