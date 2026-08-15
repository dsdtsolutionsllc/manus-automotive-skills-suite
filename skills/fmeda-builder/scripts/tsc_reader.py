"""
TSC Reader — Extract safety mechanisms and baseline DC% from a TSC workbook.

Returns a dict mapping (node_id, mechanism_id) to (mechanism_name, default_dc).
"""

from openpyxl import load_workbook


def read_tsc(tsc_path: str) -> dict:
    """
    Read the TSC's 05_Safety_Mechanisms_From_TSC tab and extract:
    - Mechanism ID
    - Mechanism Name
    - Default DC%
    - Linked Node ID (optional)

    Returns: {(node_id, mech_id): {name, dc}}
    """
    wb = load_workbook(tsc_path, data_only=True)
    if "05_Safety_Mechanisms_From_TSC" not in wb.sheetnames:
        return {}

    ws = wb["05_Safety_Mechanisms_From_TSC"]
    mechanisms = {}

    # Scan for header row (usually row 4 or 5)
    header_row = None
    for r in range(1, 10):
        cell_val = ws.cell(r, 1).value
        if cell_val and "Mechanism ID" in str(cell_val):
            header_row = r
            break

    if not header_row:
        return {}

    # Identify columns
    col_mech_id = None
    col_mech_name = None
    col_dc = None
    col_node = None

    for c in range(1, 20):
        h = ws.cell(header_row, c).value
        if not h:
            continue
        h = str(h).lower()
        if "mechanism id" in h:
            col_mech_id = c
        elif "mechanism name" in h:
            col_mech_name = c
        elif "default dc" in h or "dc%" in h:
            col_dc = c
        elif "node" in h or "linked" in h:
            col_node = c

    # Parse rows
    for r in range(header_row + 1, ws.max_row + 1):
        mech_id = ws.cell(r, col_mech_id).value if col_mech_id else None
        mech_name = ws.cell(r, col_mech_name).value if col_mech_name else None
        dc_str = ws.cell(r, col_dc).value if col_dc else "0%"
        node_id = ws.cell(r, col_node).value if col_node else ""

        if not mech_id:
            continue

        # Parse DC% (strip %, convert to float)
        try:
            if isinstance(dc_str, str):
                dc_val = float(dc_str.replace("%", "").strip())
            else:
                dc_val = float(dc_str) if dc_str else 0.0
        except (ValueError, TypeError):
            dc_val = 0.0

        mech_id = str(mech_id).strip()
        mech_name = str(mech_name).strip() if mech_name else ""
        node_id = str(node_id).strip() if node_id else ""

        key = (node_id, mech_id) if node_id else (None, mech_id)
        mechanisms[key] = {"name": mech_name, "dc": dc_val}

    return mechanisms


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python tsc_reader.py <tsc.xlsx>")
        sys.exit(1)
    mechs = read_tsc(sys.argv[1])
    import json
    print(json.dumps(mechs, indent=2))
