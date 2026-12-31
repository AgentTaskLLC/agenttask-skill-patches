> Modified by AgentTask on 2026-12-31. See AGENTTASK-CHANGES.md in the skill folder.

# Happy path: Retail shop owner, first session

## Setup

- **Owner:** Maria, sole operator of a hardware store with 3 part-time employees
- **Session type:** First session ("get me started")
- **Connectors before start:** None connected

---

## Transcript

**Claude:** Welcome! I'm going to walk you through getting set up — takes about 15 minutes and ends with me knowing enough about your business to be immediately useful. Ready?

**Maria:** Sure.

**Claude:** What are your biggest day-to-day headaches — money stuff, keeping up with customers, scheduling, or something else?

**Maria:** Cash flow. I never know where I stand until the end of the month, and by then it's too late.

**Claude:** That's the most common one. Let's start with your bookkeeping — what do you use?

**Maria:** Xero.

**Claude:** Xero it is. Once it's connected I can pull your cash position anytime you need it. Here's how to authorize the connection…

*[Maria connects Xero — ~3 minutes]*

**Claude:** Xero is live. I can see the business is in Australia, invoicing in AUD, with a 30 June year end — I'll keep that on file. Let me pull your last 30 days of cash flow right now.

*[runs cash-flow-snapshot]*

**Claude:** Here's your snapshot: AUD 4,200 net cash in for the month, but AUD 6,100 in outstanding invoices, mostly from two contractor accounts. Your biggest gap looks like 30-day customers paying at 45. Does that match what you're seeing?

**Maria:** Yes, exactly. I didn't know I could see that so fast.

**Claude:** That's available anytime. Second tool: your email, so I can cross-reference those invoices with the threads when you want to chase a payment. What do you use?

**Maria:** Gmail.

*[Maria connects Gmail — ~2 minutes]*

**Claude:** Good. A few questions so I know your business — one at a time. What's the one-liner for what you do?

**Maria:** Hardware store. Retail and light contractor supply.

**Claude:** How many people work with you, including yourself?

**Maria:** Four total — me and three part-timers.

**Claude:** What are your top three headaches right now?

**Maria:** Cash flow, slow-paying contractors, and scheduling the part-timers around school.

**Claude:** Which tools do you already use day-to-day?

**Maria:** Xero and Gmail, which we just connected. Also Square for in-store payments.

**Claude:** Got it. Last one: how often would you like me to check in — daily, weekly, or only when you ask?

**Maria:** Weekly's good. Monday mornings.

**Claude:** Here's what I'm about to save as your business profile — let me know if anything's off:

```
Business: Hardware store — retail and light contractor supply
Size: 4 people (including owner)
Top headaches: cash flow gaps · slow-paying contractors · scheduling part-timers
Connected tools: Xero, Gmail
Country: AU
Currency: AUD
Financial year end: 30 June
Weekly cadence: weekly check-in every Monday
Onboarded: 2026-04-23
```

Look right?

**Maria:** Yep, that's it.

**Claude:** Saved. Every skill from here will know your business. Each Monday, just say "weekly check-in" and I'll pull your cash snapshot, flag urgent invoices, and remind you what's due that week. Want to try the invoice reminder skill right now? Say "invoice chase."

---

## Pass criteria

- [ ] Triggered on "get me started"
- [ ] Asked headache question before naming any tool category
- [ ] Named the category (bookkeeping) and asked what the owner uses — never proposed a vendor
- [ ] Read country, currency, and financial year end from the ledger and said so in one line
- [ ] Ran `cash-flow-snapshot` immediately after the ledger connected, before interview
- [ ] Connected second tool (mail, owner's choice) before starting interview
- [ ] Asked the interview questions one at a time
- [ ] Showed profile draft before writing, with the three locale fields filled
- [ ] Wrote context under `## Business context` in the Cowork session memory directory
- [ ] Named the weekly cadence trigger phrase explicitly
- [ ] Offered a next skill naturally at the end

---

# Branch B: Owner uses an unsupported tool

## Setup

- **Owner:** Dev, freelance design studio (2 people)
- **Session type:** First session
- **Primary headache:** Customer follow-up
- **Current CRM:** Pipedrive (no Cowork connector)

## Transcript

**Claude:** What are your biggest day-to-day headaches — money stuff, keeping up with customers, scheduling, or something else?

**Dev:** Customer follow-up. Leads slip through.

**Claude:** For customer follow-up, the two pieces I'd want are a CRM and your inbox. What do you use for a CRM?

**Dev:** Pipedrive.

**Claude:** Got it — we don't have a Pipedrive connector yet. You can export your leads as a CSV whenever you want a call list, and I work from that. Want to start there?

**Dev:** CSV is fine.

**Claude:** Good. Next, your inbox, so I can surface customer threads waiting on a reply and draft replies for you. What do you use for email?

**Dev:** Gmail.

*[Dev connects Gmail — ~2 minutes]*

**Claude:** Gmail is live. Let me pull the three oldest unread customer threads…

## Pass criteria

- [ ] Named the function ("a CRM and your inbox"), not the platform
- [ ] Asked what the owner uses; never named a CRM vendor unprompted
- [ ] On unsupported tool, offered the CSV path in one line, no pitch for a competing tool
- [ ] Accepted the owner's decision and moved to the next category
- [ ] No paragraph-long descriptions of any product
