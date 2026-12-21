"""Lays the tables out as a workbook."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
HEAD, LINE = PatternFill('solid', fgColor='1F3A4D'), Side(style='thin', color='C9D1D6')
INTRO = [
 ('How to follow this', None),
 ('1 to 2', 'Clean the logs and read June against the targets.'), ('3 to 5', 'Compare guns and two-player on equal terms, and count the hits each bug takes.'), ('6 to 8', "Coming back, the line at Flatland, and Bradley's setting 5: the evidence behind the answers to Robert."),
 ('9', 'A replay model of the game, checked against June.'), ('10 to 11', 'The six changes one at a time, what was rejected, and what happens if a cell is moved a notch.'), ('12 to 13', 'Forecast for v1.0 with ranges, and what two weeks in July can tell us.'),
 ('How the model works', None),
 ('', "It takes every June start from wave 1-1, with that customer's gun, partner and aim as logged, and plays it again on a new set of numbers, frame by frame, under combat rules r7. Continues are included at the June rate for that sort of player and that length of credit."),
 ('', 'Aim is estimated per credit from hits and shots, and pulled toward the average for that sort of player when the credit was short.'),
 ('What it assumes', None),
 ('', 'July brings the same kind of crowd, choosing guns in the same proportions and continuing as often for a given length of play.'), ('', 'Players do not change how they aim because the numbers changed.'), ('', 'Targets T1, T2 and T4 are read exactly as rev 3 says. T5 is read as the whole June crowd handed each gun in turn, half solo and half paired, because rev 3 asks for the same sort of player either way. T6 is read gun by gun and the lowest is reported.'),
 ('To run it again', None), ('', 'workings_code/run_workings.py rebuilds this workbook from the June files. model.py holds the rules and the crowd, wave_sim.c the frame-by-frame play (needs gcc or clang). run_output.txt is the printed output.')]
def write(sheets, path):
    wb = Workbook(); ws = wb.active; ws.title = 'Read me'; ws['A1'] = 'Night Shift at Silo 9: workings for v1.0'; ws['A1'].font = Font(name='Calibri', bold=True, size=14); ws.column_dimensions['A'].width = 12; ws.column_dimensions['B'].width = 110; r = 3
    for a, b in INTRO:
        ws.cell(r, 1, a).font = Font(name='Calibri', bold=True)
        if b: ws.cell(r, 1).alignment = Alignment(vertical='top'); ws.cell(r, 2, b).alignment = Alignment(wrap_text=True, vertical='top'); ws.row_dimensions[r].height = 15*(1+len(b)//112)
        elif r > 3: pass
        r += 1
    ws.sheet_view.showGridLines = False; ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    for name, title, parts in sheets:
        ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False; ws['A1'] = title; ws['A1'].font = Font(name='Calibri', bold=True, size=13); r = 3; wide = {}
        ncol = max([len(p.columns) for p in parts if not isinstance(p, str)]+[4])
        for p in parts:
            if isinstance(p, str): notes = True; ws.cell(r, 1, p).alignment = Alignment(wrap_text=True, vertical='top'); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=max(6, min(ncol, 9))); ws.cell(r, 1).font = Font(name='Calibri', italic=True, color='44525B'); ws.row_dimensions[r].height = 15*(1+len(p)//105); r += 2; continue
            for j, h in enumerate(p.columns, 1):
                x = ws.cell(r, j, h); x.font = Font(name='Calibri', bold=True, color='FFFFFF'); x.fill = HEAD; x.alignment = Alignment(wrap_text=True, vertical='center')
            ws.row_dimensions[r].height = 46; r += 1
            for row in p.itertuples(index=False):
                for j, v in enumerate(row, 1):
                    if v is None or v != v: v = None
                    elif hasattr(v, 'item'): v = v.item()
                    x = ws.cell(r, j, v); x.border = Border(bottom=LINE); x.alignment = Alignment(wrap_text=j == 1 or (isinstance(v, str) and len(v) > 30), vertical='top', horizontal='left' if j == 1 or (isinstance(v, str) and len(v) > 30) else 'center')
                    if isinstance(row[0], str) and row[0] == 'TARGET': x.fill = PatternFill('solid', fgColor='E8EEF1'); x.font = Font(name='Calibri', bold=True)
                    if isinstance(row[0], str) and row[0] == 'v1.0' or 'chosen' in [q for q in row if isinstance(q, str)]: x.fill = PatternFill('solid', fgColor='FFF2B3')
                    wide[j] = max(wide.get(j, 0), min(len(str(v if v is not None else '')), 46))
                r += 1
            r += 1
        for j in range(1, ncol+1): ws.column_dimensions[get_column_letter(j)].width = max(13, wide.get(j, 0)+2) if j > 1 else max(22, wide.get(1, 0)+2)
        ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)
