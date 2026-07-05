import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import math

from data import *
from compute import compute_province, ceil_to

wb = openpyxl.Workbook()
wb.remove(wb.active)

# ---------- style helpers ----------
F_ARIAL = "Arial"
NAVY = "FF1A1A2E"
NAVY2 = "FF16213E"
BLUE = "FF0F3460"
GREY_SUB = "FFDFE3E8"
GREY_LIGHT = "FFF5F5F5"
INFO_BLUE = "FFEBF5FB"
INFO_PURPLE = "FFF9F0FF"
INFO_GREEN = "FFEAF7ED"
WHITE = "FFFFFFFF"

CUR = '\\$#,##0;("$"#,##0\\);\\-'
PCT = '0.0%'

def set_cell(ws, coord, value=None, font=None, fill=None, align=None, numfmt=None):
    c = ws[coord]
    if value is not None:
        c.value = value
    if font:
        c.font = font
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
    if align:
        c.alignment = align
    if numfmt:
        c.number_format = numfmt
    return c

ALIGN_CC_WRAP = Alignment(horizontal="center", vertical="center", wrap_text=True)
ALIGN_LC_WRAP = Alignment(horizontal="left", vertical="center", wrap_text=True)
ALIGN_RC = Alignment(horizontal="right", vertical="center")

def title_row(ws, row, text, ncols=5, size=12):
    last_col = get_column_letter(ncols)
    ws.merge_cells(f"A{row}:{last_col}{row}")
    set_cell(ws, f"A{row}", text, Font(name=F_ARIAL, bold=True, size=size, color=WHITE), NAVY, ALIGN_CC_WRAP)
    ws.row_dimensions[row].height = 30 if size >= 12 else 20

def subtitle_row(ws, row, text, ncols=5):
    last_col = get_column_letter(ncols)
    ws.merge_cells(f"A{row}:{last_col}{row}")
    set_cell(ws, f"A{row}", text, Font(name=F_ARIAL, italic=True, size=9, color="FFC0C0C0"), NAVY2, ALIGN_CC_WRAP)
    ws.row_dimensions[row].height = 19.5

def info_row(ws, row, text, ncols=5, fill=INFO_BLUE):
    last_col = get_column_letter(ncols)
    ws.merge_cells(f"A{row}:{last_col}{row}")
    set_cell(ws, f"A{row}", text, Font(name=F_ARIAL, size=9, color="FF000000"), fill, ALIGN_LC_WRAP)
    ws.row_dimensions[row].height = 15

def section_header(ws, row, text, ncols=5, fill=NAVY2):
    last_col = get_column_letter(ncols)
    ws.merge_cells(f"A{row}:{last_col}{row}")
    set_cell(ws, f"A{row}", text, Font(name=F_ARIAL, bold=True, size=10, color=WHITE), fill, ALIGN_LC_WRAP)

def table_header(ws, row, headers, fill=BLUE):
    for i, h in enumerate(headers, start=1):
        col = get_column_letter(i)
        set_cell(ws, f"{col}{row}", h, Font(name=F_ARIAL, bold=True, size=10, color=WHITE), fill, ALIGN_CC_WRAP)
    ws.row_dimensions[row].height = 27.75

def line_item(ws, row, label, values, note=None, fill=GREY_LIGHT, currency=True, ncols=4, bold=False, numfmt=None, note_col=None):
    set_cell(ws, f"A{row}", label, Font(name=F_ARIAL, bold=bold, size=10), fill, ALIGN_LC_WRAP)
    for i, v in enumerate(values, start=2):
        col = get_column_letter(i)
        fmt = numfmt if numfmt else (CUR if currency else None)
        set_cell(ws, f"{col}{row}", v, Font(name=F_ARIAL, bold=bold, size=10), fill, ALIGN_RC, fmt)
    if note:
        nc = note_col if note_col else get_column_letter(len(values) + 2)
        set_cell(ws, f"{nc}{row}", note, Font(name=F_ARIAL, size=8), fill, ALIGN_LC_WRAP)

def subtotal_row(ws, row, label, values, ncols=4, fill=GREY_SUB, numfmt=CUR):
    set_cell(ws, f"A{row}", label, Font(name=F_ARIAL, bold=True, size=10), fill, ALIGN_LC_WRAP)
    for i, v in enumerate(values, start=2):
        col = get_column_letter(i)
        set_cell(ws, f"{col}{row}", v, Font(name=F_ARIAL, bold=True, size=10, color="FF000000"), fill, ALIGN_RC, numfmt)

# =====================================================================
# ASSUMPTIONS SHEET  (row layout fixed here as constants, referenced by every province tab)
# =====================================================================
ROW = {}
ROW["fee_photo"] = 6
ROW["fee_video"] = 7
ROW["fee_planning"] = 8
ROW["fee_dayof"] = 9
ROW["fee_postprod"] = 10
ROW["fee_total"] = 11
ROW["markup"] = 14
ROW["round_to"] = 15
ROW["tux"] = 19
ROW["dress"] = 20
ROW["attire_total"] = 21
ROW["insurance"] = 22
ROW["album"] = 23
ROW["nights"] = 26
ROW["days"] = 27
ROW["flight_ref_start"] = 32  # + index in PROVINCE_ORDER

A = "Assumptions"

