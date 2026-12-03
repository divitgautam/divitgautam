"""Generates the branded SVG cards for Divit's GitHub profile (The Data Wolf)."""
from pathlib import Path

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

BG = "#0B1220"
CARD = "#111A2E"
LINE = "#22304D"
TEXT = "#E6EDF7"
MUTED = "#8A9BB8"
GOLD = "#F2C811"
ICE = "#38BDF8"
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "Consolas, 'SFMono-Regular', Menlo, 'Courier New', monospace"


def wolf(scale=1.0, eye_glow=True):
    """Original low-poly wolf head, centred on (0,0), about 140 x 175 units."""
    L = [  # (points, fill) for the left half; the right half is mirrored with other shades
        ("-48,-95 -22,-48 -58,-30", "#7E8FAD"),
        ("-44,-80 -28,-50 -50,-38", "#2A3550"),
        ("-22,-48 0,-40 0,-10 -22,-2", "#D5DEEC"),
        ("-58,-30 -22,-48 -22,-2 -70,10", "#9AA9C3"),
        ("-70,10 -22,-2 -14,30 -40,40", "#6B7A97"),
        ("-22,-2 0,-10 0,58 -14,30", "#BCC8DB"),
        ("-40,40 -14,30 0,58 0,80", "#55637F"),
    ]
    R_SHADES = ["#64759A", "#232D45", "#B9C5D8", "#7C8BA7", "#4F5D79", "#A3B0C6", "#424F6A"]
    parts = []
    for pts, fill in L:
        parts.append(f'<polygon points="{pts}" fill="{fill}"/>')
    for (pts, _), fill in zip(L, R_SHADES):
        mirrored = " ".join(f"{-float(p.split(',')[0]):g},{p.split(',')[1]}" for p in pts.split())
        parts.append(f'<polygon points="{mirrored}" fill="{fill}"/>')
    eye_cls = ' class="eye"' if eye_glow else ""
    parts.append(f'<polygon{eye_cls} points="-32,-6 -14,0 -28,5" fill="{GOLD}"/>')
    parts.append(f'<polygon{eye_cls} points="32,-6 14,0 28,5" fill="{GOLD}"/>')
    parts.append('<polygon points="-10,54 10,54 0,66" fill="#0B1220"/>')
    return f'<g transform="scale({scale})" stroke="#0B1220" stroke-width="1.2" stroke-linejoin="round">{"".join(parts)}</g>'


