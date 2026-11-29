"""Reusable Noir Carbon & Warm Gold SVG primitives and layout components."""

from svg_engine.theme import PALETTE, assert_fits, get_fonts_css, measure_text, xml_esc


def svg_shell(
    width: int,
    height: int,
    aria_label: str,
    defs_extra: str = "",
    style_extra: str = "",
    body: str = "",
    rx: int = 20,
    uid: str = "nc",
) -> str:
    """Wrap card body in standardized Noir Carbon & Warm Gold frame with corner precision ticks."""
    p = PALETTE
    fonts_css = get_fonts_css()
    label_xml = xml_esc(aria_label)

    # Corner tick coordinates
    m = 14
    t = 12
    x2 = width - m
    y2 = height - m

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{label_xml}">
  <defs>
    <linearGradient id="{uid}Canvas" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{p['bg_start']}">
        <animate attributeName="stop-color" values="{p['bg_start']};#0D0C0E;{p['bg_start']}" dur="12s" repeatCount="indefinite"/>
      </stop>
      <stop offset="55%" stop-color="{p['bg_mid']}"/>
      <stop offset="100%" stop-color="{p['bg_end']}">
        <animate attributeName="stop-color" values="{p['bg_end']};#161412;{p['bg_end']}" dur="12s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>

    <linearGradient id="{uid}ChampagneGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['text_primary']}"/>
      <stop offset="55%" stop-color="{p['text_secondary']}"/>
      <stop offset="100%" stop-color="{p['accent']}"/>
    </linearGradient>

    <linearGradient id="{uid}GoldSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['accent']}" stop-opacity="0"/>
      <stop offset="45%" stop-color="{p['text_secondary']}" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="{p['text_primary']}" stop-opacity="0.95"/>
      <stop offset="55%" stop-color="{p['accent']}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{p['accent']}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="{uid}FadeHairline" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['border']}" stop-opacity="0.1"/>
      <stop offset="20%" stop-color="{p['accent']}" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="{p['text_secondary']}" stop-opacity="0.75"/>
      <stop offset="80%" stop-color="{p['accent']}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{p['border']}" stop-opacity="0.1"/>
    </linearGradient>

    <filter id="{uid}GoldGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <pattern id="{uid}Grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <circle cx="16" cy="16" r="0.6" fill="{p['text_secondary']}" opacity="0.09"/>
    </pattern>
{defs_extra}
  </defs>

  <style>
{fonts_css}
{style_extra}
  </style>

  <!-- Base Noir Carbon Canvas -->
  <rect width="{width}" height="{height}" rx="{rx}" fill="url(#{uid}Canvas)"/>
  <rect width="{width}" height="{height}" rx="{rx}" fill="url(#{uid}Grid)"/>

  <!-- Precision Hairline Frame -->
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="{rx}" fill="none" stroke="{p['border']}" stroke-width="1"/>
  <rect x="{m}" y="{m}" width="{width - 2*m}" height="{height - 2*m}" rx="{max(8, rx - 6)}" fill="none" stroke="{p['border']}" stroke-width="0.6" opacity="0.7"/>

  <!-- Architectural Gold Corner Registration Ticks -->
  <g stroke="{p['accent']}" stroke-width="1" fill="none" opacity="0.65">
    <path d="M {m} {m + t} L {m} {m} L {m + t} {m}"/>
    <path d="M {x2 - t} {m} L {x2} {m} L {x2} {m + t}"/>
    <path d="M {m} {y2 - t} L {m} {y2} L {m + t} {y2}"/>
    <path d="M {x2 - t} {y2} L {x2} {y2} L {x2} {y2 - t}"/>
  </g>

  <!-- Subtle Animated Top Border Light Sweep -->
  <line x1="60" y1="0.75" x2="{width - 60}" y2="0.75" stroke="url(#{uid}GoldSweep)" stroke-width="1.2" opacity="0.55">
    <animate attributeName="x1" values="-{width}; {width}" dur="7s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0; {width * 2}" dur="7s" repeatCount="indefinite"/>
  </line>

{body}
</svg>"""


def make_spec_cell(
    x: int,
    y: int,
    w: int,
    h: int,
    title: str,
    line1: str,
    line2: str = "",
    pulse_delay: float = 0.0,
    accent_bar: bool = False,
) -> str:
    """Minimal #181715 specification card cell with exact Pillow overflow enforcement."""
    p = PALETTE
    max_w = w - 34  # 22px left indent, 12px right padding
    assert_fits(title, max_w, "font-sans", 11.5, weight="600", letter_spacing=0.3)
    assert_fits(line1, max_w, "font-sans", 10.0, weight="400")
    if line2:
        assert_fits(line2, max_w, "font-mono", 9.0, weight="400")

    t_xml = xml_esc(title)
    l1_xml = xml_esc(line1)
    l2_xml = xml_esc(line2) if line2 else ""

    stroke = p["accent"] if accent_bar else p["border"]
    stroke_op = "0.45" if accent_bar else "1"
    line2_svg = (
        f'<text x="24" y="50" class="font-mono" font-size="9" fill="{p["accent"]}">{l2_xml}</text>'
        if line2
        else ""
    )

    return f"""<g transform="translate({x}, {y})">
        <rect width="{w}" height="{h}" rx="10" fill="{p['card']}" stroke="{stroke}" stroke-opacity="{stroke_op}" stroke-width="0.9"/>
        <circle cx="13" cy="18" r="2.3" fill="{p['accent']}">
          <animate attributeName="opacity" values="0.35;1;0.35" dur="2.6s" begin="{pulse_delay:.2f}s" repeatCount="indefinite"/>
        </circle>
        <text x="24" y="21" class="font-sans" font-weight="600" font-size="11.5" fill="{p['text_primary']}" letter-spacing="0.3">{t_xml}</text>
        <text x="24" y="36" class="font-sans" font-size="10" fill="{p['text_secondary']}">{l1_xml}</text>
        {line2_svg}
      </g>"""


def make_skill_chip(
    x: int,
    y: int,
    label: str,
    highlight: bool = False,
    pulse_delay: float = 0.0,
) -> tuple[str, int]:
    """Build an auto-sized monospace pill chip and return (svg_markup, chip_width)."""
    p = PALETTE
    text_w = measure_text(label, "font-mono", 10.0, weight="600" if highlight else "400", letter_spacing=0.2)
    pad_x = 12
    chip_w = int(round(text_w + pad_x * 2 + (10 if highlight else 0)))
    h = 24
    border_col = p["accent"] if highlight else p["border"]
    border_op = "0.55" if highlight else "1"
    text_col = p["text_primary"] if highlight else p["text_secondary"]
    dot_svg = ""
    text_x = chip_w / 2.0
    if highlight:
        dot_svg = (
            f'<circle cx="11" cy="{h/2:.1f}" r="2" fill="{p["accent"]}">'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="2.4s" begin="{pulse_delay:.2f}s" repeatCount="indefinite"/>'
            f"</circle>"
        )
        text_x = 18
        anchor = "start"
    else:
        anchor = "middle"

    svg = (
        f'<g transform="translate({x}, {y})">'
        f'<rect width="{chip_w}" height="{h}" rx="6" fill="{p["card"]}" stroke="{border_col}" stroke-opacity="{border_op}" stroke-width="0.8"/>'
        f"{dot_svg}"
        f'<text x="{text_x:.1f}" y="15.5" text-anchor="{anchor}" class="font-mono" font-size="10" font-weight="{"600" if highlight else "400"}" fill="{text_col}" letter-spacing="0.2">{xml_esc(label)}</text>'
        f"</g>"
    )
    return svg, chip_w
