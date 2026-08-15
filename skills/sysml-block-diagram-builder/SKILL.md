---
name: sysml-block-diagram-builder
description: Generate an audit-ready SysML Block Definition Diagram and Internal Block Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing blocks, properties, parts, ports (flow, full, proxy), connectors, item flows, and value type definitions for system structural modeling in Cameo, Rhapsody, or Capella import. Use this skill when the user mentions sysml block diagram builder.
---

# sysml-block-diagram-builder

Generate an audit-ready SysML Block Definition Diagram and Internal Block Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing blocks, properties, parts, ports (flow, full, proxy), connectors, item flows, and value type definitions for system structural modeling in Cameo, Rhapsody, or Capella import.

**Use this skill whenever the user mentions SysML block diagram, BDD, IBD, system structural model, block hierarchy, flow ports, or proxy ports.**

## Generates
- 11-tab audit-ready xlsx workbook
- Blocks with <<block>>, <<actor>> stereotypes
- Properties, parts, reference properties per block
- Flow, full, and proxy port definitions
- Connector topology and item flows
- Value type and interface definitions
- Validation rules per SysML 1.6/2.0

## Tabs
0_Title, 1_Document_Control, 2_Model_Header, 3_Block_Catalog, 4_Property_Catalog, 5_Part_Reference_Properties, 6_Port_Catalog, 7_Connector_Catalog, 8_Item_Flow_Catalog, 9_Value_Type_Definitions, 10_References

## Input
- User description of system blocks, hierarchy, ports, flows
- Block relationships and connector topology
- Port flow directions and interface requirements

## Output
- Cameo/Rhapsody/Capella import ready
- All blocks stereotyped and validated
- Ports fully typed with directions
- Item flows on connectors mapped
