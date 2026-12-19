# CICAN EARN — Long-Term Master Strategy

**Brand promise:** Find it. Join it. Earn it.
**Strategic ambition:** Build a trusted global intelligence platform for discovering, evaluating and preparing for online earning opportunities—today and as the world of work changes over the next five years.

> This is a strategy and operating plan, not a claim that every opportunity is available in every country or that future earning models are guaranteed to appear.

## 1. North Star

CICAN EARN should help a person answer five questions:
1. What legitimate online earning routes exist?
2. Which routes can I actually access from my country and with my age, skills, language, equipment and payment options?
3. What work is genuinely available now, and what is merely advertised or theoretically possible?
4. What are the costs, risks, effort, payment conditions and realistic uncertainties?
5. What skills or tools should I develop to benefit from emerging opportunities?

The competitive advantage must be **evidence depth + global coverage + useful matching + future awareness**, not raw listing count.

## 2. Three time horizons

### Horizon A — Earn now

Only publish an opportunity as currently actionable when the provider's official information supports the relevant claims. Record country, residency, age, work availability, application status, pay unit, approval conditions, payment methods, payout threshold, fees, equipment, skills and source dates.

Use distinct statuses: accepting applications; registration open but work limited; project-based recruitment; waitlist; temporarily closed; closed; and unknown. Never infer task supply from registration availability.

### Horizon B — Emerging

Track new job families, tools, marketplaces and business models that show credible early signals. Examples to investigate include:
- AI evaluation, model auditing, multimodal data work and specialist human feedback.
- Synthetic-media quality control, provenance review and content authenticity services.
- AI-assisted personal services, workflow building and small-business automation.
- Robotics, spatial computing and real-world data capture/annotation.
- Personalised education, coaching and expert-led learning products.
- New creator, community, licensing and digital-product business models.
- Local-to-global services enabled by translation, AI tools and remote marketplaces.

Each emerging item must include evidence signals, adoption stage, barriers, uncertainty and a next-review date. Do not label a trend an earning opportunity until a real route to payment is established.

### Horizon C — Five-year futures

Maintain a clearly separate **Future Watch** section. Forecast possible roles and earning models using scenarios, not promises. Every forecast must state:
- Forecast horizon and date created.
- Evidence signals and sources.
- What must happen for the opportunity to emerge.
- Adoption barriers, regulation, platform concentration and economic risks.
- Who may benefit and who may be excluded.
- Confidence level and alternative scenarios.
- What skills can be developed now without buying speculative courses or equipment.

Use three scenario labels: plausible, possible, and highly uncertain. Forecasts are not live jobs, verified providers or income claims. Revisit them quarterly and retire or rewrite forecasts when evidence changes.

## 3. Global coverage model

Build a country evidence matrix rather than declaring platforms worldwide. For each country, distinguish:
- Registration and legal residence eligibility.
- Recruitment and actual project availability.
- Identity, tax and age requirements.
- Supported payment rails, currencies, withdrawal thresholds and fees.
- Whether a payment method is locally usable and withdrawable.
- Language, device, connectivity and equipment constraints.
- Official source, checked date and confidence.

Expand across all regions. Nigeria and Ireland are early deep-research markets, not limits on the project. Build coverage in waves across Africa, Asia-Pacific, Europe, the Americas and the Middle East. Avoid country pages that simply copy generic claims.

## 4. Opportunity taxonomy

Maintain a flexible taxonomy with earning model and work type as separate dimensions.

### Core categories
- Paid research: surveys, interviews, focus groups, academic studies, diary studies and consumer panels.
- Testing: websites, apps, games, prototypes, accessibility and product trials.
- AI and data: annotation, evaluation, search quality, language, voice, image/video, specialist feedback and safety review.
- Language: transcription, captioning, translation, localisation, voice-over and speech collection.
- Microtasks: categorisation, data checks, small digital tasks and localised assignments.
- Freelance and remote services: writing, design, software, analysis, operations, customer support, sales and bookkeeping.
- Education: tutoring, language instruction, mentoring, courses and expert-led learning.
- Creator economy: video, streaming, podcasts, newsletters, memberships, sponsorships and community products.
- Digital products: templates, software, e-books, courses, stock media, illustrations and print-on-demand.
- Commerce: online selling, ecommerce, marketplaces, resale and fulfilment-enabled stores.
- Specialist work: mystery shopping, research recruitment, accessibility testing and professional expert networks.

