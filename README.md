# LaaS — Larp as a Service

> Stakeholder simulation, at scale.

LaaS is a multi-tenant, persona-native platform for stress-testing your ideas against the people who'd actually push back on them. Provision a Director of Sales, a skeptical CFO, an annoyed staff engineer, a compliance officer — pitch them your plan — get their real, opinionated, in-character judgment before you bring it to the real ones.

Built for high availability, zero-downtime personality switching, and enterprise-grade vibe consistency.

## Features

- **Persona Provisioning** — identity provisioning, at scale, spin up a stakeholder in milliseconds
- **Stakeholder Panel** — pitch one proposal, get judgments from multiple personas side by side
- **Lore Log** — full audit trail of every judgment a persona has ever given, so they stay consistent
- **Consistency Scoring** — real-time "larp integrity" metric, flags contradictions before your real stakeholders do
- **Draft-and-Review Generation** — in-character judgments for any proposal, never auto-posted anywhere

## Quickstart

```bash
git clone https://github.com/yourname/laas
cd laas
cp .env.example .env   # add your ANTHROPIC_API_KEY
pip install -r requirements.txt

# open judgment
python larp.py --persona fintech_sales_director --prompt "should we discount 20% to close before quarter end?"

# forced choice
python larp.py --persona senior_marketing_officer --choice "Launch in Q3" "Wait for Q4"
```

## API

```
POST /larp/persona                     create a persona
POST /larp/judge                       {persona_id, proposal} → in-character judgment
POST /larp/choose                      {persona_id, question, options[]} → in-character forced pick
POST /larp/panel                       {persona_ids[], proposal} → judgments side by side
POST /larp/panel-choice                {persona_ids[], question, options[]} → picks side by side
GET  /larp/consistency-check/{id}      audit a persona's larp integrity
```

## Example

```
POST /larp/choose
{
  "persona_id": "senior_marketing_officer",
  "question": "Do we run the campaign now or wait for the product launch?",
  "options": ["Run it now", "Wait for launch"]
}
```
```json
{
  "pick": "Wait for launch",
  "reasoning": "Running now with no product to point to reads as chasing a trend, not owning a moment.",
  "how_close_was_it": "genuinely torn, could go either way",
  "confidence": 0.68
}
```

## Pricing

| Tier | Price | Includes |
|---|---|---|
| Starter | Free | 1 concurrent larp |
| Pro | $9/mo | Up to 5 concurrent larps, consistency alerts |
| Enterprise | Contact us | Unlimited larps, dedicated lore infrastructure, SOC2 roadmap (aspirational) |

## Architecture

Proposal → Persona(s) → System Prompt Builder → Judgment Engine → Lore Log → Consistency Checker

Full observability via Langfuse. Every larp, traced.

## Disclaimer

LaaS generates draft text only. Nothing is posted on your behalf. Please do not use this to deceive people who trust you. Larp responsibly.

## License

MIT
