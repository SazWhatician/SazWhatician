"""Noir Carbon & Warm Gold SVG card builders grounded in Saswat Kumar Mohanty's CV."""

from svg_engine.primitives import make_skill_chip, make_spec_cell, svg_shell
from svg_engine.theme import (
    PALETTE,
    assert_fits,
    encode_saswat_hero,
    encode_violin_hero,
    get_b64,
    measure_text,
    xml_esc,
)


def build_hero_banner() -> str:
    """1200x390 luxury hero using saswat.png and violin.png with orbital SMIL animations."""
    p = PALETTE
    b64_saswat = encode_saswat_hero(size=280)
    b64_violin = encode_violin_hero(max_w=260, max_h=320)

    # Assert all hero copy fits strictly within left column (582px)
    eyebrow = "VSSUT BURLA · B.TECH CSE · CGPA 8.47/10"
    name = "Saswat Kumar Mohanty"
    role = "Web Developer  ·  AI/ML Developer  ·  Agentic System Designer"
    coursework = "CORE: DS & Algo · DBMS · OOP · Stats & Prob · Data Mining · AI/ML · OS"
    contact = "Odisha, India  ·  saswatmohanty029@gmail.com  ·  github.com/SazWhatician"

    assert_fits(eyebrow, 582, "font-mono", 10.0, weight="600", letter_spacing=2.0)
    assert_fits(name, 582, "font-serif-italic", 62.0, letter_spacing=0.6)
    assert_fits(role, 582, "font-sans", 14.5, weight="500", letter_spacing=0.4)
    assert_fits(coursework, 582, "font-mono", 9.2, letter_spacing=0.2)
    assert_fits(contact, 566, "font-mono", 10.0, letter_spacing=0.2)

    cell_w, cell_h = 186, 56
    c1 = make_spec_cell(0, 0, cell_w, cell_h, "Agentic AI & RAG", "LLMs · Embeddings", pulse_delay=0.0)
    c2 = make_spec_cell(198, 0, cell_w, cell_h, "Computer Vision", "PyTorch · OpenCV", pulse_delay=0.7)
    c3 = make_spec_cell(396, 0, cell_w, cell_h, "MCP & Full-Stack", "TypeScript · Docker", pulse_delay=1.4, accent_bar=True)

    defs_extra = f"""
    <radialGradient id="heroWarmAura" cx="50%" cy="50%" r="55%">
      <stop offset="0%" stop-color="{p['accent']}" stop-opacity="0.22"/>
      <stop offset="60%" stop-color="{p['accent']}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{p['bg_start']}" stop-opacity="0"/>
    </radialGradient>

    <path id="heroArcA" d="M 30 285 C 120 205, 220 95, 465 55" fill="none"/>
    <path id="heroArcB" d="M 468 295 C 340 270, 210 190, 42 75" fill="none"/>
    """

    body = f"""
  <!-- Ambient Warm Gold Spotlights -->
  <circle cx="240" cy="185" r="240" fill="url(#heroWarmAura)"/>
  <circle cx="910" cy="195" r="230" fill="url(#heroWarmAura)"/>

  <!-- LEFT EDITORIAL COLUMN (X=52..634) -->
  <g transform="translate(52, 46)">
    <text x="0" y="12" class="font-mono" font-size="10" font-weight="600" fill="{p['accent']}" letter-spacing="2.0">{xml_esc(eyebrow)}</text>

    <text x="0" y="76" class="font-serif-italic" font-size="62" fill="url(#heroChampagneGrad)" filter="url(#heroGoldGlow)" letter-spacing="0.6">{xml_esc(name)}</text>

    <text x="2" y="106" class="font-sans" font-size="14.5" font-weight="500" fill="{p['text_secondary']}" letter-spacing="0.4">{xml_esc(role)}</text>

    <!-- Animated Gold Divider & Traveling Signal Bead -->
    <g transform="translate(0, 128)">
      <line x1="0" y1="0" x2="582" y2="0" stroke="url(#heroFadeHairline)" stroke-width="0.9"/>
      <circle cy="0" r="2.2" fill="{p['text_primary']}" filter="url(#heroGoldGlow)">
        <animate attributeName="cx" values="0;582;0" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      </circle>
    </g>

    <!-- 3 Focus Pillars -->
    <g transform="translate(0, 148)">
      {c1}
      {c2}
      {c3}
    </g>

    <!-- Core Coursework -->
    <text x="0" y="238" class="font-mono" font-size="9.2" fill="{p['text_muted']}" letter-spacing="0.2">{xml_esc(coursework)}</text>

    <!-- Bottom Anchor Status -->
    <g transform="translate(0, 274)">
      <line x1="0" y1="-16" x2="582" y2="-16" stroke="{p['border']}" stroke-width="0.7"/>
      <circle cx="5" cy="4" r="3.2" fill="{p['accent']}" filter="url(#heroGoldGlow)">
        <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite"/>
      </circle>
      <text x="16" y="8" class="font-mono" font-size="10" fill="{p['text_secondary']}" letter-spacing="0.2">{xml_esc(contact)}</text>
    </g>
  </g>

  <!-- RIGHT ATELIER DIPTYCH STAGE (X=664, Y=28, W=496, H=334) -->
  <g transform="translate(664, 28)">
    <rect width="496" height="334" rx="16" fill="{p['card_deep']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="8" y="8" width="480" height="318" rx="12" fill="none" stroke="{p['accent']}" stroke-opacity="0.16" stroke-width="0.6"/>

    <!-- Background Signal Arcs & Traveling Gold Nodes -->
    <path d="M 30 285 C 120 205, 220 95, 465 55" fill="none" stroke="{p['border']}" stroke-width="0.8"/>
    <path d="M 468 295 C 340 270, 210 190, 42 75" fill="none" stroke="{p['accent']}" stroke-opacity="0.22" stroke-width="0.7" stroke-dasharray="3 5"/>
    <circle r="2.4" fill="{p['accent']}" filter="url(#heroGoldGlow)">
      <animateMotion dur="6.5s" repeatCount="indefinite"><mpath href="#heroArcA"/></animateMotion>
    </circle>
    <circle r="1.8" fill="{p['text_primary']}" opacity="0.85">
      <animateMotion dur="8.2s" repeatCount="indefinite" begin="-3s"><mpath href="#heroArcB"/></animateMotion>
    </circle>

    <!-- Astrolabe Precision Rings Behind Diptych -->
    <circle cx="248" cy="167" r="142" fill="none" stroke="{p['border']}" stroke-width="0.7"/>
    <circle cx="248" cy="167" r="126" fill="none" stroke="{p['accent']}" stroke-opacity="0.25" stroke-width="0.6" stroke-dasharray="4 6">
      <animateTransform attributeName="transform" type="rotate" from="0 248 167" to="360 248 167" dur="48s" repeatCount="indefinite"/>
    </circle>

    <!-- Back-Right Companion: violin.png -->
    <g opacity="0.94">
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-5;0,0" dur="6.4s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      <circle cx="356" cy="150" r="114" fill="url(#heroWarmAura)"/>
      <image href="data:image/png;base64,{b64_violin}" x="226" y="14" width="248" height="308" preserveAspectRatio="xMidYMid meet"/>
    </g>

    <!-- Front-Left Portrait Medallion: saswat.png -->
    <g transform="translate(134, 167)">
      <circle cx="0" cy="0" r="112" fill="url(#heroWarmAura)"/>
      <circle cx="0" cy="0" r="106" fill="{p['bg_start']}" opacity="0.82"/>
      <circle cx="0" cy="0" r="104" fill="none" stroke="{p['border']}" stroke-width="0.9"/>
      <circle cx="0" cy="0" r="104" fill="none" stroke="{p['accent']}" stroke-width="1.4" stroke-dasharray="68 120" stroke-linecap="round" opacity="0.85">
        <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="18s" repeatCount="indefinite"/>
      </circle>
      <circle cx="0" cy="0" r="97" fill="none" stroke="{p['accent']}" stroke-width="1.0" opacity="0.55"/>
      <image href="data:image/png;base64,{b64_saswat}" x="-95" y="-95" width="190" height="190" preserveAspectRatio="xMidYMid meet"/>
      <!-- Live Orbital Indicator on Medallion Perimeter -->
      <circle cx="69" cy="69" r="4" fill="{p['bg_start']}" stroke="{p['accent']}" stroke-width="1.4"/>
      <circle cx="69" cy="69" r="2" fill="{p['accent_bright']}">
        <animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite"/>
      </circle>
    </g>
  </g>"""

    return svg_shell(
        1200,
        390,
        "Saswat Kumar Mohanty — Web Developer, AI/ML Developer & Agentic System Designer",
        defs_extra=defs_extra,
        body=body,
        rx=22,
        uid="hero",
    )


