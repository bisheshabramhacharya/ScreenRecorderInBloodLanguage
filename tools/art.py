"""Draws the animated ASCII art for the README. Run: python tools/art.py"""
import random
from html import escape

random.seed(7)
FONT = "font-family:Consolas,Menlo,'DejaVu Sans Mono','Liberation Mono',monospace"
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def text(s, x, y, cw, cls="", style=""):
    """One row of characters, each pinned to the grid so it lines up in any font."""
    cells = [(x + i * cw, c) for i, c in enumerate(s) if c != " "]
    if not cells:
        return ""
    xs = " ".join(f"{a:g}" for a, _ in cells)
    st = f' style="{style}"' if style else ""
    return f'<text class="{cls}" x="{xs}" y="{y:g}"{st}>{escape("".join(c for _, c in cells))}</text>\n'


def middle(s, y, cw, cls="", w=960, style=""):
    return text(s, (w - len(s) * cw) / 2, y, cw, cls, style)


def page(w, h, css, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">\n'
            f"<style>text{{{FONT}}}{css}{CALM}</style>\n"
            f'<rect width="{w}" height="{h}" rx="14" fill="#07060a"/>\n{body}</svg>\n')


BLOOD = """\
██████╗ ██╗      ██████╗  ██████╗ ██████╗ 
██╔══██╗██║     ██╔═══██╗██╔═══██╗██╔══██╗
██████╔╝██║     ██║   ██║██║   ██║██║  ██║
██╔══██╗██║     ██║   ██║██║   ██║██║  ██║
██████╔╝███████╗╚██████╔╝╚██████╔╝██████╔╝
╚═════╝ ╚══════╝ ╚═════╝  ╚═════╝ ╚═════╝ """.split("\n")


def hero():
    css = """
.b{font-size:28px;fill:#ff1f3d}.g{font-size:28px;fill:#ff1f3d;opacity:0;animation:glitch 6s steps(1) infinite}
.t{font-size:23px;fill:#fff;font-weight:700}.s{font-size:15px;fill:#a79aa3}.r{font-size:15px;fill:#ff1f3d;font-weight:700}
.rain{font-size:14px;fill:#8d1024;animation:fall linear infinite}
.drip{font-size:20px;fill:#d3132f;animation:drip ease-in infinite}
.dot{fill:#ff1f3d;animation:blink 1s steps(1) infinite}.bar{fill:#ff1f3d;transform-box:fill-box;transform-origin:bottom;animation:wave ease-in-out infinite alternate}
.d{opacity:0;animation:tick 10s steps(1) infinite}
@keyframes fall{from{transform:translateY(-240px)}to{transform:translateY(480px)}}
@keyframes drip{0%{transform:translateY(0);opacity:0}12%{opacity:1}100%{transform:translateY(105px);opacity:0}}
@keyframes blink{50%{opacity:.15}}
@keyframes wave{from{transform:scaleY(.15)}to{transform:scaleY(1)}}
@keyframes tick{0%{opacity:1}10%{opacity:0}}
@keyframes glitch{0%{opacity:0}90%{opacity:.7;transform:translate(7px,-2px)}92%{opacity:.5;transform:translate(-8px,3px)}94%{opacity:.7;transform:translate(4px,2px)}96%{opacity:0}}
"""
    out = ""
    for i in range(38):
        x = 14 + i * 25
        dur = random.uniform(6, 13)
        st = f"animation-duration:{dur:.1f}s;animation-delay:-{random.uniform(0, dur):.1f}s"
        out += f'<g class="rain" style="{st}">'
        for j in range(random.randint(5, 11)):
            out += f'<text x="{x}" y="{j * 17}" opacity="{0.06 + j * 0.05:.2f}">{random.choice("01RECBLOOD#%:+*")}</text>'
        out += "</g>\n"
    out += '<rect x="150" y="62" width="660" height="290" fill="#07060a" opacity=".72"/>\n'
    for x, y, c in ((24, 40, "┏━━━"), (888, 40, "━━━┓"), (24, 404, "┗━━━"), (888, 404, "━━━┛")):
        out += text(c, x, y, 12, "r")
    out += '<circle class="dot" cx="92" cy="35" r="7"/>\n' + text("REC  00:00:0", 108, 40, 9, "r")
    for n in range(10):
        out += text(str(n), 108 + 12 * 9, 40, 9, "r d", f"animation-delay:{n - 10}s")
    out += text("1080p 60fps", 772, 40, 9, "s")
    out += middle("SCREEN RECORDER IN", 104, 23, "t")
    for cls in ("b", "g"):
        for i, row in enumerate(BLOOD):
            out += middle(row, 148 + i * 27, 15, cls)
    left = (960 - len(BLOOD[0]) * 15) / 2
    for col in (2, 5, 9, 12, 18, 21, 27, 30, 35, 38):
        dur = random.uniform(2.2, 5)
        for k, ch in enumerate("░▒▓█"):
            out += text(ch, left + col * 15, 268 + k * 9, 15, "drip",
                        f"animation-duration:{dur:.1f}s;animation-delay:-{random.uniform(0, .05) + col % 5:.2f}s")
    out += middle("LANGUAGE", 338, 23, "t")
    for i in range(40):
        h = random.randint(8, 24)
        out += (f'<rect class="bar" x="{322 + i * 8}" y="{384 - h}" width="5" height="{h}" '
                f'style="animation-duration:{random.uniform(.35, .9):.2f}s;animation-delay:-{random.uniform(0, 1):.2f}s"/>\n')
    out += middle("you play. it records. your agents see it all.", 408, 9, "s")
    return page(960, 430, css, out, "Screen Recorder in Blood Language")


def flow():
    css = """
.l{font-size:16px;fill:#6b2230}.w{font-size:16px;fill:#fff;font-weight:700}.s{font-size:13px;fill:#a79aa3}
.p{font-size:16px;fill:#ff1f3d;animation:go 2.4s linear infinite}
@keyframes go{0%{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(76px);opacity:0}}
"""
    names = [("YOUR GAME", "you just play"), ("GPU COPY", "stays on the card"),
             ("VIDEO CHIP", "does the squeezing"), ("video.mp4", "filed by date")]
    out = ""
    for i, (a, b) in enumerate(names):
        x = 22 + i * 242
        out += text("╔" + "═" * 14 + "╗", x, 46, 10, "l")
        for r in range(3):
            out += text("║" + " " * 14 + "║", x, 66 + r * 20, 10, "l")
        out += text("╚" + "═" * 14 + "╝", x, 126, 10, "l")
        out += text(a, x + 80 - len(a) * 5, 80, 10, "w") + text(b, x + 80 - len(b) * 3.7, 103, 7.4, "s")
        if i < 3:
            out += text("·······▶", x + 163, 87, 9.6, "l")
            for k in range(3):
                out += text("█", x + 160, 87, 10, "p", f"animation-delay:-{k * .8:.1f}s")
    return page(930, 156, css, out, "Your game, then a copy on the graphics card, then the video chip, then video.mp4")


for name, art in (("hero", hero()), ("flow", flow())):
    open(f"art/{name}.svg", "w", encoding="utf8", newline="\n").write(art)
