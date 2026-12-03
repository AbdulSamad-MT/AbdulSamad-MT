import math, random

W, H = 1200, 320
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

# Node graph — hand-tuned positions for aesthetic sparse scatter
random.seed(42)
NODES = [
    (760, 80), (860, 60), (950, 100), (1040, 70), (1130, 90),
    (800, 150), (900, 170), (1000, 140), (1100, 160), (1160, 200),
    (770, 230), (870, 250), (970, 220), (1070, 245), (1140, 270),
    (840, 300), (1010, 290), (1110, 310),
]
# edges between nearby nodes
EDGES = []
for i, (x1, y1) in enumerate(NODES):
    for j, (x2, y2) in enumerate(NODES):
        if i < j and math.hypot(x2-x1, y2-y1) < 145:
            EDGES.append((x1, y1, x2, y2))

THEMES = {
    "dark": dict(
        bg1="#0d1117", bg2="#0d1f17",
        fg="#e6edf3", muted="#7d8590", dim="#484f58",
        green="#3fb950", green2="#2ea043",
        edge="#1f3827", node_fill="#161b22", node_stroke="#2ea043",
    ),
    "light": dict(
        bg1="#ffffff", bg2="#f0faf2",
        fg="#1f2328", muted="#57606a", dim="#8c959f",
        green="#1a7f37", green2="#2da44e",
        edge="#c8e6c9", node_fill="#ffffff", node_stroke="#2da44e",
    ),
}


def build(t):
    edges_svg = "".join(
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="{t["edge"]}" stroke-width="1.2" opacity="0.9"/>'
        for x1, y1, x2, y2 in EDGES
    )
    nodes_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="4.5" fill="{t["node_fill"]}" '
        f'stroke="{t["node_stroke"]}" stroke-width="1.5"/>'
        for x, y in NODES
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="AbdulSamad — AI Student">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg1']}"/>
    <stop offset="100%" stop-color="{t['bg2']}"/>
  </linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{t['green']}"/>
    <stop offset="100%" stop-color="{t['green2']}"/>
  </linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{edges_svg}
{nodes_svg}
<rect x="48" y="68" width="3" height="156" rx="1.5" fill="url(#bar)"/>
<text x="72" y="150" font-family="{SANS}" font-size="82" font-weight="800"
      fill="{t['fg']}" letter-spacing="-2.5">AbdulSamad</text>
<text x="74" y="192" font-family="{MONO}" font-size="17" fill="{t['muted']}">AI Student · IAU · Khobar, Saudi Arabia</text>
<text x="74" y="228" font-family="{SANS}" font-size="18" fill="{t['green']}" font-style="italic">I build AI systems that hold up on real data.</text>
</svg>"""


for name, palette in THEMES.items():
    with open(f"assets/banner-{name}.svg", "w") as f:
        f.write(build(palette))
print("done")
