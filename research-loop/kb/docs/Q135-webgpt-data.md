---
id: Q135-webgpt-data
question_id: Q135
domain: logistics
source: webgpt-data
title: 확률적 재고 경로 문제 — 보완 품목과 차량 대수 한도
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q135 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 보완재 다품목·유한 차량 확률적 재고/생산 경로: 재사용 가능한 공개 증거

조사일: 2026-11-29. 대상: TAKT 자동차 부품 인바운드 이산사건 시뮬레이션. 이 글은 Q135 일반 보고서에 대한 **데이터·코드·검사기 관점의 보완 연구**다. 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q135/webgpt.md ; 확인한 blob SHA 9d8fcfeb673572e2974481a1ecfce56022e4ccba)를 읽고, 기존에 다룬 Archetti/Coelho IRP, HEC ARP, Renault LNS, DIMACS, 범용 ALNS의 일반론을 반복하지 않는다. 대신 실제로 내려받을 수 있는 추가 자산, 논문과 실행 패키지의 연결, 사용 허가, 시험 입력/출력 및 전이 실패 조건을 조사한다.

방법: 일반 웹 검색으로 저자·출판사·기관 데이터 저장소·경진대회·GitHub 원본을 확인했고, 일부 GitHub 파일 목록·README·라이선스는 GitHub 플러그인으로 직접 읽었다. Deep Research 미사용. ZIP 및 대형 데이터의 내부 전수 검사, 솔버 실행, TAKT 실행, 독립 재현, 상업적 이용 법률 검토는 수행하지 않았다. 일부 원문 페이지는 접근 제한/캐시 실패, 일부 PDF 스크린샷은 열기 실패가 있어 확인 가능한 원문 텍스트 및 저자 제공 메타데이터로 한정했다. 확인하지 못한 항목은 **not found**로 기록한다. 아래 수치는 출처가 보고한 원래 실험 조건의 수치 또는 명시적으로 표시한 산술/시험 설계이며, TAKT에서 측정한 성능이 아니다.

## 1. 요약: 하나의 거대한 벤치마크보다 검증 가능한 조합

**가장 중요한 추가 발견은 자동차 다단계 생산 네트워크의 공개 BOM 데이터다.** Moetz, Quetschlich, Otto가 공개한 2020년 자료는 12개 노드, 11개 연결, 28,049개 제품 구조, 14일 고객 수요 및 생산·재고 관련 필드를 제공한다. CC BY 4.0이다. 일반 보고서에서 Quetschlich 등의 연구 원자료 공개 다운로드를 not found로 남겼으나, 이번에 해당 자료의 공개본을 확인했다. 특정 BMW·Škoda·Toyota·Hyundai 공장별 실제 트럭·작지 원장과 동일한 자료를 발견했다는 뜻은 아니다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.17632/pr3sdy5vp3.1 ; 논문 Quetschlich, Moetz, Otto (2021), European Journal of Operational Research 290(1), 144–158, https://doi.org/10.1016/j.ejor.2020.08.005 .

추가로 확인한 핵심 자료는 다음과 같다. **직접 적합**은 적어도 하나의 핵심 메커니즘을 검증할 수 있다는 뜻이며, 전체 TAKT 장부에 대한 독립 검증을 의미하지 않는다.

| 우선 | 자산 | 직접 검증 가능한 축 | 전체 TAKT 검증을 막는 요소 | 원본 |
|---|---|---|---|---|
| A1 | Automotive production network | 실제 산업 사례의 다단계 제품 구조/BOM·수요·물류망·용량 | 30초 차량별 실적, 작지 정지·지각 요율, 확률 공개 규칙 미확인 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| A2 | InferOpt_DSIRP | 동적 확률 수요, 미래 정보 차단, 평균/샘플/학습 정책 비교 | 단일 품목·단일 차량·단일 공급자 | https://github.com/tonigreif/InferOpt_DSIRP |
| A3 | Raa cyclic stochastic IRP | 다차량, 반복 주기, 안전재고 및 급송 | 순환계획, 비상 운송 허용, NC 라이선스, BOM 없음 | https://data.mendeley.com/datasets/f76s5s2pxs/1 |
| A4 | MIRP / IRPTW / PRPTW | 유한 차량·기간·방문·경로·시간창/수량 제약 | 결정적 수요, 일반적으로 보완재 조립이 아님 | https://github.com/paoloparonuzzi/MIRP ; https://doi.org/10.1007/s00291-026-00850-5 |
| A5 | Stochastic PRP datasets | 생산·배송 확률 시나리오, 생산과 재고의 연결 | 부패성 단일제품, 실시간 물리 차량 및 BOM 아님 | https://github.com/bashirimahdi/Stochastic-PRP-for-perishable-products |
| B1 | Stockpyl | 다품목 BOM 재고 흐름과 확률 재고정책의 독립 참조 | 기간형 재고 시뮬레이션, 경로 최적화 아님 | https://github.com/LarrySnyder/stockpyl |
| B2 | 제약·불확실성 모듈용 추가 자료 | 시간 의존 이동, 다단계 생산, 다단계 확률 운송 조달, 대규모 SKU | 각각 전체 문제의 일부 | https://github.com/faycalt/TDIRP ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; https://github.com/INFORMSJoC/2025.1141 ; https://researchdata.bath.ac.uk/976/ |
| B3 | 동적 VRP 경진대회, SVRPBench | 숨긴 평가셋·시간 제한·분포 이동·경로 실행 | 재고/생산/BOM 장부 없음 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html |

**not found:** 위 요소 모두를 함께 제공하는 공개 독립 데이터셋, 즉 확률 수요·공급, 다단계 보완재 BOM, 상류 생산과 하류 조립, 유한한 개별 트럭, 도크/휴식/복귀 제약, 30초 정지 비용, 작지별 납기, 8.6일 유한 지평선까지 동일한 공개 시뮬레이터와 정답지는 찾지 못했다. 공개 자료의 일부 조건을 채택하는 것과 실제 산업 정책의 경제적 효과가 검증된 것은 구별해야 한다.

## 2. (a) 공개 자산으로 검증할 운영적 정의와 입력 계약

기존 내부 조건: 1틱=30초, Leipzig 24,780틱, 공급자→부품 공장→조립 공장, 모든 BOM 부품이 있어야 배치 시작, 정지 비용과 작지 종료 시 지각 비용, 동일 시드 쌍 비교. 이는 사용자 제공 사양이다. 이하 데이터 계약과 합성 시험은 연구 제안이지 공개 데이터의 실제 필드를 추정한 것이 아니다.

### 2.1 결정에 필요한 자료의 분리

| 검증 대상 | 최소 데이터/정보 | 공개 자산이 줄 수 있는 증거 |
|---|---|---|
| 생산·조립 | 제품·공장·BOM 수량·초기/최대 재고·생산능력·기간·완료 이벤트 | 산업 네트워크, Stockpyl, 다단계 lot sizing: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 |
| 경로와 적재 | 노드 ID·비용/시간 행렬·차량 용량·차량 수·방문 순서·품목별 수량 | MIRP, 시간창, TDIRP: https://github.com/paoloparonuzzi/MIRP ; https://doi.org/10.1007/s00291-026-00850-5 ; https://github.com/faycalt/TDIRP |
| 확률적 공개 시점 | 결정 전 재고·이력·예측, 결정 후 공개되는 수요/충격, 분리된 평가 난수 | DSIRP 데이터 및 평가 코드: https://arxiv.org/abs/2402.04463 ; https://github.com/tonigreif/InferOpt_DSIRP |
| 차량 희소성 | 차량별 위치·적재·시간·약속, 전체 차량의 중복 예약 금지 | 유한 차량 공개 문제와 동적 경진대회 일부: https://github.com/paoloparonuzzi/MIRP ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 경제적 가치 | 작지 ID·공개 시각·납기·수량·종료, 정지 청구 상태, 연료/임금/감가/재고 요율 | TAKT 장부 자체의 독립 원자료: not found |
| 외부 현장 타당성 | 동일 공장의 차량 궤적·도크·재고·작지·실제 비용을 연결한 자료 | 공개 자동차 산업 사례의 구조는 있으나 다섯 판의 통합 실적은 not found |

특히 기간별 운송량 상한이 있다는 사실과 물리적 트럭 N대가 각 시간에 하나의 투어만 수행할 수 있다는 사실은 다르다. 하나의 공장 생산능력을 차량 수로 환산하거나, 하루 단위 배송을 30초 단위 실제 도착 이벤트라고 부르지 않는다. 실제 값이 없으면 null/not found로 보존하고 별도의 합성 파생 케이스에서 가정한다.

### 2.2 결정 시각과 미래 정보의 재현 가능한 명세

시각 t에서 공개된 상태를 S_t, 공개 정보집합을 F_t, 다음 외생 충격을 ξ_{t+1}이라 하면,

$$
a_t=\pi_t(S_t),\qquad S_{t+1}=f(S_t,a_t,\xi_{t+1}).
$$

a_t는 F_t만 이용해야 한다. 두 재생 파일의 t까지 공개 입력이 같고 t 이후만 다르다면, 동일한 정책 난수 상태에서 두 행동이 같아야 한다. 이렇게 **비선견성 자체를 테스트**한다. 동적 확률 IRP의 대표적인 재현 구조는 Greif 등(2024)의 학습/평가 코드에 있다. 출처: https://arxiv.org/abs/2402.04463 ; https://github.com/tonigreif/InferOpt_DSIRP .

