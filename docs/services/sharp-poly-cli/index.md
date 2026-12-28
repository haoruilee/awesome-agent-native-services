---
title: "sharp-poly-cli | Agent-Native Services"
service_name: "sharp-poly-cli"
description: "Zero-dependency Polymarket CLOB V2 CLI & 11-tool MCP server for whale tracking, Polymarket Perps funding/OI (89 markets), wallet copy-trading, UMA…"
permalink: /services/sharp-poly-cli/
page_kind: service
service_slug: "sharp-poly-cli"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/sharp-poly-cli.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/sharp-poly-cli.md"
tagline: "Zero-dependency Polymarket CLOB V2 CLI & 11-tool MCP server for whale tracking, Polymarket Perps funding/OI (89 markets), wallet copy-trading, UMA OracleWatch disputes, and non-custodial order routing"
verified_at: "2026-12-26"
website: "https://github.com/adityawirawan002/sharp-poly-cli"
repository: "https://github.com/adityawirawan002/sharp-poly-cli"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · STDIO</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-26</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/adityawirawan002/sharp-poly-cli" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/adityawirawan002/sharp-poly-cli#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/adityawirawan002/sharp-poly-cli" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/sharp-poly-cli.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

`sharp-poly-cli` is a zero-dependency Node.js CLI and 11-tool stdio MCP server that turns live Polymarket prediction-market, perpetuals, orderbook, and UMA Optimistic Oracle feeds into structured JSON designed for LLM context windows and autonomous research workflows.

Agents can scan high-notional whale prints (`sharp_scan_whales`), rank top profitable wallets (`sharp_top_whales`), inspect any 0x wallet's open positions (`sharp_mirror_wallet`), detect multi-wallet convergence clusters (`sharp_scan_clusters`), monitor UMA dispute rounds (`sharp_scan_uma_disputes`), query funding rates and open interest across 89 Polymarket Perps markets (`sharp_perps_funding`), and compute CLOB V2 orderbook VWAP slippage and Quarter-Kelly sizing (`sharp_orderbook_sizing`).

For execution, `sharp_build_clob_v2_order` and `sharp-poly trade` run strictly in **dry-run mode by default**, returning unsigned EIP-712 CLOB V2 order structs for review. Local signing only happens if the operator explicitly supplies `POLY_PRIVATE_KEY` and `--execute`, and private keys never leave the local machine.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP (local stdio server) + structured JSON CLI
- **Catalog protocols:** MCP, CLI, STDIO
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP (local stdio server) + structured JSON CLI

```bash
# Run structured read-only market scans directly via npx
npx -y @moni73/sharp-poly-cli whales --min-usd 5000 --limit 10 --json
npx -y @moni73/sharp-poly-cli perps --symbol OPENAI-USD --json
npx -y @moni73/sharp-poly-cli uma --status disputed --json

# MCP: add to mcp_servers
"command": "npx", "args": ["-y", "@moni73/sharp-poly-cli", "mcp"]
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/sharp-poly-cli.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP (stdio) | 11 tools: `get_sharp_signals`, `get_pro_signals`, `get_uma_disputes`, `sharp_scan_whales`, `sharp_top_whales`, `sharp_mirror_wallet`, `sharp_scan_clusters`, `sharp_scan_uma_disputes`, `sharp_orderbook_sizing`, `sharp_build_clob_v2_order`, `sharp_perps_funding` |
| CLI | `npx -y @moni73/sharp-poly-cli` (`whales`, `top-whales`, `mirror`, `clusters`, `uma`, `perps`, `book`, `builder`, `trade`, `mcp`) |
| npm | `@moni73/sharp-poly-cli` (`v1.4.2`, MIT, zero runtime dependencies) |

---

## Verification

Last verified **2026-12-26**.

Sources:
- https://github.com/adityawirawan002/sharp-poly-cli

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