### Earning models
Task-based; time-based; skills-based; sales-based; audience-based; employment; licensing/royalty; and mixed. A platform may use more than one model.

## 5. The evidence and trust engine

Every public record should be a structured object using `schemas/opportunity.schema.json`. Each record needs a unique ID, official provider URL, dated evidence, country-specific statuses, age, work/recruitment status, reward unit, payout details, requirements, risk notes, confidence and review date.

### Evidence hierarchy
1. Official terms, help centre, country list, payment policy and live project/job posting.
2. Official provider announcements and contributor communications that can be independently dated.
3. Credible independent sources used as leads or context, never to override official restrictions.
4. Community reports used as signals requiring investigation, not proof of provider policy or guaranteed payment.

### Required distinctions
- Registration open is not the same as paid work available.
- Country support is not the same as project availability.
- Advertised pay is not the same as approved reward or received money.
- Per-audio-minute rates are not hourly working rates.
- Marketplace access is not a promise of clients or sales.
- A payment provider's availability does not prove a platform supports payouts there.

### Trust and safety
Reject or flag upfront fees, pay-to-unlock schemes, money-mule requests, unrealistic guarantees, suspicious crypto deposits and identity/location falsification. Never invent testimonials, payment proof, earnings or recruitment. Never rank by commission. Disclose commercial relationships. Protect minors and follow applicable age and safeguarding rules.

## 6. Matching and decision support

Progress from simple filters to a transparent matching system. Match only on information the visitor chooses to provide: country of residence, age band, languages, skills, device, available time, experience and payment preferences.

Show why an opportunity matches and what remains uncertain. Do not claim a personalised recommendation is guaranteed income. Do not request identity documents, account credentials or sensitive financial information.

Future comparison features should calculate effective hourly outcomes only from user-entered or properly sourced assumptions, accounting for unpaid screening, rejected tasks, idle time, fees and expenses. Clearly separate gross, net and hypothetical values.

## 7. Research and data architecture

Keep the public website fast and static while separating the content layer from the interface.

Recommended evolution:
1. Structured JSON records validated against the schema.
2. Source register and change history for every record.
3. Build-time generation of provider, category, country and payment pages.
4. Validation scripts for duplicate IDs, missing sources, stale reviews, broken URLs, unsupported claims and malformed data.
5. Review queue for changed provider pages, user reports and country/payment changes.
6. Only later, consider a database or user accounts if there is a clear privacy, security and operational case.

Do not claim live monitoring, automatic eligibility checks, a live database or real-time job supply until each exists and is tested.

## 8. Product roadmap and stage gates

### Stage 0 — Foundations
Lock the mission, evidence rules, taxonomy, schema, repository workflow, privacy boundaries and progress measurement. **Deliverable:** this master strategy and the research infrastructure.

### Stage 1 — Audit the current catalogue
Review all existing public listings individually. Check official URLs, country claims, age, payment, pay units, recruitment status, duplicated programmes and stale information. Remove or downgrade unsupported claims. **Gate:** every listing has a documented audit outcome.

### Stage 2 — Global opportunity discovery
Work through the discovery queue and expand it systematically across earning models and regions. Verify each lead before publication. **Gate:** new public records meet the evidence standard.

### Stage 3 — Country and payment intelligence
Build a country-by-country matrix, beginning with priority markets and expanding by region. **Gate:** country pages provide actionable, sourced eligibility and payout guidance rather than generic global claims.

### Stage 4 — Structured catalogue migration
Move the public listing data into validated structured records and generate the directory from that source. Preserve existing functionality and visual identity. **Gate:** parity checks show no lost listings or broken filters.

### Stage 5 — Discovery and comparison
Add category, country, provider and payment-method landing pages; comparisons; transparent matching; and improved decision support. **Gate:** every comparison is evidence-based and clearly dated.

