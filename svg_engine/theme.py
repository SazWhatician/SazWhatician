"""Theme tokens, embedded WOFF2 font CSS, and exact Pillow text-width measurement."""

import base64
import html
import io
import os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

PALETTE = {
    "bg_start": "#09090B",
    "bg_mid": "#0E0D0C",
    "bg_end": "#121110",
    "card": "#181715",
    "card_deep": "#131210",
    "card_hover": "#1E1C19",
    "text_primary": "#FAF7F2",
    "text_secondary": "#D6C7B2",
    "text_muted": "#9C8F7E",
    "accent": "#C9A96E",
    "accent_bright": "#E8D3A8",
    "border": "#272522",
    "border_inner": "#1F1D1A",
}

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def asset_path(*parts: str) -> str:
    return os.path.join(_ROOT, *parts)


def get_b64(rel_path: str) -> str:
    with open(asset_path(rel_path), "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


@lru_cache(maxsize=1)
def get_fonts_css() -> str:
    """Return self-contained base64 @font-face CSS (GitHub Camo-safe, zero external @import)."""
    b64_host_norm = get_b64("fonts/HostGrotesk-Normal.woff2")
    b64_host_ital = get_b64("fonts/HostGrotesk-Italic.woff2")
    b64_serif_norm = get_b64("fonts/InstrumentSerif-Normal.woff2")
    b64_serif_ital = get_b64("fonts/InstrumentSerif-Italic.woff2")
    b64_mono_reg = get_b64("fonts/JetBrainsMono-Regular.woff2")
    b64_mono_sb = get_b64("fonts/JetBrainsMono-SemiBold.woff2")

    return f"""    @font-face {{
      font-family: 'Host Grotesk';
      font-style: normal;
      font-weight: 300 800;
      font-display: swap;
      src: url(data:font/woff2;base64,{b64_host_norm}) format('woff2');
    }}
    @font-face {{
      font-family: 'Host Grotesk';
      font-style: italic;
      font-weight: 300 800;
      font-display: swap;
      src: url(data:font/woff2;base64,{b64_host_ital}) format('woff2');
    }}
    @font-face {{
      font-family: 'Instrument Serif';
      font-style: normal;
      font-weight: 400;
      font-display: swap;
      src: url(data:font/woff2;base64,{b64_serif_norm}) format('woff2');
    }}
    @font-face {{
      font-family: 'Instrument Serif';
      font-style: italic;
      font-weight: 400;
      font-display: swap;
      src: url(data:font/woff2;base64,{b64_serif_ital}) format('woff2');
    }}
    @font-face {{
      font-family: 'JetBrains Mono';
      font-style: normal;
      font-weight: 400;
      font-display: swap;
      src: url(data:font/woff2;base64,{b64_mono_reg}) format('woff2');
    }}
    @font-face {{
      font-family: 'JetBrains Mono';
      font-style: normal;
      font-weight: 500 700;
      font-display: swap;
      src: url(data:font/woff2;base64,{b64_mono_sb}) format('woff2');
    }}

    .font-sans {{
      font-family: "Host Grotesk", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      font-optical-sizing: auto;
      font-style: normal;
    }}
    .font-sans-italic {{
      font-family: "Host Grotesk", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      font-optical-sizing: auto;
      font-style: italic;
    }}
    .font-serif {{
      font-family: "Instrument Serif", Georgia, serif;
      font-weight: 400;
      font-style: normal;
    }}
    .font-serif-italic {{
      font-family: "Instrument Serif", Georgia, serif;
      font-weight: 400;
      font-style: italic;
    }}
    .font-mono {{
      font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
      font-style: normal;
    }}"""


@lru_cache(maxsize=64)
def _load_ttf(ttf_rel_path: str, size_px: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(asset_path(ttf_rel_path), size=max(1, size_px))


def resolve_ttf(cls: str, weight: str = "400", style: str = "normal") -> str:
    is_bold = str(weight) in {"500", "600", "700", "bold"}
    is_italic = "italic" in cls or style == "italic"
    if "font-mono" in cls:
        return "fonts/JetBrainsMono-SemiBold.ttf" if is_bold else "fonts/JetBrainsMono-Regular.ttf"
    if "font-serif" in cls:
        return "fonts/InstrumentSerif-Italic.ttf" if is_italic else "fonts/InstrumentSerif-Regular.ttf"
    return "fonts/HostGrotesk-SemiBold.ttf" if is_bold else "fonts/HostGrotesk-Regular.ttf"


def measure_text(
    txt: str,
    cls: str,
    font_size: float,
    weight: str = "400",
    style: str = "normal",
    letter_spacing: float = 0.0,
) -> float:
    """Measure pixel width accurately including letter-spacing."""
    if not txt:
        return 0.0
    ttf_path = resolve_ttf(cls, weight=weight, style=style)
    font = _load_ttf(ttf_path, int(round(font_size * 4)))
    bb = font.getbbox(txt)
    base_w = (bb[2] - bb[0]) / 4.0
    extra = max(0, len(txt) - 1) * float(letter_spacing)
    return base_w + extra


def assert_fits(
    txt: str,
    max_w: float,
    cls: str,
    font_size: float,
    weight: str = "400",
    style: str = "normal",
    letter_spacing: float = 0.0,
) -> float:
    w = measure_text(txt, cls, font_size, weight=weight, style=style, letter_spacing=letter_spacing)
    assert w <= max_w, (
        f"Text overflow ({cls} {font_size}px): '{txt}' measured {w:.1f}px > max {max_w:.1f}px"
    )
    return w


def xml_esc(s: str) -> str:
    return html.escape(s, quote=True)


def encode_saswat_hero(size: int = 280) -> str:
    """Crop saswat.png tightly above tableware, grade to warm Noir Carbon, apply circular vignette."""
    im = Image.open(asset_path("saswat.png")).convert("RGBA")
    crop = im.crop((120, 310, 760, 950)).resize((size, size), Image.Resampling.LANCZOS)

    rgb = crop.convert("RGB")
    rgb = ImageEnhance.Color(rgb).enhance(0.42)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.16)
    rgb = ImageEnhance.Brightness(rgb).enhance(0.90)
    r, g, b = rgb.split()
    r = r.point(lambda p: min(255, int(p * 1.05)))
    g = g.point(lambda p: min(255, int(p * 0.99)))
    b = b.point(lambda p: min(255, int(p * 0.89)))
    graded = Image.merge("RGB", (r, g, b))

    vig = Image.new("L", (size, size), 0)
    vpx = vig.load()
    c = size / 2.0
    cy = size * 0.47
    for y in range(size):
        for x in range(size):
            d = (((x - c) ** 2 + (y - cy) ** 2) ** 0.5) / c
            if d <= 0.56:
                f = 255
            elif d >= 1.0:
                f = 48
            else:
                t = (d - 0.56) / (1.0 - 0.56)
                f = int(255 - (t * t) * 207)
            vpx[x, y] = f

    noir_bg = Image.new("RGB", (size, size), (9, 9, 11))
    graded_vig = Image.composite(graded, noir_bg, vig).convert("RGBA")

    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((3, 3, size - 3, size - 3), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(1.8))
    graded_vig.putalpha(mask)

    buf = io.BytesIO()
    graded_vig.save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("utf-8")


def encode_violin_hero(max_w: int = 270, max_h: int = 330) -> str:
    """Trim violin.png transparently, grade gently to match Noir Carbon, and soften bottom edge."""
    im = Image.open(asset_path("violin.png")).convert("RGBA")
    cropped = im.crop(im.getbbox())
    cropped.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    w, h = cropped.size

    # Slightly warm and integrate highlights into the dark luxury scene without dulling the coral companion
    r, g, b, a = cropped.split()
    rgb = Image.merge("RGB", (r, g, b))
    rgb = ImageEnhance.Contrast(rgb).enhance(1.06)
    rgb = ImageEnhance.Brightness(rgb).enhance(0.95)
    nr, ng, nb = rgb.split()

    # Smooth bottom 22% and left/right edge feathering so coat sleeves blend seamlessly into #121110
    apx = a.load()
    fade_y = int(h * 0.76)
    fade_l = max(1, int(w * 0.10))
    fade_r = max(1, int(w * 0.06))
    for y in range(h):
        fy = 1.0 if y < fade_y else max(0.0, 1.0 - (y - fade_y) / max(1, h - fade_y))
        fy = fy * fy
        for x in range(w):
            fx = 1.0
            if x < fade_l:
                t = x / fade_l
                fx = t * t * (3 - 2 * t)
            elif x > w - fade_r:
                t = (w - x) / fade_r
                fx = t * t * (3 - 2 * t)
            apx[x, y] = int(apx[x, y] * fy * fx)

    out = Image.merge("RGBA", (nr, ng, nb, a))
    buf = io.BytesIO()
    out.save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("utf-8")
