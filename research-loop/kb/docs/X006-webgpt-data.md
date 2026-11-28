---
id: X006-webgpt-data
question_id: X006
domain: dispatch-loading
source: webgpt-data
title: 재사용 자원의 온라인 매칭 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #6 — 트럭을 일회성 자원으로 보는 점수 대신 재사용 가능성이 실제 선택 순위를 바꿀 근거가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X006 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X006 연구 보고서 — 재사용 자원 매칭을 검증할 공개 데이터·벤치마크·오픈소스

조사일: 2026-11-28. 시각: 재사용 가능한 검증 근거에 한정. Deep Research 미사용. GitHub 플러그인으로 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md (조회한 blob SHA 121da7c037218961cbc10cee6f46f7c9f4af5423)를 먼저 확인하였다. 기존 문서의 일반 이론, NYC 택시 30대 사례, 기존 2노드/29대 합성 실험을 다시 서술하기보다, 그 자료의 재현성 등급을 명시하고 신규 공개 자원과 트랙터·트레일러 점유 분리 및 BOM 보완성 시험을 추가한다.

## 0. 결론 및 판정

**도입해야 할 것은 논문 경쟁비율 자체가 아니라, 논문의 가정에 맞춘 회귀시험과 가정이 깨지는 별도의 반증시험을 갖춘 공개 검증 꾸러미다.** 기존 조사에서 제시한 0.589, 0.505, 1-1/e는 특정 매칭 모형의 보장이다. 실제 게임 총비용 또는 OTIF의 개선율이 아니다. 근거: https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 .

이번 조사에서 새로 찾은 우선순위는 다음과 같다.

1. **동적 공개 요청 컨트롤러:** EURO Meets NeurIPS 2022 VRP의 독립 평가 프로토콜과 공개 인스턴스. 코드 MIT, 인스턴스 CC BY-NC 4.0을 구별한다. 차량 수가 무제한이므로 그대로는 29대 점유 경쟁을 검증할 수 없다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/LICENSE ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf
2. **정차별 물리 검증:** Krebs–Ehmke의 축하중 자료 및 Leloup 등의 3차원 적재·분할 수집·시간창 인스턴스/해답/코드. 특히 2024년 자료와 2026년 코드·MILP 해답 자료는 공개 라이선스가 명시되어 있다. https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.17632/y9rf4nj7rd.1 ; https://doi.org/10.17632/pt8dydr77x.1
3. **점유시간·위치 보정용 자료:** Porto 택시 궤적(UCI, CC BY 4.0), Chicago 택시 이력(시 공식 이용조건). 완료된 승차만 포함하고 수요 공개시각과 전체 가용 상태는 알려주지 않으므로 반사실 정책을 직접 식별할 수 없다. https://archive.ics.uci.edu/dataset/339/taxi%2B ; https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew
4. **실제 정차 순서 자료:** Amazon Last Mile 9,184개 역사적 경로의 경로·정차·화물 계층 구조. CC BY-NC 4.0. 정차별 상태 재생 입력으로 유용하지만 재사용 자원 경쟁이나 제조 장부의 정답은 아니다. https://registry.opendata.aws/amazon-last-mile-challenges/
5. **재현 실행기:** RidePy의 MIT 코드, 명시적인 요청/이벤트/설정 저장 방식. 택시용 구현이므로 우리 엔진의 법적·물리적 제약이나 BOM을 대체하지 않는다. https://github.com/PhysicsOfMobility/ridepy ; https://ridepy.org/extras/
6. **신규 자체 계산:** 두 배치 유형의 트랙터·별도 트레일러·두 화물 조립 대리 보상을 도입하여 32,768개 작은 입력을 전수 탐색하고, 29대 트랙터·26대 트레일러의 30개 합성 실현 경로(두 조건 각 15개)에서 정책을 재생하였다. 정수 오프라인 최적화를 각 목적에 별도로 실행하였다. 주기 순위(P)는 제한 능력 우선 탐욕(S) 대비 독립 조건에서 평균 수락 -1.20건, 완성쌍 -1.20건, 공통 충격 조건에서 각각 -0.533건, -0.533건이었다. **강한 기준 대비 순위 정책의 안정적 우월성은 이 시험에서 지지되지 않는다.** 결과, 전체 실행 코드 및 원시 점수는 7~9절 참조. 이 수치는 본 연구자가 생성한 자료이며 공개 논문의 실험 결과가 아니다.

**보류/미확인:** 실제 Leipzig 29대 재생, 제조업 실측의 독립적인 전체 순회·정차별 트랙터/트레일러/화물·외부 수요·BOM·운전휴식·원 장부가 함께 공개된 데이터, 시드별 기존 엔진 비용과 OTIF, 정확한 논문 저자 PR/OCR/RBA/KAD 실행 패키지와 택시 일별 CSV는 not found. 이번 조사에서 외부 대형 데이터 전체 다운로드·검증 및 외부 코드 설치 실행은 하지 않았으며, 페이지·논문·저장소 명세와 라이선스를 확인하였다. 따라서 외부 자료의 실제 파일 수나 압축 해제, 코드 빌드 성공을 인증하지 않는다.

### 0.1 근거 표시와 조사 범위

| 표시 | 정의 |
|---|---|
| 확립 | 논문이 증명한 조건부 정리, 발행기관이 정의한 필드/라이선스, 공개 평가 규칙 |
| 실무 참고 | 공개 구현과 벤치마크 형식. 정확성·이식성은 별도 검증 |
| 잠정/논쟁 | 프리프린트·비교조건의 차이·완료 표본 선택·경로 대리 보상·실제 효과 미확정 |
| 자체 검증 | 본문에 적은 입력 생성기와 실행 결과. 합성 모형 내부의 검증만 성립 |
| not found | 해당 조사 범위에서 직접 근거를 확보 못함. 존재하지 않음을 증명하는 말이 아님 |

검색 범위는 지정 DOI·NJIT 서지, 저자와 출판사 원문, UCI, Chicago 공식 데이터 포털, AWS/Amazon/MIT, OVGU 기관 저장소, Mendeley Data, Zenodo, JOSS, GitHub의 공개 코드·LICENSE, NeurIPS 및 KDD 공식 대회 자료이다. 기존 보고서의 출처 목록도 대조했다. 모든 권고는 원문이 뒷받침하는 부분과 본 연구의 설계 판단을 구별한다. 코드 라이선스, 데이터 라이선스, 논문 저작권은 별개이며, 공개 조회와 상업적 재배포 권한은 동의어가 아니다.

## 1. 원 논문을 실행 가능한 시험 사양으로 바꾸기

### 1.1 기존 조사와 겹치는 세 자료: 재현성 등급만 확인

| 원 연구(서지) | 접근 경로, 공개된 부분 | 정리와 재현 기준 | 미확보 |
|---|---|---|---|
| Steven Delong, Alireza Farhadi, Rad Niazadeh, Balasubramanian Sivan, Rajan Udwani, Online Bipartite Matching with Reusable Resources, Mathematics of Operations Research 49(3), 1825–1854, 2024 권호/2023 온라인 | https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; 저자 공개 https://arxiv.org/abs/2110.07084 ; 기관 공개 https://knowledge.uchicago.edu/records/jypfy-3d768 | 고정 공통 점유 d, 단위재고, 정점 가중. greedy 0.5, periodic reranking 0.589, correlated-selection 기반 primal-dual 0.505. 논문 알고리즘 설명을 기준으로 별도 구현 및 작은 인스턴스 회귀 | 실행 저장소, 공식 LICENSE, 원시 실험 파일 not found |
| Vineet Goyal, Garud Iyengar, Rajan Udwani, Asymptotically Optimal Competitive Ratio for Online Allocation of Reusable Resources, Operations Research 73(4), 1897–1915, 2025 | https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 ; https://arxiv.org/abs/2002.02430 ; 출판사 online appendix 안내 | 유형별 독립 점유시간과 알려진 분포, 큰 초기 유형별 재고. 1-1/e의 점근 보장, 일부 조건 분포 불문 알고리즘. 분포별 생성과 용량 스윕 | 완전 원시 결과, 저자 실행 환경·코드 LICENSE not found |
| John P. Dickerson, Karthik A. Sankararaman, Aravind Srinivasan, Pan Xu, Allocation Problems in Ride-sharing Platforms, ACM Transactions on Economics and Computation 9(3), Article 13, 2021 | https://digitalcommons.njit.edu/fac_pubs/3835/ ; https://doi.org/10.1145/3456756 ; 저자 PDF https://jpdickerson.com/pubs/dickerson21allocation.pdf | KAD 수요분포 가정과 LP 기준. 1/2-ε 및 1/2+o(1)의 한계는 2021 저널 판본의 비교 모델·조건에 한정. NYC 택시 사례는 데이터 기반 합성 반사실 | NJIT는 서지와 초록만 제공(전문 자체는 미제공), 일별 원시 수치·실행 패키지·코드 라이선스 not found |

NJIT 초록의 알고리즘 분류와 2018년 AAAI 판본 초록의 adaptive/non-adaptive 표기가 다르므로 판본을 섞지 않는다. https://ojs.aaai.org/index.php/AAAI/article/view/11477 ; https://digitalcommons.njit.edu/fac_pubs/3835/ . 논문 공개 원문을 참고해 독립 구현하는 것과 원 저자의 코드를 라이선스에 따라 재사용하는 것은 다른 일이다. 원 코드의 라이선스가 확인되기 전 복제 배포하지 않는다.

기존 일반 보고서가 이미 발췌한 택시 30대, 2013년 1월, 12일 훈련/19일 시험, 5분 구간 및 분포별 약 0.5~0.7의 LP 대비 그래프, Goyal의 합성 실험 표를 이곳에서 새로 얻은 결과처럼 반복하지 않는다. 출처는 각각 https://jpdickerson.com/pubs/dickerson21allocation.pdf 및 https://arxiv.org/abs/2002.02430 의 본문/부록, 상세 수치와 표는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md 의 5절이다. 특히 택시의 초기 도킹 위치 복귀와 공통 점유분포 근사는 실제 트럭 최종 위치·도크·BOM과 다르다. 새로운 실제 택시 정책 우월성 수치를 본 연구에서 검증한 것은 아니다.

### 1.2 벤치마크 계약: 입력과 숨은 실현의 분리

아래 수식은 검증을 위한 본 연구의 사양이다. 원 논문 범위의 근거는 위 두 INFORMS 논문 및 KAD 논문이다.

