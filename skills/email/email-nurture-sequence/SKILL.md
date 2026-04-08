# SKILL NAME: Email Nurture Sequence

---

## PURPOSE
Write multi-step automated email flows for leads and customers — welcome series, onboarding emails, drip campaigns, re-engagement flows, and lifecycle sequences. Produces full sequences with subject lines, body copy, timing, and segmentation logic.

---

## WHEN TO USE

**Trigger keywords:** email sequence, drip campaign, nurture flow, welcome series, onboarding email, lifecycle email, email automation, re-engagement email, win-back email, follow-up sequence, email funnel

**Use when:** User wants to build an automated email sequence for leads, trials, or customers.

**Do NOT use when:** Writing 1:1 cold outreach to a new prospect → use `email-cold-outreach`.

---

## INPUT REQUIRED
1. **Sequence type**: Welcome / Trial onboarding / Lead nurture / Re-engagement / Post-purchase
2. **Audience**: Who receives this? What do they know about you already?
3. **Goal**: What should they do by end of sequence? (Activate, upgrade, book call, buy)
4. **Sequence length**: How many emails? How many days?
5. **Tone**: Formal, conversational, educational, promotional?

**Check context first:** Load `.agents/product-marketing-context.md` if it exists.

---

## OUTPUT STRUCTURE

### Step 1 — Sequence Map
| Email # | Timing | Subject | Goal | Angle |
|---------|--------|---------|------|-------|
| 1 | Day 0 | ... | Welcome / orient | ... |
| 2 | Day 2 | ... | Drive first action | ... |
| 3 | Day 5 | ... | Overcome objection | ... |

### Step 2 — Full Email Copy
For each email: Subject line + Preview text + Body + CTA

### Step 3 — Segmentation Rules
When to branch the sequence based on user behavior (opened, clicked, activated, didn't).

---

## RULES
- Each email must have one job — one message, one CTA.
- Subject lines: Specific > Clever. "Your 3 quick wins this week" beats "Something special for you."
- Timing: Don't flood. Day 0, 2, 5, 9, 14 is a solid 5-email cadence.
- Value-first: First 2 emails should give before they ask.
- Plain text often outperforms HTML for nurture emails — feels personal.
- No buzzwords, no "exciting news," no "I'm reaching out."

---

## EXAMPLE

**Input:** "5-email welcome sequence for a new free trial user of our project management SaaS. Goal: get them to create their first project within 7 days."

**Email 1 (Day 0):** Subject: "Your account is ready — start here" → Single CTA to create first project.
**Email 2 (Day 2):** Subject: "The #1 thing teams do in their first week" → Teach the highest-value action.
**Email 3 (Day 5):** Subject: "Stuck? Here's what usually helps" → Overcome common activation blockers.
**Email 4 (Day 9):** Subject: "Quick wins others have gotten" → Social proof / case study.
**Email 5 (Day 14):** Subject: "Your trial ends soon — here's what you'd lose" → Urgency + loss framing.

---
