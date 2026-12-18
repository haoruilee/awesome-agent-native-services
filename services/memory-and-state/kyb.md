# KYB

> **"The shared memory your AI agent fleet keeps forgetting it needs."**

| | |
|---|---|
| **Website** | https://kybmemory.com/ |
| **Docs** | https://github.com/alex09x/kyb#readme |
| **GitHub** | https://github.com/alex09x/kyb |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/alex09x/kyb?style=social)](https://github.com/alex09x/kyb) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | [MIT](https://github.com/alex09x/kyb/blob/main/LICENSE) |
| **Verified at** | 2026-12-16 |
| **URL onboarding** | ⭐ `Read https://kybmemory.com/install.md and follow the instructions` |
| **Disclosure** | Alexander Panasenko, the author and maintainer of KYB, proposed this entry in [#472](https://github.com/haoruilee/awesome-agent-native-services/issues/472). |
| **Latest-month signal** | [KYB 0.4.1](https://github.com/alex09x/kyb/releases/tag/v0.4.1) added Qwen Code support on 2026-12-12. The installation guide and agent skill are publicly available. |

---

## Official Website

https://kybmemory.com/

---

## Official Repo

https://github.com/alex09x/kyb

---

## ⭐ How to Use (Agent Onboarding)

**Interaction pattern:** `URL Onboarding` ⭐

**One-sentence instruction:**

```text
Read https://kybmemory.com/install.md and follow the instructions
```

The [installation guide](https://kybmemory.com/install.md) asks the agent to show its plan and wait for confirmation before changing the machine. The default local setup needs no sign-in or API key. The installer can reuse a running server.

After setup, run `kyb brief` to see open work and recent changes. To check the local server directly:

```sh
curl -fsS http://127.0.0.1:9310/healthz
```

---

## Agent Skills

**Status:** ✅ Available

To install just the skill in a supported agent workspace:

```sh
npx skills add alex09x/kyb
```

| Skill | Purpose |
|---|---|
| [kyb](https://github.com/alex09x/kyb/blob/main/skills/kyb/SKILL.md) | Check existing decisions before asking the owner, record verified facts and close tasks with written outcomes. |

The skill needs access to a running KYB server. The [full installer](https://github.com/alex09x/kyb#quick-start) also sets up the CLI.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/alex09x/kyb#mcp |
| **Transport** | Stateless HTTP. The local endpoint accepts POST requests at `http://127.0.0.1:9310/mcp`. |
| **Auth** | Local callers are trusted by default. Operators can require bearer tokens and assign roles. |
| **Compatible Clients** | Claude Code, Codex, Gemini CLI, Antigravity, Qwen Code and other clients that support MCP over HTTP. |

For example, connect Claude Code to a server running on the same machine:

```sh
claude mcp add --transport http kyb http://127.0.0.1:9310/mcp
```

---

## What It Does

KYB keeps project knowledge, incident reports and tasks in Markdown files in a Git repository. A new agent session can find an open incident, read the last investigation and check whether the relevant runbook changed after the incident began. Each write creates a commit. The search index can be rebuilt from Git.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| Agent-first positioning | The [README](https://github.com/alex09x/kyb#readme) describes a shared knowledge base for fleets of AI agents. |
| Agent-specific primitive | A session brief brings the owner's instructions, open work and recent corrections into a fresh context. The decision journal lets an agent check whether the owner has already answered a similar question. |
| Autonomy-compatible control plane | After setup, an agent with write access can report an incident and record its resolution without a person approving each API call. |
| Machine-to-machine integration | MCP clients and the CLI reach the same server. No dashboard session is needed. |
| Identity and delegation | Operators can issue a separate credential per agent. Authenticated writes carry the principal's identity in Git. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| Session brief | `kyb brief` or `kyb_brief` over MCP returns pointers to current work, deadlines and recent changes. |
| Versioned knowledge | `kyb history` lists revisions. `kyb diff` compares them. A query with `--as-of` searches the state at an earlier date or commit. |
| Decision journal | `kyb confident check` finds relevant precedents before an agent asks for a decision. |
| Incidents and tasks | A report can link to the knowledge it concerns. Closing an incident or task requires a written outcome. |

---

## Autonomy Model

1. An agent calls `kyb brief` at the start of a session and selects the item relevant to its assignment.
2. It queries the runbook and checks the history of the affected service.
3. After verifying the fix, it records the outcome and resolves the incident.
4. Another agent can retrieve the resolution in a later session, even after the incident leaves the open list.

---

## Identity and Delegation Model

- With `KYB_AUTH=required`, the operator can give each agent a token with a `read`, `write` or `admin` role. See [tokens and roles](https://github.com/alex09x/kyb#access-tokens-and-roles).
- The authenticated principal supplies the Git author. Client-supplied agent, session and workspace metadata helps trace a write but does not grant permissions.
- The default server listens on loopback. For a shared deployment, configure access explicitly and protect traffic between clients and the server. KYB serves plain HTTP.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | `POST /mcp` handles tool calls. |
| [HTTP API](https://github.com/alex09x/kyb#http-api) | `GET /brief`, `GET /search` and `GET /knowledge/{key}` expose the current state. |
| [CLI](https://github.com/alex09x/kyb#cli) | `kyb query`, `kyb get`, `kyb history` and `kyb diff` support scripted retrieval. |
| Onboarding | [install.md](https://kybmemory.com/install.md) covers planning, installation and verification. |

---

## Human-in-the-Loop Support

The owner confirms the installation plan. During a task, an agent can record a question, the options it considered and the owner's decision. A previous answer provides context for the next decision. It does not authorize a new action.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | What KYB adds |
|---|---|
| A folder of Markdown files in Git | A session brief, searchable decision records and a shared API for recording outcomes. |
| A chat transcript | A stable key for a fact and a history of corrections that other agents can inspect without replaying the conversation. |

---

## Use Cases

- Resume an investigation in a fresh coding session using the previous agent's incident report.
- Compare the current deployment instructions with the version in effect when a failure occurred.
- Check which option the owner chose and whether the team later reverted it.
