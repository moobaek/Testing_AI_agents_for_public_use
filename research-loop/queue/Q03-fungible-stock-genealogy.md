id: Q03
title: 섞이는 재고에서 흐름 잇기 — 어느 입고가 어느 완성으로 갔는지 배분하는 방법
status: submitted
common: logistics-sim
targets: webgpt, grok
origin: 계측(v1306) T1 — 공장 재고가 품목별 숫자 하나라 로트를 ID 로 못 잇고, 실제 증감 순서에 따른 수량 배분으로 잇기로 함
submitted_at: 2026-11-28 09:14
webgpt_url: https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1bbb-537c-83ec-b33c-30bea7fdd892
grok_id: 20261128004842-zykz
---
Question: In our simulator plant stock is a single number per (plant, item): deliveries add units, batches subtract units, and there is no physical lot identity once material enters stock. We want to attribute downstream outcomes (which production batch, which work order, how late) to a specific inbound delivery, by recording every stock increment/decrement in order and allocating quantities afterwards. Which allocation conventions are standard, and what can and cannot be concluded from them? Cover at least: (a) pegging in MRP/APS systems (fixed versus dynamic pegging in SAP APO/PP-DS and similar) and lot genealogy / traceability standards (GS1 EPCIS, ISA-95 material lot and sublot models) for mixed or bulk material; (b) FIFO / LIFO / proportional (mass-balance) attribution in traceability and chain-of-custody models, and how the choice changes the conclusions; (c) object-centric process mining (OCEL 2.0, object-centric event logs) and its treatment of convergence/divergence when objects merge and split; (d) causal attribution versus bookkeeping attribution: Shapley-value or counterfactual ("remove this delivery") approaches for the marginal value of a delivery in an assembly system where a batch needs several components at once; (e) what must be logged at minimum to make the attribution auditable (conservation checks). Give the standard references and state clearly which claims are bookkeeping conventions and which are causal.
