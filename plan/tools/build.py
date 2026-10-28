"""Build Sentinel-Mesh-Plan.xlsx from data.py."""
import math
import sys
from urllib.parse import urlparse

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

import data

OUT = sys.argv[1] if len(sys.argv) > 1 else "Sentinel-Mesh-Plan.xlsx"

FONT = "Arial"
INK = "1F2328"
MUTED = "5B6470"
INPUT_BLUE = "0000FF"
LINK_BLUE = "0563C1"
HEADER_FILL = PatternFill("solid", fgColor="1F2937")
ASSUME_FILL = PatternFill("solid", fgColor="FFFF00")
TOTAL_FILL = PatternFill("solid", fgColor="EEF1F4")
THIN = Side(style="thin", color="D0D5DB")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
PHASE_FILL = {
    "0": "E7E9EC", "1a": "DCEBFA", "1b": "DDF2E3", "1c": "FCEFD6", "2a": "E9E1F8",
    "2b": "D9F0EF", "2c": "FADDE1", "3": "ECECEC", "4": "F3EBDD",
}
STATUS_FILL = {
    "In basket": "FFF2CC", "Ordered": "DDEBF7", "Arrived": "E2EFDA", "Tested OK": "C6EFCE", "Dropped": "EDEDED",
    "Done": "C6EFCE", "Doing": "DDEBF7", "Blocked": "F8CBAD",
}
FX = "Overview!$C$5"
VAT = "Overview!$C$6"
SL = "'Shopping List'"

wb = Workbook()


def font(bold=False, italic=False, size=10, color=INK, underline=None):
    return Font(name=FONT, bold=bold, italic=italic, size=size, color=color, underline=underline)


def set_widths(ws, widths):
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


def header(ws, row, labels):
    for c, label in enumerate(labels, start=1):
        cell = ws.cell(row=row, column=c, value=label)
        cell.font = font(bold=True, color="FFFFFF")
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = BORDER
    ws.row_dimensions[row].height = 42


def body(cell, wrap=True, bold=False, color=INK, italic=False, align="left"):
    cell.font = font(bold=bold, color=color, italic=italic)
    cell.alignment = Alignment(wrap_text=wrap, vertical="top", horizontal=align)
    cell.border = BORDER


def link(cell, url, text=None):
    if not url:
        return
    host = urlparse(url).netloc.replace("www.", "")
    if text is None:
        text = host + (" (search)" if "/s?k=" in url or "/search" in url or "/w/" in url else "") + " ↗"
    cell.value = text
    cell.hyperlink = url
    cell.font = font(color=LINK_BLUE, underline="single")
    cell.alignment = Alignment(wrap_text=True, vertical="top")
    cell.border = BORDER


def fit_rows(ws, first, last, widths, min_h=15):
    """Approximate row heights for wrapped text (Excel doesn't auto-fit rows written by openpyxl)."""
    for r in range(first, last + 1):
        lines = 1
        for c, w in enumerate(widths, start=1):
            v = ws.cell(row=r, column=c).value
            if v is None or (isinstance(v, str) and v.startswith("=")):
                continue
            text = str(v)
            chars = max(w * 1.15, 1)
            n = sum(max(1, math.ceil(len(part) / chars)) for part in text.split("\n"))
            lines = max(lines, n)
        ws.row_dimensions[r].height = max(min_h, 13.5 * lines + 3)


def title(ws, text, sub, span):
    ws["A1"] = text
    ws["A1"].font = font(bold=True, size=15)
    ws["A2"] = sub
    ws["A2"].font = font(italic=True, color=MUTED)
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=span)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=span)
    ws.row_dimensions[1].height = 24
    ws.row_dimensions[2].height = 30


def status_rules(ws, rng, col_letter, first_row, statuses):
    for s in statuses:
        if s in STATUS_FILL:
            ws.conditional_formatting.add(
                rng, FormulaRule(formula=[f'${col_letter}{first_row}="{s}"'], fill=PatternFill("solid", fgColor=STATUS_FILL[s])))


