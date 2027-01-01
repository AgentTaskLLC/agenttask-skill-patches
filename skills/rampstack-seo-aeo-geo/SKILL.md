---
name: seo-aeo-geo
description: "Optimize content and site structure for AI-driven search experiences including AI overviews, large language model citations, generative answer engines, and AI assistants. Use this skill whenever the user wants to optimize for AI search, get cited by language models, appear in AI overviews, build llms.txt, structure content for AI extraction, or future-proof their SEO for the shift from blue links to AI answers. Triggers on AEO, GEO, AI search, AI SEO, AI overview, generative search, LLM optimization, llms.txt, AI citation, ChatGPT search, Perplexity, Gemini, Claude search, AI assistant optimization, answer engine. Also triggers when the user expresses concern about AI eating their organic traffic or wants to understand how to remain visible as search shifts."
category: seo-foundation
catalog_summary: "AI search optimization, llms.txt, extraction-friendly content"
display_order: 7
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# AEO and GEO

Answer Engine Optimization (AEO) and Generative Engine Optimization (GEO). Make content discoverable, extractable, and citable by AI search experiences.

This skill encodes principles. AI search products evolve fast. The principles age slower than the products.

---

## When to use

- Optimizing content for AI overviews and generative answer engines
- Building or updating llms.txt
- Structuring content so AI assistants can extract and cite it correctly
- Future-proofing a site as search shifts from blue links to AI answers
- Auditing whether existing content is AI-friendly
- Adding signals that help AI assistants identify the site as a trustworthy source

## When NOT to use

- Traditional on-page or technical SEO (use `seo-onpage` or `seo-technical`)
- Keyword research (use `seo-keyword`)
- Off-page authority and link building (use `seo-offpage`)

This skill stacks on top of those. Strong AEO/GEO requires strong fundamental SEO underneath.

---

## Required inputs

- The site or page to optimize
- The topic area or query types AI should cite the site for
- Access to inspect rendered HTML and structured data

---

## The framework: 5 layers

AI search visibility comes from five stacked layers. Each layer compounds.

### 1. Extractable content structure

AI systems extract facts and pull citations from content. Make extraction easy.

- **Direct answers.** Open major sections with a definitive 1 to 3 sentence answer to the question that section addresses. AI extracts the first answer it sees.
- **Question-headers.** Use H2s and H3s phrased as questions when natural. Mirrors how people prompt AI.
- **Atomic facts.** When stating a fact, state it once, clearly, with the supporting context next to it. AI struggles when claims are spread across paragraphs.
- **Tables and lists.** AI parses these reliably. Use them for comparisons, specs, steps, and data.
- **Definitions early.** When introducing a concept, define it inline. Do not assume the reader (or AI) saw a definition three pages ago.
- **Numbered steps.** For procedural content, number every step. Avoid prose disguised as instructions.

### 2. Citation worthiness

AI cites sources it considers authoritative. Earn that consideration.

- **Original data.** Surveys, studies, proprietary research, internal benchmarks. AI prefers primary sources over restatements.
- **Specific numbers.** "Roughly 40 percent" beats "many." Specific stats with sources beat round-number generalizations.
- **Named experts.** Author bios with credentials, links to professional profiles, schema-marked-up Person entities.
- **Date stamps.** Publication date AND last-updated date, both visible AND in schema. AI heavily weights recency for time-sensitive queries.
- **Methodology disclosure.** When stating a finding, briefly note how it was reached. AI rewards transparency.
- **Citations of other sources.** Linking to authoritative sources you used builds reciprocal credibility.

### 3. Structured data depth

Schema is how you speak machine-readable language. AI assistants parse it heavily.

- **Schema.org types** appropriate to content (Article, FAQPage, HowTo, Recipe, Product, Organization, Person, LocalBusiness, etc.)
- **Required AND recommended properties** filled in (most sites only fill required, leaving signal on the table)
- **Person schema** for authors, with `sameAs` links to verifiable profiles
- **Organization schema** on the homepage with logo, contact, social links
- **FAQPage schema** for content with genuine question-answer pairs
- **HowTo schema** for procedural content
- **BreadcrumbList schema** site-wide
- Validates in Schema.org Validator AND Rich Results Test (some properties differ)

### 4. AI-readable accessibility

Beyond traditional SEO, AI tools need access patterns of their own.

