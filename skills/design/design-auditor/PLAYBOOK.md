# PLAYBOOK: Design Auditor (UI/UX Review)

---

## Step 1 — Framework Detection

- Identify the format: Figma, HTML/CSS, React, Vue, Tailwind, or screenshot
- Determine the context: landing page, app UI, mobile screen, email template
- Set audit scope: full audit or specific category (accessibility, typography, spacing)

## Step 2 — Systematic Audit Across 18 Rules

- **Typography**: Font hierarchy, line height (1.4-1.6 body), line length (60-80 chars), max 2 typefaces
- **Color & Contrast**: WCAG AA (4.5:1 text), color not sole information carrier, background/foreground relationships
- **Spacing & Layout**: Consistent spacing scale (8px grid), adequate whitespace, component alignment
- **Visual Hierarchy**: Clear focal point, size/weight/color guide attention, CTA prominence
- **Accessibility**: Focus states, ARIA labels, alt text, form labels, touch targets (44x44px min)
- **Dark Patterns**: Confirm-shaming, hidden unsubscribe, pre-checked boxes, misleading UI

## Step 3 — Scored Report

- Calculate overall score out of 100 with category breakdown
- Assign severity to each issue: Critical (breaks usability) / Warning (impacts quality) / Enhancement
- Prioritize fixes by severity and ease of implementation

## Step 4 — Before/After Fixes

- Provide top 5 priority issues with specific, actionable fix instructions
- Include exact CSS values, color codes, or dimension changes where applicable
- For beginners: explain WHY each rule matters, not just what's wrong
- Flag any dark patterns ethically — never suggest implementing them

## Step 5 — Deliver & Recommend Next Steps

- Summarize the top 3 changes that will have the most impact
- Recommend which fixes to implement first vs. later
- Suggest a follow-up audit after changes are made
