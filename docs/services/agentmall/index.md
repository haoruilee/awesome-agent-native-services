---
title: "AgentMall | Agent-Native Services"
service_name: "AgentMall"
description: "One API for your personal agent to search, build a basket and check out at real stores, with spending limits and vaulted credentials"
permalink: /services/agentmall/
page_kind: service
service_slug: "agentmall"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/agentmall.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agentmall.md"
tagline: "One API for your personal agent to search, build a basket and check out at real stores, with spending limits and vaulted credentials"
verified_at: "2026-12-19"
website: "https://getagentmall.com"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-19</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://getagentmall.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://getagentmall.com/SKILL.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agentmall.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

AgentMall is a commerce execution API and remote MCP server built for personal AI agents to search products, build baskets, and check out at real retail stores (such as Target, Best Buy, Albertsons, FreshDirect, Ocado, and Wegmans) without forcing the agent to drive brittle retail browser checkouts directly.

Every purchase runs asynchronously in the background via five core operations (`list_merchants`, `search`, `buy`, `get_purchase`, `respond`). Whenever a checkout hits a real-world blocker or decision — `sign_in`, `sign_in_code`, `card`, `approve`, `ship_to`, `choose`, `unavailable`, `cart`, `not_added` — the purchase pauses cleanly and emits structured questions that the agent reads with `get_purchase` and answers via `respond` (or hands a link directly to the shopper). Identical code runs against simulated stores under `am_test_` keys and real merchants under `am_live_` keys.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP / REST API with Agent Skill ⚠️ — a person signs up once at https://console.getagentmall.com to mint a sandbox (am_test_...) or live (am_live_...) API key and provides an X-Shopper-Id.
- **Catalog protocols:** Agent Skill, MCP, REST, http, API
- **MCP:** ✅ Available (remote Streamable HTTP)
- **Agent Skill:** ✅ Available at https://getagentmall.com/SKILL.md
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** MCP / REST API with Agent Skill ⚠️ — a person signs up once at https://console.getagentmall.com to mint a sandbox (am_test_...) or live (am_live_...) API key and provides an X-Shopper-Id.

```bash
claude mcp add --transport http agentmall https://mcp.getagentmall.com \
  --header "Authorization: Bearer YOUR_KEY" \
  --header "X-Shopper-Id: shp_demo"
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agentmall.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Remote Streamable HTTP at `https://mcp.getagentmall.com` (requires `Authorization` + `X-Shopper-Id`) |
| REST API | `POST https://api.getagentmall.com/v1/{list_merchants,search,buy,get_purchase,respond}` (15 req/sec per key) |
| Agent Skills | `https://getagentmall.com/SKILL.md` + `/skill/{flows,workflows,triggers,errors,checklist,examples}.md` |

---

## Verification

Last verified **2026-12-19**.

Sources:
- https://getagentmall.com
- https://getagentmall.com/SKILL.md
- https://console.getagentmall.com
- https://mcp.getagentmall.com
- https://api.getagentmall.com/v1/list_merchants

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
