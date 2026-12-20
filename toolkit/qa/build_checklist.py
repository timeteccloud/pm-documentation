"""Build a module's test checklist workbook from its release files.

A module's tests live in products/<product>/qa/<module>/, one JSON file per
release tested (<release>.json, such as v26.12.9.1.json). This script writes
products/<product>/qa/<module>.xlsx: one tab per release, named after it, in
release order, and a Summary sheet with one row per release.

    python toolkit/qa/build_checklist.py products/<product>/qa/<module>
    python toolkit/qa/build_checklist.py --template <out.xlsx>   # the blank template

The JSON's fields are listed in .claude/skills/write-test-checklist/references/format-rules.md.
"""
import json
import re
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

FONT = 'Arial'
RESULTS = ['P', 'F', 'not actual', 'blocked', 'not run']
RESULT_COLOURS = {'P': '00A651', 'F': 'FF0000', 'blocked': 'C55A11', 'not actual': '7F7F7F'}
HEADERS = ['Test Case ID', 'Req', 'Summary', 'Precondition', 'Steps',
           'Expected result', 'Actual result', 'Results', 'Comments']
WIDTHS = [13, 10, 34, 22, 40, 46, 36, 10, 24]
FIELDS = [  # (label, JSON key) pairs, two per row
    (('Requirement document (URS / SRS, version)', 'requirement_document'), ('Module / feature', 'module')),
    (('Environment URL', 'environment_url'), ('Test account (role, organisation)', 'test_account')),
    (('Tester', 'tester'), ('Test date', 'test_date')),
]
HDR = 9            # the column headers' row
FIRST = HDR + 1    # the first test case's row
BLANK_ROWS = 30    # empty rows the template offers

thin = Side(style='thin', color='A6A6A6')
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical='top')
HEAD_FILL = PatternFill('solid', fgColor='9CC3CF')
LABEL_FILL = PatternFill('solid', fgColor='DDEBF0')


def numbered(lines):
    if isinstance(lines, str):
        return lines
    return '\n'.join(f'{i}. {line}' for i, line in enumerate(lines, 1))


def release_key(name):
    """v26.12.9.1 sorts after v26.12.8.2, and v26.12.10.1 after both."""
    return [int(n) if n.isdigit() else n for n in re.split(r'(\d+)', name)]


def write_release(ws, data):
    ws['A1'] = f"Test Suite: {data.get('module', '')} {ws.title}".strip()
    ws['A1'].font = Font(name=FONT, size=14, bold=True)
    ws['A2'] = ('Fill in the white cells. Req: the URS or SRS requirement ID each test checks '
                '(e.g. URS-05 or FR-3). Results: pick from the list (P = passed, F = failed, '
                'not actual, blocked, not run).')
    ws['A2'].font = Font(name=FONT, size=9, italic=True, color='595959')

    def field(row, l1, l2, v1, v2, label, value):
        ws.merge_cells(start_row=row, start_column=l1, end_row=row, end_column=l2)
        ws.merge_cells(start_row=row, start_column=v1, end_row=row, end_column=v2)
        for col in range(l1, v2 + 1):
            cell = ws.cell(row=row, column=col)
            cell.border = BOX
            if col <= l2:
                cell.fill = LABEL_FILL
        lab = ws.cell(row=row, column=l1, value=label)
        lab.font = Font(name=FONT, size=10, bold=True)
        lab.alignment = Alignment(vertical='center', wrap_text=True)
        val = ws.cell(row=row, column=v1, value=value or None)
        val.font = Font(name=FONT, size=10)
        val.alignment = Alignment(vertical='center', wrap_text=True)

    for row, ((l1, k1), (l2, k2)) in enumerate(FIELDS, 3):
        field(row, 1, 2, 3, 5, l1, data.get(k1))
        field(row, 6, 6, 7, 9, l2, data.get(k2))
        ws.row_dimensions[row].height = 30
    ws.merge_cells('A6:B7')
    ws.merge_cells('C6:I7')
    ws['A6'] = 'General precondition'
    ws['A6'].font = Font(name=FONT, size=10, bold=True)
    ws['A6'].alignment = Alignment(vertical='center', wrap_text=True)
    ws['C6'] = data.get('general_precondition',
                        'Go to the environment URL and log in with the test account.')
    ws['C6'].font = Font(name=FONT, size=10)
    ws['C6'].alignment = WRAP
    for row in ws['A6:I7']:
        for cell in row:
            cell.border = BOX
            if cell.column <= 2:
                cell.fill = LABEL_FILL

    for i, (h, w) in enumerate(zip(HEADERS, WIDTHS), 1):
        cell = ws.cell(row=HDR, column=i, value=h)
        cell.font = Font(name=FONT, bold=True)
        cell.fill = HEAD_FILL
        cell.border = BOX
        cell.alignment = Alignment(horizontal='center', vertical='center')
        ws.column_dimensions[cell.column_letter].width = w

    cases = data.get('cases', [])
    rows = [[c.get('id'), c.get('req'), c.get('summary'), c.get('precondition'),
             numbered(c.get('steps', [])), numbered(c.get('expected', [])),
             c.get('actual'), c.get('result'),
             '\n'.join(x for x in [c.get('comments'), c.get('evidence') and f"Evidence: {c['evidence']}"] if x)]
            for c in cases]
    rows += [[f'TC-{len(cases) + n}'] + [None] * 8 for n in range(1, BLANK_ROWS + 1)] if not cases else []
    for r, values in enumerate(rows, FIRST):
        for col, v in enumerate(values, 1):
            cell = ws.cell(row=r, column=col, value=v or None)
            cell.font = Font(name=FONT, size=10)
            cell.alignment = WRAP
            cell.border = BOX
        ws.cell(row=r, column=8).alignment = Alignment(horizontal='center', vertical='top')
        if values[4]:
            ws.row_dimensions[r].height = max(30, 15 * (values[4].count('\n') + 1))
    last = FIRST + max(len(rows), 1) - 1

    dv = DataValidation(type='list', formula1='"' + ','.join(RESULTS) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f'H{FIRST}:H{last}')
    for value, colour in RESULT_COLOURS.items():
        ws.conditional_formatting.add(
            f'H{FIRST}:H{last}',
            CellIsRule(operator='equal', formula=[f'"{value}"'], font=Font(name=FONT, color=colour, bold=True)))
    ws.freeze_panes = f'A{FIRST}'
    ws.auto_filter.ref = f'A{HDR}:I{last}'
    return last