# ======================= Overview =======================
ov = wb.active
ov.title = "Overview"
set_widths(ov, [9, 46, 34, 16, 16, 16, 16, 13])
title(ov, "Sentinel Mesh: plan, shopping list and roadmap",
      "Built from our whole project chat (25-28 Oct 2026) and your basket screenshots. Totals are live formulas: change quantities, prices or "
      "statuses on the Shopping List tab and every total updates.", 8)

ov["A4"] = "Assumptions (yellow cells: edit these)"
ov["A4"].font = font(bold=True, size=11)
assumptions = [
    ("US$ to £ exchange rate", 0.75, "0.00", "JLCPCB quotes in US$. Check today's rate and change it here."),
    ("UK VAT rate", 0.20, "0%", "JLCPCB and DigiKey add UK VAT at checkout (rows marked +VAT = Y). Amazon and The Pi Hut prices already include it."),
    ("Prices captured", "25-28 Oct 2026", None, "From your baskets and listings where possible. Rows marked 'Estimate' are my best guess: check before buying."),
]
for i, (label, val, fmt, note) in enumerate(assumptions):
    r = 5 + i
    ov.cell(row=r, column=1, value=label).font = font(bold=True)
    ov.cell(row=r, column=1).alignment = Alignment(vertical="top")
    ov.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    c = ov.cell(row=r, column=3, value=val)
    c.font = font(color=INPUT_BLUE, bold=True)
    c.fill = ASSUME_FILL
    c.alignment = Alignment(horizontal="center", vertical="top")
    c.border = BORDER
    if fmt:
        c.number_format = fmt
    n = ov.cell(row=r, column=4, value=note)
    n.font = font(color=MUTED, italic=True)
    n.alignment = Alignment(wrap_text=True, vertical="top")
    ov.merge_cells(start_row=r, start_column=4, end_row=r, end_column=8)
    ov.row_dimensions[r].height = 28
ov["C5"].comment = Comment("Assumption: about 0.75 GBP per USD (late 2026). Not a quoted rate.", "Sentinel Mesh")

ov["A9"] = "Budget by phase"
ov["A9"].font = font(bold=True, size=11)
header(ov, 10, ["Phase", "Name", "Buy when", "Planned spend (£)", "Optional extras (£)", "Running total (£)", "Ordered so far (£)", "Lines left to buy"])
first_phase_row = 11
for i, (code, name, when, status) in enumerate(data.PHASES):
    r = first_phase_row + i
    a = ov.cell(row=r, column=1, value=code)
    body(a, bold=True, align="center")
    a.fill = PatternFill("solid", fgColor=PHASE_FILL[code])
    body(ov.cell(row=r, column=2, value=name))
    body(ov.cell(row=r, column=3, value=when))
    f = {
        4: f'=SUMIFS({SL}!$K:$K,{SL}!$B:$B,$A{r},{SL}!$L:$L,"Y")',
        5: f'=SUMIFS({SL}!$K:$K,{SL}!$B:$B,$A{r},{SL}!$L:$L,"N")',
        6: f"=SUM($D${first_phase_row}:D{r})",
        7: (f'=SUMIFS({SL}!$K:$K,{SL}!$B:$B,$A{r},{SL}!$U:$U,"Ordered")'
            f'+SUMIFS({SL}!$K:$K,{SL}!$B:$B,$A{r},{SL}!$U:$U,"Arrived")'
            f'+SUMIFS({SL}!$K:$K,{SL}!$B:$B,$A{r},{SL}!$U:$U,"Tested OK")'),
        8: (f'=COUNTIFS({SL}!$B:$B,$A{r},{SL}!$L:$L,"Y",{SL}!$U:$U,"To buy")'
            f'+COUNTIFS({SL}!$B:$B,$A{r},{SL}!$L:$L,"Y",{SL}!$U:$U,"In basket")'),
    }
    for col, formula in f.items():
        c = ov.cell(row=r, column=col, value=formula)
        body(c, align="right")
        c.number_format = "£#,##0.00;-£#,##0.00;-" if col < 8 else "0"
    ov.row_dimensions[r].height = 28
