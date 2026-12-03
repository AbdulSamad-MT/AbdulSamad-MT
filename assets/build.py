"""Builds the README banner and project card SVGs, dark and light.

Run from the repo root: python assets/build.py
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).parent

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "dark": dict(
        bg="#11161d", panel="#161c24", border="#2a323d", grid="#1d242e",
        fg="#e6edf3", muted="#8b96a3", dim="#47515e",
        accent="#d9a441", accent_soft="#6b5326",
        steel="#7aa2c8", ramp=["#161c24", "#1c2836", "#26394d", "#3a5674", "#5f86ad", "#d9a441"],
    ),
    "light": dict(
        bg="#f6f8fa", panel="#ffffff", border="#d0d7de", grid="#eaeef2",
        fg="#1f2328", muted="#59636e", dim="#afb8c1",
        accent="#9a6700", accent_soft="#f1dfb4",
        steel="#3e6b96", ramp=["#ffffff", "#edf2f7", "#d5e1ec", "#a9c0d6", "#6f93b6", "#b07d12"],
    ),
}


def svg(w, h, label, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"'
        f' role="img" aria-label="{label}">\n{body}\n</svg>\n'
    )


def text(x, y, s, size, fill, family=SANS, weight=400, anchor="start", spacing=0, extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}"'
        f' fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}"{extra}>{s}</text>'
    )


def spectrogram(t, x0, y0, cols, rows, cell, gap, seed, harmonics=4, accent_top=True):
    # harmonics that drift over time, plus noise
    rnd = random.Random(seed)
    ramp = t["ramp"]
    out = []
    for c in range(cols):
        u = c / max(cols - 1, 1)
        base = rows * (0.16 + 0.05 * math.sin(u * 5.1 + 0.6) + 0.03 * math.sin(u * 13.0))
        voiced = 0.55 + 0.45 * math.sin(u * 7.3 + 1.2) ** 2
        for r in range(rows):
            f = rows - 1 - r  # low frequencies at the bottom
            v = rnd.random() * 0.32
            for k in range(1, harmonics + 1):
                d = f - base * k
                v += voiced * math.exp(-(d * d) / (1.4 + 0.5 * k)) / (1.1 + 0.45 * k)
            v = min(v, 1.0)
            if accent_top and v > 0.9:
                level = len(ramp) - 1
            else:
                level = min(int(v / 0.9 * (len(ramp) - 1)), len(ramp) - 2)
            if level == 0:
                continue
            out.append(
                f'<rect x="{x0 + c * (cell + gap)}" y="{y0 + r * (cell + gap)}" width="{cell}" height="{cell}"'
                f' fill="{ramp[level]}"/>'
            )
    return "".join(out)


def banner(t):
    W, H = 1200, 360
    b = [f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="6" fill="{t["panel"]}" stroke="{t["border"]}"/>']

    b.append(text(60, 150, "Abdulsamad", 104, t["fg"], SANS, 800, spacing=-3))
    b.append(text(64, 206, "models that survive contact", 30, t["muted"], SANS, 400))
    b.append(text(64, 244, "with real data", 30, t["muted"], SANS, 400))
    b.append(text(64, 302, "AI student at IAU, Khobar, Saudi Arabia", 18, t["dim"], MONO, 400))

    fx, fy, fw, fh = 700, 52, 448, 256
    b.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="{t["bg"]}" stroke="{t["border"]}"/>')
    cols, rows, cell, gap = 36, 20, 10, 2
    sx = fx + (fw - (cols * (cell + gap) - gap)) / 2
    sy = fy + (fh - (rows * (cell + gap) - gap)) / 2
    b.append(spectrogram(t, round(sx), round(sy), cols, rows, cell, gap, seed=7))

    return svg(W, H, "Abdulsamad, AI student at IAU in Khobar, Saudi Arabia. Models that survive contact with real data.", "".join(b))


CW, CH = 600, 220


def frame(t):
    return f'<rect x="0.5" y="0.5" width="{CW-1}" height="{CH-1}" rx="6" fill="{t["panel"]}" stroke="{t["border"]}"/>'


def arrow(t, x1, y, x2, color=None):
    c = color or t["dim"]
    return (
        f'<line x1="{x1}" y1="{y}" x2="{x2-6}" y2="{y}" stroke="{c}" stroke-width="1.5"/>'
        f'<path d="M{x2-8} {y-5} L{x2} {y} L{x2-8} {y+5}" fill="none" stroke="{c}" stroke-width="1.5"/>'
    )


def card_drilling(t):
    b = [frame(t)]
    rnd = random.Random(3)
    for k in range(4):
        x0 = 36 + k * 46
        b.append(f'<line x1="{x0}" y1="30" x2="{x0}" y2="190" stroke="{t["grid"]}" stroke-width="30"/>')
        pts, v = [], 0.0
        for i in range(41):
            v = 0.75 * v + rnd.uniform(-1, 1)
            pts.append(f"{x0 + max(-12, min(12, v * 6)):.1f},{30 + i * 4}")
        col = t["accent"] if k == 2 else t["steel"]
        b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1.4"/>')
    b.append(text(36, 208, "sensor channels", 13, t["dim"], MONO))

    # tool names from agent_tools.py
    ax, ay = 400, 110
    tools = [("assess", 300, 52), ("search", 500, 52), ("sensors", 300, 168), ("context", 500, 168)]
    for _, tx, ty in tools:
        b.append(f'<line x1="{ax}" y1="{ay}" x2="{tx}" y2="{ty}" stroke="{t["dim"]}" stroke-width="1.2"/>')
    for name, tx, ty in tools:
        b.append(f'<rect x="{tx-44}" y="{ty-15}" width="88" height="30" rx="3" fill="{t["bg"]}" stroke="{t["border"]}"/>')
        b.append(text(tx, ty + 5, name, 14, t["muted"], MONO, anchor="middle"))
    b.append(f'<rect x="{ax-48}" y="{ay-19}" width="96" height="38" rx="3" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="1.5"/>')
    b.append(text(ax, ay + 6, "agent", 16, t["accent"], MONO, 600, anchor="middle"))
    b.append(arrow(t, 236, 110, 280))
    return svg(CW, CH, "Sensor channels feeding a ReAct agent with four tools", "".join(b))


def card_deepfake(t):
    b = [frame(t)]
    b.append(f'<rect x="28" y="34" width="210" height="140" fill="{t["bg"]}" stroke="{t["border"]}"/>')
    b.append(spectrogram(t, 35, 41, 20, 13, 8, 2, seed=11, harmonics=5))
    b.append(text(28, 200, "spectrogram", 13, t["dim"], MONO))
    b.append(arrow(t, 250, 104, 292))
    x = 302
    for i, (h, d) in enumerate([(120, 8), (96, 12), (72, 16), (52, 20)]):
        y = 104 - h / 2
        b.append(f'<rect x="{x}" y="{y}" width="{d}" height="{h}" fill="{t["bg"]}" stroke="{t["steel"]}" stroke-width="1.3"/>')
        x += d + 14
    b.append(text(302, 200, "CNN", 13, t["dim"], MONO))
    b.append(arrow(t, x + 4, 104, x + 44))
    ox = x + 54
    b.append(f'<rect x="{ox}" y="66" width="88" height="30" rx="3" fill="{t["bg"]}" stroke="{t["border"]}"/>')
    b.append(text(ox + 44, 86, "real", 15, t["muted"], MONO, anchor="middle"))
    b.append(f'<rect x="{ox}" y="112" width="88" height="30" rx="3" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="1.5"/>')
    b.append(text(ox + 44, 132, "fake", 15, t["accent"], MONO, 600, anchor="middle"))
    return svg(CW, CH, "Spectrogram passed through a CNN and classified as real or fake", "".join(b))


def card_benchmark(t):
    b = [frame(t)]
    rnd = random.Random(5)
    flagged = {1, 2, 4, 6}
    b.append(text(32, 40, "term", 13, t["dim"], MONO))
    b.append(text(170, 40, "model answer", 13, t["dim"], MONO))
    b.append(text(568, 40, "label", 13, t["dim"], MONO, anchor="end"))
    for i in range(7):
        y = 54 + i * 22
        b.append(f'<line x1="28" y1="{y+18}" x2="572" y2="{y+18}" stroke="{t["grid"]}"/>')
        b.append(f'<rect x="32" y="{y+4}" width="{rnd.randint(60, 110)}" height="8" rx="2" fill="{t["dim"]}"/>')
        b.append(f'<rect x="170" y="{y+4}" width="{rnd.randint(170, 300)}" height="8" rx="2" fill="{t["grid"] if i not in flagged else t["accent_soft"]}"/>')
        if i in flagged:
            b.append(f'<rect x="508" y="{y}" width="60" height="16" rx="2" fill="none" stroke="{t["accent"]}"/>')
        else:
            b.append(f'<rect x="508" y="{y}" width="60" height="16" rx="2" fill="none" stroke="{t["border"]}"/>')
    return svg(CW, CH, "Rows of glossary terms, model answers and hallucination labels", "".join(b))


def card_tweetoscope(t):
    # bar lengths are random, not real output
    b = [frame(t)]
    rnd = random.Random(9)
    for i in range(4):
        y = 30 + i * 40
        b.append(f'<rect x="28" y="{y}" width="190" height="32" rx="3" fill="{t["bg"]}" stroke="{t["border"]}"/>')
        b.append(f'<circle cx="44" cy="{y+16}" r="6" fill="{t["dim"]}"/>')
        b.append(f'<rect x="58" y="{y+9}" width="{rnd.randint(90, 145)}" height="5" rx="2" fill="{t["dim"]}"/>')
        b.append(f'<rect x="58" y="{y+19}" width="{rnd.randint(50, 110)}" height="5" rx="2" fill="{t["grid"]}"/>')
    b.append(text(28, 205, "recent posts", 13, t["dim"], MONO))
    b.append(arrow(t, 230, 92, 272))
    b.append(f'<rect x="282" y="72" width="64" height="40" rx="3" fill="{t["bg"]}" stroke="{t["steel"]}" stroke-width="1.3"/>')
    b.append(text(314, 97, "LLM", 14, t["steel"], MONO, 600, anchor="middle"))
    b.append(arrow(t, 354, 92, 396))
    for i, k in enumerate("OCEAN"):
        y = 42 + i * 26
        b.append(text(410, y + 11, k, 14, t["muted"], MONO, 600))
        b.append(f'<rect x="432" y="{y}" width="136" height="12" fill="{t["grid"]}"/>')
        b.append(f'<rect x="432" y="{y}" width="{rnd.randint(40, 120)}" height="12" fill="{t["accent"] if i == 1 else t["steel"]}"/>')
    b.append(text(410, 205, "trait profile", 13, t["dim"], MONO))
    return svg(CW, CH, "Recent posts sent to an LLM that returns a personality profile", "".join(b))


CARDS = {
    "drilling": card_drilling,
    "deepfake": card_deepfake,
    "benchmark": card_benchmark,
    "tweetoscope": card_tweetoscope,
}

if __name__ == "__main__":
    for name, t in THEMES.items():
        (OUT / f"banner-{name}.svg").write_text(banner(t))
        for card, fn in CARDS.items():
            (OUT / f"card-{card}-{name}.svg").write_text(fn(t))
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
