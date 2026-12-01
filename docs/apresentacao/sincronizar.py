"""Alinha cenas e gera SRT usando os tempos da transcrição da narração."""
from pathlib import Path
import json,re,unicodedata,textwrap
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'storage/apresentacao'
scenes=json.loads((ROOT/'docs/apresentacao/cenas.json').read_text(encoding='utf-8'))
raw=json.loads((OUT/'palavras.json').read_text(encoding='utf-8'))
words=[w for w in raw['words'] if w.get('type','word')=='word']
def norm(s):return re.sub(r'\W+','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
tokens=[norm(w['text']) for w in words]
starts=[];cursor=0
for s in scenes:
    needle=[norm(w) for w in s['text'].split()[:6]]
    found=next((i for i in range(cursor,len(words)-len(needle)) if tokens[i:i+len(needle)]==needle),None)
    if found is None:raise ValueError('Não encontrou o início da cena: '+s['title'])
    starts.append(max(0,float(words[found]['start'])-.12));cursor=found+len(needle)
starts[0]=0;end=305.76
durations=[b-a for a,b in zip(starts,starts[1:]+[end])]
(OUT/'tempos.json').write_text(json.dumps(durations),encoding='utf-8')
def stamp(t):
    ms=round(t*1000);h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
subs=[];group=[]
for w in words:
    group.append(w)
    if len(' '.join(x['text'] for x in group))>=72 or w['text'].endswith(('.', '?', '!')):
        subs.append(group);group=[]
if group:subs.append(group)
blocks=[]
for i,g in enumerate(subs):
    text='\n'.join(textwrap.wrap(' '.join(x['text'] for x in g),width=44))
    blocks.append(f'{i+1}\n{stamp(g[0]["start"])} --> {stamp(g[-1]["end"])}\n{text}\n')
(OUT/'CidadeColaborativa-apresentacao.srt').write_text('\n'.join(blocks),encoding='utf-8')
for s,t,d in zip(scenes,starts,durations):print(f'{t:.2f}s +{d:.2f}s: {s["title"]}')