| 객체 | 필드/단위 | 공개 시각 |
|---|---|---|
| 트랙터 i | ID, 위치 z_i, 구동/결합 능력, 운전자 및 휴식 상태 | 초기와 실제 사건 시 |
| 트레일러 h | ID, 위치 z_h, 종류, 허용 kg·m³·축하중, 결합/해제 상태, 적재 목록 | 초기와 실제 사건 시 |
| 화물 f | ID, 품목·수량·질량 kg·치수 m, 픽업·배송 정차, 납기 | 해당 요청 공개 이후 |
| 요청 j | a_j(공개 틱), o_j(출발), b_j(도착), 현재까지 확정한 조건 | a_j |
| 순회 p | 요청 집합, 정차 순서, 예정 서비스·휴식, 트랙터/트레일러 결합 | 결정 당시의 공개 정보 |
| D^T_{ip}, D^L_{hp} | 각 자산의 실제 점유(틱), 실제 반환 위치 | 반환 사건 또는 실제로 관측되는 시점. 시뮬레이터의 숨은 사건 큐 접근 금지 |
| F_t | t까지 공개된 요청, 실제 상태, 고정 훈련 자료 및 정책 난수 | 온라인 정책에만 제공할 정보 계약 |
| Ω | 외생 수요 실현·날씨·구간별 지연 충격의 고정 테이프 | 시뮬레이터/별도 oracle 전용 |

현행 프로젝트의 1틱=30초, 24,780틱, 재고와 BOM, 평가 계약은 내부 요약에 기초한 잠정 조건이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 이후 합성 시험의 틱은 무차원 상대 시간이며 30초로 물리 보정되지 않았다.

온라인 행동은 $\pi(F_t)$이고, 현재 공개되고 합법적인 후보만 포함한다. 하나를 선택하면 확정되고 그 차량을 반환 전 다른 곳에 사용하지 않는다. 같은 틱 반환/요청의 처리 순서는 반환 먼저, 이어 안정적으로 정렬된 요청 순서로 명시한다. 원 논문처럼 즉시 수락/거절하는 실험과 TAKT처럼 보류 가능한 실험은 별도 ID로 표시한다.

가용성 판정의 예:
$$A_i(t)=1\{i\text{ idle at }t\},\qquad A_h(t)=1\{h\text{ idle at }t\}.$$
$$\mathcal C_j(t)=\{(i,h,p): A_i(t)A_h(t)=1,\ \mathrm{compatible}(i,h,p,S_t)=1,\ a_j\le t\}.$$
단순 idle이 현재 위치·연결 가능성을 보장하지 않는다. 동일 위치에 있어야 한다는 규칙은 7절의 합성 사례에만 적용하며 실제 판에서는 기존 후보 생성과 법적 검증 함수를 사용한다.

두 정책의 동일한 공개 prefix와 같은 정책 난수에 대하여 미래 실현을 바꿨을 때 prefix의 행동이 바뀌면 미래 정보 누출이다. 제안하는 구조는 EURO 대회의 controller/solver 분리와 같다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ridepy.org/events/ . 단, 이 대회들은 우리의 반환 법규나 BOM을 인증하지 않는다.

### 1.3 비교 분모 및 구현 요구

$$\rho(A)=\inf_{I:\mathbb E[R_{OPT}(I)]>0}\frac{\mathbb E[R_A(I)]}{\mathbb E[R_{OPT}(I)]}.$$

R은 비음수 가산 보상(예: 처리 건수), I는 논문이 정한 입력/요청열, 기대는 무작위 알고리즘과 모형의 외생 난수에 대한 것이다. 분모가 0이면 해당 비율은 NA로 따로 기록한다. 이는 표본별 비율의 평균이나 게임의 비용 절감률과 다르다. https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 .

- OPT-SEQ: 미래 요청 순서를 알되 미실현 점유의 공개 방식은 논문과 동일하게 적용하는 확률 정책.
- OPT-PATH: 동일 실현 테이프를 미리 알고 동일 제약 아래 최적화하는 강한 오프라인 상한(최대화) 또는 하한(최소화).
- LP-UB: 정수 제약 또는 확률 실현 제약을 완화한 상한. 실제 실행 가능한 차량 스케줄이라는 뜻이 아니다.

공식 정리의 분모를 변경하면 새 보장을 주장할 수 없다. 점유시간 독립성을 가정하는 대량재고 모델의 자원은 유형 i의 동등한 재고 c_i이며, 29대 전체를 한 유형의 c_i=29로 바꾸는 것은 임의 가정이다. https://arxiv.org/abs/2002.02430 .

본 연구에서 사용할 정책 인터페이스는 다음이다. 가중치 r_i는 원 모형의 매칭당 비음수 가산 보상(무차원 건수 또는 지정 보상단위)이다.

| 정책 | 알고리즘 규칙 및 시험 범위 |
|---|---|
| G | 현재 가능 집합에서 최대 r_i, 동점은 고정 ID. 확정 공통 d에서의 기준 |
| R | 고정 독립 순위로 동점 선택. 비재사용 Ranking의 1-1/e 보장은 별도 모형 |
| P | 공통 d의 기간마다 독립 y_{i,k} ~ U[0,1], $k=\lfloor(t-t_0)/d\rfloor$, 최대 $r_i(1-\exp(\beta(y_{i,k}-1)))$, β=0.89. 무가중에서는 기간별 독립 순열 |
| OCR/OPD | 최대 두 후보를 제시한 뒤 논문이 정한 상관 무작위화와 primal-dual 점수로 실제 매칭. 후보 없음/실제 가용 아님 처리 포함 |
| RBA | 유형 내 가용량과 반환 CDF를 이용한 비대칭 자원 단위 선택. 큰 유형별 재고를 위한 별도 구현 |
| S | 실무 비교용 제한 능력 우선 탐욕(현재 점수 동점에서 정적 능력 포함관계로 유연 자원 보존) |
| C | 과거 실제 선택이 가장 오래된 자원을 우선하는 단순 상관 타이브레이크. OCR/OPD 재현이 아님 |

원 PR/OCR/OPD의 알고리즘과 상수 출처: https://arxiv.org/abs/2110.07084 ; 비재사용 Ranking: https://doi.org/10.1145/100216.100262 ; RBA: https://arxiv.org/abs/2002.02430 . P의 가중치와 β는 원 공통 확정 d에서만 적용되는 규칙이며, 7절의 P는 무가중·고정 2틱 주기의 변형이다. C에 0.505 보장을 붙이지 않는다. 원 논문 코드의 테스트 벡터가 not found이므로 OCR의 공식 구현과 동일한지 확인되지 않은 코드는 별도 이름을 붙인다.

**이론 회귀 및 반증 생성기 설계:** 먼저 위치 고정·공통 d·단위재고에서 자원 1~3개, 요청 1~5개, 모든 호환 마스크와 요청 간격을 열거하고 순열 기대값을 정확히 계산한다. 다음 각 축을 한 개씩 깨뜨린다: c_i 비균질, 점유시간 요청 의존, 공통 지연 충격, 반환 위치 이동, 다중 자산 동시 점유, 다정차 적재, A/B 상호보완 보상. 유한 입력의 최소 비율이 이론 하한보다 낮으면 구현 또는 계약이 다른지 조사한다. 유한 입력에서 위반이 없다고 일반 정리를 증명했다고 주장하지 않는다. 본 연구의 실행은 이 중 새로운 다중 자산·보완 보상 축에 초점을 둔다.

## 2. 신규 공개 이동 데이터: 점유시간과 위치의 검증

### 2.1 Porto Taxi Service Trajectory — 우선 활용 가능

Luis Moreira-Matias, Michel Ferreira, Joao Mendes-Moreira 외, UCI Machine Learning Repository, 데이터 원 생성 연도 2013, ECML PKDD 2015 Prediction Challenge, DOI https://doi.org/10.24432/C55W25 . 기관 명세: https://archive.ics.uci.edu/dataset/339/taxi%2B .

| 항목 | 확인 |
|---|---|
| 규모 | UCI 메타데이터 442대 택시, 1,710,671개 인스턴스, 9개 특성. 다운로드 합계 표시 509.3 MB, train.csv.zip 508.9 MB |
| 취득 | UCI Dataset Files에서 train/test 및 solution 파일 다운로드; 또는 ucimlrepo의 ID 339 조회 |
| 라이선스 | UCI 배포본 CC BY 4.0. 다른 미러의 권리를 자동으로 같은 것으로 간주하지 않음 |
| 필드 | TRIP_ID, CALL_TYPE, ORIGIN_CALL/ORIGIN_STAND, TAXI_ID, Unix TIMESTAMP(s), DAYTYPE, MISSING_DATA, POLYLINE; GPS 좌표쌍 15초 간격 |
| 알려진 결함 | UCI는 결측을 명시하고 DAYTYPE의 계산이 잘못되었다고 직접 경고한다. TAXI_ID 필드는 운행한 운전자 식별자로 기술되어 있으므로 트랙터 하드웨어 ID와 동일하다고 가정 금지 |
| 검증 가능한 것 | 연속 위치 변화, 공개된 GPS 표본 사이 거리 및 이동시간 대리값, OD별 완료 운행의 점유시간 꼬리, 시간대별 실제 운행 밀도 |
| 검증 불가 | 미수락 요청, 대기·배차 전 실제 주문 공개시각, 가용 운전자 전체, 휴식 법규, 트레일러/화물/BOM·공장 도크 |
| 미확보 | 전체 파일 직접 집계 후 정확한 유효 행 수, 누락률, DAYTYPE 정정표 및 택시의 유휴기간 전체 ground truth: not found |

출처(표 전체): https://archive.ics.uci.edu/dataset/339/taxi%2B . UCI에 표시된 1,710,671은 실제 압축 CSV를 재집계한 값이 아니므로 행 수가 달라지는 경우 메타데이터와 데이터 행 수를 따로 보고한다.

제안 변환: polyline의 유효 좌표 개수를 n_j라고 하면, 최소 두 좌표가 있고 15초 균일 표본이라는 가정하에 $\widehat D_j^{ride}=15(n_j-1)$ 초. $\widehat d_j=\lceil\widehat D_j^{ride}/30\rceil$ 틱은 탑승 점유의 대리값이다. 출발시각의 반올림 및 마지막 표본 이후 실제 완료 시점 오차가 있고, 이 값은 빈 이동·픽업·대기·휴식을 제외한다. n_j<2 또는 MISSING_DATA인 경우 제외/보류하고 분모를 별도 적는다. 차량 운행 사이 간격 전체를 유휴로 취급하지 않는다. 훈련은 시간 순서 분할, 시험 기간의 미래 polyline은 oracle 전용.

### 2.2 Chicago Taxi Trips — 가명 자원 이력과 집계 제한

City of Chicago Department of Business Affairs & Consumer Protection, 공식 데이터 포털, Taxi Trips (2013–2023), https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew . 2024 이후 별도 자료 목록 https://catalog.data.gov/dataset/taxi-trips-2024 .

