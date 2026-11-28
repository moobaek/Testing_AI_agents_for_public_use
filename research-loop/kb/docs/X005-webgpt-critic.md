---
id: X005-webgpt-critic
question_id: X005
domain: dispatch-loading
source: webgpt-critic
title: 배차 일괄 매칭 간격
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #5 — 혼적을 위해 출발을 미루는 문제와 달리 동시에 여러 후보를 보고 차와 배송을 짝짓는 의사결정 간격 자체의 가치를 알아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X005 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X005 비판적 연구 보고서 — 공동 배차와 의도적 매칭 지연은 언제 실패하는가

조사일: 2026-11-28. 대상: TAKT 지역 자동차 부품 조달 물류 시뮬레이션. 이 문서는 일반 채팅과 웹 검색으로 작성한 반대 증거 보고서이며 Deep Research를 사용하지 않았다.

## 0. 판정 요약: 공동 최적화의 수학적 이점이 보류의 경제적 이점을 뜻하지 않는다

**현행 즉시 배차를 기본값으로 유지하고, 추가 지연 없는 공동 배정부터 분리 검증하라.** 적응형 창은 가용 트럭이 동시에 여러 적격 투어에 경쟁적으로 연결되고, 기다리는 동안 새로 관측될 정보의 가치가 기다림의 비용보다 클 때만 후보가 된다. 차량이 대부분 이미 사용 중이거나, 트레일러·도크·운전시간 제약으로 대체 가능한 간선이 적거나, 상류 필수 부품의 재고 소진이 임박했다면 적응형 보류는 오히려 나빠질 수 있다. 이는 TAKT에서 아직 검증해야 하는 가설이지 운영 결과가 아니다.

이번 보고서에서 가장 중요한 추가 반대 증거는 다음이다.

- [조건부 정리] Kakimura와 Zhu (2026), Mathematics of Operations Research: 확률적 이분 매칭의 양쪽이 모두 매칭을 시도하고 임박한 이탈을 관측할 수 있을 때의 Patient 전략과 달리, 한쪽만 매칭을 시도하는 모형에서는 Greedy와 Patient의 손실 차수가 유사하다. 저자들은 화물 교환시장을 이 경우의 예로 든다. 이는 중앙 배차가 반드시 그 모형에 속한다는 뜻은 아니다. https://doi.org/10.1287/moor.2023.0333 ; https://arxiv.org/abs/2110.10824
- [조건부 정리] Özkan과 Ward (2020), Stochastic Systems: 운전자 완전 활용 조건에서 근시안 LP 기반 정책의 점근적 최적성을 보인다. 공급이 빡빡할 때 꼭 더 복잡한 지연·전망 모델이 필요한 것은 아니라는 별도의 반대 근거다. 29대 유한기간 물류판에 관한 정리는 아니다. https://doi.org/10.1287/stsy.2019.0037
- [조건부 실증] Qin 등 (2021), Transportation Research Part C: 역사 공급 표본의 50% 이하 및 80% 이상 조건에서는 지연보다 즉시 매칭이 유리했고, 70%에서는 중간 창이 유리했다. 심한 부족·과잉 모두에서 지연 이점이 사라지는 반례다. https://doi.org/10.1016/j.trc.2021.103239 ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning
- [조건부 실증] Bao 등 (2026), Transportation Research Part C: ride-hailing에서 적응형이 최선 고정 창보다 총대기를 약 2.31% 줄였지만, 고정 15초에서 60초로 늘리면 오히려 총대기가 29.3초 늘었다. 시뮬레이터는 40 km/h 고정 속도, 5분 미매칭 취소, 지역 전체 매칭을 가정한다. 부품 운송의 분 단위 보류와 같은 실험이 아니다. https://doi.org/10.1016/j.trc.2026.105644 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf
- [반대 방향의 반례] Castillo, Knoepfle, Weyl (2025), Management Science: 부족한 공급에서 멀리 있는 차량을 무조건 즉시 보내는 정책도 공차 접근시간의 악순환을 일으킬 수 있다. 그러므로 공급 부족이면 언제나 가까운 차에 즉시 배정하라는 무조건적인 규칙도 성립하지 않는다. https://doi.org/10.1287/mnsc.2022.00096

**결론은 지연을 금지하라는 것이 아니라, 지연의 입증 책임을 분리하라는 것이다.** 적응형이 이기더라도 동일 시점의 공동 최적화에 의해 이긴 것인지, 보류로 새 정보를 얻어서 이긴 것인지, 합적 변경이나 수요 삭제 때문에 이긴 것인지 식별하지 못하면 X005의 성공으로 인정하지 않는다.

## 1. 선행 보고서와 중복 제거, 근거의 수준

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md 를 GitHub 플러그인으로 읽었다(읽은 blob SHA: 308596df7128458bde45d978db064231b084d12b). 기존의 표준 매칭 공식·구현 가이드·합적과 적재 개념 전체를 다시 설명하지 않는다. 동일 연구 질문에 필요한 최소 정의는 유지하되, 아래에서 기존 보고서에 없던 반대 문헌, 수치의 재해석, 반증 가능한 합성 사례, 데이터 결측 및 비교 오류를 집중적으로 추가한다.

분류 기준: [확립] 해당 가정 안에서의 정리 또는 공식 데이터 정의, [조건부 실증] 특정 데이터·시뮬레이터의 연구 결과, [관행] 공개된 구현 또는 현장 보고, [논쟁/전이 불확실] 증거가 다른 해석을 허용하거나 타 영역 전이가 입증되지 않음, [자체 유도/제안] 본 보고서가 명시적 가정으로 도출한 것. not found는 이번 탐색에서 근거를 찾거나 접근하지 못했다는 뜻이며 존재하지 않는다는 단언이 아니다.

### 1.1 세 시드 출처의 독립 확인

| ID | 원저자, 연도, 학술지 | 원문 확인 및 한계 |
|---|---|---|
| S1 | Hai Yang, Xiaoran Qin, Jintao Ke, Jieping Ye (2020), Transportation Research Part B: Methodological 131, 84–105, Optimizing matching time interval and matching radius in on-demand ride-sourcing markets | 지정 https://www.sciencedirect.com/science/article/pii/S0191261518311731 직접 열기 403. 색인·대학 초록 확인 https://researchportal.hkust.edu.hk/en/publications/optimizing-matching-time-interval-and-matching-radius-in-on-deman/ ; https://doi.org/10.1016/j.trb.2019.11.005 . 전문 수치와 최적 반경별 표: not found. |
| S2 | Guoyang Qin, Qi Luo, Yafeng Yin, Jian Sun, Jieping Ye (2021), Transportation Research Part C: Emerging Technologies 129, 103239, Optimizing matching time intervals for ride-hailing services using reinforcement learning | 지정 https://www.sciencedirect.com/science/article/pii/S0968090X21002527 직접 열기 403. 출판사 색인과 저자 공개 전문 §5, Table 1, Fig.10–12 열어 확인 https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; https://doi.org/10.1016/j.trc.2021.103239 . 출판본과 저자본의 페이지별 동일성: not found. |
| S3 | Yiman Bao, Jie Gao, Jinke He, Frans A. Oliehoek, Oded Cats (2026), Transportation Research Part C: Emerging Technologies 187, 105644, A timely match for ride-hailing and ride-pooling services using a deep reinforcement learning approach | 지정 https://www.sciencedirect.com/science/article/pii/S0968090X26001324 직접 열기 403. 색인과 저자 사이트 최종 PDF 확인, p.16 이미지로 Table 1–2와 Fig.11 확인 https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; https://doi.org/10.1016/j.trc.2026.105644 . |

추가 탐색: 동적 이분 매칭의 일방 시장, 정보가 없을 때의 근시안 정책, 완전 활용 상태, 공간 공급 부족과 과잉, 온라인 지연 매칭의 경쟁비, 매칭 함수의 검증, 여객 데이터의 선택편향, 실제 플랫폼의 배차 목적함수, 공개 시뮬레이터 및 RL 재현성. 출판사·저자 공개본·대학 저장소·정부 데이터 사전·공식 코드 문서를 우선했다. 대조 문헌에서 정리와 모의실험을 구분한다. 여러 검색 결과가 같은 논문을 가리키는 경우 독립 증거로 세지 않는다.

### 1.2 내부 상황은 외부 근거가 아니다

내부 출처: 프로젝트 첨부 00-PROJECT-BRIEF.md (2026-11-28, §What the system is, §The evaluation ledger, §Findings so far). 공개 URL: not found. 참조 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md . 내부 수치는 검토 중이다.

Leipzig는 1틱=30초, 종료 H=24,780틱, 약 8.60일이다. 기존 29대 빈 복귀 제거 비교에서 유휴 트럭이 0대인 틱의 비율이 90.35%에서 90.16%로 바뀌었다. 이것은 이전 정책 비교에서 관측된 시간 비율이며 모든 29대 판의 보편적인 유휴율이 아니다. 유휴 트럭이 있어도 적법한 트레일러 또는 운전자·도크가 없을 수 있다. 반대로 가용 트럭이 0인 틱이 많아도 실제 트럭 해제 시점마다 중요한 매칭 경쟁이 있을 수 있다. 90%를 곧바로 90% 공급 부족이나 지연으로 개선 가능한 상한으로 해석하면 안 된다.

현재 장부는 정지 비용, 종결 시점의 지각 비용, 차량 임금·연료·감가상각·마모·자본 비용, 재고 유지비, 통행료·숙박비 등을 사용한다. 기존 OTIF는 H 이내 due 작지 중 due 이내 종결된 비율이다. 모든 필수 부품이 모여야 생산을 시작한다. 이 구조에서 물류 평균 대기만 개선되고 상류 한 건이 차단되어 전체 조립 정지 비용이 증가할 수 있다. 이 문서는 장부·법규·외부 수요의 변경을 제안하지 않는다.

## 2. 추가 반대 증거 — 왜 결과가 모델에 따라 뒤집히는가

### 2.1 양쪽 시장의 이점을 일방 시장에 일반화할 수 없다