### Stage 6 — Emerging opportunity radar
Create a separately labelled emerging-work tracker with adoption signals, barriers and review history. **Gate:** no speculative concept is presented as a live job.

### Stage 7 — Five-year Future Watch
Publish scenario-based forecasts and skill preparation guides. **Gate:** every forecast shows assumptions, uncertainty, sources and review date.

### Stage 8 — Growth and sustainability
Build technical SEO, useful editorial content, accessibility, performance, partnerships and carefully disclosed monetisation. **Gate:** no monetisation arrangement compromises ranking or trust.

### Stage 9 — Continuous quality and expansion
Audit the full catalogue, country coverage, links, sources, accessibility, privacy, security, performance and search visibility on a recurring schedule. Expand only where evidence quality can be maintained.

## 9. SEO and distribution

Build search architecture around real user intent: country + earning model; category + skill; payment method + country; beginner requirements; platform comparisons; and emerging-work explainers. Each page must answer a distinct question with original, current evidence. Avoid mass-generated thin pages, keyword stuffing and guaranteed ranking claims.

Use Search Console to observe impressions, queries, indexing and click-through. Use keyword tools only when budget and data justify it. Build social distribution around useful explanations and transparent updates, not exaggerated income promises.

## 10. Governance and sustainability

Keep editorial verification independent from future affiliate or sponsor relationships. Disclose affiliate links clearly, never fabricate referrals, and never let commission determine ranking. Consider revenue only after the directory has enough depth and trust to deserve it. Possible later models include disclosed affiliate partnerships, sponsored educational placements clearly separated from rankings, business research tools and premium professional intelligence—subject to legal, privacy and user-value review.

## 11. Autopilot operating protocol

When the user says **continue**, execute the next incomplete stage without asking them to choose a workstream.

At each cycle:
1. Read the current repository and project state before editing.
2. Identify the next smallest valuable stage and its acceptance criteria.
3. Research primary sources where claims are time-sensitive.
4. Implement a bounded change with a clear commit message.
5. Run relevant syntax, schema, data, link, navigation and build checks.
6. Check deployment status; do not report success while queued or running.
7. Update the stage ledger with completed, in-progress, blocked and next work.
8. Report evidence, changed files, commit, tests, limitations and the next step.

Do not make destructive changes, spend paid credits, create accounts, accept legal terms, publish personal data or make financial commitments without explicit approval.

## 12. Progress measurement

Report two different percentages so that progress is honest:
- **Programme completion:** weighted completion of the full long-term roadmap. Foundations and planning count, but cannot make the whole project appear nearly finished.
- **Current-stage completion:** completion of the active stage against its acceptance criteria.

Use the following initial programme weights (total 100%): Stage 0 foundations 5%; Stage 1 audit 10%; Stage 2 discovery 15%; Stage 3 country/payment intelligence 15%; Stage 4 structured migration 10%; Stage 5 discovery/comparison 10%; Stage 6 emerging radar 10%; Stage 7 Future Watch 5%; Stage 8 growth/sustainability 10%; Stage 9 continuous quality/expansion 10%.

Score each stage by verified deliverables, not time spent or number of commits. A stage is not complete until its acceptance gate passes. Recalculate weights only with a documented strategy revision. Continuous expansion means the platform can have a stable release while the broader mission remains ongoing.

### Current baseline
- Stage 0: foundations partially established; master strategy now documented.
- Stage 1: not yet audited in this strategy cycle.
- Stages 2–9: planned; no completion claimed.
- The discovery queue began with 40 leads and now contains 43 rows after three verified discoveries were added; queue rows are leads, not verified opportunities.
- Current public catalogue baseline: 25 listings, subject to individual audit.

## 13. Definition of success

CICAN EARN succeeds when people can make better-informed decisions about online earning because the platform tells them not only what exists, but where it works, what is required, how payment actually functions, what is uncertain, what is risky and what may emerge next.

**The principle:** Find it. Verify it. Explain it. Help people prepare. Never promise what the evidence cannot support.