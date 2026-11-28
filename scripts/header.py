"""Generates assets/header-dark.svg and assets/header-light.svg.

Name on the left, a small static network diagram on the right.
Run from the repo root: python3 scripts/header.py
"""

W, H = 1200, 300
LAYERS = [3, 5, 5, 2]
NX0, NX1 = 700, 1110
CY, GAP, R = 150, 42, 7

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0d1117", fg="#e6edf3", muted="#7d8590", edge="#21262d", node="#0d1117", ring="#484f58"),
    "light": dict(bg="#ffffff", fg="#1f2328", muted="#656d76", edge="#d8dee4", node="#ffffff", ring="#8c959f"),
}


def positions():
    pos = []
    for i, n in enumerate(LAYERS):
        x = NX0 + i * (NX1 - NX0) / (len(LAYERS) - 1)
        top = CY - (n - 1) * GAP / 2
        pos.append([(round(x), round(top + j * GAP)) for j in range(n)])
    return pos


def build(p):
    pos = positions()
    edges = [
        f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'
        for i in range(len(pos) - 1)
        for a in pos[i]
        for b in pos[i + 1]
    ]
    nodes = [f'<circle cx="{x}" cy="{y}" r="{R}"/>' for layer in pos for x, y in layer]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="AbdulSamad. AI student, deep learning and LLMs.">
<style>
  .name {{ font-family: {SANS}; font-size: 68px; font-weight: 700; fill: {p["fg"]}; letter-spacing: -1.2px; }}
  .line {{ font-family: {MONO}; font-size: 23px; fill: {p["muted"]}; }}
  .edges line {{ stroke: {p["edge"]}; stroke-width: 1; }}
  .nodes circle {{ fill: {p["node"]}; stroke: {p["ring"]}; stroke-width: 1.5; }}
</style>
<rect width="{W}" height="{H}" fill="{p["bg"]}"/>
<g class="edges">{"".join(edges)}</g>
<g class="nodes">{"".join(nodes)}</g>
<text x="46" y="140" class="name">AbdulSamad</text>
<text x="49" y="196" class="line">AI student · deep learning and LLMs</text>
</svg>
"""


if __name__ == "__main__":
    for name, palette in THEMES.items():
        with open(f"assets/header-{name}.svg", "w") as out:
            out.write(build(palette))
