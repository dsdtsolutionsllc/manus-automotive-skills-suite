# MANIFEST

Machine-readable index of every skill in this suite. Generated from the converted tree, so the counts below are measured rather than asserted.

Source: [jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite) at commit `dc732bf565a5ae9869ca4f7b6422bc3b3a658e2f` (2026-08-14). Regenerate the structural checks behind the verification record with `python3 tools/verify_skills.py`. See `README.md` for import instructions, dependencies, and lifecycle chains.

## Suite totals

| Metric | Value |
|---|---:|
| Skills | 152 |
| Builder skills | 76 |
| Reviewer skills | 76 |
| Builder/reviewer pairs | 76 |
| Domains | 13 |
| Bundled scripts | 849 |
| Bundled reference documents | 213 |
| Bundled input templates | 39 |

## Field definitions

Each skill row carries the following fields.

| Field | Meaning |
|---|---|
| `skill` | Directory name under `skills/`, identical to the frontmatter `name`. |
| `role` | `builder` produces an engineering artifact; `reviewer` audits one. |
| `pair` | The counterpart skill in the same builder/reviewer pair. |
| `pairing` | `convention` when the reviewer name follows `BASE-checklist-reviewer`; `alias` for the two registered exceptions. |
| `domain` | Engineering domain, inferred with the same ordered prefix rules the source repository used. |
| `scripts` / `references` / `templates` | Counts of bundled resource files. |

## Pair index

One row per pair. The `pairing` column flags the two alias exceptions.

| # | Domain | Builder | Reviewer | Pairing |
|---:|---|---|---|---|
| 1 | safety | `dia-builder` | `dia-checklist-reviewer` | convention |
| 2 | safety | `fmeda-builder` | `fmeda-checklist-reviewer` | convention |
| 3 | safety | `fsc-builder` | `fsc-checklist-reviewer` | convention |
| 4 | safety | `hara-builder` | `hara-checklist-reviewer` | convention |
| 5 | safety | `hsi-builder` | `hsi-checklist-reviewer` | convention |
| 6 | safety | `hw-architecture-builder` | `hw-architecture-checklist-reviewer` | convention |
| 7 | safety | `hw-safety-reqs-builder` | `hw-safety-reqs-checklist-reviewer` | convention |
| 8 | safety | `item-definition-builder` | `item-def-checklist-reviewer` | alias |
| 9 | safety | `safety-case-builder` | `safety-case-checklist-reviewer` | convention |
| 10 | safety | `safety-plan-builder` | `safety-plan-checklist-reviewer` | convention |
| 11 | safety | `sw-arch-builder` | `sw-arch-checklist-reviewer` | convention |
| 12 | safety | `sw-fmea-builder` | `sw-fmea-checklist-reviewer` | convention |
| 13 | safety | `sw-hsis-builder` | `sw-hsis-checklist-reviewer` | convention |
| 14 | safety | `sw-sr-builder` | `sw-sr-checklist-reviewer` | convention |
| 15 | safety | `tsc-builder` | `tsc-checklist-reviewer` | convention |
| 16 | cyber | `cs-architecture-builder` | `cs-architecture-checklist-reviewer` | convention |
| 17 | cyber | `cs-concept-builder` | `cs-concept-checklist-reviewer` | convention |
| 18 | cyber | `cs-goals-builder` | `cs-goals-checklist-reviewer` | convention |
| 19 | cyber | `incident-response-plan-builder` | `incident-response-plan-checklist-reviewer` | convention |
| 20 | cyber | `secure-coding-guidelines-builder` | `secure-coding-guidelines-checklist-reviewer` | convention |
| 21 | cyber | `tara-builder` | `tara-checklist-reviewer` | convention |
| 22 | sotif | `sotif-analysis-builder` | `sotif-analysis-checklist-reviewer` | convention |
| 23 | sotif | `sotif-validation-strategy-builder` | `sotif-validation-strategy-checklist-reviewer` | convention |
| 24 | sotif | `triggering-conditions-builder` | `triggering-conditions-checklist-reviewer` | convention |
| 25 | quality | `5-why-builder` | `5-why-checklist-reviewer` | convention |
| 26 | quality | `8d-problem-solving-builder` | `8d-problem-solving-checklist-reviewer` | convention |
| 27 | quality | `apqp-plan-builder` | `apqp-plan-checklist-reviewer` | convention |
| 28 | quality | `control-plan-builder` | `control-plan-checklist-reviewer` | convention |
| 29 | quality | `dfmea-builder` | `dfmea-checklist-reviewer` | convention |
| 30 | quality | `fishbone-builder` | `fishbone-checklist-reviewer` | convention |
| 31 | quality | `msa-gage-rr-builder` | `msa-gage-rr-checklist-reviewer` | convention |
| 32 | quality | `pfmea-builder` | `pfmea-checklist-reviewer` | convention |
| 33 | quality | `ppap-package-builder` | `ppap-checklist-reviewer` | alias |
| 34 | quality | `spc-chart-builder` | `spc-chart-checklist-reviewer` | convention |
| 35 | aspice | `aspice-assessment-builder` | `aspice-assessment-checklist-reviewer` | convention |
| 36 | aspice | `aspice-gap-analysis-builder` | `aspice-gap-analysis-checklist-reviewer` | convention |
| 37 | aspice | `aspice-improvement-plan-builder` | `aspice-improvement-plan-checklist-reviewer` | convention |
| 38 | aspice | `aspice-process-evidence-builder` | `aspice-process-evidence-checklist-reviewer` | convention |
| 39 | autosar | `autosar-adaptive-app-builder` | `autosar-adaptive-app-checklist-reviewer` | convention |
| 40 | autosar | `autosar-bsw-config-builder` | `autosar-bsw-config-checklist-reviewer` | convention |
| 41 | autosar | `autosar-composition-builder` | `autosar-composition-checklist-reviewer` | convention |
| 42 | autosar | `autosar-rte-mapping-builder` | `autosar-rte-mapping-checklist-reviewer` | convention |
| 43 | autosar | `autosar-swc-builder` | `autosar-swc-checklist-reviewer` | convention |
| 44 | comms | `arxml-system-builder` | `arxml-system-checklist-reviewer` | convention |
| 45 | comms | `automotive-ethernet-builder` | `automotive-ethernet-checklist-reviewer` | convention |
| 46 | comms | `bus-load-analysis-builder` | `bus-load-analysis-checklist-reviewer` | convention |
| 47 | comms | `communication-matrix-builder` | `communication-matrix-checklist-reviewer` | convention |
| 48 | comms | `dbc-builder` | `dbc-checklist-reviewer` | convention |
| 49 | comms | `flexray-config-builder` | `flexray-config-checklist-reviewer` | convention |
| 50 | comms | `gateway-routing-builder` | `gateway-routing-checklist-reviewer` | convention |
| 51 | comms | `ldf-builder` | `ldf-checklist-reviewer` | convention |
| 52 | diagnostics | `cdd-builder` | `cdd-checklist-reviewer` | convention |
| 53 | diagnostics | `dem-config-builder` | `dem-config-checklist-reviewer` | convention |
| 54 | diagnostics | `dtc-catalog-builder` | `dtc-catalog-checklist-reviewer` | convention |
| 55 | diagnostics | `odx-builder` | `odx-checklist-reviewer` | convention |
| 56 | diagnostics | `uds-services-builder` | `uds-services-checklist-reviewer` | convention |
| 57 | calibration | `a2l-builder` | `a2l-checklist-reviewer` | convention |
| 58 | calibration | `calibration-data-exchange-builder` | `calibration-data-exchange-checklist-reviewer` | convention |
| 59 | calibration | `dcm-builder` | `dcm-checklist-reviewer` | convention |
| 60 | v&v | `test-case-catalog-builder` | `test-case-catalog-checklist-reviewer` | convention |
| 61 | v&v | `traceability-matrix-builder` | `traceability-matrix-checklist-reviewer` | convention |
| 62 | v&v | `validation-plan-builder` | `validation-plan-checklist-reviewer` | convention |
| 63 | v&v | `verification-plan-builder` | `verification-plan-checklist-reviewer` | convention |
| 64 | v&v | `vv-execution-report-builder` | `vv-execution-report-checklist-reviewer` | convention |
| 65 | program-mgmt | `change-impact-analysis-builder` | `change-impact-analysis-checklist-reviewer` | convention |
| 66 | program-mgmt | `lessons-learned-builder` | `lessons-learned-checklist-reviewer` | convention |
| 67 | program-mgmt | `safety-gate-review-builder` | `safety-gate-review-checklist-reviewer` | convention |
| 68 | program-mgmt | `safety-program-risk-register-builder` | `safety-program-risk-register-checklist-reviewer` | convention |
| 69 | program-mgmt | `wp-status-rollup-builder` | `wp-status-rollup-checklist-reviewer` | convention |
| 70 | mbse | `mbse-model-architecture-builder` | `mbse-model-architecture-checklist-reviewer` | convention |
| 71 | mbse | `mbse-requirements-allocation-builder` | `mbse-requirements-allocation-checklist-reviewer` | convention |
| 72 | mbse | `mbse-system-context-builder` | `mbse-system-context-checklist-reviewer` | convention |
| 73 | sysml | `sysml-activity-diagram-builder` | `sysml-activity-diagram-checklist-reviewer` | convention |
| 74 | sysml | `sysml-block-diagram-builder` | `sysml-block-diagram-checklist-reviewer` | convention |
| 75 | sysml | `sysml-requirement-diagram-builder` | `sysml-requirement-diagram-checklist-reviewer` | convention |
| 76 | sysml | `sysml-state-machine-builder` | `sysml-state-machine-checklist-reviewer` | convention |

