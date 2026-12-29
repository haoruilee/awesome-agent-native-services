---
title: "Arcmira | Agent-Native Services"
service_name: "Arcmira"
description: "YouTube transcript search and monitoring for your AI"
permalink: /services/arcmira/
page_kind: service
service_slug: "arcmira"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/arcmira.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/arcmira.md"
tagline: "YouTube transcript search and monitoring for your AI"
verified_at: "2026-12-26"
website: "https://arcmira.com/mcp"
repository: "https://github.com/arcmira/mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted service with public MCP client documentation</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-26</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://arcmira.com/mcp" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://arcmira.com/docs/mcp-server" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/arcmira/mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/arcmira.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Arcmira gives AI agents structured access to YouTube and podcast transcripts. An agent can search for exact phrases, read a video transcript in timestamped windows, identify speakers when known, retrieve clips and mentions, inspect sponsors and ad reads, and monitor people, brands, companies, or phrases for new appearances.

The read surface returns bounded JSON with transcript lines, timestamps, links, entities, and source notes. The write surface creates or updates monitors and starts paid transcription or translation for an unindexed video when the account plan and on-demand budget allow it.

---

## Agent-facing interfaces

- **Interaction pattern:** Hosted Streamable HTTP MCP with OAuth or bearer credentials.
- **Catalog protocols:** MCP, http
- **MCP:** ✅ Available hosted Streamable HTTP MCP
- **Agent Skill:** ⚠️ Not yet published as a standalone Agent Skill
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Hosted Streamable HTTP MCP with OAuth or bearer credentials.

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/arcmira.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Hosted MCP | Streamable HTTP at `mcp.arcmira.com/mcp` |
| MCP tools | `arcmira_describe`, `arcmira_execute_read`, `arcmira_execute_write`, `arcmira_feedback`, `arcmira_youtube_transcript`, `arcmira_momentum` |
| Documentation | https://arcmira.com/docs/mcp-server |
| Overview | https://arcmira.com/mcp |
| Authentication | OAuth or bearer account key |

---

## Verification

Last verified **2026-12-26**.

Sources:
- https://arcmira.com/mcp
- https://arcmira.com/docs/mcp-server
- https://github.com/arcmira/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
