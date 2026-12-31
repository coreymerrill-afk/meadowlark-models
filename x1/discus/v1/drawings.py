import math, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Rectangle, Circle, FancyArrowPatch, Wedge, Arc
from geom import *
from parts import parts, rot
OUT = os.path.dirname(os.path.abspath(__file__))
RIB_H = 50
WOOD = '#d9b77a'; WOOD2 = '#c49a5a'; RIBC = '#b58b4c'; COAT = '#4a4a4a'; GRASS = '#7fb069'; STEEL = '#8a8f98'

def P(ax, pts, fc, ec='#333', lw=0.8, **kw):
    ax.add_patch(MPoly(pts, closed=True, fc=fc, ec=ec, lw=lw, **kw))

def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=110, bbox_inches='tight'); plt.close(fig)

# ---------------- PLAN ----------------
fig, ax = plt.subplots(figsize=(13, 13))
byname = {p['name']: p for p in parts}
for side, nm in ((1, 'D1A'), (-1, 'D1B')):
    P(ax, byname[nm]['outline'], WOOD)
for k in range(8):
    P(ax, byname[f'D2-{k+1}']['outline'], '#e2c48f')
# rim
for k in range(8):
    P(ax, byname[f'M1-{k+1}']['outline'], 'white', ec='#555')
# shot insert ghost
for k in range(8):
    P(ax, byname[f'S1-{k+1}']['outline'], '#9ec5e8', ec='#2b6ca3', alpha=0.55, ls='--')
# toeboard
P(ax, byname['T1-1']['outline'], 'white', ec='#2b6ca3', lw=1.5)
# fold line
ax.plot([-R_OUT-60, R_OUT+60], [0, 0], color='red', lw=2, ls='-.')
ax.text(R_OUT+80, 0, 'FOLD LINE\n(piano hinge underneath)', color='red', va='center', fontsize=12, weight='bold')
# white lines NFHS 8 in on the diameter extended; drawn 750 long to also meet WA
for sgn in (1, -1):
    x0 = sgn * R_RIMO
    ax.add_patch(Rectangle((min(x0, sgn*(R_RIMO+750)), -25.4), 750, 50.8, fc='white', ec='black', lw=1))
    # NFHS 8 in portion marker
    ax.plot([sgn*(R_RIMO+203.2)]*2, [-40, 40], color='black', lw=0.8, ls=':')
ax.annotate('white line boards L1-L4\n2 in wide x 29.5 in (750 mm) long\n(NFHS needs 8 in; WA needs 0.75 m)', (R_RIMO+400, 30), (R_RIMO+150, 500), fontsize=11, arrowprops=dict(arrowstyle='->'))
# labels
labels = {'D1A': (0, 600), 'D1B': (0, -600)}
for nm, (x, y) in labels.items():
    ax.text(x, y, nm + '\ninner deck half', ha='center', va='center', fontsize=13, weight='bold')
for k in range(8):
    a = 45*k + 22.5
    x, y = pol((R_SPLIT+R_OUT)/2, a)
    ax.text(x, y, f'D2-{k+1}', ha='center', va='center', fontsize=10, weight='bold')
ax.text(900, 1290, 'rim', ha='center', va='center', fontsize=9)
ax.text(-760, 920, 'shot insert S1\n(drops in)', ha='center', va='center', fontsize=11, color='#1b4f80', weight='bold')
ax.text(0, R_S + 57, 'toeboard', ha='center', va='center', fontsize=10, color='#1b4f80')
# stake holes
for a in (30, 75, 105, 150, 210, 255, 285, 330):
    x, y = pol(1335, a)
    ax.add_patch(Circle((x, y), 12, fc='#333'))
ax.annotate('stake holes (8) in the apron', pol(1335, 30), (1500, -900), fontsize=11, arrowprops=dict(arrowstyle='->'))
# drain holes
for a in range(15, 360, 30):
    x, y = pol(1215, a)
    ax.add_patch(Circle((x, y), 6, fc='#1f4e79'))
