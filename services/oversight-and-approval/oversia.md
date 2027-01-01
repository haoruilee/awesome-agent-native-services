# Oversia

> **"Your AI can spend and sign for you. Oversia makes it ask you first."**

| | |
|---|---|
| **Website** | https://oversia.ai |
| **Docs** | https://oversia.ai/docs |
| **GitHub** | https://github.com/sentinel-governance/oversia-mcp (public documentation; the service is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Oversight & Approval Services](README.md) |
| **Publisher** | Sentinel Governance Ltd, the maker (disclosed in issue #566). Commercial, with a free plan |
| **Verified at** | 2026-12-23 |

---

## Official Website

https://oversia.ai

---

## Official Repo

https://github.com/sentinel-governance/oversia-mcp

Public documentation, setup guides and issues. The service itself is hosted and closed source.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `MCP` (remote, OAuth 2.1).

Claude Code:

```bash
claude mcp add --transport http oversia https://oversia.ai/mcp
```

Any other MCP client:

```json
{ "mcpServers": { "oversia": { "url": "https://oversia.ai/mcp" } } }
```

**URL Onboarding:** ⚠️ Not supported. A person signs in and presses Allow once for each AI app. After that the agent calls the tools on its own.

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search oversia`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available (hosted)

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/sentinel-governance/oversia-mcp |
| **Endpoint** | https://oversia.ai/mcp |
| **Registry** | `ai.oversia/oversia` in the official MCP Registry |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 |
| **Compatible Clients** | Claude, ChatGPT, Cursor, VS Code, Claude Code and other MCP clients that support remote servers |

---

## What It Does

Oversia is a remote MCP server that adds a human approval step to AI agents. Before it buys, borrows, signs up or signs, the agent sends a short description of the action: amount, currency, merchant, kind and risk flags. Oversia checks it against the limits the person has set and answers `go_ahead`, `no` or `wait`.

Asks inside the limits go straight through. When the answer is `wait`, the person is alerted and answers Yes or Stop. The agent picks up the answer with `check_ask` and carries on, or doesn't.

Businesses get the same pattern for AI decisions: the agent logs a decision before acting, and decisions over a limit are held until a person approves them.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Oversia is a remote **MCP server** that adds a human approval step to AI agents." ([README](https://github.com/sentinel-governance/oversia-mcp)). The homepage speaks to the person who owns the agent; the product surface is an MCP server that agents call |
| **Agent-specific primitive** | `ask_before_acting` and `check_ask`: a gate the agent calls on itself before an action, with a structured `go_ahead` / `no` / `wait` answer |
| **Autonomy-compatible control plane** | Asks inside the person's limits return `go_ahead` with no human step. Constraints: a per-buy limit, a weekly or monthly budget, listed shops, always-ask kinds, and a Stop all button that disconnects every connected AI |
| **M2M integration surface** | Remote MCP server (Streamable HTTP, OAuth 2.1); HTTP API for businesses ([docs](https://oversia.ai/docs), [OpenAPI](https://oversia.ai/openapi.json)) |
| **Identity / delegation** | Each connected AI app is its own OAuth client with its own grant. It is not a separate identity for each agent or session. See the boundaries below |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`ask_before_acting`** | Personal accounts. Takes amount, currency, merchant, kind and risk flags. Returns go ahead, no or wait |
| **`check_ask`** | Personal accounts. Waits up to a minute for the person's answer to a held ask |
| **`log_decision`** | Business accounts. Records an AI decision and holds it for a person when it is over a limit |
| **`get_decision`** | Business accounts. Status and proof link of one recorded decision |
| **`list_held`** | Business accounts. Decisions waiting for a person |

---

## Autonomy Model

1. A person connects the AI app once (sign in, press Allow) and sets limits.
2. Before a purchase, payment, loan, sign-up or contract, the agent calls `ask_before_acting`.
3. Inside the limits, it gets `go_ahead` and continues with no human step.
4. Over a limit, or for an always-ask kind such as credit, contracts or transfers to a person, it gets `wait` and the person is alerted.
5. The agent calls `check_ask` until the answer is `go_ahead` or `no`, then carries on or stops and tells the person.

---

## Identity and Delegation Model

- Identity is per connected app, on the person's account. There is no separate identity for each agent or session.
- A connected app can ask but not approve. A person says yes signed in to Oversia. The link in an email can stop an ask, never approve it.
- The person can disconnect one app, or all of them at once with Stop all.
- Every answer is kept as a dated record.
- **The gate is cooperative:** Oversia sees what the agent sends it. It cannot stop an action taken without asking.
- **Oversia holds no wallet** and makes no payments.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP, OAuth 2.1, https://oversia.ai/mcp |
| HTTP API (business) | `POST /v1/decisions`: 201 `issued` means go ahead, 202 `held` means wait for a person |
| OpenAPI | https://oversia.ai/openapi.json |

---

## Human-in-the-Loop Support

This is the product. The agent starts the request, a person answers Yes or Stop, and the answer goes back to the agent as structured data. A held ask can be checked again later, so the agent does not have to block while it waits.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Bank card alerts and spending limits** | Built for the cardholder. Alerts usually arrive after the payment, and an agent cannot call them |
| **Asking "is this OK?" in the chat** | Gives the agent no structured answer to wait on, and leaves no record outside the chat |

---

## Use Cases

- **Shopping agents:** everyday buys go through, and a purchase over the limit waits for the person.
- **Subscriptions, credit and contracts:** the agent asks before it signs the person up to something that renews or binds them.
- **Several AI apps, one set of limits:** Claude, ChatGPT and other clients share the same limits and the same Stop all.
- **Small businesses:** AI decisions over a set limit are held for a person, with a dated record.
