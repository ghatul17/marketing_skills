# SKILL INDEX — Marketing Operating System

> Claude must read this file FIRST before selecting any skill.
> This is the master router. Map user intent → skill folder → load SKILL.md → execute.

---

## HOW TO ROUTE

1. Scan the user's message for trigger keywords.
2. Match to the best skill below.
3. Load that skill's `SKILL.md` file.
4. Follow its instructions exactly.
5. If multiple skills match, load the PRIMARY skill first, then reference SUPPORTING skills.

---

## SKILL ROUTER MAP

### PRIORITY RULE
> If the user has never set up product context, suggest `research/research-product-context` first.
> Once context exists at `.agents/product-marketing-context.md`, all other skills auto-load it.

---

## CATEGORY: EMAIL
**Load when:** email, outreach, sequence, cold email, nurture, drip, follow-up

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `email/email-cold-outreach` | 1:1 prospecting emails to cold leads | cold email, cold outreach, prospecting email, sales email, SDR email, follow-up email, nobody replies, outbound email |
| `email/email-nurture-sequence` | Multi-step automated email flows | email sequence, drip campaign, nurture flow, welcome series, onboarding email, lifecycle email, email automation |

---

## CATEGORY: ADS
**Load when:** ads, paid, campaign, creative, Facebook, Google, LinkedIn ads

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `ads/ads-paid-strategy` | Full ad campaign strategy, targeting, structure | paid ads, ad campaign, Facebook ads, Google ads, LinkedIn ads, ad strategy, ad budget, ROAS, CPL, ad targeting |
| `ads/ads-creative-hooks` | Writing ad copy, hooks, scroll-stopping ideas | ad copy, ad creative, ad hook, ad headline, video script ad, scroll-stopping, UGC ad, ad concept, creative brief |

---

## CATEGORY: SEO
**Load when:** SEO, ranking, blog, keywords, Google, organic traffic, search

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `seo/seo-audit-technical` | Diagnosing SEO problems, site health | SEO audit, why not ranking, lost rankings, traffic dropped, technical SEO, core web vitals, crawl errors, indexing |
| `seo/seo-ai-search` | Optimizing for AI search / LLM visibility | AI SEO, ChatGPT SEO, LLM ranking, Perplexity, SGE, answer engine, generative search, AI-first SEO |
| `seo/seo-programmatic` | Building pages at scale for keyword clusters | programmatic SEO, landing page scale, location pages, templates SEO, 1000 pages |
| `seo/seo-schema-markup` | Adding structured data to pages | schema markup, structured data, JSON-LD, rich snippets, FAQ schema, review schema |
| `seo/seo-site-architecture` | Planning site structure, navigation, URL hierarchy | site architecture, site structure, URL structure, navigation planning, internal linking, content hierarchy |

---

## CATEGORY: CRO — Conversion Rate Optimization
**Load when:** optimize, conversion, improve, drop-off, funnel, test

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `cro/cro-landing-page` | Optimizing landing pages for conversion | landing page CRO, page conversion, improve landing page, page not converting, above the fold, landing page audit |
| `cro/cro-signup-flow` | Reducing friction in signup / registration | signup CRO, signup drop-off, registration form, free trial signup, account creation, simplify signup |
| `cro/cro-popup` | Optimizing exit intent, lead capture popups | popup CRO, exit popup, email capture popup, popup not converting, popup optimization |
| `cro/cro-paywall-upgrade` | Converting free users to paid | paywall CRO, upgrade flow, free-to-paid, upsell page, pricing page conversion, upgrade prompt |
| `cro/cro-form` | Optimizing lead capture / contact forms | form CRO, form conversion, lead form, contact form, form drop-off, reduce form fields |
| `cro/cro-ab-testing` | Setting up A/B tests, writing hypotheses | A/B test, split test, experiment setup, test hypothesis, statistical significance, conversion test |

---

## CATEGORY: WEBSITE
**Load when:** copy, messaging, website text, landing page words, persuasion

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `website/website-copywriting` | Writing persuasive website/landing page copy | copywriting, website copy, landing page copy, hero section, value proposition, CTA copy, homepage |
| `website/website-copy-editing` | Editing and improving existing copy | copy editing, improve copy, rewrite this, tighten up, plain English, simplify writing, edit my copy |
| `website/website-psychology` | Applying persuasion triggers to marketing | marketing psychology, persuasion, social proof, scarcity, anchoring, cognitive bias, loss aversion, mental models |

---

## CATEGORY: SOCIAL CONTENT
**Load when:** post, social media, LinkedIn, Instagram, Twitter, TikTok, content

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `social/social-content-posts` | Creating platform-specific social posts | social post, LinkedIn post, Instagram caption, Twitter thread, TikTok script, carousel, social content, viral post |