def save(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- hero
ticks = []
import math
for i in range(60):
    a = i * 6
    long = i % 5 == 0
    r1, r2 = (132, 146) if long else (136, 143)
    col = GOLD if i % 15 < 4 else (ICE if i % 15 < 7 else "#2B3A5C")
    x1, y1 = r1 * math.cos(math.radians(a)), r1 * math.sin(math.radians(a))
    x2, y2 = r2 * math.cos(math.radians(a)), r2 * math.sin(math.radians(a))
    ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{3 if long else 2}" stroke-linecap="round"/>')

kpis = [("4+", "years in data"), ("3", "companies"), ("2", "CRMs: D365 + SFDC"), ("NOW", "open to work")]
kpi_svg = []
for i, (v, label) in enumerate(kpis):
    x = 380 + i * 148
    vcol = "#4ADE80" if v == "NOW" else GOLD
    kpi_svg.append(f'''<g class="kpi" style="animation-delay:{0.9 + i * 0.15:.2f}s">
      <rect x="{x}" y="262" width="136" height="74" rx="12" fill="#0E1628" stroke="{LINE}"/>
      <text x="{x + 16}" y="298" font-family="{SANS}" font-size="26" font-weight="700" fill="{vcol}">{v}</text>
      <text x="{x + 16}" y="321" font-family="{SANS}" font-size="12.5" fill="{MUTED}">{label}</text>
    </g>''')

hero = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="380" viewBox="0 0 1000 380" role="img" aria-label="Divit Gautam, The Data Wolf. BI and Sales Ops Data Analyst.">
  <style>
    .spin {{ transform-box: fill-box; transform-origin: center; animation: spin 40s linear infinite; }}
    .spin-r {{ transform-box: fill-box; transform-origin: center; animation: spin 22s linear infinite reverse; }}
    .eye {{ animation: glow 3s ease-in-out infinite; }}
    .fade {{ opacity: 0; animation: fade .7s ease-out forwards; }}
    .kpi {{ opacity: 0; animation: rise .6s ease-out forwards; }}
    .caret {{ animation: blink 1s step-end infinite; }}
    .orb {{ animation: pulse 4s ease-in-out infinite; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes glow {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .45; }} }}
    @keyframes fade {{ to {{ opacity: 1; }} }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @keyframes pulse {{ 0%,100% {{ opacity: .35; }} 50% {{ opacity: .7; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; opacity: 1 !important; }} }}
  </style>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0F1A30"/><stop offset="1" stop-color="{BG}"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="{ICE}" stop-opacity=".35"/><stop offset="1" stop-color="{ICE}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="name" x1="0" x2="1">
      <stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C9D6E8"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="998" height="378" rx="22" fill="url(#bg)" stroke="{LINE}" stroke-width="1.5"/>
  <!-- faint grid, a nod to dashboards -->
  <g stroke="#16213A" stroke-width="1">
    {''.join(f'<line x1="{x}" y1="1" x2="{x}" y2="379"/>' for x in range(40, 1000, 40))}
    {''.join(f'<line x1="1" y1="{y}" x2="999" y2="{y}"/>' for y in range(40, 380, 40))}
  </g>
  <rect x="1" y="1" width="998" height="378" rx="22" fill="none" stroke="{LINE}" stroke-width="1.5"/>

  <g transform="translate(185 190)">
    <circle class="orb" r="150" fill="url(#halo)"/>
    <g class="spin">{''.join(ticks)}</g>
    <circle class="spin-r" r="122" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="4 10"/>
    <circle r="112" fill="#0E1628" stroke="#2B3A5C" stroke-width="2"/>
    <g transform="translate(0 -6)">{wolf(0.95)}</g>
  </g>

  <g class="fade" style="animation-delay:.1s">
    <text x="380" y="70" font-family="{MONO}" font-size="15" fill="#4ADE80">~/github $ <tspan fill="{TEXT}">whoami</tspan><tspan class="caret" fill="{GOLD}"> ▋</tspan></text>
  </g>
  <g class="fade" style="animation-delay:.3s">
    <text x="378" y="122" font-family="{SANS}" font-size="46" font-weight="800" fill="url(#name)">Divit Gautam</text>
  </g>
  <g class="fade" style="animation-delay:.5s">
    <text x="380" y="152" font-family="{SANS}" font-size="18" font-weight="600" fill="{GOLD}">THE DATA WOLF  <tspan fill="{MUTED}" font-weight="400">·  @thedatawolf.divit</tspan></text>
  </g>
  <g class="fade" style="animation-delay:.7s" font-family="{SANS}" font-size="15" fill="{TEXT}">
    <circle cx="386" cy="181" r="4" fill="{GOLD}"/><text x="398" y="186">BI &amp; Sales Ops Data Analyst · Power BI · DAX · SQL · Python</text>
    <circle cx="386" cy="206" r="4" fill="{ICE}"/><text x="398" y="211">Chandigarh, India · turning CRM data into revenue decisions</text>
    <circle cx="386" cy="231" r="4" fill="#4ADE80"/><text x="398" y="236">Learning: Microsoft Fabric · Databricks · Snowflake · PySpark</text>
  </g>
  {''.join(kpi_svg)}
</svg>'''
save("hero.svg", hero)

# ---------------------------------------------------------------- chat
msgs = [
    ("in", "Hey! Quick intro?"),
    ("out", "I'm Divit, a BI & Sales Ops analyst. I turn messy CRM data into clear revenue calls."),
    ("in", "What do you build?"),
    ("out", "Power BI dashboards, DAX models, SQL pipelines and Python ML forecasts."),
    ("in", "Open to work?"),
    ("out", "Yes, available immediately. Let's talk."),
]
y = 92
bubbles = []
delay = 0.4
for side, text in msgs:
    w = int(len(text) * 7.7) + 36
    if side == "in":
        x, fill, tcol = 40, "#1C2740", TEXT
    else:
        x, fill, tcol = 960 - w, GOLD, "#111111"
    if side == "out":
        bubbles.append(f'''<g class="typing" style="animation-delay:{delay:.1f}s">
          <rect x="{960 - 64}" y="{y}" width="64" height="34" rx="17" fill="#2A2410"/>
          <circle class="d1" cx="{960 - 46}" cy="{y + 17}" r="4" fill="{GOLD}"/><circle class="d2" cx="{960 - 32}" cy="{y + 17}" r="4" fill="{GOLD}"/><circle class="d3" cx="{960 - 18}" cy="{y + 17}" r="4" fill="{GOLD}"/>
        </g>''')
        delay += 0.9
    bubbles.append(f'''<g class="msg" style="animation-delay:{delay:.1f}s">
      <rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="{fill}"/>
      <text x="{x + 18}" y="{y + 22}" font-family="{SANS}" font-size="14.5" font-weight="{600 if side == 'out' else 500}" fill="{tcol}">{text.replace('&', '&amp;')}</text>
    </g>''')
    delay += 0.7 if side == "in" else 1.0
    y += 46

chat_h = y + 30
chat = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{chat_h}" viewBox="0 0 1000 {chat_h}" role="img" aria-label="Chat-style intro: Divit is a BI and Sales Ops analyst, builds Power BI dashboards, DAX models, SQL pipelines and ML forecasts, and is open to work.">
  <style>
    .msg {{ opacity: 0; animation: pop .45s ease-out forwards; }}
    .typing {{ opacity: 0; animation: typing .9s linear forwards; }}
    .d1, .d2, .d3 {{ animation: bounce .6s ease-in-out infinite; }}
    .d2 {{ animation-delay: .15s; }} .d3 {{ animation-delay: .3s; }}
    .live {{ animation: live 2s ease-in-out infinite; }}
    @keyframes pop {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    @keyframes typing {{ 0% {{ opacity: 0; }} 10%, 85% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    @keyframes bounce {{ 0%,100% {{ opacity: .3; }} 50% {{ opacity: 1; }} }}
    @keyframes live {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .3; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .msg {{ opacity: 1; }} .typing {{ display: none; }} }}
  </style>
  <rect x="1" y="1" width="998" height="{chat_h - 2}" rx="22" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>
  <line x1="1" y1="68" x2="999" y2="68" stroke="{LINE}"/>
  <circle cx="58" cy="35" r="22" fill="#0E1628" stroke="{GOLD}" stroke-width="1.5"/>
  <g transform="translate(58 37)">{wolf(0.17, eye_glow=False)}</g>
  <text x="92" y="31" font-family="{SANS}" font-size="16" font-weight="700" fill="{TEXT}">Divit · The Data Wolf</text>
  <circle class="live" cx="98" cy="48" r="4" fill="#4ADE80"/>
  <text x="108" y="52" font-family="{MONO}" font-size="12.5" fill="#4ADE80">online · usually replies with a dashboard</text>
  <text x="960" y="40" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">#sales-ops  #power-bi  #dax</text>
  {''.join(bubbles)}
</svg>'''
save("chat.svg", chat)

# ---------------------------------------------------------------- pipeline (tech stack)
cols = [
    ("01 · SOURCE", ICE, ["Dynamics 365", "Salesforce", "SQL Server / Postgres", "Excel · CSV · APIs"]),
    ("02 · TRANSFORM", "#A78BFA", ["Power Query (M)", "Python · Pandas", "SQL · CTEs · windows", "PySpark (learning)"]),
    ("03 · MODEL", "#4ADE80", ["DAX measures", "Star-schema models", "Microsoft Fabric", "scikit-learn · ML"]),
    ("04 · INSIGHT", GOLD, ["Power BI dashboards", "Pipeline & win-rate", "Revenue forecasts", "Copilot · Automate"]),
]
xs = [40, 285, 530, 775]
bw, bh = 185, 44
ys = [110, 170, 230, 290]
nodes, heads, flows = [], [], []
for ci, (title, col, items) in enumerate(cols):
    x = xs[ci]
    heads.append(f'<text x="{x}" y="80" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.5" fill="{col}">{title}</text>')
    for ri, label in enumerate(items):
        yy = ys[ri]
        nodes.append(f'''<g class="node" style="animation-delay:{0.15 * ci + 0.06 * ri:.2f}s">
          <rect x="{x}" y="{yy}" width="{bw}" height="{bh}" rx="10" fill="#0E1628" stroke="{col}" stroke-opacity=".55"/>
          <rect x="{x}" y="{yy}" width="5" height="{bh}" rx="2" fill="{col}"/>
          <text x="{x + 18}" y="{yy + 27}" font-family="{SANS}" font-size="14" font-weight="600" fill="{TEXT}">{label.replace('&', '&amp;')}</text>
        </g>''')
links = [(0, 0, 0), (0, 1, 1), (0, 2, 2), (0, 3, 0),
         (1, 0, 0), (1, 1, 3), (1, 2, 1), (1, 3, 2),
         (2, 0, 1), (2, 1, 0), (2, 2, 0), (2, 3, 2), (2, 2, 3)]
for i, (ci, r1, r2) in enumerate(links):
    x1 = xs[ci] + bw
    x2 = xs[ci + 1]
    y1 = ys[r1] + bh / 2
    y2 = ys[r2] + bh / 2
    mx = (x1 + x2) / 2
    d = f"M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}"
    col = cols[ci + 1][1]
    flows.append(f'<path d="{d}" fill="none" stroke="#2B3A5C" stroke-width="2"/>')
    flows.append(f'<path class="flow" style="animation-delay:-{i * 0.37:.2f}s" d="{d}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 14"/>')
    flows.append(f'<circle r="3.5" fill="{col}"><animateMotion dur="{2.4 + (i % 3) * 0.5:.1f}s" begin="{i * 0.3:.1f}s" repeatCount="indefinite" path="{d}"/></circle>')

pipe = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="380" viewBox="0 0 1000 380" role="img" aria-label="Tech stack as a data pipeline. Sources: Dynamics 365, Salesforce, SQL Server and Postgres, Excel and APIs. Transform: Power Query, Python and Pandas, SQL, PySpark. Model: DAX, star-schema models, Microsoft Fabric, scikit-learn. Insight: Power BI dashboards, pipeline and win-rate, revenue forecasts, Copilot Studio and Power Automate.">
  <style>
    .flow {{ animation: flow 1.6s linear infinite; }}
    .node {{ opacity: 0; animation: rise .5s ease-out forwards; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -40; }} }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .node {{ opacity: 1; }} }}
  </style>
  <rect x="1" y="1" width="998" height="378" rx="22" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>
  <text x="40" y="46" font-family="{SANS}" font-size="20" font-weight="800" fill="{TEXT}">How I hunt for insight</text>
  <text x="960" y="46" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{MUTED}">raw CRM data  →  decisions</text>
  {''.join(flows)}
  {''.join(heads)}
  {''.join(nodes)}
