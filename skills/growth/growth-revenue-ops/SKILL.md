# SKILL NAME: Revenue Operations (RevOps)

---

## PURPOSE
Design and optimize the systems connecting marketing, sales, and customer success into a unified revenue engine. Covers lead lifecycle, scoring, routing, CRM automation, and pipeline management. Produces process designs, scoring models, and automation playbooks.

---

## WHEN TO USE

**Trigger keywords:** RevOps, revenue operations, lead scoring, lead routing, MQL, SQL, CRM automation, marketing-to-sales handoff, pipeline management, lead qualification, deal desk, lifecycle stages, leads not getting to sales

**Use when:** User needs to build or fix the systems between marketing and sales.

**Do NOT use when:** User needs cold email copy → use `email-cold-outreach`. User needs pricing decisions → use `pricing-strategy`.

---

## INPUT REQUIRED
1. **GTM motion**: Product-led (PLG), sales-led, or hybrid?
2. **ACV and sales cycle**: Average contract value + days from first touch to closed-won
3. **Current stack**: CRM, MAP, scheduling, enrichment tools
4. **Current state**: How are leads managed today? What's broken?
5. **Goal**: Build from scratch? Fix conversion? Reduce speed-to-lead?

---

## OUTPUT STRUCTURE

### Step 1 — Lead Lifecycle Definition
Define stages: Visitor → Lead → MQL → SQL → Opportunity → Customer

### Step 2 — Scoring Model
Behavioral scoring (actions taken) + Demographic/Firmographic scoring (who they are).
Produce a scoring rubric with threshold for MQL.

### Step 3 — Routing Rules
Who gets which leads? Based on: company size, territory, product, source.

### Step 4 — Handoff Protocol
What triggers a handoff? What info must sales have? SLA for follow-up.

### Step 5 — Automation Playbooks
Key automation sequences: new lead, MQL reached, deal stuck, closed-lost re-engage.

---

## RULES
- Define MQL threshold based on data, not guesswork — start with what historically closes.
- Speed-to-lead matters above all: Leads contacted within 5 minutes convert 9x higher.
- Sales and marketing must agree on MQL definition — document it and get sign-off.
- Enrich leads before routing — don't send a lead to sales without company/role context.
- Review scoring model every quarter — buying behavior changes.

---

## EXAMPLE

**Input:** "Sales-led SaaS, $20k ACV, 45-day sales cycle. Leads are going into HubSpot but salespeople say they're low quality."

**Diagnosis:** Likely a qualification threshold issue — MQL definition is too loose.

**Fix:** Implement lead scoring: +20 for demo request, +10 for pricing page, +5 for each feature page, -10 if company < 10 employees, threshold = 30 points for MQL. Sales only sees 30+ leads. All others go into nurture.

---
