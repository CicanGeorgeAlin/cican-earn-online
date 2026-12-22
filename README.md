# CICAN EARN
**Find it. Join it. Earn it.**

CICAN EARN is an independent, global online-earning opportunity discovery platform. It helps people compare paid research, surveys, usability testing, AI training and data projects, microtasks, transcription, freelance marketplaces, tutoring, game testing and other remote opportunities.

Website: https://cicangeorgealin.github.io/cican-earn-online/

## Current release
- Mobile-first, responsive directory using the CICAN EARN midnight-navy, luminous-lime, coral, mint, blue and gold palette.
- Searchable country input: visitors can type a country even when it is not in the suggested list.
- Age-aware matching for under-16, 16–17 and 18+ visitors, plus a phone-friendly filter.
- A country-evidence filter separates published support, live checks and broad / worldwide access.
- Country eligibility is separated into published-supported countries, broad marketplace coverage, worldwide panel sign-up, and listings that still require a live eligibility check.
- Country guides: Ireland and Nigeria, plus a country-guide hub.
- Public evidence methodology and privacy notice.
- 49 opportunity listings, including Ireland-specific research panels and a specific RWS TrainAI vacancy.
- Current quality checkpoint (22 Dec 2026): Stage 2 discovery dispositions 43/43 complete; Stage 3 country/payment audits 49/49 complete (100%); no records remain pending. Next roadmap stage: structured catalogue migration, with a strict 49-record parity gate. The dashboard and chronological ledger are maintained in `strategy/PROGRESS.md`.
- Latest verified additions (19 Dec 2026): YouTube Partner Programme (including the announced 1 February 2027 ad-entry threshold change), TikTok creator monetisation (country- and feature-dependent), TranscribeMe (held pending a verifiable current contributor route), Contra (freelance marketplace; country payout checks and Free-plan fees), Freelancer.com (10% project fees, country-dependent withdrawals and milestone protections), PeoplePerHour (paid 12-month freelancer access subscription and tiered fees), Preply (tutoring marketplace; 100% trial-lesson commission and country-specific payouts), Printful (print-on-demand fulfillment; separate connected-store and US-only Quick Stores payout models), Redbubble (artist marketplace; tiered platform and markup fees; PayPal/bank payout restrictions), User Interviews, Userlytics, Gumroad, Ko-fi, KDP, IngramSpark, Patreon, Etsy, Adobe Stock, Shutterstock, TestingTime, dscout, Test IO, Userfeel and PlaybookUX. Country-specific payout and eligibility caveats are documented in `research/discovery-notes/`.
- Category, payment-method, experience and mobile-friendly filters.
- Official source links, eligibility notes, age guidance, recruitment context and payout details where confirmed.
- Pre-application reminders and scam-prevention guidance.
- Currency-aware workday and task-rate calculators that require visitor-entered assumptions rather than prefilled earning estimates.
- Structured metadata, canonical URLs, XML sitemap and GitHub Pages deployment workflow.

## Long-term strategy and autopilot
- [Master strategy](strategy/MASTER-STRATEGY.md): global earning intelligence, current opportunities, emerging work and five-year future scenarios.
- [Progress ledger](strategy/PROGRESS.md): weighted roadmap, stage gates and transparent completion reporting. Say **continue** in the project conversation to advance the next stage.
- The roadmap distinguishes verified live opportunities from emerging signals and speculative future scenarios.

## Research infrastructure added
- Machine-readable opportunity record schema in `schemas/opportunity.schema.json`, including country evidence, recruitment status, pay units, payment constraints, sources, confidence and review dates.
- Research operating manual in `research/README.md`, defining discovery, verification, publication gates, safety rules and review cadence.
- Global discovery queue in `research/discovery-queue.csv` with 43 research leads across AI evaluation, paid research, testing, language work, freelance marketplaces, creator monetisation, digital products, education and commerce. These are **research leads, not verified recommendations** and are not counted as public listings.
- Audit register in `research/catalogue-audit.csv` covers all 43 public listings as of 19 December 2026. It records completed official-source checks and remaining claim-level caveats; it is not a blanket endorsement or guarantee of work.
- Research expansion must distinguish task-based, time-based, skills-based, sales-based, audience-based and employment models.

## Next implementation stages
1. Audit every existing public listing against the new schema and official sources.
2. Build a verified country/payment matrix, prioritising Nigeria and Ireland while expanding globally.
3. Move the public opportunity catalogue into structured data without changing the current visual identity.
4. Add category, country, payment and provider detail pages generated from verified records.
5. Introduce dated change history and review workflows before claiming automated monitoring.
6. Expand SEO only as evidence-backed pages become available.

## Editorial and evidence standard
Country availability, recruitment, payment methods, rewards and task supply change. A published country list is not proof that a visitor will receive tasks. Distinguish:
- **Published country support:** the provider's current public country information names the country.
- **Broad marketplace:** the provider reports broad international coverage, but legal, account and payment restrictions still apply.
- **Worldwide panel sign-up:** registration may be possible globally, but invitations can be much less frequent in some markets.
- **Live eligibility check required:** the public evidence reviewed does not establish access for every country; visitors must check the official registration flow and payment options before investing time.

Never infer country eligibility from nationality, language, an app-store listing or a platform's general marketing copy. Residence, legal status, identity checks and payment-provider availability may matter. Keep advertised rates separate from approved rewards and money actually received. Transcription rates per audio minute/hour are not equivalent to real working-hour pay.

CICAN EARN must never publish fabricated payment screenshots, testimonials, earnings claims, or imply open recruitment without checking. Never advise users to falsify age, identity, location, residency or screening answers, use VPNs to evade country restrictions, pay upfront fees to access ordinary work, or create duplicate accounts.

## Privacy
The current release does not request accounts or collect visitor earnings data. Calculator values are processed in the browser and are not submitted to a server.

## SEO and deployment
- Country hub and country guides are listed in `sitemap.xml`.
- `robots.txt` permits crawling and points to the sitemap.
- GitHub Actions deploys the repository root to GitHub Pages on pushes to `main`.
- Google Search Console and Google Analytics are not yet connected to the dedicated CICAN EARN SEO project.
- Keyword-volume and difficulty research is pending because the connected SEO workspace currently has only 2 credits remaining; no paid metrics have been invented.

## Maintenance
Review official sources regularly. Recheck country coverage, recruitment status, payout rules, fees, age requirements and live vacancies before updating a claim. Add affiliate links only with clear disclosure and never let commission determine editorial ranking. Prefer verified country depth over thin, mass-produced location pages.

## Deployment source
The website is hosted through GitHub Pages. In repository Settings → Pages, use GitHub Actions as the build and deployment source.


## Catalogue architecture

The canonical catalogue now lives in `data/opportunities.json`, governed by `schemas/opportunity.schema.json`. GitHub Pages runs `scripts/build_catalogue.py` before deployment to validate source records, six-market evidence, source dates, audit/queue parity and filter regression fixtures, then generates the existing front-end card array. Edit the structured JSON, not the generated card block in `index.html`.

Stage 4 migration completed on 22 December 2026: 49/49 records preserved and matched against the audit register, Stage 3 queue and migration parity baseline. The deployment build also checks inline JavaScript syntax.
