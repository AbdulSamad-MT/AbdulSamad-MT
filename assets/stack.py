"""Pill-style stack SVG — technologies as rounded tags in rows."""

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

ROWS = [
    ["Python", "TypeScript", "JavaScript", "SQL"],
    ["PyTorch", "LangGraph", "scikit-learn", "NumPy", "pandas"],
    ["Jupyter", "Playwright", "Streamlit", "Ollama", "Git"],
]

THEMES = {
    "dark":  dict(bg="#0d1117", pill="#161b22", border="#30363d", fg="#e6edf3"),
    "light": dict(bg="#ffffff", pill="#f6f8fa", border="#d0d7de", fg="#1f2328"),
}

W = 1200
PILL_H = 36
PAD_X, PAD_Y = 14, 10   # inside pill
GAP_X, GAP_Y = 10, 12   # between pills
LEFT = 24
TOP = 20
FONT = 17
RX = 6


def measure(text):
    return len(text) * 10.5 + PAD_X * 2


def build(p):
    rows_svg = []
    y = TOP
    for row in ROWS:
        x = LEFT
        for name in row:
            w = measure(name)
            rows_svg.append(
                f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{PILL_H}" rx="{RX}"'
                f' fill="{p["pill"]}" stroke="{p["border"]}" stroke-width="1"/>'
            )
            rows_svg.append(
                f'<text x="{x + w/2:.1f}" y="{y + PILL_H/2 + 6:.1f}" text-anchor="middle"'
                f' font-family="{SANS}" font-size="{FONT}" fill="{p["fg"]}">{name}</text>'
            )
            x += w + GAP_X
        y += PILL_H + GAP_Y

    H = y + 8
    label = ", ".join(n for row in ROWS for n in row)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">
<rect width="{W}" height="{H}" fill="{p['bg']}"/>
{"".join(rows_svg)}
</svg>"""


for name, theme in THEMES.items():
    with open(f"assets/stack-{name}.svg", "w") as f:
        f.write(build(theme))
print("done")
