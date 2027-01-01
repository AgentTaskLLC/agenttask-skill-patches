---
name: founder-competitors
description: >-
  Maps every competitor and the gap they leave. Finds the direct competitors,
  indirect ones and the substitutes a buyer would use instead, from public
  sources only, and records what each sells, at what price, how they position
  themselves and what their customers complain about in public reviews, every fact
  with a link. Ends with a positioning map and the gap the new business can own.
  Use when the user says "who are my competitors", "is this market crowded", "what
  else is out there", "competitor analysis", "find the gap", or "who am I up
  against".
argument-hint: "[city or market]"
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# founder-competitors

Every buyer already solves this problem somehow. This skill finds out how, what
they pay, and what they hate about it, so the new business starts with a gap
instead of a guess.

## The rules

- **Public sources only, every fact linked.** Websites, price pages, menus, app
  store and Google Maps listings, review sites, Reddit, news. If a source cannot be
  reached, say so. Never invent a competitor, a price, a rating or a review.
- **Read, do not scrape.** Read pages as a person would. Respect each site's terms.
- **Quotes are verbatim**, short, with the link. They are research, never
  testimonials.

## Step 1: who is there

From `founder/idea.md` (write it first if missing; see `/founder-board` step 0):

| type | what it means | example for a matcha café |
| --- | --- | --- |
| Direct | sells the same thing to the same buyer | other matcha bars within walking distance |
| Indirect | a different product for the same job | the coffee shops on the same street |
| Substitute | how buyers solve it without a business | matcha powder at home, canned drinks |

Aim for 5 to 10 direct and indirect, plus the main substitutes. For a local
business, search the map for the exact area; for online, search how a buyer would
("best <thing> for <who>", "<thing> alternative").

## Step 2: the facts

One row per competitor in `founder/competitors.csv`:

`name,type,url,location_or_channel,price_of_comparable_item,what_it_sells,positioning_line,rating,review_count,source_date`

`positioning_line` is their own headline or tagline, copied. Price is for the item
closest to what the new business sells, with what it includes.

## Step 3: what their customers say

For the top 3 to 5, read their reviews (1 to 3 stars first, then the "love it,
but..." 4 stars). Note recurring complaints as themes with counts and one or two
linked quotes each. Mark a theme thin if it has under three reviews.

## Step 4: the map and the gap

Write `founder/competitors.md`:

1. The table (from the CSV), sorted by how directly each competes.
2. Price range: lowest, median, highest for the comparable item.
3. A positioning map in text: two axes that matter to this buyer (price and
   convenience, quality and speed...), where each competitor sits.
4. The complaints, ranked, with links.
5. **The gap**: what nobody does well that this business could, tied to the
   evidence. If there is no gap, say so plainly; that is the most useful result
   this skill can give.
6. The threat: who could copy the new business fastest, and how.

## Output

`founder/competitors.csv`, `founder/competitors.md`. Next: `/founder-consumer`
uses the complaints to write real objections; `/founder-pricing` uses the price
range.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 4, once `founder/competitors.csv` and
`founder/competitors.md` are written and the user has seen the map and the
gap.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the competitor report. If there is one, offer
   to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the competitor report as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so, and offer to share it with the space if teammates
   should read it. If the user already answered the AgentTask question for
   this job earlier in this session, use that answer and don't ask again. If
   they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the competitor report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
