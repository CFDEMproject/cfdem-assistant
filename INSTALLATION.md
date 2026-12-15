# Installation

This skill follows the [Agent Skills](https://agentskills.io) open standard: the same `SKILL.md` file is read natively by Claude Code, Cursor, Gemini CLI, and Google Antigravity, each scanning its own skills directory.
Pick the destination path(s) below for whichever tool(s) you use — the skill's content is identical everywhere, only the install location differs.

For every tool, the same three install methods apply, just with a different destination path:

- Plain clone, globally for all projects (personal/global path below).
- Project-local clone, inside a specific repo (project path below).
- As a git submodule, if the host project wants version pinning and to track updates via `git submodule update` (same project path, via `git submodule add` instead of `git clone`).

## Claude Code

Project:

```
git clone https://github.com/CFDEMproject/cfdem-assistant .claude/skills/cfdem-assistant
```

Personal (all projects):

```
git clone https://github.com/CFDEMproject/cfdem-assistant ~/.claude/skills/cfdem-assistant
```

Claude Code auto-discovers `SKILL.md` from either location — no further configuration needed.

## Cursor

Project:

```
git clone https://github.com/CFDEMproject/cfdem-assistant .agents/skills/cfdem-assistant
```

Personal (all projects):

```
git clone https://github.com/CFDEMproject/cfdem-assistant ~/.agents/skills/cfdem-assistant
```

Cursor also reads `.claude/skills/` directly, so a Claude Code install (above) is picked up by Cursor automatically — no separate install needed if you've already installed it for Claude Code in the same project.

## Gemini CLI

Project:

```
git clone https://github.com/CFDEMproject/cfdem-assistant .agents/skills/cfdem-assistant
```

Personal (all projects):

```
git clone https://github.com/CFDEMproject/cfdem-assistant ~/.agents/skills/cfdem-assistant
```

Gemini CLI also accepts `.gemini/skills/cfdem-assistant` (project) or `~/.gemini/skills/cfdem-assistant` (personal) instead, but `.agents/skills/` takes precedence if both are present.

## Google Antigravity

Project:

```
git clone https://github.com/CFDEMproject/cfdem-assistant .agents/skills/cfdem-assistant
```

Personal (all projects):

```
git clone https://github.com/CFDEMproject/cfdem-assistant ~/.gemini/config/skills/cfdem-assistant
```

Antigravity's personal/global path is the one outlier here — it doesn't match Cursor's or Gemini CLI's `~/.agents/skills/`.

## Other Agent Skills-compatible tools

Any other tool implementing the same open standard (e.g. Codex CLI, GitHub Copilot) can be pointed at this repo the same way — check that tool's own documentation for its skills directory, then clone or submodule this repo into it.

## Documentation server (optional, preferred)

The skill reads the documentation and the CFDEM notes through the documentation server (`asx-docs`) when it is registered, and through its scripts when it is not.
The server is shipped inside the documentation archive of the Aspherix installation and lands at `<install>/documentation/mcp/docs_mcp` when the solver unpacks the documentation (`aspherix -reinstall`).
It needs only Python 3.7 or newer.
Register it once per tool; for Claude Code:

```
claude mcp add asx-docs -- python3 <install>/documentation/mcp/docs_mcp
```

It finds the documentation next to itself, so no further settings are needed.
To read another documentation directory (for example a developer build with `<product>/` below it), add `--docs <dir>` after the path; the server then reads only that directory.
To forbid the fallback to the website, add `--no-online`.
Start a new session after registering; the skill's tools appear as `mcp__asx-docs__<tool>`.
The server and the documentation are updated together with the installation, the skill separately. The skill uses the server when its tools are available; with none, or with a server that does not know a tool or argument the skill uses, it reads the installed documentation directly with its scripts.

## Using alongside Aspherix Assistant

For a coupled CFD-DEM case, install both this skill and [Aspherix Assistant](https://github.com/CFDEMproject/aspherix-assistant) the same way, side by side (e.g. `.claude/skills/cfdem-assistant` and `.claude/skills/aspherix-assistant`) — each tool's skill discovery picks up both automatically, no extra configuration needed to use them together.
