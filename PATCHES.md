# Patches

> Generated from `patches-list.json` — **v1.0.0-dev.12** (`dev`) · **449 patches** · **436 options** across **1 app** · back to [README](README.md)

---

## Snapchat (com.snapchat.android)

**Supported versions:** `14.37.0.56` `14.33.1.0`

| Patch | Description | Options (436) |
|---|---|---|
| **Accent color** | Accent for switches, chips and highlights | • Accent color |
| **Account switcher / backup** | Backup + restore Snapchat shared_prefs/databases/small files to/from app external storage (SnapTweaks settings preserved; no live login automation) | • Enabled |
| **Allow screen recording** | Lustx port: clears SurfaceView.setSecure so Snapchat surfaces can be captured by screen recorders. |  |
| **Allow screenshots** | Lustx port: clears FLAG_SECURE from Window.addFlags/setFlags calls so Snapchat windows allow screenshots. |  |
| **Allow text selection** | Lustx port: forces setTextIsSelectable/setLongClickable true so more text can be selected and copied. |  |
| **App language (English / Türkçe)** | Patch option English / Türkçe: translates Snapchat's entire native UI and ChapChap menus, feature titles, dialogs, rules and injected rows (saved in-app choice overrides it) | • App language (English / Türkçe) |
| **AppLock** | Require a PIN before Snapchat opens | • Enabled |
| **Appearance bootstrap override** | Client bootstrap theme applied on next launch | • Appearance bootstrap override |
| **Auto Spotlight** | Background loop every 2-3 min: download newest trending video + description, post natively to Spotlight with Share to Story off | • Enabled |
| **Auto delete sent messages** | Erase outgoing messages natively after a short delay | • Enabled |
| **Auto mark as read** | Mark incoming chats/snaps read natively (off with ghost reads) | • Enabled |
| **Auto open snaps** | Send native READ update for incoming snaps | • Enabled |
| **Auto reply** | Reply to incoming chats with a configured text + cooldown | • Enabled |
| **Auto-sender jitter** | Randomize delay between spam sends | • Enabled |
| **Auto-sender numbering** | Append #1, #2... to each spam message | • Enabled |
| **Auto-sender retry** | Retry a failed native send once | • Enabled |
| **Auto-sender uppercase** | Send spam messages in UPPERCASE | • Enabled |
| **Better transcript** | Override ASR language model/UI language for voice note transcripts | • Enabled |
| **Block analytics uploads** | Stop Blizzard analytics windows | • Enabled |
| **Block chat ad request only** | Chat ad delegate NOTFOUND without Remove ads | • Enabled |
| **Block recording callback** | Neutralise screen-recording callback only | • Enabled |
| **Block screenshot callback** | Neutralise Android screenshot callback only | • Enabled |
| **Bypass action restrictions** | Keep save + react on restricted messages | • Enabled |
| **Bypass screenshot detection** | Lustx port: blocks MediaStore ContentObserver and FileObserver screenshot detection callbacks. | • Block MediaStore observers<br>• Block file observers |
| **Bypass video length restriction** | Lift memories picker clip and snap duration caps | • Enabled |
| **COF Override (config booleans)** | Force listed Snapchat config IDs true (or !ID false) on config providers fqh.A/a and hxf.A/a | • Enabled |
| **Call recorder (mic/speaker)** | Record call audio from VOICE_CALL -&gt; VOICE_COMMUNICATION -&gt; MIC while a call is off-hook; 5 s self-test; saves WAV to Music/SnapTweaks/CallRecordings (remote party depends on routing) | • Enabled |
| **Camera &amp; config optimization** | Override Snapchat config: JPEG quality 100, camera session/HD-mode/continuity flags, bypass ad gate, highest FPS, early camera start | • Enabled |
| **Camera &amp; upload quality max** | Force media upload quality LEVEL_MAX and high-bitrate transcoding | • Enabled |
| **Category blurbs** | Show blurbs on hub category cards | • Enabled |
| **ChapChap Valdi host routing** | Adds the compiled ChapChap Valdi module asset for in-host Valdi subscreen navigation |  |
| **ChapChap branding** | Replaces Snapchat launcher icon with the ChapChap yellow ghost icon and injects login branding assets |  |
| **Chat row message preview** | Show the latest kept message under each chat row | • Enabled |
| **Chat row snap preview** | Show the latest SnapVault-saved snap image as a thumbnail on chat rows whose newest message is a Snap | • Enabled |
| **Chat wallpaper downloader** | Decrypt conversation chat wallpapers (AES-256-CBC) and save to Pictures/SnapTweaks/ChatWallpapers | • Enabled |
| **Clean clipboard links** | Strip tracking params from copied links | • Enabled |
| **Clean invisible chars on send** | Strip zero-width and bidi control characters | • Enabled |
| **Compact rows** | Tighter feature rows, more per screen | • Enabled |
| **Conversation toolbox** | Native per-chat dialog: clear history, message vault and chat id lookup | • Enabled |
| **Convert message edit (local)** | Locally convert recent SNAP messages to external media in chat and restore the original bytes | • Enabled |
| **Crash-loop safe mode** | Pause optional effects automatically after three Snapchat starts within 45 seconds | • Enabled |
| **Custom JSON theme** | Use colors from your JSON theme | • Enabled |
| **Custom emoji map in app text** | Apply your emoji JSON map to displayed Snapchat text | • Enabled |
| **Custom emoji map on send** | Replace emojis using your JSON map on send | • Enabled |
| **Custom in-app branding** | Use your own hub title and subtitle; edit the strings in Extensions &amp; Styling | • Enabled |
| **Custom streak expiration** | Show streak time left as 5🔥 2h 15m instead of hourglass emoji | • Enabled |
| **Debug view inspector** | Expose view ids and text via accessibility | • Enabled |
| **Default volume controls** | Let volume keys control system volume | • Enabled |
| **Deleted marker** | Prefix restored chat text with [deleted] | • Enabled |
| **Deleted messages** | Keeps deleted/erased chat messages: hooks both com.snapchat.client.messaging.Message constructors so original MessageContent/MessageMetadata are cached and restored when Snapchat builds the deleted placeholder (text bubbles get a [deleted] marker), and logs messages locally for the Message vault viewer. Runtime switch: Tools → Keep deleted messages. |  |
| **Detail version badge** | Show vX.Y.Z pill on detail screens | • Enabled |
| **Developer mode** | Unlock config JSON export, import and diagnostics | • Enabled |
| **Device Spoofer (Build fields)** | Rewrite android.os.Build model/manufacturer/brand/device/product/fingerprint fields + app-side Android ID and installer package reads in-process | • Enabled |
| **Dim behind panel** | Darken Snapchat behind the panel | • Enabled |
| **Disable Custom Tabs** | Open links without binding Chrome Custom Tabs | • Enabled |
| **Disable GMS dialogs** | Suppress Google Play Services error dialogs | • Enabled |
| **Disable Memories Snap feed** | Block the Camera Memories feed entry | • Enabled |
| **Disable SSL pinning** | Disables Snapchat's certificate pinning so a user-installed proxy CA (mitmproxy, Burp, HTTP Toolkit) can decrypt traffic: native Cronet gets no CertPins and the built-in 'disable SSL cert validation for testing' flag, OkHttp CertificatePinner.check becomes a no-op, and network_security_config trusts user certificates in base-config. |  |
| **Disable ads** | Blocks Stories/Spotlight/Chat feed ad insertion and removes the advertising ID permissions (runtime switch: SnapTweaks → Home → Remove ads). Also hosts the Blizzard upload short-circuit, which is driven by its own 'Block analytics uploads' switch. |  |
| **Disable confirmation dialogs** | Auto-confirm Snapchat erase/remove/block/clear dialogs | • Enabled |
| **Disable location** | Removes location permissions and reports no usable location provider. Conflicts with Fake Traveler — leave off to use the map or location spoofer. |  |
| **Disable permission requests** | Auto-answer Snapchat runtime permission requests as granted without system dialogs and short-circuit app permission checks (s4h/a, xla1/b; system checks still apply) | • Enabled |
| **Disable replay in friend feed** | Replace replay requests with the action menu | • Enabled |
| **Disable telecom framework** | Skip Jetpack Telecom registration | • Enabled |
| **Double tap chat action** | Double-tap a chat item to copy its text and mark it read (suppresses reply camera) | • Enabled |
| **Drop READ updates** | Drop READ message updates only | • Enabled |
| **Drop RELEASE updates** | Drop RELEASE message updates only | • Enabled |
| **Drop REPLAY updates** | Drop REPLAY message updates only | • Enabled |
| **Drop SAVE updates** | Drop SAVE message updates only | • Enabled |
| **Drop SCREENSHOT updates** | Drop SCREENSHOT updates only | • Enabled |
| **Drop SCREEN_RECORD updates** | Drop SCREEN_RECORD updates only | • Enabled |
| **Drop UNSAVE updates** | Drop UNSAVE message updates only | • Enabled |
| **Edit text override** | Remove input length caps and allow multiline | • Enabled |
| **Emoji image rendering** | Draw built-in/external PNG emoji as images in app text | • Enabled |
| **Expand :shortcodes: on send** | Turn :fire: :heart: codes into emoji on send | • Enabled |
| **Extra features** | Extra runtime-gated tweaks: disable Custom Tabs, GMS dialogs, Memories Snap feed, Telecom registration, forced keyboard, replay-in-feed and forced volume controls; hide active music; Meo passcode bypass; video length bypass; infinite story boost; no friend score delay; block outgoing sends. |  |
| **Fake Snapscore** | hollowify port: visually replaces the Snapscore number shown on your own profile and in the 'Your Snapscore' pill dialog with a custom value (Tools → Snapscore → Fake Snapscore). Display-only and local to this device: your real Snapscore is stored server-side and is not changed, other people still see your real score. Runtime switch: Fake Snapscore. |  |
| **Fake Snapscore (toggle)** | Show a custom score on your own profile | • Enabled |
| **Fake Snapstreak** | Show a custom streak count on your profile | • Enabled |
| **Fake Traveler** | Non-root mock GPS with a Snap Map globe button (Teleport, Routes, Schedules, Instant reset), place/coordinate search, saved places, OSRM road routes, accuracy control and auto-resume after reboot. Adds ACCESS_MOCK_LOCATION; select Snapchat (or Snapchat Clone) under Developer options â†’ Select mock location app, then open SnapTweaks â†’ Travel. Conflicts with Disable location. |  |
| **First-run battery prompt** | Show the battery optimization prompt once | • Enabled |
| **Force messages reactable** | Reactable action only (master off) | • Enabled |
| **Force messages saveable** | Saveable action only (master off) | • Enabled |
| **Force refresh rate** | Lustx port: rewrites Snapchat's Surface.setFrameRate requests to a chosen 60/90/120 Hz target. | • Target refresh rate<br>• Patch Surface.setFrameRate() |
| **Free snap timer** | Lift custom snap-mode duration limits | • Enabled |
| **Friend notes** | Local per-friend notes shown as a pill on chat rows (no server sync) | • Enabled |
| **GMS support** | Keeps Google Play services intact and adds the com.google.android.gms package query (Android 11+ visibility). Works together with the signature spoof for GMS-backed login and APIs. |  |
| **Ghost chat reads only** | Hide displayedMessages receipts only | • Enabled |
| **Ghost enter-chat presence** | Drop enterConversation presence only | • Enabled |
| **Ghost exit-chat presence** | Drop exitConversation presence only | • Enabled |
| **Ghost legacy typing** | Hide legacy typing notifications only | • Enabled |
| **Ghost media views only** | Hide mediaMessagesDisplayed receipts only | • Enabled |
| **Ghost presence typing** | Hide Valdi typing events only | • Enabled |
| **Ghost read receipts** | Don't send opened or read receipts | • Enabled |
| **Ghost save alerts** | No save, screenshot or replay alerts | • Enabled |
| **Ghost typing** | Don't send typing indicators | • Enabled |
| **Glass tab switcher** | Floating frosted-glass capsule behind Snapchat's bottom tab bar (experimental, toggles live) | • Enabled |
| **Global Snapchat tint** | Client-side color filter over all of Snapchat | • Global Snapchat tint |
| **Global app theme preset** | One-tap palette for all of Snapchat: tint, filter, window and bars | • Global app theme preset |
| **Global render filter** | Full-window render filter: grayscale, sepia, invert | • Global render filter |
| **HTML transcript export** | Export saved MessageVault rows as an offline readable HTML transcript | • Enabled |
| **Hide 'Account Settings'** | Hide “Account Settings” | • Enabled |
| **Hide 'Add Friend'** | Hide “Add Friend” | • Enabled |
| **Hide 'Add to Favorites'** | Hide “Add to Favorites” | • Enabled |
| **Hide 'Add to Story'** | Hide “Add to Story” | • Enabled |
| **Hide 'Add'** | Hide “Add” | • Enabled |
| **Hide 'Added Me'** | Hide “Added Me” | • Enabled |
| **Hide 'All'** | Hide “All” | • Enabled |
| **Hide 'Allow'** | Hide “Allow” | • Enabled |
| **Hide 'Apply'** | Hide “Apply” | • Enabled |
| **Hide 'Are you sure?'** | Hide “Are you sure?” | • Enabled |
| **Hide 'Back'** | Hide “Back” | • Enabled |
| **Hide 'Best Friends'** | Hide “Best Friends” | • Enabled |
| **Hide 'Blocked'** | Hide “Blocked” | • Enabled |
| **Hide 'Calls'** | Hide “Calls” | • Enabled |
| **Hide 'Cancel Subscription'** | Hide “Cancel Subscription” | • Enabled |
| **Hide 'Cancel'** | Hide “Cancel” | • Enabled |
| **Hide 'Chat Settings'** | Hide “Chat Settings” | • Enabled |
| **Hide 'Chats'** | Hide “Chats” | • Enabled |
| **Hide 'Clear'** | Hide “Clear” | • Enabled |
| **Hide 'Close'** | Hide “Close” | • Enabled |
| **Hide 'Confirm'** | Hide “Confirm” | • Enabled |
| **Hide 'Continue'** | Hide “Continue” | • Enabled |
| **Hide 'Create Story'** | Hide “Create Story” | • Enabled |
| **Hide 'Create'** | Hide “Create” | • Enabled |
| **Hide 'Data Saver'** | Hide “Data Saver” | • Enabled |
| **Hide 'Decline'** | Hide “Decline” | • Enabled |
| **Hide 'Delete Account'** | Hide “Delete Account” | • Enabled |
| **Hide 'Delete'** | Hide “Delete” | • Enabled |
| **Hide 'Dismiss'** | Hide “Dismiss” | • Enabled |
| **Hide 'Display Name'** | Hide “Display Name” | • Enabled |
| **Hide 'Done'** | Hide “Done” | • Enabled |
| **Hide 'Edit Chat'** | Hide “Edit Chat” | • Enabled |
| **Hide 'Edit Snap'** | Hide “Edit Snap” | • Enabled |
| **Hide 'Edit'** | Hide “Edit” | • Enabled |
| **Hide 'Email Address'** | Hide “Email Address” | • Enabled |
| **Hide 'Email'** | Hide “Email” | • Enabled |
| **Hide 'Emoji'** | Hide “Emoji” | • Enabled |
| **Hide 'Everyone'** | Hide “Everyone” | • Enabled |
| **Hide 'Favorite'** | Hide “Favorite” | • Enabled |
| **Hide 'Favorites'** | Hide “Favorites” | • Enabled |
| **Hide 'Feedback'** | Hide “Feedback” | • Enabled |
| **Hide 'Filter'** | Hide “Filter” | • Enabled |
| **Hide 'Flash'** | Hide “Flash” | • Enabled |
| **Hide 'Friends Only'** | Hide “Friends Only” | • Enabled |
| **Hide 'Friends'** | Hide “Friends” | • Enabled |
| **Hide 'Friendship Profile'** | Hide “Friendship Profile” | • Enabled |
| **Hide 'Get Started'** | Hide “Get Started” | • Enabled |
| **Hide 'Ghost Mode'** | Hide “Ghost Mode” | • Enabled |
| **Hide 'Got It'** | Hide “Got It” | • Enabled |
| **Hide 'Group Chat'** | Hide “Group Chat” | • Enabled |
| **Hide 'Group'** | Hide “Group” | • Enabled |
| **Hide 'Groups'** | Hide “Groups” | • Enabled |
| **Hide 'Help'** | Hide “Help” | • Enabled |
| **Hide 'Hide Story'** | Hide “Hide Story” | • Enabled |
| **Hide 'Hide'** | Hide “Hide” | • Enabled |
| **Hide 'Ignore'** | Hide “Ignore” | • Enabled |
| **Hide 'Install'** | Hide “Install” | • Enabled |
| **Hide 'Invite via'** | Hide “Invite via” | • Enabled |
| **Hide 'Invite'** | Hide “Invite” | • Enabled |
| **Hide 'Join'** | Hide “Join” | • Enabled |
| **Hide 'Later'** | Hide “Later” | • Enabled |
| **Hide 'Learn More'** | Hide “Learn More” | • Enabled |
| **Hide 'Leave Group'** | Hide “Leave Group” | • Enabled |
| **Hide 'Leave'** | Hide “Leave” | • Enabled |
| **Hide 'Lens'** | Hide “Lens” | • Enabled |
| **Hide 'Location'** | Hide “Location” | • Enabled |
| **Hide 'Login'** | Hide “Login” | • Enabled |
| **Hide 'Mute Story'** | Hide “Mute Story” | • Enabled |
| **Hide 'My Friends'** | Hide “My Friends” | • Enabled |
| **Hide 'Name'** | Hide “Name” | • Enabled |
| **Hide 'New Reactions'** | Hide “New Reactions” | • Enabled |
| **Hide 'Next'** | Hide “Next” | • Enabled |
| **Hide 'No Thanks'** | Hide “No Thanks” | • Enabled |
| **Hide 'Not Now'** | Hide “Not Now” | • Enabled |
| **Hide 'OK'** | Hide “OK” | • Enabled |
| **Hide 'Open Settings'** | Hide “Open Settings” | • Enabled |
| **Hide 'Open in Browser'** | Hide “Open in Browser” | • Enabled |
| **Hide 'Open'** | Hide “Open” | • Enabled |
| **Hide 'Options'** | Hide “Options” | • Enabled |
| **Hide 'Password'** | Hide “Password” | • Enabled |
| **Hide 'Pause'** | Hide “Pause” | • Enabled |
| **Hide 'Phone Number'** | Hide “Phone Number” | • Enabled |
| **Hide 'Play'** | Hide “Play” | • Enabled |
| **Hide 'Privacy Settings'** | Hide “Privacy Settings” | • Enabled |
| **Hide 'Privacy'** | Hide “Privacy” | • Enabled |
| **Hide 'Profile'** | Hide “Profile” | • Enabled |
| **Hide 'Public'** | Hide “Public” | • Enabled |
| **Hide 'Remind Me'** | Hide “Remind Me” | • Enabled |
| **Hide 'Remove from Favorites'** | Hide “Remove from Favorites” | • Enabled |
| **Hide 'Remove'** | Hide “Remove” | • Enabled |
| **Hide 'Report a Problem'** | Hide “Report a Problem” | • Enabled |
| **Hide 'Reset Password'** | Hide “Reset Password” | • Enabled |
| **Hide 'Restore'** | Hide “Restore” | • Enabled |
| **Hide 'Save to Camera Roll'** | Hide “Save to Camera Roll” | • Enabled |
| **Hide 'Scan Snapcode'** | Hide “Scan Snapcode” | • Enabled |
| **Hide 'Scan'** | Hide “Scan” | • Enabled |
| **Hide 'Security'** | Hide “Security” | • Enabled |
| **Hide 'Send Feedback'** | Hide “Send Feedback” | • Enabled |
| **Hide 'Send To'** | Hide “Send To” | • Enabled |
| **Hide 'Share Profile'** | Hide “Share Profile” | • Enabled |
| **Hide 'Share Story'** | Hide “Share Story” | • Enabled |
| **Hide 'Show More'** | Hide “Show More” | • Enabled |
| **Hide 'Skip'** | Hide “Skip” | • Enabled |
| **Hide 'Snap'** | Hide “Snap” | • Enabled |
| **Hide 'Snapchat Support'** | Hide “Snapchat Support” | • Enabled |
| **Hide 'Snapchat'** | Hide “Snapchat” | • Enabled |
| **Hide 'Sound'** | Hide “Sound” | • Enabled |
| **Hide 'Status'** | Hide “Status” | • Enabled |
| **Hide 'Stickers'** | Hide “Stickers” | • Enabled |
| **Hide 'Story'** | Hide “Story” | • Enabled |
| **Hide 'Take a Snap'** | Hide “Take a Snap” | • Enabled |
| **Hide 'Theme'** | Hide “Theme” | • Enabled |
| **Hide 'Try Again'** | Hide “Try Again” | • Enabled |
| **Hide 'Unblock'** | Hide “Unblock” | • Enabled |
| **Hide 'Unmute Story'** | Hide “Unmute Story” | • Enabled |
| **Hide 'Unreplied'** | Hide “Unreplied” | • Enabled |
| **Hide 'Unsave'** | Hide “Unsave” | • Enabled |
| **Hide 'Update Now'** | Hide “Update Now” | • Enabled |
| **Hide 'Update'** | Hide “Update” | • Enabled |
| **Hide 'Upload'** | Hide “Upload” | • Enabled |
| **Hide 'Username'** | Hide “Username” | • Enabled |
| **Hide 'Video Call'** | Hide “Video Call” | • Enabled |
| **Hide 'View All'** | Hide “View All” | • Enabled |
| **Hide 'View More'** | Hide “View More” | • Enabled |
| **Hide 'View'** | Hide “View” | • Enabled |
| **Hide 'Voice Call'** | Hide “Voice Call” | • Enabled |
| **Hide 'Watch'** | Hide “Watch” | • Enabled |
| **Hide 'Yes'** | Hide “Yes” | • Enabled |
| **Hide 'You'** | Hide “You” | • Enabled |
| **Hide 'Zoom'** | Hide “Zoom” | • Enabled |
| **Hide 1x speed label** | Hide “1x” | • Enabled |
| **Hide AI Generated labels** | Hide “AI Generated” | • Enabled |
| **Hide AI Lens button** | Hide “AI Lens” | • Enabled |
| **Hide AI chat rows only** | AI_ROW pattern without the master switch | • Enabled |
| **Hide AI features** | Hide AI rows, chips and AI upsells | • Enabled |
| **Hide AI-generated labels** | Hide “AI-generated” | • Enabled |
| **Hide Accepted labels** | Hide “Accepted” | • Enabled |
| **Hide Add Friends buttons** | Hide “Add Friends” | • Enabled |
| **Hide Added labels** | Hide “Added” | • Enabled |
| **Hide Added-by labels** | Hide “Added by” labels | • Enabled |
| **Hide Best Friends chip** | Hide the Best Friends filter chip | • Enabled |
| **Hide Birthday labels** | Hide “Birthday” | • Enabled |
| **Hide Bitmoji labels** | Hide “Bitmoji” | • Enabled |
| **Hide Block action** | Hide “Block” | • Enabled |
| **Hide Calls chip** | Hide the Calls filter chip | • Enabled |
| **Hide Camera Reply pills** | Hide “Camera Reply” | • Enabled |
| **Hide Camera Roll labels** | Hide “Camera Roll” | • Enabled |
| **Hide Camera tab label** | Hide “Camera” | • Enabled |
| **Hide Chat History** | Hide “Chat History” | • Enabled |
| **Hide Chat Reply action** | Hide “Chat Reply” | • Enabled |
| **Hide Chat colour row** | Hide “Chat colour” | • Enabled |
| **Hide Chat tab label** | Hide “Chat” | • Enabled |
| **Hide Clear Chat action** | Hide “Clear Chat” | • Enabled |
| **Hide Community labels** | Hide “Community” | • Enabled |
| **Hide Copy Link** | Hide “Copy Link” | • Enabled |
| **Hide Copy action** | Hide “Copy” | • Enabled |
| **Hide Create Group** | Hide “Create Group” | • Enabled |
| **Hide Delete Chat action** | Hide “Delete Chat” | • Enabled |
| **Hide Delivered receipts** | Hide “Delivered” labels | • Enabled |
| **Hide Discover labels** | Hide “Discover” | • Enabled |
| **Hide Double-tap to reply** | Hide “Double-tap to reply” | • Enabled |
| **Hide Download labels** | Hide “Download” | • Enabled |
| **Hide Edit Profile** | Hide “Edit Profile” | • Enabled |
| **Hide Explore labels** | Hide “Explore” | • Enabled |
| **Hide Filters labels** | Hide “Filters” | • Enabled |
| **Hide Find Friends labels** | Hide “Find Friends” | • Enabled |
| **Hide Forward message action** | Hide “Forward message” | • Enabled |
| **Hide Free Trial labels** | Hide “Free Trial” | • Enabled |
| **Hide Friend Request labels** | Hide “Friend Request” | • Enabled |
| **Hide Friendships are Private** | Hide “Friendships are Private” | • Enabled |
| **Hide Games chip** | Hide the Games filter chip | • Enabled |
| **Hide Generate song action** | Hide “Generate song” | • Enabled |
| **Hide Group Members header** | Hide “Group Members” | • Enabled |
| **Hide Groups chip** | Hide the Groups filter chip | • Enabled |
| **Hide Invite Friends labels** | Hide “Invite Friends” | • Enabled |
| **Hide Joined labels** | Hide “Joined” | • Enabled |
| **Hide Keep in Chat** | Hide “Keep in Chat” | • Enabled |
| **Hide Left labels** | Hide “Left” | • Enabled |
| **Hide Lenses labels** | Hide “Lenses” | • Enabled |
| **Hide Log Out buttons** | Hide “Log Out” | • Enabled |
| **Hide ME sender label** | Hide “ME” | • Enabled |
| **Hide Manage Subscription** | Hide “Manage Subscription” | • Enabled |
| **Hide Map tab** | Remove Map from the bottom bar | • Enabled |
| **Hide Map tab label** | Hide “Map” | • Enabled |
| **Hide Memories label** | Hide “Memories” | • Enabled |
| **Hide More Options** | Hide “More Options” | • Enabled |
| **Hide Mute Chat action** | Hide “Mute Chat” | • Enabled |
| **Hide My AI chip** | Hide the My AI filter chip | • Enabled |
| **Hide My AI row** | Remove My AI from the chat list | • Enabled |
| **Hide My Stories labels** | Hide “My Stories” | • Enabled |
| **Hide My Story labels** | Hide “My Story” | • Enabled |
| **Hide Near me chip** | Hide the Near me filter chip | • Enabled |
| **Hide Nearby labels** | Hide “Nearby” | • Enabled |
| **Hide New Chat labels** | Hide “New Chat” | • Enabled |
| **Hide New Friend labels** | Hide “New Friend” | • Enabled |
| **Hide New Group** | Hide “New Group” | • Enabled |
| **Hide New Reactions** | Hide the New Reactions banner | • Enabled |
| **Hide New Snap labels** | Hide “New Snap” | • Enabled |
| **Hide New chip** | Hide the New filter chip | • Enabled |
| **Hide Notifications label** | Hide “Notifications” | • Enabled |
| **Hide Opened receipts** | Hide “Opened” labels | • Enabled |
| **Hide Our Chat header** | Hide “Our Chat” | • Enabled |
| **Hide Outfit labels** | Hide “Outfit” | • Enabled |
| **Hide Pending labels** | Hide “Pending” | • Enabled |
| **Hide Pin Chat action** | Hide “Pin Chat” | • Enabled |
| **Hide Places labels** | Hide “Places” | • Enabled |
| **Hide Privacy Policy links** | Hide “Privacy Policy” | • Enabled |
| **Hide Public Profile row** | Hide “Public Profile” | • Enabled |
| **Hide Quick Add labels** | Hide “Quick Add” | • Enabled |
| **Hide Received-from previews** | Hide “Received from” labels | • Enabled |
| **Hide Remove Friend** | Hide “Remove Friend” | • Enabled |
| **Hide Reply labels** | Hide “Reply” | • Enabled |
| **Hide Report actions** | Hide “Report” | • Enabled |
| **Hide Restore Purchases** | Hide “Restore Purchases” | • Enabled |
| **Hide Save in Chat action** | Hide “Save in Chat” | • Enabled |
| **Hide Save labels** | Hide “Save” | • Enabled |
| **Hide Saved by labels** | Hide “Saved by” labels | • Enabled |
| **Hide Saved labels** | Hide “Saved” | • Enabled |
| **Hide Screen Recording labels** | Hide “Screen Recording” | • Enabled |
| **Hide Search labels** | Hide “Search” | • Enabled |
| **Hide Send labels** | Hide “Send” | • Enabled |
| **Hide Sent labels** | Hide “Sent” | • Enabled |
| **Hide Settings labels** | Hide “Settings” | • Enabled |
| **Hide Share labels** | Hide “Share” | • Enabled |
| **Hide Shared Stories** | Hide “Shared Stories” | • Enabled |
| **Hide Shared labels** | Hide “Shared” | • Enabled |
| **Hide Show transcript** | Hide “Show transcript” | • Enabled |
| **Hide Snap Code labels** | Hide “Snap Code” | • Enabled |
| **Hide Snap Map profile row** | Hide “Snap Map” | • Enabled |
| **Hide Snap Reply action** | Hide “Snap Reply” | • Enabled |
| **Hide Snapchat Plus labels** | Hide “Snapchat Plus” | • Enabled |
| **Hide Snapchat+ label** | Hide “Snapchat+” | • Enabled |
| **Hide Snapcode labels** | Hide “Snapcode” | • Enabled |
| **Hide Snapstreak labels** | Hide “Snapstreak” | • Enabled |
| **Hide Sounds labels** | Hide “Sounds” | • Enabled |
| **Hide Sponsored labels** | Hide “Sponsored” | • Enabled |
| **Hide Spotlight tab** | Remove Spotlight from the bottom bar | • Enabled |
| **Hide Spotlight tab label** | Hide “Spotlight” | • Enabled |
| **Hide Stories tab** | Remove Stories from the bottom bar | • Enabled |
| **Hide Stories tab label** | Hide “Stories” | • Enabled |
| **Hide Story Replies** | Hide “Story Replies” | • Enabled |
| **Hide Story Views** | Hide “Story Views” | • Enabled |
| **Hide Streak Restore prompts** | Hide “Streak Restore” | • Enabled |
| **Hide Streaks chip** | Hide the Streaks filter chip | • Enabled |
| **Hide Subscribe buttons** | Hide “Subscribe” | • Enabled |
| **Hide Support links** | Hide “Support” | • Enabled |
| **Hide TODAY labels** | Hide “TODAY” | • Enabled |
| **Hide Tap to load** | Hide “Tap to load” | • Enabled |
| **Hide Tap to view** | Hide “Tap to view” | • Enabled |
| **Hide Team Snapchat row** | Remove Team Snapchat from the chat list | • Enabled |
| **Hide Terms links** | Hide “Terms of Service” | • Enabled |
| **Hide Unmute action** | Hide “Unmute” | • Enabled |
| **Hide Unread filter chip** | Hide “Unread” | • Enabled |
| **Hide Unreplied chip** | Hide the Unreplied filter chip | • Enabled |
| **Hide Upgrade buttons** | Hide “Upgrade” | • Enabled |
| **Hide View Profile** | Hide “View Profile” | • Enabled |
| **Hide Viewed labels** | Hide “Viewed” | • Enabled |
| **Hide Wallpaper row** | Hide “Wallpaper” | • Enabled |
| **Hide Weather labels** | Hide “Weather” | • Enabled |
| **Hide Yesterday labels** | Hide “Yesterday” | • Enabled |
| **Hide active music** | Report no music playing to presence widgets | • Enabled |
| **Hide active presence** | Hide enter / exit chat presence | • Enabled |
| **Hide app icon** | Lustx port: hides Snapchat from the launcher by replacing LAUNCHER categories with DEFAULT. |  |
| **Hide call buttons** | Hide CallButtonsView and FriendActionButton action controls | • Enabled |
| **Hide extra Snapchat UI buttons** | Hide live-location, voice-record, sticker and story action buttons | • Enabled |
| **Hide friends from chat feed** | Hide chat rows matching your hidden-name list | • Enabled |
| **Hide member counts** | Hide “members” | • Enabled |
| **Hide premium upsells** | Hide Snapchat+ banners and sponsored labels | • Enabled |
| **Hide sponsored rows only** | Sponsored chat rows without the master | • Enabled |
| **Hide streak restore** | Hide expired streak restore prompts | • Enabled |
| **Hide upsell rows only** | Upsell chat rows without the master | • Enabled |
| **Hold chat scroll position** | Stop the message list forcing auto-scroll to newest | • Enabled |
| **Hollowify ports** | Direct ports from hollowify/PurrfectSnap: Prevent forced logout (drops forced broadcasts in ForcedLogoutBroadcastReceiver.onReceive), Bypass message action restrictions (forces mIsSaveable/mIsReactable on built MessageMetadata), Unsaveable outgoing messages (flips mSavePolicy to PROHIBITED in ConversationManager.sendMessageWithContent), Hide streak restore (clears mExpiredStreak in StreakMetadata.&lt;init&gt;), Disable snap mode restrictions (nulls mSelfDestructSnapDurationMs in SnapModeInfo.&lt;init&gt;), Remove groups locked status (sets Conversation.mLockedState to UNLOCKED) and Unlimited snap view time (SNAP content mediaAttributes proto edit in MessageVault). Runtime switches: SnapTweaks -&gt; Tools -&gt; Hollowify ports. |  |
| **Hub progress bar** | Show active-count progress bar on hub | • Enabled |
| **Infinite story boost** | Expire boost banners older than 24 hours | • Enabled |
| **Instant translation** | Translate kept CHAT text on the fly via translate.googleapis.com before the bubble renders | • Enabled |
| **Keep deleted messages** | Log messages Snapchat marks deleted | • Enabled |
| **Keep screen awake** | Keep display on while viewing snaps | • Enabled |
| **Link shortener** | Shorten an HTTP(S) link with is.gd or TinyURL after an explicit confirmation prompt | • Enabled |
| **Location spoofer** | Snap Map right rail (Valdi button): Teleport, Routes, Schedules, Instant reset | • Enabled |
| **Log text messages only** | Message vault ignores snaps and media | • Enabled |
| **Material You 3** | Dynamic M3 palette from Android wallpaper colors | • Enabled |
| **Meo passcode bypass** | Accept any passcode in Meo chats | • Enabled |
| **Message indicators** | Badge latest message flags (snap, quoted, bundle, poll, audio, note…) on chat rows | • Enabled |
| **Neutralize emoji skin tones** | Strip Fitzpatrick skin tone modifiers on send | • Enabled |
| **No friend score delay** | Drop the friend score refresh throttle | • Enabled |
| **Normalize fancy text on send** | NFKC-normalize fullwidth and ligature text | • Enabled |
| **Old Bitmoji selfie** | Rewrite 3D Bitmoji render URLs to old 3D/2D selfie URLs | • Old Bitmoji selfie |
| **Panel animation** | Transition speed for the menu | • Panel animation |
| **Panel blur** | Blur behind the SnapTweaks panel | • Enabled |
| **Panel wallpaper** | Gradient backdrop behind the ChapChap panel; cards become slightly translucent | • Panel wallpaper |
| **Performance mode** | Skip panel blur, slide animations and wallpaper; keep cards solid for maximum speed | • Enabled |
| **Pin conversations** | Force pinned feeds and remember pin status for selected chats | • Enabled |
| **Prevent forced keyboard** | Block chat:showKeyboard auto-open requests | • Enabled |
| **Prevent forced logout** | Ignore server forced-logout broadcasts | • Enabled |
| **Prevent message sending** | Block outgoing messages from being sent | • Enabled |
| **Privacy controls** | Ghost receipts, ghost typing, ghost capture and ghost presence: runtime switches (default off) that drop outgoing opened/read/viewed receipts, save/unsave/screenshot/screen-record/replay alerts, typing indicators, chat enter/exit presence signals and Android screenshot/screen-recording detection callbacks before Snapchat sends them. |  |
| **Profile picture downloader** | Capture profile header with PixelCopy and save the top-left avatar to Pictures/SnapTweaks/ProfilePictures | • Enabled |
| **Raw data inspector** | Show redacted local state, manifest patch defaults and recent vault rows as copyable JSON | • Enabled |
| **Reduce motion** | Skip panel slide and fade animations | • Enabled |
| **Refresh friend suggestions** | Add cache-buster + larger limit to suggestion requests | • Enabled |
| **Remove Games tab** | Shows the plain Camera icon and label in the center tab instead of Games. |  |
| **Remove Map tab** | Always removes the Map tab (static variant; the SnapTweaks menu toggle is runtime). |  |
| **Remove Spotlight tab** | Always removes the Spotlight tab (static variant; the SnapTweaks menu toggle is runtime). |  |
| **Remove Stories tab** | Always removes the Stories tab (static variant; the SnapTweaks menu toggle is runtime). |  |
| **Remove ads** | Block Stories, Spotlight and chat ads | • Enabled |
| **Rename app label** | Lustx port: sets a literal launcher name for Snapchat instead of the default app label. | • App label |
| **Reopen last screen** | Panel reopens where you left it | • Enabled |
| **Restore deleted from log** | Rebuild deleted chat text from the local DB | • Enabled |
| **Restore deleted in chat** | Put originals back on deleted bubbles | • Enabled |
| **Resume fake location** | Restore mock GPS after restart or boot | • Enabled |
| **Reverse image search** | Open an image URL in Google Lens, TinEye, SauceNAO or Yandex from Tools | • Enabled |
| **Save audio** | Auto-save audio | • Enabled |
| **Save photos** | Auto-save photos | • Enabled |
| **Save videos** | Auto-save videos | • Enabled |
| **Scheduled native sender** | Send chat messages on a background cadence | • Enabled |
| **Screen Shield** | FLAG_SECURE blocks capture and recents | • Enabled |
| **Send override** | Apply emoji/text transforms to Snapchat's own outgoing chats | • Enabled |
| **Shortcode emojis on send** | Replace common emojis with :codes: on send | • Enabled |
| **Show disclaimer** | Shows a one-time warning before the login screen: Snapchat has historically been unfriendly to modified apps, so only use accounts you do not care about. |  |
| **Skip STATUS in log** | Don't log STATUS system entries | • Enabled |
| **SnapTweaks Menu** | Adds the SnapTweaks glass control panel with runtime switches, appearance/SnapGlass settings, Fake Traveler, Ghost receipts, SnapVault browser, Auto-Snap scheduler hooks and web tools. Opens in-app from the gear injected next to Snapchat's header search icon (hollowify-style, no launcher icon, no floating overlay). |  |
| **SnapVault auto-save** | Enables SnapVault: watches Snapchat's cache for newly written photos/videos and copies them to Pictures/Movies â†’ SnapVault through MediaStore (toggle in SnapTweaks â†’ Home). |  |
| **SnapVault auto-save (toggle)** | Copy new cached media to SnapVault | • Enabled |
| **SnapVault toasts** | Show saved-item toast notifications | • Enabled |
| **Snapchat app theme (internal)** | Writes Snapchat's own Appearance store; restart Snapchat to apply | • Snapchat app theme (internal) |
| **Snapchat system bars** | Theme status and navigation bar colors | • Snapchat system bars |
| **Snapchat window background** | Theme color for Snapchat activity window surfaces | • Snapchat window background |
| **Snapchat+ badge spoof** | Show a visual Snapchat+ badge on your profile | • Enabled |
| **Snapchat+ state spoof** | Client-side Snapchat+ subscription state hook: forces the subscribed flag on PlusSubscriptionState (x7j0.&lt;init&gt;, the source of Valdi isSnapchatPlusObservable via eux0.q0/dx01.a) and on Valdi SubscriptionInfo records (nmg0.&lt;init&gt;) when the runtime switch is on. Local UI state only; server-gated Plus features stay server-side. Runtime switch: Auto &amp; Score -&gt; Snapchat+ state spoof. |  |
| **Snapchat+ state spoof (client)** | Force Valdi SubscriptionInfo isSubscribed=true and all tier flags | • Enabled |
| **Spoof Snapchat signature** | Required for login: reports Snapchat's original public certificate to in-process readers. |  |
| **Spoof install source** | Lustx port: spoofs which store installed Snapchat for PackageManager/InstallSourceInfo getters. | • Install source |
| **Spotlight comment usernames** | Prepend commenter usernames on Spotlight comment rows via IdentityDelegate lookup | • Enabled |
| **Stealth mode indicator** | Show a ghost badge on chats while stealth is on | • Enabled |
| **Streak expiry alert** | Notify with exact hours left when a streak expires within 24 h | • Enabled |
| **Strip emojis from app text** | Hide emoji characters in displayed Snapchat text | • Enabled |
| **Strip emojis on send** | Remove emojis from native sent messages | • Enabled |
| **Strip sensitive permissions** | Lustx port: removes selected sensitive permissions from Snapchat's manifest (opt-in categories). | • Location<br>• Contacts &amp; accounts<br>• SMS &amp; call log<br>• Phone<br>• Camera &amp; microphone<br>• Storage / media<br>• Sensors &amp; activity<br>• Calendar<br>• Nearby devices<br>• Notifications |
| **Theme** | Light, dark or AMOLED black | • Theme |
| **Toast on launch** | Lustx port: shows a configurable Toast whenever Snapchat launches. | • Toast message<br>• Long duration |
| **Toggle bounce** | Scale bounce when flipping a switch | • Enabled |
| **Tool descriptions** | Show one-line descriptions in Tools | • Enabled |
| **UI font** | Font family for the SnapTweaks menu | • UI font |
| **Unlimited snap view** | Remove built SNAP view timer | • Enabled |
| **Unlock Snapchat+ features** | Force every FeatureCatalog Boolean field true (client gate) | • Enabled |
| **Unlock group chats** | Ignore locked state on groups | • Enabled |
| **Unsaveable outgoing** | Outgoing messages use SavePolicy PROHIBITED | • Enabled |

