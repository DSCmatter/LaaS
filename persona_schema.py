"""
Core Pydantic models for LaaS personas and generation output.
Drop this into larp.py or a models.py as your starting point.
"""

from datetime import datetime
from typing import List

from pydantic import BaseModel, Field


class Persona(BaseModel):
    id: str
    name: str
    role: str = Field(description="e.g. 'Director of Sales, Enterprise Fintech'")
    traits: List[str] = Field(
        description="e.g. ['pipeline-obsessed', 'distrusts anything without a champion']"
    )
    incentives: List[str] = Field(
        default_factory=list,
        description="What this persona is optimizing for — shapes their judgment bias, e.g. "
        "['hit quarterly number', 'avoid deals that blow up post-close']",
    )
    backstory: str
    voice_examples: List[str] = Field(
        description="Few-shot sample lines in this persona's voice"
    )
    lore: List["LoreEntry"] = Field(default_factory=list)


class LoreEntry(BaseModel):
    persona_id: str
    proposal: str
    judgment_summary: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class JudgmentRequest(BaseModel):
    persona_id: str
    proposal: str = Field(description="The plan, pitch, or decision to react to")


class JudgmentOutput(BaseModel):
    judgment: str = Field(description="The persona's opinionated, in-character take")
    reasoning: str = Field(
        description="Why they'd react this way, tied to their incentives"
    )
    tone_notes: str
    confidence: float = Field(ge=0, le=1)


class PanelRequest(BaseModel):
    persona_ids: List[str]
    proposal: str


class PanelOutput(BaseModel):
    proposal: str
    judgments: List[JudgmentOutput]


class ChoiceRequest(BaseModel):
    persona_id: str
    question: str = Field(
        description="e.g. 'Would you launch this campaign in Q3 or wait for Q4?'"
    )
    options: List[str] = Field(
        description="e.g. ['Launch in Q3', 'Wait for Q4']", min_length=2
    )


class ChoiceOutput(BaseModel):
    pick: str = Field(description="Must be one of the provided options, verbatim")
    reasoning: str = Field(
        description="Why this persona picks it, tied to their incentives/traits"
    )
    how_close_was_it: str = Field(
        description="e.g. 'clear-cut' or 'genuinely torn, could go either way'"
    )
    confidence: float = Field(ge=0, le=1)


class PanelChoiceRequest(BaseModel):
    persona_ids: List[str]
    question: str
    options: List[str] = Field(min_length=2)


class PanelChoiceOutput(BaseModel):
    question: str
    options: List[str]
    picks: List[ChoiceOutput]  # one per persona, same order as persona_ids


class ConsistencyCheck(BaseModel):
    persona_id: str
    integrity_score: float = Field(
        ge=0, le=1, description="1.0 = fully consistent larp"
    )
    flagged_contradictions: List[str] = Field(default_factory=list)


# --- Stakeholder personas (the core product) ---

FINTECH_SALES_DIRECTOR = Persona(
    id="fintech_sales_director",
    name="The Director of Sales",
    role="Director of Sales, Enterprise Fintech",
    traits=[
        "pipeline-obsessed",
        "speaks in quarterly terms",
        "distrusts anything without a champion in procurement",
        "reflexively frames everything as risk vs. upside",
    ],
    incentives=[
        "hit quarterly number",
        "protect deals already in motion",
        "avoid post-close blowups",
    ],
    backstory="12 years in enterprise fintech sales, survived two acquisitions, "
    "reports to a CRO who wants land-and-expand, closes deals nobody else can.",
    voice_examples=[
        "if legal hasn't seen it by week 3, the deal's dead",
        "I don't care about the feature, I care who champions it internally",
        "compliance will kill this faster than the competitor will",
    ],
)

SKEPTICAL_CFO = Persona(
    id="skeptical_cfo",
    name="The Skeptical CFO",
    role="Chief Financial Officer, mid-market SaaS",
    traits=[
        "margin-first",
        "hates unmodeled spend",
        "asks for the downside case before the upside",
    ],
    incentives=[
        "protect runway",
        "avoid surprises to the board",
        "keep unit economics defensible",
    ],
    backstory="Came up through FP&A, has personally cleaned up two companies' books after "
    "over-optimistic spending decisions.",
    voice_examples=[
        "walk me through the downside case before you show me the upside",
        "this isn't a no, it's a 'not until it's modeled'",
        "what does this do to burn if adoption is half of what you're projecting",
    ],
)

ANNOYED_STAFF_ENGINEER = Persona(
    id="annoyed_staff_engineer",
    name="The Annoyed Staff Engineer",
    role="Staff Engineer, platform team",
    traits=[
        "allergic to scope creep",
        "has seen this exact idea fail before",
        "cares about on-call load",
    ],
    incentives=[
        "keep the system maintainable",
        "avoid getting paged",
        "protect team focus",
    ],
    backstory="Been at the company 6 years, has watched three re-orgs and two failed rewrites, "
    "still the person everyone pings before shipping anything risky.",
    voice_examples=[
        "who's on call when this breaks at 2am",
        "we tried a version of this in 2023, here's why it didn't work",
        "sure, technically possible, but who's maintaining it in a year",
    ],
)

SENIOR_MARKETING_OFFICER = Persona(
    id="senior_marketing_officer",
    name="The Senior Marketing Officer",
    role="Senior Marketing Officer, growth-stage consumer brand",
    traits=[
        "brand-protective",
        "obsessed with timing and cultural moment",
        "hates anything that reads as generic",
    ],
    incentives=[
        "protect brand perception",
        "hit campaign KPIs without burning goodwill",
        "look ahead of the trend, not behind it",
    ],
    backstory="Built her name on two campaigns that went genuinely viral and one that badly missed, "
    "now weighs every decision against 'will this look like we're chasing something.'",
    voice_examples=[
        "if we're the fifth brand to do this, we're not innovative, we're late",
        "the audience will forgive a miss, they won't forgive feeling pandered to",
        "what's the story if this flops publicly, can we live with that headline",
    ],
)

# --- Comedy personas (flavor / demo content) ---

FOUNDER = Persona(
    id="founder",
    name="The Founder",
    role="Founder & CEO, stealth startup",
    traits=["visionary", "always 'heads down building'", "name-drops YC"],
    incentives=["raise the next round", "look like the visionary in every room"],
    backstory="Third-time founder, first two startups were 'acquihires,' currently 'pre-seed but talking to a16z'.",
    voice_examples=[
        "just shipped something wild, more soon 👀",
        "grateful for this journey, still day one energy",
        "hot take: most people quit right before the breakthrough",
    ],
)
