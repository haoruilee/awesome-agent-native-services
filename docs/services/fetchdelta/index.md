---
title: "FetchDelta | Agent-Native Services"
service_name: "FetchDelta"
description: "Data APIs for AI agents"
permalink: /services/fetchdelta/
page_kind: service
service_slug: "fetchdelta"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/fetchdelta.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/fetchdelta.md"
tagline: "Data APIs for AI agents"
verified_at: "2026-12-24"
website: "https://fetchdelta.com/"
repository: "https://github.com/henrihallik/fetchdelta-client"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT for the client. The hosted service is not open source.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · A2A · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://fetchdelta.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://fetchdelta.com/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/henrihallik/fetchdelta-client" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/fetchdelta.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

FetchDelta retrieves public pages specified by the caller. An agent can check whether it needs another copy of a document, get Markdown or table rows, or compare price evidence across pages. It does not search the open web, run page JavaScript or sign in to a site.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, A2A, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐

```
Read https://fetchdelta.com/llms.txt and follow the public page guide to preview a URL for free; stop before payment unless a wallet and budget are already authorized.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/fetchdelta.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST API | HTTP GET previews and x402 v2 purchases; [OpenAPI](https://fetchdelta.com/openapi.json). |
| MCP | Remote tools for discovery, preview and authorized purchases. |
| A2A | [Agent card](https://fetchdelta.com/.well-known/agent-card.json); previews and quotes only. |
| CLI | Node.js client for preparation, payment and offline receipt checks. |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://fetchdelta.com/api/resolve/preview?url=https%3A%2F%2Fexample.com%2F
- https://fetchdelta.com/llms.txt

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
