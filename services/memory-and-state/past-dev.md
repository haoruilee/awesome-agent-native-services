# past.dev

> **"Long-term, multiplayer memory for agents."**

| | |
|---|---|
| **Website** | https://past.dev |
| **Docs** | https://past.dev/docs/memory-api/overview |
| **GitHub** | https://github.com/pastdotdev/mcp (MCP manifest, MIT; the hosted service is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Hosted service proprietary, not open source. The MCP manifest, the coding-agent plugins and the benchmark harnesses are public on [github.com/pastdotdev](https://github.com/pastdotdev) |
| **Publisher** | Past Corp (maker disclosure in issue #430) |
| **Funding / Compliance** | SOC 2 Type II, ISO 27001 and ISO 27701 listed on the [security page](https://past.dev/security) |
| **Latest-month signal** | Checked 2026-12-10: [homepage](https://past.dev), [SKILL.md](https://past.dev/SKILL.md), [llms.txt](https://past.dev/llms.txt), [Memory API docs](https://past.dev/docs/memory-api/overview), [MCP docs](https://past.dev/docs/mcp/overview) and [pricing](https://past.dev/pricing) returned HTTP 200. Maintainer check in issue #430: the docs MCP at https://past.dev/mcp answered `initialize` with 200 (`past-docs` 1.0.0), and the account MCP at https://app.past.dev/mcp returns 401 until OAuth |
| **Verified at** | 2026-12-10 |

---

## Official Website

https://past.dev

Homepage headline: "Long-term, multiplayer memory for agents." The MCP repository README describes it as "past.dev is memory for AI agents."

---

## Official Repo

https://github.com/pastdotdev/mcp

This public repository holds the MCP server manifest (MIT). The organization also publishes coding-agent plugins (for example [claude-code-plugin](https://github.com/pastdotdev/claude-code-plugin)) and benchmark harnesses ([benchmarks](https://github.com/pastdotdev/benchmarks), [dolphinbench-results](https://github.com/pastdotdev/dolphinbench-results)).

The hosted memory engine itself is proprietary and its source is not public.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one page and creates an unclaimed project on its own, but it shows a setup checklist and waits for the person's yes, and a lasting project still needs the person to sign in and claim it.**

**One-sentence instruction:**

```
Read https://past.dev/SKILL.md and follow the instructions.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

What the agent does on its own: it checks for an existing past.dev setup, reads enough of the code to see what should get memory, runs `npx -y past-dev@latest init` (or `npx -y past-dev@latest init --for coding-agent --identity <me>` for coding sessions), which creates an unclaimed project and writes its key to a local file (`.env`, `.env.local` or `~/.past/config.json`) rather than into the chat, adds memory to the app, agent or coding sessions, and tests recall with 5 to 10 records.

People still have to do these things:
- Approve the setup checklist the agent shows before it starts.
- Sign in or sign up on past.dev and claim the project. An unclaimed project and its data are deleted 7 days after creation.
- In some coding agents, type the plugin install command and approve hook trust (Codex).

Remote MCP (OAuth) for an existing account:

```
https://app.past.dev/mcp
```

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package. The quickstart skill `past_dev_quickstart` is served at https://past.dev/SKILL.md for URL onboarding.

Search community skills: `npx clawhub@latest search past.dev`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available — remote, auth required (docs server open)

| Detail | Value |
|---|---|
| **Endpoints** | `https://app.past.dev/mcp` (account server, for console members); `https://api.past.dev/mcp/<handle>` (end-user server, one per project; end users sign in through the customer's identity provider); `https://past.dev/mcp` (read-only docs server, no auth) |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth (account server as a console member; end-user server through the customer's identity provider) |
| **Manifest** | https://github.com/pastdotdev/mcp (MIT) |
| **Registry** | Official MCP Registry: `dev.past/past` |
| **Tools** | Account server includes `recall_memory`, `ingest_memory`, `delete_memory`, `get_memory_deletion` and `get_ingestion`, plus project, key, member, access, plan, usage and request-log tools, filtered by platform role |
| **Compatible Clients** | Claude desktop, Claude web and Claude Code (also listed in Claude's connector directory), Cursor, VS Code with GitHub Copilot, Windsurf, Zed |

---

## What It Does

past.dev is a hosted memory API for agents that tracks how facts change over time. Agents and apps send timestamped text — conversations, email, meetings, support records, CRM notes, documents — with each item's source ID and occurrence time. Previous values are kept rather than overwritten, so recall returns what is true now, what it replaced, and the source for each.

A recall names a reader (an identity) and a question, and returns ranked documents with dates and the exact source excerpts behind each one, as evidence for a model to cite or to abstain when it is insufficient. Audiences decide which identities can read each data point, so one memory can serve several teams or end users. A project is the isolation boundary.

Access is through a REST API (OpenAPI at `/openapi.json`) and remote MCP servers over OAuth, including a per-project server whose end users sign in through the customer's own identity provider. Pay-as-you-go starts at $0/month with a one-time grant of starting credits; paid plans start at $99/month.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Long-term, multiplayer memory for agents." — [homepage](https://past.dev). "past.dev is memory for AI agents." — [MCP repository README](https://github.com/pastdotdev/mcp) |
| **Agent-specific primitive** | Identity-scoped recall over facts that keep their history: `POST /api/v1/recall` returns ranked documents for one identity, each with dates and the source excerpts behind it, and previous values are kept rather than overwritten. The output is evidence for a model to cite, or to abstain when it is insufficient, scoped to the identity the agent is acting for — not a search page or a document store for people ([Memory API docs](https://past.dev/docs/memory-api/overview)) |
| **Autonomy-compatible control plane** | After one project key, or one OAuth sign-in on the MCP server, an agent ingests and recalls with no per-action confirmation. An agent can start with no account by following [SKILL.md](https://past.dev/SKILL.md). Constraints: a project is the isolation boundary and a project key selects one project; audiences limit what each reader can recall; projects and keys are managed only with a separate management key; usage is metered in credits; unclaimed projects are deleted after 7 days |
| **M2M integration surface** | REST API (ingest, batch ingest up to 1,000 items, recall, delete by source ID, inbound webhooks; OpenAPI at `/openapi.json`), remote MCP over Streamable HTTP with OAuth, the `past-dev` CLI (`npx -y past-dev@latest init`), and coding-agent plugins. The web console is secondary and not needed in the agent's loop |
| **Identity / delegation** | Every data point keeps its source ID and occurrence time. Recall runs for one identity, and audiences decide which identities may read each data point. On the per-project end-user MCP server, end users sign in at the customer's identity provider, so an agent acting for a user sees only what that user may see. Project keys reach one project; the management key is separate ([MCP docs](https://past.dev/docs/mcp/overview)) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Timestamped ingest** | `POST /api/v1/ingest` and `POST /api/v1/ingest/batch` (up to 1,000 items) store text with its source ID and occurrence time; `GET /api/v1/ingest/{ingestionId}` checks completion and `DELETE` withdraws an ingestion |
| **Identity-scoped recall** | `POST /api/v1/recall` names a reader and a question and returns ranked documents with dates and the exact source excerpts behind each one |
| **Superseded values** | Previous values of a fact are kept: recall returns the current value, what it replaced, and the source for each |
| **Audiences and identities** | Audiences (`/api/v1/audiences`) decide which identities (`/api/v1/identities`, with traits) can read each data point |
| **Deletion by source** | `DELETE /api/v1/data-points/{sourceId}` and `POST /api/v1/data-points/delete` remove data by the caller's own source IDs |
| **Unclaimed project** | `npx -y past-dev@latest init` creates a project an agent can use before any human account exists; a person claims it within 7 days or it is deleted |

---

## Autonomy Model

1. The agent reads https://past.dev/SKILL.md, checks for an existing setup and shows the person a setup checklist; it waits for a yes.
2. The agent runs `npx -y past-dev@latest init`, which creates an unclaimed project and writes the key to a local file, not into the chat.
3. The agent adds memory to the app, agent or coding sessions and ingests timestamped records with their source IDs.
4. Before answering or acting, the agent calls recall for the identity it acts for and gets ranked, dated evidence, including what a fact replaced.
5. The person signs in and claims the project within 7 days to keep it.
6. From then on, ingest and recall run with no per-action confirmation, within the project's audiences and credit limits.

---

## Identity and Delegation Model

- Every data point keeps its source ID and occurrence time, so each recalled fact carries where and when it came from.
- Recall runs for one identity, and audiences decide which identities may read each data point.
- On the per-project end-user MCP server, end users sign in at the customer's identity provider and never hold a past.dev account, so an agent acting for a user sees only what that user may see.
- Project keys reach one project; the management key (projects, keys, members) is separate. Console members sign in to the account MCP server with OAuth.
- When an agent sets up past.dev from SKILL.md, it never signs in for the user: the human claims the project.
- Boundary: past.dev takes no actions outside its own memory store.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL onboarding | https://past.dev/SKILL.md (⚠️ the person approves a checklist and claims the project by signing in) |
| REST API | `POST /api/v1/ingest`, `POST /api/v1/ingest/batch`, `POST /api/v1/recall`, deletion by source ID, inbound webhooks; OpenAPI at https://past.dev/openapi.json |
| MCP | `https://app.past.dev/mcp` (account, OAuth), `https://api.past.dev/mcp/<handle>` (end users, customer identity provider), `https://past.dev/mcp` (docs, no auth) |
| CLI | `npx -y past-dev@latest init` |
| Coding-agent plugins | Claude Code (`/plugin marketplace add pastdotdev/claude-code-plugin`), plus Codex, Cursor, GitHub Copilot, JetBrains and Devin plugins on [github.com/pastdotdev](https://github.com/pastdotdev) |
| Docs for agents | https://past.dev/llms.txt and https://past.dev/SKILL.md |

---

## Human-in-the-Loop Support

A person approves the setup checklist and claims the project by signing in. After that there is no per-action approval: agents ingest and recall on their own. People manage projects, keys, members, audiences and plans in the console or through the account MCP server, and can delete data by source ID.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Vector database behind RAG** | Returns the most similar chunks, with no notion of which value is current or what it replaced, no per-reader scoping unless you build it, and no dated source evidence |
| **An application's own chat history** | One product's transcript, not a store other agents can read under their own identity |

---

## Use Cases

- **Company-wide agent memory** — one memory over email, meetings, chat and support history, where each team's agents see only what their audience allows.
- **Answers that follow changing facts** — an agent answers with the current value of a fact, what it replaced and when, with the source excerpt.
- **Per-user memory in a customer's product** — end users sign in through the customer's identity provider and their agents recall only what they may see.
- **Coding sessions that remember** — coding-agent plugins save sessions to past.dev and brief each new session with recalled context.