ax.annotate('drain holes 12 mm (12), just inside the rim', pol(1215, 195), (-2350, -1000), fontsize=11, arrowprops=dict(arrowstyle='->'))
# sector direction
ax.annotate('', (0, 1750), (0, 1400), arrowprops=dict(arrowstyle='->', lw=2))
ax.text(20, 1700, 'throwing direction', fontsize=12)
# dims
ax.annotate('', (-1250, -1500), (1250, -1500), arrowprops=dict(arrowstyle='<->'))
ax.text(0, -1540, 'discus inside dia. 2500 mm (8 ft 2-1/2 in)', ha='center', va='top', fontsize=12)
ax.annotate('', (-R_S, -250), (R_S, -250), arrowprops=dict(arrowstyle='<->', color='#1b4f80'))
ax.text(0, -290, 'shot inside dia. 2133.6 mm (7 ft)', ha='center', va='top', fontsize=11, color='#1b4f80')
ax.annotate('', (-R_OUT, 1500), (R_OUT, 1500), arrowprops=dict(arrowstyle='<->'))
ax.text(0, 1520, 'outside dia. 2740 mm (107.9 in)', ha='center', fontsize=12)
ax.set_xlim(-2400, 2400); ax.set_ylim(-1700, 1850); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Plan view: segments, fold line, shot insert and toeboard', fontsize=17, weight='bold')
save(fig, 'plan-view.png')

# ---------------- CROSS SECTION ----------------
fig, ax = plt.subplots(figsize=(16, 7))
# draw radial section from centre (left) to outside (right), one side
def rect(x0, y0, x1, y1, fc, ec='#333', **kw):
    ax.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=fc, **kw))
# grass
rect(-100, -260, 1700, -RIB_H-18, GRASS, ec=GRASS)
ax.text(1500, -200, 'grass', fontsize=12)
# ground pads / levelers
for x in (300, 1000):
    rect(x-60, -RIB_H-18-40, x+60, -RIB_H-18, '#555')
    rect(x-15, -RIB_H-18, x+15, -RIB_H, STEEL)
ax.text(300, -150, 'leveling foot\n+ pad', ha='center', fontsize=10)
# ribs
for x0, x1 in ((560, 610), (1090, 1140)):
    rect(x0, -RIB_H, x1, 0, RIBC)
rect(1330, -RIB_H, 1360, 0, RIBC)
rect(-20, -RIB_H, 20, 0, RIBC)
# deck
rect(0, 0, R_SPLIT, T, WOOD)
rect(R_SPLIT+0.5, 0, R_OUT, T, '#e2c48f')
# coating
rect(0, T, R_D, T+1.0, COAT)
# rim
rect(R_D, T, R_RIMO, T+T, 'white')
ax.text((R_D+R_RIMO)/2, T+T+8, 'rim\nwhite', ha='center', fontsize=10)
# apron coating
rect(R_RIMO, T, R_OUT, T+1.0, COAT)
# shot insert ghost
rect(R_S, T+1, R_D-1, T+T, '#9ec5e8', alpha=0.7, ls='--')
ax.text((R_S+R_D)/2, T+T/2, 'shot insert\n(drop-in)', ha='center', va='center', fontsize=10, color='#1b4f80')
# drain hole
rect(1209, -RIB_H, 1221, T+1, '#cfe8ff'); rect(1209, 0, 1221, T+1, '#cfe8ff')
ax.text(1215, -RIB_H-22, 'drain', ha='center', va='top', fontsize=9, color='#1f4e79')
# dimensions
y_top = T + T
ax.annotate('', (1230, T+1), (1230, y_top), arrowprops=dict(arrowstyle='<->', color='red'))
ax.text(1235, T+8, '', fontsize=9)
ax.annotate('recess 18 mm\n(NFHS max 19; WA 14-26)', (1230, T+9), (900, 110), color='red', fontsize=11, arrowprops=dict(arrowstyle='->', color='red'))
ax.annotate('', (R_S, -20), (R_S, 60), arrowprops=dict(arrowstyle='-', color='#1b4f80', ls='--'))
for x, lab in ((0, 'centre'), (R_S, 'shot r 1067'), (R_SPLIT, 'split r 1150'), (R_D, 'r 1250'), (R_RIMO, 'r 1300'), (R_OUT, 'r 1370')):
    ax.plot([x, x], [-5, -12], color='black')
    ax.text(x, -RIB_H-62, lab, ha='center', va='top', fontsize=9, rotation=30)
