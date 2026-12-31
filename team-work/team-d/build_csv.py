import json, csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
cdx=json.load(open('cdx_raw.json')); live=json.load(open('live_raw.json'))
CLS={
 "https://data.nasa.gov/dataset/nasa-shuttle-radar-topography-mission-united-states-1-arc-second":("NO ISSUE FOUND","Live 200; archived 200 (2026-06-08). Content identical except 'Modified' date bump (2026-06-01 -> 2026-12-21) and resource UUID; IDAS->ADS office rename. Update, not removal."),
 "https://data.nasa.gov/dataset/1-100-000-scale-Digital-Line-Graphs-DLG-from-the-U/u6ay-ycgm":("MIGRATION","Live 404; archived 200 on 2024-10-25, 404 by 2025-04-30. Successor dataset exists at /dataset/1-100000-scale-digital-line-graphs-dlg-from-the-u-s-geological-survey (CKAN metadata_modified 2025-04-01), i.e. Socrata->CKAN slug change, no redirect emitted for old slug."),
 "https://data.nasa.gov/dataset/2000-Pilot-Environmental-Sustainability-Index-ESI-/jrh2-c33b":("MIGRATION","Live 404; archived 200 (2025-02-19), 404 by 2025-05-02. Same-era datasets with ESI title live under new CKAN slugs (e.g. 2001/2002/2005-...-esi); 2000 variant not returned by CKAN search API at time of check."),
 "https://data.nasa.gov/dataset/15-Minute-Stream-Flow-Data-USGS-FIFE-/e7ip-zg6c":("MIGRATION","Live 404; archived 200 (2025-01-17); successor https://data.nasa.gov/dataset/15-minute-stream-flow-data-usgs-fife-9e4b4 live 200 (CKAN package_show, 8 resources)."),
 "https://data.nasa.gov/":("UPDATE","Live 200; captures 2011-08-20..2021-10-07 in CDX window returned (2000-row cap, so latest NOT exhaustive). Portal home live and describing CKAN catalogue."),
 "https://pds.nasa.gov/":("UPDATE","Live 200; 750 x 200 captures; archived 2023-11-23 vs live text similarity 0.779 - announcements rolled forward, site redesign 'PDS Beta Website 2.0 - October 2026', site editor changed."),
 "https://pds-geosciences.wustl.edu/":("NO ISSUE FOUND","Live 200; latest capture 2026-12-08; similarity 0.973 - only maintenance-window notice and release calendar changed."),
 "https://pds-imaging.jpl.nasa.gov/":("UPDATE","Live 200; archived 2024-11-24 vs live similarity 0.769. Adds decommission notice for Image Atlas 3 (Aug 20, 2026), notes redirects of old links, plus government-shutdown notice for USGS-hosted domains."),
 "https://ntrs.nasa.gov/citations/19760012056":("UNRESOLVED","Live host unreachable from this container; CDX shows 7 captures 2021-03-04..2026-12-23, 6x200 + 1x308. Record is archived and last capture is 200, but live status could not be verified."),
 "https://ntrs.nasa.gov/citations/20150002092":("UNRESOLVED","Live host unreachable; zero exact-URL captures in CDX (wayback 'available' API not consulted for this URL). Cannot distinguish never-crawled from absent."),
 "https://ntrs.nasa.gov/":("UNRESOLVED","Live host unreachable; CDX window 2002-11-20..2022-01-17 with 1109x200, 112x503 in capped sample. Home page clearly migrated 2021 (captures/%0B malformed URLs from 2021 cite new /citations/ scheme)."),
 "https://earthobservatory.nasa.gov/global-maps":("MIGRATION","Live 301 -> https://science.nasa.gov/earth/earth-observatory/global-maps/. 2020 archived page vs live successor: 10 of 10 named map variables still present; per-map URLs now /global-maps/<slug>/. URL moved, content preserved."),
 "https://earthobservatory.nasa.gov/global-maps/MY1DMM_CHLORA/MOD_LSTAD_M":("MIGRATION + REDIRECT DEFECT","Live 301 -> Earth Observatory index (NOT to the equivalent new page). Equivalent pages exist and are live: .../global-maps/chlorophyll/ (200) and .../global-maps/land-surface-temperature-anomaly/ (200). Old deep links lose their target specificity."),
 "https://science.nasa.gov/earth/earth-observatory/global-maps/":("NO ISSUE FOUND","Live 200; first capture 2025-12-02, latest 2026-12-04, 118x200; 29 in-page links to per-variable maps verified present."),
 "https://earthdata.nasa.gov/":("MIGRATION","Live 302 -> https://www.earthdata.nasa.gov/. Last exact-URL capture 2018-02-24; 1593x200 in capped window. Host-level move to www subdomain."),
 "https://earthdata.nasa.gov/earth-observation-data/near-real-time/download-nrt-data/modis-nrt":("MIGRATION + CONTENT CHANGE","Live 200 after 2 hops (302 -> /earth-observation-data/... then 301 -> /data/instruments/viirs/near-real-time-data/nrt-global-flood-products). Legacy MODIS NRT page now resolves to a VIIRS global flood product page - destination is not content-equivalent."),
 "https://sedac.ciesin.columbia.edu/":("UNRESOLVED","Live fetch ConnectTimeout from this host; CDX window 2000-12-04..2020-04-14 (888x200). SEDAC managed by CIESIN 1998-2025; data moved to Harvard Dataverse CIESIN subcollection (CSDE news 2025-10-16). Archive coverage stops 2020, live state unverified here."),
}
rows=[]
for i,rec in enumerate(cdx,1):
    u=rec['url']; l=live.get(u,{}); cls,note=CLS.get(u,("UNRESOLVED",""))
    rows.append({"n":i,"url":u,"domain":rec['domain'],"why_chosen":rec['why'],
      "cdx_first_capture":rec.get('first_ts',''),"cdx_latest_capture":rec.get('last_ts',''),
      "capture_count_in_window":rec.get('rows',0),"window_capped_at_2000":"yes" if rec.get('truncated') else "no",
      "http_status_counts":json.dumps(rec.get('statuses',{})),"distinct_digests_in_window":rec.get('distinct_digests',''),
      "live_status":l.get('status',''),"live_final_url":l.get('final',''),
      "live_redirect_chain":json.dumps(l.get('chain',[])),"classification":cls,"notes":note})
