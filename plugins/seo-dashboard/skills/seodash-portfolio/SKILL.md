---
name: seodash-portfolio
description: Compare all the websites of a workspace with the GSC Dashboard MCP tools and say which ones need attention first and why. Use when the user manages several sites or clients and asks "how are my sites doing", "which site needs work", "overview of all projects", "tổng quan các website", "site nào đang có vấn đề", "tuần này nên tập trung vào đâu", "so sánh các dự án".
---

# Which website needs attention

Follow `seodash-core` rules. One site only? Use `seodash-marketing` or `seodash-diagnose` instead.

## 1. Read every site once

- `compare_sites(days=28)`: all websites this connection reads, on the same dates. Pass
  `workspace='<name>'` when the user names a client or workspace (names come from `list_properties`).
- For seasonal businesses run it again with `compare_mode='same_period_ly'`.
- `meta.truncated` true means only the first 30 sites were read: repeat per workspace.
- A site the user expects is missing? This connection may be held to one workspace. Say so; they can
  connect again and pick another workspace or all of them.

## 2. Separate "bad" from "unknown"

| The row says | Meaning | Tell the user |
|---|---|---|
| `search: lost Google access` | Google refuses this property | Reconnect Google on the workspace page |
| `search: unavailable`, `ga4: unavailable` | The source did not answer | Retry later; no verdict on that source |
| `ga4: not linked` | No GA4 for this site | Link it in Settings; judge Search only |
| a `*_change_pct` is null | No change, or no earlier figure | Do not call it stable |

None of these is a zero.

## 3. Rank

Order by what is at stake, not by percentage alone: a −60% on 20 clicks is noise, a −12% on 20,000 is not.
1. Lost Google access: nothing else can be judged.
2. Results (`key_events`) down with steady sessions: a conversion or tracking problem.
3. Clicks down by more than ~10% on a site with at least ~200 clicks in the window.
4. Impressions up while clicks fall: CTR or AI results.
5. Growing sites: what to repeat elsewhere.

`key_events` counts each site's own goal events, so never compare its level between sites or add it up;
compare each site with its own past.

## 4. Explain the top two or three

For each: `get_snapshot`, then `list_tasks` (what the team already knows), then
`get_search_report(report='traffic_drivers')` when Search is the problem. Stop there. A full root-cause
analysis is `seodash-diagnose`'s job, one site at a time.

Calls are limited to 60 a minute per connection, so do not run per-site tools on every site.

## Output

1. **Verdict** (2–3 lines): how many sites are fine, which need attention first.
2. **Table**: site · clicks (change) · sessions (change) · results (change) · status · one-line reason.
   Status is one of: needs attention, watch, fine, unknown.
3. **First three**: what happened, the evidence, the next step.
4. **Could not be checked**: sites and sources without data, and how to fix each.
