"""Generate CSS, SCSS, Tailwind config, and visual preview from tokens.json."""

import json
from pathlib import Path

tokens = json.loads(Path("tokens/tokens.json").read_text())

# ---------- CSS custom properties ----------
css_lines = [
    "/*",
    " * NUPGE Design System — CSS Custom Properties",
    " * Generated from tokens.json. Do not edit directly.",
    " *",
    " * Usage:",
    " *   color: var(--nupge-navy-500);",
    " *   background: var(--nupge-lime-400);",
    " */",
    "",
    ":root {",
    "  /* ---------- Brand palette ---------- */",
]

for name, data in tokens["brand"].items():
    css_lines.append(f"  /* {name} — anchor {data['anchor']} ({data['pms']}) */")
    for step, hex_val in data["scale"].items():
        css_lines.append(f"  --nupge-{name}-{step}: {hex_val};")
    css_lines.append("")

css_lines.append("  /* ---------- Neutrals ---------- */")
for step, hex_val in tokens["neutrals"].items():
    css_lines.append(f"  --nupge-neutral-{step}: {hex_val};")

css_lines.append("")
css_lines.append("  /* ---------- Semantic aliases ---------- */")
css_lines.append("  --nupge-bg: var(--nupge-neutral-100);")
css_lines.append("  --nupge-surface: #FFFFFF;")
css_lines.append("  --nupge-text: var(--nupge-navy-deep-900);")
css_lines.append("  --nupge-text-muted: var(--nupge-neutral-600);")
css_lines.append("  --nupge-primary: var(--nupge-navy-800);")
css_lines.append("  --nupge-primary-hover: var(--nupge-navy-deep-900);")
css_lines.append("  --nupge-accent: var(--nupge-green-500);")
css_lines.append("  --nupge-highlight: var(--nupge-lime-500);")
css_lines.append("  --nupge-link: var(--nupge-blue-500);")
css_lines.append("  --nupge-border: var(--nupge-neutral-200);")
css_lines.append("")
css_lines.append("  /* ---------- Typography ---------- */")
css_lines.append("  --nupge-font-display: 'Owners', 'Helvetica Neue', Arial, sans-serif;")
css_lines.append("  --nupge-font-serif: 'Optima', 'Palatino', Georgia, serif;")
css_lines.append("  --nupge-font-body: 'Open Sans', -apple-system, BlinkMacSystemFont, sans-serif;")
css_lines.append("}")

Path("tokens/colors.css").write_text("\n".join(css_lines))

# ---------- SCSS ----------
scss_lines = [
    "// NUPGE Design System — SCSS Variables",
    "// Generated from tokens.json. Do not edit directly.",
    "",
]
for name, data in tokens["brand"].items():
    scss_lines.append(f"// {name} — anchor {data['anchor']} ({data['pms']})")
    for step, hex_val in data["scale"].items():
        scss_lines.append(f"$nupge-{name}-{step}: {hex_val};")
    scss_lines.append("")

scss_lines.append("// Neutrals")
for step, hex_val in tokens["neutrals"].items():
    scss_lines.append(f"$nupge-neutral-{step}: {hex_val};")

scss_lines.append("")
scss_lines.append("// Scale maps — useful for @each loops")
for name, data in tokens["brand"].items():
    scss_lines.append(f"$nupge-{name}: (")
    for step, hex_val in data["scale"].items():
        scss_lines.append(f"  '{step}': {hex_val},")
    scss_lines.append(");")
    scss_lines.append("")

Path("tokens/colors.scss").write_text("\n".join(scss_lines))

# ---------- Tailwind config ----------
tw_lines = [
    "// NUPGE Design System — Tailwind CSS configuration",
    "// Drop this into your tailwind.config.js under theme.extend.colors",
    "",
    "module.exports = {",
    "  theme: {",
    "    extend: {",
    "      colors: {",
    "        nupge: {",
]
for name, data in tokens["brand"].items():
    tw_lines.append(f"          '{name}': {{")
    for step, hex_val in data["scale"].items():
        tw_lines.append(f"            {step}: '{hex_val}',")
    tw_lines.append("            DEFAULT: '" + data["anchor"] + "',")
    tw_lines.append("          },")
tw_lines.append("          neutral: {")
for step, hex_val in tokens["neutrals"].items():
    tw_lines.append(f"            {step}: '{hex_val}',")
tw_lines.append("          },")
tw_lines.append("        },")
tw_lines.append("      },")
tw_lines.append("      fontFamily: {")
tw_lines.append("        display: ['Owners', 'Helvetica Neue', 'Arial', 'sans-serif'],")
tw_lines.append("        serif: ['Optima', 'Palatino', 'Georgia', 'serif'],")
tw_lines.append("        body: ['Open Sans', 'system-ui', 'sans-serif'],")
tw_lines.append("      },")
tw_lines.append("    },")
tw_lines.append("  },")
tw_lines.append("};")

Path("tokens/tailwind.config.js").write_text("\n".join(tw_lines))

# ---------- D3 / JS friendly JSON (already have tokens.json; add a flat version) ----------
flat = {}
for name, data in tokens["brand"].items():
    for step, hex_val in data["scale"].items():
        flat[f"nupge-{name}-{step}"] = hex_val
for step, hex_val in tokens["neutrals"].items():
    flat[f"nupge-neutral-{step}"] = hex_val
Path("tokens/colors.flat.json").write_text(json.dumps(flat, indent=2))

print("Generated: colors.css, colors.scss, tailwind.config.js, colors.flat.json")
