---
name: seodash-roadmap
description: Turn SEO findings for a site into a prioritised implementation plan — an ICE-scored backlog, a 30/60/90-day roadmap and ready-to-file tickets with acceptance criteria and a measurement plan — from GSC Dashboard data or from a diagnosis/opportunity analysis already in the conversation. Use for "SEO plan", "roadmap", "what should we do first", "prioritise", "kế hoạch SEO", "lộ trình", "ưu tiên việc gì".
---

# Build an SEO roadmap

Follow `seodash-core` rules. A roadmap is only as good as its inputs. Reuse findings already in the
conversation (from `seodash-diagnose` or `seodash-opportunities`); otherwise collect them.

## 1. Collect findings (skip what is already known)

- `list_tasks(status='all')` first: what is open, who owns it, what was skipped on purpose. Keep owners and
  due dates; do not bring back a `skipped` task without new evidence. An area whose `state` is not
  `checked` is unknown, not clean.
- `get_seo_findings(days=28)`: rule-based issues ranked by clicks at stake.
- The opportunity sources from `seodash-opportunities`: low CTR, striking distance, new queries,
  cannibalization.
- `get_content_decay(days=90)`, `get_dataset('pruning')`: content to refresh, merge or prune.
- `get_onpage_seo(only_issues=true)`: on-page gaps on the top pages.
- `get_technical_analysis`: technical issues from the last saved audit (blocking fixes go first).
- `get_conversion_breakdown(channel='Organic Search')` when GA4 is linked: which topics convert, so
  impact can be counted in leads.
- `get_cost_cpl` when the site keeps a cost ledger: current CPL SEO vs Ads, for the business case.
- `get_marketing_overview`: monthly targets and how far off they are. A plan should close that gap.
- `get_forecast(months=3)`: where clicks and leads go if nothing is done, the baseline the plan is measured
  against. Quote its error (`mape`).
- If a recent drop is unexplained, run the `seodash-diagnose` steps first. A roadmap that ignores an
  active loss is wrong.

## 2. Turn findings into backlog items

- **One item = one change a person can do and finish.** "Improve content" is not an item; "Rewrite the
  title and H1 of /reading/five-cards-tarot for 'tarot online 5 lá'" is.
- **Merge** items that touch the same page.
- **Split** items longer than a few days.
- Each item needs: what · where (pages/queries) · why (the evidence, with numbers) · the type of work.

## 3. Score with ICE (`references/scoring.md`)

- **Impact**: estimated monthly clicks gained or protected, using `seodash-opportunities` estimates.
  For conversion-heavy pages, weigh conversions (GA4) over clicks.
- **Confidence**: evidence strength, 1–3.
- **Effort**: 1–5, per the scale.

Score = Impact × Confidence ÷ Effort. Protecting existing traffic (fixing a loss) beats chasing new
traffic when the scores are close.

## 4. Schedule 30 / 60 / 90 days

- **30 days**: effort 1–2 with high or medium confidence, fixes for active losses, and anything blocking
  other work (indexing, redirects).
- **60 days**: content work (refreshes, merges, new sections), effort 3.
- **90 days**: new pages or clusters, and structural or technical projects, effort 4–5.
- Respect dependencies: merge before you redirect, decide the primary page before you de-optimise the
  others.
- Assume roughly 1 day of SEO work per week unless the user states their capacity. Ask once if it
  changes the plan a lot.

## 5. Write tickets (`references/ticket.md`)

Each ticket gets acceptance criteria and a **measurement plan**:
- the metric;
- the page/query filter to use in `query_search_analytics`;
- the baseline value now;
- the check date: about 4 weeks after deploy for on-page changes, 8–12 weeks for content.

When it ships, log it so `get_annotation_impact` can evaluate it: `create_annotation` for a change,
`record_content_audit` for a batch of published articles (both need a token with `annotations:write`;
otherwise remind the user to log it in the dashboard).

## Output

1. **Plan summary**: expected impact of the 30-day block (clicks, and leads when GA4 is linked) on top of
   the forecast, whether that reaches the target, and the three things to start this week.
2. **Backlog table**: # · item · pages/queries · evidence · impact (clicks/month) · C · E · score ·
   window.
3. **Roadmap**: 30 / 60 / 90 lists in order.
4. **Tickets**: for the 30-day items, in the template. Offer the rest on request.
5. **Risks and open questions**: missing data, assumptions made, decisions the user must take.

When the user wants the tickets elsewhere, format them as GitHub Issues, Jira or Notion markdown. Tasks
cannot be changed from here: ask the user to set owner, due date and status on the dashboard's
"Việc cần làm" page. If the site's code is open, offer to make the 30-day changes there.
