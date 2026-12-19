# Ko-fi — Stage 3 quality and payout audit

Reviewed: 19 December 2026  
Catalogue ID: kofi  
Result: **Pass for Ireland, UK, US, South Africa and India with provider caveats; Nigeria onboarding unverified.**

## Model and payment flow

Ko-fi is a creator-support storefront for one-time tips, monthly tips, memberships, shop products and commissions. It does not process or hold the funds. Supporter payments go directly into the creator's own PayPal or Stripe account. Ko-fi does not provide a payout wallet, payout schedule, minimum withdrawal or alternative payment method. Creators must bring their own audience; Ko-fi says it does not operate an algorithm that finds supporters for creators.

The creator is the seller/merchant of record. Creators set their own terms and are responsible for delivery, refunds, disputes, supporter communication/data and applicable taxes.

## Current Ko-fi fees

The current help centre distinguishes three states:
- **Free mode:** 0% Ko-fi service fee on one-time tips; 5% on shop sales, memberships, monthly tips and commissions.
- **Standard:** default for new creators; 5% Ko-fi service fee on all payment types. It costs US$0/month and can be switched off to Free mode to remove the 5% fee from one-time tips.
- **Gold:** US$12/month, with 0% Ko-fi service fee. Gold users can still choose to enable the 5% Contributor fee separately.

PayPal/Stripe processing fees still apply on top and vary by country, account type and currency; Ko-fi help gives around 3% + US$0.30 as a typical example. The exact provider fee must be checked in the connected account.

## Six focus markets — payment-provider dependency

Ko-fi itself does not publish a fixed creator-country payout list. The platform requires either PayPal or Stripe, and the connected provider must allow the creator to receive the relevant payments.

| Country | Provider evidence | Practical caveat |
|---|---|---|
| Ireland | PayPal and Stripe are supported | Strongest/clearest setup route |
| United Kingdom | PayPal and Stripe are supported | Provider fees and currency conversion apply |
| United States | PayPal and Stripe are supported | Venmo may appear for US supporters on eligible one-time payments |
| South Africa | PayPal can receive/withdraw; Stripe is marked Extended Network | Confirm Stripe onboarding; PayPal is the clearer fallback |
| India | PayPal can receive/withdraw; Stripe is Preview/invite-only | PayPal India receives international payments; domestic PayPal payment acceptance is restricted. New Stripe accounts require an invitation and selected-business approval |
| Nigeria | Not on PayPal's current payout feature list; PayPal receiving requires a licensed local partner; Stripe is marked Extended Network | Ko-fi does not confirm that its Stripe Connect integration supports Extended Network or partner-linked PayPal. Do not promise Nigerian creator onboarding until a real account connects and receives a test payment |

Stripe's global page labels Nigeria and South Africa as Extended Network rather than ordinary supported markets. Stripe India is invite-only for new businesses. Ko-fi's own help says Stripe works in over 40 countries and directs creators to Stripe's country list; it does not specifically confirm Ko-fi's integration in the Extended Network markets. Therefore the public card marks country access as live-check and does not claim that all six markets are fully supported.

PayPal's current developer country list (20 Nov 2026) lists India as Receive and withdraw, Ireland, UK, US and South Africa as receive-capable, but does not list Nigeria. PayPal's Nigeria partner help says receiving money requires linking to a licensed local partner. A partner route is not equivalent to explicit Ko-fi compatibility.

## Currency and timing

Ko-fi supports a limited page-currency list including USD, EUR and GBP, but not INR, ZAR or NGN. Creators in those markets may need to price in a supported currency and incur provider conversion costs. Ko-fi payments go straight to PayPal or Stripe; Stripe's first payout is usually 7–14 days after the first successful payment, then the provider's country-specific rolling schedule applies. PayPal withdrawals are controlled by PayPal.

## Age and safety

Ko-fi Terms and the sign-up page require creators to be 18 or older. Creators must not assume a minor can operate a page. Because Ko-fi does not hold the funds, payment disputes and chargebacks are handled through the connected provider, while creators remain responsible for their sales terms and fulfillment.

## Card accuracy

- 18+ minimum — correct.
- Direct PayPal/Stripe payments; no Ko-fi balance, payout schedule or minimum — correct.
- Free mode 0% one-time tips and 5% on other monetization; Standard default 5% all payment types; Gold US$12/month — correct.
- Processor fees additional — correct.
- Ireland, UK, US, South Africa and India provider evidence; Nigeria unverified — updated.
- Currency list excludes NGN, INR and ZAR — added.
- Creator is merchant/seller and handles tax, delivery, refunds and disputes — correct.

## Official sources

- Fee breakdown: https://help.ko-fi.com/hc/en-us/articles/360002506494-Does-Ko-fi-take-a-fee
- Ko-fi pricing and Gold: https://ko-fi.com/pricing
- Direct payment methods and no minimum: https://help.ko-fi.com/hc/en-us/articles/115003980093-How-do-I-get-paid
- PayPal/Stripe required: https://help.ko-fi.com/hc/en-us/articles/115003980153-I-don-t-have-a-PayPal-account
- Stripe country support: https://help.ko-fi.com/hc/en-us/articles/360009265834-Can-I-use-Stripe-in-my-country
- Ko-fi Standard default: https://help.ko-fi.com/hc/en-us/articles/25143210488477-What-is-Ko-fi-Standard
- Terms and age 18+: https://more.ko-fi.com/terms
- Stripe global availability: https://stripe.com/global
- Stripe India invite-only: https://support.stripe.com/questions/stripe-accounts-are-invite-only-in-india?locale=en-GB
- PayPal payout country matrix: https://developer.paypal.com/payouts/supported-features
- PayPal Nigeria partner service: https://www.paypal.com/ng/cshelp/article/what-is-the-third-party-partner-service--help1010

## Recheck triggers

Recheck Ko-fi fee modes and Gold price, PayPal/Stripe provider availability in each country, Nigeria partner/Stripe Extended Network compatibility, India Stripe invitation rules, page currency list, provider fees and first payout timing. Do not describe Ko-fi as an audience-discovery marketplace or a platform that holds and pays out balances.
