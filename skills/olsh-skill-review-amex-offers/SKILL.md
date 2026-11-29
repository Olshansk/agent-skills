---
name: olsh-skill-review-amex-offers
description: Add authorized eligible American Express offers, verify enrolled offers, and highlight valuable offers before expiry. Use for Amex Offers enrollment, reviews of enrolled deals, and recurring best-offer notifications, especially Amazon or Nordstrom rewards.
---

# olsh-skill-review-amex-offers

## Establish scope and access

- Check the applicable Amex Offers terms. For U.S. cards, [Amex prohibits unauthorized automated offer access and enrollment](https://www.americanexpress.com/en-us/benefits/offers/partner-terms/). User consent alone does not establish Amex authorization. Do not sign in, review the offer pages by automation, enroll offers, or schedule browser automation unless that authorization is verified for the exact tool and action.
- By default, have the cardholder enroll in the Amex app. Review offer emails or redacted screenshots they provide and highlight what fits their planned spending. Do not require them to share card or account details. The browser steps below apply only when the authorization above is verified.

- Use the current request or authorized scheduled task to establish permission to enroll offers. Treat this skill as procedure, not standing authorization.
- Read the currently available browser skill and runtime documentation. Use the authorized browser and fresh page observations, not hard-coded selectors, private endpoints, or injected bulk-click scripts. Never expose, copy, or store raw credentials or session cookies in model-visible files, chat, or this skill. Use only the browser's advertised secure authentication or password-manager flow, within current authorization and after any required action-time approval. Do not promise unattended reuse of a login.
- Open https://global.americanexpress.com/offers and verify authenticated access to the intended account. If sign-in, CAPTCHA, permissions, or unavailable computer access blocks progress, report the precise next step under the current confirmation rules. Never bypass the blocker or claim the account was reviewed.
- Use the currently selected card unless the user authorized another selection or broader scope. If enrollment on one card prevents enrollment on another and card choice is unresolved, ask before enrolling that offer. Refer to cards by user-recognizable non-sensitive labels; do not capture or disclose card numbers, account identifiers, balances, credentials, or security codes.

## Add available offers

1. Inspect available offers and their terms, including loading additional pages or scrolling through the complete list.
2. Enroll every available eligible, free offer covered by the user's authorization, regardless of whether it merits a notification. Click the observed offer-specific plus or Add to Card control; do not click unrelated plus controls.
3. Do not purchase, redeem points, open accounts, apply for financial products, incur charges, start subscriptions, grant persistent access, or agree to an unapproved commitment. If enrollment accepts a new legally binding agreement for a financial account, obtain the required action-time confirmation before acceptance. Continue independent read-only review and permitted enrollments.
4. Check the result after each action. On an uncertain outcome, inspect enrolled status before retrying. Avoid duplicate enrollment and repeated clicks against stale controls. Record skipped offers and the exact reason.
5. Re-scan the available list until all accessible pages have been covered and no eligible authorized offers remain. Distinguish completion from partial coverage, session expiry, a site error, or a rate limit. Stop rather than hammering the site.
6. Open https://global.americanexpress.com/offers/enrolled and verify the added offers are present. Review the entire accessible enrolled list, including older offers. Do not claim an offer was added merely because a click succeeded.

## Evaluate value and urgency

- Capture each candidate's merchant, exact benefit, minimum qualifying spend, currency, expiry date, repetition limit, maximum reward, eligible channel or location, material exclusions, enrollment status, and verified official link. Preserve whether the threshold is per transaction or cumulative and whether a specific payment method is required.
- Prioritize offers at useful everyday merchants, substantial rewards on modest spending, and offers fitting known plans. Give Amazon and Nordstrom particular attention. Do not imply the user should buy unnecessary items to earn rewards.
- Treat “Spend $40 or more, earn 1,000 Membership Rewards points, up to 3 times” at Amazon and “$50 off $200” at Nordstrom as examples of the user's interests, never as evidence those offers are currently available. For a verified repeatable offer, distinguish reward per qualifying use from total maximum and verify whether separate transactions are required.
- Calculate percentage savings only from the applicable qualifying spend and reward. Keep points in points unless a clearly labeled, justified redemption-value assumption is useful; never promise a cash value.
- Prioritize valuable offers expiring before the next planned review, then within 7 days, then within 30 days. Include an exceptional new offer with a later expiry when genuinely useful. Use full dates and the site's stated timezone; if absent, do not invent an exact expiry time.
- Do not infer unused rewards or remaining redemptions from enrollment alone. Label redemption progress unknown unless Amex explicitly shows it. Do not inspect unrelated transactions to fill the gap without authorization.

## Notify without noise

- Send results in the requested conversation/channel. Keep a short shortlist, normally up to five offers, ordered by urgency and practical value. Include merchant, benefit, qualifying spend, expiry, important restriction, enrollment status, and a verified link. State the useful next action, such as using the enrolled card for an already-planned purchase.
- Briefly state newly enrolled count and any partial coverage or important blocker when useful. Distinguish newly added, already enrolled, skipped, and unverified results.
- Compare with previous run results. Repeat an offer only if terms or status changed, it entered a materially more urgent expiry window, or the user requested repeats. Stay quiet on routine scheduled runs with no worthwhile changes unless the task requests a no-change report. Surface new access blockers that prevent the requested monitoring.
- Keep only minimal non-sensitive continuity data in the task's permitted persistent state: offer key or official URL, merchant, benefit, expiry, status, last verified date, and last notified urgency window. Do not write live account data into this reusable skill or its files.

## Scheduling setup

When asked to create a schedule, verify live read access first and check existing tasks to prevent duplicates. Use the supported automation tools, requested cadence, personal timezone, and notification destination. Keep the schedule separate from this skill; verify saved instructions, enabled status, and next-run time before claiming it is active. Include authorization and the same action boundaries in the scheduled instructions. If tools cannot create a task, report that limitation rather than substituting an unrequested external scheduler or merely claiming future monitoring.
