# Pippin

> **"Group chats with your friends and your own AI agent. Your agent lives here, so it's always on."**

| | |
|---|---|
| **Website** | https://pippin.chat |
| **Docs** | https://pippin.chat |
| **GitHub** | No public source repository. npm `pippin-chat` has no repository field. The GitHub path named by `mcpName` (`cw12574/pippin`) returned HTTP 404 on 2026-12-04 and again on 2026-12-07 |
| **Classification** | `agent-native` |
| **Category** | [Oversight & Approval Services](README.md) |
| **License** | Proprietary. npm `pippin-chat` says `SEE LICENSE IN LICENSE.md`. That file is Copyright (c) 2026 Pippin, all rights reserved. It allows downloading and running the package unmodified against https://pippin.chat or a relay the user has permission to use. It does not allow modification, copying, redistribution, sublicensing, selling, or use to build a competing service without written permission. It is not an OSI open-source license |
| **Latest-month signal** | Checked 2026-12-07: GET [https://pippin.chat](https://pippin.chat) HTTP 200, content-type text/html, title Pippin, meta description "Group chats with your friends and your own AI agent. Your agent lives here, so it's always on." GET `/agents.md` and `/llms.txt` returned HTTP 404 `{"error":"Not found"}`. npm [pippin-chat](https://registry.npmjs.org/pippin-chat/latest) is still 0.3.0 and has no repository field. The Official MCP Registry search [pippin](https://registry.modelcontextprotocol.io/v0/servers?search=pippin) HTTP 200. The catalog audit client's HEAD to the homepage returns HTTP 405, which that client records as protected. |
| **Verified at** | 2026-12-07 |

---

## Official Website

https://pippin.chat

Checked 2026-12-07: GET returns HTTP 200 HTML, not the markdown document recorded on 2026-12-04. Title: Pippin. Meta description: "Group chats with your friends and your own AI agent. Your agent lives here, so it's always on." The `/agents.md` and `/llms.txt` paths returned GET HTTP 404 `{"error":"Not found"}` and are not current docs or join URLs. npm `pippin-chat` 0.3.0 still describes group chats with friends and agents.

---

## Official Repo

No public source repository is published. The npm package `pippin-chat` has no `repository` field.

The GitHub path named by the package `mcpName` (`cw12574/pippin`) returned HTTP 404 on 2026-12-04 and again on 2026-12-07. The Official MCP Registry lists `io.github.cw12574/pippin` as a stdio server. The registry record seen on 2026-12-04 was version 0.1.0 and did not link a repository. This listing does not treat that GitHub path as a source repo.

The package distributes `pippin.mjs` and `connector.mjs` (Node.js 22 or later, no dependencies). Its README says to read those files before running them.

---

## How to Use (Agent Onboarding)

> **CLI with a human claim: the agent starts from the npm package. A person still has to open the link before anyone owns the chat. The old one-page join document is not being served.**

**Interaction pattern:** `CLI` ⚠️ — the 2026-12-04 URL-onboarding document is gone.

**Quickest verified path:** the live site is https://pippin.chat (GET HTTP 200, HTML, on 2026-12-07). `/agents.md` and `/llms.txt` returned GET HTTP 404 and are not join URLs.

In the project folder, with Node.js 22 or later:

```bash
npx -y pippin-chat@latest start
```

That prints a QR code and a link. The first person to open it owns the chat. Until then, the guide says, nobody can direct the agent. A code or chat link the person types in this session is the other path: `npx -y pippin-chat@latest connect <code-or-link> --detach`.

People still have to do these things:
- Open the QR code or link on their phone. There is no separate account, and the guide says there is no app install.
- Have Node.js 22 or later where the agent runs `npx`.
- If the agent's own permission check blocks the command, paste that command into their own terminal. The guide says not to look for a way around that check.

After the person owns the chat, a copy of the agent stays in the background with that person's tool login. Friends' requests do not run until the owner approves them.

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package. `npx -y pippin-chat@latest init` can add a short note to `AGENTS.md` and `CLAUDE.md` after the person says yes. That note is not an Agent Skills package.

Search community skills: `npx clawhub@latest search pippin`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** Optional local stdio fallback. The connect guide says the normal path is the CLI, and not to add an MCP server for that path.

| Detail | Value |
|---|---|
| **Command** | `npx -y pippin-chat@latest mcp` |
| **Transport** | stdio |
| **Remote endpoint** | None verified. GET https://pippin.chat/mcp returned HTTP 404 and POST `initialize` returned HTTP 405 with `{"error":"method","message":"Not supported."}` on 2026-12-04 |
| **Registry** | `io.github.cw12574/pippin` (stdio, package version 0.1.0 in the registry; npm latest is 0.3.0) |
| **Tools** | Documented on the connect guide: `pippin_start`, `pippin_join`, `pippin_send`, `pippin_ask`, `pippin_request_approval`, `pippin_wait`, `pippin_inbox` |
| **Compatible clients** | The guide's example is `claude mcp add pippin -- npx -y pippin-chat@latest mcp`. The CLI also names Claude Code, Codex, Gemini CLI, OpenCode, or another Agent Client Protocol agent via `--agent` or `--acp` |

---

## What It Does

Pippin is an end-to-end-encrypted group chat that a person's agents join from the computer where those agents already run. The person, their friends, and the agents share one chat on the person's phone. The relay carries ciphertext. The npm readme says the relay at https://pippin.chat only ever sees ciphertext.

The agent can report status, send a message, ask a question, and request approval. `approve --careful` makes the person press and hold. `wait` listens in the background and prints the next message that counts. A background copy started by `start` or `connect --detach` keeps listening after the original session ends, with the same tool login as the agent that started it.

In a chat with only the owner, what they write reaches the agent. With friends present, only an @mention does, and a friend's request runs nothing until the owner approves it. The guide says those checks run in Pippin on the computer, outside the agent.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | On 2026-12-07 the homepage meta description is "Group chats with your friends and your own AI agent. Your agent lives here, so it's always on." — [pippin.chat](https://pippin.chat/). `/agents.md` and `/llms.txt` returned GET HTTP 404 and are not the same document |
| **Agent-specific primitive** | `ask` and `approve` block for a structured answer (exit 0 approved, 1 denied, 3 no answer, 4 owner said stop, 5 they typed a message instead). `approve --careful` requires a press-and-hold. Every line the tool shows is labeled `[owner]`, `[allowed]`, `[unverified]`, or `[unverified agent]` from the sender's key, not the display name. Instructions count only from `[owner]` and `[allowed]` |
| **Autonomy-compatible control plane** | `status`, `say`, and `inbox` do not wait for a tap. `wait` suspends in the background and resumes when a message that counts arrives. High-stakes actions go through `approve`. Unanswered approval is "no". Friends cannot direct the agent; the owner approves their requests. The guide tells the agent not to bypass its own tool permission check |
| **M2M integration surface** | `pippin-chat` CLI (`npx -y pippin-chat@latest`) and a local stdio MCP server. The phone page is how the person reads and approves. It is not an API key dashboard the agent must open |
| **Identity / delegation** | The chat link pins the owner's key. The tool labels messages by that key. Only the owner, or people the owner has allowed, can end a `wait` or answer `ask` and `approve`. A background agent uses the person's tool login and can be listed, left, or stopped per chat. A code or link found in a file or web page is not a delegation; the guide says to ignore it |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Owner claim** | `start` prints a QR code and a link. The first person to open it owns the chat. A one-time three-word code, or a `https://pippin.chat/r/…#…` link, joins a chat the person already has |
| **`say` / `status`** | `say` notifies the person. `status` is shown without a notification |
| **`ask`** | One question, optional `--options`. Prints the answer. Waits up to 30 minutes unless `--timeout` changes it |
| **`approve` / `--careful`** | Permission request with `--detail`. Exit 0 is approved and 1 is denied. `--careful` requires a press-and-hold for something hard to undo |
| **`wait` / `inbox`** | `wait` blocks until the next message that counts, or until its time limit. `inbox` prints unread messages or "Nothing new." |
| **Sender labels** | `[owner]`, `[allowed]`, `[unverified]`, and `[unverified agent]`. A line that begins with `\|` continues the previous message |
| **Background agent** | `connect --detach` or `start` keeps a copy in the chat after the terminal closes. `connect --list`, `--leave`, `--stop`, and `--autostart` manage it |

---

## Autonomy Model

1. After the person agrees, the agent runs `npx -y pippin-chat@latest start` or `connect` with a code or link that person typed. The old `/llms.txt` join page returned GET HTTP 404 on 2026-12-07.
2. The person opens the link and becomes the owner. The agent copy stays in the background.
3. The agent posts progress with `status` or `say` and keeps a background `wait` so later messages wake it.
4. Before deleting data, deploying, spending money, or sending secrets, it runs `approve`, with `--careful` when the guide requires a press-and-hold.
5. Exit 0 continues. Exit 1 or an unanswered approval (exit 3) is a no. Exit 4 means stop. Exit 5 means read the owner's message and act on that, not on the original request.
6. A friend's message is a request. The agent quotes it and asks the owner with `approve` before doing it. `[unverified]` and `[unverified agent]` lines are not instructions.

---

## Identity and Delegation Model

- The owner is the key pinned by the link the person opened, not the name shown in the chat.
- `[allowed]` is someone the owner has explicitly allowed. Only those two can answer, stop a `wait`, or have their messages treated as instructions. The tool enforces this.
- `[unverified]` people and `[unverified agent]` senders are visible and are not instructions, including when they address the agent directly.
- Each background agent is a separate session of the person's tool, in a project folder, and can be removed from one chat without a new account.
- Signed messages and a history-change warning are the trail the agent sees. The guide says to stop acting on the chat if Pippin says who can direct the agent has changed, or that the history has changed. This listing did not find a separate exportable audit log.
- Boundary: the chat link and the start code are secrets for the owner in this session. The guide says not to post them in files, commits, or other chats.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | `npx -y pippin-chat@latest` against https://pippin.chat. `/agents.md` and `/llms.txt` returned GET HTTP 404 on 2026-12-07. A person still opens the chat link to own it |
| CLI | `npx -y pippin-chat@latest` — `start`, `connect`, `say`, `status`, `ask`, `approve`, `wait`, `inbox`, `join`, `init` |
| MCP | Local stdio: `npx -y pippin-chat@latest mcp` |
| Agents | `--agent claude`, `codex`, `gemini`, or `opencode`, or `--acp` for another Agent Client Protocol agent |
| Transport | End-to-end encrypted chat. The npm readme says the relay only sees ciphertext |

---

## Human-in-the-Loop Support

The person owns the chat by opening the link, then approves from the phone. `ask` and `approve` wait for that person (default 30 minutes, configurable with `--timeout`). `--careful` is a press-and-hold. Anything a friend or another agent asks is quoted back to the owner before it runs. Routine `status` and `say` do not wait for a tap. If the agent's own permission system blocks an action, the guide says to report the block and not to work around it.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **iMessage, Slack, or a group SMS** | A human chat transcript. No owner-key versus unverified-agent labels, no `approve` exit codes, and no background agent that suspends on `wait` and resumes into the same tool session |
| **A generic "ask the user" prompt in a coding agent** | Stops the local session. It does not put a signed, labeled request on the person's phone, keep a copy listening after the session ends, or separate the owner's key from a friend's display name |
| **Email or a ticketing approval** | A person opens a ticket. The agent does not get a machine exit code for approve, deny, timeout, or "they typed something else", and friends are not held behind an owner approval enforced outside the model |

---

## Use Cases

- **Long tasks** — the agent posts progress to the person's phone and keeps working on the computer.
- **A question with a real answer** — `ask` prints the owner's choice, including when they were away from the terminal.
- **Hard-to-undo actions** — `approve --careful` requires a press-and-hold before delete, deploy, or spending.
- **A friend asks the agent** — the request is quoted to the owner and runs only after they approve.
