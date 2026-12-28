---
title: "SoloPup Memory | Agent-Native Services"
service_name: "SoloPup Memory"
description: "Keep project decisions and preferences across DeepSeek Harness chats without repeating them"
permalink: /services/solopup-memory/
page_kind: service
service_slug: "solopup-memory"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/solopup-memory.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/solopup-memory.md"
tagline: "Keep project decisions and preferences across DeepSeek Harness chats without repeating them"
website: "https://oakcoderx.github.io/solopup-memory/en/"
repository: "https://github.com/OakcoderX/solopup-memory"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (plugin)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">CLI</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://oakcoderx.github.io/solopup-memory/en/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/OakcoderX/solopup-memory/blob/v0.32.0/README.en.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/OakcoderX/solopup-memory" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/solopup-memory.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

SoloPup Memory provides text memory for DeepSeek Harness agents across sessions. It supports scoped project conventions, source-linked effective recall and correction history so that an earlier value can be distinguished from its revision. It can also review explicit corrections while the host is idle. It does not guarantee that a memory is saved, recalled or obeyed.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / native DeepSeek Harness plugin. Back up any existing memory store; choose one plugin with id: memory per DSH profile. On an existing desktop profile, install the pinned stable version:
- **Catalog protocols:** CLI
- **MCP:** ❌ No standalone MCP server.
- **Agent Skill:** ⚠️ Not published. No official installable Agent Skills package is claimed. The native DSH plugin is the documented integration.
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** CLI / native DeepSeek Harness plugin. Back up any existing memory store; choose one plugin with id: memory per DSH profile. On an existing desktop profile, install the pinned stable version:

```bash
dsh plugin --profile desktop add solopup-memory@0.32.0 --ignore-scripts
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/solopup-memory.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **DSH/Cordis plugin** | Installed into an existing configured desktop profile. |
| **Agent-facing tools** | `memory_search`, `memory_write`, `memory_status` and documented native review/withdrawal workflows. |
| **Standalone MCP / REST / per-agent identity** | Not offered or claimed here. |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
