<div align="center">

<img src="outputs/pocketpilot-web/assets/favicon.svg" width="88" alt="">

# PocketPilot

**A student budget coach for everyday UPI spending**

Set a weekly budget and a savings goal, sort payments with a swipe, and see where the money goes.

[![Tests and web demo](https://github.com/THEHARVARDCLOWN/pocketpilot/actions/workflows/pages.yml/badge.svg)](https://github.com/THEHARVARDCLOWN/pocketpilot/actions/workflows/pages.yml)
[![Latest release](https://img.shields.io/github/v/release/THEHARVARDCLOWN/pocketpilot?color=571822)](https://github.com/THEHARVARDCLOWN/pocketpilot/releases/latest)

**[Try the web demo](https://theharvardclown.github.io/pocketpilot/)** · **[Download the latest release](https://github.com/THEHARVARDCLOWN/pocketpilot/releases/latest)**

<img src="docs/screenshots/desktop-home.webp" width="900" alt="PocketPilot home page in the Tamil Nadu theme, with ₹1,055 available to spend and a savings goal">

</div>

> [!NOTE]
> PocketPilot is a prototype. Payments in the web demo are simulated, and the screenshots show sample data. The Android app has not yet been tested with real payment alerts on a phone.

## Sort payments with a swipe

<table>
<tr>
<td width="300"><img src="docs/screenshots/swipe.webp" width="280" alt="Three simulated payments being swiped into Food, Shopping and Transport"></td>
<td>

New payments wait in the inbox until you give them a category.

| Gesture | Category |
|---|---|
| Swipe left | Food |
| Swipe right | Shopping |
| Swipe up | Transport |
| Tap | Any category, including Other |

PocketPilot suggests a category from the payment name. Every choice can be undone.

</td>
</tr>
</table>

## On your phone

<table>
<tr>
<td width="20%"><img src="docs/screenshots/phone-home.webp" width="100%" alt="Home page on a phone"></td>
<td width="20%"><img src="docs/screenshots/phone-inbox.webp" width="100%" alt="Payment inbox on a phone"></td>
<td width="20%"><img src="docs/screenshots/phone-coach.webp" width="100%" alt="Budget coach on a phone"></td>
<td width="20%"><img src="docs/screenshots/phone-recap.webp" width="100%" alt="Monthly recap on a phone"></td>
<td width="20%"><img src="docs/screenshots/phone-history.webp" width="100%" alt="Transaction history on a phone"></td>
</tr>
<tr>
<td align="center"><b>Home</b><br>What is left to spend this week</td>
<td align="center"><b>Inbox</b><br>Payments to sort</td>
<td align="center"><b>Coach</b><br>Habits and purchase planning</td>
<td align="center"><b>Recap</b><br>Monthly trends</td>
<td align="center"><b>History</b><br>Search, filter and edit</td>
</tr>
</table>

## Watch your savings jar fill

<img src="docs/screenshots/jars.webp" width="100%" alt="Seven savings jars holding coins: a brass kudam, a bharani jar, a blue pottery vase, a chaati, a Lakshmi coin pot, a copper kalash and a glass jar">

Each theme has its own jar. Every time you open the app, coins drop in up to the share of your goal you have saved.

## Coaching and recaps

| Weekly coaching | Monthly recap |
|---|---|
| ![Budget coach page in the Maharashtra theme](docs/screenshots/desktop-coach.webp) | ![Monthly recap page in the Rajasthan theme](docs/screenshots/desktop-recap.webp) |

Both are worked out on your device and need no account or key. When you run the app locally, you can also ask Groq or OpenAI to rewrite them using your own key.

## Seven themes

Switch from the button at the top of any page. All the artwork is original SVG, drawn by the scripts in [`work/`](work).

<table>
<tr>
<td width="50%" align="center"><img src="docs/screenshots/theme-tamil.webp" width="100%" alt="Tamil Nadu theme"><br><b>Tamil Nadu</b><br>Gopuram and kolam</td>
<td width="50%" align="center"><img src="docs/screenshots/theme-kerala.webp" width="100%" alt="Kerala theme"><br><b>Kerala</b><br>Kasavu and pookalam</td>
</tr>
<tr>
<td width="50%" align="center"><img src="docs/screenshots/theme-rajasthan.webp" width="100%" alt="Rajasthan theme"><br><b>Rajasthan</b><br>Hawa Mahal and bandhani</td>
<td width="50%" align="center"><img src="docs/screenshots/theme-punjab.webp" width="100%" alt="Punjab theme"><br><b>Punjab</b><br>Dhol and phulkari</td>
</tr>
<tr>
<td width="50%" align="center"><img src="docs/screenshots/theme-bengal.webp" width="100%" alt="West Bengal theme"><br><b>West Bengal</b><br>Howrah and alpona</td>
<td width="50%" align="center"><img src="docs/screenshots/theme-maharashtra.webp" width="100%" alt="Maharashtra theme"><br><b>Maharashtra</b><br>Warli and Paithani</td>
</tr>
<tr>
<td width="50%" align="center"><img src="docs/screenshots/theme-neutral.webp" width="100%" alt="Neutral theme"><br><b>Neutral</b><br>Minimal</td>
<td width="50%" align="center"><img src="docs/screenshots/desktop-themes.webp" width="100%" alt="Theme picker"><br><b>Theme picker</b><br>Previews as you choose</td>
</tr>
</table>

## How it works

```mermaid
flowchart TB
  A[Android payment alert] --> C[Inbox]
  B[Simulated payment] --> C
  C -->|You pick a category| D[Saved on your device]
  D --> E[Home and History]
  D --> F[Coach and Recap]
```

- **Your budget stays with you.** It is saved in your browser or in the Android app. There is no PocketPilot account or database.
- **AI is optional and runs only when you ask.** It receives spending totals and your weekly allowance, never your name or merchants. Your key is kept in memory for the session and is not saved.
- **Alerts are filtered on the phone.** The Android app looks only at PhonePe, Google Pay, Paytm and BHIM, and every payment waits for your review.

## Run it yourself

You need Python 3 and nothing else.

```sh
git clone https://github.com/THEHARVARDCLOWN/pocketpilot.git
cd pocketpilot
python outputs/pocketpilot-web/server.py
```

Then open http://127.0.0.1:8766/.

For Android, open `outputs/pocketpilot-android` in Android Studio or follow the [build notes](outputs/pocketpilot-android/README.md).

## Development

| Folder | Contents |
|---|---|
| [`outputs/pocketpilot-web/`](outputs/pocketpilot-web) | Web app in plain HTML, CSS and JavaScript, with a small Python server |
| [`outputs/pocketpilot-android/`](outputs/pocketpilot-android) | Android app in Java, showing the same web interface |
| [`work/`](work) | Artwork generators, build scripts and tests |
| [`docs/screenshots/`](docs/screenshots) | The pictures on this page |

| Task | Command |
|---|---|
| Run the Python tests | `python -m unittest discover -s work -p "test_*.py"` |
| Check every page in a real browser | `node work/check_ui.mjs` (needs Node 22+, and Edge or Chrome) |
| Run the JavaScript tests | `node work/test_local_coach.js` and `node work/test_weekly_coach.js` |
| Copy web changes into Android | `python work/sync_android_web.py` |
| Build a static copy for any web host | `python work/build_hosted.py` |
| Retake the screenshots | `node work/capture_screenshots.mjs` |

Every push to `main` runs the web app's tests, then publishes the static copy to GitHub Pages. That copy leaves out AI rewriting, which needs the Python server.

[HANDOFF.md](HANDOFF.md) covers the design decisions, known limits and how to add a theme. It mentions `source-art/` and `MANIFEST.txt`, which are not in this repository and are not needed to run the app.