def build_skills_matrix() -> str:
    """1080x318 pure-vector animated technical skills & coursework card."""
    p = PALETTE
    rows = [
        ("LANGUAGES", [("Python", True), ("C", False), ("C++", False), ("JavaScript", False), ("TypeScript", True), ("SQL", False)]),
        ("AI / ML", [("Deep Learning", True), ("CNN", False), ("Computer Vision", True), ("RNN", False), ("RAG", True), ("Agentic AI", True), ("LLMs", False), ("Embeddings", False)]),
        ("FRAMEWORKS & DATA", [("PyTorch", True), ("TensorFlow", False), ("FastAPI", True), ("Node.js", False), ("OpenCV", False), ("PostgreSQL", False), ("Qdrant", True)]),
        ("FRONTEND", [("React", True), ("GSAP", True), ("HTML", False), ("CSS", False), ("Tailwind CSS", False)]),
        ("INFRA & TOOLING", [("Docker", True), ("GitHub", False), ("MCP", True), ("Hugging Face", False), ("Zod", False)]),
    ]

    row_svgs = []
    start_y = 76
    row_step = 38
    for r_idx, (cat, items) in enumerate(rows):
        ry = start_y + r_idx * row_step
        assert_fits(cat, 166, "font-mono", 10.0, weight="600", letter_spacing=1.2)
        delay = r_idx * 0.35
        row_parts = [
            f'<g transform="translate(42, {ry})">',
            f'<circle cx="4" cy="12" r="2.2" fill="{p["accent"]}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.8s" begin="{delay:.2f}s" repeatCount="indefinite"/></circle>',
            f'<text x="16" y="15.5" class="font-mono" font-size="10" font-weight="600" fill="{p["text_secondary"]}" letter-spacing="1.2">{xml_esc(cat)}</text>',
        ]
        cx = 192
        for i_idx, (label, hi) in enumerate(items):
            chip_svg, chip_w = make_skill_chip(cx, 0, label, highlight=hi, pulse_delay=delay + i_idx * 0.18)
            row_parts.append(chip_svg)
            cx += chip_w + 8
        assert 42 + cx - 8 <= 1042, f"Skill row '{cat}' overflowed right bound: {42 + cx - 8}"
        row_parts.append("</g>")
        row_svgs.append("\n".join(row_parts))

    coursework = "COURSEWORK: DS & Algorithms · DBMS · OOP · Stats & Probability · Data Mining & Data Warehousing · AI/ML · Operating Systems"
    assert_fits(coursework, 996, "font-mono", 9.2, letter_spacing=0.2)

    body = f"""
  <!-- Header -->
  <text x="42" y="44" class="font-mono" font-size="10.5" font-weight="600" fill="{p['accent']}" letter-spacing="2.2">02 // TECHNICAL SKILLS &amp; COURSEWORK</text>
  <text x="1038" y="44" text-anchor="end" class="font-mono" font-size="10" fill="{p['text_muted']}" letter-spacing="1.5">VSSUT BURLA · CSE CORE</text>
  <line x1="42" y1="58" x2="1038" y2="58" stroke="url(#skFadeHairline)" stroke-width="0.8"/>

  <!-- Vertical Rail + Animated Scanner Bead -->
  <line x1="220" y1="74" x2="220" y2="256" stroke="{p['border']}" stroke-width="0.8"/>
  <circle cx="220" r="2.4" fill="{p['accent']}" filter="url(#skGoldGlow)">
    <animate attributeName="cy" values="76;254;76" dur="6.5s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
  </circle>

  <!-- 5 Skill Rows -->
  {chr(10).join(row_svgs)}

  <!-- Coursework Footer -->
  <line x1="42" y1="270" x2="1038" y2="270" stroke="url(#skFadeHairline)" stroke-width="0.6"/>
  <text x="42" y="292" class="font-mono" font-size="9.2" fill="{p['text_muted']}" letter-spacing="0.2">{xml_esc(coursework)}</text>
"""

    return svg_shell(
        1080,
        318,
        "Technical Skills & Core Coursework — Saswat Kumar Mohanty",
        body=body,
        rx=20,
        uid="sk",
    )