### Patch options

### Accent color options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Accent color** | `accent` | Snapchat yellow | Accent for switches, chips and highlights Choices: Snapchat yellow, Blue, Mint, Pink, Amber, Violet, Cyan, Red. |

### Account switcher / backup options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `account_switcher` | On | Enable this feature by default; saved in-app values override it. |

### App language (English / Türkçe) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **App language (English / Türkçe)** | `app_language` | English | Patch option English / Türkçe: translates Snapchat's entire native UI and ChapChap menus, feature titles, dialogs, rules and injected rows (saved in-app choice overrides it) Choices: English, Türkçe. |

### AppLock options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `app_lock` | On | Enable this feature by default; saved in-app values override it. |

### Appearance bootstrap override options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Appearance bootstrap override** | `bootstrap_appearance` | Off | Client bootstrap theme applied on next launch Choices: Off, Always light, Always dark. |

### Auto Spotlight options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_spotlight_enabled` | On | Enable this feature by default; saved in-app values override it. |

### Auto delete sent messages options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_delete_sent` | On | Enable this feature by default; saved in-app values override it. |

### Auto mark as read options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_read` | On | Enable this feature by default; saved in-app values override it. |

### Auto open snaps options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_open_snaps` | On | Enable this feature by default; saved in-app values override it. |

