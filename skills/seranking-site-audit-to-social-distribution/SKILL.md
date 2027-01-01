---
name: site-audit-to-social-distribution
description: >
  Find weak pages, on-page issues, and content gaps on a website, then coordinate the fix end-to-end —
  drafting the rewritten page copy in a review document for feedback and approval, and drafting the
  supporting social posts. Works from an audit or crawl export the user supplies, or from reading the
  public pages. Use this skill whenever the user wants to act on a site/SEO audit by getting content
  fixed and promoted, or says things like "audit the site and help us fix the weak pages", "we need to
  rewrite these pages and approve the new copy", "coordinate a content refresh", "turn audit findings
  into an action plan with social distribution", or "which pages should we fix and how do we get the
  updates reviewed".
---

> Modified by AgentTask on 2026-12-31: removed the SE Ranking and Planable connections; it works from data you supply. See AGENTTASK-CHANGES.md.

# Site audit → coordinated rewrite + social distribution

Close the loop between *finding* SEO problems and *fixing and promoting* them. The rewritten page copy goes into a review document so it can be commented on and approved before anyone publishes it to the site; the social layer drafts posts that distribute the refreshed page.

## What you need

- The site's domain, and which pages matter most.
- An audit or crawl export, if the user has one from any SEO tool, and a Google Search Console export if available.
- Without an export, the public pages themselves: read them directly.

## Process

### 1. Get the audit — reuse before you start again
- If the user has a recent audit, use it. Note its date and tell the user how fresh it is — suggest a new one if it's more than a month or two old.
- Otherwise read the pages the user names, or the main pages from the site's menu and sitemap. Agree the number of pages first and say how many were read.

Then list the specific pages behind each issue. Focus on issues that move rankings and map to page copy: duplicate/missing titles & descriptions, missing H1s, thin content, plus technical flags (broken links, indexability, redirects).

### 2. Add competitive + demand context
For the pages worth fixing, understand what "good" looks like:
- What competing pages cover on these topics that this page doesn't. Read them, or use a keyword export if there is one (discard off-brand/junk gap terms).
- The search results for the page's target query — the dominant content format and features to match. Use web search where available.
- Subtopics and questions the rewrite should cover, from the export or from the questions shown in search results.

Give search volumes only when they come from the user's export.

### 3. Prioritise
Build a ranked fix list: **page URL → issue(s) → opportunity (target query, volume if known, gap) → effort**. Lead with pages that combine a real issue and real demand. Surface this list to the user and confirm which pages to draft.

### 4. Draft the rewritten copy in a review document
For each agreed page, write the improved copy (title, meta description, H1/H2 outline, and body or detailed section guidance grounded in steps 1–2). Put it in one review document per page, or one document with a section per page, in the format the user prefers. Put the live page URL at the top so reviewers know which page it maps to.

Give each page a status: `draft`, `in review`, `approved`. Apply the reviewers' changes in place, and mark a page approved only when the user says so.

**Keep the page-copy drafts separate from the social posts.**

### 5. Draft the social distribution layer
For each approved page refresh, draft social posts that announce or support it, per platform or as one shared text (a shared text must fit the strictest platform's length). Tie them to the same campaign with a label (e.g. "content-refresh").

**Scheduling — ask first.** Don't guess dates. Ask how the user wants the batch dated and offer: **spread evenly** across a window (e.g. the next 7 days, one post per slot at a sensible hour), a **fixed cadence/interval** (e.g. every weekday at 10:00, laid out from a start date they give), **manual** dates per post, or **no dates yet**. State the timezone. These are drafts: the user posts or schedules them in their own tool.

### 6. Hand off the publish step
The approved page copy is ready for whoever owns the website/CMS to publish — that step is manual. Summarise: which pages were drafted, their review/approval state, and the social posts ready to distribute them. Offer to read the pages again after changes ship to confirm the issues cleared.

## Content pointers: writing for keywords & AI visibility gaps

Keep these in mind when writing the page-rewrite copy and the supporting social content meant to target a specific keyword or close an AI-visibility gap:

- **Target one intent per post.** Pick a single keyword or question and answer that one thing clearly. Posts that try to cover everything rank and get cited for nothing.
- **Lead with the answer.** Put the takeaway in the first line, then support it. Skimmers and AI engines both extract the clearest, most self-contained statement — don't bury it.
- **Write the way people actually ask.** Phrase hooks, captions, and headers as real questions and plain-language answers. AI prompts are conversational, so natural phrasing beats keyword-stuffing.
- **Make claims quotable on their own.** AI tools lift snippets out of context, so each key sentence should stand alone — one idea, declarative, no "as mentioned above."
- **Be specific.** Numbers, concrete examples, named steps, clear definitions. Specificity is what gets cited and what sets you apart from generic content competitors already own.
- **Fill the gap, don't echo it.** If a competitor already owns a topic, find the sub-question or angle they're missing instead of repeating what's already ranking.
- **Stay consistent across surfaces.** Use the same terms and claims on social, your site, and your profiles so AI builds one coherent picture of what your brand is the answer for.
- **Keep it human.** It still has to read like a good post — optimizing for keywords or AI shouldn't make the writing robotic.

## Output

1. **Prioritised fix list** — page → issue → opportunity → effort.
2. **Page-copy drafts** — the rewritten copy in the review document, ready for comments and approval.
3. **Social distribution drafts** — posts supporting each refreshed page.
4. **Coordination summary** — what's approved, what's awaiting review, what's queued, and what needs to be published to the site.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_task` and `create_subtask`. Tool
names may carry a prefix. If there is no such connector, skip this section
silently and work exactly as the rest of this skill says.

**When:** after step 6, once the user has seen the coordination summary with
each page's review status and what still has to be published to the site.
Skip it if no page was drafted.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a task that already covers the prioritised fix list. If there is one,
   show it and offer to reuse it.
2. **Ask once, before the first write,** in two or three lines: that you can
   create one task for the prioritised fix list with one subtask for each of
   the pages still to be approved or published, how many there are, and the
   space and group (`list_spaces`, `list_task_groups`; suggest one, let the
   user pick). If the user already answered the AgentTask question for this
   job earlier in this session, use that answer and don't ask again. If they
   say no, go on without AgentTask and don't ask again.
3. **After their yes, create it** (`create_task`, then `create_subtask` for
   each of the pages still to be approved or published, in the order and
   with the titles used in the prioritised fix list). Put one sentence on
   the goal in the task description, and where the full text is. When
   reusing a task, add only the subtasks it lacks and keep what is already
   written there.
4. **Leave everything open.** Don't assign, start or close anything: the
   user and their team decide who does what.
5. **Say what was created or reused,** with its code or link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Tips

- Reuse a recent audit when there is one, and agree the number of pages before reading a large site.
- Ground every rewrite recommendation in audit + search-result evidence; don't assert "add 800 words" without a reason from the data.

## Edge cases & limits

- **Publishing to the website is out of scope.** This skill drafts and coordinates the copy; it does not push to a CMS. Be explicit about the handoff.
- **Reading pages is not a full crawl.** It misses pages nobody named and some technical faults. Say so.
- Re-auditing to verify fixes only reflects changes once they're actually published to the live site.
