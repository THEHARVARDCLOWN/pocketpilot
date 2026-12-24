from pathlib import Path
import shutil

source = Path("outputs/pocketpilot-web")
dest = Path("outputs/pocketpilot-android/app/src/main/assets/www")
dest.mkdir(parents=True, exist_ok=True)
for name in ("styles.css", "kerala.css", "regional.css"):
    shutil.copy2(source/name, dest/name)
for file in (source/"assets").rglob("*"):
    if file.is_file() and file.suffix.lower() in {".svg", ".webp", ".png", ".jpg"}:
        target = dest / file.relative_to(source)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, target)
js = (source/"app.js").read_text(encoding="utf-8")
js = js.replace("await fetch('/api/", "await pocketFetch('/api/")
js = js.replace("Web demo · Payments are simulated. Real notification capture requires an Android app with user consent.",
                "Android · Enable notification capture in Settings. Simulated payments are available for testing.")
js = js.replace("The key stays in this page's memory and is cleared on refresh. Generating a recap or coaching review sends it to the local demo server for the AI request.",
                "The key stays in this app session. Generating a recap or coaching review sends it directly to your chosen provider.")
js = js.replace("Cannot reach the local demo server. See README.", "Could not complete the AI request. Check your connection.")
(dest/"app.js").write_text(js, encoding="utf-8")
html = (source/"index.html").read_text(encoding="utf-8")
html = html.replace("</body>", '  <script src="android.js" defer></script>\n</body>')
(dest/"index.html").write_text(html, encoding="utf-8")