### Auto reply options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_reply` | On | Enable this feature by default; saved in-app values override it. |

### Auto-sender jitter options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_jitter` | On | Enable this feature by default; saved in-app values override it. |

### Auto-sender numbering options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_numbering` | On | Enable this feature by default; saved in-app values override it. |

### Auto-sender retry options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_retry` | On | Enable this feature by default; saved in-app values override it. |

### Auto-sender uppercase options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_uppercase` | On | Enable this feature by default; saved in-app values override it. |

### Better transcript options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `better_transcript` | On | Enable this feature by default; saved in-app values override it. |

### Block analytics uploads options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `block_analytics` | On | Enable this feature by default; saved in-app values override it. |

### Block chat ad request only options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `chat_ad_request_block` | On | Enable this feature by default; saved in-app values override it. |

### Block recording callback options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_capture_record` | On | Enable this feature by default; saved in-app values override it. |

### Block screenshot callback options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_capture_screenshot` | On | Enable this feature by default; saved in-app values override it. |

### Bypass action restrictions options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `bypass_msg_actions` | On | Enable this feature by default; saved in-app values override it. |

### Bypass screenshot detection options (2)

| Option | Key | Default | Description |
|---|---|---|---|
| **Block MediaStore observers** | `blockContentObservers` | On | Block screenshot detection via media changes. Can break UI updates. |
| **Block file observers** | `blockFileObservers` | On | Block screenshot detection via file watching. |

