# Website Flow

The order of work and the bar each step must reach. How to do each step is up to you. The commands are in [tools.md](tools.md).

## 0. Intake

Ask everything in one message:

- Who buys (the ideal customer) and what they must believe before they act.
- Product or brand first.
- Style, and any websites they like.
- What a visitor should do at the end (buy, inquire, book, call).
- Site language.
- What material they have (logo, product photos, copy, documents).

Read the shared `workspace/business.md` first, and the material they sent, and prefill a recommended answer to each question. Don't ask again what is already there. Where they don't answer, go on with your recommendation and say in one line what you used.

**Checkpoint:** the user confirms the answers. If their material (or an ads brief) already answers the questions, don't stop: note your assumptions and go straight to the visual reference, where the user approves everything at once. Write the business facts and the approved brand look into the shared `workspace/business.md`.

## 1. Structure

Write `work/brief.md` (business, buyer, goal, language, style direction) and `work/sitemap.md` (every page: URL, parent, page type).

- Plan from this business, its buyers and the user's references. Do not force an industry template.
- Everything the user provided is in the plan. Add what's missing; remove nothing without their OK.
- **Content inventory, before any design.** Read every file the user gave you, in full (every text file, every image, every video). Write `work/content.md`: each section, text block, form (with all its fields), flow, image and video, and the page and section it goes to. The designs and the build both follow this list.
- **Message, before any design** (pages that sell or collect leads). Write `work/message.md`:
  - **Pain points**: 3–6 problems the buyer has today, ranked by how much they cost them (money, time, risk, status). Each in the buyer's own words, taken from the user's material, reviews, sales notes, and in an ads workspace from `research/affiliate/funnels.md` (competitor ads and their bridge pages). No generic pains ("save time") unless the material says exactly that.
  - **Solution per pain**: what this product does about it, specifically (the feature, the mechanism, the number), and the proof the user can back. A pain with no answer is dropped or flagged to the user.
  - **Benefits**: each feature turned into what it changes for the buyer; for B2B, also what it changes for the buyer's business (revenue, retention, cost).
  - **Icon idea** per pain, solution and benefit: one clear metaphor each. These go on the icon sheet.
  - **Objections** and their answers (price, setup, fit, risk): they become the FAQ and the copy next to the form.
  The headline promises the outcome of solving the top pain. Keep every line short (rule 9).
- Every page has a nav and a footer. The main nav has 4–8 items. Put the rest in dropdowns or the footer.
- The home page says what they do, what they sell, why choose them, and how to buy or get in touch.
- Each product has its own page: description, photos, selling points, specs, a buy or inquiry button. Variants of one product (colour, size) share a page. Add category pages when there are many products.
- Include an FAQ, on the home or product pages, or as its own page when it is long.
- Local businesses show the address, phone, opening hours and a map.
- No empty pages. Every page has one purpose, and every page can be reached from the nav, the footer or a related page.
- Pages with the same structure and different content share one **page type** (all product pages, all articles). Design each page type once, then reuse it.
- For each page that should rank, pick one main keyword now with `votrix tools seo` (quote the cost first) and put it in the sitemap next to the page. Copy and headings are written around it; the SEO pass below finishes the rest. `noindex` pages (ad landers) skip this.

**Single landing, bridge or sales page:** the sitemap is one page (plus a thank-you page if there is a form). Keep a nav only if it serves the goal; one call to action repeated down the page usually converts better. If the page must stay out of search, add `<meta name="robots" content="noindex">` and leave it out of `sitemap.xml`.

## 2. Visual Reference

Every new page type, and every big redesign, starts from a visual reference. Write no code before you have it. Simple supporting pages (thank-you, privacy, terms, 404) need no reference of their own: build them in the approved style together with the main page.

### Benchmark Live Pages First

Before any design, study 3–5 professional sites that convert, so the design starts from proven structure and polish, not from a blank page:
- **A design leader** whose product type is close: Apple for a premium physical product, Stripe or Linear for software, a leading DTC brand for consumer goods, a top equipment maker for B2B hardware.
- **Category leaders**: the best-funded or best-known sellers in this market.
- **Competitors' landing pages** from competitor research (`<product>/research/affiliate/funnels.md`), when there are any.

Open each in a real browser: Claude in Chrome when you have it (navigate, scroll the whole page, take screenshots), otherwise `scripts/screenshot.py <url> --out design/benchmarks/ --widths 1440,390`. Capture the full page at desktop and mobile width, and close popups first. Save them in `design/benchmarks/` and write `design/benchmarks/notes.md`, one short block per site: what to borrow (section order, how the hero is framed, how pains and features are shown, icon style, CTA placement, how much text per section) and what not to.

