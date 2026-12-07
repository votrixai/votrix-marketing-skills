# Website Integrations

Some features need an account only the user can open, such as a mail sender, a booking calendar or a payment provider. You can't sign up for them. The user signs up and gives you a key. You store it and wire the feature.

## Steps

1. **Choose the service.** Recommend one from the table below unless the user already uses another (for example an existing AWeber list or Calendly link).
2. **Tell the user exactly what to get**, in one message:
   - where to sign up;
   - which key or ID to copy, and roughly where it is in their dashboard;
   - whether it costs money;
   - anything to set up there first, such as verifying a sending domain or creating the event type.

   Prefer options that need no key, such as an embed or a hosted link, when they are enough.
3. **Store the key** as a site env var. Ask the user to put it in a local `.env` file that is git-ignored, then:
   ```bash
   votrix tools site env set <site> --from-file .env
   ```
   Secrets never go into front-end code, `site/` files, `memory.md`, git or your replies.
4. **Wire it.** A secret is used only server-side, in a function in `site/api/` that reads `process.env`. The page calls `/api/<name>`. Public IDs and embeds (a booking widget, a GA4 measurement ID, a Stripe Payment Link, a hosted form action) go straight into the page.
5. **Deploy.** If the deploy reports `missing_env`, set the listed variables and deploy again.
6. **Test it live:**
   - send a real form and confirm the email arrived;
   - pay once in the provider's test mode;
   - open the booking.

   Add `window.votrix?.track?.("<outcome>")` where the outcome is confirmed. Report the result.
7. **Record it** in `memory.md`: the service, the env var names (never the values) and the pages that use it.

## Common Services

| Need | Default | The user provides |
|---|---|---|
| Contact or inquiry form to email | Resend, with `site/api/contact.js` sending the mail | API key, the inbox address, a verified sending domain (or Resend's test sender for a start) |
| Booking | Cal.com embed or link (or the user's Calendly) | The booking link. No key for an embed |
| Payment, simple | Stripe Payment Link | The link. No key |
| Payment, custom checkout | Stripe Checkout through `site/api/checkout.js` | Secret key (test key first), product and price IDs |
| Newsletter / email list | Brevo or Mailchimp, through `site/api/subscribe.js`; an existing AWeber list can use its hosted form action | API key and list ID, or the AWeber list name |
| Google Analytics | GA4 tag in the page | Measurement ID (`G-…`) |

Votrix tracking (`votrix tools site track`) is on for every site already. GA4 is only for users who want it as well.

A form function validates the input, rejects empty or oversized fields, adds a hidden honeypot field against spam, and returns a clear error the page can show.
