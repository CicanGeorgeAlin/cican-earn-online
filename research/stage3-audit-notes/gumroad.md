# Gumroad — Stage 3 quality and payout audit

Reviewed: 19 December 2026  
Catalogue ID: gumroad  
Result: **Pass — all six focus markets have a published payout route, with an important India exception.**

## Fees and business model

Gumroad is a merchant-of-record storefront for digital products, e-books, courses, tutorials and memberships. It is not a marketplace that guarantees customers or sales.

Current official pricing:
- Direct/profile/link sales: 10% + US$0.50 per transaction plus card processing of 2.9% + US$0.30.
- Discover marketplace sales: 30% per transaction including processing.
- No monthly subscription fee.
- Add card processing of 2.9% + US$0.30 to direct sales, as stated in the current detailed Gumroad fee help article. The headline pricing page shows 10% + US$0.50 direct and 30% Discover; the detailed help article clarifies that direct card processing is additional and Discover's 30% includes processing.
- Gumroad acts as merchant of record and handles sales-tax collection/remittance where it has tax obligations. Creators remain responsible for personal/business income-tax obligations.

## Six focus-market payout routes

The current Getting Paid article lists direct bank payout in all six focus markets, with one important exception: India-based accounts created now cannot set up bank payouts even though India remains in the table. Existing India accounts that already receive bank payouts can keep them; new accounts use PayPal instead.

| Country | Current payout route | Currency | Normal payout day |
|---|---|---|---|
| Ireland | Local bank deposit | EUR | Wednesday |
| United Kingdom | Local bank deposit | GBP | Wednesday |
| United States | Local bank deposit | USD | Thursday |
| Nigeria | Local bank deposit | NGN | Tuesday |
| South Africa | Local bank deposit | ZAR | Tuesday |
| India | New accounts: PayPal only; existing bank-paid accounts may keep bank payout | PayPal USD / existing bank INR | PayPal Friday; existing bank day per settings |

Bank payouts require a local bank account and KYC, including government-issued ID and proof of residence or business registration in that country. Bank processing typically takes 2–7 business days. PayPal payouts are processed in USD, usually arrive in 1–3 business days and carry a 2% payout fee. PayPal must be unrestricted and able to receive money. Gumroad does not support Payoneer, Wise, checks, money orders or wire transfers.

## Minimums, holding and schedule

- Standard payout threshold: US$100 balance. Any local threshold listed in the country table overrides only when it is higher; none is shown for the six focus markets.
- Weekly, monthly and quarterly schedules are available. Weekly/monthly/quarterly payouts include sales through the previous Friday (UTC); each sale has a minimum 7-day holding period before it is eligible.
- Daily payouts are US-only with at least four prior payouts and 60 days of Stripe processing.
- US instant payouts require eligibility and cost 3%; they can be requested for settled balances of US$1 or more, up to US$10,000.
- First account review may take 1–3 weeks, typically after 3–4 sales and a balance above US$100, but every account is assessed individually.
- If Stripe rejects a payout account, Gumroad may pay out remaining balances of US$1 or more below the usual threshold unless another hold/review applies.

## Age and payout verification

Gumroad's payout-settings help says sellers can create accounts from age 13. A seller aged 13–17 must have a legal guardian added to the account, and the payment partner will verify the adult. This legal-guardian payout route is currently available only to US sellers. Under-18 sellers in Ireland, UK, Nigeria, South Africa and India cannot receive payouts until age 18, even if they can create/sell through the account. The Terms also require legal capacity to form a binding contract; the help-centre guardian procedure is the operational exception for US minors.

Changing payout country can forfeit unpaid amounts in the old country-specific connected account. The payout settings page explicitly warns about this; users should not change country or payout account without first withdrawing eligible balances and reading the confirmation.

## PayPal distinction for India

Gumroad's payout article says new India-based accounts use PayPal because local bank payouts cannot be enabled. A separate PayPal Connect checkout article excludes India from the list of countries where creators can connect PayPal to receive buyer payments at the moment. These are separate features:
- PayPal payout from Gumroad to creator: available as the fallback payout route in India.
- PayPal Connect at checkout, which sends a buyer's PayPal payment directly to the creator: not available in India.

Do not confuse customer checkout methods with creator payout methods.

## Card accuracy

- Confirmed direct sale fee is 10% + US$0.50 plus card processing of 2.9% + US$0.30; Discover remains 30% including processing.
- Expanded country list from Ireland/Nigeria to all six focus markets.
- Added India new-account exception: PayPal payout only, despite India appearing in the bank table.
- Added UK, US and South Africa payout currencies and schedule days.
- Added standard US$100 threshold, 7-day hold, first account review and bank processing time.
- Added age 13–17 guardian payout exception only for US.
- Added payout-country change risk and no Payoneer/Wise/wire.
- Clarified merchant-of-record sales tax does not erase personal/business income-tax obligations.

## Official sources

- Pricing: https://gumroad.com/pricing
- Detailed fees (direct-sale card processing and Discover fee): https://gumroad.com/help/article/66-gumroads-fees
- Getting paid and current country bank table: https://gumroad.com/help/article/13-getting-paid
- Payout settings and under-18 guardian route: https://gumroad.com/help/article/260-your-payout-settings-page
- PayPal Connect at checkout: https://gumroad.com/help/article/275-paypal-connect
- Current Terms (updated 15 Dec 2026): https://gumroad.com/terms
- PayPal/Payoneer/Wise payout clarification: https://gumroad.com/help/article/223-payoneer-and-gumroad

## Recheck triggers

Recheck direct and Discover fees, payout table, India bank-payout exception, US-only guardian and instant payout routes, $100 threshold, seven-day hold, account review, and any change to the terms effective date. Do not mix buyer checkout methods with creator payout methods.
