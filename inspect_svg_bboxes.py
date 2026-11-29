"""Verify that every <text> inside every SVG card container <g> fits within its bounding <rect>."""

import xml.etree.ElementTree as ET
from svg_engine.theme import measure_text

SVG_NS = "{http://www.w3.org/2000/svg}"

FILES = [
    "assets/hero-banner.svg",
    "assets/skills-matrix.svg",
    "assets/dr-debug-card.svg",
    "assets/medscan-card.svg",
    "assets/polaris-card.svg",
    "assets/enigma-leadership-card.svg",
    "assets/telemetry-hud.svg",
]


def get_text_bounds(t: ET.Element) -> tuple[float, float, float, str]:
    txt = t.text or ""
    f_size = float(t.attrib.get("font-size", 12))
    f_weight = t.attrib.get("font-weight", "400")
    f_style = t.attrib.get("font-style", "normal")
    ls = float(t.attrib.get("letter-spacing", 0))
    anchor = t.attrib.get("text-anchor", "start")
    cls = t.attrib.get("class", "font-sans")
    tx = float(t.attrib.get("x", 0))

    w = measure_text(txt, cls, f_size, weight=f_weight, style=f_style, letter_spacing=ls)
    if anchor == "middle":
        left, right = tx - w / 2.0, tx + w / 2.0
    elif anchor == "end":
        left, right = tx - w, tx
    else:
        left, right = tx, tx + w
    return left, right, w, txt


def inspect_svg(svg_file: str) -> list[str]:
    tree = ET.parse(svg_file)
    root = tree.getroot()
    viewbox = root.attrib.get("viewBox", "0 0 1000 400").split()
    card_w, card_h = float(viewbox[2]), float(viewbox[3])

    errors: list[str] = []
    print(f"\n[INSPECTING] {svg_file} ({card_w:.0f}x{card_h:.0f})")

    for g in root.iter(f"{SVG_NS}g"):
        rect = g.find(f"{SVG_NS}rect")
        texts = g.findall(f"{SVG_NS}text")
        if rect is None or not texts:
            continue

        rx = float(rect.attrib.get("x", 0))
        rw = float(rect.attrib.get("width", 0))
        rect_left, rect_right = rx, rx + rw
        circles = g.findall(f"{SVG_NS}circle")

        for t in texts:
            t_left, t_right, _, txt = get_text_bounds(t)
            if not txt.strip():
                continue
            left_ov = rect_left - t_left
            right_ov = t_right - rect_right
            if left_ov > 0.5 or right_ov > 0.5:
                err = (
                    f"OVERFLOW: '{txt}' (span {t_left:.1f}..{t_right:.1f} "
                    f"vs rect {rect_left:.1f}..{rect_right:.1f}, by {max(left_ov, right_ov):.1f}px)"
                )
                errors.append(err)
                print(f"  [X] {err}")

            # Also verify same-row status dots do not collide with text
            ty = float(t.attrib.get("y", 0))
            for c in circles:
                cy = float(c.attrib.get("cy", 0))
                cx = float(c.attrib.get("cx", 0))
                cr = float(c.attrib.get("r", 0))
                if abs(cy - (ty - 4)) < 12 and cx < t_left and (t_left - (cx + cr)) < 4.0:
                    err = f"DOT COLLISION: '{txt}' left={t_left:.1f} too close to circle right={cx + cr:.1f}"
                    errors.append(err)
                    print(f"  [X] {err}")

    if not errors:
        print(f"  [OK] 0 text bounding violations")
    return errors


if __name__ == "__main__":
    total = 0
    for f in FILES:
        total += len(inspect_svg(f))
    print(f"\nTOTAL VIOLATIONS: {total}")
    raise SystemExit(1 if total else 0)