공통 스키마 제안: source_id, source_version, source_file_sha256, scenario_id, node_id, item_id, parent_item, child_item, qty_per_batch, initial_stock, available_at, release_tick, due_tick, vehicle_id, capacity_unit, arc_from, arc_to, travel_time, time_unit, cost_unit, visibility_tick, original_or_derived, generator_version. 필수 필드 누락 시 원본 모드에서는 거부하거나 해당 시험을 N/A 처리한다. 운송시간이 달력일로 명확히 표시된 경우에 한해서 하루=2,880틱으로 변환하고, 실제 이동시간을 보수적으로 올림하는 별도의 어댑터를 기록한다. 근무일/교대 기간의 길이가 알려지지 않으면 달력일로 단정하지 않는다.

## 3. (b–d) 핵심 공개 데이터: 다운로드·라이선스·크기·방법·한계

### 3.1 자동차 산업의 BOM과 다단계 흐름 — 기존 조사에 대한 중요 보완

**Moetz, Quetschlich, Otto (2020), Dataset of an automotive production network, Mendeley Data v1.**
- 접근: https://data.mendeley.com/datasets/pr3sdy5vp3/1 에서 파일 다운로드. DOI https://doi.org/10.17632/pr3sdy5vp3.1 .
- 파일: 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 제공 페이지 표시 크기 1.01 MB. 공개본 라이선스 CC BY 4.0. https://creativecommons.org/licenses/by/4.0/
- 데이터 설명: 1개 OEM, 4개 1차 공급사, 2개 2차 공급사; 노드 12개, 연결 11개, 제품 구조 28,049개, 초기/최대 재고, 생산능력·기간, 초기 흐름 및 14일 고객 수요를 포함한다. 제품 구조 개수와 서로 다른 물리 SKU 개수가 반드시 동일하다고 해석하지 않는다. 출처: 위 데이터 DOI와 제공 페이지.
- 관련 연구: Quetschlich, Moetz, Otto (2021), European Journal of Operational Research 290(1), 144–158, https://doi.org/10.1016/j.ejor.2020.08.005 . 제품 구조, 생산 및 운송 사이의 연결을 모델링한 산업 사례.
- 직접 검증: BOM 읽기, 상류 생산/공급→하류 재고 및 조립, 생산능력에 따른 중간재 공급 제약, 제품 구조 규모 확장성. 공개 원본의 집계 단위에서 흐름 모형을 검산할 수 있다.
- 검증 불가: 이 파일에 특정 공장의 트럭별 일별 실제 운행 로그, 모든 주문 공개 시각, 30초별 라인 정지, 작지 지각 요율이 포함된다는 근거 not found. 원자료의 모든 시트·셀은 이번에 독립 파싱하지 않았다. 개별 공장 명칭·익명화 정도·원본 실측과 재구성 비율·차량 수의 정확한 원시 필드는 not found. 공개된 산업 사례라는 점을 넘어 원시 현장 센서 데이터라고 주장하지 않는다.
- 알려진 데이터 오류: not found. XLSB의 수식·외부 링크·빈 셀·중복 BOM 및 cycle 여부는 다운로드 후 확인할 항목이지 발견한 결함이 아니다. 코드 재현 패키지/정답 파일은 not found.

**검사할 수량 보존식(이 글의 어댑터 정의):**

$$
I_{ip,t+1}=I_{ipt}+A_{ipt}-D_{ipt}+P_{ipt}-\sum_g b_{ipg}u_{igt}-E_{ipt}.
$$

I는 노드 i의 품목 p 재고[개], A/D는 실제 완료된 입·출고[개], P는 해당 구간에 완료된 생산 산출[개], E는 기타 실제 소비[개], b는 배치당 필요 수량[개/배치], u는 생산 시작 수[배치]. I는 예약과 운송 중 물량을 구별한다. 집계 기간 내부 사건 순서는 원본에서 알 수 없는 경우 검증 범위 밖이다.

한 제품 g의 단독 자재 기준 생산상한은

$$
K_{igt}=\min_{p:b_{ipg}>0}\left\lfloor I^{avail}_{ipt}/b_{ipg}\right\rfloor.
$$

다제품이 재고를 공유하면 각각의 K를 합하지 않고 모든 p에 대해 Σ_g b_{ipg}u_{igt}≤I^{avail}_{ipt}를 검사한다. 이는 BOM 정의의 산술적 귀결이며, 이 산업 자료를 TAKT의 보완재 테스트 입력으로 변환하는 방법이다. 원래 산업 모델의 수식 및 네트워크 사례 출처: https://doi.org/10.1016/j.ejor.2020.08.005 .

활용 제안: 원본에서 하위 부품이 두 개 이상인 생산 구조를 규칙에 따라 선택하고, ID를 추출한 뒤 전체 BOM으로 확장한다. 어떤 실제 품목 ID가 선택될지는 이번에 파싱하지 않았으므로 not found. 특정 소형 구조만 손으로 유리하게 고르지 않도록 선택 규칙과 원본 해시를 먼저 고정한다. 실제 물리 차량을 붙일 경우 원본의 운송량 제한과 별개로 합성 제약으로 기록한다.

### 3.2 동적 확률 IRP — 실행 가능 평가 패키지의 직접 참조

**Greif, Bouvier, Flath, Parmentier, Rohmer, Vidal (2024), arXiv:2402.04463.** 정식 권호/학술지 채택 상태는 이번 확인에서 not found. 논문 https://arxiv.org/abs/2402.04463 ; 코드 https://github.com/tonigreif/InferOpt_DSIRP .

| 항목 | 확인 결과 |
|---|---|
| 라이선스 | 저장소 MIT, 실제 LICENSE 확인: https://github.com/tonigreif/InferOpt_DSIRP/blob/main/LICENSE . 별도 외부 자료 권리까지 자동으로 부여된다는 해석은 금지; 합성 데이터 외부 권리의 별도 명시 not found |
| 데이터 | instances 디렉터리 API에서 JSON 40개, normal/uniform/bimodal/contextual 각 10개, 총 105,716,418 byte (JSON 표시 크기 합, 압축 아님, .DS_Store 제외). https://api.github.com/repos/tonigreif/InferOpt_DSIRP/contents?ref=main ; https://api.github.com/repos/tonigreif/InferOpt_DSIRP/contents/instances?ref=main |
| 문제 구조 | 단일 공급자·단일 품목·단일 차량, 10고객, order-up-to(OU), 공급자 생산능력 무한 및 공급자 보유비 미포함. https://arxiv.org/abs/2402.04463 |
| 생성 조건 | 합성 좌표/유클리드 이동, 수요 유형 4개, 수요 평균 10–100 및 정규/균등 분포 표준편차 2–10, 용량 2–4배 평균 수준, 차량 용량 1.5Σ_i μ_i, 부족 비용/보유비 비율 200 또는 400. 역사 수요 관측 50개, 본 논문 평가 기간 10. https://arxiv.org/abs/2402.04463 |
| 실행 | Julia 환경, 논문 실험 Julia 1.8.5 및 Gurobi 11.0. README의 setup/train/evaluate 명령 제공, 상용 솔버 라이선스는 MIT 코드와 별도. https://github.com/tonigreif/InferOpt_DSIRP ; https://arxiv.org/abs/2402.04463 |
| 확인된 주의점 | README의 데모 evaluation_horizon=6과 논문 실험 기간 10을 동일시하지 않는다. issue #1(열림)은 test/evaluation/validation 이름의 혼동을 지적한다. issue #5(열림)는 readInstance의 pattern 인수 제거 요청이다. 이는 확인된 문서/설계 이슈이지 결과 오류가 독립적으로 재현되었다는 뜻은 아니다. https://github.com/tonigreif/InferOpt_DSIRP/issues/1 ; https://github.com/tonigreif/InferOpt_DSIRP/issues/5 |

데이터 접근 예: git clone https://github.com/tonigreif/InferOpt_DSIRP.git 후 README와 Julia 환경 파일을 읽고, 본래 제공 JSON의 키·평가 시점 정의를 유지한다. README가 제공하는 예시(환경 및 정확한 파일 존재 확인 후 실행; 이 조사에서는 실행하지 않음):

~~~bash
julia setup_environment.jl
julia evaluate_benchmark.jl --instance_id normal-10_202212-1314-0055-0af411a5-e0e5-486d-9cbf-13fa3c8ece0a --demand_type test --policy mean --evaluation_horizon 6
~~~

출처: https://github.com/tonigreif/InferOpt_DSIRP . 논문 수치를 재현할 때에는 데모와 달리 원 논문의 평가 설정, 시드 및 기간을 사용해야 한다.

**실행 모형에서 볼 것:** 매 기간 방문 y_i∈{0,1}를 결정하면 OU 보충량은 현재 재고 I_i와 상한 U_i에 대해 q_i=(U_i−I_i)y_i (I_i≤U_i)이다. 차량 적재 Σ_i q_i≤Q. 이 단순 구조를 이용하는 prize-collecting capacitated TSP는 각 방문 가치 p_i를 가진 근사 문제의 예다.

$$
\max_{x,y}\sum_i p_i y_i-\sum_{ij}c_{ij}x_{ij},
\quad \sum_i q_i\le Q.
$$