last_phase_row = first_phase_row + len(data.PHASES) - 1
rows_by_code = {code: first_phase_row + i for i, (code, *_rest) in enumerate(data.PHASES)}
summary = [
    ("Core project: phases 1a to 2c", f"=SUM(D{rows_by_code['1a']}:D{rows_by_code['2c']})",
     f"=SUM(E{rows_by_code['1a']}:E{rows_by_code['2c']})"),
    ("Upgrades + deployment: phases 3 and 4", f"=SUM(D{rows_by_code['3']}:D{rows_by_code['4']})",
     f"=SUM(E{rows_by_code['3']}:E{rows_by_code['4']})"),
    ("Everything", f"=SUM(D{first_phase_row}:D{last_phase_row})", f"=SUM(E{first_phase_row}:E{last_phase_row})"),
]
for i, (label, fd, fe) in enumerate(summary):
    r = last_phase_row + 1 + i
    ov.cell(row=r, column=1, value=label)
    ov.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    for col in range(1, 9):
        c = ov.cell(row=r, column=col)
        c.fill = TOTAL_FILL
        c.border = BORDER
        c.font = font(bold=True)
    for col, formula in ((4, fd), (5, fe)):
        c = ov.cell(row=r, column=col, value=formula)
        c.number_format = "£#,##0.00;-£#,##0.00;-"
        c.alignment = Alignment(horizontal="right")
core_row = last_phase_row + 1
note_r = last_phase_row + 4
ov.cell(row=note_r, column=1, value=(
    "Planned spend counts lines with 'Count in total?' = Y. Optional extras are the N lines (things to buy only if a test shows you need them). "
    "Phases 3 and 4 are upgrades: the Edinburgh Award project is complete at the end of 2c."))
ov.cell(row=note_r, column=1).font = font(italic=True, color=MUTED)
ov.cell(row=note_r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ov.merge_cells(start_row=note_r, start_column=1, end_row=note_r, end_column=8)
ov.row_dimensions[note_r].height = 30

r0 = note_r + 2
ov.cell(row=r0, column=1, value="Order now (phase 1a)").font = font(bold=True, size=11)
header(ov, r0 + 1, ["ID", "Item", "Status", "Qty", "Line total (£)", "Counted?", "", ""])
oa = [x for x in data.S if x["phase"] == "1a"]
for i, item in enumerate(oa):
    r = r0 + 2 + i
    iid = item["id"]
    body(ov.cell(row=r, column=1, value=iid), align="center")
    body(ov.cell(row=r, column=2, value=f'=INDEX({SL}!$D:$D,MATCH($A{r},{SL}!$A:$A,0))'))
    body(ov.cell(row=r, column=3, value=f'=INDEX({SL}!$U:$U,MATCH($A{r},{SL}!$A:$A,0))'))
    body(ov.cell(row=r, column=4, value=f'=INDEX({SL}!$F:$F,MATCH($A{r},{SL}!$A:$A,0))'), align="right")
    c = ov.cell(row=r, column=5, value=f'=INDEX({SL}!$K:$K,MATCH($A{r},{SL}!$A:$A,0))')
    body(c, align="right")
    c.number_format = "£#,##0.00"
    body(ov.cell(row=r, column=6, value=f'=INDEX({SL}!$L:$L,MATCH($A{r},{SL}!$A:$A,0))'), align="center")
    ov.row_dimensions[r].height = 30
r = r0 + 2 + len(oa)
ov.cell(row=r, column=2, value="Phase 1a total (counted lines)")
c = ov.cell(row=r, column=5, value=f"=D{rows_by_code['1a']}")
c.number_format = "£#,##0.00"
for col in range(1, 9):
    ov.cell(row=r, column=col).fill = TOTAL_FILL
    ov.cell(row=r, column=col).font = font(bold=True)
    ov.cell(row=r, column=col).border = BORDER
r += 1
ov.cell(row=r, column=1, value=(
    "Your basket also has the ESP32-P4-NANO (£24.99, listed under 2a: your classic ESP32 covers phase 1) and the Anker charger "
    "(personal, not counted)."))
ov.cell(row=r, column=1).font = font(italic=True, color=MUTED)
ov.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
ov.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)
ov.row_dimensions[r].height = 30

