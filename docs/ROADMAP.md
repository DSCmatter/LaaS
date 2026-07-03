# LaaS — Larp as a Service — Roadmap

An AI that larps as a stakeholder for you. Give it a role — Director of Sales at a fintech, skeptical CFO, annoyed staff engineer, compliance officer — and it gives you that person's actual in-character judgment on your idea, consistently, over time.

## Positioning

Two other projects already own the "AI pretends to be a random/absurd identity for laughs" bit (LARP AI, Your AI Slop Bores Me). Going straight-comedy there is derivative. Our differentiator: **stakeholder simulation with a memory** — realistic professional personas who give opinionated, biased, in-character reactions to your plans, and whose voice stays consistent across sessions because of the lore log / consistency checker. Funny name, real utility: stress-test a pitch, a project plan, or a pricing change against the people who'd actually push back on it, before you bring it to them for real.

The comedy personas (wellness girlie, crypto bro, etc.) stay in as flavor/demo content, since they're what makes the README and screenshots shareable — but the core pitch is the stakeholder simulator.

## Guiding principle

Ship the joke fast. The name and README do half the marketing. The consistency-checker gimmick is the actual differentiator, not raw generation quality. Draft-and-review only, no auto-posting.

---

## Phase 0 — Scaffolding (Day 1)

- [x] Repo init, license, `.gitignore`
- [x] `pyproject.toml` / `package.json` depending on final stack choice
- [x] `.env.example` with `ANTHROPIC_API_KEY`
- [x] Pick DB: start with SQLite or plain JSON files, upgrade to Neon/Postgres only once personas need to persist across deploys --> lets start with JSON files then we switch to a DB
- [/] Langfuse wired in early (it's free comedy: "full observability into your larp")


## Phase 1 — Core persona engine (Day 1–2)

- [ ] `Persona` Pydantic model: `name`, `role`, `traits[]`, `backstory`, `incentives[]`, `voice_examples[]`, `lore[]`
- [ ] 4–5 stock **stakeholder** personas as JSON fixtures: Director of Sales (fintech), skeptical CFO, annoyed staff engineer, compliance officer, senior marketing officer
- [ ] 2–3 comedy personas kept as flavor/demo content (founder, wellness girlie)
- [ ] System prompt builder: persona → few-shot system prompt, explicitly instructed to give an opinionated *judgment*, not a balanced summary
- [ ] Two interaction modes from day one:
  - **Open judgment** — "here's a proposal, react to it" → `judgment` + `reasoning`
  - **Forced choice** — "if you were a Senior Marketing Officer, would you do A or B" → picks one option, explains why, flags how close the call was
- [ ] `larp.py` CLI supports both: `python larp.py --persona senior_marketing_officer --choice "Launch in Q3" "Wait for Q4"`
- [ ] Structured output via Instructor for both modes

**Milestone:** can generate one in-character stakeholder judgment *and* one forced-choice pick from the command line.

## Phase 2 — API layer (Day 2–3)

- [ ] FastAPI (or Hono, if you want a TS stack matching Vigil) wrapping the CLI logic
- [ ] `POST /larp/persona` — create a persona (stakeholder or comedy)
- [ ] `POST /larp/judge` — `{persona_id, proposal}` → in-character judgment + reasoning
- [ ] `POST /larp/choose` — `{persona_id, question, options[]}` → in-character forced pick + reasoning + how close it was
- [ ] `POST /larp/panel` — `{persona_ids[], proposal}` → run the same proposal past multiple stakeholders at once, returns each judgment side by side
- [ ] `POST /larp/panel-choice` — `{persona_ids[], question, options[]}` → same forced choice put to multiple personas, returns each pick side by side
- [ ] `GET /larp/persona/{id}` — fetch persona + lore log
- [ ] Basic rate limiting / auth stub (even a static API key is fine at MVP)

**Milestone:** curl-able API, screenshot-friendly output. `/larp/panel-choice` is arguably the sharpest demo — "would a marketing officer, a CFO, and an engineer all pick the same option?" is an easy screenshot and an easy "wait, try mine" reaction.

## Phase 3 — The consistency checker (Day 3–4, the actual bit)

- [ ] Lore log: every judgment gets stored with timestamp + persona_id (what they said, on what proposal)
- [ ] On new generation, inject last N lore entries as context so the persona stays opinionated in the same direction it's leaned before (the CFO who was cost-obsessed last week shouldn't casually approve a big spend this week without a reason)
- [ ] `GET /larp/consistency-check/{persona_id}` — separate pass that diffs new judgments against historical lore, returns a "consistency score" and flagged contradictions
- [ ] Surface this as a fun number: "87% larp integrity" — but frame it seriously too: this is what makes a simulated stakeholder trustworthy enough to actually stress-test a plan against

**Milestone:** this is the feature people actually screenshot and share, and it's the part nobody else in this space has built.

## Phase 4 — Frontend (Day 4–5)

- [ ] Next.js, minimal: proposal box → persona picker (multi-select) → panel of judgments side by side
- [ ] "Larp integrity" gauge/badge on each persona
- [ ] Shareable output card (image export or clean copy-paste) — "here's what my simulated CFO said about this pricing change"

**Milestone:** something non-technical people can actually poke at and share a link to.

## Phase 5 — The README (Day 5, but this is not optional)

- [ ] Deadpan enterprise tone throughout: "Kubernetes-native," "multi-tenant identity provisioning," "zero-downtime personality switching"
- [ ] Fake pricing tiers: Starter / Pro / Enterprise (main-character-syndrome package)
- [ ] Architecture diagram treating the joke completely seriously
- [ ] One good demo GIF — this drives more stars than the code does
- [ ] Badges: build status, "larp integrity: 94%", license

## Phase 6 — Polish & launch (Day 6+)

- [ ] Post to HN / X / relevant subreddit with the demo GIF front and center
- [ ] Watch which persona people gravitate to, add more based on that
- [ ] Optional: public leaderboard of "most consistent larps" (shared storage, tell users it's public)

---

## Explicitly out of scope (for now)

- Auto-posting to real social accounts without human review — impersonation risk, keep it draft-only
- Multi-user auth / billing — this is a toy project, not a real SaaS (yet)
- Fine-tuning — few-shot prompting is enough for the bit

## Stack summary

| Layer | Choice | Why |
|---|---|---|
| LLM | Anthropic SDK + Instructor | You already use this at QuarterMill |
| Backend | FastAPI or Hono | Match whichever you want more reps in |
| DB | SQLite → Neon/Postgres | Same pattern as Vigil |
| Observability | Langfuse | Already in your stack, good gag value |
| Frontend | Next.js | Fastest path to a shareable demo |
