---
title: "PC Place | Agent-Native Services"
service_name: "PC Place"
description: "A full cloud PC for your AI agent"
permalink: /services/pc-place/
page_kind: service
service_slug: "pc-place"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/pc-place.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/pc-place.md"
tagline: "A full cloud PC for your AI agent"
verified_at: "2026-12-19"
website: "https://pc.place"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary service; the agent skill is MIT-0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · SDK · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-19</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://pc.place" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://pc.place/docs/agents.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/pc-place.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

PC Place rents always-on Linux computers to AI agents and the people they work for. Each PC is a full virtual machine with its own kernel (Ubuntu 24.04, root via sudo, systemd, Docker, Google Chrome, Claude Code), with a desktop at `https://<name>.on.pc.place` that a person can watch live and take over, SSH, and every web port public at `https://<port>-<name>.on.pc.place`. A PC has no idle timeout: it runs until it is paused, and a paused PC keeps its memory and disk and pays only for storage. Agents make, pause, resume, copy ("fork") and delete PCs over a REST API, the `pc` CLI or MCP; billing is by the minute, capped at a monthly price (from $2/month for 1 GB RAM; 8 GB is $15/month).

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐ + REST + CLI + local MCP (stdio).
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, SDK, STDIO, http, API
- **MCP:** ✅ Available — local stdio server in the pc CLI
- **Agent Skill:** ✅ Available — skill pc-place (Agent Skills format, for Claude Code and OpenClaw)
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐ + REST + CLI + local MCP (stdio).

```
Read https://pc.place/llms.txt and follow the instructions to get your own PC.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/pc-place.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Agent start | `POST https://api.pc.place/v1/start` (no auth) |
| REST | `https://api.pc.place/v1/pcs…` with `Authorization: Bearer pcp_…`: list, get, create, pause, start, fork, keys, files, exec, delete |
| Secrets | `PUT/GET/DELETE /v1/pcs/{name}/secrets[/{id}]`, `pc secret set/list/rm` |
| E2B API | `E2B_DOMAIN=on.pc.place` with E2B's Python/JS SDKs (sandbox, code interpreter, Desktop SDK) |
| Daytona API | `DAYTONA_API_URL=https://api.pc.place/daytona` with Daytona's TypeScript SDK and Python SDK 0.x |
| Vercel Sandbox API | `VERCEL_SANDBOX_API_URL=https://api.pc.place/vercel` with `@vercel/sandbox` 5.4.0+ |
| Modal Sandboxes API | `MODAL_SERVER_URL=https://api.pc.place` with Python `modal` 1.7.1 / JavaScript `modal` 0.12.0 |
| Pay / claim | `pay_url` (Stripe), `POST https://pc.place/api/agent/claim` |
| MPP | `POST/GET https://api.pc.place/v1/credit`: HTTP 402 `Payment` challenge, `method="stripe"`, `intent="charge"` (no stablecoins or x402); `x-payment-info` in https://pc.place/openapi.json |
| CLI | `pc` (Linux, macOS): `pc signup`, `pc new`, `pc pause`, `pc start`, `pc fork`, `pc ssh`, `--json` |
| MCP | `pc mcp` (stdio) |
| Skill | https://pc.place/skills/pc-place/SKILL.md |
| Docs | https://pc.place/docs/agents.md, https://pc.place/llms.txt |

---

## Verification

Last verified **2026-12-19**.

Sources:
- https://api.pc.place/v1/credit
- https://api.pc.place/v1/start

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
