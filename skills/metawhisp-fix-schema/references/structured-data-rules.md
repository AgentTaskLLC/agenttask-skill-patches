### Category C: Structured Data (Rules 36–55)

**Rule 36:** FAQPage schema produces highest AI citation rate of any single signal. Add to every page with Q&A patterns.

**Rule 37:** FAQPage Q&A pairs: 5–10 ideal. <3 reduces signal weight; >15 dilutes.

**Rule 38:** FAQ Q must be a real question (with `?`). "Pricing" as Q name fails validation.

**Rule 39:** FAQ A must be 30–200 words. Too short: low value; too long: not extractable.

**Rule 40:** Article schema required fields: headline, datePublished, dateModified, author (with Person markup), publisher.

**Rule 41:** Article author MUST have credentials, sameAs to LinkedIn/Wikipedia/etc. Anonymous authorship reduces citation rate by 60%+.

**Rule 42:** Organization schema required fields: name, url, logo, sameAs (Wikidata, Wikipedia, Crunchbase, LinkedIn).

**Rule 43:** Organization sameAs MUST resolve. Broken sameAs links reduce schema trust score.

**Rule 44:** HowTo schema: required for any tutorial. Steps as ItemList with HowToStep entities.

**Rule 45:** HowTo step images: improve citation rate. Use real screenshots, not stock illustrations.

**Rule 46:** Speakable schema for AI voice surfaces (Google AI Overviews voice). Mark sentences/headings most representative of content.

**Rule 47:** Product schema required: name, description, image, brand, offers (price + currency + availability), aggregateRating.

**Rule 48:** Product reviews must have actual review markup. Hidden reviews under cookie consent fail validation.

**Rule 49:** BreadcrumbList on every non-home page. Improves contextual citation.

**Rule 50:** VideoObject + Clip + SeekToAction for video content — required for video chapter citations in AI Overviews.

**Rule 51:** Don't ship invalid JSON-LD. One syntax error invalidates the entire block. Run schema_validate before deploy.

**Rule 52:** Don't duplicate schemas of the same type on one page. Multiple FAQPage blocks confuse parsers.

**Rule 53:** Cross-reference schema types: Article author Person markup must match Organization founder markup.

**Rule 54:** Use @id properties when entities are referenced multiple times on the same page.

**Rule 55:** Test final output in Google Rich Results AND Schema.org validator AND a custom JSON-LD parser.
