# PocketPilot Android

Android prototype using the bundled PocketPilot interface in a WebView and Java for device notifications and optional AI requests. The Tamil Nadu, Kerala, Rajasthan, Punjab, West Bengal, Maharashtra and neutral themes, onboarding, swipe sorter, history, charts, weekly coach and monthly recap are included.

## Build

Open this directory in Android Studio with JDK 17 and Android SDK Platform 34 and Build Tools 34.0.0 installed. Accept the Android SDK license yourself when prompted.

On Windows run `gradlew.bat assembleDebug` from this directory. On macOS or Linux run `sh gradlew assembleDebug`. The debug APK is written to `app/build/outputs/apk/debug/app-debug.apk`. Android Studio can also run the app on a device or emulator. The minimum Android version is 8.0.

## Try notification capture

1. Complete setup with your own budget.
2. Open Settings in PocketPilot and select **Open Android notification access**.
3. Grant PocketPilot access in Android settings, return to the app and select **Turn capture on**.
4. An outgoing payment notification from PhonePe, Google Pay, Paytm or BHIM may appear in Inbox for review. Swipe left for Food, right for Shopping, up for Transport, or tap a category including Other.

Android grants notification-listener access at the app level. PocketPilot filters for the listed payment apps and looks for a rupee amount and outgoing-payment wording. It stores the amount, date and a short label locally, then asks you to confirm the category. Notification formats vary, and redacted, missing or differently worded alerts may be missed. Check the amount and merchant before saving. The sample payment button remains available for demos.

## AI

Coaching and recaps work on the device without a key. For optional AI, choose Groq or OpenAI in Settings and enter your own key and model. The key stays in WebView memory for the session and is cleared if you change provider. AI runs only when you request it, and aggregated spending figures go directly to the chosen provider. Groq has a free plan with limits and requires account holders to be 18 or older. OpenAI usage may incur charges. Budget records are stored in the app's WebView local storage.

## Verification

The standalone parser checks can be run with JDK 17.

```sh
javac -encoding UTF-8 -d out app/src/main/java/in/pocketpilot/app/PaymentParser.java app/src/main/java/in/pocketpilot/app/PaymentHistory.java tests/PaymentParserTest.java tests/PaymentHistoryTest.java
java -cp out in.pocketpilot.app.PaymentParserTest
java -cp out in.pocketpilot.app.PaymentHistoryTest
```

Real payment capture requires a physical Android device and testing with the relevant payment app. This is a prototype and has not been submitted to Google Play.
