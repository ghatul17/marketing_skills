# TEMPLATES: Revenue Operations (RevOps)

---

## Template 1 — Lead Scoring Rubric

```
BEHAVIORAL SCORING (actions):
| Action | Score | Rationale |
|--------|-------|-----------|
| Demo request | +20 | Highest intent signal |
| Pricing page visit | +10 | Evaluating cost |
| Feature page visit | +5 | Exploring product |
| Blog post read | +2 | Early awareness |
| Email opened | +1 | Minimal engagement |
| Webinar attended | +15 | High engagement |
| Free trial started | +25 | Product engagement |

DEMOGRAPHIC/FIRMOGRAPHIC SCORING (who):
| Attribute | Score | Rationale |
|-----------|-------|-----------|
| ICP company size | +15 | Best-fit company |
| Decision-maker title | +10 | Right buyer |
| Target industry | +5 | Good market fit |
| Company < 10 employees | -10 | Below minimum viable |
| Personal email (gmail) | -5 | Likely not B2B buyer |

MQL THRESHOLD: [X] points
REVIEW CADENCE: Quarterly
```

## Template 2 — Lead Lifecycle & Handoff SLA

```
LIFECYCLE STAGES:
| Stage | Definition | Criteria to Advance |
|-------|-----------|-------------------|
| Visitor | Anonymous site visitor | Identifies (form fill, signup) |
| Lead | Known contact | Enriched with company data |
| MQL | Marketing Qualified | Score reaches [X] threshold |
| SQL | Sales Qualified | Sales accepts after review |
| Opportunity | Active deal | Discovery call completed |
| Customer | Closed-won | Contract signed |

HANDOFF SLA:
- MQL → Sales notification: Instant (automated)
- Sales first contact: Within [X] hours
- Sales accepts/rejects: Within [X] hours
- If rejected: returned to nurture with reason code

FEEDBACK LOOP:
- Sales provides lead quality rating (1-5) weekly
- Marketing reviews rejection reasons monthly
- Scoring model adjusted quarterly based on close data
```

## Template 3 — Automation Playbooks

```
AUTOMATION 1 — New Lead Alert
Trigger: New lead created in CRM
Action: Enrich lead (Clearbit/Apollo) → Score → Route to owner → Slack alert

AUTOMATION 2 — MQL Reached
Trigger: Lead score reaches [X]
Action: Notify assigned sales rep → Create task → Start sales sequence

AUTOMATION 3 — Deal Stuck
Trigger: Opportunity in same stage for [X] days
Action: Alert rep manager → Send re-engagement email to contact

AUTOMATION 4 — Closed-Lost Re-Engage
Trigger: Opportunity marked closed-lost
Action: Wait 30 days → Add to re-engagement nurture → Score resets

AUTOMATION 5 — Speed-to-Lead Monitor
Trigger: MQL created
Action: If no sales activity within [X] hours → Escalate to manager
```