x는 경로 아크 사용 여부, c는 이동 비용, p는 방문의 추정 경제적 가치. 연결·부분순환 제거 등은 별도 필요. 위 표현은 논문의 접근을 읽기 위한 요약 모형이며 동일 코드 수식을 그대로 옮긴 것이 아니다. 출처: https://arxiv.org/abs/2402.04463 .

**수치 및 전이:** 논문 표 2에서 anticipative baseline 대비 보고 상대 성능값(낮을수록 좋음)은 Baty 56.13%, Sampling 25.57%, Anticipative DAgger 24.79%, Voting 23.43%이다(해당 실험 조건, lookahead 6). 표 5의 lookahead 3과 6은 각각 23.29%, 23.43%로 보고되지만 contextual 수요의 짧은 지평선은 더 불리하다. 같은 논문의 학습 표에서 sample generation 10.2 대 311.4, policy update 802.5 대 996.2 single-core CPU hour로 보고된 비교도 있다. 모든 계산시간을 온라인 결정시간으로 환산하지 않는다. 상대 성능값을 TAKT 총비용 절감률로 해석하지 않고, 미래 정보를 쓰는 anticipative benchmark는 정책이 실행할 수 있는 비교팔에서 배제한다. 출처: https://arxiv.org/abs/2402.04463 .

TAKT 적용: 평균예측과 시나리오 정책의 정보경계, 정책 학습 RNG 분리, 서로 다른 수요형태에 대한 held-out 검증은 그대로 가져올 수 있다. 그러나 단일 트럭/품목 결과는 다품목 상호보완성과 차량 간 경쟁을 검증하지 못한다. 특히 OU 상한을 채우는 방문이 작지에 필요한 부품의 결합을 보장하지 않는다. 다차량·BOM·작지 지각을 넣은 변경판은 신규 실험이다.

### 3.3 다차량 확률 수요와 순환 투어: Raa 데이터

Raa, Aouam (2021), International Journal of Production Economics 234, 108059, https://doi.org/10.1016/j.ijpe.2021.108059 . 데이터: https://data.mendeley.com/datasets/f76s5s2pxs/1 ; https://doi.org/10.17632/f76s5s2pxs.1 .

- 데이터 저장소에서 v1 내려받기. CC BY-NC 3.0으로 표시된다. 상업적 사용이 주 목적이면 이 라이선스에 의한 이용 범위를 넘을 수 있으므로 명시적 추가 허가 확보 전 상업적 배포/통합 대상으로 선정하지 않는다. https://creativecommons.org/licenses/by-nc/3.0/ .
- 압축 전체 크기, 파일/인스턴스 개수, 원 소스 코드, 정답 해, 독립적으로 확인된 데이터 오류: not found. 논문과 데이터 메타데이터의 확인 범위에 한한다.
- 모델은 확률적 소비 아래 다차량 반복 방문 주기와 안전재고/운송을 고려하고, 누적 수요가 차량 용량을 넘으면 급송하는 경제적 trade-off를 포함한다. 논문 출처: https://doi.org/10.1016/j.ijpe.2021.108059 .
- 검증: 동일 고객군에서 방문 주기 변화, 안전재고와 부족/급송 리스크, 제한된 용량에서 경로 설계가 만드는 공급 안정성.
- 한계: 초과 수요를 긴급 외부 차량/운송으로 처리할 수 있는 원문 모델과, 실제 정해진 차량만 재배치하는 TAKT 정책은 실행 가능 행동집합이 다르다. 급송을 금지한 TAKT에서 동일 비용/서비스 달성은 not found. 보완재 BOM 및 작지 종료 장부 없음.

독립 용량 위험 지표의 예(원문 비용함수 자체가 아니라 제안하는 비교 지표):

$$
e_r=\mathbb E[(D_r-Q_r)^+],\qquad
p_r=\Pr(D_r>Q_r).
$$

D_r는 한 반복 주기에서 해당 투어가 처리해야 하는 수량[개 또는 적재 단위], Q_r는 동일 단위의 차량 용량. e_r는 평균 초과량, p_r는 초과 확률. 동일 주기·같은 수요 시나리오에서 산출하고 초과량을 즉시 구매/운송할 수 있다고 가정하지 않는다. 제안 지표의 배경인 급송·순환 운송은 위 논문에 근거한다.

### 3.4 확률적 생산 경로 원본 ZIP: 부패성 제품 사례

Mousavi, Bashiri, Nikzad (2022), Computers & Operations Research 142, 105725, https://doi.org/10.1016/j.cor.2022.105725 . 기관 공개 원문: https://pure.coventry.ac.uk/ws/portalfiles/portal/53722084/Published.pdf . 논문에 연결된 자료 https://github.com/bashirimahdi/Stochastic-PRP-for-perishable-products .

| 항목 | 확인 결과 |
|---|---|
| 데이터 접근 | GitHub API 목록 https://api.github.com/repos/bashirimahdi/Stochastic-PRP-for-perishable-products/contents 에서 두 ZIP 파일 직접 확인 |
| 크기 | Dataset 1.zip 763,152 byte, Dataset 2.zip 2,233,815 byte. 압축 내부 인스턴스 개수/해 파일은 not found |
| 라이선스 | 저장소 루트에 명시적 LICENSE·README·실행 코드가 확인되지 않음. 데이터 재사용 허가 not found. 논문 공개 라이선스와 별개 |
| 수치 조건 | 고객 수 10/20/30/40/50, 기간 3/5/7, 시나리오 10/20/30 등의 생성 조건. 차량 6대·용량 322와 5대·용량 8,000, 수요 균등분포 [5,24] 및 [22,498]로 다른 데이터 조건을 구성. 논문 표 3/4 출처 https://pure.coventry.ac.uk/ws/portalfiles/portal/53722084/Published.pdf |
| 환경 | Julia·CPLEX 12.7.1, 3.5GHz 6-core, 32GB, Windows 10. 같은 논문 |
| 결함 | 알려진 수치 오류 not found. README·명시적 라이선스·원 실행 코드 부재가 독립 재현의 제약이다. |

논문은 생산과 배송 경로를 확률적 수요·재고·제품 신선도/폐기와 연결한다. 생산량, 배송 및 경로 결정과 시나리오별 재고를 분리하는 구조를 검증하는 데 유용하다. 단일 부패성 제품이므로 보완재 BOM, 재공품, 하류 조립, 정지/작지 지각, 확률이 공개될 때마다 온라인으로 개별 차량을 재배치하는 정책은 검증하지 않는다. 신선도 제약을 자동차 작업 지시의 납기 페널티로 이름만 바꾸어 비교하지 않는다. 출처: https://doi.org/10.1016/j.cor.2022.105725 .

### 3.5 적응형 확률 생산 경로: 데이터 접근이 불완전한 방법 비교

Kermani, Cordeau, Jans (2024), Computers & Operations Research 169, 106745, https://doi.org/10.1016/j.cor.2024.106745 ; https://www.sciencedirect.com/science/article/pii/S030505482400217X .

논문은 two-stage adaptive routing, 시나리오별 문제, progressive hedging(PH)과 TSP 제한 PRP 후 CVRP를 활용한다. 보고된 P2 계열은 5–20고객, 3기간, 1차량; G2 계열은 3차량까지, 3기간 5–30고객 또는 6기간 최대 20고객을 포함한다. M 신규 계열은 6/9기간과 부족 페널티 50 등 다른 조건을 사용한다. 논문은 100 시나리오를 사용하며 500/1,000 증가가 충분한 추가 이익을 주지 않았다는 해당 설정의 관찰을 보고한다. 4노드 설명 예에서 기대비용 1854.2 대 1594.7의 차이(약 14.0%: (1854.2−1594.7)/1854.2)는 그 예에 한정된다. 원문 출처: https://doi.org/10.1016/j.cor.2024.106745 .

재현 핵심인 데이터 공개 문구는 선행 연구를 참조한다. 신규 M 원본 파일 직접 다운로드, 전체 파일 개수·크기, 명시적 데이터 라이선스, PH 실행 코드 및 독립 확인된 오류는 not found. 따라서 새로 확인한 ZIP으로 분류하지 않는다. 공개 코드가 없다는 사실을 해당 방법이 잘못되었다는 뜻으로 해석하지 않는다.

PH의 일반적인 합의 변수 형태를 작은 참조 문제에 사용할 수 있다. 확률 p_ω의 시나리오별 공통 결정 복제 x_ω에 대해,

$$
\bar x=\sum_\omega p_\omega x_\omega,\qquad
x_\omega\approx\arg\min_{x\in X_\omega}
\left\{C_\omega(x)+\lambda_\omega^\top x+
\frac{\rho}{2}\|x-\bar x\|^2\right\}.
$$

λ는 합의 제약의 승수, ρ>0는 알고리즘 페널티, C_ω는 시나리오별 비용. 실제 알고리즘은 원문 세부사항을 따라야 한다. 정수 경로의 경우 PH 적용 자체가 전역 최적성 보장을 의미하지 않는다. 현재 공개되지 않은 미래의 전체 수요를 한 번에 공개하는 2단계 모델을 30초 DES의 실제 정보 구조로 간주해서도 안 된다. 근거: 위 Kermani 등 논문.

## 4. 결정적 인스턴스를 이용한 경로·제한 차량의 독립 검산

