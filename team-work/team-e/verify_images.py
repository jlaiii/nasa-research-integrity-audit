import csv, json, os, math
from PIL import Image

TH = '../../data/nasa_raw/thumbs'
rows = list(csv.DictReader(open('../../analysis/image-analysis/image_hashes.csv')))
meta = {r['nasa_id']: r for r in rows}
ids = [r['nasa_id'] for r in rows]
files = os.listdir(TH)
print('records in metadata:', len(rows), 'thumb files:', len(files))

ah16 = {}
hist = {}
dark = []
missing = []
for i in ids:
    p = os.path.join(TH, i + '.jpg')
    if not os.path.exists(p):
        cand = [f for f in files if f.startswith(i + '.')]
        if cand:
            p = os.path.join(TH, cand[0])
        else:
            missing.append(i)
            continue
    im = Image.open(p).convert('RGB')
    g = im.convert('L').resize((16, 16), Image.BILINEAR)
    px = list(g.getdata())
    mean = sum(px) / len(px)
    var = sum((v - mean) ** 2 for v in px) / len(px)
    if var < 9:
        dark.append(i)
    bits = 0
    for k, v in enumerate(px):
        if v > mean:
            bits |= (1 << k)
    ah16[i] = bits
    small = im.resize((32, 24)).getdata()
    hs = []
    for ch in range(3):
        h = [0] * 16
        for p_ in small:
            h[p_[ch] >> 4] += 1
        s = sum(h)
        hs.append([x / s for x in h])
    vec = hs[0] + hs[1] + hs[2]
    nrm = math.sqrt(sum(x * x for x in vec))
    hist[i] = [x / nrm for x in vec]

print('hashed', len(ah16), 'missing', missing, 'low-info(var<9) frames:', len(dark))
json.dump({'dark': dark}, open('img_lowinfo.json', 'w'))

keys = sorted(ah16)
N = len(keys)
print('pairs', N * (N - 1) // 2)
pairs = []
for i in range(N):
    ka = keys[i]; ba = ah16[ka]; ha = hist[ka]
    for j in range(i + 1, N):
        kb = keys[j]
        d = (ba ^ ah16[kb]).bit_count()
        if d <= 40:
            hb = hist[kb]
            sim = sum(x * y for x, y in zip(ha, hb))
            pairs.append((d, sim, ka, kb))

out = []
for d, sim, ka, kb in pairs:
    out.append({'id_a': ka, 'id_b': kb, 'ahash16_hamming': d, 'hist_cos': round(sim, 4),
                'title_a': meta[ka]['title'], 'title_b': meta[kb]['title'],
                'center_a': meta[ka]['center'], 'center_b': meta[kb]['center'],
                'date_a': meta[ka]['date_created'][:10], 'date_b': meta[kb]['date_created'][:10],
                'same_title': meta[ka]['title'].strip().lower() == meta[kb]['title'].strip().lower()})
out.sort(key=lambda r: (r['ahash16_hamming'], -r['hist_cos']))
json.dump(out, open('img_pairs_ah16.json', 'w'), indent=1)
print('\nTop 40 by ahash16 distance (total <=40: %d):' % len(out))
for r in out[:40]:
    print('%3d %.3f | %-14s %-14s | %-40s || %s' % (r['ahash16_hamming'], r['hist_cos'], r['id_a'][:14], r['id_b'][:14], r['title_a'][:40], r['title_b'][:40]))
for th in (8, 16, 24, 32, 40):
    print('hamming <=%d: %d pairs' % (th, sum(1 for r in out if r['ahash16_hamming'] <= th)))
print('hist_cos >=0.999 pairs:', sum(1 for r in out if r['hist_cos'] >= 0.999))
print('hist_cos >=0.99 pairs:', sum(1 for r in out if r['hist_cos'] >= 0.99))
