"""Generate the Sentinel Mesh ICS-43434 mic breakout (schematic + routed PCB).

Run with KiCad 7+'s Python from the project folder:  python3 tools/build.py
Writes sentinel-mic.kicad_sch / .kicad_pcb / .kicad_pro, fills zones and
writes a DRC report to tools/drc.rpt. Fabrication files come from tools/export.sh.
"""
import json
import math
import os
import re
import uuid

import pcbnew

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "sentinel-mic"
LIB = os.path.join(ROOT, f"{NAME}.pretty")
REV = "A"

# Board: 18 x 24 mm with 1 mm corner radius, placed at (100, 100) on the page
W, H = 18.0, 24.0
OX, OY = 100.0, 100.0
CORNER = 1.0

# J1 (2.54 mm header) keeps the pin order of the common ICS-43434 / SPH0645 breakouts.
J1_NETS = ["SEL", "LRCLK", "DOUT", "BCLK", "GND", "+3V3"]
J1_SILK = ["SEL", "LRC", "DO", "BCK", "GND", "3V3"]
# J2 (JST-GH, for the carrier board) is ordered so the board routes cleanly and BCLK sits next to GND.
J2_NETS = ["BCLK", "GND", "+3V3", "DOUT", "LRCLK", "SEL"]

PARTS = [
    # ref, value, symbol, footprint, (x, y, rot) on board, pin->net, schematic (x, y)
    ("MK1", "ICS-43434", "Sensor_Audio:ICS-43434", "InvenSense_ICS-43434-6_3.5x2.65mm", (9.0, 12.0, 0),
     {"1": "LRCLK", "2": "SEL", "3": "GND", "4": "BCLK", "5": "+3V3", "6": "SD_RAW"}, (101.6, 76.2)),
    ("R1", "33R", "Device:R", "R_0603_1608Metric", (8.6, 8.1, 90), {"1": "SD_RAW", "2": "DOUT"}, (88.9, 109.22)),
    ("R2", "100k", "Device:R", "R_0603_1608Metric", (4.6, 8.1, 270), {"1": "SEL", "2": "GND"}, (101.6, 109.22)),
    ("R3", "100k", "Device:R", "R_0603_1608Metric", (10.27, 18.6, 90), {"1": "DOUT", "2": "GND"}, (114.3, 109.22)),
    ("C1", "100nF", "Device:C", "C_0603_1608Metric", (11.0, 8.3, 90), {"1": "+3V3", "2": "GND"}, (127.0, 109.22)),
    ("C2", "1uF", "Device:C", "C_0603_1608Metric", (4.0, 18.6, 90), {"1": "+3V3", "2": "GND"}, (139.7, 109.22)),
    ("J1", "Header_1x06_2.54mm", "Connector_Generic:Conn_01x06", "PinHeader_1x06_P2.54mm_Vertical",
     (15.35, 22.0, 270), {str(i + 1): n for i, n in enumerate(J1_NETS)}, (165.1, 73.66)),
    ("J2", "JST_GH_SM06B-GHS-TB", "Connector_Generic:Conn_01x06", "JST_GH_SM06B-GHS-TB_1x06-1MP_P1.25mm_Horizontal",
     (9.0, 3.3, 180), {str(i + 1): n for i, n in enumerate(J2_NETS)}, (210.82, 73.66)),
    ("H1", "M2", "Mechanical:MountingHole", "MountingHole_2.2mm_M2", (2.1, 13.0, 0), {}, (60.96, 132.08)),
    ("H2", "M2", "Mechanical:MountingHole", "MountingHole_2.2mm_M2", (15.9, 13.0, 0), {}, (76.2, 132.08)),
]

SIG, PWR = 0.25, 0.4

