# PocketPilot

A student budget coach for everyday UPI spending. Set a weekly budget and a savings goal, sort payments with a swipe, and see where the money goes.

**[Try the web demo](https://theharvardclown.github.io/pocketpilot/)** · **[Download the latest release](https://github.com/THEHARVARDCLOWN/pocketpilot/releases/latest)**

<p>
  <img src="outputs/pocketpilot-web/assets/tamil/town/welcome.svg" width="49%" alt="Tamil Nadu theme artwork with a gopuram and peacock">
  <img src="outputs/pocketpilot-web/assets/rajasthan/town/welcome.svg" width="49%" alt="Rajasthan theme artwork with Hawa Mahal and a camel">
  <img src="outputs/pocketpilot-web/assets/bengal/town/welcome.svg" width="49%" alt="West Bengal theme artwork with Howrah Bridge and an owl">
  <img src="outputs/pocketpilot-web/assets/punjab/town/welcome.svg" width="49%" alt="Punjab theme artwork with a tractor and a dhol">
</p>

## Features

- Weekly budget, savings goal and daily allowance
- Swipe inbox for sorting payments into categories
- Searchable history, weekly chart and monthly recap
- Built-in coaching that works offline, with optional AI rewriting using your own Groq or OpenAI key
- Seven themes: Tamil Nadu, Kerala, Rajasthan, Punjab, West Bengal, Maharashtra and Neutral
- Android app that can read UPI payment notifications, only after you turn that on

In the web demo, payments are simulated. Budgets are saved in your own browser.

## Run the web demo

You need Python 3 and nothing else. From the repository root:

```
python outputs/pocketpilot-web/server.py
```

Then open the address it prints.

To make a static copy for any web host, run `python work/build_hosted.py`. It writes `outputs/pocketpilot-hosted/`, without the optional AI rewriting, which needs the Python server. Every push to `main` runs the tests and publishes this copy to GitHub Pages.

## What is here

| Folder | Contents |
|---|---|
| `outputs/pocketpilot-web/` | Web app and local server |
| `outputs/pocketpilot-android/` | Android project ([build notes](outputs/pocketpilot-android/README.md)) |
| `work/` | Artwork generators, Android sync script, tests |

After changing the web app, run `python work/sync_android_web.py` to update the Android copy.

## Tests

```
python -m unittest discover -s work -p "test_*.py"
node work/test_local_coach.js
node work/test_weekly_coach.js
```

[HANDOFF.md](HANDOFF.md) covers the architecture and how to add a theme. It mentions a `source-art/` folder of reference pictures and a `MANIFEST.txt`; neither is included in this repository, and the app does not need them.
