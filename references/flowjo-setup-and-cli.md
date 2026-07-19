# FlowJo Setup, CLI, and Distribution

## FlowJo requirements

- Install a licensed FlowJo version that includes command-line support. For FlowJo 10, the CLI executable is often named similar to `FlowJo_v10.x.x_CL.exe`.
- Confirm that the GUI version opens the user's WSP normally before relying on CLI batch export.
- Record exact FlowJo GUI and CLI versions in run metadata.

## Python requirements

Use Python 3.10+ when possible. Common packages:

```text
flowkit
flowutils
numpy
pandas
scipy
matplotlib
openpyxl
scikit-learn
reportlab
pypdf
```

Prefer a project-local virtual environment so package versions are reproducible.

## FlowJo CLI role

Use FlowJo CLI for FlowJo-native batch operations when the workspace/template is already configured:

- apply WSPT/WSP templates
- run sample quality checks
- export tables
- batch-export configured layouts
- save updated WSP files

Do not claim an output is FlowJo-native unless FlowJo actually produced it. If Python/FlowKit produced the plots, state that directly.

## Layout Editor batch setup

For FlowJo-native PDFs, the user usually must prepare a layout template:

1. Open the reviewed WSP in FlowJo.
2. Open Layout Editor.
3. Place all required plots for one sample in the required order.
4. Set iteration by sample or group/sample depending on the FlowJo UI.
5. Choose PDF as output.
6. Enable Command Line Batch if available.
7. Save the WSP or WSPT.

After this, use FlowJo CLI only as the batch runner.

## Publishing this skill with FlowJo

Do not commit a commercial FlowJo installer directly into a public GitHub repository unless the license explicitly allows redistribution. Safer options:

- Commit only the Codex skill, scripts, templates, and documentation.
- In GitHub Releases, attach only files you have legal permission to redistribute.
- Provide a `FLOWJO_DOWNLOAD.md` or release note that links users to the official FlowJo download page and tells them where to place the installer locally.
- For private lab use, use a private GitHub repository, institutional file server, OneDrive/SharePoint, or NAS folder with access control.
- Store large installers outside Git when possible; use GitHub Releases, Git LFS, or an internal package share.

Always separate "automation skill" from "licensed FlowJo software".
