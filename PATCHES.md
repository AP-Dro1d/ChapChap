# Patches

> Generated from `patches-list.json` — **v1.1.0-dev.2** (`dev`) · **47 patches** · **436 options** across **1 app** · back to [README](README.md)

---

## Snapchat (com.snapchat.android)

**Supported versions:** `14.37.0.56` `14.33.1.0`

| Patch | Description | Options (436) |
|---|---|---|
| **Allow screen recording** | Lustx port: clears SurfaceView.setSecure so Snapchat surfaces can be captured by screen recorders. |  |
| **Allow screenshots** | Lustx port: clears FLAG_SECURE from Window.addFlags/setFlags calls so Snapchat windows allow screenshots. |  |
| **Allow text selection** | Lustx port: forces setTextIsSelectable/setLongClickable true so more text can be selected and copied. |  |
| **Auto &amp; Score pack** | Consolidated Auto &amp; Score options (13). Native sender, schedule, fake score. Each option sets one feature default; the in-app hub keeps per-feature switches. | • Fake Snapscore<br>• Account switcher / backup<br>• Scheduled native sender<br>• Auto Spotlight<br>• Auto-sender jitter<br>• Auto-sender retry<br>• Auto-sender numbering<br>• Auto-sender uppercase<br>• Fake Snapstreak<br>• Snapchat+ badge spoof<br>• Snapchat+ state spoof (client)<br>• Unlock Snapchat+ features<br>• First-run battery prompt |
| **Bypass screenshot detection** | Lustx port: blocks MediaStore ContentObserver and FileObserver screenshot detection callbacks. | • Block MediaStore observers<br>• Block file observers |
| **ChapChap Valdi host routing** | Adds the compiled ChapChap Valdi module asset for in-host Valdi subscreen navigation |  |
| **ChapChap branding** | Replaces Snapchat launcher icon with the ChapChap yellow ghost icon and injects login branding assets |  |
| **Deleted messages** | Keeps deleted/erased chat messages: hooks both com.snapchat.client.messaging.Message constructors so original MessageContent/MessageMetadata are cached and restored when Snapchat builds the deleted placeholder (text bubbles get a [deleted] marker), and logs messages locally for the Message vault viewer. Runtime switch: Tools → Keep deleted messages. |  |
| **Developer pack** | Consolidated Developer options (3). Dev mode, config JSON, diagnostics. Each option sets one feature default; the in-app hub keeps per-feature switches. | • Developer mode<br>• Debug view inspector<br>• Raw data inspector |
| **Disable SSL pinning** | Disables Snapchat's certificate pinning so a user-installed proxy CA (mitmproxy, Burp, HTTP Toolkit) can decrypt traffic: native Cronet gets no CertPins and the built-in 'disable SSL cert validation for testing' flag, OkHttp CertificatePinner.check becomes a no-op, and network_security_config trusts user certificates in base-config. |  |
| **Disable ads** | Blocks Stories/Spotlight/Chat feed ad insertion and removes the advertising ID permissions (runtime switch: SnapTweaks → Home → Remove ads). Also hosts the Blizzard upload short-circuit, which is driven by its own 'Block analytics uploads' switch. |  |
| **Disable location** | Removes location permissions and reports no usable location provider. Conflicts with Fake Traveler — leave off to use the map or location spoofer. |  |
| **Extra features** | Extra runtime-gated tweaks: disable Custom Tabs, GMS dialogs, Memories Snap feed, Telecom registration, forced keyboard, replay-in-feed and forced volume controls; hide active music; Meo passcode bypass; video length bypass; infinite story boost; no friend score delay; block outgoing sends. |  |
| **Fake Snapscore** | hollowify port: visually replaces the Snapscore number shown on your own profile and in the 'Your Snapscore' pill dialog with a custom value (Tools → Snapscore → Fake Snapscore). Display-only and local to this device: your real Snapscore is stored server-side and is not changed, other people still see your real score. Runtime switch: Fake Snapscore. |  |
| **Fake Traveler** | Non-root mock GPS with a Snap Map globe button (Teleport, Routes, Schedules, Instant reset), place/coordinate search, saved places, OSRM road routes, accuracy control and auto-resume after reboot. Adds ACCESS_MOCK_LOCATION; select Snapchat (or Snapchat Clone) under Developer options â†’ Select mock location app, then open SnapTweaks â†’ Travel. Conflicts with Disable location. |  |
| **Fake Traveler pack** | Consolidated Fake Traveler options (2). Mock GPS and auto-resume. Each option sets one feature default; the in-app hub keeps per-feature switches. | • Resume fake location<br>• Location spoofer |
| **Feed &amp; UI pack** | Consolidated Feed &amp; UI options (36). Ads, upsells, tabs, filter chips. Each option sets one feature default; the in-app hub keeps per-feature switches. | • Remove ads<br>• Hide premium upsells<br>• Hide AI features<br>• Hide My AI row<br>• Hide Team Snapchat row<br>• Hide Stories tab<br>• Hide Spotlight tab<br>• Hide Map tab<br>• Clean clipboard links<br>• Link shortener<br>• Hide AI chat rows only<br>• Hide sponsored rows only<br>• Hide upsell rows only<br>• Block chat ad request only<br>• Hide New Reactions<br>• Hide Near me chip<br>• Hide Unreplied chip<br>• Hide Calls chip<br>• Hide Best Friends chip<br>• Hide Streaks chip<br>• Hide New chip<br>• Hide Games chip<br>• Hide Groups chip<br>• Hide My AI chip<br>• Disable Memories Snap feed<br>• Default volume controls<br>• Infinite story boost<br>• No friend score delay<br>• Disable confirmation dialogs<br>• Refresh friend suggestions<br>• Hide friends from chat feed<br>• Hide extra Snapchat UI buttons<br>• Hide call buttons<br>• Old Bitmoji selfie<br>• Spotlight comment usernames<br>• COF Override (config booleans) |
| **Force refresh rate** | Lustx port: rewrites Snapchat's Surface.setFrameRate requests to a chosen 60/90/120 Hz target. | • Target refresh rate<br>• Patch Surface.setFrameRate() |
| **GMS support** | Keeps Google Play services intact and adds the com.google.android.gms package query (Android 11+ visibility). Works together with the signature spoof for GMS-backed login and APIs. |  |
| **Hide UI labels — Badges &amp; status** | Consolidated UI label visibility rules (31 options). Turn on only labels this group may hide; options default off. | • Hide AI Lens button<br>• Hide Memories label<br>• Hide Camera tab label<br>• Hide Chat tab label<br>• Hide Stories tab label<br>• Hide Spotlight tab label<br>• Hide Map tab label<br>• Hide Add Friends buttons<br>• Hide Quick Add labels<br>• Hide Find Friends labels<br>• Hide Invite Friends labels<br>• Hide Search labels<br>• Hide Notifications label<br>• Hide Settings labels<br>• Hide Privacy Policy links<br>• Hide Terms links<br>• Hide Support links<br>• Hide Log Out buttons<br>• Hide My Story labels<br>• Hide My Stories labels<br>• Hide Saved labels<br>• Hide Shared labels<br>• Hide Chat History<br>• Hide Keep in Chat<br>• Hide Delete Chat action<br>• Hide Clear Chat action<br>• Hide Pin Chat action<br>• Hide Mute Chat action<br>• Hide Unmute action<br>• Hide Block action<br>• Hide Remove Friend |
| **Hide UI labels — Chat &amp; profiles** | Consolidated UI label visibility rules (29 options). Turn on only labels this group may hide; options default off. | • Hide Camera Reply pills<br>• Hide Double-tap to reply<br>• Hide Unread filter chip<br>• Hide Sent labels<br>• Hide New Chat labels<br>• Hide member counts<br>• Hide Opened receipts<br>• Hide Delivered receipts<br>• Hide Received-from previews<br>• Hide Show transcript<br>• Hide 1x speed label<br>• Hide Yesterday labels<br>• Hide TODAY labels<br>• Hide ME sender label<br>• Hide Tap to view<br>• Hide Save in Chat action<br>• Hide Copy action<br>• Hide Chat Reply action<br>• Hide Generate song action<br>• Hide Forward message action<br>• Hide Snap Reply action<br>• Hide Report actions<br>• Hide Group Members header<br>• Hide Public Profile row<br>• Hide Snap Map profile row<br>• Hide Wallpaper row<br>• Hide Chat colour row<br>• Hide Our Chat header<br>• Hide Friendships are Private |
| **Hide UI labels — Filters &amp; discovery** | Consolidated UI label visibility rules (31 options). Turn on only labels this group may hide; options default off. | • Hide Places labels<br>• Hide Weather labels<br>• Hide Community labels<br>• Hide Shared Stories<br>• Hide Create Group<br>• Hide New Group<br>• Hide Reply labels<br>• Hide Send labels<br>• Hide Share labels<br>• Hide Save labels<br>• Hide Download labels<br>• Hide Copy Link<br>• Hide More Options<br>• Hide New Snap labels<br>• Hide Added-by labels<br>• Hide Joined labels<br>• Hide Left labels<br>• Hide Snapchat+ label<br>• Hide Snapchat Plus labels<br>• Hide Sponsored labels<br>• Hide AI Generated labels<br>• Hide AI-generated labels<br>• Hide Tap to load<br>• Hide 'Add'<br>• Hide 'Add Friend'<br>• Hide 'Add to Story'<br>• Hide 'All'<br>• Hide 'Allow'<br>• Hide 'Apply'<br>• Hide 'Are you sure?'<br>• Hide 'Back' |
| **Hide UI labels — Generic controls 1** | Consolidated UI label visibility rules (31 options). Turn on only labels this group may hide; options default off. | • Hide 'Leave'<br>• Hide 'Leave Group'<br>• Hide 'Lens'<br>• Hide 'Mute Story'<br>• Hide 'My Friends'<br>• Hide 'Name'<br>• Hide 'Next'<br>• Hide 'No Thanks'<br>• Hide 'OK'<br>• Hide 'Open'<br>• Hide 'Open Settings'<br>• Hide 'Options'<br>• Hide 'Play'<br>• Hide 'Privacy'<br>• Hide 'Profile'<br>• Hide 'Public'<br>• Hide 'Remove'<br>• Hide 'Restore'<br>• Hide 'Save to Camera Roll'<br>• Hide 'Send To'<br>• Hide 'Share Profile'<br>• Hide 'Share Story'<br>• Hide 'Show More'<br>• Hide 'Skip'<br>• Hide 'Snap'<br>• Hide 'Snapchat'<br>• Hide 'Sound'<br>• Hide 'Stickers'<br>• Hide 'Story'<br>• Hide 'Take a Snap'<br>• Hide 'Theme' |
| **Hide UI labels — Generic controls 2** | Consolidated UI label visibility rules (31 options). Turn on only labels this group may hide; options default off. | • Hide 'Try Again'<br>• Hide 'Unblock'<br>• Hide 'Unsave'<br>• Hide 'Upload'<br>• Hide 'Video Call'<br>• Hide 'Voice Call'<br>• Hide 'Watch'<br>• Hide 'Yes'<br>• Hide 'You'<br>• Hide 'Added Me'<br>• Hide 'Decline'<br>• Hide 'Ignore'<br>• Hide 'Report a Problem'<br>• Hide 'Help'<br>• Hide 'Account Settings'<br>• Hide 'Data Saver'<br>• Hide 'Delete Account'<br>• Hide 'Display Name'<br>• Hide 'Email Address'<br>• Hide 'Feedback'<br>• Hide 'Friendship Profile'<br>• Hide 'Ghost Mode'<br>• Hide 'Location'<br>• Hide 'Login'<br>• Hide 'Password'<br>• Hide 'Pause'<br>• Hide 'Phone Number'<br>• Hide 'Privacy Settings'<br>• Hide 'Reset Password'<br>• Hide 'Security'<br>• Hide 'Snapchat Support' |
| **Hide UI labels — Generic controls 3** | Consolidated UI label visibility rules (29 options). Turn on only labels this group may hide; options default off. | • Hide 'Status'<br>• Hide 'Username'<br>• Hide 'Zoom'<br>• Hide 'View'<br>• Hide 'View All'<br>• Hide 'View More'<br>• Hide 'Cancel Subscription'<br>• Hide 'Add to Favorites'<br>• Hide 'Remove from Favorites'<br>• Hide 'Unmute Story'<br>• Hide 'Open in Browser'<br>• Hide 'Learn More'<br>• Hide 'Got It'<br>• Hide 'Dismiss'<br>• Hide 'Later'<br>• Hide 'Not Now'<br>• Hide 'Remind Me'<br>• Hide 'Update'<br>• Hide 'Update Now'<br>• Hide 'Install'<br>• Hide 'Send Feedback'<br>• Hide 'Invite via'<br>• Hide 'Scan'<br>• Hide 'Scan Snapcode'<br>• Hide 'Groups'<br>• Hide 'Unreplied'<br>• Hide 'Calls'<br>• Hide 'Best Friends'<br>• Hide 'New Reactions' |
| **Hide UI labels — Menus &amp; actions** | Consolidated UI label visibility rules (31 options). Turn on only labels this group may hide; options default off. | • Hide View Profile<br>• Hide Edit Profile<br>• Hide Snapcode labels<br>• Hide Snap Code labels<br>• Hide Bitmoji labels<br>• Hide Outfit labels<br>• Hide Birthday labels<br>• Hide Subscribe buttons<br>• Hide Upgrade buttons<br>• Hide Free Trial labels<br>• Hide Restore Purchases<br>• Hide Manage Subscription<br>• Hide Story Replies<br>• Hide Story Views<br>• Hide Saved by labels<br>• Hide Screen Recording labels<br>• Hide Viewed labels<br>• Hide Pending labels<br>• Hide Accepted labels<br>• Hide Added labels<br>• Hide New Friend labels<br>• Hide Friend Request labels<br>• Hide Snapstreak labels<br>• Hide Streak Restore prompts<br>• Hide Camera Roll labels<br>• Hide Nearby labels<br>• Hide Explore labels<br>• Hide Discover labels<br>• Hide Sounds labels<br>• Hide Lenses labels<br>• Hide Filters labels |
| **Hide UI labels — Sharing &amp; groups** | Consolidated UI label visibility rules (31 options). Turn on only labels this group may hide; options default off. | • Hide 'Blocked'<br>• Hide 'Cancel'<br>• Hide 'Chat Settings'<br>• Hide 'Chats'<br>• Hide 'Clear'<br>• Hide 'Close'<br>• Hide 'Confirm'<br>• Hide 'Continue'<br>• Hide 'Create'<br>• Hide 'Create Story'<br>• Hide 'Delete'<br>• Hide 'Done'<br>• Hide 'Edit'<br>• Hide 'Edit Chat'<br>• Hide 'Edit Snap'<br>• Hide 'Email'<br>• Hide 'Emoji'<br>• Hide 'Everyone'<br>• Hide 'Favorite'<br>• Hide 'Favorites'<br>• Hide 'Filter'<br>• Hide 'Flash'<br>• Hide 'Friends'<br>• Hide 'Friends Only'<br>• Hide 'Get Started'<br>• Hide 'Group'<br>• Hide 'Group Chat'<br>• Hide 'Hide'<br>• Hide 'Hide Story'<br>• Hide 'Invite'<br>• Hide 'Join' |
| **Hide app icon** | Lustx port: hides Snapchat from the launcher by replacing LAUNCHER categories with DEFAULT. |  |
| **Hollowify ports** | Direct ports from hollowify/PurrfectSnap: Prevent forced logout (drops forced broadcasts in ForcedLogoutBroadcastReceiver.onReceive), Bypass message action restrictions (forces mIsSaveable/mIsReactable on built MessageMetadata), Unsaveable outgoing messages (flips mSavePolicy to PROHIBITED in ConversationManager.sendMessageWithContent), Hide streak restore (clears mExpiredStreak in StreakMetadata.&lt;init&gt;), Disable snap mode restrictions (nulls mSelfDestructSnapDurationMs in SnapModeInfo.&lt;init&gt;), Remove groups locked status (sets Conversation.mLockedState to UNLOCKED) and Unlimited snap view time (SNAP content mediaAttributes proto edit in MessageVault). Runtime switches: SnapTweaks -&gt; Tools -&gt; Hollowify ports. |  |
| **Media pack** | Consolidated Media &amp; Vault options (13). SnapVault auto-save and filters. Each option sets one feature default; the in-app hub keeps per-feature switches. | • SnapVault auto-save<br>• Save photos<br>• Save videos<br>• Save audio<br>• Camera &amp; upload quality max<br>• Chat row snap preview<br>• Call recorder (mic/speaker)<br>• Chat wallpaper downloader<br>• Profile picture downloader<br>• Camera &amp; config optimization<br>• SnapVault toasts<br>• HTML transcript export<br>• Reverse image search |
| **Messages pack** | Consolidated Messages options (46). Deleted keeper, restrictions, locks. Each option sets one feature default; the in-app hub keeps per-feature switches. | • Keep deleted messages<br>• Restore deleted in chat<br>• Deleted marker<br>• Bypass action restrictions<br>• Unsaveable outgoing<br>• Free snap timer<br>• Unlimited snap view<br>• Streak expiry alert<br>• Send override<br>• Hold chat scroll position<br>• Auto mark as read<br>• Auto open snaps<br>• Auto reply<br>• Auto delete sent messages<br>• Double tap chat action<br>• Convert message edit (local)<br>• Better transcript<br>• Pin conversations<br>• Chat row message preview<br>• Conversation toolbox<br>• Instant translation<br>• Friend notes<br>• Message indicators<br>• Unlock group chats<br>• Hide streak restore<br>• Prevent forced logout<br>• Restore deleted from log<br>• Force messages saveable<br>• Force messages reactable<br>• Log text messages only<br>• Skip STATUS in log<br>• Prevent message sending<br>• Meo passcode bypass<br>• Bypass video length restriction<br>• Disable replay in friend feed<br>• Custom streak expiration<br>• Strip emojis on send<br>• Shortcode emojis on send<br>• Clean invisible chars on send<br>• Normalize fancy text on send<br>• Expand :shortcodes: on send<br>• Custom emoji map on send<br>• Neutralize emoji skin tones<br>• Custom emoji map in app text<br>• Strip emojis from app text<br>• Emoji image rendering |
| **Privacy controls** | Ghost receipts, ghost typing, ghost capture and ghost presence: runtime switches (default off) that drop outgoing opened/read/viewed receipts, save/unsave/screenshot/screen-record/replay alerts, typing indicators, chat enter/exit presence signals and Android screenshot/screen-recording detection callbacks before Snapchat sends them. |  |
| **Privacy pack** | Consolidated Privacy &amp; Ghost options (33). Receipts, capture shield, analytics. Each option sets one feature default; the in-app hub keeps per-feature switches. | • Ghost read receipts<br>• Ghost save alerts<br>• Ghost typing<br>• Hide active presence<br>• Ghost legacy typing<br>• Ghost presence typing<br>• Ghost chat reads only<br>• Ghost media views only<br>• Drop READ updates<br>• Drop RELEASE updates<br>• Drop SAVE updates<br>• Drop UNSAVE updates<br>• Drop SCREENSHOT updates<br>• Drop SCREEN_RECORD updates<br>• Drop REPLAY updates<br>• Block screenshot callback<br>• Block recording callback<br>• Ghost enter-chat presence<br>• Ghost exit-chat presence<br>• Screen Shield<br>• Block analytics uploads<br>• Keep screen awake<br>• Disable Custom Tabs<br>• Disable GMS dialogs<br>• Disable telecom framework<br>• Hide active music<br>• Prevent forced keyboard<br>• Edit text override<br>• AppLock<br>• Device Spoofer (Build fields)<br>• Disable permission requests<br>• Stealth mode indicator<br>• Crash-loop safe mode |
| **Remove Games tab** | Shows the plain Camera icon and label in the center tab instead of Games. |  |
| **Remove Map tab** | Always removes the Map tab (static variant; the SnapTweaks menu toggle is runtime). |  |
| **Remove Spotlight tab** | Always removes the Spotlight tab (static variant; the SnapTweaks menu toggle is runtime). |  |
| **Remove Stories tab** | Always removes the Stories tab (static variant; the SnapTweaks menu toggle is runtime). |  |
| **Rename app label** | Lustx port: sets a literal launcher name for Snapchat instead of the default app label. | • App label |
| **Show disclaimer** | Shows a one-time warning before the login screen: Snapchat has historically been unfriendly to modified apps, so only use accounts you do not care about. |  |
| **SnapTweaks Menu** | Adds the SnapTweaks glass control panel with runtime switches, appearance/SnapGlass settings, Fake Traveler, Ghost receipts, SnapVault browser, Auto-Snap scheduler hooks and web tools. Opens in-app from the gear injected next to Snapchat's header search icon (hollowify-style, no launcher icon, no floating overlay). |  |
| **SnapVault auto-save** | Enables SnapVault: watches Snapchat's cache for newly written photos/videos and copies them to Pictures/Movies â†’ SnapVault through MediaStore (toggle in SnapTweaks â†’ Home). |  |
| **Snapchat+ state spoof** | Client-side Snapchat+ subscription state hook: forces the subscribed flag on PlusSubscriptionState (x7j0.&lt;init&gt;, the source of Valdi isSnapchatPlusObservable via eux0.q0/dx01.a) and on Valdi SubscriptionInfo records (nmg0.&lt;init&gt;) when the runtime switch is on. Local UI state only; server-gated Plus features stay server-side. Runtime switch: Auto &amp; Score -&gt; Snapchat+ state spoof. |  |
| **Spoof Snapchat signature** | Required for login: reports Snapchat's original public certificate to in-process readers. |  |
| **Spoof install source** | Lustx port: spoofs which store installed Snapchat for PackageManager/InstallSourceInfo getters. | • Install source |
| **Strip sensitive permissions** | Lustx port: removes selected sensitive permissions from Snapchat's manifest (opt-in categories). | • Location<br>• Contacts &amp; accounts<br>• SMS &amp; call log<br>• Phone<br>• Camera &amp; microphone<br>• Storage / media<br>• Sensors &amp; activity<br>• Calendar<br>• Nearby devices<br>• Notifications |
| **Themes &amp; Look pack** | Consolidated Themes &amp; Look options (28). Theme, accent, blur. Each option sets one feature default; the in-app hub keeps per-feature switches. | • Theme<br>• App language (English / Türkçe)<br>• Accent color<br>• Material You 3<br>• Panel blur<br>• Custom JSON theme<br>• Appearance bootstrap override<br>• UI font<br>• Reduce motion<br>• Compact rows<br>• Dim behind panel<br>• Hub progress bar<br>• Category blurbs<br>• Tool descriptions<br>• Detail version badge<br>• Toggle bounce<br>• Reopen last screen<br>• Performance mode<br>• Custom in-app branding<br>• Panel wallpaper<br>• Panel animation<br>• Snapchat app theme (internal)<br>• Global app theme preset<br>• Global Snapchat tint<br>• Global render filter<br>• Snapchat window background<br>• Snapchat system bars<br>• Glass tab switcher |
| **Toast on launch** | Lustx port: shows a configurable Toast whenever Snapchat launches. | • Toast message<br>• Long duration |

