import csv, json

def load(path):
    rows = {}
    lines = open(path, 'r', encoding='utf8').read().splitlines()
    hdr = lines[1].split(',')
    for ln in lines[2:]:
        p = ln.split(',')
        if not p[0].strip().isdigit():
            continue
        y = int(p[0])
        vals = {}
        for name, v in zip(hdr[1:], p[1:]):
            vals[name] = None if v.strip() == '***' else float(v)
        rows[y] = vals
    return hdr, rows

hc, cur = load('../../data/nasa_raw/gistemp_LOTI_monthly.csv')
hw, old = load('../../data/nasa_raw/gistemp_LOTI_monthly_wayback_20200614161802.csv')
MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
print('cols current:', hc)
print('cols wayback :', hw)
print('current years', min(cur), max(cur), len(cur), '| wayback years', min(old), max(old), len(old))

# (a) J-D vs mean of 12 monthly cells
exact = 0; dev = {}
bad = []
for y, v in sorted(cur.items()):
    m = [v[k] for k in MON]
    if any(x is None for x in m) or v.get('J-D') is None:
        continue
    mean = sum(m)/12
    d = round(abs(mean - v['J-D']), 6)
    if d <= 0.005:
        exact += 1
    elif d <= 0.0101:
        dev[y] = (round(mean,4), v['J-D'], round(d,4))
    else:
        bad.append((y, mean, v['J-D']))
print('\n[A] complete-year J-D == mean(12): exact(<=0.005):', exact, '| within 0.01 but not exact:', len(dev), '| >0.01:', len(bad))
print('  deviations:', json.dumps(dev))
print('  bad:', bad)
# years skipped
sk = [y for y,v in cur.items() if v.get('J-D') is None or any(v[k] is None for k in MON)]
print('  incomplete years skipped:', sk)
# seasonal check
for season, ref in [('DJF',['Dec','Jan','Feb']),('MAM',['Mar','Apr','May']),('JJA',['Jun','Jul','Aug']),('SON',['Sep','Oct','Nov']),('D-N',None)]:
    pass

# (b) diff between snapshots
changed = 0; total = 0; mx = 0; up = 0; down = 0; signed = 0.0; maxcell = None
diff = {}
for y in sorted(set(cur) & set(old)):
    for k in MON:
        a = old[y][k]; b = cur[y][k]
        if a is None or b is None:
            continue
        total += 1
        if abs(b - a) > 1e-9:
            changed += 1
            signed += (b - a)
            if b > a: up += 1
            else: down += 1
            if abs(b-a) > mx:
                mx = abs(b-a); maxcell = (y, k, a, b)
            diff.setdefault(y, []).append(round(b-a, 3))
print('\n[B] overlap cells:', total, '| changed:', changed, '| up:', up, '| down:', down,
      '| mean signed:', round(signed/changed, 5), '| max abs:', mx, maxcell)
# decade breakdown
dec = {}
for y, ds in diff.items():
    dec.setdefault(y//10*10, []).extend(ds)
print('  1880s:', len(dec.get(1880,[])), 'cells changed, all down?', all(x<0 for x in dec.get(1880,[])))
print('  changed cells per decade:', {k: len(v) for k,v in sorted(dec.items())})

# (c) trend 1880-2019 on J-D
def trend(rows, y0=1880, y1=2019, field='J-D'):
    xs = []; ys = []
    for y in range(y0, y1+1):
        v = rows.get(y, {}).get(field)
        if v is None:
            continue
        xs.append(y); ys.append(v)
    n = len(xs)
    mx_ = sum(xs)/n; my = sum(ys)/n
    sxx = sum((x-mx_)**2 for x in xs)
    sxy = sum((x-mx_)*(y-my) for x, y in zip(xs, ys))
    return sxy/sxx, n, xs[0], xs[-1]

tc = trend(cur); to = trend(old)
print('\n[C] trend 1880-2019 (degC/decade): current %.5f (n=%d, %d-%d) | wayback %.5f (n=%d, %d-%d)' % (tc[0]*10, tc[1], tc[2], tc[3], to[0]*10, to[1], to[2], to[3]))
print('  delta per decade:', round((tc[0]-to[0])*10, 5))
# also 1880-2019 using monthly mean recomputed
def trend_months(rows, y0=1880, y1=2019):
    xs=[];ys=[]
    for y in range(y0,y1+1):
        v=rows.get(y)
        if not v: continue
        m=[v[k] for k in MON]
        if any(x is None for x in m): continue
        if v['J-D'] is None: continue
        xs.append(y); ys.append(v['J-D'])
    n=len(xs); mx_=sum(xs)/n; my=sum(ys)/n
    sxx=sum((x-mx_)**2 for x in xs); sxy=sum((x-mx_)*(yy-my) for x,yy in zip(xs,ys))
    return sxy/sxx
print('  recomputed-from-monthly trend current %.5f old %.5f' % (trend_months(cur)*10, trend_months(old)*10))
