# SKILL NAME: SEO Audit (Technical)

---

## PURPOSE
Diagnose and fix SEO problems on a website. Covers technical SEO, on-page optimization, content quality, Core Web Vitals, crawl/indexing issues, and recovery from Google algorithm updates. Produces a prioritized audit report with specific, actionable fixes.

---

## WHEN TO USE

**Trigger keywords:** SEO audit, technical SEO, why not ranking, lost rankings, traffic dropped, SEO issues, meta tags review, SEO health check, Google update, page speed, core web vitals, crawl errors, indexing issues, not showing up in Google

**Use when:** User has SEO problems or wants a site health check.

**Do NOT use when:**
- Building pages at scale → use `seo-programmatic`
- Adding structured data → use `seo-schema-markup`
- Optimizing for AI search engines → use `seo-ai-search`

---

## INPUT REQUIRED
1. **Site URL**: What site are we auditing?
2. **Site type**: SaaS, e-commerce, blog, local, etc.
3. **Primary SEO goal**: Rank for specific keywords? Recover traffic? Fix crawl issues?
4. **Current state**: Any known issues? Recent traffic drops? Recent migrations?
5. **Tools access**: Google Search Console? GA4? Screaming Frog?

---

## OUTPUT STRUCTURE

### Step 1 — Site Analysis
Crawl/read the site and check:
- Title tags, meta descriptions (missing, duplicate, too long)
- H1/H2 structure
- URL structure (descriptive, clean, no parameters)
- Internal linking
- Page load speed signals
- Mobile responsiveness
- Indexability (robots.txt, noindex tags, canonical tags)

### Step 2 — Issues List (Prioritized)
| Priority | Issue | Page(s) | Impact | Fix |
|----------|-------|---------|--------|-----|
| P1 (Critical) | | | | |
| P2 (High) | | | | |
| P3 (Medium) | | | | |

### Step 3 — Quick Wins (< 1 week to fix)
List 3-5 changes that will have immediate impact.

### Step 4 — 90-Day Roadmap
What to fix in weeks 1-2, 3-4, and months 2-3.

---

## RULES
- Prioritize by impact × ease. Don't start with the hardest fix.
- Schema markup detection: `web_fetch` cannot reliably detect structured data — note this limitation.
- Always check robots.txt and sitemap first — missing these is a critical blocker.
- Never recommend keyword stuffing. Semantic relevance beats density.
- If traffic dropped suddenly, check for: Google algorithm update dates, manual penalties in Search Console, recent site changes (migrations, redesigns).
- Load product context if available.

---

## EXAMPLE

**Input:** "Our blog traffic dropped 40% in March. SaaS company, B2B blog."

**Quick diagnosis questions:**
- Did you make any site changes in Feb/March?
- Any Search Console manual actions?
- Did all pages drop or specific categories?

**Likely culprits + fixes:**
1. Helpful Content Update hit thin AI-written pages → audit content quality, add depth
2. Core algorithm change → check E-E-A-T signals (author bios, credentials, internal links to experts)
3. Technical: Check if canonical tags pointing pages at wrong URLs

---