### 4.1 다차량 IRP 파일과 실제 해: MIRP

Laganà, Malaguti, Monaci, Musmanno, Paronuzzi (2024), Computers & Operations Research 169, 106717, https://doi.org/10.1016/j.cor.2024.106717 . 자료 https://github.com/paoloparonuzzi/MIRP ; 파일 메타데이터 https://api.github.com/repos/paoloparonuzzi/MIRP/contents .

| 원본 파일 | 압축 크기 | 용도 |
|---|---:|---|
| instances_irp.zip | 100,006 B | 소형 입력 |
| instances_irp_large.zip | 113,557 B | 대형 입력 |
| Solutions.zip | 849,223 B | 원 문제의 해/경로 및 배송량 |

저장소 파일 목록 및 논문에 근거한다. 저장소 루트 README와 파일은 공개되어 있지만 명시적 데이터/해 라이선스와 솔버 구현은 not found. 내려받을 수 있는 것과 코드의 수정·재배포 권리는 다르다.

논문 수치: 소형 640개 설계 중 2개 infeasible 제외, 대형 240개; 차량 수 2/3/4/5, 기간 3/6, 소형 3기간의 노드 수 5–50 또는 6기간 5–30, 대형 50/100/200; 500×500 좌표 격자, 반올림 유클리드 거리, 보유비 low 0.01–0.05/high 0.10–0.50. 표기된 노드 수가 항상 고객 수와 같은지는 원본 형식에서 확인한다. 논문 실험은 결정적 단일품목이며 재고부족 허용 문제가 아니다. 출처: https://doi.org/10.1016/j.cor.2024.106717 .

방법: ILS 기반 matheuristic, 경로 열 집합과 정수 마스터, 열 교체·확장 등의 계산 구조. 재고 보존·운송량·차량당 적재·방문 연결성을 독립 검사하고, 논문 해를 재채점한다. 알려진 문제는 두 infeasible 케이스가 존재한다는 점이다(데이터가 잘못되었다고 단정하지 않는다). 그 ID/원인 및 제공 ZIP에 어떤 형태로 포함되는지는 다운로드 검사 전 not found. 공개 해가 best known이면 입증된 최적해와 구별한다. 신규 휴리스틱이 BKS보다 작은 유효 비용을 내면 자동으로 버리지 말고 검사기 및 목적함수 차이를 확인한다.

원본 해 검사의 최소 제약(본 보고서 정의):

$$
\sum_{r\in R_t}z_{rt}\le M_t,\quad
\sum_i q_{irt}\le Q_r z_{rt},\quad
I_{i,t+1}=I_{it}+\sum_r q_{irt}-d_{it}.
$$

z는 투어 r의 선택, M_t는 기간별 차량 수 제한, Q_r는 적재용량, q는 배송량, d는 소비량. 실제 차량이 여러 투어를 수행하거나 기간을 넘는 경우에는 이 첫 식을 그대로 적용하지 않고 점유 시간 제약을 사용한다. 원본은 자체 규칙대로 검산하고 TAKT에 대한 제약 변환을 별도 기록한다.

### 4.2 시간창 IRP/PRP: 최신 exact 결과로 하한 및 시간창 검증

Fauß, Gschwind (2026), OR Spectrum 48, 627–668, https://doi.org/10.1007/s00291-026-00850-5 ; https://link.springer.com/article/10.1007/s00291-026-00850-5 . 저자 제공 데이터 페이지로 명시된 URL https://wiwi.rptu.de/fgs/logistik/prptw-bpc .

- 논문에 인스턴스와 상세 결과 공개 위치가 명시된다. 직접 페이지 접속은 이번 확인에서 실패했으므로 실제 다운로드 성공으로 기록하지 않는다. 파일 개별 이름·크기·데이터 라이선스·실행 소스 코드는 not found.
- 492 IRPTW 및 768 PRPTW 인스턴스, 고객 10–100, 기간 3/6. branch-price-and-cut exact 방법. 결정적 수요와 시간창, 기간별 생산/재고/운송 연결을 검사할 수 있다. 확률적 공개 시점이나 작업지시 종료 지각과는 다르다.
- PRPTW 374/768개에서 최적성을 입증(48.70%), 논문의 평균 계산시간 3945.1초; 7,200초 제한 및 별도 restricted master 900초. IRPTW 기존 미해결 62건 해결을 보고한다. 비교 가능한 부분집합에 대한 222/384(57.81%) 대 109/192(56.77%) 등은 각 분모가 다르므로 일대일 성능 차이로 계산하지 않는다. CPLEX 20.10, Intel Xeon Gold 6126 2.6GHz 단일 스레드 조건. 출처: 위 논문.
- 중요한 실험 설계 관찰: IRPTW의 high/medium 차량 용량 설정에서 같은 최적해가 발생하는 경우를 저자가 논의하며, PRPTW의 제약적인 low 용량을 만들기 위해 medium 용량을 절반 내림하는 방식을 사용한다. 차량 희소성 실험에서 이름이 low/high라는 이유만으로 실제 용량 제약이 활성화됐다고 판단하지 말아야 한다. 알려진 입력 파일 오류 not found. 출처: 위 논문.

TAKT에서는 시간창이 고객 방문의 hard feasibility인지, 작지 납기가 목적함수의 soft lateness인지 별도 검증한다. 방문이 시간창을 만족해도 생산이 멈출 수 있고, 늦은 배송을 허용하는 TAKT에서는 시간창 해의 비용이 곧 작지 지각 비용이 아니다.

### 4.3 시간 의존 IRP: 이동시간 어댑터

TDIRP repository: https://github.com/faycalt/TDIRP ; 파일 메타데이터 https://api.github.com/repos/faycalt/TDIRP/contents .

README가 설명하는 250 인스턴스, 기간 3/6, 고객 수 5–30 또는 5–20, 시간 스텝 1/12/30/60/120 및 각 조합의 반복 생성 구조를 확인했다. Benchmark.zip 5,180,610 byte(압축). 정확한 시간 스텝의 물리 단위는 원문 포맷에서 확인하고 30초 틱과 동일하다고 추정하지 않는다. README와 ZIP 외 원 실행 코드·명시적 라이선스·저자/연도/출판지의 확정 서지·알려진 데이터 버그는 not found.

이 자료는 시간에 따라 변하는 결정적 이동시간을 검증한다. 확률적 교통으로 해석하지 않는다. 다음은 TAKT 어댑터의 추천 검사식이다. 출발 t에서 이동시간 τ_ij(t)≥0, 도착 a_ij(t)=t+τ_ij(t). FIFO를 가정하는 모델이라면 t1≤t2일 때

$$
a_{ij}(t_1)\le a_{ij}(t_2)
$$

인지 검사한다. FIFO 위반이 발견되면 해당 데이터의 실제 의미(추월 가능, 구간별 평균, 대기 허용 여부)를 확인하고 모델 가정을 선택한다. 이번 조사에서 실제 원본 위반을 발견했다는 뜻은 아니다. 출처: https://github.com/faycalt/TDIRP (시간 의존 입력 제공 근거); 위 수식은 FIFO 정의를 적용한 검사 제안.

## 5. 부분 물리/수급 모델에 대한 오픈소스·공개 산업 데이터

### 5.1 Stockpyl: BOM 재고 흐름의 별도 구현

Lawrence V. Snyder (2023), INFORMS TutORials in Operations Research, 156–197, https://doi.org/10.1287/educ.2023.0256 . 코드 https://github.com/LarrySnyder/stockpyl , 설치 https://pypi.org/project/stockpyl/ , 다품목 문서 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html , 시뮬레이션 문서 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; API https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html .

MIT 코드. Python에서 pip install stockpyl. 패키지의 데이터/테스트 총개수와 설치 크기는 이번 조사에서 not found. 버전을 고정해야 한다. 문서는 BOM을 사용한 다품목 생산/수급, 수요와 disruption, 기간별 상태 기록을 설명한다. 문서상 BOM 정의는 product pair에 붙는 전역 관계이며 동일 product의 서로 다른 node별 BOM을 임의로 다른 식으로 설정할 수 있다고 가정하지 않는다. 외부 공급 경계 및 raw material 명세를 문서에 따라야 한다. known numerical bug not found. 확인된 제약은 기간형 event order와 제품 구조 표현이며, 유한 물리 차량의 경로를 계산하는 도구가 아니다.

예시 API 흐름(실행하지 않은 설계):

~~~python
from stockpyl.sim import simulation
# network: 문서에 따라 생성한 multi-product SupplyChainNetwork
simulation(network, num_periods=14, rand_seed=123, consistency_checks='W')
~~~

출처: 위 API 문서. 구체적인 import 및 버전별 옵션은 설치 후 확인한다. 예시의 14기간·시드 123은 실험 제안이지 Stockpyl 표준 검증값이 아니다.

검증할 대상은 동일 BOM 및 동일 입력 이벤트를 가진 참조 모형에서 재고와 생산 수량이 일치하는지다. period t의 입고/주문/출고 순서가 TAKT와 다르면 타임라인을 명시적으로 맞춘 작은 결정적 사례에서만 비교한다. 시뮬레이터의 RNG 문자열이 같다고 두 언어에서 난수가 같다고 주장하지 않고, 같은 수요 테이프를 먹이거나 결정적 케이스를 먼저 사용한다.

### 5.2 다단계 생산·lot sizing 독립 데이터