---

## CATEGORY: GROWTH
**Load when:** launch, grow, strategy, funnel, GTM, ideas, retention, referral

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `growth/growth-launch-strategy` | Planning a product or feature launch | product launch, GTM strategy, launch plan, go-to-market, launch checklist, launch sequence |
| `growth/growth-revenue-ops` | Marketing-to-sales pipeline, lead lifecycle | RevOps, revenue operations, lead scoring, MQL, SQL, CRM automation, lead routing, pipeline management |
| `growth/growth-marketing-ideas` | Generating creative marketing campaign ideas | marketing ideas, campaign ideas, marketing brainstorm, what should I try, growth ideas, creative marketing |
| `growth/growth-free-tool` | Building free tools as a marketing channel | free tool, engineering as marketing, calculator, grader, ROI tool, lead gen tool, audit tool |
| `growth/growth-referral` | Designing referral and affiliate programs | referral program, affiliate program, refer a friend, word of mouth, viral loop, referral mechanics |
| `growth/growth-content-strategy` | Planning content marketing strategy | content strategy, editorial calendar, content plan, blog strategy, content marketing, pillar pages |
| `growth/growth-lead-magnets` | Creating downloadable lead generation assets | lead magnet, ebook, checklist, template, free guide, gated content, opt-in, lead gen asset |

---

## CATEGORY: PRICING
**Load when:** pricing, packages, tiers, revenue, monetize

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `pricing/pricing-strategy` | Structuring pricing tiers and packaging | pricing, pricing strategy, pricing tiers, packaging, how much to charge, price increase, freemium, value-based pricing |

---

## CATEGORY: RETENTION
**Load when:** churn, cancel, onboard, activate, keep users

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `retention/retention-churn-prevention` | Reducing cancellations and churn | churn, cancel, churn prevention, reduce churn, dunning, win-back, at-risk users, retention |
| `retention/retention-onboarding` | Improving activation after signup | onboarding, activation, first-run experience, time-to-value, user activation, onboarding flow, aha moment |

---

## CATEGORY: RESEARCH
**Load when:** research, insights, competitors, understand customers, context

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `research/research-product-context` | Setting up foundational product/marketing context | product context, marketing context, ICP, positioning, target audience, who are my customers, set up context |
| `research/research-customer-insights` | Understanding customers, VOC, jobs to be done | customer research, customer interviews, VOC, jobs to be done, why do customers buy, customer pain points |
| `research/research-competitor-alternatives` | Building competitor comparison pages / analysis | competitor analysis, versus page, alternative to, competitor comparison, [Brand] alternatives |

---

## CATEGORY: ANALYTICS
**Load when:** tracking, GA4, GTM, events, analytics, data

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `analytics/analytics-ga4-tracking` | Setting up GA4, GTM, event tracking plans | analytics tracking, GA4 setup, GTM, Google Tag Manager, event tracking, conversion tracking, analytics plan |

---

## CATEGORY: SALES
**Load when:** sales, demo, pitch, deck, objections, proposal

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `sales/sales-enablement` | Sales decks, one-pagers, demo scripts, objection handling | sales deck, pitch deck, one-pager, objection handling, demo script, sales collateral, battlecard |

---

## CATEGORY: DESIGN
**Load when:** design, visual, brand, image, poster, UI, logo

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `design/design-brand-guidelines` | Applying brand colors and typography | brand guidelines, brand colors, brand typography, visual identity, brand styling |
| `design/design-canvas-visual` | Creating visual art, posters, design artifacts | poster, visual design, canvas design, art, graphic design, PDF design, PNG design, creative visual |
| `design/design-image-enhancer` | Improving image quality and resolution | image enhancer, sharpen image, upscale, improve screenshot, image quality, enhance photo |
| `design/design-auditor` | Auditing UI/UX, accessibility, design quality | design audit, UI review, accessibility, WCAG, design critique, color contrast, spacing check, a11y |

---

## CATEGORY: CORE MARKETING (NEW)
**Load when:** performance marketing, funnel, content system, offers, hooks

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `core-marketing/performance-marketing` | Paid channel optimization, media buying, ROAS | performance marketing, media buying, ROAS optimization, channel allocation, paid performance, CPA targets |
| `core-marketing/funnel-strategy` | Full funnel design, stage mapping, pipeline | funnel strategy, TOFU, MOFU, BOFU, pipeline stages, funnel mapping, conversion funnel, customer journey stages |
| `core-marketing/content-engine` | Systematic content production at scale | content engine, editorial system, content at scale, content production, repurposing, content workflow |
| `core-marketing/offer-creation` | Designing irresistible offers with value stacks | offer creation, value stack, irresistible offer, bundle, offer design, risk reversal, guarantee |
| `core-marketing/hooks-copywriting` | Writing attention-grabbing hooks for any platform | hooks, scroll-stopping, attention grabber, opening line, subject line hook, PAS, BAB, AIDA |

