# EverOS

> **Open-source memory OS for AI agents: editable Markdown memory, with an MCP server and native agent plugins.**

| | |
|---|---|
| **Website** | https://evermind.ai/everos |
| **GitHub** | https://github.com/EverMind-AI/EverOS |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/EverMind-AI/EverOS?style=social)](https://github.com/EverMind-AI/EverOS) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Apache-2.0 (MCP server: MIT) |
| **Funding** | Not stated |
| **Adoption** | Not stated |

> **Affiliation disclosure:** this entry was submitted by a contributor who works on EverOS at EverMind.

---

## Official Website

https://evermind.ai/everos

---

## Official Repo

https://github.com/EverMind-AI/EverOS

https://github.com/EverMind-AI/EverOS/tree/main/plugins/mcp — Official MCP server (`everos-mcp`)

---

## How to Use (Agent Onboarding)

**Setup prerequisite:** ⚠️ Not a single-URL setup. It requires either an API key for EverOS Cloud, or a self-hosted instance (`EVEROS_BASE_URL`), plus a local `uvx everos-mcp` setup.

**Quickest verified path:**

`uvx everos-mcp` with `EVEROS_API_KEY` set (cloud), or `EVEROS_BASE_URL` pointed at a self-hosted EverOS (no key needed for non-evermind.ai hosts).

---

## Agent Skills

**Status:** ⚠️ No official `SKILL.md` verified for this entry.

EverOS itself learns reusable skills from agent trajectories (see Primary Primitives), but a portable AgentSkills-format file for teaching coding assistants to use the service has not been verified.

---

## MCP

**Status:** ✅ Available

EverOS provides an official MCP server (`everos-mcp`) exposing 8 tools: `search_memory`, `add_memory`, `get_profile`, `list_memories`, `delete_session`, `delete_memories`, `record_trajectory`, and `recall_agent_experience`. Read-only tools carry `readOnlyHint`; delete tools are marked destructive.

| Detail | Value |
|---|---|
| **MCP Docs** | https://github.com/EverMind-AI/EverOS/blob/main/plugins/mcp/README.md |
| **MCP Repo** | https://github.com/EverMind-AI/EverOS/tree/main/plugins/mcp |
| **PyPI Package** | `everos-mcp` (install via `uvx`) |
| **Transport** | stdio; streamable HTTP (`everos-mcp --transport http`, caller's key forwarded, not stored) |
| **Compatible Clients** | Any MCP-compatible client; native hook plugins for Claude Code and Codex (`plugins/claude-code`, `plugins/codex`) |

---

## What It Does

EverOS is an open-source memory operating system for AI agents. Memory is stored as Markdown files that humans can read, edit, and diff, with local indexes (SQLite and LanceDB) for retrieval. It keeps two tracks: a user track (episodes and profile) and an agent track (cases and skills), so agents can recall both what a user told them and what worked on earlier tasks.

It can run self-hosted (open source) or as a managed cloud service.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Positioned as a memory OS for AI agents, not a chat-history feature |
| **Agent-specific primitive** | Distilled task trajectories (`record_trajectory` / `recall_agent_experience`); Run → Case → Skill progression |
| **Autonomy-compatible control plane** | Native hook plugins for Claude Code and Codex handle automatic recall, capture, and session sealing |
| **M2M integration surface** | MCP server (stdio and streamable HTTP), REST API, native agent plugins |
| **Safety for autonomous use** | Credential guard refuses to store secrets; recalled memories are fenced as data to resist prompt injection |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Markdown Memory** | Memory stored as editable Markdown files, with local SQLite and LanceDB indexes |
| **User Track** | Episodes and a user profile |
| **Agent Track** | Cases and skills distilled from agent runs |
| **Run → Case → Skill** | Repeated successful runs are promoted into reusable skills |
| **Session Scoping** | `EVEROS_SESSION_ID`, `EVEROS_APP_ID`, `EVEROS_PROJECT_ID` |
| **Deletion** | `delete_session` and `delete_memories` (require EverOS 1.6.0 or later) |

---

## Autonomy Model

1. Agent (or native plugin hook) calls `search_memory` / `recall_agent_experience` before a task
2. Agent works on the task
3. Agent (or hook) calls `add_memory` and, for tool-using runs, `record_trajectory`
4. EverOS distills the writes asynchronously into episodes, profile entries, and cases
5. Later sessions retrieve the distilled memory

---

## Identity and Delegation Model

- `EVEROS_API_KEY` identifies the account. By default, one memory space exists per API key.
- `EVEROS_USER_ID` (optional, default `default-user`) separates users.
- `EVEROS_ASSISTANT_SENDER_ID` controls agent-experience pooling. When agents share the same value, their experience is pooled across the team, and their trajectories are visible to each other.
- In streamable HTTP mode, the caller's key is forwarded and not stored.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP Server | `everos-mcp` (8 tools; stdio and streamable HTTP) |
| REST API | Default base URL `https://api.evermind.ai`, or a self-hosted `EVEROS_BASE_URL` |
| Native plugins | Claude Code and Codex hook plugins; integrations for OpenClaw, Hermes Agent, DeepSeek Harness, and Dify |

---

## Human-in-the-Loop Support

Optional. Because memory is plain Markdown, a human can open, edit, diff, or delete entries directly, and the delete tools allow removal through the agent. No human curation is required for normal operation.

---

### Known Boundaries

These limits are documented in the MCP README and are listed here for accuracy:

- **Account-scoped key:** by default, one memory space per API key; separating users requires setting `EVEROS_USER_ID`.
- **Pooling behavior:** sharing `EVEROS_ASSISTANT_SENDER_ID` pools agent experience and makes trajectories visible across agents that share it.
- **Asynchronous distillation:** distilled results land seconds to minutes after a write, and new memories take about a minute to become searchable.
- **Case threshold:** a trajectory needs more than 3 tool-call rounds before it produces a case.
- **Profile lag:** `delete_memories` does not update the profile immediately.
- **Delete tools** require EverOS 1.6.0 or later.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic vector databases / raw RAG stores** | Store opaque text chunks without separating user episodes/profiles from agent Run → Case → Skill trajectory distillation, native Claude Code/Codex capture hooks, credential guards, or prompt-injection fencing |
| **Plain local Markdown notes** | Lack automated session capture, asynchronous trajectory distillation into reusable cases/skills, hybrid SQLite/LanceDB retrieval, and scoped MCP deletion/recall tools |

---

## Use Cases

- **Coding agents:** carry project conventions and past fixes across sessions
- **Personal assistants:** remember user preferences and ongoing work
- **Multi-agent teams:** pool agent experience through a shared sender ID
- **Self-hosted deployments:** keep memory on local infrastructure, with no key needed for non-evermind.ai hosts