Then make the designs below with the best 1–2 benchmark screenshots attached as layout references next to the product photos, and say in the prompt what to take from each. Benchmarks give structure, rhythm and finish; the content comes from `work/content.md` and `work/message.md`. Never copy a benchmark's text, images or logo.

- **The user named a site they like:** take full-page screenshots at desktop (1440) and mobile (390) width with `scripts/screenshot.py <url> --out design/<page-type>/ --widths 1440,390`. It waits for the network to go idle and scrolls slowly to the bottom and back so lazy images and scroll animations load. Close cookie banners and popups (`--click-selector`) if they cover the page. Open every screenshot and check it: blank blocks, half-loaded images or a covering popup mean you fix it and shoot again. Take layout and style from it, never its copy or images.
- **Competitor or market pages:** in an ads workspace, the bridge pages in `<product>/research/affiliate/funnels.md` show what pages in this market look like. Use them as references for structure and for what the buyer expects to see; take neither copy nor images.
- **No reference site:** make 2–3 full-page designs in clearly different directions. Attach the original photo of each product that appears, with a one-line appearance note (colour, material, shape, size), and say that the product looks like the attached photo. Open each result and compare the products against the originals.
  - Generate with the Votrix CLI, `votrix tools media run gpt-image-2.6` in edit mode with the product photos attached; don't use the agent's built-in image tool. Check the price with `votrix tools media explore gpt-image-2.6` and quote the whole batch once (for example 3 directions) before running.
  - Run the directions in parallel: start each with `--no-wait` (one prompt per direction), then collect them with `votrix tools runs get <run-id> --out design/<page-type>/`. Variations of one prompt go in a single run with `num_images`.

**What is not a reference:** a screenshot of a page you coded yourself, or "the product photos" alone. Coding first and screenshotting the result skips the design step and gives a generic template. If the Votrix CLI can't run (not logged in, no credits), say so and ask the user for a site they like; don't silently substitute another tool.

