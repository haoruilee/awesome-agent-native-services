# Pilot

> **"When your agent gets stuck, a person steps in"**

| | |
|---|---|
| **Website** | https://pilotapp.dev |
| **Docs** | https://pilotapp.dev/docs |
| **GitHub** | https://github.com/rozetyp/pilot |
| **Classification** | `agent-native` |
| **Category** | [Oversight & Approval Services](README.md) |
| **License** | MIT. The optional phone relay's server is closed source and hosted on pilotapp.dev |
| **Publisher** | rozetyp, the maintainer (maker disclosure in issue #525: free to self-host; a paid hosted version and a free-tier relay run on pilotapp.dev) |
| **Latest-month signal** | Checked 2026-12-21: GET https://pilotapp.dev, `/llms.txt`, `/docs/mcp`, `/docs/phone`, `/relay`, `/docs/security` and `/docs/limitations` returned HTTP 200. GitHub `rozetyp/pilot` returned HTTP 200, license MIT, last push 2026-12-20 (MCP server and phone rescues) |
| **Verified at** | 2026-12-21 |

---

## Official Website

https://pilotapp.dev

Checked 2026-12-21: the homepage heading is "When your agent gets stuck, a person steps in". `/llms.txt` opens: "Pilot is open-source human handoff for AI browser agents."

---

## Official Repo

https://github.com/rozetyp/pilot

The server (`server.js`), the one-file Node SDK (`sdk.js`), the Browser Use plugin (`browser_use_plugin.py`), the MCP server (`mcp.js`) and the rescue page are in this repository under MIT.

---

## How to Use (Agent Onboarding)

> **Partial, with local setup: a coding agent can read one page and run the setup itself, but Pilot runs on the developer's own machine (local SDK/server setup), and a person restarts the agent's client to load it. Self-hosted Pilot needs no account; a separate paid hosted service exists at https://pilotapp.dev/hosted.**

**One-sentence instruction:**

```
Read https://pilotapp.dev/docs/mcp and follow its "Set it up" steps to add Pilot and Playwright MCP.
```

**Interaction pattern:** `URL Onboarding` ⚠️ partial (local SDK/server setup).

People still have to do these things:
- Approve the setup commands and restart the MCP client so it loads the two new servers.
- Have Node.js 18 or later and Chrome or Chromium on the machine.
- Be reachable when the agent asks: open the rescue link and fix the page. For links on a phone, run `node mcp.js pair` in a terminal once, subscribe to the topic it prints in the ntfy app, and press Enter for the test notification.
- Keep the computer awake and online while the agent runs.

The setup the page describes, for Claude Code (other clients take the same two entries as JSON):

```bash
git clone https://github.com/rozetyp/pilot && cd pilot
npm install --omit=dev
claude mcp add --scope user pilot -- node "$PWD/mcp.js"
claude mcp add --scope user playwright -- npx @playwright/mcp@latest --config "$PWD/playwright-mcp.json"
```

`playwright-mcp.json` opens Chrome's debugging port 9333 so Pilot can attach to the browser the agent already drives.

SDK, for Puppeteer (Playwright passes `{ cdpUrl }`, since it doesn't expose the browser's CDP address; plain HTTP agents use the API):

```js
const pilot = require("./sdk")("http://localhost:3001");   // after `npm start`
const result = await pilot.rescue(page, "Log in and approve the 2FA prompt");
```

---

## Agent Skills

**Status:** ⚠️ Not yet published. The MCP server sends instructions telling the agent when to call `request_human_help` instead of asking the user for passwords or codes in the chat.

Search community skills: `npx clawhub@latest search pilot`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available (local stdio server in the repository)

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/rozetyp/pilot/blob/main/mcp.js |
| **Registry** | None yet: install from the repository (npm and the MCP Registry are not used) |
| **Transport** | stdio |
| **Tools** | `request_human_help(reason, page_url, cdp_url?)` returns a rescue link and an id; `wait_for_human(id, seconds?)` waits up to 30 seconds per call (25 by default) and reports solved, unsolvable with the person's note, not yet opened, or expired |
| **Compatible Clients** | Claude Code (`claude mcp add`); Cursor, Claude Desktop and other MCP clients through the documented JSON config |
| **Browser** | Attaches over CDP to the browser a browser MCP already drives (Playwright MCP or Chrome DevTools MCP with port 9333), or to a cloud browser's `wss://` address |

---

## What It Does

Pilot lets a browser agent hand a live page to a person when it reaches something it can't or shouldn't do alone: a login, a 2FA code, a CAPTCHA, or a check before an irreversible step. The agent calls `rescue(page, reason)` (SDK) or `request_human_help` (MCP). Pilot attaches to the agent's own browser session over the Chrome DevTools Protocol, streams it to a signed link, and relays the person's taps, keys, scrolling and drags into that browser.

The link goes wherever the developer chose: the agent's reply, a Slack or Discord webhook, Telegram, ntfy push to a paired phone, or a callback in the developer's code. The person fixes the page and presses Done, or "Can't solve" with a note. The agent gets a structured result and continues in the same browser, with the session state the person left behind.

Rescue links normally build on the developer's own server address. For the MCP server, `node mcp.js pair` adds phone delivery: links then go through a relay on pilotapp.dev (one outgoing connection from the developer's computer), free for 25 solved rescues per computer per month. The relay can be turned off (`PILOT_RELAY=off` uses a Cloudflare quick tunnel instead) or replaced by the developer's own domain.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Pilot is open-source human handoff for AI browser agents." ([pilotapp.dev/llms.txt](https://pilotapp.dev/llms.txt)). README: "Human in the loop for AI browser agents." ([github.com/rozetyp/pilot](https://github.com/rozetyp/pilot)) |
| **Agent-specific primitive** | Agent-initiated pause and resume of its own live browser session: `rescue(page, reason)` / `request_human_help` + `wait_for_human`, returning `{ solved: true }` or `{ solved: false, error: "unsolvable", message: "<the person's note>" }` (also `timeout`, `browser_died`, `session_lost`) into the agent loop (SDK; the MCP tools report the same outcomes as text). A Browser Use action (`request_human_help`) that the agent invokes on its own |
| **Autonomy-compatible control plane** | The agent runs on its own and asks only at the points it chooses. Constraints: links are HMAC-signed and can be opened for 10 minutes; once opened, the person controls the tab until they press Done or "Can't solve" or the rescue ends; the SDK times out (10 minutes by default); the server drops a rescue after 30 minutes; `PILOT_API_KEY` gates session creation; without a key only local, non-forwarded requests can start a rescue |
| **M2M integration surface** | Local stdio MCP server, one-file Node SDK, Python plugin for Browser Use, HTTP API (`POST /sessions`, `GET /sessions/:id`, `DELETE /sessions/:id`); see the [API reference](https://pilotapp.dev/docs/api-reference) |
| **Identity / delegation** | Not per-agent: one server-wide API key when self-hosted (the MCP server generates its own when it has a public address), an account API key on the hosted service, and a per-rescue key for the person's page. See the boundaries below |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`rescue(page, reason)`** | SDK call: attaches to the page's browser, sends the link, polls until the person finishes, returns a structured result. The SDK call never throws |
| **`request_human_help` / `wait_for_human`** | MCP tools: return a link and an id at once, then wait in short calls so client tool timeouts don't cut the rescue short |
| **Rescue page** | Live JPEG view of the agent's tab with the agent's request on top; click, type, scroll, drag (for slider CAPTCHAs), navigate; Done or "Can't solve" with a note. Works on a phone |
| **Result** | `solved`, or `unsolvable` with the person's note, or `timeout` / `browser_died` / `session_lost`: an object from the SDK, a text answer from the MCP tools |
| **Phone pairing** | `node mcp.js pair` generates an ntfy topic and sends a test notification once the person subscribes to it; then each rescue sends a push that opens the link |

---

## Autonomy Model

1. The agent works in its browser without Pilot until it hits a login, a code, a CAPTCHA or a step it shouldn't take alone.
2. It calls `rescue()` or `request_human_help` with what it needs and the page.
3. Pilot attaches to that tab over CDP and returns a signed link; the link is delivered to the developer's chosen channel.
4. The agent waits (`rescue()` polls; MCP agents call `wait_for_human` repeatedly).
5. The person fixes the page and presses Done or "Can't solve". The agent receives the result, looks at the page again, and continues or reports the person's note.
6. If nobody opens the link within 10 minutes, `wait_for_human` says so and the agent can ask again.

---

## Identity and Delegation Model

- Self-hosted Pilot has one server-wide API key (`PILOT_API_KEY`) for the agent side. There is no per-agent identity or delegated credential.
- Each rescue has its own key for the person's page, handed out when the signed link is opened. Sessions are attributed by session id; to anyone without either key a session id doesn't exist.
- A rescue link is a bearer credential while it is valid: it isn't single-use or tied to a device, so it must go to a private channel. It is also printed to the server's console.
- There is no audit log beyond the server log, which records each rescue's request and the number of actions, not what was typed. Sessions live in memory; a restart ends open rescues.
- With phone rescues through the relay, the page's images, what the person types and the rescue link pass through pilotapp.dev, which could technically send input too. Per Pilot's docs, the relay forwards that traffic without storing it, logs link opens with time and IP address, and stores a count of solved rescues per computer under a hash of the computer's key. The relay server is closed source, so this can't be checked in the code. If the relay can't be reached, Pilot falls back to a Cloudflare quick tunnel; `PILOT_RELAY=off` always uses the tunnel.
- Phone notifications go through ntfy.sh: anyone who knows the topic name can read them, and each one carries the link and the reason.
- Chrome's debugging port (9333 for Playwright MCP) is open to every program on the computer while it runs.
- Chromium only (CDP). One tab per rescue; one link goes to one person; there is no queue or escalation. Hardware security keys and passkeys don't work remotely, and the person works with the browser's own fingerprint and IP, so the strictest bot checks can still block them.

Documented at https://pilotapp.dev/docs/security, https://pilotapp.dev/docs/limitations and https://pilotapp.dev/docs/phone.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Local stdio, `node mcp.js`: `request_human_help`, `wait_for_human` |
| Node SDK | `sdk.js`, one file, no dependencies: `rescue(page, reason, options)` |
| Python | `browser_use_plugin.py`: `create_pilot_tools()` registers a `request_human_help` action for Browser Use |
| HTTP API | `POST /sessions`, `GET /sessions/:id`, `DELETE /sessions/:id`; the rescue page uses `/act`, `/resume` and a WebSocket stream |
| Delivery | Agent reply, Slack/Discord webhook, Telegram, ntfy (paired phone), `onRescueUrl` callback |

---

## Human-in-the-Loop Support

This is the product. The person sees the agent's real page live, acts in it, and returns a decision (Done, or "Can't solve" with a note) that the agent receives as structured data. Passwords and codes are typed into the page rather than into the model's prompt or tool calls; the agent can still read the page afterwards, so the docs advise submitting the form before Done.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Remote desktop / VNC** | A person can see the screen, but nothing pauses the agent, notifies the right person, or returns a result the agent can act on |
| **A cloud browser's live-view link** | Shows and controls the session, but the developer still has to build the pause, notify and resume loop, and it's tied to one provider |
| **Asking the user in chat** | Moves passwords and codes into the model's context, and fails when nobody is at the terminal |

---

## Use Cases

- **Logins and 2FA codes:** the account owner logs in on the live page; the credentials never enter the prompt.
- **CAPTCHAs a solver can't pass:** a person solves it, and the agent carries on in the same session.
- **A check before an irreversible step:** if the developer tells the agent to ask, the person reviews the real page before the agent pays, submits or sends. Pilot doesn't enforce this; the agent decides when to call it.
- **Unattended runs:** with a paired phone, webhook or Telegram, a stuck scheduled or long-running agent reaches its owner wherever they are, as long as the computer stays on.
