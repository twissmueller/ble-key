"""Paddle block for the BLE Key Modular: the Modular with its battery tray, a printed dual-lever
paddle in front of it and a protective shell round all of it. One block that goes in a pocket.

Draft 2026-12-06, not printed yet. The idea comes from the open, 3D-printed portable paddles shown
on Red Summit RF (K6ARK flexure paddle, KM4CFT magnetic paddle kit); the design here is our own.

Like the hand switch and the pedal, it takes the Modular as it is and connects only through its
3.5 mm jack (Rean NYS231 plug, tip = dit, ring = dah, sleeve = GND), so the Modular can still be
taken out and used with any other key.

Parts (all PETG, FDM, 0.35 mm fit, fit the Bambu Lab A1 mini):
- body:       the shell. A tunnel the Modular slides into from the back, jack first, onto the
              fixed plug; in front of the plug the paddle chamber. Open to the top over the plug
              and the chamber, closed by the lid. Reset hole over the Modular's reset hole.
- lid:        flush lid over chamber and plug, four countersunk 2.2 x 6.5 screws, tongue on the plug.
- paddle:     one printed part: an anchor screwed to the chamber floor, two levers on flexure
              blades (no pivots, no bearings), a centre spine holding two right-angle 6 x 6 mm
              tactile switches back to back. Each lever presses its switch through a 2.2 x 6.5
              screw: screwing it in or out sets the contact spacing.
- front cap:  slides over the levers for transport; with it on, the block is closed all round.
- back cap:   slides over the USB end and keeps the Modular in; open for USB-C, so it charges
              with the cap on.

    python paddle.py            # out/paddle-fdm/
    python paddle.py --views    # also PNG views in out/addons-views/ (needs vtk)

Bought parts whose sizes are assumed, not measured: SW_* (right-angle tactile switch), magnets.
Frame: the Modular frame of addons.py (jack end face at x = 0, USB end at +x, z = 0 at the base's
underside, the tray down to -TRAY_H). The paddle points to -x.
"""

import sys

from build123d import *

import addons as a
import enclosure as enc
from addons import C, MOD_L, MOD_W, MOD_H, TRAY_H, JACK_Z, PLUG_D, FACE_GAP

OUT = a.OUT

W = 2.0                                   # shell walls
YI = MOD_W / 2 + C                        # tunnel / chamber inside half width (15.6)
YO = YI + W                               # outside half width
ZB = -TRAY_H - C                          # tunnel inside bottom
ZT = MOD_H + C                            # tunnel inside top = lid's underside
Z0 = ZB - W                               # shell underside
Z1 = ZT + W                               # shell top
LID_T = W

# --- paddle chamber, in front of the plug's wire slot -------------------------------------------
X_CH1 = a.CRADLE_X0 - a.CRADLE_WIRES      # chamber's back end = end of the plug's wire slot (-34.1)
CH_L = 28.0
X_CH0 = X_CH1 - CH_L                      # chamber's front end (inside of the front wall)
X_FRONT = X_CH0 - W                       # shell's front face
ZF = ZB + 3.0                             # chamber floor (5 mm solid below it for the pilots)
PAD = 0.8                                 # floor pads under anchor, bar and spine: the levers float

# --- tactile switch, right-angle 6 x 6 (assumed: body 6 x 6, 3.8 deep, button 1.5 out, pins down)
SW_W, SW_H, SW_D, SW_BTN = 6.0, 6.0, 3.8, 1.5
SW_TRAVEL = 0.25

# --- the paddle part ----------------------------------------------------------------------------
ZI = ZF + PAD                             # paddle part's underside
LEV_H = 16.0                              # lever height
ZM = ZI + LEV_H / 2                       # levers' mid height
LEV_T = 3.0
LEV_Y = 7.5                               # lever's inner face from the centre
LEV_OUT = 14.0                            # how far the levers stand out of the front face
X_TIP = X_FRONT - LEV_OUT
X_LEV1 = -48.0                            # lever's back end, where the flexure starts
BLADE_T, BLADE_L = 1.0, 8.0               # flexure blade: 1 mm thick, 8 mm long, full lever height
X_ANC0, X_ANC1 = X_LEV1 + BLADE_L, X_CH1 - 0.5   # anchor
ANC_Y = LEV_Y + LEV_T                     # anchor as wide as the levers' outer faces
SPINE_Y = 0.6 / 2 + SW_D                  # switches back to back, 0.6 web between them
X_SW = -55.0                              # switch centre = contact point (11 mm in front of the pivot)
X_SP0, X_SP1 = X_SW - 4.0, X_SW + 4.0     # spine
BAR_Y, BAR_H = 3.0, 4.0                   # low bar from spine to anchor, between the levers
BOSS_R, BOSS_T = 2.6, 2.5                 # adjusting screw's boss on the lever's outer face
ANC_SCREWS = [((X_ANC0 + X_ANC1) / 2, sy * 4.5) for sy in (-1, 1)]
BAR_SCREW = ((X_SP1 + X_ANC0) / 2, 0.0)
CBORE_D = 4.8
SLOT_GAP = 1.0                            # front slot round the levers

