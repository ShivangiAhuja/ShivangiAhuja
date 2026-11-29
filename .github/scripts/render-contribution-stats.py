import json
import sys


def main():
    calendar = json.load(sys.stdin)
    total = calendar["totalContributions"]
    active_days = current_streak = longest_streak = 0

    for week in calendar["weeks"]:
        for day in week["contributionDays"]:
            if day["contributionCount"] > 0:
                active_days += 1
                current_streak += 1
                longest_streak = max(longest_streak, current_streak)
            else:
                current_streak = 0

    print(f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="130" viewBox="0 0 420 130" role="img">
  <title>Past year on GitHub with {total:,} contributions, {active_days:,} active days, and a longest streak of {longest_streak:,} days</title>
  <defs>
    <linearGradient id="paper">
      <stop stop-color="#fff6ea"/>
      <stop offset=".54" stop-color="#f8d9e7"/>
      <stop offset="1" stop-color="#e9def8"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="418" height="128" rx="18" fill="url(#paper)" stroke="#c998b0" stroke-width="2"/>
  <rect x="8" y="8" width="404" height="114" rx="13" fill="none" stroke="#c998b0" stroke-linecap="round" stroke-dasharray="1 4"/>
  <path d="M140 43v62m140-62v62" fill="none" stroke="#c998b0"/>
  <g font-family="Segoe UI, Arial, sans-serif" text-anchor="middle">
    <text x="210" y="30" fill="#783858" font-size="12" font-weight="700" letter-spacing="1.5">PAST YEAR ON GITHUB</text>
    <g fill="#4b2c4e" font-size="29" font-weight="700">
      <text x="70" y="76">{total:,}</text>
      <text x="210" y="76">{active_days:,}</text>
      <text x="350" y="76">{longest_streak:,}</text>
    </g>
    <g fill="#783858" font-size="14" font-weight="600">
      <text x="70" y="101">Contributions</text>
      <text x="210" y="101">Active days</text>
      <text x="350" y="101">Longest streak</text>
    </g>
  </g>
</svg>''')


if __name__ == "__main__":
    main()
