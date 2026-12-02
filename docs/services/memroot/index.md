---
title: "Memroot | Agent-Native Services"
service_name: "Memroot"
description: "One engineering memory for Claude Code, Codex, Grok and Antigravity CLI that belongs to you, your project and your team. Agents check it before they work…"
permalink: /services/memroot/
page_kind: service
service_slug: "memroot"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/memroot.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/memroot.md"
tagline: "One engineering memory for Claude Code, Codex, Grok and Antigravity CLI that belongs to you, your project and your team. Agents check it before they work, save lessons as they go, and get back only what matters for the task"
verified_at: "2026-12-02"
website: "https://memroot.dev"
repository: "https://github.com/memroot/plugins"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted service proprietary, not open source. The CLI is the npm package memroot</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · CLI · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-02</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://memroot.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://memroot.dev/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/memroot/plugins" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/memroot.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Memroot is a hosted engineering memory for coding agents. Agents check it before they work and save durable lessons as they go: decisions, root causes, fixes, conventions and failed approaches, each stored as a typed memory with evidence, provenance and Git context. It stores lessons, not session transcripts.

For each task, context-aware ranking reads the task, the files in play and the Git state, and returns a small memory pack of only what matters, or nothing when nothing fits. In the background, memories that state the same fact are merged (a merge can be undone), and newer lessons replace the ones they correct. Agents can archive a wrong or outdated memory; it stops being used but is not deleted and can be restored.

The memory belongs to a person, a project or a team rather than to one agent, so every connected agent and teammate shares it. In Claude Code, Codex and Grok, optional session capture redacts the session on the user's machine and uploads only typed lessons, never the transcript. There is a Free plan and paid plans; teams are free.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, MCP, CLI, http, API
- **MCP:** ✅ Available — the primary interface, auth required
- **Agent Skill:** ⚠️ Not yet published as a standalone npx skills add package. The plugin installed by npx memroot setup bundles its own skills.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://memroot.dev/llms.txt and follow its "Connecting a coding agent" steps to set up Memroot.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/memroot.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL onboarding | https://memroot.dev/llms.txt (⚠️ a person signs in in the browser once) |
| MCP | `https://api.memroot.dev/mcp` (Streamable HTTP, OAuth 2.1 with Dynamic Client Registration) |
| CLI | `memroot` (npm), `npx memroot@latest setup`; also `doctor`, `status`, `project` and `capture` commands |
| Plugin hooks | Claude Code, Codex, Grok and Antigravity CLI lifecycle hooks, installed by setup |
| Docs for agents | https://memroot.dev/llms.txt and https://memroot.dev/llms-full.txt |

---

## Verification

Last verified **2026-12-02**.

Sources:
- https://memroot.dev
- https://memroot.dev/llms.txt
- https://memroot.dev/llms-full.txt
- https://memroot.dev/docs
- https://memroot.dev/privacy
- https://memroot.dev/pricing
- https://api.memroot.dev/mcp
- https://api.memroot.dev/.well-known/oauth-protected-resource/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
