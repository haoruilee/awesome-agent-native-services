# Browz

> **"The most secure anti-detect browser, for you and your AI agents."**

| | |
|---|---|
| **Website** | https://gobrowz.com/ |
| **Docs** | https://gobrowz.com/docs/ai-agents |
| **GitHub** | https://github.com/GoBrowz/browz-agent-recipes (MIT recipes, Agent Skill and plugin manifests) |
| **Classification** | `agent-native` |
| **Category** | [Category README](README.md) |
| **Disclosure** | Submitted by someone who works on Browz |
| **URL onboarding** | ⚠️ Requires human setup: a person installs the Browz app, and the hosted MCP needs an account and OAuth consent. |

---

## Official Website

https://gobrowz.com/

---

## Official Repo

https://github.com/GoBrowz/browz-agent-recipes (MIT). The desktop app and the MCP server are closed source; the launcher is mirrored at https://github.com/GoBrowz/browz-mcp (MIT).

---

## How to Use (Agent Onboarding)

A person installs the Browz desktop app (Mac or Windows) and keeps it open. Then:

```
# MCP (local, stdio, 39 tools):
claude mcp add browz -- npx -y @browz/mcp

# MCP (hosted, Streamable HTTP with OAuth, 17 tools, free public beta):
https://mcp.gobrowz.com/mcp

# Coding-time Skill:
npx skills add GoBrowz/browz-agent-recipes
```

Setup steps per client: https://gobrowz.com/docs/ai-agents. Tool reference: https://gobrowz.com/docs/mcp-tools. Official MCP Registry name: `com.gobrowz/browz`.

⚠️ URL onboarding: not available. An agent cannot sign itself up; a person installs the app, and the hosted server needs an account and OAuth consent.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add GoBrowz/browz-agent-recipes
```

| Skill | What It Teaches the Agent |
|---|---|
| `browz` | Open a session, read the page as a snapshot, act on element refs, hand over to a person, close the session |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/GoBrowz/browz-mcp (launcher, MIT); recipes at https://github.com/GoBrowz/browz-agent-recipes |
| **Transport** | stdio (`npx -y @browz/mcp`, 39 tools); Streamable HTTP with OAuth (`https://mcp.gobrowz.com/mcp`, 17 tools, public beta) |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, VS Code, Gemini CLI, Codex, OpenCode, Google ADK and other MCP clients |

---

## What It Does

Browz is a desktop browser that gives each profile its own cookies, storage, fingerprint and proxy. The same app is operated by hand by people who keep several accounts apart, and it exposes an agent control plane so an AI agent can use those profiles.

An agent opens an isolated profile for a task, reads the page as an accessibility snapshot with element refs, acts on those refs, and closes the session. Ephemeral sessions are wiped on close; a named identity brings the same profile (and its signed-in state) back on the next run. Profiles run on the user's own computer, not in a cloud browser.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "An anti-detect browser for AI agents that limits what each agent can do." (https://gobrowz.com/anti-detect-browser-for-ai-agents). "Give every AI agent its own Browz key: limit it to the scopes, profiles and sites it needs, cap how many calls it can make a minute and a day, and revoke it" (https://gobrowz.com/docs/ai-agents). Dual-surface: people use the same app by hand. |
| **Agent-specific primitive** | `browz_session_open` / `browz_session_close`, `browz_snapshot` + `browz_act` on refs, `browz_request_human`, `browz_credential_fill`. |
| **Autonomy-compatible control plane** | After the MCP server is configured, an agent opens, uses and closes sessions with no per-action confirmation; limits come from the agent key. |
| **M2M integration surface** | MCP (stdio and hosted), local REST API (OpenAPI 3.1: https://gobrowz.com/openapi/local-api.json), CLI, TypeScript and Python SDKs, CDP for Playwright and Puppeteer. |
| **Identity / delegation** | Optional per-agent key with scopes, allowed profiles and sites, per-minute and per-day call caps, and a stop for one agent or all; every call is logged against the key on the user's computer for 90 days. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`browz_session_open` / `browz_session_close`** | One isolated browser profile per agent task; ephemeral sessions are wiped on close, named identities persist |
| **`browz_snapshot` / `browz_act`** | Accessibility-tree snapshot with element refs, and actions on those refs |
| **`browz_request_human`** | The agent hands the window to a person (sign-in, CAPTCHA) and waits |
| **`browz_credential_fill`** | Browz types a stored sign-in into the page; the agent never reads the secret |
| **Agent key** | Scopes, profile and site allowlists, call caps, revocation |

---

## Autonomy Model

```
Person installs Browz and (optionally) creates an agent key
  ↓
Agent connects over MCP and calls browz_session_open
  ↓
Agent reads browz_snapshot, acts with browz_act, fills stored sign-ins with browz_credential_fill
  ↓
Stuck on a sign-in or CAPTCHA: browz_request_human, then continues
  ↓
browz_session_close; call log stays on the user's computer for 90 days
```

---

## Identity and Delegation Model

- **Default:** a local MCP server uses the owner's token. The scoped per-agent key is opt-in.
- **Per-agent key:** scopes, allowed profiles and sites, per-minute and per-day call limits, revocation for one agent or all.
- **Audit trail:** each call logged against the key on the user's computer for 90 days (page address without the query, no page content).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP (local)** | stdio, 39 tools, `npx -y @browz/mcp` |
| **MCP (hosted)** | Streamable HTTP with OAuth, 17 tools, free public beta; the Browz app must still be open on the user's computer |
| **REST API** | Local API, OpenAPI 3.1: https://gobrowz.com/openapi/local-api.json |
| **SDKs / CLI / CDP** | TypeScript and Python SDKs, CLI, CDP for Playwright and Puppeteer |
| **Headless** | `browz-mcp serve` runs it on a server |

---

## Human-in-the-Loop Support

`browz_request_human` hands the window to a person and waits. Sign-ins the user has not stored, and CAPTCHAs, go to a person. People can also use the same profiles by hand.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A normal browser profile driven by a general automation library** | No session per task, no key per agent, no limit on sites, no call log and no hand-off to a person; the user has to build those around it. |
| **Manual dashboard workflow** | A person has to open a window and click through each step the agent needs to do. |

---

## Boundaries (maker disclosure)

- By default a local MCP server uses the owner's token, not a per-agent key; the scoped key is opt-in.
- Not a cloud browser: the Browz app must be installed and open on the user's computer, including for the hosted MCP server.
- An agent cannot sign itself up; a person installs the app, and the hosted server needs an account and OAuth consent.
- The app and the MCP server are closed source (`@browz/mcp` is `UNLICENSED` on npm); the recipes, Agent Skill and launcher mirror are MIT. There is a free plan (5 profiles); larger plans are paid.
- Mac and Windows today; the Linux build does not yet start on Ubuntu 23.10 and later.
- Dual-surface product: the same app is used by people by hand.

---

## Use Cases

- **Signed-in agent work** — an agent returns to the same named profile and finds its sign-ins intact
- **Scoped delegation** — give each agent a key limited to the sites and call rates it needs
- **Hand-off** — an agent asks a person for a sign-in or CAPTCHA and then continues
