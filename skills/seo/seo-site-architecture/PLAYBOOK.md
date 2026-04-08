# PLAYBOOK: SEO Site Architecture

---

## Step 1 — URL Taxonomy Design

- Plan top-level and second-level URL structure based on keyword strategy
- Keep hierarchy flat: every page reachable in 3 clicks from home
- URLs: descriptive, lowercase, hyphenated, no unnecessary parameters
- Group pages by topic cluster, not by internal org structure

## Step 2 — Navigation Design

- Primary nav: 5-7 items max that reflect top user intents
- Secondary nav: utility links (login, support, blog)
- Footer: comprehensive links including deep pages, legal, resources
- Navigation should reflect user intent, not internal organizational hierarchy

## Step 3 — Content Pillar Mapping

- Define pillar pages: comprehensive pages targeting broad keywords
- Map cluster pages: supporting pages targeting long-tail keywords
- Every cluster page links to its pillar page
- Pillar pages link to all their cluster pages
- Create a visual site map (tree or Mermaid format)

## Step 4 — Internal Linking Strategy

- Every important page has inbound internal links from related pages
- Use descriptive anchor text (not "click here")
- No orphan pages (pages with zero internal links to them)
- Limit outbound links from any single page to avoid dilution
- Cross-link related cluster pages within the same pillar

## Step 5 — Implementation & Canonicals

- Set canonical tags on all pages to prevent duplicate content
- Handle URL variations: www vs non-www, trailing slashes, http vs https
- Redirect old URLs to new structure with 301 redirects (not 302)
- Submit updated sitemap to Google Search Console
- Monitor crawl stats and indexing after structural changes
