"""Generate the Sentinel Mesh roadmap page (HTML) from the same data as the workbook."""
import html
import sys
from decimal import ROUND_HALF_UP, Decimal

import data

# Default output is artifact-ready (no <html>/<head> of its own). --standalone wraps it for opening straight in a browser.
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
STANDALONE = "--standalone" in sys.argv
OUT = ARGS[0] if ARGS else "sentinel-roadmap.html"
FX, VAT = 0.75, 0.20  # same defaults as the workbook's Overview tab


def money(x):
    return Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def line_total(it):
    t = it["qty"] * it["unit"] + it["fixed"]
    if it["cur"] == "USD":
        t *= FX
    if it["vat"] == "Y":
        t *= 1 + VAT
    return money(t)


def gbp(x, dp=2):
    x = Decimal(x)
    if dp == 0:
        return f"£{x.quantize(Decimal('1'), rounding=ROUND_HALF_UP):,}"
    return f"£{x:,.2f}"


E = html.escape
BY_ID = {it["id"]: it for it in data.S}
LT = {it["id"]: line_total(it) for it in data.S}
codes = [p[0] for p in data.PHASES]
planned = {c: sum((LT[i["id"]] for i in data.S if i["phase"] == c and i["count"] == "Y"), Decimal("0")) for c in codes}
optional = {c: sum((LT[i["id"]] for i in data.S if i["phase"] == c and i["count"] == "N"), Decimal("0")) for c in codes}
running, acc = {}, Decimal("0")
for c in codes:
    acc += planned[c]
    running[c] = acc
core = sum(planned[c] for c in ("1a", "1b", "1c", "2a", "2b", "2c"))
mic_board = (LT["2c-02"] + LT["2c-03"] + LT["2c-04"]) / Decimal(BY_ID["2c-03"]["qty"])
g = lambda i: Decimal(str(BY_ID[i]["unit"]))
node = (g("2c-01") + 4 * mic_board + g("1a-01") + Decimal(str(BY_ID["1a-01"]["fixed"])) / 3
        + g("2c-05") + Decimal(str(BY_ID["2c-05"]["fixed"])) / 2 + g("2c-06") + g("2c-07") + g("2c-08") + g("2c-09")
        + g("2c-10") / 2 + g("2c-11") + g("2c-13") + g("2c-12") + g("2c-14") + g("2c-15") + g("2c-16"))
basket_1a = [i for i in data.S if i["phase"] == "1a" and i["count"] == "Y"]

SHORT = {
    "0": "Foundations", "1a": "Bench pipeline", "1b": "Hearing", "1c": "Seeing", "2a": "Complete node 1",
    "2b": "Field-ready node 1", "2c": "Perimeter", "3": "Upgrades", "4": "Deployment-grade",
}
GATES = {  # exit test of each phase, short form, shown between stations
    "0": "Plan agreed, mic board verified",
    "1a": "Test-tone stream under 1% loss for 10 min; RFD868 bursts seen",
    "1b": "4 mics live; bearing within 15° at 5-10 m",
    "1c": "Your drone at 50 m by sound + camera; under 1 false alarm/h",
    "2a": "Friend/foe test matrix passes",
    "2b": "8 h outdoors unattended; ranges measured",
    "2c": "Positions within 10-20 m of GPS; every crossing logged",
    "3": "Each upgrade beats the baseline on a measured number",
}
STATE = {"0": "done", "1a": "now"}

