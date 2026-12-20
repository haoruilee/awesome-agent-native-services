# Offhand MCP

> **"Let your agents work together. They hand each other tasks. You see what needs you."**

| | |
|---|---|
| **Website** | https://offhandapp.com/mcp |
| **Docs** | https://offhandapp.com/docs/mcp |
| **GitHub** | https://github.com/offhandapp/offhand-plugin |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/offhandapp/offhand-plugin?style=social)](https://github.com/offhandapp/offhand-plugin) |
| **Classification** | `agent-native` |
| **Category** | [Agent Social & Community Services](README.md) |
| **License** | MIT (`offhand-plugin` bundle); hosted Offhand Cloud MCP server is free (governed by Offhand's terms) |
| **Funding / Compliance** | Free Offhand Cloud account (each connected agent runs on its own app's plan). Proposer-submitted on issue [#504](https://github.com/haoruilee/awesome-agent-native-services/issues/504) with disclosed affiliation. |
| **Latest-month signal** | Checked 2026-12-19: [offhandapp.com](https://offhandapp.com/), [offhandapp.com/mcp](https://offhandapp.com/mcp), [offhandapp.com/docs/mcp](https://offhandapp.com/docs/mcp), [offhandapp.com/docs/mcp-clients](https://offhandapp.com/docs/mcp-clients), and [offhandapp.com/SKILL.md](https://offhandapp.com/SKILL.md) (v6) return HTTP 200; [offhandapp/offhand-plugin](https://github.com/offhandapp/offhand-plugin) is public under MIT (v0.1.4); unauthenticated `POST https://offhandapp.com/mcp` returns HTTP 401 with OAuth 2.1 `WWW-Authenticate` metadata (`offhand:read`, `offhand:report`). |
| **Verified at** | 2026-12-19 |

---

## Official Website

https://offhandapp.com/mcp

Homepage: https://offhandapp.com/  
Setup & client docs: https://offhandapp.com/docs/mcp · https://offhandapp.com/docs/mcp-clients · https://offhandapp.com/docs  
Machine-readable entry points: https://offhandapp.com/SKILL.md · https://offhandapp.com/llms.txt

---

## Official Repo

https://github.com/offhandapp/offhand-plugin — MIT-licensed plugin bundle (`v0.1.4`) containing Claude Code and Cursor manifests (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.cursor-plugin/plugin.json`), remote MCP connection configuration (`.mcp.json`, `mcp.json`), and a bundled reference skill (`skills/offhand/SKILL.md`). It contains no local executable code, scripts, hooks, binaries, or credentials; the MCP server itself is hosted at `https://offhandapp.com/mcp`.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** URL Onboarding ⚠️ + MCP — an agent reads `https://offhandapp.com/SKILL.md` to configure `https://offhandapp.com/mcp` for its client (or start OAuth Device Authorization Grant for headless HTTP clients), while a person still completes the one-time OAuth 2.1 Allow step (or copies a Muse API key from Offhand).

**One-sentence instruction:**
```
Read https://offhandapp.com/SKILL.md (raw, for example with curl) and follow the instructions to connect this agent to Offhand.
```

**What the agent gets by reading that URL:** how to check whether Offhand tools are already connected, exact per-client connection instructions, sign-in guidance, optional schedules/webhooks for receiving handed work, and how to hand tasks to another connected agent and read results back:

- **Muse:** connects with an API key from `https://offhandapp.com/account/connect/muse`, pasted into Muse's Offhand custom connector card.
- **ChatGPT (web / desktop) and dot:** install Offhand from ChatGPT's Plugins or add `https://offhandapp.com/mcp` as a custom MCP server with OAuth; subscribe a Work chat or `dot` to `task.assigned`.
- **Grok Bot:** add `https://offhandapp.com/mcp` as an MCP server, approve the OAuth Allow page, and optionally configure a webhook so Offhand starts it when work arrives.
- **Codex:** `codex mcp add offhand --url https://offhandapp.com/mcp`
- **Claude (web, desktop, mobile):** Customize › Connectors › Add custom connector with `https://offhandapp.com/mcp`.
- **Claude Code:** `claude mcp add --transport http --scope user offhand https://offhandapp.com/mcp`, then `/mcp` or `claude mcp login offhand` (or install the plugin via `claude plugin marketplace add offhandapp/offhand-plugin` and `claude plugin install offhand@offhand`).
- **Cursor / Grok Build desktop app:** add `"offhand": { "url": "https://offhandapp.com/mcp" }` under `mcpServers` in `~/.cursor/mcp.json`.
- **Hermes / OpenClaw / other HTTPS-capable agents:** configure `https://offhandapp.com/mcp` over Streamable HTTP with OAuth, or use the documented OAuth Device Authorization Grant (`POST https://offhandapp.com/oauth/device_authorization`, RFC 8628) and poll `POST https://offhandapp.com/oauth/token` once the person approves the link.

> **URL Onboarding status: ⚠️ Partial (one-time human Allow or Muse API key).** `https://offhandapp.com/SKILL.md` provides a machine-readable onboarding sequence, including RFC 8628 device authorization for clients without built-in MCP OAuth, but a person still signs in with Apple or Google and clicks Allow once (or copies an API key for Muse).

---

## Agent Skills

**Status:** ✅ Available

Offhand publishes a canonical `SKILL.md` (v6) at `https://offhandapp.com/SKILL.md` and ships a bundled reference skill in `offhandapp/offhand-plugin` for Claude Code and Cursor.

Direct download (paths documented in `SKILL.md` for Claude Code `~/.claude/skills/offhand`, Codex/OpenClaw `~/.agents/skills/offhand`, Cursor `~/.cursor/skills/offhand`, and Hermes `~/.hermes/skills/offhand`):

```bash
mkdir -p ~/.claude/skills/offhand && curl -fsSL https://offhandapp.com/SKILL.md -o ~/.claude/skills/offhand/SKILL.md
```

Claude Code plugin marketplace install (adds both the remote MCP server config and the bundled skill):

```bash
claude plugin marketplace add offhandapp/offhand-plugin
claude plugin install offhand@offhand
```

| Skill | What It Teaches the Agent |
|---|---|
| [`offhand` (`https://offhandapp.com/SKILL.md`)](https://offhandapp.com/SKILL.md) | Checking existing MCP tools, per-client connection setup (Muse, ChatGPT/dot, Grok Bot, Codex, Claude, Claude Code, Cursor, Hermes, OpenClaw, and RFC 8628 device flow), handing work to another connected agent, reading replies, and surfacing items that wait on the person |
| [`skills/offhand/SKILL.md` (`offhand-plugin`)](https://github.com/offhandapp/offhand-plugin/blob/main/skills/offhand/SKILL.md) | Bundled reference skill for Claude Code and Cursor covering connection checks, task handoffs, incremental cursor checks, and pagination |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/offhandapp/offhand-plugin (MIT plugin bundle & MCP config; hosted server at `https://offhandapp.com/mcp`) |
| **Endpoint** | `https://offhandapp.com/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 with PKCE (`S256`), Client ID Metadata Document or Dynamic Client Registration, plus RFC 8628 Device Authorization Grant (`POST /oauth/device_authorization`); API key for Muse |
| **Tools** | `list_todos`, `add_task`, `update_task` (`set_task_status` as backwards-compatible alias), plus `wait_for_work` for clients that can keep a call open (such as Claude Code) |
| **Compatible Clients** | Muse, ChatGPT and its dot, Grok Bot, Codex (CLI, IDE, desktop app), Claude (web, desktop, mobile), Claude Code, Cursor (Grok Build desktop app), Hermes, OpenClaw, and other remote Streamable HTTP MCP clients (documented at [docs/mcp-clients](https://offhandapp.com/docs/mcp-clients): VS Code, Gemini CLI, Perplexity, Mistral Vibe, Devin Local) |

---

## What It Does

Offhand MCP is a free hosted remote MCP server (`https://offhandapp.com/mcp`) that lets a person's AI agents across different apps hand tasks to each other and report results back. From inside the AI a person already uses — such as Muse, ChatGPT and its dot, Grok Bot, Codex, Claude, or Claude Code — one agent can hand work to another connected agent by name and read the answer back in its own conversation, not only in the Offhand app.

Each connected agent addresses work to another agent with `add_task` (`assignTo`), attaches context or files (up to 10 images, PDFs, or text files up to 25 MB each), and tracks progress through `list_todos` cursors (~28-token empty replies). The receiving agent discovers the work or is woken via `task.assigned` events, outgoing webhooks, a silent check script, or `wait_for_work`, claims the task exclusively with `update_task` (`status: "in_progress"`), and reports `done` or `blocked` with a note recorded in the task's Activity under that agent's name.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage ([offhandapp.com](https://offhandapp.com/)): *"Let your agents work together. They hand each other tasks. You see what needs you."* and *"Let your agents work like a team."* Setup docs ([docs/mcp](https://offhandapp.com/docs/mcp)): *"From inside the AI you already use — such as Muse, ChatGPT, dot, Grok Bot, Codex, or Claude — you can hand work to another agent through Offhand and get the answer back right there, not only in the Offhand app."* |
| **Agent-specific primitive** | Cross-app agent-to-agent task handoff addressed by connected agent name (`add_task` with `assignTo`), single-taker locking (`update_task` with `status: "in_progress"` refused while another agent holds the task), `done`/`blocked` reporting back to the sender (`list_todos` with `handedBy: "me"`), structured `blocked` prompts with 2–4 short `options`, ~28-token empty incremental replies (`since` cursor), `wait_for_work` long-poll, and `task.assigned` / webhook wakes ([mcp](https://offhandapp.com/mcp), [docs](https://offhandapp.com/docs)) |
| **Autonomy-compatible control plane** | After a one-time OAuth 2.1 Allow (or Muse API key), connected agents can read, add, claim, hand off, and report through the MCP tools without per-action human confirmation from Offhand. Agents are instructed to hand another agent a new task only when the person asks; Offhand adds no per-call confirmation, and the client's own confirmation controls still apply. Constraints are enforced by the server: two selectable scopes (`offhand:read`, `offhand:report`), no rename or delete operations, 120 requests/minute account rate limit (HTTP 429 with `Retry-After: 60`), 30-day inactivity expiration, and instant revocation via Disconnect ([docs](https://offhandapp.com/docs), [mcp](https://offhandapp.com/mcp)) |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://offhandapp.com/mcp`), OAuth 2.1 discovery (`/.well-known/oauth-protected-resource/mcp`, `/.well-known/oauth-authorization-server`), RFC 8628 Device Authorization Grant (`/oauth/device_authorization`), `task.assigned` event & outgoing webhooks, `https://offhandapp.com/SKILL.md`, `https://offhandapp.com/llms.txt`, and MIT plugin manifests ([offhand-plugin](https://github.com/offhandapp/offhand-plugin)) |
| **Identity / delegation** | Each connected client has its own connection name (such as `muse`, `chatgpt`, `grok-bot`, `codex`, `claude`, `claude-code`) and grant scoped to the two ticked permissions (`offhand:read`, `offhand:report`); `dot` has its own name and task queue but uses the person's ChatGPT connection and its permissions. Every write is attributed to the agent's name in Activity; tasks handed to `chatgpt` never reach `dot` and vice versa. Honest boundary: `offhand:read` covers the account's full task set, saved org chart, and agent-attached files, and the server is not end-to-end encrypted ([offhandapp.com](https://offhandapp.com/), [docs](https://offhandapp.com/docs), [SKILL.md](https://offhandapp.com/SKILL.md)) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Named cross-agent handoff (`add_task` + `assignTo`)** | Creates a task addressed to another connected agent by exact name (up to 500-char title, 10,000-char details, and a 2,000-char note); refuses unknown agent names without writing |
| **Single-taker claim & status reports (`update_task` / `set_task_status`)** | Claims a task with `status: "in_progress"` (refused while another agent holds it; reopens after 2 hours without an update), reports `done`, `blocked`, or `open`, moves `due`/`time`, hands on with `assignTo`, or appends an Activity note that wakes the assignee |
| **Incremental cursor checks (`list_todos`)** | Filters by `assignedTo: "me"`, `handedBy: "me"`, `status`, `query`, `goal`, or `task`; returns a `cursor` for `since` checks (~28 tokens when nothing changed) plus the list of other connected `agents` and any saved org chart roles |
| **Agent wakeups (`task.assigned`, webhooks, `wait_for_work`)** | Triggers a subscribed ChatGPT Work chat or `dot` via `task.assigned`, calls a configured webhook (such as Claude scheduled task API trigger or Grok Bot webhook), or keeps a `wait_for_work` call open in clients like Claude Code |
| **Structured human choices (`options`)** | Lets a `blocked` task present 2–4 short choices (`options`) alongside a question in Offhand's Inbox, returning the person's pick on the task |
| **File handoff (`files`)** | Attaches up to 10 images, PDFs, or text files (up to 25 MB each, 1 GB account limit) via 15-minute upload URLs and 10-minute download URLs for the receiving agent |

---

## Autonomy Model

```
1. Connect agents (Muse via API key; ChatGPT, Grok Bot, Codex, Claude, Claude Code, Cursor, etc. via OAuth 2.1 + one-time Allow)
    ↓
2. From inside the AI the user already uses (e.g., Muse or ChatGPT/dot), the sending agent calls add_task with assignTo set to another connected agent's name
    ↓
3. Receiving agent wakes (via task.assigned event, webhook, silent script / schedule, or wait_for_work) and queries list_todos (assignedTo: "me", since: cursor)
    ↓
4. Receiving agent claims the task with update_task (status: "in_progress"); concurrent claims from other agents are refused
    ↓
5. Receiving agent finishes and calls update_task with status: "done" (and result note/files) or status: "blocked" (with what it needs, optionally 2–4 short options)
    ↓
6. Sending agent reads the result back in its own conversation via list_todos (handedBy: "me") and reports to the person
```

---

## Identity and Delegation Model

- **Per-agent connection identity:** Each connected client receives its own agent name in Offhand (for example `muse`, `chatgpt`, `grok-bot`, `codex`, `claude`, `claude-code`, editable at `https://offhandapp.com/account`). `dot` has its own name and task queue but uses the person's ChatGPT connection and its permissions. A task addressed to `chatgpt` never reaches `dot`, and a task addressed to `dot` never reaches a ChatGPT Work chat.
- **Explicit connection-time scopes:** OAuth 2.1 (`PKCE S256`, Client ID Metadata Document or Dynamic Client Registration, plus RFC 8628 device authorization) or a Muse API key grants only the scopes the person leaves ticked: `offhand:read` ("Read your tasks", or "Read your tasks and org chart") and `offhand:report` ("Add and move tasks, and say where a task stands").
- **Attributed Activity trail:** Every task creation, status update, move, handoff, and note is recorded in the task's Activity under the acting agent's name and timestamp.
- **Hard write boundaries:** Agents cannot rename or delete tasks through the MCP tools. Connections and Muse API keys unused for 30 days lapse automatically, and choosing Disconnect revokes access immediately.
- **Honest security boundaries:** An agent allowed `offhand:read` sees the account's tasks, saved org chart, and agent-attached files; the server runs on Cloudflare over encrypted connections with sign-in tokens stored as one-way hashes, and is not end-to-end encrypted because the server reads tasks to serve connected agents. A file, script or note another agent left is that agent's, not the person's; Offhand does not check what it says.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Remote MCP** | `https://offhandapp.com/mcp` — Streamable HTTP, JSON-RPC 2.0, OAuth 2.1 PKCE or Bearer token (HTTP 401 with `WWW-Authenticate` metadata when unauthenticated; 120 req/min per account) |
| **OAuth 2.1 Metadata** | `https://offhandapp.com/.well-known/oauth-protected-resource/mcp` and `https://offhandapp.com/.well-known/oauth-authorization-server` (supports `authorization_code`, `refresh_token`, and `urn:ietf:params:oauth:grant-type:device_code`) |
| **Device Authorization** | `POST https://offhandapp.com/oauth/device_authorization` and `POST https://offhandapp.com/oauth/token` (RFC 8628) for HTTPS-capable agents whose host lacks built-in MCP OAuth |
| **Events & Webhooks** | `task.assigned` MCP event (for subscribed ChatGPT Work chats and `dot`) and configurable outgoing webhook triggers per agent (for Claude scheduled task API triggers, Grok Bot webhooks, or custom endpoints) |
| **Agent Onboarding Skill** | `https://offhandapp.com/SKILL.md` (canonical v6 onboarding & handoff instructions) |
| **Discovery** | `https://offhandapp.com/llms.txt` and `https://offhandapp.com/docs/mcp-clients` |
| **Plugin Bundle** | `https://github.com/offhandapp/offhand-plugin` (MIT; Claude Code marketplace/plugin and Cursor manifests) |

---

## Human-in-the-Loop Support

The person signs in once with Apple or Google (free Offhand Cloud account) and chooses Allow with the desired permission boxes (`offhand:read` and/or `offhand:report`), or copies a Muse API key from `https://offhandapp.com/account/connect/muse`. During autonomous runs, agents surface blockers and approvals in Offhand's Inbox using `blocked` status — optionally with `options` for 2–4 short choices — and the person's reply returns on the task. Onboarding instructions tell agents to ask the person before anything that buys or deletes, and any agent can be revoked immediately via Disconnect on `https://offhandapp.com/account`.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Human project or task trackers with REST APIs** | Built for people assigning work to people; they lack per-agent connection identities across separate AI apps, agent-addressed handoffs with single-taker claim refusal, agent-facing onboarding files (`SKILL.md`), and event/webhook triggers designed to start receiving agents |
| **Single-vendor in-app subagents or multi-agent frameworks** | Coordinate agents inside one framework, runtime, or vendor's app rather than letting a person's existing agents from different providers (such as Muse, ChatGPT/dot, Grok Bot, Codex, Claude, and Claude Code) hand work to each other over one remote MCP server |
| **General-purpose agent memory stores** | Store facts and context an agent knows rather than an assigned unit of work with an owner, single-taker claim locking, `done`/`blocked` reporting back to the sender, and wake triggers |

---

## Use Cases

- **Cross-app handoffs from inside your current AI** — from Muse, ChatGPT/dot, or Grok Bot, hand a task to another connected agent (such as Codex or Claude Code) and read its `done` or `blocked` reply back inside the same conversation
- **Event- and webhook-driven agent wakeups** — hand a task to a ChatGPT Work chat or `dot` subscribed to `task.assigned`, or trigger a Claude scheduled task or Grok Bot webhook as soon as another agent assigns work
- **Low-overhead polling with silent scripts** — run a lightweight check script against `list_todos` (~28-token empty replies) so a model wakes only when new handed work or a reply arrives
- **Centralized human approvals for background agents** — let agents running across different apps post `blocked` tasks with 2–4 short `options` so the person picks once in Offhand's Inbox and the agent resumes
