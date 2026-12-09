# DEVELOPMENT — work tracker

> **This file is GENERATED.** Don't edit it by hand. The source of truth is **one
> Markdown file per work item** under [`dev/`](./dev/), where the item's **column
> folder is its status**. Regenerate this index with `tracker build`. Edit this
> preamble in [`dev/_index_header.md`](./dev/_index_header.md) and per-column notes
> in `dev/_<column>_note.md`.

The single work tracker for this project. Rich design detail for each item lives in
its spec/plan (see [specs/](./specs/) and [plan/](./plan/), filenames
`DEV-<code>-<slug>.md`) and in git history; the tables below are the glanceable
scoreboard.

**How it works**

- Each work item is a file `dev/<column>/DEV-<code>-<slug>.md` with `key: value`
  frontmatter (`title`/`priority`/`size`/optional `type`/`order`) and a body holding
  its rich detail. Its **status is the folder it lives in**; its **code** is the
  filename's `DEV-####` prefix (`DEV-0042`, numbered in order by `tracker new`;
  older items keep their `DEV-YYYYMMDD-HHMMSS` codes, which stay valid), a stable
  handle that never changes as the file moves between columns.
- **Add an item:** `tracker new "Title" [--type feature|bug] [--brief "sentence"] [--column …] [--priority …] [--size …]` — `--brief` writes the sentence as the whole body (state what done looks like in the prose); bare `--brief` scaffolds a minimal hint + `**Done when:**` line instead of the full sections.
- **Move an item:** `tracker move <code> <column>` (a `git mv`).
- **Find an item:** `tracker find <code>` prints its `<column>	<path>` — resolve a stable code back to the file to open.
- **Columns:** Backlog (captured) · Todo (prioritized, next up) · In Progress (implementation + AI verification) · Review (awaiting human Browser/Manual Review) · Done · Archived (parked / won't-do). Done and Archived are pruned manually.

**Status** renders as an entity: &#9744; open · &#9745; done · &#9746; archived.
**Priority** is High / Medium / Low. **Size** is XS / S / M / L (or `~` when unsized).
**Link, don't quote, paths** — reference every spec/plan/source file as a relative
Markdown link from the item file (`../../specs/<code>-<slug>.md`) so the item body
stays navigable in the docs viewer.

---

## Backlog

_None._

---

## Todo

| Code | Status | Item | Priority | Size |
|---|---|---|---|---|
| DEV-0001 | &#9744; | Overhaul: modernize, review, document and release | High | L |

---

## In Progress

_None._

---

## Review

_None._

---

## Done

_Recently completed. Pruned manually._

---

## Archived

_Long-term parked / abandoned. Pruned manually._
