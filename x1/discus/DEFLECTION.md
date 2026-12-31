# Deck deflection - v2.2

## Inputs

- Deck: 12 mm (1/2 in) exterior plywood, as cut.
- Arc ribs are now 50 mm wide curved strips, stood on edge, so they are **50 mm tall** and 12 mm thick. Centres are at radii **330, 390, 550, 690, 770, 880, 990, 1060 and 1210 mm**. The largest centre-to-centre spacing is **160 mm** (390 to 550, and 1060 to 1210).
- Each section has radial edge ribs plus **four intermediate radial ribs** at 12, 24, 36 and 48 degrees. The largest arc-rib span between radial supports is **12 degrees**, about **253 mm** at radius 1210 mm.
- Plywood modulus: **E = 6,000 MPa (6 GPa), a conservative assumed value**. The USDA [Wood Handbook](https://research.fs.usda.gov/treesearch/62200) is the general reference for wood properties; clear dry Douglas fir is much stiffer along the grain (about 13 GPa). Exterior plywood has cross-plies, knots and possible moisture, so a lower value is used. Poisson ratio 0.30.
- Load: **1.5 kN point load** at mid-span between ribs. Dynamic factor **1.5**, giving **2.25 kN**.
- Gluing between deck and ribs gives some extra stiffness; it is ignored here. Rib bending uses the rib alone, not a composite T-beam.

## Local deck calculation

Plate rigidity:

**D = E t³ / [12 (1 − ν²)] = 6,000 × 12³ / [12 × (1 − 0.30²)] = 949,450 N·mm per mm.**

Simply supported square plate, central point load (standard approximation):

**δ = 0.0116 × P × a² / D.**

| Case | Load | v2.1 at 220 mm | v2.2 at 160 mm |
|---|---:|---:|---:|
| Static plate | 1,500 N | 0.89 mm | **0.47 mm** |
| Dynamic plate, factor 1.5 | 2,250 N | **1.33 mm** | **0.70 mm** |
| 150 kg person, standing still | 1,472 N | 0.87 mm | **0.46 mm** |

The v2.1 dynamic figure of **1.33 mm was above 1 mm**. The static pass criterion, 150 kg and ≤ 1 mm, still held at 0.87 mm. The closer arc ribs bring the dynamic plate figure to **0.70 mm**, under 1 mm.

One more radial rib per section would not have done this. It shortens the span along the arc, but the deck span between arc ribs would stay 220 mm.

## Do the ribs hold the deck up?

The earlier calculation assumed the ribs do not move. That assumption did **not** hold for the old layout, even after making the arc ribs 50 mm tall: each arc rib spanned the whole section, about 1,180 mm at radius 1210 mm, between the two edge ribs.

With four intermediate radial ribs, the outer arc-rib span is about 253 mm. Rib alone, **I = 12 × 50³ / 12 = 125,000 mm⁴**.

**δ = P L³ / (48 E I)**

| Load on one arc rib | Rib deflection at mid-span |
|---|---:|
| 750 N, about half of 1.5 kN, load midway between arc ribs | **0.34 mm** |
| 1,500 N, load directly over the rib | **0.68 mm** |

So the corrected ribs are useful supports, but not perfectly rigid. A dial indicator referenced to the floor measures deck deflection plus rib movement. Midway between arc ribs, that sum is about **0.47 + 0.34 = 0.81 mm** static, still under 1 mm. A straightedge resting on the deck above the ribs measures the local deck deflection only.

The centre region from the apex to the first arc rib is 330 mm long, but the radial ribs converge there, so the sideways span is small. Include that spot in the test.

## First-section test

Do this on Q1 after its glue has cured, before cutting or assembling the rest if possible.

1. Set Q1 on all its leveling feet on a flat, hard floor. Put a straightedge across the section and mark the midpoint between each pair of arc ribs, the centre region, and the curved seam between the inner and outer deck pieces.
2. Find the worst spot. Check both midway between arc ribs and directly over an arc rib, midway between radial ribs.
3. Put a dial indicator under or beside that spot, referenced to the floor. If using a straightedge, measure the gap with feeler gauges, and note that this does not include rib movement.
4. Zero the gauge with no load.
5. Have a person of about **150 kg**, or a person plus a weighted pack totaling 150 kg, stand on one foot at the marked spot for 30 seconds. Use a helper to steady them. Don't have anyone stand there if it feels unsafe; use stacked sandbags on a 150 × 150 mm pad instead and note the difference.
6. Read the deflection while loaded. Remove the load and check that the deck returns to zero.
7. Repeat at three other spots, including near the centre and directly on the curved deck seam.
8. Step over each seam while listening for creaks.

### Pass criteria

- **≤ 1 mm** deflection under the 150 kg static load at the worst spot, including rib movement if measured from the floor.
- Returns to within **0.2 mm** of zero after unloading.
- **No audible creak or crack.**
- **No seam step over 0.5 mm**, and no new gap over 1 mm.
- No visible splitting, glue separation or loosening of ribs.

If any item fails, add ribs or change to thicker plywood, then repeat the test before making the other five sections.
