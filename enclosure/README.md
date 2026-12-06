# Printable cases

`enclosure.py` (build123d, Python CAD) builds the cases for a XIAO ESP32-S3 or XIAO nRF52840 with a
3.5 mm paddle jack. It writes STEP and STL per part to `out/`, plus a lid STL turned over for
printing. `preview.html` shows the cases in 3D after the script has run. Three cases, all kept:

- **USB** (`out/usb/`): the small case without a battery, the official version today.
- **Battery, drop-in frame** (`out/battery/`): the cell soldered in, under the board in a frame.
- **Modular** (`out/modular/`, XIAO nRF52840): a USB base unit and a battery tray that screws on
  underneath, at once or as a later upgrade (see [The battery tray](#the-battery-tray)).

| Case | Outer size, Cliff FC681374V (default) | with `--jack pj392` |
|---|---|---|
| USB | 48.5 × 25.0 × 14.1 mm | 43.0 × 25.0 × 13.6 mm |
| Battery under the board, drop-in frame | 53.2 × 30.5 × 21.1 mm | 53.2 × 30.5 × 20.1 mm |
| Modular base unit | 57.9 × 30.5 × 14.5 mm | 57.9 × 30.5 × 14.5 mm |
| Modular base unit with battery tray | 57.9 × 30.5 × 24.8 mm | 57.9 × 30.5 × 24.8 mm |

**The jack.** The default is the **Cliff FC681374V** (Reichelt 228160): M8 × 0.75 thread through an
8.5 mm slot in the full 2 mm wall, open to the top and closed by a tab on the lid, ring nut outside,
square body 10.5 × 9 × 13.5 mm plus 4 mm pins inside. The floor (USB case) or the frame's cradle
(battery case) keeps the square body from turning when the nut is tightened.
Pins: 3 = tip (D1), 2 = ring (D2), 1 = sleeve (GND), 4 = switch contact, unused. The **PJ-392**
(TinyTronics; round 8 mm body, 6.5 mm hole, 12 mm deep) still works with `--jack pj392`, which
writes the same file names, so regenerate before printing.

```bash
uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python enclosure.py          # MJF / SLA print service, 0.25 mm fit
.venv/bin/python enclosure.py --fdm    # own FDM printer (PETG), 0.35 mm fit → out/usb-fdm/, out/modular-fdm/, out/battery-fdm/
.venv/bin/python enclosure.py --snap-test   # FDM test pieces for the snap lips → out/snap-test-fdm/
.venv/bin/python enclosure.py --jack pj392   # any of the above for the PJ-392 instead of the Cliff jack
```

**Printing in PETG on an FDM printer** (e.g. Bambu Lab A1 mini): use the base upright, floor on
the plate, and the lid's `-lid-print.stl` (already turned over), from `out/usb-fdm/`,
`out/modular-fdm/` or `out/battery-fdm/`; for the modular case's battery key also
`ble-key-modular-fdm-tray.stl`, floor on the plate. 0.2 mm layers, 3 walls, 20 % infill, no
supports. Screws: countersunk self-tapping 2.2 × 6.5 (DIN 7982): 2 for the USB case, 4 for the
battery case, 4 for the modular case plus 4 for its tray, one in each corner; the lid has 90°
countersinks for them. The jack drops into a slot in the end wall that is open to the top (the lid
closes it with a tab), so it goes in already soldered to the board; then tighten its ring nut.

**Holding the board:** in all three cases the board clicks in: four springy snap lips hook over the
long edges (0.52 mm in the USB and battery cases, 0.7 mm in the modular one), so it stays put with
the lid off; each lip goes on as a tab 2 mm above the board, to push it open with a small
screwdriver. They sit where the edge is straight: 4 mm in from each end, between the first and
second castellated pad; in the battery and modular cases the pair at the USB end sits 6.7 mm in,
between the second and third pad, clear of the corner bosses there. The XIAO's corners are rounded
(r ≈ 2 mm), so a lip at a corner would not reach the edge. The board sits 3 mm above the floor in
the USB case and 5 mm in the modular one. With the lid on, the
tab presses on the USB-C socket and two stiff L-shaped ribs press on the far corners. If a lip holds
too little or breaks, tune `SNAP_STRAIN` and `SNAP_HOOK` in `enclosure.py`: each hook is as big as
its lip's free height allows within `SNAP_STRAIN` (4 %), at most `SNAP_HOOK`. Try the fit first with
the test pieces from `--snap-test`: a 7 mm slice of the USB base and of the battery frame around the
far supports, and a 15 mm stand-in for the board's end (or use the real XIAO).

## The battery tray

The base unit has everything the battery needs from the start, so a key bought without a battery
can get one later without soldering:

- **Battery lead:** every key gets a lead with a JST-PH plug, about 60 mm of wire so it reaches
  the tray's plug bay at the jack end, soldered to the XIAO nRF52840's `BAT` pads (on the underside
  between D2 and D3) when it is built. Without a battery it waits coiled under the board, which
  sits 5 mm above the floor so the plug fits there.
- **Knock-out:** right under the plug, a 5.4 × 7.5 mm plate in the floor, held only by 0.3 mm of
  floor in a groove round it. A small dimple in its middle marks it from below.
- **Corner columns:** one in each corner, from the floor to the lid. The lid's four screws go in
  from above, the tray's four from below, into the same columns. Without a tray the holes from
  below stay closed by a 0.4 mm skin with a centring dimple; the tray's screws go through it.

The case is as wide as the corner columns need beside the board at the USB end (the board reaches
right up to that wall) and as long as the tray needs to hold the cell between the corner columns
at the USB end.

The tray is the base's footprint and 10.3 mm tall; the base's floor closes it. The LP-552035 lies
between the USB-end corner columns, held across by two low rails; a low rib with a gap for its
lead separates it from the 10 mm bay at the jack end, under the jack, where its JST-PH plug meets
the board's lead. That lead comes down through the knock-out and runs over the cell: above the
cell, 2 mm of free height takes a layer of cables.
Four countersunk 2.2 × 6.5 screws (DIN 7982; 6 mm works too), one in each corner, from below, their
heads in counterbores. Prints floor down, without supports.

To fit a battery: push the knock-out out from below with a small screwdriver and pull the plug
through; the case stays closed. Tape the cell into the tray, plug the leads together in the bay and
screw the tray on with its four screws.

## The XIAO battery case (drop-in frame)

Three layers and three parts: the LP-552035 lies flat in a pocket on the floor of the base, a 3 mm
wiring layer sits above it, and the XIAO sits on top in a **frame** that drops into the base on top
of the cell. Everything that holds the board is on the frame.

**Screws:** 4 × countersunk self-tapping 2.2 × 6.5 (DIN 7982; 6 mm works too, 8 mm does not), one in
each corner. The lid is screwed to the base itself: a boss hangs in each of the base's corners from
the top, 6.5 mm deep with a 5.5 mm pilot hole, and below it a 45° slope runs back into the walls, so
it prints without supports. The case is 3 mm wider than the cell needs, so the two bosses at the USB
end stand clear beside the board, which reaches right up to that wall; the frame is cut away round
all four bosses and drops in past them. The cell's far corners at the USB end reach about 1 mm under
those two bosses: put the cell in tilted, USB end first, then lower the jack end.

The frame's two low rails rest on shoulders along the long walls, 0.5 mm above the cell, and are
joined by a cross bar between the jack and the board (the wires pass over it), by the jack's cradle
at the jack end and by a cross wall at the USB end that carries the board's end; the corner bosses
cut the rails short of that wall, so a bar under each of the board's long edges ties it back to
them. A web along the outside of each rail, up to the board, makes the rails L-shaped and stiff. On
the rails: four 45° brackets under the board's corners, the four snap lips (rising free from a thin
floor in pockets in the rails, just above the frame's underside, 0.52 mm hook) and the cradle the jack
rests in. With the lid on, its tab presses on the USB-C socket and two stiff ribs hung from its lip
press the board's far corners down right above the brackets, so the lid holds the frame down
through the board. The frame is flat underneath and prints as it sits, without supports; print
base, frame and lid in one go.

Everything is soldered directly, no connectors: the jack's wires to D1 / D2 / GND and the cell's
lead (plug cut off) to the BAT pads, all on the board's underside, so every wire runs in the wiring
layer, out of sight. Board, jack and frame are put together on the bench and lowered in as one
module: the jack's thread drops into a slot in the end wall that is open to the top (the lid closes
it with a tab), then the ring nut goes on outside. To change the cell, unscrew the lid and lift the
frame out with everything on it. Under the jack is a 10 mm bay for the cell's spare lead, separated
from the cell by a low rib with a gap for the lead. Keep the joints under the board flat (3 mm is
the limit) and tape the cell to the floor; it has 0.5 mm of play up to the frame.

## XIAO ESP32-S3 and XIAO nRF52840

Both XIAO cases fit either board: the two share the outline, board thickness and USB-C position
(checked against Seeed's STEP models, `vendor/XIAO-ESP32S3 v2.step` and
`vendor/nrf/XIAO-nRF52840 v15.step`), and the lid's two hold-down ribs sit on bare board on both.
The lid has one hole, 3.5 mm, over the reset button, for a 2 or 2.5 mm Allen key; it is centred on the
ESP32-S3's button and still covers the nRF52840's, which sits 0.4 mm away.

## Add-ons: foot pedal and hand switch (draft)

`addons.py` builds two add-ons for the Modular, meant for prompting in Frame (dit is forward, dah
is back). Both connect only through the 3.5 mm jack, with a stereo plug wired tip = forward button,
ring = back button, sleeve = ground. The Modular itself stays as it is. Both are made for the Modular
with its battery tray (24.8 mm tall): in the hand and under the foot the key has to run on its battery. The Modular's size and the
jack's position are taken from `enclosure.py`.

```bash
.venv/bin/python addons.py           # out/pedal-fdm/, out/hand-fdm/
.venv/bin/python addons.py --views   # also PNG views in out/addons-views/ (uv pip install vtk first)
```

**Status: first draft, not printed yet.** The sizes of the switches, buttons and spring are assumed
(constants `MX_*`, `SPRING_*` at the top of `addons.py`); measure the real parts and print a
test before anything goes into the shop.

**The plug** is a Rean NYS231 (Reichelt `NEUTRIK NYS231`, drawing in `../docs/TZ_NYS231.pdf`: body
Ø 9.0, 39.0 long overall), used whole, with its metal handle on, in a Ø 9.3 bore on the jack's axis.
Its shaft and body lengths are taken off the drawing's scale (only the overall length and the
diameters are dimensioned): check them on the real part.

