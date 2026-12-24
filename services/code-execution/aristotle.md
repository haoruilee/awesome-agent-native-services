# Harmonic Aristotle

> **"Aristotle: AI that formally verifies your code"**

| | |
|---|---|
| **Website** | https://www.harmonic.fun/aristotle/ |
| **Docs** | https://docs.harmonic.fun/overview |
| **GitHub** | https://github.com/harmonic-ai/aristotle |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/harmonic-ai/aristotle?style=social)](https://github.com/harmonic-ai/aristotle) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **License** | Proprietary hosted formal-verification service (`aristotlelib` client published on PyPI; public repo at `harmonic-ai/aristotle` carries no standard SPDX identifier) |
| **URL onboarding** | ⚠️ Guided via `docs.harmonic.fun/llms.txt` and `installation.md`, but requires a Harmonic Aristotle account (OAuth login via MCP or `aristotle login`). |
| **Latest-month signal** | Verified 2026-12-24: [Aristotle homepage](https://www.harmonic.fun/aristotle/), [overview docs](https://docs.harmonic.fun/overview), [MCP & CLI docs](https://docs.harmonic.fun/installation), [llms.txt](https://docs.harmonic.fun/llms.txt), and [PyPI `aristotlelib` 3.11.0](https://pypi.org/project/aristotlelib/) returned HTTP 200; `POST https://aristotle.harmonic.fun/mcp` returned HTTP 401 (OAuth-protected Streamable HTTP MCP); `harmonic-ai/aristotle` pushed `2026-12-22`. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://www.harmonic.fun/aristotle/

Documentation & machine-readable index: https://docs.harmonic.fun/overview · https://docs.harmonic.fun/llms.txt · https://docs.harmonic.fun/installation

---

## Official Repo

https://github.com/harmonic-ai/aristotle (PyPI client & CLI: [`aristotlelib`](https://pypi.org/project/aristotlelib/))

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Remote MCP (Streamable HTTP + OAuth) + CLI + Async Python SDK` (⚠️ account login required)

Connect an MCP host directly to `https://aristotle.harmonic.fun/mcp` and authorize once via OAuth (or paste the verification URL when running over SSH or in a cloud workspace), following https://docs.harmonic.fun/installation:

```bash
# CLI & Python SDK (aristotlelib >= 3)
uv tool install "aristotlelib>=3"
aristotle login
aristotle submit "Prove this FIFO never overflows" --project-dir ./my-design --wait
aristotle properties <project-id>
```

Every documentation page is also served as Markdown (append `.md` to any docs URL, or read https://docs.harmonic.fun/llms.txt).

---

## Agent Skills

**Status:** ⚠️ No official `SKILL.md` package published yet

Use https://docs.harmonic.fun/llms.txt and https://docs.harmonic.fun/installation.md for agent-readable setup and verification workflows.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Hosted Endpoint** | `https://aristotle.harmonic.fun/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth sign-in flow (supports browser approval or verification link for remote/SSH agents) |
| **Docs** | https://docs.harmonic.fun/installation |
| **Compatible Clients** | Claude, Claude Code, ChatGPT, Codex, Cursor, VS Code, and any Streamable HTTP MCP client |

---

## What It Does

Harmonic Aristotle is an automated formal-verification and theorem-proving service covering Lean 4 mathematics as well as C, C++, Rust, and Verilog verification. Coding and mathematical agents submit a project directory, Lean statements, or natural-language verification specifications to Aristotle via remote MCP, CLI, or the async `aristotlelib` SDK; Aristotle runs automated proof search, fills `sorry` stubs, checks formal properties, or surfaces counterexamples, and streams machine-checked verdicts and evidence back to the caller.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Official MCP & CLI docs open directly with *"Connect Aristotle to the AI assistant you already use, such as Claude, ChatGPT, Codex, or Cursor, and ask it to verify your code. Your assistant sends your project to Aristotle, starts the run, checks on it, and tells you what Aristotle proved and what it found."* (https://docs.harmonic.fun/installation.md) |
| **Agent-specific primitive** | Asynchronous formal-verification jobs (`projects`, `tasks`, `properties`, `questions`, `events`) that discharge Lean 4 theorems and software/hardware invariants with machine-checked evidence or counterexamples. |
| **Autonomy-compatible control plane** | After one-time OAuth or `aristotle login`, an agent submits projects, polls or streams verification events, inspects proved vs. disproved properties, and runs `aristotle ci` against `aristotle.toml` headlessly. |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://aristotle.harmonic.fun/mcp`), `aristotle` CLI, async Python SDK (`aristotlelib`), CI manifest (`aristotle.toml`), `.md` doc mirrors, and `docs.harmonic.fun/llms.txt`. |
| **Identity / delegation** | Authenticated per Aristotle user/organization account via OAuth or local CLI credentials; private enterprise deployments supported via `ARISTOTLE_WEB_URL`. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Verification Project & Tasks** | Managed asynchronous jobs bundling source files or Lean 4 modules with verification specifications |
| **Property Tracking** | Machine-readable property statuses (`aristotle properties <project-id>`) with formal proof evidence or counterexamples |
| **Clarifying Questions & Events** | Structured event stream and ambiguity queries (`questions`) surfaced during verification runs |
| **CI Manifest (`aristotle.toml`)** | Declarative property manifest checked in CI across Rust crates, C/C++, Verilog, and Lean statements |

---

## Autonomy Model

1. A human authorizes the Aristotle MCP connector or runs `aristotle login` once.
2. The agent submits a Lean 4 theorem file, specification, or codebase directory via MCP, CLI (`--wait`), or `aristotlelib`.
3. Aristotle executes automated proof search in the cloud, streaming live events and reporting proved properties, counterexamples, or open obligations.
4. The agent repairs code or proof statements based on machine-verified diagnostics and re-runs until all properties pass.

---

## Identity and Delegation Model

- Access is scoped to the authenticated Harmonic Aristotle account via OAuth (MCP) or stored OS credentials (`aristotle login`), with `ARISTOTLE_WEB_URL` supporting private enterprise deployments.
- **Honest boundaries:** Closed-weights proprietary hosted service; no zero-human signup or per-agent sub-key hierarchy documented publicly; verification results cover the formal properties specified rather than unstated runtime assumptions.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | Hosted Streamable HTTP at `https://aristotle.harmonic.fun/mcp` (OAuth) |
| **CLI** | `aristotle` (`uv tool install "aristotlelib>=3"`) — `login`, `submit`, `properties`, `ci`, `delete` |
| **Python SDK** | Async `aristotlelib` (`3.11.0` on PyPI) — projects, tasks, questions, events, errors |
| **Agent Docs** | https://docs.harmonic.fun/llms.txt and `.md` on every docs route |

---

## Human-in-the-Loop Support

- One-time OAuth browser approval (or pasted verification link for remote/SSH sessions) establishes credentials.
- Verification properties and evidence are inspectable both in the terminal/MCP response and in the Aristotle web app.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General code-execution sandboxes** | Run unit tests and sample inputs rather than machine-checked formal proofs across all inputs or Lean 4 theorems. |
| **Unverified LLM math chat** | Generates plausible-looking proofs with no formal proof-assistant kernel checking every step or returning formal counterexamples. |

---

## Use Cases

- Automating Lean 4 theorem formalization and `sorry` stub discharge from Claude Code, Cursor, or Codex.
- Formally verifying memory safety, bounds invariants, and algorithmic correctness in C, C++, Rust, and Verilog during agentic coding loops and CI pipelines.