def _project_card_shell(
    uid: str,
    aria_label: str,
    eyebrow: str,
    title: str,
    summary: str,
    stack_text: str,
    repo_url: str,
    chamber_svg: str,
    cells: list[tuple[str, str, str, bool]],
    defs_extra: str = "",
) -> str:
    """Shared 1080x260 layout for flagship project cards with pure-vector animated chambers."""
    p = PALETTE
    assert_fits(eyebrow, 790, "font-mono", 10.0, weight="600", letter_spacing=2.2)
    assert_fits(title, 790, "font-serif", 36.0, letter_spacing=1.5)
    assert_fits(summary, 790, "font-sans", 12.8)
    stack_w = measure_text(stack_text, "font-mono", 10.0, weight="600", letter_spacing=0.3)
    repo_w = measure_text(repo_url, "font-mono", 10.0, weight="600", letter_spacing=0.2)
    assert stack_w + repo_w <= 760, f"Footer collision in {title}: {stack_w:.1f} + {repo_w:.1f}"

    cell_w, cell_h = 252, 64
    cell_svgs = []
    for idx, (ctitle, cline1, cline2, hi) in enumerate(cells):
        cell_svgs.append(
            make_spec_cell(idx * 269, 0, cell_w, cell_h, ctitle, cline1, cline2, pulse_delay=idx * 0.55, accent_bar=hi)
        )

    body = f"""
  <!-- LEFT ANIMATED VECTOR + LOGO CHAMBER (X=28, Y=26, W=208, H=208) -->
  <g transform="translate(28, 26)">
    <rect width="208" height="208" rx="16" fill="{p['card_deep']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="6" y="6" width="196" height="196" rx="12" fill="none" stroke="{p['accent']}" stroke-opacity="0.16" stroke-width="0.6"/>
    {chamber_svg}
  </g>

  <!-- RIGHT EDITORIAL SPECIFICATION (X=258, Y=30, W=790) -->
  <g transform="translate(258, 30)">
    <text x="0" y="12" class="font-mono" font-size="10" font-weight="600" fill="{p['accent']}" letter-spacing="2.2">{xml_esc(eyebrow)}</text>
    <text x="0" y="50" class="font-serif" font-size="36" fill="url(#{uid}ChampagneGrad)" filter="url(#{uid}GoldGlow)" letter-spacing="1.5">{xml_esc(title)}</text>
    <text x="0" y="74" class="font-sans" font-size="12.8" fill="{p['text_secondary']}">{xml_esc(summary)}</text>

    <g transform="translate(0, 90)">
      <line x1="0" y1="0" x2="790" y2="0" stroke="url(#{uid}FadeHairline)" stroke-width="0.8"/>
      <circle cy="0" r="2" fill="{p['accent_bright']}">
        <animate attributeName="cx" values="0;790;0" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      </circle>
    </g>

    <g transform="translate(0, 106)">
      {chr(10).join(cell_svgs)}
    </g>

    <g transform="translate(0, 190)">
      <line x1="0" y1="0" x2="790" y2="0" stroke="{p['border']}" stroke-width="0.7"/>
      <text x="0" y="18" class="font-mono" font-size="10" font-weight="600" fill="{p['accent']}" letter-spacing="0.3">{xml_esc(stack_text)}</text>
      <text x="790" y="18" text-anchor="end" class="font-mono" font-size="10" font-weight="600" fill="{p['text_primary']}" letter-spacing="0.2">{xml_esc(repo_url)}</text>
    </g>
  </g>"""

    return svg_shell(1080, 260, aria_label, defs_extra=defs_extra, body=body, rx=20, uid=uid)