r += 2
ov.cell(row=r, column=1, value="How to use this workbook").font = font(bold=True, size=11)
guide = [
    ("Shopping List", "One row per thing to buy, in phase order. Blue text = yours to edit: Qty, Unit price, Count in total?, Status. "
                      "Set Status as things move (To buy, In basket, Ordered, Arrived, Tested OK, Dropped)."),
    ("Roadmap", "What each phase adds, what it builds on, and the test that must pass before you spend on the next one."),
    ("Build Tasks", "The firmware, laptop, ML, PCB and evidence tasks per phase, with dependencies."),
    ("Node BOM", "What one finished phase-2 node contains and costs (pulls prices from the Shopping List)."),
    ("Everything Discussed", "Every part or option that came up in the chat and where it ended up (planned, optional, dropped, rejected)."),
    ("Owned", "What you already have and what each thing does in the project."),
    ("Decisions", "Every decision with alternatives, reasons and cost effect: ready-made evidence for the Edinburgh Award."),
]
for i, (tab, text) in enumerate(guide):
    rr = r + 1 + i
    ov.cell(row=rr, column=1, value=tab).font = font(bold=True)
    ov.cell(row=rr, column=2, value=text).font = font()
    ov.cell(row=rr, column=2).alignment = Alignment(wrap_text=True, vertical="top")
    ov.merge_cells(start_row=rr, start_column=2, end_row=rr, end_column=8)
    ov.cell(row=rr, column=1).alignment = Alignment(vertical="top", wrap_text=True)
    ov.row_dimensions[rr].height = 28
ov.column_dimensions["A"].width = 12
ov.freeze_panes = "A4"
ov.sheet_view.showGridLines = False

# ======================= Shopping List =======================
sl = wb.create_sheet("Shopping List")
cols = ["ID", "Phase", "Area", "Item", "Exact part / what to look for", "Qty", "Unit price", "Cur", "Delivery / fixed fee",
        "+VAT at checkout?", "Line total (£)", "Count in total?", "Priority", "Buy when", "Why it's needed", "Supplier", "Link",
        "Alt link", "Price basis", "Check on arrival", "Status"]
widths = [7, 6, 10, 32, 48, 6, 10, 6, 10, 9, 11, 9, 10, 24, 38, 16, 20, 20, 22, 32, 11]
set_widths(sl, widths)
title(sl, "Shopping list: everything to buy, in phase order",
      "Blue text = yours to edit. 'Count in total?' Y adds a line to its phase total (Overview tab); grey rows are optional. "
      "US$ lines convert at the Overview rate; '+VAT at checkout' adds UK VAT for sellers that charge it at checkout.", 12)
header(sl, 4, cols)
first = 5
for i, it in enumerate(data.S):
    r = first + i
    vals = [it["id"], it["phase"], it["area"], it["item"], it["spec"], it["qty"], it["unit"], it["cur"], it["fixed"], it["vat"],
            None, it["count"], it["priority"], it["when"], it["why"], it["supplier"], None, None, it["basis"], it["check"], it["status"]]
    for c, v in enumerate(vals, start=1):
        cell = sl.cell(row=r, column=c, value=v)
        body(cell)
    # formulas + formats
    k = sl.cell(row=r, column=11,
                value=(f'=IF(F{r}="",0,ROUND((F{r}*G{r}+I{r})*IF(H{r}="USD",{FX},1)*IF(J{r}="Y",1+{VAT},1),2))'))
    body(k, align="right")
    k.number_format = "£#,##0.00;-£#,##0.00;£0.00"
    for c in (7, 9):
        sl.cell(row=r, column=c).number_format = "#,##0.00;-#,##0.00;-"
        sl.cell(row=r, column=c).alignment = Alignment(horizontal="right", vertical="top")
    sl.cell(row=r, column=6).alignment = Alignment(horizontal="center", vertical="top")
    for c in (6, 7, 8, 9, 10, 12, 21):
        sl.cell(row=r, column=c).font = font(color=INPUT_BLUE)
    for c in (8, 10, 12):
        sl.cell(row=r, column=c).alignment = Alignment(horizontal="center", vertical="top")
    sl.cell(row=r, column=1).font = font(bold=True)
    for c in (1, 2):
        sl.cell(row=r, column=c).fill = PatternFill("solid", fgColor=PHASE_FILL[it["phase"]])
    sl.cell(row=r, column=2).alignment = Alignment(horizontal="center", vertical="top")
    link(sl.cell(row=r, column=17), it["link"])
    link(sl.cell(row=r, column=18), it["alt"])
    if not it["alt"]:
        body(sl.cell(row=r, column=18, value=""))
