from pathlib import Path
import xml.etree.ElementTree as ET

from build_banner_svgs import build_banner_svg
from build_header_svgs import build_header_svg
from scripts.generate_stats_svgs import render_langs_svg, render_stats_svg


def test_header_svgs_render_immediately_without_external_imports() -> None:
    for theme in ("dark", "light"):
        svg = build_header_svg(theme)
        assert "Mohammad Hasim" in svg
        assert "4.0s" not in svg
        assert "fonts.googleapis.com" not in svg
        ET.fromstring(svg)


def test_banner_svgs_are_lightweight_and_valid_xml() -> None:
    for theme in ("dark", "light"):
        svg = build_banner_svg(theme)
        assert len(svg.encode("utf-8")) < 20_000
        ET.fromstring(svg)


def test_stats_and_language_svg_rendering() -> None:
    sample = {
        "name": "Mohammad Hasim",
        "public_repos": 20,
        "total_stars": 5,
        "total_forks": 2,
        "followers": 3,
        "languages": [("Python", 55.0, "#3572A5"), ("TypeScript", 45.0, "#3178C6")],
    }
    for theme in ("dark", "light"):
        ET.fromstring(render_stats_svg(sample, theme))
        ET.fromstring(render_langs_svg(sample, theme))
