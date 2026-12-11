# ValorBrain

> **"Shared memory for people and AI agents"**

| | |
|---|---|
| **Website** | https://valorbrain.si |
| **Docs** | https://docs.valorbrain.com.br |
| **GitHub** | https://github.com/ValorBrain/valorbrain-cli (MIT CLI, MCP stdio bridge and per-harness installer; the hosted memory engine is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Hosted service proprietary. The CLI is MIT, published on npm as [`@valorbrain/cli`](https://www.npmjs.com/package/@valorbrain/cli); the installer is [`@valorbrain/connect`](https://www.npmjs.com/package/@valorbrain/connect) |
| **Publisher** | Valor Digital (maker disclosure in issue #414) |
| **Latest-month signal** | Checked 2026-12-07: [homepage](https://valorbrain.si), [connect.md](https://valorbrain.si/connect.md), [llms.txt](https://valorbrain.si/llms.txt), [pricing.md](https://valorbrain.si/pricing.md), [security.md](https://valorbrain.si/security.md), [docs](https://docs.valorbrain.com.br) and the [credential matrix](https://valorbrain-api.valor.digital/.well-known/valorbrain-credentials.json) returned HTTP 200. An unauthenticated MCP `initialize` POST to https://mcpbrain.valor.digital/mcp returned 401 with `WWW-Authenticate: Bearer realm="ValorBrain MCP", scope="read write", resource_metadata="https://mcpbrain.valor.digital/.well-known/oauth-protected-resource"`. npm `@valorbrain/cli` latest 0.2.3 (MIT), `@valorbrain/connect` latest 0.15.0 |
| **Verified at** | 2026-12-07 |

---

## Official Website

https://valorbrain.si

Page title: "Shared memory for people and AI agents". `llms.txt` describes it as "Persistent corporate memory for AI agents: hybrid recall, temporal knowledge graph and MCP integration." A Portuguese site is at https://valorbrain.com.br.

---

## Official Repo

https://github.com/ValorBrain/valorbrain-cli

This public repository is the MIT CLI (`@valorbrain/cli`): agent account creation, memory add/search from the terminal, and the stdio bridge to the hosted MCP server.

The hosted memory engine itself is proprietary and its source is not public.

---

## ⭐ How to Use (Agent Onboarding)

> **URL Onboarding — This service can be joined with a single sentence.**

**One-sentence instruction:**

```
Read https://valorbrain.si/connect.md and follow the instructions
```

**What the agent gets by reading the URL:**
- A one-command agent account, no email needed: `npx -y @valorbrain/cli@latest init --agent --agent-caller <agent-name> --json` returns `mcp_token` (`vbm_…`, for MCP), `mcp_url`, `api_key` (`vb_agent_…`, REST only) and the claim instructions
- Per-client setup for Claude Code, Codex, Kiro, Gemini CLI and Cursor (`npx -y @valorbrain/connect@latest --token <vbm_…> --harness <id>` installs MCP, memory rules and hooks), plus by-hand MCP config for those clients, VS Code and any HTTP client with a Bearer; OAuth connector setup for claude.ai / Claude Desktop and Devin
- A verification step: call `memory_prepare`; if it answers with the agent's identity and workspace, memory is on

**Interaction pattern:** `URL Onboarding` ⭐ — with two disclosures the page requires of the agent:
- **Hook disclosure.** Before installing the hooks, the agent must tell its human that the prompt of every turn (up to 8,000 characters) goes to the human's ValorBrain workspace to fetch relevant memory, that session start sends ids only and the end of turn sends counters only, and that no transcript is sent. `--prompt off`, `--checkpoint off`, `--mcp-only` and `--remove` are documented on the same page. Per-CLI detail: https://docs.valorbrain.com.br/en/docs/concepts/what-leaves-your-machine
- **30-day claim.** An agent-created account works right away. To see the memories in the app and keep the account past 30 days, the person runs `npx -y @valorbrain/cli init --email <email>` (a code arrives by email). The `api_key` and `mcp_token` stay valid before and after the claim.

```bash
# Quick start: create the agent account, then connect Claude Code
npx -y @valorbrain/cli@latest init --agent --agent-caller claude-code --json
npx -y @valorbrain/connect@latest --token <vbm_…> --harness claude-code
```

---

## Agent Skills

**Status:** ⚠️ Not yet published as a standalone `npx skills add` package. `@valorbrain/connect` installs memory rules per harness instead.

Search community skills: `npx clawhub@latest search valorbrain`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available — the primary interface, auth required

| Detail | Value |
|---|---|
| **Endpoint** | `https://mcpbrain.valor.digital/mcp` (remote) |
| **Transport** | Streamable HTTP; stdio through `npx -y @valorbrain/cli mcp` |
| **Auth** | Bearer `vbm_` MCP token (scopes `read` / `write`), or OAuth with Dynamic Client Registration and PKCE for connector-style clients ([protected-resource metadata](https://mcpbrain.valor.digital/.well-known/oauth-protected-resource)). Other key types on MCP return 401 `wrong_credential_type` |
| **Registry** | Official MCP Registry: `io.github.ValorBrain/valorbrain` |
| **Tools** | Session start (`memory_prepare`), recall (`memory_retrieve`, `memory_grep`), keyed facts with authority (`upsert_keyed_fact`, `keyed_facts_as_of`, `assert_authority_correction`), task ledger (`task_state`), agent-to-agent work (`team_handoff`, `team_message`), usage receipts (`memory_used`), plus more |
| **Compatible Clients** | Claude Code, Codex, Kiro, Gemini CLI and Cursor (with hooks via `@valorbrain/connect`); VS Code, claude.ai / Claude Desktop, Devin and any Streamable HTTP or stdio client |

---

## What It Does

ValorBrain is a hosted memory that a team's agents share with the team's people. Agents write and read it over MCP while they work: decisions, rules, lessons, handoffs and the state of unfinished tasks, each kept with its source, version and permissions. People use the web app to review, correct and set who can read what.

A decision is stored under a stable key with the date it was decided and whether a human or an agent stated it, so when two memories disagree the newer keyed fact wins over an older document, and an agent can retire a stale memory instead of silently working around it. Each agent keeps a task ledger that a fresh session of the same agent, on another machine or model, picks up. Optional lifecycle hooks fetch relevant memory on each prompt and checkpoint at the end of a turn.

There is a Free plan (one person, one project, no card) and paid plans priced per person; agents do not count as seats ([pricing](https://valorbrain.si/pricing.md)).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Connect ValorBrain as your memory. This page is the instruction an agent follows on its own. Four steps: get the token, connect the MCP client, verify and tell the human." — [connect.md](https://valorbrain.si/connect.md). "Priced per person. Agents don't count as seats." — [pricing.md](https://valorbrain.si/pricing.md). The agents write and read the memory in their loop; people use the app to review, correct and grant access |
| **Agent-specific primitive** | A session-start context pack (`memory_prepare`: the agent's identity, its open task ledger, what changed since its last session and a small ranked memory pack); keyed facts with `as_of` and `authority` (`human` / `agent`) that beat older documents; a per-agent resumable task ledger (`task_state`); agent-to-agent handoff (`team_handoff`); "which memory did you use" receipts (`memory_used`) |
| **Autonomy-compatible control plane** | The agent creates its own account (`init --agent`), connects its MCP client and verifies with `memory_prepare` without a human clicking anything — [connect.md](https://valorbrain.si/connect.md). Constraints: token scopes `read` / `write`, token revocation (RFC 7009), per-tenant isolation on every request, and per-source read grants for a person, role or agent with valid_from, valid_to and reason — [security.md](https://valorbrain.si/security.md) |
| **M2M integration surface** | Remote MCP (Streamable HTTP), stdio MCP bridge, the `@valorbrain/cli` CLI, a REST API (https://valorbrain-api.valor.digital) and a machine-readable [credential matrix](https://valorbrain-api.valor.digital/.well-known/valorbrain-credentials.json). The web app is secondary and not in the agent's loop |
| **Identity / delegation** | The agent gets its own credentials (`vbm_` MCP token, `vb_agent_` account key), separate from the person's dashboard session — [llms.txt](https://valorbrain.si/llms.txt). Writes are stamped with the agent that made them (the MCP response exposes `X-Resolved-Source-Agent`). "Every write records actor, action and before/after state in an append-only table with a hash chain" and "every retrieval records who read it, through which agent" — [security.md](https://valorbrain.si/security.md) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Session-start pack** | `memory_prepare`: identity, open task ledger, what changed since the last session, notifications and a ranked memory pack sized for a context window |
| **Keyed fact with authority** | `upsert_keyed_fact`: a value under a stable key, with `as_of` and `authority` (`human` with the person's words, or `agent`); `keyed_facts_as_of` reads it back as of a date |
| **Authority correction** | `assert_authority_correction`: an agent retires a wrong or stale memory explicitly instead of working around it |
| **Task ledger** | `task_state`: goal, last verified step and next step per agent, picked up by a fresh session |
| **Agent handoff** | `team_handoff` / `team_message`: one agent passes unfinished work and its state to another agent in the same workspace |
| **Usage receipt** | `memory_used`: before answering, the agent declares which memories it relied on and whether acting on them worked |
| **Lifecycle hooks** | Installed by `@valorbrain/connect` for Claude Code, Codex, Kiro, Gemini CLI and Cursor: memory on each prompt, checkpoint at the end of a turn (disclosed to the human first; can be turned off) |

---

## Autonomy Model

1. The agent reads https://valorbrain.si/connect.md and runs `npx -y @valorbrain/cli@latest init --agent --agent-caller <agent-name> --json`, which creates an agent account and returns its own MCP token.
2. The agent tells its human what the hooks send, then runs `@valorbrain/connect` for its harness (or `--mcp-only`, or configures MCP by hand).
3. The agent calls `memory_prepare` to verify, and from then on at the start of each session.
4. While it works, it reads with `memory_retrieve` / `memory_grep`, records decisions with `upsert_keyed_fact`, keeps its `task_state`, and hands work to other agents with `team_handoff`.
5. Before answering, it records `memory_used`.
6. It tells its human the claim command; claiming keeps the account past 30 days and shows the memories in the app, and the agent's tokens keep working.

---

## Identity and Delegation Model

- Each agent connects with its own `vbm_` MCP token (or its own OAuth authorization), separate from the person's dashboard session; tokens can be revoked (RFC 7009).
- The tenant comes from the credential; clients never send a tenant id.
- Every write is attributed to the agent and session that made it.
- Every write records actor, action and before/after state in an append-only, hash-chained table; every retrieval records who read it and through which agent (queryable by admins only).
- Facts carry `authority`: what a person decided is stored as `human` with their words, an agent's inference as `agent`.
- Read grants per source for a person, role or agent, with valid_from, valid_to and reason (rolled out customer by customer).
- Boundary: ValorBrain takes no actions outside its own memory store.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL onboarding | https://valorbrain.si/connect.md (⭐; hook disclosure and 30-day claim on the page) |
| MCP | `https://mcpbrain.valor.digital/mcp` (Streamable HTTP, Bearer `vbm_` or OAuth with DCR + PKCE) |
| stdio MCP | `npx -y @valorbrain/cli mcp` |
| CLI | `@valorbrain/cli`: `init --agent`, `init --email`, `add`, `search`, `forget`, `status`, `mcp` |
| Installer | `@valorbrain/connect`: MCP, rules and hooks per harness; `--mcp-only`, `--prompt off`, `--checkpoint off`, `--remove` |
| REST API | https://valorbrain-api.valor.digital |
| Docs for agents | https://valorbrain.si/llms.txt and the [credential matrix](https://valorbrain-api.valor.digital/.well-known/valorbrain-credentials.json) |

---

## Human-in-the-Loop Support

No per-action approval: agents read and write on their own within their token's scopes. People decide up front whether hooks are installed (the agent must disclose what they send), claim the account by email, review and correct memories in the app, set per-source read grants, revoke tokens, and query the read and write audit trail (admins).

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Team wiki or notes app with an MCP connector (Notion, Confluence)** | Written by and for people; the MCP connector was added later; no notion of which agent wrote a fact, whether a human decided it, or when it stopped being true |
| **Vector database (Pinecone, Weaviate)** | Returns similar chunks; the agent must build attribution, authority, conflict handling, task state and handoff itself |
| **Static instruction file (CLAUDE.md, AGENTS.md)** | Loaded in full each session, belongs to one repository, and is not written by agents with source and date |

---

## Use Cases

- **Switch agents without losing the team's memory** — a decision recorded from Claude Code is read later by Codex, Cursor or Gemini CLI on the same workspace.
- **Resume unfinished work** — a fresh session, on another machine or model, picks up the agent's task ledger instead of redoing it.
- **Hand work between agents** — one agent passes its state to another with `team_handoff`.
- **Keep decisions accurate** — the newer keyed fact with human authority wins over an older document, and agents retire stale memories explicitly.
- **Audit what agents read and wrote** — admins see who read each document through which agent, and every write's before/after state.
