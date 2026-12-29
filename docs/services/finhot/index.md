---
title: "FinHot | Agent-Native Services"
service_name: "FinHot"
description: "Curated China and global financial market updates, clustered by story across primary filings and financial wires, with a daily brief published daily at…"
permalink: /services/finhot/
page_kind: service
service_slug: "finhot"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/finhot.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/finhot.md"
tagline: "Curated China and global financial market updates, clustered by story across primary filings and financial wires, with a daily brief published daily at 08:00 UTC+8"
verified_at: "2026-12-26"
website: "https://finhot.wangdada8208.xyz/en"
repository: "https://github.com/wangdada8208/finhot-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (docs/reference repo); hosted service closed source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-26</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://finhot.wangdada8208.xyz/en" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://finhot.wangdada8208.xyz/en/agent" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/wangdada8208/finhot-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/finhot.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

FinHot is a free, bilingual (English and Chinese) financial and tech market intelligence service covering China and global primary filings and financial news wires. It clusters multiple reports of the same developing event into unified stories, produces structured daily/weekly/monthly briefings, and exposes every dataset through anonymous read-only agent interfaces alongside a companion human web UI.

AI agents can read `/en/llms.txt` or `/api/v1/agent?lang=en` for clean Markdown instructions, call 7 read-only tools over remote Streamable HTTP MCP (`/api/mcp`), query 25 documented REST API v1 GET endpoints (`/openapi-v1.json`) with CORS enabled (`Access-Control-Allow-Origin: *`), or subscribe to bilingual RSS feeds. Every item retains links to the original third-party source.

Because titles, story clustering, translations, and summaries are AI-assisted from third-party sources, agents and operators should verify primary filings and original source links before acting on market-sensitive claims.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding + Remote Streamable HTTP MCP
- **Catalog protocols:** URL onboarding, MCP, REST, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding + Remote Streamable HTTP MCP

```
Read https://finhot.wangdada8208.xyz/en/llms.txt and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/finhot.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL onboarding | `https://finhot.wangdada8208.xyz/en/llms.txt` (`llms-full.txt`, Chinese `/llms.txt`) |
| Agent Markdown | `https://finhot.wangdada8208.xyz/api/v1/agent?lang=en` |
| Remote MCP | `https://finhot.wangdada8208.xyz/api/mcp` (Streamable HTTP, 7 read-only tools, no auth) |
| REST / OpenAPI | `https://finhot.wangdada8208.xyz/openapi-v1.json` (OpenAPI 3.1.0, v4.0.0, 25 GET paths, CORS `*`) |
| Discovery | `/.well-known/api-catalog` (RFC 9727), `/.well-known/apis.json`, `/apis.json` |
| RSS Feeds | `/en/feed.xml`, `/en/feed/full.xml`, `/en/feed/all.xml`, `/en/feed/daily.xml`, `/en/feed/weekly.xml`, `/en/feed/monthly.xml` (and Chinese equivalents) |
| Terms / Privacy | `https://finhot.wangdada8208.xyz/terms` · `https://finhot.wangdada8208.xyz/privacy` |

---

## Verification

Last verified **2026-12-26**.

Sources:
- https://finhot.wangdada8208.xyz/en
- https://finhot.wangdada8208.xyz/en/agent
- https://finhot.wangdada8208.xyz/en/llms.txt
- https://finhot.wangdada8208.xyz/llms.txt
- https://finhot.wangdada8208.xyz/openapi-v1.json
- https://finhot.wangdada8208.xyz/en/feed.xml
- https://finhot.wangdada8208.xyz/api/mcp
- https://github.com/wangdada8208/finhot-mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