Simonis, Nickel (2023), Data in Brief 49, 109440, https://doi.org/10.1016/j.dib.2023.109440 . 데이터: https://data.mendeley.com/datasets/mm7yr6t7pp/1 .

- Mendeley Data v1, CC BY 4.0, XLSX 165 KB(제공자 표시), 11개 탭. 논문 전체는 9개 사례(다단계 5개, 별도 포장 관련 4개)를 다루며, 여기서 쓰려는 것은 다단계 익명화 tablet 관련 사례 5개이다. 논문 및 데이터 페이지 참조.
- 데이터는 용량, 연계된 생산 로트 및 backorder 등을 포함한 생산계획 검증에 유용하다. 제조 공정·생산 구조의 추가 사례이지 자동차 운송 실측 데이터가 아니다.
- 접근: 위 저장소의 다운로드 파일 사용. 전체 솔버 구현, 실제 오류 보고, 각 인스턴스의 최적해를 독립 재현한 자료는 not found.
- 제안: SET1–SET4로 수량 변환 규칙을 조정하고 SET5를 untouched 검증셋으로 봉인한다. SET5의 구체적인 모든 제품·공정 구조는 실제 XLSX 로딩 후 확정한다. API/bulking/packaging 간 흐름이나 해당 데이터가 정의한 생산 단계에서 재고 보존·용량 및 백로그 처리를 비교한다. 차량, 도크, 법규, 결품 정지 원장에는 별도 테스트가 필요하다.

### 5.3 품목 수가 많아질 때: 창고 주문·재고 경로 자료

Çelik, Archetti, Süral (2022), European Journal of Operational Research 301(3), 1117–1132, https://doi.org/10.1016/j.ejor.2021.11.056 . University of Bath 데이터(2021): https://researchdata.bath.ac.uk/976/ ; https://doi.org/10.15125/BATH-00976 .

제공 페이지의 620개 .dat/.txt 데이터, ZIP 약 13 MB, CC BY 4.0. 300개 소형(25–150개 picking item, 3–15기간), 320개 대형(450개 품목, 15기간); 창고 aisle 및 수요의 편중(20/80 등)을 생성하는 조건을 포함한다. 출처: 데이터 페이지 및 위 논문. 이는 품목별 빈도, 물류 처리 및 경로 구조의 크기 증가를 검증할 수 있는 합성 창고 자료다. 창고 내부 거리·선반 방문을 공장 간 수송시간이나 법적 운전시간으로 옮기지 않는다. 재현 실행 코드·알려진 파일 결함 not found. 이 데이터로 BOM 상호보완성을 검증하려면 별도 파생 BOM을 만들고 원본과 분리해야 한다. 450품목 규모가 큰 공장 네트워크의 동적 최적화 성능을 보장하지 않는다.

### 5.4 확률 수급과 운송 자원의 조달: MIT 재현 패키지

Wu, Shan, Adulyasak, Cordeau (2026), INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2025.1141 . 데이터/코드 스냅샷 DOI https://doi.org/10.1287/ijoc.2025.1141.cd ; https://github.com/INFORMSJoC/2025.1141 ; 개발 저장소 https://github.com/LingxiaoWu2021/SFPTMP .

저장소 README는 논문 실험에 쓰인 소프트웨어 및 데이터 스냅샷이 MIT로 배포된다고 명시한다. 실제 파일 목록 https://api.github.com/repos/INFORMSJoC/2025.1141/contents 에서 Instances/Dev10, Dev20, Dev30, Dev40, Dev50, Results, Sourcecode/inc, Sourcecode/src를 확인했다. Benchmark_Methods.pdf는 259,353 B이며, 데이터 전체 개수·크기는 not found. README는 S0/S1/S2와 CPLEX 비교, NC/MD/HS/TS 비교 코드 및 상세 결과를 제공한다고 설명한다. https://github.com/INFORMSJoC/2025.1141/blob/main/README.md ; https://github.com/INFORMSJoC/2025.1141/blob/main/LICENSE.txt .

재현 경로: git clone https://github.com/INFORMSJoC/2025.1141.git → Instances/README.txt 읽기 → 지정 인스턴스 데이터를 알고리즘 소스의 input data starts/ends 구간에 삽입 → 빌드/실행 → Results 비교. CPLEX 실행에는 별도 솔버 설치·라이선스가 필요할 수 있다. 실제 build 환경과 실행 검증은 not found. **확인한 문서 결함:** README의 폴더명이 소문자 instances/sourcecode로 적힌 부분과 실제 대문자 Instances/Sourcecode가 불일치하며, 복제 절차가 data 폴더를 언급하지만 루트 목록에는 해당 이름이 없다. 대소문자를 구분하는 환경의 자동화에서 주의한다. 이는 문서 불일치이지 코드의 수치 오답을 발견했다는 주장은 아니다. 출처: 위 README와 API 목록.

선행 저자 보고서(2022, 2025년 개정)는 실세계 기반 모의 실험에서 50^18의 암시적 시나리오 규모와 7.5–47.2%의 가능한 절감을 보고한다. 이는 시나리오 트리를 전부 열거했다거나 TAKT 배차의 비용을 절감했다는 뜻이 아니다. 해당 수치는 선행 보고서 조건으로 제한한다. https://www.gerad.ca/en/papers/G-2022-19 .

직접 재사용 대상은 공급·수요 불확실성을 가진 다단계 비용평가와 기준정책 비교, 실험 파일 구조다. Freight procurement는 조달 시장/외부 운송 자원 등 원 문제의 행동집합을 이용할 수 있다. TAKT의 한정된 물리 차량과 동일하지 않으므로 외부 용량 조달을 허용하지 않는 상태에서는 원 논문 절감률을 기대하지 않는다. 출처: https://doi.org/10.1287/ijoc.2025.1141 .

## 6. 경진대회와 분포 이동: 평가 장치 자체를 재사용

### 6.1 EURO Meets NeurIPS 2022 VRP Competition

Kool, Bliek, Numeroso, Zhang, Catshoek, Tierney, Vidal, Gromicho (2022, PMLR 서지), Proceedings of Machine Learning Research 220, 35–49, https://proceedings.mlr.press/v220/kool23a.html . 공식 대회 https://ortec.github.io/euro-neurips-vrp-2022/ ; 실행 패키지 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

대회는 50팀 이상이 약 13주 참여한 공개 경진대회이며, 동적 단계에서 주문/요청을 순차 공개하고 에포크 시간 제한 아래 실행 가능한 경로를 제출한다. qualification/final 분리 및 제한된 CPU/GPU 실행 환경은 평가에 대한 참조가 된다. 정적/동적 트랙의 점수는 재고 비용 또는 작지 납기 비용이 아니다. 출처: 위 논문 및 공식 대회.

- 접근: quickstart repository 복제 후 설치 및 controller/run 스크립트 사용. 코드 MIT, 제공 데이터는 CC BY-NC 4.0으로 안내된다. 상업적 사용의 경우 데이터의 추가 허가가 필요할 수 있다. https://creativecommons.org/licenses/by-nc/4.0/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .
- 원본 인스턴스 총 파일 수·총 byte 및 비공개 최종셋 전체 원시 데이터 확보 가능 여부: not found. 공식 웹페이지 접속은 일부 캐시 실패하여 논문과 공개 코드에 한정했다.
- README 예시 실행은 5초 epoch time limit을 지정할 수 있다. 이 수치가 모든 대회 공식 조건 혹은 TAKT에서 가능한 계산예산인 것은 아니다.
- 실제 참가 코드 예: OptiML 계열 https://github.com/N-Wouda/Euro-NeurIPS-2022 . 미래 요청을 모의 생성하여 현재 반드시 처리해야 할 요청과 함께 계획하는 접근을 검토할 수 있다. 이 추가 저장소 자체의 개별 라이선스·전체 크기·독립 재현 오류는 이번 확인에서 not found.
- 알려진 결함: 독립 확인한 실제 평가 오답 not found. 분리 라이선스, 특정 실행 환경 및 비공개 평가 데이터는 재현 한계이다. 경진대회의 엄격한 제약이 TAKT의 BOM/정지 장부를 검증하지는 않는다.

TAKT로 가져올 것은 경로 비용 수치가 아니라 **온라인 controller 계약**이다. 정책은 현재 공개 상태의 입력만 받고 제한 시간 내 행동을 반환한다. 시간 초과·invalid action·fallback을 로그로 남긴다. 미래 시나리오를 사용하는 계획기와 실제 공개 요청을 보내는 controller를 다른 프로세스/논리 모듈로 분리한다.

### 6.2 SVRPBench — 분포 이동과 대형 확률 경로

Heakl, Shaaban, Lahlou, Takac, Iklassov (2025), NeurIPS Datasets and Benchmarks Track, https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html . 코드/벤치마크 진입점 https://github.com/yehias21/svrpbench ; 데이터 후보 페이지 https://huggingface.co/datasets/MBZUAI/svrp-bench .

논문은 로그정규 지연, 사고/지연, 시간창, 복수 거점 및 차량 등 확률적 경로 변형과 500 이상에서 최대 1,000 고객 규모를 논의하며 학습 정책의 분포 이동 시 20% 초과 성능 저하를 보고한다. 이 수치는 원문 평가 지표 및 분포 조건에 한정되고, TAKT 비용 악화율로 변환하지 않는다. 출처: 위 NeurIPS 논문. 전체 데이터 파일 수·byte, 명시적 코드/데이터 라이선스의 정확한 범위, 모든 인스턴스의 공개 접근 확인 및 독립 재현 오류는 not found. 허가 확인 전에는 구현 또는 데이터 재배포를 하지 않는다.

