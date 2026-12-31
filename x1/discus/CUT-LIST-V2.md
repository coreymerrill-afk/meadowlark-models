# v2.2 cut list and nesting

130 parts on 10 sheets: sheets 1-7 are 1/2 in (12 mm) exterior ply, sheets 8-10 are 3/4 in (18 mm) exterior ply. Checked with shapely: all parts inside the sheet with a 12 mm margin and at least 6 mm apart. See v2-nest-check.txt.

The sheet count went **up from 8 to 10**. The arc ribs are now 50 mm wide strips, and each section also has four intermediate radial ribs and four added arc ribs. Sheet 7 holds only three straight ribs that did not fit in the gaps on sheets 5 and 6.

| Part | Qty | Description |
|---|---:|---|
| Q1-IN .. Q6-IN | 6 | inner deck sector, 60 degrees, radius to 1150 |
| Q1-OUT .. Q6-OUT | 6 | outer deck ring piece, radius 1150 to 1370 |
| Q*-E1, Q*-E2 | 12 | radial edge ribs, 50 mm tall, half-lap notches on the top edge |
| Q*-R1 .. R4 | 24 | intermediate radial ribs, 50 mm tall, at 12, 24, 36 and 48 degrees |
| Q*-A1 .. A9 | 54 | arc ribs, 50 mm wide curved strips, stood on edge so they are 50 mm tall. Centres at radii 330, 390, 550, 690, 770, 880, 990, 1060 and 1210 mm |
| P1 .. P6 | 6 | splice plates under the inner/outer split |
| M1 .. M6 | 6 | discus rim, 18 mm |
| S1 .. S6 | 6 | shot insert, 18 mm |
| T1 .. T6 | 6 | toeboard layers, 18 mm |
| L1 .. L4 | 4 | white line boards |

DXFs: dxf-v2/v2-nest-sheet-1.dxf through dxf-v2/v2-nest-sheet-10.dxf.

## Rib check against the cross-section

The cross-section shows arc ribs **50 mm tall** and **12 mm thick**, standing on edge. Each arc rib is cut as a curved strip **50 mm wide** in the sheet plane. Stood on edge, that 50 mm becomes the height and the 12 mm sheet thickness becomes the rib thickness.

Checked on the source geometry for all 54 arc ribs: the radial width is 50 mm away from notches and lightening slots. All 36 straight ribs (12 edge ribs and 24 intermediate radial ribs) are 50 mm tall. Every DXF outline area matches its source part.

Half-laps: slot width is **measured stock + 0.1 mm**, drawn at 12.1 mm for nominal 12 mm ply. Depth is 25 mm. Arc-rib notches open on the inner curved edge, which is installed downward. Radial-rib notches open on the top edge, against the deck. Lightening slots are cut where the gap between notches is long enough, matching the edge ribs.
