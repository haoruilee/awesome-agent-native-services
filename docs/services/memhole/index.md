---
title: "memhole | Agent-Native Services"
service_name: "memhole"
description: "Every Claude Code chat, searchable"
permalink: /services/memhole/
page_kind: service
service_slug: "memhole"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/memhole.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/memhole.md"
tagline: "Every Claude Code chat, searchable"
verified_at: "2026-12-24"
website: "https://memhole.dev/"
repository: "https://github.com/nanafy/memhole"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://memhole.dev/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/nanafy/memhole/blob/master/README.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/nanafy/memhole" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/memhole.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

memhole indexes coding-agent transcripts on the user's machine. A new session can find an earlier fix by meaning or exact wording, open the original message and check what changed afterward. For example, an agent debugging an upload error can retrieve the configuration change that fixed it in a Codex session and check whether a later discussion reversed it.

---

## Agent-facing interfaces

- **Interaction pattern:** Local MCP server over stdio
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available through the plugin marketplace
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local MCP server over stdio

```bash
npm i -g memhole
memhole mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/memhole.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `memhole mcp` over stdio |
| CLI | `npm i -g memhole` installs the local command. |
| Plugins and hooks | Claude Code and Codex can load session timelines and index new replies. |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://memhole.dev/
- https://github.com/nanafy/memhole
- https://registry.npmjs.org/memhole/latest

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
