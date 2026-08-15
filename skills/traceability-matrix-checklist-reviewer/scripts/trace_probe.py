"""Probe a Traceability Matrix xlsx and extract structured data."""

from dataclasses import dataclass, field
from openpyxl import load_workbook

@dataclass
class ProbedTraceMatrix:
    title: str = "Traceability Matrix"
    doc_id: str = "TM-001"
    revision: str = "1.0"
    elements: list = field(default_factory=list)
    orphan_reqs: list = field(default_factory=list)
    orphan_tests: list = field(default_factory=list)

def probe_trace_matrix(xlsx_path: str) -> ProbedTraceMatrix:
    """Extract metadata from Traceability Matrix xlsx."""
    try:
        wb = load_workbook(xlsx_path, data_only=True)
    except Exception as e:
        raise ValueError(f"Cannot open {xlsx_path}: {e}")

    probed = ProbedTraceMatrix()

    # Extract from Trace Source Catalog
    if "Trace Source Catalog" in wb.sheetnames:
        ws = wb["Trace Source Catalog"]
        for row in ws.iter_rows(min_row=2, max_row=500, min_col=1, max_col=4, values_only=True):
            if row and row[0]:
                probed.elements.append({
                    "category": row[0],
                    "id": row[1] if len(row) > 1 else "",
                    "title": row[2] if len(row) > 2 else "",
                    "type": row[3] if len(row) > 3 else ""
                })

    # Extract orphans from Coverage Analysis
    if "Coverage Analysis" in wb.sheetnames:
        ws = wb["Coverage Analysis"]
        for row in ws.iter_rows(min_row=6, max_row=7, min_col=1, max_col=2, values_only=True):
            if row and "Orphan" in str(row[0]):
                probed.orphan_reqs.append(row[1] or 0)

    return probed
