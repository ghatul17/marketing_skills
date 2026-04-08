# SKILL NAME: Product Marketing Context Setup

---

## PURPOSE
Create and maintain the foundational product marketing context document used by all other skills. Captures positioning, ICP, pain points, competitive landscape, and brand voice so you never repeat yourself across marketing tasks. Stored at `.agents/product-marketing-context.md`.

---

## WHEN TO USE

**Trigger keywords:** product context, marketing context, set up context, positioning, ICP, ideal customer profile, target audience, describe my product, who are my customers, product positioning, marketing foundation

**Use when:** Starting a new project, or before any marketing task where foundational context is needed.
**Always run this first** before using other marketing skills on a new product.

---

## INPUT REQUIRED
- Auto-draft mode: Access to the codebase, README, landing page, or marketing copy
- Manual mode: User walks through answers to structured questions

---

## OUTPUT STRUCTURE

### Step 1 — Check for Existing Context
1. Check if `.agents/product-marketing-context.md` exists.
2. If yes: summarize what's captured, ask what to update.
3. If no: offer Auto-draft (read codebase) or Manual (guided Q&A).

### Step 2 — Capture These Sections
1. Product overview + one-liner
2. Target audience + ICP
3. Personas (B2B: buyer roles)
4. Problems & pain points
5. Competitive landscape
6. Differentiation
7. Objections & anti-personas
8. Customer language (verbatim)
9. Brand voice + tone
10. Proof points
11. Business goals

### Step 3 — Create/Update the Document
Save to `.agents/product-marketing-context.md`.

---

## RULES
- Capture verbatim customer language — exact phrases are more valuable than polished summaries.
- Always ask "Can you give me an example?" to get concrete specifics.
- Auto-draft from codebase first, then validate with user — faster than starting blank.
- After saving: tell user "All other marketing skills will now use this context automatically."
- Update whenever product, audience, or positioning changes.

---

## EXAMPLE

**Context document output structure:**
```
# Product Marketing Context
*Last updated: [date]*

## Product Overview
One-liner: [...]
What it does: [...]
Category: [...]

## Target Audience
Target companies: [...]
Decision-makers: [...]
Primary use case: [...]

## Problems & Pain Points
Core problem: [...]
Why alternatives fall short: [...]

## Competitive Landscape
Direct: [Competitor] — falls short because [...]

## Customer Language
"[verbatim quote about the problem]"
"[verbatim quote about the solution]"

## Brand Voice
Tone: [...]
Personality: [...]
```

---
