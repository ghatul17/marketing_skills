# TEMPLATES: Schema Markup (Structured Data)

---

## Template 1 — FAQ Schema

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "[Question 1 — exact text from the page]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Answer 1 — exact text from the page]"
      }
    },
    {
      "@type": "Question",
      "name": "[Question 2]",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "[Answer 2]"
      }
    }
  ]
}
</script>
```

## Template 2 — Organization Schema (Homepage)

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "[Company Name]",
  "url": "[https://example.com]",
  "logo": "[https://example.com/logo.png]",
  "description": "[One-line company description]",
  "sameAs": [
    "[https://twitter.com/company]",
    "[https://linkedin.com/company/name]",
    "[https://github.com/company]"
  ],
  "contactPoint": {
    "@type": "ContactPoint",
    "email": "[contact@example.com]",
    "contactType": "customer support"
  }
}
</script>
```

## Template 3 — Article Schema (Blog Posts)

```json
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "[Article title — under 110 characters]",
  "description": "[Brief description — under 160 characters]",
  "author": {
    "@type": "Person",
    "name": "[Author Name]",
    "url": "[Author profile URL]"
  },
  "publisher": {
    "@type": "Organization",
    "name": "[Company Name]",
    "logo": {
      "@type": "ImageObject",
      "url": "[https://example.com/logo.png]"
    }
  },
  "datePublished": "[YYYY-MM-DD]",
  "dateModified": "[YYYY-MM-DD]",
  "image": "[https://example.com/article-image.jpg]",
  "mainEntityOfPage": "[https://example.com/blog/article-slug]"
}
</script>
```
