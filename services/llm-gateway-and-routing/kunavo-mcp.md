# Kunavo MCP

> **"The AI gateway built for builders who ship."**

| | |
|---|---|
| **Website** | https://kunavo.com/ |
| **Docs** | https://kunavo.com/llms.txt |
| **GitHub** | https://github.com/cooldk/kunavo-mcp |
| **Classification** | `agent-native` |
| **Category** | [LLM Gateway & Routing Services](README.md) |
| **URL Onboarding** | ⚠️ A person creates the account and supplies the key. |
| **License** | MIT for the MCP server. The hosted gateway is proprietary. |
| **Verified at** | 2026-12-21 |

---

## Official Website

https://kunavo.com/

## Official Repo

https://github.com/cooldk/kunavo-mcp

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP over stdio

**Quickest verified path:** Have a person supply `KUNAVO_API_KEY` to the server process and configure an MCP client to launch `npx -y kunavo-mcp@0.1.0` over stdio.

Use Node.js 20.3 or newer. Follow the [client setup](https://github.com/cooldk/kunavo-mcp#set-it-up) and keep the key out of prompts and shared files. Start with the free `list_models` and `get_balance` tools. The client can discover tool schemas without a key. Live reads require one.

## Agent Skills

**Status:** ⚠️ Not yet published in the official repository.

Search community skills with `npx clawhub@latest search kunavo`. Review any third-party instructions before granting access.

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/cooldk/kunavo-mcp |
| **Package** | [kunavo-mcp 0.1.0](https://registry.npmjs.org/kunavo-mcp/0.1.0) |
| **Transport** | stdio or self-hosted Streamable HTTP |
| **Auth** | Environment variable for stdio. Each HTTP request carries its own key. Use TLS for remote connections. |
| **Compatible Clients** | Claude Code and Claude Desktop over stdio |

## What It Does

Kunavo also serves ordinary API clients. This entry covers the MCP server through which an agent can choose a model, check the budget before spending, track an asynchronous media job and review usage for the key it used.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The [agent reference](https://kunavo.com/llms.txt) describes itself as “a complete, self-contained API reference for autonomous agents.” The [initial MCP release](https://github.com/cooldk/kunavo-mcp/blob/49a48d31ad31b6e704af1391677faed4cd6428f1/README.md) included selection and spending workflows. |
| **Agent-specific primitive** | The agent can check holds and key allowances, retain a task ID across turns and recover an uncertain submission. |
| **Autonomy-compatible control plane** | After setup, the agent can inspect available models and usage, then poll the status of an approved job without returning to the dashboard. |
| **M2M integration surface** | Nine tools, a catalog resource and three [MCP prompts](https://github.com/cooldk/kunavo-mcp/blob/0e1f90585b55a9001754797f10df2581762843cd/src/server.ts#L1439-L1498). |
| **Identity / delegation** | A person delegates access through an account-scoped key. Several callers sharing one key appear together in its usage report. |

## Primary Primitives

| Primitive | How an agent uses it |
|---|---|
| `choose_model` and `list_models` | Compare available capabilities, durations and listed prices for the task. The caller chooses the model. |
| `get_balance` | Compare the estimate with available funds after holds and the reported spending limits. |
| `generate_video` and `get_task` | Store the returned task ID to resume polling in a later turn. |
| `spend_report` and `get_usage` | Break down the key's usage by model for a time window. |

## Autonomy Model

1. Check the model's supported inputs and estimate the cost.
2. Inspect the wallet and limits. For example, a $14 wallet with $4 held leaves $10 available. If this key has $3 left for the month, flag a $5 job and stop.
3. If the budget allows, obtain approval before a paid video call. Persist the arguments and a fresh `idempotency_key` before submitting.
4. If the outcome is uncertain, retry that same video request with identical arguments and the same key. Once a task ID is known, poll it. Chat calls lack this retry protection.
5. Report the result and review the key's usage. Aggregate usage can include other work.

## Identity and Delegation Model

- The account owns the prepaid wallet. An agent has no independent wallet or separate account identity.
- Use a dedicated limited key per agent for clearer [usage attribution](https://kunavo.com/docs/usage). A key holder can still read account-level balance information.
- The published 0.1.0 balance output can omit a shared group limit. Settlement lag can also affect reported allowances. Checking the balance does not reserve funds.

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | stdio or a Streamable HTTP endpoint run by the operator |
| Catalog | `kunavo://models` exposes the model list as JSON |
| Gateway API | Authenticated requests for balances, usage, inference and task state |

## Human-in-the-Loop Support

The `create_video` prompt requests human approval. The client must enforce that policy. The MCP server keeps no independent approval log. Chat, generation and editing tools can spend prepaid funds and send inputs to providers. Limit which tools and files the client exposes and treat balance and task results as private.

## Why Generic Alternatives Do Not Qualify

| Alternative | What the workflow requires |
|---|---|
| A wallet page for a person | A machine-readable check of holds, available funds and key allowances before a paid call |
| A synchronous generation form | A persisted job handle and a way to recover a submission whose response was lost |

## Use Cases

- Choose a video model that supports a requested duration and fits the remaining budget.
- Resume monitoring an approved render after a client restart.
- Compare the costs of two models used by a single agent over the previous day.
