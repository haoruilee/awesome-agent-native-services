---
title: "traceroot | Agent-Native Services"
service_name: "traceroot"
description: "the open-source platform that continuously improves your ai agents"
permalink: /services/traceroot/
page_kind: service
service_slug: "traceroot"
category_slug: "observability-and-tracing"
category_label: "Observability & Tracing"
hero_image: "/assets/images/editorial-observability.webp"
image: "/assets/images/editorial-observability.webp"
classification: "agent-native"
dossier_path: "services/observability-and-tracing/traceroot.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/traceroot.md"
tagline: "the open-source platform that continuously improves your ai agents"
verified_at: "2026-12-16"
website: "https://traceroot.ai"
repository: "https://github.com/traceroot-ai/traceroot"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Observability &amp; Tracing</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache 2.0 core; the ee/ folders are under a separate Enterprise license</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-16</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://traceroot.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://traceroot.ai/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/traceroot-ai/traceroot" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/traceroot.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

traceroot records each agent run as a trace: the model calls, tool calls and agent steps, with inputs, outputs, token usage, cost and timing. The Python and TypeScript SDKs are built on OpenTelemetry.

Detectors use an LLM judge to check a sample of production traces for one problem each, such as a hallucination, a failed task or a logic error. Repeated hits for the same problem are grouped into one signal, which reopens by itself if the problem comes back after it was resolved. The traceroot Agent reads a trace from the signal and, when GitHub is connected, the code at the commit that ran, then writes a root cause analysis.

A coding agent can read all of this over the CLI, the API or MCP, change the agent's code, and run an offline evaluation against a versioned dataset before shipping.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI setup run by a coding agent, remote MCP, or SDK with a project API key
- **Catalog protocols:** Agent Skill, MCP, REST, CLI, SDK, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** CLI setup run by a coding agent, remote MCP, or SDK with a project API key

```
# Add tracing to a repository (Python or TypeScript):
npx -y traceroot-cli@latest setup --no-input --api-key "$TRACEROOT_API_KEY"

# Remote MCP (Streamable HTTP, OAuth sign-in or API key):
claude mcp add --transport http traceroot https://mcp.traceroot.ai/mcp

# Coding-time Skills:
npx skills add traceroot-ai/traceroot-skills

# SDK:
pip install traceroot   # or: npm install @traceroot-ai/traceroot
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/traceroot.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Python SDK | `pip install traceroot` |
| TypeScript SDK | `npm install @traceroot-ai/traceroot` |
| CLI | `npx -y traceroot-cli@latest` |
| REST API | `/api/v1/public` on traceroot Cloud or a self-hosted deployment ([authentication](https://traceroot.ai/docs/api-reference/authentication)) |
| MCP | `https://mcp.traceroot.ai/mcp` (Streamable HTTP) |
| Docs for agents | https://traceroot.ai/llms.txt, https://traceroot.ai/docs/getting-started/coding-agents.md |

Self-hosting is documented at https://traceroot.ai/docs/developer/self-hosting.

---

## Verification

Last verified **2026-12-16**.

Sources:
- https://github.com/traceroot-ai/traceroot

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/observability-and-tracing/' | relative_url }}"><small>Collection</small><strong>← Observability &amp; Tracing</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
