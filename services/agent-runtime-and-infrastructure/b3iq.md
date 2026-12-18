# B3IQ Platform

> **"Run agents faster. Each in its own VM."**

| | |
|---|---|
| **Website** | https://b3iq.org/platform |
| **Docs** | https://docs.b3iq.org |
| **GitHub** | https://github.com/b3-fun/b3iq-skills (MIT: official Agent Skill, MCP manifest, and setup instructions) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | Repository MIT (`b3-fun/b3iq-skills`). The hosted control plane, microVM fleet, and remote MCP server are proprietary |
| **Publisher** | B3IQ (NPC Labs, Inc.); maker disclosure in issue #480 |
| **Latest-month signal** | Checked 2026-12-17: [platform page](https://b3iq.org/platform), [skill.md](https://b3iq.org/skill.md), [llms-quickstart.txt](https://b3iq.org/llms-quickstart.txt), [sandboxes docs](https://docs.b3iq.org/platform/sandboxes), [Vault docs](https://docs.b3iq.org/platform/vault), and [early-preview docs](https://docs.b3iq.org/concepts/beta) returned HTTP 200. [b3-fun/b3iq-skills](https://github.com/b3-fun/b3iq-skills) is MIT and synced at v0.3.5. `https://api.b3iq.org/.well-known/oauth-protected-resource` publishes RFC 9728 OAuth 2.1 metadata; `@b3iq/sdk`, `@b3iq/mcp`, and `b3iq` CLI are on npm and `b3iq` is on PyPI |
| **Verified at** | 2026-12-17 |

---

## Official Website

https://b3iq.org/platform

Homepage H1: *"Run agents faster. Each in its own VM."* Agent quickstart (https://b3iq.org/llms-quickstart.txt): *"From bare metal to agents: B3IQ Platform (agents, deploy, sandboxes, browsers, render, tools, automations), Workcells, Serverless Inference, and dedicated owned NVIDIA machines."*

**Access status:** [B3IQ Platform is in early preview](https://docs.b3iq.org/concepts/beta) and opens per person, on request. All documentation, OpenAPI specifications (`https://api.b3iq.org/openapi.json`), Agent Skills (`https://b3iq.org/skill.md`), and interactive agent demos (`https://b3iq.org/platform/templates`) are public.

---

## Official Repo

https://github.com/b3-fun/b3iq-skills (MIT): official Agent Skill (`skills/b3iq/SKILL.md`), SHA-256 verification digest, and MCP server connection manifest (`org.b3iq/platform`).

The hosted control plane, microVM runtime, and remote MCP server are closed source.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one skill file or quickstart doc, installs the CLI/MCP client, and learns every primitive, but a person must first request early access and mint a scoped `B3IQ_API_KEY` from the dashboard before the agent can execute live calls.**

**One-sentence instruction:**

```
Read https://b3iq.org/skill.md and follow the instructions.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

People still have to do these things:
- Request early access: [B3IQ Platform is in early preview](https://docs.b3iq.org/concepts/beta) and access opens per person on request.
- Mint a scoped key: `skill.md` instructs the agent to ask a workspace admin or developer to create a scoped `B3IQ_API_KEY` at `https://b3iq.org/dashboard/keys?tab=api`.
- Top-ups and cap raises: when credits run out (`402 credits_exhausted`), the agent can request a `/pay/<token>` hand-off URL (`b3iq billing handoff --wait`) for a workspace admin to approve, or use a key with the `billing:topup` scope to fetch a Coinbase `x402_url` within workspace limits (`https://docs.b3iq.org/billing/agentic-payments`).

Remote MCP (Streamable HTTP):

```bash
claude mcp add --transport http b3iq https://api.b3iq.org/mcp
```

Local stdio MCP and CLI:

```bash
npx -y @b3iq/mcp@0.3
npm install -g b3iq
b3iq sandbox create --template base --name check --json
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add b3-fun/b3iq-skills
```

Also hosted directly at `https://b3iq.org/skill.md` with a SHA-256 verified skills index at `https://b3iq.org/.well-known/agent-skills/index.json` and scoped per-product API briefs at `https://b3iq.org/llms-api/{sandboxes,browsers,agents,deploy,render,tools,automations,inference}.txt`.

---

## MCP

**Status:** ✅ Official remote and local MCP server

- **Remote Streamable HTTP:** `https://api.b3iq.org/mcp` (supports `?toolsets=sandboxes,vision,render,routines,infer,platform,listeners,agents`, `?routines=all`, and `?detail=compact|full`; 15 default tools covering sandboxes, browsers, render, routines, and action catalog packs)
- **Local stdio bridge:** `npx -y @b3iq/mcp@0.3`
- **Official MCP Registry:** `org.b3iq/platform`
- **Server Card:** `https://b3iq.org/.well-known/mcp/server-card.json`
- **Docs:** https://docs.b3iq.org/sdks/mcp

---

## What It Does

B3IQ Platform gives each AI agent its own isolated Linux microVM alongside managed headless Chrome browsers, media rendering, durable scheduled routines, action catalog packs, and OpenAI/Anthropic-compatible inference behind one API key and one USD balance.

Sandboxes support persistent filesystems, snapshot, pause, resume, and copy-on-write forking so an agent can branch parallel solution attempts from a warm state and keep the passing copy ([Sandboxes docs](https://docs.b3iq.org/platform/sandboxes)). [B3IQ Vault](https://docs.b3iq.org/platform/vault) keeps third-party API secrets outside the sandbox environment and injects credentials on outbound requests at the egress proxy boundary only for allowlisted hosts.

Managed Browsers expose `vision_scrape`, `vision_map`, `vision_crawl`, and `vision_act` over the same SDK, CLI, and MCP endpoint ([Browsers docs](https://docs.b3iq.org/platform/browsers)).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage H1: *"Run agents faster. Each in its own VM."* Quickstart: *"From bare metal to agents: B3IQ Platform (agents, deploy, sandboxes, browsers, render, tools, automations), Workcells, Serverless Inference, and dedicated owned NVIDIA machines."* Sources: https://b3iq.org/platform, https://b3iq.org/llms-quickstart.txt |
| **Agent-specific primitive** | Per-agent isolated Linux microVMs with snapshot, pause, resume, and copy-on-write fork; Vault egress credential proxy keeping raw secrets out of untrusted sandbox code; agent-oriented browser tools (`vision_scrape`, `vision_map`, `vision_crawl`, `vision_act`) and durable routines. Sources: https://docs.b3iq.org/platform/sandboxes, https://docs.b3iq.org/platform/vault, https://docs.b3iq.org/platform/browsers |
| **Autonomy-compatible control plane** | Once a scoped `B3IQ_API_KEY` is configured, an agent creates, forks, executes in, and deletes microVMs, drives headless browsers, renders screenshots/video, and invokes tools with zero UI clicks. Constraints are enforced via per-capability scopes, egress allowlists, daily caps, and explicit human `/pay` hand-offs for credit top-ups. |
| **M2M integration surface** | Remote Streamable HTTP MCP (`https://api.b3iq.org/mcp`), local stdio MCP (`@b3iq/mcp`), TypeScript SDK (`@b3iq/sdk`), Python SDK (`b3iq`), structured CLI (`b3iq --json --idempotency-key`), OpenAPI 3.1 (`https://api.b3iq.org/openapi.json`), RFC 9727 API Catalog (`/.well-known/api-catalog`), and Markdown alternates (`Accept: text/markdown`). |
| **Identity / delegation** | Scoped API keys (`sandboxes:run`, `browsers:run`, `render:run`, `agents:run`, `billing:topup`) and RFC 9728 OAuth 2.1 resource metadata (`https://api.b3iq.org/.well-known/oauth-protected-resource`) bound what each agent key can invoke; Vault isolates third-party credentials to allowlisted egress hosts so delegated calls stay auditable without exposing raw keys inside the sandbox. |

---

## Primary Primitives

| Capability | Detail |
|---|---|
| **Isolated microVM sandboxes** | Dedicated Linux microVM per sandbox with snapshot, pause, resume, and copy-on-write fork (`sandbox_create`, `sandbox_exec`, `sandbox_read_file`, `sandbox_write_file`, `sandbox_delete`). |
| **Vault egress credential proxy** | Write-only secrets injected at the egress boundary only for allowlisted hosts (`b3iq vault set --value-stdin --hosts ...`), so untrusted agent code never reads raw API keys. |
| **Managed headless browsers** | Cloud browser sessions exposing `vision_scrape`, `vision_map`, `vision_crawl`, and `vision_act` over SDK, CLI, and MCP. |
| **Render & durable routines** | HTML-to-screenshot/video rendering (`render_screenshot`, `render_video`) and scheduled durable workflows (`routine_run`). |
| **Serverless & dedicated inference** | OpenAI- and Anthropic-compatible API (`https://api.b3iq.org/v1`) billed from the same USD balance as sandboxes and browsers. |

---

## Autonomy Model

1. A workspace admin or developer obtains early access and creates a scoped `B3IQ_API_KEY` at `https://b3iq.org/dashboard/keys?tab=api`.
2. The agent reads `https://b3iq.org/skill.md` (or `https://b3iq.org/llms-quickstart.txt`) and connects via remote MCP (`https://api.b3iq.org/mcp`), CLI (`b3iq`), or SDK (`@b3iq/sdk` / `b3iq`).
3. The agent runs full code-edit-test-browse-render loops autonomously across isolated microVM sandboxes and managed browsers, using `Idempotency-Key` on mutating requests.
4. When a task needs third-party credentials, Vault injects them on egress for allowlisted domains without placing secrets inside the VM.
5. If workspace credits run out (`402 credits_exhausted`), the agent generates a `/pay/<token>` hand-off URL for human approval or triggers a bounded `billing:topup` flow.

---

## Identity and Delegation Model

- **Scoped API keys and OAuth 2.1 metadata:** Keys carry granular capability scopes (`sandboxes:read|write|run`, `browsers:read|write|run`, `render:read|write|run`, `agents:read|write|run`, `billing:topup`) advertised at `https://api.b3iq.org/.well-known/oauth-protected-resource`.
- **Zero-secret sandbox boundary:** B3IQ Vault holds third-party tokens outside the microVM and swaps them into outbound requests only for explicitly configured destination hosts.
- **Per-sandbox isolation:** Each sandbox runs in its own Linux microVM with configurable egress policies, preventing cross-session state or secret leakage.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://api.b3iq.org/mcp` (Streamable HTTP, Bearer API key / RFC 9728 OAuth 2.1 discovery) |
| Stdio MCP bridge | `npx -y @b3iq/mcp@0.3` |
| TypeScript & Python SDKs | `@b3iq/sdk` (npm) and `b3iq` (PyPI) |
| Structured CLI | `npm install -g b3iq` (`--json`, `--quiet`, `--idempotency-key`) |
| Agent Skills | `npx skills add b3-fun/b3iq-skills` (`https://b3iq.org/skill.md`, `https://b3iq.org/.well-known/agent-skills/index.json`) |
| OpenAPI & Discovery | `https://api.b3iq.org/openapi.json`, `https://b3iq.org/.well-known/api-catalog`, `https://b3iq.org/.well-known/mcp/server-card.json`, `https://b3iq.org/llms.txt` |

---

## Human-in-the-Loop Support

A person requests early preview access, creates the scoped `B3IQ_API_KEY`, configures Vault secrets and host allowlists, and approves billing hand-offs at `https://b3iq.org/pay/<token>`. Once provisioned, sandbox creation, forking, execution, browser actions, rendering, and cleanup run autonomously within those scopes.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **AWS EC2 / generic cloud VMs** | Provisioned around human DevOps lifecycles; no per-agent copy-on-write microVM forking, no egress Vault credential proxy for untrusted LLM code, and no native MCP or Agent Skills onboarding. |
| **Generic Docker containers + self-hosted Playwright** | Requires manual orchestration, shares host kernel isolation by default, exposes environment secrets inside the container, and lacks unified agent-scoped MCP discovery and billing hand-offs. |

---

## Use Cases

- **Parallel speculative coding agents** — fork a warm microVM into multiple isolated branches, run tests in parallel, and keep the passing branch.
- **Zero-secret tool execution** — let untrusted coding agents call external APIs through Vault egress injection without placing credentials inside the sandbox filesystem or env.
- **Browser QA and research loops** — combine managed headless browsers (`vision_scrape`, `vision_act`), microVM Python verification, and screenshot/MP4 rendering from a single MCP server.
