# TinyFish

> **"The web stack for AI agents."**

| | |
|---|---|
| **Website** | https://www.tinyfish.ai |
| **Docs** | https://docs.tinyfish.ai |
| **GitHub** | https://github.com/tinyfish-io/tinyfish-cookbook |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution](README.md) |
| **License** | Hosted service; the cookbook (examples and Agent Skills) is MIT |
| **Verified at** | 2026-12-14 |
| **URL onboarding** | ⚠️ Requires human setup: a person creates the API key or completes the MCP sign-in once. |
| **Disclosure** | [Proposed by a TinyFish employee](https://github.com/haoruilee/awesome-agent-native-services/issues/461). |

## Official Website

https://www.tinyfish.ai

## Official Repo

https://github.com/tinyfish-io/tinyfish-cookbook

## How to Use (Agent Onboarding)

**Interaction pattern:** Remote MCP, or REST / SDK with an API key

Add the remote MCP server `https://agent.tinyfish.ai/mcp` to the client. ⚠️ A person completes the OAuth sign-in once, or creates an API key at https://agent.tinyfish.ai/api-keys for REST and SDK use. After that the agent reads https://docs.tinyfish.ai/llms.txt or https://docs.tinyfish.ai/for-coding-agents.md for the whole API surface.

```
# MCP (Streamable HTTP, OAuth 2.1):
https://agent.tinyfish.ai/mcp

# Coding-time Skill:
npx skills add github.com/tinyfish-io/tinyfish-cookbook --skill use-tinyfish

# SDK / REST:
pip install tinyfish   # or: npm install @tiny-fish/sdk
```

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add github.com/tinyfish-io/tinyfish-cookbook --skill use-tinyfish
```

| Skill | What It Teaches the Agent |
|---|---|
| `use-tinyfish` | When and how to use TinyFish search, page fetch, the web agent and remote browser sessions ([SKILL.md](https://github.com/tinyfish-io/tinyfish-cookbook/blob/main/skills/use-tinyfish/SKILL.md)) |

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP endpoint** | https://agent.tinyfish.ai/mcp |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1; an `initialize` without a token returns 401 with `WWW-Authenticate` pointing at `/.well-known/oauth-protected-resource/mcp`. Clients that set headers can send an API key instead. |
| **Tools** | Web agent runs (sync and async, status, cancel), search, page fetch, remote browser sessions (create, list, close), monitors, deep research and saved sign-in profiles. See the [tools reference](https://docs.tinyfish.ai/mcp-integration/tools). |
| **Compatible Clients** | Claude Desktop, Claude Code, ChatGPT, Cursor, Codex, Windsurf and other MCP clients ([setup](https://docs.tinyfish.ai/mcp-integration)) |

## What It Does

An agent sends a start URL and a plain-language goal, optionally with an `output_schema`, and a hosted web agent (TinyAgent) works through the live site in its own browser (navigation, forms, logins, pagination) and returns the result as JSON in that shape. The run has an id the agent can poll, cancel or receive by webhook.

For direct control, TinyBrowser creates a remote Chromium session and returns a CDP URL for the agent's own Playwright, Puppeteer or Selenium code, with an inactivity timeout and an explicit terminate call. Search and page fetch return ranked results as JSON and pages as clean markdown, HTML or JSON for model context.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage H1 "The web stack for AI agents.", followed by "Search, extract, browse, and act on the web with one platform." Page title "TinyFish — Web Infrastructure for AI Agents". https://www.tinyfish.ai |
| **Agent-specific primitive** | Goal-in, typed-JSON-out web agent runs with a run lifecycle (`PENDING`, `RUNNING`, `COMPLETED`, `FAILED`, `CANCELLED`) and error categories written for a program deciding whether to retry; remote browser sessions with a create / CDP connect / terminate lifecycle. [Runs](https://docs.tinyfish.ai/tinyagent/explanation/runs), [TinyBrowser](https://docs.tinyfish.ai/tinybrowser) |
| **Autonomy-compatible control plane** | Once a key or MCP sign-in exists, an agent can search, fetch, start a run, poll it, read the result and close a browser session with no human click. Constraints: per-run step and duration limits, isolated runs and sessions, vault logins opt-in per run and scoped to named credentials, saved sign-ins only through explicit profiles. |
| **M2M integration surface** | REST API with OpenAPI specs, Python and TypeScript SDKs, CLI (`@tiny-fish/cli`), remote MCP server. The dashboard is only needed to create a key. https://docs.tinyfish.ai |
| **Identity / delegation** | An API key acts for the account or organization it was created in; organization workflow keys belong to the organization and cannot use members' vault credentials or saved profiles. Login credentials come from the user's password manager through TinyVault, are scoped per run and are not shown to the model. Every run is recorded step by step, with per-step screenshots over the API. |

## Primary Primitives

| Primitive | Description |
|---|---|
| **Web agent run** | URL + goal (+ optional `output_schema`) → structured JSON result, with a run id to poll, cancel or receive by webhook |
| **Remote browser session** | Hosted Chromium with a CDP URL, inactivity timeout and explicit terminate |
| **Search** | Ranked web, news or research-paper results as JSON |
| **Fetch** | Up to 10 URLs per call as markdown, HTML or JSON |
| **Run record** | Step-by-step history with screenshots, readable by run id |
| **Saved sign-in profile** | Explicit, opt-in login state for later runs |

## Autonomy Model

1. The agent searches or picks a start URL.
2. It starts an asynchronous run with a goal and an `output_schema`, and gets a run id.
3. It polls the run (or takes a webhook) until a final status.
4. It reads `result`, branching on the status it asked for in the schema, since a finished run may not have met the goal.
5. For scripted work it opens a browser session, drives it over CDP and terminates it.

## Identity and Delegation Model

- Requests act for the account or organization the API key or MCP connection belongs to; TinyFish does not mint a separate identity per agent.
- Organization workflow keys keep working when their creator leaves and cannot use anyone's vault credentials or saved profiles.
- Vault credentials are opt-in per run (`use_vault`) and can be limited to named items (`credential_item_ids`); the model does not see them.
- Runs can be listed and read by id, with each step's screenshot available over the API.

## Protocol Surface

| Interface | Detail |
|---|---|
| REST API | `agent.tinyfish.ai` (web agent runs), `api.browser.tinyfish.ai` (browser sessions), search and fetch endpoints; OpenAPI specs |
| Python SDK | `pip install tinyfish` |
| TypeScript SDK | `npm install @tiny-fish/sdk` |
| CLI | `@tiny-fish/cli` |
| MCP | `https://agent.tinyfish.ai/mcp` (Streamable HTTP, OAuth 2.1) |
| Docs for agents | https://docs.tinyfish.ai/llms.txt, https://docs.tinyfish.ai/for-coding-agents.md |

## Human-in-the-Loop Support

A person completes the first key creation or MCP sign-in. While a run is active, a streaming URL shows the live browser. Runs that would sign in can use a saved profile the person set up by signing in by hand in a live browser; when a run needs a sign-in it has no profile for, it returns a profile hint for the person rather than trying to log in.

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Self-hosted headless Chrome with Playwright or Selenium** | Executes steps a developer already wrote. No goal-in, typed-result-out run, no run record with per-step screenshots, and no scoped credential handling. |
| **Scraping proxy API** | Returns a page, not the result of a multi-step task, and has no run lifecycle an agent can poll or cancel. |

## Use Cases

- **Data behind interaction** — fill a search form, page through results and return the rows as JSON.
- **Same goal across many sites** — run one goal and schema per URL and compare the results.
- **Remote browser for existing scripts** — attach Playwright to a TinyBrowser session instead of running Chromium locally.
- **Search then read** — find pages with search and read them as markdown for model context.
