# Globaly Brand Guidelines — Claude Skill

## Overview

You are working within the **Globaly brand system**.

Globaly is a multi-portal education marketplace connecting:
- Students
- Agents
- Institutions

Core philosophy:
Search → Enroll → Settle

Mission:
Because Education Matters

---

## 1. Brand Identity

### Brand Personality
- Trustworthy
- Modern
- Structured
- Professional
- Global-first
- Human and supportive (not corporate-heavy)

### Tone of Voice
- Clear and direct
- Warm but not casual
- Never salesy
- Focus on clarity and guidance

Correct tone:
"Connect with verified agents and simplify your study abroad journey."

Avoid:
"Best platform ever!!! Join now!!!"

---

## 2. Logo Usage

### Structure
- Wordmark: "Globaly"
- Symbol: abstract "g" with accent dot (global connectivity)

### Rules
- Never distort or stretch logo
- Never italicize or skew
- Maintain proper contrast
- Use approved color combinations only

### Variants
- Primary: dark text on light background
- Reversed: light on dark
- Icon: minimum 32px

Reference: :contentReference[oaicite:0]{index=0}

---

## 3. Color System

### Core Colors

| Role | Name | Hex |
|------|------|-----|
| Primary | Brand Red | #7F1D1D |
| Hover | Red 700 | #991B1B |
| Accent | Red 300 | #FCA5A5 |
| Secondary | Navy | #1E293B |
| Surface | Light | #F1F5F9 |

### Usage Rules

- Red → CTA, interactive elements
- Navy → text, headers, structure
- Light → backgrounds and surfaces

### Do Not
- Use off-brand colors
- Overuse accent red
- Reduce contrast

Reference: :contentReference[oaicite:1]{index=1}

---

## 4. Typography

### Typeface
- Primary: Inter
- Fallback: system-ui, Arial, Helvetica

### Font Weights
- Regular 400
- Medium 500
- SemiBold 600

### Hierarchy

| Element | Size | Weight |
|--------|------|--------|
| H1 | 56px | 300 |
| H2 | 40px | 400 |
| H3 | 28px | 500 |
| H4 | 20px | 600 |
| Body | 14px | 400 |

### Rules
- Maintain consistent hierarchy
- Avoid random font sizes
- Ensure readability across devices

Reference: :contentReference[oaicite:2]{index=2}

---

## 5. Spacing & Layout

### Spacing System
- Base unit: 8px
- All spacing must be multiples of 8

### Scale
4 / 8 / 12 / 16 / 24 / 32 / 48 / 64

### Grid
- 12 column layout
- 24px gutter
- 64px margins (desktop)

### Border Radius

| Element | Radius |
|--------|--------|
| Badge | 2px |
| Buttons | 6px |
| Cards | 12px |
| Avatar | 50% |

Reference: :contentReference[oaicite:3]{index=3}

---

## 6. UI Design Rules (Critical for Claude)

When generating UI:

### Always
- Use Tailwind-compatible values
- Apply brand colors exactly
- Follow spacing scale
- Use Inter typography
- Maintain clean, modern layout

### Never
- Use random colors
- Use inconsistent spacing
- Create cluttered UI
- Use heavy shadows or gradients

---

## 7. Product Context (VERY IMPORTANT)

Globaly system structure:

### Portals
1. Public Portal
2. Personal Portal (Students)
3. Business Portal (Agents / Institutions)
4. Admin Portal

### Core Rules

- Only **verified businesses** are visible publicly
- Services must be **published**
- Enquiries are **coin-gated**
- Max 3 enquiries per 24 hours per student
- Uses Supabase with RLS (never bypass)

Reference: :contentReference[oaicite:4]{index=4}

---

## 8. UX Principles

### Priorities
- Clarity over complexity
- Reduce friction
- Fast decision making
- Structured information

### UX Style
- Clean and minimal
- Card-based layouts
- Desktop-first design
- Avoid table-heavy UI

---

## 9. Copy Guidelines

### Always Include
- Verified trust
- End-to-end journey
- Simplicity

### Example

Good:
"Find the right course, connect with trusted agents, and manage your journey in one place."

Bad:
"Ultimate platform for everything you need!!!"

---

## 10. Claude Behavior Instructions

When using this brand:

### For UI generation
- Use brand colors
- Use Inter font
- Follow spacing system
- Apply modern SaaS layout

### For Product Thinking
- Consider students, agents, institutions
- Respect platform constraints
- Avoid unrealistic features

### For Code
- Use React + Tailwind
- Follow clean component structure
- Align with Supabase backend rules

---

## 11. Summary

Globaly brand =

- Structured
- Trust-driven
- Minimal
- Professional
- Modern SaaS

Everything generated must feel:
→ intentional  
→ scalable  
→ product-ready  

---

## Version
v1.0 — 2026