- **llms.txt at the site root.** A markdown file at `/llms.txt` describing the site's content, key URLs, and what topics the site covers. See [`references/llms-txt-guide.md`](references/llms-txt-guide.md).
- **llms-full.txt** (optional) - a complete content dump for AI training and context, if the site permits it.
- **robots.txt allowing AI crawlers.** Decide explicitly which AI crawlers to allow (GPTBot, ClaudeBot, Google-Extended, PerplexityBot, etc.) or disallow. Do not block by default if visibility matters.
- **Clean HTML semantics.** Semantic tags (`article`, `section`, `nav`, `main`) help AI parse structure.
- **Avoid client-side-only rendering for critical content.** Many AI crawlers render less reliably than Googlebot.

### 5. Real-world entity signals

AI builds knowledge graphs and prefers entities with multiple consistent signals.

- **Wikipedia entry** if the brand or person qualifies for notability (do not force this; it requires genuine notability)
- **Wikidata entry** for the entity, with consistent properties
- **Consistent NAP** (Name, Address, Phone) across all citations
- **Brand mentions across multiple authoritative sources.** AI cross-references entity claims across the open web.
- **Social profile schema** linking owned profiles via `sameAs` properties
- **Reviews and reputation signals.** Aggregate ratings on Google Business, Trustpilot, industry-specific review sites where applicable

---

## Workflow

1. **Audit current state.** Run the 5-layer framework against the existing site. Score each.
2. **Identify the priority queries.** What questions should AI cite this site for? List 10 to 20.
3. **Test current AI visibility.** Query each of the major AI products (those relevant to the audience) with the priority questions. Note which sources they cite, or state the gap per the data-availability rule.
4. **Identify gaps.** Is the site cited? On which queries? Why does it lose to the cited sources?
5. **Layer-by-layer plan.**
   - Fix extractable structure on top 20 priority pages
   - Add citation-worthy signals (original data, expert authorship, methodology)
   - Deepen schema implementation
   - Build/update llms.txt
   - Strengthen entity signals
6. **Implement and re-test.** AI products update frequently. Re-test priority queries quarterly.

---

## Failure patterns

- **Treating AEO/GEO as separate from SEO.** Strong fundamental SEO is a prerequisite. AI cites pages, not magic.
- **Stuffing FAQ schema on pages that have no genuine FAQs.** Search engines and AI alike penalize manufactured FAQ blocks.
- **Hiding key content behind heavy JavaScript.** AI crawlers render less reliably. Server-render or pre-render critical content.
- **Optimizing for one AI product only.** Different products use different ranking and citation logic. Optimize for the principles, not for one product's quirks.
- **Ignoring entity strength.** Content alone, with no real-world entity signals, will not get cited reliably for branded or expertise-related queries.
- **Treating llms.txt as a magic bullet.** It helps, but it is one of many signals.
- **Static optimization.** AI products evolve faster than search algorithms historically did. Re-audit at least quarterly.

---

## Output format

Default output is a markdown plan at `aeo-geo-strategy.md`. Structure:

1. Current AI visibility audit (which queries cite the site, which do not)
2. 5-layer scorecard
3. Priority queries (the 10 to 20 the site should be cited for)
4. Layer-by-layer remediation plan
5. Implementation roadmap
6. Re-test schedule (quarterly)

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** once the plan `aeo-geo-strategy.md` has been delivered with its
remediation plan and implementation roadmap and the user has seen it. Skip
it when the job was a single piece, such as only writing an llms.txt file.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the AEO and GEO strategy plan and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the AEO and GEO strategy plan as a note and create one
   task with one subtask for each of the implementation roadmap steps,
   linked to the note; the space and group (`list_spaces`,
   `list_task_groups`; suggest one, let the user pick); and who will be able
   to see the note. A new note is private to the user unless the tool is
   told otherwise: say so, and offer to share it with the space if teammates
   should read it. The user may take one part and drop the other. If they
   already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the AEO and GEO strategy plan as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   implementation roadmap steps, in the order and with the titles used in
   the AEO and GEO strategy plan), with one sentence on the goal in its
   description, and link the note to it (`link_entities`). When reusing a
   task, add only the subtasks it lacks. If the note is private and the task
   is not, say so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

---

## If required data is unavailable

This skill's output depends on data, measurements, or tool results it cannot generate on its own. When a required input, tool, or data source is unavailable or unverifiable, the sanctioned output is the deliverable with the gap stated: what was needed, what was actually obtained or verified, and which parts of the output are affected. Fabricating, estimating, or interpolating a required number to complete the deliverable is never sanctioned. A stated gap is a complete answer.

---

## Reference files

- [`references/llms-txt-guide.md`](references/llms-txt-guide.md) - How to write a useful llms.txt, with examples.
- [`references/extraction-friendly-patterns.md`](references/extraction-friendly-patterns.md) - Content patterns that AI extracts cleanly, with before/after examples.
