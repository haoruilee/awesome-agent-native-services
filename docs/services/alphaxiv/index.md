---
title: "alphaXiv | Agent-Native Services"
service_name: "alphaXiv"
description: "Explore, discuss, and research arXiv papers with an agent-native MCP server"
permalink: /services/alphaxiv/
page_kind: service
service_slug: "alphaxiv"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/alphaxiv.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/alphaxiv.md"
tagline: "Explore, discuss, and research arXiv papers with an agent-native MCP server"
verified_at: "2026-12-24"
website: "https://www.alphaxiv.org/"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary hosted platform</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.alphaxiv.org/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.alphaxiv.org/docs/mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/alphaxiv.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

alphaXiv is an open research platform around arXiv that exposes a comprehensive hosted Streamable HTTP MCP server (`https://api.alphaxiv.org/mcp/v1`) for AI research agents. Beyond searching arXiv by keyword or embedding similarity, agents pull LLM-optimized structured paper reports (`get_paper_content`), run targeted XML extraction queries against full PDFs (`answer_pdf_queries`), inspect linked GitHub codebases (`read_files_from_github`), track researchers, and maintain persistent personal libraries, folders, notes, and feeds.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP (Streamable HTTP + OAuth 2.1 or Bearer API Key) (⚠️ human sign-in or API key required once)
- **Catalog protocols:** MCP, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No official SKILL.md package published yet
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote MCP (Streamable HTTP + OAuth 2.1 or Bearer API Key) (⚠️ human sign-in or API key required once)

```bash
# Claude Code (triggers OAuth 2.1 sign-in on first /mcp connect)
claude mcp add --transport http alphaxiv https://api.alphaxiv.org/mcp/v1

# Stdio-only clients via mcp-remote bridge
npx mcp-remote https://api.alphaxiv.org/mcp/v1
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/alphaxiv.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | Stateless Streamable HTTP at `https://api.alphaxiv.org/mcp/v1` (OAuth 2.1 or Bearer key) |
| **Web Companion** | Human research feed, discussions, and library UI at https://www.alphaxiv.org/ |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://www.alphaxiv.org/
- https://www.alphaxiv.org/docs/mcp
- https://api.alphaxiv.org/mcp/v1

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
