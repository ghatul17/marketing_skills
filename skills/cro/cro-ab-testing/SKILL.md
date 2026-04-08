# SKILL NAME: A/B Test Setup

---

## PURPOSE
Design statistically valid A/B tests for marketing and product experiments. Produces a test hypothesis, variant designs, success metrics, sample size requirements, and a results interpretation framework.

---

## WHEN TO USE

**Trigger keywords:** A/B test, split test, experiment setup, test hypothesis, statistical significance, conversion test, multivariate test, which version performs better, test my headline, test my CTA

**Use when:** User wants to systematically test a change before rolling it out.

**Do NOT use when:** User just wants to make a change without testing → give the recommendation directly.

---

## INPUT REQUIRED
1. **What to test**: Page, email, CTA, headline, price, flow?
2. **Current baseline**: Current conversion rate or metric value
3. **Expected lift**: What improvement would make the test worth running?
4. **Traffic volume**: Daily visitors or sends to this element
5. **Variants**: What changes are you testing?

---

## OUTPUT STRUCTURE

### Step 1 — Hypothesis Statement
Format: "If we [change X], then [metric Y] will increase by [Z%] because [reason based on evidence]."

### Step 2 — Test Design
| | Control (A) | Variant (B) |
|--|-------------|-------------|
| What changes | Current | Proposed change |
| What stays same | Everything else | Everything else |

### Step 3 — Sample Size Calculation
Based on: baseline rate, minimum detectable effect (MDE), 95% confidence, 80% power.
→ Output: Required visitors per variant, estimated test duration.

### Step 4 — Success Metrics
- Primary metric (the one you're optimizing)
- Secondary metrics (ensure no negative impact elsewhere)
- Guardrail metrics (must not drop)

### Step 5 — Results Interpretation Rules
When to call it: Significance threshold, minimum runtime (never < 2 weeks), how to handle peeking.

---

## RULES
- Never call a test early — peeking inflates false positives.
- Minimum 2 business cycles (usually 2 weeks) before reading results.
- Test one variable at a time. If you change headline AND CTA, you can't know what worked.
- Don't run a test if you can't reach significance in 4-6 weeks — just ship the change.
- Always check: Did both variants get equal traffic split? Were there technical issues?

---

## EXAMPLE

**Input:** "I want to test changing our signup CTA from 'Get Started' to 'Start Free Trial'. Current signup rate: 4%. ~500 daily visitors."

**Hypothesis:** "If we change CTA from 'Get Started' to 'Start Free Trial', signup rate will increase from 4% to 5% because explicit benefit language reduces ambiguity."

**Sample size:** 3,140 visitors per variant (6,280 total) → ~13 days at 500/day.

**Primary metric:** Signup conversion rate.
**Guardrail:** Don't let quality of signups drop (measure activation rate at day 7).

---
