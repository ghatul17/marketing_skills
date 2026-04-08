# TEMPLATES: Signup Flow CRO

---

## Template 1 — Flow Audit Report

```
CURRENT FLOW: [X] steps, [Y] total fields
COMPLETION RATE: [X%] (benchmark: 60-70% for free trial)

STEP-BY-STEP AUDIT:
| Step | Fields | Drop-off Risk | Recommendation |
|------|--------|---------------|----------------|
| 1 | Email, Password | Low | Keep — add SSO option |
| 2 | Name, Company, Phone, Team Size | HIGH | Remove Phone + Team Size |
| 3 | Plan selection | Medium | Move to post-activation |
| 4 | Credit card | HIGH | Remove for free trial |

FRICTION INVENTORY:
| Friction Type | Example | Severity |
|---------------|---------|----------|
| Required fields | Phone at signup | High |
| Cognitive load | Plan selection before use | Medium |
| Trust | No social proof near form | Medium |
| Technical | No inline validation | Medium |

RECOMMENDED FLOW:
Step 1: Email + Password (or "Continue with Google")
Step 2: First name
→ Immediately show the product
```

## Template 2 — Experiment Prioritization

```
| Priority | Experiment | Hypothesis | Expected Lift |
|----------|------------|------------|---------------|
| P1 | Remove [field] from step [X] | Fewer required fields → higher completion | +15-25% |
| P1 | Add SSO (Google login) | 1-click signup reduces friction | +10-20% |
| P2 | Add social proof near form | Trust signal reduces anxiety | +5-10% |
| P2 | Move plan selection post-signup | Remove premature decision | +10-15% |
| P3 | Improve CTA copy | Specific benefit language converts better | +3-5% |
```

## Template 3 — Ideal SaaS Signup Flow

```
STEP 1 — ACCOUNT CREATION
- "Continue with Google" (SSO — top option)
- OR: Email + Password fields
- CTA: "Create free account"
- Trust: "Join [X] teams. No credit card required."

STEP 2 — PERSONALIZATION (optional, 1 question max)
- "What's your first name?"
- OR: "What will you use [Product] for?" (helps personalize onboarding)
- CTA: "Let's go"

→ IMMEDIATELY SHOW THE PRODUCT
- Pre-loaded with sample data or guided first action
- Collect remaining profile info progressively during use
```
