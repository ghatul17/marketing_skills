# CHECKLIST: Analytics Tracking (GA4 / GTM)

---

## Planning

- [ ] Business goals identified (what outcomes matter most)
- [ ] Primary conversion events defined (max 3-5)
- [ ] Event naming follows snake_case, verb_noun convention
- [ ] Each event has clear trigger, parameters, and purpose documented
- [ ] No PII in event parameters (no email, name, phone)

## GTM Setup

- [ ] GA4 configuration tag created with correct Measurement ID
- [ ] Tags created for each event with proper naming convention
- [ ] Triggers configured correctly (custom event, form submit, click, etc.)
- [ ] Variables defined for all dataLayer values
- [ ] dataLayer implemented in app code for SPA frameworks
- [ ] Tag firing order set correctly (config tag fires first)

## GA4 Configuration

- [ ] High-value events marked as conversions
- [ ] Custom dimensions created for key parameters
- [ ] Data retention set to 14 months (not default 2 months)
- [ ] Google Signals enabled (if applicable)
- [ ] Audiences created for remarketing based on key events
- [ ] Key reports or Explorations configured

## Testing

- [ ] Every tag tested in GTM Preview Mode
- [ ] Events verified in GA4 DebugView
- [ ] Parameters confirmed — correct values passing through
- [ ] Cross-browser testing completed (Chrome, Safari, Firefox)
- [ ] Mobile testing completed
- [ ] SPA route changes firing correctly (not just initial page load)

## Go-Live

- [ ] GTM container published (not just in preview)
- [ ] GA4 Realtime report confirms live data flowing
- [ ] Tracking plan documented and shared with team
- [ ] Alert set for zero-conversion days (catch broken tracking)
- [ ] 48-hour post-launch data check scheduled
