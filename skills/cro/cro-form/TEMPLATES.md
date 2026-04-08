# TEMPLATES: Form CRO (Lead Capture Forms)

---

## Template 1 — Field Audit Matrix

```
FORM: [Form name / page URL]
CURRENT FIELDS: [X] fields
CURRENT CONVERSION RATE: [X%]

| Field | Currently Required? | Needed Before Value? | Recommendation |
|-------|--------------------|--------------------|----------------|
| First Name | Yes | Yes | KEEP |
| Last Name | Yes | No | REMOVE — use first name only |
| Work Email | Yes | Yes | KEEP — label as "Work email" |
| Phone | Yes | No | REMOVE — collect on sales call |
| Company | Yes | No | REMOVE — detect from email domain |
| Industry | Yes | No | REMOVE — defer to sales |
| Team Size | Yes | No | REMOVE — defer to sales |
| Message | Optional | No | KEEP as optional |

RECOMMENDED: [X] fields (down from [Y])
EXPECTED LIFT: +[X-Y%] submission rate
```

## Template 2 — Optimized Form Copy

```
HEADLINE: [What they get — not what they do]
  Bad: "Contact Us"
  Good: "Get your free [resource] in 60 seconds"

FIELD LABELS:
- "First name" (not "Full name")
- "Work email" (not "Email address")
- [Optional field]: "[Question]" with placeholder text

CTA BUTTON: "[Action verb] + [benefit]"
  Bad: "Submit"
  Good: "Get instant access" / "Send me the guide" / "Book my demo"

TRUST LINE (below CTA):
  "[Social proof]. No spam — unsubscribe anytime."
  Example: "Join 5,200 marketers. No spam — unsubscribe anytime."

POST-SUBMIT MESSAGE:
  "Done! Check your inbox for [what they get]. (Check spam if you don't see it in 2 minutes.)"
```

## Template 3 — Form A/B Test Plan

```
TEST: [Current form] vs. [Optimized form]

| Element | Control | Variant |
|---------|---------|---------|
| Fields | [X] fields | [Y] fields |
| CTA | "[Current]" | "[Optimized]" |
| Trust signal | None | "[Social proof line]" |
| Layout | [Current] | [Single column, full-width CTA] |

HYPOTHESIS: Reducing fields from [X] to [Y] and adding trust copy
will increase submission rate by [Z%].

PRIMARY METRIC: Form submission rate
GUARDRAIL: Lead quality (% that becomes SQL)
```