### Patch options

### Auto & Score pack options (13)

| Option | Key | Default | Description |
|---|---|---|---|
| **Fake Snapscore** | `fake_snap_score_on` | Off | Show a custom score on your own profile |
| **Account switcher / backup** | `account_switcher` | Off | Backup + restore Snapchat shared_prefs/databases/small files to/from app external storage (SnapTweaks settings preserved; no live login automation) |
| **Scheduled native sender** | `auto_schedule_enabled` | Off | Send chat messages on a background cadence |
| **Auto Spotlight** | `auto_spotlight_enabled` | Off | Background loop every 2-3 min: download newest trending video + description, post natively to Spotlight with Share to Story off |
| **Auto-sender jitter** | `auto_jitter` | Off | Randomize delay between spam sends |
| **Auto-sender retry** | `auto_retry` | On | Retry a failed native send once |
| **Auto-sender numbering** | `auto_numbering` | Off | Append #1, #2... to each spam message |
| **Auto-sender uppercase** | `auto_uppercase` | Off | Send spam messages in UPPERCASE |
| **Fake Snapstreak** | `fake_snapstreak_on` | Off | Show a custom streak count on your profile |
| **Snapchat+ badge spoof** | `snapchat_plus_spoof` | Off | Show a visual Snapchat+ badge on your profile |
| **Snapchat+ state spoof (client)** | `snap_plus_entitlement` | Off | Force Valdi SubscriptionInfo isSubscribed=true and all tier flags |
| **Unlock Snapchat+ features** | `plus_features` | Off | Force every FeatureCatalog Boolean field true (client gate) |
| **First-run battery prompt** | `show_battery_prompt` | On | Show the battery optimization prompt once |