| 항목 | 확인 |
|---|---|
| 규모 | 2013–2023 표의 포털 표시 약 212M행, 23열; 2024 이후는 별도 자료로 전체 행수 not found |
| 취득 | 시 포털 Export/API, 데이터 카탈로그의 CSV/JSON/XML; 전체 대신 기간별 서버 쿼리 권장 |
| 라이선스 | 시 포털은 See Terms of Use라고 표시. SPDX/CC 같은 표준 라이선스와 상업 재배포 허가를 확인하지 못함. 사용·파생 배포 전 원 포털 약관 확인; 명시 표준 라이선스 not found |
| 필드 | Trip ID, 가명 Taxi ID, 시작/종료, Trip Seconds(s), Trip Miles, 픽업/하차 Census Tract/Community Area, 운임·기타 금액 |
| 알려진 결함 | 시작/종료 시각은 가장 가까운 15분으로 반올림. 일부 Census Tract 숨김. 보고 과정상 누락 가능, 모든 운행 기록 아님 |
| 검증 가능 | 가명 차량별 완료 승차들의 장기간 상관 및 OD별 서비스시간, 시간대의 집계 패턴 |
| 불가 | 30초 틱의 정확한 재배차 가능 이벤트, 미수락/취소 수요, 전체 차량 유휴·대기, 출근/휴식·트레일러/BOM |

출처: https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew ; https://catalog.data.gov/dataset/taxi-trips-2013-2023 . 시각 양자화로부터 직접 도출한 범위: 반올림 시각 오차가 끝점별 최대 약 7.5분이므로 차분 오차는 최대 약 15분(30초 틱 30개)일 수 있다. 원시 Trip Seconds를 가능하면 쓰되 그 정확도는 별도 검증한다. 같은 가명 차량의 겹침처럼 보이는 기록을 무조건 물리 위반으로 판정하지 않는다. 기관이 명시한 프라이버시 보존을 존중해 재식별하지 않는다.

### 2.3 NYC 자료는 기존 보고서와 연결만 유지

NYC TLC 공식 Trip Record Data: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; Donovan & Work, University of Illinois Data Bank, 2016, https://doi.org/10.13012/J8PN93H8 . 이미 기존 일반 보고서 6절에서 다루었으므로 이곳에서는 신규 데이터의 우선순위를 앞에 둔다. 기존 NYC 데이터의 버전별 이용조건 및 실제 파일별 유효행 수를 이번 조사에서는 독립 검증하지 못하였다. not found. 논문 30대 실험의 정확히 동일한 샘플링 코드·하루별 결과를 새로 입수하지 못하였다.

### 2.4 실제 완료 기록으로 할 수 없는 추론

정책 A로 생성된 완료 운행 데이터의 밀도는 외부 요청 도착밀도와 다르다. 예를 들어 어떤 시간대에 완료 승차가 없더라도 그 시간대에 요청이 없었는지, 차량이 부족해 전부 거절됐는지, 보고 누락인지를 구별할 수 없다. Porto와 Chicago의 완료/보고 자료 정의 근거는 위 기관 데이터 명세이다. 이는 관측 모형에 대한 논리적 한계이지 해당 도시의 미수락률에 대한 실측 주장 아님.

제안하는 학습 통계:
$$\widehat F_{z,o,b}(u)=\frac{\sum_{\ell\in \mathcal T_{z,o,b}} 1\{D_\ell\le u\}}{|\mathcal T_{z,o,b}|}.$$
u,D는 초 또는 틱으로 단위를 고정, z는 시간대/유형 그룹, o,b는 OD, $\mathcal T$는 유효 학습 표본. 표본 수 n=0이면 not found. 분모별 표본 수를 꼭 표시하고, held-out 기간의 Brier score(사건 D≤u에 대한 예측확률의 제곱오차 평균) 등으로 CDF를 검사한다. 동일 차량·시간대별 상관도 확인할 수 있지만, 수요 선택편향과 공장 도크의 내생성 때문에 실측 택시 CDF를 실제 TAKT D의 검증된 모수로 쓰지 않는다.

## 3. 신규 동적 벤치마크·경진대회

### 3.1 EURO Meets NeurIPS 2022 Vehicle Routing Competition

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, NeurIPS 2022 Competitions Track, PMLR 220:35–49. PMLR 서지 연도 2022, PDF 머리말 2023; 행사와 출판 연도를 구별한다. https://proceedings.mlr.press/v220/kool23a.html ; 원문 §2–3 https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .

| 항목 | 원문에서 확인된 사실 |
|---|---|
| 크기 | 미국 식료품 배송 익명 자료에서 250개 공개 정적 VRPTW, 고객 200–900; 최종 비공개 테스트 당시 100개. 동적 생성은 5–9개 한 시간 epoch, epoch당 100개 샘플 후 시간창 불가능 사례 필터 |
| 접근 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart 의 instances, environment.py, controller.py, solver.py, baselines, results 및 final_results.ipynb |
| 라이선스 | 코드 MIT, instances CC BY-NC 4.0. https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/LICENSE |
| 평가 | 정적/동적 동일 프로토콜. 최종 동적 제한은 epoch당 2분. 공개 관측만 사용하도록 controller에서 solver를 호출 |
| 목적과 제약 | 비대칭 실제 도로 시간행렬(초), 수요·용량, hard time window, depot 왕복, 모든 요청 배송. 차량 수 제한 없음, 운전시간 합만 최소화; 서비스/대기시간은 목적에서 제외 |
| 기준 | HGS-VRPTW + greedy(현재 요청 전부), lazy(must-go만), random; 학습 기준도 제공 |
| 원문이 인정하는 한계 | 실제 정적 사례에서 동적 요청을 샘플링한 구성; 실제 수요 발생 전체가 아님. 무제한 차량 때문에 희소 차량 반환을 직접 평가하지 못함 |
| 추가 미확보 | 데이터 전체 파일 해시, 현재 환경에서 전체 실행 성공, 우리 엔진 제약을 갖춘 공개 포크 not found |

표 출처: 위 원문 §2–3 및 https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 공식 최종 결과: https://euro-neurips-vrp-2022.challenges.ortec.com/ ; 저장소 README. 1위 Kleopatra의 static 157200.6, dynamic 348831.6 및 OptiML static 157188.7, dynamic 359270.1은 대회 점수(작을수록 좋음, 운전시간 합)이지 경쟁비율이 아니다. 동일 대회의 두 팔과도 입력이 다르므로 숫자만 나누어 개선율이라 해석하지 않는다.

입력과 결과 사용 예(README의 사용법, 본 연구에서는 미실행):
~~~sh
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart
cd euro-neurips-vrp-2022-quickstart
# README에 따라 Python 의존성과 C++ HGS 컴파일 후:
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

코드와 데이터의 라이선스가 다르므로 상용 게임 배포에는 코드만 별도 검토하고, 비상업 제한 데이터는 사내 사용 목적과 배포 범위를 법적으로 확인할 때까지 연구 격리 영역에 둔다. 실무 적용은 컨트롤러 방식만 가져오는 것을 우선한다. 제안: 공개 입력 observation의 해시, solver stdout 행동, 독립 evaluator의 점수 및 불법 사유를 같은 시드에 대해 보관. 기존 게임의 29대 가용 사건과 물리 제약을 controller가 소유하도록 한다. 원본 대회 점수와 TAKT 점수는 열을 분리한다.

### 3.2 DiDi KDD Cup 2020 — Learning to Dispatch and Reposition

대회 공식 프로그램: https://kdd.org/kdd2020/files/KDD_Cup_Day_Program.pdf ; 공개 starter kit: https://github.com/ShawnKing98/DiDi-Ride-Hailing . 주최 측 발표자 Qin, Tang, Zhang, KDD Cup 2020의 Dispatch 및 Reposition 트랙. 논문 형태의 전체 실험 데이터 메타데이터·공식 시뮬레이터 라이선스는 not found. 위 프로그램과 starter kit에 근거해 평가 계약만 참고한다.

| 자원 | 취득 및 내용 | 라이선스/크기/한계 |
|---|---|---|
| 제출 템플릿 | 위 GitHub clone, samples, local_test.py, run_local.sh, model/agent.py, Dockerfile. README는 dispatch(observations), reposition(observations) 정의 | 저장소 명시적 재사용 라이선스 및 정확한 sample 수 not found; README에서 공개 예제 확인, 전체 원 플랫폼 실행 확인 아님 |
| 데이터 | README의 GAIA Open Dataset 및 대회 웹사이트 링크 | 현재 전체 원본 데이터 직접 다운로드, 실제 행수, 데이터 라이선스, 숨은 테스트 seed, 최종 시뮬레이터 실행 파일 not found |
| 관측 | order_id, driver_id, 현재 위치·시간, 예상 거리, 예상 종료시각·pickup ETA, reward_units; 별도 reposition 입력 | 예상값과 실제 미래 실현값을 구분해야 한다. 공식 관측 필드가 있다고 실제 공장 점유 예측 정확성을 입증하지 않음 |
| 평가 가치 | 배차와 재배치를 독립 액션으로 분리한 회귀 테스트, 유휴 차량과 위치 의존 호환성 | 법규·축하중·도크·조립 및 실제 비용 검증 불가 |

위 표는 README의 명시된 인터페이스와 본 연구의 사용 제안이다. 우승자 프로그램은 공개되었으나 수치별 원 결과와 baseline을 독립적으로 확인하지 못했으므로 경쟁비율이나 우승 성능은 not found. **교훈:** 배차의 성과와 머무름/빈 복귀 제거의 성과를 같은 팔에서 섞지 말고, 두 행동을 별도로 계측하는 평가 인터페이스를 만든다.

### 3.3 Amazon Last Mile Routing Research Challenge — 정차/화물 구조 대리 자료

Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek, Transportation Science (2022 온라인), https://doi.org/10.1287/trsc.2022.1173 . AWS 공식 공개 페이지 https://registry.opendata.aws/amazon-last-mile-challenges/ ; MIT 대회 발표 https://routingchallenge.mit.edu/routing-challenge-dataset-now-publicly-available/ .

| 항목 | 내용 |
|---|---|
| 규모 | 2018년 미국 5개 대도시권 역사적 배송 경로 9,184개 = 훈련 6,112 + 평가 3,072 |
| 접근 | AWS 공개 S3, 계정 불필요. 데이터 구조 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md |
| 라이선스 | CC BY-NC 4.0, Amazon 저작권. 코드 및 데이터의 권리 분리 |
| 자료 | route/stop/package의 계층, 배송 순서, 시간행렬·시간창 등 |
| 알려진 한계 | ID 재생성, 위치 난독화; 실제 운행된 순서가 수학적 최적해라는 보장 없음. 대회는 역사적 순서에 가까운 순서를 찾는 목표 |
| 검증 가능 | 외부 화물/정차 입력 파서, 정차별 배송 수량 감소, 실제 배송의 다정차 순서·시간창 재생, 거리행렬 비대칭성 |
| 검증 불가 | 재사용 자원 개체 ID 지속성, 이전 순회 후 가용시점, 운전자 법규, 실제 트레일러 적재 배치·축하중·BOM/공장 대기, 원 장부 |
| not found | 이 자료로 동일 고정 29대의 반사실 최적 배차를 판정한 근거; 원 출처의 실제 트랙터/트레일러 이력 |

