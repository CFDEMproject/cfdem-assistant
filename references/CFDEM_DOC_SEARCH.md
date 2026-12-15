# Searching the CFDEM Coupling Documentation

The CFDEM(R)/CFDEMcoupling documentation ([website](https://doc.aspherix-dem.com/coupling/), [index](https://doc.aspherix-dem.com/coupling/genindex.html)) is a static Sphinx + Read the Docs site, the same as the public Aspherix documentation — it's a sibling section of the same site (`coupling/` alongside `main/`, `solver/`, `gui/`, `calibration/`).
The search strategy below mirrors Aspherix Assistant's own `DOC_SEARCH.md` exactly; only the base path differs.

## With the documentation server

When the documentation server (`asx-docs`, see `INSTALLATION.md`) is available and matches this skill (`server_info` answers with an `api_version` `1.x`; otherwise see "When the server cannot be used" in `SKILL.md`), use its tools instead of the scripts; they read the same pages and say in every result which source was used.
In Claude Code the tools are named `mcp__asx-docs__<tool>` when the server is registered under that name.

| Task | Tool | Script it replaces |
|---|---|---|
| Which documentation is used, why a page cannot be read | `server_info` | the `# Using ...` line on stderr |
| Find a page by keyword | `search query="..." product="coupling"` | `scripts/doc_index.py <filter>` (the inventory has no keyword index; `search` matches words in the page text, title hits first) |
| List the pages of a product (the only argument is `product`; filter the list yourself) | `list_pages product="coupling"` | `scripts/doc_index.py` |
| Section ids of a page | `get_page product="coupling" page="cfdemSimulate" list_sections=true` | `scripts/fetch_section.py <url> --list` |
| One or more sections | `get_page product="coupling" page="cfdemSimulate" sections=["syntax"]` | `scripts/fetch_section.py <url> <id>` |
| A whole page | `get_page product="coupling" page="cfdemSimulate"` | `scripts/fetch_section.py` for every id |
| The AI notes | `get_ai_notes` | `scripts/ai_notes.py` |

The page name is the same as below (`cfdemSimulate`, `forceModel_DiFeliceDrag`, `List_forceModels`), `.html` optional; the website URL of a page works as well.
The text has code blocks in fences, formulas as their LaTeX source and table cells separated by `|`.

Which documentation is read: the documentation the server was shipped with (the installed one), else the documentation of the installed Aspherix.
If that is missing or lacks the page, the server falls back to the website and says so in a `notice`; on `get_page` and `get_ai_notes` pass `source="local"` to forbid that, or `source="online"` for the website only (`search` and `list_pages` read the local documentation only).
The server started with `--docs <path>` reads only that directory; a source named by the user or in the project's `CLAUDE.md` counts as explicit, so ask the user to register the server that way (`INSTALLATION.md`).
A page the licence withholds is a placeholder page (the `not-found` section), not an error; a page that is in no source is an error starting with `PAGE_NOT_FOUND`.
`DOCS_SOURCE_UNRESOLVED` (no local documentation and no fallback): follow "When the server cannot be used" in `SKILL.md`. If the user has to decide, ask whether to use the **online docs**, pointing out that they show the latest release (leave that option out when the user wants the installed documentation only), or to register the server with a local documentation directory.

The sections "Finding the right page" and "Page structure" below apply unchanged; the fetch strategies below are for the case without the server, or when it does not match (`SKILL.md`).

## Which documentation to read (scripts)

By default the scripts read the documentation of the **installed Aspherix**: `<install>/documentation/<product>/`, found relative to the `aspherix` binary on `PATH`; if there is no `aspherix` on `PATH`, the binary named by `$CFDEM_ASX_EXEC` (set by the CFDEM environment, see the notes of `environmentVars`) is used instead. It matches the installed version; the website always shows the latest release.
`scripts/doc_index.py` and `scripts/fetch_section.py` say which source they use on stderr (`# Using ...`); mention it to the user when it matters.
`fetch_section.py` takes the website URL (or `<product>/<page>.html`) and maps it to the source in use.

An explicit choice overrides that default: `--docs online` (the website) or `--docs <path>` (a local documentation directory containing `<product>/`, e.g. a developer build) on either script, or the same value in `$ASPHERIX_DOC_BASE` for a persistent choice (not set by the installer).
A source named by the user or in the project's `CLAUDE.md` counts as explicit: pass it with `--docs` on every call (shell state doesn't persist between calls).

If there is no explicit choice and no `aspherix` binary (neither on `PATH` nor via `$CFDEM_ASX_EXEC`, or no documentation next to it), the scripts print `DOCS_SOURCE_UNRESOLVED` and exit with code 3, without guessing. They can't prompt, so **ask the user** (e.g. with `AskUserQuestion`) whether to use
- the **online docs**, pointing out that they show the latest release, so the version, or features enabled by the licence, may differ from the user's Aspherix; or
- a **local documentation directory** (relevant for developers),

then re-run with `--docs`. Remember the answer for the rest of the conversation.
With online docs, tell the user when it matters, and check version-sensitive details against `aspherix -h`, the actual error message or the example cases.
A fetch tool (WebFetch etc.) only reaches the website, so for version-exact answers skip "Strategy 1" below and use the scripts.
A page missing from the installed docs is reported as not found: it may be newer than the install, or not enabled by the licence. The scripts don't fall back to the website on their own.

## Finding the right page

Pages are named after the entity they document: `https://doc.aspherix-dem.com/coupling/<entityName>.html`.
Solvers are named directly (`cfdemSolverPiso.html`, `cfdemSolverPimple.html`), sub-models are prefixed by their model family (`forceModel_DiFeliceDrag.html`, `voidFractionModel_IBVoidFraction.html`, `IOModel_basicIO.html`).
A `List_<modelFamily>.html` page (e.g. `List_forceModels.html`) enumerates every model in that family — use it to discover what exists before guessing a name.
If you already know the entity name, construct this URL directly instead of searching first.

## Using the object inventory

If the exact entity name isn't known, use `objects.inv` — the site's Sphinx object inventory — as the authoritative index of every documented page, rather than crawling `genindex.html` or pulling whole pages into a scratch file to find the right one.
It's a zlib-compressed binary file, not HTML, so a URL-fetching tool that expects renderable content (e.g. Claude Code's WebFetch) can't parse it directly; use `scripts/doc_index.py` (in this skill's own repo) to read and decompress it instead of reaching for inline `curl`/`python3 -c`:

