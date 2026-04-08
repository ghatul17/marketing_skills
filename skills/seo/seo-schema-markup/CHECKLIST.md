# CHECKLIST: Schema Markup (Structured Data)

---

## Schema Selection

- [ ] Page type identified (homepage, blog, product, FAQ, how-to)
- [ ] Appropriate schema types selected for the page
- [ ] Multiple schemas planned as separate script blocks if needed
- [ ] Rich result eligibility confirmed for each schema type

## JSON-LD Quality

- [ ] JSON-LD format used (not Microdata or RDFa)
- [ ] All required fields populated for each schema type
- [ ] FAQ schema: Q&A content is visible on the page (not hidden)
- [ ] Product schema: includes `offers` with price and availability
- [ ] Article schema: includes author, datePublished, publisher
- [ ] No placeholder or dummy data left in the markup

## Implementation

- [ ] Placed in `<script type="application/ld+json">` tag
- [ ] Located in `<head>` or before `</body>`
- [ ] Separate `<script>` blocks for each schema type
- [ ] For SPAs: schema is server-rendered or in initial HTML
- [ ] JSON is valid (no syntax errors, trailing commas, etc.)

## Testing

- [ ] Tested with Google Rich Results Test (no errors)
- [ ] Warnings addressed or documented
- [ ] Schema content matches visible page content exactly
- [ ] Tested on staging before production deployment

## Post-Launch

- [ ] Google Search Console Enhancements checked for rich results
- [ ] CTR monitored on pages with schema (compare before/after)
- [ ] Errors flagged in Search Console addressed promptly
- [ ] Schema updated when page content changes (prices, dates, FAQs)
- [ ] New pages receive appropriate schema as part of publishing workflow
