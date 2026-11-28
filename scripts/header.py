"""Generates assets/header-dark.svg and assets/header-light.svg.

Run from the repo root: python3 scripts/header.py
"""
import math
import random

W, H = 1200, 320
COLS, ROWS = 96, 22
X0, Y0 = 470, 40  # where the spectrogram starts
CW, CH = 7, 10    # cell size, 1px gap included

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0d1117", fg="#e6edf3", muted="#7d8590", cell="#3fb950", accent="#f0883e", rule="#30363d"),
    "light": dict(bg="#ffffff", fg="#1f2328", muted="#656d76", cell="#1a7f37", accent="#bc4c00", rule="#d0d7de"),
}


def energy(c, r):
    # Row 0 is the top (8 kHz). Syllable envelopes over time, a wobbling
    # fundamental with harmonics, and high-frequency hiss on the right half,
    # which is the part a detector should catch.
    t = c / COLS
    f = 1 - r / ROWS
    env = max(0.0, math.sin(t * math.pi * 11.3 + 0.6)) ** 0.45
    env *= 0.55 + 0.45 * math.sin(t * math.pi * 2.1 + 1.2) ** 2
    f0 = 0.09 + 0.03 * math.sin(t * 9)
    harm = sum(math.exp(-((f - k * f0) / 0.035) ** 2) / k ** 0.45 for k in range(1, 9))
    e = 1.6 * env * harm * (1.3 - f)
    if t > 0.55 and f > 0.68:
        e += 0.75 * random.random() * (0.6 + 0.4 * math.sin(c * 1.7))
    e += 0.06 * random.random()
    return min(1.0, e)


def build(p):
    random.seed(7)
    fw, fh = COLS * CW, ROWS * CH
    cells = []
    for c in range(COLS):
        for r in range(ROWS):
            e = energy(c, r)
            op = round(e * min(1.0, (c + 6) / 26), 2)
            if op < 0.07:
                continue
            fake = c / COLS > 0.55 and r < ROWS * 0.32 and e > 0.3
            fill = p["accent"] if fake else p["cell"]
            cells.append(
                f'<rect x="{X0 + c * CW}" y="{Y0 + r * CH}" width="{CW - 1}" height="{CH - 1}" '
                f'fill="{fill}" fill-opacity="{op}"/>'
            )
    ticks = "".join(
        f'<text x="{X0 + fw + 12}" y="{Y0 + i * fh / 4 + 4:.0f}" class="m">{k}</text>'
        for i, k in enumerate(["8", "6", "4", "2", "0"])
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="AbdulSamad. A spectrogram of speech with generated high-frequency artifacts marked.">
<style>
  .m {{ font-family: {MONO}; font-size: 12px; fill: {p["muted"]}; }}
  .a {{ fill: {p["accent"]}; }}
  .name {{ font-family: {SANS}; font-size: 66px; font-weight: 700; fill: {p["fg"]}; letter-spacing: -1.5px; }}
  .line {{ font-family: {MONO}; font-size: 19px; fill: {p["muted"]}; }}
  .hi {{ fill: {p["fg"]}; }}
  .head {{ animation: sweep 9s linear infinite; }}
  @keyframes sweep {{ from {{ transform: translateX(0px); }} to {{ transform: translateX({fw}px); }} }}
  .cursor {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .head, .cursor {{ animation: none; }} }}
</style>
<rect width="{W}" height="{H}" fill="{p["bg"]}"/>
{"".join(cells)}
<line x1="{X0}" y1="{Y0 + fh + 2}" x2="{X0 + fw}" y2="{Y0 + fh + 2}" stroke="{p["rule"]}"/>
{ticks}
<text x="{X0 + fw + 12}" y="{Y0 - 14}" class="m">kHz</text>
<g class="head"><rect x="{X0}" y="{Y0 - 6}" width="2" height="{fh + 12}" fill="{p["fg"]}" fill-opacity="0.5"/></g>
<text x="{X0}" y="{Y0 + fh + 24}" class="m">t &#8594;</text>
<text x="{X0 + fw}" y="{Y0 + fh + 24}" text-anchor="end" class="m a">not a real voice above 7.5 kHz</text>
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