취득 예: AWS 페이지 및 https://www.math.uwaterloo.ca/tsp/amz/data.html 에서 확인한 접근 방법.
~~~sh
aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/
aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/
~~~
본 연구에서는 전체 데이터 미다운로드. 목적함수를 단순 TSP 순서와 제조 비용으로 바꿔 놓고 동일 점수라 부르지 않는다. 공개 도로/정차 자료를 사용해 별도 테스트 인스턴스를 만들고 실제 공장 고객 식별 정보는 결합하지 않는다.

## 4. 트랙터·트레일러·화물·정차별 물리 검증용 신규 자원

정차에서 물리 가능성을 다시 확인하지 못하면 온라인 매칭 정책이 좋아 보이더라도 불법 후보를 더 많이 선택한 결과일 수 있다. 아래 자료는 매칭 이론 자체의 벤치마크가 아니라, 매칭 후보 필터가 올바르게 동작하는지 검증하는 독립 자원이다.

### 4.1 Krebs, Ehmke, Koch — 3L-VRPTW

Corinna Krebs, Jan Fabian Ehmke, Henriette Koch (2020), Otto-von-Guericke Universität Magdeburg 연구데이터, https://doi.org/10.24352/UB.OVGU-2020-139 ; 상세 https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0 .

- 취득: 기관 페이지의 Overview.zip, 표시 1.51 MB. 고객 20/60/100, 물품 200/400, 물품 유형 3/10/100.
- 검증 범위: 시간창, 차량 용량, 축하중, 취약성, 하중 지지 강도. 물리 모델의 여러 제약 조합을 확인할 수 있다.
- 라이선스: 열람한 기관 항목의 명시적인 데이터 재배포 라이선스 not found. 공개 ZIP 조회 가능과 상업적 이용 권한을 혼동하지 말고 저자/기관에 확인할 때까지 링크만 보관한다.
- 한계: 실제 공장 다중 자산의 반환 사건, 공개 요청 시각, 법정 휴식, BOM, 실측 축하중 오차에 대한 전체 ground truth not found. 인스턴스 검증이지 계측 센서 보정 자료가 아니다.

### 4.2 Krebs & Ehmke — 축하중 추가 인스턴스

Corinna Krebs, Jan Fabian Ehmke (2021), Axle Weights in combined Vehicle Routing and Container Loading Problems, EURO Journal on Transportation and Logistics 10, 100043. https://doi.org/10.1016/j.ejtl.2021.100043 . 기관 데이터 https://doi.org/10.24352/UB.OVGU-2021-023 ; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 ; 저자 배포 https://github.com/CorinnaKrebs/Instances .

| 항목 | 확인 |
|---|---|
| 취득·규모 | 기관 ZIP: Semi-Truck_Trailer_2021.zip 241.33 KB, Gendreau_et_al_2006.zip 65.26 KB. 신규 사례 고객 30/60/90/120, 물품 200/400, 유형 10/100 |
| 추가 정보 | 기존 Gendreau 2006 3L-CVRP에 부족하던 축하중 정보를 실제 차량 자료로 보완; 세미트럭·트레일러 사례 별도 |
| 라이선스 | 열람한 기관 항목 및 저자 README에서 데이터 전체의 명시적 재사용 라이선스 not found |
| 검증 가능 | 총중량만 검사해 놓치는 축하중, 정차별 잔존 적재 변화, 차량별 적재 제한; 회귀용 비교 사례 |
| 불가 | 실제 운송 중 트랙터와 트레일러 분리·동적 배차 및 재사용 시간 분포; 지역별 현행 법정 제한의 직접 인증 |
| 알려진 결함/주의 | 원 Gendreau 사례는 축하중 입력이 없으므로 원본 그대로 축하중 정답으로 사용할 수 없음. 동일 이름이라도 보강본 버전을 구분해야 함 |

출처: 위 기관 데이터, 저자 저장소 및 논문. 실제 차량 모델의 법규 적용은 프로젝트가 기존에 구현한 검증 함수의 담당이며, 이 자료로 전체 법령 준수를 인증하지 않는다.

### 4.3 Leloup 등 — 분할 수집, 3D 적재, 시간창, 공개 해답

Emeline Leloup, Célia Paquay, Thierry Pironet, José Fernando Oliveira, A three-phase algorithm for the three-dimensional loading vehicle routing problem with split pickups and time windows, European Journal of Operational Research 323(1), 45–61 (2025). https://doi.org/10.1016/j.ejor.2024.12.005 ; 기관 서지 https://orbi.uliege.be/handle/2268/325668 . 이 자료는 본 관점에서 우선 선택할 실제적인 물리 회귀 후보이다.

| 꾸러미 | 취득/규모 | 라이선스 | 검증 가능·한계 |
|---|---|---|---|
| 2024-11-29 v1, instances and results | https://data.mendeley.com/datasets/y9rf4nj7rd/1 ; https://doi.org/10.17632/y9rf4nj7rd.1 . 240개 practical instances, Krebs 기반 별도 결과, 반복 15회 표기, SummaryResultsPracticalInstances.csv | CC BY 4.0 | 정차 순서와 도착/출발시각, 차량 안 화물의 위치·치수·질량·회전, 비용·거리, 안정성 및 접근 가능성 제약. 3단계 휴리스틱 해답이므로 전역 최적 인증은 별도 |
| 2026-08-28 v1, model: codes, instances and results | https://data.mendeley.com/datasets/pt8dydr77x/1 ; https://doi.org/10.17632/pt8dydr77x.1 . Code/Instances/Results/Solutions, MILP 및 insert-and-fix 결과 스프레드시트, 경로/적재/일정 | CC BY 4.0(데이터 페이지 표시). 코드 의존성 및 외부 solver 권리는 별도 | 분할 여부, 안정성, 접근 가능성에 따른 결과 차이를 독립 검사. MILP라는 이름만으로 모두 최적 인증된 것으로 처리 금지. 압축 크기/정확 사례 수, 각 solver gap 직접 확인 not found |

2026 논문: Emeline Leloup, Célia Paquay, Thierry Pironet, A model-based heuristic for a three-dimensional loading vehicle routing problem with split pickups and time windows, International Transactions in Operational Research (2026), https://doi.org/10.1111/itor.70264 ; 기관 공개 서지 https://orbi.uliege.be/handle/2268/349421 . 기관의 저자 postprint는 2027-09-23까지 embargo 표시. 데이터/코드 메타데이터는 공개되어 있으나 Mendeley 상세 파일 열람 재시도에서 cache miss가 발생하여 각 파일 내용과 실행 여부는 확인하지 못했다. 전체 논문 원문을 읽었다고 주장하지 않는다. 2024 자료와 2026 자료 모두 검색에서 직접 나타난 공급자 설명·DOI·라이선스를 확인하였다.

실무 제안: 2024의 공개 적재 해답을 정차별 재생해 기존 검사기의 판정을 독립 비교하고, 2026의 MILP/heuristic 파일을 추가 정답 후보로 삼는다. 정차 전후의 하중/접근 가능성/시간창 검사를 분리하여 어떤 제약 때문에 후보가 제거되는지 기록한다. 우리 트랙터/트레일러 분리 및 재배차 경쟁을 동시에 다룬 해답은 not found.

### 4.4 Villegas 등의 truck-and-trailer 사례

Juan G. Villegas, Christian Prins, Caroline Prodhon, Andrés L. Medaglia, Nicolás Velasco (2010), Engineering Applications of Artificial Intelligence 23(5), 780–794, STTRPSD; https://doi.org/10.1016/j.engappai.2010.01.013 . 같은 저자들의 TTRP 연구, Computers & Operations Research 38(9), 1319–1334 (2011), https://doi.org/10.1016/j.cor.2010.11.011 . 저자 다운로드 페이지 https://juangvillegas.com/download/ .

- 저자 페이지에 Chao(2002)의 TTRP 인스턴스 및 satellite depot을 갖는 single truck-and-trailer routing(STTRPSD) 32개 인스턴스 다운로드 링크가 있다.
- TTRP 총 인스턴스 수·ZIP 크기·명시 재배포 라이선스 및 링크에서 현재 실제 ZIP 취득 성공은 not found.
- 접근 가능한 경우 트럭 단독으로 방문 가능한 노드, 트레일러의 위성기지 머무름, 서로 다른 장비 점유를 재생하는 후보로 사용한다. 단일 차량 STTRPSD는 전체 29대 경쟁을 검증하지 못한다. 물류 경로 연구의 목표와 기존 장부가 다르므로 그 해답은 경로 구성/가능성 시험에 사용한다.

추가 후보: Ahmad Bassaleh (2026), The Electric Truck and Trailer Routing Problem with Time Windows, Zenodo v1 https://zenodo.org/records/20623639 . E-TTRPTWData-main.zip 135.3 kB, md5 933e962c50fa793f73bd89a105959bf2(저장소 표시). 창고·충전소·truck/vehicle 고객 구분, 트럭과 트레일러의 별도 용량 및 비용, 시간창, 서비스시간. 권리란은 저자 copyright를 표시하며 명시적인 허용 라이선스는 not found. 인스턴스 개수와 논문 권호/실행 성공 not found. 전기차 충전 제약을 현재 디젤 게임에 암묵적으로 추가하지 않는다. 연결 장비별 용량 입력의 대리 사례로만 검토.

### 4.5 정차별 정확성 지표(제안)

각 정차 k 전후 화물 집합 M_k를 저장하고, 내리는 집합 U_k, 싣는 집합 P_k로 다음 상태를 계산한다.

$$M_{k+1}=(M_k\setminus U_k)\cup P_k,\quad W_k=\sum_{f\in M_k}m_f,\quad V_k=\sum_{f\in M_k}v_f.$$

m_f kg, v_f m³, W_k kg, V_k m³. 상·하차 순서는 실제 엔진 사건 순서를 사용한다. 적재 배치의 비중첩, 방향, 안정성, 취약성, 실제 접근 가능성, 차량별 용량 및 축하중은 각각 별도 불리언으로 검증한다. 문헌과 데이터가 제공하는 제약 유형의 출처: https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.ejor.2024.12.005 .

단순 두 지지점 예시(본 연구가 생성할 단위시험의 해석식): 지지점 간격 L(m), 각 화물의 무게중심 x_f(m), 중력가속도 g(m/s²), 후방 지지반력 $R_b=\sum_f m_f g x_f/L$ (N), 전방 $R_a=\sum_f m_f g-R_b$ (N). 공차, 킹핀과 축군, 제조사 제원은 실제 별도 입력을 써야 한다. 이 단순 모형으로 실제 차량 축하중 인증 금지.

시간창 검사는 $s_{k+1}\ge s_k+\tau_k+T_{k,k+1}$ 및 $e_k\le s_k\le l_k$; 모든 시간은 초 또는 틱으로 일치시킨다. s는 서비스 시작, τ 서비스 및 명시된 추가 정차시간, T 이동시간, e/l 허용 시작/마감. pickup→delivery 선행관계와 수량 보존도 확인한다. 참고: https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://developers.google.com/optimization/routing/pickup_delivery .

