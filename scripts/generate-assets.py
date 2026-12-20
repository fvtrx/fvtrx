"""Regenerates the animated SVGs in assets/. Edit `phrases` or `jobs`, then run: python3 scripts/generate-assets.py"""
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

# ---------------- header ----------------
phrases = [
    "Full Stack Engineer @ Ministry of Finance, Malaysia",
    "Shipping web & mobile products since 2019",
    "React · React Native · TypeScript · Go",
    "Part-time vocal & percussion coach",
]
FS = 24; CW = FS * 0.602; X0 = 80; Y = 232
SLOT = 5.0; T = SLOT * len(phrases)
def vis_kt(i):
    a = i * SLOT / T; b = (i + 1) * SLOT / T
    ks = [0.0] + ([a] if a > 0 else []) + ([b] if b < 1 else [])
    return ";".join(f"{k:.4f}" for k in ks)
def vis_vals(i):
    a = i * SLOT; b = (i + 1) * SLOT
    v = ["1" if i == 0 else "0"] + (["1"] if a > 0 else []) + (["0"] if b < T else [])
    return ";".join(v)
typing = []
for i, p in enumerate(phrases):
    n = len(p); w = n * CW
    s = i * SLOT
    t_type = min(2.2, n * 0.045)
    t_del = 0.5
    # keyframes (time, width)
    kf = [(0, 0), (s, 0), (s + t_type, w), (s + SLOT - t_del - 0.25, w), (s + SLOT - 0.25, 0), (T, 0)]
    kt = ";".join(f"{t/T:.4f}" for t, _ in kf)
    vals = ";".join(f"{v:.1f}" for _, v in kf)
    cx = ";".join(f"{X0 + v + 2:.1f}" for _, v in kf)
    typing.append(f'''
    <clipPath id="c{i}"><rect x="{X0}" y="{Y-30}" height="44" width="{w if i == 0 else 0:.1f}">
      <animate attributeName="width" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}"/>
    </rect></clipPath>
    <text class="type" x="{X0}" y="{Y}" clip-path="url(#c{i})" opacity="{1 if i == 0 else 0}">{html.escape(p)}
      <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{vis_kt(i)}" values="{vis_vals(i)}"/></text>''')
    typing.append(f'''<!--cursor-{i}-->''')
# cursor follows whichever phrase is active: build a combined x track
pts = []
for i, p in enumerate(phrases):
    n = len(p); w = n * CW; s = i * SLOT; t_type = min(2.2, n * 0.045)
    pts += [(s, 0), (s + t_type, w), (s + SLOT - 0.75, w), (s + SLOT - 0.25, 0)]
pts = [(0.0, 0)] + pts[1:] + [(T, 0)]
ckt = ";".join(f"{t/T:.4f}" for t, _ in pts)
cvals = ";".join(f"{X0 + v + 3:.1f}" for _, v in pts)
typing = [t for t in typing if not t.startswith("<!--")]