ax.text(600, T/2, '18 mm marine ply deck', ha='center', va='center', fontsize=10)
ax.text(600, -RIB_H/2, 'ribs 50 mm tall (18 mm ply on edge)', ha='center', va='center', fontsize=10)
ax.text(100, T+4, 'polyaspartic + grit', fontsize=9)
ax.set_xlim(-100, 1750); ax.set_ylim(-300, 150); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Cross-section from the centre (left) to the outside edge (right)', fontsize=16, weight='bold')
save(fig, 'cross-section.png')

# ---------------- FOLD / HINGE (section, vertical scale exaggerated 2x) ----------------
fig, axs = plt.subplots(2, 1, figsize=(14, 11))
VS = 2.0
ax = axs[0]
R_ = lambda x0, y0, x1, y1, fc, **kw: ax.add_patch(Rectangle((x0, y0*VS), x1-x0, (y1-y0)*VS, fc=fc, ec='#333', lw=0.8, **kw))
R_(-420, 0, -1, T, WOOD); R_(1, 0, 420, T, WOOD)
R_(-420, T, -1, T+1.5, COAT); R_(1, T, 420, T+1.5, COAT)
R_(-70, -RIB_H, -1, 0, RIBC); R_(1, -RIB_H, 70, 0, RIBC)
R_(-150, -RIB_H-5, -1, -RIB_H, STEEL); R_(1, -RIB_H-5, 150, -RIB_H, STEEL)
ax.add_patch(Circle((0, (-RIB_H-2.5)*VS), 7, fc='#222'))
R_(-60, -32, 60, -20, '#d4af37')
R_(-240, -RIB_H-20, -155, -RIB_H-6, '#444'); R_(155, -RIB_H-20, 240, -RIB_H-6, '#444')
ax.annotate('2 mm fold gap; both halves flush', (0, (T+1)*VS), (40, 75), color='red', fontsize=12, arrowprops=dict(arrowstyle='->', color='red'))
ax.annotate('brass alignment dowels, 4 pairs, in the fold-edge ribs', (55, -26*VS), (120, -60), fontsize=11, arrowprops=dict(arrowstyle='->'))
ax.annotate('continuous stainless piano hinge, screwed under both fold-edge ribs', (0, (-RIB_H-7)*VS), (-400, -150), fontsize=11, arrowprops=dict(arrowstyle='->'))
ax.annotate('draw latches (4), underneath', (-200, (-RIB_H-13)*VS), (-410, -105), fontsize=11, arrowprops=dict(arrowstyle='->'))
ax.text(-250, T*VS/2, 'deck 18 mm', ha='center', va='center', fontsize=10)
ax.text(250, T*VS/2, 'deck 18 mm', ha='center', va='center', fontsize=10)
ax.text(-45, -RIB_H*VS/2, 'fold rib', ha='right', va='center', fontsize=9)
ax.set_xlim(-440, 440); ax.set_ylim(-175, 95); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('OPEN: hinge, dowels and latches keep the seam flush (thickness drawn 2x)', fontsize=14, weight='bold')

