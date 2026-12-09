---
title: Overhaul: modernize, review, document and release
type: feature
priority: High
size: L
---

Review and clean up the Obsidian EmulationStation theme, document it properly, add a license, and tag the next release. Repo: https://github.com/lioneil/obsidian-es-theme-retropie

### Need / Pain / Gain

The theme was last updated in May 2024 (v1.1.1). Nothing checks that its XML is valid or that every referenced asset exists, and the repo has no LICENSE file, so nobody can tell under what terms they may use or fork it. The README is the only documentation.

### Business Value

A theme that RetroPie users can install with confidence: validated files, clear install steps, screenshots per system, and a license.

### User Story

As a RetroPie user, I want a documented, validated release of Obsidian with clear install instructions, so that I can install it and know which systems it covers.

### Acceptance Criteria

1. [ ] **Given** the repo, **when** CI runs the XML and asset path checks, **then** both pass.
2. [ ] Every theme file is reviewed for duplicated blocks, unused assets, oversized images and inconsistent naming. The findings and what changed are written up under `docs/reviews/`.
3. [ ] Unused assets are removed and oversized images are compressed without visible quality loss. The repo size before and after is recorded in the review.
4. [ ] The README covers installation (manual copy and `git clone` into `/etc/emulationstation/themes`), the list of supported systems, screenshots, and credits for third party art and fonts.
5. [ ] A `LICENSE` file exists, chosen with the licenses of the bundled art and fonts in mind.
6. [ ] `v1.2.0` is tagged with a GitHub release whose zip installs and renders on a RetroPie device.
### Out of Scope

- A redesign of the theme's look.
- Support for frontends other than RetroPie EmulationStation.

### Additional Information

- Upkeep: `MAINTENANCE.md`, `.github/dependabot.yml`, `.github/workflows/ci.yml` and the path check script were added on branch `chore/maintenance-routine`.
- Open questions: Whether to support ES-DE as well (assumed no). Which license fits the bundled third party art.