목적: 일반 학습·휴리스틱을 정상 분포와 다른 수요/이동 조건에 노출시키는 비교 장치로 쓴다. 자동차 공장별 수요, BOM 생산 연계, 개별 운전자 휴식 및 비용 계수를 이 자료에서 얻었다고 주장하지 않는다.

## 7. (b–c) 규모 확장 알고리즘을 재사용할 때의 공통 측정

새로운 정답이 아니라 **재현 가능한 제한 문제**로 방법을 평가한다. 기존 일반 보고서의 롤링 호라이즌/투어 마스터/ALNS 권고를 바꾸지 않고, 어떤 외부 자산으로 어느 부분을 입증할지 구체화한다.

| 방법 | 공개 증거 및 수치 | 전이 조건 및 검산 |
|---|---|---|
| 평균 OU/시나리오/학습 기반 DSIRP | 10고객·단일 차량, 상대 성능 23–56%대의 논문 보고값. https://arxiv.org/abs/2402.04463 | 동일 공개 시점과 원 목적함수; 이후 평균/시나리오를 같은 후보집합·시간예산으로 TAKT 비교 |
| ILS + 제한 열 집합의 정수 마스터 | 최대 200노드 규모의 다차량 결정적 데이터 제공. https://doi.org/10.1016/j.cor.2024.106717 ; https://github.com/paoloparonuzzi/MIRP | 원본 차량 용량/재고 규칙과 best known 비용 검산; BOM 결합 투어를 별도 추가 |
| Branch-price-and-cut | PRPTW 768 중 374 최적 입증, 초 단위가 아니라 수천 초 조건. https://doi.org/10.1007/s00291-026-00850-5 | 작은 정답지와 하한 역할; 온라인 30초 물리 틱에서 같은 계산비용을 허용하지 않음 |
| 순환 확률적 다차량 계획 | 급송 포함의 안전재고·방문 주기 trade-off. https://doi.org/10.1016/j.ijpe.2021.108059 | 동일 차량 수/외부 운송 허용 여부, 수요 공개 조건 고정 |
| Two-stage adaptive routing/PH | 100 시나리오를 사용한 특정 PRP 연구. https://doi.org/10.1016/j.cor.2024.106745 | 전체 미래 수요의 동시 공개를 실제 정책에 허용하지 않음; 작은 기준 문제에서만 exact 비교 |
| 동적 평가 controller | 공개 시점 및 제한시간 제어가 있는 경진대회. https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 제약 검사기·시간 측정·평가 분리 재사용. 경로 비용을 공장 비용으로 치환하지 않음 |

다음 지표는 비교하기 위한 제안 정의다. 원본 논문의 gap 분모가 다르면 별도 저장한다.

$$
g_{\rm validLB}=100\frac{UB-LB}{|LB|},\quad LB\ne0,\qquad
g_{\rm BKS}=100\frac{C-C_{\rm BKS}}{|C_{\rm BKS}|},\quad C_{\rm BKS}\ne0.
$$

UB는 실행가능 해 비용, LB는 원 목적함수에 대한 입증된 유효 하한, C는 새 실행가능 해 비용, BKS는 알려진 좋은 해 비용이다. BKS 대비 차이는 최적성 gap이 아니다. 기준 분모가 0이면 절대 비용차를 저장한다. 원본에 맞춘 차량/목적함수/단위를 가진 해에서만 계산한다. 평균 비용끼리 비교한 백분율과 인스턴스별 백분율의 평균을 분리한다.

경로 후보의 유한 차량 점유:

$$
\sum_{r}a_{rvt}z_r\le A_{vt},\quad
\sum_{r}d_{rit}z_r\le D_{it}.
$$

a는 차량 v가 투어 r에 의해 t에 점유되는지(0/1), z는 후보 선택(0/1), A는 가용 여부, d는 도크 점유 수, D는 허용 도크 수. 이 식은 물리 차량 및 공유 설비의 제한 마스터를 검산하기 위한 자체 제약이다. MIRP/PRPTW의 원본 차량 제약을 확장한 것이다. 관련 원전 https://doi.org/10.1016/j.cor.2024.106717 ; https://doi.org/10.1007/s00291-026-00850-5 . 자재 공급·도착 시각·작지 가치의 상호작용을 합산 점수만으로 정확히 모델링했다고 간주하지 않는다.

확률 계획에서 m개 동일한 계획용 시나리오 ξ로 후보 A의 기대 개선을 근사하는 경우

$$
\widehat B(A)=m^{-1}\sum_{\omega=1}^m
[C(\mathrm{baseline};\xi_\omega)-C(A;\xi_\omega)].
$$

이는 이 글의 공통 비교 정의다. Greif 등 동적 평가 및 Kermani 등 확률 PRP가 시나리오 비교의 외부 참고다. https://arxiv.org/abs/2402.04463 ; https://doi.org/10.1016/j.cor.2024.106745 . 계획용 ξ와 held-out 평가 난수를 분리하고 m=1(평균 입력)과 확률 실현값 하나의 정책을 구분한다. 실제 TAKT에서 필요한 m, 계산시간, 기대 절감률은 not found.

## 8. 공개·오픈소스·재현 가능성은 다른 판정이다

아래는 실제로 공개 접근/라이선스가 명시적으로 확인된 범위다. 일반적 공개 웹 접근 자체는 소스코드나 데이터의 포괄적 이용 허가가 아니다. MIT 조건은 저작권/라이선스 문구 유지 등을 포함하고, CC BY 4.0은 출처 표시 등 조건하에 사용·수정·재배포(상업 사용 포함)를 허용한다. NC는 비상업 조건을 포함한다. 출처: 실제 MIT 파일 https://github.com/tonigreif/InferOpt_DSIRP/blob/main/LICENSE ; https://github.com/INFORMSJoC/2025.1141/blob/main/LICENSE.txt ; https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/3.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ . 실제 프로젝트 사용의 법률 판단은 별도다.

| 분류 | 자료 | 이용 권고 |
|---|---|---|
| 데이터 명시적 CC BY 4.0 | 자동차 산업 BOM; Simonis/Nickel; Bath 창고 인스턴스 | 라이선스·출처·변환 기록과 함께 우선 사용 검토. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; https://researchdata.bath.ac.uk/976/ |
| 코드 명시적 MIT | InferOpt_DSIRP, Stockpyl, Wu 등 IJOC 패키지 | 고정 버전에서 별도 실행, 출처 및 라이선스 문구 유지; 포함 데이터/외부 solver는 권리 확인. https://github.com/tonigreif/InferOpt_DSIRP ; https://github.com/LarrySnyder/stockpyl ; https://github.com/INFORMSJoC/2025.1141 |
| NC 데이터 | Raa 및 EURO 대회 제공 데이터 | 목적의 비상업성/별도 허가 확인 전 상업적 통합 보류. https://data.mendeley.com/datasets/f76s5s2pxs/1 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart |
| 공개 파일이나 명시적 데이터 라이선스 not found | MIRP, TDIRP, 부패성 PRP, PRPTW | 법적 권한 확인 전 재배포/통합 금지; 원문 연구·공개 메타데이터 기반의 별도 구현 검토. https://github.com/paoloparonuzzi/MIRP ; https://github.com/faycalt/TDIRP ; https://github.com/bashirimahdi/Stochastic-PRP-for-perishable-products ; https://doi.org/10.1007/s00291-026-00850-5 |
| 데이터 또는 전체 패키지 확인 불완전 | Kermani 신규 M, SVRPBench 라이선스 세부, PRPTW 직접 파일 | 추정 없이 not found 처리. https://doi.org/10.1016/j.cor.2024.106745 ; https://github.com/yehias21/svrpbench ; https://wiwi.rptu.de/fgs/logistik/prptw-bpc |

개별 파일의 영구 식별자(DOI/commit SHA)와 SHA256, 원 다운로드 URL, 최초 제공자, 버전, 파일 크기, LICENSE 원문 URL, 다운로드 시점, 사용 용도·변경 이력, 입력/출력 스키마를 manifest에 저장한다. 현재 이 조사에서 ZIP 바이너리를 직접 읽고 SHA256을 계산하지 않았으므로 해시 값은 not found. GitHub API의 압축 크기와 Mendeley의 표시 크기를 혼합해 정밀 byte 총량을 계산하지 않는다.

## 9. (e) TAKT에서 수행할 재현 가능 반증 시험

### 9.1 원본, 변환본, 자체 시험의 세 계층

아래 실험들은 **실행 계획**이다. 현재 실행 결과는 not found. 기존 일반 보고서가 제안한 실험 및 프로젝트 판정 계약을 유지하며, 여기서는 공개 자산이 추가하는 검증 단계를 명시한다.

