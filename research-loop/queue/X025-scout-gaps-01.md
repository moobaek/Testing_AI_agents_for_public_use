id: X025
title: 광역 운송시간의 상관과 꼬리 위험
status: collected
common: logistics-sim
domain: logistics
targets: webgpt
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #1 — 같은 도로망을 쓰는 차량들이 동시에 늦어지는 위험을 과소평가하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
ready_at: 2026-11-28 18:10
collected_at: 2026-11-28 22:47
---
Question: How should a milk-run simulator represent correlated travel-time shocks rather than independent link draws? Cover (1) departure-time information, link travel time and corridor-level delay; (2) conditional quantile models, common-factor sampling and TTTR equations; (3) measured reliability ratios and dependence by time of day and road class, including transfer limits across countries; (4) public FHWA reliability evidence and accessible routing matrices, distinguishing planned matrices from realized trajectories; and (5) replay withheld congested days and reject independence if it understates joint late-arrival probabilities beyond a preregistered tolerance. Seed sources to start from (verify them): https://www.fhwa.dot.gov/policyinformation/pubs/traffic-data-applications-highlights/traffic-data-for-performance-management.cfm ; https://ops.fhwa.dot.gov/Publications/fhwahop16089/chp4.htm ; https://registry.opendata.aws/amazon-last-mile-challenges/
