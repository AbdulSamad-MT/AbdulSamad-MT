W, H = 1200, 280
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#0d1117"/>
    <stop offset="100%" stop-color="#161b22"/>
  </linearGradient>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#2ea043"/>
    <stop offset="100%" stop-color="#3fb950"/>
  </linearGradient>
</defs>

<!-- background -->
<rect width="{W}" height="{H}" fill="url(#bg)"/>

<!-- accent bar -->
<rect x="46" y="58" width="4" height="130" rx="2" fill="url(#accent)"/>

<!-- name -->
<text x="70" y="130" font-family="{SANS}" font-size="72" font-weight="800"
      fill="#e6edf3" letter-spacing="-2">AbdulSamad</text>

<!-- role + location -->
<text x="72" y="170" font-family="{MONO}" font-size="18" fill="#7d8590">
  AI Student · IAU · Khobar, Saudi Arabia
</text>

<!-- tagline -->
<text x="72" y="210" font-family="{SANS}" font-size="20" fill="#3fb950" font-style="italic">
  "models that survive contact with real data"
</text>

<!-- decorative grid dots top-right -->
<g opacity="0.07">
{''.join(
  f'<circle cx="{900 + col*28}" cy="{40 + row*28}" r="2" fill="#e6edf3"/>'
  for row in range(8) for col in range(11)
)}
</g>
</svg>"""

with open("assets/banner-dark.svg", "w") as f:
    f.write(svg)

# light variant
svg_light = svg.replace('#0d1117', '#ffffff').replace('#161b22', '#f6f8fa') \
               .replace('#e6edf3', '#1f2328').replace('#7d8590', '#57606a') \
               .replace('#3fb950', '#1a7f37').replace('opacity="0.07"', 'opacity="0.06"') \
               .replace('stop-color="#2ea043"', 'stop-color="#1a7f37"')

with open("assets/banner-light.svg", "w") as f:
    f.write(svg_light)

print("done")
