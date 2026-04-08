# PLAYBOOK: Schema Markup (Structured Data)

---

## Step 1 — Schema Recommendation

- Identify page type: homepage, blog post, product page, FAQ, how-to guide
- Recommend which schema types apply (FAQ, Product, HowTo, Article, Organization, etc.)
- Multiple schemas can go on one page — use separate script blocks
- Prioritize schemas that unlock rich results in Google SERPs

## Step 2 — JSON-LD Generation

- Always use JSON-LD format (Google's recommended format, not Microdata or RDFa)
- For FAQ schema: each Q&A must be visible on the page (no invisible content)
- For Product schema: include `offers` with price and availability (required for rich results)
- For Article schema: include author, datePublished, dateModified, publisher
- Validate all required fields for each schema type

## Step 3 — Implementation

- Place JSON-LD in a `<script type="application/ld+json">` tag
- Best placement: in the `<head>` section or before closing `</body>`
- For SPAs (React, Vue): ensure schema is server-rendered or in the initial HTML
- Multiple schemas: use separate `<script>` blocks for each type

## Step 4 — Testing

- Test with Google Rich Results Test before publishing
- Verify in Google Search Console under Enhancements after publishing
- Check that structured data matches visible page content exactly
- Fix any errors or warnings flagged by the testing tools

## Step 5 — Monitor Results

- Check Google Search Console Enhancements tab for rich result impressions
- Track CTR changes on pages with newly added schema
- Monitor for errors: Google will flag invalid schema in Search Console
- Update schema when page content changes (prices, dates, FAQs)
