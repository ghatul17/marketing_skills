# PLAYBOOK: A/B Test Setup

---

## Step 1 — Hypothesis Formation

- State the hypothesis: "If we [change X], then [metric Y] will increase by [Z%] because [reason]"
- Ground the reason in evidence: user behavior data, heatmaps, session recordings, or best practices
- Define minimum detectable effect (MDE) — the smallest lift worth detecting
- Confirm the test is worth running: Can you reach significance in 4-6 weeks?

## Step 2 — Test Design

- Define Control (A) and Variant (B) clearly — what changes, what stays the same
- Test ONE variable at a time — isolate the change so results are attributable
- Ensure both variants are technically identical except for the tested element
- Document visual/copy differences in a comparison table

## Step 3 — Sample Size & Duration

- Calculate required sample size: baseline rate + MDE + 95% confidence + 80% power
- Estimate test duration based on daily traffic volume
- If duration exceeds 6 weeks, the traffic is too low — just ship the change
- Plan for minimum 2 full business cycles (usually 2 weeks) regardless of sample size

## Step 4 — Metrics Definition

- Set primary metric (the one being optimized)
- Set 1-2 secondary metrics (ensure no negative side effects)
- Set guardrail metrics (must not drop — e.g., quality, revenue, activation rate)
- Pre-register all metrics before launch to avoid cherry-picking

## Step 5 — Results Interpretation

- Wait until full sample size reached AND minimum 2 weeks elapsed
- Check for statistical significance (p < 0.05)
- Verify equal traffic split and no technical anomalies
- If inconclusive: the change doesn't matter enough — ship whichever is simpler
