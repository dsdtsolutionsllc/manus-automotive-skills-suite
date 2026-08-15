"""
CS Goals Reader — extracts cybersecurity goals from cs-goals-builder xlsx.

Reads the cybersecurity goals tab and returns a list of goal dicts.
"""

from openpyxl import load_workbook


def read_cs_goals(cs_goals_path: str) -> dict:
    """Extract item metadata and cybersecurity goals from a cs-goals-builder xlsx."""
    wb = load_workbook(cs_goals_path, data_only=True)

    # Item metadata
    item: dict[str, str] = {}
    if "00_Title_Page" in wb.sheetnames:
        ws = wb["00_Title_Page"]
        for r in range(6, 25):
            label = ws.cell(row=r, column=2).value
            value = ws.cell(row=r, column=3).value
            if label and value:
                item[str(label).strip()] = str(value).strip()
        title_text = ws.cell(row=3, column=1).value or ""
        if title_text:
            item["Item Title"] = title_text

    # Cybersecurity goals
    csg: list[dict] = []
    goal_tab = None
    for sheet_name in wb.sheetnames:
        if "goal" in sheet_name.lower() or "csg" in sheet_name.lower():
            goal_tab = sheet_name
            break

    if not goal_tab:
        raise ValueError("CS Goals workbook is missing cybersecurity goals tab.")

    ws = wb[goal_tab]
    for r in range(5, ws.max_row + 1):
        csg_id = ws.cell(row=r, column=1).value
        if not csg_id or not str(csg_id).startswith("CSG-"):
            continue
        csg.append({
            "csg_id": str(csg_id),
            "threat": ws.cell(row=r, column=2).value or "",
            "asset": ws.cell(row=r, column=3).value or "",
            "cal": (ws.cell(row=r, column=4).value or "CAL-3"),
            "driving_tara_ids": ws.cell(row=r, column=5).value or "",
            "csg_text": ws.cell(row=r, column=6).value or "",
        })

    if not csg:
        raise ValueError("CS Goals workbook contained no cybersecurity goals.")

    return {"item": item, "cybersecurity_goals": csg, "cs_goals_path": cs_goals_path}
