---
title: "BlazeBox | Agent-Native Services"
service_name: "BlazeBox"
description: "Fast, isolated computers for your AI agents"
permalink: /services/blazebox/
page_kind: service
service_slug: "blazebox"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/blazebox.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/blazebox.md"
tagline: "Fast, isolated computers for your AI agents"
verified_at: "2026-12-29"
website: "https://blazebox.ai"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">REST · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://blazebox.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://blazebox.ai/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/blazebox.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

BlazeBox gives each AI agent its own sandbox to run code, install packages and serve apps. Each sandbox is a microVM with its own kernel and no public IP. Sandboxes from templates run on Firecracker and start warm from a memory snapshot; sandboxes from container images run on Kata Containers.

Agents run shell commands with streamed output, keep background jobs and shell sessions, and read and write files. Pausing a template sandbox saves its memory and disk, and resuming carries on with its processes still running. Outbound rules work by domain, wildcard domain or IP address and can change while the sandbox runs. The Credential Vault adds API keys to approved outbound requests, so code in the sandbox never holds them.

---

## Agent-facing interfaces

- **Interaction pattern:** OpenSandbox SDK or CLI ⚠️ — a person signs up and creates a project API key first
- **Catalog protocols:** REST, CLI, SDK, http, API
- **MCP:** ⚠️ Not published as a hosted BlazeBox server.
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** OpenSandbox SDK or CLI ⚠️ — a person signs up and creates a project API key first

```bash
pip install opensandbox
export OPEN_SANDBOX_DOMAIN=api-in.blazebox.ai
export OPEN_SANDBOX_API_KEY=bbin_...
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/blazebox.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **REST API** | `https://api-in.blazebox.ai/v1` (OpenSandbox-compatible; key in the `OPEN-SANDBOX-API-KEY` header) |
| **SDKs** | OpenSandbox's Python, TypeScript, Java/Kotlin, C# and Go SDKs |
| **CLI** | OpenSandbox's `osb` (`pip install opensandbox-cli`) |
| **Machine-readable docs** | https://blazebox.ai/llms.txt and https://blazebox.ai/llms-full.txt |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://blazebox.ai
- https://blazebox.ai/features
- https://blazebox.ai/docs/quickstart
- https://blazebox.ai/llms.txt
- https://api-in.blazebox.ai/v1/sandboxes

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
