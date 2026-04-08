# TEMPLATES: Analytics Tracking (GA4 / GTM)

---

## Template 1 — Event Tracking Plan

```
| Event Name | Trigger | Parameters | Conversion? | Purpose |
|------------|---------|------------|-------------|---------|
| sign_up | Account creation success | method, plan_type | Yes | Primary conversion |
| demo_request | Demo form submit | source, utm_campaign | Yes | Sales lead tracking |
| click_cta | CTA button click | cta_text, page_path | No | Engagement signal |
| scroll_depth | 50%, 75%, 100% scroll | page_path, percent | No | Content engagement |
| view_pricing | Pricing page load | source, referrer | No | Purchase intent signal |
| trial_start | First login post-signup | plan_type | Yes | Activation tracking |
| feature_used | Key feature interaction | feature_name | No | Product engagement |
```

## Template 2 — GTM Tag Configuration

```
TAG NAME: GA4 - [Event Name]
Tag Type: Google Analytics: GA4 Event
Configuration Tag: [Your GA4 config tag]
Event Name: [event_name]

EVENT PARAMETERS:
| Parameter | Value |
|-----------|-------|
| [param_1] | {{DLV - param_1}} |
| [param_2] | {{DLV - param_2}} |

TRIGGER:
Name: [Trigger description]
Type: Custom Event / Form Submission / Click / Page View
Condition: Event name equals [dataLayer event name]

NOTES:
- dataLayer push format: dataLayer.push({ event: '[event_name]', param_1: 'value' })
- For SPA: ensure push fires on route change, not just page load
```

## Template 3 — Measurement Dashboard Setup

```
REPORT NAME: [Business Goal] Tracking Dashboard

KEY METRICS:
1. Conversion rate: [Event] / Sessions
2. Conversion volume: [Event] count by day/week
3. Source breakdown: [Event] by traffic source
4. Funnel drop-off: Step 1 → Step 2 → Step 3 completion rates

GA4 EXPLORATION:
- Type: Funnel Exploration
- Steps: [Page view] → [Engagement event] → [Conversion event]
- Breakdown: Source / Medium
- Date range: Last 30 days (rolling)

ALERTS:
- Conversion rate drops > 20% week-over-week
- Zero conversions for 24+ hours (tracking may be broken)
```