ax = axs[1]
R_ = lambda x0, y0, x1, y1, fc, **kw: ax.add_patch(Rectangle((x0, y0*VS), x1-x0, (y1-y0)*VS, fc=fc, ec='#333', lw=0.8, **kw))
H = 2*RIB_H + 2*T
R_(0, 0, 1370, T, WOOD)
R_(0, T, 1370, T+RIB_H, RIBC)
R_(0, T+RIB_H, 1370, T+2*RIB_H, RIBC)
R_(0, T+2*RIB_H, 1370, H, WOOD)
ax.add_patch(Circle((-8, (T+RIB_H)*VS), 8, fc=STEEL, ec='#333'))
ax.text(685, T*VS/2, 'front deck - coated face outside', ha='center', va='center', fontsize=11)
ax.text(685, (T+RIB_H/2)*VS, 'ribs of front half', ha='center', va='center', fontsize=11)
ax.text(685, (T+RIB_H+RIB_H/2)*VS, 'ribs of back half', ha='center', va='center', fontsize=11)
ax.text(685, (T+2*RIB_H+T/2)*VS, 'back deck - coated face outside', ha='center', va='center', fontsize=11)
ax.text(-30, (T+RIB_H)*VS, 'hinge', ha='right', va='center', fontsize=11)
ax.annotate('', (1420, 0), (1420, H*VS), arrowprops=dict(arrowstyle='<->'))
ax.text(1440, H*VS/2, 'about 136 mm\nfolded', va='center', fontsize=11)
ax.text(685, -30, 'Strap a 6 mm foam or carpet pad over each coated face for transport.', ha='center', fontsize=11)
ax.set_xlim(-200, 1700); ax.set_ylim(-55, H*VS+30); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('FOLDED: ribs inside, coated faces outside, so pad them (thickness drawn 2x)', fontsize=14, weight='bold')
save(fig, 'fold-hinge-detail.png')

# ---------------- SHOT INSERT + TOEBOARD ----------------
fig, axs = plt.subplots(2, 1, figsize=(12, 17))
ax = axs[0]
for k in range(8):
    P(ax, byname[f'S1-{k+1}']['outline'], '#9ec5e8', ec='#2b6ca3')
    a = 45*k+22.5
    x, y = pol((R_S+R_D)/2, a)
    ax.text(x, y, f'S1-{k+1}', ha='center', va='center', fontsize=10, weight='bold')
ax.add_patch(Circle((0, 0), R_D, fill=False, ec='black', lw=2))
ax.add_patch(Circle((0, 0), R_S, fill=False, ec='#1b4f80', lw=2))
P(ax, byname['T1-1']['outline'], 'white', ec='black', lw=1.5)
ax.plot([-R_D-40, R_D+40], [0, 0], color='red', ls='-.', lw=1.5)
ax.text(0, R_S+57, 'toeboard', ha='center', va='center', fontsize=11)
ax.text(0, -300, 'shot circle\n2133.6 mm', ha='center', fontsize=12, color='#1b4f80')
ax.text(-1550, -1500, 'Insert = 8 curved pieces, 18 mm marine ply,\ncoated top and inner edge white.\nEach piece is held by 2 countersunk bolts\ninto threaded inserts in the deck.\nFront half pieces: S1-1..S1-4. Back: S1-5..S1-8.', fontsize=11)
ax.set_xlim(-1600, 1600); ax.set_ylim(-1650, 1450); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Shot put drop-in insert and toeboard', fontsize=14, weight='bold')

ax = axs[1]
R_ = lambda x0, y0, x1, y1, fc, **kw: ax.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=fc, ec='#333', **kw))
# horizontal axis: distance from centre; centre to left
R_(300, 0, 1370, T, WOOD)
R_(300, T, R_S, T+1, COAT)
R_(R_S, T+1, R_D-1, T+T, '#9ec5e8')
R_(R_D, T, R_RIMO, T+T, 'white')
R_(R_RIMO, T, 1370, T+1, COAT)
R_(R_S, 2*T, R_S+114.3, 2*T+101.6, 'white', lw=1.5)
for yy in range(1, 6):
    ax.plot([R_S, R_S+114.3], [2*T + yy*101.6/6]*2, color='#999', lw=0.6)