### Bypass screenshot detection options (2)

| Option | Key | Default | Description |
|---|---|---|---|
| **Block MediaStore observers** | `blockContentObservers` | On | Block screenshot detection via media changes. Can break UI updates. |
| **Block file observers** | `blockFileObservers` | On | Block screenshot detection via file watching. |

### Developer pack options (3)

| Option | Key | Default | Description |
|---|---|---|---|
| **Developer mode** | `developer_mode` | Off | Unlock config JSON export, import and diagnostics |
| **Debug view inspector** | `debug_view_inspector` | Off | Expose view ids and text via accessibility |
| **Raw data inspector** | `bc_raw_data_inspector` | On | Show redacted local state, manifest patch defaults and recent vault rows as copyable JSON |

### Fake Traveler pack options (2)

| Option | Key | Default | Description |
|---|---|---|---|
| **Resume fake location** | `travel_boot_resume` | On | Restore mock GPS after restart or boot |
| **Location spoofer** | `spoofer_enabled` | Off | Snap Map right rail (Valdi button): Teleport, Routes, Schedules, Instant reset |

### Feed & UI pack options (36)

| Option | Key | Default | Description |
|---|---|---|---|
| **Remove ads** | `disable_ads` | On | Block Stories, Spotlight and chat ads |
| **Hide premium upsells** | `hide_upsells` | On | Hide Snapchat+ banners and sponsored labels |
| **Hide AI features** | `hide_ai` | On | Hide AI rows, chips and AI upsells |
| **Hide My AI row** | `hide_my_ai` | On | Remove My AI from the chat list |
| **Hide Team Snapchat row** | `hide_team_snapchat` | Off | Remove Team Snapchat from the chat list |
| **Hide Stories tab** | `hide_stories_tab` | Off | Remove Stories from the bottom bar |
| **Hide Spotlight tab** | `hide_spotlight_tab` | Off | Remove Spotlight from the bottom bar |
| **Hide Map tab** | `hide_map_tab` | Off | Remove Map from the bottom bar |
| **Clean clipboard links** | `auto_clean_links` | On | Strip tracking params from copied links |
| **Link shortener** | `bc_link_shortener` | Off | Shorten an HTTP(S) link with is.gd or TinyURL after an explicit confirmation prompt |
| **Hide AI chat rows only** | `hide_ai_rows` | Off | AI_ROW pattern without the master switch |
| **Hide sponsored rows only** | `hide_sponsored_rows` | Off | Sponsored chat rows without the master |
| **Hide upsell rows only** | `hide_upsell_rows` | Off | Upsell chat rows without the master |
| **Block chat ad request only** | `chat_ad_request_block` | Off | Chat ad delegate NOTFOUND without Remove ads |
| **Hide New Reactions** | `hide_chip_new_reactions` | Off | Hide the New Reactions banner |
| **Hide Near me chip** | `hide_chip_near_me` | Off | Hide the Near me filter chip |
| **Hide Unreplied chip** | `hide_chip_unreplied` | Off | Hide the Unreplied filter chip |
| **Hide Calls chip** | `hide_chip_calls` | Off | Hide the Calls filter chip |
| **Hide Best Friends chip** | `hide_chip_best_friends` | Off | Hide the Best Friends filter chip |
| **Hide Streaks chip** | `hide_chip_streaks` | Off | Hide the Streaks filter chip |
| **Hide New chip** | `hide_chip_new` | Off | Hide the New filter chip |
| **Hide Games chip** | `hide_chip_games` | Off | Hide the Games filter chip |
| **Hide Groups chip** | `hide_chip_groups` | Off | Hide the Groups filter chip |
| **Hide My AI chip** | `hide_chip_my_ai` | Off | Hide the My AI filter chip |
| **Disable Memories Snap feed** | `disable_memories_feed` | Off | Block the Camera Memories feed entry |
| **Default volume controls** | `default_volume_controls` | Off | Let volume keys control system volume |
| **Infinite story boost** | `infinite_story_boost` | Off | Expire boost banners older than 24 hours |
| **No friend score delay** | `no_friend_score_delay` | Off | Drop the friend score refresh throttle |
| **Disable confirmation dialogs** | `disable_confirmation_dialogs` | Off | Auto-confirm Snapchat erase/remove/block/clear dialogs |
| **Refresh friend suggestions** | `refresh_friend_suggestions` | Off | Add cache-buster + larger limit to suggestion requests |
| **Hide friends from chat feed** | `hide_friend_feed` | Off | Hide chat rows matching your hidden-name list |
| **Hide extra Snapchat UI buttons** | `hide_structural_ui` | Off | Hide live-location, voice-record, sticker and story action buttons |
| **Hide call buttons** | `hide_call_buttons` | Off | Hide CallButtonsView and FriendActionButton action controls |
| **Old Bitmoji selfie** | `old_bitmoji_selfie` | Off | Rewrite 3D Bitmoji render URLs to old 3D/2D selfie URLs Choices: Off, Old 3D (strip ua=1), Old 2D (sdk.bitmoji.com panel). |
| **Spotlight comment usernames** | `spotlight_comments_username` | Off | Prepend commenter usernames on Spotlight comment rows via IdentityDelegate lookup |
| **COF Override (config booleans)** | `cof_override` | Off | Force listed Snapchat config IDs true (or !ID false) on config providers fqh.A/a and hxf.A/a |

