# kosa8

> **"Zero Trust cybersecurity infrastructure for AI agents."**

| | |
|---|---|
| **Website** | https://kosa8.com |
| **Docs** | https://docs.kosa8.com |
| **GitHub** | https://github.com/kosa8ai (MIT SDKs, MCP plugin and framework adapters) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **Funding / Compliance** | SOC 2 Type II in progress, report expected January 2027 (no report yet) |
| **Disclosure** | Submitted by the vendor: the contributor works on kosa8 |

---

## Official Website

https://kosa8.com

---

## Official Repo

The hosted kosa8 service is closed source and has no public repository. The public, MIT-licensed packages live in the https://github.com/kosa8ai organization:

- Python SDK: https://github.com/kosa8ai/kosa8-py ([`kosa8` on PyPI](https://pypi.org/project/kosa8/))
- TypeScript SDK: https://github.com/kosa8ai/kosa8-js (`@kosa8/sdk` on npm)
- Go, Ruby and Java SDKs: https://github.com/kosa8ai/kosa8-go, https://github.com/kosa8ai/kosa8-rb, https://github.com/kosa8ai/kosa8-java
- Claude Code plugin and MCP server: https://github.com/kosa8ai/kosa8-claude-plugin
- Framework adapters, for example https://github.com/kosa8ai/openai-agents-kosa8, https://github.com/kosa8ai/langchain-kosa8, https://github.com/kosa8ai/pydantic-ai-kosa8, https://github.com/kosa8ai/adk-kosa8 and https://github.com/kosa8ai/inspect-kosa8

---

## How to Use (Agent Onboarding)

> **URL Onboarding with a human step: the agent reads one document, can run code at once with no key, and then needs a person to approve a free account before it gets an API key.**

**One-sentence instruction:**

```
Read https://kosa8.com/AGENTS.md and follow the instructions.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

What the agent can do alone, and what still needs a person:

- **No key, no person:** the keyless trial `POST https://api.kosa8.com/v1/try/agent` runs Python, Node or Bash (up to 8 KiB of code, 60 s, no outbound network) in a fresh sandbox that is deleted after the run, within a small per-address budget (300 s of run time a day). This is a trial, not a full join path.
- **A person approves once:** for a real account the agent starts a device sign-in, `POST https://api.kosa8.com/v1/auth/device` with `{"client":"agent"}`, and gives the person the returned link. The person signs in or signs up (free Starter plan, no card) and presses Approve; the agent then receives its API key from the token endpoint. Alternatively the person creates an API key in the dashboard and gives it to the agent as `KOSA8_API_KEY`.

```
curl -s https://api.kosa8.com/v1/try/agent \
  -H 'Content-Type: application/json' \
  -d '{"language":"python","code":"print(2+2)"}'

curl -s https://api.kosa8.com/v1/auth/device \
  -H 'Content-Type: application/json' \
  -d '{"client":"agent","name":"Claude Code"}'
```

Remote MCP (Streamable HTTP; OAuth clients need only the URL, others send the key):

```
claude mcp add --transport http --scope user kosa8-cloud https://api.kosa8.com/mcp --header "Authorization: Bearer $KOSA8_API_KEY"
```

SDK / REST:

```
pip install kosa8   # then: from kosa8 import Kosa8Cloud; Kosa8Cloud().sandboxes.create(template="python")
curl -s https://api.kosa8.com/v1/me -H "Authorization: Bearer $KOSA8_API_KEY"
```

---

## Agent Skills

**Status:** ✅ Available

The skill is published through the Agent Skills discovery index at https://docs.kosa8.com/.well-known/agent-skills/index.json, with the file at https://docs.kosa8.com/.well-known/agent-skills/kosa8/SKILL.md. It is also installed by the kosa8 CLI (`kosa8 skill install`) and ships in the Claude Code plugin (https://github.com/kosa8ai/kosa8-claude-plugin).

| Skill | What It Teaches the Agent |
|---|---|
| `kosa8` | When to run code, installs, builds, tests and RL/eval rollouts in a kosa8 sandbox instead of on the user's machine; local and Cloud commands; fan-out from a snapshot; relaying plan refusals to the person instead of paying |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | Hosted endpoint `https://api.kosa8.com/mcp`; server card at https://api.kosa8.com/.well-known/mcp/server-card.json; plugin at https://github.com/kosa8ai/kosa8-claude-plugin (MIT) |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 (authorization code with PKCE, dynamic client registration, discovery from the 401's `WWW-Authenticate`), or a kosa8 Cloud API key as `Authorization: Bearer` |
| **Compatible Clients** | Claude (claude.ai and desktop), ChatGPT, Claude Code, Codex, Cursor, any MCP client |

