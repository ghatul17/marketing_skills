# SKILL NAME: Signup Flow CRO

---

## PURPOSE
Reduce friction and drop-off in signup, registration, and trial activation flows. Audits the current flow, identifies friction points, and produces a prioritized list of experiments to improve completion rates. Works for free trial, freemium, and paid account creation flows.

---

## WHEN TO USE

**Trigger keywords:** signup CRO, signup drop-off, registration form, free trial signup, account creation, simplify signup, signup abandonment, trial conversion, reduce friction, people aren't completing signup, signup form optimization

**Use when:**
- Signup completion rate is below benchmark (< 60% is a warning sign)
- Users are dropping off mid-registration
- The flow has too many steps or fields
- Business wants to improve free-to-trial or trial-to-paid conversion

**Do NOT use when:**
- User has already signed up and you want to activate them → use `retention-onboarding`
- The form is a lead capture (not account creation) → use `cro-form`
- User wants to optimize a paywall or upgrade screen → use `cro-paywall-upgrade`

---

## INPUT REQUIRED

1. **Flow type**: Free trial / Freemium / Paid / Waitlist / B2B vs B2C
2. **Current flow**: How many steps? What fields are required? Screenshots if possible.
3. **Metrics**: Current completion rate, where users drop off
4. **Constraints**: What data is genuinely required at signup? Any compliance requirements?
5. **What happens after signup**: Does user go into an onboarding flow? See the product immediately?

---

## OUTPUT STRUCTURE

### Step 1 — Flow Audit
Analyze each step in the current flow:
- Field-by-field necessity check
- Step count vs. benchmark
- Drop-off risk points

### Step 2 — Friction Inventory
Categorize friction by type:
| Friction Type | Example | Severity |
|---------------|---------|----------|
| Required fields | Asking phone at signup | High |
| Cognitive load | Too many choices | Medium |
| Trust friction | No social proof near form | Medium |
| Technical friction | Slow page, broken mobile | High |
| Copy friction | Unclear CTA or benefit | Medium |

### Step 3 — Prioritized Experiments
List experiments ranked by: Impact × Ease / Risk

| Priority | Experiment | Hypothesis | Expected lift |
|----------|------------|------------|---------------|
| P1 | Remove phone field | Fewer required fields → higher completion | +15-25% |
| P2 | Add social proof near form | Trust signal reduces anxiety | +5-10% |
| ... | | | |

### Step 4 — Recommended Flow Design
Write the ideal step-by-step flow with:
- Fields per step
- Copy for each CTA
- Trust elements to include at each step
- What to defer to post-signup

---

## RULES

- **Field rule**: Every field must earn its place. If you can collect it later, defer it.
- **Step rule**: 1-2 steps max for most SaaS signups. Each added step loses 10-20%.
- **CTA copy**: "Create account" outperforms "Sign up." "Start free" outperforms "Get started." Test specifics.
- **Mobile first**: > 50% of signups happen on mobile. Design for thumbs.
- **Progress indicators**: If multi-step, always show progress. "Step 1 of 2" reduces abandonment.
- **Error handling**: Inline validation beats post-submit error dumps. Never clear the form on error.
- **Social proof placement**: A trust signal (logo, user count, review) near the form CTA reduces drop-off.
- **No dark patterns**: Don't trick users into accepting emails or terms they didn't intend to.
- **Load context first**: If `.agents/product-marketing-context.md` exists, load it before asking questions.

---

## EXAMPLE

**Input:**
> "Our signup has 4 steps: (1) email + password, (2) name + company + phone + team size, (3) pick a plan, (4) credit card. Free trial. Completion rate is 35%."

**Output (abbreviated):**

**Audit:** 35% completion is well below the 60-70% benchmark for free trials. Step 2 is the likely killer — 4 required fields including phone number creates high friction before the user has seen any value.

**Top 3 experiments:**

1. **Remove phone + company from step 2 (P1)** — Collect post-activation. Expected: +20% completion.
2. **Move plan selection after first value moment (P1)** — Don't ask someone to choose a plan before they've used the product.
3. **Remove credit card from trial flow (P2)** — If you must keep it, add "No charge until day 14" copy right next to the card field.

**Recommended flow:**
- Step 1: Email + password (or SSO — "Continue with Google")
- Step 2: First name only
- Immediately show the product → collect the rest contextually during onboarding

---