# Routing: (net, layer, width, [points]). Points are (x, y) or ("REF", "pad").
# Top layer fans out to J2; vias drop SEL, LRCLK, DOUT and +3V3 to the bottom layer, which
# nests them around each other to reach J1. BCLK reaches J1 on the top layer under the mic.
TRACKS = [
    # top: mic -> J2
    ("LRCLK", "F", SIG, [("MK1", "1"), (7.125, 9.66), ("J2", "5")]),
    ("SEL", "F", SIG, [("MK1", "2"), (6.9, 11.458), (5.875, 10.43), ("J2", "6")]),
    ("SEL", "F", SIG, [(5.875, 7.275), ("R2", "1")]),
    ("SD_RAW", "F", SIG, [("MK1", "6"), ("R1", "1")]),
    ("DOUT", "F", SIG, [("R1", "2"), (8.375, 6.4), ("J2", "4")]),
    ("DOUT", "F", SIG, [("R1", "2"), (8.0, 6.6)]),
    ("+3V3", "F", PWR, [("MK1", "5"), (9.7, 9.9), (9.7, 6.4), ("J2", "3")]),
    ("+3V3", "F", PWR, [("MK1", "5"), ("C1", "1")]),
    ("GND", "F", PWR, [("C1", "2"), ("J2", "2")]),
    ("BCLK", "F", SIG, [("J2", "1"), (12.125, 6.4), (12.9, 7.2), (12.9, 15.5), (7.73, 15.5), ("J1", "4")]),
    ("BCLK", "F", SIG, [("MK1", "4"), (12.9, 11.458)]),
    # top: parts by J1
    ("DOUT", "F", SIG, [("R3", "1"), ("J1", "3")]),
    ("+3V3", "F", PWR, [("C2", "1"), (2.65, 21.0), ("J1", "6")]),
    # bottom: nested routes down to J1
    ("SEL", "B", SIG, [(5.875, 9.0), (5.875, 4.6), (13.2, 4.6), (13.2, 20.5), ("J1", "1")]),
    ("LRCLK", "B", SIG, [(7.125, 8.0), (7.125, 5.6), (12.4, 5.6), (12.4, 20.5), ("J1", "2")]),
    ("DOUT", "B", SIG, [(8.0, 6.6), (11.3, 6.6), (11.3, 20.5), ("J1", "3")]),
    ("+3V3", "B", PWR, [(9.7, 9.3), (6.8, 12.2), (4.6, 14.4), (4.6, 20.3), ("J1", "6")]),
]
VIAS = [
    ("SEL", (5.875, 9.0)), ("LRCLK", (7.125, 8.0)), ("DOUT", (8.0, 6.6)), ("+3V3", (9.7, 9.3)),
    # GND stitching between the two pours
    ("GND", (7.55, 14.2)), ("GND", (10.45, 14.2)), ("GND", (1.4, 8.0)), ("GND", (1.4, 17.5)),
    ("GND", (16.6, 8.0)), ("GND", (16.6, 17.0)),
]

UUIDS = {}


def uid(key):
    if key not in UUIDS:
        UUIDS[key] = str(uuid.uuid5(uuid.NAMESPACE_URL, f"sentinel-mic/{key}"))
    return UUIDS[key]


# ------------------------------------------------------------------ schematic
def sym_pins(block):
    """Return {number: (x, y, rotation)} pin endpoints from a symbol definition."""
    pins = {}
    for m in re.finditer(r'\(pin \w+ \w+ \(at ([-\d.]+) ([-\d.]+) (\d+)\).*?\(number "([^"]*)"', block, re.S):
        pins[m.group(4)] = (float(m.group(1)), float(m.group(2)), int(m.group(3)))
    return pins


