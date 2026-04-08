# SKILL NAME: Analytics Tracking (GA4 / GTM)

---

## PURPOSE
Design and implement analytics tracking plans for GA4 and Google Tag Manager. Produces a complete event tracking schema, conversion setup, GTM container configuration, and a measurement framework aligned to business goals.

---

## WHEN TO USE

**Trigger keywords:** analytics tracking, GA4 setup, GTM, Google Tag Manager, event tracking, conversion tracking, analytics plan, tracking plan, measure marketing, GA4 events, custom events, goal setup, GA4 configuration

**Use when:** User needs to set up, audit, or improve analytics and conversion tracking.

---

## INPUT REQUIRED
1. **Platform**: GA4 only / GTM / Both?
2. **Site type**: SaaS / E-commerce / Lead gen / Content?
3. **Primary conversion**: What's the most important thing to track? (Demo, signup, purchase)
4. **Current tracking**: Is there existing GA4/GTM setup? What's broken or missing?
5. **Stack**: What CMS/platform? (WordPress, Webflow, Shopify, custom?)

---

## OUTPUT STRUCTURE

### Step 1 — Tracking Plan
| Event name | Trigger | Parameters | Purpose |
|------------|---------|------------|---------|
| `sign_up` | Form submit | `method`, `plan` | Primary conversion |
| `demo_request` | Form submit | `source` | Sales lead |
| `scroll_depth` | 50%, 75%, 100% scroll | `page_path` | Engagement |

### Step 2 — GTM Configuration
Trigger setup + Tag setup + Variable setup for each event.

### Step 3 — GA4 Conversion Marking
Which events to mark as conversions in GA4 and why.

### Step 4 — Dashboard / Report Setup
Which GA4 reports and dimensions to set up for ongoing monitoring.

### Step 5 — Testing Protocol
How to verify tracking is firing correctly before going live.

---

## RULES
- Naming convention: `snake_case`, verb_noun format (`sign_up`, `click_cta`, `view_pricing`).
- Only mark high-value events as conversions — too many conversions pollutes reports.
- Always test in GTM Preview Mode before publishing.
- Use GA4 DebugView to verify event parameters.
- Don't track PII (email, name) in GA4 event parameters — it violates Google's ToS.
- Use dataLayer for SPA (React, Vue) apps — standard page view tracking doesn't fire on route changes.

---

## EXAMPLE

**Input:** "SaaS product. Need to track: signups, demo requests, trial starts, and feature usage."

**Priority events:**
1. `sign_up` — on account creation success page
2. `demo_request` — on demo form submit
3. `trial_start` — on first login after signup
4. `feature_used` — on key feature interaction (with `feature_name` parameter)

**GTM setup:** 4 tags, each triggered by matching dataLayer push events from the app. `sign_up` and `demo_request` marked as GA4 conversions.

---
