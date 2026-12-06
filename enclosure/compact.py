"""BLE Paddle: a compact Bluetooth paddle with everything in one shell, no Modular, no plug.

Draft 2026-12-06, not printed. XIAO nRF52840, the LP-552035 cell and a printed dual-lever paddle in
one block. The switches are wired straight to D1 (dit), D2 (dah) and GND, the same pins the jack
uses, so the BLE Key firmware runs unchanged.

Layout, front (-x) to back (+x):
- front: the paddle chamber. One printed part (`ble-key-paddle-compact-levers`): anchor, two levers
  on 1 mm flexure blades, bar, centre spine with two standard 6 x 6 x 4.3 tactile switches lying on
  their sides, back to back; each lever presses its switch through a 2.2 x 6.5 screw that sets the contact spacing.
- back: the cell lies on the floor in a tunnel under a deck that is printed with the shell (a 24 mm
  bridge); the XIAO sits on the deck with its USB-C in the back wall. A window in the deck lets
  the cell's lead up to the BAT pads.
- lid over everything, four countersunk 2.2 x 6.5 screws (one per corner), two ribs press the board down, reset hole.
- front cap slides over the levers for transport (detent bumps); then the block is closed.

    python compact.py           # out/paddle-compact-fdm/
    python compact.py --views   # also out/addons-views/paddle-compact-*.png (needs vtk)

Frame: x = 0 at the back wall's inside face, the paddle points to -x; z = 0 on the floor's top.
Bought parts whose sizes are taken from the type's datasheet, not measured: SW_* (tactile switch), magnets.
"""

import sys

from build123d import *

import addons as a
import enclosure as enc

OUT = a.OUT
C = 0.35
W = 2.0
FLOOR = 2.0
LID_T = 1.6

# --- cell and board ---------------------------------------------------------------------------
CELL_L, CELL_W, CELL_T = enc.BAT_L, enc.BAT_W, enc.BAT_T     # 37.0 x 20.3 x 5.8
SLACK = enc.BAT_SLACK
TUN_L = CELL_L + 2 * SLACK                 # tunnel under the deck
TUN_W = CELL_W + 2 * SLACK
TUN_H = CELL_T + SLACK
DECK_T = 1.6
DECK_Z = TUN_H + DECK_T                    # deck's top
STANDOFF = 1.5                             # board above the deck: room for joints on its underside
BOARD_Z = DECK_Z + STANDOFF
PCB_L, PCB_W, PCB_T = enc.PCB_L, enc.PCB_W, enc.PCB_T
USB_TOP = BOARD_Z + enc.USB_Z1
ZT = USB_TOP + 0.6                         # inside top = lid's underside
Z1 = ZT + LID_T
Z0 = -FLOOR

# --- tactile switch: standard 6 x 6 x 4.3 THT (Omron B3F-1000 type; voelkner W26296), lying on its
# side in the spine, button outwards; its four legs (6.5 x 4.5) are bent down into slots in the web
SW_W, SW_H, SW_D, SW_BTN = 6.0, 6.0, 3.5, 0.8
WEB = 1.0                                  # half the spine's web between the two switches
LEG_X = 6.5 / 2                            # legs at +-3.25 along x from the switch centre

# --- paddle ---------------------------------------------------------------------------------------
PAD = 0.8
ZI = PAD
LEV_H = 11.0
ZM = ZI + LEV_H / 2
LEV_T = 3.0
SPINE_Y = WEB + SW_D
LEV_Y = WEB + SW_D + SW_BTN + 1.5          # lever's inner face: 1.5 mm to the button; the screw closes it to 0.5
BOSS_R, BOSS_T = 2.6, 2.5
YI = LEV_Y + LEV_T + BOSS_T + 1.5          # inside half width (14.5)
YO = YI + W
X_ANC1 = -TUN_L - 0.5                      # anchor right in front of the tunnel
X_ANC0 = X_ANC1 - 4.5
BLADE_T, BLADE_L = 1.0, 7.0
X_LEV1 = X_ANC0 - BLADE_L
X_SW = X_LEV1 - 8.0
X_SP0, X_SP1 = X_SW - 4.0, X_SW + 4.0
X_CH0 = X_SP0 - 4.0                        # chamber's front end: room for the lid's front corner columns
X_FRONT = X_CH0 - W
LEV_OUT = 12.0
X_TIP = X_FRONT - LEV_OUT
BAR_Y, BAR_H = 2.5, 3.5
CH_Y = 12.5                                # wire slots beside the cell's tunnel (it ends at 10.65)
ANC_SCREWS = [((X_ANC0 + X_ANC1) / 2, sy * 4.0) for sy in (-1, 1)]
CBORE_D = 4.8
SLOT_GAP = 1.0