### Bypass video length restriction options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `bypass_video_length` | On | Enable this feature by default; saved in-app values override it. |

### COF Override (config booleans) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `cof_override` | On | Enable this feature by default; saved in-app values override it. |

### Call recorder (mic/speaker) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `call_recorder` | On | Enable this feature by default; saved in-app values override it. |

### Camera & config optimization options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `config_override` | On | Enable this feature by default; saved in-app values override it. |

### Camera & upload quality max options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `media_upload_quality` | On | Enable this feature by default; saved in-app values override it. |

### Category blurbs options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `show_cat_blurb` | On | Enable this feature by default; saved in-app values override it. |

### Chat row message preview options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `friend_feed_preview` | On | Enable this feature by default; saved in-app values override it. |

### Chat row snap preview options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `snap_preview` | On | Enable this feature by default; saved in-app values override it. |

### Chat wallpaper downloader options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `chat_wallpaper_download` | On | Enable this feature by default; saved in-app values override it. |

### Clean clipboard links options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_clean_links` | On | Enable this feature by default; saved in-app values override it. |

### Clean invisible chars on send options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `emoji_clean_invisible` | On | Enable this feature by default; saved in-app values override it. |

### Compact rows options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `compact_rows` | On | Enable this feature by default; saved in-app values override it. |

