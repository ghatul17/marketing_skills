# SKILL NAME: Paid Ads Strategy

---

## PURPOSE
Design and optimize paid advertising campaigns across Google, Meta, and LinkedIn. Covers full campaign architecture — targeting, bidding, budget allocation, funnel structure, and measurement. Produces a ready-to-execute campaign plan with audience segmentation and channel recommendations.

---

## WHEN TO USE

**Trigger keywords:** paid ads, ad campaign, Facebook ads, Google ads, LinkedIn ads, ad strategy, ad budget, ROAS, CPL, CPM, CPC, ad targeting, PPC, paid search, paid social, retargeting

**Use when:**
- User wants to plan or structure a new ad campaign
- User wants to improve ROAS or reduce CPL on existing campaigns
- User needs audience targeting strategy
- User wants to know which ad platform to use and why
- User wants a funnel-based paid acquisition plan

**Do NOT use when:**
- User needs ad copy, hooks, or creative concepts → use `ads-creative-hooks`
- User needs organic social posts → use `social-content-posts`

---

## INPUT REQUIRED

1. **Product/offer**: What are you advertising? What's the price point?
2. **Target audience**: Who are you trying to reach? (role, industry, demographics, interests)
3. **Goal**: Leads? Signups? Sales? Brand awareness?
4. **Budget**: Monthly spend available
5. **Platform preference**: Any existing ad accounts or channel preference?
6. **Current metrics**: What's working, what isn't (if running ads already)?

**Check context first:** If `.agents/product-marketing-context.md` exists, load it. Only ask for what's missing.

---

## OUTPUT STRUCTURE

### Step 1 — Platform Recommendation
Recommend 1-2 platforms with rationale based on audience + offer + budget.

| Platform | Best for | Minimum budget |
|----------|----------|----------------|
| Meta (FB/IG) | B2C, visual products, broad audiences | $30/day |
| Google Search | High-intent, problem-aware buyers | $50/day |
| LinkedIn | B2B, role/company targeting | $100/day |
| YouTube | Awareness, demo-able products | $50/day |

### Step 2 — Campaign Architecture
Define 3-layer funnel:
- **Top of Funnel (TOF)**: Awareness — who to target, what message
- **Middle of Funnel (MOF)**: Consideration — retarget engaged users, deeper message
- **Bottom of Funnel (BOF)**: Conversion — retarget website visitors, trial users, hot leads

### Step 3 — Audience Segments
List 3-5 specific audience segments to test, with targeting parameters for each platform.

### Step 4 — Bidding & Budget Split
Recommend budget allocation across campaign types with bidding strategy for each.

### Step 5 — Measurement Framework
Define: Primary KPI, secondary KPIs, attribution window, what "working" looks like at 30 days.

---

## RULES

- Always match platform to audience — don't default to Meta if audience is B2B.
- Budget minimum: Never recommend a platform below its effective minimum spend.
- Start with 3 audiences max — don't spread budget too thin at launch.
- Test creative before scaling — never scale spend without proven creative.
- Attribution: State the attribution window for each KPI to avoid confusion.
- Never recommend "boost post" — always use Ads Manager or proper campaign structure.
- No vanity metrics: Clicks and impressions are not KPIs without conversion data behind them.

---

## EXAMPLE

**Input:**
> "We're a B2B SaaS selling a project management tool to small agencies. $5k/month budget. Mainly want leads — demo requests."

**Output (abbreviated):**

**Platform**: LinkedIn (primary) + Google Search (secondary)
- LinkedIn reaches agency owners by job title; Google captures in-market searchers.

**Funnel:**
- TOF: LinkedIn Thought Leader Ads — target Agency Owner + Creative Director job titles, 10-50 person companies
- MOF: Retarget LinkedIn video viewers + website visitors with case study ads
- BOF: Google Search — bid on "project management for agencies," "agency workflow tool"

**Budget split:** $3k LinkedIn / $2k Google
**Primary KPI:** Demo requests (cost per demo < $200)
**30-day success signal:** 25+ demos at < $200 CPL

---