extra=[
 {"n":17,"url":"https://data.nasa.gov/dataset/1-100000-scale-digital-line-graphs-dlg-from-the-u-s-geological-survey","domain":"data.nasa.gov","why_chosen":"successor check for row 2 (via CKAN package_search)","cdx_first_capture":"","cdx_latest_capture":"","capture_count_in_window":"","window_capped_at_2000":"","http_status_counts":"","distinct_digests_in_window":"","live_status":"200 (CKAN package_search metadata_modified 2025-04-01)","live_final_url":"","live_redirect_chain":"","classification":"MIGRATION","notes":"Confirms the 404 slug's dataset still published under new slug."},
 {"n":18,"url":"https://data.nasa.gov/dataset/15-minute-stream-flow-data-usgs-fife-9e4b4","domain":"data.nasa.gov","why_chosen":"successor check for row 4","cdx_first_capture":"","cdx_latest_capture":"","capture_count_in_window":"","window_capped_at_2000":"","http_status_counts":"","distinct_digests_in_window":"","live_status":"200","live_final_url":"","live_redirect_chain":"","classification":"MIGRATION","notes":"8 resources; metadata_modified 2026-12-28."},
 {"n":19,"url":"https://science.nasa.gov/earth/earth-observatory/global-maps/chlorophyll/","domain":"science.nasa.gov","why_chosen":"equivalent target check for row 13","cdx_first_capture":"20251210003728","cdx_latest_capture":"20261217053948","capture_count_in_window":25,"window_capped_at_2000":"no","http_status_counts":"{\"200\":16,\"-\":4,\"301\":5}","distinct_digests_in_window":"","live_status":"200","live_final_url":"","live_redirect_chain":"","classification":"NO ISSUE FOUND","notes":"Content-equivalent page for the retired eos deep link exists."},
]
rows+=extra
with open('wayback_sample.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows),"rows")
from collections import Counter
print(Counter(r['classification'] for r in rows))
print(Counter(r['live_status'] for r in rows))