**A design covers the whole page:** every section in `work/content.md` for that page, top to bottom, not just the first screen. When you show the previews, add one line: "Covers all N items in content.md" (or name what isn't shown and why).

**Earlier designs or builds that don't cover the inventory are redone, not reused.**

### Conversion Page Pattern

A proven order for a page that sells or collects leads. Adapt it to the business and its benchmarks; drop what the material can't fill.

| Section | What it shows |
|---|---|
| Hero | Small eyebrow label, a big outcome headline (≤ 8 words, the top pain solved), one line, the primary CTA and a second softer one; the product large |
| Pain points | Straight after the hero, the most visible block on the page: 3–6 large cards, each a big icon or an image of the problem, the pain in 2–4 bold words and one line of what it costs. Muted or dark, so the solution after it feels like relief |
| Solution | The same pains, now solved: each pain card turns into its fix (before → after, crossed-out pain → answer, or a scroll transition), with the product in the picture |
| Features | Each feature shown: a product close-up, a short looping clip, an annotated product photo or a large icon, with a 2–4 word label and one line of what it changes for the buyer. For B2B, a second row for the business (revenue, retention, cost) |
| Contrast band | A dark or colour-filled block with one claim and the CTA, to break the rhythm |
| Proof you can touch | An interactive calculator, a comparison, before/after, or numbers the user gave |
| Specs | A short list beside a large product visual or video, only if the buyer needs them |
| Social proof | Testimonials, logos, reviews: only real ones the user provided |
| Final CTA | A bold band with the offer and the action |
| Form | The form next to an icon list of what happens after they submit, plus the answers to the main objections |

Every section follows one anatomy: eyebrow, short headline, at most one line of text, then a visual (icon grid, image, video, calculator). Icons mark every pain, benefit, feature and next step (rule 12).

**Make the pains and features land:**
- Pain and feature icons are large (64 px and up), not bullet-sized; one family from the icon sheet. Where a photo or clip shows the problem or the feature better than an icon, use it.
- Motion carries them: cards reveal in sequence as they scroll in, the pain → solution switch is animated, numbers count up, the product moves (parallax, rotation, a looping clip), cards lift on hover.
- Contrast carries them: the pain block is visually heavier than the sections around it, and the solution block brighter.

### Word Budget

Your own copy (the user's material and legal text aside) stays within:

| Element | Limit |
|---|---|
| Hero headline | 8 words |
| Hero line | 15 words |
| Section headline | 8 words |
| Section line | 20 words, one only |
| Card title (pain, feature, benefit) | 4 words |
| Card line | 12 words |
| A whole landing page | about 300 words before the FAQ and the form |

For Chinese, count about 1.5 characters per English word. Cut words, not sections: if it doesn't fit, it becomes a visual, a label, or goes in the FAQ.

Save references in `design/<page-type>/`. Treat the reference as a guide to style, structure and what each section says. Build the visuals from real material, not by tracing it.

**Checkpoint:** the user confirms the home page reference. If they don't like the style, show 2–3 clearly different directions side by side and let them pick. Then write the chosen style into `work/design.md`: colours and where each is used, fonts, spacing, tone, and how things move. Every later page follows it.

### Avoid the Generic Look

Too much text and decorative numbering are the quickest signs of an AI-built page:
- Each section: a headline of a few words and at most one or two short lines. Let the material carry it.
- No `01 / 02 / 03` labels, "Step 1" badges or numbered eyebrows on sections that aren't a real sequence. Where an item needs a marker, use an icon that says what it is about, all from the same set or sheet.
- If a paragraph explains what an image already shows, delete it.


Measure the build against the chosen reference, not against "clean". Signs it slid back to a template, to fix before showing:
- White page, centred or left headline, one red/blue button, thin grey dividers, one sans-serif font everywhere: the default look of every AI-built page.
- Something the user provided is missing from the page.
- Sections that are a heading plus three short lines, or cards inside cards.
- Thin content: a buyer about to spend money needs the product shown large and in use, what it does for them, proof, price or how to get it, and answers to their objections.

Put the reference and your screenshot side by side and list the differences in colour, type, spacing, imagery and density; fix them before the checkpoint.

## 3. Material

| What | What to do |
|---|---|
| The user's photos are good | Use them: crop, resize, colour-correct, compress (Pillow) |
| A product photo is poor (blurry, watermarked, wrong angle) | Regenerate it with the original as the reference (edit mode). Keep the shape, colour, logo and details exact |
| Scenes and mood photos the user doesn't have | Generate them |
| Video | Generate it when it serves the page: a keyframe image first, then `gemini-omni-flash` image-to-video by default (see [tools.md](tools.md) for settings and an approved fallback). For a full commercial-style film, consider `ui-film-flow` ([delegation.md](delegation.md)) |
| Decoration | CSS or SVG, never generated images |
| Icons | **Content icons** for every pain point, solution, benefit, feature and next step, and anything that would otherwise get a number: generate them in the design's style with the Votrix CLI (`votrix tools media run gpt-image-2.6`, edit mode with the approved design attached), **all in one image** as a grid sheet, then crop each with Pillow and remove the background. Never one at a time: separate runs never match and cost more. Plain lists without icons only for specs, legal text and long reference lists. **UI glyphs** (arrows, check, menu, play, close): an SVG icon set (Lucide, Heroicons, Phosphor), coloured with CSS |
| Logo | Only the user's. Never generate one |

### Icon Sheet

Generate the sheet with `votrix tools media run gpt-image-2.6` (edit mode, the approved design image attached), not the agent's built-in image tool. The sheet is deliberately one image, not parallel runs: that is what makes the icons match. Other independent images (scene photos, section visuals) run in parallel with `--no-wait`. Write the prompt yourself; take nothing from a fixed style list.
- **Style comes from the approved design**: attach the design image and describe what you see in it and in `work/design.md` (how things are rendered, line weight, colours with hex, mood). The icons should look as if they were drawn for that design.
- **Content comes from the page**: one icon per item that needs a marker, each a single clear metaphor for what that item says.
- **One family**: same rendering, perspective, detail level and visual weight; a plain background, an even grid, generous spacing.
- **Say what to leave out**: text, numbers, frames and backgrounds behind icons, and anything the design doesn't use.

Before cropping, check the sheet: readable at 32 px, one family, nothing cut off, no stray text. If one icon is off, regenerate the whole sheet so the set stays matched.

Rules:
- Generate only what a page uses.
- Images that belong together (icons, a set of feature illustrations, product variants) are made in one run, as a sheet or a batch with the same prompt and settings, so they match.
- Never cut material out of a design image, a screenshot or a reference site. (Cropping your own generated icon or asset sheet is fine.)
- Publish every image and video with `votrix tools files publish` and use the public URL. Record each URL in `work/assets.md`.

## 4. Build

Write plain HTML, CSS and JS in `site/`, unless the user wants something else.

- Build desktop and mobile. Check 1280, 1440 and 390 wide.
- Load the web font you chose, with `@font-face` or a font link. Never fall back to Arial.
- Content is visible on load. Never leave content transparent until it scrolls into view. A screenshot, or a visitor who doesn't scroll, must see the whole page.
- Motion is part of every build, not an extra: plan it with the design (what moves in the first screen, how sections enter, what scrolling drives, what responds to hover) and write it into `work/design.md`. Run `scripts/vendor-fx.sh site/vendor` for GSAP, ScrollTrigger and Lenis. Keep it smooth (transform and opacity only, 60 fps on a phone) and respect `prefers-reduced-motion`. A page with no motion is unfinished.
- A first-screen video uses a direct `src` with `autoplay muted loop playsinline`. Do not lazy-load it.
- Add tracking as you build: `data-track="<name>"` on the buttons that matter (inquiry, buy, book, call), and `window.votrix?.track?.("<outcome>")` where a real outcome is confirmed (form sent, payment done). Names use lowercase letters, digits and underscores, 1–40 characters.
- Copy is specific: real products, places and details. Headlines stay short. Never invent facts: no certificate numbers, years, MOQs, customers or reviews the user didn't give you.
- Avoid the template look: rows of icons in circles, three equal cards, three steps with arrows, rows of stat counters and trust badges, glowing AI orbs and sparkles.

**Changing one component:** if the user dislikes one part (the hero, a pricing table, an effect), build it alone in `work/playground/<component>.html`, which links the site's CSS. Show it, with options if useful. Merge it into the site only after the user confirms it, then check the whole page again.

## 5. Check

- Serve `site/` locally (`scripts/serve.sh site`, then `http://localhost:8080`, not `file://`) and take full-page screenshots at 1280, 1440 and 390 with `scripts/screenshot.py`. Open them and look for: blank areas, overflow, overlap, wrapped nav, a title over two or three lines, unloaded images or videos.
- Pages with video or scroll effects: also shoot several scroll positions (`--scroll-shots`).
- Pages that sell: count the words against the Word Budget and cut what is over. Look at the screenshots as a visitor: are the pain points the most visible block after the hero, does every feature have a picture, is any section text only? Fix before showing.
- Click every nav item, button and link: `scripts/check-links.py http://localhost:8080`. Fix every 404.
- Keep `work/sitemap.md` matching the real pages, and update `site/sitemap.xml`.

## 6. Deploy and Deliver

1. Check the size: `scripts/deploy-size.sh site`. `site/` is code only, and the zip is under 10 MB.
2. Deploy with `votrix tools site deploy site --name <site>`, using the site name recorded in `memory.md`.
3. Tracking is on by default; check the `tracking` field of the deploy response (or run `votrix tools site track enable <site>`). Open the live URL, check it, and click the tracked buttons once. Confirm with `votrix tools site track events <site>` that the events arrive.
4. Deliver: the live URL, the screenshots you checked, and the report. Add the site's domain and key pages to `workspace/business.md` and a line to `workspace/log.md`.

**Checkpoint:** after each finished page type, deliver a preview and wait for the user. Once a page type is approved, apply it to the other pages of that type without asking page by page. Before going live, show the whole site.

## Default Rhythm

1. Intake, structure, content inventory and message (pains → solutions), benchmark live pages, home page reference → confirm.
2. Home page → confirm. Then one page of each other type → confirm each.
3. Fill the remaining pages, check, deploy live.

If the user says "do it all at once", skip the waits but not the steps.

## SEO Pass

When the site is built, run the SEO pass on every indexed page (keywords were picked at the sitemap step):

1. Check each page's main keyword with `votrix tools seo` (demand, what competitor domains rank for) if it wasn't done at the sitemap step; add one or two related terms per page.
2. On each page, set:
   - `<title>`, meta description, one H1;
   - headings and body copy that answer what searchers want;
   - image `alt` text;
   - internal links;
   - canonical and Open Graph tags;
   - structured data where it fits (Organization, Product, FAQPage, LocalBusiness).
3. Update `site/sitemap.xml` and `robots.txt`, then redeploy.
4. For deeper research, content and measurement, use the local companion [seo-flow](../../seo-flow/SKILL.md) and its capability skills when installed. Implement approved page briefs here. A remote SEO specialist is optional when the user requests it; see [delegation.md](delegation.md).

## Where a Change Starts

| Change | Start at |
|---|---|
| Add a page or change the nav | 1. Structure. If the page fits an existing type, reuse it; otherwise steps 2–6 |
| The whole style is wrong | 2. Visual reference, new directions for the home page |
| One page type looks wrong | 2. Visual reference for that type only |
| One component looks wrong | The playground in 4. Build |
| Text, an image, a colour | Change it directly, then check and deploy |
| A form, booking or payment | [integrations.md](integrations.md) |
