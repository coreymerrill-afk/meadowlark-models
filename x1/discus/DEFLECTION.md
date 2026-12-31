# Deck deflection - v2.1

## Inputs

- Deck: 12 mm (1/2 in) exterior plywood, as cut.
- Arc ribs: centred at radii 330, 550, 770, 990 and 1210 mm, so **220 mm centre to centre**. Edge ribs run along both radial edges.
- Plywood modulus: **E = 6,000 MPa (6 GPa), a conservative assumed value**. The USDA [Wood Handbook](https://research.fs.usda.gov/treesearch/62200) is the general reference for wood properties; clear dry Douglas fir is much stiffer along the grain (about 13 GPa). Exterior plywood has cross-plies, knots and possible moisture, so a lower value is used. Poisson ratio 0.30.
- Load: **1.5 kN point load** at mid-span between ribs. Dynamic factor **1.5**, giving **2.25 kN**.
- The ribs are assumed to hold the deck without moving for the local deck calculation. Gluing between deck and ribs gives some extra stiffness; it is ignored here.

## Calculation

Plate rigidity:

**D = E t³ / [12 (1 − ν²)] = 6,000 × 12³ / [12 × (1 − 0.30²)] = 949,450 N·mm per mm.**

Simply supported square plate, central point load (standard approximation):

**δ = 0.0116 × P × a² / D.**

| Case | Load | Prediction at 220 mm |
|---|---:|---:|
| Static plate | 1,500 N | 0.89 mm |
| **Dynamic plate, factor 1.5** | **2,250 N** | **1.33 mm** |
| 150 kg person, standing still | 1,472 N | 0.87 mm |
| Conservative one-way strip, 220 mm wide, static | 1,500 N | 1.75 mm |
| Conservative one-way strip, dynamic | 2,250 N | 2.63 mm |

One-way check: **δ = P L³ / (48 E I)**, with **I = b t³ / 12 = 220 × 12³ / 12 = 31,680 mm⁴**.

## Result

Under a static 1.5 kN load, the 220 mm plate model predicts **0.89 mm**, just under 1 mm. With the 1.5 dynamic factor it predicts **1.33 mm**, which is **over 1 mm**. The design therefore has little margin. To bring the dynamic plate result to 1 mm, reduce the rib spacing to about **190 mm** (220 × √(1 / 1.33)).

**Important check of the current cut files:** the A1-A5 arc ribs in the DXFs are flat curved strips only 12 mm wide, cut from 12 mm plywood. Laid flat, they are only 12 mm deep. The calculation above assumes they fully support the deck. Before cutting the full set, make these supports 50 mm deep, for example by cutting straight on-edge cross ribs of 12 × 50 mm, or test the first section as cut. Only the two radial edge ribs (E1, E2) are drawn as 50 mm deep on-edge strips. This correction is **not yet included** in the v2.1 nesting.

The centre region from the apex to the first arc rib is 330 mm long, although it narrows between the two edge ribs. Include that spot in the test.

## First-section test

Do this on Q1 after its glue has cured, before cutting or assembling the rest if possible.

1. Set Q1 on all its leveling feet on a flat, hard floor. Put a straightedge across the section and mark the midpoint between each pair of arc ribs, the centre region, and the curved seam between the inner and outer deck pieces.
2. Find the worst spot: it is expected to be midway between two arc ribs, near the middle of the section. Put a dial indicator under or beside that spot, referenced to the floor or to a straightedge spanning the ribs. If using a straightedge, measure the gap with feeler gauges.
3. Zero the gauge with no load.
4. Have a person of about **150 kg**, or a person plus a weighted pack totaling 150 kg, stand on one foot at the marked spot for 30 seconds. Use a helper to steady them. Don't have anyone stand there if it feels unsafe; use stacked sandbags on a 150 × 150 mm pad instead and note the difference.
5. Read the deflection while loaded. Remove the load and check that the deck returns to zero.
6. Repeat at three other spots, including near the centre and directly on the curved deck seam.
7. Step over each seam while listening for creaks.

### Pass criteria

- **≤ 1 mm** local deflection under the 150 kg static load at the worst spot.
- Returns to within **0.2 mm** of zero after unloading.
- **No audible creak or crack.**
- **No seam step over 0.5 mm**, and no new gap over 1 mm.
- No visible splitting, glue separation or loosening of ribs.

If any item fails, add ribs or change to thicker plywood, then repeat the test before making the other five sections. Since the calculated dynamic deflection is above 1 mm, plan to add intermediate ribs if the first test is close to the limit.
