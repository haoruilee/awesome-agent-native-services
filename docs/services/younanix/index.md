---
title: "Younanix | Agent-Native Services"
service_name: "Younanix"
description: "Independent post-settlement verification of real paid x402 API calls on Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet"
permalink: /services/younanix/
page_kind: service
service_slug: "younanix"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/younanix.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/younanix.md"
tagline: "Independent post-settlement verification of real paid x402 API calls on Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet"
verified_at: "2026-12-24"
website: "https://www.younanix.com"
repository: "https://github.com/Younanix/younanix-x402-client"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT for the thin client. The hosted service is proprietary.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.younanix.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.younanix.com/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Younanix/younanix-x402-client" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/younanix.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Younanix checks whether a settled x402 payment on Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet returned a usable response, and whether that response matched the published listing and price. An agent can pay, receive HTTP 200, and still not get a usable response. Settlement shows that USDC or USDG moved. It does not show that the buyer received what it paid for.

Buyer agents and sellers can request a paid URL Quick Scan over HTTP. The Paid Quick Scan and Paid Live Re-test verify endpoints on all four chains. The caller pays Younanix on Base Mainnet. The public directory lists 423 verified Base Mainnet x402 hosts from real paid calls, with a public verification record for each host.

Public benchmark: 1,712 audited live paid attempts across 4 chains, with 0 atomic-unit discrepancy when reconciled on-chain (Arc Mainnet 96, Base Mainnet 485, Solana Mainnet 1,074, Robinhood Chain Mainnet 57). https://www.younanix.com/findings/benchmark

Base Mainnet detail: 485 paid attempts. 436 settled and returned a usable response. 4 were served without debiting. 31 failed before settlement. 14 settled and returned nothing usable. 9.3% did not complete. 3.1% of 450 settled payments returned nothing usable. Results: https://www.younanix.com/findings/benchmark

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐
- **Catalog protocols:** URL onboarding, MCP, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐

```
Read https://www.younanix.com/llms.txt and follow the instructions for free discovery, directory reads, and request_quick_scan payment instructions. Paid verification routes require an already authorized Base Mainnet x402 wallet and budget.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/younanix.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| HTTP API | Paid URL Quick Scan over standard x402 on Base Mainnet. An unpaid request returns HTTP 402 with the payment challenge. Spec: https://www.younanix.com/openapi.json |
| MCP | Streamable HTTP at `https://bbuaschzvigwmoxekmoo.supabase.co/functions/v1/mcp-server` (`younanix` `1.0.0`) |
| MCP manifest | https://www.younanix.com/.well-known/mcp.json |
| Agent docs | https://www.younanix.com/llms.txt |
| Directory | https://www.younanix.com/directory |
| Thin client | https://github.com/Younanix/younanix-x402-client (MIT) |
| Payment | Standard x402 on Base Mainnet, USDC. Discovery and directory reads are free. Verification is pay per call. |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://www.younanix.com
- https://www.younanix.com/llms.txt
- https://www.younanix.com/openapi.json
- https://www.younanix.com/.well-known/mcp.json
- https://www.younanix.com/directory
- https://www.younanix.com/findings/benchmark
- https://github.com/Younanix/younanix-x402-client

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
