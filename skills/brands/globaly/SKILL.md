# SKILL NAME: Globaly.app Brand

---

## PURPOSE
Apply Globaly.app's complete brand system — design tokens, tone of voice, personas, product context, and messaging pillars — to any marketing, design, or product task. Load this skill whenever working on anything for Globaly.app. It replaces the need to ask about the product, colors, fonts, audience, or positioning.

---

## WHEN TO USE

**Trigger keywords:** Globaly, Globaly.app, globaly brand, education marketplace, study abroad app, globaly design, globaly marketing, globaly copy, globaly UI

**Load this skill when:**
- Writing copy, ads, emails, or social posts for Globaly
- Designing UI, visuals, or marketing materials for Globaly
- Building any marketing strategy, funnel, or campaign for Globaly
- Building product features — respect portal structure and platform constraints
- Any question about Globaly's product, audience, or positioning

---

## PRODUCT CONTEXT

### What Globaly.app Is
Globaly.app is a **multi-portal education marketplace** connecting students, verified agents, and universities — from program discovery and AI eligibility checking through enrollment to post-arrival settlement — in one trust-driven platform.

**One-liner:** "Search. Enroll. Settle."

**Mission:** Because Education Matters

**Category:** Education marketplace / Study abroad platform / EdTech SaaS

**Core philosophy:** The international education journey is broken. Globaly unifies the entire journey in one place — students find programs, connect with verified agents, get enrolled, and settle into their new country.

---

## THE CORE PROBLEM

The international education journey is broken across three groups that need each other but operate on disconnected systems with zero shared trust infrastructure.

| Problem Dimension | Impact |
|---|---|
| **Discovery Fragmentation** | Students use Google, Instagram, 3+ agent offices, university websites. No single source of truth. |
| **Trust Deficit** | Most students use an agent but have no way to verify quality. Risk: $15,000–40,000 on word-of-mouth. |
| **Agent Operational Chaos** | Average 10-person consultancy runs: WhatsApp + spreadsheets + manual eligibility checks. Nothing connects. |
| **Eligibility Guesswork** | Students spend weeks checking if their GPA/IELTS qualifies. Agents manually cross-reference. Mistakes waste months. |
| **Zero Pipeline Visibility** | Universities receive applications from 50+ agents with no data on agent quality or pipeline health. |
| **Post-Arrival Abandonment** | No platform supports students after enrollment — housing, jobs, banking, community left entirely to chance. |

### Real Pain Statements (verbatim)
- **Students:** "I've been Googling universities for 3 weeks, visited 2 agents who gave me conflicting advice, and I still don't know if I qualify for anything."
- **Agents:** "I manage 150 students across spreadsheets and WhatsApp. I spend 30–50 hours manually checking eligibility every day."
- **Universities:** "40% of the applications we receive from agents are incomplete. We spend $20,000 per education fair with no idea which channels actually produce enrolled students."

---

## VALUE PROPOSITION & POSITIONING

**USP:**
> Globaly.app is the only full-journey education marketplace that connects students, verified agents, and universities — from program discovery and AI eligibility checking through enrollment to post-arrival settlement — in one trust-driven platform built for Global Students.

### Messaging Pillars

| Pillar | Message |
|---|---|
| **Full Journey** | "Search. Enroll. Settle." — the only platform covering discovery through post-arrival support. |
| **Trust** | "Verified agents. Real students. Transparent outcomes." — verified profiles, student reviews, trust scores. |
| **Intelligence** | "AI that answers in seconds what used to take days." — eligibility checking, program matching, job matching. |
| **Community** | "Real students. Real experiences. Real support." — ambassadors + settlement services after arrival. |

### Competitive Positioning

| Feature | Globaly.app | Applyboard | StudyPortals | Adventus |
|---|---|---|---|---|
| Student self-service marketplace | YES | No | Listings only | No |
| AI eligibility checking | YES | No | No | Limited |
| Verified agent profiles | YES | Agent-facing | No | YES |
| Agent operational tools | YES | Applications only | No | Limited |
| Branch management | YES | No | No | No |
| Settlement ecosystem | YES | No | No | No |
| South Asia-first pricing | YES | Enterprise | Free | Enterprise |
| Ambassador program | YES | No | No | No |

---

## TARGET PERSONAS

### Persona 1: Students (PRIMARY)
**Profile:** International students (18–28) researching study abroad options, primarily from South Asia (Nepal, India, Bangladesh, Pakistan, Sri Lanka)

