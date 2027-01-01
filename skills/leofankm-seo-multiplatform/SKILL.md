---
name: seo-multiplatform
description: >
  Multi-platform SEO analysis covering TikTok SEO, Visual Search (Google Lens),
  Reddit/Forum SEO, and Video SEO (YouTube). Evaluates cross-platform presence
  and optimization opportunities beyond traditional web search. Use when user
  says "TikTok SEO", "visual search", "Google Lens", "Reddit SEO", "video SEO",
  "YouTube SEO", "multi-platform", or "cross-platform SEO".
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Multi-Platform SEO Analysis

## Overview

Traditional SEO focuses on Google web search. Multi-platform SEO optimizes visibility across **all discovery surfaces** where users find content in 2025-2026.

---

## A. TikTok SEO

### Key Statistics
- TikTok is the **most visited website globally** (2025)
- **64% of Gen Z** uses TikTok as a search engine
- TikTok introduced **image ALT text** support (April 2025)

### Ranking Factors (by importance)
1. **Completion rate** — Most important signal; viewers watching to the end
2. **Caption keywords** — TikTok indexes caption text for search
3. **Hashtags** — 3-5 precise hashtags outperform 15+ generic ones
4. **On-screen text** — OCR-indexed, appears in search results
5. **Voice/audio transcription** — Speech is transcribed and indexed
6. **Engagement signals** — Shares > Comments > Likes (weighted order)

### Optimization Checklist
- [ ] First 3 seconds contain a strong hook (question, surprise, promise)
- [ ] Loop-friendly format (ending flows into beginning)
- [ ] 3-5 precise hashtags (mix of broad + niche)
- [ ] Keywords in caption AND on-screen text
- [ ] ALT text on images (April 2025 feature)
- [ ] Cross-link: embed TikTok videos on website
- [ ] Schema: `SameAs` linking TikTok profile from Organization schema

---

## B. Visual Search (Google Lens)

### Key Statistics
- Google Lens: **12-20 billion visual search queries/month** (2025)
- **60% of Gen Z** prefers visual search for product discovery
- **Circle to Search + Gemini 3** (Feb 2026): multi-object simultaneous recognition

### Google Lens Optimization
- [ ] Filename matches content: `red-running-shoe-nike-mens.jpg` not `IMG_20250301.jpg`
- [ ] ALT text matches computer vision interpretation of image
- [ ] Clean backgrounds, minimal text overlay on product images
- [ ] Multiple angles for physical products
- [ ] High resolution ≥800px on longest side
- [ ] Schema: `ImageObject` with `contentUrl`, `caption`, `creator`
- [ ] Google Merchant Center integration for products

### Visual Search Readiness Score
| Signal | Weight |
|--------|--------|
| Descriptive filenames | 25% |
| ALT text alignment with visual content | 25% |
| Image quality/resolution | 20% |
| Schema markup (ImageObject) | 15% |
| Merchant Center presence | 15% |

---

## C. Reddit/Forum SEO

### Key Statistics
- Reddit consistently appears in Google's top results for opinion/comparison queries
- Google values "authentic human discussion" signals (Helpful Content alignment)
- **High volatility**: Reddit visibility dropped Jan 2025, then recovered

### Optimization Strategy
- [ ] Genuine participation in relevant subreddits (not promotional)
- [ ] Comprehensive, well-sourced answers (not one-liners)
- [ ] Link to authoritative sources naturally
- [ ] Build karma and account age for credibility
- [ ] Schema: `DiscussionForumPosting` on owned forum/community pages
- [ ] Monitor brand mentions on Reddit for reputation signals

### For Owned Community/Forum Pages
- [ ] Implement `DiscussionForumPosting` schema
- [ ] Ensure server-side rendering of discussions
- [ ] Add author attribution and timestamps
- [ ] Enable pagination with proper rel=next/prev or infinite scroll with SSR

---

## D. Video SEO (YouTube)

### Key Statistics
- YouTube algorithm shifted to **"sustained satisfaction"** over raw view counts
- Key metrics: average watch duration, return viewer rate, interaction depth
- YouTube Shorts now indexed in Google Search results

### Optimization Checklist
- [ ] Chapters/Key Moments with timestamps in description
- [ ] Closed captions (auto + edited for accuracy)
- [ ] Keywords in title, description first 200 chars, and tags
- [ ] Custom thumbnail (high CTR signal)
- [ ] End screens and cards linking to related content
- [ ] Schema: `VideoObject` with `@id`, `name`, `description`, `thumbnailUrl`, `uploadDate`, `duration`
- [ ] Schema: `SeekToAction` for enabling key moments in search
- [ ] Embed videos on relevant website pages

### YouTube SEO Signals
| Signal | Weight |
|--------|--------|
| Average watch duration | Highest |
| Click-through rate (thumbnail) | High |
| Return viewer rate | High |
| Comments and engagement | Medium |
| Keyword relevance | Medium |
| Channel authority | Medium |

---

## Multi-Platform Presence Score (0-100)

| Category | Weight |
|----------|--------|
| TikTok presence & optimization | 25% |
| Visual Search readiness | 25% |
| Reddit/Forum presence | 20% |
| Video SEO (YouTube) | 30% |

### Scoring by Business Type
| Business Type | Priority Platforms |
|---------------|-------------------|
| E-commerce | Visual Search (40%), TikTok (30%), YouTube (20%), Reddit (10%) |
| SaaS/Tech | YouTube (35%), Reddit (30%), TikTok (15%), Visual Search (20%) |
| Local Service | Google Lens (35%), YouTube (30%), TikTok (25%), Reddit (10%) |
| Publisher | Reddit (30%), YouTube (30%), TikTok (25%), Visual Search (15%) |

---

## Output

Generate multi-platform analysis with:
1. **Multi-Platform Presence Score: XX/100**
2. **Platform breakdown** (TikTok, Visual Search, Reddit, YouTube scores)
3. **Cross-platform synergies** (how platforms reinforce each other)
4. **Priority recommendations** by business type
5. **Quick wins** (1-week improvements)
6. **Schema recommendations** for cross-platform linking

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the multi-platform analysis has been delivered, with its
presence score, platform breakdown, priority recommendations and quick wins,
and the user has seen it.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the multi-platform SEO analysis and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the multi-platform SEO analysis as a note and create
   one task with one subtask for each of the recommendations and quick wins,
   linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so, and offer to share it with the space if teammates
   should read it. The user may take one part and drop the other. If they
   already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the multi-platform SEO analysis as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   recommendations and quick wins, in the order and with the titles used in
   the multi-platform SEO analysis), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
