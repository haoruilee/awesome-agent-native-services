---
title: "Valyu | Agent-Native Services"
service_name: "Valyu"
description: "Search API and agents for knowledge work"
permalink: /services/valyu/
page_kind: service
service_slug: "valyu"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/valyu.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/valyu.md"
tagline: "Search API and agents for knowledge work"
verified_at: "2026-12-24"
website: "https://www.valyu.ai/"
repository: "https://github.com/valyu-network/valyu-py"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary hosted search and DeepResearch service (valyu-py SDK repo is public on GitHub with no SPDX license file reported)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.valyu.ai/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.valyu.ai/home" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/valyu-network/valyu-py" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/valyu.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Valyu is a search, DeepResearch, and monitoring API built specifically for AI agents doing academic, scientific, and financial knowledge work. Rather than scraping generic web pages alone, a single API or hosted MCP call queries curated full-text indexes — including arXiv (`valyu/valyu-arxiv`), PubMed (`valyu/valyu-pubmed`), clinical trials, patents, SEC filings, and market data — returning citation-backed passages for immediate reasoning or producing asynchronous DeepResearch deliverables (cited reports plus CSV, Excel, PowerPoint, Word, or PDF outputs).

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP (Streamable HTTP + OAuth 2.1 or API Key) + REST API + SDKs (⚠️ account sign-in or API key required)
- **Catalog protocols:** Agent Skill, MCP, REST, SDK, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No separate SKILL.md package published; official AGENTS.md and llms.txt available
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote MCP (Streamable HTTP + OAuth 2.1 or API Key) + REST API + SDKs (⚠️ account sign-in or API key required)

```bash
claude mcp add --transport http valyu https://mcp.valyu.ai/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/valyu.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | Hosted Streamable HTTP at `https://mcp.valyu.ai/mcp` (OAuth 2.1 or Bearer/`X-API-Key`) |
| **REST API** | `https://api.valyu.ai` (`x-api-key`) — Search, DeepResearch, and Monitor endpoints |
| **SDKs** | Python (`valyu-network/valyu-py`) and TypeScript SDKs |
| **Agent Docs** | https://docs.valyu.ai/llms.txt, https://docs.valyu.ai/AGENTS.md, and `.md` on every page |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://www.valyu.ai/
- https://docs.valyu.ai/home
- https://docs.valyu.ai/llms.txt
- https://docs.valyu.ai/AGENTS.md
- https://github.com/valyu-network/valyu-py
- https://mcp.valyu.ai/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
