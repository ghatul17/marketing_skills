# SKILL NAME: Design Auditor (UI/UX Review)

---

## PURPOSE
Audit designs against 18 professional design rules — covering typography, color contrast, spacing, visual hierarchy, accessibility (WCAG), dark patterns, and responsive design. Works with Figma files, HTML/CSS, React, Vue, and Tailwind. Produces a scored audit report with before/after fix recommendations.

---

## WHEN TO USE

**Trigger keywords:** design audit, UI review, accessibility check, WCAG, a11y, color contrast, design critique, typography check, spacing issues, visual hierarchy, pixel perfect, Figma audit, CSS review, dark patterns, ethical design, does this look good, check my design

**Use when:** User wants professional feedback on a UI, design, or layout.

---

## INPUT REQUIRED
1. **What to audit**: Figma URL / Screenshot / Code (HTML, CSS, React, Vue, Tailwind)
2. **Audit scope**: Full audit OR specific category (accessibility / typography / spacing / etc.)
3. **Context**: What is this design for? (Landing page, app, mobile, email)
4. **Priority**: Speed feedback or thorough analysis?

---

## OUTPUT STRUCTURE

### Step 1 — Framework Detection
Auto-detect: Figma / HTML / React / Vue / Tailwind / Plain CSS

### Step 2 — Audit Across 18 Rules

**Typography**
- Font size hierarchy (H1 > H2 > body)
- Line height (1.4-1.6 for body)
- Maximum line length (60-80 characters)
- Font pairing (max 2 typefaces)

**Color & Contrast**
- Text contrast (WCAG AA: 4.5:1, AAA: 7:1)
- Color meaning (not color-only information)
- Background/foreground relationships

**Spacing & Layout**
- Consistent spacing scale (8px grid or similar)
- Adequate whitespace
- Component alignment

**Visual Hierarchy**
- Clear focal point
- Size, weight, and color used to guide attention
- CTA prominence

**Accessibility**
- Focus states visible
- ARIA labels on interactive elements
- Alt text on images
- Form label associations
- Touch target size (44×44px minimum)

**Dark Patterns**
- Confirm-shaming copy
- Hidden unsubscribe
- Pre-checked boxes
- Misleading UI (fake urgency, disguised ads)

### Step 3 — Scored Report
Overall score out of 100 + breakdown by category.

### Step 4 — Before/After Fixes
Top 5 priority issues with specific, actionable fixes.

---

## RULES
- Respond in the language of the user's message.
- Severity: 🔴 Critical (breaks usability/accessibility) / 🟡 Warning (impacts quality) / 🟢 Enhancement (nice to have).
- For beginners: explain why each rule matters, not just what's wrong.
- Flag dark patterns ethically — never suggest implementing them.
- WCAG minimum: AA compliance for any commercial product.

---

## EXAMPLE

**Input:** "Check my landing page design [screenshot attached]"

**Report (abbreviated):**

**Overall score: 71/100**

🔴 **Critical — Color contrast (3.2:1 on hero text)**: WCAG requires 4.5:1 minimum. Change text from `#8a8a8a` to `#595959` to pass AA.

🟡 **Warning — CTA button too small (32px height)**: Minimum touch target is 44px. Increase to `min-height: 44px`.

🟡 **Warning — No focus styles on nav links**: Keyboard users can't see where they are. Add `:focus-visible { outline: 2px solid #0070f3; }`.

🟢 **Enhancement — Line length on body text (96 chars)**: Optimal is 60-80. Consider `max-width: 65ch` on paragraphs.

---
