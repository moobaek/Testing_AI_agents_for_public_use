# Brief — factory simulation and the AMS analysis pipeline (for research assistants)

Written 2026-11-28 by the project's AI assistant from internal review notes. Numbers are provisional project measurements.

## The simulator
- A factory simulation game (working title TAKT) that is also meant as a real factory-simulation tool. Main map: a 12-step semiconductor line — cleanroom floor: clean, resist coat, DUV exposure, develop, plasma etch, post-etch metrology; back end: dicing, die attach, wire bonding, molding, final electrical test, mark & pack. Other maps cover non-semiconductor industries.
- The simulator injects faults with realistic causes: equipment wear and drift, consumables (true life varies unit to unit, Weibull shape about 3, visible only through symptoms), recipe / setting errors, environment (temperature, humidity, particles), people moving through the cleanroom, incidents such as spills, and transport vehicles.

## AMS — the owner's analysis method
Stage order: multi-view state check (also the re-training trigger) -> information content (sets sampling interval and pattern interval) -> pattern differentiation -> re-check of information content -> PCA representative sensors -> ranking -> fishbone (hierarchical clustering of causes; alternatives within a group are interchangeable levers) -> probability tree -> optimal values -> control. Stages are built per operating state (off / idle / full power / ramp-up); thin states use baselines pre-trained on offline simulation batches (shared parameters jointly, state-specific ones individually).

## How it is scored
End-to-end funnel on injected faults (62 pinned moments, 81 scorable events): detected 59/65 -> right equipment 14/71 (42/71 if several answers allowed) -> right cause 8/71 -> linked lever 7/71 -> actually resolved 0/81.

## What a targeted test showed (20 events, 60 physics evaluations)
| cause | events | candidate exists | fault physically cleared | also passes economic clause |
|---|---|---|---|---|
| equipment | 6 | 6 | 5 (all 5 direct-maintenance cases) | 1 |
| consumable | 5 | 1 | 0 | 0 |
| people | 4 | 4 | 1 | 0 |
| incident | 3 | 3 | 0 | 0 |
| vehicle | 2 | 2 | 0 | 0 |

- Equipment faults are an aiming problem: the single candidate the product evaluates targets the true equipment in 10/62 moments; the top-ranked suspect is the true equipment in 16/92. One candidate evaluation takes about 79 s against a 2-minute budget, so only one is evaluated.
- "Resolved" requires no economic loss on every seed; 5 of 6 physically cleared faults failed that clause.
- Consumables: in 4 of 5 cases a maintenance order was already approved, leaving no lever.
- People / incident / vehicle events last a few ticks and often end by themselves.

## Design principles of the owner
- No hard-coded picks such as "top 5 stations"; which equipment and levers to test must come from the analysis itself.
- Judge upgrades against what is currently switched on, not against absolute thresholds.
- Recommendations show only adjustable values, offer alternatives, and weigh energy and cost.
