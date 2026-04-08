# SKILL NAME: Schema Markup (Structured Data)

---

## PURPOSE
Generate JSON-LD structured data markup for websites to enable rich search results. Covers FAQ, HowTo, Product, Review, Article, Organization, BreadcrumbList, and custom schemas. Produces ready-to-paste code.

---

## WHEN TO USE

**Trigger keywords:** schema markup, structured data, JSON-LD, rich snippets, FAQ schema, review schema, product schema, breadcrumb schema, how to schema, organization schema, rich results

**Use when:** User wants to add structured data to pages for better SERP display.

**Do NOT use when:** User needs a full SEO audit → use `seo-audit-technical`.

---

## INPUT REQUIRED
1. **Page type**: Homepage / Blog post / Product page / FAQ page / How-to guide
2. **Page content**: What is the page about? Key facts to include.
3. **Schema type needed**: FAQ, Product, HowTo, Review, Article, etc.
4. **Business details** (for Organization schema): Name, URL, logo, contact, social profiles

---

## OUTPUT STRUCTURE

### Step 1 — Schema Recommendation
Which schema types to use for this page and why.

### Step 2 — JSON-LD Code
Complete, ready-to-paste structured data block.

### Step 3 — Implementation Instructions
Where to place it in HTML, how to test in Google's Rich Results Test.

---

## RULES
- Always use JSON-LD format (not Microdata or RDFa) — Google recommends it.
- FAQ schema: Each Q&A must be on the page — don't add invisible content.
- Product schema: Include `offers` with price and availability or Google won't show rich results.
- Multiple schemas allowed on one page — use separate `<script>` blocks.
- Test with Google Rich Results Test before publishing.
- `web_fetch` cannot detect existing schema — always check manually or via validator.

---

## EXAMPLE

**Input:** "FAQ page for our SaaS product. 3 questions about pricing, free trial, and integrations."

**Output:**
```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How much does [Product] cost?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Plans start at $X/month. See full pricing at [URL]."
      }
    },
    {
      "@type": "Question",
      "name": "Is there a free trial?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes — 14-day free trial, no credit card required."
      }
    }
  ]
}
</script>
```

---
