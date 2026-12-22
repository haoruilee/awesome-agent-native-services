# StaticBox

> **"A real browser for your AI agent."**

| | |
|---|---|
| **Website** | https://staticbox.co |
| **Docs** | https://staticbox.co/docs |
| **GitHub** | https://github.com/staticbox-co/staticbox |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution](README.md) |
| **License** | Hosted commercial service. The client repository (skills, plugins, examples) is MIT. |
| **Pricing** | https://staticbox.co/pricing |
| **Verified at** | 2026-12-22 |
| **URL onboarding** | ⭐ https://staticbox.co/agents.md |
| **Disclosure** | [Proposed by the maintainer of StaticBox](https://github.com/haoruilee/awesome-agent-native-services/issues/435). |

---

## Official Website

https://staticbox.co

---

## Official Repo

https://github.com/staticbox-co/staticbox

The repository holds the Agent Skills, the client plugins, the MCP registry manifest and CI examples. The browser service itself is hosted and closed source.

---

## ⭐ How to Use (Agent Onboarding)

**Interaction pattern:** URL Onboarding

```
Read https://staticbox.co/agents.md and follow the instructions.
```

The agent makes one call to `POST https://staticbox.co/api/start` and receives an API key, the address of its own browser, and a private claim link for its owner. No account, email or card is needed for that call.

⚠️ An unclaimed box runs as a guest for five minutes. The owner opens the claim link and confirms an email address to continue the free trial with the same key. After the trial the box needs a paid plan.

MCP clients can connect without a key. A person approves the connection once in the browser:

```bash
claude mcp add --scope user --transport http staticbox https://staticbox.co/mcp
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add staticbox-co/staticbox --skill staticbox
```

| Skill | What It Teaches the Agent |
|---|---|
| [`staticbox`](https://github.com/staticbox-co/staticbox/tree/main/skills/staticbox) | Get a browser, open and act on pages, sign in with saved logins, and hand the browser to a person and take it back |
| [`staticbox-staging-checks`](https://github.com/staticbox-co/staticbox/tree/main/skills/staticbox-staging-checks) | Check authorized staging pages through a separate read-only MCP endpoint |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/staticbox-co/staticbox ([`server.json`](https://github.com/staticbox-co/staticbox/blob/main/server.json)) |
| **Hosted endpoint** | `https://staticbox.co/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth with dynamic client registration, or a bearer key. Protected-resource metadata: https://staticbox.co/.well-known/oauth-protected-resource |
| **Registry** | Official MCP Registry: `co.staticbox/browser` |
| **Compatible Clients** | Claude Code, Claude Desktop, claude.ai, ChatGPT, Cursor, Codex, and other remote MCP clients |

---

## What It Does

StaticBox gives an agent its own cloud Chrome on a US home internet connection. The browser profile is kept between runs, so an agent can return to the same cookies, tabs and signed-in sites instead of starting from an empty browser each time.

The agent works from page snapshots that label every link, button and field with a reference it can act on. When a site needs a person, the agent hands over the live browser with a note, waits for the person to press Done, and carries on in the same session. Playwright and Puppeteer scripts can attach to the same browser over CDP.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "StaticBox: instructions for AI agents" and "StaticBox is your own always-on browser", addressed to the agent itself. [agents.md](https://staticbox.co/agents.md) |
| **Agent-specific primitive** | A browser the agent returns to with the same profile, snapshots with element references, saved logins the agent can use without seeing the password, and a handoff that a person ends with Done. [agents.md](https://staticbox.co/agents.md) |
| **Autonomy-compatible control plane** | The agent navigates, reads, clicks and types without a click from a person for each action. The guest limit, the trial, revocable keys and explicit owner authorization for wallet payments bound what it can do. [docs](https://staticbox.co/docs) |
| **M2M integration surface** | Remote MCP, REST, one-use CDP connection tickets for Playwright and Puppeteer, and an Agent Skill. [agents.md](https://staticbox.co/agents.md) |
| **Identity / delegation** | Keys are scoped to one box and can be revoked by the owner. MCP clients get their own key through OAuth. Boundaries are listed below. [docs](https://staticbox.co/docs) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Box** | One Chrome with its own profile, saved sessions and US home connection |
| **Snapshot reference** | A short label for each element on the page, used by click, type and select calls |
| **Saved login** | A login the box types for the agent. The agent sees the site and username, never the password |
| **Handoff** | A 60-minute link that opens the live browser for a person, with a note from the agent and a Done button |
| **CDP ticket** | A connection address for Playwright or Puppeteer that works once and expires after one minute |

---

## Autonomy Model

1. The agent reads `agents.md` and calls `/api/start`, or connects over MCP after one approval.
2. It opens a page and receives a snapshot with element references.
3. It acts on those references, then takes a new snapshot after the page changes.
4. If the site is signed out, it tries a saved login. If a person is needed, it creates a handoff and polls until the person is done.
5. It stops the browser or lets it sleep. A later run continues with the same profile.

---

## Identity and Delegation Model

- An API key belongs to one box. The owner can create separate keys and revoke them.
- MCP clients register dynamically and receive a key after the owner approves the connection.
- Each box has its own browser profile.
- Boundary: requests are attributed to a key, not to a cryptographic identity for each agent. Agents that share a key also share its access.
- Boundary: a key can act in any site the box is signed in to. There are no permissions per site.
- Boundary: one browser per box. Agents that need parallel, isolated sessions need separate boxes.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP at `https://staticbox.co/mcp`; read-only staging checks at `https://staticbox.co/staging/mcp` |
| REST API | Browser actions under `https://staticbox.co/api/browser/` with a bearer key |
| CDP | One-use tickets from `POST https://staticbox.co/api/cdp/ticket` for Playwright and Puppeteer |
| x402 | Optional USDC payment on Base for paid time, only with the owner's authorization |
| Docs for agents | https://staticbox.co/agents.md, https://staticbox.co/llms.txt, https://staticbox.co/skill.md |

---

## Human-in-the-Loop Support

The agent can pause for a first sign-in, a verification code or an approval. It sends a private link that opens the running browser on any device. The person finishes the step and presses Done, and the agent continues in the same tabs.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Headless browser started per run** | Starts with an empty profile, so each run signs in again. The application has to build session storage, handoff and key management itself. |
| **Remote desktop or cloud PC** | Built for a person at a screen. It has no page snapshots, element references or handoff an agent can poll. |

---

## Use Cases

- **Signed-in recurring work**: return to the same authorized account each run without a new sign-in.
- **Staging checks**: open a preview page, read console errors and failed requests, and take a screenshot.
- **Human sign-in, agent follow-through**: a person completes the sign-in step and the agent finishes the task in the same session.
