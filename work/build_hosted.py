"""Build outputs/pocketpilot-hosted: static files for any web host, with no Python server.

Run from the handoff root. Only artwork the app can show is copied.
"""
import re
import shutil
from pathlib import Path

source, dest = Path("outputs/pocketpilot-web"), Path("outputs/pocketpilot-hosted")
styles = ("styles.css", "kerala.css", "regional.css")
code = "".join((source / name).read_text(encoding="utf-8") for name in ("app.js", *styles))
used = set(re.findall(r"assets/[\w/.-]+\.svg", code)) | {"assets/favicon.svg"}
pages = ("home", "inbox", "coach", "recap", "history", "settings")
for block in re.findall(r"^  (\w+): \{name:.*?(?=^  \w+: \{name:|^\};)", code, re.S | re.M):
    entry = re.search(rf"^  {block}: \{{name:.*?(?=^  \w+: \{{name:|^\}};)", code, re.S | re.M)[0]
    if "look:'folk'" in entry:
        used |= {f"assets/{block}/town/{name}.svg" for name in ("welcome", "balance", *(f"scene-{page}" for page in pages))}
        used |= {f"assets/{block}/stickers/{name}.svg" for name in re.findall(r":'([\w-]+)'", re.search(r"stickers:\{(.*?)\}", entry)[1])}
used |= {f"assets/kerala/scenes/scene-{page}.svg" for page in pages}
used |= {f"assets/{theme}/ui/icon-{name}.svg" for theme in ("tamil", "kerala") for name in (*pages, "food", "transport", "shopping", "other")}
# styles.css still names earlier Tamil artwork that regional.css replaces, so it never loads.
replaced = re.compile(r"assets/tamil/(scenes/|ui/(upi-card|border-(kolam|woven)))")
used = sorted(name for name in used if not replaced.match(name) and (source / name).is_file())

# Clear old files but keep their folders: OneDrive marks folders read-only, which stops Windows deleting them.
if dest.exists():
    for old in dest.rglob("*"):
        if old.is_file():
            old.unlink()
for name in (*styles, "app.js", *used):
    (dest / name).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source / name, dest / name)
shutil.copyfile("work/hosted.js", dest / "hosted.js")
shutil.copyfile("docs/screenshots/social-card.png", dest / "social-card.png")
html = (source / "index.html").read_text(encoding="utf-8")
html = html.replace("</title>", """</title>
  <meta name="claude:search" content="A student budget app for tracking weekly spending in rupees. Sort simulated UPI payments by swiping, log expenses, follow a savings goal, search history, and read weekly coaching and monthly charts. Seven illustrated themes include Tamil Nadu, Kerala, Rajasthan, Punjab, West Bengal and Maharashtra. Also known as an expense tracker or money coach.">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://theharvardclown.github.io/pocketpilot/">
  <meta property="og:title" content="PocketPilot">
  <meta property="og:description" content="A student budget coach for everyday UPI spending, with seven themes.">
  <meta property="og:image" content="https://theharvardclown.github.io/pocketpilot/social-card.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="PocketPilot on two phones, showing the West Bengal and Punjab themes">
  <meta name="twitter:card" content="summary_large_image">""", 1)
html = html.replace("</body>", '  <script src="hosted.js" defer></script>\n</body>')
(dest / "index.html").write_text(html, encoding="utf-8", newline="\n")
print(f"Built {dest} with {len(used)} artwork files")
