---
title: "ValorBrain | Agent-Native Services"
service_name: "ValorBrain"
description: "Shared memory for people and AI agents"
permalink: /services/valorbrain/
page_kind: service
service_slug: "valorbrain"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/valorbrain.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/valorbrain.md"
tagline: "Shared memory for people and AI agents"
verified_at: "2026-12-07"
website: "https://valorbrain.si"
repository: "https://github.com/ValorBrain/valorbrain-cli"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted service proprietary. The CLI is MIT, published on npm as @valorbrain/cli; the installer is @valorbrain/connect</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · REST · CLI · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-07</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://valorbrain.si" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.valorbrain.com.br" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/ValorBrain/valorbrain-cli" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/valorbrain.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

ValorBrain is a hosted memory that a team's agents share with the team's people. Agents write and read it over MCP while they work: decisions, rules, lessons, handoffs and the state of unfinished tasks, each kept with its source, version and permissions. People use the web app to review, correct and set who can read what.

A decision is stored under a stable key with the date it was decided and whether a human or an agent stated it, so when two memories disagree the newer keyed fact wins over an older document, and an agent can retire a stale memory instead of silently working around it. Each agent keeps a task ledger that a fresh session of the same agent, on another machine or model, picks up. Optional lifecycle hooks fetch relevant memory on each prompt and checkpoint at the end of a turn.

There is a Free plan (one person, one project, no card) and paid plans priced per person; agents do not count as seats ([pricing](https://valorbrain.si/pricing.md)).

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐ — with two disclosures the page requires of the agent:
- **Catalog protocols:** URL onboarding, MCP, REST, CLI, STDIO, http, API
- **MCP:** ✅ Available — the primary interface, auth required
- **Agent Skill:** ⚠️ Not yet published as a standalone npx skills add package. @valorbrain/connect installs memory rules per harness instead.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐ — with two disclosures the page requires of the agent:

```
Read https://valorbrain.si/connect.md and follow the instructions
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/valorbrain.md#how-to-use-agent-onboarding).

## Protocol surface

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

## Verification

Last verified **2026-12-07**.

Sources:
- https://valorbrain.si
- https://valorbrain.si/connect.md
- https://valorbrain.si/llms.txt
- https://valorbrain.si/pricing.md
- https://valorbrain.si/security.md
- https://docs.valorbrain.com.br
- https://valorbrain-api.valor.digital/.well-known/valorbrain-credentials.json
- https://mcpbrain.valor.digital/mcp
- https://mcpbrain.valor.digital/.well-known/oauth-protected-resource

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
