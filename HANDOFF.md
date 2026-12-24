# PocketPilot developer handoff

## Product

PocketPilot is a student budget coach for reviewing everyday UPI spending against a weekly budget and savings goal. Students set a name, goal and theme, review expenses with a swipe or category button, and view weekly and monthly spending. Tamil Nadu, Kerala and neutral themes are included.

## Architecture and services

- Web: HTML, CSS, JavaScript and original SVG/WebP artwork. Python's standard-library HTTP server serves the demo and handles optional AI requests.
- Android: Java, Android SDK and WebView, with the web interface bundled as assets. A notification listener queues candidate payments for review. The app uses Android notification access only after the user enables capture.
- Storage: browser/WebView localStorage holds the budget, expenses and preferences. Android SharedPreferences holds the notification inbox queue and capture setting. There is no SQL database or hosted database. The source includes the JSON structures and initialization in app.js and PaymentStore.java. No personal localStorage or SharedPreferences data is included.
- Optional AI: coaching and recaps are written by local rules in app.js and need no key. In Settings the user can choose Groq (default model openai/gpt-oss-20b, Chat Completions API) or OpenAI (gpt-4.1-mini, Responses API) and enter their own key for the session. Changing provider clears the key. Web requests go through the local Python server. Android requests go from Java to the provider. Groq has a free plan with limits and requires account holders to be 18 or older. OpenAI usage may incur charges.
- No environment file is loaded by the current app. The root .env.example lists conventional variable names for future setup. Android Studio or the shell can supply the SDK location through ANDROID_HOME. Enter an AI key in the app when needed.

## Files

The original workspace layout is preserved under outputs/ and work/.

- outputs/pocketpilot-web/index.html, app.js and styles.css contain the interface, budget calculations, local state and interaction logic. kerala.css styles Kerala. regional.css holds one shared illustrated look plus a colour palette each for Tamil Nadu, Rajasthan, Punjab, West Bengal and Maharashtra.
- outputs/pocketpilot-web/server.py serves the demo and implements optional recap and coaching requests.
- outputs/pocketpilot-web/assets/ contains regional art, icons, borders, scene SVGs and card backgrounds.
- outputs/pocketpilot-android/ is the Android Gradle project. app/src/main/java/ contains MainActivity, PaymentListener, PaymentParser, PaymentStore and AiRequests. app/src/main/assets/www/ contains the bundled interface and Android integration. app/src/main/AndroidManifest.xml declares the app and listener.
- outputs/pocketpilot-android/gradle/wrapper/ and gradlew files pin the Gradle launcher. app/build.gradle sets the SDK and app versions. tests/ contains standalone parser checks.
- work/ contains the art, plan, guide and pitch generators, tests, Android web-sync script and capture helper. work/mobile_capture/ contains the original portrait web-demo screenshots used in the pitch deck.
- source-art/tamil-previous/ holds earlier Tamil artwork the app no longer uses. source-art/tamil/ contains the user-provided Tamil reference images. The copied prepare_tamil_assets.py and create_tamil_editorial.py use this relative location.

## Update the screenshots

Run `node work/capture_screenshots.mjs` from the root after changing the design. It needs Node 22 or newer and Edge or Chrome, and uses ffmpeg for the swipe clip. It refreshes docs/screenshots/ and the pictures used by the pitch deck, always with sample data.

## Host the web demo

Run `python work/build_hosted.py` from the root. It writes outputs/pocketpilot-hosted/, a static copy that any web host can serve without Python. work/hosted.js leaves out the optional AI controls, because those need server.py. Budgets are saved in each visitor's own browser. Rebuild after changing the web app.

## Run the web demo

Use Python 3. Run from the handoff root in PowerShell.

```powershell
python outputs/pocketpilot-web/server.py
```

Open http://127.0.0.1:8766/ in a browser. Use `python outputs/pocketpilot-web/server.py --port 8000` for another port. A static server can display the interface, but optional AI needs server.py. No package installation is needed for the web runtime.

Choose the sample dashboard or enter your own name, goal and weekly budget. In Inbox select Simulate UPI, send the sample to the inbox, then swipe left for Food, right for Shopping, up for Transport, or tap Other. Check Home, History, Recap and Coach. Change themes in Settings. For optional AI, enter your own key in Settings and explicitly request a recap or coaching review.

## Build and run Android

1. Install Android Studio with JDK 17, Android SDK Platform 34 and Build Tools 34.0.0. Accept the SDK terms yourself when prompted. Gradle needs network access on the first build.
2. Open outputs/pocketpilot-android in Android Studio, allow Gradle sync, and select an emulator or device running Android 8.0 or newer. Run the app from the IDE.
3. Alternatively, from the handoff root use the commands below. Set ANDROID_HOME to your SDK directory if the build cannot locate it.

