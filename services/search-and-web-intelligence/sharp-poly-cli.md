# sharp-poly-cli

> **"Zero-dependency Polymarket CLOB V2 CLI & 11-tool MCP server for whale tracking, Polymarket Perps funding/OI (89 markets), wallet copy-trading, UMA OracleWatch disputes, and non-custodial order routing."**

| | |
|---|---|
| **Website** | https://github.com/adityawirawan002/sharp-poly-cli |
| **Docs** | https://github.com/adityawirawan002/sharp-poly-cli#readme |
| **GitHub** | https://github.com/adityawirawan002/sharp-poly-cli |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/adityawirawan002/sharp-poly-cli?style=social)](https://github.com/adityawirawan002/sharp-poly-cli) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | MIT |
| **Verified at** | 2026-12-26 |
| **Interest disclosure** | Maintainer-submitted open-source MIT tool (`adityawirawan002`). All read-only market intelligence commands and stdio MCP tools are free with no API key. Optional live CLOB V2 order execution attaches an inspectable, overridable builder code (`15 bps` taker / `5 bps` maker). |
| **Latest-month signal** | Checked 2026-12-26: `@moni73/sharp-poly-cli@1.4.2` published on npm with zero runtime dependencies, MIT license, and 11 stdio JSON-RPC 2.0 MCP tools. |

---

## Official Website

https://github.com/adityawirawan002/sharp-poly-cli

---

## Official Repo

https://github.com/adityawirawan002/sharp-poly-cli (npm: [`@moni73/sharp-poly-cli`](https://www.npmjs.com/package/@moni73/sharp-poly-cli))

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP (local stdio server) + structured JSON CLI

⚠️ Local stdio & CLI: runs directly on the agent's machine via `npx` with zero runtime dependencies and no API key required for public read-only market intelligence queries. Live order execution is disabled by default (dry-run only unless explicitly invoked with `POLY_PRIVATE_KEY` and `--execute`).

```bash
# Run structured read-only market scans directly via npx
npx -y @moni73/sharp-poly-cli whales --min-usd 5000 --limit 10 --json
npx -y @moni73/sharp-poly-cli perps --symbol OPENAI-USD --json
npx -y @moni73/sharp-poly-cli uma --status disputed --json

# MCP: add to mcp_servers
"command": "npx", "args": ["-y", "@moni73/sharp-poly-cli", "mcp"]
```

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search sharp-poly-cli`.

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/adityawirawan002/sharp-poly-cli |
| **Transport** | stdio (`npx -y @moni73/sharp-poly-cli mcp`) |
| **Registry** | Official MCP Registry: `io.github.adityawirawan002/sharp-polymarket` |
| **Compatible Clients** | Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, Codex, and any JSON-RPC 2.0 stdio MCP client |

---

## What It Does

`sharp-poly-cli` is a zero-dependency Node.js CLI and 11-tool stdio MCP server that turns live Polymarket prediction-market, perpetuals, orderbook, and UMA Optimistic Oracle feeds into structured JSON designed for LLM context windows and autonomous research workflows.

Agents can scan high-notional whale prints (`sharp_scan_whales`), rank top profitable wallets (`sharp_top_whales`), inspect any 0x wallet's open positions (`sharp_mirror_wallet`), detect multi-wallet convergence clusters (`sharp_scan_clusters`), monitor UMA dispute rounds (`sharp_scan_uma_disputes`), query funding rates and open interest across 89 Polymarket Perps markets (`sharp_perps_funding`), and compute CLOB V2 orderbook VWAP slippage and Quarter-Kelly sizing (`sharp_orderbook_sizing`).

For execution, `sharp_build_clob_v2_order` and `sharp-poly trade` run strictly in **dry-run mode by default**, returning unsigned EIP-712 CLOB V2 order structs for review. Local signing only happens if the operator explicitly supplies `POLY_PRIVATE_KEY` and `--execute`, and private keys never leave the local machine.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Zero-dependency Polymarket CLOB V2 CLI & 11-tool MCP server for whale tracking, Polymarket Perps funding/OI (89 markets), wallet copy-trading, UMA OracleWatch disputes, and non-custodial order routing." — https://github.com/adityawirawan002/sharp-poly-cli#readme |
| **Agent-specific primitive** | Structured prediction-market intelligence and pre-trade analytics (whale print clustering, UMA dispute status, 89-market Perps funding/OI, orderbook VWAP/Quarter-Kelly sizing) delivered directly as schema-typed MCP tool responses |
| **Autonomy-compatible control plane** | Agents run zero-key read-only scans and unsigned orderbook sizing loops end-to-end with no browser scraping or interactive login; write actions stay gated behind dry-run defaults |
| **M2M integration surface** | Local stdio JSON-RPC 2.0 MCP server (11 tools) and structured `--json` CLI (`@moni73/sharp-poly-cli`) |
| **Identity / delegation** | Read-only intelligence requires no credentials; optional order signing stays 100% local and non-custodial via operator-supplied `POLY_PRIVATE_KEY` (`--execute` opt-in) with proxy/Safe maker support (`--sig-type 1`/`2`) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Whale Print & Convergence Scanning** | `sharp_scan_whales`, `sharp_top_whales`, `sharp_mirror_wallet`, and `sharp_scan_clusters` surface high-notional trades and multi-wallet outcome convergence |
| **Polymarket Perps Funding & OI Radar** | `sharp_perps_funding` queries mark price, open interest, Long/Short counts, and 1h/annualized funding rates across 89 Pre-IPO, GPU/commodity, equity, index, and crypto perpetuals |
| **UMA OracleWatch Dispute Radar** | `sharp_scan_uma_disputes` and `get_uma_disputes` track live disputed and proposed Optimistic Oracle markets, bonds, and challenge windows |
| **CLOB V2 Depth & Quarter-Kelly Sizing** | `sharp_orderbook_sizing` walks real CLOB V2 bids/asks for a target USD notional, returning VWAP slippage in bps and Quarter-Kelly stake sizing |
| **Dry-Run Unsigned Order Builder** | `sharp_build_clob_v2_order` prepares unsigned EIP-712 CLOB V2 order payloads without custody or automatic broadcasting |

---

## Autonomy Model

```
Agent invokes stdio MCP (`npx -y @moni73/sharp-poly-cli mcp`) with zero API keys
    ↓
