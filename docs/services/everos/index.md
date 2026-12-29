---
title: "EverOS | Agent-Native Services"
service_name: "EverOS"
description: "Open-source memory OS for AI agents: editable Markdown memory, with an MCP server and native agent plugins"
permalink: /services/everos/
page_kind: service
service_slug: "everos"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/everos.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/everos.md"
tagline: "Open-source memory OS for AI agents: editable Markdown memory, with an MCP server and native agent plugins"
website: "https://evermind.ai/everos"
repository: "https://github.com/EverMind-AI/EverOS"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0 (MCP server: MIT)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · REST · STDIO · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://evermind.ai/everos" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/EverMind-AI/EverOS" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/everos.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

EverOS is an open-source memory operating system for AI agents. Memory is stored as Markdown files that humans can read, edit, and diff, with local indexes (SQLite and LanceDB) for retrieval. It keeps two tracks: a user track (episodes and profile) and an agent track (cases and skills), so agents can recall both what a user told them and what worked on earlier tasks.

It can run self-hosted (open source) or as a managed cloud service.

---

## Agent-facing interfaces

- **Catalog protocols:** MCP, REST, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No official SKILL.md verified for this entry.
- **Onboarding type:** `mcp`

## Protocol surface

| Interface | Detail |
|---|---|
| MCP Server | `everos-mcp` (8 tools; stdio and streamable HTTP) |
| REST API | Default base URL `https://api.evermind.ai`, or a self-hosted `EVEROS_BASE_URL` |
| Native plugins | Claude Code and Codex hook plugins; integrations for OpenClaw, Hermes Agent, DeepSeek Harness, and Dify |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
