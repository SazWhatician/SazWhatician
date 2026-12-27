"""
Script to dynamically update the live GitHub all-time contributions and repository counters
in assets/telemetry-hud.svg. Executed locally or via .github/workflows/telemetry-sync.yml.
"""

from datetime import datetime, timezone
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET

from generate_cards import generate_telemetry_hud

USERNAME = "SazWhatician"
SVG_PATH = "assets/telemetry-hud.svg"
HEADERS = {"User-Agent": "Mozilla/5.0 (Python-Telemetry-Updater)"}


def _read_existing_stats() -> tuple[int, int]:
    """Read previously recorded stats from telemetry-hud.svg so transient outages never regress counts."""
    contribs, repos = 1042, 39
    if not os.path.exists(SVG_PATH):
        return contribs, repos
    try:
        with open(SVG_PATH, encoding="utf-8") as f:
            existing = f.read()
        m_c = re.search(r"([\d,]+)\+\s+Logged", existing)
        m_r = re.search(r"(\d+)\s+Active", existing)
        if m_c:
            contribs = int(m_c.group(1).replace(",", ""))
        if m_r:
            repos = int(m_r.group(1))
    except Exception:
        pass
    return contribs, repos


def _fetch_github_native_contributions(start_year: int, end_year: int) -> int | None:
    """Sum exact yearly contribution counts directly from GitHub's contribution calendar endpoint."""
    total = 0
    for year in range(start_year, end_year + 1):
        url = f"https://github.com/users/{USERNAME}/contributions?from={year}-01-01&to={year}-12-31"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode("utf-8", errors="replace")
        m = re.search(rf"([\d,]+)\s+contributions?\s+in\s+{year}", html, re.I)
        if not m:
            m = re.search(r"([\d,]+)\s+contributions?\s+in\s+the\s+last\s+year", html, re.I)
        if m:
            total += int(m.group(1).replace(",", ""))
        elif re.search(r"\bno\s+contributions?\b", html, re.I):
            continue
        else:
            return None
    return total if total > 0 else None


def _parse_summary_card_count(svg_text: str) -> int | None:
    """Parse plain ('574'), comma ('1,042'), or suffixed ('1.03k', '1.2M') contribution counts."""
    m = re.search(r"([\d,.]+)\s*([kKmM]?)\s+Contributions", svg_text, re.I)
    if not m:
        return None
    raw = float(m.group(1).replace(",", ""))
    suffix = m.group(2).lower()
    mult = 1_000 if suffix == "k" else 1_000_000 if suffix == "m" else 1
    return int(round(raw * mult))


def fetch_stats() -> tuple[int, int]:
    fallback_contribs, fallback_repos = _read_existing_stats()
    current_year = datetime.now(timezone.utc).year
    start_year = 2025

    try:
        req_user = urllib.request.Request(f"https://api.github.com/users/{USERNAME}", headers=HEADERS)
        with urllib.request.urlopen(req_user, timeout=10) as resp:
            user_data = json.loads(resp.read().decode())
            repos_count = int(user_data.get("public_repos", fallback_repos))
            created_at = str(user_data.get("created_at", ""))
            if len(created_at) >= 4 and created_at[:4].isdigit():
                start_year = min(current_year, int(created_at[:4]))
    except Exception as e:
        print(f"Warning: could not fetch user info ({e}), using fallback {fallback_repos}")
        repos_count = fallback_repos

    # 1. Exact sum directly from GitHub native yearly contribution pages
    try:
        native = _fetch_github_native_contributions(start_year, current_year)
        if native is not None:
            return native, repos_count
    except Exception as e:
        print(f"Warning: GitHub native contributions fetch failed ({e})")

    # 2. Exact fallback via jogruber GitHub contributions JSON API
    try:
        req_api = urllib.request.Request(
            f"https://github-contributions-api.jogruber.de/v4/{USERNAME}?y=all",
            headers=HEADERS,
        )
        with urllib.request.urlopen(req_api, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            totals = data.get("total", {})
            if isinstance(totals, dict) and totals:
                return sum(int(v) for v in totals.values()), repos_count
    except Exception as e:
        print(f"Warning: jogruber contributions API failed ({e})")

    # 3. Legacy summary card fallback (now handles '1.03k' and comma-separated values)
    try:
        req_summary = urllib.request.Request(
            f"https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username={USERNAME}",
            headers=HEADERS,
        )
        with urllib.request.urlopen(req_summary, timeout=10) as resp:
            parsed = _parse_summary_card_count(resp.read().decode())
            if parsed is not None:
                return parsed, repos_count
    except Exception as e:
        print(f"Warning: summary card fallback failed ({e})")

    print(f"Warning: using existing fallback contributions ({fallback_contribs})")
    return fallback_contribs, repos_count


def update_svg(contribs: int, repos: int) -> None:
    svg_content = generate_telemetry_hud(contribs, repos)

    with open(SVG_PATH, "w", encoding="utf-8") as f:
        f.write(svg_content)

    ET.parse(SVG_PATH)
    print(f"Successfully generated & validated {SVG_PATH} ({contribs:,}+ contributions, {repos} repos)")


if __name__ == "__main__":
    contribs, repos = fetch_stats()
    print(f"Fetched live stats for {USERNAME}: {contribs} all-time contributions, {repos} public repos.")
    update_svg(contribs, repos)
