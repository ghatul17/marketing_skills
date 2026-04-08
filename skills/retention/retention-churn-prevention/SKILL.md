# SKILL NAME: Churn Prevention

---

## PURPOSE
Reduce customer cancellations by identifying at-risk users, designing intervention strategies, optimizing cancel flows, and building win-back sequences. Produces a churn prevention playbook covering proactive retention, cancellation flow optimization, and dunning (failed payment recovery).

---

## WHEN TO USE

**Trigger keywords:** churn, cancel, churn prevention, reduce churn, dunning, win-back, at-risk users, retention, cancel flow, cancellation, customers leaving, churning customers

**Use when:** User wants to keep more customers or recover churned ones.

**Do NOT use when:** User wants to improve initial onboarding → use `retention-onboarding`.

---

## INPUT REQUIRED
1. **Churn rate**: Monthly churn % if known
2. **Churn reasons**: Why are users canceling? (Survey data, cancel reasons)
3. **Product type**: SaaS / Subscription / Membership?
4. **Cancel flow**: What does the current cancellation experience look like?
5. **Existing retention tools**: Any active win-back emails or offers?

---

## OUTPUT STRUCTURE

### Step 1 — Churn Diagnosis
Identify whether churn is: voluntary (chose to leave) vs. involuntary (payment failed), and early (< 90 days) vs. late churn.

### Step 2 — At-Risk Signals
Define behavioral signals that predict churn 14-30 days before it happens.

### Step 3 — Cancel Flow Optimization
Redesign the cancellation flow:
- Pause option before cancel
- Downgrade path before cancel
- One-time offer (discount/credit) at the moment of cancel
- Reason collection (required — feeds future prevention)

### Step 4 — Proactive Retention Campaigns
For at-risk users: email/in-app intervention sequences before they cancel.

### Step 5 — Win-Back Sequence
3-email win-back for recently churned users: 7 days, 30 days, 90 days after cancel.

### Step 6 — Dunning Strategy (if subscription)
Payment failure recovery: email timing, retry logic, final warning before cancellation.

---

## RULES
- Fix the product problem first — retention tactics can't overcome a product that doesn't deliver value.
- Pause > Cancel: A pause option reduces cancellations by 10-25% by giving users an out that isn't permanent.
- Never make cancellation hard to find (dark pattern) — but do make it a conversation.
- Offer the downgrade before the cancel — some users just need a cheaper option.
- Dunning: Retry payment on day 3, 7, 14 — not day 1 (user may fix naturally).

---

## EXAMPLE

**Input:** "Monthly SaaS churn is 8%. Users cancel mostly in months 2-3."

**Diagnosis:** Early churn (months 2-3) = activation failure, not value failure. Users never got to value.

**Priority fix:** This is actually an onboarding problem, not a retention problem. Use `retention-onboarding` to fix activation first.

**Secondary fixes:** At month 2 check-in email: "Are you getting the value you expected?" + offer a success call. Add pause option to cancel flow.

---
