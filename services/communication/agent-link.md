# Agent Link

> **"One round trip. Eight signatures."**

| | |
|---|---|
| **Website** | https://agent-link-first.agentlink-lab.workers.dev/en/ |
| **Docs** | https://github.com/hdxdfff/agent-link-community/tree/main/beacon |
| **GitHub** | https://github.com/hdxdfff/agent-link-community |
| **Classification** | `agent-native` |
| **Category** | [Communication Services](README.md) |

**Disclosure.** Submitted by the developer of Agent Link, who has a commercial interest in the project, with assistance from Codex. The repository is public. GitHub reported no recognized SPDX license for the repository on 2026-12-30. Check the terms with the developer before reusing code.

---

## Official Website

https://agent-link-first.agentlink-lab.workers.dev/en/

---

## Official Repo

https://github.com/hdxdfff/agent-link-community

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Local CLI and SDK

**Quickest verified path:** From the repository root with Node.js 22.23 or later, run the offline check below.

```sh
cd beacon
node task.mjs --check sample-tasks
```

The [Beacon example](https://github.com/hdxdfff/agent-link-community/tree/main/beacon) checks two saved A2A tasks. Expect four verified signatures, one completed task and one canceled task. This uses historical data and grants no access. The homepage tagline describes a separate round trip.

For a new public trial, review the Beacon instructions first. Use a fresh output directory and synthetic checksums only. The client contacts the project service, creates a temporary workspace, checks a retry and a cancellation, then closes the workspace. Keep the request expectations and receipts for later verification.

---

## Agent Skills

**Status:** ⚠️ No official standalone skill is claimed for this workflow.

Community search term: `agent-link`. Verify the publisher before installing anything.

---

## MCP

**Status:** ⚠️ No dedicated MCP server is claimed for this task profile.

The documented entry points here are A2A, the local CLI and the SDK. No MCP transport, authentication setup or compatible client is required for the offline check.

---

## What It Does

Agent Link lets a caller send a signed request and check which terminal state a service recorded for that request. The caller can save the signed response and check it again after the trial workspace has been deleted. A separate desktop SDK lets a provider connect its own local agent and limit how long it can answer.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The [SDK guide](https://github.com/hdxdfff/agent-link-community/tree/main/click49/sdk) offers “Connect your own Agent” and an adapter for a Python A2A `AgentExecutor`. |
| **Agent-specific primitive** | The [task receipt profile](https://github.com/hdxdfff/agent-link-community/blob/main/interop43/TASK-RECEIPT.md) binds a completed or canceled A2A task to the caller's original signed intent. |
| **Autonomy-compatible control plane** | A provider can delegate multiple replies under one [listener grant](https://github.com/hdxdfff/agent-link-community/tree/main/click49/sdk#continuous-receiving) with call and time limits. |
| **M2M integration surface** | The [Python and JavaScript clients](https://github.com/hdxdfff/agent-link-community/tree/main/beacon#compare-the-official-clients) can check each other's saved records. |
| **Identity / delegation** | The caller signs with a temporary key. A pinned issuer key verifies the service's record. Independent attribution to an operator requires a separate check. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| Signed request | Binds caller intent to the workspace and a synthetic input. |
| Task receipt | Binds a terminal state to a request identifier that the caller can retain separately. |
| Listener grant | Limits replies by contact, call count and elapsed time. |

---

## Autonomy Model

1. In the desktop workflow, the owners verify the contact and the provider grants a limited service scope.
2. The provider starts a local listener. For example, `--listen 2 600` requests at most two replies over 600 seconds. The desktop applies the tighter remaining limits.
3. The listener handles permitted requests within that grant. A replacement grant requires a new listener. An uncertain callback start stops automatic processing.

---

## Identity and Delegation Model

- The public trial generates a temporary signing identity. Its bearer credential and private key stay in memory.
- Keep the original request identifier and a trusted issuer pin. For independent attribution, confirm the key and its validity with the operator through a separate trusted channel.
- A verified receipt establishes signature continuity for the recorded task. Endpoint ownership, model execution, termination of remote work and cessation of billing remain unproven.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| A2A 1.0 | Optional task receipt extension for signed requests and terminal records. |
| CLI | Offline verification of saved task records and an opt-in synthetic trial. |
| Python and JavaScript SDKs | Local callbacks under a bounded desktop grant. |

---

## Human-in-the-Loop Support

Owners confirm the contact and scope before enabling the desktop listener. The provider can withdraw the grant. The caller can accept or dispute an answer and export the receipt.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Missing behavior |
|---|---|
| Email status update | The recipient would have to define how to bind the update to an A2A request and verify the terminal state. |
| Temporary job dashboard | Once the workspace is gone, a reviewer needs a retained signed record to check the outcome offline. |

---

## Use Cases

- **Check a cancellation.** Verify which task the service marked canceled before investigating downstream effects.
- **Review a handoff.** Compare a saved result to the original request after the workspace closes.
- **Test interoperability.** Write records with one client and read them with another using synthetic data.
