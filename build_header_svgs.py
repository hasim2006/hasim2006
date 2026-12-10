"""Generate lightweight instant-render dark/light header SVGs for GitHub profile README."""

from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent


def build_header_svg(theme: str = "dark") -> str:
    is_dark = theme == "dark"
    text_val = "#F8FAFC" if is_dark else "#0F172A"
    text_muted = "#94A3B8" if is_dark else "#334155"
    chrome_col = "#22D3EE" if is_dark else "#0369A1"
    grad_stops = (
        ("#22D3EE", "#A78BFA", "#10B981")
        if is_dark
        else ("#0369A1", "#6D28D9", "#047857")
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 86" width="100%" height="100%" role="img" aria-label="Hi there, I'm Mohammad Hasim — AI and Cybersecurity Engineer">
  <defs>
    <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{grad_stops[0]}"/>
      <stop offset="50%" stop-color="{grad_stops[1]}"/>
      <stop offset="100%" stop-color="{grad_stops[2]}"/>
    </linearGradient>
    <linearGradient id="lineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{grad_stops[0]}" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="{grad_stops[1]}" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="{grad_stops[2]}" stop-opacity="0.9"/>
    </linearGradient>
    <style>
      text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', monospace; }}
      @keyframes wave-hand {{
        0%, 100% {{ transform: rotate(0deg); }}
        20% {{ transform: rotate(18deg); }}
        40% {{ transform: rotate(-8deg); }}
        60% {{ transform: rotate(14deg); }}
      }}
      .wave-hand {{
        transform-origin: 184px 48px;
        animation: wave-hand 2.4s infinite ease-in-out;
      }}
    </style>
  </defs>
  <rect width="1180" height="86" fill="none"/>
  <g>
    <text x="24" y="48" font-size="28" font-weight="700" fill="{grad_stops[2]}">&gt;</text>
    <text x="50" y="48" font-size="26" font-weight="700" fill="{text_val}">Hi there </text>
    <text x="184" y="48" font-size="26" class="wave-hand">👋</text>
    <text x="228" y="48" font-size="26" font-weight="500" fill="{text_muted}"> I&apos;m </text>
    <text x="294" y="48" font-size="28" font-weight="800" fill="url(#nameGrad)" letter-spacing="0.4">Mohammad Hasim</text>
  </g>
  <g>
    <rect x="854" y="24" width="302" height="34" rx="8" fill="{chrome_col}18" stroke="{chrome_col}66" stroke-width="1.2"/>
    <circle cx="874" cy="41" r="4.5" fill="{grad_stops[2]}"/>
    <text x="890" y="45" fill="{chrome_col}" font-size="12.5" font-weight="700" letter-spacing="1.1">AI &amp; CYBERSECURITY ENGINEER</text>
  </g>
  <line x1="0" y1="78" x2="1180" y2="78" stroke="url(#lineGrad)" stroke-width="1.5"/>
</svg>
"""


def main() -> None:
    (OUTPUT_DIR / "header_dark.svg").write_text(build_header_svg("dark"), encoding="utf-8")
    (OUTPUT_DIR / "header_light.svg").write_text(build_header_svg("light"), encoding="utf-8")
    print("Generated lightweight instant-render header_dark.svg and header_light.svg")


if __name__ == "__main__":
    main()
