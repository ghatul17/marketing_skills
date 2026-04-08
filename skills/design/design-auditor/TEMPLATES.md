# TEMPLATES: Design Auditor (UI/UX Review)

---

## Template 1 — Full Audit Report

```
DESIGN: [Name / URL / file reference]
TYPE: [Landing page / App UI / Mobile screen / Email]
FRAMEWORK: [Figma / React / Tailwind / HTML-CSS / Screenshot]

OVERALL SCORE: [X]/100

CATEGORY SCORES:
| Category | Score | Issues |
|----------|-------|--------|
| Typography | [X]/20 | [Summary] |
| Color & Contrast | [X]/20 | [Summary] |
| Spacing & Layout | [X]/20 | [Summary] |
| Visual Hierarchy | [X]/15 | [Summary] |
| Accessibility | [X]/15 | [Summary] |
| Dark Patterns | [X]/10 | [Summary] |

TOP 5 ISSUES:
1. [Severity] — [Issue]: [Specific fix]
2. [Severity] — [Issue]: [Specific fix]
3. [Severity] — [Issue]: [Specific fix]
4. [Severity] — [Issue]: [Specific fix]
5. [Severity] — [Issue]: [Specific fix]
```

## Template 2 — Accessibility Quick Check

```
WCAG AA COMPLIANCE CHECK:

| Check | Status | Details |
|-------|--------|---------|
| Text contrast (4.5:1) | [Pass/Fail] | [Current ratio] — fix: [new color] |
| Focus states visible | [Pass/Fail] | [Which elements missing] |
| Alt text on images | [Pass/Fail] | [Which images missing] |
| Form labels associated | [Pass/Fail] | [Which forms] |
| Touch targets (44x44px) | [Pass/Fail] | [Which elements too small] |
| Color-only information | [Pass/Fail] | [Where color is sole indicator] |
| ARIA labels on interactive | [Pass/Fail] | [Which elements] |

PRIORITY FIXES:
1. [Fix] — [Why it matters for users]
2. [Fix] — [Why it matters for users]
3. [Fix] — [Why it matters for users]
```

## Template 3 — Typography & Spacing Audit

```
TYPOGRAPHY:
| Element | Current | Recommended | Issue |
|---------|---------|-------------|-------|
| H1 | [size/weight/font] | [recommendation] | [issue or "OK"] |
| H2 | [size/weight/font] | [recommendation] | [issue or "OK"] |
| Body | [size/weight/font] | [recommendation] | [issue or "OK"] |
| Line height | [current] | 1.4-1.6 for body | [issue or "OK"] |
| Line length | [X chars] | 60-80 chars | [issue or "OK"] |
| Font count | [X fonts] | Max 2 | [issue or "OK"] |

SPACING:
| Element | Current | Recommended | Issue |
|---------|---------|-------------|-------|
| Base unit | [current] | 8px grid | [issue or "OK"] |
| Section spacing | [current] | [recommendation] | [issue or "OK"] |
| Component padding | [current] | [recommendation] | [issue or "OK"] |
| Alignment | [current] | [recommendation] | [issue or "OK"] |
```