def write_schematic():
    syms = json.load(open(os.path.join(ROOT, "tools", "syms.json")))
    lib_symbols = [block.replace(f'(symbol "{lib_id.split(":")[1]}"', f'(symbol "{lib_id}"', 1)
                   for lib_id, block in syms.items()]
    root = uid("root")
    items = []
    count = {"pwr": 0}

    def label(text, x, y, angle):
        just = "right bottom" if angle in (180, 270) else "left bottom"
        items.append(f'(label "{text}" (at {x:.2f} {y:.2f} {angle}) (fields_autoplaced)\n'
                     f'  (effects (font (size 1.27 1.27)) (justify {just})) (uuid {uid(f"lbl{text}{x}{y}")}))')

    def wire(a, b):
        items.append(f'(wire (pts (xy {a[0]:.2f} {a[1]:.2f}) (xy {b[0]:.2f} {b[1]:.2f}))\n'
                     f'  (stroke (width 0) (type default)) (uuid {uid(f"w{a}{b}")}))')

    def power(lib_id, x, y, angle):
        """Place a power symbol whose pin is at (x, y), pointing towards `angle`."""
        count["pwr"] += 1
        n = count["pwr"]
        ref = f"#FLG{n:02d}" if "FLAG" in lib_id else f"#PWR{n:02d}"
        key = f"pwr{n}"
        rot = (angle - (270 if lib_id == "power:GND" else 90)) % 360
        dx, dy = {0: (3.81, 0), 90: (0, -3.81), 180: (-3.81, 0), 270: (0, 3.81)}[angle]
        items.append(f'''(symbol (lib_id "{lib_id}") (at {x:.2f} {y:.2f} {rot}) (unit 1)
  (in_bom yes) (on_board yes) (dnp no) (uuid {uid(key)})
  (property "Reference" "{ref}" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) hide))
  (property "Value" "{lib_id.split(':')[1]}" (at {x + dx:.2f} {y + dy:.2f} 0) (effects (font (size 1.27 1.27))))
  (property "Footprint" "" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) hide))
  (property "Datasheet" "" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) hide))
  (pin "1" (uuid {uid(key + "p")}))
  (instances (project "{NAME}" (path "/{root}" (reference "{ref}") (unit 1)))))''')

    def attach(net, x, y, angle, stub=0.0):
        """Connect a pin end to a net, extending outward by `stub` mm first."""
        dx, dy = {0: (1, 0), 90: (0, -1), 180: (-1, 0), 270: (0, 1)}[angle]
        if stub:
            end = (x + dx * stub, y + dy * stub)
            wire((x, y), end)
            x, y = end
        if net in ("GND", "+3V3"):
            power(f"power:{net}", x, y, angle)
        else:
            label(net, x, y, angle)

    for ref, value, lib_id, fp, _pos, nets, (sx, sy) in PARTS:
        pins = sym_pins(syms[lib_id])
        items.append(f'''(symbol (lib_id "{lib_id}") (at {sx:.2f} {sy:.2f} 0) (unit 1)
  (in_bom yes) (on_board yes) (dnp no) (uuid {uid(ref)})
  (property "Reference" "{ref}" (at {sx + 2.54:.2f} {sy - 8.89:.2f} 0) (effects (font (size 1.27 1.27)) (justify left)))
  (property "Value" "{value}" (at {sx + 2.54:.2f} {sy - 11.43:.2f} 0) (effects (font (size 1.27 1.27)) (justify left)))
  (property "Footprint" "{NAME}:{fp}" (at {sx:.2f} {sy:.2f} 0) (effects (font (size 1.27 1.27)) hide))
  (property "Datasheet" "" (at {sx:.2f} {sy:.2f} 0) (effects (font (size 1.27 1.27)) hide))
''' + "".join(f'  (pin "{n}" (uuid {uid(ref + "pin" + n)}))\n' for n in pins) +
            f'  (instances (project "{NAME}" (path "/{root}" (reference "{ref}") (unit 1)))))')
        for num, net in nets.items():
            px, py, prot = pins[num]
            outward = (prot + 180) % 360  # pins point from their end into the body
            stub = 0.0
            if ref.startswith("J"):
                stub = 10.16 if net == "+3V3" else 5.08  # stagger the adjacent power symbols
            attach(net, sx + px, sy - py, outward, stub)  # symbol y points up, schematic y points down

    # The rails come in through the connectors, so flag them for ERC (next to C2)
    cx, cy = PARTS[5][6]
    for net, y, angle in (("+3V3", cy - 3.81, 90), ("GND", cy + 3.81, 270)):
        end = (cx + 7.62, y)
        wire((cx, y), end)
        power("power:PWR_FLAG", end[0], end[1], 90 if angle == 90 else 270)

    notes = [
        "ICS-43434 bottom-port MEMS mic breakout for Sentinel Mesh nodes. Board 18 x 24 mm, 2 layers, 1.6 mm.",
        "Sound enters through the 0.5 mm hole on the BOTTOM side. Keep paste and flux out of it.",
        "Two mics share one I2S data line: SEL low = left channel (default, R2), SEL to 3V3 = right channel.",
        "R3 (DOUT pull-down): fit on only ONE board per shared data line.",
        "R1 (33R) damps ringing on long cables. J1 = common breakout pin order. J2 = JST-GH for the carrier.",
    ]
    for i, t in enumerate(notes):
        items.append(f'(text "{t}" (at 50.8 {38.1 + i * 3.81:.2f} 0)\n'
                     f'  (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {uid(f"note{i}")}))')

    sch = f'''(kicad_sch (version 20230121) (generator eeschema)
  (uuid {root})
  (paper "A4")
  (title_block (title "Sentinel Mesh - ICS-43434 mic breakout") (rev "{REV}") (company "Sentinel Mesh"))
  (lib_symbols
{chr(10).join(lib_symbols)}
  )
{chr(10).join(items)}
  (sheet_instances (path "/" (page "1")))
)
'''
    open(os.path.join(ROOT, f"{NAME}.kicad_sch"), "w").write(sch)


# ------------------------------------------------------------------ PCB helpers
def mm(x, y):
    return pcbnew.VECTOR2I(pcbnew.FromMM(OX + x), pcbnew.FromMM(OY + y))


