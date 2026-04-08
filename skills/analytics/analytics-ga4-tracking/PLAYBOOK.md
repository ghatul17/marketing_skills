# PLAYBOOK: Analytics Tracking (GA4 / GTM)

---

## Step 1 — Business Goal Alignment

- Identify the 1-3 most important business outcomes to measure
- Map each outcome to a trackable user action (signup, demo request, purchase)
- Determine which platform handles what: GA4 for analysis, GTM for tag deployment
- Check existing setup: What's already tracking? What's broken or missing?

## Step 2 — Event Tracking Plan

- Define all events using snake_case, verb_noun format (e.g., `sign_up`, `click_cta`)
- For each event: specify trigger condition, parameters, and business purpose
- Categorize events: conversion events (high-value) vs. engagement events (behavioral)
- Keep conversion events limited — too many pollutes reporting

## Step 3 — GTM Configuration

- Create tags, triggers, and variables for each event
- Use dataLayer pushes for SPA frameworks (React, Vue) — standard pageviews won't fire on route changes
- Set up trigger groups for complex conditions (e.g., form submit + thank you page)
- Organize tags with naming convention: `GA4 - [Event Name]`

## Step 4 — GA4 Conversion Setup

- Mark only high-value events as conversions in GA4
- Configure custom dimensions and metrics for key parameters
- Set up GA4 Explorations or custom reports for ongoing monitoring
- Create audiences based on conversion events for remarketing

## Step 5 — Testing & Validation

- Test every event in GTM Preview Mode before publishing
- Verify parameters in GA4 DebugView — confirm data appears correctly
- Check no PII (email, name) is being sent in event parameters
- Document the tracking plan for the team — what fires, where, why
