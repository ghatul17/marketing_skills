# TEMPLATES: Onboarding CRO (User Activation)

---

## Template 1 — Activation Funnel Audit

```
PRODUCT: [Product name]
AHA MOMENT: [The action that predicts retention]

CURRENT FUNNEL:
| Step | Action | Completion Rate | Drop-off | Severity |
|------|--------|----------------|----------|----------|
| 1 | [Signup complete] | 100% (baseline) | — | — |
| 2 | [Profile setup] | [X%] | [Y%] | [H/M/L] |
| 3 | [Team invite] | [X%] | [Y%] | [H/M/L] |
| 4 | [First project created] ← AHA | [X%] | [Y%] | [H/M/L] |

7-DAY ACTIVATION RATE: [X%] of signups reach aha moment
BENCHMARK: [Target %]
BIGGEST DROP-OFF: Step [X] — loses [Y%] of users

RECOMMENDED FIX:
Move [aha moment action] to step [1 or 2]. Defer [setup steps] to after first value.
```

## Template 2 — Friction Inventory

```
| Step | Friction Type | Description | Severity | Fix |
|------|---------------|-------------|----------|-----|
| [Step] | Required field | [Asking for X before value] | High | Defer to post-activation |
| [Step] | Empty state | [Blank dashboard, no guidance] | High | Pre-populate or add prompt |
| [Step] | Cognitive load | [Too many choices upfront] | Medium | Default to most common |
| [Step] | Technical | [Slow load, broken on mobile] | High | Fix performance |
| [Step] | Tour overload | [10-step product tour] | Medium | Reduce to 3 essential steps |

EXPERIMENTS (prioritized):
| Priority | Experiment | Hypothesis | Expected Lift |
|----------|------------|------------|---------------|
| P1 | [Move aha moment to step 1] | [Faster value → higher activation] | +30-50% |
| P1 | [Remove step X] | [One fewer step → less drop-off] | +15-25% |
| P2 | [Add guided first action] | [Clear next step → less confusion] | +10-20% |
| P3 | [Improve empty state] | [Motivation > blank screen] | +5-10% |
```

## Template 3 — Onboarding Email Sequence

```
TRIGGER: New user signs up

EMAIL 1 (Day 0 — Welcome):
Subject: "Your account is ready — start here"
Goal: Get them to complete the aha moment action
CTA: "[Create your first project]" (direct link to action)

EMAIL 2 (Day 2 — Teach):
Subject: "The #1 thing [role]s do in their first week"
Goal: Show them the highest-value action
CTA: "[Try it now — takes 5 minutes]"

EMAIL 3 (Day 5 — Unblock):
Subject: "Stuck? Here's what usually helps"
Goal: Overcome common activation blockers
CTA: "[Watch 2-min walkthrough]" or "[Reply for help]"

EMAIL 4 (Day 9 — Social proof):
Subject: "How [Customer] got results in their first week"
Goal: Show what's possible
CTA: "[See their setup]"

BRANCHING:
- If user completes aha moment → skip remaining onboarding emails
- If no opens after email 3 → branch to re-engagement
```
