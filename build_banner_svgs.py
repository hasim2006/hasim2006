"""Generate lightweight (<15KB) dark/light architectural hero banner SVGs."""

from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent


def build_banner_svg(theme: str = "dark") -> str:
    is_dark = theme == "dark"
    bg = "#0A101F" if is_dark else "#F8FAFC"
    card_bg = "#111A2E" if is_dark else "#FFFFFF"
    border = "#1E293B" if is_dark else "#CBD5E1"
    title_col = "#F8FAFC" if is_dark else "#0F172A"
    sub_col = "#94A3B8" if is_dark else "#475569"
    accent1 = "#22D3EE" if is_dark else "#0369A1"
    accent2 = "#A78BFA" if is_dark else "#6D28D9"
    accent3 = "#10B981" if is_dark else "#047857"
    grid_col = "#1E293B" if is_dark else "#E2E8F0"

    cards = [
        ("PREDICTIVE DEFENSE", "PhantomGrid · SIH 26153", "PyTorch World Model · K-Step Rollout · XAI", accent1, 36),
        ("DEEP INTRUSION DETECTION", "Threatora · IntrusionX", "CapsNet · GNN · Transformer · SHAP", accent2, 316),
        ("VISION &amp; CRYPTOGRAPHY", "VisionExtract · TORUS", "YOLOv8 + OCR · ECC Ring Challenge Auth", accent3, 596),
        ("SPATIAL &amp; FULL-STACK", "LockPoint · GeoFlux · SmartCV", "Next.js · FastAPI · Django · Three.js", accent1, 876),
    ]

    cards_svg = []
    for label, heading, detail, col, x in cards:
        cards_svg.append(f"""
  <g>
    <rect x="{x}" y="138" width="268" height="98" rx="10" fill="{card_bg}" stroke="{border}" stroke-width="1.2"/>
    <rect x="{x}" y="138" width="268" height="4" rx="2" fill="{col}"/>
    <text x="{x + 16}" y="164" font-size="10.5" font-weight="700" fill="{col}" letter-spacing="1.0">{label}</text>
    <text x="{x + 16}" y="190" font-size="15.5" font-weight="700" fill="{title_col}">{heading}</text>
    <text x="{x + 16}" y="214" font-size="11.5" fill="{sub_col}">{detail}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 264" width="100%" height="100%" role="img" aria-label="Mohammad Hasim Engineering Architecture Overview">
  <defs>
    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{grid_col}" opacity="0.65"/>
    </pattern>
    <linearGradient id="accentBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent1}"/>
      <stop offset="50%" stop-color="{accent2}"/>
      <stop offset="100%" stop-color="{accent3}"/>
    </linearGradient>
    <style>
      text {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>
  <rect width="1180" height="264" rx="14" fill="{bg}" stroke="{border}" stroke-width="1.2"/>
  <rect width="1180" height="264" rx="14" fill="url(#dotGrid)"/>
  <rect x="0" y="0" width="1180" height="3.5" rx="2" fill="url(#accentBar)"/>

  <text x="36" y="48" class="mono" font-size="13" font-weight="700" fill="{accent1}" letter-spacing="1.4">MOHAMMAD HASIM · B.TECH CSE @ JAIN UNIVERSITY · BENGALURU, INDIA</text>
  <text x="36" y="84" font-size="28" font-weight="800" fill="{title_col}">Building Predictive AI Systems, Security Pipelines &amp; Type-Safe Web Platforms</text>
  <text x="36" y="112" font-size="14.5" fill="{sub_col}">PyTorch World Modeling  ·  Deep Intrusion Detection  ·  Real-Time Computer Vision  ·  Full-Stack TypeScript &amp; Python APIs</text>
  {''.join(cards_svg)}
</svg>
"""


def main() -> None:
    (OUTPUT_DIR / "dark.svg").write_text(build_banner_svg("dark"), encoding="utf-8")
    (OUTPUT_DIR / "light.svg").write_text(build_banner_svg("light"), encoding="utf-8")
    print("Generated lightweight dark.svg and light.svg")


if __name__ == "__main__":
    main()