### Conversation toolbox options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `conversation_toolbox` | On | Enable this feature by default; saved in-app values override it. |

### Convert message edit (local) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `convert_message_edit` | On | Enable this feature by default; saved in-app values override it. |

### Crash-loop safe mode options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `crash_safe_mode` | On | Enable this feature by default; saved in-app values override it. |

### Custom JSON theme options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `custom_theme_on` | On | Enable this feature by default; saved in-app values override it. |

### Custom emoji map in app text options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `snap_ui_emoji_on` | On | Enable this feature by default; saved in-app values override it. |

### Custom emoji map on send options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `custom_emoji_on` | On | Enable this feature by default; saved in-app values override it. |

### Custom in-app branding options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `bc_inapp_branding` | On | Enable this feature by default; saved in-app values override it. |

### Custom streak expiration options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `custom_streak_format` | On | Enable this feature by default; saved in-app values override it. |

### Debug view inspector options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `debug_view_inspector` | On | Enable this feature by default; saved in-app values override it. |

### Default volume controls options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `default_volume_controls` | On | Enable this feature by default; saved in-app values override it. |

### Deleted marker options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `msg_deleted_prefix` | On | Enable this feature by default; saved in-app values override it. |

### Detail version badge options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `show_version_badge` | On | Enable this feature by default; saved in-app values override it. |

### Developer mode options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `developer_mode` | On | Enable this feature by default; saved in-app values override it. |

### Device Spoofer (Build fields) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `device_spoofer` | On | Enable this feature by default; saved in-app values override it. |

### Dim behind panel options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `panel_dim` | On | Enable this feature by default; saved in-app values override it. |

### Disable Custom Tabs options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_custom_tabs` | On | Enable this feature by default; saved in-app values override it. |

### Disable GMS dialogs options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_gms_dialogs` | On | Enable this feature by default; saved in-app values override it. |

### Disable Memories Snap feed options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_memories_feed` | On | Enable this feature by default; saved in-app values override it. |