### Force refresh rate options (2)

| Option | Key | Default | Description |
|---|---|---|---|
| **Target refresh rate** | `targetHz` | 120 | Refresh rate in Hz. Choices: 120, 90, 60. |
| **Patch Surface.setFrameRate()** | `patchSurface` | On | Rewrite existing refresh rate requests too. |

### Hide UI labels — Badges & status options (31)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide AI Lens button** | `hide_ui_ai_lens` | Off | Hide “AI Lens” |
| **Hide Memories label** | `hide_ui_memories_btn` | Off | Hide “Memories” |
| **Hide Camera tab label** | `hide_ui_camera_label` | Off | Hide “Camera” |
| **Hide Chat tab label** | `hide_ui_chat_label` | Off | Hide “Chat” |
| **Hide Stories tab label** | `hide_ui_stories_label` | Off | Hide “Stories” |
| **Hide Spotlight tab label** | `hide_ui_spotlight_label` | Off | Hide “Spotlight” |
| **Hide Map tab label** | `hide_ui_map_label` | Off | Hide “Map” |
| **Hide Add Friends buttons** | `hide_ui_add_friends` | Off | Hide “Add Friends” |
| **Hide Quick Add labels** | `hide_ui_quick_add` | Off | Hide “Quick Add” |
| **Hide Find Friends labels** | `hide_ui_find_friends` | Off | Hide “Find Friends” |
| **Hide Invite Friends labels** | `hide_ui_invite_friends` | Off | Hide “Invite Friends” |
| **Hide Search labels** | `hide_ui_search_label` | Off | Hide “Search” |
| **Hide Notifications label** | `hide_ui_notifications` | Off | Hide “Notifications” |
| **Hide Settings labels** | `hide_ui_settings_label` | Off | Hide “Settings” |
| **Hide Privacy Policy links** | `hide_ui_privacy_policy` | Off | Hide “Privacy Policy” |
| **Hide Terms links** | `hide_ui_terms` | Off | Hide “Terms of Service” |
| **Hide Support links** | `hide_ui_support` | Off | Hide “Support” |
| **Hide Log Out buttons** | `hide_ui_log_out` | Off | Hide “Log Out” |
| **Hide My Story labels** | `hide_ui_my_story` | Off | Hide “My Story” |
| **Hide My Stories labels** | `hide_ui_my_stories` | Off | Hide “My Stories” |
| **Hide Saved labels** | `hide_ui_saved_label` | Off | Hide “Saved” |
| **Hide Shared labels** | `hide_ui_shared_label` | Off | Hide “Shared” |
| **Hide Chat History** | `hide_ui_chat_history` | Off | Hide “Chat History” |
| **Hide Keep in Chat** | `hide_ui_keep_in_chat` | Off | Hide “Keep in Chat” |
| **Hide Delete Chat action** | `hide_ui_delete_chat` | Off | Hide “Delete Chat” |
| **Hide Clear Chat action** | `hide_ui_clear_chat` | Off | Hide “Clear Chat” |
| **Hide Pin Chat action** | `hide_ui_pin_chat` | Off | Hide “Pin Chat” |
| **Hide Mute Chat action** | `hide_ui_mute_chat` | Off | Hide “Mute Chat” |
| **Hide Unmute action** | `hide_ui_unmute_chat` | Off | Hide “Unmute” |
| **Hide Block action** | `hide_ui_block_user` | Off | Hide “Block” |
| **Hide Remove Friend** | `hide_ui_remove_friend` | Off | Hide “Remove Friend” |

### Hide UI labels — Chat & profiles options (29)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide Camera Reply pills** | `hide_ui_camreply` | Off | Hide “Camera Reply” |
| **Hide Double-tap to reply** | `hide_ui_doubletap` | Off | Hide “Double-tap to reply” |
| **Hide Unread filter chip** | `hide_ui_unread_chip` | Off | Hide “Unread” |
| **Hide Sent labels** | `hide_ui_send_chip` | Off | Hide “Sent” |
| **Hide New Chat labels** | `hide_ui_newchat_action` | Off | Hide “New Chat” |
| **Hide member counts** | `hide_ui_members_meta` | Off | Hide “members” |
| **Hide Opened receipts** | `hide_ui_receipt_opened` | Off | Hide “Opened” labels |
| **Hide Delivered receipts** | `hide_ui_receipt_delivered` | Off | Hide “Delivered” labels |
| **Hide Received-from previews** | `hide_ui_receipt_received` | Off | Hide “Received from” labels |
| **Hide Show transcript** | `hide_ui_transcript` | Off | Hide “Show transcript” |
| **Hide 1x speed label** | `hide_ui_speed_1x` | Off | Hide “1x” |
| **Hide Yesterday labels** | `hide_ui_yesterday` | Off | Hide “Yesterday” |
| **Hide TODAY labels** | `hide_ui_today` | Off | Hide “TODAY” |
| **Hide ME sender label** | `hide_ui_me_label` | Off | Hide “ME” |
| **Hide Tap to view** | `hide_ui_tap_to_view` | Off | Hide “Tap to view” |
| **Hide Save in Chat action** | `hide_ui_act_save_in_chat` | Off | Hide “Save in Chat” |
| **Hide Copy action** | `hide_ui_act_copy` | Off | Hide “Copy” |
| **Hide Chat Reply action** | `hide_ui_act_chat_reply` | Off | Hide “Chat Reply” |
| **Hide Generate song action** | `hide_ui_act_gen_song` | Off | Hide “Generate song” |
| **Hide Forward message action** | `hide_ui_act_forward` | Off | Hide “Forward message” |
| **Hide Snap Reply action** | `hide_ui_act_snap_reply` | Off | Hide “Snap Reply” |
| **Hide Report actions** | `hide_ui_act_report` | Off | Hide “Report” |
| **Hide Group Members header** | `hide_ui_group_members` | Off | Hide “Group Members” |
| **Hide Public Profile row** | `hide_ui_public_profile` | Off | Hide “Public Profile” |
| **Hide Snap Map profile row** | `hide_ui_snap_map_row` | Off | Hide “Snap Map” |
| **Hide Wallpaper row** | `hide_ui_wallpaper` | Off | Hide “Wallpaper” |
| **Hide Chat colour row** | `hide_ui_chat_colour` | Off | Hide “Chat colour” |
| **Hide Our Chat header** | `hide_ui_our_chat` | Off | Hide “Our Chat” |
| **Hide Friendships are Private** | `hide_ui_friendships_private` | Off | Hide “Friendships are Private” |

