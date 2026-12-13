---
name: olsh-skill-macbook-authentication
description: Handle an authorized website sign-in on the connected MacBook, preferring Google or GitHub and falling back to email or Google Voice.
---

# olsh-skill-macbook-authentication

1. Verify you are on the official site in the connected MacBook's Chrome session. Reuse a signed-in session for the intended account if one exists.
2. If sign-in is needed, try **Continue with Google** or **Continue with GitHub** first when offered and linked to the intended account. Prefer the account already signed in to that provider. Use a trusted-device or skip option only if the provider explicitly offers it for this sign-in and it does not change account security settings. Never bypass a required check.
3. If neither provider works, try email sign-in next, using supported saved-login autofill when applicable. Use Gmail for an email code. If email cannot complete the sign-in and the site offers SMS, check Google Voice through its connector if available, otherwise in the existing signed-in Chrome session at voice.google.com.
4. Match any code to the site, account, sender, and current attempt. Use it once in the exact sign-in through a supported input flow. Never save, reveal, or repeat passwords or codes.
5. Don't prompt for routine steps. If the provider still requires user action, stop at the required step and use the supported private handoff. Sign-in grants no permission for actions beyond the user's request.
