# Keyd

**AI-written draft for review.** Fabricate prohibits AI-generated READMEs and journal entries. This draft is not submission-ready; replace it with your own writing before submitting.

## Project

Creator's description: "I don't have a keyboard. So, I'm creating a mechanical keyboard one myself. By learning on the way."

Keyd is a compact mechanical keyboard design with a custom PCB, switch plate, case and QMK firmware. Manufacturing and physical fit remain to be verified.

## Project views

![Assembly render](images/Keyd-Preview-Assembled.png)
![Interior render](images/Keyd-Preview-Interior.png)
![PCB layout](images/pcb-layout.png)
![Schematic overview](images/schematic-overview.png)

The [assembly STEP](mechanical/assembly/Keyd-Assembly-Compact.step) is included. A complete editable native assembly source has not yet been verified.

## Design and files

The PCB is 332 x 145 mm, two-layer, 1.6 mm FR4 and uses an RP2040-Zero. Its 6 x 14 matrix uses rows GP14, GP15 and GP26-29, columns GP0-13, and COL2ROW diodes.

[KiCad source](pcb/source/) and [Gerbers](pcb/fabrication/) are provided. The schematic shows the electrical connections; no separate wiring diagram has been verified.

The [mechanical files](mechanical/) include the case, corrected switch plate, spacers and USB test piece. The case is intended for PETG; the plate is 1.5 mm aluminium.

Before assembly, check the switch and stabilizer openings, screw stack, socket footprint and USB extension fit. The USB test piece is intended to check clearance and plug orientation.

## Firmware

V1 and V2 QMK sources and UF2 binaries are in [firmware](firmware/). V2 adds Fn-lock and macros. See [firmware instructions](docs/FIRMWARE-INSTRUCTIONS.txt) before building or flashing.

For a V2 build, copy firmware/v2/keyboards/keyd into the QMK keyboards directory and run `qmk compile -kb keyd -km default`. Preserve any existing keyd source before copying.

## Bill of materials

The [BOM CSV](Keyd-BOM-INR.csv) contains vendor links and notes. Prices below are snapshots in INR, not a complete verified total; shipping and several quotes are pending.

| Item | Qty | Line total (INR) | Status |
| --- | ---: | ---: | --- |
| Custom PCB | 1 | 8175 | Calculator estimate; shipping and Gerber review pending |
| Outemu Silent Peach V3 switches | 9 packs | 1260 | Out of stock |
| Durock MX hot-swap sockets | 1 pack | 2362 | Footprint compatibility pending |
| 1N4148W diodes | 100 | 152.22 | Shipping pending |
| RP2040-Zero | 1 | 390 | Out of stock |
| PCB-mount stabilizer set | 1 | 1595 | Fit and shipping pending |
| USB-C panel extension | 1 | 298 | Fit pending |
| HITIME XVX keycaps | 1 set | 4198.50 | Layout compatibility pending |
| PETG case, spacers and USB coupon | 1 set | Pending | Quote required |
| 1.5 mm aluminium switch plate | 1 | Pending | Quote and kerf check required |
| M2.5 x 12 mm screws | 10 | 50 | Orders disabled; head fit and shipping pending |
| M2.5 brass heat-set inserts | 10 | Pending | Dimensions to verify |
| USB panel mounting screws | 2 | Pending | Check extension hardware |
| Insulating support pads | 4 | Pending | Local source |
| Non-slip rubber feet | 1 set | Pending | Local source |
| Nonconductive cable anchor or ties | 1 | Pending | Local source |
| Adjustable soldering iron kit | 1 | Pending | Self/borrow if available |
| Flux, solder wire, wick and tweezers | 1 | Pending | Quote only items not in kit |
| USB data cable | 1 | Pending | Reuse if available |
| Shipping and additional tax | 1 | Pending | Confirm at checkout without double-counting |
| Durock plate-mount stabilizers (alternative) | 0 | 0 | Excluded; fit unproven |

The priced rows sum to INR 18,480.72, including an estimate and out-of-stock items. This is not a funding amount or complete purchase total.

## Open checks

Review the Gerbers and schematic parity, physical fit and prototype, complete native assembly source, all quotes and shipping, and third-party model and QMK licensing before relying on this design.

See [manufacturing instructions](docs/MANUFACTURING-INSTRUCTIONS.txt) and [release review](docs/RELEASE-REVIEW.txt) for unresolved details.
