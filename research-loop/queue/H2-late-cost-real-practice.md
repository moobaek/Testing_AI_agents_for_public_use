id: H2
title: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
status: collected
common: late-cost-hypothesis
targets: webgpt, grok
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
submitted_at: 2026-11-28 08:46
grok_id: 20261127234305-uxyl
webgpt_url: https://chatgpt.com/c/6b0a15e1-9a04-83ee-abe1-01660034c600
collected_at: 2026-11-28 16:40
checked_at: 2026-11-28 09:49
---
Question: In real automotive and manufacturing supply chains, how are late and still-unfinished orders actually costed and measured, so that "not finishing a late order" never looks cheaper than finishing it late? Cover at least: (a) OEM line-down / line-stoppage chargebacks to suppliers and carriers (typical per-minute or per-hour amounts, who pays, how the clock runs while the part is still missing); (b) premium / expedited freight and how it is booked; (c) contractual late-delivery penalties and liquidated damages — are they accrued per day while the delivery is outstanding or only assessed at delivery; (d) delivery KPIs and their exact definitions: OTIF / OTD in automotive (VDA, Odette, MMOG/LE, IATF 16949 delivery performance, OEM supplier scorecards) and retail (e.g. Walmart OTIF) — how open, past-due orders at the period cut-off are counted (e.g. past-due backlog, backorder aging, delivery schedule adherence); (e) how planning and optimisation software (SAP IBP / APO, Kinaxis, Blue Yonder, o9, OR-Tools-style models) penalises lateness and non-delivery — per-day lateness penalty versus non-delivery penalty, and what happens to demand that is unmet at the end of the planning horizon; (f) accounting treatment of the open order backlog at period end. Give concrete definitions, numbers with units and year, and sources. Separate contract or legal rules from common practice.
