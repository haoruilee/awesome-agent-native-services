# ParallelPreview

> **"A row of versions to use."**

| | |
|---|---|
| **Website** | https://parallelpreview.com/en/ |
| **Docs** | https://parallelpreview.com/en/docs/quickstart/ |
| **GitHub** | https://github.com/parallel-sandbox/parallelsandbox-mcp |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |

---

## Official Website

https://parallelpreview.com/en/

---

## Official Repo

The hosted service is closed source. The MCP stdio adapter and the Agent Skill are public: https://github.com/parallel-sandbox/parallelsandbox-mcp (MIT).

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one document and connects itself, but a person completes the OAuth sign-in in the browser once.**

**One-sentence instruction:**

```
Read https://parallelpreview.com/skill/SKILL.md and follow the instructions to install the ParallelPreview skill and complete the connection.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

People still have to do one thing:
- Complete the OAuth sign-in in the browser when the MCP client connects (OAuth 2.1 with PKCE and dynamic client registration). No API key is needed.

The stdio adapter, which also sends the local project to the agent's environment and brings files back, needs Node 20+ and `npx`:

```
claude mcp add parallelpreview -- npx -y parallelpreview-mcp
```

Remote MCP (Streamable HTTP, OAuth), without local file transfers:

```
claude mcp add --transport http parallelpreview https://mcp.parallelpreview.com/mcp
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add parallel-sandbox/parallelsandbox-mcp
```

| Skill | What It Teaches the Agent |
|---|---|
| `parallelpreview` | How a piece of work goes: show a screen draft to circle before building (`sandbox_draft`), build and check the work in its own environment, hand the person a version to use with `sandbox_review`, take their spoken and circled feedback as the next instruction, ask for a takeover for logins or payments, and wrap up with `sandbox_stop` |

The same guide is served as plain markdown at https://parallelpreview.com/skill/SKILL.md.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/parallel-sandbox/parallelsandbox-mcp (stdio adapter); hosted endpoint `https://mcp.parallelpreview.com/mcp` |
| **Registry** | Official MCP Registry: `com.parallelpreview/parallelpreview` |
| **Transport** | Streamable HTTP; stdio through `npx -y parallelpreview-mcp` |
| **Auth** | OAuth 2.1 (PKCE, dynamic client registration); API keys optional for clients without OAuth |
| **Compatible Clients** | Claude Code, Codex, ChatGPT, Cursor, Gemini CLI, any MCP client |

---

## What It Does

ParallelPreview puts the versions your AI hands over in one row on the web, nothing to install: open one, use it like a real user, talk and circle what's wrong, and the AI makes the next one. That's how you iterate fast on your user experience. Versions from tasks your AI runs at once all land there, and you can pass one waiting for you to someone else to try.

