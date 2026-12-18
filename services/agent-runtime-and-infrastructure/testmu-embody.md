# TestMu Embody

> **"Give Every Agent a Body"**

| | |
|---|---|
| **Website** | https://www.testmuai.com/embody/ |
| **Docs** | https://www.testmuai.com/support/docs/embody-overview/ |
| **GitHub** | https://github.com/LambdaTest/embody (Apache-2.0: docs, Agent Skills, setup CLI and stdio bridge, issue tracker) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | Repository Apache-2.0. The hosted MCP server and the machine fleet are closed source |
| **Publisher** | TestMu AI (formerly LambdaTest); maker disclosure in issue #477 |
| **Latest-month signal** | Checked 2026-12-17: [homepage](https://www.testmuai.com/embody/), [embody.md](https://www.testmuai.com/embody.md), [agents.md](https://www.testmuai.com/embody/agents.md), [SKILL.md](https://raw.githubusercontent.com/LambdaTest/embody/main/SKILL.md) and the [docs](https://www.testmuai.com/support/docs/embody-overview/) returned HTTP 200. An unauthenticated MCP POST to https://embody-mcp.lambdatest.com/mcp returned 401 with `WWW-Authenticate: Bearer realm="MCP Server", resource_metadata="https://embody-mcp.lambdatest.com/.well-known/oauth-protected-resource/mcp"`. `@testmuai/embody` and `@testmuai/embody-skill` 0.1.2 are on npm |
| **Verified at** | 2026-12-17 |

---

## Official Website

https://www.testmuai.com/embody/

Homepage H1: *"Give Every Agent a Body: An Agent Sandbox with Real Phones and Macs"*. Meta description: *"TestMu Embody, an agent sandbox from TestMu AI: Linux and macOS desktops, real iPhones and Android phones, iOS simulators and Android emulators. One MCP server."* The agent-facing product doc (https://www.testmuai.com/embody.md): *"TestMu Embody is an AI agent sandbox: Macs, Linux desktops, emulators, simulators, real iPhones and Android phones that agents lease by the minute over MCP."*

Billing is in TestMu AI credits for every minute a machine is held, from ready to release, with monthly machine plans that include credits. The free plan includes TestMu Embody credits (https://www.testmuai.com/embody/agents.md).

---

## Official Repo

https://github.com/LambdaTest/embody (Apache-2.0): agent instructions (`AGENTS.md`, root `SKILL.md`), the `embody` and `embody-browser` Agent Skills, the free-trial guide, and the `@testmuai/embody` setup CLI and stdio bridge. Issues are filed there.

The hosted MCP server and the machines behind it are closed source.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one skill file and registers the server, but a person completes OAuth with their TestMu AI account before the agent can lease a machine. The no-account trial is a fallback that the agent starts only after asking the person, and it lasts 60 minutes.**

**One-sentence instruction:**

```
Read https://raw.githubusercontent.com/LambdaTest/embody/main/SKILL.md and follow the instructions.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

People still have to do these things:
- Sign in: the skill says *"Have the user complete OAuth with their TestMu AI account."* In a local client the person runs the client's MCP sign-in (for example `/mcp` → `embody` → Authenticate). An agent with no local browser registers an OAuth client, gives the person the authorize link and exchanges the code they paste back ([agents.md, Signing in](https://www.testmuai.com/embody/agents.md)).
- CI and headless agents: a person puts a TestMu AI username and access key in the environment, sent as `Authorization: Basic …`. The docs say never to ask for a key in chat or write it into a config file.
- No account: the agent may start a free trial with three HTTP calls (a challenge, a proof of work, the trial), but only after asking the person. The trial gives a 60-minute bearer token with 100 credits for the Android emulator, Linux and macOS with the iOS Simulator (real phones need an account), and a `claim_url` the person opens to keep the work ([free-trial.md](https://raw.githubusercontent.com/LambdaTest/embody/main/docs/free-trial.md)).
- Purchases: `buy_credits` and `subscribe_plan` are used only when the person asked, within the limit they set.

Remote MCP (OAuth on first use):

```bash
claude mcp add --transport http embody https://embody-mcp.lambdatest.com/mcp
```

Other clients take the same URL as a Streamable HTTP server named `embody`. One command that adds the server to every client it finds and installs the skills (the docs say to ask the person before running it, since it edits their client configs):

```bash
npx @testmuai/embody
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add LambdaTest/embody
# or: npx @testmuai/embody-skill
```

| Skill | What It Teaches the Agent |
|---|---|
| `embody` | Lease a machine over MCP, look and act on it, install apps, read device logs, release it; references for choosing a machine, apps, desktops, the Simulator, real phones, errors, limits, security, credits, plans and the free trial |
| `embody-browser` | Get a cloud Chrome over CDP (`browser_endpoint`, or a Basic header in CI) and drive it with Playwright or Puppeteer without leaking the auth header |
| Root `SKILL.md` (`embody-guide`) | Choose between cloud Chrome and a machine lease, the rules before connecting (approval for sign-in and purchases, secrets, cleanup) |

---

## MCP

**Status:** ✅ Available (hosted remote, plus a stdio bridge for clients without remote support)

| Detail | Value |
|---|---|
| **Endpoint** | `https://embody-mcp.lambdatest.com/mcp`, config name `embody` (unauthenticated requests return 401, verified 2026-12-17) |
| **Transport** | Streamable HTTP (stateless); `npx -y @testmuai/embody mcp` or `mcp-remote` for STDIO-only clients |
| **Auth** | OAuth with a TestMu AI account (authorization server `https://auth.lambdatest.com`, Dynamic Client Registration at `/oauth2/register`, PKCE S256), or `Authorization: Basic` from a username and access key for CI |
| **Tools** | 26: `lease_create`, `lease_get`, `lease_extend`, `lease_release`, `look`, `act`, `wait_for`, `device_control`, `simulator`, `app_upload`, `app_control`, `exec`, `file_transfer`, `device_logs`, `logs`, `lease_metrics`, `record`, `browser_endpoint`, `report_issue`, `guide`, `credits_balance`, `buy_credits`, `plan_status`, `subscribe_plan`, `cancel_plan`, `set_billing_details` |
| **Prompts / resources** | Prompts `test-app`, `reproduce-bug`, `explore-device`, `run-on-desktop`; resources `agent-infra://templates`, `agent-infra://leases/{lease_id}` (and `/screen`, `/ui-tree`, `/actions`) |
| **Compatible Clients** | Claude Code, Cursor, VS Code, Codex, Gemini CLI, Claude Desktop and any Streamable HTTP MCP client |
| **Docs** | https://www.testmuai.com/embody/agents.md |

---

## What It Does

TestMu Embody gives an agent its own machine for as long as the work needs it. Six machine types are available: a macOS VM with Xcode, the iOS Simulator (running inside a macOS VM), a Linux (Ubuntu) VM, an Android emulator, a real Android phone and a real iPhone. The desktops and simulators are virtual machines; only the phones are physical, and they come from a shared pool that can queue. There is no Windows machine.

The agent leases a machine with `lease_create`, reads the screen with `look` (a screenshot, plus a numbered UI tree where the lease's `capabilities.tree` is true, such as the Android emulator and real Android), acts with up to 20 steps per `act` call, waits for a change with `wait_for` instead of sleeping, and ends with `lease_release`. On desktops and the emulator it can also run shell commands and move files; on phones and the emulator it can read logcat or iOS syslog. When the lease ends the machine is wiped (a phone is reset, a VM is replaced).

The same server returns a cloud Chrome CDP endpoint (`browser_endpoint`) for browser-only work, with no lease.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | *"TestMu Embody is an AI agent sandbox: Macs, Linux desktops, emulators, simulators, real iPhones and Android phones that agents lease by the minute over MCP. It gives an AI agent its own real machine [...] to see, tap, type, run and install on, the way a person would."* Sources: https://www.testmuai.com/embody.md, https://www.testmuai.com/embody/ |
| **Agent-specific primitive** | A machine lease the agent opens, drives and closes itself: `lease_create` (template, OS version, device model, session name, device logs, `ttl_seconds`, `idle_timeout_seconds`, `idempotency_key`), `look` with numbered UI refs (`@e1`, `@e2`…), `act`, `wait_for`, `lease_release`. Source: https://www.testmuai.com/embody/agents.md |
| **Autonomy-compatible control plane** | After one sign-in the agent completes the loop with no per-action click: lease, look, act, wait, run commands, install builds, read logs, release. Leases default to 30 minutes and end after 10 idle minutes; the longest lease is set by the plan. Errors return `CODE: message` and `Next: <the call to make>`. A device policy refuses some actions (`BLOCKED_BY_POLICY`). Spending is not autonomous: trials, credit purchases and plans need the person's approval. |
| **M2M integration surface** | Hosted Streamable HTTP MCP with OAuth discovery (`/.well-known/oauth-protected-resource/mcp`), stdio bridge `npx -y @testmuai/embody mcp`, cloud Chrome over CDP, Agent Skills, `agents.md`, `embody.md`, `llms.txt`, free-trial HTTP API. |
| **Identity / delegation** | No separate agent credential: the agent acts under the person's TestMu AI account through its MCP client's OAuth token (or a Basic header in CI), as with Limrun. Attribution is per lease: each lease records the client that created it (`client` in `lease_get`: the MCP client's name and version from its User-Agent, never a secret), and the action log (`logs` with `source: actions`) is the lease's record of every call made on it, with credentials redacted. Source: https://github.com/LambdaTest/embody/blob/main/.agents/skills/embody/references/security.md |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Machine lease** | `lease_create` on one of six templates (`macos-…`, `ios-simulator`, `ubuntu`, `android-emulator`, `real-android`, `real-ios`), with TTL, idle timeout and an idempotency key; `lease_get` lists templates and active leases; `lease_extend`; `lease_release`. |
| **Look and act** | `look` returns a screenshot and a `screenshot_id`, plus a numbered UI tree where the machine has one; `act` takes 1-20 steps (tap, long press, type with `sensitive: true`, key, swipe, scroll, launch) targeting a ref, a selector or x,y; `wait_for` waits for text, an element to go, or a stable screen. |
| **Shell and files** | `exec` and `file_transfer` on macOS, Linux and the Android emulator (not on real phones). |
| **Apps and the Simulator** | `app_upload` and `app_control` install builds (real iPhone builds are re-signed); `simulator` lists, boots, installs and launches in the iOS Simulator inside a macOS lease. |
| **Device logs and recording** | `device_logs` reads logcat or iOS syslog from an offset, kept with the session after release; `record` captures the screen for up to an hour. |
| **Per-lease action log** | `logs` with `source: actions` (and `agent-infra://leases/{lease_id}/actions`): one record per call on the lease, with secrets redacted. |
| **Cloud Chrome** | `browser_endpoint` returns a CDP WebSocket endpoint and headers for Playwright or Puppeteer; no lease needed. |

---

## Autonomy Model

1. The person signs in once with OAuth (or a CI environment holds a username and access key; or, after the person agrees, the agent starts a 60-minute trial).
2. The agent calls `lease_get` to list the templates the account may lease, then `lease_create` with a template and an `idempotency_key`, polling `lease_get` with `wait_seconds` while the lease is queued or provisioning.
3. The agent loops `look` → `act` → `wait_for` (or a fresh `look`) to check every step, and uses `exec`, `file_transfer`, `app_control` or `device_logs` as the machine allows.
4. The agent calls `lease_release` when done, also after a failure; the machine is wiped. Leases that go idle end on their own.
5. If credits run low, the server adds `warnings`; the agent tells the person and buys only if asked.

---

## Identity and Delegation Model

- The agent acts as the signed-in person: OAuth token of the MCP client, or a Basic header built from the person's username and access key in CI. There is no separate agent credential.
- Per-lease client record: each lease stores the client that created it (`client` in `lease_get`, from the MCP client's User-Agent) and an action log of every call on the lease (`logs` `source: actions`), with typed secrets and exec commands shown as `[redacted]`.
- Isolation: a lease belongs to one account; another user's lease and its action log return `NOT_FOUND`. One lease per machine at a time, wiped at release.
- Boundaries: device policy on real phones (no shell, no adb or root tools, no USB-debugging or profile-install prompts, no device-level settings), network rules on desktops (no internal hosts, no scanning, mail, mining or torrents).
- Trial tokens cannot buy credits (`CLAIM_REQUIRED`); the person claims the trial to keep the work.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://embody-mcp.lambdatest.com/mcp` (Streamable HTTP, OAuth or Basic) |
| Stdio MCP bridge | `npx -y @testmuai/embody mcp` |
| Setup CLI | `npx @testmuai/embody` (adds the `embody` server to Claude Code, Cursor, VS Code, Codex CLI and Gemini CLI and installs the skills; `uninstall` removes them) |
| Cloud Chrome | CDP over `wss://embody-api.lambdatest.com/agent/browser`, or `browser_endpoint` from MCP |
| Free-trial API | Three `POST` calls to `https://auth.lambdatest.com/api/agentic/trial/…` |
| Skills | `npx skills add LambdaTest/embody` or `npx @testmuai/embody-skill` |
| Agent docs | https://www.testmuai.com/embody/agents.md, https://www.testmuai.com/embody.md, https://www.testmuai.com/embody/llms.txt |

---

## Human-in-the-Loop Support

A person completes OAuth once, agrees before the agent starts a trial, claims the trial to keep the work, and approves every purchase. `report_issue` only pre-fills a GitHub issue link for the person to review and submit. Once signed in, leasing, driving and releasing a machine need no per-action approval.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Device farms for test suites (Appium / XCUITest grids)** | Built to run a human-written test suite by selectors, not to hand an agent a machine to look at and act on step by step over MCP. |
| **Code sandboxes** | A Linux container or VM only: no real phones, no Mac with Xcode, no iOS Simulator. |
| **Local emulators and simulators** | Tied to the developer's computer and toolchain; not available to a cloud or CI agent. |

---

## Use Cases

- **Develop and see it run** — build on a cloud Mac with Xcode or install a build on a phone, look at the result, fix and repeat.
- **Debug with device logs** — reproduce a crash on a real Android phone with `device_logs: true` and read the stack trace from the same moment.
- **Check on real hardware** — camera, push notifications, performance or a specific model on a real iPhone or Android phone.
- **Cloud and CI agents without devices** — an agent in a Linux sandbox leases a macOS VM or an emulator through the hosted MCP.
