<p align="center">
  <img src="banner.svg" width="100%" alt="RAJ HQ: AI operations for small businesses. Rebecca Johnson, Portland, Oregon. 6174.">
</p>

# Hi, I'm Rebecca Johnson

**Founder, RAJ HQ LLC · AI operations for small businesses · Portland, Oregon**

I spent seven years leading admissions at a career school, running the sales funnel from first inquiry to enrollment. Along the way I taught myself to build with AI, and I now design and build working AI systems: a governed algorithmic trading platform, a team of AI agents, client websites, and automations for small businesses. Through my company, RAJ HQ LLC, I help local business owners put AI to work in ways they can run themselves.

Most of my repositories are private because they hold client work or proprietary systems. Walkthroughs and demos are available on request.

**Contact:** [RAJhq@outlook.com](mailto:RAJhq@outlook.com) · Based in Portland, Oregon · **Available remotely and for travel**

**Currently**
- Launching RAJ HQ LLC and taking on my first small-business clients in the Portland area
- Getting RAJ 6174 to paper trading
- Preparing for the Claude Certified Architect exam
- Building Chasing Daisy, an AI-run brand around my dog

<!-- STATS:START -->
**Last 7 days:** 88 commits across 2 private projects
<!-- STATS:END -->

<sub>The daily 6174 run and the build stats on this page are updated every morning by a <a href=".github/workflows/update-profile.yml">GitHub Actions workflow</a> I wrote.</sub>

## Why business owners work with me

- **Self-taught, so I explain it plainly.** I learned AI and software by building real systems, not in a classroom. I remember what starting from zero feels like, so I teach without jargon and meet owners where they are.
- **I listen for the real problem.** Seven years in admissions taught me to hear what people need before they can name it: the call that went to voicemail, the lead nobody followed up with, the client who quietly stopped booking.
- **I build for the owner, not for me.** Every system goes into the owner's own accounts, is written down, and is taught to the team, so they can run it without me.
- **I support what I build.** I check in, fix what breaks, and adjust as the business changes.

## What I help small businesses with

Every business moves through four phases: a **spark**, a **breakthrough**, **momentum**, and the **stall** that calls for a reset. The four colors at the top of this page stand for those phases. The stall is where I come in.

- **More leads, fewer lost:** lead tracking and automatic follow-up, so inquiries turn into bookings.
- **Bringing clients back:** finding lapsed customers and running reactivation campaigns.
- **Websites that the owner owns:** builds, migrations, domains, DNS, email and SEO, set up in the owner's own accounts.
- **Social media and content:** Instagram planning, content workflows and brand identity.
- **AI the team can keep using:** simple tools and written procedures, so the system keeps working without me.

---

## Featured: RAJ 6174, a governed algorithmic trading system

A multi-asset trading system I designed and built, now in its second generation. Named for Kaprekar's constant (6174).

- **Built from scratch, twice.** Version 1 grew into a full working system: a 32-ticker watchlist across stocks and crypto, live market-data feeds, a scanner, dashboards, a Telegram alert bot and automated paper-trade syncing. Version 2 is a clean rebuild with stronger engineering controls, and its shadow engine has run on live market data.
- **Run like an engineering team.** A written architecture, a numbered decision log with hash-chained integrity, 80+ merged pull requests on a protected main branch, required CI checks and pre-commit hooks.
- **Safety first.** Fail-closed guardrails that block an AI coding agent from touching protected files, an audit that runs at the start of every session, and an automated test suite. Nothing advances to paper trading until it passes a formal validation gate.
- **Several AI systems, each with one job.** ChatGPT reviews architecture, Claude holds review and project memory, and Claude Code executes. I'm the only one who approves.
- **Stack:** Python, SQLite, Polygon and Alpaca market-data APIs, Streamlit, Telegram, GitHub Actions, Claude Code hooks and skills.

## Why 6174?

> **Start with any four-digit number** that has at least two different digits. Sort its digits high-to-low and low-to-high, subtract, and repeat. You'll always land on **6174**, in seven steps or fewer.
>
> That's why 6174 is in my brand: wherever your business starts, a clear process gets you to a result you can count on.