**Foot pedal** (`out/pedal-fdm/`, 122 × 168 × 34 mm; the Bambu Lab A1 mini prints 180 × 180 × 180 mm, so 6 mm stay free all round): two foot keys side by
side, left is back, right is forward, each a smooth plate from the heel edge to the toe, sloping 6.5°: 19.5 mm high at the heel, where
the foot rests, 33.6 mm at the toe. The hinges are sunk into a step in the deck across the heel
end, under the plates, out of the foot's way: an M6 × 40 hex bolt between two lugs. Its nut, a
self-locking one (DIN 985), sits in a slot in the inner lug, open to the top, as in the IC-705
mount: it drops in and cannot turn, so the bolt is tightened from its head alone, only until the
head touches (the key must turn freely); the nylon ring keeps it from working loose.
The step is open to both sides for the bolts and to the back.
A hook under each key's toe edge catches under a lip on the toe
block: the upper stop that sets the rest position against the spring. Each key presses a
Cherry-MX-style switch that clips into the deck. A compression spring under each key lifts it; two
posts beside each switch take the foot's force once the switch is pressed. The Modular slides onto a fixed plug, as into the hand switch: the toe block has a
roofed tunnel, open on the pedal's right side (a 31 mm bridge when printing). The Modular goes in
jack end first and stands 8 mm out of the side, enough to grip it and pull it out again; USB-C and
the reset hole stay outside. The plug lies in a cradle that is open to the top: a U-shaped
1 mm lip in front that its body rests on, two shoulders behind its end, the wires going down
between them. A lid (`ble-key-pedal-plug-lid`) closes the cradle from above and its tongue holds
the plug down, with four countersunk 2.2 × 6.5 screws, the Modular's lid screws. The wires run in channels under the deck, closed by the bottom cover (seven countersunk 2.2 × 6.5 screws,
recesses for four stick-on feet). Parts: base, cover, two keys, plug lid.