last = first + len(data.S) - 1
fit_rows(sl, first, last, widths)
# totals row under the table
tr = last + 2
sl.cell(row=tr, column=4, value="Total of counted lines (all phases)").font = font(bold=True)
c = sl.cell(row=tr, column=11, value=f'=SUMIFS(K{first}:K{last},L{first}:L{last},"Y")')
c.font = font(bold=True)
c.number_format = "£#,##0.00"
sl.cell(row=tr + 1, column=4, value="Total of optional lines").font = font(bold=True)
c = sl.cell(row=tr + 1, column=11, value=f'=SUMIFS(K{first}:K{last},L{first}:L{last},"N")')
c.font = font(bold=True)
c.number_format = "£#,##0.00"
for rr in (tr, tr + 1):
    for col in range(1, len(cols) + 1):
        sl.cell(row=rr, column=col).fill = TOTAL_FILL

dv_yn = DataValidation(type="list", formula1='"Y,N"', allow_blank=True)
dv_cur = DataValidation(type="list", formula1='"GBP,USD"', allow_blank=True)
dv_pri = DataValidation(type="list", formula1='"Must,Should,Optional,If not owned,-"', allow_blank=True)
dv_st = DataValidation(type="list", formula1='"To buy,In basket,Ordered,Arrived,Tested OK,Dropped"', allow_blank=True)
for dv in (dv_yn, dv_cur, dv_pri, dv_st):
    sl.add_data_validation(dv)
for dv, col in ((dv_yn, "J"), (dv_yn, "L"), (dv_cur, "H"), (dv_pri, "M"), (dv_st, "U")):
    dv.add(f"{col}{first}:{col}{last + 40}")
rng = f"A{first}:U{last}"
sl.conditional_formatting.add(rng, FormulaRule(formula=[f'$L{first}="N"'], font=Font(name=FONT, color="8A8F98", italic=True)))
status_rules(sl, f"U{first}:U{last}", "U", first, ["In basket", "Ordered", "Arrived", "Tested OK", "Dropped"])
sl.freeze_panes = "E5"
sl.auto_filter.ref = f"A4:U{last}"
sl.sheet_view.zoomScale = 90
id_row = {it["id"]: first + i for i, it in enumerate(data.S)}

# ======================= Roadmap =======================
rm = wb.create_sheet("Roadmap")
rcols = ["Phase", "Name", "Status", "Goal", "Builds on", "Adds (hardware)", "Builds (firmware / software)",
         "Exit test (must pass before you buy the next phase)", "Unlocks", "Edinburgh Award evidence", "Planned spend (£)", "Running total (£)"]
rwidths = [7, 22, 10, 28, 28, 36, 44, 36, 26, 28, 12, 12]
set_widths(rm, rwidths)
title(rm, "Roadmap: each phase builds on the last",
      "Spend only moves forward when the previous phase's exit test passes. Spend columns pull from the Shopping List.", 12)
header(rm, 4, rcols)
for i, (code, name, when, status) in enumerate(data.PHASES):
    r = 5 + i
    d = data.ROADMAP[code]
    vals = [code, name, status, d["goal"], d["builds_on"], d["adds"], d["builds"], d["gate"], d["unlocks"], d["evidence"]]
    for c, v in enumerate(vals, start=1):
        body(rm.cell(row=r, column=c, value=v), bold=(c in (1, 2)))
    rm.cell(row=r, column=1).fill = PatternFill("solid", fgColor=PHASE_FILL[code])
    rm.cell(row=r, column=1).alignment = Alignment(horizontal="center", vertical="top")
    k = rm.cell(row=r, column=11, value=f'=SUMIFS({SL}!$K:$K,{SL}!$B:$B,$A{r},{SL}!$L:$L,"Y")')
    body(k, align="right")
    k.number_format = "£#,##0.00;-£#,##0.00;-"
    l = rm.cell(row=r, column=12, value=f"=SUM($K$5:K{r})")
    body(l, align="right")
    l.number_format = "£#,##0.00;-£#,##0.00;-"
