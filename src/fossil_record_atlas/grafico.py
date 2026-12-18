"""Deterministic SVG chart from the demo."""
from .core import demo
def grafico_svg():
    vals = demo()["result"]; mx = max(abs(v) for v in vals.values()) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="%d" viewBox="0 0 980 %d">' % (110+len(vals)*52, 110+len(vals)*52),
         '<rect width="100%" height="100%" fill="#070b14"/>',
         '<text x="30" y="42" fill="#fff" font-size="26" font-family="sans-serif">ARA 1638 · Fossil Record Atlas — demo</text>']
    for i, (k, v) in enumerate(vals.items()):
        w = max(8, abs(v)/mx*560); y = 70+i*52; col = "#fbbf24" if i % 2 == 0 else "#84cc16"
        out.append(f'<text x="30" y="{y+20}" fill="#dbeafe" font-size="15">{k}</text><rect x="300" y="{y}" width="{w:.1f}" height="26" rx="8" fill="{col}"/><text x="{310+w:.1f}" y="{y+20}" fill="#fff" font-size="15">{v:g}</text>')
    out.append("</svg>"); return "\n".join(out) + "\n"