def build_dr_debug_card() -> str:
    p = PALETTE
    b64_dbg = get_b64("assets/dr-debug-logo.png")
    defs_extra = f"""
    <linearGradient id="dbgScan" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['accent']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="#4ADE80" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{p['accent']}" stop-opacity="0"/>
    </linearGradient>
    <path id="dbgTraceL" d="M 32 142 C 32 95, 55 75, 80 72" fill="none"/>
    <path id="dbgTraceR" d="M 176 142 C 176 95, 153 75, 128 72" fill="none"/>
    """

    chamber = f"""
    <circle cx="104" cy="92" r="68" fill="none" stroke="{p['border']}" stroke-width="0.8"/>
    <circle cx="104" cy="92" r="76" fill="none" stroke="{p['accent']}" stroke-opacity="0.35" stroke-width="0.7" stroke-dasharray="4 5">
      <animateTransform attributeName="transform" type="rotate" from="0 104 92" to="360 104 92" dur="28s" repeatCount="indefinite"/>
    </circle>

    <!-- Causal Trace Telemetry Filaments -->
    <path d="M 32 142 C 32 95, 55 75, 80 72" fill="none" stroke="{p['accent']}" stroke-opacity="0.3" stroke-width="1" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" values="16;0" dur="1.8s" repeatCount="indefinite"/>
    </path>
    <path d="M 176 142 C 176 95, 153 75, 128 72" fill="none" stroke="#4ADE80" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" values="16;0" dur="1.8s" repeatCount="indefinite"/>
    </path>
    <circle r="2.2" fill="{p['accent_bright']}">
      <animateMotion dur="2.4s" repeatCount="indefinite"><mpath href="#dbgTraceL"/></animateMotion>
    </circle>
    <circle r="2.2" fill="#4ADE80">
      <animateMotion dur="2.4s" repeatCount="indefinite" begin="-1.2s"><mpath href="#dbgTraceR"/></animateMotion>
    </circle>

    <!-- Floating Mascot & Vertical Diagnostic Beam -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-5;0,0" dur="4.2s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      <image href="data:image/png;base64,{b64_dbg}" x="36" y="20" width="136" height="144" preserveAspectRatio="xMidYMid meet"/>
      <line x1="36" y1="30" x2="172" y2="30" stroke="url(#dbgScan)" stroke-width="1.6" filter="url(#dbgGoldGlow)">
        <animate attributeName="y1" values="28;152;28" dur="3.8s" repeatCount="indefinite"/>
        <animate attributeName="y2" values="28;152;28" dur="3.8s" repeatCount="indefinite"/>
      </line>
    </g>

    <!-- Bottom Status Pill -->
    <g transform="translate(104, 182)">
      <rect x="-84" y="-11" width="168" height="22" rx="11" fill="{p['card']}" stroke="{p['border']}" stroke-width="0.9"/>
      <circle cx="-69" cy="0" r="2.6" fill="#4ADE80">
        <animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/>
      </circle>
      <text x="6" y="3.5" text-anchor="middle" class="font-mono" font-size="9.0" font-weight="600" fill="{p['text_secondary']}" letter-spacing="0.8">MCP AGENT ACTIVE</text>
    </g>
    """

    return _project_card_shell(
        uid="dbg",
        aria_label="Dr Debug — AI-Powered Full-Stack Debugging Agent",
        eyebrow="PROJECT 01 · AUTONOMOUS DEBUGGING AGENT",
        title="DR DEBUG",
        summary="Captures live errors, network, interactions, framework state & Docker logs across the stack.",
        stack_text="STACK: TypeScript · MCP · Docker · Web APIs · Zod",
        repo_url="github.com/SazWhatician/Dr.Debug ↗",
        chamber_svg=chamber,
        cells=[
            ("Full-Stack Capture", "Live errors, network & UI", "Backend Docker log sync", True),
            ("Causal RCA Engine", "Temporal correlation & trace", "Root-cause tool diagnostics", False),
            ("MCP Agent Bridge", "Claude Code & Cursor", "Antigravity patches & tests", True),
        ],
        defs_extra=defs_extra,
    )


