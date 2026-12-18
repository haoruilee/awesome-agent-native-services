---
title: "TestMu Embody | Agent-Native Services"
service_name: "TestMu Embody"
description: "Give Every Agent a Body"
permalink: /services/testmu-embody/
page_kind: service
service_slug: "testmu-embody"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/testmu-embody.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/testmu-embody.md"
tagline: "Give Every Agent a Body"
verified_at: "2026-12-17"
website: "https://www.testmuai.com/embody/"
repository: "https://github.com/LambdaTest/embody"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Repository Apache-2.0. The hosted MCP server and the machine fleet are closed source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-17</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.testmuai.com/embody/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.testmuai.com/support/docs/embody-overview/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/LambdaTest/embody" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/testmu-embody.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

TestMu Embody gives an agent its own machine for as long as the work needs it. Six machine types are available: a macOS VM with Xcode, the iOS Simulator (running inside a macOS VM), a Linux (Ubuntu) VM, an Android emulator, a real Android phone and a real iPhone. The desktops and simulators are virtual machines; only the phones are physical, and they come from a shared pool that can queue. There is no Windows machine.

The agent leases a machine with `lease_create`, reads the screen with `look` (a screenshot, plus a numbered UI tree where the lease's `capabilities.tree` is true, such as the Android emulator and real Android), acts with up to 20 steps per `act` call, waits for a change with `wait_for` instead of sleeping, and ends with `lease_release`. On desktops and the emulator it can also run shell commands and move files; on phones and the emulator it can read logcat or iOS syslog. When the lease ends the machine is wiped (a phone is reset, a VM is replaced).

The same server returns a cloud Chrome CDP endpoint (`browser_endpoint`) for browser-only work, with no lease.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, STDIO, http, API
- **MCP:** ✅ Available (hosted remote, plus a stdio bridge for clients without remote support)
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://raw.githubusercontent.com/LambdaTest/embody/main/SKILL.md and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/testmu-embody.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://embody-mcp.lambdatest.com/mcp` (Streamable HTTP, OAuth or Basic) |
| Stdio MCP bridge | `npx -y @testmuai/embody mcp` |
| Setup CLI | `npx @testmuai/embody` (adds the `embody` server to Claude Code, Cursor, VS Code, Codex CLI and Gemini CLI and installs the skills; `uninstall` removes them) |
| Cloud Chrome | CDP over `wss://embody-api.lambdatest.com/agent/browser`, or `browser_endpoint` from MCP |
| Free-trial API | Three `POST` calls to `https://auth.lambdatest.com/api/agentic/trial/…` |
| Skills | `npx skills add LambdaTest/embody` or `npx @testmuai/embody-skill` |
| Agent docs | https://www.testmuai.com/embody/agents.md, https://www.testmuai.com/embody.md, https://www.testmuai.com/embody/llms.txt |

---

## Verification

Last verified **2026-12-17**.

Sources:
- https://www.testmuai.com/embody/
- https://www.testmuai.com/embody.md
- https://www.testmuai.com/embody/agents.md
- https://raw.githubusercontent.com/LambdaTest/embody/main/SKILL.md
- https://www.testmuai.com/support/docs/embody-overview/
- https://embody-mcp.lambdatest.com/mcp
- https://embody-mcp.lambdatest.com/.well-known/oauth-protected-resource/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