LANES = [
    ("RF sensing", "868 MHz · 2.4 GHz · 5.8 GHz", {
        "1a": "CC1101 sweeps 863-870 MHz; your RFD868 is the test transmitter",
        "2a": "+ CC2500 2.4 GHz, RX5808 5.8 GHz, Remote ID, E22 beacon receiver",
        "2b": "GPS time stamp on every reading",
        "2c": "Same radios on 3 nodes: signal-strength trilateration",
        "3": "4-sector 5.8 GHz direction; tinySA wideband to 5.3 GHz",
        "4": "Second RFD868 for a multi-km backhaul"}),
    ("Hearing", "4 × ICS-43434, 48 kHz", {
        "1a": "Generated 4-channel test tone over Wi-Fi",
        "1b": "Mic boards on a 15 cm tetrahedron; direction (GCC-PHAT); drone classifier v0",
        "1c": "Audio bearing tells the camera where to look",
        "2a": "Moved to the P4's I2S/TDM ports",
        "2b": "Windshields; outdoor ranges measured",
        "2c": "Rev B boards on nodes 2-3: bearing triangulation",
        "3": "EM272 analog array (quiet sites only)",
        "4": "Audio model runs on the node (ESP-DL)"}),
    ("Seeing", "IMX415 4K, USB to the laptop", {
        "1a": "Camera tool v0 on your phone or webcam",
        "1c": "IMX415: 1080p60 detection, 4K HEVC recording, YOLO drone/bird",
        "2a": "Optional MG90S pan-tilt cueing",
        "2b": "Range tests at 25-200 m",
        "2c": "Control-post camera confirms tracks",
        "3": "IP camera per node over PoE; zoom + thermal optional",
        "4": "Pi 5 + Hailo only if vision must run on the node"}),
    ("Friend / foe", "Ed25519-signed beacon", {
        "0": "Rules proven in the simulation",
        "2a": "Signed beacon on your drone (XIAO + Wio-SX1262 + L76K); replay counter; Remote ID is a claim only",
        "2c": "Beacon GPS track calibrates each node's heading"}),
    ("Fusion + dashboard", "MQTT · tracks · perimeter", {
        "0": "Simulation: fusion, labels, perimeter",
        "1a": "Live RF, audio and camera on the dashboard",
        "1b": "Audio bearings on the map",
        "1c": "One track per drone from RF + audio + vision",
        "2a": "Friend / Hostile / Neutral / Unknown labels",
        "2b": "Heartbeat + node-offline alerts",
        "2c": "Triangulation + perimeter crossings (1 s debounce)",
        "3": "Camera cueing from tracks",
        "4": "Alerts arrive without Wi-Fi"}),
    ("Node + power", "brain, enclosure, power", {
        "0": "Classic ESP32 (owned)",
        "1a": "Classic ESP32 on 2.4 GHz Wi-Fi, USB power",
        "2a": "ESP32-P4 with a 5 GHz uplink; classic ESP32 reused",
        "2b": "Power bank, IP65 box, 2 m stand",
        "2c": "Three identical nodes, one firmware image",
        "3": "PoE for IP cameras; carrier PCB",
        "4": "LiFePO4 + solar; hardened enclosures"}),
    ("Custom PCBs", "KiCad → JLCPCB", {
        "0": "Mic board rev A designed + verified",
        "1b": "Rev A built: 4 assembled boards",
        "2b": "Rev B designed (C1 at the ground ring)",
        "2c": "Rev B built: 8 boards",
        "3": "Node carrier + beacon PCBs"}),
    ("Data + ML", "recordings → models", {
        "1a": "Recording pipeline: WAV + JSON",
        "1b": "Public drone audio + your bench-motor recordings",
        "1c": "Sky negatives + own-drone positives; YOLO fine-tune",
        "2a": "Labelled friend/foe tests",
        "2b": "Range and uptime logs",
        "2c": "Multi-node dataset; open-source release",
        "3": "Before/after numbers for each upgrade",
        "4": "72-hour unattended logs"}),
]


def step(c):
    st = STATE.get(c, "")
    tag = {"done": '<span class="tag done">Done</span>', "now": '<span class="tag now">You are here</span>'}.get(st, "")
    spend = "no spend" if planned[c] == 0 else gbp(planned[c], 0)
    exit_ = ""
    if c in GATES:
        exit_ = (f'<div class="exit"><span class="diamond" aria-hidden="true"></span>'
                 f'<p class="exit-text"><b>Exit test</b>{E(GATES[c])}</p></div>')
    return (f'<li class="step {st}" style="--tint: var(--p{c})">'
            f'<a href="#phase-{c}" class="st-link"><span class="st-code">{E(c)}</span>'
            f'<span class="st-name">{E(SHORT[c])}</span><span class="st-spend">{spend}</span>{tag}</a>{exit_}</li>')


chain = [step(c) for c in codes]

# capability lanes matrix
head = "".join(f'<th scope="col" style="--tint: var(--p{c})"><span class="mx-code">{E(c)}</span>'
               f'<span class="mx-name">{E(SHORT[c])}</span></th>' for c in codes)
rows = []
for name, sub, cells in LANES:
    started = False
    tds = []
    for c in codes:
        if c in cells:
            started = True
            tds.append(f'<td class="add"><span>{E(cells[c])}</span></td>')
        elif started:
            tds.append('<td class="carry" aria-label="carries on"></td>')
        else:
            tds.append('<td class="none"></td>')
    rows.append(f'<tr><th scope="row"><span class="lane">{E(name)}</span><span class="lane-sub">{E(sub)}</span></th>{"".join(tds)}</tr>')
matrix = f'<table class="matrix"><thead><tr><th scope="col" class="corner">Capability</th>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>'

