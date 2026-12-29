# GPYou Agent Computers

> **"A Linux desktop for your agent."**

| | |
|---|---|
| **Website** | https://gpyou.ai/computers |
| **Docs** | https://gpyou.ai/guides/linux-desktop-for-ai-agents-mcp |
| **GitHub** | No public desktop repository. Commercial, closed-source service. |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **Latest-month signal** | Checked 2026-12-28. The [desktop guide](https://gpyou.ai/guides/linux-desktop-for-ai-agents-mcp) and [MCP guide](https://gpyou.ai/mcp) returned HTTP 200. |
| **Verified at** | 2026-12-28 |

Submitted by GPYou, which has a financial interest in the service. This entry covers the desktop only.

## Official Website

https://gpyou.ai/computers

## Official Repo

The hosted desktop implementation is closed source. See the [public documentation](https://gpyou.ai/docs).

## How to Use (Agent Onboarding)

**Interaction pattern:** Streamable HTTP MCP with an owner-provisioned desktop and sandbox key.

**Quickest verified path:** In Agents → Computers, the owner selects a sandbox key and creates a computer. Connect an MCP client to https://app.gpyou.ai/mcp using the sandbox key as a bearer token. Ask the agent to take a screenshot with the `desktop` tool.

⚠️ An owner must configure access first. Check the [setup guide](https://gpyou.ai/guides/linux-desktop-for-ai-agents-mcp) for network access, billing and client configuration.

## Agent Skills

**Status:** ⚠️ No dedicated desktop skill is documented.

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | Hosted service with [connection documentation](https://gpyou.ai/mcp) |
| **Endpoint** | https://app.gpyou.ai/mcp |
| **Transport** | Streamable HTTP |
| **Authentication** | Sandbox bearer key for desktop access. Public lookups alone cannot control a computer. |
| **Compatible Clients** | Claude Code, Cursor and other Streamable HTTP MCP clients |

## What It Does

An agent operates an Ubuntu desktop through screenshots, mouse and keyboard events, browser actions and terminal commands. The owner can watch and take over the same screen without moving the task into a new session.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| Agent-first positioning | The [product page](https://gpyou.ai/computers) offers a desktop for agents to operate. |
| Agent-specific primitive | One [desktop tool](https://gpyou.ai/guides/linux-desktop-for-ai-agents-mcp) combines screen observations and input actions on a shared session. |
| Autonomy-compatible control plane | After setup the agent can repeat actions without approval at each step. [Automatic pause](https://gpyou.ai/computers) bounds the run. |
| Machine-to-machine integration | A client calls the desktop tool over [Streamable HTTP MCP](https://gpyou.ai/mcp). |
| Identity and limits | The [sandbox key](https://gpyou.ai/computers) sets a shared monthly spending limit. When agents share a key it cannot attribute individual actions to them. |

## Primary Primitives

| Primitive | Function |
|---|---|
| Computer | Holds the working screen, files and running processes. |
| `desktop` | Returns a screenshot or performs an input action. |
| Sandbox key | Delegates desktop access and groups spending under a monthly limit. |

## Autonomy Model

1. The owner chooses resources, network access and a key, then starts the computer.
2. The agent inspects a screenshot, performs an action and checks the result.
3. The owner can intervene or pause. The computer automatically pauses after 24 hours of continuous operation or when the key reaches its monthly cap.
4. Pausing stops programs. Files outside `/tmp` remain for seven days by default.

## Identity and Delegation Model

- The owner provisions the computer and grants access through a sandbox key.
- Computers using one key share its UTC monthly budget. A shared key does not identify which agent performed an action.
- Mailbox access uses separate credentials and a separate MCP connection.

## Protocol Surface

| Interface | Role |
|---|---|
| Streamable HTTP MCP | Agent observation and control of the running desktop. |
| Browser dashboard | Owner setup, live observation, intervention and pause. |

## Human-in-the-Loop Support

Open Live view and select Take control to use the keyboard and mouse. Press Esc to return control to the agent in the same session.

## Why Generic Alternatives Do Not Qualify

| Alternative | Boundary |
|---|---|
| [noVNC](https://novnc.com/info.html) | A browser VNC client displays a remote screen. By itself it provides neither an agent computer with a spending cap nor an MCP tool for observing and acting on it. |

## Use Cases

- Reproduce a browser bug and let a developer inspect the exact state where it occurred.
- Run a local web application in a terminal and check its rendered interface in Chromium.
