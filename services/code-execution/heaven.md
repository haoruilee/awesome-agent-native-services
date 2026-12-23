# Heaven

> **"Fast, reliable, and cheap sandboxes for agents."**

| | |
|---|---|
| **Website** | https://heaven.dev |
| **Docs** | https://heaven.dev/docs |
| **GitHub** | https://github.com/heavendotdev (SDKs, agent plugins and MCP setup guide; the hosted service is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **URL onboarding** | ⚠️ Requires human setup: a person signs in, adds credit, and approves the MCP connection or creates a project key. |
| **Disclosure** | Submitted by the vendor: the contributor makes Heaven ([#567](https://github.com/haoruilee/awesome-agent-native-services/issues/567)) |

---

## Official Website

https://heaven.dev

---

## Official Repo

Heaven is a closed-source hosted service with no public service repository. These public repositories work with it:

- SDKs (Apache-2.0): [TypeScript](https://github.com/heavendotdev/sdk-typescript), [Python](https://github.com/heavendotdev/sdk-python), [Ruby](https://github.com/heavendotdev/sdk-ruby), [Go](https://github.com/heavendotdev/sdk-go) and [Java](https://github.com/heavendotdev/sdk-java)
- Agent plugins: [Claude Code](https://github.com/heavendotdev/claude-plugins) (MIT) and [Cursor](https://github.com/heavendotdev/cursor-plugin) (Apache-2.0)
- [MCP setup guide](https://github.com/heavendotdev/mcp)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** ⚠️ Remote MCP after a person signs in and approves access

Add this address to the agent's MCP settings as a remote Streamable HTTP server:

```
https://heaven.dev/mcp
```

A person then signs in through the browser, chooses the project and the access, and approves. **Full access** is preselected and lets the agent run commands, spend the project's credit and delete sandboxes. For an agent that should only look, choose **Read-only** or use `https://heaven.dev/mcp?read_only=true`. Starting a sandbox needs prepaid credit. See the [agent guide](https://heaven.dev/docs/agents).

For scripts, a person creates a [project key](https://heaven.dev/docs/keys) and passes it as `HEAVEN_API_KEY` to the CLI (`npm install -g @heavendotdev/cli`) or an [SDK](https://heaven.dev/docs/sdks).

An agent cannot join on its own, so this is not one-sentence URL onboarding.

---

## Agent Skills

**Status:** ✅ Available

The skill ships in the Claude Code plugin:

```bash
claude plugin marketplace add heavendotdev/claude-plugins
claude plugin install heaven@heaven
```

| Skill | What It Teaches the Agent |
|---|---|
| [`heaven`](https://github.com/heavendotdev/claude-plugins/blob/HEAD/plugins/heaven/skills/heaven/SKILL.md) | Check what the connection allows, choose a sandbox, run commands and collect their results, move files, and save or delete a sandbox |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | [Setup guide](https://github.com/heavendotdev/mcp); the server is hosted. Official MCP Registry name `dev.heaven/mcp` |
| **Endpoint** | `https://heaven.dev/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth sign-in in the browser, or a project key as `Authorization: Bearer` |
| **Tools** | `sandbox_list`, `sandbox_create`, `sandbox_exec`, `sandbox_result`, `sandbox_upload`, `sandbox_download`, `sandbox_pause`, `sandbox_resume`, `sandbox_snapshot`, `sandbox_fork` and others ([docs](https://heaven.dev/docs/mcp)) |
| **Compatible Clients** | Claude, Claude Code, ChatGPT, Codex, Cursor and other clients that support remote MCP |

---

## What It Does

Heaven runs Linux sandboxes for agents. Each sandbox is a virtual machine with its own kernel, disk and network, and commands run as root inside it. An agent creates a sandbox, runs commands, moves files, reads the results, and pauses, stops or deletes the machine.

A pause keeps memory, running programs and files, and a stop keeps the files. Either ends the charge. A named disk snapshot can start many sandboxes, so several agents can begin from the same prepared files. Running time is billed by the second from prepaid credit, and paused sandboxes and snapshots are free to keep.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Fast, reliable, and cheap sandboxes for agents." ([homepage](https://heaven.dev)); "Heaven hosts a Model Context Protocol (MCP) server for your agents." ([MCP docs](https://heaven.dev/docs/mcp)) |
| **Agent-specific primitive** | Commands are jobs with an ID, so an agent that loses its connection reads the result instead of running the command again ([agent guide](https://heaven.dev/docs/agents)). An idempotency key makes a repeated change safe ([retries](https://heaven.dev/docs/reference/retries)). One disk snapshot can start many sandboxes for parallel attempts ([snapshots](https://heaven.dev/docs/sandboxes#snapshots)) |
| **Autonomy-compatible control plane** | After a person approves access once, the agent works without a confirmation per action. Limits are the approved access, prepaid credit, a project spending cap and a budget per sandbox ([access](https://heaven.dev/docs/mcp#access), [spending](https://heaven.dev/docs/spending)) |
| **M2M integration surface** | Hosted MCP server, HTTP API with an OpenAPI schema, five SDKs and a CLI with JSON output ([MCP](https://heaven.dev/docs/mcp), [HTTP API](https://heaven.dev/docs/http-api), [SDKs](https://heaven.dev/docs/sdks), [CLI](https://heaven.dev/docs/cli)) |
| **Identity / delegation** | Access is granted per project, or for one sandbox through the browser approval. The docs describe no separate identity for each agent and no per-agent audit trail ([MCP docs](https://heaven.dev/docs/mcp#one-sandbox), [API keys](https://heaven.dev/docs/keys)) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Sandbox** | A Linux VM with its own kernel, disk and network, and root access |
| **Job** | One shell command with an ID. It keeps running if the agent disconnects, and its result can be read later |
| **Pause / resume** | Keeps memory, running programs and files. An optional idle timeout pauses a sandbox that nothing uses. Sandboxes in nested mode can stop but not pause |
| **Snapshot / fork** | Copies the disk of a saved sandbox. The copy boots fresh, without the original's memory or programs |
| **Outbound setting** | Outbound connections are open by default, except TCP port 25. They can be turned off, limited to listed domains on servers with domain filtering, or limited to attached integrations |
| **Integration** | A GitHub repository or HTTPS API the sandbox can use while its token stays outside the VM |

---

## Autonomy Model

1. A person adds credit, connects the agent through MCP or creates a project key, and chooses its access.
2. The agent creates a sandbox and waits until its state is `running`.
3. It runs commands, transfers files and keeps the sandbox and job IDs.
4. If the connection drops, it reads the job's result with those IDs. If the reply to a change was lost, it repeats the call with the same idempotency key.
5. It pauses the sandbox to continue later, stops it to keep only the files, or deletes it.

A sandbox runs, and is charged, until it is paused, stopped or deleted. An idle timeout or an end time limits that. When credit or a cap runs out, the sandbox pauses with its memory and files kept (a nested one stops and keeps its files).

---

## Identity and Delegation Model

- **Access is per project.** A project key works on every sandbox in its project, within the actions selected for it. An agent that should have its own files and budget needs its own project.
- **A browser approval can be narrower or wider.** It covers one project, all projects or one sandbox, with **Full access** (preselected) or **Read-only**. It expires after 90 days and can be removed under **API keys**.
- **No per-agent identity.** The docs do not describe a separate identity for each agent, a user-to-agent delegation model or a per-agent audit trail.
- **Keys are limited.** They cannot make payments, manage members or issue other keys.
- **Records are kept for a limited time.** Commands and sandbox activity are kept for 90 days, and command output for 30 ([security](https://heaven.dev/docs/security)).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | `https://heaven.dev/mcp`, Streamable HTTP, OAuth or project key |
| HTTP API | [Guide](https://heaven.dev/docs/http-api) and [OpenAPI 3.1 schema](https://heaven.dev/docs/openapi.json) |
| SDKs | [TypeScript, Python, Ruby, Go and Java](https://heaven.dev/docs/sdks) |
| CLI | [`hvn`](https://heaven.dev/docs/cli), with `--json` output |
| Webhooks | [Signed sandbox events](https://heaven.dev/docs/projects#webhooks) for a project, where webhooks are enabled |
| Agent-readable docs | https://heaven.dev/llms.txt and a Markdown copy of each docs page |

---

## Human-in-the-Loop Support

A person approves each MCP connection and its access, or creates the key. They can remove either later, which does not stop a running sandbox. Adding credit and raising the project's cap also stay with a person. There is no approval step for each command, so an application that needs one has to ask before it calls Heaven.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General-purpose cloud VM** | A person sets it up and runs it as a long-lived server. Out of the box it has no MCP server, no command jobs an agent can return to by ID, and no pause that keeps running programs between an agent's turns |
| **Container on the user's machine** | It usually shares the host's kernel, and it stops when that machine does. The agent also needs access to the host to manage it |

---

## Use Cases

- **Running generated code** — run a script or test suite in a separate VM, with outbound connections off if the code is not trusted
- **Parallel agents** — start one sandbox per agent from the same snapshot and compare the results
- **Long jobs** — start a build, disconnect, and collect the output later by its job ID
- **Pausing between turns** — keep a development environment with its programs running, without paying while it is paused
