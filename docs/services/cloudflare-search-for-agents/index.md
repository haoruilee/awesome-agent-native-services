---
title: "Cloudflare Search for Agents | Agent-Native Services"
service_name: "Cloudflare Search for Agents"
description: "Search for Agents makes your website searchable by AI agents"
permalink: /services/cloudflare-search-for-agents/
page_kind: service
service_slug: "cloudflare-search-for-agents"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/cloudflare-search-for-agents.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/cloudflare-search-for-agents.md"
tagline: "Search for Agents makes your website searchable by AI agents"
verified_at: "2026-12-04"
website: "https://developers.cloudflare.com/ai-search/how-to/search-for-agents/"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted Cloudflare service. No open-source license is published for Search for Agents itself</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-04</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://developers.cloudflare.com/ai-search/how-to/search-for-agents/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://developers.cloudflare.com/ai-search/how-to/search-for-agents/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/cloudflare-search-for-agents.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Search for Agents is a zone-level toggle on Cloudflare. Turning it on creates an AI Search instance for that zone, crawls the site, and exposes `https://<domain>/.well-known/search`. Cloudflare adds discovery metadata to HTML responses (`agent:instructions`, `agent:endpoint`, `agent:method`, `agent:documentation`) so an agent that fetches a page can find the endpoint instead of crawling every URL. If Markdown for Agents is also on, the same discovery block is included in YAML front matter for `Accept: text/markdown`.

The endpoint returns retrieved chunks in Markdown. It does not generate an answer. The docs say the agent already has a model and a conversation, and needs the relevant passages. Default retrieval is hybrid (vector and keyword) with reciprocal rank fusion, a maximum of 10 chunks, and a match threshold of 0.4. The zone owner can change configurable settings on the AI Search instance. The embedding model and the data source are fixed at creation. New instances use Discover crawling (sitemaps and links), a crawl depth of five hops, and a 24-hour sync interval.

It is in beta on all plans, including Free, and usage follows AI Search pricing: content ingestion, index storage, and queries, within the account's plan limits. This check did not republish a numeric free-tier quota beyond what those docs state.

The same instance can still be used as ordinary AI Search (chat completions, an embedded human search box, a Workers binding). Those are separate from the agent search endpoint. This entry is only the agent endpoint and its discovery metadata, not the Cloudflare Agents SDK, Browser Rendering, or Computer products.

---

## Agent-facing interfaces

- **Interaction pattern:** HTTP API after a zone toggle
- **Catalog protocols:** http, API
- **MCP:** ⚠️ Not published for the /.well-known/search endpoint.
- **Agent Skill:** ⚠️ Not yet published for this endpoint.
- **Onboarding type:** `api`

## How agents onboard

**Interaction pattern:** HTTP API after a zone toggle

```
GET https://developers.cloudflare.com/.well-known/search?q=Search+for+Agents
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/cloudflare-search-for-agents.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| HTTP GET | `https://<domain>/.well-known/search?q=` — response `text/markdown` |
| HTTP QUERY | Same path. `Content-Type: text/plain` or `application/json` with `{"q":"..."}`. The live response included `Accept-Query: text/plain, application/json` |
| Discovery | HTML meta tags `agent:instructions`, `agent:endpoint`, `agent:method`, `agent:documentation` |
| Enablement | Cloudflare dashboard, zone Overview, Quick Actions. The launch post also mentions an API enablement path; no separate API reference was verified in this check |
| Related surfaces | A public MCP server or REST API on the underlying AI Search instance is not part of the endpoint checked here, and is not required to search |

---

## Verification

Last verified **2026-12-04**.

Sources:
- https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
- https://blog.cloudflare.com/search-for-agents/
- https://developers.cloudflare.com/.well-known/search?q=Search%20for%20Agents
- https://developers.cloudflare.com/.well-known/search

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
