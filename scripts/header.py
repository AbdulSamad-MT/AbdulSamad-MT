"""Generates assets/header-dark.svg and assets/header-light.svg.

Name on the left, a small neural network on the right with a forward
pass sweeping through it. Run from the repo root: python3 scripts/header.py
"""
import random

W, H = 1200, 320
LAYERS = [4, 6, 6, 6, 3]
NX0, NX1 = 540, 1110  # x of the first and last layer
CY, GAP, R = 150, 40, 9
CYCLE = 3.2           # seconds for one forward pass
STEP = 0.5           # delay between layers

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0d1117", fg="#e6edf3", muted="#7d8590", on="#3fb950", accent="#f0883e", edge="#30363d", node="#161b22"),
    "light": dict(bg="#ffffff", fg="#1f2328", muted="#656d76", on="#1a7f37", accent="#bc4c00", edge="#d0d7de", node="#f6f8fa"),
}


def positions():
    pos = []
    for i, n in enumerate(LAYERS):
        x = NX0 + i * (NX1 - NX0) / (len(LAYERS) - 1)
        top = CY - (n - 1) * GAP / 2
        pos.append([(round(x), round(top + j * GAP)) for j in range(n)])
    return pos


def build(p):
    random.seed(5)
    pos = positions()
    base, lit, nodes, lit_nodes = [], [], [], []
    for i in range(len(LAYERS) - 1):
        group = []
        for a in pos[i]:
            for b in pos[i + 1]:
                line = f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'
                base.append(line)
                if random.random() < 0.35:
                    group.append(line)
        lit.append(f'<g class="e" style="animation-delay:{i * STEP + STEP / 2:.2f}s">{"".join(group)}</g>')
    last = len(LAYERS) - 1
    winner = 1
    for i, layer in enumerate(pos):
        group = []
        for j, (x, y) in enumerate(layer):
            nodes.append(f'<circle cx="{x}" cy="{y}" r="{R}"/>')
            if i == last and j != winner:
                continue
            if i == last or random.random() < 0.6:
                fill = p["accent"] if i == last else p["on"]
                group.append(f'<circle cx="{x}" cy="{y}" r="{R}" fill="{fill}"/>')
        lit_nodes.append(f'<g class="n" style="animation-delay:{i * STEP:.2f}s">{"".join(group)}</g>')
    wx, wy = pos[last][winner]
    labels = [
        f'<text x="{pos[0][0][0]}" y="{H - 22}" text-anchor="middle" class="m">input</text>',
        f'<text x="{pos[2][0][0]}" y="{H - 22}" text-anchor="middle" class="m">hidden</text>',
        f'<text x="{wx}" y="{H - 22}" text-anchor="middle" class="m">output</text>',
        f'<text x="{wx + 20}" y="{wy + 5}" class="m a o" style="animation-delay:{last * STEP:.2f}s">0.97</text>',
    ]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="AbdulSamad. Senior AI student: LLMs, agents, deep learning. A small neural network running a forward pass.">
<style>
  .m {{ font-family: {MONO}; font-size: 13px; fill: {p["muted"]}; }}
  .a {{ fill: {p["accent"]}; }}
  .name {{ font-family: {SANS}; font-size: 66px; font-weight: 700; fill: {p["fg"]}; letter-spacing: -1.5px; }}
  .line {{ font-family: {MONO}; font-size: 19px; fill: {p["muted"]}; }}
  .hi {{ fill: {p["fg"]}; }}
  .base line {{ stroke: {p["edge"]}; stroke-width: 1; }}
  .e line {{ stroke: {p["on"]}; stroke-width: 1.6; }}
  .nodes circle {{ fill: {p["node"]}; stroke: {p["muted"]}; stroke-width: 1.5; }}
  .e, .n, .o {{ opacity: 0; animation: pulse {CYCLE}s ease-out infinite; }}
  @keyframes pulse {{ 0% {{ opacity: 0; }} 8% {{ opacity: 1; }} 45% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
  .o {{ animation-name: hold; }}
  @keyframes hold {{ 0% {{ opacity: 0; }} 6% {{ opacity: 1; }} 40% {{ opacity: 1; }} 55% {{ opacity: 0; }} 100% {{ opacity: 0; }} }}
  .cursor {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .e, .n, .o, .cursor {{ animation: none; }}
    .e, .n {{ opacity: 0.6; }} .o {{ opacity: 1; }}
  }}
</style>
<rect width="{W}" height="{H}" fill="{p["bg"]}"/>
<g class="base">{"".join(base)}</g>
{"".join(lit)}
<g class="nodes">{"".join(nodes)}</g>
{"".join(lit_nodes)}
{"".join(labels)}
<text x="46" y="146" class="name">AbdulSamad</text>
<text x="50" y="200" class="line">Senior AI student</text>
<text x="50" y="228" class="line">LLMs, agents, deep learning</text>
<text x="50" y="276" class="line"><tspan class="hi">&gt;</tspan> samad.codes<tspan class="cursor hi">_</tspan></text>
</svg>
"""


if __name__ == "__main__":
    for name, palette in THEMES.items():
        with open(f"assets/header-{name}.svg", "w") as out:
            out.write(build(palette))
