# SKILL NAME: SEO Site Architecture

---

## PURPOSE
Design the URL structure, navigation, and content hierarchy of a website for maximum SEO performance and user clarity. Produces a site map, URL taxonomy, navigation plan, and internal linking strategy.

---

## WHEN TO USE

**Trigger keywords:** site architecture, site structure, URL structure, navigation planning, information architecture, internal linking strategy, content hierarchy, site map, pillar and cluster, topic clusters, website structure

**Use when:** User is planning a new site, reorganizing an existing site, or wants to improve SEO through better structure.

**Do NOT use when:** User needs individual page content → use `website-copywriting` or blog writing. User needs programmatic page systems → use `seo-programmatic`.

---

## INPUT REQUIRED
1. **Site type**: SaaS, e-commerce, blog, agency, marketplace?
2. **Business goal**: Rank for which keyword categories? Drive signups? Generate leads?
3. **Current structure** (if existing site): Current URLs, top pages, problem areas
4. **Content inventory**: What content exists or is planned?
5. **Target audience**: Who navigates this site?

---

## OUTPUT STRUCTURE

### Step 1 — URL Taxonomy
Proposed top-level and second-level URL structure.

### Step 2 — Navigation Design
Primary nav, secondary nav, footer links — what belongs where and why.

### Step 3 — Content Pillar Map
Topic clusters: Pillar page → Supporting cluster pages → Internal links

### Step 4 — Internal Linking Rules
How pages should link to each other to pass authority and help crawlers.

### Step 5 — Site Map (Mermaid or tree format)
Visual map of the full structure.

---

## RULES
- Flat hierarchy wins for SEO: Aim for every page reachable in 3 clicks from home.
- URL descriptiveness: `/blog/seo-audit-guide` beats `/blog/post-1234`
- Pillar pages should be comprehensive and link to all cluster pages.
- Cluster pages should all link back to their pillar page.
- Avoid duplicate content through URL variations — use canonicals where needed.
- Navigation should reflect user intent, not internal org chart.

---

## EXAMPLE

**Input:** "B2B SaaS project management tool. Want to rank for project management + specific use cases + integrations."

**Top-level structure:**
```
/                          (homepage)
/features/                 (product pillar)
/for/[industry]/           (use-case cluster)
/integrations/[tool]/      (integration cluster)
/blog/                     (content hub)
/pricing/
/customers/
```

**Internal linking:** All `/for/` pages link to `/features/` and `/pricing/`. All `/integrations/` pages link to their related feature page.

---