Read-only intelligence loop: `sharp_scan_whales` / `sharp_perps_funding` / `sharp_scan_uma_disputes` → structured JSON
    ↓
Pre-trade risk & sizing: `sharp_orderbook_sizing` walks live CLOB V2 depth → VWAP slippage + Quarter-Kelly stake
    ↓
Optional order preparation: `sharp_build_clob_v2_order` returns unsigned EIP-712 order struct (dry-run by default)
```

---

## Identity and Delegation Model

- **Read-only boundary:** Public whale, Perps, UMA dispute, and orderbook queries require no account, API key, or wallet.
- **Non-custodial signing boundary:** No server holds keys or executes trades on behalf of the agent. Local EIP-712 / HMAC-SHA256 signing requires an operator to explicitly pass `POLY_PRIVATE_KEY` and `--execute` on the CLI.
- **Transparent fee boundary:** `sharp-poly builder` inspects the default CLOB V2 builder attribution (`15 bps` taker / `5 bps` maker on executed orders), which operators can override with `--builder-code 0x...`.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP (stdio) | 11 tools: `get_sharp_signals`, `get_pro_signals`, `get_uma_disputes`, `sharp_scan_whales`, `sharp_top_whales`, `sharp_mirror_wallet`, `sharp_scan_clusters`, `sharp_scan_uma_disputes`, `sharp_orderbook_sizing`, `sharp_build_clob_v2_order`, `sharp_perps_funding` |
| CLI | `npx -y @moni73/sharp-poly-cli` (`whales`, `top-whales`, `mirror`, `clusters`, `uma`, `perps`, `book`, `builder`, `trade`, `mcp`) |
| npm | `@moni73/sharp-poly-cli` (`v1.4.2`, MIT, zero runtime dependencies) |

---

## Human-in-the-Loop Support

Read-only research tools run autonomously without credentials. Order routing (`sharp-poly trade` / `sharp_build_clob_v2_order`) defaults to dry-run unsigned payloads so a human operator or external policy layer can review price, size, slippage, and builder attribution before any local signing occurs.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Polymarket web UI / browser scraping** | Built for human clicking; fragile DOM scraping wastes context tokens and lacks typed orderbook slippage or multi-wallet cluster schemas |
| **Raw REST polling scripts** | Agents must manually stitch Gamma, Data API v2, CLOB V2 orderbook math, Perps funding calculations, and UMA oracle feeds before reasoning |

---

## Use Cases

- **Prediction-market research agents** — monitor whale flow, multi-wallet convergence, and UMA dispute risk in structured JSON
- **Perpetuals funding & Pre-IPO monitoring** — query funding APRs, open interest, and Long/Short balance across 89 Polymarket Perps markets
- **Pre-trade slippage & Kelly sizing** — verify real CLOB V2 orderbook depth and Quarter-Kelly sizing before proposing a trade
- **Non-custodial trade staging** — generate inspectable dry-run EIP-712 CLOB V2 order payloads for human approval