header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="Abdullah Fitri — Software Engineer in Malaysia">
  <title>Abdullah Fitri — Software Engineer in Malaysia</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0B0B14"/><stop offset="1" stop-color="#121226"/>
    </linearGradient>
    <linearGradient id="name" gradientUnits="userSpaceOnUse" x1="76" y1="0" x2="640" y2="0">
      <stop offset="0" stop-color="#8B7BFF"><animate attributeName="stop-color" dur="8s" repeatCount="indefinite" values="#8B7BFF;#3DD9FF;#FF6B9D;#8B7BFF"/></stop>
      <stop offset="0.5" stop-color="#3DD9FF"><animate attributeName="stop-color" dur="8s" repeatCount="indefinite" values="#3DD9FF;#FF6B9D;#8B7BFF;#3DD9FF"/></stop>
      <stop offset="1" stop-color="#FF6B9D"><animate attributeName="stop-color" dur="8s" repeatCount="indefinite" values="#FF6B9D;#8B7BFF;#3DD9FF;#FF6B9D"/></stop>
    </linearGradient>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#FFFFFF" stroke-opacity="0.04"/>
    </pattern>
    <clipPath id="frame"><rect width="1200" height="320" rx="20"/></clipPath>
  </defs>
  <style>
    .name {{ font: 800 76px {SANS}; letter-spacing: -2px; }}
    .hi   {{ font: 500 22px {MONO}; fill: #9A9AB8; }}
    .type {{ font: 500 {FS}px {MONO}; fill: #E8E8F5; }}
    .tag  {{ font: 600 14px {MONO}; fill: #6E6E8F; letter-spacing: 2px; }}
    .wave {{ animation: wave 2.4s ease-in-out infinite; transform-origin: 70% 70%; transform-box: fill-box; }}
    @keyframes wave {{ 0%,60%,100% {{ transform: rotate(0) }} 10%,30% {{ transform: rotate(16deg) }} 20%,40% {{ transform: rotate(-8deg) }} }}
    .fade {{ opacity: 0; animation: in .9s ease-out forwards; }}
    .d1 {{ animation-delay: .15s }} .d2 {{ animation-delay: .35s }} .d3 {{ animation-delay: .6s }}
    @keyframes in {{ from {{ opacity: 0; transform: translateY(12px) }} to {{ opacity: 1; transform: none }} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    @media (prefers-reduced-motion: reduce) {{ .fade, .wave, .blink {{ animation: none !important; opacity: 1 !important; }} }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="1200" height="320" fill="url(#bg)"/>
    <g filter="url(#blur)" opacity="0.55">
      <circle cx="980" cy="80" r="150" fill="#7C5CFF">
        <animate attributeName="cx" dur="14s" repeatCount="indefinite" values="980;860;1040;980"/>
        <animate attributeName="cy" dur="11s" repeatCount="indefinite" values="80;170;60;80"/>
      </circle>
      <circle cx="1120" cy="260" r="120" fill="#00C2FF">
        <animate attributeName="cx" dur="12s" repeatCount="indefinite" values="1120;1000;1150;1120"/>
        <animate attributeName="cy" dur="15s" repeatCount="indefinite" values="260;200;300;260"/>
      </circle>
      <circle cx="760" cy="300" r="100" fill="#FF4F8B">
        <animate attributeName="cx" dur="16s" repeatCount="indefinite" values="760;900;700;760"/>
        <animate attributeName="cy" dur="13s" repeatCount="indefinite" values="300;240;320;300"/>
      </circle>
    </g>
    <rect width="1200" height="320" fill="url(#grid)"/>
    <g class="fade d1"><text class="hi" x="80" y="92">Hi, I'm Fit</text><text class="wave" x="232" y="92" font-size="24">👋</text></g>
    <g class="fade d2"><text class="name" x="76" y="172" fill="url(#name)">Abdullah Fitri</text></g>
    <g class="fade d3">
      <text class="type" x="56" y="{Y}" fill="#3DD9FF" style="fill:#3DD9FF">›</text>
      {"".join(typing)}
      <rect class="blink" x="{X0 + len(phrases[0]) * CW + 3:.1f}" y="{Y-22}" width="12" height="28" fill="#3DD9FF">
        <animate attributeName="x" dur="{T}s" repeatCount="indefinite" keyTimes="{ckt}" values="{cvals}"/>
      </rect>
    </g>
    <text class="tag" x="80" y="288">MALAYSIA  ·  FVTRX.DEV</text>
  </g>
</svg>
'''
open(f"{OUT}/header.svg", "w").write(header)

# ---------------- timeline ----------------
jobs = [
    (2018.70, "Graduan", "2018 · Intern"),
    (2019.70, "IMT Tech", "2019"),
    (2020.78, "Hokenso", "2020"),
    (2021.45, "OCBC", "2021"),
    (2024.35, "Decube", "2024"),
    (2025.78, "Ryt Bank", "2025"),
    (2026.42, "Data Flows", "2026"),
    (2026.95, "MOF Malaysia", "Now"),
]
L, R = 90, 1110; Y0, Y1 = 2018.4, 2027.25
xs = lambda y: L + (y - Y0) / (Y1 - Y0) * (R - L)
LINE_Y = 112; DUR = 3.2
lw = R - L
items = []
for i, (yr, name, sub) in enumerate(jobs):
    x = xs(yr); up = i % 2 == 0
    delay = (x - L) / lw * DUR
    current = i == len(jobs) - 1
    col = "#3DD9FF" if current else "#8B7BFF"
    ty = LINE_Y - 46 if up else LINE_Y + 40
    sy = ty + 20
    stem_y2 = LINE_Y - 30 if up else LINE_Y + 30
    pulse = f'''
      <circle cx="{x:.1f}" cy="{LINE_Y}" r="8" fill="none" stroke="{col}" stroke-width="2">
        <animate attributeName="r" begin="{delay+0.3:.2f}s" dur="1.8s" values="8;22" repeatCount="indefinite"/>
        <animate attributeName="opacity" begin="{delay+0.3:.2f}s" dur="1.8s" values="0.9;0" repeatCount="indefinite"/>
      </circle>''' if current else ""
    items.append(f'''
    <g class="pop" style="animation-delay:{delay:.2f}s">
      {pulse}
      <circle cx="{x:.1f}" cy="{LINE_Y}" r="7" fill="#0B0B14" stroke="{col}" stroke-width="3"/>
      <text class="co{' cur' if current else ''}" x="{x:.1f}" y="{ty}" text-anchor="middle">{name}</text>
      <text class="yr" x="{x:.1f}" y="{sy}" text-anchor="middle">{sub}</text>
    </g>''')
ticks = "".join(
    f'<text class="tick" x="{xs(y):.1f}" y="{LINE_Y+5}" text-anchor="middle" dy="-14" opacity="0">{y}</text>'
    for y in []
)
timeline = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="220" viewBox="0 0 1200 220" role="img" aria-label="Career timeline from 2018 to now">
  <title>Career timeline: Graduan, IMT Tech, Hokenso, OCBC, Decube, Ryt Bank, Data Flows, Ministry of Finance Malaysia</title>
  <defs>
    <linearGradient id="g" x1="{L}" x2="{R}" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#8B7BFF"/><stop offset="0.7" stop-color="#FF6B9D"/><stop offset="1" stop-color="#3DD9FF"/>
    </linearGradient>
    <clipPath id="frame"><rect width="1200" height="220" rx="20"/></clipPath>
  </defs>
  <style>
    .co  {{ font: 700 16px {SANS}; fill: #E8E8F5; }}
    .cur {{ fill: #3DD9FF; }}
    .yr  {{ font: 500 12px {MONO}; fill: #7A7A9A; }}
    .pop {{ opacity: 0; animation: pop .5s cubic-bezier(.2,.9,.3,1.3) forwards; transform-box: fill-box; transform-origin: center; }}
    @keyframes pop {{ from {{ opacity: 0; transform: scale(.6) }} to {{ opacity: 1; transform: none }} }}
    @media (prefers-reduced-motion: reduce) {{ .pop {{ animation: none; opacity: 1; }} }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="1200" height="220" fill="#0B0B14"/>
    <line x1="{L}" y1="{LINE_Y}" x2="{R}" y2="{LINE_Y}" stroke="#FFFFFF" stroke-opacity="0.07" stroke-width="4" stroke-linecap="round"/>
    <line x1="{L}" y1="{LINE_Y}" x2="{R}" y2="{LINE_Y}" stroke="url(#g)" stroke-width="4" stroke-linecap="round" stroke-dasharray="{lw}" stroke-dashoffset="{lw}">
      <animate attributeName="stroke-dashoffset" from="{lw}" to="0" dur="{DUR}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.4 0 0.2 1"/>
    </line>
    {"".join(items)}
  </g>
</svg>
'''
open(f"{OUT}/timeline.svg", "w").write(timeline)

# ---------------- equalizer ----------------
import random
random.seed(7)
bars = []
cols = ["#8B7BFF", "#3DD9FF", "#FF6B9D"]
N = 24
for i in range(N):
    x = 4 + i * 9
    seq = [random.randint(4, 30) for _ in range(6)]
    seq.append(seq[0])
    v = ";".join(str(h) for h in seq)
    yv = ";".join(str(34 - h) for h in seq)
    d = 0.9 + random.random() * 0.8
    c = cols[i * len(cols) // N]
    bars.append(f'''<rect x="{x}" y="{34-seq[0]}" width="5" height="{seq[0]}" rx="2.5" fill="{c}">
    <animate attributeName="height" dur="{d:.2f}s" repeatCount="indefinite" values="{v}"/>
    <animate attributeName="y" dur="{d:.2f}s" repeatCount="indefinite" values="{yv}"/></rect>''')
eq = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{N*9+4}" height="36" viewBox="0 0 {N*9+4} 36" role="img" aria-label="Animated sound equalizer">
  <title>Sometimes, I do sing.</title>
  {"".join(bars)}
</svg>
'''
open(f"{OUT}/equalizer.svg", "w").write(eq)
print("ok")