Naonori Kakimura, Donghao Zhu (2026), Dynamic Bipartite Matching Markets with Stochastic Arrivals and Departures, Mathematics of Operations Research, 온라인 2026-05-28, https://doi.org/10.1287/moor.2023.0333 . 출판사 초록/서지를 확인했고 2021년 공개 원문 https://arxiv.org/pdf/2110.10824 의 §1, Table 1, Theorem 3.3 설명을 읽었다. 출판 최종 전문 직접 열기는 실패했으며 공개본과 최종 정리의 세부 표현 동일성은 미확인이다. PDF 표 이미지 호출은 실패했다; 추출 본문 및 최종 초록으로 교차 확인했다.

[확립, 모형 내] 두 유형 a,b의 도착률을 각각 \(\lambda_a,\lambda_b\) (agents / normalized time), 호환 확률을 \(p\) (무차원)로 두며 이탈의 평균 시간을 1로 정규화한다. 두 유형만 연결되고 간선의 생성은 확률적이다. 손실 \(L\)은 매칭되지 못하고 떠난 에이전트의 기대 비율이다. \(d_i=\lambda_i p\), \(\Delta=|d_a-d_b|/(d_a+d_b)\).

균형인 경우 공개본이 요약한 차수는 다음과 같다(로그 인자는 생략된 차수; 유한 n에서 수치적 동등을 의미하지 않는다).

| 정보/결정 구조 | Greedy | Patient | 반대 증거 |
|---|---|---|---|
| 양쪽 모두 시도, 이탈 임박 정보 있음 | \(\Theta(1/d_a)\), 로그 인자 제외 | \(e^{-\Theta(d_a)}\) | 기다림이 유리할 수 있음 |
| 한쪽만 시도, 균형 | \(\Theta(1/d_a)\), 로그 인자 제외 | 같은 차수 | 단순 기다림은 근본 손실 차수를 개선하지 못함 |
| 이탈 임박 정보 없음 | Greedy가 거의 최적이라는 저자 결과 | 이탈 시점 기반 Patient를 같은 정보로 실행할 수 없음 | 정보 특권을 준 비교는 부당 |

출처: https://arxiv.org/pdf/2110.10824 ; https://doi.org/10.1287/moor.2023.0333 .

[자체 해석] 공장 배차는 고객과 운전자가 개별적으로 거래 시도를 하는 시장이 아니라 중앙 제어다. 요청 이벤트에서만 매칭하는 팔과 트럭 해제 이벤트에서도 매칭하는 팔은 한쪽/양쪽 시도 차이와 비슷한 구조적 차이를 낼 수 있지만 정확히 동일한 모델은 아니다. 차량 재사용, 대기 요청의 비이탈, 생산 정지 비용 및 물리 호환성이 원 논문에 없다. 따라서 이 정리를 TAKT에 직접 대입해서 지연 손해를 증명할 수는 없다. 대신 다음 반증을 설계한다: 두 종류 이벤트 모두에서 즉시 공동 배정하는 강한 기준팔을 둔 뒤, 적응형의 추가 이득만 평가한다. 사용자 측 요청 이벤트에만 반응하는 약한 기준팔과 비교해 생긴 개선을 지연의 이득으로 세지 않는다.

[자체 유도] 일회성 시장에서 신규 매칭 자원 수 \(A\), 요청 수 \(B\)라면 최대 짝 수 \(m\le\min(A,B)\). 모든 참가자를 분모로 하는 미매칭 비율은 \((A+B-2m)/(A+B)\ge |A-B|/(A+B)\). 이는 간선이 완전해도 자원 불균형을 매칭으로 없앨 수 없다는 산술 하한이다. 반복 운행하는 트럭에서는 트럭 '대수'가 아니라 각 시간창의 실현 가능한 서비스 기회를 세어야 하며, 이 하한을 29대 전체에 기계적으로 적용하지 않는다. 출처 및 비교: https://arxiv.org/pdf/2110.10824 (Theorem 3.3).

### 2.2 이탈 정보가 없으면 기다림의 가치가 약해진다

Mohammad Akbarpour, Shengwu Li, Shayan Oveis Gharan (2020), Thickness and Information in Dynamic Matching Markets, Journal of Political Economy 128(3), https://doi.org/10.1086/704761 ; 저자 공개본 https://web.stanford.edu/~mohamwad/DynamicMatching.pdf . [확립, 모형 내] 임박한 시장 이탈을 알고 대기자 풀을 활용할 때와 그 정보가 없는 경우의 최적성 차이를 분석한다. 이탈 임박을 모르면 단순 즉시 매칭이 최적에 가까워지는 결과가 있다.

[논쟁/전이 불확실] TAKT에는 확률적 승객 포기와 달리 재고 소진, due, 도크 예약, 법정 운전 한계가 있다. 예정된 due는 알려져 있지만 실제 다음 공급과 하류의 소진 시각은 정책 자체에 따라 달라진다. 실제 미래 시드의 정지 시점을 관찰해서 보류 시점을 선택한 것은 배포 가능한 정책이 아니다. 예측 모델이 다 틀린 경우에는 기다림의 이점이 반대로 나타날 수 있으므로 예측의 정확도·신뢰도별로 결과를 나눈다.

### 2.3 공급이 완전히 쓰이고 있으면 근시안 정책이 강해질 수 있다

Erhun Özkan, Amy R. Ward (2020), Dynamic Matching for Real-Time Ride Sharing, Stochastic Systems 10(1), 29–70, https://doi.org/10.1287/stsy.2019.0037 . 출판사 본문 초록 및 공개 PDF 색인 확인. [확립, 모형 내] 시간에 따라 변하는 지역별 도착률과 인내·픽업 허용 조건을 반영한 연속 LP 기반 정책에 대해 큰 시장의 점근 최적성을 보이며, 운전자가 완전히 활용될 때 근시안 LP 정책도 점근 최적이라고 보고한다. 점근 조건을 충족하지 않는 유한 29대에서의 보장은 not found.

[자체 해석] 현재 트럭이 0대일 때는 배차 연산을 늦추는 것에 의해 새 서비스 능력이 생성되지 않는다. 필요한 것은 실제 해제 이벤트를 놓치지 않는 것이다. 단, 목적지에 따른 다음 운송 기회 때문에 단순 최단거리 Greedy보다 현재 가능한 최적 배정이 유리할 수 있다. 따라서 '근시안 LP'와 '가장 가까운 차에 한 건씩 배정'을 동일한 정책으로 간주하면 안 된다.

### 2.4 공급 과잉에서는 시장을 두껍게 만드는 다른 원인이 존재한다

Mohammad Akbarpour, Yeganeh Alimohammadi, Shengwu Li, Amin Saberi (2021), The Value of Excess Supply in Spatial Matching Markets, arXiv working paper (정식 학술지 출판 확인: not found), https://arxiv.org/abs/2104.03219 ; 저자 원문 https://web.stanford.edu/~mohamwad/SpatialMatching.pdf . [조건부 정리, 프리프린트] 1차원 무작위 위치의 운전자와 순차 도착 승객, 취소 불가 매칭에서 운전자 공급이 \((1+\epsilon)n\), 승객이 \(n\), 고정 \(\epsilon>0\)이면 가장 가까운 차량에 즉시 연결하는 Greedy의 비용 상한이 \(O(\log^3 n)\)이다. 같은 균형 공급에서는 사후 최적조차 \(\Theta(\sqrt n)\) 규모의 비용을 가진다는 연구다.

이는 공급을 늘리라는 요구가 아니다. X005에서는 29대를 고정한다. 중요한 것은 공급 과잉 구간에서 작은 공차 이동 개선을 위해 의도적으로 서비스를 늦출 이유가 약할 수 있다는 점이다. 1차원 균일 위치, 독립 공간 도착, 일회성 배정을 가정한 비용 차수를 공장 네트워크의 금액 절감률로 변환하지 않는다.

### 2.5 그러나 공급 부족이라고 무조건 즉시 멀리 보내면 역시 실패한다

Juan Camilo Castillo, Dan Knoepfle, E. Glen Weyl (2025; 온라인 2024), Matching and Pricing in Ride Hailing: Wild Goose Chases and How to Solve Them, Management Science 71(5), 4377–4395, https://doi.org/10.1287/mnsc.2022.00096 ; 공개 저자 작업본 https://ssrn.com/abstract=2890666 . [조건부 실증 및 모델] 고수요에 비해 유휴 공급이 얇아지면 멀리 떨어진 수거지에 차량을 보내게 되고 접근 운행에 소비되는 차량시간이 늘면서 가용 공급을 더 감소시키는 악순환을 모델링하고 여객 시장 근거를 제시한다. 저자의 정책 처방에는 가격 조절 및 매칭 변경이 포함되지만 TAKT에서는 외부 수요·가격을 바꾸지 않는다.

[자체 유도] 유한 트럭의 대략적인 서비스 용량은 \(K=29\), 평균 투어 회전시간 \(\bar T\) (min/tour), 완전 활용 및 균질 투어라는 단순 가정하에 \(K/\bar T\) (tours/min)이다. 접근 공차가 늘어 \(\bar T\)가 커지면 용량이 감소한다. 예를 들어 합성 모형에서 29대, 회전 60분이면 0.4833 tour/min, 90분이면 0.3222 tour/min이다(자체 산술, 실제 판 측정 아님). 이 경우 소량 보류로 가까운 트럭이 실제로 해제되어 충분한 회전시간 절약이 생기면 즉시 배정보다 나을 수 있다. 단순한 보류의 반대도 반증 대상이다.

따라서 저공급 적응 규칙은 일률적으로 짧게가 아니라 다음 질문에 답해야 한다. 지금 보이는 합법 간선에 배정하는 경우와 실제로 관측 가능한 가까운 복귀 차량을 기다리는 경우 중 어떤 쪽이 상류 차단 및 장부를 악화시키는가? 다가올 실제 해제 시각을 미래 시드에서 읽는 대신 계획된 복귀의 관측 가능한 예측만 허용한다. 근거: 위 WGC 연구와 §2.3의 완전 활용 정리. 안전한 기다림의 최적 임계치: not found.

### 2.6 아무리 좋은 온라인 지연 알고리즘도 미래를 아는 오라클과 같지 않다

