import math, json
import ezdxf
from shapely.geometry import Polygon
from shapely import affinity
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from parts import parts
from geom import bbox, area

SW, SH = 1220.0, 2440.0
MARGIN = 12.0
GAP = 10.0

def orientations(poly):
    outs = []
    for k in range(0, 360):
        q = affinity.rotate(poly, k, origin=(0, 0))
        x0, y0, x1, y1 = q.bounds
        q = affinity.translate(q, -x0, -y0)
        outs.append((k, q))
    # keep unique bbox dims
    seen = set(); res = []
    for k, q in outs:
        x0, y0, x1, y1 = q.bounds
        key = (round(x1, 0), round(y1, 0))
        if key in seen: continue
        seen.add(key); res.append((k, q))
    return res

def nest(items):
    sheets = []  # list of dict(placed=[(name, poly)], occupied=Polygon)
    # sort by area desc
    items = sorted(items, key=lambda it: -it[1].area)
    for name, poly in items:
        placed_ok = False
        orients = orientations(poly)
        for sh in sheets:
            if try_place(sh, name, orients):
                placed_ok = True; break
        if not placed_ok:
            sh = dict(placed=[], occ=Polygon())
            sheets.append(sh)
            if not try_place(sh, name, orients):
                raise RuntimeError('cannot place ' + name)
    return sheets

def try_place(sh, name, orients):
    best = None
    step = 10.0
    occ_buf = sh['occ'].buffer(GAP, join_style=2) if not sh['occ'].is_empty else None
    for k, q in orients:
        x0, y0, x1, y1 = q.bounds
        w, h = x1-x0, y1-y0
        if w > SW-2*MARGIN or h > SH-2*MARGIN: continue
        y = MARGIN
        while y + h <= SH - MARGIN + 1e-6:
            x = MARGIN
            while x + w <= SW - MARGIN + 1e-6:
                cand = affinity.translate(q, x, y)
                if occ_buf is None or not cand.intersects(occ_buf):
                    score = (y + h, x)
                    if best is None or score < best[0]:
                        best = (score, cand, k)
                    break
                x += step
            if best is not None and best[0][0] <= y + h + 1e-6:
                break
            y += step
    if best is None:
        return False
    cand = best[1]
    sh['placed'].append((name, cand, best[2]))
    sh['occ'] = sh['occ'].union(cand) if not sh['occ'].is_empty else cand
    return True

if __name__ == '__main__':
    items = [(p['name'], Polygon(p['outline']).buffer(0)) for p in parts]
    sheets = nest(items)
    print('sheets', len(sheets))
    for i, sh in enumerate(sheets):
        used = sum(p.area for _, p, _ in sh['placed'])/1e6
        print(i+1, len(sh['placed']), '%.2f m2' % used, [n for n, _, _ in sh['placed']])
