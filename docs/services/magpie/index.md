---
title: "Magpie | Agent-Native Services"
service_name: "Magpie"
description: "Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Plan, Kimi Code and more — and use them in Claude Code, Codex, Claude Desktop or any…"
permalink: /services/magpie/
page_kind: service
service_slug: "magpie"
category_slug: "llm-gateway-and-routing"
category_label: "LLM Gateway & Routing"
hero_image: "/assets/images/editorial-routing.webp"
image: "/assets/images/editorial-routing.webp"
classification: "agent-native"
dossier_path: "services/llm-gateway-and-routing/magpie.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/llm-gateway-and-routing/magpie.md"
tagline: "Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Plan, Kimi Code and more — and use them in Claude Code, Codex, Claude Desktop or any other agent"
verified_at: "2026-12-18"
website: "https://usemagpie.ai"
repository: "https://github.com/yetone/magpie"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">LLM Gateway &amp; Routing</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://usemagpie.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://usemagpie.ai/docs/start" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/yetone/magpie" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/llm-gateway-and-routing/magpie.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Magpie is an open-source (MIT) local AI gateway, subscription pool, and configuration switcher built specifically for coding and desktop AI agents. A person adds each API key or existing subscription once (Claude Pro/Max, ChatGPT Plus/Pro, GitHub Copilot, Gemini Code Assist, Antigravity, DeepSeek, Kimi, GLM, Qwen, MiniMax, OpenRouter, Ollama, or local servers), and Magpie exposes a single local gateway at `127.0.0.1:3425`.

The gateway translates bidirectionally between OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, and Google Gemini APIs with streaming, tool calls, and reasoning preserved, so agents locked to one wire format (such as Claude Code on Messages or Codex on Responses) can run on any provider's models. Behind a single model name, Magpie routes across multiple accounts and keys by intent, round robin, least used, or earliest quota reset, skips rate-limited or exhausted accounts automatically before the agent sees an error, tracks token/cache/cost usage per agent and session, and masks sensitive values before requests leave the machine.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / local gateway ⚠️ — requires local install (or Docker) and operator sign-in or API keys for upstream providers.
- **Catalog protocols:** MCP, CLI, http
- **MCP:** ✅ Available (local MCP router and utility MCP servers)
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package. Magpie includes a built-in Library that manages instructions, MCP servers, skills, hooks, and subagents across local coding agents.
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** CLI / local gateway ⚠️ — requires local install (or Docker) and operator sign-in or API keys for upstream providers.

```bash
curl -fsSL https://usemagpie.ai/install.sh | sh
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/llm-gateway-and-routing/magpie.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| HTTP Gateway | `http://127.0.0.1:3425` — OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, Google Gemini, plus `/v1/magpie/quotas` and `/v1/magpie/usage` |
| CLI | `magpie` (`magpie group`, `magpie quota --json`, `magpie quota wait`, `magpie usage --csv`, `magpie model price`) |
| MCP | Local MCP router + search & `analyze_image` MCP servers ([docs](https://usemagpie.ai/docs/mcp-router)) |
| Container | `ghcr.io/yetone/magpie` for headless server/NAS operation |
| Machine Docs | `https://usemagpie.ai/llms.txt` and `https://usemagpie.ai/llms-full.txt` |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://usemagpie.ai
- https://usemagpie.ai/llms.txt
- https://github.com/yetone/magpie

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/llm-gateway-and-routing/' | relative_url }}"><small>Collection</small><strong>← LLM Gateway &amp; Routing</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
