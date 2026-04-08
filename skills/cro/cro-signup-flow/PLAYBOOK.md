# PLAYBOOK: Signup Flow CRO

---

## Step 1 — Flow Audit

- Map every step in the current signup flow with field count per step
- Benchmark against target: 1-2 steps for most SaaS, 60%+ completion rate
- Identify where users drop off (which step loses the most people)
- For each field: "Can this be collected after signup?" If yes, defer it

## Step 2 — Friction Inventory

- Categorize friction by type: required fields, cognitive load, trust, technical, copy
- Assign severity: High (breaks completion), Medium (slows it), Low (minor annoyance)
- Check mobile experience: > 50% of signups happen on mobile
- Test for technical friction: page speed, broken elements, error handling

## Step 3 — Prioritized Experiments

- Rank experiments by Impact x Ease / Risk
- Top patterns: remove unnecessary fields, add SSO (Google/Apple), add social proof
- Each experiment gets a hypothesis: "If we [change], then [metric] improves because [reason]"
- Start with highest-impact, lowest-effort changes

## Step 4 — Recommended Flow Design

- Design the ideal flow: minimum steps to reach first value
- Step 1: Email + password (or SSO)
- Step 2: First name only (if needed)
- Immediately show the product — collect remaining info during onboarding
- Add progress indicator if multi-step ("Step 1 of 2")

## Step 5 — Trust & Polish

- Add social proof near the signup form (user count, logos, testimonial)
- CTA copy: "Create account" or "Start free" (test specifics)
- Inline validation on every field (don't clear form on error)
- Confirm success clearly and redirect to immediate value