---

## CATEGORY: ADVANCED GROWTH (NEW)
**Load when:** growth loops, virality, referral systems, market expansion

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `advanced-growth/growth-loops` | Designing self-reinforcing growth cycles | growth loops, compounding growth, self-reinforcing, loop cycle, viral loop design |
| `advanced-growth/virality-engine` | Building viral mechanics into the product | virality, K-factor, viral coefficient, shareability, viral mechanics, word of mouth at scale |
| `advanced-growth/referral-systems` | Formal referral/affiliate program design | referral system, referral program design, ambassador program, affiliate program, partner channel |
| `advanced-growth/market-expansion` | Entering new markets, segments, or geographies | market expansion, new market, international, new vertical, adjacent market, geographic expansion |

---

## CATEGORY: AI + AUTOMATION (NEW)
**Load when:** AI agents, automation, prompts, creative generation

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `ai-automation/ai-agents` | Building AI agents for marketing tasks | AI agent, autonomous agent, agent orchestration, AI workflow, marketing agent |
| `ai-automation/automation-workflows` | Automating marketing processes across tools | automation, Zapier, Make, n8n, workflow automation, marketing automation, connect tools |
| `ai-automation/prompt-engineering` | Improving AI output quality for marketing | prompt engineering, prompt template, improve AI output, better prompts, AI writing quality |
| `ai-automation/creative-generation` | AI-generated creative assets at scale | creative generation, AI design, generative AI creative, creative at scale, AI images, variation matrix |

---

## CATEGORY: PRODUCT + UX (NEW)
**Load when:** product marketing, user journey, landing page systems

| Skill Folder | Use When | Trigger Keywords |
|---|---|---|
| `product-ux/product-marketing` | Positioning, messaging frameworks, product narrative | product marketing, positioning, messaging framework, PMM, value proposition, product narrative |
| `product-ux/user-journey-mapping` | Mapping end-to-end customer experience | user journey, customer journey, journey map, touchpoints, experience map, pain points mapping |
| `product-ux/landing-page-systems` | Building landing pages at scale with reusable systems | landing page system, page templates, modular sections, page builder framework, section library |

---

## CATEGORY: BRANDS
**Load when:** User is working on a specific product/company — load the brand skill FIRST, then the task skill.

| Skill Folder | Brand | Load when |
|---|---|---|
| `brands/orderlay` | Orderlay | Any task for Orderlay — restaurant management SaaS, Nepal market |
| `brands/globaly` | Globaly.app | Any task for Globaly — education marketplace, study abroad platform |

> **Rule:** Brand skill + Task skill = context-aware output. Never work on brand tasks without loading the brand skill first.

---

## MULTI-SKILL LOADING RULES

When a task spans multiple skills, load in this order:

1. **CONTEXT FIRST**: If `.agents/product-marketing-context.md` exists → auto-load it
2. **PRIMARY SKILL**: The skill that matches the main task
3. **SUPPORTING SKILLS**: Load referenced skills as supplementary context

**Example combos:**
- "Write landing page copy for our SaaS launch" → `research-product-context` + `website-copywriting` + `growth-launch-strategy`
- "Set up a cold email campaign" → `research-product-context` + `email-cold-outreach`
- "Improve our signup flow" → `cro-signup-flow` + `retention-onboarding`
- "Run an A/B test on our paywall" → `cro-ab-testing` + `cro-paywall-upgrade`
- "Build our referral program" → `advanced-growth/referral-systems` + `core-marketing/offer-creation`
- "Create an AI agent for content" → `ai-automation/ai-agents` + `core-marketing/content-engine`
- "Position our product for a new market" → `product-ux/product-marketing` + `advanced-growth/market-expansion`

---

## SKILL COUNT: 46 skills across 17 categories

```
email/              2 skills
ads/                2 skills
seo/                5 skills
cro/                6 skills
website/            3 skills
social/             1 skill
growth/             7 skills
pricing/            1 skill
retention/          2 skills
research/           3 skills
analytics/          1 skill
sales/              1 skill
design/             4 skills
core-marketing/     5 skills  ← NEW
advanced-growth/    4 skills  ← NEW
ai-automation/      4 skills  ← NEW
product-ux/         3 skills  ← NEW
brands/             2 brands  ← Orderlay · Globaly.app
```

---

*This is your Marketing Operating System. Every marketing task routes here first.*
