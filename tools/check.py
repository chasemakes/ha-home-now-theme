"""Checks the theme: both modes complete, every value a string, text readable (WCAG contrast)."""
import re, sys, pathlib, yaml

theme = yaml.safe_load((pathlib.Path(__file__).parent.parent / "themes/home_now.yaml").read_text())["Home now"]
bad = []

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

def ratio(a, b):
    a, b = sorted((lum(a), lum(b)), reverse=True)
    return (a + .05) / (b + .05)

modes = theme["modes"]
only = set(modes["dark"]) ^ set(modes["light"])
if only - {"ha-color-on-primary-loud"}:
    bad.append(f"only in one mode: {sorted(only)}")
for name, m in modes.items():
    m = {"ha-color-on-primary-loud": "#ffffff", **m}
    for k, v in m.items():
        if not isinstance(v, str) or not re.fullmatch(r"#[0-9a-f]{6}([0-9a-f]{2})?", v):
            bad.append(f"{name} {k}: {v!r} is not a hex color")
    n, p = (lambda x: m[f"ha-color-neutral-{x}"]), (lambda x: m[f"ha-color-primary-{x}"])
    dark = name == "dark"
    pairs = [(t, b, 4.5) for t in ("primary-text-color", "secondary-text-color") for b in ("primary-background-color", "card-background-color", "secondary-background-color")]
    pairs += [("primary-color", b, 4.5) for b in ("primary-background-color", "card-background-color")]
    pairs += [("text-primary-color", "primary-color", 4.5), ("text-light-primary-color", "light-primary-color", 4.5), ("text-accent-color", "accent-color", 4.5),
              ("ha-color-on-primary-loud", "ha-color-primary-40", 4.5), ("ha-color-on-primary-loud", "ha-color-primary-30", 4.5)]
    # Button text on its tint, resting and hover, as Home Assistant pairs them in each mode
    text, fills = (p(60), (p(10), p(20))) if dark else (p(40), (p(90), p(80)))
    pairs += [(text, f, 4.5) for f in fills]
    text, fills = (n(60), (n(10), n(20))) if dark else (n(40), (n(90), n(80)))
    pairs += [(text, f, 4.5) for f in fills]
    pairs += [(f"{c}-color", "card-background-color", 4.5) for c in ("error", "warning", "success", "info")]
    pairs += [(k, "card-background-color", 3) for k in m if k.endswith("-color") and k.split("-color")[0] in "red pink purple deep-purple indigo blue light-blue cyan teal green light-green lime yellow amber orange deep-orange brown blue-grey grey".split()]
    for a, b, need in pairs:
        r = ratio(m.get(a, a), m.get(b, b))
        if r < need:
            bad.append(f"{name}: {a} on {b} is {r:.2f}, needs {need}")
    print(f"{name}: {len(m)} colors, {len(pairs)} pairs checked")
print("\n".join(bad) or "all good")
sys.exit(bool(bad))