</svg>'''
save("pipeline.svg", pipe)

# ---------------------------------------------------------------- career timeline
X0, X1 = 150, 950
Y0 = 2022.0
SPAN = 5.5  # 2022.0 -> 2027.5
def xpos(year, month):
    return X0 + ((year - Y0) + (month - 1) / 12) / SPAN * (X1 - X0)

jobs = [
    ("Code Brew Labs", "Data Analyst", (2022, 5), (2023, 1), ICE),
    ("Teleperformance", "Data Analyst", (2023, 1), (2024, 9), "#A78BFA"),
    ("Cotiviti", "Sales Ops Data Analyst", (2024, 9), (2026, 8), GOLD),
]
rows = []
for i, (co, role, s, e, col) in enumerate(jobs):
    yy = 96 + i * 62
    xa, xb = xpos(*s), xpos(*e)
    rows.append(f'''<g>
      <text x="40" y="{yy + 15}" font-family="{SANS}" font-size="14" font-weight="700" fill="{TEXT}">{co}</text>
      <text x="40" y="{yy + 33}" font-family="{SANS}" font-size="12" fill="{MUTED}">{role}</text>
      <rect x="{xa:.1f}" y="{yy}" width="{xb - xa:.1f}" height="30" rx="8" fill="{col}" fill-opacity=".2"/>
      <rect class="bar" style="animation-delay:{0.3 + i * 0.35:.2f}s" x="{xa:.1f}" y="{yy}" width="{xb - xa:.1f}" height="30" rx="8" fill="{col}"/>
      <text class="lbl" style="animation-delay:{0.9 + i * 0.35:.2f}s" x="{(xa + 10) if xb - xa > 170 else (xb + 10):.1f}" y="{yy + 20}" font-family="{MONO}" font-size="12" font-weight="700" fill="{'#0B1220' if xb - xa > 170 else col}">{s[1]:02d}/{s[0]} – {e[1]:02d}/{e[0]}</text>
    </g>''')
yy_next = 96 + 3 * 62
xn = xpos(2026, 12)
next_row = f'''<g class="lbl" style="animation-delay:2s">
  <text x="40" y="{yy_next + 15}" font-family="{SANS}" font-size="14" font-weight="700" fill="#4ADE80">Your team?</text>
  <text x="40" y="{yy_next + 33}" font-family="{SANS}" font-size="12" fill="{MUTED}">BI / Data Analyst</text>
  <rect class="pulse" x="{xn:.1f}" y="{yy_next}" width="{X1 - xn:.1f}" height="30" rx="8" fill="none" stroke="#4ADE80" stroke-width="2" stroke-dasharray="6 6"/>
  <text x="{xn - 12:.1f}" y="{yy_next + 20}" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="#4ADE80">available now →</text>