### Hide UI labels — Filters & discovery options (31)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide Places labels** | `hide_ui_places` | Off | Hide “Places” |
| **Hide Weather labels** | `hide_ui_weather` | Off | Hide “Weather” |
| **Hide Community labels** | `hide_ui_community` | Off | Hide “Community” |
| **Hide Shared Stories** | `hide_ui_shared_stories` | Off | Hide “Shared Stories” |
| **Hide Create Group** | `hide_ui_create_group` | Off | Hide “Create Group” |
| **Hide New Group** | `hide_ui_new_group` | Off | Hide “New Group” |
| **Hide Reply labels** | `hide_ui_reply_action` | Off | Hide “Reply” |
| **Hide Send labels** | `hide_ui_send_action` | Off | Hide “Send” |
| **Hide Share labels** | `hide_ui_share_action` | Off | Hide “Share” |
| **Hide Save labels** | `hide_ui_save_action` | Off | Hide “Save” |
| **Hide Download labels** | `hide_ui_download_action` | Off | Hide “Download” |
| **Hide Copy Link** | `hide_ui_copy_link` | Off | Hide “Copy Link” |
| **Hide More Options** | `hide_ui_more_options` | Off | Hide “More Options” |
| **Hide New Snap labels** | `hide_ui_new_snap` | Off | Hide “New Snap” |
| **Hide Added-by labels** | `hide_ui_added_by` | Off | Hide “Added by” labels |
| **Hide Joined labels** | `hide_ui_joined` | Off | Hide “Joined” |
| **Hide Left labels** | `hide_ui_left_label` | Off | Hide “Left” |
| **Hide Snapchat+ label** | `hide_ui_snapchat_plus` | Off | Hide “Snapchat+” |
| **Hide Snapchat Plus labels** | `hide_ui_snapchat_plus_long` | Off | Hide “Snapchat Plus” |
| **Hide Sponsored labels** | `hide_ui_sponsored_action` | Off | Hide “Sponsored” |
| **Hide AI Generated labels** | `hide_ui_ai_generated` | Off | Hide “AI Generated” |
| **Hide AI-generated labels** | `hide_ui_ai_generated_lower` | Off | Hide “AI-generated” |
| **Hide Tap to load** | `hide_ui_tap_to_load` | Off | Hide “Tap to load” |
| **Hide 'Add'** | `hide_ui_u2_add` | Off | Hide “Add” |
| **Hide 'Add Friend'** | `hide_ui_u2_add_friend` | Off | Hide “Add Friend” |
| **Hide 'Add to Story'** | `hide_ui_u2_add_to_story` | Off | Hide “Add to Story” |
| **Hide 'All'** | `hide_ui_u2_all` | Off | Hide “All” |
| **Hide 'Allow'** | `hide_ui_u2_allow` | Off | Hide “Allow” |
| **Hide 'Apply'** | `hide_ui_u2_apply` | Off | Hide “Apply” |
| **Hide 'Are you sure?'** | `hide_ui_u2_are_you_sure` | Off | Hide “Are you sure?” |
| **Hide 'Back'** | `hide_ui_u2_back` | Off | Hide “Back” |

### Hide UI labels — Generic controls 1 options (31)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide 'Leave'** | `hide_ui_u2_leave` | Off | Hide “Leave” |
| **Hide 'Leave Group'** | `hide_ui_u2_leave_group` | Off | Hide “Leave Group” |
| **Hide 'Lens'** | `hide_ui_u2_lens` | Off | Hide “Lens” |
| **Hide 'Mute Story'** | `hide_ui_u2_mute_story` | Off | Hide “Mute Story” |
| **Hide 'My Friends'** | `hide_ui_u2_my_friends` | Off | Hide “My Friends” |
| **Hide 'Name'** | `hide_ui_u2_name` | Off | Hide “Name” |
| **Hide 'Next'** | `hide_ui_u2_next` | Off | Hide “Next” |
| **Hide 'No Thanks'** | `hide_ui_u2_no_thanks` | Off | Hide “No Thanks” |
| **Hide 'OK'** | `hide_ui_u2_ok` | Off | Hide “OK” |
| **Hide 'Open'** | `hide_ui_u2_open` | Off | Hide “Open” |
| **Hide 'Open Settings'** | `hide_ui_u2_open_settings` | Off | Hide “Open Settings” |
| **Hide 'Options'** | `hide_ui_u2_options` | Off | Hide “Options” |
| **Hide 'Play'** | `hide_ui_u2_play` | Off | Hide “Play” |
| **Hide 'Privacy'** | `hide_ui_u2_privacy` | Off | Hide “Privacy” |
| **Hide 'Profile'** | `hide_ui_u2_profile` | Off | Hide “Profile” |
| **Hide 'Public'** | `hide_ui_u2_public` | Off | Hide “Public” |
| **Hide 'Remove'** | `hide_ui_u2_remove` | Off | Hide “Remove” |
| **Hide 'Restore'** | `hide_ui_u2_restore` | Off | Hide “Restore” |
| **Hide 'Save to Camera Roll'** | `hide_ui_u2_save_to_camera_roll` | Off | Hide “Save to Camera Roll” |
| **Hide 'Send To'** | `hide_ui_u2_send_to` | Off | Hide “Send To” |
| **Hide 'Share Profile'** | `hide_ui_u2_share_profile` | Off | Hide “Share Profile” |
| **Hide 'Share Story'** | `hide_ui_u2_share_story` | Off | Hide “Share Story” |
| **Hide 'Show More'** | `hide_ui_u2_show_more` | Off | Hide “Show More” |
| **Hide 'Skip'** | `hide_ui_u2_skip` | Off | Hide “Skip” |
| **Hide 'Snap'** | `hide_ui_u2_snap` | Off | Hide “Snap” |
| **Hide 'Snapchat'** | `hide_ui_u2_snapchat` | Off | Hide “Snapchat” |
| **Hide 'Sound'** | `hide_ui_u2_sound` | Off | Hide “Sound” |
| **Hide 'Stickers'** | `hide_ui_u2_stickers` | Off | Hide “Stickers” |
| **Hide 'Story'** | `hide_ui_u2_story` | Off | Hide “Story” |
| **Hide 'Take a Snap'** | `hide_ui_u2_take_a_snap` | Off | Hide “Take a Snap” |
| **Hide 'Theme'** | `hide_ui_u2_theme` | Off | Hide “Theme” |

### Hide UI labels — Generic controls 2 options (31)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide 'Try Again'** | `hide_ui_u2_try_again` | Off | Hide “Try Again” |
| **Hide 'Unblock'** | `hide_ui_u2_unblock` | Off | Hide “Unblock” |
| **Hide 'Unsave'** | `hide_ui_u2_unsave` | Off | Hide “Unsave” |
| **Hide 'Upload'** | `hide_ui_u2_upload` | Off | Hide “Upload” |
| **Hide 'Video Call'** | `hide_ui_u2_video_call` | Off | Hide “Video Call” |
| **Hide 'Voice Call'** | `hide_ui_u2_voice_call` | Off | Hide “Voice Call” |
| **Hide 'Watch'** | `hide_ui_u2_watch` | Off | Hide “Watch” |
| **Hide 'Yes'** | `hide_ui_u2_yes` | Off | Hide “Yes” |
| **Hide 'You'** | `hide_ui_u2_you` | Off | Hide “You” |
| **Hide 'Added Me'** | `hide_ui_u2_added_me` | Off | Hide “Added Me” |
| **Hide 'Decline'** | `hide_ui_u2_decline` | Off | Hide “Decline” |
| **Hide 'Ignore'** | `hide_ui_u2_ignore` | Off | Hide “Ignore” |
| **Hide 'Report a Problem'** | `hide_ui_u2_report_a_problem` | Off | Hide “Report a Problem” |
| **Hide 'Help'** | `hide_ui_u2_help` | Off | Hide “Help” |
| **Hide 'Account Settings'** | `hide_ui_u2_account_settings` | Off | Hide “Account Settings” |
| **Hide 'Data Saver'** | `hide_ui_u2_data_saver` | Off | Hide “Data Saver” |
| **Hide 'Delete Account'** | `hide_ui_u2_delete_account` | Off | Hide “Delete Account” |
| **Hide 'Display Name'** | `hide_ui_u2_display_name` | Off | Hide “Display Name” |
| **Hide 'Email Address'** | `hide_ui_u2_email_address` | Off | Hide “Email Address” |
| **Hide 'Feedback'** | `hide_ui_u2_feedback` | Off | Hide “Feedback” |
| **Hide 'Friendship Profile'** | `hide_ui_u2_friendship_profile` | Off | Hide “Friendship Profile” |
| **Hide 'Ghost Mode'** | `hide_ui_u2_ghost_mode` | Off | Hide “Ghost Mode” |
| **Hide 'Location'** | `hide_ui_u2_location` | Off | Hide “Location” |
| **Hide 'Login'** | `hide_ui_u2_login` | Off | Hide “Login” |
| **Hide 'Password'** | `hide_ui_u2_password` | Off | Hide “Password” |
| **Hide 'Pause'** | `hide_ui_u2_pause` | Off | Hide “Pause” |
| **Hide 'Phone Number'** | `hide_ui_u2_phone_number` | Off | Hide “Phone Number” |
| **Hide 'Privacy Settings'** | `hide_ui_u2_privacy_settings` | Off | Hide “Privacy Settings” |
| **Hide 'Reset Password'** | `hide_ui_u2_reset_password` | Off | Hide “Reset Password” |
| **Hide 'Security'** | `hide_ui_u2_security` | Off | Hide “Security” |
| **Hide 'Snapchat Support'** | `hide_ui_u2_snapchat_support` | Off | Hide “Snapchat Support” |