# --- lid --------------------------------------------------------------------------------------------
# Four screws, one in each corner, as on the other cases. The front columns stand outside the
# levers' reach, in front of the adjusting screws' bosses; the back ones on the solid strips beside
# the cell's tunnel, behind the board.
COL_R = 2.4
COL_Y = max(YI - 1.4, TUN_W / 2 + COL_R + 0.3)
LID_SCREWS = [(x, sy * COL_Y) for x in (X_CH0 + COL_R - 0.4, -COL_R + 0.4) for sy in (-1, 1)]

# --- cap ------------------------------------------------------------------------------------------
CAP_W, CAP_OVER, BUMP = 1.6, 9.0, 0.3

# --- magnets under the chamber (assumed 6 x 2 discs; the floor there is thickened from inside) --
MAG_D, MAG_T = 6.2, 2.2
MAGNETS = [(X_SW, sy * 7.0) for sy in (-1, 1)]


def body():
    with BuildPart() as p:
        with Locations(((X_FRONT + W) / 2, 0, Z0)):
            Box(W - X_FRONT, 2 * YO, Z1 - Z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        fillet(p.edges().filter_by(Axis.X), radius=2.0)
        # inside, open to the top
        with Locations((X_CH0 / 2, 0, 0)):
            Box(-X_CH0, 2 * YI, Z1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # the deck over the cell's tunnel, printed as a bridge between solid side blocks
        with Locations((-TUN_L / 2, 0, 0)):
            Box(TUN_L, 2 * YI, DECK_Z, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations((-TUN_L / 2 - 0.5, 0, 0)):
            Box(TUN_L + 1.0 + 0.02, TUN_W, TUN_H, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # window in the deck under the board's BAT pads, for the cell's lead and the joints
        with Locations((-PCB_L / 2, 0, TUN_H - 0.1)):
            Box(PCB_L - 6.0, PCB_W - 6.0, DECK_T + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # board standoffs: two rails along the long edges, a stop at the front end
        for sy in (-1, 1):
            with Locations((-PCB_L / 2, sy * (PCB_W / 2 - 1.0), DECK_Z)):
                Box(PCB_L - 2.0, 2.0, STANDOFF, align=(Align.CENTER, Align.CENTER, Align.MIN))
            with Locations((-PCB_L / 2, sy * (PCB_W / 2 + C + 0.8), DECK_Z)):
                Box(PCB_L - 6.0, 1.6, STANDOFF + PCB_T + 0.6, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations((-PCB_L - C - 0.8, 0, DECK_Z)):
            Box(1.6, PCB_W - 4.0, STANDOFF + PCB_T + 0.6, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # USB-C opening in the back wall
        with Locations((W / 2, 0, BOARD_Z + (enc.USB_Z0 + enc.USB_Z1) / 2)):
            Box(W + 1, enc.USB_W + 1.6, enc.USB_Z1 - enc.USB_Z0 + 1.6, mode=Mode.SUBTRACT)
        # floor pads under anchor, bar and spine
        for x0, x1, hw in ((X_ANC0, X_ANC1, LEV_Y + LEV_T), (X_SP0, X_ANC0, BAR_Y), (X_SP0, X_SP1, SPINE_Y)):
            with Locations(((x0 + x1) / 2, 0, 0)):
                Box(x1 - x0, 2 * hw, PAD, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # columns for the lid's screws
        for x, y in LID_SCREWS:
            with Locations((x, y, 0)):
                Cylinder(COL_R, ZT, align=(Align.CENTER, Align.CENTER, Align.MIN))
            with Locations((x, y, ZT)):
                Cylinder(enc.PILOT_D / 2, 6.0, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        # wire groove from the switches under the spine and bar to the anchor, then up its side
        with Locations(((X_SP0 + X_ANC1) / 2, 0, PAD)):
            Box(X_ANC1 - X_SP0, 3.0, PAD + 1.0, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        # from the groove's end, one branch to each side under the anchor, then up a slot in the front
        # face of the deck block beside the cell's tunnel onto the deck: D1/D2 go up one side, GND the
        # other (the XIAO has D0-D6 on one long edge, GND on the other). On the deck the wires run
        # between the wall and the board's side rails to the pads.
        for sy in (-1, 1):
            with Locations((X_ANC1 - 1.5, sy * (CH_Y + 0.1) / 2, PAD)):
                Box(3.0, CH_Y + 0.1, PAD + 1.0, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
            with Locations((X_ANC1 + 1.5, sy * CH_Y, -1.0)):
                Box(3.0 + 0.5, 3.0, DECK_Z + 1.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        # pilots for the anchor's screws
        for x, y in ANC_SCREWS:
            with Locations((x, y, PAD)):
                Cylinder(enc.PILOT_D / 2, PAD + 1.6, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        # front slot for the levers
        with Locations((X_FRONT + W / 2, 0, ZM)):
            Box(W + 1, 2 * (LEV_Y + LEV_T + SLOT_GAP), LEV_H + 2 * SLOT_GAP, mode=Mode.SUBTRACT)
        # the cap's detent grooves
        for sy in (-1, 1):
            with Locations((X_FRONT + CAP_OVER - 2.0, sy * YO, (Z0 + Z1) / 2)):
                Box(1.2, 2 * (BUMP + 0.1), (Z1 - Z0) - 7.0, mode=Mode.SUBTRACT)
        # magnets from below
        for x, y in MAGNETS:
            with Locations((x, y, Z0)):
                Cylinder(MAG_D / 2, MAG_T, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
    return p.part


def lid():
    with BuildPart() as p:
        with Locations((X_CH0 / 2, 0, ZT)):
            Box(-X_CH0 - 2 * C, 2 * YI - 2 * C, LID_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # ribs onto the board: one across its front end, one on each side of the USB-C socket
        with Locations((-PCB_L + 2.5, 0, ZT)):
            Box(2.0, PCB_W - 6.0, ZT - (BOARD_Z + PCB_T) - 0.1, align=(Align.CENTER, Align.CENTER, Align.MAX))
        with Locations((-2.0, 0, ZT)):
            Box(3.0, enc.USB_W - 1.0, ZT - USB_TOP - 0.1, align=(Align.CENTER, Align.CENTER, Align.MAX))
        for x, y in LID_SCREWS:
            with Locations((x, y, Z1)):
                Cylinder(enc.SCREW_D / 2, LID_T, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
                Cone(enc.SCREW_D / 2, enc.CSK_D / 2, (enc.CSK_D - enc.SCREW_D) / 2,
                     align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        with Locations((-enc.RESET_DX, enc.RESET_Y, Z1)):
            Cylinder(enc.RESET_HOLE / 2, LID_T + 1.0, align=(Align.CENTER, Align.CENTER, Align.MAX), mode=Mode.SUBTRACT)
        # dot and dash over the levers
        with BuildSketch(Plane.XY.offset(Z1)):
            with Locations((X_CH0 + 9.0, -(LEV_Y + LEV_T / 2))):
                Circle(1.2)
            with Locations((X_CH0 + 9.0, LEV_Y + LEV_T / 2)):
                Rectangle(5.0, 1.6)
        extrude(amount=-0.6, mode=Mode.SUBTRACT)
    return p.part


def paddle_part():
    with BuildPart() as p:
        with Locations(((X_ANC0 + X_ANC1) / 2, 0, ZI)):
            Box(X_ANC1 - X_ANC0, 2 * (LEV_Y + LEV_T), LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
        for sy in (-1, 1):
            yc = sy * (LEV_Y + LEV_T / 2)
            with Locations(((X_LEV1 + X_ANC0) / 2 + 0.05, yc, ZI)):
                Box(BLADE_L + 0.1, BLADE_T, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
            with Locations(((X_TIP + X_LEV1) / 2, yc, ZI)):
                Box(X_LEV1 - X_TIP, LEV_T, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
            with Locations(Location((X_SW, sy * (LEV_Y + LEV_T + BOSS_T / 2), ZM), (90, 0, 0))):
                Cylinder(BOSS_R, BOSS_T)
        with Locations(((X_SP1 + X_ANC0) / 2, 0, ZI)):
            Box(X_ANC0 - X_SP1 + 0.1, 2 * BAR_Y, BAR_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations(((X_SP0 + X_SP1) / 2, 0, ZI)):
            Box(X_SP1 - X_SP0, 2 * SPINE_Y, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
        for sy in (-1, 1):
            with Locations((X_SW, sy * (WEB + SW_D / 2 + 0.1), ZI - 0.1)):
                Box(SW_W + 0.3, SW_D + 0.21, ZM + SW_H / 2 + 0.15 - ZI + 0.1,
                    align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            # slots in the web for the legs, bent straight down into the floor's groove
            for lx in (-LEG_X, LEG_X):
                with Locations((X_SW + lx, sy * WEB / 2, ZI - 0.1)):
                    Box(1.0, WEB + 0.02, ZM + 2.25 + 0.5 - ZI + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations(Location((X_SW, sy * (LEV_Y + LEV_T / 2 + BOSS_T / 2), ZM), (90, 0, 0))):
                Cylinder(enc.PILOT_D / 2, LEV_T + BOSS_T + 0.2, mode=Mode.SUBTRACT)
            with Locations(Location((X_SW, sy * (LEV_Y + LEV_T + BOSS_T), ZM), (-90 * sy, 0, 0))):
                Cone(enc.CSK_D / 2, enc.SCREW_D / 2 - 0.5, (enc.CSK_D - enc.SCREW_D) / 2 + 0.5,
                     align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        for x, y in ANC_SCREWS:
            with Locations((x, y, ZI)):
                Cylinder(enc.SCREW_D / 2, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
            with Locations((x, y, ZI + 2.5)):
                Cylinder(CBORE_D / 2, LEV_H, align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
        fillet(p.edges().filter_by(Axis.Z).filter_by_position(Axis.X, X_TIP - 0.01, X_TIP + 0.01), radius=1.2)
    return p.part


def cap():
    depth = LEV_OUT + 2.0 + CAP_OVER
    yi, zi0, zi1 = YO + C / 2, Z0 - C / 2, Z1 + C / 2
    x_open = X_FRONT + CAP_OVER
    x_end = x_open - depth
    with BuildPart() as r:
        with Locations(((x_open + x_end - CAP_W) / 2, 0, (zi0 + zi1) / 2)):
            Box(depth + CAP_W, 2 * (yi + CAP_W), zi1 - zi0 + 2 * CAP_W)
        fillet(r.edges().filter_by(Axis.X), radius=2.0 + CAP_W)
        with Locations(((x_open + x_end) / 2 + 0.5, 0, (zi0 + zi1) / 2)):
            with BuildSketch(Plane.YZ):
                RectangleRounded(2 * yi, zi1 - zi0, 2.0 + C / 2)
            extrude(amount=(depth + 1.0) / 2, both=True, mode=Mode.SUBTRACT)
        for sy in (-1, 1):
            with Locations((x_open - 2.0, sy * (yi - BUMP / 2 + 0.25), (Z0 + Z1) / 2)):
                Box(1.0, BUMP + 0.5, (Z1 - Z0) - 9.0)
    return r.part


def stand_ins():
    with BuildPart() as sw:
        for sy in (-1, 1):
            with Locations((X_SW, sy * (WEB + SW_D / 2 + 0.1), ZM)):
                Box(SW_W, SW_D, SW_H)
            with Locations(Location((X_SW, sy * (WEB + 0.1 + SW_D + SW_BTN / 2), ZM), (90, 0, 0))):
                Cylinder(1.75, SW_BTN)
    with BuildPart() as cell:
        with Locations((-SLACK - CELL_L / 2, 0, 0)):
            Box(CELL_L, CELL_W, CELL_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    with BuildPart() as board:
        with Locations((-PCB_L / 2, 0, BOARD_Z)):
            Box(PCB_L, PCB_W, PCB_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
        with Locations((-3.7, 0, BOARD_Z + enc.USB_Z0)):
            Box(7.3, enc.USB_W, enc.USB_Z1 - enc.USB_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return sw.part, cell.part, board.part


def main():
    out = OUT / "paddle-compact-fdm"
    out.mkdir(parents=True, exist_ok=True)
    b, l, pd, cp = body(), lid(), paddle_part(), cap()
    sw, cell, board = stand_ins()
    a.check("compact", {"body": b, "lid": l, "levers": pd}, {"switches": sw, "cell": cell, "board": board})
    a.check("compact-capped", {"cap": cp}, {"body": b, "lid": l, "levers": pd})
    gap = (LEV_Y + LEV_T + BOSS_T - 6.5) - (WEB + 0.1 + SW_D + SW_BTN)
    print(f"contact gap: {LEV_Y - (WEB + 0.1 + SW_D + SW_BTN):.2f} mm at rest without screw, "
          f"{gap:.2f} mm with the screw fully in")
    a.save(b, out, "ble-key-paddle-compact-body")
    a.save(l, out, "ble-key-paddle-compact-lid", flip=lambda s: s.rotate(Axis.X, 180))
    a.save(pd, out, "ble-key-paddle-compact-levers")
    a.save(cp, out, "ble-key-paddle-compact-cap", flip=lambda s: s.rotate(Axis.Y, 90))
    bb, bl, bc = b.bounding_box(), (b + pd).bounding_box(), (b + cp).bounding_box()
    print(f"body {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm; with levers {bl.size.X:.1f} mm long; "
          f"closed {bc.size.X:.1f} x {bc.size.Y:.1f} x {bc.size.Z:.1f} mm")
    if "--views" in sys.argv:
        vo = OUT / "addons-views"
        vo.mkdir(parents=True, exist_ok=True)
        a.views("paddle-compact", [(b, "#c2541b"), (l, "#e07a3f"), (pd, "#2b2f2e")], vo,
                elev_azims=((28, -130), (22, 40)))
        a.views("paddle-compact-open", [(b, "#c2541b"), (pd, "#2b2f2e"), (sw, "#d9d9d9"), (cell, "#3b6ea5"),
                                         (board, "#1f6f43")], vo, elev_azims=((55, -130), (88, -90)))
        a.views("paddle-compact-closed", [(b, "#c2541b"), (l, "#e07a3f"), (cp, "#8a8f8d")], vo,
                elev_azims=((28, -130),))


if __name__ == "__main__":
    main()
