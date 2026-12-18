---
title: "KYB | Agent-Native Services"
service_name: "KYB"
description: "The shared memory your AI agent fleet keeps forgetting it needs"
permalink: /services/kyb/
page_kind: service
service_slug: "kyb"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/kyb.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/kyb.md"
tagline: "The shared memory your AI agent fleet keeps forgetting it needs"
verified_at: "2026-12-16"
website: "https://kybmemory.com/"
repository: "https://github.com/alex09x/kyb"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-16</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://kybmemory.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/alex09x/kyb#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/alex09x/kyb" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/kyb.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

KYB keeps project knowledge, incident reports and tasks in Markdown files in a Git repository. A new agent session can find an open incident, read the last investigation and check whether the relevant runbook changed after the incident began. Each write creates a commit. The search index can be rebuilt from Git.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐

```text
Read https://kybmemory.com/install.md and follow the instructions
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/kyb.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `POST /mcp` handles tool calls. |
| [HTTP API](https://github.com/alex09x/kyb#http-api) | `GET /brief`, `GET /search` and `GET /knowledge/{key}` expose the current state. |
| [CLI](https://github.com/alex09x/kyb#cli) | `kyb query`, `kyb get`, `kyb history` and `kyb diff` support scripted retrieval. |
| Onboarding | [install.md](https://kybmemory.com/install.md) covers planning, installation and verification. |

---

## Verification

Last verified **2026-12-16**.

Sources:
- https://github.com/alex09x/kyb/releases/tag/v0.4.1

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