### Hide UI labels — Generic controls 3 options (29)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide 'Status'** | `hide_ui_u2_status` | Off | Hide “Status” |
| **Hide 'Username'** | `hide_ui_u2_username` | Off | Hide “Username” |
| **Hide 'Zoom'** | `hide_ui_u2_zoom` | Off | Hide “Zoom” |
| **Hide 'View'** | `hide_ui_u2_view` | Off | Hide “View” |
| **Hide 'View All'** | `hide_ui_u2_view_all` | Off | Hide “View All” |
| **Hide 'View More'** | `hide_ui_u2_view_more` | Off | Hide “View More” |
| **Hide 'Cancel Subscription'** | `hide_ui_u2_cancel_subscription` | Off | Hide “Cancel Subscription” |
| **Hide 'Add to Favorites'** | `hide_ui_u2_add_to_favorites` | Off | Hide “Add to Favorites” |
| **Hide 'Remove from Favorites'** | `hide_ui_u2_remove_from_favorites` | Off | Hide “Remove from Favorites” |
| **Hide 'Unmute Story'** | `hide_ui_u2_unmute_story` | Off | Hide “Unmute Story” |
| **Hide 'Open in Browser'** | `hide_ui_u2_open_in_browser` | Off | Hide “Open in Browser” |
| **Hide 'Learn More'** | `hide_ui_u2_learn_more` | Off | Hide “Learn More” |
| **Hide 'Got It'** | `hide_ui_u2_got_it` | Off | Hide “Got It” |
| **Hide 'Dismiss'** | `hide_ui_u2_dismiss` | Off | Hide “Dismiss” |
| **Hide 'Later'** | `hide_ui_u2_later` | Off | Hide “Later” |
| **Hide 'Not Now'** | `hide_ui_u2_not_now` | Off | Hide “Not Now” |
| **Hide 'Remind Me'** | `hide_ui_u2_remind_me` | Off | Hide “Remind Me” |
| **Hide 'Update'** | `hide_ui_u2_update` | Off | Hide “Update” |
| **Hide 'Update Now'** | `hide_ui_u2_update_now` | Off | Hide “Update Now” |
| **Hide 'Install'** | `hide_ui_u2_install` | Off | Hide “Install” |
| **Hide 'Send Feedback'** | `hide_ui_u2_send_feedback` | Off | Hide “Send Feedback” |
| **Hide 'Invite via'** | `hide_ui_u2_invite_via` | Off | Hide “Invite via” |
| **Hide 'Scan'** | `hide_ui_u2_scan` | Off | Hide “Scan” |
| **Hide 'Scan Snapcode'** | `hide_ui_u2_scan_snapcode` | Off | Hide “Scan Snapcode” |
| **Hide 'Groups'** | `hide_ui_u2_groups` | Off | Hide “Groups” |
| **Hide 'Unreplied'** | `hide_ui_u2_unreplied` | Off | Hide “Unreplied” |
| **Hide 'Calls'** | `hide_ui_u2_calls` | Off | Hide “Calls” |
| **Hide 'Best Friends'** | `hide_ui_u2_best_friends` | Off | Hide “Best Friends” |
| **Hide 'New Reactions'** | `hide_ui_u2_new_reactions` | Off | Hide “New Reactions” |

### Hide UI labels — Menus & actions options (31)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide View Profile** | `hide_ui_view_profile` | Off | Hide “View Profile” |
| **Hide Edit Profile** | `hide_ui_edit_profile` | Off | Hide “Edit Profile” |
| **Hide Snapcode labels** | `hide_ui_snapcode` | Off | Hide “Snapcode” |
| **Hide Snap Code labels** | `hide_ui_snap_code` | Off | Hide “Snap Code” |
| **Hide Bitmoji labels** | `hide_ui_bitmoji` | Off | Hide “Bitmoji” |
| **Hide Outfit labels** | `hide_ui_outfit` | Off | Hide “Outfit” |
| **Hide Birthday labels** | `hide_ui_birthday` | Off | Hide “Birthday” |
| **Hide Subscribe buttons** | `hide_ui_subscribe` | Off | Hide “Subscribe” |
| **Hide Upgrade buttons** | `hide_ui_upgrade` | Off | Hide “Upgrade” |
| **Hide Free Trial labels** | `hide_ui_free_trial` | Off | Hide “Free Trial” |
| **Hide Restore Purchases** | `hide_ui_restore_purchases` | Off | Hide “Restore Purchases” |
| **Hide Manage Subscription** | `hide_ui_manage_subscription` | Off | Hide “Manage Subscription” |
| **Hide Story Replies** | `hide_ui_story_replies` | Off | Hide “Story Replies” |
| **Hide Story Views** | `hide_ui_story_views` | Off | Hide “Story Views” |
| **Hide Saved by labels** | `hide_ui_saved_by` | Off | Hide “Saved by” labels |
| **Hide Screen Recording labels** | `hide_ui_screen_recording` | Off | Hide “Screen Recording” |
| **Hide Viewed labels** | `hide_ui_viewed` | Off | Hide “Viewed” |
| **Hide Pending labels** | `hide_ui_pending` | Off | Hide “Pending” |
| **Hide Accepted labels** | `hide_ui_accepted` | Off | Hide “Accepted” |
| **Hide Added labels** | `hide_ui_added` | Off | Hide “Added” |
| **Hide New Friend labels** | `hide_ui_new_friend` | Off | Hide “New Friend” |
| **Hide Friend Request labels** | `hide_ui_friend_request` | Off | Hide “Friend Request” |
| **Hide Snapstreak labels** | `hide_ui_snapstreak` | Off | Hide “Snapstreak” |
| **Hide Streak Restore prompts** | `hide_ui_streak_restore_label` | Off | Hide “Streak Restore” |
| **Hide Camera Roll labels** | `hide_ui_camera_roll` | Off | Hide “Camera Roll” |
| **Hide Nearby labels** | `hide_ui_nearby` | Off | Hide “Nearby” |
| **Hide Explore labels** | `hide_ui_explore` | Off | Hide “Explore” |
| **Hide Discover labels** | `hide_ui_discover` | Off | Hide “Discover” |
| **Hide Sounds labels** | `hide_ui_sounds` | Off | Hide “Sounds” |
| **Hide Lenses labels** | `hide_ui_lenses` | Off | Hide “Lenses” |
| **Hide Filters labels** | `hide_ui_filters` | Off | Hide “Filters” |

### Hide UI labels — Sharing & groups options (31)

