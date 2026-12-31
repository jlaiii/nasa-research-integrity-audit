"""Fetch NASA-affiliated works (ROR 027ka1x80) from OpenAlex, resumable, cursor pagination.
Saves: openalex_sample.jsonl (one work per line), openalex_fetch_log.json (provenance)."""
import requests, json, time, sys, os
ROR="027ka1x80"; MAIL="dossier-audit@example.org"
SEL="id,doi,title,display_name,publication_year,type,ids,authorships,primary_location,locations,is_retracted,is_paratext"
SAMPLE="openalex_sample.jsonl"; LOG="openalex_fetch_log.json"
seen=set()
if os.path.exists(SAMPLE):
    for l in open(SAMPLE):
        try: seen.add(json.loads(l)["id"])
        except Exception: pass
params={"filter":f"institutions.ror:{ROR}","per_page":200,"mailto":MAIL,"select":SEL,
        "cursor":"*","sort":"cited_by_count:desc"}
if os.path.exists(LOG):
    params["cursor"]=json.load(open(LOG)).get("next_cursor","*")
pages=0; n=0; log={"ror":ROR,"filter":f"institutions.ror:{ROR}","per_page":200,"sort":"cited_by_count:desc"}
t0=time.time()
with open(SAMPLE,"a") as f:
    while params["cursor"] and pages<15 and time.time()-t0<420:
        r=None
        for attempt in range(6):
            try:
                r=requests.get("https://api.openalex.org/works",params=params,timeout=60)
            except Exception as e:
                print("net err",e,flush=True); time.sleep(10); continue
            if r.status_code==200: break
            print("status",r.status_code,"attempt",attempt,flush=True); time.sleep(20)
        if r is None or r.status_code!=200:
            log["stopped"]=f"last status {getattr(r,'status_code',None)}"; break
        d=r.json(); res=d["results"]
        if pages==0: log["meta_count"]=d["meta"]["count"]
        for w in res:
            if w["id"] in seen: continue
            seen.add(w["id"]); f.write(json.dumps(w)+"\n"); f.flush(); n+=1
        pages+=1
        log.update({"pages_this_run":pages,"works_total":len(seen),"next_cursor":d["meta"].get("next_cursor"),
                    "last_run_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())})
        json.dump(log,open(LOG,"w"),indent=1)
        print(f"page {pages} new {n} total {len(seen)} next={'yes' if log['next_cursor'] else 'none'}",flush=True)
        if not res: break
        params["cursor"]=log["next_cursor"]
        time.sleep(2.0)
print("DONE new",n,"total",len(seen))
