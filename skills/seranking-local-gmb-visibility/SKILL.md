---
name: local-gmb-visibility
description: "Review local search visibility city by city from ranking data the user uploads, and turn it into local social content, including Google Business Profile posts written to a file. Use this skill whenever the user wants to grow a business's presence in a specific city or cities and pair it with local social, or says things like \"we want to show up in local search\", \"create Google Business Profile posts\", \"local SEO plus social for our locations\", or \"how are we ranking city by city and what should we post locally\"."
---

> Modified by AgentTask on 2026-12-31: SE Ranking and Planable calls removed. See AGENTTASK-CHANGES.md.

# Local + Google Business Profile visibility

Pair city-level ranking data with local content, including Google Business Profile posts, so a business can see how it ranks in each target city and publish location-relevant content against it.

> **Scope note.** This skill covers **city-level keyword rankings** (from data the user supplies) and **local social/Google Business Profile content** (as drafts in a file). Listings management, review monitoring and local rank grids are not part of this workflow. Set expectations accordingly.

## Prerequisites

- City-level rankings: an export from any rank tracker the user has, or positions the user reads from live results and pastes in. Search Console query data for city-bearing keywords also helps.
- The user provides: business domain, the target city/cities, the core local keywords (e.g. "emergency plumber [city]"), and which profiles they post to.

## Process

### 1. Scope the locations and terms
Confirm the cities, the local keywords per city, the business domain, and which profiles are in scope (Google Business Profile and/or social). For multi-location, list each location explicitly.

### 2. Set up the city-by-city ranking table
- Create `local-rankings.csv` with columns `date,city,keyword,position,local_pack_position,url,source`.
- Fill it from the user's export. If there is none, give the user the list of keyword and city pairs to check and ask them to paste the positions they see. Record the date and the source of every row.
- Do not guess positions. A missing value stays blank.

### 3. Read local performance
- Average position and number of keywords in the top 10 per city, and movement between dates when there is more than one.
- How local competitors rank for the same terms, when the export includes them.
- A public web search for the main term plus the city shows who is present locally. Treat it as context, not as a measured position: results differ by searcher location.
- Local keyword gaps: terms competitors cover on their public pages that this business does not.

### 4. Build the local content plan
Translate the rankings + gaps into location-relevant content: service-area posts, local proof and reviews-style content (written as posts, since review data isn't pulled here), neighbourhood/landmark references, local offers, and answers to local intent. Tailor copy per city — generic content underperforms locally.

### 5. Write the content drafts
- Write all posts to `local-posts.md`, grouped by city, each with: profile (Google Business Profile or social), text, suggested image, source keyword, and proposed date.
- **Scheduling: ask first.** Offer to spread posts evenly across a window, use a fixed cadence, take manual dates per post, or leave them undated. State the timezone used.
- Nothing is published by this skill. The user copies the drafts into their own profile or scheduler after reviewing them.

### 6. Track and iterate
Add a new dated set of rows per city when the user has fresh rankings, compare, and adjust the content plan toward the cities/terms with the most headroom.

## Content pointers: writing for keywords & AI visibility gaps

Keep these in mind when creating local social and Google Business Profile content meant to target a specific keyword or close an AI-visibility gap:

- **Target one intent per post.** Pick a single keyword or question and answer that one thing clearly. Posts that try to cover everything rank and get cited for nothing.
- **Lead with the answer.** Put the takeaway in the first line, then support it. Skimmers and AI engines both extract the clearest, most self-contained statement — don't bury it.
- **Write the way people actually ask.** Phrase hooks, captions, and headers as real questions and plain-language answers. AI prompts are conversational, so natural phrasing beats keyword-stuffing.
- **Make claims quotable on their own.** AI tools lift snippets out of context, so each key sentence should stand alone — one idea, declarative, no "as mentioned above."
- **Be specific.** Numbers, concrete examples, named steps, clear definitions. Specificity is what gets cited and what sets you apart from generic content competitors already own.
- **Fill the gap, don't echo it.** If a competitor already owns a topic, find the sub-question or angle they're missing instead of repeating what's already ranking.
- **Stay consistent across surfaces.** Use the same terms and claims on social, your site, and your profiles so AI builds one coherent picture of what your brand is the answer for.
- **Keep it human.** It still has to read like a good post — optimizing for keywords or AI shouldn't make the writing robotic.

## Output

1. **Local ranking table**: `local-rankings.csv`, with cities, keywords, dates and sources.
2. **City-by-city ranking snapshot** with competitor context.
3. **Local content drafts** — Google Business Profile posts and local social posts in `local-posts.md`, grouped by city.
4. **Iteration notes** — which cities/terms to prioritise next.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the city-by-city ranking snapshot, the drafts in
`local-posts.md` and the iteration notes have been delivered and the user
has answered the scheduling question. Each subtask is a draft for the user
to review and publish; AgentTask publishes nothing.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the local visibility plan and for a task about
   the same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the local visibility plan as a note and create one task
   with one subtask for each of the post drafts, linked to the note; the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick); and who will be able to see the note. A new note is private
   to the user unless the tool is told otherwise: say so, and offer to share
   it with the space if teammates should read it. The user may take one part
   and drop the other. If they already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the local visibility plan as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   post drafts, in the order and with the titles used in the local
   visibility plan), with one sentence on the goal in its description, and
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

- Rankings are a snapshot. Always show the date and source beside them.
- Localise copy genuinely (neighbourhoods, local events, real service areas). Recycled national copy is the most common local-content failure.

## Edge cases & limits

- **No listings management, review monitoring or local rank grid.** City-level keyword positions are the substitute for "local ranking performance".
- **Post results** are not measured here. The user can export Google Business Profile performance and bring it back for step 6.
- Posts are drafts in a file; publishing is the user's step.
