# Omnara

> **"The open-source managed agent platform for running AI agents in production. It is the Apache-2.0 alternative to Claude Managed Agents and OpenAI's Agents API."**

| | |
|---|---|
| **Website** | https://www.omnara.com |
| **Docs** | https://docs.omnara.com/quickstart |
| **GitHub** | https://github.com/omnara-ai/omnara |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/omnara-ai/omnara?style=social)](https://github.com/omnara-ai/omnara) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | Apache-2.0 |
| **Latest-month signal** | Checked 2026-12-18: [omnara.com](https://www.omnara.com), [omnara.com/llms.txt](https://www.omnara.com/llms.txt), and [omnara.com/skill.md](https://www.omnara.com/skill.md) return HTTP 200. [omnara-ai/omnara](https://github.com/omnara-ai/omnara) is Apache-2.0, 3,500 stars, pushed 2026-12-18, latest release `cluster-v0.2.42` (2026-12-17). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://www.omnara.com

---

## Official Repo

https://github.com/omnara-ai/omnara

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / MCP / SDK ⚠️ — requires browser sign-in (`npx omnara login` or MCP OAuth) or an operator-created API key (`OMNARA_TOKEN`), or self-hosting via Docker Compose.

**Quickest verified path:**

```bash
npx omnara login
```

Or instruct a coding agent with `https://www.omnara.com/skill.md` (`setup-omnara-agent`), which uses Omnara MCP tools (`whoami`, `profiles_create`, `agents_launch`) if attached or walks through `npx omnara login` + `omnara profiles create` + `omnara agents launch`. For self-hosting: `docker compose -f compose.yaml --profile app up -d`.

---

## Agent Skills

**Status:** ✅ Available at [`https://www.omnara.com/skill.md`](https://www.omnara.com/skill.md) (`setup-omnara-agent`)

Guides an agent through verifying login (`whoami`), selecting org/project/model/machine pool (`projects list`, `grant models list`, `grant pools list`), generating `omnara-agent.yaml`, creating a profile, and launching a durable agent.

---

## MCP

**Status:** ✅ Available

Omnara provides an MCP server for managing and launching agents (including `whoami`, `profiles_create`, `agents_launch` with browser OAuth authorization), and Omnara agents themselves consume external MCP servers as tools.

| Detail | Value |
|---|---|
| **Transport** | HTTP / OAuth (per `skill.md`) |
| **Tools** | `whoami`, `profiles_create`, `agents_launch`, plus control-plane operations |
| **Compatible Clients** | Claude Code, Cursor, Codex, any MCP client |

---

## What It Does

Omnara is an Apache-2.0 open-source managed agent platform and durable control plane for running AI agents in production. Instead of coupling an agent loop to a single laptop or sandbox container, Omnara persists every step, tool call, and approval in Postgres while stateless workers execute the agent loop against any model provider (OpenAI, Anthropic, OpenRouter, Amazon Bedrock, or self-hosted endpoints).

Commands and file operations execute across your own machines via an outbound-only daemon or across cloud sandboxes (E2B, Daytona, Modal), and custom tools run directly in your backend while Omnara holds the call until answered. It includes subagents, persistent memory stores across conversations, encrypted secrets with OAuth refresh, per-tool approvals, and a full event stream (`openAgentEventStream`), usable either on Omnara Cloud (no platform fee) or self-hosted via Docker Compose.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | `llms.txt`: *"Omnara is the open-source managed agent platform for running AI agents in production. It is the Apache-2.0 alternative to Claude Managed Agents and OpenAI's Agents API."* ([llms.txt](https://www.omnara.com/llms.txt)) |
| **Agent-specific primitive** | Agents as durable API objects (`createAgentConfig`, `createAgent`), Postgres-backed step log with crash-resume and interrupted-tool-call marking (never blindly re-running side-effecting tools), stable custom tool-call IDs for deduplication, live hot-updating of model/tools/permissions mid-run, and multi-machine outbound-only daemons |
| **Autonomy-compatible control plane** | Agents run asynchronously across machines and sandboxes, survive worker restarts/deploys, continue when one machine drops offline, and pause indefinitely on per-tool human approvals (`ask_question` or approval gates) |
| **M2M integration surface** | REST API (`/api/v1`), TypeScript SDK (`@omnara/sdk`), `omnara` CLI (`npx omnara`), MCP server, Slack/Discord/GitHub bridges, `llms.txt`, and `skill.md` |
| **Identity / delegation** | Organizations, projects, and role-based API keys enforced on every API call (a member-role key scoped to one project cannot reach another); end-user input attribution; encrypted secret vault with OAuth refresh |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Durable agent & event log** | Every step is saved to Postgres; crashed or drained workers resume from the last step and surface interrupted tool calls explicitly |
| **Agent profiles (`agent.yaml`)** | Declarative `version: v1` config binding instructions, model provider, built-in/MCP/custom tools, and machine pools |
| **Machine pools & outbound daemon** | Agents run commands across your own computers (outbound-only daemon) or E2B/Daytona/Modal sandboxes |
| **Per-tool permissions & approvals** | Configurable tool gates and `ask_question` flows that suspend execution cleanly without holding compute |
| **Persistent memory stores** | Shared file/memory spaces persisting across conversations in the control plane |

---

## Autonomy Model

```
Application or operator defines profile (agent.yaml) and launches agent via SDK/API/CLI/MCP
    ↓
Stateless worker executes the agent loop and writes every step to Postgres
    ↓
Tool calls route to sandboxes, outbound machine daemons, MCP servers, or your backend
    ↓
Consequential tools or ask_question pause cleanly until approved in web, Slack, Discord, or app
    ↓
If a worker crashes or deploys, another worker resumes from the saved Postgres event log
```

---

## Identity and Delegation Model

- **Org/project RBAC**: Access is enforced per organization, project, and role (`OMNARA_TOKEN` or browser login); member keys cannot access other projects' agents.
- **End-user attribution**: Inputs passed from customer-facing apps can be attributed to individual end users.
- **Secrets & audit**: Encrypted secrets (with automatic OAuth token refresh) stay in the control plane; every agent keeps an exportable event timeline of prompts, tool calls, and approvals.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| TypeScript SDK | `npm install @omnara/sdk` (`createOmnaraClient`, `openAgentEventStream`, `createAgentConfig`, `createAgent`) |
| REST API | `/api/v1` (cloud or self-hosted, OpenAPI-backed) |
| CLI | `npx omnara` (`login`, `whoami`, `config`, `projects`, `grant`, `profiles`, `agents launch`, `agents chat`) |
| MCP | Omnara MCP tools (`whoami`, `profiles_create`, `agents_launch`) + agents consume external MCP servers |
| Agent Skills / Docs | `https://www.omnara.com/skill.md`, `https://www.omnara.com/llms.txt` |

---

## Human-in-the-Loop Support

Supports per-tool approval policies, `ask_question` pauses that wait indefinitely with zero worker overhead, and multi-channel operator steering via the web console, terminal (`npx omnara agents chat`), Slack, Discord, or GitHub.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Bare container / sandbox runner** | Couples the agent loop to a single machine/container lifecycle; losing the container loses the conversation and in-flight tool history |
| **Generic job queue (Celery, BullMQ)** | Moves background tasks, but lacks agent step logs, interrupted-tool-call semantics, live model/permission hot-swapping, and multi-machine tool daemons |
| **Closed managed agent APIs** | Proprietary control planes that cannot be self-hosted (Apache-2.0) or pointed at your own local machines and custom model endpoints |

---

## Use Cases

- **Customer-facing & internal production agents** — embed durable multi-step agents in web apps with `@omnara/sdk` and end-user attribution
- **Slack, Discord, and PR review agents** — run asynchronous coding and SRE agents across your own servers and cloud sandboxes
- **Self-hosted regulated deployments** — deploy the full Apache-2.0 control plane via Docker Compose in your own AWS/GCP/Azure/on-prem VPC
