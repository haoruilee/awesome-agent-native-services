# Memroot

> **"One engineering memory for Claude Code, Codex, Grok and Antigravity CLI that belongs to you, your project and your team. Agents check it before they work, save lessons as they go, and get back only what matters for the task."**

| | |
|---|---|
| **Website** | https://memroot.dev |
| **Docs** | https://memroot.dev/docs |
| **GitHub** | https://github.com/memroot/plugins (public plugin marketplace; the hosted service is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Hosted service proprietary, not open source. The CLI is the npm package [`memroot`](https://www.npmjs.com/package/memroot) |
| **Publisher** | Memroot (maker disclosure in issue #395) |
| **Latest-month signal** | Checked 2026-12-02: [homepage](https://memroot.dev), [llms.txt](https://memroot.dev/llms.txt), [llms-full.txt](https://memroot.dev/llms-full.txt), [docs](https://memroot.dev/docs), [privacy](https://memroot.dev/privacy) and [pricing](https://memroot.dev/pricing) returned HTTP 200. An unauthenticated MCP `initialize` POST to https://api.memroot.dev/mcp returned 401 with `WWW-Authenticate: Bearer realm="OAuth", resource_metadata="https://api.memroot.dev/.well-known/oauth-protected-resource/mcp"`. npm `memroot` latest 0.25.2. Official MCP Registry entry `io.github.memroot/memroot` lists the same remote |
| **Verified at** | 2026-12-02 |

---

## Official Website

https://memroot.dev

Homepage heading: "Your coding agents should remember." `llms.txt` describes it as "One engineering memory for Claude Code, Codex, Grok and Antigravity CLI that belongs to you, your project and your team."

---

## Official Repo

https://github.com/memroot/plugins

This public repository is the plugin marketplace for the coding-agent plugins (the same files the npm package `memroot` installs).

The hosted service itself is proprietary and its source is not public.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one page and runs the setup command, but a person signs in to Memroot in the browser once before the agent can use it.**

**One-sentence instruction:**

```
Read https://memroot.dev/llms.txt and follow its "Connecting a coding agent" steps to set up Memroot.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

People still have to do these things:
- Sign in or register in the browser when setup opens it (OAuth 2.1, no API keys). Codex signs in during setup. In Claude Code, authorize Memroot with `/mcp`; in Grok, with `/mcps`; in Antigravity CLI, run `npx memroot@latest agy login` and restart it.
- Setup needs Node.js 22 or later on macOS or Linux.

After that, the agent checks and saves memories on its own. Setup installs the plugin with its hooks and registers the MCP server for each agent chosen.

CLI (installs the plugin and registers the MCP server; `--agent claude|codex|grok|agy` picks agents, `--yes` accepts the shown defaults without prompts):

```bash
npx memroot@latest setup
```

Remote MCP only, without the plugin's hooks (OAuth sign-in on first use):

```bash
claude mcp add --transport http memroot https://api.memroot.dev/mcp
```

Claude apps (web, Desktop, mobile, Cowork) and ChatGPT can add the same server as a connector, without hooks: [Claude guide](https://memroot.dev/docs/claude), [ChatGPT guide](https://memroot.dev/docs/chatgpt).

---

## Agent Skills

**Status:** ⚠️ Not yet published as a standalone `npx skills add` package. The plugin installed by `npx memroot setup` bundles its own skills.

Search community skills: `npx clawhub@latest search memroot`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available — the primary interface, auth required

| Detail | Value |
|---|---|
| **Endpoint** | `https://api.memroot.dev/mcp` (remote) |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 in the browser with PKCE and Dynamic Client Registration (`https://api.memroot.dev/oauth/register`); scopes `memory.read` and `memory.write`; no API keys |
| **Registry** | Official MCP Registry: `io.github.memroot/memroot` |
| **Tools** | 9: `memory_retrieve`, `memory_create`, `memory_archive`, `memory_restore`, `memory_feedback`, `projects_list`, `projects_create`, `memory_request_schema`, `connection_status` |
| **Compatible Clients** | Claude Code, Codex, Grok and Antigravity CLI (plugin with hooks via `npx memroot setup`); Claude apps and ChatGPT as a connector without hooks |

---

## What It Does

Memroot is a hosted engineering memory for coding agents. Agents check it before they work and save durable lessons as they go: decisions, root causes, fixes, conventions and failed approaches, each stored as a typed memory with evidence, provenance and Git context. It stores lessons, not session transcripts.

For each task, context-aware ranking reads the task, the files in play and the Git state, and returns a small memory pack of only what matters, or nothing when nothing fits. In the background, memories that state the same fact are merged (a merge can be undone), and newer lessons replace the ones they correct. Agents can archive a wrong or outdated memory; it stops being used but is not deleted and can be restored.

The memory belongs to a person, a project or a team rather than to one agent, so every connected agent and teammate shares it. In Claude Code, Codex and Grok, optional session capture redacts the session on the user's machine and uploads only typed lessons, never the transcript. There is a Free plan and paid plans; teams are free.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "One engineering memory for Claude Code, Codex, Grok and Antigravity CLI that belongs to you, your project and your team. Agents check it before they work, save lessons as they go, and get back only what matters for the task." — [llms.txt](https://memroot.dev/llms.txt). Homepage heading: "Your coding agents should remember." — [memroot.dev](https://memroot.dev). People use the console only to review, share, archive or restore what agents saved |
| **Agent-specific primitive** | A memory pack (`memory_retrieve`) sized for an agent's context: the agent sends a short task query plus its working context (files in play, Git state) and gets back a small ranked set of typed memories, or none. Typed engineering lessons (`memory_create`) with assertions, evidence, provenance and Git applicability, written by the agent while it works. Agent archive and restore, and retrieval feedback (`memory_feedback`) that changes ranking, never the memory itself |
| **Autonomy-compatible control plane** | "A coding agent connected to your account saves durable engineering lessons, such as decisions, fixes and conventions, on its own initiative while it works, without asking you each time." — [privacy](https://memroot.dev/privacy). Constraints: per-tenant plan limits on writes and retrievals ([pricing](https://memroot.dev/pricing)), per-project read or read-and-save access for each team member, the connection's OAuth scopes, archive instead of hard delete, and revocable connections |
| **M2M integration surface** | Remote MCP server (Streamable HTTP, OAuth 2.1), the `memroot` CLI, and plugin lifecycle hooks for Claude Code, Codex, Grok and Antigravity CLI. The web console is secondary and not needed in the agent's loop |
| **Identity / delegation** | Each coding agent connects with its own browser OAuth authorization (scopes `memory.read` / `memory.write`, [protected-resource metadata](https://api.memroot.dev/.well-known/oauth-protected-resource)), and each connection can be reviewed and revoked in the console. The agent "works with that person's access" — [FAQ](https://memroot.dev/faq). Saves an agent makes on its own are labeled "Agent save", separately from saves the user asked for and from session-captured lessons ([privacy](https://memroot.dev/privacy)); every memory shows who saved it |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Memory pack** | `memory_retrieve`: a small, ranked set of typed memories for the task at hand, or none when nothing fits |
| **Typed engineering lesson** | `memory_create`: a decision, root cause, fix, convention or failed approach with assertions, evidence, provenance and Git applicability |
| **Agent archive / restore** | `memory_archive` takes a wrong or outdated memory out of use without deleting it; `memory_restore` undoes a recent archive; the user can restore any archived memory in the console |
| **Retrieval feedback** | `memory_feedback`: the agent reports whether a retrieved memory helped, was verified or is less important; this changes ranking, never the memory |
| **Agent hooks** | Plugin lifecycle hooks remind the agent to check Memroot before a task and to save lessons as it works |
| **Session capture** | Optional, in Claude Code, Codex and Grok: the session is redacted locally and turned into typed lessons; the transcript is never uploaded. Not available in Antigravity CLI |

---

## Autonomy Model

1. The agent reads https://memroot.dev/llms.txt and runs `npx memroot@latest setup`, which installs the plugin and registers the MCP server.
2. A person signs in or registers in the browser once and authorizes the connection.
3. Before a task, the agent calls `memory_retrieve` with a short query and its working context and gets a small memory pack.
4. While it works, the agent saves durable lessons with `memory_create`, on its own initiative; these are labeled "Agent save".
5. When a memory turns out wrong or outdated, the agent archives it, and it reports with `memory_feedback` whether retrieved memories helped.
6. All of this runs within the plan's limits and the connection's scopes, with no per-action confirmation.

---

## Identity and Delegation Model

- Every coding-agent connection has its own OAuth authorization, listed in the console, where it can be revoked on its own; a revoked connection can no longer be used.
- An agent acts with the connecting person's access only, in the personal or team workspace chosen when it connects.
- Team members get read or read-and-save access per project.
- Saves are attributed: "Agent save", saves the user asked for, and session-captured lessons are labeled separately, and every memory shows who saved it.
- Every memory carries evidence and provenance.
- Boundary: Memroot takes no actions outside its own memory store. Agents can archive but not hard-delete a memory.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL onboarding | https://memroot.dev/llms.txt (⚠️ a person signs in in the browser once) |
| MCP | `https://api.memroot.dev/mcp` (Streamable HTTP, OAuth 2.1 with Dynamic Client Registration) |
| CLI | `memroot` (npm), `npx memroot@latest setup`; also `doctor`, `status`, `project` and `capture` commands |
| Plugin hooks | Claude Code, Codex, Grok and Antigravity CLI lifecycle hooks, installed by setup |
| Docs for agents | https://memroot.dev/llms.txt and https://memroot.dev/llms-full.txt |

---

## Human-in-the-Loop Support

A person signs in once and authorizes each agent connection. After that there is no per-action approval: agents check and save on their own. People review, share, archive and restore memories in the console, manage team access per project, revoke connections, and can turn session capture off (`memroot capture off`).

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Team wiki or notes app (Notion, Confluence)** | Written and read by people; returns whole pages rather than a ranked pack for the task at hand; has no agent-connection identity or "Agent save" attribution, and does not archive or rank its own content from agent feedback |
| **Static instruction file (CLAUDE.md, AGENTS.md)** | Loaded in full every session, belongs to one repository and one agent's conventions, and is not written by agents with evidence |

---

## Use Cases

- **Carry lessons across coding agents** — a fix found in Claude Code is retrieved later in Codex or Grok on the same project.
- **Share a project's memory with a team** — teammates' agents read and save the same memory, with read or read-and-save access per project.
- **Avoid repeating failed approaches** — agents save what did not work, with evidence, and get it back when a similar task comes up.
- **Keep memory accurate** — agents archive outdated memories and report which retrieved memories helped.
