---
title: "CodeNomad | Agent-Native Services"
service_name: "CodeNomad"
description: "OpenCode gives you the engine. CodeNomad gives you the workspace"
permalink: /services/codenomad/
page_kind: service
service_slug: "codenomad"
category_slug: "agent-harnesses-and-control-planes"
category_label: "Agent Harnesses & Operator Surfaces"
hero_image: "/assets/images/editorial-harness.webp"
image: "/assets/images/editorial-harness.webp"
classification: "agent-native"
dossier_path: "services/agent-harnesses-and-control-planes/codenomad.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/codenomad.md"
tagline: "OpenCode gives you the engine. CodeNomad gives you the workspace"
verified_at: "2026-12-29"
website: "https://codenomad.neuralnomadsai.org/"
repository: "https://github.com/NeuralNomadsAI/CodeNomad"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Harnesses &amp; Operator Surfaces</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · CLI · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://codenomad.neuralnomadsai.org/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://codenomad.neuralnomadsai.org/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/NeuralNomadsAI/CodeNomad" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/codenomad.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

CodeNomad is an open-source (MIT) native Rust desktop, web, and mobile operator surface for OpenCode V2, pairing a GPU-accelerated Rune UI with the standalone `codenomad-rs` server. One Rust codebase targets Windows, macOS, Linux, WebAssembly browsers, Android, and iOS with zero Electron, Chromium shell, or Node.js runtime requirement.

Operators can open local repositories alongside projects hosted on multiple HTTPS-paired remote servers inside the same window's tabs, switch across Git worktrees while moving nested session families cleanly across checkouts, search full stored conversation history, and review inline or split diffs without leaving the workspace.

For long-running work, CodeNomad includes recursive Missions v3 (dependency-aware task trees with coordinators, sub-missions, recurring schedules, event-driven runs, and human decision gates), per-tab web preview automation, Direct threads, and Telegram, Discord, and Slack bridges.

---

## Agent-facing interfaces

- **Interaction pattern:** Local Client / Paired HTTPS Operator Surface ⚠️ (requires local installation and OpenCode >= 2.6.7; no zero-install URL onboarding).
- **Catalog protocols:** URL onboarding, CLI, http, API
- **MCP:** ⚠️ No standalone inbound MCP server.
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** Local Client / Paired HTTPS Operator Surface ⚠️ (requires local installation and OpenCode >= 2.6.7; no zero-install URL onboarding).

```bash
codenomad-rs pair
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/codenomad.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **CLI & Server** | `codenomad-rs` standalone Rust binary (`codenomad-rs pair`, HTTP/HTTPS API) |
| **Agent Engine** | Native OpenCode V2 protocol client (`>= 2.6.7`, zero OpenCode plugin) |
| **Messaging Bridges** | Direct threads plus Telegram, Discord, and Slack integrations |
| **Clients** | Windows, macOS (ad-hoc signed), Linux, WebAssembly browsers, Android APK, unsigned iOS IPA |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://codenomad.neuralnomadsai.org/
- https://github.com/NeuralNomadsAI/CodeNomad

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-harnesses-and-control-planes/' | relative_url }}"><small>Collection</small><strong>← Agent Harnesses &amp; Operator Surfaces</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
