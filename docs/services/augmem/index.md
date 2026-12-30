---
title: "Augmem | Agent-Native Services"
service_name: "Augmem"
description: "A local, self-hosted long-term memory engine for AI agents"
permalink: /services/augmem/
page_kind: service
service_slug: "augmem"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/augmem.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/augmem.md"
tagline: "A local, self-hosted long-term memory engine for AI agents"
verified_at: "2026-12-30"
website: "https://github.com/augmentation-ai/augmem"
repository: "https://github.com/augmentation-ai/augmem"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">AGPL-3.0-or-later</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · STDIO</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/augmentation-ai/augmem" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/augmentation-ai/augmem/blob/v0.4.0/README.md · https://github.com/augmentation-ai/augmem/blob/v0.4.0/INTEGRATIONS.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/augmentation-ai/augmem" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/augmem.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Augmem (standalone release) is a local-first Rust long-term memory engine for AI agents. It exposes a native stdio MCP server (`memory_save`, `memory_query`, `memory_context`) and hybrid lexical/semantic retrieval so coding agents and assistants can persist project decisions in one session, exit, and recall those decisions in fresh sessions without carrying prior chat transcripts.

Routine lexical saves and queries run locally with no model API required. Formal supersession of existing records is separated from ordinary additive `memory_save` calls and uses a distinct signed approval workflow (`engine/src/supersede.rs`).

---

## Agent-facing interfaces

- **Interaction pattern:** Local stdio MCP server (memory_save, memory_query, memory_context) backed by a local Rust memory store, plus Python and scriptable CLI interfaces.
- **Catalog protocols:** MCP, CLI, STDIO
- **MCP:** ✅ Available (local stdio)
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local stdio MCP server (memory_save, memory_query, memory_context) backed by a local Rust memory store, plus Python and scriptable CLI interfaces.

```bash
# Example workflow after configuring the local stdio MCP server:
# 1. Agent calls memory_save to record a project decision
# 2. Session exits; a fresh session opens the same local store
# 3. Fresh agent calls memory_query / memory_context to recall it
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/augmem.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Local MCP** | Native stdio server (`memory_save`, `memory_query`, `memory_context`) |
| **Bindings & CLI** | Rust engine with Python and scriptable CLI interfaces |
| **Release Binary** | Linux x86_64 release artifact (`v0.4.0`) |

---

## Verification

Last verified **2026-12-30**.

Sources:
- https://github.com/augmentation-ai/augmem
- https://github.com/augmentation-ai/augmem/releases/tag/v0.4.0
- https://augmentationai.com/

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
