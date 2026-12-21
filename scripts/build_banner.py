"""Generates assets/banner-dark.svg and banner-light.svg (executive animated SVG banner).
Run: python3 scripts/build_banner.py
"""
import base64, io, json, pathlib
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
im = Image.open(root / "assets/logo.png").convert("RGBA").resize((200, 200), Image.LANCZOS)
buf = io.BytesIO()
im.save(buf, "PNG", optimize=True)
LOGO = base64.b64encode(buf.getvalue()).decode()

THEMES = {
    "dark": dict(
        bg1="#070b14", bg2="#111827", text="#f8fafc", sub="#93c5fd",
        muted="#94a3b8", chip="#ffffff0d", chipb="#38bdf866", glow="#38bdf8",
        pill_bg="#10b98122", pill_b="#10b98188", pill_t="#34d399"
    ),
    "light": dict(
        bg1="#f8fafc", bg2="#e2e8f0", text="#0f172a", sub="#1d4ed8",
        muted="#475569", chip="#0284c712", chipb="#0284c766", glow="#3b82f6",
        pill_bg="#05966918", pill_b="#05966966", pill_t="#047857"
    ),
}

TAGLINES = [
    "Senior Full-Stack Engineer · Java 17 · Spring Boot · Angular 15+",
    "Architecting Event-Driven Microservices &amp; $5–10B ERP Platforms",
    "AWS · Docker · Redis · Kafka · Zero-Downtime CI/CD · TOTP MFA",
    "Relocating to Germany · Open to Senior Full-Stack &amp; Backend Roles",
]

try:
    s = json.loads((root / "stats.json").read_text(encoding="utf-8"))
    REPOS = f"{s.get('repos', 90)}+"
except Exception:
    REPOS = "90+"

STATS = [
    ("5+ Yrs", "Experience"),
    ("$5–10B", "ERP Scale"),
    ("10,000+", "Users Secured"),
    (REPOS, "GitHub Repos"),
]

def build(name, t):
    tag = ""
    n = len(TAGLINES)
    dur = n * 3.5
    for i, s in enumerate(TAGLINES):
        cls = "tag t0" if i == 0 else "tag"
        tag += f'<text class="{cls}" x="248" y="168" style="animation:cycle {dur}s infinite;animation-delay:{i*3.5}s">{s}</text>\n'

    chips = ""
    for i, (v, l) in enumerate(STATS):
        x = 248 + i * 176
        chips += (
            f'<g style="animation:rise .8s {0.35+i*.12}s backwards">'
            f'<rect x="{x}" y="204" width="162" height="60" rx="14" fill="{t["chip"]}" stroke="{t["chipb"]}"/>'
            f'<text x="{x+81}" y="232" text-anchor="middle" class="num">{v}</text>'
            f'<text x="{x+81}" y="252" text-anchor="middle" class="lab">{l}</text></g>\n'
        )

    lines = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300"/>' for x in range(0, 1001, 50))
    lines += "".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}"/>' for y in range(0, 301, 50))

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300" role="img" aria-label="Fazal Haroon: Senior Full-Stack Java and Angular Engineer">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#38bdf8"><animate attributeName="stop-color" values="#38bdf8;#818cf8;#38bdf8" dur="6s" repeatCount="indefinite"/></stop><stop offset="1" stop-color="#818cf8"><animate attributeName="stop-color" values="#818cf8;#38bdf8;#818cf8" dur="6s" repeatCount="indefinite"/></stop></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="{t['glow']}" stop-opacity=".38"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#818cf8" stop-opacity=".28"/><stop offset="1" stop-color="#818cf8" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect x="40" y="56" width="176" height="176" rx="34"/></clipPath>
<clipPath id="c"><rect width="1000" height="300" rx="20"/></clipPath>
</defs>
<style>
text{{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
.name{{font-size:44px;font-weight:800;fill:url(#name);letter-spacing:-0.5px}}
.role{{font-size:15px;font-weight:700;fill:{t['muted']};letter-spacing:1.5px;text-transform:uppercase}}
.tag{{font-size:19px;font-weight:600;fill:{t['sub']};opacity:0}}
.num{{font-size:21px;font-weight:800;fill:{t['text']}}}
.lab{{font-size:11px;font-weight:600;fill:{t['sub']};letter-spacing:1px;text-transform:uppercase}}
.pill{{font-size:11.5px;font-weight:700;fill:{t['pill_t']};letter-spacing:.6px}}
@keyframes cycle{{0%{{opacity:0;transform:translateY(8px)}}4%,22%{{opacity:1;transform:none}}26%,100%{{opacity:0}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-5px)}}}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.t0{{opacity:1}}}}
</style>
<g clip-path="url(#c)">
<rect width="1000" height="300" fill="url(#bg)"/>
<circle cx="120" cy="140" r="220" fill="url(#g1)"><animate attributeName="cx" values="120;210;120" dur="10s" repeatCount="indefinite"/></circle>
<circle cx="900" cy="60" r="200" fill="url(#g2)"><animate attributeName="cy" values="60;135;60" dur="12s" repeatCount="indefinite"/></circle>
<g stroke="{t['glow']}" stroke-opacity=".09">{lines}</g>
<g style="animation:float 4.5s ease-in-out infinite">
  <image href="data:image/png;base64,{LOGO}" x="40" y="56" width="176" height="176" clip-path="url(#r)"/>
  <rect x="40" y="56" width="176" height="176" rx="34" fill="none" stroke="#38bdf8" stroke-width="2" stroke-opacity=".8"/>
</g>
<rect x="706" y="34" width="254" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['pill_b']}"/>
<circle cx="723" cy="48" r="4.5" fill="{t['pill_t']}" style="animation:pulse 2s infinite"/>
<text class="pill" x="735" y="52">GERMANY · EU BLUE CARD READY</text>
<text class="role" x="248" y="72">SENIOR FULL-STACK ENGINEER</text>
<text class="name" x="248" y="122" style="animation:rise .8s backwards">Fazal Haroon</text>
{tag}{chips}
</g></svg>'''
    (root / f"assets/banner-{name}.svg").write_text(svg, encoding="utf-8")

if __name__ == "__main__":
    for k, v in THEMES.items():
        build(k, v)
    print("Banners generated successfully.")
