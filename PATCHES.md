# Patches

> Generated from `patches-list.json` — **v1.0.0-dev.1** (`dev`) · **21 patches** across **1 apps** · back to [README](README.md)

---

## Snapchat (com.snapchat.android)

**Supported versions:** `14.37.0.56` `14.33.1.0`

| Patch | Details |
|---|---|
| **ChapChap Valdi host routing** | Adds the compiled ChapChap Valdi module asset for in-host Valdi subscreen navigation |
| **ChapChap branding** | Replaces Snapchat launcher icon with the ChapChap yellow ghost icon and injects login branding assets |
| **Deleted messages** | Keeps deleted/erased chat messages: hooks both com.snapchat.client.messaging.Message constructors so original MessageContent/MessageMetadata are cached and restored when Snapchat builds the deleted placeholder (text bubbles get a [deleted] marker), and logs messages locally for the Message vault viewer. Runtime switch: Tools → Keep deleted messages. |
| **Disable SSL pinning** | Disables Snapchat's certificate pinning so a user-installed proxy CA (mitmproxy, Burp, HTTP Toolkit) can decrypt traffic: native Cronet gets no CertPins and the built-in 'disable SSL cert validation for testing' flag, OkHttp CertificatePinner.check becomes a no-op, and network_security_config trusts user certificates in base-config. |
| **Disable ads** | Blocks Stories/Spotlight/Chat feed ad insertion and removes the advertising ID permissions (runtime switch: SnapTweaks → Home → Remove ads). Also hosts the Blizzard upload short-circuit, which is driven by its own 'Block analytics uploads' switch. |
| **Disable location** | Removes location permissions and reports no usable location provider. Conflicts with Fake Traveler — leave off to use the map or location spoofer. |
| **Extra features** | Extra runtime-gated tweaks: disable Custom Tabs, GMS dialogs, Memories Snap feed, Telecom registration, forced keyboard, replay-in-feed and forced volume controls; hide active music; Meo passcode bypass; video length bypass; infinite story boost; no friend score delay; block outgoing sends. |
| **Fake Snapscore** | hollowify port: visually replaces the Snapscore number shown on your own profile and in the 'Your Snapscore' pill dialog with a custom value (Tools → Snapscore → Fake Snapscore). Display-only and local to this device: your real Snapscore is stored server-side and is not changed, other people still see your real score. Runtime switch: Fake Snapscore. |
| **Fake Traveler** | Non-root mock GPS with a Snap Map globe button (Teleport, Routes, Schedules, Instant reset), place/coordinate search, saved places, OSRM road routes, accuracy control and auto-resume after reboot. Adds ACCESS_MOCK_LOCATION; select Snapchat (or Snapchat Clone) under Developer options â†’ Select mock location app, then open SnapTweaks â†’ Travel. Conflicts with Disable location. |
| **GMS support** | Keeps Google Play services intact and adds the com.google.android.gms package query (Android 11+ visibility). Works together with the signature spoof for GMS-backed login and APIs. |
| **Hollowify ports** | Direct ports from hollowify/PurrfectSnap: Prevent forced logout (drops forced broadcasts in ForcedLogoutBroadcastReceiver.onReceive), Bypass message action restrictions (forces mIsSaveable/mIsReactable on built MessageMetadata), Unsaveable outgoing messages (flips mSavePolicy to PROHIBITED in ConversationManager.sendMessageWithContent), Hide streak restore (clears mExpiredStreak in StreakMetadata.&lt;init&gt;), Disable snap mode restrictions (nulls mSelfDestructSnapDurationMs in SnapModeInfo.&lt;init&gt;), Remove groups locked status (sets Conversation.mLockedState to UNLOCKED) and Unlimited snap view time (SNAP content mediaAttributes proto edit in MessageVault). Runtime switches: SnapTweaks -&gt; Tools -&gt; Hollowify ports. |
| **Privacy controls** | Ghost receipts, ghost typing, ghost capture and ghost presence: runtime switches (default off) that drop outgoing opened/read/viewed receipts, save/unsave/screenshot/screen-record/replay alerts, typing indicators, chat enter/exit presence signals and Android screenshot/screen-recording detection callbacks before Snapchat sends them. |
| **Remove Games tab** | Shows the plain Camera icon and label in the center tab instead of Games. |
| **Remove Map tab** | Always removes the Map tab (static variant; the SnapTweaks menu toggle is runtime). |
| **Remove Spotlight tab** | Always removes the Spotlight tab (static variant; the SnapTweaks menu toggle is runtime). |
| **Remove Stories tab** | Always removes the Stories tab (static variant; the SnapTweaks menu toggle is runtime). |
| **Show disclaimer** | Shows a one-time warning before the login screen: Snapchat has historically been unfriendly to modified apps, so only use accounts you do not care about. |
| **SnapTweaks Menu** | Adds the SnapTweaks glass control panel with runtime switches, appearance/SnapGlass settings, Fake Traveler, Ghost receipts, SnapVault browser, Auto-Snap scheduler hooks and web tools. Opens in-app from the gear injected next to Snapchat's header search icon (hollowify-style, no launcher icon, no floating overlay). |
| **SnapVault auto-save** | Enables SnapVault: watches Snapchat's cache for newly written photos/videos and copies them to Pictures/Movies â†’ SnapVault through MediaStore (toggle in SnapTweaks â†’ Home). |
| **Snapchat+ state spoof** | Client-side Snapchat+ subscription state hook: forces the subscribed flag on PlusSubscriptionState (x7j0.&lt;init&gt;, the source of Valdi isSnapchatPlusObservable via eux0.q0/dx01.a) and on Valdi SubscriptionInfo records (nmg0.&lt;init&gt;) when the runtime switch is on. Local UI state only; server-gated Plus features stay server-side. Runtime switch: Auto &amp; Score -&gt; Snapchat+ state spoof. |
| **Spoof Snapchat signature** | Required for login: reports Snapchat's original public certificate to in-process readers. |

---
