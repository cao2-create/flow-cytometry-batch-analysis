# Panel Workflow Checklist

## 1. Intake

Collect:

- root data folder
- dates and panel names
- expected sample groups
- tissue/source naming rules such as `S = spleen`, `L = lymph node`
- compensation control names and dyes
- existing WSP/WSPT paths
- required plots, gate tree, and output metrics

If unclear, inspect filenames first and propose a grouping map before modifying files.

## 2. Grouping rules

Create a manifest with one row per FCS:

- file path
- short name
- panel
- tissue
- experimental group
- role: `sample`, `compensation`, `unstained`, `exclude`
- target WSP

Rules:

- Each file must enter exactly one role.
- Sample groups can use prefixes like `A-S`, `B-S`, `A-L`.
- Controls such as `FITC`, `PE`, `APC`, `PE-CY7`, `APC-CY7`, `CY5.5`, `unstained`, or `Blank` can enter the compensation group.
- Alias rules are allowed for special panels, such as mapping `1640-A-S` and `OVA-A-S` into `A-S`.
- Stop before analysis if there are orphan files, duplicate assignments, or ambiguous names.

## 3. Compensation decision

Ask:

1. Are all single-stain controls present for the panel?
2. Should Codex calculate a new matrix, use the FCS embedded matrix, or use a matrix from an existing WSP?
3. Does any channel intentionally lack compensation, such as FVS when only used for live/dead exclusion?

If calculating:

- identify positive and negative populations per control
- compute spillover matrix
- compare against embedded or previous matrix
- export CSV/XML and QC plots
- require user confirmation before locking the matrix

If not calculating:

- copy or reference the approved matrix
- record matrix source in metadata

## 4. Gates

Preferred order:

1. Use user-reviewed gates from an existing WSP.
2. Ask user to gate one representative sample in FlowJo, then use it as the template.
3. If user requests automatic gating, create candidate gates from the supplied strategy and staining distribution.

For automatic gating:

- gate conservatively
- use controls/FMO/unstained where available
- flag weak or continuous marker distributions
- output review plots before final batch export
- require manual FlowJo review before final publication outputs

Never present candidate gates as final without review.

### Mandatory review checkpoint

Before the user saves an audited WSP, candidate-stage output is limited to:

- editable candidate WSP/WSPT
- grouping and compensation audit
- clearly labeled review-only plots
- candidate QC table/workbook

Do not generate or publish `panel_results.xlsx`, formal audit PDFs, paper figures, group summaries, or statistics at this stage. Pause until the user explicitly confirms that the reviewed WSP was saved.

After confirmation:

1. Locate and hash the exact reviewed WSP.
2. Validate sample membership, expected gates, and the locked compensation matrix.
3. Use the reviewed WSP as the sole formal gate source.
4. Move candidate plots/tables into `candidate-archive/`.
5. Generate the formal PDF, Excel, and publication-figure outputs.

If validation fails or the reviewed file is ambiguous, stop and request correction rather than exporting results.

## 5. Batch application

Only after the mandatory review checkpoint and reviewed-WSP validation:

- apply the same gate tree to all formal samples in the analysis unit
- keep compensation controls out of biological gate summaries unless requested
- preserve a final editable WSP
- check that all samples have identical expected gates
- verify child gate counts do not exceed parent counts
- verify quadrant children sum to the parent within tolerance

## 6. Exports

All outputs in this section are formal-stage outputs and must not be generated before the mandatory review checkpoint.

Audit plots:

- one PDF per group, or one folder per group for TIFF/PNG
- include every sample, not only representative plots
- include all plots in gate order
- include gate names, counts, and `% of parent` when possible

Excel:

- `Results_Long`: one row per sample by gate
- `Results_Wide`: one row per sample, metrics as columns
- `Compensation_Controls`
- `Sample_QC`
- `Run_Metadata`

Publication figures:

- select representative samples by objective rule, usually closest to group median of key metrics
- include all biological replicate points in summary plots
- do not add significance tests without experimental design and statistical plan

## 7. Final communication

Tell the user:

- which WSP is editable in FlowJo
- which outputs are FlowJo-native and which are Python/FlowKit-generated
- what compensation source was used
- what gates were user-reviewed versus automatically generated
- which samples require manual review
- where the result folder is
