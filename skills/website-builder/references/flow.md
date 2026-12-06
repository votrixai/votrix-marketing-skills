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

- **The user named a site they like:** take full-page screenshots at desktop (1440) and mobile (390) width with `scripts/screenshot.py <url> --out design/<page-type>/ --widths 1440,390`. It waits for the network to go idle and scrolls slowly to the bottom and back so lazy images and scroll animations load. Close cookie banners and popups (`--click-selector`) if they cover the page. Open every screenshot and check it: blank blocks, half-loaded images or a covering popup mean you fix it and shoot again. Take layout and style from it, never its copy or images.
- **Competitor or market pages:** in an ads workspace, `<product>/research/funnels.md` and its screenshots show what pages in this market look like. Use them as references for structure and for what the buyer expects to see; take neither copy nor images.
- **No reference site:** make 2–3 full-page designs in clearly different directions. Attach the original photo of each product that appears, with a one-line appearance note (colour, material, shape, size), and say that the product looks like the attached photo. Open each result and compare the products against the originals.
  - Generate with the Votrix CLI, `votrix tools media run gpt-image-2.6` in edit mode with the product photos attached; don't use the agent's built-in image tool. Check the price with `votrix tools media explore gpt-image-2.6` and quote the whole batch once (for example 3 directions) before running.
  - Run the directions in parallel: start each with `--no-wait` (one prompt per direction), then collect them with `votrix tools runs get <run-id> --out design/<page-type>/`. Variations of one prompt go in a single run with `num_images`.

**What is not a reference:** a screenshot of a page you coded yourself, or "the product photos" alone. Coding first and screenshotting the result skips the design step and gives a generic template. If the Votrix CLI can't run (not logged in, no credits), say so and ask the user for a site they like; don't silently substitute another tool.

**A design covers the whole page:** every section in `work/content.md` for that page, top to bottom, not just the first screen. When you show the previews, add one line: "Covers all N items in content.md" (or name what isn't shown and why).

**Earlier designs or builds that don't cover the inventory are redone, not reused.**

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
| Video | Generate it when it serves the page: a keyframe image first, then image-to-video. For a full commercial-style film, consider `ui-film-flow` ([delegation.md](delegation.md)) |
| Decoration | CSS or SVG, never generated images |
| Icons | **Content icons** for bullet points, feature lists and anything that would otherwise get a number: where they help the page, generate them in the design's style with the Votrix CLI (`votrix tools media run gpt-image-2.6`, edit mode with the approved design attached), **all in one image** as a grid sheet, then crop each with Pillow and remove the background. Never one at a time: separate runs never match and cost more. Skip icons where a list reads fine without them. **UI glyphs** (arrows, check, menu, play, close): an SVG icon set (Lucide, Heroicons, Phosphor), coloured with CSS |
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
- Click every nav item, button and link: `scripts/check-links.py http://localhost:8080`. Fix every 404.
- Keep `work/sitemap.md` matching the real pages, and update `site/sitemap.xml`.

## 6. Deploy and Deliver

1. Check the size: `scripts/deploy-size.sh site`. `site/` is code only, and the zip is under 10 MB.
2. Deploy with `votrix tools site deploy site --name <site>`, using the site name recorded in `memory.md`.
3. Tracking is on by default; check the `tracking` field of the deploy response (or run `votrix tools site track enable <site>`). Open the live URL, check it, and click the tracked buttons once. Confirm with `votrix tools site track events <site>` that the events arrive.
4. Deliver: the live URL, the screenshots you checked, and the report. Add the site's domain and key pages to `workspace/business.md` and a line to `workspace/log.md`.

**Checkpoint:** after each finished page type, deliver a preview and wait for the user. Once a page type is approved, apply it to the other pages of that type without asking page by page. Before going live, show the whole site.

## Default Rhythm

1. Intake, structure, home page reference → confirm.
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
4. Longer content (articles, ongoing rank tracking, AI-search visibility) can go to the SEO specialist agent. See [delegation.md](delegation.md).

## Where a Change Starts

| Change | Start at |
|---|---|
| Add a page or change the nav | 1. Structure. If the page fits an existing type, reuse it; otherwise steps 2–6 |
| The whole style is wrong | 2. Visual reference, new directions for the home page |
| One page type looks wrong | 2. Visual reference for that type only |
| One component looks wrong | The playground in 4. Build |
| Text, an image, a colour | Change it directly, then check and deploy |
| A form, booking or payment | [integrations.md](integrations.md) |