**TOFU (Not aware of Globaly):**
- Behavior: Googling universities, scrolling Instagram for study abroad content, visiting agent offices
- Pain: Confused by too many options, conflicting advice, can't verify agent credibility
- Message: "Find verified agents and check your eligibility in 10 seconds"

**MOFU (Considering options):**
- Behavior: Comparing universities, checking requirements, evaluating agents
- Pain: Don't know if they qualify, afraid of making a $30k mistake
- Message: "Know exactly where you stand before you apply"

**BOFU (Ready to enroll):**
- Behavior: Shortlisted 2–3 programs, need agent to finalize application
- Pain: Which agent to trust? What happens after I arrive?
- Message: "Verified agents. Settlement support included."

### Persona 2: Education Agents / Consultancies (SECONDARY)
**Profile:** Education consultancy owners and counselors, 5–50 person agencies, managing 50–500 student applications across branches

**Pain:**
- Manage everything across WhatsApp, spreadsheets, separate tools per branch
- Spend 30–50 hours/week on manual eligibility checks
- Losing students to faster-responding competitors
- Branch offices lose students without HQ knowing

**Decision criteria:** Centralized pipeline, automated eligibility, CRM for students, branch control, faster response time, more enrolments

**Message:** "One dashboard for all your students, all your branches, all your applications"

### Persona 3: Universities / Institutions (TERTIARY)
**Profile:** International recruitment officers at universities in Australia, UK, Canada, Europe

**Pain:**
- 40% of agent applications are incomplete
- No visibility into agent quality until applications arrive
- $20,000 per education fair with no attribution data

**Decision criteria:** Qualified applicants, verified agent network, pipeline visibility, lower acquisition cost

**Message:** "Reach qualified, pre-screened applicants from verified agents who know your requirements"

---

## PORTAL STRUCTURE (CRITICAL — MUST RESPECT)

Globaly has 4 distinct portals. Never mix constraints across portals.

| Portal | Users | Key Constraints |
|---|---|---|
| **Public Portal** | Unauthenticated visitors | Only verified + published businesses visible |
| **Personal Portal** | Students | Max 3 enquiries per 24 hours · Enquiries are coin-gated |
| **Business Portal** | Agents / Institutions | Branch management · Application pipeline · CRM tools |
| **Admin Portal** | Globaly team | Verification, oversight, reporting |

### Platform Rules (Never Violate)
- Only **verified businesses** are visible publicly
- Services must be **published** to appear
- Enquiries are **coin-gated** — students spend coins to connect
- Max **3 enquiries per 24 hours** per student
- Backend: **Supabase with RLS** — never bypass Row Level Security

---

## TONE OF VOICE

### Core Personality
**Trustworthy · Modern · Structured · Professional · Global-first · Human and supportive**

### Tone Rules
- Clear and direct — no ambiguity, no jargon
- Warm but not casual — supportive without being chatty
- Never salesy — let proof and clarity do the work
- Focus on guidance and clarity — education decisions are high-stakes

**Correct:**
> "Connect with verified agents and simplify your study abroad journey."

**Wrong:**
> "Best platform ever!!! Join now!!!"

**Correct:**
> "Find the right course, connect with trusted agents, and manage your journey in one place."

**Wrong:**
> "Ultimate platform for everything you need!!!"

### Tone by Audience
| Audience | Tone |
|---|---|
| Students | Encouraging, clarity-focused, reduce fear and overwhelm |
| Agents | Professional, efficiency-focused, ROI-aware |
| Universities | Data-driven, credibility-first, partnership tone |

---

## DESIGN TOKENS

### Core Colors

| Role | Name | HEX | Usage |
|---|---|---|---|
| **Primary** | Brand Red | `#7F1D1D` | CTAs, interactive elements, primary brand color |
| **Hover** | Red 700 | `#991B1B` | Button hover, interactive hover states |
| **Deep** | Dark Red | `#5F1616` | Deep backgrounds, pressed states |
| **Accent Light** | Light Red | `#F2E8E8` | Tinted backgrounds, alert fills |
| **Subtle Fill** | Mid Red | `#ECDDDD` | Subtle fills, tag backgrounds |
| **Secondary** | Viridian / Navy | `#1E293B` | Body text, headers, structural elements |


### Accent Colors

| Name | HEX | Usage |
|---|---|---|
| Yellow / Amber | `#FE952B` | Highlights, badges, notifications, "Verified" chips, star ratings |
| Border | `#E2E8F0` | Card outlines, subtle dividers |
| Meta text | `#94A3B8` | Taglines, secondary labels on dark backgrounds |


