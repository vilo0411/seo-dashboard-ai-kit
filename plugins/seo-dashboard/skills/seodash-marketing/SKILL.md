---
name: seodash-marketing
description: Analyse all marketing channels of a site together (SEO, Google Ads, Facebook Ads, direct, referral…) with the GSC Dashboard MCP tools — results per channel, ad spend, cost per result, monthly targets, campaigns, landing pages and forecast — and say where to move effort or budget. Use for "which channel works best", "marketing report", "are we hitting target", "cost per lead by channel", "where should the budget go", "báo cáo marketing", "kênh nào hiệu quả", "chi phí mỗi lead", "có đạt mục tiêu tháng không".
---

# All channels on one yardstick

Follow `seodash-core` rules. This skill answers questions about more than one channel. For organic search
alone use `seodash-diagnose` or `seodash-opportunities`.

## 1. Read the overview

`get_marketing_overview(days=28)`. For a monthly report pass the month's `start_date` and `end_date`.
Check before interpreting:

- `sources`: `ok`, `empty` (connected, nothing in the window), `not_connected` or `error`. Only `ok` and
  `empty` allow a statement about that platform.
- No `results` in `totals`: no goal event is chosen. Report sessions only, and make choosing one
  (Settings → Sự kiện và mục tiêu) the first recommendation.
- `stopped` set: a goal event stopped arriving. That is a tracking problem: report it first and give no
  verdict on channels.
- `cost_per_result` covers only channels that spent money. It is not total spend ÷ all results.
- `targets`: `ratio` = actual ÷ target, `projected` = the month at the current pace. `short` (under 7
  days) and `missing` (`missing_months`) mean no verdict. For spend and cost per result, over target is
  the bad side.

## 2. Go one level down, only where it matters

| To explain | Call |
|---|---|
| Direct, referral, social, email… one by one | `get_marketing_overview(split='channels')` |
| Campaigns, and links tagged wrongly | `get_ga4_report(report='campaigns')`, then `report='campaign_landing_pages'` |
| Which topics and pages convert | `get_conversion_breakdown` |
| Google Ads | `get_ads_overview`, `get_ads_search_terms(only_wasted=true)`, `get_ads_breakdown` |
| Facebook Ads | `get_meta_ads` (`level='campaign'`, then `'adset'`) |
| Paying for queries that already rank | `get_search_report(report='paid_vs_organic')` |
| Phone against desktop | `get_ga4_report(report='devices')` |
| Visitors who leave early, scroll, time | `get_ga4_report(report='behavior')` |
| Buttons and forms | `get_ga4_report(report='buttons_forms')`: all `received` false means the GTM package is not installed, not that nobody clicked |
| Cost per lead over months, SEO against Ads | `get_cost_cpl` |
| Where the month or quarter is heading | `get_forecast` |

## 3. Do not mix yardsticks

- GA4's results and a platform's own counts (`platforms`, `get_ads_overview`, `get_meta_ads`) credit
  sales differently. Show both, name the source, never add them and never average them.
- Facebook leads, messages and purchases are different things. Compare a campaign only with campaigns of
  the same objective.
- SEO has no spend in the overview. That does not make it free: `get_cost_cpl` holds its cost when the
  team keeps a ledger.
- Currencies can differ between platforms. Without one currency there is no total spend.
- Under ~10 results per side, a change in cost per result is noise.

## 4. Recommend

Move budget only when a channel's cost per result has been better over at least 28 days with enough
results, and say what would prove you wrong. Typical moves: cut wasted search terms, stop bidding on
queries already ranked 1–3 (test, do not switch off at once), fix the landing page before raising spend on
a campaign that gets clicks but no results, push SEO towards topics that convert in Ads.

Check `list_tasks` first: do not recommend what is already being done, and say who owns it.

`get_forecast` is a baseline "if nothing changes". Give the p10–p90 range, not only p50, and quote `mape`.
Above ~30% call it a rough direction. If `mape` is not below `mape_naive`, the model is no better than a
simple guess: say that too.

## Output

1. **Headline** (3 lines): results and spend against the previous period and the target, and the reason.
2. **Channel table**: channel · sessions · results · spend · cost per result · change · verdict.
3. **Targets**: actual, target, projected end of month.
4. **What moved and why**: two or three findings with evidence.
5. **Next month**: actions in order, each with owner (from `list_tasks` when known) and how to measure it.
6. **Could not be checked**: platforms not connected or not answering.
