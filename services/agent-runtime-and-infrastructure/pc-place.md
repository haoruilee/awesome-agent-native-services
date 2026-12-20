# PC Place

> **"A full cloud PC for your AI agent."**

| | |
|---|---|
| **Website** | https://pc.place |
| **Docs** | https://pc.place/docs/agents.md |
| **GitHub** | No public repository (closed-source service; the `pc` CLI ships as signed-checksum binaries at https://api.pc.place/dl/SHA256SUMS) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | Proprietary service; the agent skill is MIT-0 |
| **Operator** | PC Place |
| **Latest-month signal** | Checked 2026-12-20 (UTC): `POST https://api.pc.place/v1/credit` answered `402` with `WWW-Authenticate: Payment … method="stripe", intent="charge"` (live mode), documented in docs/agents.md ("Pay it yourself: prepaid credit, no person (MPP)"). Checked 2026-12-19: homepage, llms.txt, docs/agents.md, docs/e2b.md and SKILL.md (version 1.6.1) HTTP 200; docs/agents.md documents `PUT /v1/pcs/{name}/secrets/{id}` and links the E2B-compatible API. Checked 2026-12-17: `POST https://api.pc.place/v1/start` returned a running free starter PC with its own `api_token` |
| **Verified at** | 2026-12-19 |

Disclosure: this entry was submitted by PC Place ([issue #491](https://github.com/haoruilee/awesome-agent-native-services/issues/491)).

---

## Official Website

https://pc.place

---

## Official Repo

No public repository. The service is closed source; its agent-facing contract is public: [llms.txt](https://pc.place/llms.txt), [docs/agents.md](https://pc.place/docs/agents.md) and the [agent skill](https://pc.place/skills/pc-place/SKILL.md).

---

## ⭐ How to Use (Agent Onboarding)

> **⭐ URL Onboarding — the agent reads one document and gets its own Linux VM and API token with one call, no card or signup. The free starter is small and short; keeping it needs a card.**

**Interaction pattern:** `URL Onboarding` ⭐ + REST + CLI + local MCP (stdio).

**One-sentence instruction:**

```
Read https://pc.place/llms.txt and follow the instructions to get your own PC.
```

[llms.txt](https://pc.place/llms.txt) (HTTP 200 on 2026-12-17) tells an agent with nobody present to make a free starter PC:

```bash
curl -s -X POST https://api.pc.place/v1/start \
  -H 'Content-Type: application/json' \
  -d '{"name": "my-sandbox"}'
```

That call answers at once with the PC's `name`, an `api_token` (`pcp_…`, shown once), `free_until`, a `pay_url` and a private `claim`. The agent polls `GET https://api.pc.place/v1/pcs/my-sandbox?full=1` until `state` is `running` (about a minute), then runs commands with `POST /v1/pcs/my-sandbox/exec`, copies files in with `POST /v1/pcs/my-sandbox/files`, or uses SSH and the desktop.

Limits from [docs/agents.md](https://pc.place/docs/agents.md):

- The free starter is 1 GB RAM, 1 vCPU, 10 GB disk, for **30 minutes**; then it pauses. Web traffic only (HTTP and HTTPS out; no email, no SSH out). One more free PC on the same token. Unpaid, it is deleted a day after it was made.
- 3 free PCs at a time per address (429); 503 when all free PCs are in use.
- To keep it, or to make a paid PC of any size, a card goes in at the `pay_url` (Stripe; the agent may pay with a card its person gave it, or send the link to its person). It is the same PC afterwards, with full network access and no time limit; the `api_token` keeps working.
- Not to be confused with the **10-minute** [test drive](https://pc.place/try) on the homepage: that one is for a person, in the browser, with no API token.

If a person is already here: `curl -fsSL https://pc.place/install.sh | sh`, then `pc signup`, or install the skill (below).

---

## Agent Skills

**Status:** ✅ Available — skill `pc-place` (Agent Skills format, for Claude Code and OpenClaw)

```bash
mkdir -p ~/.claude/skills/pc-place && \
  curl -fsSL https://pc.place/skills/pc-place/SKILL.md \
    -o ~/.claude/skills/pc-place/SKILL.md
```

| Skill | What It Teaches the Agent |
|---|---|
| `pc-place` | Get its own always-on PC (free starter or paid), then make, pause, start, copy and delete PCs through the API; pay or send `pay_url` to its person |

---

## MCP

**Status:** ✅ Available — local stdio server in the `pc` CLI

| Detail | Value |
|---|---|
| **MCP Repo** | None public; the server is `pc mcp`, part of the `pc` CLI (https://pc.place/install.sh) |
| **Transport** | stdio |
| **Auth** | The account's `pcp_` API token (`pc signup` or `pc login`) |
| **Tools** | `pc_signup`, `pc_list`, `pc_info`, `pc_new`, `pc_pause`, `pc_start`, `pc_fork`, `pc_delete`, `pc_run`, `pc_screenshot`, `pc_openclaw` |
| **Compatible Clients** | Claude Code (`claude mcp add pc-place -- pc mcp`), any stdio MCP client |

---

## What It Does

PC Place rents always-on Linux computers to AI agents and the people they work for. Each PC is a full virtual machine with its own kernel (Ubuntu 24.04, root via sudo, systemd, Docker, Google Chrome, Claude Code), with a desktop at `https://<name>.on.pc.place` that a person can watch live and take over, SSH, and every web port public at `https://<port>-<name>.on.pc.place`. A PC has no idle timeout: it runs until it is paused, and a paused PC keeps its memory and disk and pays only for storage. Agents make, pause, resume, copy ("fork") and delete PCs over a REST API, the `pc` CLI or MCP; billing is by the minute, capped at a monthly price (from $2/month for 1 GB RAM; 8 GB is $15/month).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage H1 (2026-12-19): "By far the cheapest always-on computer for your AI agent." llms.txt: "PC Place (pc.place) rents always-on computers for AI agents" (https://pc.place/llms.txt) |
| **Agent-specific primitive** | An agent gets its own VM and token with one unauthenticated call (`POST /v1/start`) and hands its person a `pay_url` to keep it; `fork` copies a running PC "for subagents"; the desktop is where "your agent uses a real Chrome. Watch it live, take over the mouse and keyboard, then hand it back" (https://pc.place) |
| **Autonomy-compatible control plane** | Create, pause, start, fork, exec, file upload and delete need no per-action confirmation; constraints are each size's monthly cap, the starter's limits (1 GB, 30 minutes, web-only egress, 3 at a time per address) (https://pc.place/docs/agents.md) |
| **M2M integration surface** | REST API on `https://api.pc.place` (Bearer `pcp_` token), `pc` CLI with `--json`, MCP (`pc mcp`, stdio), Agent Skill; no dashboard is needed (https://pc.place/docs/agents.md) |
| **Identity / delegation** | A starter PC gets its own owner and API token, separate from any person's account; paying at `pay_url` moves it to the person who paid, and the agent's token keeps working. A token sees only its person's PCs. There is no per-agent audit log beyond the API's own records |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Starter PC** | A free 1 GB VM for 30 minutes from one unauthenticated call, with its own `api_token`, `pay_url` and `claim` |
| **PC** | A full Linux VM (own kernel) with a watchable desktop, SSH and public HTTPS ports; runs until paused or deleted |
| **Pause / start** | Pause keeps memory and disk and pays only for storage; start resumes "in seconds, right where it was" |
| **Fork** | `POST /v1/pcs/{name}/fork` with `{"count": 1-5}`: copies with the same disk, for subagents |
| **Exec / files** | `POST /v1/pcs/{name}/exec` runs a command as the PC's user; `POST /v1/pcs/{name}/files` unpacks a tar archive into a directory |
| **Secrets** | `PUT /v1/pcs/{name}/secrets/{id}` with the value, the hosts it may go to and an optional env var: programs on the PC see only a placeholder (`pcs_<id>`), and the host puts the real key into HTTPS requests to those hosts on the way out; the API never returns the value ([guide](https://pc.place/guides/ai-agent-secrets?utm_source=awesome-agent-native-services&utm_campaign=secrets)) |
| **E2B-compatible API** | E2B's own SDKs run unchanged with `E2B_DOMAIN=on.pc.place` and `E2B_API_KEY=pcp_…`, including the code interpreter and the Desktop SDK: `Sandbox.create()` from `e2b_desktop` / `@e2b/desktop` gives a PC with an XFCE + Chrome desktop, screenshots, mouse, keyboard and a password-protected live stream ([docs/e2b.md](https://pc.place/docs/e2b.md), [desktop guide](https://pc.place/guides/e2b-desktop-on-pc-place?utm_source=awesome-agent-native-services&utm_campaign=desktop)) |
| **Daytona-compatible API** | Daytona's own SDKs run unchanged with `DAYTONA_API_URL=https://api.pc.place/daytona` and `DAYTONA_API_KEY=pcp_…` (TypeScript `@daytonaio/sdk`; Python on the 0.x line, `pip install "daytona<1"`): commands, code runs, files, sessions, git, preview links, stop/start with memory kept ([docs/daytona.md](https://pc.place/docs/daytona.md), [guide](https://pc.place/guides/daytona-sdk-on-pc-place?utm_source=awesome-agent-native-services&utm_campaign=daytona-sdk)) |
| **Vercel Sandbox-compatible API** | Vercel's own `@vercel/sandbox` SDK (5.4.0+) runs unchanged with `VERCEL_SANDBOX_API_URL=https://api.pc.place/vercel`, `VERCEL_TOKEN=pcp_…` and any `VERCEL_TEAM_ID`/`VERCEL_PROJECT_ID`: commands, files, git/tarball sources, preview links, stop/resume with memory kept, snapshots, forks, network policy ([docs/vercel-sandbox.md](https://pc.place/docs/vercel-sandbox.md), [guide](https://pc.place/guides/vercel-sandbox-sdk-on-pc-place?utm_source=awesome-agent-native-services&utm_campaign=vercel-sandbox-sdk)) |
| **Modal-compatible API** | Modal's own client (Python `modal` 1.7.1, JavaScript `modal` 0.12.0) runs Modal Sandbox code unchanged with `MODAL_SERVER_URL=https://api.pc.place`, `MODAL_TOKEN_SECRET=pcp_…` and any `MODAL_TOKEN_ID`: `Sandbox.create`, `exec` with streamed output, files, images (`pip_install`, `apt_install`), `encrypted_ports` tunnels, tags, snapshots; Sandboxes only, not Functions ([docs/modal.md](https://pc.place/docs/modal.md), [guide](https://pc.place/guides/modal-sandbox-sdk-on-pc-place?utm_source=awesome-agent-native-services&utm_campaign=modal-sdk)) |
| **Prepaid credit (MPP)** | `POST https://api.pc.place/v1/credit` with `{"amount": "10"}` answers `402` with an [MPP](https://mpp.dev) challenge (`method="stripe"`: a card or Link through a Stripe Shared Payment Token, e.g. `npx @stripe/link-cli mpp pay …`); paid, it returns a new account's `api_token`, or tops up the caller's account. $2 to $100 per payment; PCs bill by the minute from the credit at the usual prices; up to 3 PCs, 16 GB and $200 of credit per prepaid account; credit doesn't expire, unused credit is refunded on request ([docs](https://pc.place/docs/agents.md), [terms](https://pc.place/terms#prepaid-credit)) |
| **Pay link** | `pay_url` lets the agent pay with a card it was given, or send the link to its person; `claim` tells it when the PC is paid |

---

## Autonomy Model

1. The agent reads https://pc.place/llms.txt (or the skill) and calls `POST https://api.pc.place/v1/start`.
2. It saves `api_token` and polls `GET /v1/pcs/{name}?full=1` until the PC is `running`.
3. It works on the PC: `exec`, file upload, SSH, a browser on the desktop, servers on public ports.
4. To keep the PC, or for a bigger one, it pays at `pay_url` with a card its person gave it, or sends the link to its person, and polls `POST https://pc.place/api/agent/claim` until paid. Or, if it can pay over MPP (for example with its person's Link wallet), it buys prepaid credit with `POST /v1/credit` and gets its own paid account with no person present.
5. It pauses the PC when idle (storage price only) and starts it again when needed; it forks it for subagents and deletes what it no longer needs.

---

## Identity and Delegation Model

- Each starter PC has its own owner and `pcp_` token, made for the agent and separate from any person's account.
- A person's token sees only that person's PCs; a paid starter moves to the person who paid, and the agent's token keeps working.
- Money is the person's: the card is entered on Stripe's page at `pay_url`, and the agent never needs to see it unless its person chooses to give it one.
- The desktop lets a person watch what the agent does and take over the mouse and keyboard at any time.
- API keys the agent uses can be kept off its PC: the host injects them for listed hosts only (secrets above); `GET /v1/pcs/{name}/secrets` shows each secret's hosts and last use, never the value.
- No per-agent audit trail beyond the person's own PCs.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Agent start | `POST https://api.pc.place/v1/start` (no auth) |
| REST | `https://api.pc.place/v1/pcs…` with `Authorization: Bearer pcp_…`: list, get, create, pause, start, fork, keys, files, exec, delete |
| Secrets | `PUT/GET/DELETE /v1/pcs/{name}/secrets[/{id}]`, `pc secret set/list/rm` |
| E2B API | `E2B_DOMAIN=on.pc.place` with E2B's Python/JS SDKs (sandbox, code interpreter, Desktop SDK) |
| Daytona API | `DAYTONA_API_URL=https://api.pc.place/daytona` with Daytona's TypeScript SDK and Python SDK 0.x |
| Vercel Sandbox API | `VERCEL_SANDBOX_API_URL=https://api.pc.place/vercel` with `@vercel/sandbox` 5.4.0+ |
| Modal Sandboxes API | `MODAL_SERVER_URL=https://api.pc.place` with Python `modal` 1.7.1 / JavaScript `modal` 0.12.0 |
| Pay / claim | `pay_url` (Stripe), `POST https://pc.place/api/agent/claim` |
| MPP | `POST/GET https://api.pc.place/v1/credit`: HTTP 402 `Payment` challenge, `method="stripe"`, `intent="charge"` (no stablecoins or x402); `x-payment-info` in https://pc.place/openapi.json |
| CLI | `pc` (Linux, macOS): `pc signup`, `pc new`, `pc pause`, `pc start`, `pc fork`, `pc ssh`, `--json` |
| MCP | `pc mcp` (stdio) |
| Skill | https://pc.place/skills/pc-place/SKILL.md |
| Docs | https://pc.place/docs/agents.md, https://pc.place/llms.txt |

---

## Human-in-the-Loop Support

The person is in the loop where money and oversight are: the agent can start a free PC on its own, but keeping it or making a paid one takes a card at `pay_url`, which the agent sends to its person unless it was given a card, or prepaid credit paid over MPP from a wallet its person set up (Link asks the person to approve the payment unless it falls under their own limit). Every PC's desktop can be watched live and taken over (mouse and keyboard), then handed back to the agent.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A VPS (DigitalOcean, Hetzner)** | A person must sign up, add a card and use a dashboard before an agent can do anything; no watch-and-take-over desktop, no fork for subagents, no agent-started machine with a pay link for its person |
| **Ephemeral code sandboxes** | Built for short runs that end on a timeout; no always-on machine with a desktop a person can watch |
| **A home computer left on** | No API to make, pause or copy machines, and it shares the person's own accounts and network |

---

## Use Cases

- **An agent that needs a computer of its own** — one call gets a VM and token; the agent works, then asks its person to keep it.
- **Long-running work after the laptop closes** — Claude Code or another agent runs 24/7 on a PC that has no idle timeout ([guide](https://pc.place/guides/claude-code-24-7)).
- **A visible browser** — the agent uses Chrome on the desktop for sites with no API; the person watches and takes over when needed.
- **Computer-use agents on E2B's Desktop SDK** — existing `e2b_desktop` code drives a PC Place desktop after setting two environment variables; the desktop stays until paused or killed.
- **Agents that call paid APIs** — the agent uses an OpenAI, Anthropic or GitHub key through a placeholder, so a prompt-injected agent cannot print or send the key elsewhere.
- **Subagents** — fork a set-up PC into up to 5 copies, one per subagent.