독립 정답이 있는 인스턴스에서 다음을 기록:
$$\mathrm{FPR}=\frac{\#\{\text{불가능 정답인데 검사기가 통과}\}}{\#\{\text{불가능 정답}\}},\quad
\mathrm{FNR}=\frac{\#\{\text{가능 정답인데 검사기가 거부}\}}{\#\{\text{가능 정답}\}}.$$
분모는 각각 정답 라벨을 가진 불가능/가능 정차 검사 수, 분모 0은 NA. 해답에 가능 케이스만 있으면 불가능 검증 능력은 not found이며, 하나의 조건만 의도적으로 위반시킨 변이 입력으로 음성 사례를 생성한다. 제안 단위시험: 후방 편중 화물을 남기고 전방 화물을 하역하여 총중량은 줄지만 특정 지지반력이 제한을 넘는 사례, 이동 시작 전에 픽업되지 않은 화물을 배송하는 사례, 트랙터는 반환했으나 트레일러는 검사 중인 사례. 축하중의 실제 수치와 법정 마진은 기존 판 자료를 사용하며 본 연구에서 임의로 지정하지 않는다.

## 5. 공개 실행 코드와 재현성 도구

### 5.1 RidePy

Felix Jung, Debsankha Manik, RidePy: A fast and modular framework for simulating ridepooling systems, JOSS 9(97), 6241 (2024), https://doi.org/10.21105/joss.06241 . 공개 코드 https://github.com/PhysicsOfMobility/ridepy ; 배포 https://pypi.org/project/ridepy/ . PyPI에는 MIT License, Python 3.9 사용 권장, 비 x86-64 Linux에서는 C++ 빌드 환경/Boost가 필요할 수 있다고 명시되어 있다. JOSS 논문 라이선스(CC BY 4.0)와 코드 MIT는 구별한다. JOSS가 연결한 소프트웨어 archive DOI https://doi.org/10.5281/zenodo.11084287 은 열람 오류, 해당 archive의 정확한 버전·바이트 규모 not found.

공개 문서에서 확인한 기능:

| 자료 | 적용 가능 | 적용 불가·제약 |
|---|---|---|
| RandomRequestGenerator | rate(요청/시간단위), seed, 위치 공간, pickup/delivery 시간창 생성. https://ridepy.org/utils/ ; https://ridepy.org/_modules/ridepy/util/request_generators/ | 본 게임의 외생 수요를 임의 교체하면 다른 실험 |
| FleetState 및 dispatcher | 차량 초기 위치/용량, 요청별 dispatch, 실제 이벤트 스트림. 문서의 예제 100요청·8좌석. https://ridepy.org/notebooks/introduction/ | 좌석 수용량으로 kg·축하중·트레일러 조합을 검증할 수 없음 |
| 이벤트 | 제출, 수락, 픽업, 배송 등 타입과 timestamp. https://ridepy.org/events/ | 제조업 비용·작지 이벤트 자체는 구현해야 함 |
| extras | 설정 저장 JSON, 결과 이벤트 JSONL; n_reqs 또는 cutoff, n_vehicles 등을 지정한 실행. https://ridepy.org/extras/ | 문서가 경고하듯 dispatcher 구현이 바뀌면 동일 설정 JSON만으로 결과 동일성을 보장 못함. 버전/소스 고정 필요 |

코드 규모/현재 CPU별 성능/외부 예제를 우리 환경에서 실행한 결과: not found. 독립 사용 시 실행 버전 pin 및 환경 lockfile을 보관한다. 이 도구를 기존 시뮬레이터 대신 사용하기보다 공개 요청 생성기와 사건 타입 설계를 참조한다.

### 5.2 정확해 계산 및 외부 검증

기존 일반 보고서에서 이미 OR-Tools와 SciPy MILP를 조사했다. 본 연구의 새 실험은 SciPy 1.17.0의 milp를 실제 실행하였다. API: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html . MILP 모델과 해답이 정확한 이유는 작은 구간 할당 모형에서 별도 증명할 수 있으며, 실제 game의 정확해가 아니다.

권장 분리:

- 작은 입력: 모든 legal 행동과 hold/reject를 전수 분기, 정수해 및 유효성 검증.
- 독립 두 번째 검사: 타입별 시간 구간 제약 MILP 또는 CP-SAT. 개체별 위치와 결합에 따라 타입으로 집계해도 되는지 증명할 것.
- 큰 입력: 유효한 incumbent/하한/상한/gap/중단 이유를 분리. routing 휴리스틱의 best known solution을 최적해로 승격 금지.
- 외부 대회의 evaluator를 별도 프로세스로 두는 방식 참고: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .
- 논문 알고리즘과 자체 모사 코드는 각각 artifact_id, model_contract, license, provenance, test_vectors, version 및 실행 환경으로 구분.

### 5.3 재사용 근거의 신뢰 등급과 결함 표

| 자원 | 수준 | 우선 조치 |
|---|---|---|
| Porto/UCI | 공개 데이터·명시 라이선스 | 훈련용 시간 분포, 잘못된 DAYTYPE 제외 |
| Chicago | 공개 데이터·약관 참조 | 30초 재배차 정답으로 사용 금지 |
| EURO VRP | 평가 코드·실데이터 기반 인스턴스·결과 | 평가 프로토콜 우선, 비상업 데이터 분리 |
| DiDi | 공개 템플릿·대회 기록 | 인터페이스 참고, 재사용 허가/전체 플랫폼 불명 |
| Amazon | 역사적 정차·화물·순서 | 역사적 순서 ≠ 최적; 비상업 데이터 분리 |
| Krebs/OVGU | 공개 물리 인스턴스 | 축하중 원본과 보강본 구분, 권리 확인 |
| Leloup/Mendeley | 공개 인스턴스·해답·코드 메타데이터 | 실제 파일 획득 후 checksum·gap·가능성 검사; 현재 미실행 |
| Villegas/Bassaleh | 장비 구성·시간창 자료 | 분리 자산 입력 참고, 권리/전체 파일 확인 |
| RidePy | 논문·오픈소스·문서 | 생성/이벤트 구조, 구현 버전 고정 |
| 원 PR/OCR/RBA/KAD | 논문 및 일부 공개 수치 | 저자 실행 패키지 not found; 독립 구현은 별도 라벨 |

출처는 각 자원 절의 URL. 이 표의 우선 조치는 본 연구의 선택이다. 한 데이터셋에 모든 물리·시간·온라인성·비용 검증을 맡기지 않는다.

## 6. 검증 꾸러미 구조와 TAKT에서 보존할 계약

### 6.1 제안하는 4종 패키지

| 패키지 | 목적 | 입력/정답지 | 기존 게임으로 옮길 것 |
|---|---|---|---|
| MATCH-CORE | 이론 경계 단위시험 | 소형 그래프 전수, 공통 d 또는 독립 F, OPT-SEQ/OPT-PATH 구별 | 재사용 제약·동점 정책 검증 |
| TOUR-FEAS | 정차별 물리 법규 후보 필터 | OVGU/Leloup/Villegas의 인스턴스 및 해답, 의도적 변이 음성 사례 | 기존 Legal 함수의 검사 결과와 이유 |
| STREAM | 실제 공개 요청의 평가 구조 | EURO controller, DiDi 관측 계약, Porto/Chicago 완료 관측 대리 | 정보 격리 및 반환 이벤트 로그 |
| FACTORY-29 | 실제 게임 채택 판정 | 봉인 기준판/시드, 동일 외부 요구, 기존 장부 및 법규, 실제 엔진 replay | 기존 판정 계약과 비용/정시율 결과 |

참고 URL: https://arxiv.org/abs/2110.07084 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.17632/y9rf4nj7rd.1 ; https://juangvillegas.com/download/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/ShawnKing98/DiDi-Ride-Hailing ; https://archive.ics.uci.edu/dataset/339/taxi%2B ; https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew ; 내부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 6.2 실제 판의 장부 및 분모

기존 장부 그대로 유지한다(내부 요약을 근거로 한 정의, 원 구현과 계정 세부 재확인 필요).
$$C_\pi=C_{\mathrm{idle}}+C_{\mathrm{late}}+C_{\mathrm{truck}}+C_{\mathrm{inventory}}+C_{\mathrm{other}}.$$
$$C_{\mathrm{late}}=\sum_{j:\ close_j\le H}q_j c_j^{late}\max(close_j-due_j,0).$$
$$OTIF=\frac{\#\{j: due_j\text{가 구간 내},\ close_j\le due_j\}}{\#\{j:due_j\text{가 구간 내}\}}.$$
q_j 개, c_j^{late} 비용단위/(개·틱), H 평가 종료틱, OTIF 분모는 구간 내 납기 작지 수, 0이면 NA. 정지비용은 현행 엔진의 틱당 정지 기준을 호출하고 임의의 조건을 추가하거나 삭제하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

종료 미완료 지각 비용 누락 의심은 원 장부를 유지하면서 별도 보조 지표로만 분석한다. 원 장부 대체 여부는 사용자가 정한 별도 실험·판정 계약으로 결정한다. 29대 합성 시험에서는 장부의 화폐 값이나 OTIF를 생성하지 않는다. 비용 최적화와 수락 최대화의 분모가 다르므로 그 결과를 바꾸어 부르지 않는다.

### 6.3 데이터 계보와 재현 패키지(제안)

단일 manifest에 source_url, 원저자/연도/venue, dataset_version, license_url, downloaded_at, 실제 바이트 수·sha256, 행수·시간대, 컬럼 단위, 제외 규칙 및 건수, 원시 파일과 파생 파일 해시, transformation_version, train/test 분할, seed_streams, solver_version, objective_id, oracle_type, feasibility_contract_id를 기록한다. 원본 접근이 불가능하면 URL, 확인 시각, 오류, not found를 저장하고 다른 출처로 조용히 대체하지 않는다.

공개 데이터와 원래 게임 수요를 섞지 않는다. 외부 자료로 추정한 입력은 교정 팔(CALIBRATION), 동일 게임 수요를 사용한 알고리즘 비교는 POLICY 팔로 별도 관리한다. 실제 도크 혼잡은 행동에 의해 달라질 수 있으므로 다른 정책의 관측된 전체 순회시간을 강제 주입하지 않는다. 대신 외생 충격만 동일하게 하고 내생 대기를 각 정책에서 다시 계산한다. 29대 비교에서는 트럭 수와 현재 법적 제약, 후보 생성 규칙, 외부 작지, 초기 상태, 비용 장부를 고정한다.

## 7. 신규 자체 실행 — 다중 자산과 보완 보상을 포함한 소형 전수 벤치마크

### 7.1 왜 새 생성기가 필요한가

기존 일반 보고서의 합성 사례는 이동 위치 및 트럭 능력·점유시간을 검증했으나 트랙터/트레일러 반환 분리와 비가산 조립 보상을 함께 실행한 것은 아니었다. 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md 의 7~10절. 이번에는 각각의 장비 ID를 독립 상태로 두며, 작은 모형에서 정확해를 계산하여 어느 자산이 병목인지 드러낸다. 다정차 실제 적재, 운전휴식, 도크 물리, 기존 게임 경제 장부는 이 생성기 밖에 있으며 4절 자료와 실제 Legal 함수로 따로 검증한다. 이는 명시적으로 다른 합성 목적을 시험하는 것이고, 게임 장부를 변경하는 조치가 아니다.

### 7.2 생성 정의 및 정수 모형

모형은 두 고정 거점 z∈{0,1}, 두 종류 화물 k∈{0,1}, 트랙터 능력 s∈{0,1}. s=1은 두 종류 모두 운반 가능, s=0은 k=0만 가능. 트레일러는 정확한 종류 k만 지원한다. 한 화물 운송에 트랙터 한 대 및 호환 트레일러 한 대가 동시에 필요하고, 순회 후 같은 거점으로 복귀한다고 가정한다. 트랙터 점유 h_j, 트레일러 점유 h_j+e_j(복귀 뒤 추가 점검 등의 대리 지연), 단위는 합성 틱. 요청마다 사전 고정 실현값이 있으며 정책은 선택 전 이를 알 수 없다. 화물은 h_j 종료까지 전달된다고 가정한다. 복귀 위치와 정차 서비스는 축약하였고, 실제 복합 투어의 시간 분포라는 주장을 하지 않는다.

각 요청 j는 release a_j에 한 번만 처리 여부를 결정. $x_{js}\in\{0,1\}$는 호환 가능한 같은 거점의 능력 s 트랙터와 종류 k_j 트레일러에 배정했는지. $c^T_{zs},c^L_{zk}$는 각 거점/유형 대수. $x_j=\sum_s x_{js}$.

$$\sum_s x_{js}\le1,\quad x_{js}=0\quad\text{if }s<k_j.$$
$$\sum_{j:z_j=z,\ a_j\le t<a_j+h_j} x_{js}\le c^T_{zs}\quad\forall z,s,t.$$
$$\sum_{j:z_j=z,\ k_j=k,\ a_j\le t<a_j+h_j+e_j} x_j\le c^L_{zk}\quad\forall z,k,t.$$

첫 번째 최대화 $R_{count}=\sum_j x_j$ (건). 두 번째는 요청을 두 개씩 묶은 그룹 g의 완성쌍:
$$y_g\in\{0,1\},\quad y_g\le x_j\quad\forall j\in g,\qquad R_{pair}=\sum_g y_g.$$
각 그룹은 한 종류씩의 화물 두 건. R_pair 최대화 시 y_g=1이면 두 건 수락, 두 건을 모두 수락한 경우 y_g=1이 최적 목적에 유리하다. 모든 수락된 요청은 생성기의 종료시각(마지막 트랙터/트레일러 반환 이후)까지 완료한다고 가정한다. 보상은 완성쌍 건수로서 제조 라인의 실측 생산량/원 비용이 아니다. 두 목적의 OPT-PATH는 서로 다른 최적 정책일 수 있다.

시간구간 모형의 정확성(자체 유도): 같은 거점/능력 트랙터는 완전히 교환 가능하다고 가정하므로 정수로 선택된 구간들을 시작시간 순으로 그 시점의 빈 ID에 배정할 수 있다. 빈 ID가 없다면 해당 시점 중첩 구간 수가 용량을 초과하여 위 제약과 모순이다. 트레일러 구간에도 동일한 논리가 적용되고, 각 요청의 두 배정은 독립적으로 가능한 ID를 선택하면 된다(추가 결합별 제약이 없다는 가정). 따라서 이 축약 모형에 한해 집계 MILP는 정확 feasible 집합의 투영이다. 실제 서로 다른 위치 이동, 결합 호환, 운전자 시간, 물리 적재는 이 교환 가능성을 깨뜨릴 수 있다.

BOM 대리 반례: $v(\{A\})=v(\{B\})=0$, $v(\{A,B\})=1$. 독립 고정 가중치의 합으로는 세 값을 함께 만들 수 없다. 위 모형은 독립 점유시간·가산 보상에 의존하는 논문 정리가 어디서 적용되지 않는지 확인하기 위한 별도 반증 사양이다. 논문 가정의 근거: https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 ; 실제 내부 BOM 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 7.3 전수 범위와 정책

트랙터 2대, 네 요청을 t=0,1,2,3에 하나씩 공개. 두 화물쌍 각각 A→B 또는 B→A, 거점 z=0/1, h=1/2, e=0/1을 각 요청마다 전수. 거점 배치 L0은 두 트랙터(고능력 1, 저능력 1) 및 두 종류 트레일러가 거점 0; L1은 고능력 트랙터와 A/B 트레일러가 0, 저능력 트랙터와 B 트레일러가 1. 따라서 각 배치 $2^2\cdot(2\cdot2\cdot2)^4=16,384$ 입력, 총 32,768. L0에는 거점1의 불가능 요청도 포함한다.

G,S,R,P,C의 규칙은 1.3절과 같다. 모든 현재 가능 요청을 즉시 수락하는 정책으로, 요청 자체를 미리 보류/재정렬하지 않는다. R은 두 순열 전체 평균, P는 2틱 주기의 두 순열을 각 기간 독립 생성하므로 총 4개 순열열의 정확 평균이다. C는 오래 전에 선택한 ID 우선. 모든 정책은 동일 요청 순서와 실제 h/e, 동일 자산 초기 상태를 사용하고 가능한 현재 ID만 보인다. 오프라인은 모든 거절 및 모든 legal tractor/trailer 쌍의 선택을 분기한다. 반환은 [시작, 종료)이다. 정책은 현재 반환 사건으로 idle 집합만 갱신한 뒤 선택한다. 코드의 simulator가 실제 h/e를 읽어 미래 사건을 만든다.

### 7.4 실제 전수 결과

모든 수치는 9절 코드를 본 채팅에서 실행하여 얻었다. 합계의 R/P는 순열 기대값 합이다. 최솟값은 $\min_{I:OPT(I)>0}\mathbb E_\xi[R_A(I,\xi)]/OPT(I)$ 로, 본 유한 입력·고정 실현 모형의 최소 관측값이다. 이론적 경쟁비율의 증명 아님.

| 배치/목적 | 양의 OPT 입력 수 | OPT 합계 | G | S | R | P | C |
|---|---:|---:|---:|---:|---:|---:|---:|
| L0 수락 | 15,360 | 30,208 | 28,384 | 30,208 | 29,296 | 29,300 | 28,896 |
| L0 완성쌍 | 7,168 | 7,584 | 5,264 | 6,944 | 6,104 | 6,108 | 5,680 |
| L1 수락 | 16,384 | 41,760 | 41,568 | 41,568 | 41,568 | 41,568 | 41,568 |
| L1 완성쌍 | 9,984 | 11,136 | 10,368 | 10,368 | 10,368 | 10,368 | 10,368 |

| 배치/목적 | G 최솟값 | S 최솟값 | R 최솟값 | P 최솟값 | C 최솟값 |
|---|---:|---:|---:|---:|---:|
| L0 수락 | .50 | 1.00 | .75 | .75 | .50 |
| L0 완성쌍 | .00 | .00 | .00 | .00 | .00 |
| L1 수락 | .50 | .50 | .50 | .50 | .50 |
| L1 완성쌍 | .00 | .00 | .00 | .00 | .00 |

L0에서 S의 수락합은 OPT와 같다. 이 제한된 입력만의 결과이며 일반 최적이라는 주장은 아니다. 같은 S의 완성쌍 합계는 OPT보다 640쌍 작고 최소 비율은 0이다. 가산 수락 최대화의 성공과 보완성 보상의 실패를 분명히 분리한다. L1은 각 위치별 가능한 트랙터가 사실상 하나로 제한되어 순위 정책이 행동을 바꾸지 못한다. 이는 차량 총대수와 현재 호환 후보 수를 구별해야 한다는 구체적 시험 사례다.

L0에서 G 대비 S/R/P 각각의 수락 승/동/패=1,800/14,584/0, 완성쌍 1,656/14,728/0(무작위 정책은 기대값 기준); C는 수락 512/15,872/0, 완성쌍 416/15,968/0. L1은 전 정책 16,384개 동률. **약한 ID G보다 개선됨만으로 채택하면 안 된다.**

전수 입력 범위를 모두 포함했으며, 분모 0은 최솟값에서 제외하였다. 각 입력에서 온라인 값이 오프라인보다 크지 않음을 assert로 확인했다. 개체별 가능한 ID 배정을 직접 열거하였다. 원본 공개 파일을 사용한 결과가 아니라 자체 합성 입력의 ground truth이다.

## 8. 신규 자체 실행 — 29대 짝 비교, 공통 지연 충격과 BOM 보완성

### 8.1 생성 조건

동일한 2거점·두 종류 모형을 29개 트랙터, 26개 트레일러로 확장. 수량(본 연구의 임의 설정)은 아래와 같다.

| 거점 | 능력 1 | 능력 0 | 트레일러 A(k=1) | 트레일러 B(k=0) |
|---|---:|---:|---:|---:|
| 0 | 5 | 10 | 4 | 9 |
| 1 | 5 | 9 | 4 | 9 |
| 합계 | 10 | 19 | 8 | 18 |

t=0..17 각 틱에 4개 쌍을 생성, 첫 화물 a=t, 둘째 a=t+1; 두 종류의 순서는 균등 난수. 그룹은 같은 거점(균등 난수). 총 72쌍·144요청/실현. e는 각 요청 {0,2} 균등. 두 지연 조건:
- IID: h∈{2,6} 균등, 요청별 독립.
- SHOCK: h∈{2,6} 균등, 같은 공개 틱의 모든 요청이 공통 값 사용. 틱 간 독립.
두 조건은 h의 주변분포를 동일하게 설계한다. 고정 시드별 거점·종류·요청 공개·e 테이프는 같은 값이고 실제 h만 별도 스트림으로 생성한다. 각 조건 15개 seed=0..14, 온라인 난수 seed=10000+seed. 초기 탐색에서는 IID h={1,2,3}, SHOCK h={2,6}을 사용해 분포 평균도 달랐으므로 본 최종 비교에서는 그 초기 값을 제외하고 주변분포를 맞춘 통제 실험으로 교체했다. 이 결정은 본 연구의 실험설계 선택이며 실제 판의 추정 분포 아님.

이 자료는 확률론의 자원별 사용마다 iid인 원 모형과도 완전히 일치하지 않는다. 동일 요청의 h는 어떤 자원을 배정하더라도 같게 고정해 반사실 외생 테이프를 공유한다. SHOCK은 의도적으로 독립성을 깬다. 트랙터/트레일러 점유를 구분하고 완성쌍을 따로 비교하므로 원 논문 경쟁비율 재현 실험이 아니다.

오프라인: 7.2절 정수 제약으로 각 실현에 대해 수락 최대화와 완성쌍 최대화를 각각 풀어 60개 정수 최적화. SciPy 1.17.0 milp에서 status=0, mip_gap<1e-8을 모두 확인하였다. 온라인 5개 정책을 30개 실현에 재생(150회); 각 값이 해당 목적의 최적해 이하임을 확인하였다. 작은 입력은 개체별 전수 열거, 큰 입력은 집계 MILP이며, 전체 작은 입력에 대한 별도 MILP 교차 검증은 미실행. 각 큰 해의 개체별 스케줄을 파일로 내보내 재생하는 절차는 not found/미수행이며, 대신 7.2절의 교환가능 구간 모형 논리를 제시한다.

### 8.2 수락 건수 및 완성쌍 결과

아래는 실제 실행 출력이다. 평균 ratio는 15개 양의 OPT 실현 각각에 대해 정책 값/해당 목적 OPT를 계산한 뒤 단순 평균한 값으로, 이론 $\rho$와 다르다. 모든 값은 무차원 비율 또는 건수.

| 조건 | 정책 | 수락 총합 | 수락 mean ratio | 완성쌍 총합 | 완성쌍 mean ratio |
|---|---|---:|---:|---:|---:|
| IID | OPT-PATH | 1477 | 1 | 568 | 1 |
| IID | G | 1233 | .8352 | 284 | .5012 |
| IID | S | 1357 | .9191 | 404 | .7120 |
| IID | R | 1341 | .9084 | 384 | .6777 |
| IID | P | 1339 | .9069 | 386 | .6803 |
| IID | C | 1335 | .9043 | 383 | .6759 |
| SHOCK | OPT-PATH | 1414 | 1 | 529 | 1 |
| SHOCK | G | 1212 | .8579 | 290 | .5475 |
| SHOCK | S | 1312 | .9278 | 385 | .7265 |
| SHOCK | R | 1292 | .9134 | 369 | .6959 |
| SHOCK | P | 1304 | .9220 | 377 | .7103 |
| SHOCK | C | 1279 | .9042 | 353 | .6647 |

위 합계의 최대 가능 외부 요청은 조건당 15×144=2160, 쌍은 15×72=1080. 실제 완료 비율을 요청 전체로 계산할 때는 이 분모를 사용해야 한다. 위 mean ratio의 분모는 각각 최적 수락/최적 완성쌍으로 다르다. OPT-PATH의 두 최대치가 같은 스케줄의 결과라는 뜻도 아니다.

| 조건 | 후보 vs S | 수락 평균 차(건) | 수락 승/동/패 | 완성쌍 평균 차(쌍) | 완성쌍 승/동/패 |
|---|---|---:|---|---:|---|
| IID | R | -1.067 | 1/4/10 | -1.333 | 0/5/10 |
| IID | P | -1.200 | 1/3/11 | -1.200 | 0/5/10 |
| IID | C | -1.467 | 1/4/10 | -1.400 | 3/2/10 |
| SHOCK | R | -1.333 | 0/4/11 | -1.067 | 0/7/8 |
| SHOCK | P | -.533 | 1/7/7 | -.533 | 1/7/7 |
| SHOCK | C | -2.200 | 1/1/13 | -2.133 | 1/0/14 |

비교량은 $d_s=R_{A,s}-R_{S,s}$, 평균 $\bar d=\sum_s d_s/15$; 승/동/패는 d_s>0,=0,<0의 실현 수. 무작위 R/P는 큰 시험에서 실현당 정책 난수 한 번만 사용하여 정책 자체 기대값의 정밀 추정은 아니다. 신뢰구간과 사전 승인된 비열등성 마진은 not found/본 시험에서 설정하지 않았다. 따라서 통계적으로 모든 실제 환경에서 S가 우월하다고 결론내리지 않는다. 그러나 **이 시험에서 대안의 robust 우위라는 가설은 지지되지 않는다.** PR 또는 상관 타이브레이크를 즉시 실제 기준 정책으로 교체하지 말라는 부정 증거로 사용한다.

IID 대비 SHOCK의 차이도 주의한다. 주변분포를 동일하게 설계했으나 각 유한 표본의 실제 점유시간 합계와 배정 상호작용은 다르다. 따라서 평균 ratio가 SHOCK에서 커 보인다는 이유로 공통 충격이 일반적으로 성능을 개선한다고 말할 수 없다.

### 8.3 원시 결과(재현 확인용)

각 셀은 수락/완성쌍, 각 행은 seed. OPT의 두 값은 별개 최적화이다. 출처: 본 보고서 실행 코드/실행 출력.

| IID seed | OPT | G | S | R | P | C |
|---:|---|---|---|---|---|---|
|0|92/34|81/18|86/23|86/23|86/23|85/21|
|1|99/40|81/20|89/25|88/24|88/25|86/24|
|2|99/37|83/17|90/27|89/23|88/23|90/25|
|3|101/42|79/16|92/30|90/27|91/28|88/26|
|4|96/38|78/16|88/26|87/25|87/25|86/25|
|5|92/35|78/18|89/28|89/28|87/27|89/26|
|6|98/35|82/19|87/25|87/25|86/24|88/26|
|7|101/38|86/23|94/31|91/28|92/28|94/31|
|8|103/41|89/25|93/27|90/25|93/27|91/26|
|9|101/38|85/20|97/30|96/29|97/30|95/29|
|10|99/38|80/18|88/24|84/21|86/22|87/25|
|11|101/40|78/15|93/30|92/29|91/29|89/24|
|12|100/38|84/19|90/27|92/27|91/27|87/23|
|13|100/38|86/21|92/25|91/24|88/23|92/26|
|14|95/36|83/19|89/26|89/26|88/25|88/26|

| SHOCK seed | OPT | G | S | R | P | C |
|---:|---|---|---|---|---|---|
|0|96/35|77/17|85/22|84/22|83/21|81/21|
|1|103/40|85/20|95/30|95/30|95/30|92/28|
|2|91/34|74/15|81/23|80/22|80/22|78/19|
|3|87/30|78/16|84/26|82/23|83/24|80/21|
|4|98/38|86/22|93/28|92/26|93/28|91/27|
|5|86/34|76/16|82/21|80/21|81/20|80/19|
|6|99/36|87/25|88/27|88/27|89/28|91/29|
|7|93/33|84/19|87/25|86/23|87/24|87/22|
|8|105/41|91/26|100/35|100/34|99/34|99/33|
|9|86/29|77/20|83/22|82/22|83/22|81/21|
|10|94/37|80/21|87/25|83/25|85/25|85/22|
|11|87/32|75/14|79/21|78/20|78/19|76/19|
|12|102/38|88/24|99/33|98/32|99/33|96/30|
|13|89/35|76/17|78/20|78/20|78/20|77/18|
|14|98/37|78/18|91/27|86/22|91/27|85/24|

### 8.4 실제 게임 채택 시험에 필요한 추가 근거와 반증 기준

현재 자료에서 29대 실제 판의 재생 입력, 실행 엔진, 법규·적재 검사 전체, 봉인된 시드와 원 장부의 시드별 기록은 not found. 위 실험은 그 결과가 아니다. 기존 일반 보고서 역시 실제 판 실행 불가를 기록했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md .

실제 채택 실험의 제안:

| 팔 | 변경 가능 | 반드시 고정 |
|---|---|---|
| B0 | 없음, 현재 가동 정책 | 판/엔진 버전, 차량 29, 외부 수요, 초기 상태, 법적 물리 가능 후보, 장부 |
| S0 | 현재 점수 동점에서 제한 능력 우선 | 나머지 동일 |
| R0/P0 | 현재 점수 동점에서 고정/주기 순위 | 나머지 동일, 주기 사전 고정 |
| C0 | 상관 선택 변형 또는 원형을 명확히 구분 | 나머지 동일 |
| OPT-PATH | 미래 외생 테이프에 접근하는 별도 oracle, legal 후보만 | 같은 제약, 동일 요구/장부 |
| H0 | 종료 열린 지각 보조 지표 | 행동 로그 동일, 기존 원 장부 불변 |

비교마다 비용차 $d_s^C=(C_{A,s}-C_{B,s})/C_{B,s}$ (C_B>0), OTIF차 $d_s^O=OTIF_{A,s}-OTIF_{B,s}$ (비율 또는 100을 곱해 %p), 법규 위반 건수, 새 blocked, 종료 열린 작지 수, 트랙터·트레일러별 점유와 반환 이유, 물리 불가능 후보수를 원시값으로 보관. 기존 판정 계약의 허용 마진은 not found이므로 임의 확정하지 않는다. 내부 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

반증 트리: (a) 공개 prefix 동일시 행동이 다르면 정보 누출; (b) legal 필터가 달라졌다면 비교 무효; (c) 비용이나 OTIF의 방향이 강한 기준 대비 안정되지 않으면 정책 이전 보류; (d) 논문 목적과 원 장부 간 보완성이 달라 수락이 증가해도 비용이 개선되지 않으면 정리 이전 기각; (e) 데이터 라이선스 또는 실제 계측의 진실값이 없으면 제품 통합 보류. 이 기준은 본 연구의 제안이며 사용자 승인 판정 계약을 대체하지 않는다.

## 9. 재현 코드 — 본 연구자가 직접 실행한 합성 검증

아래는 실행한 핵심 코드의 단일 파일 형태(소형 실행과 최종 주변분포를 맞춘 대형 실행을 합침). 원 논문 구현을 복제한 코드가 아니다. Python 표준 라이브러리와 numpy, scipy 1.17.0. SciPy API 근거 https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html . 재현 시 요구 목록과 라이브러리 버전을 고정하고 출력 원시값을 위 표와 비교한다. 소형/대형 출력의 차이가 있을 경우 버전, 난수, solver 상태를 확인한다. 이 Markdown만 저장하며 외부 데이터를 복제 배포하지 않는다.

~~~python
from itertools import product
import random, collections as co
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix

# req=(release,zone,kind,tractor_duration,trailer_extra,pair)
# tractor=(zone,skill), trailer=(zone,kind)
def score(req, chosen):
    g=co.Counter(req[j][-1] for j in chosen)
    return len(chosen),sum(v==2 for v in g.values())

def replay(req,tr,tl,rule,seed=0,ranks=None):
    rng=random.Random(seed); T=set(range(len(tr))); L=set(range(len(tl)))
    et=[]; el=[]; last={}; epoch={}; chosen=set()
    for j,(t,z,k,h,e,g) in enumerate(req):
        T.update(i for a,i in et if a<=t)
        et=[(a,i) for a,i in et if a>t]
        L.update(i for a,i in el if a<=t)
        el=[(a,i) for a,i in el if a>t]
        a=[i for i in T if tr[i][0]==z and tr[i][1]>=k]
        b=[l for l in L if tl[l]==(z,k)]
        if not a or not b:
            continue
        if rule=='G':
            i=min(a)
        elif rule=='S':
            i=min(a,key=lambda i:(tr[i][1],i))
        elif rule=='C':
            i=min(a,key=lambda i:(last.get(i,-1),i))
        else:
            p=0 if rule=='R' else t//2
            if p not in epoch:
                epoch[p]=(ranks[p] if ranks is not None
                          else rng.sample(range(len(tr)),len(tr)))
            i=min(a,key=lambda i:epoch[p][i])
        l=min(b); last[i]=j; chosen.add(j); T.remove(i); L.remove(l)
        # Simulator transition, not policy selection: realized h,e.
        et.append((t+h,i)); el.append((t+h+e,l))
    return score(req,chosen)

def tiny(req,tr,tl):
    best=[0,0]
    def f(j,T,L,x):
        if j==len(req):
            for q,v in enumerate(score(req,x)):
                best[q]=max(best[q],v)
            return
        t,z,k,h,e,g=req[j]
        f(j+1,T,L,x)
        for i,(zi,s) in enumerate(tr):
            if zi!=z or s<k or T[i]>t:
                continue
            for l,p in enumerate(tl):
                if p!=(z,k) or L[l]>t:
                    continue
                a=list(T); b=list(L)
                a[i]=t+h; b[l]=t+h+e
                f(j+1,a,b,x|{j})
    f(0,[0]*len(tr),[0]*len(tl),set())
    return best

def exact(req,tr,tl,q):
    T=co.Counter(tr); L=co.Counter(tl)
    cols=[(j,s) for j,(t,z,k,h,e,g) in enumerate(req)
          for s in (0,1) if s>=k and T[z,s] and L[z,k]]
    groups=co.defaultdict(list)
    for j,r in enumerate(req):
        groups[r[-1]].append(j)
    pairs=list(groups.values())
    n=len(cols)+len(pairs); ix=co.defaultdict(list)
    for c,(j,s) in enumerate(cols):
        ix[j].append(c)
    rows=[]; ub=[]
    def row(d,u):
        rows.append(d); ub.append(u)
    for j in range(len(req)):
        row({c:1 for c in ix[j]},1)
    H=max(t+h+e for t,z,k,h,e,g in req)
    for (z,s),cap in T.items():
        for a in range(H):
            row({c:1 for c,(j,b) in enumerate(cols)
                 if b==s and req[j][1]==z
                 and req[j][0]<=a<req[j][0]+req[j][3]},cap)
    for (z,k),cap in L.items():
        for a in range(H):
            row({c:1 for c,(j,b) in enumerate(cols)
                 if req[j][1:3]==(z,k)
                 and req[j][0]<=a<req[j][0]+req[j][3]+req[j][4]},cap)
    for p,v in enumerate(pairs):
        for j in v:
            row({len(cols)+p:1,**{c:-1 for c in ix[j]}},0)
    rr=[]; cc=[]; vv=[]
    for i,d in enumerate(rows):
        for c,v in d.items():
            rr.append(i); cc.append(c); vv.append(v)
    c=np.array([-int(q==0)]*len(cols)+[-int(q==1)]*len(pairs),float)
    res=milp(c,integrality=np.ones(n),bounds=Bounds(0,1),
             constraints=LinearConstraint(
                 coo_matrix((vv,(rr,cc)),shape=(len(rows),n)).tocsc(),
                 -np.inf,ub),options={'mip_rel_gap':0})
    assert res.status==0 and res.mip_gap<1e-8,(res.status,res.message)
    return round(-res.fun)

def small():
    layouts=[([(0,1),(0,0)],[(0,1),(0,0)]),
             ([(0,1),(1,0)],[(0,1),(0,0),(1,0)])]
    for tr,tl in layouts:
        vals=list(product(range(2),[1,2],[0,1]))
        total=np.zeros((6,2)); worst=np.ones((5,2))
        pos=np.zeros(2,int); wlt=np.zeros((4,2,3),int)
        for bits in product([0,1],repeat=2):
            kinds=[bits[0],1-bits[0],bits[1],1-bits[1]]
            for seq in product(vals,repeat=4):
                req=[(j,z,kinds[j],h,e,j//2)
                     for j,(z,h,e) in enumerate(seq)]
                opt=np.array(tiny(req,tr,tl))
                total[0]+=opt; pos+=opt>0
                out=[]
                for r in 'GSRPC':
                    if r in 'RP':
                        out.append(np.mean([
                            replay(req,tr,tl,r,ranks=dict(enumerate(rs)))
                            for rs in product([(0,1),(1,0)],
                                              repeat=1 if r=='R' else 2)
                        ],axis=0))
                    else:
                        out.append(np.array(replay(req,tr,tl,r)))
                for a,x in enumerate(out):
                    assert np.all(x<=opt)
                    total[a+1]+=x
                    worst[a]=np.minimum(worst[a],
                        np.divide(x,opt,out=np.ones(2),where=opt>0))
                    if a:
                        for q in range(2):
                            wlt[a-1,q,0 if x[q]>out[0][q]
                                else 1 if x[q]==out[0][q] else 2]+=1
        print('SMALL',tr,'N',4*len(vals)**4,'positive',pos.tolist(),
              'totals',total.tolist(),'worst',worst.tolist(),
              'W/T/L',wlt.tolist(),flush=True)

def gen_matched(seed,shock):
    r=random.Random(seed)
    d=random.Random(100000+seed)
    c=random.Random(200000+seed)
    common=[c.choice([2,6]) for _ in range(19)]
    req=[]; g=0
    for t in range(18):
        for _ in range(4):
            z=r.randrange(2); k=r.randrange(2)
            for a,b in [(t,k),(t+1,1-k)]:
                e=r.choice([0,2]); iid=d.choice([2,6])
                h=common[a] if shock else iid
                req.append((a,z,b,h,e,g))
            g+=1
    return sorted(req,key=lambda x:(x[0],x[-1]))

def large():
    tr=[(0,1)]*5+[(1,1)]*5+[(0,0)]*10+[(1,0)]*9
    tl=[(z,k) for z in range(2) for k in (0,1)
        for _ in range(9 if k==0 else 4)]
    for seed in range(15):
        a,b=gen_matched(seed,False),gen_matched(seed,True)
        assert [r[:3]+r[4:] for r in a]==[r[:3]+r[4:] for r in b]
    for shock in (False,True):
        data=[]
        for seed in range(15):
            req=gen_matched(seed,shock)
            opt=[exact(req,tr,tl,q) for q in (0,1)]
            out=[replay(req,tr,tl,r,10000+seed) for r in 'GSRPC']
            assert all(np.all(np.array(v)<=opt) for v in out)
            data.append([opt]+out)
        a=np.array(data)
        print('MATCHED',shock,'rows',data,'totals',a.sum(0).tolist(),
              'ratios',(a[:,1:,:]/a[:,0:1,:]).mean(0).tolist())
        for i,r in enumerate('RPC',3):
            d=a[:,i,:]-a[:,2,:]
            print(r,'mean',d.mean(0).tolist(),'w/t/l',
                  [(int(sum(d[:,q]>0)),int(sum(d[:,q]==0)),
                    int(sum(d[:,q]<0))) for q in (0,1)])

if __name__=='__main__':
    small()
    large()
~~~

코드의 주의점: 정책 결정 블록은 h/e를 사용하지 않으며 실제 반환을 이벤트 큐로 처리한다. 그러나 같은 함수가 숨은 전체 req를 반복하며 simulator와 policy가 물리적으로 별 프로세스로 격리된 구현은 아니다. 공개 prefix 변이 자동 검사는 현재 미실행. 실제 제품에서는 controller가 숨은 테이프를 보관하고 policy는 관측 객체만 받도록 분리하며 그 변이 시험을 필수화한다. 이 코드는 정차별 3D 물리·법규를 모델링하지 않고 타입 호환을 대리 사용하므로 그런 검증을 통과했다고 주장할 수 없다. 실험 데이터는 본 보고서 내 생성기로 재현 가능하며 외부 원자료 라이선스에 의존하지 않는다. 연구 보고서의 실행 코드에 대한 별도의 배포 라이선스는 사용자의 저장소 정책에 따른다(별도 공개 라이선스 not found).

## 10. 최종 권고 및 근거 매핑

이 관점에서 바뀌는 판단은 "온라인 매칭 논문이 좋다"가 아니라 "어떤 범위의 실행 결과가 어디까지 검증되는가"이다. 원 이론에 가까운 회귀시험과 물리/시간 제약을 깨뜨리는 반증시험, 그리고 실제 장부 비교를 서로 다른 검증 층으로 나누고, 공개 데이터의 권리를 명시한다. 29대 합성 실행은 실제 판의 성공 증거가 아니며 오히려 강한 탐욕보다 순위 변형을 우선 채택할 근거를 제공하지 못했다.

| 권고(우리 사례에서 변경할 것) | 근거 URL |
|---|---|
| X006-D01. 이론 구현 사양 및 분모 분리. 대량재고·단위재고, 공통 d, 독립 F 및 고정 가산 보상 여부를 테스트 명세에 기록 | https://pubsonline.informs.org/doi/10.1287/moor.2022.0242 ; https://pubsonline.informs.org/doi/10.1287/opre.2021.0695 ; https://digitalcommons.njit.edu/fac_pubs/3835/ |
| X006-D02. 공개 요청/숨은 미래/오프라인을 controller로 분리. 무제한 차량인 EURO 목적을 원 장부로 바꾸어 부르지 않음 | https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/ShawnKing98/DiDi-Ride-Hailing |
| X006-D03. Porto의 15초 GPS, Chicago의 가명 완료 이력을 시간/위치 대리 보정에만 사용. 30초 정확 배차·미수락 수요 추론 금지 | https://archive.ics.uci.edu/dataset/339/taxi%2B ; https://data.cityofchicago.org/Transportation/Taxi-Trips-2013-2023-/wrvz-psew |
| X006-D04. 경로·정차·화물 계층을 따로 유지하고 역사적 순서를 최적해와 분리 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://doi.org/10.1287/trsc.2022.1173 |
| X006-D05. 매 정차 축하중/안정성/접근·시간창 재검증; 가능 해답과 인위적 불가능 변이로 검사 | https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.17632/y9rf4nj7rd.1 ; https://doi.org/10.17632/pt8dydr77x.1 |
| X006-D06. 트랙터와 트레일러 분리 점유·가용·결합 기록, 장비별 용량과 제한의 별도 입력 | https://juangvillegas.com/download/ ; https://zenodo.org/records/20623639 ; 본문 7~9절 자체 시험 |
| X006-D07. 외부 코드·데이터 권리 및 버전 분리, 실제 원본/파생 파일 해시, 요청/픽업/완료 event ledger 유지 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/LICENSE ; https://ridepy.org/events/ ; https://ridepy.org/extras/ ; https://doi.org/10.17632/pt8dydr77x.1 |
| X006-D08. 32,768개 전수 및 29대 30경로의 합성 정답지를 회귀 기준으로 사용. PR/C 우월성 가설의 직접 이전 보류 | 본문 7~9절 자체 코드와 원시 결과; solver https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html |
| X006-D09. BOM 완성쌍과 가산 처리건수를 분리하고, 원 장부/OTIF/법적 제약/외부 수요를 보존한 실제 29대 기준판 비교 후 채택 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X006/webgpt.md ; 본문 8절 |
