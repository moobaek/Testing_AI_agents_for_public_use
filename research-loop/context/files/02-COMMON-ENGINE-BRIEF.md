# Brief — the common physics engine (for research assistants)

Written 2026-11-28 by the project's AI assistant from the engine's own progress audit dated 2026-11-23. The engine is developed in a separate work stream; this brief may lag behind it.

## Goal
A process-independent engine: connect verified external solvers through common connectors (system networks via FMI / OpenModelica / Modelica Buildings; other specialised solvers evaluated case by case), add own compact models where needed, and complete semiconductor and non-semiconductor processes through per-process adapters. The central engine manages units, coordinates, physical time, state ownership, coupling, result validation, asset binding and replay; each process supplies materials, dimensions, boundary conditions, calibration and part links.

## Path the engine supports today
Structured input or CAD (authored in the CAD kernel "SolidCraft" or imported as STEP) -> regions and face roles -> physics model selection -> composition -> setpoint candidates under constraints -> on-screen result -> save and exact restore of intermediate state (for example run 30 s, restore, continue to 60 s with identical history).

## Verified scope (2026-11-23)
| physics | what runs | still open |
|---|---|---|
| vacuum pump-down | vessel, named ports, connections, pumps | pressure-target link, identification of flow regime |
| solid heat treatment | heat exchange, contact thermal network, boundary-temperature candidates | unknown materials, multiple heat sources, real equipment boundaries |
| porous drying | moisture diffusion, evaporation, latent heat, internal temperature | asymmetric boundaries, wider materials, measured accuracy |
| recirculating heating / drying | CAD + Modelica branch flows, section pressure loss, coupling to porous product; straight pipe, circular elbow, planar continuous piping at fixed total flow (10 g/s) | arbitrary 3-D piping, closely spaced elbows, variable fluid properties, changing boundaries |
| inlet humidity scenarios | per-candidate verdict on temperature and moisture at two declared boundaries | time-varying supply, guarantees over a continuous range |
| surface reaction / adsorption | uniform A/B surface conversion; diffusion-adsorption in blind channels of constant cross-section | arbitrary surface topology, reaction heat, reactor supply coupling, independent properties |
| public heat / moisture tests | frozen predictions versus a temperature-control lab kit (1,202 points) and a gypsum sorption table (37 points; first humidification end points RMSE 0.832 g) | gypsum desorption with thermal coupling, prior tolerances by intended use |

## Self-assessment (fixed rubric, each out of 10; total 65/100)
structured input 6 · parametric geometry 8 · CAD topology and semantics 6 · model selection 6 · automatic multi-physics composition 6 · reuse of physics execution 8 · constraint / candidate search 6 · uncertainty and feedback from measurements 4 · cross-industry end-to-end path 7 · screen and history 8. Independent experimental accuracy accepted so far: none.

## Process profiles
21 semiconductor, 51 other manufacturing and 51 planning / control-only profiles are registered and pass their existing profile tests; automatic assembly for unknown geometry is credited only where case evidence exists.
