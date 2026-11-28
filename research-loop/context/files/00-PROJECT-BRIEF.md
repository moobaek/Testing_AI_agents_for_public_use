# Project brief — factory-network logistics simulation (for research assistants)

Written 2026-11-28. This file gives background for research questions. It is a summary by the project's AI assistant; numbers come from the project's own measurement reports and are provisional (the project owner has not yet ruled on them).

## What the system is
- A discrete-event simulation ("board") of automotive inbound logistics: a hub, upstream component plants, assembly plants and a truck fleet. One time step ("tick") is 30 seconds; one run on the Leipzig board is 24,780 ticks (about 8.6 days).
- Boards are modelled on BMW Leipzig/Regensburg (main board, "EU-LEIPZIG"), Skoda Mlada Boleslav, Toyota-area Mikawa, Hyundai Asan and BMW Spartanburg.
- Plants consume material in batches; an assembly batch starts only when demand exists, the line is free and every required component is in stock. Work orders have a release tick, a quantity and a due tick.
- Trucks are driven by a dispatch rule ("tour bundle" rule plus a replenishment ranking). EU driving-time and rest rules are modelled (in ticks: 540 continuous driving, 1,080 daily driving, 90 break, 1,320 daily rest).

## The evaluation ledger (total cost)
- Line-stoppage ("idle") cost: charged every tick a plant has demand but cannot start a batch. About 54% of total cost on Leipzig.
- Tardiness ("late") cost: (ticks late) x (quantity) x (unit rate), charged once when a work order closes. About 32% on Leipzig.
- Truck own cost: wages, depreciation, fuel, wear, capital. Inventory holding, tolls, lodging.
- On-time rate (OTIF): share of work orders due inside the run that closed by their due date.
- Policies are compared on paired runs with identical random seeds, with a pre-registered plan and a written judging contract (relative cost bound, OTIF margin, no new legal violations, no new blocked work orders).

## Findings so far (provisional)
1. The dispatch score (value / time) and a stop-score variant both mis-rank because assembly needs all components at once and the value of an upstream delivery appears only downstream. Proposed replacement: score a transport plan by the difference in the stoppage + tardiness ledger between "do it" and "hold".
2. The value of truck time is not one number: 2.16 cost units per truck-tick is an average over 29 -> 40 trucks; the net saving of going to 40 trucks spans zero in absolute terms.
3. Removing the forced empty return to the hub (29 trucks, 15 seed pairs): OTIF +3.06 percentage points [+2.07, +4.11]; total cost +3.27% [-2.31, +8.82] (direction unknown); empty-return truck time 24.56% -> ~0%; share of ticks with zero idle trucks 90.35% -> 90.16%; dock waiting about 1.7x; deliveries to upstream plants +26% to +172%, to assembly plants +9% to +10%.
4. Suspected ledger flaw: a work order still open at the end of the run carries zero tardiness cost, so finishing more late orders can raise tardiness cost.
5. Plant stock is a single number per (plant, item); there is no lot identity after material enters stock.
6. A framework for partial re-simulation exists (state save/restore, copy-on-write branch, decision-diff), but globally coupled changes diverge early.

## Glossary (Korean terms used in the attached documents)
- 판 = board (one simulated scenario); 시드 = random seed; 틱 = tick (30 s); 팔 = experiment arm; 짝 = seed pair.
- 작지 (작업 지시) = work order; 정시율 = on-time rate (OTIF); 정지 비용 = line-stoppage cost; 지각 비용 = tardiness cost; 축약 장부 = reduced ledger (stoppage + tardiness).
- 허브 = hub/depot; 상류 = upstream component plant; 조립 = assembly plant; 빈 복귀 = empty return to hub; 머무름 = stay-after-tour (no forced return).
- 레버 = tunable parameter (policy lever); 기준판 = sealed baseline run; 판정 계약 = judging contract; 거꾸로 그래프 = backward graph (from ledger terms back to decisions and levers).
- 계측 = instrumentation (extra event records, behaviour unchanged); 수량 배분 = quantity allocation (bookkeeping attribution, not physical lot identity).

## How to use the attached documents
They are internal review notes in Korean. Treat numbers in them as provisional project measurements, not as published facts. Code is referenced only by file name and line number.
