# SKILL NAME: Brand Guidelines

---

## PURPOSE
Apply and enforce brand colors, typography, and visual identity standards across any marketing artifact. Produces brand-consistent documents, presentations, and code by applying official brand guidelines.

---

## WHEN TO USE

**Trigger keywords:** brand guidelines, brand colors, brand typography, visual identity, brand styling, brand consistency, apply brand, on-brand, brand standards, brand kit, brand colors, Anthropic brand

**Use when:** User wants to apply specific brand identity to any artifact.

---

## INPUT REQUIRED
1. **Artifact type**: Presentation / Document / Code / HTML / Design file?
2. **Brand**: Which brand? (Anthropic default, or user provides their own?)
3. **Content**: The artifact to brand
4. **Priority elements**: Specific things to focus on (colors only? typography only? both?)

---

## OUTPUT STRUCTURE

### Step 1 — Brand Specification
Document the exact brand standards to apply.

### Step 2 — Application Plan
Map each brand element to each artifact element.

### Step 3 — Apply & Deliver
Brand-consistent artifact with change notes.

---

## DEFAULT BRAND (ANTHROPIC)

### Colors
| Role | Hex | Use |
|------|-----|-----|
| Dark | `#141413` | Primary text, dark backgrounds |
| Light | `#faf9f5` | Light backgrounds |
| Mid Gray | `#b0aea5` | Secondary elements |
| Light Gray | `#e8e6dc` | Subtle backgrounds |
| Orange (accent) | `#d97757` | Primary accent |
| Blue (accent) | `#6a9bcc` | Secondary accent |
| Green (accent) | `#788c5d` | Tertiary accent |

### Typography
- Headings (24pt+): Poppins (fallback: Arial)
- Body text: Lora (fallback: Georgia)

---

## RULES
- When applying a custom brand, ask for hex codes, fonts, and logo before proceeding.
- Maintain accessible color contrast (WCAG AA minimum: 4.5:1 for body text).
- Don't mix more than 2-3 accent colors in a single artifact.
- Cycle accent colors systematically — don't default to one accent for everything.

---

## EXAMPLE

**Input:** "Apply Anthropic brand to my pitch deck slides."

**Actions:**
- Replace all background colors with `#faf9f5` (light) or `#141413` (dark)
- Change all heading fonts to Poppins
- Change body copy to Lora
- Replace accent colors with `#d97757` (orange) for CTAs and key highlights
- Replace secondary accents with `#6a9bcc` (blue)

---