def add_shape(board, shape, layer, width=0.1, **kw):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(shape)
    s.SetLayer(layer)
    s.SetWidth(pcbnew.FromMM(width))
    if shape == pcbnew.SHAPE_T_SEGMENT:
        s.SetStart(mm(*kw["a"]))
        s.SetEnd(mm(*kw["b"]))
    elif shape == pcbnew.SHAPE_T_ARC:
        s.SetArcGeometry(mm(*kw["a"]), mm(*kw["m"]), mm(*kw["b"]))
    elif shape == pcbnew.SHAPE_T_CIRCLE:
        s.SetCenter(mm(*kw["c"]))
        s.SetEnd(mm(kw["c"][0] + kw["r"], kw["c"][1]))
    board.Add(s)


def add_text(board, layer, text, pos, size=0.8, angle=0):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetPosition(mm(*pos))
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(size), pcbnew.FromMM(size)))
    t.SetTextThickness(pcbnew.FromMM(0.15))
    t.SetTextAngle(pcbnew.EDA_ANGLE(angle, pcbnew.DEGREES_T))
    t.SetMirrored(layer == pcbnew.B_SilkS)
    board.Add(t)


def outline(board):
    r, e, seg, arc = CORNER, pcbnew.Edge_Cuts, pcbnew.SHAPE_T_SEGMENT, pcbnew.SHAPE_T_ARC
    k = r * (1 - math.sqrt(0.5))
    add_shape(board, seg, e, a=(r, 0), b=(W - r, 0))
    add_shape(board, seg, e, a=(W, r), b=(W, H - r))
    add_shape(board, seg, e, a=(W - r, H), b=(r, H))
    add_shape(board, seg, e, a=(0, H - r), b=(0, r))
    add_shape(board, arc, e, a=(W - r, 0), m=(W - k, k), b=(W, r))
    add_shape(board, arc, e, a=(W, H - r), m=(W - k, H - k), b=(W - r, H))
    add_shape(board, arc, e, a=(r, H), m=(k, H - k), b=(0, H - r))
    add_shape(board, arc, e, a=(0, r), m=(k, k), b=(r, 0))


def chain(points):
    p = pcbnew.SHAPE_LINE_CHAIN()
    for x, y in points:
        p.Append(mm(x, y))
    p.SetClosed(True)
    return p


def add_pour(board, net, layer, inset=0.3):
    z = pcbnew.ZONE(board)
    z.SetLayer(layer)
    z.SetNet(net)
    z.Outline().AddOutline(chain([(inset, inset), (W - inset, inset), (W - inset, H - inset), (inset, H - inset)]))
    z.SetLocalClearance(pcbnew.FromMM(0.25))
    z.SetMinThickness(pcbnew.FromMM(0.2))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(pcbnew.FromMM(0.25))
    z.SetThermalReliefSpokeWidth(pcbnew.FromMM(0.3))
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    board.Add(z)


def add_port_keepout(board, centre, radius):
    """No tracks or vias near the sound port on either layer; copper pour is still allowed."""
    z = pcbnew.ZONE(board)
    z.SetIsRuleArea(True)
    z.SetDoNotAllowTracks(True)
    z.SetDoNotAllowVias(True)
    z.SetDoNotAllowCopperPour(False)
    z.SetDoNotAllowPads(False)
    z.SetDoNotAllowFootprints(False)
    layers = pcbnew.LSET()
    layers.AddLayer(pcbnew.F_Cu)
    layers.AddLayer(pcbnew.B_Cu)
    z.SetLayerSet(layers)
    z.Outline().AddOutline(chain([(centre[0] + radius * math.cos(a * math.pi / 8),
                                   centre[1] + radius * math.sin(a * math.pi / 8)) for a in range(16)]))
    z.SetZoneName("sound-port keepout")
    board.Add(z)


