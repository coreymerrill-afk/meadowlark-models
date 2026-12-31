# Cut list and X1 nesting

Material: 3/4 in (18 mm) marine plywood, 1220 x 2440 mm sheets. All cuts are laser through-cuts. Bolt holes for hardware are drilled at assembly, except the stake and drain holes, which can be laser-cut.

| Part | Qty | Description | Size (bounding box) |
|---|---:|---|---|
| D1A, D1B | 2 | inner deck half-disk, radius 1150, trimmed at the fold line | 2300 x 1149 |
| D2-1 .. D2-8 | 8 | outer deck ring segment, radius 1150 to 1370, 45 degrees | 1047 x 311 |
| R1A1, R1A2, R1B1, R1B2 | 4 | fold-edge rib, 50 mm tall | 1354 x 50 |
| R2-1 .. R2-8 | 8 | ring rib, radius 560 to 610 | 437 x 89 |
| R3-1 .. R3-8 | 8 | ring rib, radius 1090 to 1140 | 817 x 126 |
| R4-1 .. R4-8 | 8 | radial rib, inner | 480 x 50 |
| R5-1 .. R5-8 | 8 | radial rib, outer | 190 x 50 |
| R6-1 .. R6-4 | 4 | centre rib | 440 x 50 |
| M1-1 .. M1-8 | 8 | discus rim, radius 1250 to 1300 | 993 x 149 |
| S1-1 .. S1-8 | 8 | shot insert, radius 1066.8 to 1249 | 955 x 267 |
| T1-1 .. T1-6 | 6 | toeboard layer | 1278 x 284 |
| L1 .. L4 | 4 | white line board, 51 x 750 | 750 x 51 |
| P1-1 .. P1-8 | 8 | splice plate, 220 x 90 | 220 x 90 |

**84 parts on 7 sheets.** The layout is a simple shelf layout, checked with shapely: every part is inside the sheet with a 12 mm margin, and parts are at least 6 mm apart. See `nest-check.txt`.

The two inner half-disks each take most of a sheet. The layout is not packed for best yield; sheets 4 to 7 have spare room.

Files:
- `dxf/discus-nest-sheet-1.dxf` .. `dxf/discus-nest-sheet-7.dxf` (sheet outline on layer SHEET, cuts on CUT, labels on LABEL)
- `dxf/parts/*.dxf` (one file per part)
- `nest-sheet-1.png` .. `nest-sheet-7.png`

![Sheet 1](nest-sheet-1.png)
![Sheet 3](nest-sheet-3.png)
