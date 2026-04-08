# SKILL NAME: Programmatic SEO

---

## PURPOSE
Build SEO page systems at scale — location pages, use-case pages, integration pages, comparison pages, and template-based keyword clusters. Produces a complete programmatic SEO playbook: page template, URL structure, data schema, and content strategy.

---

## WHEN TO USE

**Trigger keywords:** programmatic SEO, landing pages at scale, location pages, integration pages, 1000 pages, template-based SEO, comparison pages, best [X] in [city], [tool] vs [tool] pages, use-case pages, scalable SEO

**Use when:** User wants to rank for hundreds or thousands of similar keyword variations using templated pages.

**Do NOT use when:** User needs a single blog post or page → use `seo-audit-technical` or content writing. User needs site navigation structure → use `seo-site-architecture`.

---

## INPUT REQUIRED
1. **Product/site type**: SaaS, marketplace, e-commerce, directory?
2. **Target keyword pattern**: e.g., "best [tool] for [industry]" or "[tool] in [city]"
3. **Data source**: What data will populate the template? (API, CSV, database, manual?)
4. **Page count target**: How many pages do you want to create?
5. **CMS/platform**: WordPress, Webflow, custom?

---

## OUTPUT STRUCTURE

### Step 1 — Keyword Pattern Analysis
Define the keyword template and estimate search volume per page type.

### Step 2 — URL & Page Architecture
Recommended URL structure, canonical strategy, pagination rules.

### Step 3 — Page Template Design
| Section | Content | Source |
|---------|---------|--------|
| H1 | Dynamic keyword | Template variable |
| Intro | 150-word unique paragraph | Generated |
| Data section | Key stats | Database |
| CTA | | Fixed |

### Step 4 — Content Differentiation Strategy
How to avoid thin content at scale: unique data, user-generated content, dynamic elements.

### Step 5 — Launch & Indexing Plan
Sitemap strategy, crawl budget management, how to roll out in batches.

---

## RULES
- Every page must have unique value — Google will penalize thin duplicate content at scale.
- Internal linking: Each programmatic page should link to 2-3 hub pages and back.
- Indexability threshold: Only index pages with enough unique content to justify a visit.
- Monitor with Search Console immediately after launch — watch for crawl budget issues.
- Avoid creating pages for every combination if data is sparse. Quality > quantity.

---

## EXAMPLE

**Input:** "We're a B2B SaaS. We want to rank for '[our tool] for [industry]' — like 'project management for law firms.'"

**Output (abbreviated):**
- URL pattern: `/for/[industry]/`
- Page count: ~40 industries × 1 page = 40 pages
- Unique content per page: industry-specific pain points (3 bullets), industry-specific use cases (2 examples), 1 customer logo from that industry
- Template H1: "Project Management Software for [Industry] Teams"
- Internal linking: All pages link to `/pricing` and `/features`

---