| Option | Key | Default | Description |
|---|---|---|---|
| **Hide 'Blocked'** | `hide_ui_u2_blocked` | Off | Hide “Blocked” |
| **Hide 'Cancel'** | `hide_ui_u2_cancel` | Off | Hide “Cancel” |
| **Hide 'Chat Settings'** | `hide_ui_u2_chat_settings` | Off | Hide “Chat Settings” |
| **Hide 'Chats'** | `hide_ui_u2_chats` | Off | Hide “Chats” |
| **Hide 'Clear'** | `hide_ui_u2_clear` | Off | Hide “Clear” |
| **Hide 'Close'** | `hide_ui_u2_close` | Off | Hide “Close” |
| **Hide 'Confirm'** | `hide_ui_u2_confirm` | Off | Hide “Confirm” |
| **Hide 'Continue'** | `hide_ui_u2_continue` | Off | Hide “Continue” |
| **Hide 'Create'** | `hide_ui_u2_create` | Off | Hide “Create” |
| **Hide 'Create Story'** | `hide_ui_u2_create_story` | Off | Hide “Create Story” |
| **Hide 'Delete'** | `hide_ui_u2_delete` | Off | Hide “Delete” |
| **Hide 'Done'** | `hide_ui_u2_done` | Off | Hide “Done” |
| **Hide 'Edit'** | `hide_ui_u2_edit` | Off | Hide “Edit” |
| **Hide 'Edit Chat'** | `hide_ui_u2_edit_chat` | Off | Hide “Edit Chat” |
| **Hide 'Edit Snap'** | `hide_ui_u2_edit_snap` | Off | Hide “Edit Snap” |
| **Hide 'Email'** | `hide_ui_u2_email` | Off | Hide “Email” |
| **Hide 'Emoji'** | `hide_ui_u2_emoji` | Off | Hide “Emoji” |
| **Hide 'Everyone'** | `hide_ui_u2_everyone` | Off | Hide “Everyone” |
| **Hide 'Favorite'** | `hide_ui_u2_favorite` | Off | Hide “Favorite” |
| **Hide 'Favorites'** | `hide_ui_u2_favorites` | Off | Hide “Favorites” |
| **Hide 'Filter'** | `hide_ui_u2_filter` | Off | Hide “Filter” |
| **Hide 'Flash'** | `hide_ui_u2_flash` | Off | Hide “Flash” |
| **Hide 'Friends'** | `hide_ui_u2_friends` | Off | Hide “Friends” |
| **Hide 'Friends Only'** | `hide_ui_u2_friends_only` | Off | Hide “Friends Only” |
| **Hide 'Get Started'** | `hide_ui_u2_get_started` | Off | Hide “Get Started” |
| **Hide 'Group'** | `hide_ui_u2_group` | Off | Hide “Group” |
| **Hide 'Group Chat'** | `hide_ui_u2_group_chat` | Off | Hide “Group Chat” |
| **Hide 'Hide'** | `hide_ui_u2_hide` | Off | Hide “Hide” |
| **Hide 'Hide Story'** | `hide_ui_u2_hide_story` | Off | Hide “Hide Story” |
| **Hide 'Invite'** | `hide_ui_u2_invite` | Off | Hide “Invite” |
| **Hide 'Join'** | `hide_ui_u2_join` | Off | Hide “Join” |

### Media pack options (13)

| Option | Key | Default | Description |
|---|---|---|---|
| **SnapVault auto-save** | `auto_save_media` | Off | Copy new cached media to SnapVault |
| **Save photos** | `vault_save_images` | On | Auto-save photos |
| **Save videos** | `vault_save_videos` | On | Auto-save videos |
| **Save audio** | `vault_save_audio` | On | Auto-save audio |
| **Camera &amp; upload quality max** | `media_upload_quality` | Off | Force media upload quality LEVEL_MAX and high-bitrate transcoding |
| **Chat row snap preview** | `snap_preview` | Off | Show the latest SnapVault-saved snap image as a thumbnail on chat rows whose newest message is a Snap |
| **Call recorder (mic/speaker)** | `call_recorder` | Off | Record call audio from VOICE_CALL -&gt; VOICE_COMMUNICATION -&gt; MIC while a call is off-hook; 5 s self-test; saves WAV to Music/SnapTweaks/CallRecordings (remote party depends on routing) |
| **Chat wallpaper downloader** | `chat_wallpaper_download` | Off | Decrypt conversation chat wallpapers (AES-256-CBC) and save to Pictures/SnapTweaks/ChatWallpapers |
| **Profile picture downloader** | `profile_picture_download` | Off | Capture profile header with PixelCopy and save the top-left avatar to Pictures/SnapTweaks/ProfilePictures |
| **Camera &amp; config optimization** | `config_override` | Off | Override Snapchat config: JPEG quality 100, camera session/HD-mode/continuity flags, bypass ad gate, highest FPS, early camera start |
| **SnapVault toasts** | `vault_toasts` | On | Show saved-item toast notifications |
| **HTML transcript export** | `bc_html_export` | On | Export saved MessageVault rows as an offline readable HTML transcript |
| **Reverse image search** | `bc_reverse_image_search` | Off | Open an image URL in Google Lens, TinEye, SauceNAO or Yandex from Tools |

### Messages pack options (46)

| Option | Key | Default | Description |
|---|---|---|---|
| **Keep deleted messages** | `keep_deleted_msgs` | On | Log messages Snapchat marks deleted |
| **Restore deleted in chat** | `restore_deleted_msgs` | On | Put originals back on deleted bubbles |
| **Deleted marker** | `msg_deleted_prefix` | On | Prefix restored chat text with [deleted] |
| **Bypass action restrictions** | `bypass_msg_actions` | On | Keep save + react on restricted messages |
| **Unsaveable outgoing** | `unsaveable_messages` | Off | Outgoing messages use SavePolicy PROHIBITED |
| **Free snap timer** | `disable_snap_mode_restrictions` | Off | Lift custom snap-mode duration limits |
| **Unlimited snap view** | `unlimited_snap_view` | Off | Remove built SNAP view timer |
| **Streak expiry alert** | `streak_alert` | Off | Notify with exact hours left when a streak expires within 24 h |
| **Send override** | `send_override` | Off | Apply emoji/text transforms to Snapchat's own outgoing chats |
| **Hold chat scroll position** | `prevent_message_list_scroll` | Off | Stop the message list forcing auto-scroll to newest |
| **Auto mark as read** | `auto_read` | Off | Mark incoming chats/snaps read natively (off with ghost reads) |
| **Auto open snaps** | `auto_open_snaps` | Off | Send native READ update for incoming snaps |
| **Auto reply** | `auto_reply` | Off | Reply to incoming chats with a configured text + cooldown |
| **Auto delete sent messages** | `auto_delete_sent` | Off | Erase outgoing messages natively after a short delay |
| **Double tap chat action** | `double_tap_chat_action` | Off | Double-tap a chat item to copy its text and mark it read (suppresses reply camera) |
| **Convert message edit (local)** | `convert_message_edit` | Off | Locally convert recent SNAP messages to external media in chat and restore the original bytes |
| **Better transcript** | `better_transcript` | Off | Override ASR language model/UI language for voice note transcripts |
| **Pin conversations** | `pin_conversations` | Off | Force pinned feeds and remember pin status for selected chats |
| **Chat row message preview** | `friend_feed_preview` | Off | Show the latest kept message under each chat row |
| **Conversation toolbox** | `conversation_toolbox` | Off | Native per-chat dialog: clear history, message vault and chat id lookup |
| **Instant translation** | `instant_translation` | Off | Translate kept CHAT text on the fly via translate.googleapis.com before the bubble renders |
| **Friend notes** | `friend_notes` | Off | Local per-friend notes shown as a pill on chat rows (no server sync) |
| **Message indicators** | `message_indicators` | Off | Badge latest message flags (snap, quoted, bundle, poll, audio, note…) on chat rows |
| **Unlock group chats** | `remove_groups_locked` | On | Ignore locked state on groups |
| **Hide streak restore** | `hide_streak_restore` | On | Hide expired streak restore prompts |
| **Prevent forced logout** | `prevent_forced_logout` | On | Ignore server forced-logout broadcasts |
| **Restore deleted from log** | `restore_from_db` | On | Rebuild deleted chat text from the local DB |
| **Force messages saveable** | `force_msg_saveable` | Off | Saveable action only (master off) |
| **Force messages reactable** | `force_msg_reactable` | Off | Reactable action only (master off) |
| **Log text messages only** | `log_only_text` | Off | Message vault ignores snaps and media |
| **Skip STATUS in log** | `log_skip_status` | Off | Don't log STATUS system entries |
| **Prevent message sending** | `prevent_message_sending` | Off | Block outgoing messages from being sent |
| **Meo passcode bypass** | `meo_passcode_bypass` | Off | Accept any passcode in Meo chats |
| **Bypass video length restriction** | `bypass_video_length` | Off | Lift memories picker clip and snap duration caps |
| **Disable replay in friend feed** | `disable_replay_in_ff` | Off | Replace replay requests with the action menu |
| **Custom streak expiration** | `custom_streak_format` | Off | Show streak time left as 5🔥 2h 15m instead of hourglass emoji |
| **Strip emojis on send** | `emoji_strip_send` | Off | Remove emojis from native sent messages |
| **Shortcode emojis on send** | `emoji_shortcodes_send` | Off | Replace common emojis with :codes: on send |
| **Clean invisible chars on send** | `emoji_clean_invisible` | Off | Strip zero-width and bidi control characters |
| **Normalize fancy text on send** | `text_normalize_nfkc` | Off | NFKC-normalize fullwidth and ligature text |
| **Expand :shortcodes: on send** | `emoji_expand_shortcodes_send` | Off | Turn :fire: :heart: codes into emoji on send |
| **Custom emoji map on send** | `custom_emoji_on` | Off | Replace emojis using your JSON map on send |
| **Neutralize emoji skin tones** | `emoji_neutral_tone` | Off | Strip Fitzpatrick skin tone modifiers on send |
| **Custom emoji map in app text** | `snap_ui_emoji_on` | Off | Apply your emoji JSON map to displayed Snapchat text |
| **Strip emojis from app text** | `snap_ui_emoji_strip` | Off | Hide emoji characters in displayed Snapchat text |
| **Emoji image rendering** | `custom_emoji_images_on` | Off | Draw built-in/external PNG emoji as images in app text |

### Privacy pack options (33)