---

## TYPOGRAPHY

**Typeface:** Inter (sole typeface)
**Fallback:** `Inter, system-ui, Arial, Helvetica, sans-serif`

### Type Scale

| Element | Size | Weight |
|---|---|---|
| H1 | 56px | 300 Light |
| H2 | 40px | 400 Regular |
| H3 | 28px | 500 Medium |
| H4 | 20px | 600 SemiBold |
| Body | 14px | 400 Regular |

### Font Weights Available
300 Light · 400 Regular · 500 Medium · 600 SemiBold · 700 Bold · 800 ExtraBold · 900 Black

### Typography Rules
- Maintain consistent hierarchy — never random font sizes
- Ensure readability across devices
- Use Inter SemiBold for agent names and key labels
- Use Inter Regular for meta info, timestamps, supporting copy

---

## SPACING & LAYOUT

**Base unit: 8px** — all spacing must be multiples of 8

**Scale:** 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64

### Grid
- 12 columns
- 24px gutters
- 64px margins (desktop)

### Border Radius

| Element | Radius |
|---|---|
| Badge | 2px |
| Buttons | 6px |
| Cards | 12px |
| Avatar | 50% |

---

## UI DESIGN RULES (For Claude when generating UI)

### Always
- Use Tailwind-compatible values
- Apply brand colors exactly as specified
- Follow 8px spacing scale
- Use Inter typography
- Maintain clean, modern SaaS layout
- Desktop-first design
- Card-based layouts — avoid table-heavy UI

### Never
- Use random colors not in the brand palette
- Use inconsistent spacing
- Create cluttered UI
- Use heavy shadows or gradients
- Mix typefaces

### Tech Stack (for code generation)
- Framework: React + Tailwind CSS
- Backend: Supabase (with RLS — never bypass)
- Component style: Clean, Stripe-quality, pixel-perfect
- Follow clean component structure

---

## UX PRINCIPLES

| Principle | Application |
|---|---|
| Clarity over complexity | One clear action per screen |
| Reduce friction | Minimize steps in key flows (search → enquire → enroll) |
| Fast decision making | Show the right information at the right time |
| Structured information | Use cards, tags, and hierarchy — not walls of text |

---

## AD CREATIVE SYSTEM

### Proven Ad Formats

**A1 — "The Confusion Fix" (Student awareness)**
- Headline: "Too many options. Zero clarity."
- Subtext: "Globaly connects you with verified agents who know exactly where you belong."
- CTA: "Find Your Path — Free"
- Visual: Platinum bg + split layout — app UI mockup left / student portrait right

**A2 — "The Trust Signal" (Agent trust)**
- Headline: "Your agent is verified. Your future is protected."
- Subtext: "Every agent on Globaly is background-checked and rated by real students."
- CTA: "Browse Verified Agents"
- Visual: Dark Viridian bg + agent profile card with Verified badge in Yellow

**A3 — "The Settle Promise" (Post-arrival)**
- Headline: "Getting in is just the start."
- Subtext: "Housing. Jobs. Community. Globaly stays with you after enrollment."
- CTA: "Explore Settle Services"
- Visual: Platinum top / Red strip bottom + three icon cards (Housing, Jobs, Insurance)

---

## GTM STRATEGY

Globaly runs **three parallel funnels** — one per audience: Students, Agents, Universities. Each has its own TOFU → MOFU → BOFU logic.

---

### STUDENTS FUNNEL

#### TOFU — Awareness
**Goal:** Get student contact details. Student doesn't know Globaly exists.

**What to communicate:** "What is Globaly App? What can you benefit from it as a student? Why join now?"

**Channels & formats:**
- Product intro videos: 15 sec / 30 sec / 1 min
  - Instagram + Facebook (Portrait) · TikTok (Portrait) · YouTube (Landscape + Portrait) · Google Search
- Static + Carousel ads: Feature values
- Problem-focused ads (animated, static, or carousel): "Are you a frustrated student with no idea where to study? Faced biased counselling? Couldn't find the right information?"
- Influencer marketing — Globaly intro content in different regions
- Weekly informative webinars
- Ebooks with ads
- SEO blogs + AEO (Answer Engine Optimization)
- Eligibility Check traffic ads

#### MOFU — Consideration
**Goal:** Student sends first enquiry + refers others + purchases AI credits + weekly active sessions.

Student is signed up / subscribed to newsletter. Familiar with brand.

