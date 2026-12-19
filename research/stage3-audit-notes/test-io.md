# Test IO — Stage 3 quality and payout audit

Reviewed: 19 December 2026  
Catalogue ID: testio  
Result: **Pass with six-market live-check and real-payment testing risk caveats.**

## Country availability

Test IO's current community site describes global opportunities in more than 190 countries. The current Cirro Payout Options page says payment methods depend on the country and receiving bank. Ireland and Nigeria are explicitly listed in the 22 September 2026 payment-method country table for bank transfer and PayPal. UK, US, India and South Africa are potential markets under the global registration scope, but the exact method must be selected in the account's Payout Options page.

Do not assume the same payout method or fee applies in all six markets. The payment portal is authoritative.

## Age and onboarding

The current Cirro Terms (effective 1 January 2024) require freelancers to be at least 18. Test IO must activate the account and may decline activation.

The Quick Start Guide says no prior professional experience is required, but mandatory onboarding is needed before real customer cycles. Current required modules include:
- Add languages.
- Add devices.
- Exploratory Testing course (Bug Types, How to Find Bugs, Bug Report Attachments, Bug Reports).

The reproduction course is recommended but not mandatory. Completing the six mandatory modules certifies the user as an exploratory tester and unlocks customer cycles. Test IO uses a Greenhorn progression and additional courses for further opportunities.

## Payment method and schedule

Current Cirro Payout Options and Payment Process pages (22–28 September 2026) say:
- Payments are in USD.
- Minimum automatic payout threshold is US$25; users may set a higher custom threshold.
- Bank Transfer is the default twice-monthly option: 11th and 26th, or next business day. The second payment can be disabled.
- PayPal is paid monthly on the 11th or next business day.
- Payment is automatic when the threshold is met; there is no manual withdrawal request.
- Tax form must be submitted and marked Reviewed; payment method must be activated.
- Receiving banks/providers may convert USD into local currency at their own rates.

The current payout portal lists only Bank Transfer and PayPal. Payoneer, Wise, Grey and PingPong may be used as receiving-account details for bank transfer where accepted; they are not separate Test IO payout methods.

## Country-specific payment costs

- Ireland: local bank transfer is marked free; PayPal is available but its receiving, conversion and withdrawal fees may apply.
- Nigeria: bank transfer is available but carries a transaction fee of US$10–US$25 depending on the receiving bank. Test IO covers US$3, and the remaining US$7–US$22 is deducted from the tester's payment. PayPal is also listed, but the Nigerian receiving route may require a licensed local partner; confirm it can receive business payments.
- Other focus markets: check the Payout Options page for the local bank and PayPal availability and fees. A supported USD receiving account from Payoneer/Wise/Grey/PingPong may work if the bank-transfer form accepts it; provider fees and conversion charges may apply.

## Payment testing — financial risk

Two special Test IO opportunities can involve real payment instruments:
- **Active Payments Testing:** tester completes orders using a personal payment method or a real card issued by Test IO. The reimbursement is manually reviewed by the team/customer and can take up to two months (two payment cycles). The tester may need enough credit limit and must be able to pay their card bill before reimbursement arrives.
- **Passive Payment Testing:** a tester may lease a payment method to a customer for a stated initial bonus and monthly rental. The task may require submitting payment-method details through an encrypted issuing platform, maintaining availability and ensuring transaction controls. This is a separate, higher-risk activity and should only be accepted after reading the full task scope, payout rates, security and liability terms.

Do not use a primary card/account or expose passwords, PINs, CVV, OTPs or recovery codes. Test IO says prepaid cards are not accepted for some passive tests and certain card features (3DS, static CVV) may be required. Never join a payment test unless the project scope is explicit and the user can safely cover the funds until reimbursement.

## Contractor and tax terms

Cirro classifies testers as independent contractors, not employees. A W-8 or W-9 form is required depending on country. The Terms say a credit voucher is issued after completed work is accepted; the tester redeems it through the payment vendor. The current automatic payment flow has replaced the older monthly manual request schedule, but the underlying Terms still describe the earlier 11th–19th request window and payment after the 20th. The current September 2026 Payout Options/Payment Process pages are the operational source for current bank/PayPal schedules.

## Card accuracy

- 18+ — confirmed.
- Global platform, 190+ countries; exact payout options vary — confirmed.
- Ireland and Nigeria bank transfer/PayPal explicitly listed — confirmed.
- $25 threshold, automatic bank transfers 11th/26th, PayPal 11th monthly — confirmed.
- Ireland bank transfer free; Nigeria $10–$25 fee, Test IO covers $3 — confirmed.
- USD payments, tax form Reviewed, provider conversion — confirmed.
- Six mandatory onboarding modules — confirmed.
- Active payment reimbursement can take up to two months — added.
- Passive payment-method leasing risk — added.

## Official sources

- Cirro Payout Options (22 Sep 2026): https://intercom.help/cirro-freelancer-community/en/articles/8537913-payout-options
- Cirro Payment Process (28 Sep 2026): https://intercom.help/cirro-freelancer-community/en/articles/6726283-payment-process
- Why Bank Transfer is recommended (22 Sep 2026): https://intercom.help/cirro-freelancer-community/en/articles/10214405-why-bank-transfer-is-our-recommended-payment-method
- Cirro Terms (effective 1 Jan 2024): https://cirro.io/terms
- Test IO Quick Start Guide: https://academy.test.io/en/articles/6679816-quick-start-guide
- Active Payments Testing (12 Nov 2026): https://academy.test.io/en/articles/8601141-how-active-payments-testing-works
- Passive Payment Testing: https://academy.test.io/en/articles/8708646-passive-payment-testing
- Test IO global community: https://community.test.io/

## Recheck triggers

Recheck country-specific payment methods, $25 threshold, bank-transfer fees, PayPal receiving restrictions, twice-monthly schedule, tax form status, onboarding modules and active/passive payment-test reimbursement terms. Do not promise that all six markets have the same bank-transfer fee or PayPal eligibility.