Tung-Wei Kuo (2025), Online Deterministic Minimum Cost Bipartite Matching with Delays on a Line, Theory of Computing Systems 69, article 28, https://doi.org/10.1007/s00224-025-10230-1 . [확립, 모형 내] 서버와 요청이 온라인으로 도착하고 거리와 대기 비용을 더하는 완전 이분 매칭에서, 기다림과 최적 교대 경로 비용에 의한 지연 정지 규칙을 분석한다. 목표가 단순 metric cost이고 모든 요청이 결국 한 번씩 매칭되는 조건이다. Yossi Azar, Ashish Chiplunkar, Haim Kaplan (2017), SODA, 1051–1061, https://doi.org/10.1137/1.9781611974782.67 ; 이분 확장 공개본 https://arxiv.org/abs/1610.05155 은 온라인 경쟁비 분석을 제공한다. [자체 해석] 거리와 기다림의 가산 metric 비용을 쓰는 경쟁비가 TAKT의 부품 보완성과 정지·지각 비용을 포괄한다는 근거는 not found. 미래 요청을 보고 사후 계산한 최대 절감액은 가능한 상한 진단일 뿐 온라인 알고리즘의 실현 성과가 아니다.

## 3. 세 시드 연구 자체의 부정적 결과와 숫자 감사

### 3.1 S1: 두 레버가 결합된 연구를 한 레버의 근거로 쓰는 오류

Yang 등 (2020), Transportation Research Part B 131, 84–105. https://doi.org/10.1016/j.trb.2019.11.005 ; https://researchportal.hkust.edu.hk/en/publications/optimizing-matching-time-interval-and-matching-radius-in-on-deman/ . [조건부 모델] 매칭 간격을 늘릴수록 가까운 매칭을 찾을 가능성이 있지만 지나치면 승객이 포기하고, 반경을 줄이면 픽업 접근거리를 줄이면서 매칭률을 떨어뜨릴 수 있다는 결과를 초록에서 확인했다.

X005에서는 반경·적재·운행거리 제한을 동결한다. S1의 공동 최적 간격 및 반경의 성과를 배정 시점만 변경한 성과로 해석하면 안 된다. 최대 허용 반경에 따른 수치 곡선, 정확한 대기 이탈 분포, 전문에서의 최적 간격 조건 및 실증 수치: not found. 공개본을 찾지 못해 정량 인용하지 않는다.

### 3.2 S2: 근균형 조건 외에서는 보류가 역효과

Qin 등 (2021), Transportation Research Part C 129, 103239. https://doi.org/10.1016/j.trc.2021.103239 ; 저자 공개본 https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning (Fig.10, §5.2.1, 각주 3).

[조건부 실증] 2011년 3월 1주 Shanghai Qiangsheng 택시 약 9,000대 궤적을 사용한 모의실험에서 표본 공급률 70%는 중간 간격이 좋은 U자형을 보였으나 50% 이하와 80% 이상에서는 총 대기 비용이 지연에 따라 증가했다. 이 비율의 분모는 역사 데이터상 공급을 100%로 한 것이고 가동률이나 적재율이 아니다. 저자는 저공급에서 미매칭 포기 때문에 남은 고객의 대기가 줄어드는 현상과 평균의 불안정을 설명한다. (위 URL §5.1, §5.2.1.)

[조건부 실증, 원저자 자체 실패] §5.2.2 및 Fig.12에서 한 평일 오전에 학습한 ACER를 다른 시간대에 적용했다. 평일 08:00과 주말 14:00에서는 고정 기준과 가까웠지만 다른 기간에는 일반화가 잘 되지 않았으며 충분한 공급에는 즉시 매칭이 적절하다고 설명한다. 원래 Actor-Critic 알고리즘은 제한적인 구획 설정 외에서 성능이 좋지 않아 Table 1 비교에서 제외되었다. 해당 실패를 전체 RL 문헌의 재현 실패라고 부르지 않는다. 원저자의 실험 내 실패 및 알고리즘 선택의 편향 위험이다. 출처: 위 URL §5.2.2.

[자체 재계산] Table 1 수치를 새로운 목적함수로 뒤집어 본다. 매칭 평균 \(M\), 픽업 평균 \(P\) 단위는 초/요청이다. 가중 대기 지표를 \(J_\alpha=\alpha M+P\) (픽업 환산 초/요청)로 정의한다. \(\alpha\)는 매칭 대기 1초에 대한 상대 비용, 무차원. 동일 평균 모집단이라는 가정에서 \(\alpha=1\)은 총대기이며 \(\alpha=4\)는 본문에 선언된 가중치 비율을 표 평균에 적용한 계산이다. 저자의 원래 시스템 전체 합산 비용을 재현한 것은 아니다.

| 비교, S2 Table 1 | 매칭 대기 M | 픽업 대기 P | J₁ | J₄ |
|---|---:|---:|---:|---:|
| 즉시 | 3.01 | 675.71 | 678.72 | 687.75 |
| 고정 40초 | 21.20 | 525.69 | 546.89 | 610.49 |
| ACER 3×2 | 26.95 | 513.22 | 540.17 | 621.02 |

출처: https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning (Table 1; \(\alpha=4\)은 §5.1). J₄는 자체 산술이다.

두 정책에서 \(M_b>M_a\), \(P_b<P_a\)라면 b의 비용이 더 낮을 필요충분조건은 다음이다.

\[
\alpha < \alpha^* = (P_a-P_b)/(M_b-M_a).
\]

ACER와 최선 고정의 경우 \(\alpha^*=12.47/5.75\approx2.17\). \(\alpha=4\)일 때 ACER는 오히려 10.53 환산초/요청 더 비싸다. 즉시와 40초 고정의 경우 \(\alpha^*=150.02/18.19\approx8.25\). [자체 산술, 원자료 동일 분모 가정] 따라서 같은 픽업 수치의 부호라도 대기 가격과 비교 상대에 따라 결론이 바뀐다. 총 대기 표에서 20.41% 감소(즉시 대비)를 읽고 우리 총비용 20% 감소라고 말할 수 없다. 차량 접근 절약과 생산의 정지·납기 비용은 동일 단위로 계산해야 한다.

각 표의 정확한 유효 요청 수, 취소를 포함한 동일 cohort의 원시 평균, 공개 평가 시드 및 독립 재실행: not found. 저자 원문과 내부 브리프만으로 TAKT의 최적 \(\alpha\)를 추정할 수 없다.

### 3.3 S3: 낮은 픽업 비용만 택하면 오히려 총대기가 늘어난다

Bao 등 (2026), Transportation Research Part C 187, 105644. https://www.fransoliehoek.net/docs/Bao26TRC.pdf (p.16, Table 1, Table 2, Fig.11); https://doi.org/10.1016/j.trc.2026.105644 . [조건부 실증] p.16 PDF를 이미지로 확인했다. 단위는 평균 초/승객, 원문은 20회 실행 평균±표준오차(SE)를 제시한다. 아래는 실패를 식별하는 데 필요한 일부 평균만 인용한다.

| 비교군 | 픽업 P | 매칭 M | 총대기 원문 | 반대 해석 |
|---|---:|---:|---:|---|
| First Dispatch | 300.7 | 1.7 | 302.4 | 즉시 약한 기준 대비 큰 개선만으로 충분하지 않음 |
| 고정 15초 | 252.0 | 16.7 | 268.7 | 가장 강한 고정 비교 |
| 고정 30초 | 245.6 | 31.1 | 276.7 | 픽업 개선에도 총대기 증가 |
| 고정 60초 | 235.4 | 62.5 | 298.0 | 픽업만 최적화하면 잘못된 선택 |
| 큐 Q=40 | 255.1 | 14.6 | 269.7 | 단순 큐 비교 |
| 큐 Q=60 | 230.3 | 50.4 | 280.7 | 더 큰 큐가 오히려 악화 |
| 적응형 PPO | 247.2 | 15.3 | 262.5 | 강한 기준과의 차이 작음 |

자체 산술: 고정 15→60초에서 픽업 16.6초 감소, 매칭 45.8초 증가, 총대기 29.3초 증가(반올림 차이 포함). 60초가 15초보다 이기려면 위 \(\alpha^*\approx0.362\)보다 작은 상대 매칭대기 가격이어야 한다. 고정 15→30초는 \(\alpha^*\approx0.444\). PPO는 즉시 대비 −39.9초(−13.19%)지만 최선 고정 대비 −6.2초(−2.31%); 원문 표의 SE는 각각 1.5초, 고정 15초 1.3초다. 동일 실행 간 공분산 및 개별 seed 차이는 not found이므로 이 두 SE로 짝 검정 p값을 꾸미지 않는다. 초록의 3.1%는 다른 비교 문맥이므로 Table 1의 2.31%와 동일 수치로 취급하지 않는다. 출처: 위 PDF §5.2–5.4.

[중요한 한계] §4와 §6에서 명시한 40 km/h의 일정 속도, 5분 동안 미매칭이면 승객 취소, 픽업 지점에서 최대 10분 대기 후 재배치, 두 명까지 합승, 공간 매칭 반경 없이 지역 전체 매칭은 의도적인 실험 단순화다. 공개 역사 자료를 이용해 생성한 환경이지 현장 배차 A/B 결과가 아니다. 저자도 교통 혼잡·운전자 행동·대규모 공간 제약·rolling insertion을 향후 연구로 명시한다. 데이터를 요청하면 제공한다고 표시되어 있으나 완전한 실험 입력의 공개 다운로드 및 독립 재현: not found. 출처 https://www.fransoliehoek.net/docs/Bao26TRC.pdf (§4, §6, Data availability).

특히 합승 표의 최선 고정 427.0초와 적응형 337.8초에는 합승 우회시간이 포함된다. 고정된 화물 투어의 내용과 정차 순서를 바꾸지 않는 X005에 그 20%대 숫자를 가져올 수 없다. 15분 창은 S3의 5분 미매칭 취소 설정을 적용하면 많은 요청이 창 마감 전에 사라질 수 있는 길이지만, 우리 외부 수요는 삭제할 수 없다. 이는 실제 부품 취소율을 주장하는 것이 아니라 모델 규칙의 차이를 지적한 것이다.

### 3.4 운영 경험은 왜 목적함수와 기준팔이 중요한지 보여 준다

Zhiwei (Tony) Qin, Xiaocheng Tang, Yan Jiao, Fan Zhang, Zhe Xu, Hongtu Zhu, Jieping Ye (2020), Ride-Hailing Order Dispatching at DiDi via Reinforcement Learning, INFORMS Journal on Applied Analytics 50(5), 272–286, https://doi.org/10.1287/inte.2020.1047 ; https://pubsonline.informs.org/doi/full/10.1287/inte.2020.1047 .

