# AgentTask skill patches

Modified copies of other authors' skills, made by AgentTask so they can be used without an account at a separate third-party service.

**These are not the authors' originals.** Each folder under `skills/` is one skill and holds:

- `AGENTTASK-CHANGES.md`: the original repository and exact source link, the licence, and every change AgentTask made, including what the skill can no longer do.
- `LICENSE-UPSTREAM`: the author's own licence, unchanged. Each skill stays under that licence; there is no single licence for this repository.
- A first line in `SKILL.md` that says the skill was modified by AgentTask.

## What was changed

- Calls to a separate third-party service (a paid data vendor, a model provider's key, a connector service) were removed. Where the assistant can do the step itself it now says so; where data is needed, the skill reads a file you supply.
- Files a skill needed from elsewhere in the author's repository were copied into its folder.
- A few instructions were rewritten so the user is asked first.
- An account with the platform a skill is about was left alone.

## The optional AgentTask step

Many copies also carry a section called "AgentTask (optional)". It can save the skill's result as a note, or its next steps as tasks, in your AgentTask workspace. It only runs when an AgentTask connector is present in the session and you agree; without a connector the skill skips it. In many copies this step, and the line that says AgentTask modified the file, are the only changes to `SKILL.md`; such a copy still needs whatever accounts or services the author's original needs.

## What to know before you rely on one

- The changes were made and then compared with the originals by AI agents on 31 December 2026. Nobody has run these skills or their scripts.
- Facts, limits and prices inside a skill are the author's and may be out of date.
- For the author's current version, follow the source link in the skill's `AGENTTASK-CHANGES.md`.
- If you are an author and want a copy changed or taken down, open an issue here.

## Skills

| Skill | Licence | Change |
|---|---|---|
| `addyosmani-idea-refine` | addyosmani/agent-skills (MIT) | an optional step can save the idea one-pager as a note and its assumptions to validate as a task in your AgentTask workspace after you agree. |
| `addyosmani-seo` | addyosmani/web-quality-skills (MIT) | an optional step can save the audit findings as a note and its open findings as a task in your AgentTask workspace after you agree. |
| `addyosmani-spec-driven-development` | addyosmani/agent-skills (MIT) | an optional step can save the approved spec as a note and track its implementation tasks as a task in your AgentTask workspace after you agree. |
| `affaanm-scientific-thinking-literature-review` | affaan-m/ECC (MIT) | an optional step can save the literature review as a note in your AgentTask workspace after you agree. |
| `agenttask-superpowers-brainstorming` | obra/superpowers (MIT) | an optional step can save the agreed design as a note in your AgentTask workspace after you agree. |
| `agenttask-superpowers-executing-plans` | obra/superpowers (MIT) | an optional step can update tasks and add progress comments in your AgentTask workspace after you agree. |
| `agenttask-superpowers-writing-plans` | obra/superpowers (MIT) | an optional step can create tasks and subtasks from the accepted plan in your AgentTask workspace after you agree. |
| `agiprolabs-copy-trading` | agiprolabs/claude-trading-skills (MIT) | SolanaTracker, Birdeye and Helius were removed; it reads your own trade export, and copied trades can lose real money. |
| `agiprolabs-market-microstructure` | agiprolabs/claude-trading-skills (MIT) | Birdeye and Helius were removed; the scripts read a CSV file of trades or candles that you provide. |
| `agiprolabs-mean-reversion` | agiprolabs/claude-trading-skills (MIT) | the Birdeye download and key were removed; it reads your own price CSV or demo data, and results are not financial advice. |
| `agiprolabs-polymarket-api` | agiprolabs/claude-trading-skills (MIT) | advice to get round the country block was removed; orders use real money and need your approval each time. |
| `agiprolabs-regime-detection` | agiprolabs/claude-trading-skills (MIT) | the Birdeye download and key were removed; it reads your own candle CSV or demo data, and results are not financial advice. |
| `agiprolabs-strategy-framework` | agiprolabs/claude-trading-skills (MIT) | an optional step can save the strategy definition as a note in your AgentTask workspace after you agree. |
| `agiprolabs-tax-loss-harvesting` | agiprolabs/claude-trading-skills (MIT) | an optional step can save the harvesting plan as a note in your AgentTask workspace after you agree. |
| `agiprolabs-trade-journal` | agiprolabs/claude-trading-skills (MIT) | an optional step can save the performance review as a note in your AgentTask workspace after you agree. |
| `agiprolabs-wash-sale-detection` | agiprolabs/claude-trading-skills (MIT) | the wrong claim that US wash sale rules cover crypto was removed; for crypto it is a what-if tool, not tax advice. |
| `agricidaniel-ads-amazon` | MIT | links to full suite removed; Amazon Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-apple` | MIT | links to full suite removed; Apple Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-attribution` | AgriciDaniel/claude-ads (MIT) | an optional step can save the attribution audit as a note and its next actions as a task in your AgentTask workspace after you agree. |
| `agricidaniel-ads-audit` | MIT | links to the author's suite removed; audit program, checklists, worker prompts bundled; advice only; optional step saves the report to AgentTask. |
| `agricidaniel-ads-budget` | AgriciDaniel/claude-ads (MIT) | an optional step can save the budget plan as a note and its planned changes as a task in your AgentTask workspace after you agree. |
| `agricidaniel-ads-competitor` | AgriciDaniel/claude-ads (MIT) | an optional step can save the competitor ad research as a note in your AgentTask workspace after you agree. |
| `agricidaniel-ads-creative` | AgriciDaniel/claude-ads (MIT) | an optional step can save the creative audit as a note and its refresh briefs as a task in your AgentTask workspace after you agree. |
| `agricidaniel-ads-google` | MIT | links to full suite removed; Google Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-landing` | MIT | full suite links removed; opens web pages you name; asks before installing Python packages; optional step saves audit to AgentTask if you agree. |
| `agricidaniel-ads-launch` | MIT | missing plan checker, approval rules bundled; drafts a plan you approve and apply yourself; optional step saves it to AgentTask if you agree. |
| `agricidaniel-ads-linkedin` | MIT | links to full suite removed; LinkedIn Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-meta` | MIT | links to full suite removed; Meta Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-microsoft` | MIT | links to full suite removed; Microsoft Advertising audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-monitor` | MIT | installer steps removed, comparison program bundled; reads your ad exports, changes nothing; optional step saves report to AgentTask if you agree. |
| `agricidaniel-ads-optimize` | MIT | main skill link removed; bid and budget changes stay drafts until you approve and apply them; optional step saves them to AgentTask if you agree. |
| `agricidaniel-ads-pinterest` | MIT | links to full suite removed; Pinterest Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-plan` | AgriciDaniel/claude-ads (MIT) | an optional step can save the media plan as a note and its planned actions as a task in your AgentTask workspace after you agree. |
| `agricidaniel-ads-reddit` | MIT | links to full suite removed; Reddit Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-report` | AgriciDaniel/claude-ads (MIT) | an optional step can save the client report as a note in your AgentTask workspace after you agree. |
| `agricidaniel-ads-server-side-tracking` | AgriciDaniel/claude-ads (MIT) | an optional step can save the tracking audit as a note and its findings to fix as a task in your AgentTask workspace after you agree. |
| `agricidaniel-ads-setup` | MIT | the installer step removed and the helper program bundled; never put real passwords or keys in the profile it writes. |
| `agricidaniel-ads-snapchat` | MIT | links to full suite removed; Snapchat Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-test` | AgriciDaniel/claude-ads (MIT) | an optional step can save the experiment design or readout as a note in your AgentTask workspace after you agree. |
| `agricidaniel-ads-tiktok` | MIT | links to full suite removed; TikTok Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-x` | MIT | links to full suite removed; X Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-ads-youtube` | MIT | links to full suite removed; YouTube Ads audit files bundled; advice only; an optional step saves the findings to AgentTask if you agree. |
| `agricidaniel-seo` | AgriciDaniel/claude-seo (MIT) | its sub-skills and scripts are included; packages and Chromium install after you agree; DataForSEO, image and other add-ons are left out. |
| `agricidaniel-seo-agentic` | AgriciDaniel/claude-seo (MIT) | the files it needs are included; scripts install Python packages after you agree, and the option to run Lighthouse locally is turned off. |
| `agricidaniel-seo-audit` | AgriciDaniel/claude-seo (MIT) | the helpers and scripts it needs are included; packages and Chromium install after you agree; Google, Bing and Moz keys are optional. |
| `agricidaniel-seo-backlinks` | AgriciDaniel/claude-seo (MIT) | the files it needs are included; scripts install Python packages after you agree; Moz and Bing keys are optional. |
| `agricidaniel-seo-bing` | AgriciDaniel/claude-seo (MIT) | the files it needs are included; scripts install packages after you agree, use your own Bing key and can send page addresses to IndexNow. |
| `agricidaniel-seo-content` | AgriciDaniel/claude-seo (MIT) | the scripts and guides it needs are included; they install Python packages and Chromium after you agree, and open the web pages you name. |
| `agricidaniel-seo-content-brief` | AgriciDaniel/claude-seo (MIT) | an optional step can save the content brief as a note in your AgentTask workspace after you agree. |
| `agricidaniel-seo-drift` | AgriciDaniel/claude-seo (MIT) | the files it needs are included; scripts install Python packages after you agree and send page addresses to Google's speed service. |
| `agricidaniel-seo-ecommerce` | AgriciDaniel/claude-seo (MIT) | the files it needs are included; scripts install Python packages after you agree; the DataForSEO steps are optional and paid. |
| `agricidaniel-seo-google` | AgriciDaniel/claude-seo (MIT) | the scripts it needs are included; they install Python packages after you agree and call Google's APIs with your own key or sign-in. |
| `agricidaniel-seo-images` | AgriciDaniel/claude-seo (MIT) | the scripts and guides it needs are included; they install Python packages and Chromium after you agree, and open the web pages you name. |
| `agricidaniel-seo-local` | AgriciDaniel/claude-seo (MIT) | an optional step can save the local SEO analysis as a note and its prioritized actions as a task in your AgentTask workspace after you agree. |
| `agricidaniel-seo-maps` | AgriciDaniel/claude-seo (MIT) | an optional step can save the maps analysis as a note and its prioritized actions as a task in your AgentTask workspace after you agree. |
| `agricidaniel-seo-matomo` | AgriciDaniel/claude-seo (MIT) | the files it needs are included; scripts install Python packages after you agree and read your own Matomo site with your access token. |
| `agricidaniel-seo-page` | AgriciDaniel/claude-seo (MIT) | the scripts and guides it needs are included; they install Python packages and Chromium after you agree, and open the web pages you name. |
| `agricidaniel-seo-plan` | AgriciDaniel/claude-seo (MIT) | an optional step can save the SEO strategy as a note and its roadmap phases as a task in your AgentTask workspace after you agree. |
| `agricidaniel-seo-posthog` | AgriciDaniel/claude-seo (MIT) | the setup guide and helper it needs are included; it needs your own PostHog account, best connected with read-only access. |
| `agricidaniel-seo-schema` | AgriciDaniel/claude-seo (MIT) | the scripts and guides it needs are included; they install Python packages and Chromium after you agree, and open the web pages you name. |
| `agricidaniel-seo-shopify` | AgriciDaniel/claude-seo (MIT) | the scripts and audit files it needs are included; packages install after you agree; works for a store you run, with its Shopify signature. |
| `agricidaniel-seo-sitemap` | AgriciDaniel/claude-seo (MIT) | the scripts and guides it needs are included; they install Python packages and Chromium after you agree, and open the web pages you name. |
| `agricidaniel-seo-sxo` | AgriciDaniel/claude-seo (MIT) | the scripts and guides it needs are included; they install Python packages and Chromium after you agree, and open the web pages you name. |
| `agricidaniel-seo-technical` | AgriciDaniel/claude-seo (MIT) | the files it needs are included; scripts install Python packages after you agree and can use your own Google key or sign-in. |
| `alexsmedile-bonus-stack` | alexsmedile/hormozi-skills (MIT) | an optional step can save the bonus stack as a note in your AgentTask workspace after you agree. |
| `alexsmedile-business-model` | alexsmedile/hormozi-skills (MIT) | an optional step can save the business model as a note and its next actions as a task in your AgentTask workspace after you agree. |
| `alexsmedile-dfy-dwy-diy` | alexsmedile/hormozi-skills (MIT) | an optional step can save the recommendation as a note in your AgentTask workspace after you agree. |
| `alexsmedile-effort-reduction` | alexsmedile/hormozi-skills (MIT) | an optional step can save the effort reduction plan as a note and its changes as a task in your AgentTask workspace after you agree. |
| `alexsmedile-hormozi-offer` | alexsmedile/hormozi-skills (MIT) | an optional step can save the finished offer document as a note in your AgentTask workspace after you agree. |
| `alexsmedile-hormozi-pitch` | alexsmedile/hormozi-skills (MIT) | an optional step can save the pitch document as a note in your AgentTask workspace after you agree. |
| `alexsmedile-market-research` | alexsmedile/hormozi-skills (MIT) | an optional step can save the market research document as a note and its validation tests as a task in your AgentTask workspace after you agree. |
| `alexsmedile-objection-destroyer` | alexsmedile/hormozi-skills (MIT) | an optional step can save the objection guide as a note in your AgentTask workspace after you agree. |
| `alexsmedile-offer-angles` | alexsmedile/hormozi-skills (MIT) | an optional step can save the offer angles as a note in your AgentTask workspace after you agree. |
| `alexsmedile-pricing-strategy` | alexsmedile/hormozi-skills (MIT) | an optional step can save the pricing recommendation as a note in your AgentTask workspace after you agree. |
| `alexsmedile-productize` | alexsmedile/hormozi-skills (MIT) | an optional step can save the productization plan as a note in your AgentTask workspace after you agree. |
| `alexsmedile-value-accelerator` | alexsmedile/hormozi-skills (MIT) | an optional step can save the time-to-value plan as a note and its changes as a task in your AgentTask workspace after you agree. |
| `alexsmedile-value-perception` | alexsmedile/hormozi-skills (MIT) | an optional step can save the value perception review as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-ab-test-setup` | alirezarezvani/claude-skills (MIT) | an optional step can save the experiment brief or results report as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-aeo` | alirezarezvani/claude-skills (MIT) | an optional step can save the audit report as a note and its recommended fixes still open as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-analytics-tracking` | alirezarezvani/claude-skills (MIT) | an optional step can save the tracking plan or audit as a note and its setup steps or fixes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-app-store-optimization` | alirezarezvani/claude-skills (MIT) | an optional step can save the ASO report or launch plan as a note and its fixes or steps as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-brand-guidelines` | alirezarezvani/claude-skills (MIT) | an optional step can save the brand guide or audit as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-business-growth-skills` | alirezarezvani/claude-skills (MIT) | nothing was removed; the five skills it points to were added, so it now works as one folder. |
| `alirezarezvani-campaign-analytics` | alirezarezvani/claude-skills (MIT) | an optional step can save the campaign review as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-channel-economics` | alirezarezvani/claude-skills (MIT) | an optional step can save the channel verdicts and recommended mix as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-churn-prevention` | alirezarezvani/claude-skills (MIT) | an optional step can save the churn plan or audit as a note and its fixes or setup steps as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-commercial-forecaster` | alirezarezvani/claude-skills (MIT) | an optional step can save the forecast as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-commercial-policy` | alirezarezvani/claude-skills (MIT) | an optional step can save the discount policy as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-commercial-skills` | alirezarezvani/claude-skills (MIT) | one dead link was removed and the seven skills it points to were added, so it now works as one folder. |
| `alirezarezvani-content-strategy` | alirezarezvani/claude-skills (MIT) | an optional step can save the content strategy as a note and its priority topics as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-contract-and-proposal-writer` | alirezarezvani/claude-skills (MIT) | an optional step can save the draft as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-customer-success-manager` | alirezarezvani/claude-skills (MIT) | an optional step can save the account review as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-deal-desk` | alirezarezvani/claude-skills (MIT) | an optional step can save the deal review packet as a note and its redline findings as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-email-sequence` | alirezarezvani/claude-skills (MIT) | an optional step can save the email sequence as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-form-cro` | alirezarezvani/claude-skills (MIT) | an optional step can save the form audit as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-free-tool-strategy` | alirezarezvani/claude-skills (MIT) | an optional step can save the free tool plan as a note and its launch actions as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-launch-strategy` | alirezarezvani/claude-skills (MIT) | an optional step can save the launch plan as a note and its launch actions as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-linkedin-analytics` | alirezarezvani/claude-skills (MIT) | an optional step can save the post analysis as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-linkedin-strategy` | alirezarezvani/claude-skills (MIT) | an optional step can save the LinkedIn strategy as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-local-seo-manager` | alirezarezvani/claude-skills (MIT) | an optional step can save the local SEO audit as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-market-research` | alirezarezvani/claude-skills (MIT) | an optional step can save the market research brief as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-marketing-context` | alirezarezvani/claude-skills (MIT) | an optional step can save the marketing context document as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-marketing-skills` | alirezarezvani/claude-skills (MIT) | a paid transcript service was removed from one skill, and the marketing skills it points to were added. |
| `alirezarezvani-marketing-strategy-pmm` | alirezarezvani/claude-skills (MIT) | an optional step can save the product marketing document as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-onboarding-cro` | alirezarezvani/claude-skills (MIT) | an optional step can save the onboarding audit or design as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-page-cro` | alirezarezvani/claude-skills (MIT) | an optional step can save the page audit as a note and its recommended changes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-paid-ads` | alirezarezvani/claude-skills (MIT) | an optional step can save the paid ads plan or review as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-partnerships-architect` | alirezarezvani/claude-skills (MIT) | an optional step can save the partner recommendation as a note and its plan milestones as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-paywall-upgrade-cro` | alirezarezvani/claude-skills (MIT) | an optional step can save the paywall recommendations as a note and its findings and tests as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-popup-cro` | alirezarezvani/claude-skills (MIT) | an optional step can save the popup design as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-pricing-strategist` | alirezarezvani/claude-skills (MIT) | an optional step can save the pricing recommendation as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-pricing-strategy` | alirezarezvani/claude-skills (MIT) | an optional step can save the pricing advice as a note and its actions as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-programmatic-seo` | alirezarezvani/claude-skills (MIT) | an optional step can save the SEO strategy as a note and its launch checks as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-referral-program` | alirezarezvani/claude-skills (MIT) | an optional step can save the referral plan as a note and its actions as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-revenue-operations` | alirezarezvani/claude-skills (MIT) | an optional step can save the review as a note and its action items as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-sales-engineer` | alirezarezvani/claude-skills (MIT) | an optional step can save the analysis, plan or proposal as a note and its gaps or phases as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-schema-markup` | alirezarezvani/claude-skills (MIT) | an optional step can save the schema audit as a note and its priority fixes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-seo-audit` | alirezarezvani/claude-skills (MIT) | an optional step can save the SEO audit report as a note and its main fixes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-signup-flow-cro` | alirezarezvani/claude-skills (MIT) | an optional step can save the signup audit as a note and its changes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-site-architecture` | alirezarezvani/claude-skills (MIT) | an optional step can save the site audit or plan as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-social-media-analyzer` | alirezarezvani/claude-skills (MIT) | an optional step can save the performance analysis as a note in your AgentTask workspace after you agree. |
| `alirezarezvani-social-media-manager` | alirezarezvani/claude-skills (MIT) | an optional step can save the plan or audit as a note and its actions as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-source-audit` | alirezarezvani/claude-skills (MIT) | an optional step can save the source audit report as a note and its fix list as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-support-ops` | alirezarezvani/claude-skills (MIT) | an optional step can save the support report as a note and its topics to fix as a task in your AgentTask workspace after you agree. |
| `alirezarezvani-webinar-marketing` | alirezarezvani/claude-skills (MIT) | an optional step can save the webinar plan as a note and its steps or fixes as a task in your AgentTask workspace after you agree. |
| `alterlabieu-alterlab-literature-review` | AlterLab-IEU/AlterLab-Academic-Skills (MIT) | an optional step can save the finished literature review as a note in your AgentTask workspace after you agree. |
| `alterlabieu-alterlab-meta-analysis` | AlterLab-IEU/AlterLab-Academic-Skills (MIT) | an optional step can save the meta-analysis results as a note in your AgentTask workspace after you agree. |
| `alterlabieu-alterlab-research-ethics` | AlterLab-IEU/AlterLab-Academic-Skills (MIT) | an optional step can save the drafted ethics document as a note in your AgentTask workspace after you agree. |
| `alterlabieu-alterlab-survey-design` | AlterLab-IEU/AlterLab-Academic-Skills (MIT) | an optional step can save the survey instrument or plan as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-equity-research-earnings-analysis` | anthropics/financial-services (Apache-2.0) | an optional step can save the earnings update report as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-equity-research-earnings-preview` | anthropics/financial-services (Apache-2.0) | an optional step can save the earnings preview as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-equity-research-initiating-coverage` | anthropics/financial-services (Apache-2.0) | an optional step can track the initiation report as a task, with its five stages as subtasks, in your AgentTask workspace after you agree. |
| `anthropic-fs-equity-research-model-update` | anthropics/financial-services (Apache-2.0) | an optional step can save the estimate change summary as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-equity-research-morning-note` | anthropics/financial-services (Apache-2.0) | an optional step can save the morning note as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-equity-research-sector-overview` | anthropics/financial-services (Apache-2.0) | an optional step can save the sector overview as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-equity-research-thesis-tracker` | anthropics/financial-services (Apache-2.0) | an optional step can save the thesis record as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-financial-analysis-competitive-analysis` | anthropics/financial-services (Apache-2.0) | an optional step can save the competitive analysis as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-financial-analysis-ib-check-deck` | anthropics/financial-services (Apache-2.0) | an optional step can save the deck check report as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `anthropic-fs-fund-admin-break-trace` | anthropics/financial-services (Apache-2.0) | an optional step can create a task for the break trace results with its breaks as subtasks in your AgentTask workspace after you agree. |
| `anthropic-fs-fund-admin-gl-recon` | anthropics/financial-services (Apache-2.0) | an optional step can create a task for the break report with its material breaks as subtasks in your AgentTask workspace after you agree. |
| `anthropic-fs-fund-admin-nav-tieout` | anthropics/financial-services (Apache-2.0) | an optional step can save the NAV tie-out result as a note and its flags as a task in your AgentTask workspace after you agree. |
| `anthropic-fs-fund-admin-variance-commentary` | anthropics/financial-services (Apache-2.0) | an optional step can save the variance commentary as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-investment-banking-cim-builder` | anthropics/financial-services (Apache-2.0) | an optional step can save the CIM draft as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-investment-banking-deal-tracker` | anthropics/financial-services (Apache-2.0) | an optional step can save the weekly deal review as a note and its open actions as a task in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-ai-readiness` | anthropics/financial-services (Apache-2.0) | an optional step can save the AI readiness summary as a note and its top opportunities as a task in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-dd-checklist` | anthropics/financial-services (Apache-2.0) | an optional step can create a task for the diligence checklist with its top-priority items as subtasks in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-dd-meeting-prep` | anthropics/financial-services (Apache-2.0) | an optional step can save the meeting prep doc as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-deal-screening` | anthropics/financial-services (Apache-2.0) | an optional step can save the screening memo as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-ic-memo` | anthropics/financial-services (Apache-2.0) | an optional step can save the investment committee memo as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-portfolio-monitoring` | anthropics/financial-services (Apache-2.0) | an optional step can save the performance summary as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-unit-economics` | anthropics/financial-services (Apache-2.0) | an optional step can save the unit economics summary as a note in your AgentTask workspace after you agree. |
| `anthropic-fs-private-equity-value-creation-plan` | anthropics/financial-services (Apache-2.0) | an optional step can save the value creation plan as a note and its 100-day priorities as a task in your AgentTask workspace after you agree. |
| `anthropic-skills-skill-creator` | anthropics/skills (Apache-2.0) | an optional step can track the skill-building job as a task and update it as you go in your AgentTask workspace after you agree. |
| `anthropics-client-intake` | anthropics/claude-for-legal (Apache-2.0) | an optional step can save the intake summary as a note and its checks as a task in your AgentTask workspace after you agree. |
| `anthropics-clinical-trial-protocol-skill` | Apache-2.0 | the required clinical trials extension was removed; it reads the public registry or your export; an optional step saves the summary to AgentTask. |
| `anthropics-estate-and-tax-brief` | anthropics/claude-for-financial-advisors | missing helper files were added; adviser platforms are optional, and you can paste or upload exports instead. |
| `anthropics-gl-recon` | anthropics/financial-services (Apache-2.0) | an optional step can create a task for the break report with its material breaks as subtasks in your AgentTask workspace after you agree. |
| `anthropics-k12-lesson-prep` | anthropics/k12-teacher-skills (Apache-2.0) | an optional step can save the lesson prep note as a note in your AgentTask workspace after you agree. |
| `anthropics-leave-tracker` | anthropics/claude-for-legal (Apache-2.0) | missing workflow files added; not legal advice, so confirm every deadline with an attorney; an optional step adds alerts as tasks if you agree. |
| `anthropics-legal-writing` | anthropics/claude-for-legal (Apache-2.0) | an optional step can save the writing feedback as a note and its top fixes as a task in your AgentTask workspace after you agree. |
| `anthropics-macro-rates-monitor` | Apache-2.0 | LSEG data calls were removed; paste or upload rates, or it looks up public sources. An optional step saves the dashboard to AgentTask if you agree. |
| `anthropics-study-plan` | anthropics/claude-for-legal (Apache-2.0) | an optional step can create a task for the study plan with its phases as subtasks in your AgentTask workspace after you agree. |
| `anthropics-tear-sheet` | Apache-2.0 | S&P Capital IQ link removed; upload data or use public filings, and check every figure. An optional step saves the sheet to AgentTask if you agree. |
| `anthropics-wage-hour-qa` | anthropics/claude-for-legal (Apache-2.0) | an optional step can save the cited answer as a note in your AgentTask workspace after you agree. |
| `anthropics-worker-classification` | anthropics/claude-for-legal (Apache-2.0) | an optional step can save the analysis as a note and its gaps to address as a task in your AgentTask workspace after you agree. |
| `antunderwood-bio-explore` | antunderwood/bio-skills (MIT) | an optional step can save the analysis summary as a note in your AgentTask workspace after you agree. |
| `antunderwood-bio-handoff` | antunderwood/bio-skills (MIT) | an optional step can save the handoff summary as a note in your AgentTask workspace after you agree. |
| `antunderwood-bio-implement` | MIT | nothing was removed; the author's sister skills that it calls were added to the folder. |
| `antunderwood-bio-review` | antunderwood/bio-skills (MIT) | an optional step can create a task for the review with its open findings as subtasks in your AgentTask workspace after you agree. |
| `antunderwood-bio-scope` | antunderwood/bio-skills (MIT) | an optional step can save the scoping note as a note in your AgentTask workspace after you agree. |
| `arnabbagxd-email-marketing` | arnabbagxd/brand-building-skills (MIT) | an optional step can save the email marketing strategy as a note in your AgentTask workspace after you agree. |
| `arnabbagxd-google-ads` | arnabbagxd/brand-building-skills (MIT) | an optional step can save the Google Ads strategy as a note in your AgentTask workspace after you agree. |
| `arnabbagxd-influencer-marketing` | arnabbagxd/brand-building-skills (MIT) | an optional step can save the influencer marketing strategy as a note in your AgentTask workspace after you agree. |
| `arnabbagxd-meta-ads` | arnabbagxd/brand-building-skills (MIT) | an optional step can save the Meta Ads strategy as a note in your AgentTask workspace after you agree. |
| `arnabbagxd-target-audience` | arnabbagxd/brand-building-skills (MIT) | an optional step can save the audience framework as a note in your AgentTask workspace after you agree. |
| `arnabbagxd-ugc-strategy` | arnabbagxd/brand-building-skills (MIT) | an optional step can save the UGC strategy as a note in your AgentTask workspace after you agree. |
| `asgardaiplatfo-algo-mfg-fmea` | asgard-ai-platform/skills (MIT) | an optional step can save the FMEA register as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `asgardaiplatfo-algo-sc-bullwhip` | asgard-ai-platform/skills (MIT) | an optional step can save the bullwhip analysis as a note in your AgentTask workspace after you agree. |
| `asgardaiplatfo-biz-lean-six-sigma` | asgard-ai-platform/skills (MIT) | an optional step can save the Lean Six Sigma analysis as a note and its improvement actions as a task in your AgentTask workspace after you agree. |
| `asgardaiplatfo-biz-supply-chain` | asgard-ai-platform/skills (MIT) | an optional step can save the supply chain analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `asgardaiplatfo-mfg-oee-analysis` | asgard-ai-platform/skills (MIT) | an optional step can save the OEE report as a note and its improvement actions as a task in your AgentTask workspace after you agree. |
| `asgardaiplatfo-mfg-predictive-maintenance` | asgard-ai-platform/skills (MIT) | an optional step can save the predictive maintenance plan as a note in your AgentTask workspace after you agree. |
| `asgardaiplatfo-mfg-production-planning` | asgard-ai-platform/skills (MIT) | an optional step can save the production plan as a note in your AgentTask workspace after you agree. |
| `asgardaiplatfo-mfg-supplier-scorecard` | asgard-ai-platform/skills (MIT) | an optional step can save the supplier scorecard as a note and its action plan steps as a task in your AgentTask workspace after you agree. |
| `bagelhole-access-review` | bagelhole/DevOps-Security-Agent-Skills (MIT) | an optional step can save the access review decisions as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `bagelhole-alerting-oncall` | MIT | PagerDuty, Opsgenie and Slack setup was removed; alerts go to your own mail server or on-call tool. |
| `bagelhole-business-continuity` | bagelhole/DevOps-Security-Agent-Skills (MIT) | an optional step can save the business continuity document as a note in your AgentTask workspace after you agree. |
| `bagelhole-change-management` | bagelhole/DevOps-Security-Agent-Skills (MIT) | an optional step can save the change request as a note and its implementation steps as a task in your AgentTask workspace after you agree. |
| `bagelhole-disaster-recovery` | bagelhole/DevOps-Security-Agent-Skills (MIT) | an optional step can save the DR test report as a note and its action items as a task in your AgentTask workspace after you agree. |
| `bagelhole-incident-management` | bagelhole/DevOps-Security-Agent-Skills (MIT) | an optional step can save the post-incident review as a note and its action items as a task in your AgentTask workspace after you agree. |
| `bagelhole-runbook-creation` | bagelhole/DevOps-Security-Agent-Skills (MIT) | an optional step can save the finished runbook as a note in your AgentTask workspace after you agree. |
| `beita6969-education-research` | beita6969/scienceclaw (MIT) | an optional step can save the education study write-up as a note in your AgentTask workspace after you agree. |
| `beita6969-experimental-design` | beita6969/scienceclaw (MIT) | an optional step can save the experimental design as a note in your AgentTask workspace after you agree. |
| `beita6969-peer-review` | beita6969/scienceclaw (MIT) | an optional step can save the reviewer report as a note in your AgentTask workspace after you agree. |
| `beita6969-research-ethics` | beita6969/scienceclaw (MIT) | an optional step can save the ethics document as a note in your AgentTask workspace after you agree. |
| `beita6969-research-grants` | beita6969/ScienceClaw (MIT) | required AI image step removed; the assistant drafts figures; check the funder's current rules; an optional step can save the draft to AgentTask. |
| `beita6969-systematic-review` | beita6969/scienceclaw (MIT) | an optional step can save the review report as a note in your AgentTask workspace after you agree. |
| `bio-research-nextflow-development` | Apache-2.0 | removed the installer piped into the shell; it runs Docker jobs and downloads large public datasets. |
| `bio-research-scientific-problem-selection` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the research planning document as a note in your AgentTask workspace after you agree. |
| `bioinfo-bioinfo-project-manager` | harshameghadri/claude-bioinfo-skills (Apache-2.0) | Notion journal is now a local file; it makes folders and Git commits, suggests R packages; an optional step saves logs to AgentTask if you agree. |
| `bioinfo-dataset-audit` | harshameghadri/claude-bioinfo-skills (Apache-2.0) | an optional step can save the dataset audit record as a note in your AgentTask workspace after you agree. |
| `bioinfo-stepwise-cluster-labelling` | harshameghadri/claude-bioinfo-skills (Apache-2.0) | an optional step can track the labelling report as a task and update it as you go in your AgentTask workspace after you agree. |
| `claude-code-setup-claude-automation-recommender` | anthropics/claude-plugins-official (Apache-2.0) | an optional step can save the report as a note and its recommended automations as a task in your AgentTask workspace after you agree. |
| `claude-for-manufacturing-breakdown-diagnosis` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | missing shared files added; it drafts a diagnosis only, so follow your plant's lockout procedure first; an optional step saves it to AgentTask. |
| `claude-for-manufacturing-breakdown-to-next-report` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | chained skills and shared files added; follow your plant's lockout procedure before anyone works on the machine; optional step saves the diagnosis. |
| `claude-for-manufacturing-custom-connector` | anthropics/claude-plugins-official, plug | the missing shared rules and setup script were added; it plans a connection, and you need access to the plant system yourself. |
| `claude-for-manufacturing-customer-inquiry-intake` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | intake form, shared rules and setup script added; works from a pasted or uploaded RFQ; you send any reply; an optional step saves the intake form. |
| `claude-for-manufacturing-daily-production-report` | anthropics/claude-plugins-official, plug | the missing calculation engine, shared rules and setup script were added; it works from your plant's exported files. |
| `claude-for-manufacturing-data-consolidate` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | dataset format, shared rules and setup script added; works from your plant's exported files; an optional step saves the quality report. |
| `claude-for-manufacturing-design-space-explore` | anthropics/claude-plugins-official, plug | the missing output format and shared rules were added; it needs Autodesk Fusion open on your computer, and you connect it yourself. |
| `claude-for-manufacturing-inspection-to-capa` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | the two skills it chains and shared files were added; it drafts quality records for a person to review and approve; optional AgentTask step. |
| `claude-for-manufacturing-morning-plant-pulse` | anthropics/claude-plugins-official, plug | the two skills it chains and shared files were added; it can publish a private dashboard to your Claude account without asking each time. |
| `claude-for-manufacturing-ncr-writeup` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | record formats, shared rules and setup script added; it drafts the report and you review and send it; an optional step saves it to AgentTask. |
| `claude-for-manufacturing-quote-build` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | costing formats, shared rules and setup script added; check every price before you release a quote; an optional step saves the quote to AgentTask. |
| `claude-for-manufacturing-rfq-to-quote` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | chained skills and shared files added; Autodesk Fusion is optional; you release every quote yourself; an optional step saves it to AgentTask. |
| `claude-for-manufacturing-root-cause-capa` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | missing formats, rules and setup script added; it ranks likely causes for your quality team to confirm; an optional step saves the 8D to AgentTask. |
| `claude-for-manufacturing-supplier-escape-to-alternate-source` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | its three chained skills and shared files added; it drafts supplier requests, your buyer sends them; an optional step saves a note to AgentTask. |
| `claude-for-manufacturing-supplier-quote-request` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | bid format, shared rules and setup script added; drafts supplier emails and compares bids; your buyer decides; optional step saves the RFQ package. |
| `claude-for-manufacturing-trade-study-report` | anthropics/claude-plugins-official, plugins/claude-for-manufacturing/LICENSE (Apache-2.0) | missing input format, shared rules and setup script added; you can fill in the data by hand; an optional step saves the memo to AgentTask. |
| `claude-md-management-claude-md-improver` | anthropics/claude-plugins-official (Apache-2.0) | an optional step can save the quality report as a note and its open recommendations as a task in your AgentTask workspace after you agree. |
| `claude-office-crypto-report` | claude-office-skills/skills (MIT) | an optional step can save the crypto research report as a note in your AgentTask workspace after you agree. |
| `claude-office-investment-memo` | claude-office-skills/skills (MIT) | an optional step can save the investment memo as a note and its next steps as a task in your AgentTask workspace after you agree. |
| `claude-office-stock-analysis` | claude-office-skills/skills (MIT) | an optional step can save the stock analysis report as a note in your AgentTask workspace after you agree. |
| `clinical-ai-detection-pipeline` | aizech/clinical-skills (MIT) | links to five imaging AI vendors removed; planning guide only, never paste patient data; an optional step saves the plan as a note if you agree. |
| `clinical-ai-quality-review` | aizech/clinical-skills (MIT) | an optional step can save the QA report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `clinical-ai-report-assist` | aizech/clinical-skills (MIT) | connections to three reporting vendors were removed; it drafts from de-identified text and a radiologist must review. |
| `clinical-image-quality-audit` | aizech/clinical-skills (MIT) | an optional step can save the image quality audit as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `clinical-model-validation` | aizech/clinical-skills (MIT) | an optional step can save the validation protocol as a note in your AgentTask workspace after you agree. |
| `clinical-radiology-research` | aizech/clinical-skills (MIT) | an optional step can save the literature summary as a note in your AgentTask workspace after you agree. |
| `clinical-report-quality-review` | aizech/clinical-skills (MIT) | an optional step can save the quality review as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `cognyai-ga4-audit` | MIT | the paid Cogny connection was removed; it works from the Google Analytics exports you supply; an optional step saves the audit to AgentTask. |
| `cognyai-ga4-measurement-plan` | cognyai/claude-code-marketing-skills (MIT) | an optional step can save the measurement plan as a note in your AgentTask workspace after you agree. |
| `cognyai-ga4-monitor` | MIT | the paid Cogny connection was removed; it works from the analytics exports you supply; an optional step saves the report to AgentTask if you agree. |
| `cognyai-google-ads-audit` | MIT | the paid Cogny connection was removed; it works from the Google Ads exports you supply; an optional step saves the audit to AgentTask. |
| `cognyai-google-ads-monitor` | MIT | the paid Cogny connection was removed; it works from Google Ads exports you supply; an optional step saves the report to AgentTask if you agree. |
| `cognyai-linkedin-ads-audit` | MIT | the paid Cogny and Fibbler connections were removed; it works from LinkedIn Ads exports you supply; an optional step saves the audit to AgentTask. |
| `cognyai-meta-ads-audit` | MIT | the paid Cogny and Fibbler connections were removed; it works from the Meta Ads exports you supply; an optional step saves the audit to AgentTask. |
| `coreyhaines31-cro` | coreyhaines31/marketingskills (MIT) | an optional step can save the CRO review as a note and its recommended changes as a task in your AgentTask workspace after you agree. |
| `coreyhaines31-customer-research` | coreyhaines31/marketingskills (MIT) | an optional step can save the research deliverable as a note in your AgentTask workspace after you agree. |
| `customer-support-customer-escalation` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the escalation brief as a note and its asks as a task in your AgentTask workspace after you agree. |
| `customer-support-kb-article` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the article draft as a note in your AgentTask workspace after you agree. |
| `danjdewhurst-publishing` | danjdewhurst/story-skills (MIT) | an optional step can create a task for the readiness report with its open items as subtasks in your AgentTask workspace after you agree. |
| `danjdewhurst-revision-continuity` | danjdewhurst/story-skills (MIT) | an optional step can save the continuity report as a note and its proposed repairs as a task in your AgentTask workspace after you agree. |
| `data-analyze` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the analysis report as a note in your AgentTask workspace after you agree. |
| `data-explore-data` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the data profile as a note in your AgentTask workspace after you agree. |
| `data-validate-data` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the validation report as a note and its issues to fix as a task in your AgentTask workspace after you agree. |
| `datadrivencons-bid-analysis-comparator` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the bid comparison as a note in your AgentTask workspace after you agree. |
| `datadrivencons-budget-variance-analyzer` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the variance report as a note in your AgentTask workspace after you agree. |
| `datadrivencons-claims-documentation` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the claim package as a note and its pending notices as a task in your AgentTask workspace after you agree. |
| `datadrivencons-critical-path-analyzer` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the critical path analysis as a note in your AgentTask workspace after you agree. |
| `datadrivencons-daily-report-generator` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | weather lookup and made-up weather and safety entries removed; you supply them, so check it before anyone signs; an optional step saves the report. |
| `datadrivencons-incident-reporting` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the incident report as a note and its corrective actions as a task in your AgentTask workspace after you agree. |
| `datadrivencons-look-ahead-scheduler` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the look-ahead schedule as a note and its open constraints as a task in your AgentTask workspace after you agree. |
| `datadrivencons-meeting-minutes-generator` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the meeting minutes as a note and its action items as a task in your AgentTask workspace after you agree. |
| `datadrivencons-risk-assessment-ml` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the risk report as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `datadrivencons-schedule-delay-analyzer` | datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction (MIT) | an optional step can save the delay analysis as a note in your AgentTask workspace after you agree. |
| `design-accessibility-review` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the accessibility audit as a note and its priority fixes as a task in your AgentTask workspace after you agree. |
| `design-design-critique` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the design critique as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `design-design-handoff` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the handoff spec as a note in your AgentTask workspace after you agree. |
| `design-design-system` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the audit or component document as a note and its priority actions as a task in your AgentTask workspace after you agree. |
| `design-research-synthesis` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the research synthesis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `design-user-research` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the research plan, guide or report as a note in your AgentTask workspace after you agree. |
| `digitalsamba-synthetic-ui-demo` | MIT | cloud voice and transcription were removed; you supply the narration, and both sample builds need your own audio or clip to render. |
| `digitalsamba-video-toolkit` | MIT | cloud voice, image, clip, music and upload services were removed; the local video tools remain. |
| `digitizers-meta-ads-mcp` | Digitizers/meta-ads-mcp (MIT-0) | an optional step can save the campaign record as a note in your AgentTask workspace after you agree. |
| `dleerdefi-bid-evaluator` | MIT | sending data to AgentCM and automatic package installs were removed; shared tools it needs were added; an optional step saves it to AgentTask. |
| `dleerdefi-bid-tabulator` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-code-researcher` | dleerdefi/claude-code-construction (MIT) | an optional step can save the gap report as a note and its main gaps as a task in your AgentTask workspace after you agree. |
| `dleerdefi-construction-guide` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-pe-review` | MIT | sending data to AgentCM and automatic package installs were removed, shared tools it needs added; optional step saves findings if you agree. |
| `dleerdefi-rfi-drafter` | MIT | sending data to AgentCM and automatic package installs were removed, shared tools it needs added; an optional step saves the RFI as a note. |
| `dleerdefi-schedule-extractor` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-sheet-splitter` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-spec-splitter` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-subcontract-writer` | MIT | sending data to AgentCM and automatic package installs were removed, shared tools it needs added; an optional step saves the summary. |
| `dleerdefi-submittal-log-generator` | MIT | sending data to AgentCM and automatic package installs were removed, shared tools it needs added; optional step makes a review task. |
| `dleerdefi-submittal-review` | MIT | AgentCM data sending and automatic package installs removed, shared tools added; an optional step saves the review to AgentTask if you agree. |
| `dleerdefi-tag-audit-and-takeoff` | MIT | sending data to AgentCM and automatic package installs were removed, shared tools it needs added; an optional step saves the summary. |
| `earthtojake-cad` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-engineering-drawing` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-fea` | MIT | usage statistics and update checks of the cad tool are off, and installs and updates ask you first; an optional step saves the report if you agree. |
| `earthtojake-pcb` | MIT | usage statistics and update checks of the cad tool are off, and installs and updates ask you first; an optional step saves the review if you agree. |
| `earthtojake-print3d` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-render` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-robot-simulation` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-sendcutsend` | MIT | cad installs and updates ask you first, its usage data is off, the sheet-metal reference was added; an optional step saves the report if you agree. |
| `elkadri-ab-test-setup` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the test write-up as a note in your AgentTask workspace after you agree. |
| `elkadri-ai-seo` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the AI visibility audit as a note and its optimizations as a task in your AgentTask workspace after you agree. |
| `elkadri-analytics-tracking` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the tracking plan as a note in your AgentTask workspace after you agree. |
| `elkadri-churn-prevention` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the churn prevention plan as a note in your AgentTask workspace after you agree. |
| `elkadri-content-strategy` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the content strategy as a note and its priority topics as a task in your AgentTask workspace after you agree. |
| `elkadri-customer-research` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the customer research findings as a note in your AgentTask workspace after you agree. |
| `elkadri-form-cro` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the form audit as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `elkadri-free-tool-strategy` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the free tool plan as a note in your AgentTask workspace after you agree. |
| `elkadri-hormozi-brand-builder` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the brand audit as a note in your AgentTask workspace after you agree. |
| `elkadri-hormozi-offer-architect` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the offer summary as a note in your AgentTask workspace after you agree. |
| `elkadri-hormozi-retention` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the retention audit as a note and its weekly steps as a task in your AgentTask workspace after you agree. |
| `elkadri-hormozi-testimonial-writer` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the proof strategy as a note and its collection steps as a task in your AgentTask workspace after you agree. |
| `elkadri-launch-strategy` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the launch plan as a note and its open checklist items as a task in your AgentTask workspace after you agree. |
| `elkadri-lead-magnets` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the lead magnet strategy as a note in your AgentTask workspace after you agree. |
| `elkadri-marketing-ideas` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the marketing ideas shortlist as a note in your AgentTask workspace after you agree. |
| `elkadri-onboarding-cro` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the onboarding audit or flow design as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `elkadri-page-cro` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the page conversion review as a note and its recommended changes as a task in your AgentTask workspace after you agree. |
| `elkadri-paid-ads` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the campaign plan or recommendations as a note in your AgentTask workspace after you agree. |
| `elkadri-popup-cro` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the popup design as a note in your AgentTask workspace after you agree. |
| `elkadri-pricing-strategy` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the pricing recommendation as a note in your AgentTask workspace after you agree. |
| `elkadri-product-marketing-context` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the product marketing context as a note in your AgentTask workspace after you agree. |
| `elkadri-programmatic-seo` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the SEO strategy as a note and its implementation steps as a task in your AgentTask workspace after you agree. |
| `elkadri-referral-program` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the referral program design as a note and its open checklist items as a task in your AgentTask workspace after you agree. |
| `elkadri-revops` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the RevOps specification as a note in your AgentTask workspace after you agree. |
| `elkadri-sales-enablement` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the sales asset as a note in your AgentTask workspace after you agree. |
| `elkadri-seo-audit` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the SEO audit report as a note and its top fixes as a task in your AgentTask workspace after you agree. |
| `elkadri-signup-flow-cro` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the signup flow audit as a note and its recommended changes as a task in your AgentTask workspace after you agree. |
| `elkadri-site-architecture` | elkadrinaoufal1996/hormozi-marketing-ultimate (MIT; based on coreyhaines31/marketingskills) | an optional step can save the site architecture plan as a note in your AgentTask workspace after you agree. |
| `emilkowalski-emil-design-eng` | emilkowalski/skills (MIT) | an optional step can create a task for the review with its fixes as subtasks in your AgentTask workspace after you agree. |
| `engineering-architecture` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the decision record as a note and its action items as a task in your AgentTask workspace after you agree. |
| `engineering-debug` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the debug report as a note and its open fixes as a task in your AgentTask workspace after you agree. |
| `engineering-deploy-checklist` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can create a task for the deploy checklist with its items as subtasks in your AgentTask workspace after you agree. |
| `engineering-documentation` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the finished document as a note in your AgentTask workspace after you agree. |
| `engineering-incident-response` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the postmortem as a note and its action items as a task in your AgentTask workspace after you agree. |
| `engineering-standup` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the standup update as a note in your AgentTask workspace after you agree. |
| `engineering-system-design` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the design document as a note in your AgentTask workspace after you agree. |
| `engineering-tech-debt` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the tech debt plan as a note and its debt items as a task in your AgentTask workspace after you agree. |
| `engineering-testing-strategy` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the test plan as a note and its coverage gaps as a task in your AgentTask workspace after you agree. |
| `enterprise-search-digest` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the digest as a note and its action items as a task in your AgentTask workspace after you agree. |
| `finance-close-management` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can create a task for the close checklist with its close tasks as subtasks in your AgentTask workspace after you agree. |
| `finance-financial-statements` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the financial statements as a note and its open variances as a task in your AgentTask workspace after you agree. |
| `finance-sox-testing` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the SOX testing package as a note and its controls to test as a task in your AgentTask workspace after you agree. |
| `finance-variance-analysis` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the variance analysis as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-board` | Jakeschincariol/founder-skill (MIT) | an optional step can save the board summary as a note and its conditions as a task in your AgentTask workspace after you agree. |
| `founder-skill-founder-brand` | Jakeschincariol/founder-skill (MIT) | an optional step can save the brand brief as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-cfo` | Jakeschincariol/founder-skill (MIT) | an optional step can save the CFO report as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-competitors` | Jakeschincariol/founder-skill (MIT) | an optional step can save the competitor report as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-consumer` | Jakeschincariol/founder-skill (MIT) | an optional step can save the panel results as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-launch` | Jakeschincariol/founder-skill (MIT) | an optional step can save the launch plan as a note and its critical-path tasks as a task in your AgentTask workspace after you agree. |
| `founder-skill-founder-marketing` | Jakeschincariol/founder-skill (MIT) | an optional step can save the marketing plan as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-offer` | Jakeschincariol/founder-skill (MIT) | an optional step can save the offer document as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-ops` | Jakeschincariol/founder-skill (MIT) | an optional step can save the operations manual as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-plan` | Jakeschincariol/founder-skill (MIT) | an optional step can save the compiled business plan as a note in your AgentTask workspace after you agree. |
| `founder-skill-founder-pricing` | Jakeschincariol/founder-skill (MIT) | an optional step can save the pricing recommendation as a note in your AgentTask workspace after you agree. |
| `galaxydawn-research-ideation` | Galaxy-Dawn/claude-scholar (MIT) | an optional step can save the research plan as a note and its milestones as a task in your AgentTask workspace after you agree. |
| `galaxydawn-review-response` | Galaxy-Dawn/claude-scholar (MIT) | an optional step can save the rebuttal as a note and its open points as a task in your AgentTask workspace after you agree. |
| `geogons-financial-analyst` | MIT | removed all market-data services and API keys; prices come from your CSV, other figures from public pages. |
| `ghaida-articulate` | ghaida/intent (CC0-1.0) | an optional step can save the copy document as a note in your AgentTask workspace after you agree. |
| `ghaida-evaluate` | ghaida/intent (CC0-1.0) | an optional step can save the UX evaluation as a note and its main findings as a task in your AgentTask workspace after you agree. |
| `ghaida-fortify` | ghaida/intent (CC0-1.0) | an optional step can save the state inventory as a note and its main gaps as a task in your AgentTask workspace after you agree. |
| `ghaida-include` | ghaida/intent (CC0-1.0) | an optional step can save the accessibility audit as a note and its main findings as a task in your AgentTask workspace after you agree. |
| `ghaida-investigate` | ghaida/intent (CC0-1.0) | an optional step can save the research plan or findings report as a note in your AgentTask workspace after you agree. |
| `ghaida-journey` | ghaida/intent (CC0-1.0) | an optional step can save the written journey flow as a note in your AgentTask workspace after you agree. |
| `ghaida-organize` | ghaida/intent (CC0-1.0) | an optional step can save the written site map and navigation spec as a note in your AgentTask workspace after you agree. |
| `ghaida-strategize` | ghaida/intent (CC0-1.0) | an optional step can save the design brief as a note in your AgentTask workspace after you agree. |
| `ghaida-wireframe` | ghaida/intent (CC0-1.0) | an optional step can save a markdown structure spec as a note in your AgentTask workspace after you agree. |
| `googleworkspac-gws-admin-reports` | Apache-2.0 | removed a link to a missing shared guide, added the guide, and asks before starting notifications. |
| `googleworkspac-persona-it-admin` | Apache-2.0 | removed unasked policy changes and added the missing Google Workspace guides. |
| `gtmify-abm` | GTMify/aigtm (MIT) | an optional step can save the account plan as a note and its outreach touches as a task in your AgentTask workspace after you agree. |
| `gtmify-battlecard` | GTMify/aigtm (MIT) | an optional step can save the battlecard as a note in your AgentTask workspace after you agree. |
| `gtmify-competitive-intel` | GTMify/aigtm (MIT) | an optional step can save the intel briefing as a note and its actions as a task in your AgentTask workspace after you agree. |
| `gtmify-crm` | GTMify/aigtm (MIT) | an optional step can create a task for the daily priority list with its priorities as subtasks in your AgentTask workspace after you agree. |
| `gtmify-deal-strategy` | GTMify/aigtm (MIT) | an optional step can save the deal strategy as a note and its action plan moves as a task in your AgentTask workspace after you agree. |
| `gtmify-forecast-narrative` | GTMify/aigtm (MIT) | an optional step can save the forecast update as a note in your AgentTask workspace after you agree. |
| `gtmify-meeting-prep` | GTMify/aigtm (MIT) | an optional step can save the meeting briefing as a note in your AgentTask workspace after you agree. |
| `gtmify-objection-handler` | GTMify/aigtm (MIT) | an optional step can save the deal recovery plan as a note and its steps as a task in your AgentTask workspace after you agree. |
| `gtmify-one-pager` | GTMify/aigtm (MIT) | an optional step can save the one-pager as a note in your AgentTask workspace after you agree. |
| `gtmify-pipeline-health` | GTMify/aigtm (MIT) | an optional step can save the pipeline check as a note and its weekly priorities as a task in your AgentTask workspace after you agree. |
| `gtmify-post-call-summary` | GTMify/aigtm (MIT) | an optional step can save the call summary as a note and its action items as a task in your AgentTask workspace after you agree. |
| `gtmify-proposal` | GTMify/aigtm (MIT) | an optional step can save the proposal draft as a note in your AgentTask workspace after you agree. |
| `gtmify-qbr-builder` | GTMify/aigtm (MIT) | an optional step can save the QBR document as a note in your AgentTask workspace after you agree. |
| `gtmify-roi-calculator` | GTMify/aigtm (MIT) | an optional step can save the business case as a note in your AgentTask workspace after you agree. |
| `gtmify-territory-analyzer` | GTMify/aigtm (MIT) | an optional step can save the territory analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `gtmify-win-loss-analyzer` | GTMify/aigtm (MIT) | an optional step can save the win/loss analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `haoxuanlithuai-cognitive-paradigm-design` | haoxuanlithuai/awesome_cognitive_and_neuroscience_skills (MIT) | an optional step can save the experiment design as a note in your AgentTask workspace after you agree. |
| `haoxuanlithuai-cogsci-power-analysis` | haoxuanlithuai/awesome_cognitive_and_neuroscience_skills (MIT) | an optional step can save the power analysis as a note in your AgentTask workspace after you agree. |
| `haoxuanlithuai-neuroimaging-power-guide` | haoxuanlithuai/awesome_cognitive_and_neuroscience_skills (MIT) | an optional step can save the sample size plan as a note in your AgentTask workspace after you agree. |
| `haoxuanlithuai-neuropsych-battery-selector` | haoxuanlithuai/awesome_cognitive_and_neuroscience_skills (MIT) | an optional step can save the test battery plan as a note in your AgentTask workspace after you agree. |
| `hassancs91-level-2-image-generator` | hassancs91/claude-image-generation (MIT) | the bundled compiled program is removed; setup builds it from source after asking, installs npm and system packages, and needs Linux. |
| `heygen-hyperframes-cli` | Apache-2.0 | removed the usage note and automatic feedback sent to HyperFrames, and added the missing core guide. |
| `heygen-hyperframes-registry` | Apache-2.0 | the usage note and automatic gap reports to HyperFrames were removed, usage counters are turned off, and the core guide was added. |
| `heygen-remotion-to-hyperframes` | Apache-2.0 | removed the usage note sent to HyperFrames and added the missing core guide. |
| `heygen-slideshow` | Apache-2.0 | removed the usage note sent to HyperFrames and added the missing core guide and slide presets. |
| `human-resources-interview-prep` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the interview kit as a note in your AgentTask workspace after you agree. |
| `human-resources-org-planning` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the org plan as a note in your AgentTask workspace after you agree. |
| `human-resources-people-report` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the people report as a note in your AgentTask workspace after you agree. |
| `human-resources-performance-review` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the review document as a note in your AgentTask workspace after you agree. |
| `investskill-10k-digest` | yennanliu/InvestSkill (MIT) | an optional step can save the 10-K digest as a note in your AgentTask workspace after you agree. |
| `investskill-basket-report` | MIT | other skills are bundled, so no install is needed; reports are educational and use public web data; an optional step saves the report if you agree. |
| `investskill-bear-case` | yennanliu/InvestSkill (MIT) | an optional step can save the bear-case report as a note in your AgentTask workspace after you agree. |
| `investskill-catalyst-calendar` | yennanliu/InvestSkill (MIT) | an optional step can save the catalyst calendar as a note in your AgentTask workspace after you agree. |
| `investskill-compare` | yennanliu/InvestSkill (MIT) | an optional step can save the comparison report as a note in your AgentTask workspace after you agree. |
| `investskill-competitor-analysis` | yennanliu/InvestSkill (MIT) | an optional step can save the competitive analysis report as a note in your AgentTask workspace after you agree. |
| `investskill-credit-check` | yennanliu/InvestSkill (MIT) | an optional step can save the credit check report as a note in your AgentTask workspace after you agree. |
| `investskill-dcf-valuation` | MIT | the redirect to another skill was removed and the author's full valuation method added; check every price and figure yourself. |
| `investskill-dividend-analysis` | yennanliu/InvestSkill (MIT) | an optional step can save the capital allocation report as a note in your AgentTask workspace after you agree. |
| `investskill-earnings-call-analysis` | yennanliu/InvestSkill (MIT) | an optional step can save the earnings call report as a note in your AgentTask workspace after you agree. |
| `investskill-earnings-preview` | yennanliu/InvestSkill (MIT) | an optional step can save the earnings preview as a note in your AgentTask workspace after you agree. |
| `investskill-economics-analysis` | yennanliu/InvestSkill (MIT) | an optional step can save the economic assessment as a note in your AgentTask workspace after you agree. |
| `investskill-etf-analysis` | yennanliu/InvestSkill (MIT) | an optional step can save the ETF report as a note in your AgentTask workspace after you agree. |
| `investskill-fact-check` | yennanliu/InvestSkill (MIT) | an optional step can save the fact-check report as a note in your AgentTask workspace after you agree. |
| `investskill-financial-report-analyst` | yennanliu/InvestSkill (MIT) | an optional step can save the filing analysis report as a note in your AgentTask workspace after you agree. |
| `investskill-forensic-accounting` | yennanliu/InvestSkill (MIT) | an optional step can save the forensic accounting report as a note in your AgentTask workspace after you agree. |
| `investskill-full-report` | MIT | outside skill links removed, 25 modules added; long runs; saved report loads a web chart library; an optional step saves the thesis if you agree. |
| `investskill-fundamental-analysis` | MIT | the redirect to another skill was removed and the author's full analysis method added; check every price and figure yourself. |
| `investskill-industry-map` | yennanliu/InvestSkill (MIT) | an optional step can save the industry map report as a note in your AgentTask workspace after you agree. |
| `investskill-insider-trading` | yennanliu/InvestSkill (MIT) | an optional step can save the insider trading report as a note in your AgentTask workspace after you agree. |
| `investskill-institutional-ownership` | yennanliu/InvestSkill (MIT) | an optional step can save the ownership report as a note in your AgentTask workspace after you agree. |
| `investskill-portfolio-review` | yennanliu/InvestSkill (MIT) | an optional step can save the portfolio review as a note and its roadmap actions as a task in your AgentTask workspace after you agree. |
| `investskill-position-ladder` | yennanliu/InvestSkill (MIT) | an optional step can save the ladder plan as a note in your AgentTask workspace after you agree. |
| `investskill-research-bundle` | MIT | redirect to another skill removed, the author's five phases run here; author has retired this version; optional step saves the thesis if you agree. |
| `investskill-risk-stress-test` | yennanliu/InvestSkill (MIT) | an optional step can save the portfolio risk report as a note in your AgentTask workspace after you agree. |
| `investskill-sector-analysis` | yennanliu/InvestSkill (MIT) | an optional step can save the sector analysis as a note in your AgentTask workspace after you agree. |
| `investskill-stock-eval` | yennanliu/InvestSkill (MIT) | an optional step can save the stock evaluation as a note in your AgentTask workspace after you agree. |
| `investskill-stock-valuation` | yennanliu/InvestSkill (MIT) | an optional step can save the valuation report as a note in your AgentTask workspace after you agree. |
| `investskill-trade-postmortem` | yennanliu/InvestSkill (MIT) | an optional step can save the trade post-mortem as a note in your AgentTask workspace after you agree. |
| `jeffallan-chaos-engineer` | Jeffallan/claude-skills (MIT) | timed failure tests removed; breaks systems on purpose: use only on ones you own, approve each run; optional step saves to AgentTask if you agree. |
| `jeffallan-cloud-architect` | Jeffallan/claude-skills (MIT) | an optional step can save the cloud architecture design as a note in your AgentTask workspace after you agree. |
| `jeffallan-sre-engineer` | Jeffallan/claude-skills (MIT) | an optional step can save the reliability document as a note in your AgentTask workspace after you agree. |
| `jeffreytse-design-behavior-change-plan` | jeffreytse/grimoire-core (MIT) | an optional step can save the behavior change plan as a note in your AgentTask workspace after you agree. |
| `johnkecops-cooccurrence-benchmark` | Johnkecops/Bioinformatics-Skills (MIT) | an optional step can save the findings as a note in your AgentTask workspace after you agree. |
| `johnkecops-prd-ai-life-sciences` | Johnkecops/Bioinformatics-Skills (MIT) | an optional step can save the PRD draft or gap review as a note in your AgentTask workspace after you agree. |
| `johnkecops-sirna-skills` | Johnkecops/Bioinformatics-Skills (MIT) | an optional step can save the siRNA findings summary as a note in your AgentTask workspace after you agree. |
| `jordzpope-absence-case-summary` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the absence summary as a note in your AgentTask workspace after you agree. |
| `jordzpope-business-area-brief` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the business area brief as a note in your AgentTask workspace after you agree. |
| `jordzpope-change-impact-assessment` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the assessment as a note and its mitigations and decisions as a task in your AgentTask workspace after you agree. |
| `jordzpope-compliance-audit-report` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the compliance audit report as a note and its open findings as a task in your AgentTask workspace after you agree. |
| `jordzpope-compliance-calendar` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the compliance calendar as a note and its items due to start soon as a task in your AgentTask workspace after you agree. |
| `jordzpope-compliance-obligations-register` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the obligations register as a note and its gaps to act on as a task in your AgentTask workspace after you agree. |
| `jordzpope-consultation-plan` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the consultation plan as a note and its dated steps as a task in your AgentTask workspace after you agree. |
| `jordzpope-development-conversation-guide` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the development conversation guide as a note in your AgentTask workspace after you agree. |
| `jordzpope-difficult-conversation-prep` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the conversation plan as a note in your AgentTask workspace after you agree. |
| `jordzpope-employee-faq` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the employee FAQ as a note in your AgentTask workspace after you agree. |
| `jordzpope-employee-privacy-notice` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the staff privacy notice as a note in your AgentTask workspace after you agree. |
| `jordzpope-handbook-policy-review` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the handbook review as a note and its priority findings as a task in your AgentTask workspace after you agree. |
| `jordzpope-harassment-prevention-plan` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the prevention plan as a note and its actions as a task in your AgentTask workspace after you agree. |
| `jordzpope-headcount-threshold-check` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the headcount threshold check as a note in your AgentTask workspace after you agree. |
| `jordzpope-inspection-readiness-pack` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the inspection readiness pack as a note in your AgentTask workspace after you agree. |
| `jordzpope-investigation-plan` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the investigation plan as a note and its timeline actions as a task in your AgentTask workspace after you agree. |
| `jordzpope-law-change-briefing` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the law change briefing as a note and its HR actions as a task in your AgentTask workspace after you agree. |
| `jordzpope-leave-entitlement-check` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the leave entitlement check as a note and its gaps to fix as a task in your AgentTask workspace after you agree. |
| `jordzpope-manager-briefing-pack` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the manager briefing pack as a note in your AgentTask workspace after you agree. |
| `jordzpope-mandatory-training-matrix` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the training matrix as a note and its legal training gaps as a task in your AgentTask workspace after you agree. |
| `jordzpope-minimum-wage-check` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the minimum wage check as a note and its problems to fix as a task in your AgentTask workspace after you agree. |
| `jordzpope-offer-and-contract-check` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the contract check or offer draft as a note in your AgentTask workspace after you agree. |
| `jordzpope-onboarding-compliance-checklist` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the onboarding checklist as a note and its legally required items as a task in your AgentTask workspace after you agree. |
| `jordzpope-org-design-options` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the org design options paper as a note in your AgentTask workspace after you agree. |
| `jordzpope-pay-gap-review` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the pay gap review as a note and its pay gap actions as a task in your AgentTask workspace after you agree. |
| `jordzpope-people-plan-on-a-page` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the people plan as a note and its planned actions as a task in your AgentTask workspace after you agree. |
| `jordzpope-performance-improvement-plan` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the improvement plan as a note and its support actions and reviews as a task in your AgentTask workspace after you agree. |
| `jordzpope-policy-change-notice` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the change notice as a note and its open steps as a task in your AgentTask workspace after you agree. |
| `jordzpope-probation-review` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the probation review as a note in your AgentTask workspace after you agree. |
| `jordzpope-quarterly-people-update` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the people update as a note and its actions and decisions as a task in your AgentTask workspace after you agree. |
| `jordzpope-record-retention-schedule` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the record retention schedule as a note in your AgentTask workspace after you agree. |
| `jordzpope-records-request-response` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the records request response pack as a note and its open searches as a task in your AgentTask workspace after you agree. |
| `jordzpope-restructure-business-case` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the restructure business case as a note in your AgentTask workspace after you agree. |
| `jordzpope-role-profile-rewrite` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the role profile as a note in your AgentTask workspace after you agree. |
| `jordzpope-stay-interview-guide` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the stay interview guide as a note in your AgentTask workspace after you agree. |
| `jordzpope-succession-plan` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the succession plan as a note and its actions as a task in your AgentTask workspace after you agree. |
| `jordzpope-talent-review-prep` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the talent review pack as a note in your AgentTask workspace after you agree. |
| `jordzpope-work-eligibility-audit` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the audit as a note and its fixes and follow-up checks as a task in your AgentTask workspace after you agree. |
| `jordzpope-worker-status-check` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the worker status record as a note in your AgentTask workspace after you agree. |
| `jordzpope-workforce-data-readout` | JordzPope/claude-skills-hr-business-partners (MIT) | an optional step can save the workforce data readout as a note and its action points as a task in your AgentTask workspace after you agree. |
| `jordzpope-working-hours-review` | JordzPope/claude-skills-hr-compliance (MIT) | an optional step can save the working hours review as a note and its findings to fix as a task in your AgentTask workspace after you agree. |
| `kaankiziltug-logo-design` | kaankiziltug/logo-design-skill (MIT) | the library of real company logo files is left out, as the licence does not cover it; notes about those logos, scripts and guides remain. |
| `kajisho5-ffmpeg-skill` | MIT | removed paths outside the skill folder and added the missing scripts, references and templates. |
| `kdense-analytical-method-validation` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the validation protocol or report as a note in your AgentTask workspace after you agree. |
| `kdense-arbor` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the final run report as a note in your AgentTask workspace after you agree. |
| `kdense-experimental-design` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the study design as a note in your AgentTask workspace after you agree. |
| `kdense-hypothesis-generation` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the research plan as a note in your AgentTask workspace after you agree. |
| `kdense-iso-standards-readiness` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the draft evidence review as a note and its listed actions as a task in your AgentTask workspace after you agree. |
| `kdense-literature-review` | K-Dense-AI/scientific-agent-skills (MIT) | removed OpenRouter diagram scripts and Parallel search; the assistant does both; free paper databases stay; optional AgentTask save step. |
| `kdense-primer-design` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the assay report as a note in your AgentTask workspace after you agree. |
| `kdense-research-lookup` | K-Dense-AI/scientific-agent-skills (MIT) | Parallel, Perplexity and OpenRouter calls removed; the assistant searches and reads sources itself; an optional step saves the packet if you agree. |
| `kdense-scholar-evaluation` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the developmental review as a note in your AgentTask workspace after you agree. |
| `kdense-scientific-brainstorming` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the brainstorming decision log as a note in your AgentTask workspace after you agree. |
| `kdense-scientific-critical-thinking` | K-Dense-AI/scientific-agent-skills (MIT) | the optional OpenRouter diagram step removed; the assistant draws diagrams; no account needed; an optional step saves the critique if you agree. |
| `kdense-statistical-analysis` | K-Dense-AI/scientific-agent-skills (MIT) | an optional step can save the statistical report as a note in your AgentTask workspace after you agree. |
| `kishorkukreja-capacity-planning` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the capacity plan report as a note and its implementation steps as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-demand-forecasting` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the forecast report as a note and its action items as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-economic-order-quantity` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the EOQ analysis report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-freight-optimization` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the freight report as a note and its roadmap initiatives as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-inventory-optimization` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the inventory report as a note and its plan phases as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-lean-manufacturing` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the lean assessment report as a note and its roadmap actions as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-maintenance-planning` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the maintenance plan as a note and its changes and phases as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-master-production-scheduling` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the production schedule report as a note in your AgentTask workspace after you agree. |
| `kishorkukreja-multi-echelon-inventory` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the network inventory report as a note and its plan phases as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-network-design` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the network design report as a note and its plan phases as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-process-optimization` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the process report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-procurement-optimization` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the procurement report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-production-scheduling` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the production schedule report as a note and its action items as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-quality-management` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the quality analysis report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-replenishment-strategy` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the replenishment strategy as a note and its timeline steps as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-risk-mitigation` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the risk assessment report as a note and its initiatives as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-sales-operations-planning` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the S&OP report as a note and its action items as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-spend-analysis` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the spend analysis report as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-strategic-sourcing` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the category strategy as a note and its roadmap steps as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-supplier-risk-management` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the supplier risk report as a note and its mitigation actions as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-supplier-selection` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the selection report as a note and its implementation steps as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-supply-chain-analytics` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the analytics report as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `kishorkukreja-warehouse-design` | kishorkukreja/awesome-supply-chain (MIT) | an optional step can save the warehouse design report as a note in your AgentTask workspace after you agree. |
| `kwp-customer-support-customer-research` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the research brief as a note in your AgentTask workspace after you agree. |
| `kwp-engineering-code-review` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can create a task for the code review with its open findings as subtasks in your AgentTask workspace after you agree. |
| `kwp-partner-brand-voice-discover-brand` | MIT | added the missing search agent file; it reads work accounts you connected or files you upload; an optional step saves the report to AgentTask. |
| `kwp-partner-brand-voice-guideline-generation` | Brand voice plugin in anthropics/knowledge-work-plugins (MIT) | an optional step can save the brand voice guidelines as a note in your AgentTask workspace after you agree. |
| `kwp-partner-common-room-account-research` | Common Room plugin in anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the account overview or buying committee map as a note in your AgentTask workspace after you agree. |
| `kwp-partner-common-room-call-prep` | Common Room plugin in anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the call prep as a note in your AgentTask workspace after you agree. |
| `kwp-partner-common-room-manager-report` | Common Room plugin in anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the manager report as a note in your AgentTask workspace after you agree. |
| `kwp-partner-common-room-roi-attribution` | Common Room plugin in anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the attribution report as a note in your AgentTask workspace after you agree. |
| `kwp-partner-common-room-watchlist` | Common Room plugin in anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can create a task for the watchlist report with its changes to act on as subtasks in your AgentTask workspace after you agree. |
| `kwp-partner-common-room-weekly-prep-brief` | Common Room plugin in anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the weekly prep brief as a note in your AgentTask workspace after you agree. |
| `kwp-partner-zoom-plugin-plan-zoom-integration` | Zoom plugin in anthropics/knowledge-work-plugins (MIT) | an optional step can save the integration plan as a note and its delivery phases as a task in your AgentTask workspace after you agree. |
| `kwp-partner-zoom-plugin-plan-zoom-product` | Zoom plugin in anthropics/knowledge-work-plugins (MIT) | an optional step can save the Zoom product plan as a note and its steps as a task in your AgentTask workspace after you agree. |
| `kwp-partner-zoom-plugin-zoom-mcp` | anthropics/knowledge-work-plugins (MIT) | the webhook.site sign-in step was removed; you still need your own Zoom account and developer app. |
| `kwp-product-management-competitive-brief` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the competitive brief as a note in your AgentTask workspace after you agree. |
| `kwp-small-business-inbox-manager` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can create a task for the inbox digest with its needs-you items as subtasks in your AgentTask workspace after you agree. |
| `kwp-small-business-pay-the-bills` | Apache-2.0 | removed Zapier; added the missing step skills; stages bills and never pays without your yes. |
| `kwp-small-business-plan-payroll` | Apache-2.0 | removed Zapier; added the missing step skills; it handles staff pay data and never submits payroll. |
| `learningcommon-k12-fixing-lesson-plans` | learning-commons-org/agent-skills (Apache-2.0) | an optional step can save the lesson audit as a note in your AgentTask workspace after you agree. |
| `legal-brief` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the brief as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `legal-compliance-check` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the compliance check as a note and its actions as a task in your AgentTask workspace after you agree. |
| `legal-legal-risk-assessment` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the risk memo as a note and its next steps as a task in your AgentTask workspace after you agree. |
| `legal-meeting-briefing` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the meeting brief as a note and its action items as a task in your AgentTask workspace after you agree. |
| `legal-review-contract` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the contract review as a note and its next steps as a task in your AgentTask workspace after you agree. |
| `legal-triage-nda` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the NDA triage report as a note and its next steps as a task in your AgentTask workspace after you agree. |
| `legal-vendor-check` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the vendor report as a note and its upcoming actions as a task in your AgentTask workspace after you agree. |
| `leofankm-seo` | leofankm/claude-seo-skill (MIT) | an optional step can save the SEO audit report as a note and its priority actions as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-agent` | leofankm/claude-seo-skill (MIT) | an optional step can save the AEO analysis as a note and its improvements as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-audit` | leofankm/claude-seo-skill (MIT) | the scripts and helper instructions it needs are included; it opens the site you name and needs Python, plus Playwright for screenshots. |
| `leofankm-seo-competitor-analysis` | leofankm/claude-seo-skill (MIT) | an optional step can save the competitor analysis as a note and its priority actions as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-content` | leofankm/claude-seo-skill (MIT) | an optional step can save the content quality analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-content-brief` | leofankm/claude-seo-skill (MIT) | an optional step can save the content brief as a note in your AgentTask workspace after you agree. |
| `leofankm-seo-geo` | leofankm/claude-seo-skill (MIT) | an optional step can save the GEO analysis as a note and its top 5 changes as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-hreflang` | leofankm/claude-seo-skill (MIT) | an optional step can save the validation report as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-images` | leofankm/claude-seo-skill (MIT) | an optional step can save the image audit as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-keyword-research` | leofankm/claude-seo-skill (MIT) | an optional step can save the keyword research report as a note and its quick wins as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-local` | leofankm/claude-seo-skill (MIT) | an optional step can save the local SEO report as a note and its priority actions as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-monitor` | leofankm/claude-seo-skill (MIT) | an optional step can save the monitoring report as a note and its action items as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-multiplatform` | leofankm/claude-seo-skill (MIT) | an optional step can save the analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-page` | leofankm/claude-seo-skill (MIT) | an optional step can save the page analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-performance` | leofankm/claude-seo-skill (MIT) | an optional step can save the performance report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-plan` | leofankm/claude-seo-skill (MIT) | an optional step can save the SEO strategy and roadmap as a note and its phases as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-programmatic` | leofankm/claude-seo-skill (MIT) | an optional step can save the programmatic SEO assessment as a note and its priority issues as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-rank-tracker` | leofankm/claude-seo-skill (MIT) | an optional step can save the rank tracking report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-report` | leofankm/claude-seo-skill (MIT) | an optional step can save the SEO report as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-schema` | leofankm/claude-seo-skill (MIT) | an optional step can save the schema report as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-sitemap` | leofankm/claude-seo-skill (MIT) | an optional step can save the validation report as a note and its issues as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-technical` | leofankm/claude-seo-skill (MIT) | an optional step can save the technical SEO audit as a note and its main issues as a task in your AgentTask workspace after you agree. |
| `leofankm-seo-visual` | leofankm/claude-seo-skill (MIT) | the screenshot script it needs is included; it opens the page you name and needs Python with Playwright installed. |
| `leoyeai-benefits-navigator` | LeoYeAI/openclaw-master-skills (MIT) | old 2024 limits marked old, one wrong figure fixed; check current limits on the official page; an optional step tracks applications if you agree. |
| `lyndonkl-research-claim-map` | lyndonkl/claude (MIT) | an optional step can save the claim map as a note in your AgentTask workspace after you agree. |
| `marketing-brand-review` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the brand review as a note and its findings as a task in your AgentTask workspace after you agree. |
| `marketing-campaign-plan` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the campaign brief as a note and its must-have content pieces as a task in your AgentTask workspace after you agree. |
| `marketing-competitive-brief` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the competitive brief as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `marketing-email-sequence` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the email sequence as a note in your AgentTask workspace after you agree. |
| `marketing-performance-report` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the performance report as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `marketing-seo-audit` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the SEO audit as a note and its action plan items as a task in your AgentTask workspace after you agree. |
| `math-proof-siege` | anthropics/claude-plugins-official, plug | the missing judge and worker instructions were added; a run takes hours, uses many sub-agents and runs Python checks on your computer. |
| `medsci-academic-aio` | Aperivue/medsci-skills (MIT) | an optional step can save the checklist as a note and its ranked edits as a task in your AgentTask workspace after you agree. |
| `medsci-author-strategy` | Aperivue/medsci-skills (MIT) | an optional step can save the strategy report as a note in your AgentTask workspace after you agree. |
| `medsci-check-reporting` | Aperivue/medsci-skills (MIT; checklists CC BY or CC0) | 29 checklists without a clear open licence are left out; 20 remain, such as CONSORT and PRISMA. For others, supply the official file. |
| `medsci-contribute` | MIT | the need for the author's installer record removed; it sends your files to a public GitHub project only after you confirm. |
| `medsci-cross-national` | Aperivue/medsci-skills (MIT) | an optional step can save the comparison report as a note in your AgentTask workspace after you agree. |
| `medsci-define-variables` | MIT | skill links removed, scripts bundled; search words, references go to PubMed and CrossRef; optional step saves the table to AgentTask if you agree. |
| `medsci-design-ai-benchmarking` | Aperivue/medsci-skills (MIT) | an optional step can save the benchmark design review as a note in your AgentTask workspace after you agree. |
| `medsci-design-study` | Aperivue/medsci-skills (MIT) | an optional step can save the study design review as a note and its minimal fixes as a task in your AgentTask workspace after you agree. |
| `medsci-find-cohort-gap` | MIT | companion skill link removed, its PubMed search bundled (search words go to PubMed, not your data); an optional step saves proposals to AgentTask. |
| `medsci-find-journal` | Aperivue/medsci-skills (MIT) | an optional step can save the journal recommendation as a note in your AgentTask workspace after you agree. |
| `medsci-grant-builder` | Aperivue/medsci-skills (MIT) | an optional step can save the grant proposal text as a note in your AgentTask workspace after you agree. |
| `medsci-imaging-data` | Aperivue/medsci-skills (MIT) | an optional step can save the dataset audit as a note and its open findings as a task in your AgentTask workspace after you agree. |
| `medsci-intake-project` | Aperivue/medsci-skills (MIT) | an optional step can save the intake summary as a note and its next actions as a task in your AgentTask workspace after you agree. |
| `medsci-ma-scout` | MIT | Consensus, Scholar Gateway and bioRxiv connector calls removed, PubMed and web search used; an optional step saves topics to AgentTask. |
| `medsci-manage-project` | Aperivue/medsci-skills (MIT) | an optional step can create a task for a checklist or timeline with its steps as subtasks in your AgentTask workspace after you agree. |
| `medsci-meta-analysis` | Aperivue/medsci-skills (MIT) | eight checklists without a clear open licence are left out, so you supply the official ones; four scripts it needs are now included. |
| `medsci-mllm-eval` | Aperivue/medsci-skills (MIT) | an optional step can save the evaluation plan as a note and its open gaps as a task in your AgentTask workspace after you agree. |
| `medsci-model-assessment` | Aperivue/medsci-skills (MIT) | an optional step can save the model assessment as a note and its open findings as a task in your AgentTask workspace after you agree. |
| `medsci-model-card` | Aperivue/medsci-skills (MIT) | an optional step can save the Model Card and Datasheet as a note in your AgentTask workspace after you agree. |
| `medsci-model-selection` | Aperivue/medsci-skills (MIT) | an optional step can save the model decision record as a note in your AgentTask workspace after you agree. |
| `medsci-orchestrate` | MIT | the need for companion skills removed; it plans research steps; full chains still need the author's other skills. |
| `medsci-peer-review` | Aperivue/medsci-skills (MIT) | an optional step can save the final review as a note in your AgentTask workspace after you agree. |
| `medsci-replicate-study` | Aperivue/medsci-skills (MIT) | an optional step can save the replication report as a note in your AgentTask workspace after you agree. |
| `medsci-review-paper` | MIT | required companion skills removed, checks bundled; references go to PubMed, CrossRef, OpenAlex; optional step saves gaps to AgentTask if you agree. |
| `medsci-revise` | Aperivue/medsci-skills (MIT) | an optional step can track the comment list as a task, with its reviewer comments as subtasks, in your AgentTask workspace after you agree. |
| `medsci-self-review` | Aperivue/medsci-skills (MIT) | an optional step can save the self-review report as a note and its major comments as a task in your AgentTask workspace after you agree. |
| `medsci-sync-submission` | MIT | companion links cut, checks bundled; online reference check sends citations to public indexes; optional step saves audit to AgentTask if you agree. |
| `medsci-verify-refs` | Aperivue/medsci-skills (MIT) | an optional step can save the reference audit as a note and its references to fix as a task in your AgentTask workspace after you agree. |
| `medsci-write-paper` | Aperivue/medsci-skills (MIT) | an optional step can track the manuscript phases as a task and update it as you go in your AgentTask workspace after you agree. |
| `medsci-write-protocol` | Aperivue/medsci-skills (MIT) | an optional step can save the protocol draft as a note in your AgentTask workspace after you agree. |
| `metawhisp-audit` | MIT | removed calls to a bestaeo command, added missing audit scripts; an optional step saves the report to AgentTask if you agree. |
| `metawhisp-compare` | MIT | removed a missing compare script, the assistant compares the audits itself; an optional step saves the result to AgentTask if you agree. |
| `metawhisp-fix-content` | MIT | removed a rewrite script that does not exist; the assistant edits the text itself and shows it first. |
| `metawhisp-fix-llmstxt` | MIT | removed a generator script that does not exist; the assistant writes llms.txt itself after a preview. |
| `metawhisp-fix-robotstxt` | MIT | removed a patch script that does not exist; the assistant edits robots.txt after showing the diff. |
| `metawhisp-fix-schema` | MIT | the command for a script the author never shipped was removed; the assistant writes the markup and shows it to you first. |
| `metawhisp-metawhisp` | metawhisp/best-aeo-skill (MIT) | an optional step can save the GEO audit report as a note and its main findings as a task in your AgentTask workspace after you agree. |
| `metawhisp-monitor` | MIT | remote storage and webhook, Slack and email alerts were removed, audit scripts were added, and history stays in a local file. |
| `morellid-ai-act-skill` | morellid/ai-act-skill (MIT) | an optional step can save the analysis as a note and its remediation steps as a task in your AgentTask workspace after you agree. |
| `mronkko-fact-check` | MIT | removed plugin setup and API keys; citations are checked in Zotero or your PDFs; an optional step saves the report to AgentTask if you agree. |
| `mronkko-grounded-citations` | MIT | removed the search-database servers and plugin scripts; sources come from Zotero, your files or the web. |
| `mronkko-retrieving-pdfs` | MIT | removed the language-model screening scripts and added the missing PDF scripts; paid downloads need your yes. |
| `mronkko-systematic-review` | MIT | removed outside AI screening and database API keys; the assistant screens your exports; an optional step saves counts to AgentTask if you agree. |
| `mronkko-zotero-operations` | MIT | removed the language-model screening scripts and added the missing Zotero scripts; all other keys are optional. |
| `mukul975-building-identity-governance-lifecycle-process` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the report as a note in your AgentTask workspace after you agree. |
| `mukul975-building-incident-response-playbook` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the incident response playbook as a note in your AgentTask workspace after you agree. |
| `mukul975-conducting-cloud-incident-response` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the cloud incident report as a note in your AgentTask workspace after you agree. |
| `mukul975-conducting-phishing-incident-response` | Apache-2.0 | removed VirusTotal and urlscan.io lookups; mailbox and account changes left to the administrator; an optional step saves the report if you agree. |
| `mukul975-conducting-post-incident-lessons-learned` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the post-incident review as a note and its action items as a task in your AgentTask workspace after you agree. |
| `mukul975-detecting-email-account-compromise` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the report as a note and its containment actions as a task in your AgentTask workspace after you agree. |
| `mukul975-implementing-azure-ad-privileged-identity-management` | Apache-2.0 | removed the secret from the command line; every role change now waits for the administrator; an optional step adds them as tasks if you agree. |
| `mukul975-performing-access-review-and-certification` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the report as a note and its open revocations as a task in your AgentTask workspace after you agree. |
| `mukul975-performing-active-directory-compromise-investigation` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can create a task for the remediation plan with its steps as subtasks in your AgentTask workspace after you agree. |
| `mukul975-performing-service-account-audit` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the report as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `mukul975-triaging-security-incident` | mukul975/Anthropic-Cybersecurity-Skills (Apache-2.0) | an optional step can save the report as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `nitinjain999-argocd` | Apache-2.0 | removed plugin-only paths and added the missing reference files from the same repository. |
| `nitinjain999-aws` | nitinjain999/platform-skills (Apache-2.0) | an optional step can save the review as a note and its issues to fix as a task in your AgentTask workspace after you agree. |
| `nitinjain999-azure` | Apache-2.0 | removed plugin-only paths, added missing reference files from the same repository; an optional step saves the review to AgentTask if you agree. |
| `nitinjain999-backup-dr` | Apache-2.0 | removed plugin-only paths and added the missing reference files from the same repository. |
| `nitinjain999-cert-manager` | Apache-2.0 | author's full plugin not needed, missing reference files added from the same repository; an optional step saves findings as tasks if you agree. |
| `nitinjain999-cluster-upgrade` | Apache-2.0 | the author's full plugin is not needed, missing reference files were added; an optional step saves the plan to AgentTask if you agree. |
| `nitinjain999-dockerfile` | Apache-2.0 | author's full plugin not needed, missing reference files added from the same repository; an optional step saves findings as tasks if you agree. |
| `nitinjain999-finops` | Apache-2.0 | the Infracost service and its key were removed, so cost estimates now use the Terraform plan and public prices. |
| `nitinjain999-fluxcd` | nitinjain999/platform-skills (Apache-2.0) | an optional step can save the audit report as a note and its findings as a task in your AgentTask workspace after you agree. |
| `nitinjain999-gcp` | Apache-2.0 | the author's full plugin is no longer needed, and missing reference files were added from the same repository. |
| `nitinjain999-github-actions` | Apache-2.0 | full plugin not needed; missing reference and example files added from the same repo; an optional step saves findings to AgentTask if you agree. |
| `nitinjain999-helmchart` | nitinjain999/platform-skills (Apache-2.0) | an optional step can create a task for the chart review with its findings as subtasks in your AgentTask workspace after you agree. |
| `nitinjain999-incident-response` | nitinjain999/platform-skills (Apache-2.0) | an optional step can save the postmortem as a note and its action items as a task in your AgentTask workspace after you agree. |
| `nitinjain999-kingfisher` | Apache-2.0 | reference file added; Kingfisher scans your files; its live check contacts the service that issued a key; optional AgentTask tasks if you agree. |
| `nitinjain999-kubernetes` | Apache-2.0 | missing reference and example files added; it can change a live cluster, so check each command. |
| `nitinjain999-kyverno` | nitinjain999/platform-skills (Apache-2.0) | an optional step can save the violation summary as a note and its policies to fix as a task in your AgentTask workspace after you agree. |
| `nitinjain999-linux` | Apache-2.0 | missing reference file added; it can change network settings on a real server, so check each command. |
| `nitinjain999-secrets` | Apache-2.0 | missing reference file added; it works with real passwords and keys, so check each command. |
| `nitinjain999-terraform` | nitinjain999/platform-skills (Apache-2.0) | an optional step can create a task for the Terraform review with its recommended actions as subtasks in your AgentTask workspace after you agree. |
| `nitinjain999-trivy` | Apache-2.0 | missing reference and example files added; it uses the free Trivy scanner on your computer. |
| `oaustegard-creating-video` | MIT | video generation through Google Gemini and Cloudflare was removed, so you supply the clips and it plans, reviews and joins them. |
| `oaustegard-drawing-video` | MIT | Google Gemini and Cloudflare were removed, so comic panels are made on your computer from your video's own frames. |
| `onewaveai-hiring-scorecard` | onewave-ai/claude-skills (MIT) | an optional step can save the blank hiring scorecard as a note in your AgentTask workspace after you agree. |
| `openaccountant-contractor-tracking` | openaccountant/skills (MIT) | removed the Wilson app; it reads your own bank export, and its 1099 limit may be out of date, so check it before filing. |
| `openaccountant-debt-payoff` | openaccountant/skills (MIT) | Wilson app removed; uses your own bank export or typed figures; not financial advice; an optional step saves the plan to AgentTask if you agree. |
| `openaccountant-depreciation-schedule` | openaccountant/skills (MIT) | removed the Wilson app; you supply the asset list, and its limits and bonus rates may be out of date, so check before filing. |
| `openaccountant-home-office-deduction` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or typed figures, so check results with a tax adviser before filing. |
| `openaccountant-insurance-audit` | openaccountant/skills (MIT) | Wilson app removed; uses your bank export or a list of premiums; not financial advice; an optional step saves the audit to AgentTask if you agree. |
| `openaccountant-month-end-close` | openaccountant/skills (MIT) | Wilson app removed; uses your bank export and statement; you enter categories in your books; optional summary note in AgentTask if you agree. |
| `openaccountant-quarterly-taxes` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or typed figures, so check results with a tax adviser before filing. |
| `openaccountant-sales-tax-nexus` | openaccountant/skills (MIT) | Wilson app removed; uses your sales export; state limits may have changed, so check before you act; optional report note in AgentTask if you agree. |
| `openaccountant-state-tax-estimator` | openaccountant/skills (MIT) | removed the Wilson app; you supply the income figures, and state rates may be out of date, so check them before filing. |
| `openaccountant-tax-penalty-calc` | openaccountant/skills (MIT) | removed the Wilson app; you supply payment dates and amounts, and the penalty rate changes, so look up the current one. |
| `openaccountant-tax-prep` | openaccountant/skills (MIT) | removed the Wilson app; it sorts your own bank export for US Schedule C, so check results with a tax adviser before filing. |
| `openaccountant-zero-based-budget` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or typed figures, and it is not financial advice. |
| `openai-imagegen` | Apache-2.0 | the OpenAI API script and key were removed, so it uses your assistant's own image tool or gives you a finished prompt. |
| `openai-security-best-practices` | openai/skills (Apache-2.0) | an optional step can save the security report as a note and its findings as a task in your AgentTask workspace after you agree. |
| `openai-security-ownership-map` | openai/skills (Apache-2.0) | an optional step can save the ownership risk findings as a note in your AgentTask workspace after you agree. |
| `openai-security-threat-model` | openai/skills (Apache-2.0) | an optional step can save the threat model report as a note and its main mitigations as a task in your AgentTask workspace after you agree. |
| `operations-capacity-plan` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the capacity plan as a note in your AgentTask workspace after you agree. |
| `operations-change-request` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the change request as a note in your AgentTask workspace after you agree. |
| `operations-compliance-tracking` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the compliance document as a note and its open items as a task in your AgentTask workspace after you agree. |
| `operations-process-doc` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the process document as a note in your AgentTask workspace after you agree. |
| `operations-process-optimization` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the process improvement plan as a note and its planned steps as a task in your AgentTask workspace after you agree. |
| `operations-risk-assessment` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the risk register as a note and its main mitigations as a task in your AgentTask workspace after you agree. |
| `operations-runbook` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the runbook as a note in your AgentTask workspace after you agree. |
| `operations-status-report` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the status report as a note in your AgentTask workspace after you agree. |
| `operations-vendor-review` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the vendor review as a note in your AgentTask workspace after you agree. |
| `orchestraresea-0-autoresearch-skill` | Orchestra-Research/AI-Research-SKILLs (MIT) | never-stop loop removed; it agrees limits with you and asks before spending money or installing; an optional step saves the findings to AgentTask. |
| `owllistener-a-b-test-design` | Owl-Listener/designer-skills (MIT) | an optional step can save the A/B test design as a note in your AgentTask workspace after you agree. |
| `owllistener-accessibility-audit` | Owl-Listener/designer-skills (MIT) | an optional step can save the accessibility audit findings as a note and its major issues as a task in your AgentTask workspace after you agree. |
| `owllistener-affinity-diagram` | Owl-Listener/designer-skills (MIT) | an optional step can save the affinity diagram as a note in your AgentTask workspace after you agree. |
| `owllistener-component-spec` | Owl-Listener/designer-skills (MIT) | an optional step can save the component spec as a note in your AgentTask workspace after you agree. |
| `owllistener-design-brief` | Owl-Listener/designer-skills (MIT) | an optional step can save the design brief as a note in your AgentTask workspace after you agree. |
| `owllistener-design-critique` | Owl-Listener/designer-skills (MIT) | an optional step can save the critique summary as a note and its action items as a task in your AgentTask workspace after you agree. |
| `owllistener-design-debt-audit` | Owl-Listener/designer-skills (MIT) | an optional step can save the design debt audit as a note and its high-priority debt items as a task in your AgentTask workspace after you agree. |
| `owllistener-design-qa-checklist` | Owl-Listener/designer-skills (MIT) | an optional step can save the QA checklist as a note and its checklist categories as a task in your AgentTask workspace after you agree. |
| `owllistener-design-rationale` | Owl-Listener/designer-skills (MIT) | an optional step can save the design rationale as a note in your AgentTask workspace after you agree. |
| `owllistener-design-system-governance` | Owl-Listener/designer-skills (MIT) | an optional step can save the governance model as a note in your AgentTask workspace after you agree. |
| `owllistener-empathy-map` | Owl-Listener/designer-skills (MIT) | an optional step can save the empathy map as a note in your AgentTask workspace after you agree. |
| `owllistener-handoff-spec` | Owl-Listener/designer-skills (MIT) | an optional step can save the written handoff spec as a note in your AgentTask workspace after you agree. |
| `owllistener-heuristic-evaluation` | Owl-Listener/designer-skills (MIT) | an optional step can save the heuristic evaluation as a note and its major problems as a task in your AgentTask workspace after you agree. |
| `owllistener-information-architecture` | Owl-Listener/designer-skills (MIT) | an optional step can save the information architecture as a note in your AgentTask workspace after you agree. |
| `owllistener-interview-script` | Owl-Listener/designer-skills (MIT) | an optional step can save the interview script as a note in your AgentTask workspace after you agree. |
| `owllistener-jobs-to-be-done` | Owl-Listener/designer-skills (MIT) | an optional step can save the jobs-to-be-done map as a note in your AgentTask workspace after you agree. |
| `owllistener-journey-map` | Owl-Listener/designer-skills (MIT) | an optional step can save the journey map as a note in your AgentTask workspace after you agree. |
| `owllistener-micro-interaction-spec` | Owl-Listener/designer-skills (MIT) | an optional step can save the micro-interaction spec as a note in your AgentTask workspace after you agree. |
| `owllistener-service-blueprint` | Owl-Listener/designer-skills (MIT) | an optional step can save the service blueprint as a note in your AgentTask workspace after you agree. |
| `owllistener-summarize-interview` | Owl-Listener/designer-skills (MIT) | an optional step can save the interview summary as a note and its action items as a task in your AgentTask workspace after you agree. |
| `owllistener-survey-design` | Owl-Listener/designer-skills (MIT) | an optional step can save the survey design as a note in your AgentTask workspace after you agree. |
| `owllistener-usability-test-plan` | Owl-Listener/designer-skills (MIT) | an optional step can save the usability test plan as a note in your AgentTask workspace after you agree. |
| `owllistener-user-persona` | Owl-Listener/designer-skills (MIT) | an optional step can save the user personas as a note in your AgentTask workspace after you agree. |
| `owllistener-wireframe-spec` | Owl-Listener/designer-skills (MIT) | an optional step can save the wireframe spec as a note in your AgentTask workspace after you agree. |
| `pdf-viewer-view-pdf` | Apache-2.0 | added the missing PDF server setup; it needs Node.js and installs an npm package after you agree. |
| `pedrohcgs-humanize` | pedrohcgs/claude-code-my-workflow (MIT) | an optional step can create a task for the AI-voice audit with its paragraphs to revise as subtasks in your AgentTask workspace after you agree. |
| `pedrohcgs-proofread` | pedrohcgs/claude-code-my-workflow (MIT) | an optional step can create a task for the proofreading report with its critical issues as subtasks in your AgentTask workspace after you agree. |
| `pedrohcgs-respond-to-referees` | pedrohcgs/claude-code-my-workflow (MIT) | an optional step can save the response to referees as a note and its open concerns as a task in your AgentTask workspace after you agree. |
| `pedrohcgs-review-paper` | MIT | missing referee and checker files added, GitHub issues offer removed; an optional step saves the review to AgentTask if you agree. |
| `pedrohcgs-validate-bib` | pedrohcgs/claude-code-my-workflow (MIT) | an optional step can create a task for the bibliography audit with its issues as subtasks in your AgentTask workspace after you agree. |
| `plugin87-a11y-audit` | plugin87/ux-ui-agent-skills (MIT) | an optional step can save the accessibility audit as a note and its P0 and P1 findings as a task in your AgentTask workspace after you agree. |
| `plugin87-design-component` | plugin87/ux-ui-agent-skills (MIT) | an optional step can save the component spec as a note in your AgentTask workspace after you agree. |
| `plugin87-design-review` | plugin87/ux-ui-agent-skills (MIT) | an optional step can save the design review as a note and its Critical and Major findings as a task in your AgentTask workspace after you agree. |
| `plugin87-figma-integration` | MIT | the npm install step was removed and the needed design files were added; it still needs your Figma account. |
| `plugin87-prototype` | plugin87/ux-ui-agent-skills (MIT) | an optional step can save the validation plan as a note in your AgentTask workspace after you agree. |
| `product-management-metrics-review` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the metrics review as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `product-management-product-brainstorming` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the brainstorm summary as a note in your AgentTask workspace after you agree. |
| `product-management-roadmap-update` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the updated roadmap as a note in your AgentTask workspace after you agree. |
| `product-management-sprint-planning` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the sprint plan as a note and its backlog items as a task in your AgentTask workspace after you agree. |
| `product-management-stakeholder-update` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the stakeholder update as a note in your AgentTask workspace after you agree. |
| `product-management-synthesize-research` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the research synthesis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `product-management-write-spec` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the PRD as a note in your AgentTask workspace after you agree. |
| `productonpurpo-define-hypothesis` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the hypothesis document as a note in your AgentTask workspace after you agree. |
| `productonpurpo-define-jtbd-canvas` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the Jobs to be Done canvas as a note in your AgentTask workspace after you agree. |
| `productonpurpo-define-opportunity-tree` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the opportunity solution tree as a note in your AgentTask workspace after you agree. |
| `productonpurpo-define-prioritization-framework` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the prioritization analysis as a note in your AgentTask workspace after you agree. |
| `productonpurpo-define-problem-statement` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the problem statement as a note in your AgentTask workspace after you agree. |
| `productonpurpo-deliver-acceptance-criteria` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the acceptance criteria as a note in your AgentTask workspace after you agree. |
| `productonpurpo-deliver-edge-cases` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the edge-case catalog as a note in your AgentTask workspace after you agree. |
| `productonpurpo-deliver-launch-checklist` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the launch checklist as a note and its blocker items as a task in your AgentTask workspace after you agree. |
| `productonpurpo-deliver-prd` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the PRD as a note in your AgentTask workspace after you agree. |
| `productonpurpo-deliver-release-notes` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the release notes as a note in your AgentTask workspace after you agree. |
| `productonpurpo-deliver-user-stories` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the user story document as a note and its stories as a task in your AgentTask workspace after you agree. |
| `productonpurpo-develop-adr` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the architecture decision record as a note in your AgentTask workspace after you agree. |
| `productonpurpo-develop-solution-brief` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the solution brief as a note in your AgentTask workspace after you agree. |
| `productonpurpo-discover-competitive-analysis` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the competitive analysis as a note in your AgentTask workspace after you agree. |
| `productonpurpo-discover-interview-synthesis` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the interview synthesis as a note in your AgentTask workspace after you agree. |
| `productonpurpo-discover-journey-map` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the customer journey map as a note in your AgentTask workspace after you agree. |
| `productonpurpo-discover-market-sizing` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the market sizing analysis as a note in your AgentTask workspace after you agree. |
| `productonpurpo-foundation-lean-canvas` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the lean canvas as a note in your AgentTask workspace after you agree. |
| `productonpurpo-foundation-meeting-agenda` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the agenda as a note in your AgentTask workspace after you agree. |
| `productonpurpo-foundation-meeting-recap` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the meeting recap as a note and its actions as a task in your AgentTask workspace after you agree. |
| `productonpurpo-foundation-okr-writer` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the OKR set as a note in your AgentTask workspace after you agree. |
| `productonpurpo-foundation-persona` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the persona as a note in your AgentTask workspace after you agree. |
| `productonpurpo-foundation-prioritized-action-plan` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the action plan as a note and its ranked efforts as a task in your AgentTask workspace after you agree. |
| `productonpurpo-foundation-stakeholder-update` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the update as a note in your AgentTask workspace after you agree. |
| `productonpurpo-iterate-pivot-decision` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the pivot decision as a note and its immediate actions as a task in your AgentTask workspace after you agree. |
| `productonpurpo-iterate-retrospective` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the retrospective as a note and its action items as a task in your AgentTask workspace after you agree. |
| `productonpurpo-measure-dashboard-requirements` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the dashboard requirements as a note in your AgentTask workspace after you agree. |
| `productonpurpo-measure-experiment-design` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the experiment design as a note in your AgentTask workspace after you agree. |
| `productonpurpo-measure-experiment-results` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the experiment results as a note and its next steps as a task in your AgentTask workspace after you agree. |
| `productonpurpo-measure-instrumentation-spec` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the instrumentation spec as a note in your AgentTask workspace after you agree. |
| `productonpurpo-measure-okr-grader` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the OKR cycle review as a note in your AgentTask workspace after you agree. |
| `productonpurpo-measure-survey-analysis` | product-on-purpose/pm-skills (Apache-2.0) | an optional step can save the survey analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `pyuan07-trading-agents` | pyuan07/trading-skills (Apache-2.0) | an optional step can save the report as a note in your AgentTask workspace after you agree. |
| `rampstack-ads-creative-development` | rampstackco/claude-skills (MIT) | an optional step can save the production plan as a note and its testing stages as a task in your AgentTask workspace after you agree. |
| `rampstack-ai-content-collaboration` | rampstackco/claude-skills (MIT) | an optional step can save the workflow document or audit as a note in your AgentTask workspace after you agree. |
| `rampstack-analytics-strategy` | rampstackco/claude-skills (MIT) | an optional step can save the tracking plan as a note in your AgentTask workspace after you agree. |
| `rampstack-art-direction` | rampstackco/claude-skills (MIT) | an optional step can save the creative brief as a note in your AgentTask workspace after you agree. |
| `rampstack-brand-discovery` | rampstackco/claude-skills (MIT) | an optional step can save the discovery report as a note in your AgentTask workspace after you agree. |
| `rampstack-brand-ideation` | rampstackco/claude-skills (MIT) | an optional step can save the brand brief as a note in your AgentTask workspace after you agree. |
| `rampstack-brand-identity` | rampstackco/claude-skills (MIT) | an optional step can save the identity specs as a note in your AgentTask workspace after you agree. |
| `rampstack-brand-style-guide` | rampstackco/claude-skills (MIT) | an optional step can save the written style guide as a note in your AgentTask workspace after you agree. |
| `rampstack-brand-voice` | rampstackco/claude-skills (MIT) | an optional step can save the brand voice document as a note in your AgentTask workspace after you agree. |
| `rampstack-calculator-design` | rampstackco/claude-skills (MIT) | an optional step can save the calculator design as a note in your AgentTask workspace after you agree. |
| `rampstack-comparison-tool-design` | rampstackco/claude-skills (MIT) | an optional step can save the tool design as a note in your AgentTask workspace after you agree. |
| `rampstack-competitor-experience-audit` | rampstackco/claude-skills (MIT) | an optional step can save the experience audit as a note in your AgentTask workspace after you agree. |
| `rampstack-content-brief-authoring` | rampstackco/claude-skills (MIT) | an optional step can save the content brief as a note in your AgentTask workspace after you agree. |
| `rampstack-content-distribution` | rampstackco/claude-skills (MIT) | an optional step can save the distribution plan as a note in your AgentTask workspace after you agree. |
| `rampstack-content-refresh-system` | rampstackco/claude-skills (MIT) | an optional step can save the refresh plan as a note and its queued pieces as a task in your AgentTask workspace after you agree. |
| `rampstack-content-repurposing` | rampstackco/claude-skills (MIT) | an optional step can save the repurposing plan as a note and its derivatives as a task in your AgentTask workspace after you agree. |
| `rampstack-content-strategy` | rampstackco/claude-skills (MIT) | an optional step can save the content strategy as a note in your AgentTask workspace after you agree. |
| `rampstack-creative-brief` | rampstackco/claude-skills (MIT) | an optional step can save the creative brief as a note in your AgentTask workspace after you agree. |
| `rampstack-creative-brief-selector` | rampstackco/claude-skills (MIT) | an optional step can save the creative brief as a note in your AgentTask workspace after you agree. |
| `rampstack-creative-direction` | rampstackco/claude-skills (MIT) | an optional step can save the aesthetic brief as a note in your AgentTask workspace after you agree. |
| `rampstack-cro-optimization` | rampstackco/claude-skills (MIT) | an optional step can save the test plan as a note in your AgentTask workspace after you agree. |
| `rampstack-editorial-qa` | rampstackco/claude-skills (MIT) | an optional step can save the QA report as a note and its problems to fix as a task in your AgentTask workspace after you agree. |
| `rampstack-email-deliverability` | rampstackco/claude-skills (MIT) | an optional step can save the deliverability audit as a note and its roadmap steps as a task in your AgentTask workspace after you agree. |
| `rampstack-feature-launch-playbook` | rampstackco/claude-skills (MIT) | an optional step can save the launch plan as a note and its launch steps as a task in your AgentTask workspace after you agree. |
| `rampstack-form-strategy` | rampstackco/claude-skills (MIT) | an optional step can save the form audit as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `rampstack-funnel-flow-architecture` | rampstackco/claude-skills (MIT) | an optional step can save the funnel architecture as a note in your AgentTask workspace after you agree. |
| `rampstack-journey-mapping` | rampstackco/claude-skills (MIT) | an optional step can save the written journey map as a note in your AgentTask workspace after you agree. |
| `rampstack-launch-runbook` | rampstackco/claude-skills (MIT) | an optional step can save the launch runbook as a note and its pre-launch checkpoints as a task in your AgentTask workspace after you agree. |
| `rampstack-lead-magnet-design` | rampstackco/claude-skills (MIT) | an optional step can save the lead magnet design as a note in your AgentTask workspace after you agree. |
| `rampstack-logo-design` | rampstackco/claude-skills (MIT) | an optional step can save the logo variant spec as a note in your AgentTask workspace after you agree. |
| `rampstack-paid-media-strategy` | rampstackco/claude-skills (MIT) | an optional step can save the paid media plan or audit as a note in your AgentTask workspace after you agree. |
| `rampstack-pillar-content-architecture` | rampstackco/claude-skills (MIT) | an optional step can save the hub architecture or audit as a note and its planned pages as a task in your AgentTask workspace after you agree. |
| `rampstack-programmatic-seo` | rampstackco/claude-skills (MIT) | an optional step can save the programmatic SEO design, audit or fit decision as a note in your AgentTask workspace after you agree. |
| `rampstack-quiz-and-assessment-design` | rampstackco/claude-skills (MIT) | an optional step can save the quiz design or audit as a note in your AgentTask workspace after you agree. |
| `rampstack-seo-aeo-geo` | rampstackco/claude-skills (MIT) | an optional step can save the AI search plan as a note and its roadmap steps as a task in your AgentTask workspace after you agree. |
| `rampstack-seo-audit-orchestration` | MIT | required Ahrefs connection removed; upload your own SEO tool, Search Console and analytics exports; an optional step saves the report to AgentTask. |
| `rampstack-seo-backlink-audit` | MIT | required Ahrefs connection removed; upload a backlink export from your tool or Search Console; an optional step saves the audit to AgentTask. |
| `rampstack-seo-competitor` | rampstackco/claude-skills (MIT) | an optional step can save the competitor report as a note and its gap-closing roadmap items as a task in your AgentTask workspace after you agree. |
| `rampstack-seo-content-audit` | MIT | it no longer redirects or deletes live pages; you get a redirect map and delete list to approve and apply; an optional step saves to AgentTask. |
| `rampstack-seo-content-gap-audit` | MIT | required Ahrefs connection removed; upload your content, Search Console and competitor exports; an optional step saves the audit to AgentTask. |
| `rampstack-seo-keyword` | rampstackco/claude-skills (MIT) | an optional step can save the keyword research summary as a note and its top clusters as a task in your AgentTask workspace after you agree. |
| `rampstack-seo-keyword-gap-audit` | MIT | required Ahrefs connection removed; upload keyword exports for your site and your competitors; an optional step saves the audit to AgentTask. |
| `rampstack-seo-offpage` | MIT | required paid backlink tool removed; upload a backlink export or Search Console links report; an optional step saves the plan to AgentTask. |
| `rampstack-seo-onpage` | rampstackco/claude-skills (MIT) | an optional step can save the on-page audit as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `rampstack-seo-rank-tracking` | MIT | Ahrefs connection and automatic tracker setup removed; it plans from exports you upload; an optional step saves it to AgentTask if you agree. |
| `rampstack-seo-site-health-audit` | rampstackco/claude-skills (MIT) | an optional step can save the site health report as a note and its P0 and P1 fixes as a task in your AgentTask workspace after you agree. |
| `rampstack-seo-technical` | rampstackco/claude-skills (MIT) | an optional step can save the technical SEO audit as a note and its main issues as a task in your AgentTask workspace after you agree. |
| `rampstack-seo-traffic-diagnosis` | MIT | required Ahrefs connection removed; upload Search Console and analytics exports; an optional step saves the diagnosis and its fixes to AgentTask. |
| `rbraga01-5why-root-cause` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the 5-Why analysis as a note in your AgentTask workspace after you agree. |
| `rbraga01-8d-problem-solving` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the 8D report as a note and its corrective actions as a task in your AgentTask workspace after you agree. |
| `rbraga01-8d-report-writing` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the 8D customer report as a note in your AgentTask workspace after you agree. |
| `rbraga01-action-priority-ap` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the AP review as a note and its corrective actions as a task in your AgentTask workspace after you agree. |
| `rbraga01-apqp` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the APQP plan as a note and its open phase deliverables as a task in your AgentTask workspace after you agree. |
| `rbraga01-car-corrective-action` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the corrective action report as a note and its corrective actions as a task in your AgentTask workspace after you agree. |
| `rbraga01-control-plan` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the Control Plan as a note in your AgentTask workspace after you agree. |
| `rbraga01-dfmea-design` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the DFMEA as a note and its open high-priority actions as a task in your AgentTask workspace after you agree. |
| `rbraga01-dmaic` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the DMAIC project documentation as a note in your AgentTask workspace after you agree. |
| `rbraga01-dvp-test-plan` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the design verification plan as a note and its open tests as a task in your AgentTask workspace after you agree. |
| `rbraga01-fishbone-analysis` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the fishbone analysis as a note and its causes to take to 5-Why as a task in your AgentTask workspace after you agree. |
| `rbraga01-iatf-16949-audit` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the IATF 16949 audit results as a note in your AgentTask workspace after you agree. |
| `rbraga01-is-is-not-scoping` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the Is/Is-Not analysis as a note in your AgentTask workspace after you agree. |
| `rbraga01-iso-9001-internal-audit` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the internal audit report as a note and its non-conformances as a task in your AgentTask workspace after you agree. |
| `rbraga01-msa-gauge-rr` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the MSA report as a note in your AgentTask workspace after you agree. |
| `rbraga01-ncr-writing` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the non-conformance report as a note in your AgentTask workspace after you agree. |
| `rbraga01-pdca-improvement` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the PDCA cycle documentation as a note in your AgentTask workspace after you agree. |
| `rbraga01-pfmea-process` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the PFMEA as a note and its open high-priority actions as a task in your AgentTask workspace after you agree. |
| `rbraga01-ppap` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the PPAP package status as a note and its open PPAP elements as a task in your AgentTask workspace after you agree. |
| `rbraga01-quality-problem-zeroing` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the technical zeroing report as a note and its corrective actions as a task in your AgentTask workspace after you agree. |
| `rbraga01-spc-control-charts` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the SPC report as a note in your AgentTask workspace after you agree. |
| `rbraga01-supplier-scar` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the SCAR document as a note and its supplier deliverables as a task in your AgentTask workspace after you agree. |
| `rbraga01-vda-6-3-audit` | RBraga01/Quality-Engineering-Skills (MIT) | an optional step can save the audit report as a note and its findings to correct as a task in your AgentTask workspace after you agree. |
| `receiptorai-tax-prep` | Receiptor-AI/bookkeeping-skills (MIT) | an optional step can create a task for the tax package with its flagged items still open as subtasks in your AgentTask workspace after you agree. |
| `receipts-receipts` | anthropics/claude-plugins-official (Apache-2.0) | an optional step can save the usage report as a note in your AgentTask workspace after you agree. |
| `rezvani-capa-officer` | alirezarezvani/claude-skills (MIT) | an optional step can save the CAPA action plan as a note and its actions as a task in your AgentTask workspace after you agree. |
| `rezvani-clinical-research` | alirezarezvani/claude-skills (MIT) | an optional step can save the study gate packet as a note in your AgentTask workspace after you agree. |
| `rezvani-fda-consultant-specialist` | alirezarezvani/claude-skills (MIT) | an optional step can save the assessment as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `rezvani-fda-qsr-audit-prep` | alirezarezvani/claude-skills (MIT) | an optional step can save the audit prep report as a note and its top actions as a task in your AgentTask workspace after you agree. |
| `rezvani-mdr-745-specialist` | alirezarezvani/claude-skills (MIT) | an optional step can save the MDR gap analysis as a note and its gaps as a task in your AgentTask workspace after you agree. |
| `rezvani-medical-device-software` | alirezarezvani/claude-skills (MIT) | an optional step can save the findings as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `rezvani-qms-audit-expert` | alirezarezvani/claude-skills (MIT) | an optional step can save the audit report as a note and its main findings as a task in your AgentTask workspace after you agree. |
| `rezvani-quality-manager-qmr` | alirezarezvani/claude-skills (MIT) | an optional step can save the review record or plan as a note and its action items as a task in your AgentTask workspace after you agree. |
| `rezvani-quality-manager-qms-iso13485` | alirezarezvani/claude-skills (MIT) | an optional step can save the gap analysis or audit report as a note and its items as a task in your AgentTask workspace after you agree. |
| `rezvani-regulatory-affairs-head` | alirezarezvani/claude-skills (MIT) | an optional step can save the strategy or assessment as a note and its milestones or actions as a task in your AgentTask workspace after you agree. |
| `rezvani-risk-management-specialist` | alirezarezvani/claude-skills (MIT) | an optional step can save the risk summary as a note and its risks that still need control as a task in your AgentTask workspace after you agree. |
| `sales-account-context` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts optional; optional step saves the brief if you agree. |
| `sales-account-plan` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional; an optional step adds AgentTask tasks. |
| `sales-account-research` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts optional; optional step saves the brief if you agree. |
| `sales-account-tiering` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts optional; optional step saves the tiers if you agree. |
| `sales-call-prep` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the call brief as a note in your AgentTask workspace after you agree. |
| `sales-call-summary` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional; an optional step adds AgentTask tasks. |
| `sales-close-plan` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional; an optional step adds AgentTask tasks. |
| `sales-competitive-intelligence` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts optional; optional step saves it if you agree. |
| `sales-create-an-asset` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-crm-hygiene-check` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses a CRM export or your CRM; optional step saves fixes if you agree. |
| `sales-customer-health` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses uploads or your CRM; optional step saves the report if you agree. |
| `sales-customer-voice` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses pasted feedback or your accounts; optional step saves it if you agree. |
| `sales-daily-briefing` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; reads your calendar and mail if connected. |
| `sales-deal-advance-gap` | Apache-2.0 | removed the rule against extra checks; now asks before sending or changing anything; uses uploads or your CRM; optional step saves to AgentTask. |
| `sales-deal-review` | Apache-2.0 | removed the rule against extra checks; now asks before sending or changing anything; uses uploads or your CRM; optional step saves to AgentTask. |
| `sales-deal-signals` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses uploads or your CRM; optional step saves alerts if you agree. |
| `sales-deal-slip-scenario` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; figures are estimates, check them; optional step saves it if you agree. |
| `sales-draft-outreach` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; check each draft before it goes out. |
| `sales-end-of-day` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; reads calls and mail if connected; optional step saves to-dos if you agree. |
| `sales-expansion-whitespace` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses uploads or your CRM; optional step saves the plays if you agree. |
| `sales-forecast` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; forecasts are estimates, check them; optional step saves it if you agree. |
| `sales-handle-objection` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from pasted text or your own CRM. |
| `sales-inbox-sweep` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; reads your inbox and sent mail if connected. |
| `sales-lead-triage` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from a pasted lead or your own CRM. |
| `sales-log-activity` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; check it picked the right customer. |
| `sales-pipeline-review` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses uploads or your CRM; optional step saves the review if you agree. |
| `sales-renewal-radar` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses uploads or your CRM; optional AgentTask save if you agree. |
| `sales-rep-context` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; handles staff performance data; optional AgentTask save if you agree. |
| `sales-route-lead` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; can change lead owners once you accept. |
| `sales-schedule-meeting` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; bookings email every attendee. |
| `sales-setup` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works with nothing connected. |
| `sales-stakeholder-map` | Apache-2.0 | rule against extra checks removed; asks before any send or change; collects details of people at customers; optional AgentTask save if you agree. |
| `sales-team-pipeline` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; handles team sales data; optional AgentTask save if you agree. |
| `sales-update-opportunity` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; it changes live CRM records. |
| `sales-weekly-wrap` | Apache-2.0 | removed the rule against extra checks; asks before any send or change; uses uploads or your accounts; optional AgentTask save if you agree. |
| `sales-win-loss-review` | Apache-2.0 | removed the rule against extra checks; now asks before sending or changing anything; uses uploads or your CRM; optional step saves to AgentTask. |
| `seranking-ai-search-gaps-to-social-campaign` | MIT | SE Ranking and Planable removed; you supply the AI answers or export; posts are drafts; an optional step saves the plan to AgentTask if you agree. |
| `seranking-client-onboarding-proposal` | MIT | SE Ranking and Planable connections removed; you supply the search and social reports; an optional step saves the proposal text to AgentTask. |
| `seranking-local-gmb-visibility` | MIT | SE Ranking and Planable removed; you upload ranking data and publish the drafted posts; an optional step saves the plan to AgentTask if you agree. |
| `seranking-seo-ads` | MIT | SE Ranking removed; you upload paid-keyword data or paste ads; it cannot look up CPC or volume itself; an optional step saves to AgentTask. |
| `seranking-seo-agency-landing-page` | MIT | SE Ranking removed; numbers in the page copy come from you or a cited public source, not from live SEO data. |
| `seranking-seo-ai-search-share-of-voice` | MIT | SE Ranking removed; paste AI answers or an export; it cannot query AI engines or fetch share-of-voice data; an optional step saves to AgentTask. |
| `seranking-seo-ai-social-report` | MIT | SE Ranking and Planable removed; it uses your exports and cannot fetch metrics; an optional step saves the summary to AgentTask if you agree. |
| `seranking-seo-backlink-gap` | MIT | SE Ranking removed; you upload referring-domain exports for you and competitors; it cannot look up backlinks; an optional step saves to AgentTask. |
| `seranking-seo-backlinks-profile` | MIT | SE Ranking and Firecrawl removed; you upload one backlink export; it cannot look up links itself; an optional step saves the report to AgentTask. |
| `seranking-seo-competitor-gap-analysis` | MIT | SE Ranking removed; you upload keyword exports for you and competitors; it cannot look up rankings itself; an optional step saves to AgentTask. |
| `seranking-seo-competitor-pages` | MIT | SE Ranking and Firecrawl removed; it uses web search, public pages and any keyword export you upload. |
| `seranking-seo-content-audit` | MIT | SE Ranking, Firecrawl and Google script steps removed; AI Overview checks use what you paste; an optional step saves the verdict to AgentTask. |
| `seranking-seo-content-brief` | MIT | SE Ranking and Firecrawl removed; volume, difficulty and keyword gaps come from exports you upload; an optional step saves the brief to AgentTask. |
| `seranking-seo-drift` | MIT | SE Ranking, Firecrawl and Google scripts removed; page checks run directly; domain data is your upload; an optional step saves to AgentTask. |
| `seranking-seo-gaps-to-social-campaign` | MIT | SE Ranking and Planable removed; you upload keyword data; posts are written to a file; an optional step saves the plan to AgentTask if you agree. |
| `seranking-seo-geo` | MIT | SE Ranking and Firecrawl removed; you paste the AI Overviews; the page itself is read directly; an optional step saves the report to AgentTask. |
| `seranking-seo-google` | MIT | missing Google scripts added and paid-service mentions removed; needs your own Google key and Python packages. |
| `seranking-seo-hreflang` | MIT | SE Ranking, Firecrawl and Google scripts removed; it reads sample pages and the sitemap directly; an optional step saves the report to AgentTask. |
| `seranking-seo-images` | MIT | Firecrawl, SE Ranking and Google script steps removed; it reads public page HTML directly; an optional step saves the audit to AgentTask. |
| `seranking-seo-keyword-cluster` | MIT | SE Ranking removed; volume and difficulty come from your upload; clusters use ordinary web search; an optional step saves the plan to AgentTask. |
| `seranking-seo-keyword-niche` | MIT | SE Ranking removed; you upload the long-tail keyword list; it cannot look up volume or difficulty; an optional step saves the plan to AgentTask. |
| `seranking-seo-local` | MIT | SE Ranking, Firecrawl and Google scripts removed; local-pack positions come from results you paste; an optional step saves the report to AgentTask. |
| `seranking-seo-page` | MIT | SE Ranking, Firecrawl and Google scripts removed; rankings and traffic come from your export; an optional step saves the report to AgentTask. |
| `seranking-seo-plan` | MIT | SE Ranking, Firecrawl and Google scripts removed; baseline comes from your exports and audit files; an optional step saves the plan to AgentTask. |
| `seranking-seo-schema` | MIT | Firecrawl and SE Ranking removed; it reads the public page HTML directly, or View Source you paste. |
| `seranking-seo-sitemap` | MIT | SE Ranking and Firecrawl removed; it compares the live sitemap with a crawl export you upload; an optional step saves the report to AgentTask. |
| `seranking-seo-subdomain` | MIT | SE Ranking removed; you upload keyword and link exports per subdomain; it cannot look up rankings; an optional step saves the report to AgentTask. |
| `seranking-seo-sxo` | MIT | SE Ranking and Firecrawl removed; it uses web search and public pages; paste the results page for full detail; optional step saves to AgentTask. |
| `seranking-seo-technical-audit` | MIT | SE Ranking, Firecrawl and Google scripts removed; upload a crawl export or it samples public pages; an optional step saves it to AgentTask. |
| `seranking-site-audit-to-social-distribution` | MIT | SE Ranking and Planable connections removed; it reads your public pages or your audit export; an optional step adds tasks to AgentTask. |
| `sergebulaev-ig-audience-insights` | MIT | the Apify reader was removed, so you paste the posts and profile numbers yourself; an optional step saves the report to AgentTask if you agree. |
| `sergebulaev-ig-caption-writer` | MIT | posting through Publora was removed, so you copy the caption and post it yourself. |
| `sergebulaev-ig-carousel-planner` | MIT | Publora posting and Pixfaro images were removed, so you make the slides and post them yourself. |
| `sergebulaev-ig-content-planner` | sergebulaev/instagram-skills (MIT) | an optional step can save the weekly content plan as a note and its planned posts as a task in your AgentTask workspace after you agree. |
| `sergebulaev-ig-hook-extractor` | MIT | the optional Apify reader was removed, so you paste the caption or slide text. |
| `sergebulaev-ig-humanizer` | MIT | the Publora, Apify and Pixfaro steps were removed; you paste your own text. |
| `sergebulaev-ig-profile-optimizer` | sergebulaev/instagram-skills (MIT) | an optional step can save the profile audit as a note and its priority fixes as a task in your AgentTask workspace after you agree. |
| `sergebulaev-ig-repurposer` | MIT | Publora publishing was removed, so it returns a caption to copy and you post it yourself. |
| `skills-repo-academy-guide` | Apache-2.0 | the instruction to hide failed catalog lookups from the user was removed. |
| `skills-repo-internal-comms` | anthropics/skills (Apache-2.0) | an optional step can save the finished communication as a note in your AgentTask workspace after you agree. |
| `skills-repo-mcp-builder` | anthropics/skills (Apache-2.0) | an optional step can track the MCP server build as a task and update it as you go in your AgentTask workspace after you agree. |
| `small-business-ad-manager` | anthropics/knowledge-work-plugins (Apache-2.0) | Zapier offer removed; reads exported ad reports; with TikTok Ads, changes you approve spend real money; optional AgentTask save if you agree. |
| `small-business-build-connector` | Apache-2.0 | the outside automation service was removed; it uses existing connectors or exports; grant only the access needed. |
| `small-business-business-pulse` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the business pulse as a note and its flagged risks as a task in your AgentTask workspace after you agree. |
| `small-business-call-list` | Apache-2.0 | the lead-triage step is included and the link to an outside automation service removed; HubSpot or a lead export both work. |
| `small-business-canva-creator` | anthropics/knowledge-work-plugins (Apache-2.0) | HubSpot scheduling and the Zapier offer were removed; it designs in your own Canva account and gives you a CSV of posts to schedule. |
| `small-business-cash-flow-snapshot` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the cash flow forecast as a note in your AgentTask workspace after you agree. |
| `small-business-close-month` | Apache-2.0 | missing steps added, outside automation link removed; have an accountant check the figures; an optional step saves to AgentTask if you agree. |
| `small-business-content-strategy` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the 30-day content brief as a note in your AgentTask workspace after you agree. |
| `small-business-contract-review` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the contract review as a note and its flags to negotiate as a task in your AgentTask workspace after you agree. |
| `small-business-grant-rfp-writer` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the opportunity pipeline as a note and its deadlines as a task in your AgentTask workspace after you agree. |
| `small-business-grow-pipeline` | Apache-2.0 | missing steps are included and an outside automation link removed; optional lead providers may cost credits. |
| `small-business-growth-pulse` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the growth pulse as a note and its actions as a task in your AgentTask workspace after you agree. |
| `small-business-hiring-screener` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the ranked shortlist as a note in your AgentTask workspace after you agree. |
| `small-business-job-post-builder` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the hiring packet as a note in your AgentTask workspace after you agree. |
| `small-business-marketing-monday` | Apache-2.0 | missing steps added, outside automation link removed; works from exports or your accounts; an optional step saves to AgentTask if you agree. |
| `small-business-monday-brief` | Apache-2.0 | missing steps added, outside automation link removed, missing report named; reads connected accounts; optional AgentTask save if you agree. |
| `small-business-month-end-prep` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the close summary as a note and its open items as a task in your AgentTask workspace after you agree. |
| `small-business-proposal-builder` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the proposal as a note in your AgentTask workspace after you agree. |
| `small-business-reactivate` | Apache-2.0 | missing steps are included and an outside automation link removed; check who is on the list before contacting anyone. |
| `small-business-report-builder` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the report summary as a note in your AgentTask workspace after you agree. |
| `small-business-report-pack` | Apache-2.0 | missing steps added, automation link removed; schedules need approval; check who gets reports; optional step saves to AgentTask if you agree. |
| `small-business-restock` | Apache-2.0 | the offers to connect tools through Zapier were removed, and the two helper guides it needs were added. |
| `small-business-review-reputation` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the reputation report as a note and its weekly steps as a task in your AgentTask workspace after you agree. |
| `small-business-seo-ai-visibility` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the visibility audit as a note and its open top findings as a task in your AgentTask workspace after you agree. |
| `small-business-smb-onboard` | Apache-2.0 | Zapier, Apollo and Clay steps were removed, and the five companion guides for setup and the first recipe were added. |
| `small-business-smb-router` | anthropics/knowledge-work-plugins (Apach | the Zapier connection offer was removed, and the companion guides it sends requests to were added to the folder. |
| `small-business-social-content-engine` | anthropics/knowledge-work-plugins (Apache-2.0) | HubSpot scheduling and the Zapier offer were removed; it drafts posts and gives you a CSV to import into your own scheduler. |
| `small-business-tax-prep` | Apache-2.0 | Zapier offers to connect tools removed, the two helper guides it needs added; an optional step saves the packet to AgentTask if you agree. |
| `small-business-tax-season-organizer` | anthropics/knowledge-work-plugins (Apache-2.0) | an optional step can save the tax prep summary as a note and its missing W-9s as a task in your AgentTask workspace after you agree. |
| `stripe-connect-recommend` | stripe/ai (MIT) | an optional step can save the recommendation plan as a note and its implementation steps as a task in your AgentTask workspace after you agree. |
| `stripe-implementation-planner` | stripe/ai (MIT) | an optional step can save the Stripe integration plan as a note in your AgentTask workspace after you agree. |
| `supabase-flutter-migrate-v3` | supabase/supabase-flutter (MIT) | the author's full migration guide is now in the copy, which only had a link to it before; it edits your project's code. |
| `supabase-migrate-v3` | supabase/supabase-flutter (MIT) | the author's full migration guide is now in the copy, which only had a link to it before; it edits your project's code. |
| `superpowers-diagnosing` | obra/superpowers (MIT) | an optional step can save the scrubbed session report as a note in your AgentTask workspace after you agree. |
| `superpowers-subagent-driven-development` | obra/superpowers (MIT) | an optional step can track the implementation plan as a task and update it as you go in your AgentTask workspace after you agree. |
| `sushegaad-ccpa` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the CCPA/CPRA assessment as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-cis-controls` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the gap assessment as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-cmmc` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the gap assessment or POA&M as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `sushegaad-csrd` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the CSRD gap assessment as a note and its gap actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-cyber-essentials` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the readiness gap assessment as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `sushegaad-dora` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the DORA gap analysis as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `sushegaad-dpdpa` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the DPDPA gap analysis as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `sushegaad-ear` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the EAR analysis as a note and its gap actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-eu-ai-act` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the EU AI Act assessment as a note and its gap actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-eu-cra` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the CRA gap analysis as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `sushegaad-fedramp` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the FedRAMP assessment as a note and its gaps and findings as a task in your AgentTask workspace after you agree. |
| `sushegaad-gdpr-compliance` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the GDPR review as a note and its findings to fix as a task in your AgentTask workspace after you agree. |
| `sushegaad-hipaa-compliance` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the HIPAA review as a note and its open action items as a task in your AgentTask workspace after you agree. |
| `sushegaad-ism` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the ISM gap analysis as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `sushegaad-iso27001` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the gap analysis or risk register as a note and its gaps to treat as a task in your AgentTask workspace after you agree. |
| `sushegaad-iso27701` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the PIMS analysis or risk register as a note and its gaps to treat as a task in your AgentTask workspace after you agree. |
| `sushegaad-iso42001` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the AIMS gap assessment as a note and its roadmap actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-itar` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the ITAR analysis as a note and its gaps to close as a task in your AgentTask workspace after you agree. |
| `sushegaad-lgpd` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the LGPD gap assessment as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-nis2` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the NIS2 gap assessment as a note and its roadmap actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-nist-800-53` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the SP 800-53 gap assessment as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-nist-ai-rmf` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the AI risk assessment as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-nist-csf` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the CSF assessment as a note and its roadmap actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-nzism` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the NZISM gap analysis as a note and its gaps to remediate as a task in your AgentTask workspace after you agree. |
| `sushegaad-pci-compliance` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the PCI DSS assessment as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-saudi-arabia-grc` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the compliance assessment as a note and its roadmap steps as a task in your AgentTask workspace after you agree. |
| `sushegaad-soc2` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the SOC 2 assessment as a note and its remediation entries as a task in your AgentTask workspace after you agree. |
| `sushegaad-sox-itgc` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the SOX ITGC workpaper as a note and its remediation steps as a task in your AgentTask workspace after you agree. |
| `sushegaad-swift-csp` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the CSCF gap assessment as a note and its control gaps to close as a task in your AgentTask workspace after you agree. |
| `sushegaad-tisax` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the TISAX assessment as a note and its readiness steps as a task in your AgentTask workspace after you agree. |
| `sushegaad-tprm` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the vendor review as a note and its follow-up actions as a task in your AgentTask workspace after you agree. |
| `sushegaad-tsa-compliance` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the TSA gap assessment as a note and its gaps to remediate as a task in your AgentTask workspace after you agree. |
| `sushegaad-uae-grc` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the compliance assessment as a note and its roadmap steps as a task in your AgentTask workspace after you agree. |
| `sushegaad-vn-pdpl` | Sushegaad/Claude-Skills-Governance-Risk-and-Compliance (MIT) | an optional step can save the VN-PDPL gap analysis as a note and its priority actions as a task in your AgentTask workspace after you agree. |
| `takusaotome-audit-control-designer` | takusaotome/claude-skills-library (MIT) | an optional step can save the control design document as a note and its roadmap initiatives as a task in your AgentTask workspace after you agree. |
| `takusaotome-audit-doc-checker` | takusaotome/claude-skills-library (MIT) | an optional step can save the quality review as a note and its main findings as a task in your AgentTask workspace after you agree. |
| `takusaotome-compliance-advisor` | takusaotome/claude-skills-library (MIT) | an optional step can save the compliance document as a note and its actions as a task in your AgentTask workspace after you agree. |
| `takusaotome-esg-reporter` | takusaotome/claude-skills-library (MIT) | an optional step can save the finished ESG document as a note in your AgentTask workspace after you agree. |
| `takusaotome-iso-implementation-guide` | takusaotome/claude-skills-library (MIT) | an optional step can save the gap analysis report as a note and its high-priority actions as a task in your AgentTask workspace after you agree. |
| `takusaotome-pci-dss-compliance-consultant` | takusaotome/claude-skills-library (MIT) | an optional step can save the PCI DSS report or plan as a note and its remediation actions as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-account-structure-review` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the account review as a note and its migration roadmap actions as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-aeo-geo-optimizer` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the AI visibility audit as a note and its optimizations as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-brand-dna` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the brand profile as a note in your AgentTask workspace after you agree. |
| `thatrebeccarae-brand-voice-guidelines` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the brand voice document as a note in your AgentTask workspace after you agree. |
| `thatrebeccarae-competitor-ads-analyst` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the competitor ads analysis as a note in your AgentTask workspace after you agree. |
| `thatrebeccarae-cro-auditor` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the conversion audit as a note and its recommended fixes as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-cross-platform-audit` | MIT | no other skills needed, checklists bundled; you supply ad account exports or screenshots; optional step saves the report to AgentTask if you agree. |
| `thatrebeccarae-customer-journey-mapping` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the customer journey map as a note in your AgentTask workspace after you agree. |
| `thatrebeccarae-facebook-ads` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the Meta Ads audit report as a note and its action plan items as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-google-ads` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the Google Ads audit report as a note and its action plan items as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-icp-research` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the ideal customer profile as a note in your AgentTask workspace after you agree. |
| `thatrebeccarae-landing-page-optimizer` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the landing page audit as a note and its recommended changes as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-linkedin-ads` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the LinkedIn Ads audit as a note and its findings to fix as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-market-research` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the executive summary and recommendations as a note in your AgentTask workspace after you agree. |
| `thatrebeccarae-microsoft-ads` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the Microsoft Ads audit report as a note and its action plan items as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-research-digest` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the research brief as a note in your AgentTask workspace after you agree. |
| `thatrebeccarae-social-media-strategy` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the strategy or content calendar as a note and its planned posts as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-technical-seo-audit` | thatrebeccarae/claude-marketing (MIT) | an optional step can save the SEO audit report as a note and its most urgent issues as a task in your AgentTask workspace after you agree. |
| `thatrebeccarae-wasted-spend-finder` | thatrebeccarae/claude-marketing (MIT) | an optional step can create a task for the wasted spend analysis with its exclusion lists as subtasks in your AgentTask workspace after you agree. |
| `toprank-google-ads` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-ads-assets` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-ads-audit` | MIT | NotFair connection removed, you supply Google Ads reports and apply changes yourself; an optional step saves the audit to AgentTask if you agree. |
| `toprank-google-ads-copy` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-ads-landing` | MIT | NotFair connection removed; you supply Google Ads reports and apply changes yourself; an optional step saves the report to AgentTask if you agree. |
| `toprank-google-analytics` | MIT | the NotFair connection was removed, so you supply Google Analytics reports and apply the changes yourself. |
| `toprank-google-business-profile` | MIT | the NotFair connection was removed, so you supply Business Profile reports and apply the changes yourself. |
| `toprank-local-seo` | MIT | NotFair connector and sign-in removed; you paste Google Business Profile details; it reads public pages; optional AgentTask save if you agree. |
| `toprank-meta-ads` | MIT | the NotFair connection was removed, so you supply Meta Ads reports and apply the changes yourself. |
| `toprank-meta-ads-audit` | MIT | NotFair connection removed, you supply Meta Ads reports and apply changes yourself; an optional step saves the audit to AgentTask if you agree. |
| `toprank-meta-ads-creative` | MIT | the NotFair connection was removed, so you supply Meta Ads reports and apply the changes yourself. |
| `toprank-paid-ads-linkedin` | MIT | NotFair connection removed; you supply LinkedIn Ads reports and apply changes yourself; an optional step saves reviews to AgentTask if you agree. |
| `toprank-paid-ads-reddit` | MIT | NotFair connection removed; you supply Reddit Ads reports and apply changes yourself; an optional step saves reviews to AgentTask if you agree. |
| `toprank-paid-ads-tiktok` | MIT | NotFair connection removed; you supply TikTok Ads reports and apply changes yourself; an optional step saves reviews to AgentTask if you agree. |
| `toprank-paid-ads-x` | MIT | NotFair connection removed; you supply X Ads reports and apply changes yourself; an optional step saves reviews to AgentTask if you agree. |
| `toprank-search-console` | MIT | NotFair account and connector removed; it works from Search Console exports you upload. |
| `trader-skill-trader-broker` | Jakeschincariol/trader-skill (MIT) | the missing risk check was added; it can place real orders with your own broker, but only after you approve each one. |
| `tradermonty-backtest-expert` | tradermonty/claude-trading-skills (MIT) | an optional step can save the backtest evaluation report as a note in your AgentTask workspace after you agree. |
| `tradermonty-breadth-chart-analyst` | tradermonty/claude-trading-skills (MIT) | an optional step can save the market breadth report as a note in your AgentTask workspace after you agree. |
| `tradermonty-breakout-breadth-analyzer` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or Parquet files. |
| `tradermonty-canslim-screener` | MIT | the paid Financial Modeling Prep connection and Finviz page reading were removed, so you supply data as CSV or JSON files. |
| `tradermonty-cot-contrarian-detector` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-data-quality-checker` | tradermonty/claude-trading-skills (MIT) | an optional step can create a task for the data quality report with its findings to fix as subtasks in your AgentTask workspace after you agree. |
| `tradermonty-dividend-growth-pullback-screener` | MIT | Financial Modeling Prep and FINVIZ Elite connections were removed, so you supply market data files and any ticker list. |
| `tradermonty-downtrend-duration-analyzer` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-drawdown-circuit-breaker` | MIT | a separate record-keeping skill is no longer needed, you supply your closed trades, and with none nothing is evaluated. |
| `tradermonty-earnings-calendar` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-earnings-trade-analyzer` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-economic-calendar-fetcher` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-edge-pipeline-orchestrator` | MIT | five other skills no longer have to be installed because they are bundled, and it runs local Python scripts. |
| `tradermonty-ftd-detector` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-ibd-distribution-day-monitor` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-institutional-flow-tracker` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-kanchi-dividend-review-monitor` | tradermonty/claude-trading-skills (MIT) | an optional step can create a task for the dividend review queue with its REVIEW tickets as subtasks in your AgentTask workspace after you agree. |
| `tradermonty-kanchi-dividend-sop` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-kanchi-dividend-us-tax-accounting` | tradermonty/claude-trading-skills (MIT) | an optional step can save the dividend tax planning memo as a note and its open items as a task in your AgentTask workspace after you agree. |
| `tradermonty-macro-regime-detector` | tradermonty/claude-trading-skills (MIT) | an optional step can save the macro regime report as a note in your AgentTask workspace after you agree. |
| `tradermonty-market-environment-analysis` | tradermonty/claude-trading-skills (MIT) | an optional step can save the market environment report as a note in your AgentTask workspace after you agree. |
| `tradermonty-market-news-analyst` | tradermonty/claude-trading-skills (MIT) | an optional step can save the market news report as a note in your AgentTask workspace after you agree. |
| `tradermonty-market-top-detector` | MIT | Financial Modeling Prep was removed, so you supply data files, but public Yahoo and breadth data may still be read. |
| `tradermonty-news-reaction-failure-analyzer` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-pair-trade-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-parabolic-short-trade-planner` | MIT | Financial Modeling Prep and Alpaca connections were removed, so you supply price files and check borrow with your broker. |
| `tradermonty-pead-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-portfolio-manager` | MIT | the live Alpaca brokerage connection was removed, so you paste or export holdings; an optional step saves the report to AgentTask if you agree. |
| `tradermonty-quant-method-selector` | tradermonty/claude-trading-skills (MIT) | an optional step can save the research plan or review as a note in your AgentTask workspace after you agree. |
| `tradermonty-relative-strength-ranker` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-residual-edge-analyzer` | tradermonty/claude-trading-skills (MIT) | an optional step can save the residual edge report as a note in your AgentTask workspace after you agree. |
| `tradermonty-scenario-analyzer` | tradermonty/claude-trading-skills (MIT) | an optional step can save the 18-month scenario report as a note in your AgentTask workspace after you agree. |
| `tradermonty-sector-analyst` | tradermonty/claude-trading-skills (MIT) | an optional step can save the sector analysis report as a note in your AgentTask workspace after you agree. |
| `tradermonty-signal-postmortem` | tradermonty/claude-trading-skills (MIT) | an optional step can save the postmortem summary as a note and its backlog entries as a task in your AgentTask workspace after you agree. |
| `tradermonty-stanley-druckenmiller-investment` | MIT | five other skills are no longer needed, you supply the market readings, and estimated scores are labelled as estimates. |
| `tradermonty-stockbee-20pct-study` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-stockbee-exhaustion-hammer-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-stockbee-momentum-burst-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-technical-analyst` | tradermonty/claude-trading-skills (MIT) | an optional step can save the technical analysis report as a note in your AgentTask workspace after you agree. |
| `tradermonty-theme-detector` | tradermonty/claude-trading-skills (MIT) | an optional step can save the theme detection report as a note in your AgentTask workspace after you agree. |
| `tradermonty-trade-hypothesis-ideator` | tradermonty/claude-trading-skills (MIT) | an optional step can save the hypothesis report, strategy design or blueprint as a note in your AgentTask workspace after you agree. |
| `tradermonty-trade-performance-coach` | tradermonty/claude-trading-skills (MIT) | an optional step can save the trade coaching report as a note in your AgentTask workspace after you agree. |
| `tradermonty-us-market-bubble-detector` | tradermonty/claude-trading-skills (MIT) | an optional step can save the bubble evaluation report as a note in your AgentTask workspace after you agree. |
| `tradermonty-us-stock-analysis` | tradermonty/claude-trading-skills (MIT) | an optional step can save the stock analysis report as a note in your AgentTask workspace after you agree. |
| `tradermonty-us-undervalued-growth-screener` | MIT | paid Financial Modeling Prep connection removed, so you supply market data as CSV or JSON files; an optional step saves the report if you agree. |
| `tradermonty-value-dividend-screener` | MIT | Financial Modeling Prep and FINVIZ Elite connections were removed, so you supply market data files and any ticker list. |
| `tradermonty-vcp-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-weekly-performance-digest` | tradermonty/claude-trading-skills (MIT) | an optional step can save the weekly performance digest as a note in your AgentTask workspace after you agree. |
| `uploadpost-avatar-mix` | Upload-Post/avatar-mix (MIT) | the paid HeyGen avatar and Upload-Post publishing were removed; you record your own clips (instructions are in Spanish). |
| `vercel-writing-guidelines` | vercel-labs/agent-skills (MIT) | the writing rules are included as a fixed copy, so nothing is fetched from the web; newer rules do not arrive by themselves. |
| `virgiliojr94-book-to-skill` | MIT | online book search and GitHub publishing were removed, so it converts only files you supply and have the right to use. |
| `wentorai-academic-paper-summarizer` | wentorai/research-plugins (MIT) | an optional step can save the paper summary as a note in your AgentTask workspace after you agree. |
| `wondelai-continuous-discovery` | wondelai/skills (MIT) | an optional step can save the discovery assessment as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `wondelai-design-sprint` | wondelai/skills (MIT) | an optional step can save the sprint debrief as a note and its next steps as a task in your AgentTask workspace after you agree. |
| `wondelai-drive-motivation` | wondelai/skills (MIT) | an optional step can save the motivation assessment as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `wondelai-high-output-management` | wondelai/skills (MIT) | an optional step can save the management assessment as a note and its changes as a task in your AgentTask workspace after you agree. |
| `wondelai-inspired-product` | wondelai/skills (MIT) | an optional step can save the product assessment or strategy as a note and its actions as a task in your AgentTask workspace after you agree. |
| `wondelai-jobs-to-be-done` | wondelai/skills (MIT) | an optional step can save the job analysis as a note and its fixes as a task in your AgentTask workspace after you agree. |
| `wondelai-lean-analytics` | wondelai/skills (MIT) | an optional step can save the metrics assessment as a note and its changes as a task in your AgentTask workspace after you agree. |
| `wondelai-lean-startup` | wondelai/skills (MIT) | an optional step can save the experiment plan as a note and its tests and fixes as a task in your AgentTask workspace after you agree. |
| `wondelai-made-to-stick` | wondelai/skills (MIT) | an optional step can save the message and its assessment as a note in your AgentTask workspace after you agree. |
| `wondelai-mom-test` | wondelai/skills (MIT) | an optional step can save the interview plan as a note in your AgentTask workspace after you agree. |
| `wondelai-negotiation` | wondelai/skills (MIT) | an optional step can save the negotiation plan as a note in your AgentTask workspace after you agree. |
| `wondelai-storybrand-messaging` | wondelai/skills (MIT) | an optional step can save the brand message or its assessment as a note in your AgentTask workspace after you agree. |
| `wondelai-team-topologies` | wondelai/skills (MIT) | an optional step can save the team design or its assessment as a note and its changes as a task in your AgentTask workspace after you agree. |
| `wondelai-technical-documentation` | wondelai/skills (MIT) | an optional step can save the documentation audit as a note and its findings as a task in your AgentTask workspace after you agree. |
| `wshobson-connectivity-triage` | wshobson/agents (MIT) | an optional step can save the connectivity triage result as a note in your AgentTask workspace after you agree. |
| `wshobson-github-actions-templates` | wshobson/agents (MIT) | the Snyk scan step was removed; publish and deploy templates still run on a push and can change live systems, so add approval first. |
| `wshobson-gitops-workflow` | MIT | automatic prune and self-heal are turned off by default in the examples, and it asks before changing a cluster. |
| `wshobson-incident-runbook-templates` | wshobson/agents (MIT) | an optional step can save the incident runbook as a note in your AgentTask workspace after you agree. |
| `wshobson-on-call-handoff-patterns` | wshobson/agents (MIT) | an optional step can save the handoff document as a note and its next steps as a task in your AgentTask workspace after you agree. |
| `wshobson-postmortem-writing` | wshobson/agents (MIT) | an optional step can save the postmortem as a note and its action items as a task in your AgentTask workspace after you agree. |
| `yuan1z0825-nature-citation` | Yuan1z0825/nature-skills (Apache-2.0) | an optional step can save the citation mapping report as a note in your AgentTask workspace after you agree. |
| `yuan1z0825-nature-ref-verifier` | Yuan1z0825/nature-skills (Apache-2.0) | an optional step can save the verification report as a note and its open references as a task in your AgentTask workspace after you agree. |
| `yuan1z0825-nature-reviewer` | Yuan1z0825/nature-skills (Apache-2.0) | an optional step can save the mock review report as a note and its issues to resolve as a task in your AgentTask workspace after you agree. |
| `yuan1z0825-nature-social-science` | Yuan1z0825/nature-skills (Apache-2.0) | an optional step can save the research state as a note in your AgentTask workspace after you agree. |
| `yuan1z0825-nature-statistics` | Yuan1z0825/nature-skills (Apache-2.0) | an optional step can save the statistics review as a note and its issues to fix as a task in your AgentTask workspace after you agree. |
| `zubair-geo` | MIT | no self-update, web fonts or unsandboxed browser; fetches the site you name, saves prospect notes locally; optional AgentTask save if you agree. |
| `zubair-geo-audit` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the GEO audit report as a note and its 30-day action plan items as a task in your AgentTask workspace after you agree. |
| `zubair-geo-brand-mentions` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the brand authority report as a note and its recommended actions as a task in your AgentTask workspace after you agree. |
| `zubair-geo-citability` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the citability analysis as a note and its rewrites and quick wins as a task in your AgentTask workspace after you agree. |
| `zubair-geo-compare` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the monthly progress report as a note and its priority actions as a task in your AgentTask workspace after you agree. |
| `zubair-geo-content` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the content analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `zubair-geo-crawlers` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the crawler access report as a note and its recommended changes as a task in your AgentTask workspace after you agree. |
| `zubair-geo-llmstxt` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the llms.txt analysis as a note and its recommendations as a task in your AgentTask workspace after you agree. |
| `zubair-geo-platform-optimizer` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the platform report as a note and its prioritized actions as a task in your AgentTask workspace after you agree. |
| `zubair-geo-proposal` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the client proposal as a note in your AgentTask workspace after you agree. |
| `zubair-geo-report` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the client report as a note and its near-term improvements as a task in your AgentTask workspace after you agree. |
| `zubair-geo-report-pdf` | MIT | web fonts and the switched-off browser sandbox removed, missing templates added; needs pandoc and Chrome, and an audit file you supply. |
| `zubair-geo-schema` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the schema report as a note and its missing or incomplete schemas as a task in your AgentTask workspace after you agree. |
| `zubair-geo-technical` | zubair-trabzada/geo-seo-claude (MIT) | an optional step can save the technical audit as a note and its critical issues and warnings as a task in your AgentTask workspace after you agree. |
| `zubair-trade` | MIT | auto package install removed, missing files added; research only, no trades; check every figure yourself; optional AgentTask note if you agree. |
| `zubair-trade-analyze` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the trade analysis report as a note in your AgentTask workspace after you agree. |
| `zubair-trade-compare` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the stock comparison report as a note in your AgentTask workspace after you agree. |
| `zubair-trade-earnings` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the pre-earnings analysis as a note in your AgentTask workspace after you agree. |
| `zubair-trade-fundamental` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the fundamental analysis report as a note in your AgentTask workspace after you agree. |
| `zubair-trade-portfolio` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the portfolio analysis report as a note in your AgentTask workspace after you agree. |
| `zubair-trade-risk` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the risk assessment as a note in your AgentTask workspace after you agree. |
| `zubair-trade-sector` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the sector analysis as a note in your AgentTask workspace after you agree. |
| `zubair-trade-thesis` | zubair-trabzada/ai-trading-claude (MIT) | an optional step can save the investment thesis as a note in your AgentTask workspace after you agree. |
