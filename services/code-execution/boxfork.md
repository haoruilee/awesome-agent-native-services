# boxfork

> **"A sandbox for each agent. Fork it like a file."**

| | |
|---|---|
| **Website** | https://boxfork.dev |
| **Docs** | https://boxfork.dev/start/quickstart/ |
| **GitHub** | https://github.com/mvplab-ai/boxfork |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/mvplab-ai/boxfork?style=social)](https://github.com/mvplab-ai/boxfork) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **License** | Apache-2.0 |
| **Maturity** | ⚠️ Early. First public release v0.1.0 on 2026-12-06, latest v0.1.1. No outside security review yet. README: **"boxfork is new. The first release was on 6 December 2026."** |
| **Latest-month signal** | Checked 2026-12-08 (PT): [repo metadata](https://api.github.com/repos/mvplab-ai/boxfork) pushed 2026-12-09T01:36:09Z, default branch `main`, Apache-2.0, not archived. [Release v0.1.1](https://github.com/mvplab-ai/boxfork/releases/tag/v0.1.1) published 2026-12-07T05:46:54Z. [PyPI `boxfork`](https://pypi.org/project/boxfork/) is 0.1.1. [boxfork.dev](https://boxfork.dev/) HTTP 200. |
| **Verified at** | 2026-12-08 |
| **Disclosure** | Submitted on behalf of the author, Deep Mehta. |

---

## Official Website

https://boxfork.dev

Homepage headline: **"A sandbox for each agent. Fork it like a file."** Meta description: "The open-source AI sandbox for agents. CPU and GPU sandboxes that you can snapshot and fork, on your own machine."

---

## Official Repo

https://github.com/mvplab-ai/boxfork

README lead: **"The open-source sandbox for AI agents."** The repo holds the daemon and CLI (one Go binary), the Python and TypeScript SDKs (`sdk/`), the MCP server (`boxfork mcp`), and a Kubernetes operator with a Helm chart (`operator/`).

---

## How to Use (Agent Onboarding)

**Interaction pattern:** self-hosted daemon + MCP (stdio) / SDK / CLI

There is no one-sentence join document. A person provides a Linux machine or VM and installs the daemon as root. The installer sets up gVisor. Then an agent connects over MCP, or a program uses the SDK.

**Quickest verified path:**

```bash
curl -fsSL https://github.com/mvplab-ai/boxfork/releases/latest/download/install.sh | sudo sh
claude mcp add boxfork -- boxfork mcp
```

Python SDK, from the [README](https://github.com/mvplab-ai/boxfork#readme):

```python
from boxfork import Sandbox

with Sandbox.create("python:3.12") as sbx:
    sbx.files.write("/work/hello.py", "print('hello')")
    print(sbx.run("python3 /work/hello.py").stdout)
    copies = sbx.fork(2)          # two sandboxes with the same files
```

⚠️ Not a one-sentence join: the agent needs the binary and a running daemon on a machine that someone provides.

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search boxfork`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available — `boxfork mcp` (built into the binary)

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/mvplab-ai/boxfork/blob/main/docs/reference/mcp-and-tools.md |
| **Transport** | stdio (JSON-RPC 2.0, one message per line) |
| **Tools** | 10: `sandbox_create`, `sandbox_exec`, `sandbox_read_file`, `sandbox_write_file`, `sandbox_snapshot`, `sandbox_fork`, `sandbox_reset`, `sandbox_list`, `sandbox_kill`, `gpu_list` |
| **Compatible Clients** | Claude Code (`claude mcp add boxfork -- boxfork mcp`), Cursor, any MCP client that starts a stdio command |

---

## What It Does

boxfork is one Go binary that turns a Linux machine into a sandbox service for AI agents. Each sandbox is a container that runs under [gVisor](https://gvisor.dev), so it has a kernel of its own. The daemon is the only long-running process and keeps its state in one JSON file. There is no database, no account and no telemetry.

An agent can create a sandbox, run commands, read and write files, and then snapshot, fork or reset it. Fork makes copies with the same files, so an agent can try several solutions in parallel from one prepared state. Reset puts the files back in the same sandbox, for RL episodes. A snapshot or fork keeps files only, not memory or running processes. A sandbox can also get one whole NVIDIA GPU (`gpu=1`) through gVisor's nvproxy; this ran on one NVIDIA L4 on Google Cloud ([gcp.md](https://github.com/mvplab-ai/boxfork/blob/main/docs/gcp.md)).

The project's own numbers come from a slow arm64 test VM and are for comparing paths, not for predicting a real server: create 139 ms cold and 1.5 ms from a warm pool, a command about 4 ms, reset 64 ms from a snapshot pool.

**Distinct from catalog peers:**

| Peer | Difference |
|---|---|
| [E2B](e2b.md) | Hosted sandboxes. boxfork runs on a machine you own |
| [forkd](forkd.md) | Also gVisor by default; forkd's design point is copy-on-write memory fork. boxfork's fork copies files, not memory |
| [Dormice](dormice.md) | Cheap-idle E2B-compatible daemon. boxfork is not E2B-compatible; it ships its own SDKs and an MCP server |

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage: **"A sandbox for each agent. Fork it like a file."** and "The open-source AI sandbox for agents." — [boxfork.dev](https://boxfork.dev). README: "An AI agent writes code, and then it must run that code. With boxfork, the agent gets an isolated Linux sandbox for that code, on a machine that you own." — [README](https://github.com/mvplab-ai/boxfork#readme) |
| **Agent-specific primitive** | Snapshot, fork and reset as agent tools; an MCP session sandbox that is created on the first call and removed when the agent disconnects; idle timeout for managed sandboxes (default 30m) — [mcp-and-tools.md](https://github.com/mvplab-ai/boxfork/blob/main/docs/reference/mcp-and-tools.md) |
| **Autonomy-compatible control plane** | After a person installs the daemon, an agent creates, runs, snapshots, forks, resets and kills sandboxes over MCP, the tool kit or the HTTP API with no UI. Operator bounds: `--max-timeout`, `--max-sandboxes`, `--max-pooled`, per-sandbox `network: false` — [configuration.md](https://github.com/mvplab-ai/boxfork/blob/main/docs/reference/configuration.md) |
| **M2M integration surface** | HTTP API (`/v1/...`, `GET /v1/tools`, `POST /v1/tools/{name}`), `boxfork mcp` (stdio), Python SDK (`pip install boxfork`), TypeScript SDK in the repo, CLI, Python tool kit with OpenAI, Anthropic and Gemini tool formats, Kubernetes operator and Helm chart |
| **Identity / delegation** | Weak, stated plainly: one API key for all clients, with no scopes, no users and no expiry, and no per-agent identity or audit record of which client made which request — [security.md](https://github.com/mvplab-ai/boxfork/blob/main/docs/security.md#what-is-not-protected). Per-agent attribution exists only at the MCP session level (the session tracks and kills the sandboxes it created) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Sandbox** | gVisor-isolated Linux container with commands, files, timeout and optional network |
| **Snapshot** | Saves the files of a sandbox as an image on the engine |
| **Fork** | N new sandboxes with the same files as the source |
| **Reset** | Puts a sandbox's files back to a snapshot, with the same sandbox ID |
| **Session sandbox** | An MCP session gets its own sandbox on its first call and cleans up its sandboxes on disconnect (unless `--keep`) |
| **Pools** | Pre-started sandboxes for plain images, and snapshot pools for fast reset |
| **GPU sandbox** | `gpu=1` gives one whole NVIDIA GPU, checked when the sandbox starts |

---

## Autonomy Model

```
Operator installs boxfork on a Linux machine (installer sets up gVisor)
    -> Agent app starts `boxfork mcp` (or a program uses the SDK / tool kit)
    -> First tool call creates the session sandbox
    -> Agent runs commands, writes files, snapshots a prepared state
    -> Agent forks N copies to try solutions in parallel, or resets for the next episode
    -> Idle timeout ends unused managed sandboxes; on disconnect the session kills its sandboxes
```

---

## Identity and Delegation Model

- **Caller auth:** one API key per daemon (`Authorization: Bearer` or `X-API-Key`), with no scopes, users or expiry.
- **No per-agent identity:** every key holder can act on every sandbox, snapshot, volume and pool.
- **No audit record:** the daemon does not record which client made which request.
- **Session scope:** an MCP session tracks the sandboxes it created and kills them at the end; this is cleanup, not access control.
- **Isolation boundary:** gVisor between a sandbox and the host kernel. Without gVisor a sandbox is a plain container and the daemon warns; `--isolation gvisor` makes it refuse instead.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| HTTP API | Daemon on `127.0.0.1:7070` by default; sandboxes, commands, files, snapshots, forks, pools |
| MCP | `boxfork mcp`, stdio JSON-RPC 2.0, 10 tools |
| Python SDK | `pip install boxfork` (threaded and asyncio clients) |
| TypeScript SDK | In the repo under `sdk/typescript` |
| Tool kit | `from boxfork import Toolkit`; tools in OpenAI, Anthropic and Gemini formats |
| CLI | `boxfork serve`, `boxfork exec`, `boxfork run <agent>` |
| Kubernetes | Operator and Helm chart under `operator/` |
| License | Apache-2.0 |

---

## Human-in-the-Loop Support

None on the data path. A person installs and configures the daemon and sets the operator limits. `boxfork run claude` (or `codex`) puts a coding agent in a sandbox with a copy of the current directory, and the person copies the work back out with `--out`.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Docker or Podman used directly** | No agent-facing lifecycle (snapshot, fork and reset shaped for agent loops), no MCP session that gives an agent its own sandbox and cleans it up, no tool kit for model tool calls. boxfork uses Docker or Podman as the engine under it |
| **gVisor (`runsc`) alone** | An isolation runtime, not a sandbox service with an API, SDKs or agent tools |
| **A plain VM per task** | Slow to start and no fork or reset primitive for parallel agent attempts |

---

## Use Cases

- **Coding agent off the laptop** — `boxfork run claude` gives the agent a sandbox with a copy of the directory
- **Parallel attempts** — prepare an environment once, then fork it so an agent tries several solutions
- **RL and evals** — reset a sandbox to a snapshot between episodes, with the same ID
- **GPU jobs for agents** — `gpu=1` for a sandbox with one whole NVIDIA GPU
