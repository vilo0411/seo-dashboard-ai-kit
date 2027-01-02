---
name: seodash-diagnose
description: Root-cause analysis of an organic search traffic change using the GSC Dashboard MCP tools — why clicks, impressions or rankings dropped or rose, when it started, which queries/pages/sections lost it, and what caused it (Google update, site change, indexing, cannibalization, demand, CTR). Use for "traffic dropped", "lost rankings", "what happened to my site", "vì sao traffic giảm", "tụt hạng", "mất traffic".
---

# Diagnose a traffic change

Follow `seodash-core` rules (property, dates, units, no manual sums). Work through the steps in order and
stop going deeper once a cause explains the change with high confidence.

## 1. Confirm the change and date it

- `get_overview(days=56, trend='week')` and `get_seo_findings(days=28)`: size, direction, which KPIs moved.
- `get_search_report(report='anomalies', days=90)`: days far from their usual level. Confirm the break day
  with `query_search_analytics(dimensions=['date'], days=90)`. Classify the shape using
  `references/symptoms.md` → "Shapes".
- Seasonal site? Repeat with `compare_mode='same_period_ly'`. If last year shows the same dip, say so and stop.
- Too small to matter? Under ~10% change or under ~50 clicks/week counts as noise. Say that rather than
  inventing a cause.

## 2. Locate it

Start with `get_search_report(report='traffic_drivers', dimension='page')`, then `dimension='query'`: gains and
losses reconciled with the site total. `unallocated_*` is the part Google does not attribute to any query;
if it explains most of the change, say so and work with pages. It compares with the previous period or
last year and takes no page filter, so use the cuts below for sections and themes.

Use the same window before vs after the break (`start_date`/`end_date`, equal lengths), with
`compare_mode='prev_period'` and `sort_by='click_change', sort_dir='asc'`:

| Cut | Call |
|---|---|
| Themes | `query_search_analytics(dimensions=['query'], group_by='terms', group_terms=[…])`, terms taken from the top losers |
| Sections | `query_search_analytics(dimensions=['page'], group_by='url_folder')` |
| Clusters | `group_by='topic_cluster'` (if the site has clusters) or `get_topic_clusters` |
| Device | `dimensions=['device']` |
| Country | `dimensions=['country']` |
| Brand | `get_brand_split` (if brand keywords are set) |

State what share of the total loss the top 1–3 groups explain, for example "/reading/ explains 82% of
the loss".

## 3. Classify the loss

For the groups that explain the loss, read impressions, position and CTR together. Use the matrix in
`references/symptoms.md`:

- Ranking loss: position worsened.
- Visibility or demand loss: impressions fell, position held.
- CTR loss: position and impressions held, clicks fell.
- Index loss: pages disappeared entirely.
- Cannibalization: the query moved to another page of the site.
- Measurement: brand or data filters, or a property change.

## 4. Find the cause in the same window

- `get_google_update_impact` (with `page_filter` for the losing section): the measured verdict per
  update, compared with the site's normal swing and last year. Use `get_google_updates` for the exact
  rollout dates. Overlap is necessary, not sufficient.
- `get_content_changes(since_days=…)` on the losing pages, then `get_content_change_diff` for the
  suspicious ones (titles, removed sections, noindex, status changes).
- `list_annotations`: deploys, migrations, campaigns the team logged.
- `list_tasks`: whether the team already found and is fixing it.
- `get_keyword_tracking`: when the followed keywords dropped, day by day (if the site has a set).
- `get_indexing_status`: the losing pages' verdict and coverage state.
- `get_technical_analysis`: broken links, status/HTML issues, Core Web Vitals and sitemap coverage from
  the last saved audit. Check the audit date before blaming or clearing technical causes.
- `get_google_ai_performance` (same windows): for a CTR loss with steady positions. A rising AI share of
  impressions supports the AI Overviews explanation but does not prove it: the data has no queries.
- `get_cannibalization(days=90)`: for losing queries that now show several pages.
- `get_backlinks`: only if a ranking loss is site-wide and nothing else fits.

## 5. Size the business impact (GA4 linked)

Check first that it is an organic problem: if `get_marketing_overview` shows every channel down, the cause is
demand, tracking or the site itself, not rankings.

Clicks lost are not the same as leads lost. Run `get_conversion_breakdown(channel='Organic Search')` on
the same before/after windows and say whether the losing topics or pages were ones that convert. A drop
on `low`/`weak` informational pages matters less than one on a `star` topic; put the bigger business
risk first even if it lost fewer clicks.

## 6. Conclude

Rank hypotheses by evidence. Each gets:
- a confidence level (high / medium / low);
- the evidence for it;
- the evidence against it;
- one check that would confirm or refute it.

Never blame an update whose dates do not line up with the break.

## Output

1. **Verdict** (2–3 lines): what changed, by how much, since when, most likely cause.
2. **Timeline**: weekly clicks/impressions around the break, plus updates, changes and annotations on
   the same axis.
3. **Where**: table of the groups explaining the loss, with clicks before → after, change, share of
   the total and, when GA4 is linked, conversions lost.
4. **Why**: ranked hypotheses as above.
5. **What to do**: actions per cause (see `references/symptoms.md` → "Responses"), each with how to
   verify it worked.
   - If several actions are needed, hand off to `seodash-roadmap`.
   - If the site's code is open, offer to make the fix there, one small change at a time.
   - Ask the user to log the fix as an annotation on the day it ships (or call `create_annotation` if
     the token has write access) so `get_annotation_impact` can measure it.
