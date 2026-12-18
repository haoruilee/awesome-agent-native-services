# SeedTopic

> **"Self-serve Reddit marketing API and MCP server with automated subreddit rule pre-check and logged-out visibility verification."**

| | |
|---|---|
| **Website** | https://seedtopic.com/ |
| **Docs** | https://seedtopic.com/api-docs |
| **GitHub** | https://github.com/Pocketaigc/seedtopic-mcp |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |

## Official Website
https://seedtopic.com/

## Official Repo
https://github.com/Pocketaigc/seedtopic-mcp

---

## How to Use (Agent Onboarding)

**Quickest verified path:**

Run the zero-dependency Python 3.10+ stdio MCP server offline in `--demo` mode (no API key required) or connect with an API key via `https://seedtopic.com/api-docs`:

```bash
git clone https://github.com/Pocketaigc/seedtopic-mcp.git
python3 seedtopic-mcp/server.py --demo --self-check
```

---

## Agent Skills
**Status:** ⚠️ No dedicated AgentSkills package found; agents onboard via the stdio MCP server and OpenAPI 3.1 REST specification.

## MCP
**Status:** ✅ Available (official MIT stdio MCP server with 7 tools and zero-key `--demo` self-check mode).

## What It Does
Exposes subreddit rule pre-check, brand visibility diagnostics, order preview/creation, and logged-out post visibility verification to AI agents over MCP and an OpenAPI 3.1 REST API.

## Why It Is Agent-Native
Every workflow—from inspecting subreddit posting rules (`subreddit-rule-precheck`) and previewing pricing to verifying logged-out visibility after publication—is exposed as deterministic, machine-readable JSON tool calls with zero-key `--demo` verification.

## Primary Primitives
- Subreddit rule & flair pre-check (`https://seedtopic.com/en/features/subreddit-rule-precheck`)
- OpenAPI 3.1 REST client endpoints (`https://seedtopic.com/api-docs`)
- 7-tool stdio MCP server (`Pocketaigc/seedtopic-mcp`) with offline `--demo` mode
- Logged-out public visibility verification and 48-hour retention status polling

## Autonomy Model
Agents can validate target subreddit constraints, preview execution parameters, submit tasks, and poll logged-out public visibility state programmatically without browser automation.

## Identity and Delegation Model
Scoped API key (`X-API-Key`) per workspace authorizes REST and MCP calls; `--demo` mode operates read-only with no credentials.

## Protocol Surface
Stdio MCP Server (Python 3.10+, zero external dependencies) and OpenAPI 3.1 REST API.

## Human-in-the-Loop Support
Preview endpoints and read-only `--demo` mode let operators inspect rules and budgets before authorizing live execution.

## Why Generic Alternatives Do Not Qualify
Generic social schedulers rely on human dashboards and lack structured subreddit rule pre-check tools, MCP tool schemas, and automated logged-out visibility verification.

## Use Cases
Automated subreddit compliance pre-checks, developer/SaaS community launch workflows, and verifiable Reddit thread monitoring for AI agents.
