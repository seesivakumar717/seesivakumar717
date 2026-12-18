"""Draw light and dark 31-day contribution charts from a GitHub calendar."""
from datetime import date, timedelta
from pathlib import Path
import json
import math
import sys


def render(days, dark):
    bg, fg, grid, edge = (('#1B111E', '#F8BBD0', '#58314D', '#F8BBD0') if dark
                         else ('#FFF7FB', '#75224D', '#EBC8DB', '#AF2467'))
    total = sum(value for _, value in days)
    peak = max(value for _, value in days)
    active = sum(value > 0 for _, value in days)
    tick = max(1, math.ceil(peak / 4))
    start, end = days[0][0], days[-1][0]
    points = [(56+26*i, 214-132*n/(4*tick)) for i, (_, n) in enumerate(days)]
    line = ' '.join(f'{x},{y:.2f}' for x, y in points)
    s = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 264" width="880" height="264" role="img" aria-labelledby="title">
<title id="title">{total} GitHub contributions over {active} active days from {start} to {end}</title>
<defs>
  <linearGradient id="blush" x1="0" x2="0" y1="0" y2="1">
    <stop stop-color="#FF69B4" stop-opacity=".6"/>
    <stop offset="1" stop-color="#EF93C4" stop-opacity=".08"/>
  </linearGradient>
</defs>
<style>
 text {{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;fill:{fg}}}
 @media (prefers-reduced-motion:no-preference) {{
    .line {{animation:draw 1.5s ease-out}}
    @keyframes draw {{from {{stroke-dashoffset:1500}} to {{stroke-dashoffset:0}}}}
 }}
</style>
<rect x="1" y="1" width="878" height="262" rx="18" fill="{bg}" stroke="#EF93C4" stroke-width="1.5"/>
<text x="30" y="45" font-size="25" font-weight="700">{total} {'contribution' if total==1 else 'contributions'}</text>
<text x="849" y="44" text-anchor="end" font-size="19">{active} active {'day' if active==1 else 'days'} in the last 31 days</text>''']
    for i in range(5):
        y = 214-i*33
        s.append(f'<path d="M56 {y}H836" stroke="{grid}" stroke-dasharray="4 4"/><text x="39" y="{y+6}" text-anchor="end" font-size="16">{i*tick}</text>')
    s.append(f'<polygon points="56,214 {line} 836,214" fill="url(#blush)"/>')
    s.append(f'<polyline points="{line}" stroke="#FF69B4" stroke-linejoin="round" stroke-linecap="round" stroke-width="4" fill="none" class="line" stroke-dasharray="1500 1500"/>')
    for i, ((x,y),(dt,value)) in enumerate(zip(points, days)):
        s.append(f'<circle cx="{x}" cy="{y:.2f}" r="{4.6 if value else 2.5}" fill="{edge if value else "#EF93C4"}"><title>{dt} · {value}</title></circle>')
        if i%5==0:
            s.append(f'<text x="{x}" y="245" text-anchor="middle" font-size="16">{dt:%b} {dt.day}</text>')
    s.append('</svg>')
    return '\n'.join(s)+'\n'


def main():
    entries=json.load(sys.stdin)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    days=sorted((date.fromisoformat(r['date']),int(r['contributionCount'])) for w in entries for r in w['contributionDays'])[-31:]
    if len(days)!=31 or any(dt != days[0][0]+timedelta(days=i) or n<0 for i,(dt,n) in enumerate(days)):
        raise ValueError('Incomplete contribution calendar')
    out=Path('dist')
    out.mkdir(exist_ok=True)
    for dark in [True,False]:
        (out/('activity-dark.svg' if dark else 'activity.svg')).write_text(render(days,dark),encoding='utf-8')


if __name__=='__main__':
    main()
