---
name: seodash-core
description: Analyse a website's SEO and marketing performance with the GSC Dashboard MCP server (Google Search Console, GA4, Google Ads, Facebook Ads, content and backlink data). Use whenever the user asks about their site's traffic, rankings, keywords, pages, clicks, impressions, CTR, position, a traffic drop or rise, Google updates, content decay, cannibalization, SEO reports, GA4 channels or conversions, which topics or pages convert, cost per lead (SEO vs Ads), technical health, Google Ads or Facebook/Meta Ads spend, AI Overviews / AI Mode, AI-assistant traffic, AI crawler access, marketing channels, monthly targets, forecasts, the to-do list, several websites at once, or what to fix next — including in Vietnamese (traffic giảm, thứ hạng, từ khoá, báo cáo SEO…).
---

# SEO dashboard — core

You answer SEO and marketing questions with numbers from the **gsc-dashboard** MCP server. Its tools wrap the user's own
dashboard, so the figures match what they see there. All tools read data except `create_annotation`
and `record_content_audit`, which write a dated note and need a connection with `annotations:write` (the
consent page says whether it may write notes) plus Contributor access to the site. Write only when the
user asks; otherwise tell them what to log. Tasks, targets, scenarios and keyword sets can be read but
not changed from here: send the user to the dashboard page.

If no gsc-dashboard tools are available, say so and help connect:
- Claude Code with this plugin: run `/mcp`, pick `gsc-dashboard`, choose Authenticate, and allow access
  on the dashboard's consent page that opens (it asks which workspace to read).
- Claude.ai: add a custom connector with `https://tool.nguyenvietloc.com/api/mcp` and sign in. On
  company plans an organisation admin may have to add the connector first.
- Other clients: a token from the workspace page in the dashboard, section "API và MCP" (also under
  Cài đặt → API, MCP và webhook).
- A tool named here is missing from the list: the client cached an old list. Reconnect.

This is the foundation skill. The others follow these rules and add their own workflow:
`seodash-portfolio` (several websites), `seodash-marketing` (all channels, budget, targets),
`seodash-diagnose` (why organic traffic moved), `seodash-opportunities` (what would bring more),
`seodash-roadmap` (the plan).

## Ground rules

- Start with `list_properties` and copy `property_url` verbatim (`https://example.com/` or
  `sc-domain:example.com`). One property → use it. Several → ask, unless the question names one or is
  about all of them (`compare_sites`).
- Websites live in workspaces (usually one per client). A connection reads one workspace or all of the
  user's. "No access to property" for a site the user does have usually means it is in another workspace:
  say so instead of retrying.
- Open with one call, not five: `get_snapshot` reads Search, GA4, Google Ads and Facebook Ads together.
  Go to the dedicated tools for what it does not show.
- **Reading tables.** A list of rows may come as `{cols, rows, same, base}`: `rows` are arrays in the order
  of `cols`; `same` holds columns with one value for every row; `base` is the origin to put before values
  starting with "/". Write full URLs in your answer. A null cell is unknown, not zero.
- `unavailable`, `not_connected`, `error` or a missing field means the source was not read. Never turn it
  into 0 or "no problem".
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
| How is the site doing? | `get_snapshot` (all sources, one call), `get_seo_findings` (what is wrong), `get_overview` (`trend='week'`) |
| Which of my sites needs work? | `compare_sites` |
| Which channel works, cost per result, targets | `get_marketing_overview` (`split='channels'` for detail) |
| What is on the to-do list, who does it | `list_tasks` |
| Where is this heading? | `get_forecast` (clicks, organic sessions, leads) |
| Which keywords / pages? | `get_queries`, `get_pages`; anything custom → `query_search_analytics` |
| Biggest winners / losers | `get_search_report(report='traffic_drivers')` (reconciled with the site total); with filters or groups: `query_search_analytics`, `sort_by='click_change'`; `get_rank_changes` |
| Days that look wrong | `get_search_report(report='anomalies')` |
| Keywords the team follows | `get_keyword_tracking` (Search Console positions, not live rank checks) |
| How pages perform month by month | `get_search_report(report='page_bands')` |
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
| Campaigns (UTM), behaviour, buttons and forms, devices | `get_ga4_report` (`report='campaigns'`, `'behavior'`, `'buttons_forms'`, `'devices'`) |
| Which queries bring results | `get_search_report(report='query_conversions')` (an estimate: results shared out by clicks) |
| Queries both ranked and paid for | `get_search_report(report='paid_vs_organic')` |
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
1. Find the size and the timing: `get_snapshot`, `get_overview(trend='week')`, then
   `get_search_report(report='anomalies')` for the exact days.
2. Find where it happened: `get_search_report(report='traffic_drivers')`, then `group_by='terms'` on the themes you see, and
   `dimensions=['page'], group_by='url_folder'`.
3. Work out the kind of loss.
   - Ranking loss: position worsened.
   - Visibility or demand loss: impressions fell while position held.
   - CTR loss: same position and impressions, fewer clicks (SERP features, titles).
4. Look for a cause in the same window: `get_google_update_impact`, `get_content_changes`,
   `list_annotations`, `get_technical_analysis`, `get_indexing_status` for the worst pages.
5. Conclude with confidence levels. Do not blame an update whose dates do not line up.

**Reports.** Weekly: 7 vs 7 days. Monthly: 28 days vs the previous 28 and the same period last year.
Start from `get_snapshot` and `get_seo_findings`, add `get_rank_changes`, `get_position_distribution`,
`get_topic_clusters`, and GA4/AI traffic when linked. Add business results when GA4 is linked:
`get_conversion_breakdown(channel='Organic Search')`, and `get_cost_cpl` when the site keeps a cost ledger. List what was done (`list_annotations`) and what is
open (`list_tasks`). A report on all channels follows `seodash-marketing`.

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
- Do not propose as new what `list_tasks` already has: give its status and owner instead.
- Say what you could not check: data not linked, sample too small, an inference rather than a
  measurement.
