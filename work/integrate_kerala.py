from pathlib import Path
base = Path("outputs/pocketpilot-web")
css = (base/"styles.css").read_text(encoding="utf-8")
first = css.index("/* Tamil Nadu printed borders")
last = css.index("/* Tamil Nadu paper scenes")
regional = css[first:last] + css[last:]
regional = (regional.replace('data-theme="tamil"', 'data-theme="kerala"')
    .replace("assets/tamil/", "assets/kerala/")
    .replace("border-kolam.svg","border-flowers.svg")
    .replace("border-woven.svg","border-kasavu.svg")
    .replace("scenes/woven-tile.svg","scenes/kasavu-tile.svg")
    .replace("scenes/kolam-tile.svg","scenes/flower-tile.svg")
    .replace("scenes/seal.svg","art/pookalam.svg")
    .replace("#244639","#663a28")
    .replace("#276b56","#8b472e")
    .replace("#174b3c","#66321e")
    .replace("#28654f","#376b57")
    .replace("#54745c","#9a6942"))
regional += """
:root[data-theme="kerala"] .brand-mark img { width:40px; height:40px; }
:root[data-theme="kerala"] .chart-column small { font-family:"Nirmala UI",serif; font-size:12px; }
:root[data-theme="kerala"] .balance-panel { background-color:#703b28; }
:root[data-theme="kerala"] .chart-weave-area { fill:#c99a43; opacity:.16; }
:root[data-theme="kerala"] .chart-underlay { stroke:#c99a43; }
:root[data-theme="kerala"] .theme-art.kerala { background:#f2dfb4; }
:root[data-theme="kerala"] .payment-card .payment-card-mark { color:#75432a; }
"""
(base/"kerala.css").write_text(regional,encoding="utf-8")

js = (base/"app.js").read_text(encoding="utf-8")
js = js.replace("state.theme === 'tamil' ? 'lang=\"ta\"' : ''",
                "state.theme === 'tamil' ? 'lang=\"ta\"' : state.theme === 'kerala' ? 'lang=\"ml\"' : ''")
js = js.replace("""'<img class="empty-art" src="assets/tamil/editorial/jasmine-garland.svg" alt="">' : icon('inbox',34)""",
                """'<img class="empty-art" src="assets/tamil/editorial/jasmine-garland.svg" alt="">' : state.theme === 'kerala' ? '<img class="empty-art" src="assets/kerala/art/nilavilakku.svg" alt="">' : icon('inbox',34)""")
js = js.replace("art:'Mural-inspired', description:'Ochre tones and botanical borders'",
                "art:'Kasavu & pookalam', description:'Backwaters, brass and floral borders'")
(base/"app.js").write_text(js,encoding="utf-8")
html = (base/"index.html").read_text(encoding="utf-8")
html = html.replace('<link rel="stylesheet" href="styles.css">','<link rel="stylesheet" href="styles.css">\n  <link rel="stylesheet" href="kerala.css">')
(base/"index.html").write_text(html,encoding="utf-8")