| Option | Key | Default | Description |
|---|---|---|---|
| **Ghost read receipts** | `hide_reads` | Off | Don't send opened or read receipts |
| **Ghost save alerts** | `hide_save_events` | Off | No save, screenshot or replay alerts |
| **Ghost typing** | `hide_typing` | Off | Don't send typing indicators |
| **Hide active presence** | `hide_presence` | Off | Hide enter / exit chat presence |
| **Ghost legacy typing** | `hide_typing_legacy` | Off | Hide legacy typing notifications only |
| **Ghost presence typing** | `hide_typing_valdi` | Off | Hide Valdi typing events only |
| **Ghost chat reads only** | `hide_reads_chat` | Off | Hide displayedMessages receipts only |
| **Ghost media views only** | `hide_reads_media` | Off | Hide mediaMessagesDisplayed receipts only |
| **Drop READ updates** | `hide_upd_read` | Off | Drop READ message updates only |
| **Drop RELEASE updates** | `hide_upd_release` | Off | Drop RELEASE message updates only |
| **Drop SAVE updates** | `hide_upd_save` | Off | Drop SAVE message updates only |
| **Drop UNSAVE updates** | `hide_upd_unsave` | Off | Drop UNSAVE message updates only |
| **Drop SCREENSHOT updates** | `hide_upd_screenshot` | Off | Drop SCREENSHOT updates only |
| **Drop SCREEN_RECORD updates** | `hide_upd_scrnrec` | Off | Drop SCREEN_RECORD updates only |
| **Drop REPLAY updates** | `hide_upd_replay` | Off | Drop REPLAY message updates only |
| **Block screenshot callback** | `hide_capture_screenshot` | Off | Neutralise Android screenshot callback only |
| **Block recording callback** | `hide_capture_record` | Off | Neutralise screen-recording callback only |
| **Ghost enter-chat presence** | `hide_presence_enter` | Off | Drop enterConversation presence only |
| **Ghost exit-chat presence** | `hide_presence_exit` | Off | Drop exitConversation presence only |
| **Screen Shield** | `secure_window` | Off | FLAG_SECURE blocks capture and recents |
| **Block analytics uploads** | `block_analytics` | On | Stop Blizzard analytics windows |
| **Keep screen awake** | `keep_screen_on` | Off | Keep display on while viewing snaps |
| **Disable Custom Tabs** | `disable_custom_tabs` | Off | Open links without binding Chrome Custom Tabs |
| **Disable GMS dialogs** | `disable_gms_dialogs` | Off | Suppress Google Play Services error dialogs |
| **Disable telecom framework** | `disable_telecom_framework` | Off | Skip Jetpack Telecom registration |
| **Hide active music** | `hide_active_music` | Off | Report no music playing to presence widgets |
| **Prevent forced keyboard** | `prevent_forced_keyboard` | Off | Block chat:showKeyboard auto-open requests |
| **Edit text override** | `edit_text_override` | Off | Remove input length caps and allow multiline |
| **AppLock** | `app_lock` | Off | Require a PIN before Snapchat opens |
| **Device Spoofer (Build fields)** | `device_spoofer` | Off | Rewrite android.os.Build model/manufacturer/brand/device/product/fingerprint fields + app-side Android ID and installer package reads in-process |
| **Disable permission requests** | `auto_grant_permissions` | Off | Auto-answer Snapchat runtime permission requests as granted without system dialogs and short-circuit app permission checks (s4h/a, xla1/b; system checks still apply) |
| **Stealth mode indicator** | `stealth_indicator` | Off | Show a ghost badge on chats while stealth is on |
| **Crash-loop safe mode** | `crash_safe_mode` | On | Pause optional effects automatically after three Snapchat starts within 45 seconds |

### Rename app label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **App label** | `appLabel` | Current | New display name shown in the launcher, or 'Current' to keep it. |

### Spoof install source options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Install source** | `installer` | Google Play Store | The installer package to report. Choices: Google Play Store, Aurora Store, Samsung Galaxy Store, F-Droid, Amazon Appstore, Huawei AppGallery, Xiaomi GetApps, ADB / sideload. |

### Strip sensitive permissions options (10)

| Option | Key | Default | Description |
|---|---|---|---|
| **Location** | `location` | On |  |
| **Contacts &amp; accounts** | `contacts` | On |  |
| **SMS &amp; call log** | `smsCallLog` | On |  |
| **Phone** | `phone` | On |  |
| **Camera &amp; microphone** | `cameraMic` | Off |  |
| **Storage / media** | `storage` | Off |  |
| **Sensors &amp; activity** | `sensors` | On |  |
| **Calendar** | `calendar` | On |  |
| **Nearby devices** | `nearby` | On |  |
| **Notifications** | `notifications` | Off |  |

### Themes & Look pack options (28)

| Option | Key | Default | Description |
|---|---|---|---|
| **Theme** | `theme_mode` | Light | Light, dark or AMOLED black Choices: Light, Dark, AMOLED. |
| **App language (English / Türkçe)** | `app_language` | English | Patch option English / Türkçe: translates Snapchat's entire native UI and ChapChap menus, feature titles, dialogs, rules and injected rows (saved in-app choice overrides it) Choices: English, Türkçe. |
| **Accent color** | `accent` | Snapchat yellow | Accent for switches, chips and highlights Choices: Snapchat yellow, Blue, Mint, Pink, Amber, Violet, Cyan, Red. |
| **Material You 3** | `material_you` | Off | Dynamic M3 palette from Android wallpaper colors |
| **Panel blur** | `blur_enabled` | On | Blur behind the SnapTweaks panel |
| **Custom JSON theme** | `custom_theme_on` | Off | Use colors from your JSON theme |
| **Appearance bootstrap override** | `bootstrap_appearance` | Off | Client bootstrap theme applied on next launch Choices: Off, Always light, Always dark. |
| **UI font** | `font_choice` | Sans | Font family for the SnapTweaks menu Choices: Sans, Serif, Monospace, Condensed, Cursive. |
| **Reduce motion** | `reduce_motion` | Off | Skip panel slide and fade animations |
| **Compact rows** | `compact_rows` | Off | Tighter feature rows, more per screen |
| **Dim behind panel** | `panel_dim` | On | Darken Snapchat behind the panel |
| **Hub progress bar** | `show_progress` | On | Show active-count progress bar on hub |
| **Category blurbs** | `show_cat_blurb` | On | Show blurbs on hub category cards |
| **Tool descriptions** | `show_tool_desc` | On | Show one-line descriptions in Tools |
| **Detail version badge** | `show_version_badge` | On | Show vX.Y.Z pill on detail screens |
| **Toggle bounce** | `anim_toggle_bounce` | On | Scale bounce when flipping a switch |
| **Reopen last screen** | `reopen_last_screen` | Off | Panel reopens where you left it |
| **Performance mode** | `performance_mode` | Off | Skip panel blur, slide animations and wallpaper; keep cards solid for maximum speed |
| **Custom in-app branding** | `bc_inapp_branding` | Off | Use your own hub title and subtitle; edit the strings in Extensions &amp; Styling |
| **Panel wallpaper** | `bc_panel_wallpaper` | Off | Gradient backdrop behind the ChapChap panel; cards become slightly translucent Choices: Off, Aurora, Midnight, Ember, Ocean, Sunset. |
| **Panel animation** | `anim_speed` | Smooth | Transition speed for the menu Choices: Off, Smooth, Snappy. |
| **Snapchat app theme (internal)** | `app_night_mode` | Off (Snapchat setting) | Writes Snapchat's own Appearance store; restart Snapchat to apply Choices: Off (Snapchat setting), Light, Dark, Match system, Dark Blue, Dark Mint, Dark Pink, Dark Purple, Light Blue, Light Mint, Light Pink, Light Purple, Light Yellow. |
| **Global app theme preset** | `app_theme` | Off | One-tap palette for all of Snapchat: tint, filter, window and bars Choices: Off, AMOLED Noir, Warm Sepia, Midnight Blue, Emerald, Rose Quartz, Cyberpunk, Mono Ink. |
| **Global Snapchat tint** | `global_tint` | Off | Client-side color filter over all of Snapchat Choices: Off, Warm, Cool, Night dim, Green. |
| **Global render filter** | `global_filter` | Off | Full-window render filter: grayscale, sepia, invert Choices: Off, Grayscale, Sepia, Invert, Night blue. |
| **Snapchat window background** | `window_bg` | Off | Theme color for Snapchat activity window surfaces Choices: Off, Black, Navy, Charcoal, Accent. |
| **Snapchat system bars** | `window_chrome` | Off | Theme status and navigation bar colors Choices: Off, Black, Accent, Dark grey. |
| **Glass tab switcher** | `liquid_glass_navbar` | On | Floating frosted-glass capsule behind Snapchat's bottom tab bar (experimental, toggles live) |

### Toast on launch options (2)

| Option | Key | Default | Description |
|---|---|---|---|
| **Toast message** | `message` | Patched build | Text shown at launch (max 120 chars). |
| **Long duration** | `longDuration` | Off | Show the toast for longer. |

---
