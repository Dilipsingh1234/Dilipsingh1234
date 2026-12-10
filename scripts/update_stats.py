"""Generate a local SVG from GitHub's API; no third-party stats server."""
import os, json, urllib.request, datetime, html, collections
from pathlib import Path
user = os.environ['PROFILE_USER']
token = os.environ['GH_TOKEN']
def request(url, payload=None):
    req = urllib.request.Request(url, data=json.dumps(payload).encode() if payload else None, headers={'Authorization':f'Bearer {token}','Accept':'application/vnd.github+json','Content-Type':'application/json','User-Agent':'profile-readme'})
    with urllib.request.urlopen(req, timeout=30) as response: return json.load(response)
query = '''query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'''
r = request('https://api.github.com/graphql', {'query':query,'variables':{'login':user}})
if r.get('errors'): raise RuntimeError(r['errors'])
cal = r['data']['user']['contributionsCollection']['contributionCalendar']
days = sorted((d for w in cal['weeks'] for d in w['contributionDays']), key=lambda d:d['date'])
longest = current = 0
for d in days:
    current = current+1 if d['contributionCount'] else 0
    longest = max(longest,current)
# A zero-count final day does not end an ongoing streak until the day ends.
if days and not days[-1]['contributionCount']:
    current=0
    for d in reversed(days[:-1]):
        if not d['contributionCount']: break
        current+=1
repos=[]; page=1
while True:
    batch=request(f'https://api.github.com/users/{user}/repos?per_page=100&page={page}&type=owner')
    repos.extend(r for r in batch if not r['fork'] and not r['private'])
    if len(batch)<100: break
    page+=1
langs=collections.Counter()
for repo in repos: langs.update(request(repo['languages_url']))
parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 280" role="img" aria-label="GitHub activity and public repository language statistics">','<rect width="900" height="280" rx="16" fill="#101827"/>','<g font-family="Arial,sans-serif" fill="#e2e8f0">']
def label(x,y,s,size=18,color='#e2e8f0'):
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{html.escape(str(s))}</text>')
label(30,36,'CONTRIBUTION ACTIVITY',15,'#67e8f9')
for x,n,v in [(30,'Contributions',cal['totalContributions']),(325,'Current streak (days)',current),(620,'Longest streak (days)',longest)]:
    label(x,80,v,34); label(x,105,n,15,'#94a3b8')
label(30,145,'TOP LANGUAGES · PUBLIC NON-FORK REPOSITORIES',15,'#67e8f9')
total=sum(langs.values()); colors=['#38bdf8','#a78bfa','#34d399','#fbbf24','#f472b6']; x=30
for i,(name,value) in enumerate(langs.most_common(5)):
    width=840*value/total
    parts.append(f'<rect x="{x:.2f}" y="160" width="{width:.2f}" height="12" fill="{colors[i]}"/>'); x+=width
    label(30+(i%3)*285,200+(i//3)*25,f'{name}: {100*value/total:.1f}%',15,colors[i])
label(30,260,f'Updated {datetime.datetime.now(datetime.timezone.utc).date()} UTC · calendar period shown by GitHub',12,'#94a3b8')
parts.append('</g></svg>')
Path('assets/stats.svg').write_text('\n'.join(parts),encoding='utf-8')
