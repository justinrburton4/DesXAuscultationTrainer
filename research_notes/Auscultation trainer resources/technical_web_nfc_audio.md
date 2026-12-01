# Web Platform Technical Questions: Web NFC, Tab Handling, and iOS Audio (researched 2026-11-30)

Context: static site; NFC stickers hold URLs like `https://host/#/AO`. Problems: (1) every tap opens a new tab (Android Chrome and iPhone Safari); (2) one iPhone user got no audio (Web Audio API: AudioContext + decodeAudioData + looping AudioBufferSourceNode, 4 kHz WAV clips, unlocked by a user tap).

## Web NFC (NDEFReader): support, requirements, exclusivity, write(), gotchas

### Takeaway
Web NFC is a Chrome-for-Android-only API (since Chrome 89; `makeReadOnly()` since Chrome 100). It needs HTTPS, a top-level frame, a user gesture for the first permission prompt, and a visible, unlocked page. Chromium puts Android's NFC controller into "reader mode" while a scan is active. That is the standard Android way for a foreground app to take tags for itself, so a page that is actively scanning should receive taps without Android opening a new tab. No official doc states this outright, so it needs a device test. `write()` can program URL records onto tags from the browser.

### Cited Findings
- Web NFC launched in Chrome 89 on Android. `makeReadOnly()` is available in Chrome 100+ on Android. — [Chrome for Developers: Interact with NFC devices](https://developer.chrome.com/docs/capabilities/nfc)
- Web NFC is "only available to top-level frames and secure browsing contexts (HTTPS only)." The site must request the "nfc" permission from a user gesture such as a click. `scan()`, `write()` and `makeReadOnly()` prompt if permission hasn't been granted, and the Permissions API can report status. — [Chrome for Developers](https://developer.chrome.com/docs/capabilities/nfc)
- "The web page must be visible when the user touches an NFC tag." Access is blocked when the screen is off or the device is locked. Operations are suspended while the page is hidden and resume when it becomes visible again. — [Chrome for Developers](https://developer.chrome.com/docs/capabilities/nfc)
- Only NDEF is supported. Low-level I/O (ISO-DEP, NFC-A/B/F), peer-to-peer and HCE are not. Supported record types include empty, text, url, smart-poster, mime, absolute-url, external, unknown and local. — [Chrome for Developers](https://developer.chrome.com/docs/capabilities/nfc)
- `write()` accepts a string or an NDEF message with records (URL, text, MIME, etc.). `{ overwrite: false }` makes it reject if the tag already holds a message. `makeReadOnly()` is permanent ("cannot be reversed"). — [Chrome for Developers](https://developer.chrome.com/docs/capabilities/nfc)
- Gotchas: `'NDEFReader' in window` only proves browser support, and missing hardware shows up as a rejected promise. An unformatted NDEF tag reads as a single empty record. Subscribe to `readingerror` for incompatible tags. Use `AbortController` to cancel scans. The doc also notes "Android handles NFC tags at the OS-level before Web NFC is operational." — [Chrome for Developers](https://developer.chrome.com/docs/capabilities/nfc)
- Chromium's Android implementation (`NfcImpl.java`) calls `NfcAdapter.enableReaderMode(activity, callback, FLAG_READER_NFC_A | NFC_B | NFC_F | NFC_V | FLAG_READER_NO_PLATFORM_SOUNDS, null)` while scan/write operations are pending. It calls `disableReaderMode()` when operations are suspended (page hidden), on close, and 500 ms after the last operation ends. It does not set `FLAG_READER_SKIP_NDEF_CHECK`. — [Chromium source: NfcImpl.java](https://chromium.googlesource.com/chromium/src/+/main/services/device/nfc/android/java/src/org/chromium/device/nfc/NfcImpl.java)
- Android `enableReaderMode`: "Limit the NFC controller to reader mode while this Activity is in the foreground. In this mode the NFC controller will only act as an NFC tag reader/writer, thus disabling any peer-to-peer (Android Beam) and card-emulation modes." The reference page does not say directly whether intent dispatch to other apps is suppressed. — [Android NfcAdapter reference](https://developer.android.com/reference/android/nfc/NfcAdapter)
- No iOS/Safari or Firefox support: the Chrome doc covers Android only, and Mozilla's standards-position thread on Web NFC exists (issue #238). I could not fetch Mozilla's final position in this pass. — [mozilla/standards-positions #238](https://github.com/mozilla/standards-positions/issues/238)

### Inferences
- Exclusivity (high confidence, not verified by an official quote): in Android, a foreground activity in reader mode gets discovered tags through its `ReaderCallback` instead of the normal intent-based tag dispatch. A page that is actively scanning (visible, permission granted, `scan()` resolved) should therefore get `reading` events and Chrome should **not** open the tag's URL in a new tab. Two caveats follow from the source: (a) the 500 ms disable delay and the suspend-on-hidden behavior mean that a tap while the page is hidden, or before `scan()` resolves, falls back to normal OS dispatch and opens a tab; (b) the doc's "Android handles NFC tags at the OS-level before Web NFC is operational" warns of edge cases. **Test on a real device.**
- Recommended Android pattern: a "Start scanning" button (user gesture) calls `new NDEFReader().scan()`. On `reading`, parse the URL record's hash (`#/AO`) and route in-page. Keep the sticker URLs as real HTTPS URLs so phones without the app open still work through the browser fallback.
- `write()` makes an in-app "tag programmer" page practical for preparing poster stickers on Android Chrome (NTAG21x is the usual sticker type, an assumption not verified here). Avoid `makeReadOnly()` until the URL scheme is final, since it is permanent.

### Gaps
- I found no official Chrome/Android statement or issue-tracker entry confirming that a scanning page fully suppresses the URL-opening intent. This rests on the reader-mode mechanism.
- I did not confirm the current (2026) caniuse table for Web NFC (Samsung Internet, Opera, etc.) or Mozilla's/WebKit's formal positions.

## Android PWA alternatives: WebAPK link capture and launch_handler

### Takeaway
An installed PWA (WebAPK) registers Android intent filters for URLs in its scope, so ordinary in-scope links can open the app instead of a tab. Older reports say NFC-originated URLs went to Chrome rather than the WebAPK, and I found no current official confirmation either way. `launch_handler` `client_mode` is documented by Chrome, but its Android support is contradictory across sources (caniuse shows Chrome Android 152 supported). Treat both as "test on device", not as a guaranteed fix.

### Cited Findings
- Installing a PWA on Android as a WebAPK registers intent filters for URLs in the app's scope, so matching links open the app. Changing the manifest triggers WebAPK regeneration. — [web.dev: WebAPKs on Android](https://web.dev/articles/webapks)
- A Stack Overflow thread (circa 2017–2018) reports that links from other websites opened the PWA but the NFC intent opened in Chrome. Suggested workarounds: a small native helper app handling `NDEF_DISCOVERED`, or a redirect page. These are old and may not reflect current Chrome. — [SO mirror: how can I use NFC to open my PWA](https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/46650262/how-can-i-use-nfc-to-redirect-to-or-open-my-progressive-web-app)
- `launch_handler.client_mode` values: `navigate-new`, `navigate-existing`, `focus-existing`, `auto` (default). Arrays are allowed and the first recognized value is used. Consume launches with `window.launchQueue.setConsumer(params => params.targetURL ...)`. Chrome's doc says "mobile devices only support single clients" (it writes `existing-client`, likely meaning navigate-existing). — [Chrome for Developers: Launch Handler API](https://developer.chrome.com/docs/web-platform/launch-handler)
- caniuse lists `launch_handler.client_mode` as supported in Chrome for Android 152. The web-features explorer marks Chrome Android unsupported (desktop since Chrome 110). The sources conflict. — [caniuse](https://caniuse.com/mdn-manifests_webapp_launch_handler_client_mode); [web-features explorer](https://web-platform-dx.github.io/web-features-explorer/features/app-launch-handler)
- The original 2022 origin-trial intent was desktop-only. — [blink-dev Intent to Extend Experiment](https://groups.google.com/a/chromium.org/g/blink-dev/c/3jO8Ij2UZoI)

### Inferences
- If the WebAPK captures the NFC URL, a single-client Android web app should reuse its one window. Adding `"launch_handler": {"client_mode": ["focus-existing", "navigate-existing", "auto"]}` plus a `launchQueue` consumer that reads `targetURL`'s hash would let the running app switch clips without a reload (and without losing the unlocked AudioContext, if `focus-existing` is honored).
- Because only the hash changes (`#/AO`), `navigate-existing` would still reload the document in the app window. `focus-existing` + `launchQueue` is the mode that keeps audio state.
- Users must install the PWA. Web NFC in-page scanning (previous section) needs no install and is the more deterministic Android fix.

### Gaps
- No verified 2026 source on whether Android routes NFC `NDEF_DISCOVERED` URL intents to WebAPKs. Needs a device test.
- The Chrome Android `launch_handler` version and behavior are not confirmed against Chrome release notes or Platform Status.

## iOS: NFC tag URL handling, avoiding new tabs, home-screen apps, native wrapper

### Takeaway
iPhone XS and later read NDEF URL tags in the background and show a notification. Tapping it opens the URL in Safari unless a native app has claimed that domain as a universal link. A plain web page cannot stop Safari from opening a new tab, and iOS has no Web NFC. Home-screen web apps do not capture external links. The only robust iOS fix is a native or wrapper app (Capacitor + an NFC plugin, plus universal links / Associated Domains), or accepting the new tab and coordinating across tabs.

### Cited Findings
- Background tag reading works on iPhone XS and later. When a tag contains a universal link and an associated app is installed, the system opens or foregrounds the app after the user taps the notification and passes the NDEF message as an `NSUserActivity`. "If there are no installed apps associated with the universal link, the system opens the link in Safari." Custom URL schemes aren't supported, so universal links are required. If there are several URI records, the first one is used. Background reading only happens while the phone is in use, and is unavailable at certain times even with the display on. — [Apple: Adding support for background tag reading](https://developer.apple.com/documentation/corenfc/adding-support-for-background-tag-reading)
- Apps enable this through Associated Domains (an AASA file on the domain). One developer reports AASA validated but taps still opened Safari, with no confirmed fix in the thread. — [Apple Developer Forums 717558](https://developer.apple.com/forums/thread/717558)
- Capacitor plugins for Core NFC: `@capgo/capacitor-nfc` (v8.x tracks Capacitor 8; NFCNDEFReaderSession by default or NFCTagReaderSession; `write` to the last discovered tag; needs `NFCReaderUsageDescription` in Info.plist). `@capawesome-team/capacitor-nfc` (scan and write text/URI/MIME/external records; custom "Ready to Scan" alertMessage; physical device required). `@exxili/capacitor-nfc` (iOS 13+). — [Capgo README](https://cdn.jsdelivr.net/npm/@capgo/capacitor-nfc@8.2.2/README.md); [Capawesome NFC docs](https://capawesome.io/docs/sdks/capacitor/nfc/); [socket.dev @exxili/capacitor-nfc](https://socket.dev/npm/package/@exxili/capacitor-nfc)
- Home-screen web apps on iOS 26: sites added to the Home Screen open as web apps by default (users can turn off "Open as Web App"). Older guidance: links with `target=_blank` or out of scope open in Safari. — [heise: iOS 26 changed web app behaviour](https://heise.de/-10749652); [iDownloadBlog](https://www.idownloadblog.com/?p=1042117); [naildrivin5 braindump on iOS PWA](https://naildrivin5.com/blog/2023/08/24/braindump-of-pwa-on-ios.html)

### Inferences
- An NFC tap on iOS is a system-level link open, not an in-app navigation, so it goes to Safari (or the default browser since iOS 16.4) and opens a tab. No found source shows home-screen web apps capturing NFC/universal links. Treat "home-screen app captures the tap" as **not possible** (no positive evidence found).
- In-app scanning on iOS (the equivalent of Web NFC) requires a native app: a Core NFC reader session started by a button, which shows the system "Ready to Scan" sheet. Background universal-link handling into the app also requires the app plus an AASA file on the site's domain, which means hosting `/.well-known/apple-app-site-association` on a static host (feasible).
- Core NFC needs an iPhone 7 or later for reader sessions (from general knowledge, not verified this pass), while background reading needs XS or later (verified above).

### Gaps
- Whether iOS 26 home-screen web apps handle any incoming links was not verified with Apple docs.
- Current Core NFC entitlement and App Store requirements for 2026 were not checked.

## iOS audio: silent switch, Audio Session API, other no-audio causes

### Takeaway
The most likely cause of the iPhone user's silence is the ring/silent switch (or Action Button silent mode). Web Audio in Safari defaults to the "ambient" audio session category, which obeys the silent switch, while `<audio>`/`<video>` play anyway. On iOS 17+, setting `navigator.audioSession.type = 'playback'` before starting audio is the WebKit-endorsed fix. The API exists since Safari 16.4, but the fix is stated for iOS 17+. For older iOS, the workaround is playing a silent HTML `<audio>` element (unmute-ios-audio / swevans unmute).

### Cited Findings
- WebKit bug 237322 ("webaudio api is muted when the iOS ringer is muted", reported Mar 2022 on iOS 15): `<audio>`/`<video>` play with the switch on, Web Audio doesn't. Resolved "CONFIGURATION CHANGED" on Sep 25, 2024, when a WebKit engineer stated that starting with iOS 17 setting `navigator.audioSession.type = "playback"` keeps audio playing when muted, and that the default `ambient` type causes the muting. Earlier comments note Wikipedia's silent-`<audio>` workaround and that it makes lock-screen media controls appear. — [WebKit Bug 237322](https://bugs.webkit.org/show_bug.cgi?id=237322)
- `navigator.audioSession` is supported in Safari / iOS Safari 16.4+ (released 2023-03-27), listed as "limited availability". caniuse shows Chrome/Edge unsupported. One caniuse snapshot lists Firefox 161 as supported, which I could not confirm. — [caniuse navigator.audioSession](https://caniuse.com/mdn-api_navigator_audiosession); [web-features explorer: Audio session](https://web-platform-dx.github.io/web-features-explorer/features/audio-session)
- MDN marks AudioSession as experimental and not Baseline. Type values include "auto", "playback", "transient", "transient-solo", "ambient", "play-and-record". The spec is a W3C Working Draft. — [MDN AudioSession](https://developer.mozilla.org/en-US/docs/Web/API/AudioSession); [W3C Audio Session](https://www.w3.org/TR/audio-session/)
- Other reports: the AudioContext still gets suspended when the page goes to the background even with type 'playback'. "transient"/"transient-solo" can silence HTMLAudioElement on iOS 17/18 with the switch on. Media routed through MediaElementAudioSourceNode behaved inconsistently (uncompressed silent, compressed audible) in silent mode. Web Audio goes silent when another tab that had audio is closed (bug 276687). — [WebKit bug 261554](https://bugs.webkit.org/show_bug.cgi?id=261554); [WebKit bug 262781](https://bugs.webkit.org/show_bug.cgi?id=262781); [WebKit bug 276687](https://bugs.webkit.org/show_bug.cgi?id=276687); [WebKit bug 252746](https://bugs.webkit.org/show_bug.cgi?id=252746)
- Workarounds for older iOS: unmute-ios-audio notes that only HTML5 audio is allowed to play with the mute switch on, so it plays a silent `<audio>` track to switch the session category. swevans/unmute does the same (and handles visibility). — [feross/unmute-ios-audio](https://www.github.com/feross/unmute-ios-audio); [swevans/unmute](https://github.com/swevans/unmute)
- Sample rate: WebKit uses AVAudioSession to determine the hardware rate. The Web Audio spec requires `decodeAudioData` to resample to the context's rate. No source found showing that 4 kHz WAVs fail on Safari. — [WebKit bug 154538](https://bugs.webkit.org/show_bug.cgi?id=154538); search over WebKit Bugzilla found no 4 kHz-specific bug.

### Inferences
- Recommended iOS audio code: (1) `if ('audioSession' in navigator) navigator.audioSession.type = 'playback';` set once at startup, before creating/resuming the AudioContext. (2) Fallback for iOS < 17: within the same user tap, also `play()` a tiny silent looping `<audio>` element (data URI or a short MP3/M4A), as unmute.js does. (3) In the tap handler, `await ctx.resume()`, then check `ctx.state === 'running'`. Re-resume on `visibilitychange`/`pageshow` and on `ctx.onstatechange`. iOS can also put the context in a non-running "interrupted" state after calls or Siri (from general knowledge, not verified this pass). (4) Show an on-screen hint ("Turn off Silent mode / raise volume") if the state isn't running or after a failure.
- 4 kHz WAV: `decodeAudioData` should resample to 44.1/48 kHz, so it is unlikely to cause silence, but it's unverified for Safari. A defensive option is to pre-resample clips to 44.1 kHz (AAC/M4A or WAV). Note bug 262781 suggests uncompressed vs compressed sources can behave differently in silent mode for media elements.
- Each new tab opened by an NFC tap has its own AudioContext, which starts suspended and needs a fresh user gesture. This compounds problem (1) on iOS, since every tap opens a new tab that is silent until the user taps.
- Low Power Mode and Bluetooth routing: I found no source tying Low Power Mode to Web Audio muting. Bluetooth route changes can alter the hardware sample rate (WebKit reads it from AVAudioSession), which is a plausible but unverified cause.

### Gaps
- Low Power Mode effects on Web Audio: no source found.
- Whether `audioSession.type='playback'` works on iOS 16.4–16.x (the API exists there, but WebKit says the fix applies from iOS 17): unverified.
- Firefox 161 support for audioSession: unconfirmed and suspicious.

## Cross-tab coordination and self-closing tabs

### Takeaway
A tab opened by an NFC tap is opened by the OS/browser, not by script, so `window.close()` will very likely be refused ("Scripts may not close windows that were not opened by script"). The page cannot close itself reliably. BroadcastChannel (or `storage` events) lets the new tab hand the clip ID to an already-open session tab, but the user still ends up looking at the new tab, and on iOS the background tab's audio may be suspended. Better: avoid the new tab entirely (Web NFC on Android, native app on iOS), or make each new tab fully self-sufficient.

### Cited Findings
- Windows are script-closable if web content created them (`window.open()`, `target=_blank` links/forms without modifier keys). Windows opened through browser UI actions are often closable only if they have not been navigated (history length 1). Otherwise the browser logs "Scripts may not close windows that were not opened by script." — [MDN Window.close()](https://developer.mozilla.org/en-US/docs/Web/API/Window/close)
- iOS reports AudioContext suspension when the page is backgrounded, even with audioSession 'playback'. — [WebKit bug 261554](https://bugs.webkit.org/show_bug.cgi?id=261554)

### Inferences
- An NFC-intent tab has history length 1 at load, so `window.close()` might succeed under the "not navigated" rule in some browsers. This is unverified and unreliable: try it, but don't depend on it.
- Pattern if new tabs can't be avoided: on load, the new tab posts `{clip:'AO'}` on `new BroadcastChannel('ausc')`. An existing session tab that answers ("ack") takes over (it could switch clips). The new tab then shows "Session continues in your other tab" and attempts `window.close()`. With no ack, it runs standalone, restores session state (score, progress) from `localStorage`, and shows a "Tap to play" button for the audio unlock. On iOS, the existing tab is hidden, so its audio is likely suspended. Running standalone in the new tab with restored state is the more reliable choice there.
- Keep app state in `localStorage` so any tab can resume, and accept that tabs accumulate. Optionally show a tip about closing old tabs.

### Gaps
- No tested data on whether Chrome Android or Safari iOS allow `window.close()` in NFC-opened tabs.
