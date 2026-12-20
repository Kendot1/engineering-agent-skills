---
name: web-performance
description: >-
  Measure and improve web loading, rendering, interaction latency, or layout
  stability when a real user journey is slow or a performance budget is at risk.
  Use for measured bottleneck changes, not general visual redesign or correctness debugging.
---

# Web performance

## Define the journey and its budget

Choose a representative route and the event from which a person can actually use it, such as results visibly populated after a search. Record the build, fixture and data size, browser, device or throttling, and cache state. Separate cold entry, warm navigation, and repeat interaction where the experience differs. Agree on the metric, measurement conditions, and meaningful change or budget before editing. If no budget is set, report the baseline rather than inventing a pass threshold.

Use repeated, comparable samples and retain the spread as well as the usual value. Label local traces and synthetic runs as lab evidence. When authorized field data exists, compare like device, route, and network cohorts, with a time window and sample size. Do not present a synthetic score or one fast run as a user-percentile gain.

## Remove the measured constraint

Use a request waterfall and a browser trace to separate server or transfer delay, render-blocking resources, main-thread work, and layout changes. Follow the dependencies of the selected user-visible event. Fix the dominant measured cost first: shorten a critical waterfall, remove work from the main thread, or reduce a confirmed heavy asset. Bundle size and request count are useful when they explain that cost, not goals on their own.

Keep the operation correct. Do not cache personalized results across users, make fresh data silently stale, drop accessibility, or move expensive work just beyond the measured event. If the improvement trades initial load for a later interaction, measure both.

## Compare and report

Run the same fixture and conditions before and after, including the device or cache state that exposed the problem. Verify the affected interaction and any likely tradeoff. Put a regression budget on a repeatable metric with enough headroom for measured noise, not a fixed tool score alone. Report the absolute change and a relative change when defined, the sample conditions and variability, and what remains unmeasured. If runs are noisy, the environment differs, or the field cohort is unavailable, label the result accordingly rather than claiming a speedup.
