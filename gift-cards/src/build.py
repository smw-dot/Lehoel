"""Builds Lehoel Hanukkah gift card HTML (dark + light) (render with render.js)."""
import base64, math, random, pathlib

SRC = pathlib.Path(__file__).parent
OUT = SRC.parent
b64 = lambda p: base64.b64encode((SRC / p).read_bytes()).decode()

def menorah(cx=0, base_y=0):
    """SVG hanukkiah: 8 arcs + raised shamash, candles and flames."""
    arm_y, top = 250, 60
    parts = []
    radii = [38, 76, 114, 152]
    for r in radii:
        parts.append(f'<path d="M{-r},{top} L{-r},{arm_y-r*0.0} A{r},{r} 0 0 0 {r},{arm_y} L{r},{top}" '
                     f'fill="none" stroke="url(#gold)" stroke-width="7" stroke-linecap="round"/>')
    parts.append(f'<rect x="-4.5" y="{top-30}" width="9" height="{arm_y+150-(top-30)}" rx="4.5" fill="url(#gold)"/>')
    # base
    by = arm_y + 150
    parts.append(f'<path d="M-70,{by+28} Q0,{by-14} 70,{by+28} Z" fill="url(#gold)"/>')
    parts.append(f'<rect x="-82" y="{by+26}" width="164" height="8" rx="4" fill="url(#gold)"/>')
    # cups, candles, flames
    xs = [-r for r in reversed(radii)] + [r for r in radii]
    holders = [(x, top) for x in xs] + [(0, top - 30)]
    for i, (x, y) in enumerate(holders):
        parts.append(f'<rect x="{x-13}" y="{y-6}" width="26" height="8" rx="3" fill="url(#gold)"/>')
        ch = 46
        parts.append(f'<rect x="{x-6}" y="{y-6-ch}" width="12" height="{ch}" rx="2" fill="url(#candle)"/>')
        fy = y - 6 - ch
        parts.append(f'<circle cx="{x}" cy="{fy-14}" r="26" fill="url(#halo)"/>')
        parts.append(f'<path d="M{x},{fy-30} C{x+10},{fy-16} {x+8},{fy-2} {x},{fy-1} C{x-8},{fy-2} {x-10},{fy-16} {x},{fy-30} Z" fill="url(#flame)"/>')
        parts.append(f'<path d="M{x},{fy-17} C{x+4},{fy-10} {x+3},{fy-3} {x},{fy-3} C{x-3},{fy-3} {x-4},{fy-10} {x},{fy-17} Z" fill="#fffbe8"/>')
    return f'<g transform="translate({cx},{base_y}) scale(.9)">' + "".join(parts) + '</g>'

def sparkles(seed, n, w, h, color, avoid):
    random.seed(seed); s = []
    for _ in range(n):
        x, y = random.uniform(0, w), random.uniform(0, h)
        if avoid(x, y): continue
        r = random.uniform(0.8, 2.4); o = random.uniform(.25, .8)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}" opacity="{o:.2f}"/>')
    return "".join(s)

def star_of_david(x, y, r, stroke, op):
    pts = lambda a0: " ".join(f"{x+r*math.cos(math.radians(a0+120*k)):.1f},{y+r*math.sin(math.radians(a0+120*k)):.1f}" for k in range(3))
    return (f'<g opacity="{op}" fill="none" stroke="{stroke}" stroke-width="1.4">'
            f'<polygon points="{pts(-90)}"/><polygon points="{pts(90)}"/></g>')

THEMES = {
  "dark": dict(bg="radial-gradient(ellipse at 74% 40%, #24665a 0%, #17463f 45%, #0e2e29 100%)",
               logo="lehoel-logo-ivory.png", ink="#f6efe0", sub="#d9c48f", rule="#c9a85a",
               spark="#f3d68b", star="#d9b46a", border="rgba(217,180,106,.55)", tag="#1aa89d"),
  "light": dict(bg="radial-gradient(ellipse at 74% 40%, #fffaf0 0%, #f7efdf 55%, #eadfc8 100%)",
               logo="lehoel-logo.png", ink="#17463f", sub="#1aa89d", rule="#b8913f",
               spark="#c9a24c", star="#1aa89d", border="rgba(23,70,63,.35)", tag="#b8913f"),
}