| ID | 입력 및 기준 | 통과의 의미 | 실패의 의미 |
|---|---|---|---|
| P0 | DIMACS 또는 MIRP, 원 해·검사기; 신규 자료는 MIRP부터 | 입력 파서, 재고·적재·거리/비용 재계산이 원본 규칙 일치 | 물리/비용 모형 또는 어댑터 오류 |
| P1 | 공개 자동차 BOM의 결정적 부분그래프, 독립 수량 보존 참조 + Stockpyl 해당 구조 | 다단계 품목 변환·동시 가용량을 일관 계산 | 상류 생산 완료 이전 사용, 중복 예약, BOM 산술 오류 |
| P2 | Greif 원본 JSON, 평균 OU와 sampling 등 같은 환경 | 비선견성, 반복 시드와 시나리오, 공개 원 목적에서 재현 | 미래 정보 유출, 데이터 split 혼동, 원문 설정 불일치 |
| P3 | MIRP 및 PRPTW 소형, 원 기준해/하한; 제한 마스터와 exact 참조 | 차량 제약 및 시간창·최적성 검산 | 해 비용 불일치, 불가능한 경로 또는 bound 오해 |
| P4 | P1의 BOM에 자체 합성 물리 차량과 공급 변동을 추가한 별도 파생판 | BOM 결합·차량 간 경쟁의 상호작용 테스트 | 파생판만 개선된다면 원본 검증 부족 |
| P5 | 기존 TAKT 기준판 및 held-out 판 | 실제 적용 후보의 경제·OTIF·법규 증거 | 원본 benchmark 통과만으로 채택 불가 |

P0 원전: https://github.com/paoloparonuzzi/MIRP ; 기존 DIMACS https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing . P1: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html . P2: https://github.com/tonigreif/InferOpt_DSIRP . P3: https://doi.org/10.1007/s00291-026-00850-5 . P4–P5는 자체 검증 제안이다.

P0에서 기존 DIMACS의 infeasible 표시 2개도 별도의 입력 처리 회귀시험에 넣을 수 있다. 해당 주최자 원문을 기준으로 하고 MIRP의 2개 제외 케이스와 같은 ID라고 사전 단정하지 않는다. 출처: 위 DIMACS 및 MIRP 논문. 기존 HEC 조립 경로 원본 및 Renault 대형 LNS의 역할은 일반 보고서에 정의한 바대로 유지한다. https://chairelogistique.hec.ca/data/arp/ ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://zenodo.org/records/8177237 .

### 9.2 외부 데이터에서 hold-out 만드는 규칙

(1) **수요형태 hold-out:** InferOpt_DSIRP의 JSON 40개 중 contextual 10개는 구조 변화 평가용으로 분리한다. 나머지 세 유형 각각 파일 ID 정렬 후 처음 6개 개발, 다음 2개 파라미터 선택, 마지막 2개 동일분포 held-out. contextual 10개는 전체 분포 이동 hold-out. 즉 개발 18, 선택 6, 동일분포 시험 6, 분포 이동 시험 10개. 이것은 이 조사자가 제안한 새 분할이고 논문 원본 분할이 아니다. 논문 재현은 논문 분할에서 따로 수행한다. 각 파일 내 history/validation/evaluation도 분리하고, issue #1의 명칭 혼동이 있으므로 배열이 실제 어느 단계에 공개되는지를 코드로 검증한다. 출처: https://github.com/tonigreif/InferOpt_DSIRP ; https://api.github.com/repos/tonigreif/InferOpt_DSIRP/contents/instances?ref=main ; https://github.com/tonigreif/InferOpt_DSIRP/issues/1 .

(2) **산업 BOM hold-out:** 다품목 소형 합성 케이스와 Stockpyl에서 파서를 먼저 맞춘 후 자동차 공개본 전체의 일부 기간/제품을 사전에 분리하고, 원본 14일 수요에 대한 미사용 구조 검증을 수행한다. 전체 산업 네트워크로 사전 조정했다면 해당 자료를 완전히 새로운 산업 hold-out이라고 부르지 않는다. 실제 행 ID와 기간 분할은 원본 다운로드 및 메타데이터 확인 후 manifest에 고정한다. 사전에 없는 미래 수요를 의도적으로 공개하지 않는다. 실제 날짜/공개 순서 원자료 not found이면 원본은 결정적 검산에만 사용하고 확률 공개 시점은 파생판에서 생성한다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 .

(3) **TAKT hold-out:** 기존 일반 보고서에서 Mikawa를 구조가 다른 주 held-out으로 제안했으므로 이를 유지하되, 이미 여러 번 튜닝에 사용했다면 새로운 네트워크 변형·외생 테이프를 봉인한다. 다른 Asan/Spartanburg/Mlada Boleslav는 외부 판 평가로 분리한다. 실제 미사용 판 ID/시드 목록은 not found. 공개 데이터 시험과 내부 판 선택은 서로 독립한다.

### 9.3 기준 정책과 후보 정책

| 팔 | 동작 | 비교 목적 |
|---|---|---|
| N0 | 외부 DSIRP 원 코드의 mean 정책 | 원본 실행 재현 |
| N1 | 외부 원 코드의 sampling 또는 논문 정책 | 동일 외부 목적에서 불확실성 처리 비교 |
| T0 | TAKT의 현재 활성 tour bundle 및 replenishment ranking을 동결 | 실제 기준 |
| T1 | 같은 정보·차량·경로 후보·생산 규칙에서 공개 자산으로 검산된 BOM 부족/도착 가능량 고려, 평균예측 | 보완재 및 데이터 변환 검증 |
| T2 | T1의 후보·하드 제약을 유지, 계획용 시나리오 샘플 평가 | 불확실성 자체의 가치 |
| T3 | T2와 동일 총 계산시간에서 경로 마스터/ILS 후보 개선 | 제한 차량 경쟁의 전역 선택 가치 |
| O | 작은 결정적 케이스의 완전탐색 또는 정확 MILP, 별도로 미래정보 lower bound | 구현 정답지, 실제 실행 정책과 혼동 금지 |

N0/N1 참조: https://github.com/tonigreif/InferOpt_DSIRP ; https://arxiv.org/abs/2402.04463 . T1은 자동차 BOM 및 Stockpyl의 부분 검산, T3은 MIRP/PRPTW의 독립 경로 참조를 활용한다. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://github.com/LarrySnyder/stockpyl ; https://github.com/paoloparonuzzi/MIRP ; https://doi.org/10.1007/s00291-026-00850-5 . T0–T3는 기존 시스템 제약에 맞춘 자체 팔이다. N0/N1을 TAKT 전체 기준으로 사용하는 것은 금지한다.

소형 파생 시험의 결정 시각 정보는 다음처럼 봉인한다. 원본에서 동일 제품의 서로 다른 부품 두 개를 추출하고 실제 수량비를 보존한다. 두 차량이 같은 제한된 상류 재고를 요구하도록 합성 예약 충돌을 추가한다. 경우 A는 두 차량이 동일 수량을 예약하는 오류 계획, 경우 B는 한 차량만 예약하여 다른 필수 부품 도착을 기다리는 계획, 경우 C는 다른 부품을 병렬 운송하는 가능한 계획이다. 가능한 모든 행동 조합을 나열하고 사건별 재고·차량 점유·생산 시작·완료를 비교한다. 어떤 A/B/C가 경제적으로 최적인지는 원본 숫자 및 합성 값에 따라 달라지므로 추정하지 않는다. 원본의 실제 부품 ID와 용량, 완전탐색 결과 not found.

### 9.4 장부 경계와 지표: 공개 해를 오채점하지 않는 검사

원본 benchmark 목적함수는 원본 방식으로 유지한다. TAKT 파생판에서만 사용자 정의 원 장부 C_raw와 미완료 지각 발생분을 병기한다. H를 평가 종료 시각, C_o를 작지 종료 시각(미완료 +∞), d_o를 납기, Q_o를 작지 수량, ρ_o를 단위/틱 지각률이라 하자. 종료 시각 H의 포함 규칙은 엔진 규칙에 맞춰 단일하게 동결한다.

$$
L_{\rm raw}=\sum_{o:C_o\le H}\rho_o Q_o(C_o-d_o)^+,
\qquad
L_{\rm accr}=\sum_{o:\mathrm{released\ by}\ H}
\rho_o Q_o(\min(C_o,H)-d_o)^+.
$$

$$
C_{\rm accr}=C_{\rm raw}+L_{\rm accr}-L_{\rm raw}.
$$

정지 비용 Σ_{i,t}s_i Z_{it}, 트럭·재고·기타비는 바꾸지 않는다. Z=1은 실제 자재 부족으로 해당 틱 정지 청구 조건을 충족함, s_i는 비용/틱. 이 보정은 사용자 장부로부터 유도한 검사용 발생분이다. 종료 후 실제 미래의 총 지각 비용까지 예측한 값이 아니며, 일부 수량이 부분 완료되어도 원 규칙이 전체 작지 수량을 적용하면 동일하게 적용한다. 취소/분할/재작업과 초기 열린 작지의 취급은 엔진 계약에 명시한다.

