# Bowmark

> **"Give your AI agent every website as an API"**

| | |
|---|---|
| **Website** | https://bowmark.ai |
| **Docs** | https://bowmark.ai/llms.txt · https://bowmark.ai/docs/installation.md · https://bowmark.ai/docs/http-api · https://api.bowmark.ai/openapi.json |
| **GitHub** | https://github.com/bowmark-ai/skill (MIT: official Agent Skill) · https://github.com/bowmark-ai/mcp (public MCP package: stdio bridges) |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/bowmark-ai/skill?style=social)](https://github.com/bowmark-ai/skill) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Agent Skill MIT ([bowmark-ai/skill](https://github.com/bowmark-ai/skill)). The public MCP package repo [bowmark-ai/mcp](https://github.com/bowmark-ai/mcp) has no license file, and its npm/PyPI packages are marked `UNLICENSED`. The hosted service is closed-source |
| **Verified at** | 2026-12-18 |
| **URL onboarding** | ⚠️ Not a one-URL join: a person still creates the Bowmark account and API key |
| **Disclosure** | Proposed by [Metroxe](https://github.com/Metroxe), who disclosed "I work on Bowmark" in [#410](https://github.com/haoruilee/awesome-agent-native-services/issues/410). |
| **Latest-month signal** | Checked 2026-12-18: [homepage](https://bowmark.ai) HTTP 200, title "Bowmark AI: Give your AI agent every website as an API", H1 "Remaking the web for AI." [llms.txt](https://bowmark.ai/llms.txt), [skill.md](https://bowmark.ai/skill.md), [installation.md](https://bowmark.ai/docs/installation.md), [signed-in sites](https://bowmark.ai/docs/signed-in-sites), [pricing](https://bowmark.ai/docs/pricing), [HTTP API](https://bowmark.ai/docs/http-api) and [OpenAPI](https://api.bowmark.ai/openapi.json) HTTP 200. Unauthenticated `GET /v1/library` HTTP 401 and `POST /v1/run` `needs_user`, both telling the agent to ask its user to sign up and create an API key. Remote MCP `POST https://api.bowmark.ai/mcp` `initialize` HTTP 200 as `bowmark` 8.253.0; `tools/list` returned 19 tools; an unauthenticated MCP `run` returned `needs_user` with "A Bowmark account is required." [bowmark-ai/skill](https://github.com/bowmark-ai/skill) is MIT |

---

## Official Website

https://bowmark.ai

Page title: "Bowmark AI: Give your AI agent every website as an API". Homepage headline: "Remaking the web for AI." The agent-facing description is in [llms.txt](https://bowmark.ai/llms.txt): "The web as a typed capability library. An agent reads the library, writes a short JavaScript script against it, and Bowmark runs that script on the live sites."

---

## Official Repo

- Agent Skill (MIT): https://github.com/bowmark-ai/skill — `bowmark/SKILL.md`, install with `npx skills add bowmark-ai/skill`.
- Public MCP package: https://github.com/bowmark-ai/mcp — thin stdio bridges to the hosted server (`uvx bowmark-mcp` on PyPI, `npx @bowmark/mcp` on npm) and the Claude Desktop `.mcpb` bundle. The repo has no license file.

The hosted Bowmark service, API and remote MCP server are closed-source.

---

## How to Use (Agent Onboarding)

> **⚠️ URL Onboarding with a human step: the agent can read the setup docs, but a person still creates the Bowmark account and API key.**

**Interaction pattern:** `URL Onboarding` ⚠️ + **remote MCP** + **HTTP API** + **Agent Skill**

[https://bowmark.ai/docs/installation.md](https://bowmark.ai/docs/installation.md) and [https://bowmark.ai/skill.md](https://bowmark.ai/skill.md) are written for an agent to read, but both stop at the account. `skill.md` says: "Bowmark requires an account. Every call below needs an API key [...] If you do not have one, stop and ask your user to sign up at https://bowmark.ai/sign-up and create a key at https://bowmark.ai/dashboard/keys — you cannot create one yourself."

People still have to do these things:
- Sign up at https://bowmark.ai/sign-up (free; the first $10 of usage is free, no card needed).
- Create an API key at https://bowmark.ai/dashboard/keys, or sign in to Bowmark in the browser for ChatGPT, the Claude app, Claude Code or Codex, which can sign in instead of using a key.
- Sign in on the real site when a signed-in function pauses and hands back a sign-in link.

Remote MCP (Streamable HTTP, bearer key):

```bash
claude mcp add --transport http bowmark https://api.bowmark.ai/mcp --header "Authorization: Bearer $BOWMARK_API_KEY"
```

HTTP API, once the key exists:

```bash
# 1. Read the typed function library for a task
curl -s "https://api.bowmark.ai/v1/library?query=flights" -H "Authorization: Bearer $BOWMARK_API_KEY"

# 2. Run a short script written against it
curl -s -X POST https://api.bowmark.ai/v1/run \
  -H "Authorization: Bearer $BOWMARK_API_KEY" -H 'Content-Type: application/json' \
  -d '{"script":"const { flights } = await bowmark.flights.search({from:\"SFO\",to:\"JFK\",depart:\"2027-03-02\"}); return flights.slice(0,3);"}'
```

Checked 2026-12-18 with no credential: `GET https://api.bowmark.ai/v1/library` returned HTTP 401, and `POST https://api.bowmark.ai/v1/run` returned `status: "needs_user"` with "Bowmark needs an account, and this call presented none, so nothing ran. You cannot fix this yourself." followed by the sign-up and key steps.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add bowmark-ai/skill
```

| Skill | What It Teaches the Agent |
|---|---|
| [`bowmark`](https://github.com/bowmark-ai/skill/blob/main/bowmark/SKILL.md) (v6.1.0) | Call `get_library` for a task, write a short async JavaScript script against the typed functions, send it to `run`, and branch on `status`; also `get_usage`, secrets and saved connections |
| [bowmark.ai/skill.md](https://bowmark.ai/skill.md) | Setup briefing for an agent: account and key requirement, HTTP calls, Node and Python clients |

---

## MCP

**Status:** ✅ Available (hosted remote server)

| Detail | Value |
|---|---|
| **Endpoint** | https://api.bowmark.ai/mcp (discovery: https://bowmark.ai/.well-known/mcp.json) |
| **Transport** | Streamable HTTP |
| **Auth** | Bowmark API key as `Authorization: Bearer <key>`, or a browser sign-in for ChatGPT, the Claude app, Claude Code and Codex |
| **Tools** | 19 on 2026-12-18: `get_library`, `run`, `report`, `get_usage`, `session_call`, `session_close`, connection tools (`list_connections`, `add_connection`, `wait_for_sign_in`, `logout_connection`, `delete_connection`), secret tools (`list_secrets`, `request_secret`, `get_secret_link`), `support`, `builds`, and `llm_poll` / `llm_answer` / `llm_detach` |
| **Stdio bridges** | `uvx bowmark-mcp` (PyPI) and `npx @bowmark/mcp` (npm), from https://github.com/bowmark-ai/mcp |
| **Compatible Clients** | Claude Code, Claude Desktop, ChatGPT, Cursor, Codex, and other MCP clients |

Checked 2026-12-18 with no credential: `initialize` returned HTTP 200, server `bowmark` 8.253.0, protocol `2025-06-18`, and `tools/list` returned 19 tools. An unauthenticated `get_library` call for "flights" returned library text (library lookups are free), while an unauthenticated `run` returned `needs_user` with "A Bowmark account is required."

---

## What It Does

Bowmark exposes websites as a typed function library that a model reads before it writes code. The agent asks `get_library` what functions exist for a task or site, writes a short async JavaScript script against those functions, and sends it to `run`. Bowmark runs the script on the live sites and returns typed results, so the agent does not drive a browser itself. One script can combine several sites. Sites without dedicated functions can be read with `bowmark.read.page`.

When a function needs a login, the run pauses with `status: "needs_user"` and a sign-in link for the agent to pass to its user. After the person signs in on the real site, the same script returns the data. If a site or field is missing, the agent can file a gap with `report`.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Page title "Give your AI agent every website as an API" — https://bowmark.ai. llms.txt: "The web as a typed capability library. An agent reads the library, writes a short JavaScript script against it, and Bowmark runs that script on the live sites." — https://bowmark.ai/llms.txt |
| **Agent-specific primitive** | `get_library`: a queryable library of typed function signatures across sites, written for a model to read before it writes code. `run`: one short script that can combine several sites and returns typed results. Pause and hand back: a function that needs a login returns a sign-in link for the agent to give its user (https://bowmark.ai/docs/signed-in-sites). `report`: the agent files a gap when a site or field is missing. |
| **Autonomy-compatible control plane** | After the one-time account and key setup, an agent runs full lookup-script-result loops with no per-action confirmation. Scheduled scripts can use a stored `bowmark.secret()` reference instead of waiting for a person. Constraints: every account has a monthly spend cap, $50 to start, and calls stop at the cap (https://bowmark.ai/docs/pricing). A few functions that run inside the user's Chrome through the Bowmark Buddy extension cannot run unattended. |
| **M2M integration surface** | Remote MCP https://api.bowmark.ai/mcp, stdio MCP bridges, HTTP API with OpenAPI 3.1 (https://api.bowmark.ai/openapi.json), Node (`@bowmark/web`) and Python (`bowmark-web`) libraries, Agent Skill, llms.txt and per-page `.md` docs. The dashboard is for keys and billing, not the agent's operating flow. |
| **Identity / delegation** | **Partial, stated plainly:** access is per account and API key; there is no separate per-agent identity or delegated-permission model. The agent never sees or types a password and holds only connection ids for saved logins. Anything a signed-in call does happens on the user's real account, as if they had clicked it (https://bowmark.ai/docs/signed-in-sites). Each run has a run id, and usage is readable at `GET /v1/usage`. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`get_library`** (`GET /v1/library`) | Read typed function signatures, arguments, return types and examples for a task or site; free |
| **`run`** (`POST /v1/run`) | Execute one short async JavaScript script on live sites; returns `{ runId, ok, status, result, logs, error, ms }` |
| **Sign-in handoff** | A signed-in function pauses with `needs_user` and `meta.handoff.url`; the person signs in, then the same script returns data |
| **Connections** | Saved site logins, each with a connection id the script names as `{ connection: id }` |
| **Secrets** | `request_secret` gives the user a link to store a credential; scripts refer to it as `bowmark.secret("name")` |
| **`report`** | File a missing site or field, only with the user's agreement |
| **`get_usage`** (`GET /v1/usage`) | Itemized spend for the account |

---

## Autonomy Model

1. A person signs up and creates a Bowmark API key, or signs in to Bowmark from ChatGPT, the Claude app, Claude Code or Codex.
2. The agent connects over MCP, HTTP, or a client library, and reads the skill or docs.
3. It calls `get_library` for each part of the task, writes a short script, and sends it to `run`.
4. If the run pauses with `needs_user`, the agent gives the user the sign-in link and re-sends the same script after sign-in.
5. It checks `status` and `incomplete` before trusting a result, reads usage when asked, and reports gaps with the user's agreement.
6. Spending stops at the account's monthly cap.

---

## Identity and Delegation Model

- **Per account and key:** access is tied to the Bowmark account and its API keys. There is no separate per-agent identity or delegated-permission model. The signed-in sites doc says: "Your account is every API key of one Bowmark user."
- **No passwords in the agent:** the agent never sees or types a password. Saved logins are named connections, and the agent passes a connection id.
- **Signed-in calls act as the user:** "Anything a signed-in call does happens on the user's real account, as if they had clicked it."
- **Customer separation is the caller's job:** Bowmark does not keep one customer's logins apart from another's under one account; the caller keeps the mapping and passes the right connection id.
- **Attribution:** each run returns a `runId`, and account usage is itemized at `GET /v1/usage`.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Remote MCP | https://api.bowmark.ai/mcp, Streamable HTTP, bearer key or browser sign-in |
| Stdio MCP | `uvx bowmark-mcp`, `npx @bowmark/mcp` |
| HTTP API | `GET /v1/library`, `POST /v1/run`, site functions, scripts, files, connections, usage — https://bowmark.ai/docs/http-api |
| OpenAPI | https://api.bowmark.ai/openapi.json (OpenAPI 3.1) |
| Libraries | `@bowmark/web` (Node), `bowmark-web` (Python) |
| Agent Skill | `npx skills add bowmark-ai/skill`; https://bowmark.ai/skill.md |
| Agent docs | https://bowmark.ai/llms.txt and `.md` versions of docs pages |

---

## Human-in-the-Loop Support

A person creates the account and API key (or signs in to Bowmark from a chat app), signs in on real sites when a run hands back a sign-in link, enters stored secrets on a Bowmark page, confirms deleting a saved login, and manages billing and the monthly spend cap. Between those steps the agent queries the library, runs scripts and reads results on its own.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A site's own public API** | Built for developers shipping products, covers one site, needs its own signup and key, and most sites have none |
| **General scraping API** | Returns a page for the developer to parse; no typed function library for a model to read, and no agent-written script that combines several sites |
| **Browser automation driven by the agent** | The agent operates clicks and forms itself; Bowmark instead gives typed functions and returns structured results, pausing with a sign-in link when a login is needed |

---

## Use Cases

- **Live price and availability checks** — compare fares, shipping rates or product prices across several sites in one script.
- **Tasks behind forms and filters** — search listings, configure a product, or start a booking through typed functions.
- **Signed-in account tasks** — with the user's saved login, read their orders, connections or saved items; the call acts as the user's account.
- **Scheduled checks** — run a script on a schedule and keep results between runs.
