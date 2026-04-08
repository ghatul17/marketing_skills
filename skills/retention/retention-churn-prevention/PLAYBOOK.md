# PLAYBOOK: Churn Prevention

---

## Step 1 — Churn Diagnosis

- Classify churn type: voluntary (chose to leave) vs. involuntary (payment failed)
- Classify timing: early churn (< 90 days) vs. late churn (> 90 days)
- Early churn = activation failure (users never got to value) — fix onboarding first
- Late churn = value failure (product stopped meeting needs) — fix the product or retention tactics

## Step 2 — At-Risk Signal Definition

- Identify behavioral signals that predict churn 14-30 days before it happens
- Common signals: login frequency drop, feature usage decline, support ticket spike
- Build an at-risk scoring model based on these signals
- Set thresholds: when does a user move from "active" to "at-risk"?

## Step 3 — Cancel Flow Optimization

- Offer a pause option before cancel (reduces cancellations 10-25%)
- Offer a downgrade path before cancel (some users just need a cheaper option)
- Present a one-time offer at the moment of cancel (discount or credit)
- Require reason collection (feeds future prevention strategy)
- Never make cancellation hard to find — but make it a conversation

## Step 4 — Proactive Retention Campaigns

- For at-risk users: trigger email/in-app intervention sequences
- Month 2 check-in: "Are you getting the value you expected?" + offer success call
- Usage milestone emails: "You haven't used [key feature] in 14 days"
- Re-engagement campaigns for users who go silent

## Step 5 — Win-Back & Dunning

- Win-back sequence: 7 days, 30 days, 90 days after cancel
- Each email: different angle (what's new, special offer, feedback request)
- Dunning (failed payments): retry on day 3, 7, 14 — not day 1
- Final warning before involuntary cancel with clear action to update payment