# --- lid ----------------------------------------------------------------------------------------
X_LID0, X_LID1 = X_CH0, -FACE_GAP - 2.0
LID_SCREWS = [(X_CH0 + 2.0, sy * (YI - 2.0)) for sy in (-1, 1)] + [(-6.0, sy * 11.5) for sy in (-1, 1)]
COL_R = 2.3

# --- caps ---------------------------------------------------------------------------------------
CAP_W = 1.6
CAP_OVER = 10.0                           # how far a cap reaches over the shell
BUMP = 0.3                                # detent bump inside a cap, groove in the shell
X_BACK = MOD_L + C                        # shell's back face (tunnel open there)

# --- magnets in the underside, for a metal surface (assumed 6 x 2 mm discs) ---------------------
MAG_D, MAG_T = 6.2, 2.2
MAGNETS = [(x, sy * 10.0) for x in (X_CH0 + 6.0, -20.0) for sy in (-1, 1)]


def body():
    with BuildPart() as p:
        with Locations(((X_FRONT + X_BACK) / 2, 0, Z0)):
            Box(X_BACK - X_FRONT, 2 * YO, Z1 - Z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        fillet(p.edges().filter_by(Axis.X), radius=2.0)
        # tunnel for the Modular, open at the back
        with Locations(((-FACE_GAP + X_BACK + 1) / 2, 0, (ZB + ZT) / 2)):
            Box(X_BACK + 1 + FACE_GAP, 2 * YI, ZT - ZB, mode=Mode.SUBTRACT)
        # the paddle chamber, open to the top
        with Locations(((X_CH0 + X_CH1) / 2, 0, ZF)):
            Box(CH_L, 2 * YI, Z1 - ZF + 1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # recess for the lid over chamber and plug
        with Locations(((X_LID0 + X_LID1) / 2, 0, ZT)):
            Box(X_LID1 - X_LID0, 2 * YI, LID_T + 1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # the plug's cradle; its wire slot goes down to the chamber floor's groove
        insert(a.cradle_cut(JACK_Z - (ZF - 1.5)), mode=Mode.SUBTRACT)
        # floor pads under the paddle part's anchor, bar and spine
        for x0, x1, hw in ((X_ANC0, X_ANC1, ANC_Y), (X_SP0, X_ANC0, BAR_Y), (X_SP0, X_SP1, SPINE_Y)):
            with Locations(((x0 + x1) / 2, 0, ZF)):
                Box(x1 - x0, 2 * hw, PAD, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # columns for the lid's two front screws
        for x, y in LID_SCREWS[:2]:
            with Locations((x, y, ZF)):
                Cylinder(COL_R, ZT - ZF, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # groove for the switches' wires: under the spine and bar, under the anchor, into the plug's slot
        with Locations(((X_SP0 + X_CH1 + 1) / 2, 0, ZF + PAD)):
            Box(X_CH1 + 1 - X_SP0, 3.0, PAD + 1.5, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        # front slot the levers stand out of
        with Locations((X_FRONT + W / 2, 0, ZM)):
            Box(W + 1, 2 * (LEV_Y + LEV_T + SLOT_GAP), LEV_H + 2 * SLOT_GAP, mode=Mode.SUBTRACT)
        # pilots: lid screws, paddle part screws
        for x, y in LID_SCREWS:
            with Locations((x, y, ZT)):
                Cylinder(enc.PILOT_D / 2, 6.0, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        for x, y in ANC_SCREWS + [BAR_SCREW]:
            with Locations((x, y, ZF + PAD)):
                Cylinder(enc.PILOT_D / 2, 4.0 + PAD, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        # reset hole over the Modular's
        with Locations((a.RESET_X, 0, ZT)):
            Cylinder(2.0, W + 1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # detent grooves for the caps, on both long sides
        for xg in (X_FRONT + CAP_OVER - 2.0, X_BACK - CAP_OVER + 2.0):
            for sy in (-1, 1):
                with Locations((xg, sy * YO, (Z0 + Z1) / 2)):
                    Box(1.2, 2 * (BUMP + 0.1), (Z1 - Z0) - 8.0, mode=Mode.SUBTRACT)
        # magnet pockets from below
        for x, y in MAGNETS:
            with Locations((x, y, Z0)):
                Cylinder(MAG_D / 2, MAG_T, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
    return p.part


def lid():
    z0, z1 = ZT, Z1
    with BuildPart() as p:
        with Locations(((X_LID0 + X_LID1) / 2, 0, z0)):
            Box(X_LID1 - X_LID0 - 2 * C, 2 * YI - 2 * C, LID_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # tongue onto the plug's body
        with Locations(((a.CRADLE_X0 + a.CRADLE_X1) / 2, 0, z0)):
            Box(a.CRADLE_X1 - a.CRADLE_X0 - 0.6, PLUG_D - 0.3, z0 - JACK_Z, align=(Align.CENTER, Align.CENTER, Align.MAX))
        with Locations(Location(((a.CRADLE_X0 + a.CRADLE_X1) / 2, 0, JACK_Z), (0, 90, 0))):
            Cylinder(PLUG_D / 2 + 0.1, a.CRADLE_X1 - a.CRADLE_X0, mode=Mode.SUBTRACT)
        for x, y in LID_SCREWS:
            with Locations((x, y, z1)):
                Cylinder(enc.SCREW_D / 2, LID_T, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
                Cone(enc.SCREW_D / 2, enc.CSK_D / 2, (enc.CSK_D - enc.SCREW_D) / 2,
                     align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        # dit / dah marks above the levers: a dot on the dit side (tip, -y), a dash on the dah side
        with BuildSketch(Plane.XY.offset(z1)):
            with Locations((X_CH0 + 7.0, -(LEV_Y + LEV_T / 2))):
                Circle(1.2)
            with Locations((X_CH0 + 7.0, LEV_Y + LEV_T / 2)):
                Rectangle(5.0, 1.6)
        extrude(amount=-0.6, mode=Mode.SUBTRACT)
    return p.part


def paddle_part():
    """Anchor, flexure blades, levers, bar and spine in one print, everything standing on the bed."""
    with BuildPart() as p:
        # anchor
        with Locations(((X_ANC0 + X_ANC1) / 2, 0, ZI)):
            Box(X_ANC1 - X_ANC0, 2 * ANC_Y, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
        for sy in (-1, 1):
            yc = sy * (LEV_Y + LEV_T / 2)
            # flexure blade
            with Locations(((X_LEV1 + X_ANC0) / 2 + 0.05, yc, ZI)):
                Box(BLADE_L + 0.1, BLADE_T, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
            # lever
            with Locations(((X_TIP + X_LEV1) / 2, yc, ZI)):
                Box(X_LEV1 - X_TIP, LEV_T, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
            # boss for the adjusting screw, on the outer face at the contact point
            with Locations(Location((X_SW, sy * (LEV_Y + LEV_T + BOSS_T / 2), ZM), (90, 0, 0))):
                Cylinder(BOSS_R, BOSS_T)
        # bar and spine
        with Locations(((X_SP1 + X_ANC0) / 2, 0, ZI)):
            Box(X_ANC0 - X_SP1 + 0.1, 2 * BAR_Y, BAR_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations(((X_SP0 + X_SP1) / 2, 0, ZI)):
            Box(X_SP1 - X_SP0, 2 * SPINE_Y, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # switch pockets, open to the outside and down (the pins go down into the floor's groove)
        for sy in (-1, 1):
            with Locations((X_SW, sy * (0.3 + SW_D / 2 + 0.1), ZI - 0.1)):
                Box(SW_W + 0.3, SW_D + 0.21, ZM + SW_H / 2 + 0.15 - ZI + 0.1,
                    align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # adjusting screws: pilot through boss and lever, countersink in the boss
        for sy in (-1, 1):
            with Locations(Location((X_SW, sy * (LEV_Y + LEV_T / 2 + BOSS_T / 2), ZM), (90, 0, 0))):
                Cylinder(enc.PILOT_D / 2, LEV_T + BOSS_T + 0.2, mode=Mode.SUBTRACT)
            yo = sy * (LEV_Y + LEV_T + BOSS_T)
            with Locations(Location((X_SW, yo, ZM), (-90 * sy, 0, 0))):
                Cone(enc.CSK_D / 2, enc.SCREW_D / 2 - 0.5, (enc.CSK_D - enc.SCREW_D) / 2 + 0.5,
                     align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # screws through anchor and bar, heads in counterbores, 2.5 mm of material left under them
        for (x, y), h in [(s, LEV_H) for s in ANC_SCREWS] + [(BAR_SCREW, BAR_H)]:
            with Locations((x, y, ZI)):
                Cylinder(enc.SCREW_D / 2, h, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            if h > 2.5:
                with Locations((x, y, ZI + 2.5)):
                    Cylinder(CBORE_D / 2, h, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # finger pads: rounded lever tips
        fillet(p.edges().filter_by(Axis.Z).filter_by_position(Axis.X, X_TIP - 0.01, X_TIP + 0.01), radius=1.2)
    return p.part


def cap(front: bool):
    """A cap that slides CAP_OVER over one end of the shell, held by two detent bumps. The front cap
    covers the levers; the back cap is open for USB-C."""
    depth = (LEV_OUT + 2.0 + CAP_OVER) if front else CAP_OVER + 1.0
    yi, zi0, zi1 = YO + C / 2, Z0 - C / 2, Z1 + C / 2
    sx = -1 if front else 1
    x_open = (X_FRONT + CAP_OVER) if front else (X_BACK - CAP_OVER)
    x_end = x_open + sx * depth
    with BuildPart() as r:
        with Locations(((x_open + x_end + sx * CAP_W) / 2, 0, (zi0 + zi1) / 2)):
            Box(depth + CAP_W, 2 * (yi + CAP_W), zi1 - zi0 + 2 * CAP_W)
        fillet(r.edges().filter_by(Axis.X), radius=2.0 + CAP_W)
        with Locations(((x_open + x_end) / 2 - sx * 0.5, 0, (zi0 + zi1) / 2)):
            with BuildSketch(Plane.YZ):
                RectangleRounded(2 * yi, zi1 - zi0, 2.0 + C / 2)
            extrude(amount=(depth + 1.0) / 2, both=True, mode=Mode.SUBTRACT)
        # detent bumps
        xg = x_open + sx * 2.0
        for sy in (-1, 1):
            with Locations((xg, sy * (yi - BUMP / 2 + 0.25), (Z0 + Z1) / 2)):
                Box(1.0, BUMP + 0.5, (Z1 - Z0) - 10.0)
        if not front:
            with Locations((x_end + CAP_W / 2, 0, a.USB_Z)):
                Box(CAP_W + 1, 13.0, 7.0, mode=Mode.SUBTRACT)
    return r.part


def switch_stand_in():
    with BuildPart() as p:
        for sy in (-1, 1):
            with Locations((X_SW, sy * (0.3 + SW_D / 2 + 0.1), ZM)):
                Box(SW_W, SW_D, SW_H)
            with Locations(Location((X_SW, sy * (0.4 + SW_D + SW_BTN / 2), ZM), (90, 0, 0))):
                Cylinder(1.7, SW_BTN)
    return p.part


def main():
    out = OUT / "paddle-fdm"
    out.mkdir(parents=True, exist_ok=True)
    b, l, pd = body(), lid(), paddle_part()
    fc, bc = cap(True), cap(False)
    mod, plug, sw = a.modular_stand_in(True), a.plug_stand_in(), switch_stand_in()
    a.check("paddle", {"body": b, "lid": l, "paddle": pd}, {"modular": mod, "plug": plug, "switches": sw})
    a.check("paddle-capped", {"front-cap": fc, "back-cap": bc}, {"body": b, "lid": l, "paddle": pd, "modular": mod})
    gap = (LEV_Y + LEV_T + BOSS_T - 6.5) - (0.4 + SW_D + SW_BTN)
    print(f"contact gap with the screw fully in: {gap:.2f} mm (back the screw out for more)")
    a.save(b, out, "ble-key-paddle-body")
    a.save(l, out, "ble-key-paddle-lid", flip=lambda s: s.rotate(Axis.X, 180))
    a.save(pd, out, "ble-key-paddle-levers")
    a.save(fc, out, "ble-key-paddle-front-cap", flip=lambda s: s.rotate(Axis.Y, 90))
    a.save(bc, out, "ble-key-paddle-back-cap", flip=lambda s: s.rotate(Axis.Y, -90))
    bb = b.bounding_box()
    ball = (b + pd).bounding_box()
    bcap = (b + fc + bc).bounding_box()
    print(f"body {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm; with levers {ball.size.X:.1f} mm long; "
          f"closed with both caps {bcap.size.X:.1f} x {bcap.size.Y:.1f} x {bcap.size.Z:.1f} mm")
    if "--views" in sys.argv:
        vo = OUT / "addons-views"
        vo.mkdir(parents=True, exist_ok=True)
        a.views("paddle", [(b, "#c2541b"), (l, "#e07a3f"), (pd, "#2b2f2e")], vo,
                elev_azims=((28, -130), (22, 50), (85, -90)))
        a.views("paddle-open", [(b, "#c2541b"), (pd, "#2b2f2e"), (sw, "#d9d9d9"), (plug, "#b9b9b9"), (mod, "#55605d")],
                vo, elev_azims=((55, -130), (88, -90)))
        a.views("paddle-closed", [(b, "#c2541b"), (l, "#e07a3f"), (fc, "#8a8f8d"), (bc, "#8a8f8d")], vo,
                elev_azims=((28, -130), (25, 40)))


if __name__ == "__main__":
    main()
