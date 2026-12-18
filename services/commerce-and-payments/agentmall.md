# AgentMall

> **"One API for your personal agent to search, build a basket and check out at real stores, with spending limits and vaulted credentials."**

| | |
|---|---|
| **Website** | https://getagentmall.com |
| **Docs** | https://getagentmall.com/SKILL.md |
| **GitHub** | No public repository listed. |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **Latest-month signal** | Checked 2026-12-18: [getagentmall.com](https://getagentmall.com), [getagentmall.com/SKILL.md](https://getagentmall.com/SKILL.md), and [console.getagentmall.com](https://console.getagentmall.com) return HTTP 200. `POST https://mcp.getagentmall.com` and `GET https://api.getagentmall.com/v1/merchants` return HTTP 401 `{"error":{"code":"unauthorized","message":"API key required. Send Authorization: Bearer <key>.","api_version":"2026-12-07"}}`. |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://getagentmall.com

---

## Official Repo

No public source repository is published; AgentMall is a hosted API and MCP service documented via [`https://getagentmall.com/SKILL.md`](https://getagentmall.com/SKILL.md) and its companion `/skill/*.md` guides.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP / REST API with Agent Skill ⚠️ — a person signs up once at `https://console.getagentmall.com` to mint a sandbox (`am_test_...`) or live (`am_live_...`) API key and provides an `X-Shopper-Id`.

**Quickest verified path:**

```bash
claude mcp add --transport http agentmall https://mcp.getagentmall.com \
  --header "Authorization: Bearer YOUR_KEY" \
  --header "X-Shopper-Id: shp_demo"
```

Or follow `https://getagentmall.com/SKILL.md` to test the full flow against six simulated stores (`albertsons`, `freshdirect`, `ocado`, `target`, `bestbuy`, `wegmans`) using an `am_test_` key before switching to `am_live_`.

---

## Agent Skills

**Status:** ✅ Available at [`https://getagentmall.com/SKILL.md`](https://getagentmall.com/SKILL.md)

The `SKILL.md` bundle links six focused markdown reference guides:
- [`flows.md`](https://www.getagentmall.com/skill/flows.md) — worked call-by-call checkout and reorder flows
- [`workflows.md`](https://www.getagentmall.com/skill/workflows.md) — polling, multi-shopper backends, idempotency, budgets
- [`triggers.md`](https://www.getagentmall.com/skill/triggers.md) — deterministic sandbox triggers for testing error/question states
- [`errors.md`](https://www.getagentmall.com/skill/errors.md) — error and failure code actions
- [`checklist.md`](https://www.getagentmall.com/skill/checklist.md) — pre-live sandbox test plan
- [`examples.md`](https://www.getagentmall.com/skill/examples.md) — TypeScript and Python client loops

---

## MCP

**Status:** ✅ Available (remote Streamable HTTP)

| Detail | Value |
|---|---|
| **Endpoint** | `https://mcp.getagentmall.com` |
| **Transport** | Streamable HTTP |
| **Auth** | `Authorization: Bearer <am_test_ or am_live_ key>` + `X-Shopper-Id: <shopper_id>` |
| **Tools** | `list_merchants`, `search`, `buy`, `get_purchase`, `respond` |
| **Compatible Clients** | Claude Code, Cursor, any Streamable HTTP MCP client |

---

## What It Does

AgentMall is a commerce execution API and remote MCP server built for personal AI agents to search products, build baskets, and check out at real retail stores (such as Target, Best Buy, Albertsons, FreshDirect, Ocado, and Wegmans) without forcing the agent to drive brittle retail browser checkouts directly.

Every purchase runs asynchronously in the background via five core operations (`list_merchants`, `search`, `buy`, `get_purchase`, `respond`). Whenever a checkout hits a real-world blocker or decision — `sign_in`, `sign_in_code`, `card`, `approve`, `ship_to`, `choose`, `unavailable`, `cart`, `not_added` — the purchase pauses cleanly and emits structured questions that the agent reads with `get_purchase` and answers via `respond` (or hands a link directly to the shopper). Identical code runs against simulated stores under `am_test_` keys and real merchants under `am_live_` keys.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Title & description: *"AgentMall: Reliable commerce execution for personal agents"* / *"One API for your personal agent to search, build a basket and check out at real stores, with spending limits and vaulted credentials."* ([getagentmall.com](https://getagentmall.com), [SKILL.md](https://getagentmall.com/SKILL.md)) |
| **Agent-specific primitive** | Asynchronous purchase state machine (`buy` → `get_purchase` → `respond`) that pauses and surfaces typed interactive questions (`sign_in_code`, `approve`, `choose`, `unavailable`, `card`, `ship_to`); parity `am_test_` sandbox with deterministic status triggers (`triggers.md`) |
| **Autonomy-compatible control plane** | Agents search merchants, submit orders, poll status, handle substitutions/retries, and complete reorders autonomously within spending limits while pausing only for explicit shopper inputs (`approve`, `card`, `sign_in_code`) |
| **M2M integration surface** | Remote Streamable HTTP MCP (`https://mcp.getagentmall.com`), REST API (`POST https://api.getagentmall.com/v1/<operation>`), TypeScript/Python examples, and structured `SKILL.md` + `/skill/*.md` guides |
| **Identity / delegation** | Every call separates the caller's API key (`Authorization: Bearer`) from the end user via `X-Shopper-Id` (purchases can only be read or answered by the `X-Shopper-Id` that started them), with vaulted credentials and spending limits |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`list_merchants` & `search`** | Discover supported stores and query real-time store inventory |
| **`buy`** | Initiates an asynchronous background purchase with idempotency and budget context |
| **`get_purchase`** | Polls purchase status and retrieves structured blocking questions (`sign_in`, `sign_in_code`, `card`, `approve`, `ship_to`, `choose`, `unavailable`, `cart`, `not_added`) |
| **`respond`** | Submits structured answers (or surfaces a shopper link) to unblock and resume checkout |
| **Dual-mode keys (`am_test_` / `am_live_`)** | Run full integration tests and failure triggers against 6 simulated stores with zero real money before flipping to `am_live_` |

---

## Autonomy Model

```
Person creates API key at console.getagentmall.com and configures X-Shopper-Id
    ↓
Agent searches products via `list_merchants` and `search`
    ↓
Agent submits order with `buy` and polls `get_purchase`
    ↓
If checkout needs a 2FA code, card, address, substitution, or approval, AgentMall pauses with a typed question
    ↓
Agent answers via `respond` (or forwards the shopper link) and purchase completes
```

---

## Identity and Delegation Model

- **Caller vs. shopper separation**: Calls authenticate the agent/app with `Authorization: Bearer <key>` and isolate each end user's orders, carts, and vaulted payment/merchant credentials behind `X-Shopper-Id` (`shp_demo` for single-user setups, per-user IDs for multi-shopper backends).
- **Order isolation**: `get_purchase` and `respond` reject calls whose `X-Shopper-Id` does not match the shopper who initiated the purchase.
- **Spending & credential guardrails**: Credentials remain vaulted rather than exposed to the model context, and purchases enforce configured spending limits and explicit `approve` prompts.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Remote Streamable HTTP at `https://mcp.getagentmall.com` (requires `Authorization` + `X-Shopper-Id`) |
| REST API | `POST https://api.getagentmall.com/v1/{list_merchants,search,buy,get_purchase,respond}` (15 req/sec per key) |
| Agent Skills | `https://getagentmall.com/SKILL.md` + `/skill/{flows,workflows,triggers,errors,checklist,examples}.md` |

---

## Human-in-the-Loop Support

A person mints the key in the console once, sets spending limits, and is only interrupted during checkout when a merchant step genuinely requires human input (`sign_in_code`, `card`, `approve`, item `choose` / `unavailable`), handled via `respond` or a shopper handoff link.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Raw browser automation on retail sites** | Breaks on anti-bot walls, CAPTCHAs, dynamic carts, and checkout flows without a structured `get_purchase`/`respond` state machine or `am_test_` sandbox |
| **Generic payment APIs (Stripe)** | Process merchant-side charges rather than executing multi-merchant consumer shopping baskets and retail checkouts on a shopper's behalf |
| **Static product-feed APIs** | Return catalog listings for humans to click through rather than completing authenticated end-to-end purchases |

---

## Use Cases

- **Personal shopping & grocery reorders** — compare prices across stores and place recurring grocery or household orders with approval gates
- **Agent backend commerce** — embed multi-shopper `X-Shopper-Id` purchasing inside chat assistants with deterministic sandbox CI tests (`am_test_`)
- **Multi-merchant basket execution** — coordinate purchases across multiple retailers while handling out-of-stock substitutions and shipping choices programmatically
