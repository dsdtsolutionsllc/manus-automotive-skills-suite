"""Traceability Matrix builder - generates ISO 26262 bidirectional RTM."""

from __future__ import annotations

import json
import sys
from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

NAVY = "1F3864"
LIGHT_BLUE = "D9E2F3"

def main(input_json: str, output_xlsx: str):
    with open(input_json) as f:
        data = json.load(f)

    wb = Workbook()
    wb.remove(wb.active)

    item = data.get("item", {})

    ws = wb.create_sheet("Title")
    ws.merge_cells("A2:C2")
    c = ws["A2"]
    c.value = "Traceability Matrix"
    c.font = Font(name="Calibri", size=16, bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor=NAVY)
    c.alignment = Alignment(horizontal="center")

    ws = wb.create_sheet("Forward Traceability")
    ws["A1"] = "Forward Traceability"
    ws["A1"].font = Font(size=12, bold=True)

    ws = wb.create_sheet("Backward Traceability")
    ws["A1"] = "Backward Traceability"
    ws["A1"].font = Font(size=12, bold=True)

    ws = wb.create_sheet("Coverage Analysis")
    ws["A1"] = "Coverage Analysis Report"
    ws["A1"].font = Font(size=12, bold=True)

    ws = wb.create_sheet("References")
    ws["A1"] = "References"
    ws["A1"].font = Font(size=14, bold=True)

    wb.save(output_xlsx)
    print(f"Traceability Matrix generated: {output_xlsx}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <input.json> <output.xlsx>")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
