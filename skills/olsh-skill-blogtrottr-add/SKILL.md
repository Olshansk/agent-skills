---
name: olsh-skill-blogtrottr-add
description: Add existing RSS or Atom feeds to the user's Blogtrottr account, checking for duplicates and verifying enabled email delivery. Use for requests to subscribe to feeds through Blogtrottr, including dictated spellings such as blogtorr. Does not create or repair feed generators.
---

# olsh-skill-blogtrottr-add <!-- omit in toc -->

Turn an existing feed URL or an unambiguous feed name into a verified email subscription at https://blogtrottr.com.

Example: `Use $olsh-skill-blogtrottr-add to subscribe me to the combined OpenAI feed.`

## Contents <!-- omit in toc -->

- [Resolve the feed](#resolve-the-feed)
- [Add without duplicates](#add-without-duplicates)
- [Verify delivery settings](#verify-delivery-settings)

## Resolve the feed

- Use URLs supplied by the user or established in the current conversation. For a feed name from the RSS repository, resolve it through `~/workspace/rss-feeds/README.md` and `feeds.yaml`; use the published XML URL, not a local path or GitHub file-view page.
- When asked for a combined/main feed, select that feed alone. Do not subscribe separately to all its categories. The combined OpenAI subscription is the motivating example; look up its current endpoint rather than assuming an old URL or subscription ID is still correct.
- Where permitted, retrieve the endpoint once and check for parseable RSS/Atom, a feed title, and article entries/links. HTTP 200 alone may be a login or challenge page. Record redirects when comparing subscriptions, but preserve query parameters that distinguish feeds.
- If local retrieval is unavailable, Blogtrottr's own feed discovery can validate the feed. If neither can confirm it, explain the result without claiming validity. An old newest article alone does not prove the feed is broken.
- Resolve missing or genuinely ambiguous feed choices before subscribing. Creating or repairing a generator is a separate task.

## Add without duplicates

1. Use an available Blogtrottr connector if one exists; otherwise use the supported browser tool and its current documentation. Reuse the user's signed-in Blogtrottr session. Derive controls and URLs from the live page rather than saved element indices or guessed private API endpoints.
2. Check the selected account and recipient shown by Blogtrottr. Use the account's existing recipient for “my email.” Ask only if the recipient is missing or ambiguous. Let the user complete login, MFA, or a required challenge when necessary; do not put passwords, cookies, email addresses, or account-specific subscription IDs in this skill.
3. Search existing subscriptions by feed URL, including known redirects; titles alone are not reliable. If the matching subscription is already enabled, return its existing link. If it is paused, a request to subscribe authorizes enabling that matching subscription. Leave unrelated subscriptions and their settings alone.
4. For a missing subscription, use the site's add/subscribe flow. Default new subscriptions to **ASAP** email delivery unless the user requests a digest or another schedule. Keep an existing enabled subscription's schedule unless the user asks to change it. Submit once when the feed and recipient match the request; an explicit subscription request already authorizes this routine action, subject to the tool's own confirmation rules.
5. If submission times out or its result is unclear, inspect the subscription list before trying again. Retry only when absence is confirmed; if the outcome remains uncertain, stop and report it rather than creating duplicates. For multiple feeds, process and checkpoint them one at a time.

## Verify delivery settings

- Reopen the saved subscription or refresh its details after submission. Confirm the feed URL, intended recipient, enabled status, and schedule from persisted state. A submit click or success toast alone is insufficient.
- If email verification is pending, report **pending confirmation**, not enabled delivery. Do not claim an email was received unless delivery was actually checked with appropriate access.
- If login, plan limits, or a site error blocks completion, retain the confirmed results and state the exact remaining step. Do not purchase an upgrade or change plans as part of adding a feed.
- Return the subscription management link and the verified schedule. For an existing match, say it was already subscribed. Follow the browser tool's screenshot requirements for proof of a mutation, without exposing unrelated subscriptions or account details.
