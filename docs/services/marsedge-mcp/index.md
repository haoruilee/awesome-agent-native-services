---
title: "MarsEdge MCP | Agent-Native Services"
service_name: "MarsEdge MCP"
description: "Zero-Key Remote HTTP Perpetual Spread & Funding Rate Arbitrage MCP Server"
permalink: /services/marsedge-mcp/
page_kind: service
service_slug: "marsedge-mcp"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/marsedge-mcp.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/marsedge-mcp.md"
tagline: "Zero-Key Remote HTTP Perpetual Spread & Funding Rate Arbitrage MCP Server"
verified_at: "2026-12-31"
website: "https://marsedge.vip/en/spread/mcp/"
repository: "https://github.com/akgod/marsedge-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT for @marsedge/mcp-server and the Agent Skill. The hosted 15-venue market data aggregator and ClickHouse percentile engine are closed source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · A2A · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-31</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://marsedge.vip/en/spread/mcp/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://marsedge.vip/skill.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/akgod/marsedge-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/marsedge-mcp.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

MarsEdge MCP gives trading, research, and treasury agents a deterministic pre-trade dry-run check before proposing or sizing a delta-neutral perpetual futures spread or funding-rate carry trade. Across 15 centralized and on-chain perpetual venues (Binance, OKX, Bybit, Bitget, Gate.io, MEXC, KuCoin, HTX, Hyperliquid + HIP-3 builders `xyz`/`flx`/`km`/`cash`/`vntl`/`hyna`, Lighter `0%`-fee ZK Perp DEX, Aster, EdgeX, Grvt, Variational, and Paradex) and 800+ crypto, tokenized US stock (`NVDA`, `TSLA`, `AAPL`, `MSFT`, `MSTR`, `QQQ`, `SPY`), and gold (`PAXG`, `XAUT`) pairs, the service replaces raw mid-price tickers with directional two-leg `Bid1/Ask1` entry spreads, executable top-of-book USD liquidity, and 30-day ClickHouse `p10–p99` reversion percentiles.

Before an agent recommends an arbitrage route, `marsedge_scan_funding_carry` normalizes heterogeneous `1h`, `4h`, and `8h` funding settlement clocks to a common 8-hour basis and flags `FUNDING_TRAP` whenever an adverse discrete settlement within `<= 45` minutes would wipe out the entry spread edge. `marsedge_simulate_net_pnl` then models 4-leg round-trip exchange taker/maker fees (including custom VIP/`BNB`/`HYPE` fee overrides `long_fee_bps` / `short_fee_bps` and `0%`-fee Lighter legs), bilateral funding payouts over `expected_holding_mins`, order-book depth impact on `per_leg_usdt`, leverage (`1x–20x`) liquidation buffers, and returns a machine-readable `ACTIONABLE`, `MARGINAL_EDGE`, `FUNDING_TRAP`, or `UNPROFITABLE_AFTER_FEES` dry-run verdict.

The hosted service at `https://marsedge.vip/mcp` and `https://marsedge.vip/api/agent/v1/*` is strictly read-only and advisory. It holds no funds, accepts no exchange API keys, and submits no orders.

---

## Agent-facing interfaces

- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, A2A, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

```
Read https://marsedge.vip/skill.md and follow the instructions to run pre-trade perpetual spread, FUNDING_TRAP, and 4-leg net PnL dry-run checks.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/marsedge-mcp.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Remote Streamable HTTP MCP** | `POST https://marsedge.vip/mcp` (MCP `2025-03-26`, 4 read-only tools, 2 resources, 3 prompts, zero auth) |
| **REST API + OpenAPI 3.0.3** | `https://marsedge.vip/openapi.json` -> `GET /api/agent/v1/{spreads,funding-carry,pair-history,simulate-pnl,venues}` (CORS-enabled, zero auth, bypassing `fapi.binance.com` HTTP 451 / Bybit HTTP 403 US cloud geo-blocks) |
| **URL Onboarding & Live Markdown** | `https://marsedge.vip/skill.md`, `https://marsedge.vip/llms.txt`, `https://marsedge.vip/llms-full.txt`, and 3-minute live Markdown feed `https://marsedge.vip/en/spread/live.md` |
| **Discovery Manifests** | MCP Server Card `https://marsedge.vip/.well-known/mcp/server-card.json` and A2A Agent Card `https://marsedge.vip/.well-known/agent-card.json` |
| **Agent Skills & Plugins** | `npx skills add akgod/marsedge-mcp`; `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json` in [`akgod/marsedge-mcp`](https://github.com/akgod/marsedge-mcp) |
| **Open-Source TypeScript Package** | `npx -y https://marsedge.vip/mcp/marsedge-mcp-server.tgz` (`@marsedge/mcp-server` v1.2.0, MIT) |

---

## Verification

Last verified **2026-12-31**.

Sources:
- https://marsedge.vip/en/spread/mcp/
- https://marsedge.vip/skill.md
- https://marsedge.vip/llms.txt
- https://marsedge.vip/openapi.json
- https://marsedge.vip/.well-known/mcp/server-card.json
- https://marsedge.vip/.well-known/agent-card.json
- https://marsedge.vip/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