### Disable confirmation dialogs options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_confirmation_dialogs` | On | Enable this feature by default; saved in-app values override it. |

### Disable permission requests options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_grant_permissions` | On | Enable this feature by default; saved in-app values override it. |

### Disable replay in friend feed options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_replay_in_ff` | On | Enable this feature by default; saved in-app values override it. |

### Disable telecom framework options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_telecom_framework` | On | Enable this feature by default; saved in-app values override it. |

### Double tap chat action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `double_tap_chat_action` | On | Enable this feature by default; saved in-app values override it. |

### Drop READ updates options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upd_read` | On | Enable this feature by default; saved in-app values override it. |

### Drop RELEASE updates options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upd_release` | On | Enable this feature by default; saved in-app values override it. |

### Drop REPLAY updates options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upd_replay` | On | Enable this feature by default; saved in-app values override it. |

### Drop SAVE updates options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upd_save` | On | Enable this feature by default; saved in-app values override it. |

### Drop SCREENSHOT updates options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upd_screenshot` | On | Enable this feature by default; saved in-app values override it. |

### Drop SCREEN_RECORD updates options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upd_scrnrec` | On | Enable this feature by default; saved in-app values override it. |

### Drop UNSAVE updates options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upd_unsave` | On | Enable this feature by default; saved in-app values override it. |

### Edit text override options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `edit_text_override` | On | Enable this feature by default; saved in-app values override it. |

### Emoji image rendering options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `custom_emoji_images_on` | On | Enable this feature by default; saved in-app values override it. |

### Expand :shortcodes: on send options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `emoji_expand_shortcodes_send` | On | Enable this feature by default; saved in-app values override it. |

### Fake Snapscore (toggle) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `fake_snap_score_on` | On | Enable this feature by default; saved in-app values override it. |

### Fake Snapstreak options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `fake_snapstreak_on` | On | Enable this feature by default; saved in-app values override it. |

### First-run battery prompt options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `show_battery_prompt` | On | Enable this feature by default; saved in-app values override it. |

### Force messages reactable options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `force_msg_reactable` | On | Enable this feature by default; saved in-app values override it. |

### Force messages saveable options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `force_msg_saveable` | On | Enable this feature by default; saved in-app values override it. |

### Force refresh rate options (2)

| Option | Key | Default | Description |
|---|---|---|---|
| **Target refresh rate** | `targetHz` | 120 | Refresh rate in Hz. Choices: 120, 90, 60. |
| **Patch Surface.setFrameRate()** | `patchSurface` | On | Rewrite existing refresh rate requests too. |

### Free snap timer options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_snap_mode_restrictions` | On | Enable this feature by default; saved in-app values override it. |

### Friend notes options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `friend_notes` | On | Enable this feature by default; saved in-app values override it. |

### Ghost chat reads only options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_reads_chat` | On | Enable this feature by default; saved in-app values override it. |

### Ghost enter-chat presence options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_presence_enter` | On | Enable this feature by default; saved in-app values override it. |

### Ghost exit-chat presence options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_presence_exit` | On | Enable this feature by default; saved in-app values override it. |

### Ghost legacy typing options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_typing_legacy` | On | Enable this feature by default; saved in-app values override it. |

### Ghost media views only options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_reads_media` | On | Enable this feature by default; saved in-app values override it. |

### Ghost presence typing options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_typing_valdi` | On | Enable this feature by default; saved in-app values override it. |

### Ghost read receipts options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_reads` | On | Enable this feature by default; saved in-app values override it. |

### Ghost save alerts options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_save_events` | On | Enable this feature by default; saved in-app values override it. |

### Ghost typing options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_typing` | On | Enable this feature by default; saved in-app values override it. |

### Glass tab switcher options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `liquid_glass_navbar` | On | Enable this feature by default; saved in-app values override it. |

### Global Snapchat tint options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Global Snapchat tint** | `global_tint` | Off | Client-side color filter over all of Snapchat Choices: Off, Warm, Cool, Night dim, Green. |

### Global app theme preset options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Global app theme preset** | `app_theme` | Off | One-tap palette for all of Snapchat: tint, filter, window and bars Choices: Off, AMOLED Noir, Warm Sepia, Midnight Blue, Emerald, Rose Quartz, Cyberpunk, Mono Ink. |

### Global render filter options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Global render filter** | `global_filter` | Off | Full-window render filter: grayscale, sepia, invert Choices: Off, Grayscale, Sepia, Invert, Night blue. |

### HTML transcript export options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `bc_html_export` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Account Settings' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_account_settings` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Add Friend' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_add_friend` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Add to Favorites' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_add_to_favorites` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Add to Story' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_add_to_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Add' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_add` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Added Me' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_added_me` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'All' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_all` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Allow' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_allow` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Apply' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_apply` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Are you sure?' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_are_you_sure` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Back' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_back` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Best Friends' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_best_friends` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Blocked' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_blocked` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Calls' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_calls` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Cancel Subscription' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_cancel_subscription` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Cancel' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_cancel` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Chat Settings' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_chat_settings` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Chats' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_chats` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Clear' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_clear` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Close' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_close` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Confirm' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_confirm` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Continue' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_continue` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Create Story' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_create_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Create' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_create` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Data Saver' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_data_saver` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Decline' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_decline` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Delete Account' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_delete_account` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Delete' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_delete` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Dismiss' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_dismiss` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Display Name' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_display_name` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Done' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_done` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Edit Chat' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_edit_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Edit Snap' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_edit_snap` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Edit' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_edit` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Email Address' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_email_address` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Email' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_email` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Emoji' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_emoji` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Everyone' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_everyone` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Favorite' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_favorite` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Favorites' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_favorites` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Feedback' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_feedback` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Filter' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_filter` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Flash' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_flash` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Friends Only' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_friends_only` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Friends' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_friends` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Friendship Profile' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_friendship_profile` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Get Started' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_get_started` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Ghost Mode' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_ghost_mode` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Got It' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_got_it` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Group Chat' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_group_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Group' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_group` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Groups' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_groups` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Help' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_help` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Hide Story' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_hide_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Hide' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_hide` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Ignore' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_ignore` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Install' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_install` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Invite via' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_invite_via` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Invite' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_invite` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Join' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_join` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Later' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_later` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Learn More' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_learn_more` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Leave Group' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_leave_group` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Leave' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_leave` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Lens' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_lens` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Location' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_location` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Login' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_login` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Mute Story' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_mute_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'My Friends' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_my_friends` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Name' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_name` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'New Reactions' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_new_reactions` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Next' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_next` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'No Thanks' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_no_thanks` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Not Now' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_not_now` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'OK' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_ok` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Open Settings' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_open_settings` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Open in Browser' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_open_in_browser` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Open' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_open` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Options' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_options` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Password' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_password` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Pause' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_pause` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Phone Number' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_phone_number` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Play' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_play` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Privacy Settings' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_privacy_settings` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Privacy' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_privacy` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Profile' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_profile` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Public' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_public` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Remind Me' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_remind_me` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Remove from Favorites' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_remove_from_favorites` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Remove' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_remove` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Report a Problem' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_report_a_problem` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Reset Password' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_reset_password` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Restore' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_restore` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Save to Camera Roll' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_save_to_camera_roll` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Scan Snapcode' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_scan_snapcode` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Scan' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_scan` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Security' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_security` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Send Feedback' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_send_feedback` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Send To' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_send_to` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Share Profile' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_share_profile` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Share Story' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_share_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Show More' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_show_more` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Skip' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_skip` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Snap' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_snap` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Snapchat Support' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_snapchat_support` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Snapchat' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_snapchat` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Sound' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_sound` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Status' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_status` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Stickers' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_stickers` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Story' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Take a Snap' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_take_a_snap` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Theme' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_theme` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Try Again' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_try_again` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Unblock' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_unblock` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Unmute Story' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_unmute_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Unreplied' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_unreplied` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Unsave' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_unsave` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Update Now' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_update_now` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Update' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_update` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Upload' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_upload` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Username' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_username` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Video Call' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_video_call` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'View All' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_view_all` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'View More' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_view_more` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'View' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_view` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Voice Call' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_voice_call` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Watch' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_watch` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Yes' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_yes` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'You' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_you` | On | Enable this feature by default; saved in-app values override it. |

### Hide 'Zoom' options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_u2_zoom` | On | Enable this feature by default; saved in-app values override it. |

### Hide 1x speed label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_speed_1x` | On | Enable this feature by default; saved in-app values override it. |

### Hide AI Generated labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_ai_generated` | On | Enable this feature by default; saved in-app values override it. |

### Hide AI Lens button options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_ai_lens` | On | Enable this feature by default; saved in-app values override it. |

### Hide AI chat rows only options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ai_rows` | On | Enable this feature by default; saved in-app values override it. |

### Hide AI features options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ai` | On | Enable this feature by default; saved in-app values override it. |

### Hide AI-generated labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_ai_generated_lower` | On | Enable this feature by default; saved in-app values override it. |

### Hide Accepted labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_accepted` | On | Enable this feature by default; saved in-app values override it. |

### Hide Add Friends buttons options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_add_friends` | On | Enable this feature by default; saved in-app values override it. |

### Hide Added labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_added` | On | Enable this feature by default; saved in-app values override it. |

### Hide Added-by labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_added_by` | On | Enable this feature by default; saved in-app values override it. |

### Hide Best Friends chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_best_friends` | On | Enable this feature by default; saved in-app values override it. |

### Hide Birthday labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_birthday` | On | Enable this feature by default; saved in-app values override it. |

### Hide Bitmoji labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_bitmoji` | On | Enable this feature by default; saved in-app values override it. |

### Hide Block action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_block_user` | On | Enable this feature by default; saved in-app values override it. |

