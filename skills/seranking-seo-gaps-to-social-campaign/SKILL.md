---
name: seo-gaps-to-social-campaign
description: "Turn search-opportunity data into a social campaign written to a file. Use this skill whenever the user wants to convert SEO research into social content (keyword gaps, competitor wins, ranking losses, question keywords, or new topic opportunities) and have the posts drafted with proposed dates. Trigger on things like \"what should we post based on our SEO data\", \"turn these keyword gaps into posts\", \"our competitor is ranking for X, make social content about it\", \"repurpose our ranking opportunities into a campaign\", \"build a social campaign from search demand\", or \"fill the calendar based on what people are searching\"."
---

> Modified by AgentTask on 2026-12-31: SE Ranking and Planable calls removed. See AGENTTASK-CHANGES.md.

# SEO gaps → social campaign

Connect search demand (where the gaps live) to a social campaign. The goal is a focused campaign whose every post is grounded in real search demand, not a generic brainstorm.

## Prerequisites

- **Keyword data:** an export of the target's ranking keywords, and ideally one per competitor, from any SEO tool or Search Console.
- The user provides: target domain, market/country (default `us`), the platforms to write for, and ideally 1–3 competitor domains. Number of posts defaults to 6 if unspecified.

## Process

### 1. Scope the campaign
Confirm: target domain, country, competitors (optional), which platforms, how many posts, and any campaign window.

### 2. Discover opportunities
Save your working notes as you go.

- **The target's keyword export** — the current footprint and best existing keywords. The target's own strong/striking-distance keywords are often the most on-brand campaign fuel, so mine these first.
- **Competitors** — confirm the real organic competitors with the user (3–5 at most).
- **Keyword comparison** — the core gap list, from comparing the exports: keywords competitors rank for that the target does not. Filter to keep it useful (e.g. informational/commercial intent, volume > a sensible floor, difficulty the domain can realistically win). **Then judge relevance, not just the numbers** — competitor gap lists are noisy and surface off-brand junk (glossary entries, follower-farming terms like "free followers", unrelated blog tangents). Discard anything that isn't a topic the target could credibly post about; a high-volume term the brand has no business addressing is not an opportunity. If a strict filter returns almost nothing, loosen one threshold or try another competitor rather than forcing a campaign out of junk.
- **Related terms and questions** — expansion terms and real questions people ask, from web search, public forums and any People Also Ask questions the user pastes. **Question keywords are gold for social hooks** — they map directly to post openers. Look at **several seeds (3–5 core topics) and aggregate** rather than trusting one.
- **Web search** for the 2–4 strongest themes — read the intent so the social angle matches what searchers actually want.
- **Ranking losses (if the user has rankings from two dates):** compare them to find terms that slipped. A recovering or slipping keyword is a strong "we have something to say" social trigger. Without two dates, skip this and rely on the gap analysis above.

### 3. Cluster into themes, then into angles
Group the keywords/questions into 3–6 content themes. For each theme, write a one-line rationale tied to the data (volume, gap size, intent, or a ranking move). Then translate each theme into concrete social angles — a question keyword becomes a hook, a comparison term becomes a carousel, a how-to becomes a tips post.

Surface the themes to the user **before** drafting, so they can steer.

### 4. Draft the posts
Write platform-appropriate copy for each post (see length/format norms below). Vary hooks and formats across the batch — don't repeat one structure. Keep each post traceable to its source keyword/question so the user understands the "why".

| Platform | Length | Notes |
|---|---|---|
| LinkedIn | ~3,000 chars | Professional, can be long-form, line breaks |
| Instagram | ~2,200 chars | Visual-first; hashtags at end or first comment; requires media |
| Facebook | shorter performs better | Conversational |
| X/Twitter | 280 chars | Punchy |
| TikTok | ~2,200 chars | Casual, trend-aware |

Show all drafts in a preview before creating anything, unless the user said "just create them".

### 5. Write the campaign file
Write all posts to `campaign-posts.md`, grouped by platform, each with: text, hashtags or first comment if any, suggested image or video, source keyword, and proposed date.

- When one text is used across platforms, keep it within the strictest limit (X's 280 characters), or write separate copy per platform.
- **Scheduling: ask first.** Offer to spread posts evenly across a window, use a fixed cadence from a start date, take manual dates per post, or leave them undated. State the timezone used.
- Nothing is published by this skill. The user copies the drafts into their own scheduler or accounts after reviewing them.

### 6. Confirm and hand off
Report how many drafts were written, the proposed schedule, and anything still missing (e.g. Instagram needs media). Offer to report on the campaign later from the user's own exports (the `seo-ai-social-report` skill).

## Content pointers: writing for keywords & AI visibility gaps

Keep these in mind when creating social content meant to target a specific keyword or close an AI-visibility gap:

- **Target one intent per post.** Pick a single keyword or question and answer that one thing clearly. Posts that try to cover everything rank and get cited for nothing.
- **Lead with the answer.** Put the takeaway in the first line, then support it. Skimmers and AI engines both extract the clearest, most self-contained statement — don't bury it.
- **Write the way people actually ask.** Phrase hooks, captions, and headers as real questions and plain-language answers. AI prompts are conversational, so natural phrasing beats keyword-stuffing.
- **Make claims quotable on their own.** AI tools lift snippets out of context, so each key sentence should stand alone — one idea, declarative, no "as mentioned above."
- **Be specific.** Numbers, concrete examples, named steps, clear definitions. Specificity is what gets cited and what sets you apart from generic content competitors already own.
- **Fill the gap, don't echo it.** If a competitor already owns a topic, find the sub-question or angle they're missing instead of repeating what's already ranking.
- **Stay consistent across surfaces.** Use the same terms and claims on social, your site, and your profiles so AI builds one coherent picture of what your brand is the answer for.
- **Keep it human.** It still has to read like a good post — optimizing for keywords or AI shouldn't make the writing robotic.

## Output

1. A short **content plan** the user can scan: theme → source keyword/question (with volume/difficulty) → platform → angle.
2. The **drafts file**, `campaign-posts.md`.
3. Optional: save a `campaign-brief.md` to the outputs folder if the user wants something to circulate.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the content plan and `campaign-posts.md` have been delivered
and the handoff in step 6 (number of drafts, proposed schedule, missing
media) has been given. Each subtask is a draft for the user to review and
publish; AgentTask publishes nothing.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the social campaign plan and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the social campaign plan as a note and create one task
   with one subtask for each of the post drafts, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so, and offer to share
   it with the space if teammates should read it. The user may take one part
   and drop the other. If they already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the social campaign plan as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   post drafts, in the order and with the titles used in the social campaign
   plan), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Tips

- Never invent search volume or difficulty. If the uploads do not have it, mark it unknown rather than guessing — the credibility of the plan depends on it.
- Relevance beats volume. A 320-volume question your brand can answer brilliantly will outperform a 50k-volume term that has nothing to do with the product.
- Match intent to platform: informational questions → educational posts; commercial/comparison terms → proof, demos, comparisons.
- Posts are drafts in a file. Say this explicitly so the user knows nothing goes live.

## Edge cases & limits

- **Ranking-loss detection needs rankings from two dates.** Without them, the campaign is built from competitor gap analysis (still strong, just not loss-driven).
- This skill drafts the social copy directly; it does not produce a content-optimisation score.
- **Instagram/visual platforms require media.** Mark those posts "needs media" with a suggestion.
