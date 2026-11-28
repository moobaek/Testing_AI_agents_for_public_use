id: Q01
title: 차가 하차지에 머물 때 상하차 자리 혼잡 — 빈 복귀를 없애도 가용 차가 안 느는 이유
status: collected
common: logistics-sim
targets: webgpt, grok
origin: 복귀 선택 실험(v1305) — 빈 복귀 점유 24.56%p 가 사라졌는데 가용 0대 틱은 90.35% → 90.16%, 상하차 자리 대기 약 1.7배
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1b78-0918-83ec-83c8-7a78f7f28ca1
grok_id: 20261128004828-3zo8
collected_at: 2026-11-28 10:13
---
Question: In our experiment, removing the forced empty return of trucks to a central depot after each tour (trucks instead start the next tour from where they finished if cargo is ready there) eliminated 24.6 percentage points of truck time spent on empty returns, yet the share of time with zero idle trucks stayed at about 90%, trips rose 18%, and waiting for loading/unloading docks rose about 1.7x. Deliveries to upstream component plants rose much more (+26% to +172%) than deliveries to assembly plants (+9% to +10%). What does the literature and industry practice say about this pattern? Cover at least: (a) depot-return versus continuous / open-tour / "triangular" dispatching in inbound automotive logistics and milk runs, and measured effects on empty kilometres versus dock congestion; (b) truck dwell time, detention and dock (time-slot) appointment systems — queueing results that explain why freeing truck time can simply move the bottleneck to docks; (c) vehicle bunching and myopic nearest-load assignment — known failure modes when idle trucks grab the nearest ready load, and remedies (look-ahead, load balancing, value-of-vehicle-position, repositioning policies); (d) drop-and-hook / trailer pools / yard buffers as a way to decouple truck time from dock time; (e) how to diagnose from event logs whether the binding constraint is trucks, docks, or material readiness (bottleneck identification methods). Give the standard references, any quantitative rules of thumb with units, and what you would measure first in our case.
