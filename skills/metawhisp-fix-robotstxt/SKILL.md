---
name: fix-robotstxt
parent: best-aeo-skill
description: Patch robots.txt to explicitly allow 27 AI bots (GPTBot, ClaudeBot, PerplexityBot, Google-Extended, etc.). Diff-aware — never overwrites existing rules. Use when the user asks to "allow AI bots", "fix robots.txt", or "patch robots".
---

> Modified by AgentTask on 2026-12-31: the absent patch script replaced by steps the assistant does. See AGENTTASK-CHANGES.md.

# fix-robotstxt — sub-skill

Patch `/robots.txt` to explicitly Allow the 27 AI bots that drive AI search citations.

## When to invoke
- "Allow GPTBot in my robots.txt"
- "Fix robots.txt for AI bots"
- "Make sure ChatGPT can crawl my site"
- "Allow Claude to read my site"

## Bots allowed by default (27 total)

| Provider | User-agents |
|----------|------------|
| Google | Googlebot, Google-Extended, GoogleOther |
| OpenAI | GPTBot, ChatGPT-User, OAI-SearchBot |
| Anthropic | ClaudeBot, anthropic-ai, Claude-Web, Claude-User, Claude-SearchBot |
| Perplexity | PerplexityBot, Perplexity-User |
| Apple | Applebot, Applebot-Extended |
| Meta | FacebookBot, Meta-ExternalAgent |
| You.com | YouBot |
| Cohere | cohere-ai |
| Mistral | MistralAI-User |
| Common Crawl | CCBot |
| ByteDance | Bytespider |
| Diffbot | Diffbot |
| Amazon | Amazonbot |
| DuckDuckGo | DuckDuckBot |
| Yandex | YandexBot |
| Bing | Bingbot |

## Safety
- **Diff-aware:** never overwrites existing User-agent blocks
- **Additive only:** adds explicit Allow: lines where missing
- **Preview first:** always show the diff and wait for a yes
- **Backup:** original file written to `robots.txt.bak`

## Important caveat
robots.txt rules don't guarantee CDN compliance. Cloudflare bot management can block AI bots even with explicit Allow. Verify in Cloudflare dashboard "AI Bots" rule.

## Inputs
- Site URL (read its `/robots.txt`) or a local robots.txt path
- Which bots to allow (default: all in the table)

## Steps
1. Read the current file. List which bots in the table are allowed, blocked or not mentioned.
2. If a bot is blocked by an existing rule, do not change that rule. Tell the user and ask, since the block may be on purpose. Some of these bots collect training data (for example GPTBot, CCBot, Google-Extended, Bytespider); say so and let the user choose.
3. For each chosen bot that is not mentioned, add a block. Copy the site's existing `Disallow` lines for private paths into it, because a bot with its own block ignores the `User-agent: *` block:

```
User-agent: GPTBot
Disallow: /admin/
Allow: /
```

4. Show the diff. After a yes, save the original as `robots.txt.bak` and write the new file. For a site you cannot write to, give the user the finished file.
