# CHECKLIST: A/B Test Setup

---

## Pre-Test Planning

- [ ] Hypothesis written in "If/then/because" format
- [ ] Evidence supports the hypothesis (not just a hunch)
- [ ] Only ONE variable changes between control and variant
- [ ] Minimum detectable effect defined
- [ ] Sample size calculated (baseline + MDE + 95% confidence + 80% power)
- [ ] Test duration estimated — feasible within 4-6 weeks

## Metrics

- [ ] Primary metric defined (single metric being optimized)
- [ ] Secondary metric(s) defined
- [ ] Guardrail metric(s) defined (must not drop)
- [ ] All metrics pre-registered before launch
- [ ] Tracking confirmed — events firing correctly for all metrics

## Technical Setup

- [ ] Traffic split is truly random (50/50)
- [ ] Both variants load correctly on desktop and mobile
- [ ] No flicker or layout shift when variant loads
- [ ] Test tool configured properly (Optimizely, VWO, GrowthBook, etc.)
- [ ] QA both variants in staging before going live

## During the Test

- [ ] Do NOT peek at results before minimum duration
- [ ] Do NOT stop the test early if one variant "looks" like it's winning
- [ ] Minimum 2 full business cycles (14 days) before reading
- [ ] Monitor for technical issues only (broken pages, tracking failures)
- [ ] Check traffic split remains equal

## Post-Test

- [ ] Full sample size reached
- [ ] Statistical significance confirmed (p < 0.05)
- [ ] Guardrail metrics checked — no negative side effects
- [ ] Equal traffic split verified
- [ ] Results documented with decision and rationale
- [ ] Winner shipped to 100% of traffic
- [ ] Next test hypothesis queued based on learnings
