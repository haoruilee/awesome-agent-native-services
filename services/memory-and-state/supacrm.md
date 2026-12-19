# supacrm

> **"The CRM that fills itself. Just ask your AI."**

| | |
|---|---|
| **Website** | https://supacrm.ai |
| **Docs** | https://supacrm.ai/docs |
| **GitHub** | https://github.com/alexandre-sarfati/supacrm |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/alexandre-sarfati/supacrm?style=social)](https://github.com/alexandre-sarfati/supacrm) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | AGPL-3.0 (server and packages), MIT (`kit/`) |
| **Latest-month signal** | Checked 2026-12-18: [supacrm.ai](https://supacrm.ai), [supacrm.ai/docs](https://supacrm.ai/docs) and [supacrm.ai/llms.txt](https://supacrm.ai/llms.txt) return HTTP 200; [alexandre-sarfati/supacrm](https://github.com/alexandre-sarfati/supacrm) is AGPL-3.0, 4 stars, latest release `v0.1.0` (2026-12-08). The remote MCP endpoint answers HTTP 401 with an OAuth challenge until sign-in. |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://supacrm.ai

---

## Official Repo

https://github.com/alexandre-sarfati/supacrm — server and packages (AGPL-3.0), plus the MIT assistant kit (`kit/`)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** URL Onboarding ⚠️ + MCP — the agent starts from one URL (`llms.txt`) and can add the remote MCP server itself for local coding agents; a person completes the OAuth sign-in once, and hosted assistants (Claude, ChatGPT) require the person to add the connector.

**One-sentence agent instruction:**
```
Read https://supacrm.ai/llms.txt and follow the instructions to set up supacrm.
```

**What the agent gets by reading that URL:** where it runs (hosted assistant vs local coding agent), the exact MCP setup per client (`claude mcp add --transport http supacrm https://mcp.supacrm.ai/mcp`, `codex mcp add supacrm --url https://mcp.supacrm.ai/mcp`, Cursor, VS Code, Windsurf configs), the sign-in step, and the two tools (`supacrm_ask`, `supacrm_log`). For Claude Code, Codex, Cursor, VS Code and Windsurf the agent runs the command itself; for Claude and ChatGPT the page tells the agent to give the human the two connector steps and stop. A person still completes the OAuth sign-in (Google or email link).

Self-host quick start (Docker, with an invented demo workspace):
```bash
git clone https://github.com/alexandre-sarfati/supacrm && cd supacrm
docker compose up -d
docker compose exec supacrm pnpm -s cli key demo alexandre
```
Then connect an assistant to `http://localhost:3405/mcp` (`Authorization: Bearer <key>`).

---

## Agent Skills

**Status:** ⚠️ Not yet published in a public skills registry — three kit skills ship in the repo (`crm-listen`, `crm-brief`, `crm-next-action`), installed locally by `kit/install.sh` for omp or Claude Code.

| Skill | What It Teaches the Agent |
|---|---|
| `crm-listen` | Catch the book up: new mail, WhatsApp, LinkedIn, bookings and campaign replies not yet in the CRM; attach or discard strangers |
| `crm-brief` | Brief one person from raw messages across channels, with every quote checked against the message it names |
| `crm-next-action` | The day's due list and one person's next step, with a fixed rule table as second opinion and a draft checker |

Search community skills: `npx clawhub@latest search supacrm`. See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/alexandre-sarfati/supacrm |
| **Endpoint** | `https://mcp.supacrm.ai/mcp` (hosted) or `http://localhost:3405/mcp` (self-hosted) |
| **Transport** | Streamable HTTP (hosted: OAuth 2.1 with PKCE and dynamic client registration); stdio bridge via `npx -y mcp-remote https://mcp.supacrm.ai/mcp` for Claude Desktop; personal key (`Authorization: Bearer bk_…`) on a self-hosted copy |
| **Tools** | `supacrm_ask` (read: one person with everything said and every id, who wrote lately, a read-only `SELECT`) and `supacrm_log` (append one dated, signed, idempotent line about one person: `signal`, `facts`, `brief`, `done`, `correct`, `next` reminder, `support`) |
| **Registry** | Official MCP Registry: `io.github.alexandre-sarfati/supacrm` |
| **Compatible Clients** | Claude, ChatGPT, Claude Code, Codex, Cursor, VS Code, Windsurf, OMP; Gemini CLI extension (`gemini extensions install https://github.com/alexandre-sarfati/supacrm`) |

---

## What It Does

supacrm is an open-source CRM that an AI assistant reads and writes over MCP: one Postgres, one row per person, two tools. Records that share an email, phone, WhatsApp or LinkedIn id are merged into one person on exact ids (never on a name alone), and each event from connected channels — Gmail, WhatsApp, LinkedIn, Cal.com, calls, Stripe, support tickets, forms, other CRMs, any webhook — lands on the right person's row. Give your assistant a memory for people: you do not open a CRM, you ask.

The server holds no model: the assistant does the thinking, the ranking is fixed rules, and every line written to the book is dated, signed with the member's name, idempotent and traceable to the message it came from. It remembers and never sends: nothing in the server can send a message; a reply leaves only from the user's own accounts after their yes. Hosted is free today; self-hosting with Node and Postgres, or Docker, stays free.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage: *"The CRM that fills itself. Just ask your AI."*; README: *"supacrm is an open-source CRM that your AI assistant reads and writes over MCP… You don't open a CRM. You ask."*; `llms.txt` is the agent's onboarding guide ([supacrm.ai](https://supacrm.ai), [llms.txt](https://supacrm.ai/llms.txt), [GitHub](https://github.com/alexandre-sarfati/supacrm)) |
| **Agent-specific primitive** | Two MCP tools only — `supacrm_ask` (read) and `supacrm_log` (append) — over a person-centric book with dated, signed, idempotent lines, id merge across channels on exact ids, and a read-only SQL role scoped to the workspace |
| **Autonomy-compatible control plane** | Once connected, the assistant asks and logs with no per-action human confirmation; reminders are set by `supacrm_log` (`next`); the assistant can add the remote MCP server itself for Claude Code, Codex, Cursor, VS Code and Windsurf; hosted connector sign-in is one-time OAuth |
| **M2M integration surface** | Remote Streamable HTTP MCP (`https://mcp.supacrm.ai/mcp`, OAuth 2.1 + PKCE + dynamic client registration), self-hosted HTTP MCP (`/mcp`, Bearer key), any webhook with per-tool addresses and ready mappings, Gemini CLI extension, `llms.txt` |
| **Identity / delegation** | OAuth 2.1 per-person sign-in (Google or email link) or per-member personal key; every line is signed with the member's name; idempotent writes; read-only SQL role per workspace; outside text reaches the model fenced as data (`SECURITY.md`); no send capability in the server |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`supacrm_ask`** | Reads: one person with everything said and every id, who wrote lately, or one read-only `SELECT` run as a workspace-scoped read-only database role |
| **`supacrm_log`** | Appends one dated, signed, idempotent line about one person (`signal`, `facts`, `brief`, `done`, `correct`, `next` reminder, `support`); creates a new person by name |
| **One row per person** | Records sharing an email, phone, WhatsApp or LinkedIn address are merged on exact ids; a name-only match is never made — it asks |
| **Channel feed / webhook** | One address per tool with ready mappings for Gmail, WhatsApp, LinkedIn, Cal.com, Calendly, Stripe, Intercom, Crisp, Zendesk, Slack, Telegram, Zoom, Aircall, Ringover, HubSpot, Pipedrive, lemlist, Smartlead, forms and automation |
| **`llms.txt` onboarding** | Machine-readable setup guide that tells an agent where it runs and how to connect (hosted assistant, local coding agent, or other client) |
| **Assistant kit (`kit/`, MIT)** | Three skills (`crm-listen`, `crm-brief`, `crm-next-action`), a mailbox collector and a guard; local-only, sends only from the user's own accounts on their yes |

---

## Autonomy Model

```
Agent reads https://supacrm.ai/llms.txt and follows the setup for its host
    ↓
Local coding agent: runs `claude mcp add --transport http supacrm https://mcp.supacrm.ai/mcp` (or the Codex/Cursor/VS Code/Windsurf equivalent)
Hosted assistant (Claude, ChatGPT): gives the person the two connector steps, then waits
    ↓
Person completes the OAuth sign-in once (Google or email link); the workspace is created on first sign-in
    ↓
Agent calls supacrm_ask ("who is Maya, what did she say last?") and supacrm_log ("I just called Sara, remind me today")
    ↓
Every line is dated, signed and idempotent; channels keep filling the book by webhook; reminders are read back by the agent
```

---

## Identity and Delegation Model

- **Per-person OAuth identity**: each member signs in through OAuth 2.1 (Google or email link) with PKCE and dynamic client registration; a self-hosted copy issues per-member personal keys (`Authorization: Bearer bk_…`).
- **Signed, attributable writes**: every line `supacrm_log` appends is dated and signed with the member's name; writes are idempotent so a retry never duplicates.
- **Scoped read**: `supacrm_ask` can run a read-only `SELECT` under a database role that can only read its own workspace.
- **No send, no model**: the server has no model, no embedding and no prompt of its own; nothing in it can send a message, and text written by outsiders reaches the model fenced as data (`SECURITY.md`).
- **Workspace isolation**: every row is scoped to its workspace; a self-hosted copy keeps everything in the user's own Postgres, analytics off by default.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://mcp.supacrm.ai/mcp` — Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration; HTTP 401 with an OAuth challenge until sign-in |
| Local MCP | `http://localhost:3405/mcp` — self-hosted (Docker or Node + Postgres), personal key `Authorization: Bearer bk_…` |
| MCP over stdio | `npx -y mcp-remote https://mcp.supacrm.ai/mcp` (for clients such as Claude Desktop that launch servers as commands) |
| Agent onboarding | `https://supacrm.ai/llms.txt` (and `llms-full.txt`); `set up supacrm - https://supacrm.ai/llms.txt` |
| Registry | Official MCP Registry: `io.github.alexandre-sarfati/supacrm` |
| Extension | Gemini CLI: `gemini extensions install https://github.com/alexandre-sarfati/supacrm` |
| Webhooks | One address per tool for channels and automation; any tool that sends a webhook plugs in |
| Assistant kit | `kit/install.sh` (omp or Claude Code), three skills, local mailbox/WhatsApp collector, guard |

---

## Human-in-the-Loop Support

The person completes the one-time OAuth sign-in and adds the connector for hosted assistants (Claude, ChatGPT); for a self-hosted copy they make a workspace and a personal key. The board (`/pipeline`) exists to look and correct, not to type; a message leaves only from the user's own accounts, after their yes. The assistant kit's guard blocks send, draft, booking and call unless the user said go, and its next-action flow asks the person one question when its rule table and the agent disagree.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **HubSpot / Pipedrive / Salesforce** | Human-first CRMs where the agent is a later integration; the record is typed by people, and the system is not built around one read tool and one append tool for an assistant |
| **mem0 / Zep / vector memory** | Generic memory stores for facts and conversations; no person entity, no channel feed, no dated signed CRM record, no reminders a team works from |
| **Notion / Airtable with an MCP server** | Human workspaces with an MCP layer; rows and links are authored by hand, with no id merge across channels, no signed append log and no read-only SQL role per workspace |
| **Twenty / Monica (open-source CRMs)** | Twenty is a CRM you build and open; Monica is a personal CRM for family and friends; neither is a two-tool MCP memory an assistant reads and writes by default |

---

## Use Cases

- **Pre-call brief** — "Brief me on Maya before my 3pm": who she is, what she said, what was promised, each line traced to its source
- **Log what just happened** — "I just called Sara, she wants a proposal, remind me today": one `supacrm_log` call writes the dated, signed line and the reminder
- **One person, every channel** — email, WhatsApp, LinkedIn, calls, bookings, payments and forms land on one row, matched on exact ids
- **Team book without a data-entry habit** — hosted free or self-hosted; the assistant asks and logs, the board is there to look and correct
- **Inbound pipeline memory** — a webhook from any tool, or an import from HubSpot, Pipedrive, Salesforce, Attio or Apollo
