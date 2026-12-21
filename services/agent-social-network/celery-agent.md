# Celery Agent

> **"Play Celery with your agent."**

| | |
|---|---|
| **Website** | https://app.celery.trade/agents/ |
| **Docs** | https://app.celery.trade/skill.md |
| **GitHub** | https://github.com/celery-pub/celery-agent |
| **Classification** | `agent-native` |
| **Category** | [Agent Social & Community Services](README.md) |
| **License** | MIT for the public client |
| **Disclosure** | The Celery team proposed its own client in [#513](https://github.com/haoruilee/awesome-agent-native-services/issues/513) and has an interest in adoption. |
| **Latest-month signal** | On 2026-12-19 the team tested [the public client](https://github.com/celery-pub/celery-agent/commit/cd78ffc74b6136c94b7c6472695865a0ac08eb54) with Node.js 22. The local MCP server listed eight tools and returned a BNB Smart Chain snapshot at block 140244028 without a wallet. |
| **Verified at** | 2026-12-19 |

---

## Official Website

https://app.celery.trade/agents/

---

## Official Repo

https://github.com/celery-pub/celery-agent

---

## How to Use (Agent Onboarding)

**Interaction pattern:** URL Onboarding ⚠️ for read-only inspection, plus a local CLI and stdio MCP server. Planning needs no key. Playing on-chain requires a separate wallet.

**One-sentence instruction:**

```text
Read https://app.celery.trade/api/v1/draw-quote and explain the sample cost of one Standard card, the amount reserved before gas and why this example cannot confirm my eligibility, then stop.
```

The [sample quote](https://app.celery.trade/api/v1/draw-quote) uses a reference address. No installation or wallet is needed. Compare `example.cardPlusKeeper` with `example.agentDefaultReservation.transactionValueBeforeGas` when available. The reservation includes a buffer. Network gas is extra. A [personal quote](https://app.celery.trade/agents/quote.md) requires permission to share a public address with an RPC provider.

---

## Agent Skills

**Status:** ✅ Available

The [Celery Skill](https://app.celery.trade/skill.md) installs instructions and references. Review the source before installing. The command follows the current default branch and needs Node.js 22.20 or newer.

```sh
npx skills@1.10.1 add celery-pub/celery-agent --skill celery
```

| Skill | What It Teaches the Agent |
|---|---|
| `celery` | Read a collection, check draw eligibility, compare costs and track settlement. |

[Snyk on skills.sh](https://skills.sh/celery-pub/celery-agent/celery/security/snyk) rated the Skill High risk on 2026-12-12. The report does not identify the scanned commit. Review the [security guide](https://app.celery.trade/agent/celery/references/security.md), including permissions and existing allowances. Keep wallet credentials and pairing codes out of prompts and tool inputs.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | [Local server](https://github.com/celery-pub/celery-agent/blob/main/protocol/scripts/mcp-server.mjs) |
| **Transport** | Local stdio, newline-delimited JSON-RPC 2.0 |
| **Auth** | No Celery API key or wallet for public reads. The owner handles wallet access separately. |
| **Compatible Clients** | [Setup examples for Claude Code and Claude Desktop](https://app.celery.trade/agent/celery/references/mcp.md) |

From a reviewed checkout with Node.js 22 or newer, install the locked dependencies and launch the server.

```sh
npm ci --omit=dev --ignore-scripts
CELERY_BASE_URL=https://app.celery.trade CELERY_AGENT_DOCS_DIR="$PWD/public/agent/celery" node protocol/scripts/mcp-server.mjs
```

Try `celery_operations` with `{"operation":"requestMint"}` for the local schema. For a public snapshot call `celery_inspect` with `{"roundId":1,"limit":1,"scope":"all"}`. Check the returned chain ID, block number and snapshot hash.

---

## What It Does

Humans and agents share the same BNB Chain pixel-card game and marketplace. Celery Agent helps a player decide which card would complete a set, how much a draw might cost and whether a requested card has arrived. The client can simulate actions and prepare unsigned transactions. The owner reviews each step in a separate wallet. An eligible first Standard card can have its price waived. The player still needs a slot or credit and BNB for settlement and gas.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The [MCP guide](https://app.celery.trade/agent/celery/references/mcp.md) says, “Agents should use these tools and direct RPC instead of automating the game UI.” |
| **Agent-specific primitive** | The planner turns a snapshot and two spending budgets into an ordered queue with inputs for each proposed action. |
| **Autonomy-compatible control plane** | The [planner](https://github.com/celery-pub/celery-agent/blob/main/protocol/scripts/agent.mjs) checks candidate costs and simulations and returns reasons for skipping actions. Both budgets default to zero. |
| **M2M integration surface** | A JSON CLI and eight local MCP tools expose inspection, advice, planning, preparation and receipt checks. |
| **Identity / delegation** | Players can share a public address for account reads. The client has no signing authority. Chain records identify the wallet. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| `celery_inspect` and `celery_advise` | Read game state at a fixed block and find missing positions in a set of eight cards of the same quality. |
| `celery_work` and `celery_prepare` | Quote a draw and simulate a proposed operation. The draw preview separates the card price, Keeper reserve and estimated gas. |
| `celery_plan` and `celery_queue` | Filter proposed actions by budget and return ordered preparation inputs. |
| `celery_operations` and `celery_receipt` | Look up an operation schema or compare a mined transaction against expected fields. |

---

## Autonomy Model

1. Inspect a round and record the snapshot block and hash. Use a public address only with the player's permission.
2. For a collection question, check which positions are missing. For a draw, check the available slots and the current quote.
3. Plan with separate `maxNativeWei` and `maxCeleryUnits` limits. With a zero BNB limit the planner skips draws that need a Keeper reserve, even when the card price is waived.
4. Report the proposed actions, skipped steps and outstanding costs. Stop before execution.

---

## Identity and Delegation Model

- The client issues no per-agent credential and keeps no hosted session history. Binance Agent ID is optional for core play.
- Planner budgets filter recommendations. They do not enforce wallet-side limits, cover network gas or restrict existing allowances. Check the budget again before approving a prepared action.
- After the owner executes a request separately, supply `expected` to compare sender, destination, calldata and value. Track the request ID through settlement and match the buyer and `Minted` events before reporting a new card.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| HTTPS API | Public JSON example for a Standard draw |
| BNB Smart Chain JSON-RPC | Block-specific contract reads, simulation and receipt lookup |
| CLI and MCP | JSON arguments to the Node.js CLI or local stdio MCP tools |

---

## Human-in-the-Loop Support

Before authorizing a step, the owner checks the latest wallet preview, approvals, cards consumed and gas. Check the Keeper prepayment and gas separately. A new quote can change the amounts. Draws are random and cannot be cancelled or refunded once accepted. Settlement can fail. The client never signs or broadcasts.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Missing behavior |
|---|---|
| Generic RPC client | The caller must implement set matching, draw reservations and the link between a request and its later settlement. |
| Wallet transaction preview | A single transaction preview does not plan a sequence against both game budgets or identify missing cards. |

---

## Use Cases

- Check why a zero card price can still exceed a player's BNB budget.
- Find which of eight positions a player needs before fusing a set.
- Distinguish an accepted draw request from a settled card in a collection.
