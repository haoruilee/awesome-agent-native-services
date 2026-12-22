---
title: "Kunavo MCP | Agent-Native Services"
service_name: "Kunavo MCP"
description: "The AI gateway built for builders who ship"
permalink: /services/kunavo-mcp/
page_kind: service
service_slug: "kunavo-mcp"
category_slug: "llm-gateway-and-routing"
category_label: "LLM Gateway & Routing"
hero_image: "/assets/images/editorial-routing.webp"
image: "/assets/images/editorial-routing.webp"
classification: "agent-native"
dossier_path: "services/llm-gateway-and-routing/kunavo-mcp.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/llm-gateway-and-routing/kunavo-mcp.md"
tagline: "The AI gateway built for builders who ship"
verified_at: "2026-12-21"
website: "https://kunavo.com/"
repository: "https://github.com/cooldk/kunavo-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">LLM Gateway &amp; Routing</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT for the MCP server. The hosted gateway is proprietary.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-21</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://kunavo.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://kunavo.com/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/cooldk/kunavo-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/llm-gateway-and-routing/kunavo-mcp.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Kunavo also serves ordinary API clients. This entry covers the MCP server through which an agent can choose a model, check the budget before spending, track an asynchronous media job and review usage for the key it used.

## Agent-facing interfaces

- **Interaction pattern:** MCP over stdio
- **Catalog protocols:** MCP, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published in the official repository.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP over stdio

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/llm-gateway-and-routing/kunavo-mcp.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | stdio or a Streamable HTTP endpoint run by the operator |
| Catalog | `kunavo://models` exposes the model list as JSON |
| Gateway API | Authenticated requests for balances, usage, inference and task state |

## Verification

Last verified **2026-12-21**.

Sources:
- https://github.com/cooldk/kunavo-mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/llm-gateway-and-routing/' | relative_url }}"><small>Collection</small><strong>← LLM Gateway &amp; Routing</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
