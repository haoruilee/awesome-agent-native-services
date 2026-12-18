# thelastapi

> **"One API for everything your business runs on."**

| | |
|---|---|
| **Website** | https://thelastapi.dev |
| **Docs** | https://thelastapi.dev/docs/agents |
| **GitHub** | No public source repository (hosted product is closed source). The CLI is published on npm as [`@vibiz/cli`](https://www.npmjs.com/package/@vibiz/cli) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | Hosted service closed source. No license is declared in the `@vibiz/cli` npm metadata |
| **Publisher** | Vibiz (maker disclosure in issue #353) |
| **Latest-month signal** | Checked 2026-11-30: [homepage](https://thelastapi.dev), [agents docs](https://thelastapi.dev/docs/agents), [keys docs](https://thelastapi.dev/docs/keys), [get-started.md](https://thelastapi.dev/get-started.md), [llms.txt](https://thelastapi.dev/llms.txt) and [llms-full.txt](https://thelastapi.dev/llms-full.txt) returned HTTP 200; `/v1/health` returned `{"ok":true}`. An unauthenticated MCP `initialize` POST to https://thelastapi.dev/mcp returned 401 with `WWW-Authenticate: Bearer resource_metadata="https://thelastapi.dev/.well-known/oauth-protected-resource/mcp"`. npm `@vibiz/cli` latest 0.3.86 |
| **Verified at** | 2026-11-30 |

---

## Official Website

https://thelastapi.dev

Page title: "thelastapi: one API for everything your business runs on". `llms.txt` describes it as "One API for what a new business needs online: hosting, a Postgres database, sign-in, email, AI, payments (thelastapi is the merchant) and US company formation, with usage, limits and keys in one place. Built for builders and their AI agents." The agents docs open with "thelastapi is built to be driven by agents."

---

## Official Repo

No public source repository is published. The hosted service is closed source.

The CLI and local MCP server are one npm package, [`@vibiz/cli`](https://www.npmjs.com/package/@vibiz/cli) (command `vibiz`, Node 20+). Its npm metadata points to `Vibiz-ai/vibiz-stack`, which is not publicly reachable, so this listing does not link a source repository.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one playbook and runs the setup, but a person still completes OAuth in the browser before the agent can operate.**

**One-sentence instruction:**

```
Read https://thelastapi.dev/get-started.md and follow the instructions to set up thelastapi.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

People still have to do these things:
- Sign in and click **Authorize** in the browser, either from the link and code printed by `npx @vibiz/cli login`, or from the OAuth page an MCP client opens on first use. On that page the person picks **Full access** (pre-selected) or **Limited** for the agent's key.
- Some emails can't open a new account yet: sign-in then answers `reason: signup_closed` with a `waitlist_url`. The playbook tells the agent to stop and give the person that link rather than retry.

After that, the agent works on its own with its own key. The playbook installs the CLI, adds the skills and connects the MCP server once per machine.

CLI:

```bash
npx @vibiz/cli login
```

Remote MCP (OAuth sign-in on first tool call):

```bash
claude mcp add --transport http vibiz https://thelastapi.dev/mcp
```

---

## Agent Skills

**Status:** ✅ Available

Installed by the CLI, for the agent it runs in (Claude Code, Codex or Cursor; `--agent claude|codex|cursor` to choose). Catalog: https://thelastapi.dev/skills

```bash
vibiz skills add --global
```

| Skill | What It Teaches the Agent |
|---|---|
| `vibiz-deploy` | Deploy a project to `<slug>.vibiz.app` |
| `vibiz-database` | The project's Postgres database and development branch |
| `vibiz-auth` | Sign-in for the project's users |
| `vibiz-email` | App email and inboxes |
| `vibiz-payments` | One-time payments and subscriptions |
| `vibiz-ai` | The OpenAI-compatible AI gateway |
| `vibiz-design` | Design step before writing UI |

Further skills on the catalog page cover analytics, broadcasts, company formation, connectors, files, phone, social, web data and using one service on its own.

---

## MCP

**Status:** ✅ Available — auth required

| Detail | Value |
|---|---|
| **Endpoint** | `https://thelastapi.dev/mcp` (remote) · `npx -y @vibiz/cli mcp` (local stdio) |
| **Transport** | Streamable HTTP (remote), stdio (local). Clients that support only stdio can use `mcp-remote` |
| **Auth** | Remote: OAuth 2.1 with PKCE and dynamic client registration; each connection gets its own key named after the client. Local: the CLI's saved login or `VIBIZ_API_KEY`. Headless clients can send a key as a Bearer header |
| **Directory variant** | `https://thelastapi.dev/mcp/directory`, a smaller tool set without money moves or media generation |
| **Compatible clients** | Docs name Claude (custom connector), ChatGPT (developer mode), Claude Code, Codex, Cursor, VS Code with Copilot, Windsurf, Gemini CLI and OpenCode |

---

## What It Does

thelastapi puts what a new online business needs behind one account and one API: hosting at `<slug>.vibiz.app` (with domains), a Postgres database per project, sign-in, email, an OpenAI-compatible AI gateway, files, feature flags, payments with thelastapi as the merchant, social accounts and US company formation. Usage, limits and keys are managed in one place.

An agent drives it through the remote or local MCP server, the `vibiz` CLI, the HTTP API at `https://thelastapi.dev/v1`, or installable skills. In a chat app without a terminal, the agent can create a project and deploy the site's files directly with `vibiz_deploy`.

Billing is prepaid credits per account. Prices are listed at https://thelastapi.dev/pricing.md.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "thelastapi is built to be driven by agents." — [docs/agents](https://thelastapi.dev/docs/agents). "Built for builders and their AI agents." — [llms.txt](https://thelastapi.dev/llms.txt) |
| **Agent-specific primitive** | Agent keys with two access levels. A Limited key builds and deploys but never reads a production secret or moves live money; when it hits something only the owner may do it gets `403 owner_only` with `details.next_step` (a link for the person to do it, or to give that key full access). Agents work in a development environment and database branch with none of production's data — [docs/keys](https://thelastapi.dev/docs/keys) |
| **Autonomy-compatible control plane** | After sign-in the agent creates projects, deploys, uses the database, sign-in and AI with no per-action clicks, bounded by a daily spend cap per account ($5 per UTC day by default, raised only by an owner), per-project AI budgets and build caps. Agents send no marketing email unless the owner sets `agent_email_limit_per_month` — [docs/usage](https://thelastapi.dev/docs/usage), [docs/billing](https://thelastapi.dev/docs/billing) |
| **M2M integration surface** | Remote MCP (Streamable HTTP, OAuth), local stdio MCP, `vibiz` CLI, HTTP API, `@vibiz/app` and `@vibiz/sdk`, `llms.txt` / `llms-full.txt`, Agent Skills. The console is secondary |
| **Identity / delegation** | Each agent sign-in mints its own key, named after the client ("Claude Code", or `cli · <computer name>` for the CLI), with Full or Limited access chosen by the person. The owner changes or revokes each key on the Keys page; revoking disconnects that client |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Agent key** | A key per agent sign-in, named after the client, Full or Limited |
| **`owner_only` handoff** | `403 owner_only` with `details.next_step` and a console link when a Limited key reaches live money, filings or production secrets |
| **Development environment** | A separate environment and empty database branch with the same tables and none of production's rows |
| **`vibiz_deploy`** | Publish a site from files or a folder to `<slug>.vibiz.app`, with previews, promote and rollback |
| **`vibiz_request_secret`** | A console link where the person pastes a secret, so it never passes through the chat |
| **Daily spend cap** | Account-wide cap on AI and actions; past it `429 rate_limited` with `details.reason: "daily_spend"` and a `raise_url` |

---

## Autonomy Model

1. The agent reads https://thelastapi.dev/get-started.md and installs the CLI, the skills and the MCP connection.
2. A person signs in and clicks **Authorize** once, choosing Full access or Limited for the agent's key.
3. The agent creates a project (`npx @vibiz/cli init`), works in the development environment (`npx @vibiz/cli dev`) and deploys (`npx @vibiz/cli deploy`).
4. It uses the database, sign-in, email and AI on its own, within the daily spend cap and project budgets.
5. When it reaches an owner-only action it passes `details.next_step` to the person and continues once that is done.

---

## Identity and Delegation Model

- Every agent sign-in (CLI or MCP client) gets its own key, listed on the console's API keys page.
- The person chooses Full access or Limited on the Authorize page; the owner can switch any key between them later.
- Limited keys cannot read production secrets, move live money or file company documents; those answer `403 owner_only`.
- Revoking a key disconnects that client.
- Team members are invited per business with Read, Full or Admin access.
- Limitation: the docs describe usage records and per-call `run_id`s, but no separate per-key audit log of every action.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL onboarding | https://thelastapi.dev/get-started.md (⚠️ person completes OAuth) |
| MCP | `https://thelastapi.dev/mcp` (Streamable HTTP, OAuth) · `npx -y @vibiz/cli mcp` (stdio) |
| REST | `https://thelastapi.dev/v1` — [API reference](https://thelastapi.dev/docs/api) |
| CLI | `vibiz` (npm `@vibiz/cli`) — [CLI reference](https://thelastapi.dev/docs/cli) |
| SDKs | `@vibiz/app` for apps, `@vibiz/sdk` for scripts and servers |
| Docs for agents | https://thelastapi.dev/llms.txt and https://thelastapi.dev/llms-full.txt (append `.md` to any docs page) |

---

## Human-in-the-Loop Support

A person authorizes each agent's sign-in and chooses its access level. Live payments, refunds, withdrawals, payment settings, domain moves, production secrets and company filings stay with the owner: a Limited key gets `403 owner_only` with a console link to pass on. Secrets are pasted by the person through `vibiz_request_secret` links, never the chat. Raising the daily spend cap, auto-recharge and card changes are owner actions. Owners get an email when a cap reaches 80 % and when it is hit.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Separate hosting, database, auth and payments providers** | Each is built for a human developer with its own dashboard and account keys; there is no agent-scoped key that is refused production secrets and live money, and no shared spend cap across the services |
| **A developer's own owner credentials** | Handing an agent the owner's keys gives it every power, with no `owner_only` handoff and no per-agent key to revoke |

---

## Use Cases

- **Build and launch a site from a coding agent** — log in once, then `init`, `dev` and `deploy` to `<slug>.vibiz.app`.
- **Build from a chat app** — add the remote MCP as a connector and deploy files with `vibiz_deploy`.
- **Let an agent run the app without owner powers** — a Limited key handles deploys, database and AI and hands owner-only actions back to the person.
- **Use one service from an app hosted elsewhere** — sign-in, database, payments, email or AI over the same API.
