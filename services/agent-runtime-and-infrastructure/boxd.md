# boxd

> **"Composable computers for Devs and Agents"**

| | |
|---|---|
| **Website** | https://boxd.sh |
| **Docs** | https://docs.boxd.sh |
| **GitHub** | https://github.com/boxd-sh/sdk (Python and TypeScript SDKs, MIT) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | SDKs MIT. Self-host installer Apache-2.0. The hosted service and the boxd binaries are closed source |
| **Publisher** | boxd (Azin Tech Operating Company B.V.); maker disclosure in issue #551 |
| **Latest-month signal** | Checked 2026-12-22: [homepage](https://boxd.sh), [llms.txt](https://boxd.sh/llms.txt), [agents API docs](https://docs.boxd.sh/guides/agents), [sandbox docs](https://docs.boxd.sh/use-cases/sandboxes) and [egress docs](https://docs.boxd.sh/guides/egress) returned HTTP 200. The [SDK repository](https://github.com/boxd-sh/sdk) was updated on 2026-12-17, and version 0.3.10 is on PyPI and npm |
| **Verified at** | 2026-12-22 |

---

## Official Website

https://boxd.sh

Homepage: *"boxd runs the isolated machines your agents work on. Spawn thousands of computers or sandboxes for your agents."*

---

## Official Repo

https://github.com/boxd-sh/sdk (MIT): the Python and TypeScript SDKs, and the API definition they are generated from.

https://github.com/boxd-sh/self-host (Apache-2.0): the installer for running boxd in your own cloud. The license covers the installer only. The boxd binaries it downloads have [their own license](https://github.com/boxd-sh/self-host/blob/main/LICENSE-BINARIES.md).

The hosted service is closed source.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: one document tells the agent how to install and use boxd, but a person has to sign up, and sign in or create the first API key.**

**One-sentence instruction:**

```
Read https://boxd.sh/llms.txt and follow the instructions.
```

**Interaction pattern:** `URL Onboarding` ⚠️ (partial).

A person still has to do these things:

- Sign in with GitHub or Google. `llms.txt` tells the agent to leave this step to its user.
- Add a payment method for more than 2 machines. The first 2 don't need one ([docs](https://docs.boxd.sh/guides/resources#organization-limits)).
- For an agent that runs without a browser: create an API key at https://app.boxd.sh/keys or with `boxd auth keys create`.

CLI, with a key:

```bash
curl -fsSL https://boxd.sh/downloads/install.sh | sh -s -- --yes
export PATH="$HOME/.local/bin:$PATH"   # new shells get this by themselves
export BOXD_TOKEN=bxd_...
boxd machine new my-app                # names are unique across boxd, so pick your own
boxd machine exec my-app -- uname -a
```

Python SDK (`pip install boxd`):

```python
from boxd import Boxd

boxd = Boxd()  # reads BOXD_API_KEY
machine = boxd.machines.create("my-app")
boxd.machines.wait_until_ready(machine.id)
print(boxd.machines.exec(machine.id, "uname -a").stdout)
```

---

## Agent Skills

**Status:** ✅ Available

The CLI installer also installs the skills, for Claude Code, Codex, Cursor, Copilot, Gemini CLI and OpenCode:

```bash
curl -fsSL https://boxd.sh/downloads/install.sh | sh -s -- --yes
```

| Skill | What It Teaches the Agent |
|---|---|
| `boxd-cli` | Create, fork, stop and delete machines, run commands in them, copy files, manage subdomains and hand work to agents inside machines. Also readable at https://boxd.sh/downloads/cli/skill.md |

---

## MCP

**Status:** ⚠️ Not yet published for machines

boxd has no MCP server that creates or controls machines. Agents use the CLI, the SDKs or the API. The docs site has an MCP endpoint, https://docs.boxd.sh/mcp, but it only searches and reads the documentation.

---

## What It Does

boxd gives each agent a Linux computer of its own. Every machine is a KVM microVM with its own kernel, network stack and disk, and the code inside has root on it ([sandbox docs](https://docs.boxd.sh/use-cases/sandboxes)). Machines are persistent. After 4 hours without network traffic (the default) a machine hibernates, and it wakes on the next request with its processes still running ([docs](https://docs.boxd.sh/guides/suspend-resume)), and a running one can be forked with its memory and disk ([docs](https://docs.boxd.sh/guides/fork)).

The [agents API](https://docs.boxd.sh/guides/agents) runs Claude Code, Codex or Antigravity as a session inside a machine. A program or another agent sends it messages, follows its events and collects the reply. The agent keeps working when the caller disconnects.

Two opt-in controls limit what an agent can reach or leak: an [egress allowlist](https://docs.boxd.sh/guides/egress-allowlist), which code inside the machine can't change, and [host-bound secrets](https://docs.boxd.sh/guides/env-secrets#host-bound-secrets), where the machine only holds a placeholder.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage: *"boxd runs the isolated machines your agents work on. Spawn thousands of computers or sandboxes for your agents."* (https://boxd.sh). Developers also use the machines directly, so agents are one of two main users |
| **Agent-specific primitive** | Agent sessions with turns, a message queue, steering of a running turn, step and time limits, and numbered events for tool calls and replies (https://docs.boxd.sh/guides/agents/reference, https://docs.boxd.sh/guides/agents/history). Host-bound secrets, which reach the machine only as a placeholder (https://docs.boxd.sh/guides/env-secrets#host-bound-secrets) |
| **Autonomy-compatible control plane** | With a key, an agent creates, uses, forks and deletes machines without a person confirming each step. The limits are an egress allowlist, isolated machines, an optional timer that deletes the machine, and a cap of 50 machines per organization by default. Code inside a machine can't change its allowlist. An agent that holds an API key can, and one with only a machine token can't (https://docs.boxd.sh/guides/egress, https://docs.boxd.sh/guides/delete-after, https://docs.boxd.sh/guides/resources) |
| **M2M integration surface** | CLI with `--json`, Python SDK, TypeScript SDK, gRPC API definition, `llms.txt` and Markdown copies of the docs pages (https://boxd.sh/llms.txt) |
| **Identity / delegation** | API keys act as the user who made them, inside one organization. An organization admin can also make a key without a user, limited to the shared machines. Machine tokens last 24 hours at most, act only on the machines they name, and can't create or delete machines (https://docs.boxd.sh/cli/authentication). There is no separate identity per agent |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Machine** | A persistent Linux microVM with its own kernel, disk, HTTPS address and SSH |
| **Agent session** (`boxd agent start`, `send`, `watch`, `interrupt`) | One conversation with Claude Code, Codex or Antigravity on one machine. Messages queue, or join the running turn. Events are numbered, so a caller can catch up after a disconnect ([docs](https://docs.boxd.sh/guides/agents/history)) |
| **Fork** | A copy of a running machine with its memory, disk and processes, for trying several approaches from one state ([docs](https://docs.boxd.sh/guides/fork)) |
| **Snapshot** | A saved machine state that new machines start from ([docs](https://docs.boxd.sh/guides/snapshots)). A machine made from a snapshot starts without an egress allowlist, unless its machine spec lists one ([docs](https://docs.boxd.sh/guides/egress)) |
| **Isolated machine** (`--isolated`) | A machine without the in-machine CLI, integrations and agent logins, and cut off from the default network and from other isolated machines. It keeps outbound internet until it gets an allowlist ([docs](https://docs.boxd.sh/use-cases/sandboxes)) |
| **Egress allowlist** | The hosts and addresses a machine may reach. Root inside the machine can't widen it ([docs](https://docs.boxd.sh/guides/egress-allowlist)) |
| **Host-bound secret** | The machine holds a placeholder. The real value is put into HTTPS requests to the named hosts on their way out. The placeholder also replaces the value in responses, but not when a host sends it back re-encoded, for example as base64. Secrets that aren't bound to a host arrive as their real value ([docs](https://docs.boxd.sh/guides/env-secrets#host-bound-secrets)) |
| **Computer use** | Screenshots, mouse and keyboard on the machine's desktop, with adapters for Claude's and OpenAI's computer-use tools ([docs](https://docs.boxd.sh/guides/computer-use)) |

---

## Autonomy Model

1. A person signs up and gives the agent an API key. The first 2 machines need no payment method.
2. The agent creates a machine, from the default image or from a snapshot with the project already set up.
3. It runs commands and edits files through the CLI or an SDK, or starts a coding agent inside the machine and follows its events.
4. To try several approaches, it forks the machine and compares the results.
5. It deletes the machine when the work is done. A delete-after timer, if one was set, does this when the agent forgets.

An agent that should only use machines someone else made gets a machine token instead. It can run commands, copy files, start and stop those machines and change their settings, but it can't create, fork or delete any.

An agent that already runs inside a private boxd machine needs no key. The in-machine `boxd` CLI is signed in, so the agent can create and drive other machines ([docs](https://docs.boxd.sh/guides/vm-to-vm)).

---

## Identity and Delegation Model

- **API key:** acts as the user who created it, inside one organization. It can have an expiry. An organization admin can also create a key without a user (`--kind org`), limited to the organization's shared machines ([docs](https://docs.boxd.sh/cli/authentication#api-keys)).
- **Machine token:** valid for 1 hour by default and 24 hours at most. It acts only on the machines it names, and it can't create, fork or delete machines or change their networks, egress or secrets ([docs](https://docs.boxd.sh/cli/authentication#machine-tokens)).
- **In-machine access:** inside a private machine, the CLI and SDKs act as the machine's owner within its organization, so code on that machine can reach the owner's other machines, connected accounts and coding agent logins ([docs](https://docs.boxd.sh/guides/integrations/connections)). This also holds for a command run with a machine token. An isolated machine has no such access, and is the one to use for code you don't trust.
- **No identity per agent:** two agents that use the same key look the same to boxd. To keep them apart, give each one its own isolated machine and machine token.
- **No permission prompts:** an agent started through the agents API doesn't ask before it acts. It can do whatever the machine's user can ([docs](https://docs.boxd.sh/guides/agents/sign-in#what-the-agent-can-do)).
- **Run history:** finished agent turns are kept for 30 days with their status, duration and tokens, without messages or replies ([docs](https://docs.boxd.sh/guides/agents/history)). A session's events, with its tool calls and replies, are deleted with the machine. This covers sessions started through the agents API, not agents started by hand in a terminal.
- **Open by default:** a machine can reach the whole internet until it gets an egress allowlist, and its HTTPS address is public until its proxy requires a sign-in ([docs](https://docs.boxd.sh/guides/proxy-sign-in)). Isolation changes neither.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | `boxd`, with `--json` output ([reference](https://docs.boxd.sh/cli/commands)) |
| Python SDK | `pip install boxd` ([reference](https://docs.boxd.sh/reference/python-sdk)) |
| TypeScript SDK | `npm install @boxd-sh/sdk` ([reference](https://docs.boxd.sh/reference/typescript-sdk)) |
| gRPC API | For other languages ([reference](https://docs.boxd.sh/reference/grpc-api)) |
| SSH and HTTPS | Each machine has its own address |
| Agent instructions | https://boxd.sh/llms.txt and https://docs.boxd.sh/llms.txt |

---

## Human-in-the-Loop Support

A person signs up, creates keys, sets allowlists and secrets, and adds a payment method for more than 2 machines. During a task, a person can open the machine's [desktop](https://docs.boxd.sh/guides/desktop) in a browser, watch the agent browse, and take over the keyboard to log in or solve a captcha. A running agent turn can be corrected with a new message or interrupted ([docs](https://docs.boxd.sh/guides/agents/conversations)).

boxd has no approval gate that holds an agent's action until a person accepts it.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **AWS EC2 and other general cloud VMs** | Made for servers that people set up and run. They have no agent sessions, turns or events, and a third-party API key given to the instance can be read by the code that runs on it |
| **Docker containers on your own host** | They share the host's kernel, which is weak isolation for code an agent wrote. Sessions, egress rules per agent and keeping secrets out of the container are yours to build |

---

## Use Cases

- **Coding agents in parallel:** each agent gets its own machine, with Claude Code, Codex and OpenCode already installed.
- **Untrusted code:** run generated code on an isolated machine with a short allowlist, then delete the machine.
- **One computer per user:** a product gives each user a persistent machine with an agent in it, and it hibernates while the user is away.
- **RL rollouts and evals:** fork one prepared machine so that every rollout starts from the same state.
- **Computer use:** an agent works on a real Linux desktop while a person can watch and step in.
