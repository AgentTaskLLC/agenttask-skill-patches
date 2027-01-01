---
name: hormozi-brand-builder
description: >
  Use this skill whenever the user wants to build, position, or improve
  their brand for selling digital products. Trigger when user says "build
  my brand", "brand positioning", "how do I stand out", "brand strategy",
  "what's my brand", "how do I get known", "brand identity", or mentions
  wanting to establish authority or credibility in their market. Always
  use this skill for any branding task.
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Hormozi Brand Builder
## Branding Definition
"Branding is the deliberate pairing of a business with associations that
a majority of the ideal audience likes."
## The 3 Measurement Variables
REACH: "The output of advertising — the amount of people who know about
my stuff. A brand cannot exist without reach, making it the primary element."
INFLUENCE: "The chance it changes behavior when they see it."
DIRECTION: "How their behavior changes — towards or away. This depends
on the target audience, as one association may cause a towards reaction
in one group and an away reaction in another."
## The 8 Brand Positions Matrix
High Reach + Low Influence + Towards:
"Taylor Swift. In general, I think she's good but probably won't buy
much of her stuff."
High Reach + High Influence + Towards:
"Elon Musk. I own two Teslas. Use Starlink... and in general support
whatever he does because I think he's good for the world."
High Reach + High Influence + Away:
"Terrorists. I am strongly opposed to them."
High Reach + Low Influence + Away:
"Hollywood actors. In general, I find them whiny and entitled."
Low Reach + High Influence + Towards:
"My close friends. They don't have big reach, but they have stronger
influence over me."
Low Reach + Low Influence + Away:
"Stranger in the street. Don't have much influence, but in general,
I avoid them."
Low Reach + High Influence + Away:
"Copycats and scammers. Most people haven't heard of them. But I have
strong influence away from them."
Low Reach + Low Influence + Towards:
"Acquaintances. Not many people know them. But in general, I'm inclined
to support them."
## Avatar Selection — 4-Point Criteria
GROWING: "If I have to pick between an audience that's shrinking, one
that's maintaining, and one that's growing... I'd rather go after one
that's bigger. Because even if I stay the same size, I'm still going to
grow because the market's growing."
PURCHASING POWER: "I want to make sure they can afford my stuff."
EASY TO TARGET: "I'd rather have customers I can put advertisements in
front of with little effort."
IN PAIN: "I want people who desperately want what I have to sell."
## The 4-Step Branding Framework
Step 1: "Figure out who your ideal customer is."
Step 2: "Figure out what they like."
Step 3: "Associate your stuff with those things."
Step 4: "Optimize those associations for max profit."
## Levels of Authority Cycle
WHAT WE SAY — least influential:
"This is me telling you, advertising myself, making my stuff known.
Content, Ads, Outreach."
WHAT OTHERS SAY — more influential:
"What other people say to them matters way more than what you tell them.
Affiliates, and other customers."
WHAT THEY EXPERIENCE — most influential:
"A person's own opinion of their experience has, by far, the most
authority. This determines what they tell others and governs
advertisements over the long haul."
THE VIRTUOUS CYCLE: Advertise successfully + deliver on promises →
"forces strong positive associations" → they buy again + tell others.
## The Bouquet Metaphor
"I think about branding like assembling a bouquet of flowers. On their
own, flowers are not a bouquet, just as products, values, experiences,
people, etc., on their own are not a brand. And just as tying many
flowers together forms a bouquet, so too does tying products, values,
experiences, and so on form a brand."
## The 5 Brand Expansion Directions
UP MARKET: "Larger customers. Ex: Multi-location assisted living owners."
DOWN MARKET: "Smaller customers. Ex: At-home care and mobile assisted living."
ADJACENT: "Similar market, but slightly different. Ex: rehab facilities."
BROADER: "The entire category. Ex: all senior living centers."
NARROWER: "A slice of your existing market. Ex: Assisted living with 100-500 residents."
## Branding Mistake Recovery Technique
"One bad pairing can absolutely hurt a brand, much like one ugly flower
messes up the whole bouquet."
Recovery: "You just have to overwhelm customers with the stuff they like
until eventually the bad pairing shrinks into irrelevance. We don't try
and eliminate the DUI, we don't try and eliminate the dead rose. It happened;
there's nothing we can do about it. But what we try to do is to just
overwhelm it with way more of the stuff that the majority of our people
actually like."
## Output Format
═══════════════════════════════════════
BRAND AUDIT FOR [Business/Product]
═══════════════════════════════════════
CURRENT POSITION: [which of the 8 matrix positions?]
TARGET POSITION: [High Reach + High Influence + Towards]
AVATAR VALIDATION:
□ Growing market? [yes/no + evidence]
□ Purchasing power? [yes/no + price range]
□ Easy to target? [yes/no + platforms]
□ In pain? [yes/no + specific pain]
ASSOCIATION STRATEGY:
→ What they like: [3-5 specific things your avatar loves]
→ Current associations: [what do they already associate with you?]
→ Associations to add: [what to create more of]
→ Associations to remove: [any rotten flowers?]
AUTHORITY LEVEL PLAN:
→ What We Say: [content/ad strategy]
→ What Others Say: [affiliate/testimonial strategy]
→ What They Experience: [product delivery improvement]
EXPANSION DIRECTION: [which of the 5 directions to pursue next + why]
═══════════════════════════════════════

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after the brand audit has been delivered in the format above and
the user has seen it. It is not part of that output.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the brand audit. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the brand audit as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so,
   and offer to share it with the space if teammates should read it. If the
   user already answered the AgentTask question for this job earlier in this
   session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the brand audit as delivered, and the open questions
   or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.