Bought parts (Reichelt order numbers): pedal: 2 × `CHERRY MX2A-11NN` (MX Black, snap-in), 2 ×
compression spring 8 × 20 mm (from an Amazon assortment with 8 × 20 in 0.6, 0.8 and 1.0 mm wire, to try the feel), 2 × M6 × 40 hex bolt (DIN 933, from the
M6/M8 set bought for the IC-705 mount), 2 × self-locking M6 nut (DIN 985, `SKSM M6-100`), 11 × countersunk self-tapping
2.2 × 6.5 (DIN 7982, the Modular's lid screws: 7 for the cover, 4 for the plug's lid), 4 × stick-on feet 10 × 3 mm
(`DELOCK 18309`), 1 × 3.5 mm stereo plug (`NEUTRIK NYS231`). Hand
switch: 2 × `CHERRY MX2A-11NN`, the same as the pedal's, 2 × standard 1u MX keycap, 1 × `NEUTRIK NYS231`,
4 × countersunk 2.2 × 6.5. Wire: 0.14 mm² (`LITZE 77685`).

**Hand switch** (`out/hand-fdm/`, 77.1 × 35.2 × 38.5 mm without switches; about 55 mm high with switches and keycaps): a sleeve that slides over the Modular's
jack end. The plug sits fixed in the sleeve's end block and goes into the jack as the sleeve slides
home; the jack's own grip and the fit of the sleeve hold it. Everything is fitted from above: on top
of the sleeve, and as wide as it so the whole is one block, is a wiring bay, open to the top. The plug drops into a cradle at the bay's back end,
as in the pedal; its wires come up behind it into the bay and run along both sides of the two
Cherry-MX-style switches (front forward, rear back), the same switch as in the pedal. A lid
(`ble-key-hand-lid`) closes the bay flush all round with four countersunk 2.2 × 6.5 screws and is the
switches' plate: two 14 mm cut-outs, thinned from below to the 1.5 mm the clips need, 19.5 mm apart
for standard 18 mm keycaps, with arrows beside them. The switches snap into the lid from above
before it goes on; the bay is deep enough (8.5 mm below the lid's top) for their bodies and pins, and
the lid holds the plug down. Until 2026-11-16 the hand switch used 12 × 12 mm tactile buttons; MX
switches last longer, feel like the pedal, take bought keycaps and leave one switch type to stock. The USB-C end and the reset hole stay free. The sleeve prints standing on its end block,
the lid top down, both without supports.

**Fasteners, kept to two kinds across the add-ons:** countersunk self-tapping 2.2 × 6.5 (DIN 7982),
the screw of the BLE Key cases, for every lid, cap and cover; and M6 hex bolts (DIN 933) for the
pedal's hinges, from the same M6/M8 set as the IC-705 mount in `~/projects/prints`, with self-locking
M6 nuts (DIN 985). No M3.

## Paddle block (draft)

`paddle.py` builds a closed block for portable CW: the Modular with its battery tray, a printed
dual-lever paddle in front of it and a protective shell round all of it. The idea comes from the
open, printed portable paddles on Red Summit RF (K6ARK flexure paddle, KM4CFT magnetic kit); the
design is our own. Like the add-ons it connects only through the jack (Rean NYS231, tip = dit,
ring = dah), so the Modular can still come out and drive any other key.

```bash
.venv/bin/python paddle.py           # out/paddle-fdm/
.venv/bin/python paddle.py --views   # also out/addons-views/paddle-*.png (needs vtk)
```

**Status: first draft, 2026-12-06, not printed.** Body 122.3 × 35.2 × 29.5 mm, 136 mm with the
levers, 142.6 × 38.8 × 33.0 mm closed with both caps.

- **Body:** the shell. The Modular slides in from the back, jack first, onto the fixed plug (same
  cradle as the hand switch). In front of the plug the paddle chamber; both are open to the top and
  closed by one flush **lid** (four countersunk 2.2 × 6.5) whose tongue holds the plug down. Reset
  hole over the Modular's, four pockets for 6 × 2 mm magnets in the underside (metal tables, leg
  plates), detent grooves for the caps.
