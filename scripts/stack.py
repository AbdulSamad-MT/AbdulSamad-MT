"""Generates assets/stack-dark.svg and assets/stack-light.svg.

Four columns of tools, grouped. Run from the repo root: python3 scripts/stack.py
"""

GROUPS = [
    ("languages", ["Python", "TypeScript", "JavaScript", "SQL"]),
    ("ml", ["PyTorch", "scikit-learn", "NumPy", "pandas"]),
    ("llm", ["LangGraph", "Ollama", "Gemini API"]),
    ("tools", ["Streamlit", "Playwright", "Jupyter", "Git"]),
]

W = 1200
COL_W = 285
X0, Y0 = 30, 38
ROW_H = 40

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0d1117", fg="#e6edf3", muted="#7d8590", rule="#30363d"),
    "light": dict(bg="#ffffff", fg="#1f2328", muted="#656d76", rule="#d0d7de"),
}


def build(p):
    rows = max(len(tools) for _, tools in GROUPS)
    H = Y0 + 22 + rows * ROW_H + 10
    out = []
    for gi, (group, tools) in enumerate(GROUPS):
        gx = X0 + gi * COL_W
        out.append(f'<text x="{gx}" y="{Y0}" class="g">{group}</text>')
        out.append(f'<line x1="{gx}" y1="{Y0 + 12}" x2="{gx + COL_W - 40}" y2="{Y0 + 12}" stroke="{p["rule"]}"/>')
        for ti, tool in enumerate(tools):
            out.append(f'<text x="{gx}" y="{Y0 + 46 + ti * ROW_H}" class="t">{tool}</text>')
    label = ". ".join(f"{g}: {', '.join(t)}" for g, t in GROUPS)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">
<style>
  .g {{ font-family: {MONO}; font-size: 18px; fill: {p["muted"]}; letter-spacing: 1px; }}
  .t {{ font-family: {SANS}; font-size: 25px; fill: {p["fg"]}; }}
</style>
<rect width="{W}" height="{H}" fill="{p["bg"]}"/>
{"".join(out)}
</svg>
"""


if __name__ == "__main__":
    for name, palette in THEMES.items():
        with open(f"assets/stack-{name}.svg", "w") as fh:
            fh.write(build(palette))
