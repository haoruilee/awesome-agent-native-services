---
title: "Ai2 Asta | Agent-Native Services"
service_name: "Ai2 Asta"
description: "Advancing Scientific AI with Agents & Benchmarks"
permalink: /services/ai2-asta/
page_kind: service
service_slug: "ai2-asta"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/ai2-asta.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/ai2-asta.md"
tagline: "Advancing Scientific AI with Agents & Benchmarks"
verified_at: "2026-12-24"
website: "https://asta.allen.ai/"
repository: "https://github.com/allenai/asta-bench"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted Scientific Corpus MCP service operated by the Allen Institute for AI (Ai2); allenai/asta-bench evaluation suite is Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://asta.allen.ai/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://allenai.org/asta/resources/mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/allenai/asta-bench" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/ai2-asta.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Ai2 Asta is the Allen Institute for AI's open-science agent ecosystem and hosted **Asta Scientific Corpus Tools** MCP server. Built specifically for trustworthy scientific AI agents, the MCP surface exposes the Semantic Scholar scholarly graph (225M+ papers and 80M+ authors) plus a passage-level full-text snippet search index spanning 12M+ publications, paired with `asta-bench` for reproducible agent evaluation.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP (Streamable HTTP) (⚠️ API key via Ai2 portal recommended for production quotas)
- **Catalog protocols:** MCP, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No standalone SKILL.md repository published yet
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote MCP (Streamable HTTP) (⚠️ API key via Ai2 portal recommended for production quotas)

```bash
claude mcp add --transport http asta https://asta-tools.allen.ai/mcp/v1 \
  --header "x-api-key: $ASTA_API_KEY"
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/ai2-asta.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | Hosted Streamable HTTP at `https://asta-tools.allen.ai/mcp/v1` (`x-api-key`) |
| **Web Workspace** | Companion scientific assistant interface at https://asta.allen.ai/ |
| **Evaluation Suite** | Open-source `asta-bench` at https://github.com/allenai/asta-bench (Apache-2.0) |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://asta.allen.ai/
- https://allenai.org/asta
- https://allenai.org/asta/resources/mcp
- https://github.com/allenai/asta-bench
- https://asta-tools.allen.ai/mcp/v1

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
