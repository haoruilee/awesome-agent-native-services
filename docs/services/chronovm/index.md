---
title: "ChronoVM | Agent-Native Services"
service_name: "ChronoVM"
description: "The Fastest Linux MicroVM Cloud for Parallel Agent Swarms"
permalink: /services/chronovm/
page_kind: service
service_slug: "chronovm"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/chronovm.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/chronovm.md"
tagline: "The Fastest Linux MicroVM Cloud for Parallel Agent Swarms"
verified_at: "2026-12-31"
website: "https://chronovm.com"
repository: "https://github.com/apenugon/chronovm"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · SDK · A2A · openapi · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-31</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://chronovm.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://chronovm.com/llms.txt · https://chronovm.com/llms-full.txt · https://chronovm.com/openapi.json" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/apenugon/chronovm" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/chronovm.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

ChronoVM is a bare-metal Linux 6.12 KVM microVM cloud built specifically for parallel AI agent swarms. Instead of cold-booting fresh containers per agent step, ChronoVM maintains live Merkle copy-on-write (CoW) memory and disk checkpoints so an orchestrator agent can fork running microVMs in milliseconds, burst individual sandboxes up to 32 vCPUs on bare-metal AMD Zen 5 hardware, and reconcile parallel branch edits with a 3-way Merkle filesystem merge.

Between LLM turns or during human-in-the-loop approval pauses, sandboxes freeze full RAM and disk state to a Merkle checkpoint at `$0.00/hr` compute cost (`sleep`/`wake` and `ChronoGate` policy freezes) and resume without losing running process state. ChronoVM exposes its full control plane over OpenAPI 3.1 REST, hosted Streamable HTTP MCP, stdio MCP, A2A agent card discovery, and typed Python and TypeScript SDKs.

---

## Agent-facing interfaces

- **Interaction pattern:** Hosted Streamable HTTP MCP (https://chronovm.com/mcp), stdio MCP (npx -y chronovm-mcp), Agent Skills (npx skills add apenugon/chronovm), Python & TypeScript SDKs, and REST API (OpenAPI 3.1).
- **Catalog protocols:** Agent Skill, MCP, REST, SDK, A2A, openapi, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** Hosted Streamable HTTP MCP (https://chronovm.com/mcp), stdio MCP (npx -y chronovm-mcp), Agent Skills (npx skills add apenugon/chronovm), Python & TypeScript SDKs, and REST API (OpenAPI 3.1).

```bash
# 1. Hosted Streamable HTTP MCP (Claude Code):
claude mcp add --transport http chronovm https://chronovm.com/mcp

# 2. Or stdio MCP bridge:
npx -y chronovm-mcp

# 3. Install MIT Agent Skills:
npx skills add apenugon/chronovm

# 4. SDKs (PyPI & npm):
pip install chronovm
npm install chronovm

# 5. Zero-signup read-only live benchmark / playground:
curl -sS -X POST https://chronovm.com/edge/playground/run \
  -H "Content-Type: application/json" \
  -d '{"demo":"swarm_merge"}'
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/chronovm.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Hosted MCP** | Streamable HTTP at `https://chronovm.com/mcp` (16 tools, 7 prompts, 39 resources; discovery at `/.well-known/mcp.json`) |
| **Stdio MCP** | `npx -y chronovm-mcp` (MIT, npm & Official MCP Registry) |
| **REST API** | OpenAPI 3.1 (`https://chronovm.com/openapi.json`, 78 paths) |
| **Python SDK** | `pip install chronovm` (+ `langchain-chronovm`, `llama-index-tools-chronovm`, `crewai-chronovm`, `smolagents-chronovm`) |
| **TypeScript SDK** | `npm install chronovm` (+ `mastra-chronovm`, `ai-sdk-chronovm`, `openai-agents-chronovm`, `langchain-chronovm`, `claude-agent-chronovm`, `llamaindex-chronovm`, `sandcastle-chronovm`, `n8n-nodes-chronovm`) |
| **Agent Discovery** | `https://chronovm.com/llms.txt`, `/.well-known/agent-card.json` (A2A), `/.well-known/ard.json` (ARD), `npx skills add apenugon/chronovm` |

---

## Verification

Last verified **2026-12-31**.

Sources:
- https://chronovm.com
- https://chronovm.com/llms.txt
- https://chronovm.com/.well-known/mcp.json
- https://chronovm.com/.well-known/agent-card.json
- https://chronovm.com/openapi.json
- https://chronovm.com/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
