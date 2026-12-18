# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

This file provides guidance to Claude Code when working *on* this repository — i.e. when developing, extending, or maintaining the CFDEM Assistant skill itself.
It is not part of the skill's own content and is never loaded by a harness using the skill: an agent running CFDEM Assistant to build a case only sees `SKILL.md` and `references/`, never this file.
If you're looking for the skill's actual instructions/content, start at `SKILL.md` instead.

## What this repository is

This repo defines a Claude Code **skill** named "CFDEM Assistant" — it is not an application with source code, build steps, or tests.
It helps with the setup of OpenFOAM-based CFDEM(R) solvers: simulations that couple OpenFOAM CFD with the Aspherix(R) DEM solver.

The skill targets **OpenFOAM 10** exclusively — not a preference, but the only OpenFOAM version the current CFDEM coupling is compatible with.
Any OpenFOAM guidance added here (rules, commands, links) must be OpenFOAM-10-specific; don't generalize across OpenFOAM versions.

This skill is a companion to the sibling **[Aspherix Assistant](https://github.com/CFDEMproject/aspherix-assistant)** skill.
Aspherix Assistant covers the DEM side of a coupled case (the `.asx` input script); this skill covers the CFD side and the coupling layer (the OpenFOAM case, the coupling dictionaries, and how the two solvers are wired together).
Keep that division of responsibility — don't duplicate DEM-side rules here; link to Aspherix Assistant's content instead of forking it.

- `SKILL.md` — the skill definition (frontmatter + instructions loaded when the skill is invoked).
- `references/OPENFOAM.md` — links to *official* OpenFOAM documentation, used to verify specifics rather than to teach OpenFOAM from scratch.
  Deliberately thin: see "OpenFOAM content stays thin" below.
- `references/commands/<name>.md` — per-command guidance for **OpenFOAM** utilities (`checkMesh`, `foamDictionary`, …), one file per command worth documenting beyond the public docs.
- The documentation server (`asx-docs`, developed in the AspherixCFDEM repository under `documentation/mcp/`) is how the skill reads the documentation and the notes when it is registered; `SKILL.md` and `references/CFDEM_DOC_SEARCH.md` name its tools and map them to the scripts.
  The scripts stay as the fallback for installs without the server or with a server that does not know a tool or argument the skill uses (the skill does not check the server's API version); do not remove them before the server ships with a release.
- `scripts/ai_notes.py` — reads the CFDEM notes (hidden `AI-NOTE` HTML comments in the reference pages) from the installed documentation.

## CFDEM-tied content does not live here

Anything tied to the CFDEMcoupling code (rules, environment, solvers, dictionaries, model families, `cfdemSimulate`/`cfdemCloneCase`, coupling-specific strategies) lives in the CFDEMcoupling repository as `.. ai-note::` blocks in the reference pages (`documentation/coupling/src/`) and is read from the installed documentation by `scripts/ai_notes.py`.
Do not add such content here: it would go stale when the code changes.
Change it in the CFDEMcoupling repository, in the same PR as the code change.
Only content independent of the CFDEM version belongs in this repo.

- `references/strategies/STRATEGIES.md` — short, self-contained problem-solving strategies.
  A strategy that needs its own examples or multi-step walkthrough gets its own `references/strategies/<name>.md` file, linked from `STRATEGIES.md`.

## OpenFOAM content stays thin

OpenFOAM's dictionaries, solvers, and boundary conditions are common enough that model training data already covers them reliably.
Do not build a general-purpose OpenFOAM reference in this repo (dictionary dumps, BC catalogues, solver-selection tables) — that duplicates what models already know and rots as OpenFOAM versions change.
`references/OPENFOAM.md` should stay a short list of links to authoritative docs, used to verify a specific detail, not a teaching document.

This is about *content* — dictionary keys, BC types, solver selection tables — not about *utility* usage.
Per-utility CLI guidance (`foamDictionary`, `checkMesh`, `foamListTimes`, `postProcess`, `foamLog`, …) belongs in `references/commands/<name>.md`, the same as Aspherix Assistant documents its own commands: these are operational recipes for using a specific tool well (which flags, when, what the output means, what's destructive), not a re-teaching of OpenFOAM concepts.

Two existing public skills were pulled down and inspected while scoping this repo (not vendored here — for reference only).
`hpc-openfoam` from [SciMate-AI/HPC-Skills](https://github.com/SciMate-AI/HPC-Skills) uses a progressive-disclosure structure similar to this repo's.
`openfoam-cfd` from [Soljourner/claude-engineering-skills](https://github.com/Soljourner/claude-engineering-skills) inlines a large monolithic dictionary/BC reference into one `SKILL.md`.
Neither addresses CFDEM/DEM particle coupling — that's the actual gap this skill fills.
Don't imitate the monolithic-dictionary-dump style; follow the progressive-disclosure style instead (see "Working in this repo" below).

## CFDEM coupling documentation is public

CFDEMcoupling's own documentation is public at `https://doc.aspherix-dem.com/coupling/` — a sibling section of the same Sphinx + Read the Docs site as the public Aspherix documentation (`main/`, `solver/`, `gui/`, `calibration/`, `coupling/`).
`references/CFDEM_DOC_SEARCH.md` documents how to search and fetch it, written the same way as Aspherix Assistant's own `DOC_SEARCH.md` (name-based page lookup, `objects.inv` as the index, section-scoped reads) since it's the same site structure.
Do not fabricate CFDEM-specific syntax or defaults from general CFD knowledge; verify against these docs instead.

## Commit messages

Every commit made by an AI agent must end with a `Co-Authored-By:` trailer naming the specific model that wrote it (e.g. `Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>`), not a generic tool name.
This repo relies on that trailer to audit which model authored which change, so use the exact model name/version, and never omit or genericize it.

## Markdown formatting

Do not hard-wrap prose lines in this repo's markdown files.
Use one sentence per line instead: each sentence gets its own line, with no manual mid-sentence line breaks.
Let the rendering editor/viewer soft-wrap sentences that exceed the display width.
This applies to prose paragraphs only — code blocks, tables, and lists are unaffected.
This matches the convention already used in the sibling Aspherix Assistant repo.

## Working in this repo

- Rules and other CFDEM-tied guidance go into the CFDEMcoupling repository's `ai-note` blocks, not here.
- When adding guidance specific to one command, put it in its own `references/commands/<name>.md` file and link it from `SKILL.md`, rather than growing `SKILL.md` itself.
- When adding a problem-solving strategy: a short one goes directly in `references/strategies/STRATEGIES.md`; a strategy that needs its own examples or walkthrough gets its own `references/strategies/<name>.md` file, linked from `STRATEGIES.md`.
- When a rule or piece of guidance belongs to the DEM side of a coupled case, point to Aspherix Assistant instead of writing it here.