[관행 및 현장 보고] DiDi는 중앙 배칭과 할당에 대한 운영 경험을 설명한다. 단순 금액 최대화는 높은 요금의 주문에만 차를 보내 짧은 주문을 반복 배제할 수 있어 접근거리를 기본 점수로 사용했고, 짧은 배치 창은 미래 수요를 충분히 보지 못하지만 너무 길면 응답성이 나빠진다고 설명한다. 개선된 장기 가치 모델의 A/B 성과는 배치 간격만의 통제 효과가 아니다.

[자체 해석] TAKT도 부품 단가가 큰 운송만 선호하거나 독립 요청의 단독 한계 비용만 사용하면 상류 보완 부품을 계속 제외할 수 있다. 이 문제는 창을 길게 해서 해결하는 것이 아니라 동일 점수로 즉시 공동 배정과 지연 공동 배정을 비교한 뒤, 점수 편향을 별도 실험에서 검증해야 한다. 기존 점수를 교체하는 동시에 창을 바꾸면 원인 식별에 실패한다.

Chiwei Yan, Helin Zhu, Nikita Korolko, Dawn Woodard (2020), Dynamic pricing and matching in ride-hailing platforms, Naval Research Logistics 67(8), 705–724, https://doi.org/10.1002/nav.21872 . [관행 및 조건부 실증] Uber의 dynamic waiting 논의는 합승의 대기·보행·동적 가격을 함께 고려한다. 이를 화물 합적 고정·외부 수요 고정의 단일 레버 효과로 읽는 것은 잘못이다. X005에서 가격, 외생 수요, 보행/수거지 변경, 합승/합적 변경은 모두 제외한다.

## 4. 반증 가능한 수학 모델: 무엇을 기다리는가

아래는 위 이론 및 기존 일반 보고서의 배정 구조에 대한 자체 정의·유도다. 수식은 프로젝트 시험 명세이며 기존 엔진이 이 수식을 구현했다고 주장하지 않는다. 참고: https://doi.org/10.1287/moor.2023.0333 ; https://doi.org/10.1287/stsy.2019.0037 ; https://doi.org/10.1007/s00224-025-10230-1 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md .

### 4.1 결정 시점과 정보 집합: 미래를 엿보는 순간 실험은 무효

\(t\)는 틱, \(h=0.5\) min/tick, \(\mathcal F_t\)는 t까지 실제 공개된 정보(현재 자원, 이미 알려진 운행 계획·발행 주문·실제 도크 예약)다. 결정 시점 \(e_k\)는 요청 발행, 트럭 실제 해제, 트레일러 변경, 제약 상태 변경 또는 창 타이머에서 배정 또는 보류를 선택하는 시각이다. 매칭을 보류해도 물리 시계, 생산, 법정 운전·휴식 시계, 기존 장부는 계속 간다.

\[
I_t=\{i:\ a_i\le t,\; \mathrm{known,\ eligible,\ uncommitted}\},\qquad
R_t=\{r:\rho_r\le t,\; \mathrm{released,\ pending,\ uncommitted}\}.
\]

\(i\)는 실제 적격 자원 조합의 ID, \(a_i\)는 운행 가능 틱. \(r\)는 운송 요청 ID, \(\rho_r\)는 실제 발행 틱이다. \(B_t\)는 기존 묶음 생성기에서 이미 공개된 고정 투어 목록으로 각 투어 b의 포함 요청 집합 \(R_b\)와 정차 순서가 잠겨 있다. 아직 발행되지 않은 요청과 실제 미해제 차량을 후보에 넣지 않는다. 알려진 예정 복귀는 예측 입력에만 사용하고 선예약은 기존 엔진이 모든 팔에 동일하게 허용하는 경우로 한정한다.

\(A_{ib}(t)\)는 차량, 운전자, 트레일러, 화물 배치, 정차 순서, 도크 및 법적 일정이 모두 적합할 때 1, 아니면 0이다. 도중 정보가 새로 들어올 때 가능한 간선이 추가될 수도, 이미 가능했던 간선이 삭제될 수도 있다. 따라서 그래프가 단조롭게 커진다고 가정하지 않는다.

기다림 동안 들어오는 정보는 신규 발행, 실제 하역·휴식·트레일러 해제, 도크 상태, 재고 소비, 생산 진행, 고장 발생이다. 이 중 현 시점에서 관측 가능한 것만 사용한다. 지연 중에 기회가 사라지는 사건도 동등하게 기록한다.

### 4.2 즉시 공동 최적화의 수학적 보장은 제한적

\[
M_t=\max_{x\in\{0,1\}}\sum_{i,b}w_{ib}(t)x_{ib},\quad
\sum_bx_{ib}\le1,\quad\sum_ix_{ib}\le1,\quad x_{ib}\le A_{ib}(t).
\]

\(x_{ib}\)는 확정 여부, \(w_{ib}\)는 기준과 동일한 배차 점수 단위(가능하면 비용 CU, 그렇지 않으면 명시된 점수 단위)다. 같은 후보·같은 가산 점수·같은 제약의 Greedy 할당은 위 최적값을 초과하지 못한다. 이 부등식이 실제 장부 개선을 보증하지는 않는다. 최소 양의 픽업 비용만 합하고 모두 \(\le1\)로 두면 공집합이 최적이므로, 최소화 방식에는 미배정 비용 또는 카디널리티 목적을 명시한다. 기존 일반 보고서도 S3의 인쇄 식 (22)–(25)에서 이 검증 필요성을 지적했다. 실제 저자 구현이 무배정으로 동작한다는 증거는 not found. https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html .

자원 조합과 겹치는 고정 후보에는 집합 패킹을 사용한다.

\[
\max_y\sum_{k\in K_t}v_ky_k,\quad
\sum_{k:u\in U_k}y_k\le1\ \forall u,\quad
\sum_{k:r\in R_k}y_k\le1\ \forall r,\quad y_k\in\{0,1\}.
\]

\(k\)는 고정 투어와 호환 자원 조합의 실행 후보, \(U_k\)는 같은 시점에 독점되어야 하는 트랙터·트레일러·운전자·기존 독점 예약, \(R_k\)는 요청 ID 집합이다. \(v_k\)는 후보의 동일 점수 단위. 법적/물리 부적합 후보는 처음부터 제외한다. 적재 규칙이 고정된 상태에서는 기존 후보 열을 선택할 뿐 새 화물 묶음을 만들지 않는다. 서로 다른 시간대의 자원 예약은 기존 예약 겹침 제약을 따르며 이 단일 시점 식으로 전체 일정을 대신하지 않는다. 구현 참고 https://developers.google.com/optimization/assignment/assignment_teams .

[실패 모드] 개별 이득 가산성. 두 부품 A,B가 함께 있어야 공장 가동이 가능하고 각각 한 건만 운송할 때 정지 비용 감소가 0, 두 건 모두 운송할 때 100 CU 감소인 합성 예를 생각하자. \(v_A=v_B=0\)이면 가산 최대화가 0점인 무배정을 선택할 수 있지만 실제 공동 이득은 100 CU다. 반대로 같은 정지 위험 100 CU를 두 요청에 각각 부여하면 200 CU라고 과장한다. 일반적으로 상호작용은 \(\eta(A,B)=G(\{A,B\})-G(\{A\})-G(\{B\})+G(\emptyset)\) (CU)이다. \(\eta\ne0\)이면 가산 가중치는 실제 장부의 표현으로 불완전하다. 이는 내부 생산 배치 구조를 이용한 합성 반례이며 실제 점수의 오류 크기는 not found.

### 4.3 기다림의 비용과 정지 규칙

요청 r의 발행 \(\rho_r\), 배정 확정 \(m_r\), 최초 수거 \(p_r\), 최종 납품 \(z_r\), 모두 틱.

\[
W^m_r=m_r-\rho_r,\quad W^p_r=p_r-m_r,\quad W^z_r=z_r-\rho_r.
\]
\[
W(t,t+\delta)=\sum_{u=t}^{t+\delta-1}\sum_{r\in R_u}c_r(u)
\]

\(c_r(u)\)는 CU/(request·tick)으로, 기존 장부의 한계 지연 손실을 추정한 진단 계수다. 새 비용 항목으로 장부에 추가하지 않는다. 실제 지연 손실은 전체 생산·운행의 상호작용을 포함하므로 요청별 단순 합이 중복될 수 있다.