- **Levers:** one print (`ble-key-paddle-levers`): an anchor screwed to the chamber floor, two
  levers on 1 mm flexure blades (no pivots), a low bar and a centre spine that holds two
  right-angle 6 × 6 mm tactile switches back to back. Each lever presses its switch through a
  countersunk 2.2 × 6.5 screw in a boss on its outer face: screwed fully in, the contact gap is
  0.8 mm; backing it out opens it. Everything stands on the bed, prints without supports. The
  switches' pins go down into a groove in the chamber floor, which runs into the plug's wire slot.
- **Front cap** slides over the levers for transport, **back cap** over the USB end; both click
  into the grooves with two small bumps. The back cap is open for USB-C, so the block charges
  closed. With both caps on, nothing sticks out.

To check on the real parts: the switch's size (`SW_*`, assumed), the flexure stiffness (1 mm PETG,
`BLADE_T`), the caps' detent (`BUMP`), the magnets. Ideas not in this draft: magnetic return
instead of the switch's own spring (KM4CFT, PY2AGO), a force-sensing pressure paddle with no moving
parts (Red Summit RF's homebrew one, needs firmware), a shorter plug than the NYS231 (saves about
15 mm of length).

## BLE Paddle, compact (draft)

`compact.py` builds the paddle as its own device, without the Modular and without a plug: XIAO
nRF52840, LP-552035 cell and the printed dual-lever paddle in one shell. The contacts are wired
straight to D1 (dit), D2 (dah) and GND, the pins the jack uses, so the firmware stays the same.

