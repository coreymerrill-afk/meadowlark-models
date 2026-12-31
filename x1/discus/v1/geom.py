import math
# All mm. Angles in degrees, 0 = +x (right), CCW; throwing direction = +y (front).
T = 18.0            # nominal 3/4 marine ply (actual ~17.7-18.3)
R_D = 1250.0        # discus inside radius
R_S = 2133.6/2      # shot inside radius (NFHS 7 ft)
R_RIMO = 1300.0     # discus rim outside radius (rim radial width 50)
R_OUT = 1370.0      # platform outside radius (apron 70)
R_SPLIT = 1150.0    # inner disk / outer ring split
FOLD_GAP = 2.0      # total gap at fold line (1.0 each side)
SEG_GAP = 1.0

def pol(r, a):
    a = math.radians(a); return (r*math.cos(a), r*math.sin(a))

def sector(r0, r1, a0, a1, n=24):
    """Polygon for annular sector; r0=0 gives a pie slice."""
    pts = []
    if r0 <= 0:
        pts.append((0.0, 0.0))
    else:
        for i in range(n+1):
            pts.append(pol(r0, a0 + (a1-a0)*i/n))
        pts.reverse()
    for i in range(n+1):
        pts.append(pol(r1, a0 + (a1-a0)*i/n))
    return pts

def halfplane_clip(pts, side):
    """Keep y>=FOLD_GAP/2 (side=+1, front) or y<=-FOLD_GAP/2 (side=-1, back)."""
    lim = FOLD_GAP/2
    def inside(p): return p[1] >= lim if side > 0 else p[1] <= -lim
    def inter(p, q):
        t = ((lim if side > 0 else -lim) - p[1]) / (q[1]-p[1])
        return (p[0] + t*(q[0]-p[0]), lim if side > 0 else -lim)
    out = []
    for i in range(len(pts)):
        p, q = pts[i], pts[(i+1) % len(pts)]
        if inside(p): out.append(p)
        if inside(p) != inside(q): out.append(inter(p, q))
    return out

def area(pts):
    return abs(sum(pts[i][0]*pts[(i+1)%len(pts)][1] - pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts))))/2

def bbox(pts):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)
