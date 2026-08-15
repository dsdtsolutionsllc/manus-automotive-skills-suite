# Manus Automotive Skills Suite

**152 automotive engineering Agent Skills — 76 builder/reviewer pairs — converted from Claude Code `.skill` archives into Manus skill directories.**

This repository is a format conversion of [`jherrodthomas/automotive-skills-suite`](https://github.com/jherrodthomas/automotive-skills-suite) [1], which distributes its skills as 152 self-contained `.skill` ZIP archives intended for Claude Code and Claude Desktop. Manus loads skills from **directories on a filesystem** rather than from archives, so every archive here has been unpacked and re-laid-out to match the Manus skill anatomy: a `SKILL.md` at the skill root, with optional `scripts/`, `references/`, and `templates/` subdirectories [2].

The conversion is deliberately conservative. Instruction text, Python scripts, and reference documents are reproduced **byte for byte** — all 1,253 source files were verified by SHA-256 digest after conversion. No `SKILL.md` frontmatter was rewritten, because the upstream frontmatter already satisfies Manus requirements: each file carries exactly a `name` and a `description`, each `name` is hyphen-case and matches its directory, and every description sits comfortably below the 1,024-character limit. What changed is the packaging, not the engineering content.

| Attribute | Value |
|---|---|
| Skills | 152 |
| Builder/reviewer pairs | 76 complete pairs, no orphans |
| Engineering domains | 13 |
| Bundled Python scripts | 849 |
| Bundled reference documents | 213 |
| Bundled input templates | 39 |
| Total files under `skills/` | 1,296 (14 MB) |
| Source commit converted | [`dc732bf`](https://github.com/jherrodthomas/automotive-skills-suite/commit/dc732bf565a5ae9869ca4f7b6422bc3b3a658e2f), dated 2026-08-14 |
| License | MIT, carried forward from the source repository |

## What these skills actually do

The suite encodes a single repeatable operating model rather than 152 unrelated tricks. Every engineering artifact in the automotive safety, cybersecurity, and quality lifecycle is covered twice: once by a **builder** that produces the artifact, and once by a **reviewer** that audits it.

A builder interviews the engineer for structured inputs, writes them to a JSON file, and generates a multi-tab `.xlsx` deliverable with live formulas, consistent styling, and traceability columns. Many builders additionally read an *upstream* workbook, so the JSON plus the upstream artifact remain the source of truth and the generated workbook is a derived product. A reviewer takes an existing workbook — whether produced by the paired builder or supplied by a supplier — probes it with a domain-specific extractor, evaluates it against codified check definitions, and writes a **separate** checklist workbook containing an executive summary, per-check findings, recommended actions, and a KPI dashboard. Reviewers never modify the artifact under review; gaps land in the recommended-actions tab instead.

> Every builder is paired with a reviewer for confirmation-measures compliance. Reviewers never modify source artifacts — gaps land in Recommended Actions.
>
> — source repository README [1]

This division matters for ISO 26262 work in particular, where confirmation measures must be performed with a degree of independence from the authoring activity. Keeping the builder and the reviewer as distinct skills with distinct instructions mirrors that separation instead of collapsing it into one prompt.

## Lifecycle chains

The suite's real value is the chain: downstream skills consume upstream skills' workbooks as stable file-format contracts, so a change at the top propagates predictably. The primary functional-safety chain and the four parallel chains are reproduced below from the source repository's own description [1].

```
Item Definition ─→ Safety Plan ─→ DIA
       │
       ▼
     HARA ─→ FSC ─→ TSC
                     │
        ┌────────────┴────────────┐
        ▼                         ▼
     HW Lane                   SW Lane
   HW-SR                      SW-SR
   HW Architecture            SW Architecture
   HSI                        SW FMEA
   FMEDA                      SW-HSIS
        └────────────┬────────────┘
                     ▼
              Safety Case (capstone)
```

| Chain | Sequence | Standard |
|---|---|---|
| Functional safety concept | Item Definition → Safety Plan → DIA, then HARA → FSC → TSC → HW and SW lanes → Safety Case | ISO 26262 |
| Cybersecurity | TARA → Cybersecurity Goals → Cybersecurity Concept → Cybersecurity Architecture → Incident Response Plan and Secure Coding Guidelines | ISO/SAE 21434, UN R155 |
| SOTIF | SOTIF Analysis → Triggering Conditions → Validation Strategy | ISO 21448 |
| Production quality | APQP Plan → DFMEA → PFMEA → Control Plan → PPAP Package | IATF 16949, AIAG-VDA |
| Process improvement | ASPICE Assessment → Gap Analysis → Improvement Plan → Process Evidence | Automotive SPICE PAM |

These handoffs are literal, not conceptual. `fsc-builder` reads a HARA workbook produced by `hara-builder`; `tsc-builder` reads the resulting FSC workbook; `fmeda-builder` and the rest of the hardware lane read the TSC workbook. Thirteen builders name their upstream producer explicitly in their instructions, and `tsc-builder` is referenced by four downstream skills, making it the busiest junction in the chain. Because the contract is a worksheet layout rather than an API, a reviewer workbook from one vendor's spreadsheet can often be produced without ever running the paired builder.

## Importing into Manus

Manus offers four ways to add a skill from the **Skills** tab in the left-hand menu, via the **+ Add** button: build from a conversation, upload a file, browse the official library, or import from GitHub [2] [3].

### Import a single skill from GitHub

The GitHub import path expects a repository whose **`SKILL.md` sits at the root level**, alongside its `scripts/`, `references/`, or `templates/` directories [3]:

> To share a Skill on GitHub, simply create a public repository that contains your `SKILL.md` file at the root level, along with any necessary `scripts/`, `references/`, or `templates/` directories.
>
> — Manus Help Center [3]

In the Manus interface, open **Skills → + Add → Import from GitHub**, paste a repository URL, and click **Import**.

### Upload a single skill, the recommended route for this repository

Because this repository is a monorepo of 152 skills, the most reliable path is to hand Manus one packaged skill at a time. The **Upload a skill** dialog accepts a `.skill` file, a `.zip` archive, or a plain folder [2] [3]. A helper script is included to produce those archives:

```bash
git clone https://github.com/jherrodthomas/manus-automotive-skills-suite.git
cd manus-automotive-skills-suite

# Package one skill, or a specific set
python3 tools/package_skills.py hara-builder hara-checklist-reviewer

# Package the entire suite (152 archives into dist/)
python3 tools/package_skills.py

# Emit .zip instead of .skill if you prefer
python3 tools/package_skills.py --ext zip hara-builder
```

Each archive is written to `dist/` with the skill name as its internal root directory, which is the layout both Manus and Claude Code expect. Drag the resulting file into **Skills → + Add → Upload a skill**. Alternatively, skip packaging entirely and drag the `skills/hara-builder/` folder straight into the same dialog, since folder upload is supported.

Once a skill is in your library, invoke it in chat by typing `/` and selecting it, or simply describe the task — each skill's `description` field is written as a trigger surface listing artifact names, standards, and casual phrasings such as "I need the safety analysis for this ECU", so the agent will usually reach for the right skill unprompted.

### Bulk import: the limitation and the workarounds

There is no supported one-click path to install 152 skills at once. The documented GitHub import expects a single root-level `SKILL.md`, whereas this repository intentionally nests 152 of them under `skills/<name>/SKILL.md` to keep the suite navigable and version-controlled as one unit. Pointing the GitHub importer at this repository root therefore does not fan out into 152 separate library entries.

Four practical workarounds exist, in rough order of effort:

| Approach | How | Trade-off |
|---|---|---|
| Install on demand | Package and upload only the skills a given program needs. A typical ISO 26262 concept-phase engagement needs six to eight skills, not 152. | Lowest effort, and keeps your skill library legible. This is the recommended default. |
| Batch upload | Run `python3 tools/package_skills.py` once, then upload the archives from `dist/` in groups through the upload dialog. | Still a manual dialog per file, but no repository restructuring. |
| Per-skill repositories | Publish each `skills/<name>/` directory as its own small public repository so each one has a root-level `SKILL.md`, then use **Import from GitHub** per skill. | 152 repositories to create and maintain; only worth it if you want individually citable GitHub URLs. |
| Sandbox-side install | Ask Manus to clone this repository inside its sandbox and copy the directories into `/home/ubuntu/skills/`. Manus reads skills from that path during a session. | Fast and scriptable, but session-scoped rather than a permanent library entry. |

A short prompt covering the last option:

> Clone https://github.com/jherrodthomas/manus-automotive-skills-suite, then copy `skills/hara-builder`, `skills/fsc-builder`, and `skills/tsc-builder` into `/home/ubuntu/skills/` and confirm each SKILL.md loads.

### Audit before you run

Manus explicitly recommends reviewing community skills before use, since they carry executable code [2]. That advice applies here: this suite ships 849 Python scripts, and one of them is known to be broken upstream (see [Known defects](#known-defects-carried-forward-from-upstream)). A reasonable first prompt after importing anything from this repository:

> Review the skill named `fmeda-builder`. Analyze its SKILL.md and every script under `scripts/`. Explain what it does, flag any risky operations, and tell me whether it is safe to run.

## Dependencies

Every skill in the suite runs on the same small toolchain. Nothing needs to be installed to *read* a skill; these are required only when you execute a builder or reviewer script.

| Dependency | Required by | Notes |
|---|---|---|
| Python 3.10 or newer | All 152 skills | 306 scripts declare `from __future__ import annotations` and the codebase uses PEP 585 generics such as `list[str]` and `dict[str, int]`. Verified end to end on Python 3.12. |
| `openpyxl` | All 152 skills | The sole third-party requirement for normal operation, with 1,259 import sites. Install with `pip3 install openpyxl`. Verified against openpyxl 3.1.5. |
| LibreOffice (`soffice`) | Optional, all skills that ship `scripts/recalc.py` | Builders write live formulas but cannot compute their cached values. `recalc.py` drives headless LibreOffice to evaluate every formula and re-save, so the workbook shows numbers rather than blanks in viewers that do not recalculate. Skip it and the formulas still recompute the moment the file is opened in Excel or LibreOffice. A bundled `scripts/office/soffice.py` helper works around blocked `AF_UNIX` sockets in sandboxed environments. |
| `graphviz` Python package plus Graphviz system binaries | `fsc-builder` only | Used by `scripts/fault_tree_renderer.py` to render one fault tree per safety goal. Install with `pip3 install graphviz` and `sudo apt-get install graphviz`. The FSC workbook still generates without it; only the rendered tree images are lost. |

```bash
# Minimum viable environment
pip3 install openpyxl

# Full environment, including fault-tree rendering and formula recalculation
pip3 install openpyxl graphviz
sudo apt-get install -y graphviz libreoffice
```

One builder, `tsc-builder`, additionally exports a `.drawio` architecture diagram. That file is written as plain XML and needs no extra dependency; open it at [app.diagrams.net](https://app.diagrams.net) or in the draw.io desktop application.

## Builder and reviewer pair relationships

Every builder has exactly one reviewer and every reviewer has exactly one builder: 76 pairs, zero unpaired builders, zero orphaned reviewers. The naming convention is mechanical, which makes the pairing derivable in code:

```
<base>-builder   ⟷   <base>-checklist-reviewer
```

So `hara-builder` pairs with `hara-checklist-reviewer`, `dfmea-builder` with `dfmea-checklist-reviewer`, and so on for 74 of the 76 pairs.

### The two alias exceptions

Two reviewers were published under a **shortened base name** and therefore cannot be found by string substitution. Any tool that pairs these skills automatically must consult the alias registry first, or it will report two false orphans.

| Builder | Paired reviewer | Why the name differs |
|---|---|---|
| `item-definition-builder` | `item-def-checklist-reviewer` | The reviewer shipped with the shortened base `item-def`. Its internal frontmatter `name` and every external reference already use that form, so renaming it would break installed copies for no functional gain. |
| `ppap-package-builder` | `ppap-checklist-reviewer` | The reviewer covers the entire PPAP package under the shorter base `ppap`, and the same rename blast radius applies. |

The upstream repository adopted the alias path as canonical rather than renaming the files, and documented the decision in `docs/PAIRING_ALIASES.md` [4]. This conversion preserves that decision verbatim. Both exceptions are encoded in `tools/verify_skills.py`, so the suite validates cleanly:

```bash
$ python3 tools/verify_skills.py
skills checked        : 152
builders / reviewers  : 76 / 76
pairs resolved        : 76
python files parsed   : 849
documented exceptions : 7 missing paths, 1 unparsable script

All checks passed.
```

## Skill directory layout

Each converted skill follows the Manus anatomy [2]. Progressive disclosure means the `description` is always in context at roughly 100 tokens, the `SKILL.md` body loads only when the skill triggers, and bundled resources load only when the instructions reach for them — which is why the reference documents live in separate files rather than inline.

```text
skills/hara-builder/
├── SKILL.md                          # frontmatter (name, description) + workflow instructions
├── scripts/
│   ├── generate_hara.py              # builder entry point
│   ├── recalc.py                     # optional LibreOffice formula evaluation
│   └── office/
│       ├── __init__.py
│       └── soffice.py                # headless LibreOffice helper
├── references/                       # domain methodology, loaded on demand
│   ├── malfunctions.md               # the 14 malfunction guide words, M01–M14
│   ├── severity_ais.md               # S0–S3 with AIS injury mapping
│   ├── exposure.md                   # E0–E4
│   ├── controllability.md            # C0–C3 with reaction-time anchors
│   ├── asil_matrix.md                # ASIL lookup table and formula pattern
│   ├── operating_environments.md
│   └── fsc_handoff.md
├── templates/
│   └── sample_input_esc.json         # worked ESC example to clone for a new item
└── examples/
    └── sample_input_esc.json         # retained copy; instructions cite this path
```

Reviewer skills follow a parallel shape, typically `scripts/<domain>_probe.py` to extract the workbook contents, `scripts/check_definitions.py` to hold the codified criteria, `scripts/generate_checklist.py` to write the output workbook, and `scripts/dashboard.py` to draw the KPI tiles and charts.

### Why `examples/` still exists alongside `templates/`

The conversion brief called for renaming `examples/` to `templates/` where the contents are genuinely templates. The 39 JSON files qualify — they are worked inputs meant to be copied and edited for a new project, which is precisely the role `templates/` plays in the Manus layout. The four XLSX files do not; they are finished demonstration outputs, so they were filed under `references/examples/`.

Moving the directory outright would have broken something, however. Forty-six `SKILL.md` bodies and seven Python docstrings cite `examples/<file>.json` by literal path, and the brief also required preserving those texts verbatim. Rather than choose between a correct layout and correct instructions, this conversion provides both: JSON examples appear under `templates/` where a Manus-native reader expects them, and the original `examples/` copy is retained so that every documented path still resolves. The duplication accounts for 43 of the 1,296 files in `skills/`, roughly 300 KB.

## Repository structure

```text
manus-automotive-skills-suite/
├── README.md                      # this file
├── MANIFEST.md                    # machine-readable index of all 152 skills
├── LICENSE                        # MIT, carried forward from the source repository
├── skills/                        # 152 Manus skill directories
│   ├── hara-builder/
│   ├── hara-checklist-reviewer/
│   └── ...
└── tools/
    ├── package_skills.py          # bundle skill directories into .skill or .zip archives
    └── verify_skills.py           # validate frontmatter, paths, scripts, and pairing
```

`MANIFEST.md` is the machine-readable companion to this document. It carries suite totals, a numbered pair index, per-domain skill tables with asset counts, the alias registry, the full source-to-destination provenance mapping, the known-defect register, and the verification record. It is generated from the converted tree rather than hand-maintained, so its counts cannot drift from the skills it indexes.

## Complete skill inventory

Skills are grouped by engineering domain using the same ordered prefix rules the source repository applied when generating its status report [5], so the domain labels here match upstream. Each row is a pair: the named builder plus its confirmation reviewer.

| Domain | Pairs | Skills |
|---|---:|---:|
| Functional Safety (ISO 26262) | 15 | 30 |
| Quality (IATF 16949 / AIAG-VDA) | 10 | 20 |
| Network and Communication | 8 | 16 |
| Cybersecurity (ISO/SAE 21434) | 6 | 12 |
| AUTOSAR | 5 | 10 |
| Diagnostics | 5 | 10 |
| Program Management | 5 | 10 |
| Verification and Validation | 5 | 10 |
| Automotive SPICE (ASPICE PAM) | 4 | 8 |
| SysML | 4 | 8 |
| Calibration and Measurement | 3 | 6 |
| MBSE | 3 | 6 |
| SOTIF (ISO 21448) | 3 | 6 |
| **Total** | **76** | **152** |

### Functional Safety (ISO 26262)

15 pairs, 30 skills. Standards reference: ISO 26262.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `dia-builder` | `dia-checklist-reviewer` | Generate an audit-ready ISO 26262-8 Section 5 Development Interface Agreement (DIA) workbook from a JSON contract template. Produces a 12-tab xlsx with title page, parties, RACI matrix with … |
| `fmeda-builder` | `fmeda-checklist-reviewer` | Generate an audit-ready ISO 26262-5 Hardware Safety Analysis (FMEDA + SPFM/LFM/PMHF metrics) workbook by reading a TSC xlsx and HW BOM JSON. Enumerates failure modes per HW element, … |
| `fsc-builder` | `fsc-checklist-reviewer` | Generate an audit-ready ISO 26262 Functional Safety Concept (FSC) workbook by reading a HARA xlsx (produced by hara-builder) plus a system block-diagram JSON. Builds one fault tree per … |
| `hara-builder` | `hara-checklist-reviewer` | Generate an audit-ready ISO 26262 Hazard Analysis and Risk Assessment (HARA) workbook from an item definition and function list. Produces a multi-tab xlsx with assumptions, architecture … |
| `hsi-builder` | `hsi-checklist-reviewer` | Generate a contract-grade ISO 26262 Hardware-Software Interface (HSI) specification workbook from a TSC xlsx plus refinement JSON. Per ISO 26262-4 Section 6.4.6 and ISO 26262-5 Section … |
| `hw-architecture-builder` | `hw-architecture-checklist-reviewer` | Generate an audit-ready ISO 26262-5 §7 hardware architecture workbook from a TSC xlsx (system-level architecture) and a HW BOM JSON (detailed IC and PCB refinement). Produces 12-tab xlsx … |
| `hw-safety-reqs-builder` | `hw-safety-reqs-checklist-reviewer` | Generate an audit-ready ISO 26262-5 Section 6 Hardware Safety Requirements workbook by reading a TSC xlsx (produced by tsc-builder) and optional project metadata JSON. Per HW-TSR, derives … |
| `item-definition-builder` | `item-def-checklist-reviewer` *(alias pairing)* | Produce an audit-ready ISO 26262-3 Item Definition workbook from structured data. 11-tab xlsx captures scope, functions, boundary, interfaces, operating modes, allocations, and assumptions. … |
| `safety-case-builder` | `safety-case-checklist-reviewer` | Generate an audit-ready ISO 26262-2 Safety Case workbook that integrates evidence from all prior phases (HARA, FSC, TSC, FMEDA, SW/HW requirements) into a structured Goal Structuring … |
| `safety-plan-builder` | `safety-plan-checklist-reviewer` | Generate an audit-ready ISO 26262-2 Section 6 Safety Plan workbook. Produces a 12-tab xlsx defining project scope, roles, ASIL targets, work products, confirmation review assignments with … |
| `sw-arch-builder` | `sw-arch-checklist-reviewer` | Generate an audit-ready ISO 26262-6 Section 7 software architecture workbook from a TSC xlsx (system-level architecture) and a SW architecture JSON (component decomposition, task … |
| `sw-fmea-builder` | `sw-fmea-checklist-reviewer` | Generate an audit-ready ISO 26262-9 section 8 + ISO 26262-6 sections 7-8 Software FMEA workbook. Enumerates failure modes per SW component type (Application/Service/Driver/Diagnostic), … |
| `sw-hsis-builder` | `sw-hsis-checklist-reviewer` | Generate a contract-grade ISO 26262-6 Software-side Hardware-Software Interface Specification workbook from an HSI xlsx plus refinement JSON. Per ISO 26262-6 Section 7 and alignment with … |
| `sw-sr-builder` | `sw-sr-checklist-reviewer` | Generate an audit-ready ISO 26262-6 Clause 6 Software Safety Requirements workbook by reading a TSC xlsx and optional project metadata JSON. Per SW-TSR, derives one or more SW-SRs … |
| `tsc-builder` | `tsc-checklist-reviewer` | Generate an audit-ready ISO 26262 Technical Safety Concept (TSC) workbook by reading an FSC xlsx (produced by fsc-builder) plus a system architecture refinement JSON. Per FSR, proposes … |

### Cybersecurity (ISO/SAE 21434)

6 pairs, 12 skills. Standards reference: ISO/SAE 21434.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `cs-architecture-builder` | `cs-architecture-checklist-reviewer` | Generate an audit-ready ISO/SAE 21434 Cybersecurity Architecture workbook from a CS Concept xlsx and a CS architecture JSON. Produces 12-tab xlsx with CSR catalog, cryptographic inventory, … |
| `cs-concept-builder` | `cs-concept-checklist-reviewer` | Generate an audit-ready ISO/SAE 21434 Cybersecurity Concept workbook by reading a CS Goals xlsx (produced by cs-goals-builder) plus a system block-diagram JSON. Builds one … |
| `cs-goals-builder` | `cs-goals-checklist-reviewer` | Generate an audit-ready ISO/SAE 21434 Cybersecurity Goals workbook from a TARA xlsx. Derives high-level security objectives from threat scenarios, assigns CAL (Cybersecurity Assurance Level … |
| `incident-response-plan-builder` | `incident-response-plan-checklist-reviewer` | Generate an audit-ready ISO/SAE 21434 Section 13 Incident Response Plan workbook with PSIRT roster, severity SLAs, detection sources, workflow stages, OTA patch management, regulatory … |
| `secure-coding-guidelines-builder` | `secure-coding-guidelines-checklist-reviewer` | Generate ISO 21434-aligned secure coding guidelines for embedded automotive software. Reads a project JSON (code base, CAL, language) and scaffolds a 14-tab excel workbook with secure … |
| `tara-builder` | `tara-checklist-reviewer` | Generate an audit-ready ISO/SAE 21434 Clause 15 Threat Analysis and Risk Assessment (TARA) workbook from threat scenarios and feasibility ratings. Produces a 13-tab xlsx with assumptions, … |

### SOTIF (ISO 21448)

3 pairs, 6 skills. Standards reference: ISO 21448.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `sotif-analysis-builder` | `sotif-analysis-checklist-reviewer` | Generate an audit-ready ISO 21448 SOTIF (Safety of the Intended Functionality) analysis workbook for ADAS/AV systems. Produces 12-tab xlsx covering item definition, ODD (Operational Design … |
| `sotif-validation-strategy-builder` | `sotif-validation-strategy-checklist-reviewer` | Generate an ISO 21448 Validation & Verification strategy workbook for ADAS/AV systems. Produces 12-tab xlsx covering validation methods (real-world, simulation, proving ground, HIL/SIL), … |
| `triggering-conditions-builder` | `triggering-conditions-checklist-reviewer` | Generate a detailed ISO 21448 triggering conditions catalog for ADAS/AV systems. Produces 11-tab xlsx enumerating environmental, sensor, road infrastructure, road user, system state, driver … |

### Quality (IATF 16949 / AIAG-VDA)

10 pairs, 20 skills. Standards reference: IATF 16949, AIAG-VDA FMEA, AIAG MSA/SPC/PPAP.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `5-why-builder` | `5-why-checklist-reviewer` | Generate an audit-ready 5-Why root cause analysis workbook. Produces an 8-tab xlsx with problem definition, hierarchical 5-Why tree showing multiple cause branches, root causes identified … |
| `8d-problem-solving-builder` | `8d-problem-solving-checklist-reviewer` | Generate an audit-ready 8D problem-solving workbook for warranty, customer complaint, or field failure response. Produces an 11-tab xlsx with problem definition (title page, document … |
| `apqp-plan-builder` | `apqp-plan-checklist-reviewer` | Generate an audit-ready AIAG APQP 5-phase automotive quality planning master plan workbook. Produces a 15-tab xlsx covering program definition, cross-functional team, five APQP phases with … |
| `control-plan-builder` | `control-plan-checklist-reviewer` | Generate an AIAG Production Control Plan xlsx from JSON input. Produces 13-tab workbook with title, document control, header block, process reference, main control plan worksheet, special … |
| `dfmea-builder` | `dfmea-checklist-reviewer` | Generate an audit-ready AIAG-VDA 2019 Design FMEA workbook from structured JSON input. Implements the 7-step process with Function Analysis, Failure Analysis, Risk Analysis using … |
| `fishbone-builder` | `fishbone-checklist-reviewer` | Generate an audit-ready Ishikawa cause-and-effect diagram workbook. Produces a 12-tab xlsx with problem statement, structured 6Ms (Manpower, Methods, Machines, Materials, Measurement, … |
| `msa-gage-rr-builder` | `msa-gage-rr-checklist-reviewer` | Generate an audit-ready Measurement System Analysis (MSA) Gauge R&R workbook per AIAG MSA 4th edition. Produces a 12-tab xlsx with gage information, study design, raw Variable Gauge R&R … |
| `pfmea-builder` | `pfmea-checklist-reviewer` | Generate an AIAG-VDA Process FMEA (manufacturing-focused) workbook from a JSON input file. Analyzes manufacturing process steps (SMT placement, reflow, ICT, conformal coat, assembly) for … |
| `ppap-package-builder` | `ppap-checklist-reviewer` *(alias pairing)* | Generate a complete AIAG Production Part Approval Process (PPAP) submission package workbook integrating upstream artifact references (DFMEA, PFMEA, Control Plan, MSA, dimensional data, … |
| `spc-chart-builder` | `spc-chart-checklist-reviewer` | Generate an audit-ready Statistical Process Control (SPC) control chart workbook. Produces an 11-tab xlsx with Xbar-R or Xbar-S control charts, process capability (Cp, Cpk, Pp, Ppk), … |

### Automotive SPICE (ASPICE PAM)

4 pairs, 8 skills. Standards reference: Automotive SPICE PAM 3.1 / 4.0.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `aspice-assessment-builder` | `aspice-assessment-checklist-reviewer` | Generate a multi-tab ASPICE PAM v3.1/v4.0 process assessment workbook with capability level ratings, base practices, generic practices, and process attribute assessments. Produces 13 tabs … |
| `aspice-gap-analysis-builder` | `aspice-gap-analysis-checklist-reviewer` | Generate an ASPICE gap analysis workbook from an upstream assessment, identifying capability level gaps and missing practices to reach target capability. Produces 10 tabs including Current … |
| `aspice-improvement-plan-builder` | `aspice-improvement-plan-checklist-reviewer` | Generate an ASPICE improvement plan workbook from gap analysis, defining initiatives, timeline, resources, risks, KPIs, and stakeholder communication. Produces 11 tabs covering improvement … |
| `aspice-process-evidence-builder` | `aspice-process-evidence-checklist-reviewer` | Generate an ASPICE process evidence package workbook for a single process, documenting base practice evidence, generic practice evidence, work products, performance records, and improvement … |

### AUTOSAR

5 pairs, 10 skills. Standards reference: AUTOSAR Classic and Adaptive R22-11.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `autosar-adaptive-app-builder` | `autosar-adaptive-app-checklist-reviewer` | Generate an audit-ready AUTOSAR Adaptive Application specification workbook per AUTOSAR Adaptive Platform R22-11 covering application manifests, service manifests, machine manifests, ara - … |
| `autosar-bsw-config-builder` | `autosar-bsw-config-checklist-reviewer` | Generate an audit-ready AUTOSAR Classic BSW (Basic Software) configuration workbook per AUTOSAR R22-11 covering MCAL, ECU Abstraction, Service Layer, and Complex Driver modules with … |
| `autosar-composition-builder` | `autosar-composition-checklist-reviewer` | Generate an audit-ready AUTOSAR Composition SWC specification workbook per AUTOSAR R22-11 covering composition hierarchy, contained SWC instances, assembly connectors, delegation … |
| `autosar-rte-mapping-builder` | `autosar-rte-mapping-checklist-reviewer` | Generate an audit-ready AUTOSAR RTE (Run-Time Environment) mapping specification workbook per AUTOSAR R22-11 covering data mappings, runnable to OS task allocation, exclusive area to OS … |
| `autosar-swc-builder` | `autosar-swc-checklist-reviewer` | Generate an audit-ready AUTOSAR Classic Platform SWC (Software Component) specification workbook per AUTOSAR R22-11 covering SWC type definition, port interfaces (sender-receiver and … |

### Network and Communication

8 pairs, 16 skills. Standards reference: CAN, LIN, FlexRay, Automotive Ethernet, ARXML.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `arxml-system-builder` | `arxml-system-checklist-reviewer` | Generate an audit-ready AUTOSAR ARXML system specification workbook per AUTOSAR Classic Platform R22-11+ covering ECU instances, system mappings, communication stack, FibexElements, port … |
| `automotive-ethernet-builder` | `automotive-ethernet-checklist-reviewer` | Generate an audit-ready Automotive Ethernet network configuration workbook per IEEE 100BASE-T1, 1000BASE-T1, and 10BASE-T1S covering SOME/IP service catalog, VLAN segmentation, switch … |
| `bus-load-analysis-builder` | `bus-load-analysis-checklist-reviewer` | Generate an audit-ready bus load analysis workbook quantifying CAN, CAN FD, FlexRay, or Automotive Ethernet bandwidth utilization with scenario-based load calculations including worst-case … |
| `communication-matrix-builder` | `communication-matrix-checklist-reviewer` | Generate an audit-ready K-Matrix communication matrix workbook covering all bus traffic across CAN, CAN FD, LIN, FlexRay, and Automotive Ethernet networks for cross-ECU coordination and … |
| `dbc-builder` | `dbc-checklist-reviewer` | Generate an audit-ready DBC specification workbook from a CAN database definition. Produces an 11-tab xlsx capturing ECU inventory, message catalog with IDs and DLC, signal definitions with … |
| `flexray-config-builder` | `flexray-config-checklist-reviewer` | Generate an audit-ready FlexRay cluster configuration workbook per ISO 17458 covering communication cycle structure, static and dynamic segments, frame allocation, slot assignment, and … |
| `gateway-routing-builder` | `gateway-routing-checklist-reviewer` | Generate an audit-ready gateway routing specification workbook for vehicle network gateway ECUs covering signal, PDU, and frame routing across CAN, CAN FD, LIN, FlexRay, and Automotive … |
| `ldf-builder` | `ldf-checklist-reviewer` | Generate an audit-ready LIN Description File (LDF) workbook in ISO 17987 format capturing master/slave nodes, frames (unconditional/event-triggered/sporadic/diagnostic), signals, schedule … |

### Diagnostics

5 pairs, 10 skills. Standards reference: ISO 14229 (UDS), ISO 22901 (ODX), AUTOSAR Dem.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `cdd-builder` | `cdd-checklist-reviewer` | Generate an audit-ready CDD (CANdela Diagnostic Description) authoring workbook for Vector CANdela Studio covering ECU diagnostic specification, supported UDS services, DIDs, RIDs, DTCs, … |
| `dem-config-builder` | `dem-config-checklist-reviewer` | Generate an audit-ready AUTOSAR DEM (Diagnostic Event Manager) configuration workbook per AUTOSAR Classic Platform SWS_Dem covering event configuration, debounce algorithms, confirmation … |
| `dtc-catalog-builder` | `dtc-catalog-checklist-reviewer` | Generate an audit-ready DTC catalog workbook per ISO 14229-1 and SAE J2012 covering all diagnostic trouble codes for an ECU including code definitions, status masks, snapshot data … |
| `odx-builder` | `odx-checklist-reviewer` | Generate an audit-ready ODX (Open Diagnostic Data Exchange) authoring workbook per ISO 22901-1 covering ECU base variants, derived variants, ODX layers (Data, Communication, Vehicle, Flash … |
| `uds-services-builder` | `uds-services-checklist-reviewer` | Generate an audit-ready UDS service catalog workbook per ISO 14229-1 covering supported diagnostic services (0x10-0x86), sub-functions, DID and RID catalogs, session control … |

### Calibration and Measurement

3 pairs, 6 skills. Standards reference: ASAM MCD-2 MC (A2L), ASAM MCD-3, calibration process.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `a2l-builder` | `a2l-checklist-reviewer` | Generate an audit-ready A2L (ASAM MCD-2 MC) calibration description authoring workbook per ASAM MCD-2 MC v1.7 covering characteristics, measurements, conversion methods, axis descriptions, … |
| `calibration-data-exchange-builder` | `calibration-data-exchange-checklist-reviewer` | Generate an audit-ready calibration data exchange agreement workbook for OEM and Tier-1 calibration management covering parameter ownership matrix, baseline references, change protocols, … |
| `dcm-builder` | `dcm-checklist-reviewer` | Generate an audit-ready DCM (ETAS Data Conservation) calibration values workbook capturing characteristic values for A2L-defined parameters including scalars, curves, maps, axis points, and … |

### Verification and Validation

5 pairs, 10 skills. Standards reference: ISO 26262-4/-6 verification and validation.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `test-case-catalog-builder` | `test-case-catalog-checklist-reviewer` | Generate an audit-ready Test Case Catalog workbook capturing test case identification, preconditions, inputs, expected outputs, pass-fail criteria, traceability to requirements, test level … |
| `traceability-matrix-builder` | `traceability-matrix-checklist-reviewer` | Generate an audit-ready bidirectional traceability matrix workbook linking stakeholder needs to system requirements to subsystem requirements to component requirements to design elements to … |
| `validation-plan-builder` | `validation-plan-checklist-reviewer` | Generate an audit-ready Validation Plan workbook per ISO 26262-4 Section 9 covering validation scope, validation against safety goals, validation environments including vehicle level … |
| `verification-plan-builder` | `verification-plan-checklist-reviewer` | Generate an audit-ready Verification Plan workbook per ISO 26262-8 Section 9 and IEEE 1012 covering verification scope, verification methods (review, analysis, simulation, test), … |
| `vv-execution-report-builder` | `vv-execution-report-checklist-reviewer` | Generate an audit-ready V and V Execution Report workbook per ISO 26262-8 Section 9 capturing executed test cases, pass and fail rates, defects discovered, defect resolution status, … |

### Program Management

5 pairs, 10 skills. Standards reference: ISO 26262-2 safety management, program governance.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `change-impact-analysis-builder` | `change-impact-analysis-checklist-reviewer` | Generate an audit-ready change impact analysis workbook per ISO 26262-8 Section 8 covering change classification, affected work product mapping across HARA, FSC, TSC, HW and SW requirements … |
| `lessons-learned-builder` | `lessons-learned-checklist-reviewer` | Generate an audit-ready lessons learned register workbook per ISO 26262-2 Section 5 and IATF 16949 capturing lessons from incidents, internal audits, root cause analyses, and customer … |
| `safety-gate-review-builder` | `safety-gate-review-checklist-reviewer` | Generate an audit-ready safety gate review record workbook for ISO 26262 and ISO 21434 phase-gate reviews capturing entry criteria, required deliverables, exit criteria, action items, and … |
| `safety-program-risk-register-builder` | `safety-program-risk-register-checklist-reviewer` | Generate an audit-ready safety program risk register workbook for ISO 26262 and ISO 21434 program management capturing risks affecting safety case delivery including resource gaps, tool … |
| `wp-status-rollup-builder` | `wp-status-rollup-checklist-reviewer` | Generate an audit-ready work product status roll-up workbook for ISO 26262 and ISO 21434 program management aggregating completion percentage, owner, due date, dependencies, ASIL, and … |

### MBSE

3 pairs, 6 skills. Standards reference: MBSE methodology.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `mbse-model-architecture-builder` | `mbse-model-architecture-checklist-reviewer` | Generate an audit-ready MBSE model architecture workbook scaffolding the four ARCADIA layers of operational, system, logical, and physical analysis with viewpoints, structural elements, … |
| `mbse-requirements-allocation-builder` | `mbse-requirements-allocation-checklist-reviewer` | Generate an audit-ready MBSE requirements allocation matrix workbook capturing system, sub-system, and component-level requirement decomposition with allocation to logical and physical … |
| `mbse-system-context-builder` | `mbse-system-context-checklist-reviewer` | Generate an audit-ready MBSE system context workbook capturing system boundaries, external actors, system interfaces, operational scenarios, use cases, and stakeholder needs as the … |

### SysML

4 pairs, 8 skills. Standards reference: OMG SysML.

| Builder | Paired reviewer | Builder deliverable |
|---|---|---|
| `sysml-activity-diagram-builder` | `sysml-activity-diagram-checklist-reviewer` | Generate an audit-ready SysML Activity Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing activities, actions, control flows, object flows, decision and merge nodes, fork and … |
| `sysml-block-diagram-builder` | `sysml-block-diagram-checklist-reviewer` | Generate an audit-ready SysML Block Definition Diagram and Internal Block Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing blocks, properties, parts, ports (flow, full, … |
| `sysml-requirement-diagram-builder` | `sysml-requirement-diagram-checklist-reviewer` | Generate an audit-ready SysML Requirement Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing requirement blocks with id and text, derive, satisfy, verify, refine, copy, and … |
| `sysml-state-machine-builder` | `sysml-state-machine-checklist-reviewer` | Generate an audit-ready SysML State Machine Diagram authoring workbook per OMG SysML 1.6 and 2.0 capturing state machines, simple and composite states, transitions with triggers and guards … |

## How the conversion was performed

Each `.skill` archive is a ZIP whose single top-level directory is named after the archive. All 152 unpacked cleanly with the root directory matching the filename stem, and each contained exactly one `SKILL.md`. The mapping applied to every package was:

| Source path inside the archive | Destination in this repository | Reasoning |
|---|---|---|
| `SKILL.md` | `SKILL.md` | Byte-identical. Frontmatter was already Manus-compatible. |
| `scripts/**` | `scripts/**` | Byte-identical, including the nested `scripts/office/` helper package, so intra-script imports keep working. |
| `references/**` | `references/**` | Byte-identical. |
| `examples/*.json` | `templates/*.json`, plus a retained `examples/*.json` | Worked inputs are templates; the retained copy keeps documented paths valid. |
| `examples/*.xlsx` | `references/examples/*.xlsx`, plus a retained `examples/*.xlsx` | Demonstration outputs are reference material, not inputs. |
| `sw-hsis-builder/README.md` | `references/source_README.md` | Auxiliary human-facing documentation, kept out of the skill body per Manus guidance that skills should not carry README files [2]. |
| `secure-coding-guidelines-builder/test_builder.py` | `scripts/test_builder.py` | Executable code belongs under `scripts/`. |
| `.placeholder` in four `aspice-*-builder` packages | dropped | Zero-byte ZIP padding artifacts with no content. |

## Known defects carried forward from upstream

Three classes of pre-existing defect were found in the source archives. All were confirmed by listing the original ZIP members directly, so none is an artifact of this conversion. Because the brief required verbatim preservation of instructions and scripts, none was silently patched; they are documented instead.

| Skill | Defect | Practical effect |
|---|---|---|
| `bus-load-analysis-checklist-reviewer` | `scripts/check_definitions.py` is truncated mid-statement at line 191, leaving the `CHECKS` dictionary opened on line 174 unclosed. The archive's ZIP CRC validates and the extracted digest matches the stored stream, so the truncation is in the bytes upstream shipped. | The module raises `SyntaxError` on import, so this one reviewer cannot generate its checklist until the file is repaired. The paired `bus-load-analysis-builder` is unaffected. |
| `cdd-checklist-reviewer`, `dtc-catalog-checklist-reviewer` | Both `SKILL.md` files instruct reading `references/methodology.md` and a domain checks file, but neither archive contains a `references/` directory at all. | Those two reads fail. Each reviewer's criteria still live in `scripts/check_definitions.py`, which is intact, so the checklist itself generates. |
| `dtc-catalog-builder`, `dem-config-builder`, `odx-builder` | Each `SKILL.md` cites `examples/sample_input.json`, which is absent from the corresponding archive. | No worked input example. The JSON schema is documented in the docstring at the top of each builder's generator script, which is the practical fallback. |

Repairing these would mean editing upstream content, which is out of scope for a format conversion. They are good first contributions back to the source repository.

## Verification record

Conversion fidelity was checked mechanically rather than by inspection.

| Gate | Result |
|---|---|
| Archives unpacked | 152 of 152, every archive root matching its filename stem |
| SHA-256 byte identity, source to destination | 1,253 source files verified across 1,296 destination paths |
| Source files left unmapped | 0, excluding the four zero-byte `.placeholder` artifacts |
| Frontmatter validation | 152 of 152 pass: `name` and `description` only, hyphen-case names matching directory names, all descriptions within the 1,024-character limit and free of angle brackets |
| Relative paths cited in `SKILL.md` bodies | All resolve, except the seven documented upstream gaps |
| Python parse check across 849 scripts | 1 pre-existing failure, 0 introduced by the conversion |
| Builder/reviewer pairing | 76 complete pairs, 0 unpaired builders, 0 orphaned reviewers |
| End-to-end functional test | `hara-builder` generated a 900-row HARA workbook from `templates/sample_input_esc.json`, and `hara-checklist-reviewer` audited that workbook into a separate checklist file without modifying it |

Re-run the structural portion at any time with `python3 tools/verify_skills.py`, which needs only the Python standard library.

## Attribution and license

The automotive engineering content, instructions, scripts, and reference documents are the work of **Jherrod Thomas** and are used here under the MIT license carried forward from the source repository [1]. This repository contributes only the format conversion, the packaging and verification tooling under `tools/`, and this documentation. For substantive changes to any skill's methodology, open an issue or pull request against the upstream repository so both distributions stay aligned.

## References

[1] [jherrodthomas/automotive-skills-suite](https://github.com/jherrodthomas/automotive-skills-suite) — source repository, 152 `.skill` archives, converted at commit `dc732bf`.

[2] [Manus Skills](https://manus.im/docs/features/skills) — Manus documentation on skill anatomy, the four add paths, progressive disclosure, and auditing community skills.

[3] [How to Share and Use Skills in Manus](https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus) — Manus Help Center, on `.skill`/`.zip`/folder upload, GitHub import, and the root-level `SKILL.md` requirement for shared repositories.

[4] [docs/PAIRING_ALIASES.md](https://github.com/jherrodthomas/automotive-skills-suite/blob/main/docs/PAIRING_ALIASES.md) — upstream canonical registry for the two reviewer alias exceptions.

[5] [scripts/regen_status.py](https://github.com/jherrodthomas/automotive-skills-suite/blob/main/scripts/regen_status.py) — upstream domain-inference rules and pairing logic, mirrored by `tools/verify_skills.py` in this repository.

---

<div align="center">

Converted for Manus by **Manus AI**. Automotive engineering content by Jherrod Thomas, MIT licensed.

</div>