</g>'''
axis = []
for yr in range(2022, 2028):
    x = xpos(yr, 1)
    axis.append(f'<line x1="{x:.1f}" y1="84" x2="{x:.1f}" y2="{yy_next + 40}" stroke="#1C2740" stroke-dasharray="3 5"/>')
    axis.append(f'<text x="{x:.1f}" y="{yy_next + 62}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">{yr}</text>')
tl_h = yy_next + 80
timeline = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{tl_h}" viewBox="0 0 1000 {tl_h}" role="img" aria-label="Career timeline: Code Brew Labs, Data Analyst, May 2022 to January 2023. Teleperformance, Data Analyst, January 2023 to September 2024. Cotiviti, Sales Ops Data Analyst, September 2024 to August 2026. Open to a new BI or Data Analyst role now.">
  <style>
    .bar {{ transform-box: fill-box; transform-origin: left center; transform: scaleX(0); animation: grow .9s cubic-bezier(.2,.8,.2,1) forwards; }}
    .lbl {{ opacity: 0; animation: fade .5s ease-out forwards; }}
    .pulse {{ animation: dash 1.2s linear infinite; }}
    @keyframes grow {{ to {{ transform: scaleX(1); }} }}
    @keyframes fade {{ to {{ opacity: 1; }} }}
    @keyframes dash {{ to {{ stroke-dashoffset: -24; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .bar {{ transform: none; }} .lbl {{ opacity: 1; }} }}
  </style>
  <rect x="1" y="1" width="998" height="{tl_h - 2}" rx="22" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>
  <text x="40" y="46" font-family="{SANS}" font-size="20" font-weight="800" fill="{TEXT}">The trail so far</text>
  <text x="960" y="46" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{MUTED}">4+ years · analytics → BI → sales ops</text>
  {''.join(axis)}
  {''.join(rows)}
  {next_row}
</svg>'''
save("timeline.svg", timeline)

