---
title: "Platinum | Agent-Native Services"
service_name: "Platinum"
description: "The full-stack agent cloud"
permalink: /services/platinum/
page_kind: service
service_slug: "platinum"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/platinum.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/platinum.md"
tagline: "The full-stack agent cloud"
verified_at: "2026-12-29"
website: "https://www.platinum.dev"
repository: "https://github.com/kortix-ai/platinum"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Source-available under Elastic License 2.0 (kortix-ai/platinum)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · REST · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.platinum.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.platinum.dev/llms.txt · https://www.platinum.dev/docs/quickstart · https://www.platinum.dev/auth.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/kortix-ai/platinum" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/platinum.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Platinum is a sandbox cloud for AI agents running Cloud Hypervisor microVMs with dedicated kernels on bare metal. It is designed for AI-generated code execution, coding agents, code interpreters, evals, RL rollouts, and app-builder previews.

Each sandbox starts in under a second from a template and persists its disk until deleted. Stopping a sandbox preserves memory and running processes while billing only disk storage, reporting `memory_saved` on stop and `restore: "memory"` or `"disk_only"` on start. Execution, file, and process endpoints accept `?resume=true` to transparently wake a stopped or archived sandbox before running the call. Sandboxes also support disk-only snapshots and forks, idle auto-stop, 7-day auto-archival, hard lifetimes, and an egress proxy that injects organization credentials into allowed outbound hosts so secrets never live inside the untrusted VM.

---

## Agent-facing interfaces

- **Interaction pattern:** REST API, TypeScript & Python SDKs, pt CLI, and hosted Streamable HTTP MCP (https://api.platinum.dev/mcp with OAuth 2.1 or scoped Bearer API key).
- **Catalog protocols:** URL onboarding, MCP, REST, CLI, SDK, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** REST API, TypeScript & Python SDKs, pt CLI, and hosted Streamable HTTP MCP (https://api.platinum.dev/mcp with OAuth 2.1 or scoped Bearer API key).

```bash
# Authenticate via CLI or scoped Bearer API key, then manage microVM sandboxes
# Hosted MCP endpoint (OAuth 2.1 or Bearer API key):
# https://api.platinum.dev/mcp

# Read machine-readable docs and auth contract:
# https://www.platinum.dev/llms.txt
# https://www.platinum.dev/auth.md
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/platinum.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Hosted MCP** | Streamable HTTP at `https://api.platinum.dev/mcp` (OAuth 2.1 or scoped Bearer key) |
| **REST API & SDKs** | REST API with `?resume=true`, plus official TypeScript and Python SDKs |
| **CLI** | `pt` CLI (`pt login`, sandbox lifecycle commands) |
| **Discovery & Auth** | `https://www.platinum.dev/llms.txt`, `https://www.platinum.dev/auth.md` |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://www.platinum.dev
- https://www.platinum.dev/llms.txt
- https://www.platinum.dev/auth.md
- https://github.com/kortix-ai/platinum
- https://api.platinum.dev/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
