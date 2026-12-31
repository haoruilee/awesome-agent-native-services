---
title: "Basira Memory | Agent-Native Services"
service_name: "Basira Memory"
description: "Infrastructure for identity and context continuity in AI agents"
permalink: /services/basira-memory/
page_kind: service
service_slug: "basira-memory"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/basira-memory.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/basira-memory.md"
tagline: "Infrastructure for identity and context continuity in AI agents"
verified_at: "2026-12-31"
website: "https://basira.sawm.io/"
repository: "https://github.com/SAWM-io/liquid-memory"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · REST · SDK · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-31</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://basira.sawm.io/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://basira.sawm.io/documentation?lang=en" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/SAWM-io/liquid-memory" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/basira-memory.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent records a project decision and its source. When the decision changes, a second agent can retrieve the current choice in a fresh session or look up the earlier one. In the [Orion example](https://basira.sawm.io/quickstart?lang=en#memory-test), the project selects PostgreSQL on November 2 and switches to SQLite on November 23. Both answers have a date and a source.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP over Streamable HTTP. ⚠️ An operator must set up the project, service key and access grants.
- **Catalog protocols:** MCP, REST, SDK, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No official standalone SKILL.md found in the public Memory documentation or example repository.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote MCP over Streamable HTTP. ⚠️ An operator must set up the project, service key and access grants.

```bash
codex mcp add basira-memory --url https://basira-api.sawm.io/mcp/basira/memory --bearer-token-env-var BASIRA_API_KEY
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/basira-memory.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| [MCP](https://basira.sawm.io/documentation?lang=en#mcp) | Streamable HTTP for event submission, ingestion status and current or historical recall |
| [REST API](https://basira.sawm.io/openapi.json) | Space-scoped event batches, job status and recall requests |
| [Python SDK](https://basira.sawm.io/documentation?lang=en#sdk) | Python client for the hosted API |

---

## Verification

Last verified **2026-12-31**.

Sources:
- https://basira.sawm.io/quickstart?lang=en#memory-test
- https://basira.sawm.io/static/discovery/basira-memory-mcp.json

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