## Skill index by domain

### Functional Safety (ISO 26262)

Standards reference: ISO 26262. 15 pairs, 30 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `dia-builder` | builder | `dia-checklist-reviewer` | 4 scripts, 2 refs, 1 templates | Generate an audit-ready ISO 26262-8 Section 5 Development Interface Agreement (DIA) workbook from a JSON contract template. Produces a 12-tab xlsx with title page, parties, RACI matrix with auto-suggested responsibility per … |
| `dia-checklist-reviewer` | reviewer | `dia-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ISO 26262 DIA xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source DIA workbook (works on … |
| `fmeda-builder` | builder | `fmeda-checklist-reviewer` | 5 scripts, 3 refs, 1 templates | Generate an audit-ready ISO 26262-5 Hardware Safety Analysis (FMEDA + SPFM/LFM/PMHF metrics) workbook by reading a TSC xlsx and HW BOM JSON. Enumerates failure modes per HW element, allocates safety mechanisms from TSC, applies diagnostic … |
| `fmeda-checklist-reviewer` | reviewer | `fmeda-builder` | 7 scripts, 3 refs | Technical reviewer for ISO 26262 FMEDA xlsx; verifies metric calculations (SPFM/LFM/PMHF), assumption completeness, catalog coverage, classification, DC allocation, and produces audit-ready checklist with visual dashboard. Automatic … |
| `fsc-builder` | builder | `fsc-checklist-reviewer` | 5 scripts, 5 refs, 1 templates | Generate an audit-ready ISO 26262 Functional Safety Concept (FSC) workbook by reading a HARA xlsx (produced by hara-builder) plus a system block-diagram JSON. Builds one fault tree per safety goal using the standard top-down OR-gate … |
| `fsc-checklist-reviewer` | reviewer | `fsc-builder` | 7 scripts, 3 refs | Run a confirmation-measures review on any ISO 26262 FSC xlsx and produce a completed checklist with a visual dashboard (KPI tiles, pie chart, compliance bar chart, rating breakdown by section) plus auto-filled findings and recommended … |
| `hara-builder` | builder | `hara-checklist-reviewer` | 4 scripts, 7 refs, 1 templates | Generate an audit-ready ISO 26262 Hazard Analysis and Risk Assessment (HARA) workbook from an item definition and function list. Produces a multi-tab xlsx with assumptions, architecture boundary, the 14 malfunction guide words (M01-M14), … |
| `hara-checklist-reviewer` | reviewer | `hara-builder` | 7 scripts, 6 refs | Run a confirmation-measures review on any ISO 26262 HARA xlsx and produce a completed checklist (TOMCO-style) with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source HARA workbook … |
| `hsi-builder` | builder | `hsi-checklist-reviewer` | 6 scripts, 2 refs, 1 templates | Generate a contract-grade ISO 26262 Hardware-Software Interface (HSI) specification workbook from a TSC xlsx plus refinement JSON. Per ISO 26262-4 Section 6.4.6 and ISO 26262-5 Section 6.4.6, formalizes HW-SW signal contracts with register … |
| `hsi-checklist-reviewer` | reviewer | `hsi-builder` | 7 scripts, 2 refs | Review any ISO 26262 HSI Specification xlsx and produce a checklist with findings, evidence references, recommended actions, and visual dashboard. Probes source HSI workbook (works on hsi-builder outputs and others), runs 34 checklist … |
| `hw-architecture-builder` | builder | `hw-architecture-checklist-reviewer` | 6 scripts, 2 refs, 1 templates | Generate an audit-ready ISO 26262-5 §7 hardware architecture workbook from a TSC xlsx (system-level architecture) and a HW BOM JSON (detailed IC and PCB refinement). Produces 12-tab xlsx with board designs, HW element catalog, safety … |
| `hw-architecture-checklist-reviewer` | reviewer | `hw-architecture-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ISO 26262 HW Architecture xlsx and produce a checklist with auto-filled findings, evidence references, recommended actions, and visual dashboard. Probes the source HW Architecture workbook, runs … |
| `hw-safety-reqs-builder` | builder | `hw-safety-reqs-checklist-reviewer` | 5 scripts, 2 refs, 1 templates | Generate an audit-ready ISO 26262-5 Section 6 Hardware Safety Requirements workbook by reading a TSC xlsx (produced by tsc-builder) and optional project metadata JSON. Per HW-TSR, derives one or more HW-SRs addressing specific failure … |
| `hw-safety-reqs-checklist-reviewer` | reviewer | `hw-safety-reqs-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ISO 26262 HW Safety Requirements xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source HW-SR xlsx, … |
| `item-definition-builder` | builder | `item-def-checklist-reviewer` | 4 scripts, 2 refs, 1 templates | Produce an audit-ready ISO 26262-3 Item Definition workbook from structured data. 11-tab xlsx captures scope, functions, boundary, interfaces, operating modes, allocations, and assumptions. Use this skill whenever the user needs to … |
| `item-def-checklist-reviewer` | reviewer | `item-definition-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ISO 26262 Item Definition xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source Item Definition … |
| `safety-case-builder` | builder | `safety-case-checklist-reviewer` | 5 scripts, 3 refs, 1 templates | Generate an audit-ready ISO 26262-2 Safety Case workbook that integrates evidence from all prior phases (HARA, FSC, TSC, FMEDA, SW/HW requirements) into a structured Goal Structuring Notation argument proving the item is acceptably safe. … |
| `safety-case-checklist-reviewer` | reviewer | `safety-case-builder` | 7 scripts, 2 refs | Run a Safety Case confirmation review on any ISO 26262 Safety Case xlsx and produce a checklist with auto-filled findings, evidence references, and visual dashboard. Probes the source Safety Case, runs 31 standard checklist items across … |
| `safety-plan-builder` | builder | `safety-plan-checklist-reviewer` | 4 scripts, 3 refs, 1 templates | Generate an audit-ready ISO 26262-2 Section 6 Safety Plan workbook. Produces a 12-tab xlsx defining project scope, roles, ASIL targets, work products, confirmation review assignments with auto-suggested independence levels, tools, … |
| `safety-plan-checklist-reviewer` | reviewer | `safety-plan-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ISO 26262 Safety Plan xlsx and produce a completed checklist (TOMCO-style) with auto-filled findings, evidence references, and recommended actions. Probes the source Safety Plan workbook (works on … |
| `sw-arch-builder` | builder | `sw-arch-checklist-reviewer` | 5 scripts, 2 refs, 1 templates | Generate an audit-ready ISO 26262-6 Section 7 software architecture workbook from a TSC xlsx (system-level architecture) and a SW architecture JSON (component decomposition, task scheduling, partitioning). Produces 12-tab xlsx with SW … |
| `sw-arch-checklist-reviewer` | reviewer | `sw-arch-builder` | 8 scripts, 2 refs | Run a confirmation-measures review on any ISO 26262 SW Architecture xlsx and produce a checklist with auto-filled findings, evidence references, and visual dashboard. Probes the source SW Architecture workbook, runs ~31 standard checks … |
| `sw-fmea-builder` | builder | `sw-fmea-checklist-reviewer` | 5 scripts, 3 refs, 1 templates | Generate an audit-ready ISO 26262-9 section 8 + ISO 26262-6 sections 7-8 Software FMEA workbook. Enumerates failure modes per SW component type (Application/Service/Driver/Diagnostic), allocates detection mechanisms from TSC, applies … |
| `sw-fmea-checklist-reviewer` | reviewer | `sw-fmea-builder` | 7 scripts, 2 refs | Technical reviewer for ISO 26262-9 SW FMEA xlsx. Verifies failure mode coverage, severity/frequency/detection ratings, residual risk acceptance per ASIL threshold (auto-verification), assumption completeness, and produces audit-ready … |
| `sw-hsis-builder` | builder | `sw-hsis-checklist-reviewer` | 5 scripts, 3 refs, 1 templates | Generate a contract-grade ISO 26262-6 Software-side Hardware-Software Interface Specification workbook from an HSI xlsx plus refinement JSON. Per ISO 26262-6 Section 7 and alignment with ISO 26262-4 Section 6.4.6, formalizes SW-side … |
| `sw-hsis-checklist-reviewer` | reviewer | `sw-hsis-builder` | 7 scripts, 2 refs | Review any ISO 26262 SW HSI Specification xlsx and produce a checklist with findings, evidence references, recommended actions, and visual dashboard. Probes source SW HSI workbook (sw-hsis-builder outputs and others), runs 32 checklist … |
| `sw-sr-builder` | builder | `sw-sr-checklist-reviewer` | 5 scripts, 3 refs, 1 templates | Generate an audit-ready ISO 26262-6 Clause 6 Software Safety Requirements workbook by reading a TSC xlsx and optional project metadata JSON. Per SW-TSR, derives one or more SW-SRs addressing specific failure modes, allocates to SW … |
| `sw-sr-checklist-reviewer` | reviewer | `sw-sr-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ISO 26262 SW Safety Requirements xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source SW-SR xlsx, … |
| `tsc-builder` | builder | `tsc-checklist-reviewer` | 4 scripts, 5 refs, 1 templates | Generate an audit-ready ISO 26262 Technical Safety Concept (TSC) workbook by reading an FSC xlsx (produced by fsc-builder) plus a system architecture refinement JSON. Per FSR, proposes safety mechanisms from a curated catalog (lockstep, … |
| `tsc-checklist-reviewer` | reviewer | `tsc-builder` | 7 scripts, 3 refs | Run a confirmation-measures review on any ISO 26262 TSC xlsx and produce a completed checklist with a visual dashboard (KPI tiles, pie chart, compliance bar chart, section breakdown) plus auto-filled findings and recommended actions. … |

### Cybersecurity (ISO/SAE 21434)

Standards reference: ISO/SAE 21434. 6 pairs, 12 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `cs-architecture-builder` | builder | `cs-architecture-checklist-reviewer` | 6 scripts, 2 refs, 1 templates | Generate an audit-ready ISO/SAE 21434 Cybersecurity Architecture workbook from a CS Concept xlsx and a CS architecture JSON. Produces 12-tab xlsx with CSR catalog, cryptographic inventory, key management, secure boot chain, secure … |
| `cs-architecture-checklist-reviewer` | reviewer | `cs-architecture-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any AUTOSAR CS Architecture xlsx and produce a completed checklist (TOMCO-style) with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source CS … |
| `cs-concept-builder` | builder | `cs-concept-checklist-reviewer` | 5 scripts, 2 refs, 1 templates | Generate an audit-ready ISO/SAE 21434 Cybersecurity Concept workbook by reading a CS Goals xlsx (produced by cs-goals-builder) plus a system block-diagram JSON. Builds one requirement-derivation tree per cybersecurity goal across six … |
| `cs-concept-checklist-reviewer` | reviewer | `cs-concept-builder` | 7 scripts, 1 refs | Run a confirmation-measures review on any CS Concept xlsx and produce an audit-ready checklist. Probes the CS Concept workbook (runs ~14 substantive checks per ISO/SAE 21434 Section 9), auto-fills assessment ratings for machine-verifiable … |
| `cs-goals-builder` | builder | `cs-goals-checklist-reviewer` | 5 scripts, 2 refs, 1 templates | Generate an audit-ready ISO/SAE 21434 Cybersecurity Goals workbook from a TARA xlsx. Derives high-level security objectives from threat scenarios, assigns CAL (Cybersecurity Assurance Level 1-4), produces multi-tab workbook with CSG … |
| `cs-goals-checklist-reviewer` | reviewer | `cs-goals-builder` | 7 scripts, 1 refs | Run a confirmation-measures review on any CS Goals xlsx and produce an audit-ready checklist with auto-filled findings and evidence references. Probes the CS Goals workbook (runs ~12 substantive checks per ISO/SAE 21434 Section 16), … |
| `incident-response-plan-builder` | builder | `incident-response-plan-checklist-reviewer` | 4 scripts, 3 refs, 1 templates | Generate an audit-ready ISO/SAE 21434 Section 13 Incident Response Plan workbook with PSIRT roster, severity SLAs, detection sources, workflow stages, OTA patch management, regulatory notification procedures, and customer communication … |
| `incident-response-plan-checklist-reviewer` | reviewer | `incident-response-plan-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any Incident Response Plan xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and statistics. Runs 42 standard checks across Confirmation Review … |
| `secure-coding-guidelines-builder` | builder | `secure-coding-guidelines-checklist-reviewer` | 5 scripts, 3 refs, 1 templates | Generate ISO 21434-aligned secure coding guidelines for embedded automotive software. Reads a project JSON (code base, CAL, language) and scaffolds a 14-tab excel workbook with secure coding rules (CERT C, MISRA Amendment 1, AUTOSAR … |
| `secure-coding-guidelines-checklist-reviewer` | reviewer | `secure-coding-guidelines-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any Secure Coding Guidelines xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and statistics. Runs 42 standard checks across Confirmation … |
| `tara-builder` | builder | `tara-checklist-reviewer` | 4 scripts, 6 refs, 1 templates | Generate an audit-ready ISO/SAE 21434 Clause 15 Threat Analysis and Risk Assessment (TARA) workbook from threat scenarios and feasibility ratings. Produces a 13-tab xlsx with assumptions, asset inventory, STRIDE threat catalog, … |
| `tara-checklist-reviewer` | reviewer | `tara-builder` | 7 scripts, 1 refs | Run a confirmation-measures review on any TARA xlsx and produce an audit-ready checklist with auto-filled findings and evidence references. Probes the TARA workbook (runs ~18 substantive checks per ISO/SAE 21434), auto-fills … |

### SOTIF (ISO 21448)

Standards reference: ISO 21448. 3 pairs, 6 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `sotif-analysis-builder` | builder | `sotif-analysis-checklist-reviewer` | 4 scripts, 2 refs, 1 templates | Generate an audit-ready ISO 21448 SOTIF (Safety of the Intended Functionality) analysis workbook for ADAS/AV systems. Produces 12-tab xlsx covering item definition, ODD (Operational Design Domain), performance limitations, functional … |
| `sotif-analysis-checklist-reviewer` | reviewer | `sotif-analysis-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ISO 21448 SOTIF Analysis xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source SOTIF Analysis (works … |
| `sotif-validation-strategy-builder` | builder | `sotif-validation-strategy-checklist-reviewer` | 4 scripts, 2 refs, 1 templates | Generate an ISO 21448 Validation & Verification strategy workbook for ADAS/AV systems. Produces 12-tab xlsx covering validation methods (real-world, simulation, proving ground, HIL/SIL), scenario coverage plan, mileage targets, simulation … |
| `sotif-validation-strategy-checklist-reviewer` | reviewer | `sotif-validation-strategy-builder` | 7 scripts, 1 refs | Run a confirmation-measures review on any ISO 21448 SOTIF Validation Strategy xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source … |
| `triggering-conditions-builder` | builder | `triggering-conditions-checklist-reviewer` | 4 scripts, 2 refs, 1 templates | Generate a detailed ISO 21448 triggering conditions catalog for ADAS/AV systems. Produces 11-tab xlsx enumerating environmental, sensor, road infrastructure, road user, system state, driver state, and combined triggering conditions per … |
| `triggering-conditions-checklist-reviewer` | reviewer | `triggering-conditions-builder` | 7 scripts, 1 refs | Run a confirmation-measures review on any ISO 21448 Triggering Conditions xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source … |

### Quality (IATF 16949 / AIAG-VDA)

Standards reference: IATF 16949, AIAG-VDA FMEA, AIAG MSA/SPC/PPAP. 10 pairs, 20 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `5-why-builder` | builder | `5-why-checklist-reviewer` | 4 scripts, 1 templates | Generate an audit-ready 5-Why root cause analysis workbook. Produces an 8-tab xlsx with problem definition, hierarchical 5-Why tree showing multiple cause branches, root causes identified with evidence, corrective actions per root cause, … |
| `5-why-checklist-reviewer` | reviewer | `5-why-builder` | 4 scripts | Review any 5-Why Root Cause Analysis xlsx and produce a completed checklist with findings, evidence, and recommendations. Runs 29 standard checks covering 14 doc-quality items in Confirmation Review, 10 substantive 5-Why methodology checks … |
| `8d-problem-solving-builder` | builder | `8d-problem-solving-checklist-reviewer` | 4 scripts, 1 templates | Generate an audit-ready 8D problem-solving workbook for warranty, customer complaint, or field failure response. Produces an 11-tab xlsx with problem definition (title page, document control), Team (D1), Problem Description (D2), Interim … |
| `8d-problem-solving-checklist-reviewer` | reviewer | `8d-problem-solving-builder` | 4 scripts | Run a structured review on any 8D Problem-Solving report xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source 8D workbook (works on … |
| `apqp-plan-builder` | builder | `apqp-plan-checklist-reviewer` | 4 scripts, 3 refs, 1 templates | Generate an audit-ready AIAG APQP 5-phase automotive quality planning master plan workbook. Produces a 15-tab xlsx covering program definition, cross-functional team, five APQP phases with deliverables, gate reviews, special … |
| `apqp-plan-checklist-reviewer` | reviewer | `apqp-plan-builder` | 7 scripts, 2 refs | Review any APQP Plan xlsx and produce a completed checklist with auto-filled findings, evidence references, and recommended actions. Probes the source APQP Plan workbook (works on apqp-plan-builder outputs and best-effort on others), runs … |
| `control-plan-builder` | builder | `control-plan-checklist-reviewer` | 4 scripts, 3 refs, 1 templates | Generate an AIAG Production Control Plan xlsx from JSON input. Produces 13-tab workbook with title, document control, header block, process reference, main control plan worksheet, special characteristics (Critical/Significant/Standard … |
| `control-plan-checklist-reviewer` | reviewer | `control-plan-builder` | 7 scripts, 2 refs | Run a Control Plan audit on any AIAG Control Plan xlsx and produce a checklist with findings, evidence references, and recommended actions. Probes the source workbook (works on control-plan-builder outputs and best-effort on others), runs … |
| `dfmea-builder` | builder | `dfmea-checklist-reviewer` | 4 scripts, 5 refs, 1 templates | Generate an audit-ready AIAG-VDA 2019 Design FMEA workbook from structured JSON input. Implements the 7-step process with Function Analysis, Failure Analysis, Risk Analysis using Severity/Occurrence/Detection ratings, and Action Priority … |
| `dfmea-checklist-reviewer` | reviewer | `dfmea-builder` | 7 scripts, 2 refs | Technical reviewer for AIAG-VDA 2019 DFMEA xlsx. Verifies header block completeness, structure and function analysis population, DFMEA worksheet row integrity, S/O/D ratings, Action Priority assignment, and action plan closure. Headline … |
| `fishbone-builder` | builder | `fishbone-checklist-reviewer` | 4 scripts, 1 templates | Generate an audit-ready Ishikawa cause-and-effect diagram workbook. Produces a 12-tab xlsx with problem statement, structured 6Ms (Manpower, Methods, Machines, Materials, Measurement, Mother Nature) or 4Ps (Service), contributing causes … |
| `fishbone-checklist-reviewer` | reviewer | `fishbone-builder` | 4 scripts | Review any Fishbone (Ishikawa) Diagram xlsx and produce a completed checklist with findings and recommendations. Runs 29 standard checks covering 14 doc-quality items, 10 substantive Fishbone methodology checks (effect clarity, 6Ms … |
| `msa-gage-rr-builder` | builder | `msa-gage-rr-checklist-reviewer` | 4 scripts, 1 templates | Generate an audit-ready Measurement System Analysis (MSA) Gauge R&R workbook per AIAG MSA 4th edition. Produces a 12-tab xlsx with gage information, study design, raw Variable Gauge R&R data, Anova calculations (Operator variance, Part … |
| `msa-gage-rr-checklist-reviewer` | reviewer | `msa-gage-rr-builder` | 4 scripts | Review any MSA Gauge R&R (Measurement System Analysis) xlsx and produce a completed checklist with findings and recommendations. Runs 34 standard checks covering 14 doc-quality items, 15 substantive AIAG MSA 4th edition checks (gage … |
| `pfmea-builder` | builder | `pfmea-checklist-reviewer` | 4 scripts, 5 refs, 1 templates | Generate an AIAG-VDA Process FMEA (manufacturing-focused) workbook from a JSON input file. Analyzes manufacturing process steps (SMT placement, reflow, ICT, conformal coat, assembly) for failure modes, allocates … |
| `pfmea-checklist-reviewer` | reviewer | `pfmea-builder` | 7 scripts, 2 refs | Technical reviewer for PFMEA xlsx (AIAG-VDA 2019); verifies header block completion, process flow and function mapping, S/O/D ratings, action priority computation, high-AP closure, special characteristics flagging, and control plan … |
| `ppap-package-builder` | builder | `ppap-checklist-reviewer` | 4 scripts, 3 refs, 1 templates | Generate a complete AIAG Production Part Approval Process (PPAP) submission package workbook integrating upstream artifact references (DFMEA, PFMEA, Control Plan, MSA, dimensional data, process capability) into a structured 22-tab … |
| `ppap-checklist-reviewer` | reviewer | `ppap-package-builder` | 7 scripts, 2 refs | Review any PPAP package xlsx against AIAG PPAP 4th edition. Auto-fills checklist with 14 doc-quality (CR), 14 element-compliance (PPAPA), and 5 verification checks. Produces completion summary with visual dashboard highlighting out-of-spec … |
| `spc-chart-builder` | builder | `spc-chart-checklist-reviewer` | 4 scripts, 1 templates | Generate an audit-ready Statistical Process Control (SPC) control chart workbook. Produces an 11-tab xlsx with Xbar-R or Xbar-S control charts, process capability (Cp, Cpk, Pp, Ppk), control limits with embedded AIAG constants (A2, D3, … |
| `spc-chart-checklist-reviewer` | reviewer | `spc-chart-builder` | 4 scripts | Review any Statistical Process Control (SPC) Chart xlsx and produce a completed checklist with findings and recommendations. Runs 33 standard checks covering 14 doc-quality items, 14 substantive AIAG SPC 2nd edition checks (chart type … |

### Automotive SPICE (ASPICE PAM)

Standards reference: Automotive SPICE PAM 3.1 / 4.0. 4 pairs, 8 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `aspice-assessment-builder` | builder | `aspice-assessment-checklist-reviewer` | 4 scripts, 2 refs, 1 templates | Generate a multi-tab ASPICE PAM v3.1/v4.0 process assessment workbook with capability level ratings, base practices, generic practices, and process attribute assessments. Produces 13 tabs including Title Page, Document Control, Assessment … |
| `aspice-assessment-checklist-reviewer` | reviewer | `aspice-assessment-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any ASPICE Assessment xlsx and produce a completed checklist with auto-filled findings, evidence references, recommended actions, and roll-up statistics. Probes the source Assessment workbook, runs 14 … |
| `aspice-gap-analysis-builder` | builder | `aspice-gap-analysis-checklist-reviewer` | 4 scripts, 1 templates | Generate an ASPICE gap analysis workbook from an upstream assessment, identifying capability level gaps and missing practices to reach target capability. Produces 10 tabs including Current State, Target State definition, gap identification … |
| `aspice-gap-analysis-checklist-reviewer` | reviewer | `aspice-gap-analysis-builder` | 7 scripts | Run a confirmation-measures review on any ASPICE Gap Analysis xlsx and produce a completed checklist with auto-filled findings and recommended actions. Probes the source Gap Analysis, runs 12 substantive checks per ASPICE PAM 3.1 … |
| `aspice-improvement-plan-builder` | builder | `aspice-improvement-plan-checklist-reviewer` | 4 scripts, 1 templates | Generate an ASPICE improvement plan workbook from gap analysis, defining initiatives, timeline, resources, risks, KPIs, and stakeholder communication. Produces 11 tabs covering improvement roadmap, resource allocation, Gantt-style … |
| `aspice-improvement-plan-checklist-reviewer` | reviewer | `aspice-improvement-plan-builder` | 7 scripts | Run a confirmation-measures review on any ASPICE Improvement Plan xlsx and produce a completed checklist with findings and recommended actions. Probes the source Plan, runs 12 substantive checks on improvement planning. Auto-fills … |
| `aspice-process-evidence-builder` | builder | `aspice-process-evidence-checklist-reviewer` | 4 scripts, 1 templates | Generate an ASPICE process evidence package workbook for a single process, documenting base practice evidence, generic practice evidence, work products, performance records, and improvement history. Produces 10 tabs with complete evidence … |
| `aspice-process-evidence-checklist-reviewer` | reviewer | `aspice-process-evidence-builder` | 7 scripts | Run a confirmation-measures review on any ASPICE Process Evidence Package xlsx and produce a completed checklist with findings and recommended actions. Probes the source Evidence Package, runs 14 substantive checks on process documentation … |

### AUTOSAR

Standards reference: AUTOSAR Classic and Adaptive R22-11. 5 pairs, 10 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `autosar-adaptive-app-builder` | builder | `autosar-adaptive-app-checklist-reviewer` | 5 scripts, 2 refs | Generate an audit-ready AUTOSAR Adaptive Application specification workbook per AUTOSAR Adaptive Platform R22-11 covering application manifests, service manifests, machine manifests, ara - -com service interfaces, ara - -exec lifecycle, … |
| `autosar-adaptive-app-checklist-reviewer` | reviewer | `autosar-adaptive-app-builder` | 8 scripts, 2 refs | Run a confirmation-measures compliance audit on any AUTOSAR Adaptive Application specification xlsx per AUTOSAR Adaptive Platform R22-11. Validate application manifests, service manifests, ara - -com interfaces, ara - -exec lifecycle, and … |
| `autosar-bsw-config-builder` | builder | `autosar-bsw-config-checklist-reviewer` | 5 scripts, 2 refs | Generate an audit-ready AUTOSAR Classic BSW (Basic Software) configuration workbook per AUTOSAR R22-11 covering MCAL, ECU Abstraction, Service Layer, and Complex Driver modules with container parameters, post-build variants, and ECU-C … |
| `autosar-bsw-config-checklist-reviewer` | reviewer | `autosar-bsw-config-builder` | 8 scripts, 2 refs | Run a confirmation-measures compliance audit on any AUTOSAR Classic Basic Software (BSW) configuration workbook xlsx per AUTOSAR R22-11. Validate MCAL layer, ECU Abstraction, Service Layer, and Complex Driver module configurations against … |
| `autosar-composition-builder` | builder | `autosar-composition-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready AUTOSAR Composition SWC specification workbook per AUTOSAR R22-11 covering composition hierarchy, contained SWC instances, assembly connectors, delegation connectors, port mappings, and port boundary aggregation for … |
| `autosar-composition-checklist-reviewer` | reviewer | `autosar-composition-builder` | 7 scripts, 2 refs | Run a confirmation review on any AUTOSAR Composition SWC specification xlsx, execute 28+ automated structural checks, and generate an audit-ready xlsx checklist report with visual dashboard. Use this skill when the user mentions autosar … |
| `autosar-rte-mapping-builder` | builder | `autosar-rte-mapping-checklist-reviewer` | 5 scripts, 2 refs | Generate an audit-ready AUTOSAR RTE (Run-Time Environment) mapping specification workbook per AUTOSAR R22-11 covering data mappings, runnable to OS task allocation, exclusive area to OS resource binding, mode mappings, and signal-to-port … |
| `autosar-rte-mapping-checklist-reviewer` | reviewer | `autosar-rte-mapping-builder` | 8 scripts, 2 refs | Run a confirmation-measures compliance audit on any AUTOSAR RTE (Run-Time Environment) mapping specification xlsx per AUTOSAR R22-11. Validate data mappings, runnable-to-task allocation, exclusive area bindings, and timing consistency … |
| `autosar-swc-builder` | builder | `autosar-swc-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready AUTOSAR Classic Platform SWC (Software Component) specification workbook per AUTOSAR R22-11 covering SWC type definition, port interfaces (sender-receiver and client-server, plus mode-switch, NV-data, parameter, and … |
| `autosar-swc-checklist-reviewer` | reviewer | `autosar-swc-builder` | 7 scripts | Run a confirmation review on any AUTOSAR SWC specification xlsx, execute 30+ automated structural checks, and generate an audit-ready xlsx checklist report with visual dashboard. Use this skill when the user mentions autosar swc checklist … |

### Network and Communication

Standards reference: CAN, LIN, FlexRay, Automotive Ethernet, ARXML. 8 pairs, 16 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `arxml-system-builder` | builder | `arxml-system-checklist-reviewer` | 4 scripts | Generate an audit-ready AUTOSAR ARXML system specification workbook per AUTOSAR Classic Platform R22-11+ covering ECU instances, system mappings, communication stack, FibexElements, port interfaces, and signal-to-PDU-to-frame composition … |
| `arxml-system-checklist-reviewer` | reviewer | `arxml-system-builder` | 7 scripts | Run a confirmation review on any ARXML system specification xlsx, generating an audit checklist with 30+ conformance checks against AUTOSAR R22-11+ standards covering ECU mappings, signal composition, port interface bindings, and frame … |
| `automotive-ethernet-builder` | builder | `automotive-ethernet-checklist-reviewer` | 4 scripts | Generate an audit-ready Automotive Ethernet network configuration workbook per IEEE 100BASE-T1, 1000BASE-T1, and 10BASE-T1S covering SOME/IP service catalog, VLAN segmentation, switch configuration, TSN scheduling, and AVB stream … |
| `automotive-ethernet-checklist-reviewer` | reviewer | `automotive-ethernet-builder` | 7 scripts | Run a confirmation review on any Automotive Ethernet network configuration xlsx and produce a completed checklist with auto-filled findings, dashboard visualization, and recommended actions for IEEE 100BASE-T1 compliance. |
| `bus-load-analysis-builder` | builder | `bus-load-analysis-checklist-reviewer` | 4 scripts | Generate an audit-ready bus load analysis workbook quantifying CAN, CAN FD, FlexRay, or Automotive Ethernet bandwidth utilization with scenario-based load calculations including worst-case and fault-injection scenarios Use this skill when … |
| `bus-load-analysis-checklist-reviewer` | reviewer | `bus-load-analysis-builder` | 7 scripts | Run a confirmation review on any bus load analysis xlsx to validate load calculations, scenario coverage, protocol compliance, and engineering recommendations Use this skill when the user mentions bus load analysis checklist reviewer. |
| `communication-matrix-builder` | builder | `communication-matrix-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready K-Matrix communication matrix workbook covering all bus traffic across CAN, CAN FD, LIN, FlexRay, and Automotive Ethernet networks for cross-ECU coordination and signal allocation. Accepts AUTOSAR system extracts or … |
| `communication-matrix-checklist-reviewer` | reviewer | `communication-matrix-builder` | 7 scripts, 2 refs | Run a comprehensive confirmation-measures review on any K-Matrix communication matrix xlsx workbook. Extracts ECU inventory, message catalog, signal definitions, bus allocations, and gateway routing rules, then validates against 30+ audit … |
| `dbc-builder` | builder | `dbc-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready DBC specification workbook from a CAN database definition. Produces an 11-tab xlsx capturing ECU inventory, message catalog with IDs and DLC, signal definitions with bit positions/length/byte … |
| `dbc-checklist-reviewer` | reviewer | `dbc-builder` | 7 scripts, 2 refs | Run a confirmation-measures review on any DBC specification xlsx and produce a completed checklist with a visual dashboard (KPI tiles, pie chart, compliance bar chart, section breakdown) plus auto-filled findings and recommended actions. … |
| `flexray-config-builder` | builder | `flexray-config-checklist-reviewer` | 4 scripts | Generate an audit-ready FlexRay cluster configuration workbook per ISO 17458 covering communication cycle structure, static and dynamic segments, frame allocation, slot assignment, and cluster timing parameters for time-triggered and … |
| `flexray-config-checklist-reviewer` | reviewer | `flexray-config-builder` | 7 scripts | Run a confirmation review on any FlexRay cluster configuration xlsx and produce a completed checklist with auto-filled findings, dashboard visualization, and recommended actions for ISO 17458 compliance. |
| `gateway-routing-builder` | builder | `gateway-routing-checklist-reviewer` | 4 scripts | Generate an audit-ready gateway routing specification workbook for vehicle network gateway ECUs covering signal, PDU, and frame routing across CAN, CAN FD, LIN, FlexRay, and Automotive Ethernet with latency budgets and security rules Use … |
| `gateway-routing-checklist-reviewer` | reviewer | `gateway-routing-builder` | 7 scripts | Run a confirmation review on any gateway routing xlsx to validate routing table completeness, latency budget compliance, security rules enforcement, and cross-bus signal integrity Use this skill when the user mentions gateway routing … |
| `ldf-builder` | builder | `ldf-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready LIN Description File (LDF) workbook in ISO 17987 format capturing master/slave nodes, frames (unconditional/event-triggered/sporadic/diagnostic), signals, schedule tables, and node attributes per LIN 2.2A spec. Use … |
| `ldf-checklist-reviewer` | reviewer | `ldf-builder` | 7 scripts, 2 refs | Run a confirmation review on any LDF specification xlsx. Systematically probes cluster definition, node attributes, frames, signals, schedule tables, and validates baud rate, signal allocation, schedule coverage, and frame publishers per … |

### Diagnostics

Standards reference: ISO 14229 (UDS), ISO 22901 (ODX), AUTOSAR Dem. 5 pairs, 10 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `cdd-builder` | builder | `cdd-checklist-reviewer` | 4 scripts, 1 templates | Generate an audit-ready CDD (CANdela Diagnostic Description) authoring workbook for Vector CANdela Studio covering ECU diagnostic specification, supported UDS services, DIDs, RIDs, DTCs, sessions, security levels, and routine controls used … |
| `cdd-checklist-reviewer` | reviewer | `cdd-builder` | 7 scripts | Run a confirmation review on any CDD (CANdela Diagnostic Description) xlsx and produce a completed checklist with a visual dashboard (KPI tiles, pie chart, compliance bar chart) plus auto-filled findings and recommended actions. Probes CDD … |
| `dem-config-builder` | builder | `dem-config-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready AUTOSAR DEM (Diagnostic Event Manager) configuration workbook per AUTOSAR Classic Platform SWS_Dem covering event configuration, debounce algorithms, confirmation and healing logic, snapshot record allocation, … |
| `dem-config-checklist-reviewer` | reviewer | `dem-config-builder` | 7 scripts, 2 refs | Run a confirmation review on any DEM (Diagnostic Event Manager) configuration xlsx and produce a completed checklist with visual dashboard plus auto-filled findings and recommended actions covering ~28 checks across Event Configuration, … |
| `dtc-catalog-builder` | builder | `dtc-catalog-checklist-reviewer` | 4 scripts | Generate an audit-ready DTC catalog workbook per ISO 14229-1 and SAE J2012 covering all diagnostic trouble codes for an ECU including code definitions, status masks, snapshot data identifiers, extended data records, debounce algorithms, … |
| `dtc-catalog-checklist-reviewer` | reviewer | `dtc-catalog-builder` | 7 scripts | Run a confirmation review on any DTC catalog xlsx and produce a completed checklist with a visual dashboard (KPI tiles, pie chart, compliance bar chart) plus auto-filled findings and recommended actions. Probes DTC content, runs 30 checks … |
| `odx-builder` | builder | `odx-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready ODX (Open Diagnostic Data Exchange) authoring workbook per ISO 22901-1 covering ECU base variants, derived variants, ODX layers (Data, Communication, Vehicle, Flash Data), PDU library, request/response definitions, … |
| `odx-checklist-reviewer` | reviewer | `odx-builder` | 7 scripts, 2 refs | Run a confirmation review on any ODX authoring xlsx and produce a completed checklist with visual dashboard plus auto-filled findings and recommended actions covering ~30 checks across Variant Definition, PDU Library, Service Definitions, … |
| `uds-services-builder` | builder | `uds-services-checklist-reviewer` | 4 scripts | Generate an audit-ready UDS service catalog workbook per ISO 14229-1 covering supported diagnostic services (0x10-0x86), sub-functions, DID and RID catalogs, session control (default/programming/extended), SecurityAccess levels and … |
| `uds-services-checklist-reviewer` | reviewer | `uds-services-builder` | 7 scripts | Run a confirmation review on any UDS service catalog xlsx, generating an audit checklist with 30+ conformance checks against ISO 14229-1 standards covering service definitions, DID/RID uniqueness, security configuration, session … |

### Calibration and Measurement

Standards reference: ASAM MCD-2 MC (A2L), ASAM MCD-3, calibration process. 3 pairs, 6 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `a2l-builder` | builder | `a2l-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready A2L (ASAM MCD-2 MC) calibration description authoring workbook per ASAM MCD-2 MC v1.7 covering characteristics, measurements, conversion methods, axis descriptions, record layouts, function definitions, group … |
| `a2l-checklist-reviewer` | reviewer | `a2l-builder` | 7 scripts, 1 refs | Run a confirmation review on any A2L calibration description xlsx against 30 ASAM MCD-2 MC v1.7 compliance checks. Generates audit-grade visual dashboard with rating distribution, findings summary, and recommended actions. Use this skill … |
| `calibration-data-exchange-builder` | builder | `calibration-data-exchange-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready calibration data exchange agreement workbook for OEM and Tier-1 calibration management covering parameter ownership matrix, baseline references, change protocols, exchange formats including DCM and CDFX, version … |
| `calibration-data-exchange-checklist-reviewer` | reviewer | `calibration-data-exchange-builder` | 7 scripts, 1 refs | Run a confirmation review on any calibration data exchange agreement xlsx against 25 compliance checks. Generates audit-grade visual dashboard with KPI tiles, rating distribution, and recommended actions for OEM-Tier-1 calibration handoff … |
| `dcm-builder` | builder | `dcm-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready DCM (ETAS Data Conservation) calibration values workbook capturing characteristic values for A2L-defined parameters including scalars, curves, maps, axis points, and value blocks for cross-tool calibration data … |
| `dcm-checklist-reviewer` | reviewer | `dcm-builder` | 7 scripts, 1 refs | Run a confirmation review on any DCM calibration values xlsx against 28 ETAS DCM format compliance checks. Generates audit-grade visual dashboard with KPI tiles, rating distribution, and recommended actions. Use this skill when the user … |

### Verification and Validation

Standards reference: ISO 26262-4/-6 verification and validation. 5 pairs, 10 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `test-case-catalog-builder` | builder | `test-case-catalog-checklist-reviewer` | 4 scripts | Generate an audit-ready Test Case Catalog workbook capturing test case identification, preconditions, inputs, expected outputs, pass-fail criteria, traceability to requirements, test level (unit, integration, system, vehicle), test … |
| `test-case-catalog-checklist-reviewer` | reviewer | `test-case-catalog-builder` | 7 scripts | Run test case catalog confirmation measures against ISO 26262 and IEEE 1012 covering test design completeness, traceability to requirements, precondition definition, pass-fail criteria clarity, test level allocation, automation status, and … |
| `traceability-matrix-builder` | builder | `traceability-matrix-checklist-reviewer` | 4 scripts | Generate an audit-ready bidirectional traceability matrix workbook linking stakeholder needs to system requirements to subsystem requirements to component requirements to design elements to test cases to test results per ISO 26262, ISO … |
| `traceability-matrix-checklist-reviewer` | reviewer | `traceability-matrix-builder` | 7 scripts | Run traceability matrix confirmation measures against ISO 26262, ISO 21434, and IEEE 1012 covering bidirectional trace completeness, orphan identification, coverage analysis, gap identification, and validation rule compliance with … |
| `validation-plan-builder` | builder | `validation-plan-checklist-reviewer` | 4 scripts | Generate an audit-ready Validation Plan workbook per ISO 26262-4 Section 9 covering validation scope, validation against safety goals, validation environments including vehicle level testing, validation scenarios, customer-relevant use … |
| `validation-plan-checklist-reviewer` | reviewer | `validation-plan-builder` | 7 scripts | Run validation plan confirmation measures against ISO 26262-4 Section 9 covering validation scope against safety goals, scenario coverage completeness, environment adequacy, resource allocation, and exit criteria measurability with … |
| `verification-plan-builder` | builder | `verification-plan-checklist-reviewer` | 4 scripts | Generate an audit-ready Verification Plan workbook per ISO 26262-8 Section 9 and IEEE 1012 covering verification scope, verification methods (review, analysis, simulation, test), per-requirement verification objectives, traceability … |
| `verification-plan-checklist-reviewer` | reviewer | `verification-plan-builder` | 7 scripts | Run verification plan confirmation measures against ISO 26262-8 Section 9 covering scope completeness, method traceability, requirement coverage, environment specifications, schedule realism, and acceptance criteria measurability with … |
| `vv-execution-report-builder` | builder | `vv-execution-report-checklist-reviewer` | 4 scripts | Generate an audit-ready V and V Execution Report workbook per ISO 26262-8 Section 9 capturing executed test cases, pass and fail rates, defects discovered, defect resolution status, residual risk acceptance, requirements coverage achieved, … |
| `vv-execution-report-checklist-reviewer` | reviewer | `vv-execution-report-builder` | 7 scripts | Run V and V execution report confirmation measures against ISO 26262-8 Section 9 covering test execution completeness, pass-fail rate justification, defect resolution status, coverage achievement, residual risk acceptance, and signoff … |

### Program Management

Standards reference: ISO 26262-2 safety management, program governance. 5 pairs, 10 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `change-impact-analysis-builder` | builder | `change-impact-analysis-checklist-reviewer` | 4 scripts | Generate an audit-ready change impact analysis workbook per ISO 26262-8 Section 8 covering change classification, affected work product mapping across HARA, FSC, TSC, HW and SW requirements and tests, ASIL impact assessment, … |
| `change-impact-analysis-checklist-reviewer` | reviewer | `change-impact-analysis-builder` | 8 scripts | Run an automated and manual confirmation review on any ISO 26262-8 change impact analysis capturing 25+ audit checks for change classification justification, affected work product completeness, ASIL impact assessment, re-verification scope … |
| `lessons-learned-builder` | builder | `lessons-learned-checklist-reviewer` | 4 scripts | Generate an audit-ready lessons learned register workbook per ISO 26262-2 Section 5 and IATF 16949 capturing lessons from incidents, internal audits, root cause analyses, and customer returns including root cause, corrective action, … |
| `lessons-learned-checklist-reviewer` | reviewer | `lessons-learned-builder` | 8 scripts | Run an automated and manual confirmation review on any ISO 26262-2 lessons learned register capturing 25+ audit checks for lesson clarity, root cause rigor, corrective action specificity, distribution completeness, application tracking, … |
| `safety-gate-review-builder` | builder | `safety-gate-review-checklist-reviewer` | 4 scripts | Generate an audit-ready safety gate review record workbook for ISO 26262 and ISO 21434 phase-gate reviews capturing entry criteria, required deliverables, exit criteria, action items, and Go/Conditional/No-Go decisions for concept exit, … |
| `safety-gate-review-checklist-reviewer` | reviewer | `safety-gate-review-builder` | 7 scripts | Run an automated and manual confirmation review on any ISO 26262 safety gate review record capturing 25+ audit checks for entry criteria, deliverable completeness, exit criteria verification, action items, and gate decision documentation. … |
| `safety-program-risk-register-builder` | builder | `safety-program-risk-register-checklist-reviewer` | 4 scripts | Generate an audit-ready safety program risk register workbook for ISO 26262 and ISO 21434 program management capturing risks affecting safety case delivery including resource gaps, tool qualification gaps, supplier delays, late … |
| `safety-program-risk-register-checklist-reviewer` | reviewer | `safety-program-risk-register-builder` | 8 scripts | Run an automated and manual confirmation review on any ISO 26262 safety program risk register capturing 25+ audit checks for risk scoring methodology, mitigation ownership, escalation triggers, and completeness. Produces an audit-ready … |
| `wp-status-rollup-builder` | builder | `wp-status-rollup-checklist-reviewer` | 4 scripts | Generate an audit-ready work product status roll-up workbook for ISO 26262 and ISO 21434 program management aggregating completion percentage, owner, due date, dependencies, ASIL, and blocking issues across all safety lifecycle work … |
| `wp-status-rollup-checklist-reviewer` | reviewer | `wp-status-rollup-builder` | 8 scripts | Run an automated and manual confirmation review on any ISO 26262 work product status rollup capturing 25+ audit checks for data completeness, owner assignments, dependency validity, critical path identification, and burndown accuracy. … |

### MBSE

Standards reference: MBSE methodology. 3 pairs, 6 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `mbse-model-architecture-builder` | builder | `mbse-model-architecture-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready MBSE model architecture workbook scaffolding the four ARCADIA layers of operational, system, logical, and physical analysis with viewpoints, structural elements, behavioral elements, and inter-layer traceability for … |
| `mbse-model-architecture-checklist-reviewer` | reviewer | `mbse-model-architecture-builder` | 7 scripts, 2 refs | Run a confirmation review on any MBSE model architecture xlsx workbook, executing 30+ checks across four ARCADIA layers to confirm structural completeness, inter-layer traceability, and readiness for Capella, Cameo, or Rhapsody import. Use … |
| `mbse-requirements-allocation-builder` | builder | `mbse-requirements-allocation-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready MBSE requirements allocation matrix workbook capturing system, sub-system, and component-level requirement decomposition with allocation to logical and physical model elements, satisfaction relationships, derive … |
| `mbse-requirements-allocation-checklist-reviewer` | reviewer | `mbse-requirements-allocation-builder` | 7 scripts, 2 refs | Run a confirmation review on any MBSE requirements allocation matrix xlsx workbook, executing 28+ checks to confirm requirement decomposition, allocation completeness, relationship validity, and coverage against logical and physical … |
| `mbse-system-context-builder` | builder | `mbse-system-context-checklist-reviewer` | 4 scripts, 2 refs | Generate an audit-ready MBSE system context workbook capturing system boundaries, external actors, system interfaces, operational scenarios, use cases, and stakeholder needs as the foundation for the operational analysis layer in ARCADIA, … |
| `mbse-system-context-checklist-reviewer` | reviewer | `mbse-system-context-builder` | 7 scripts, 2 refs | Run a confirmation review on any MBSE system context xlsx workbook, executing 25+ checks to confirm complete actor inventory, interface definition, use case population, and stakeholder needs capture. Use this skill when the user mentions … |

### SysML

Standards reference: OMG SysML. 4 pairs, 8 skills.

| Skill | Role | Pair | Assets | Purpose |
|---|---|---|---|---|
| `sysml-activity-diagram-builder` | builder | `sysml-activity-diagram-checklist-reviewer` | 4 scripts | Generate an audit-ready SysML Activity Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing activities, actions, control flows, object flows, decision and merge nodes, fork and join nodes, swim-lanes, pins, and parameter sets for … |
| `sysml-activity-diagram-checklist-reviewer` | reviewer | `sysml-activity-diagram-builder` | 7 scripts | Run a confirmation review on any SysML activity diagram xlsx, probing for well-formedness, control/object flow integrity, decision node guards, fork/join balance, and swim-lane consistency per OMG SysML 1.6 and 2.0. Use this skill when the … |
| `sysml-block-diagram-builder` | builder | `sysml-block-diagram-checklist-reviewer` | 4 scripts | Generate an audit-ready SysML Block Definition Diagram and Internal Block Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing blocks, properties, parts, ports (flow, full, proxy), connectors, item flows, and value type … |
| `sysml-block-diagram-checklist-reviewer` | reviewer | `sysml-block-diagram-builder` | 7 scripts | Run a confirmation review on any SysML block diagram xlsx, probing for well-formedness, structural integrity, port typings, connector completeness, and item flow semantics per OMG SysML 1.6 and 2.0. Use this skill when the user mentions … |
| `sysml-requirement-diagram-builder` | builder | `sysml-requirement-diagram-checklist-reviewer` | 4 scripts | Generate an audit-ready SysML Requirement Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing requirement blocks with id and text, derive, satisfy, verify, refine, copy, and trace relationships, requirement containment … |
| `sysml-requirement-diagram-checklist-reviewer` | reviewer | `sysml-requirement-diagram-builder` | 7 scripts | Run a confirmation review on any SysML requirement diagram xlsx, probing for well-formedness, hierarchy integrity, relationship validity, and traceability completeness per OMG SysML 1.6 and 2.0. Use this skill when the user mentions sysml … |
| `sysml-state-machine-builder` | builder | `sysml-state-machine-checklist-reviewer` | 4 scripts | Generate an audit-ready SysML State Machine Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing state machines, simple and composite states, transitions with triggers and guards and effects, entry and exit and do behaviors, … |
| `sysml-state-machine-checklist-reviewer` | reviewer | `sysml-state-machine-builder` | 7 scripts | Run a confirmation review on any SysML state machine diagram xlsx, probing for well-formedness, transition completeness, guard coherence, pseudo-state correctness, and region balance per OMG SysML 1.6 and 2.0. Use this skill when the user … |

## Alias registry

Two reviewers use a shortened base name and are paired by this registry rather than by filename convention. Any tooling that pairs skills mechanically must consult this table first.

| Builder | Reviewer | Reason |
|---|---|---|
| `item-definition-builder` | `item-def-checklist-reviewer` | Reviewer shipped with the shortened base `item-def`; its frontmatter `name` and all external references already use that form. |
| `ppap-package-builder` | `ppap-checklist-reviewer` | Reviewer covers the whole PPAP package under the shorter base `ppap`. |

## Conversion provenance

| Source path in `.skill` archive | Destination in this repository |
|---|---|
| `SKILL.md` | `SKILL.md`, byte-identical |
| `scripts/**` | `scripts/**`, byte-identical, including the `scripts/office/` helper package |
| `references/**` | `references/**`, byte-identical |
| `examples/*.json` | `templates/*.json` and a retained `examples/*.json` copy |
| `examples/*.xlsx` | `references/examples/*.xlsx` and a retained `examples/*.xlsx` copy |
| `sw-hsis-builder/README.md` | `references/source_README.md` |
| `secure-coding-guidelines-builder/test_builder.py` | `scripts/test_builder.py` |
| `.placeholder` (4 zero-byte files) | dropped |

JSON example inputs were promoted to `templates/` because they are meant to be copied and edited for a new project, which is exactly the role `templates/` plays in the Manus skill layout. The original `examples/` copy is retained because 46 `SKILL.md` bodies and 7 script docstrings cite `examples/<file>.json` by literal path, and those texts were preserved verbatim. XLSX examples are finished demo outputs rather than inputs, so they belong under `references/`.

## Known upstream defects carried forward

The following problems exist in the source `.skill` archives and were deliberately not patched, because the conversion brief required verbatim preservation of instructions and scripts. Each was confirmed by listing the original ZIP members.

| Skill | Defect | Effect |
|---|---|---|
| `bus-load-analysis-checklist-reviewer` | `scripts/check_definitions.py` is truncated mid-statement at line 191, leaving the `CHECKS` dictionary opened on line 174 unclosed. The archive CRC is valid, so the truncation is in the stored bytes. | The module raises `SyntaxError` on import, so this reviewer's checklist generation cannot run until the file is repaired. |
| `cdd-checklist-reviewer` | `SKILL.md` instructs reading `references/methodology.md` and `references/cdd_checks.md`; the archive contains no `references/` directory. | Those two reads fail; the reviewer must rely on `scripts/check_definitions.py` for criteria. |
| `dtc-catalog-checklist-reviewer` | `SKILL.md` instructs reading `references/methodology.md` and `references/dtc_checks.md`; the archive contains no `references/` directory. | Same as above. |
| `dtc-catalog-builder` | `SKILL.md` cites `examples/sample_input.json`, absent from the archive. | No worked input example; the JSON schema in `scripts/generate_dtc.py` is the fallback. |
| `dem-config-builder` | `SKILL.md` cites `examples/sample_input.json`, absent from the archive. | Same as above, schema in `scripts/generate_dem.py`. |
| `odx-builder` | `SKILL.md` cites `examples/sample_input.json`, absent from the archive. | Same as above, schema in `scripts/generate_odx.py`. |

## Verification record

| Gate | Result |
|---|---|
| Archives unpacked | 152 of 152, every archive root matching its filename stem |
| SHA-256 byte identity, source file to destination | 1,253 source files verified across 1,296 destination paths |
| Source files left unmapped | 0, excluding 4 zero-byte `.placeholder` artifacts |
| Frontmatter validation of every `SKILL.md` | 152 pass: `name` and `description` only, hyphen-case names matching directory names, descriptions within the 1,024-character limit |
| Relative paths cited in `SKILL.md` bodies | All resolve except the 7 documented upstream gaps |
| Python parse check across 849 bundled scripts | 1 pre-existing failure, 0 introduced by conversion |
| Builder/reviewer pairing | 76 complete pairs, 0 unpaired builders, 0 orphan reviewers |

