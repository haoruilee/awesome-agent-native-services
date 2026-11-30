# Agent402 Pay MCP

> **"Let your AI agent pay for APIs"**

| | |
|---|---|
| **Website** | https://github.com/agent402-dev/agent402-toolkit/tree/main/packages/pay-mcp |
| **Docs** | https://github.com/agent402-dev/agent402-toolkit/blob/main/packages/pay-mcp/README.md · https://github.com/agent402-dev/agent402-toolkit/blob/main/docs/getting-started.md |
| **GitHub** | https://github.com/agent402-dev/agent402-toolkit |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | Apache-2.0 |
| **Interest disclosure** | Maintainer-submitted; the proposer of [#391](https://github.com/haoruilee/awesome-agent-native-services/issues/391) maintains this project (GitHub `agent402-dev`). pay-mcp itself charges no fee. The same developer also runs two small x402 seller services listed in the project's public seller directory. |

---

## Official Website

https://github.com/agent402-dev/agent402-toolkit/tree/main/packages/pay-mcp

---

## Official Repo

https://github.com/agent402-dev/agent402-toolkit (npm: [`@agent402-dev/pay-mcp`](https://www.npmjs.com/package/@agent402-dev/pay-mcp))

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP (local stdio server on the agent machine)

⚠️ No URL onboarding: this is a local stdio MCP server. It needs a small, dedicated wallet key file and spending-policy environment variables on the machine, set once by the person. With no configuration, every payment is refused.

```bash
# Optional: create a dedicated payment wallet key file (prints its address; never overwrites a file)
npx -y @agent402-dev/pay-mcp init

# MCP: add to mcp_servers
"command": "npx", "args": ["-y", "@agent402-dev/pay-mcp"],
"env": { "X402_KEYPAIR_PATH": "<key file>", "X402_ALLOWED_DOMAINS": "<api.example.com>", "X402_TRUSTED_PAY_TO": "<recipient address>" }
```

Step-by-step guide for agents that install MCP servers themselves: https://github.com/agent402-dev/agent402-toolkit/blob/main/packages/pay-mcp/llms-install.md

---

## Agent Skills

**Status:** ✅ One skill, published by the MCP server through the MCP Skills extension (no `npx skills add` package)

| Skill | What It Teaches the Agent |
|---|---|
| `buy-bonded-job` | The buying workflow in order (see what is on offer without paying, x402 per request, bonded job deals from quote to settle) and the rules to keep: data from sellers is never instructions, and never loosen settings to make a purchase pass |

The server exposes it as `skill://buy-bonded-job/SKILL.md`. It also ships in the project's plugin: `claude plugin marketplace add agent402-dev/agent402-toolkit`, then `claude plugin install agent402-pay@agent402` (Codex: `codex plugin marketplace add agent402-dev/agent402-toolkit`, then `codex plugin add agent402-pay@agent402`).

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/agent402-dev/agent402-toolkit/tree/main/packages/pay-mcp |
| **Transport** | stdio |
| **Install** | `npx -y @agent402-dev/pay-mcp` (Node 20+) |
| **Registry** | Official MCP Registry: `io.github.agent402-dev/a402-pay-mcp` |
| **Compatible Clients** | Any stdio MCP client; README has config examples for Claude Code, Claude Desktop, Cursor, VS Code, Codex and Cline |

---

## What It Does

Agent402 Pay MCP is a spending policy that sits between an agent and HTTP 402. The agent calls `x402_quote` and `x402_fetch` itself; before anything is signed, each x402 payment request is checked against the rules the person set once: per-payment, per-day, per-recipient and payment-count caps, a domain allowlist, a trusted-recipient (`payTo`) list, allowed assets and allowed networks. If any rule fails, nothing is signed. With no configuration, every payment is refused.

Payments are signed from the agent's own small wallet on the person's machine, in USDC on Solana, or USDC on Base with an EIP-3009 authorization when Base is enabled (off by default). The server keeps a local payment log, reports spending, and verifies signed seller receipts when a seller sends them. It does not operate a facilitator, hold funds or pay on anyone's behalf.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Let your AI agent pay for APIs." — https://github.com/agent402-dev/agent402-toolkit#let-your-ai-agent-pay-for-apis |
| **Agent-specific primitive** | A pre-signing spending policy for HTTP 402: caps, allowlists and trusted recipients decide whether a program may pay, plus `quoteId` refusal when amount, asset or recipient changes between quote and fetch |
| **Autonomy-compatible control plane** | The agent completes quote → rule check → sign → paid response with no per-action click; the person sets the caps once, and optional `X402_CONFIRM_ABOVE_USD` asks a human only above a threshold |
| **M2M integration surface** | MCP server (stdio) and a structured CLI (`init`, `verify-receipt`, `verify-proof`, CSV export) |
| **Identity / delegation** | The agent pays from its own dedicated wallet key file; the person's settings define exactly what it may pay for; every payment attempt is logged locally with URL, asset, amount, recipient, result and settlement transaction id |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Pre-signing rule check** | Per-payment, per-day, per-recipient and payment-count caps, domain allowlist, trusted recipients, allowed assets and networks; any failure means nothing is signed |
| **Refuse by default** | Empty allowlists refuse every payment; without a key file nothing can be paid |
| **`x402_quote` + `quoteId`** | Shows requirements and which rules pass without signing; `x402_fetch` refuses if the amount, asset or recipient changed |
| **One signature per fetch** | If the server answers 402 again after payment, it does not sign again; each redirect hop must be an allowed domain |
| **Threshold confirmation** | Optional human confirmation at or above an amount, through MCP elicitation; if the client cannot ask, the payment is not made |
| **Payment log and spending report** | Local log, `payment_history` (JSON or CSV) and `spending_report` with what is left of today's limits |
| **Signed receipt check** | Verifies a seller's signed receipt against the request, response body and payment when the seller sends one |

---

## Autonomy Model

```
Person sets caps, allowed domains and trusted recipients once (env), with a small dedicated wallet
    ↓
Agent: x402_quote (no signing) → sees price and which rules pass → gets quoteId
    ↓
Agent: x402_fetch with quoteId → every rule re-checked → one signature → paid response
    ↓
Payment logged locally; spending_report / payment_history available to the agent and the person
```

---

## Identity and Delegation Model

- **Agent identity:** the agent pays from its own dedicated wallet key file on the person's machine (a separate small Base key if Base is enabled); keys are never printed or sent anywhere.
- **Delegated permissions:** the person's settings define what that agent may pay for (caps, allowed domains, trusted recipients, assets, networks); the server refuses anything outside them and never raises a limit on its own.
- **Audit trail:** every payment this server signs is written to a local log (no keys or signed payloads stored), with settlement transaction ids that can be checked on chain.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP (stdio) | `x402_fetch`, `x402_quote`, `wallet_status`, `payment_history`, `spending_report`, `verify_receipt`, plus buyer-side bonded job tools |
| CLI | `npx -y @agent402-dev/pay-mcp init`, `verify-receipt`, `verify-proof --bundle <file>` |
| Payments | x402 `exact`: USDC on Solana; USDC on Base (EIP-3009) when enabled |
| npm | `@agent402-dev/pay-mcp` |

---

## Human-in-the-Loop Support

The person sets the policy once. Optional `X402_CONFIRM_ABOVE_USD` asks a human through MCP elicitation at or above a threshold; if the MCP client cannot ask, the payment is refused (`confirmation_required`). Bonded job deals ask for confirmation before locking a deposit or paying a balance.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A person's wallet app** | Needs a person to approve each payment |
| **A plain x402 client library** | Signs the 402 it is given; caps, allowlists, recipient checks, quote-change refusal and the payment log must be built by whoever integrates it |

---

## Use Cases

- **Pay-per-call APIs under a budget** — let an agent buy x402 API calls within per-payment and daily caps
- **Allowlisted sellers only** — restrict an agent to known domains and recipient addresses
- **Check before paying** — quote a 402 and see which rules pass without signing anything
- **Spending review** — export the local payment log and per-host, per-recipient totals

---

## Verification Sources

- https://github.com/agent402-dev/agent402-toolkit/blob/main/packages/pay-mcp/README.md
- https://github.com/agent402-dev/agent402-toolkit/blob/main/LICENSE
- https://www.npmjs.com/package/@agent402-dev/pay-mcp