fit_rows(rm, 5, 5 + len(data.PHASES) - 1, rwidths)
rm.freeze_panes = "C5"
rm.sheet_view.zoomScale = 90

# ======================= Build Tasks =======================
bt = wb.create_sheet("Build Tasks")
tcols = ["ID", "Phase", "Workstream", "Task", "Depends on", "Done when", "Status"]
twidths = [8, 7, 12, 70, 18, 36, 10]
set_widths(bt, twidths)
title(bt, "Build tasks: what to make in each phase",
      "Hardware is only half of each phase. 'Gate' dependencies are the exit tests on the Roadmap tab. Status (blue) is yours to update.", 7)
header(bt, 4, tcols)
for i, t in enumerate(data.TASKS):
    r = 5 + i
    for c, v in enumerate(t, start=1):
        body(bt.cell(row=r, column=c, value=v))
    bt.cell(row=r, column=2).fill = PatternFill("solid", fgColor=PHASE_FILL[t[1]])
    bt.cell(row=r, column=2).alignment = Alignment(horizontal="center", vertical="top")
    bt.cell(row=r, column=7).font = font(color=INPUT_BLUE)
tlast = 5 + len(data.TASKS) - 1
fit_rows(bt, 5, tlast, twidths)
dv_ts = DataValidation(type="list", formula1='"To do,Doing,Done,Blocked"', allow_blank=True)
bt.add_data_validation(dv_ts)
dv_ts.add(f"G5:G{tlast + 40}")
status_rules(bt, f"G5:G{tlast}", "G", 5, ["Done", "Doing", "Blocked"])
bt.freeze_panes = "D5"
bt.auto_filter.ref = f"A4:G{tlast}"

# ======================= Node BOM =======================
nb = wb.create_sheet("Node BOM")
ncols = ["Part", "Qty per node", "Unit cost (£)", "Cost per node (£)", "Priced from", "Notes"]
nwidths = [44, 11, 13, 15, 12, 56]
set_widths(nb, nwidths)
title(nb, "One finished phase-2 node: parts and cost",
      "Prices pull from the Shopping List by ID, so they follow any change you make there. Node 1 uses rev A mic boards; this shows the rev B build.", 6)
header(nb, 4, ncols)


def idx(col, iid):
    return f'INDEX({SL}!${col}:${col},MATCH("{iid}",{SL}!$A:$A,0))'


