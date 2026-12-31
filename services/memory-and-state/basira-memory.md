# Basira Memory

> **"Infrastructure for identity and context continuity in AI agents"**

| | |
|---|---|
| **Website** | https://basira.sawm.io/ |
| **Docs** | https://basira.sawm.io/documentation?lang=en |
| **GitHub** | [SAWM-io/liquid-memory](https://github.com/SAWM-io/liquid-memory) (MIT-licensed Python examples) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **Publisher** | SAWM. Submitted by its founder, who disclosed a financial interest in [issue #661](https://github.com/haoruilee/awesome-agent-native-services/issues/661). |
| **URL onboarding** | ⚠️ An operator creates the project, issues a service key and grants access to the relevant resources. |
| **Latest-month signal** | On 2026-12-31, the [quickstart](https://basira.sawm.io/quickstart?lang=en#memory-test) and [Memory MCP manifest](https://basira.sawm.io/static/discovery/basira-memory-mcp.json) returned HTTP 200. An MCP `initialize` request without credentials returned HTTP 401. |
| **Verified at** | 2026-12-31 |

---

## Official Website

https://basira.sawm.io/

[English homepage](https://basira.sawm.io/?lang=en) · [Service description for agents](https://basira.sawm.io/llms.txt)

---

## Official Repo

https://github.com/SAWM-io/liquid-memory

The repository contains Python examples and integration guides under the MIT license. SAWM hosts the memory engine and the MCP server separately.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Remote MCP over Streamable HTTP. ⚠️ An operator must set up the project, service key and access grants.

Supply the key through the client's environment as `BASIRA_API_KEY`. Keep it out of prompts and project files.

For Codex, follow the [Memory MCP setup guide](https://basira.sawm.io/documentation?lang=en#mcp) and run this command in the project directory.

```bash
codex mcp add basira-memory --url https://basira-api.sawm.io/mcp/basira/memory --bearer-token-env-var BASIRA_API_KEY
```

Use the [two-agent example](https://basira.sawm.io/quickstart?lang=en#memory-test) in a test project. Give the second agent the same authorized scope and start a fresh conversation.

---

## Agent Skills

**Status:** ⚠️ No official standalone `SKILL.md` found in the public Memory documentation or example repository.

To look for community skills, run `npx clawhub@latest search basira-memory`. Review the publisher and permissions before installing a community integration.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | SAWM hosts the server. The [public manifest](https://basira.sawm.io/static/discovery/basira-memory-mcp.json) describes the endpoint and authentication. |
| **Endpoint** | `https://basira-api.sawm.io/mcp/basira/memory` |
| **Transport** | Streamable HTTP |
| **Authentication** | Bearer service key with tool scopes and resource grants |
| **Compatible Clients** | [Codex and Claude Code](https://basira.sawm.io/documentation?lang=en#mcp) |

---

## What It Does

An agent records a project decision and its source. When the decision changes, a second agent can retrieve the current choice in a fresh session or look up the earlier one. In the [Orion example](https://basira.sawm.io/quickstart?lang=en#memory-test), the project selects PostgreSQL on November 2 and switches to SQLite on November 23. Both answers have a date and a source.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “Basira Memory is SAWM’s long term memory service for software and AI agents.” [Service description](https://basira.sawm.io/llms.txt) |
| **Agent-specific primitive** | [A second agent](https://basira.sawm.io/quickstart?lang=en#memory-test) can recover a corrected decision and cite the evidence for the earlier choice without receiving the original chat. |
| **Autonomy-compatible control plane** | Once granted access, an agent can [submit events, poll the job and retrieve evidence](https://basira.sawm.io/quickstart?lang=en) programmatically. |
| **Machine-to-machine integration** | The [Memory MCP server](https://basira.sawm.io/static/discovery/basira-memory-mcp.json) and [REST API](https://basira.sawm.io/openapi.json) expose the workflow to software clients. |
| **Identity and delegation** | [Scopes and resource grants](https://basira.sawm.io/static/discovery/basira-memory-mcp.json) limit what a key can do. Two agents sharing a key need application-level attribution to distinguish their actions. |

---

## Primary Primitives

| Tool | Scope | Purpose |
|---|---|---|
| `basira_memory_remember` | `events:write` | Submit dated events with source IDs and receive a job ID. |
| `basira_memory_job_status` | `jobs:read` | Check whether ingestion has completed. |
| `basira_memory_recall` | `memory:recall` | Retrieve current evidence for a query. |
| `basira_memory_flashback` | `memory:recall` | Retrieve evidence at a specified cutoff. |

---

## Autonomy Model

1. The first agent submits the two dated Orion decisions. For a retry, it reuses the event IDs and idempotency key.
2. It polls the returned job ID until the status is `completed`. A failed job or timeout leaves the test inconclusive.
3. In a new session, the next agent asks for the latest database choice and its source. The expected result is SQLite.
4. It repeats the question with `as_of` set to `2026-11-10T23:59:59Z`. The expected result is PostgreSQL.
5. The agent checks each source and date. To ask what the service had already recorded by a date, it uses `as_of_knowledge_time_ms`. A backdated entry can yield different answers under the two cutoffs.

---

## Identity and Delegation Model

- The service key selects the memory space. When using an isolated entity, pass the same authorized `entity_id` on writes and reads.
- The operator controls scopes and resource grants. An entity ID identifies the subject of the memory and does not authenticate the agent.
- An application that needs attribution across agents must retain its own caller records. The [governance guide](https://github.com/SAWM-io/liquid-memory/blob/main/docs/governance.md) describes the limits of historical recall and local traces.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| [MCP](https://basira.sawm.io/documentation?lang=en#mcp) | Streamable HTTP for event submission, ingestion status and current or historical recall |
| [REST API](https://basira.sawm.io/openapi.json) | Space-scoped event batches, job status and recall requests |
| [Python SDK](https://basira.sawm.io/documentation?lang=en#sdk) | Python client for the hosted API |

---

## Human-in-the-Loop Support

A person provisions the project and controls access. Within that scope the service supports an automated write, status and recall loop. The host can require approval before a tool call or a downstream action. The application decides whether the returned evidence is sufficient to act.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | What the application would have to provide |
|---|---|
| Shared document folder | Link decisions to revisions and choose which source applied at a requested date. |
| Plain vector index | Track when each event occurred and when it became known, then apply the relevant cutoff during retrieval. |

---

## Use Cases

- **Agent handoff** — Resume a task in a new conversation and cite the decision currently in force.
- **Incident review** — Check which information an agent could have retrieved before a late correction arrived.
- **Isolation test** — Repeat the query in an authorized empty entity and check that neither source appears. A denied request leaves the test inconclusive.
