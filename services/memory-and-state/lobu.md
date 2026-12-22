# Lobu

> **"Keep your context when you change agents."**

| | |
|---|---|
| **Website** | https://lobu.ai |
| **Docs** | https://lobu.ai/mcp/ |
| **GitHub** | https://github.com/lobu-ai/lobu |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Apache-2.0 |
| **Publisher** | Lobu (maintainer disclosure in issue #529) |
| **Latest-month signal** | Checked 2026-12-21: [homepage](https://lobu.ai/), [llms.txt](https://lobu.ai/llms.txt), [agents.md](https://lobu.ai/agents.md), [MCP page](https://lobu.ai/mcp/), [repository](https://github.com/lobu-ai/lobu), and [OAuth protected-resource metadata](https://lobu.ai/.well-known/oauth-protected-resource/mcp) returned HTTP 200. An unauthenticated MCP `initialize` POST to https://lobu.ai/mcp returned HTTP 401 with `WWW-Authenticate` pointing to the protected-resource metadata. Repository is Apache-2.0 and TypeScript. |
| **Verified at** | 2026-12-21 |

---

## Official Website

https://lobu.ai

Lobu describes itself as "an open-source workspace for the AI agents you already use. Connect your apps, data and devices into a living model they can share, update and act on with approvals." — [llms.txt](https://lobu.ai/llms.txt)

Its MCP page describes the hosted service as "Shared company context for every AI agent" and invites Claude, ChatGPT, Gemini, Codex, OpenClaw, and custom agents to connect to the same permission-aware context at `https://lobu.ai/mcp` — [lobu.ai/mcp](https://lobu.ai/mcp/).

---

## Official Repo

https://github.com/lobu-ai/lobu

The open-source repository contains the Apache-2.0 Lobu engine, connectors, CLI, and SDKs. Lobu Cloud offers a hosted deployment of the same engine; self-hosting is supported.

---

## How to Use (Agent Onboarding)

**Quickest verified path:** Connect a client to Lobu's hosted remote MCP server at `https://lobu.ai/mcp` and complete OAuth sign-in, or point it at a self-hosted Lobu MCP endpoint. The Lobu CLI writes client MCP configuration:

```bash
npx @lobu/cli@latest connect
```

**Interaction pattern:** `MCP` — hosted Streamable HTTP endpoint with OAuth sign-in, or self-hosted MCP setup (⚠️ a person signs in or completes self-hosted setup first).

Agent-facing setup guides: https://lobu.ai/agents.md and https://lobu.ai/mcp/. An unauthenticated `initialize` request to https://lobu.ai/mcp returns HTTP 401 with `WWW-Authenticate` pointing to https://lobu.ai/.well-known/oauth-protected-resource/mcp, with scopes `mcp:read`, `mcp:write`, and `profile:read`.

**URL onboarding:** ⚠️ Partial — a person must complete hosted OAuth sign-in or self-hosted MCP setup before an agent can connect.

---

## Agent Skills

**Status:** ⚠️ Not yet published as a standalone `npx skills add` package

Search community skills: `npx clawhub@latest search lobu`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available — hosted remote endpoint and self-hosted MCP URL

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/lobu-ai/lobu |
| **Hosted endpoint** | `https://lobu.ai/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth sign-in; protected-resource metadata at https://lobu.ai/.well-known/oauth-protected-resource/mcp (scopes `mcp:read`, `mcp:write`, `profile:read`) |
| **Registry** | Official MCP Registry: `io.github.lobu-ai/lobu` |
| **Compatible Clients** | ChatGPT, Claude Desktop, Claude Code, Codex, Cursor, Gemini CLI, OpenClaw, and custom MCP clients |

---

## What It Does

Lobu is an open-source context layer and ontology for AI agents. Its ontology defines entities, relationships, segments, and metrics once so every agent reads them the same way. Agents connect over MCP to a shared, permission-aware workspace where they can search saved knowledge, query connected sources, open views, inspect approvals, and invoke permitted operations.

Corrections supersede stale facts while preserving history. Source evidence, provenance, workspace permissions, and credential brokering stay server-side. Durable Automations and persistent Lobu specialists can carry work across chats and sessions, while hosted OAuth and self-hosted deployments are both supported. Hosted pricing is currently shown as a preview.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Lobu is an open-source workspace for the AI agents you already use. Connect your apps, data and devices into a living model they can share, update and act on with approvals." — [llms.txt](https://lobu.ai/llms.txt). "Connect Claude, ChatGPT, Gemini, Codex, OpenClaw, and custom agents to the same permission-aware company context at https://lobu.ai/mcp." — [lobu.ai/mcp](https://lobu.ai/mcp/). |
| **Agent-specific primitive** | A shared, permission-aware workspace context layer and ontology where agents read and write the same typed entities, relationships, segments, and metrics, live tools, and durable Automations over MCP. Corrections supersede stale facts without erasing history, and persistent Lobu specialists can be discovered and delegated work by a primary agent. — [llms.txt](https://lobu.ai/llms.txt), [lobu.ai/mcp](https://lobu.ai/mcp/) |
| **Autonomy-compatible control plane** | Agents can search workspace memory, query connected sources, open views, inspect approvals, and invoke permitted operations without per-action human clicks. Writes and external side effects follow workspace permissions, tool policies, and approval rules; identity, source permissions, credential brokering, provenance, and audit stay server-side. Optional device access is off by default and granted per resource or site. Hosted pricing is currently shown as a preview. — [agents.md](https://lobu.ai/agents.md), [lobu.ai/mcp](https://lobu.ai/mcp/) |
| **M2M integration surface** | Remote MCP server at https://lobu.ai/mcp (Streamable HTTP, OAuth) and self-hosted MCP URLs; `npx @lobu/cli@latest connect`; TypeScript client and connector SDKs; REST API; optional Mac and Chrome device connections for explicitly granted local files, shell, apps, and sites. — [agents.md](https://lobu.ai/agents.md), [repository](https://github.com/lobu-ai/lobu) |
| **Identity / delegation** | Each client authenticates separately with OAuth and workspace-scoped permissions. Persistent Lobu specialists have their own identity, instructions, tools, durable conversations, and access policy. Tool calls, approvals, corrections, and outcomes are recorded with provenance for audit. Shared does not mean public. — [llms.txt](https://lobu.ai/llms.txt), [agents.md](https://lobu.ai/agents.md) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Workspace ontology** | Defines entities, relationships, segments, and metrics once so every agent reads them the same way. |
| **Shared permission-aware context** | Agents read and write the same workspace memory under OAuth and workspace-scoped permissions. |
| **History-preserving corrections** | Corrections supersede stale facts while preserving prior history, source evidence, and provenance. |
| **Live tools and connected sources** | Agents query connected sources by SQL or a read-only SDK, open views, inspect approvals, and invoke permitted operations over MCP. |
| **Persistent specialists** | Lobu specialists have their own identity, instructions, tools, durable conversations, and access policy and can receive delegated work. |
| **Automations** | Scheduled and event-triggered durable work that continues beyond a single chat or session. |
| **Optional device connections** | Off-by-default Mac and Chrome device connections for local files, shell, apps, and sites granted per resource or site. |

---

## Autonomy Model

1. A person authorizes a client connection through OAuth sign-in, or an operator deploys a self-hosted Lobu instance and provides its MCP URL.
2. The agent connects to `https://lobu.ai/mcp` (Streamable HTTP) or the self-hosted endpoint, then searches workspace memory and discovers the workspace's entity types and available tools.
3. Within workspace permissions, the agent queries connected sources, opens views, inspects approvals, and invokes permitted operations without per-action human clicks.
4. Writes and external side effects follow workspace permissions, tool policies, and approval rules; actions needing sign-off route to approvals that agents can inspect.
5. Corrections supersede stale facts while preserving history and provenance, and durable Automations or persistent specialists continue work across sessions under scoped tools and policies.

---

## Identity and Delegation Model

- Each external client authenticates separately through OAuth; sharing context does not bypass permissions or publish private workspace data.
- Persistent Lobu specialists have their own identity, instructions, tools, durable conversations, and access policy.
- Workspace-scoped permissions, tool policies, and approval rules constrain reads, writes, and external side effects.
- Tool calls, approvals, corrections, and outcomes are recorded with provenance for audit, and history is preserved when facts are corrected.
- Optional Mac and Chrome device access is off by default and granted per resource or site.
- Boundary: external agents still need their own authorized connection and appropriate permissions; hosted pricing is currently shown as a preview.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Hosted Streamable HTTP endpoint at https://lobu.ai/mcp with OAuth sign-in; self-hosted MCP URL supported. |
| URL onboarding | ⚠️ Partial — https://lobu.ai/agents.md and https://lobu.ai/mcp/ require hosted OAuth sign-in or self-hosted MCP setup. |
| CLI | `npx @lobu/cli@latest connect` writes client MCP configuration for supported agents. |
| REST API | Lobu REST API for workspace operations and data access. |
| SDKs | TypeScript client and connector SDKs. |
| Device connections | Optional Mac and Chrome device connections for explicitly granted local files, shell, apps, and sites. |
| Docs for agents | https://lobu.ai/agents.md, https://lobu.ai/llms.txt, and https://lobu.ai/mcp/. |

---

## Human-in-the-Loop Support

Hosted OAuth sign-in and self-hosted deployment setup require a person once. After that, permitted reads and tool calls run without per-action confirmation; writes and external side effects follow workspace permissions, tool policies, and approval rules, with approvals inspectable by agents and people. Corrections preserve prior history with provenance, and optional device access is off by default and granted per resource or site.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Human-first wiki or notes workspace** | Designed for people to browse and edit; agents need separate adapters and do not get a shared, typed ontology, cross-agent permission-aware memory, history-preserving corrections, live tools, and governed Automations in one MCP-native system. |
| **Generic vector store or RAG pipeline** | Designed for developers to assemble a single retrieval pipeline; it does not define shared entities, relationships, segments, and metrics once for every agent, nor does it provide permission-aware writes, approvals, audit provenance, persistent specialists, or durable Automations. |
| **Single-agent local memory file** | Scoped to one agent or repository and lacks cross-agent OAuth connections, workspace permissions, approval gates, and server-side credential brokering. |

---

## Use Cases

- **Carry context across agents** — switch between ChatGPT, Claude, Codex, Gemini CLI, and custom agents while reading and writing the same workspace context.
- **Share company context with a team** — give agents permission-aware access to connected sources, source evidence, and live tools.
- **Keep corrections traceable** — supersede stale facts without erasing prior history or provenance.
- **Run durable work** — schedule or trigger Automations and delegate to persistent specialists across sessions.
- **Govern external actions** — apply workspace permissions, tool policies, and approvals to writes and external side effects with an audit trail.
