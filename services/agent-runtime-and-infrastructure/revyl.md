# Revyl

> **"Verification infrastructure for cloud agents"**

| | |
|---|---|
| **Website** | https://revyl.com |
| **Docs** | https://docs.revyl.com/agents/mcp |
| **GitHub** | https://github.com/RevylAI/revyl-cli (MIT CLI, Agent Skills and plugins); https://github.com/RevylAI/verify (Apache-2.0 SDKs) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | CLI MIT, Verify SDKs Apache-2.0. The hosted service is closed source |
| **Publisher** | Revyl (maker disclosure in issue #453) |
| **Latest-month signal** | Checked 2026-12-14: [homepage](https://revyl.com), [MCP setup](https://docs.revyl.com/agents/mcp.md), [MCP tools](https://docs.revyl.com/reference/mcp-tools), [llms.txt](https://revyl.com/llms.txt) and [pricing](https://revyl.com/pricing) returned HTTP 200. An unauthenticated MCP `initialize` POST to https://backend.revyl.ai/api/v1/mcp returned 401 with `WWW-Authenticate: Bearer resource_metadata="https://backend.revyl.ai/.well-known/oauth-protected-resource/api/v1/mcp"`. Listed in the official MCP registry as `com.revyl/revyl` |
| **Verified at** | 2026-12-14 |

---

## Official Website

https://revyl.com

Homepage H1: *"Verification infrastructure for cloud agents"*, followed by *"Agents build, run and verify every change on Revyl's devices and Macs."* `llms.txt`: *"Revyl is verification infrastructure for cloud agents. Agents build, run and verify every change on Revyl's iOS simulators, Android emulators, web browsers and macOS workspaces."* It also says Revyl is not a coding agent or an IDE.

Pricing (https://revyl.com/pricing): the Free plan includes up to 1,200 device minutes a month on iOS, Android and web with no card, and 2 devices at once. Pro is pay as you go ($0.075 per device minute on iOS and Android after the free minutes), adds macOS computers and allows 10 devices at once.

---

## Official Repo

https://github.com/RevylAI/revyl-cli (MIT): the `revyl` CLI, `revyl mcp serve` (a stdio relay to the hosted server), Agent Skills under `skills/`, and plugins for Claude Code, Codex, Cursor and other clients.

https://github.com/RevylAI/verify (Apache-2.0): Verify SDKs for TypeScript (`@revyl/verify`), Python (`revyl-verify`) and Go, which open a device, browser or Mac from code, act in plain language and check the result.

The hosted MCP server and device fleet are closed source.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one setup page and registers the server, but a person signs in with OAuth, or a headless agent needs a personal Revyl API key, before the agent can operate.**

**One-sentence instruction:**

```
Read https://docs.revyl.com/agents/mcp.md and follow it.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

People still have to do these things:
- Have a Revyl account (free signup at https://app.revyl.ai/signup).
- At the keyboard: complete Revyl's OAuth sign-in in the browser and pick the organization when the MCP client asks.
- Headless or cloud agents: create a personal Revyl API key and put it in the agent's secret store, sent as `Authorization: Bearer <key>`. The server refuses keys in the URL and organization keys that belong to no person.
- Macs (Revyl computers) need Pro, so the organization needs a card on file.

Remote MCP (OAuth on first use):

```bash
claude mcp add --scope project --transport http revyl https://backend.revyl.ai/api/v1/mcp
```

Skills and CLI:

```bash
npx skills add RevylAI/revyl-cli#stable -y
curl -fsSL https://revyl.com/install.sh | sh
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add RevylAI/revyl-cli#stable -y
```

| Skill | What It Teaches the Agent |
|---|---|
| `revyl-cli` | Routing skill for the `revyl` CLI: run and verify an app on a cloud device with `revyl dev`, write, import or optimize tests, triage a failed run, review the app's Atlas screens |
| `revyl-mcp` | The same work through the hosted MCP tools |
| `revyl-cli-dev-loop` / `revyl-mcp-dev-loop` | Run local changes on a cloud device and check them step by step |
| `revyl-cli-create` / `revyl-mcp-create` | Write an end-to-end test from plain-language steps |
| `revyl-cli-analyze` / `revyl-mcp-analyze` | Find why a test run failed |
| `revyl-cli-atlas` | Read the app's Atlas map of screens and flows |

---

## MCP

**Status:** ✅ Available (hosted remote, plus a local stdio relay)

| Detail | Value |
|---|---|
| **Endpoint** | `https://backend.revyl.ai/api/v1/mcp` (unauthenticated requests return 401, verified 2026-12-14) |
| **Transport** | Streamable HTTP; `revyl mcp serve` relays stdio to the same server |
| **Auth** | OAuth 2.1 (dynamic client registration + PKCE), or a personal Revyl API key as `Authorization: Bearer` |
| **Registry** | `com.revyl/revyl` in the official MCP registry |
| **Tools** | Device sessions (`start_device_session`, `device_instruction`, `device_validation`, `device_action`, `screenshot`, `computer_action`, `get_session_recording`, `stop_device_session`), apps and cloud builds, Atlas (`atlas_search`, `atlas_graph`, `atlas_diff`, `start_exploration`), tests and runs (`run_test`, `get_run`, `create_test`, `update_test`) — full list at https://docs.revyl.com/reference/mcp-tools |
| **Compatible Clients** | Claude Code, Codex, Cursor, VS Code, ChatGPT, Claude, Grok and any Streamable HTTP MCP client |
| **Docs** | https://docs.revyl.com/agents/mcp |

`?toolsets=` narrows the tool list (for example `?toolsets=core` for the device loop only) and `read_only=true` drops every tool that starts or changes something. Deleting saved tests, workflows or apps needs the opt-in `deletes` toolset.

---

## What It Does

Revyl gives a coding agent cloud iOS simulators, Android emulators, web browsers and macOS computers to run and check its own changes. The agent starts a session on the build or branch it names, carries out steps in plain language ("tap Sign in") or as direct taps, typing and swipes, and asserts statements about the screen, getting a screenshot back for each step. Afterwards it can report the session's recording and steps with a link a person can watch.

Around that loop, the same server lists apps and builds, starts cloud builds from the linked GitHub repository, runs saved end-to-end tests and explains failures with the failing step's screenshot, and reads Revyl Atlas, a map of the app's screens and flows filled in by sessions, tests and explorer agents.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage H1: *"Verification infrastructure for cloud agents"* and *"Agents build, run and verify every change on Revyl's devices and Macs."* Sources: https://revyl.com, https://revyl.com/llms.txt |
| **Agent-specific primitive** | An agent-controlled device session lifecycle: `start_device_session` (with `idle_timeout_seconds`, `max_lifetime_seconds` and an `idempotency_key`), `device_instruction` and `device_validation` (a plain-language step or assertion returning a screenshot), `computer_action` for Macs, and `stop_device_session`. Source: https://docs.revyl.com/reference/mcp-tools |
| **Autonomy-compatible control plane** | After one OAuth sign-in or with an API key, the agent starts, drives, checks and stops sessions with no per-action click. Sessions end after 5 idle minutes by default and the agent loses control after one hour; organizations are capped at 2 devices at once on Free and 10 on Pro. `read_only=true` and toolsets limit what an agent may do. |
| **M2M integration surface** | Hosted Streamable HTTP MCP, `revyl` CLI with `--json`, `revyl mcp serve` stdio relay, Verify SDKs (TypeScript, Python, Go), REST API, Agent Skills, `llms.txt`. |
| **Identity / delegation** | OAuth per person and organization, acting with that person's role (starting sessions needs Member or higher), or a personal API key that acts as the person who created it. The runtime key Revyl injects into a cloud agent acts as the person who launched it. Every session is recorded with per-step screenshots and attributed to the organization. There is no separate per-agent identity. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Device session** | iOS simulator, Android emulator, web browser or macOS computer started on a named build or branch, with idle and lifetime limits and an idempotency key. |
| **Plain-language step and check** | `device_instruction` carries out one step; `device_validation` checks one statement against the screen and returns pass or fail with a screenshot. |
| **Direct actions** | Up to 10 taps, typing, swipes, key presses, `open_url` or app launches per call, stopping at the first failure. |
| **Session recording** | Recording status and up to 100 steps placed on it, with a link to watch in Revyl; the download link is never returned to the agent. |
| **Saved tests and runs** | Run a test or workflow, follow it, and read the first failing step with the agent's reasoning and screenshot; create a test from steps, YAML or a session the agent drove. |
| **Atlas** | Search, summarize and diff an app's map of screens and flows; send 1–3 explorer agents through a build to fill it. |

---

## Autonomy Model

1. A person signs in once with OAuth, or the agent's environment holds a personal API key.
2. The agent calls `list_apps` / `list_builds` to find the build, or `start_build` for a branch's newest pushed commit.
3. The agent calls `start_device_session` with the platform and build or branch.
4. The agent drives the session with `device_instruction`, `device_action` or `computer_action`, and checks results with `device_validation`, reading the returned screenshots.
5. The agent calls `stop_device_session`, then `get_session_recording` to report what it did, or `run_test` / `create_test` to keep the flow as a regression test.

For local, unpushed changes the agent uses the CLI (`revyl dev`) in its own shell; `get_cli_skill` returns those steps.

---

## Identity and Delegation Model

- OAuth: the person picks the organization and the agent acts as that person with their current role.
- API key: a personal key, accepted only in the `Authorization` header, acting as the person who created it; organization keys are refused.
- Tool scope: `?toolsets=` and `read_only=true` limit what a given connection can start or change; deletes need the opt-in `deletes` toolset.
- Audit: sessions, steps, screenshots and recordings are stored in Revyl and attributed to the organization; builds and sessions draw on the organization's minutes.
- No separate agent credential: the agent's identity is the delegating person's.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://backend.revyl.ai/api/v1/mcp` (Streamable HTTP, OAuth or API key) |
| Stdio MCP relay | `revyl mcp serve` |
| CLI | `revyl` (MIT), `curl -fsSL https://revyl.com/install.sh \| sh` |
| SDKs | `@revyl/verify` (TypeScript), `revyl-verify` (Python), Go module, from https://github.com/RevylAI/verify |
| REST API | API-key or OAuth 2.1 ([Sign in with Revyl](https://docs.revyl.com/oauth-apps)); errors at https://docs.revyl.com/reference/api-errors |
| Skills | `npx skills add RevylAI/revyl-cli#stable -y` |

---

## Human-in-the-Loop Support

A person signs in with OAuth once, or creates the API key. Each session has a live viewer link a person can open, and recordings with per-step screenshots let a reviewer check what the agent did. Starting a build or session uses the organization's minutes, so the docs tell agents to start one only when asked; no per-action approval is required once started.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **BrowserStack / Sauce Labs device clouds** | Built for human QA engineers and CI scripts driving Appium or XCUITest by selectors; no plain-language step or assertion primitive, no agent sign-in flow, no per-step evidence returned to an agent. |
| **Local simulators and emulators** | Need a Mac or Android toolchain on the agent's machine, which cloud and Linux sandboxes do not have. |

---

## Use Cases

- **Verify a change before opening a PR** — the coding agent runs the app on a cloud iOS or Android device, walks the changed flow and attaches the screenshots.
- **Cloud agents without a Mac** — Claude Code on the web, Codex cloud, Cursor Cloud Agents or Devin run iOS apps on Revyl's simulators.
- **Keep a flow as a test** — turn a session the agent drove into a saved end-to-end test and run it on later builds.
- **Map an app** — send explorer agents through a build and query the resulting Atlas of screens and flows.
