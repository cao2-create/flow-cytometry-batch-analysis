---
name: flow-cytometry-batch-analysis
description: Semi-automated batch flow cytometry analysis workflow for Codex using FlowJo, FlowJo CLI, Python, FlowKit/FlowUtils, and staged spreadsheet/PDF generation. Use when a user wants to process FCS files in bulk, create candidate or final FlowJo WSP/WSPT workspaces, split samples into experimental groups or tissue-specific workspaces, handle compensation from single-stain controls or existing matrices, require user review before formal release, apply user-reviewed gating trees, export per-sample scatter plots/PDF/TIFF, Excel tables with absolute counts and percent-of-parent, QC reports, and simple publication-style summary figures.
---

# Flow Cytometry Batch Analysis

Use this skill to guide a semi-automated, auditable flow cytometry workflow. Treat FlowJo as the preferred source for editable workspaces and user-reviewed gates; use Python/FlowKit as orchestration, QC, fallback plotting, and table-generation support.

## Core Rule

Do not silently invent biological decisions. Confirm data grouping, compensation source, gate strategy, and whether gates were manually reviewed before producing final results.

## Two-Stage Release Gate

Enforce a hard separation between review and formal output:

1. **Candidate stage, before manual review**
   - Produce only an editable candidate WSP/WSPT, grouping and compensation audit, clearly labeled review PDFs/images, and a candidate QC workbook/table.
   - Mark every candidate artifact as non-final.
   - Do not create or publish `panel_results.xlsx`, paper figures, formal group summaries, or final statistics.
   - Stop and wait until the user explicitly confirms that the gates were reviewed in FlowJo and the reviewed WSP was saved.
2. **Formal stage, after explicit approval**
   - Locate the exact saved reviewed WSP, hash it, and validate sample membership, expected gate tree, and compensation matrix.
   - Use that reviewed WSP as the sole gate source for formal results; do not reuse pre-review gate coordinates.
   - Archive candidate plots and tables so they cannot be confused with formal outputs.
   - Only then generate or replace formal audit PDFs, `panel_results.xlsx`, paper figures, and summary plots.

If the reviewed WSP cannot be distinguished from the candidate file, or its sample/gate/matrix validation fails, stop instead of exporting formal results.

## Standard Workflow

1. **Set up environment**
   - Check FlowJo and FlowJo command-line availability.
   - Check Python and packages needed for fallback/QC: `flowkit`, `flowutils`, `numpy`, `pandas`, `scipy`, `matplotlib`, `openpyxl`.
   - If needed, run or adapt `scripts/environment_probe.py`.
   - Read `references/flowjo-setup-and-cli.md` when the user asks about installation, CLI, licensing, or publishing the skill with FlowJo.

2. **Inspect data structure**
   - Locate all `.fcs`, `.wsp`, `.wspt`, compensation files, and existing result folders.
   - Determine dates, panels, tissues, experimental groups, and compensation controls.
   - Propose how many workspaces are needed. Example: P3 with `A-S` and `A-L` should become separate spleen and lymph-node WSPs if requested, while sharing one matrix.
   - Stop for confirmation when file names are ambiguous or one file matches more than one group.

3. **Create or update WSP files**
   - Prefer existing user-created WSPs when available.
   - If creating WSPs, keep one panel/tissue analysis unit per WSP unless the user requests otherwise.
   - Add each FCS to exactly one experimental group or compensation group.
   - Preserve editable FlowJo workspaces; do not replace them with non-editable Python-only outputs.

4. **Resolve compensation**
   - If single-stain controls are complete, ask whether Codex should calculate compensation and apply it.
   - If controls are incomplete, ask for an existing matrix, a user-approved WSP matrix, or permission to use the FCS embedded matrix.
   - If calculating compensation, export matrix CSV/XML, before/after QC plots, control metrics, and a short difference report versus embedded or previous matrix.
   - Flag missing dyes explicitly. Example: if FVS has no single-stain and user only gates FVS-negative live cells, record that FVS spillover was intentionally ignored rather than estimated.

5. **Gate strategy**
   - Ask whether the WSP already contains user-reviewed gates.
   - If gates exist, use them as the primary template.
   - If gates do not exist, ask the user to gate one representative sample in FlowJo whenever possible.
   - If the user asks Codex to gate automatically, require a gate strategy image or written gate tree, create candidate gates, and clearly mark them as requiring manual review.
   - Name gates by actual marker combinations, such as `CD3+NK1.1+`, `CD4+CD8-`, or `CD44+CD62L-`; do not infer biological labels such as NKT/naive unless the user explicitly asks.

6. **Apply gates and export**
   - Only after explicit user approval and reviewed-WSP validation, apply the reviewed gates to all samples.
   - Export per-group scatter-plot PDFs or image folders containing all samples, not only representative plots.
   - Export Excel tables with at least sample, group, gate, parent gate, absolute event count, and `% of parent`.
   - Add requested metrics only when their denominator and parent gate are explicit.
   - Generate QC tables for low events, unusual positivity, gate-boundary crowding, compensation concerns, missing controls, and drift.
   - Generate simple publication-style summary figures showing all biological replicates; do not add statistical tests unless design and hypotheses are supplied.

## Output Contract

Create a run-specific results folder instead of overwriting old files. Prefer this structure:

- `candidate-archive/`: preserved non-final review PDFs, tables, QC, and approval notes after formal release
- `workspace/`: final editable `.wsp` or `.wspt`
- `compensation/`: matrix CSV/XML, QC plots/PDF, confirmation notes
- `pdf/audit/`: per-group PDFs, every sample and every requested gate plot
- `images/audit/`: TIFF/PNG alternatives when requested
- `pdf/paper/` or `figures/paper/`: representative plots and summary figures
- `tables/panel_results.xlsx`: long and wide tables, compensation controls, sample QC, run metadata
- `logs/`: commands, software versions, checksums, warnings

## Tell the User How Each Output Was Made

Be explicit:

- FlowJo-native WSP/WSPT and FlowJo-native layout PDFs require FlowJo/FlowJo CLI support and a configured Layout Editor batch template.
- Python/FlowKit-generated plots are useful for QC and batch output, but their colors, rendering, and density style may differ from FlowJo.
- If the user needs FlowJo-native PDFs, instruct them to set up Layout Editor iteration and Command Line Batch in FlowJo, then use CLI for batch export.
- If a WSP contains candidate gates created outside FlowJo, ask the user to open it in FlowJo and verify/edit before final analysis.

## References

- For detailed setup, FlowJo CLI use, and GitHub/package distribution: `references/flowjo-setup-and-cli.md`
- For the full step-by-step user interaction and analysis checklist: `references/panel-workflow.md`
- For reusable panel configuration fields: `references/panel-config-template.yaml`
