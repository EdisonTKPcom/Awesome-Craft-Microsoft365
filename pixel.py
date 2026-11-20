#!/usr/bin/env python3
"""Dusk-workshop pixel banner for Awesome Craft Microsoft365. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "M": ["101", "111", "111", "101", "101"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "3": ["110", "001", "010", "001", "110"],
    "5": ["111", "100", "110", "001", "110"],
    "6": ["011", "100", "110", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
.flow{animation:flow 2.2s steps(2) infinite}
.flow2{animation:flow 2.6s steps(2) infinite .6s}
@keyframes flow{0%,100%{opacity:.4}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#e8eef6"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Indigo paper workshop, not a product colourway
sky = ["#10141c", "#161b28", "#1c2334", "#242c40", "#2c3548", "#343e50", "#3c4658"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4, c)
r(0, 26, W, 8, "#0e1218")
r(0, 26, W, 1, "#3a4454")

title = "CRAFT M365"
tx, ty = 32, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8eef6")

# Workbench
r(2, 26, 96, 2, "#3a4250")
r(2, 28, 96, 5, "#141820")
r(2, 28, 96, 1, "#5a6474")

# Left: a graph of linked records (nodes and edges)
r(6, 13, 26, 13, "#141820")
r(6, 13, 26, 1, "#7ea0d4")
# nodes
nodes = [(10, 17), (16, 16), (22, 18), (14, 21), (20, 22), (26, 20)]
for i, (x, y) in enumerate(nodes):
    col = ["#7ea0d4", "#c4a06a", "#6cbcb0", "#d48a8a"][i % 4]
    cls = ["glow", "led", "glow2", "led2", "glow3", "led3"][i]
    r(x, y, 2, 2, col, cls)
# edges
r(12, 18, 4, 1, "#2a3444", "flow")
r(18, 17, 4, 1, "#2a3444", "flow2")
r(16, 19, 1, 2, "#2a3444", "flow")
r(21, 20, 1, 2, "#2a3444", "flow2")
r(22, 20, 4, 1, "#2a3444", "sweep")

# Centre: a stack of document tiles and a mailbox slot
r(36, 13, 28, 13, "#141820")
r(36, 13, 28, 1, "#c4a06a")
r(38, 16, 8, 8, "#1c2230")
r(39, 17, 6, 1, "#7ea0d4", "led")
r(39, 19, 6, 2, "#2a3448")
r(39, 22, 6, 1, "#6cbcb0", "led2")
r(48, 16, 8, 8, "#1c2230")
r(49, 17, 6, 1, "#c4a06a", "glow")
r(49, 19, 6, 2, "#2a3448")
r(49, 22, 6, 1, "#d48a8a", "glow2")
r(58, 16, 4, 8, "#1c2230")
r(59, 18, 2, 4, "#7ea0d4", "sweep")

# Right: a script / CLI workbench
r(68, 13, 26, 13, "#141820")
r(68, 13, 26, 1, "#6cbcb0")
r(70, 16, 22, 8, "#0c1016")
r(72, 18, 6, 1, "#7ea0d4", "led")
r(79, 18, 8, 1, "#c4a06a", "led2")
r(72, 20, 10, 1, "#6cbcb0", "glow")
r(84, 20, 5, 1, "#d48a8a", "sweep")
r(72, 22, 14, 1, "#3a4454", "flow")

# Ceiling ticks
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#7ea0d4", "#c4a06a", "#6cbcb0", "#d48a8a"][i % 4]
    r(x, 8, 1, 1, col, cls)

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#c8d0dc">'
    f"&gt; open tooling, the suite itself is not"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-microsoft365.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