def html(t):
    W, H = 1016, 642
    sp = sparkles(7, 140, W, H, t["spark"], lambda x, y: x < 470 and 120 < y < 560)
    stars = (star_of_david(560, 92, 16, t["star"], .55) + star_of_david(965, 560, 22, t["star"], .4)
             + star_of_david(938, 88, 11, t["star"], .5) + star_of_david(520, 560, 10, t["star"], .45))
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Frank+Ruhl+Libre:wght@500;700&family=Montserrat:wght@500;600&display=block" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden}}
.card{{position:relative;width:{W}px;height:{H}px;background:{t['bg']};overflow:hidden}}
.frame{{position:absolute;inset:22px;border:1.5px solid {t['border']};border-radius:18px}}
.frame:after{{content:"";position:absolute;inset:6px;border:1px solid {t['border']};border-radius:13px;opacity:.5}}
svg.art{{position:absolute;inset:0}}
.left{{position:absolute;left:70px;top:70px;width:430px}}
.logo{{width:250px;display:block}}
.he{{font-family:'Frank Ruhl Libre',serif;font-weight:700;font-size:58px;color:{t['sub']};direction:rtl;text-align:left;margin-top:52px;line-height:1}}
.en{{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:64px;color:{t['ink']};line-height:1.02;margin-top:14px}}
.en i{{font-weight:500;color:{t['sub']}}}
.rule{{display:flex;align-items:center;gap:12px;margin:26px 0 20px}}
.rule span{{height:1px;width:70px;background:{t['rule']}}}
.rule b{{width:7px;height:7px;transform:rotate(45deg);background:{t['rule']}}}
.tag{{font-family:'Montserrat',sans-serif;font-weight:600;font-size:15px;letter-spacing:.42em;color:{t['ink']};opacity:.9}}
</style></head><body><div class="card">
<svg class="art" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#f7e3a3"/><stop offset=".35" stop-color="#d6ad55"/>
  <stop offset=".65" stop-color="#f2d58a"/><stop offset="1" stop-color="#a9802f"/></linearGradient>
 <linearGradient id="candle" x1="0" x2="1"><stop offset="0" stop-color="#e9f6f4"/><stop offset=".5" stop-color="#ffffff"/><stop offset="1" stop-color="#bfe4df"/></linearGradient>
 <radialGradient id="flame" cx=".5" cy=".75" r=".8"><stop offset="0" stop-color="#fff3b0"/><stop offset=".5" stop-color="#ffc247"/><stop offset="1" stop-color="#f07b1d"/></radialGradient>
 <radialGradient id="halo"><stop offset="0" stop-color="#ffd772" stop-opacity=".55"/><stop offset="1" stop-color="#ffd772" stop-opacity="0"/></radialGradient>
 <radialGradient id="glow"><stop offset="0" stop-color="#ffe7a0" stop-opacity=".28"/><stop offset="1" stop-color="#ffe7a0" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="748" cy="240" rx="300" ry="230" fill="url(#glow)"/>
{sp}{stars}
{menorah(748, 128)}
</svg>
<div class="frame"></div>
<div class="left">
 <img class="logo" src="data:image/png;base64,{b64(t['logo'])}">
 <div class="he">חנוכה שמח</div>
 <div class="en">Happy<br><i>Hanukkah</i></div>
 <div class="rule"><span></span><b></b><span></span></div>
 <div class="tag">GIFT CARD</div>
</div>
</div></body></html>"""

for name, t in THEMES.items():
    (OUT / f"lehoel-hanukkah-gift-card-{name}.html").write_text(html(t), encoding="utf-8")
