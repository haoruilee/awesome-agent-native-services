---
title: "WikiVectors | Agent-Native Services"
service_name: "WikiVectors"
description: "The cost-effective way to make your AI smarter"
permalink: /services/wikivectors/
page_kind: service
service_slug: "wikivectors"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/wikivectors.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/wikivectors.md"
tagline: "The cost-effective way to make your AI smarter"
verified_at: "2026-12-29"
website: "https://wikivectors.com"
repository: "https://github.com/wikivectors/wikivectors-js"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted search/ranking backend proprietary; SDKs, CLI/MCP launcher &amp; Agent Skills MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · SDK · openapi · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://wikivectors.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://wikivectors.com/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/wikivectors/wikivectors-js" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/wikivectors.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

WikiVectors is a search API and hosted MCP server for current English Wikipedia, built for AI apps and agents. One call returns short, citable Wikipedia paragraphs — each with title, section, link, revision ID, and CC BY-SA 4.0 license attribution — ranked by hybrid keyword and semantic search with neural reranking. The index follows live Wikipedia edits within the hour.

Beyond passage retrieval (`POST /v1/search`), WikiVectors exposes single-call cited answers and batch claim verification (`POST /v1/answer`, up to 10 typed `checks`), infobox facts, structured tables, entity disambiguation, hourly change cursors, and webhook page watches. Agents can try it keyless over MCP (20 calls/hour) or use a free 1,000 calls/month account key or OAuth 2.1 connection, followed by prepaid credits at $1 per 1,000 calls.

---

## Agent-facing interfaces

- **Interaction pattern:** ⭐ URL Onboarding + hosted Streamable HTTP MCP (keyless 20/hr try mode, or OAuth 2.1 / Bearer API key for higher volume)
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, SDK, openapi, STDIO, http, API
- **MCP:** ✅ Available (hosted Streamable HTTP + stdio launcher)
- **Agent Skill:** ✅ Published — wikivectors (MIT) at wikivectors/skills and served from https://wikivectors.com/.well-known/skills/wikivectors/SKILL.md
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** ⭐ URL Onboarding + hosted Streamable HTTP MCP (keyless 20/hr try mode, or OAuth 2.1 / Bearer API key for higher volume)

```
Read https://wikivectors.com/llms.txt and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/wikivectors.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Hosted Streamable HTTP MCP | `https://wikivectors.com/mcp` (keyless `20/hr` or Bearer key) · `https://wikivectors.com/mcp/connect` (OAuth 2.1 + DCR) — 11 tools, 5 prompts, 5 resources |
| Stdio MCP / CLI | `npx -y wikivectors` (Node 18+) · `uvx wikivectors mcp` (Python) · `init` configures 17 AI tools |
| REST API & OpenAPI | `https://wikivectors.com/openapi.json` (OpenAPI 3.1) · `https://wikivectors.com/docs` |
| SDKs (MIT) | Python (`wikivectors-python`), JS/TS (`wikivectors-js`), Go (`wikivectors-go`) |
| Discovery & Skills | `llms.txt` · `/.well-known/api-catalog` (RFC 9727) · `/.well-known/mcp/server-card.json` · `/.well-known/agent-skills/index.json` · `SKILL.md` (`npx skills add wikivectors/skills`) · `Accept: text/markdown` on `/`, `/docs/*`, `/guides/*` |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://github.com/wikivectors/wikivectors-js

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