```powershell
Set-Location outputs/pocketpilot-android
.\gradlew.bat assembleDebug
```

The debug APK is written to app/build/outputs/apk/debug/app-debug.apk. This is a prototype build. The user reported that Play Protect resisted installation of the earlier debug APK. Prototype releases with a debug APK are at https://github.com/THEHARVARDCLOWN/pocketpilot/releases/latest .

For a real notification test, complete personal setup, open PocketPilot Settings, open Android notification access, grant access if you choose, then turn capture on. An outgoing alert from a supported payment app may appear in Inbox. Check the amount and label before categorizing. PhonePe, Google Pay, Paytm and BHIM are the intended sources. Real payment capture still needs physical-device validation. No actual payment is initiated by PocketPilot.

## Checks

From the handoff root, run the local tests. Python tests use mocked API responses.

```powershell
python -m unittest discover -s work -p "test_*.py"
node --check outputs/pocketpilot-web/app.js
node work/test_weekly_coach.js
node work/test_local_coach.js
New-Item -ItemType Directory -Force work/parser-out | Out-Null
javac -encoding UTF-8 -d work/parser-out outputs/pocketpilot-android/app/src/main/java/in/pocketpilot/app/PaymentParser.java outputs/pocketpilot-android/app/src/main/java/in/pocketpilot/app/PaymentHistory.java outputs/pocketpilot-android/tests/PaymentParserTest.java outputs/pocketpilot-android/tests/PaymentHistoryTest.java
java -cp work/parser-out in.pocketpilot.app.PaymentParserTest
java -cp work/parser-out in.pocketpilot.app.PaymentHistoryTest
```

After changing the web interface, run `python work/sync_android_web.py` from the root to copy the shared interface into the Android project. The Android-specific android.js remains in the Android assets.

## Art and presentation work

The generated SVGs are already included. Most generators in work/ run from the handoff root. The current Tamil stickers, borders and scenes come from `python work/create_tamil_stickers.py`. The Rajasthan, Punjab, West Bengal and Maharashtra artwork comes from `python work/create_regional_themes.py`. Both share work/art_kit.py and use only the standard library. To add a region: add its artwork to REGIONS in create_regional_themes.py, a palette block to regional.css, and an entry to `themes` in app.js, and a savings jar to `jars` in app.js. The older create_tamil_*.py scripts made the previous artwork. The Tamil artwork scripts may overwrite generated assets, so work on a separate copy when experimenting. The original references are in source-art/tamil. The art and PDF scripts need Python packages listed in requirements-docs.txt. The pitch generator uses Windows Segoe UI and Consolas fonts from C:/Windows/Fonts. To rebuild the pitch deck, run `python work/make_pitch.py` from the root. It writes outputs/pitch_deck.pdf using the included mobile captures.

## Status and limits

- The web demo runs locally with sample payments, onboarding, swipe categorization, history, charts, savings goals and local coaching insights.
- The Android debug build compiled successfully in the original workspace. Parser checks passed. Real UPI notification formats and device behavior remain unverified. Missing or differently worded alerts may be missed.
- AI requires a user-provided key and an explicit request. Live provider responses were not verified in this handoff. The web demo's payment notifications are simulated.
- The static web demo is at https://theharvardclown.github.io/pocketpilot/ , published by .github/workflows/pages.yml on every push to main. There is no Play Store release. Browser data stays on the device. The handoff contains no personal browser or app data.

## Decisions

- We kept the web demo repeatable with simulated payments and local calculations, so it can be demonstrated without an API key.
- The Android version reuses the web interface and adds Java notification handling. Review happens before a candidate becomes an expense.
- The user requested smoother swipes, their own API keys, Tamil Nadu artwork in charts and controls, then Kerala artwork. Regional themes share the same app flows.
- The original 90-minute constraint was dropped. The build evolved through ChatGPT prompting and iteration.

## Last work and next steps

The latest change added real portrait mobile-web screenshots to slides 3 and 4 of the pitch deck, labeled as real screenshots and identified as sample data. The deck remains nine slides.

1. Validate notification capture on physical Android devices with the supported payment apps.
2. Refine parsing and duplicate handling from observed formats, then test review and correction flows.
3. Prepare a release build and a test distribution plan. Collect student feedback before a wider rollout.
4. Verify optional AI responses with a user-provided key and check provider usage costs.

## Handoff boundaries

Generated APKs, ZIPs, PDFs, render previews, SDK downloads, Gradle caches, Python caches and build directories are omitted. Recreate the documents and builds from the included sources. No .env files or personal app storage are included. No inline credential replacements were made. The copied application sources match the previously packaged source archives. An embedded-credential audit was not performed.