# ---------------------------------------------------------------- footer
line = "Thanks for stopping by. Let's turn your data into decisions."
chars = len(line)
footer = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="170" viewBox="0 0 1000 170" role="img" aria-label="Thanks for stopping by. Let's turn your data into decisions. The Data Wolf, @thedatawolf.divit">
  <style>
    .type {{ animation: type 3.2s steps({chars}) .4s both; }}
    .caret {{ animation: blink 1s step-end infinite; }}
    .eye {{ animation: glow 3s ease-in-out infinite; }}
    @keyframes type {{ from {{ width: 0; }} to {{ width: 820px; }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @keyframes glow {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .45; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .type {{ width: 820px; }} }}
  </style>
  <defs><clipPath id="c"><rect class="type" x="130" y="30" height="60" width="820"/></clipPath></defs>
  <rect x="1" y="1" width="998" height="168" rx="22" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>
  <g transform="translate(72 84)">{wolf(0.36)}</g>
  <g clip-path="url(#c)">
    <text x="132" y="72" font-family="{MONO}" font-size="21" fill="{TEXT}">{line}</text>
  </g>
  <text x="132" y="118" font-family="{SANS}" font-size="14" font-weight="700" fill="{GOLD}">THE DATA WOLF <tspan fill="{MUTED}" font-weight="400">· @thedatawolf.divit · run with the pack</tspan><tspan class="caret" fill="{GOLD}"> ▋</tspan></text>
</svg>'''
save("footer.svg", footer)
