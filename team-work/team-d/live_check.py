import requests, json, os, time, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
cdx=json.load(open('cdx_raw.json'))
live=json.load(open('live_raw.json')) if os.path.exists('live_raw.json') else {}
for i,rec in enumerate(cdx):
    u=rec['url']
    if u in live and live[u].get('status')==200: continue
    if 'ntrs.nasa.gov' in u:
        live[u]={'status':'BLOCKED','error':'host unreachable from this container (curl exit 28/000 timeout); per task instruction not retried live'}
        print(i,u,'BLOCKED',flush=True); json.dump(live,open('live_raw.json','w'),indent=1); continue
    try:
        r=requests.get(u,headers=UA,timeout=(6,25),allow_redirects=True)
        chain=[[h.status_code,h.headers.get('Location')] for h in r.history]
        live[u]={'status':r.status_code,'final':r.url,'chain':chain,'len':len(r.text)}
        fn='snapshots/live_%02d.html'%i
        open(fn,'w').write(r.text); live[u]['file']=fn
    except Exception as e:
        live[u]={'status':'ERR','error':type(e).__name__+': '+str(e)[:150]}
    print(i,u,live[u].get('status'),live[u].get('final'),live[u].get('chain'),live[u].get('error',''),flush=True)
    json.dump(live,open('live_raw.json','w'),indent=1)
