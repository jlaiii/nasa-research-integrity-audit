import requests, json, time, sys, os

DOIS = sys.argv[1:]
out = {}
path = 'cr_records.json'
if os.path.exists(path):
    out = json.load(open(path))
s = requests.Session()
s.headers['User-Agent'] = 'NASA-audit-verify/1.0 (mailto:verify@example.org)'
for doi in DOIS:
    if doi in out:
        continue
    for attempt in range(3):
        r = s.get('https://api.crossref.org/works/' + doi, timeout=40)
        if r.status_code == 200:
            out[doi] = r.json()['message']
            print('OK', doi, '|', (out[doi].get('title') or [''])[0][:80])
            break
        else:
            print('HTTP', r.status_code, doi)
            time.sleep(3)
    time.sleep(1.5)
json.dump(out, open(path, 'w'))
