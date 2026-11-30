"""Generate the SVG assets for the Yelkateb profile README.
All text is converted to outline paths so GitHub renders it identically everywhere."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = r"C:\Users\Mega PC\Desktop\Yelkateb\assets"
FD = r"C:\Windows\Fonts"


def load(name, fallback="segoeui.ttf"):
    p = os.path.join(FD, name)
    return TTFont(p if os.path.exists(p) else os.path.join(FD, fallback))


BOLD, SEMI, REG, MONO = load("segoeuib.ttf"), load("seguisb.ttf"), load("segoeui.ttf"), load("consola.ttf")


def measure(font, text, size, ls=0):
    cmap, hmtx = font.getBestCmap(), font["hmtx"]
    s = size / font["head"].unitsPerEm
    return sum(hmtx[cmap.get(ord(c), cmap[ord("?")])][0] * s + ls for c in text) - ls


def text(font, txt, size, x, y, fill, ls=0, anchor="start", extra=""):
    cmap, hmtx, gs = font.getBestCmap(), font["hmtx"], font.getGlyphSet()
    s = size / font["head"].unitsPerEm
    w = measure(font, txt, size, ls)
    cx = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
    pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    for c in txt:
        g = cmap.get(ord(c), cmap[ord("?")])
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += hmtx[g][0] * s + ls
    return f'<path d="{pen.getCommands()}" fill="{fill}"{extra}/>'


def save(name, body, w, h, label):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print(name, len(svg) // 1024, "KB")


GRAD = ('<linearGradient id="acc" x1="0" x2="1"><stop offset="0" stop-color="#3b82f6"/>'
        '<stop offset="1" stop-color="#a78bfa"/></linearGradient>')
REDUCE = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

# ---------------- banner ----------------
banner = f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#060a1c"/><stop offset=".6" stop-color="#0b1440"/><stop offset="1" stop-color="#160f3a"/></linearGradient>
{GRAD}
<radialGradient id="g1" cx=".82" cy=".35" r=".55"><stop offset="0" stop-color="#7c3aed" stop-opacity=".45"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx=".1" cy=".9" r=".5"><stop offset="0" stop-color="#2563eb" stop-opacity=".35"/><stop offset="1" stop-color="#2563eb" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.1" fill="#fff" fill-opacity=".07"/></pattern>
<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#c4b5fd" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="lc"><rect x="70" y="260" width="560" height="20"/></clipPath>
<clipPath id="frame"><rect width="1200" height="340" rx="18"/></clipPath>
<style>.o1{{transform-origin:960px 170px;animation:spin 40s linear infinite}}.o2{{transform-origin:960px 170px;animation:spin 60s linear infinite reverse}}.s{{animation:sweep 6s ease-in-out infinite}}.p{{animation:pulse 4s ease-in-out infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}@keyframes sweep{{from{{transform:translateX(-200px)}}to{{transform:translateX(620px)}}}}@keyframes pulse{{50%{{opacity:.55}}}}{REDUCE}</style>
</defs>
<g clip-path="url(#frame)">
<rect width="1200" height="340" fill="url(#bg)"/><rect width="1200" height="340" fill="url(#dots)"/>
<rect width="1200" height="340" fill="url(#g1)"/><rect width="1200" height="340" fill="url(#g2)"/>
<g class="o1" fill="none" stroke="url(#acc)" stroke-opacity=".55" stroke-width="1.5"><ellipse cx="960" cy="170" rx="190" ry="70" transform="rotate(-18 960 170)"/><circle cx="1140" cy="117" r="4.5" fill="#93c5fd" stroke="none"/></g>
<g class="o2" fill="none" stroke="#8b5cf6" stroke-opacity=".4"><ellipse cx="960" cy="170" rx="140" ry="122" transform="rotate(30 960 170)" stroke-dasharray="4 8"/></g>
<circle class="p" cx="960" cy="170" r="74" fill="#7c3aed" fill-opacity=".18"/>
<circle cx="960" cy="170" r="62" fill="#0a1230" stroke="url(#acc)" stroke-width="2.5"/>
{text(BOLD, "YK", 50, 960, 188, "url(#acc)", ls=-1, anchor="middle")}
{text(MONO, "INFORMATIK · TH KÖLN · GERMANY", 16, 70, 120, "#93a4d8", ls=2.5)}
{text(BOLD, "Youssef El Kateb", 68, 66, 192, "#f1f3fb", ls=-1)}
{text(SEMI, "Computer Science Student  |  Technology Enthusiast", 25, 70, 238, "url(#acc)")}
<rect x="70" y="268" width="560" height="2" fill="#1e2a55"/>
<g clip-path="url(#lc)"><rect class="s" x="70" y="267" width="180" height="4" fill="url(#sw)"/></g>
</g>'''
save("banner.svg", banner, 1200, 340, "Youssef El Kateb, Computer Science Student and Technology Enthusiast, TH Köln, Germany")

# ---------------- divider ----------------
divider = f'''<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="#3b82f6" stop-opacity="0"/><stop offset=".5" stop-color="#8b5cf6"/><stop offset="1" stop-color="#3b82f6" stop-opacity="0"/></linearGradient>
<style>.h{{animation:m 5s linear infinite}}@keyframes m{{from{{transform:translateX(-140px)}}to{{transform:translateX(1000px)}}}}{REDUCE}</style></defs>
<rect y="4" width="1000" height="2" fill="url(#l)" opacity=".6"/>
<rect class="h" y="3" width="120" height="4" rx="2" fill="#c4b5fd" opacity=".85"/>'''
save("divider.svg", divider, 1000, 10, "Section divider")

# ---------------- footer ----------------
footer = f'''<defs>{GRAD}<clipPath id="f"><rect width="1200" height="120" rx="18"/></clipPath>
<style>.w1{{animation:w 8s ease-in-out infinite}}.w2{{animation:w 11s ease-in-out infinite reverse}}@keyframes w{{50%{{transform:translateY(10px)}}}}{REDUCE}</style></defs>
<g clip-path="url(#f)"><rect width="1200" height="120" fill="#070b1e"/>
<path class="w1" d="M0 82 C200 42 400 112 600 72 S1000 42 1200 82" fill="none" stroke="url(#acc)" stroke-width="2" opacity=".75"/>
<path class="w2" d="M0 92 C220 112 420 52 640 88 S1000 108 1200 76" fill="none" stroke="#8b5cf6" stroke-width="1.2" opacity=".4"/>
{text(SEMI, "INFORMATICS  ·  CURIOSITY  ·  PROGRESS", 18, 600, 48, "#aab3d1", ls=4, anchor="middle")}</g>'''
save("footer.svg", footer, 1200, 120, "Informatics, curiosity, progress")


# ---------------- project cards ----------------
def card(fname, title, tag, lines, chips, art, label):
    W, H = 800, 250
    tw = measure(BOLD, title, 40)
    pill_w = measure(MONO, tag, 14) + 24
    chip_svg, cx = "", 40
    for c in chips:
        cw = measure(MONO, c, 15) + 22
        chip_svg += (f'<rect x="{cx}" y="188" width="{cw:.0f}" height="30" rx="7" fill="#3b82f6" fill-opacity=".14"/>'
                     + text(MONO, c, 15, cx + 11, 208, "#c7d2fe"))
        cx += cw + 10
    desc = "".join(text(REG, ln, 20, 40, 122 + i * 30, "#aab3d1") for i, ln in enumerate(lines))
    body = f'''<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1430"/><stop offset="1" stop-color="#140f33"/></linearGradient>{GRAD}
<radialGradient id="gl" cx=".88" cy=".9" r=".45"><stop offset="0" stop-color="#8b5cf6" stop-opacity=".32"/><stop offset="1" stop-color="#8b5cf6" stop-opacity="0"/></radialGradient>
<style>.a{{animation:p 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center bottom}}@keyframes p{{50%{{transform:scaleY(.45)}}}}.f{{animation:fl 6s ease-in-out infinite}}@keyframes fl{{50%{{transform:translateY(-6px)}}}}{REDUCE}</style></defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#bg)" stroke="#26305a" stroke-width="1.5"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#gl)"/>
<rect x="40" y="30" width="44" height="4" rx="2" fill="url(#acc)"/>
{text(BOLD, title, 40, 40, 80, "#f1f3fb")}
<rect x="{40 + tw + 16:.0f}" y="54" width="{pill_w:.0f}" height="26" rx="13" fill="none" stroke="#4c4f9a"/>
{text(MONO, tag, 14, 40 + tw + 28, 72, "#a5b4fc")}
{desc}{chip_svg}{art}'''
    save(fname, body, W, H, label)


bars = "".join(
    f'<rect class="a" x="{600 + i*14}" y="{125 - h/2}" width="7" height="{h}" rx="3.5" fill="url(#acc)" style="animation-delay:{(i%5)*.25:.2f}s"/>'
    for i, h in enumerate([20, 44, 70, 52, 90, 60, 36, 76, 48, 28, 58, 22]))
myvoice_art = f'<g opacity=".9">{bars}</g>'

nutri_art = '''<g class="f" fill="none" stroke="url(#acc)" stroke-width="2.5" opacity=".9">
<circle cx="680" cy="118" r="62"/><ellipse cx="680" cy="118" rx="26" ry="62"/><path d="M618 118h124M626 88h108M626 148h108"/></g>'''

candles = ""
for i, (o, c, hi, lo) in enumerate([(150, 130, 160, 120), (130, 140, 148, 122), (140, 110, 146, 102), (112, 120, 128, 104),
                                     (120, 95, 126, 88), (96, 104, 112, 90), (104, 80, 108, 72), (82, 66, 88, 58)]):
    x = 600 + i * 20
    up = c < o
    col = "#60a5fa" if up else "#a78bfa"
    candles += (f'<line x1="{x+5}" y1="{lo}" x2="{x+5}" y2="{hi}" stroke="{col}" stroke-width="1.5"/>'
                f'<rect x="{x}" y="{min(o,c)}" width="10" height="{abs(o-c) or 2}" rx="2" fill="{col}"/>')
atlas_art = f'<g class="f">{candles}<path d="M600 168 L760 70" stroke="url(#acc)" stroke-width="2" stroke-dasharray="5 6" opacity=".6"/></g>'

card("projects/myvoice.svg", "MyVoice", "in development",
     ["A personal assistant for iPhone: routines,", "reminders and calendar, in your own voice."],
     ["TypeScript", "React Native", "Expo"], myvoice_art,
     "MyVoice: a personal assistant for iPhone with routines, reminders and calendar, in your own voice. TypeScript, React Native, Expo.")
card("projects/nutriworld.svg", "NutriWorld", "in development",
     ["World cuisine meets sports nutrition.", "Recipes with nutrition data, FR · EN · DE."],
     ["JavaScript", "Node.js", "Web"], nutri_art,
     "NutriWorld: world cuisine meets sports nutrition. Recipes with nutrition data in French, English and German. JavaScript, Node.js.")

sorglos_art = """<g class="f" fill="none" stroke="url(#acc)" stroke-width="2.5" stroke-linejoin="round" opacity=".9">
<path d="M600 150h96v-62h-96zM696 108h34l22 22v20h-56"/><circle cx="626" cy="156" r="12" fill="#0b1430"/><circle cx="728" cy="156" r="12" fill="#0b1430"/>
<path d="M620 88v-20h40v20M640 68v20" opacity=".6"/></g>"""

raumivo_art = """<g class="f" fill="none" stroke="url(#acc)" stroke-width="2.5" stroke-linejoin="round" opacity=".9">
<path d="M620 170v-62l50-40 50 40v62z"/><path d="M655 170v-36h30v36"/><path d="M736 96l18-18M744 112l22-6M730 80l4-22" stroke-linecap="round" opacity=".7"/></g>"""

slm_art = """<g class="f" opacity=".9"><rect x="600" y="60" width="160" height="120" rx="12" fill="none" stroke="url(#acc)" stroke-width="2.5"/>
<rect x="600" y="60" width="38" height="120" rx="12" fill="#3b82f6" fill-opacity=".18"/>
<rect x="652" y="76" width="44" height="30" rx="6" fill="#8b5cf6" fill-opacity=".35"/><rect x="704" y="76" width="44" height="30" rx="6" fill="#3b82f6" fill-opacity=".35"/>
<rect x="652" y="116" width="96" height="6" rx="3" fill="#a5b4fc" fill-opacity=".5"/><rect x="652" y="130" width="72" height="6" rx="3" fill="#a5b4fc" fill-opacity=".35"/><rect x="652" y="144" width="84" height="6" rx="3" fill="#a5b4fc" fill-opacity=".35"/></g>"""

card("projects/sorglos.svg", "SORGLOS", "client website",
     ["Website for a moving company in German and", "English, with a scroll-driven moving-day video."],
     ["Astro", "Tailwind CSS", "TypeScript"], sorglos_art,
     "SORGLOS: website for a moving company in German and English, with a scroll-driven moving-day video. Astro, Tailwind CSS, TypeScript.")
card("projects/raumivo.svg", "Raumivo", "client website",
     ["Bilingual website for a house-clearance company", "in the Rhine-Neckar region, with a quick inquiry."],
     ["Next.js", "React", "TypeScript"], raumivo_art,
     "Raumivo: bilingual website for a house-clearance company in the Rhine-Neckar region, with a quick inquiry form. Next.js, React, TypeScript.")
card("projects/slm-elkateb.svg", "SLM Elkateb", "internal platform",
     ["Internal management platform for a company:", "clients, stock, orders, planning and reports."],
     ["React", "Vite", "Supabase"], slm_art,
     "SLM Elkateb: internal management platform for a company, covering clients, stock, orders, planning and reports. React, Vite, Supabase.")
