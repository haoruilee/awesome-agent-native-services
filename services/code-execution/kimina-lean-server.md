# Kimina Lean Server

> **"Check Lean 4 code at scale"**

| | |
|---|---|
| **Website** | https://github.com/project-numina/kimina-lean-server |
| **Docs** | https://github.com/project-numina/kimina-lean-server#readme |
| **GitHub** | https://github.com/project-numina/kimina-lean-server |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/project-numina/kimina-lean-server?style=social)](https://github.com/project-numina/kimina-lean-server) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **License** | MIT |
| **URL onboarding** | ⚠️ Self-hosted FastAPI/Docker service; requires local or server deployment of the Lean 4 REPL backend. |
| **Latest-month signal** | Verified 2026-12-24: [GitHub repository](https://github.com/project-numina/kimina-lean-server) (228 stars, MIT) and [PyPI `kimina-client` 0.2.1](https://pypi.org/project/kimina-client/) returned HTTP 200. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://github.com/project-numina/kimina-lean-server

Built by Project Numina (https://projectnumina.ai/) alongside the Kimina-Prover ecosystem.

---

## Official Repo

https://github.com/project-numina/kimina-lean-server (MIT; Python client SDK on PyPI as [`kimina-client`](https://pypi.org/project/kimina-client/))

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Self-hosted HTTP Verification Server (FastAPI) + Python Client SDK` (⚠️ local/server setup required)

Run the server locally or via Docker with a pre-built Lean 4 / Mathlib environment, then send batch verification requests from an agent or RL rollout loop using `kimina-client`:

```bash
pip install kimina-client
```

```python
from kimina_client import KiminaClient

client = KiminaClient(api_url="http://localhost:8000")
result = client.check([{"id": "thm-1", "custom_id": "thm-1", "code": "theorem t : 1 + 1 = 2 := rfl"}])
```

---

## Agent Skills

**Status:** ⚠️ Not published

Agents integrate via the FastAPI HTTP endpoints or the `kimina-client` Python SDK.

---

## MCP

**Status:** ⚠️ Not published natively

Exposes a FastAPI HTTP verification API and `kimina-client` Python SDK; MCP hosts interact via thin local tool wrappers or CLI/Python execution.

---

## What It Does

Kimina Lean Server wraps the Lean 4 REPL behind a parallelized FastAPI verification server with multi-process worker management and LRU caching of compiled Lean imports (such as Mathlib). Instead of spawning a cold `lake` or `lean` process for every candidate proof an agent generates, agents and proof-search harnesses dispatch batches of Lean 4 snippets over HTTP and receive structured kernel diagnostics, error positions, `sorry` checks, and pass/fail verdicts at high throughput.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Built by Project Numina specifically to verify AI-generated Lean 4 proofs at scale for theorem-proving agents and RL training/inference loops (*"Check Lean 4 code at scale"* — https://github.com/project-numina/kimina-lean-server). |
| **Agent-specific primitive** | Parallel batch Lean 4 verification over pooled REPL processes with LRU import header caching and structured per-snippet compiler feedback (`verify` / `check` endpoints). |
| **Autonomy-compatible control plane** | Once the server is running, autonomous proving agents submit thousands of candidate proofs with per-request timeouts, worker-pool caps, and memory limits without human intervention. |
| **M2M integration surface** | FastAPI HTTP JSON API, Docker deployment, and typed Python client SDK (`kimina-client` on PyPI). |
| **Identity / delegation** | Self-hosted execution server with optional bearer API key configuration (`LEAN_SERVER_API_KEY`); no multi-tenant cloud identity or external account delegation. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Pooled Lean REPL Workers** | Managed pool of persistent Lean 4 REPL processes avoiding cold Mathlib startup on each check |
| **LRU Header / Import Cache** | Reuses warm environments for shared `import Mathlib` prefixes across candidate proofs |
| **Batch Proof Verification** | Accepts arrays of candidate Lean 4 snippets with custom IDs and per-check timeouts, returning structured JSON diagnostics |
| **Typed Python Client (`kimina-client`)** | Sync/async Python client handling batching, retries, and response parsing for agent loops |

---

## Autonomy Model

1. Operator deploys Kimina Lean Server (Docker or local FastAPI) with the desired Lean 4 / Mathlib toolchain.
2. Theorem-proving agent generates candidate proofs or tactic completions and submits them in parallel batches via `kimina-client` or HTTP.
3. Server dispatches snippets across warm REPL workers with hard timeouts and returns structured kernel errors, warnings, and `sorry` detection.
4. Agent filters verified proofs or feeds compiler error messages back into its next proof-search iteration.

---

## Identity and Delegation Model

- Runs inside operator-controlled infrastructure (local machine, GPU cluster, or private container network) with optional static bearer-token protection.
- **Honest boundaries:** Self-hosted software rather than a managed multi-tenant cloud service; no per-agent RBAC or audit-log service beyond HTTP server logs; operators are responsible for container/network isolation when verifying untrusted Lean metaprograms.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **HTTP API** | FastAPI JSON verification endpoints with configurable worker concurrency and timeouts |
| **Python SDK** | `kimina-client` (`0.2.1` on PyPI) |
| **Container Runtime** | Docker image and `docker-compose` deployment in the official repository |

---

## Human-in-the-Loop Support

- Designed primarily for headless automated proof verification and RL rollouts; human mathematicians inspect only the verified Lean 4 proof artifacts produced by the agent.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Running `lake build` per candidate proof** | Re-parses heavy Mathlib imports on every attempt, making parallel multi-candidate agent proof search orders of magnitude too slow. |
| **General Python/JS code sandboxes** | Lack pooled Lean 4 REPL management, Mathlib header caching, and structured Lean kernel/sorry diagnostics. |

---

## Use Cases

- Serving as the fast formal-verification oracle for multi-agent or best-of-N Lean 4 theorem-proving pipelines.
- Powering reinforcement-learning and test-time-scaling rollouts over Mathlib and Olympiad benchmarks.