def build_assumptions():
    ws = wb.create_sheet(A)
    ws.column_dimensions["A"].width = 42
    for col in "BCDE":
        ws.column_dimensions[col].width = 18
    ws.column_dimensions["F"].width = 50

    title_row(ws, 1, "ARMAN ARAI — ELOPEMENT CURATION  |  COST & PRICING ASSUMPTIONS", ncols=6)
    subtitle_row(ws, 2, "Blue cells = editable inputs · All figures CAD · Per couple, per engagement · Change any input here and every province tab + dashboard recalculates", ncols=6)

    section_header(ws, 4, "A.  PHOTOGRAPHY + VIDEOGRAPHY + PLANNING FEE  (Arman's own service value — NOT a vendor pass-through cost. Scales by tier because Tier II/III involve more shoot days.)", ncols=6)
    table_header(ws, 5, ["Component", "Tier I (1 shoot day)", "Tier II (2 shoot days)", "Tier III (3 shoot days)", "", "Notes"])
    rows_keys = [("fee_photo", "Photography coverage"), ("fee_video", "Videography / cinematic film"),
                 ("fee_planning", "Planning & pre-trip curation"), ("fee_dayof", "Day-of coordination"),
                 ("fee_postprod", "Post-production & delivery")]
    for rk, label in rows_keys:
        v = FEE[label]
        line_item(ws, ROW[rk], label, [v["T1"], v["T2"], v["T3"]], note=v["note"], note_col="F")
    subtotal_row(ws, ROW["fee_total"], "TOTAL FEE (Photography + Videography + Planning)",
                 [f"=SUM(B{ROW['fee_photo']}:B{ROW['fee_postprod']})",
                  f"=SUM(C{ROW['fee_photo']}:C{ROW['fee_postprod']})",
                  f"=SUM(D{ROW['fee_photo']}:D{ROW['fee_postprod']})"])

    section_header(ws, 13, "B.  VENDOR COGS MARKUP & PRICING RULE  (Arman's 2nd way of getting paid — a coordination markup on top of real vendor costs)", ncols=6)
    ws.merge_cells(f"C{ROW['markup']}:F{ROW['markup']}")
    line_item(ws, ROW["markup"], "Vendor COGS markup %", [MARKUP],
              note="Coordination/curation markup Arman charges on top of real pass-through vendor costs (accommodation, activities, officiant, etc.)",
              numfmt="0%", note_col="C")
    ws.merge_cells(f"C{ROW['round_to']}:F{ROW['round_to']}")
    line_item(ws, ROW["round_to"], "List Price rounding increment", [ROUND_TO],
              note='List Price = CEILING( Vendor COGS x (1+markup) + Fee , this amount ). Prices always round UP to a clean number -- e.g. an all-in cost of $6,200 quotes at $7,000.',
              currency=True, note_col="C")

    section_header(ws, 17, "C.  NEW STANDARD COGS ITEMS  (couple-level cost, per engagement -- added across every province)", ncols=6)
    table_header(ws, 18, ["Component", "Tier I", "Tier II", "Tier III", "", "Notes / Source"])
    line_item(ws, ROW["tux"], "Tux / suit rental (groom)", [ATTIRE_TUX["T1"], ATTIRE_TUX["T2"], ATTIRE_TUX["T3"]],
              note="Generation Tux / Men's Wearhouse / Moores -- national rental avg $150-300 CAD (The Knot 2025 Real Weddings Study: groom rental avg $205)", note_col="F")
    line_item(ws, ROW["dress"], "Bridal gown rental (bride)", [ATTIRE_DRESS["T1"], ATTIRE_DRESS["T2"], ATTIRE_DRESS["T3"]],
              note="The Fitzroy / Rent the Couture -- Canada-wide, 3-4 day elopement rental, $120-500 CAD depending on designer", note_col="F")
    subtotal_row(ws, ROW["attire_total"], "TOTAL Attire Rental (Tux + Dress)",
                 [f"=B{ROW['tux']}+B{ROW['dress']}", f"=C{ROW['tux']}+C{ROW['dress']}", f"=D{ROW['tux']}+D{ROW['dress']}"])
    line_item(ws, ROW["insurance"], "Trip & Event Insurance", [INSURANCE["T1"], INSURANCE["T2"], INSURANCE["T3"]],
              note="Blend of wedding liability+cancellation insurance ($175-350 CAD, Duuo/BrokerLink/Front Row) and trip cancellation insurance (4-10% of trip cost). Scales with trip length/value.", note_col="F")
    line_item(ws, ROW["album"], "Album (standard Tier I / heirloom Tier II+III)", [ALBUM["T1"], ALBUM["T2"], ALBUM["T3"]],
              note="Tier I = standard printed album ($300). Tier II/III = Italian leather heirloom album, GraphiStudio or similar ($900) -- ship to couple.", note_col="F")

    section_header(ws, 25, "D.  TRIP LENGTH ASSUMPTIONS  (drives Accommodation / Dining / Rental Car scaling in every province tab)", ncols=6)
    line_item(ws, ROW["nights"], "Nights (accommodation)", [NIGHTS["T1"], NIGHTS["T2"], NIGHTS["T3"]],
              note="Tier I = day-of only, couple books their own stay. Tier II = 3-day trip. Tier III = 4-day trip (midpoint of the stated 3-5 day range).", currency=False, note_col="F")
    line_item(ws, ROW["days"], "Days (dining / rental car = nights+1)", [DAYS["T1"], DAYS["T2"], DAYS["T3"]], currency=False)

    section_header(ws, 29, "E.  ARMAN'S HOME BASE  (Montreal, YUL -- replaces an earlier Medellin-based draft that never matched the rest of the workbook)", ncols=6)
    info_row(ws, 30, "Arman is based in Montreal (YUL). Round-trip flight cost (both directions) by province is set per-province and summarized here for reference. Flight cost does NOT change by tier -- it's the same route whether he stays 1 day or 4.", ncols=6)
    table_header(ws, ROW["flight_ref_start"] - 1, ["Province", "Flight RT, both ways (CAD)", "", "", "", "Notes"])
    for idx, name in enumerate(PROVINCE_ORDER):
        p = PROVINCES[name]
        row = ROW["flight_ref_start"] + idx
        label = "Round-trip train (YUL<->YQB)" if name == "Quebec" else "Round-trip flight"
        ws.merge_cells(f"C{row}:F{row}")
        line_item(ws, row, name, [p["flight_rt"]], note=label, currency=True, note_col="C")

    ws.freeze_panes = "A4"

