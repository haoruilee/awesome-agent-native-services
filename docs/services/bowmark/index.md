---
title: "Bowmark | Agent-Native Services"
service_name: "Bowmark"
description: "Give your AI agent every website as an API"
permalink: /services/bowmark/
page_kind: service
service_slug: "bowmark"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/bowmark.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/bowmark.md"
tagline: "Give your AI agent every website as an API"
verified_at: "2026-12-18"
website: "https://bowmark.ai"
repository: "https://github.com/bowmark-ai/skill"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Agent Skill MIT (bowmark-ai/skill). The public MCP package repo bowmark-ai/mcp has no license file, and its npm/PyPI packages are marked UNLICENSED. The hosted service is closed-source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · openapi · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://bowmark.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://bowmark.ai/llms.txt · https://bowmark.ai/docs/installation.md · https://bowmark.ai/docs/http-api · https://api.bowmark.ai/openapi.json" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/bowmark-ai/skill" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/bowmark.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Bowmark exposes websites as a typed function library that a model reads before it writes code. The agent asks `get_library` what functions exist for a task or site, writes a short async JavaScript script against those functions, and sends it to `run`. Bowmark runs the script on the live sites and returns typed results, so the agent does not drive a browser itself. One script can combine several sites. Sites without dedicated functions can be read with `bowmark.read.page`.

When a function needs a login, the run pauses with `status: "needs_user"` and a sign-in link for the agent to pass to its user. After the person signs in on the real site, the same script returns the data. If a site or field is missing, the agent can file a gap with `report`.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ + remote MCP + HTTP API + Agent Skill
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, openapi, STDIO, http, API
- **MCP:** ✅ Available (hosted remote server)
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ + remote MCP + HTTP API + Agent Skill

```bash
claude mcp add --transport http bowmark https://api.bowmark.ai/mcp --header "Authorization: Bearer $BOWMARK_API_KEY"
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/bowmark.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Remote MCP | https://api.bowmark.ai/mcp, Streamable HTTP, bearer key or browser sign-in |
| Stdio MCP | `uvx bowmark-mcp`, `npx @bowmark/mcp` |
| HTTP API | `GET /v1/library`, `POST /v1/run`, site functions, scripts, files, connections, usage — https://bowmark.ai/docs/http-api |
| OpenAPI | https://api.bowmark.ai/openapi.json (OpenAPI 3.1) |
| Libraries | `@bowmark/web` (Node), `bowmark-web` (Python) |
| Agent Skill | `npx skills add bowmark-ai/skill`; https://bowmark.ai/skill.md |
| Agent docs | https://bowmark.ai/llms.txt and `.md` versions of docs pages |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://bowmark.ai
- https://bowmark.ai/llms.txt
- https://bowmark.ai/skill.md
- https://bowmark.ai/docs/installation.md
- https://bowmark.ai/docs/signed-in-sites
- https://bowmark.ai/docs/pricing
- https://bowmark.ai/docs/http-api
- https://api.bowmark.ai/openapi.json
- https://api.bowmark.ai/mcp
- https://github.com/bowmark-ai/skill

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
