# Patreon — creator membership and digital-sales verification

**Reviewed:** 19 December 2026  
**Queue lead:** CR-003 — Patreon creator memberships  
**Decision:** Publish as a creator membership and digital-sales platform. Ireland and Nigeria both appear in the official local-currency payout table.

## 1. Opportunity model and age

Patreon lets creators offer monthly/annual memberships, posts, community features and one-time digital products. It is not a paid-task or employment platform. Creators need an audience and must provide the content or offers promised to supporters; no income is guaranteed.
- Users must be at least 13 to have an account.
- To create a creator page or provide memberships, users must be 18 or have parent/guardian permission.
- Adult/18+ content has separate 18+ restrictions.

## 2. Country-specific payout support

### Ireland
- Local-currency bank transfer is supported in EUR.
- Local EUR bank payout fee: €0.50 per payout.
- Minimum payout: $10 USD or local equivalent.
- PayPal payout fee in EUR: €1.00 per payout.
- Payoneer Wallet payout fee in EUR: €0.75 per payout.
- If Patreon balance is held in USD and sent to a local bank, fee is $0.25 + 1.55% currency conversion per payout, minimum $10.
- Patreon also charges a 2.5% conversion fee on each member payment made in a currency different from the creator's payout currency.

### Nigeria
- Nigeria is listed for USD-to-local-currency bank transfer with NGN payout currency.
- Local-currency bank transfer fee is not separately itemized for NGN in the current table. The guide's general local-bank section describes a small flat fee (around $0.50 local equivalent, varying by currency); the exact NGN fee should be checked in the account payout screen.
- If the creator keeps their balance in USD, USD-to-NGN bank transfer costs 1.55% + $0.25 per payout, with a $10 minimum.
- USD PayPal payout: 1% of the amount (minimum $0.25, capped at $20), with a $10 minimum. PayPal may charge extra withdrawal/conversion fees.
- USD Payoneer Wallet payout: $1 per payout, $25 minimum. Payoneer may charge extra withdrawal/conversion fees.
- Nigeria local NGN payout is supported by bank transfer through the payout system; no NGN fee is explicitly itemized. The actual options and exact fee appear in the creator account.

### Payout controls
- Adding or changing payout details creates a five-day payout lock.
- Creators can initiate a payout once every 24 hours.
- Bank country and payout country are distinct settings; the payout method must match the selected country/currency.

## 3. New creator fees

The official fee page, updated 24 November 2026, states that creators who publish after 4 August 2025 are on the standard 10% platform fee plan.
- Platform fee: 10% of successfully processed membership and one-time purchase payments, excluding sales tax.
- EUR payment processing (standard card/Apple Pay): 3.4% + €0.35 per transaction.
- USD payment processing: 2.9% + $0.30 for cards/Apple Pay; PayPal/Venmo 3.9% + $0.30 for non-US members.
- 2.5% currency conversion fee applies when a member pays in a currency different from the creator's payout currency.
- EUR payout transaction fees: bank €0.50; Payoneer €0.75; PayPal €1.00.
- Payout fees are additional to the 10% platform and payment-processing fees. VAT/GST on creator fees may apply where required.

## 4. Important payment caveats

- The local-currency bank transfer is processed through Patreon's payment partner; Patreon says no Payoneer Wallet account is required for this bank-transfer route.
- The guide lists Nigeria as a bank-transfer-to-local-currency country, but its detailed fee table does not provide a separate NGN amount. Do not invent a fixed NGN payout fee.
- If the creator chooses USD payout, the USD-to-local-bank route has a published 1.55% + $0.25 fee and a $10 minimum.
- PayPal and Payoneer can introduce extra conversion/withdrawal fees beyond Patreon's payout fee.
- New or edited payout details trigger a five-day hold.

## 5. Public listing decision

Published as `id: patreon` in `index.html`.
- Ireland: EUR bank transfer €0.50 per payout; €10-equivalent minimum.
- Nigeria: NGN local bank transfer listed; exact fee not itemized. USD-to-NGN option is 1.55% + $0.25, $10 minimum.
- PayPal and Payoneer fees/minimums disclosed.
- 10% standard platform fee for new creators, plus processing and currency conversion.
- 18+ or parent/guardian permission for creator pages; under-13s excluded.
- Membership model and no-guaranteed-income caveat disclosed.

## Official sources

- International payout guide (updated 12 Dec 2026): https://support.patreon.com/hc/en-us/articles/39694936541965-Payouts-guide-for-creators-outside-of-the-US
- Creator fees overview (updated 24 Nov 2026): https://support.patreon.com/hc/en-us/articles/11111747095181-Creator-fees-overview
- Add payout details and five-day hold: https://support.patreon.com/hc/en-us/articles/115004029783-Adding-your-payout-details
- Payout initiation and holds: https://support.patreon.com/hc/en-us/articles/208656246-How-payouts-work
- Age restrictions (updated 10 Nov 2026): https://support.patreon.com/hc/en-us/articles/205458556-Are-there-any-age-restrictions
- Community Guidelines: https://www.patreon.com/policy/guidelines
