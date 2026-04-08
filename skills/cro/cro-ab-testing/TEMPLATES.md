# TEMPLATES: A/B Test Setup

---

## Template 1 — Test Plan Document

```
TEST NAME: [Descriptive name — e.g., "CTA Button Copy Test"]
DATE: [Start date] → [Projected end date]

HYPOTHESIS:
If we [specific change], then [metric] will increase by [X%]
because [evidence-based reason].

VARIANTS:
| | Control (A) | Variant (B) |
|--|-------------|-------------|
| Change | [Current state] | [Proposed change] |
| Everything else | Identical | Identical |

SAMPLE SIZE:
- Baseline rate: [X%]
- MDE: [Y%]
- Required per variant: [N visitors]
- Estimated duration: [N days] at [daily traffic]

METRICS:
- Primary: [Metric being optimized]
- Secondary: [Supporting metric]
- Guardrail: [Must not drop — e.g., activation rate]

DECISION RULES:
- Winner: Variant with statistically significant lift (p < 0.05)
- Minimum runtime: 14 days
- If inconclusive after [N] weeks: ship [default choice]
```

## Template 2 — Results Report

```
TEST NAME: [Name]
DURATION: [Start] → [End] ([N] days)
TRAFFIC: [N] total visitors ([N] per variant)

RESULTS:
| Metric | Control | Variant | Lift | Significance |
|--------|---------|---------|------|-------------|
| [Primary] | [X%] | [Y%] | [+/-Z%] | [p-value] |
| [Secondary] | [X%] | [Y%] | [+/-Z%] | [p-value] |
| [Guardrail] | [X%] | [Y%] | [+/-Z%] | [p-value] |

DECISION: [Ship Variant / Keep Control / Inconclusive]
RATIONALE: [Why — based on data, not gut]
NEXT TEST: [What to test next based on learnings]
```

## Template 3 — Quick Feasibility Check

```
Can we run this test?

Current conversion rate: [X%]
Daily traffic to element: [N visitors]
Desired MDE: [Y% lift]
Required sample: [N per variant]
Estimated duration: [N days]

VERDICT:
- [ ] Under 4 weeks → GO — run the test
- [ ] 4-6 weeks → BORDERLINE — run only if high-stakes
- [ ] Over 6 weeks → SKIP — just ship the change
```