bom = [
    ("Waveshare ESP32-P4-NANO-WIFI6-DB", 1, f"={idx('G','2c-01')}", "2c-01", "Brain + 5 GHz uplink."),
    ("ICS-43434 mic board (rev B, JLC-assembled)", 4,
     f"=({idx('K','2c-02')}+{idx('K','2c-03')}+{idx('K','2c-04')})/{idx('F','2c-03')}", "2c-02 to 04",
     "Whole rev B order (incl. VAT) divided by boards assembled."),
    ("Ebyte E07-900M10S (CC1101, 868 MHz scanner)", 1, f"={idx('G','1a-01')}+{idx('I','1a-01')}/{idx('F','1a-01')}", "1a-01",
     "All three were bought in phase 1a (delivery shared)."),
    ("Ebyte E22-900M22S (SX1262, beacons + LoRa)", 1, f"={idx('G','2c-05')}+{idx('I','2c-05')}/{idx('F','2c-05')}", "2c-05", ""),
    ("868 MHz antenna + IPEX pigtail", 2, f"={idx('G','2c-06')}/2", "2c-06", "Half a Nelawya kit each."),
    ("RX5808 5.8 GHz receiver (SPI)", 1, f"={idx('G','2c-07')}", "2c-07", ""),
    ("5.8 GHz omni antenna", 1, f"={idx('G','2c-08')}", "2c-08", ""),
    ("CC2500 2.4 GHz module + antenna", 1, f"={idx('G','2c-09')}", "2c-09", ""),
    ("IPEX to SMA-female pigtail", 2, f"={idx('G','2c-10')}/4", "2c-10", "A quarter of a 4-pack each."),
    ("GPS module with PPS", 1, f"={idx('G','2c-11')}", "2c-11", ""),
    ("Tetrahedron mic frame", 1, f"={idx('G','2c-13')}", "2c-13", ""),
    ("Mic windshields (set)", 1, f"={idx('G','2c-12')}", "2c-12", ""),
    ("IP65 box + glands", 1, f"={idx('G','2c-14')}", "2c-14", ""),
    ("2 m stand", 1, f"={idx('G','2c-15')}", "2c-15", ""),
    ("20,000 mAh power bank", 1, f"={idx('G','2c-16')}", "2c-16", ""),
]
for i, (part, q, f_unit, src, note) in enumerate(bom):
    r = 5 + i
    body(nb.cell(row=r, column=1, value=part))
    c = nb.cell(row=r, column=2, value=q)
    body(c, align="center", color=INPUT_BLUE)
    c = nb.cell(row=r, column=3, value=f_unit)
    body(c, align="right")
    c.number_format = "£#,##0.00"
    c = nb.cell(row=r, column=4, value=f"=B{r}*C{r}")
    body(c, align="right")
    c.number_format = "£#,##0.00"
    body(nb.cell(row=r, column=5, value=src), align="center")
    body(nb.cell(row=r, column=6, value=note))
blast = 5 + len(bom) - 1
r = blast + 1
nb.cell(row=r, column=1, value="Cost per node")
c = nb.cell(row=r, column=4, value=f"=SUM(D5:D{blast})")
c.number_format = "£#,##0.00"
nb.cell(row=r + 1, column=1, value="Three nodes (parts only)")
c = nb.cell(row=r + 1, column=4, value=f"=D{r}*3")
c.number_format = "£#,##0.00"
for rr in (r, r + 1):
    for col in range(1, 7):
        cell = nb.cell(row=rr, column=col)
        cell.fill = TOTAL_FILL
        cell.font = font(bold=True)
        cell.border = BORDER
r += 3
nb.cell(row=r, column=1, value="Bought once and shared by all nodes").font = font(bold=True, size=11)
header(nb, r + 1, ["Item", "", "", "Cost (£)", "Priced from", "Notes"])
nb.merge_cells(start_row=r + 1, start_column=1, end_row=r + 1, end_column=3)
shared = [
    ("IMX415 4K USB camera + 12 mm lens (at the control post)", f"={idx('K','1c-01')}+{idx('K','1c-02')}", "1c-01, 1c-02",
     "Per-node cameras come in phase 3 (IP cameras + PoE)."),
    ("Friendly beacon (XIAO + Wio-SX1262 + L76K GNSS)", f"={idx('K','2a-04')}+{idx('K','2a-05')}", "2a-04, 2a-05", "Rides on your drone."),
    ("M2 nylon hardware kit", f"={idx('K','1b-06')}", "1b-06", "Enough for every node."),
    ("30 AWG silicone wire kit", f"={idx('K','1a-03')}", "1a-03", ""),
    ("Laptop, router, RFD868, USB-TTL, tools", "=0", "Owned", "See the Owned tab."),
]
for i, (item, f_cost, src, note) in enumerate(shared):
    rr = r + 2 + i
    body(nb.cell(row=rr, column=1, value=item))
    nb.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=3)
    c = nb.cell(row=rr, column=4, value=f_cost)
    body(c, align="right")
    c.number_format = "£#,##0.00"
    body(nb.cell(row=rr, column=5, value=src), align="center")
    body(nb.cell(row=rr, column=6, value=note))
fit_rows(nb, 5, blast, nwidths)
nb.freeze_panes = "A5"

