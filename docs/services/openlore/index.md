---
title: "OpenLore | Agent-Native Services"
service_name: "OpenLore"
description: "OpenLore is a minimal, customisable, agent-native knowledge repository that keeps your context current and inspectable"
permalink: /services/openlore/
page_kind: service
service_slug: "openlore"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/openlore.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/openlore.md"
tagline: "OpenLore is a minimal, customisable, agent-native knowledge repository that keeps your context current and inspectable"
verified_at: "2026-12-18"
website: "https://openlore.sh"
repository: "https://github.com/aakarim/OpenLore"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://openlore.sh" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://openlore.sh/docs/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/aakarim/OpenLore" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/openlore.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

OpenLore is a single Go binary that serves a folder of ordinary Markdown (and team artifacts) as a governed virtual filesystem over SSH (`2222`), SFTP/SSHFS, HTTP MCP (`8080`), and a web view — with zero vector database, ingestion pipeline, or client SDK required.

Agents across different repositories and harnesses (Claude Code, Codex, Cursor, CI jobs) read and search shared context using standard POSIX-style commands (`cat`, `grep`, `find`, `tree`) inside a safe, in-memory Go shell interpreter with no OS shell escape or ambient network access. Operators define per-identity `ro`, `publish` (append/inbox), and `rw` grants, path aliases, and validation middleware so agents can share up-to-date docs, skills, and session learnings safely.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / SSH / MCP ⚠️ — an operator starts an OpenLore server on a directory of Markdown (openlore ./docs) or runs the interactive setup guide (ssh openlore.sh teach | claude) and configures SSH keys or MCP URLs.
- **Catalog protocols:** Agent Skill, MCP, CLI, http
- **MCP:** ✅ Available (built-in Streamable HTTP on port 8080 alongside SSH and web view)
- **Agent Skill:** ✅ Available via any running OpenLore server (ssh -p 2222 <address> openlore-skill)
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** CLI / SSH / MCP ⚠️ — an operator starts an OpenLore server on a directory of Markdown (openlore ./docs) or runs the interactive setup guide (ssh openlore.sh teach | claude) and configures SSH keys or MCP URLs.

```bash
brew install --cask aakarim/tap/lore
lore init my-knowledge && cd my-knowledge
openlore ./docs
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/openlore.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| SSH / SFTP / SSHFS | Port `2222` (`openlore.sh` port `22`): `cat`, `grep`, `find`, `tree`, `openlore-skill`, `agents` |
| MCP | Streamable HTTP at `http://localhost:8080/mcp` (and desktop MCP bundle) |
| CLI & Go Library | `lore` / `openlore` binary, `lore meta` NDJSON output, `github.com/aakarim/go-openlore` |
| Discovery | `https://openlore.sh/llms.txt` and `ssh openlore.sh teach` |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://openlore.sh
- https://openlore.sh/docs/
- https://openlore.sh/llms.txt
- https://github.com/aakarim/OpenLore

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
