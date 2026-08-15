"""
TARA Reader — extracts cybersecurity goals, assets, threat scenarios, and risk values
from TARA xlsx workbook.

The reader looks for:
1. 11_Cybersecurity_Goals tab (if present, preferred source)
2. 09_Risk_Determination tab (falls back if no CSG tab; derives CSGs from high-risk threats)
3. Asset mapping and threat scenario details from relevant tabs

Returns:
  - List of cybersecurity goal objects with threat references, assets, risk values, CAL guidance
  - Threat scenario echo data for traceability
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


def read_tara_xlsx(tara_path: str) -> dict[str, Any]:
    """
    Extract cybersecurity goals and related data from a TARA xlsx file.

    Returns:
      {
        "csg_goals": [{"csg_id", "threat_scenario_id", "asset", "cs_goal_text", "risk_value", "cal_guidance"}, ...],
        "threat_scenarios": [{"threat_id", "asset", "threat_description", "risk_value"}, ...],
        "assets": ["Asset1", "Asset2", ...],
        "metadata": {"source_tab": "11_Cybersecurity_Goals" | "09_Risk_Determination", "row_count": N}
      }
    """

    wb = load_workbook(tara_path, data_only=True)
    result = {
        "csg_goals": [],
        "threat_scenarios": [],
        "assets": set(),
        "metadata": {"source_tab": None, "row_count": 0}
    }

    # Try to read from 11_Cybersecurity_Goals first
    if "11_Cybersecurity_Goals" in wb.sheetnames:
        result.update(_read_csg_tab(wb["11_Cybersecurity_Goals"], result))
        result["metadata"]["source_tab"] = "11_Cybersecurity_Goals"
    # Fall back to 09_Risk_Determination
    elif "09_Risk_Determination" in wb.sheetnames:
        result.update(_read_risk_determination_tab(wb["09_Risk_Determination"], result))
        result["metadata"]["source_tab"] = "09_Risk_Determination"

    wb.close()

    # Convert assets set to sorted list
    result["assets"] = sorted(list(result["assets"]))

    return result


def _read_csg_tab(ws, result: dict) -> dict:
    """
    Read 11_Cybersecurity_Goals tab directly.
    Expected columns (after header):
      CSG_ID, Threat_Scenario_ID, Asset, CS_Goal_Text, Risk_Value, CAL_Guidance, Properties...
    """
    goals = []
    threats = []
    assets = result["assets"]

    # Detect header row (usually row 1)
    header_row = None
    for row_idx in range(1, 5):
        cell = ws.cell(row_idx, 1).value
        if cell and "CSG" in str(cell):
            header_row = row_idx
            break

    if not header_row:
        header_row = 1

    # Read headers
    headers = {}
    for col_idx in range(1, 20):
        header_val = ws.cell(header_row, col_idx).value
        if header_val:
            headers[header_val.lower().replace(" ", "_")] = col_idx

    # Read data rows
    for row_idx in range(header_row + 1, ws.max_row + 1):
        csg_id = ws.cell(row_idx, headers.get("csg_id", 1)).value
        if not csg_id:
            continue

        threat_id = ws.cell(row_idx, headers.get("threat_scenario_id", 2)).value or f"THREAT-{csg_id}"
        asset = ws.cell(row_idx, headers.get("asset", 3)).value or "Unknown"
        cs_goal = ws.cell(row_idx, headers.get("cs_goal_text", 4)).value or f"Prevent {threat_id}"
        risk_val = ws.cell(row_idx, headers.get("risk_value", 5)).value or 3

        # Attempt to extract CAL from risk value or explicit CAL column
        cal_guidance = _suggest_cal(int(risk_val) if isinstance(risk_val, int) else 3)

        goals.append({
            "csg_id": str(csg_id),
            "threat_scenario_id": str(threat_id),
            "asset": str(asset),
            "cs_goal_text": str(cs_goal),
            "risk_value": int(risk_val) if isinstance(risk_val, int) else 3,
            "cal_guidance": cal_guidance
        })

        threats.append({
            "threat_id": str(threat_id),
            "asset": str(asset),
            "threat_description": str(cs_goal),
            "risk_value": int(risk_val) if isinstance(risk_val, int) else 3
        })

        assets.add(str(asset))

    result["csg_goals"] = goals
    result["threat_scenarios"] = _deduplicate_threats(threats)
    result["metadata"]["row_count"] = len(goals)

    return result


def _read_risk_determination_tab(ws, result: dict) -> dict:
    """
    Read 09_Risk_Determination tab and derive CSGs from high-risk threat scenarios.
    Expected columns: Threat_ID, Asset, Description, Risk_Value, Severity, ...

    Filters for Risk_Value >= 3 (high risk) and creates a CSG per high-risk threat.
    """
    goals = []
    threats = []
    assets = result["assets"]

    # Detect header row
    header_row = None
    for row_idx in range(1, 5):
        cell = ws.cell(row_idx, 1).value
        if cell and ("threat" in str(cell).lower() or "scenario" in str(cell).lower()):
            header_row = row_idx
            break

    if not header_row:
        header_row = 1

    # Read headers (flexible column detection)
    headers = {}
    for col_idx in range(1, 20):
        header_val = ws.cell(header_row, col_idx).value
        if header_val:
            h_lower = str(header_val).lower().replace(" ", "_")
            headers[h_lower] = col_idx

    # Map flexible header names
    threat_col = headers.get("threat_id", headers.get("threat_scenario_id", 1))
    asset_col = headers.get("asset", 2)
    desc_col = headers.get("description", headers.get("threat_description", 3))
    risk_col = headers.get("risk_value", headers.get("risk", 4))

    csg_counter = 0
    for row_idx in range(header_row + 1, ws.max_row + 1):
        threat_id = ws.cell(row_idx, threat_col).value
        if not threat_id:
            continue

        asset = ws.cell(row_idx, asset_col).value or "Unknown"
        desc = ws.cell(row_idx, desc_col).value or str(threat_id)
        risk_val = ws.cell(row_idx, risk_col).value

        try:
            risk_int = int(risk_val) if risk_val else 1
        except (ValueError, TypeError):
            risk_int = 1

        # Only include high-risk threats (risk value >= 3)
        if risk_int >= 3:
            csg_counter += 1
            csg_id = f"CSG-{csg_counter:03d}"
            cal_guidance = _suggest_cal(risk_int)

            goals.append({
                "csg_id": csg_id,
                "threat_scenario_id": str(threat_id),
                "asset": str(asset),
                "cs_goal_text": f"Prevent {desc}",
                "risk_value": risk_int,
                "cal_guidance": cal_guidance
            })

            threats.append({
                "threat_id": str(threat_id),
                "asset": str(asset),
                "threat_description": str(desc),
                "risk_value": risk_int
            })

            assets.add(str(asset))

    result["csg_goals"] = goals
    result["threat_scenarios"] = _deduplicate_threats(threats)
    result["metadata"]["row_count"] = len(goals)

    return result


def _suggest_cal(risk_value: int) -> str:
    """
    Auto-suggest CAL (Cybersecurity Assurance Level) based on risk value.

    CAL 4 (Highest): Risk Value 5 + severe safety impact
    CAL 3: Risk Value 4
    CAL 2: Risk Value 3
    CAL 1: Risk Value 1-2
    """
    if risk_value >= 5:
        return "CAL 4"
    elif risk_value == 4:
        return "CAL 3"
    elif risk_value == 3:
        return "CAL 2"
    else:
        return "CAL 1"


def _deduplicate_threats(threats: list[dict]) -> list[dict]:
    """Remove duplicate threat scenarios by threat_id."""
    seen = {}
    for threat in threats:
        tid = threat["threat_id"]
        if tid not in seen:
            seen[tid] = threat
    return list(seen.values())


def main():
    if len(sys.argv) < 2:
        print("Usage: python tara_reader.py <tara.xlsx>")
        sys.exit(1)

    tara_path = sys.argv[1]
    result = read_tara_xlsx(tara_path)
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