def build_medscan_card() -> str:
    p = PALETTE
    b64_med = get_b64("assets/medscan-logo.png")
    defs_extra = f"""
    <radialGradient id="medAura" cx="50%" cy="44%" r="52%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.22"/>
      <stop offset="65%" stop-color="#06B6D4" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{p['card_deep']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="medLogoClip">
      <circle cx="104" cy="78" r="61"/>
    </clipPath>
    """

    # Animated AUROC circular progress sweep (circumference r=67 is ~421, 96.09% -> 404)
    chamber = f"""
    <circle cx="104" cy="78" r="70" fill="url(#medAura)">
      <animate attributeName="opacity" values="0.7;1;0.7" dur="2.8s" repeatCount="indefinite"/>
    </circle>
    <circle cx="104" cy="78" r="67" fill="none" stroke="{p['border']}" stroke-width="1.1"/>
    <circle cx="104" cy="78" r="67" fill="none" stroke="{p['accent']}" stroke-width="1.5" stroke-dasharray="404 421" stroke-linecap="round" transform="rotate(-90 104 78)" opacity="0.78">
      <animate attributeName="stroke-dasharray" values="54 421;404 421;404 421" dur="3.6s" repeatCount="indefinite" keyTimes="0;0.45;1" calcMode="spline" keySplines="0.25 0.8 0.25 1;0 0 1 1"/>
    </circle>
    <circle cx="104" cy="78" r="74" fill="none" stroke="#22D3EE" stroke-opacity="0.28" stroke-width="0.6" stroke-dasharray="3 5">
      <animateTransform attributeName="transform" type="rotate" from="360 104 78" to="0 104 78" dur="32s" repeatCount="indefinite"/>
    </circle>

    <!-- Studio MedScan Logo -->
    <g clip-path="url(#medLogoClip)">
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-3.5;0,0" dur="4.4s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      <image href="data:image/png;base64,{b64_med}" x="41" y="15" width="126" height="126" preserveAspectRatio="xMidYMid meet"/>
    </g>

    <!-- Live ECG Waveform Trace -->
    <path d="M 24 156 L 68 156 L 76 146 L 83 164 L 91 141 L 99 163 L 106 152 L 114 156 L 184 156"
          fill="none" stroke="#22D3EE" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"
          stroke-dasharray="220" stroke-dashoffset="220" opacity="0.88">
      <animate attributeName="stroke-dashoffset" values="220;0;-220" dur="3.2s" repeatCount="indefinite"/>
    </path>

    <!-- Bottom Status Pill -->
    <g transform="translate(104, 182)">
      <rect x="-86" y="-11" width="172" height="22" rx="11" fill="{p['card']}" stroke="{p['border']}" stroke-width="0.9"/>
      <circle cx="-72" cy="0" r="2.6" fill="#22D3EE">
        <animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/>
      </circle>
      <text x="6" y="3.5" text-anchor="middle" class="font-mono" font-size="8.8" font-weight="600" fill="{p['text_secondary']}" letter-spacing="0.6">0.9609 AUROC · FASTAPI</text>
    </g>
    """

    return _project_card_shell(
        uid="med",
        aria_label="MedScan AI — Ensemble Multi-Disease Diagnostic Platform",
        eyebrow="PROJECT 02 · CLINICAL TRI-MODEL PLATFORM",
        title="MEDSCAN AI",
        summary="Multi-disease inference unifying skin-cancer ensemble, chest X-ray CNN & diabetes ANN via FastAPI.",
        stack_text="STACK: PyTorch · TensorFlow · FastAPI · Hugging Face",
        repo_url="github.com/SazWhatician/MedScan-AI ↗",
        chamber_svg=chamber,
        cells=[
            ("Skin Ensemble · 0.9609", "EfficientNetV2M + V2S", "ConvNeXt-Base softmax avg", True),
            ("PneuRecog & Diabetes", "CNN chest X-ray classifier", "ANN diabetes risk predictor", False),
            ("Hugging Face Deploy", "Custom weight & local cache", "Aligned inference pipeline", True),
        ],
        defs_extra=defs_extra,
    )


def build_polaris_card() -> str:
    p = PALETTE
    b64_pol = get_b64("assets/polaris-logo.png")
    defs_extra = f"""
    <radialGradient id="polAura" cx="50%" cy="50%" r="55%">
      <stop offset="0%" stop-color="#818CF8" stop-opacity="0.22"/>
      <stop offset="65%" stop-color="{p['accent']}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{p['card_deep']}" stop-opacity="0"/>
    </radialGradient>
    <path id="polVec1" d="M 32 54 L 96 90" fill="none"/>
    <path id="polVec2" d="M 32 128 L 96 90" fill="none"/>
    <path id="polVec3" d="M 176 58 L 96 90" fill="none"/>
    """

    chamber = f"""
    <circle cx="104" cy="90" r="76" fill="url(#polAura)">
      <animate attributeName="opacity" values="0.65;1;0.65" dur="3.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="104" cy="90" r="68" fill="none" stroke="{p['border']}" stroke-width="0.8"/>
    <circle cx="104" cy="90" r="76" fill="none" stroke="{p['accent']}" stroke-opacity="0.32" stroke-width="0.7" stroke-dasharray="3 5">
      <animateTransform attributeName="transform" type="rotate" from="0 104 90" to="360 104 90" dur="36s" repeatCount="indefinite"/>
    </circle>

    <!-- Animated Vector Knowledge-Graph Edges & Pulses -->
    <g stroke="{p['accent']}" stroke-opacity="0.35" stroke-width="0.9">
      <line x1="32" y1="54" x2="96" y2="90"/>
      <line x1="32" y1="128" x2="96" y2="90"/>
      <line x1="176" y1="58" x2="96" y2="90"/>
      <circle cx="32" cy="54" r="3" fill="{p['accent']}"/>
      <circle cx="32" cy="128" r="2.6" fill="#60A5FA"/>
      <circle cx="176" cy="58" r="2.8" fill="{p['accent']}"/>
    </g>
    <circle r="2.2" fill="{p['text_primary']}">
      <animateMotion dur="2.6s" repeatCount="indefinite"><mpath href="#polVec1"/></animateMotion>
    </circle>
    <circle r="2.2" fill="#60A5FA">
      <animateMotion dur="2.6s" repeatCount="indefinite" begin="-0.9s"><mpath href="#polVec2"/></animateMotion>
    </circle>
    <circle r="2.2" fill="{p['accent_bright']}">
      <animateMotion dur="2.6s" repeatCount="indefinite" begin="-1.7s"><mpath href="#polVec3"/></animateMotion>
    </circle>

    <!-- Floating Polaris Emblem -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-5;0,0" dur="4.4s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>
      <image href="data:image/png;base64,{b64_pol}" x="36" y="22" width="136" height="136" preserveAspectRatio="xMidYMid meet"/>
    </g>

    <!-- Bottom Status Pill -->
    <g transform="translate(104, 182)">
      <rect x="-86" y="-11" width="172" height="22" rx="11" fill="{p['card']}" stroke="{p['border']}" stroke-width="0.9"/>
      <circle cx="-71" cy="0" r="2.6" fill="#60A5FA">
        <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
      </circle>
      <text x="6" y="3.5" text-anchor="middle" class="font-mono" font-size="9.0" font-weight="600" fill="{p['text_secondary']}" letter-spacing="0.8">VECTOR RAG · QDRANT</text>
    </g>
    """

    return _project_card_shell(
        uid="pol",
        aria_label="Polaris AI Academic Navigator — FastAPI, Qdrant, RAG, OCR & LLMs",
        eyebrow="PROJECT 03 · ACADEMIC RAG NAVIGATOR",
        title="POLARIS AI",
        summary="Connects handwritten & visual notes with structured syllabus content for context-aware RAG.",
        stack_text="STACK: FastAPI · Qdrant · RAG · OCR · LLMs",
        repo_url="github.com/SazWhatician/Polaris ↗",
        chamber_svg=chamber,
        cells=[
            ("OCR & Note Ingestion", "Handwritten & visual notes", "Structured syllabus mapping", True),
            ("Qdrant Vector Search", "Semantic RAG & embeddings", "Async backend orchestration", False),
            ("Knowledge-Gap Engine", "Syllabus coverage analysis", "Grounded LLM QA workflow", True),
        ],
        defs_extra=defs_extra,
    )


