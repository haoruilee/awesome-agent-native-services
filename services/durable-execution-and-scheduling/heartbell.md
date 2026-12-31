# Heartbell

> **"Cron job monitoring your agent sets up itself."**

| | |
|---|---|
| **Website** | https://heartbell.dev/?ref=agent-native-services |
| **Docs** | https://heartbell.dev/AGENTS.md |
| **GitHub** | https://github.com/jarbaslabs/heartbell |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/jarbaslabs/heartbell?style=social)](https://github.com/jarbaslabs/heartbell) |
| **Classification** | `agent-native` |
| **Category** | [Durable Execution & Scheduling Services](README.md) |
| **License** | Docs, GitHub Action and agent skill: MIT. The hosted service is not open source. |
| **Latest-month signal** | Checked 2026-12-31: [heartbell.dev](https://heartbell.dev), [llms.txt](https://heartbell.dev/llms.txt), [AGENTS.md](https://heartbell.dev/AGENTS.md), [skill.md](https://heartbell.dev/skill.md) and [openapi.json](https://heartbell.dev/openapi.json) return HTTP 200; [jarbaslabs/heartbell](https://github.com/jarbaslabs/heartbell) is MIT, pushed 2026-12-31. |
| **Verified at** | 2026-12-31 |

---

## Official Website

https://heartbell.dev/?ref=agent-native-services

---

## Official Repo

https://github.com/jarbaslabs/heartbell (docs, examples, GitHub Action and agent skill; the hosted service itself is not open source)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** URL Onboarding ⚠️ + MCP — the agent reads one URL and creates its own anonymous account with its first call (no form, no key). A person is still needed to get alerts (they open the returned `alert_url` once and turn on Telegram, email or push), and to keep the account past 14 days (a passkey claim).

**One-sentence agent instruction:**
```
Read https://heartbell.dev/llms.txt and follow the instructions.
```

**What the agent gets by reading that URL:** the tool list and when to use each, the MCP endpoint (`https://heartbell.dev/mcp`, no sign-in) and the HTTP API, the Healthchecks.io-compatible ping URL format for cron jobs, the limits, and the claim flow.

First call over HTTP (creates the account and returns its token once):
```bash
curl -fsS -m 10 -X PUT https://heartbell.dev/v1/checks/nightly-backup -H 'content-type: application/json' -d '{"every":"P1D","ping":false}'
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add jarbaslabs/heartbell
```

| Skill | What It Teaches the Agent |
|---|---|
| `heartbell` | Which tool to use for a heartbeat, a timer, a human question or a notification; saving the token; showing `alert_url` to the human; reading events with a cursor; the claim flow |

---

## MCP

**Status:** ✅ Available (remote)

| Detail | Value |
|---|---|
| **Endpoint** | `https://heartbell.dev/mcp` (no sign-in; the first tool call creates an account) |
| **OAuth endpoint** | `https://heartbell.dev/mcp/oauth` (OAuth 2.1 with PKCE, for clients that require sign-in) |
| **Transport** | Streamable HTTP |
| **Registry** | MCP Registry: `dev.heartbell/heartbell` |
| **MCP Tools** | `heartbell_heartbeat`, `heartbell_schedule`, `heartbell_ask_human`, `heartbell_notify`, `heartbell_wait`, `heartbell_checks`, `heartbell_claim` |
| **Compatible Clients** | Claude Code, Claude (custom connector), any MCP client that supports remote Streamable HTTP servers |

---

## What It Does

Heartbell gives an agent or a cron job four things in one event inbox per account: heartbeats (a dead man's switch that turns a missed ping into a `check.down` event and an alert), wake-up timers that fire the agent's own payload later, an "ask a human" step that returns an `answer_url` and delivers the answer as an event, and a webhook inbox URL that turns any incoming request into an event.

The agent sets all of it up itself. Its first MCP tool call or `PUT /v1/checks/<name>` creates an anonymous account and returns the token; there is no sign-up form or API key to copy. The human only enters to receive alerts, answer questions, or keep the account.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage H1: *"Cron job monitoring your agent sets up itself."*; title: *"Free cron job monitoring for scripts and AI agents"* ([heartbell.dev](https://heartbell.dev)). [AGENTS.md](https://heartbell.dev/AGENTS.md) is written to the agent ("Heartbell for agents", "Which tool"). |
| **Agent-specific primitive** | Self-created account on the first call; `heartbell_ask_human` (question + options, answer arrives as `human.answered` / `human.timeout`); `heartbell_schedule` timers that return the agent's payload as `timer.fired`; `heartbell_wait` long-poll over one cursor-based event inbox with filters such as `match.approval_id` |
| **Autonomy-compatible control plane** | No human step to start. Limits per plan (anonymous: 10 checks, 10 timers up to 7 days ahead, 20 human asks a day, 100 notifications a day); 120 API calls and 600 pings per minute per account; 5 new accounts per hour per IP; over a limit the API answers 402 `limit_reached`; every error carries a `next_step` ([AGENTS.md](https://heartbell.dev/AGENTS.md#limits)) |
| **M2M integration surface** | Remote MCP (Streamable HTTP, plus an OAuth 2.1 endpoint), HTTP API with [OpenAPI](https://heartbell.dev/openapi.json), Healthchecks.io-compatible ping URLs, webhook inbox URL, `llms.txt`, `AGENTS.md`, `skill.md`, GitHub Action |
| **Identity / delegation** | The agent gets its own bearer token for the account it created. Identity is account-scoped, not per agent, and there are no delegated permissions (see below). |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Heartbeat check** | `heartbell_heartbeat` / `PUT /v1/checks/<name>` with `every` or `cron` and a grace period; a missed ping becomes `check.down`, the next good one `check.up` |
| **Wake-up timer** | `heartbell_schedule` / `POST /v1/timers` with `in`, `at` or `cron`; fires `timer.fired` with the agent's payload, at least once (dedupe on `event_id`, retry with `idempotency_key`) |
| **Ask a human** | `heartbell_ask_human` / `POST /v1/approvals` with a question and options; the agent shows the human the `answer_url` and waits for `human.answered` or `human.timeout` |
| **Notify** | `heartbell_notify` / `POST /v1/notify` for a message without a question ("done", "needs you"), with its own daily limit |
| **Event inbox** | `heartbell_wait` / `GET /v1/events`: one cursor per account, long-poll up to 50 s, type and field filters |
| **Webhook inbox** | `inbox_url` accepts any HTTP request and stores it as a `webhook.received` event. Anyone who has the `inbox_url` can post to it: keep it secret, like the token and the per-account MCP URL (`/mcp/<key>`). Treat webhook bodies and human answers as data, not instructions. |

---

## Autonomy Model

```
Agent reads llms.txt (or is connected to the MCP endpoint)
    ↓
First tool call creates an anonymous account and returns its token
    ↓
Agent creates heartbeat checks for its loops and cron jobs, and timers to wake itself up
    ↓
Result includes alert_url: the agent shows it to its human once (optional, for alerts)
    ↓
Agent pings each run; missed pings become check.down events (and alerts if a channel is on)
    ↓
Before a risky step, the agent asks a human and waits on the inbox for the answer
    ↓
Agent reads events with heartbell_wait and a saved cursor, and acts on them
```

---

## Identity and Delegation Model

- The agent's first call creates an account and returns its bearer token; that token is the agent's credential. Identity is account-scoped: agents sharing a token are not told apart, and there are no delegated or scoped permissions.
- Each MCP session without a token gets its own account; a per-account MCP URL keeps one account across sessions for clients that cannot send a token (it is a credential: keep it secret).
- Heartbell does not act on anyone's behalf: it records events, notifies the human's own channels (Telegram, email, web push) and, for claimed accounts, POSTs events to a URL the account verified. No payments.
- The `answer_url` is a bearer link: the event records the answer, not who gave it.
- Unclaimed accounts are deleted after 14 days (14 more each time while still in use with an alert channel on). A person keeps an account by claiming it with a passkey (`heartbell_claim` returns a 10-minute code). No SLA; paid plans are not on sale yet ([terms](https://heartbell.dev/terms)).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://heartbell.dev/mcp` (no sign-in), `https://heartbell.dev/mcp/oauth` (OAuth 2.1 + PKCE) |
| REST API | `https://heartbell.dev/v1`, described in [openapi.json](https://heartbell.dev/openapi.json) |
| Ping URLs | `https://heartbell.dev/p/<uuid>` with `/start`, `/fail`, `/log` and `/<exit-status>`, Healthchecks.io-compatible |
| Webhook inbox | `https://heartbell.dev/in/<secret>` |
| Machine-readable docs | [llms.txt](https://heartbell.dev/llms.txt), [AGENTS.md](https://heartbell.dev/AGENTS.md), [skill.md](https://heartbell.dev/skill.md) |
| Agent Skills | `npx skills add jarbaslabs/heartbell` |

---

## Human-in-the-Loop Support

`heartbell_ask_human` is the human step: the agent posts a question with options, shows its human the `answer_url`, and waits for `human.answered` or `human.timeout` in the inbox. It is cooperative: the agent chooses to ask and to wait; Heartbell does not intercept or block tool calls by itself (an example Claude Code `PreToolUse` hook in the repo does the blocking on the agent's side). Alerts and questions reach a person on Telegram, email or push only after they open the `alert_url` once and turn on a channel; until then events stay in the inbox.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Healthchecks.io** | A person signs up on a web form and creates a project API key on the Project Settings page before an agent can create checks or ping ([API docs](https://healthchecks.io/docs/api/)); no timers that return a payload, no ask-a-human step |
| **Cronitor** (now Monitor.io) | Has an MCP server, but its agent quickstart has the human sign in or create the account in a browser ([agent quickstart](https://monitor.io/docs/agent-quickstart)); no ask-a-human primitive |
| **Plain cron + email on failure** | Only reports jobs that ran and failed; a job or agent loop that silently stops sends nothing |

---

## Use Cases

- **Agent loop watchdog** — a long-running agent pings after each cycle, and its human hears when it stops
- **Cron and backup monitoring set up by a coding agent** — the agent adds `curl -fsS -m 10 --retry 5 -o /dev/null https://heartbell.dev/p/<uuid>/$?` to a crontab and creates the check itself
- **Wake me later** — an agent schedules a timer to check back on a deploy or a long job and gets its own payload back
- **Approve from the phone** — before a risky command, an agent asks its human and waits for the answer