```
scripts/doc_index.py                # full inventory
scripts/doc_index.py forceModel     # only entries whose name/displayname contains "forceModel"
```

Each line is `name domain:role priority uri displayname`.
`std:doc` entries are full pages (`uri` is the page's `.html` filename); `std:confval`/`std:envvar` entries are settings/environment-variable anchors within a page, not standalone pages.

**Per-model keywords are not in `objects.inv`**, so `doc_index.py <keyword>` finds nothing for them: find the model page, then read its keyword section (`fetch_section.py <url> --list` shows the section ids of the docs in use).

## Page structure

Model/command/solver pages follow a consistent Sphinx layout, so name the section you need instead of asking for the whole page.
All real content lives inside `<section id="...">` blocks; everything outside them (sidebar nav, footer, prev/next links) is boilerplate and can be ignored.
The recurring sections, in order, are: the title section (entity name), `#syntax` (dictionary keys/arguments — absent on some solver pages, which go straight to `#description`), `#examples`, `#description` (semantics), `#literature` (citation for the underlying method, common on force/void-fraction models), `#restrictions`, `#related-commands`.
For a syntax/keys question, ask for `Syntax`; for "how does this model work" questions, ask for `Description` (and `Literature` if you need the source); for a working snippet, ask for `Examples`.

## Fetching a page

Once you've resolved the exact page and section name (above), escalate through these three strategies in order — stop at the first one that gives you a complete, accurate answer.

A page listed in `List_<family>.html` or `objects.inv` that "404s" is not a dead link — it means that entity is withheld from this licence/distribution (some models and solvers are gated).
This is a *soft* 404: the request returns HTTP 200, with a page body reading "*The page you requested cannot be found. Most likely this is because the particular feature is not enabled by your license.*" — checking the HTTP status code alone won't catch it; `scripts/fetch_section.py <url> --list` on such a page returns a single `not-found` section id, which is the reliable way to detect it.
Don't spend a fetch-strategy escalation trying to recover a page that 404s this way; note the gap and, if the model is actually needed, fall back to the CFDEMcoupling source tree (`src/lagrangian/cfdemParticle/subModels/<family>/`) instead.

### Strategy 1: a fetch tool, with a verbatim-constrained prompt

Most coding-agent harnesses (Claude Code's WebFetch, Gemini CLI's web_fetch, etc.) fetch a URL through a small model that only sees the URL and the prompt you give it — it can't browse or search the site itself, starts with no context on CFDEM coupling or this skill, and, being small, tends to summarize or paraphrase dense reference content (a `couplingProperties`-style settings list, a `List_<family>.html` model enumeration) rather than reproducing it exactly.
Counter that directly in the prompt:

- Name exactly what to extract (e.g. "the settings under `Model and parameter settings` on the `couplingProperties` page"), not an open-ended "summarize this page".
- Tell it not to paraphrase: *"reproduce the exact key names, types, and defaults verbatim — do not summarize, paraphrase, or omit any entry."*
- For tabular/enumerated content, ask for a markdown table with named columns rather than prose — a table forces per-row enumeration instead of compression.

If the result still looks incomplete (a setting you expected is missing, or you got prose where you asked for a table), retry the same URL with an even narrower prompt scoped to a single key before moving to Strategy 2 — most such tools cache by URL for a short window, so repeat asks against the same page are cheap.

### Strategy 2: a subagent runs `scripts/fetch_section.py`

When Strategy 1 is unavailable, or still isn't reliable enough for content where exact fidelity matters, and the harness supports spawning a subagent for a tool call (e.g. Claude Code's `Agent` tool), delegate the fetch to one rather than running it yourself.
The subagent runs:

```
scripts/fetch_section.py <url> <section-id>
```

and returns only the extracted text. `scripts/fetch_section.py <url> --list` prints every section id on a page first, if you're not sure of the exact id (see "Page structure" above for how ids map to the recurring section names).
This is a plain HTML→text extraction with no model involved anywhere in the fetch — the precision backstop when Strategy 1's summarization isn't good enough.
Running it in a subagent, rather than inline, keeps the raw HTML and script output out of your own context window; only the clean extracted text comes back.

### Strategy 3: run `scripts/fetch_section.py` yourself

If the harness has no way to spawn a subagent at all, run the same script directly instead — same command, same output as Strategy 2, just accepting that the output lands in your own context since there's no alternative.
