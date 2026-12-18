---
title: "OneCLI | Agent-Native Services"
service_name: "OneCLI"
description: "OneCLI is a credential vault and gateway for AI agents that run in sandboxes. Agents get exactly the access their job needs, and never see a secret"
permalink: /services/onecli/
page_kind: service
service_slug: "onecli"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/onecli.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/onecli.md"
tagline: "OneCLI is a credential vault and gateway for AI agents that run in sandboxes. Agents get exactly the access their job needs, and never see a secret"
verified_at: "2026-12-18"
website: "https://onecli.sh"
repository: "https://github.com/onecli/onecli"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · REST · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://onecli.sh" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://onecli.sh/docs/quickstart.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/onecli/onecli" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/onecli.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

OneCLI is an open-source (Apache-2.0) credential vault and egress proxy gateway for AI agents running inside sandboxes such as E2B, Daytona, Docker, or local agent runners. Instead of handing an agent raw API keys, OAuth tokens, or passwords inside environment variables, the operator stores secrets in a OneCLI vault (or connects 1Password / Bitwarden for just-in-time retrieval).

The sandboxed agent makes ordinary API, CLI, or MCP requests through the OneCLI gateway with no real credentials in its environment. For every outbound request, OneCLI checks the agent session's scope, target service permissions, and approval rules, injects the upstream credential on the way out, logs the call, and handles held/paused sessions (`407` / `session_paused`) cleanly. Cloud hosting is free up to 5,000 requests/month (with paid tiers at $20/mo and $90/mo), or teams can self-host the entire Apache-2.0 stack.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / URL-guided agent session ⚠️ — an agent can read https://onecli.sh/skill.md and even mint an unclaimed cloud test-key account via onecli signup, but a person still needs to approve a session (onecli connect) or claim the vault and populate real upstream credentials.
- **Catalog protocols:** Agent Skill, REST, CLI, SDK, http, API
- **MCP:** ⚠️ No MCP server for credential injection (by design, OneCLI operates as an outbound HTTP/proxy gateway covering MCP calls, CLIs, curl, and SDKs made from inside sandboxes). OneCLI does host a documentation MCP server at https://onecli.sh/docs/mcp (HTTP 200).
- **Agent Skill:** ✅ Available at https://onecli.sh/skill.md (https://api.onecli.sh/v2/skill)
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** CLI / URL-guided agent session ⚠️ — an agent can read https://onecli.sh/skill.md and even mint an unclaimed cloud test-key account via onecli signup, but a person still needs to approve a session (onecli connect) or claim the vault and populate real upstream credentials.

```bash
# Self-signup (creates an unclaimed cloud account with a Test key + claim link for the user):
curl -fsSL https://onecli.sh/start | sh -s -- --signup --services github,linear

# Or connect interactively with a person present (prints a browser approval URL & code):
ONECLI_API_HOST=https://api.onecli.sh onecli connect
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/onecli.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Proxy Gateway | Outbound HTTP/HTTPS credential-injecting gateway for `curl`, SDKs, CLIs, and MCP calls |
| CLI | `onecli` (`connect`, `signup`, `status`, `services`, `check`, `exec`, `wait`, `whoami`) |
| REST API | `GET /v2/agent-sessions/me`, `POST /v2/agent-session-requests`, `POST /v2/agent-session-requests/{id}/token` |
| Agent Skills / Docs | `https://onecli.sh/skill.md`, `https://api.onecli.sh/auth.md`, `https://onecli.sh/llms.txt`, docs MCP `https://onecli.sh/docs/mcp` |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://onecli.sh
- https://onecli.sh/llms.txt
- https://onecli.sh/skill.md
- https://api.onecli.sh/auth.md
- https://api.onecli.sh/v2/agent-sessions/me
- https://github.com/onecli/onecli

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
