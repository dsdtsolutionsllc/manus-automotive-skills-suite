"""
SysML Block Definition Diagram (BDD) and Internal Block Diagram (IBD) builder.

Generates an 11-tab xlsx for authoring blocks, properties, parts, ports (flow/full/proxy),
connectors, item flows, and value type definitions per OMG SysML 1.6 and 2.0.

Usage:
    python generate_sysml_block.py <output.xlsx> [--title "System Name"] [--author "Name"]
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


# ---------------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------------

FONT_NAME = "Calibri"
NAVY = "1F3864"
LIGHT_BLUE = "D9E2F3"
ALT_ROW = "F2F2F2"
NAVY_BORDER = Side(border_style="thin", color=NAVY)
BORDER_ALL = Border(left=NAVY_BORDER, right=NAVY_BORDER, top=NAVY_BORDER, bottom=NAVY_BORDER)


def style_title(ws, row, last_col, text):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=last_col)
    cell = ws.cell(row=row, column=1, value=text)
    cell.font = Font(name=FONT_NAME, size=14, bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor=NAVY)
    cell.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[row].height = 28


def style_header(ws, row, headers):
    for col, h in enumerate(headers, start=1):
        cell = ws.cell(row=row, column=col, value=h)
        cell.font = Font(name=FONT_NAME, size=11, bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        cell.border = BORDER_ALL
    ws.row_dimensions[row].height = 24


def style_data(ws, row, values, alt=False):
    fill = PatternFill("solid", fgColor=ALT_ROW) if alt else PatternFill()
    for col, val in enumerate(values, start=1):
        cell = ws.cell(row=row, column=col, value=val)
        cell.font = Font(name=FONT_NAME, size=10)
        cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        cell.fill = fill
        cell.border = BORDER_ALL


# ---------------------------------------------------------------------------
# Tab builders
# ---------------------------------------------------------------------------

def build_title_tab(wb, system_name="Unnamed System"):
    ws = wb.active
    ws.title = "0_Title"
    ws.column_dimensions["A"].width = 60

    style_title(ws, 1, 4, "SysML Block Definition Diagram (BDD) / Internal Block Diagram (IBD)")
    ws.cell(row=3, column=1, value="System Name").font = Font(bold=True)
    ws.cell(row=3, column=2, value=system_name)
    ws.cell(row=4, column=1, value="Created").font = Font(bold=True)
    ws.cell(row=4, column=2, value=str(date.today()))
    ws.cell(row=5, column=1, value="Standard").font = Font(bold=True)
    ws.cell(row=5, column=2, value="OMG SysML 1.6 / 2.0")
    ws.cell(row=7, column=1, value="Tabs").font = Font(bold=True, size=12)
    tabs = [
        "1_Document_Control - version, approvals",
        "2_Model_Header - context and scope",
        "3_Block_Catalog - all blocks with stereotypes",
        "4_Property_Catalog - block properties",
        "5_Part_Reference_Properties - parts and references",
        "6_Port_Catalog - flow, full, proxy ports",
        "7_Connector_Catalog - connector definitions",
        "8_Item_Flow_Catalog - item flows and interfaces",
        "9_Value_Type_Definitions - data types",
        "10_References - external model references"
    ]
    for i, tab in enumerate(tabs, start=8):
        ws.cell(row=i, column=2, value=tab)


def build_document_control_tab(wb, system_name="Unnamed System", author=""):
    ws = wb.create_sheet("1_Document_Control")
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 40

    style_title(ws, 1, 4, "Document Control")
    style_header(ws, 3, ["Field", "Value", "Notes", "Status"])

    data = [
        ["System", system_name, "Block definition domain", ""],
        ["Version", "1.0", "Initial release", "Draft"],
        ["Author", author or "To be assigned", "", ""],
        ["Reviewed By", "", "SysML SME review", "Pending"],
        ["Approved By", "", "Project lead", "Pending"],
        ["Classification", "Internal", "Access level", ""],
        ["Standard Compliance", "OMG SysML 1.6 / 2.0", "Well-formedness rules", ""],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_model_header_tab(wb):
    ws = wb.create_sheet("2_Model_Header")
    ws.column_dimensions["A"].width = 25
    ws.column_dimensions["B"].width = 50

    style_title(ws, 1, 3, "Model Context and Scope")
    style_header(ws, 3, ["Property", "Value", "Description"])

    data = [
        ["Model Purpose", "System structural definition", "Define component hierarchy and interfaces"],
        ["Modeling Viewpoint", "Structural/Compositional", "Emphasizes blocks and their composition"],
        ["Scope Boundaries", "To be defined by user", "Identify system extent and boundaries"],
        ["Environment", "To be defined by user", "Context and external actors"],
        ["Key Assumptions", "To be defined by user", "Design and analysis assumptions"],
        ["Modeling Tool", "Cameo / Rhapsody / Capella", "Target import environment"],
        ["Model Element Count (est.)", "", "Total blocks, ports, connectors"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_block_catalog_tab(wb):
    ws = wb.create_sheet("3_Block_Catalog")
    ws.column_dimensions["A"].width = 25
    ws.column_dimensions["B"].width = 15
    ws.column_dimensions["C"].width = 40
    ws.column_dimensions["D"].width = 15
    ws.column_dimensions["E"].width = 20

    style_title(ws, 1, 5, "Block Catalog")
    style_header(ws, 3, ["Block Name", "Stereotype", "Description", "Parent Block", "Multiplicity"])

    data = [
        ["System", "<<block>>", "Top-level system block", "", "1"],
        ["Subsystem_A", "<<block>>", "Major subsystem", "System", "1"],
        ["Subsystem_B", "<<block>>", "Major subsystem", "System", "1"],
        ["Component_A1", "<<block>>", "Component under Subsystem_A", "Subsystem_A", "1..n"],
        ["ExternalActor", "<<actor>>", "External system entity", "", "1"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_property_catalog_tab(wb):
    ws = wb.create_sheet("4_Property_Catalog")
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 20
    ws.column_dimensions["C"].width = 20
    ws.column_dimensions["D"].width = 15
    ws.column_dimensions["E"].width = 30

    style_title(ws, 1, 5, "Property Catalog")
    style_header(ws, 3, ["Block Name", "Property Name", "Type", "Multiplicity", "Description"])

    data = [
        ["System", "speed", "Real", "1", "System operational speed"],
        ["System", "mode", "String", "1", "Current system mode"],
        ["Subsystem_A", "temperature", "Real", "1", "Operating temperature"],
        ["Component_A1", "id", "String", "1", "Component identifier"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_part_reference_tab(wb):
    ws = wb.create_sheet("5_Part_Reference_Properties")
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 20
    ws.column_dimensions["C"].width = 20
    ws.column_dimensions["D"].width = 15
    ws.column_dimensions["E"].width = 30

    style_title(ws, 1, 5, "Part and Reference Properties")
    style_header(ws, 3, ["Owner Block", "Part Name", "Part Type", "Multiplicity", "Description"])

    data = [
        ["System", "subsystem_a_part", "Subsystem_A", "1", "Instance of Subsystem_A"],
        ["System", "subsystem_b_part", "Subsystem_B", "1", "Instance of Subsystem_B"],
        ["Subsystem_A", "component_a1", "Component_A1", "1..3", "Components in subsystem"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_port_catalog_tab(wb):
    ws = wb.create_sheet("6_Port_Catalog")
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 20
    ws.column_dimensions["C"].width = 15
    ws.column_dimensions["D"].width = 15
    ws.column_dimensions["E"].width = 15
    ws.column_dimensions["F"].width = 30

    style_title(ws, 1, 6, "Port Catalog")
    style_header(ws, 3, ["Owner Block", "Port Name", "Port Type", "Flow Type", "Direction", "Description"])

    data = [
        ["System", "data_in", "FlowPort", "continuous", "in", "Input data stream"],
        ["System", "control_out", "FlowPort", "discrete", "out", "Output control signal"],
        ["System", "power_flow", "FlowPort", "continuous", "in", "Power input"],
        ["Subsystem_A", "service_port", "FullPort", "", "provides", "Provided service interface"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_connector_catalog_tab(wb):
    ws = wb.create_sheet("7_Connector_Catalog")
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 20
    ws.column_dimensions["C"].width = 20
    ws.column_dimensions["D"].width = 20
    ws.column_dimensions["E"].width = 30

    style_title(ws, 1, 5, "Connector Catalog")
    style_header(ws, 3, ["Connector Name", "Source Port", "Target Port", "Connector Type", "Description"])

    data = [
        ["conn_1", "System.data_in", "Subsystem_A.data_out", "ItemFlow", "Data exchange"],
        ["conn_2", "Subsystem_A.service_port", "Component_A1.service_req", "ItemFlow", "Service request"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_item_flow_catalog_tab(wb):
    ws = wb.create_sheet("8_Item_Flow_Catalog")
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 20
    ws.column_dimensions["C"].width = 20
    ws.column_dimensions["D"].width = 15
    ws.column_dimensions["E"].width = 30

    style_title(ws, 1, 5, "Item Flow Catalog")
    style_header(ws, 3, ["Connector Name", "Item Type", "Multiplicity", "Direction", "Description"])

    data = [
        ["conn_1", "DataPacket", "1..*", "unidirectional", "Streaming data packets"],
        ["conn_2", "ServiceRequest", "1", "bidirectional", "Service request/response"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_value_type_tab(wb):
    ws = wb.create_sheet("9_Value_Type_Definitions")
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 15
    ws.column_dimensions["C"].width = 40
    ws.column_dimensions["D"].width = 20

    style_title(ws, 1, 4, "Value Type and Interface Definitions")
    style_header(ws, 3, ["Type Name", "Base Type", "Description", "Unit"])

    data = [
        ["DataPacket", "Structure", "Exchanged data unit", "bytes"],
        ["ServiceRequest", "Interface", "Service interface definition", ""],
        ["Temperature", "Real", "Temperature measurement", "Celsius"],
        ["Identifier", "String", "Unique identifier", ""],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def build_references_tab(wb):
    ws = wb.create_sheet("10_References")
    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 50

    style_title(ws, 1, 2, "References and External Models")
    style_header(ws, 3, ["Reference", "Description"])

    data = [
        ["OMG SysML 1.6 Specification", "https://www.omg.org/spec/SysML/1.6"],
        ["OMG SysML 2.0 Specification", "https://www.omg.org/spec/SysML/2.0"],
        ["Cameo Systems Modeler", "Import-ready format"],
        ["IBM Rational Rhapsody", "XMI export compatible"],
        ["Capella", "Interchange model format"],
    ]

    for i, row_data in enumerate(data, start=4):
        style_data(ws, i, row_data, alt=(i % 2 == 0))


def main():
    parser = argparse.ArgumentParser(description="Generate SysML Block Diagram authoring workbook")
    parser.add_argument("output", nargs="?", default="sysml_block_diagram.xlsx")
    parser.add_argument("--title", default="Unnamed System")
    parser.add_argument("--author", default="")

    args = parser.parse_args()

    wb = Workbook()
    build_title_tab(wb, args.title)
    build_document_control_tab(wb, args.title, args.author)
    build_model_header_tab(wb)
    build_block_catalog_tab(wb)
    build_property_catalog_tab(wb)
    build_part_reference_tab(wb)
    build_port_catalog_tab(wb)
    build_connector_catalog_tab(wb)
    build_item_flow_catalog_tab(wb)
    build_value_type_tab(wb)
    build_references_tab(wb)

    wb.save(args.output)
    print(f"Block diagram workbook saved to {args.output}")


if __name__ == "__main__":
    main()
