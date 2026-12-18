# Magpie

> **"Pool every plan you pay for — Claude, ChatGPT, Copilot, GLM Coding Plan, Kimi Code and more — and use them in Claude Code, Codex, Claude Desktop or any other agent."**

| | |
|---|---|
| **Website** | https://usemagpie.ai |
| **Docs** | https://usemagpie.ai/docs/start |
| **GitHub** | https://github.com/yetone/magpie |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/yetone/magpie?style=social)](https://github.com/yetone/magpie) |
| **Classification** | `agent-native` |
| **Category** | [LLM Gateway & Routing Services](README.md) |
| **License** | MIT |
| **Latest-month signal** | Checked 2026-12-18: [usemagpie.ai](https://usemagpie.ai) and [usemagpie.ai/llms.txt](https://usemagpie.ai/llms.txt) return HTTP 200. [yetone/magpie](https://github.com/yetone/magpie) is MIT, 49,990 stars, pushed 2026-12-17, latest release `v0.1.6651` (2026-12-17). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://usemagpie.ai

---

## Official Repo

https://github.com/yetone/magpie

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / local gateway ⚠️ — requires local install (or Docker) and operator sign-in or API keys for upstream providers.

**Quickest verified path:**

```bash
curl -fsSL https://usemagpie.ai/install.sh | sh
```

Or run on a server/NAS via Docker (`ghcr.io/yetone/magpie`). Once installed, add provider keys or sign in to subscriptions in Magpie, select a model per agent (Claude Code, Codex, Gemini CLI, OpenCode, etc.), or point any client at the local gateway at `http://127.0.0.1:3425` (`OPENAI_BASE_URL`, `ANTHROPIC_BASE_URL`, `GOOGLE_GEMINI_BASE_URL`).

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package. Magpie includes a built-in Library that manages instructions, MCP servers, skills, hooks, and subagents across local coding agents.

Search community skills: `npx clawhub@latest search magpie`. See https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available (local MCP router and utility MCP servers)

Magpie runs a local MCP router giving each agent one consolidated MCP endpoint instead of duplicating per-client MCP server configs, plus built-in web-search and image-analysis (`analyze_image`) MCP servers ([MCP router docs](https://usemagpie.ai/docs/mcp-router)).

| Detail | Value |
|---|---|
| **MCP Docs** | https://usemagpie.ai/docs/mcp-router |
| **Transport** | Local MCP router (desktop / server gateway) |
| **Tools** | Aggregates Library MCP servers plus web search and `analyze_image` |
| **Compatible Clients** | Claude Code, Claude Desktop, Codex, Cursor CLI, OpenCode, Gemini CLI, Goose, and other MCP clients |

---

## What It Does

Magpie is an open-source (MIT) local AI gateway, subscription pool, and configuration switcher built specifically for coding and desktop AI agents. A person adds each API key or existing subscription once (Claude Pro/Max, ChatGPT Plus/Pro, GitHub Copilot, Gemini Code Assist, Antigravity, DeepSeek, Kimi, GLM, Qwen, MiniMax, OpenRouter, Ollama, or local servers), and Magpie exposes a single local gateway at `127.0.0.1:3425`.

The gateway translates bidirectionally between OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, and Google Gemini APIs with streaming, tool calls, and reasoning preserved, so agents locked to one wire format (such as Claude Code on Messages or Codex on Responses) can run on any provider's models. Behind a single model name, Magpie routes across multiple accounts and keys by intent, round robin, least used, or earliest quota reset, skips rate-limited or exhausted accounts automatically before the agent sees an error, tracks token/cache/cost usage per agent and session, and masks sensitive values before requests leave the machine.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | `llms.txt`: *"magpie is a free, open-source (MIT) desktop app for macOS, Windows and Linux that lets every AI agent use every model."* Homepage: *"Pool every plan you pay for... and use them in Claude Code, Codex, Claude Desktop or any other agent."* ([usemagpie.ai](https://usemagpie.ai), [llms.txt](https://usemagpie.ai/llms.txt)) |
| **Agent-specific primitive** | Bidirectional protocol translation (OpenAI Responses ↔ Chat Completions ↔ Anthropic Messages ↔ Gemini) preserving tool calls and thinking blocks; per-agent config surgical patching; quota-window-aware routing groups and `magpie quota wait`; and centralized MCP/skills Library routing |
| **Autonomy-compatible control plane** | Once configured, agents run continuously without manual model switching: Magpie rotates across pooled keys/subscriptions, handles 429 rest periods, fails over across accounts, and exposes `GET /v1/magpie/quotas` and `magpie quota wait` for unattended continuation |
| **M2M integration surface** | Local HTTP gateway (`127.0.0.1:3425` OpenAI/Anthropic/Gemini compatible + `/v1/magpie/quotas` and `/v1/magpie/usage`), `magpie` CLI (`--json`, `--csv`), local MCP router, `llms.txt` / `llms-full.txt` |
| **Identity / delegation** | Tracks token usage, cache hits, and cost per agent, model, account, and session; masks API keys, private keys, tokens, and PII locally before outbound requests; never reads ambient shell env API keys |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Protocol-translating gateway** | `127.0.0.1:3425` translates OpenAI Chat/Responses, Anthropic Messages, and Gemini wire formats while preserving tool calls and reasoning |
| **Routing groups & failover** | Pools multiple keys and subscriptions under one model name with Smart/intent, sequential, round-robin, least-used, weekly-pace, or free-first selection |
| **Quota tracker & wait** | `magpie quota --json`, `GET /v1/magpie/quotas`, and `magpie quota wait` expose subscription reset windows and resume once allowance returns |
| **Per-agent config patcher** | Surgically updates only the target provider/model fields in each agent's native config (`settings.json`, `config.toml`, `opencode.json`) and restores them on switch-back |
| **Privacy masking** | Replaces API keys, private keys, tokens, emails, and card/ID numbers with placeholders before outbound requests and restores them on replies |
| **Library & MCP router** | Single repository of instructions, MCP servers, skills, hooks, and subagents routed to each connected agent |

---

## Autonomy Model

```
Operator adds API keys or signs into subscriptions once in Magpie
    ↓
Magpie patches the agent's native config (or agent points base URL at 127.0.0.1:3425)
    ↓
Agent sends model turns in its native wire protocol (e.g. Anthropic Messages or OpenAI Responses)
    ↓
Magpie masks secrets, picks an active account/key, translates wire format, and streams tool calls
    ↓
On rate limit or exhausted quota, Magpie skips resting accounts and fails over transparently
    ↓
Per-agent tokens, cache hits, and cost are recorded to /v1/magpie/usage
```

---

## Identity and Delegation Model

- Each connected coding agent is tracked separately in usage logs (`/v1/magpie/usage`, `magpie usage --csv`) by agent, model, account, and session.
- Magpie never reads API keys from shell environment variables; upstream credentials stay inside Magpie (optionally encrypted and synced via WebDAV, S3, or GitHub).
- Outbound privacy masking strips secrets and PII from prompts before requests leave the machine and rehydrates them in responses and tool calls.
- Boundary: upstream providers see the operator's signed-in subscription or API key rather than a separate cryptographic per-agent identity.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| HTTP Gateway | `http://127.0.0.1:3425` — OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, Google Gemini, plus `/v1/magpie/quotas` and `/v1/magpie/usage` |
| CLI | `magpie` (`magpie group`, `magpie quota --json`, `magpie quota wait`, `magpie usage --csv`, `magpie model price`) |
| MCP | Local MCP router + search & `analyze_image` MCP servers ([docs](https://usemagpie.ai/docs/mcp-router)) |
| Container | `ghcr.io/yetone/magpie` for headless server/NAS operation |
| Machine Docs | `https://usemagpie.ai/llms.txt` and `https://usemagpie.ai/llms-full.txt` |

---

## Human-in-the-Loop Support

A person installs Magpie and connects their API keys or subscription sign-ins once. After setup, model routing, failover, protocol translation, and secret masking run automatically without per-turn human intervention; operators can inspect per-agent usage, quota alerts, and config drift from the tray app or CLI.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic reverse proxy / nginx** | Does not translate OpenAI Responses ↔ Anthropic Messages ↔ Gemini tool calls, patch agent configs cleanly, or track subscription reset windows |
| **Static API key rotation script** | Cannot pool consumer coding subscriptions (Claude Pro/Max, ChatGPT Plus/Pro, Copilot), understand agent config formats, or preserve prompt-cache affinity |
| **Human chat UI** | Built for interactive browser chats rather than acting as a wire-translating gateway underneath headless CLI and IDE agents |

---

## Use Cases

- **Cross-agent subscription pooling** — run Codex on a Claude Max plan, Claude Code on a ChatGPT Pro or GLM Coding Plan, or Gemini CLI on DeepSeek/Kimi with automatic quota failover
- **Multi-account rate-limit resilience** — keep long coding-agent runs moving across multiple keys and subscriptions without hitting `429` stops
- **Per-agent cost & quota accounting** — break down token, cache-hit, and cost telemetry across Claude Code, Codex, OpenCode, and Cursor sessions from one gateway
- **Secret-safe local routing** — mask local keys and PII before prompts hit external model endpoints while preserving tool-call execution
