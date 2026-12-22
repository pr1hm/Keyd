# KEYD / revision A — mechanical prototype

## Start here
This is a two-piece, 6-degree wedge, sandwich-mounted enclosure modeled around the supplied Keyd PCB STEP and the Onshape plate. All CAD dimensions are millimeters. The original KiCad and plate files were left unchanged. STEP files contain solid geometry, not editable Onshape feature history.

Open `Keyd-Assembly-Compact.step` in Onshape as an assembly, to inspect the PCB, corrected plate, upper frame, lower tray and eight spacers in their assembled positions. The assembly is about 64 MB before compression; import can take time. The separate STEP files share assembly coordinates except the standalone spacer and flat corrected plate. Use `Keyd-Plate-Corrected.step` for plate manufacturing; it is already flat, with its origin at PCB left/front and plate lower face at Z=3.5 mm. The plate switch and stabilizer cutouts are unchanged. The included preview renders show the mechanical shell and plate; they omit the PCB, switches, keycaps and hardware for visibility. The PCB is present in the STEP assembly.

## Design dimensions
- Overall enclosure: 340.4 mm wide, approximately 156.9 mm floor-plan depth, height about 25 mm front to 40.9 mm rear. No feet or keycaps included.
- Typing angle: 6 degrees. Both plate and PCB incline together.
- PCB: 332 x 145 mm, nominal 1.6 mm thick (actual STEP laminate solid 1.51 mm; exported copper and mask add thickness).
- Plate: 1.5 mm. Eight non-plated 2.7 mm mounting holes.
- Plate bottom to PCB nominal top: 3.5 mm, using eight separate 6 mm OD x 3 mm ID x 3.5 mm high spacers.
- Lower floor: 3 mm; side wall approximately 3.4 mm.
- Eight 7.5 mm diameter bottom insert bosses, pilot bore diameter 3.4 mm, depth 5.3 mm. PILOT BORE IS PROVISIONAL — adapt to the physical M2.5 heat-set insert specification and printer fit. Do not fit the insert into the PCB.
- Four 5 mm diameter center support posts terminate 0.5 mm below the nominal PCB underside. Add small nonconductive compliant pads (~0.5 mm compressed) after checking actual solder joints and components. Do not use metal pads.
- Top bezel 3 mm screw clearance, counterbored 5.2 mm diameter x 1.6 mm deep. Candidate M2.5 x 12 mm button/pan head screws with head diameter <=5.2 mm; confirm head height, length and actual insert depth before purchase. Screw length is measured below the head. Avoid bottoming out the screw or bending the PCB.

## Important plate correction
The original plate's 79 unambiguous regular switch openings were translated from the PCB centers by +0.3015 mm X and +0.4295 mm Y (in the original STEP frame, +Y toward the rear). Its mounting holes were offset differently. Aligning to the mounting holes would leave about 0.93 mm of front/back switch misalignment. The flat corrected plate was translated to align the switch openings without scaling; eight original holes were filled in CAD and new 2.7 mm holes were drilled at the exact PCB coordinates. This is a NEW plate model; if your original metal plate is already made, do not force it into the case. Confirm switch fit using the corrected geometry and arrange a revised plate if needed. PCB was not modified.

## Rear USB-C extension
The connector is assumed to mount BEHIND the rear wall, using its flange. Aperture: 12.4 x 5.6 mm; two 3.2 mm clearance holes on 17 mm centers. Rear wall thickness: approximately 3.4 mm. Female connector flange supplied drawing: 25.3 x 8 mm. No actual connector STEP or physical measurements were supplied for the body width, recess, strain relief, screw thread or male plug. The connector opening and screw lengths are therefore prototype values.
Print `Keyd-USB-Port-Test.stl` first; install the actual female connector and verify external USB plug insertion, hole spacing and fastener thread. Adjust cutout/recess or hardware if needed before printing the full shell. Route the 30 cm extension underneath the PCB from the RP2040-Zero toward the center rear port. Use adhesive nonconductive cable anchors or ties if needed, leave a relaxed bend and never pinch cable under bosses/posts. Check both USB-C plug orientations for USB data and power. No fixed cable clips or actual cable geometry included because the cable diameter and bend envelope are unmeasured. BOOT/RESET access requires opening the case.

## Print files and order
- Bottom tray: `Keyd-BottomCase.stl`, flat bottom on build plate.
- Top bezel: `Keyd-UpperCase-print-face-down.stl`, top face on build plate; this is the print-oriented version. `Keyd-UpperCase.stl` is the assembled-coordinate version and not bed-aligned. Depending on slicer and printer, supports may be needed for counterbores/bezel.
- Spacer: `Keyd-Spacer-3.5mm.stl`, print 8 or purchase nonconductive spacers with matching dimensions. Test one with screw before bulk printing.
- USB coupon: print before committing to full case.
The case is one-piece per half; needs usable print width >340.4 mm (ideally >=350 mm plus brim/tolerance), depth >=160 mm. If your printer is smaller, request a split/join revision before printing. PETG is a practical prototype material; choose manufacturer settings and tolerances. No material strength/FEA or actual print tests were performed.

## Assembly
1. Print and test the USB coupon and spacer. Verify screw, insert and switch fit on real parts.
2. Fit heat-set inserts into the lower bosses with no electronics installed; allow them to cool. Fit the panel extension to the rear wall, route its cable and test it.
3. Fit the stabilizers to the PCB (screw-in type); mount MCU, sockets, diodes and extension. Test firmware/matrix on the bench.
4. Place the PCB into the bottom tray, align 8 bosses, add optional insulating support pads. Check no solder joints contact case and no cable pinches.
5. Place eight 3.5 mm spacers over the mounting holes and the corrected plate above them. Clip in switches, confirm their pins align with sockets and that stabilizers have clearance. Install bezel and insert all screws loosely. Gradually tighten by hand in alternating pattern; no excessive torque.
6. Install keycaps, test keys and USB, remove any rubbing or fit issues before final assembly.

## Validation scope
The four fabricated case/accessory solids passed Open CASCADE validity testing; their exported STLs had 2 incident triangles per mesh edge, and the upper and lower case/plate union contact checks reported no positive-volume interference. The corrected plate is one valid solid. Component bounding-box clearance to mounting bosses was at least 0.95 mm in the imported PCB model; center post clearance was at least 1.30 mm. The exported PCB model contains the MCU and sockets, but does not model actual solder, USB extension, switches or installed stabilizers/keycaps. Physical fit, cable clearance, hardware fit, switch/stabilizer fit, heat-set fit, print tolerance, and electrical functionality must be verified before production. This is a prototype, not a certified manufacturing release.

The final corrected flat plate has eight analytic 2.7 mm diameter cylindrical holes; center error relative to the modeled PCB hole coordinates is zero to CAD precision.
