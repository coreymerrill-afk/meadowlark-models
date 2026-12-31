import math, json, os
import ezdxf
from shapely.geometry import Polygon
from shapely import affinity
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly
from parts import parts

SW, SH = 2440.0, 1220.0   # sheet laid landscape
MARGIN = 12.0
GAP = 6.0
OUT = os.path.dirname(os.path.abspath(__file__))

def flattest(poly):
    best = None
    for k in range(0, 360):
        q = affinity.rotate(poly, k, origin='centroid')
        x0, y0, x1, y1 = q.bounds
        w, h = x1-x0, y1-y0
        if w < h:
            q = affinity.rotate(q, 90, origin='centroid'); w, h = h, w
        x0, y0, _, _ = q.bounds
        q = affinity.translate(q, -x0, -y0)
        if best is None or h < best[1] - 0.01:
            best = (w, h, q)
    return best

items = []
for p in parts:
    poly = Polygon(p['outline']).buffer(0)
    w, h, q = flattest(poly)
    items.append(dict(name=p['name'], label=p['label'], group=p['group'], w=w, h=h, poly=q))

# deterministic shelf packing: tallest first, left to right, new shelf when row is full, new sheet when full
items.sort(key=lambda it: (-round(it['h'], 1), -round(it['w'], 1), it['name']))
sheets = []
def new_sheet():
    sheets.append(dict(placed=[], x=MARGIN, y=MARGIN, shelf_h=0))
new_sheet()
for it in items:
    placed = False
    for attempt in range(2):
        for sh in sheets:
            # try current shelf
            if sh['x'] + it['w'] <= SW - MARGIN and sh['y'] + it['h'] <= SH - MARGIN:
                pos = (sh['x'], sh['y'])
                sh['x'] += it['w'] + GAP
                sh['shelf_h'] = max(sh['shelf_h'], it['h'])
                sh['placed'].append((it, pos)); placed = True; break
            # try next shelf
            ny = sh['y'] + sh['shelf_h'] + GAP
            if sh['shelf_h'] > 0 and MARGIN + it['w'] <= SW - MARGIN and ny + it['h'] <= SH - MARGIN:
                sh['y'] = ny; sh['x'] = MARGIN; sh['shelf_h'] = 0
                pos = (sh['x'], sh['y'])
                sh['x'] += it['w'] + GAP
                sh['shelf_h'] = it['h']
                sh['placed'].append((it, pos)); placed = True; break
        if placed: break
        new_sheet()
    if not placed:
        raise SystemExit('could not place ' + it['name'])

# verify
report = []
ok = True
for i, sh in enumerate(sheets):
    polys = []
    for it, (x, y) in sh['placed']:
        q = affinity.translate(it['poly'], x, y)
        x0, y0, x1, y1 = q.bounds
        inside = x0 >= MARGIN-0.01 and y0 >= MARGIN-0.01 and x1 <= SW-MARGIN+0.01 and y1 <= SH-MARGIN+0.01
        if not inside: ok = False; report.append(f'sheet {i+1} {it["name"]} OUT OF BOUNDS')
        polys.append((it['name'], q))
    for a in range(len(polys)):
        for b in range(a+1, len(polys)):
            d = polys[a][1].distance(polys[b][1])
            if polys[a][1].intersects(polys[b][1]) or d < GAP - 0.05:
                ok = False; report.append(f'sheet {i+1} {polys[a][0]} / {polys[b][0]} spacing {d:.2f}')
    used = sum(q.area for _, q in polys)/1e6
    report.append(f'sheet {i+1}: {len(polys)} parts, {used:.2f} m2 ({used/(SW*SH/1e6)*100:.0f}%), ' + ', '.join(n for n, _ in polys))
report.append('ALL CHECKS PASS' if ok else 'CHECK FAILURES')
report.append(f'sheets: {len(sheets)}')

colors = dict(top='#d9b77a', rib='#b58b4c', rim='#f4f4f4', insert='#e8e8e8', toe='#ffffff', line='#ffffff', splice='#c9a36a')
os.makedirs(os.path.join(OUT, 'dxf'), exist_ok=True)
for i, sh in enumerate(sheets):
    doc = ezdxf.new('R2010'); doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    doc.layers.add('SHEET', color=8); doc.layers.add('CUT', color=1); doc.layers.add('LABEL', color=5)
    msp.add_lwpolyline([(0,0),(SW,0),(SW,SH),(0,SH)], close=True, dxfattribs={'layer':'SHEET'})
    fig, ax = plt.subplots(figsize=(16, 8.4))
    ax.add_patch(plt.Rectangle((0,0), SW, SH, fill=False, lw=2, ec='black'))
    for it, (x, y) in sh['placed']:
        q = affinity.translate(it['poly'], x, y)
        pts = list(q.exterior.coords)
        msp.add_lwpolyline(pts, close=True, dxfattribs={'layer':'CUT'})
        c = q.representative_point()
        msp.add_text(it['name'], height=28, dxfattribs={'layer':'LABEL'}).set_placement((c.x-20, c.y-10))
        ax.add_patch(MPoly(pts, closed=True, fc=colors.get(it['group'], '#ddd'), ec='#333', lw=0.8))
        fs = 11 if it['h'] > 120 else 7
        ax.text(c.x, c.y, it['name'], ha='center', va='center', fontsize=fs, weight='bold')
    ax.set_xlim(-40, SW+40); ax.set_ylim(-80, SH+80); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(f'Sheet {i+1} of {len(sheets)}  -  3/4 in (18 mm) marine plywood, 1220 x 2440 mm  -  red = laser through-cut', fontsize=15)
    fig.savefig(os.path.join(OUT, f'nest-sheet-{i+1}.png'), dpi=110, bbox_inches='tight')
    plt.close(fig)
    doc.saveas(os.path.join(OUT, 'dxf', f'discus-nest-sheet-{i+1}.dxf'))

# per-part DXFs (one file per part, useful for re-cuts)
os.makedirs(os.path.join(OUT, 'dxf', 'parts'), exist_ok=True)
for p in parts:
    doc = ezdxf.new('R2010'); doc.units = ezdxf.units.MM
    doc.modelspace().add_lwpolyline(p['outline'], close=True)
    doc.saveas(os.path.join(OUT, 'dxf', 'parts', p['name'] + '.dxf'))

open(os.path.join(OUT, 'nest-check.txt'), 'w').write('\n'.join(report) + '\n')
print('\n'.join(report))
