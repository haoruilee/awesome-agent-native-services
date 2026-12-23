# Ackuna Agent Mail

> **"Email inboxes for your agents"**

| | |
|---|---|
| **Website** | https://ackuna.com/agent-mail/ |
| **Docs** | https://agentmail.ackuna.com/docs/index |
| **GitHub** | Not published (hosted service; OpenAPI 3.1 at https://agentmail.ackuna.com/docs/openapi.yaml) |
| **Classification** | `agent-native` |
| **Category** | [Communication Services](README.md) |
| **License** | Proprietary (hosted service) |
| **URL onboarding** | ⚠️ Guided via `signup.md`, but a human still supplies an email address and the emailed verification code. |
| **Disclosure** | Proposed by [`alexburan`](https://github.com/alexburan) on behalf of the Ackuna team in [#378](https://github.com/haoruilee/awesome-agent-native-services/issues/378); maintainer-assisted inclusion after 14+ days without a contributor PR. |
| **Latest-month signal** | Re-checked 2026-12-23: [product page](https://ackuna.com/agent-mail/), [docs overview](https://agentmail.ackuna.com/docs/index), [llms.txt](https://agentmail.ackuna.com/llms.txt), [signup.md](https://agentmail.ackuna.com/docs/signup.md), [mcp.md](https://agentmail.ackuna.com/docs/mcp.md), and [OpenAPI 3.1](https://agentmail.ackuna.com/docs/openapi.yaml) returned HTTP 200; bare GET on `https://agentmail.ackuna.com/mcp` returned HTTP 405 (Streamable HTTP POST endpoint). Separate from the already listed [AgentMail](agentmail.md). |
| **Verified at** | 2026-12-23 |

---

## Official Website

https://ackuna.com/agent-mail/

Documentation & machine-readable index: https://agentmail.ackuna.com/docs/index · https://agentmail.ackuna.com/llms.txt · https://agentmail.ackuna.com/llms-full.txt

---

## Official Repo

Not published (hosted service). Every documentation page is available as Markdown by appending `.md`, and the full `/v1` router contract is published at https://agentmail.ackuna.com/docs/openapi.yaml.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `REST API + Remote MCP (Streamable HTTP)` (⚠️ partial URL onboarding)

```text
Read https://agentmail.ackuna.com/docs/signup.md and follow the instructions to register and create an inbox.
```

⚠️ Not full zero-human URL onboarding: an agent can call `POST /v1/signup` and `POST /v1/signup/verify` directly without a console session, but a human still supplies an email address and reads back the emailed verification code (and the operator can close public API signup independently of the console).

Once an API key (`ak_...`) is issued, introspect scopes and quotas with `GET /v1/me` (requires no scopes) and provision an inbox with `POST /v1/inboxes`, or connect via remote MCP:

```bash
claude mcp add --transport http ackuna https://agentmail.ackuna.com/mcp \
  --header "Authorization: Bearer ak_your_key"
```

---

## Agent Skills

**Status:** ⚠️ Not yet published

Use https://agentmail.ackuna.com/llms.txt, https://agentmail.ackuna.com/llms-full.txt, or https://agentmail.ackuna.com/docs/signup.md for single-request agent ingestion.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Hosted Endpoint** | `https://agentmail.ackuna.com/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | Bearer API key (`Authorization: Bearer ak_...`) |
| **Docs** | https://agentmail.ackuna.com/docs/mcp.md |
| **Behavior** | Every tool call maps 1:1 to `/v1` REST requests and shares the same key scopes, access states, and rate limits |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, VS Code, Windsurf, and any Streamable HTTP MCP client |

---

## What It Does

Ackuna Agent Mail is a hosted email API and remote MCP server built for AI agents. An agent creates its own inboxes (`POST /v1/inboxes`), reads grouped conversation threads, sends replies, downloads attachments, and receives signed webhook pushes on inbound messages without running an IMAP or SMTP client. It is a distinct service operated by Ackuna and separate from the already listed [AgentMail](agentmail.md).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Product page title: *"Agent Mail - email inboxes and an API for AI agents"* (https://ackuna.com/agent-mail/); `llms.txt`: *"A mail API for agents: inboxes, threads, messages and webhooks."* (https://agentmail.ackuna.com/llms.txt) |
| **Agent-specific primitive** | Single-call inbox provisioning (`POST /v1/inboxes`) with signed webhook push on inbound mail, read-only conversation threads, plus API-native two-step signup (`POST /v1/signup` + `POST /v1/signup/verify`). |
| **Autonomy-compatible control plane** | After signup, an agent creates inboxes, reads threads, replies, verifies webhooks, and redrives failed deliveries with no human clicking; bounded by per-key scopes, per-key and per-IP rate limits, hourly/daily/monthly outbound caps, new-recipient daily caps, idempotency keys on writes, and inbox pause/resume. |
| **M2M integration surface** | Versioned `/v1` REST API with OpenAPI 3.1 (https://agentmail.ackuna.com/docs/openapi.yaml), Streamable HTTP MCP (`https://agentmail.ackuna.com/mcp`), signed webhooks, `.md` doc mirrors, and `llms.txt` / `llms-full.txt`. |
| **Identity / delegation** | Named, scoped, optionally expiring bearer keys (`ak_...`, stored server-side only as hashes) with scope introspection via `GET /v1/me` and explicit `403 insufficient_scope` errors; each inbox address is separate from the human owner's signup email. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Agent Inbox** | Programmatically provisioned email identity (`POST /v1/inboxes`) with pause/resume lifecycle controls |
| **Conversation Threads** | Read-only thread grouping over an inbox so the agent loads message context without parsing MIME chains |
| **Signed Inbound Webhooks** | Push delivery on inbound mail with signature verification and failed-delivery redrive |
| **Scoped Key Introspection** | `GET /v1/me` (works with any key, even zero scopes) returning workspace, scopes, access state, and live quotas |
| **API Signup Flow** | Two-request organization and key bootstrap (`POST /v1/signup` + `POST /v1/signup/verify`) |

---

## Autonomy Model

1. An agent reads `signup.md` (or uses an operator-provisioned `ak_...` key) and calls `GET /v1/me` to confirm its scopes and quotas.
2. It provisions an inbox via `POST /v1/inboxes` (or `create_inbox` over MCP) and registers a webhook endpoint.
3. Inbound messages trigger signed webhook pushes; the agent inspects threads and replies via REST or MCP using idempotency keys on writes.
4. Hourly/daily outbound limits, daily new-recipient limits, key expiry, and inbox pause/resume constrain autonomous operation without per-message human clicks.

---

## Identity and Delegation Model

- Each agent can be issued a separate named `ak_...` bearer key scoped to specific capabilities (such as `inboxes:read`, `messages:read`, `messages:send`) with an optional `expires_at` timestamp.
- Missing scopes fail deterministically with HTTP `403 insufficient_scope` naming the required scope.
- **Honest boundaries:** Hosted closed-source service; API signup still requires a human email address and emailed verification code (and may be closed by the operator); no OAuth or per-agent billing separation outside the organization account.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **REST API** | `/v1` JSON API with OpenAPI 3.1 at https://agentmail.ackuna.com/docs/openapi.yaml |
| **MCP** | Streamable HTTP at `https://agentmail.ackuna.com/mcp` (`Authorization: Bearer ak_...`) |
| **Webhooks** | Signed inbound delivery webhooks with redrive support |
| **Agent Docs** | https://agentmail.ackuna.com/llms.txt, https://agentmail.ackuna.com/llms-full.txt, and `.md` on every doc page |

---

## Human-in-the-Loop Support

- A human provides the email address and emailed code during API signup (or creates scoped keys in the web console).
- Operators can constrain an agent via least-privilege scopes, key expiry, inbox pause/resume, and daily recipient/send quotas.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Gmail / Outlook + OAuth** | Built around a human mailbox and interactive browser OAuth; no single-call programmatic inbox provisioning per agent. |
| **Raw SMTP/IMAP transactional relays (SendGrid / Postmark)** | Built for developer-wired app notifications rather than agent-owned inboxes with scope introspection (`GET /v1/me`), thread reads, and a mirrored Streamable HTTP MCP surface. |

---

## Use Cases

- Provisioning dedicated per-agent email addresses for customer-support, triage, or onboarding agents that react to inbound webhooks.
- Running multi-agent workflows where each worker carries a least-privilege, expiring `ak_...` key with explicit send and recipient caps.
- Connecting Claude Code, Cursor, or other MCP hosts directly to agent inboxes via `https://agentmail.ackuna.com/mcp`.