build_assumptions()

# =====================================================================
# PROVINCE SHEETS
# =====================================================================
PROW = {
    "accom": 7, "activity": 8, "officiant": 9, "hm": 10, "florals": 11, "attire": 12,
    "dining": 13, "transport": 14, "insurance": 15, "permits": 16, "album": 17, "misc": 18,
    "cogs_total": 19,
    "flight": 22, "his_accom": 23, "his_meals": 24, "arman_personal_total": 25,
    "fee_photo": 28, "fee_video": 29, "fee_planning": 30, "fee_total": 31,
    "cogs_raw": 34, "cogs_marked_up": 35, "creative_fee": 36, "all_in": 37, "list_price": 38,
    "gross": 39, "personal": 40, "net": 41, "gross_pct": 42, "net_pct": 43, "photovideo_pct": 44,
}

def a(cell):
    return f"Assumptions!{cell}"

def build_province(name):
    p = PROVINCES[name]
    ws = wb.create_sheet(name)
    ws.column_dimensions["A"].width = 38
    for col in "BCD":
        ws.column_dimensions[col].width = 15
    ws.column_dimensions["E"].width = 58

    title_row(ws, 1, p["title"], ncols=5)
    subtitle_row(ws, 2, p["season"], ncols=5)
    info_row(ws, 3, p["signature"], ncols=5, fill=INFO_BLUE)
    info_row(ws, 4, p["legal"], ncols=5, fill=INFO_PURPLE)
    info_row(ws, 5, f"⏱  Trip Length:  Tier I = day-of only, couple books their own stay  |  Tier II = 3-day trip (2 nights)  |  Tier III = 4-day trip (3 nights, midpoint of the stated 3-5 day AdventureMoon range)", ncols=5, fill=INFO_GREEN)

    table_header(ws, 6, ["LINE ITEM", "TIER I (Guided)", "TIER II (3-Day All-Inclusive)", "TIER III (4-Day AdventureMoon)", "NOTES / DIRECT VENDOR"])

    nights_c, nights_d = f"Assumptions!C${ROW['nights']}", f"Assumptions!D${ROW['nights']}"
    days_c, days_d = f"Assumptions!C${ROW['days']}", f"Assumptions!D${ROW['days']}"

    line_item(ws, PROW["accom"], "Accommodation", [0, f"={nights_c}*{p['nightly_rate']}", f"={nights_d}*{p['nightly_rate']}"],
              note=p["accom_notes"])
    line_item(ws, PROW["activity"], "Signature Activity / Tier I Experience",
              [p["activity_t1"], p["activity_t2"], p["activity_t3"]],
              note="TIER I -> " + p["activity_t1_note"] + "  ||  TIER II/III -> " + p["activity_t23_note"])
    line_item(ws, PROW["officiant"], "Officiant", [p["officiant"]["T1"], p["officiant"]["T2"], p["officiant"]["T3"]], note=p["officiant_note"])
    line_item(ws, PROW["hm"], "Hair & Makeup", [p["hm"]["T1"], p["hm"]["T2"], p["hm"]["T3"]], note=p["hm_note"])
    line_item(ws, PROW["florals"], "Florals", [p["florals"]["T1"], p["florals"]["T2"], p["florals"]["T3"]], note=p["florals_note"])
    line_item(ws, PROW["attire"], "Attire Rental (Tux + Dress)",
              [a(f"B${ROW['attire_total']}"), a(f"C${ROW['attire_total']}"), a(f"D${ROW['attire_total']}")],
              note="Groom tux + bridal gown rental -- see Assumptions tab C for sourcing", numfmt=CUR)
    for i, col in enumerate("BCD", start=2):
        ws[f"{col}{PROW['attire']}"] = f"={a(chr(64+i)+'$'+str(ROW['attire_total']))}"
    line_item(ws, PROW["dining"], "Dining (ceremony day + daily meals)",
              [p["dining_t1"], f"={days_c}*{p['daily_dining']}", f"={days_d}*{p['daily_dining']}"],
              note=p["dining_t1_note"] + "  ||  Tier II/III: " + p["dining_t23_note"])
    line_item(ws, PROW["transport"], "Ground Transport & Rental Car",
              [0, f"={days_c}*{p['daily_transport']}", f"={days_d}*{p['daily_transport']}"],
              note=p["transport_t23_note"])
    line_item(ws, PROW["insurance"], "Trip & Event Insurance",
              [a(f"B${ROW['insurance']}"), a(f"C${ROW['insurance']}"), a(f"D${ROW['insurance']}")],
              note="Wedding liability+cancellation + trip insurance blend -- see Assumptions tab C")
    for i, col in enumerate("BCD", start=2):
        ws[f"{col}{PROW['insurance']}"] = f"={a(chr(64+i)+'$'+str(ROW['insurance']))}"
    line_item(ws, PROW["permits"], "Permits, Licences & Legal", [p["permits"]["T1"], p["permits"]["T2"], p["permits"]["T3"]], note=p["permits_note"])
    line_item(ws, PROW["album"], "Album (standard Tier I / heirloom Tier II+III)",
              [a(f"B${ROW['album']}"), a(f"C${ROW['album']}"), a(f"D${ROW['album']}")],
              note="Tier I = standard album $300. Tier II/III = Italian leather heirloom album $900 (GraphiStudio or similar).")
    for i, col in enumerate("BCD", start=2):
        ws[f"{col}{PROW['album']}"] = f"={a(chr(64+i)+'$'+str(ROW['album']))}"
    line_item(ws, PROW["misc"], "Miscellaneous / Contingency (5%)",
              [f"=ROUND(SUM(B7:B{PROW['album']})*0.05,0)", f"=ROUND(SUM(C7:C{PROW['album']})*0.05,0)", f"=ROUND(SUM(D7:D{PROW['album']})*0.05,0)"],
              note="Gratuities, weather backup, coordination buffer")
    subtotal_row(ws, PROW["cogs_total"], "TOTAL VENDOR COGS (Experience Fund)",
                 [f"=SUM(B7:B{PROW['misc']})", f"=SUM(C7:C{PROW['misc']})", f"=SUM(D7:D{PROW['misc']})"])

    section_header(ws, 21, "ARMAN'S PERSONAL DELIVERY COSTS  (his own travel -- absorbed from his fee, not billed extra)", ncols=5, fill=NAVY2)
    line_item(ws, PROW["flight"], "His Round-Trip Flight (Montreal, both ways -- same route regardless of trip length)",
              [p["flight_rt"], p["flight_rt"], p["flight_rt"]],
              note="Fixed per-engagement cost: one round trip whether he stays 1 night or 3.")
    line_item(ws, PROW["his_accom"], "His Accommodation",
              [f"={p['his_nightly']}*1", f"={nights_c}*{p['his_nightly']}", f"={nights_d}*{p['his_nightly']}"],
              note=f"Budget lodging @ ${p['his_nightly']}/night")
    line_item(ws, PROW["his_meals"], "His Meals & Incidentals",
              [f"={p['his_daily_meal']}*1", f"={days_c}*{p['his_daily_meal']}", f"={days_d}*{p['his_daily_meal']}"],
              note=f"@ ${p['his_daily_meal']}/day")
    subtotal_row(ws, PROW["arman_personal_total"], "Total Arman Personal Costs",
                 [f"=SUM(B22:B24)", f"=SUM(C22:C24)", f"=SUM(D22:D24)"])

    section_header(ws, 27, "PHOTOGRAPHY + VIDEOGRAPHY + PLANNING — ARMAN'S FEE  (his 1st way of getting paid; separate from vendor COGS above)", ncols=5, fill=NAVY2)
    line_item(ws, PROW["fee_photo"], "Photography Fee",
              [a(f"B${ROW['fee_photo']}"), a(f"C${ROW['fee_photo']}"), a(f"D${ROW['fee_photo']}")], note="Full-day (+ per additional shoot day) coverage -- see Assumptions tab A")
    for i, col in enumerate("BCD", start=2):
        ws[f"{col}{PROW['fee_photo']}"] = f"={a(chr(64+i)+'$'+str(ROW['fee_photo']))}"
    line_item(ws, PROW["fee_video"], "Videography / Cinematic Film Fee",
              [a(f"B${ROW['fee_video']}"), a(f"C${ROW['fee_video']}"), a(f"D${ROW['fee_video']}")], note="See Assumptions tab A")
    for i, col in enumerate("BCD", start=2):
        ws[f"{col}{PROW['fee_video']}"] = f"={a(chr(64+i)+'$'+str(ROW['fee_video']))}"
    line_item(ws, PROW["fee_planning"], "Planning, Coordination & Post-Production Fee",
              [f"=Assumptions!B${ROW['fee_planning']}+Assumptions!B${ROW['fee_dayof']}+Assumptions!B${ROW['fee_postprod']}",
               f"=Assumptions!C${ROW['fee_planning']}+Assumptions!C${ROW['fee_dayof']}+Assumptions!C${ROW['fee_postprod']}",
               f"=Assumptions!D${ROW['fee_planning']}+Assumptions!D${ROW['fee_dayof']}+Assumptions!D${ROW['fee_postprod']}"],
              note="Pre-trip curation + day-of coordination + post-production, combined -- see Assumptions tab A for the full breakdown")
    subtotal_row(ws, PROW["fee_total"], "TOTAL CREATIVE + CURATION FEE",
                 [f"=SUM(B28:B30)", f"=SUM(C28:C30)", f"=SUM(D28:D30)"])

    section_header(ws, 33, "PRICING & MARGIN SUMMARY", ncols=5, fill=NAVY)
    line_item(ws, PROW["cogs_raw"], "Vendor COGS (raw, before markup)",
              [f"=B{PROW['cogs_total']}", f"=C{PROW['cogs_total']}", f"=D{PROW['cogs_total']}"], bold=False)
    line_item(ws, PROW["cogs_marked_up"], f"Vendor COGS x (1 + markup)",
              [f"=B{PROW['cogs_raw']}*(1+{a('$B$'+str(ROW['markup']))})", f"=C{PROW['cogs_raw']}*(1+{a('$B$'+str(ROW['markup']))})", f"=D{PROW['cogs_raw']}*(1+{a('$B$'+str(ROW['markup']))})"],
              note="This markup is Arman's 2nd way of getting paid")
    line_item(ws, PROW["creative_fee"], "Photography + Videography + Planning Fee",
              [f"=B{PROW['fee_total']}", f"=C{PROW['fee_total']}", f"=D{PROW['fee_total']}"])
    subtotal_row(ws, PROW["all_in"], "TOTAL ALL-IN COST",
                 [f"=B{PROW['cogs_marked_up']}+B{PROW['creative_fee']}", f"=C{PROW['cogs_marked_up']}+C{PROW['creative_fee']}", f"=D{PROW['cogs_marked_up']}+D{PROW['creative_fee']}"])
    subtotal_row(ws, PROW["list_price"], "LIST PRICE (rounded up)",
                 [f"=CEILING(B{PROW['all_in']},{a('$B$'+str(ROW['round_to']))})", f"=CEILING(C{PROW['all_in']},{a('$B$'+str(ROW['round_to']))})", f"=CEILING(D{PROW['all_in']},{a('$B$'+str(ROW['round_to']))})"],
                 fill=NAVY)
    for col in "BCD":
        ws[f"{col}{PROW['list_price']}"].font = Font(name=F_ARIAL, bold=True, size=11, color=WHITE)
        ws[f"{col}{PROW['list_price']}"].fill = PatternFill("solid", fgColor=NAVY)
    ws[f"A{PROW['list_price']}"].font = Font(name=F_ARIAL, bold=True, size=11, color=WHITE)
    ws[f"A{PROW['list_price']}"].fill = PatternFill("solid", fgColor=NAVY)

    line_item(ws, PROW["gross"], "Arman Gross (List Price − raw Vendor COGS)",
              [f"=B{PROW['list_price']}-B{PROW['cogs_raw']}", f"=C{PROW['list_price']}-C{PROW['cogs_raw']}", f"=D{PROW['list_price']}-D{PROW['cogs_raw']}"])
    line_item(ws, PROW["personal"], "Arman Personal Costs (travel)",
              [f"=B{PROW['arman_personal_total']}", f"=C{PROW['arman_personal_total']}", f"=D{PROW['arman_personal_total']}"])
    subtotal_row(ws, PROW["net"], "ARMAN NET (take-home per engagement)",
                 [f"=B{PROW['gross']}-B{PROW['personal']}", f"=C{PROW['gross']}-C{PROW['personal']}", f"=D{PROW['gross']}-D{PROW['personal']}"])
    line_item(ws, PROW["gross_pct"], "Gross Margin %",
              [f"=IFERROR(B{PROW['gross']}/B{PROW['list_price']},0)", f"=IFERROR(C{PROW['gross']}/C{PROW['list_price']},0)", f"=IFERROR(D{PROW['gross']}/D{PROW['list_price']},0)"],
              currency=False, numfmt=PCT)
    line_item(ws, PROW["net_pct"], "Net Margin %",
              [f"=IFERROR(B{PROW['net']}/B{PROW['list_price']},0)", f"=IFERROR(C{PROW['net']}/C{PROW['list_price']},0)", f"=IFERROR(D{PROW['net']}/D{PROW['list_price']},0)"],
              currency=False, numfmt=PCT)
    line_item(ws, PROW["photovideo_pct"], "Photography + Videography Fee as % of Package",
              [f"=IFERROR((B{PROW['fee_photo']}+B{PROW['fee_video']})/B{PROW['list_price']},0)",
               f"=IFERROR((C{PROW['fee_photo']}+C{PROW['fee_video']})/C{PROW['list_price']},0)",
               f"=IFERROR((D{PROW['fee_photo']}+D{PROW['fee_video']})/D{PROW['list_price']},0)"],
              currency=False, numfmt=PCT,
              note="How much of the price is specifically Arman's photography+videography work (separate from planning/coordination and vendor pass-through)")

    note_row = 46
    ws.merge_cells(f"A{note_row}:E{note_row}")
    set_cell(ws, f"A{note_row}", p["vendor_strategy"][0], Font(name=F_ARIAL, bold=True, size=9, color=WHITE), BLUE, ALIGN_LC_WRAP)
    for extra in p["vendor_strategy"][1:]:
        note_row += 1
        ws.merge_cells(f"A{note_row}:E{note_row}")
        set_cell(ws, f"A{note_row}", extra, Font(name=F_ARIAL, size=9), GREY_LIGHT, ALIGN_LC_WRAP)

    ws.freeze_panes = "A7"
    return ws