def write_summary(wb, tabs):
    s = wb.create_sheet('Summary')
    s['A1'] = 'Test run summary'
    s['A1'].font = Font(name=FONT, size=14, bold=True)
    heads = ['Release'] + RESULTS + ['Total', 'Pass rate']
    for i, h in enumerate(heads, 1):
        cell = s.cell(row=3, column=i, value=h)
        cell.font = Font(name=FONT, bold=True)
        cell.fill = HEAD_FILL
        cell.border = BOX
        s.column_dimensions[cell.column_letter].width = 14
    for r, (name, last) in enumerate(tabs, 4):
        ref = f"'{name}'"
        s.cell(row=r, column=1, value=name)
        for col, result in enumerate(RESULTS, 2):
            s.cell(row=r, column=col, value=f'=COUNTIF({ref}!$H${FIRST}:$H${last},"{result}")')
        s.cell(row=r, column=7, value=f'=COUNTA({ref}!$C${FIRST}:$C${last})')
        rate = s.cell(row=r, column=8, value=f'=IFERROR(B{r}/(B{r}+C{r}+E{r}),0)')
        rate.number_format = '0.0%'
        for col in range(1, 9):
            s.cell(row=r, column=col).font = Font(name=FONT)
            s.cell(row=r, column=col).border = BOX
    note = s.cell(row=5 + len(tabs), column=1,
                  value='One row per release tab. Pass rate = P / (P + F + blocked).')
    note.font = Font(name=FONT, size=9, italic=True, color='595959')


def build(releases, out):
    wb = Workbook()
    wb.remove(wb.active)
    tabs = []
    for name, data in releases:
        tabs.append((name, write_release(wb.create_sheet(name), data)))
    write_summary(wb, tabs)
    wb.calculation.fullCalcOnLoad = True   # the Summary counts recalculate on open
    wb.save(out)


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == '--template':
        build([('Release', {})], args[1])
        print(f'Wrote {args[1]}')
        return
    if len(args) != 1:
        sys.exit(__doc__)
    folder = Path(args[0]).resolve()
    files = sorted(folder.glob('*.json'), key=lambda p: release_key(p.stem))
    if not files:
        sys.exit(f'No <release>.json files in {folder}.')
    releases = []
    for f in files:
        data = json.loads(f.read_text(encoding='utf-8'))
        if data.get('release', f.stem) != f.stem:
            sys.exit(f'{f.name}: "release" is {data["release"]!r}; the file must be named after it.')
        releases.append((f.stem, data))
    out = folder.with_suffix('.xlsx')
    build(releases, out)
    print(f'Wrote {out} ({len(files)} release tab(s))')


if __name__ == '__main__':
    main()
