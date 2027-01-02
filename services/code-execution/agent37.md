# Agent37 Cloud

> **"The Cheapest Sandbox for Agents."**

| | |
|---|---|
| **Website** | https://www.agent37.com |
| **Docs** | https://www.agent37.com/docs/index.md |
| **GitHub** | https://github.com/agent37-platform (public tools; the hosted service is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |

---

## Official Website

https://www.agent37.com

---

## Official Repo

The hosted service is closed source. Public repositories are at https://github.com/agent37-platform.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** ⚠️ URL Onboarding, with a first payment by a person

```text
Read https://www.agent37.com/docs/agents-api/signup.md and follow it.
```

⚠️ The agent creates the workspace and gets its API key with one unauthenticated call. A person then pays the first top-up through the returned link. The first sandbox starts only after that payment.

```bash
# 1. Returns api_key, top_up_url and claim_url
curl -X POST https://api.agent37.com/v1/signup \
  -H "Content-Type: application/json" \
  -d '{"email": "agents@example.com", "name": "Acme Agents"}'

# 2. After the top-up, create a sandbox
curl -X POST https://api.agent37.com/v1/instances \
  -H "Authorization: Bearer $AGENT37_API_KEY"
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add https://www.agent37.com/docs
```

| Skill | What It Teaches the Agent |
|---|---|
| [`agent37`](https://www.agent37.com/docs/skill.md) | Create and manage sandboxes, run commands, open ports over HTTPS, build templates, set auto-sleep, and handle API errors |

---

## MCP

**Status:** ⚠️ Documentation only; there is no MCP server that controls sandboxes

| Detail | Value |
|---|---|
| **Server** | https://www.agent37.com/docs/mcp |
| **What it does** | Searches and reads the Agent37 docs |
| **Transport** | Streamable HTTP |
| **Auth** | None |
| **Setup** | [Agent skill & MCP](https://www.agent37.com/docs/agent-skill-and-mcp.md) |

---

## What It Does

Agent37 Cloud gives an agent a persistent Linux sandbox, or a full VM, through a REST API. The agent runs shell commands, reads and writes files, and reaches any port over HTTPS.

A sandbox can go to sleep when no requests come in. The next request wakes it with its memory, so processes continue. An agent can also fork a sandbox with its files, or save it as a template and start new sandboxes from it.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Persistent Linux sandboxes and full VMs for code, services, and AI agents." ([docs](https://www.agent37.com/docs/index.md)) |
| **Agent-specific primitive** | Signup by API, "so an agent can onboard itself and start paying" ([signup](https://www.agent37.com/docs/agents-api/signup.md)); a spending budget for each sandbox ([budgets](https://www.agent37.com/docs/agents-api/budgets.md)); fork ([fork](https://www.agent37.com/docs/agents-api/instances/fork.md)) |
| **Autonomy-compatible control plane** | In a funded workspace, an agent creates, runs, forks, snapshots, sleeps and deletes sandboxes with no approval step. A prepaid wallet, a budget per sandbox and optional automatic deletion set the limits ([billing](https://www.agent37.com/docs/agents-api/billing.md), [auto-delete](https://www.agent37.com/docs/agents-api/instance-auto-delete.md)) |
| **M2M integration surface** | REST API, one-file Python and TypeScript clients, CLI, Agent Skill, `llms.txt` ([API overview](https://www.agent37.com/docs/agents-api/overview.md)) |
| **Identity / delegation** | An API key belongs to a workspace, not to one agent, and has full access to it. Each sandbox gets its own token for the managed services, limited by its budget ([managed services](https://www.agent37.com/docs/agents-api/managed-services.md)) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Signup** | One unauthenticated call returns a workspace, an API key, a payment link and a claim link |
| **Instance** | A persistent Linux sandbox or a full VM |
| **Exec** | Run a shell command and read its exit code, stdout and stderr ([exec](https://www.agent37.com/docs/agents-api/exec.md)) |
| **Auto-sleep** | An idle sandbox sleeps; the next request wakes it with its memory ([auto-sleep](https://www.agent37.com/docs/agents-api/instance-auto-sleep.md)) |
| **Fork** | Copy the disk of a sandbox into an independent one with its own id, URLs and budget. Running processes do not carry over ([fork](https://www.agent37.com/docs/agents-api/instances/fork.md)) |
| **Snapshot** | Save a sandbox as a template and start new sandboxes from it ([snapshot](https://www.agent37.com/docs/agents-api/instances/snapshot.md)) |
| **Budget** | A cap on what one sandbox spends on the managed LLM router, web search and app tools |

---

## Autonomy Model

1. The agent calls `POST /v1/signup` and stores the API key.
2. A person pays the first top-up through the link.
3. The agent creates a sandbox and runs commands in it.
4. The agent forks the sandbox to try several approaches from the same disk.
5. The sandbox sleeps when it is idle, if auto-sleep is on, and wakes on the next request.
6. The agent deletes the sandbox, or auto-delete removes it after a set time asleep.

---

## Identity and Delegation Model

- An API key belongs to a workspace and has full access to it. There is no separate identity for each agent.
- Each sandbox gets its own token for the managed services. The token spends only within the budget of that sandbox.
- A person can claim the workspace through the claim link and open the dashboard.
- The public docs do not describe an audit trail for each agent.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **REST API** | `https://api.agent37.com/v1/instances` and related endpoints ([overview](https://www.agent37.com/docs/agents-api/overview.md)) |
| **Python SDK** | One file ([Python SDK](https://www.agent37.com/docs/python-sdk.md)) |
| **TypeScript SDK** | One file ([Node.js SDK](https://www.agent37.com/docs/node-sdk.md)) |
| **CLI** | `npx agent37` builds templates from a Dockerfile and sets up SSH ([CLI](https://www.agent37.com/docs/cli.md)) |
| **Machine-readable docs** | https://www.agent37.com/docs/llms.txt |

---

## Human-in-the-Loop Support

A person pays the first top-up and can claim the workspace. After that, sandbox operations need no approval. There is no built-in approval step; an application that needs one must add it before the API call.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General-purpose virtual server (for example AWS EC2)** | A person opens the account and sets up the server. It has no agent signup and no spending budget for the agent inside. |

---

## Use Cases

- **Run generated code** — Execute code and read the exit code and output.
- **Try several approaches** — Fork a prepared sandbox and work on each copy separately.
- **Keep an agent available** — Let the sandbox sleep between requests and wake with its memory.
- **Limit what an agent spends** — Set a budget on the managed services for each sandbox.