# ======================= Everything Discussed =======================
ed = wb.create_sheet("Everything Discussed")
ecols = ["#", "Item", "Area", "First discussed", "Status", "Where it is now", "Why / decision", "Price seen", "Link"]
ewidths = [5, 46, 13, 11, 16, 18, 52, 16, 22]
set_widths(ed, ewidths)
title(ed, "Everything we discussed",
      "Every part, board and option from the chat, including the ones we rejected and why. 'Where it is now' points to a Shopping List ID or tab.", 9)
header(ed, 4, ecols)
ED_FILL = {"Owned": "E2EFDA", "In basket": "FFF2CC", "Planned": "DDEBF7", "Recommended": "DDEBF7", "Done": "C6EFCE",
           "Rejected": "F8CBAD", "Dropped": "EDEDED", "Optional": "F2F2F2"}
for i, (item, area, when, status, where, why, price, url) in enumerate(data.E):
    r = 5 + i
    vals = [i + 1, item, area, when, status, where, why, price, None]
    for c, v in enumerate(vals, start=1):
        body(ed.cell(row=r, column=c, value=v))
    ed.cell(row=r, column=1).alignment = Alignment(horizontal="center", vertical="top")
    key = status.split(" (")[0]
    if key in ED_FILL:
        ed.cell(row=r, column=5).fill = PatternFill("solid", fgColor=ED_FILL[key])
    if url:
        link(ed.cell(row=r, column=9), url)
    else:
        body(ed.cell(row=r, column=9, value=""))
elast = 5 + len(data.E) - 1
fit_rows(ed, 5, elast, ewidths)
ed.freeze_panes = "C5"
ed.auto_filter.ref = f"A4:I{elast}"

# ======================= Owned =======================
ow = wb.create_sheet("Owned")
owcols = ["Item", "Details", "Used for", "Phases", "Notes"]
owidths = [34, 44, 46, 12, 50]
set_widths(ow, owidths)
title(ow, "What you already own", "Nothing here needs buying. Confirm the ones marked 'assumed'.", 5)
header(ow, 4, owcols)
for i, rowv in enumerate(data.OWNED):
    r = 5 + i
    for c, v in enumerate(rowv, start=1):
        body(ow.cell(row=r, column=c, value=v), bold=(c == 1))
fit_rows(ow, 5, 5 + len(data.OWNED) - 1, owidths)
ow.freeze_panes = "B5"

# ======================= Decisions =======================
dc = wb.create_sheet("Decisions")
dcols = ["#", "Date", "Decision", "Alternatives considered", "Why", "Cost effect", "Status"]
dwidths = [5, 8, 52, 30, 44, 26, 16]
set_widths(dc, dwidths)
title(dc, "Decision log", "Why each choice was made, what else we considered and what it cost or saved. Useful as Edinburgh Award evidence.", 7)
header(dc, 4, dcols)
DC_FILL = {"Decided": "DDEBF7", "Done": "C6EFCE", "Proposed": "FFF2CC", "Correction": "F8CBAD"}
for i, (date, dec, alt, why, cost, status) in enumerate(data.DECISIONS):
    r = 5 + i
    for c, v in enumerate([i + 1, date, dec, alt, why, cost, status], start=1):
        body(dc.cell(row=r, column=c, value=v))
    dc.cell(row=r, column=1).alignment = Alignment(horizontal="center", vertical="top")
    key = status.split(" (")[0]
    if key in DC_FILL:
        dc.cell(row=r, column=7).fill = PatternFill("solid", fgColor=DC_FILL[key])
    elif status.startswith("Recommended"):
        dc.cell(row=r, column=7).fill = PatternFill("solid", fgColor="FFF2CC")
fit_rows(dc, 5, 5 + len(data.DECISIONS) - 1, dwidths)
dc.freeze_panes = "C5"

for ws in wb.worksheets:
    ws.sheet_properties.tabColor = {"Overview": "1F2937", "Shopping List": "2F6FDE", "Roadmap": "2E9E6A", "Build Tasks": "D9822B",
                                    "Node BOM": "7A5AC8", "Everything Discussed": "8A8F98", "Owned": "8A8F98", "Decisions": "8A8F98"}[ws.title]
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True

wb.save(OUT)
print("saved", OUT, "shopping rows", first, "-", last)
