import sys,os
B0=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(B0+'kit.py').read())
for f in sys.argv[1:]:
    for n,l in enumerate(open(B0+f+'.py')):
        try: exec(l)
        except Exception as e: print(f,n+1,l[:30],repr(e)[:120])
d=B0+'out/';os.makedirs(d,exist_ok=True)
import json;NM={y['i']:y['name'] for y in json.load(open(B0+'todo.json'))}
for i,a in AR.items(): open(d+f'{i}.svg','w').write(build(i,a))
I=sorted(AR)
for q in range(0,len(I),30): open(d+f'{sys.argv[1]}_{q//30}.html','w').write('<meta charset=utf-8><body style="margin:3px;background:#fff;display:grid;grid-template-columns:repeat(6,1fr);gap:3px;font:9px system-ui">'+''.join(f'<div><img src="{i}.svg" style="width:100%;display:block">{i} {NM.get(i,"??")}</div>' for i in I[q:q+30]))
print(len(I),[i for i in I if i not in NM])
