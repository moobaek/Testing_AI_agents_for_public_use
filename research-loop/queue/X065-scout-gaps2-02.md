id: X065
title: 승인 대체 부품과 BOM 할당
status: ready
common: logistics-sim
domain: logistics-sim
targets: webgpt
origin: 웹 GPT 탐색 scout/20261129-webgpt-gaps2.json #2 — 동일 품번의 이중 공급이 아닌 승인된 다른 품번의 대체 가능성을 반영하여 실제 조립 가능 수량을 계산한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
ready_at: 2026-11-29 08:41
---
Question: How should inbound planning allocate distinct approved substitute part numbers to work orders without treating all inventory as interchangeable? Cover (1) alternative-item groups, effectivity dates, qualification and substitution direction; (2) binary or fractional assignment and BOM feasibility equations; (3) real ERP/MRP alternative-item practices, quantitative worked examples and obtainable records; (4) failures from unrestricted equivalence, shared substitutes and revision mismatch; and (5) a small exact allocation oracle and blocked-order comparison against the current fixed-component TAKT rule. Seed sources to start from (verify them): https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/d75f7372bb16416d9033f0769592db29.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/18ee18df146f46e9a7738186eebceaa7/e605c453f57eb44ce10000000a174cb4.html