for name in PROVINCE_ORDER:
    build_province(name)

# =====================================================================
# SUMMARY DASHBOARD  (fully formula-linked to province sheets -- single source of truth)
# =====================================================================
def sref(name, col, row):
    sheet = f"'{name}'" if " " in name else name
    return f"={sheet}!{col}{row}"

def build_dashboard():
    ws = wb.create_sheet("Summary Dashboard")
    ws.column_dimensions["A"].width = 34
    for col in "BCDEFGH":
        ws.column_dimensions[col].width = 15

    title_row(ws, 1, "ARMAN ARAI PHOTOGRAPHY  |  CANADIAN ELOPEMENT CURATION  |  COMPLETE COST & MARGIN MODEL 2026", ncols=8)
    subtitle_row(ws, 2, "All figures CAD · Montreal (YUL) home base · Every number below is a LIVE formula pulling from the province tabs -- edit Assumptions or a province tab and this recalculates automatically", ncols=8)

    tier_cols = {"T1": "B", "T2": "C", "T3": "D"}
    tier_titles = {
        "T1": "TIER I — GUIDED  (day-of · you book vendors · Arman photographs + films + plans)",
        "T2": "TIER II — ALL-INCLUSIVE  (3-day trip · Arman books everything)",
        "T3": "TIER III — ADVENTUREMOON  (4-day trip, midpoint of stated 3-5 day range · full multi-day curation)",
    }

    row = 4
    for t in ("T1", "T2", "T3"):
        section_header(ws, row, tier_titles[t], ncols=8, fill=NAVY)
        row += 1
        set_cell(ws, f"A{row}", "", None, GREY_SUB, ALIGN_LC_WRAP)
        for i, name in enumerate(PROVINCE_ORDER, start=2):
            col = get_column_letter(i)
            set_cell(ws, f"{col}{row}", name, Font(name=F_ARIAL, bold=True, size=9, color="FF000000"), GREY_SUB, ALIGN_CC_WRAP)
        row += 1
        metrics = [
            ("List Price", PROW["list_price"], CUR, False),
            ("Vendor COGS (raw)", PROW["cogs_total"], CUR, False),
            ("Arman Travel / Personal Costs", PROW["arman_personal_total"], CUR, False),
            ("Arman Gross (Price − COGS)", PROW["gross"], CUR, False),
            ("Gross Margin %", PROW["gross_pct"], PCT, False),
            ("Net Margin %", PROW["net_pct"], PCT, False),
            ("ARMAN NET", PROW["net"], CUR, True),
            ("Photo+Video Fee as % of package", PROW["photovideo_pct"], PCT, False),
        ]
        for label, prow, fmt, bold in metrics:
            set_cell(ws, f"A{row}", label, Font(name=F_ARIAL, bold=bold, size=10), GREY_LIGHT if not bold else GREY_SUB, ALIGN_LC_WRAP)
            for i, name in enumerate(PROVINCE_ORDER, start=2):
                col = get_column_letter(i)
                formula = sref(name, tier_cols[t], prow)
                set_cell(ws, f"{col}{row}", formula, Font(name=F_ARIAL, bold=bold, size=10), GREY_LIGHT if not bold else GREY_SUB, ALIGN_RC, fmt)
            row += 1
        row += 1

    info_row(ws, row, "⚠  All Tier I/II/III prices above are LIVE formulas from CEILING(Vendor COGS × (1+markup) + Photography/Videography/Planning fee, nearest $1,000) -- see Assumptions tab. Album ($300 Tier I / $900 heirloom Tier II+III), Tier I marketplace activities, tux+dress rental, and trip/event insurance are now included in every province's Vendor COGS. Rockies/BC Interior Tier II/III (previously loss-making) are solidly profitable under the corrected model.", ncols=8, fill=INFO_BLUE)

    ws.freeze_panes = "B4"

