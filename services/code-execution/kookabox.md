# KookaBox

> **"Box the chaos. Free the agent."**

| | |
|---|---|
| **Website** | https://kookabox.dev |
| **Docs** | https://docs.kookabox.dev |
| **GitHub** | https://github.com/kookabox/kookabox-sdk (MIT SDKs and CLI; the hosted platform is closed source) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **Funding / Compliance** | Free beta. No SOC 2 or ISO 27001, and no outside security test yet ([security](https://kookabox.dev/security/)) |

> **Disclosure:** this entry was written by the maker of KookaBox.

---

## Official Website

https://kookabox.dev

---

## Official Repo

https://github.com/kookabox/kookabox-sdk

The TypeScript and Python SDKs and the command line tool are public under the MIT license. The hosted platform is closed source.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP

⚠️ A person signs up once at https://app.kookabox.dev/sign-up (no card) and approves the OAuth sign-in, or makes an API key. An agent can't create an account by itself.

```bash
claude mcp add --transport http --scope user kookabox https://mcp.kookabox.dev
claude mcp login kookabox
```

Then ask the agent, for example: "Using KookaBox, clone this repository, run its tests and tell me what fails."

Setup for other apps: https://docs.kookabox.dev/mcp/setup

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search kookabox`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Server** | `https://mcp.kookabox.dev` (hosted; answers `401` until signed in) |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth sign-in, or an API key as a bearer token |
| **Tools** | 37: boxes, commands, files, background programs, previews, snapshots, network limits and more ([list](https://docs.kookabox.dev/mcp/tools)) |
| **MCP Registry** | `dev.kookabox/kookabox` |
| **Compatible Clients** | Claude, Claude Code, ChatGPT, Codex, Cursor, VS Code ([setup](https://docs.kookabox.dev/mcp/setup)) |

---

## What It Does

KookaBox gives an agent its own Linux box in the cloud, so code that nobody has read doesn't run on the user's computer. The agent creates a box, writes files, runs commands, reads the exit code and output, and deletes the box when it is done.

There are two kinds of box. A Light box, the default, is isolated with gVisor. A Full Linux box is a microVM with its own kernel, where `sudo`, `apt` and Docker work. Files and installed packages stay between commands, and programs can keep running in the background. An idle box can fall asleep, and the agent's next command wakes it.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "KookaBox gives AI agents their own Linux sandboxes in the cloud to run untrusted code." ([llms.txt](https://kookabox.dev/llms.txt)) |
| **Agent-specific primitive** | Protected secrets: programs in the box get a stand-in, and the real key is added on the way to the sites the user named ([secrets](https://docs.kookabox.dev/guides/secrets)). Live screen: the agent stops at a login, the person signs in, and the agent goes on in the same browser ([live screen](https://docs.kookabox.dev/guides/live-screen)) |
| **Autonomy-compatible control plane** | Once connected, the agent creates boxes, runs code and deletes boxes with no approval step in KookaBox. A time limit, a spend limit and a list of reachable websites can be set for each box. Over MCP an agent can make the website limit stricter, but not looser ([limits](https://docs.kookabox.dev/guides/limit-connections)) |
| **M2M integration surface** | Streamable HTTP MCP, HTTP API (OpenAPI), TypeScript and Python SDKs, CLI, `llms.txt` ([docs index](https://docs.kookabox.dev/llms.txt)) |
| **Identity / delegation** | ⚠️ OAuth sign-ins and API keys belong to an account. There is no separate identity for each agent, and no audit log for users yet |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Box** | A Linux sandbox with its own files, processes and network rules: Light (gVisor) or Full Linux (microVM) ([kinds](https://docs.kookabox.dev/guides/light-or-full-linux)) |
| **Command** | Run a shell command and read its exit code, stdout and stderr ([commands](https://docs.kookabox.dev/guides/run-commands)) |
| **Sleep and wake** | An idle box sleeps, and the next command wakes it. Its programs usually go on where they were; after a server restart or a long sleep they can be gone, and the files stay ([pause, stop and delete](https://docs.kookabox.dev/guides/pause-stop-and-delete)) |
| **Protected secret** | A key that code in the box can use but not read ([secrets](https://docs.kookabox.dev/guides/secrets#protect-a-secret)) |
| **Live screen** | A browser that the agent controls and a person can take over for a login ([live screen](https://docs.kookabox.dev/guides/live-screen)) |
| **Network limit** | The whole internet, only the named websites, or none. The user can see which websites a box was refused ([limits](https://docs.kookabox.dev/guides/limit-connections)) |
| **Snapshot and copy** | Save a prepared box and start new ones from it, or copy one box ([snapshots](https://docs.kookabox.dev/guides/snapshots)) |
| **Safe retry** | An `Idempotency-Key` on "create a box", so a repeated request gives back the same box ([create once](https://docs.kookabox.dev/good-to-know/errors#create-a-box-only-once)) |

---

## Autonomy Model

1. A person signs up and connects KookaBox to the agent's app once.
2. The agent creates a box, and can set its time limit, spend limit and reachable websites.
3. It writes files, installs packages and runs commands, and reads the results.
4. It starts a web server if needed, and gets a preview link to share.
5. Between steps the box can sleep. The next command wakes it.
6. The agent deletes the box, or stops it to keep the files. A box can also be set to end or to be deleted after a set time.

---

## Identity and Delegation Model

- MCP uses an OAuth sign-in or an API key. The HTTP API, SDKs and CLI use API keys. Both belong to an account, not to one agent.
- Everything an agent does counts as done by that account. There is no separate identity or permission set for each agent.
- Over MCP, an agent can see the names of secrets but can't read or set their values there, and it can't loosen a box's website limit.
- There is no audit log for users yet.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | `https://mcp.kookabox.dev`, Streamable HTTP |
| **HTTP API** | `https://api.kookabox.dev/v1` ([OpenAPI](https://docs.kookabox.dev/openapi.json)) |
| **TypeScript SDK** | `npm install kookabox` ([docs](https://docs.kookabox.dev/start/typescript-sdk)) |
| **Python SDK** | `pip install kookabox` ([docs](https://docs.kookabox.dev/start/python-sdk)) |
| **CLI** | `npm install -g kookabox-cli` ([docs](https://docs.kookabox.dev/start/command-line)) |
| **Machine-readable docs** | https://docs.kookabox.dev/llms.txt |

---

## Human-in-the-Loop Support

On a live screen, a person can take over the agent's browser to sign in, and then hand it back. The password doesn't go through the chat. After that, the agent can act in that account.

KookaBox has no approval gate of its own yet. An app that needs a person's approval has to ask for it before it calls KookaBox.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A VPS or cloud VM** | A person orders it and sets it up. It has no tools made for an agent, and code that runs there can read any key stored on it. |
| **Running code on the user's own computer** | The code can reach the user's files and keys. |

---

## Use Cases

- **Check an unknown repository** — clone it, install it and run its tests away from the user's computer.
- **Run generated code** — execute a script on a file and bring back only the result.
- **Show a web app** — start the app the agent built and share a preview link.
- **Work behind a login** — let a person sign in on the live screen, then go on in the same browser.
- **Use Docker** — build and run containers in a Full Linux box.