The agent drives the whole loop through MCP tools. It starts an environment for one piece of work with a goal (`sandbox_start`), builds and checks the version there, and hands it over with `sandbox_review`. The person opens it from their row on a phone or computer (a web page, or a phone or desktop app on the environment's screen), says what is off and circles it; the recording, circled screenshots and transcript come back to the same agent conversation as its next instruction, and the agent hands over the next version. Before building a new screen, the agent can show a screen draft for the person to circle (`sandbox_draft`). Several agent conversations can each run their own piece of work at once without sharing or queuing; work with a screen comes back as versions, work without one is checked and wrapped up. A version waiting for the person has a link they can send to a teammate or client, who opens it without an account and can talk and circle too.

Technically, each piece of work's environment is a small Linux virtual machine with Docker, git, Node, Go, Python, Chromium, Android and iPhone simulators and a virtual display (https://parallelpreview.com/en/docs/faq/).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "ParallelPreview puts the versions your AI hands over in one row on the web … talk and circle what's wrong, and the AI makes the next one." and "Works with the AI you already use, such as ChatGPT, Claude or Codex." — https://parallelpreview.com/en/ ; every version is produced and handed over by the agent through MCP tool calls |
| **Agent-specific primitive** | `sandbox_start` takes a required `goal` returned to any later agent session that picks the work up; `sandbox_review` hands a checked version to a person and returns their report to the same agent conversation; `sandbox_draft` shows a screen draft to circle before building; `sandbox_takeover` hands the live screen to a person and back — https://parallelpreview.com/en/docs/tools/ |
| **Autonomy-compatible control plane** | The agent starts, runs commands in, screenshots, hands over and stops each piece of work's environment with no per-action confirmation. Limits: one isolated environment per piece of work (https://parallelpreview.com/en/docs/faq/), usage metered against the account's credits (https://parallelpreview.com/en/docs/tools/credits/), idle environments freeze and are archived after a set time (https://parallelpreview.com/en/docs/tools/box-states/) |
| **M2M integration surface** | Remote MCP over Streamable HTTP, MIT stdio adapter, REST API (https://parallelpreview.com/en/docs/tools/rest/), browser log SDK (https://parallelpreview.com/en/docs/log-sdk/); the person's row of versions is where results are used and reviewed |
| **Identity / delegation** | Each agent client is authorized with its own OAuth grant, revocable separately from the person's sign-in; each piece of work records the agent conversation using it and the last steps taken in it — https://parallelpreview.com/en/docs/tools/sandbox-status/ |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Piece of work** (`sandbox_start`) | An isolated environment for one feature, fix or part of a bigger job, started with a required `goal`, an optional size, toolchains, secrets and an environment |
| **Command** (`sandbox_exec`, `sandbox_procs`) | Runs a command in the environment, in the foreground or in the background, and lists running processes |
| **File transfer** (`sandbox_sync`, `sandbox_get`, `sandbox_pull`) | Sends the local project in and brings files back out |
| **Screenshot / recording** (`sandbox_shot`, `sandbox_scene`, `sandbox_media`) | Screenshots and mp4 recordings of the environment's screen, kept per step |
| **Hand over a version** (`sandbox_review`) | Puts a checked version in the person's row with a link, and returns their recording, circled screenshots and transcript to the agent |
| **Screen draft** (`sandbox_draft`, `sandbox_design_final`, `sandbox_design_delete`) | A draft of a new or changed screen the person circles before the agent builds it |
| **Waiting for the person** (`sandbox_waiting`, `sandbox_report`) | Versions and drafts waiting for the person, and the reports they sent |
| **Takeover** (`sandbox_takeover`) | Asks a person to take over the live screen for a login, a second factor or a payment |
| **Status** (`sandbox_status`, `sandbox_list`) | Each piece of work's goal, last 30 steps and whether the conversation using it is still at it |
| **Browser logs** (`logs_errors`, `logs_search`, `logs_tail`) | Console output and errors from pages the environment runs, with source maps resolved |

---

## Autonomy Model

1. A person connects the agent once and completes the OAuth sign-in in the browser.
2. For a new or changed screen, the agent can first show a screen draft with `sandbox_draft` for the person to circle.
3. The agent calls `sandbox_start` with a goal, sends the project in with `sandbox_sync`, then builds, runs and checks it with `sandbox_exec`, screenshots, recordings and browser logs.
4. When the version works, the agent calls `sandbox_review`; the version lands in the person's row with a link.
5. The person uses it, talks and circles what's wrong; the report returns to the same conversation and the agent hands over the next version.
6. When nothing is left for the person to use, the agent calls `sandbox_stop`; an idle environment freezes and is archived by the idle rules.

---

## Identity and Delegation Model

- The person authorizes each agent client with OAuth 2.1 (PKCE, dynamic client registration); each grant is tied to the client that requested it and can be revoked separately from the person's own sign-in.
- API keys, for clients without OAuth, are created and revoked by the account owner; an API key or OAuth token cannot create other keys.
- Each piece of work records the MCP client and agent conversation that started or last used it, and its `goal`.
- `sandbox_status` returns the last steps taken (commands, directories and notes), with screenshots and recordings per step; steps a person did are marked `human`.
- Secrets enter an environment as environment variables only when the agent names them.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | `https://mcp.parallelpreview.com/mcp`, Streamable HTTP, OAuth |
| MCP stdio adapter | `npx -y parallelpreview-mcp` (MIT, Node 20+), adds local file transfer |
| REST API | https://parallelpreview.com/en/docs/tools/rest/ |
| Browser log SDK | `@parallelsandbox/log` — https://parallelpreview.com/en/docs/log-sdk/ |
| Agent Skill | `npx skills add parallel-sandbox/parallelsandbox-mcp` |
| Docs for agents | https://parallelpreview.com/llms.txt, https://parallelpreview.com/skill/SKILL.md |

---

## Human-in-the-Loop Support

The person is the one the versions are for: `sandbox_review` puts a checked version in their row, and what they say and circle while using it returns to the agent conversation that handed it over as the next instruction. `sandbox_draft` lets them circle a screen draft before anything is built. `sandbox_takeover` gives them the live screen for a login, a second factor, a CAPTCHA or a payment, then returns control to the agent. Anyone the person sends a waiting version's link to can use it and leave feedback without an account. None of these are needed for the agent's own build-and-check loop.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A preview deployment (Vercel or Netlify preview URL)** | A person or CI deploys it and gets a URL; there is no goal-scoped piece of work for the agent, no primitive that returns the person's spoken and circled feedback to the agent conversation that made the version, and nothing for apps that are not web pages |
| **A cloud development environment (GitHub Codespaces)** | Built for a human developer working through an IDE or SSH; the agent has no hand-over, screen draft or takeover primitive and no per-session record of what it did |

---

## Use Cases

- **Iterate on a user experience** — the agent hands over a version, the person uses it, talks and circles what is wrong, and the next version comes back in the same row
- **Screen drafts before building** — the agent shows a draft of a new screen, the person circles it, then the agent builds it
- **Several tasks at once** — separate agent conversations each work on a feature, a fix or part of a bigger job in their own environment, and their versions land in the same row
- **Let a teammate or client try it** — the person sends a waiting version's link; the other person uses it without an account and leaves feedback
- **Logins and payments in a flow** — the agent hands the live screen to a person for a second factor or a payment, then continues