```bash
.venv/bin/python compact.py           # out/paddle-compact-fdm/
.venv/bin/python compact.py --views   # also out/addons-views/paddle-compact-*.png (needs vtk)
```

**Status: first draft, 2026-12-06, not printed.** Body 70.0 × 33.0 × 18.1 mm, 82 mm long with the
levers, 85.6 × 36.6 × 21.6 mm closed with the cap (the paddle block with the Modular is
142.6 × 38.8 × 33.0 mm).

- **Shell:** the cell lies on the floor at the back, in a tunnel under a deck printed with the
  shell (a 21.3 mm bridge). It slides in from the paddle chamber before the levers go in. The XIAO
  sits on two rails on the deck, USB-C through the back wall; a window in the deck under the board
  takes the cell's lead to the BAT pads. Two pockets for 6 × 2 mm magnets in the underside, under
  the chamber (metal tables, leg plates); the slots in the long sides are the cap's detent grooves.
- **Levers:** one print with anchor, 1 mm flexure blades (the springs), bar and spine. No switches:
  metal touches metal, as on machined paddles (Modern Morse puts an M2 contact screw in each arm,
  locked by a set screw). An M3 × 6 cheese head screw goes across the spine, head sunk into one
  face, tip 0.7 mm out of the other: both ends are the GND contact, at ±4.5 mm. Each lever carries
  an M3 × 4 grub screw (DIN 913, flat point) pointing at it, cut into the plastic and through a
  captive M3 nut in the lever's boss; an M3 × 3 grub screw behind it locks it. Lever to contact is
  1.5 mm; the grub screw sets the gap (0.3–0.5 mm). Both are set from outside with a 1.5 mm hex key
  through a Ø 3.5 hole in each side wall.
- **Lid:** four countersunk 2.2 × 6.5 screws, one in each corner, as on the other cases; the front
  columns stand outside the levers, in front of the contact bosses. Two ribs hold the board down, reset hole, dot and dash
  over the levers.
- **Cap** slides over the levers with two detent bumps. USB-C stays free, so it charges closed.

**Wiring:** each wire is soldered to an M3 nut (tin the nut's side, flux) before the nut goes into
its pocket; the thread carries the current to the screw. GND: the spine's nut, in a pocket open to
the floor groove. D1 (left lever, dit) and D2 (right lever, dah): the nut in each lever's boss, in a
pocket open to the top; that wire runs back along the top of the lever, makes a small loop over the
flexure (thin silicone wire) and goes down beside the anchor into the groove. From the groove the
wires split to both sides and go up through a slot in the front face of the deck block, beside the
cell, onto the deck: D1 and D2 up the side with D0–D6, GND up the other, then between the wall and
the board's side rails to the pads. The cell's lead goes to the BAT pads through the deck window.
(`out/addons-views/paddle-compact-wiring-*.png` still shows the earlier switch version.)

Open: contact spacing and flexure feel, whether the plastic thread holds the grub screws, the deck's bridge, how the battery-sense dividers of
`BATTERY.md` fit on the deck (not drawn yet), the board's hold-down without snap lips.
