import json,time,requests
hits=json.load(open("crossref_sample_duplicate_hits.json"))["hits"]
dois=[]
for h in hits:
    for k in ("doi_a","doi_b"):
        if h[k] and h[k] not in dois: dois.append(h[k])
out={}
H={"User-Agent":"dossier-audit/1.0 (mailto:dossier-audit@example.org)"}
for d in dois:
    try:
        r=requests.get("https://api.crossref.org/works/"+d,headers=H,timeout=40)
        m=r.json()["message"] if r.status_code==200 else {}
    except Exception as e:
        m={"error":str(e)}
    out[d]={"status":r.status_code if 'r' in dir() else None,
            "title":(m.get("title") or [""])[0],"volume":m.get("volume"),"issue":m.get("issue"),
            "page":m.get("page"),"year":(m.get("issued",{}).get("date-parts") or [[None]])[0],
            "container":(m.get("container-title") or [""])[0],"type":m.get("type"),
            "authors":[ (a.get("given","")+" "+a.get("family","")).strip() for a in m.get("author",[])],
            "relation":m.get("relation"),"update_to":m.get("update-to"),"updated_by":m.get("updated-by"),
            "abstract_present":bool(m.get("abstract"))}
    print(d,out[d]["volume"],out[d]["issue"],out[d]["page"],out[d]["year"],out[d]["title"][:60],flush=True)
    time.sleep(1.5)
json.dump(out,open("hit_crossref_metadata.json","w"),indent=1)
