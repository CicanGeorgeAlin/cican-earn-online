# Ko-fi — creator-support and sales verification

**Reviewed:** 19 December 2026  
**Queue lead:** DP-002 — Ko-fi creator page  
**Decision:** Publish as a creator-support and sales platform. Ireland is supported through PayPal/Stripe; Nigeria is conditional on payment-provider onboarding.

## 1. Opportunity model

Ko-fi lets creators accept one-time tips, monthly tips, memberships, shop sales, commissions and service requests. It is not a marketplace that guarantees customers or a paid-task platform. Creators must share their page and bring supporters. Ko-fi does not process or hold the payments; supporters pay creators directly through PayPal or Stripe.

## 2. Country and payment-provider eligibility

- Ireland: Stripe is directly supported by Stripe's country list; PayPal is also available.
- Nigeria: Stripe lists Nigeria in its **Extended Network**, not the ordinary direct list. PayPal says Nigerian receiving accounts must link to a licensed local partner; Paga's 2026 integration provides a PayPal partner route. However, Ko-fi's own public help pages do not specifically confirm Nigerian creator onboarding. Treat Nigeria as conditional until the creator successfully connects a supported PayPal or Stripe account in Ko-fi.
- Ko-fi supports only PayPal and Stripe for creator payments. It does not offer Payoneer, Wise, GCash, Payeer or direct bank payouts.
- Ko-fi's published page-currency list includes EUR and USD but not NGN. A Nigerian creator may need to price in a supported currency; PayPal/Stripe conversion fees and rates can apply.
- Ko-fi's terms require creators to be 18 or older.

## 3. Fees and plans

Both Ko-fi options have no monthly subscription:
- Free mode: 0% service fee on one-time tips; 5% on shop sales, memberships, monthly tips and commissions.
- Standard mode: 5% service fee on all of those transaction types. New creators start with Standard but can switch off Standard to remove the fee on one-time tips.
- PayPal/Stripe processing fees are additional and vary by account, country and currency; Ko-fi's help page gives approximately 3% + US$0.30 as a typical example.
- The platform fee is separate from the payment processor's fee. Do not describe the 0% tip option as "no fees at all."

## 4. Payout timing and minimum

- Ko-fi sends payments directly into the creator's connected PayPal or Stripe account; it holds no balance and has no Ko-fi payout minimum or schedule.
- PayPal account credit is direct; subsequent withdrawal is governed by PayPal.
- Stripe controls bank payout timing. Ko-fi's Stripe guide says the first payout usually reaches the bank within seven days, then a country-specific rolling 2-, 4- or 7-day schedule; instant transfer may be available for an extra Stripe fee.
- No universal payout fee can be stated because PayPal/Stripe fees vary by country, account and currency.

## 5. Creator obligations and risks

- Ko-fi's terms say it is a hosting/service provider, not a marketplace, merchant or payment intermediary. Payments and sales are directly between the creator and supporter.
- Creators are responsible for pricing, delivery, refunds, chargebacks, disputes, supporter data and their own tax assessment, collection and reporting.
- The creator must have the rights to all uploaded material and comply with the connected payment provider's prohibited-business rules.
- No tips, memberships, shop sales, commissions or income are guaranteed.

## 6. Public listing decision

Published as `id: kofi` in `index.html`.
- Ireland: PayPal and Stripe supported.
- Nigeria: conditional only (Stripe Extended Network and PayPal local-partner route; Ko-fi does not expressly confirm Nigeria).
- Age 18+.
- Only PayPal/Stripe, no direct bank, Payoneer or Wise.
- Fee modes, processor fees, no Ko-fi payout minimum, supported currency limitation and creator responsibilities disclosed.

## Official sources

- Ko-fi fees: https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee
- Ko-fi payment methods: https://help.ko-fi.com/hc/en-us/articles/24482435253661-What-payment-methods-are-available-on-Ko-fi
- Ko-fi payouts: https://help.ko-fi.com/hc/en-us/articles/115003980093-How-do-I-get-paid
- Ko-fi Stripe availability: https://help.ko-fi.com/hc/en-us/articles/360009265834-Can-I-use-Stripe-in-my-country
- Ko-fi terms (effective 13 July 2026): https://more.ko-fi.com/terms
- Stripe global availability: https://stripe.com/global
- PayPal Nigeria third-party partner service: https://www.paypal.com/ng/cshelp/article/what-is-the-third-party-partner-service--help1010
- Paga/PayPal integration: https://paga.blog/2026/01/27/paypal-goes-live-in-nigeria-through-paga-enabling-payments-and-local-withdrawals/
