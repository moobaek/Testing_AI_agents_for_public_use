id: F03
title: 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
status: collected
common: factory-sim
targets: webgpt, grok
origin: AMS 소모품 사건 — 5건 중 4건은 이미 승인된 정비 주문이 있어 걸 조치가 없음 · 수명 Weibull β≈3 으로 현실화
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c15-79b0-83ee-bda6-1b913c79655f
collected_at: 2026-11-28 10:37
note: astra 조사 수집 11-28 01:37
---
Question: In our line each consumable (etch focus ring, CMP pad, dicing blade, bonding capillary, resist filter, test socket ...) shows a nominal usage counter, but its true life varies unit to unit (Weibull, shape about 3) and reveals itself only through process symptoms. What replacement and diagnosis policies are established for this situation, and what real data exist? Cover at least: (a) condition-based and predictive replacement under imperfect observation — age replacement, delay-time models, POMDP maintenance, remaining-useful-life estimation with degradation signals — and when they beat a fixed usage limit; (b) published life distributions and variability for semiconductor consumables (focus/edge rings, CMP pads and conditioners, dicing blades, capillaries, probe cards / sockets), with units and sources; (c) which sensor signatures indicate consumable wear in practice (etch rate drift and edge profile, removal-rate decay, chipping size, bond shear, contact resistance) and virtual-metrology approaches that track them; (d) interaction with scheduled maintenance: opportunistic replacement and how to credit a diagnosis when a maintenance order already exists; (e) economics: cost of early replacement versus quality loss and breakdown, typical decision rules. Give formulas, references and a recommended policy family.
