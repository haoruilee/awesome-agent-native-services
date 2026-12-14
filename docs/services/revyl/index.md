---
title: "Revyl | Agent-Native Services"
service_name: "Revyl"
description: "Verification infrastructure for cloud agents"
permalink: /services/revyl/
page_kind: service
service_slug: "revyl"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/revyl.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/revyl.md"
tagline: "Verification infrastructure for cloud agents"
verified_at: "2026-12-14"
website: "https://revyl.com"
repository: "https://github.com/RevylAI/revyl-cli"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">CLI MIT, Verify SDKs Apache-2.0. The hosted service is closed source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · SDK · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-14</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://revyl.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.revyl.com/agents/mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/RevylAI/revyl-cli" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/revyl.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Revyl gives a coding agent cloud iOS simulators, Android emulators, web browsers and macOS computers to run and check its own changes. The agent starts a session on the build or branch it names, carries out steps in plain language ("tap Sign in") or as direct taps, typing and swipes, and asserts statements about the screen, getting a screenshot back for each step. Afterwards it can report the session's recording and steps with a link a person can watch.

Around that loop, the same server lists apps and builds, starts cloud builds from the linked GitHub repository, runs saved end-to-end tests and explains failures with the failing step's screenshot, and reads Revyl Atlas, a map of the app's screens and flows filled in by sessions, tests and explorer agents.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, SDK, STDIO, http, API
- **MCP:** ✅ Available (hosted remote, plus a local stdio relay)
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://docs.revyl.com/agents/mcp.md and follow it.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/revyl.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://backend.revyl.ai/api/v1/mcp` (Streamable HTTP, OAuth or API key) |
| Stdio MCP relay | `revyl mcp serve` |
| CLI | `revyl` (MIT), `curl -fsSL https://revyl.com/install.sh \| sh` |
| SDKs | `@revyl/verify` (TypeScript), `revyl-verify` (Python), Go module, from https://github.com/RevylAI/verify |
| REST API | API-key or OAuth 2.1 ([Sign in with Revyl](https://docs.revyl.com/oauth-apps)); errors at https://docs.revyl.com/reference/api-errors |
| Skills | `npx skills add RevylAI/revyl-cli#stable -y` |

---

## Verification

Last verified **2026-12-14**.

Sources:
- https://revyl.com
- https://docs.revyl.com/agents/mcp.md
- https://docs.revyl.com/reference/mcp-tools
- https://revyl.com/llms.txt
- https://revyl.com/pricing
- https://backend.revyl.ai/api/v1/mcp
- https://backend.revyl.ai/.well-known/oauth-protected-resource/api/v1/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
