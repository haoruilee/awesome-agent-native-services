# LeanTab

> **"Let your AI agent use your real Chrome, as text instead of screenshots"**

| | |
|---|---|
| **Website** | https://alexanderestrella.github.io/leantab/ |
| **Docs** | https://github.com/AlexanderEstrella/leantab#readme |
| **GitHub** | https://github.com/AlexanderEstrella/leantab |
| **llms.txt** | https://github.com/AlexanderEstrella/leantab/blob/main/llms.txt |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution Services](README.md) |
| **URL Onboarding** | ⚠️ Not available: a person installs the Chrome extension and pairs it once |
| **License** | MIT |
| **Disclosure** | Submitted by the author of LeanTab |

---

## Official Website

https://alexanderestrella.github.io/leantab/

---

## Official Repo

https://github.com/AlexanderEstrella/leantab

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Local stdio MCP server plus a Chrome extension

⚠️ **Local setup required.** A person installs the Chrome extension and pairs it with the server once. There is no hosted URL for an agent to join. Requires Chrome 116 or newer and Node.js 18 or newer.

```
# MCP (Claude Code):
claude mcp add leantab -- npx -y leantab-mcp@latest

# Print the pairing code, then paste it into the extension popup:
npx leantab-mcp pair
```

Other MCP clients use the command `npx` with the args `["-y", "leantab-mcp@latest"]`. The extension is in the [Chrome Web Store](https://chromewebstore.google.com/detail/leantab/mcmogfmabkcikchocpcbdglfbhdimjce). After pairing, the person clicks "Allow LeanTab on all sites" in the popup.

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search leantab`.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/AlexanderEstrella/leantab |
| **Package** | npm `leantab-mcp`; official MCP Registry `io.github.AlexanderEstrella/leantab` |
| **Transport** | stdio |
| **Auth** | No account or API key; the server and the extension share a local pairing code |
| **Compatible Clients** | Claude Code, Claude Desktop, and other MCP clients that run stdio servers |

---

## What It Does

LeanTab is a Chrome extension plus a small local MCP server. Together they let an AI agent read and operate web pages in the Chrome the user already has open, with the user's logins and tabs. The agent gets a compact text view of the page with a ref for each control. Cross-origin and nested iframes are included in the same view.

The agent acts on those refs, and each action returns only the lines that changed. On long, link-heavy pages the text view can cost more tokens than a screenshot.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Quote: "Together they let an AI agent (Claude, or any MCP client) read and operate the web pages you choose, in your real Chrome." Source: https://github.com/AlexanderEstrella/leantab#readme |
| **Agent-specific primitive** | A text snapshot with a ref for each control, and actions on those refs that return a diff. Quote: "A ref from a page that has since changed is refused, never re-aimed at a different element." The output is a text map for a model; a person would use the page itself. Source: https://github.com/AlexanderEstrella/leantab#safety-model |
| **Autonomy-compatible control plane** | Local MCP server with no API key or account. After setup, an agent can read, act and check the result without a click per step. Limits: every connection must prove it holds the pairing code, the server listens on `127.0.0.1` only, and only http(s) pages can be opened. Uploads are off until the user lists allowed folders. Source: https://github.com/AlexanderEstrella/leantab#safety-model |
| **M2M integration surface** | MCP server over stdio. Tools include `snapshot`, `act`, `find`, `table`, `navigate`, `wait_for`, `tabs`, `upload` and `screenshot`. Source: https://github.com/AlexanderEstrella/leantab#tools |
| **Identity / delegation** | Partial. The agent has no identity of its own and acts as the signed-in user. Attribution is by local session and tab only, with no audit log or replay. See "Identity and Delegation Model". Source: https://github.com/AlexanderEstrella/leantab#safety-model |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Snapshot with refs** | `snapshot` returns the page as compact text, every frame included, with a ref for each control |
| **Action with diff** | `act` works on refs, can batch steps, and returns only the lines that changed |
| **Stale ref refusal** | A ref from a page that has since changed is refused |
| **Pinned tab** | Each agent session works in its own tab; commands on a tab run one at a time |
| **Find and table** | `find` searches every frame for text; `table` pages through a table as CSV or JSON |
| **Gated upload** | `upload` attaches a file from an allowed folder, by default after a click on Allow |

---

## Autonomy Model

1. A person installs the extension, adds the MCP server to their client and pairs the two once.
2. The agent opens a page with `navigate`, in its own pinned tab.
3. The agent calls `snapshot` and gets the page as text with refs.
4. The agent calls `act` on those refs, with one step or a batch.
5. LeanTab returns the lines that changed, and the agent checks the result from that diff.
6. If the page has changed and a ref is refused, the agent takes a new snapshot.

---

## Identity and Delegation Model

- LeanTab does not give the agent its own identity. The agent acts as the user, on sites where the user is signed in, and it can click things like Send, Pay or Delete.
- Attribution is by local session and tab only. There is no audit log or replay.
- Password, card and one-time-code fields are masked in text views. Detection is heuristic, and screenshots show whatever is on screen.
- Page text is marked as untrusted. That lowers the risk of prompt injection and does not remove it.
- Programs running under the user's own account on the computer can read the pairing code file.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Local stdio server, `npx -y leantab-mcp@latest` |
| Chrome extension | Runs in the user's Chrome and connects to the local server after pairing |

---

## Human-in-the-Loop Support

Partial. A person does the setup. File uploads are off until the person lists allowed folders. By default each upload then opens a window with the file and the destination site, and needs a click on Allow. The person can turn that click off for one trusted site or for all sites.

LeanTab has no approval step for ordinary clicks. The README tells people to use their AI client's tool-approval prompts for actions that matter.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Selenium WebDriver** | Built for people writing test scripts. It has no model-sized page view, no refs meant for a model, and no per-action diff |

---

## Use Cases

- **Forms inside iframes** - an agent fills a form in a cross-origin iframe and checks from the diff that it was saved.
- **Work in signed-in web apps** - an agent uses a site the person is already signed in to, in its own tab.
- **Reading big tables** - an agent pages through a long table as CSV.
