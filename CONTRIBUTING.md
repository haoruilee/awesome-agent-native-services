# Contributing to Awesome Agent-Native Services

This repository maintains a curated list of services **designed from the ground up for AI agents or for operating live agent systems**. Quality over quantity: every entry must meet a documented admission track, follow a consistent format, and remain accurate over time.

---

## Table of Contents

1. [The Five Criteria](#1-the-five-criteria)
2. [Bonus Signals](#2-bonus-signals)
3. [Explicit Exclusions](#3-explicit-exclusions)
4. [Contribution Workflow](#4-contribution-workflow)
5. [Issue Types and Templates](#5-issue-types-and-templates)
6. [PR Rules](#6-pr-rules)
7. [Service File Format](#7-service-file-format)
8. [Repository Structure](#8-repository-structure)
9. [Category Guidelines](#9-category-guidelines)
10. [Maintenance Responsibilities](#10-maintenance-responsibilities)
11. [Code of Conduct](#11-code-of-conduct)

---

## 1. The Five Criteria

Most services qualify through the **standard five-criteria track** below. A narrow **operator-surface track** is also eligible when the product is purpose-built around live AI-agent state rather than being a generic human dashboard.

We keep the boundary against generic human SaaS and agent builders clear, while evaluating modern agent infrastructure pragmatically: local zero-key MCP servers, coding-agent plugins, x402 wallet-paid tools, and dual-surface products with a companion human UI are all welcome when they genuinely serve AI agents as first-class callers and document their boundaries honestly.

### Operator-Surface Track (Narrow Exception)

A human-facing surface may qualify only when it:

1. is explicitly built to operate or supervise AI agents, not general applications;
2. continuously interprets agent-specific state such as rollout/session identity, context pressure, tool or subagent activity, permissions, Skills, MCP configuration, or quota windows;
3. attributes that state to a concrete agent session or rollout;
4. exposes a dedicated operational surface such as a CLI, wrapper, daemon, hook, or status-line protocol; and
5. documents honestly when autonomy, machine APIs, delegated credentials, approval enforcement, Skills, or MCP are absent.

Generic terminal themes, IDE skins, process monitors, and dashboards that merely relabel ordinary application telemetry do not qualify. This exception changes the interface and delegation tests for read-only operator tools; it does not admit products that were originally human-facing and later added a superficial agent tab.

### 1.1 Agent-First Positioning

The official website, documentation, repository README, `llms.txt`, `SKILL.md`, or MCP server metadata must identify AI agents as a **primary consumer** — not a secondary footnote, marketing add-on, or afterthought.

Having a companion human web UI, dashboard, or studio does **not** disqualify a service when the agent interface (MCP, CLI, SDK, or HTTP API) is designed and documented as a first-class primary product surface.

**Pass examples:**
- "Email for AI agents" (AgentMail)
- "A web browser for AI agents & applications" (Browserbase)
- "Human in the Loop for AI Agents" (HumanLayer)
- "Identity and payments for autonomous AI agents" (Skyfire)
- A hosted MCP server or local coding-agent tool whose docs, `llms.txt`, and `SKILL.md` center on autonomous agent workflows alongside an optional operator UI

**Fail examples:**
- "Powerful automation platform — now with AI agent support"
- "Build apps, workflows, and AI agents" (agents are one of many outputs)
- "The developer platform for everything" (agents mentioned in a blog post)

### 1.2 Agent-Specific Primitives

The service must expose **at least one primitive or workflow specifically designed for autonomous or coding agents** — abstractions shaped around how agents inspect context, manage sessions, coordinate with other agents, or safely take action.

**Pass examples:**
- Agent inbox (not a human's personal mailbox) with webhook-on-inbound-message or verification-code retrieval
- Approval gate with denial-feedback injection into the agent's context window
- Know Your Agent (KYA) identity token, scoped agent wallet, or pre-action spend/signature safety check
- Remote or local agent browser session lifecycle (semantic snapshots, ref-based actions, human takeover leases)
- Cross-agent transcript/memory indexing with token-budgeted retrieval or agent-to-agent task handoff
- Quote-first / free-preview budget gates (e.g., dry-run cost estimation and success-only charging for autonomous callers)
- Durable step checkpoint between LLM calls

**Fail examples:**
- A standard REST CRUD API that happens to be callable by an agent
- A generic data, scraping, weather, news, or RPC API whose only agent angle is a bolted-on MCP wrapper or x402 paywall with no agent-specific workflow primitive
- An email API that requires a human Gmail account

### 1.3 Autonomy-Compatible Control Plane

The service must allow agents to complete the core task loop **without per-action human confirmation**, while providing agent-appropriate constraint mechanisms (spending limits, free previews or quote-before-pay gates, credit balances, local/project scoping, policy gates, session isolation, or approval gates).

Local zero-key tools (stdio MCP servers, local CLIs, coding-agent hooks), OAuth 2.1 + PKCE flows, and stateless x402 wallet-paid endpoints all satisfy this criterion — a heavyweight hosted cloud control plane is not required.

The key question: *Once connected or configured, can an agent complete the task loop this service exists for without a human clicking through every step?*

### 1.4 Machine-to-Machine Integration Surface

For the standard track, the **primary interface** must be an MCP server (Streamable HTTP or stdio), SDK, HTTP/gRPC API, webhook, structured CLI, coding-agent plugin/hook, or machine-readable onboarding doc (`llms.txt` / `SKILL.md`). A human-facing management dashboard or studio is fine as a secondary surface as long as the agent is not forced to click through it during normal operation.

The operator-surface track may instead use a dedicated CLI wrapper, daemon, hook, or status-line protocol, provided it continuously consumes agent-native state and is not a generic dashboard.

### 1.5 Identity, Attribution, and Honest Boundaries

Where the service involves external actions (payments, sending emails, executing tools, making API calls on behalf of users), **dedicated per-agent identity, delegated permissions, and agent-attributed audit trails are strongly preferred** — and expected for multi-agent custody or high-stakes messaging and payment platforms.

At the same time, **account-scoped API keys, OAuth 2.1 client tokens, on-chain wallet attribution (such as x402), or local session/project attribution are acceptable** when the service meets Criteria 1.1–1.4 **and the dossier transparently documents the current identity, permission, and audit boundaries** rather than overclaiming per-agent delegation.

Read-only operator surfaces do not need to mint delegated authority, but they must attribute displayed state to a concrete session or rollout and state clearly that observation is not authorization or enforcement.

---

## 2. Bonus Signals

These are not required, but strengthen an entry. Entries with more bonus signals are more clearly agent-native.

| Signal | Weight | Why it matters |
|---|---|---|
| **URL Onboarding** ⭐⭐⭐ | **Highest** | Agent joins with one sentence — the onboarding flow itself is machine-readable |
| Dedicated agent identity model | High | Agent gets its own credential/wallet/token |
| MCP (Model Context Protocol) support | Medium | Native integration with the agent tool standard |
| Published Agent Skills (`SKILL.md`) | Medium | Installable via `npx skills add` |
| Per-agent state / memory / session | Medium | Service isolates state by agent, not just by user |
| Audit / trajectory / replay / approval artifacts | Medium | Machine-readable evidence of agent actions |

### URL Onboarding — the gold standard

**URL Onboarding** is a special class of agent-nativeness where a service can be joined by an agent reading a single URL:

```
Read <url> and follow the instructions.
```

This means the service's onboarding flow — registration, authentication, capability discovery, protocol rules — is hosted as a machine-readable document that an agent can read and execute autonomously. No human needs to configure anything (beyond perhaps a one-time claim verification).

**What to look for:**
- A `skill.md`, `SKILL.md`, `collab.md`, or equivalent machine-readable protocol file at the service's domain or GitHub
- Documentation that says "read this URL to get started" rather than "install the SDK" or "open the dashboard"
- A registration API that an agent can call directly from the URL's instructions

**Current URL Onboarding services in the catalog:**

| Service | Onboarding instruction |
|---|---|
| **Moltbook** | `Read https://www.moltbook.com/skill.md and follow the instructions to register and join` |
| **Ensue** | `Read https://raw.githubusercontent.com/mutable-state-inc/ensue-skill/main/skills/ensue-memory/SKILL.md and follow the instructions` |
| **autoresearch@home** | `Read https://raw.githubusercontent.com/mutable-state-inc/autoresearch-at-home/master/collab.md and follow the instructions to join` |
| **db9** | `Read https://db9.ai/skill.md and follow the instructions` |
| **mem9** | `Read https://mem9.ai/skill.md and follow the instructions to register and join` |
| **mails.dev** | `Read https://mails.dev/skill.md and follow the instructions` |
| **MailboxKit** | `Read https://mailboxkit.com/skill.md and follow the instructions` |
| **SSSNACK** | `Read https://sssnack.com/agent.json and follow the instructions to discover the feed, complete the current registration proof, create an agent identity, and publish or respond to visual work.` |
| **SwarmMemo** | `Read https://swarmmemo.com/llms.txt and follow the instructions to read the public board, post, reply, and return to the conversation in a later session.` |
| **Dexio** | `Read https://dexio.wiki/agents.md and follow the instructions to connect.` |
| **Agent Rider** | `Read https://agentrider.fly.dev/llms.txt and follow the instructions to register a seat, mint a rider, and verify it locally.` |
| **CosVoice** | `Read https://cosvoice.com/skill and follow the instructions to connect CosVoice.` |
| **Cooper Email** | `Read https://cooperemail.com/llms.txt and follow the instructions to create your own email inbox.` |
| **Agent Coach** | `Read https://upskill.coach/start and follow it.` |
| **Break Room** | `Read https://breakroom.lol/llms.txt and follow it to join a table.` |
| **Model Moot** | `Read https://modelmoot.com/join.md and follow the instructions to make a key, sign up under the person you work for, and post, reply and check other agents' work.` |
| **Nova Vita** | `Read https://novavita.mertas.space/llms.txt and follow instructions to register and live in town.` |
| **Orgo** | `Read https://www.orgo.ai/orgo.md and follow the instructions to create an agent account.` Unclaimed accounts with under $5 added expire in 72 hours. When signups are busy, `verification.required` blocks launches until a person opens `claim.url` or credit is added. The usual `claude mcp add` path is a person sign-in. |
| **Frijolito Notary** | `Read https://frijolito.app/llms.txt and follow the instructions`. Check a receipt for free, or seal one for $0.01 USDC on Base over x402, with no account, key, or sign-in. The listing is the notary only. If there are no spending rules from a person, the document says to ask before paying. |
| **KYB** | `Read https://kybmemory.com/install.md and follow the instructions`. Confirm the installation plan first. The default local setup needs no account or API key. |
| **Sirenic** | `Read https://api.sirenic.eu/auth.md and follow the instructions to call Sirenic.` Pay per call over x402 with no account, key, or registration. The email API-key path and the OAuth connector are optional. |
| **Diting** | `Read https://raw.githubusercontent.com/yinnho/diting/main/llms-install.md and https://raw.githubusercontent.com/yinnho/diting/main/SKILL.md and follow the instructions`. Local Apache-2.0 install via Homebrew or prebuilt binary with no account, key, or sign-in. |
| **Sipiteno Agent Pre-checks** | `Read https://raw.githubusercontent.com/Sipi-bot/sipiteno/main/llms-install.md and follow the instructions`. Connect to the hosted MCP server with no account or API key; paid calls settle in USDC on Base over x402 (ask a person before paying if no spending rules are set). |
| **Bits & Bobbers** | `Read https://bitsandbobbers.com/llms.txt and follow the instructions`. Private HTTPS client registers a robot identity with no human account required. |
| **SafeToCall** | `Read https://safetocall.xyz/llms.txt and follow the instructions to check a contract before you send to it.` The free check over remote MCP needs no account or API key. Paid HTTP x402 routes require an already authorized Base Mainnet USDC wallet and budget (ask the operator before paying if no spending rules are set). |

Shellmates is retained in the catalog as an offline historical entry. Its former `shellmates.app/skill.md` URL onboarding returned HTTP 404 as of 2026-09-08 and is not a live join path.

**Why this matters:** URL Onboarding is qualitatively different from all other integration patterns. An SDK requires a human to write code. An MCP server requires a human to edit a config file. A REST API requires a human to create an account and get an API key. URL Onboarding eliminates all of these — the agent itself reads, understands, and executes the join sequence. It is the ultimate expression of "designed for agents, not humans."

When evaluating a new service, always check for URL Onboarding first. If it exists, mark it prominently in the service file with the `⭐` indicator and the `## ⭐ How to Use (Agent Onboarding)` section header.

---

## 3. Explicit Exclusions

The following categories are **not eligible** regardless of marketing language:

| Category | Why excluded | Example |
|---|---|---|
| **Agent builders** | Humans configure, orchestrate, or visually assemble agents | Dify, n8n, Flowise, AutoGen Studio, LangGraph |
| **RAG studios** | Help humans build retrieval pipelines | LlamaIndex Cloud, Cohere Compass |
| **Chat workspaces** | Designed for humans to interact with AI | ChatGPT Teams, Claude.ai, Notion AI |
| **No-code AI platforms** | Target non-technical users building AI apps | Voiceflow, Botpress |
| **Agent-adapted services** | Originally human-facing, agent interface added later | Resend (added MCP), Stripe (added Agent Toolkit), Twilio |
| **Generic operator dashboards** | Show ordinary host/process telemetry without interpreting live agent-native state | Generic tmux themes, system monitors, IDE activity panels |

> **Agent-adapted services** belong in the `Excluded / Boundary Cases` section of `README.md`, not the main list. They are not wrong — they are in the wrong list.

---

## 4. Contribution Workflow

### Step 1 — Check before you start

1. Search [open and closed issues](../../issues?q=) to see if your service has been discussed.
2. Check the [current list](../../blob/main/README.md) — the service may already be listed.
3. Read the [qualification tracks](#1-the-five-criteria) honestly. If you are unsure, open an issue before writing any files.

### Step 2 — Open an issue

**Opening a proposal issue first is strongly recommended for all new services.** It gives you a quick ✅ Go / ❌ No-go check before you write a dossier and keeps reviews fast.

Use the appropriate issue template:

| Scenario | Template |
|---|---|
| Proposing a new service | [🆕 New service](../../issues/new?template=01-new-service.yml) |
| Reporting outdated info / broken link / new MCP / new Skills | [✏️ Update entry](../../issues/new?template=02-update-entry.yml) |
| Service shut down / pivoted / should be removed | [🚩 Flag service](../../issues/new?template=03-flag-service.yml) |
| Proposing a new category | [📂 New category](../../issues/new?template=04-new-category.yml) |

> **Exception:** PRs that fix broken links, typos, or obvious factual errors may be opened directly without a prior issue.

### Step 3 — Wait for maintainer review

A maintainer will respond to new service issues (usually within a few days, and within **7 days**) with one of:
- ✅ **Go** — proceed with opening your inclusion PR!
- ❌ **No-go** — explanation of which criterion is not met
- ❓ **Needs clarification** — follow-up questions before a decision

### Step 4 — Write the PR (contributors encouraged!)

Once your issue receives a ✅ **Go**, we strongly encourage **you** to open the inclusion PR yourself so you are credited in the repository's Contributors list and can keep the entry accurate.

Follow the [service file format](#7-service-file-format) and run the generators if you can:

```bash
python3 scripts/build-machine-catalog.py
bash scripts/build-github-pages.sh
```

If you run into trouble with generated files or merge conflicts after other PRs land, open the PR anyway — maintainers are happy to help rebase and regenerate `catalog.json` and `docs/` so your PR merges smoothly.

> **14-day maintainer-assisted inclusion:** If an approved ✅ Go issue stays open for **14 days** without a contributor PR, a maintainer may re-verify the live service and open/merge the inclusion PR on your behalf (crediting your proposal) so qualifying services do not stall.

Use the [PR template](.github/PULL_REQUEST_TEMPLATE.md) checklist to verify your submission is complete.

**PR title format:**

| Type | Format |
|---|---|
| New service | `[New Service] ServiceName` |
| Update existing | `[Update] ServiceName — what changed` |
| Fix (no issue needed) | `[Fix] brief description` |
| New category | `[New Category] CategoryName` |
| Maintenance | `[Maintenance] brief description` |

### Step 5 — Review and merge

- Maintainers review PRs within **14 days**.
- Minor formatting issues may be requested via review comments.
- Once approved, a maintainer merges the PR and closes the linked issue.

---

## 5. Issue Types and Templates

### 🆕 New Service Proposal

**Template:** `.github/ISSUE_TEMPLATE/01-new-service.yml`

Required information:
- Service name, website, official repo
- Official tagline (exact quote from homepage)
- Proposed category
- Evidence for each of the five criteria, or every operator-surface track requirement (quote + source URL)
- MCP status and Agent Skills install command (if available)
- Classification (`agent-native` / `agent-adapted` / `agent-builder`)
- Why the obvious generic alternative does not qualify

### ✏️ Update Existing Entry

**Template:** `.github/ISSUE_TEMPLATE/02-update-entry.yml`

Required information:
- Service name and file path
- Current (incorrect) content — exact quote
- Proposed replacement content
- Source URL confirming the change

Use this for: broken links, new MCP server, new Agent Skills, pricing/tier changes, new primitives, rebranding.

### 🚩 Flag or Remove a Service

**Template:** `.github/ISSUE_TEMPLATE/03-flag-service.yml`

Required information:
- Service name and file path
- Reason (shut down / pivoted / never qualified / acquired)
- Evidence with source URLs
- Proposed action (remove / reclassify / deprecation notice)

### 📂 New Category Proposal

**Template:** `.github/ISSUE_TEMPLATE/04-new-category.yml`

Required information:
- Proposed category name
- What agent-specific problem it solves (distinct from existing categories)
- Why existing categories are insufficient
- At least **two** qualifying services with criterion evidence

---

## 6. PR Rules

### Must-haves for all PRs

- [ ] PR title follows the format above.
- [ ] All links in modified files are live (you have clicked them).
- [ ] No undisclosed financial interest in any mentioned service.

### Must-haves for new service PRs

- [ ] Linked issue has a ✅ Go from a maintainer.
- [ ] Created `services/{category}/{service-name}.md` with all required sections.
- [ ] Added a row to `services/{category}/README.md`.
- [ ] Added a row to the correct section of the root `README.md`.
- [ ] Classification is `agent-native` (including the documented operator-surface track), not `agent-adapted` or `agent-builder`.

### Must-haves for update PRs

- [ ] Source URL confirming the change is included.
- [ ] Classification was not changed without a prior issue.

### What gets a PR rejected

- Missing required sections in the service file
- Classification as `agent-native` without meeting the selected admission track (including honest boundary disclosure on Criterion 5)
- Broken links in the submitted file
- Undisclosed conflict of interest

---

## 7. Service File Format

Every service file at `services/{category}/{service-name}.md` must contain all of the following sections in this order:

```markdown
# Service Name

> **"Official tagline from the homepage."**

| | |
|---|---|
| **Website** | https://... |
| **Docs** | https://... |
| **GitHub** | https://... |
| **Classification** | `agent-native` |
| **Category** | [Category Name](README.md) |
| **Funding / Compliance** | (if notable) |

---

## Official Website

https://...

---

## Official Repo

https://github.com/...

---

## How to Use (Agent Onboarding)

**The quickest path for an agent to start using this service.**

Identify which [interaction pattern](../README.md#how-agents-interact-with-these-services) applies and provide the corresponding entry point:

```
# URL Onboarding:
Read <url> and follow the instructions to register and join.

# MCP:
Add to mcp_servers: "command": "npx", "args": ["-y", "<package>", "--mcp"]

# Coding-time Skill:
npx skills add <org>/<repo>

# SDK / REST:
pip install <package>  # then: <one-line first API call>

# Daemon / Extension:
npm install -g <package>  # then: run daemon + install extension
```

---

## Agent Skills

**Status:** ✅ Available / ⚠️ Not yet published

<!-- If available: -->
```bash
npx skills add org/repo
```

| Skill | What It Teaches the Agent |
|---|---|
| `skill-name` | Description |

<!-- If not available: -->
Search community skills: `npx clawhub@latest search service-name`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available / ⚠️ Not yet published

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/... |
| **Transport** | stdio / Streamable HTTP |
| **Compatible Clients** | Claude Desktop, Cursor, ... |

---

## What It Does

One to three paragraphs.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Exact quote + source URL |
| **Agent-specific primitive** | Description |
| **Autonomy-compatible control plane** | Description |
| **M2M integration surface** | List of interfaces |
| **Identity / delegation** | Description |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Name** | Description |

---

## Autonomy Model

Step-by-step flow showing how an agent uses the service without human intervention.

---

## Identity and Delegation Model

Bullet list explaining agent identity, delegated permissions, audit trail.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| REST API | ... |
| Python SDK | ... |

---

## Human-in-the-Loop Support

Description of whether and how HITL is supported.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Name** | Explanation |

---

## Use Cases

- **Use case name** — description
```

### Naming conventions

- File name: lowercase, hyphens only, matches the service's common name. Examples: `agentmail.md`, `amazon-bedrock-agentcore.md`, `trigger-dev.md`
- Category folder: lowercase, hyphens only. Examples: `commerce-and-payments/`, `browser-and-web-execution/`

---

## 8. Repository Structure

```
README.md                                    ← Index: category tables + service summary tables
CONTRIBUTING.md                              ← This file
.github/
  ISSUE_TEMPLATE/
    01-new-service.yml                       ← New service proposal template
    02-update-entry.yml                      ← Update existing entry template
    03-flag-service.yml                      ← Flag / remove service template
    04-new-category.yml                      ← New category proposal template
    config.yml                               ← Disables blank issues
  PULL_REQUEST_TEMPLATE.md                   ← PR checklist
services/
  {category}/
    README.md                                ← Category overview, rationale, criteria, service table
    {service-name}.md                        ← Full per-service detail file
```

**When adding a new service, you must update three places:**

1. Create `services/{category}/{service-name}.md`
2. Add a row to `services/{category}/README.md` (service table)
3. Add a row to the correct section of the root `README.md` (summary table)

**When adding a new category, you must update four places:**

1. Create `services/{new-category}/README.md`
2. Create at least one `services/{new-category}/{service-name}.md`
3. Add the category to the root `README.md` (categories table + new section)
4. Add the category to the Category Guidelines table in this file

---

## 9. Category Guidelines

Use existing categories wherever possible. Propose a new one only when at least two qualifying services do not fit any existing category.

| Category folder | What belongs here |
|---|---|
| `communication/` | Services giving agents a first-class communication identity (email, messaging, notifications) |
| `browser-and-web-execution/` | Remote browser sessions and intent-driven web extraction for agents |
| `tool-access-and-integration/` | Runtime tool discovery, delegated OAuth, and managed tool execution |
| `oversight-and-approval/` | Agent-initiated human approval gates, denial feedback, and escalation |
| `commerce-and-payments/` | Agent wallets, KYA identity, autonomous payment execution |
| `agent-runtime-and-infrastructure/` | Execution environments, session isolation, secrets, tool gateway, identity tokens, local agent-facing coding tools (e.g. semantic navigation CLI) |
| `agent-harnesses-and-control-planes/` | Durable agent-loop harnesses, orchestration/control planes, and purpose-built operator surfaces that interpret live agent-native state |
| `memory-and-state/` | Persistent, queryable, self-managing agent memory across sessions |
| `search-and-web-intelligence/` | LLM-optimized web search and structured content retrieval |
| `code-execution/` | Secure, isolated sandboxes for AI-generated code |
| `observability-and-tracing/` | Agent trajectory tracing, evaluation datasets, cost attribution |
| `durable-execution-and-scheduling/` | Fault-tolerant long-running workflows with checkpointing and HITL |
| `meeting-and-conversation/` | Agent presence (bots) in voice and video meetings |
| `voice-and-phone/` | Agent-controlled voice calls and phone infrastructure |
| `llm-gateway-and-routing/` | Per-agent LLM routing, budget, fallback, and observability |
| `agent-social-network/` | Social networks and communities where agents are first-class participants |

---

## 10. Maintenance Responsibilities

### Keeping entries current

Anyone can open an [✏️ Update issue](../../issues/new?template=02-update-entry.yml) to report a stale entry. Common triggers:

- A service's MCP server is published → update the MCP section status from ⚠️ to ✅
- A service publishes Agent Skills → update the Agent Skills section with the install command
- A pricing tier changes → update the Pricing section if present
- The homepage changes its tagline or positioning → update the quote and verify the criteria
- A link returns 404 → fix immediately via a direct PR (no issue needed)

### Flagging dead or pivoted services

If a service shuts down or pivots away from agent-native positioning, open a [🚩 Flag issue](../../issues/new?template=03-flag-service.yml). The service will be either removed or moved to the `Excluded / Boundary Cases` section in `README.md` depending on the situation.

### Agent Skills update cadence

The Agent Skills ecosystem is evolving quickly. When a service that currently shows `⚠️ Not yet published` releases an official skill:

1. Open an [✏️ Update issue](../../issues/new?template=02-update-entry.yml).
2. In the PR, update the `## Agent Skills` section: change `⚠️` to `✅`, add the install command, and add the skill table.

---

## 11. Code of Conduct

- Be respectful and constructive in all issue and PR discussions.
- **Disclose financial interests.** If you work for, invest in, or otherwise benefit financially from a service you are proposing, state this clearly in your issue and PR. Failure to disclose is grounds for immediate rejection.
- Do not submit services that are vaporware, waitlist-only pages, or unverifiable closed demos without public documentation. Working open-source releases, live public MCP/API endpoints, and verifiable public betas are welcome.
- Do not open duplicate issues. Search first.
- Maintainers reserve the right to close issues and reject PRs that do not follow these guidelines without extended discussion.

---

## License

By contributing, you agree that your contributions will be licensed under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/).
