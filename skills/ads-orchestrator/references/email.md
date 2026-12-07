# Step 6 — Email Funnels

Write sequences for the lists the funnel pages fill (opt-in, lead form, buyers). Load them into the user's email tool (AWeber, Mailchimp, Brevo, Klaviyo…); never send to real people without approval.

## Funnel types

| Funnel | Purpose | Typical trigger |
|---|---|---|
| Welcome | Introduce the brand | Any new subscriber |
| Lead magnet delivery | Deliver the free resource, start the relationship | Opt-in |
| Lead nurturing | Build trust and educate | After welcome |
| Brand awareness | Recognition and positioning | Cold or new list |
| Educational | Teach about the product or category | Nurture stage |
| Authority | Credibility and expertise | Nurture stage |
| Social proof | Testimonials, reviews, cases (confirmed only) | Before the offer |
| Lead qualification | Find purchase-ready, high-value leads | Clicks, replies, surveys |
| First purchase | Turn subscribers into customers | Qualified or engaged |
| Waitlist | Build demand before launch | Product not yet available |

Start with welcome → lead magnet delivery → first purchase; add the rest as the list grows.

## Each sequence

`<product>/email/<funnel>.md`: trigger, audience, goal, number of emails and timing, then per email: subject (and 1–2 test subjects), preview text, body, one CTA with UTM (`utm_source=email&utm_campaign=<funnel>`), and the exit condition (purchased, booked).

- Write in the voice from `workspace/business.md`; facts and proof only from there.
- Include unsubscribe and the sender's postal address (CAN-SPAM/GDPR), and say on the opt-in what they'll receive.
- Track outcomes on the landing pages with the same event names as the ads, so email shows up as a source in KPI analysis.
