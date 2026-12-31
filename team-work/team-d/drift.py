import requests, json, os, re, time, difflib, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
def textof(h):
    h=re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>',' ',h)
    h=re.sub(r'(?s)<[^>]+>',' ',h)
    return re.sub(r'\s+',' ',html.unescape(h)).strip()
JOBS=[
 ("data_srtm","https://data.nasa.gov/dataset/nasa-shuttle-radar-topography-mission-united-states-1-arc-second","20260608055220",0),
 ("pds_home","https://pds.nasa.gov/","20231123084707",5),
 ("pds_geo","https://pds-geosciences.wustl.edu/","20261208153907",6),
 ("pds_imaging","https://pds-imaging.jpl.nasa.gov/","20241124202518",7),
 ("eos_globalmaps_old","https://earthobservatory.nasa.gov/global-maps","20261202072137",11),
 ("eos_combo_old","https://earthobservatory.nasa.gov/global-maps/MY1DMM_CHLORA/MOD_LSTAD_M","20250526033942",12),
 ("sci_globalmaps","https://science.nasa.gov/earth/earth-observatory/global-maps/","20261204065949",13),
 ("data_dlg_old","https://data.nasa.gov/dataset/1-100-000-scale-Digital-Line-Graphs-DLG-from-the-U/u6ay-ycgm","20241025035101",1),
]
res={}
for name,u,ts,liveidx in JOBS:
    try:
        r=requests.get("https://web.archive.org/web/%sid_/%s"%(ts,u),headers=UA,timeout=(10,60))
        a=textof(r.text)
        open("snapshots/arch_%s.txt"%name,"w").write(a[:200000])
        lf="snapshots/live_%02d.html"%liveidx
        l=""
        if os.path.exists(lf):
            l=textof(open(lf).read()); open("snapshots/live_%s.txt"%name,"w").write(l[:200000])
        ratio=difflib.SequenceMatcher(None,a[:60000],l[:60000],autojunk=False).quick_ratio() if l else None
        res[name]={"url":u,"archive_ts":ts,"arch_len":len(a),"live_len":len(l),"ratio":round(ratio,3) if ratio else None,
                   "arch_status":r.status_code,"head":a[:300]}
    except Exception as e:
        res[name]={"url":u,"error":type(e).__name__+": "+str(e)[:120]}
    print(name,res[name].get('arch_status'),res[name].get('arch_len'),res[name].get('live_len'),res[name].get('ratio'),res[name].get('error',''),flush=True)
    time.sleep(2)
json.dump(res,open('drift_raw.json','w'),indent=1)
