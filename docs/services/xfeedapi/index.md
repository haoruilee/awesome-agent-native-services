---
title: "XFeedAPI | Agent-Native Services"
service_name: "XFeedAPI"
description: "Public X / Twitter Data API"
permalink: /services/xfeedapi/
page_kind: service
service_slug: "xfeedapi"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/xfeedapi.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/xfeedapi.md"
tagline: "Public X / Twitter Data API"
verified_at: "2026-12-30"
website: "https://xfeedapi.com/"
repository: "https://github.com/xfeedapi/xfeedapi-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary hosted API. MIT-licensed MCP client, CLI and skills.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · websocket · webhook · json rpc · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://xfeedapi.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://xfeedapi.com/docs/hosted-mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/xfeedapi/xfeedapi-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/xfeedapi.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent can search public posts, look up a batch of IDs or monitor a public account. For example, a release tracker can preview the cost of watching an author, obtain approval for a recurring charge, then consume events over a stream or webhook. Public posts are untrusted input. Keep them separate from the instructions that authorize tool use.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, websocket, webhook, json rpc, http
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/xfeedapi.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST | Public reads and monitor management. The [migration guide](https://xfeedapi.com/docs/twitterapi-io-migration) covers moving readers from TwitterAPI.io and checking pagination. |
| Hosted MCP | JSON-RPC over Streamable HTTP with tool schemas and credit limits. |
| SSE / WebSocket | Resume with `Last-Event-ID` for SSE or `last_seq` for WebSocket. Replay is bounded. |
| Webhooks | Deliver monitor events to a configured HTTPS receiver. |
| x402 | Per-request USDC quotes on Base Mainnet for eligible REST reads. |

---

## Verification

Last verified **2026-12-30**.

Sources:
- https://github.com/xfeedapi/xfeedapi-mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
