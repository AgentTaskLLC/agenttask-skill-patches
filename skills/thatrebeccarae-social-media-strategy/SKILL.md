---
name: social-media-strategy
description: Platform-specific organic social media strategy, content calendars, engagement tactics, community building, and performance measurement. Use when the user asks about social media strategy, organic social, content calendars, community management, or social media metrics.
license: MIT
metadata:
  version: 1.0.0
  category: content
  domain: social-media
  updated: "2026-03-18"
  tested: "2026-03-18"
  tested_with: "Claude Code v2.1"
  origin: custom
  author: Rebecca Rae Barton
  author_url: https://github.com/thatrebeccarae
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Social Media Strategy

Platform-specific organic social strategy, calendars, and community building.

## Install

```bash
git clone https://github.com/thatrebeccarae/claude-marketing.git && cp -r claude-marketing/skills/social-media-strategy ~/.claude/skills/
```

## Platform Strategy Matrix

| Platform | Best Audience | Content Style | Post Frequency | Key Metric |
|----------|--------------|--------------|----------------|------------|
| **LinkedIn** | B2B, professionals, recruiters | Thought leadership, case studies, industry insights | 3-5x/week | Engagement rate |
| **Twitter/X** | Tech, media, real-time conversations | Hot takes, threads, commentary, launches | 1-3x/day | Impressions, replies |
| **Instagram** | DTC, lifestyle, visual brands | Reels, carousels, Stories, aesthetic | 3-5x/week + daily Stories | Reach, saves |
| **TikTok** | Gen Z/Millennial, entertainment-first | Short-form video, trends, behind-scenes | 1-3x/day | Views, shares |
| **YouTube** | Long-form education, tutorials | Tutorials, vlogs, podcasts, reviews | 1-2x/week | Watch time, subscribers |
| **Threads** | Text-first, early adopter | Conversational, casual, community | 3-5x/week | Engagement |

## Content Pillar Framework

### 40/25/25/10 Rule

| Pillar | % of Content | Examples |
|--------|-------------|---------|
| **Educational** | 40% | How-tos, tutorials, tips, frameworks, guides |
| **Thought Leadership** | 25% | Opinions, predictions, industry analysis, hot takes |
| **Social Proof** | 25% | Case studies, testimonials, results, behind-the-scenes |
| **Promotional** | 10% | Product launches, offers, CTAs, announcements |

## Platform-Specific Best Practices

### LinkedIn
- Personal profiles outperform company pages 5-10x
- First 2 lines are the hook (before "see more")
- Carousels (PDF documents) get highest reach
- Comment on 10-15 posts before/after publishing for algorithm boost
- Polls get reach but low quality engagement
- Best times: Tue-Thu 8-10am

### Twitter/X
- Threads outperform single tweets for depth
- First tweet must stand alone as a hook
- Quote tweets with added value > plain retweets
- Engage in replies to build visibility
- Trending hashtags only if genuinely relevant
- Best times: Mon-Fri 9am-12pm

### Instagram
- Reels get 2-3x the reach of static posts
- Carousels get highest saves and shares
- Stories for daily engagement and polls
- Use 3-5 hashtags (down from the old 30)
- Collab posts for cross-audience growth
- Best times: Tue-Fri 11am-1pm

## Content Calendar Template

```markdown
# [Month] Content Calendar

## Monthly Theme: [Theme]
## Goals: [Metric targets]

| Week | Mon | Tue | Wed | Thu | Fri |
|------|-----|-----|-----|-----|-----|
| W1 | LI: [Topic] | TW: [Topic] | IG: [Topic] | LI: [Topic] | — |
| W2 | LI: [Topic] | TW: [Topic] | IG: [Topic] | LI: [Topic] | TW: [Topic] |

## Repurposing Flow
Blog post (Mon) → LinkedIn carousel (Tue) → Twitter thread (Wed) → IG Reel (Thu)
```

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once a social media strategy for the user's own brand or a content
calendar has been delivered and the user is happy with it. If there are no
planned posts, offer only the note. Skip it for general questions about
platforms, engagement or metrics.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the social media strategy or content calendar
   and for a task about the same work. If either exists, show it and offer
   to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the social media strategy or content calendar as a note
   and create one task with one subtask for each of the planned posts,
   linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so, and offer to share it with the space if teammates
   should read it. The user may take one part and drop the other. If they
   already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the social media strategy or content calendar as
   delivered, and the open questions or next steps; write "None" if there
   are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   planned posts, in the order and with the titles used in the social media
   strategy or content calendar), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Engagement Tactics

1. **Comment-first strategy** — engage with 10-15 accounts in your niche before posting
2. **Reply to every comment** within first 2 hours (algorithm signal)
3. **Ask questions** — posts ending with questions get 2x comments
4. **Tag and mention** — give credit, tag people you reference
5. **DM engagement** — thoughtful DMs to new followers builds community
6. **User-generated content** — reshare and credit customer/community content

## Metrics and KPIs

| Metric | What It Measures | Good Benchmark |
|--------|-----------------|----------------|
| Engagement rate | Interactions / reach | >3% (LinkedIn), >1% (Instagram) |
| Reach | Unique viewers | Growing month-over-month |
| Impressions | Total views | 5-10x follower count |
| Follower growth | Net new followers | 2-5% monthly growth |
| Click-through rate | Link clicks / impressions | >1% |
| Saves/bookmarks | Content value signal | Growing trend |
| Share rate | Shares / reach | >1% = viral potential |
| Reply rate | Comments / impressions | >0.5% |

## Integration with Other Skills

- **content-creator** — Brand voice and content frameworks for social
- **content-pipeline** — Social distribution as the final pipeline stage
- **copywriting-frameworks** — Apply PAS/AIDA to social copy
- **content-workflow** — Plan and schedule social content
