# SERP Overlap Methodology

> Adapted from `AgriciDaniel/claude-seo`'s `seo-cluster/references/serp-overlap-methodology.md` (MIT). AgentTask changed the input source back to ordinary web search results.

## Core Principle

Two keywords that return the same Google results should be targeted by the same page.
Two keywords that return completely different results need separate pages. This is the
foundation of SERP-based clustering — using Google's own ranking decisions to determine
content architecture rather than relying on keyword text similarity or stemming.

## Scoring Algorithm

### Step 1: Collect SERP Data

For each keyword in the candidate set, get the top 10 organic results from the
assistant's web search tool, or from results the user pastes:

- Include the target country in the search where the tool allows it, and note it if it does not.
- Web search order can differ from Google's. Treat overlap scores as an estimate.
- Extract only organic result URLs (ignore ads, featured snippets, PAA, knowledge panels).
- Normalize URLs: strip protocol, trailing slash, and query parameters (except meaningful ones like `?id=` for product pages).
- Store as a set of 10 URLs per keyword.

### Step 2: Pairwise Comparison

For each pair of keywords (A, B):
1. Retrieve the URL sets: `urls_A` and `urls_B`.
2. Compute overlap: `shared = urls_A intersection urls_B`.
3. Score: `overlap_score = len(shared)`.

### Step 3: Apply Thresholds

| Overlap Score | Relationship | Action |
|--------------|-------------|--------|
| 7-10 | **Same post** | Merge keywords into one target page. Use higher-volume keyword as primary. |
| 4-6 | **Same cluster** | Place in same spoke cluster. May be separate posts or same post depending on volume difference. |
| 2-3 | **Interlink** | Place in adjacent clusters. Create cross-cluster internal links. |
| 0-1 | **Separate** | Different clusters entirely or exclude from current pillar topic. |

### Step 4: Handle Ambiguous Scores (3-4 Range)

Scores in the 3-4 range require tiebreaking:
1. Check domain overlap (same domains but different pages = closer relationship).
2. Check intent alignment (same intent category = lean toward same cluster).
3. Check volume ratio (if one keyword has 10x+ more volume, it likely deserves its own post).
4. When in doubt, keep in same cluster with separate posts (err toward cohesion).

## Optimization Strategy

Full pairwise comparison of N keywords means N*(N-1)/2 comparisons, but only N
searches, because each keyword's results are fetched once and cached (see § Caching).
Reduce unnecessary checks further:

### Pre-Grouping

1. Classify all keywords by intent (Informational, Commercial, Transactional).
2. Group keywords that share the same head term (e.g., "CRM software" variants).
3. Only run pairwise SERP comparison within pre-groups.
4. Cross-check boundary keywords (highest volume in each group) across groups.

### Skip Rules

- If keywords A and B are both long-tail variants of the same head term AND share
  the same intent, assume overlap 4-6 (same cluster) without checking SERP.
- If keywords are in different intent categories, assume overlap 0-2 unless they
  share a head term.
- Verify assumptions with spot-check SERP comparisons (sample 20% of skipped pairs).

## Scoring Matrix Format

Store the overlap data as a symmetric matrix in `03-cluster-assignment.md` (or as
JSON in an evidence dump if more than ~30 keywords):

```json
{
  "serp_matrix": {
    "keywords": ["keyword-a", "keyword-b", "keyword-c"],
    "scores": [
      [10, 5, 1],
      [5, 10, 3],
      [1, 3, 10]
    ]
  }
}
```

Diagonal is always 10 (a keyword overlaps perfectly with itself).

## Anti-Patterns

1. **Never cluster by text similarity alone.** "Dog training tips" and "dog training
   classes" may have completely different SERPs despite similar text. This is the
   2019-era methodology and it manufactures cannibalisation when shipped today.
2. **Never use stemming-only grouping.** "Run" and "running" may target different
   intents entirely.
3. **Never assume related searches belong in the same cluster.** Verify with SERP data.
4. **Never ignore SERP feature differences.** If keyword A triggers a local pack and
   keyword B triggers a featured snippet, they likely need different content types
   even with moderate URL overlap. (Web search usually returns organic results only;
   ask the user to paste the results page when this matters.)
5. **Never treat all domains equally.** Wikipedia and Reddit appear in many SERPs.
   Consider filtering out ubiquitous domains (top 5 most common) before scoring, or
   weighting domain-specific results higher.

## Data Source Priority

1. **Results the user pastes or uploads** for the target country.
2. **The assistant's web search**, one search per keyword.

## Caching

Within a single clustering session, cache all SERP results. If keyword A's results
are fetched for the A-B comparison, reuse them for the A-C, A-D, ..., A-N comparisons.
This means each keyword's SERP is fetched **exactly once** regardless of how many
pairs it participates in — total SERP fetches = N (number of keywords), not
N*(N-1)/2 (number of pairs). Persist the cache to the skill's evidence folder for the run
so a re-run on the same keyword set within the same day reuses the result.
