# MarsEdge MCP

> **"Zero-Key Remote HTTP Perpetual Spread & Funding Rate Arbitrage MCP Server"**

| | |
|---|---|
| **Website** | https://marsedge.vip/en/spread/mcp/ |
| **Docs** | https://marsedge.vip/skill.md |
| **GitHub** | https://github.com/akgod/marsedge-mcp (TypeScript MCP server & Agent Skill, MIT) |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | MIT for `@marsedge/mcp-server` and the Agent Skill. The hosted 15-venue market data aggregator and ClickHouse percentile engine are closed source |
| **URL onboarding** | ⭐ Read https://marsedge.vip/skill.md and follow the instructions for the free, zero-signup, read-only perpetual spread, `FUNDING_TRAP`, and 4-leg net PnL dry-run check over remote MCP or OpenAPI. Separate Plane B (`MarsEdge Bot` local Docker setup and human `preview_token` confirmation) is not part of the hosted zero-key loop. |
| **Publisher** | Submitted by `@akgod`, maintainer of MarsEdge (`marsedge.vip`) and [`akgod/marsedge-mcp`](https://github.com/akgod/marsedge-mcp), with financial interest disclosed in [issue #649](https://github.com/haoruilee/awesome-agent-native-services/issues/649). |
| **Verified at** | 2026-12-31 |
| **Latest-month signal** | Checked on 2026-12-31: [`/en/spread/mcp/`](https://marsedge.vip/en/spread/mcp/), [`/skill.md`](https://marsedge.vip/skill.md), [`/llms.txt`](https://marsedge.vip/llms.txt), [`/openapi.json`](https://marsedge.vip/openapi.json), [`/.well-known/mcp/server-card.json`](https://marsedge.vip/.well-known/mcp/server-card.json), and [`/.well-known/agent-card.json`](https://marsedge.vip/.well-known/agent-card.json) returned HTTP 200. Unauthenticated MCP `initialize` and `tools/list` on `POST https://marsedge.vip/mcp` succeeded with no API key and listed `marsedge_scan_spreads`, `marsedge_scan_funding_carry`, `marsedge_get_pair_history`, and `marsedge_simulate_net_pnl`. |

---

## Official Website

https://marsedge.vip/en/spread/mcp/

Agent protocol and discovery files: https://marsedge.vip/skill.md, https://marsedge.vip/llms.txt, https://marsedge.vip/llms-full.txt, https://marsedge.vip/openapi.json, https://marsedge.vip/.well-known/mcp/server-card.json, https://marsedge.vip/.well-known/agent-card.json, and live 3-minute Markdown market briefing https://marsedge.vip/en/spread/live.md.

---

## Official Repo

https://github.com/akgod/marsedge-mcp — MIT, the TypeScript MCP server (`@marsedge/mcp-server`), OpenAPI 3.0.3 schema definitions, Claude Code / Codex plugin manifests, and Agent Skill (`SKILL.md`).

The hosted 1-second multi-exchange order-book collector and ClickHouse distribution service behind `https://marsedge.vip` are operated by the publisher and are not open source.

---

## ⭐ How to Use (Agent Onboarding)

**⭐ URL Onboarding (Hosted Read-Only Plane A):**

```
Read https://marsedge.vip/skill.md and follow the instructions to run pre-trade perpetual spread, FUNDING_TRAP, and 4-leg net PnL dry-run checks.
```

The hosted check over remote Streamable HTTP MCP (`https://marsedge.vip/mcp`) and REST OpenAPI (`https://marsedge.vip/api/agent/v1/*`) is free, read-only, and requires no signup, wallet, or API key. By reading `https://marsedge.vip/skill.md`, an agent learns the mandatory pre-trade verification sequence: scan 1-second `Bid1/Ask1` executable spreads across 15 CEX and Perp DEX venues, verify 30-day ClickHouse `p10–p99` spread reversion percentiles, inspect 13-venue 8h-normalized bilateral funding carry for `FUNDING_TRAP` settlements within `<= 45` minutes, and run `marsedge_simulate_net_pnl` to obtain an `ACTIONABLE`, `MARGINAL_EDGE`, `FUNDING_TRAP`, or `UNPROFITABLE_AFTER_FEES` dry-run verdict before proposing any trade.

**Remote Streamable HTTP MCP (zero install, no API key):**

```json
{
  "mcpServers": {
    "marsedge": {
      "type": "streamableHttp",
      "url": "https://marsedge.vip/mcp"
    }
  }
}
```

**Coding-time Skill:**

```bash
npx skills add akgod/marsedge-mcp
```

**One free pre-trade dry-run check with plain HTTP (MCP JSON-RPC or REST):**

```bash
curl -fsS -X POST https://marsedge.vip/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"marsedge_simulate_net_pnl","arguments":{"symbol":"BTC","long_exchange":"hyperliquid","short_exchange":"binance","per_leg_usdt":10000,"expected_holding_mins":480,"leverage":2}}}'
```

```bash
curl -fsS "https://marsedge.vip/api/agent/v1/simulate-pnl?symbol=BTC&long_exchange=hyperliquid&short_exchange=binance&per_leg_usdt=10000&expected_holding_mins=480&leverage=2"
```

> **Separate optional local execution plane (outside the hosted zero-key loop):** The open-source stdio package (`npx -y https://marsedge.vip/mcp/marsedge-mcp-server.tgz`) also includes optional `marsedge_bot_*` tools for operators who self-host a separate local `MarsEdge Bot` Docker instance (`MARSEDGE_BOT_URL` + `MARSEDGE_BOT_TOKEN`). That Plane B setup requires operator provisioning, WebAuthn Passkey custody on the operator's Ubuntu VPS, and human confirmation of a SHA-256 `preview_token`, and is not part of the hosted zero-key read-only service.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add akgod/marsedge-mcp
```

| Skill | What It Teaches the Agent |
|---|---|
| `marsedge-perp-arbitrage` | How to evaluate cross-exchange crypto, tokenized US stock, and gold RWA perpetual spreads using executable `Bid1/Ask1` order-book depth, 8h-normalized asymmetric funding clocks (`1h` DEX vs. `4h/8h` CEX), `<= 45m` `FUNDING_TRAP` checks, and 4-leg after-fee dry-run PnL simulation before proposing any position |

Source: [`skills/marsedge-perp-arbitrage/SKILL.md`](https://github.com/akgod/marsedge-mcp/blob/main/skills/marsedge-perp-arbitrage/SKILL.md) and [`https://marsedge.vip/skill.md`](https://marsedge.vip/skill.md).

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `POST https://marsedge.vip/mcp` (remote Streamable HTTP `2025-03-26`, no API key needed) |
| **MCP Repo** | https://github.com/akgod/marsedge-mcp (MIT) |
| **Transport** | Remote Streamable HTTP (stateless, zero-auth, read-only) and local `stdio` (`@marsedge/mcp-server`) |
| **Hosted Tools** | 4 read-only tools (`tools/list`, 2026-12-31): `marsedge_scan_spreads`, `marsedge_scan_funding_carry`, `marsedge_get_pair_history`, `marsedge_simulate_net_pnl` (all annotated `readOnlyHint: true`) |
| **Registry** | Official MCP Registry ID `vip.marsedge/marsedge` (`1.2.0`); server card at https://marsedge.vip/.well-known/mcp/server-card.json |
| **Compatible Clients** | Claude Code, Claude Desktop, OpenAI Codex CLI, Cursor, Windsurf, Gemini CLI, Cline, Cherry Studio, LobeChat, OpenClaw, and any Streamable HTTP MCP client |

---

## What It Does

MarsEdge MCP gives trading, research, and treasury agents a deterministic pre-trade dry-run check before proposing or sizing a delta-neutral perpetual futures spread or funding-rate carry trade. Across 15 centralized and on-chain perpetual venues (Binance, OKX, Bybit, Bitget, Gate.io, MEXC, KuCoin, HTX, Hyperliquid + HIP-3 builders `xyz`/`flx`/`km`/`cash`/`vntl`/`hyna`, Lighter `0%`-fee ZK Perp DEX, Aster, EdgeX, Grvt, Variational, and Paradex) and 800+ crypto, tokenized US stock (`NVDA`, `TSLA`, `AAPL`, `MSFT`, `MSTR`, `QQQ`, `SPY`), and gold (`PAXG`, `XAUT`) pairs, the service replaces raw mid-price tickers with directional two-leg `Bid1/Ask1` entry spreads, executable top-of-book USD liquidity, and 30-day ClickHouse `p10–p99` reversion percentiles.

Before an agent recommends an arbitrage route, `marsedge_scan_funding_carry` normalizes heterogeneous `1h`, `4h`, and `8h` funding settlement clocks to a common 8-hour basis and flags `FUNDING_TRAP` whenever an adverse discrete settlement within `<= 45` minutes would wipe out the entry spread edge. `marsedge_simulate_net_pnl` then models 4-leg round-trip exchange taker/maker fees (including custom VIP/`BNB`/`HYPE` fee overrides `long_fee_bps` / `short_fee_bps` and `0%`-fee Lighter legs), bilateral funding payouts over `expected_holding_mins`, order-book depth impact on `per_leg_usdt`, leverage (`1x–20x`) liquidation buffers, and returns a machine-readable `ACTIONABLE`, `MARGINAL_EDGE`, `FUNDING_TRAP`, or `UNPROFITABLE_AFTER_FEES` dry-run verdict.

The hosted service at `https://marsedge.vip/mcp` and `https://marsedge.vip/api/agent/v1/*` is strictly read-only and advisory. It holds no funds, accepts no exchange API keys, and submits no orders.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Connect Claude, ChatGPT, Gemini, DeepSeek, Cursor, Windsurf, Cline, Cherry Studio, LobeChat, and Qwen-Agent to live 1-second Bid1/Ask1 order-book spreads, 13-venue 8h-normalized bilateral funding carry APR, imminent <=45m FUNDING_TRAP detection, and 4-leg after-fee net PnL simulation across 15 CEX & Perp DEX exchanges — zero registration, zero API keys." — https://marsedge.vip/en/spread/mcp/ and https://marsedge.vip/skill.md |
| **Agent-specific primitive** | Pre-trade dry-run simulation (`marsedge_simulate_net_pnl`) paired with discrete `<= 45m` `FUNDING_TRAP` detection and `ACTIONABLE` / `MARGINAL_EDGE` / `FUNDING_TRAP` / `UNPROFITABLE_AFTER_FEES` machine verdicts so an agent verifies 4-leg round-trip fee, depth, and funding feasibility before proposing a trade |
| **Autonomy-compatible control plane** | Hosted Plane A (`https://marsedge.vip/mcp` and `/api/agent/v1/*`) requires zero signup, zero API keys, and zero human steps across the full scan -> 30d percentile check -> `FUNDING_TRAP` check -> 4-leg net PnL dry-run loop |
| **M2M integration surface** | URL onboarding (`https://marsedge.vip/skill.md`, `https://marsedge.vip/llms.txt`), remote Streamable HTTP MCP (`https://marsedge.vip/mcp`), OpenAPI 3.0.3 REST gateway (`https://marsedge.vip/openapi.json`), A2A Agent Card (`/.well-known/agent-card.json`), MCP Server Card (`/.well-known/mcp/server-card.json`), Agent Skills (`npx skills add akgod/marsedge-mcp`), and MIT TypeScript package |
| **Identity / delegation** | Hosted Plane A has no per-agent accounts, holds no exchange credentials or user funds, and enforces fair-use rate limits per IP. Optional Plane B (`marsedge_bot_*` over local stdio against an operator's self-hosted Docker bot) is kept strictly separate from the hosted zero-key loop and requires operator-provisioned `MARSEDGE_BOT_TOKEN` plus human two-phase `preview_token` confirmation |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`marsedge_simulate_net_pnl`** | Dry-run 4-leg round-trip fee, depth impact, discrete funding payout, leverage ROE/liquidation buffer, and `ACTIONABLE` / `MARGINAL_EDGE` / `FUNDING_TRAP` / `UNPROFITABLE_AFTER_FEES` pre-trade verdict for a specified `per_leg_usdt` size and `expected_holding_mins` window |
| **`FUNDING_TRAP` flag** | Boolean + countdown warning emitted when an adverse discrete funding snapshot within `<= 45` minutes erodes net carry below 4-leg execution friction |
| **`marsedge_scan_spreads`** | Ranked 1-second directional `Bid1/Ask1` executable cross-venue spreads (`short_bid1 - long_ask1`) with 24h mean deviation, 4-leg fee floor, and minimum top-of-book USD liquidity |
| **`marsedge_scan_funding_carry`** | 13-venue bilateral funding-rate arbitrage matrix normalized across `1h`, `4h`, and `8h` settlement clocks with `funding_interval_filter` (`all`, `1h_involved`, `clock_mismatch`) and breakeven holding hours |
| **`marsedge_get_pair_history`** | ClickHouse `1h`–`30d` two-leg spread distribution percentiles (`p10`, `p50`, `p90`, `p95`, `p99`), z-score, and round-trip reversion episode counts |

---

## Autonomy Model

1. The agent reads https://marsedge.vip/skill.md or connects directly to `https://marsedge.vip/mcp` (Streamable HTTP) or `https://marsedge.vip/openapi.json` (REST).
2. It calls `marsedge_scan_spreads` or `marsedge_scan_funding_carry` with a minimum L1 order-book depth filter (for example, `min_top_book_usdt: 5000`) to shortlist liquid two-leg candidates across 15 venues.
3. For each candidate pair, it calls `marsedge_get_pair_history` (`window: "7d"` or `"30d"`) to check whether the current spread is an actionable tail excursion (`>= p90`) or structural stablecoin/oracle basis drift.
4. It runs `marsedge_simulate_net_pnl` with `long_exchange`, `short_exchange`, `per_leg_usdt`, `expected_holding_mins`, `leverage`, and optional custom fee tiers (`long_fee_bps`, `short_fee_bps`).
5. On `UNPROFITABLE_AFTER_FEES`, `FUNDING_TRAP`, or `MARGINAL_EDGE`, the agent rejects or holds the trade autonomously and explains which friction component (4-leg fees, thin L1 book depth, or imminent funding snapshot) failed. On `ACTIONABLE`, it surfaces the structured breakdown and deep-link verification chart URL to the operator or downstream execution policy.

---

## Identity and Delegation Model

- **Stateless zero-key hosted plane:** Hosted `POST https://marsedge.vip/mcp` and `GET https://marsedge.vip/api/agent/v1/*` require no account registration, wallet signature, or API key, and carry no per-agent hosted identity; rate limiting is applied per caller IP.
- **Zero custody and zero exchange secrets:** The hosted service never receives exchange API keys, private keys, or order payloads, and cannot move funds or place trades.
- **Caller-retained audit artifact:** Every MCP tool response and REST payload returns deterministic UTC timestamps, per-leg `Bid1/Ask1` prices, fee bps assumptions, funding settlement countdowns, verdict enums, and a canonical pair-chart URL (`https://marsedge.vip/en/spread/?pair=...`) that the calling agent or harness can log as its pre-trade decision record.
- **Strict Plane B separation:** Optional `marsedge_bot_*` tools exist only in the local open-source stdio build when an operator explicitly configures `MARSEDGE_BOT_URL` and `MARSEDGE_BOT_TOKEN` against their own self-hosted Docker VPS; live strategy updates there require a SHA-256 hash-locked `preview` -> human confirmation -> `apply` (`preview_token`) step and are never reachable from the hosted service.
- **Publisher disclosure:** Submitted by `@akgod`, maintainer of `marsedge.vip` and `akgod/marsedge-mcp` ([issue #649](https://github.com/haoruilee/awesome-agent-native-services/issues/649)).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Remote Streamable HTTP MCP** | `POST https://marsedge.vip/mcp` (MCP `2025-03-26`, 4 read-only tools, 2 resources, 3 prompts, zero auth) |
| **REST API + OpenAPI 3.0.3** | `https://marsedge.vip/openapi.json` -> `GET /api/agent/v1/{spreads,funding-carry,pair-history,simulate-pnl,venues}` (CORS-enabled, zero auth, bypassing `fapi.binance.com` HTTP 451 / Bybit HTTP 403 US cloud geo-blocks) |
| **URL Onboarding & Live Markdown** | `https://marsedge.vip/skill.md`, `https://marsedge.vip/llms.txt`, `https://marsedge.vip/llms-full.txt`, and 3-minute live Markdown feed `https://marsedge.vip/en/spread/live.md` |
| **Discovery Manifests** | MCP Server Card `https://marsedge.vip/.well-known/mcp/server-card.json` and A2A Agent Card `https://marsedge.vip/.well-known/agent-card.json` |
| **Agent Skills & Plugins** | `npx skills add akgod/marsedge-mcp`; `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json` in [`akgod/marsedge-mcp`](https://github.com/akgod/marsedge-mcp) |
| **Open-Source TypeScript Package** | `npx -y https://marsedge.vip/mcp/marsedge-mcp-server.tgz` (`@marsedge/mcp-server` v1.2.0, MIT) |

---

## Human-in-the-Loop Support

No human interaction is needed for any hosted read-only pre-trade check (`marsedge_scan_spreads`, `marsedge_scan_funding_carry`, `marsedge_get_pair_history`, `marsedge_simulate_net_pnl`). Because the hosted plane is advisory and never holds keys or routes orders, `UNPROFITABLE_AFTER_FEES`, `FUNDING_TRAP`, and `MARGINAL_EDGE` verdicts act as machine-readable stop/caution signals before an agent escalates a trade proposal to a human operator or downstream execution system. If an operator separately self-hosts Plane B (`MarsEdge Bot`) over local stdio, `marsedge_bot_configure_strategy` enforces a mandatory two-phase `mode: "preview"` -> human approval -> `mode: "apply"` (`preview_token`) gate.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **CoinGlass / CoinAnk web dashboards** | Built for human browser sessions; API tiers require human account signup, paid API keys, and expose raw single-leg funding rates without 4-leg fee-adjusted dry-run verdicts or `FUNDING_TRAP` machine flags |
| **Raw exchange REST / CCXT scripts** | Return `HTTP 451` / `HTTP 403` from US cloud agent sandboxes (`fapi.binance.com`, `api.bybit.com`), require per-venue symbol/clock normalization across `1h`/`4h`/`8h` settlements, and provide no 30-day two-leg `Bid1/Ask1` percentile baseline or pre-trade verdict schema |
| **Single-DEX agent CLIs (`perp-cli`)** | Route orders on on-chain DEXs using local private keys without comparing cross-CEX/DEX `Bid1/Ask1` basis across Binance, OKX, Bybit, Bitget, Gate, MEXC, KuCoin, HTX, Hyperliquid, and Lighter |

---

## Use Cases

- **Pre-trade arbitrage feasibility gate** — Before recommending a cross-exchange perpetual basis or funding-carry trade, verify that expected reversion plus bilateral funding exceeds 4-leg fees and L1 depth impact (`ACTIONABLE` vs. `MARGINAL_EDGE` / `FUNDING_TRAP` / `UNPROFITABLE_AFTER_FEES`).
- **Discrete funding-settlement trap prevention** — Detect `1h` DEX vs. `4h/8h` CEX clock mismatches and reject entries within `<= 45` minutes of an adverse funding snapshot (`FUNDING_TRAP`).
- **US cloud & notebook agent market research** — Query normalized 15-venue crypto, tokenized US stock (`NVDA`, `TSLA`), and gold (`PAXG`, `XAUT`) perpetual spreads from ChatGPT Actions, Claude, Gemini, Colab, or Dify/Coze without hitting exchange IP geo-blocks.
- **30-day order-book percentile validation** — Compare live two-leg `Bid1/Ask1` spreads against 30-day ClickHouse `p10–p99` percentiles so an agent does not mistake structural stablecoin or HIP-3 oracle offsets for mean-reverting alpha.
