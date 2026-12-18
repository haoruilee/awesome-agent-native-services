---
title: "Agnost AI | Agent-Native Services"
service_name: "Agnost AI"
description: "The Self-Maintaining Evals Platform"
permalink: /services/agnost-ai/
page_kind: service
service_slug: "agnost-ai"
category_slug: "observability-and-tracing"
category_label: "Observability & Tracing"
hero_image: "/assets/images/editorial-observability.webp"
image: "/assets/images/editorial-observability.webp"
classification: "agent-native"
dossier_path: "services/observability-and-tracing/agnost-ai.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agnost-ai.md"
tagline: "The Self-Maintaining Evals Platform"
verified_at: "2026-12-17"
website: "https://agnost.ai"
repository: "https://github.com/AgnostAI"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Observability &amp; Tracing</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted product (proprietary); Agent Skills and SDKs are MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-17</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://agnost.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.agnost.ai" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/AgnostAI" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agnost-ai.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Agnost AI monitors and evaluates AI agents in production: chat agents, voice agents, copilots and MCP servers. It reads production conversations and OpenTelemetry traces, groups them by user and session, and shows each conversation's tool calls.

Patterns are checks written in plain English. An LLM judge run by Agnost checks both sides of every conversation against them once it has been idle for 15 minutes, and alerts on matches go to Slack, email or signed webhooks. The conversations behind a pattern, including the failures it flags, become eval dataset rows. Experiments run the agent against a dataset, and an experiment can run as a GitHub Actions check on every pull request.

Auto Improve investigates a production failure, reads the relevant code and opens a GitHub pull request with a fix once an experiment shows the change works. A person reviews and merges it.

---

## Agent-facing interfaces

- **Interaction pattern:** remote MCP with OAuth, coding-time Skill, or OpenTelemetry export
- **Catalog protocols:** Agent Skill, MCP, SDK, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** remote MCP with OAuth, coding-time Skill, or OpenTelemetry export

```
# Remote MCP (Streamable HTTP, OAuth 2.1 with dynamic client registration):
claude mcp add --transport http agnost-ai https://mcp.agnost.ai/mcp

# Coding-time Skills:
npx skills add AgnostAI/skills --skill agnost-ai

# OpenTelemetry export from an instrumented agent:
OTEL_EXPORTER_OTLP_ENDPOINT=https://otel.agnost.ai
OTEL_EXPORTER_OTLP_HEADERS="X-Agnost-Project-ID=<your-project-id>"
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agnost-ai.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `https://mcp.agnost.ai/mcp` (Streamable HTTP, OAuth 2.1) |
| OpenTelemetry | `https://otel.agnost.ai` with the `X-Agnost-Project-ID` header |
| Python SDK | `pip install agnost` |
| SDKs for MCP servers | TypeScript, Python FastMCP, Go (`go get github.com/agnostai/agnost-go`) |
| Auto Improve API | `https://api.agnost.ai/v1/auto-improve/runs` with a project API key |
| Docs for agents | https://agnost.ai/auth.md, https://agnost.ai/llms.txt |

---

## Verification

Last verified **2026-12-17**.

Sources:
- https://github.com/AgnostAI

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/observability-and-tracing/' | relative_url }}"><small>Collection</small><strong>← Observability &amp; Tracing</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
