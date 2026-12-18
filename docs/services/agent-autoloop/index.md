---
title: "Agent Autoloop | Agent-Native Services"
service_name: "Agent Autoloop"
description: "Let your command-line agents pick up work and follow it through in the background — staying quiet when they can handle it, and sending you a card only when…"
permalink: /services/agent-autoloop/
page_kind: service
service_slug: "agent-autoloop"
category_slug: "durable-execution-and-scheduling"
category_label: "Durable Execution & Scheduling"
hero_image: "/assets/images/editorial-durable.webp"
image: "/assets/images/editorial-durable.webp"
classification: "agent-native"
dossier_path: "services/durable-execution-and-scheduling/agent-autoloop.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/agent-autoloop.md"
tagline: "Let your command-line agents pick up work and follow it through in the background — staying quiet when they can handle it, and sending you a card only when a decision is yours to make"
verified_at: "2026-12-18"
website: "https://github.com/KKKKhazix/agent-autoloop"
repository: "https://github.com/KKKKhazix/agent-autoloop"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Durable Execution &amp; Scheduling</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · webhook · CLI · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/KKKKhazix/agent-autoloop" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/KKKKhazix/agent-autoloop" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/agent-autoloop.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Agent Autoloop turns interactive terminal coding agents (Claude Code, Codex, ACP, DeepSeek Harness, ZCode, or any CLI taking a prompt and printing a final reply) into an asynchronous, durable background loop on a local machine. Instead of a human babysitting a terminal session, a deterministic kernel receives cron schedules, GitHub/GitLab webhooks, HTTP API events, or pollers and dispatches work according to declarative rules in `~/.agent-autoloop/rules.json`.

Each round executes to a final message and exits — consuming zero processes and zero tokens while waiting. When an agent needs a follow-up check (`later`), wants to emit downstream events (`events`), or hits an irreversible decision (`ask`), it appends a structured ```` ```agent-autoloop ```` JSON receipt block to its final message. For human decisions, the kernel sends an interactive card over Feishu, DingTalk, WeCom, Slack, Discord, or desktop notifications; a single reply resumes the original agent session right where it left off.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI ⚠️ — requires local install (Node.js 24+, Git, and an already signed-in CLI coding agent such as Claude Code or Codex).
- **Catalog protocols:** Agent Skill, webhook, CLI, http
- **MCP:** ⚠️ Not published as an MCP server. Agent Autoloop coordinates CLI agents directly through a zero-dependency deterministic kernel, structured agent-autoloop receipt blocks in final messages, swappable JS/TS plugins, CLI commands, and local /v1/state HTTP status.
- **Agent Skill:** ✅ Available in repository (skills/agent-autoloop/SKILL.md)
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** CLI ⚠️ — requires local install (Node.js 24+, Git, and an already signed-in CLI coding agent such as Claude Code or Codex).

```bash
curl -fsSL https://raw.githubusercontent.com/KKKKhazix/agent-autoloop/main/install.sh | sh
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/agent-autoloop.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| CLI | `agent-autoloop` (`try`, `status --json`, `run`, `pause`, `resume`, `replay`, `emit --dry-run`, `answer`, `resolve`, `stop`, `runs`, `why`, `wakeups`, `check`, `rules explain`) |
| Receipt Protocol | JSON inside ```` ```agent-autoloop ```` blocks (`ask`, `notice`, `resolve`, `later`, `events`) |
| HTTP / Webhooks | Local `/v1/state` status JSON + HTTP event ingestion + GitHub/GitLab webhook plugins |
| Agent Skills | `npx skills add KKKKhazix/agent-autoloop` (`skills/agent-autoloop/SKILL.md`) |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://github.com/KKKKhazix/agent-autoloop

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/durable-execution-and-scheduling/' | relative_url }}"><small>Collection</small><strong>← Durable Execution &amp; Scheduling</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
