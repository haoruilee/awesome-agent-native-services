---
title: "thelastapi | Agent-Native Services"
service_name: "thelastapi"
description: "One API for everything your business runs on"
permalink: /services/thelastapi/
page_kind: service
service_slug: "thelastapi"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/thelastapi.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/thelastapi.md"
tagline: "One API for everything your business runs on"
verified_at: "2026-11-30"
website: "https://thelastapi.dev"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted service closed source. No license is declared in the @vibiz/cli npm metadata</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · SDK · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-11-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://thelastapi.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://thelastapi.dev/docs/agents" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/thelastapi.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

thelastapi puts what a new online business needs behind one account and one API: hosting at `<slug>.vibiz.app` (with domains), a Postgres database per project, sign-in, email, an OpenAI-compatible AI gateway, files, feature flags, payments with thelastapi as the merchant, social accounts and US company formation. Usage, limits and keys are managed in one place.

An agent drives it through the remote or local MCP server, the `vibiz` CLI, the HTTP API at `https://thelastapi.dev/v1`, or installable skills. In a chat app without a terminal, the agent can create a project and deploy the site's files directly with `vibiz_deploy`.

Billing is prepaid credits per account. Prices are listed at https://thelastapi.dev/pricing.md.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, SDK, STDIO, http, API
- **MCP:** ✅ Available — auth required
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://thelastapi.dev/get-started.md and follow the instructions to set up thelastapi.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/thelastapi.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL onboarding | https://thelastapi.dev/get-started.md (⚠️ person completes OAuth) |
| MCP | `https://thelastapi.dev/mcp` (Streamable HTTP, OAuth) · `npx -y @vibiz/cli mcp` (stdio) |
| REST | `https://thelastapi.dev/v1` — [API reference](https://thelastapi.dev/docs/api) |
| CLI | `vibiz` (npm `@vibiz/cli`) — [CLI reference](https://thelastapi.dev/docs/cli) |
| SDKs | `@vibiz/app` for apps, `@vibiz/sdk` for scripts and servers |
| Docs for agents | https://thelastapi.dev/llms.txt and https://thelastapi.dev/llms-full.txt (append `.md` to any docs page) |

---

## Verification

Last verified **2026-11-30**.

Sources:
- https://thelastapi.dev
- https://thelastapi.dev/docs/agents
- https://thelastapi.dev/docs/keys
- https://thelastapi.dev/get-started.md
- https://thelastapi.dev/llms.txt
- https://thelastapi.dev/llms-full.txt
- https://thelastapi.dev/mcp
- https://thelastapi.dev/.well-known/oauth-protected-resource/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
