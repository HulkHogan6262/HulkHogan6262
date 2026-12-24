"""Draw the birthday countdown card. Usage: birthday.py OUTPUT [YYYY-MM-DD]"""

import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

MONTH, DAY = 11, 30
LEFT, RIGHT, Y = 70, 1130, 205
FONT = "'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', 'Noto Sans', Arial, sans-serif"


def countdown(today: date) -> tuple[int, float]:
    """Return the days left, and the part of the year already done since the last birthday."""
    following = date(today.year, MONTH, DAY)
    if following < today:
        following = date(today.year + 1, MONTH, DAY)
    left = (following - today).days
    return left, 1 - left / (following - date(following.year - 1, MONTH, DAY)).days


def render(today: date) -> str:
    left, done = countdown(today)
    x = LEFT + (RIGHT - LEFT) * done
    if left:
        label = f"{left} day{'s' if left > 1 else ''} until my birthday"
        title = (
            f'<text x="66" y="125" fill="#a0a4a7" font-size="38">'
            f'<tspan fill="#c5eea6" font-size="92" font-weight="700" letter-spacing="-2">{left}</tspan>'
            f'<tspan dx="20">day{"s" if left > 1 else ""} until my birthday</tspan></text>'
        )
    else:
        label = "It's my birthday today!"
        title = f'<text x="66" y="120" fill="#c5eea6" font-size="72" font-weight="700" letter-spacing="-1.5">{label} 🎂</text>'
    # One node per month, like hops on a network path.
    nodes = []
    for i in range(13):
        position = LEFT + (RIGHT - LEFT) * i / 12
        fill, stroke = ("#c5eea6", "#c5eea6") if position <= x else ("#171a1e", "#58724e")
        nodes.append(f'<circle cx="{position:.1f}" cy="{Y}" r="8" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260" role="img" aria-label="{label}">
  <style>
    .ring {{ transform-box: fill-box; transform-origin: center; animation: ping 2.4s ease-out infinite; }}
    .packet {{ animation: travel 4s ease-in-out infinite; }}
    @keyframes ping {{ from {{ transform: scale(1); opacity: .8; }} to {{ transform: scale(3); opacity: 0; }} }}
    @keyframes travel {{ 0% {{ transform: translateX(0); opacity: 0; }} 15%, 80% {{ opacity: 1; }} 100% {{ transform: translateX({x - LEFT:.1f}px); opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .ring, .packet {{ animation: none; }} .packet {{ opacity: 0; }} }}
  </style>
  <rect width="1200" height="260" rx="16" fill="#101216"/>
  <g font-family="{FONT}">{title}</g>
  <path d="M{LEFT} {Y}H{RIGHT}" stroke="#34393e" stroke-width="4"/>
  <path d="M{LEFT} {Y}H{x:.1f}" stroke="#c5eea6" stroke-width="4"/>
  {"".join(nodes)}
  <circle class="packet" cx="{LEFT}" cy="{Y}" r="5" fill="#f0f0eb"/>
  <circle class="ring" cx="{x:.1f}" cy="{Y}" r="12" fill="none" stroke="#ffb78e" stroke-width="2.5"/>
  <circle cx="{x:.1f}" cy="{Y}" r="12" fill="#ffb78e"/>
</svg>
"""


if __name__ == "__main__":
    day = date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else datetime.now(ZoneInfo("Europe/Paris")).date()
    Path(sys.argv[1]).write_text(render(day), encoding="utf-8")
    print(f"{day}: {countdown(day)[0]} day(s) left")
