# Pushary

> **"Your agent froze, waiting for your yes."**

| | |
|---|---|
| **Website** | https://pushary.com |
| **Docs** | https://pushary.com/docs/agents |
| **GitHub** | https://github.com/Pushary (SDKs, framework adapters, plugins and skills, MIT; the hosted service is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Oversight & Approval Services](README.md) |
| **Publisher** | RalphNex OÜ, the maker (disclosed in issue #590). Commercial: paid plans with a 3-day trial |
| **Verified at** | 2026-12-29 |

---

## Official Website

https://pushary.com

---

## Official Repo

https://github.com/Pushary

The TypeScript and Python SDKs, the framework adapters, the agent plugins and the skills are public under MIT. The hosted service and the phone app are closed source.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `MCP` (remote, OAuth 2.1 or API key), plus a CLI for coding agents and SDKs for products.

Coding agents on a computer. This adds the MCP server, and hooks where the agent supports them:

```bash
npx -y pushary@latest setup
```

Any MCP client that supports remote servers:

```json
{ "mcpServers": { "pushary": { "url": "https://pushary.com/api/mcp/mcp" } } }
```

The client opens a browser sign-in the first time. A server or script without a browser sends `Authorization: Bearer <API key>` instead.

A product that asks its own customers:

```bash
npm install @pushary/server   # or: pip install pushary
```

**Setup prerequisite:** ⚠️ Account setup required. A person creates an account, adds a card for the 3-day trial, installs the phone app, and signs in or creates an API key. After that the agent asks and reads answers on its own.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add Pushary/pushary-skill --skill pushary
```

| Skill | What It Teaches the Agent |
|---|---|
| `pushary` | Setting up Pushary, and when to notify, when to ask and how to wait for the answer |
| `pushary-human-in-the-loop` | Adding approvals to a product, so its own customers answer |
| `pushary-phone-calls` | Phone calls for approvals that nobody answered |

Source: https://github.com/Pushary/pushary-skill

---

## MCP

**Status:** ✅ Available (hosted)

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/Pushary/pushary-skill (setup and skills; the server itself is closed source) |
| **Endpoint** | https://pushary.com/api/mcp/mcp |
| **Registry** | `io.github.Pushary/pushary` in the official MCP Registry |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1, or an API key as a Bearer token |
| **Compatible Clients** | Claude, ChatGPT, Claude Code, Codex, Cursor, Gemini CLI and other MCP clients that support remote servers |

---

## What It Does

Pushary sends an agent's question to a person's phone and gives the answer back to the agent. The agent calls `ask_user`, gets a `correlationId`, and calls `wait_for_answer` with that id until the person has answered.

For coding agents such as Claude Code and Codex, setup also installs hooks. A hook checks a tool call against the person's rules before it runs, and asks the phone when a rule says so. With phone calls turned on, Pushary calls the person when a supported request goes unanswered.

For companies, the SDKs ask the company's own customers. `protect()` ties the approval to one customer, one action and its exact facts, and the approval can be spent once.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Pushary is human-in-the-loop (HITL) for AI agents: agents ask, people decide." ([llms.txt](https://pushary.com/llms.txt)) |
| **Agent-specific primitive** | A question that waits: `ask_user` returns a `correlationId` and `wait_for_answer` returns the person's answer as a tool result ([tools](https://pushary.com/docs/agents/reference/tools)). For products, `protect()` runs an action only with a single-use permit bound to that action ([embed](https://pushary.com/docs/agents/embed)) |
| **Autonomy-compatible control plane** | The agent asks, waits, lists open questions and withdraws them without help. Rules decide which actions run, which are refused and which need a person ([policies](https://pushary.com/docs/agents/policies)) |
| **M2M integration surface** | Remote MCP server, REST API ([OpenAPI](https://pushary.com/openapi.json)), TypeScript and Python SDKs, signed webhooks, CLI, framework adapters |
| **Identity / delegation** | Each question can carry the agent's name, and falls back to the name its MCP client sends. Keys belong to a workspace, not to an agent. See the boundaries below |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`ask_user`** | Sends a yes or no, multiple choice or written question to the person. Returns a `correlationId` |
| **`wait_for_answer`** | Waits up to 48 seconds per call for the answer. The agent calls it again while the question is open |
| **`list_questions` / `cancel_question`** | Reads questions that are still open, including from an earlier run, and withdraws one |
| **`propose_scope`** | Asks the person to agree on which files the agent may change |
| **`send_notification`** | A one-way message when work finishes or fails |
| **`decisions.ask()`** | SDK: asks one customer and returns `approved: true` or `false` |
| **`protect()`** | SDK: runs an action once, after a rule or a person authorized it. A changed amount or target is refused |

---

## Autonomy Model

1. A person signs up, connects the agent once and installs the phone app.
2. The agent works. With hooks, tool calls that a rule allows run with no human step.
3. When a rule or the agent's own judgement calls for a person, the question goes to the phone.
4. The agent calls `wait_for_answer` until there is an answer. A poll that ends does not end the question.
5. The answer comes back as structured data, and the agent carries on, changes course or stops.
6. If nobody answers, the agent does not get a yes. For hooks, the rule decides what happens next: refuse, ask in the terminal, keep waiting, or approve if the person chose that for the rule.

With an API key, a question stays open until it is answered or cancelled. With a sign-in it closes after 10 minutes, unless the agent asks for up to 24 hours.

---

## Identity and Delegation Model

- **Keys belong to a workspace.** An agent has no identity or credential of its own. Its name is a label that the agent or its MCP client sends.
- A key can be bound to one end customer, and then it cannot ask anyone else.
- The keys that setup and connectors create, and keys bound to a customer, can ask but not answer. A company's full-access key can also record an answer its customer gave in the company's own app, so it belongs on the server and never with an agent.
- The record keeps which agent asked, what it asked, the decision, who decided and when ([audit trail](https://pushary.com/docs/agents/audit-log)).
- **Over MCP alone the gate is cooperative.** The agent asks, and nothing stops it from acting anyway. The hooks for Claude Code, Codex and other agents, and `protect()` in the SDKs, are what hold a step back.
- **Paid.** Plans start at $9.99 a month for your own agents and at $99 a month for asking your own customers, both with a 3-day trial and a card.
- **Out of scope here:** Pushary also sells push notifications for websites. That is a separate product with its own plans.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP, OAuth 2.1 or API key, https://pushary.com/api/mcp/mcp |
| REST API | https://pushary.com/docs/agents/reference/api |
| OpenAPI | https://pushary.com/openapi.json |
| TypeScript SDK | `@pushary/server` |
| Python SDK | `pushary` on PyPI |
| Webhooks | Signed callbacks when a customer's decision is settled |
| CLI and hooks | `npx -y pushary@latest setup` |
| Framework adapters | LangGraph, Mastra, OpenAI Agents SDK, CrewAI, Vercel AI SDK, eve, Haystack, Pydantic AI and Strands ([list](https://pushary.com/docs/agents/adapters)) |

---

## Human-in-the-Loop Support

This is the product. The agent starts the request, a person answers on their phone, and the answer goes back to the agent as structured data. A person can approve, say no, pick an option or write what to do instead. Phone calls are off until the person turns them on, and work for the [agents listed in the docs](https://pushary.com/docs/agents/phone-calls).

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A Slack message or an email with a link** | The agent has nothing to wait on, nothing ties the click to one exact action, and the same yes can be used twice |
| **Asking "is this OK?" in the chat** | Works only while the person is looking at that chat |
| **A push notification service** | Delivers a message one way. The agent gets no answer back |

---

## Use Cases

- **Coding agents while you are away:** Claude Code or Codex wants to push to main, and the person answers from their phone.
- **Refunds and payments in a product:** the customer approves one refund, and the permit does not cover a different amount.
- **Scheduled agents:** a run asks, ends, and a later run reads the answer with the same `correlationId`.
- **Client work:** an agent drafts a post, and it is published only after the client approves it.
