---
name: seo-ai-visibility
description: GEO. Finding the real questions buyers ask (Reddit, forums, AI fan-out), testing whether ChatGPT, Claude, Perplexity and Google AI Overview recommend us for them, what they say about us and which sources they cite, period over period. Read when looking for topics from questions, or when the user asks whether AI recommends them.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# AI visibility

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


Answers: what do buyers ask, does AI recommend us when they ask it, what does it say about us, and where does it get its information?

## Finding the questions

Collect real questions, not ones we'd like people to ask:
- **Reddit and forums, by web search:**
  - `site:reddit.com <category> recommend`, `best <category> for <situation>`, `<competitor> alternatives`, `<category> vs`;
  - Quora;
  - the industry's own forums and communities.

  Read the threads for:
  - how people phrase the question;
  - what they hesitate over;
  - which brands others recommend, and why.

  Keep the thread URL with each question.
- **People Also Ask and related searches** from `google_results`.
- **AI fan-out:** the searches ChatGPT and Claude ran while answering. They are the sub-questions a page should answer.

## The question set

A fixed set, asked again each period, so results compare:
- Cover each product line. Mix these kinds:
  - category ("best X");
  - situation ("best X for Y", with **one** qualifier, never stacked);
  - pain ("I have problem Z, what tool or service helps?". Without that ending, AI explains methods and names no product);
  - competitor comparison and alternatives;
  - buying checks (price, integrations, is it worth it).
- Add a few questions naming us ("<us> vs <competitor>", "is <us> any good"). These only show how AI describes us. **They never count toward the recommendation rate**, because AI always mentions a brand it is asked about.
- One question per intent. Rewording a question changes little in what AI searches.
- Test each question: if AI recommended a competitor instead of us here, would we lose a sale? If not, drop it.
- Write questions in the market's language, as a person would type them.
- Save the set as `ai-visibility/questions-vN.md`, with:
  - numbered questions;
  - the source of each (thread URL, PAA, fan-out);
  - the models used;
  - the region.

  Changing the set makes `vN+1`. Keep unchanged questions' numbers. Never edit an old version.

## Running it

- `chatgpt_answers`, `claude_answers`, `perplexity_answers` and `ai_overview` each take up to 30 questions per call. Run the platforms together.
- Treat failed or unavailable platform results as missing, not as brand absence; report the successful-question denominator per platform.
- Pick models from `ai_models` that support web search; keep them the same across periods.
- Read each result file and return a table per question and platform. If the host supports helpers and delegation is authorized, one helper may read each file; otherwise process them locally in chunks:
  - who is recommended;
  - who is only mentioned;
  - us: recommended / mentioned / absent;
  - what it says about us, quoted;
  - cited URLs;
  - fan-out searches.

## Reading it

- **Recommendation rate** per platform: the share of non-brand questions where we are recommended. Put it beside the main competitors' rates.
- **What AI says about us:** what is right, what is wrong or outdated. Wrong facts trace back to a source; find it.
- **Where AI gets its information:** group cited sources into our site, competitor sites, third-party reviews and lists, Reddit and communities, and other. The most cited third-party pages are targets for `seo-offpage`.
- **Questions where we are absent** are topics. Their fan-out is the outline's skeleton (`seo-page-writing`).
- No AI Overview for a question is a result. Record it as "none".

## Records

- Save `ai-visibility/YYYY-MM-DD.json`: the set version, models, and per question and platform the recommended brands, cited URLs and fan-out.
- Save `ai-visibility/YYYY-MM-DD.html` as the report.
- Append rows to `history.csv`: recommendation rate per platform for us and the main competitors, with the set version in `note`.
- Add the absent questions to `pools/questions.md` with their source.
- Compare with earlier periods on the questions both share, and chart the trend. Mark version changes on the chart.
