# CICAN EARN — Autopilot progress ledger

Last updated: 2026-12-22

## Programme progress — reconciled 22 December 2026

**Programme completion: 55.0%.**  
**Completed stages: 0, 1, 2, 3 and 4.**  
**Latest completed stage: Stage 4 — Structured catalogue migration.**  
**Stage 4 completion: 100% (49/49 records migrated; schema, parity, filter regression and deployment checks passed).**  
**Next stage: Stage 5 — Discovery and comparison (not started).**

Percentages use the weighted roadmap in [MASTER-STRATEGY.md](MASTER-STRATEGY.md). Programme completion is the sum of each stage's weight multiplied by its verified completion fraction. Stage 2 has 43/43 discovery leads with a documented disposition (publish, hold, or existing-listing overlap). Stage 3 has 49/49 public catalogue records with a documented country, payout, fee, timing and source-freshness audit. Only evidence-passing opportunities are public records; a Stage 3 audit may retain caveats or require account-level checks.

## Weighted roadmap

| Stage | Weight | Status | Completion |
|---|---:|---|---:|
| 0. Foundations | 5% | Complete | 100% |
| 1. Audit current catalogue | 10% | Complete | 100% |
| 2. Global opportunity discovery | 15% | Complete | 100% |
| 3. Country/payment intelligence | 15% | Complete | 100% |
| 4. Structured catalogue migration | 10% | Complete | 100% |
| 5. Discovery and comparison | 10% | Not started | 0% |
| 6. Emerging opportunity radar | 10% | Not started | 0% |
| 7. Five-year Future Watch | 5% | Not started | 0% |
| 8. Growth and sustainability | 10% | Not started | 0% |
| 9. Continuous quality and expansion | 10% | Not started | 0% |

## Stage 4 migration checkpoint — 22 December 2026

