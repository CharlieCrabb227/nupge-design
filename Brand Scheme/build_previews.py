"""Generate SVG swatches for README previews."""

import json
from pathlib import Path

tokens = json.loads(Path("tokens/tokens.json").read_text())

Path("preview").mkdir(exist_ok=True)

STEPS = ["50", "100", "200", "300", "400", "500", "600", "700", "800", "900"]


def luminance(hex_val):
    """Relative luminance per WCAG."""
    h = hex_val.lstrip("#")
    r, g, b = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]

    def lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def text_color_for(hex_val):
    return "#0B0F1A" if luminance(hex_val) > 0.45 else "#FFFFFF"


def contrast_ratio(hex1, hex2):
    l1, l2 = luminance(hex1), luminance(hex2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def render_scale_svg(name, data, include_label=True):
    """Horizontal strip: 10 swatches labelled with step number and hex."""
    w, h = 900, 130
    sw_w = w / 10
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{name} scale">',
        f'<style>.lbl{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11px;}} .stp{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:13px;font-weight:700;}} .ring{{fill:none;stroke:#CDDB00;stroke-width:3;}}</style>',
    ]
    if include_label:
        parts[0] = parts[0].replace(f'viewBox="0 0 {w} {h}"', f'viewBox="0 0 {w} {h+28}"')
        parts.append(f'<text x="8" y="18" font-family="ui-sans-serif,system-ui,sans-serif" font-size="14" font-weight="700" fill="#0B0F1A">{name.upper()}</text>')
        parts.append(f'<text x="{w-8}" y="18" font-family="ui-sans-serif,system-ui,sans-serif" font-size="11" fill="#4A5568" text-anchor="end">anchor {data["anchor"]} at {data["anchor_step"]} · {data["pms"]}</text>')
        y_off = 28
    else:
        y_off = 0
    for i, step in enumerate(STEPS):
        hex_val = data["scale"][step]
        x = i * sw_w
        tc = text_color_for(hex_val)
        parts.append(f'<rect x="{x}" y="{y_off}" width="{sw_w}" height="{h}" fill="{hex_val}"/>')
        parts.append(f'<text x="{x+10}" y="{y_off+22}" class="stp" fill="{tc}">{step}</text>')
        parts.append(f'<text x="{x+10}" y="{y_off+h-14}" class="lbl" fill="{tc}">{hex_val}</text>')
        if step == str(data["anchor_step"]):
            parts.append(f'<rect x="{x+3}" y="{y_off+3}" width="{sw_w-6}" height="{h-6}" class="ring"/>')
    parts.append("</svg>")
    return "".join(parts)


def render_neutral_svg(neutrals):
    fake_data = {"anchor": neutrals["100"], "anchor_step": 100, "pms": "—", "scale": neutrals}
    return render_scale_svg("neutral", fake_data)


# Per-scale SVGs
for name, data in tokens["brand"].items():
    svg = render_scale_svg(name, data)
    Path(f"preview/scale-{name}.svg").write_text(svg)

Path("preview/scale-neutral.svg").write_text(render_neutral_svg(tokens["neutrals"]))


# Overview SVG — all 7 scales stacked
def render_overview():
    scales = list(tokens["brand"].items()) + [("neutral", {
        "anchor": tokens["neutrals"]["100"],
        "anchor_step": 100,
        "pms": "neutral",
        "scale": tokens["neutrals"],
    })]
    w = 900
    row_h = 70
    label_w = 120
    n = len(scales)
    h = row_h * n + 30
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="NUPGE palette overview">',
        '<style>.lbl{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:9px;} .name{font-family:ui-sans-serif,system-ui,sans-serif;font-size:13px;font-weight:700;fill:#0B0F1A;} .hdr{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:10px;fill:#4A5568;text-anchor:middle;}</style>',
    ]
    # column headers
    sw_w = (w - label_w) / 10
    for i, step in enumerate(STEPS):
        x = label_w + i * sw_w + sw_w / 2
        parts.append(f'<text x="{x}" y="18" class="hdr">{step}</text>')
    for row, (name, data) in enumerate(scales):
        y = 30 + row * row_h
        parts.append(f'<text x="8" y="{y + row_h/2 + 4}" class="name">{name}</text>')
        for i, step in enumerate(STEPS):
            hex_val = data["scale"][step]
            x = label_w + i * sw_w
            tc = text_color_for(hex_val)
            parts.append(f'<rect x="{x}" y="{y}" width="{sw_w}" height="{row_h}" fill="{hex_val}"/>')
            parts.append(f'<text x="{x + sw_w/2}" y="{y + row_h - 8}" class="lbl" fill="{tc}" text-anchor="middle">{hex_val}</text>')
            if step == str(data["anchor_step"]):
                parts.append(f'<rect x="{x+2}" y="{y+2}" width="{sw_w-4}" height="{row_h-4}" fill="none" stroke="#CDDB00" stroke-width="2.5"/>')
    parts.append("</svg>")
    return "".join(parts)


Path("preview/palette-overview.svg").write_text(render_overview())
print("Wrote overview + per-scale SVGs to preview/")

# Print contrast notes for README
print("\nContrast checks (against white and black, for primary anchors):")
for name, data in tokens["brand"].items():
    hx = data["anchor"]
    cw = contrast_ratio(hx, "#FFFFFF")
    cb = contrast_ratio(hx, "#000000")
    print(f"  {name:10} {hx}  vs white: {cw:5.2f}:1  vs black: {cb:5.2f}:1")