build_dashboard()

# =====================================================================
# TIER I — MTL-BASED  (overview sheet: fix contradictions + link financials)
# =====================================================================
def build_tier1_overview():
    orig = openpyxl.load_workbook("original.xlsx", data_only=False)
    ows = orig["Tier I — MTL-Based"]

    ws = wb.create_sheet("Tier I — MTL-Based")
    ws.column_dimensions["A"].width = 34
    for col in "BCDEFGHIJ":
        ws.column_dimensions[col].width = 15
    ws.column_dimensions["C"].width = 26

    title_row(ws, 1, "ARMAN ARAI  |  TIER I CORRECTED COST MODEL  |  Based on Montreal (YUL) as Home Base", ncols=10, size=12)
    subtitle_row(ws, 2, "All figures CAD · Photography+Videography+Planning fee now itemized · Real marketplace activity + tux/dress rental + insurance now costed in · See Assumptions tab for every input", ncols=10)

    section_header(ws, 4, "1.  ARMAN'S REAL TRAVEL COSTS FROM MONTREAL  (live-linked to each province tab)", ncols=10)
    table_header(ws, 5, ["Province", "Flight RT, both ways", "Route", "His Accomm + Meals", "TOTAL Personal Cost", "List Price (Tier I)", "Vendor COGS", "Fee (Photo+Video+Planning)", "NET to Arman", ""])
    routes = {
        "Ontario": "YUL→YYZ direct (Porter)", "Quebec": "Drive/Train YUL→YQB",
        "Canadian Rockies": "YUL→YYC direct (WestJet)", "BC Interior": "YUL→YVR direct (Air Canada)",
        "The North": "YUL→YZF via YYC (1 stop)", "Atlantic Canada": "YUL→YHZ or YYT (Porter/Air Canada)",
        "BC Coast": "YUL→YVR direct (Air Canada)",
    }
    row = 6
    for name in PROVINCE_ORDER:
        sheet = f"'{name}'" if " " in name else name
        set_cell(ws, f"A{row}", name, Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_LC_WRAP)
        set_cell(ws, f"B{row}", f"={sheet}!B22", Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, CUR)
        set_cell(ws, f"C{row}", routes[name], Font(name=F_ARIAL, size=9), GREY_LIGHT, ALIGN_LC_WRAP)
        set_cell(ws, f"D{row}", f"={sheet}!B23+{sheet}!B24", Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, CUR)
        set_cell(ws, f"E{row}", f"={sheet}!B25", Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, CUR)
        set_cell(ws, f"F{row}", f"={sheet}!B38", Font(name=F_ARIAL, bold=True, size=10), GREY_LIGHT, ALIGN_RC, CUR)
        set_cell(ws, f"G{row}", f"={sheet}!B19", Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, CUR)
        set_cell(ws, f"H{row}", f"={sheet}!B31", Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, CUR)
        set_cell(ws, f"I{row}", f"={sheet}!B41", Font(name=F_ARIAL, bold=True, size=10), GREY_SUB, ALIGN_RC, CUR)
        row += 1
    info_row(ws, row, "✓  Tier I pricing is now bottom-up: List Price = CEILING(Vendor COGS × 1.15 + Photography/Videography/Planning fee, nearest $1,000). This properly counts Arman's full creative fee for the first time -- previously the Assumptions tab valued that fee at $10,500 while Tier I sold for $7,000-8,500, a contradiction. Every input is editable on the Assumptions tab.", ncols=10)
    row += 2

    section_header(ws, row, "2.  WHAT TIER I INCLUDES  (photography + film + planning, PLUS the new real cost items -- see each province tab for the full build-up)", ncols=10)
    row += 1
    included = [
        ("✓ Full-day photography", "8–12 hrs, all locations, documentary style", "Arman's core deliverable — full coverage of entire day"),
        ("✓ Cinematic short film", "1–2 min, edited like a film not a slideshow", "THE differentiator. No competitor at this price point includes it."),
        ("✓ Signature Tier I activity", "One real, bookable, marketplace-priced experience per province", "Costed into every province tab -- e.g. Banff Trail Riders horseback, Calèches Québec carriage ride. See each province tab, row 8."),
        ("✓ Attire rental (tux + dress)", "Groom tux/suit + bridal gown rental, arranged by Arman", "Generation Tux/Moores + The Fitzroy/Rent the Couture -- costed in on every province tab"),
        ("✓ Trip & event insurance", "Liability + cancellation coverage arranged by Arman", "Costed in on every province tab"),
        ("✓ Standard album", "$300 printed album (NOT the heirloom edition)", "Heirloom leather album ($900) is a Tier II/III inclusion only"),
        ("✓ Province-specific guide", "Location options, permits, legal, timing", "Couple gets vetted location shortlist with light conditions, access, parking, backup spots"),
        ("✓ Custom day timeline", "Hour-by-hour itinerary", "Built around golden hours, ceremony, portraits, dining — all timed"),
        ("✓ Officiant, florals, hair & makeup", "Arman sources and includes the cost in your package price", "Previously listed as couple-pays-direct while also being counted in the cost model -- fixed so the two now agree"),
        ("✓ 2 planning calls", "Pre-trip video calls", "Vision, logistics, attire, weather planning"),
        ("✓ Two witnesses", "If needed; Arman + arranged local", "Removes a common logistical headache for couples traveling alone"),
        ("✓ Edited gallery 300–450 images", "Full-res, colour-graded, online delivery", "Print rights included. Sneak peek within 72 hrs."),
        ("✓ Marriage licence guidance", "Province-specific step-by-step written", "Arman walks them through the exact process in their chosen province"),
        ("✓ Weather contingency plan", "Backup location + adjusted timeline", "Couple knows in advance exactly what happens if it rains"),
        ("✗ Accommodation", "Couple books independently", "Arman advises on best area/properties for their vision"),
        ("✗ Ground transport", "Couple rents car", "Arman provides driving directions, timing notes"),
        ("✗ Helicopter / seaplane / glacier landing", "Tier II and above", "Tier I's signature activity is a lighter, still-real experience -- see above"),
    ]
    for label, mid, note in included:
        fill = GREY_LIGHT
        set_cell(ws, f"A{row}", label, Font(name=F_ARIAL, size=10), fill, ALIGN_LC_WRAP)
        ws.merge_cells(f"B{row}:D{row}")
        set_cell(ws, f"B{row}", mid, Font(name=F_ARIAL, size=9), fill, ALIGN_LC_WRAP)
        ws.merge_cells(f"E{row}:J{row}")
        set_cell(ws, f"E{row}", note, Font(name=F_ARIAL, size=9), fill, ALIGN_LC_WRAP)
        row += 1
    row += 1

    section_header(ws, row, "3.  TIER I SIGNATURE ACTIVITY + BONUS FREE/LOW-COST ACTIVITIES BY PROVINCE", ncols=10)
    row += 1
    info_row(ws, row, "Every province tab now costs in ONE real, paid, marketplace-sourced signature activity for Tier I (see row 8 of each province tab). The list below is BONUS supplementary content -- free or near-free locations couples can add to their day at no extra cost to the package.", ncols=10)
    row += 2

    act_start = row
    table_header(ws, row, ["Province", "Activity", "Type / Season", "Access / Cost (couple pays)", "Photographic Value", "Notes for Arman", "", "", "", ""])
    row += 1
    for r in range(47, 102):
        vals = [ows.cell(row=r, column=c).value for c in range(1, 7)]
        if not any(vals):
            continue
        set_cell(ws, f"A{row}", vals[0], Font(name=F_ARIAL, size=9), GREY_LIGHT, ALIGN_LC_WRAP)
        set_cell(ws, f"B{row}", vals[1], Font(name=F_ARIAL, size=9), GREY_LIGHT, ALIGN_LC_WRAP)
        set_cell(ws, f"C{row}", vals[2], Font(name=F_ARIAL, size=9), GREY_LIGHT, ALIGN_LC_WRAP)
        set_cell(ws, f"D{row}", vals[3], Font(name=F_ARIAL, size=9), GREY_LIGHT, ALIGN_LC_WRAP)
        set_cell(ws, f"E{row}", vals[4], Font(name=F_ARIAL, size=9), GREY_LIGHT, ALIGN_CC_WRAP)
        ws.merge_cells(f"F{row}:J{row}")
        set_cell(ws, f"F{row}", vals[5], Font(name=F_ARIAL, size=8), GREY_LIGHT, ALIGN_LC_WRAP)
        row += 1
    ws.merge_cells(f"A{row}:J{row}")
    set_cell(ws, f"A{row}", "💡 KEY INSIGHT:  These ★★★★★ activities are FREE or under $20/person on top of the ONE paid signature activity already costed into Tier I -- couples get a genuinely rich, full day without inflating the package further.",
              Font(name=F_ARIAL, size=9), INFO_BLUE, ALIGN_LC_WRAP)

    ws.freeze_panes = "A6"

