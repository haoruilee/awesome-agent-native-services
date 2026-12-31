# Sato Agent

> **"Your agent. Everything onchain."**

| | |
|---|---|
| **Website** | https://satohub.ai/kit |
| **Docs** | https://github.com/satohubai/sato-agent/blob/v0.8.0/README.md |
| **GitHub** | https://github.com/satohubai/sato-agent |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |

---

## Official Website

https://satohub.ai/kit

## Official Repo

https://github.com/satohubai/sato-agent

## How to Use (Agent Onboarding)

**Interaction pattern:** Local MCP over stdio or CLI. ⚠️ An operator must provide a local runtime. Spending requires a configured wallet.

**Quickest verified path:** `npx -y sato-agent@0.8.0 mcp --read-only`

Use Node.js 20.18 or newer. In a stdio host, set the command to `npx` and the arguments to `["-y", "sato-agent@0.8.0", "mcp", "--read-only"]`. Request `chains` to see which networks can pay an x402 invoice. No wallet or provider account is needed for that read. The equivalent shell command is `npx -y sato-agent@0.8.0 chains --json`.

The [practice guide](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/practice.md) covers simulated swaps and payments to a local test seller. Practice has its own wallet and limits. A live install has optional limits.

## Agent Skills

**Status:** ✅ Available

The [published skill](https://github.com/satohubai/sato-agent/blob/v0.8.0/skills/sato-agent/SKILL.md#L45-L46) is separate from the CLI. Version 0.8.0 mentions a restore path through chat. **Never paste a wallet backup, recovery phrase or private key into chat.** A backup contains signing keys. Only the owner should restore it, outside the agent session, from a local file in a private terminal. The read-only MCP setup above needs neither a skill nor a wallet backup.

| Skill | What It Teaches the Agent |
|---|---|
| `sato-agent` | Inspect capabilities and report results. Leave recovery to the owner. |

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | [Local server and setup](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/mcp.md) |
| **Transport** | stdio, started locally |
| **Auth** | No credential for the chain table. Wallet and venue setup depend on the operation. |
| **Compatible Clients** | MCP hosts that can launch a local stdio command, including Claude Desktop and Cursor. |

## What It Does

An existing agent can pay an API in USDC after an HTTP 402 response or offer a service at a per-request price. The [buyer supports Base, Arbitrum, Polygon and Solana](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/chains.md). A [seller](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/sell.md) supplies a compatible external facilitator. The kit also supports swaps, bridging, purchases and Hyperliquid perps.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| Agent-first positioning | The [release README](https://github.com/satohubai/sato-agent/blob/v0.8.0/README.md) calls it “The onchain agent kit from Sato Hub.” |
| Agent-specific primitive | An API buyer can limit its price, preview the terms and submit a job with persistent identity. |
| Autonomy-compatible control plane | The operator can automate an allowed job and set spend, recipient, chain and module limits. |
| Machine-to-machine integration surface | A process can consume JSON from the CLI or call typed tools over [stdio](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/mcp.md). |
| Identity and delegation | A wallet and a local folder carry state. [Restricted setup](https://github.com/satohubai/sato-agent/blob/v0.8.0/docs/restricted-setup.md) explains which callers can change policy. |

## Primary Primitives

| Primitive | Description |
|---|---|
| `chains` | Check a specific operation on a specific network before choosing a route. |
| `pay` | Request a priced API result with a payment ceiling. |
| `job_id` | Bind a preview to execution and retrieve a recorded job after an interrupted response. |
| `sell` | Offer a service over HTTP with x402 verification and settlement through a facilitator. |

## Autonomy Model

1. An operator chooses the wallet and permissions, sets any desired limits and authorizes automation. Live limits are optional. Without them a funded wallet can spend its balance.
2. The caller can preview an API purchase and carry its job ID into execution. In automated mode, a complete job with `dry_run: false` and a caller-supplied job ID can run without a separate preview if policy permits.
3. A refusal identifies the blocking rule. After a timeout, inspect the recorded job before retrying. A preview alone does not establish payment.

## Identity and Delegation Model

- Callers sharing a folder share its authority and history. A wallet address cannot identify which model made a request.
- An agent with shell access on the wallet host can change local settings. For a restricted caller, expose only MCP and withhold shell and file access.
- Use `--read-only` when the host only needs inspection. The reconciliation tool can still update local records.

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | Node.js process with JSON output. |
| MCP | Local stdio server. The command must include `mcp`. |
| Payment protocol | x402 HTTP challenge and payment. Selling needs an external facilitator supporting the selected network. |

## Human-in-the-Loop Support

The [0.8.0 release](https://github.com/satohubai/sato-agent/blob/v0.8.0/CHANGELOG.md) exposes action tools by default. The owner can disable them. A request requiring approval waits for the owner. Automated actions can proceed within the granted policy. Changes take effect immediately.

Sato Hub publishes the kit and can earn swap, bridge and Hyperliquid builder fees. The [fee description](https://github.com/satohubai/sato-agent/blob/v0.8.0/README.md) distinguishes these charges from venue fees, gas and merchant prices.

## Why Generic Alternatives Do Not Qualify

| Alternative | Missing capability for this use case |
|---|---|
| Manual wallet send screen | A background API buyer needs a machine-readable quote, payment and retry path. |
| Generic HTTP client | Receiving HTTP 402 alone provides no wallet policy, payment signature or local job record. |

## Use Cases

- **Paid API lookup.** Check whether the buyer supports the seller’s chain before requesting a priced result.
- **Budget rehearsal.** Try two small simulated swaps, attempt an over-limit transaction and read the practice report.
- **Selling a computation.** Publish a per-request price and return the result after confirmed settlement.
