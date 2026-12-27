"""Unified generator for SazWhatician GitHub profile SVGs (Noir Carbon & Warm Gold)."""

import os
import xml.etree.ElementTree as ET

from svg_engine.cards import (
    build_dr_debug_card,
    build_enigma_leadership_card,
    build_hero_banner,
    build_medscan_card,
    build_polaris_card,
    build_skills_matrix,
    generate_telemetry_hud,
)


def build_all(contribs: int = 1042, repos: int = 39) -> None:
    os.makedirs("assets", exist_ok=True)
    cards = {
        "assets/hero-banner.svg": build_hero_banner(),
        "assets/skills-matrix.svg": build_skills_matrix(),
        "assets/dr-debug-card.svg": build_dr_debug_card(),
        "assets/medscan-card.svg": build_medscan_card(),
        "assets/polaris-card.svg": build_polaris_card(),
        "assets/enigma-leadership-card.svg": build_enigma_leadership_card(),
        "assets/telemetry-hud.svg": generate_telemetry_hud(contribs, repos),
    }

    for path, content in cards.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        ET.parse(path)
        size_kb = os.path.getsize(path) / 1024.0
        print(f"Generated & validated XML: {path} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    build_all(1042, 39)
