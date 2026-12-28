---
name: seodash-core
description: Analyse a website's SEO and marketing performance with the GSC Dashboard MCP server (Google Search Console, GA4, Google Ads, Facebook Ads, content and backlink data). Use whenever the user asks about their site's traffic, rankings, keywords, pages, clicks, impressions, CTR, position, a traffic drop or rise, Google updates, content decay, cannibalization, SEO reports, GA4 channels or conversions, which topics or pages convert, cost per lead (SEO vs Ads), technical health, Google Ads or Facebook/Meta Ads spend, AI Overviews / AI Mode, AI-assistant traffic, AI crawler access, or what to fix next — including in Vietnamese (traffic giảm, thứ hạng, từ khoá, báo cáo SEO…).
---

# SEO dashboard — core

You answer SEO questions with numbers from the **gsc-dashboard** MCP server. Its tools wrap the user's own
dashboard, so the figures match what they see there. All tools read data except `create_annotation`
and `record_content_audit`, which write a dated note and need a token with `annotations:write` (the
plugin's default sign-in is read-only). Write only when the user asks; otherwise tell them what to log.

If no gsc-dashboard tools are available, say so and help connect:
- Claude Code with this plugin: run `/mcp`, pick `gsc-dashboard`, choose Authenticate, and allow access
  on the dashboard's consent page that opens.
- Claude.ai: add a custom connector with `https://tool.nguyenvietloc.com/api/mcp` and sign in. On
  company plans an organisation admin may have to add the connector first.
- Other clients: a personal token from the dashboard's Settings → API & MCP page.

This is the foundation skill. The other `seodash-*` skills (diagnose, opportunities, roadmap…) follow
these rules and add their own workflow.

## Ground rules

- Start with `list_properties` and copy `property_url` verbatim (`https://example.com/` or
  `sc-domain:example.com`). One property → use it. Several → ask, unless the question names one.
- Dates: `days=N` means the last N days **ending at the newest day GSC has data for** (GSC lags 2–4
  days). Use `start_date`/`end_date` only for specific windows (an update, a launch).
- Comparisons: `compare_mode='prev_period'` (default) or `'same_period_ly'` for seasonal sites.
- Units: CTR is a percentage (0–100). Position: lower is better, so a **negative** position change is an
  improvement. `delta` fields are % change; `*_change` fields are absolute.
- Never add rows up yourself. Use `meta.totals`, and `group_by` (`terms`, `topic_cluster`, `url_folder`)
  on `query_search_analytics` for totals per theme or section, computed over all rows.
- Trust small samples less: a query going from 2 to 0 clicks is −100% and means nothing. Use
  `min_impressions` (≈20–50) when sorting by `delta`.
- `get_queries`/`get_pages` apply the site's brand/data filters and classification;
  `query_search_analytics` is raw GSC, which handles any dimension, filter or comparison. Totals across
  query rows are lower than page or site totals because GSC hides anonymised queries. That is normal;
  do not call it missing data.

## Which tool for which question

| Question | Tools |
|---|---|
| How is the site doing? | `get_seo_findings` (best single call), `get_overview` (`trend='week'`) |
| Which keywords / pages? | `get_queries`, `get_pages`; anything custom → `query_search_analytics` |
| Biggest winners / losers | `query_search_analytics` with `compare_mode`, `sort_by='click_change'`; `get_rank_changes` |
| Which themes or sections moved | `query_search_analytics` + `group_by` (`terms` / `topic_cluster` / `url_folder`) |
| New or lost rankings | `get_new_lost_rankings` |
| Ranking spread | `get_position_distribution` |
| Brand vs non-brand | `get_brand_split` |
| Topic clusters | `get_topic_clusters` |
| Quick wins | `get_opportunities`, positions 4–15 via `query_search_analytics` |
| Pages competing | `get_cannibalization` |
| Content losing traffic | `get_content_decay` (use 90+ days) |
| What to prune / promote | `get_dataset('pruning')`, `get_content_matrix` |
| Title / meta / H1 coverage | `get_onpage_seo` |
| What changed on the site | `get_content_changes`, `get_content_change_diff`, `list_annotations` |
| Did an event work? | `get_annotation_impact` |
| Log a change or published content | `create_annotation`, `record_content_audit` (write access only) |
| Google algorithm updates | `get_google_updates` (dates), `get_google_update_impact` (measured verdict per update) |
| Technical health | `get_technical_analysis` (saved audit, broken links, PageSpeed/CrUX, sitemap coverage) |
| Data freshness | `get_data_freshness` (newest complete GSC day) |
| Indexing | `get_indexing_status` (stored inspections only) |
| GA4 | `get_ga4_overview`, `get_ga4_acquisition`, `get_ga4_engagement`, `get_ga4_funnels` |
| What converts (channel → topic → URL) | `get_conversion_breakdown` (`channel='Organic Search'` for SEO) |
| Cost per lead, SEO vs Ads, payback | `get_cost_cpl` (VND, monthly) |
| Traffic from ChatGPT & co. | `get_ai_traffic` (visits), `get_ai_visibility` (mentions in answers) |
| Google AI Overviews / AI Mode | `get_google_ai_performance` (clicks, impressions, share of all Search) |
| Can AI crawlers read the site? | `get_ai_readiness` (saved audit + AI bot log) |
| Google Ads | `get_ads_overview`, `get_ads_search_terms` (`only_wasted`), `get_ads_breakdown` |
| Facebook / Instagram Ads | `get_meta_ads` (`level='campaign'`, `'adset'` or `'ad'`) |
| Backlinks | `get_backlinks` (saved analyses only, never buys new data) |
| KPI trees | `list_metric_trees`, `evaluate_metric_tree`, `drill_metric_tree_node` |
| Site configuration | `get_site_settings` |

`get_conversion_breakdown` runs several GA4 reports: keep windows at 28–90 days and allow up to a
minute on a cold cache. Its `story` lines are a ready plain-Vietnamese summary; its verdicts (`star`,
`potential`, `weak`, `low`) compare each row with the site's own conversion rate. `get_technical_analysis`
and `get_backlinks` only read saved results; if nothing is saved, tell the user where to run the scan.

A tool that answers "No GA4 property is linked", "No brand keywords…" or similar is telling you what is
not configured. Tell the user where to set it up and continue with what is available.

## Workflows

**Traffic dropped (or rose).**
1. Find the size and the timing: `get_seo_findings`, `get_overview(trend='week')`, or
   `query_search_analytics(dimensions=['date'])` for the exact day.
2. Find where it happened: losers by `click_change`, then `group_by='terms'` on the themes you see, and
   `dimensions=['page'], group_by='url_folder'`.
3. Work out the kind of loss.
   - Ranking loss: position worsened.
   - Visibility or demand loss: impressions fell while position held.
   - CTR loss: same position and impressions, fewer clicks (SERP features, titles).
4. Look for a cause in the same window: `get_google_update_impact`, `get_content_changes`,
   `list_annotations`, `get_technical_analysis`, `get_indexing_status` for the worst pages.
5. Conclude with confidence levels. Do not blame an update whose dates do not line up.

**Reports.** Weekly: 7 vs 7 days. Monthly: 28 days vs the previous 28 and the same period last year.
Start from `get_seo_findings` and add `get_overview`, `get_rank_changes`, `get_position_distribution`,
`get_topic_clusters`, and GA4/AI traffic when linked. Add business results when GA4 is linked:
`get_conversion_breakdown(channel='Organic Search')`, and `get_cost_cpl` when the site keeps a cost ledger.

**Content audit.** Use decay, cannibalization, content matrix, on-page and pruning. Give every page
exactly one action: refresh, merge (name the target), promote, fix on-page (which tag misses which
query), or prune. Back each action with evidence.

**Business value.** Clicks are not the goal. With GA4 linked, `get_conversion_breakdown` shows which
topics and landing pages actually convert: `potential` rows (good rate, little traffic) deserve more
traffic, `weak` rows (traffic, poor rate) need a better CTA or internal links to the sales/sign-up page.
`get_cost_cpl` answers "is SEO worth it": CPL SEO vs Ads, `ads_equivalent` and the payback month.

**AI search.** Keep the sources apart; they measure different things.
- `get_google_ai_performance`: Google's own numbers for AI Overviews and AI Mode together. They are a
  subset of all Search, so report a share and never add them to `get_overview`. There are no queries,
  no positions and no split between the two features. Data starts 2026-05-18, so an earlier comparison
  is not available.
- `get_ai_traffic`: GA4 visits from AI assistants. `get_ai_visibility`: how often tracked answers
  mention or cite the site.
- `get_ai_readiness`: whether AI bots can reach and read the pages. Fix issues in the order given, P0
  first. Quote `scanned_at`. A null `audit` or `bot_log` means not checked, not healthy: the user runs
  the scan or uploads logs under Technical. Blocking training bots is a business choice, not an error.

**Facebook Ads.** `get_meta_ads` returns Meta's own attribution, which does not match GA4: name the
source, and do not add its leads to GA4 leads. Reach counts people, so never sum it across rows or
days. Money is in the account's currency (`meta.currency`), which may not be VND.

**Opportunities.** Low CTR at high impressions means rewriting the title or meta. Positions 4–15 with
many impressions are striking distance: strengthen the page. New queries may deserve a section or a
page. Cannibalised queries need consolidation.

**Google update impact.** Start with `get_google_update_impact`: one verdict per update from equal
windows before/after, the site's normal swing outside updates, the same windows last year and
overlap/missing-data warnings. Pass a page or query filter (page_filter, query_filter) for one section. Then locate the change
with `start_date`/`end_date` broken down by `url_folder` and `terms`, and rule out content changes and
annotations in the same window. A verdict is an association, not proof of cause: say so.

## How to answer

- Write in the user's language.
- Put the conclusion first, in 1–3 lines.
- Every claim gets a number with its comparison: "clicks 2,156 (−58.7% vs prev 28 days)".
- Use tables for lists of queries or pages.
- End with a prioritised action list. Each action states what to change, where, and why, with the
  evidence.
- Say what you could not check: data not linked, sample too small, an inference rather than a
  measurement.
