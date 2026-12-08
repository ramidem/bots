# Marketplace skills

A catalog of the skills on the Grok Bot marketplace, so the user can install the ones needed as the work comes up. Not all of these are installed.

OpenBot: add your skills here too, in the same format.

- Count: 2803 skills in 333 plugins. The marketplace has no skills listing of its own: skills ship inside plugins, and each plugin page lists its skills.
- Skills have no page of their own, so `url` is the plugin page that lists the skill. Install the plugin to get its skills.
- `name` and `description` are as the plugin page shows them. The page cuts long descriptions with an ellipsis; they are kept that way.
- Entries are grouped by plugin, in the page's order. Only plugins that include skills are listed; plugins that are only connectors are left out.
- Similar skills are grouped after the list.

## Skills

### 1inch

name: 1inch aqua
description: Read 1inch Aqua shared-liquidity analytics (maker TVL, fees, APY, strategies, activity, volume) via the MCP `aqua` tool. Use for Aqua strategy questions; prefer aqua over raw product_api.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch debug
description: Look up organization-scoped 1inch API request logs by request-id or time window via the MCP `debug` tool. Use when troubleshooting failed or unexpected API responses for the authenticated org.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch infrastructure
description: Call Web3 JSON-RPC, broadcast transactions via the Transaction Gateway, and resolve ENS/domains through the 1inch MCP `product_api` tool.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch market data
description: Fetch spot token prices, gas prices, and price charts via the 1inch MCP `product_api` tool. Use when the user asks for token price, USD price, gas price, or candle/chart data.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch MCP server
description: Connect to the 1inch MCP server for documentation search, SDK examples, token swaps, limit orders, authenticated product API access, WalletConnect, Aqua analytics, and (when registered) org-scoped…
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch orderbook
description: Build, sign, create, list, and cancel limit orders via the 1inch MCP `orderbook` tool (Limit Order Protocol v4.1). Use when the user wants buy/sell at a target price, maker orders, or partial fills.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch swap
description: Quote and execute token swaps via the 1inch MCP `swap` tool: Classic (DEX aggregation), Fusion (gasless intent), and Fusion+/cross-chain.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch wallet data
description: Query portfolio value/P&L, wallet balances, transaction history, NFTs, and token metadata via the 1inch MCP `product_api` tool.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---
name: 1inch walletconnect
description: Pair an EVM or Solana wallet via WalletConnect (non-custodial) using the 1inch MCP `walletconnect` tool, then sign messages or send transactions.
url: https://grok.com/marketplace/plugins/1inch/1inch-mcp
---

### 1Password Developer Tools

name: 1password environments
description: Manage 1Password Developer Environments via the bundled MCP server.
url: https://grok.com/marketplace/plugins/1password/1password
---

### 21st.dev

name: 21st UI
description: Find, install, and generate UI with 21st.dev.
url: https://grok.com/marketplace/plugins/21st-dev/21st
---

### Aave

name: Account activity
description: An Aave account's history — past supplies, borrows, repays, withdrawals and collateral changes, and how net worth or health factor moved over time — for "transaction history", "how has my position…
url: https://grok.com/marketplace/plugins/aave/aave-mcp
---
name: Deleverage
description: Reduce the risk on an Aave position — "reduce my risk", "unwind", "get my health factor up", "I'm close to liquidation" — by comparing the routes (repay, repay from collateral, add collateral) on the…
url: https://grok.com/marketplace/plugins/aave/aave-mcp
---
name: Safe transactions
description: Prepare an Aave state change — supply, borrow, withdraw, repay, or any other prepare_* action — when asked to supply/borrow/repay/withdraw, close or adjust a position, or build an Aave transaction.
url: https://grok.com/marketplace/plugins/aave/aave-mcp
---
name: Tx confirmation
description: Confirm what an Aave transaction did after the user signed it — "did it go through", "was my supply processed", "check my transaction" — by reading the position it left behind and comparing with what…
url: https://grok.com/marketplace/plugins/aave/aave-mcp
---
name: Yield analysis
description: Compare Aave yields and rates — best APY for an asset, rates across chains or between V3 and V4, APY history and stability, GHO savings (sGHO) — before recommending where to supply or borrow.
url: https://grok.com/marketplace/plugins/aave/aave-mcp
---

### ActiveCampaign

name: Automation builder
description: Design, troubleshoot, and optimize marketing automations. Use when the user wants to build workflows, set up triggers, create drip sequences, or debug why an automation isn't working.
url: https://grok.com/marketplace/plugins/activecampaign/activecampaign
---
name: Campaign strategist
description: Plan, generate, edit, and troubleshoot email campaigns.
url: https://grok.com/marketplace/plugins/activecampaign/activecampaign
---
name: Contact operations
description: Manage contacts, lists, tags, segments, and custom fields. Use when the user wants to organize contacts, perform bulk operations, clean up data, or understand segmentation strategy.
url: https://grok.com/marketplace/plugins/activecampaign/activecampaign
---
name: Deals crm
description: Manage the sales CRM in ActiveCampaign — deals, pipelines, stages, deal notes, owner assignment, and custom objects.
url: https://grok.com/marketplace/plugins/activecampaign/activecampaign
---
name: Deliverability advisor
description: Diagnose and fix email deliverability issues. Use when the user mentions emails going to spam, high bounce rates, domain authentication (SPF/DKIM/DMARC), or sender reputation problems.
url: https://grok.com/marketplace/plugins/activecampaign/activecampaign
---
name: Reporting analyst
description: Analyze campaign performance, automation results, email metrics, and engagement trends. Use when the user asks about how campaigns performed, wants reports, or asks about marketing analytics.
url: https://grok.com/marketplace/plugins/activecampaign/activecampaign
---

### Adapter

name: Adapter mind
description: Read from and write to the user's Adapter workspace via the "adapter" MCP server.
url: https://grok.com/marketplace/plugins/adapter/adapter-mind
---

### Adaption

name: Adaption dataset
description: Import, process, and transform datasets using Adaption MCP. Use when importing datasets, running adaptation, augmenting, translating, localizing, or combining datasets.
url: https://grok.com/marketplace/plugins/adaption/adaption
---
name: Adaption invent
description: Generate synthetic datasets using Adaption's Invent-a-Dataset.
url: https://grok.com/marketplace/plugins/adaption/adaption
---
name: Adaption training
description: Launch and monitor AutoScientist training runs using Adaption MCP. Use when fine-tuning models, checking training progress, or getting hyperparameter recommendations.
url: https://grok.com/marketplace/plugins/adaption/adaption
---

### Adobe Developer App Builder

name: Appbuilder action scaffolder
description: Create, implement, deploy, and debug Adobe Runtime actions with consistent layout, validation, and error handling.
url: https://grok.com/marketplace/plugins/adobe/app-builder
---
name: Appbuilder cicd pipeline
description: Set up CI/CD pipelines for Adobe App Builder projects.
url: https://grok.com/marketplace/plugins/adobe/app-builder
---
name: Appbuilder e2e testing
description: Use this skill whenever the user wants browser-based end-to-end tests for an Adobe App Builder application.
url: https://grok.com/marketplace/plugins/adobe/app-builder
---
name: Appbuilder project init
description: Initialize an Adobe App Builder project end-to-end without Developer Console UI clicks.
url: https://grok.com/marketplace/plugins/adobe/app-builder
---
name: Appbuilder testing
description: Generate and run tests for Adobe App Builder actions and UI components.
url: https://grok.com/marketplace/plugins/adobe/app-builder
---
name: Appbuilder UI scaffolder
description: Generate React Spectrum UI components for Adobe Experience Cloud Shell SPAs and AEM UI Extensions.
url: https://grok.com/marketplace/plugins/adobe/app-builder
---

### Adspirer

name: Adspirer agent
description: Paid-media advertising agent behavior for Adspirer — create, analyze, and optimize ad campaigns across Google Ads, Meta, TikTok, LinkedIn, Amazon, and ChatGPT Ads.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer amazon ads
description: Create and manage Amazon Ads through Adspirer — Sponsored Products, Sponsored Brands, and Sponsored Display, with ASIN targeting, search-term reports, ACoS, and bid optimization.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer chatgpt ads
description: Create and manage ChatGPT Ads (OpenAI Ads) through Adspirer — ads that appear inside ChatGPT responses.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer creative
description: Write and refresh ad creative with Adspirer — headlines, descriptions, primary text, and ad copy for Google, Meta, TikTok, LinkedIn, and Amazon, plus diagnosing and fixing creative fatigue when CTR…
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer docs
description: Answer questions about Adspirer itself — pricing, plans, quota and tool-call limits, what Adspirer can do, connecting an ad account, supported platforms and AI clients, security, and troubleshooting.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer google ads
description: Create and manage Google Ads campaigns through Adspirer — Search, Performance Max, Demand Gen, YouTube, and Display.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer launch
description: Plan and launch a new ad campaign with Adspirer — start, create, set up, or launch campaigns on one or several platforms, choose which channel fits the goal, and split a budget across channels.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer linkedin ads
description: Create and manage LinkedIn Ads through Adspirer — sponsored content, single image, video, carousel, text ads, and lead-gen forms with B2B job-title, company, and industry targeting.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer MCP
description: How to call the Adspirer MCP hub correctly — the router two-step (action "list_tools" then action "execute" with tool_name), the direct tools search_tools and get_tool_schema, per-platform account…
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer meta ads
description: Create and manage Meta Ads (Facebook and Instagram) through Adspirer — image, video, carousel, and lead-gen campaigns, ad sets, audiences, pixels, and creative fatigue.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer optimize
description: Find and fix wasted ad spend with Adspirer — cut spend that isn't converting, add negative keywords, exclude audiences and placements, reallocate budget to what works, and check whether campaigns are…
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer performance review
description: Review ad performance across platforms with Adspirer — how are my ads doing, weekly or monthly reports, a cross-channel scorecard, CPA, ROAS, CTR, spend trends, and auditing whether conversion…
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer setup
description: Set up your brand workspace — connect to Adspirer, scan brand docs, pull campaign data, and create BRAND.md. Use on first time in a new brand folder, or when the user wants to refresh brand context.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---
name: Adspirer tiktok ads
description: Create and manage TikTok Ads through Adspirer — in-feed video, Spark Ads, carousel, app promotion, and conversions campaigns.
url: https://grok.com/marketplace/plugins/adspirer/adspirer
---

### Adspirer Marketing Analytics

name: Adspirer analytics attribution
description: Diagnose attribution and the conversion funnel across channels — where conversions are credited, where the funnel drops and why ads may not convert.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics competitor research
description: Find wasted ad spend and research the ads competitors are running from public ad libraries.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics conversion tracking
description: Audit and grade conversion tracking across Google, Meta, LinkedIn and other channels plus GA4, Tag Manager and the Meta Pixel.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics cross channel
description: Build blended cross-platform ad reports — spend, clicks, conversions, CPA, ROAS and trends by channel across Google, Meta, TikTok, LinkedIn, Amazon, Microsoft, ChatGPT and Walmart Ads.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics platform reports
description: Report one ad platform in depth — Google, Meta, TikTok, LinkedIn, Amazon, Microsoft (Bing), ChatGPT or Walmart Ads — at campaign, ad group, ad, keyword, search-term, audience or product level.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics product help
description: Answer questions about Adspirer Marketing Analytics itself — supported platforms, pricing, plans, usage quota, connections and troubleshooting — from current documentation.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics setup
description: Connect and choose the ad accounts, GA4 properties, Search Console sites and Tag Manager containers to report on.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics strategy
description: Plan a read-only marketing-analytics answer and route it to the right Analytics skill.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics tools
description: Call the read-only Adspirer Marketing Analytics MCP tools correctly: pick the platform router, discover operations, fetch the live schema and execute.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---
name: Adspirer analytics web analytics
description: Read Google Analytics 4, Google Search Console and Google Tag Manager — traffic, key events, organic queries and pages, URL inspection and tag configuration.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-marketing-analytics
---

### Adspirer Retail Ads

name: Adspirer retail ads ad creative
description: Develop Amazon and Walmart advertising copy and asset plans using product evidence, platform formats and user-approved uploads or changes.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads amazon
description: Manage Amazon Sponsored Products, Sponsored Brands and Sponsored Display using the Retail endpoint, with profile-aware research, reporting and approved changes.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads campaign launch
description: Plan and build paused Amazon and Walmart advertising campaigns with approved products, targeting, budgets and verified resources.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads keyword research
description: Research retail keywords, ASINs, shopper demand, competitive products and targeting opportunities for Amazon and Walmart.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads optimization
description: Find wasted retail ad spend and propose Amazon or Walmart bid, targeting and budget improvements with explicit approval and readback.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads performance
description: Review Amazon and Walmart spend, attributed sales, ACoS, ROAS, item performance and budget pacing without changing campaigns.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads product help
description: Answer Adspirer product, pricing, connection, quota and troubleshooting questions from current documentation, scoped to Amazon and Walmart.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads setup
description: Connect Amazon Ads and Walmart Connect accounts and optionally establish an approved retail brand workspace.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads strategy
description: Coordinate Amazon and Walmart retail-media planning, research, reporting, campaign creation and approved optimization.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads tools
description: Discover and call Amazon Ads and Walmart Connect tools through Adspirer Retail Ads. Use before retail tool calls to select the correct router and live schema.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---
name: Adspirer retail ads walmart
description: Manage Walmart Connect advertising, keyword and item performance, catalog insights, placements and approved campaign or asset changes.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-retail-ads
---

### Adspirer Search Ads

name: Adspirer search agent
description: Coordinate Google and Microsoft paid-search tasks, preserve brand context, and route to focused Adspirer skills with approval before changes.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search campaigns
description: Plan and create user-approved paused Google Ads or Microsoft Advertising campaigns from research.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search competitors
description: Research public competitor ads and messaging for user-supplied domains through Adspirer Search Ads.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search creative
description: Write and refresh Google and Microsoft search-ad copy, using brand evidence, supported formats, and approval-controlled updates.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search docs
description: Answer questions about Adspirer itself — pricing, plans, quota and tool-call limits, what Adspirer can do, connecting an ad account, supported platforms and AI clients, security, and troubleshooting.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search google ads
description: Create and manage Google Ads campaigns through Adspirer — Search, Performance Max, Demand Gen, YouTube, and Display.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search google analytics
description: Analyze GA4 acquisition, landing pages, and conversion events for paid-search decisions using authorized Google Analytics properties.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search google search console
description: Research organic queries and landing-page search performance to inform paid-search planning with Google Search Console.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search google tag manager
description: Inspect Google Tag Manager tracking configuration and plan approved measurement fixes for search advertising.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search keywords
description: Research paid-search keyword opportunities, intent, match types, and negative-keyword candidates for Google Ads.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search MCP
description: Discover and safely use the Adspirer Search Ads MCP tools. Load before any tool call through this plugin.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search measurement
description: Audit search-ad conversion tracking and investigate performance using available Google Analytics, Search Console, and Tag Manager tools.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search microsoft ads
description: Plan and manage Microsoft Advertising and Bing Ads campaigns through Adspirer's Search Ads connector.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search optimize
description: Analyze Google paid-search waste and budget pacing, inspect Microsoft campaigns, and apply only explicitly approved changes.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search performance review
description: Read-only Google Ads reporting and Microsoft account inspection, scorecards, conversion checks, and evidence-backed recommendations.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---
name: Adspirer search setup
description: Connect Google or Microsoft and optionally build a preserved, user-approved brand workspace from relevant files and live account data.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-search-ads
---

### Adspirer Social Ads

name: Adspirer connect ad accounts
description: Connect Meta and TikTok ad accounts to Adspirer and check connection status. Use for account setup, reconnection, or an optional user-requested brand workspace.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer meta ads
description: Create, analyze, and optimize Meta Ads for Facebook and Instagram through Adspirer Social Ads. Use for campaigns, ad sets, audiences, pixels, creative, and performance with approval before changes.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer paid social
description: Plan and coordinate Meta and TikTok advertising through Adspirer. Use for paid-social strategy, campaign planning, or tasks spanning reporting, creative, and optimization.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer product help
description: Answer Adspirer pricing, plan, setup, and troubleshooting questions using current official documentation. Distinguish product capabilities from this connector's Meta and TikTok tools.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer social ad creative
description: Write and refresh Meta and TikTok ad creative through Adspirer. Use for ad copy, creative concepts, fatigue analysis, and proposed tests based on brand and performance evidence.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer social ads optimization
description: Find wasted Meta and TikTok spend and improve budget pacing through Adspirer. Use for paid-social optimization recommendations and user-approved changes.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer social ads performance
description: Analyze Meta and TikTok campaign performance through Adspirer. Use for read-only spend, CPA, ROAS, CTR, pacing, and period comparisons with attribution and tracking checks.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer social ads tools
description: Discover and call Meta and TikTok advertising tools through the Adspirer Social Ads connection. Use before tool calls to check schemas, choose read or write operations, and handle errors.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer social campaign launch
description: Plan and create Meta and TikTok campaigns through Adspirer. Use for new paid-social campaign builds with approved budgets, targeting, creative, paused creation, and readback.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer social competitor research
description: Research competitor social ads through Adspirer. Use for public Meta and TikTok creative, offers, and messaging from user-supplied domains, subject to source coverage.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer social conversion analysis
description: Diagnose Meta and TikTok conversion problems through Adspirer. Use for paid-social funnel analysis, tracking gaps, and traffic that does not convert, using available evidence.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---
name: Adspirer tiktok ads
description: Create, analyze, and optimize TikTok Ads through Adspirer Social Ads. Use for campaigns, Spark Ads, ad groups, pixels, budgets, and performance; discover supported formats before building.
url: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
---

### Agent Compatibility

name: Check agent compatibility
description: Run the full repository compatibility pass: scanner score, startup path, validation loop, and docs reliability.
url: https://grok.com/marketplace/plugins/cursor/agent-compatibility
---

### Aikido

name: Aikido issues
description: List, count, summarize, or triage security issues from the Aikido security feed.
url: https://grok.com/marketplace/plugins/aikido/aikido-cursor-plugin
---
name: Scan
description: Runs an Aikido security scan on generated, added, or modified code files to detect SAST vulnerabilities and exposed secrets.
url: https://grok.com/marketplace/plugins/aikido/aikido-cursor-plugin
---
name: Setup
description: Configures the Aikido plugin by signing the user in through the MCP login tool and verifying the MCP server.
url: https://grok.com/marketplace/plugins/aikido/aikido-cursor-plugin
---

### Airtable

name: Agent activity log
description: Scaffold and operate an opt-in `Agent activity log` table that records what the agent did, decided, and got blocked on across a long-running or multi-session Airtable workflow.
url: https://grok.com/marketplace/plugins/airtable/airtable
---
name: Airtable CLI
description: Lists bases, reads and writes records, manages tables and fields, filters and searches data in Airtable via the `airtable-mcp` CLI.
url: https://grok.com/marketplace/plugins/airtable/airtable
---
name: Airtable filters
description: Builds Airtable filters parameters for the MCP tools that list or display records — field-type-aware comparison operators, choice and collaborator IDs, date ranges, and nested AND/OR logic.
url: https://grok.com/marketplace/plugins/airtable/airtable
---
name: Airtable overview
description: Explains what Airtable is and how data is structured — bases, tables, fields, records, views, automations, and interfaces. Use when you need context about the Airtable data model.
url: https://grok.com/marketplace/plugins/airtable/airtable
---
name: Marketing ops
description: Set up and run Airtable-based marketing operations workflows — request intake, campaign orchestration, creative production, content calendars, brand and compliance review, events, localization,…
url: https://grok.com/marketplace/plugins/airtable/airtable
---
name: Product ops
description: Set up and run Airtable-based product operations workflows — roadmap management, customer feedback synthesis, launch coordination, OKR cascading, sprint planning, release tracking.
url: https://grok.com/marketplace/plugins/airtable/airtable
---
name: Sales ops
description: Set up and run Airtable-based sales operations and CRM workflows — pipeline management, account and renewal management, deal desk, RFP / tender pipelines, partner CRMs, sales forecasting, vertical…
url: https://grok.com/marketplace/plugins/airtable/airtable
---
name: Show airtable link
description: Provides a clickable Airtable link whenever the agent has touched user-visible Airtable content.
url: https://grok.com/marketplace/plugins/airtable/airtable
---

### Airwallex

name: Awx best practices
description: Fallback Airwallex skill — works with the Airwallex CLI or the Airwallex MCP server.
url: https://grok.com/marketplace/plugins/airwallex/airwallex-agentos
---
name: Beneficiary creation
description: Extract bank details from supplier invoices or documents, validate per-country requirements, and create beneficiaries in Airwallex.
url: https://grok.com/marketplace/plugins/airwallex/airwallex-agentos
---
name: Card provisioning
description: Provision virtual or physical corporate cards in Airwallex Issuing — create cardholders, issue cards with spend limits, and manage card spending.
url: https://grok.com/marketplace/plugins/airwallex/airwallex-agentos
---
name: Contract to billing
description: Extract billing details from purchase orders, contracts, or quotes, then set up Airwallex Billing by creating invoices and/or subscriptions — matching existing customers, products, and prices to…
url: https://grok.com/marketplace/plugins/airwallex/airwallex-agentos
---
name: Manage cashflow
description: Multi-currency cash management — balances, receivables, obligations, FX exposure, runway, rebalancing, and indicative FX rates.
url: https://grok.com/marketplace/plugins/airwallex/airwallex-agentos
---

### Allo

name: Allo
description: Run the Allo business phone system from Grok Build or Grok.
url: https://grok.com/marketplace/plugins/allo/allo
---
name: Allo analytics
description: Team and outbound phone performance from Allo.
url: https://grok.com/marketplace/plugins/allo/allo
---
name: Allo call flow
description: Design or edit Allo inbound call flows (IVR / phone menu / ring rules).
url: https://grok.com/marketplace/plugins/allo/allo
---
name: Allo receptionist
description: Configure and operate the Allo AI receptionist that answers inbound calls.
url: https://grok.com/marketplace/plugins/allo/allo
---
name: Allo search
description: Search Allo conversations, calls, SMS, and transcripts.
url: https://grok.com/marketplace/plugins/allo/allo
---
name: Allo sms
description: Draft or send SMS from Allo business numbers.
url: https://grok.com/marketplace/plugins/allo/allo
---

### Amazon Location Service

name: Amazon location service
description: Integrates Amazon Location Service APIs for AWS applications.
url: https://grok.com/marketplace/plugins/aws/amazon-location-service
---

### AMD

name: Local AI use
description: Makes this agent generate images, transcribe audio, and synthesize speech on the user's own machine through a local Lemonade Server instead of a paid cloud API.
url: https://grok.com/marketplace/plugins/amd/amd-skills
---
name: Local AI app integration
description: Integrates local AI capabilities into applications using Embeddable Lemonade.
url: https://grok.com/marketplace/plugins/amd/amd-skills
---
name: Serving llms on instinct
description: Serves AI models on AMD Instinct GPU hardware using vLLM.
url: https://grok.com/marketplace/plugins/amd/amd-skills
---
name: Tracelens analysis orchestrator
description: Orchestrates modular PyTorch profiler trace analysis with TraceLens: generates perf reports, prepares category data, runs system-level and compute-kernel subagents in parallel, validates outputs, and…
url: https://grok.com/marketplace/plugins/amd/amd-skills
---
name: Hyperloom workload optimizer
description: Autonomously optimizes end-to-end LLM inference throughput on AMD Instinct GPUs and reports a validated gain, using the Hyperloom multi-agent optimizer.
url: https://grok.com/marketplace/plugins/amd/amd-skills
---

### Amplitude

name: Add analytics instrumentation
description: End-to-end analytics instrumentation workflow for a PR, branch, file, directory, or feature.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Analyze account health
description: Summarizes B2B account health by analyzing usage patterns, engagement trends, risk signals, and expansion opportunities.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Analyze AI topics
description: Analyzes what users ask AI agents about and how well each topic is served.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Analyze chart
description: Performs deep analysis of a specific Amplitude chart to explain trends, anomalies, and likely drivers.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Analyze dashboard
description: Deeply analyze Amplitude dashboards by analyzing key charts, surfacing top areas for concern and takeaways, identify anomalies, then explain changes using customer feedback trends
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Analyze experiments
description: Designs A/B tests with proper metrics and variants, analyzes running or completed experiments, and interprets results with statistical rigor.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Analyze feedback
description: Synthesizes customer feedback into actionable themes including feature requests, bugs, pain points, and praise.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Compare user journeys
description: Compares how two user groups behave differently by analyzing Amplitude Session Replays and metrics side by side.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Create chart
description: Creates Amplitude charts from natural language descriptions, handling event selection, filters, groupings, and visualization choices.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Create dashboard
description: Builds comprehensive Amplitude dashboards from requirements or goals, organizing charts into logical sections with appropriate layouts.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Daily brief
description: Delivers a daily briefing of the most important changes across your Amplitude instance.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Debug replay
description: Turns bug reports into reproducible steps by finding error sessions in Amplitude Session Replay, extracting interaction timelines, and identifying the common action sequence that precedes the failure.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Diagnose errors
description: Investigates errors across network failures, JavaScript errors, and error clicks to identify what's broken, where, and why.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Diff intake
description: Reads a PR or branch diff and produces a structured YAML change brief for downstream analytics instrumentation skills.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Discover analytics patterns
description: Discovers how analytics tracking calls are actually written in this codebase — the concrete SDK calls, function signatures, and import patterns used to send events.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Discover event surfaces
description: Given a change_brief YAML (output from diff-intake), generates an exhaustive list of candidate analytics events to instrument.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Discover opportunities
description: Discovers product opportunities by analyzing Amplitude analytics, experiments, session replays, and customer feedback.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Instrument events
description: Given event_candidates YAML (output from discover-event-surfaces), generates a concrete instrumentation plan for priority-3 (critical) events.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Investigate AI session
description: Deep-dives into specific AI agent sessions or failure patterns to explain why something went wrong.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Monitor AI quality
description: Monitors AI agent health across quality, cost, performance, and errors.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Monitor reliability
description: Delivers a reliability health check using auto-captured network request, JS error, and error click data.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Replay ux audit
description: Finds and analyzes Amplitude Session Replays to surface UX friction patterns across multiple sessions.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Review agent insights
description: Retrieves, synthesizes, and prioritizes all recent AI agent results from Amplitude.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Taxonomy
description: Source of truth for event taxonomy generation, data auditing, and governance best practices in Amplitude.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: Weekly brief
description: Delivers a weekly briefing summarizing the most important trends, wins, and risks across your Amplitude instance.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---
name: What would lenny do
description: Answers product strategy, growth, pricing, hiring, and leadership questions using Lenny Rachitsky's archive.
url: https://grok.com/marketplace/plugins/amplitude/amplitude
---

### Ando

name: Ando
description: Use Ando hosted MCP tools to read and write workspace Conversations, Messages, Members, Documents, Calls/Jams, and Tasks.
url: https://grok.com/marketplace/plugins/ando/ando
---

### Antimetal

name: Antimetal MCP setup
description: Ensures the Antimetal MCP server is configured and ready to use. Run this before attempting to call any Antimetal MCP tools—if the API key is missing, tools will fail silently.
url: https://grok.com/marketplace/plugins/antimetal/antimetal
---
name: Fix
description: Fix a software issue by applying Antimetal's remediation to your codebase.
url: https://grok.com/marketplace/plugins/antimetal/antimetal
---
name: Investigate
description: The entry point for any software problem -- deployment failures, infrastructure issues, performance degradation, errors, or anything going wrong.
url: https://grok.com/marketplace/plugins/antimetal/antimetal
---

### Antom

name: Antom integration
description: Antom payment integration skill for product and integration-mode selection, integration Q&A, code implementation, troubleshooting, sandbox testing, and go-live guidance.
url: https://grok.com/marketplace/plugins/antom/antom-integration
---
name: Antom reconciliation expert
description: Reconciliation Expert - Handles retrieval, download, parsing, validation, and financial analysis of Antom settlement reports.
url: https://grok.com/marketplace/plugins/antom/antom-integration
---

### Apify

name: Apify actor development
description: Develop, debug, and deploy Apify Actors - serverless cloud programs for web scraping, automation, and data processing.
url: https://grok.com/marketplace/plugins/apify/apify
---
name: Apify actorization
description: Convert existing projects into Apify Actors - serverless cloud programs.
url: https://grok.com/marketplace/plugins/apify/apify
---
name: Apify generate output schema
description: Generate output schemas (dataset_schema.json, output_schema.json, key_value_store_schema.json) for an Apify Actor by analyzing its source code. Use when creating or updating Actor output schemas.
url: https://grok.com/marketplace/plugins/apify/apify
---
name: Apify SDK integration
description: Integrate Apify into an existing JavaScript/TypeScript or Python application using the apify-client package.
url: https://grok.com/marketplace/plugins/apify/apify
---
name: Apify ultimate scraper
description: Universal AI-powered web scraper for any platform.
url: https://grok.com/marketplace/plugins/apify/apify
---

### Apollo.io

name: Analytics
description: Instant sales analytics. Ask any performance question — emails, calls, meetings, tasks, opportunities, sequences, conversation intelligence — and get formatted tables with real Apollo data.
url: https://grok.com/marketplace/plugins/apollo-io/apollo
---
name: Enrich lead
description: Instant lead enrichment. Drop a name, company, LinkedIn URL, or email and get the full contact card with email, phone, title, company intel, and next actions.
url: https://grok.com/marketplace/plugins/apollo-io/apollo
---
name: Prospect
description: Full ICP-to-leads pipeline. Describe your ideal customer in plain English and get a ranked table of enriched decision-maker leads with emails and phone numbers.
url: https://grok.com/marketplace/plugins/apollo-io/apollo
---
name: Sequence load
description: Find leads matching criteria and bulk-add them to an Apollo outreach sequence. Handles enrichment, contact creation, deduplication, and enrollment in one flow.
url: https://grok.com/marketplace/plugins/apollo-io/apollo
---

### Appwrite

name: Appwrite CLI
description: Appwrite CLI skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite dart
description: Appwrite Dart SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite dotnet
description: Appwrite .NET SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite go
description: Appwrite Go SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite kotlin
description: Appwrite Kotlin SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite php
description: Appwrite PHP SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite python
description: Appwrite Python SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite ruby
description: Appwrite Ruby SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite swift
description: Appwrite Swift SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---
name: Appwrite typescript
description: Appwrite TypeScript SDK skill.
url: https://grok.com/marketplace/plugins/appwrite/appwrite-plugin
---

### Arize

name: Arize admin
description: Manages Arize users, organizations, spaces, projects, roles, role bindings, resource restrictions, and API keys via the ax CLI.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize AI provider integration
description: Creates, reads, updates, and deletes Arize AI integrations that store LLM provider credentials used by evaluators and other Arize features.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize annotation
description: Creates and manages annotation configs (categorical, continuous, freeform label schemas) and annotation queues (human review workflows) on Arize.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize compliance audit
description: INVOKE THIS SKILL when auditing an AI agent or LLM app for regulatory compliance.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize dataset
description: Creates, manages, and queries Arize datasets and examples.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize evaluator
description: Handles LLM-as-judge and code evaluator workflows on Arize including creating/updating evaluators, running evaluations on spans or experiments, managing tasks, trigger-run operations, column mapping,…
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize experiment
description: Creates, runs, and analyzes Arize experiments for evaluating and comparing model performance.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize instrumentation
description: Adds Arize AX tracing to an LLM application for the first time.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize link
description: Generates deep links to the Arize UI for traces, spans, sessions, datasets, labeling queues, evaluators, and annotation configs.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize prompt optimization
description: Optimizes, improves, and debugs LLM prompts using production trace data, evaluations, and annotations.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize prompts
description: INVOKE THIS SKILL for Arize Prompt Hub and `ax prompts` workflows: author or import templates and save (Workflows A–B), label/promote (C), or list/get/edit/delete/duplicate (D).
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---
name: Arize trace
description: Downloads, exports, and inspects existing Arize traces and spans to understand what an LLM app is doing or debug runtime issues.
url: https://grok.com/marketplace/plugins/arize-ai/arize-skills
---

### Artie

name: Connector compatibility
description: Answers whether an Artie source, destination, capture method, type, or network path is documented before pipeline setup.
url: https://grok.com/marketplace/plugins/artie/artie
---
name: Monitoring
description: Reports Artie pipeline health: status, per-table state, ingestion lag, throughput, rows processed, and source schema drift.
url: https://grok.com/marketplace/plugins/artie/artie
---
name: Pipeline setup
description: Creates an Artie CDC pipeline from a source and destination, then optionally starts it.
url: https://grok.com/marketplace/plugins/artie/artie
---

### Asana

name: Asana MCP troubleshooting
description: Diagnose and fix Asana MCP connection issues. Run when the user reports Asana tools are not working, the connection is failing, or they are stuck during setup.
url: https://grok.com/marketplace/plugins/asana/asana
---
name: Asana setup
description: Detect and configure Asana MCP credentials. Run this before using any Asana tools.
url: https://grok.com/marketplace/plugins/asana/asana
---
name: Asana usage
description: Best practices for using Asana MCP tools in Grok Build. Use when working with tasks, projects, or portfolios.
url: https://grok.com/marketplace/plugins/asana/asana
---

### Astronomer

name: Airflow
description: Manages Apache Airflow operations including listing, testing, running, and debugging DAGs, viewing task logs, checking connections and variables, and monitoring system health.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Airflow hitl
description: Use when the user needs human-in-the-loop workflows in Airflow (approval/reject, form input, or human-driven branching).
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Airflow plugins
description: Build Airflow 3.1+ plugins that embed FastAPI apps, custom UI pages, React components, middleware, macros, and operator links directly into the Airflow UI.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Analyzing data
description: Queries data warehouse and answers business questions about data.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Annotating task lineage
description: Annotate Airflow tasks with data lineage using inlets and outlets.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Authoring dags
description: Workflow and best practices for writing Apache Airflow DAGs.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Blueprint
description: Define reusable Airflow task group templates with Pydantic validation and compose DAGs from YAML.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Checking freshness
description: Quick data freshness check. Use when the user asks if data is up to date, when a table was last updated, if data is stale, or needs to verify data currency before using it.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Cosmos dbt core
description: Use when turning a dbt Core project into an Airflow DAG/TaskGroup using Astronomer Cosmos.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Cosmos dbt fusion
description: Use when running a dbt Fusion project with Astronomer Cosmos.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Creating openlineage extractors
description: Create custom OpenLineage extractors for Airflow operators.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Debugging dags
description: Comprehensive DAG failure diagnosis and root cause analysis.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Deploying airflow
description: Deploy Airflow DAGs and projects. Use when the user wants to deploy code, push DAGs, set up CI/CD, deploy to production, or asks about deployment strategies for Airflow.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Managing astro local env
description: Manage local Airflow environment with Astro CLI.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Migrating airflow 2 to 3
description: Guide for migrating Apache Airflow 2.x projects to Airflow 3.x.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Profiling tables
description: Deep-dive data profiling for a specific table.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Setting up astro project
description: Initialize and configure Astro/Airflow projects.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Testing dags
description: Complex DAG testing workflows with debugging and fixing cycles.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Tracing downstream lineage
description: Trace downstream data lineage and impact analysis.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Tracing upstream lineage
description: Trace upstream data lineage. Use when the user asks where data comes from, what feeds a table, upstream dependencies, data sources, or needs to understand data origins.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---
name: Warehouse init
description: Initialize warehouse schema discovery.
url: https://grok.com/marketplace/plugins/astronomer/astronomer-data
---

### athenahq

name: Athenahq
description: Report how AI assistants (ChatGPT, Perplexity, Gemini, and others) talk about a brand using AthenaHQ analytics.
url: https://grok.com/marketplace/plugins/athenahq/athenahq
---

### Atlassian

name: Capture tasks from meeting notes
description: Analyze meeting notes to find action items and create Jira tasks for assigned work.
url: https://grok.com/marketplace/plugins/atlassian/atlassian
---
name: Generate status report
description: Generate project status reports from Jira issues and publish to Confluence.
url: https://grok.com/marketplace/plugins/atlassian/atlassian
---
name: Jira sprint dashboard
description: Create a visual Jira sprint dashboard from Jira project, space, sprint, board, filter, JQL, work item keys, or Jira URL data.
url: https://grok.com/marketplace/plugins/atlassian/atlassian
---
name: Search company knowledge
description: Search across company knowledge bases (Confluence, Jira, internal docs) to find and explain internal concepts, processes, and technical details.
url: https://grok.com/marketplace/plugins/atlassian/atlassian
---
name: Spec to backlog
description: Automatically convert Confluence specification documents into structured Jira backlogs with Epics and implementation tickets.
url: https://grok.com/marketplace/plugins/atlassian/atlassian
---
name: Triage issue
description: Intelligently triage bug reports and error messages by searching for duplicates in Jira and offering to create new issues or add comments to existing ones.
url: https://grok.com/marketplace/plugins/atlassian/atlassian
---

### Atlassian Forge

name: Forge app builder
description: Plan, build, scaffold, or safely extend Atlassian Forge apps using current official documentation.
url: https://grok.com/marketplace/plugins/atlassian/forge-skills
---
name: Forge app review
description: Performs a lightweight pre-release readiness review of Atlassian Forge apps across manifest/module wiring, architecture, runtime compatibility, dependency posture, tests, deploy readiness, and…
url: https://grok.com/marketplace/plugins/atlassian/forge-skills
---
name: Forge connector
description: Guides building and deploying Atlassian Forge Teamwork Graph connector apps that ingest external data into Atlassian's Teamwork Graph, making it searchable in Rovo Search and surfaced in Rovo Chat.
url: https://grok.com/marketplace/plugins/atlassian/forge-skills
---
name: Forge cost optimizer
description: Optimizes Atlassian Forge apps to reduce platform consumption and avoid unnecessary costs using Atlassian's "Optimise Forge platform costs" guidance.
url: https://grok.com/marketplace/plugins/atlassian/forge-skills
---
name: Forge debugger
description: Diagnoses and fixes issues in Atlassian Forge apps.
url: https://grok.com/marketplace/plugins/atlassian/forge-skills
---
name: Forge security review
description: Performs a white-box security review of Atlassian Forge apps using structured, Forge-specific security rules and evidence-driven reporting.
url: https://grok.com/marketplace/plugins/atlassian/forge-skills
---

### Atlassian Teamwork Graph CLI

name: Twg setup
description: Install, upgrade, authenticate, or repair `twg` for your coding agent, including missing CLI or skills and doctor/auth follow-up.
url: https://grok.com/marketplace/plugins/atlassian/atlassian-twg-cli
---

### Auth0

name: Auth0
description: Use when adding, fixing, or improving how an app authenticates users or protects an API, or when using or configuring any Auth0 feature — signing users in and out, sessions and tokens, guarding…
url: https://grok.com/marketplace/plugins/auth0/auth0
---

### AWS Agents

name: Agents build
description: Use to extend an existing agent project with memory, app integration, VPC, multi-agent, migration, model, browser, code interpreter, payments, or resource removal.
url: https://grok.com/marketplace/plugins/aws/aws-agents
---
name: Agents connect
description: Use when connecting your agent to external APIs, tools, or services via Gateway, or restricting tool access with Cedar policies.
url: https://grok.com/marketplace/plugins/aws/aws-agents
---
name: Agents debug
description: Use when your agent or environment is broken — wrong answers, errors, timeouts, tool failures, or CLI issues.
url: https://grok.com/marketplace/plugins/aws/aws-agents
---
name: Agents deploy
description: Use when deploying your agent to AWS, or when a deploy has failed.
url: https://grok.com/marketplace/plugins/aws/aws-agents
---
name: Agents get started
description: Use when a developer wants to create a new agent project or get started with AgentCore.
url: https://grok.com/marketplace/plugins/aws/aws-agents
---
name: Agents harden
description: Use when preparing your agent for production — IAM scoping, inbound auth (JWT, SigV4), secrets management, cold start optimization, session lifecycle, rate limiting, input validation, and quota…
url: https://grok.com/marketplace/plugins/aws/aws-agents
---
name: Agents optimize
description: Use when measuring or improving agent quality and performance — set up evaluators, online monitoring, CI/CD quality gates, observability, or cost optimization.
url: https://grok.com/marketplace/plugins/aws/aws-agents
---
name: Agents pay
description: Use when THIS agent needs to pay for x402-protected content at runtime: hitting a paywall mid-task, settling it via AgentCore Payments, and applying operator-defined spend limits.
url: https://grok.com/marketplace/plugins/aws/aws-agents
---

### AWS Agents for DevSecOps

name: Analyzing release readiness
description: Trigger a pre-merge code change risk analysis on a GitHub PR, GitLab MR, or local branch.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Chatting with aws devops agent
description: Have a fast, conversational analysis with the AWS DevOps Agent.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Coordinating multi space devops agent
description: Coordinate the AWS DevOps Agent across multiple AgentSpaces from one Claude Code session — route questions to the right space (prod vs staging vs knowledge), query several spaces in parallel and…
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Diff scanning with aws security agent
description: Run a fast AWS Security Agent diff scan on only the changed code since a git ref.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Investigating incidents with aws devops agent
description: Run a deep root-cause investigation on the AWS DevOps Agent.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Pentesting with aws security agent
description: Run an AWS Security Agent penetration test against a live web application — registers and verifies the target domain, exercises the supplied endpoints with the managed Security Agent service, and…
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Remediating with aws security agent
description: Pull AWS Security Agent findings (penetration tests and code reviews) and drive remediation.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Running release tests
description: Run automated release testing (UI or API) via the AWS DevOps Agent using a pre-configured test profile.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Scanning with aws security agent
description: Run an AWS Security Agent scan on the workspace — uploads the source to AWS, scans it with the managed Security Agent service, and returns ranked, verified findings with code locations and…
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Setup
description: Set up the AWS DevOps Agent and AWS Security Agent connections. Use when the user says "set up", "configure", "connect", or when MCP tools are missing.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Setup devops agent
description: Setup and diagnostics for the AWS DevOps Agent MCP connection.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Setup security agent
description: Configure AWS Security Agent for the current workspace — provision or reuse an agent space, IAM service role, and S3 bucket.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---
name: Threat modeling with aws security agent
description: Run an AWS Security Agent threat model review on spec/design documents.
url: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
---

### AWS Amplify

name: Amplify workflow
description: Build and deploy full-stack web and mobile apps with AWS Amplify Gen2 (TypeScript code-first).
url: https://grok.com/marketplace/plugins/aws/aws-amplify
---

### AWS Context

name: Aws context
description: Uses AWS Context, a graph of the user's own data and documents (tables, columns, dashboards, documents, owners, business terms and how they connect), to answer questions about their organization,…
url: https://grok.com/marketplace/plugins/aws/aws-context
---

### AWS Continuum

name: Fixing continuum issues
description: Group Continuum issues by root cause, discuss fix tradeoffs before editing, implement one tested pull request per group, test the combined train, suggest merge order, and record shadow merge…
url: https://grok.com/marketplace/plugins/aws/aws-continuum
---
name: Reporting continuum security
description: Write a shareable Continuum security report from public AWS CLI evidence as self-contained GitHub-flavoured Markdown.
url: https://grok.com/marketplace/plugins/aws/aws-continuum
---
name: Setting up continuum
description: Guide a developer through connecting a repository to AWS Continuum, granting least-privilege access, creating an environment, learning the real deployment, and observing its automatic first scan.
url: https://grok.com/marketplace/plugins/aws/aws-continuum
---

### AWS Core

name: Amazon bedrock
description: Builds generative AI applications on Amazon Bedrock.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws AI ml
description: Selects, deploys, and customizes AI models on Amazon SageMaker.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws auth
description: Adds user authentication to web and mobile apps with Amazon Cognito (user pools and identity pools) and the AWS Amplify client auth libraries.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws billing and cost management
description: Analyze AWS costs, find savings, manage budgets, evaluate Savings Plans and Reserved Instances, right-size EC2/Lambda/RDS/EBS with Compute Optimizer, look up service pricing, query CUR with Athena,…
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws cdk
description: Authors, deploys, and troubleshoots AWS infrastructure using CDK with TypeScript or Python.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws cdk blocks
description: Guides building or extending apps with AWS CDK Blocks (formerly AWS Blocks), an Infrastructure-from-Code framework on CDK.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws cloudformation
description: Authors, validates, and troubleshoots AWS CloudFormation templates.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws compute
description: Provisions, scales, and operates Amazon EC2 virtual-machine workloads: instance-type selection (Graviton/Arm64, burstable T credits, GPU, instance store vs EBS), launch templates, Auto Scaling groups…
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws containers
description: Builds and deploys containerized workloads on Elastic Kubernetes Service (EKS), Elastic Container Service (ECS), Fargate, and ECR (Elastic Container Registry).
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws database
description: Routes any task involving AWS databases — choosing, comparing, recommending, getting started with, or operating a database — to the correct service-specific skill.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws deployment
description: Configures CI/CD pipelines using AWS CodePipeline, CodeBuild, CodeDeploy, CodeConnections, and CodeArtifact.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws emulator
description: Installs, starts and troubleshoots AWS Emulator, the local emulator of AWS service APIs, and checks whether a project or a single operation works on the installed build.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws iam
description: Provides verified corrections for IAM behaviors that AI agents frequently get wrong — policy evaluation edge cases, trust policy gotchas, STS session limits, Organizations quirks, and SAML/MFA…
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws investigation
description: Investigates what is happening in an AWS account from evidence already recorded there.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws messaging and streaming
description: Guides general use of AWS messaging and streaming services.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws networking
description: Routes AWS networking requests to the correct service skill for implementation.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws observability
description: Investigates root causes on the Omni context graph (service dependencies); builds/configures/debugs AWS observability - operator-symptom questions, detecting Omni vs classic.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws SDK js v3 usage
description: AWS SDK for JavaScript v3 development patterns.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws SDK python usage
description: AWS SDK for Python (boto3/botocore) development patterns.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws SDK swift usage
description: AWS SDK for Swift development patterns. Use when writing Swift code that uses AWS services via aws-sdk-swift package.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws secrets manager
description: Secret safety for AWS Secrets Manager, secret management, credentials, API keys, tokens, and passwords.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws security
description: AWS security service suitability, coverage and cost recommendations: WAF/origin overlap, AWS Network Firewall inspection coverage and policy review, VPC endpoint, Transit Gateway/Cloud WAN…
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws serverless
description: Routes serverless requests to a compute form factor and the skill that owns it.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws storage
description: Selects, investigates, and compares AWS object, file, and block storage services, and answers cost, performance, configuration, security, and troubleshooting questions about storage services.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Aws well architected review
description: Performs a full AWS Well-Architected Framework review evaluating every framework question across all pillars discovered from the live AWS documentation by analyzing code, IaC, and configurations to…
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Launch with aws
description: Migrates vibe-coded web applications to AWS.
url: https://grok.com/marketplace/plugins/aws/aws-core
---
name: Signing in to aws
description: Gets AWS credentials for CLI/SDK access via `aws login`, or `aws signup` for a developer with no AWS account, creating the account on the way.
url: https://grok.com/marketplace/plugins/aws/aws-core
---

### AWS Data Analytics

name: Amazon opensearch service
description: Guides migration, provisioning, search, log-analytics, trace-analytics, and Agentic AI Assistant workflows for Amazon OpenSearch Service and Serverless across six capabilities — migration…
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Authoring mwaa workflow
description: Authors and deploys MWAA workflow artifacts: Python Airflow DAGs for provisioned environments or YAML workflow files for Serverless.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Connecting to data source
description: Create and troubleshoot AWS Glue connections to JDBC databases (Oracle, SQL Server, PostgreSQL, MySQL, RDS), Redshift, Snowflake, and BigQuery.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Creating data lake table
description: Create managed Iceberg tables using Amazon S3 Tables (s3tables API namespace) with automatic compaction and snapshot management.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Debugging mwaa workflow
description: Diagnoses and root-causes Amazon MWAA workflow failures across Provisioned (Python DAG) and Serverless (YAML workflow) environments.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Developing applications on managed service for apache flink
description: MANDATORY for Flink or Amazon Managed Service for Apache Flink (MSF) questions.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Exploring data catalog
description: Full inventory and audit of AWS Glue Data Catalog assets across S3 Tables, Redshift-federated, and remote Iceberg catalogs.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Finding data lake assets
description: Resolve data lake and lakehouse asset references across Glue Data Catalog, S3, S3 Tables, and Redshift.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Ingesting into data lake
description: Import data into the AWS data lake from S3 files, local uploads, JDBC databases (Oracle, SQL Server, PostgreSQL, MySQL, RDS, Aurora), Amazon Redshift, Snowflake, BigQuery, DynamoDB, or existing Glue…
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Managing amazon msk
description: Operates Amazon MSK Provisioned clusters with Standard or Express brokers.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Managing data asset access
description: Grants, requests, audits and removes access to data assets in an AWS data catalog (the Amazon SageMaker Catalog supported by Amazon DataZone) through catalog subscriptions over published listings.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Managing data catalog
description: Writes and curates business metadata in an AWS data catalog: the Amazon SageMaker Catalog (Amazon DataZone), or the AWS Glue Data Catalog.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Managing glue jobs
description: Guides AWS Glue customers through automatic version upgrades (auto upgrade, GlueVersion = auto) for Spark ETL jobs, step by step as the AWS Glue user guide describes: assess jobs, confirm they are…
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Migrate to msk
description: Helps migrate self-managed Apache Kafka workloads to Amazon MSK Express.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Querying data lake
description: Execute and manage Athena SQL queries across default and federated catalogs (Glue, S3 Tables, Redshift).
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Redshift guide
description: Amazon Redshift is NOT PostgreSQL; corrects LLM mistakes; covers SQL, metadata, connectivity/auth, storage, query performance, and operations.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Storing and querying vectors
description: Store and query vector embeddings using Amazon S3 Vectors, a cost-effective long-term vector storage service with its own API namespace (s3vectors).
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Testing mwaa workflow
description: Tests Amazon MWAA workflow execution end-to-end: trigger a run and monitor it to completion for Provisioned (Python DAG, via Airflow REST API) and Serverless (YAML workflow, via StartWorkflowRun).
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Troubleshoot spark job
description: Diagnoses and fixes failed or slow Apache Spark workloads on AWS Glue, EMR on EC2, EMR Serverless, and EMR on EKS with the analyze_spark_workload MCP tool, which provides deeper analysis than the AWS…
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---
name: Upgrading mwaa environments
description: Upgrades an MWAA environment to a newer Airflow version — within 2.x, within 3.x, or across the 2.x-to-3.x boundary.
url: https://grok.com/marketplace/plugins/aws/aws-data-analytics
---

### AWS Databases

name: Dsql
description: Build with Aurora DSQL — manage schemas, execute queries, handle migrations, diagnose query plans, diagnose cluster performance, load data, and develop applications with a serverless, distributed SQL…
url: https://grok.com/marketplace/plugins/aws/databases-on-aws
---

### AWS Deployments

name: Aws architecture diagram
description: Generate validated AWS architecture diagrams as draw.io XML using official AWS4 icon libraries.
url: https://grok.com/marketplace/plugins/aws/deploy-on-aws
---
name: Deploy
description: Deploy applications to AWS.
url: https://grok.com/marketplace/plugins/aws/deploy-on-aws
---
name: Elastic beanstalk
description: Deploy to AWS Elastic Beanstalk.
url: https://grok.com/marketplace/plugins/aws/deploy-on-aws
---

### AWS SageMaker

name: Dataset evaluation
description: Validates dataset formatting and quality for SageMaker model fine-tuning (SFT, DPO, or RLVR).
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Dataset transformation
description: Generates code that transforms datasets between ML schemas for model training or evaluation.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Directory management
description: Manages project directory setup and artifact organization.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Finetuning
description: Generates code that fine-tunes a base model using SageMaker serverless training jobs.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Finetuning technique
description: Selects a fine-tuning technique (SFT, DPO, RLVR, or RLAIF) for the user's use case and validates it against the selected model's available recipes.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod cluster debugger
description: Diagnose and remediate cluster-wide HyperPod (EKS or Slurm) problems — creation / deployment failures (CloudFormation, EFA health check, lifecycle scripts, capacity), EKS access, node replacement,…
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod issue report
description: Generate comprehensive issue reports from HyperPod clusters (EKS and Slurm) by collecting diagnostic logs and configurations for troubleshooting and AWS Support cases.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod nccl
description: Diagnose NCCL failures and adjacent training-pod failures on HyperPod GPU clusters (EKS or Slurm) — training hangs, AllReduce / collective-op timeouts, EFA or libfabric errors, rendezvous failures,…
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod node debugger
description: Diagnose and remediate per-node issues on a HyperPod cluster (EKS or Slurm) — a specific node is unhealthy, unresponsive, stuck, or needs replacing.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod performance debugger
description: Diagnose performance issues on Amazon SageMaker HyperPod clusters — uneven NCCL bandwidth across nodes and poor filesystem throughput.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod slurm debugger
description: Diagnostic-only skill for Slurm scheduler and node-daemon issues on Amazon SageMaker HyperPod Slurm clusters.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod ssm
description: Remote command execution and file transfer on SageMaker HyperPod cluster nodes via AWS Systems Manager (SSM).
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Hyperpod version checker
description: Check and compare software component versions on SageMaker HyperPod cluster nodes - NVIDIA drivers, CUDA toolkit, cuDNN, NCCL, EFA, AWS OFI NCCL, GDRCopy, MPI, Neuron SDK (Trainium/Inferentia),…
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Model deployment
description: Generates code that deploys fine-tuned models from SageMaker Serverless Model Customization to SageMaker endpoints or Bedrock.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Model evaluation
description: Generates python code that evaluates SageMaker models.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Model selection
description: Selects a base model for the user's use case by querying SageMaker Hub.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Planning
description: Discovers user intent and generates a structured, step-by-step plan for model customization workflows.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: SDK getting started
description: Validates the user's environment for SageMaker AI operations — checks SDK version, AWS region, and execution role.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---
name: Use case specification
description: Creates a reusable use case specification file that defines the business problem, stakeholders, and measurable success criteria for model customization, as recommended by the AWS Responsible AI Lens.
url: https://grok.com/marketplace/plugins/aws/sagemaker-ai
---

### AWS Serverless

name: API gateway
description: Build, manage, and operate APIs with Amazon API Gateway (REST, HTTP, and WebSocket).
url: https://grok.com/marketplace/plugins/aws/aws-serverless
---
name: Aws lambda
description: Design, build, deploy, test, and debug serverless applications with AWS Lambda.
url: https://grok.com/marketplace/plugins/aws/aws-serverless
---
name: Aws lambda durable functions
description: Build resilient, long-running, multi-step applications with AWS Lambda durable functions with automatic state persistence, retry logic, and orchestration for long-running executions.
url: https://grok.com/marketplace/plugins/aws/aws-serverless
---
name: Aws lambda managed instances
description: Evaluate, configure, and migrate workloads to AWS Lambda Managed Instances (LMI).
url: https://grok.com/marketplace/plugins/aws/aws-serverless
---
name: Aws lambda microvms
description: Build, run, debug, and operate applications on AWS Lambda MicroVMs — Firecracker-isolated, snapshot-resumable serverless compute environments that run inside a container with up to 8-hour lifetimes.
url: https://grok.com/marketplace/plugins/aws/aws-serverless
---
name: Aws serverless deployment
description: AWS SAM and AWS CDK deployment for serverless applications.
url: https://grok.com/marketplace/plugins/aws/aws-serverless
---
name: Aws step functions
description: Build workflows with AWS Step Functions state machines using the JSONata query language.
url: https://grok.com/marketplace/plugins/aws/aws-serverless
---

### AWS Startup Advisor

name: Agent advisor
description: Entry point for AI-agent work on AWS: pick a runtime, plan a migration, and build a POC.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Architect for startups
description: Startup-tailored AWS architecture advice for non-agent workloads, adjusted to stage (pre-revenue through Series B+), team size, runway, and credits.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Azure to aws
description: Migrate Microsoft Azure workloads to AWS.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Bedrock migration assessment
description: Source-cloud-neutral assessment of AI/LLM usage for a migration to Amazon Bedrock.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Claude apps to bedrock
description: Use when a person or team wants to move the Claude apps they use, Claude Desktop (Chat, Cowork) and Claude Code, from Anthropic direct to Claude on Amazon Bedrock without losing claude.ai history,…
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Contextual offers for startups
description: Surfaces a single, genuinely relevant AWS Activate partner offer as optional context AFTER another AWS Startup Advisor skill has finalized its recommendation, plan, or build — never influencing the…
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Cost regression check
description: This skill should be used when a company that pays its AWS bill from a fixed monthly ceiling, often funded by credits, asks what a pull request or other infrastructure-as-code change (Terraform, AWS…
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Gcp to aws
description: Migrate GCP workloads to AWS, including AI and agentic workloads from any provider.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Heroku to aws
description: Migrate workloads from Heroku to AWS.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Knowledge base for startups
description: AWS Startups reference content — Activate FAQ, credits guide, programs, partner offers, sample architectures, and hundreds of learn articles spanning generative AI, cloud architecture, cost…
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Llm to bedrock
description: Use to migrate code that calls OpenAI, Gemini/Google AI, or the Anthropic API to Amazon Bedrock — a pure model/SDK rewrite.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Operate on aws
description: Operate a live AWS workload with AWS DevOps Agent — incident investigation, root-cause analysis, and release-readiness review — for startups with no dedicated DevOps or SRE engineer.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Prefill aws activate credits application
description: Stages an AWS Activate credits application for a founder and returns a personal link to review and submit.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Prompt library for startups
description: AWS-curated copy-paste prompts for AI coding agents (MVP scaffolding, RAG chatbot with Claude on Bedrock, security baseline evaluation, read-only cost audit, GPU quota requests, EKS on Spot, OWASP…
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Render to aws
description: Migrate Render workloads to AWS through consented read-only discovery, mandatory clarification, architecture design, cost estimation, an optional what-if workshop, and opt-in artifact generation.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Self hosted llm batch inference
description: This skill should be used when a startup without a dedicated ML platform team needs recurring, latency-tolerant offline inference for a self-hosted 1B to 8B generative language model on AWS while…
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Start building for startups
description: Interactive discovery + implementation workflow that gathers requirements through picker-based questions (intent, scope, constraints, preferences), scans the codebase for what it can already infer,…
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---
name: Tf best practices
description: Best-practice authoring guidance AND a read-only policy gate for AWS Terraform generated by a migration skill.
url: https://grok.com/marketplace/plugins/aws/aws-startup-advisor
---

### Azure

name: Airunway aks setup
description: Set up AI Runway on AKS — from bare cluster to running model.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Appinsights instrumentation
description: Guidance for instrumenting webapps with Azure Application Insights.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure AI
description: Use for Azure AI: Search, Speech, OpenAI, Document Intelligence.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure aigateway
description: Configure Azure API Management as an AI Gateway for AI models, MCP tools, and agents.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure cloud migrate
description: Assess and migrate cross-cloud workloads to Azure with reports and code conversion.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure compliance
description: Run Azure compliance and security audits with azqr plus Key Vault expiration checks.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure compute
description: Azure VM and VMSS router for recommendations, pricing, autoscale, orchestration, connectivity troubleshooting, capacity reservations, and Essential Machine Management.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure cost
description: Unified Azure cost management: query historical costs, forecast future spending, and optimize to reduce waste.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure deploy
description: Execute Azure deployments for ALREADY-PREPARED applications that have existing .azure/deployment-plan.md and infrastructure files.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure diagnostics
description: Debug Azure production issues on Azure using AppLens, Azure Monitor, resource health, and safe triage.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure enterprise infra planner
description: Architect and provision enterprise Azure infrastructure from workload descriptions.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure hosted copilot SDK
description: Build, deploy, and modify GitHub Copilot SDK apps on Azure.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure kubernetes
description: Plan, create, and configure production-ready Azure Kubernetes Service (AKS) clusters.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure kusto
description: Query and analyze data in Azure Data Explorer (Kusto/ADX) using KQL for log analytics, telemetry, and time series analysis.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure messaging
description: Troubleshoot and resolve issues with Azure Messaging SDKs for Event Hubs and Service Bus.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure prepare
description: Prepare Azure apps for deployment (infra Bicep/Terraform, azure.yaml, Dockerfiles).
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure quotas
description: Check/manage Azure quotas and usage across providers.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure rbac
description: Helps users find the right Azure RBAC role for an identity with least privilege access, then generate CLI commands and Bicep code to assign it.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure reliability
description: Assess and improve the reliability posture of Azure Functions: zone redundancy, ZRS storage, health probes, multi-region failover.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure resource lookup
description: List, find, and show Azure resources across subscriptions or resource groups.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure resource visualizer
description: Analyze Azure resource groups and generate detailed Mermaid architecture diagrams showing the relationships between individual resources.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure storage
description: Azure Storage Services including Blob Storage, File Shares, Queue Storage, Table Storage, and Data Lake.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure upgrade
description: Assess and upgrade Azure workloads between plans, tiers, or SKUs, or modernize Azure SDK dependencies in source code.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Azure validate
description: Pre-deployment validation for Azure readiness.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Entra agent id
description: Provision Microsoft Entra Agent Identity Blueprints, BlueprintPrincipals, and per-instance Agent Identities via Microsoft Graph, and configure OAuth 2.0 token exchange (fmi_path, OBO, cross-tenant)…
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Entra app registration
description: Guides Microsoft Entra ID app registration, OAuth 2.0 authentication, and MSAL integration.
url: https://grok.com/marketplace/plugins/azure/azure
---
name: Microsoft foundry
description: Deploy, evaluate, and manage Foundry agents end-to-end: Docker build, ACR push, hosted/prompt agent create, container start, batch eval, continuous eval, prompt optimizer workflows, agent.yaml,…
url: https://grok.com/marketplace/plugins/azure/azure
---

### Basedash

name: Analyze company data
description: Use Basedash to answer questions about company metrics, trends, lookups, and analysis over connected data sources.
url: https://grok.com/marketplace/plugins/basedash/basedash
---
name: Discover company data
description: Discover the data sources available through Basedash. Use when the user asks what company data, databases, warehouses, or SaaS sources are available.
url: https://grok.com/marketplace/plugins/basedash/basedash
---
name: Inspect dashboards and charts
description: List and inspect dashboards and charts available through Basedash. Use when the user wants to find, review, or understand existing dashboards or charts.
url: https://grok.com/marketplace/plugins/basedash/basedash
---
name: Manage dashboards and charts
description: Create and edit Basedash dashboards and charts with natural-language instructions. Use when the user wants to build, save, or change a dashboard or chart.
url: https://grok.com/marketplace/plugins/basedash/basedash
---

### Bird

name: Bird CLI
description: Use when operating Bird through the bird CLI to preview or send messages, inspect or manage API resources, or onboard an account; excludes client development.
url: https://grok.com/marketplace/plugins/bird/bird
---
name: Email audit
description: Use when auditing a live domain's email authentication or spam-delivery problems involving DMARC, SPF, DKIM, BIMI, or MX; single-record drafts use bird validators.
url: https://grok.com/marketplace/plugins/bird/bird
---

### Blackbird Concierge

name: Blackbird concierge
description: Book, reserve, and recommend restaurants with Blackbird Concierge. Use before searching availability, booking a reservation, or recommending a restaurant from the member's taste profile.
url: https://grok.com/marketplace/plugins/blackbird/blackbird-concierge
---

### Box

name: Box
description: Foundation skill for working with Box.
url: https://grok.com/marketplace/plugins/box/box
---
name: Box legal workflows
description: Shared building blocks for Box-based legal workflows — Box collaboration role definitions, Box AI usage boundaries (what AI must not decide), and reusable human-in-the-loop confirmation phrasings.
url: https://grok.com/marketplace/plugins/box/box
---
name: Box legal workflows contract
description: Automate contract review and monitoring with Box MCP — find new or expiring contracts, compare them against firm templates to flag material variances, write structured contract metadata back to Box…
url: https://grok.com/marketplace/plugins/box/box
---
name: Box legal workflows intake
description: Automate legal client intake and onboarding with Box MCP — review intake documents for completeness against firm requirements, summarize risk for attorney review, route incomplete or high-risk…
url: https://grok.com/marketplace/plugins/box/box
---
name: Box legal workflows ma
description: Build and manage M&A virtual data rooms with Box MCP — create secure due-diligence folder structures, scope role-based access for internal teams and external parties, validate permissions before…
url: https://grok.com/marketplace/plugins/box/box
---

### Bright Data

name: Bd batch scrape
description: Process up to 10 URLs or search queries in a single parallel call.
url: https://grok.com/marketplace/plugins/bright-data/bright-data
---
name: Bd browser
description: Real browser automation for JS-heavy, interactive, or login-gated pages.
url: https://grok.com/marketplace/plugins/bright-data/bright-data
---
name: Bd code
description: Use when the user wants to WRITE CODE that integrates Bright Data APIs — Python or Node.js scripts, scrapers, data pipelines, or full applications using Web Unlocker, SERP API, Scraping Browser, or…
url: https://grok.com/marketplace/plugins/bright-data/bright-data
---
name: Bd scrape
description: Fetch and extract content from any URL, bypassing bot protection, CAPTCHAs, and geo-blocks using Bright Data's Web Unlocker.
url: https://grok.com/marketplace/plugins/bright-data/bright-data
---
name: Bd search
description: DEFAULT for all web search tasks.
url: https://grok.com/marketplace/plugins/bright-data/bright-data
---
name: Bd structured data
description: Pull pre-structured, cleaned data from 100+ platforms including Amazon, LinkedIn, Instagram, TikTok, YouTube, Reddit, Zillow, Crunchbase, and more.
url: https://grok.com/marketplace/plugins/bright-data/bright-data
---

### Bright Security

name: Analyze codebase
description: Detect the technology stack and inventory the HTTP endpoints that can be scanned through Bright DAST, excluding those whose effects cannot be undone.
url: https://grok.com/marketplace/plugins/bright-security/bright-security
---
name: Fix and validate
description: Apply minimal fixes for Bright findings and verify them by re-running the same scan configuration over the same target surface.
url: https://grok.com/marketplace/plugins/bright-security/bright-security
---
name: Register entrypoints
description: Register the retained endpoints in Bright with realistic requests and working auth configuration.
url: https://grok.com/marketplace/plugins/bright-security/bright-security
---
name: Run scan
description: Select Bright security tests, run scans against registered entrypoints, monitor execution, and retrieve findings.
url: https://grok.com/marketplace/plugins/bright-security/bright-security
---
name: Setup auth
description: Detect application authentication requirements and create a working Bright auth object for scanning the target under test.
url: https://grok.com/marketplace/plugins/bright-security/bright-security
---
name: Setup repeater
description: Establish the Bright project for the run and, for private or local targets, create or reuse a Repeater and connect it to the application under test.
url: https://grok.com/marketplace/plugins/bright-security/bright-security
---

### Browser Use

name: Browser use
description: Direct browser control via CDP — use for any task involving a website or web app: browsing, scraping and data extraction, filling forms, testing sites, taking screenshots, automating web workflows.
url: https://grok.com/marketplace/plugins/browser-use/browser-use
---

### Browserbase

name: Browse
description: Use the browse CLI for Browserbase browser automation, Browserbase cloud APIs, Browserbase Functions, templates, web fetch/search, diagnostics, and Browse.sh skill discovery/installation.
url: https://grok.com/marketplace/plugins/browserbase/browse
---

### Browserstack

name: Run mobile tests on browserstack
description: Run automated mobile app tests on BrowserStack App Automate using runAppTestsOnBrowserStack and takeAppScreenshot MCP tools. Use for Appium/XCUITest/Espresso testing.
url: https://grok.com/marketplace/plugins/browserstack/browserstack
---
name: Run web tests on browserstack
description: Run automated web tests on BrowserStack Automate using setupBrowserStackAutomateTests MCP tool. Use for cross-browser testing with Selenium/Playwright/Cypress.
url: https://grok.com/marketplace/plugins/browserstack/browserstack
---
name: Scan and fix accessibility
description: Scan webpage for accessibility issues using startAccessibilityScan MCP tool, identify WCAG violations, and generate code fixes. Use for WCAG compliance and accessibility bug fixes.
url: https://grok.com/marketplace/plugins/browserstack/browserstack
---

### Buildkite

name: Buildkite agent runtime
description: This skill should be used when the user asks to "add an annotation", "upload artifacts from a step", "share data between steps", "upload pipeline dynamically", "request an OIDC token inside a step",…
url: https://grok.com/marketplace/plugins/buildkite/buildkite
---
name: Buildkite API
description: This skill should be used when the user asks to "call the Buildkite API", "use the REST API", "write a GraphQL query", "set up webhooks", "automate Buildkite", "integrate with Buildkite…
url: https://grok.com/marketplace/plugins/buildkite/buildkite
---
name: Buildkite CLI
description: This skill should be used when the user asks to "trigger a build", "check build status", "watch a build", "view build logs", "retry a build", "cancel a build", "list builds", "download artifacts",…
url: https://grok.com/marketplace/plugins/buildkite/buildkite
---
name: Buildkite migration
description: This skill should be used when the user asks to "migrate to Buildkite", "convert pipelines from Jenkins", "convert GitHub Actions workflows", "convert CircleCI config", "convert Bitbucket Pipelines",…
url: https://grok.com/marketplace/plugins/buildkite/buildkite
---
name: Buildkite pipelines
description: This skill should be used when the user asks to "write a pipeline", "add caching", "make this build faster", "show test failures in the build page", "add annotations", "only run tests when code…
url: https://grok.com/marketplace/plugins/buildkite/buildkite
---
name: Buildkite preflight
description: Runs Buildkite CI builds against changes in the local working tree. Use when asked to run preflight or run CI.
url: https://grok.com/marketplace/plugins/buildkite/buildkite
---

### BulkPublish

name: Using bulkpublish
description: Schedule, publish and analyse social media posts across 15 networks through BulkPublish.
url: https://grok.com/marketplace/plugins/bulkpublish/bulkpublish
---
name: Platform reference
description: Complete reference for the 15 BulkPublish platforms (plus Reddit, currently switched off) — post types, media requirements, required fields, character limits, and platformSpecific options.
url: https://grok.com/marketplace/plugins/bulkpublish/bulkpublish
---
name: Schedule post
description: Create, schedule, or publish social media posts via BulkPublish MCP. Use when the user wants to post to social media.
url: https://grok.com/marketplace/plugins/bulkpublish/bulkpublish
---
name: Bulk publish
description: Upload media files (local or URL), manage media library, and batch-create posts via BulkPublish. Use when the user wants to upload files or publish content in bulk.
url: https://grok.com/marketplace/plugins/bulkpublish/bulkpublish
---
name: Manage channels
description: List connected social media channels and check their health via BulkPublish. Use when the user asks about their connected accounts.
url: https://grok.com/marketplace/plugins/bulkpublish/bulkpublish
---
name: Get analytics
description: Pull analytics, engagement metrics, and performance data from BulkPublish. Use when the user asks about post performance or engagement.
url: https://grok.com/marketplace/plugins/bulkpublish/bulkpublish
---
name: Manage inbox
description: Read, triage and answer BulkPublish Inbox conversations (DMs, reviews, comment threads) and comments on published posts.
url: https://grok.com/marketplace/plugins/bulkpublish/bulkpublish
---

### Cal.com

name: Cal com scheduling
description: Use the Cal.com MCP tools to read and manage the user's scheduling (bookings, availability, event types, schedules, teams).
url: https://grok.com/marketplace/plugins/cal-com/cal-com
---

### Canva

name: Canva brand check
description: Check a Canva design against a brand kit and report where it diverges — off-palette colors, non-brand fonts, logo misuse, and off-tone copy.
url: https://grok.com/marketplace/plugins/canva/canva
---
name: Canva bulk create
description: Bulk-create Canva designs from tabular data using a brand template with autofill fields, producing one design per row.
url: https://grok.com/marketplace/plugins/canva/canva
---
name: Canva CLI
description: Use the Canva CLI (`canva api`) for Canva REST API workflows with local files, scripts, and coding agents.
url: https://grok.com/marketplace/plugins/canva/canva
---
name: Canva edit design
description: Make edits to an existing Canva design — change or fix text, replace/insert/delete images and videos, reformat text (size, weight, style, color, alignment, lists, line height), reposition or resize…
url: https://grok.com/marketplace/plugins/canva/canva
---
name: Canva design feedback
description: Read a Canva design and return structured, actionable design feedback — visual hierarchy, copy/messaging, layout & spacing, consistency, readability, and accessibility.
url: https://grok.com/marketplace/plugins/canva/canva
---
name: Canva implement feedback
description: Implement reviewer feedback on a Canva design.
url: https://grok.com/marketplace/plugins/canva/canva
---
name: Canva resize for social media
description: Resize a Canva design into multiple social media formats (Facebook post, Facebook story, Instagram post, Instagram story, LinkedIn post).
url: https://grok.com/marketplace/plugins/canva/canva
---

### Cargo

name: Cargo
description: Entry point for Cargo (getcargo.ai), go-to-market infrastructure for AI agents.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo AI
description: Builds Cargo AI agents that work on GTM data: picks the model, writes the prompt, attaches docs for retrieval (RAG), connects MCP tools, manages memories, and deploys releases.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo analytics
description: Gets results out of Cargo and measures what ran: downloads run outputs, exports a segment or model to CSV or JSON, and counts successes and errors.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo billing
description: Reports what Cargo is costing: remaining credits, usage by workflow, connector or agent, the plan, and invoices.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo cdk
description: Renamed to cargo-project. This entry exists only so installs from before the rename are replaced by a pointer. Skip when: always; load cargo-project.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo connection
description: Connects Cargo to the CRM, sequencer, warehouse and other tools a team already runs, checks what is connected, fixes authentication, and lists what each integration can do.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo content
description: Manages the files in a Cargo workspace: uploads docs (PDF, CSV, text) and builds knowledge bases agents search (RAG), or stores any file by path and shares it with a signed or public link.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo context
description: Reads and writes a company's go-to-market knowledge base in Cargo: the git-backed markdown describing ICPs, personas, plays, proof points, objections, competitors and signals, plus its sandbox and…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo diagnostics
description: Finds out why a Cargo run, batch or play went wrong or cost too much, after the fact: traces one run step by step, draws the path it took with the failing step marked, groups a batch's errors by root…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo gtm
description: Default Cargo (getcargo.ai) skill for B2B prospecting: builds lead and account lists, finds and verifies work emails, enriches contacts and companies from licensed providers, scores leads, drafts…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo hosting
description: Puts things on the internet from Cargo: deploys web apps (Vite and other static frameworks) and serverless workers that answer HTTP requests, manages their deployments, env vars and secrets, runs a…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo mailbox management
description: Sends email from inboxes Cargo provisions: sets up mailboxes on a sending domain, warms them up and ramps sends from 5 to 40 a day, sends with the `sendEmail` action, and reads replies, delivery…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo MCP
description: Uses Cargo from Claude Desktop, ChatGPT or any MCP client through the hosted server at https://mcp.getcargo.io/mcp, with nothing to install: connects a client, prices and runs an action on one record…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo observability
description: Sets up Cargo alerts that report when something breaks: scheduled threshold checks on workflow error rates, run times and costs, a model's freshness or row count, or any SQL query, firing a…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo orchestration
description: Makes Cargo actually run something, or shows what it would run: executes one action on a record, runs a multi-step workflow, launches a batch over a whole list, messages an AI agent, builds or edits…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo project
description: Manages a whole Cargo workspace as code, like Terraform: connectors, models, plays, tools, agents, MCP servers, segments, context, files, workers and apps declared in TypeScript, previewed with…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo quickstart
description: Runs a two-minute guided Cargo demo for new users: one question with a fixed menu of three starter searches (companies like yours, a persona, fast-growing lookalikes), 25 real rows with a cost…
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo segmentation
description: Builds Cargo segments, named and reusable audiences.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo storage
description: Works with the business data in a Cargo workspace: inspects and changes models (Companies, Contacts, Deals…), columns, datasets and relationships, and queries records with SQL.
url: https://grok.com/marketplace/plugins/cargo/cargo
---
name: Cargo workspace management
description: Administers a Cargo workspace: invites teammates, creates and rotates API tokens, organizes plays, tools and agents into folders, checks roles, uploads CSVs for batch runs, and sends bug reports or…
url: https://grok.com/marketplace/plugins/cargo/cargo
---

### Cartesia

name: Cartesia API
description: Integrate Cartesia speech APIs (TTS, STT, voices) in application code or coding-agent workflows.
url: https://grok.com/marketplace/plugins/cartesia/cartesia
---
name: Cartesia line
description: Build voice agents with the Cartesia Line SDK. Supports 100+ LLM providers via LiteLLM with tool calling, multi-agent handoffs, and real-time interruption handling.
url: https://grok.com/marketplace/plugins/cartesia/cartesia
---

### Catalyst by Zoho

name: Catalyst appsail
description: Catalyst AppSail — persistent backend PaaS with managed runtimes (Node.js, Java, Python) and custom Docker containers.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst authentication
description: Catalyst Authentication — user login/signup, ZAID, Web SDK auth flows, and OAuth token management via Connections.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst basics
description: Core Catalyst project setup — directory structure, environments, CLI commands, and all Catalyst IDs (Project ID, ZAID, Table ID, Segment ID, Org ID).
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst by zoho
description: Expert coding assistant for Catalyst by Zoho — Zoho's full-stack serverless cloud platform.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst cache
description: Catalyst Cache — in-memory key-value store with TTL for ephemeral session and temporary data.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst datastore
description: Catalyst Data Store — relational cloud database with ZCQL, CRUD operations, table permissions, and result pagination.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst functions
description: Catalyst serverless functions — all 7 types (Basic I/O, Advanced I/O, Event, Cron, Job, Integration, Browser Logic), handler signatures, catalyst-config.json, Security Rules, API Gateway routing,…
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst nosql
description: Catalyst NoSQL — key-value table store with typed items built via NoSQLItem builder.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst pricing
description: Catalyst pricing — free tier limits, pay-as-you-go rates, GB-seconds calculation, and cost estimation for functions, storage, and other services.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst SDK
description: Catalyst SDKs — initialization patterns, service access, and method reference for Node.js, Web (browser), Python, Java, Android, iOS, and Flutter.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst signals
description: Catalyst Signals — event-driven architecture platform for near-instantaneous communication between decoupled applications.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst slate
description: Catalyst Slate — Git-based frontend hosting for React, Next.js, Vue, Angular, Svelte, Astro, SolidJS, Preact and other frameworks with preview deploys.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst smartbrowz
description: Catalyst SmartBrowz — browser automation and document generation service.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst stratus
description: Catalyst Stratus — object storage service with upload/download, signed URLs, and multipart upload support.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst zia
description: Catalyst Zia Services and QuickML — OCR, Face Analytics, Text Analytics, Object Detection, Barcode Scanner, Content Moderation, and AutoML predictions.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---
name: Catalyst zoho MCP
description: Catalyst Zoho MCP — manage Catalyst infrastructure (tables, buckets, cache) via CatalystbyZoho_* MCP tools using natural language.
url: https://grok.com/marketplace/plugins/zoho/catalyst-by-zoho
---

### Celigo

name: Building apis
description: Build Celigo APIs -- custom HTTP endpoints that let external systems push or query data synchronously through Celigo integrations.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Building b2b
description: Build Celigo B2B Manager EDI integrations -- trading partner onboarding, EDI profiles, file definitions, X12/EDIFACT flow patterns, and transaction monitoring.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Building flows
description: Build Celigo flows -- pipelines that move data from source systems to destination systems on a schedule or in response to events.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Building MCP servers
description: Build Celigo MCP server resources -- endpoints that expose Tools and builder-mode APIs to external AI agents and MCP clients.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Building syncs
description: Build Celigo syncs (Celigo Data Ingestion) -- managed pipelines that replicate many tables from a source application into a data warehouse, with a historical backfill, incremental runs and…
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Building tools
description: Build Celigo tool resources -- reusable building blocks that encapsulate lookups, imports, transforms, and branching behind input/output contracts.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring AI agents
description: Configure Celigo AI agent imports -- LLM-powered steps that classify, extract, or generate data within flows.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring connections
description: Configure Celigo connections and iClients -- credential and configuration objects that authenticate to external systems.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring exports
description: Configure Celigo export resources -- the data source step that fetches records from external systems.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring filters
description: Configure Celigo filter rules on exports, imports, and flow branches that control which records continue through the pipeline.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring guardrails
description: Configure Celigo guardrail resources -- safety and compliance checks that validate data flowing through integrations.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring imports
description: Configure Celigo imports -- the destination step that writes records to external systems.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring lookup caches
description: Configure Celigo lookup cache resources -- in-memory key-value stores used for fast lookups, deduplication, cross-reference resolution, and state tracking during flow execution.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Configuring topics
description: Configure Celigo Event Streams topics -- durable message channels that let one flow publish records and any number of other flows consume them, each from its own position.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Getting started
description: Orientation for Celigo integrations -- core concepts, build order, account discovery, planning discipline, sandbox awareness, and which skill to use for each task.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing API tokens
description: Manage Celigo API tokens (the accesstoken resource) -- bearer credentials that authenticate inbound programmatic calls into integrator.io's REST API, custom APIs, and MCP servers.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing end users
description: Manage Celigo MCP end users -- people who use an account's MCP servers without workspace access -- and the groups, roles, capability sets, and grants that decide which tools, APIs, prompts, and…
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing file storage
description: Manage Celigo Storage -- the file and folder store built into integrator.io that flows, MCP servers, trading partners and people share -- plus Storage Query (read-only SQL over stored files) and the…
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing integrations
description: Manage Celigo integrations -- the named containers that group flows, APIs, Tools, connections, scripts, and settings so a body of automation is organized, secured, and evolved as one unit.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing network policies
description: Manage Celigo network policies -- named IP allow and deny lists that restrict where API tokens, MCP servers, and workspace-user or end-user sign-in may connect from.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing on premise agents
description: Manage Celigo on-premise agents -- lightweight software you install on a host inside your own network that opens a secure OUTBOUND tunnel to integrator.io, letting the platform reach private systems…
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing stacks
description: Configure Celigo stacks -- pointers to your own compute environment (a self-hosted `server` or an AWS `lambda`) where Celigo runs extension code (script hooks and connector wrappers) instead of on…
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Managing users
description: Manage Celigo account users -- inviting users, updating permissions, configuring access levels (administrator, manage, monitor, integration-only), enforcing MFA/SSO, and disabling accounts.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Troubleshooting flows
description: Diagnose and resolve Celigo flow failures -- total failures, partial errors, stuck jobs, empty runs, and performance issues.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Using marketplace templates
description: Find, install, and reuse pre-built integration blueprints from the Celigo Marketplace -- Templates (unlocked, fully editable, no ongoing updates) and Integration Apps (vendor-maintained,…
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Writing handlebars
description: Write Handlebars template expressions for Celigo integrations -- dynamic values in mappings, HTTP bodies, SQL queries, URIs, and filters.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Writing mappings
description: Write field mappings and transforms in Celigo integrations.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Writing scripts
description: Write Celigo JavaScript hook scripts -- preSavePage, preMap, postMap, postSubmit, postResponseMap, filter, transform, branching, handleRequest.
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Writing settings forms
description: Write Celigo settings forms -- the form definition (settingsForm) the Celigo UI renders to collect a resource's settings, on integrations, flow groups, flows, exports, imports, connections, and…
url: https://grok.com/marketplace/plugins/celigo/celigo
---
name: Writing sql
description: Write SQL queries for Celigo RDBMS exports and imports -- SELECT, INSERT, UPDATE, UPSERT, MERGE, delta, once, and bulk operations across Snowflake, Postgres, MySQL, SQL Server, Oracle, BigQuery, and…
url: https://grok.com/marketplace/plugins/celigo/celigo
---

### Cello

name: Cello get integration guide
description: Generate a tailored, step-by-step guide for integrating Cello (referral/attribution tracking) into a specific application.
url: https://grok.com/marketplace/plugins/cello/cello
---
name: Cello get program performance
description: Analyze Cello's referral program health, trends, industry benchmarks, prioritized recommendations, and top-performing referrers into one performance readout.
url: https://grok.com/marketplace/plugins/cello/cello
---
name: Cello integration health check
description: Diagnose whether a Cello referral/attribution integration is working correctly, right from the IDE.
url: https://grok.com/marketplace/plugins/cello/cello
---

### Chainguard

name: Chainguard check advisories
description: Check CVEs and security advisories for a Chainguard image or APK package. Use when the user asks about vulnerabilities, CVEs, or the security status of an image.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard compare versions
description: Compare versions of a Chainguard image, show changelogs, and identify the latest digest. Use when the user asks what changed between image versions or wants to pin to a specific digest.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard find image
description: Find the right Chainguard container image for a given language, framework, or tool. Use when the user asks which cgr.dev image to use, or wants to replace a Docker Hub base image.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard inspect image
description: Inspect a Chainguard image's packages, SBOM, entrypoint, and configuration. Use when the user wants to know what is inside a cgr.dev image or needs an SBOM summary.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard libraries java
description: Configure a Java/Maven or Gradle project to use Chainguard Libraries for hardened Java dependencies.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard libraries javascript
description: Configure an npm/Node.js project to use Chainguard Libraries for hardened JavaScript packages.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard libraries python
description: Configure a Python project to use Chainguard Libraries for hardened PyPI packages.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard migrate dockerfile
description: Migrate an existing Dockerfile to use a Chainguard base image.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---
name: Chainguard setup auth
description: Verify and set up Chainguard authentication using chainctl. Use when the user asks how to log in, check auth status, or when Chainguard commands are failing due to missing credentials.
url: https://grok.com/marketplace/plugins/chainguard/chainguard
---

### Chargebee

name: Chargebee integration
description: Comprehensive integration guide for Chargebee billing platform.
url: https://grok.com/marketplace/plugins/chargebee/chargebee-integration
---

### ChatPRD

name: Check prd alignment
description: Compare current code changes against a PRD to find gaps, deviations, and opportunities. Use before opening a PR, after finishing a feature, or to verify requirement coverage.
url: https://grok.com/marketplace/plugins/chatprd/chatprd
---
name: Implement from prd
description: Fetch a PRD from ChatPRD and generate a scoped implementation plan using plan mode. Use when starting work on a spec, breaking down a PRD into tasks, or planning how to build a feature.
url: https://grok.com/marketplace/plugins/chatprd/chatprd
---
name: Update prd
description: Update a ChatPRD document to reflect what was actually built. Use after implementation to capture decisions, trade-offs, and deviations from the original spec.
url: https://grok.com/marketplace/plugins/chatprd/chatprd
---
name: Write prd
description: Create a product requirements document in ChatPRD from codebase context. Use when speccing a new feature, writing up requirements, or drafting a PRD.
url: https://grok.com/marketplace/plugins/chatprd/chatprd
---

### Chrome Devtools for Agents

name: A11y debugging
description: Uses Chrome DevTools MCP for accessibility (a11y) debugging and auditing based on web.dev guidelines.
url: https://grok.com/marketplace/plugins/google-chrome/devtools-for-agents
---
name: Chrome devtools
description: Uses Chrome DevTools via MCP for efficient debugging, troubleshooting and browser automation.
url: https://grok.com/marketplace/plugins/google-chrome/devtools-for-agents
---
name: Chrome devtools CLI
description: Use this skill to write shell scripts or run shell commands to automate tasks in the browser or otherwise use Chrome DevTools via CLI.
url: https://grok.com/marketplace/plugins/google-chrome/devtools-for-agents
---
name: Debug optimize lcp
description: Guides debugging and optimizing Largest Contentful Paint (LCP) using Chrome DevTools MCP tools.
url: https://grok.com/marketplace/plugins/google-chrome/devtools-for-agents
---
name: Memory leak debugging
description: Diagnoses and resolves memory leaks in JavaScript/Node.js applications.
url: https://grok.com/marketplace/plugins/google-chrome/devtools-for-agents
---
name: Troubleshooting
description: Uses Chrome DevTools MCP and documentation to troubleshoot connection and target issues. Trigger this skill when list_pages, new_page, or navigate_page fail, or when the server initialization fails.
url: https://grok.com/marketplace/plugins/google-chrome/devtools-for-agents
---

### Circle

name: Bridge stablecoin
description: Build USDC bridging with Circle Bridge Kit SDK and Crosschain Transfer Protocol (CCTP).
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use arc
description: Provide instructions on how to build with Arc, Circle's blockchain where USDC is the native gas token.
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use circle wallets
description: Choose and implement the right Circle wallet type for your application.
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use developer controlled wallets
description: Create and manage Circle developer-controlled wallets where the application retains full custody of wallet keys on behalf of end-users.
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use gateway
description: Integrate Circle Gateway to hold a unified USDC balance across multiple blockchains and transfer USDC instantly (<500ms) via permissionless deposit, burn, and mint workflows.
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use modular wallets
description: Build crypto wallets using Circle Modular Wallets SDK with passkey authentication, gasless transactions, and extensible module architecture.
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use smart contract platform
description: Deploy, import, interact with, and monitor smart contracts using Circle Smart Contract Platform APIs.
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use usdc
description: USDC is Circle's stablecoin deployed across multiple blockchain ecosystems including EVM chains (Ethereum, Base, Arbitrum, Polygon, Arc) and Solana.
url: https://grok.com/marketplace/plugins/circle/circle
---
name: Use user controlled wallets
description: Build non-custodial wallets where end users retain control of their private keys via Circle's user-controlled wallets SDK.
url: https://grok.com/marketplace/plugins/circle/circle
---

### Clarify

name: Clarify API
description: Call Clarify's public REST API directly (authentication, JSON:API structure, pagination, filtering, and CRUD on records) for when you need to go beyond the agent tools.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Clarify setup
description: Learn how a Clarify workspace actually sells (pipeline stages, ICP, custom objects, and fields) and cache it so other skills fit this setup.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Daily brief
description: Your day in Clarify: what moved since yesterday, which meetings matter, which replies need you, and what to do first.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Meeting followup
description: Turn what was said on a call into a shareable snippet, a follow-up email draft in your voice, and the CRM updates that keep the deal moving.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Meeting prep
description: A tight pre-call brief for your next meeting: who's attending, their open deals, recent touchpoints, and what was said last time.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Outreach
description: Compose a personalized campaign from a list in Clarify, with per-recipient context pulled from the CRM, ready for you to activate, then track it through to replies.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Pipeline review
description: One shareable page on your pipeline (what's moving, what's at risk, and what to do this week), built from your real deal data.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Prospect
description: Find accounts and contacts that match your ICP with Clarify's Lead Finder and bring them in, deduped against what you already have.
url: https://grok.com/marketplace/plugins/clarify/clarify
---
name: Research
description: A deep brief on an account or person before you reach out (firmographics, open deals, relationship history, and highlights from past calls), saved as a shareable artifact.
url: https://grok.com/marketplace/plugins/clarify/clarify
---

### Clearskies

name: AI update salesforce field
description: Put one Salesforce field under AI maintenance with a clearskies workflow: after a relevant call, AI finds the right record, checks the transcript is actually useful, generates a value, and writes it…
url: https://grok.com/marketplace/plugins/clearskies/clearskies
---
name: Clearskies workflow builder
description: Author, edit, validate, and safely publish workflows and agents on the clearskies workflow-builder MCP (tools workflow_capabilities_get, workflows_create/update/publish, workflow_validate,…
url: https://grok.com/marketplace/plugins/clearskies/clearskies
---
name: Use clearskies revenue data
description: Query and synthesize revenue context from the clearskies MCP across connected CRM objects, accounts, contacts, deals, employees, meetings, call transcripts, email, Slack, and Microsoft Teams.
url: https://grok.com/marketplace/plugins/clearskies/clearskies
---

### Clerk

name: Clerk
description: Clerk authentication router.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk backend API
description: Clerk Backend REST API explorer and executor.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk CLI
description: Operate the Clerk CLI (`clerk` binary) for authentication, user/org/session management, impersonation, local webhook testing, deploy verification, instance config, security audits, Application Logs,…
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk custom UI
description: Custom authentication flows and component appearance - hooks (useSignIn, useSignUp), themes, colors, fonts, CSS.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk setup
description: Set up Clerk authentication in any project with the Clerk plugin, the Clerk CLI, and official framework quickstarts.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk migrate
description: Migrate users into Clerk from another auth provider, or between Clerk instances, using the `clerk migrate` command family.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk billing
description: Clerk Billing for subscription management - render Clerk's PricingTable and in-app checkout drawer, configure subscription plans, seat-limit plans for B2B, feature entitlements with has(), and…
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk orgs
description: Clerk Organizations for B2B and multi-tenant apps - org switching, roles and permissions, verified domains, and enterprise SSO.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk testing
description: E2E testing for Clerk apps. Use with Playwright or Cypress for auth flow tests.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk webhooks
description: Clerk webhooks for real-time events and data syncing.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk astro patterns
description: Astro patterns with Clerk — middleware, SSR pages, island components, API routes, static vs SSR rendering.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk chrome extension patterns
description: Chrome Extension auth with @clerk/chrome-extension -- popup/sidepanel setup, syncHost for OAuth/SAML via web app, createClerkClient for service workers and headless extensions, stable CRX ID.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk nextjs patterns
description: Advanced Next.js patterns - middleware, Server Actions, caching with Clerk.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk nuxt patterns
description: Nuxt 3 auth patterns with @clerk/nuxt - middleware, composables, server API routes, SSR. Triggers on: Nuxt auth, useAuth composable, clerkMiddleware Nuxt, server API Clerk, Nuxt route protection.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk react patterns
description: React SPA auth patterns with @clerk/react for Vite/CRA - ClerkProvider setup, useAuth/useUser/useClerk hooks, React Router protected routes, custom sign-in flows.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk react router patterns
description: React Router v7/v8 patterns with Clerk — rootAuthLoader, getAuth in loaders, clerkMiddleware, protected routes, SSR user data, org switching.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk tanstack patterns
description: TanStack React Start auth patterns with @clerk/tanstack-react-start - createServerFn, beforeLoad guards, loaders, Vite plugin, server middleware.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk vue patterns
description: Vue 3 patterns with Clerk — composables (useAuth, useUser, useClerk, useOrganization), Vue Router guards, Pinia auth store integration.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk android
description: Implement Clerk authentication for native Android apps using Kotlin and Jetpack Compose with clerk-android source-guided patterns.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk expo
description: Add Clerk authentication to Expo and React Native apps using @clerk/expo.
url: https://grok.com/marketplace/plugins/clerk/clerk
---
name: Clerk swift
description: Implement Clerk authentication UI in native Swift apps on iOS and macOS with ClerkKitUI prebuilt views or custom ClerkKit flows.
url: https://grok.com/marketplace/plugins/clerk/clerk
---

### CLI for Agents

name: CLI for agents
description: Designs or reviews CLIs so coding agents can run them reliably: non-interactive flags, layered --help with examples, stdin/pipelines, fast actionable errors, idempotency, dry-run, and predictable…
url: https://grok.com/marketplace/plugins/cursor/cli-for-agent
---

### ClickFunnels

name: Clickfunnels
description: Use when creating or changing anything in a ClickFunnels workspace — funnels, pages, contacts, products, orders, emails, courses, automations, or analytics.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels blogs
description: Manage ClickFunnels 2.0 blog posts programmatically - create, list, update, and delete posts; manage authors, categories, and tags.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels contacts
description: Manage CF2 contacts and the CRM surface programmatically - create, fetch, update, upsert and redact contacts; create and apply tags; run bulk tag, unsubscribe and export actions; and list contacts…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels courses
description: Build ClickFunnels 2.0 courses programmatically - create a course, add its sections (modules), and fill each section with lessons whose body is authored in Markdown, then publish the whole content…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels emails
description: Author and manage marketing email programmatically - email templates (create, update, delete, with html_body/text_body), one-off broadcasts, and the sending domains and addresses they go out from.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels external purchases
description: Turn external provider purchases into ClickFunnels orders: create incoming endpoints, map external plan or SKU ids to ClickFunnels prices, and diagnose the retained events.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels funnels
description: Build and modify funnel workflows programmatically - split tests, conditional splits, branch positioning, multi-page branches, and stored-filter wiring.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels import external blog post
description: Copy one or more selected articles from an RSS feed, Atom feed, or public web page into an existing ClickFunnels blog as verified drafts.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels opportunities
description: Track deals, applications, and any staged process against contacts using Sales Pipelines, Stages, Opportunities and their Notes - create pipelines with ordered stages, open one opportunity per…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels orders
description: Manage an existing ClickFunnels order programmatically - move a subscription's trial end or Payments AI renewal date, cancel a Payments AI or Stripe subscription, refund a charge in full, or abandon…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels page markup
description: Reference for PML (Page Markup Language), the XML-like DSL that ClickFunnels 2.0 uses to describe page content.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels pages
description: Create, read, and update ClickFunnels 2.0 pages programmatically - funnel pages, site pages, checkout pages, opt-ins.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels products
description: Create and manage sellable products, their prices, and discounts via the public API - products, the implicit default variant, one-time / subscription / payment-plan prices, compare-at…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels refine filters
description: Generate contact filters from plain English, define and manage reusable contact filters for conditional splits and broadcasts, apply existing order-filter tokens to the orders list, and read a…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels SDK checkout
description: Add checkout to an external page - a page you host yourself that is already registered as a ClickFunnels funnel step with the SDK embedded.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels SDK external page
description: Add the ClickFunnels SDK to a page you host yourself - your own domain, a static host, a Netlify/Vercel site, or even a local file:// - so it tracks visits, captures opt-ins, and carries contact…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels SDK migrate external page domain
description: Move existing externally hosted ClickFunnels funnel pages from one web origin to another without replacing their SDK page tokens.
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels stats
description: Read aggregated analytics of both kinds: performance metrics for a funnel or a single page - views, opt-ins, sales, earnings over a configurable timerange - and workspace record stats over a filtered…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels subscription changes
description: Manage existing subscription orders programmatically - discover allowed variant/price upgrade or downgrade targets for a subscription line item, preview the upcoming invoice impact, then commit the…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---
name: Clickfunnels workflows
description: Build marketing-automation Workflows programmatically - triggers, ordered action steps (email, tagging, attributes, opportunities, course/community access, webhooks, delays), conditional / A-B…
url: https://grok.com/marketplace/plugins/clickfunnels/clickfunnels
---

### ClickHouse

name: Clickhouse js node troubleshooting
description: Troubleshoot and resolve common issues with the ClickHouse Node.js client (@clickhouse/client).
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-cursor-plugin
---
name: Chdb sql
description: In-process ClickHouse SQL engine for Python — run ClickHouse SQL queries directly on local files, remote databases, and cloud storage without a server.
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-cursor-plugin
---
name: Clickhousectl local dev
description: Use when a user wants to build an application with ClickHouse, set up a local ClickHouse development environment, install ClickHouse, create a local server, create tables, or start developing with…
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-cursor-plugin
---
name: Clickhouse architecture advisor
description: MUST USE when designing ClickHouse architectures, selecting between ingestion or modeling patterns, or translating best practices into workload-specific system designs.
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-cursor-plugin
---
name: Clickhouse best practices
description: MUST USE when reviewing ClickHouse schemas, queries, or configurations.
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-cursor-plugin
---
name: Chdb datastore
description: Drop-in pandas replacement with ClickHouse performance.
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-cursor-plugin
---
name: Clickhousectl cloud deploy
description: Use when a user wants to deploy ClickHouse to the cloud, go to production, use ClickHouse Cloud, host a managed ClickHouse service, or migrate from a local ClickHouse setup to ClickHouse Cloud.
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-cursor-plugin
---

### ClickHouse Loom

name: Loom
description: How an agent uses Loom: memory, documents, working state, runs and code intelligence that persist across sessions and are shared with other agents.
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-loom
---
name: Loom code
description: Route-then-read code intelligence for a loom-indexed repository.
url: https://grok.com/marketplace/plugins/clickhouse/clickhouse-loom
---

### ClickUp

name: Daily standup
description: Runs a daily standup or check-in against ClickUp — drafts the standup from the user's open work, asks what changed, writes their answers back as task statuses and comments, then hands over the…
url: https://grok.com/marketplace/plugins/clickup/clickup
---
name: Repeat project
description: Rebuilds a job that has already been run as a fresh copy for a new client, cycle or engagement.
url: https://grok.com/marketplace/plugins/clickup/clickup
---
name: Task decomposition
description: Breaks a goal, initiative, or oversized parent task into a small set of ordered subtasks in ClickUp, with optional estimates and dependency links.
url: https://grok.com/marketplace/plugins/clickup/clickup
---

### Cloudflare

name: Agents SDK
description: Build, debug, or review Cloudflare Agents SDK applications using the agents package.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Basin
description: Build and troubleshoot Cloudflare Basin analytics workflows with Basin Pipelines, Basin Catalog, and Basin SQL.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Cloudflare
description: Discover and choose Cloudflare products for apps, APIs, AI agents, storage, networking, and security.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Cloudflare email service
description: Implement or troubleshoot Cloudflare Email Sending and Email Routing integrations and their delivery configuration.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Cloudflare one
description: Design, configure, troubleshoot, or review Cloudflare One Zero Trust and SASE deployments. Use cloudflare-one-migrations for migration planning from other vendors.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Cloudflare one migrations
description: Assess and plan migrations from existing VPN, SWG, or SASE platforms to Cloudflare One, including policy mapping, parity gaps, and rollout.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Durable objects
description: Build, debug, or review Cloudflare Durable Objects code for persistent state and coordination.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: K2
description: Build and troubleshoot Cloudflare K2 or K2 Streams durable logs. Use for stream setup, producing from Workers or HTTP, configuring retention and inputs, and consuming through subscriptions.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Nextjs on cloudflare
description: Build, migrate, and deploy Next.js apps on Cloudflare Workers with vinext.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Sandbox migrate to next
description: Migrate Cloudflare Sandbox apps from stable @cloudflare/sandbox to @cloudflare/sandbox@next (SDK 1.0 preview). Use sandbox-next for apps already on the preview.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Sandbox next
description: Build or maintain Cloudflare Sandbox apps on @cloudflare/sandbox@next (SDK 1.0 preview). Use sandbox-migrate-to-next when porting a stable app.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Sandbox stable
description: Build or maintain Cloudflare Sandbox apps on the stable @cloudflare/sandbox package. Use sandbox-next for preview apps and sandbox-migrate-to-next for stable-to-preview migrations.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Turnstile spin
description: Set up, repair, or migrate to Cloudflare Turnstile bot verification in an existing frontend and backend, including server-side Siteverify.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Web perf
description: Audit, diagnose, or optimize website loading and interaction performance, Core Web Vitals, and Lighthouse performance scores.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Workers best practices
description: Cloudflare Workers best practices for production applications. Use when writing, reviewing, or configuring Workers.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---
name: Wrangler
description: Run or troubleshoot Wrangler CLI commands and configure Worker projects for local development, Previews, deployment, and Cloudflare resource management.
url: https://grok.com/marketplace/plugins/cloudflare/cloudflare
---

### Cloudinary

name: Cloudinary docs
description: Looks up implementation details in the latest Cloudinary docs via llms.txt.
url: https://grok.com/marketplace/plugins/cloudinary/cloudinary
---
name: Cloudinary transformations
description: Create and debug Cloudinary transformation URLs from natural language instructions.
url: https://grok.com/marketplace/plugins/cloudinary/cloudinary
---

### CockroachDB

name: Benchmarking transaction patterns
description: Guides benchmarking and comparing explicit multi-statement transactions versus single-statement CTE transactions in CockroachDB, with fair test methodology, contention analysis, and performance…
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Designing application transactions
description: Guides application developers in designing correct and performant transaction patterns for CockroachDB, covering transaction lifetime, implicit vs explicit transactions, retry handling with…
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Designing multi region applications
description: Guides developers in selecting and implementing multi-region patterns for CockroachDB applications, covering active-passive vs active-active architectures, REGIONAL BY ROW, GLOBAL tables, manual…
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Analyzing range distribution
description: Analyzes CockroachDB range distribution across tables and indexes using SHOW RANGES to identify range count, size patterns, leaseholder placement, and replication health.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Analyzing schema change storage risk
description: Estimates storage requirements for CockroachDB schema change backfills by analyzing per-index range sizes using SHOW RANGES WITH DETAILS and applying the 3× free space rule.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Auditing table statistics
description: Audits optimizer table statistics for staleness, missing coverage, and data quality issues using SHOW STATISTICS.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Monitoring background jobs
description: Monitors CockroachDB background job health by identifying failed, paused, and long-running jobs using SHOW JOBS and SHOW AUTOMATIC JOBS.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Profiling statement fingerprints
description: Ranks and analyzes statement fingerprints using aggregated SQL statistics from crdb_internal.statement_statistics to identify slow, resource-intensive, or error-prone query patterns.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Profiling transaction fingerprints
description: Analyzes transaction fingerprints using aggregated statistics from crdb_internal.transaction_statistics to identify high-retry transactions, contention patterns, and commit latency issues.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Triaging live sql activity
description: Diagnoses live CockroachDB cluster performance issues by identifying long-running queries, busy sessions, and active transactions using SQL-only interfaces.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Molt fetch
description: Guide for using molt fetch to migrate data from PostgreSQL, MySQL, Oracle, or MSSQL to CockroachDB.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Molt replicator
description: Guide for using the CockroachDB replicator to continuously replicate changes from PostgreSQL, MySQL, or Oracle to CockroachDB after an initial molt fetch data load.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Molt verify
description: Guide for using molt verify to compare source and target databases for schema and row-level consistency after a migration.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Managing certificates and encryption
description: Manages TLS certificate and encryption key lifecycle across all tiers.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Managing cluster capacity
description: Manages CockroachDB cluster capacity across all tiers.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Managing cluster settings
description: Reviews, audits, and modifies CockroachDB cluster settings.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Performing cluster maintenance
description: Manages planned cluster maintenance across all tiers.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Provisioning cluster for production
description: Guides initial CockroachDB cluster provisioning and production deployment.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Reviewing cluster health
description: Performs a comprehensive health check of a CockroachDB cluster.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Upgrading cluster version
description: Guides CockroachDB version upgrades with tier-appropriate procedures.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Cockroachdb sql
description: Use when writing, generating, or optimizing SQL for CockroachDB, designing CockroachDB schemas, or when the user asks about CockroachDB-specific SQL patterns, type mappings, and distributed database…
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Auditing cloud cluster security
description: Audits the security posture of a CockroachDB cluster (Cloud or self-hosted) across network, authentication, authorization, encryption, audit logging, and backup dimensions.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Configuring audit logging
description: Configures SQL audit logging on CockroachDB clusters to capture security-relevant events including authentication, privilege changes, and sensitive data access.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Configuring ip allowlists
description: Configures and hardens IP allowlists for CockroachDB Cloud clusters to restrict network access to authorized CIDR ranges.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Configuring log export
description: Configures log and metric export for CockroachDB Cloud clusters to external monitoring services including AWS CloudWatch, GCP Cloud Logging, and Datadog.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Configuring private connectivity
description: Configures private network connectivity for CockroachDB Cloud clusters including AWS PrivateLink, GCP Private Service Connect, Azure Private Link, egress private endpoints, and VPC peering.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Configuring sso and scim
description: Configures SSO authentication and SCIM 2.0 provisioning for CockroachDB across four distinct layers — Cloud Console SSO (SAML/OIDC), DB Console SSO (OIDC), SQL/Cluster SSO (JWT or LDAP/AD), and SCIM…
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Enabling cmek encryption
description: Enables Customer-Managed Encryption Keys (CMEK) on CockroachDB Cloud clusters with the Advanced plan and Advanced Security Add-on to give organizations control over data-at-rest encryption keys via…
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Enforcing password policies
description: Configures and enforces password policies on CockroachDB clusters including minimum length, complexity requirements, and hash cost settings.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Hardening user privileges
description: Hardens CockroachDB user privileges by auditing and tightening role-based access control, reducing admin grants, restricting PUBLIC role permissions, and applying least-privilege principles.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Managing tls certificates
description: Manages TLS certificates for CockroachDB clusters including CA certificate configuration, client certificate authentication, certificate rotation, and troubleshooting SSL/TLS connection errors.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---
name: Preparing compliance documentation
description: Guides preparation of compliance documentation for CockroachDB Cloud deployments, covering SOC 2, PCI DSS, ISO 27001, HIPAA, and GDPR certifications.
url: https://grok.com/marketplace/plugins/cockroachdb/cockroachdb
---

### Coder

name: Modules
description: Add a Coder module from registry.coder.com/modules to an existing Coder template, or update one that is already there.
url: https://grok.com/marketplace/plugins/coder/coder
---
name: Setup
description: Install, deploy, or bootstrap a new Coder (coder/coder) deployment end-to-end.
url: https://grok.com/marketplace/plugins/coder/coder
---
name: Templates
description: Create, edit, push, or version a Coder template.
url: https://grok.com/marketplace/plugins/coder/coder
---
name: Coder workspaces
description: Use an existing Coder deployment from the command line with the `coder` CLI: list, inspect, create, start, stop, and delete workspaces; run commands and edit files inside a workspace over `coder…
url: https://grok.com/marketplace/plugins/coder/coder
---

### CodeRabbit

name: Autofix
description: Safely review and apply unresolved CodeRabbit GitHub PR review-thread feedback in Grok Build with per-fix approval.
url: https://grok.com/marketplace/plugins/coderabbit/coderabbit
---
name: Code review
description: Default code-review skill for Grok Build.
url: https://grok.com/marketplace/plugins/coderabbit/coderabbit
---

### Composio

name: Composio activity summary
description: Generates comprehensive company activity summary across connected apps — Slack, GitHub, Notion, Linear, Gmail, and more.
url: https://grok.com/marketplace/plugins/composio/composio
---
name: Composio MCP
description: Use the Composio Connect MCP server to interact with 1000+ apps — GitHub, Slack, Notion, Gmail, Linear, Jira, and more.
url: https://grok.com/marketplace/plugins/composio/composio
---

### Compound Engineering

name: Ce babysit PR
description: Babysits an open GitHub PR until merge-ready. Use when asked to watch a PR over time — not for one-shot comment resolution or one CI failure. GitHub (incl. Enterprise) only.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce bakeoff
description: Develop independent competing solutions to a defined brief, compare them, and synthesize a winning approach.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce brainstorm
description: Explore vague or ambitious ideas into a right-sized requirements-only unified plan.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce code review
description: Review a named diff or PR for bugs, regressions, tests, and standards.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce commit
description: Create a git commit with a clear, value-communicating message. Use when the user asks to commit/save staged or unstaged changes with a repo-appropriate message.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce commit push PR
description: Commit, push, and open a PR. Use when asked to ship/open a PR, or for PR-description-only flows like writing, rewriting, or describing a PR body.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce compound
description: Document a solved problem as a durable repo learning.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce compound refresh
description: Refresh the repo's captured learnings against the current codebase.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce debug
description: Diagnosis loop for bugs and failing behavior. Use when asked to debug or fix failing or slow behavior.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce doc review
description: Review requirements, plans, or specs with role-specific lenses. Use when the user wants to improve an existing planning document.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce dogfood
description: Hands-off, diff-scoped browser QA of the active branch: maps user flows, drives a real browser, autonomously fixes small breakages with regression tests and commits, judges experience against product…
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce explain
description: Explain how and why something has its current shape, or what happened over a window of work, grounded in evidence.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce handoff
description: Create a session handoff for another agent, or resume, find, and read any user-selected continuity source. Use when work or conversation must continue without access to the current session history.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce ideate
description: Generate and evaluate grounded ideas.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce noslop
description: Rewrite, check, or draft prose so it carries no AI writing tells, reads plainly on the first read, and keeps every source fact.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce optimize
description: Optimize a named target with a measured loop: attribute a workload's cost, or score variants and keep winners.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce plan
description: Create structured plans for multi-step work, including software and non-software tasks.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce polish
description: Polish a working feature through user-directed live browser feedback. Use when a functional feature needs focused UX refinement before shipping.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce pov
description: Judge a supplied subject against the project's evidence and constraints.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce product pulse
description: Generate time-windowed product pulse reports from configured signals.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce promote
description: Draft launch or promotion copy for a shipped feature.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce proof
description: Publish, read, comment on, or edit markdown in Proof.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce prototype
description: Build a throwaway prototype to answer how something should work, feel, or read.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce resolve PR feedback
description: Resolve PR review feedback. Use when addressing feedback already left on a PR. Not for reviewing the code before feedback exists; that is ce-code-review.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce retune
description: Retune a skill corpus for a new model, measurement-first: mine the run archive for a baseline, establish a noise floor, audit the corpus adversarially, then cut in measured passes until a…
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce riffrec feedback analysis
description: Analyze recorded product feedback into evidence for bugs and requirements.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce setup
description: Check Compound Engineering health and repo-local config, or scaffold a Compound Pack with `pack:<id>`.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce simplify code
description: Simplify settled, recently changed code for clarity, reuse, quality, and efficiency while preserving behavior. Use after implementation and before review; use ce-debug for bugs.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce strategy
description: Create or update STRATEGY.md. Use when starting a product, adding a strategy doc, or changing direction or roadmap.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce sweep
description: Sweep configured feedback sources (Slack, GitHub Issues; email experimental) for new items: acknowledge at source, analyze recordings, verify fixes merged to main, and emit an `lfg`-ready plan.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce test browser
description: Run browser tests for pages affected by the current branch or PR. Use when asked to run or check browser tests for the current change.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce test xcode
description: Test iOS apps in a simulator with XcodeBuildMCP. Use when iOS changes need simulator evidence before handoff.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce work
description: Execute a plan or concrete work prompt end-to-end.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Ce worktree
description: Set up isolated git worktrees — create a new branch for fresh work, or attach a worktree to an existing branch, PR, or commit. Use when starting isolated work or isolating an existing ref.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Lfg
description: Take a request all the way to done, hands-off, through the right Compound Engineering skills.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---
name: Wtf
description: Explain the last message, or a supplied file, link, or passage, in plain language a person follows on the first read.
url: https://grok.com/marketplace/plugins/every/compound-engineering
---

### Confidence by Spotify

name: Migrate eppo
description: Migrate feature flags from Eppo to Confidence SDK. Use when the user says /migrate-eppo, asks to migrate Eppo flags, or transform SDK code to Confidence.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Migrate optimizely
description: Migrate feature flags from Optimizely to Confidence SDK.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Migrate posthog
description: Migrate feature flags from PostHog to Confidence SDK. Use when the user says /migrate-posthog, asks to migrate PostHog flags, or transform SDK code to Confidence.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Migrate statsig
description: Migrate feature flags from Statsig to Confidence SDK. Use when the user says /migrate-statsig, asks to migrate Statsig gates/configs/experiments, or transform SDK code to Confidence.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Onboard confidence
description: Create Confidence accounts and onboard users. Use when the user asks to create an account, invite users, onboard to Confidence, or check account status.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Onboard confidence dry run
description: Dry-run the Confidence onboarding flow to test UX without real API calls. Use when the user says "dry run", "test onboarding", "demo onboarding", or wants to preview the onboarding experience.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Setup warehouse
description: Set up a data warehouse for Confidence experimentation analytics. Use when the user asks to connect a warehouse, set up BigQuery/Snowflake/Databricks/Redshift, or configure data connectors.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Setup warehouse bigquery
description: Set up BigQuery as a data warehouse for Confidence. Use when the user chose BigQuery for warehouse setup.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Setup warehouse databricks
description: Set up Databricks as a data warehouse for Confidence. Use when the user chose Databricks for warehouse setup.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Setup warehouse redshift
description: Set up Redshift as a data warehouse for Confidence. Use when the user chose Redshift for warehouse setup.
url: https://grok.com/marketplace/plugins/spotify/confidence
---
name: Setup warehouse snowflake
description: Set up Snowflake as a data warehouse for Confidence. Use when the user chose Snowflake for warehouse setup.
url: https://grok.com/marketplace/plugins/spotify/confidence
---

### Context.dev

name: Connect context dev
description: Connect or troubleshoot Context.dev in Grok Build using the production MCP server and OAuth.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context batches
description: Run and manage large asynchronous Context.dev web jobs.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context brand
description: Retrieve company brand intelligence and design data with Context.dev.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context crawl
description: Discover or read multiple pages from a website with Context.dev.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context dev
description: Build application code directly against the Context.dev REST API or SDKs with server-side API-key authentication.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context extract
description: Extract schema-shaped JSON from websites with Context.dev.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context monitor
description: Create and manage recurring website-change monitors with Context.dev.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context parse
description: Convert local document bytes into clean Markdown with Context.dev.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context scrape
description: Scrape or capture one known webpage with Context.dev.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Context search
description: Search the live web with Context.dev and return current, cited sources.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---
name: Logolink
description: Use Context.dev Logo Link to dynamically pull in logos.
url: https://grok.com/marketplace/plugins/context.dev/context-dev
---

### Context7

name: Context7 MCP
description: This skill should be used when the user asks about libraries, frameworks, API references, or needs code examples.
url: https://grok.com/marketplace/plugins/upstash/context7
---

### Continual Learning

name: Continual learning
description: Orchestrate continual learning by delegating transcript mining and AGENTS.md updates to `agents-memory-updater`.
url: https://grok.com/marketplace/plugins/cursor/continual-learning
---

### Contracko

name: Contracko
description: Manage contracts in Contracko: import or upload documents, set renewal and notice reminders, review AI analysis and reports, organise folders and types, draft new agreements, or run Parser jobs.
url: https://grok.com/marketplace/plugins/contracko/contracko
---

### Coralogix

name: Cx config
description: Configures or troubleshoots the Coralogix MCP server `Coralogix`.
url: https://grok.com/marketplace/plugins/coralogix-ltd/coralogix-mcp
---
name: Cx setup
description: First-time initialization of the Coralogix MCP server `Coralogix`.
url: https://grok.com/marketplace/plugins/coralogix-ltd/coralogix-mcp
---

### Corridor

name: Corridor
description: Lightweight security scan powered by Corridor's guardrail knowledge base.
url: https://grok.com/marketplace/plugins/corridor/corridor
---

### Create Plugin

name: Create plugin scaffold
description: Create a new Grok Build plugin scaffold with a valid manifest, component directories, and marketplace wiring. Use when starting a new plugin or adding a plugin to a multi-plugin repository.
url: https://grok.com/marketplace/plugins/cursor/create-plugin
---
name: Review plugin submission
description: Audit a Grok Build plugin for marketplace readiness. Use when validating manifests, component metadata, discovery paths, and submission quality before publishing.
url: https://grok.com/marketplace/plugins/cursor/create-plugin
---

### CrowdStrike Charlotte AI AgentWorks

name: Agents
description: Manage Charlotte AI AgentWorks agent lifecycle.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
---
name: Agentworks
description: Orchestrator skill for Charlotte AI AgentWorks.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
---
name: Discovery
description: Discover available models, tools, templates, agent versions, and trace spans in Charlotte AI AgentWorks.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
---
name: Foundry redirect
description: TRIGGER when the user asks for an AI agent or knowledge base that lives inside a Falcon Foundry app: mentions "Foundry app", manifest.yml, the `ai.agents` or `ai.knowledge_bases` manifest blocks,…
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
---
name: Invocation
description: Invoke Charlotte AI AgentWorks agents and manage invocations.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
---
name: Knowledge bases
description: Manage Charlotte AI AgentWorks knowledge bases.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
---
name: Setup
description: Configure credentials for Charlotte AI AgentWorks API access.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
---

### CrowdStrike Falcon Foundry

name: AI agents development
description: Build AI agents and knowledge bases for Falcon Foundry apps.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: API integrations
description: Expose external APIs to Falcon Foundry via OpenAPI specs.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: App audit
description: Audit an existing Falcon Foundry app for documented anti-patterns and fix the safe ones, like npm audit.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: App upgrades
description: Upgrade a Falcon Foundry app that was installed from a template to a newer version of that template, in place.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Collections development
description: Design JSON Schema collections and CRUD patterns for Falcon Foundry apps.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Debugging workflows
description: Systematic troubleshooting for Falcon Foundry CLI errors, manifest validation failures, deploy failures, artifact runtime errors, and development server issues.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Development workflow
description: Orchestrates the complete Falcon Foundry app lifecycle from requirements through deployment.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: E2e testing
description: End-to-end testing for Falcon Foundry apps using Playwright and @crowdstrike/foundry-playwright.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Functions development
description: Build serverless Go or Python functions for Falcon Foundry apps.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Functions falcon API
description: Call CrowdStrike Falcon platform APIs (detections, alerts, hosts, RTR) from within Foundry function handlers.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Fusion redirect
description: TRIGGER when user asks for a "standalone Falcon Fusion workflow" that needs NO Foundry app — just a trigger plus actions that already exist in their CID, with no UI, function, collection, or custom…
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Security patterns
description: Security patterns for Falcon Foundry apps including OAuth scopes, RBAC, input validation, UI security, and credential management.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: UI development
description: Build UI pages and extensions for Falcon Foundry apps using React or Vue with the Shoelace design system and Foundry-JS.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---
name: Workflows development
description: Create and configure Falcon Fusion SOAR workflow YAML for Falcon Foundry apps.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-foundry
---

### CrowdStrike Falcon Fusion

name: Authoring
description: Discover Falcon Fusion actions via live API, author workflow YAML with correct schema, validate against Charlotte JSON schema, and use templates/examples.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
---
name: Deployment
description: Import, release, and manage Falcon Fusion workflow definitions in a CID.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
---
name: Execution
description: Trigger Falcon Fusion workflows, monitor execution status, and debug failures.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
---
name: Foundry redirect
description: TRIGGER when the user asks to "build a Foundry app", "create a Foundry app", mentions manifest.yml, or needs a UI page/extension, serverless function, collection, or a custom API integration from a…
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
---
name: Lookup files
description: Manage Falcon Next-Gen SIEM lookup files (CSV/JSON/TXT) for CQL match() queries.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
---
name: Setup
description: Configure CrowdStrike Falcon API credentials for the fusion-skills plugin. TRIGGER when user asks to set up credentials, configure API access, or runs into authentication errors.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
---
name: Workflows
description: Orchestrates the full Falcon Fusion workflow lifecycle from discovery through deployment and execution.
url: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
---

### Crustdata

name: Account research
description: Know a company completely.
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Candidate sourcing
description: End-to-end pipeline: find engineering candidates, verify profile URLs via Crustdata, find emails (Crustdata enrichment, then public commit history), write personalized outreach, create Gmail drafts.
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Email enrichment
description: Enrich a list of email addresses to find the person behind each one (email to person profile).
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Icp builder
description: One-time GTM setup: paste one LinkedIn URL and Crustdata enriches it into a persona profile — who you are, what your company sells, your inferred ICP, your writing voice — saved as…
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Meeting prep
description: Today's calls and today's inbound.
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Sales outreach
description: Write the touch, grounded in a real signal.
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Sales prospecting
description: Prospecting hub.
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Social connections
description: Map who a person knows from one LinkedIn profile URL, when you cannot see their connection list.
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---
name: Warm path workspace
description: Build an interactive Deal Workspace artifact for one or more target accounts - an auto-researched account brief, a buying-group map with deal roles, per-stakeholder dossiers (priorities, talking…
url: https://grok.com/marketplace/plugins/crustdata/crustdata
---

### Cursor SDK

name: Cursor SDK
description: Guide users building apps, scripts, CI pipelines, or automations on top of the Grok Build TypeScript SDK (`@cursor/sdk`).
url: https://grok.com/marketplace/plugins/cursor/cursor-sdk
---

### Cursor Team Kit

name: Check compiler errors
description: Run compile and type-check commands and report failures
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Control CLI
description: Build or adapt a local harness to drive, inspect, and profile an interactive CLI or TUI without external services.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Control UI
description: Build or adapt a local browser/CDP harness to drive and inspect a web, IDE, or Electron UI.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Deslop
description: Remove AI-generated code slop and clean up code style
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Fix ci
description: Find failing PR checks, inspect logs or external check links, and apply focused fixes
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Fix merge conflicts
description: Resolve merge conflicts non-interactively, validate build and tests, and finalize conflict resolution
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Get PR comments
description: Fetch and summarize review comments from the active pull request
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Loop on ci
description: Monitor PR checks and fix failures until green. Uses gh pr checks as the source of truth for PR-attached checks.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Make PR easy to review
description: Prepare PRs for review by cleaning noisy history, improving PR descriptions, and adding reviewer guidance without changing code behavior.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: New branch and PR
description: Create a fresh branch, complete work, and open a pull request
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: PR review canvas
description: Generate an interactive PR review walkthrough as an HTML page.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Review and ship
description: Review the current branch for bugs, intent fit, and test coverage; run or write tests; commit focused work; open or update a PR.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Run smoke tests
description: Run Playwright smoke tests, debug failures, and verify fixes
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Thermo nuclear code quality review
description: Run an extremely strict maintainability review for abstraction quality, giant files, and spaghetti-condition growth.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Verify this
description: Verify a claim with fresh local evidence: restate it falsifiably, capture baseline and treatment, compare artifacts, and return VERIFIED, NOT VERIFIED, or INCONCLUSIVE.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Weekly review
description: Produce a weekly synthesis of authored commits with highlights by bugfix, tech debt, and net-new work
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: What did i get done
description: Summarize authored commits over a user-specified time period into a concise update
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---
name: Workflow from chats
description: Extract durable working preferences from recent Grok Build chats and convert them into skills, rules, or workflow docs.
url: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
---

### Customer.io

name: Customerio
description: Customer.io MCP bootstrap.
url: https://grok.com/marketplace/plugins/customerio/customerio
---
name: Customerio design studio
description: Customer.io Design Studio.
url: https://grok.com/marketplace/plugins/customerio/customerio
---
name: Customerio journeys
description: Customer.io Journeys.
url: https://grok.com/marketplace/plugins/customerio/customerio
---
name: Customerio pipelines
description: Customer.io Data Pipelines (CDP).
url: https://grok.com/marketplace/plugins/customerio/customerio
---
name: Customerio SDK
description: Customer.io SDK and app integration.
url: https://grok.com/marketplace/plugins/customerio/customerio
---

### D&B Risk Analytics

name: Complete workflow
description: Completes, closes, or finishes a pending workflow or evaluation for an entity in the portfolio. Use when the user asks to complete, close, or finish a workflow, evaluation, or screening.
url: https://grok.com/marketplace/plugins/dun-bradstreet/dnb-risk-analytics
---

### Dagster

name: Dagster expert
description: Expert guidance for working with Dagster and the dg CLI.
url: https://grok.com/marketplace/plugins/dagster/dagster-expert
---

### Dart and Flutter

name: Dart add unit test
description: Write and organize unit tests for functions, methods, and classes using `package:test`. Use when creating new logic or fixing bugs to ensure code remains correct and regression-free.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart build CLI app
description: Architectural patterns, entrypoint structure, exit codes, stream routing, and subprocess spawning for Dart command-line interface (CLI) applications.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart collect coverage
description: Collect coverage using the coverage packge and create an LCOV report
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart fix runtime errors
description: Uses get_runtime_errors and lsp to fetch an active stack trace, locate the failing line, apply a fix, and verify resolution via hot_reload.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart generate test mocks
description: Define and generate mock objects for external dependencies using `package:mockito` and `build_runner`. Use when unit testing classes that depend on complex external services like APIs or databases.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart migrate to checks package
description: Replace the usage of `expect` and similar functions from `package:matcher` to `package:checks` equivalents.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart resolve package conflicts
description: Workflow for fixing package version conflicts. Use this when `pub get` fails due to incompatible package versions.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart run static analysis
description: Execute `dart analyze` to identify warnings and errors, and use `dart fix --apply` to automatically resolve mechanical lint issues.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart setup ffi assets
description: Guides agents in compiling and packaging C/C++ source code into dynamic or static libraries (Code Assets) using Dart's Native Assets hook system (via hook/build.dart and hook/link.dart utilizing…
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart use doc examples
description: How to inject external code examples into Dartdoc using the {@example} directive, and how to filter those files using #hide, #region, and #endregion tags.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart use ffigen
description: Guide agents to use `package:ffigen` to automatically generate FFI bindings instead of writing them manually.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart use path package
description: Cross-platform file and directory path manipulation, segment splitting, extension extraction, and context conversion using `package:path` and `package:file`.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart use pattern matching
description: Applies Dart 3 pattern matching, switch expressions, and destructuring idiomatically to validate data schemas, handle algebraic data types, and decompose control flow.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart use primary constructors
description: Help users write syntactically and semantically correct primary constructors in Dart, and migrate/use the new constructor syntax, empty-body semicolon syntax, in-body initializer list syntax, and…
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Dart write documentation
description: Rules and formatting guidelines for writing Dart /// API documentation and doc comments.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter add integration test
description: Configures Flutter Driver for app interaction and converts MCP actions into permanent integration tests.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter add widget preview
description: Adds interactive widget previews to the project using the previews.dart system. Use when creating new UI components or updating existing screens to ensure consistent design and interactive testing.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter add widget test
description: Implement a component-level test using `WidgetTester` to verify UI rendering and user interactions (tapping, scrolling, entering text).
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter apply architecture best practices
description: Architects a Flutter application using the recommended layered approach (UI, Logic, Data). Use when structuring a new project or refactoring for scalability.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter build responsive layout
description: Use `LayoutBuilder`, `MediaQuery`, or `Expanded/Flexible` to create a layout that adapts to different screen sizes.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter fix layout issues
description: Fixes Flutter layout errors (overflows, unbounded constraints) using Dart and Flutter MCP tools.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter implement json serialization
description: Create model classes with `fromJson` and `toJson` methods using `dart:convert`. Use when manually mapping JSON keys to class properties for simple data structures.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter setup declarative routing
description: Configure `MaterialApp.router` using a package like `go_router` for advanced URL-based navigation.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter setup localization
description: Add `flutter_localizations` and `intl` dependencies, enable "generate true" in `pubspec.yaml`, and create an `l10n.yaml` configuration file.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---
name: Flutter use http package
description: Use the `http` package to execute GET, POST, PUT, or DELETE requests. Use when you need to fetch from or send data to a REST API.
url: https://grok.com/marketplace/plugins/flutter/dart-flutter
---

### Dash Security

name: Agent session investigation
description: Use this skill whenever you want to investigate a specific agent runtime session or security detection: pulling the full session timeline, reconstructing what the agent actually did, and surfacing…
url: https://grok.com/marketplace/plugins/dash-security/dash
---
name: Agentic estate discovery
description: Use this skill for a high-level overview of the agentic environment and how AI is used across the organization.
url: https://grok.com/marketplace/plugins/dash-security/dash
---
name: AI spend
description: Use this skill whenever you want AI cost and consumption metrics: spend, token usage, model consumption, and usage trends across your whole organization, or scoped to a single user, group, or…
url: https://grok.com/marketplace/plugins/dash-security/dash
---
name: Shadow AI risk
description: Use this skill whenever you want to find and govern shadow AI in your environment: unsanctioned, unmanaged, or out-of-policy AI usage such as personal assistant accounts, unapproved copilots, AI…
url: https://grok.com/marketplace/plugins/dash-security/dash
---
name: Supply chain risk
description: Use this skill whenever you want to assess the agent supply chain as an attack surface: the trust, provenance, and integrity of the MCP servers, tools, connectors, third-party packages, and model…
url: https://grok.com/marketplace/plugins/dash-security/dash
---

### Databricks

name: Databricks AI functions
description: Use Databricks built-in AI Functions (ai_classify, ai_decide, ai_extract, ai_summarize, ai_mask, ai_translate, ai_fix_grammar, ai_gen, ai_analyze_sentiment, ai_similarity, ai_parse_document,…
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks AI runtime
description: Databricks AI Runtime, the `databricks air` CLI commands for submitting and managing GPU training workloads on Databricks serverless compute.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks aibi dashboards
description: Create Databricks AI/BI dashboards.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks app design
description: Design the UX of custom-code Databricks Apps (AppKit/React) data screens — KPI/overview pages, reports, charts, tables, and Genie/chat data assistants — mapped to concrete AppKit components.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks apps
description: Build apps on Databricks Apps platform.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks apps python
description: Python backend for Databricks Apps — FastAPI (default), Flask, Dash, Streamlit, Gradio, Reflex.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks core
description: Databricks CLI operations and the parent/entry-point skill for Databricks CLI use: authentication, profile selection, and bundles.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks dabs
description: Create, configure, validate, deploy, run, and manage Declarative Automation Bundles (DABs, formerly Databricks Asset Bundles).
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks data discovery
description: Discover, explore, and query Databricks data via Genie — the CLI equivalent of the Genie One MCP.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks dbsql
description: Databricks SQL (DBSQL) advanced features and SQL warehouse capabilities.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks docs
description: Databricks documentation reference via llms.txt index.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks execution compute
description: Execute code and manage compute on Databricks: run Python/Scala/SQL/R via serverless, classic, or interactive clusters, and create/resize/delete clusters and SQL warehouses.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks genie agents
description: Create, manage, and query Databricks Genie Agents (formerly Genie Spaces): curated agents over Unity Catalog tables, Metric Views, and documents in UC volumes.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks iceberg
description: Apache Iceberg tables on Databricks — Managed Iceberg tables, External Iceberg Reads (fka Uniform), Compatibility Mode, Iceberg REST Catalog (IRC), Iceberg v3, Snowflake interop, PyIceberg, OSS…
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks jobs
description: Develop and deploy Lakeflow Jobs on Databricks via DABs, Python SDK, or the CLI.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks lakebase
description: Databricks Lakebase Postgres: projects, scaling, connectivity, Lakebase synced tables, and Data API.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks lakeflow connect
description: Lakeflow Connect managed ingestion into Unity Catalog from databases (SQL Server, PostgreSQL, MySQL, Oracle) by CDC or query-based. Use when creating, running or debugging these pipelines.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks lakeflow connect saas
description: Lakeflow Connect ingestion from SaaS apps (Salesforce, Workday, ServiceNow, HubSpot, SharePoint, Google Drive, OneDrive, Jira, ads, audit logs, 70+ more) and Kafka or RabbitMQ into Unity Catalog.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks lakehouse MCP
description: Discover, connect to, or recover the hosted Databricks Lakehouse MCP (system.ai.lakehouse), then load its guidance for inspecting, editing, running, and reading results from Databricks notebooks.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks metric views
description: Unity Catalog metric views: define, create, query, and manage governed business metrics in YAML.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks ml training
description: Train ML models on Databricks.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks mlflow evaluation
description: MLflow GenAI evaluation and agent improvement on Databricks.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks mlflow tracing
description: MLflow tracing and observability on Databricks.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks model serving
description: Databricks Model Serving endpoint lifecycle and ops.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks pipelines
description: Spark Declarative Pipelines (formerly DLT) in Python or SQL: streaming tables, materialized views, expectations, Auto CDC, Auto Loader, and pipeline settings.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks python SDK
description: Databricks development guidance including Python SDK, Databricks Connect, CLI, and REST API. Use when working with databricks-sdk, databricks-connect, or Databricks APIs.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks sandbox
description: Databricks Sandbox: on-demand serverless compute for running untrusted or agent-generated code and background tasks.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks serverless
description: Serverless compute for Databricks jobs, Lakeflow pipelines and Declarative Automation Bundles (DABs), with STANDARD or PERFORMANCE_OPTIMIZED and classic only where serverless cannot run the workload.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks serverless migration
description: Make direct code and configuration changes to migrate Databricks workloads from classic compute to serverless.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks serverless migration API
description: Migrate Databricks jobs to serverless through the Compute Migrations API and CLI, then track, review, and approve each migration.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks setup local
description: Previews, provisions, or diagnoses a uv-managed local Python .venv with `databricks environments setup-local`.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks spark structured streaming
description: Comprehensive guide to Spark Structured Streaming for production workloads.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks synthetic data gen
description: Generate realistic synthetic data using Spark + Faker (strongly recommended).
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks unity catalog
description: Unity Catalog governance, access control, and observability.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks unity gateway
description: Use when querying or calling pay-per-token foundation models, or when creating, updating, listing, or querying Unity Gateway (also called Unity AI Gateway) services, including model provider…
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks unstructured pdf generation
description: Build RAG / unstructured-document evaluation datasets and demo documents (e.g.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks vector search
description: Databricks AI Search (formerly Vector Search) endpoints and indexes for RAG and semantic search.
url: https://grok.com/marketplace/plugins/databricks/databricks
---
name: Databricks zerobus ingest
description: Push records from apps, services, devices, or scripts directly into Unity Catalog Delta tables with Zerobus Ingest: SDKs (Python, TypeScript, Go, Java, Rust, C++, .NET), REST, OTLP, MQTT, Arrow…
url: https://grok.com/marketplace/plugins/databricks/databricks
---

### DataGrout

name: Datagrout MCP
description: Find and run tools in the user's connected systems (CRM, ticketing, chat, docs, email, calendar, finance, support, ERP and any other integration they connected in DataGrout) through DataGrout MCP.
url: https://grok.com/marketplace/plugins/datagrout/datagrout
---

### DataRobot

name: Datarobot agent assist
description: Use when the user wants to design, build, code, simulate, or deploy an AI agent (not a predictive model) to DataRobot; mentions agent_spec.md, dr-assist, datarobot-agent-assist, dress rehearsal,…
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot agent llm selection
description: Use when the user wants to configure LLM integration for a DataRobot agent application.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot app framework cicd
description: Guidance for setting up CI/CD pipelines for DataRobot application templates using GitLab, GitHub Actions, and Pulumi for infrastructure as code.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot data preparation
description: Tools and guidance for data upload, dataset management, data validation, and preparing data for DataRobot projects. Use when uploading datasets, managing data, or validating data for DataRobot.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot discover
description: Use when the user wants to find DataRobot capabilities — skills, MCP servers, agents, or platform resources — for a task.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot external agent monitoring
description: Instrument any external or existing AI agent with OpenTelemetry to send traces, logs, and metrics to DataRobot for monitoring, observability, and governance.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot feature engineering
description: Guidance for feature engineering, feature discovery, feature importance analysis, and understanding DataRobot's automated feature engineering capabilities.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot model deployment
description: Tools and guidance for deploying DataRobot models, managing deployments, configuring prediction environments, and deployment operations.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot model explainability
description: Tools and guidance for model explainability, prediction explanations, feature impact analysis, SHAP values, SHAP distributions, anomaly assessment, and model diagnostics.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot model monitoring
description: Tools and guidance for monitoring model performance, tracking data drift, managing model health, and detecting prediction anomalies.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot model training
description: Comprehensive guidance for training models in DataRobot, including project creation, AutoML configuration, feature engineering, and model selection.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot predictions
description: Tools and guidance for making predictions with DataRobot deployments, including real-time predictions, batch scoring, prediction dataset generation, and prediction explanations (SHAP/XEMP).
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot setup
description: Sets up DataRobot for local development including Python SDK, dr-cli, Agent Assist, and all required dependencies.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---
name: Datarobot workload API
description: Use when the user wants to create, configure, scale, debug, observe, or roll out container workloads on DataRobot's Workload API.
url: https://grok.com/marketplace/plugins/datarobot/datarobot-agent-skills
---

### dbt Labs

name: Adding dbt unit test
description: Creates unit test YAML definitions that mock upstream model inputs and validate expected outputs. Use when adding unit tests for a dbt model or practicing test-driven development (TDD) in dbt.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Answering natural language questions with dbt
description: Writes and executes SQL queries against the data warehouse using dbt's Semantic Layer or ad-hoc SQL to answer business questions.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Building dbt semantic layer
description: Use when creating or modifying dbt Semantic Layer components — semantic models, metrics, dimensions, entities, measures, or time spines.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Configuring dbt MCP server
description: Generates MCP server configuration JSON, resolves authentication setup, and validates server connectivity for dbt.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Fetching dbt docs
description: Retrieves and searches dbt documentation pages in LLM-friendly markdown format.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Running dbt commands
description: Formats and executes dbt CLI commands, selects the correct dbt executable, and structures command parameters.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Troubleshooting dbt job errors
description: Diagnoses dbt Cloud/platform job failures by analyzing run logs, querying the Admin API, reviewing git history, and investigating data issues.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Using dbt for analytics engineering
description: Builds and modifies dbt models, writes SQL transformations using ref() and source(), creates tests, and validates results with dbt show.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---
name: Working with dbt mesh
description: Implements dbt Mesh governance features (model contracts, access modifiers, groups, versioning) and multi-project collaboration with cross-project refs.
url: https://grok.com/marketplace/plugins/dbt-labs/dbt
---

### Deriv

name: Deriv auth
description: Add or fix New Deriv API authentication — OAuth, tokens, accounts, and trading WebSocket sessions.
url: https://grok.com/marketplace/plugins/deriv/deriv
---
name: Deriv lightweight charts
description: Add TradingView's Lightweight Charts (the `lightweight-charts` npm package, Apache-2.0, ~60 KB) as the slim price chart of an application built on the New Deriv API Options platform, fed from the…
url: https://grok.com/marketplace/plugins/deriv/deriv
---
name: Deriv llms
description: Bundled Deriv API docs snapshot for when hosted MCP tools are unavailable.
url: https://grok.com/marketplace/plugins/deriv/deriv
---
name: Deriv market data
description: Add New Deriv API market discovery and live prices — active symbols, contracts for a symbol, ticks, and tick history.
url: https://grok.com/marketplace/plugins/deriv/deriv
---
name: Deriv smartcharts
description: Add the Deriv SmartCharts price chart (the `@deriv-com/smartcharts-champion` package) to an application that uses the New Deriv API Options platform, and drive its barriers and contract markers from…
url: https://grok.com/marketplace/plugins/deriv/deriv
---
name: Deriv trade lifecycle
description: Implement the New Deriv API Options flow: price, buy, monitor, sell, and settle.
url: https://grok.com/marketplace/plugins/deriv/deriv
---
name: Deriv trade types
description: Map trade names to New Deriv API Options contract families, proposal shapes, and live availability.
url: https://grok.com/marketplace/plugins/deriv/deriv
---
name: Deriv trading app
description: Build or extend an authenticated trading application on the New Deriv API Options platform.
url: https://grok.com/marketplace/plugins/deriv/deriv
---

### Descript

name: Create video
description: Create a new Descript video project from media files or URLs and optionally edit it with AI.
url: https://grok.com/marketplace/plugins/descript/descript
---
name: Edit project
description: Edit an existing Descript project using AI-powered natural language instructions.
url: https://grok.com/marketplace/plugins/descript/descript
---
name: Publish project
description: Publish a Descript project composition to create a shareable link and exported video or audio file.
url: https://grok.com/marketplace/plugins/descript/descript
---

### DigitalOcean

name: Docr access
description: Authenticate to and troubleshoot access for DigitalOcean Container Registry (DOCR): obtain Docker credentials, log in with docker or doctl, push images from a laptop or CI, and let DigitalOcean…
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Docr cleanup
description: Free up storage in a DigitalOcean Container Registry (DOCR) safely: find untagged and stale images, delete tags or manifests, then run garbage collection to reclaim space.
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Docr manage
description: Manage DigitalOcean Container Registry (DOCR) through the DigitalOcean MCP server: create or delete registries, check name availability, view and change the subscription plan, and browse…
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Docs research
description: Find, read, and verify public DigitalOcean documentation through the Documentation MCP.
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Doks manage
description: Manage DigitalOcean Kubernetes (DOKS) clusters and node pools through the DigitalOcean MCP server: list and inspect clusters, create or delete a cluster, add, scale, autoscale, or delete node pools,…
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Functions debug
description: Diagnose DigitalOcean Functions failures: a bad invoke result, timeouts, missing logs, activation history, and HTTP 204 from a web function.
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Functions deploy
description: Deploy or update DigitalOcean Functions: a single file with no dependencies inline, or a local project (project.yml, multiple files, dependencies, or build.sh) through doctl serverless deploy.
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Functions manage
description: List, inspect, and delete DigitalOcean Functions namespaces, packages, and actions, and create or change scheduled triggers.
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---
name: Microvm manage
description: Create, inspect, pause, resume, exec, transfer files, checkpoint, and delete DigitalOcean MicroVMs.
url: https://grok.com/marketplace/plugins/digitalocean/digitalocean
---

### Docker

name: Docker agent config
description: Use this skill when creating or editing an agent.yaml (or .yml/.hcl) configuration file for Docker Agent (cagent), including defining agents, models/providers, built-in or MCP toolsets, multi-agent…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker agent deploy
description: Use this skill when exposing a Docker Agent as a server (MCP, HTTP API, A2A, ACP, or OpenAI-compatible chat), distributing an agent via an OCI registry with `docker agent share`, or measuring agent…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker agent run
description: Use this skill when running a Docker Agent with `docker agent run`, choosing a safety/approval mode, using the `--sandbox` isolation flag, setting up aliases, or troubleshooting a run (missing…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker build strategies
description: Use this skill when writing, reviewing, or optimizing Dockerfiles, even if the user just says their image is too large, their build is slow, or they need to harden a container for production.
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker compose patterns
description: Use this skill when creating, modifying, or debugging Docker Compose configurations, even if the user just says they need to wire services together, add a database to their stack, or set up a local…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker destructive guardrails
description: Use this skill before running, or recommending, any Docker command that deletes, wipes, resets, or otherwise irreversibly changes state — even if the user just says to "clean up", "clear the cache",…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker project foundations
description: Use this skill when setting up, initializing, or Dockerizing a project, even if the user doesn't explicitly mention Docker but describes a need for containerized local development, adding a database…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker sandboxes env
description: Use this skill when authoring, planning, or running a declarative `sbxenv.yaml` file for Docker Sandboxes (`sbx env create/run/plan/exec/rm`), even if the user just says they want to "check in a…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker sandboxes kits
description: Use this skill when authoring, validating, packaging, signing, or composing a Docker Sandboxes kit `spec.yaml` (`sbx kit add/inspect/pack/pull/push/sign/validate/verify`), even if the user just says…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker sandboxes lifecycle
description: Use this skill when creating, running, reattaching to, listing, stopping, or removing Docker Sandboxes (the standalone `sbx` CLI that runs AI coding agents in isolated microVMs), even if the user…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---
name: Docker sandboxes network credentials
description: Use this skill when configuring what a Docker Sandboxes (`sbx`) sandbox can reach on the network or which credentials it authenticates with, even if the user just says they want to "let the agent…
url: https://grok.com/marketplace/plugins/docker/docker-skills
---

### Docs Canvas

name: Docs canvas
description: Render a documentation-style Grok Build Canvas that organizes architecture notes, API references, walkthroughs, and how-tos into a navigable layout with sections, tables of contents, and cross-references.
url: https://grok.com/marketplace/plugins/cursor/docs-canvas
---

### Dropbox

name: Clean up dropbox content
description: Clean up Dropbox content by identifying obsolete, duplicate, temporary, or unwanted files and deleting only after explicit review.
url: https://grok.com/marketplace/plugins/dropbox/dropbox
---
name: Collect files with request
description: Create, inspect, and manage Dropbox file requests for collecting uploads from other people.
url: https://grok.com/marketplace/plugins/dropbox/dropbox
---
name: Find dropbox content
description: Find Dropbox files and folders relevant to a user request.
url: https://grok.com/marketplace/plugins/dropbox/dropbox
---
name: Inspect dropbox file
description: Inspect a Dropbox file or folder by checking metadata, shared links, and file content when needed.
url: https://grok.com/marketplace/plugins/dropbox/dropbox
---
name: Organize dropbox folder
description: Organize Dropbox files and folders by creating folders, copying content, or moving content into a cleaner structure.
url: https://grok.com/marketplace/plugins/dropbox/dropbox
---
name: Share dropbox content
description: Share Dropbox files or folders by creating shared links, inspecting existing shared links, or explaining current shared-link state.
url: https://grok.com/marketplace/plugins/dropbox/dropbox
---

### Dynatrace

name: Dt alerting
description: End-to-end Dynatrace alerting lifecycle — anomaly detector setup and model selection (static threshold, adaptive baseline, seasonal baseline), alert event storage in Grail, problem grouping and…
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt app dashboards
description: Work with Dynatrace dashboards - create, modify, query, and analyze dashboard JSON including tiles, layouts, DQL queries, variables, and visualizations.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt app notebooks
description: Work with Dynatrace notebooks - create, modify, query, and analyze notebook JSON including sections, DQL queries, and visualizations.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt dql essentials
description: Core DQL syntax, pitfalls, query patterns, and query optimization.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt js runtime
description: Dynatrace server-side JS runtime — function contract, runtime limits, Web APIs, Node.js modules, fetch with credential vault, and the @dynatrace-sdk/* catalog.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt migration
description: Migrate Dynatrace classic and Gen2 entity-based DQL to Smartscape equivalents.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs analytics
description: Analyze dashboards and notebooks using Davis analyzers — anomaly detection, novelty scoring, and correlation.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs android
description: Instruments an existing Android project (Kotlin or Java) with the Dynatrace Mobile Agent for basic monitoring.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs aws
description: AWS cloud resource monitoring including EC2, RDS, Lambda, ECS/EKS, VPC networking, load balancers, S3, DynamoDB, SQS/SNS, and cost optimization.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs azure
description: Azure cloud resources including VMs, VMSS, SQL Database, Storage, AKS, App Service, Functions, VNet networking, load balancers, Event Hubs, Container Apps, and Key Vault.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs ext monitors
description: 3rd-party test and monitor result ingestion into Dynatrace Grail via the platform events ingest API (platform/ingest/custom/events/).
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs flutter
description: Integrate the Dynatrace Flutter Plugin into a Flutter project — dependency setup, config, SDK bootstrap, navigation tracking, and verification.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs frontends
description: Real User Monitoring (RUM) on Dynatrace — web and mobile frontends.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs gcp
description: GCP cloud resources including Compute Engine, GKE, Cloud Run, Pub/Sub, VPC networking, DNS, IAM, Secret Manager, and monitoring.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs genai
description: Analyzes observability signals from customer GenAI applications with DQL.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs hosts
description: Host and process metrics including CPU, memory, disk, network, containers, and process-level telemetry.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs ios
description: Set up the Dynatrace iOS SDK (OneAgent) in an iOS project using Swift Package Manager.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs kubernetes
description: Kubernetes cluster, pod, node, and workload monitoring.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs log semantic mapping
description: Suggest and validate semantic dictionary (SD) mappings for audit log integrations using raw vendor log payloads or live ingested events.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs logs
description: Log querying, filtering, pattern analysis, and error rate calculation.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs predictive analytics
description: Predictive analytics for Dynatrace — time series forecasting with the timeseries-forecast tool, capacity saturation planning, trend and anomaly detection across hosts, services, and infrastructure.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs problems
description: DAVIS problem analysis including root cause identification, impact assessment, and correlation with other telemetry.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs react native
description: Integrate the Dynatrace React Native Plugin into a React Native or Expo project — dependency setup, dynatrace.config.js, Babel registration, npx instrumentation, navigation tracking, user privacy…
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs services
description: Service performance monitoring with RED metrics (Rate, Errors, Duration) and runtime-specific telemetry for Java, .NET, Node.js, Python, PHP, and Go.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt obs tracing
description: Distributed traces, spans, service dependencies, and request flow analysis.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt platform costs
description: Query and analyze a Dynatrace tenant's ACTUAL billing and usage data with DQL against dt.system.events — DPS consumption breakdown, cost-normalized spend ranking, included volume deduction,…
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt sec contextualization
description: Resolve security signals, IoC matches, or Smartscape nodes to runtime Dynatrace entities and connect findings on different entity levels through a shared runtime entity.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt sec insights
description: Query and analyze Dynatrace security data in security.events with DQL: vulnerabilities, threat detections, compliance posture, and scan coverage.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt sec ioc hunting
description: Hunt threat-intelligence indicators of compromise (IoCs) across Dynatrace logs and spans and produce a 0-100 threat-exposure score.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---
name: Dt sec semantic mapping
description: Suggest and validate semantic dictionary (SD) mappings for new security integrations using vendor API samples or live events.
url: https://grok.com/marketplace/plugins/dynatrace/dynatrace
---

### Elastic

name: Cloud onboarding
description: Onboard an Elastic Cloud organization: configure the `elastic` CLI's Cloud context and API key, establish a default region, then invite users, assign predefined or custom Serverless project roles,…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Cloud provisioning
description: Provision and operate Elastic Cloud infrastructure: create, connect to, update, and delete Serverless projects (Elasticsearch, Observability, Security); manage traffic filters (IP and AWS PrivateLink…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch anomaly detection
description: Create and manage Elastic ML anomaly detection jobs via the API. Use when setting up jobs on an index or data stream, configuring jobs and datafeeds, or opening, starting, or stopping them.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch anomaly detection explainer
description: Explain Elasticsearch ML anomaly detection scores, model behavior, and result interpretation.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch cluster health
description: Diagnose a non-green Elasticsearch cluster and surface the single most likely cause with remediation.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch esql
description: Execute ES|QL (Elasticsearch Query Language) queries, use when the user wants to query Elasticsearch data, analyze logs, aggregate metrics, explore data, or create charts and dashboards from ES|QL…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch index design
description: Design and review Elasticsearch index mappings for stated access patterns: correct field types, text+keyword multi-fields, doc_values tuning, mapping-explosion avoidance, and explicit shard settings.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch ingest
description: Load local CSV, JSON array, and NDJSON files into Elasticsearch indices with the bulk API through the `elastic` CLI, creating an explicit mapping first when field types matter.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch onboarding
description: Help developers new to Elasticsearch get from zero to a working search experience.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch query optimization
description: Diagnose slow Elasticsearch Query DSL searches and propose measured fixes.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch reindex
description: Guide Elasticsearch reindex for performance: local and remote, slicing, throttling, task API. Use when copying or migrating indices, changing mappings, or transforming during reindex.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Elasticsearch search relevance
description: Improve Elasticsearch search relevance for content and catalog indices: pin or promote results with query rules (correct rule type, criteria, and rule-query wiring) and tune organic ranking with…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Kibana agent builder
description: Create and manage Kibana Agent Builder agents and custom tools.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Kibana alerting rules
description: Create and manage Kibana alerting rules and the action policies that notify on their alerts, for both Universal Alerting and classic alerting.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Kibana anomaly detection
description: Elastic ML anomaly detection — investigation/RCA, score explanation, job lifecycle troubleshooting, and job operations.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Kibana cases
description: Manage investigation and incident cases across Elastic Security, Observability, and Stack Management — create, search, update, and enrich cases with comments, alerts, events, and observables (IOCs).
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Kibana context engine
description: Query Elastic Context Engine AI Indices, and the Knowledge Indicators (KIs) they store.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Kibana dashboards
description: Create and manage Kibana Dashboards and Lens visualizations.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Kibana workflows
description: Author, validate, test, run, and inspect Elastic Workflow YAML definitions.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Observability csp investigation
description: Investigate cloud-provider (CSP) service issues — AWS today (the reasoning applies to any AWS service; schema and failure signatures are deepest for RDS, Lambda, SQS, ALB, EC2), and in future GCP and…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Observability k8s investigation
description: Investigate Kubernetes workload, node, and control-plane issues using OTel telemetry (EDOT).
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Observability llm obs
description: Answer questions about LLM and agentic-application behavior from data already ingested into Elastic: latency and error rate, token and cost utilization, response quality and guardrail events, and…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Observability onboarding
description: Onboard an application into Elastic Observability with the Elastic Distribution of OpenTelemetry (EDOT): route on language and runtime, detect and replace a classic Elastic APM agent, apply the…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Observability service reliability
description: Design and operate service reliability targets in Elastic Observability: choose an SLI type and a defensible target, pick a time window and budgeting method, create and maintain SLOs through the…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Observability sre triage
description: Triage a degraded or suspect service end to end: read SLO status and burn rate, check active alerting rules and ML anomalies, measure throughput, latency, and error rate, assess dependency health and…
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Security alert analysis
description: Investigate a specific Elastic Security detection alert: gather context, assess entity risk, classify the threat, document findings, and optionally acknowledge.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Security alert triage
description: Prioritize and rank the Elastic Security alert queue by weighted risk — base risk score, MITRE tactic boost, entity risk, and asset criticality — then cluster alerts into entity groups.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Security case management
description: Create, search, update, and manage SOC cases via the Kibana Cases API. Use when tracking incidents, linking alerts to cases, adding investigation notes, or managing triage output.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Security detection rule management
description: Create, tune, and manage Elastic Security detection rules (SIEM and Endpoint). Use for false positives, exceptions, new coverage, noisy rules, or rule management via Kibana API.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Security generate security sample data
description: Generate sample security events, attack scenarios, and synthetic alerts for Elastic Security. Use when demoing, populating dashboards, testing detection rules, or setting up a POC.
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Security ml integrations
description: Install and manage Elastic security ML integration packages (beaconing, ded, dga, lmd, pad, problemchild, security_ai).
url: https://grok.com/marketplace/plugins/elastic/elastic
---
name: Security threat hunting
description: Hypothesis-driven threat hunting in Elastic Security using iterative ES|QL exploration.
url: https://grok.com/marketplace/plugins/elastic/elastic
---

### ElevenLabs

name: Agents
description: Build voice AI agents with ElevenLabs.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Dubbing
description: Dub audio and video into other languages using the ElevenLabs Dubbing API (dubbing_v2), preserving the original speakers' voices.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Music
description: Generate music using ElevenLabs Music API.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Setup API key
description: Guides users through setting up an ElevenLabs API key for ElevenLabs MCP tools.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Sound effects
description: Generate sound effects from text descriptions using ElevenLabs.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Speech engine
description: Add real-time voice conversations to a custom agent runtime with ElevenLabs Speech Engine.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Speech to text
description: Transcribe audio to text using ElevenLabs Scribe v2. Use when converting audio/video to text, generating subtitles, transcribing meetings, or processing spoken content.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Text to speech
description: Convert text to speech using ElevenLabs voice AI. Use when generating audio from text, creating voiceovers, building voice apps, or synthesizing speech in 70+ languages.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Voice changer
description: Transform the voice in an audio recording into a different target voice while preserving emotion, timing, and delivery using the ElevenLabs Voice Changer (speech-to-speech) API.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Voice isolator
description: Remove background noise and isolate vocals/speech from audio using ElevenLabs Voice Isolator (audio isolation) API.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Agents platform
description: Manage ElevenLabs voice agents through the connected ElevenLabs MCP server.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Creative studio
description: Generate and edit media through the connected ElevenLabs MCP server — speech, images, video, music, and transcription.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Agent simplification
description: Simplify a complex ElevenLabs voice agent (typically a large workflow agent) into a leaner architecture — fewer workflow nodes, deduplicated prompts, procedures where they help — while PROVING with a…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect agent memory
description: Use when the user wants the agent to remember, learn, save, or memorize a fact, or reports a one-off "the agent said X but should say Y" correction.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect branches versions merge
description: Use when working with agent branches, versions, drafts, traffic splits, or merges.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect create client tool
description: Use when the user wants the agent to trigger something in their own browser, app, or SDK during a call (navigate a page, open or close a dialog, read on-screen context, run client-side code), or asks…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect create llm test
description: Use when the user wants a single-turn test that checks WHAT the agent says for a given turn.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect create simulation test
description: Use when the user wants a full multi-turn conversation test where a simulated user talks to the agent across many turns.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect create tool test
description: Use when the user wants a test asserting the agent CALLS a specific tool (with specific parameters, or does NOT call it).
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect create webhook tool
description: Use when the user wants to give an agent a NEW webhook / server / HTTP tool so it can call an external API (look up a customer, create a ticket, check inventory, hit their backend).
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect edit existing tool
description: Use when the user wants to change an existing tool on their agent (rename it, fix its description, change a webhook URL/headers/auth, add or edit a request-body parameter or response assignment,…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect edit string fields
description: Use when changing wording inside a long text field on an agent (system prompt, first message / greeting, tool description, workflow node prompt, or procedure content) - "add this to the prompt",…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect edit workflows
description: Use when the user wants to build or change an agent's workflow or a specific node ("add a node", "connect these nodes", "route to a phone transfer", "add a condition/edge", "delete this node", "why…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect explain test runs
description: Use when the user asks why a test or test run passed or failed, why one run in a repeat set differs, which procedures or tools were used during a run, or wants a summary of test suite history.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect explore agent
description: Use when starting a task that needs an agent's current setup, or when another skill tells you to explore the agent first, before making recommendations or changes to a ConvAI agent.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect generate agent
description: Use when the user asks to generate, build, or create a new agent from a description ("create an agent for X", "build a chatbot that does Y").
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect get agent ci green
description: Use when an agent's test suite is red and needs to be driven to green.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect llm selection
description: Use when choosing or recommending an LLM for an ElevenLabs agent, or answering "which model should this agent use", questions about region-restricted models, HIPAA/PCI/ZRM model eligibility, or…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect manage procedures
description: Use when you want to add, edit, rename, inspect, or list an agent's procedures, or when a procedure create/edit call fails with schema_mismatch, validation, not_found, a 405, or a 422 missing `type`.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect migrate from competitor
description: Use when the user wants to move a voice agent onto ElevenLabs Conversational AI from another platform — Retell AI, Vapi, or Bland — or hands over an export from one of them to work from.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect migrate to procedures
description: Use when the user wants to migrate a system-prompt-driven agent to a procedure-driven setup, pull step-by-step logic out of a heavy system prompt, or "convert my prompt into procedures".
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect mock all tools
description: Use when a simulation test needs every tool call mocked so runs are deterministic and never hit live systems.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect post call data
description: Use when the user wants to extract structured fields from finished calls (data collection) or define success/failure evaluation criteria for post-call analysis.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect review live calls
description: Review an agent's recent finished conversations to find what is actually going wrong in production, then route each finding to a fix.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect schedule launch
description: Use when preparing an agent change now but applying it later at a specific moment (product launch, marketing go-live, embargo, scheduled announcement).
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect secure for production
description: Use when a customer asks how to make their agent safe, secure, or production-ready, or how to roll it out without risk.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect structured procedures
description: Use when you want to create, rewrite, inspect, or fix a structured / deterministic / flow-style procedure, convert a procedure between free-form and structured, or when a deterministic procedure…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect troubleshoot tool errors
description: Use when an agent tool (webhook/server, client, system, or MCP) errors, fails validation, won't save, isn't being invoked, returns no result, or behaves wrong, including "tool not used", "property…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect turn taking latency
description: Use when the user asks about turn taking, speculative turns, agent response latency, preparing responses while the user speaks, turn eagerness or timeout, or how fast the agent replies.
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Architect update config safely
description: Use when changing an agent setting (LLM, voice, TTS model, language, first message, ASR, guardrails, timeouts, turn-taking, data collection, evaluation criteria) and wanting it to actually apply, or…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Code tools
description: Generate JavaScript/TypeScript modules for ElevenLabs code tools — sandbox tools that export a default async (ctx) => function, call APIs via fetch with ctx.secrets / ctx.config /…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---
name: Fix agent qa ticket
description: Fix an Architect QA triage ticket (agtqa_*) end-to-end via the raw agents API: fetch the ticket + conversation, find the root-cause procedure or prompt text, fix it on a branch, add + run a…
url: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs
---

### Encore

name: Add infrastructure
description: Add infrastructure primitives (databases, Pub/Sub, cron jobs, caching, object storage, secrets) to an Encore service.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore API
description: Create type-safe API endpoints with Encore.ts.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore auth
description: Implement authentication with auth handlers and gateways in Encore.ts.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore code review
description: Review Encore.ts code for best practices and anti-patterns.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Create service
description: Create a new Encore service with API endpoints, database, and infrastructure. Use when the user wants to add a new service, create endpoints, or scaffold a new part of their backend.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore database
description: Database queries, migrations, and ORM integration with Encore.ts.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Debug traces
description: Debug Encore applications using distributed traces.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore frontend
description: Connect React/Next.js apps to Encore.ts backends.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore getting started
description: Get started with Encore.ts - create and run your first app.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go API
description: Create API endpoints with Encore Go.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go auth
description: Implement authentication with Encore Go.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go code review
description: Review Encore Go code for best practices.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go database
description: Database queries and migrations with Encore Go.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go getting started
description: Get started with Encore Go.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go infrastructure
description: Declare infrastructure with Encore Go.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go service
description: Structure services with Encore Go.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore go testing
description: Test APIs and services with Encore Go.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore infrastructure
description: Declare databases, Pub/Sub, cron jobs, caching, object storage, and secrets with Encore.ts.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore migrate
description: Migrate existing backend applications to Encore.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore service
description: Structure and organize Encore.ts services.
url: https://grok.com/marketplace/plugins/encore/encore
---
name: Encore testing
description: Test APIs and services with Vitest in Encore.ts.
url: https://grok.com/marketplace/plugins/encore/encore
---

### Endor Labs Agent Kit

name: AI sast remediation
description: Triages Endor AI SAST findings using exploit-reproduction evidence, data-flow context, and remediation guidance to distinguish actionable vulnerabilities from noise.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Cicd posture
description: Assesses CI/CD and software supply-chain security across an Endor namespace, GitHub organization, selected repositories, or the current repository.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Configuration automation
description: Compares GitHub repository inventory with Endor projects, GitHub App coverage, monitored branches, scan profiles, package-manager integrations, dependency resolution, and reachability evidence.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Dependency reviewer
description: Evaluates an exact package version, summarizes package risk, or reviews dependencies declared by a repository through one focused workflow.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Endor agent kit setup
description: Use when setting up Endor Labs Agent Kit for Grok Build, checking readiness, verifying Endor auth, choosing namespaces, or diagnosing missing endorctl, gh, Endor MCP, or workflow prerequisites.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Findings browser
description: Browses, filters, and summarizes existing Endor findings without starting new scans or performing remediation.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Malware responder
description: Correlates current software supply-chain malware intelligence for affected packages and versions with Endor inventory across a namespace and its child namespaces.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Oss upgrade investigator
description: Evaluates candidate dependency upgrades using Endor VersionUpgrade data, Code Impact Analysis, findings, breaking-change information, and Endor-provided manifest targets.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Remediation planning
description: Previews safe remediation options for existing Endor findings without changing code or opening a pull request.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Sca remediation
description: Plans and applies dependency-vulnerability fixes using Endor SCA findings, VersionUpgrade and Upgrade Impact Analysis evidence, deterministic risk decisions, and local validation.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Troubleshooting
description: Diagnoses Endor setup, authentication, integration, scanning, dependency-resolution, container, reachability, policy, and workflow problems.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---
name: Vulnerability explainer
description: Explains a CVE, GHSA, or Endor vulnerability, optionally in the context of a supplied package and version.
url: https://grok.com/marketplace/plugins/endorlabs/endorlabs
---

### EULER for Partner Managers

name: Generate qbr
description: Generate a Quarterly Business Review (QBR) document for a specific partner using EULER MCP tools.
url: https://grok.com/marketplace/plugins/euler/euler-for-partner-managers
---
name: Partner briefing
description: Generate a pre-meeting briefing about a specific partner — 30-second read with what they'll want to discuss, what you should bring up, and key stats from the last 30 days.
url: https://grok.com/marketplace/plugins/euler/euler-for-partner-managers
---
name: Pending approvals triage
description: Build a prioritized, age-sorted worklist of everything awaiting a customer admin's approval — partner applications, pending referrals, and pending deal registrations — using EULER MCP tools.
url: https://grok.com/marketplace/plugins/euler/euler-for-partner-managers
---
name: Portfolio pulse
description: Generate a one-screen pulse of a customer's entire partner portfolio — totals, top performers, who needs attention, and coverage gaps — using EULER MCP tools.
url: https://grok.com/marketplace/plugins/euler/euler-for-partner-managers
---

### EULER for Partners

name: My deals
description: Show a partner's own deal pipeline with one customer — open deals by stage with amounts, plus closed-won/lost — using EULER MCP tools.
url: https://grok.com/marketplace/plugins/euler/euler-for-partners
---
name: My onboarding
description: Generate a partner's own onboarding and certification progress report — what's done, what's left, and what's overdue across the flows assigned to them by one customer, using EULER MCP tools.
url: https://grok.com/marketplace/plugins/euler/euler-for-partners
---
name: My performance
description: Generate a partner's own performance scorecard with one customer — their EULER health score (0–100), key stats (revenue, deals, commissions, referrals), and the single biggest thing to improve —…
url: https://grok.com/marketplace/plugins/euler/euler-for-partners
---
name: My referrals
description: List a partner's own submitted referrals and deal registrations with one customer and where each stands (pending / approved / rejected), using EULER MCP tools.
url: https://grok.com/marketplace/plugins/euler/euler-for-partners
---
name: Submit a referral
description: Submit a new referral or deal registration on behalf of a partner through chat — fetches the partner's referral form, collects the answers, and sends it via EULER MCP tools.
url: https://grok.com/marketplace/plugins/euler/euler-for-partners
---

### Exa

name: Exa best practices
description: Reference guide for Exa search tools. Covers tool selection, citation standards, search optimization, and troubleshooting. Also useful as background context for improving search quality.
url: https://grok.com/marketplace/plugins/exa/exa
---
name: Exa fetch
description: Read a webpage's full content using Exa.
url: https://grok.com/marketplace/plugins/exa/exa
---
name: Exa web search
description: DEFAULT for all web search and research queries.
url: https://grok.com/marketplace/plugins/exa/exa
---

### Executor

name: Using executor
description: Load Executor's canonical instructions for finding and calling connected integrations. Use when a task needs an external service or the user asks to use Executor.
url: https://grok.com/marketplace/plugins/usefulsoftwareco/executor
---

### Expo

name: Eas app stores
description: Build and submit iOS and Android apps with EAS to TestFlight, the App Store, or Google Play.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Eas hosting
description: Deploy Expo websites and Expo Router API routes to EAS Hosting - export the web bundle, run eas deploy for production and PR preview URLs, manage environment secrets and custom domains, and work…
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Eas observe
description: Use for anything related to EAS Observe - adding `expo-observe` to an Expo project (AppMetricsRoot/ObserveRoot HOC, markInteractive and ObserveInteractiveMarker, the useObserve hook, the Expo Router…
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Eas simulator
description: Run and control a user's app on a remote iOS/Android simulator with Expo Simulators (also called EAS Simulator).
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Eas update
description: Configure and use EAS Update for over-the-air JavaScript and asset updates with expo-updates and EAS CLI.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Eas update insights
description: Check the health of published EAS Update: crash rates, install/launch counts, unique users, payload size, and the split between embedded and OTA users per channel.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Eas workflows
description: Helps understand and write EAS workflow YAML files for Expo projects.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo animation
description: Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which properties, spring or timing,…
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo app clip
description: Add an iOS App Clip target to an Expo app.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo brownfield
description: Integrate Expo and React Native into an existing native iOS or Android app.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo data fetching
description: Use when implementing or debugging ANY network request, API call, or data fetching.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo design system
description: Build and maintain a design system inside an Expo app - a reusable theme of design tokens (color, spacing, typography, radius, shadow, motion), reusable component structure with variant/size/state…
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo dev client
description: Build and distribute Expo development clients locally or via TestFlight for internal testing. For production TestFlight releases and store submission, use the eas-app-stores skill.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo dom
description: Use Expo DOM components to run web code in a webview on native and as-is on web.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo examples
description: Expo's official example projects - the expo/examples repo of ~70 `with-*` integrations (Stripe, Clerk, Supabase, OpenAI, maps, Reanimated, SQLite, Skia, NativeWind, and more).
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo module
description: Guide for creating and writing Expo native modules and views using the Expo Modules API (Swift, Kotlin, TypeScript).
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo native UI
description: Build beautiful, native-feeling Expo screens.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo overview
description: Entry point and router for every Expo or EAS task.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo project structure
description: Folder structure for a new Expo app.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo router
description: Navigation and routing for Expo Router.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo UI
description: Build native UI with the @expo/ui package: real SwiftUI on iOS and Jetpack Compose on Android.
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo upgrade
description: Guidelines for upgrading Expo SDK versions and fixing dependency issues
url: https://grok.com/marketplace/plugins/expo/expo
---
name: Expo web to native
description: Migrate an existing web React app to a native iOS/Android app with Expo.
url: https://grok.com/marketplace/plugins/expo/expo
---

### Extend

name: Extend API
description: Use when writing code against the Extend document processing API or SDKs - building extraction, classification, splitting, parsing, PDF form-filling, or workflow integrations, authoring extraction…
url: https://grok.com/marketplace/plugins/extend/extend
---
name: Extend CLI
description: Use when extracting structured data from PDFs or images, parsing documents to text or markdown, classifying or identifying the type of a document (e.g.
url: https://grok.com/marketplace/plugins/extend/extend
---

### fal

name: Character design
description: Build consistent character designs and character media with fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Cinematography
description: Design cinematic image and video prompts for fal.ai. Use for shot language, camera movement, lighting, lens choices, color grade, scene blocking, film texture, and production-ready visual direction.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Commercial
description: Plan and produce commercial image or video assets with fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fal gamedev
description: Generate 2D game assets with fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fal media
description: Generate, edit, or process media through fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fal models catalog
description: Navigate fal.ai model families by media modality and production role.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fal prompting
description: Apply model-family-specific prompting for fal.ai endpoints after an endpoint has been selected.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fal recipes
description: Use-case-driven fal.ai production recipes.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fal regenerate 3d
description: Build a polished 3D character-selector experience with fal.ai assets.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fal workflow
description: Design multi-step fal.ai media workflows for MCP execution.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Fan cam
description: Create personalized live sports broadcast fan-cam videos with fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Marketing
description: Plan campaign-level marketing asset production with fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Model routing
description: Choose production-ready fal.ai endpoint IDs for MCP media workflows.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Storytelling
description: Build multi-shot narrative image, video, and audio workflows with fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---
name: Ugc
description: Plan and produce UGC-style creator ads and social videos with fal.ai.
url: https://grok.com/marketplace/plugins/fal/fal-ai
---

### Fastio

name: Fast io
description: Workspaces for agentic teams.
url: https://grok.com/marketplace/plugins/fastio/fast-io
---

### Firebase

name: Firebase AI logic basics
description: Official skill for integrating Firebase AI Logic (Gemini API) into web applications. Covers setup, multimodal inference, structured output, and security.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase app hosting basics
description: Deploy and manage web apps with Firebase App Hosting. Use this skill when deploying Next.js/Angular apps with backends.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase auth basics
description: Guide for setting up and using Firebase Authentication. Use this skill when the user's app requires user sign-in, user management, or secure data access using auth rules.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase basics
description: Provides foundational setup, authentication, and project management workflows for Firebase using the Firebase CLI.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase crashlytics
description: Comprehensive guide for Firebase Crashlytics, including provisioning and SDK usage.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase data connect
description: Builds and deploys Firebase SQL Connect (aka Firebase Data Connect) backends with PostgreSQL securely.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase firestore
description: Sets up, manages, and executes queries against Cloud Firestore database instances.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase hosting basics
description: Skill for working with Firebase Hosting (Classic). Use this when you want to deploy static web apps, Single Page Apps (SPAs), or simple microservices. Do NOT use for Firebase App Hosting.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase remote config basics
description: Comprehensive guide for Firebase Remote Config, including template management and SDK usage.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Firebase security rules auditor
description: A skill to evaluate how secure Firestore security rules are. Use this when Firestore security rules are updated to ensure that the generated rules are extremely secure and robust.
url: https://grok.com/marketplace/plugins/firebase/firebase
---
name: Xcode project setup
description: Safely modifies Xcode projects (.pbxproj) to add Swift Packages and link files. Use this skill whenever an iOS project needs dependencies installed (e.g. Firebase, Alamofire).
url: https://grok.com/marketplace/plugins/firebase/firebase
---

### Firecrawl

name: Brand identity
description: Collect a named organization's existing logo, color palette, fonts, and homepage messaging for a pitch deck, sales presentation, proposal, or other document.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Business contact research
description: Find published business email addresses, official contact pages, and contact information for companies, shops, and local services.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Design
description: Extract an existing website's visual system into an implementation-ready DESIGN.md with design tokens, layout, components and image references.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Enrich lead
description: Enrich one professional or a supplied lead list/CSV and return a sourced contact card or enriched table with name, current title, employer, location, professional profile URL and employment history.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Fantasy sports
description: Help fantasy players make start/sit, waiver, streaming, trade, draft and keeper decisions using current player news, usage, matchups and their league's scoring.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Find leads
description: Build a ranked list of professionals matching role, seniority, company size, location, technology or named target companies.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Firecrawl
description: Use when a request needs external sources, current facts, listings, a supplied URL, papers, or library and API documentation.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Firecrawl deep research
description: Deep research with Firecrawl.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Flights and hotels
description: Find flight fares and hotel prices and availability for given dates, such as the cheapest flights between two cities, one-way or round trip, nonstop options, and hotels with total prices, ratings and…
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Get started
description: Get users started with Firecrawl by discovering the right tools, explaining their practical benefits, and delivering a useful first result in chat.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Job postings
description: Find current job postings on employer career pages and job boards.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Local businesses
description: Find restaurants, cafes, shops, clinics and other local businesses near a place, with address, phone, website, rating, reviews, opening hours and directions.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Markets and filings
description: Get stock quotes, price history, earnings dates and estimates, dividends, and SEC filings such as 10-K, 10-Q and 8-K, with exact figures and source links.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: News coverage
description: Find current news coverage of a topic, company, person or event for a given period, with dated, cited headlines and the articles themselves.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Prices and plans
description: Find and compare current prices for products and for plans and subscriptions to software, AI tools and services, with pricing tiers, fees, rates, tariffs and usage-based pricing such as per-seat,…
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Property listings
description: Find apartments and houses for rent, homes for sale, recently sold homes and their sale prices, home value estimates, and office or warehouse space, with current listings filtered by rent or price,…
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Read docs
description: Read current or version-specific official documentation for libraries, frameworks, SDKs and APIs instead of relying on memory, which may be outdated.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Seo audit
description: Inspect a website's titles, meta descriptions, headings, canonicals, structured data and internal links for on-page and technical SEO issues.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---
name: Video transcripts
description: Get the transcript of a video or podcast episode from its page or a transcript source, and summarize, quote or search what was said, with timestamps or speakers when available.
url: https://grok.com/marketplace/plugins/firecrawl/firecrawl
---

### Forge

name: Artifact collaboration
description: Display, edit, and collaborate on Forge journey artifacts — formatted downloads, markdown updates, impact analysis, and inline section comments.
url: https://grok.com/marketplace/plugins/opsera/forge
---
name: Dev activity
description: Sync and validate developer activity in Forge — pull commits and PRs from linked repos, verify data consistency, and replay missed events.
url: https://grok.com/marketplace/plugins/opsera/forge
---
name: Forge score
description: Query ForgeScore codebase health metrics for a project — composite score, dimension breakdown, findings, and history.
url: https://grok.com/marketplace/plugins/opsera/forge
---
name: Journey
description: Manage Forge journey progress — stage approvals, generation, chat, and blockers.
url: https://grok.com/marketplace/plugins/opsera/forge
---
name: Project context
description: Set up and query Forge project context — select projects, list linked repos, manage artifacts, and configure repositories.
url: https://grok.com/marketplace/plugins/opsera/forge
---
name: Work orders
description: Manage Forge work orders — list, pick, update, transition, and complete development tasks.
url: https://grok.com/marketplace/plugins/opsera/forge
---

### Freight Right

name: Booking handoff
description: Freight Right booking preparation — turn a chosen offer into a confirmation link that the customer opens and submits themselves, then read what they decided.
url: https://grok.com/marketplace/plugins/freight-right/freightright
---
name: Connection and billing
description: Freight Right connection status, permissions and billing accounts.
url: https://grok.com/marketplace/plugins/freight-right/freightright
---
name: Instant pricing
description: Freight Right instant freight prices — live carrier rates for FCL, LCL, AIR and LTL shipments.
url: https://grok.com/marketplace/plugins/freight-right/freightright
---
name: Quote requests
description: Freight Right quote requests — ask Freight Right's pricing team for a price that instant rates cannot give.
url: https://grok.com/marketplace/plugins/freight-right/freightright
---
name: Shipment tracking
description: Freight Right shipment tracking — find a shipment by any reference, list what is arriving, departing or delivering in a date window, and read one shipment in full with its legs, milestones and…
url: https://grok.com/marketplace/plugins/freight-right/freightright
---

### Fullenrich

name: Full crm
description: Use when the user wants to move already enriched contacts into a CRM and has a separate CRM MCP connected.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full csv
description: Use when the user uploads a CSV file containing contacts (LinkedIn URLs, names + companies, or any combination) and wants to enrich them with verified emails and phone numbers via FullEnrich.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full lookalike
description: Use when the user has a LinkedIn profile and wants to find similar people — same type of role, seniority, industry, and company size.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full meeting
description: Use when the user has an upcoming meeting and wants a comprehensive brief on the person they're meeting.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full org
description: Use when the user wants to map a company's team structure, visualize the org chart, and identify the right people to contact.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full outreach
description: Use when the user wants to craft hyper-personalized outreach messages for B2B contacts.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full prospecting
description: Use when the user wants to find and enrich B2B contacts matching an ICP.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full sequence
description: Use when the user wants to design and deploy a multi-touch outreach sequence.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---
name: Full talent
description: Use when the user wants to source candidates for a role.
url: https://grok.com/marketplace/plugins/fullenrich/fullenrich
---

### Fullstory

name: Comparisons
description: How to structure A vs B comparisons in Fullstory — when to use dimensionality (event/session properties) vs separate segments (user-level properties), and why the distinction matters for correctness.
url: https://grok.com/marketplace/plugins/fullstory/fullstory
---
name: General analysis
description: Fullstory analytics workflow.
url: https://grok.com/marketplace/plugins/fullstory/fullstory
---
name: Session review
description: Use when diagnosing user-reported issues, investigating bugs, analyzing user behavior, or validating UI correctness using Fullstory session recordings.
url: https://grok.com/marketplace/plugins/fullstory/fullstory
---

### GitBook

name: Build integration
description: Build, develop, and publish GitBook integrations — apps that run inside GitBook to add custom blocks, react to events, connect external services via OAuth, and extend the editor.
url: https://grok.com/marketplace/plugins/gitbook/gitbook
---
name: Configure site
description: Create and maintain entire GitBook documentation sites end-to-end — design the site structure from source content, scaffold a Git repository in monorepo layout, set up the GitHub/GitLab remote, drive…
url: https://grok.com/marketplace/plugins/gitbook/gitbook
---
name: Cr create
description: Drive an end-to-end GitBook docs review flow from Claude Code by calling the GitBook REST API directly with curl (no CLI) — create a change request, push content (update an existing page AND create a…
url: https://grok.com/marketplace/plugins/gitbook/gitbook
---
name: Cr review
description: Review GitBook change requests from Claude Code by calling the GitBook REST API directly with curl (no CLI) — the reviewer-side companion to cr-create (the authoring side over the same API).
url: https://grok.com/marketplace/plugins/gitbook/gitbook
---
name: Write docs
description: Write, author, edit, and format GitBook documentation pages in Git-synced repos, IDEs, or any text editor.
url: https://grok.com/marketplace/plugins/gitbook/gitbook
---
name: Write openapi
description: Author, configure, structure, and troubleshoot OpenAPI/Swagger API reference documentation in GitBook.
url: https://grok.com/marketplace/plugins/gitbook/gitbook
---

### GitHits

name: Githits code
description: Use whenever invoking the GitHits CLI for public OSS source, documentation, or example evidence, including code search/grep, file navigation, source verification, docs lookup, or canonical…
url: https://grok.com/marketplace/plugins/githits/githits
---
name: Githits MCP
description: Route public OSS code, documentation, examples, and package questions to GitHits tools.
url: https://grok.com/marketplace/plugins/githits/githits
---
name: Githits onboarding
description: Use when the user asks to install, connect, configure, sign in to, sign up for, or start using GitHits.
url: https://grok.com/marketplace/plugins/githits/githits
---
name: Githits package
description: Use whenever invoking the GitHits CLI for public package or dependency evidence, including metadata, versions, licenses, vulnerabilities, dependency graphs, changelogs, release notes, or upgrade…
url: https://grok.com/marketplace/plugins/githits/githits
---

### GitLab

name: Gitlab ci author
description: Write, debug, and optimize GitLab CI/CD pipeline configuration files.
url: https://grok.com/marketplace/plugins/gitlab/gitlab
---

### Glean

name: Catch up
description: Catch up on what you missed while away — meetings, decisions, action items, mentions, and important threads from a defined time window.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Code owners
description: Identify who owns, maintains, or has expertise in a specific code area — use when asked who to talk to about a system, who to request a code review from, or who has been actively working in a…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Codebase context
description: Gather architectural context about an internal system from code and documentation across the organization — use when asked to understand a system's architecture, find its repos, or get an overview…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Find examples
description: Find usage examples of an API, library, or code pattern across internal repositories — use when looking for how other teams use an internal API, library, or pattern before implementing something new.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Find expert
description: Find subject matter experts on a topic, technology, or internal system by combining real expertise signals (code contributions, document authorship, and meeting or discussion activity) rather than…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Gleanrun
description: Discover and run Glean skills for enterprise app tasks
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Meeting prep
description: Prepare for an upcoming meeting — surface context from past meetings, related docs, and attendee information.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Onboarding
description: Get up to speed on a new team, project, or area — surface key people, foundational docs, current priorities, and recent activity.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Plan prep
description: Research enterprise context before plan mode — surface design docs, similar implementations, stakeholders, and related systems before architecting or designing a feature.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Project awareness
description: Quick project context — surface a project's status, owner, recent activity, and key links.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Project handoff
description: Generate a comprehensive handoff document so someone new can take over a project — current state, key people, essential knowledge, open items, and a first-30-days plan.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Search
description: Search Glean enterprise knowledge - use for find the doc about, search for, where is, look up, search company knowledge, search Glean for; returns vetted results with freshness and authority…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Similar code
description: Find similar implementations and prior art for a code pattern across internal repositories — use when checking whether something already exists internally before building it, or looking for reference…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Skill creation guide
description: Guide the user through authoring a new agent skill — when a skill is worth creating, the SKILL.md format, progressive disclosure, and common pitfalls.
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Stakeholders
description: Identify people who need to approve, consult on, or be informed about a change or project — use when someone asks who needs to know about a change, who should be looped in, who needs to approve, who…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Using glean
description: Use Glean MCP tools to answer questions about company documents, internal wikis, policies, RFCs, design docs, people, teams, meetings, decisions, action items, email, calendar events, internal code,…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Using glean code
description: Search and analyze internal source code across the organization's repositories — use when asked how something is implemented, where the code for a system lives, who has been working on a codebase, or…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Using glean productivity
description: Synthesize the user's own work activity, priorities, and recent context using Glean — use when the user asks about their recent work, what they accomplished, what is urgent, what needs their…
url: https://grok.com/marketplace/plugins/glean/glean
---
name: Verify rfc
description: Verify an RFC or design doc against the actual implementation — find drift, missing pieces, and undocumented changes.
url: https://grok.com/marketplace/plugins/glean/glean
---

### Glean Developer Docs

name: Dev docs guide
description: Search the public Glean developer documentation for API, SDK, MCP, authentication, indexing, and integration details.
url: https://grok.com/marketplace/plugins/glean/glean-dev-docs
---

### Golf Intelligence by Stracka

name: Golf
description: Use Golf Intelligence course search, scorecard, mapped course data, detail, and green slope imagery when building a golf app.
url: https://grok.com/marketplace/plugins/golf-data/golf
---

### Google Docs

name: Google docs
description: Author and edit Google Docs with the google-docs tools - structured writing, character and paragraph styling, lists, tables, images, headers/footers.
url: https://grok.com/marketplace/plugins/cursor/google-docs
---

### Google Slides

name: Google slides
description: Build and edit Google Slides through the google-slides MCP tools - slides, grids of cards and columns, text boxes, shapes, images, tables, styling, layout inspection, and per-slide PNG rendering.
url: https://grok.com/marketplace/plugins/cursor/google-slides
---

### Grafana Cloud

name: Grafana cloud MCP tools
description: Connect to and use the Grafana Cloud MCP server effectively.
url: https://grok.com/marketplace/plugins/grafana-labs/grafana-cloud-mcp
---

### Grafana Labs

name: Grafana assistant CLI
description: Use the grafana-assistant CLI to interact with Grafana Assistant via A2A API.
url: https://grok.com/marketplace/plugins/grafana-labs/grafana-assistant
---

### Grok Voice

name: Add dictation
description: Use when the user runs /add-dictation or wants speech turned into text with Grok speech-to-text: a mic button that dictates into the composer, live captions, or transcribing recorded audio (files,…
url: https://grok.com/marketplace/plugins/cursor/grok-voice
---
name: Add read aloud
description: Use when the user runs /add-read-aloud or wants the app to speak text with Grok text-to-speech: read-aloud button on assistant replies, auto-speak, TTS, voice output, narration, IVR prompts, speech…
url: https://grok.com/marketplace/plugins/cursor/grok-voice
---
name: Add voice
description: Use when the user runs /add-voice, types Voice Mode, or asks to add Grok realtime voice to an app, including replacing an STT-LLM-TTS cascade or OpenAI Realtime.
url: https://grok.com/marketplace/plugins/cursor/grok-voice
---
name: Debug voice
description: Use when the user runs /debug-voice, says voice mode has flaws, asks to see or capture what happened in a Grok realtime voice session, or a voice integration has no debug logging yet.
url: https://grok.com/marketplace/plugins/cursor/grok-voice
---

### GrowthBook

name: Analytics
description: Chart GrowthBook product data, build Analytics dashboards, manage the metric catalog, or query the warehouse directly — run Product Analytics explorations, save charts together on a dashboard, search…
url: https://grok.com/marketplace/plugins/growthbook/growthbook
---
name: Experiments
description: Design, launch, analyze, and stop GrowthBook A/B tests, and search or record durable Learnings across experiments.
url: https://grok.com/marketplace/plugins/growthbook/growthbook
---
name: Feature flags
description: Read and modify GrowthBook feature flags — create, search, toggle, target, schedule, ramp, monitor, publish drafts, and archive.
url: https://grok.com/marketplace/plugins/growthbook/growthbook
---
name: Gb setup
description: Configure GrowthBook API credentials and the trusted app origin so the other skills can run and link to the UI.
url: https://grok.com/marketplace/plugins/growthbook/growthbook
---

### GSAP

name: Gsap core
description: Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion).
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---
name: Gsap frameworks
description: Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount.
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---
name: Gsap performance
description: Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching.
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---
name: Gsap plugins
description: Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack,…
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---
name: Gsap react
description: Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup.
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---
name: Gsap scrolltrigger
description: Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers.
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---
name: Gsap timeline
description: Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback.
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---
name: Gsap utils
description: Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe.
url: https://grok.com/marketplace/plugins/gsap/gsap-skills
---

### Gumloop

name: Gumloop
description: Work with Gumloop through its hosted MCP server.
url: https://grok.com/marketplace/plugins/gumloop/gumloop
---

### Harness

name: Analyze costs
description: Analyze cloud costs, find optimization opportunities, and track anomalies using Harness CCM via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Audit report
description: Generate audit reports and compliance trails using Harness audit trail data via MCP v2 tools.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Chaos experiment
description: Create and manage chaos experiments using Harness Chaos Engineering via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create agent
description: Create and update Harness AI agent instances for automated code and infrastructure tasks.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create agent template
description: Generate Harness Agent Template files for AI-powered automation agents.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create connector
description: Generate Harness Connector YAML for integrations and create/test via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create environment
description: Generate Harness Environment YAML for deployment targets and create via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create infrastructure
description: Generate Harness Infrastructure Definition YAML for deployment targets and create via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create pipeline
description: Generate Harness v0 Pipeline YAML for CI/CD workflows and create them via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create pipeline v1
description: Generate Harness v1 simplified Pipeline YAML using the new concise syntax with flat structure, ${{ }} expressions, script field, and action steps.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create policy
description: Create OPA governance policies for Harness via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create secret
description: Generate Harness Secret definitions and manage secrets via MCP v2 tools.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create service
description: Generate Harness Service YAML for deployable workloads and create via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create template
description: Generate Harness v0 Template YAML for reusable pipeline components (Step, Stage, Pipeline, StepGroup) and create them via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Create trigger
description: Generate Harness Trigger YAML for automated pipeline execution and create via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Debug pipeline
description: Diagnose Harness pipeline executions via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Dora metrics
description: Generate DORA metrics and engineering performance reports using Harness SEI via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Gitops status
description: Monitor GitOps application health, sync status, and manage ArgoCD deployments via Harness MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Manage delegates
description: Monitor and manage Harness Delegates via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Manage feature flags
description: Manage Harness Feature Flags (FME / Split.io) via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Manage freeze windows
description: Manage Harness deployment freeze windows via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Manage pull requests
description: Manage Harness Code pull requests via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Manage roles
description: Manage Harness RBAC roles, role assignments, permissions, and resource groups via MCP v2 tools.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Manage slos
description: Assist with Harness Service Reliability Management (SRM) tasks that the MCP server currently supports: pulling recent deployments for incident correlation, generating on-call handover reports from…
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Manage users
description: Manage Harness users, user groups, and service accounts via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Migrate pipeline
description: Migrate Harness pipelines from v0 to v1 simplified format via MCP tools.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Run pipeline
description: Execute and monitor Harness pipeline runs via MCP tools.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Scorecard review
description: Review service maturity scorecards and compliance using Harness IDP via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Security report
description: Generate security compliance reports using Harness SCS and STO via MCP.
url: https://grok.com/marketplace/plugins/harness/harness
---
name: Template usage
description: Track Harness template dependencies, usage, and adoption via MCP v2 tools.
url: https://grok.com/marketplace/plugins/harness/harness
---

### Heptabase

name: Explainer studio
description: Turns teaching material (lecture notes, a book chapter, a paper, a design document, a codebase) into narrated, animated explainer videos with the Heptabase Explainer Studio command-line tool on the…
url: https://grok.com/marketplace/plugins/heptabase/heptabase
---

### here.now

name: Here now
description: here.now lets agents publish websites and files to live URLs in seconds.
url: https://grok.com/marketplace/plugins/here-now/here.now
---

### HeyGen

name: Heygen avatar
description: Create a persistent HeyGen avatar — a reusable face + voice identity for the agent, the user, or any named character — powered by HeyGen Avatar V technology.
url: https://grok.com/marketplace/plugins/heygen/heygen
---
name: Heygen video
description: Generate HeyGen presenter videos via the v3 Video Agent pipeline — handles Frame Check (aspect ratio correction), prompt engineering, avatar resolution, and voice selection.
url: https://grok.com/marketplace/plugins/heygen/heygen
---
name: Heygen translate
description: Translate and dub a video into another language with voice cloning and lip-sync, powered by HeyGen Video Translation.
url: https://grok.com/marketplace/plugins/heygen/heygen
---

### Hostinger

name: Audit hosting
description: Audit a Hostinger web hosting account (Shared, Cloud and Agency plans) and report what needs attention: every plan and website, SSL problems, broken or vulnerable WordPress installs, failed Node.js…
url: https://grok.com/marketplace/plugins/hostinger/hostinger-cursor-plugin
---
name: Connect domain
description: Connect a custom domain to a website on Hostinger web hosting (Shared, Cloud or Agency plans) end to end: attach the domain to the site, point DNS at Hostinger without breaking existing email or…
url: https://grok.com/marketplace/plugins/hostinger/hostinger-cursor-plugin
---
name: Deploy to hosting
description: Deploy an existing project to a website on Hostinger web hosting (Shared, Cloud or Agency plans) and keep it deployed: picks the right deploy for static sites, Node.js apps (Next.js, Nuxt, Express,…
url: https://grok.com/marketplace/plugins/hostinger/hostinger-cursor-plugin
---
name: Hostinger headless
description: Build, connect, or iterate on a website hosted on Hostinger — provision hosting and a domain, optionally seed an ecommerce store with a real hosted checkout or a WordPress content backend (headless…
url: https://grok.com/marketplace/plugins/hostinger/hostinger-cursor-plugin
---
name: Maintain wordpress
description: Keep WordPress sites on Hostinger web hosting updated and secure: checks core, plugin and theme versions, known vulnerabilities and install health on one site or every site in the account, reports…
url: https://grok.com/marketplace/plugins/hostinger/hostinger-cursor-plugin
---
name: Migrate to hosting
description: Move an existing website from another host to Hostinger web hosting (Shared, Cloud or Agency plans) without downtime: WordPress sites from a files archive and SQL dump, static and PHP sites from an…
url: https://grok.com/marketplace/plugins/hostinger/hostinger-cursor-plugin
---
name: Troubleshoot website
description: Diagnose and fix a website on Hostinger web hosting (Shared, Cloud or Agency plans) that is down, slow, erroring, insecure or failing to build.
url: https://grok.com/marketplace/plugins/hostinger/hostinger-cursor-plugin
---

### HTML/CSS to Image

name: Hcti image generation
description: Let AI agents capture live website screenshots, render HTML/CSS, and populate reusable templates as images or PDFs—without managing a browser.
url: https://grok.com/marketplace/plugins/html-css-to-image/html-css-to-image
---
name: Hcti open graph images
description: Create and implement HCTI dynamic Open Graph image configurations that render webpages or populate templates from page metadata.
url: https://grok.com/marketplace/plugins/html-css-to-image/html-css-to-image
---

### Hugging Face

name: Hf CLI
description: Hugging Face Hub CLI (`hf`) for downloading, uploading, and managing models, datasets, spaces, buckets, repos, papers, jobs, and more on the Hugging Face Hub.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface best
description: Use when the user asks about finding the best, top, or recommended model for a task, wants to know what AI model to use, or wants to compare models by benchmark scores.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface community evals
description: Run evaluations for Hugging Face Hub models using inspect-ai and lighteval on local hardware.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface datasets
description: Use this skill for Hugging Face Dataset Viewer API workflows that fetch subset/split metadata, paginate rows, search text, apply filters, download parquet URLs, and read size or statistics.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface gradio
description: Build Gradio web UIs and demos in Python. Use when creating or editing Gradio apps, components, event listeners, layouts, or chatbots.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface llm trainer
description: Train or fine-tune language and vision models using TRL (Transformer Reinforcement Learning) or Unsloth with Hugging Face Jobs infrastructure.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface local models
description: Use to select models to run locally with llama.cpp and GGUF on CPU, Mac Metal, CUDA, or ROCm.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface lora space builder
description: Build and publish a Gradio demo on Hugging Face Spaces for a user-provided LoRA.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface paper publisher
description: Publish and manage research papers on Hugging Face Hub.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface papers
description: Look up and read Hugging Face paper pages in markdown, and use the papers API for structured metadata such as authors, linked models/datasets/spaces, Github repo and project page.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface spaces
description: Build, deploy, and maintain applications on Hugging Face Spaces — Gradio / Docker / Static SDKs, ZeroGPU and dedicated hardware, model loading, debugging, buckets, inference providers, community…
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface tool builder
description: Use this skill when the user wants to build tool/scripts or achieve a task where using data from the Hugging Face API would help.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface trackio
description: Track and visualize ML training experiments with Trackio.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface vision trainer
description: Trains and fine-tunes vision models for object detection (D-FINE, RT-DETR v2, DETR, YOLOS), image classification (timm models — MobileNetV3, MobileViT, ResNet, ViT/DINOv3 — plus any Transformers…
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Huggingface zerogpu
description: AI demos and GPU compute with Gradio Spaces and Hugging Face Spaces ZeroGPU.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Train sentence transformers
description: Train or fine-tune sentence-transformers models across `SentenceTransformer` (bi-encoder; dense or static embedding model; for retrieval, similarity, clustering, classification, paraphrase mining,…
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Transformers js
description: Use Transformers.js to run state-of-the-art machine learning models directly in JavaScript/TypeScript.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---
name: Trl training
description: Train and fine-tune transformer language models using TRL (Transformers Reinforcement Learning). Supports SFT, DPO, GRPO, KTO, RLOO and Reward Model training via CLI commands.
url: https://grok.com/marketplace/plugins/huggingface/huggingface-skills
---

### HyperFrames by HeyGen

name: Figma
description: Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connector-assisted motion.
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Hyperframes
description: Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clips, title cards, captions…
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Hyperframes CLI
description: HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures.
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Hyperframes registry
description: About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves.
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Media use
description: Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks - with HeyGen or free…
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Remotion to hyperframes
description: Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or plain HTML/CSS…
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Reverse any video
description: Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame.
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Slideshow
description: Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an existing page into one.
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---
name: Style sampling
description: Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic.
url: https://grok.com/marketplace/plugins/heygen/hyperframes
---

### IFTTT

name: Ifttt build applet
description: Build, edit, and test IFTTT Applets step by step — service discovery, step templates, account selection, ingredients, and Filter Code.
url: https://grok.com/marketplace/plugins/ifttt/ifttt
---
name: Ifttt setup
description: Set up and authenticate the IFTTT MCP connection, understand IFTTT concepts (services, triggers, queries, actions, Applets), and learn which IFTTT tools to reach for.
url: https://grok.com/marketplace/plugins/ifttt/ifttt
---

### Impeccable

name: Impeccable
description: Use when the user wants to design, redesign, shape, critique, audit, polish, clarify, distill, harden, optimize, adapt, animate, colorize, extract, or otherwise improve a frontend interface.
url: https://grok.com/marketplace/plugins/renaissance-geek/impeccable
---

### incident.io

name: Architecture
description: Answer questions about how the organisation's own systems are built and run — what a system is, who owns it, where it runs, what it depends on and what depends on it, and the real names of things…
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Architecture author
description: Write and maintain architecture docs — the documents that say what each system is, where it runs, what it depends on, and the real names of things (cloud projects, clusters, namespaces, hostnames,…
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Catalog
description: The organisation's catalog in incident.io: its types and entries (services, teams, components, customers, users and whatever else it models), their attributes, and the references between them.
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Doctor
description: Review the health of your incident.io agent estate — plugins, skills, connections — and say what to fix, without fixing anything itself.
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Extensions
description: Set up, explain and troubleshoot incident.io extensions: the plugins of skills and the connectors (MCP servers, HTTP APIs) that give incident.io's agents an organisation's own knowledge and tools.
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Incidents
description: Reading and changing incidents in incident.io: status, severity, roles, fields, updates, channel messages and the AI investigation.
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: On call
description: Who is on call in incident.io and how they get paged: schedules, rotas and shifts, overrides, cover requests, escalation paths, and pages (escalations).
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Postmortem
description: Work with an incident's postmortem document — the write-up a team produces after an incident.
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Skill authoring
description: Create and improve the skills in your own plugins — the ones incident.io's agents and your coding agents load.
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Talking to the user
description: How the incident.io skills speak to the person in the session: what the user hears and what goes in the record, ending each reply with one next step, keeping a fixed milestone list through a…
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---
name: Telemetry
description: Query an organization's observability data — logs, metrics, traces, profiles, dashboards, Kubernetes, SQL databases — with the incident.io telemetry tools.
url: https://grok.com/marketplace/plugins/incident.io/incident-io
---

### Jam

name: Add voiceover
description: Add a spoken voiceover to a video: write the script for the ear, voice it line by line with ElevenLabs, Kokoro (a free local model) or your own text-to-speech command, and lay each line under the…
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam
description: Route a Jam (a jam.dev screen recording or screenshot with the console, network and user actions attached) to the right Jam skill.
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam annotate
description: Turn a screenshot into a Jam (a shareable jam.dev screenshot with context attached) that points at the problem, with boxes, arrows, notes, redactions and blurs drawn by `jam create jam`.
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam fix
description: Find the root cause of a bug from a Jam (a jam.dev screen recording with the console, network and user actions attached), and fix it when the user asks.
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam proof
description: Record work you can see on screen with `jam record` and publish it as a Jam link (a shareable jam.dev recording with the console and network attached).
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam proof table
description: At the end of a batch of agent work (several fixes, a test run, a set of tickets), return one table that ties each claim to the Jam (a jam.dev screen recording with the console and network attached)…
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam setup
description: Set up Jam (jam.dev screen recordings and screenshots with the console, network and user actions attached) for this coding agent in one run, in order - install the Jam CLI, sign in, connect Jam MCP,…
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam to e2e
description: Turn a Jam (a jam.dev screen recording with the console, network and user actions attached) into steps and an end-to-end test in the project's own runner and language, with first-class guidance for…
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam to tasks
description: Turn a narrated Jam (a jam.dev screen recording with the speaker's transcript, console, network and user actions attached) into a numbered list of every change the person asked for, each tied to the…
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Jam to ticket
description: File a Jam (a jam.dev screen recording with the console, network and user actions attached) as an issue in the team's tracker, such as Linear, GitHub Issues or Jira, with the link, repro steps, the…
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Record demo
description: Record a narrated, human-paced demo video of a web feature with agent-browser: a smooth pointer, typing a viewer can read, no dead air, clicks paced to land on the narration, and a camera directed…
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Record terminal proof
description: Record a terminal run with asciinema and render it to a GIF that plays inline on GitHub, plus an MP4 when one is needed.
url: https://grok.com/marketplace/plugins/jam/jam
---
name: Video to jam
description: Turn a video file someone already has (an MP4, a Loom download, a long call or screen recording) into Jams (shareable jam.dev recordings with a transcript), one per issue, cut where the speaker moves…
url: https://grok.com/marketplace/plugins/jam/jam
---

### Jetpost

name: Jetpost share
description: Use when the user finishes work worth reading (plan, spec, doc, summary, research, decision, draft), asks to send, email, share, or forward work or a Jetpost note to someone, or has a note and asks…
url: https://grok.com/marketplace/plugins/jetpost/jetpost
---

### JFrog

name: Jfrog
description: Interact with the JFrog Platform via the JFrog CLI, JFrog MCP server and REST/GraphQL APIs.
url: https://grok.com/marketplace/plugins/jfrog/jfrog
---
name: Jfrog AI catalog
description: Discover, search, install, update, remove, and publish agent skills and plugins hosted in the JFrog AI Catalog (Artifactory) via the JFrog CLI (`jf skills`, `jf agent plugins`) and JFrog Agent Guard.
url: https://grok.com/marketplace/plugins/jfrog/jfrog
---
name: Jfrog init
description: Set up and verify the JFrog plugin. Run on first install, to complete initial configuration, or to diagnose a broken setup.
url: https://grok.com/marketplace/plugins/jfrog/jfrog
---
name: Jfrog MCP management
description: Use to install, list, or remove MCP servers, and to discover which MCPs the user can install — including questions about available, approved, or allowed MCPs for a project.
url: https://grok.com/marketplace/plugins/jfrog/jfrog
---
name: Jfrog package curation
description: Check/download a package (npm, Maven, PyPI, Go...) via JFrog — safe, allowed, curated?
url: https://grok.com/marketplace/plugins/jfrog/jfrog
---
name: Jfrog reference architecture
description: Guides JFrog Platform topology, sizing (RPM, t-shirt templates), deployment, multi-site use cases, SaaS vs self-managed, HA, air-gapped, and disaster recovery using the official Reference…
url: https://grok.com/marketplace/plugins/jfrog/jfrog
---
name: Jfrog setup package managers
description: Use this skill when the user asks to set up, configure, bind, or connect a package manager (npm, pip, uv, pipenv, maven, gradle, go, docker, helm, ...) to JFrog Artifactory via `jf setup` and…
url: https://grok.com/marketplace/plugins/jfrog/jfrog
---

### Kapa

name: Kapa check
description: Check what a Kapa project holds and whether it answers questions. Use when the user wants to see their sources and ingestion status, or diagnose thin or wrong answers.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa gaps
description: Show what people ask that a Kapa project cannot answer, and what they ask most. Use when the user wants to find coverage gaps or decide what content to write next.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup
description: Set up a Kapa project by connecting a knowledge source and checking it ingests. Use when the user wants to start with Kapa or add a source and has not said which kapa-setup-* skill applies.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup confluence
description: Set up a Kapa Confluence source so a Confluence site is ingested. Use when the user wants Kapa to answer from Confluence pages or spaces.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup custom qa
description: Set up a Kapa custom question and answer source so hand-written answers are ingested. Use when the user wants to write answers directly for questions their documentation does not cover.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup discord
description: Set up a Kapa Discord source so a Discord channel's threads are ingested. Use when the user wants Kapa to answer from conversations in their Discord server.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup discourse
description: Set up a Kapa Discourse source so a public forum is ingested. Use when the user wants Kapa to answer from their Discourse community forum.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup GitHub discussions
description: Set up a Kapa GitHub discussions source so repository discussions are ingested. Use when the user wants Kapa to answer from Q&A in GitHub Discussions.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup GitHub files
description: Set up a Kapa GitHub files source so documentation files in a repository are ingested. Use when the user wants Kapa to answer from Markdown or other files in a GitHub repo.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup GitHub issues
description: Set up a Kapa GitHub issues source so repository issues are ingested. Use when the user wants Kapa to answer from problems and solutions discussed in GitHub issues.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup GitHub pull requests
description: Set up a Kapa GitHub pull requests source so repository pull requests are ingested. Use when the user wants Kapa to answer from changes and review discussion in GitHub PRs.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup google drive
description: Set up a Kapa Google Drive source so documents in a Drive are ingested. Use when the user wants Kapa to answer from files in Google Drive or a shared drive.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup jira
description: Set up a Kapa Jira source so Jira issues are ingested. Use when the user wants Kapa to answer from their Jira issue history.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup jira service management
description: Set up a Kapa Jira Service Management source so service desk requests are ingested. Use when the user wants Kapa to answer from their JSM request history.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup Notion
description: Set up a Kapa Notion source so a Notion workspace is ingested. Use when the user wants Kapa to answer from their Notion pages or databases.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup openapi
description: Set up a Kapa OpenAPI source so an API specification is ingested. Use when the user wants Kapa to answer questions about their API endpoints.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup s3
description: Set up a Kapa S3 source so files in a bucket are ingested. Use when the user wants Kapa to answer from documents stored in S3 or an S3-compatible bucket.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup Slack
description: Set up a Kapa Slack source so a Slack channel's threads are ingested. Use when the user wants Kapa to answer from conversations in their Slack workspace.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup web crawl
description: Set up a Kapa web crawl source so a documentation site is ingested. Use when the user wants Kapa to answer from a website, documentation site or sitemap.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup youtube
description: Set up a Kapa YouTube source so a channel's video transcripts are ingested. Use when the user wants Kapa to answer from their YouTube videos.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup zendesk helpcenter
description: Set up a Kapa Zendesk Help Center source so help center articles are ingested. Use when the user wants Kapa to answer from their Zendesk knowledge base.
url: https://grok.com/marketplace/plugins/kapa/kapa
---
name: Kapa setup zendesk tickets
description: Set up a Kapa Zendesk tickets source so support tickets are ingested. Use when the user wants Kapa to answer from their Zendesk support history.
url: https://grok.com/marketplace/plugins/kapa/kapa
---

### Knock

name: Knock CLI
description: Guidelines for working with the Knock CLI to manage workflows, templates, and other notification resources in a Knock project.
url: https://grok.com/marketplace/plugins/knock/knock
---
name: Knock in app UI
description: Guidance for implementing Knock in-app UI in a web app, with a focus on setting up, rendering, and debugging Knock guides in React.
url: https://grok.com/marketplace/plugins/knock/knock
---
name: Knock lifecycle opportunities
description: Scan a product codebase for activation, engagement, and retention moments and recommend lifecycle messaging opportunities.
url: https://grok.com/marketplace/plugins/knock/knock
---
name: Knock migrate to knock
description: Investigate existing messaging infrastructure in a codebase and recommend how it maps to Knock.
url: https://grok.com/marketplace/plugins/knock/knock
---
name: Knock notification best practices
description: Comprehensive guidelines for designing, writing, and implementing effective notification systems across email, push, SMS, in-app, and chat channels.
url: https://grok.com/marketplace/plugins/knock/knock
---
name: Knock product messaging strategy
description: Design a cross-channel product messaging system that drives activation, engagement, and retention while controlling fatigue.
url: https://grok.com/marketplace/plugins/knock/knock
---
name: Knock setup
description: Connect Knock to your coding agent, discover and build notification workflows, and recommend how to trigger them from your application.
url: https://grok.com/marketplace/plugins/knock/knock
---

### Kong Konnect

name: Deck gateway
description: Manage Kong Gateway entities with decK.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Gateway plugin datakit
description: Use when designing or debugging Kong DataKit plugin flows, including node selection, DAG wiring, jq transforms, cache or vault usage, and phase-specific request or response orchestration.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Kong skill authoring
description: Create or refactor a skill in this repo.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Kongctl declarative
description: Use for `kongctl`-managed Konnect declarative repos: author YAML, model APIs from OpenAPI, and run plan/diff/apply/sync/delete/adopt workflows or CI/CD.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Kongctl query
description: Use when the user wants read-only `kongctl` queries against Konnect: prove auth or scope, discover the right `get` path, list or fetch resources, or shape JSON/YAML output.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect access scope
description: Troubleshoot Konnect operator access and visibility.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect AI gateway
description: Operate Konnect AI Gateway request flow, provider/model routing, AI Proxy behavior, prompt/response controls, and LLM analytics.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect API catalog
description: Diagnose and shape Konnect API Catalog APIs, versions, specs, implementations, and API packages before publication.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect API publish
description: Operate Konnect API publication from managed API through Catalog and Dev Portal.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect app auth
description: Use when Konnect Dev Portal APIs are published but blocked by application auth strategy, registration, approval, or app-credential flow issues; not for Portal sign-in/SSO or basic API publication.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect control plane bootstrap
description: Bootstrap new Konnect Gateway control planes.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect event gateway
description: Use when diagnosing Konnect Event Gateway request flow across listeners, hostname mapping, virtual/backend clusters, auth, and policy evaluation.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect gateway triage
description: Use when triaging Konnect Gateway control-plane and data-plane failures such as disconnected planes, missing rollout, or wrong environment slices; separate attachment, network, live-state drift, and…
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect monetization
description: Model and validate Konnect usage-based billing across meters, features, plans, rate cards, and invoices.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect observability triage
description: Diagnose missing, partial, delayed, or mis-scoped Konnect observability data across analytics, Explorer, and Debugger.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Konnect platform router
description: Route broad or ambiguous Konnect requests to the first owning specialist skill.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Portal branding
description: Replicate a brand or existing website's design on Kong Konnect Dev Portal pages. Use to match colors, fonts, imagery, and spacing through MDC components and page-level styling for visual parity.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Portal page design
description: Structure and compose Kong Konnect Dev Portal pages with MDC components like heroes, cards, columns, tabbed panels, callouts, and expandable sections.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Technical writing
description: Write task-oriented developer documentation and Dev Portal page copy in plain, active-voice prose with clear, scannable structure.
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Terraform kong gateway
description: Use when editing or reviewing Terraform that manages self-managed Kong Gateway Admin API entities with the official `kong/kong-gateway` provider; not for Konnect resources, decK-native Gateway…
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---
name: Terraform konnect
description: Use when a repo already manages Konnect in Terraform or the user explicitly wants HCL, Terraform import, or plan/apply for Konnect resources; not for `decK`/`kongctl` repos, generic Terraform-only…
url: https://grok.com/marketplace/plugins/kong/kong-konnect
---

### Kraken

name: Kraken alert patterns
description: Price alerts, threshold monitoring, and notification triggers for agents.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken autonomy levels
description: Progress from manual trading to full agent autonomy with controlled risk at each level.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken basis trading
description: Capture the spot-futures price spread with delta-neutral basis trades.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken dca strategy
description: Dollar cost averaging with scheduled buys and performance tracking.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken earn staking
description: Discover staking strategies, allocate funds, and track earn positions.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken error recovery
description: Handle order failures, network errors, and duplicate submissions safely.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken fee optimization
description: Minimize trading fees through maker orders, volume tiers, and fee-aware execution.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken funding carry
description: Earn funding rate payments by positioning on the paying side of perpetuals.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken funding ops
description: Manage deposits, withdrawals, and wallet transfers safely.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken futures risk
description: Futures-specific risk management: leverage, funding rates, margin, and liquidation awareness.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken futures trading
description: Place, manage, and monitor futures orders across the full lifecycle.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken grid trading
description: Grid trading strategy with layered buy and sell orders across a price range.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken lab experiment
description: Run the Autoresearch Lab lifecycle end-to-end: freeze a hypothesis with mechanical success criteria and a sealed session plan, drive recorded and replayed paper runs, score them honestly, and read…
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken liquidation guard
description: Prevent futures liquidation through margin monitoring and emergency procedures.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken market intel
description: Read market state with low-noise data pulls and streaming updates.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken MCP integration
description: Connect MCP clients to kraken-cli for native tool calling without subprocess wrappers.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken multi pair
description: Monitor multiple trading pairs simultaneously for screening and comparison.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken order types
description: Complete reference for all spot and futures order types and modifiers.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken paper strategy
description: Test strategy logic on paper trading before touching live funds.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken paper to live
description: Promote a validated paper strategy to live trading, gated on lab experiment evidence plus safety checks.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken playground
description: Paper-trading sandbox over workspace sessions: record live market data and agent decisions inside a session window, replay and score it later.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken portfolio intel
description: Portfolio analysis, P&L tracking, trade history, and export reports.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken rate limits
description: Understand Kraken API rate limits and adapt agent behavior when limits are hit.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken rebalancing
description: Portfolio rebalancing to maintain target allocations across assets.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken risk operations
description: Operational risk controls for live agent trading sessions.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken setup
description: Install kraken-cli, create API credentials, and go from paper trading to live in under five minutes.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken shared
description: Shared runtime contract for kraken-cli: auth, invocation, parsing, and safety.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken spot execution
description: Execute spot orders with validation, confirmation gates, and post-trade checks.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken stop take profit
description: Manage stop-loss and take-profit orders for risk-bounded positions.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken subaccount ops
description: Create and manage subaccounts with inter-account transfers.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken tax export
description: Export trade history, ledgers, and cost basis data for tax reporting.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken twap execution
description: Execute large orders as time-weighted slices to reduce market impact.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Kraken ws streaming
description: Real-time data streaming via WebSocket for spot and futures.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe basis trade entry
description: Enter a spot-futures basis trade when the premium exceeds a target threshold.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe daily pnl report
description: Generate a daily profit and loss summary from trades and balances.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe drawdown circuit breaker
description: Automatically stop trading when portfolio drawdown exceeds a threshold.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe earn yield compare
description: Compare earn strategy yields across assets and lock types to find the best rate.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe emergency flatten
description: Cancel all orders and close all positions in an emergency.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe fee tier progress
description: Track 30-day trading volume progress toward the next fee tier.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe funding rate scan
description: Scan perpetual contracts for attractive funding rate carry opportunities.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe futures hedge spot
description: Hedge a spot holding with a short futures position to lock in value.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe launch grid bot
description: Deploy a grid trading bot with paper validation and live safety controls.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe morning market brief
description: Generate a morning market summary with prices, volume, and portfolio state.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe multi pair breakout watch
description: Monitor multiple pairs for price breakouts from defined ranges.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe paper strategy backtest
description: Backtest a trading strategy using paper trading against live prices.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe playground dca
description: Example driver: drive a time-based dollar-cost-averaging hypothesis into a recorded session.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe playground dca triggered
description: Example driver: dip-triggered dollar-cost-averaging on a live WebSocket stream, recorded to a session.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe playground price alert
description: Example driver: drive a price-level-alert hypothesis into a recorded session.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe playground rebalance
description: Example driver: drive a portfolio-rebalance hypothesis into a recorded session.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe playground webhook
description: Example driver: turn incoming webhook signals into validated paper trades inside a recorded session.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe portfolio snapshot csv
description: Export a portfolio snapshot with balances and valuations to CSV.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe price level alerts
description: Set up price level alerts that notify when key levels are crossed.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe session post mortem
description: Narrate a recorded session's post-mortem: replay the window, explain the P&L decomposition in plain terms, and deliver a presentation-ready summary.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe start dca bot
description: Set up and run a dollar cost averaging bot from paper test to live.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe subaccount capital rotation
description: Rotate capital between subaccounts based on strategy performance.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe track orderbook depth
description: Monitor order book depth and bid-ask imbalance for liquidity signals.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe trailing stop runner
description: Ride a trend with a trailing stop that locks in profits on reversal.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe weekly rebalance
description: Run a weekly portfolio rebalance to maintain target asset allocations.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---
name: Recipe withdrawal to cold storage
description: Safely withdraw funds to a pre-approved cold storage address.
url: https://grok.com/marketplace/plugins/kraken/kraken-cli
---

### Krea

name: Krea generate
description: Use before any image, video, edit, or enhancement generation (beyond the simplest one-shot request) for model recommendations and prompting guides.
url: https://grok.com/marketplace/plugins/krea/krea
---
name: Krea marketing
description: Use for marketing and paid-social creative: packaging design and mockups, product photoshoots, marketplace cards, static/UGC/video ads, campaign key visuals, ad storyboards, product launches, and…
url: https://grok.com/marketplace/plugins/krea/krea
---
name: Krea motion
description: Use for product, brand, and marketing motion: animating a product still, render, logo, or mark; reveal films; web and PDP loops.
url: https://grok.com/marketplace/plugins/krea/krea
---

### Langfuse

name: Langfuse
description: Interact with Langfuse and access its documentation: tracing, monitoring, creating datasets, running experiments, and evaluating AI applications.
url: https://grok.com/marketplace/plugins/langfuse/langfuse
---
name: Migrate to langfuse
description: Migrate to Langfuse from another LLM observability/evals platform (LangSmith, Arize AX, Phoenix, Braintrust, Helicone, Promptfoo, ...).
url: https://grok.com/marketplace/plugins/langfuse/langfuse
---

### LaunchDarkly

name: Agent graphs
description: Create and manage agent graphs — directed graphs of configs connected by edges with handoff logic. Use when building multi-agent workflows where configs route to each other.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig agent graphs
description: DEPRECATED redirect — this skill was renamed to agent-graphs.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig AI metrics
description: DEPRECATED redirect — this skill was renamed to built-in-metrics.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig create
description: DEPRECATED redirect — this skill was renamed to configs-create. Do not use this skill; invoke configs-create instead. Kept only so old references to aiconfig-create still point users to the new name.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig custom metrics
description: DEPRECATED redirect — this skill was renamed to custom-metrics.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig migrate
description: DEPRECATED redirect — this skill was renamed to migrate. Do not use this skill; invoke migrate instead. Kept only so old references to aiconfig-migrate still point users to the new name.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig online evals
description: DEPRECATED redirect — this skill was renamed to online-evals.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig projects
description: DEPRECATED redirect — this skill was renamed to projects. Do not use this skill; invoke projects instead. Kept only so old references to aiconfig-projects still point users to the new name.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig snippets
description: DEPRECATED redirect — this skill was renamed to snippets. Do not use this skill; invoke snippets instead. Kept only so old references to aiconfig-snippets still point users to the new name.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig targeting
description: DEPRECATED redirect — this skill was renamed to configs-targeting.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig tools
description: DEPRECATED redirect — this skill was renamed to tools. Do not use this skill; invoke tools instead. Kept only so old references to aiconfig-tools still point users to the new name.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig update
description: DEPRECATED redirect — this skill was renamed to configs-update. Do not use this skill; invoke configs-update instead. Kept only so old references to aiconfig-update still point users to the new name.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Aiconfig variations
description: DEPRECATED redirect — this skill was renamed to configs-variations.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Built in metrics
description: Instrument an existing codebase with LaunchDarkly config tracking.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Configs create
description: Create and configure configs in LaunchDarkly. Helps you choose between agent vs completion mode, create the config, add variations with models and prompts, and verify the setup.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Configs targeting
description: Configure config targeting rules to control which variations serve to different users. Enable percentage rollouts, attribute-based rules, segment targeting, and guarded rollouts.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Configs update
description: Update, retire, and delete LaunchDarkly configs and their variations.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Configs variations
description: Experiment with configs by creating and managing variations. Helps you test different models, prompts, and parameters to find what works best through systematic experimentation.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Custom metrics
description: Create, track, retrieve, update, and delete custom business metrics for configs. Covers full lifecycle: define metrics with the LaunchDarkly MCP server, emit events via SDK, and query results.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Migrate
description: Migrate an application with hardcoded LLM prompts to a full LaunchDarkly AgentControl implementation in five stages: audit the code, wrap the call, move the tools, add tracking, attach evaluators.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Online evals
description: Attach judges to config variations for automatic LLM-as-a-judge evaluation. Create custom judges, configure sampling rates, and monitor quality scores.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Projects
description: Guide for setting up LaunchDarkly projects in your codebase. Helps you assess your stack, choose the right approach, and integrate project management that makes sense for your architecture.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Snippets
description: Create and manage prompt snippets — reusable text blocks referenced inside config variation prompts. Keeps common instructions, personas, and guardrails consistent across multiple configs.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Tools
description: Give your agents capabilities through tools (function calling). Helps you identify what your agent needs to do, create tool definitions, and attach them to config variations.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Flag and release change
description: Drive a pull request's change end to end: decide it's flag-worthy, create the guarding flag, wire the new code path behind it on the PR branch, and record an automated release so the change ships…
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Flag release
description: Record an automated rollout for an existing LaunchDarkly flag that guards a pull request's change, so the change releases safely when the PR merges.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly flag cleanup
description: Safely remove a feature flag from code while preserving production behavior.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly flag command
description: Resolve `/flag` style requests into the right LaunchDarkly flag lookup flow.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly flag create
description: Create and configure LaunchDarkly feature flags in a way that fits the existing codebase.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly flag discovery
description: Audit your LaunchDarkly feature flags to understand the landscape, find stale or launched flags, and assess removal readiness.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly flag drift
description: Detect and reconcile drift between a feature flag's in-code SDK fallback default and its LaunchDarkly default rule (fallthrough).
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly flag qualitative feedback setup
description: Integrate LaunchDarkly qualitative user feedback into a JavaScript/TypeScript codebase.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly flag targeting
description: Control LaunchDarkly feature flag targeting including toggling flags on/off, percentage rollouts, targeting rules, individual targets, and copying flag configurations between environments.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly guarded rollout
description: Configure guarded rollouts with progressive traffic increases, metric monitoring, and automatic rollback. Use when releasing features gradually with safety thresholds.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Should flag change
description: Decide whether a given code change should be placed behind a LaunchDarkly feature flag.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly metric choose
description: Choose the right metrics for a LaunchDarkly experiment, guarded rollout, or release policy.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly metric create
description: Create a LaunchDarkly metric that measures what matters for an experiment or rollout.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly metric instrument
description: Instrument a LaunchDarkly metric event in a codebase by adding a track() call.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Onboarding
description: Scripted onboarding for LaunchDarkly: quiet execution, fixed sequence, SDK install, first flag with a live reveal, MCP offered afterwards.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly automations archival settings
description: Read and change a LaunchDarkly project's Automations auto-archival settings via the hosted MCP.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly automations cleanup settings
description: Read and change a LaunchDarkly project's Automations auto-cleanup settings via the hosted MCP.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly release autopilot onboarding
description: Step-by-step onboarding wizard for LaunchDarkly Release Autopilot: pick capabilities (auto-flagging, auto-releasing, auto-cleanup, auto-archival), connect the GitHub App, map repositories to…
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---
name: Launchdarkly release autopilot settings
description: Configure LaunchDarkly Release Autopilot settings (GitHub App auto-flagging and auto-releasing) via the hosted MCP, or diagnose why a pull request was not classified / auto-flagged.
url: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
---

### Lightrun

name: Lightrun ask prod
description: Answer questions about live production system behavior — current variable values, execution durations, hit counts, and value distributions — by instrumenting running services with Lightrun MCP tools.
url: https://grok.com/marketplace/plugins/lightrun/lightrun-ai
---
name: Lightrun error remediation automation
description: Guide deterministic runtime investigations in environments using Lightrun MCP tools, with preflight gating, recovery/resume rules, evidence-first diagnosis, PR-first fix proposal delivery, and local…
url: https://grok.com/marketplace/plugins/lightrun/lightrun-ai
---
name: Lightrun live runtime debugging
description: Diagnose live bugs and incidents that require runtime evidence from a running service using Lightrun MCP.
url: https://grok.com/marketplace/plugins/lightrun/lightrun-ai
---
name: Lightrun runtime aware PR review
description: Use when reviewing a pull request with runtime or production evidence — for example to review a PR with runtime verification, gather production evidence, or simulate a patch on live samples.
url: https://grok.com/marketplace/plugins/lightrun/lightrun-ai
---
name: Lightrun slow execution diagnosis
description: Diagnose performance incidents in running services with Lightrun MCP: slow endpoints, latency or SLO regressions, timeouts, deadline-exceeded errors, hangs, and slowness that is intermittent,…
url: https://grok.com/marketplace/plugins/lightrun/lightrun-ai
---

### Link

name: Check link wallet
description: Reads the connected Link account, the cards and bank accounts saved in its wallet, its saved shipping addresses, and the status of existing spend requests.
url: https://grok.com/marketplace/plugins/stripe-link/link
---
name: Complete link purchase
description: Buys something on a merchant site with a Link wallet by asking the user to authorize a one-time virtual card, then retrieving the credential and entering it at checkout.
url: https://grok.com/marketplace/plugins/stripe-link/link
---

### Linq

name: Linq best practices
description: The canonical checklist for a healthy Linq integration — opt-out compliance, line selection and load balancing, onboarding, contact cards, blocked handles, health gating, engagement, and volume.
url: https://grok.com/marketplace/plugins/linqapp/linq
---
name: Linq build
description: Build an application on an existing Linq account — authenticate, send messages from code with @linqapp/sdk, receive webhooks with signature verification, and handle opt-outs and rate limits.
url: https://grok.com/marketplace/plugins/linqapp/linq
---
name: Linq quickstart
description: Set up a brand-new Linq account from scratch — install the CLI, sign up, provision a Linq Number, add a first contact, and send a first iMessage with effects, reactions, and live webhooks.
url: https://grok.com/marketplace/plugins/linqapp/linq
---
name: Linq reputation
description: Diagnose why a Linq line's reputation is AT_RISK, CRITICAL, or flagged, and find the code responsible.
url: https://grok.com/marketplace/plugins/linqapp/linq
---

### Liquid

name: Coinvest
description: Liquid Co-Invest is free AI trading you control: research markets, size positions, and trade crypto, stocks, commodities, and FX from your AI agent.
url: https://grok.com/marketplace/plugins/liquid/co-invest
---

### Listen Labs

name: Listen research
description: Run real user research from Grok Build via the Listen Labs MCP server: create, edit, launch, and analyze AI-moderated user-interview studies.
url: https://grok.com/marketplace/plugins/listen-labs/listen-labs
---

### Lovable

name: Enable lovable cloud database
description: Provision and inspect a Lovable Cloud Postgres database, and run SQL safely. Use when a project needs data, or when you need to read or fix rows directly.
url: https://grok.com/marketplace/plugins/lovable/lovable
---
name: Deploy lovable project
description: Publish a Lovable project and confirm the live deployment, then check basic traffic. Use when someone wants the app shipped or wants to see how a deployed app is doing.
url: https://grok.com/marketplace/plugins/lovable/lovable
---
name: Iterate with lovable agent
description: Make changes to an existing Lovable project by messaging its agent, then verify the result in the diff. Use for any edit, fix, or refinement on a project that already exists.
url: https://grok.com/marketplace/plugins/lovable/lovable
---
name: Scaffold lovable project
description: Start a new Lovable app from a plain-language brief and hand back the editor and preview links. Use when someone wants to spin up a fresh project.
url: https://grok.com/marketplace/plugins/lovable/lovable
---

### Lucid

name: Lucid
description: Use when working with Lucidchart, Lucidspark, or Lucidscale tasks: search/list documents, fetch or summarize content, create or edit diagrams, export, share, comment, or work with Lucid IDs/URLs…
url: https://grok.com/marketplace/plugins/lucid-software/lucid
---

### Lusha

name: Enrich contact
description: Look up a person and get their verified phone numbers, email, and company context.
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Lookalike prospect
description: Find companies or contacts similar to a set of references, then enrich results with verified phone numbers.
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Outreach research
description: Builds a reusable outreach positioning brief: what the user's company sells, to which personas, with what proof, and against which competitors.
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Outreach sequence
description: Drafts personalized B2B outreach (Email 1, optional Email 2 and 3, and LinkedIn copy) for contacts the user already has, from an outreach-research positioning brief plus Lusha buying signals.
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Prospect
description: Build a targeted list of contacts or companies from Lusha and return verified phone numbers alongside emails.
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Save or export
description: Save Lusha contacts or companies from this conversation to a Lusha Workspace table, or export them to the user's CRM (Salesforce, HubSpot and other supported CRMs).
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Score my list
description: Score and rank a list of companies or contacts the user already has (a CSV, a pasted list of domains or names, or a Lusha Workspace table) by fit to their ICP and by live buying signals, then split…
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Set up my icp
description: Set up the user's Ideal Customer Profile (an ICP Target Profile in Lusha) by asking the profile questions one at a time, drafting each answer from what is already known about their company and…
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Signal prospect
description: Find companies or contacts triggered by a buying signal, then surface verified phone numbers for the right decision makers.
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Website visitor followup
description: Turn the companies visiting the user's own website into a call list: rank recent visitors by engagement, keep the hot ones, check them against the user's ICP, find the decision makers and reveal…
url: https://grok.com/marketplace/plugins/lusha/lusha
---
name: Work my accounts
description: Tell the user which accounts to work next and why, from Lusha's recommendations ranked on their own ICP and live buying signals, then find and enrich the decision makers at the accounts they pick.
url: https://grok.com/marketplace/plugins/lusha/lusha
---

### Macaly Cloud

name: Build app on macaly
description: Build and host a real web app on Macaly when the user asks for a new standalone app or website (e.g.
url: https://grok.com/marketplace/plugins/macaly/macaly-code
---

### Magic Patterns

name: Inspiration
description: Explore several distinct UI design directions for a screen or component in Magic Patterns (magicpatterns.com).
url: https://grok.com/marketplace/plugins/magic-patterns/magic-patterns
---
name: Integrate magic patterns design
description: Adapt code generated by Magic Patterns (magicpatterns.com) into an existing codebase.
url: https://grok.com/marketplace/plugins/magic-patterns/magic-patterns
---
name: Prototype
description: Prototype an idea in Magic Patterns (magicpatterns.com) starting from your local UI.
url: https://grok.com/marketplace/plugins/magic-patterns/magic-patterns
---
name: Recreate as raw html
description: Recreate a component, screen, or pasted code from any codebase as a single self-contained raw HTML file (Tailwind Play CDN + web fonts) that faithfully reproduces its styling, colors, spacing, and…
url: https://grok.com/marketplace/plugins/magic-patterns/magic-patterns
---
name: Recreate as react
description: Recreate a component, screen, or pasted code from any codebase as a self-contained React + TypeScript + Tailwind prototype (App.tsx / index.tsx / index.css, named exports, one component per file)…
url: https://grok.com/marketplace/plugins/magic-patterns/magic-patterns
---
name: Upload to magic patterns
description: Upload UI you are building locally into Magic Patterns (magicpatterns.com) and return the editor link.
url: https://grok.com/marketplace/plugins/magic-patterns/magic-patterns
---

### MagicPath

name: Magicpath
description: Guidelines for working with MagicPath (the AI design canvas) through its MCP server.
url: https://grok.com/marketplace/plugins/magicpath/magicpath
---

### Mailgun

name: Address validation
description: Validate individual email addresses and sampled recipient lists with Mailgun Validate before signup, import, campaign, or cleanup workflows.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Bounce rate explanation
description: Explain Mailgun bounce rate changes using metrics, logs, bounce classification, suppression data, provider breakdowns, and list quality signals.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Bounce suppression analysis
description: Analyze Mailgun bounces, complaints, unsubscribes, allowlists, and suppression effects for a domain.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Campaign preflight
description: Review Mailgun sender readiness, recipients, suppressions, templates, previews, and safety checks before a bulk or important send.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Cross domain reporting
description: Compare Mailgun delivery, engagement, failures, and domain health across multiple sending domains.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Deliverability triage
description: Diagnose Mailgun delivery failures and reputation signals using logs, metrics, suppressions, domains, and bounce classification.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Domain onboarding dns verification
description: Guide Mailgun domain onboarding and DNS verification for SPF, DKIM, MX, tracking, and regional configuration.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Engagement analysis
description: Analyze Mailgun opens, clicks, providers, devices, countries, tags, and campaign engagement patterns.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Inbound routing troubleshooting
description: Diagnose Mailgun inbound route, webhook, mailing list, and DNS issues without confusing inbound receipt problems with outbound delivery problems.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: MCP troubleshooting
description: Help developers debug Mailgun plugin startup, environment variables, MCP tag filtering, local server overrides, and missing tool exposure.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Missing email investigation
description: Investigate why a specific Mailgun message did not arrive by checking logs, recipient status, suppressions, timeline evidence, and delivery context.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Platform operator
description: Guide SaaS and platform teams that use Mailgun subaccounts, IP pools, sending limits, webhooks, and analytics to provide email for their own tenants.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Post send analysis
description: Analyze what happened after a Mailgun send using logs, metrics, suppressions, bounce classification, engagement, and template or domain context.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Sending health check
description: Check Mailgun sending health for a domain or account using metrics, logs, bounce classification, suppressions, DNS state, tracking, and existing inbox placement results.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---
name: Sending template qa
description: Draft, review, and preflight Mailgun messages and templates before sending or publishing.
url: https://grok.com/marketplace/plugins/sinch/mailgun-cursor
---

### Mainframe

name: Share video
description: Share a short video that explains what you did.
url: https://grok.com/marketplace/plugins/mainframe/mainframe
---

### Make

name: Make scenario building
description: Use when creating a new Make scenario or editing an existing one — finding modules, connections and account-dependent values, wiring the flow, saving through scenario_create or scenario_patch.
url: https://grok.com/marketplace/plugins/make/make
---
name: Make scenario explore
description: Use when orienting in a Make account — listing organizations, teams and scenarios, explaining what an existing scenario does, checking connection health, auditing several scenarios.
url: https://grok.com/marketplace/plugins/make/make
---
name: Make scenario operations
description: Use when running a scenario, switching it on or off, reviewing or debugging executions, or investigating a webhook that receives nothing. Not for creating, editing or explaining a scenario.
url: https://grok.com/marketplace/plugins/make/make
---
name: Make scenario reference
description: Load when a Make scenario tool answers 403, refuses a write for a reason you cannot explain, or no tool seems to cover the request — the shared conventions of environment_get, scenario_*, app_find,…
url: https://grok.com/marketplace/plugins/make/make
---

### Manufact

name: Manufact getting started
description: Get started with Manufact Cloud to build, deploy, test, and monitor MCP servers and plugins.
url: https://grok.com/marketplace/plugins/manufact/manufact
---
name: MCP apps builder
description: **MANDATORY for ALL MCP server work** - mcp-use framework best practices and patterns.
url: https://grok.com/marketplace/plugins/manufact/manufact
---
name: MCP plugin analytics
description: Analyze MCP server and plugin usage, errors, latency, and client traffic on Manufact Cloud.
url: https://grok.com/marketplace/plugins/manufact/manufact
---
name: MCP plugin deploy
description: Deploy MCP servers and plugins on Manufact Cloud; configure builds, domains, and environments.
url: https://grok.com/marketplace/plugins/manufact/manufact
---
name: MCP plugin publishing
description: Check publishing readiness for MCP servers and plugins; prepare supported directory submissions.
url: https://grok.com/marketplace/plugins/manufact/manufact
---
name: MCP plugin testing
description: Test MCP servers and plugins across supported clients; create evals and investigate failures.
url: https://grok.com/marketplace/plugins/manufact/manufact
---

### Mastercard Developers

name: Mastercard best practices
description: Integration guidance for Mastercard APIs.
url: https://grok.com/marketplace/plugins/mastercard/mastercard-developers
---

### Mem0

name: Context loader
description: Searches and injects relevant memories into context before starting work on a task.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Dream
description: Consolidates stored memories by merging duplicates, resolving contradictions, and pruning stale entries.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Export
description: Exports all project memories to a portable Markdown file for backup or migration.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Forget
description: Deletes memories by search query or memory ID with confirmation before removal.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Health
description: Diagnoses mem0 connectivity, API key validity, and memory read/write functionality.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Import
description: Imports memories from an exported Markdown file or MEMORY.md into the current project.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: List projects
description: Lists all projects with stored memories for the current user, showing memory counts and last activity dates.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Mem0
description: Mem0 SDK reference covering Python and TypeScript APIs, memory client methods, configuration, and framework integrations.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Memory reviewer
description: Reviews stored memory quality by detecting duplicates, contradictions, and stale entries with actionable recommendations.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Onboard
description: Sets up mem0 for a new project including API key configuration, MCP authentication, project file import, and coding categories.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Peek
description: Searches memories and displays compact one-liner results, or looks up a specific memory by ID.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Pin
description: Pins or unpins a memory to protect it from pruning during dream consolidation.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Remember
description: Stores a memory verbatim from user input with appropriate type classification and metadata.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Stats
description: Displays memory usage statistics for the current session and project including counts by category, age distribution, and API latency.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Switch project
description: Overrides the auto-detected project scope to read and write memories under a different project ID, or enables global search to access all memories across all users and projects.
url: https://grok.com/marketplace/plugins/mem0/mem0
---
name: Tour
description: Browses all stored memories grouped by category with full content display.
url: https://grok.com/marketplace/plugins/mem0/mem0
---

### Menta

name: Buy
description: Do something at an online store or service for the user with Menta (buy, order, book, reserve, return, cancel a subscription, reorder, sign in to their account there), or check on, answer or cancel…
url: https://grok.com/marketplace/plugins/crossmint/menta
---
name: Setup
description: Set up Menta right after it's installed, or when the user asks what it does or how to get started.
url: https://grok.com/marketplace/plugins/crossmint/menta
---

### Mercury

name: Mercury MCP
description: Use whenever the user asks about their Mercury bank accounts, balances, transactions, spend, cards, statements, recipients, or cashflow.
url: https://grok.com/marketplace/plugins/mercury/mercury
---
name: Mercury analyze spend
description: Analyze spending patterns across Mercury accounts with categorized breakdowns, counterparty grouping, and month-over-month comparisons.
url: https://grok.com/marketplace/plugins/mercury/mercury
---
name: Mercury detect anomaly
description: Detect anomalous Mercury transactions by building 90-day per-counterparty and per-category baselines and flagging pattern breaks in a recent window.
url: https://grok.com/marketplace/plugins/mercury/mercury
---
name: Mercury cash reconciliation
description: Produce the Mercury side of a cash General Ledger reconciliation for a given account and period, formatted to drop into a Mercury Reconciliation Workbook.
url: https://grok.com/marketplace/plugins/mercury/mercury
---

### Meta Reality Labs

name: Hz android 2d porting
description: Guides porting existing Android 2D apps to Meta Quest and Horizon OS — input adaptation, panel layout, and design requirements. Use when adapting a mobile Android app for Quest.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz API upgrade
description: Upgrades Meta Quest apps to newer Horizon OS SDK versions — migration guides, deprecated API replacements, changelog. Use when updating SDK versions or fixing deprecated API warnings.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz immersive designer
description: Guides design of comfortable, intuitive VR/MR experiences for Meta Quest and Horizon OS — comfort guidelines, interaction patterns, spatial layout, accessibility.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz iwsdk webxr
description: Builds WebXR experiences for Meta Quest and Horizon OS using the Immersive Web SDK (IWSDK) — ECS architecture, Three.js integration, spatial UI.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz new project creation
description: Scaffolds new Meta Quest and Horizon OS projects with recommended settings for Unity, Unreal, Android/Spatial SDK, or WebXR. Use when creating a new Quest app from scratch.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz perfetto debug
description: Analyzes Meta Quest and Horizon OS VR performance using Perfetto traces — frame timing, CPU/GPU bottlenecks, render pass analysis.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz platform SDK
description: Guides integration of the Horizon Platform SDK for Meta Quest and Horizon OS Android/Kotlin apps — achievements, IAP, users, leaderboards, presence, notifications, abuse reporting, entitlements,…
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz psdk integration
description: For 3P / EXTERNAL developers: guides interactive Horizon Platform SDK (PSDK) integration for Meta Quest and Horizon OS Android/Kotlin apps — analyzes the codebase, recommends public platform…
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz quest verify first
description: MANDATORY pre-flight check before answering any question or writing any code related to Meta Quest VR headsets (Quest 2, Quest 3, Quest 3S, Quest Pro) or apps that target them.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz simpleperf debug
description: Profiles Meta Quest and Horizon OS application CPU performance using simpleperf — workload classification, CPU hotspot recording, kernel overhead measurement.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz spatial SDK
description: Builds spatial Android apps for Meta Quest and Horizon OS with Meta Spatial SDK — ECS architecture, 2D panels, 3D objects, hybrid experiences. Use when creating Kotlin-based spatial applications.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz store pwa
description: Guides shipping a web app to the Meta Quest and Horizon OS Store as a PWA/TWA — both 2D windowed panels and immersive WebXR/VR.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz store submit
description: Guides end-to-end Meta Quest and Horizon OS app submission to the Meta Horizon Store — build validation, store-readiness checks, asset preparation, upload, and submission tracking.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity code review
description: Reviews Unity code targeting Meta Quest and Horizon OS for performance issues, rendering best practices, and common VR pitfalls.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity face tracking
description: Drive ARKit-blendshape-rigged head/face models in Unity with the wearer's facial expressions on Meta Quest via Meta Movement SDK (face tracking + A2E).
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity fbx import
description: Ensures complete FBX URLs or absolute paths are used when importing external 3D models into Unity projects targeting Meta Quest and Horizon OS.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity meta core SDK
description: Meta XR Core SDK (com.meta.xr.sdk.core) for Unity XR development.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity meta mixed reality utility kit
description: Meta XR Mixed Reality Utility Kit (MRUK) (com.meta.xr.mrutilitykit) for Unity XR development.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity meta movement SDK retargeting
description: Set up and tweak Meta Movement SDK (MSDK) retargeting for a character model.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity meta quest UI
description: Configures Unity UI for Meta Quest and Horizon OS VR development — world-space canvases, TextMesh Pro setup, comfortable sizing, viewing distances, and interaction readiness.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity passthrough camera access
description: Meta Quest Passthrough Camera Access (PCA) for Unity — access the forward-facing RGB cameras on Quest 3 / Quest 3S to feed Computer Vision and Machine Learning pipelines.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity placement
description: Ensures accurate object placement in Unity projects targeting Meta Quest and Horizon OS by using Renderer and Collider bounds when objects are added, moved, or positioned relative to other objects.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity platform SDK
description: Guides integration of the Horizon Platform SDK for Meta Quest and Horizon OS Unity/C# apps — achievements, IAP, users, leaderboards, challenges, presence, notifications, abuse reporting,…
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity project analyzer
description: Analyzes, documents, and maintains a living `.agent-docs/` knowledge base for Unity projects targeting Meta Quest and Horizon OS.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz unity tmp resources
description: Imports and configures TextMesh Pro Essential Resources for Unity projects targeting Meta Quest and Horizon OS.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz vr debug
description: Debugs Meta Quest and Horizon OS VR/MR applications using the metavr CLI — view logs, capture screenshots, diagnose common issues.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Hz xr simulator setup
description: Sets up the Meta XR Simulator for testing Meta Quest and Horizon OS apps without a physical device. Use when configuring device-free testing for Unity or Unreal projects.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Metavr CLI
description: Provides the complete metavr (Meta VR CLI) reference for Meta Quest and Horizon OS development — installation, device setup, command discovery, MCP server mode, documentation search, app deployment,…
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---
name: Portal
description: Build and sideload Android apps for Meta Portal devices (Portal, Portal+, Portal Mini, Portal Go, Portal TV) using metavr.
url: https://grok.com/marketplace/plugins/meta-reality-labs/meta-vr
---

### MetaMask Agent Wallet

name: Metamask agent wallet
description: Use when the user asks anything about blockchain wallets, transactions, signing, token transfers, supported chains, wallet balances, perpetual futures trading, prediction markets, token swaps,…
url: https://grok.com/marketplace/plugins/metamask/metamask-agent-wallet
---

### Meticulous

name: Meticulous CLI
description: Overview of the Meticulous CLI tool and its global options. Use when asking about the meticulous CLI in general, available commands, or global flags that apply to all commands.
url: https://grok.com/marketplace/plugins/meticulous/meticulous
---
name: Meticulous CLI update
description: Check whether the Meticulous CLI (@alwaysmeticulous/cli) is installed and up to date, and install/update it if not.
url: https://grok.com/marketplace/plugins/meticulous/meticulous
---
name: Meticulous iterative dev
description: Iterative frontend development loop using Meticulous for per-step visual validation.
url: https://grok.com/marketplace/plugins/meticulous/meticulous
---
name: Meticulous review
description: Analyze a completed Meticulous test run — fetch the diff summary, inspect representative screenshots, DOM diffs, and timelines.
url: https://grok.com/marketplace/plugins/meticulous/meticulous
---
name: Meticulous simulate and diff
description: Run a Meticulous session simulation against a live URL and analyze the visual output — either by inspecting screenshots directly (quick-check mode) or by comparing pixel and HTML diffs against a base…
url: https://grok.com/marketplace/plugins/meticulous/meticulous
---
name: Meticulous test
description: Run a Meticulous test run after implementing a frontend change, then hand off to the `meticulous-review` skill to classify each visual change as intended or unintended.
url: https://grok.com/marketplace/plugins/meticulous/meticulous
---
name: Meticulous use session data
description: Download and use structured Meticulous session data (user flows + network mocks) for testing code changes locally.
url: https://grok.com/marketplace/plugins/meticulous/meticulous
---

### Microsoft Dataverse

name: Dv admin
description: Environment-level Dataverse administration — bulk delete, retention/archival, organization settings, OrgDB settings, recycle bin, audit, and the 37 allowlisted PPAC toggles.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---
name: Dv connect
description: One-step setup for a Dataverse environment — installs tools, authenticates, registers the MCP server, and writes `.env`.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---
name: Dv data
description: Record-level CRUD and bulk operations via the Python SDK — create, update, delete, upsert, CSV import, multi-table foreign-key loads, AI-generated sample data.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---
name: Dv metadata
description: Dataverse schema authoring via the Python SDK and Web API — tables, columns, relationships, forms, and views.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---
name: Dv overview
description: Tool routing and cross-cutting rules for Dataverse work — which skill applies to which task, environment-confirmation, and pull-to-repo.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---
name: Dv query
description: Bulk reads, multi-page iteration, and analytics over Dataverse data via the Python SDK and Web API.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---
name: Dv security
description: Security-role assignment, user access, application users, business units, and admin self-elevation in Dataverse environments.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---
name: Dv solution
description: Dataverse solution lifecycle — create, export, import, promote across environments, and validate deployments.
url: https://grok.com/marketplace/plugins/microsoft-dataverse/dataverse
---

### Migma

name: Migma
description: Design branded emails, send campaigns to an audience, and read campaign stats with Migma. Prefer hosted MCP OAuth at https://migma.ai/mcp.
url: https://grok.com/marketplace/plugins/migma/migma
---
name: Migma public API
description: Use when integrating Migma from app code through the REST API, TypeScript SDK, CLI, or MCP server.
url: https://grok.com/marketplace/plugins/migma/migma
---
name: Setup
description: Install and wire Migma into an existing app.
url: https://grok.com/marketplace/plugins/migma/migma
---

### Mintlify

name: Mintlify
description: Comprehensive reference for building Mintlify documentation sites.
url: https://grok.com/marketplace/plugins/mintlify/mintlify-cursor-plugin
---

### Miro

name: Miro MCP
description: This skill teaches how to use Miro MCP tools effectively for creating diagrams, documents, tables, and extracting context from Miro boards.
url: https://grok.com/marketplace/plugins/miro/miro
---

### Modern Web Guidance

name: Chrome extensions
description: Build and publish Chrome Extensions using Manifest V3 best practices.
url: https://grok.com/marketplace/plugins/google-chrome/modern-web-guidance
---
name: Modern web guidance
description: Search tool for modern web development best practices.
url: https://grok.com/marketplace/plugins/google-chrome/modern-web-guidance
---

### Monday.com

name: Board diagnosis
description: Structural audit of a monday CRM board — missing-data patterns, stalled groups, abandoned columns, automation gaps, and data-quality scores — published as a prioritized diagnosis doc for CSM / admin…
url: https://grok.com/marketplace/plugins/monday/monday-crm
---
name: Bulk data hygiene
description: Diagnoses a CRM board for missing/stale data, surfaces gaps to the user, and runs an enrichment + normalization loop to fix them in bulk.
url: https://grok.com/marketplace/plugins/monday/monday-crm
---
name: Forecast dashboard
description: Build a Salesforce-style forecast dashboard natively inside monday — closed-won, committed, best-case, and pipeline buckets by close month, rendered as a real monday dashboard with widgets.
url: https://grok.com/marketplace/plugins/monday/monday-crm
---
name: Meeting to opportunity
description: Connects monday NoteTaker meeting transcripts to CRM deals.
url: https://grok.com/marketplace/plugins/monday/monday-crm
---
name: Morning briefing
description: Daily prioritized CRM pipeline briefing.
url: https://grok.com/marketplace/plugins/monday/monday-crm
---
name: Setup
description: First-run setup for the monday CRM plugin.
url: https://grok.com/marketplace/plugins/monday/monday-crm
---
name: Workspace builder
description: Build a CRM workspace from scratch for users with NO existing CRM boards.
url: https://grok.com/marketplace/plugins/monday/monday-crm
---

### MongoDB

name: Mongodb atlas stream processing
description: Manages MongoDB Atlas Stream Processing (ASP) workflows.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---
name: Mongodb connection
description: Optimize MongoDB client connection configuration (pools, timeouts, patterns) for any supported driver language.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---
name: Mongodb MCP setup
description: Guide users through configuring key MongoDB MCP server options.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---
name: Mongodb natural language querying
description: Generate read-only MongoDB queries (find) or aggregation pipelines using natural language, with collection schema context and sample documents.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---
name: Mongodb qe size estimation
description: Estimates the storage and memory impact of encrypting fields in collections with Queryable Encryption (QE) enabled.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---
name: Mongodb query optimizer
description: Help with MongoDB query optimization and indexing.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---
name: Mongodb schema design
description: MongoDB schema design patterns and anti-patterns.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---
name: Mongodb search and AI
description: Guides MongoDB users through implementing and optimizing Atlas Search (full-text), Vector Search (semantic), and Hybrid Search solutions.
url: https://grok.com/marketplace/plugins/mongodb/mongodb
---

### MongoDB Atlas

name: Mongodb atlas stream processing
description: Manages MongoDB Atlas Stream Processing (ASP) workflows.
url: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
---
name: Mongodb connection
description: Optimize MongoDB client connection configuration (pools, timeouts, patterns) for any supported driver language.
url: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
---
name: Mongodb natural language querying
description: Generate read-only MongoDB queries (find) or aggregation pipelines using natural language, with collection schema context and sample documents.
url: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
---
name: Mongodb qe size estimation
description: Estimates the storage and memory impact of encrypting fields in collections with Queryable Encryption (QE) enabled.
url: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
---
name: Mongodb query optimizer
description: Help with MongoDB query optimization and indexing.
url: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
---
name: Mongodb schema design
description: MongoDB schema design patterns and anti-patterns.
url: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
---
name: Mongodb search and AI
description: Guides MongoDB users through implementing and optimizing Atlas Search (full-text), Vector Search (semantic), and Hybrid Search solutions.
url: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
---

### Monid

name: Monid
description: Discover better ways to complete tasks.
url: https://grok.com/marketplace/plugins/monid/monid
---

### Monk.io

name: Monk
description: Deploy and operate applications with Monk through the local monk-agent MCP companion.
url: https://grok.com/marketplace/plugins/monk-io/monk
---

### Motion

name: Motion
description: Animation skill for Motion (prev Framer Motion) and CSS animation.
url: https://grok.com/marketplace/plugins/motion/motion
---

### Mural

name: Get mural id
description: Instructions for how to retrieve the `mural_id` (e.g. `mural2498.1777661473160`) necessary for using canvas-related Mural MCP tools. Read before using any Mural-related MCP tools.
url: https://grok.com/marketplace/plugins/mural/mural
---
name: Mural design
description: Apply Mural's template design principles when creating, laying out, or arranging any content on a Mural board through the Mural MCP — activities, templates, matrices, retros, workshops, diagrams,…
url: https://grok.com/marketplace/plugins/mural/mural
---
name: Templates
description: Add a Mural template onto the current mural and optionally fill it in with content.
url: https://grok.com/marketplace/plugins/mural/mural
---
name: Troubleshooting
description: Recovery guide for Mural MCP canvas tool errors: unknown or renamed tool names, Canvas Host synchronization and capacity errors, auth and access failures, view-only and archived refusals, no mural…
url: https://grok.com/marketplace/plugins/mural/mural
---

### Mux

name: Mux
description: Mux MCP bootstrap.
url: https://grok.com/marketplace/plugins/mux/mux
---
name: Mux analyze any video
description: Analyze a video from any source with Mux Robots by ingesting into Mux first when needed.
url: https://grok.com/marketplace/plugins/mux/mux
---
name: Mux data
description: Mux Data analytics.
url: https://grok.com/marketplace/plugins/mux/mux
---
name: Mux docs
description: Use for any question about Mux APIs, SDKs, the mux CLI, webhooks, assets, uploads, playback, live streaming, Mux Data, or Mux Robots.
url: https://grok.com/marketplace/plugins/mux/mux
---
name: Mux live
description: Mux Live Streams.
url: https://grok.com/marketplace/plugins/mux/mux
---
name: Mux robots
description: Mux Robots AI workflows on an existing Mux Video asset.
url: https://grok.com/marketplace/plugins/mux/mux
---
name: Mux robots directives
description: Compose Mux Robots Directives into multi-workflow analysis pipelines.
url: https://grok.com/marketplace/plugins/mux/mux
---
name: Mux video
description: Mux Video.
url: https://grok.com/marketplace/plugins/mux/mux
---

### Neon Postgres

name: Neon
description: Overview of Neon, a complete set of cloud backend primitives around Lakebase Postgres: Auth, Object Storage, Functions, the AI Gateway, and Realtime.
url: https://grok.com/marketplace/plugins/neon/neon-postgres
---
name: Neon AI gateway
description: One API and one credential for frontier and open-source LLMs and embedding models, built into your Neon branch and powered by Databricks.
url: https://grok.com/marketplace/plugins/neon/neon-postgres
---
name: Neon auth
description: Add authentication to a new app.
url: https://grok.com/marketplace/plugins/neon/neon-postgres
---
name: Neon functions
description: Long-running, serverless Node.js HTTP functions deployed onto your Neon branch, with DATABASE_URL injected automatically and compute that runs next to your data.
url: https://grok.com/marketplace/plugins/neon/neon-postgres
---
name: Neon object storage
description: S3-compatible object storage that branches with your database, so each branch gets its own copy of the files and the rows that point at them.
url: https://grok.com/marketplace/plugins/neon/neon-postgres
---
name: Neon postgres
description: Guides and best practices for working with Lakebase Postgres on Neon: connections, pooled vs direct, schema migrations, branching (including schema-only, reset-from-parent, and branch-per-PR…
url: https://grok.com/marketplace/plugins/neon/neon-postgres
---
name: Neon realtime
description: Neon Realtime makes any SQL query live.
url: https://grok.com/marketplace/plugins/neon/neon-postgres
---

### Netlify

name: Netlify AI gateway
description: Reference for Netlify AI Gateway — the managed proxy that routes calls to OpenAI, Anthropic, and Google Gemini SDKs without provider API keys.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify blobs
description: Guide for using Netlify Blobs for file and asset storage — images, documents, uploads, exports, cached binary artifacts.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify caching
description: Guide for controlling caching on Netlify's CDN.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify CLI and deploy
description: Guide for using the Netlify CLI and deploying sites.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify config
description: Reference for netlify.toml configuration.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify database
description: Guide for using Netlify Database — the GA managed Postgres product built into Netlify.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify deploy
description: Deploy web projects to Netlify using the Netlify CLI (`npx netlify`). Use when the user asks to deploy, host, publish, or link a site/repo on Netlify, including preview and production deploys.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify edge functions
description: Guide for writing Netlify Edge Functions.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify forms
description: Guide for using Netlify Forms for HTML form handling.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify frameworks
description: Guide for deploying web frameworks on Netlify.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify functions
description: Guide for writing Netlify serverless functions.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify identity
description: Use when the task involves authentication, user signups, logins, password recovery, OAuth providers, role-based access control, or protecting routes and functions.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---
name: Netlify image cdn
description: Guide for using Netlify Image CDN for image optimization and transformation.
url: https://grok.com/marketplace/plugins/netlify/netlify-skills
---

### ngrok

name: Expose localhost
description: Expose a local service to the public internet using ngrok.
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Ngrok engine
description: Reference for ngrok's traffic model - what an endpoint is and what happens to traffic at the edge.
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Ngrok setup
description: Get authenticated and ready to use ngrok on whatever surface the task needs - agent CLI, an SDK, or infrastructure-as-code.
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Ngrok surfaces
description: How to apply an ngrok endpoint and Traffic Policy on whichever surface the user is actually working in - the agent CLI and ngrok.yml, the ngrok SDKs (Go, JavaScript, Python, Rust), the REST API at…
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Provision sandbox access
description: Give every sandbox, container, device, or tenant its own isolated ngrok endpoint, provisioned programmatically at runtime from a controlplane.
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Receive webhooks
description: Receive and verify inbound webhooks from providers like Stripe, GitHub, Twilio, Slack, or Shopify and deliver them to a local or private service without exposing that service to the public internet.
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Secure endpoint
description: Put authentication, rate limiting, IP restrictions, header rules, or a custom response in front of an ngrok endpoint using a Traffic Policy, without changing application code.
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Test MCP server
description: Expose an in-development MCP (Model Context Protocol) server for remote testing against AI model providers like Claude and OpenAI, with per-provider authentication and traffic inspection.
url: https://grok.com/marketplace/plugins/ngrok/skills
---
name: Troubleshoot ngrok
description: Diagnose and fix common ngrok errors and connection problems - offline endpoints (ERR_NGROK_3200), agent authentication and connection failures, upstream/tunnel connection refused, and Traffic Policy…
url: https://grok.com/marketplace/plugins/ngrok/skills
---

### Nitrosend: AI Email Marketing

name: Abandoned cart emails
description: Build abandoned cart, abandoned checkout and browse abandonment reminder emails for an online store, plus post-purchase and win-back emails, using Shopify store activity or events an online store…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Agency client email
description: Run email marketing for agency clients: switch between the client accounts and brands this connection can reach, create a new brand with its own Brand Kit, build each brand's flows and newsletters,…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Build flow
description: Build email automation flows with triggers, steps, waits, splits and webhooks: marketing automation and email automation for welcome series, onboarding emails, abandoned cart and browse abandonment,…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Compose email
description: Create or edit email templates with Nitrosend's section-based email designer: responsive, on-brand email design from the Brand Kit, email copywriting, subject lines and preview text, with preview and…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Contacts and segments
description: Manage contacts, email lists, segments, tags and subscribers: import contacts by CSV, sync HubSpot or Attio, search a contact's history, build segments from data and engagement, and verify email…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Email brand kit
description: Build an email brand kit from a website: logo, brand colours, fonts and tone of voice, so newsletters, campaigns and automated emails match the brand.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Email deliverability check
description: Check and fix email deliverability: sending domain setup, SPF, DKIM and DMARC records, sending readiness, bounces and spam complaints, so emails reach the inbox instead of spam in Gmail and Outlook.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Email integrations
description: Connect the tools that trigger emails and update contacts: Shopify, HubSpot, Attio, Mailchimp and ActiveCampaign connect natively in the Nitrosend app, and any other app or backend, including Zapier…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Email marketing bible
description: Apply durable email-marketing principles without treating static benchmarks, laws, vendor features, or prices as current facts.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Email platform migration
description: Switch email platforms: connect ActiveCampaign, or import contacts, lists, tags and custom fields exported as CSV from MailerLite, Brevo (Sendinblue), Kit (ConvertKit), beehiiv, Substack, Constant…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Import contacts
description: Import contacts into Nitrosend from inline records or CSV, including lists exported from Klaviyo, MailerLite, Brevo, Kit (ConvertKit), beehiiv or Substack.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Klaviyo migration
description: Migrate from Klaviyo to Nitrosend: import profiles and lists exported from Klaviyo as CSV, keep unsubscribes and suppressions, then rebuild flows such as welcome series, abandoned cart and…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Mailchimp migration
description: Migrate from Mailchimp to Nitrosend: connect Mailchimp to bring audiences, members and merge fields with subscribed, unsubscribed and cleaned status preserved, then rebuild the campaigns and customer…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Nitrosend analytics
description: Inspect Nitrosend email marketing analytics for the account, a campaign, a newsletter, a flow or a message: opens, clicks, bounces, unsubscribes, trends and benchmarks, turned into bounded…
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Nitrosend setup
description: Guided Nitrosend email marketing setup.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Send campaign
description: End-to-end email campaign and newsletter workflow: create, design, target a list or segment, preview, test, approve, and send or schedule an email campaign.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Send transactional
description: Send transactional emails for app-triggered communications: receipts, password resets, magic links, OTPs, order confirmations, shipping notifications and system alerts, by REST API, SDK or Events API.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Shared email inbox
description: Read and reply to email from a shared inbox: inbox conversations, replies, reply-all, Cc, Bcc and attachments, and flows that sort replies with AI and send the next email.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Shopify email marketing
description: Run Shopify email marketing: connect a Shopify store, import customers with their marketing consent, and use orders, refunds and store activity in segments, newsletters and automated emails.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Signup form builder
description: Create a website signup form for a mailing list and get the embed snippet for Webflow, Squarespace, WordPress, Wix, Shopify or any website.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---
name: Welcome email series
description: Build a welcome email or welcome series for new subscribers or customers: a first welcome email, then follow-up emails over the first days, triggered by a signup form or a new list member.
url: https://grok.com/marketplace/plugins/nitrosend/nitrosend
---

### NoPressure

name: Nopressure
description: NoPressure is communication-skills practice for the workplace — it turns a hard conversation into a live voice roleplay the user can rehearse before the real one, whether that is delivering critical…
url: https://grok.com/marketplace/plugins/jet-brains/nopressure
---

### NVIDIA DOCA

name: Doca aes gcm
description: Use this skill when the user is doing hands-on DOCA AES-GCM work on a BlueField DPU or ConnectX NIC — configuring `doca_aes_gcm_task_encrypt` / `_task_decrypt`, querying `doca_aes_gcm_cap_*` for…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca argp
description: Use this skill for hands-on DOCA Arg Parser CLI work on a shipped sample or new DOCA-using app — adding / removing / renaming flags; wiring `doca_argp_init` → register params → `doca_argp_start` →…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca argus
description: Use this skill when the user is deploying or operating the DOCA Argus Service — the packaged BlueField-side runtime-security container that watches the BlueField and attached host for suspicious…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca bare metal deployment
description: Running a DOCA-linked binary directly on the hardware, with no container or kubelet: on host x86 with a BlueField NIC over PCIe, or bare-metal on BlueField Arm.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca bench
description: Run `doca_bench` (DOCA 2.7.0 or newer) to measure throughput, bulk latency, precision latency, or maximum bandwidth for RDMA, Compress, AES-GCM, SHA, DMA, EC, Ethernet, Comch, or GPUNetIO on a host…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca bf3 deployment
description: Use this skill for BlueField-3 (BF3) day-1 platform bring-up via the classic RShim/BFB path: pushing a BlueField bundle (BFB) to the DPU over RShim with bfb-install from the host, the host-to-DPU…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca bf4 deployment
description: WARNING: guides IRREVERSIBLE BlueField-4 hardware operations (PLDM firmware burns, ISO reflashes, power cycles, BMC factory resets); every mutating step is governed by doca-hardware-safety (window,…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca caps
description: Use this skill when the user wants to invoke the read-only doca_caps CLI to ask what DOCA sees on this host — listing DOCA devices and PCIe addresses, listing representor devices, asking which DOCA…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca comch
description: Use this skill when the user is doing hands-on DOCA Comch work on a host + BlueField pair — bringing up host ↔ DPU PCIe control-plane messaging, picking server (DPU) vs client (host) roles, choosing…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca comm channel admin
description: Use this skill to enumerate host↔DPU DOCA comch (formerly Comm Channel) servers and connections via the shipped doca_comm_channel_admin binary — listing comch-capable devices and decoding the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca common
description: Use this skill whenever the user is doing hands-on DOCA programming on a BlueField DPU or ConnectX NIC and needs the foundation primitives every per-library context rests on — walking the doca_ctx…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca compress
description: Hardware compression offload with DOCA Compress on a BlueField DPU, ConnectX NIC, or host: DEFLATE compress and decompress, plus LZ4 decompress (stream and block; LZ4 encode is NOT supported),…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca container deployment
description: Running an in-bundle DOCA service as a container on a BlueField (Argus, DMS, Firefly, or UROM service): kubelet standalone watching a static-pod manifests directory, YAML pod-spec drop, kubelet…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca debug
description: Use this skill when the user is debugging any DOCA symptom — a build that won't compile, a link step that can't resolve a doca_* symbol, a runtime call returning DOCA_ERROR_*, a silent service or…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca devemu
description: Use this skill when the user is doing hands-on DOCA Device Emulation on a BlueField DPU — exposing a custom emulated PCIe device the host sees as a real peripheral while DPU-side code runs the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca dma
description: Use this skill when the user is doing hands-on DOCA DMA programming — bringing up a doca_dma context, configuring the single doca_dma_task_memcpy task type, sizing buffers via the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca dms
description: Operate NVIDIA DOCA Management Service on a BlueField, Arm/x86 host, or Kubernetes pod: from DOCA 3.5 the local `dms-cli` (one command per YANG path, no server), and the `dmsd` + `dmspe` service:…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca dpa
description: Use this skill when the user is doing hands-on DOCA DPA host-side work on a BlueField — creating the `doca_dpa` Core context, loading a DPACC-compiled DPA app image (`doca_dpa_app`), creating DPA…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca dpdk bridge
description: Use this skill when the user has an existing DPDK application and is adding DOCA capabilities in-place — most commonly DOCA Flow hardware steering — without rewriting the data-plane in DOCA-native…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca dts
description: Deploy and configure the NVIDIA DOCA Telemetry Service (DTS) as it is actually run: (A) BlueField (built-in static pod), (B) Host (docker) on x86_64 / aarch64, or (C) DPF (DPUService / helm chart) —…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca erasure coding
description: Hardware-offloaded erasure coding with DOCA Erasure Coding (Reed-Solomon, doca_ec) on a BlueField DPU, ConnectX NIC, or host: generating parity for data blocks, rebuilding lost blocks from the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca eth
description: Use this skill for hands-on DOCA Ethernet packet-queue work on a BlueField DPU or ConnectX NIC — bringing up a `doca_eth_rxq` or `doca_eth_txq` on a port / representor / SF, picking among the four…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca firefly
description: Use this skill when the user is operating the DOCA Firefly Service container on BlueField — picking the four PTP configuration axes (role / profile / domain / interface), wiring the BlueField PHC +…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca flow
description: DOCA Flow packet steering on NVIDIA NICs/DPUs, linked into a C application: match/action pipes, ports, representors, forwarding, hairpin, counters.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca flow tune
description: Use this skill when the user is tuning a live or captured `doca-flow` pipeline with `doca_flow_tune` — snapshotting pipe / counter / KPI state, picking a tuning axis (rule placement, resource hints /…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca gpunetio
description: Use this skill when the user is doing hands-on DOCA GPUNetIO programming — wiring a CUDA kernel on an NVIDIA GPU to a doca-eth queue via doca_gpu_eth_rxq / doca_gpu_eth_txq, standing up the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca hardware safety
description: Use this skill whenever the agent is about to recommend or apply a change that touches DPU / NIC hardware state on a live system — mlxconfig firmware-parameter write, NIC firmware burn, BFB reflash,…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca mgmt
description: Use this skill when the user is doing hands-on DOCA Management programming against BlueField / ConnectX devices — standing up a management or representor context (doca_mgmt_dev_ctx /…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca ngauge
description: Use this skill when the operator is driving the DOCA ngauge tool to analyze, visualize, and debug network performance on a single node by probing NIC hardware counters and storing collected data in…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca pcc
description: Use this skill when the user is doing hands-on host-side DOCA PCC work to load a CUSTOM Programmable Congestion Control algorithm onto a BlueField DPU — creating per-port `doca_pcc` contexts, loading…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca pcc counters
description: Use this skill when the user is invoking the DOCA PCC Counters tool — the `pcc_counters.sh` bash script under the DOCA tools directory — to arm and read the fixed firmware/hardware PCC (Programmable…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca perftest
description: Use this skill when the user is running DOCA Perftest (doca_perftest), the RDMA benchmark that measures bandwidth, message rate and latency for RDMA verbs, point-to-point or across a cluster, with an…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca pipeline language developer tools
description: Use this skill when the operator is driving the DOCA Pipeline Language (DPL) Developer Tools to inspect or debug DPL programs on a BlueField DPU — DPL Nspect for runtime state such as tables, keys,…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca programming guide
description: Use this skill when the user is writing their first DOCA app or asking a library-agnostic programming question — picking a shipped sample to copy and modify, wiring pkg-config + meson (or FFI from…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca public knowledge map
description: Use this skill to locate authoritative NVIDIA DOCA information without the source tree: the docs.nvidia.com page for a library/service/tool, which DOCA libraries are installed and at what version, a…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca rdma
description: RDMA data movement on NVIDIA BlueField/ConnectX NICs (RoCE/InfiniBand) with DOCA RDMA, instead of hand-written libibverbs/rdma_cm.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca rmax
description: DOCA Rivermax (doca_rmax) receive streams for timing-precise media over IP (SMPTE ST 2110 video / audio, market data, scientific feeds) on a target BlueField DPU (DOCA Rivermax apps run only there),…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca setup
description: Use this skill when the user is dealing with the DOCA environment around their workload — verifying an install is healthy, preparing the build env (pkg-config, headers, LD_LIBRARY_PATH, hugepages,…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca sha
description: Use this skill when the user needs SHA-1, SHA-256, or SHA-512 digest acceleration on BlueField-2 silicon via doca_sha (absent on BF-3) — selecting one-shot `doca_sha_task_hash` versus incremental…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca sha offload engine
description: Use this skill when wiring the DOCA SHA Offload Engine (an OpenSSL ENGINE) into an existing OpenSSL pipeline to offload one-shot SHA-1, SHA-256, or SHA-512 (EVP_Digest) onto DOCA SHA hardware without…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca socket relay
description: Use this skill when the operator is driving the DOCA Socket Relay to bridge a socket-oriented host application onto a BlueField DPU peer without rewriting it — picking the deployment shape…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca spcx cc
description: Use this skill when the user is invoking `doca_spcx_cc` (the host-side CLI under /opt/mellanox/doca/tools/) to load, parameterize, start, observe, or stop an SPC-X congestion-control algorithm on a…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca sta
description: Use this skill when the user builds an NVMe-over-Fabrics storage target on BlueField with DOCA STA — instantiating doca_sta, declaring doca_sta_subsystem NQNs and namespaces over local NVMe disks via…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca structured tools contract
description: Not for writing library code (name that library skill).
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca telemetry
description: Use this skill to read DOCA hardware-counter events from a `doca_dev` through the per-domain Telemetry reader libraries: `doca_telemetry_pcc`, `_dpa`, `_diag`, `_adp_retx`, `_phy`, and `_pci`.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca telemetry exporter
description: Use this skill when the user is doing hands-on DOCA Telemetry Exporter programming on a host where DOCA is installed — defining a doca_telemetry_exporter_schema and event types, creating sources,…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca telemetry traceback application
description: Use this skill when the operator is driving the DOCA Telemetry Traceback application to monitor telemetry data locally on a BlueField DPU or ConnectX NIC, detect long-term trends and threshold…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca telemetry utils
description: doca_telemetry_utils command line on a host with DOCA: discover the diagnostic-counter schema, translate counter names to binary Data IDs and back, and check per-device counter support before…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca upgrade
description: Changing DOCA versions safely: upgrading or downgrading the host DOCA packages, refreshing the BlueField BFB, bumping the NGC DOCA container tag, or rolling back, with the discipline detect -> report…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca urom
description: Host-side DOCA UROM library (doca_urom_*): offload an HPC / UCX / MPI application's remote memory operations (puts, gets, atomics, collectives) from the host CPU onto a BlueField DPU.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca urom svc
description: Operate the DOCA UROM Service container on BlueField Arm for remote memory operations (puts, gets, atomics, collectives) enqueued by a paired host using `doca-urom`: pull the NGC image, choose the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca verbs
description: Raw verbs inside DOCA Core (doca-verbs): direct control of QP, CQ, PD, SRQ and address-handle objects through doca_verbs_context and doca_verbs_qp_create / doca_verbs_qp_modify /…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---
name: Doca version
description: DOCA version handling: detect the installed release and validate the four-way match across pkg-config doca-common, applications/VERSION, doca_caps --version, and bfver/mlnx-release on BlueField;…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-doca
---

### NVIDIA FLARE

name: Nvflare autofl
description: Use for agent-assisted Auto-FL optimization of an existing NVFLARE job in simulation, POC, or production. Do not use for code conversion, diagnosis-only work, or deployment setup.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare autofl report
description: Generate a reproducible final report, literature-outcome synthesis, JSON summary, and refreshed progress plot for a stopped or interrupted NVFLARE Auto-FL campaign.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare convert huggingface
description: Convert existing Hugging Face Transformers Trainer or TRL SFTTrainer training code into an NVFLARE federated job using flare.patch(trainer), local validation, and job export; use when the user names…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare convert lightning
description: Convert existing PyTorch Lightning training code into an NVFLARE federated job using the Lightning Client API patch, local validation, and job export; use only when the request names…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare convert pytorch
description: Convert existing plain or manual PyTorch training code into an NVFLARE federated job using Client API model exchange, local validation, and job export; use when the user names plain PyTorch or…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare diagnose job
description: Use when the user asks why a reported NVFLARE job failure signal occurred: the job failed, stalled, timed out, lost clients, ended with EXECUTION_EXCEPTION, or produced suspicious errors.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare fed stats
description: Compute federated statistics over tabular data (count, sum, mean, stddev, var, histogram, quantile, noise-protected min/max) and image data (count, failure_count, pixel-intensity histogram) across…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare orient
description: Route open-ended NVFLARE advice and only conversion requests whose preliminary source inspection reports unresolved or conflicting ownership; never load this skill merely to inspect a concrete…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---
name: Nvflare shared
description: Internal NVFLARE conversion references and templates. Use only when another NVFLARE skill directs you to a shared workflow, policy, or asset.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-nvflare
---

### Nvidia Skills

name: Nvidia skill finder
description: Use for NVIDIA-related requests where an NVIDIA skill might help, even if the user did not ask for a skill.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-skills
---

### NVIDIA TAO

name: Paidf cosmos predict
description: Prepare and run PAIDF Cosmos Predict video generation for DEFT media samples.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao analyze changenet rca
description: Performs deep Root Cause Analysis (RCA) on NVIDIA TAO Visual ChangeNet classification experiments with image-evidence-driven investigation.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao analyze detection kpi
description: Run TAO Data Services KPI analysis for object detection, comparing inference annotations against ground truth to compute per-class TP/FP/FN/TN, precision, recall, accuracy, and AP at a fixed IoU.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao analyze gaps od map
description: Run TAO Data Services object-detection gap analysis from ground-truth and inference annotations.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao analyze gaps visual changenet
description: Performs gap analysis on NVIDIA TAO VCN Classify (Visual Component Net) experiments by invoking the pinned TAO data-services container directly via `docker run … gap_analysis vcn_aoi …` — picks the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao analyze gaps vlm bcq
description: Extract false-positive and false-negative gaps from VLM binary-classification-question (BCQ, yes/no) predictions.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao artifacts
description: The contract home for TAO's SDK-free execution pipeline — authoritative JSON Schemas for the four typed artifacts (spec-bundle, job-record, results_dir layout, best_rec) plus the fixed job-status…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao convert dataset format
description: Run `tao-daft convert` to convert NVIDIA TAO DAFT datasets between supported formats.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao data io
description: The data-mover for TAO jobs — decides the storage tier (A pre-positioned mount with zero fetch / B volume-from-S3 / C ephemeral in-compute fetch), stages inputs (bulk + annotation-selective + archive…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune anomalygennext
description: Validate a user AnomalyGenNext dataset and recipe, freeze its validation set, and prepare a canonical texture fine-tuning recipe.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune clip
description: CLIP vision-language model for image-text retrieval, zero-shot classification, embedding extraction, ONNX export, and TensorRT deployment.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune cosmos embed
description: Cosmos-Embed1 video-text embedding for text-to-video retrieval, video-to-video search, semantic deduplication, and LoRA fine-tuning.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune cosmos reason
description: Shared Cosmos3 frontend that explicitly routes Cosmos Framework and Cosmos-RL, validates runtime model/video-dataset/SLURM inputs, consumes an SQSH or packaged backend image, optionally plans…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune huggingface model
description: Fine-tune any HuggingFace CV / VLM / LLM model on local NVIDIA GPUs inside an NGC PyTorch container when no dedicated TAO model skill matches.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune kumo anomaly
description: Kumo-Anomaly — diffusion-based anomaly detection and fine-tuning for multivariate time series.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune kumo forecast
description: Kumo-Forecast — transformer-based multivariate time series forecasting with DARR (context-enhanced kNN retrieval), interpretability, and fine-tuning.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao finetune video clip
description: InternVideo2-CLIP L14 (TAO video_clip) for video-text retrieval, zero-shot classification, embedding extraction, LoRA fine-tuning, ONNX export, and TensorRT deployment.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao generate anomalies
description: Full PAIDF AnomalyGen pipeline — fine-tune on a new anomaly dataset, generate synthetic anomaly images (SDG), evaluate quality (nn_score), and search per-sample (guidance, crop_ratio) parameters.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao generate image embeddings
description: Run TAO Data Services image embedding to turn a parquet of image filepaths into an embedding parquet using CLIP, SigLIP, or a TAO checkpoint.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao generate image grounding
description: Two-step image grounding pipeline: extracts referring expressions from (image, caption) pairs and grounds them to pixel-space bounding boxes via a VLM.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao generate od defects
description: Run AnomalyGenNext 1.1 inference from a native testcase or a prepared generation plan, then publish validated fine-grained and binary COCO labels.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao generate referring expressions
description: Four-step image referring-expression pipeline: turns images plus KITTI bounding-box labels into region descriptions, scene captions, grounded referring expressions, and (optionally) verified…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao generate video reasoning annotations
description: Multi-step video annotation pipeline that turns raw videos into Chain-of-Thought training data — multi-level captions, structured descriptions, and QA pairs (MCQ, binary, open-ended) with reasoning…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao launch workflow
description: The mandatory pre-launch gate and four-verb execution contract for every TAO workflow or action.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao list capabilities
description: Answer what the TAO Skill Bank plugin can do by generating the response from packaged application, data, model, AutoML, and platform manifests.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao mine aoi images
description: Runs the DEFT embed-then-mine workflow for VCN AOI iterations — embeds the gap-analysis target parquet, embeds a source pool, and mines nearest-neighbour source images for downstream augmentation.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao mine nearest neighbors
description: Run TAO Data Services TMM nearest-neighbor mining from embedding parquet files. Use when a workflow needs to mine source samples closest to target samples.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao mine od images
description: Run TAO Data Services TMM unique-neighbor matching mining from embedding parquet files for object detection workflows.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao port huggingface model
description: Integrate a HuggingFace Computer Vision model into the NVIDIA TAO Toolkit ecosystem (tao-core config, tao-pytorch trainer, tao-deploy TensorRT pipeline).
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao prepare anomalygennext inputs
description: Prepare normalized object-detection false negatives, source masks, and clean-image embedding inputs for AnomalyGenNext.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao route visual changenet samples
description: Routes the weakest VCN samples (output of `tao-analyze-gaps-visual-changenet`) into per-augmentation-module subsets based on each module's label eligibility.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run automl
description: Run container-backed AutoML / hyperparameter optimization (HPO) for NVIDIA TAO networks using AutoMLRunner.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run automl deft pipeline
description: Run the canonical NVIDIA AOI three-phase training pipeline — Phase 1 AutoML baseline (HPO), Phase 2 DEFT loop (RCA → SDG → mining → plain-train retrain), Phase 3 AutoML refinement on the…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run deft aoi
description: Run the full DEFT AOI improvement loop for NVIDIA TAO VisualChangeNet / ChangeNet PCB inspection models: baseline evaluate, RCA, Cosmos AnomalyGen / AMP synthetic defects, k-NN mining, retraining,…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run deft aoi cosmos3
description: Run the disk-backed DEFT AOI improvement loop for NVIDIA Cosmos Reason 3 / Cosmos3 models, using Nano by default and Edge or Super when explicitly requested: evaluate the base model on Proxy and…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run deft cr its mining
description: Run the mining-based DEFT improvement workflow for ITS Cosmos-Reason binary video questions, focused on the non-reasoning classification/evaluation path.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run deft object detection
description: Run the full DEFT smart-data-augmentation loop for NVIDIA TAO Grounding DINO object detection: zero-shot baseline inference, KPI analysis, per-class gap analysis, SigLIP embedding of weak images,…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run deft od aoi
description: Run a binary industrial-inspection DEFT loop with TAO RT-DETR: measure on frozen KPI/test roles, mine gap-similar real and clean images with SigLIP, accumulate admitted COCO data, retrain from one…
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run deft pas
description: Run iterative improvement for NVIDIA TAO CLIP / SigLIP image-text retrieval on attribute-labelled data.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run dinov3 ssl deft
description: Run iterative DINOv3 SSL DEFT data selection and retraining from an unlabeled pool, using GRIT or multi-task weakness and fixed-encoder retrieval.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run inference service
description: Start, query, and stop a network-specific TAO inference microservice ({network_arch}-inference-microservice) by delegating container execution to the appropriate platform skill.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run on brev
description: Run a TAO training/evaluation/inference container on an NVIDIA Brev GPU instance.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run on docker
description: The Docker execution platform for TAO jobs — a local daemon or a remote GPU box via DOCKER_HOST=ssh://user@host.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run on kubernetes
description: Kubernetes execution platform — submits TAO container jobs as k8s Jobs with NVIDIA GPU scheduling; single-pod for one node, Indexed Jobs for multi-node distributed training.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run on slurm
description: Remote SLURM GPU cluster execution over SSH with sbatch/srun, Pyxis/Enroot containers, and Lustre-backed results.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao run on virtualenv
description: Run a Python training/eval script directly in an existing local virtualenv — no docker, no container.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao setup
description: One-time session setup and orchestration map for the TAO skill bank.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao setup nvidia gpu host
description: Host setup for TAO GPU backends.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao token efficient execution
description: Token-efficient execution kit for repeated TAO agentic workflows.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train action recognition
description: Action recognition from video sequences.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train bevfusion
description: BEVFusion for multi-sensor 3D object detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train centerpose
description: CenterPose for keypoint / pose estimation.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train codetr
description: Co-DETR (CoDINO) for object detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train deformable detr
description: Deformable DETR for 2D object detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train depth anything v2
description: Monocular depth estimation using Metric Depth Anything v2 or Relative Depth Anything architectures.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train dino
description: DINO (DETR with Improved DeNoising Anchor Boxes) for 2D object detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train dinov3
description: DINOv3 continual self-supervised pre-training.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train fast foundation stereo
description: Real-time stereo depth estimation using FastFoundationStereo (FFS), the distilled bp2 commercial variant of FoundationStereo.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train foundation stereo
description: Stereo depth estimation using FoundationStereo.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train grounding dino
description: Grounding DINO for open-set object detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train image classification
description: PyTorch-based TAO image classification.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train mask auto encoder
description: Masked Auto-Encoder (MAE) for self-supervised pretraining and fine-tuning.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train mask auto label
description: MAL (Mask Auto-Label) for weakly-supervised segmentation.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train mask grounding dino
description: Mask Grounding DINO for grounded instance segmentation.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train mask2former
description: Mask2Former for universal image segmentation (panoptic, instance, and semantic).
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train metric learning recognition
description: Metric-learning recognition (ml-recog) for fine-grained visual recognition.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train nvdinov2
description: NVDINOv2 for self-supervised visual representation learning.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train nvpanoptix3d
description: NVPanoptix3D for panoptic 3D scene reconstruction from posed RGB images.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train ocdnet
description: OCDNet for scene text detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train ocrnet
description: OCRNet for scene text recognition.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train oneformer
description: OneFormer for universal image segmentation.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train optical inspection
description: Optical Inspection for defect detection using Siamese networks.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train pointpillars
description: PointPillars for 3D object detection from LiDAR point clouds.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train pose classification
description: Pose classification using ST-GCN (Spatial Temporal Graph Convolutional Network).
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train reid
description: Person re-identification (ReID).
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train rtdetr
description: RT-DETR (Real-Time DEtection TRansformer) for 2D object detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train segformer
description: SegFormer for semantic segmentation.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train single step
description: Standard single-step train/eval/export workflow for any TAO model.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train sparse4d
description: Prepare calibrated multi-camera data and train, evaluate, run inference, export, or quantize TAO Sparse4D 3D detection and tracking models.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao train visual changenet
description: Visual ChangeNet for binary image classification and segmentation in AOI defect detection.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao validate dataset format
description: Run `tao-daft validate` to check NVIDIA TAO DAFT datasets for structure, schema, and cross-reference errors.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---
name: Tao validate recipe transfer
description: Port a published computer vision paper's official code and training recipe onto a customer's own dataset, or diagnose why such a transfer produced bad numbers.
url: https://grok.com/marketplace/plugins/nvidia/nvidia-tao-toolkit
---

### Observe by Snowflake

name: Alert investigation
description: Investigate alerts using systematic SRE methodology to understand issues, assess impact, test hypotheses, and identify root causes with evidence-based analysis.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Debug k8s collection
description: Troubleshoot and debug Observe Agent data collection on Kubernetes.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Debug linux host collection
description: Troubleshoot and debug Observe Agent data collection on Linux hosts.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Deploy k8s explorer
description: End-to-end onboarding of a Kubernetes cluster to Observe — creates the backend datastreams + content via the Observe CLI and deploys the observe/agent helm chart.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Deploy linux host explorer
description: End-to-end Host Explorer deployment for Observe — creates backend resources (datastreams, content, ingest token) via the Observe CLI and installs the observe-agent on a Linux host.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Generate opal
description: Contains dataset kind selection, column selection rules, core syntax, and the skill index. NEVER generate OPAL, and NEVER invoke an opal-* reference, without first loading this skill.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Observe CLI
description: Use the Observe CLI (`observe`) to investigate production systems and pull telemetry.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Opentelemetry auto instrumentation
description: Installs and configures OpenTelemetry auto-instrumentation for applications written in Java, .NET, Node.js, Python, Ruby.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Opentelemetry manual instrumentation
description: Add, change, or debug OpenTelemetry (OTel) instrumentation in code: custom spans, metrics, logs, attributes, context propagation, and resource attributes.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Opentelemetry validation
description: Canned queries for various APM features in Observe.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Outlier detection analysis
description: Identify which field values correlate with bad behavior (slowness, errors, anomalies, unusual values) using phi-coefficient correlation analysis over OPAL.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Query card visualization
description: How to fill in a query card's `visualizationTemplate` (the JSON object that renders a chart).
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Setup k8s backend
description: Create the Observe backend resources required for Kubernetes Explorer: datastreams, content packages, and an ingest token.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Setup k8s collection
description: Deploy the Observe Agent helm chart on Kubernetes to collect logs, metrics, traces, Prometheus metrics, and K8s events.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Setup linux host backend
description: Create the Observe backend resources required for Host Explorer: datastreams, content packages, and an ingest token.
url: https://grok.com/marketplace/plugins/snowflake/observe
---
name: Setup linux host collection
description: Install and configure the Observe Agent on a Linux host.
url: https://grok.com/marketplace/plugins/snowflake/observe
---

### Obsidian

name: Defuddle
description: Extract clean Markdown from HTML pages with Defuddle CLI.
url: https://grok.com/marketplace/plugins/obsidian/obsidian
---
name: Json canvas
description: Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections.
url: https://grok.com/marketplace/plugins/obsidian/obsidian
---
name: Knap
description: Render Markdown from templates and structured data using Knap CLI.
url: https://grok.com/marketplace/plugins/obsidian/obsidian
---
name: Obsidian bases
description: Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries.
url: https://grok.com/marketplace/plugins/obsidian/obsidian
---
name: Obsidian CLI
description: Interact with Obsidian vaults using the Obsidian CLI to read, create, search, and manage notes, tasks, properties, and more.
url: https://grok.com/marketplace/plugins/obsidian/obsidian
---
name: Obsidian headless
description: Sync and publish Obsidian vaults from the command line with Obsidian Headless (`ob`), without the desktop app.
url: https://grok.com/marketplace/plugins/obsidian/obsidian
---
name: Obsidian markdown
description: Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syntax.
url: https://grok.com/marketplace/plugins/obsidian/obsidian
---

### Omneky

name: Omneky ab tests
description: Create or measure an Omneky paid-media A/B test.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky agency
description: Agency multi-brand Omneky work.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky analytics and catalogue
description: Call get_products, import_product_from_url, and get_products by name (list my products, import this product URL, SKU, PDP).
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky avatar ugc
description: Create Omneky avatar and UGC talking-head video ads, including ugc-review (truthful claims only), ugc-unboxing (reveal arc), ugc-tutorial (demonstrable steps), and ugc-website-demo (accurate UI…
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky billing
description: Call get_account by name for remaining Omneky prepaid ad credits.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky competitor analysis
description: Analyze competitors and brand positioning with Omneky.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky edit and resize
description: Edit a finished Omneky image or resize it for a placement.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky getting started and failures
description: Recover Omneky session context: sign-in/OAuth, unknown brand, unauthorized, pending/timeout/needs_user_decision/credit_insufficient.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky image ads
description: Create Omneky branded image ads from the brand catalogue.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky launch and connect
description: Launch Omneky paid-media campaigns and connect missing ad accounts (Meta/Facebook, Google, TikTok, LinkedIn, Reddit, Pinterest, X/Twitter, OpenAI Ads).
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky marketing plan
description: Create, revise, poll, preview (exact credit quote + checklist), and track an Omneky marketing plan.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky onboarding
description: First-run Omneky onboarding.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky product video
description: Create Omneky multi-scene product video ads from the brand catalogue.
url: https://grok.com/marketplace/plugins/omneky/omneky
---
name: Omneky voice and video clone
description: Clone an Omneky speaker voice or a winning brand-library video.
url: https://grok.com/marketplace/plugins/omneky/omneky
---

### Omni Analytics

name: Omni admin
description: Administer an Omni Analytics instance — manage connections, users, groups, user attributes, permissions, schedules, and schema refreshes via the Omni CLI.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni AI eval
description: Evaluate Omni AI accuracy using Omni's built-in eval system — define a prompt set, run a judged eval against a model (or branch), and read the accuracy-judge verdicts.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni AI optimizer
description: Optimize an Omni Analytics model for Blobby, the Omni Agent — configure ai_context, ai_fields, synonyms, sample_queries, and ai_settings.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni content builder
description: Create, update, and manage Omni Analytics documents and dashboards programmatically — document lifecycle, drafts, tiles, visualizations, filters, controls, and layouts — using the Omni CLI.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni content explorer
description: Find, browse, and organize content in Omni Analytics — dashboards, workbooks, folders, and labels — using the Omni CLI.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni embed
description: Embed Omni Analytics dashboards in external applications — URL signing, custom themes, iframe events, entity workspaces, and permission-aware content — using the @omni-co/embed SDK and Omni CLI.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni model builder
description: Create and edit Omni Analytics semantic model definitions — views, topics, dimensions, measures, relationships, query views, composite topics, and aggregate tables (materialized_query) — using YAML…
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni model explorer
description: Discover and inspect Omni Analytics models, topics, views, fields, dimensions, measures, and relationships using the Omni CLI.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---
name: Omni query
description: Run queries against Omni Analytics' semantic layer using the Omni CLI, interpret results, and chain queries for multi-step analysis.
url: https://grok.com/marketplace/plugins/omni/omni-analytics
---

### OneSignal

name: Onesignal setup
description: Use this skill when the user wants to install, configure, authenticate, test, or troubleshoot the OneSignal Grok Build plugin or OneSignal MCP server.
url: https://grok.com/marketplace/plugins/onesignal/onesignal
---

### OpenSearch

name: Opensearch skills
description: Build search applications and query log analytics data with OpenSearch.
url: https://grok.com/marketplace/plugins/opensearch/opensearch-agent-skills
---

### Opsera

name: Architecture analyze
description: Risk-focused architecture analysis that unearths deep insights specific to the codebase.
url: https://grok.com/marketplace/plugins/opsera/opsera-devsecops
---
name: Compliance audit
description: Evidence-based compliance auditing for SOC2, HIPAA, PCI-DSS, and ISO 27001 frameworks.
url: https://grok.com/marketplace/plugins/opsera/opsera-devsecops
---
name: Pre commit scan
description: Automatic security scan triggered before git commits.
url: https://grok.com/marketplace/plugins/opsera/opsera-devsecops
---
name: Security scan
description: Technical security scanning for vulnerabilities, secrets, SAST, container security, and infrastructure-as-code issues.
url: https://grok.com/marketplace/plugins/opsera/opsera-devsecops
---
name: Sql security
description: AI-powered SQL security scanning and auto-fix for Databricks and general SQL.
url: https://grok.com/marketplace/plugins/opsera/opsera-devsecops
---

### Orchestrate

name: Orchestrate
description: Use only when the user explicitly types `/orchestrate <goal>` to decompose a large task, spawn a tree of parallel cloud-agent workers/subplanners/verifiers via the Grok Build SDK, and collect structured…
url: https://grok.com/marketplace/plugins/cursor/orchestrate
---

### Orthogonal

name: Orthogonal
description: Discover, compare, price, and run third-party tools or data APIs through the connected Orthogonal MCP server.
url: https://grok.com/marketplace/plugins/orthogonal/orthogonal
---
name: Orthogonal CLI
description: Use the official Orthogonal CLI to discover and inspect APIs, quote or run endpoints, generate integration code, manage authentication and usage, or browse and publish agent skills.
url: https://grok.com/marketplace/plugins/orthogonal/orthogonal
---
name: Orthogonal MCP
description: Configure or troubleshoot Orthogonal's hosted MCP server in Codex, Claude Code, Grok Build, Grok Bot, or another Streamable HTTP MCP client.
url: https://grok.com/marketplace/plugins/orthogonal/orthogonal
---
name: Orthogonal SDK
description: Build or review application code using Orthogonal's official TypeScript/JavaScript or Python SDK.
url: https://grok.com/marketplace/plugins/orthogonal/orthogonal
---

### Padlet

name: Padlet toolsets
description: Views, enables, and disables toolsets for the Padlet MCP server.
url: https://grok.com/marketplace/plugins/padlet/padlet
---

### PagerDuty

name: Pagerduty MCP setup
description: REQUIRED setup for how to use the PagerDuty MCP server.
url: https://grok.com/marketplace/plugins/pagerduty/pagerduty
---

### PandaDoc

name: Pandadoc approval send
description: Create a document from a template and route it through its internal approval chain — read the approval steps, send through the chain where the API allows it, and hand off to PandaDoc where it does…
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc contract register
description: Build a register of signed contracts with their key terms — counterparty, dates, value and negotiated provisions — from PandaDoc's extracted metadata, labelled with how confident each value is.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc engagement tracker
description: Track per-recipient signing progress across documents that are out — who has signed, who has not, in what order, and which documents have stalled.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc followup list
description: Sweep documents that are still out for signature, rank them by how long they have been waiting and what they are worth, and draft a follow-up message for each.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc invoice handoff
description: Turn a signed quote or proposal into an invoice — find quotes that completed and have not been invoiced yet, reuse their pricing, create the invoice from a template, and send it on confirmation.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc nda fast send
description: Send a standard NDA to a counterparty in one motion — find the right NDA template, prefill the counterparty, make sure every signature is assigned, confirm, then send.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc onboarding agreement
description: Generate an onboarding or employment document from a template with the new joiner's details prefilled, make sure every field is assigned to them, then send for signature.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc quote builder
description: Build a priced PandaDoc quote or proposal from a template — fill the pricing table and variables, verify the totals and discount actually landed as asked, confirm, then send for signature.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc renewal radar
description: Digest of signed contracts approaching renewal or expiry, with counterparty, value and days remaining.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---
name: Pandadoc signing velocity
description: Build a signing pipeline report — status counts, average time to sign, value in flight, and documents that are stuck.
url: https://grok.com/marketplace/plugins/pandadoc/pandadoc
---

### Parallel

name: Parallel data enrichment
description: Bulk data enrichment.
url: https://grok.com/marketplace/plugins/parallel/parallel
---
name: Parallel deep research
description: ONLY use when user explicitly says 'deep research', 'exhaustive', 'comprehensive report', or 'thorough investigation'.
url: https://grok.com/marketplace/plugins/parallel/parallel
---
name: Parallel findall
description: Discover entities (companies, people, products, etc.) matching a natural-language description.
url: https://grok.com/marketplace/plugins/parallel/parallel
---
name: Parallel monitor
description: Continuously track the web for changes on a recurring cadence.
url: https://grok.com/marketplace/plugins/parallel/parallel
---
name: Parallel web extract
description: CLI content extraction from one or more URLs, including webpages, articles and PDFs. Save JSON, preserve successful content and report per-URL failures.
url: https://grok.com/marketplace/plugins/parallel/parallel
---
name: Parallel web search
description: CLI web search, the default for lookups, current information and research queries.
url: https://grok.com/marketplace/plugins/parallel/parallel
---

### Pascal

name: Pascal 3d
description: Connect to Pascal and use its MCP tools to create, inspect, edit, validate, save, or hand off editable 3D building scenes.
url: https://grok.com/marketplace/plugins/pascal/pascal-agent-skills
---
name: Furniture fit
description: Assess whether furniture fits in a measured Pascal room or layout.
url: https://grok.com/marketplace/plugins/pascal/pascal-agent-skills
---

### PayBox

name: Paybox get started
description: Understand what PayBox access the user has granted and how to widen it.
url: https://grok.com/marketplace/plugins/moonpay/paybox-plugin
---
name: Paybox pay and swap
description: Details for moving money with PayBox that the standing instructions do not carry — units, the checks to run before spending, and what a card authorization does not do.
url: https://grok.com/marketplace/plugins/moonpay/paybox-plugin
---
name: Paybox x402 services
description: Judgement for paying x402 services — which tool to reach for, why a listing fails, and telling the user the cost before spending it. Use when a task needs a paid API or an endpoint returns HTTP 402.
url: https://grok.com/marketplace/plugins/moonpay/paybox-plugin
---

### Paytm Payment Gateway

name: Paytm integration
description: Code generation for Paytm Payment Gateway integrations: JS Checkout, Subscriptions (UPI Autopay / Native Subscription), Payment Links, Dynamic QR, All-in-One SDK, Custom SDK, Webhooks, and Refunds.
url: https://grok.com/marketplace/plugins/paytm/paytm-pg-integration-assistant
---

### Pendo

name: Account health
description: Prepare for a customer call by synthesizing engagement, sentiment, and feedback from Pendo analytics.
url: https://grok.com/marketplace/plugins/pendo/pendo-analytics
---
name: Feature adoption
description: Analyze feature adoption rates, identify power users vs laggards, and track adoption trends using Pendo analytics.
url: https://grok.com/marketplace/plugins/pendo/pendo-analytics
---
name: Feedback analysis
description: Analyze customer feedback using Pendo's feedback tools — cluster themes, extract insights, and surface churn/frustration risks.
url: https://grok.com/marketplace/plugins/pendo/pendo-analytics
---
name: Session replay
description: Find and surface relevant session replays for debugging, UX research, and understanding user behavior.
url: https://grok.com/marketplace/plugins/pendo/pendo-analytics
---

### Pendo Mobile

name: Install pendo mobile
description: Install, check and fix the Pendo Mobile SDK in a mobile app repository — native iOS, native Android, React Native, Expo, Flutter, or .NET MAUI.
url: https://grok.com/marketplace/plugins/pendo/pendo-mobile-sdk-tools
---

### Perspective AI

name: Perspective MCP
description: Use Perspective AI MCP to design conversation agents, analyze conversations, deploy embeds, and automate follow-ups.
url: https://grok.com/marketplace/plugins/perspective-ai/perspective-ai
---

### Phantom

name: Add social login
description: Configure Google and Apple social login with Phantom Connect SDK to enable embedded wallet creation
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---
name: Phantom connect
description: Build wallet-connected applications with the Phantom Connect SDK for Solana.
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---
name: Phantom wallet MCP
description: Execute wallet operations through the Phantom MCP server — get addresses, sign transactions, transfer tokens, buy tokens, and sign messages across Solana, Ethereum, Bitcoin, and Sui
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---
name: Send sol transaction
description: Build and send SOL transfers with Phantom Connect SDK, including transaction construction, signing, and verification
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---
name: Setup browser app
description: Scaffold a vanilla JS/TS app with Phantom Browser SDK for wallet integration, without any framework dependency
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---
name: Setup react app
description: Scaffold a React app with Phantom Connect SDK for wallet integration, including social login and Solana support
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---
name: Setup react native app
description: Scaffold a React Native (Expo) app with Phantom React Native SDK for mobile wallet integration, including polyfills and deep linking
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---
name: Sign message
description: Implement message signing with Phantom Connect SDK for Solana and EVM, including Sign-in with Solana (SIWS) authentication
url: https://grok.com/marketplace/plugins/phantom/phantom-connect
---

### Pi Security

name: Ingest markdown report
description: Submit one security report to Pi from inline Markdown and a .md or .markdown filename after tenant verification and fresh explicit confirmation. Reject attachments, local files, links, and binaries.
url: https://grok.com/marketplace/plugins/pi-security/pi-security
---
name: Investigate finding
description: Investigate Pi Security findings by listing, locating, explaining, summarizing, or comparing exact FND-XXX IDs, UUIDs, or Pi finding URLs.
url: https://grok.com/marketplace/plugins/pi-security/pi-security
---
name: Remediation guidance
description: Fetch existing Pi remediation guidance for a finding or vulnerable package, and optionally prepare one missing package plan after tenant verification and fresh explicit confirmation.
url: https://grok.com/marketplace/plugins/pi-security/pi-security
---
name: Review security posture
description: Review Pi Security posture by combining threat-model application context with Code Gatekeeper pull-request and issue records. Read-only; use for tenant posture, coverage, and prioritization questions.
url: https://grok.com/marketplace/plugins/pi-security/pi-security
---
name: Secure development playbook
description: Retrieve Pi secure-development guidance once for a stable engineering task, reconcile its coverage with current repository evidence, and submit targeted feedback only after tenant verification and…
url: https://grok.com/marketplace/plugins/pi-security/pi-security
---
name: Security design review
description: Start one Pi Security design review from a supported Confluence or Notion URL or inline Markdown after tenant verification and fresh explicit confirmation.
url: https://grok.com/marketplace/plugins/pi-security/pi-security
---

### Picsart

name: AI presenter
description: Put a generated presenter on screen and keep them honest - lip-sync (the face on screen says the audio that plays), one take on the whole step narration, the head bubble and the head-and-screen…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Animate design
description: Turn static material into a real motion-designed video — a Figma design's LAYERS, or the user's own uploaded assets (photos, logos, screenshots, clips), become a composed, animated ad/reel where…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: App UI animation
description: Build a phone or web UI in a scene with scrolling, carousels, button feedback, cursor paths and clicks, context menus, drag-and-drop, synchronized controls, bottom sheets and frosted-glass panels.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Asset audit
description: Audit media assets BEFORE they enter scene cards, boxes or looks - alpha padding, dimensions, aspect, video properties, URL-reuse hazards, and whether a photo in a reference is a masked view of a…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Assets
description: Open the Picsart Assets panel on what the user made with Picsart - their videos, images, audio, film characters, film props and film projects - newest first, with previews, or on one kind or one film…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Background music
description: Draft, generate and lay an instrumental music bed under a finished video's speech - a five-slot brief read off the video, one generation on a music model from the catalog, and the bed mixed with…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Caption decorations
description: Author and validate scene caption decorations, choosing between measured procedural decoration presets and arbitrary scene artwork.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Character rigging
description: Build and animate a 2D cartoon character in a scene — rig-humanoid and rig-face, their control names and ranges, walk_cycle, acting and drivers on a rig, two-bone IK, draw order, tapered ink lines,…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Custom transitions
description: How to write a new scene transition as an inline JSON definition — the slot contract, the token vocabulary a definition may read, the four mechanisms a transition can be built from, and the frictions…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Design layer import
description: Bring a design or static assets into a scene as LAYERS, not flat frames, whenever they are going to move — Figma frames for an ad or reel, or a Figma design, logo, UI screen or screenshot that…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Drama series writing
description: Write a drama series' bible, season arc and episode cliffhangers, from templates or the user's idea.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Edit footage
description: Make videos from the user's own footage, or copy a reel's structure onto their script - a vertical reel, podcast clips, a highlight reel, a montage, a photo slideshow, a lesson filmed to camera,…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Edit on your computer
description: Edit footage on the user's own computer - proxies uploaded instead of the originals, a project folder, and a full-resolution conform with ffmpeg.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Edit pipeline
description: Run an edit of the user's footage as fixed stages, with a project record (standing decisions, approvals, the pace, a locked meaning map, every version), resume from the first stage not done, and the…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Face hiding
description: Hide the faces in a video or photo by blurring or pixelating them.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Figma storyboard animation
description: Turn a Figma storyboard of static frames into an animated scene — read the frame tree, recover the motion the designer already encoded, then build scene by scene, agreeing each transition before…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Film animatic
description: Draft a film or drama episode as a voiced storyboard animatic before any video is bought - a still per shot, app screens built as scenes, every line voiced at its shot's time, cut with captions and…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Film cast design
description: Make a film's people, props and places consistent on pictures - line-keyed descriptors, one sheet per person and one plate per prop compiled by the server, reading an asset review, cutting each panel…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Film cutting
description: Cut a film's accepted takes into one scene - every generation one clip as generated, never split or trimmed, the montage bootstrap with hard cuts, separate dialogue and ambience, cleanup of named…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Film finishing
description: Finish a film after picture lock - the draft takes finished to full quality, colour matched and graded from the scene tools' looks, the soundtrack (the takes' own voices, an ambience or music bed),…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Film shot generation
description: Shoot a film's shots as runs - narrowing the video models a film can use, packing shot cards into multi-shot generations, drafting key frames before footage is bought, compiling and verifying every…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Film story writing
description: Write a short film's story and break it down - pre-setting the look from the idea, the ten-line story and every scene as what the viewer sees and hears, dialogue that performs action, one light per…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Footage analysis
description: Watch the user's own talking footage and turn it into facts you can build on - its moments worth keeping, who is on screen, and a transcript whose sentences set every cut - read every source at once…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Footage reframing
description: Put the user's own footage in a frame of another shape - landscape to a vertical reel, say - with the camera on the right person - measured once per source, checked and corrected by hand where the…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Generate media
description: Make an image, a video, a voice line, a sound or a song from a prompt, or edit a picture or product photo - remove or replace its background, enhance or upscale it, or turn it into a vector - with a…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Get started
description: Get started with Picsart Video - check that your Picsart account is connected and how many credits you have, open Picsart beside the conversation where the host can, and see what you can make and…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Large scene assembly
description: Build large editable scenes by decomposing a timeline into bounded scenes and reusable components, defining timing and asset contracts, then assembling and safely consolidating them.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Linked element motion
description: Keep related scene elements aligned and moving together, including container resizing, shared fades, content reveals and sibling reflow.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Make character
description: Make one AI character with no film - a person or an animal drawn as one photoreal reference sheet, the canvas's strip (full-body front, side and back, and a large face close-up, in one row), its look…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Make comics
description: Turn a photo into a ComicMe creation - a comic book of drawn pages, an illustrated tale, an animated video, a motion episode, a short reel, a narrated quote video or an anime series from several…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Make screen videos
description: Turn a screen recording of an app or site into videos - standalone how-to shorts for Reels, TikTok or Shorts each teaching one easy thing, a feature explainer, a promo with each request typed over…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Make short drama
description: Make a vertical drama series, pilot or episode with a recurring cast. Use for a short drama, a story reel, microdrama, web series or its next episode. Not for a one-off film (movie-producer).
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Motion design craft
description: The craft of adding motion to any scene, whatever the video — an ad or reel, a promo, a tutorial or walkthrough, an explainer, an intro, outro or title card, or one beat inside a longer edit — motion…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Motion intent
description: Choose and diagnose scene motion from communication intent before selecting presets or keyframes.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Motion pattern library
description: Worked scene motion patterns for entrances, exits, stagger, directional nudges, emphasis, ambient life, springs, arcs, layered beats, parenting, parallax, focus, wipes, drawn strokes, and cartoon…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Motion review
description: Review an existing scene for motion that is confusing, mistimed, distracting, broken at a seam, or unnecessarily expensive.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Motion scene continuity
description: Plan and diagnose continuity across scene beats and scene boundaries—semantic handoffs, dominant direction, shared visual carriers, causal action/reaction, intentional resets, and seam verification.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Motion tracking from video
description: Measure what objects visibly do in a video - where each one moves, turns and grows, frame by frame - with picsart_media_track_motion, and turn the measurement into scene keyframes; then measure your…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Movie producer
description: Make a short narrative film from a story - several scenes, recurring characters, one locked look - staged and approved step by step, drafted as an animatic before video.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Open picsart app
description: Open Picsart beside the conversation - the user's recent files, their Picsart Drive, the AI tools, and where to start a film or a motion design video - on a yes to one closed question.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Photo slideshow
description: Build a photo promo or slideshow in a scene — probe the photos, sequence them as a track of clips with transitions, fill off-aspect photos with a blurred copy, add an animated title that stays…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Picsart add media
description: Bring the user's own clips, photos or audio into Picsart as hosted URLs, through the gen-ai MCP's upload widget or, where a shell can read the file, a direct upload.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Picsart video rules
description: The rules every Picsart Video use case follows - how to talk to the user and ask, the five interactions (ASK, REVIEW, SHOW, SPEND, DELIVER), credit consent, asset URLs, when to preview and when to…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Quality review
description: Check work before the user sees it - a scene validated, linted and looked at in contact-sheet frames, then fixed and checked again; a draft watched cold by model viewers against its viewer track,…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Quick merge and export
description: The shortest path from media URLs to a rendered file - merge or concatenate several videos into one with the montage template, sample frames from a scene into a contact sheet, and export any valid…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Realistic color grade
description: Make a video's colours look more realistic and natural with the ai_realism look — take the over-processed, plastic, AI-generated look off footage with a gentle grade, a shine correction on skin and…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Recast
description: Put the user's own characters, people or things into a video of theirs with Recast - each picture replaces one person or thing in the video, and the motion, the place and the sound stay as filmed -…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Recreate video
description: Rebuild a reference video as an editable animated scene that moves and looks like it - the same layout, the same timing, the same motion - measured from the video rather than eyeballed, with the…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Reel structure
description: Read a reference reel's structure and format, never its content - its beats, shots, caption pattern, pace and bed into a structure sheet (or parse a written breakdown for free), its layout, captions,…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Reference fragment matching
description: Rebuild a reference video as a scene one fragment at a time - split the reference into spans where one arrangement holds, take a census of each, measure every beat, build it, then check it against…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Resting frame rules
description: Keep every element whole or gone whenever motion stops - when an animation finishes, when an element appears without moving, and on the last frame, each photo, card or title sits fully inside its…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Retention hooks
description: Keep a short video watched to the end with open loops - a hook that opens a question in the first seconds, an intensifier, a rehook at the middle and a payoff that closes them, whether the lines come…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Scene 3d authoring
description: Build a 3D scene (a composition whose space is 3d) — models, camera, lighting presets, floor, groups and parenting, model parameters, 3D motion presets (drop_in, fly_in_arc, snap_settle, bounce,…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Scene animation reference
description: How a scene expresses motion — preset catalogs, layer animations and transform stacks, easing and spatial tangents, Lua expressions, shared path phase, text on a curved or closed path, named actions…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Scene building basics
description: Build and edit a scene with the scene tools - declaring media, audio and fonts as assets, layer trims, audio layers and transitions, reading the schema once before patching.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Scene template remix
description: Select, reuse and customize scene catalog items.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Screen recording analysis
description: Read a screen recording from its pixels - its shape, cuts and sound, when and where the screen changes, how long the waits are, the steps with their results, every action of a click-through with…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Screen recording layouts
description: Lay a screen recording out in a 1080x1920 vertical frame or a 1920x1080 landscape one - the layout catalog (full frame, prompt over result, head and screen, screen with head bubble, results grid),…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Screen recording zoom
description: The house zoom for screen footage in a panel - its scale, ramp and timing as scene keyframes, focus clamping, the readability rule, and a planner that decides which clicks of a long recording get a…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Screen UI redesign
description: Recreate the screens of a recording as designed motion UI - the app's own screens, layout, colours and words, redrawn larger and cleaner for 9:16 and built only from what the recording shows.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Sd2 pe
description: Use only for a Seedance 2.0 model (model ids seedance-2.0*): optimizes user prompts for Seedance 2.0 multi-modal video generation.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Sd25 pe
description: Use only for a Seedance 2.5 model (model ids seedance-2.5*): optimizes text, stories, or optional multimodal references for Seedance 2.5 text-to-video, multi-reference generation, keyframes,…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Speech aware cutting
description: Choose the moments of talking footage worth keeping and cut them so no one is clipped mid-sentence - the transcript sets every in and out, the watch picks what is worth it - then read the cut as the…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Spoken captions
description: Put spoken words on screen from the transcript - word-timed captions on a generated voice-over or on the user's own talking footage, and on a cut reel, captions per clip and a few highlight phrases…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Style guide builder
description: Build a reusable visual style guide from reference images - how the style renders what the references show and what they never show - as markdown files other skills read.
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Video prompt engineer
description: Write, improve or repair prompts for AI video generation - commercial, live action and animation - and trace defects in generated clips (extra limbs, warping, drift, unwanted text) to the clause that…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Visual style
description: A video's style, chosen by eye and kept - eight named styles as colour roles and text entrances, a brand's colours mapped onto one, the defaults that make a video look machine-made, and a check that…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---
name: Voice over generation
description: Generate a voice-over from written lines - one voice line per script line in one voice, as one batch, the words alone with pace and energy in the model's own fields, names spelled as they sound, and…
url: https://grok.com/marketplace/plugins/picsart-inc/picsart
---

### Pinecone

name: Pinecone assistant
description: Create, manage, and chat with Pinecone Assistants for document Q&A with citations.
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---
name: Pinecone CLI
description: Guide for using the Pinecone CLI (pc) to manage Pinecone resources from the terminal.
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---
name: Pinecone docs
description: Curated documentation reference for developers building with Pinecone.
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---
name: Pinecone full text search
description: Create, ingest into, and query a Pinecone full-text-search (FTS) index using the preview API (2026-01.alpha, public preview).
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---
name: Pinecone help
description: Overview of all available Pinecone skills and what a user needs to get started.
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---
name: Pinecone MCP
description: Reference for the Pinecone MCP server tools.
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---
name: Pinecone query
description: Query integrated indexes using text with Pinecone MCP.
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---
name: Pinecone quickstart
description: Interactive Pinecone quickstart for new developers.
url: https://grok.com/marketplace/plugins/pinecone/pinecone
---

### PlanetScale

name: Mysql
description: Plan and review MySQL/InnoDB schema, indexing, query tuning, transactions, and operations.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Postgres
description: PostgreSQL best practices, query optimization, connection troubleshooting, and performance improvement. Load when working with Postgres databases.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Neki
description: Overview and information about Neki, the sharded Postgres product by PlanetScale.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Vitess
description: Vitess best practices, query optimization, and connection troubleshooting for PlanetScale Vitess databases.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale webhook automation recommendations
description: Recommend webhook subscriptions and safe automation patterns for PlanetScale alerts, anomalies, schema recommendations, deploy requests, and agent workflows.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale autonomous execution mode
description: Execute approved PlanetScale changes end-to-end without per-step approval when the operator has explicitly acknowledged the risk.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale customer report template
description: Produce the final PlanetScale best-practices report after running the inventory and relevant review skills.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale vitess safety review
description: Review a PlanetScale Vitess database for safe migrations, deploy requests, schema recommendations, Insights, webhooks, and operational safety.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale MCP agent operating model
description: Configure safe agent behavior around PlanetScale MCP, Insights, schema recommendations, and repository work without autonomous production mutation.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale readonly inventory
description: Collect read-only evidence about PlanetScale org, database, branches, webhooks, backups, roles, Insights, recommendations, and traffic configuration.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale pscale CLI automation
description: Use the PlanetScale CLI (pscale) from automated agents with --format json, auth check, pscale sql, and per-command --force.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale postgres safety review
description: Review PlanetScale Postgres for Traffic Control, query tags, roles, pg_strict, backups/PITR, private connectivity, webhooks, branches, and safe agent operation.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale safe orchestrator
description: Master skill that runs the full PlanetScale safe best-practices assessment — inventory, engine review, Insights, Traffic Control, webhooks, schema recommendations, codebase instrumentation, and agent…
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale change gates and approval contract
description: Enforce explicit approval gates for any PlanetScale, database, repository, credential, network, or automation mutation.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale query insights and tags
description: Use PlanetScale Insights and SQLCommenter-style query tags to attribute database load, identify risky queries, and prepare safe Traffic Control or schema recommendations.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale best practices matrix
description: A concise feature matrix for deciding which PlanetScale safety, observability, and automation recommendations apply by engine.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale codebase sqlcommenter instrumentation
description: Inspect an application repository connected to PlanetScale and recommend SQLCommenter-compatible query tagging packages and conventions.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale schema recommendations agent loop
description: Safely triage PlanetScale schema recommendations and turn them into reviewed branches, migrations, issues, or pull requests without applying production changes.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---
name: Planetscale traffic control recommendations
description: Build a safe recommendation plan for PlanetScale Postgres Database Traffic Control budgets and rules without applying them.
url: https://grok.com/marketplace/plugins/planetscale/planetscale
---

### Port

name: Port blueprints
description: Model a Port context lake data model using blueprints, defining identifiers, titles, icons, properties, relations, and calculation, mirror, or aggregation properties, then author them with the raw…
url: https://grok.com/marketplace/plugins/port/port
---
name: Port context lake
description: Design and build a Port context lake: a connected, semantically-rich data model of blueprints, relations, and mirror/aggregation properties that AI agents, scorecards, and workflows can query and act…
url: https://grok.com/marketplace/plugins/port/port
---
name: Port create custom oauth app
description: Register an org-scoped external interface app (a public/PKCE Auth0 OAuth client) for a custom UI, such as a Lovable-, v0- or bolt.new-built app, using Port's MCP tools, then wire the Authorization…
url: https://grok.com/marketplace/plugins/port/port
---
name: Port dashboards
description: Build and update Port dashboard pages: widgets (table, board, number chart, pie chart, bar chart, line charts, markdown, iframe, links, action card, action-runs table, entity details, AI agent), the…
url: https://grok.com/marketplace/plugins/port/port
---
name: Port getting started
description: Set up Port and connect it to your coding agent: sign up for a Port account, install Port's MCP server, and optionally the Port CLI.
url: https://grok.com/marketplace/plugins/port/port
---
name: Port integrations
description: Configure and troubleshoot Port integrations: mapping YAML, resources, selectors, JQ-based entity mappings, relations, and advanced options like createMissingRelatedEntities and itemsToParse.
url: https://grok.com/marketplace/plugins/port/port
---
name: Port permissions
description: Configure Port's role-based access control: context lake (blueprint/entity) permissions (read, register, update, or delete entities, down to a single property or relation) and page/dashboard…
url: https://grok.com/marketplace/plugins/port/port
---
name: Port terraform
description: Author and manage Port blueprints, entities, scorecards, and self-service actions with the official Terraform provider (port-labs/port-labs).
url: https://grok.com/marketplace/plugins/port/port
---
name: Port workflows
description: Build Port workflows: node-based automations made of triggers (self-service forms, context lake events), action nodes (webhook, upsert entity, GitHub/GitLab/Azure DevOps/Claude managed agents…
url: https://grok.com/marketplace/plugins/port/port
---

### postiz

name: Postiz
description: Postiz is a tool to schedule social media and chat posts to 28+ channels X, LinkedIn, LinkedIn Page, Reddit, Instagram, Facebook Page, Threads, YouTube, Google My Business, TikTok, Pinterest,…
url: https://grok.com/marketplace/plugins/postiz/postiz
---

### Postman

name: AI readiness
description: Use when assessing or improving how well AI agents can discover, call, and recover from errors with an API.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: API discovery
description: Use when finding an API or owner, integrating a public provider, locating Postman resources, or investigating consumers and change impact across services.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: API documentation
description: Use when defining or improving an API contract, generating documentation from a collection or OpenAPI spec, publishing API docs, or sharing a documentation link.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: API engineer
description: Use when an HTTP API task spans several steps, such as building a new endpoint end to end with its contract, implementation, tests and mocks, or when it is API work and no narrower Postman skill fits.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: API mocking
description: Use when something needs an API that isn't built or reachable yet (a frontend, client or demo), when other teams should build against your API before it ships, or when asked to mock an API or fake a…
url: https://grok.com/marketplace/plugins/postman/postman
---
name: API monitoring
description: Use when setting up recurring API checks, running or diagnosing a Postman Monitor, changing its schedule, or reaching private APIs through a self-hosted runner.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: API simulation
description: Use when you add or change code that calls other services and need to run it, test it, prove a fix or reproduce an upstream failure (timeouts, 5xx, 409, 429) end to end, locally or in CI, without the…
url: https://grok.com/marketplace/plugins/postman/postman
---
name: API testing
description: Use when testing an endpoint with real HTTP requests, running collection assertions, or checking real application traffic against an API contract.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Application testing
description: Use when connecting Playwright end-to-end tests to Postman — capturing their network traffic, generating a collection from that traffic, matching it against a collection contract, measuring which…
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Ci integration
description: Use when adding API tests, structural or governance lint, or AI-readiness gates to CI, or publishing reviewed API artifacts to a Postman workspace after merge.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: CLI install
description: Use when the Postman CLI is missing or can't be installed, or when `postman` is "command not found".
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Collection schema v3
description: Use when writing or debugging local Postman v3 collection, environment or globals files, including collection lint failures.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Datasets
description: Use when creating or repairing dataset manifests, or when a collection needs queried or joined test inputs, a reusable named view, spreadsheet worksheet data, live database rows, or script access…
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Flows
description: Use when running, deploying, or debugging an existing Postman Flow.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: MCP testing
description: Use when checking, debugging or writing tests for an MCP server, local or remote, whoever built it.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Performance testing
description: Use when load-testing or benchmarking an API with concurrent virtual users and latency or error thresholds, or when importing or migrating a JMeter `.jmx` plan or a Gatling simulation…
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Postman MCP server
description: Use when working through Postman MCP tools to inspect or change workspace resources, choose a targeted operation, or handle MCP limitations.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Variables
description: Use when parameterizing requests across environments, choosing variable scopes, chaining values in scripts, or referencing credentials without committing or exposing them.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Webhook testing
description: Use when writing, debugging or testing code that receives HTTP callbacks (webhooks) from another system, or testing webhooks your API sends, whether or not Postman is mentioned.
url: https://grok.com/marketplace/plugins/postman/postman
---
name: Workspaces
description: Use when initializing Postman in a repository, binding it to a Postman workspace, interpreting what `postman init` did, or handling CLI-suggested actions for authentication, plan, credits, usage…
url: https://grok.com/marketplace/plugins/postman/postman
---

### PR Review Canvas

name: PR review canvas
description: Render a PR diff review as a Grok Build Canvas that groups changes by reviewer importance, separates boilerplate from core logic, and highlights tricky or unexpected code.
url: https://grok.com/marketplace/plugins/cursor/pr-review-canvas
---

### prisma

name: Prisma composer
description: Use when writing, testing, or deploying a Prisma Composer app. Read the official Composer skill even if the project has no local copy.
url: https://grok.com/marketplace/plugins/prisma/prisma
---
name: Prisma orm
description: Use for Prisma 8 ORM setup, schemas, queries, migrations, or upgrades. Read the official Prisma 8 skill even if the project has no local copy.
url: https://grok.com/marketplace/plugins/prisma/prisma
---

### pstack

name: Architect
description: Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Arena
description: Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Automate me
description: Use for "automate me", "create/update/refresh my -mode skill", "turn/capture my preferences or working style into a skill", or wanting agents to follow how the user works.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Benchmark checklist
description: Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report or act on it.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Blast radius
description: Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Bro
description: Restate the last message in plain human language, with no jargon.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Correct
description: Find the mistakes agents keep repeating in this repo and make each one impossible.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Create formal verification skill
description: Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with whichever verification tool fits.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Create verification skill
description: Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Figure it out
description: Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: How
description: Use for "how does X work", code walkthroughs before changing something, and placement / ownership / layering questions ("where should this live", "which package owns this", "is this the right layer").
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: In your own words
description: Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use for /in-your-own-words.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Interrogate
description: Use for "interrogate", "adversarial review", "multi-model review", "challenge this", "stress test this code", "find blind spots", or "tear this apart".
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Ketchup
description: Catch the user up on what changed in this chat since their last message, in plain words and small visuals.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Ketchup video
description: Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. Use for /ketchup-video.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Maintain formal verification skill
description: Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code, update the model, harness, or properties to describe the code as…
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Maintain verification skill
description: Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live session driving every feature, at most one PR of proven corrections.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Make bot UI
description: Use when building a custom UI (page, dashboard, buttons) that should wake a Grok Bot over a webhook, when the user must provide a webhook sender key, or when exposing that UI on Tailscale.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: No comments
description: Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Poteto help
description: Guides users through pstack setup, /poteto-mode, and picking the skill, playbook, or principle for a task. Type /poteto-help with a question.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Poteto mode
description: poteto's agent style for concise, detailed responses, deliberate subagents, unslopped prose, simple code, and verified work. Use for poteto, /poteto-mode, or requests to work in this style.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle attack the premise
description: Apply when two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle boundary discipline
description: Apply when wiring validation, error handling, or framework adapters.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle build the lever
description: Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle encode lessons in structure
description: Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle exhaust the design space
description: Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle experience first
description: Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle explain the number
description: Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle fix root causes
description: Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle foundational thinking
description: Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle guard the context window
description: Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle laziness protocol
description: Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle make operations idempotent
description: Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle migrate callers then delete legacy apis
description: Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave instead of preserving compatibility layers.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle minimize reader load
description: Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle model the domain
description: Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle never block on the human
description: Apply when tempted to ask 'should I do X?' on reversible work.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle outcome oriented execution
description: Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle prove it works
description: Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle redesign from first principles
description: Apply when integrating a new requirement into an existing design.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle separate before serializing shared state
description: Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle sequence verifiable units
description: Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle subtract before you add
description: Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle test behavior not implementation
description: Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior breaks and keeps passing when only the internals change.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Principle type system discipline
description: Apply when designing types, reviewing a function signature, or writing code in any statically-typed language.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Recall
description: Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Reflect
description: Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill. Use when the user says reflect.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Reframe
description: Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. Use for /reframe.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Setup pstack
description: Configure which models pstack uses per role and at what reasoning budget.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Sharpen
description: Make a task deeper, not bigger, then rewrite the prompt. Use for /sharpen.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Show me your work
description: Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result).
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Statechart
description: Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Swarm
description: Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Tdd
description: Use only when the user explicitly asks for TDD, a failing test, or a regression test, OR when the bug has an obvious cheap local test target.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Teach
description: Explain a body of work plainly so a person actually understands it.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Technical writing
description: Layered technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Typescript best practices
description: TypeScript best practices. Use when reading or editing any .ts or .tsx file.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Unslop
description: Cut AI tells from any writing.
url: https://grok.com/marketplace/plugins/cursor/pstack
---
name: Why
description: Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds.
url: https://grok.com/marketplace/plugins/cursor/pstack
---

### PubNub

name: Pubnub app context
description: Manages PubNub App Context (Objects API) for users, channels, and memberships.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub app developer
description: Build real-time applications with PubNub pub/sub messaging.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub chat
description: Build chat applications with PubNub Chat SDK — direct/group conversations, typing indicators, message actions (reactions, edits, read receipts), file sharing, and threaded messages.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub choose docs path
description: Routes PubNub questions to the correct documentation source, MCP tool, and specialist skill.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub events and actions
description: Routes PubNub events to external systems with no code via Events & Actions (E&A).
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub functions
description: Create, configure, and deploy PubNub Functions 2.0 event handlers, triggers, and serverless endpoints.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub history
description: Retrieves historical PubNub messages via Message Persistence (Storage & Playback).
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub illuminate
description: Builds real-time analytics and automation with PubNub Illuminate.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub keyset management
description: Manages PubNub apps, keysets, and environment separation.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub live auctions
description: Build real-time auction platforms with PubNub bidding and countdowns
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub live betting casino
description: Build real-time betting and casino game platforms with PubNub
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub live sport updates
description: Deliver real-time sports scores, play-by-play, and scoreboards with PubNub
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub live stock quote updates
description: Deliver real-time stock quotes and market data with PubNub
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub live voting
description: Build real-time voting and polling systems with PubNub
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub multiplayer gaming
description: Build real-time multiplayer games with PubNub game state sync
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub observability
description: Logging, testing, cost hygiene, incident triage, and usage metrics for PubNub apps.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub order delivery driver
description: Build real-time order tracking and delivery driver systems with PubNub
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub presence
description: Real-time presence with PubNub.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub reliability
description: Cross-cutting reliability patterns for PubNub apps.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub scale
description: Scale PubNub applications for high-volume real-time events using channel groups, wildcard subscriptions, sharding, and large-event readiness.
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub security
description: Secure PubNub applications with Access Manager v3, end-to-end AES-256 encryption, TLS 1.2+, IP allowlisting, DoS mitigation, and compliance posture (SOC 2, HIPAA, GDPR).
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---
name: Pubnub telemedicine
description: Build HIPAA-compliant telemedicine apps with PubNub real-time messaging
url: https://grok.com/marketplace/plugins/pubnub/pubnub-realtime-development
---

### QuiverAI

name: Quiverai
description: Use when generating, vectorizing, animating, or editing SVG assets with the QuiverAI MCP server, including model selection, reference-image prompting, structured prompt writing, direct source…
url: https://grok.com/marketplace/plugins/quiverai/quiverai
---

### Railway

name: Use railway
description: Operate Railway infrastructure: sign up for or sign in to a Railway account, create projects, provision services and databases, manage object storage buckets, deploy code, configure infrastructure as…
url: https://grok.com/marketplace/plugins/railway/railway
---

### Raisely

name: Raisely ensure CLI
description: Ensures the Raisely CLI (`@raisely/cli`) is installed before running any Raisely campaign work.
url: https://grok.com/marketplace/plugins/raisely/raisely
---
name: Raisely start local
description: Start a local environment of your Raisely Campaign to preview changes
url: https://grok.com/marketplace/plugins/raisely/raisely
---

### React Doctor

name: Improve react
description: Survey a whole React codebase as a senior React engineer, using React Doctor's scan as evidence, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper…
url: https://grok.com/marketplace/plugins/react-doctor/react-doctor
---
name: Improve threejs
description: Audit and fix Three.js and React Three Fiber apps for frame-loop performance, GPU memory leaks, scene-graph correctness, and visual defects like z-fighting, shadow acne, wrong color space, and broken…
url: https://grok.com/marketplace/plugins/react-doctor/react-doctor
---
name: Performance
description: Diagnose React runtime performance with React Doctor traces, live render outlines, Long Animation Frames, interaction timing, and component render evidence.
url: https://grok.com/marketplace/plugins/react-doctor/react-doctor
---
name: React doctor
description: Use when finishing a feature, fixing a bug, before committing React code, or when the user types `/doctor`, asks to scan, triage, or clean up React diagnostics.
url: https://grok.com/marketplace/plugins/react-doctor/react-doctor
---

### ReadMe

name: MCP auth
description: Establish or repair the ReadMe API key behind execute-request.
url: https://grok.com/marketplace/plugins/readme/readme
---
name: MCP server
description: Route ReadMe MCP calls to the right project and the right spec.
url: https://grok.com/marketplace/plugins/readme/readme
---
name: Onboarding
description: Get a new customer from zero to a live ReadMe developer hub.
url: https://grok.com/marketplace/plugins/readme/readme
---

### Redis

name: Redis development
description: Redis performance optimization and best practices.
url: https://grok.com/marketplace/plugins/redis/redis-development
---

### Refero

name: Refero design
description: Primary/default skill for UI design, product design, web design, landing pages, dashboards, product screens, redesigns, visual polish, frontend/CSS styling, design systems, components, responsive…
url: https://grok.com/marketplace/plugins/refero/refero
---

### Remotion

name: Remotion best practices
description: Router for all Remotion skills
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion captions
description: Transcribing, displaying and animating captions
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion create
description: Create a new Remotion video
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion docs
description: Search Remotion documentation
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion interactivity
description: Structure Remotion markup for interactivity
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion maps
description: Remotion Map animation knowledge
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion markup
description: Content, animation and effects best practices
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion multimedia
description: Interacting with Mediabunny
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion render
description: Export a Remotion video
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion saas
description: Build an app with Remotion
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion studio
description: Preview a Remotion video
url: https://grok.com/marketplace/plugins/remotion/remotion
---
name: Remotion upgrade
description: Upgrade Remotion, and related packages
url: https://grok.com/marketplace/plugins/remotion/remotion
---

### Render

name: Render background workers
description: Sets up and configures background workers on Render for queue-based job processing.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render blueprints
description: Authors and validates render.yaml Blueprints for Render infrastructure.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render CLI
description: Installs and uses the Render CLI for deploys, logs, SSH, psql, Blueprint validation, and automation.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render cron jobs
description: Configures and troubleshoots scheduled tasks on Render using cron job services.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render debug
description: Debug failed Render deployments by analyzing logs, metrics, and database state.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render deploy
description: Deploy applications to Render by analyzing codebases, generating render.yaml Blueprints, and providing Dashboard deeplinks.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render disks
description: Attaches and manages persistent disks on Render services—mount paths, sizing, snapshots, file transfers, and single-instance constraints.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render docker
description: Builds and deploys Docker containers on Render—Dockerfiles, multi-stage builds, Blueprint Docker fields, private registries, layer caching, and platform constraints.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render domains
description: Configures custom domains and TLS certificates on Render—DNS setup, CNAME records, apex domains, wildcard domains, and certificate troubleshooting.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render env vars
description: Configures environment variables, secrets, and env groups on Render.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render keyvalue
description: Provisions and configures Render Key Value (Redis-compatible Valkey 8) instances for caching, session storage, and job queues.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render MCP
description: Connects and configures the Render MCP server for AI coding tools—setup per tool (Grok Build, Claude Code, Codex), authentication, workspace selection, capability discovery, and troubleshooting.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render migrate from heroku
description: Migrate from Heroku to Render by reading local project files and generating equivalent Render services.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render monitor
description: Monitor Render services in real-time.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render networking
description: Connects Render services over the private network—internal DNS, service discovery, and cross-service communication.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render postgres
description: Sets up and optimizes Managed PostgreSQL on Render—connection strings (internal vs external), creation constraints, storage autoscaling, connection limits, high availability, read replicas, backups,…
url: https://grok.com/marketplace/plugins/render/render
---
name: Render private services
description: Configures Render private services—internal-only apps that accept traffic exclusively from other Render services over the private network.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render sandboxes
description: Run untrusted code in Render Sandboxes using the SDK or CLI.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render scaling
description: Scales Render services—configures autoscaling targets, chooses instance compute plans, sets manual instance counts, and optimizes cost.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render static sites
description: Deploys and configures static sites on Render's global CDN—build commands, publish paths, SPA routing, redirects, custom headers, and PR previews.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render web services
description: Configures Render web services—port binding, TLS, health checks, custom domains, auto-deploy, PR previews, persistent disks, and deploy lifecycle.
url: https://grok.com/marketplace/plugins/render/render
---
name: Render workflows
description: Build, validate locally, deploy, and troubleshoot Render Workflows with the current Python or TypeScript SDK.
url: https://grok.com/marketplace/plugins/render/render
---

### Replo

name: Replo
description: Use for user-requested work in Replo through the Replo connector: sites and pages, brands, products, orders, files, assets, analytics, integrations, custom domains, automations (scheduled tasks), and…
url: https://grok.com/marketplace/plugins/replo/replo
---

### Resend

name: Agent email inbox
description: Use when building any system where email content triggers actions — AI agent inboxes, automated support handlers, email-to-task pipelines, or any workflow processing untrusted inbound email.
url: https://grok.com/marketplace/plugins/resend/resend
---
name: Email best practices
description: Use when building email features, emails going to spam, high bounce rates, setting up SPF/DKIM/DMARC authentication, implementing email capture, ensuring compliance (CAN-SPAM, GDPR, CASL), handling…
url: https://grok.com/marketplace/plugins/resend/resend
---
name: React email
description: Use when building HTML email templates with React components, adding a visual email editor to an application using the React Email visual editor, rendering emails to HTML, or sending emails with…
url: https://grok.com/marketplace/plugins/resend/resend
---
name: Resend
description: Use when working with the Resend email API — sending transactional emails (single or batch), receiving inbound emails via webhooks, managing email templates, tracking delivery events, managing…
url: https://grok.com/marketplace/plugins/resend/resend
---
name: Resend CLI
description: Operate the Resend platform from the terminal — send emails (including React Email .tsx templates via --react-email), manage domains, contacts, broadcasts, templates, webhooks, API keys, logs,…
url: https://grok.com/marketplace/plugins/resend/resend
---

### Resolve AI

name: Alerts
description: List and filter alerts in Resolve.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Apply fix
description: Turn a Resolve investigation's root-cause findings into code changes in your local repo.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Ask
description: Send Resolve a question or a request to investigate — continuing an existing chat or investigation, or starting a fresh one.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Chats
description: List recent Resolve chats.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Create skill
description: Write or tune a skill for the Resolve plugin — encoding workflow guidance, not tool API details.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Demo
description: Run a guided, self-paced tour of Resolve using the connected org's live data — surface the environment, resume a chat, fire several in parallel, drill a real RCA with its evidence and a live thread,…
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Feedback
description: Send Resolve your feedback — on an investigation's root cause, a chat answer, or the Resolve experience itself.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Help resolve
description: Introduce Resolve (the AI DevOps investigation platform) and route the user to the right next step — investigate, ask, apply a fix, or get an overview.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Investigate
description: Have Resolve run a root-cause investigation — open an existing canvas, or start a new one.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Investigations
description: List recent Resolve investigations.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Overview
description: Get the big-picture view across all of Resolve — open investigations, recent alerts, in-flight chats. Not for the status of a single investigation or chat.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Prod context
description: Get production context from Resolve for the area you're about to change — so the work is grounded in what production looks like and aware of how the change could affect it, before you start rather…
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---
name: Steer
description: Steer a Resolve investigation by sending it a new finding, hypothesis, or directive to redirect it.
url: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai
---

### RevenueCat

name: Create revenuecat project
description: Set up a complete RevenueCat project from scratch — creates apps, products, entitlements, offerings, and packages in the correct order.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Integrate revenuecat
description: End-to-end RevenueCat integration — sets up the dashboard side via the RevenueCat MCP (project, app, public API key) and installs/configures the Purchases SDK in the app.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat
description: Used for all interaction with RevenueCat not covered by a different skill
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat charts
description: Use when the user asks about RevenueCat data, analytics, charts, KPIs
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat customer center
description: Add the RevenueCat Customer Center (self service subscription management UI) to an app.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat entitlements gate
description: Check whether a RevenueCat user currently has access to a paid feature via entitlements.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Experiment analysis
description: Use when the user asks to analyze or understand a RevenueCat experiment or its results.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat identify user
description: Tie RevenueCat identity to your app's auth system.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat migrate
description: Migrate to RevenueCat from raw StoreKit or Google Play Billing, or upgrade the RevenueCat SDK across a major version.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat paywall
description: Display a RevenueCat paywall inside an app using the RevenueCatUI SDK.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat purchase flow
description: Implement the RevenueCat purchase and restore flow.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat status
description: Get a quick overview of your RevenueCat project configuration including apps, products, entitlements, offerings, and webhooks.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat testing setup
description: Set up a testing environment for RevenueCat purchases without charging real money.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---
name: Revenuecat troubleshoot
description: Diagnose and resolve RevenueCat integration issues — inspects dashboard configuration through the RevenueCat MCP, walks the SDK debug logs, and covers code-side gotchas.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat
---

### RevenueCat Play Billing

name: Rc alternative billing
description: Use this skill when scoping Google Play alternative billing work with RevenueCat Android SDK 10.x.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc backend
description: Use this skill when your backend needs to read or update RevenueCat state on Android.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc cancellations pauses winback
description: Use this skill when surfacing cancellation, pause, and winback state on Android with RevenueCat.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc catalog management
description: Use this skill when managing the Android product catalog through the Play Console and the RevenueCat dashboard.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc configuring the SDK
description: Use this skill when adding and configuring the RevenueCat Android SDK (purchases-kt/purchases) in an app.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc error handling
description: Use this skill when handling errors from the RevenueCat Android SDK.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc one time products
description: Use this skill when selling one time products on Android with RevenueCat.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc payment recovery
description: Use this skill when handling failed renewals on Android with RevenueCat.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc plan changes
description: Use this skill when implementing subscription upgrades, downgrades, and plan switches via RevenueCat on Android.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc price changes
description: Use this skill when rolling out subscription price changes on Android with RevenueCat.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc purchase flow
description: Use this skill when implementing a RevenueCat purchase on Android.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc revenuecat API quick reference
description: Use this skill as a quick reference for the RevenueCat Android SDK 10.x and REST API.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc revenuecat vs raw billing
description: Use this skill to decide whether to use RevenueCat or raw Google Play Billing on Android.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc security
description: Use this skill when hardening a RevenueCat integration on Android.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc setup
description: Use this skill when setting up a RevenueCat project for Android: creating the app in the dashboard, uploading the Google Play service account credentials, configuring entitlements and offerings, and…
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc subscription states
description: Use this skill when gating access based on RevenueCat subscription state on Android.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc subscriptions
description: Use this skill when modeling subscriptions through RevenueCat's object model on Android.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc testing
description: Use this skill when testing a RevenueCat Android integration.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc understanding revenuecat
description: Use this skill to orient an agent to the RevenueCat Android SDK (10.x) architecture.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---
name: Rc webhooks
description: Use this skill when consuming RevenueCat webhooks on your backend.
url: https://grok.com/marketplace/plugins/revenuecat/revenuecat-play-billing
---

### Revolut X

name: Revx account
description: Revolut X account and order queries.
url: https://grok.com/marketplace/plugins/revolut/revolut-x
---
name: Revx auth
description: Revolut X CLI setup and authentication.
url: https://grok.com/marketplace/plugins/revolut/revolut-x
---
name: Revx market
description: Revolut X market data commands. Use when the user asks to "check crypto prices", "view candles", "get ticker", "see order book", "list currencies", "list trading pairs", or runs revx market commands.
url: https://grok.com/marketplace/plugins/revolut/revolut-x
---
name: Revx monitor
description: Revolut X live price and indicator monitoring.
url: https://grok.com/marketplace/plugins/revolut/revolut-x
---
name: Revx strategy
description: Revolut X grid trading strategy.
url: https://grok.com/marketplace/plugins/revolut/revolut-x
---
name: Revx telegram
description: Revolut X Telegram notification connector.
url: https://grok.com/marketplace/plugins/revolut/revolut-x
---
name: Revx trading
description: Revolut X order placement, replacement and cancellation.
url: https://grok.com/marketplace/plugins/revolut/revolut-x
---

### Revyl

name: Revyl ci sync
description: Keep a repo's Revyl remote build mirrored with its CI pipeline - update both in the same PR and debug drift between them.
url: https://grok.com/marketplace/plugins/revyl/revyl
---
name: Revyl CLI auth bypass
description: Set up test-only auth bypass for Revyl runs across Web, Expo, React Native, native iOS, native Android, and Flutter apps.
url: https://grok.com/marketplace/plugins/revyl/revyl
---
name: Revyl CLI dev loop
description: CLI-first Revyl dev loop for mobile hot reload, rebuild-loop, device exploration, and manual Web project setup.
url: https://grok.com/marketplace/plugins/revyl/revyl
---
name: Revyl cloud agent
description: Revyl conventions for Grok Build Cloud/background agents - CLI install, sign-in, remote builds, artifact evidence, session cleanup, and PR flow.
url: https://grok.com/marketplace/plugins/revyl/revyl
---
name: Revyl proof automation
description: Set up a Grok Build Automation that proves each pull request on a Revyl cloud device using a CI-uploaded build.
url: https://grok.com/marketplace/plugins/revyl/revyl
---
name: Revyl proof ci
description: Prove a pull request using a CI-uploaded Revyl build — match commit, start a device by build id, capture evidence, and comment. Guidance only; execution stays on the Revyl CLI.
url: https://grok.com/marketplace/plugins/revyl/revyl
---

### Riverside

name: Content discovery
description: Use when the user wants to search, find, list, browse, or retrieve their Riverside content — productions, studios, projects, recordings, edits, exports, transcripts — by what was said in it, by its…
url: https://grok.com/marketplace/plugins/riversidefm/riverside
---
name: Setup
description: Use when installing or connecting Riverside on Claude Code, Grok Build, ChatGPT, or Codex; when authentication, 401, auth-loop, tool-not-found, account, or plan issues prevent tools from working; or when…
url: https://grok.com/marketplace/plugins/riversidefm/riverside
---
name: Social publishing
description: Use when the user wants to post, share, publish, upload, or schedule a Riverside clip to a connected social platform — YouTube, YouTube Shorts, TikTok, Instagram, Facebook, LinkedIn, or X (e.g.
url: https://grok.com/marketplace/plugins/riversidefm/riverside
---
name: Video editing
description: Use when the user wants to cut, trim, clean up, caption, lay out, crop, brand, add overlays, stock media or music to, or otherwise change the content of a Riverside edit, or to turn a raw recording…
url: https://grok.com/marketplace/plugins/riversidefm/riverside
---

### Roboflow

name: Roboflow API reference
description: Protocol-level facts for Roboflow REST and Inference APIs — URL patterns, auth, parameters, error codes, and SDK quick-start.
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow batch processing
description: Use when running a Roboflow Workflow over many images or videos with batch processing — Asset Library jobs (the platform stages workspace images for you) or staged jobs (you stage external…
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow cloud storage
description: Use when connecting cloud storage (AWS S3 / S3-compatible or Google Cloud Storage) to Roboflow to mirror images into a workspace — creating storage credentials, defining datasources (bucket-mirror…
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow custom weights upload
description: Use when uploading locally trained model weights (YOLO, RF-DETR, YOLO-NAS, PaliGemma, Florence-2) to Roboflow — the client-side Python SDK upload flow, safe API key handling, per-family packaging…
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow data management
description: Use when uploading images, labeling, organizing datasets, creating Roboflow projects (detection/segmentation/keypoint/classification), tags, splits, versions, or RoboQL search.
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow inference
description: Deployment option comparison (serverless, dedicated, self-hosted, batch) and Workflow execution patterns. For raw API URL patterns, auth, and request/response formats, see roboflow-api-reference.
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow plans and pricing
description: Use when answering questions about Roboflow plans, credit usage, or cost estimation; directs users to roboflow.com/pricing for current dollar amounts.
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow product navigation
description: Use when explaining where Roboflow features live in the app.roboflow.com web app, mapping intents like upload, annotate, train, deploy to specific page URLs.
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow training and evaluation
description: Use when training Roboflow models, diagnosing why a model underperforms, improving accuracy, or setting up a production feedback loop — covers architecture selection, model IDs, checkpoints, Model…
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---
name: Roboflow universe
description: Use when searching for or using public datasets/models on Roboflow Universe (universe.roboflow.com), the open repository of 1M+ computer vision datasets and 50K+ pre-trained models.
url: https://grok.com/marketplace/plugins/roboflow/roboflow
---

### Runlayer

name: MCP builder
description: Build production-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools.
url: https://grok.com/marketplace/plugins/runlayer/runlayer
---
name: MCP security audit
description: Audit MCP server configurations for security risks, shadow servers, and missing governance.
url: https://grok.com/marketplace/plugins/runlayer/runlayer
---
name: Plugin builder
description: Build Grok Build plugin scaffolds with optional Runlayer MCP integration.
url: https://grok.com/marketplace/plugins/runlayer/runlayer
---

### Runway

name: Runway media
description: Generate and edit images, video, music, speech, and sound effects with Runway MCP.
url: https://grok.com/marketplace/plugins/runway/runway
---
name: Runway workflows
description: Build, inspect, validate, and run Runway editor workflow graphs via MCP.
url: https://grok.com/marketplace/plugins/runway/runway
---

### Runway Dev

name: Runway dev
description: Use whenever you build, modify, or debug an application integration with Runway Dev: inspect the app, connect Dev MCP when useful, find current API contracts, integrate through the official SDK, and…
url: https://grok.com/marketplace/plugins/runway/runway-api
---
name: Runway dev setup
description: Use when the user installs or starts using Runway Dev, needs to sign in or create a Developer Portal account, connect Dev MCP, verify account/project access, or finish setup after a…
url: https://grok.com/marketplace/plugins/runway/runway-api
---
name: Runway dev models
description: Use when adding or maintaining a direct Runway Dev model endpoint in an application, including image, video, audio, or task handling.
url: https://grok.com/marketplace/plugins/runway/runway-api
---
name: Runway dev model routers
description: Use when an application should send image, video, or audio generation through a saved Runway Model Router configuration, or when the user asks to inspect or manage one.
url: https://grok.com/marketplace/plugins/runway/runway-api
---
name: Runway dev characters
description: Use when building or maintaining a Runway Characters integration, including avatar discovery or management, realtime Sessions, knowledge, and the call interface.
url: https://grok.com/marketplace/plugins/runway/runway-api
---
name: Runway dev recipes
description: Use when integrating a documented Runway Dev Recipe, choosing a prebuilt multi-step image or video workflow, or maintaining an existing Recipe call.
url: https://grok.com/marketplace/plugins/runway/runway-api
---
name: Runway dev workflows
description: Use when connecting an application to a published Runway app Workflow through the Dev API, or when maintaining an existing Workflow invocation.
url: https://grok.com/marketplace/plugins/runway/runway-api
---

### Sanity

name: Content experimentation best practices
description: Content experimentation and A/B testing guidance covering experiment design, hypotheses, metrics, sample size, statistical foundations, CMS-managed variants, and common analysis pitfalls.
url: https://grok.com/marketplace/plugins/sanity/sanity
---
name: Content modeling best practices
description: Structured content modeling guidance for schema design, content architecture, content reuse, references versus embedded objects, separation of concerns, and taxonomies across Sanity and other…
url: https://grok.com/marketplace/plugins/sanity/sanity
---
name: Sanity best practices
description: Sanity development best practices for schema design, GROQ queries, TypeGen, Visual Editing, images, Portable Text, Studio structure, localization, migrations, and framework integrations such as…
url: https://grok.com/marketplace/plugins/sanity/sanity
---
name: Seo aeo best practices
description: SEO and AEO best practices for metadata, Open Graph, sitemaps, robots.txt, hreflang, JSON-LD structured data, EEAT, and content optimized for search engines and AI answer surfaces.
url: https://grok.com/marketplace/plugins/sanity/sanity
---

### Scandit

name: Barcode capture android
description: Scandit Barcode Capture (`BarcodeCapture`) in native Android (Kotlin/Java) projects — the low-level, full-control single-barcode scanning mode (BarcodeCapture + DataCaptureView + overlay), without…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture capacitor
description: Capacitor — Scandit Barcode Capture (`BarcodeCapture`) in Capacitor (Ionic) hybrid apps via the Scandit Capacitor plugins (`ScanditCaptureCorePlugin`), the low-level, full-control single-barcode…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture cordova
description: Cordova — Scandit Barcode Capture (`BarcodeCapture`) in Apache Cordova hybrid apps via the `scandit-cordova-datacapture-*` plugins (global `window.Scandit`), the low-level, full-control…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture flutter
description: Scandit Barcode Capture (`BarcodeCapture`) in Flutter (Dart) projects — the low-level, full-control single-barcode scanning mode (BarcodeCapture + DataCaptureView + BarcodeCaptureOverlay), without…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture ios
description: Scandit Barcode Capture (`BarcodeCapture`) in native iOS (Swift) projects — the low-level, full-control single-barcode scanning mode (BarcodeCapture + DataCaptureView + overlay), without the…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture kmp
description: Scandit Barcode Capture (`BarcodeCapture`) in Kotlin Multiplatform (KMP) and Compose Multiplatform projects using Scandit's KMP SDK (`com.kmp.datacapture.*` imports) — the low-level, full-control…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture net android
description: Scandit BarcodeCapture in .NET for Android projects (`net*-android` target framework, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — for MAUI apps use barcode-capture-net-maui) — the low-level,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture net ios
description: Scandit BarcodeCapture in .NET for iOS projects (`net*-ios` target framework, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — for MAUI apps use barcode-capture-net-maui) — the low-level, full-control…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture net maui
description: Scandit BarcodeCapture in .NET MAUI projects (`<UseMaui>true</UseMaui>`, `Scandit.DataCapture.Barcode.Maui` NuGet) — the low-level, full-control barcode scanning mode with your own…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture rn
description: Scandit Barcode Capture (`BarcodeCapture`) in React Native projects — the low-level, full-control single-barcode scanning mode (BarcodeCapture + DataCaptureView + BarcodeCaptureOverlay), without the…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode capture web
description: Scandit Barcode Capture (`BarcodeCapture`) in web/browser (TypeScript/JavaScript) projects — the low-level, full-control single-barcode scanning mode (BarcodeCapture + DataCaptureView + overlay),…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Barcode selection kmp
description: Barcode Selection (BarcodeSelection) in Kotlin Multiplatform (KMP) projects — com.scandit.datacapture.kmp Maven artifacts, com.kmp.datacapture.barcode.selection imports.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Data capture SDK
description: Use when a user mentions Scandit, data capture SDK, barcode scanning products, smart data capture, choosing a scanning product, comparing scanning features, supported barcode symbologies, system…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id bolt
description: Scandit ID Bolt in web projects (`@scandit/web-id-bolt`) — the hosted, drop-in identity-document scanning pop-up (passports, driver's licenses, ID cards) with built-in handover to the user's phone,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture android
description: Scandit ID Capture (`IdCapture`) in native Android (Kotlin or Java) projects — scanning passports, driver's licenses, ID cards, residence permits, health-insurance cards, visas via MRZ, VIZ, PDF417…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture capacitor
description: Scandit ID Capture (`IdCapture`) in Capacitor projects — scanning passports, driver's licenses, ID cards, residence permits, visas via MRZ, VIZ, barcode, or mobile documents.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture cordova
description: Scandit ID Capture (`IdCapture`) in Cordova / PhoneGap projects (`scandit-cordova-datacapture-id`) — scanning passports, driver's licenses, ID cards, residence permits, visas via MRZ, VIZ, barcode,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture flutter
description: Scandit ID Capture (`IdCapture`) in Flutter projects — scanning passports, driver's licenses, ID cards, residence permits, visas via MRZ, VIZ, barcode, or mobile documents.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture ios
description: Scandit ID Capture (`IdCapture`) in native iOS Swift projects (UIKit or SwiftUI) — scanning passports, driver's licenses, ID cards, residence permits, health-insurance cards, visas via MRZ, VIZ,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture kmp
description: Scandit ID Capture (`IdCapture`) in Kotlin Multiplatform (KMP) / Compose Multiplatform projects (`com.kmp.datacapture.id.*`, shared commonMain targeting Android + iOS) — scanning passports, driver's…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture net android
description: Scandit ID Capture (`IdCapture`) in .NET for Android projects (`net*-android` target framework, `Scandit.DataCapture.IdCapture` NuGet, C#) — scanning passports, driver's licenses, ID cards, residence…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture net ios
description: Scandit ID Capture (`IdCapture`) in .NET for iOS projects (`net*-ios` target framework, `Scandit.DataCapture.IdCapture` NuGet, C#) — scanning passports, driver's licenses, ID cards, residence…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture net maui
description: Scandit ID Capture (`IdCapture`) in .NET MAUI projects (`<UseMaui>true</UseMaui>`, `Scandit.DataCapture.IdCapture` NuGet) — scanning passports, driver's licenses, ID cards, residence permits, visas…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture rn
description: Scandit ID Capture (`IdCapture`) in React Native projects — scanning passports, driver's licenses, ID cards, residence permits, visas via MRZ, VIZ, barcode, or mobile documents.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Id capture web
description: Scandit ID Capture in web/browser projects (`@scandit/web-datacapture-id`) — scanning passports, driver's licenses, ID cards, residence permits, visas via MRZ, VIZ, PDF417 barcode, or mobile…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture android
description: Smart Label Capture (Scandit `LabelCapture`) in native Android projects — extracting multiple fields (price, expiry date, serial or lot number, weight) from a label in one scan, using barcode fields…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture capacitor
description: Smart Label Capture (Scandit `LabelCapture`) in Capacitor projects — extracting multiple fields (price, expiry date, serial or lot number, weight) from a label in one scan, using barcode fields plus…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture cordova
description: Smart Label Capture (Scandit `LabelCapture`) in Cordova / PhoneGap projects — extracting multiple fields (price, expiry date, serial or lot number, weight) from a label in one scan, using barcode…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture flutter
description: Smart Label Capture (Scandit `LabelCapture`) in Flutter projects — extracting multiple fields (price, expiry date, serial or lot number, weight) from a label in one scan, using barcode fields plus…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture ios
description: Smart Label Capture (Scandit `LabelCapture`) in native iOS projects — extracting multiple fields (price, expiry date, serial or lot number, weight) from a label in one scan, using barcode fields plus…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture kmp
description: Smart Label Capture (Scandit `LabelCapture`) in Kotlin Multiplatform (KMP) / Compose Multiplatform projects (`com.kmp.datacapture.label.*`, shared commonMain consumed by Android and iOS) — extracting…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture net android
description: Smart Label Capture (Scandit `LabelCapture`) in .NET for Android projects (`net*-android` target framework, `Scandit.DataCapture.Label` NuGet, C#) — extracting multiple fields (price, expiry date,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture net ios
description: Smart Label Capture (Scandit `LabelCapture`) in .NET for iOS projects (`net*-ios` target framework, `Scandit.DataCapture.Label` NuGet, C#) — extracting multiple fields (price, expiry date, serial or…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture net maui
description: Smart Label Capture (Scandit `LabelCapture`) in .NET MAUI projects (`<UseMaui>true</UseMaui>`, `Scandit.DataCapture.Label` NuGet) — extracting multiple fields (price, expiry date, serial or lot…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture rn
description: Smart Label Capture (Scandit `LabelCapture`) in React Native projects — extracting multiple fields (price, expiry date, serial or lot number, weight) from a label in one scan, using barcode fields…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Label capture web
description: Smart Label Capture (Scandit `LabelCapture`) in web/browser (TypeScript/JavaScript) projects — extracting multiple fields (price, expiry date, serial or lot number, weight) from a label in one scan,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar android
description: MatrixScan AR (Barcode AR, BarcodeAr) — scanning multiple barcodes at once with AR highlights and annotations over tracked barcodes in Android (Kotlin/Java) projects.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar annotation ios
description: MatrixScan AR annotations in native iOS Swift projects (UIKit/SwiftUI — Swift only, not C#/.NET) — info annotations, popovers, status icons, and responsive annotations attached to tracked barcodes.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar capacitor
description: Capacitor MatrixScan AR (Barcode AR, BarcodeAr) — scanning multiple barcodes at once with AR highlights and annotations, BarcodeArView attached to a DOM element, in Capacitor iOS/Android apps (not…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar cordova
description: Cordova MatrixScan AR (Barcode AR, BarcodeAr) via the scandit-cordova-datacapture-* plugins — scanning multiple barcodes at once with AR highlights and annotations (info annotations, popovers, status…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar flutter
description: MatrixScan AR (Barcode AR, BarcodeAr) in Flutter projects (scandit_flutter_datacapture_barcode_ar) — scanning multiple barcodes at once with AR highlights and annotations over tracked barcodes.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar highlight ios
description: MatrixScan AR highlights in iOS projects (Swift, UIKit/SwiftUI) — the shapes drawn over tracked barcodes.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar ios
description: MatrixScan AR scanning pipeline in iOS projects (Swift, UIKit/SwiftUI) — BarcodeAr mode and settings, BarcodeArView, listener, feedback, camera and controls, plus migration from MatrixScan Batch…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar kmp
description: MatrixScan AR (Barcode AR, BarcodeAr, Scandit KMP) in Kotlin Multiplatform (KMP) projects (`com.scandit.datacapture.kmp` packages, `com.kmp.datacapture.*` imports) — scanning multiple barcodes at…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar net android
description: MatrixScan AR (Barcode AR, BarcodeAr) in .NET for Android projects (`net*-android` TFM, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — MAUI apps use matrixscan-ar-net-maui) — scanning multiple…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar net ios
description: MatrixScan AR (Barcode AR, BarcodeAr) in .NET for iOS projects (`net*-ios` TFM, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — MAUI apps use matrixscan-ar-net-maui) — scanning multiple barcodes at…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar net maui
description: MatrixScan AR (Barcode AR, BarcodeAr) in .NET MAUI projects (`Scandit.DataCapture.Barcode.Maui` NuGet, XAML BarcodeArView) — scanning multiple barcodes at once with AR highlights and annotations.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar rn
description: MatrixScan AR (Barcode AR, BarcodeAr) in React Native projects — scanning multiple barcodes at once with AR overlays, highlights, and annotations on tracked barcodes.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan ar web
description: MatrixScan AR (Barcode AR, BarcodeAr) in web/browser (TypeScript/JavaScript) projects (@scandit/web-datacapture-barcode) — scanning multiple barcodes at once with AR overlays, highlights, and…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch android
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) — tracking and scanning multiple barcodes at once in Android (Kotlin/Java) projects.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch capacitor
description: Capacitor MatrixScan Batch (scandit-capacitor-datacapture-barcode) — MatrixScan, BarcodeBatch, legacy BarcodeTracking — tracking and scanning multiple barcodes at once with basic/advanced AR overlays…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch cordova
description: Cordova MatrixScan Batch (scandit-cordova-datacapture-* plugins) — MatrixScan, BarcodeBatch, legacy BarcodeTracking — tracking and scanning multiple barcodes at once with basic/advanced AR overlays.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch flutter
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) in Flutter projects (scandit_flutter_datacapture_barcode_batch) — tracking and scanning multiple barcodes at once.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch ios
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) — tracking and scanning multiple barcodes at once in iOS (Swift, UIKit/SwiftUI) projects.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch kmp
description: MatrixScan Batch (MatrixScan, BarcodeBatch, Scandit KMP) in Kotlin Multiplatform (KMP) projects (`com.scandit.datacapture.kmp` packages, `com.kmp.datacapture.*` imports) — tracking and scanning…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch net android
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) in .NET for Android projects (`net*-android` TFM, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — MAUI apps use…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch net ios
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) in .NET for iOS projects (`net*-ios` TFM, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — MAUI apps use matrixscan-batch-net-maui)…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch net maui
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) in .NET MAUI projects (`Scandit.DataCapture.Barcode.Maui` NuGet, XAML DataCaptureView) — tracking and scanning multiple barcodes at…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch rn
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) in React Native projects — tracking and scanning multiple barcodes at once.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan batch web
description: MatrixScan Batch (MatrixScan, BarcodeBatch, legacy BarcodeTracking) in web/browser (TypeScript/JavaScript) projects (@scandit/web-datacapture-barcode) — tracking and scanning multiple barcodes at…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count android
description: MatrixScan Count (BarcodeCount) in native Android projects (Kotlin/Java, `com.scandit.datacapture:barcode`) — counting and receiving barcodes in bulk with the BarcodeCountView UI in an Activity or…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count capacitor
description: Capacitor MatrixScan Count (BarcodeCount) — plugin scandit-capacitor-datacapture-barcode.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count cordova
description: Cordova MatrixScan Count (BarcodeCount) — plugin scandit-cordova-datacapture-barcode.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count flutter
description: MatrixScan Count (BarcodeCount) in Flutter projects — scandit_flutter_datacapture_barcode_count package.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count ios
description: MatrixScan Count (BarcodeCount) in native iOS projects (Swift/Objective-C, ScanditBarcodeCapture) — counting and receiving barcodes in bulk with the BarcodeCountView UI in UIKit or SwiftUI, scanning…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count kmp
description: MatrixScan Count (BarcodeCount) in Kotlin Multiplatform (KMP) projects — com.scandit.datacapture.kmp:* Maven artifacts (Scandit/datacapture-kmp-spm on iOS), com.kmp.datacapture.barcode.count imports.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count net android
description: MatrixScan Count (BarcodeCount) in .NET for Android projects (net*-android, Scandit.DataCapture.Barcode NuGet, non-MAUI) — counting/receiving barcodes in bulk with BarcodeCountView, capture/receiving…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count net ios
description: MatrixScan Count (BarcodeCount) in .NET for iOS projects (net*-ios, Scandit.DataCapture.Barcode NuGet, non-MAUI) — counting/receiving barcodes in bulk with BarcodeCountView in a UIViewController,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count net maui
description: MatrixScan Count (BarcodeCount) in .NET MAUI projects (<UseMaui>true</UseMaui>, Scandit.DataCapture.Barcode.Maui NuGet) — counting/receiving workflows with the BarcodeCountView XAML control and…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan count rn
description: MatrixScan Count (BarcodeCount) in React Native projects — scandit-react-native-datacapture-barcode package.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan find kmp
description: MatrixScan Find (BarcodeFind) in Kotlin Multiplatform (KMP) projects — com.scandit.datacapture.kmp Maven artifacts, com.kmp.datacapture.barcode.find imports.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan pick ios
description: MatrixScan Pick (BarcodePick) in native iOS projects (Swift, ScanditBarcodeCapture) — pick/put verification workflows where the app confirms each item picked, with BarcodePickView, product provider,…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Matrixscan pick kmp
description: MatrixScan Pick (BarcodePick) in Kotlin Multiplatform (KMP) projects — com.scandit.datacapture.kmp Maven artifacts, com.kmp.datacapture.barcode.pick imports.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Parser kmp
description: Scandit Parser in Kotlin Multiplatform (KMP) projects — com.scandit.datacapture.kmp:parser artifact, com.kmp.datacapture.parser imports.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Scandit linux SDK
description: Scandit Linux SDK (C/C++ API and Python bindings, x86_64/arm64): barcode scanning from images, V4L2 cameras or your own frames (OpenCV, GStreamer), MatrixScan tracking, parser, barcode generator.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Scandit xamarin to net migration
description: Migrate the Scandit Data Capture SDK integration after a Xamarin app is already on the .NET stack (.NET for Android, .NET for iOS, or .NET MAUI) — e.g.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan android
description: SparkScan single-barcode scanning with the pre-built scanning UI in native Android (Kotlin/Java) projects.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan capacitor
description: Capacitor — SparkScan single-barcode scanning with the pre-built scanning UI in Capacitor (Ionic) hybrid mobile apps via the Scandit Capacitor plugins (`ScanditCaptureCorePlugin`), not the…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan cordova
description: Cordova — SparkScan single-barcode scanning with the pre-built scanning UI in Apache Cordova hybrid apps via the `scandit-cordova-datacapture-*` plugins (global `window.Scandit`), not the…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan flutter
description: SparkScan single-barcode scanning with the pre-built scanning UI (`SparkScanView` widget) in Flutter (Dart) projects.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan ios
description: SparkScan single-barcode scanning with the pre-built scanning UI in native iOS (Swift) projects.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan kmp
description: SparkScan single-barcode scanning with the pre-built scanning UI in Kotlin Multiplatform (KMP) and Compose Multiplatform projects using Scandit's KMP SDK (`com.kmp.datacapture.*` imports).
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan net android
description: SparkScan single-barcode scanning with the pre-built `SparkScanView` UI in .NET for Android projects (`net*-android` target framework, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — for MAUI apps…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan net ios
description: SparkScan single-barcode scanning with the pre-built `SparkScanView` UI in .NET for iOS projects (`net*-ios` target framework, `Scandit.DataCapture.Barcode` NuGet, non-MAUI — for MAUI apps use…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan net maui
description: SparkScan single-barcode scanning with the pre-built `SparkScanView` UI in .NET MAUI projects (`<UseMaui>true</UseMaui>`, `Scandit.DataCapture.Barcode.Maui` NuGet) — for non-MAUI .NET projects use…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan rn
description: SparkScan single-barcode scanning with the pre-built scanning UI (`SparkScanView` component) in React Native projects.
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---
name: Sparkscan web
description: SparkScan single-barcode scanning with the pre-built scanning UI (floating trigger button, `<spark-scan-view>`) in web/browser projects (`@scandit/web-datacapture-barcode`), including…
url: https://grok.com/marketplace/plugins/scandit/scandit-sdk
---

### SCX AI

name: Scx AI assistant
description: Use when the user wants to generate text or code using SCX.ai — Australia's sovereign AI platform.
url: https://grok.com/marketplace/plugins/scx-ai/scx-mcp-server
---

### ScyllaDB

name: Scylladb cloud setup
description: Guide users through connecting to a ScyllaDB Cloud cluster.
url: https://grok.com/marketplace/plugins/scylla-db/scylladb
---
name: Scylladb data modeling
description: ScyllaDB CQL data modeling patterns and anti-patterns.
url: https://grok.com/marketplace/plugins/scylla-db/scylladb
---
name: Scylladb vector search
description: Guides ScyllaDB Cloud users through implementing and optimizing Vector Search for semantic similarity, RAG, and similar use cases.
url: https://grok.com/marketplace/plugins/scylla-db/scylladb
---

### Semgrep

name: Setup semgrep plugin
description: Set up the Semgrep plugin by installing Semgrep, authenticating, and verifying compatibility
url: https://grok.com/marketplace/plugins/semgrep/semgrep-plugin
---

### SenseLab

name: Senselab learning
description: Guide for making learning continuous with SenseLab — how to recall by meaning, what is worth saving, cost-conscious patterns, session lifecycle, reinforcing knowledge with outcomes, and collaborating…
url: https://grok.com/marketplace/plugins/senselab/senselab
---

### shadcn/ui

name: Shadcn
description: Manages shadcn components and projects — adding, searching, fixing, debugging, styling, and composing UI.
url: https://grok.com/marketplace/plugins/shadcn/shadcn
---

### Shop

name: Shop
description: Finds products and manages carts, checkout, purchases, and Shop orders.
url: https://grok.com/marketplace/plugins/shopify/shop
---

### Shopify

name: Shopify
description: Build anything on Shopify.
url: https://grok.com/marketplace/plugins/shopify/shopify-plugin
---
name: Ucp
description: Use when the user wants to use the UCP CLI to find, compare, buy, or track products from online merchants, or to set up and troubleshoot the local UCP profile required for merchant-scoped operations.
url: https://grok.com/marketplace/plugins/shopify/shopify-plugin
---

### SideShift

name: Sideshift operations
description: Use when the user wants to inspect or operate a SideShift company, including UGC campaigns, creators, recruiting, applications, jobs, contracts, posts, analytics, messaging, invoices, payouts,…
url: https://grok.com/marketplace/plugins/sideshift/sideshift
---
name: Sideshift setup
description: Use when the user needs to install, authorize, troubleshoot, or verify the SideShift MCP connection in ChatGPT, Codex, Claude, Grok Build, or another MCP-compatible host.
url: https://grok.com/marketplace/plugins/sideshift/sideshift
---

### Sinch

name: Sinch 10dlc
description: Registers US 10DLC brands and campaigns with Sinch for A2P SMS messaging.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch authentication
description: Configures Sinch API credentials and authentication.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch CLI
description: Terminal commands for the Sinch CLI (`sinch`, npm `@sinch/cli`).
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch conversation API
description: Sends and receives omnichannel messages via the Sinch Conversation API across SMS, MMS, RCS, WhatsApp, Viber, Facebook Messenger, Instagram, Telegram, KakaoTalk, LINE, and WeChat.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch elastic sip trunking
description: Provisions SIP trunks, endpoints, ACLs, credential lists, and phone numbers via the Sinch Elastic SIP Trunking REST API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch fax API
description: Send and receive faxes programmatically with Sinch Fax API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch functions
description: Sinch Functions, the beta serverless platform for voice, SMS and conversation apps.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch functions dotnet
description: Write C#/.NET Sinch Functions with the `Sinch.Functions.Runtime` NuGet package.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch functions node
description: Write Node.js/TypeScript Sinch Functions with `@sinch/functions-runtime`.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch imported numbers hosting orders
description: Import, host, qualify, and text-enable phone numbers for Sinch SMS using the Imported Numbers and Hosting Orders API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch in app calling
description: Integrate Sinch In-App Voice and Video SDK for real-time calling in Android, iOS, or JavaScript apps.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch mailgun
description: Sends, receives, and tracks email via the Mailgun (Sinch) API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch mailgun inspect
description: Checks email quality before sending via Mailgun Inspect API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch mailgun optimize
description: Monitors email deliverability via Mailgun Optimize (InboxReady) API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch mailgun validate
description: Build with Mailgun Validate API for email verification and list hygiene.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch mms
description: Sends MMS multimedia messages (images, video, audio, PDFs, vCards) via the MMS channel of the Sinch Conversation API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch number lookup API
description: Looks up phone number details via Sinch Number Lookup API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch number order API
description: Guides the multi-step Number Order workflow for purchasing phone numbers with KYC compliance via the Sinch Numbers API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch numbers API
description: Search, rent, manage, and release phone numbers with the Sinch Numbers API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch porting API
description: Port phone numbers from other carriers into Sinch with the Porting API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch provisioning API
description: Provisions and manages channel resources for Conversation API projects, including WhatsApp accounts/senders/templates, RCS senders, KakaoTalk senders/templates, webhooks, and bundles.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch rcs
description: Sends RCS (Rich Communication Services) messages via the RCS channel of the Sinch Conversation API — rich cards, carousels, suggested replies and actions, media, location, and calendar actions, with…
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch sdks
description: Sinch SDK installation and client initialization for Node.js, Python, Java, and .NET.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch sms
description: Sends and receives SMS text messages via the SMS channel of the Sinch Conversation API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch verification API
description: Verify phone numbers via SMS, Flashcall, Phone Call, Data (seamless carrier-level), or WhatsApp with Sinch Verification API.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch voice API
description: Build voice apps with the Sinch Voice API v1.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch voice API v2
description: Build programmable calling with the Sinch Voice API v2 (public preview).
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---
name: Sinch whatsapp
description: Sends WhatsApp Business messages via the WhatsApp channel of the Sinch Conversation API — text, media, interactive, and Meta-approved template messages.
url: https://grok.com/marketplace/plugins/sinch/sinch-cursor-plugin
---

### Slash

name: Slash
description: Work with a Slash business account through the Slash MCP - balances, transactions, invoices, bills, contacts, recipients and transfers.
url: https://grok.com/marketplace/plugins/slash/slash
---

### Slides.com

name: Slides authoring
description: Create, refine, and understand presentations using Slides.com.
url: https://grok.com/marketplace/plugins/slides.com/slides
---

### snowflake

name: Snowflake MCP setup
description: Guide for setting up and connecting to a Snowflake-managed MCP server from Grok Build using Programmatic Access Tokens (PAT)
url: https://grok.com/marketplace/plugins/snowflake/snowflake
---

### snowflake-cortex-code

name: Cortex router
description: Auto-routing skill loaded by the prompt filter hook. Routes Snowflake-related operations to Cortex Code CLI. Not for direct invocation — use $cortex-run instead.
url: https://grok.com/marketplace/plugins/snowflake/snowflake-cortex-code
---
name: Cortex run
description: ONLY load this skill when the user explicitly types $cortex-run or /cortex-run.
url: https://grok.com/marketplace/plugins/snowflake/snowflake-cortex-code
---
name: Cortex setup
description: Install Snowflake CLI and Cortex Code CLI.
url: https://grok.com/marketplace/plugins/snowflake/snowflake-cortex-code
---

### Snyk

name: Secure dependency health check
description: Helps choose secure, healthy open-source packages by evaluating vulnerability status, maintenance health, popularity, community, and security posture.
url: https://grok.com/marketplace/plugins/snyk/snyk-secure-development
---

### Snyk API & Web

name: Saw API target configuration
description: Configure Snyk API & Web API targets.
url: https://grok.com/marketplace/plugins/snyk/snyk-api-web
---
name: Saw web target configuration
description: DEFAULT skill for creating Snyk API & Web targets.
url: https://grok.com/marketplace/plugins/snyk/snyk-api-web
---

### SonarQube

name: Sonar analyze
description: Analyze a file for quality and security issues using SonarQube
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar coverage
description: Find files with low test coverage and inspect uncovered lines in a SonarQube project (project key optional when MCP integration already defines the default project)
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar dependency risks
description: Search for software composition analysis (SCA) dependency risks in a SonarQube project (project key optional when MCP integration already defines the default project)
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar duplication
description: Find files with code duplications in a SonarQube project and inspect duplication blocks for a file (project key optional when MCP integration already defines the default project)
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar fix issue
description: Fix a specific SonarQube issue in code by rule key and location
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar integrate
description: Installs sonarqube-cli if not already installed, authenticates, and integrates SonarQube with the current agent (installs analysis hooks & SonarQube MCP Server).
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar list issues
description: Search and filter SonarQube issues for a project, branch, or pull request via sonarqube-cli (`-p` is always required on the CLI; resolve the key from user arguments or sonar-project.properties)
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar list projects
description: List SonarQube projects accessible to the current user
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar quality gate
description: Show SonarQube quality gate status for a project — pass/fail and each condition (metric key, threshold, actual value), plus worst-offender breakdowns.
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---
name: Sonar triage dependency risks
description: Triage SonarQube SCA dependency risks by CVE reachability, prepare safe UI writeups, and optionally bundle confirmed package fixes.
url: https://grok.com/marketplace/plugins/sonarsource/sonarqube
---

### Sonatype

name: Audit dependencies
description: Comprehensive security audit of all project dependencies. Scans package manifests and reports vulnerabilities, license issues, and quality concerns prioritized by severity.
url: https://grok.com/marketplace/plugins/sonatype/sonatype-cursor-plugin
---
name: Check dependency
description: Analyze a dependency for vulnerabilities, license issues, and quality metrics using Sonatype Guide.
url: https://grok.com/marketplace/plugins/sonatype/sonatype-cursor-plugin
---
name: Find safer version
description: Find recommended replacement versions for a dependency ranked by Developer Trust Score. Use when upgrading dependencies or looking for more secure alternatives.
url: https://grok.com/marketplace/plugins/sonatype/sonatype-cursor-plugin
---

### Sourcegraph

name: Searching sourcegraph
description: Use when the user needs to search or navigate code with Sourcegraph MCP tools.
url: https://grok.com/marketplace/plugins/sourcegraph/sourcegraph-cursor-plugin
---

### Spacefast

name: Apply design system
description: Apply a Spacefast team's saved design system to a new build or an explicitly requested source edit. Use its standards and brand assets in the real project, then verify the result.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Build website
description: Create and publish a new Spacefast website from a brief, such as a landing page, portfolio, report, or dashboard. Use when the user wants a new site. For an existing Space, use edit-space.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Custom domain
description: Find, check, and register domains through Spacefast forms.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Edit space
description: Change the content, design, or source files of an existing Spacefast Space and apply visual review notes. Use for page text, styles, layout, or file edits. Do not use for unrelated local editing.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Fix deployment
description: Diagnose a failed Spacefast build, publish, or live page.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Import design system
description: Save branding, design tokens, component standards, writing guidelines, and asset references from user-provided material into a Spacefast team's design system.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Moderate show and tell
description: Review Show & Tell submissions as an authorized moderator. Edit, approve, decline, or unlist entries.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Setup
description: Check the Spacefast connection and continue the user's task. Ask one short question when they have not said what they want to do.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Share space
description: Change who can access a Spacefast Space or path. Use to make it public, keep it private, invite specific people, or create or revoke a share link. Publishing content is a separate task.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Show and tell
description: Submit a public Space to Show & Tell, read feedback, withdraw an entry, or browse approved work.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Spacefast
description: Publish an existing website, app, report, or other artifact to Spacefast and verify its live link.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Update design
description: Bring a named existing Spacefast Space or linked project into alignment with the team's current saved design system.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---
name: Verify design system
description: Check a Spacefast source build or preview against its saved team design system, including visual and editorial results. Report deviations and fix them when the task includes corrections.
url: https://grok.com/marketplace/plugins/automattic/spacefast
---

### Speko

name: Speko
description: Use Speko to turn text into speech, transcribe audio, and pick the model for each leg of a voice pipeline from measured benchmarks instead of a hardcoded vendor.
url: https://grok.com/marketplace/plugins/speko/speko
---
name: Speko calls
description: Place and follow AI phone calls through Speko.
url: https://grok.com/marketplace/plugins/speko/speko
---
name: Speko receptionist
description: Set up an AI phone receptionist through Speko that answers incoming calls for a small business.
url: https://grok.com/marketplace/plugins/speko/speko
---

### Streamline Icons

name: Streamline expert
description: Act as Streamline's Expert design-system assistant — recommend Streamline icon families and sets (Core, Ultimate, Sharp, Flex, Plump, Nova, Material, and more), find specific icons and illustrations,…
url: https://grok.com/marketplace/plugins/streamline-design/streamline-icons
---

### Stripe

name: Connect recommend
description: Use this skill when the user asks about Stripe Connect configuration, charge patterns, Dashboard access, or how to get started with Connect, is building a marketplace, platform, multi-vendor store,…
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Connect required verification information
description: Use this skill when the user asks what information a Stripe Connect connected account must provide for verification, onboarding, KYC, or account requirements; when they need to compare requirements…
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Metronome
description: Guides Metronome usage-based billing integration decisions — event ingestion (single and batch, idempotency, billable metrics), contract design (rate cards, overrides, dimensional pricing, products),…
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe apps
description: Build, modify, or review Stripe Apps and extensions using the relevant documentation and reference guides.
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe best practices
description: Guides Stripe integration decisions across development and test environment planning (separate sandboxes vs the shared test mode sandbox), API selection (Checkout Sessions vs PaymentIntents), Connect…
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe bfcm dashboard
description: Builds a Black Friday and Cyber Monday (BFCM) season dashboard of payments, customers, and recurring revenue from the connected Stripe MCP account, as a hosted dashboard or artifact where the agent's…
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe directory
description: Identifies external providers, merchants, nonprofits, platforms, APIs, and software services, and resolves the documented way to engage them — to pay, donate, subscribe, book, provision, or integrate…
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe docs
description: Use when the user or agent needs to read, search, or look up Stripe documentation or API reference. Prefer this over curl or WebFetch for any docs.stripe.com content. Use to fetch gated documentation.
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe implementation planner
description: Plans Stripe product selection and integration architecture for an initial Stripe setup or a material expansion of an existing setup.
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe pay
description: Helps users send funds to another Stripe business, transfer money to a Stripe Profile handle or network ID, or ask whether an agent can pay a Stripe business.
url: https://grok.com/marketplace/plugins/stripe/stripe
---
name: Stripe projects
description: Use when the user wants to provision infrastructure or third-party services using Stripe Projects.
url: https://grok.com/marketplace/plugins/stripe/stripe
---

### Subtext

name: Sightmap authoring
description: Use when building or maintaining a sightmap corpus — defining components, authoring .sightmap/ YAML, seeding from a live site or the codebase, running snapshot/coverage/validate/lint, or diagnosing…
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Sightmap browser
description: Use when driving a live browser session with a sightmap — starting or navigating a Chrome session, taking annotated component snapshots to read page state, and interacting with elements by component…
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext privacy
description: Privacy rule management — detect PII in sessions and manage element-block, URL, and network privacy rules.
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext review
description: Review a completed Subtext session and produce a structured summary.
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext session
description: Session replay tools for analyzing Fullstory session recordings. Sparse API catalog — tools are self-describing.
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext setup plugin
description: Install the Subtext plugin and verify the MCP server is connected. Authenticates via OAuth or API key.
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext shared
description: Foundation skill for the Subtext plugin. MCP tool conventions and security rules. Read this when any skill lists it in PREREQUISITE.
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext sightmap
description: Connect a project's .sightmap/ corpus to Subtext session review — maintain it with the bundled sightmap skills and upload its definitions into review tools so snapshots come back with semantic…
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext telemetry
description: Workflow telemetry logging — record AI-reported workflow milestones (currently the onboarding flow) for funnel analysis.
url: https://grok.com/marketplace/plugins/subtext/subtext
---
name: Subtext using subtext
description: Overview of the Subtext plugin — when to reach for session review vs privacy tools. Read to orient before reviewing a Fullstory session or managing privacy rules.
url: https://grok.com/marketplace/plugins/subtext/subtext
---

### Supabase

name: Supabase
description: Use when doing ANY task involving Supabase.
url: https://grok.com/marketplace/plugins/supabase/supabase
---
name: Supabase postgres best practices
description: Postgres best practices maintained by Supabase, for Postgres running anywhere.
url: https://grok.com/marketplace/plugins/supabase/supabase
---

### Superagent

name: Superagent
description: Set up Superagent Context Guardrails at coding-agent tool boundaries, configure and safely use the remote MCP server, and manage signed webhooks for findings, security reports, Contributor Trust, and…
url: https://grok.com/marketplace/plugins/superagent/superagent
---

### Superdesign

name: Superdesign
description: Design or redesign frontend UI, presentations, and graphics on the Superdesign canvas with a choice of leading AI models.
url: https://grok.com/marketplace/plugins/superdesign/superdesign
---

### Superhuman Mail

name: Batch draft writer
description: Drafts multiple email replies or follow-ups in batch using the Superhuman Mail MCP server — processing your inbox in bulk rather than one email at a time.
url: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail
---
name: Deal tracker
description: Builds a relationship or deal summary using the Superhuman Mail MCP server — pulling together all email history, read receipts, and calendar interactions with a specific person or company to act as a…
url: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail
---
name: Eod wrapup
description: Generates an end-of-day wrap-up using the Superhuman Mail MCP server — identifies open loops, unanswered emails, and action items from your day so you can leave work with a clear head.
url: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail
---
name: Meeting scheduler
description: Handles end-to-end meeting scheduling using the Superhuman Mail MCP server — from finding available times to sending the invite or proposing times via email.
url: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail
---
name: Morning briefing
description: Generates a morning briefing that triages your inbox and previews your day using the Superhuman Mail MCP server — acting as an AI chief of staff.
url: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail
---
name: Superhuman mail
description: Use Superhuman Mail MCP for email and calendar workflows such as searching inboxes, reading threads, drafting or sending mail, managing labels, checking read statuses, finding availability, and…
url: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail
---
name: Welcome to superhuman mail
description: Welcome and onboard a new user to Superhuman Mail MCP.
url: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail
---

### SuperMe

name: Ask how others handle this
description: Use whenever the user asks what to do, how to handle something, whether to do it, or how others have handled it in their business, work or career, even a casual 'what do you think', 'should I', 'how…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Choose what to build
description: Use when the user is prioritizing features or a roadmap, even a casual 'what should we build next', '40 feature requests, how do I prioritize' or 'customer wants a custom feature, build it' — instead…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Evaluate metrics
description: Use when the user asks whether a number or test result is good or real, even a casual 'is 40% retention good for B2B', 'is this A/B result real' or 'what retention should we aim for' — instead of…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Fundraise
description: Use when the user asks whether, when or how to raise money, even a casual 'should I raise now or wait', 'how much should we raise at seed', 'SAFE or priced round' or 'how do I find angels' — instead…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Get customers
description: Use when the user asks how to get customers, launch or grow, even a casual 'how do I get my first 10 customers', 'which channel should we test first' or 'nobody replies to my cold emails' — instead…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Hire someone
description: Use when the user is hiring, even a casual 'what do I look for in a first salesperson', 'interview questions for a senior PM', 'two finalists, can't decide' or 'contractor or full-time' — instead of…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Review doc
description: Use whenever the user asks to review, critique, give feedback on or improve a doc, deck, memo, plan, proposal, pitch or spec for their work, including a plain "review this", instead of reviewing it…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Set pricing
description: Use when the user asks how to price or package what they sell, even a casual 'how should I price this', 'is $49/month too much', 'per seat or usage-based' or 'should we charge separately or bundle…
url: https://grok.com/marketplace/plugins/superme/superme
---
name: Validate an idea
description: Use when the user wonders whether an idea is worth building or whether anyone wants it, even a casual 'would anyone pay for this', 'validate this before I build it' or 'is this idea any good' —…
url: https://grok.com/marketplace/plugins/superme/superme
---

### Supermemory

name: Memory init
description: Deep codebase exploration to initialize project memory. Use when starting work on a new project or when user asks to "index" or "learn" the codebase.
url: https://grok.com/marketplace/plugins/supermemory/cursor-supermemory
---
name: Memory save
description: Save important information to persistent memory. Use when user explicitly asks to remember something, or when you've solved a significant problem worth preserving.
url: https://grok.com/marketplace/plugins/supermemory/cursor-supermemory
---
name: Memory search
description: Search persistent memory for relevant information from past coding sessions.
url: https://grok.com/marketplace/plugins/supermemory/cursor-supermemory
---

### Superpowers

name: Brainstorming
description: You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. Explores user intent, requirements and design before implementation.
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Dispatching parallel agents
description: Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Executing plans
description: Use when you have a written implementation plan to execute in a separate session with review checkpoints
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Finishing a development branch
description: Use when implementation is complete, all tests pass, and you need to decide how to integrate the work - guides completion of development work by presenting structured options for merge, PR, or cleanup
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Receiving code review
description: Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not…
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Requesting code review
description: Use when completing tasks, implementing major features, or before merging to verify work meets requirements
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Subagent driven development
description: Use when executing implementation plans with independent tasks in the current session
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Systematic debugging
description: Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Test driven development
description: Use when implementing any feature or bugfix, before writing implementation code
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Using git worktrees
description: Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Using superpowers
description: Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Verification before completion
description: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims;…
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Writing plans
description: Use when you have a spec or requirements for a multi-step task, before touching code
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---
name: Writing skills
description: Use when creating new skills, editing existing skills, or verifying skills work before deployment
url: https://grok.com/marketplace/plugins/superpowers/superpowers
---

### Svelte

name: Svelte code writer
description: CLI tools for Svelte 5 documentation lookup and code analysis.
url: https://grok.com/marketplace/plugins/svelte/svelte
---
name: Svelte core bestpractices
description: Guidance on writing fast, robust, modern Svelte code.
url: https://grok.com/marketplace/plugins/svelte/svelte
---

### Tailscale

name: Tailscale setup
description: Connect Grok Bot to Tailscale on a company tailnet (a team admin enables it at cursor.com; each member authenticates their own device and an admin limits it with custom:grokbot postures) or a…
url: https://grok.com/marketplace/plugins/cursor/tailscale
---

### Tana

name: Add to meeting
description: Add something to a meeting in Tana so it is there when the meeting starts: a link, an agenda item, questions, a list of bugs, a doc, notes.
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Ask tana
description: Answer a quick factual question from the team's Tana meetings and docs in one or two sentences, with the source: what was decided, when something was last discussed, who owns something, which date,…
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Create from meeting
description: Turn a Tana meeting into something new: a 'here's what we agreed' recap for a client, a brief, a slides outline, a storyboard, a Slack or email recap, a proposal, a follow-up email, a video script,…
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Do my tasks
description: Work through the user's open tasks in Tana: list what is assigned to them, including action items from their recent meetings, do the ones an agent can do (draft the doc, do the research, write the…
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Find prior art
description: Search the team's Tana meetings and docs for earlier discussion of a topic: past feedback, bug reports, decisions, objections, customer requests, experiments that were tried.
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Implement from meeting
description: Turn what was discussed in a Tana meeting into working code.
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Prep meeting
description: Prepare the user for an upcoming meeting: who is coming, what the invite says, what happened the last times with these people or on this topic (including what was shown on screen), open items and…
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Schedule meeting
description: Set up a meeting in Tana and the user's calendar: check the user's calendar for a free slot, then create the event with the right people, time and an agenda.
url: https://grok.com/marketplace/plugins/tana/tana
---
name: Tana meeting
description: Find and fully read a Tana meeting: the transcript, every screen-share screenshot, attendees, attached docs and outcomes.
url: https://grok.com/marketplace/plugins/tana/tana
---

### Tavily

name: Tavily search
description: Use this skill whenever a task needs the web: searching for information, checking current facts or news, finding sources, reading a URL, finding a page on a site, or collecting many pages from a site.
url: https://grok.com/marketplace/plugins/tavily/tavily
---
name: Tavily entity
description: Fill in a company, person, or organization for a CRM from the web, using Tavily, including a CSV of rows the user already has.
url: https://grok.com/marketplace/plugins/tavily/tavily
---
name: Tavily list
description: Build a deduplicated table of matches for a set, using Tavily.
url: https://grok.com/marketplace/plugins/tavily/tavily
---
name: Tavily monitor
description: Build a Tavily search or extraction that runs on a cadence, with a saved baseline.
url: https://grok.com/marketplace/plugins/tavily/tavily
---
name: Tavily research
description: Research a topic in depth with Tavily.
url: https://grok.com/marketplace/plugins/tavily/tavily
---
name: Tavily SDK
description: Build production-ready Tavily integrations with best practices baked in.
url: https://grok.com/marketplace/plugins/tavily/tavily
---

### Temporal

name: Temporal cloud setup
description: Set up Temporal Cloud and run a sample Workflow on it for the user, doing the work end to end.
url: https://grok.com/marketplace/plugins/temporal/temporal
---
name: Temporal developer
description: Develop, debug, and manage Temporal applications across Python, TypeScript, Go, Java, .NET, PHP, Ruby, and Rust.
url: https://grok.com/marketplace/plugins/temporal/temporal
---
name: Temporal observability
description: Collect, query, dashboard, and alert on Temporal metrics across Temporal Cloud and self-hosted deployments, and diagnose problems from them.
url: https://grok.com/marketplace/plugins/temporal/temporal
---
name: Temporal ops
description: Administer and diagnose running Temporal Cloud or self-hosted Temporal Server environments via CLI (temporal, tcld) — not SDK code.
url: https://grok.com/marketplace/plugins/temporal/temporal
---
name: Temporal serverless
description: Deploy and operate Temporal Workers on serverless compute (AWS Lambda, GCP Cloud Run) driven by the Worker Controller Instance (WCI).
url: https://grok.com/marketplace/plugins/temporal/temporal
---

### Thermos

name: Thermo nuclear code quality review
description: Run an extremely strict maintainability review for abstraction quality, giant files, and spaghetti-condition growth.
url: https://grok.com/marketplace/plugins/cursor/thermos
---
name: Thermo nuclear review
description: Comprehensive security and correctness audit of a branch's changes.
url: https://grok.com/marketplace/plugins/cursor/thermos
---
name: Thermos
description: Launch both thermo-nuclear review subagents in parallel, then synthesize their findings. Use for thermos, double thermo review, or combined bug/security and code-quality branch audits.
url: https://grok.com/marketplace/plugins/cursor/thermos
---

### ThoughtSpot

name: Get developer docs reference
description: Guidance for searching general ThoughtSpot developer documentation
url: https://grok.com/marketplace/plugins/thoughtspot/spottercode
---
name: Get rest API reference
description: Guidance for working with the ThoughtSpot REST API v2
url: https://grok.com/marketplace/plugins/thoughtspot/spottercode
---
name: Get visual embed SDK reference
description: Guidance for embedding ThoughtSpot content in web applications using the Visual Embed SDK
url: https://grok.com/marketplace/plugins/thoughtspot/spottercode
---

### TierZero

name: Tierzero fetch
description: Fetch a TierZero conversation, investigation, or artifact by URL or UUID and fold it into the current task.
url: https://grok.com/marketplace/plugins/tierzero/tierzero
---
name: Tierzero investigate
description: The entry point for any production or infrastructure problem — deployment failures, errors, latency regressions, traffic anomalies, alerts, or anything misbehaving in live systems.
url: https://grok.com/marketplace/plugins/tierzero/tierzero
---

### Tines 3B

name: Tines 3b skills
description: Use whenever the user works with Tines 3B — connecting MCP, listing spaces or workflows, building or publishing steps, or anything involving a 3B tenant.
url: https://grok.com/marketplace/plugins/tines/tines-3b
---

### Token Security

name: AI agent inventory
description: List the AI agents, copilots and MCP servers Token Security has observed in the environment, what they access and which identities run them.
url: https://grok.com/marketplace/plugins/token-security/token-security
---
name: Identity blast radius
description: For a user, service account, role, key or other identity, show what it can reach across platforms, who owns it, and how it has been used.
url: https://grok.com/marketplace/plugins/token-security/token-security
---
name: Secrets exposure
description: Find exposed or stale credentials (API keys, tokens, passwords in code, chat or documents) and the identities they belong to.
url: https://grok.com/marketplace/plugins/token-security/token-security
---
name: Triage finding
description: Explain a Token Security finding: what it is, what identities and resources it touches, and what closes it.
url: https://grok.com/marketplace/plugins/token-security/token-security
---

### Transcend Rails Agent Controls

name: Troubleshoot policy denial
description: Interpret Transcend Rails Agent Controls MCP errors that look like policy denials or approval holds.
url: https://grok.com/marketplace/plugins/transcend/transcend-agent-governance
---
name: Verify governed connection
description: Diagnose Transcend Rails Agent Controls MCP connection health: confirm the policy gateway is reachable, list which governed tools are available, and recognise expired or failed browser OAuth sessions.
url: https://grok.com/marketplace/plugins/transcend/transcend-agent-governance
---

### Treg

name: Treg
description: Reach for this first for external or live data, or a generative model.
url: https://grok.com/marketplace/plugins/superdesign/treg
---

### TubeAlfred

name: Youtube audience research
description: Analyze public YouTube audience signals with TubeAlfred comments, replies, channel videos, and transcripts.
url: https://grok.com/marketplace/plugins/tubealfred/tubealfred-youtube
---
name: Youtube discovery research
description: Explore public YouTube topics with TubeAlfred search, trending, hashtags, playlists, channels, Shorts, and batch lookups.
url: https://grok.com/marketplace/plugins/tubealfred/tubealfred-youtube
---
name: Youtube video research
description: Research a public YouTube video with TubeAlfred by combining metadata, transcript moments, related videos, and channel context.
url: https://grok.com/marketplace/plugins/tubealfred/tubealfred-youtube
---

### Tuist

name: Analyze selective testing
description: Analyzes Xcode selective testing effectiveness for a test run, showing which test targets were skipped or ran, and diagnosing regressions in test selection.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Compare builds
description: Compares two Xcode build runs to identify duration regressions, cache changes, and new issues.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Compare bundles
description: Compares two app bundles to identify size changes, new or removed artifacts, and platform differences. Can be invoked with bundle IDs, dashboard URLs, or branch names.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Compare cache runs
description: Compares two `tuist cache` runs to identify cache hit rate changes and root-cause analysis of cache invalidation. Can be invoked with cache run IDs, dashboard URLs, or branch names.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Compare generations
description: Compares two `tuist generate` runs to identify cache hit rate changes and root-cause analysis of cache invalidation. Can be invoked with generation IDs, dashboard URLs, or branch names.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Compare gradle builds
description: Compares two Gradle build runs to identify duration regressions, cache changes, and task outcome differences. Can be invoked with build IDs, dashboard URLs, or branch names.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Compare test case
description: Compares a single test case's behavior across two branches, analyzing pass/fail status, duration, flakiness, and failure details.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Compare test runs
description: Compares two test runs to identify new failures, newly flaky tests, fixed tests, and duration regressions. Can be invoked with test run IDs, dashboard URLs, or branch names.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Debug generated project
description: Debugs issues users encounter with Tuist-generated projects by reproducing the scenario locally, building Tuist from source when needed, and triaging whether it is a bug, misconfiguration, or…
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Fix flaky tests
description: Fixes flaky tests by analyzing failure patterns from Tuist test insights, identifying root causes, and applying targeted corrections.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Generated projects
description: Guides day-to-day work in Tuist-generated Xcode workspaces, including generation, build and test commands, and buildable folders.
url: https://grok.com/marketplace/plugins/tuist/tuist
---
name: Migrate
description: Migrates existing Xcode projects to Tuist generated workspaces with build and run validation, external dependency mapping, and migration checklists.
url: https://grok.com/marketplace/plugins/tuist/tuist
---

### turbopuffer

name: Tpuf
description: Use when the user wants to work with turbopuffer — a serverless vector and full-text search database.
url: https://grok.com/marketplace/plugins/turbopuffer/turbopuffer
---

### Turso

name: Turso
description: Overview of the SQLite/libSQL/Turso ecosystem — engine choice, drivers, tradeoffs.
url: https://grok.com/marketplace/plugins/turso/turso
---

### Twilio

name: Twilio account setup
description: Create and configure a Twilio account from scratch.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio agent augmentation architect
description: Planning skill for augmenting human agents with real-time AI intelligence.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio agent connectTwilio AI agent architect
description: Planning skill for AI-powered conversational agents.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio call recordings
description: Record Twilio voice calls correctly.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio CLI reference
description: Twilio CLI reference for managing Twilio resources from the terminal.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio compliance onboarding
description: Registrations required BEFORE Twilio traffic works.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio compliance traffic
description: Rules you must follow for Twilio messaging and voice traffic.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio conference calls
description: Build multi-party calls using Twilio Conference.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio content template builder
description: Create, manage, and send message templates using Twilio's Content API.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio conversation intelligence
description: Twilio Conversation Intelligence development guide.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio conversation memory
description: Store and retrieve conversation context using Twilio Conversation Memory.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio conversation orchestrator
description: Configure automatic conversation capture and routing with Twilio Conversation Orchestrator.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio conversations classic API
description: Build multi-channel messaging experiences using Twilio Conversations (classic) API.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio customer support architect
description: Planning skill for building customer service and support systems.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio debugging observability
description: Debug Twilio integrations and set up production observability.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio email deliverability advisor
description: Deliverability advisor for the Twilio Email API specifically.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio email send
description: Use when the caller has Twilio credentials (Account SID + Auth Token or API Key SID + Secret) and needs to send email via comms.twilio.com/v1/Emails.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio enterprise knowledge
description: Add knowledge retrieval (RAG) to AI agents using Twilio Enterprise Knowledge.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio iam auth setup
description: Set up and manage Twilio authentication credentials: Auth Tokens, API keys (Standard, Main, Restricted), Access Tokens for client-side SDKs, and credential rotation.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio identity verification advisor
description: Planning skill for identity verification and fraud prevention.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio lookup phone intelligence
description: Look up phone number intelligence via Twilio Lookup v2 API.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio marketing promotions advisor
description: Planning skill for marketing and promotional messaging.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio messaging channel advisor
description: Planning skill that helps the developer pick the right Twilio messaging channel — SMS, MMS, RCS, or WhatsApp — for a given use case.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio messaging overview
description: Twilio Messaging channel overview and onboarding guide.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio messaging services
description: Create and configure Twilio Messaging Services for production messaging.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio messaging webhooks
description: Receive and respond to inbound messages and track outbound delivery status via Twilio webhooks — across SMS, MMS, WhatsApp, and RCS.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio migrate messaging to verify
description: Migrate an existing OTP / one-time-passcode flow from the Twilio Programmable Messaging API (self-built: generate code → send SMS → validate) to the Twilio Verify API (managed code generation,…
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio notifications alerts advisor
description: Planning skill for transactional notifications, alerts, and reminders.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio numbers senders
description: Choose the right Twilio number type and sender BEFORE building.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio organizations setup
description: Set up and manage Twilio Organizations for centralized account and user governance.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio rcs messaging
description: Send RCS Business Messages via Twilio.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio regulatory compliance bundles
description: Manage regulatory compliance for international phone numbers.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio reliability patterns
description: Handle rate limits, retries, and failures when building on Twilio at scale.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio security API auth
description: Choose the right Twilio authentication method and implement it correctly.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio security compliance hipaa
description: Configure Twilio accounts for HIPAA compliance.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio security hardening
description: Secure Twilio applications against common attacks.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio send message
description: Send messages via Twilio's Programmable Messaging API across all channels — SMS, MMS, RCS, and WhatsApp.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio isv sms best practices
description: Best practices for ISVs (Independent Software Vendors) building SMS features into multi-tenant SaaS platforms using Twilio.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sms send message
description: SMS and MMS deep-dive reference.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio studio flows
description: Build and deploy Twilio Studio flows — visual IVR, SMS/WhatsApp, and conversation automation — by authoring the flow definition JSON and managing it through the Studio REST API.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio taskrouter routing
description: Route tasks to agents using Twilio TaskRouter.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio verify send otp
description: Send and verify one-time passcodes (OTPs) via Twilio Verify over SMS (auto-upgraded to RCS where supported), voice, email, or WhatsApp.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio voice conversation relay
description: Build AI-powered voice agents using Twilio ConversationRelay.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio voice outbound calls
description: Make outbound phone calls via Twilio's Programmable Voice REST API.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio voice twiml
description: Build voice call logic using TwiML (Twilio Markup Language).
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio webhook architecture
description: Design, secure, and operate Twilio webhook endpoints.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio whatsapp manage senders
description: Create, configure, and manage WhatsApp Business senders via Twilio's Channels Senders API.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio whatsapp send message
description: WhatsApp messaging deep-dive reference.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid account setup
description: Set up a SendGrid account for email delivery.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid deliverability advisor
description: Diagnostic and advisory skill for email deliverability problems.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid email send
description: Send transactional and bulk email via the SendGrid v3 Mail Send API.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid email settings
description: Configure SendGrid dynamic templates (Handlebars), tracking settings (opens, clicks, subscriptions), link branding for custom tracking domains, and content types (HTML, plain text, AMP).
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid engagement quality
description: Monitor email program health with SendGrid Engagement Quality (SEQ) scores.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid inbound parse
description: Receive inbound email via SendGrid Inbound Parse webhook.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid suppressions
description: Manage SendGrid email suppressions: bounces, blocks, spam reports, invalid emails, global unsubscribes, and ASM suppression groups.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---
name: Twilio sendgrid webhooks
description: Track email delivery and engagement via SendGrid Event Webhooks.
url: https://grok.com/marketplace/plugins/twilio/twilio-developer-kit
---

### UiPath

name: Uipath activity migrator
description: UiPath Activity Migrator — migrate Windows-Legacy RPA projects (`targetFramework: Legacy`, classic `ui:` activities) to the Windows framework and rewrite UiPath's own classic activities into their…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath admin
description: UiPath Admin via `uip admin` — Identity Server (users, groups, robot accounts, external OAuth2 apps, secrets, PATs, SMTP), Authorization (custom roles, role assignments, permission catalog,…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath agents
description: End-to-end work with UiPath Agents of all types: build, integrate with UiPath Products (e.g., Orchestrator, Flow, Maestro), design with UiPath Tools (e.g., Agent Builder/Studio Web), deploy, and…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath aops
description: UiPath StudioAdmin AOps (`uip aops`) — SourceControl discovery plus CICD pipelines.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath API workflow
description: UiPath API Workflow assistant — author, run, validate, package, publish, deploy, and troubleshoot JSON workflows for `uip api-workflow`.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath automation discovery
description: UiPath automation discovery — mines Slack/email/wikis/CRM/HRIS/ERP for repetitive work, SPOFs, and replicable models; produces a 4-tier prioritized opportunity report with UiPath implementation…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath automationhub
description: Publish and read business processes in UiPath Automation Hub via the Open API, using the user's cloud login — no admin OpenAPI token needed.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath coded apps
description: UiPath Coded Apps — scaffold, build, run, and deploy Coded Web Apps and Coded Action Apps: React/TypeScript apps that call UiPath Cloud APIs via the `@uipath/uipath-typescript` SDK and ship to…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath connector builder
description: UiPath Integration Service connector authoring (REST+JSON) on disk via `uip is connectors builder`.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath feedback
description: UiPath bug reports and improvement suggestions via `uip feedback send`.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath functions
description: UiPath Coded Functions — deterministic Python or TypeScript/JavaScript units built with the `uip function` CLI (`new -l py|ts|js`, `init`, `serve`, `run`, `pack`, `publish`); the `functions` map in…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath governance
description: UiPath governance via `uip gov` — author, deploy, and diagnose policies on three layers.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath human in the loop
description: UiPath Human-in-the-Loop / HITL node authoring — building approval gates, escalations, write-back validation, and data enrichment checkpoints in Flow, Maestro, Case Management, or Coded Agents.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath insights
description: UiPath Insights monitoring via `uip insights`: job metrics, failure analysis, and process performance; queue totals, SLA risk, timelines, and failure drill-down; machine availability, fault ranking,…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath ixp
description: UiPath IXP (Document Understanding) via `uip ixp` — create projects (with autopilot taxonomy suggestion, an imported taxonomy file, or empty), upload/download/delete documents, author the taxonomy…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath knowledge bundles
description: Read and publish UiPath knowledge bundles via `uip or kb` — versioned sets of markdown documents (Open Knowledge Format) that live in an Orchestrator folder and that an agent reads from as context.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath maestro bpmn
description: UiPath Maestro BPMN / Process Orchestration: author (registry-driven), validate, package, operate, and diagnose .bpmn projects.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath maestro case
description: Always invoke for UiPath Maestro Case Management build work: `caseplan.json`, `sdd.md`, or building/creating a case when no SDD exists yet (the case design is produced first, then confirmed in one…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath maestro flow
description: TRIGGER for `.flow` / `.flow.ts` files and UiPath Flow / Maestro Flow / Maestro Automate requests: build, edit, run, debug, fix, or evaluate a flow.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath MCP servers
description: UiPath AgentHub MCP server registration + resource-tool authoring via `uip agenthub mcp` (six server types: uipath / coded / command / remote / platform / swagger) and `uip agenthub mcp-tools` on…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath planner
description: UiPath solution planner & designer.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath platform
description: UiPath platform ops via the uip CLI — use for ANY task hitting UiPath Cloud / Orchestrator / Studio Web / Integration Service / Data Fabric / LLM Gateway.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath process mining
description: UiPath Process Mining via `uip pm` — build and operate a process app end-to-end from a CSV / event log: templates, data mapping, upload, ingest, the dbt (Snowflake) transformation layer, publish, and…
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath review
description: UiPath read-only reviewer — audit structure, quality, best practices for RPA (.xaml/.cs), agents (.py/agent.json), flows (.flow), BPMN (.bpmn), coded apps, solutions (.uipx).
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath rpa
description: Always invoke for `.xaml` or `.cs` workflow files.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath rules
description: UiPath Business Rules — `.dmn` decision tables (DMN 1.5, FEEL) in a BusinessRules project (`project.uiproj`), built with `uip rules` (`init`, `refresh`, `validate`, `debug`).
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath solution
description: Always invoke for `.uipx` files.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath tasks
description: UiPath Action Center human-in-the-loop tasks via `uip tasks`: list, assign, complete, plus task catalogs, comments, labels, metadata, and task data (get/save).
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath test
description: UiPath Test Manager — manage test projects, cases, sets, executions; generate reports; package and run external Playwright test suites.
url: https://grok.com/marketplace/plugins/uipath/uipath
---
name: Uipath troubleshoot
description: UiPath causal investigation across every product, runtime, and activity package.
url: https://grok.com/marketplace/plugins/uipath/uipath
---

### Upstash Redis

name: Upstash
description: Work with any Upstash product, SDK, or tool, including serverless Redis (caching, sessions, leaderboards, key-value storage), Ratelimit (rate limiting and throttling), QStash (message queue, cron…
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash blob js
description: Work with the @upstash/blob TypeScript/JavaScript SDK for S3-compatible object storage with direct browser uploads, presigned URLs, multipart, and signed reads.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash box CLI
description: Drive an Upstash Box (a remote sandboxed workspace) from the terminal with the `box` CLI.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash box js
description: Work with the @upstash/box TypeScript/JavaScript SDK for sandboxed cloud containers with AI agents, shell, filesystem, git, cron schedules, snapshots, and a headless browser.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash box py
description: Work with the upstash-box Python SDK for sandboxed cloud containers with AI agents, shell, filesystem, git, cron schedules, snapshots, and a headless browser.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash box remote work
description: Do work in an Upstash Box, a sandboxed cloud container driven through the remote Upstash MCP server (mcp.upstash.com), instead of on the local machine.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash CLI
description: Run the Upstash CLI (`upstash`) from a terminal, shell script, or CI job when no Upstash MCP tools are in the session.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash qstash js
description: Work with the @upstash/qstash TypeScript/JavaScript SDK, an HTTP-based message queue, task scheduler, and background job system for serverless and edge runtimes (Next.js, Vercel, Cloudflare Workers,…
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash ratelimit js
description: Rate limiting for serverless and edge apps with the @upstash/ratelimit TypeScript/JavaScript SDK backed by Upstash Redis.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash redis js
description: Work with the @upstash/redis TypeScript/JavaScript SDK, a serverless HTTP-based Redis client for Next.js, Vercel, Cloudflare Workers, edge runtimes, and Node.js.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash redis start
description: Provision a zero-config, no-signup, temporary Upstash Redis database for an AI agent with a single POST to https://upstash.com/start-redis, with no account, API key, or SDK setup required.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash search js
description: Work with the @upstash/search TypeScript/JavaScript SDK, a serverless full-text and semantic search database with built-in reranking.
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash vector js
description: Work with the @upstash/vector TypeScript/JavaScript SDK, a serverless vector database for embeddings, similarity search, semantic search, and RAG (retrieval-augmented generation).
url: https://grok.com/marketplace/plugins/upstash/upstash
---
name: Upstash workflow js
description: Work with the @upstash/workflow TypeScript/JavaScript SDK for durable, long-running workflows in serverless functions, multi-step processes that survive timeouts, retries, and restarts (built on…
url: https://grok.com/marketplace/plugins/upstash/upstash
---

### VAST DataEngine

name: Create function
description: Create a new VAST DataEngine serverless function with proper project structure, handler pattern, and dependencies.
url: https://grok.com/marketplace/plugins/vast-data/vast-dataengine
---
name: Function manifest
description: Create and manage VAST DataEngine function manifests for registering, updating, and deploying function images using the vastde CLI.
url: https://grok.com/marketplace/plugins/vast-data/vast-dataengine
---
name: Local run and invoke
description: Build, run, and test VAST DataEngine functions locally using vastde CLI.
url: https://grok.com/marketplace/plugins/vast-data/vast-dataengine
---
name: Pipeline deploy and observe
description: Deploy a VAST DataEngine pipeline, check its status, view logs, traces, and metrics. Use when deploying a pipeline to Kubernetes, monitoring execution, or debugging function failures.
url: https://grok.com/marketplace/plugins/vast-data/vast-dataengine
---
name: Pipeline manifest
description: Create VAST DataEngine pipeline manifests that wire triggers, functions, and secrets into deployable data processing workflows. Use when building or modifying a pipeline configuration YAML file.
url: https://grok.com/marketplace/plugins/vast-data/vast-dataengine
---
name: Trigger manifest
description: Create VAST DataEngine trigger manifests for S3 element triggers and schedule (cron) triggers using the vastde CLI. Use when setting up event sources that invoke DataEngine functions.
url: https://grok.com/marketplace/plugins/vast-data/vast-dataengine
---

### Vertiso Memory

name: Checkpoint
description: Save work-in-progress to Vertiso Memory without ending the session, preserving decisions and their reasons verbatim across every topic.
url: https://grok.com/marketplace/plugins/vertiso/vertiso-memory
---
name: Handoff
description: Write a claimable Vertiso Memory handoff when the user asks to end or transfer a work session, invokes /handoff, or affirmatively accepts an agent's offer before switching tools, ending a session, or…
url: https://grok.com/marketplace/plugins/vertiso/vertiso-memory
---
name: Handoff resume
description: Use at session start when hello reports open handoffs, or when the user runs /handoff-resume — finds open handoffs, claims the chosen one, and reconciles it against current reality before resuming…
url: https://grok.com/marketplace/plugins/vertiso/vertiso-memory
---
name: Wrap up
description: Close out stabilized work in Vertiso Memory when the user requests a wrap-up, invokes /wrap-up, or affirmatively accepts an agent's offer.
url: https://grok.com/marketplace/plugins/vertiso/vertiso-memory
---

### Vibecode

name: Vibecode
description: Build and change iPhone apps and web apps with Vibecode.
url: https://grok.com/marketplace/plugins/vibecode/vibecode
---

### VideoGen

name: Videogen
description: Use VideoGen’s AI video generator and AI video editor for text to video, image to video, or script to video. Create, edit, caption, and export AI videos and media when the user asks to use VideoGen.
url: https://grok.com/marketplace/plugins/videogen/videogen
---

### vidIQ

name: Vidiq channel audit
description: Audit an authorized YouTube channel's last 30, 60, or 90 days with private vidIQ analytics (views, watch time, subscribers, format mix, top videos), then prioritize improvements.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq comment insights
description: Mine YouTube comments for what viewers ask, want, and object to, with identities removed, then turn it into hooks, titles, FAQs, or script angles, and draft replies.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq competitor watchlist
description: Find and manage the competitor channels tracked in vidIQ for an authorized YouTube channel, adding or removing channels only after explicit approval.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq get started
description: Set up, verify, or troubleshoot vidIQ MCP and pick a first workflow.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq new upload review
description: Triage a just-published YouTube video or Short against the channel's own curve at the same publication age and decide whether to wait, investigate, or change packaging.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq next video planner
description: Rank what an authorized YouTube creator should publish next from their own analytics plus live search demand, audience requests, trends, and competitor gaps.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq packaging studio
description: Write, score, compare, and improve YouTube titles and thumbnails, and optionally a script, for an idea, script, reference video, or underperforming video.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq publishing
description: Prepare and adapt supplied content for YouTube, Instagram, TikTok, X, and Facebook Pages; save drafts, publish or schedule approved versions, and track each destination.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq retention analysis
description: Find where and why viewers leave an authorized YouTube video using vidIQ audience-retention analytics, the transcript, watched scenes when available, and comments.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq shorts inspiration
description: Find original YouTube Shorts ideas by studying what is breaking out on Instagram Reels and TikTok, then adapting the hook, pacing, format, and payoff.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq trend radar
description: Judge YouTube trends by urgency, durability, saturation, and accessibility to smaller channels using live vidIQ data.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq video breakdown
description: Analyze any public YouTube video from a URL or ID, covering view history and velocity, title and thumbnail changes, transcript hooks and structure, comment themes, similar videos, and estimated…
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq video ideas
description: Find original YouTube video ideas from outlier videos overperforming right now in the creator's niche and adjacent niches.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq video metadata
description: Apply approved changes to a YouTube video you own through vidIQ (title, description, tags, chapters, privacy, scheduled publish time, or thumbnail), with a snapshot and readback.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---
name: Vidiq youtube seo
description: Research YouTube keywords and search demand with vidIQ, then draft tags, a description, and title angles.
url: https://grok.com/marketplace/plugins/vidiq/vidiq
---

### Volcano

name: Install volcano
description: Install, upgrade, or set up the Volcano CLI.
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano auth
description: Use for Volcano authentication and identity work including user accounts, email or password sign-up and sign-in, OAuth, sessions, anonymous users, password recovery, and private or per-user data.
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano database
description: Use whenever a Volcano app stores or persists data, including CRUD, records, per-user data, migrations, RLS, todos, chat messages, polls, analytics, counters, click tracking, CMS content, feature…
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano durable
description: Use for Volcano durable functions, long-running or resumable workflows, checkpointed steps, waits, polling, durable executions, idempotent starts, and durable function schedulers.
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano error handling
description: Reusable error handling patterns for Volcano SDK apps: centralized error dispatcher with action enum, useApiCall React hook for loading/error/data state, retry with exponential backoff, retry with…
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano functions
description: Use for Volcano server-side Functions and privileged or secret-bearing logic, including function invocation and visibility, functions served under a frontend path, generators such as QR codes or…
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano locks
description: Use for Volcano project locks, distributed leases, leader election, renewable lock guards, fencing tokens, lock contention, and safe backend worker coordination.
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano logs
description: Use for Volcano project logs, retained log search, log pagination, activity buckets, structured log filters, and server-side log readers using project access tokens.
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano nextjs
description: Use for Next.js on Volcano and for web apps, pages, dashboards, boards, galleries, full-stack UIs, public HTTP routes, redirects, webhook ingress, middleware, API routes, server actions, and client…
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano platform
description: Use for every Volcano project build, scaffold, local run, test, or deploy.
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano realtime
description: Use for realtime or live updates in Volcano apps, including collaborative boards, chat, presence and online users, live polls and results, leaderboards, Postgres changes, broadcast, WebSockets, and…
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano SDK
description: Use for any request to build, create, extend, debug, or deploy an app, website, backend, API, or function using Volcano, even when the user does not mention the SDK.
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano storage
description: Use for file and object storage in Volcano apps, including uploads, downloads, photo galleries, file sharing, buckets, ownership-aware paths, public or private files, visibility, and resumable…
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano typescript
description: Canonical TypeScript type definitions for the Volcano SDK: User, Session, AuthResponse, QueryBuilder, StorageObject, Realtime and Durable types, Function invocation generics, OAuth providers,…
url: https://grok.com/marketplace/plugins/kong/volcano
---
name: Volcano uiux
description: Use for any user-facing Volcano frontend, web app, page, dashboard, board, gallery, poll, leaderboard, form, UI, or UX.
url: https://grok.com/marketplace/plugins/kong/volcano
---

### Webflow

name: Accessibility audit
description: Run comprehensive accessibility audit (WCAG 2.1) on Webflow pages - checks buttons, forms, links, focus states, headings, keyboard navigation, and generates detailed reports with fixes.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Asset audit
description: Analyze assets on a Webflow site for SEO optimization. Identifies assets missing alt text and assets with non-SEO-friendly names, then generates and applies improvements.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Bulk cms update
description: Create or update multiple CMS items in a Webflow collection with validation and diff preview. Use when adding multiple blog posts, products, or updating fields across many items.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Cms best practices
description: Expert guidance on Webflow CMS architecture and best practices. Use when planning collections, setting up relationships, optimizing content structure, or troubleshooting CMS issues.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Cms collection setup
description: Create a new CMS collection in Webflow with specified fields and relationships. Use when setting up blog posts, products, team members, portfolios, or other content types with custom fields.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Custom code management
description: Add, review, or remove inline custom scripts on a Webflow site (up to 10,000 chars). Use for analytics, tracking pixels, chat widgets, or any custom JavaScript.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Flowkit naming
description: Apply Flowkit CSS naming system in Webflow.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Link checker
description: Find and fix broken or insecure links across an entire site, including CMS content, to improve SEO and user experience. Audits HTTP/HTTPS issues and validates all internal and external links.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Safe publish
description: Publish a Webflow site with a plan-confirm-publish workflow. Shows what changed since last publish, runs pre-publish checks, and requires explicit confirmation before going live.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Site audit
description: Comprehensive audit of a Webflow site including pages, CMS collections, health scoring, and actionable insights. Use for site analysis, migration planning, or understanding site structure.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow code componentcomponent audit
description: Audit Webflow Code Components for architecture decisions - prop exposure, state management, slot opportunities, and Shadow DOM compatibility.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow code componentcomponent scaffold
description: Generate new Webflow Code Component boilerplate with React component, definition file, and optional styling. Automatically checks prerequisites and can set up missing config/dependencies.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow code componentconvert component
description: Convert an existing React component into a Webflow Code Component.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow code componentdeploy guide
description: Step-by-step guide for deploying Webflow Code Components to a workspace. Covers authentication, pre-flight checks, deployment execution, and verification.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow code componentlocal dev setup
description: Initialize a new Webflow Code Components project from scratch. Creates project structure, installs dependencies, configures webflow.json, and sets up development environment.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow code componentpre deploy check
description: Pre-deployment validation for Webflow Code Components. Checks bundle size, dependencies, prop configurations, SSR compatibility, styling setup, and common issues before running webflow library share.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow code componenttroubleshoot deploy
description: Debug deployment failures for Webflow Code Components. Analyzes error messages, identifies root causes, and provides specific fixes for common issues.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow clicode component
description: Create and deploy reusable React components for Webflow Designer.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow clidesigner extension
description: Build Designer Extensions for custom Webflow Designer functionality.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow clidevlink
description: Export Webflow Designer components to React/Next.js code for external projects.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow clitroubleshooter
description: Diagnose and fix Webflow CLI issues including installation problems, authentication failures, build errors, and bundle problems.
url: https://grok.com/marketplace/plugins/webflow/webflow
---
name: Webflow clicloud
description: Initialize, build, and deploy full-stack Webflow applications to Webflow Cloud hosting.
url: https://grok.com/marketplace/plugins/webflow/webflow
---

### Windmill HR

name: Collect feedback
description: Context and guidance for collecting user-initiated feedback about colleagues. Use when user wants to give feedback to a coworker.
url: https://grok.com/marketplace/plugins/windmill/windmill-hr
---
name: Create pulse
description: Context and guidance for creating pulse surveys. Use when user wants to create a new pulse, gather feedback or sentiment from their team, or asks to "ask the team" about something.
url: https://grok.com/marketplace/plugins/windmill/windmill-hr
---
name: Manage 1on1s
description: Context and guidance for managing 1:1 agendas, preparation, notes, action items, and history.
url: https://grok.com/marketplace/plugins/windmill/windmill-hr
---
name: Manage notes
description: Context and guidance for managing private notes for the current employee. Use when users want to create, retrieve, update, or delete personal notes about colleagues.
url: https://grok.com/marketplace/plugins/windmill/windmill-hr
---
name: Manage pulse
description: Context and guidance for managing existing pulses. Use when users want to pause, resume, send now, schedule, send nudges, update participants, or check on pulse results.
url: https://grok.com/marketplace/plugins/windmill/windmill-hr
---

### Wix

name: Wix design system
description: Wix Design System component reference.
url: https://grok.com/marketplace/plugins/wix/wix
---
name: Wix app
description: Build and review Wix CLI app extensions — dashboard pages, modals, plugins, menu plugins, custom element widgets, Editor React components, site plugins, embedded scripts, backend APIs, backend…
url: https://grok.com/marketplace/plugins/wix/wix
---
name: Wix manage
description: REST recipes to configure and manage a Wix site's business solutions — stores, bookings, payments, CMS, and more.
url: https://grok.com/marketplace/plugins/wix/wix
---
name: Wix headless kit
description: Build a Wix Headless site fast by wiring SHIPPED, verified @wix/sdk code instead of authoring the integration from recipes.
url: https://grok.com/marketplace/plugins/wix/wix
---
name: Wix vibe headless
description: Client-only, dependency-free REST scaffolds for connecting an already-built front end (a vibe-coded app, an HTML/JSX/Vite project, a design-tool export) to a live Wix site over the site's public…
url: https://grok.com/marketplace/plugins/wix/wix
---
name: Wix docs
description: Look up the Wix API/SDK documentation to confirm an exact endpoint, HTTP method, request/response shape, field, enum, or error before writing Wix code — never guess a Wix API from memory.
url: https://grok.com/marketplace/plugins/wix/wix
---

### WordPress

name: Edit wordpress block content
description: Create and edit serialized WordPress block content for posts, pages, patterns, templates, and template parts. Use when a task creates, edits, or transforms content containing WordPress block markup.
url: https://grok.com/marketplace/plugins/wordpress/wordpress-com
---

### WorkOS

name: Workos
description: Use when the user asks for a WorkOS docs URL, term, or dashboard field (Sign-in endpoint, initiate_login_uri, Redirect URI, `WORKOS_*` env vars), or is implementing, debugging, or migrating WorkOS —…
url: https://grok.com/marketplace/plugins/workos/workos
---
name: Workos widgets
description: Use when the user is implementing, embedding, or debugging a WorkOS Widget — specifically the User Management, User Profile, Admin Portal SSO Connection, or Admin Portal Domain Verification widgets.
url: https://grok.com/marketplace/plugins/workos/workos
---

### X Money

name: X money guide
description: Read this before the first X Money action in a session and again on any X Money error, refusal, or missing capability.
url: https://grok.com/marketplace/plugins/cursor/x-money
---

### You.com

name: You discover
description: Plan how to build with You.com.
url: https://grok.com/marketplace/plugins/ydc/you
---
name: You finance
description: Answer finance and market-data questions with the You.com `you-finance` MCP tool: stock prices, tickers, earnings, company financials, and market trends, with payment-aware fallbacks for keyless…
url: https://grok.com/marketplace/plugins/ydc/you
---
name: You research
description: Multi-source research with citations using You.com.
url: https://grok.com/marketplace/plugins/ydc/you
---
name: You web
description: Search the live web and read full pages with You.com.
url: https://grok.com/marketplace/plugins/ydc/you
---

### Yuno

name: Yuno auth and environments
description: Authoritative guide to Yuno API credentials, the Sandbox/Production split, and the confirmation ritual required before any money-moving operation.
url: https://grok.com/marketplace/plugins/yuno/yuno
---
name: Yuno errors and testing
description: Guides error handling and testing for Yuno payments: reading payment status and sub_status, interpreting transaction response_code and hard/soft declines, using Merchant Advice Codes and AVS/CVV…
url: https://grok.com/marketplace/plugins/yuno/yuno
---
name: Yuno payment flows
description: Guides integration with Yuno's Payments API: the object chain (customer, session, payment, transaction), payment and transaction status lifecycles, authorization vs capture, cancel and refund…
url: https://grok.com/marketplace/plugins/yuno/yuno
---
name: Yuno SDK setup
description: Guides correct installation, initialization, and version upgrades of Yuno's client SDKs (Web, iOS, Android, Flutter, React Native), the Yuno MCP server, and the Yuno Agent Toolkit, plus generating an…
url: https://grok.com/marketplace/plugins/yuno/yuno
---
name: Yuno webhooks
description: Guides building and hardening a Yuno webhook receiver: the delivery contract and retry schedule, the event catalog across payments, refunds, chargebacks, subscriptions, payouts, enrollments and…
url: https://grok.com/marketplace/plugins/yuno/yuno
---

### Zapier

name: Zapier demo
description: Walk a new user through setting up their first Zapier action and running it live — the smallest possible win.
url: https://grok.com/marketplace/plugins/zapier/zapier
---
name: Zapier explore
description: Explore what Zapier MCP can do for the user — interview them about their role and the apps they live in, suggest specific use cases as on-demand prompts, then walk them through enabling the actions…
url: https://grok.com/marketplace/plugins/zapier/zapier
---
name: Zapier onboard
description: Onboard a new user to Zapier MCP — introduce what it can do, walk through authentication, and route into the right flow based on the state of their setup.
url: https://grok.com/marketplace/plugins/zapier/zapier
---
name: Zapier status
description: Check the health of your Zapier MCP setup.
url: https://grok.com/marketplace/plugins/zapier/zapier
---

### ZoomInfo

name: Account health
description: Assess the health of an account from its recent conversations — sentiment trajectory and risk signals — backed by an engagement timeline and an account_research snapshot.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Account relationship recap
description: Recap where things stand with a company across recent conversations, with emphasis on how the relationship is evolving.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Account research
description: Produce a full intelligence brief on a target company — firmographics, CRM/account context, intent signals, recent news, scoops, and competitive landscape — framed by your GTM context and led with a…
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Ae cs handoff
description: Produce an AE-to-CS handoff brief — everything the incoming CSM needs from the sales conversations.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Build list
description: Build a list of contacts or companies matching specific criteria.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Buying committee
description: Map the buying committee at a target account.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Call coaching
description: Coach a rep on how they handled a specific call — discovery quality, objection handling, talk dynamics, and next-call focus.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Call recap
description: Recap a recent call with a tight summary, the decisions made, action items, and open questions.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Commitment ledger
description: Build a ledger of what we promised versus what they promised, and what is still outstanding, across the last few engagements with an account or contact.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Company intent monitor
description: Monitor a company's buyer-intent signals and assess fit against your GTM context.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Company news monitor
description: Monitor recent news and business events for a company and deliver a quick digest.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Competitor analysis
description: Produce a fact-led competitive intel brief on one or more competitors — firmographics, recent strategic moves, product positioning, ICP overlap, and discovery questions.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Contact relationship recap
description: Recap where things stand with a specific person across recent conversations, with emphasis on how the relationship is evolving.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Daily brief
description: Brief the user on their day.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Decision process mapper
description: Map a prospect's buying process as voiced on recent calls — their stated decision criteria, timeline, steps, and approvers.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Draft follow up
description: Draft a follow-up email after a call by extracting the commitments and next steps that were actually agreed, then writing a compact, friendly-professional message.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Email thread summarizer
description: Summarize a long email thread into its current state, the decisions and key points, and the open questions.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Engagement timeline
description: Build a timeline of engagements (meetings and emails) with an account or contact over a date range.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Enrich company
description: Look up a company's full profile. Provide a company name, domain, ticker symbol, or ZoomInfo company ID. Returns firmographics, financials, corporate structure, growth signals, and contact counts.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Enrich contact
description: Look up a person's full professional profile.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Exec brief
description: Produce a succinct one-pager for an executive dropping into a call with zero context.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Find similar
description: Find companies or contacts similar to a given reference.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Meeting prep
description: Prepare for an upcoming meeting with a company.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Mutual action plan
description: Build a mutual action plan (MAP) from what was actually discussed on recent calls — the shared, dated set of steps each side owns to reach the goal.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Next best action
description: Recommend the next best action on a deal or relationship, grounded in the current conversation state.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Objection blocker tracker
description: Track the open objections and blockers on a deal and how they have evolved across recent calls.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Personalize email
description: Generate 1-3 personalized email variants for a single prospect.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Qbr prep
description: Assemble a QBR prep pack for a business review — value moments, usage and adoption themes, risks, and open items, with a deal and relationship snapshot.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Recommend contacts
description: Get AI-powered contact recommendations at a target company based on your ZoomInfo interaction history. Provide a company name or domain and optionally a use case.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Renewal prep
description: Prepare for a renewal by assembling pre-renewal context — value delivered and value moments, risk handles, and stakeholder state — from recent conversations and account_research.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Score accounts
description: Score and rank a list of accounts (mixed ZoomInfo company IDs, names, or domains) by ICP fit + buying intent + recent triggers.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Score leads
description: Score and prioritize leads or cold contacts (mixed ZoomInfo person IDs, emails, or name+company rows).
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Tam sizer
description: Size the total addressable market (TAM) for an Ideal Customer Profile (ICP) using ZoomInfo's verified company database.
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Tech stack snapshot
description: Produce a technology-stack snapshot for one or more companies — what CRM, marketing automation, sales engagement, data warehouse, analytics, conversation intelligence, and other tools they have…
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---
name: Why now
description: Build a "why now" case for reaching out to a company — the timing thesis and the specific hooks to lead with — by combining company signals (intent, news, scoops), account_research, your GTM context,…
url: https://grok.com/marketplace/plugins/zoominfo/zoominfo
---


## Similar skills

Skills with the same name in more than one plugin. Generic names (setup, onboarding and similar) are marked: they match by name only and probably do different things. Install one plugin per job.

### Setup

Generic name; likely unrelated skills that only share a title.

- Aikido: https://grok.com/marketplace/plugins/aikido/aikido-cursor-plugin
- Spacefast: https://grok.com/marketplace/plugins/automattic/spacefast
- AWS Agents for DevSecOps: https://grok.com/marketplace/plugins/aws/aws-agents-for-devsecops
- Coder: https://grok.com/marketplace/plugins/coder/coder
- Menta: https://grok.com/marketplace/plugins/crossmint/menta
- CrowdStrike Charlotte AI AgentWorks: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
- CrowdStrike Falcon Fusion: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion
- Migma: https://grok.com/marketplace/plugins/migma/migma
- Monday.com: https://grok.com/marketplace/plugins/monday/monday-crm
- Riverside: https://grok.com/marketplace/plugins/riversidefm/riverside

### Meeting prep

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Clarify: https://grok.com/marketplace/plugins/clarify/clarify
- Crustdata: https://grok.com/marketplace/plugins/crustdata/crustdata
- Glean: https://grok.com/marketplace/plugins/glean/glean
- ZoomInfo: https://grok.com/marketplace/plugins/zoominfo/zoominfo

### Daily brief

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Amplitude: https://grok.com/marketplace/plugins/amplitude/amplitude
- Clarify: https://grok.com/marketplace/plugins/clarify/clarify
- ZoomInfo: https://grok.com/marketplace/plugins/zoominfo/zoominfo

### Onboarding

Generic name; likely unrelated skills that only share a title.

- Glean: https://grok.com/marketplace/plugins/glean/glean
- LaunchDarkly: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
- ReadMe: https://grok.com/marketplace/plugins/readme/readme

### Prospect

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Apollo.io: https://grok.com/marketplace/plugins/apollo-io/apollo
- Clarify: https://grok.com/marketplace/plugins/clarify/clarify
- Lusha: https://grok.com/marketplace/plugins/lusha/lusha

### Troubleshooting

Generic name; likely unrelated skills that only share a title.

- Endor Labs Agent Kit: https://grok.com/marketplace/plugins/endorlabs/endorlabs
- Chrome Devtools for Agents: https://grok.com/marketplace/plugins/google-chrome/devtools-for-agents
- Mural: https://grok.com/marketplace/plugins/mural/mural

### Account health

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Pendo: https://grok.com/marketplace/plugins/pendo/pendo-analytics
- ZoomInfo: https://grok.com/marketplace/plugins/zoominfo/zoominfo

### Account research

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Crustdata: https://grok.com/marketplace/plugins/crustdata/crustdata
- ZoomInfo: https://grok.com/marketplace/plugins/zoominfo/zoominfo

### Adspirer meta ads

Both Adspirer plugins carry this skill; the two plugins overlap.

- Adspirer Social Ads: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
- Adspirer: https://grok.com/marketplace/plugins/adspirer/adspirer

### Adspirer tiktok ads

Same skill in both Adspirer plugins.

- Adspirer Social Ads: https://grok.com/marketplace/plugins/adspirer/adspirer-social-ads
- Adspirer: https://grok.com/marketplace/plugins/adspirer/adspirer

### Agents

Generic name; likely unrelated skills that only share a title.

- CrowdStrike Charlotte AI AgentWorks: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
- ElevenLabs: https://grok.com/marketplace/plugins/elevenlabs/elevenlabs

### Analytics

Generic name; likely unrelated skills that only share a title.

- Apollo.io: https://grok.com/marketplace/plugins/apollo-io/apollo
- GrowthBook: https://grok.com/marketplace/plugins/growthbook/growthbook

### Asset audit

Same job in more than one plugin: check each plugin's description before choosing.

- Picsart: https://grok.com/marketplace/plugins/picsart-inc/picsart
- Webflow: https://grok.com/marketplace/plugins/webflow/webflow

### Create service

Generic name; likely unrelated skills that only share a title.

- Encore: https://grok.com/marketplace/plugins/encore/encore
- Harness: https://grok.com/marketplace/plugins/harness/harness

### Enrich contact

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Lusha: https://grok.com/marketplace/plugins/lusha/lusha
- ZoomInfo: https://grok.com/marketplace/plugins/zoominfo/zoominfo

### Enrich lead

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Apollo.io: https://grok.com/marketplace/plugins/apollo-io/apollo
- Firecrawl: https://grok.com/marketplace/plugins/firecrawl/firecrawl

### Foundry redirect

Generic name; likely unrelated skills that only share a title.

- CrowdStrike Charlotte AI AgentWorks: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-charlotte-ai-agentworks
- CrowdStrike Falcon Fusion: https://grok.com/marketplace/plugins/crowdstrike/crowdstrike-falcon-fusion

### Get started

Generic name; likely unrelated skills that only share a title.

- Firecrawl: https://grok.com/marketplace/plugins/firecrawl/firecrawl
- Picsart: https://grok.com/marketplace/plugins/picsart-inc/picsart

### Investigate

Generic name; likely unrelated skills that only share a title.

- Antimetal: https://grok.com/marketplace/plugins/antimetal/antimetal
- Resolve AI: https://grok.com/marketplace/plugins/resolve-ai/resolve-ai

### Migrate

Generic name; likely unrelated skills that only share a title.

- LaunchDarkly: https://grok.com/marketplace/plugins/launchdarkly/launchdarkly
- Tuist: https://grok.com/marketplace/plugins/tuist/tuist

### Mongodb atlas stream processing

Both MongoDB plugins carry this skill; the two plugins overlap heavily.

- MongoDB Atlas: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
- MongoDB: https://grok.com/marketplace/plugins/mongodb/mongodb

### Mongodb connection

Same skill in both MongoDB plugins.

- MongoDB Atlas: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
- MongoDB: https://grok.com/marketplace/plugins/mongodb/mongodb

### Mongodb natural language querying

Same skill in both MongoDB plugins.

- MongoDB Atlas: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
- MongoDB: https://grok.com/marketplace/plugins/mongodb/mongodb

### Mongodb qe size estimation

Same skill in both MongoDB plugins.

- MongoDB Atlas: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
- MongoDB: https://grok.com/marketplace/plugins/mongodb/mongodb

### Mongodb query optimizer

Same skill in both MongoDB plugins.

- MongoDB Atlas: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
- MongoDB: https://grok.com/marketplace/plugins/mongodb/mongodb

### Mongodb schema design

Same skill in both MongoDB plugins.

- MongoDB Atlas: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
- MongoDB: https://grok.com/marketplace/plugins/mongodb/mongodb

### Mongodb search and AI

Same skill in both MongoDB plugins.

- MongoDB Atlas: https://grok.com/marketplace/plugins/mongodb/mongodb-atlas
- MongoDB: https://grok.com/marketplace/plugins/mongodb/mongodb

### Morning briefing

Same job in more than one plugin: meeting, account and contact work in sales tools.

- Monday.com: https://grok.com/marketplace/plugins/monday/monday-crm
- Superhuman Mail: https://grok.com/marketplace/plugins/superhuman-mail/superhuman-mail

### PR review canvas

Same skill shipped in two Cursor plugins.

- Cursor Team Kit: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
- PR Review Canvas: https://grok.com/marketplace/plugins/cursor/pr-review-canvas

### Technical writing

Same job in more than one plugin: check each plugin's description before choosing.

- pstack: https://grok.com/marketplace/plugins/cursor/pstack
- Kong Konnect: https://grok.com/marketplace/plugins/kong/kong-konnect

### Templates

Generic name; likely unrelated skills that only share a title.

- Coder: https://grok.com/marketplace/plugins/coder/coder
- Mural: https://grok.com/marketplace/plugins/mural/mural

### Thermo nuclear code quality review

Same skill shipped in two Cursor plugins.

- Cursor Team Kit: https://grok.com/marketplace/plugins/cursor/cursor-team-kit
- Thermos: https://grok.com/marketplace/plugins/cursor/thermos