$$
OTIF_H=\frac{\#\{o:d_o\in[0,H],\ C_o\le d_o\}}{\#\{o:d_o\in[0,H]\}}.
$$

분모 0이면 NA, 원 엔진의 끝점 및 대상 코호트 정의에 맞춘다. 추가 기록은 기한 경과 열린 작지 수·남은 수량, 총 정지 틱, 법규·예약 위반, truck busy/wait/idle, 실행시간 및 fallback이다. 공개 IRP의 fill rate/stockout은 이 OTIF와 다른 지표다. 이 정의는 사용자 사양에서 도출했으며 동일 장부를 가진 외부 원문은 not found.

### 9.5 실험 예산 및 통계

정책 평가 시드는 외생 입력을 고정한 paired runs. 시드 문자열만 맞추는 것보다 외생 작지 ID/공급 충격/이동 사건 ID에 연결된 독립 스트림 또는 고정 테이프를 사용하는 것을 권고한다. 계획 시나리오와 평가 시드, 정책 탐색 난수도 분리한다. 기존 보고서가 선택한 사전등록 절차를 유지한다. 짝 통계 근거 NIST https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; 공통 난수 참고 Sloan, Unwin (1990), EJOR 48(2), 252–259, https://doi.org/10.1016/0377-2217(90)90378-O .

짝 s의 비교 지표를

$$
D_s=C^{T2}_{{\rm accr},s}-C^{T0}_{{\rm accr},s},\quad
R_s=100D_s/C^{T0}_{{\rm accr},s},\quad
O_s=100(OTIF^{T2}_s-OTIF^{T0}_s)
$$

로 정의한다. 기준 비용>0인 경우만 R_s를 계산한다. O_s의 단위는 percentage point. n은 독립 시드 쌍 수, 각각 X∈{D,R,O}에 대해

$$
CI_{95\%}=\bar X\pm t_{0.975,n-1}\,s_X/\sqrt n.
$$

동일 시드 내 수천 틱은 독립 반복 수로 간주하지 않는다. 30쌍을 초기 계획 후보로 사용할 수 있지만 검정력을 보장하지 않으므로 기존 판정 계약 또는 파일럿 차이 분산에 따른 사전 결정이 우선한다. held-out에 들어가기 전에 실험 수와 CI 규칙, 비교 순서, timeout, 허용 손실·OTIF 마진을 고정한다. 원 장부와 발생 보정 장부를 모두 표시한다. 계산시간은 결정 단위 p50/p95/p99, 총 실행시간, 시간초과율을 기록하고, 경진대회와 같은 controller 제한 방식으로 동등하게 통제한다. 출처: 위 NIST 및 https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 실측 적정 시간 제한과 표본수 not found.

### 9.6 반증 조건과 채택 게이트

1. **파서/보존 반증:** 공개 원본 해를 해당 데이터 형식과 같은 사건 순서로 평가했을 때 원 목적함수 또는 hard feasibility와 불일치. 숫자 단위/반올림/원본 해 상태를 먼저 조사하고, 일치 전에는 알고리즘 개선 평가를 중지한다.
2. **정보 반증:** t까지 입력이 동일한 쌍에 대해 t 이후를 바꿨더니 결정이 바뀜. 계획 RNG와 실제 평가 입력이 격리되어 있지 않으면 확률 정책 비교 실패.
3. **보완재 반증:** 누락 부품이 있는데 생산 시작, 공급 완료 전 입고, 공유 자재 또는 차량 중복 예약이 발생. 한 건이라도 새로 발생하면 정책 채택 금지.
4. **경제 반증:** 기존 판정 계약을 최우선. 예시로 계약 미정이라면 보정 비용 상대 비열등 한계 +1%, OTIF 비열등 −0.5pp를 사전 제안할 수 있다(문헌 수치가 아님). held-out에서 비용 CI 하한>+1% 또는 OTIF CI 상한<−0.5pp이면 명확히 비열등 가설에 반하는 증거다. 비용 CI 상한≤+1%, OTIF CI 하한≥−0.5pp를 모두 충족하고 적어도 하나의 우월성 및 하드 조건을 만족해야 해당 예시 계약으로 채택 가능하다. CI가 경계를 가로지르면 미입증이지 반증과 동일하지 않다.
5. **종료 경계 반증:** 원 장부에서만 우세하고 보정 비용·열린 지각 작지·공통 후속 평가에서 열세이면 종료 시 비용 이월에 의한 착시를 의심한다. 원 장부를 삭제하는 것이 아니라 병기한다.
6. **확률/전역선택 반증:** T2–T1 및 T3–T2에서 각각 추가 개선이 실제 평가셋에서 입증되지 않으면 해당 추가 모듈의 가치를 주장하지 않는다. 공개 데이터에서 보인 우위가 held-out TAKT에서 명확한 손해로 바뀌면 전이가 반증된 것이다.
7. **계산 반증:** 고정된 예산에서 시간초과·fallback으로 서비스 수준이 계약을 위반하거나, 실제 물리 엔진이 거부하는 행동을 계속 선택하면 방법을 온라인 정책으로 채택하지 않는다.

위 수치 계약과 분할은 조사자의 제안이며 현재 사내에서 확정된 것으로 주장하지 않는다. 근거는 공개 benchmark의 정보/제약/원 목적함수, 경진대회의 controller, 사용자 장부와 기존 실험 계약이다. https://github.com/tonigreif/InferOpt_DSIRP ; https://github.com/paoloparonuzzi/MIRP ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm .

## 10. 근거 수준 및 남은 일

- **확립/직접 확인:** 자동차 산업 네트워크 공개 데이터의 DOI·라이선스·메타데이터, DSIRP 코드의 MIT 라이선스와 JSON 목록, MIRP·부패성 PRP·TDIRP 파일 목록/크기, Wu 등 MIT 패키지의 구조, Bath/Simonis 데이터 저장소 정보. 각각 위에 적은 출처에서 확인했다.
- **논문 보고 결과:** 알고리즘의 규모·수치·시간·상대 성능은 독립 재현한 값이 아니다. 특히 DSIRP 상대 성능값, PRPTW 최적해 개수, Wu 선행 보고서의 잠재 절감 등은 서로 다른 조건이다. 직접 TAKT 개선률 not found.
- **실제 발견한 제한/결함:** DSIRP issue #1 명칭 혼동, issue #5 API 설계 요청, Wu README와 경로 대소문자/폴더 이름 불일치, MIRP 논문에서 infeasible 2개 제외. 모두 수치 결과 자체의 오류라고 단정하지 않는다. 원본 전체 데이터의 독립 버그 목록은 not found.
- **확인 불완전:** PRPTW 데이터 페이지 접속 실패, 부패성 PRP 기관 PDF 스크린샷 실패, 일부 출판사 원문 접근 제한. NC/미확인 라이선스가 있는 데이터는 허가 확인 전 통합하지 않는다.
- **미검증:** 공개 자동차 XLSB를 직접 파싱해서 BOM 순환·제품 수량을 재검산하지 않았고 모든 ZIP을 실행하지 않았다. 원본·변환 해시, 실제 실행시간, 작은 정답지의 숫자 및 held-out 결과는 not found. 특정 자동차 공장의 실제 작지·재고·트럭·정지/지각 비용을 30초 단위로 결합한 공개 자료도 not found.
- **판정:** 공통 데이터와 독립 참조를 조합하는 방법이 전체 TAKT 문제를 검증할 가능성은 있지만, 그것 자체는 가설이다. 원 문제의 데이터에서 통과한 부분, 합성 확장의 물리 테스트, 실제 TAKT의 경제적 증거를 하나의 성공 수치로 합산하지 않는다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 지원 원전

| 변경 권고 | 지원 원전 |
|---|---|
| 새 자동차 BOM 검증 자료를 최우선 확보: 12노드·제품 구조·14일 수요, CC BY 4.0 | Moetz, Quetschlich, Otto (2020): https://doi.org/10.17632/pr3sdy5vp3.1 ; https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; 관련 연구 https://doi.org/10.1016/j.ejor.2020.08.005 |
| 평균/샘플/학습 정책의 공개 정보 경계를 별도 검증, contextual 유형을 held-out으로 분리 | Greif 등 (2024): https://arxiv.org/abs/2402.04463 ; https://github.com/tonigreif/InferOpt_DSIRP ; https://github.com/tonigreif/InferOpt_DSIRP/issues/1 |
| 유한 차량·방문·적재를 공개 해와 exact 기준으로 먼저 검산하고 시간창과 납기를 분리 | https://github.com/paoloparonuzzi/MIRP ; https://doi.org/10.1016/j.cor.2024.106717 ; https://doi.org/10.1007/s00291-026-00850-5 |
| BOM·재고·생산 독립 비교는 Stockpyl 및 다단계 공개 자료 활용, 규모 시험은 별도 | https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://data.mendeley.com/datasets/mm7yr6t7pp/1 ; https://researchdata.bath.ac.uk/976/ |
| 확률적 다차량/생산 자료의 긴급운송·단일품목 가정을 명시하고 외부 운송을 몰래 추가하지 않음 | https://doi.org/10.1016/j.ijpe.2021.108059 ; https://doi.org/10.1016/j.cor.2022.105725 ; https://doi.org/10.1016/j.cor.2024.106745 |
| 실험 패키지는 원본과 파생본 분리, MIT/CC BY 우선, NC와 미확인 라이선스는 별도 승인 | https://github.com/INFORMSJoC/2025.1141 ; https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/3.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ |
| 온라인 평가 controller, 고정 시간예산 및 분포 이동 시험을 도입 | https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html |
| 최종 성능은 TAKT 미사용 판에서 짝 비교, 열린 작지 지각 발생분 병기 및 하드 제약 반증 | 사용자 장부의 산술적 귀결; NIST https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; 정보 경계 https://arxiv.org/abs/2402.04463 |