### Hide Calls chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_calls` | On | Enable this feature by default; saved in-app values override it. |

### Hide Camera Reply pills options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_camreply` | On | Enable this feature by default; saved in-app values override it. |

### Hide Camera Roll labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_camera_roll` | On | Enable this feature by default; saved in-app values override it. |

### Hide Camera tab label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_camera_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Chat History options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_chat_history` | On | Enable this feature by default; saved in-app values override it. |

### Hide Chat Reply action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_act_chat_reply` | On | Enable this feature by default; saved in-app values override it. |

### Hide Chat colour row options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_chat_colour` | On | Enable this feature by default; saved in-app values override it. |

### Hide Chat tab label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_chat_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Clear Chat action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_clear_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Community labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_community` | On | Enable this feature by default; saved in-app values override it. |

### Hide Copy Link options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_copy_link` | On | Enable this feature by default; saved in-app values override it. |

### Hide Copy action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_act_copy` | On | Enable this feature by default; saved in-app values override it. |

### Hide Create Group options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_create_group` | On | Enable this feature by default; saved in-app values override it. |

### Hide Delete Chat action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_delete_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Delivered receipts options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_receipt_delivered` | On | Enable this feature by default; saved in-app values override it. |

### Hide Discover labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_discover` | On | Enable this feature by default; saved in-app values override it. |

### Hide Double-tap to reply options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_doubletap` | On | Enable this feature by default; saved in-app values override it. |

### Hide Download labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_download_action` | On | Enable this feature by default; saved in-app values override it. |

### Hide Edit Profile options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_edit_profile` | On | Enable this feature by default; saved in-app values override it. |

### Hide Explore labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_explore` | On | Enable this feature by default; saved in-app values override it. |

### Hide Filters labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_filters` | On | Enable this feature by default; saved in-app values override it. |

### Hide Find Friends labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_find_friends` | On | Enable this feature by default; saved in-app values override it. |

### Hide Forward message action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_act_forward` | On | Enable this feature by default; saved in-app values override it. |

### Hide Free Trial labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_free_trial` | On | Enable this feature by default; saved in-app values override it. |

### Hide Friend Request labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_friend_request` | On | Enable this feature by default; saved in-app values override it. |

### Hide Friendships are Private options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_friendships_private` | On | Enable this feature by default; saved in-app values override it. |

### Hide Games chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_games` | On | Enable this feature by default; saved in-app values override it. |

### Hide Generate song action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_act_gen_song` | On | Enable this feature by default; saved in-app values override it. |

### Hide Group Members header options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_group_members` | On | Enable this feature by default; saved in-app values override it. |

### Hide Groups chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_groups` | On | Enable this feature by default; saved in-app values override it. |

### Hide Invite Friends labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_invite_friends` | On | Enable this feature by default; saved in-app values override it. |

### Hide Joined labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_joined` | On | Enable this feature by default; saved in-app values override it. |

### Hide Keep in Chat options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_keep_in_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Left labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_left_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Lenses labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_lenses` | On | Enable this feature by default; saved in-app values override it. |

### Hide Log Out buttons options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_log_out` | On | Enable this feature by default; saved in-app values override it. |

### Hide ME sender label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_me_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Manage Subscription options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_manage_subscription` | On | Enable this feature by default; saved in-app values override it. |

### Hide Map tab options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_map_tab` | On | Enable this feature by default; saved in-app values override it. |

### Hide Map tab label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_map_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Memories label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_memories_btn` | On | Enable this feature by default; saved in-app values override it. |

### Hide More Options options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_more_options` | On | Enable this feature by default; saved in-app values override it. |

### Hide Mute Chat action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_mute_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide My AI chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_my_ai` | On | Enable this feature by default; saved in-app values override it. |

### Hide My AI row options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_my_ai` | On | Enable this feature by default; saved in-app values override it. |

### Hide My Stories labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_my_stories` | On | Enable this feature by default; saved in-app values override it. |

### Hide My Story labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_my_story` | On | Enable this feature by default; saved in-app values override it. |

### Hide Near me chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_near_me` | On | Enable this feature by default; saved in-app values override it. |

### Hide Nearby labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_nearby` | On | Enable this feature by default; saved in-app values override it. |

### Hide New Chat labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_newchat_action` | On | Enable this feature by default; saved in-app values override it. |

### Hide New Friend labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_new_friend` | On | Enable this feature by default; saved in-app values override it. |

### Hide New Group options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_new_group` | On | Enable this feature by default; saved in-app values override it. |

### Hide New Reactions options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_new_reactions` | On | Enable this feature by default; saved in-app values override it. |

### Hide New Snap labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_new_snap` | On | Enable this feature by default; saved in-app values override it. |

### Hide New chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_new` | On | Enable this feature by default; saved in-app values override it. |

### Hide Notifications label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_notifications` | On | Enable this feature by default; saved in-app values override it. |

### Hide Opened receipts options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_receipt_opened` | On | Enable this feature by default; saved in-app values override it. |

### Hide Our Chat header options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_our_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Outfit labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_outfit` | On | Enable this feature by default; saved in-app values override it. |

### Hide Pending labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_pending` | On | Enable this feature by default; saved in-app values override it. |

### Hide Pin Chat action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_pin_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Places labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_places` | On | Enable this feature by default; saved in-app values override it. |

### Hide Privacy Policy links options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_privacy_policy` | On | Enable this feature by default; saved in-app values override it. |

### Hide Public Profile row options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_public_profile` | On | Enable this feature by default; saved in-app values override it. |

### Hide Quick Add labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_quick_add` | On | Enable this feature by default; saved in-app values override it. |

### Hide Received-from previews options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_receipt_received` | On | Enable this feature by default; saved in-app values override it. |

### Hide Remove Friend options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_remove_friend` | On | Enable this feature by default; saved in-app values override it. |

### Hide Reply labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_reply_action` | On | Enable this feature by default; saved in-app values override it. |

### Hide Report actions options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_act_report` | On | Enable this feature by default; saved in-app values override it. |

### Hide Restore Purchases options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_restore_purchases` | On | Enable this feature by default; saved in-app values override it. |

### Hide Save in Chat action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_act_save_in_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Save labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_save_action` | On | Enable this feature by default; saved in-app values override it. |

### Hide Saved by labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_saved_by` | On | Enable this feature by default; saved in-app values override it. |

### Hide Saved labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_saved_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Screen Recording labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_screen_recording` | On | Enable this feature by default; saved in-app values override it. |

### Hide Search labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_search_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Send labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_send_action` | On | Enable this feature by default; saved in-app values override it. |

### Hide Sent labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_send_chip` | On | Enable this feature by default; saved in-app values override it. |

### Hide Settings labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_settings_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Share labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_share_action` | On | Enable this feature by default; saved in-app values override it. |

### Hide Shared Stories options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_shared_stories` | On | Enable this feature by default; saved in-app values override it. |

### Hide Shared labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_shared_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Show transcript options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_transcript` | On | Enable this feature by default; saved in-app values override it. |

### Hide Snap Code labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_snap_code` | On | Enable this feature by default; saved in-app values override it. |

### Hide Snap Map profile row options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_snap_map_row` | On | Enable this feature by default; saved in-app values override it. |

### Hide Snap Reply action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_act_snap_reply` | On | Enable this feature by default; saved in-app values override it. |

### Hide Snapchat Plus labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_snapchat_plus_long` | On | Enable this feature by default; saved in-app values override it. |

### Hide Snapchat+ label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_snapchat_plus` | On | Enable this feature by default; saved in-app values override it. |

### Hide Snapcode labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_snapcode` | On | Enable this feature by default; saved in-app values override it. |

### Hide Snapstreak labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_snapstreak` | On | Enable this feature by default; saved in-app values override it. |

### Hide Sounds labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_sounds` | On | Enable this feature by default; saved in-app values override it. |

### Hide Sponsored labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_sponsored_action` | On | Enable this feature by default; saved in-app values override it. |

### Hide Spotlight tab options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_spotlight_tab` | On | Enable this feature by default; saved in-app values override it. |

### Hide Spotlight tab label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_spotlight_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Stories tab options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_stories_tab` | On | Enable this feature by default; saved in-app values override it. |

### Hide Stories tab label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_stories_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Story Replies options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_story_replies` | On | Enable this feature by default; saved in-app values override it. |

### Hide Story Views options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_story_views` | On | Enable this feature by default; saved in-app values override it. |

### Hide Streak Restore prompts options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_streak_restore_label` | On | Enable this feature by default; saved in-app values override it. |

### Hide Streaks chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_streaks` | On | Enable this feature by default; saved in-app values override it. |

### Hide Subscribe buttons options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_subscribe` | On | Enable this feature by default; saved in-app values override it. |

### Hide Support links options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_support` | On | Enable this feature by default; saved in-app values override it. |

### Hide TODAY labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_today` | On | Enable this feature by default; saved in-app values override it. |

### Hide Tap to load options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_tap_to_load` | On | Enable this feature by default; saved in-app values override it. |

### Hide Tap to view options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_tap_to_view` | On | Enable this feature by default; saved in-app values override it. |

### Hide Team Snapchat row options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_team_snapchat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Terms links options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_terms` | On | Enable this feature by default; saved in-app values override it. |

### Hide Unmute action options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_unmute_chat` | On | Enable this feature by default; saved in-app values override it. |

### Hide Unread filter chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_unread_chip` | On | Enable this feature by default; saved in-app values override it. |

### Hide Unreplied chip options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_chip_unreplied` | On | Enable this feature by default; saved in-app values override it. |

### Hide Upgrade buttons options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_upgrade` | On | Enable this feature by default; saved in-app values override it. |

