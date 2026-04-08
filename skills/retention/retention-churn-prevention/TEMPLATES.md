# TEMPLATES: Churn Prevention

---

## Template 1 — Cancel Flow Design

```
STEP 1 — User clicks "Cancel"
→ Show: "Before you go — would any of these help?"
  - [ ] Pause my subscription for [1/2/3] months
  - [ ] Downgrade to a cheaper plan
  - [ ] Talk to someone who can help
  - [ ] I still want to cancel

STEP 2 — If "I still want to cancel"
→ Show one-time offer: "[Get 50% off for 2 months]" or "[$X credit applied]"
  - [ ] Accept offer (return to active)
  - [ ] No thanks, continue canceling

STEP 3 — Reason Collection (required)
→ "Help us improve — why are you leaving?"
  - [ ] Too expensive
  - [ ] Not using it enough
  - [ ] Missing features I need
  - [ ] Switching to another tool
  - [ ] Other: [text field]

STEP 4 — Confirmation
→ "Your subscription will end on [date]. You can reactivate anytime."
→ Trigger: win-back sequence starts in 7 days
```

## Template 2 — At-Risk Intervention Sequence

```
TRIGGER: User matches at-risk signals ([criteria])

EMAIL 1 (Day 0 — Check-in):
Subject: "Are you getting what you need from [Product]?"
Body: "I noticed you haven't [key action] recently. Is everything working well? Reply and I'll personally help. — [Name]"

EMAIL 2 (Day 3 — Value reminder):
Subject: "Did you know you can [underused feature]?"
Body: "[Feature] is one of the most popular tools in [Product]. Here's a 2-minute walkthrough: [link]"

IN-APP (Day 5 — Offer):
"We noticed you might need some help. [Book a free success call] — we'll set everything up for you."

EMAIL 3 (Day 10 — Social proof):
Subject: "How [Customer] uses [Product] to [outcome]"
Body: Quick case study showing a similar customer getting value.
```

## Template 3 — Win-Back Sequence

```
EMAIL 1 (Day 7 after cancel):
Subject: "We miss you — here's what's new"
Body: "[1-2 updates since they left]. Your data is still saved. Reactivate anytime: [link]"

EMAIL 2 (Day 30 after cancel):
Subject: "[Special offer] to come back"
Body: "[Discount or credit offer]. We've improved [thing they complained about]. [Link to reactivate]"

EMAIL 3 (Day 90 after cancel):
Subject: "Quick question"
Body: "It's been a while — I'd love to know if there's anything we could have done differently. Reply with any feedback? It genuinely helps. — [Name]"
```