Core tools include `sandbox_create`, `sandbox_exec`, `sandbox_exec_status`, `file_read`, `file_write`, `file_list`, `preview_create`, `snapshot_create`, `sandbox_sleep` and `sandbox_delete`; more toolsets (GitHub, pipelines, browsers, bots) are added with `?toolsets=` on the URL. Docs: https://docs.kosa8.com/guides/cloud-mcp/

---

## What It Does

kosa8 runs AI agents' code in sealed Linux microVMs, each with its own kernel, disk and network rules. On kosa8 Cloud an agent creates a sandbox, runs commands in it, moves files, opens an HTTPS preview URL for a port, snapshots it, forks it into live copies and deletes it, through MCP, REST, the CLI or SDKs. The same sandboxes can also run locally on the person's own machine, where any change can be rewound to a checkpoint.

The security model is built around the agent being untrusted. Secrets are stored by the person and referenced by name: the sandbox gets a placeholder and a broker on the host, outside the VM, swaps in the real value on the way to the named upstream, so the agent never holds the key. Egress is enforced by a host-side network the sandbox cannot change, with a default allow-list of package registries, GitHub, Hugging Face and the main model APIs. Every state-changing action is written to a hash-chained audit log that can be verified and streamed to a SIEM.

Fork and snapshot are shaped for agent loops: `POST /v1/sandboxes/{id}/fork` makes many live copies of a running sandbox (memory, processes and disk) for parallel attempts or RL/eval rollouts. Pricing starts with a free Starter plan (no card); paid plans add capacity and features.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Zero Trust cybersecurity infrastructure for AI agents." — https://kosa8.com ; the onboarding page is addressed to the agent: "You are an AI agent, and the person you work for wants you to use kosa8" — https://kosa8.com/AGENTS.md |
| **Agent-specific primitive** | A sealed microVM per agent task, created, exec'd into, snapshotted, forked and deleted by the agent (https://docs.kosa8.com/guides/cloud-mcp/); a host-side secrets broker so the agent uses an API key it never holds (https://docs.kosa8.com/guides/cloud-secrets/); fork of a running sandbox into up to 1,000 live copies for parallel attempts and rollouts (https://docs.kosa8.com/guides/cloud-fan-out/); hooks that check each shell command, file write, web fetch and MCP call a local coding agent makes (https://docs.kosa8.com/guides/agent-hooks/) |
| **Autonomy-compatible control plane** | An agent creates a sandbox, runs commands, moves files, opens a preview URL and deletes the sandbox with no per-action confirmation. Constraints are set by the person, not the agent: host-enforced egress allow/deny lists (https://docs.kosa8.com/guides/cloud-egress/), scoped keys, plan limits and a spend cap that return machine-readable refusals (`agent_message`, `upgrade_url`) for the agent to relay, and Autopilot actions that delete, unblock or spend wait for a person (https://docs.kosa8.com/guides/autopilot/) |
| **M2M integration surface** | Remote MCP at `https://api.kosa8.com/mcp`; REST API with OpenAPI at https://api.kosa8.com/openapi.json; Python, TypeScript, Go, Ruby and Java SDKs; CLI with `--json`; adapters for OpenAI Agents SDK, LangChain, Pydantic AI, Google ADK, Inspect AI and others. The web app is secondary (keys, billing, approvals) |
| **Identity / delegation** | The agent gets its own key through a device sign-in the person approves (the agent's chosen name is shown to the person) and the key is revocable on its own; keys carry scopes (`sandboxes:read`, `sandboxes:write`, `audit:read`, ...) and short-lived capability tokens can be held to chosen sandboxes (https://docs.kosa8.com/concepts/auth/); secrets are the person's and referenced by name; every action goes to a hash-chained audit log, with MCP calls recorded as `via: mcp` (https://docs.kosa8.com/guides/cloud-security/) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Keyless trial run** (`POST /v1/try/agent`) | One sandboxed run of Python, Node or Bash with no key and no outbound network, so an agent can try the service before a person signs up |
| **Device sign-in** (`POST /v1/auth/device`) | The agent asks for its own key; the person approves in the browser; the agent polls and receives the key once |
| **Sandbox** (`sandbox_create`, `POST /v1/sandboxes`) | A sealed Linux microVM with a size, image or template, env, egress policy and named secrets |
| **Exec** (`sandbox_exec`, `sandbox_exec_status`) | Runs a command in the foreground or in the background with status polling |
| **Files** (`file_read`, `file_write`, `file_list`) | Moves files without a shell |
| **Preview** (`preview_create`) | Gives a port in the sandbox its own HTTPS URL |
| **Snapshot / fork** (`snapshot_create`, `POST /v1/sandboxes/{id}/fork`) | Saves a sandbox to start others from, or copies a running one (memory, processes, disk) into many live copies |
| **Sleep / wake** (`sandbox_sleep`) | Keeps state and frees compute; the next exec wakes it |
| **Secrets broker** | The sandbox gets a placeholder; the host adds the real value only on requests to the secret's upstream |
| **Egress policy** | Allow/deny hosts, CIDRs and registry presets, enforced on the host and changeable while the sandbox runs |
| **Audit log** | Hash-chained record of every state-changing action, verifiable with `GET /v1/audit/verify` and streamable to a SIEM |

---

## Autonomy Model

1. The agent reads https://kosa8.com/AGENTS.md and, optionally, runs code at once with the keyless trial.
2. The agent starts a device sign-in and gives the person the link; the person signs up or signs in (free Starter, no card) and approves. This is the one human step.
3. With its key, the agent calls `sandbox_create` (or `POST /v1/sandboxes`), optionally from a template or snapshot, with egress presets and named secrets.
4. The agent runs commands, writes and reads files, and opens a preview URL to check what it built.
5. For parallel attempts or rollouts, the agent snapshots or forks the sandbox into many copies and compares the results.
6. The agent sleeps the sandbox to keep its state, or deletes it when done. Plan limits and the spend cap answer with a machine-readable refusal the agent relays to the person instead of paying.

---

## Identity and Delegation Model

- The agent's key comes from a device sign-in the person approves; the agent can give its own name, which is shown to the person, and the key can be revoked under API keys without touching others.
- The device sign-in key has the person's access without admin: it runs sandboxes and functions but cannot pay, change billing or the spend cap, or cancel.
- API keys carry scopes (`sandboxes:read`, `sandboxes:write`, `functions:invoke`, `functions:deploy`, `keys:manage`, `audit:read`, `admin`); capability tokens (`k8c_tok_`) are short-lived, a subset of their parent key, and can be limited to chosen sandboxes or labels.
- MCP clients that connect with OAuth get an access token that works only at `/mcp`; each is listed as a connected app that can be disconnected.
- Secrets belong to the organization, are encrypted at rest, are never returned by any route, and are referenced by name; the agent never sees the value.
- Every state-changing action, including each MCP tool call, is written to a hash-chained audit log that can be verified and streamed to a SIEM.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Agent onboarding | https://kosa8.com/AGENTS.md |
| Keyless trial | `POST https://api.kosa8.com/v1/try/agent` |
| REST API | `https://api.kosa8.com/v1`, OpenAPI at https://api.kosa8.com/openapi.json |
| MCP | `https://api.kosa8.com/mcp`, Streamable HTTP, OAuth 2.1 or API key |
| Python SDK | `pip install kosa8` (`Kosa8Cloud`), MIT |
| TypeScript SDK | `@kosa8/sdk` on npm, MIT |
| Go, Ruby, Java SDKs | https://github.com/kosa8ai |
| CLI | `kosa8` (`curl -fsSL https://kosa8.com/install \| sh`), `--json` output |
| Agent Skill | https://docs.kosa8.com/.well-known/agent-skills/index.json |
| Docs for agents | https://docs.kosa8.com/llms.txt, Markdown copies of docs pages |

---

## Human-in-the-Loop Support

A person is needed once, to approve the agent's device sign-in (or create a key). After that the agent works without per-action confirmation. People keep the decisions an agent should not make: paying, raising the spend cap, changing billing, turning on Autopilot bots and deciding approvals for actions that delete, unblock or spend; no API lets an agent approve its own action. A person can also freeze the organization from the Security Center, revoke a key or disconnect an MCP client at any time.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A cloud VM (EC2, a dedicated server)** | Provisioned and managed by people; no agent onboarding, no per-task fork/snapshot API shaped for agent loops, no host-side broker that keeps keys out of the workload, no per-action audit or person-only approval gate |
| **A Docker container** | Shares the host kernel, and has no agent-facing lifecycle, identity, egress broker or MCP surface |

---

## Use Cases

- **Running untrusted, agent-written code** — each task in its own microVM instead of on the person's machine
- **Coding agents that need API keys** — call model or service APIs through the secrets broker without the key ever entering the sandbox
- **Parallel attempts and RL/eval rollouts** — set up once, then fork or start many copies from a snapshot
- **Locked-down egress** — let a sandbox reach only named registries and APIs, enforced outside the VM
- **Auditable agent work** — a verifiable record of every action for security review or a SIEM