<!-- KAPREKAR:START -->
**Today's date (12/06), run through the same steps: it reaches 6174 in 7 steps.**

<details>
<summary>See the math</summary>

| Start | Largest first | − Smallest first | = Result |
|---|---|---|---|
| 1206 | 6210 | 0126 | 6084 |
| 6084 | 8640 | 0468 | 8172 |
| 8172 | 8721 | 1278 | 7443 |
| 7443 | 7443 | 3447 | 3996 |
| 3996 | 9963 | 3699 | 6264 |
| 6264 | 6642 | 2466 | 4176 |
| 4176 | 7641 | 1467 | **6174** ✓ |

</details>
<!-- KAPREKAR:END -->

## AI agent systems

- **Chasing Daisy:** an AI-run media and commerce brand built around my dog, Daisy. I designed six AI "employees" (research, opportunity, creative, production, distribution and a manager) that share one system of record. They work behind owner approval gates with least-privilege access, and they learn new skills from video and web research. Architecture complete; build starting on Shopify.
- **RAJ Creative Director:** an AI creative-direction skill trained lesson by lesson from a written curriculum. An offline evaluation suite checks each release (155 of 155 tests passing in the latest release candidate).

**How the Chasing Daisy AI team works:**

```mermaid
flowchart LR
  subgraph MGR["Manager: watches priorities, gaps and drift"]
    direction LR
    RL["Research &<br/>Learning"]:::spark --> OP["Opportunity"]:::spark
    OP -->|"✔ Rebecca<br/>approves idea"| CR["Creative"]:::breakthrough
    CR --> PR["Production"]:::breakthrough
    PR -->|"✔ Rebecca<br/>approves post"| DI["Distribution<br/>& Insights"]:::momentum
    DI -.->|"results teach the team"| RL
  end
  classDef spark fill:#EE904D,stroke:#EE904D,color:#0B1016
  classDef breakthrough fill:#52C1A5,stroke:#52C1A5,color:#0B1016
  classDef momentum fill:#5899F3,stroke:#5899F3,color:#0B1016
  style MGR fill:#DC578014,stroke:#DC5780,stroke-width:2px,color:#DC5780
```

## Small-business work

- **Moving company platform:** booking, dispatch and marketing for a labor-only moving company serving Portland Metro, Southwest Washington and the Willamette Valley. TypeScript on Vercel, built with OpenAI Codex. [elitelaborandmoving.com](https://elitelaborandmoving.com)
- **Admissions lead tracker:** cleaned up a career school's admissions data. I removed test entries and duplicate bookings to get one verified count of real prospects, so leadership had lead-to-tour numbers they could trust.
- **Med spa retention toolkit** (in development): turns a booking export into a one-page lost-revenue report, then runs reactivation campaigns that pass a compliance check before anything sends.
- **Website and SEO transition:** moved a therapist's website, domain, DNS and email away from a vendor and into accounts she owns, then took over her SEO.
- **Brand and web:** a logo and brand redesign for a digital agency, and a website for an accounting firm (in progress).

## Skills

**AI:** ChatGPT · OpenAI Codex · Claude · Claude Code (hooks, skills, subagents) · multi-agent design · MCP connectors · prompt and skill engineering with evaluation suites

**Building:** Python · TypeScript · SQLite · Git and GitHub (pull requests, protected branches, CI) · PowerShell · Vercel · REST APIs

**Data and automation:** Google Sheets · data cleanup and reconciliation · dashboards · Telegram bots · workflow automation

**Business:** sales and admissions funnels · lead conversion · Instagram and content · branding · Shopify · websites, DNS and SEO (Cloudflare, Porkbun, SiteGround)

## What I've learned building with AI

- **AI makes building fast, so guardrails matter more, not less.** My most important code is the code that stops an AI from doing the wrong thing.
- **Write every decision down.** A decision log turns "why did we do this?" into a two-minute answer instead of a mystery.
- **The owner approves; AI executes.** Nothing goes live without a human sign-off.
- **Start with what the business already uses.** The best system is the one the team will actually open tomorrow.