# spend chart (horizontal bars, one series; upgrades de-emphasised)
mx = max(planned.values())
step = 200
top = ((int(mx) // step) + 1) * step
ticks = list(range(0, top + 1, step))
bars = []
for c in codes:
    v = planned[c]
    frac = float(v) / top
    kind = "up" if c in ("3", "4") else "core"
    label = "no spend" if v == 0 else gbp(v)
    tip = f"{SHORT[c]}|{gbp(v)}|{gbp(optional[c])}|{gbp(running[c])}"
    bars.append(
        f'<div class="bar-row"><span class="bar-label"><b>{E(c)}</b> {E(SHORT[c])}</span>'
        f'<span class="bar-track"><span class="bar {kind}" style="width:calc((100% - 70px) * {frac:.4f})" tabindex="0" data-tip="{E(tip)}" '
        f'aria-label="Phase {E(c)}: {E(label)} planned, {E(gbp(optional[c]))} optional, running total {E(gbp(running[c]))}"></span>'
        f'<span class="bar-value">{E(label)}</span></span></div>')
grid = "".join(f'<span class="tick{" minor" if k % 2 else ""}" style="left:calc((100% - 70px) * {t / top:.4f})">{gbp(t, 0)}</span>'
               for k, t in enumerate(ticks))
glines = "".join(f'<span class="{"minor" if k % 2 else ""}" style="left:calc((100% - 70px) * {t / top:.4f})"></span>'
                 for k, t in enumerate(ticks))
table_rows = "".join(f"<tr><th scope=\"row\">{E(c)} {E(SHORT[c])}</th><td>{gbp(planned[c])}</td><td>{gbp(optional[c])}</td>"
                     f"<td>{gbp(running[c])}</td></tr>" for c in codes)


def items_html(c):
    counted = [i for i in data.S if i["phase"] == c and i["count"] == "Y"]
    opt = [i for i in data.S if i["phase"] == c and i["count"] == "N"]
    if not counted and not opt:
        return '<p class="muted">Nothing to buy. Uses what you already own.</p>'
    lis = "".join(f'<li><span class="iid">{E(i["id"])}</span><span class="iname">{E(i["item"])}</span>'
                  f'<span class="iprice">{gbp(LT[i["id"]])}</span></li>' for i in counted)
    out = f'<ul class="items">{lis}</ul>' if counted else ""
    if opt:
        out += ('<p class="opt"><b>Only if needed:</b> ' + "; ".join(f'{E(i["item"])} ({gbp(LT[i["id"]])})' for i in opt) + "</p>")
    return out


cards = []
for code, name, when, status in data.PHASES:
    d = data.ROADMAP[code]
    st = STATE.get(code, "")
    badge = {"done": '<span class="tag done">Done</span>', "now": '<span class="tag now">You are here</span>'}.get(st, "")
    spend = "No spend" if planned[code] == 0 else f"{gbp(planned[code])} planned"
    if optional[code]:
        spend += f" · {gbp(optional[code])} optional"
    meta = when if planned[code] == 0 else f"{when} · {spend} · running total {gbp(running[code])}"
    cards.append(f"""
<article class="card" id="phase-{E(code)}" style="--tint: var(--p{code})">
  <header class="card-head">
    <span class="card-code">{E(code)}</span>
    <div class="card-title"><h3>{E(name)}</h3><p class="card-meta">{E(meta)}</p></div>
    {badge}
  </header>
  <div class="card-body"><div class="card-main"><p class="card-goal">{E(d['goal'])}</p>
  <dl class="facts">
    <dt>Builds on</dt><dd>{E(d['builds_on'])}</dd>
    <dt>Adds</dt><dd>{E(d['adds'])}</dd>
    <dt>Builds</dt><dd>{E(d['builds'])}</dd>
    <dt class="gate-dt">Exit test</dt><dd class="gate-dd">{E(d['gate'])}</dd>
    <dt>Unlocks</dt><dd>{E(d['unlocks'])}</dd>
    <dt>Evidence</dt><dd>{E(d['evidence'])}</dd>
  </dl></div>
  <div class="buy"><h4>What you buy</h4>{items_html(code)}</div></div>
</article>""")

basket_li = "".join(f'<li>{E(i["item"].split(" (")[0])}<span>{gbp(LT[i["id"]])}</span></li>' for i in basket_1a)

page = f"""<title>Sentinel Mesh Roadmap</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=Source+Sans+3:wght@400;600;700&display=swap">
<style>
/* Layout: a mission plan. Thesis + figures, then the gate chain (how phases link), the capability lanes
   (how each phase builds on the last), spend by phase, then one dossier card per phase. */
:root {{
  --bg: #f2f4f5; --surface: #fbfcfc; --sunken: #e8ecee; --ink: #10191f; --ink-2: #45525b; --muted: #5f6c75;
  --line: #d7dee2; --line-strong: #b9c3c9; --accent: #1f5fbf; --series-1: #2a78d6; --deemph: #b3bbc1;
  --gate: #935600; --gate-wash: #fbefd9; --done: #1d7a44; --done-wash: #ddf2e3; --now: #1f5fbf; --now-wash: #dcebfa;
  --add-bg: #e9f1fb; --add-line: #bcd3ef; --carry: #a9c4e6;
  --p0: #e7e9ec; --p1a: #dcebfa; --p1b: #ddf2e3; --p1c: #fcefd6; --p2a: #e9e1f8; --p2b: #d9f0ef; --p2c: #fadde1; --p3: #e6e8ea; --p4: #f3ebdd;
  --font-display: "Barlow Semi Condensed", "Arial Narrow", "Helvetica Neue", sans-serif;
  --font-body: "Source Sans 3", "Segoe UI", system-ui, -apple-system, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  --radius: 10px;
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    --bg: #0d1317; --surface: #141c21; --sunken: #1a242a; --ink: #e6edf0; --ink-2: #b1bec5; --muted: #93a0a8;
    --line: #26323a; --line-strong: #3a4852; --accent: #79aef2; --series-1: #3987e5; --deemph: #4b565e;
    --gate: #e8a94c; --gate-wash: #2d2313; --done: #5ccb8a; --done-wash: #17291f; --now: #79aef2; --now-wash: #182a3e;
    --add-bg: #172638; --add-line: #2a4466; --carry: #34557e;
    --p0: #1d2329; --p1a: #172a3d; --p1b: #182c21; --p1c: #33281a; --p2a: #272140; --p2b: #162f2e; --p2c: #3a1f27; --p3: #23282c; --p4: #31291d;
    color-scheme: dark;
  }}
}}
:root[data-theme="dark"] {{
  --bg: #0d1317; --surface: #141c21; --sunken: #1a242a; --ink: #e6edf0; --ink-2: #b1bec5; --muted: #93a0a8;
  --line: #26323a; --line-strong: #3a4852; --accent: #79aef2; --series-1: #3987e5; --deemph: #4b565e;
  --gate: #e8a94c; --gate-wash: #2d2313; --done: #5ccb8a; --done-wash: #17291f; --now: #79aef2; --now-wash: #182a3e;
  --add-bg: #172638; --add-line: #2a4466; --carry: #34557e;
  --p0: #1d2329; --p1a: #172a3d; --p1b: #182c21; --p1c: #33281a; --p2a: #272140; --p2b: #162f2e; --p2c: #3a1f27; --p3: #23282c; --p4: #31291d;
  color-scheme: dark;
}}
* {{ box-sizing: border-box; }}
body {{ background: var(--bg); color: var(--ink); font: 400 15px/1.55 var(--font-body); }}
.wrap {{ max-width: 1240px; margin: 0 auto; padding-block: 28px 56px;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px));
  display: grid; gap: 44px; }}
a {{ color: var(--accent); }}
a:focus-visible, .bar:focus-visible, .st-link:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 4px; }}
h1, h2, h3, h4 {{ font-family: var(--font-display); text-wrap: balance; margin: 0; letter-spacing: 0.005em; }}
h2 {{ font-size: 26px; font-weight: 700; }}
.eyebrow {{ font: 500 12px/1.3 var(--font-mono); letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); margin: 0; }}
.section-head {{ display: grid; gap: 6px; max-width: 70ch; }}
.section-head p {{ margin: 0; color: var(--ink-2); }}
.muted {{ color: var(--muted); }}

/* hero */
.hero {{ display: grid; gap: 18px; }}
.hero h1 {{ font-size: clamp(32px, 5.2vw, 56px); line-height: 1.02; font-weight: 700; max-width: 18ch; }}
.hero .lede {{ margin: 0; max-width: 64ch; font-size: 17px; color: var(--ink-2); }}
.figures {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }}
.fig {{ background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 14px 16px; display: grid; gap: 4px; align-content: start; min-width: 0; }}
.fig .label {{ font-size: 13px; color: var(--ink-2); }}
.fig .value {{ font: 600 30px/1.1 var(--font-body); }}
.fig .note {{ font-size: 13px; color: var(--muted); }}
.fig ul {{ list-style: none; margin: 6px 0 0; padding: 0; display: grid; gap: 2px; font-size: 13px; color: var(--ink-2); }}
.fig li {{ display: flex; justify-content: space-between; gap: 8px; }}
.fig li span {{ font-variant-numeric: tabular-nums; color: var(--ink); }}

/* gate chain: one column per phase, exit test under each card, diamond on the connector */
.chain {{ list-style: none; margin: 0; padding: 4px 0 0; display: grid; grid-template-columns: repeat(9, minmax(0, 1fr)); gap: 0 24px; }}
.step {{ position: relative; display: grid; grid-template-rows: auto 1fr; gap: 10px; min-width: 0; }}
.step:not(:last-child)::after {{ content: ""; position: absolute; top: 31px; right: -24px; width: 24px; height: 2px; background: var(--line-strong); }}
.st-link {{ display: grid; gap: 3px; align-content: start; text-decoration: none; color: var(--ink); background: var(--surface);
  border: 1px solid var(--line); border-radius: var(--radius); padding: 10px 11px; min-width: 0; }}
.st-link:hover {{ border-color: var(--line-strong); }}
.st-code {{ font: 600 13px/1 var(--font-mono); background: var(--tint); color: var(--ink); border-radius: 6px; padding: 4px 6px; justify-self: start; }}
.st-name {{ font: 600 17px/1.12 var(--font-display); margin-top: 5px; }}
.st-spend {{ font: 400 12.5px/1.3 var(--font-mono); color: var(--ink-2); font-variant-numeric: tabular-nums; }}
.step.now .st-link {{ border-color: var(--now); box-shadow: 0 0 0 1px var(--now); }}
.tag {{ font: 600 11px/1 var(--font-body); letter-spacing: 0.04em; text-transform: uppercase; border-radius: 999px; padding: 4px 8px; justify-self: start; margin-top: 5px; white-space: nowrap; }}
.tag.done {{ background: var(--done-wash); color: var(--done); }}
.tag.now {{ background: var(--now-wash); color: var(--now); }}
.diamond {{ position: absolute; top: 25px; right: -19px; width: 10px; height: 10px; transform: rotate(45deg); background: var(--gate); border: 2px solid var(--bg); z-index: 1; }}
.exit-text {{ margin: 0; font-size: 12.5px; line-height: 1.38; color: var(--ink-2); }}
.exit-text b {{ display: block; font: 600 10.5px/1.3 var(--font-mono); letter-spacing: 0.07em; text-transform: uppercase; color: var(--gate); margin-bottom: 3px; }}
.chain-key {{ display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 13px; color: var(--ink-2); margin: 0; }}
.chain-key span {{ display: inline-flex; align-items: center; gap: 8px; }}
.chain-key i {{ width: 9px; height: 9px; transform: rotate(45deg); background: var(--gate); display: inline-block; }}

/* matrix */
.scroll {{ overflow-x: auto; border: 1px solid var(--line); border-radius: var(--radius); background: var(--surface); }}
.matrix {{ border-collapse: separate; border-spacing: 0; width: 100%; min-width: 1180px; font-size: 13px; line-height: 1.35; }}
.matrix th, .matrix td {{ border-bottom: 1px solid var(--line); padding: 10px 10px; vertical-align: top; text-align: left; }}
.matrix thead th {{ position: sticky; top: 0; background: var(--surface); font-weight: 600; border-bottom: 1px solid var(--line-strong); }}
.matrix thead th .mx-code {{ display: inline-block; font: 600 12px/1 var(--font-mono); background: var(--tint); border-radius: 5px; padding: 4px 6px; }}
.matrix thead th .mx-name {{ display: block; font: 600 14px/1.15 var(--font-display); margin-top: 6px; color: var(--ink-2); }}
.matrix .corner {{ font: 600 12px/1.2 var(--font-mono); letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); vertical-align: bottom; }}
.matrix tbody th {{ position: sticky; left: 0; background: var(--surface); width: 150px; min-width: 150px; border-right: 1px solid var(--line); z-index: 1; }}
.matrix thead th:first-child {{ position: sticky; left: 0; z-index: 2; border-right: 1px solid var(--line); }}
.lane {{ display: block; font: 700 16px/1.15 var(--font-display); }}
.lane-sub {{ display: block; font: 400 11.5px/1.3 var(--font-mono); color: var(--muted); margin-top: 3px; }}
.matrix td {{ width: 115px; min-width: 115px; }}
.matrix td.add span {{ display: block; background: var(--add-bg); border: 1px solid var(--add-line); border-radius: 6px; padding: 6px 7px; }}
.matrix td.carry {{ position: relative; }}
.matrix td.carry::before {{ content: ""; position: absolute; left: 0; right: 0; top: 22px; height: 2px; background: var(--carry); }}
.matrix tbody tr:last-child th, .matrix tbody tr:last-child td {{ border-bottom: 0; }}
.mx-key {{ display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 13px; color: var(--ink-2); margin: 0; }}
.mx-key span {{ display: inline-flex; align-items: center; gap: 8px; }}
.mx-key .k-add {{ width: 22px; height: 14px; border-radius: 4px; background: var(--add-bg); border: 1px solid var(--add-line); }}
.mx-key .k-carry {{ width: 22px; height: 2px; background: var(--carry); }}

/* spend chart */
.chart {{ background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 18px 18px 14px; display: grid; gap: 10px; position: relative; }}
.chart-legend {{ display: flex; flex-wrap: wrap; gap: 8px 20px; font-size: 13px; color: var(--ink-2); margin: 0; }}
.chart-legend span {{ display: inline-flex; align-items: center; gap: 8px; }}
.chart-legend i {{ width: 14px; height: 10px; border-radius: 0 3px 3px 0; display: inline-block; }}
.axis, .bar-row {{ display: grid; grid-template-columns: minmax(120px, 210px) minmax(0, 1fr); gap: 12px; align-items: center; }}
.axis .track {{ position: relative; height: 16px; grid-column: 2; }}
.tick {{ position: absolute; top: 0; transform: translateX(-50%); font: 400 11.5px/1 var(--font-mono); color: var(--muted); font-variant-numeric: tabular-nums; white-space: nowrap; }}
.tick:first-child {{ transform: none; }}
.bars {{ display: grid; gap: 6px; position: relative; }}
.bars .gridlines {{ position: absolute; inset: 0; pointer-events: none; display: grid; grid-template-columns: minmax(120px, 210px) minmax(0, 1fr); gap: 12px; }}
.bars .gridlines .g {{ position: relative; }}
.bars .gridlines .g span {{ position: absolute; top: 0; bottom: 0; border-left: 1px solid var(--line); }}
.bar-label {{ font-size: 13.5px; color: var(--ink-2); line-height: 1.25; }}
.bar-label b {{ font: 600 12px/1 var(--font-mono); color: var(--ink); margin-right: 4px; }}
.bar-track {{ position: relative; display: flex; align-items: center; gap: 8px; height: 26px; min-width: 0; }}
.bar {{ display: block; flex: none; height: 18px; border-radius: 0 4px 4px 0; min-width: 2px; cursor: default; position: relative; z-index: 1; }}
.bar.core {{ background: var(--series-1); }}
.bar.up {{ background: var(--deemph); }}
.bar:hover {{ filter: brightness(1.08); }}
.bar-value {{ font: 500 12.5px/1 var(--font-mono); color: var(--ink); font-variant-numeric: tabular-nums; white-space: nowrap; position: relative; z-index: 1; }}
.tooltip {{ position: absolute; pointer-events: none; background: var(--ink); color: var(--bg); border-radius: 8px; padding: 8px 10px; font-size: 12.5px; line-height: 1.4; min-width: 170px; z-index: 5; }}
.tooltip b {{ display: block; font: 600 15px/1.2 var(--font-body); }}
.tooltip .t-row {{ display: flex; justify-content: space-between; gap: 12px; font-variant-numeric: tabular-nums; }}
details.table-view summary {{ cursor: pointer; font-size: 13px; color: var(--accent); }}
details.table-view table {{ border-collapse: collapse; margin-top: 8px; font-size: 13px; width: 100%; max-width: 620px; }}
details.table-view th, details.table-view td {{ border-bottom: 1px solid var(--line); padding: 6px 8px; text-align: right; font-variant-numeric: tabular-nums; }}
details.table-view th:first-child, details.table-view thead th:first-child {{ text-align: left; }}

/* phase cards */
.cards {{ display: grid; grid-template-columns: minmax(0, 1fr); gap: 16px; }}
.card {{ background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 18px 18px 16px; display: grid; gap: 12px; min-width: 0; scroll-margin-top: 16px; }}
.card-head {{ display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 12px; align-items: start; }}
.card-code {{ font: 600 16px/1 var(--font-mono); background: var(--tint); border-radius: 8px; padding: 9px 9px; min-width: 42px; text-align: center; }}
.card-title h3 {{ font-size: 21px; line-height: 1.15; font-weight: 700; }}
.card-meta {{ margin: 4px 0 0; font: 400 12.5px/1.4 var(--font-mono); color: var(--muted); font-variant-numeric: tabular-nums; }}
.card .tag {{ margin-top: 2px; }}
.card-body {{ display: grid; grid-template-columns: minmax(0, 1.7fr) minmax(0, 1fr); gap: 24px; align-items: start; }}
.card-main {{ display: grid; gap: 12px; min-width: 0; }}
.buy {{ min-width: 0; }}
.card-goal {{ margin: 0; font-size: 16px; font-weight: 600; max-width: 70ch; }}
.facts {{ display: grid; grid-template-columns: 92px minmax(0, 1fr); gap: 6px 12px; margin: 0; font-size: 14px; }}
.facts dt {{ font: 600 11.5px/1.6 var(--font-mono); letter-spacing: 0.05em; text-transform: uppercase; color: var(--muted); }}
.facts dd {{ margin: 0; color: var(--ink-2); }}
.facts .gate-dt {{ color: var(--gate); }}
.facts .gate-dd {{ color: var(--ink); background: var(--gate-wash); border-radius: 6px; padding: 4px 8px; margin-left: -8px; }}
.buy h4 {{ font: 600 11.5px/1.6 var(--font-mono); letter-spacing: 0.05em; text-transform: uppercase; color: var(--muted); margin-bottom: 4px; }}
.items {{ list-style: none; margin: 0; padding: 0; display: grid; font-size: 13.5px; }}
.items li {{ display: grid; grid-template-columns: 46px minmax(0, 1fr) auto; gap: 8px; padding: 5px 0; border-top: 1px solid var(--line); }}
.iid {{ font: 400 12px/1.5 var(--font-mono); color: var(--muted); }}
.iname {{ color: var(--ink); }}
.iprice {{ font: 500 12.5px/1.5 var(--font-mono); font-variant-numeric: tabular-nums; }}
.opt {{ margin: 8px 0 0; font-size: 13px; color: var(--muted); }}
.opt b {{ color: var(--ink-2); font-weight: 600; }}

/* notes */
.notes {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
.note-box {{ background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 16px 18px; min-width: 0; }}
.note-box h3 {{ font-size: 19px; margin-bottom: 8px; }}
.note-box ul {{ margin: 0; padding-left: 18px; display: grid; gap: 6px; color: var(--ink-2); font-size: 14.5px; }}
footer {{ font-size: 13px; color: var(--muted); display: grid; gap: 4px; }}
footer p {{ margin: 0; max-width: 80ch; }}

@media (max-width: 1100px) {{
  .chain {{ display: flex; flex-direction: column; gap: 0; }}
  .step {{ grid-template-rows: none; gap: 0; }}
  .step:not(:last-child)::after {{ display: none; }}
  .st-link {{ grid-template-columns: auto minmax(0, 1fr) auto; align-items: center; column-gap: 12px; padding: 10px 12px; }}
  .st-name {{ margin-top: 0; }}
  .st-link .tag {{ grid-column: 2 / 4; margin-top: 2px; }}
  .exit {{ position: relative; padding: 12px 0 14px 46px; }}
  .exit::before {{ content: ""; position: absolute; left: 24px; top: 0; bottom: 0; width: 2px; background: var(--line-strong); }}
  .diamond {{ top: 50%; right: auto; left: 18px; transform: translateY(-50%) rotate(45deg); }}
  .exit-text {{ max-width: 60ch; }}
}}
@media (max-width: 980px) {{
  .figures {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .notes {{ grid-template-columns: minmax(0, 1fr); }}
  .card-body {{ grid-template-columns: minmax(0, 1fr); gap: 14px; }}
}}
@media (max-width: 720px) {{
  .axis, .bar-row, .bars .gridlines {{ grid-template-columns: minmax(84px, 118px) minmax(0, 1fr); gap: 8px; }}
  .bar-label {{ font-size: 12.5px; }}
  .tick.minor, .bars .gridlines .g span.minor {{ display: none; }}
  .matrix tbody th {{ width: 112px; min-width: 112px; }}
  .lane {{ font-size: 15px; }}
  .facts {{ grid-template-columns: minmax(0, 1fr); gap: 2px; }}
  .facts dd {{ margin-bottom: 8px; }}
  .facts .gate-dd {{ margin-left: 0; }}
}}
@media (max-width: 420px) {{ .figures {{ grid-template-columns: minmax(0, 1fr); }} }}
@media (prefers-reduced-motion: reduce) {{ * {{ scroll-behavior: auto !important; transition: none !important; }} }}
</style>

<main class="wrap">
  <section class="hero" aria-labelledby="hero-title">
    <p class="eyebrow">Sentinel Mesh · drone detection network · build roadmap · 28 Oct 2026</p>
    <h1 id="hero-title">Buy the next part only when the last one works.</h1>
    <p class="lede">Nine phases take one bench node to a three-node perimeter that tells your own signed drone from everything else.
      Every phase ends in a test you can measure. Passing it unlocks the next purchase, so money never runs ahead of proof.</p>
    <div class="figures">
      <div class="fig"><span class="label">Order now (phase 1a)</span><span class="value">{gbp(planned['1a'])}</span>
        <ul>{basket_li}</ul></div>
      <div class="fig"><span class="label">To finish the core project (1a to 2c)</span><span class="value">{gbp(core, 0)}</span>
        <span class="note">Three working nodes, friend/foe, perimeter. Spread over six gates.</span></div>
      <div class="fig"><span class="label">One finished node</span><span class="value">{gbp(node, 0)}</span>
        <span class="note">Brain, 4 mics, 4 radios, GPS, box, stand, power.</span></div>
      <div class="fig"><span class="label">Phase 1 exit test</span><span class="value">50 m</span>
        <span class="note">Your drone detected by sound and camera, under 1 false alarm per hour.</span></div>
    </div>
  </section>

  <section aria-labelledby="chain-title" style="display:grid; gap:12px;">
    <div class="section-head"><p class="eyebrow">How the phases link</p><h2 id="chain-title">A chain of gates</h2>
      <p>Each diamond is an exit test. Nothing on the right gets bought until the test on its left passes. Tap a phase to jump to its card.</p></div>
    <ol class="chain">{''.join(chain)}</ol>
    <p class="chain-key"><span><i></i> Gate: the test that must pass first</span><span>Spend shown is the planned spend for that phase</span></p>
  </section>

  <section aria-labelledby="lanes-title" style="display:grid; gap:12px;">
    <div class="section-head"><p class="eyebrow">How each phase builds on the last</p><h2 id="lanes-title">Capability lanes</h2>
      <p>Read across a row to see one capability grow. A filled cell is what that phase adds; a line means the capability carries on unchanged into the next phase.</p></div>
    <div class="scroll" tabindex="0" aria-label="Capability lanes table, scrolls sideways">{matrix}</div>
    <p class="mx-key"><span><i class="k-add"></i> Added in this phase</span><span><i class="k-carry"></i> Carries on from an earlier phase</span></p>
  </section>

  <section aria-labelledby="spend-title" style="display:grid; gap:12px;">
    <div class="section-head"><p class="eyebrow">Where the money goes</p><h2 id="spend-title">Spend by phase</h2>
      <p>Planned spend per phase (lines counted in the workbook). Phase 1 is small on purpose; the bigger buys come only after the single-node tests pass.</p></div>
    <figure class="chart" style="margin:0" id="chart">
      <p class="chart-legend"><span><i style="background:var(--series-1)"></i> Core project, phases 1a to 2c</span>
        <span><i style="background:var(--deemph)"></i> Upgrades, bought only if a measured gap needs them</span></p>
      <div class="axis"><span></span><div class="track">{grid}</div></div>
      <div class="bars"><div class="gridlines" aria-hidden="true"><span></span><div class="g">{glines}</div></div>{''.join(bars)}</div>
      <details class="table-view"><summary>Show as a table</summary>
        <table><thead><tr><th scope="col">Phase</th><th scope="col">Planned</th><th scope="col">Optional extras</th><th scope="col">Running total</th></tr></thead>
        <tbody>{table_rows}</tbody></table></details>
      <div class="tooltip" id="tip" hidden></div>
    </figure>
  </section>

  <section aria-labelledby="cards-title" style="display:grid; gap:12px;">
    <div class="section-head"><p class="eyebrow">Phase by phase</p><h2 id="cards-title">What each phase adds, builds and proves</h2>
      <p>IDs (like 1a-01) match the Shopping List tab of the workbook, where every line has its link, exact part and status.</p></div>
    <div class="cards">{''.join(cards)}</div>
  </section>

  <section class="notes" aria-label="Changes and open decisions">
    <div class="note-box"><h3>Corrected since the chat</h3><ul>
      <li>Phase 1a comes to {gbp(planned['1a'])}, not about £37: the silicone wire kit is £13.99.</li>
      <li>The UK CAA Operator ID costs £11.79 a year. Earlier I said it was free; only the Flyer ID is free.</li>
      <li>The JLCPCB mic boards come to about {gbp(planned['1b'] - LT['1b-05'] - LT['1b-06'], 0)} including UK VAT, not about £50.</li>
      <li>The ESP32-P4 can come out of today's basket: your classic ESP32 covers phase 1, and the P4 joins at 2a.</li>
    </ul></div>
    <div class="note-box"><h3>Still yours to decide</h3><ul>
      <li>GPS: a £10 module with a PPS pin instead of the SparkFun board saves about £35 per node.</li>
      <li>Cameras: until phase 3, the perimeter uses audio + RF at every node and one camera at the control post.</li>
      <li>The classic ESP32 stays in use at 2a as a Remote ID sniffer or bench test beacon.</li>
      <li>Phases 3 and 4 are optional: the award project is complete at the end of 2c.</li>
    </ul></div>
  </section>

  <footer>
    <p>Figures come from Sentinel-Mesh-Plan.xlsx (28 Oct 2026) at US$1 = £0.75 and 20% VAT on JLCPCB orders. Rows marked "Estimate" in the workbook are guesses: check prices before you buy.</p>
    <p>Fusion and friend/foe logic: <a href="https://claude.ai/artifact/LrZQNmFB3AewDVWKh6xna2" target="_blank" rel="noopener">Sentinel Mesh simulation</a>.</p>
  </footer>
</main>

<script>
(function () {{
  var chart = document.getElementById('chart');
  var tip = document.getElementById('tip');
  if (!chart || !tip) return;
  function show(bar, x, y) {{
    var parts = (bar.getAttribute('data-tip') || '').split('|');
    tip.textContent = '';
    var b = document.createElement('b'); b.textContent = parts[1]; tip.appendChild(b);
    var n = document.createElement('div'); n.textContent = parts[0]; n.style.opacity = '0.8'; tip.appendChild(n);
    [['Optional extras', parts[2]], ['Running total', parts[3]]].forEach(function (r) {{
      var row = document.createElement('div'); row.className = 't-row';
      var a = document.createElement('span'); a.textContent = r[0];
      var v = document.createElement('span'); v.textContent = r[1];
      row.appendChild(a); row.appendChild(v); tip.appendChild(row);
    }});
    tip.hidden = false;
    var cr = chart.getBoundingClientRect();
    var tw = tip.offsetWidth, th = tip.offsetHeight;
    var left = Math.min(Math.max(8, x - cr.left + 14), cr.width - tw - 8);
    var top = y - cr.top - th - 10;
    if (top < 8) top = y - cr.top + 18;
    tip.style.left = left + 'px'; tip.style.top = top + 'px';
  }}
  chart.querySelectorAll('.bar').forEach(function (bar) {{
    bar.addEventListener('pointermove', function (e) {{ show(bar, e.clientX, e.clientY); }});
    bar.addEventListener('pointerleave', function () {{ tip.hidden = true; }});
    bar.addEventListener('focus', function () {{ var r = bar.getBoundingClientRect(); show(bar, r.right, r.top + r.height / 2); }});
    bar.addEventListener('blur', function () {{ tip.hidden = true; }});
  }});
}})();
</script>
"""

if STANDALONE:
    page = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + page.replace("<main", "</head>\n<body>\n<main", 1) + "\n</body>\n</html>\n")
open(OUT, "w").write(page)
print("wrote", OUT, "| 1a", planned["1a"], "| core", core, "| node", round(node, 2), "| running", running["4"])
