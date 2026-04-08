# TEMPLATES: SEO Site Architecture

---

## Template 1 — URL Taxonomy

```
SITE: [Domain]
TYPE: [SaaS / E-commerce / Blog / Agency / Marketplace]

TOP-LEVEL STRUCTURE:
/                          (homepage)
/features/                 (product pillar)
/for/[industry]/           (use-case cluster)
/integrations/[tool]/      (integration cluster)
/vs/[competitor]/          (comparison pages)
/blog/                     (content hub)
/blog/[category]/          (content clusters)
/pricing/                  (pricing)
/customers/                (social proof)
/about/                    (company)

NAMING RULES:
- Lowercase, hyphenated
- Descriptive slugs: /blog/seo-audit-guide (not /blog/post-1234)
- No unnecessary parameters or session IDs
- Max 3 levels deep: /category/subcategory/page
```

## Template 2 — Pillar & Cluster Map

```
PILLAR: [Topic] — /[pillar-url]/
Target keyword: "[Broad keyword]"

CLUSTER PAGES:
| Page | URL | Target Keyword | Links To Pillar? |
|------|-----|---------------|-----------------|
| [Cluster 1] | /[path]/ | [Long-tail keyword] | Yes |
| [Cluster 2] | /[path]/ | [Long-tail keyword] | Yes |
| [Cluster 3] | /[path]/ | [Long-tail keyword] | Yes |
| [Cluster 4] | /[path]/ | [Long-tail keyword] | Yes |

INTERNAL LINKING:
- Pillar → All clusters (in-content links)
- Each cluster → Pillar (contextual link)
- Related clusters → Each other (cross-links)
- All clusters → /pricing/ and /features/ (conversion pages)
```

## Template 3 — Navigation Plan

```
PRIMARY NAV (5-7 items):
| Label | URL | Purpose |
|-------|-----|---------|
| Product | /features/ | Core product pages |
| Solutions | /for/ | Use-case pages (dropdown) |
| Pricing | /pricing/ | Pricing page |
| Customers | /customers/ | Social proof |
| Blog | /blog/ | Content hub |
| [CTA Button] | /signup/ | Primary conversion |

FOOTER:
Product: Features, Integrations, Pricing, Changelog
Solutions: [Industry 1], [Industry 2], [Industry 3]
Resources: Blog, Guides, Templates, API Docs
Company: About, Careers, Contact, Press
Legal: Privacy, Terms, Security

BREADCRUMBS:
Home > [Section] > [Page]
(Schema markup added for breadcrumb rich results)
```