- Canonical source: `data/opportunities.json` (49 structured records).
- Contract: `schemas/opportunity.schema.json`, including preserved display fields and country-specific age evidence.
- Build: `scripts/build_catalogue.py` validates required fields/enums, six-market evidence, source URLs/dates, ID parity against the catalogue audit, Stage 3 queue and legacy parity snapshot; it also runs filter regression fixtures and Node syntax checking.
- Deployment: GitHub Pages workflow generates the card array from structured JSON; it no longer relies on a hand-maintained inline list.
- Regression fixes: blank country selection now shows all markets; confirmed-country filtering no longer mislabels feature-dependent programmes as confirmed; check/broad evidence filters use their respective country modes; age filtering now respects Superprof's different age rules by country.
- Gate: 49/49 IDs match across structured data, audit register, Stage 3 queue and parity snapshot; 49 unique records; build and deploy passed in [GitHub Actions run 650](https://github.com/CicanGeorgeAlin/cican-earn-online/actions/runs/51049208751).
- Limitation: automated syntax/parity/filter-regression checks passed; a separate manual browser-based visual/responsive session was not available during this run.

## Latest reconciliation — 22 December 2026

- Stage 2 discovery queue: 43/43 leads have a documented disposition (100%); evidence-gated publication remains separate from lead disposition.
- Stage 3 country/payment audit: 49/49 public listings reviewed (100%); no pending records.
- Stage 4 structured migration: 49/49 records generated from JSON; schema, audit, queue, parity and filter regression checks passed; GitHub Pages deployment succeeded.
- Current public catalogue: 49 opportunity records; 49 unique audit-register IDs; no duplicate IDs found.
- Upwork re-audited. Corrected the earlier unsupported claim that direct local-bank payouts were individually confirmed in Ireland, the UK, India and South Africa. The provider publishes broad 180+ country support, but its account-specific Withdrawals screen is authoritative. Nigeria's Direct to Wallet providers are explicitly listed.
- Superprof expanded from Ireland-only to six country-specific tutor marketplaces, with country-specific payout and commission models.
- Stages 3 and 4 are complete. Next: Stage 5 discovery and comparison pages; every comparison must remain evidence-based and clearly dated.
- Historical entries below are retained as a chronological log; older percentages and "next lead" references describe the date they were recorded and are not the current dashboard.

## Stage 0 — Foundations: accepted

- [x] Existing repository inspected before changes.
- [x] Opportunity evidence schema added at `schemas/opportunity.schema.json`.
- [x] Research and verification operating manual added at `research/README.md`.
- [x] Initial 40-lead discovery queue added at `research/discovery-queue.csv` (later expanded to 43 leads; queue rows are leads, not verified listings).
- [x] Long-term master strategy added at `strategy/MASTER-STRATEGY.md`.
- [x] Strategy defines current, emerging and five-year future horizons.
- [x] Strategy defines stage gates, safety rules, evidence standards and weighted progress reporting.
- [x] Main README links to the strategy and progress ledger.
- [x] GitHub Pages deployment for the README/strategy baseline commit succeeded (run 50379859266; commit 46add4b572e7f845ee769fa397c89cb428fb09e6).

## Stage 1 — Audit current catalogue

- [x] Confirmed the Stage 1 baseline contained 25 public opportunity records; all 25 received documented audit outcomes before Stage 2 expansion.
- [x] Created `research/catalogue-audit.csv` with an audit row for every baseline public record; Stage 2 additions also receive an audit row before publication.
- [x] Completed an initial official-source pass for Prolific, UserTesting, Triaba, Prime Opinion, Freecash, Clickworker, ySense, AttaPoll, Microworkers, OneForma, Outlier, TELUS Digital AI, Respondent, PlaytestCloud, uTest, Rev, GoTranscript, Fiverr, Upwork, RED C Live, iReach Conversations and Irish Opinions.
- [x] Recorded material age-label discrepancies for Freecash and AttaPoll.
- [x] Recorded UserTesting's experience-specific country coverage and explicit Nigeria exclusion.
- [x] Verified Triaba's separate Ireland and Nigeria panel/payment pages.
- [x] Verified age or payout discrepancies/qualifications for ySense, Microworkers, Fiverr, Rev, GoTranscript, RED C Live and iReach Conversations.
- [x] Identified a current Ireland-specific TELUS AI Community vacancy lead; it remains a dated vacancy, not a generic evergreen job.
- [x] Re-verified the specific RWS TrainAI Ireland Search Engine Evaluator vacancy, including residency, 18+ rule, workload, advertised rate, payment routes and Gmail-only application requirement.
- [x] Checked Superprof's Ireland tutor page and payment model; its student subscription, tutor's optional online-payment commission and direct-payment model must not be conflated.
- [x] Verified Acumen's Republic of Ireland age/residency terms, €1-equivalent Sharepoints rate and €10 voucher threshold.
- [x] Verified Irish Opinions' 16+ Ireland eligibility, US$50-equivalent standard redemption threshold and one-year points expiry.
- [x] Corrected the public age model for Freecash (16+ eligible offers/games; surveys 18+), ySense (16+ outside US subject to local variations), and AttaPoll's baseline/local-age/guardian-consent qualifications.
- [x] Corrected RED C Live's public eligibility wording from 'permanent Irish resident' to 'resident in Ireland'.
- [x] Updated the 16–17 filter to use explicit minimum-age metadata where available, while keeping under-16 recommendations disabled.
- [x] Verified uTest's 18+ rule, twice-monthly payout schedule, country-dependent PayPal/Payoneer and Ireland's Wise-powered direct-bank-transfer support.
- [x] Verified Fiverr's 80% freelancer proceeds and parent/guardian-owned account rule for ages 13–17.
- [x] Reconfirmed Upwork's 180+ country scope and 18-or-local-age-of-majority rule.
- [x] Rechecked GoTranscript's current not-accepting-new-applicants waitlist and clarified audio-minute meaning.
- [x] Rechecked Rev's current waitlist, published per-audio-minute rate bands and official contractor agreement requiring over 18 or the higher local age of majority.
- [x] Rechecked the current TELUS Ireland Media Search Analyst vacancy (ReqEG-775) and narrowed the public listing to that specific project.
- [x] Rechecked the RWS Ireland application form and recorded its inconsistent weekly-hours descriptions for applicant clarification.
- [x] Verified Prolific's £6/$6 combined PayPal cashout threshold, non-US PayPal country-matching rule and 30 July 2026 waitlist mechanics; invitation timing is not predictable.
- [x] Verified Prime Opinion's first $5 cashout threshold and reward-specific later minimums; Ireland and Nigeria remain listed supported markets.
- [x] Verified Triaba Ireland's €0.20–€4+ survey range, €10 PayPal minimum and 5% fee; kept Nigeria payout terms separate.
- [x] Verified OneForma's global Payoneer/PayPal/Tipalti options, Connected requirement, typical $10 minimum and project-specific weekly/biweekly cycles.
- [x] Verified Outlier's current permitted-country policy includes Ireland, with project-specific restrictions, location verification and weekly Tuesday payment.
- [x] Rechecked UserTesting's 15 December 2026 country matrix: Ireland is supported in both New and Classic experiences; Nigeria is explicitly listed as not currently tested. The country sets differ by experience.
- [x] Verified UserTesting's 18+ Contributor Network rule and PayPal payment 14 days after test completion; public country data now includes the union of both experience lists.
- [x] Verified Clickworker's country-dependent registration pauses, account-specific payment methods, and published PayPal/SEPA/Payoneer minimums; removed an unsupported certainty about its minimum age.
- [x] Verified Microworkers' under-18 prohibition, pre-withdrawal KYC, country-dependent payout thresholds and twice-weekly payment processing.
- [x] Verified Respondent's 18+ rule, researcher-confirmed incentive process, possible 5% or US$1 (whichever greater) processing fee, and typical 7–10 business-day processing through Tremendous.
- [x] Verified PlaytestCloud's worldwide panel signup caveat, lower invitation frequency outside the US/UK/Canada, per-invitation rewards, no redemption minimum, Tremendous payout choices and typical payment within 3 days; clarified parent/guardian setup for child tests.
- [x] Verified Superprof Ireland's tutor payment options, 10% online-payment commission without Premium, $30 PayPal payout threshold and 3-working-day transfer; disclosed unresolved tutor-specific age interpretation.
- [x] Added Acumen's inactivity rule: membership may be closed after more than six months without panel activity, with 30 days after notice to redeem or reactivate.
- [x] Updated the public opportunity cards and evidence register for these findings without changing the visual design.
- [x] Rechecked Triaba Nigeria's local payment page and terms: country-specific reward range, mobile-network and retailer redemption minimums, delivery timing, and 15+ membership rule are now distinguished from Ireland's separate payout terms.
- [x] Rechecked Clickworker's official worker pages: country pauses and payment thresholds confirmed; workforce age demographics are not treated as a formal minimum-age rule.
- [x] Rechecked Respondent's current incentive help: USD incentives, Tremendous redemption, 5% fee with US$1 minimum, country-dependent payout choices and 7–10 business-day timing.
- [x] Rechecked PlaytestCloud's child-testing guidance and clarified that an adult must create/verify the child profile and supervise the test.
- [x] Rechecked UserTesting's applicant and payment FAQs: 18+ applicant age, verified PayPal requirement, USD payment, automatic 14-day transfer and no minimum payout threshold are now explicit; country-specific test eligibility remains governed by the separate experience country list.
- [x] Expanded Clickworker's official-source review to its worker overview and registration instructions; its legal-work requirement and date-of-birth collection do not establish a numerical minimum age, so the public listing continues to disclose the uncertainty.
- [x] Reconciled Superprof Ireland's legal-age terms, free tutor listing, tutor-set rate range, 10% optional online-payment commission, $30 PayPal payout threshold and 3-working-day transfer; rechecked the current €49/month student-side Student Pass and the Ireland terms' PayPal/Irish-bank payment routes.
- [x] Rechecked Microworkers' official worker FAQ and guidelines: 10% fee on tasks marked Satisfied and dashboard-specific country payout options are now included in the evidence record.
- [x] Rechecked RED C Live's official FAQ and panel terms: all three payment routes, €50 threshold, monthly processing window and delayed survey-point credit (up to three months) are now stated separately.
- [x] Rechecked Acumen's current panel terms: invitations are not guaranteed, surveys can end early with reduced/no points depending on progress, and rewards may be held for quality-control checks; these caveats are now explicit in the listing.
- [x] Rechecked Respondent's current participant landing page against its payment-help article: marketing copy advertises 1–3 invitations/month, US$50–US$250 typical studies and payment in a few days with no fees, while the specific payment-help article states 7–10 business days after researcher confirmation and a 5% fee (US$1 minimum). Public catalogue keeps the more specific fee/timing terms and does not publish invitation or headline study-value claims as expected earnings. The public payout-method tags no longer imply PayPal is a guaranteed redemption option.
- [x] Rechecked Respondent's current payment policy and terms: USD incentive, Tremendous country-specific redemption, 7–10 business-day timing, 5% fee with US$1 minimum and no withdrawable Respondent balance are now explicit; legacy PayPal references are no longer presented as guaranteed.
- [x] Rechecked Irish Opinions' current member terms: eligibility, non-time-based rewards, US$50-equivalent standard threshold and one-year point expiry remain confirmed.
- [x] Located Clickworker's official rest-of-world General Terms: §2.1 explicitly requires users to be 18+. Updated the public record and audit register; also documented country-paused registration, country-specific payment options, published payout thresholds, EU tax details and stated PayPal/SEPA fees.
- [x] Verified OneForma's official contributor terms require age 18+. Reconciled current payout help: global methods are account/region-dependent, the method must show Connected, the typical minimum is US$10, cycles are project-dependent, and PayPal is capped at US$300 per year. Updated public listing and audit register.
- [x] Verified Outlier’s current official allowlist includes Ireland but not Nigeria, and its Terms require contributors to be at least 18 or the local age of legal majority; public listing and audit register updated.
- [x] Verified PlaytestCloud’s worldwide signup caveat, location/demographic-driven invitation frequency, ages 3–15 child profiles with parent/guardian onboarding and supervision, official $5–$9 typical 15-minute reward guidance, no redemption minimum and Tremendous payout timing; public listing and audit register updated.
- [x] Verified Fiverr’s current payout methods, withdrawal minimums and Fiverr fees (PayPal $1/$0, Payoneer $10/$3, bank transfer via Payoneer $20/$1), alongside location restrictions; public listing and audit register updated.
- [x] Rechecked ySense's official age and cashout help: 16+ outside the US subject to local variations; cashouts are USD, normally up to 10 business days and up to 15 for new/first-cashout accounts. Public listing and audit register now state the timing and account-specific threshold.
- [x] Rechecked AttaPoll's Ireland-specific terms: 13+ baseline subject to higher local online-service age, under-18 guardian review/consent, activity verification, country/payment-specific in-app withdrawal threshold, and six-month completed-activity dormancy forfeiture. Public listing and audit register updated.
- [x] Expanded Upwork payout evidence: Nigeria is explicitly listed for Direct to Wallet; Direct to Local Bank is listed at US$0.99 per transfer; Payoneer/provider fees may apply; hourly and fixed-price release timing clarified. Public listing and audit register updated without implying all methods appear in every account.
- [x] Rechecked RED C Live's official FAQ for its €1-per-five-minutes typical survey reward, €50 threshold, monthly payout processing, delayed point credit and three payment routes; refreshed audit evidence.
- [x] Rechecked iReach Conversations' current thresholds: vouchers from €15, PayPal/Revolut from €20, with points normally credited within a couple of days; audit record reconciled.
- [x] Rechecked Irish Opinions' official Ireland 16+ eligibility, one-year point expiry and non-time-based rewards; audit record reconciled.
- [x] Rechecked the live RWS Ireland vacancy and application form: vacancy states 8–20 hours/week (average 15), while the application asks for a commitment up to 40 hours/week; discrepancy remains clearly disclosed for applicants to clarify.
- [x] Rechecked Prime Opinion's official first-claim help (4 Nov 2026) and country-availability list (3 Nov 2026): the first claim requires at least US$5 even where a later local reward card has a lower minimum; later reward minimums and redemption methods are account/country-specific. Ireland and Nigeria are both explicitly listed as available markets. Public listing retains the US$5 first-claim rule and tells users to check their own Rewards screen.
- [x] Rechecked Clickworker's country-registration guidance and payment options: registration may be paused by country; payment routes are account-specific, with SEPA listed for EU countries and other methods varying. Ireland/Nigeria live signup and exact account-level options remain deliberately unclaimed.
- [x] Rechecked Microworkers' official FAQ: actual withdrawal routes vary by country and are only confirmed in the worker dashboard; KYC is required before withdrawal and tasks rated Satisfied incur the published 10% worker service fee. Country-specific Ireland/Nigeria routes remain unclaimed.
- [x] Rechecked Respondent's Tremendous country-choice guidance: virtual gift card options depend on recipient country, and typical delivery is 7–10 business days after researcher confirmation. Public listing continues not to guarantee a specific redemption route for Ireland or Nigeria.
- [x] Completed the Stage 1 acceptance gate: all 25 public listings have a documented audit outcome in the eight-field audit register, matched one-to-one with the 25 public records.
- [x] Reconciled supported claims and explicitly recorded conditional, unknown, conflicting or unresolved details rather than treating partial evidence as universal eligibility or guaranteed payout.
- [x] Applied corrections, narrower descriptions and holds where official evidence required them; the current Upwork recheck is recorded in `research/discovery-notes/upwork.md`.
- [x] Reviewed 64 official-source references for resolution and replaced/documented stale or inaccessible URLs where identified. Source freshness and ongoing changes remain subject to periodic recheck.
- [x] Confirmed schema-backed record validation is deferred to Stage 4: current public records remain legacy JavaScript objects and do not yet contain all required structured fields.

The audit CSV is an evolving evidence register, not a declaration that every possible claim for all 26 listings is fully verified. The Stage 1 gate is narrower: every public listing must have a documented audit outcome. That gate is now passed; unresolved claim-level questions remain visible in each row's next-action notes and must not be presented as confirmed facts.


### Schema compatibility note

A structural check of the 25 baseline legacy in-page opportunity objects confirmed that none contained every required field in `schemas/opportunity.schema.json` (for example `model`, `categories`, `country_evidence`, `age_minimum`, `last_verified` and structured `sources`). This is expected before Stage 4; do not claim these legacy objects pass schema validation. Stage 1 documented and reconciled the 25-record baseline. The first Stage 2 addition, User Interviews, has a separate official-source audit row. Stage 4 will migrate the catalogue to schema-backed records and run full validation.

## Current stage and next action

**Stage 2 — Global opportunity discovery.** The expanded 43-lead queue now has 34 documented dispositions: 12 overlaps with existing public listings, five holds (DataAnnotation, Remotasks, Appen Experts, Welo Data and Meridial), and sixteen verified new publications (User Interviews, Userlytics, Gumroad, Ko-fi, KDP, IngramSpark, Patreon, Etsy, Adobe Stock, Shutterstock, TestingTime, dscout, Test IO, Userfeel and PlaybookUX). This is 34/43, or 79.1% of queue triage. The public catalogue now contains 41 unique records and the audit register has 41 matching rows. The original 40-lead queue was expanded by three verified discoveries (KDP, IngramSpark and PlaybookUX); YouTube Partner Programme and TikTok creator monetisation remain open leads, not published records. User Interviews distinguishes Ireland recruitment eligibility from its narrower UI-distributed incentive-country list; Nigeria is excluded. Userlytics confirms Ireland via PayPal; Nigeria remains conditional because Userlytics does not specifically confirm the Paga-linked route. Gumroad confirms local bank payouts in EUR for Ireland and NGN for Nigeria, with a US$100 minimum and 18+ payout requirement. Ko-fi pays directly through PayPal/Stripe; Ireland is supported and Nigeria remains conditional pending account-level onboarding. KDP confirms Ireland EUR EFT with no minimum and Nigeria NGN wire only with marketplace-specific thresholds. IngramSpark confirms Ireland EUR BACS and lists Nigeria USD PayPal conditionally; the payout guide's revision date is unclear. Patreon confirms Ireland EUR and Nigeria NGN local-bank payout; the exact NGN fee is not itemized. Etsy confirms Ireland and excludes Nigeria; Irish sellers face a €20 daily deposit minimum, 4% + €0.30 processing, 6.5% transaction and variable setup/listing/advertising costs. Adobe Stock confirms 33%/35% net-license royalties, a US$25 threshold and 45-day first-sale wait; Ireland's US withholding treaty rate is 0%, while Nigeria's non-treaty withholding is 30% and payout-provider access remains conditional. Shutterstock confirms PayPal/Payoneer/Skrill only, $25–$2,000 threshold and monthly 7th–15th payout; provider access and possible 90-day waiting periods are account-dependent. TestingTime confirms PayPal or bank/IBAN, a country-specific wallet threshold and about 10 business days after request; Ireland/Nigeria are not core markets and Nigeria's PayPal route is conditional. dscout confirms PayPal-only USD rewards, standard 10-business-day payment after mission close and Express missions restricted to US/UK; Ireland is a live signup check and Nigeria is conditional on PayPal partner eligibility. Test IO confirms Ireland and Nigeria bank transfer and PayPal support; Ireland bank transfer is free in the country table, while Nigeria incurs US$10–US$25 with Test IO covering US$3; payout threshold is US$25 and bank cycles run 11th/26th. Userfeel lists $3–$30 per test and approved wallet rewards in about one week, but country-specific payout methods and minimums are not published; Ireland/Nigeria remain live checks. PlaybookUX says its tester panel is open worldwide and pays via PayPal within eight days; Nigeria remains conditional on PayPal partner eligibility. Welo Data is held because Irish/Nigerian talent pools are not active paid jobs and project payment terms are only disclosed on onboarding. Meridial is held because it publishes fortnightly processing but not the provider, currency, fees or country-specific payout route. Appen Experts remains unpublished until country/project access is verified. Next lead: CR-001 YouTube Partner Programme. All future leads remain unpublished until they independently pass the official-source publication gate. Latest verified correction: Superprof Ireland's Student Pass is now €49/month (student-side), not the outdated €39 figure; the public card and audit register were corrected. The source-link tracker now contains 176 unique official source URLs: 64 references from the 18 Dec review plus 112 additional URLs resolved and recorded on 19 Dec 2026; the inaccessible Clickworker legacy help URL was replaced by the current official 'How much will I be paid?' article; RWS vacancy and application URLs were confirmed through current official RWS search results; Prime Opinion's country-availability source was added and confirms both Ireland and Nigeria; Respondent's current participant marketing page was added to document a conflict with its specific payment-help terms. This confirms page resolution only, not the freshness or truth of every claim. The Triaba audit source was corrected from French-Canadian terms to Ireland terms. Prime Opinion's audit evidence was reconciled to remove contradictory legacy wording: its official help article dated 4 Nov 2026 confirms a US$5 first-claim minimum; later reward minima vary. Rev's official Services Agreement age rule was added; GoTranscript and the TELUS Ireland vacancy do not state a numerical age in the reviewed recruitment content, so the public catalogue does not invent one. Upwork's official Direct to Wallet country list confirms Nigeria is an eligible market, but the method may not appear on every account due to profile, rollout and wallet-provider conditions; this caveat is now explicit in the audit and public listing. Next focus: close remaining material claims for providers still partially audited, especially payment fees, country eligibility, payout thresholds, pay units and recruitment status; assess source content freshness and changes, now that all 176 tracked references have a resolved official URL or documented replacement; review all 40 public listings for unsupported claims and decide whether any need narrowing or archival. Stage 1 passed on 19 December 2026 because all 25 public listings have documented audit outcomes. This does not mean every claim is fully verified; unknowns, conflicts and conditional availability remain explicitly disclosed. Full schema validation remains Stage 4 after the legacy catalogue migration. Do not publish speculative country or payout claims. Preserve the current visual identity while correcting data.


### 19 December 2026 — RWS Ireland vacancy recheck
- [x] Reopened the official RWS vacancy and its live application form. The vacancy remains listed; its overview gives an example 8–20 hours/week (average 15) and its requirements specify 5–20 hours/week. The application form separately asks applicants to guarantee 5–40 hours/week. The discrepancy is confirmed and remains unresolved; the public listing continues to disclose it and advises written clarification before acceptance. The vacancy still states Ireland residence, 18+, English (Ireland), smartphone/computer, reliable antivirus and internet, NDA, training/assessment, Gmail-only application, PayPal/bank payment and up to US$18/hour. These are vacancy-specific terms, not a general RWS guarantee. Official pages: https://jobs.lever.co/rws/eaf1a9a4-fdb7-4bd4-b183-f93d7cda34f0 and https://jobs.lever.co/rws/eaf1a9a4-fdb7-4bd4-b183-f93d7cda34f0/apply.
- Stage 1 is complete at 100% against its defined gate (a documented audit outcome for every listing). The RWS hours discrepancy remains disclosed as an unresolved claim-level issue; it does not erase the documented audit outcome.

## Reporting protocol

After each user message saying **continue**, inspect the repository and latest workflow state, continue the next unfinished acceptance criterion, research and implement in small verified steps, update this ledger, and report:
1. Programme completion.
2. Current-stage completion.
3. Files and commits changed.
4. Tests and deployment state.

Do not count unverified leads as published opportunities, and do not describe queued deployments as successful.

### 19 December 2026 — TELUS Ireland vacancy status recheck
- [x] Rechecked the official TELUS Digital vacancy and the current Ireland-filtered AI Community careers results. The Ireland filter still returns one AI Community role: Media Search Analyst - English (Ireland), ReqEG-775, part-time and remote. The vacancy remains accessible and lists one-year Ireland residence, full professional English, Apple ID, familiarity with Ireland's media/cultural landscape, secure broadband/computer, an open-book qualification exam and ID verification.
- [x] Compensation is not stated in the reviewed vacancy text and no numerical minimum age is stated there; the public listing continues to avoid inventing either. This remains a vacancy-specific lead, not a general TELUS earning guarantee.
- Official sources checked: https://jobs.telusdigital.com/jobs/18134703-media-search-analyst-english-ireland and https://jobs.telusdigital.com/search/jobs/in/country/ireland?cfm5=AI+Community&ns_category=ai-community%3Fintcmp%3Dtelus-digital-site.
- Stage 1 remains at 92%; this confirms current listing status but does not close the outstanding country/payment/age/fee coverage across all 25 records.


### 19 December 2026 — GoTranscript recruitment and payout recheck
- [x] Reopened the official GoTranscript transcription-jobs page. Its default/current rendering says it is not accepting new transcribers and invites applicants to join a waitlist. Indexed variants of the same official URL contain promotional language about hiring across 140+ languages, but the waitlist notice is also present; this is a source-consistency warning, not proof applications are open.
- [x] Official page confirms weekly payment for approved work and explains that an audio minute is recording duration, not working time. The FAQ says pay varies by language, file duration, difficulty, turnaround and quality; payout methods depend on region and should be checked in the approved contributor account. Some page variants promote PayPal/Payoneer, but no universal country-level availability is asserted.
- [x] The reviewed recruitment page does not state a numerical applicant age. The 19+ years company-history claim is not treated as an age requirement.
- Official sources checked: https://gotranscript.com/transcription-jobs and https://gotranscript.com/transcription-guidelines.
- Public listing remains conservative: waitlist status, weekly payment for approved work, regional payout check and audio-minute caveat. Stage 1 remains at 92%; this recheck does not close the all-listings audit gate.


### 19 December 2026 — Fiverr payout and clearance recheck
- [x] Reopened Fiverr's official Earnings page, payout Help Center, Payoneer setup instructions and October 2026 Payment Terms. Confirmed sellers receive 80% of completed order value and standard orders normally clear after 14 days; eligible seller programmes may have shorter periods.
- [x] Corrected bank-transfer fee detail: Payoneer instructions list US$3 for local-currency bank transfer and US$1 for USD wire, both with a US$20 minimum. Payoneer account withdrawal has a US$10 minimum and US$3 fee; PayPal has a US$1 minimum and no Fiverr withdrawal fee. PayPal/Payoneer provider or currency-conversion charges may still apply. The generic payout page and detailed Payoneer instructions differ in how the bank fee is summarised, so the public listing now distinguishes transfer types rather than quoting one universal fee.
- [x] Updated the public Fiverr card and audit register. Revenue Card remains explicitly excluded for new users; country availability remains an account-level check. No claim is made that sales or client orders are guaranteed.
- Official sources checked: https://help.fiverr.com/hc/en-us/articles/360010530058-Withdrawing-your-earnings-managing-payout-methods ; https://help.fiverr.com/hc/en-us/articles/14257019400465-Setting-up-Payoneer-as-a-payout-method ; https://help.fiverr.com/hc/en-us/articles/9234443621137-Your-earnings-page ; https://www.fiverr.com/legal-portal/legal-terms/payment-terms-of-service.
- Stage 1 remains at 92%; this closes a payout-detail correction for one provider but not the all-25-listings audit gate.


### 19 December 2026 — Upwork fees and country payout recheck
- [x] Reopened official Upwork eligibility, freelancer fee, get-paid, Direct to Local Bank and Direct to Wallet Help Center pages. Confirmed freelancer service fee is variable from 0% to 15% per contract and is disclosed before a proposal or offer is accepted; it is not a universal 10% fee.
- [x] Confirmed Ireland (EUR) and Nigeria (NGN) appear in the Direct to Local Bank country list. Upwork charges US$0.99 per withdrawal; incoming bank fees may apply; normal arrival is within four business days. The general minimum is US$5 or higher depending on location; Nigeria's published withdrawal cap is US$3,000. Do not treat the general minimum as a confirmed country-specific minimum.
- [x] Confirmed Nigeria is listed for Direct to Wallet, with SmartCash/Airtel and MTN Mobile Money options. Upwork explicitly cautions that profile country, account eligibility, rollout and wallet-provider requirements affect availability; fees and limits are shown in the withdrawal flow. No universal wallet availability claim is made.
- [x] Confirmed standard availability timing: hourly earnings normally become available ten days after the weekly billing period; fixed-price/Project Catalog funds clear five days after client approval. Withdrawal methods require tax information and verified-name matching; a newly added method activates after three calendar days.
- [x] Updated the public Upwork card and audit record. Programme remains Stage 1 at 92%; this closes one provider's fee/payment review but not the full 25-listing audit gate.
- Official sources checked: https://support.upwork.com/hc/en-us/articles/211067778-Who-s-eligible-to-join-and-use-Upwork ; https://support.upwork.com/hc/en-us/articles/211062538-Learn-about-the-Freelancer-Service-Fee ; https://support.upwork.com/hc/en-us/articles/211060918-How-to-get-paid-on-Upwork ; https://support.upwork.com/hc/en-us/articles/211060578-What-are-the-fees-limits-and-timing-of-Direct-to-Local-Bank-payments ; https://support.upwork.com/hc/en-us/articles/115001615787-What-are-the-fees-and-timing-of-Direct-to-Wallet-payments.


### 19 December 2026 — Superprof Ireland tutor economics recheck
- [x] Reopened official Ireland tutor page, Ireland terms, tutor payment help, cancellation policy, Premium subscription management and lesson-pack payment guidance. Confirmed tutor ads are free; tutor chooses advertised rates. The €20–€80/hour range on the marketing page is not typical earnings or a booking guarantee.
- [x] Confirmed online lesson payment applies a 10% commission without Premium. Ireland Premium is advertised at €99/year and waives commission; subscription auto-renewal can be cancelled from the tutor dashboard. Tutors can instead agree payment directly with students off-platform.
- [x] Tutor payment help states PayPal balance is transferred within three working days when the balance reaches US$30. Ireland terms list PayPal and valid Irish bank accounts as the supported Superprof.ie platform payment routes, but the reviewed tutor payment help only specifies PayPal threshold/timing; no bank minimum or timing is asserted.
- [x] Clarified student-side costs separately: Ireland terms state Student Pass is €49 per 30 days, automatically renewed unless cancelled. It is not a tutor listing fee. Terms say the Student Pass is not refundable after a tutor accepts the initial request and contact details are transmitted. Cancellation policy allows tutor to set compensation at 0%, 50% or 100% for late cancellations; students cancelling more than 24 hours before a lesson receive full refund.
- [x] Updated the public listing and audit record to distinguish free tutor listing, optional tutor Premium, online-payment commission, payout caveat and student-side subscription. Stage 1 remains at 92%; this does not close the all-25-record audit gate.
- Official sources checked: https://www.superprof.ie/tutor/ ; https://www.superprof.ie/gtu.html ; https://www.superprof.ie/help/tutors/tutor-payment/how-can-i-be-paid/68/ ; https://www.superprof.ie/help/tutors/manage-my-lessons/cancellation-policy/63/ ; https://www.superprof.ie/help/tutors/premium-subscription/manage-my-subscriptions/74/ .


### 19 December 2026 — RED C Live Ireland panel terms recheck
- [x] Reopened official RED C Live FAQ, panel-member terms and privacy notice. Eligibility is permanent residents of the Republic of Ireland aged 16+; employees, affiliated persons and their family members are excluded. Registration and participation are free; one personal account is allowed. RED C may request identity/address evidence.
- [x] FAQ says typical reward is €1 per five minutes, conditional on accurate, full completion within an acceptable time. Terms allow points to be withheld for incomplete, dishonest, low-quality, duplicate or suspicious activity and identity/device checks.
- [x] Confirmed 50 points = €50; points have no cash value before threshold. Points are credited only after study closure (1 day to 3 months). If threshold is reached in a month, payout is actioned at month-end and paid within two weeks. The three payment routes are bank transfer, Revolut and digital card; member must choose one route at a time.
- [x] Updated public card and audit register to distinguish completion, study closure, reward credit and payment timing. Survey invitations remain non-guaranteed and may close when quotas fill. No unsupported frequency or monthly earning estimate added.
- Official sources checked: https://www.redclive.ie/faq/ ; https://www.redclive.ie/panel-member-terms-conditions ; https://www.redclive.ie/privacy-policy/.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — iReach Conversations Ireland rewards recheck
- [x] Reopened the Ireland-specific official homepage. It says residents of Ireland aged 16+ may join free; points can be redeemed for digital vouchers from €15, or PayPal/Revolut from €20. It says cash-equivalent points are normally added within a couple of days after survey/research completion. Activities include surveys, polls, online conversations, discussion forums, video groups and product testing; project rewards vary.
- [x] Identified and documented a material source conflict: the separate legacy generic FAQ at ireach.panel-insights.com describes a US-centric survey inventory, a US$10 PayPal/gift-card threshold, and different redemption mechanics. These statements conflict with the current Ireland homepage's €15 voucher and €20 PayPal/Revolut thresholds. The Ireland public card uses the Ireland homepage and explicitly excludes the legacy FAQ from local payout claims.
- [x] General terms on ireachconversations.com/TermofMembership say points are personal/non-transferable and redeemable for 12 months after account becomes inactive, after which unredeemed incentives may be revoked. As terms are generic and inactivity wording is not explained on the Ireland homepage, recorded as a caution rather than a precise inactivity countdown guarantee.
- [x] Updated public listing and audit register. No fixed hourly earnings, survey frequency or guaranteed invitation volume added.
- Official sources checked: https://www.ireachconversations.com/ ; https://ireachconversations.com/TermofMembership ; https://ireach.panel-insights.com/faqs.
- Stage 1 remains at 92%; this review does not close the all-25-record audit gate.


### 19 December 2026 — Acumen Panel Ireland rewards and account-closure recheck
- [x] Reopened official Rewards, Terms and Privacy pages. Terms confirm Republic of Ireland residency and age 16+; one personal account per person. Rewards page gives the main-survey examples: 100 Sharepoints = €1 AllGifts value for an estimated five-minute survey; 1,000 points (€10) minimum redemption. AllGifts vouchers can be used across the AllGifts catalogue; Acumen's Tesco page says redemption carries no Acumen fee and describes Tesco eGift cards.
- [x] Added reward-choice nuance: the Rewards page describes Allgo Digital+/physical Mastercard and Perx prepaid Mastercard gifts for selected online focus groups, product tests and online community projects. These are project-specific, not a universal cash payout route.
- [x] Documented reward wording conflict: Rewards page says 10 points may be given when a member does not qualify; Terms allow reduced or no points depending on survey stage/profile. Public copy avoids promising non-qualification points.
- [x] Critical account-closure distinction: Terms allow termination after more than six months without panel activity or survey-link response, with notice and 30 days to redeem or reactivate. Privacy policy separately says a voluntary unsubscribe deletes the account within two working days and forfeits unredeemed points. Public card now tells users to redeem before voluntarily unsubscribing.
- [x] Confirmed no minimum or maximum number of surveys per year is guaranteed; rewards can be held pending quality/fraud checks. Privacy notice describes demographic/profile and device/website data collection; explicit consent is required for sensitive-category research.
- [x] Updated public listing and audit register. No cash wage, guaranteed volume or guaranteed hourly income claim added.
- Official sources checked: https://www.acumenpanel.ie/Rewards ; https://www.acumenpanel.ie/Terms ; https://www.acumenpanel.ie/Privacy ; https://www.acumenpanel.ie/Rewards/Tesco-Giftcard.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Irish Opinions Ireland rewards, inactivity and privacy recheck
- [x] Official terms confirm residents of Ireland aged 16+ and one account per person. The panel describes online/mobile surveys, product tests and focus groups; public pages also promote diary studies and advertising feedback.
- [x] Homepage currently advertises up to €7 per survey. Terms explicitly say points/rewards are not compensation for time and are not calculated or pro-rated by time spent. Keep €7 labelled as an advertised maximum, not typical earnings or hourly pay.
- [x] Terms say points expire one year after posting unless forfeited/cancelled earlier. Standard redemption threshold is the equivalent of US$50 unless a lower option is available. The live Irish catalogue's exact minimum and conversion are not exposed in public page HTML; a third-party €10 claim is not sufficient evidence. Listing retains standard threshold caveat and says check live catalogue after login.
- [x] Terms define Active as completing a survey or updating profile at least once every six months. Following deactivation or termination other than for breach, rewards can be redeemed for 30 days subject to applicable threshold; breach termination immediately forfeits unredeemed rewards.
- [x] Veriff may be used before redemption; official explainer describes government-issued ID and face photo/selfie steps. This is a material privacy friction worth disclosing.
- [x] Privacy policy version effective 6 May 2026 lists registration data (name, address, email, phone, DOB, occupation, education, gender), survey and reward data, possible sensitive-category data with explicit consent where required, location data, cookies/device identifiers, and uses/sharing for research, audience modelling and targeted advertising.
- [x] Updated public card, audit register and progress ledger. No cash payout, typical earnings, €10 redemption threshold or guaranteed survey frequency asserted.
- Official sources checked: https://www.irishopinions.com/ ; https://www.irishopinions.com/terms ; https://www.irishopinions.com/privacy ; https://www.irishopinions.com/auth/veriff-info ; https://www.irishopinions.com/auth/explore.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Prolific Ireland eligibility, study pay and cashout recheck
- [x] Official participant eligibility page confirms Ireland is supported; eligibility follows current country of residence, not nationality. Participants must be over 18 and have a verified account. Most new registrations enter a demographic/expertise waitlist, which is not first-come-first-served; invites can take hours, months or longer and cannot be predicted.
- [x] Verification after invitation includes phone number, current address/country, government-issued ID and selfie video through Onfido. Verification must be completed while physically in the declared country; a valid EU-issued ID may be used by EU citizens living in another EU country.
- [x] Researchers must pay at least £6/$8 per hour; Prolific recommends £9/$12 or more. Study currencies are GBP or USD (not EUR). This is a minimum rate for individual studies, not a promise of study volume or hourly employment.
- [x] Researchers usually approve submissions within days; automatic approval occurs after 22 days if not reviewed. Only approved balances are cashout eligible.
- [x] Cashout is PayPal-only through Hyperwallet; combined approved GBP/USD balance must reach £6/$6. Funds usually arrive in PayPal within 24 hours. In general cashout is once per 24h, but 72h cooldown applies for fewer than four previous cashouts or after PayPal details change. Prolific charges no cashout fee; PayPal currency conversion may cost money. PayPal name and country rules must match; PayPal must accept GBP and USD.
- [x] Prolific rules prohibit gift cards/vouchers or external-platform payment for study rewards; rewards must be monetary and paid via Prolific.
- [x] Updated public card and audit register with waitlist, verification, GBP/USD, study rate, approval delay and cashout details. No guaranteed earnings or invitation timing asserted.
- Official sources checked: https://participant-help.prolific.com/en/articles/445007-who-can-participate-in-studies-on-prolific ; https://participant-help.prolific.com/en/articles/445008-what-is-the-sign-up-waitlist ; https://participant-help.prolific.com/en/articles/445011-how-do-i-verify-your-account ; https://participant-help.prolific.com/en/articles/445043-underpaying-studies ; https://participant-help.prolific.com/en/articles/445059-when-will-i-be-paid-for-a-study ; https://participant-help.prolific.com/en/articles/445062-how-do-i-cash-out-on-prolific ; https://participant-help.prolific.com/en/articles/445057-how-do-currencies-work-on-prolific ; https://participant-help.prolific.com/en/articles/445061-can-researchers-offer-gift-cards-or-vouchers-as-payment.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — UserTesting Ireland eligibility, device and payment recheck
- [x] Reopened official country matrix updated 15 Dec 2026. Ireland appears in both New experience and Classic test country lists. Nigeria appears in the explicit countries-not-tested list. The New and Classic country sets are not identical; smaller country pools may fill more slowly.
- [x] Applicant FAQ confirms applicants must be at least 18, fluent in English, French or German, complete an unpaid practice test, and be approved before paid test access. Applicants need their own verified PayPal account.
- [x] Device and microphone requirements: Windows 10+ or macOS 12+ desktop, latest two iOS versions or Android 10+ mobile; microphone needed for practice and most tests. Official applicant FAQ explicitly says Chromebooks are not supported.
- [x] Compensation FAQ says reward varies by test type, duration and customer demand and is shown in the feed before acceptance. Practice test is unpaid. Customers may cancel payment for incomplete tests or false screener answers.
- [x] Official payment FAQ confirms USD-only payments, automatic transfer to verified PayPal 14 days after each completed test, and no minimum payout threshold. UserTesting does not withhold taxes; contributors must report according to local rules.
- [x] Updated public card and audit register. No fixed pay rate or guaranteed number of tests claimed.
- Official sources checked: https://help.usertesting.com/hc/en-us/articles/11880389286429-Which-countries-can-I-test-in ; https://support.usertesting.com/hc/en-us/articles/4405063917075-Applicant-FAQ ; https://participant-support.usertesting.com/hc/en-us/articles/38814220821523-FAQ-Payments ; https://help.usertesting.com/hc/en-us/articles/11880240002845-Participant-compensation ; https://support.usertesting.com/hc/en-us/articles/4405136672403-Contributor-Code-of-Conduct ; https://support.usertesting.com/hc/en-us/articles/4405062399507-Do-I-need-a-microphone.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Triaba Ireland and Nigeria rewards and account terms recheck
- [x] Reopened both official local terms pages. Both were last revised 11 May 2021 and set eligibility at age 15+ for residents of a country with a Triaba panel; membership is one individual with one unique email address. Free membership; participation is optional.
- [x] Ireland payment page: approximately €0.20–€4+ per completed survey. Current payment page lists PayPal €10 minimum with 5% fee, Bitcoin €10, Visa €10 and retailer/charity vouchers with method-specific thresholds (some listed from €1). PayPal/voucher delivery normally 1–5 business days. Ireland FAQ also describes a generic Tremendous PayPal threshold of €12.50, conflicting with the current payment page's €10. Public card now tells users to verify live Rewards screen before redeeming.
- [x] Nigeria payment page: approximately US$0.13–US$3.25+ per completed survey; mobile network rewards from US$5 and retailer rewards from NGN500; 1–5 business days. Nigeria homepage separately advertises a US$10 minimum, conflicting with method-specific Payment page. No universal Nigeria minimum asserted; users must check the live Rewards catalogue.
- [x] Invitation volume: Ireland and Nigeria FAQs describe 1–20 invitations/month as a normal range depending on profile/client demand, but the terms explicitly disclaim any minimum number and say some members may receive none. Public card does not promise frequency.
- [x] Quality and account rules: speeding, inaccurate/inconsistent responses or failed quality checks may cause loss of incentive or membership. Terms say points can become inactive after an unspecified period and can be reactivated by contacting support. Inactivity termination may allow 90 days to redeem eligible rewards above threshold; voluntary unregistering permanently deletes accumulated points.
- [x] Updated public card and audit register with separate country options, fee/threshold conflicts, 2021 terms date, no-guarantee caveat and points-loss risks.
- Official sources checked: https://www.triaba.com/ie/Payment ; https://www.triaba.com/ie/FAQ ; https://www.triaba.com/ie/Terms-and-Conditions ; https://www.triaba.com/ng/Payment ; https://www.triaba.com/ng/FAQ ; https://www.triaba.com/ng/Terms-and-Conditions.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Prime Opinion Ireland and Nigeria rewards recheck
- [x] Reopened official country pages, minimum cashout article, age rule, rewards catalogue, screen-out guidance and offer verification guidance. Ireland and Nigeria are listed as supported markets; membership is 18+.
- [x] Confirmed 1,000 points = US$1 and first claim requires 5,000 points (US$5 equivalent); after the first claim each reward has its own minimum. Country determines local currency. Ireland page advertises cashout from €4 and lists PayPal, PayPal International, Revolut, gift cards, prepaid Visa and donations. Nigeria page advertises cashout from US$5 and currently displays a smaller catalogue. Because local EUR presentation and global US$5-equivalent wording differ, logged-in Rewards screen is authoritative for exact local threshold and account-specific options.
- [x] Prime Opinion says withdrawals are instant, but arrival depends on payout method; some require email confirmation or fraud review. Partner verification for games/offers may take up to seven business days before points are credited.
- [x] Screen-outs may receive partial points, but amount varies and some receive no reward. Surveys, games and offers share one points balance; availability depends on profile, device and country.
- [x] Local landing pages advertise up to €5 per survey in Ireland and US$5 in Nigeria, plus recent activity/average user earning claims. Treated as marketing snapshots, not typical earnings, guaranteed daily income or guaranteed survey availability.
- [x] Updated public card and audit register with local reward catalogues, points conversion, first-claim rule, local-currency caution, partner delays and non-guaranteed availability.
- Official sources checked: https://www.primeopinion.com/en-ie/ ; https://www.primeopinion.com/en-ng/ ; https://www.primeopinion.com/blog/help/minimum-cash-out/ ; https://www.primeopinion.com/blog/help/minimum-age/ ; https://www.primeopinion.com/rewards/ ; https://www.primeopinion.com/blog/help/survey-screenout-payouts/ ; https://www.primeopinion.com/earn/offers/.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Freecash age, first withdrawal, fees and privacy recheck
- [x] Reopened current Terms, EU privacy notice and official support pages. Terms permit platform access from age 16 subject to legal capacity; one account per person and one per household. Surveys are restricted to age 18+; 16–17-year-olds may only access eligible games/offers.
- [x] Official PayPal country list includes Ireland and Nigeria. Other withdrawal methods and offer/survey inventory remain region/account-dependent.
- [x] Current first-withdrawal guidance: default first cashout threshold US$25, but amount may differ by region and the Cashout page displays exact amount. After first cashout, PayPal generally offers $5+ amounts. Conflicting older/help pages show differing regional thresholds; do not publish one universal amount for Ireland/Nigeria without account-level evidence.
- [x] Fees: PayPal, Venmo, Visa and bank cashouts carry 5%; PayPal $5/$10/$20 amounts also incur $1 fixed fee. Gift cards have no fee. Exact amount and fee shown before confirmation.
- [x] Most PayPal withdrawals now use Tremendous: Freecash sends a claim link to email, then participant enters PayPal details in Tremendous. First withdrawal requires email verification and government ID/face verification; official docs say verification may involve identity document and selfie/liveness check.
- [x] Privacy: EU notice says survey profiling can include special-category questions (health, racial/ethnic origin, religion, political opinions, sex life/orientation) and explicit consent is required. Survey provider on an external platform may process responses as an independent controller. Added as a meaningful privacy consideration, not a blanket claim that all surveys ask sensitive questions.
- [x] Updated public card and audit register. No fixed earnings, survey frequency or universal first cashout amount asserted.
- Official sources checked: https://freecash.com/en/policies/terms ; https://freecash.com/en/policies/privacy-eu ; https://freecash.com/academy/en/support/withdrawal/cash/which-countries-can-i-cashout-to-paypal-from-freecash ; https://freecash.com/academy/en/support/withdrawal/cash/how-withdraw-to-paypal ; https://freecash.com/academy/en/support/withdrawal/issues/withdrawal-limits ; https://freecash.com/academy/en/support/withdrawal/issues/first-cashout-requirements ; https://freecash.com/academy/en/support/surveys/qualification/why-no-surveys-available-what-to-do.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Clickworker registration, payable-balance and payout audit
- [x] Rechecked official rest-of-world terms: minimum age 18+. Registration may be paused for countries with sufficient worker supply or little/no client work; do not choose a false country. No live evidence was found that proves Ireland or Nigeria registration is open at this moment.
- [x] Country and account-specific payout availability is decisive. Published methods include PayPal, Payoneer, SEPA (EU), ACH (US), direct bank transfer for a few non-EU countries, and additional AirTM/eWallet options depending on region/account. Users should confirm an available method in Payment details before doing work.
- [x] Recorded published minimums: PayPal €10; SEPA €10; Payoneer €/$20; non-EU bank transfer €20; ACH $10; AirTM/eWallet commonly €/$10. Fee guide lists PayPal 2%, SEPA €0.18, AirTM 1%, no Clickworker eWallet fee (provider charges may apply), and Payoneer examples of €2.50 for local-currency transfers or €12 for euro-account transfers with a €50 minimum. These are published examples; exact method and fee should be confirmed in the live account.
- [x] Clarified weekly bill run versus actual arrival: bill runs start Wednesday and invoices may appear Wednesday-Friday; PayPal normally arrives by Saturday morning CET, while other routes may take 5-7 business days after the bill run (SEPA article separately says 3-5 business days).
- [x] Added payable-balance distinction: ordinary completed work can take 7-30 days to become payable; UHRS earnings take 39 days for quality review. Reaching the cashout threshold alone does not guarantee inclusion unless payment and tax details are complete and no hold applies.
- [x] EU residents must provide a TIN. Rates are shown before accepting individual tasks, but work volume and monthly income vary and are not guaranteed.
- [x] Updated public Clickworker card and catalogue audit register with registration, payment, fee, tax and clearance caveats.
- Official sources checked: https://workplace.clickworker.com/en/agreements/10123 ; https://support-workplace.clickworker.com/support/solutions/articles/80000671469 ; https://support-workplace.clickworker.com/support/solutions/articles/80000671577 ; https://support-workplace.clickworker.com/support/solutions/articles/80000672350 ; https://support-workplace.clickworker.com/support/solutions/articles/80000672346 ; https://support-workplace.clickworker.com/support/solutions/articles/80000672348 ; https://support-workplace.clickworker.com/support/solutions/articles/80001182080 ; https://support-workplace.clickworker.com/support/solutions/articles/80000672354 ; https://support-workplace.clickworker.com/support/solutions/articles/80000736543 ; https://support-workplace.clickworker.com/support/solutions/articles/80000969080.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — ySense age, country access and cashout audit
- [x] Rechecked current official age help and Terms: help states 13+ in the US and 16+ elsewhere, subject to local variations; Terms require parent/legal-guardian approval for users under 18 (or local age of majority).
- [x] ySense describes itself as a global rewards community, but reviewed official materials do not publish a definitive current country-access list or Ireland/Nigeria cashout matrix. The directory therefore keeps access and payment methods as live account checks, not guaranteed availability.
- [x] Official payout help references PayPal, Payoneer and Skrill; gift-card/reward catalogue varies. All account balances are in USD. Cashout appears only after the account-specific method minimum is reached; official help does not state a universal numeric threshold. Do not copy unsupported minimums from third-party review sites.
- [x] Processing: up to 10 business days; up to 15 for accounts registered within the last 30 days or first cashouts. Official help permits up to two cashouts per day. First Payoneer withdrawal requires linking Prodege as a funding source and can take up to 3 working days after successful linking.
- [x] PayPal setup requires exact matching first/last name and email and a bank-confirmed PayPal account. Reviewed official help does not state a universal ySense payout fee; external provider fees and currency conversion may still apply.
- [x] Added terms risks: identity/eligibility verification, accurate information, one account per person, no location circumvention, user responsibility for tax matters; speeding, false answers or duplicate surveys can forfeit compensation and lead to account closure.
- [x] Updated public ySense card and catalogue audit register. Earnings and survey volume remain variable and unguaranteed.
- Official sources checked: https://help.ysense.com/hc/en-us/articles/360031570711-Are-there-any-age-restrictions-on-my-having-a-ySense-account ; https://help.ysense.com/hc/en-us/articles/360031029812-When-and-how-will-I-get-paid-Cashout ; https://help.ysense.com/hc/en-us/articles/360031054671-Where-is-the-cashout-link ; https://help.ysense.com/hc/en-us/articles/360052038992-How-Do-I-Redeem-for-Paypal ; https://help.ysense.com/hc/en-us/articles/360035093011-How-do-I-Withdraw-ySense-Funds-to-Payoneer ; https://www.ysense.com/terms-of-use ; https://help.ysense.com/hc/en-us/articles/360031060571-In-what-cases-will-I-NOT-receive-compensation-for-doing-surveys.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — AttaPoll Ireland, payout and privacy audit
- [x] Rechecked Ireland-specific help: PayPal and gift cards are named as redemption choices; the live Balance screen shows the exact available options and minimum for each method. The Ireland PayPal article dated 1 November 2022 gives an approximate US$3 local-currency equivalent, but this is dated and is not published as a current universal minimum.
- [x] PayPal withdrawals are usually processed within minutes but may take up to 72 hours; a verified PayPal account is required. Incorrect payment details can result in failed or misdirected transfers.
- [x] Terms last updated 7 August 2025: 13+ baseline, subject to a higher local legal minimum; users under 18 (or local age of majority) must review terms with a parent/guardian and obtain consent. Age, location, phone or identity verification may be requested.
- [x] Rewards are only credited after AttaPoll or the third-party activity owner verifies successful completion. Survey screen-outs and partner non-confirmation can mean no reward despite time spent.
- [x] Six continuous months without a completed earning activity leads to reward forfeiture and account closure. Merely opening/logging into the app does not reset dormancy. One account per person; accurate data required; VPNs, emulators, scripts and identity/location manipulation prohibited. User responsible for taxes.
- [x] Privacy review: collects survey responses, profile information, device and location data; may share data with survey partners, sample suppliers, data brokers and service providers, including transfers outside the EEA. Location permission is optional for general use, but opted-in location-based activities share precise location with the activity owner.
- [x] Updated public AttaPoll card and catalogue audit register. No verified current Nigeria country availability or universal payout fee was found; both remain unconfirmed rather than assumed.
- Official sources checked: https://attapoll.com/en-ie/help/ ; https://attapoll.com/en-ie/how-to-request-a-paypal-payment-with-attapoll/ ; https://attapoll.com/en-gb/terms-and-conditions/ ; https://attapoll.com/en-in/privacy-policy/.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Microworkers worker fee, KYC and task-safety audit
- [x] Rechecked official terms: minimum age 18+. Signup form says country of residence cannot later be changed. FAQ describes membership as international, but task access is campaign-zone/country-targeted.
- [x] Separated two verification stages: account verification (SMS, PayPal Connect, Skrill Connect or Airtm Connect) is required before accessing jobs; withdrawal KYC is triggered after $1 task earnings and requires a government ID, selfie and selfie holding the ID. No withdrawal until KYC passes.
- [x] Verified published payout thresholds: $9 Airtm/PayPal/Skrill/Onto; $10 Transpay; $20 Payoneer. Methods vary by country and must be confirmed in the Worker withdrawal dashboard. Payments are in USD.
- [x] Corrected an important fee point: the official FAQ says a 10% service fee is deducted from worker earnings for every task rated Satisfied. This is separate from employer campaign fees, which are also published on the site. Directory now discloses the worker-side fee clearly.
- [x] Reconciled schedule wording: Guidelines say payment processing Wednesday and Sunday after KYC; FAQ says withdrawal requests can be placed Monday-Friday. These are request window vs processing batch and do not promise a specific arrival time.
- [x] Recorded temporary success rate requirement above 75%, location-targeted task supply, single-account and no VPN/proxy rules, and the risk of false proofs/poor quality.
- [x] Added worker safety warnings from official employer task rules: reject tasks requesting card/bank details, payments, paid signups, risky free trials, fake reviews, ad clicks or sensitive personal information.
- [x] Updated public Microworkers card and catalogue audit register. Ireland/Nigeria-specific method availability remains dashboard-dependent; no country-level payout promise added.
- Official sources checked: https://www.microworkers.com/terms.php ; https://www.microworkers.com/faq.php ; https://www.microworkers.com/faq-guidelines.php ; https://www.microworkers.com/privacy.php ; https://www.microworkers.com/blog/alternative-account-verification-methods-now-available-on-microworkers/.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — OneForma live availability, project requirements and payment audit
- [x] Rechecked live Open Projects board: 30 projects visible; Ireland country filter showed 1 project. The visible Ireland project is App Store and Music Search Evaluator, requiring Apple ID and an iOS device. This is not compatible with Android-only use. Nigeria did not appear in the live country filter at this check; record this as a dated project snapshot, not a claim that Nigerian residents cannot register.
- [x] Confirmed each project has its own country, language, skill, experience and device rules; country filter match is not acceptance. Applicants may need resume, verified phone, identity verification, demographic questionnaire, NDA/PII consent and other project-specific agreements.
- [x] Certification tests can be timed 15–90 minutes, commonly require 75–85%, usually allow about 3 attempts and cannot be paused. A failed required certification can block applications to jobs requiring it.
- [x] Rechecked 18+ contractor terms; some projects may include sensitive/adult content. Terms also place tax and out-of-pocket expenses on the contractor and impose confidentiality obligations.
- [x] Rechecked payments: global methods Payoneer, PayPal or Tipalti subject to account/region; payment method must show Connected before production work; typical minimum $10; payment help says weekly/biweekly project cycles and 2–3 business days after cycle. Tipalti setup says monthly and PayPal annual cap $300. Crucial inconsistency: terms separately say payment details by the 25th are paid around the 10th next month. Listing now directs users to project SOW and current payment portal rather than promising one universal payday.
- [x] Privacy policy last updated 31 August 2026: government ID may be processed via Persona for identity verification; EU data transfers to US under stated safeguards; EU data rights are documented.
- [x] Updated public OneForma card and catalogue audit register. No permanent Nigeria exclusion or universal Ireland payout method claimed.
- Official sources checked: https://www.oneforma.com/terms-and-conditions/ ; https://www.oneforma.com/projects/ ; https://www.oneforma.com/help-center/general-inquiries/i-want-to-understand-job-availability-and-location-restrictions/ ; https://www.oneforma.com/help-center/general-inquiries/how-to-apply-to-projects-in-your-dashboard/ ; https://www.oneforma.com/help-center/general-inquiries/how-to-complete-certifications/ ; https://www.oneforma.com/help-center/general-inquiries/how-payments-work-on-oneforma/ ; https://www.oneforma.com/help-center/payment-issues-and-finance/how-to-set-up-tipalti-payment-on-oneforma/ ; https://www.oneforma.com/privacy-policy/.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Outlier Ireland vacancy, country rules, payments and privacy audit
- [x] Rechecked Flexible Working Guidelines effective 15 July 2026: Ireland is on the permitted work list; Nigeria is not. Customer projects may add country restrictions. VPN use to mask presence in a restricted country is prohibited.
- [x] Current opportunity snapshot showed AI Content Moderator (Tier 1) with Ireland among the remote locations and PayPal/AirTM payment display. This is a dated vacancy, not a guarantee of acceptance or continuing task supply.
- [x] Terms effective 11 May 2026 and privacy policy require users 18+ or local age of majority, whichever is higher. One account only, accurate residence details, payment account in contributor's own name; identity proof may be required.
- [x] FAQ last updated 17 November 2026: general onboarding typically 30–90 minutes; skill screenings and project-specific assessments follow. Application asks for valid government ID, active mobile phone from country of residence, current resume and LinkedIn profile. Degree requirements vary by project; selection is competitive. Outlier does not sponsor visas; visa must permit work.
- [x] Official payment FAQ: weekly Tuesday processing for work completed previous Tuesday through Monday midnight UTC, using PayPal, AirTM or ACH. Payment may be hourly or per task; rates are disclosed before each project. No official universal payout minimum or fee found. Terms allow payment delay/suspension during compliance investigations and non-payment/deactivation for violations.
- [x] Contractor terms: contributor responsible for own equipment, internet, unreimbursed expenses, applicable self-employment/tax registration and tax filings. Payment accounts must be in contributor's own name; FX movement and timing risk are not assumed by Outlier.
- [x] Privacy policy effective 13 March 2026: registration, demographic, activity, device/IP, financial and identity data collected; Persona may process government ID, selfies and video/audio that may be sensitive/biometric; verification data retained up to two years after last interaction. EEA transfers use safeguards including SCCs/Data Privacy Framework; EEA rights include access, correction, deletion, restriction, portability and complaint to authority.
- [x] Updated public Outlier card and catalogue audit register. Ireland is confirmed as a permitted country, but project access is still selective; Nigeria is not on the current permitted list.
- Official sources checked: https://outlier.ai/legal/flexible-working-guidelines ; https://outlier.ai/faq ; https://outlier.ai/legal/terms-of-use ; https://outlier.ai/legal/privacy-policy ; https://app.outlier.ai/opportunities/4477728005.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — TELUS Digital AI Ireland vacancy, assessment and privacy audit
- [x] Rechecked current TELUS AI Community careers filter: one Ireland role listed, Media Search Analyst - English (Ireland), ReqEG-775, remote and part-time.
- [x] Full role requirements recorded: full professional English; at least one year resident in Ireland; familiarity with current and historical Irish business, media, sport, news and culture; Apple ID-associated email and Apple-product familiarity; daily secure broadband, computer and relevant software. High school qualification preferred but not required; no prior professional experience required.
- [x] Corrected a device nuance: the Ireland vacancy does not explicitly require owning an iPhone/iPad. It asks for an Apple ID-associated email and Apple product experience/know-how. Do not incorrectly label it as iOS-device mandatory.
- [x] Qualification is an open-book exam within a specified timeframe, followed by ID verification; ongoing quality checks apply. Role is part-time, but guaranteed hours are not stated.
- [x] No numerical minimum age, Ireland compensation rate, payment frequency, minimum payout or fee appears in the reviewed vacancy. Related postings in other countries describe task-based independent-contractor compensation, but their rates and conditions are not transferred to Ireland. User must confirm written project/contract offer before accepting.
- [x] No current Nigeria vacancy/availability conclusion established; left unconfirmed rather than inferred from the Ireland listing.
- [x] Privacy notice updated 15 June 2026: may collect government ID, address, contact, IP, tax/bank data, education/work history, performance records and technical skills; IP geolocation used for opportunity matching. Optional demographic profile fields include sensitive categories; project-specific studies may request image, audio/video, handwriting and special-category/biometric/genetic/health data with explicit consent. AI-assisted skills assessments may record, transcribe and analyze audio/video responses.
- [x] Updated public TELUS Digital AI card and catalogue audit register. No invented age, earnings, guaranteed hours or payment timetable added.
- Official sources checked: https://jobs.telusdigital.com/jobs/18134703-media-search-analyst-english-ireland ; https://jobs.telusdigital.com/search/jobs/in/country/ireland?cfm5=AI+Community ; https://www.telusdigital.com/privacy-policy/contributors.
- Stage 1 remains at 92%; this recheck does not close the all-25-record audit gate.


### 19 December 2026 — Respondent country access, screening, payments and privacy audit
- [x] Confirmed 18+ and legal capacity, one personal non-transferable account, truthful profile and internet-capable device.
- [x] Verification: personal email + SMS phone for general-population studies; unique business-domain work email, reverified every 90 days, additionally required for B2B professional studies.
- [x] Screeners are unpaid; researchers select participants and invitations are not guaranteed.
- [x] Ireland is among 21 primary target countries. Nigeria is not on the primary list, but official Worldwide recruiting is supported; Nigerian eligibility is project-dependent, not categorically excluded.
- [x] USD incentives via Tremendous after researcher confirmation, typically 7–10 business days; country-dependent redemption; no standard wallet/withdrawal or universal cashout minimum. Help says 5%/US$1 minimum; terms allow up to 5% or US$1 whichever is greater, may waive it and require fee/net disclosure before acceptance.
- [x] Participant handles local tax reporting. Terms permit forfeiture for inaccurate/duplicate responses, unsatisfactory completion, violations or participant-controlled undeliverable incentives after six months.
- [x] AI Moderator audio/video is recorded/transcribed and processed by third-party AI services; pre-recording consent is requested and may be declined.
- [x] Privacy version discrepancy flagged: indexed result showed 8 Dec 2026 revision; opened page rendered 4 Oct 2023. Older visible version outlines profile/contact/financial/device/IP/cookie data, optional sensitive demographics with consent, researcher/service-provider sharing, EU rights, EEA safeguards and up to three-year retention.
- [x] Updated public card, catalogue audit row and progress ledger. Marketing invitation/incentive headline claims not treated as guaranteed earnings.
- Official sources: https://www.respondent.io/participant-terms-conditions ; https://help.respondent.io/en/articles/12552519-participant-incentive-payments-getting-paid-on-respondent-timelines-currencies-how-to-redeem ; https://help.respondent.io/en/articles/5471299-what-countries-can-i-recruit-in-on-respondent ; https://help.respondent.io/en/articles/12091943-phone-number-and-email-verification-for-participant-accounts ; https://www.respondent.io/privacy-policy.
- Stage 1 remains 92%; this does not close the all-25-record audit gate.


### 19 December 2026 — PlaytestCloud global access, devices, rewards and privacy audit
- [x] Confirmed worldwide panel signup. Outside USA/UK/Canada fewer invitations expected; location/demographic targeting means invite frequency is unpredictable. Not a full-time job.
- [x] Current reward FAQ (updated 27 Oct 2026): typical US$5–$9 for a 15-minute playtest plus survey; exact one-time reward in invitation; unpaid onboarding; no payout threshold; Tremendous reward normally within up to 3 days after a well-completed test.
- [x] Country-dependent Tremendous choices include PayPal, virtual Visa, gift cards and donations. PlaytestCloud PayPal fee FAQ states 6%; gift cards/virtual Visa fee-free. Do not guarantee an option for Ireland/Nigeria without checking the current Tremendous catalogue.
- [x] Device matrix: Android 10+ with exclusions (Amazon Fire, Android Go, Samsung Galaxy A15, Motorola G); iOS 16+ supported devices; Windows PC only for PC tests, not ChromeOS/Chromebook, macOS or Linux. Onboarding is unpaid and requires iOS/Android/Windows PC, spoken English and commentary. Quiet room, headphones, Wi-Fi and recording permissions required.
- [x] Current FAQ does not clearly publish a universal adult minimum age. Child tests ages 3–15 use parent/guardian account only; child cannot create own account; guardian verifies consent/identity and supervises; one child per test.
- [x] Privacy: whole-screen and microphone recording; some tests front-camera recording; notifications can appear. Developers may receive recording and limited profile information (first name, age, country, gaming profile). Privacy policy updated 3 May 2026 describes profile/contact/demographic/child, device/IP/browser, payment, playtest, survey and recording data; service-provider/studio sharing; third-party game apps may collect separate data.
- [x] Terms conflict recorded: current FAQ updated 27 Oct 2026 says Tremendous and up to 3 days; public tester terms last updated 21 July 2017 say PayPal within 7 days and independent contractor/tax responsibility. Treat terms as stale and verify current signup agreement and invitation-specific terms; do not state a single guaranteed timing.
- [x] Updated PlaytestCloud public card, catalogue audit row and progress ledger.
- Official sources: https://players.playtestcloud.com/article/138-can-i-become-a-playtester-if-im-not-from-the-usa-uk-or-canada ; https://players.playtestcloud.com/article/118-rewards-a-summary ; https://players.playtestcloud.com/article/211-what-reward-options-are-there ; https://players.playtestcloud.com/article/320-paypal-fee ; https://players.playtestcloud.com/article/105-what-devices ; https://players.playtestcloud.com/article/373-what-is-the-playtester-onboarding ; https://players.playtestcloud.com/article/408-how-to-add-your-kids-to-your-profile ; https://players.playtestcloud.com/article/409-important-verifying-your-profile-for-kids-playtests ; https://www.iubenda.com/privacy-policy/112307 ; https://www.playtestcloud.com/player-terms-of-service.
- Stage 1 remains 92%; this audit does not close the all-25-record audit gate.


### 19 December 2026 — uTest age, country projects, payments, quality and privacy audit
- [x] Confirmed minimum age 18 and no membership fee. uTest states projects are optional and there is no guaranteed minimum number of cycles; selection depends on country, devices/OS, language, demographics and project requirements.
- [x] Current project-board snapshots: Nigeria named in an African card-payment test project (start date Dec 22; US$15 per transaction test case before GeoPayments fee; split-call from US$30/30 min; active locally issued Visa/Mastercard/Amex required; only selected applicants contacted). Ireland named in a separate crypto-testing project (start Dec 29). Treat as time-specific project listings, not standing country guarantees.
- [x] Safety note for card-payment projects: never disclose PIN, CVV, OTP, password or authorize unexplained transactions; only follow a clear official cycle workflow and verify any fee/transaction before participating.
- [x] Wise direct bank transfer country list includes Ireland, not Nigeria. Wise minimum US$2 accrued; local currency only, no USD. Payoneer also requires US$2 accrued per pay period. PayPal/Payoneer availability varies by country/account. No universal PayPal minimum or uTest-wide fee schedule confirmed.
- [x] Confirmed twice-monthly payment on 15th and month-end, next business day if weekend/US holiday. Up to 24h to process.
- [x] Work includes approved issues/bugs, test cases, usability surveys, reviews, referrals and other tasks. Customer determines issue value; rates vary by project complexity and tester tier; no universal hourly rate or guaranteed volume.
- [x] Reports may take up to 15 days after cycle lock for review. Invalid reports rejected; dispute path exists and an unsuccessful dispute can carry a rating penalty. Free Academy practice pass requires one approved issue and one approved test case; paid invitations can arrive before Academy completion; declining an invitation does not hurt rating.
- [x] Terms require accurate profile and device/location/payment information, one account/payment account only, confidentiality and cycle-specific NDA. No VPN/location misrepresentation.
- [x] Privacy caveat: accessible Applause privacy policy Version 3 dated 14 Feb 2023 is generic website/contact/application notice and does not establish a complete tester-specific data inventory. Google Play developer disclosure for uTest app lists location, personal information and six other data types, encryption in transit and deletion request option. Project-specific recordings, customer data and NDA requirements vary; read each cycle notice and consent.
- [x] Phishing notice confirms no membership fee and no payment required to receive projects.
- [x] Updated public uTest card, audit register and progress ledger.
- Official sources: https://support.utest.com/csp?id=kb_article_view&sysparm_article=KB0010025 ; https://support.utest.com/csp?id=kb_article_view&sysparm_article=KB0010036 ; https://support.utest.com/csp/csp/csp?id=kb_article_view&sysparm_article=KB0010884 ; https://support.utest.com/csp/csp/csp/csp?id=kb_article_view&sysparm_article=KB0010907 ; https://support.utest.com/csp?id=kb_article_view&sysparm_article=KB0010032 ; https://support.utest.com/csp?id=kb_article_view&sysparm_article=KB0010438 ; https://support.utest.com/csp?id=kb_article_view&sysparm_article=KB0010047 ; https://www.utest.com/projects/africa-cards ; https://www.utest.com/projects/crypto-new-testers-and-exploratory-testing ; https://www.utest.com/terms-and-conditions ; https://www.applause.com/privacy-policy/ ; https://www.utest.com/phishing-notice.
- Stage 1 remains 92%; this audit does not close the all-25-record audit gate.


### 19 December 2026 — Rev application-location, waitlist, rates and contractor audit
- [x] Official freelancer landing page currently says high-volume waitlist; applications may still be submitted. Application flow selects a role, assesses English/grammar and (where relevant) translation ability, then requires a short sample.
- [x] Live role-route check from the Dublin/Ireland context: transcription, captioning and legal-transcription application endpoints each returned “We are not currently accepting applications from your location.” Subtitle application endpoint did not show a clear eligibility message. Do not present Ireland as immediately open for these routes, despite old third-party country lists. This is a current location gate, not evidence that Ireland is permanently banned.
- [x] Nigeria: no current official country eligibility confirmation found. Do not claim accepted or categorically banned; require application-stage confirmation. PayPal receive/withdraw support and fees must be confirmed for the user's own country/account.
- [x] Published freelancer rates: transcription US$0.40–$1.10; captioning US$0.54–$1.10; subtitle translation US$1.70–$4.00+ (language dependent); legal transcription US$0.55–$2.00+ per audio/video minute. These are media-duration units, not working-minute/hourly pay.
- [x] Weekly PayPal payment for approved work. No official freelancer-specific payout minimum or fee schedule confirmed.
- [x] Computer, reliable internet and strong English required; some roles require additional language proficiency. Google Chrome latest recommended by style guide. Application requires short skills assessment and sample; high volume may extend response time; multiple applications do not speed review.
- [x] Work paid only when completed deliverables meet accuracy and quality standards. Style guide requires faithful transcription, correct speaker labels, no paraphrasing or omission; research uncertain names/terms. Strict confidentiality applies to customer content; Revvers can access customer files while working and sign NDAs.
- [x] Contractor must be over 18 or higher local age of majority, legally able to contract, and comply with applicable law. Independent contractor; Rev does not withhold taxes; contractor responsible for taxes and operational costs.
- [x] Privacy policy search result reports update Dec 16 2026, while opened cached version showed Feb 3 2026; broad categories include identifiers, employment, transactions, network/device, IP-inferred location, financial/payment processor, audio/video and account data. Policy says it does not apply to customer content Rev processes as data processor/service provider on customer behalf. Do not imply this is a full freelancer-specific data map.
- [x] Updated public Rev card, audit register and progress ledger. Stage 1 remains 92%; programme completion remains 14%.
- Official sources: https://www.rev.com/freelancers ; https://www.rev.com/applicant/transcription ; https://www.rev.com/applicant/captions ; https://www.rev.com/applicant/subtitles ; https://www.rev.com/applicant/legal-transcription ; https://www.rev.com/legal/service-terms ; https://www.rev.com/legal/privacy ; https://support.rev.com/hc/en-us/articles/39516207669517-Style-Guide-References.


### 19 December 2026 — GoTranscript recruitment, language, payment and quality audit
- [x] Official recruitment page explicitly states it is not accepting new transcribers and provides an email waitlist. Promotional copy on the same page mentions 140+ languages and worldwide recruitment; do not confuse this with open intake.
- [x] Ireland and Nigeria are not individually confirmed as accepting applications. With global intake closed, do not present either as an active application market.
- [x] Current language selector includes English, English (UK), Romanian, Hausa, Yoruba and many others. Each language requires a separate test; additional approved languages can expand access once intake resumes.
- [x] Application process: choose language, read guidelines, complete short English and language-specific transcription test, accuracy review. FAQ says no prior experience required. Equipment: computer, stable internet, quality headphones, quiet workspace.
- [x] Approved contractors choose files from dashboard; no forced assignments. Work volume varies. Pay is per audio/video minute (file duration, not working time); rates depend on language demand, length, difficulty, turnaround and quality. Waitlist page does not currently display a reliable numeric worker rate or earnings average.
- [x] Weekly payments advertised, Fridays. Current FAQ says payout methods vary by region and must be checked in approved account Payouts/Billing. Public marketing copy mentions PayPal/Payoneer; older guidelines state those methods only and claim PayPal fee covered; some language-specific pages mention USDC. Do not promise universal method or fee. No universal payout minimum confirmed.
- [x] No numerical minimum age for workers found in current official recruitment materials; leave as not stated rather than assume 18. FAQ describes independent contractors.
- [x] Editors review files and provide ratings/comments; quality affects access to additional/higher-paying work and corrections may be requested. Confidentiality agreements apply; guidelines warn that sharing customer files can result in removal.
- [x] No application fee; apply only through official website; never buy or sell accounts or pay to access jobs.
- [x] Updated public GoTranscript card, audit register and progress ledger. Stage 1 remains 92%; programme completion remains 14%.
- Official sources: https://gotranscript.com/transcription-jobs ; https://gotranscript.com/transcription-guidelines ; https://gotranscript.com/faq ; https://gotranscript.com/trust-center ; https://gotranscript.com/translation-jobs ; https://gotranscript.com/locations.


### 19 December 2026 — Fiverr seller onboarding, earnings, withdrawals and compliance audit
- [x] Own account requires age 18+ and legal capacity to contract. Ages 13–17 only through parent/legal guardian-owned and managed account, with permission and direct supervision; under 13 prohibited. Account owner must complete verification.
- [x] Seller activation and Gig creation are desktop-only. Fiverr reviews new sellers and listings; published Gig undergoes automatic policy review. Phone and email verification, personal/business KYC and, where applicable, EU DAC7 reporting required before publishing. Some new freelancers may be asked for physical government ID and a one-time verification fee.
- [x] Seller receives 80% of order value including Gig Extras and tips; all earnings are before taxes. No guaranteed orders, clients or income.
- [x] Standard earnings clearance is 14 days after order completion. Early Payout is eligibility-controlled, not standard; 1% fee applies to earned revenue cleared early.
- [x] PayPal: US$1 minimum, Fiverr withdrawal fee $0, usually immediate/up to 24h; Payoneer account: US$10 minimum, US$3 fee, up to 2 business days; bank transfer via Payoneer: US$20 minimum, US$3 local-currency fee or US$1 USD wire fee, 1–3 business days local / 5–7 business days USD wire. Provider FX/receiving fees may apply. Revenue Card discontinued for new users in Dec 2022.
- [x] PayPal withdrawals available only where PayPal supports receiving payments; Payoneer availability depends on country. Generic Fiverr articles do not guarantee payout coverage for Ireland or Nigeria; actual seller Earnings page is definitive. Do not claim country-specific methods without an account-level check.
- [x] One withdrawal method may be linked to one Fiverr account; 24h wait after payout-method change, 48h after verified phone update and 24h after first withdrawal. Maximum US$5,000 per transaction.
- [x] Seller must complete agreed scope and follow platform policy. Chargebacks can automatically cancel orders; resolution may take 45 days to 3 months. Keep communication and payments on Fiverr; never share credentials/OTPs or pay an external party to unlock work.
- [x] Seller responsible for tax and business obligations; EU DAC7/personal-business verification may apply. ID verification can require physical government document and selfie; Fiverr notes some new freelancers may be charged a one-time verification fee.
- [x] Updated public Fiverr card, audit register and progress ledger. Stage 1 remains 92%; programme completion remains 14%.
- Official sources: https://help.fiverr.com/hc/en-us/articles/37331817242385-Creating-your-Fiverr-account ; https://help.fiverr.com/hc/en-us/articles/360010530058-Withdrawing-your-earnings-managing-payout-methods ; https://help.fiverr.com/hc/en-us/articles/14257019400465-Setting-up-Payoneer-as-a-payout-method ; https://help.fiverr.com/hc/en-us/articles/360011149477-Setting-up-PayPal-as-a-payout-method ; https://help.fiverr.com/hc/en-us/articles/9234443621137-Your-earnings-page ; https://help.fiverr.com/hc/en-us/articles/4402267122449-Early-Payout ; https://help.fiverr.com/hc/en-us/articles/360010451397-Creating-a-Gig ; https://help.fiverr.com/hc/en-us/articles/22582440968849-How-to-verify-your-personal-and-business-information ; https://help.fiverr.com/hc/en-us/articles/13127850435345-Verify-your-identity ; https://help.fiverr.com/hc/en-us/articles/360010140357-Phone-verification-Secure-your-Fiverr-account ; https://help.fiverr.com/hc/en-us/articles/360010978618-Chargebacks-and-freelancer-protection.


### 19 December 2026 — Upwork proposal economics, payments and protection audit
- [x] Eligibility: 18+ or local age of majority if higher; 180+ supported countries but not all; work authorisation remains user's responsibility.
- [x] Proposal economics: Connects cost US$0.15 each. Connects required per job vary; optional boosts, profile promotion and availability badge can consume more. Connects do not guarantee views/interviews/hire. Example: 10 proposals at 10 Connects each = 100 Connects = US$15. Some new accounts may require qualifying Connects purchase or Freelancer Plus before proposal submission. Optional identity badge costs 35 Connects (US$5.25 at current rate); not a mandatory account-wide charge.
- [x] Contract service fee: 0%–15%, shown before proposal/offer and fixed once contract starts.
- [x] Ireland and Nigeria Direct to Local Bank confirmed in official supported-country list (EUR and NGN). US$0.99 per withdrawal; normally within four business days; US$5 or higher minimum depending on location; possible incoming bank fees. Nigeria published withdrawal cap US$3,000.
- [x] Nigeria Direct to Wallet: SmartCash/Airtel and MTN Mobile Money for eligible accounts; rollout/account eligibility means option may not appear for everyone. Usually minutes; provider fee, FX rate and amount received shown before confirmation.
- [x] Hourly: normal availability 10 days after weekly Monday–Sunday billing; eligible Top Rated/Top Rated Plus may receive funds five days sooner. Hourly protection requires qualifying tracked hours in Upwork Desktop App, relevant memos/activity and verified identity/client billing; manual time does not qualify.
- [x] Fixed-price: client may review submitted milestone up to 14 days, then five-day security hold after approval/release. Start only after milestone shows funded; submit through Upwork's Submit Work for Payment flow. Protection depends on complying with scope and process; not a universal payment guarantee.
- [x] Tax information required before withdrawal. Beneficiary name must match verified Upwork name. Identity verification may request government photo ID and visual/phone verification; ID and profile country must match.
- [x] Scam controls: keep pre-contract communication and payments on platform; off-platform arrangements violate terms and risk account closure and loss of protection. Avoid unrealistic offers, unpaid test work, suspicious links, external equipment purchases and requests for passwords/OTPs.
- [x] Updated public Upwork card, audit register and progress ledger. Stage 1 remains 92%; programme completion remains 14%.
- Official sources: https://support.upwork.com/hc/en-us/articles/211067778-Who-s-eligible-to-join-and-use-Upwork ; https://support.upwork.com/hc/en-us/articles/211062898-About-Connects-costs-uses-balances-and-expiration ; https://support.upwork.com/hc/en-us/articles/211062538-Learn-about-the-Freelancer-Service-Fee ; https://support.upwork.com/hc/en-us/articles/211060578-What-are-the-fees-limits-and-timing-of-Direct-to-Local-Bank-payments ; https://support.upwork.com/hc/en-us/articles/211060918-How-to-get-paid-on-Upwork ; https://support.upwork.com/hc/en-us/articles/115001615787-What-are-the-fees-and-timing-of-Direct-to-Wallet-payments ; https://support.upwork.com/hc/en-us/articles/211063668-How-payments-for-hourly-contracts-work ; https://support.upwork.com/hc/en-us/articles/211063718-How-payments-for-milestones-and-fixed-price-contracts-work ; https://support.upwork.com/hc/en-us/articles/360001176427-How-to-verify-your-identity-as-a-freelancer ; https://support.upwork.com/hc/en-us/articles/35088484250003-Recognize-red-flags-and-avoid-scams.


### 19 December 2026 — Superprof Ireland tutor economics and conditions audit
- [x] Irish terms restrict the service to people of legal age; 18+ in Ireland. No parent/guardian route for minors identified in Irish terms.
- [x] Tutor ads are free; terms allow up to five distinct tutor ads. New tutors must offer a first free session, at least 30 minutes (default one hour). Only Super Tutors may opt out: at least four recommendations, one review, uploaded diploma/qualification and response time under 24 hours.
- [x] Tutor-set pricing: Ireland tutor page suggests €20–€80/hour. Dublin directory currently shows €23/hour average advertised rate. These are listing/asking prices, not earnings, completed bookings or a guarantee.
- [x] Optional Tutor Premium costs €99/year, auto-renews annually unless cancelled; higher visibility and zero commission on online lessons/packs. Without Premium, 10% commission on payments made through Superprof. Simple break-even: €99 annual fee equals 10% of €990 annual online lesson revenue; this ignores taxes/other factors and is not a recommendation.
- [x] Tutor payment help: lesson amount appears in balance 24h after completion; PayPal transfer within 3 working days when balance reaches US$30. Irish terms list PayPal and valid Irish bank accounts; the specific help article's setup flow describes PayPal only. Do not claim Irish bank minimum/timing until confirmed in account.
- [x] Tutors from other countries may advertise, but terms place responsibility on tutor to ensure local receipt via PayPal/bank. No Nigeria-specific payout confirmation.
- [x] Lesson packs: 50% after first completed lesson and remaining 50% after all hours completed; Ambassador exception receives 100% after first lesson. Superprof says it cannot guarantee payment between tutor and student; off-platform arrangements are at participants' risk.
- [x] Student Pass is separate from tutor fees: €49 per 30 days, automatically renewed; charged when tutor accepts initial request; cancellable in dashboard. Generally non-refundable after acceptance/contact details, with limited tutor-unavailability/fault exceptions. It is not a tutor listing fee.
- [x] Student lesson cancellation: full refund when cancelled more than 24h before; later refund depends on tutor's cancellation policy.
- [x] Irish terms mention legal labour/business/tax obligations. Privacy section describes contact, photo, payment/bank, messages, location (if consented), IP/device/cookie data and says retention is indefinite until deletion requested; this may be version-stale and should be checked against current privacy notice/account controls.
- [x] Updated public Superprof card, audit register and progress ledger. Stage 1 remains 92%; programme completion remains 14%.
- Official sources: https://www.superprof.ie/gtu.html ; https://www.superprof.ie/tutor/ ; https://www.superprof.ie/help/tutors/tutor-payment/how-can-i-be-paid/68/ ; https://www.superprof.ie/help/tutors/tutor-payment/receive-my-payment/69/ ; https://www.superprof.ie/help/tutors/tutor-payment/payment-deadlines-for-lessons-packs/71/ ; https://www.superprof.ie/help/students/find-a-tutor/contact-a-tutor/5/ ; https://www.superprof.ie/help/students/student-pass-subscription/subscribe-to-the-student-pass-to-contact-a-tutor/36/ ; https://www.superprof.ie/help/tutors/premium-subscription/premium-club/66/ ; https://www.superprof.ie/help/students/lesson-management/student-cancellation-policy/19/.


### 19 December 2026 — RED C Live Ireland panel reward, payout and privacy audit
- [x] Terms last updated 25 June 2026. Eligibility: permanent Republic of Ireland resident, age 16+; RED C employees/affiliates and family members excluded. Free registration/participation; one personal account; proof of identity/address may be requested.
- [x] Account may be deleted without notice after more than 12 months unused. Terms do not explain the treatment of unredeemed points on inactivity deletion; highlight this unresolved risk, do not claim forfeiture as certain.
- [x] No survey volume guarantee. Suitable panellists selected at random; no set number of invitations; survey closes when quota/profile target reached.
- [x] Advertised reward €1 per five minutes of online survey completion, equivalent to €12/hour of active survey time arithmetically only. Not a guaranteed hourly wage, not typical earnings across time spent waiting for invitations. Must complete accurately, honestly and fully at acceptable speed.
- [x] 50 points = €50 threshold; points have no monetary value until threshold. Points credited only when survey closes, which may take 1 day to 3 months. If threshold reached during a month, payout actioned at month-end and paid within two weeks after the end of that month.
- [x] One payout route at a time: bank transfer, Revolut or digital card. No route-specific payout fee, separate minimum or transfer timing published in official FAQ; do not infer free/instant payments.
- [x] Quality assurance and anti-fraud checks may withhold points for speeding, illogical/inconsistent/straight-lined answers, incomplete participation, duplicate accounts, bots/scripts, identity, device, IP or location verification. Suspected breach may trigger suspension and withheld incentives.
- [x] Privacy policy last updated 25 June 2026. Data categories include identity, contact, bank/payment, technical/IP/location, profile, usage, survey, communication, age/gender/occupation/household. Panel data linked via pseudonymous ID; clients ordinarily receive aggregate results; identifiable survey data shared with clients only with consent. Processors/service providers, payment networks, professional advisers and legally required disclosures are described.
- [x] AI tools may analyse research data; RED C says identifiers are removed/anonymised where appropriate and safeguards used for possible transfers outside EEA. Basic identity/contact/financial/transaction records retained six years after membership ends for tax purposes. GDPR access, correction, erasure, restriction/objection and portability rights described.
- [x] FAQ says personal details are confidential and never passed to third parties; clarify in site that privacy policy separately describes processor/service-provider access, professional advisers and legally required disclosures. Avoid an absolute 'never shared' claim.
- [x] Updated public RED C Live card, audit register and progress ledger. Stage 1 remains 92%; programme completion remains 14%.
- Official sources: https://www.redclive.ie/faq/ ; https://www.redclive.ie/panel-member-terms-conditions ; https://www.redclive.ie/privacy-policy/.


### 19 December 2026 — RED C Live Ireland panel reward, payment and privacy audit
- [x] Terms updated 25 June 2026. Only permanent Republic of Ireland residents aged 16+ may join. RED C employees/affiliates and their family members excluded. Free registration, one personal account, accurate/current profile; identity/address proof may be requested.
- [x] Registration does not guarantee selection. Invitations are profile-matched/random with no set frequency; quotas can close surveys.
- [x] Typical reward €1 per five minutes only for full, accurate completion within acceptable time. Do not equate this with guaranteed hourly earnings; survey duration and quality acceptance vary.
- [x] Points credited only after survey closes (1 day to 3 months). Points have no cash value before threshold. 50 points = €50. When threshold reached during month, payout is actioned at month-end and paid within two weeks.
- [x] One payout route at a time: bank transfer, Revolut or digital card. FAQ gives no method-specific minimum, processing fee or comparative timing; do not invent these details.
- [x] RED C may delete account and associated data after 12 months without use. Quality controls include speeding, inconsistent/illogical responses, straight-lining, duplicate accounts, bots/scripts and identity/IP/device verification; points may be withheld and account suspended/terminated.
- [x] Panel use is domestic/private only, not commercial/business use. Member retains IP in response material but grants RED C a perpetual, irrevocable, worldwide, non-exclusive, royalty-free licence to use it for research and related purposes. Client reporting ordinarily anonymised/aggregated unless identifiable sharing expressly consented.
- [x] Privacy notice updated 25 June 2026. Data includes identity/contact, financial/payment, IP/device/location, profile/points, usage, survey, communications and demographic/social data. Pseudonymous panel ID separates identity from survey data. RED C may receive identity/contact information from data brokers/public sources. AI/analytical tools may be used; identifiers removed/pseudonymised where appropriate; some providers may process data outside EEA under safeguards. Basic identity/contact/financial/transaction records retained six years after membership ends for tax purposes; GDPR access, correction, erasure, restriction/objection and portability rights documented.
- [x] No Nigeria eligibility; this is an Ireland-only panel.
- [x] Updated public RED C Live card, audit register and progress ledger. Stage 1 remains 92%; programme completion remains 14%.
- Official sources: https://www.redclive.ie/faq/ ; https://www.redclive.ie/panel-member-terms-conditions ; https://www.redclive.ie/privacy-policy/.


### 19 December 2026 — iReach Conversations Ireland rewards, terms and privacy audit
- [x] Current Ireland-specific homepage confirms residents aged 16+ may join free. Activities: surveys, polls, online conversations, discussion forums, video groups and product testing.
- [x] Redemption thresholds: digital vouchers from €15; PayPal or Revolut from €20. Homepage says cash-equivalent points are normally added within a couple of days after survey/research completion. No fixed hourly rate or invitation volume published.
- [x] General membership terms identify Philomath Research Private Limited (India) as platform supplier; panel owner sets panel-specific age/geographic requirements. One member per unique email; membership personal; registration/profile/survey information must be accurate and complete.
- [x] Participation voluntary and personal/non-commercial. Terms prohibit speeding, duplicate surveys, false information and manipulation; inaccurate answers may disqualify or terminate membership without reward.
- [x] Points are personal/non-transferable; valid for 12 months after account becomes inactive. Active panelist means survey/research/service participation or profile update at least once within 12 months. Termination may forfeit all unredeemed points; tax responsibility rests with member.
- [x] Broad perpetual, irrevocable, unlimited, transferable, sublicensable, worldwide royalty-free licence over user content; no additional compensation unless expressly agreed.
- [x] Privacy policy last updated 10 March 2023. It names iReach Conversations Pvt Ltd, whereas general terms name Philomath Research Private Limited; corporate relationship/roles unclear. It describes collection of contact/address, demographics incl. political affiliation, survey status/duration, IP/browser/ISP/OS, clickstream, cookies/pixels and browsing activity; profile/response data and IP may be shared with research clients and service providers. Current retention and international-transfer details are not clear from this dated policy.
- [x] Separate generic legacy FAQ at ireach.panel-insights.com conflicts with the current Ireland homepage (US$10 threshold, US-centric inventory, PayPal 2% fee, 4–6 week sponsor review and 7–10 business-day gift-card/PayPal processing). Excluded from Ireland-specific listing claims; current homepage's local thresholds used.
- [x] No Nigeria eligibility confirmed. Updated public card, audit register and progress ledger.
- Official sources: https://www.ireachconversations.com/ ; https://ireachconversations.com/TermofMembership ; https://www.ireachconversations.com/Legal/PrivacyPolicy ; legacy conflicting FAQ: https://ireach.panel-insights.com/faqs.


### 19 December 2026 — Acumen Panel reward threshold, quality and privacy audit
- [x] Official terms: Republic of Ireland residents aged 16+; Ipsos Limited / Ipsos B&A; free to apply, membership may be denied. One account per person; household participation may be restricted per specific study. Invitations by email/SMS/electronic means; voluntary; no guaranteed minimum or maximum annual survey volume.
- [x] Rewards page: 100 Sharepoints = €1 AllGifts store/voucher value per estimated 5-minute qualifying main survey; 200 points/€2 for 10 minutes. This is not cash or a guaranteed wage. Activity rewards vary. Selected focus groups, product tests and online community projects may offer Allgo Digital+ Mastercard or physical Allgo/Perx Mastercard gifts.
- [x] Critical threshold conflict: Rewards page says 1,000 points = €10 and permits redemption at 1,000; separate Reward Rules says minimum 1,100 points. Treat minimum as unresolved; don't promise €10. Reward Rules say points expire after one year, are non-transferable, cannot be exchanged for cash, and post no later than 30 days after survey completion. Missing points must be reported within two months.
- [x] Screen-out conflict: Rewards page says 10 points may be given for non-qualification; Terms permit reduced or zero points depending on survey stage/profile. Survey may close once quota filled or participant fails profile match.
- [x] Terms allow pending quality/fraud verification. One survey response per person; dishonest, confusing/meaningless, plagiarised or AI-generated/AI-assisted responses may lose rewards and cause termination. Accurate/current profile including demographics, income and household information required. Child research requires prior parent/guardian consent.
- [x] More than six months without panel activity or clicking any survey link can lead to termination after notice; member has 30 days to redeem/reactivate. Voluntary unsubscribe forfeits unredeemed points; Terms say up to 12 days to process; Privacy page says account deleted within 2 working days. Redeem before closing.
- [x] Privacy policy identifies Ipsos Limited. Data includes name/contact, gender/age/county, demographic/income/household, survey responses, IP/browser/device/location/OS/screen/webcam, cookies and clickstream. Sensitive-category questions require informed explicit consent. Survey results described as anonymised; limited personal data shared with Allgo for voucher fulfilment. Survey-linked identifiable data retained up to 24 months; profile while member. Privacy page has no visible update date and transfer section uses legacy EU-US Privacy Shield terminology; outside-EEA processing detail should be rechecked.
- [x] No cash payout and no Nigeria eligibility confirmed. Updated public card, audit register and progress ledger; programme remains 14%, Stage 1 remains 92%.
- Official sources: https://www.acumenpanel.ie/Terms ; https://www.acumenpanel.ie/Rewards ; https://www.acumenpanel.ie/Reward-Rules ; https://www.acumenpanel.ie/Privacy.


### 19 December 2026 — RWS TrainAI Ireland vacancy and community terms expanded audit
- [x] Rechecked the live RWS Lever vacancy and its application form. The role remains listed as a remote, temporary/contract Search Engine Evaluator vacancy for people currently resident in Ireland; minimum age 18+, English (Ireland), local cultural knowledge, smartphone and personal computer, reliable antivirus/internet, NDA, training and client assessment. One Search Quality Rater per household.
- [x] Reconciled the hours wording without hiding the discrepancy: vacancy overview gives an example 8–20 hours/week (average 15); vacancy requirements specify 5–20 hours/week; application form separately asks for a commitment of 5–40 hours/week. Written clarification is required before accepting; 40 hours must not be presented as confirmed availability.
- [x] The vacancy advertises up to US$18/hour and the application asks willingness to accept approximately US$18/hour. Neither wording guarantees hours, task volume or earnings. The application requires a valid Gmail address.
- [x] RWS TrainAI's official community FAQ confirms free membership and says RWS will never ask applicants to pay. General community work is paid per task, with project-specific rates communicated in advance; payments are via PayPal or direct bank account. FAQ confirms age 18+, own Windows/Mac computer, high-speed internet and current Chrome; equipment is not supplied.
- [x] No universal payout minimum, fee, frequency or Ireland-specific settlement timing was found in the official sources reviewed. Do not invent one or imply that general community terms settle the exact vacancy's contract terms.
- [x] Updated the RWS public card and audit register with the corrected hours distinction, Gmail requirement, free-joining safeguard and payment uncertainty. Stage 1 remains 92%; programme completion remains 14% pending the existing catalogue stage gate.
- Official sources: https://jobs.lever.co/rws/eaf1a9a4-fdb7-4bd4-b183-f93d7cda34f0 ; https://jobs.lever.co/rws/eaf1a9a4-fdb7-4bd4-b183-f93d7cda34f0/apply ; https://community.rws.com/community-hub/resources/rws-services-train-ai-others/trainai/w/faq/6805/recruiting-process.

- [x] Completed and reconciled a documented audit outcome for all 25 public listings; matched all 25 audit IDs to all 25 public cards, repaired CSV quoting/column integrity, and validated eight fields per record with no duplicate IDs or missing required audit fields.

## Stage 2 — Global opportunity discovery

- [ ] Re-triage the 40-lead discovery queue against the evidence standard and remove duplicates or unsuitable leads.
- [ ] Prioritise opportunities by earning model, country coverage, age, payment accessibility, entry cost and evidence quality.
- [ ] Verify and publish new opportunities only after official-source checks; discovery leads remain unpublished until verified.


### 19 December 2026 — Stage 2 first high-priority lead triage: DataAnnotation
- [x] Reviewed the official FAQ, Trust & Safety page and current role-specific job-board pages.
- [x] Confirmed PayPal payment, track-specific published rate bands, one-attempt Starter Assessment, Persona identity verification, and explicit no-fee/official-sign-up anti-scam guidance.
- [x] Confirmed Ireland on specific specialist role pages only; no complete platform-wide country list or Nigeria eligibility confirmed.
- [x] Recorded unresolved official conflicts: Generalist degree requirement (FAQ vs role page), weekly payout label vs FAQ's within-days-after-request language, and no clearly published universal minimum age or cash-out threshold.
- [x] Kept AI-003 on hold; did not publish an unverified general opportunity or treat advertised rates as expected earnings. Evidence note: `research/discovery-notes/dataannotation.md`.
- Official sources: https://www.dataannotation.tech/faqs ; https://www.dataannotation.tech/trust-safety ; https://www.dataannotation.tech/job-board/generalist ; https://www.dataannotation.tech/job-board/validation-engineer.


### 19 December 2026 — Stage 2 lead triage: Remotasks
- [x] Checked current official sign-up, migration, homepage, Africa landing page, terms, working-location policy, privacy policy and a role-specific Ireland project page.
- [x] Confirmed current sign-up gate served to this review says new contributors are not being accepted from that location and points to Outlier.
- [x] Confirmed Remotasks' own migration page says generative-AI work is transitioning to Outlier and existing accounts, task data, assignments and pending-pay data are to be transferred/merged.
- [x] Distinguished remaining Remotasks image/video/3D sensor-data annotation from Outlier's generative-AI expert platform; avoid duplicate opportunity counting.
- [x] Recorded official task-paid model, task-dependent amounts, marketing claims of weekly PayPal/AirTM, Africa FAQ's Thursday PayPal detail, no stated minimum hours, free joining and possible third-party payment fees. No universal rate, threshold or country-specific payout guarantee found.
- [x] Recorded 18+ privacy baseline and potentially biometric identity verification, government ID/selfie/video/face measurements, with verification data retained up to two years after last interaction.
- [x] Ireland has a specific specialist fitness project page listing the country, but that does not establish general signup availability. Nigeria is not currently confirmed; the old 2022 country list is not treated as current evidence.
- [x] Moved AI-004 to `hold-new-signups-redirected-outlier`; no duplicate public card created. Full evidence note: `research/discovery-notes/remotasks.md`.
- Official sources: https://www.remotasks.com/en/signup ; https://www.remotasks.com/en/migration ; https://www.remotasks.com/en/home/africa ; https://www.remotasks.com/en/legal/privacy-policy.


### 19 December 2026 — Upwork country, withdrawal and fee verification refresh
- [x] Rechecked current official Upwork eligibility guidance: 180+ supported countries, 18+ or local age of majority, and geographic/legal restrictions.
- [x] Confirmed Ireland EUR and Nigeria NGN Direct to Local Bank availability; US$0.99 fee, three-calendar-day activation delay, normal four-business-day arrival, location-dependent US$5+ minimum and Nigeria US$3,000 withdrawal cap.
- [x] Confirmed Nigeria Direct to Wallet methods (SmartCash/Airtel and MTN Mobile Money), with account/rollout eligibility caveats and fee/FX disclosure before confirmation.
- [x] Rechecked Connects at US$0.15 each, variable job-specific proposal costs, optional boosting, one-year expiry and no guarantee of client views or hires; confirmed 0%–15% contract service fee.
- [x] Rechecked hourly and fixed-price payment availability, funded milestone requirement, tracked-time conditions for hourly protection, tax/identity matching and scam controls.
- [x] Compared the existing public Upwork card with current official evidence; its key claims and caveats remain accurate, so no unnecessary redesign or public-card change was made.
- [x] Refreshed `research/catalogue-audit.csv` and added the detailed evidence record at `research/discovery-notes/upwork.md`.
- Stage 1 and programme percentages are unchanged; this is a source refresh and audit documentation update, not a claim that the wider roadmap stage gate has been completed.
- Official sources: https://support.upwork.com/hc/en-us/articles/211067778-Who-s-eligible-to-join-and-use-Upwork ; https://support.upwork.com/hc/en-us/articles/211062898-About-Connects-costs-uses-balances-and-expiration ; https://support.upwork.com/hc/en-us/articles/211062538-Learn-about-the-Freelancer-Service-Fee ; https://support.upwork.com/hc/en-us/articles/211063888-How-to-withdraw-earnings-with-Direct-to-Local-Bank ; https://support.upwork.com/hc/en-us/articles/211060578-What-are-the-fees-limits-and-timing-of-Direct-to-Local-Bank-payments ; https://support.upwork.com/hc/en-us/articles/115001615787-What-are-the-fees-and-timing-of-Direct-to-Wallet-payments ; https://support.upwork.com/hc/en-us/articles/211063668-How-payments-for-hourly-contracts-work ; https://support.upwork.com/hc/en-us/articles/211063718-How-payments-for-milestones-and-fixed-price-contracts-work ; https://support.upwork.com/hc/en-us/articles/360001176427-How-to-verify-your-identity-as-a-freelancer ; https://support.upwork.com/hc/en-us/articles/35088484250003-Recognize-red-flags-and-avoid-scams.


### 19 December 2026 — Stage 2 discovery-queue overlap and Appen Experts triage
- [x] Compared the 40 research leads with the 25 existing public opportunity IDs to prevent duplicate provider cards.
- [x] Marked 12 queue entries as existing-public-listing scope checks: Prolific, Outlier, OneForma, TELUS Digital AI, RWS TrainAI, Respondent, UserTesting, uTest, PlaytestCloud, Rev, GoTranscript and Superprof. These remain possible scope-expansion checks, not new providers.
- [x] Rechecked AI-008 Appen against current official sources and identified Appen Experts as the current official contributor portal.
- [x] Confirmed 18+ terms, account approval discretion, expert-role qualification requirements, monthly payment schedule, Dots payout options and indicative fee tables.
- [x] Kept Appen Experts on hold because no definitive public country allowlist or Ireland/Nigeria project access was established; Dots coverage is not proof of Appen account-level payout availability. No new public listing or general earnings rate was invented.
- [x] Updated `research/discovery-queue.csv` and created `research/discovery-notes/appen-experts.md`.
- Stage 2 remains at 0% against its publication gate: triage and research are progress, but no new lead has yet passed all requirements for a new public record.
- Official sources: https://appenexperts.com/terms-of-service/ ; https://appenexperts.com/faq/payments/general-payments-faq/ ; https://appenexperts.com/faq/payments/flexible-payout-options-with-dots/ ; https://usedots.com/platform/coverage-map/ ; https://appenexperts.com/faq/trust-and-safety/online-safety/how-do-i-know-if-something-is-a-scam/ ; https://appenexperts.com/software-engineers/.


### 19 December 2026 — User Interviews verified and published (Stage 2)
- [x] Confirmed Ireland is explicitly included in User Interviews' current 34-country participant list; Nigeria is not listed.
- [x] Verified participant age rule: 18+, or 16–17 with parent/guardian consent; account activation requires a mobile phone number.
- [x] Verified incentive distinction: User Interviews-distributed Recruit incentives are Tremendous digital gift cards and the published eight-country list does not include Ireland; researcher-paid incentives vary and the exact method is shown before applying.
- [x] Verified most incentives arrive within 1–2 days, researchers have up to 10 business days, and UserTesting/UserZoom studies routed through the platform have a 14-day payment process.
- [x] Recorded conflicting official study-frequency guidance and avoided publishing an expected study count or guaranteed earnings.
- [x] Added the public `userinterviews` record, matching audit row, queue status and full source note.
- [x] Updated README and checked that the public catalogue has 26 unique IDs and 26 matching audit rows.
- Stage 2 triage is now 32/43 leads (74.4%): 12 existing-listing overlaps, five holds and fifteen verified publications. Weighted programme progress is 26.2% (Stage 0 100%, Stage 1 100%, Stage 2 74.4%).
- Official sources: https://support.userinterviews.com/hc/en-us/articles/51535822654099-Countries-where-you-can-participate-in-studies ; https://www.userinterviews.com/legal/participant-terms-and-conditions ; https://support.userinterviews.com/hc/en-us/articles/51535829031571-Create-a-participant-account ; https://support.userinterviews.com/hc/en-us/articles/51535828055699-Learn-how-and-when-you-ll-receive-your-incentive-payment ; https://support.userinterviews.com/hc/en-us/articles/51531751498003-What-policies-should-I-be-aware-of-as-a-participant ; https://support.userinterviews.com/hc/en-us/articles/52432244889235-FAQ-UserTesting-studies.


### 19 December 2026 — Userlytics verified and published (Stage 2)
- [x] Verified Userlytics' country rule: testers in countries where PayPal supports receiving payments may participate; Ireland is supported.
- [x] Recorded Nigeria as conditional, not confirmed by Userlytics: PayPal requires a licensed local partner and Paga announced its 2026 PayPal receiving integration.
- [x] Verified age 16+ signup, legal-capacity/parental-approval terms, PayPal-only payment, and equipment requirements.
- [x] Verified official advertised US$10–US$50 per study, exact reward before testing, no guaranteed invitation volume, and client approval requirement.
- [x] Verified fortnightly Friday payment after the 15-day window; terms allow up to 30 days; EU/UK paid in EUR, other testers in USD.
- [x] Recorded material privacy/IP terms: screen, audio and webcam recording; assignment of copyright ownership in recordings; potential use of test data for AI/ML training.
- [x] Added the public `userlytics` record, matching audit row, queue status and full source note; updated README count to 27.
- Stage 2 disposition count: 17/40 (42.5%); 12 existing-listing overlaps, three holds and two verified publications. Programme completion recalculated to 21.4%.
- Official sources: https://www.userlytics.com/user-experience-research/paid-ux-testing/ ; https://www.userlytics.com/helpcenter/testers/what-countries-are-supported-for-testers/ ; https://www.userlytics.com/helpcenter/testers/is-paypal-the-only-payment-option/ ; https://www.userlytics.com/helpcenter/testers/when-will-i-get-paid/ ; https://www.userlytics.com/user-experience-research/legal-resources/terms-of-service-testers/ ; https://www.paypal.com/ng/cshelp/article/what-is-the-third-party-partner-service--help1010 ; https://paga.blog/2026/01/27/paypal-goes-live-in-nigeria-through-paga-enabling-payments-and-local-withdrawals/.


### 19 December 2026 — Gumroad verified and published (Stage 2)
- [x] Confirmed Ireland EUR and Nigeria NGN direct bank payouts in Gumroad's current official country table.
- [x] Confirmed US$100 standard minimum for both countries, no additional local minimum shown, Wednesday EUR / Tuesday Nigeria weekly payout days, and 2–7 business-day bank processing estimate.
- [x] Verified KYC and age rules: 13–17 guardian payout route currently US-only; creators in Ireland and Nigeria must be 18+ to receive payouts.
- [x] Verified direct sales fees (10% + US$0.50 + 2.9% + US$0.30 card processing), Discover 30% including processing, high-volume direct fee reduction and no monthly fee.
- [x] Distinguished standard bank payouts from optional PayPal Connect checkout; documented no Payoneer/Wise/wire payouts.
- [x] Added the public `gumroad` record, matching audit row, queue status and full source note; updated README count to 28.
- Stage 2 disposition count: 18/40 (45%); 12 existing-listing overlaps, three holds and three verified publications. Programme completion recalculated to 21.8%.
- Official sources: https://gumroad.com/help/article/13-getting-paid ; https://gumroad.com/help/article/66-gumroads-fees ; https://gumroad.com/help/article/260-your-payout-settings-page ; https://gumroad.com/terms ; https://gumroad.com/help/article/275-paypal-connect.


### 19 December 2026 — Ko-fi verified and published (Stage 2)
- [x] Confirmed Ko-fi creator eligibility is 18+ and payment processing is limited to PayPal and Stripe.
- [x] Confirmed Ireland support through PayPal/Stripe; Nigeria remains conditional because Stripe lists Nigeria in its Extended Network and PayPal receiving requires a local partner, but Ko-fi does not expressly guarantee Nigerian onboarding.
- [x] Verified Free mode (0% one-time tips; 5% other products/services) and Standard mode (5% all transactions), both with no monthly cost; processor fees apply on top.
- [x] Verified direct-to-provider payment with no Ko-fi-held balance, minimum or payout schedule; Stripe timing is processor-controlled.
- [x] Recorded NGN is not among Ko-fi's published page currencies and that creators are responsible for refunds, disputes, supporter data and taxes.
- [x] Added the public `kofi` record, matching audit row, queue status and full source note; updated README count to 29.
- Stage 2 disposition count: 19/40 (47.5%); 12 existing-listing overlaps, three holds and four verified publications. Programme completion recalculated to 22.1%.
- Official sources: https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee ; https://help.ko-fi.com/hc/en-us/articles/24482435253661-What-payment-methods-are-available-on-Ko-fi ; https://help.ko-fi.com/hc/en-us/articles/115003980093-How-do-I-get-paid ; https://more.ko-fi.com/terms ; https://stripe.com/global ; https://www.paypal.com/ng/cshelp/article/what-is-the-third-party-partner-service--help1010.


### 19 December 2026 — Amazon KDP verified and published (Stage 2)
- [x] Confirmed Ireland bank-location support: EUR direct deposit/EFT for major marketplaces with no EFT minimum.
- [x] Confirmed Nigeria bank-location support: NGN wire transfer only; direct deposit and check unavailable. Wire threshold depends on the sales marketplace, so no Nigeria-specific threshold was invented.
- [x] Verified standard 60-day royalty timing, 90-day Expanded Distribution timing, EFT/wire delivery estimates and marketplace-specific thresholds.
- [x] Verified conditional eBook 35%/70%, paperback 50%/60% less printing, and Expanded Distribution 40% less printing; documented VAT/delivery/printing effects.
- [x] Verified under-18 guardian involvement, identity/tax requirements and optional KDP Select 90-day digital exclusivity.
- [x] Added the public `kdp` record, matching audit row, queue status and full source note; updated README count to 30.
- [x] Added a dedicated `Creator & publishing` category and moved Gumroad and Ko-fi into it alongside KDP.
- Stage 2 disposition count: 20/41 (48.8%); 12 existing-listing overlaps, three holds and five verified publications. Programme completion recalculated to 22.3%.
- Official sources: https://kdp.amazon.com/en_US/help/topic/GJD7DFFX6X88AK46 ; https://kdp.amazon.com/en_US/help/topic/G201207800 ; https://kdp.amazon.com/en_US/help/topic/GK2MKZUL6U3SFBPZ ; https://kdp.amazon.com/en_US/help/topic/G200644210 ; https://kdp.amazon.com/en_US/help/topic/G201834330 ; https://kdp.amazon.com/en_US/help/topic/GFN5MYGPJ4MV7PSP ; https://kdp.amazon.com/en_US/help/topic/G201274690 ; https://kdp.amazon.com/en_US/help/topic/GD9PMU58BV24QFZ7.


### 19 December 2026 — Patreon verified and published (Stage 2)
- [x] Confirmed Ireland EUR local bank transfer and Nigeria NGN local bank transfer in Patreon's 12 Dec 2026 payout guide.
- [x] Recorded Ireland local bank fee €0.50 and €10-equivalent minimum; PayPal €1 and Payoneer €0.75.
- [x] Recorded Nigeria NGN fee as not separately itemized; USD-to-NGN bank transfer 1.55% + $0.25, $10 minimum; USD PayPal and Payoneer fees/minimums separately documented.
- [x] Verified new creators pay 10% platform fee plus payment processing, currency conversion and payout fees; EUR standard processing 3.4% + €0.35 and 2.5% conversion on payments in a different currency.
- [x] Verified five-day payout lock and creator age 18+ or parent/guardian permission.
- [x] Added the public `patreon` record, matching audit row, queue status and full source note; updated README count to 32.
- Stage 2 disposition count: 22/42 (52.4%); 12 existing-listing overlaps, three holds and seven verified publications. Programme completion recalculated to 22.9%.
- Official sources: https://support.patreon.com/hc/en-us/articles/39694936541965-Payouts-guide-for-creators-outside-of-the-US ; https://support.patreon.com/hc/en-us/articles/11111747095181-Creator-fees-overview ; https://support.patreon.com/hc/en-us/articles/115004029783-Adding-your-payout-details ; https://support.patreon.com/hc/en-us/articles/205458556-Are-there-any-age-restrictions.


### 19 December 2026 — Etsy verified and published for Ireland (Stage 2)
- [x] Confirmed Ireland is on Etsy's Etsy Payments eligible-country list; Nigeria is not and is explicitly excluded from the public listing.
- [x] Verified Ireland processing fee 4% + €0.30, 6.5% transaction fee, US$0.20 listing fee, variable one-time setup fee and Offsite Ads 15%/12% rules.
- [x] Verified EUR daily deposit minimum €20, weekly Monday default, 1–5 business-day standard transfer and five-day bank-change hold.
- [x] Verified 18+ account owner rule and parent/guardian-owned account requirement for ages 13–17.
- [x] Added the public `etsy` record with `excludedCountries:["NG"]`, matching audit row, queue status and full source note; updated README count to 33.
- Stage 2 disposition count: 23/42 (54.8%); 12 existing-listing overlaps, three holds and eight verified publications. Programme completion recalculated to 23.2%.
- Official sources: https://help.etsy.com/hc/en-us/articles/115015710408-Countries-Eligible-for-Etsy-Payments ; https://help.etsy.com/hc/en-gb/articles/115015628847-What-are-Payment-Processing-Fees-for-Selling-on-Etsy ; https://help.etsy.com/hc/en-us/articles/360046998234-How-to-Receive-Your-Etsy-Payments-Deposit ; https://help.etsy.com/hc/en-gb/articles/360000338367-How-Etsy-s-Offsite-Ads-Work ; https://help.etsy.com/hc/en-us/articles/360040983333-Can-Minors-Sell-on-Etsy.


### 19 December 2026 — Adobe Stock verified and published (Stage 2)
- [x] Verified contributor eligibility is 18+, rights ownership, free uploads and provider-based payouts.
- [x] Confirmed US$25 minimum royalties, 45 days since first sale, and 7–10 business-day transfer after request through PayPal, Payoneer or Skrill.
- [x] Verified standard royalties: 33% for non-video content and 35% for video, based on net licence price rather than a fixed amount per download.
- [x] Confirmed Ireland's US treaty withholding rate is 0% for images and video after valid tax documentation; Nigeria is not on the treaty list and the published non-treaty rate is 30%.
- [x] Recorded Nigeria provider access as conditional because Adobe does not publish a Nigeria-specific payout confirmation; PayPal/Paga is only a possible route.
- [x] Recorded Adobe Stock content use for Firefly/AI training and the lack of an opt-out; retained model/property release and content-rights requirements.
- [x] Added the public `adobestock` record, matching audit row, queue status and full source note; updated README count to 34.
- Stage 2 disposition count: 24/42 (57.1%); 12 existing-listing overlaps, three holds and nine verified publications. Programme completion recalculated to 23.6%.
- Official sources: https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/payment-requirements.html ; https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/request-payment-content.html ; https://helpx.adobe.com/stock/contributor/payments-earnings/royalties-pricing/royalty-rates-assets.html ; https://helpx.adobe.com/stock/contributor/payments-earnings/payment-taxes/tax-witholding-rates-country.html ; https://helpx.adobe.com/stock/contributor/additional-earning-opportunities/express-contributor-faq.html.


### 19 December 2026 — Shutterstock verified and published (Stage 2)
- [x] Verified Shutterstock's only payout providers are PayPal, Payoneer and Skrill; direct bank, wire and cheque payments are not supported.
- [x] Verified configurable US$25–US$2,000 minimum, monthly calculation and usual 7th–15th payment issue window.
- [x] Recorded possible automated 90-day payout hold for some country accounts; no affected-country list is published, so the account dashboard is authoritative.
- [x] Verified annual 15%–40% royalty levels reset each 1 January; actual per-download amount depends on customer plan/licence and contributor level.
- [x] Verified age 18+, mandatory approved tax form, W-8 validity and up-to-30% US-source withholding caveat.
- [x] Recorded that Shutterstock does not accept AI-generated contributor submissions and requires rights/releases for protected content.
- [x] Added the public `shutterstock` record, matching audit row, queue status and full source note; updated README count to 35.
- Stage 2 disposition count: 25/42 (59.5%); 12 existing-listing overlaps, three holds and ten verified publications. Programme completion recalculated to 23.9%.
- Official sources: https://submit.shutterstock.com/help/en/articles/10617435-how-do-i-get-paid-for-my-work ; https://submit.shutterstock.com/help/en/articles/10594632-how-do-i-change-my-payment-settings ; https://submit.shutterstock.com/help/en/articles/10594583-why-is-my-account-in-a-90-day-waiting-period ; https://submit.shutterstock.com/help/en/articles/10594604-how-much-will-i-be-paid-as-a-contributor-to-shutterstock ; https://submit.shutterstock.com/help/en/articles/10594625-w-8ben-tax-form-frequently-asked-questions ; https://submit.shutterstock.com/help/en/articles/10594676-ai-generated-content-on-shutterstock-contributor-faq.


### 19 December 2026 — Welo Data / Welocalize held (Stage 2)
- [x] Reviewed the official Welo Data AI Trainers site, FAQ, how-it-works and Trust & Safety pages.
- [x] Confirmed Ireland and Nigeria talent-pool postings exist, but the Irish AI Trainers Network page explicitly says it is not an active job opening; Nigerian Hausa/Yoruba talent pools are also not guaranteed paid assignments.
- [x] Confirmed rates, payment method and payment frequency vary by project and are disclosed only during onboarding; official privacy references to PayPal/Hyperwallet do not establish contributor payout availability.
- [x] Recorded a Nigeria-specific Dutch data-annotation posting with a role-specific wire-transfer exception when Hyperwallet is unsupported; not generalized to all Nigerian contributors.
- [x] Held AI-009 rather than publishing a misleading generic earning platform. Created `research/discovery-notes/welocalize-hold.md` and updated the queue.
- Stage 2 disposition count: 26/42 (61.9%); 12 existing-listing overlaps, four holds and ten verified publications. Programme completion recalculated to 24.3%.
- Official sources: https://aitrainers.tech/faqs/ ; https://aitrainers.tech/how-it-works/ ; https://aitrainers.tech/trust-safety/ ; https://welodata.ai/weloworks-privacy-policy/ ; https://jobs.lever.co/weloglobal/fdf66bdd-bb31-4989-8cfb-ad798ddb37bc ; https://jobs.lever.co/weloglobal/05ee9513-d7fe-4b20-b179-9ae8b3dc08cb.


### 19 December 2026 — Invisible Technologies / Meridial held (Stage 2)
- [x] Verified the official Meridial expert marketplace is operated by Invisible Technologies and serves independent contractors in 120+ countries.
- [x] Confirmed project rates and expected duration are disclosed before commitment, and the FAQ states earnings are processed every two weeks.
- [x] Confirmed no public payment provider, payout currency, minimum, fee or country-specific payment route is disclosed; payment details are sent to account details in profile.
- [x] Reviewed the privacy policy: identity, tax and payment information may be collected; tasks may use audio/video identity checks and biometric monitoring such as facial geometry, eye tracking and presence detection.
- [x] Held AI-010 pending a specific Ireland/Nigeria project and written payout provider/fee details. Created `research/discovery-notes/invisible-meridial-hold.md` and updated the queue.
- Stage 2 disposition count: 27/42 (64.3%); 12 existing-listing overlaps, five holds and ten verified publications. Programme completion recalculated to 24.6%.
- Official sources: https://www.meridial.ai/become-an-expert ; https://www.meridial.ai/faq ; https://www.meridial.ai/projects ; https://www.meridial.ai/meridial-privacy-policy.


### 19 December 2026 — TestingTime verified and published (Stage 2)
- [x] Confirmed free registration and 18+ requirement.
- [x] Verified participant wallet payouts by PayPal or bank/IBAN; country-specific minimum threshold is displayed in the wallet and not published as one universal figure.
- [x] Verified approx. 10 business days after payout request; TestingTime covers PayPal transfer costs; banks outside Switzerland may charge receiving fees.
- [x] Confirmed core markets are Switzerland, Germany, France, Austria, UK and Netherlands; Ireland/Nigeria are not named as core markets and study invitations may be sparse.
- [x] Recorded Nigeria PayPal receiving as conditional via local partner; no Nigeria bank payout claim.
- [x] Added the public `testingtime` record, matching audit row, queue status and full source note; updated README count to 36.
- Stage 2 disposition count: 28/42 (66.7%); 12 existing-listing overlaps, five holds and eleven verified publications. Programme completion recalculated to 25%.
- Official sources: https://www.testingtime.com/en/faq-test-users/ ; https://www.testingtime.com/en/terms-of-usage/ ; https://www.testingtime.com/en/become-paid-test-user/ ; https://www.testingtime.com/en/privacy-policy-test-users/.


### 19 December 2026 — dscout verified and published (Stage 2)
- [x] Verified account age: 13+ US / 16+ Europe; under-18 participants require parent/guardian permission.
- [x] Verified dscout-managed rewards are USD via PayPal only, with standard payment within 10 business days after mission close and approval; no dscout payout minimum stated.
- [x] Verified Express missions are US/UK only and pay after 8 days; Ireland/Nigeria must rely on location-targeted Diary/Live missions if available.
- [x] Recorded no public country allowlist; Ireland is live signup check and Nigeria remains conditional on PayPal partner receiving support.
- [x] Added the public `dscout` record, matching audit row, queue status and full source note; updated README count to 37.
- Stage 2 disposition count: 29/42 (69%); 12 existing-listing overlaps, five holds and twelve verified publications. Programme completion recalculated to 25.4%.
- Official sources: https://dscoutparticipants.zendesk.com/hc/en-us/articles/35732418761108-Create-a-Scout-account ; https://dscoutparticipants.zendesk.com/hc/en-us/articles/35730442464660-Receiving-your-reward ; https://dscoutparticipants.zendesk.com/hc/en-us/articles/35669655437460-Participating-in-Express-missions ; https://dscout.pactsafe.io/versions/5a15e28f76f1174d6a6e94b2.pdf.


### 19 December 2026 — Test IO verified and published (Stage 2)
- [x] Confirmed Ireland and Nigeria both appear in Cirro's 22 Sep 2026 payout country table with bank transfer and PayPal supported.
- [x] Ireland local bank transfer is marked free; Nigeria bank transfer is not free, with US$10–US$25 fee, Test IO covering US$3 and tester paying US$7–US$22.
- [x] Verified US$25 minimum payout threshold; bank transfer cycles on 11th and 26th; PayPal monthly from 11th; USD payments and local-currency conversion.
- [x] Verified 18+ account requirement, tax form review and account activation; no application/training fees.
- [x] Added the public `testio` record, matching audit row, queue status and full source note; updated README count to 38.
- Stage 2 disposition count: 30/42 (71.4%); 12 existing-listing overlaps, five holds and thirteen verified publications. Programme completion recalculated to 25.7%.
- Official sources: https://intercom.help/cirro-freelancer-community/en/articles/8541675-countries-supported-per-payment-method ; https://intercom.help/cirro-freelancer-community/en/articles/8537913-payout-options ; https://intercom.help/cirro-freelancer-community/en/articles/6726283-payment-process ; https://cirro.io/terms.


### 19 December 2026 — Userfeel verified and published (Stage 2)
- [x] Verified age 18+, unpaid qualification test, device/microphone requirements and US$3–US$30 reward schedule.
- [x] Confirmed approved rewards reach the Userfeel Wallet in about one week; current FAQ lists PayPal or bank transfer in specific countries.
- [x] Recorded no public full country list, no universal withdrawal minimum and no country-specific fee table; Ireland and Nigeria remain live checks.
- [x] Recorded Nigeria PayPal receiving as conditional via local partner and retained safety warning not to use real payment credentials or sensitive personal data in tests.
- [x] Added the public `userfeel` record, matching audit row, queue status and full source note; updated README count to 39.
- Stage 2 disposition count: 31/42 (73.8%); 12 existing-listing overlaps, five holds and fourteen verified publications. Programme completion recalculated to 26.1%.
- Official sources: https://www.userfeel.com/tester-faq ; https://www.userfeel.com/faq ; https://www.userfeel.com/userfeel-tester-panel ; https://www.userfeel.com/terms.


### 19 December 2026 — Queue reconciliation and denominator correction
- During the final cross-check, CR-001 and CR-002 were found to refer to YouTube Partner Programme and TikTok creator monetisation, not KDP and IngramSpark. Their statuses have been restored to `discovery-lead`; neither platform is claimed as audited or published.
- KDP, IngramSpark and PlaybookUX were valid verified catalogue additions but were not present in the original 40-lead queue. Three explicit queue rows (CR-004, CR-005 and TE-006) have now been added, bringing the queue to 43 leads.
- The 43-lead queue now reconciles to 12 existing-listing overlaps, five holds and fifteen verified publications = 32 dispositions. Current Stage 2 completion is 32/43 = 74.4%; weighted programme completion is 26.2%.
- Public catalogue and audit register both reconcile to 40 unique records. README count corrected to 40.
- Historical Stage 2 disposition percentages after KDP have been recalculated using the expanded denominator; no public listing is being counted as a disposition for the wrong lead.


### 19 December 2026 — IngramSpark queue reconciliation entry
- [x] IngramSpark added as new verified lead CR-005 rather than reusing CR-002, which is TikTok creator monetisation.
- Stage 2 disposition count at this point: 21/42 (50%); 12 existing-listing overlaps, three holds and six verified publications. Programme completion: 22.5%.

### 19 December 2026 — PlaybookUX queue reconciliation entry
- [x] PlaybookUX added as new verified lead TE-006 rather than reusing an existing queue ID.
- Stage 2 disposition count at this point: 32/43 (74.4%); 12 existing-listing overlaps, five holds and fifteen verified publications. Programme completion: 26.2%.


### 19 December 2026 — YouTube Partner Programme discovery (CR-001)
- [x] Rechecked YouTube's official expanded YPP country list: Ireland, Nigeria, United Kingdom, United States, India and South Africa are included.
- [x] Distinguished the 500-subscriber / 3 uploads / 3,000 watch hours or 3m Shorts views route (earlier fan-funding and Shopping features) from the current full ad/Premium revenue threshold of 1,000 subscribers plus 4,000 watch hours or 10m Shorts views.
- [x] Recorded YouTube's announced 1 February 2027 change: new ad/Premium applicants will need 1,000 subscribers plus 8,000 watch hours or 20m Shorts views. The 500-subscriber fan-funding/Shopping route remains unchanged.
- [x] Checked Google's current AdSense for YouTube payment table: Ireland supports EFT/wire; Nigeria supports wire/check. Currency thresholds are €70 (EUR) and $100 (USD); actual Nigeria payment currency must be confirmed in the user's own payments profile.
- [x] Reviewed channel monetisation policy: original/authentic value required; repetitive, mass-produced or minimally transformed reused/AI-template content can fail review. No earnings estimate or guaranteed income claim added.
- [x] Added public catalogue record, audit row, discovery disposition and source note.
- Official sources: https://support.google.com/youtube/answer/13429240 ; https://support.google.com/youtube/answer/72857 ; https://support.google.com/youtube/answer/12843009 ; https://support.google.com/adsense/answer/1714397 ; https://support.google.com/adsense/answer/1709871 ; https://support.google.com/youtube/answer/1311392.
- Stage 2 now has 33/43 documented dispositions (76.7%). The public catalogue and audit register each contain 42 records. The next open queue lead is CR-002 TikTok creator monetisation; it remains unpublished pending country-specific official evidence.


### 19 December 2026 — TikTok creator monetisation discovery (CR-002)
- [x] Separated Creator Rewards, TikTok Shop affiliate, TikTok One brand collaborations, and LIVE Gifts/subscriptions as distinct earning models.
- [x] Creator Rewards country review: TikTok Creator Academy's listed markets are US, UK, Germany, Japan, South Korea, France, Mexico and Brazil. Ireland, Nigeria, India and South Africa are not on the list. Recorded standard 18+, personal-account, 10,000-follower and 100,000-view requirements, plus original videos of at least one minute.
- [x] TikTok Shop market review: among CICAN's six focus markets, Ireland, UK and US are listed; Nigeria, India and South Africa are not in the current market list.
- [x] Ireland Shop affiliate review: EU creator policy updated 3 September 2026 sets 500 followers, 18+, same-Member-State account registration/access and compliance requirements. Some new creators enter a 30-day pilot with limited shoppable content and graduation criteria.
- [x] Ireland affiliate payout rules: beneficiary-name verification, KYC and local bank account; no universal commission rate or income estimate published.
- [x] TikTok One criteria recorded with regional variation and account-level eligibility check. LIVE Gifts/subscriptions remain account/location checks, not guaranteed market access.
- [x] Added public catalogue record, matching audit row, queue disposition and full research note. No VPN, false-location or purchased-account workaround recommended.
- Official sources: https://ads.tiktok.com/resources/help/article/tiktok-shopping-and-showcase?lang=en ; https://seller-ie.tiktok.com/university/essay?default_language=en-GB&identity=1&knowledge_id=747894062696212 ; https://seller-ie.tiktok.com/university/essay?from=feature_guide&identity=1&knowledge_id=6600445774907168&role=2 ; https://support.tiktok.com/en/business-and-creator/tiktok-one/tiktok-one-eligibility ; https://newsroom.tiktok.com/empowering-creators-and-fostering-communities-with-the-expanded-subscription-feature?lang=en ; https://www.tiktok.com/creator-academy/en/article/creator-rewards-program.
- Stage 2 disposition count: 34/43 (79.1%); catalogue and audit register each contain 42 unique records. Programme completion: 26.9%.


### 19 December 2026 — TranscribeMe discovery (LA-003) and queue correction
- [x] Reconciled the current queue: CR-001 YouTube Partner Programme and CR-002 TikTok creator monetisation are both marked verified-published; the earlier progress note saying they were still discovery leads was stale and is superseded by the queue and published records.
- [x] Confirmed LA-003 TranscribeMe is the next open lead and researched its official freelancer page and crowd-worker terms.
- [x] Verified the worldwide signup claim, computer/internet requirement, PayPal setup and entrance exam; terms require age 18+ and independent-contractor status.
- [x] Recorded advertised US$15–22 per audio hour without presenting it as an hourly wage or guaranteed earnings.
- [x] Checked current terms: quality review before payment, unpaid rejected work, changeable rates/threshold, PayPal payments, no published numeric minimum or fixed payout schedule, confidentiality and prohibition on AI assistance.
- [x] Cross-checked PayPal's current country payout table: Ireland, UK, US and South Africa can send/receive/withdraw; India can receive/withdraw but not domestic payments; Nigeria requires a local partner bank to receive, and compatibility with TranscribeMe is not confirmed.
- [x] Added the public card, source note, catalogue audit row and queue disposition. No unsupported weekly payout or US$10 minimum claims added.
- Official sources: https://www.transcribeme.com/freelancers/ ; https://www.transcribeme.com/terms-of-service-crowd/ ; https://developer.paypal.com/payouts/supported-features/ ; https://securepayments.paypal.com/in/cshelp/article/can-i-use-paypal-to-receive-payments-from-indian-customers-help1049 ; https://www.paypal.com/za/cshelp/article/what-is-the-third-party-partner-service--help1010.
- Current Stage 2 dispositions: 35/43 (81.4%). The public catalogue and audit register each contain 43 unique opportunity records. Weighted programme completion: 27.3%.
- Next unprocessed queue lead: LA-004 — SpeechOcean.


### 19 December 2026 — SpeechOcean research (LA-004)
- [x] Confirmed SpeechOcean is a genuine speech-data and language-services provider, with company materials describing speech collection, transcription, annotation, validation and multilingual datasets.
- [x] Checked current public recruitment evidence. No generally accessible official contributor application route, current open projects, six-country eligibility policy or current payment terms could be verified.
- [x] Reviewed a historical Freelancer.com voice-recording listing: it is marked completed, was posted about five years ago, advertised US$50 for a two-hour session, and had narrow US-born / specified-region eligibility. It is not evidence of current pay or broad global eligibility.
- [x] Decision: hold LA-004; do not publish a public opportunity card until a current official project/application route and country/payment terms can be verified.
- [x] Added research note at `research/discovery-notes/speechocean.md`; queue disposition updated. Public catalogue and audit remain at 43 records because this lead did not pass the publication gate.
- Sources: https://speechocean.wordpress.com/about-us/ ; https://en.speechocean.com/ ; https://www.freelancer.ie/projects/english-us/paid-remote-hour-voice-recording ; https://services.isca-speech.org/iscapad/iscapad.php?back=p%2C323&id=31831&module=article ; https://www.isca-archive.org/interspeech_2021/zhang21x_interspeech.pdf.
- Current Stage 2 dispositions: 36/43 (83.7%). Public catalogue and audit register remain 43 unique opportunity records. Weighted programme completion: 27.6%.
- Next unprocessed queue lead: FR-001 — Contra independent work marketplace.


### 19 December 2026 — Contra research (FR-001)
- [x] Verified Contra's marketplace model and current Terms: independent business use; age 18+ or local age of majority; accurate identity/location; no employment or income guarantee.
- [x] Checked the "commission-free" claim against the official fee table. Free plan platform fees are US$15 for payments/projects US$1–499 and US$29 for US$500+; Pro costs US$29/month or US$199/year and waives platform fees. Processor and FX fees remain.
- [x] Verified payout options: local bank, PayPal, Payoneer, USDC; debit card is US-only. Contra states 180+ supported payout countries but method availability depends on the country selected in the verified Wallet.
- [x] Recorded six-market details only where supported by the official fee table: Ireland SEPA EUR US$1; UK GBP US$0.50; US ACH US$0 / US$0.75 depending US-person status; India INR US$1.25. South Africa and Nigeria are not itemised in the reviewed local-bank table; country-specific wallet methods must be checked.
- [x] Recorded payout costs and timing: PayPal 2%; Payoneer US$3 + 1–2% with some country-specific exceptions; USD-to-local FX; standard 4-day safety clearance plus provider timeline; client ACH/SEPA settlement delays.
- [x] Added public card, source note, catalogue audit row and queue disposition.
- Sources: https://contra.com/commission-free ; https://help.contra.com/en/articles/10008642-payouts ; https://client-help.contra.com/en/articles/9708244-payout-options-for-contractors ; https://help.contra.com/en/articles/9322934-fees-overview ; https://contra.com/policies/terms ; https://help.contra.com/en/articles/9322950-your-contra-wallet ; https://help.contra.com/en/articles/9322955-how-to-verify-your-identity-on-contra.
- Current Stage 2 dispositions: 37/43 (86.0%). Public catalogue and audit register each contain 44 unique opportunity records. Weighted programme completion: 28.0%.
- Next unprocessed queue lead: FR-002 — Freelancer.com marketplace.

### 19 December 2026 — Freelancer.com discovery (FR-002)
- [x] Confirmed Freelancer.com is a freelance marketplace, not an employer; its FAQ says the platform provides a system to find work and does not provide work itself.
- [x] Verified current fees: 10% or US$5 minimum for fixed-price projects and contest prizes; 10% on hourly payments; 15% for Preferred Freelancer Recruiter projects.
- [x] Verified six free bids per month for free members. The US$20 available balance requirement applies only to some projects (for example higher-risk projects), not every bid; risk-based higher balances may be set.
- [x] Verified withdrawal charges and minimums: US$1 for PayPal/Skrill/Express Withdrawal, US$25 for international wire; most methods require US$50 minimum after fees, while wire requires US$500. First withdrawal is delayed 15 days; KYC may be required.
- [x] Checked the Express Withdrawal country list: Ireland, India and the United States are listed among the six focus markets. United Kingdom, Nigeria and South Africa are not listed for Express Withdrawal; other methods may still be available and must be checked in the user's account.
- [x] Verified age terms: under-16 use is prohibited; users must be legally capable of contracting; 16–17-year-olds may use an adult's account with permission, subject to local law.
- [x] Verified Milestone Payments are the recommended protection and provide access to dispute resolution; direct Transfer Funds payments do not.
- [x] Added the public Freelancer.com card, detailed research note, audit row and queue disposition.
- Sources: https://www.freelancer.com/feesandcharges ; https://www.freelancer.com/support/payments/how-to-withdraw-funds ; https://www.freelancer.com/support/freelancer/payments/withdrawal-methods ; https://www.freelancer.com/faq/view.php ; https://www.freelancer.com/about/terms ; https://www.freelancer.com/support/payments/how-do-i-get-paid ; https://www.freelancer.com/support/General/communicating-or-paying-outside-freelancer-com.
- Current Stage 2 dispositions: 38/43 (88.4%). Public catalogue and audit register each contain 45 unique opportunity records. Weighted programme completion: 28.4%.
- Next unprocessed queue lead: FR-003 — PeoplePerHour marketplace.

### 19 December 2026 — PeoplePerHour discovery (FR-003)
- [x] Confirmed PeoplePerHour is a freelance marketplace, not employment; new freelancers must apply and choose a paid access subscription before selling.
- [x] Verified current Manual (last updated 18 Dec 2026) and Terms (last modified 14 Dec 2026): PPH Basic and TopAccess are 12-month paid subscriptions; fees are shown at sign-up and are non-refundable except where required by law. A subscription does not guarantee application approval or work.
- [x] Reconciled service fee tiers per buyer's lifetime billing: 20% below £250 / US$350 / €300; 7.5% up to £5,000 / US$7,000 / €6,000; 3.5% above. Proposal-credit allowances are subscription-based; extra credits can be purchased.
- [x] Verified local bank payout markets: Ireland (EUR SEPA), UK (GBP), US (USD ACH), India (INR) and South Africa (ZAR). Nigeria is not listed in the local-currency bank table and is explicitly designated slow-to-pay for international bank transfers.
- [x] Recorded published withdrawal fees, including UK bank and US ACH free; SEPA/local-currency fees; India and international bank fees; PayPal 1.9%; Payoneer £2 / US$3 / €2.50.
- [x] Verified clearing periods of 14, 7 or 3 calendar days based on recent paid invoices, plus up to 2 working days processing. International transfers to slow-to-pay countries can take a week to a month.
- [x] Checked current public Terms and Manual: no numerical minimum freelancer age was stated in the reviewed materials, so the public card does not invent an age rule.
- [x] Added public card, detailed source note, catalogue audit row and queue disposition, with paid-access and country-payout caveats.
- Sources: https://www.peopleperhour.com/static/manual ; https://www.peopleperhour.com/terms.php ; https://support.peopleperhour.com/hc/en-us/articles/205218447-Withdrawing-Money ; https://support.peopleperhour.com/hc/en-us/articles/205218337-Freelancer-commission-fees ; https://support.peopleperhour.com/hc/en-us/articles/17826151118097-What-is-Escrow-and-how-is-it-used ; https://support.peopleperhour.com/hc/en-us/articles/205218217-Money-Protection-Guarantee.
- Current Stage 2 dispositions: 39/43 (90.7%). Public catalogue and audit register each contain 46 unique opportunity records. Weighted programme completion: 28.8%.
- Next unprocessed queue lead: check queue for next discovery lead.

### 19 December 2026 — Preply tutor marketplace discovery (ED-001)
- [x] Verified Preply tutor applications require age 18+; profiles are free, but application review and approval are required. Current help states up to 5 business days for review; the marketing page says 3 business days, so the public card uses the conservative help-centre timeframe.
- [x] Verified the commission model: 100% of each new student's trial lesson; 33%–18% on subsequent lessons depending on cumulative completed teaching hours.
- [x] Verified current payout methods: Wise-powered bank transfer, Wise, PayPal, Payoneer and Skrill, with availability and account requirements varying by country.
- [x] Confirmed bank transfer country list includes Ireland, United Kingdom, United States, India and South Africa. Nigeria is not listed for bank transfer; NGN is not a supported Wise payout currency in Preply's current withdrawal help.
- [x] Recorded withdrawal minimums and fees: bank transfer US$10 minimum; Wise US$10 minimum and average 0.6% cross-currency; PayPal 2% up to US$20/no minimum; Skrill 1%; Payoneer account US$20 + US$1 and legacy-only direct bank transfer US$23 + US$3.
- [x] Verified lesson earnings confirmation: about 15 minutes after lessons in Preply Classroom or 72 hours after lessons outside it unless the student confirms sooner.
- [x] Recorded independent-contractor tax responsibility and avoided earnings guarantees.
- [x] Added public card, detailed research note, audit row and queue disposition.
- Sources: https://preply.com/en/teach ; https://help.preply.com/en/articles/4175138-register-to-teach-on-preply ; https://help.preply.com/en/articles/4171383-preply-commission-model ; https://help.preply.com/en/articles/15083120-how-to-withdraw-your-earnings ; https://help.preply.com/en/articles/4171348-when-and-how-you-get-paid-for-lessons ; https://help.preply.com/en/articles/6246414-how-to-pay-taxes-if-you-re-a-tutor-on-preply ; https://termsofuse.preply.com/terms_of_use/en_TermsOfService.pdf.
- Current Stage 2 dispositions: 40/43 (93.0%). Public catalogue and audit register each contain 47 unique opportunity records. Weighted programme completion: 29.2%.
- Next unprocessed queue lead: italki teacher marketplace.

### 19 December 2026 — italki research hold (ED-002)
- [x] Confirmed italki is a teacher marketplace through a Payoneer company spotlight dated 27 Aug 2026.
- [x] Reviewed current discovery material indicating upcoming Terms and Teacher/Payment Policy changes around 20–21 Dec 2026, including a reported platform service fee and revised payment-processing structure.
- [x] Attempted to retrieve the official Teacher Policy, Payment Policy and teacher application pages; these endpoints were inaccessible in this review.
- [x] Determined older teacher handbooks and third-party summaries are not sufficient to publish current commissions, payout fees or country availability while the new terms are about to take effect.
- [x] Decision: hold ED-002, do not add a public card. Created research note at research/discovery-notes/italki-hold.md and updated the discovery queue.
- Sources reviewed: https://www.payoneer.com/resources/business/company-spotlight-italki/ ; https://www.italki.com/instructorterms ; https://www.italki.com/paymentterms ; https://www.italki.com/en/teach ; https://premiertefl.com/blogs/posts/teaching-on-italki ; https://www.tostracker.app/document/italki-2.
- Current Stage 2 dispositions: 41/43 (95.3%). Public catalogue and audit register remain at 47 unique opportunity records. Weighted programme completion: 29.6%.
- Next unprocessed queue lead: Printful creator and seller model.

### 19 December 2026 — Printful print-on-demand discovery (EC-001)
- [x] Confirmed Printful is a print-on-demand production/fulfillment provider, not a marketplace that supplies customers or guarantees income.
- [x] Verified free plan, per-order fulfillment charges and current Growth pricing (US$24.99/month; up to 33% product discount; free at US$12,000 annual sales).
- [x] Separated two payment models: connected-store customer payments go to the seller through the store/payment provider while Printful separately charges fulfillment; Quick Stores is a separate US-only direct storefront.
- [x] Verified Quick Stores requires US tax residence, US customer delivery, Stripe onboarding and a US$25 monthly delivered-order profit threshold for payout; smaller balances roll over.
- [x] Checked six-market caveats: connected-store and payment-provider eligibility must be verified per country; Nigeria is not guaranteed. Quick Stores is not available outside US tax-resident sellers.
- [x] Documented product, shipping, tax and optional costs, as well as seller working-capital risk.
- [x] Added public card, detailed research note, audit row and queue disposition.
- Sources: https://www.printful.com/pricing ; https://help.printful.com/hc/en-us/articles/50261163157905-How-much-does-Printful-cost ; https://help.printful.com/hc/en-us/articles/50264607936785-How-does-the-Printful-billing-system-work ; https://help.printful.com/hc/en-us/articles/50262099109777-How-does-Printful-s-product-pricing-work ; https://help.printful.com/hc/en-us/articles/50262145635601-How-do-I-accept-payments-for-my-orders ; https://help.printful.com/hc/en-us/articles/50260105614481-Can-I-use-Printful-in-my-country ; https://help.printful.com/hc/en-us/articles/50265219092753-Which-countries-apply-to-which-Printful-shipping-regions ; https://help.printful.com/hc/en-us/articles/50265737247889-Is-Quick-Stores-available-in-my-area ; https://help.printful.com/hc/en-us/articles/50265765622417-How-do-I-get-paid-with-Quick-Stores ; https://help.printful.com/hc/en-us/articles/50265762991505-Is-there-a-minimum-Quick-Stores-order-payout.
- Current Stage 2 dispositions: 42/43 (97.7%). Public catalogue and audit register each contain 48 unique opportunity records. Weighted programme completion: 30.0%.
- Next unprocessed queue lead: Redbubble artist marketplace.

### 19 December 2026 — Redbubble artist marketplace discovery (EC-002)
- [x] Verified Redbubble is an artist marketplace/print-on-demand model, not employment; artists earn a margin only when products ship.
- [x] Verified artist setup requires at least five public designs, at least one enabled product per design, profile and payment details, phone verification and tier classification; shop may remain private during classification for up to five business days.
- [x] Verified 18+ minimum age and original/licensed artwork requirement.
- [x] Verified current account fees: Standard 50% platform fee, Premium 20%, Pro 0%; Standard/Premium also face 50% excess-markup fee on earnings where product markup exceeds 20%; total fees capped at $150/150€/£150 per payment period.
- [x] Verified payment threshold is $10/£10/€10 after applicable fees; monthly payments begin processing at the start of the month and should arrive by the 15th; only shipped orders count.
- [x] Verified payout method matrix: direct bank only in US/UK/Australia; all other countries use PayPal; Payoneer not supported. Ireland, India and South Africa are PayPal-only on Redbubble. Nigeria requires a licensed local PayPal partner; Redbubble does not confirm partner-linked account compatibility.
- [x] Added public card, detailed research note, audit row and queue disposition with prominent fee and payout caveats.
- Sources: https://help.redbubble.com/hc/en-us/articles/202982175-How-do-I-set-up-an-Artist-Account-on-Redbubble ; https://help.redbubble.com/hc/en-us/articles/50883521761044-Can-anyone-sell-on-Redbubble ; https://help.redbubble.com/hc/en-us/articles/201761545-Redbubble-User-Policies ; https://help.redbubble.com/hc/en-us/articles/50959863016724-How-does-my-Account-Tier-determine-my-account-fees ; https://help.redbubble.com/hc/en-us/articles/50959535480212-How-does-the-excess-markup-fee-get-calculated ; https://help.redbubble.com/hc/en-us/articles/50960130992916-What-account-fees-exist-on-Redbubble ; https://help.redbubble.com/hc/en-us/articles/202270799-How-is-my-payment-calculated ; https://help.redbubble.com/hc/en-us/articles/360027407652-What-is-the-Artist-Payment-Threshold ; https://help.redbubble.com/hc/en-us/articles/360048785172-What-if-I-don-t-have-a-PayPal-Account ; https://help.redbubble.com/hc/en-us/articles/53472342863380-How-do-I-verify-my-PayPal-account ; https://developer.paypal.com/payouts/supported-features ; https://www.paypal.com/ng/cshelp/article/what-is-the-third-party-partner-service--help1010.
- Current Stage 2 dispositions: 43/43 (100%). Public catalogue and audit register each contain 49 unique opportunity records. Weighted programme completion: 30.4%.
- Stage 2 discovery queue is fully dispositioned. Next phase: Stage 3 — systematic quality and payout-eligibility audits across all published listings, starting with the highest-risk country/fee claims.

### 19 December 2026 — Stage 3 audit framework and UserTesting review
- [x] Created research/stage3-audit-queue.csv with one row for each of the 49 published listings, including audit risk band, country eligibility, fees/payouts and source-freshness checks.
- [x] Marked seven recently researched listings as reviewed: Prolific, Contra, Freelancer.com, PeoplePerHour, Preply, Printful and Redbubble.
- [x] Completed a fresh official-source Stage 3 review of UserTesting. Ireland, India, South Africa, UK and US are included in current experience-country lists; Nigeria is explicitly excluded. Confirmed age 18+, English/French/German fluency, unpaid practice test, verified PayPal only, USD payments 14 days after completion, no minimum payout, and device requirements including Chromebook exclusion.
- [x] Added research/stage3-audit-notes/usertesting.md and marked UserTesting complete in the Stage 3 queue.
- Current Stage 2: 43/43 discovery leads dispositioned (100%).
- Stage 3: 8/49 listings reviewed (16.3%); 41 remain pending.
- Next Stage 3 audit: User Interviews (userinterviews), priority 2.

### 19 December 2026 — Stage 3 audits: User Interviews and Triaba
- [x] User Interviews: rechecked the current 34-country participant list, Participant Terms, mobile verification, researcher selection and incentive routes. Confirmed IE/UK/US/IN/ZA supported, NG excluded; age 18+ or 16–17 with guardian consent. User Interviews-distributed Recruit incentives are gift cards and their narrower payout country list excludes Ireland; researcher-paid incentives vary by study. Added stage3-audit-notes/user-interviews.md.
- [x] Triaba: rechecked provider panel list and country-specific payment pages. All six focus markets appear in the provider-facing panel list. IE/UK/US/ZA/NG local payment pages reviewed; India payment method not verified. Identified IE and NG payout threshold conflicts across official pages and retained live account Rewards screen as final authority. Age 15+ is only confirmed in older IE/NG terms, not generalized across all markets. Updated catalogue card and audit register; added stage3-audit-notes/triaba.md.
- Stage 3: 10/49 listings reviewed (20.4%); 39 remain pending.
- Next Stage 3 audit: Userlytics (userlytics), priority 3.

### 19 December 2026 — Stage 3 audits: Userlytics
- [x] Rechecked current Userlytics tester-country help: PayPal is the only method and there is no fixed public country list; participation is tied to PayPal-supported countries. Ireland route remains verified; Nigeria is not specifically confirmed because its PayPal receive route depends on a local partner.
- [x] Reconciled signup age (16+) with September 2026 Tester Terms requiring legal capacity or parental approval.
- [x] Verified advertised US$10–US$50 per study is a marketing range, not guaranteed pay or volume. Normal payment schedule is fortnightly after approximately 15 days; terms allow up to 30 days.
- [x] Confirmed prominent data-rights risk: Userlytics takes full exclusive copyright ownership of test content/recordings and may use test data for AI/ML training; recordings may include screen, voice and webcam.
- [x] Added research/stage3-audit-notes/userlytics.md and marked the Stage 3 row reviewed with PayPal-country caveats.
- Stage 3: 11/49 listings reviewed (22.4%); 38 remain pending.
- Next Stage 3 audit: Prime Opinion (primeopinion), priority 4.

### 19 December 2026 — Stage 3 audits: Prime Opinion
- [x] Verified Prime Opinion's 3 Nov 2026 country list includes all six focus markets: Ireland, Nigeria, UK, US, India and South Africa.
- [x] Verified 18+ minimum age, free signup, 1,000 points = US$1 and first cashout 5,000 points / US$5 equivalent; subsequent reward minimums vary.
- [x] Verified rewards methods are country/account-specific and the logged-in Rewards screen is authoritative. US-facing cash methods must not be promised to other markets. Ireland local page lists PayPal, PayPal International, Revolut, gift cards, prepaid Visa and donations; other country menus require live checks.
- [x] Recorded instant cash-out claims subject to email confirmation/fraud review, pending offer/game verification up to seven business days, screen-out reward uncertainty and marketing-claim caveats.
- [x] Updated the catalogue card and audit register; added research/stage3-audit-notes/prime-opinion.md and marked the Stage 3 queue row reviewed.
- Stage 3: 12/49 listings reviewed (24.5%); 37 remain pending.
- Next Stage 3 audit: Gumroad (gumroad), priority 4.

### 19 December 2026 — Stage 3 audits: Gumroad
- [x] Rechecked current pricing and detailed fee help. Direct sales are 10% + US$0.50 plus card processing 2.9% + US$0.30; Discover sales are 30% including processing; no monthly fee.
- [x] Confirmed six focus-market payout routes: Ireland EUR, UK GBP, US USD, Nigeria NGN, South Africa ZAR bank payouts. India appears in bank table but India-based accounts created now cannot set up bank payouts and must use PayPal.
- [x] Verified standard US$100 payout minimum, 7-day hold on standard weekly/monthly/quarterly payouts, bank processing 2–7 business days, PayPal 2% fee and 1–3 business days, and first account review may take 1–3 weeks.
- [x] Verified age/payout rules: sellers may create accounts from 13, but 13–17 payout guardian route is currently US-only; all other five focus markets require 18+ to receive payouts.
- [x] Added India checkout-versus-payout distinction, local-currency payout days, country-change unpaid-balance risk, and no Payoneer/Wise/wire.
- [x] Updated catalogue card and audit register; added research/stage3-audit-notes/gumroad.md and marked the Stage 3 row reviewed.
- Stage 3: 13/49 listings reviewed (26.5%); 36 remain pending.
- Next Stage 3 audit: Freecash (freecash), priority 5.

### 19 December 2026 — Stage 3 audits: Freecash
- [x] Verified current Terms: platform use is 16+ subject to legal capacity; surveys are restricted to 18+; one account per person and household.
- [x] Verified official PayPal cashout country list includes all six focus markets: Ireland, Nigeria, UK, US, South Africa and India. Ireland is also on the SEPA bank-transfer list; no other focus-market bank route is promised without account-level confirmation.
- [x] Verified first withdrawal generally requires US$25 but can vary by region, plus email and ID/selfie verification. Subsequent PayPal withdrawals generally start at US$5.
- [x] Verified 5% withdrawal fee on PayPal/Venmo/Visa/bank methods, plus US$1 fixed fee on PayPal $5/$10/$20 cashouts; gift cards have no fee. Most PayPal cashouts use Tremendous claim links.
- [x] Recorded sensitive-category survey consent requirements and external survey-provider data-controller caveat.
- [x] Updated catalogue country note, audit record and Stage 3 queue; added research/stage3-audit-notes/freecash.md.
- Stage 3: 14/49 listings reviewed (28.6%); 35 remain pending.
- Next Stage 3 audit: Ko-fi (kofi), priority 5.

### 19 December 2026 — Stage 3 audits: Ko-fi
- [x] Verified current fee model: Free mode 0% on one-time tips and 5% on shop/memberships/monthly tips/commissions; Standard default 5% on all payment types; Gold US$12/month for 0% Ko-fi service fee. Processor fees remain extra.
- [x] Confirmed direct PayPal/Stripe payments, no Ko-fi-held balance, no minimum and no Ko-fi payout schedule; Stripe first payout typically 7–14 days.
- [x] Audited all six provider markets: IE/UK/US/ZA have supported provider routes; India PayPal receive/withdraw only and Stripe invite-only; Nigeria not on PayPal's current payout list and Ko-fi does not confirm its Stripe Extended Network integration. Marked Nigeria unverified rather than claiming support.
- [x] Verified 18+ terms, page currency limits (EUR/GBP/USD etc.; no INR/ZAR/NGN) and creator responsibility for merchant obligations, tax, delivery, refunds and disputes.
- [x] Updated Ko-fi card and audit record; added research/stage3-audit-notes/ko-fi.md and marked the Stage 3 queue row reviewed.
- Stage 3: 15/49 listings reviewed (30.6%); 34 remain pending.
- Next Stage 3 audit: Clickworker (clickworker), priority 6.

### 19 December 2026 — Stage 3 audits: Clickworker
- [x] Rechecked current country registration policy: registration can be paused where worker supply is sufficient or work is scarce. User must select true residence and check the Payment details screen before working; do not register if no payment method is available.
- [x] Verified current payout methods and minimums: PayPal €10; SEPA €10 (EU); Payoneer €/$20; non-EU direct bank €20; US ACH $10; AirTM/eWallet often €/$10. Availability is account/country-specific.
- [x] Verified fees: PayPal 2%; SEPA €0.18; AirTM 1%; Payoneer €2.50 local-currency or €12 euro-account transfer (with higher minimum); ACH no platform fee; eWallet provider fees may apply.
- [x] Reconciled weekly bill runs (Wednesday–Friday), task clearing 7–30 days and UHRS 39 days; EU TIN and US SSN/W-9 requirements.
- [x] Kept 18+ requirement from the account agreement but flagged that the official agreement PDF could not be opened during this review; recheck at signup.
- [x] Updated card, audit register, Stage 3 queue and added research/stage3-audit-notes/clickworker.md.
- Stage 3: 16/49 listings reviewed (32.7%); 33 remain pending.
- Next Stage 3 audit: Amazon Kindle Direct Publishing (KDP) (kdp), priority 6.

### 19 December 2026 — Stage 3 audits: Amazon KDP
- [x] Rechecked current KDP bank-location payment table and confirmed all six focus-market routes: Ireland EUR EFT, UK GBP/EUR EFT, US USD EFT, India INR EFT, South Africa ZAR EFT and Nigeria NGN wire only.
- [x] Verified EFT has no minimum threshold; Nigeria wire minimum is marketplace-specific (e.g. US$100 Amazon.com, £100 Amazon.co.uk, €100 EU marketplaces), with separate royalty accrual by marketplace.
- [x] Confirmed royalty payment timing about 60 days after month-end; Expanded Distribution about 90 days; direct deposit 1–5 business days (India 7–10), wire 5–10.
- [x] Added South Africa's annual Reserve Bank Purpose of Payment code requirement.
- [x] Rechecked royalty rates, printing/delivery cost deductions, tax interview/withholding, age/guardian publisher account and KDP Select 90-day digital exclusivity.
- [x] Updated catalogue country coverage and audit record; added research/stage3-audit-notes/kdp.md and marked the Stage 3 queue row reviewed.
- Stage 3: 17/49 listings reviewed (34.7%); 32 remain pending.
- Next Stage 3 audit: ySense (ysense), priority 7.

### 19 December 2026 — Stage 3 audits: ySense
- [x] Verified age rules: 13+ in the US, 16+ elsewhere, with local variation; under-18 users require parent/guardian approval under Terms.
- [x] Confirmed ySense does not publish a definitive current country list or six-market payout matrix; account registration and Cashout menu remain authoritative.
- [x] Verified USD balances, account-specific minimums (no universal amount published), PayPal/Payoneer/Skrill and region-dependent reward choices.
- [x] Confirmed up to two cashouts per day; standard processing up to 10 business days, new/first cashouts up to 15; Payoneer first-link process up to 3 working days; US/Canada postal verification for electronic cashouts.
- [x] Updated card with the two-cashouts-per-day and North America verification requirements; added research/stage3-audit-notes/ysense.md and marked the Stage 3 queue row reviewed.
- Stage 3: 18/49 listings reviewed (36.7%); 31 remain pending.
- Next Stage 3 audit: IngramSpark (ingramspark), priority 7.

### 19 December 2026 — Stage 3 audits: IngramSpark
- [x] Rechecked official payment table and expanded country coverage to all six focus markets.
- [x] Verified Ireland EUR BACS (€25), UK GBP BACS (no minimum), US USD ACH (no minimum; PayPal $30), and general USD PayPal ($30) for India/South Africa/Nigeria where no local bank route is listed. Nigeria's partner-linked PayPal compatibility remains unconfirmed.
- [x] Kept the official User Guide's revision date uncertainty visible; account-level payment settings are authoritative.
- [x] Verified 90-day-after-reporting-month payment, additional ebook retailer reporting lag, print wholesale less printing costs, ebook 85% net revenue, return chargebacks and negative-compensation risk.
- [x] Rechecked legal age of majority, free account/title setup, ISBN requirements, Global Connect and KDP Expanded Distribution conflict.
- [x] Updated card and audit register; added research/stage3-audit-notes/ingramspark.md and marked the Stage 3 row reviewed.
- Stage 3: 19/49 listings reviewed (38.8%); 30 remain pending.
- Next Stage 3 audit: AttaPoll (attapoll), priority 8.

### 19 December 2026 — Stage 3 audits: AttaPoll
- [x] Rechecked current Ireland help: PayPal and gift cards; exact payout methods and thresholds are displayed in-app and vary by country.
- [x] Confirmed the old 2022 ~$3 threshold is not a current guarantee. PayPal usually processes within minutes but can take up to 72 hours; India may require extra KYC for international payments.
- [x] Verified current Terms: age 13+ baseline subject to higher local rules; under-18 users require parent/guardian review and consent; payment account must be owned by user.
- [x] Added the £3 discretionary one-off below-threshold withdrawal fee, six-month no-activity forfeiture, partner verification, and precise-location/privacy caveats.
- [x] Updated card and audit register; added research/stage3-audit-notes/attapoll.md and marked the Stage 3 queue row reviewed.
- Stage 3: 20/49 listings reviewed (40.8%); 29 remain pending.
- Next Stage 3 audit: Patreon (patreon), priority 8.

### 19 December 2026 — Stage 3 audits: Patreon
- [x] Verified new creators publishing after 4 Aug 2025 pay the standard 10% platform fee plus processing, currency conversion, payout fees and applicable taxes; legacy plans are not available to new creators.
- [x] Confirmed local-currency bank payout routes in all six focus markets: Ireland EUR, UK GBP, India INR, Nigeria NGN, South Africa ZAR via Payoneer; US USD direct deposit via Stripe.
- [x] Corrected Ireland bank payout minimum: the current fee table lists €0.50 bank payout fee but no threshold; PayPal $10 and Payoneer Wallet $25 minimums are separate.
- [x] Verified payout fees, 5-day hold on first/new payout method, 1–5 days after initiation, monthly automatic payout on the 5th, web/Android 7-day pending and iOS 75-day pending; eligible iOS purchases may incur Apple's 30% App Store fee.
- [x] Updated card and audit register; added research/stage3-audit-notes/patreon.md and marked the Stage 3 queue row reviewed.
- Stage 3: 21/49 listings reviewed (42.9%); 28 remain pending.
- Next Stage 3 audit: Microworkers (microworkers), priority 9.

### 19 December 2026 — Stage 3 audits: Microworkers
- [x] Verified international membership; all six focus markets are within the general registration scope, while task supply remains location-targeted.
- [x] Confirmed 18+ in the linked Terms (effective 30 Aug 2013; old version date noted) and country of residence cannot be changed after signup.
- [x] Verified account verification before tasks (SMS, PayPal Connect, Skrill Connect or Airtm Connect), plus withdrawal KYC after US$1 earnings requiring government ID, selfie and selfie holding ID.
- [x] Verified 10% worker fee on every task rated Satisfied; published withdrawal minimums $9 AirTM/PayPal/Skrill/Onto, $10 Transpay, $20 Payoneer.
- [x] Distinguished withdrawal request availability (Mon–Fri) from payout processing runs (Wed/Sun); arrival timing not guaranteed.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/microworkers.md.
- Stage 3: 22/49 listings reviewed (44.9%); 27 remain pending.
- Next Stage 3 audit: Etsy (etsy), priority 9.

### 19 December 2026 — Stage 3 audits: Etsy
- [x] Verified current Etsy Payments eligibility: Ireland, UK, US, South Africa and India via Payoneer; Nigeria excluded.
- [x] Rechecked payment processing fees: IE 4%+€0.30; UK 4%+£0.20; US 3%+$0.25; India 5%+INR25; South Africa 4.5%+ZAR8, in addition to 6.5% transaction and US$0.20 listing fees.
- [x] Verified UK 0.48% and India 0.05% regulatory operating fees, 2.5% currency conversion, setup fee variability and India US$10 setup/GSTIN/Payoneer/international-only restrictions.
- [x] Corrected deposit minimums: EUR20, GBP15, USD25 and ZAR1500 daily; South Africa also has ZAR35 deposit minimum, ZAR1500 fee threshold and ZAR30 deposit fee.
- [x] Confirmed new seller funds generally eligible 14 days after sale, weekly Monday default, 1–5 business day bank transfer and 5-day hold after bank changes; age 18+ account owner/minor guardian rules.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/etsy.md.
- Stage 3: 23/49 listings reviewed (46.9%); 26 remain pending.
- Next Stage 3 audit: OneForma (oneforma), priority 10.

### 19 December 2026 — Stage 3 audits: OneForma
- [x] Rechecked global payout options: Payoneer, PayPal and Tipalti depending on country/account; connected status required before production work.
- [x] Verified $10 typical minimum, PayPal US$300 annual cap, Payoneer/Tipalti no platform cap, Tipalti $10 minimum.
- [x] Recorded official payment-cycle inconsistency: general Help Center says weekly/biweekly by project and 2–3 business days after cycle; Tipalti guide says monthly; Terms say payment info submitted by 25th paid around 10th following month. Project SOW/Earnings page is authoritative.
- [x] Rechecked live project snapshot: 30 projects, Ireland filter one project requiring Apple ID/iOS; no Nigeria listing at that snapshot, not treated as a permanent ban. Device compatibility explicitly recorded.
- [x] Verified 18+, identity and timed certifications, NDA/PII consent, Persona identity processing and contractor tax obligations.
- [x] Updated audit register and Stage 3 queue; added research/stage3-audit-notes/oneforma.md.
- Stage 3: 24/49 listings reviewed (49.0%); 25 remain pending.
- Next Stage 3 audit: Adobe Stock Contributor (adobestock), priority 10.

### 19 December 2026 — Stage 3 audits: Adobe Stock Contributor
- [x] Verified current payout rules: US$25 minimum royalties, 45 days since first sale, verified email/phone, linked PayPal/Payoneer/Skrill, and typical 7–10 business-day provider transfer.
- [x] Confirmed provider scope: PayPal listed globally; Payoneer outside US and specifically required in South Africa; Skrill available in most countries. Exact provider eligibility must be checked in the Contributor Portal; Nigeria's PayPal partner route is not confirmed by Adobe.
- [x] Rechecked royalty rates: 33% non-video and 35% video on net license price, not fixed download earnings.
- [x] Verified 18+ and sole content ownership, release requirements, tax form/possible 30% withholding, Ireland treaty relief and Nigeria non-treaty position.
- [x] Confirmed Adobe Stock content has no opt-out from Firefly/AI training use; retained prominently.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/adobe-stock.md.
- Stage 3: 25/49 listings reviewed (51.0%); 24 remain pending.
- Next Stage 3 audit: Outlier (outlier), priority 11.

### 19 December 2026 — Stage 3 audits: Outlier
- [x] Verified the permitted-work list effective 15 Jul 2026 includes Ireland, UK, US, India and South Africa; Nigeria is absent. Project-specific location restrictions can be stricter.
- [x] Confirmed 18+ or local age of majority, accurate residence, one account, local ID/mobile, resume, LinkedIn and project skill screening.
- [x] Verified weekly Tuesday payments for work completed previous Tuesday–Monday UTC via PayPal, AirTM or ACH; project-specific hourly/per-task rates shown before work; no universal payout minimum confirmed.
- [x] Recorded contractor status, own equipment/internet/tax responsibility, payment investigations/possible forfeiture and no guaranteed task supply.
- [x] Confirmed Persona identity verification may collect ID, selfies and video/audio that may be biometric/sensitive, with retention up to two years after last interaction.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/outlier.md.
- Stage 3: 26/49 listings reviewed (53.1%); 23 remain pending.
- Next Stage 3 audit: Shutterstock Contributor (shutterstock), priority 11.

### 19 December 2026 — Stage 3 audits: Shutterstock Contributor
- [x] Verified age 18+, sole rights ownership and release requirements; AI-generated content is not accepted.
- [x] Confirmed payout methods PayPal, Payoneer and Skrill only; no direct bank, wire or cheque. Provider availability varies by country and no complete country matrix is published.
- [x] Verified configurable US$25–US$2,000 minimum, monthly calculation and payments usually sent 7th–15th.
- [x] Recorded automated 90-day waiting period for some accounts flagged as originating from high-fraud areas; affected-country list is not public.
- [x] Confirmed approved tax form required, W-8 three-year expiry, up to 30% US-source withholding absent treaty relief, and 15%–40% annual royalty levels resetting each 1 January.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/shutterstock.md.
- Stage 3: 27/49 listings reviewed (55.1%); 22 remain pending.
- Next Stage 3 audit: TELUS Digital AI (telus), priority 12.

### 19 December 2026 — Stage 3 audits: TELUS Digital AI Community
- [x] Rechecked the current Ireland Media Search Analyst vacancy (ReqEG-775): part-time remote; 12-month Ireland residency, professional English, Irish market knowledge, Apple ID email/product familiarity, open-book exam and ID verification.
- [x] Corrected the device claim: the vacancy does not explicitly require owning an iPhone/iPad; it requires an Apple ID-associated email and familiarity with Apple products.
- [x] Verified Hyperwallet is the standard payment solution; account is created automatically with first payment, activation via profile email and Unique Identifier, withdrawal to bank or PayPal. No universal payment schedule, minimum or fee is published.
- [x] Current AI Community job-board snapshot: Ireland 1, UK 2, US 9, India 3; no South Africa or Nigeria AI Community role surfaced. These are dated counts, not permanent exclusions.
- [x] Retained that the Ireland vacancy publishes no age, rate or guaranteed hours; contract must be checked before accepting. Updated privacy/consent caveats for project-specific recordings and sensitive data.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/telus.md.
- Stage 3: 28/49 listings reviewed (57.1%); 21 remain pending.
- Next Stage 3 audit: TestingTime (testingtime), priority 12.

### 19 December 2026 — Stage 3 audits: TestingTime
- [x] Verified current core markets: Switzerland, Germany, France, Austria, UK and Netherlands. Ireland and Nigeria are not core markets, so invitation volume may be sparse.
- [x] Confirmed 18+ registration, free signup, PayPal or bank/IBAN only, and country-specific wallet threshold.
- [x] Added the official below-threshold exception: request must be made in writing to help@testingtime.com.
- [x] Verified approx. 10 business days after payout request; TestingTime covers PayPal transfer costs; receiving banks outside Switzerland may charge fees.
- [x] Recorded that deleting an account forfeits remaining wallet balance and study frequency is irregular; no income guarantee.
- [x] Updated card and audit register; added research/stage3-audit-notes/testingtime.md and marked the Stage 3 row reviewed.
- Stage 3: 29/49 listings reviewed (59.2%); 20 remain pending.
- Next Stage 3 audit: dscout (dscout), priority 13.

### 19 December 2026 — Stage 3 audits: dscout
- [x] Corrected age rules: 13+ in the US, 16+ in Europe, with parent/guardian permission for anyone under 18.
- [x] Verified Dscout-managed rewards are USD via PayPal only; no alternative payout method and no Dscout minimum threshold.
- [x] Confirmed standard missions are paid within 10 business days after mission close and approval; Express missions pay after 8 days, but are only available in the US and UK and must be completed within two hours.
- [x] Clarified PayPal's $1 bank-withdrawal minimum is PayPal's rule, not Dscout's payout threshold; PayPal card-withdrawal fees are separate.
- [x] Kept Ireland signup as live-check, Nigeria PayPal partner compatibility unverified, and applications/screeners unpaid.
- [x] Updated card and audit register; added research/stage3-audit-notes/dscout.md and marked the Stage 3 queue row reviewed.
- Stage 3: 30/49 listings reviewed (61.2%); 19 remain pending.
- Next Stage 3 audit: Respondent (respondent), priority 13.

### 19 December 2026 — Stage 3 audits: Respondent
- [x] Verified the 21 primary target countries include Ireland, UK, US, India and South Africa; Nigeria is not primary but Respondent supports worldwide project targeting, so Nigeria is not categorically excluded.
- [x] Confirmed 18+, verified personal email/SMS for general population, and unique business-domain email reverified every 90 days for B2B studies.
- [x] Verified screeners are unpaid; researcher must confirm attendance and issue the incentive; payment is via Tremendous eGift only, not a direct PayPal/bank payout from Respondent.
- [x] Confirmed 5% fulfillment fee with US$1 minimum, typically 7–10 business days after researcher confirmation, and no universal cashout minimum.
- [x] Recorded AI Moderator audio/video recording and transcription, third-party AI processing, pre-recording consent, and incentive forfeiture conditions.
- [x] Updated five-market coverage in card and audit register; added research/stage3-audit-notes/respondent.md and marked the Stage 3 row reviewed.
- Stage 3: 31/49 listings reviewed (63.3%); 18 remain pending.
- Next Stage 3 audit: Test IO (testio), priority 14.

### 19 December 2026 — Stage 3 audits: Test IO
- [x] Rechecked current Cirro payout settings: Bank Transfer and PayPal are the actual Test IO payout methods; Payoneer/Wise/Grey/PingPong are possible receiving-account details for bank transfer where accepted, not separate payout methods.
- [x] Verified US$25 minimum threshold; bank transfer cycles 11th and 26th; PayPal monthly on the 11th; USD payments and local FX.
- [x] Confirmed Ireland bank transfer is free; Nigeria bank transfer fee is US$10–US$25, with Test IO covering US$3 and the tester paying US$7–US$22.
- [x] Verified global 190+ country community; exact payout options for all six focus markets must be checked in Cirro.
- [x] Added financial risk: active payment testing can require a personal payment method and reimbursement may take up to two months; passive payment testing may lease a payment method and needs separate security/liability review.
- [x] Confirmed 18+, six mandatory onboarding modules, W8/W9 tax form and independent-contractor status.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/test-io.md.
- Stage 3: 32/49 listings reviewed (65.3%); 17 remain pending.
- Next Stage 3 audit: PlaytestCloud (playtestcloud), priority 14.

### 19 December 2026 — Stage 3 audits: PlaytestCloud
- [x] Verified worldwide panel signup; testers outside USA/UK/Canada are likely to receive fewer and less frequent invitations.
- [x] Confirmed typical US$5–US$9 for a 15-minute playtest plus survey, exact reward in invitation, unpaid onboarding, no payout threshold, Tremendous reward up to three days after good completion.
- [x] Verified 6% Tremendous PayPal processing fee; virtual Visa and gift cards fee-free; redemption options vary by country and are shown in live catalog.
- [x] Confirmed rewards cannot be combined and USD is converted to local currency at redemption.
- [x] Added warning: live public-game purchase prompts are real charges and PlaytestCloud says it will not reimburse them unless an invitation explicitly provides approved credentials.
- [x] Kept adult minimum age as unknown in current FAQ; child tests ages 3–15 require parent/guardian-owned account and supervision.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/playtestcloud.md.
- Stage 3: 33/49 listings reviewed (67.3%); 16 remain pending.
- Next Stage 3 audit: Userfeel (userfeel), priority 15.

### 19 December 2026 — Stage 3 audits: Userfeel
- [x] Rechecked global tester panel: 40+ countries, but no complete public country list; Ireland and Nigeria remain live-check.
- [x] Confirmed 18+, unpaid qualification, and test rates of $3/5m, $10/20m, $20/40m and $30/60m.
- [x] Confirmed approved payments reach Userfeel Wallet in about one week; PayPal or bank transfer only in selected countries; no universal minimum or public fee table.
- [x] Kept Nigeria PayPal route conditional, with licensed local partner required and no Userfeel-specific confirmation.
- [x] Added explicit safety warning: do not use real credit-card details, home address, phone, Social Security numbers or passwords in test scenarios.
- [x] Updated card/audit register; added research/stage3-audit-notes/userfeel.md and marked the Stage 3 row reviewed.
- Stage 3: 34/49 listings reviewed (69.4%); 15 remain pending.
- Next Stage 3 audit: uTest (utest), priority 15.

### 19 December 2026 — Stage 3 audits: uTest
- [x] Verified global membership (200+ countries), age 18+ and twice-monthly payments on the 15th and month-end.
- [x] Confirmed Wise Direct To Bank Transfer country list includes Ireland, UK and India; pays in local currency only, no USD; minimum US$2 accrued. Nigeria, US and South Africa are not on the Wise list.
- [x] Confirmed Payoneer is not supported for US testers and requires US$2 accrued per pay period; PayPal availability and minimums vary by country, with no universal official threshold confirmed.
- [x] Rechecked current project snapshots: Nigeria card-payment testing (US$15 per transaction test case before GeoPayments fee) and Ireland crypto-testing project; these are dated, project-specific invitations, not standing country eligibility.
- [x] Confirmed reports may take up to 15 days after cycle lock to be reviewed; approved bugs/test cases only are paid; project rates vary.
- [x] Added safety guidance for real payment testing and noted generic 2023 privacy policy is not a full tester data inventory; project-specific recording/NDA rules must be reviewed.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/utest.md.
- Stage 3: 35/49 listings reviewed (71.4%); 14 remain pending.
- Next Stage 3 audit: PlaybookUX (playbookux), priority 16.

### 19 December 2026 — Stage 3 audits: PlaybookUX
- [x] Verified global participant panel (40+ countries), PayPal-only payment, payment within eight days after approved study, and no published minimum payout threshold.
- [x] Confirmed current published rates: $10 for 10–20 minute unmoderated, $30/30-minute, $60/60-minute, $90/90-minute moderated, and $2 per card/tree sort. Older FAQ has a 10–15 minute duration discrepancy; invitation amount is authoritative.
- [x] Found conflicting official age documents: June 2025 Tester Terms contain an under-16 guardian clause, while Privacy Policy says no tester data under 18 and age validation is 18+. Retained 18+ as safe minimum pending written clarification.
- [x] Confirmed practice test and screeners unpaid; VPN, misrepresentation, multiple profiles, AI/LLM assistance and outsourcing prohibited.
- [x] Retained warning not to enter real credit-card details or sensitive credentials in a test; Nigeria PayPal partner compatibility unconfirmed.
- [x] Updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/playbookux.md.
- Stage 3: 36/49 listings reviewed (73.5%); 13 remain pending.
- Next Stage 3 audit: Rev (rev), priority 16.

### 19 December 2026 — Stage 3 audits: Rev
- [x] Rechecked current freelancer landing page: high-volume waitlist; applications may still be submitted; role-specific assessment and sample required.
- [x] Verified current per-audio/video-minute rates: transcription $0.40–$1.10; captioning $0.54–$1.10; subtitle translation $1.70–$4.00+; legal transcription $0.55–$2.00+.
- [x] Confirmed weekly PayPal payments for approved work; no published minimum payout or freelancer-specific platform fee.
- [x] Confirmed age over 18 or higher local age of majority, independent-contractor/tax obligations and strict customer confidentiality.
- [x] Live Ireland check: transcription, captioning and legal-transcription application endpoints reject the current location; subtitle route unclear. Nigeria remains unconfirmed. The Ireland gate overrides older third-party country lists.
- [x] Added research/stage3-audit-notes/rev.md and marked the Stage 3 queue row reviewed.
- Stage 3: 37/49 listings reviewed (75.5%); 12 remain pending.
- Next Stage 3 audit: GoTranscript (gotranscript), priority 17.

### 19 December 2026 — Stage 3 audits: GoTranscript
- [x] Rechecked the official application page: 140+ language selector includes Romanian and English, but a live notice says new transcriber intake is closed and only an email waitlist is available.
- [x] Confirmed weekly Friday payments are advertised; PayPal/Payoneer are public methods but region-dependent; some language-specific pages mention USDC, not a universal route.
- [x] Updated advertised rate to "up to US$1.75 per audio/video minute" with clear warning that the waitlist page shows no language-specific rate or average.
- [x] Left age, payout minimum and universal payout fee unknown because current public recruitment material does not state them.
- [x] Added research/stage3-audit-notes/gotranscript.md and marked the Stage 3 queue row reviewed.
- Stage 3: 38/49 listings reviewed (77.6%); 11 remain pending.
- Next Stage 3 audit: Fiverr (fiverr), priority 18.

### 19 December 2026 — Stage 3 audits: Fiverr
- [x] Verified seller earns 80% of order value (20% Fiverr commission); standard clearance 14 days after completion, Top Rated 7 days, hourly reports 7 days.
- [x] Confirmed payout minimums and fees: PayPal $1 / Fiverr fee $0 / up to 24h; Payoneer Account $10 / $3 / up to 2 business days; Bank Transfer via Payoneer $20, but official general withdrawal page lists $1 while detailed Payoneer setup page lists $3 local-currency / $1 USD wire. Live Earnings page is authoritative.
- [x] Verified age 18+ own account; 13–17 only through parent/guardian-owned and managed account; under13 prohibited.
- [x] Confirmed desktop-only freelancer activation and Gig creation, KYC/phone/email checks, EU DAC7 where applicable, and possible one-time ID verification fee in official Fiverr flow.
- [x] Rechecked payout security holds (24h method change, 48h phone change, 24h first withdrawal) and $5,000 transaction limit.
- [x] Updated six-market provider caveats, including Nigeria PayPal partner uncertainty; updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/fiverr.md.
- Stage 3: 39/49 listings reviewed (79.6%); 10 remain pending.
- Next Stage 3 audit: Upwork (upwork), priority 19.

### 22 December 2026 — Stage 3 audit: Superprof
- [x] Expanded the audit from Ireland-only to country-specific tutor marketplaces in all six focus markets.
- [x] Confirmed different payment models: IE/UK/US offer platform online payment with 10% commission unless country-priced annual Premium; NG/IN/ZA use direct tutor-student payments without platform payment processing/commission.
- [x] Recorded local age rules, optional visibility subscription costs and automatic-renewal conditions, first free lesson rules, platform payout methods/thresholds for IE/UK/US, and separate student-side Student Pass fees.
- [x] Kept the Irish bank-versus-PayPal payout inconsistency visible; did not invent payout routes for Nigeria, India or South Africa.
- [x] Updated public card, catalogue audit and Stage 3 queue; added research/stage3-audit-notes/superprof.md.
- Stage 3: 41/49 listings reviewed (83.7%); 8 remain pending.
- Next Stage 3 audit: RED C Live (redclive), priority 21.

### 22 December 2026 — Stage 3 audit: RED C Live
- [x] Rechecked current Panel Member Terms and Privacy Policy, both updated 25 June 2026.
- [x] Confirmed Ireland-only permanent-resident eligibility, age 16+, free registration, one-account rule and staff/affiliate/family exclusion.
- [x] Confirmed conditional typical reward €1 per five minutes; 50 points = €50; points credited only after survey closure (1 day–3 months); month-end processing and payment within two weeks.
- [x] Confirmed one payout route at a time (bank transfer, Revolut or digital card); no public method-specific fee/minimum/timing table.
- [x] Rechecked quality controls, 12-month inactivity deletion, domestic/private-use limitation, broad survey-response licence, privacy data categories, AI processing, possible international transfers with safeguards, six-year basic-record retention and GDPR rights.
- [x] Recorded conflict between FAQ's simplified "never passed to third parties" statement and the detailed privacy notice's service-provider/adviser/regulator sharing disclosures.
- [x] Updated audit register and Stage 3 queue; added research/stage3-audit-notes/redclive.md. Public card remains Ireland-only.
- Stage 3: 42/49 listings reviewed (85.7%); 7 remain pending.
- Next Stage 3 audit: iReach Conversations (ireach), priority 22.

### 22 December 2026 — Stage 3 audit: iReach Conversations
- [x] Rechecked current Ireland homepage: residents of Ireland aged 16+, free registration, €15 digital vouchers and €20 PayPal/Revolut minimums; points typically appear within a couple of days.
- [x] Separated the current Ireland homepage from the conflicting legacy panel-insights FAQ, which contains US-centric dollar thresholds and payout terms not applicable to the Irish panel.
- [x] Rechecked generic Terms: personal/non-commercial use, one member per email, anti-fraud rules, points non-transferable, 12-month validity after inactivity but all unredeemed rewards forfeited on deactivation/termination, broad perpetual worldwide content licence and tax responsibility.
- [x] Flagged that current main-domain FAQ/Privacy routes render only a footer shell and that generic Terms name Philomath Research Private Limited while an older privacy notice named iReach Conversations Pvt Ltd; current privacy/controller details remain unresolved.
- [x] Updated public card, catalogue audit and Stage 3 queue; added research/stage3-audit-notes/ireach.md.
- Stage 3: 43/49 listings reviewed (87.8%); 6 remain pending.
- Next Stage 3 audit: Acumen Panel (acumen), priority 23.

### 22 December 2026 — Stage 3 audit: Acumen Panel
- [x] Rechecked current Ipsos B&A Terms, Rewards, Reward Rules and Privacy Policy.
- [x] Confirmed Republic of Ireland residence and 16+ eligibility; free application; one account per person; household limits may apply; no guaranteed survey volume.
- [x] Verified 100 Sharepoints = €1 AllGifts value per estimated five-minute qualifying main survey; no cash exchange.
- [x] Kept the official threshold conflict visible: Rewards page says 1,000 points/€10; Reward Rules require 1,100 points. Confirmed points post within 30 days, expire after one year and missing-point claims should be raised within two months.
- [x] Documented project-specific Allgo/Perx Mastercard rewards, activation/physical-card timing, quality and AI/plagiarism restrictions, six-month inactivity termination with 30-day redemption/reactivation window, and privacy data handling.
- [x] Removed an unsupported fixed screen-out reward claim; updated card, audit register and Stage 3 queue; added research/stage3-audit-notes/acumen.md.
- Stage 3: 44/49 listings reviewed (89.8%); 5 remain pending.
- Next Stage 3 audit: Irish Opinions (irishopinions), priority 24.

### 22 December 2026 — Stage 3 audit: Irish Opinions
- [x] Rechecked current Irish Opinions Terms (last updated 12 Mar 2025), homepage, Veriff and Dynata International Privacy Policy (effective 6 May 2026).
- [x] Confirmed Ireland-only, 16+, one account, gift-card/voucher-only reward currency, no cash, one-year point expiry and standard US$50-equivalent threshold unless a lower live option is available.
- [x] Kept up to €7 per survey as a maximum marketing claim only; Terms state incentives are not time-based compensation.
- [x] Verified six-month activity/profile update requirement, 30-day post-deactivation redemption window subject to threshold and immediate forfeiture after breach termination.
- [x] Added Veriff ID/selfie and mobile verification requirements.
- [x] Highlighted significant privacy findings: sensitive/location/device/ad data, data brokers and DMPs, non-research marketing/audience modelling, AI analytics, international transfers and the clause allowing personal data transfer to a data broker/DMP for resale/reuse after six months inactivity.
- [x] Added class-action/jury waiver and Connecticut law/forum caveat; updated public card, audit register and Stage 3 queue; added research/stage3-audit-notes/irishopinions.md.
- Stage 3: 45/49 listings reviewed (91.8%); 4 remain pending.
- Next Stage 3 audit: RWS TrainAI — Ireland (rws-ireland), priority 25.

### 22 December 2026 — Stage 3 audit: RWS TrainAI — Ireland
- [x] Rechecked live official Ireland Search Engine Evaluator vacancy and application form.
- [x] Confirmed Ireland residence, age 18+, English (Ireland), local knowledge, one rater per household, Gmail-only application, own equipment, antivirus, NDA and training/test.
- [x] Kept the material discrepancy visible: vacancy requirement 5–20 hours/week versus application question 5–40 hours/week; written clarification required before acceptance.
- [x] Confirmed up to/approx. US$18/hour is not guaranteed; PayPal/bank options exist but no universal threshold, fees or timing are published.
- [x] Clarified freelancer/private-individual and invoicing/VAT questions, no joining fee, project-specific community task terms, anti-scam warning and AI-assisted recruitment disclosure.
- [x] Updated public card, catalogue audit and Stage 3 queue; added research/stage3-audit-notes/rws-ireland.md.
- Stage 3: 46/49 listings reviewed (93.9%); 3 remain pending.
- Next Stage 3 audit: YouTube Partner Programme (youtube-partner-programme), priority 26.

### 22 December 2026 — Stage 3 audit: TikTok creator monetisation
- [x] Separated Creator Rewards, Effect Creator Rewards, TikTok Shop affiliate and TikTok One rather than presenting a single global programme.
- [x] Confirmed Creator Rewards' eight-country list; only UK/US among six focus markets.
- [x] Added separate Effect Creator Rewards from official Effect House FAQ: Ireland, South Africa, UK and US included; desktop Effect House, creator badges, effect-use thresholds, AI-generated effect exclusion, US$10 payout threshold and monthly 15th payout.
- [x] Rechecked TikTok Shop affiliate in IE/UK/US, Ireland's 500-follower/same-Member-State permission rule and 30-day pilot, product-specific/refund-adjusted commissions, 3rd/15th day commission release, 90-day automatic payout, KYC, local bank and tax rules.
- [x] Confirmed TikTok One general 18+/10,000 followers/1,000 post views/3 posts criteria with regional variation; no campaign guarantee.
- [x] Explicitly avoided applying the seller-side €1 payout minimum to creator affiliate payouts; no universal creator minimum/fee published.
- [x] Updated public card, catalogue audit and Stage 3 queue; added research/stage3-audit-notes/tiktok-creator-monetisation.md.
- Stage 3: 48/49 listings reviewed (98.0%); 1 remains pending.
- Next Stage 3 audit: TranscribeMe (transcribeme), priority 28.

### 22 December 2026 — Stage 3 completed
- [x] All 49 public catalogue records have a documented country/payment/fees/timing/source-freshness audit.
- [x] Stage 3 queue contains 49 records; all 49 have a reviewed disposition and none remain pending.
- [x] Catalogue and audit register contain 49 unique matching IDs; no index-only or audit-only IDs were found.
- [x] Stage 2 discovery queue remains 43/43 dispositions complete.
- [x] Next roadmap gate: Stage 4 — Structured catalogue migration. First inspect the current HTML data structure, schema, scripts, build process and Pages workflow. Preserve current UI and all 49 records; no cutover until generated output matches the existing catalogue exactly.

### 22 December 2026 — Stage 4 completed
- [x] Created canonical 49-record JSON source at data/opportunities.json.
- [x] Extended the opportunity schema with a display adapter preserving all legacy card fields and country-specific age mapping.
- [x] Created the legacy parity snapshot and documented the new source-of-truth workflow.
- [x] Added scripts/build_catalogue.py with schema/enum/type checks, six-market evidence checks, source/date checks, ID parity checks against audit and Stage 3 queue, filter regression fixtures and Node inline-JavaScript syntax validation.
- [x] Updated the Pages workflow to generate the public catalogue from JSON during deployment.
- [x] Fixed country, evidence and age filter edge cases; Superprof age eligibility is now country-specific.
- [x] Verified 49/49 unique IDs match across JSON, audit register, Stage 3 queue and parity baseline.
- [x] GitHub Actions run 650 completed successfully; build and deployment jobs both passed.
- Stage 4 acceptance gate passed. Next stage: Stage 5 — Discovery and comparison.
