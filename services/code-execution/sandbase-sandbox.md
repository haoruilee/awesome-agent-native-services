# SandBase Sandbox

> **"A dedicated sandbox for every agent run."**

| | |
|---|---|
| **Website** | https://www.sandbase.ai/sandbox |
| **Docs** | https://www.sandbase.ai/docs/sandbox/quickstart |
| **GitHub** | No public product repository |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **Disclosure** | Founder of SandBase. Proposed by [liyangbing](https://github.com/liyangbing) (David Li, AXIOMCLOUD PTE. LTD.) in [#362](https://github.com/haoruilee/awesome-agent-native-services/issues/362) |
| **Latest-month signal** | Checked 2026-12-08: [product page](https://www.sandbase.ai/sandbox) HTTP 200, tagline "A dedicated sandbox for every agent run."; [E2B quickstart](https://www.sandbase.ai/docs/sandbox/quickstart) HTTP 200, sets `E2B_API_URL` to the SandBase host and requires a SandBase API key; [sandbox overview](https://www.sandbase.ai/docs/sandbox/) HTTP 200. GET [https://sandbox.sandbase.ai/v2/templates?limit=1](https://sandbox.sandbase.ai/v2/templates?limit=1) without a key returned HTTP 401 `sandbox request rejected` |
| **Verified at** | 2026-12-08 |

---

## Official Website

https://www.sandbase.ai/sandbox

---

## Official Repo

No public repository is published for the hosted sandbox.

This listing is not the already-cataloged [SandBase CLI](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/sandbase-cli.md) or [SandBase Harness](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/sandbase-harness.md).

---

## How to Use (Agent Onboarding)

**Interaction pattern:** E2B SDK ⚠️ — a person creates a SandBase API key first

```bash
# A person creates the key in the SandBase Console (Developer → API Keys).
# Documented quickstart: https://www.sandbase.ai/docs/sandbox/quickstart
export E2B_API_KEY="$SANDBASE_API_KEY"
export E2B_API_URL="https://sandbox.sandbase.ai"
export E2B_DOMAIN="sandbox.sandbase.ai"
export E2B_DEBUG="false"
unset E2B_SANDBOX_URL
python -m pip install 'e2b==2.51.0'   # or: npm install --save-exact e2b@2.51.0
```

**Quickest verified path:** Follow https://www.sandbase.ai/docs/sandbox/quickstart — install `e2b==2.51.0` and export a SandBase API key as `E2B_API_KEY`.

The quickstart targets E2B JavaScript and Python SDK 2.51.0. After the key is in the environment, the application lists templates with that key, calls `Sandbox.create` with a ready `templateID`, runs `commands.run`, reads and writes files, and calls `Sandbox.kill`. Pause and reconnect are documented only where the selected template and provider support them. This is not a one-sentence join: the key is created by a person, and a key restricted to another capability may be rejected.

---

## Agent Skills

**Status:** ⚠️ No official sandbox skill package is published.

The site-wide skill at https://www.sandbase.ai/SKILL.md (HTTP 200 on 2026-12-08) is the model and API catalog setup. It tells a person to complete browser sign-in or create a key, and it does not document sandbox create, command, or file calls. Do not treat that file as sandbox onboarding.

```bash
npx clawhub@latest search sandbase sandbox
```

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ Not published for sandbox lifecycle tools.

The [product page](https://www.sandbase.ai/sandbox) and [quickstart](https://www.sandbase.ai/docs/sandbox/quickstart) document the official E2B SDK, the Sandbox API, and the Console. They do not publish an MCP server whose tools create, run, or stop sandboxes. This entry does not claim one. The model and API catalog bridge is the separate [SandBase CLI](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/sandbase-cli.md) listing.

| Detail | Value |
|---|---|
| **MCP Repo** | — |
| **Transport** | — |
| **Auth** | SandBase API key on the E2B SDK (`E2B_API_KEY` / `X-API-Key`), not an unauthenticated MCP endpoint |
| **Compatible Clients** | Any app using the official E2B SDK 2.51.0 pointed at SandBase |

---

## What It Does

SandBase Sandbox is a hosted, E2B-compatible execution gateway. An application creates a sandbox for an agent run, sends commands and files, collects artifacts, and stops the sandbox through the official E2B SDK and a SandBase API key. The product page calls the layer "An E2B-compatible gateway for creating and managing execution environments" and contrasts it with a cloud PC, a virtual machine, and Docker: the typical user is "Agent applications," the lifecycle is "API-managed," and the interface is "SDK & API."

The [sandbox overview](https://www.sandbase.ai/docs/sandbox/) says to use the E2B SDK for application integration and the Sandbox Console to create an instance and view status, logs, and metrics. The same page separates these SDK sandboxes from SandBase Agent Sessions: sessions run in SandBase's hosted cloud and the Agents API does not expose Sandbox instances.

Isolation, network controls, and persistence depend on the selected provider and template. The product page says a working directory is not a security control. Sandboxes are free for now; creating, running, and stopping them does not touch the SandBase balance, fair-use caps may apply, and pricing will be announced before it changes. Models and APIs the agent calls are billed as usual.

**Distinct from catalog peers:**

| Peer | Difference |
|---|---|
| [E2B](e2b.md) | E2B's own hosted sandboxes and control plane. SandBase Sandbox is a separate gateway that the quickstart points the official E2B SDK at |
| [SandBase CLI](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/sandbase-cli.md) | Local MCP bridge to the model and API catalog. Not this execution gateway |
| [SandBase Harness](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/sandbase-harness.md) | Local-first agent runtime. Not the hosted per-run sandbox |
| [CubeSandbox](cubesandbox.md) | Self-hosted E2B-compatible microVM cluster. SandBase Sandbox is the hosted SandBase gateway |

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Product page: **"A dedicated sandbox for every agent run. Let your agent write code, run commands, and work with files."** The comparison table lists the typical user as **"Agent applications"** and the focus as **"Running agent tasks."** — [sandbase.ai/sandbox](https://www.sandbase.ai/sandbox) |
| **Agent-specific primitive** | API-managed task environment: create from a template, run commands, read and write files, collect artifacts, then stop. Pause and resume exist where the provider supports them. The same table sets the lifecycle to **"API-managed"** and the interface to **"SDK & API,"** against a human desktop, a VM, or Docker packaging — [sandbase.ai/sandbox](https://www.sandbase.ai/sandbox) |
| **Autonomy-compatible control plane** | After a person puts a SandBase API key in the environment, the SDK creates, runs, and kills sandboxes with no per-command confirmation. The quickstart sets a timeout and deletes the instance in `finally`. The Console is an optional place to watch status, logs, and metrics — [quickstart](https://www.sandbase.ai/docs/sandbox/quickstart), [overview](https://www.sandbase.ai/docs/sandbox/) |
| **M2M integration surface** | Official E2B JavaScript and Python SDK 2.51.0 (`E2B_API_URL`, `E2B_DOMAIN`, `E2B_API_KEY`), template list at `/v2/templates`, and command, file, pause, and port calls on the sandbox object — [quickstart](https://www.sandbase.ai/docs/sandbox/quickstart) |
| **Identity / delegation** | Access is a SandBase API key eligible for Sandbox; a key restricted to another capability may be rejected. Templates are public or private to the organization. Each instance has a sandbox id, optional metadata such as `quickstartRunId`, and a traffic access token for application ports. This is account-scoped API-key delegation, not a separate Know-Your-Agent credential — [quickstart](https://www.sandbase.ai/docs/sandbox/quickstart) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Per-run sandbox** | Dedicated task environment opened from a template and stopped when the work ends |
| **E2B-compatible control API** | Official E2B SDK pointed at SandBase with `E2B_API_URL` and `E2B_DOMAIN` |
| **Commands and files** | `commands.run` plus `files.write` / `files.read`; artifacts are collected back to the application |
| **Template** | Organization-visible template with `buildStatus: "ready"`; pass its `templateID` to `Sandbox.create` |
| **Timeout, pause, reconnect** | Task timeout on create; `setTimeout`, `pause`, and `Sandbox.connect` only where that provider supports them |
| **Traffic access token** | `getHost(port)` plus the `e2b-traffic-access-token` header for a port inside the sandbox |

---

## Autonomy Model

```
A person creates a SandBase API key in the Console and stores it as E2B_API_KEY
    -> The application sets E2B_API_URL and E2B_DOMAIN from the quickstart
    -> It lists templates with that key and chooses one whose buildStatus is ready
    -> Sandbox.create(template) opens an instance with a timeout
    -> commands.run and files.read / files.write do the task
    -> The application collects artifacts and Sandbox.kill stops the instance
    -> Pause and Sandbox.connect are optional, and only when the provider supports them
```

The Console can create an instance and show status, logs, and metrics. It is not on the path of an SDK call that already has a key.

---

## Identity and Delegation Model

- **Caller credential:** a SandBase API key from Developer → API Keys, passed as `E2B_API_KEY` or `X-API-Key`. The quickstart says to use a regular key eligible for Sandbox access.
- **Organization boundary:** template list and private templates are scoped to the organization the key belongs to.
- **Instance identity:** `sandboxId` / `sandbox_id`, plus optional metadata (`quickstartRunId` in the quickstart) so a timed-out create can be reconciled.
- **Port delegation:** application traffic uses the current connection's traffic access token. The host alone does not authorize access.
- **What this is not:** no separate agent identity token, and no claim that the same key's model and API catalog role is this sandbox's permission system. The [SandBase CLI](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/sandbase-cli.md) entry covers that catalog.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| E2B Python SDK | `python -m pip install 'e2b==2.51.0'` then `from e2b import Sandbox` |
| E2B JavaScript SDK | `npm install --save-exact e2b@2.51.0` (Node.js 22 or newer in the quickstart) |
| Control API | `E2B_API_URL=https://sandbox.sandbase.ai`. Commands and files use per-instance subdomains under `sandbox.sandbase.ai`. Do not append a model API `/v1` prefix |
| Template list | `GET /v2/templates` with `X-API-Key`. Unauthenticated GET of `?limit=1` returned HTTP 401 on 2026-12-08 |
| Console | Sandbox Console for create, status, logs, and metrics. SDK is the integration path |
| Ports | `sandbox.getHost(port)` / `sandbox.get_host(port)` and header `e2b-traffic-access-token` |

---

## Human-in-the-Loop Support

A person creates the SandBase API key, and may sign in to the Console to start an instance or read logs and metrics. SDK create, command, file, and kill calls do not ask for a confirmation on each action. The quickstart tells the operator to reconcile an instance when create times out before an id is returned.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Docker** | The product page calls Docker a container building block whose lifecycle is managed by the developer and whose interface is container tools. SandBase Sandbox is an API-managed task environment for agent applications |
| **Virtual machine** | A VM's typical user on that page is ops and engineers, and the lifecycle is managed by them. This gateway's documented lifecycle is create, run, collect, and stop through an SDK |
| **Cloud PC** | A cloud PC is an interactive desktop for people. The comparison table sets the agent sandbox's interface to SDK and API, not screen and keyboard |
| **Raw local subprocess** | Runs on the caller's machine. This product is a remote task environment with a provider and template boundary the operator still has to review |

---

## Use Cases

- **Code the agent writes** — give generated commands a dedicated environment and return the result to the application
- **Files in, artifacts out** — write the files a task needs, run it, and read the outputs back through the SDK
- **Short-lived runs** — create with a timeout, collect results, and kill the instance when the task ends
- **Longer work, when supported** — pause and reconnect on a provider that retains the sandbox, then read the same file back
- **Stack integration** — keep an existing E2B SDK call shape and point `E2B_API_URL` and `E2B_DOMAIN` at SandBase with a SandBase key