build_tier1_overview()

# =====================================================================
# REVENUE SENSITIVITY  (rebuilt: averages are LIVE from province tabs; markup is
# no longer a "what-if" toggle -- it's baked into the Assumptions-driven price,
# so this sheet now models the two things that are genuinely still uncertain:
# booking volume and tier mix.)
# =====================================================================
def build_revenue_sensitivity():
    ws = wb.create_sheet("Revenue Sensitivity")
    ws.column_dimensions["A"].width = 40
    for col in "BCDEFG":
        ws.column_dimensions[col].width = 16

    title_row(ws, 1, "ARMAN ARAI  |  REVENUE SENSITIVITY  |  ANNUAL PROJECTION BY BOOKING VOLUME & TIER MIX", ncols=7)
    subtitle_row(ws, 2, "Net-per-engagement figures below are LIVE averages pulled from all 7 province tabs -- markup% and the photo/video/planning fee are no longer scenario toggles, they're fixed Assumptions-tab inputs baked into every price.", ncols=7)

    section_header(ws, 4, "AVERAGE ARMAN NET PER ENGAGEMENT  (across all 7 provinces, live)", ncols=7)
    table_header(ws, 5, ["", "Tier I", "Tier II", "Tier III", "", "", ""])
    avg_row = 6
    def qname(n):
        return f"'{n}'" if " " in n else n
    t1_refs = ",".join(f"{qname(n)}!B41" for n in PROVINCE_ORDER)
    t2_refs = ",".join(f"{qname(n)}!C41" for n in PROVINCE_ORDER)
    t3_refs = ",".join(f"{qname(n)}!D41" for n in PROVINCE_ORDER)
    line_item(ws, avg_row, "Avg Arman Net / engagement", [f"=AVERAGE({t1_refs})", f"=AVERAGE({t2_refs})", f"=AVERAGE({t3_refs})"])

    section_header(ws, 8, "ANNUAL PROJECTION SCENARIOS", ncols=7)
    table_header(ws, 9, ["Scenario", "Bookings/yr", "Tier I mix %", "Tier II mix %", "Tier III mix %", "Blended Net/Engagement", "TOTAL ANNUAL NET"])
    scenarios = [
        ("Conservative — Tier I-heavy",      5,  0.60, 0.30, 0.10),
        ("Current Mix",                      10, 0.20, 0.50, 0.30),
        ("Growth — same mix, more volume",   15, 0.20, 0.50, 0.30),
        ("Premium-focused — Tier III-heavy", 10, 0.10, 0.30, 0.60),
        ("High Volume",                      20, 0.20, 0.50, 0.30),
    ]
    row = 10
    for label, bookings, m1, m2, m3 in scenarios:
        set_cell(ws, f"A{row}", label, Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_LC_WRAP)
        set_cell(ws, f"B{row}", bookings, Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC)
        set_cell(ws, f"C{row}", m1, Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, "0%")
        set_cell(ws, f"D{row}", m2, Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, "0%")
        set_cell(ws, f"E{row}", m3, Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, "0%")
        set_cell(ws, f"F{row}", f"=C{row}*$B${avg_row}+D{row}*$C${avg_row}+E{row}*$D${avg_row}", Font(name=F_ARIAL, size=10), GREY_LIGHT, ALIGN_RC, CUR)
        set_cell(ws, f"G{row}", f"=B{row}*F{row}", Font(name=F_ARIAL, bold=True, size=10), GREY_SUB, ALIGN_RC, CUR)
        row += 1

    row += 1
    info_row(ws, row, "📌  KEY INSIGHT 1:  Blended Net/Engagement = (Tier I mix × Tier I avg net) + (Tier II mix × Tier II avg net) + (Tier III mix × Tier III avg net). Change the mix % or bookings/yr in any row above to model your own scenario.", ncols=7)
    row += 1
    info_row(ws, row, "📌  KEY INSIGHT 2:  Rockies and BC Interior Tier II/III were loss-making in the old model. Under the corrected bottom-up pricing (COGS × markup + fee, rounded up), every province is solidly profitable at every tier -- see the Summary Dashboard.", ncols=7)
    row += 1
    info_row(ws, row, "📌  KEY INSIGHT 3:  To change your overall margin, adjust the COGS markup % or the Photography/Videography/Planning fee on the Assumptions tab -- both flow through to every number in this workbook automatically.", ncols=7)

    ws.freeze_panes = "A6"

