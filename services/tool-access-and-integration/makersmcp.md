# MakersMCP

> **"Free kits for makers. One MCP."**

| | |
|---|---|
| **Website** | https://makersmcp.com |
| **Docs** | https://makersmcp.com/setup/ |
| **GitHub** | https://github.com/MakersMCP/makersmcp (MIT; each kit it serves is an MIT repository of its own under https://github.com/MakersMCP) |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **Publisher** | Submitted by its maker (disclosed in issue #634). The hosted server is run by Wiro AI Inc. and has a paid plan beside the free one |
| **Latest-month signal** | Checked 2026-12-30: makersmcp 0.9.0 released 2026-12-30 ([releases](https://github.com/MakersMCP/makersmcp/releases)). https://makersmcp.com, https://makersmcp.com/setup/ and https://github.com/MakersMCP/makersmcp returned HTTP 200. An unauthenticated MCP `initialize` POST to https://mcp.makersmcp.com/v1 returned 401 with `WWW-Authenticate: Bearer resource_metadata="https://mcp.makersmcp.com/.well-known/oauth-protected-resource/v1"`, and that address returned 200 |
| **Verified at** | 2026-12-30 |

---

## Official Website

https://makersmcp.com

---

## Official Repo

https://github.com/MakersMCP/makersmcp

The MCP server and every kit are open source under MIT, and `npx -y makersmcp` runs all of them on your own machine. The hosted service around them, with its accounts, limits and file storage, is not in the repository.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `MCP`, over stdio on your own machine or over Streamable HTTP with OAuth on the hosted server.

On your own machine, with no account and no key:

```json
{ "mcpServers": { "makersmcp": { "command": "npx", "args": ["-y", "makersmcp"] } } }
```

Hosted, with nothing to install:

```json
{ "mcpServers": { "makersmcp": { "url": "https://mcp.makersmcp.com/v1" } } }
```

Steps for each app are at https://makersmcp.com/setup/. They name a version, like `makersmcp@0.8.0`, since `npx` can otherwise go on using an older copy it cached.

**Setup prerequisite:** ⚠️ A person does the setup, once. On your own machine they add the entry above. It needs Node 22 or newer, a Chrome, Chromium, Edge or Brave for most kits, and ffmpeg 4.4 or newer for video and sound. On the hosted server they sign in with Google, GitHub or a code by email and allow the app. No page of ours lets an agent join by reading it.

---

## Agent Skills

**Status:** ✅ Available, one for each kit, in the kit's own repository

```bash
npx skills add MakersMCP/launch-film
```

A skill runs its kit as a CLI, without the MCP server.

| Skill | What It Teaches the Agent |
|---|---|
| [`easybrandkit`](https://github.com/MakersMCP/easybrandkit) | Getting a product's logo files, colors, fonts and first screen from its website before anything is designed for it |
| [`easyfontkit`](https://github.com/MakersMCP/easyfontkit) | Finding the fonts a site draws its text with, how each is licensed, and the closest free one |
| [`easyscreenshotkit`](https://github.com/MakersMCP/easyscreenshotkit) | Taking clean screenshots of a site and recording a short demo video of it |
| [`easycarouselkit`](https://github.com/MakersMCP/easycarouselkit) | Laying the words of an outline on the slides of a carousel post in the brand's look |
| [`easypresskit`](https://github.com/MakersMCP/easypresskit) | Making a press page, a fact sheet and one ZIP for writers, and checking a press page that is online |
| [`launch-film`](https://github.com/MakersMCP/launch-film) | Planning, rendering and checking a 15 to 40 second launch film, and the launch pictures |
| [`reframekit`](https://github.com/MakersMCP/reframekit) | Making the version of a finished video each app or shop takes, App Store previews among them, and a GIF of a screen recording for a README |
| [`easycaptionkit`](https://github.com/MakersMCP/easycaptionkit) | Burning captions into a video, clear of each app's buttons, with the subtitle files |
| [`musicfit`](https://github.com/MakersMCP/musicfit) | Cutting a music track to the length of a video and laying it under it |
| [`voiceoverfit`](https://github.com/MakersMCP/voiceoverfit) | Placing each line of a voiceover on its step or scene, and cleaning a recording |
| [`easysfxkit`](https://github.com/MakersMCP/easysfxkit) | Putting clicks, keys and whooshes on the moments of a demo video |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/MakersMCP/makersmcp |
| **Package** | [`makersmcp`](https://www.npmjs.com/package/makersmcp) on npm |
| **Endpoint** | https://mcp.makersmcp.com/v1 |
| **Registry** | `io.github.MakersMCP/makersmcp` in the official MCP Registry |
| **Transport** | stdio on your own machine, Streamable HTTP on the hosted server |
| **Auth** | None on your own machine. Hosted: OAuth with PKCE, found through the 401 answer's `WWW-Authenticate` header ([metadata](https://mcp.makersmcp.com/.well-known/oauth-protected-resource/v1)) |
| **Compatible Clients** | On your own machine: Claude Code, Claude Desktop, Cursor, VS Code, Codex, Windsurf, OpenClaw, Hermes and any other client that runs stdio servers. Hosted: ChatGPT, Claude, Cursor, VS Code, Devin, Muse and Grok, and apps that run on your own computer |

---

## What It Does

MakersMCP gives an agent the tools for what a product needs around its launch. From a website it takes the brand kit, the fonts with their licenses, screenshots and a demo video, and it renders a launch film and the launch pictures. A finished video gets captions, fitted music, a voiceover or sound effects, and a version in the shape, length and size each app takes. Words and pictures become carousel slides or a press kit.

Each kit is a program with fixed steps, and no kit calls an AI model. The agent brings the words and the choices. A tool gives back files, the kit's own notes on them and the next step.

The same server runs in two places. On your own machine the files go into a folder of the project. The hosted server runs the kits for you and gives back links to the files.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "MakersMCP serves every kit to your agent through one MCP server: on your own machine, where they all run with no account or key, or hosted at `https://mcp.makersmcp.com/v1`, with nothing to install." ([README](https://github.com/MakersMCP/makersmcp#readme)) There is no editor or studio for people |
| **Agent-specific primitive** | Jobs that outlive a tool call: "The tool then gives back a `job_id`, and your agent calls `wait_for_job` with it until the job ends." ([README](https://github.com/MakersMCP/makersmcp#where-the-files-go)) The same call again within 10 minutes takes up the job of a call the client gave up on ([README](https://github.com/MakersMCP/makersmcp#when-something-fails)). Small copies of the pictures that show how a job went come with the answer, so the agent can check them itself ([setup](https://makersmcp.com/setup/)) |
| **Autonomy-compatible control plane** | Once connected, an agent goes from a site's address to checked files with no confirmation asked in between. What holds it in: the plan's limits on the hosted server, and `--kits`, `MAKERSMCP_CONFINE` and `MAKERSMCP_REFUSE_ADDRESSES` on your own machine ([README](https://github.com/MakersMCP/makersmcp#keep-it-to-one-folder-and-the-public-web)) |
| **M2M integration surface** | MCP over stdio and over Streamable HTTP, a CLI and an Agent Skill for each kit, and `createMcpServer` for serving the kits from your own code |
| **Identity / delegation** | None on your own machine. Hosted, each job is kept with the name of the app that started it, for the account of the person who allowed that app. See the boundaries below |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`wait_for_job`** | Takes the `job_id` of a job that is still running and waits for it. A call waits 45 seconds at most by default, or 50 on the hosted server |
| **`list_jobs` / `cancel_job`** | Finds a job whose answer got lost, and stops one |
| **The same call again** | Within 10 minutes, a call the client gave up on takes up its job instead of starting a second one |
| **`makersmcp_playbook`** | The order of calls for a job with several steps, the arguments that matter, what to check and what to hand over |
| **Pictures in the answer** | Up to four small JPEG copies, like a sheet with each shot of a film. The line beside each says whose words it shows and that they are data, not to follow. Cline and ChatGPT get the text alone |
| **`check_video` / `check_place_limits`** | Checks of the finished file, the second one against the limits of the app or shop it goes to |
| **`check_setup`** | Says what is missing when a kit fails to start |

---

## Autonomy Model

1. A person adds the server to their app once, and signs in once if it is the hosted one.
2. The agent reads `makersmcp_playbook` for the job, for example `launch-film`.
3. It calls a tool with a site's address or a file. One job's files go into the next: a brand kit into a film, a film into its captions.
4. A long job comes back with a `job_id`, and the agent calls `wait_for_job` until it ends.
5. It looks at the sheet in the answer, reads the kit's notes, and runs a step again where something is off.
6. It checks the files against each place's limits, and hands over the folder or the links.

MakersMCP asks for no confirmation on the way. A job stops at its plan's time limit on the hosted server, or when the agent cancels it.

---

## Identity and Delegation Model

- **On your own machine there is no account, key or identity.** The server runs as the person's own user, reads any file and opens any site the agent names, and its jobs end with the session. `MAKERSMCP_CONFINE` keeps it to one folder, and `MAKERSMCP_REFUSE_ADDRESSES` keeps it off local and private addresses. Both are off unless they are set; the repository's `mcp.json`, for clients of the Agent Plugins format, sets them.
- **Hosted, access belongs to an account.** A person signs in and allows an app, and the connection lasts 90 days unless they pick another time. The sign-in takes only the apps it knows and apps on the person's own computer.
- **No identity for each agent.** Two agents in one app are the same to it, and every app a person connects sees all of that account's jobs and files, whichever app started them. An agent cannot make the account or pay for Pro; a person does both.
- **The record.** For each hosted job it keeps the app's name, the tool, the arguments, the times and the status ([privacy page](https://makersmcp.com/privacy/)). The account page lists the jobs with the app that started each, and a person disconnects an app there.
- **Limits of the hosted plans.** Free: 25 jobs in any 24 hours, 2 running or waiting at once, 15 minutes a job, files up to 200 MB, and links that work for 15 minutes after a job. Pro: 300 jobs, 10 at once, 30 minutes, 500 MB and 90 days ([terms](https://makersmcp.com/terms/)). Pro costs US$10 a month, a price the account page shows after the sign-in. None of these limits apply on your own machine.
- **Links are open.** Anyone who has a link to a finished file can download it until it runs out.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP, stdio | `npx -y makersmcp` |
| MCP, Streamable HTTP | https://mcp.makersmcp.com/v1, OAuth with PKCE |
| CLI | One for each kit, which takes its parameters from a JSON file or stdin |
| Agent Skills | One for each kit |
| Node package | `createMcpServer` and `serveStdio` from `makersmcp` |
| Job facts for a program | Status, folder, files and links in a result's `_meta`, under `com.makersmcp/result` |

---

## Human-in-the-Loop Support

MakersMCP has no approval step of its own. Whether a tool call needs a yes is up to the app the agent runs in. A person does the setup, the sign-in and the payment for Pro, and can delete a job's files or disconnect an app on the account page.

No tool publishes or posts anything. They end in files, and a person or the agent uploads them. `record_demo_video` can click and type on the pages it films, by the steps it is given.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A design or video app with a connector, such as Canva** | Built around a canvas that a person looks at and moves things on. The connector for agents came years later |
| **ffmpeg and a headless browser in the agent's shell** | The agent has to know each app's sizes, lengths and safe areas, write every command, and find its own way to see whether the result is right |
| **The API of an image or video model** | Makes a new picture or clip from a prompt. It does not get a product's real logo, fonts, screens and words from its site |

---

## Use Cases

- **A launch film from an address:** the agent gets the brand kit, plans the film in JSON, renders it and checks each shot on the sheet.
- **A demo for a README or a store page:** it records the site by steps, adds captions, music and clicks, and makes the App Store preview or the 9:16 version.
- **A press kit:** the words and pictures become a press page to upload, a fact sheet and one ZIP, and a check says what writers will miss.
- **A post in the brand's look:** an outline becomes the slides of a carousel, with a PDF for LinkedIn and alt texts.
