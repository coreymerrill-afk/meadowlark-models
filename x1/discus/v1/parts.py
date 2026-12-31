import math
from geom import *

def rot(pts, ang):
    a = math.radians(ang); c, s_ = math.cos(a), math.sin(a)
    return [(x*c - y*s_, x*s_ + y*c) for x, y in pts]

def norm(pts):
    x0, y0, _, _ = bbox(pts)
    return [(x-x0, y-y0) for x, y in pts]

def rect(w, h):
    return [(0,0),(w,0),(w,h),(0,h)]

def arc_strip(r0, r1, a0, a1, n=24):
    return sector(r0, r1, a0, a1, n)

def mirror_y(pts):
    return [(x, -y) for x, y in pts]

parts = []  # list of dicts

def add(name, outline, label, group, holes=None, note=''):
    parts.append(dict(name=name, outline=outline, label=label, group=group, holes=holes or [], note=note))

# ---------- TOP SKIN (18 mm marine) ----------
for side, nm, half in ((1, 'D1A', 'front half'), (-1, 'D1B', 'back half')):
    o = halfplane_clip(sector(0, R_SPLIT, 0, 360, 180), side)
    add(nm, o, f'{nm} inner deck, {half}', 'top')
for k in range(8):
    a0 = 45*k + 0.03; a1 = 45*(k+1) - 0.03
    o = sector(R_SPLIT + 0.5, R_OUT, a0, a1, 20)
    half = 'front' if 45*k < 180 else 'back'
    add(f'D2-{k+1}', o, f'D2-{k+1} outer deck ({half})', 'top')

# ---------- RIBS (18 mm marine, 50 mm tall) ----------
RIB_H = 50.0
# fold-edge ribs: straight, along the fold chord of each half, length = chord at R_OUT minus ends
chord_half = math.sqrt(R_OUT**2 - (FOLD_GAP/2)**2)
for nm in ('R1A', 'R1B'):
    for j in (1, 2):
        add(f'{nm}{j}', rect(chord_half - 16, RIB_H), f'{nm}{j} fold-edge rib', 'rib')
# concentric ribs: arcs at r 560..610 and 1090..1140 (under the split), in 45-degree pieces
for ring, (r0, r1) in (('R2', (560, 610)), ('R3', (1090, 1140))):
    for k in range(8):
        o = arc_strip(r0, r1, 45*k + 1.5, 45*(k+1) - 1.5, 12)
        add(f'{ring}-{k+1}', o, f'{ring}-{k+1} ring rib', 'rib')
# radial ribs at 22.5 + 45k, from r 610 to 1090 and from 1140 to 1330
for k in range(8):
    add(f'R4-{k+1}', rect(480, RIB_H), f'R4-{k+1} radial rib inner', 'rib')
    add(f'R5-{k+1}', rect(190, RIB_H), f'R5-{k+1} radial rib outer', 'rib')
# short ribs near centre: 4 pieces
for k in range(4):
    add(f'R6-{k+1}', rect(440, RIB_H), f'R6-{k+1} centre rib', 'rib')

# ---------- RIM (18 mm) ----------
for k in range(8):
    o = arc_strip(R_D, R_RIMO, 45*k + 0.05, 45*(k+1) - 0.05, 16)
    add(f'M1-{k+1}', o, f'M1-{k+1} discus rim', 'rim')

# ---------- SHOT INSERT (18 mm) ----------
for k in range(8):
    a0 = 45*k + 0.05; a1 = 45*(k+1) - 0.05
    if k in (0, 3, 4, 7):
        # pieces touching the fold line: trim at fold gap
        side = 1 if k in (0, 3) else -1
        o = halfplane_clip(arc_strip(R_S, R_D - 1.0, 45*k, 45*(k+1), 16), side)
    else:
        o = arc_strip(R_S, R_D - 1.0, a0, a1, 16)
    add(f'S1-{k+1}', o, f'S1-{k+1} shot insert', 'insert')

# ---------- TOEBOARD: 6 laminations, arc length 4 ft on inside ----------
arc_len = 4*304.8
half_ang = math.degrees((arc_len/2) / R_S)
for k in range(6):
    o = arc_strip(R_S, R_S + 114.3, 90 - half_ang, 90 + half_ang, 24)
    add(f'T1-{k+1}', o, f'T1-{k+1} toeboard layer', 'toe')

# ---------- WHITE LINE BOARDS (NFHS 2x8 in; WA needs >=750 long -> make 750) ----------
for k in range(4):
    add(f'L{k+1}', rect(750, 50.8), f'L{k+1} white line board', 'line')

# ---------- SPLICE PLATES under radial seams and split seam ----------
for k in range(8):
    add(f'P1-{k+1}', rect(220, 90), f'P1-{k+1} splice plate', 'splice')

if __name__ == '__main__':
    tot = {}
    for p in parts:
        tot[p['group']] = tot.get(p['group'], 0) + area(p['outline'])/1e6
    for g, a in tot.items(): print(g, '%.2f m2' % a)
    print('parts', len(parts), 'total %.2f m2' % sum(tot.values()))