build_revenue_sensitivity()

# =====================================================================
# VENDOR DIRECTORY  (copy original content, add tux/dress/insurance vendor rows)
# =====================================================================
def build_vendor_directory():
    orig = openpyxl.load_workbook("original.xlsx", data_only=False)
    ows = orig["Vendor Directory"]
    ws = wb.create_sheet("Vendor Directory")
    widths = {"A": 18, "B": 26, "C": 16, "D": 40, "E": 40, "F": 22, "G": 46}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

    for row in range(1, ows.max_row + 1):
        for col in range(1, ows.max_column + 1):
            src = ows.cell(row=row, column=col)
            dst = ws.cell(row=row, column=col, value=src.value)
            if src.has_style:
                dst.font = copy_font(src.font)
                if src.fill and src.fill.fgColor and src.fill.fgColor.rgb and src.fill.patternType:
                    dst.fill = PatternFill("solid", fgColor=src.fill.fgColor.rgb)
                dst.alignment = Alignment(horizontal=src.alignment.horizontal, vertical=src.alignment.vertical,
                                           wrap_text=src.alignment.wrap_text)
                dst.number_format = src.number_format
    for m in ows.merged_cells.ranges:
        ws.merge_cells(str(m))
    for key, dim in ows.row_dimensions.items():
        if dim.height:
            ws.row_dimensions[key].height = dim.height

    new_rows = [
        ("All Provinces", "Generation Tux", "Tux / Suit Rental", "generationtux.com", "Groom rental $150-300 CAD; national online rental, ships to any Canadian address", "N/A", "Standard Tier I attire vendor -- ask about wedding-party group ordering discounts"),
        ("All Provinces", "The Fitzroy", "Bridal Gown Rental", "fitzroyrentals.com", "$120-500 CAD, 3-4 day rental, Canada-wide shipping, virtual fittings available", "N/A", "Elopement-specific gowns; complimentary dry cleaning included in rental"),
        ("All Provinces", "Duuo / BrokerLink", "Wedding & Trip Insurance", "duuo.ca / brokerlink.ca", "Wedding liability + cancellation $175-350 CAD; combine with trip insurance for multi-day tiers", "N/A", "Arrange per booking once date/venue is confirmed"),
    ]
    start = ows.max_row + 1
    for i, vals in enumerate(new_rows):
        r = start + i
        for c, v in enumerate(vals, start=1):
            fill = GREY_LIGHT if r % 2 == 0 else "FFFFFFFF"
            set_cell(ws, f"{get_column_letter(c)}{r}", v, Font(name=F_ARIAL, size=9), fill, ALIGN_LC_WRAP)
    ws.freeze_panes = "A2"

def copy_font(f):
    return Font(name=f.name, size=f.size, bold=f.bold, italic=f.italic, color=f.color)

build_vendor_directory()

desired_order = ["Summary Dashboard", "Tier I — MTL-Based", "Assumptions"] + PROVINCE_ORDER + ["Revenue Sensitivity", "Vendor Directory"]
wb._sheets = [wb[name] for name in desired_order]
for name in desired_order:
    wb[name].sheet_view.showGridLines = False

wb.save("final.xlsx")
print("Final build OK -- all sheets:", wb.sheetnames)