def build_enigma_leadership_card() -> str:
    """1080x228 pure-vector card for Enigma Website, DevTalk & AEMS (no raster images, no internships)."""
    p = PALETTE

    # Verify copy fits inside the two 386px wide panels (max_w = 350px)
    c1_title = "Enigma Website & DevTalk"
    c1_sub = "BACKEND LEAD · OFFICIAL CLUB & DEVTALK PLATFORMS"
    c1_b1 = "• Node.js / Express.js REST APIs & PostgreSQL storage"
    c1_b2 = "• GSAP animation-driven responsive club UI"

    c2_title = "AEMS Evaluation Platform"
    c2_sub = "AI/ML & WEB TEAM · LED 6-MEMBER TEAM"
    c2_b1 = "• Academic Evaluation & Marks System for faculty"
    c2_b2 = "• Full-stack student information dashboard"

    for t in (c1_title, c2_title):
        assert_fits(t, 350, "font-serif", 24.0, letter_spacing=0.6)
    for s in (c1_sub, c2_sub):
        assert_fits(s, 350, "font-mono", 9.0, weight="600", letter_spacing=0.9)
    for b in (c1_b1, c1_b2, c2_b1, c2_b2):
        assert_fits(b, 350, "font-sans", 11.2)

    defs_extra = f"""
    <path id="engFlowA" d="M 30 96 C 68 42, 140 150, 178 96" fill="none"/>
    """

    body = f"""
  <!-- LEFT PURE-VECTOR MOTION CHAMBER (X=28, Y=26, W=208, H=176) -->
  <g transform="translate(28, 26)">
    <rect width="208" height="176" rx="16" fill="{p['card_deep']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="6" y="6" width="196" height="164" rx="12" fill="none" stroke="{p['accent']}" stroke-opacity="0.16" stroke-width="0.6"/>

    <!-- GSAP-inspired Harmonic Spline & Architecture Nodes -->
    <path d="M 24 88 C 64 28, 144 148, 184 88" fill="none" stroke="{p['border']}" stroke-width="1.2"/>
    <path d="M 24 88 C 64 28, 144 148, 184 88" fill="none" stroke="{p['accent']}" stroke-width="1.6" stroke-dasharray="56 180" stroke-linecap="round">
      <animate attributeName="stroke-dashoffset" values="236;0" dur="3.4s" repeatCount="indefinite"/>
    </path>
    <path d="M 24 88 C 64 136, 144 40, 184 88" fill="none" stroke="{p['text_secondary']}" stroke-opacity="0.28" stroke-width="0.9" stroke-dasharray="3 5"/>

    <circle cx="30" cy="96" r="4.5" fill="{p['card']}" stroke="{p['accent']}" stroke-width="1.4"/>
    <circle cx="104" cy="96" r="5.5" fill="{p['card']}" stroke="{p['text_primary']}" stroke-width="1.4"/>
    <circle cx="178" cy="96" r="4.5" fill="{p['card']}" stroke="{p['accent']}" stroke-width="1.4"/>

    <circle r="2.6" fill="{p['accent_bright']}" filter="url(#engGoldGlow)">
      <animateMotion dur="3.4s" repeatCount="indefinite"><mpath href="#engFlowA"/></animateMotion>
    </circle>

    <text x="30" y="116" text-anchor="middle" class="font-mono" font-size="8.2" fill="{p['text_muted']}">API</text>
    <text x="104" y="116" text-anchor="middle" class="font-mono" font-size="8.2" fill="{p['accent']}">PGSQL</text>
    <text x="178" y="116" text-anchor="middle" class="font-mono" font-size="8.2" fill="{p['text_muted']}">GSAP</text>

    <g transform="translate(104, 150)">
      <rect x="-78" y="-11" width="156" height="22" rx="11" fill="{p['card']}" stroke="{p['border']}" stroke-width="0.9"/>
      <circle cx="-60" cy="0" r="2.6" fill="{p['accent']}">
        <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite"/>
      </circle>
      <text x="6" y="3.5" text-anchor="middle" class="font-mono" font-size="9.0" font-weight="600" fill="{p['text_secondary']}" letter-spacing="0.8">ENIGMA · VSSUT</text>
    </g>
  </g>

  <!-- RIGHT DUAL PANELS (X=258, Y=26, W=790) -->
  <g transform="translate(258, 26)">
    <text x="0" y="12" class="font-mono" font-size="10" font-weight="600" fill="{p['accent']}" letter-spacing="2.2">04 // CAMPUS LEADERSHIP &amp; FULL-STACK BUILDS</text>
    <line x1="0" y1="24" x2="790" y2="24" stroke="url(#engFadeHairline)" stroke-width="0.8"/>

    <!-- Card 1: Enigma Website & DevTalk -->
    <g transform="translate(0, 38)">
      <rect width="386" height="138" rx="12" fill="{p['card']}" stroke="{p['border']}" stroke-width="1"/>
      <circle cx="18" cy="22" r="2.6" fill="{p['accent']}">
        <animate attributeName="opacity" values="0.4;1;0.4" dur="2.4s" repeatCount="indefinite"/>
      </circle>
      <text x="30" y="25" class="font-mono" font-size="9" font-weight="600" fill="{p['accent']}" letter-spacing="0.9">{xml_esc(c1_sub)}</text>
      <text x="18" y="56" class="font-serif" font-size="24" fill="{p['text_primary']}" letter-spacing="0.6">{xml_esc(c1_title)}</text>
      <text x="18" y="82" class="font-sans" font-size="11.2" fill="{p['text_secondary']}">{xml_esc(c1_b1)}</text>
      <text x="18" y="102" class="font-sans" font-size="11.2" fill="{p['text_secondary']}">{xml_esc(c1_b2)}</text>
      <text x="18" y="124" class="font-mono" font-size="9.2" fill="{p['text_muted']}">STACK: Node.js · Express.js · PostgreSQL · GSAP</text>
    </g>

    <!-- Card 2: AEMS -->
    <g transform="translate(404, 38)">
      <rect width="386" height="138" rx="12" fill="{p['card']}" stroke="{p['border']}" stroke-width="1"/>
      <circle cx="18" cy="22" r="2.6" fill="{p['accent']}">
        <animate attributeName="opacity" values="0.4;1;0.4" dur="2.4s" begin="1.1s" repeatCount="indefinite"/>
      </circle>
      <text x="30" y="25" class="font-mono" font-size="9" font-weight="600" fill="{p['accent']}" letter-spacing="0.9">{xml_esc(c2_sub)}</text>
      <text x="18" y="56" class="font-serif" font-size="24" fill="{p['text_primary']}" letter-spacing="0.6">{xml_esc(c2_title)}</text>
      <text x="18" y="82" class="font-sans" font-size="11.2" fill="{p['text_secondary']}">{xml_esc(c2_b1)}</text>
      <text x="18" y="102" class="font-sans" font-size="11.2" fill="{p['text_secondary']}">{xml_esc(c2_b2)}</text>
      <text x="18" y="124" class="font-mono" font-size="9.2" fill="{p['text_muted']}">IMPACT: 6-member team delivery · Enigma Club, VSSUT</text>
    </g>
  </g>"""

    return svg_shell(
        1080,
        228,
        "Campus Leadership & Full-Stack Systems — Enigma Coding Club, VSSUT",
        body=body,
        rx=20,
        uid="eng",
    )


