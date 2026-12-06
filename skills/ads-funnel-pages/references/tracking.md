# Funnel Tracking

Track every hop with the same event names so the whole path can be read as one funnel.

## Event Names

| Event | Where | How |
|---|---|---|
| `visit` | Every page | Automatic (Votrix tracking, on by default at deploy) |
| `presell_cta_click` | Presell CTAs | `data-track="presell_cta_click"` |
| `content_cta_click` | SEO content CTAs | `data-track="content_cta_click"` |
| `go_redirect` | Go page, before leaving | `window.votrix?.track?.("go_redirect")` |
| `lead_cta_click` | Landing page CTAs | `data-track="lead_cta_click"` |
| `optin_submitted` | Opt-in form success | `window.votrix?.track?.("optin_submitted")` |
| `lead_submitted`, `booking_done`, `purchase_done` | Confirmed outcomes | `window.votrix?.track?.("<name>")` |

Names: `[a-z0-9_]{1,40}`. Add a suffix for variants only when you need to compare them on one page (`presell_cta_click` is enough when each angle has its own presell URL).

## UTM and Click IDs

- Every ad's final URL carries `utm_source`, `utm_medium`, `utm_campaign`, `utm_content` (the creative or angle id) and the platform's click macro where available.
- Presell CTAs keep the query string when linking to the go page. Add this once per presell:

  ```html
  <script>
    document.querySelectorAll('a[href*="go."]').forEach(function (a) {
      if (!location.search) return;
      var u = new URL(a.href);
      new URLSearchParams(location.search).forEach(function (v, k) { if (!u.searchParams.has(k)) u.searchParams.set(k, v); });
      a.href = u.toString();
    });
  </script>
  ```
- The go page forwards the query string to the destination (built into `templates/go.html`).

## Default: Votrix `site track`

Each host is its own Votrix site, so read each site, or follow one visitor path per site:

```bash
votrix tools site track events <presell-site> --by campaign --period 7d
votrix tools site track funnel <presell-site> --steps visit,presell_cta_click --by content
votrix tools site track events <go-site> --event go_redirect --by campaign
votrix tools site track funnel <lander-site> --steps visit,lead_cta_click,lead_submitted --by source
```

Conversions that happen on someone else's checkout (affiliate offers) are not visible to Votrix tracking: take them from the network's report or a tracker's postback.

## Optional: an Affiliate Tracker (BeMob, Voluum, RedTrack…)

Use one when the offer lives on another domain, when you rotate several offers or landers, or when the ad network needs server-to-server conversion postbacks.

1. In the tracker, create the traffic source (with its click-ID macro), the offer (the affiliate URL with the tracker's `{clickid}` in the sub-ID parameter), the lander (the presell URL) and the campaign.
2. The ad points at the tracker's campaign URL (or straight at the presell with the tracker's landing-page script for no-redirect tracking).
3. The go page's `DESTINATION` is the tracker's click URL (for example `https://<tracking-domain>/click/1`). Keep Votrix tracking on as well; the two counts should roughly agree.
4. Set the affiliate network's postback to the tracker, and the tracker's postback to the ad network.
5. Test: one click through the whole path, then a test conversion if the network allows, and see it in the tracker.

Record the tracker, campaign IDs and postback status in `<product>/state.json` (never API keys). Keep tracker scripts identical for all visitors; never use a tracker's bot or geo filters to show reviewers a different page.