### Hide View Profile options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_view_profile` | On | Enable this feature by default; saved in-app values override it. |

### Hide Viewed labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_viewed` | On | Enable this feature by default; saved in-app values override it. |

### Hide Wallpaper row options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_wallpaper` | On | Enable this feature by default; saved in-app values override it. |

### Hide Weather labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_weather` | On | Enable this feature by default; saved in-app values override it. |

### Hide Yesterday labels options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_yesterday` | On | Enable this feature by default; saved in-app values override it. |

### Hide active music options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_active_music` | On | Enable this feature by default; saved in-app values override it. |

### Hide active presence options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_presence` | On | Enable this feature by default; saved in-app values override it. |

### Hide call buttons options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_call_buttons` | On | Enable this feature by default; saved in-app values override it. |

### Hide extra Snapchat UI buttons options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_structural_ui` | On | Enable this feature by default; saved in-app values override it. |

### Hide friends from chat feed options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_friend_feed` | On | Enable this feature by default; saved in-app values override it. |

### Hide member counts options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_ui_members_meta` | On | Enable this feature by default; saved in-app values override it. |

### Hide premium upsells options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upsells` | On | Enable this feature by default; saved in-app values override it. |

### Hide sponsored rows only options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_sponsored_rows` | On | Enable this feature by default; saved in-app values override it. |

### Hide streak restore options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_streak_restore` | On | Enable this feature by default; saved in-app values override it. |

### Hide upsell rows only options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `hide_upsell_rows` | On | Enable this feature by default; saved in-app values override it. |

### Hold chat scroll position options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `prevent_message_list_scroll` | On | Enable this feature by default; saved in-app values override it. |

### Hub progress bar options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `show_progress` | On | Enable this feature by default; saved in-app values override it. |

### Infinite story boost options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `infinite_story_boost` | On | Enable this feature by default; saved in-app values override it. |

### Instant translation options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `instant_translation` | On | Enable this feature by default; saved in-app values override it. |

### Keep deleted messages options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `keep_deleted_msgs` | On | Enable this feature by default; saved in-app values override it. |

### Keep screen awake options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `keep_screen_on` | On | Enable this feature by default; saved in-app values override it. |

### Link shortener options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `bc_link_shortener` | On | Enable this feature by default; saved in-app values override it. |

### Location spoofer options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `spoofer_enabled` | On | Enable this feature by default; saved in-app values override it. |

### Log text messages only options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `log_only_text` | On | Enable this feature by default; saved in-app values override it. |

### Material You 3 options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `material_you` | On | Enable this feature by default; saved in-app values override it. |

### Meo passcode bypass options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `meo_passcode_bypass` | On | Enable this feature by default; saved in-app values override it. |

### Message indicators options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `message_indicators` | On | Enable this feature by default; saved in-app values override it. |

### Neutralize emoji skin tones options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `emoji_neutral_tone` | On | Enable this feature by default; saved in-app values override it. |

### No friend score delay options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `no_friend_score_delay` | On | Enable this feature by default; saved in-app values override it. |

### Normalize fancy text on send options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `text_normalize_nfkc` | On | Enable this feature by default; saved in-app values override it. |

### Old Bitmoji selfie options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Old Bitmoji selfie** | `old_bitmoji_selfie` | Off | Rewrite 3D Bitmoji render URLs to old 3D/2D selfie URLs Choices: Off, Old 3D (strip ua=1), Old 2D (sdk.bitmoji.com panel). |

### Panel animation options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Panel animation** | `anim_speed` | Smooth | Transition speed for the menu Choices: Off, Smooth, Snappy. |

### Panel blur options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `blur_enabled` | On | Enable this feature by default; saved in-app values override it. |

### Panel wallpaper options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Panel wallpaper** | `bc_panel_wallpaper` | Off | Gradient backdrop behind the ChapChap panel; cards become slightly translucent Choices: Off, Aurora, Midnight, Ember, Ocean, Sunset. |

### Performance mode options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `performance_mode` | On | Enable this feature by default; saved in-app values override it. |

### Pin conversations options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `pin_conversations` | On | Enable this feature by default; saved in-app values override it. |

### Prevent forced keyboard options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `prevent_forced_keyboard` | On | Enable this feature by default; saved in-app values override it. |

### Prevent forced logout options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `prevent_forced_logout` | On | Enable this feature by default; saved in-app values override it. |

### Prevent message sending options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `prevent_message_sending` | On | Enable this feature by default; saved in-app values override it. |

### Profile picture downloader options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `profile_picture_download` | On | Enable this feature by default; saved in-app values override it. |

### Raw data inspector options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `bc_raw_data_inspector` | On | Enable this feature by default; saved in-app values override it. |

### Reduce motion options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `reduce_motion` | On | Enable this feature by default; saved in-app values override it. |

### Refresh friend suggestions options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `refresh_friend_suggestions` | On | Enable this feature by default; saved in-app values override it. |

### Remove ads options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `disable_ads` | On | Enable this feature by default; saved in-app values override it. |

### Rename app label options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **App label** | `appLabel` | Current | New display name shown in the launcher, or 'Current' to keep it. |

### Reopen last screen options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `reopen_last_screen` | On | Enable this feature by default; saved in-app values override it. |

### Restore deleted from log options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `restore_from_db` | On | Enable this feature by default; saved in-app values override it. |

### Restore deleted in chat options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `restore_deleted_msgs` | On | Enable this feature by default; saved in-app values override it. |

### Resume fake location options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `travel_boot_resume` | On | Enable this feature by default; saved in-app values override it. |

### Reverse image search options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `bc_reverse_image_search` | On | Enable this feature by default; saved in-app values override it. |

### Save audio options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `vault_save_audio` | On | Enable this feature by default; saved in-app values override it. |

### Save photos options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `vault_save_images` | On | Enable this feature by default; saved in-app values override it. |

### Save videos options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `vault_save_videos` | On | Enable this feature by default; saved in-app values override it. |

### Scheduled native sender options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_schedule_enabled` | On | Enable this feature by default; saved in-app values override it. |

### Screen Shield options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `secure_window` | On | Enable this feature by default; saved in-app values override it. |

### Send override options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `send_override` | On | Enable this feature by default; saved in-app values override it. |

### Shortcode emojis on send options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `emoji_shortcodes_send` | On | Enable this feature by default; saved in-app values override it. |

### Skip STATUS in log options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `log_skip_status` | On | Enable this feature by default; saved in-app values override it. |

### SnapVault auto-save (toggle) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `auto_save_media` | On | Enable this feature by default; saved in-app values override it. |

### SnapVault toasts options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `vault_toasts` | On | Enable this feature by default; saved in-app values override it. |

### Snapchat app theme (internal) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Snapchat app theme (internal)** | `app_night_mode` | Off (Snapchat setting) | Writes Snapchat's own Appearance store; restart Snapchat to apply Choices: Off (Snapchat setting), Light, Dark, Match system, Dark Blue, Dark Mint, Dark Pink, Dark Purple, Light Blue, Light Mint, Light Pink, Light Purple, Light Yellow. |

### Snapchat system bars options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Snapchat system bars** | `window_chrome` | Off | Theme status and navigation bar colors Choices: Off, Black, Accent, Dark grey. |

### Snapchat window background options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Snapchat window background** | `window_bg` | Off | Theme color for Snapchat activity window surfaces Choices: Off, Black, Navy, Charcoal, Accent. |

### Snapchat+ badge spoof options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `snapchat_plus_spoof` | On | Enable this feature by default; saved in-app values override it. |

### Snapchat+ state spoof (client) options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `snap_plus_entitlement` | On | Enable this feature by default; saved in-app values override it. |

### Spoof install source options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Install source** | `installer` | Google Play Store | The installer package to report. Choices: Google Play Store, Aurora Store, Samsung Galaxy Store, F-Droid, Amazon Appstore, Huawei AppGallery, Xiaomi GetApps, ADB / sideload. |

### Spotlight comment usernames options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `spotlight_comments_username` | On | Enable this feature by default; saved in-app values override it. |

### Stealth mode indicator options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `stealth_indicator` | On | Enable this feature by default; saved in-app values override it. |

### Streak expiry alert options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `streak_alert` | On | Enable this feature by default; saved in-app values override it. |

### Strip emojis from app text options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `snap_ui_emoji_strip` | On | Enable this feature by default; saved in-app values override it. |

### Strip emojis on send options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `emoji_strip_send` | On | Enable this feature by default; saved in-app values override it. |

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

### Theme options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Theme** | `theme_mode` | Light | Light, dark or AMOLED black Choices: Light, Dark, AMOLED. |

### Toast on launch options (2)

| Option | Key | Default | Description |
|---|---|---|---|
| **Toast message** | `message` | Patched build | Text shown at launch (max 120 chars). |
| **Long duration** | `longDuration` | Off | Show the toast for longer. |

### Toggle bounce options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `anim_toggle_bounce` | On | Enable this feature by default; saved in-app values override it. |

### Tool descriptions options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `show_tool_desc` | On | Enable this feature by default; saved in-app values override it. |

### UI font options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **UI font** | `font_choice` | Sans | Font family for the SnapTweaks menu Choices: Sans, Serif, Monospace, Condensed, Cursive. |

### Unlimited snap view options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `unlimited_snap_view` | On | Enable this feature by default; saved in-app values override it. |

### Unlock Snapchat+ features options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `plus_features` | On | Enable this feature by default; saved in-app values override it. |

### Unlock group chats options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `remove_groups_locked` | On | Enable this feature by default; saved in-app values override it. |

### Unsaveable outgoing options (1)

| Option | Key | Default | Description |
|---|---|---|---|
| **Enabled** | `unsaveable_messages` | On | Enable this feature by default; saved in-app values override it. |

---