def generate_telemetry_hud(contribs: int = 1042, repos: int = 39) -> str:
    """1000x290 live animated telemetry HUD synced automatically via update_stats.py."""
    p = PALETTE
    contrib_str = str(contribs)
    repo_str = str(repos)

    def make_card_reels(num_str: str, prefix: str):
        clips, styles, groups = [], [], []
        x_start = 32
        if len(num_str) <= 3:
            w_box, step = 50, 54
        elif len(num_str) == 4:
            w_box, step = 42, 44
        else:
            w_box, step = 36, 38
        row_h = 96
        for i, ch in enumerate(num_str):
            d = int(ch)
            cid = f"{prefix}{i+1}"
            bx = x_start + i * step
            cx = bx + w_box / 2.0
            clips.append(f'<clipPath id="clip_{cid}"><rect x="{bx}" y="66" width="{w_box}" height="70"/></clipPath>')
            if d == 0:
                digits = ["9", "8", "7", "6", "5", "4", "3", "2", "1", "0", "0"]
                dy = -(10 * row_h)
            else:
                digits = [str(k) for k in range(d + 1)]
                dy = -(d * row_h)

            dur = 1.9 + i * 0.28
            delay = 0.1 + i * 0.08
            kf = f"kf_{cid}"
            cls = f"roll_{cid}"
            styles.append(f"    .{cls} {{ animation-name: {kf}; animation-duration: {dur:.1f}s; animation-delay: {delay:.2f}s; }}")
            styles.append(f"    @keyframes {kf} {{ from {{ transform: translateY(0); }} to {{ transform: translateY({dy}px); }} }}")
            tspans = "\n".join([f'        <text x="{cx:.1f}" y="{128 + k * row_h}">{dg}</text>' for k, dg in enumerate(digits)])
            groups.append(
                f"""    <g clip-path="url(#clip_{cid})">
      <g class="reel {cls} font-serif" font-size="70" fill="url(#telChampagneGrad)" text-anchor="middle">
{tspans}
      </g>
    </g>"""
            )
        end_x = x_start + len(num_str) * step
        return clips, styles, groups, end_x

    c_clips, c_styles, c_groups, c_end_x = make_card_reels(contrib_str, "CommitC")
    r_clips, r_styles, r_groups, _ = make_card_reels(repo_str, "RepoR")
    plus_x = c_end_x + 2
    contribs_fmt = f"{contribs:,}"

    defs_extra = f"""
    <linearGradient id="telBarGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p['border']}"/>
      <stop offset="50%" stop-color="{p['accent']}"/>
      <stop offset="100%" stop-color="{p['text_primary']}"/>
    </linearGradient>
    {"    ".join(c_clips + r_clips)}
    """

    style_extra = f"""
    .reel {{
      animation-timing-function: cubic-bezier(0.16, 1, 0.3, 1);
      animation-fill-mode: forwards;
      animation-iteration-count: 1;
    }}
{chr(10).join(c_styles + r_styles)}
    .bar-grow {{
      transform-origin: left center;
      animation: kfBar 2.1s cubic-bezier(0.16, 1, 0.3, 1) forwards;
      transform: scaleX(0);
    }}
    @keyframes kfBar {{ to {{ transform: scaleX(1); }} }}
    """

    body = f"""
  <!-- Header -->
  <text x="40" y="42" class="font-mono" font-size="10.5" font-weight="600" fill="{p['accent']}" letter-spacing="2.2">01 // LIVE GITHUB TELEMETRY</text>
  <text x="960" y="42" text-anchor="end" class="font-mono" font-size="10" fill="{p['text_muted']}" letter-spacing="1.4">@SAZWHATICIAN · SYNCED VIA ACTIONS</text>
  <line x1="40" y1="54" x2="960" y2="54" stroke="url(#telFadeHairline)" stroke-width="0.8"/>

  <!-- LEFT CARD: ALL-TIME CONTRIBUTIONS -->
  <g transform="translate(40, 70)">
    <rect width="444" height="186" rx="14" fill="{p['card']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="6" y="6" width="432" height="174" rx="10" fill="none" stroke="{p['accent']}" stroke-opacity="0.14" stroke-width="0.6"/>

    <circle cx="32" cy="30" r="2.8" fill="{p['accent']}">
      <animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text x="44" y="34" class="font-mono" font-size="10.5" font-weight="600" fill="{p['text_secondary']}" letter-spacing="1.6">ALL-TIME CONTRIBUTIONS</text>

    <!-- Live Animated Pulse Pill -->
    <g transform="translate(310, 20)">
      <rect width="106" height="22" rx="11" fill="{p['card_deep']}" stroke="{p['border']}" stroke-width="0.9"/>
      <circle cx="14" cy="11" r="2.6" fill="#4ADE80">
        <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
      </circle>
      <text x="62" y="14.5" text-anchor="middle" class="font-mono" font-size="9" font-weight="600" fill="{p['text_secondary']}" letter-spacing="0.8">LIVE SYNC</text>
    </g>

{chr(10).join(c_groups)}
    <text x="{plus_x}" y="114" class="font-serif-italic" font-size="42" fill="{p['accent']}">+</text>

    <!-- Animated Vector Signal Sparkline on Right -->
    <path d="M 276 112 L 298 112 L 308 98 L 318 122 L 328 88 L 338 116 L 348 106 L 358 112 L 414 112"
          fill="none" stroke="{p['accent']}" stroke-opacity="0.55" stroke-width="1.3" stroke-dasharray="160" stroke-dashoffset="160">
      <animate attributeName="stroke-dashoffset" values="160;0;-160" dur="3.6s" repeatCount="indefinite"/>
    </path>

    <rect x="32" y="148" width="380" height="2" rx="1" fill="{p['border']}"/>
    <rect class="bar-grow" x="32" y="148" width="380" height="2" rx="1" fill="url(#telBarGrad)"/>
    <text x="32" y="170" class="font-sans" font-size="11" fill="{p['text_muted']}">Cumulative commits, PRs &amp; code reviews</text>
    <text x="412" y="170" text-anchor="end" class="font-mono" font-size="10.5" font-weight="600" fill="{p['text_primary']}">{contribs_fmt}+ Logged</text>
  </g>

  <!-- RIGHT CARD: PUBLIC REPOSITORIES -->
  <g transform="translate(516, 70)">
    <rect width="444" height="186" rx="14" fill="{p['card']}" stroke="{p['border']}" stroke-width="1"/>
    <rect x="6" y="6" width="432" height="174" rx="10" fill="none" stroke="{p['accent']}" stroke-opacity="0.14" stroke-width="0.6"/>

    <circle cx="32" cy="30" r="2.8" fill="{p['accent']}">
      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" begin="0.8s" repeatCount="indefinite"/>
    </circle>
    <text x="44" y="34" class="font-mono" font-size="10.5" font-weight="600" fill="{p['text_secondary']}" letter-spacing="1.6">PUBLIC REPOSITORIES</text>

    <g transform="translate(296, 20)">
      <rect width="120" height="22" rx="11" fill="{p['card_deep']}" stroke="{p['border']}" stroke-width="0.9"/>
      <circle cx="14" cy="11" r="2.6" fill="{p['accent']}">
        <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite"/>
      </circle>
      <text x="68" y="14.5" text-anchor="middle" class="font-mono" font-size="9" font-weight="600" fill="{p['text_secondary']}" letter-spacing="0.8">REPOSITORIES</text>
    </g>

{chr(10).join(r_groups)}

    <!-- Orbiting Mini Radar Arc -->
    <g transform="translate(364, 102)">
      <circle cx="0" cy="0" r="22" fill="none" stroke="{p['border']}" stroke-width="0.8"/>
      <circle cx="0" cy="0" r="15" fill="none" stroke="{p['accent']}" stroke-opacity="0.45" stroke-width="1" stroke-dasharray="18 28">
        <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="10s" repeatCount="indefinite"/>
      </circle>
      <circle cx="0" cy="0" r="3" fill="{p['accent']}"/>
    </g>

    <rect x="32" y="148" width="380" height="2" rx="1" fill="{p['border']}"/>
    <rect class="bar-grow" x="32" y="148" width="380" height="2" rx="1" fill="url(#telBarGrad)" style="animation-delay:0.2s;"/>
    <text x="32" y="170" class="font-sans" font-size="11" fill="{p['text_muted']}">AI agents, vision models &amp; web systems</text>
    <text x="412" y="170" text-anchor="end" class="font-mono" font-size="10.5" font-weight="600" fill="{p['text_primary']}">{repos} Active</text>
  </g>"""

    return svg_shell(
        1000,
        290,
        f"Live GitHub Telemetry — {contribs}+ Contributions & {repos} Public Repositories",
        defs_extra=defs_extra,
        style_extra=style_extra,
        body=body,
        rx=20,
        uid="tel",
    )
