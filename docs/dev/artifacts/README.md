# artifacts — local image attachments for work items

Images referenced from ticket bodies, one folder per item code:
`DEV-<code>/<NN>-<slug>.<ext>` (e.g. `DEV-0042/01-broken-layout.png`).
Tickets embed them relatively — `![alt](../artifacts/DEV-<code>/<file>)` — which
resolves from every column folder and in the docs viewer.

**This directory is gitignored** (see `.gitignore` here) — binaries stay local,
only the references in ticket bodies are committed.
