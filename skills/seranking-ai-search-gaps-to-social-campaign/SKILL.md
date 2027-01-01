---
name: ai-search-gaps-to-social-campaign
description: >
  Find the AI-search prompts and topics where a brand is invisible (or losing to competitors),
  then turn those gaps into a social campaign and set up before/after tracking. Works from AI-visibility data
  or AI answers the user supplies.
  Use this skill whenever the user wants to improve how their brand shows up in AI answers (ChatGPT,
  Perplexity, Gemini, Google AI Overview, AI Mode) through content, or says things like "what should we
  post to get cited by AI", "where are competitors winning in AI answers and we're not", "create content
  for the prompts we're missing", "improve our AI visibility with social", "AEO/GEO content plan", or
  "turn our AI search gaps into posts". Always activate when AI-search visibility is the goal and social
  content is the way to work on it.
---

> Modified by AgentTask on 2026-12-31: removed the SE Ranking and Planable connections; it works from data you supply. See AGENTTASK-CHANGES.md.

# AI-search gaps → social campaign

See which prompts and narratives a brand owns, which competitors own, and which are wide open — then draft social content that stakes a claim in the missing narratives, and instrument it so impact is measurable.

> **Scope note (read this).** The data here covers brand presence, link presence, share of voice, and the prompts behind them. It does **not** measure sentiment. Do not report or imply sentiment from it. Social content is one lever on AI visibility — LLM citation is also driven by website content and authority, which is outside what this skill publishes.

## What you need

- **AI-visibility evidence**, from one of these:
  - an export or paste from whatever AI-visibility tool the user already has; or
  - answers the user copies from the AI engines for an agreed list of prompts (15–30 is enough to start). Note the engine, the country and the date for each.
  - Where web search is available, you can also run the prompts as searches to see which pages and brands come up. Label that as web search, not as an AI engine's answer.
- The user provides: target domain + brand name, country (default `us`), competitor domains + brand names (up to 10), and optionally which engines to focus on (Google AI Overview, AI Mode, ChatGPT, Perplexity, Gemini).

If there is no evidence yet, write the prompt list first and ask the user to collect the answers.

## Process

### 1. Resolve the brand and scope
Confirm the exact brand name as it would appear in an answer, and the same for each competitor. Confirm the target platforms.

### 2. Baseline AI visibility
- From the evidence, count for each engine how many prompts mention the brand, and how many cite its domain as a source.
- Do the same for each competitor. Build a quick heatmap (rows = brands, columns = engines).
- If this is the first snapshot, report the values as a baseline and do **not** present any change as real growth.
- State the number of prompts, the engines and the dates. A small hand-made sample shows direction, not a precise share.

### 3. Find the prompt gaps
For the target and each competitor, list the prompts that mention the brand by name and the prompts where the domain is cited as a source.

Compare: cluster prompts by topic, then mark each cluster as **owned** (target appears), **contested** (target + competitors), or **missing** (competitors appear, target doesn't). The missing and contested clusters are the campaign targets.

- **AI prompts have no useful search volume** — they're conversational queries, not search keywords. That is expected and is **not** a signal of low value. Judge a cluster by topical relevance and by *which brands the LLM cites*, never by search volume.
- **Validate brand-name matches.** A brand can surface in loosely related answers ("best year planner", a person's name, etc.). Read the answer text and flag ambiguous matches rather than counting them as real presence.
- Note *where* the target sits when it does appear (e.g. cited 4th of 6 in "best X" answers) — moving up within contested prompts is as valuable as entering missing ones.

### 4. Turn gaps into content hypotheses
For each target cluster, write a hypothesis: *"If we publish clear, citable content asserting [brand] in [narrative], we should start appearing for prompts like [examples]."* Translate each into social angles that make the brand's position explicit and quotable — definitions, head-to-head comparisons, "X vs Y", myth-busting, FAQ-style answers. LLMs favour clear, structured, attributable claims, so write social copy that states the position plainly rather than burying it.

Present the clusters and hypotheses to the user before drafting.

### 5. Draft the posts
Write platform-appropriate copy and give it to the user as one table or file: cluster, platform, copy, visual idea, date. Give the batch one label (e.g. "AI-visibility") so the campaign is easy to isolate when measuring.

**Scheduling — ask first.** Don't guess dates. Ask how the user wants the batch dated and offer: **spread evenly** across a window (e.g. the next 7 days, one post per slot at a sensible hour), a **fixed cadence/interval** (e.g. every weekday at 10:00, laid out from a start date they give), **manual** dates per post, or **no dates yet**. State the timezone. These are drafts: the user reviews them and posts or schedules them in their own tool.

### 6. Set up before/after measurement
This is what makes the loop real:

- **Keep the prompt list.** Save the exact prompts, engines, country and dates from step 2 in a file, so the same check can be repeated.
- **Periodic re-checks:** after the campaign has run, ask the user to collect the same answers or export again, and compare with the baseline.
- **Social side:** ask for the campaign posts' numbers from each platform's own analytics to show the engagement the content earned.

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

1. **AI visibility snapshot** — overview metrics + the share-of-voice heatmap.
2. **Prompt-gap clusters** — owned / contested / missing, with example prompts and the competitor(s) winning each.
3. **Content plan** — cluster → hypothesis → platform → angle.
4. **Post drafts**, labelled, in a table or file.
5. **Tracking plan** — the saved prompt list and the metrics to collect again later.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the snapshot, prompt-gap clusters, content plan, post drafts
and tracking plan have been delivered and the user has answered the
scheduling question. Each subtask is a draft for the user to review and
post; AgentTask publishes nothing.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the AI visibility campaign plan and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the AI visibility campaign plan as a note and create
   one task with one subtask for each of the post drafts, linked to the
   note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so, and
   offer to share it with the space if teammates should read it. The user
   may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the AI visibility campaign plan as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   post drafts, in the order and with the titles used in the AI visibility
   campaign plan), with one sentence on the goal in its description, and
   link the note to it (`link_entities`). When reusing a task, add only the
   subtasks it lacks. If the note is private and the task is not, say so:
   teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Tips

- Report zero as zero. If an engine returns no prompts for a brand, say so — don't estimate.
- Recommend re-running monthly and diffing — AI visibility moves slowly, so a single snapshot isn't a verdict.

## Edge cases & limits

- **No sentiment.** This data doesn't measure how a brand is *talked about*, only whether/where it appears. If the user wants sentiment, say this data does not show it.
- **Social is indirect.** Appearing in AI answers is heavily influenced by citable web content. This skill drives the social lever and tracks the result; it cannot publish or score website pages.
- **Answers vary.** AI engines give different answers from one run to the next. Ask for the same prompt more than once when a decision depends on it.
- Posts are drafts — the user publishes them.