def build_board():
    path = os.path.join(ROOT, f"{NAME}.kicad_pcb")
    board = pcbnew.NewBoard(path)
    ds = board.GetDesignSettings()
    nc = ds.m_NetSettings.m_DefaultNetClass
    nc.SetClearance(pcbnew.FromMM(0.2))
    nc.SetTrackWidth(pcbnew.FromMM(SIG))
    nc.SetViaDiameter(pcbnew.FromMM(0.6))
    nc.SetViaDrill(pcbnew.FromMM(0.3))
    ds.m_MinClearance = pcbnew.FromMM(0.15)
    ds.m_TrackMinWidth = pcbnew.FromMM(0.15)
    ds.m_ViasMinSize = pcbnew.FromMM(0.5)
    ds.m_MinThroughDrill = pcbnew.FromMM(0.3)
    ds.m_CopperEdgeClearance = pcbnew.FromMM(0.3)
    ds.m_HoleClearance = pcbnew.FromMM(0.25)
    ds.SetBoardThickness(pcbnew.FromMM(1.6))

    nets = {}
    for n in ["GND", "+3V3", "BCLK", "LRCLK", "DOUT", "SEL", "SD_RAW"]:
        nets[n] = pcbnew.NETINFO_ITEM(board, n)
        board.Add(nets[n])

    outline(board)
    pads = {}
    for ref, value, _lib_id, fp_name, (x, y, rot), pin_nets, _s in PARTS:
        fp = pcbnew.FootprintLoad(LIB, fp_name)
        fp.SetFPID(pcbnew.LIB_ID(NAME, fp_name))
        fp.SetReference(ref)
        fp.SetValue(value)
        fp.SetPosition(mm(x, y))
        fp.SetOrientation(pcbnew.EDA_ANGLE(rot, pcbnew.DEGREES_T))
        fp.SetPath(pcbnew.KIID_PATH(f"/{uid(ref)}"))
        for pad in fp.Pads():
            if pad.GetNumber() in pin_nets:
                pad.SetNet(nets[pin_nets[pad.GetNumber()]])
                p = pad.GetPosition()
                pads[(ref, pad.GetNumber())] = (pcbnew.ToMM(p.x) - OX, pcbnew.ToMM(p.y) - OY)
        fp.Value().SetVisible(False)
        rt = fp.Reference()
        rt.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(0.8), pcbnew.FromMM(0.8)))
        rt.SetTextThickness(pcbnew.FromMM(0.15))
        board.Add(fp)

    # reference text: on silk where there is room, otherwise fab layer only
    refs = {"MK1": (9.0, 14.65, 0), "R2": (3.2, 8.1, 90), "R3": (11.7, 18.6, 90), "C2": (5.4, 18.6, 90),
            "J1": (9.0, 19.9, 0), "J2": (1.3, 3.3, 90)}
    for fp in board.GetFootprints():
        r = fp.GetReference()
        if r in refs:
            x, y, a = refs[r]
            fp.Reference().SetPosition(mm(x, y))
            fp.Reference().SetTextAngle(pcbnew.EDA_ANGLE(a, pcbnew.DEGREES_T))
        else:
            fp.Reference().SetLayer(pcbnew.F_Fab)

    # tracks and vias
    def pt(p):
        return pads[p] if isinstance(p[0], str) else p

    for net, layer, width, points in TRACKS:
        lyr = pcbnew.F_Cu if layer == "F" else pcbnew.B_Cu
        pts = [pt(p) for p in points]
        for a, b in zip(pts, pts[1:]):
            t = pcbnew.PCB_TRACK(board)
            t.SetStart(mm(*a))
            t.SetEnd(mm(*b))
            t.SetWidth(pcbnew.FromMM(width))
            t.SetLayer(lyr)
            t.SetNet(nets[net])
            board.Add(t)
    for net, (x, y) in VIAS:
        v = pcbnew.PCB_VIA(board)
        v.SetPosition(mm(x, y))
        v.SetWidth(pcbnew.FromMM(0.6))
        v.SetDrill(pcbnew.FromMM(0.3))
        v.SetNet(nets[net])
        board.Add(v)

    # sound port: keepout plus a ring and label on the back
    port = pads[("MK1", "3")][0] - 0.6625, pads[("MK1", "3")][1]
    add_port_keepout(board, port, 1.1)
    # keep tracks out from under M2 screw heads and washers
    for ref in ("H1", "H2"):
        x, y = next(p[4][:2] for p in PARTS if p[0] == ref)
        add_port_keepout(board, (x, y), 2.4)
    add_shape(board, pcbnew.SHAPE_T_CIRCLE, pcbnew.B_SilkS, 0.15, c=port, r=1.4)
    add_text(board, pcbnew.B_SilkS, "SOUND", (port[0], port[1] + 2.4))
    add_text(board, pcbnew.B_SilkS, f"SENTINEL MIC {REV}", (9.0, 2.3))
    for i, t in enumerate(J1_SILK):
        add_text(board, pcbnew.B_SilkS, t, (15.35 - i * 2.54, 19.3), angle=90)

    add_pour(board, nets["GND"], pcbnew.F_Cu)
    add_pour(board, nets["GND"], pcbnew.B_Cu)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    pcbnew.SaveBoard(path, board)
    return path


def drc(path):
    board = pcbnew.LoadBoard(path)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    pcbnew.SaveBoard(path, board)
    report = os.path.join(ROOT, "tools", "drc.rpt")
    pcbnew.WriteDRCReport(board, report, pcbnew.EDA_UNITS_MILLIMETRES, True)
    return open(report).read()


if __name__ == "__main__":
    write_schematic()
    print(drc(build_board()))