**Tactics:**
- Promote Eligibility Check: In-app sidebars, homepage section, pop-ups → Email + WhatsApp campaigns + WhatsApp community
- Feature-focused campaigns: "Send your first enquiry to an agent" (international) · "Chat with an Ambassador" (domestic + international) · "Send enquiry to institution" (domestic)
- AI Counselling promotion: Email campaigns + highlighted on key website sections
- Referral: Show after signup + when credits are low → email + WhatsApp campaign
- Behavioral tracking: Count student actions on platform → promote unused features via in-app + email + WhatsApp

#### BOFU — Conversion (Pre-Departure + Post-Arrival)
**Goal:** Student purchases add-on services and actively uses the Settle ecosystem → becomes referral source.

**Sub-Phase 1: Pre-Departure** *(trigger: offer letter uploaded or visa approved)*
- Retargeting Meta ads to students with offer letter but no pre-departure services booked
- Google Search ads for high-intent pre-departure keywords
- Automated pre-departure email sequence: 5 emails over 3 weeks
- WhatsApp sequence: 3 messages tied to checklist progress
- SEO blogs targeting pre-departure search intent

**Sub-Phase 2: Post-Arrival** *(trigger: airport pickup completed or course start date passed)*
- Auto-add to city-specific WhatsApp community on arrival
- WhatsApp messages tied to arrival triggers: Day 1 + Day 21
- Job board nudge at Day 21: in-app prompt + email + WhatsApp
- Retargeting Meta ads to arrived students not using peer support or job board
- Google Search + LinkedIn retargeting for post-arrival services
- SEO blogs targeting post-arrival student needs

**Referral Loop** *(runs across both sub-phases)*
- In-app referral prompt immediately after first paid service completion
- Referral email 48 hours after first conversion
- WhatsApp referral message at Day 30
- Dashboard reminder when credit balance drops low
- Retargeting Meta ad to converted students who haven't referred yet

---

### AGENTS FUNNEL

#### TOFU — Awareness
**Goal:** Get agent contact details + drive profile signup. Agent doesn't know Globaly.

**What to communicate:** "What is Globaly? How does it help your consultancy? Why join now?"

**Channels:**
- Product intro videos (15/30/60 sec): Meta (Landscape + Portrait) · LinkedIn · YouTube · Google Search
- Static + Carousel ads: Meta + LinkedIn Sponsored Content
- LinkedIn organic posts — platform introduction and value content
- LinkedIn outreach — personalised connection requests + follow-up DM sequence to education agents/consultants
- Cold email outreach to sourced agent contact lists
- Problem-focused ads: "Are you an agent struggling with low-quality leads, manual workflows, or no direct university access?"
- Weekly informative webinars — platform walkthrough + lead generation strategies
- SEO blogs targeting agent pain points + growth keywords
- LinkedIn thought leadership articles — weekly
- Google Search ads targeting agent-specific high-intent keywords

#### MOFU — Consideration
**Goal:** Agent completes profile, gains university partnerships, completes training, integrates CRM.

**Promote Profile Completion:**
- In-app: dashboard nudges, profile completeness progress bar
- Email + WhatsApp tied to incomplete profile fields
- LinkedIn retargeting to agents with incomplete profiles

**Push University Partnerships:**
- Email: how partnerships unlock student leads
- WhatsApp trigger: no partnership applied within 7 days
- In-app prompts showing matched available partnerships
- LinkedIn outreach to signed-up agents who haven't activated

**Promote Training Programs:**
- Email campaigns for certifications available
- WhatsApp when new training program available from partnered university
- In-app notification when certification opportunity appears
- LinkedIn sponsored: value of agent certifications

**Promote CRM Integration:**
- Email explaining time saved
- In-app prompt after agent receives first enquiry
- WhatsApp trigger when agent manages 10+ active leads

**Referral — Agent Brings Other Agents:**
- Show referral info after signup + when credit balance is low
- Email + WhatsApp referral campaign
- LinkedIn outreach to referred agent contacts

#### BOFU — Conversion
**Goal:** Agent pays credits to unlock student leads + converts consistently.

**Lead Activation:**
- Retargeting Meta ads to agents who haven't actioned available leads
- LinkedIn retargeting to agents with unread dashboard leads
- Google Search ads for high-intent lead conversion keywords
- Automated lead prompt email sequence tied to lead availability
- WhatsApp when new matched leads appear or leads about to expire
- In-app urgency prompt when leads unactioned after 24 hours

