"""Generates assets/stack-dark.svg and assets/stack-light.svg.

A bank of level meters, one per tool. The levels move at random;
they are not a skill rating. Run from the repo root: python3 scripts/stack.py
"""
import random

GROUPS = [
    ("languages", ["Python", "TypeScript", "JavaScript", "SQL"]),
    ("ml", ["PyTorch", "scikit-learn", "NumPy", "pandas"]),
    ("agents", ["LangGraph", "Ollama", "Gemini API", "RAG"]),
    ("build", ["Streamlit", "Playwright", "Jupyter", "Git"]),
]

W = 1200
COL_W = 285
X0, Y0 = 30, 40
ROW_H = 38
SEGS, SEG_W, SEG_GAP = 13, 8, 2
LABEL_W = 142

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#0d1117", fg="#e6edf3", muted="#7d8590", lo="#3fb950", hi="#f0883e", off="#21262d", rule="#30363d"),
    "light": dict(bg="#ffffff", fg="#1f2328", muted="#656d76", lo="#1a7f37", hi="#bc4c00", off="#eaeef2", rule="#d0d7de"),
}


def build(p):
    random.seed(11)
    rows = len(GROUPS[0][1])
    H = Y0 + 26 + rows * ROW_H + 20
    bar_w = SEGS * (SEG_W + SEG_GAP)
    out, css = [], []
    n = 0
    for gi, (group, tools) in enumerate(GROUPS):
        gx = X0 + gi * COL_W
        out.append(f'<text x="{gx}" y="{Y0}" class="g">{group}</text>')
        out.append(f'<line x1="{gx}" y1="{Y0 + 10}" x2="{gx + COL_W - 30}" y2="{Y0 + 10}" stroke="{p["rule"]}"/>')
        for ti, tool in enumerate(tools):
            y = Y0 + 26 + ti * ROW_H
            out.append(f'<text x="{gx}" y="{y + 16}" class="t">{tool}</text>')
            bx = gx + LABEL_W
            for s in range(SEGS):
                fill = p["hi"] if s >= SEGS - 3 else p["lo"]
                out.append(f'<rect x="{bx + s * (SEG_W + SEG_GAP)}" y="{y}" width="{SEG_W}" height="20" rx="1" fill="{fill}"/>')
            # a cover that slides over the tail of the meter
            dur = round(random.uniform(1.6, 3.4), 2)
            delay = round(random.uniform(-3, 0), 2)
            stops = [round(random.uniform(0.0, 0.8), 2) for _ in range(5)]
            frames = " ".join(
                f"{int(i * 25)}% {{ transform: scaleX({v}); }}" for i, v in enumerate(stops)
            )
            css.append(f"@keyframes k{n} {{ {frames} }}")
            css.append(f".c{n} {{ transform-box: fill-box; transform-origin: right; transform: scaleX({stops[0]}); animation: k{n} {dur}s ease-in-out {delay}s infinite alternate; }}")
            out.append(f'<rect class="c{n}" x="{bx - 1}" y="{y - 1}" width="{bar_w + 1}" height="22" fill="{p["off"]}"/>')
            n += 1
    out.append(f'<text x="{W - 30}" y="{H - 8}" text-anchor="end" class="g">input levels, not a skill rating</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tech stack. Languages: Python, TypeScript, JavaScript, SQL. ML: PyTorch, scikit-learn, NumPy, pandas. Agents: LangGraph, Ollama, Gemini API, RAG. Build: Streamlit, Playwright, Jupyter, Git.">
<style>
  .g {{ font-family: {MONO}; font-size: 15px; fill: {p["muted"]}; letter-spacing: 1px; }}
  .t {{ font-family: {MONO}; font-size: 18px; fill: {p["fg"]}; }}
  {" ".join(css)}
  @media (prefers-reduced-motion: reduce) {{ rect {{ animation: none !important; }} }}
</style>
<rect width="{W}" height="{H}" fill="{p["bg"]}"/>
{"".join(out)}
</svg>
"""


if __name__ == "__main__":
    for name, palette in THEMES.items():
        with open(f"assets/stack-{name}.svg", "w") as fh:
            fh.write(build(palette))
