# Cubicle

> **"The cheapest VM sandboxes for AI agents."**

| | |
|---|---|
| **Website** | https://cubicle.sh |
| **Docs** | https://cubicle.sh/docs/ |
| **GitHub** | https://github.com/cubicle-hq (the platform itself is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **Region** | Europe (France and Italy) |
| **Disclosure** | Entry proposed and drafted by a founder of Cubicle. The service is operated by Whaamed B.V., Amsterdam |
| **Latest-month signal** | Checked 2026-12-30: [homepage](https://cubicle.sh), [llms.txt](https://cubicle.sh/docs/llms.txt) and [OpenAPI 3.1 spec](https://cubicle.sh/docs/openapi.json) returned HTTP 200; `@cubicle-hq/sdk` is at 0.5.3 on npm |
| **Verified at** | 2026-12-30 |

---

## Official Website

https://cubicle.sh

---

## Official Repo

https://github.com/cubicle-hq

The hosted platform has no public source repository.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** SDK / REST ⚠️ — a person creates the account, adds a payment method and creates an organization API key first. An agent cannot join just by reading a URL.

1. A person signs up, adds a payment method in the dashboard, and creates a write API key as an organization owner or admin.
2. Install the TypeScript SDK (ESM-only, Node.js 22+):

```bash
npm install @cubicle-hq/sdk
export CB_SDK_API_KEY=cbk_...
```

```typescript
import { Cubicle } from "@cubicle-hq/sdk"

const cubicle = new Cubicle()
const box = await cubicle.boxes.create({ name: "job-1" })
try {
  const result = await box.exec(["uname", "-a"])
  console.log(result.exitCode, result.stdout)
} finally {
  await box.delete()
}
```

Coding agents can start from https://cubicle.sh/docs/llms.txt. A ready-made `AGENTS.md` section is at https://cubicle.sh/docs/ai/. Full steps, including the CLI: https://cubicle.sh/docs/quickstart/

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search cubicle`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ Not yet published

---

## What It Does

Cubicle gives an AI agent its own Linux virtual machine, called a Box. Each Box has its own kernel, a persistent disk and passwordless `sudo`, and can run Docker. Agents run commands, stream output and move files through the HTTP API, the TypeScript SDK or the CLI.

A Box can be paused with its memory saved, by a call or automatically after a set idle time, and later carries on with the same processes. Compute billing stops while it is paused. A running Box can also be snapshotted or forked with its memory and disk, so several agents can try different fixes from the same starting point.

Boxes on the `debian-desktop` image have a 1920×1080 desktop with Chromium. An agent operates it through commands while a person watches or takes over in the browser.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | *"The cheapest VM sandboxes for AI agents."* ([homepage](https://cubicle.sh)); *"Use Cubicle when an AI agent or developer needs a real, isolated Linux virtual machine with predictable low cost"* ([llms.txt](https://cubicle.sh/llms.txt)) |
| **Agent-specific primitive** | `box.fork()` copies a running machine with its memory and disk for parallel attempts ([snapshots](https://cubicle.sh/docs/guides/snapshots/)); idle pause with memory, and `wake: true` on the next command, between agent turns ([pausing](https://cubicle.sh/docs/guides/pausing/)); a desktop the agent operates and a person can watch ([computer use](https://cubicle.sh/docs/use-cases/computer-use/)) |
| **Autonomy-compatible control plane** | After one-time setup by a person, an agent or its backend creates, runs, pauses, forks, snapshots and deletes Boxes with no approval per action. Command timeouts and a limit on running Boxes per plan (10, 50 or 200) set the bounds ([limits](https://cubicle.sh/docs/limits/)) |
| **M2M integration surface** | HTTP API with an OpenAPI 3.1 spec, TypeScript SDK, CLI for macOS and Linux, `llms.txt` and `llms-full.txt` |
| **Identity / delegation** | **Honest boundaries:** API keys belong to an organization, not to an individual agent, and a write key has root access in every Box of that organization. There is no automatic spending cap ([terms](https://cubicle.sh/terms/)) and no documented way to restrict which sites a Box can reach. Sign-up, payment method and key creation need a person. The platform is closed source |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Box** | Linux virtual machine with its own kernel, persistent disk and passwordless `sudo` |
| **Exec** | Runs a command and returns stdout, stderr and exit code, with timeouts, streaming and idempotency keys |
| **Fork** | Copies a running Box with its memory and disk at the same size. Commands and file transfers in progress on the source end unless memory is left out |
| **Snapshot / Restore** | Saves a Box at a point in time, with memory by default when it is running, to restore in place or start new Boxes from |
| **Pause / Wake** | Saves memory and stops compute billing. Automatic pause is off by default and set with `pauseOnIdleSeconds`; a command sent with `wake: true` starts the Box again |
| **Desktop** | 1920×1080 desktop with Chromium that an agent drives through commands and a person can open in the browser |
| **Preview** | Token-protected HTTPS URL for a web server running in a Box |
| **Environment** | Named set of variables and secrets attached to a Box, with optional credential injection outside the Box |

---

## Autonomy Model

1. A person signs up, adds a payment method and creates an organization API key (one time).
2. The agent's backend creates a Box for the task, from a base image or a snapshot.
3. The agent runs commands and reads and writes files. The backend holds the API key, so the agent does not need to see it.
4. Before a risky step the backend takes a snapshot, or forks the Box to try several fixes in parallel.
5. Between turns the Box pauses after the idle time that was set. The next command, sent with `wake: true`, resumes it.
6. The backend deletes the Box when the task ends. Running Boxes have no maximum lifetime, so the caller is responsible for cleanup.

---

## Identity and Delegation Model

- **Organization-scoped API keys**: keys have read or write scope and an optional expiry date. A write key has root access in every Box of the organization. Cubicle does not issue per-agent identities.
- **Connected app keys**: an owner or admin can connect an app with narrower permissions, such as only running commands. These keys last 90 days.
- **Approximating per-agent identity**: use one Box or one key per agent, plus labels.
- **Attribution**: command history is kept for 7 days and members of the organization can read it. A customer-facing audit log is not published.
- **Secrets**: values in an environment are readable inside the Box by default. An optional proxy keeps the real key outside the Box and adds it only to matching HTTPS requests. The proxy controls credentials, not where a Box can connect.
- **Spending**: there is no automatic spending cap.

Sources: [keys](https://cubicle.sh/docs/authentication/), [app permissions](https://cubicle.sh/docs/api/authentication/), [environments](https://cubicle.sh/docs/guides/environments/), [limits](https://cubicle.sh/docs/limits/), [terms](https://cubicle.sh/terms/)

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **HTTP API** | `https://api.cubicle.sh/v1` (`Authorization: Bearer cbk_...`), [OpenAPI 3.1 spec](https://cubicle.sh/docs/openapi.json) |
| **TypeScript SDK** | `npm install @cubicle-hq/sdk` ([docs](https://cubicle.sh/docs/sdk/)) |
| **CLI** | `cubicle` for macOS and Linux ([quickstart](https://cubicle.sh/docs/quickstart/)) |
| **Machine-readable docs** | https://cubicle.sh/docs/llms.txt and https://cubicle.sh/docs/llms-full.txt |

---

## Human-in-the-Loop Support

A person handles sign-up, payment and key creation. While an agent works on a desktop Box, a person can open the same screen in the dashboard and use the mouse and keyboard, for example to complete a login. Previews let a person try a web app the agent is building. Cubicle does not document a built-in approval gate; the calling agent harness must provide one if needed.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic cloud VM (for example Hetzner Cloud)** | Built as a server that stays on and billed even when powered off. Has no built-in way to copy a running machine with its memory, or to pause between model calls and carry on with the same processes |
| **Plain Docker containers** | Share the host kernel by default, and leave lifecycle, pausing, copying and credential handling to the operator |

---

## Use Cases

- **Coding agents** — clone a repository, install its dependencies and run its tests in a separate machine
- **Parallel attempts** — fork a Box at the point of failure and let several agents try different fixes
- **Long tasks with waits** — pause while waiting for a model or a person, then continue with the same processes
- **Computer use** — let an agent operate a real desktop and browser while a person watches or takes over