**Credit Top-Up:**
- Low-credit email when balance drops below 5 credits
- WhatsApp with ROI framing when credits run low
- In-app credit top-up prompt showing current available lead count
- Retargeting Meta ad with ROI framing to agents with low balance

**Sub-Agent Referral Loop:**
- Referral prompt after first successful lead conversion
- Referral email 48 hours after first paid lead unlock
- WhatsApp referral message at Day 30
- LinkedIn outreach to agents identified as potential sub-agent recruiters

---

### UNIVERSITIES FUNNEL

#### TOFU — Awareness
**Goal:** Get institution contact details + drive profile signup.

**Channels:**
- Product intro videos (30 sec / 1 min): Meta · LinkedIn · YouTube · Google Search
- Static + Carousel ads: Meta + LinkedIn Sponsored Content
- LinkedIn organic posts — market data, recruitment insights, platform introduction
- LinkedIn outreach — personalised DMs to International Recruitment Officers, Admissions Directors, Global Engagement Managers
- Cold email to sourced IR professional contact lists
- Event presence — ICEF-style virtual workshops
- Problem-focused ads: "40% of applications from agents are incomplete. Globaly fixes that."
- Weekly informative webinars for IR professionals
- SEO blogs targeting international recruitment keywords
- Google Search ads for IR-specific high-intent keywords
- LinkedIn thought leadership — weekly articles

#### MOFU — Consideration
**Goal:** Institution activates ambassador program, opens agent partnerships, completes course listings.

**Promote Course Listing Completion:**
- In-app: dashboard nudges, course completeness indicators, missing field prompts
- Email campaigns tied to incomplete course listings
- WhatsApp when key course fields are missing
- LinkedIn retargeting to signed-up institutions with incomplete profiles

**Launch Ambassador Program:**
- Email: setup + conversion benefit
- WhatsApp trigger: ambassador program not activated within 5 days
- In-app: setup steps prompt
- LinkedIn outreach + Sponsored Content — peer-to-peer trust data

**Open Agent Partnership Applications:**
- Email explaining how partnerships drive student enquiries
- WhatsApp trigger: no partnerships within 7 days
- In-app: show available agents in institution's region
- LinkedIn outreach to IR contacts who visited but didn't open partnerships

**Referral — Institution Refers Others:**
- Show referral info after signup
- Email + WhatsApp referral campaign
- LinkedIn outreach to referred IR contacts at peer institutions

**Engagement Tracking:**
- Count weekly actions: courses updated · partnerships approved · ambassador invitations · enquiries responded to
- Promote unused features via in-app + email + WhatsApp
- Flag inactive institutions for re-engagement sequence

#### BOFU — Conversion
**Goal:** Institution publishes training programs, receives and manages enquiries, integrates CRM.

**Training Program Publication:**
- LinkedIn retargeting: active partnerships but no published training programs
- Google Search ads: agent training + certification keywords
- Email sequence: partnerships active but no training programs
- WhatsApp prompt + in-app prompt after first agent partnership approved

**Enquiry Management + CRM Integration:**
- Retargeting Meta ads: institutions receiving enquiries but not CRM-integrated
- Google Search ads: CRM integration + enquiry management keywords
- Triggered email when 5+ enquiries with no CRM integration
- WhatsApp trigger when enquiry volume rises without CRM
- In-app CRM prompt after first student enquiry received
- LinkedIn Sponsored Content: enquiry response time + conversion data

**Ongoing Retention:**
- Monthly performance report email: enquiries received + agent certifications + ambassador conversations + course views
- WhatsApp monthly check-in with performance summary + next recommended action
- LinkedIn retargeting showing platform ROI to active institutions
- Flag declining enquiry volume → re-engagement outreach

---

## MULTI-SKILL LOADING

When working on Globaly tasks, load this skill FIRST, then the task skill:

| Task | Skills to load |
|---|---|
| Write Globaly ad copy | This brand skill + `ads/ads-creative-hooks` |
| Write Globaly landing page | This brand skill + `website/website-copywriting` |
| Write Globaly email campaign | This brand skill + `email/email-nurture-sequence` |
| Design Globaly UI | This brand skill + `design/design-auditor` |
| Plan Globaly SEO | This brand skill + `seo/seo-ai-search` |
| Write Globaly social posts | This brand skill + `social/social-content-posts` |
| Build Globaly launch strategy | This brand skill + `growth/growth-launch-strategy` |
| Write Globaly cold outreach | This brand skill + `email/email-cold-outreach` |
| Plan Globaly paid ads | This brand skill + `ads/ads-paid-strategy` |

---
