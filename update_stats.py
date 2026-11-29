"""
Script to dynamically update the live GitHub all-time contributions and repository counters
in assets/telemetry-hud.svg. Executed locally or via .github/workflows/telemetry-sync.yml.
"""

import json
import re
import urllib.request
import xml.etree.ElementTree as ET

from generate_cards import generate_telemetry_hud

USERNAME = "SazWhatician"


def fetch_stats() -> tuple[int, int]:
    headers = {"User-Agent": "Mozilla/5.0 (Python-Telemetry-Updater)"}

    try:
        req_user = urllib.request.Request(f"https://api.github.com/users/{USERNAME}", headers=headers)
        with urllib.request.urlopen(req_user, timeout=10) as resp:
            user_data = json.loads(resp.read().decode())
            repos_count = int(user_data.get("public_repos", 35))
    except Exception as e:
        print(f"Warning: could not fetch repos ({e}), defaulting to 35")
        repos_count = 35

    try:
        req_summary = urllib.request.Request(
            f"https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username={USERNAME}",
            headers=headers,
        )
        with urllib.request.urlopen(req_summary, timeout=10) as resp:
            content = resp.read().decode()
            match = re.search(r"(\d+)\s+Contributions", content, re.I)
            contrib_count = int(match.group(1)) if match else 574
    except Exception as e:
        print(f"Warning: could not fetch contributions ({e}), defaulting to 574")
        contrib_count = 574

    return contrib_count, repos_count


def update_svg(contribs: int, repos: int) -> None:
    svg_path = "assets/telemetry-hud.svg"
    svg_content = generate_telemetry_hud(contribs, repos)

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

    ET.parse(svg_path)
    print(f"Successfully generated & validated {svg_path} ({contribs}+ contributions, {repos} repos)")


if __name__ == "__main__":
    contribs, repos = fetch_stats()
    print(f"Fetched live stats for {USERNAME}: {contribs} all-time contributions, {repos} public repos.")
    update_svg(contribs, repos)
