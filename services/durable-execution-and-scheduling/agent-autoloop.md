# Agent Autoloop

> **"Let your command-line agents pick up work and follow it through in the background — staying quiet when they can handle it, and sending you a card only when a decision is yours to make."**

| | |
|---|---|
| **Website** | https://github.com/KKKKhazix/agent-autoloop |
| **Docs** | https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md |
| **GitHub** | https://github.com/KKKKhazix/agent-autoloop |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/KKKKhazix/agent-autoloop?style=social)](https://github.com/KKKKhazix/agent-autoloop) |
| **Classification** | `agent-native` |
| **Category** | [Durable Execution & Scheduling Services](README.md) |
| **License** | MIT |
| **Latest-month signal** | Checked 2026-12-18: [KKKKhazix/agent-autoloop](https://github.com/KKKKhazix/agent-autoloop) returns HTTP 200, MIT, 7,502 stars, pushed 2026-12-18, latest release `v1.13.5` (2026-12-18). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://github.com/KKKKhazix/agent-autoloop

---

## Official Repo

https://github.com/KKKKhazix/agent-autoloop

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI ⚠️ — requires local install (Node.js 24+, Git, and an already signed-in CLI coding agent such as Claude Code or Codex).

**Quickest verified path:**

```bash
curl -fsSL https://raw.githubusercontent.com/KKKKhazix/agent-autoloop/main/install.sh | sh
```

Windows PowerShell:

```powershell
iex ((irm https://raw.githubusercontent.com/KKKKhazix/agent-autoloop/main/install.ps1).TrimStart([char]0xFEFF))
```

After installation, hand `INSTALL.md` or the `agent-autoloop` skill to your agent, configure rules in `~/.agent-autoloop/rules.json`, validate with `agent-autoloop check`, and run a first interactive loop with `agent-autoloop try`. Note: CLI output and default notification strings are currently Chinese-first while English docs (`README.en.md`) and protocol specs are maintained in the repo.

---

## Agent Skills

**Status:** ✅ Available in repository (`skills/agent-autoloop/SKILL.md`)

```bash
npx skills add KKKKhazix/agent-autoloop
```

| Skill | What It Teaches the Agent |
|---|---|
| `agent-autoloop` | Configure `rules.json`, wire event/agent/channel plugins, inspect rounds (`status`, `why`, `wakeups`), handle quota-reset fallbacks, and run PR delivery pipelines |

---

## MCP

**Status:** ⚠️ Not published as an MCP server. Agent Autoloop coordinates CLI agents directly through a zero-dependency deterministic kernel, structured `agent-autoloop` receipt blocks in final messages, swappable JS/TS plugins, CLI commands, and local `/v1/state` HTTP status.

---

## What It Does

Agent Autoloop turns interactive terminal coding agents (Claude Code, Codex, ACP, DeepSeek Harness, ZCode, or any CLI taking a prompt and printing a final reply) into an asynchronous, durable background loop on a local machine. Instead of a human babysitting a terminal session, a deterministic kernel receives cron schedules, GitHub/GitLab webhooks, HTTP API events, or pollers and dispatches work according to declarative rules in `~/.agent-autoloop/rules.json`.

Each round executes to a final message and exits — consuming zero processes and zero tokens while waiting. When an agent needs a follow-up check (`later`), wants to emit downstream events (`events`), or hits an irreversible decision (`ask`), it appends a structured ```` ```agent-autoloop ```` JSON receipt block to its final message. For human decisions, the kernel sends an interactive card over Feishu, DingTalk, WeCom, Slack, Discord, or desktop notifications; a single reply resumes the original agent session right where it left off.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Tagline: *"Let your command-line agents pick up work and follow it through in the background — staying quiet when they can handle it, and sending you a card only when a decision is yours to make."* ([README.en.md](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md)) |
| **Agent-specific primitive** | Zero-process suspend/resume via structured `agent-autoloop` receipt blocks (`ask`, `notice`, `resolve`, `later`, `events`), quota-reset backoff (`limitedUntil`) with automatic agent `fallback`, subject-level event coalescing, and per-round `why` / `wakeups` diagnostics |
| **Autonomy-compatible control plane** | Agents run cron-scheduled and webhook-triggered rounds unattended, schedule self-wakeups (`later`), trigger downstream events, and pause only when emitting an explicit decision card (`ask`) |
| **M2M integration surface** | `agent-autoloop` CLI (`status --json`, `emit`, `answer`, `resolve`, `runs`, `why`, `wakeups`, `check`), HTTP `/v1/state` and webhook sources, swappable TypeScript/JS plugins, and `SKILL.md` |
| **Identity / delegation** | Every round is logged to the hub with rule name, trigger event, session ID, tokens/cache/cost, and explicit card numbers for human answers (`answer`/`resolve`); pauses/replays (`pause`, `resume`, `replay --since`) bound execution cleanly |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Deterministic kernel & `rules.json`** | Maps cron schedules (`when.cron`) and plugin events (`when.source`) to target agents, working directories, skills, and concurrency (`parallel`) |
| **Structured receipt blocks** | Agents emit ```` ```agent-autoloop ```` JSON blocks (`ask`, `notice`, `resolve`, `later`, `events`) in their final reply; invalid JSON triggers a single-turn rewrite in the same session |
| **Zero-idle suspend & resume** | Worker processes exit while waiting on `ask` cards or `later` timers, then resume the preserved agent session when answered or due |
| **Quota backoff & fallback** | Tracks `limitedUntil` reset times reported by Claude Code/Codex, holds queued events until reset, or routes work to a configured `fallback` agent |
| **Four-way plugin system** | Swappable plugins for event sources (GitHub, GitLab, HTTP API, pollers), agents (Claude, Codex, ACP, DSH, ZCode, CLI), notification channels, and `delivery` CI/CD |

---

## Autonomy Model

```
Cron schedule, webhook, or HTTP event arrives at the kernel
    ↓
Kernel matches rules.json (coalescing same-subject events) and starts an agent round
    ↓
Agent works in its cwd and exits after emitting a final reply + optional receipt block
    ↓
If `later`: kernel schedules a follow-up wakeup with zero running processes in between
If `ask`: kernel sends a decision card to Feishu/Slack/Discord/Desktop and suspends
    ↓
Human taps an option (or runs `agent-autoloop answer <id> <option>`)
    ↓
Kernel resumes the original agent session to finish and log tokens/cost
```

---

## Identity and Delegation Model

- Agents run locally under the operator's signed-in CLI credentials (`claude`, `codex`, `dsh`, etc.) and rule-scoped `cwd` boundaries.
- Every execution round records trigger source, rule, session ID, round outcome, and token/cost accounting (`agent-autoloop runs`, `why`, `wakeups`).
- External triggers and human decisions are mediated by explicit plugin boundaries and numbered decision cards (`answer` / `resolve`), preventing unprompted background drift when configured rules keep sensitive actions gated behind `ask`.
- Boundary: runs on the user's local machine using their existing CLI agent logins rather than minting cloud-issued per-agent OAuth credentials.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | `agent-autoloop` (`try`, `status --json`, `run`, `pause`, `resume`, `replay`, `emit --dry-run`, `answer`, `resolve`, `stop`, `runs`, `why`, `wakeups`, `check`, `rules explain`) |
| Receipt Protocol | JSON inside ```` ```agent-autoloop ```` blocks (`ask`, `notice`, `resolve`, `later`, `events`) |
| HTTP / Webhooks | Local `/v1/state` status JSON + HTTP event ingestion + GitHub/GitLab webhook plugins |
| Agent Skills | `npx skills add KKKKhazix/agent-autoloop` (`skills/agent-autoloop/SKILL.md`) |

---

## Human-in-the-Loop Support

Designed around quiet autonomy with structured escalation: routine checks and scheduled tasks complete silently or post `fyi` notices, while consequential actions (deleting data, restarting services, spending money, replying externally) emit `ask` decision cards to Feishu, DingTalk, WeCom, Slack, Discord, or desktop notifications and suspend at zero token cost until answered.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Plain `cron` + shell script** | Lacks session resume after human decisions, invalid-receipt repair, quota-reset (`limitedUntil`) pause/fallback, and structured `ask`/`later` cards |
| **Generic workflow engines (Temporal, Airflow)** | Require writing application code and SDK workflows instead of wrapping off-the-shelf coding-agent CLIs via declarative JSON rules and final-message receipts |
| **Interactive agent terminal** | Stops or blocks when the terminal closes or waits on a question, burning idle state or requiring human terminal babysitting |

---

## Use Cases

- **Scheduled engineering & inbox briefs** — run morning repo/commit summaries or unread-inbox checklists on a cron rule without keeping a terminal open
- **Alert & issue investigation with approval** — let Codex or Claude Code investigate a production alert or GitHub issue automatically, then send a Feishu/Slack card before restarting or replying
- **Quota-resilient multi-agent queues** — automatically pause on Claude/Codex usage-limit resets or fail over to a fallback CLI agent until quota returns
- **Automated PR delivery loops** — trigger review, CI wait, merge, and live-deploy verification via the built-in `delivery` plugin
