"""Fetch live public GitHub metrics and render self-hosted stats & top-language SVGs."""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from pathlib import Path

LANG_COLORS = {
    "Python": "#3572A5",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "HTML": "#E34C26",
    "CSS": "#563D7C",
    "Shell": "#89E051",
    "Dockerfile": "#384D54",
}


def fetch_json(url: str, token: str = "") -> object:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "hasim2006-profile-stats"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect_github_metrics(username: str, token: str = "") -> dict:
    user = fetch_json(f"https://api.github.com/users/{username}", token)
    repos = fetch_json(f"https://api.github.com/users/{username}/repos?per_page=100&type=owner", token)
    own_repos = [r for r in repos if isinstance(r, dict) and not r.get("fork")]

    total_stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in own_repos)
    lang_counts: dict[str, int] = {}
    for repo in own_repos:
        lang = repo.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + max(1, int(repo.get("size", 1)))

    total_weight = sum(lang_counts.values()) or 1
    top_langs = sorted(lang_counts.items(), key=lambda item: item[1], reverse=True)[:6]
    lang_pcts = [
        (name, round(weight / total_weight * 100.0, 1), LANG_COLORS.get(name, "#22D3EE"))
        for name, weight in top_langs
    ]

    return {
        "name": user.get("name") or username,
        "public_repos": len(own_repos),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "followers": int(user.get("followers", 0)),
        "languages": lang_pcts,
    }


def render_stats_svg(metrics: dict, theme: str = "dark") -> str:
    is_dark = theme == "dark"
    bg = "#0A101F" if is_dark else "#FFFFFF"
    border = "#1E293B" if is_dark else "#E2E8F0"
    title = "#22D3EE" if is_dark else "#0369A1"
    label = "#94A3B8" if is_dark else "#475569"
    value = "#F8FAFC" if is_dark else "#0F172A"
    accent = "#A78BFA" if is_dark else "#6D28D9"

    rows = [
        ("Owned Public Repositories", str(metrics["public_repos"])),
        ("Total Stars Earned", str(metrics["total_stars"])),
        ("Total Repository Forks", str(metrics["total_forks"])),
        ("GitHub Followers", str(metrics["followers"])),
    ]
    rows_svg = []
    for idx, (lbl, val) in enumerate(rows):
        y = 74 + idx * 28
        rows_svg.append(
            f'<circle cx="28" cy="{y - 4}" r="3.5" fill="{accent}"/>'
            f'<text x="42" y="{y}" font-size="13.5" fill="{label}">{lbl}</text>'
            f'<text x="468" y="{y}" font-size="14" font-weight="700" fill="{value}" text-anchor="end">{val}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 495 195" width="100%" role="img" aria-label="GitHub Overview Statistics">
  <style>
    text {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }}
  </style>
  <rect width="495" height="195" rx="10" fill="{bg}" stroke="{border}" stroke-width="1.2"/>
  <text x="24" y="36" font-size="17" font-weight="700" fill="{title}">GitHub Activity Snapshot</text>
  {''.join(rows_svg)}
</svg>
"""


def render_langs_svg(metrics: dict, theme: str = "dark") -> str:
    is_dark = theme == "dark"
    bg = "#0A101F" if is_dark else "#FFFFFF"
    border = "#1E293B" if is_dark else "#E2E8F0"
    title = "#22D3EE" if is_dark else "#0369A1"
    label = "#CBD5E1" if is_dark else "#334155"

    bar_x = 24
    bar_width = 447
    cursor = float(bar_x)
    segments = []
    legend = []
    for idx, (lang, pct, col) in enumerate(metrics["languages"]):
        w = max(4.0, bar_width * (pct / 100.0))
        if idx == len(metrics["languages"]) - 1:
            w = max(4.0, (bar_x + bar_width) - cursor)
        segments.append(f'<rect x="{cursor:.1f}" y="54" width="{w:.1f}" height="10" fill="{col}"/>')
        cursor += w
        col_x = 24 if idx % 2 == 0 else 255
        row_y = 92 + (idx // 2) * 28
        legend.append(
            f'<circle cx="{col_x + 5}" cy="{row_y - 4}" r="4.5" fill="{col}"/>'
            f'<text x="{col_x + 18}" y="{row_y}" font-size="13" fill="{label}">{lang} ({pct}%)</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 495 195" width="100%" role="img" aria-label="Top Languages Across Repositories">
  <defs>
    <clipPath id="barClip"><rect x="24" y="54" width="447" height="10" rx="5"/></clipPath>
  </defs>
  <style>
    text {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }}
  </style>
  <rect width="495" height="195" rx="10" fill="{bg}" stroke="{border}" stroke-width="1.2"/>
  <text x="24" y="36" font-size="17" font-weight="700" fill="{title}">Primary Stack Distribution</text>
  <g clip-path="url(#barClip)">{''.join(segments)}</g>
  {''.join(legend)}
</svg>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--user", default="hasim2006")
    parser.add_argument("--out", default="assets")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    token = os.environ.get("GITHUB_TOKEN", "")
    metrics = collect_github_metrics(args.user, token=token)

    for theme in ("dark", "light"):
        (out_dir / f"stats-{theme}.svg").write_text(render_stats_svg(metrics, theme), encoding="utf-8")
        (out_dir / f"langs-{theme}.svg").write_text(render_langs_svg(metrics, theme), encoding="utf-8")
    print(f"Generated self-hosted GitHub SVGs in {out_dir} for {metrics['public_repos']} owned repos")


if __name__ == "__main__":
    main()
