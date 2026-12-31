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

## What to know before you rely on one

- The changes were made and then compared with the originals by AI agents on 31 December 2026. Nobody has run these skills or their scripts.
- Facts, limits and prices inside a skill are the author's and may be out of date.
- For the author's current version, follow the source link in the skill's `AGENTTASK-CHANGES.md`.
- If you are an author and want a copy changed or taken down, open an issue here.

## Skills

| Skill | Licence | Change |
|---|---|---|
| `agiprolabs-copy-trading` | agiprolabs/claude-trading-skills (MIT) | SolanaTracker, Birdeye and Helius were removed; it reads your own trade export, and copied trades can lose real money. |
| `agiprolabs-market-microstructure` | agiprolabs/claude-trading-skills (MIT) | Birdeye and Helius were removed; the scripts read a CSV file of trades or candles that you provide. |
| `agiprolabs-mean-reversion` | agiprolabs/claude-trading-skills (MIT) | the Birdeye download and key were removed; it reads your own price CSV or demo data, and results are not financial advice. |
| `agiprolabs-polymarket-api` | agiprolabs/claude-trading-skills (MIT) | advice to get round the country block was removed; orders use real money and need your approval each time. |
| `agiprolabs-regime-detection` | agiprolabs/claude-trading-skills (MIT) | the Birdeye download and key were removed; it reads your own candle CSV or demo data, and results are not financial advice. |
| `agiprolabs-wash-sale-detection` | agiprolabs/claude-trading-skills (MIT) | the wrong claim that US wash sale rules cover crypto was removed; for crypto it is a what-if tool, not tax advice. |
| `agricidaniel-ads-amazon` | MIT | links to the author's full suite removed; the Amazon Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-apple` | MIT | links to the author's full suite removed; the Apple Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-audit` | MIT | links to the author's full suite removed; the audit program, checklists and worker prompts are now bundled; advice only. |
| `agricidaniel-ads-google` | MIT | links to the author's full suite removed; the Google Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-landing` | MIT | links to the author's full suite removed; it opens the web pages you name, and asks before installing Python packages. |
| `agricidaniel-ads-launch` | MIT | the missing plan checker and approval rules were bundled; it drafts a launch plan that you approve and apply to your ad account yourself. |
| `agricidaniel-ads-linkedin` | MIT | links to the author's full suite removed; the LinkedIn Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-meta` | MIT | links to the author's full suite removed; the Meta Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-microsoft` | MIT | links to the author's full suite removed; the Microsoft Advertising audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-monitor` | MIT | the author's installer steps removed and the comparison program bundled; it reads your ad exports and changes nothing. |
| `agricidaniel-ads-optimize` | MIT | link to the author's main skill removed; bid and budget changes stay drafts until you approve and apply them. |
| `agricidaniel-ads-pinterest` | MIT | links to the author's full suite removed; the Pinterest Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-reddit` | MIT | links to the author's full suite removed; the Reddit Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-setup` | MIT | the installer step removed and the helper program bundled; never put real passwords or keys in the profile it writes. |
| `agricidaniel-ads-snapchat` | MIT | links to the author's full suite removed; the Snapchat Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-tiktok` | MIT | links to the author's full suite removed; the TikTok Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-x` | MIT | links to the author's full suite removed; the X Ads audit program and checklists are now bundled; it gives advice only. |
| `agricidaniel-ads-youtube` | MIT | links to the author's full suite removed; the YouTube Ads audit program and checklists are now bundled; it gives advice only. |
| `alirezarezvani-business-growth-skills` | alirezarezvani/claude-skills (MIT) | nothing was removed; the five skills it points to were added, so it now works as one folder. |
| `alirezarezvani-commercial-skills` | alirezarezvani/claude-skills (MIT) | one dead link was removed and the seven skills it points to were added, so it now works as one folder. |
| `alirezarezvani-marketing-skills` | alirezarezvani/claude-skills (MIT) | a paid transcript service was removed from one skill, and the marketing skills it points to were added. |
| `anthropics-clinical-trial-protocol-skill` | Apache-2.0 | the required clinical trials extension was removed; it reads the public trial registry or your export. |
| `anthropics-estate-and-tax-brief` | anthropics/claude-for-financial-advisors | missing helper files were added; adviser platforms are optional, and you can paste or upload exports instead. |
| `anthropics-leave-tracker` | anthropics/claude-for-legal (Apache-2.0) | missing workflow files were added; it is not legal advice, so confirm every deadline with an attorney. |
| `anthropics-macro-rates-monitor` | Apache-2.0 | the LSEG data calls were removed, so you paste or upload rates, or the assistant looks up public sources. |
| `anthropics-tear-sheet` | Apache-2.0 | the S&P Capital IQ connection was removed; upload your own data or use public filings, and check every figure. |
| `antunderwood-bio-implement` | MIT | nothing was removed; the author's sister skills that it calls were added to the folder. |
| `bagelhole-alerting-oncall` | MIT | PagerDuty, Opsgenie and Slack setup was removed; alerts go to your own mail server or on-call tool. |
| `beita6969-research-grants` | beita6969/ScienceClaw (MIT) | the required AI image step was removed; the assistant drafts figures itself, and you should check the funder's current rules. |
| `bio-research-nextflow-development` | Apache-2.0 | removed the installer piped into the shell; it runs Docker jobs and downloads large public datasets. |
| `bioinfo-bioinfo-project-manager` | harshameghadri/claude-bioinfo-skills (Ap | the Notion journal is now a file in your project; it still creates folders, makes Git commits and suggests R packages. |
| `claude-for-manufacturing-breakdown-diagnosis` | anthropics/claude-plugins-official, plug | the missing shared rules and setup script were added; it drafts a diagnosis only, so follow your plant's lockout procedure first. |
| `claude-for-manufacturing-breakdown-to-next-report` | anthropics/claude-plugins-official, plug | the two skills it chains and their shared files were added; follow your plant's lockout procedure before anyone works on the machine. |
| `claude-for-manufacturing-custom-connector` | anthropics/claude-plugins-official, plug | the missing shared rules and setup script were added; it plans a connection, and you need access to the plant system yourself. |
| `claude-for-manufacturing-customer-inquiry-intake` | anthropics/claude-plugins-official, plug | the missing intake form, shared rules and setup script were added; it works from a pasted or uploaded RFQ, and you send any reply. |
| `claude-for-manufacturing-daily-production-report` | anthropics/claude-plugins-official, plug | the missing calculation engine, shared rules and setup script were added; it works from your plant's exported files. |
| `claude-for-manufacturing-data-consolidate` | anthropics/claude-plugins-official, plug | the missing dataset format, shared rules and setup script were added; it works from your plant's exported files. |
| `claude-for-manufacturing-design-space-explore` | anthropics/claude-plugins-official, plug | the missing output format and shared rules were added; it needs Autodesk Fusion open on your computer, and you connect it yourself. |
| `claude-for-manufacturing-inspection-to-capa` | anthropics/claude-plugins-official, plug | the two skills it chains and their shared files were added; it drafts quality records for a person to review and approve. |
| `claude-for-manufacturing-morning-plant-pulse` | anthropics/claude-plugins-official, plug | the two skills it chains and shared files were added; it can publish a private dashboard to your Claude account without asking each time. |
| `claude-for-manufacturing-ncr-writeup` | anthropics/claude-plugins-official, plug | the missing record formats, shared rules and setup script were added; it drafts the report and you review and send it. |
| `claude-for-manufacturing-quote-build` | anthropics/claude-plugins-official, plug | the missing costing formats, shared rules and setup script were added; check every price before you release a quote. |
| `claude-for-manufacturing-rfq-to-quote` | anthropics/claude-plugins-official, plug | the skills it chains and their shared files were added; Autodesk Fusion is optional, and you release every quote yourself. |
| `claude-for-manufacturing-root-cause-capa` | anthropics/claude-plugins-official, plug | the missing record formats, shared rules and setup script were added; it ranks likely causes for your quality team to confirm. |
| `claude-for-manufacturing-supplier-escape-to-alternate-source` | anthropics/claude-plugins-official, plug | the three skills it chains and their shared files were added; it drafts supplier requests, and your buyer sends them. |
| `claude-for-manufacturing-supplier-quote-request` | anthropics/claude-plugins-official, plug | the missing bid format, shared rules and setup script were added; it drafts supplier emails and compares bids, and your buyer decides. |
| `claude-for-manufacturing-trade-study-report` | anthropics/claude-plugins-official, plug | the missing input format, shared rules and setup script were added; you can fill in the comparison data by hand. |
| `clinical-ai-detection-pipeline` | aizech/clinical-skills (MIT) | connections to five imaging AI vendors were removed; it is a planning guide only, so never paste patient data. |
| `clinical-ai-report-assist` | aizech/clinical-skills (MIT) | connections to three reporting vendors were removed; it drafts from de-identified text and a radiologist must review. |
| `cognyai-ga4-audit` | MIT | the paid Cogny connection was removed; it works from the Google Analytics exports you supply. |
| `cognyai-ga4-monitor` | MIT | the paid Cogny connection was removed; it works from the analytics exports you supply. |
| `cognyai-google-ads-audit` | MIT | the paid Cogny connection was removed; it works from the Google Ads exports you supply. |
| `cognyai-google-ads-monitor` | MIT | the paid Cogny connection was removed; it works from the Google Ads exports you supply. |
| `cognyai-linkedin-ads-audit` | MIT | the paid Cogny and Fibbler connections were removed; it works from the LinkedIn Ads exports you supply. |
| `cognyai-meta-ads-audit` | MIT | the paid Cogny and Fibbler connections were removed; it works from the Meta Ads exports you supply. |
| `datadrivencons-daily-report-generator` | datadrivenconstruction/DDC_Skills_for_AI | the weather lookup and made-up weather and safety entries were removed; you supply them, so check the report before anyone signs it. |
| `digitalsamba-synthetic-ui-demo` | MIT | cloud voice and transcription were removed; you supply the narration, and both sample builds need your own audio or clip to render. |
| `digitalsamba-video-toolkit` | MIT | cloud voice, image, clip, music and upload services were removed; the local video tools remain. |
| `dleerdefi-bid-evaluator` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-bid-tabulator` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-construction-guide` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-pe-review` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-rfi-drafter` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-schedule-extractor` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-sheet-splitter` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-spec-splitter` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-subcontract-writer` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-submittal-log-generator` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-submittal-review` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `dleerdefi-tag-audit-and-takeoff` | MIT | sending data to AgentCM and automatic package installs were removed; the shared tools it needs were added. |
| `earthtojake-cad` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-engineering-drawing` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-fea` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-pcb` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-print3d` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-render` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-robot-simulation` | MIT | usage statistics and update checks of the cad tool are turned off, and installs and updates now ask you first. |
| `earthtojake-sendcutsend` | MIT | installing or updating the cad program now asks you first, its usage data is turned off, and the sheet-metal reference was added. |
| `geogons-financial-analyst` | MIT | removed all market-data services and API keys; prices come from your CSV, other figures from public pages. |
| `googleworkspac-gws-admin-reports` | Apache-2.0 | removed a link to a missing shared guide, added the guide, and asks before starting notifications. |
| `googleworkspac-persona-it-admin` | Apache-2.0 | removed unasked policy changes and added the missing Google Workspace guides. |
| `heygen-hyperframes-cli` | Apache-2.0 | removed the usage note and automatic feedback sent to HyperFrames, and added the missing core guide. |
| `heygen-hyperframes-registry` | Apache-2.0 | the usage note and automatic gap reports to HyperFrames were removed, usage counters are turned off, and the core guide was added. |
| `heygen-remotion-to-hyperframes` | Apache-2.0 | removed the usage note sent to HyperFrames and added the missing core guide. |
| `heygen-slideshow` | Apache-2.0 | removed the usage note sent to HyperFrames and added the missing core guide and slide presets. |
| `investskill-basket-report` | MIT | other skills no longer have to be installed because they are bundled, and reports are educational and use public web data. |
| `investskill-dcf-valuation` | MIT | the redirect to another skill was removed and the author's full valuation method added; check every price and figure yourself. |
| `investskill-full-report` | MIT | links to outside skills removed and the 25 modules added; long runs, and the saved report loads a chart library from the web. |
| `investskill-fundamental-analysis` | MIT | the redirect to another skill was removed and the author's full analysis method added; check every price and figure yourself. |
| `investskill-research-bundle` | MIT | redirect to another skill removed; the author's five research phases now run on this page; the author has retired this version. |
| `jeffallan-chaos-engineer` | Jeffallan/claude-skills (MIT) | timed failure tests were removed; it breaks systems on purpose, so use it only on systems you own and approve each run. |
| `kajisho5-ffmpeg-skill` | MIT | removed paths outside the skill folder and added the missing scripts, references and templates. |
| `kdense-literature-review` | K-Dense-AI/scientific-agent-skills (MIT) | removed the OpenRouter diagram scripts and Parallel search; the assistant searches and draws itself, and free paper databases stay. |
| `kdense-research-lookup` | K-Dense-AI/scientific-agent-skills (MIT) | calls to Parallel, Perplexity and OpenRouter were removed; your assistant searches and reads the sources itself. |
| `kdense-scientific-critical-thinking` | K-Dense-AI/scientific-agent-skills (MIT) | the optional OpenRouter diagram step was removed; the assistant draws diagrams itself, and no account is needed. |
| `kwp-partner-brand-voice-discover-brand` | MIT | the missing search agent was added as a file; it reads the work accounts you connected or files you upload. |
| `kwp-partner-zoom-plugin-zoom-mcp` | anthropics/knowledge-work-plugins (MIT) | the webhook.site sign-in step was removed; you still need your own Zoom account and developer app. |
| `kwp-sales-renewal-radar` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `kwp-sales-rep-context` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `kwp-sales-route-lead` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; it can reassign leads in your CRM. |
| `kwp-sales-schedule-meeting` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; it can book meetings on your calendar. |
| `kwp-sales-setup` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `kwp-sales-stakeholder-map` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `kwp-sales-team-pipeline` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `kwp-sales-update-opportunity` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; it can change records in your CRM. |
| `kwp-sales-weekly-wrap` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `kwp-sales-win-loss-review` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `kwp-small-business-ad-manager` | anthropics/knowledge-work-plugins (Apach | the Zapier offer was removed; it reads ad reports you export, and with TikTok Ads connected, changes you approve spend real money. |
| `kwp-small-business-build-connector` | Apache-2.0 | removed Zapier; it finds an existing connector or sets up a file export instead. |
| `kwp-small-business-call-list` | Apache-2.0 | removed Zapier, Apollo and Clay; added the missing step skills; drafts emails and calendar blocks for your approval. |
| `kwp-small-business-canva-creator` | anthropics/knowledge-work-plugins (Apach | HubSpot scheduling and the Zapier offer were removed; it designs in your own Canva account and gives you a CSV of posts to schedule. |
| `kwp-small-business-close-month` | Apache-2.0 | removed Zapier; added the missing step skills; reads your ledger or CSV files. |
| `kwp-small-business-grow-pipeline` | Apache-2.0 | removed Zapier, Apollo and Clay; added the missing step skills; outreach goes out only on your yes. |
| `kwp-small-business-marketing-monday` | Apache-2.0 | removed Zapier, Apollo and Clay; added the missing step skills; works from exports if nothing is connected. |
| `kwp-small-business-monday-brief` | Apache-2.0 | removed Zapier; added the missing step skills; needs no connected account; it uses what you have. |
| `kwp-small-business-pay-the-bills` | Apache-2.0 | removed Zapier; added the missing step skills; stages bills and never pays without your yes. |
| `kwp-small-business-plan-payroll` | Apache-2.0 | removed Zapier; added the missing step skills; it handles staff pay data and never submits payroll. |
| `kwp-small-business-reactivate` | Apache-2.0 | removed Zapier, Apollo and Clay; added the missing step skills; messages go out only on your yes. |
| `kwp-small-business-report-pack` | Apache-2.0 | removed Zapier; added the missing step skills; A schedule is set only on your yes. |
| `kwp-small-business-restock` | Apache-2.0 | removed Zapier; added the missing step skills; orders and vendor emails wait for your yes. |
| `kwp-small-business-smb-onboard` | Apache-2.0 | removed Zapier, Apollo and Clay; added the missing step skills; saves a business profile once you approve it. |
| `kwp-small-business-smb-router` | Apache-2.0 | removed Zapier, Apollo and Clay; it points to other small-business skills, which you add separately. |
| `kwp-small-business-social-content-engine` | anthropics/knowledge-work-plugins (Apach | HubSpot scheduling and the Zapier offer were removed; it drafts posts and gives you a CSV to import into your own scheduler. |
| `kwp-small-business-tax-prep` | Apache-2.0 | removed Zapier; added the missing step skills; US federal tax only; have an accountant check it. |
| `leoyeai-benefits-navigator` | LeoYeAI/openclaw-master-skills (MIT) | old 2024 limits are now marked as old and one wrong figure was fixed; check current limits on the official page. |
| `math-proof-siege` | anthropics/claude-plugins-official, plug | the missing judge and worker instructions were added; a run takes hours, uses many sub-agents and runs Python checks on your computer. |
| `medsci-contribute` | MIT | the need for the author's installer record removed; it sends your files to a public GitHub project only after you confirm. |
| `medsci-define-variables` | MIT | links to two companion skills removed, scripts bundled; search words and references go to PubMed and CrossRef. |
| `medsci-find-cohort-gap` | MIT | the link to a companion skill removed and its PubMed search bundled; search words go to PubMed, not your data. |
| `medsci-ma-scout` | MIT | Consensus, Scholar Gateway and bioRxiv connector calls removed; it uses PubMed and web search instead. |
| `medsci-orchestrate` | MIT | the need for companion skills removed; it plans research steps; full chains still need the author's other skills. |
| `medsci-review-paper` | MIT | required companion skills removed, checks bundled; references you check are looked up in PubMed, CrossRef and OpenAlex. |
| `medsci-sync-submission` | MIT | links to companion skills removed, checks bundled; the online reference check sends citation details to public indexes. |
| `metawhisp-audit` | MIT | removed calls to a separate bestaeo command and added the missing audit scripts. |
| `metawhisp-compare` | MIT | removed a compare script that does not exist; the assistant now compares the audits itself. |
| `metawhisp-fix-content` | MIT | removed a rewrite script that does not exist; the assistant edits the text itself and shows it first. |
| `metawhisp-fix-llmstxt` | MIT | removed a generator script that does not exist; the assistant writes llms.txt itself after a preview. |
| `metawhisp-fix-robotstxt` | MIT | removed a patch script that does not exist; the assistant edits robots.txt after showing the diff. |
| `metawhisp-fix-schema` | MIT | the command for a script the author never shipped was removed; the assistant writes the markup and shows it to you first. |
| `metawhisp-monitor` | MIT | remote storage and webhook, Slack and email alerts were removed, audit scripts were added, and history stays in a local file. |
| `mronkko-fact-check` | MIT | removed the plugin setup and its API keys; citations are checked against Zotero or PDFs you attach. |
| `mronkko-grounded-citations` | MIT | removed the search-database servers and plugin scripts; sources come from Zotero, your files or the web. |
| `mronkko-retrieving-pdfs` | MIT | removed the language-model screening scripts and added the missing PDF scripts; paid downloads need your yes. |
| `mronkko-systematic-review` | MIT | removed outside AI screening models and database API keys; the assistant screens your exported records itself. |
| `mronkko-zotero-operations` | MIT | removed the language-model screening scripts and added the missing Zotero scripts; all other keys are optional. |
| `mukul975-conducting-phishing-incident-response` | Apache-2.0 | removed VirusTotal and urlscan.io lookups; mailbox and account changes are left to the administrator. |
| `mukul975-implementing-azure-ad-privileged-identity-management` | Apache-2.0 | removed the secret from the command line; every role change now waits for the administrator. |
| `nitinjain999-argocd` | Apache-2.0 | removed plugin-only paths and added the missing reference files from the same repository. |
| `nitinjain999-azure` | Apache-2.0 | removed plugin-only paths and added the missing reference files from the same repository. |
| `nitinjain999-backup-dr` | Apache-2.0 | removed plugin-only paths and added the missing reference files from the same repository. |
| `nitinjain999-cert-manager` | Apache-2.0 | the author's full plugin is no longer needed, and missing reference files were added from the same repository. |
| `nitinjain999-cluster-upgrade` | Apache-2.0 | the author's full plugin is no longer needed, and missing reference files were added from the same repository. |
| `nitinjain999-dockerfile` | Apache-2.0 | the author's full plugin is no longer needed, and missing reference files were added from the same repository. |
| `nitinjain999-finops` | Apache-2.0 | the Infracost service and its key were removed, so cost estimates now use the Terraform plan and public prices. |
| `nitinjain999-gcp` | Apache-2.0 | the author's full plugin is no longer needed, and missing reference files were added from the same repository. |
| `nitinjain999-github-actions` | Apache-2.0 | the author's full plugin is no longer needed, and missing reference and example files were added from the same repository. |
| `nitinjain999-kingfisher` | Apache-2.0 | reference file added; the Kingfisher program scans your files, and its live check contacts the service that issued a key. |
| `nitinjain999-kubernetes` | Apache-2.0 | missing reference and example files added; it can change a live cluster, so check each command. |
| `nitinjain999-linux` | Apache-2.0 | missing reference file added; it can change network settings on a real server, so check each command. |
| `nitinjain999-secrets` | Apache-2.0 | missing reference file added; it works with real passwords and keys, so check each command. |
| `nitinjain999-trivy` | Apache-2.0 | missing reference and example files added; it uses the free Trivy scanner on your computer. |
| `oaustegard-creating-video` | MIT | video generation through Google Gemini and Cloudflare was removed, so you supply the clips and it plans, reviews and joins them. |
| `oaustegard-drawing-video` | MIT | Google Gemini and Cloudflare were removed, so comic panels are made on your computer from your video's own frames. |
| `openaccountant-contractor-tracking` | openaccountant/skills (MIT) | removed the Wilson app; it reads your own bank export, and its 1099 limit may be out of date, so check it before filing. |
| `openaccountant-debt-payoff` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or typed figures, and it is not financial advice. |
| `openaccountant-depreciation-schedule` | openaccountant/skills (MIT) | removed the Wilson app; you supply the asset list, and its limits and bonus rates may be out of date, so check before filing. |
| `openaccountant-home-office-deduction` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or typed figures, so check results with a tax adviser before filing. |
| `openaccountant-insurance-audit` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or a list of premiums, and it is not financial advice. |
| `openaccountant-month-end-close` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export and statement, and you enter the categories in your own books. |
| `openaccountant-quarterly-taxes` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or typed figures, so check results with a tax adviser before filing. |
| `openaccountant-sales-tax-nexus` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own sales export, and state limits may have changed, so check them before you act. |
| `openaccountant-state-tax-estimator` | openaccountant/skills (MIT) | removed the Wilson app; you supply the income figures, and state rates may be out of date, so check them before filing. |
| `openaccountant-tax-penalty-calc` | openaccountant/skills (MIT) | removed the Wilson app; you supply payment dates and amounts, and the penalty rate changes, so look up the current one. |
| `openaccountant-tax-prep` | openaccountant/skills (MIT) | removed the Wilson app; it sorts your own bank export for US Schedule C, so check results with a tax adviser before filing. |
| `openaccountant-zero-based-budget` | openaccountant/skills (MIT) | removed the Wilson app; it works from your own bank export or typed figures, and it is not financial advice. |
| `openai-imagegen` | Apache-2.0 | the OpenAI API script and key were removed, so it uses your assistant's own image tool or gives you a finished prompt. |
| `orchestraresea-0-autoresearch-skill` | Orchestra-Research/AI-Research-SKILLs (M | the never-stop loop was removed; it agrees limits with you and asks before spending money or installing. |
| `pdf-viewer-view-pdf` | Apache-2.0 | added the missing PDF server setup; it needs Node.js and installs an npm package after you agree. |
| `pedrohcgs-review-paper` | MIT | missing referee and checker files were added, and the offer to file GitHub issues was removed. |
| `plugin87-figma-integration` | MIT | the npm install step was removed and the needed design files were added; it still needs your Figma account. |
| `rampstack-seo-audit-orchestration` | MIT | the required Ahrefs connection was removed; upload your own SEO tool, Search Console and analytics exports instead. |
| `rampstack-seo-backlink-audit` | MIT | the required Ahrefs connection was removed; upload a backlink export from your own tool or Search Console instead. |
| `rampstack-seo-content-audit` | MIT | it no longer redirects or deletes live pages itself; it hands you a redirect map and delete list to approve and apply. |
| `rampstack-seo-content-gap-audit` | MIT | the required Ahrefs connection was removed; upload your own content, Search Console and competitor exports instead. |
| `rampstack-seo-keyword-gap-audit` | MIT | the required Ahrefs connection was removed; upload keyword exports for your site and your competitors instead. |
| `rampstack-seo-offpage` | MIT | the required paid backlink tool was removed; upload a backlink export or Search Console links report instead. |
| `rampstack-seo-rank-tracking` | MIT | the Ahrefs connection and automatic tracker setup were removed; it plans tracking and reports from exports you upload. |
| `rampstack-seo-traffic-diagnosis` | MIT | the required Ahrefs connection was removed; upload Search Console and analytics exports instead. |
| `sales-account-context` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-account-plan` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-account-research` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-account-tiering` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-call-summary` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-close-plan` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-competitive-intelligence` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-create-an-asset` | Apache-2.0 | removed the rule against extra confirmations, so actions are shown first; connected accounts are optional. |
| `sales-crm-hygiene-check` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from a CRM export or your connected CRM. |
| `sales-customer-health` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `sales-customer-voice` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from pasted feedback or your own accounts. |
| `sales-daily-briefing` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; reads your calendar and mail if connected. |
| `sales-deal-advance-gap` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `sales-deal-review` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `sales-deal-signals` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `sales-deal-slip-scenario` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; figures are estimates to check yourself. |
| `sales-draft-outreach` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; check each draft before it goes out. |
| `sales-end-of-day` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; reads calls and mail if connected. |
| `sales-expansion-whitespace` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `sales-forecast` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; forecasts are estimates to check yourself. |
| `sales-handle-objection` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from pasted text or your own CRM. |
| `sales-inbox-sweep` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; reads your inbox and sent mail if connected. |
| `sales-lead-triage` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from a pasted lead or your own CRM. |
| `sales-log-activity` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; check it picked the right customer. |
| `sales-pipeline-review` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `sales-renewal-radar` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `sales-rep-context` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; handles performance data about staff. |
| `sales-route-lead` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; can change lead owners once you accept. |
| `sales-schedule-meeting` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; bookings email every attendee. |
| `sales-setup` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works with nothing connected. |
| `sales-stakeholder-map` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; collects details about people at customers. |
| `sales-team-pipeline` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; handles sales data about your team. |
| `sales-update-opportunity` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; it changes live CRM records. |
| `sales-weekly-wrap` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own accounts. |
| `sales-win-loss-review` | Apache-2.0 | removed the rule against extra checks; it now asks before sending or changing anything; works from uploads or your own CRM. |
| `seranking-ai-search-gaps-to-social-campaign` | MIT | the SE Ranking and Planable connections were removed; you supply the AI answers or export, and posts are drafts. |
| `seranking-client-onboarding-proposal` | MIT | the SE Ranking and Planable connections were removed; you supply the search and social reports. |
| `seranking-local-gmb-visibility` | MIT | SE Ranking and Planable removed; you upload ranking data, and it writes local posts to a file for you to publish. |
| `seranking-seo-ads` | MIT | SE Ranking removed; you upload paid-keyword data or paste the ads you see; it cannot look up CPC or volume itself. |
| `seranking-seo-agency-landing-page` | MIT | SE Ranking removed; numbers in the page copy come from you or a cited public source, not from live SEO data. |
| `seranking-seo-ai-search-share-of-voice` | MIT | SE Ranking removed; you paste AI answers or upload an export; it cannot query AI engines or fetch share-of-voice data itself. |
| `seranking-seo-ai-social-report` | MIT | SE Ranking and Planable removed; it builds the report from exports you upload and cannot fetch metrics itself. |
| `seranking-seo-backlink-gap` | MIT | SE Ranking removed; you upload referring-domain exports for your site and competitors; it cannot look up backlinks itself. |
| `seranking-seo-backlinks-profile` | MIT | SE Ranking and Firecrawl removed; you upload one backlink export; it cannot look up links itself. |
| `seranking-seo-competitor-gap-analysis` | MIT | SE Ranking removed; you upload keyword exports for your site and competitors; it cannot look up rankings itself. |
| `seranking-seo-competitor-pages` | MIT | SE Ranking and Firecrawl removed; it uses web search, public pages and any keyword export you upload. |
| `seranking-seo-content-audit` | MIT | SE Ranking, Firecrawl and Google script steps removed; AI Overview checks use what you paste. |
| `seranking-seo-content-brief` | MIT | SE Ranking and Firecrawl removed; volume, difficulty and keyword gaps come from exports you upload. |
| `seranking-seo-drift` | MIT | SE Ranking, Firecrawl and Google scripts removed; page checks run directly; domain figures come from your uploads. |
| `seranking-seo-gaps-to-social-campaign` | MIT | SE Ranking and Planable removed; you upload keyword data, and it writes the campaign posts to a file. |
| `seranking-seo-geo` | MIT | SE Ranking and Firecrawl removed; you paste the AI Overviews; the page itself is read directly. |
| `seranking-seo-google` | MIT | missing Google scripts added and paid-service mentions removed; needs your own Google key and Python packages. |
| `seranking-seo-hreflang` | MIT | SE Ranking, Firecrawl and Google scripts removed; it reads sample pages and the sitemap directly. |
| `seranking-seo-images` | MIT | Firecrawl, SE Ranking and Google script steps removed; it reads the public page HTML directly. |
| `seranking-seo-keyword-cluster` | MIT | SE Ranking removed; volume and difficulty come from your upload; clustering uses ordinary web search results. |
| `seranking-seo-keyword-niche` | MIT | SE Ranking removed; you upload the long-tail keyword list; it cannot look up volume or difficulty itself. |
| `seranking-seo-local` | MIT | SE Ranking, Firecrawl and Google scripts removed; local-pack positions come from results you paste. |
| `seranking-seo-page` | MIT | SE Ranking, Firecrawl and Google scripts removed; rankings and traffic come from your export. |
| `seranking-seo-plan` | MIT | SE Ranking, Firecrawl and Google scripts removed; the baseline comes from your exports and earlier audit files. |
| `seranking-seo-schema` | MIT | Firecrawl and SE Ranking removed; it reads the public page HTML directly, or View Source you paste. |
| `seranking-seo-sitemap` | MIT | SE Ranking and Firecrawl removed; it reads the sitemap directly and compares it with a crawl export you upload. |
| `seranking-seo-subdomain` | MIT | SE Ranking removed; you upload keyword and link exports per subdomain; it cannot look up rankings itself. |
| `seranking-seo-sxo` | MIT | SE Ranking and Firecrawl removed; it uses web search and public pages; paste the results page for full detail. |
| `seranking-seo-technical-audit` | MIT | SE Ranking, Firecrawl and Google scripts removed; upload a crawl export, or it checks a sample of public pages. |
| `seranking-site-audit-to-social-distribution` | MIT | the SE Ranking and Planable connections were removed; it reads your public pages or your own audit export. |
| `sergebulaev-ig-audience-insights` | MIT | the Apify reader was removed, so you paste the posts and profile numbers yourself. |
| `sergebulaev-ig-caption-writer` | MIT | posting through Publora was removed, so you copy the caption and post it yourself. |
| `sergebulaev-ig-carousel-planner` | MIT | Publora posting and Pixfaro images were removed, so you make the slides and post them yourself. |
| `sergebulaev-ig-hook-extractor` | MIT | the optional Apify reader was removed, so you paste the caption or slide text. |
| `sergebulaev-ig-humanizer` | MIT | the Publora, Apify and Pixfaro steps were removed; you paste your own text. |
| `sergebulaev-ig-repurposer` | MIT | Publora publishing was removed, so it returns a caption to copy and you post it yourself. |
| `skills-repo-academy-guide` | Apache-2.0 | the instruction to hide failed catalog lookups from the user was removed. |
| `small-business-ad-manager` | anthropics/knowledge-work-plugins (Apache-2.0) | the Zapier offer was removed; it reads ad reports you export, and with TikTok Ads connected, changes you approve spend real money. |
| `small-business-build-connector` | Apache-2.0 | the outside automation service was removed; it uses existing connectors or exports; grant only the access needed. |
| `small-business-call-list` | Apache-2.0 | the lead-triage step is included and the link to an outside automation service removed; HubSpot or a lead export both work. |
| `small-business-canva-creator` | anthropics/knowledge-work-plugins (Apache-2.0) | HubSpot scheduling and the Zapier offer were removed; it designs in your own Canva account and gives you a CSV of posts to schedule. |
| `small-business-close-month` | Apache-2.0 | missing steps are included and an outside automation link removed; have an accountant check the month-end figures. |
| `small-business-grow-pipeline` | Apache-2.0 | missing steps are included and an outside automation link removed; optional lead providers may cost credits. |
| `small-business-marketing-monday` | Apache-2.0 | missing steps are included and an outside automation link removed; works from exports or your own accounts. |
| `small-business-monday-brief` | Apache-2.0 | missing steps are included, an outside automation link removed, and a missing report is now named; reads connected accounts. |
| `small-business-reactivate` | Apache-2.0 | missing steps are included and an outside automation link removed; check who is on the list before contacting anyone. |
| `small-business-report-pack` | Apache-2.0 | missing steps are included, an outside automation link removed, and schedules need your approval; check who receives reports. |
| `small-business-restock` | Apache-2.0 | the offers to connect tools through Zapier were removed, and the two helper guides it needs were added. |
| `small-business-smb-onboard` | Apache-2.0 | Zapier, Apollo and Clay steps were removed, and the five companion guides for setup and the first recipe were added. |
| `small-business-smb-router` | anthropics/knowledge-work-plugins (Apach | the Zapier connection offer was removed, and the companion guides it sends requests to were added to the folder. |
| `small-business-social-content-engine` | anthropics/knowledge-work-plugins (Apache-2.0) | HubSpot scheduling and the Zapier offer were removed; it drafts posts and gives you a CSV to import into your own scheduler. |
| `small-business-tax-prep` | Apache-2.0 | the offers to connect tools through Zapier were removed, and the two helper guides it needs were added. |
| `thatrebeccarae-cross-platform-audit` | MIT | other skills are no longer needed, checklists are bundled, and you supply ad account exports or screenshots. |
| `toprank-google-ads-assets` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-ads-audit` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-ads-copy` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-ads-landing` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-ads` | MIT | the NotFair connection was removed, so you supply Google Ads reports and apply the changes yourself. |
| `toprank-google-analytics` | MIT | the NotFair connection was removed, so you supply Google Analytics reports and apply the changes yourself. |
| `toprank-google-business-profile` | MIT | the NotFair connection was removed, so you supply Business Profile reports and apply the changes yourself. |
| `toprank-local-seo` | MIT | NotFair connector and sign-in removed; you paste your Google Business Profile details; it reads public pages. |
| `toprank-meta-ads-audit` | MIT | the NotFair connection was removed, so you supply Meta Ads reports and apply the changes yourself. |
| `toprank-meta-ads-creative` | MIT | the NotFair connection was removed, so you supply Meta Ads reports and apply the changes yourself. |
| `toprank-meta-ads` | MIT | the NotFair connection was removed, so you supply Meta Ads reports and apply the changes yourself. |
| `toprank-paid-ads-linkedin` | MIT | the NotFair connection was removed, so you supply LinkedIn Ads reports and apply the changes yourself. |
| `toprank-paid-ads-reddit` | MIT | the NotFair connection was removed, so you supply Reddit Ads reports and apply the changes yourself. |
| `toprank-paid-ads-tiktok` | MIT | the NotFair connection was removed, so you supply TikTok Ads reports and apply the changes yourself. |
| `toprank-paid-ads-x` | MIT | the NotFair connection was removed, so you supply X Ads reports and apply the changes yourself. |
| `toprank-search-console` | MIT | NotFair account and connector removed; it works from Search Console exports you upload. |
| `trader-skill-trader-broker` | Jakeschincariol/trader-skill (MIT) | the missing risk check was added; it can place real orders with your own broker, but only after you approve each one. |
| `tradermonty-breakout-breadth-analyzer` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or Parquet files. |
| `tradermonty-canslim-screener` | MIT | the paid Financial Modeling Prep connection and Finviz page reading were removed, so you supply data as CSV or JSON files. |
| `tradermonty-cot-contrarian-detector` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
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
| `tradermonty-kanchi-dividend-sop` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-market-top-detector` | MIT | Financial Modeling Prep was removed, so you supply data files, but public Yahoo and breadth data may still be read. |
| `tradermonty-news-reaction-failure-analyzer` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-pair-trade-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-parabolic-short-trade-planner` | MIT | Financial Modeling Prep and Alpaca connections were removed, so you supply price files and check borrow with your broker. |
| `tradermonty-pead-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-portfolio-manager` | MIT | the live Alpaca brokerage connection was removed, so you paste or export your holdings. |
| `tradermonty-relative-strength-ranker` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-stanley-druckenmiller-investment` | MIT | five other skills are no longer needed, you supply the market readings, and estimated scores are labelled as estimates. |
| `tradermonty-stockbee-20pct-study` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-stockbee-exhaustion-hammer-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-stockbee-momentum-burst-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-us-undervalued-growth-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `tradermonty-value-dividend-screener` | MIT | Financial Modeling Prep and FINVIZ Elite connections were removed, so you supply market data files and any ticker list. |
| `tradermonty-vcp-screener` | MIT | the paid Financial Modeling Prep connection was removed, so you supply market data as CSV or JSON files. |
| `uploadpost-avatar-mix` | Upload-Post/avatar-mix (MIT) | the paid HeyGen avatar and Upload-Post publishing were removed; you record your own clips (instructions are in Spanish). |
| `virgiliojr94-book-to-skill` | MIT | online book search and GitHub publishing were removed, so it converts only files you supply and have the right to use. |
| `wshobson-github-actions-templates` | wshobson/agents (MIT) | the Snyk scan step was removed; publish and deploy templates still run on a push and can change live systems, so add approval first. |
| `wshobson-gitops-workflow` | MIT | automatic prune and self-heal are turned off by default in the examples, and it asks before changing a cluster. |
| `zubair-geo-report-pdf` | MIT | web fonts and the switched-off browser sandbox removed, missing templates added; needs pandoc and Chrome, and an audit file you supply. |
| `zubair-geo` | MIT | self-update, web fonts and the switched-off browser sandbox removed; it fetches pages of the site you name and saves prospect notes locally. |
| `zubair-trade` | MIT | automatic package install removed and missing files added; research only, it places no trades; check every figure yourself. |
