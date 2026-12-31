"""Supplementary sample: Crossref works whose affiliation metadata mentions NASA.
Serial requests, 1.5s spacing, cursor pagination. Saves crossref_sample.jsonl."""
import requests, json, time
out=open("crossref_sample.jsonl","w"); n=0; cursor="*"; pages=0
while cursor and pages<12:
    p={"query.affiliation":"NASA","rows":100,"cursor":cursor,
       "mailto":"dossier-audit@example.org","select":"DOI,title,author,container-title,issued,type,subtitle,publisher,relation,update-to,updated-by"}
    r=requests.get("https://api.crossref.org/works",params=p,timeout=60,
                   headers={"User-Agent":"dossier-audit/1.0 (mailto:dossier-audit@example.org)"})
    if r.status_code!=200: print("status",r.status_code); time.sleep(10); continue
    m=r.json()["message"]; items=m["items"]
    for it in items:
        out.write(json.dumps({"doi":it.get("DOI"),"title":(it.get("title") or [""])[0],
            "container":(it.get("container-title") or [""])[0],"year":(it.get("issued",{}).get("date-parts") or [[None]])[0][0],
            "type":it.get("type"),"authors":[ (a.get("given","")+" "+a.get("family","")).strip() for a in it.get("author",[])],
            "update_to":it.get("update-to"),"updated_by":it.get("updated-by")})+"\n")
        n+=1
    pages+=1; cursor=m.get("next-cursor"); print("page",pages,"total",n,"of",m.get("total-results"),flush=True)
    time.sleep(1.5)
out.close(); print("DONE",n)