[자체 유도] 최적 정지는 정적 \(M_t\)가 아니라 남은 기간의 가치를 포함한다. 현재 관측 상태 \(s\), 실행 가능한 배정 x, 다음 상태 \(S'\), 기존 장부의 다음 한 틱 발생 비용 \(C_t(s,x)\) (CU), 남은 비용 가치 \(V_t\) (CU)에 대해:

\[
V_t(s)=\min\left\{\min_{x\in X(s),\,x\ne0}
E[C_t(s,x)+V_{t+1}(S')\mid\mathcal F_t],\
E[C_t(s,0)+V_{t+1}(S')\mid\mathcal F_t]\right\}.
\]

0은 이번 틱에 신규 확정을 하지 않는 hold이며 기존 차량 운행을 정지시키는 행동이 아니다. \(V_H=0\)은 현행 종료 장부와 같은 경계일 때만 사용한다. 미종결 지각을 추가하는 진단은 별도 계산한다. 같은 상태에서 이미 진행 중인 투어는 변경하지 않는다. 불확실한 모델을 통해 얻은 예측 비용이며, 정확한 전역 V를 알고 있다는 가정은 하지 않는다.

실용적인 한 틱 보류 조건은 다음과 같이 보수화한다.

\[
\mathrm{hold}\ \Leftrightarrow\
\widehat B_\delta-\widehat L_\delta > u_\delta+\epsilon,\quad
\delta\le \min(D_{\max},D_{\rm safe})
\]
\[
\tau=\inf\{t\ge e_k:\ \widehat B_\delta-\widehat L_\delta\le u_\delta+\epsilon
\ \lor\ t-e_k\ge D_{\max}\ \lor\ \mathrm{unsafe}(s_t)\}.
\]

\(\widehat B_\delta\)는 보류 뒤 새 정보로 얻을 추가 배정/회전 이득, \(\widehat L_\delta\)는 그 사이 놓친 서비스와 기존 장부의 손실, \(u_\delta\)는 불확실성 여유, \(\epsilon\ge0\)는 복잡성의 최소 경제성 문턱, 모두 CU. \(\delta,D_{\max},D_{\rm safe}\)는 틱, D_safe는 가장 위험한 서비스의 보수적 보류 한계이다. 음수 또는 미추정이면 보류하지 않는다. 하드 마감이 없는 운송에서도 상류 재고 위험은 장부 추정으로 반영한다. 다른 논문 알고리즘을 그대로 구현한 것이 아닌 실험 제안이다.

\[
D_{\rm safe}=\min_{r\in R^{\rm urgent}_t}(\underline d_r-t-\overline \ell_r)
\]

\(\underline d_r\)는 위험을 피하기 위해 필요한 보수적 완료 목표 틱, \(\overline \ell_r\)는 해당 목표까지의 보수적 실행시간(틱). 여러 요청을 동시에 처리할 수 없으면 이 단일 요청 여유만으로 안전을 보증하지 않는다. 실제 재고 소비의 변동과 경쟁 자원 때문에 재검증이 필요하다. 위험 예측 모델·실제 기준값은 not found. 추정치를 정확한 hard deadline이라고 위조하지 않는다.

### 4.4 새 후보 개수와 배정 가치가 비례하지 않는 반례

[자체 합성 예, CU·틱은 가상의 값]

- 두 트럭과 두 고정 투어가 동시에 공개됐고 점수 행렬이 [[9,8],[8,0]]일 때 즉시 순차로 9를 고르면 총 9, 즉시 공동 배정은 16이다. 보류해서 새 정보가 전혀 없으면 7의 이득은 공동 배정의 것이지 지연의 것이 아니다.
- 현재 A 차량이 X만 수행 가능하고 그 외 모든 신규 요청이 A와 비호환이라면 후보 요청이 100개 더 쌓여도 X의 선택은 바뀌지 않는다. X를 2틱 지연하고 대기 한계 비용이 3 CU/tick이면 추가 정보 가치 0, 손실 6 CU다.
- 한 차량만 가용하더라도 2개 요청 중 하나만 수행할 수 있다면 현재 선택에는 경쟁이 있다. 따라서 최대 매칭 크기 1 또는 유휴 차량 1이라는 이유만으로 가치가 0이라고 결론 내릴 수 없다.
- 즉시 X를 맡긴 뒤 곧 공개되는 Y에 대체 차량이 없어지는 반례도 있다. 그러나 당시 Y가 아직 발행되지 않았으면 사후 최적화의 이점만 확인할 수 있다. Y의 도착 위험을 사전 예측한 경우만 온라인 정책의 후보로 인정한다.

이 사례들의 외부 실측값은 not found. 참고할 이론은 https://doi.org/10.1086/704761 ; https://doi.org/10.1287/moor.2023.0333 ; https://doi.org/10.1007/s00224-025-10230-1 .

## 5. 물리 적합성 때문에 '더 큰 매칭 풀'이 허상이 되는 실패

### 5.1 출발 시 허용 적재가 모든 정차의 허용 적재를 뜻하지 않는다

Hanne Pollaris, Kris Braekers, An Caris, Gerrit K. Janssens, Sabine Limbourg (2016), Capacitated vehicle routing problem with sequence-based pallet loading and axle weight constraints, EURO Journal on Transportation and Logistics 5(2), 231–255, https://doi.org/10.1007/s13676-014-0064-2 ; https://orbi.uliege.be/handle/2268/172904 . 기존 일반 보고서에서 사용한 근거이므로 반복 설명 대신 정차 이후의 반증 입력을 추가한다.

[자체 유도] 정차 j의 화물 상태는 \(L_j=(L_{j-1}\setminus D_j)\uplus P_j\). \(P_j,D_j\)는 수거·하역 화물의 ID 및 수량이고 하역 대상이 현재 적재에 존재해야 한다. \(M_j=\sum_{\ell\in L_j}m_\ell\) (kg), \(V_j=\sum_{\ell\in L_j}v_\ell\) (m³), 총 조합 질량은 트랙터·트레일러 공차질량과 M_j의 합이다. 물리·법적 검사에 모두 통과해야 \(A=1\)이다.

다음은 중량이 감소했는데 지지 하중이 오히려 증가하는 단순 정역학 반례다. 실제 장비 제원 또는 합법 한계가 아니다. 트레일러 지지점 A,B의 위치를 0,4 m라 하고 트레일러 공차 등가 질량 4 t 중심이 x=2m, 앞쪽 오버행 화물 2 t의 중심이 x=−1m, 뒤쪽 화물 3 t의 중심이 x=4m라 가정한다. 양 지지점 허용 상한은 각각 5.0 t, 4.8 t(합성).

\[
F_A+F_B=g\sum_a m_a,\quad F_B l=g\sum_a m_a x_a,\quad
F_A/g=\sum_a m_a-F_B/g .
\]

\(l=4\) m, \(g\)는 m/s², \(F_A,F_B\)는 N (t 입력은 kg으로 바꿔 계산), 표의 \(F/g\)는 t 환산 질량이다.

| 상태 | 총 질량(트레일러 등가 t) | A 환산 t | B 환산 t | 기대 |
|---|---:|---:|---:|---|
| 출발 | 9 | 4.5 | 4.5 | 통과 |
| 앞쪽 2 t 화물 하역 직후 | 7 | 2.0 | 5.0 | B 상한 4.8 초과로 실패 |
| 다음 정차에서 뒤쪽 3 t 하역 | 4 | 2.0 | 2.0 | 통과하더라도 앞선 위반은 없어지지 않음 |

출처: 위 Pollaris 논문의 제약 문제와 자체 정역학 유도. B의 실제 법정 상한은 차량·국가·축 구성에 따라 다르며 4.8 t는 합성값이다. 이 사례의 목적은 질량 검사를 통과한 간선이라도 중간 정차에서 실패하도록 만드는 것이다. 트랙터 차축은 별개로 킹핀 반력 및 자체 공차 하중을 전달받으므로 실제 엔진에서 별도의 지지·축군 계산과 확인이 필요하다. 실차·트레일러별 다정차 중간 축중 측정 데이터와 정답지: not found.

### 5.2 시간창·법규 위반을 비용 개선과 상계하지 않는다

[공식] Regulation (EC) No 561/2006, Articles 6–8: 일반 9시간 일일 운전(일부 10시간 연장), 4.5시간 운전 뒤 45분 휴식, 일일·주간 휴식 등. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en . X005는 기존 판에 구현된 제약을 유지하며 해당 EU 규칙을 다른 국가 판에 덮어쓰지 않는다. 현재 모델은 내부 브리프에서 연속 540틱, 일일 1080틱, 휴식 90틱, 일일 휴식 1320틱을 명시한다. 이 숫자가 전체 법 준수를 뜻하지는 않는다. 휴식 자격을 갖추지 않은 도크 대기나 차량 작업을 단순 대기라는 이유로 휴식으로 새로 인정하지 않는다.

[자체 유도] 정차 j의 도착 \(T_j^a=T_{j-1}^{dep}+\tau_j+h_j\), 시작 \(T_j^s=\max(T_j^a,E_j)\), 완료 \(T_j^{dep}=T_j^s+u_j\), 모두 틱. \(\tau_j\)=운행, \(h_j\)=필수 휴식·기타 선행 지연, \(u_j\)=서비스, \(E_j\)=최소 시작, \(L_j^{time}\)=기존 마감. 기존 계약이 시작 기준이면 \(T_j^s\le L_j^{time}\), 완료 기준이면 \(T_j^{dep}\le L_j^{time}\). hard 제약은 비용과 교환하지 않는다.

합성 예: 트럭의 남은 합법 운전이 3틱, 투어의 다음 필수 이동이 4틱, 허용 시간창 내 실제 적법 휴식이 불가능하면 배정하지 않는다. 보류 중 1틱이 흘렀다고 운전시간 카운터를 임의 초기화하면 위반을 숨긴 것이다. 정차마다 실제 트랙터/운전자 ID, 트레일러 ID, 화물 ID 및 하중, 운행·휴식 상태를 갱신해 재검사한다. 임의의 차량 재결합도 금지한다.

## 6. 공개 데이터와 참조 구현: 재현할 수 없는 것은 무엇인가

### 6.1 공개 기록은 대부분 요청-서비스 전체 로그가 아니다

| 자료(제공자) | 확인된 내용 | X005에 부적합한 점 및 용도 |
|---|---|---|
| NYC TLC Trip Record Data / HVFHV | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://home4.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_hvfhs.pdf | S3와 기존 보고서의 자료. HVFHV의 request_datetime 및 pickup_datetime으로 요청→픽업 총시간을 계산할 수 있지만 매칭 확정 시각과 모든 미서비스 요청, 모든 가용 차량의 실시간 상태는 not found. 운행시간·OD 보정용. |
| Porto Taxi Service Trajectory, Moreira-Matias, Ferreira, Mendes-Moreira 등, UCI Machine Learning Repository (2013 생성/2015 공개 챌린지) | https://doi.org/10.24432/C55W25 ; https://archive.ics.uci.edu/dataset/339/taxi%2Bservice%2Btrajectory%2B%20prediction%2Bchallenge%2Becml%2Bpkdd%2B2015 | 공식 설명 442대, 1,710,671개의 완료 운행, 궤적 간격 15초, 중앙 배차/승차장/거리 호출 유형 구분, 결측 있음, CC BY 4.0. 완료된 운행이 단위이므로 배차 전 취소·미서비스·전체 유휴 상태의 정답지가 아니다. 링크 이동시간과 궤적 처리 테스트용. |
| Chicago Taxi Trips (2013–2023), City of Chicago | https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew | 당국 신고 기록. 시각은 가장 가까운 15분으로 반올림되며 일부 신고 누락 및 지역 정보 비공개가 있다. 1분·5분 창의 매칭 효과를 이 자료로 실측 비교할 수 없다. 지역별 집계·누락 및 거친 시간 해상도의 음성 대조로 사용. |
| Chicago Transportation Network Providers Trips (2018–2022), City of Chicago | https://data.cityofchicago.org/Transportation/Transportation-Network-Providers-Trips-2018-2022-/m6dm-c72p | 규정상 보고된 호출 서비스 운행의 기록. 시간 15분 반올림. 정밀 매칭 창 식별 불가. |
| S2 Shanghai 원시 택시 상태·궤적 | https://doi.org/10.1016/j.trc.2021.103239 | 저자가 사용한 정확한 데이터/평가 시드 전체의 공개 다운로드: not found. |
| S3 Manhattan 생성 데이터 | https://www.fransoliehoek.net/docs/Bao26TRC.pdf | 저자의 data availability는 요청 시 제공. 원시 취소 시간 및 생성 차량·승객의 전체 동일 입력 공개 파일: not found. |

[자체 유도] 완료 건만 남기는 표본에서

\[
\bar W_{\rm served}={\sum_{r\in R}1_{\{z_r<H\}}(z_r-\rho_r)\over \sum_{r\in R}1_{\{z_r<H\}}}
\]

은 완료된 요청의 조건부 평균이다. \(R\)은 동일 기준 기간의 발행 cohort, 시간은 틱. 분모 0이면 NA. 이것만 보고 전체 지연이 줄었다고 말할 수 없다. 예: 요청 2건 중 즉시는 각각 2,8틱 후 완료해 평균 5틱. 보류 정책은 한 건을 3틱에 완료하고 다른 한 건은 H에서 20틱째 미완료라면 완료자 평균은 3틱으로 좋아 보이지만 서비스율은 100%→50%, 절단 포함 평균 하한은 (3+20)/2=11.5틱이다. 자체 합성 예이며 택시나 공장 실측이 아니다.

\[
\bar W^{\rm obs}_H={\sum_{r\in R}(\min(z_r,H)-\rho_r)\over |R|},\quad
S_H={\#\{r:z_r<H\}\over |R|}.
\]

미완료의 z는 +∞로 표현하고 \(\min(z,H)\)로 절단한다. 종료 경계의 동시 사건 처리는 기존 엔진의 정의와 일치시키며 여기서는 [0,H) 예시다. \(\bar W^{obs}_H\)는 실제 전체 완료시간의 하한이며 대기 해결을 의미하지 않는다. 정책별 endogenous 운송 요청 발생이 다르면 외생 작지 cohort를 주 판정으로 쓰고 운송 cohort 차이도 별도 기록한다. 출처: 위 공식 데이터 정의와 S2 저공급 포기 설명 https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning .

### 6.2 새 공개 시뮬레이터 및 검증 자료

Shuqing Wei, Siyuan Feng, Jintao Ke, Hai Yang (2022), Calibration and validation of matching functions for ride-sourcing markets, Communications in Transportation Research 2, 100058, https://doi.org/10.1016/j.commtr.2022.100058 ; https://www.sciopen.com/article/10.1016/j.commtr.2022.100058 . 저자들은 다양한 공급·수요 조합의 420개 시나리오에서 7개 매칭 함수의 적용성을 비교한다. 공개 초록에서 확인한 숫자다. 각 함수의 특정 오차표와 어느 함수가 TAKT에 최적인지: not found. 논문의 재현 패키지 배포 페이지와 코드 README를 별도로 확인했다. 실제 재실행하지 않았다.

| 참조 | 새로 찾은 근거 및 실패 검증 용도 | URL |
|---|---|---|
| Wei 등 (2022) 자료 패키지 | ETS-Data가 논문 replication package로 명시, 다운로드 항목 및 별도 설명 문서 표시. ZIP의 실제 내용/재실행은 미검증. 매칭률·픽업·대기 함수의 조건별 검증 후보 | https://ets-data.sciopen.com/ETSD.2022.9190002 ; https://doi.org/10.26599/ETSD.2022.9190002 |
| HKU simulator-matching-function-validation | README에 주문 생성, 매칭, 운전자 순회·수거·납품, 승객 포기 시뮬레이션 및 Python 3.8 명시. 포기 로직을 껐을 때 결과를 비교하는 대조용. 정확한 라이선스 및 논문의 전 결과 재현 여부: not found | https://github.com/HKU-Smart-Mobility-Lab/simulator-matching-function-validation |
| Feng, Chen, Zhang, Ke, Zheng, Yang (2024), A multi-functional simulation platform for on-demand ride service operations, Communications in Transportation Research 4, 100141 | 실제 도로망 기반 공개 환경, 매칭·재배치·가격을 분리 시험할 수 있는 참조. README에는 MIT 표시, 매칭 가중치의 여러 알고리즘이 명시되어 있다. 가격·재배치를 고정하고 매칭 타이밍만 교체하는 검증에 적합한 후보이며 화물 물리 모델 아님 | https://doi.org/10.1016/j.commtr.2024.100141 ; https://github.com/HKU-Smart-Mobility-Lab/Transportation_Simulator |
| 동일 프로젝트 API 문서 | 단계별 dispatch, 고객/운전자 반응, 주문 부트스트랩, 재배치, 상태 갱신, online/offline 업데이트. 순서가 다르면 결과가 바뀔 수 있는 실험 위험을 명시적으로 확인할 수 있음 | https://github.com/HKU-Smart-Mobility-Lab/Transportation_Simulator/blob/main/api_doc.md |
| Bao 등 (2026) 저자 코드 | 타이밍 환경과 고정 기준을 비교하는 출발점. 기존 보고서 확인 자료. 원 논문과 같은 데이터·seed 및 실행 동일성, 재사용 라이선스: not found | https://github.com/baoyiman/A-Timely-Match-A-Deep-Reinforcement-Learning-Approach-for-Ride-Hailing-and-Ride-Pooling-Services ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf |

공개 문서/코드 존재 확인은 실행 성공이나 논문 재현을 보장하지 않는다. 외부 코드를 설치하거나 변환하지 않았다. 연구 패키지는 참고이며 X005의 실제 29대 성과는 현재 TAKT 엔진에서 검증해야 한다. 데이터 해상도, 시간대, 취소·미서비스 분모, 입력 SHA, 코드 버전, 라이선스, 난수 스트림을 봉인한다. 가격이나 수요가 달라진 실험은 별도 arm이다.

### 6.3 재현 실패를 사실처럼 만들어내지 않는다

Peter Henderson, Riashat Islam, Philip Bachman, Joelle Pineau, Doina Precup, David Meger (2018), Deep Reinforcement Learning that Matters, AAAI-32, https://arxiv.org/abs/1709.06560 ; https://ojs.aaai.org/index.php/AAAI/article/view/11694 . Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc G. Bellemare (2021), Deep Reinforcement Learning at the Edge of the Statistical Precipice, NeurIPS 34, https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html .

[조건부 실증/방법론] 이 연구들은 RL 벤치마크에서 소수 학습 실행, 구현 차이 및 분산을 무시한 점추정 비교의 문제를 제시한다. 이는 X005의 S2/S3에 대한 직접적인 재현 실패 논문이 아니다. S2의 특정 다른 시간대 실패는 원저자의 자체 보고, S3의 제한 조건은 원저자의 자체 보고다. S2/S3의 독립 재현 논문, 공식 철회, 오류 정정, 공개 코드 실행 실패를 입증한 제3자 보고서: not found. 이 부재를 실패의 증명으로 사용하지 않는다.

[제안] X005 첫 실험은 규칙 기반 적응 창이다. RL을 시험한다면 평가 난수와 학습 난수를 별도 분리하고 학습 seed도 여러 개 사용한다. 가장 잘 나온 체크포인트 하나만 선택해 고정 기준과 비교하지 않는다. 최선 고정 창의 선택도 개발 집합에서만 이루어져야 한다. RL을 추가할 경제적 이득이 있는지 자체 반증 조건으로 둔다.

## 7. 29대 반증 실험 설계

### 7.1 팔 정의 및 금지 사항

모든 팔: 29대, 동일 판·초기 상태·시드·외부 수요·외생 시간 충격·기존 비용 장부·물리/법규·투어 묶음 생성 규칙·이미 형성된 투어의 화물 ID와 정차 순서·배차 점수/예측 버전 유지. 이동시간과 계산시간을 임의로 0으로 놓지 않는다. 외생 충격은 이벤트/자원별 난수 키로 대응시키는 방안을 권고한다. 내부 근거: 00-PROJECT-BRIEF.md (공개 URL not found); 기존 실험 틀 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md ; 공통 난수의 조건은 Paul Glasserman, David D. Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

| 팔 | 매칭 시점 | 반증 목적 |
|---|---|---|
| P0 | 기존 사건 기반 순차 배차 그대로 | 현재 운영 기준 |
| P1 | 모든 기존 사건을 처리한 동일 틱 스냅샷에서 추가 지연 0 공동 배정 | 최적화만의 강한 기준; 기존 틱보다 빠른 물리 진행 없음 |
| P2 | 고정 1분=2틱 | 짧은 보류도 순이득이 없는지 |
| P3 | 고정 5분=10틱 | 가용 공급과 상류 재고에 대한 지연 스트레스 |
| P4 | 고정 15분=30틱 | 장시간 지연의 실패 조건 탐지, 추천 기본값 아님 |
| P5 | 매 틱/기존 결정 사건마다 평가하는 적응 트리거; 최대 30틱, 위험 시 무지연 | 강한 P1 및 개발 집합에서 선택한 고정팔 대비 추가 이점 |

P2–P4는 run 시작 기준 고정 그리드의 마감에 공동 배정을 실행하는 순수 스트레스 팔로 제안한다. 긴급 우회 배정은 P5에 포함하되, 모든 팔에 이미 존재하는 법적·안전상의 기존 복구를 제거하지 않는다. 고정 창의 위상은 0으로 봉인하고 추가 분석에서만 위상을 바꾼다. 고정 팔에서 기다리다 하드 시간창이 지나면 무효 간선을 삭제하되 요청을 없애지 않는다. 원인이 정책 지연이라면 실패로 기록한다. 순수 고정 팔과 같은 안전 우회가 있는 고정 팔은 서로 다른 정책이므로 추가 실험으로 분리한다. P5의 30틱 한계는 15분 스트레스 조건에 맞춘 제안값이며 외부 입증된 안전값이 아니다.

투어 묶음 동결의 두 층: (i) 실제 전판 비교에서는 동일 생성기 버전과 입력 규칙, 이미 발행한 투어의 내용/순서 잠금. 정책이 생산·재고에 영향을 주어 이후 내생 요청이 달라지는 것을 허용하되 외부 작지 및 수요는 동일하다. (ii) 메커니즘 실험에서는 같은 관측 스냅샷에서 정확히 동일한 후보 묶음과 ID·해시를 고정해 배정만 비교한다. 외부 demand를 같게 하는 것과 모든 내생 투어까지 사후 강제로 같은 목록으로 만드는 것은 다르다. 후자의 고정 리플레이는 별도 진단이지 전판 인과효과가 아니다.

실제 현행 엔진 API·기존 동시 사건 처리 순서·선예약 여부·묶음 버전·정확한 판정 마진: not found. 구현 전 현행 기준판의 해시와 계약을 확보해야 한다.

### 7.2 적응이 존재해야 할 조건의 직접 계측

\[
\phi_t={|E_t|\over |I_t||B_t|},\quad
\kappa_t={\nu(G_t)\over |B_t|},\quad
\gamma_t={\#\{b:\deg(b)\ge2\}\over |B_t|}.
\]

\(E_t\)는 적법 간선 집합, \(G_t\)는 적합 그래프, \(\nu\)는 최대 카디널리티(겹치는 자원에는 set packing의 가능한 투어 수), \(\deg(b)\)는 투어 b에 대한 적격 차량 조합 수. 모든 비율 분모 0은 NA, 값은 무차원. \(\phi,\kappa,\gamma\) 각각은 밀도, 최대 커버, 대체 자원 비율이고 서로 같지 않다. 단 한 차량이 여러 요청을 놓고 경쟁하는 경우가 있으므로 \(\gamma\)만으로 보류 이득을 단정하지 않는다.

\[
U_0={\sum_{t=0}^{H-1}1_{\{|I_t|=0\}}\over H},\quad
D_{\rm opp}={\sum_{t=0}^{H-1}1_{\{\mathrm{hold}_t\land\nu(G_t)>0\}}\over H}.
\]

\(U_0\)는 시간 가중 무가용 비율, \(D_{\rm opp}\)는 서비스할 기회가 있지만 의도 보류한 틱 비율. 후자는 전체 요청 대기 면적과 다르다. 그래프 구성과 계산 시점은 모든 팔 공통. 가용 트럭 대수, 적격 자원 조합 수, 경쟁 그래프 밀도, 트레일러 부족/도크 부족/운전시간 부족의 차단 사유를 분리한다.

필수 분류: 무가용, 공급 우위, 요청 우위, 희소 호환, 독점 트레일러, 재고 소진 임박, 정보 도착 없음, 예상 복귀 지연. '근균형'은 단순 차량·요청 수가 비슷하다는 것 외에 실제 대체 간선과 서비스 기회가 존재하는지도 포함해야 한다. S2의 공급 표본 70%는 TAKT의 임계치로 쓰지 않는다. 시간 가중 분포와 의사결정 사건 가중 분포를 모두 제시한다. 참고 https://doi.org/10.1287/moor.2023.0333 ; https://doi.org/10.1287/stsy.2019.0037 ; https://doi.org/10.1016/j.trc.2021.103239 .

### 7.3 기다림 손실과 정보 이득을 분리

동일 스냅샷, 동일 외생 미래 분기, 동일 전망 길이에서 다음 정책을 시도한다. 실제 정책은 미래 시드를 볼 수 없으며 이 분기는 평가용이다.

I: 현재 후보로 지금 공동 배정.
H: 지금 가능한 동일 계획을 \(\delta\)틱 늦춰 실행. 새 하드 위반이 생기면 위반 계획을 강행하지 않고 실패 이유를 기록한 뒤 공통 기존 복구.
J: \(\delta\)틱 뒤 새로 공개된 후보에서 같은 솔버로 재배정.

\[
L_\delta=C_H-C_I,\quad B_\delta=C_H-C_J,\quad
G_\delta=B_\delta-L_\delta=C_I-C_J .
\]

\(C\)는 같은 기존 장부의 동일 전망 기간 총비용 CU. L은 기다린 손실, B는 지연된 시점에서 정보를 활용한 개선, G는 순이득. L이나 B가 음수일 수도 있다. H의 계획이 불가능해지면 이를 버리지 말고 별도 실패율 및 공통 복구 비용을 남긴다. 완전히 동일한 반사실 실행을 만들 수 없으면 기전 분해의 해당 사례를 식별 불가로 표시한다. 여러 epoch의 분기 결과는 겹치는 전역 생산·차량 비용을 이중 계산할 수 있으므로 전판 절감액으로 합산하지 않는다.

이 설계는 외생 정보를 통제하는 자체 반증 실험이다. 위 정지식과 연결하되 공통 전망에서 장부 변화를 검증하고 예측치와 실현치의 차이를 계측한다. 근거: https://doi.org/10.1287/stsy.2019.0037 ; https://doi.org/10.1287/moor.2023.0333 ; https://doi.org/10.1287/mnsc.38.6.884 .

### 7.4 장부를 보존하되 종료 착시를 드러낸다

기존 장부 \(C_{\rm old}=C_{\rm stop}+C_{\rm late,closed}+C_{\rm truck}+C_{\rm inv}+\cdots\)는 그대로 둔다. due가 종료 이전인 작지가 미종결이면 지각 장부가 0인 현재 위험은 내부 브리프의 잠정 관측이다. 아래는 별도 진단이며 공식 장부를 바꾸지 않는다.

\[
C_{\rm late,closed}=\sum_{o:\ c_o<H}u_o q_o(c_o-d_o)_+,\quad
L_{\rm open}(H)=\sum_{o:\mathrm{open\ at}\ H}u_o q_o(H-d_o)_+.
\]

\(o\): 생산 작지, \(c_o,d_o\): 종결 및 납기 틱, \(q_o\): 주문 수량(기존 단위), \(u_o\): CU/(quantity·tick). \((x)_+=\max(x,0)\). 실제 H에서 완료 처리하는 경계는 기존 장부 규칙에 맞춘다. \(L_{\rm open}\)은 H까지 이미 누적된 노출의 하한이지 H 이후의 실제 최종 지각을 예측한 값이 아니다. 자체 예: due=100, H=200, 단위율=1 CU/(개·틱), 수량 10개. 199틱에 완료하면 기존 장부 990 CU, 미완료면 지각 0 CU이지만 이미 H까지 1,000 CU 노출. 비용이 줄었다고 해석하면 반대 결과다. 근거: 내부 00-PROJECT-BRIEF.md (공개 URL not found), 참조 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md .

\[
OTIF={\#\{o:d_o<H,\ c_o\le d_o\}\over\#\{o:d_o<H\}}
\]

분모는 동일 기준의 due-in-horizon 작지 cohort이며 종료 경계는 기존 정의 사용. 미완료는 성공이 아니다. 외부 수요 cohort가 동일한지 확인한다. 상류는 운송 요청 건수·물량과 생산 작지 차단을 구별한다. 상류 서비스율 \(S_{\rm up}=\#\{\text{상류 due-cohort 내 기한 내 납품}\}/\#\{\text{상류 due-cohort}\}\)를 제안하되 운송 due가 존재하지 않으면 사전 합의한 발행 cohort의 H까지 서비스율로 표시한다. 두 정의를 혼합하지 않는다. blocked는 기존 이벤트·고유 작지 정의를 유지하고 새로 차단된 작지 ID도 비교한다.

### 7.5 짝 비교와 엄격한 반증 판정

동일 seed s의 기준 P1 대비 적응 P5 차이 \(d_s=C_{P5,s}-C_{P1,s}\) CU, 음수가 개선. \(o_s=100(OTIF_{P5,s}-OTIF_{P1,s})\) %p, \(b_s=\#blocked_{P5,s}-\#blocked_{P1,s}\) 건. 상류 서비스 차이는 %p와 물량 단위 각각 계산한다. P1−P0, P2~P4−P1, P5−P1, P5−개발 집합에서 정한 최선 고정팔을 구분한다.

\[
\bar d={1\over n}\sum_s d_s,\quad s_d^2={1\over n-1}\sum_s(d_s-\bar d)^2,\quad
CI_{95}=\bar d\pm t_{0.975,n-1}{s_d\over\sqrt n}.
\]

\(n\)=독립 seed 짝 수, \(s_d\)=CU 단위 표본 표준편차. t는 Student 분위수. 기존 15쌍을 사용한다면 자유도 14. 통계 단위는 24,780개의 상관된 틱이 아니라 독립 시드 쌍이다. 여러 팔을 보고 좋은 것만 선택하면 과대평가될 수 있어 개발·평가 집합을 분리하고 주요 가설을 봉인한다. 적응 이득의 CI가 0을 포함한다고 이득이 정확히 0이라는 결론을 내리지 않는다. 기존 실질적 개선 문턱 \(\epsilon_C\)가 있다면 CI가 그 문턱을 충족하는지 별도로 판정한다. 계약의 정확한 비용/OTIF 마진 및 시드 수: not found. 참고 https://doi.org/10.1287/mnsc.38.6.884 ; https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html .

| 관측 결과 | 반증 및 조치 |
|---|---|
| P1이 P0보다 같은 가산 점수에서 낮은 목적값 | 솔버/후보/중복 예약/미배정 오류 또는 비교 조건 불일치. 먼저 정적 검증 실패로 분류 |
| P1 개선, P5−P1 개선 없음 | 공동 최적화만 채택 후보. 지연의 추가 효용은 입증되지 않음 |
| \(B_\delta\le L_\delta\), 전판에서 손실 증가 | 지연 메커니즘 반증. 해당 상태에서는 즉시 공동 배정 |
| P5가 P1보다 낫지만 강한 고정 기준보다 이득이 작거나 불확실 | 적응형 복잡성 정당화 실패/미확인. 단순 정책 우선 |
| 새 법적/물리 위반, 신규 blocked 작지, 상류 서비스 악화 | 사용자가 요구한 독립 기각 조건. 비용 개선으로 상쇄하지 않음. 정확한 허용 마진은 기존 계약에 따름 |
| 비용 감소, \(L_{\rm open}\) 및 미완료 증가 | 종료 장부 편향 가능성. 기존 장부값과 서비스 진단을 함께 제시, 채택 보류 |
| 신뢰구간이 0 또는 계약 경계를 포함 | 결과 불확실. 우월/동등 판정 금지 |
| 외부 demand trace 다름, 합적·정차 순서 변경, 취소 신규 도입 | 본실험 무효. 별도 변경 요인의 실험으로 분류 |
| 성능이 근균형 구간에만 좋음 | 조건부 정책 후보, 다른 상태에서는 기존 정책 유지 |
| 모두 통과하고 P5가 P1 및 강한 고정 대비 실질 이득 입증 | 제한적 후보 채택. 판 간 독립 재검증 필요 |

추가 진단: 상대 비용차의 분모는 각 짝의 기준 비용이고, 총합 비율과 짝별 비율 평균은 다르다. 상류의 작은 수요 공장을 전체 물량 가중 평균으로 가리지 않도록 공장별 p95 대기, 최대 지연, 품목별 결품, 신규 blocked ID를 같이 기록한다. solver wall-clock ms/epoch, 시간 초과율, 실제 배정 시점 지연, 결정 스냅샷 버전, 선택되지 않은 간선 사유를 함께 남긴다. 29대에서의 실제 짝 차이·실행 성능·최적 보류 창: not found. 이 문서는 실험 설계이며 게임을 실행하지 않았다.

## 8. 반대 증거용 테스트 라이브러리 — 먼저 실패시킬 입력

아래는 새로 제안한 합성 음성 대조 및 반례다. 전부 실제 산업 측정값이 아니다. 기호와 단위는 앞 절에 정의했다. 최소한 이 입력을 통과한 뒤 대규모 전판 비교를 수행한다.

| ID | 반증 입력 | 기대 판정/검사 |
|---|---|---|
| C01 | 현재 가능한 매칭에서 새 정보가 전혀 발생하지 않고 지연비가 양수 | hold 이득 0, 손실 양수. 즉시 공동 우위 |
| C02 | 두 가용 차량과 두 요청, 점수 [[9,8],[8,0]] 동시 관측 | 공동 16, 순차 9. 추가 보류가 필요하지 않음 |
| C03 | 후보 100개 증가, 적법 간선은 하나뿐이고 기존 요청 위험 증가 | 요청 개수 트리거의 실패, 간선 기준 기록 |
| C04 | 가용 차량 1대, 서로 경쟁하는 2개 양의 요청 | \(\nu=1\)이라고 가치 0으로 단정 금지 |
| C05 | 지연 사이 트레일러가 예약되어 기존 적격 간선 삭제 | 그래프 단조 증가 가정 실패, 원자적 재검증 |
| C06 | 트랙터 둘이 단 하나의 트레일러를 독점 사용 | 이분 매칭만으로 이중 예약 가능; set packing 제약 필요 |
| C07 | 출발 후 앞쪽 오버행 화물 2t 하역, §5.1의 반력 예제 | 총 질량은 감소하지만 B=5.0t >4.8t. 중간 정차 위반으로 전체 투어 기각 |
| C08 | 하드 도크 마감 2틱 여유, 고정 5분 창 | 마감 유실 원인을 기록하고 기존 복구; 마감 변경 금지 |
| C09 | 남은 연속 운전 3틱, 필수 이동 4틱, 적법 휴식 없음 | 부적합. 대기를 휴식으로 간주하여 우회 금지 |
| C10 | 상류 보완 부품 A,B 각각 단독 가치 0, 공동 가치 100 CU | 가산 점수의 누락을 확인. 창 변경 이득으로 착각 금지 |
| C11 | 2개 요청 중 오래 기다린 1개가 미완료, 완료자 평균은 개선 | 전체 cohort 서비스·절단 포함 평균에서 실패 |
| C12 | due=100, H=200, 10개, 1 CU/개·틱, 작지 미완료 | 지각 장부 0과 L_open=1000을 분리. 비용 착시 |
| C13 | 같은 난수 시드지만 정책이 난수 소비 순서를 바꿈 | 외생 이벤트 키/해시가 같지 않으면 짝 실험 무효 |
| C14 | 모든 그래프 가중치가 음수, 또는 최소화 문제에서 모두 양의 비용 | 빈 매칭의 정상 여부를 명시하고 미배정 규칙 검증 |
| C15 | 과거에 드러난 실제 복귀 시각을 미래 스냅샷에서 읽음 | 오라클 누설, 실운영 성과로 인정 금지 |
| C16 | 수거 접근이 매우 긴 즉시 매칭 vs 잠시 후 알려진 가까운 해제 자원 | WGC 반대 사례. 즉시 절대 우위도 반증 가능 |
| C17 | 동점이 많아 서로 다른 solver 순서가 다른 후속 상태를 유발 | 같은 tie-break·버전 봉인, 성과 차이를 지연 탓으로 단정 금지 |
| C18 | 15분 창의 만료를 위해 H 이후로 요청을 밀고 종료 | 공식 장부 보존, open 및 blocked 진단으로 숨은 미서비스 탐지 |

검증 근거: §4–7의 자체 유도, https://doi.org/10.1007/s13676-014-0064-2 ; https://doi.org/10.1287/moor.2023.0333 ; https://doi.org/10.1287/mnsc.2022.00096 ; https://doi.org/10.1016/j.trc.2021.103239 ; 내부 브리프(공개 URL not found).

## 9. 최종 증거 공백 및 결론

| 요청된 증거 | 조사 결과 |
|---|---|
| 한쪽 매칭 시도에서 기다림 이점이 약한 정리 | 확인(2026 최종 초록·2021 공개본, 최종 전문 대조 not found) |
| 완전 활용 상태의 근시안 LP 최적성 | 확인(2020 출판사 초록, 점근 조건의 정리) |
| 근균형 대비 저공급·과잉에서의 지연 악화 | 확인(S2 특정 택시 시뮬레이터) |
| 너무 긴 창의 수치 악화 | 확인(S3 Table 1) |
| RL의 시간대 일반화 실패 | 확인(S2 자체 결과); 독립 재현 실패는 not found |
| S1 전문 최적 수치 및 구체 계수 | not found |
| 배차 지연만의 효과를 비교한 실제 자동차 부품 인바운드 산업 A/B | not found |
| 29대 및 1·5·15분 창의 실제 실험 결과, 안전 최대 지연 및 실제 비용 문턱 | not found |
| 여객의 공개 실시간 매칭 확정 시각, 모든 미서비스 주문, 모든 유휴차량 상태를 함께 갖춘 S2/S3의 완전한 재현 입력 | not found |
| 실차의 트랙터·트레일러·화물 위치별 다정차 축하중 정답 공개 데이터 | not found |
| 적응형 지연의 일반적 최적성 또는 무조건적 실패 정리(우리 비용·물리·법규·유한 horizon 포함) | not found |

최종 판정: 적응형 공동 배차는 입증된 운영 기본값이 아니다. 먼저 P1로 현재 스냅샷의 가산 최적화 이득을 확인한다. 그 다음 P2–P5에서 정보 이득이 대기 손실을 넘어서는 상태를 찾는다. 어떤 상태에서도 사용자가 지정한 상류 서비스 및 신규 blocked·법규 가드레일을 비용 개선과 교환하지 않는다. 동일 장부를 유지하고 종료 편향은 별도 진단한다. 본 문서가 선택한 추가 설계는 30틱 상한, 0 위상의 고정 창, 무지연 공동 팔, 자체 음성 대조, 보수적 불확실성 여유 및 학습 없는 적응 규칙이다. 구체 마진은 기존 판정 계약이 우선한다. 실제 엔진, 외부 코드 및 공개 패키지 실행을 하지 않았으며 29대에 관한 실증 결론을 내리지 않는다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고/변경 | 출처 URL |
|---|---|
| 두 이벤트 종류 모두에서 무지연 공동 배정을 강한 기준으로 두고 지연의 추가 효과만 판정 | https://doi.org/10.1287/moor.2023.0333 ; https://arxiv.org/abs/2110.10824 ; https://doi.org/10.1287/stsy.2019.0037 |
| 공급 부족/과잉에서 지연을 기본값으로 삼지 말고 실제 호환·대기 가격에 따라 검증 | https://doi.org/10.1016/j.trc.2021.103239 ; https://www.researchgate.net/publication/346302983_Optimizing_matching_time_intervals_for_ride-hailing_services_using_reinforcement_learning ; https://arxiv.org/abs/2104.03219 |
| 반대로 부족할 때 먼 차량을 무조건 즉시 보내는 정책도 검증; 가격·수요는 변경하지 않음 | https://doi.org/10.1287/mnsc.2022.00096 |
| 미래 이탈·복귀 정보 누설 금지, 오라클과 온라인 배정 분리 | https://doi.org/10.1086/704761 ; https://doi.org/10.1287/moor.2023.0333 ; https://doi.org/10.1007/s00224-025-10230-1 |
| 픽업 감소가 아닌 대기 손실과 동일 장부 순이득, 최선 고정 대비 차이를 판정 | https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; https://doi.org/10.1016/j.trc.2021.103239 ; https://doi.org/10.1287/inte.2020.1047 |
| 합적·반경·외부 수요·가격·재배치를 바꾸지 않고 29대 0/1/5/15분 및 적응 비교 | https://doi.org/10.1016/j.trb.2019.11.005 ; https://doi.org/10.1002/nav.21872 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md |
| 정차 이후 적재/축중/운전시간 재검사, 트랙터·트레일러·화물 ID 독립, 합성 실패 입력 추가 | https://doi.org/10.1007/s13676-014-0064-2 ; https://orbi.uliege.be/handle/2268/172904 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02006R0561-20241231 |
| 완료 건 평균·시간 반올림을 실제 매칭 지연과 혼동하지 않음 | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://doi.org/10.24432/C55W25 ; https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew ; https://data.cityofchicago.org/Transportation/Transportation-Network-Providers-Trips-2018-2022-/m6dm-c72p |
| 공개 환경과 재현 패키지는 검증 보조, 코드·데이터·이벤트 순서·시드 고정 | https://doi.org/10.1016/j.commtr.2022.100058 ; https://doi.org/10.26599/ETSD.2022.9190002 ; https://doi.org/10.1016/j.commtr.2024.100141 ; https://github.com/HKU-Smart-Mobility-Lab/Transportation_Simulator/blob/main/api_doc.md |
| RL 일반화·최선 팔 선택 편향·소수 시드 불확실성 별도 검증 | https://arxiv.org/abs/1709.06560 ; https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1287/mnsc.38.6.884 |
| \(B_\delta\le L_\delta\) 또는 상류/blocked/법규 악화 시 지연 채택 기각; 미종결 장부 착시도 별도 검사 | https://doi.org/10.1016/j.trc.2021.103239 ; https://www.fransoliehoek.net/docs/Bao26TRC.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X005/webgpt.md ; 내부 00-PROJECT-BRIEF.md (공개 URL not found) |
