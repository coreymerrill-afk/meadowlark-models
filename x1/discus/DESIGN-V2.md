# Discus / shot put ring v2: six lighter sections

Prepared 2026-12-31. Nothing bought, nobody contacted. v1 is kept in `../v1/`.

## Defaults for Corey (change any of these in the morning)

| Choice | Default | Alternative |
|---|---|---|
| Plywood | **Exterior-grade ply** (1/2 in deck and ribs, 3/4 in rim, insert and toeboard) | Marine ply upgrade, about **+$910** (estimate) |
| Use | **Practice use.** Check with officials before any sanctioned meet | Sanctioned meet: confirm toeboard length and portable-ring acceptance |
| Toeboard | **NFHS**: 4 ft along the inside surface, 4 in high, 4-1/2 in wide | WA: 1.21 m chord (longer) |
| Transport | **Six sections stacked in the truck bed**, coated faces padded with a moving blanket or foam between them | none needed |

## Why six sections, not four quarters

A quarter of the 2740 mm ring has a 1370 mm (53.9 in) radius. The narrowest rectangle a quarter fits in is 1370 x 1370 mm (53.9 x 53.9 in), so a quarter **cannot lie flat between the wheel wells** (about 50 in). Shrinking the ring is not allowed because the discus circle is 2500 mm inside.

A 60-degree section fits in **1370 x 1186 mm (53.9 x 46.7 in)**. Six sections is the fewest equal pieces that fit flat in a 96 x 50 in bed. Five sections (72 degrees) are 51.3 in wide, still too wide.

Each section is also one piece across its width that fits on a 1220 mm sheet when split into an inner sector (radius to 1150) and an outer ring piece.

![Plan](v2-plan-view.png)

## Design

- **Deck:** 1/2 in (12 mm) exterior plywood.
- **Ribs:** 12 mm ply on edge, 50 mm tall. v2.2 cuts the arc ribs as 50 mm wide curved strips. Arc-rib centres are at radii 330, 390, 550, 690, 770, 880, 990, 1060 and 1210 mm, so the largest centre spacing is 160 mm. Each section has edge ribs plus four intermediate radial ribs at 12, 24, 36 and 48 degrees. Ribs meet with half-lap notches. Long ribs have lightening slots.
- **Stiffness check:** 1/2 in ply deck, 1.5 kN point load, plate on a rib grid. Modelled as a simply supported square panel (conservative, since glued ribs act more like fixed edges). With E about 6 GPa: spacing 200 mm gives 0.73 mm deflection, 220 mm gives about 0.9 mm, 250 mm gives 1.15 mm. The old 220 mm spacing gave a dynamic estimate of 1.33 mm. v2.2 reduces the largest arc-rib spacing to 160 mm. 3/8 in ply would need about 150 mm spacing, so it was not used.
- **Rim and recess:** 3/4 in (18 mm) rim on top of the deck gives the 18 mm recess. NFHS max 19 mm; WA 14 to 26 mm. Same rules as v1, see `../v1/CONCEPT.md`.
- **Shot insert:** 6 pieces of 3/4 in ply, one per section, split on the section joints (v1 had 8). Bolted down with countersunk bolts.
- **Toeboard:** 6 layers of 3/4 in ply, NFHS size, bolted on for shot only.
- **Joints:** v2.1 uses under-deck aluminium splice ledges, vertical dowel pairs and cam bolts. No hinges. See SEAMS.md.
- **Finish:** same polyaspartic + grit system as v1, every face and edge sealed. See TEST-PANEL.md.
- **Grass:** leveling feet (2 per section, 12 total) on pads, 6 stake holes, drain holes, as v1.

![Joint](v2-joint-detail.png)

![Cross-section](v2-cross-section.png)

![Shot insert](v2-shot-insert.png)

## Truck bed

Stack footprint 1370 x 1186 mm (53.9 x 46.7 in), inside 96 x 50 in. Six sections at about 62 mm each plus 6 mm pads is about 400 mm (15.8 in) tall. Shot insert pieces and toeboard ride on top or beside the stack.

![Truck stack](v2-truck-stack.png)

## v2 vs v1

| | v1 | v2 |
|---|---|---|
| Pieces to carry | 2 halves | 6 sections |
| Weight per piece | about 97 lb (44 kg) per half | about **29 lb (13.2 kg) of ply per section**, including its rim and shot-insert piece, about 33 lb with hardware and coating |
| Total ring weight (ply) | about 82 kg | about **89 kg** |
| Parts | 84 | 130 |
| Sheets | 7 marine 3/4 in | **10 exterior** (7 of 1/2 in, 3 of 3/4 in), v2.2 layout |
| Cost estimate | about $1,922 | about **$1,249** exterior (see BOM-V2.md) |
| Transport size | 2740 x 1370 mm folded (107.9 in), longer than a 96 in bed | **1370 x 1186 mm (53.9 x 46.7 in)** stack, fits 96 x 50 in |
| Joints | piano hinge, dowels, latches | dowels + splice ledges + cam bolts, no hinge |

Weights assume exterior ply at about 540 kg/m3 and are estimates within about 15%.

## Open items

- Arc ribs are now 50 mm wide strips in the cut files. Half-lap slot width is drawn at 12.1 mm and must be reset to measured stock + 0.1 mm.
- Deflection is calculated, not tested. Check the first section.
- Sheet 7 is mostly empty: three straight ribs. A tighter layout might save that sheet, but it was not found with the fixed layout.
