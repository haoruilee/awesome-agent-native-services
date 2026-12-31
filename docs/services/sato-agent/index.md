---
title: "Sato Agent | Agent-Native Services"
service_name: "Sato Agent"
description: "Your agent. Everything onchain"
permalink: /services/sato-agent/
page_kind: service
service_slug: "sato-agent"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/sato-agent.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/sato-agent.md"
tagline: "Your agent. Everything onchain"
website: "https://satohub.ai/kit"
repository: "https://github.com/satohubai/sato-agent"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO · http</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://satohub.ai/kit" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/satohubai/sato-agent/blob/v0.8.0/README.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/satohubai/sato-agent" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/sato-agent.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An existing agent can pay an API in USDC after an HTTP 402 response or offer a service at a per-request price. The [buyer supports Base, Arbitrum, Polygon and Solana](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/chains.md). A [seller](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/sell.md) supplies a compatible external facilitator. The kit also supports swaps, bridging, purchases and Hyperliquid perps.

## Agent-facing interfaces

- **Interaction pattern:** Local MCP over stdio or CLI. ⚠️ An operator must provide a local runtime. Spending requires a configured wallet.
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO, http
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local MCP over stdio or CLI. ⚠️ An operator must provide a local runtime. Spending requires a configured wallet.

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/sato-agent.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| CLI | Node.js process with JSON output. |
| MCP | Local stdio server. The command must include `mcp`. |
| Payment protocol | x402 HTTP challenge and payment. Selling needs an external facilitator supporting the selected network. |

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
