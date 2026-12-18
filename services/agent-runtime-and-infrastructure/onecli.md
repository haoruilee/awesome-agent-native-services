# OneCLI

> **"OneCLI is a credential vault and gateway for AI agents that run in sandboxes. Agents get exactly the access their job needs, and never see a secret."**

| | |
|---|---|
| **Website** | https://onecli.sh |
| **Docs** | https://onecli.sh/docs/quickstart.md |
| **GitHub** | https://github.com/onecli/onecli |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/onecli/onecli?style=social)](https://github.com/onecli/onecli) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | Apache-2.0 |
| **Compliance** | SOC 2 Type II |
| **Latest-month signal** | Checked 2026-12-18: [onecli.sh](https://onecli.sh), [onecli.sh/llms.txt](https://onecli.sh/llms.txt), [onecli.sh/skill.md](https://onecli.sh/skill.md), and [api.onecli.sh/auth.md](https://api.onecli.sh/auth.md) return HTTP 200. `GET https://api.onecli.sh/v2/agent-sessions/me` returns 401 unauthenticated as expected. [onecli/onecli](https://github.com/onecli/onecli) is Apache-2.0, 3,704 stars, pushed 2026-12-14, latest release `v3.4.0` (2026-12-13). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://onecli.sh

---

## Official Repo

https://github.com/onecli/onecli

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / URL-guided agent session ⚠️ — an agent can read `https://onecli.sh/skill.md` and even mint an unclaimed cloud test-key account via `onecli signup`, but a person still needs to approve a session (`onecli connect`) or claim the vault and populate real upstream credentials.

**Quickest verified path:**

```bash
# Self-signup (creates an unclaimed cloud account with a Test key + claim link for the user):
curl -fsSL https://onecli.sh/start | sh -s -- --signup --services github,linear

# Or connect interactively with a person present (prints a browser approval URL & code):
ONECLI_API_HOST=https://api.onecli.sh onecli connect
```

---

## Agent Skills

**Status:** ✅ Available at [`https://onecli.sh/skill.md`](https://onecli.sh/skill.md) (`https://api.onecli.sh/v2/skill`)

The `onecli` skill teaches an agent how to verify its session (`onecli status`, `GET /v2/agent-sessions/me`), handle `session_over` / `session_paused` states, check route permissions (`onecli check <METHOD> <URL>`), request browser approval (`onecli connect`), or self-provision an unclaimed test session (`onecli signup`).

---

## MCP

**Status:** ⚠️ No MCP server for credential injection (by design, OneCLI operates as an outbound HTTP/proxy gateway covering MCP calls, CLIs, `curl`, and SDKs made from inside sandboxes). OneCLI does host a documentation MCP server at `https://onecli.sh/docs/mcp` (`HTTP 200`).

---

## What It Does

OneCLI is an open-source (Apache-2.0) credential vault and egress proxy gateway for AI agents running inside sandboxes such as E2B, Daytona, Docker, or local agent runners. Instead of handing an agent raw API keys, OAuth tokens, or passwords inside environment variables, the operator stores secrets in a OneCLI vault (or connects 1Password / Bitwarden for just-in-time retrieval).

The sandboxed agent makes ordinary API, CLI, or MCP requests through the OneCLI gateway with no real credentials in its environment. For every outbound request, OneCLI checks the agent session's scope, target service permissions, and approval rules, injects the upstream credential on the way out, logs the call, and handles held/paused sessions (`407` / `session_paused`) cleanly. Cloud hosting is free up to 5,000 requests/month (with paid tiers at $20/mo and $90/mo), or teams can self-host the entire Apache-2.0 stack.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | `llms.txt`: *"OneCLI is a credential vault and gateway for AI agents that run in sandboxes. Agents get exactly the access their job needs, and never see a secret."* ([onecli.sh/llms.txt](https://onecli.sh/llms.txt)) |
| **Agent-specific primitive** | Time- and service-bounded agent sessions (`ONECLI_AGENT_TOKEN`), out-of-band egress credential injection (secret never enters agent memory/env/context), `onecli check <METHOD> <URL>` preflight permission check, browser device-code session approval (`onecli connect`), and explicit `session_paused` / `session_over` states |
| **Autonomy-compatible control plane** | Within an active session's granted services and rules, sandboxed agents execute arbitrary `curl`, SDK, CLI, and MCP calls unattended; held calls or paused sessions tell the agent explicitly via `407` / `onecli status` |
| **M2M integration surface** | HTTP/HTTPS proxy gateway, REST API (`https://api.onecli.sh/v2/agent-sessions/me`, `POST /v2/agent-session-requests`), `onecli` CLI, `skill.md`, `auth.md`, and `llms.txt` |
| **Identity / delegation** | Distinguishes the operator's vault (holding upstream keys or 1Password/Bitwarden links) from each time-boxed, service-scoped `agent-session` token; every proxied request is evaluated and logged per session |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Vault & egress gateway** | Injects real credentials into outbound HTTP/MCP/CLI calls outside the sandbox so the agent never holds secrets |
| **Agent session** | Time-limited `ONECLI_AGENT_TOKEN` bound to one vault and a chosen set of services, returning `200`, `session_paused`, or `session_over` |
| **Approval flow** | `onecli connect` / `POST /v2/agent-session-requests` creates a short verification code and URL for a human to select vault, services, and expiry |
| **Permission preflight** | `onecli services` and `onecli check <METHOD> <URL>` let an agent inspect allowed targets before attempting a call |
| **Unclaimed test signup** | `onecli signup` mints an unclaimed account with a Test key (`httpbin.org/bearer`) and a `message_for_person` claim link |
| **External secret bridges** | Pulls credentials at request time from 1Password or Bitwarden across 100+ connectors |

---

## Autonomy Model

```
Operator stores upstream keys in OneCLI vault (or connects 1Password/Bitwarden)
    ↓
Session starts via env (ONECLI_AGENT_TOKEN), orchestrator proxy, or `onecli connect` approval
    ↓
Agent runs inside sandbox and calls APIs / CLIs / MCPs through the OneCLI gateway
    ↓
Gateway checks session expiry, service rules, and approvals; injects secret on egress
    ↓
If `407` / `session_paused`, agent runs `onecli status` and notifies operator without retrying
```

---

## Identity and Delegation Model

- **Vault vs. session**: Upstream secrets stay in the operator's vault; the agent receives only a short-lived `ONECLI_AGENT_TOKEN` scoped to specific services and an expiry time.
- **Zero secret exposure**: Credentials are injected outside the sandbox on the gateway egress path, never written to agent env vars, logs, or context windows.
- **Audit & limits**: Every proxied request is logged against the session. OneCLI explicitly documents its threat boundary: it prevents key exfiltration and enforces gateway permissions, but does not inspect semantic intent of an already-authorized call or traffic bypassing the proxy.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Proxy Gateway | Outbound HTTP/HTTPS credential-injecting gateway for `curl`, SDKs, CLIs, and MCP calls |
| CLI | `onecli` (`connect`, `signup`, `status`, `services`, `check`, `exec`, `wait`, `whoami`) |
| REST API | `GET /v2/agent-sessions/me`, `POST /v2/agent-session-requests`, `POST /v2/agent-session-requests/{id}/token` |
| Agent Skills / Docs | `https://onecli.sh/skill.md`, `https://api.onecli.sh/auth.md`, `https://onecli.sh/llms.txt`, docs MCP `https://onecli.sh/docs/mcp` |

---

## Human-in-the-Loop Support

A human stores keys in the vault and approves scoped, time-bounded sessions via browser (`onecli connect` with code verification) or claims an agent-created test account (`onecli signup`). Sessions can be paused (`session_paused`) or ended at any time, and rules can hold specific calls for approval.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **`.env` files / environment variables** | Put raw long-lived secrets directly inside the sandbox where prompt injection or untrusted code can print and exfiltrate them |
| **Generic secret managers (Vault, AWS Secrets Manager)** | Designed to hand secrets to backend services rather than keeping keys outside an untrusted agent sandbox with per-session expiry and `onecli connect` approval codes |
| **Static outbound HTTP proxy** | Lacks agent session lifecycles (`session_paused` / `session_over`), service-level rules, `onecli check`, and agent-readable `skill.md` / `auth.md` flows |

---

## Use Cases

- **Sandboxed coding & cloud agents** — run Claude Code, Codex, or custom agents in E2B/Daytona/Docker with GitHub, Linear, or Stripe access while keeping real keys out of the sandbox
- **1Password / Bitwarden broker** — let agents call authenticated APIs without copying vault passwords into agent configs
- **Time-boxed contractor/CI agent sessions** — grant temporary access to specific services with automatic expiry and full call logs