ax.annotate('', (R_S-50, T+1), (R_S-50, 2*T+101.6), arrowprops=dict(arrowstyle='<->', color='red'))
ax.text(R_S-65, T+60, '102 mm (4 in)\nabove the shot\nsurface', ha='right', va='center', color='red', fontsize=11)
ax.annotate('', (R_S, 2*T+118), (R_S+114.3, 2*T+118), arrowprops=dict(arrowstyle='<->'))
ax.text(R_S+57, 2*T+124, '114 mm wide', ha='center', fontsize=10)
ax.text(650, T+22, 'throwing surface', ha='center', fontsize=10)
ax.text((R_S+R_D)/2, T+T/2, 'insert', ha='center', va='center', fontsize=9)
ax.text((R_D+R_RIMO)/2, 2*T+8, 'rim', ha='center', fontsize=9)
ax.annotate('toeboard: 6 layers of 18 mm ply,\nlaminated and planed to 102 mm high.\nInside arc length 4 ft (NFHS).\nHeld by 3 bolts from underneath.', (R_S+114, 2*T+50), (560, 190), fontsize=11, arrowprops=dict(arrowstyle='->'))
ax.text(835, -25, 'section at the front, shot put set-up (centre of ring is to the left)', ha='center', fontsize=11)
ax.set_xlim(250, 1400); ax.set_ylim(-45, 260); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('Toeboard section', fontsize=14, weight='bold')
save(fig, 'shot-insert-toeboard.png')

# ---------------- GRASS SETUP ----------------
fig, ax = plt.subplots(figsize=(14, 7))
rect_ = lambda x0, y0, x1, y1, fc, **kw: ax.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=fc, **kw))
rect_(-1700, -300, 1700, -90, GRASS, ec=GRASS)
for sgn in (-1, 1):
    x0, x1 = sorted((sgn*0, sgn*R_OUT))
    rect_(x0, 0, x1, T, WOOD)
    for (a, b) in ((R_D, R_RIMO),):
        xa, xb = sorted((sgn*a, sgn*b)); rect_(xa, T, xb, 2*T, 'white')
    # ribs
    for rr in (585, 1115, 1345):
        xa, xb = sorted((sgn*rr-25, sgn*rr+25)); rect_(xa, -RIB_H, xb, 0, RIBC)
    # levelers
    for rr in (585, 1115):
        xa = sgn*rr
        rect_(xa-15, -RIB_H-22, xa+15, -RIB_H, STEEL)
        rect_(xa-75, -RIB_H-40, xa+75, -RIB_H-22, '#555')
    # stake
    xa = sgn*1335
    ax.add_patch(MPoly([(xa-6, T), (xa+6, T), (xa+6+sgn*60, -280), (xa-6+sgn*60, -280)], closed=True, fc='#777', ec='#333'))
ax.plot([-1, 1], [0, 2*T], color='red')
ax.text(0, 2*T+25, 'fold seam', ha='center', color='red', fontsize=10)
ax.text(0, -200, 'grass: mow short, scrape high spots', ha='center', fontsize=11)
ax.text(-1115, -70, 'levelers', ha='center', fontsize=9)
ax.text(1335, 70, 'stake angled\noutward', ha='center', fontsize=10)
ax.annotate('', (-1700, 120), (-1400, 120), arrowprops=dict(arrowstyle='->', color='blue'))
ax.text(-1690, 135, 'drainage: 12 holes through deck, water runs out between ribs', color='blue', fontsize=10)
ax.set_xlim(-1750, 1750); ax.set_ylim(-310, 200); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('On grass: leveling feet on pads, angled stakes, drain holes', fontsize=15, weight='bold')
save(fig, 'grass-setup.png')
print('drawings ok')
