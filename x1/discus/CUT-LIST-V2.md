# v2.1 cut list and nesting

82 parts on 8 sheets: sheets 1-5 are 1/2 in (12 mm) exterior ply, sheets 6-8 are 3/4 in (18 mm) exterior ply. Checked with shapely: all parts inside the sheet with a 12 mm margin and at least 6 mm apart. See `v2-nest-check.txt`.

| Part | Qty | Description |
|---|---:|---|
| Q1-IN .. Q6-IN | 6 | inner deck sector, 60 degrees, radius to 1150 |
| Q1-OUT .. Q6-OUT | 6 | outer deck ring piece, radius 1150 to 1370 |
| Q*-E1, Q*-E2 | 12 | radial edge ribs |
| Q*-A1 .. A5 | 30 | arc ribs |
| P1 .. P6 | 6 | splice plates under the inner/outer split |
| M1 .. M6 | 6 | discus rim, 18 mm |
| S1 .. S6 | 6 | shot insert, 18 mm |
| T1 .. T6 | 6 | toeboard layers, 18 mm |
| L1 .. L4 | 4 | white line boards |

DXFs: `dxf-v2/v2-nest-sheet-1.dxf` .. `dxf-v2/v2-nest-sheet-8.dxf`.

The inner deck sectors are interleaved. Curved parts are stacked closer than their bounding boxes. All 12 mm parts are on 12 mm sheets.
