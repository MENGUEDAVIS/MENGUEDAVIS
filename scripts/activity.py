"""Render only aggregate profile activity; never publish repository names or commit text."""
import json,os,urllib.request
from pathlib import Path
from html import escape
from datetime import datetime,timezone
root=Path(__file__).resolve().parents[1]
query='{ user(login: "MENGUEDAVIS") { contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } } } } }'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=30) as r:data=json.load(r)
if data.get('errors'):raise RuntimeError('GitHub contribution query failed')
cal=data['data']['user']['contributionsCollection']['contributionCalendar']
weeks=cal['weeks'][-40:]
for theme in ['light','dark']:
 bg,fg,muted,empty=('#F7FAFD','#142F46','#567084','#E4EDF4') if theme=='light' else ('#0D1C2A','#F3F8FC','#A2B9CA','#253D50')
 body=f'<rect x="1" y="1" width="998" height="268" rx="24" fill="{bg}"/><g font-family="Arial, Helvetica, sans-serif" fill="{fg}"><text x="36" y="45" font-size="16" font-weight="700">A YEAR OF BUILDING</text><text x="36" y="90" font-size="30" font-weight="700">{cal["totalContributions"]:,} GitHub contributions</text>'
 for x,w in enumerate(weeks):
  for y,d in enumerate(w['contributionDays']):
   n=d['contributionCount'];c=empty if n==0 else ['#B8DEF6','#72BCF1','#2677B9','#145084'][min(3,(n-1)//5)]
   body+=f'<rect x="{36+x*23}" y="{115+y*15}" width="19" height="11" rx="3" fill="{c}"><title>{d["date"]}: {n} contributions</title></rect>'
 body+=f'<text x="36" y="244" font-size="13" fill="{muted}">Profile contributions, as reported by GitHub · refreshed {datetime.now(timezone.utc):%Y-%m-%d} · calendar: latest 40 weeks</text></g>'
 (root/'assets'/f'activity-{theme}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="270" viewBox="0 0 1000 270">{body}</svg>')
