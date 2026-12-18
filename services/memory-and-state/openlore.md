# OpenLore

> **"OpenLore is a minimal, customisable, agent-native knowledge repository that keeps your context current and inspectable."**

| | |
|---|---|
| **Website** | https://openlore.sh |
| **Docs** | https://openlore.sh/docs/ |
| **GitHub** | https://github.com/aakarim/OpenLore |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/aakarim/OpenLore?style=social)](https://github.com/aakarim/OpenLore) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Apache-2.0 |
| **Latest-month signal** | Checked 2026-12-18: [openlore.sh](https://openlore.sh), [openlore.sh/docs/](https://openlore.sh/docs/), and [openlore.sh/llms.txt](https://openlore.sh/llms.txt) return HTTP 200. [aakarim/OpenLore](https://github.com/aakarim/OpenLore) is Apache-2.0, 2,025 stars, pushed 2026-12-15, latest release `v0.8.0` (2026-10-30). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://openlore.sh

---

## Official Repo

https://github.com/aakarim/OpenLore

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / SSH / MCP ⚠️ — an operator starts an OpenLore server on a directory of Markdown (`openlore ./docs`) or runs the interactive setup guide (`ssh openlore.sh teach | claude`) and configures SSH keys or MCP URLs.

**Quickest verified path:**

```bash
brew install --cask aakarim/tap/lore
lore init my-knowledge && cd my-knowledge
openlore ./docs
```

Then connect an agent via MCP (`claude mcp add --transport http openlore http://localhost:8080/mcp`) or SSH (`ssh -p 2222 localhost "grep -r 'retry' /"`), or let an agent walk setup interactively: `ssh openlore.sh teach | claude`.

---

## Agent Skills

**Status:** ✅ Available via any running OpenLore server (`ssh -p 2222 <address> openlore-skill`)

OpenLore servers directly serve a portable Agent Skills document and an `AGENTS.md` snippet (`ssh -p 2222 <address> agents`), and can validate and host shared Agent Skills and Open Knowledge Format (OKF) bundles for a team.

---

## MCP

**Status:** ✅ Available (built-in Streamable HTTP on port `8080` alongside SSH and web view)

| Detail | Value |
|---|---|
| **Endpoint** | `http://localhost:8080/mcp` (or hosted instance `/mcp`) |
| **Transport** | Streamable HTTP (plus desktop MCP extension bundle packaging) |
| **Compatible Clients** | Claude Code (`claude mcp add --transport http openlore http://localhost:8080/mcp`), Codex (`codex mcp add openlore --url http://localhost:8080/mcp`), Cursor, Claude Desktop |

---

## What It Does

OpenLore is a single Go binary that serves a folder of ordinary Markdown (and team artifacts) as a governed virtual filesystem over SSH (`2222`), SFTP/SSHFS, HTTP MCP (`8080`), and a web view — with zero vector database, ingestion pipeline, or client SDK required.

Agents across different repositories and harnesses (Claude Code, Codex, Cursor, CI jobs) read and search shared context using standard POSIX-style commands (`cat`, `grep`, `find`, `tree`) inside a safe, in-memory Go shell interpreter with no OS shell escape or ambient network access. Operators define per-identity `ro`, `publish` (append/inbox), and `rw` grants, path aliases, and validation middleware so agents can share up-to-date docs, skills, and session learnings safely.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | `llms.txt`: *"OpenLore is a minimal, customisable, agent-native knowledge repository that keeps your context current and inspectable."* README: *"Give every AI agent on your team the same up-to-date knowledge."* ([llms.txt](https://openlore.sh/llms.txt), [GitHub](https://github.com/aakarim/OpenLore)) |
| **Agent-specific primitive** | Virtual filesystem served simultaneously over SSH (in-memory Go shell with no OS escape) and MCP; identity-scoped `ro`/`publish`/`rw` docset mounts; server-hosted `openlore-skill` and `agents` onboarding commands; `lore meta` NDJSON frontmatter queries; and write-path validation for OKF / Agent Skills |
| **Autonomy-compatible control plane** | Once connected via SSH key or MCP, agents autonomously list, `grep`, read, and (where granted `publish`/`rw`) atomically write notes back without per-read human interaction |
| **M2M integration surface** | SSH (`cat`, `grep`, `find`, `tree`, `lore meta`), SFTP/SSHFS, Streamable HTTP MCP (`/mcp`), `ssh openlore.sh teach`, `llms.txt`, and Go embedding (`github.com/aakarim/go-openlore`) |
| **Identity / delegation** | SSH keys and roles bind each agent or CI identity to scoped docset views (`ro`, `publish`, `rw`) and private home directories; atomic conflict-aware writes and access analytics |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Sandboxed virtual SSH shell** | In-memory Go interpreter supporting `cat`, `grep`, `find`, `tree` with zero OS shell escape or ambient network access |
| **Scoped docset grants (`ro` / `publish` / `rw`)** | Per-identity filesystem views with inbox-style `publish` access that prevents overwriting existing maintainer docs |
| **Unified SSH + MCP + Web surface** | One binary serves the same Markdown tree over port `2222` (SSH/SFTP) and port `8080` (HTTP MCP + web) |
| **Server-served onboarding** | `openlore-skill` and `agents` commands print version-matched Agent Skills and `AGENTS.md` instructions |
| **Frontmatter & OKF validation** | `lore meta` emits NDJSON metadata for `jq` filtering and validates Open Knowledge Format / Agent Skills on write |

---

## Autonomy Model

```
Team points OpenLore binary at ./docs (local or hosted, e.g. Render/Fly)
    ↓
Operator assigns SSH keys / roles (`ro`, `publish`, or `rw` per docset)
    ↓
Agent connects via MCP (`/mcp`) or SSH (`ssh -p 2222 <host>`) and runs `openlore-skill`
    ↓
Agent reads shared context with `grep` / `cat` and writes findings atomically to permitted inboxes
    ↓
Every connected agent immediately sees the updated knowledge on its next read
```

---

## Identity and Delegation Model

- **Per-identity SSH keys and roles**: Each coding agent, teammate, or CI job authenticates with its own identity and sees only its authorized docsets and private home directory.
- **Scoped write isolation**: `ro` (read-only), `publish` (append/submit into governed inboxes without overwriting canonical docs), and `rw` (full atomic conflict-aware writes) prevent accidental corruption.
- **No host shell escape**: The SSH endpoint runs an in-memory Go command interpreter rather than a real OS shell.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| SSH / SFTP / SSHFS | Port `2222` (`openlore.sh` port `22`): `cat`, `grep`, `find`, `tree`, `openlore-skill`, `agents` |
| MCP | Streamable HTTP at `http://localhost:8080/mcp` (and desktop MCP bundle) |
| CLI & Go Library | `lore` / `openlore` binary, `lore meta` NDJSON output, `github.com/aakarim/go-openlore` |
| Discovery | `https://openlore.sh/llms.txt` and `ssh openlore.sh teach` |

---

## Human-in-the-Loop Support

Humans keep knowledge in plain Markdown files, browse or edit via the web view or SSHFS/VS Code, control who can `ro`/`publish`/`rw` which docsets, and review `publish`-inbox submissions before promoting them into canonical docs.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Confluence / Notion** | Built for human browser editing; requires API wrappers/sync jobs and lacks native SSH `grep`/`cat` access, atomic inbox `publish` grants, and zero-pipeline Markdown fidelity |
| **Plain Git repo** | Requires cloning/pulling per workspace; lacks live per-identity `ro`/`publish` visibility views, conflict-aware inbox publishing, and built-in MCP + virtual SSH access |
| **Raw Vector RAG DB** | Chunks and embeds text opportunistically instead of letting coding agents deterministically `grep` and `cat` exact Markdown files with POSIX composition |

---

## Use Cases

- **Cross-repo engineering context** — share internal API specs, style guides, and runbooks across Claude Code, Codex, Cursor, and CI workers without duplicating files per repo
- **Multi-agent continuous learning** — give agents a `publish` inbox to record session findings and postmortems without risking overwrites to canonical docs
- **Governed Skill & plugin distribution** — serve version-pinned Agent Skills and OKF knowledge bundles from one inspectable endpoint
