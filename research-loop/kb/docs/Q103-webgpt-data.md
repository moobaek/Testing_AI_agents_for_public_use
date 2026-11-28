---
id: Q103-webgpt-data
question_id: Q103
domain: logistics
source: webgpt-data
title: 이중 공급처의 리드타임과 주문 분할
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 속도가 다른 공급처 정책 없음
---
# Q103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 단일 품목 regular–expedited 공급 배분: 재사용 가능한 검증자료, 실행 코드와 반증 실험

조사일: 2026-11-29. 대상은 자동차 inbound 물류 DES의 한 품목·한 수요처에 대한 일반조달/긴급조달 배분이다. 기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q103/webgpt.md (master, blob 8d51eed222cd4f44077d21e0e8945fe8a63a01ce) 를 먼저 읽었다. 기존 문헌의 DIP/TBS 이론·수치, Olist/BPI, 장부 보정 설명을 그대로 반복하지 않고, 새 실행 가능한 자료와 검증의 층위를 중심으로 보완한다. Deep Research 미사용. 본문에서 '확인'은 공개 논문/저장소/데이터 설명을 열어 검토했다는 뜻이다. 외부 대용량 데이터 전체 다운로드·해시 확인 및 외부 패키지 실행까지 했다는 뜻은 아니다. 별도 축약 실험만 이 채팅에서 직접 실행했다.

## 1. 결론: 공개 증거로 할 수 있는 일과 할 수 없는 일

가장 중요한 발견은 아래 세 가지다.

1. **정책 구현을 외부 코드와 대조할 수 있다.** Böttcher, Asikis, Fragkos의 2023년 INFORMS Journal on Computing 재현 저장소에 single-index, dual-index, capped dual-index(CDI), tailored base-surge(TBS), 동적계획(DP), 신경망 제어기, 비용 결과, Intel 수요 자료가 함께 공개되어 있다. MIT 코드이므로 기준 모형 작성의 첫 후보이다. 논문 https://doi.org/10.1287/ijoc.2022.0136 ; 저장소 https://github.com/INFORMSJoC/2022.0136 ; 코드 DOI https://doi.org/10.1287/ijoc.2022.0136.cd .
2. **자동차 네트워크의 실제 산업 계획 입력을 재사용할 수 있다.** Quetschlich, Moetz, Otto(2021, European Journal of Operational Research)의 공개 XLSB는 14일 수요, 28,049개 제품 구조, 12개 노드, 11개 연결, BOM, 생산/운송 용량과 재고를 제공한다. 이 자료는 TAKT의 조립 결합과 공유 자원 제약 검증에 적합하지만 실측 주문별 정시율 보정 데이터는 아니다. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://data.mendeley.com/datasets/pr3sdy5vp3/1 .
3. **실제 동일 자동차 부품의 일반/긴급 조달 선택, 당시 약속, 실수령, 비용, 가용 용량을 모두 공개한 자료는 not found.** 보건 조달 SCMS의 CSV에는 이에 가까운 일자·공급업체·운송모드가 있지만 원 제공기관이 품목/국가별 리드타임 및 비용 추론의 부적합성을 명시한다. 구매 이벤트 로그 BPI에는 수령 기록은 있지만 상품 SKU와 원래 공급업체 약속일, 물리 수량을 완전히 복원할 수 없다. https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 .

따라서 공개 데이터에 맞춘 정답 배분율을 가져오는 것이 아니라 **코드 정합성 → 관측 입력 정합성 → 자동차 구조 정합성 → 보류 판에서 정책 효과** 순으로 증거를 연결하는 것을 권한다. 아래 등급은 문헌의 공식 평가가 아니라 이번 보고서의 용도 분류다.

| 등급 | 검증 대상 | 합격해도 증명하지 못하는 것 |
|---|---|---|
| V1 | 정해진 입력에 대한 정책 수식, 사건 순서, DP 비용 | 실차 물류의 파라미터 |
| V2 | 관측 주문·수요·입고 자료의 스키마와 분포 | 선택하지 않은 공급원의 반사실 성과 |
| V3 | BOM, 복수 노드, 용량·운송 제약 | 실제 공장별 확률적 입고 이력 |
| V4 | 미사용 시드·미사용 판의 서비스 제약 비용비교 | 해당 판 외 산업 전반의 최적성 |
| V5 | 현장 실측 자료와 전향적 또는 적절한 대조군 평가 | 아직 관측하지 않은 환경으로의 무조건적 전이 |

V1~V4 자료는 확보 가능성이 있으나 V5를 완전 충족할 공개 자료는 이번 검색에서 not found. 수치 결과는 논문 보고값, 데이터 카탈로그 값, 이번 합성 실험 결과를 구분한다.

## 2. 우선 다운로드할 자료 목록 및 사용권

| ID / 자료 | 확보 경로 | 라이선스·접근 | 규모 | 검증 가능 / 불가능 |
|---|---|---|---|---|
| R1 IJOC dual-sourcing 재현 코드 | https://github.com/INFORMSJoC/2022.0136 ; https://doi.org/10.1287/ijoc.2022.0136.cd | MIT 소프트웨어; 공개 git clone | 논문 Table 1의 36개 조건, Table 2 고정비 조건; 전체 저장소 byte 수 not found | DIP/CDI/TBS/DP/NNC 계산; 실차 운송/도크·용량 실측 불가 |
| R2 idinn | https://gitlab.com/ComputationalScience/idinn ; https://pypi.org/project/idinn/ ; https://doi.org/10.21105/joss.08508 | MIT 소프트웨어, JOSS 논문 CC BY 4.0; Python 3.10 이상 | 0.2.0.post1 wheel 26.8 kB (의존성 제외) | 정책 학습과 독립 시뮬레이터 프로토타입; TAKT 장부/실제 차량 모델 불가 |
| D1 Intel 수요/예측 | https://doi.org/10.1287/msom.2020.0933 ; R1의 data/MSOM_data/ | 논문 부록 및 공개 코드 내 자료; 원 데이터 독립 재배포 라이선스 not found (MIT 코드와 별개 확인) | 187주, 86 SKU, 5 DC, 26,114 레코드 | 수요변동·예측오차; 공급원별 PO/약속/입고·비용 불가 |
| D2 자동차 생산 네트워크 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.17632/pr3sdy5vp3.1 | CC BY 4.0, Download All | XLSB 1.01 MB, 14일, 12 nodes/11 arcs, 28,049 products | BOM·초기재고·생산/운송 용량; 실제 납기 신뢰도·긴급조달 원장 불가 |
| D3 USAID/PEPFAR SCMS | https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; https://data.usaid.gov/d/a3rc-nmf6 | 공개 메타데이터; license=CC BY-ND 4.0, rights 문구=CC BY라는 충돌, 원 서버 접근 실패; 재배포 보류 | 널리 복제된 CSV 10,324행/33열 (복제본 기준), 2006~2015 | 일자·운송모드·공급업체 데이터 품질 시험; 제조 납기·전체 물류비·긴급 용량 추정 불가 |
| D4 BPI 2019 | https://data.4tu.nl/articles/_/12715853/1 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 | CC BY 4.0, 원본 XES | 728,558,522 bytes, 251,734 PO line cases, 1,595,923 events | 발주/수령 이벤트 구조, 분할수령·회계중복 탐지; 원 약속일·SKU·수량/비용 불완전 |
| R3 Stockpyl | https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html | MIT, 공개 설치 | 저장소 byte 수 및 예제 전체 수 not found | 재고수지·BOM·이벤트 순서·disruption; 외부공급자 무한재고 가정 주의 |
| B1 InventoryBench | https://github.com/TianyiPeng/InventoryBench ; https://tianyipeng.github.io/InventoryBench/ | MIT 코드; H&M 원천 데이터의 독립 이용약관 not found | 1,320 instances (720 synthetic, 600 retail-based) | 유한수평·수요 변화·납기 무작위화·비선견 정책; 이중 공급 및 생산정지 직접 검증 불가 |
| B2 VN2 Inventory Planning Challenge | https://supchains.com/vn2-inventory-competition/ | 주최자 설명상 무료 사용 및 인용 요청; 명시적 OSI/CC 라이선스 not found | 599 상품-점포 조합, 157주 관측, 6회 주문 | 시간 순서 가림·공식 기준점수·lost-sales; 조달경로 배분 및 긴급용량 불가 |
| R4 stochastic order tracking 부록 | https://doi.org/10.1287/opre.2022.0401 | 출판사 재현 자료 제공 명시, 파일별 실제 접근·라이선스 not found | 실행 파일 개수/크기 not found | 지연·추적정보 정책의 비교 후보; 파일을 확보하기 전 오픈소스 채택 보류 |

표의 규모는 데이터 레코드/모형 조건/소프트웨어 파일을 구분한 것이다. R1과 R2는 동일 연구진 계열이며 서로 독립된 실증 증거 두 건으로 계산하지 않는다. D3의 복제본 규모는 https://github.com/net421/supply-chain-shipment-pricing-analytics 및 https://github.com/LIKHITCH19/supply-chain-delivery-analytics 의 설명을 참조한 것으로 원본 카탈로그의 검증된 행수는 not found. D1은 https://pubsonline.informs.org/doi/abs/10.1287/msom.2020.0933?journalCode=msom ; B1 세부 사양은 https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md ; B2는 주최자 공개 페이지의 설명을 확인했으나 상세 원문 재열기와 ZIP 직접 수령은 성공하지 못했다.

## 3. 정책을 재현하는 가장 직접적인 자료: IJOC 2022.0136

### 3.1 원 논문, 실행 경로 및 기대값

Lucas Böttcher, Thomas Asikis, Ioannis Fragkos (2023), Control of Dual-Sourcing Inventory Systems Using Recurrent Neural Networks, INFORMS Journal on Computing 35(6), 1308–1328. https://doi.org/10.1287/ijoc.2022.0136 . 출판사 부록 https://pubsonline.informs.org/doi/suppl/10.1287/ijoc.2022.0136 ; 연구기관에 공개된 논문 PDF https://pure.eur.nl/files/145493951/b_ttcher-et-al-2023-control-of-dual-sourcing-inventory-systems-using-recurrent-neural-networks.pdf ; 코드/결과 https://github.com/INFORMSJoC/2022.0136 .

공식 README에서 확인한 실행 진입점:

~~~sh
git clone https://github.com/INFORMSJoC/2022.0136.git
cd 2022.0136/code/sourcing_models
python recursion_numba_state_output.py recursion_input_files/ds1_lr=2_b=95_h=5_u04.in
~~~

Numba 등 해당 스냅샷의 의존성은 따로 구성해야 한다. 설치 버전 잠금 파일의 존재와 모든 실행 환경 조합은 not found. 실행하기 전 git rev-parse HEAD, python --version, pip freeze를 기록하고 파일 해시를 고정한다. 이 명령의 실제 실행은 이번 보고서에서 하지 않았다.

| 경로 (저장소 README 기준) | 확인할 것 |
|---|---|
| code/sourcing_models/ | SI, DI, CDI, TBS의 주문량 함수, DP 입력 파일 |
| code/sourcing_models/recursion_numba_state_output.py | 고정 주문비 포함 DP 기준해 |
| code/sourcing_models/trained_neural_nets/ | 사전학습 모델; 모델 파일 신뢰/호환성을 확인한 뒤 로드 |
| code/neural_control/experiments/ | PyTorch 제어기, 학습 및 평가 |
| code/notebooks/ | 비용 비교 재현 |
| data/cdi_nnc/ | CDI/NNC 비용 및 학습시간 결과 |
| data/MSOM_data/ ; code/MSOM_data/ | Intel 수요 입력과 적용 예제 |

공식 소스: https://github.com/INFORMSJoC/2022.0136/blob/main/README.md . 첫 단계에서는 신경망을 이식할 필요가 없다. DP/DI/CDI/TBS의 입력 및 사건 순서를 TypeScript 기준 시험으로 옮겨 값이 일치하는지 검증하는 것이 목적이다. 외부 저장소 코드를 그대로 포함하는 경우 MIT 저작권·라이선스 고지를 유지한다(원 라이선스 https://github.com/INFORMSJoC/2022.0136/blob/main/LICENSE ).

논문 Table 1은 평균 기간당 비용을 비교한다. 아래는 원표에서 발췌한 소수의 검산 지점이며 통화 실측값이 아니다. 수요 U{0,4}와 U{0,8}는 정수 이산 균등분포, l_r는 검토기간 단위의 일반조달 리드타임, c_e는 단위당 긴급조달비, b는 기간당 단위 미충족비. h=5, c_r=0, l_e=0인 설정에 대한 참고값이다. 원문 §6.2 및 표: https://doi.org/10.1287/ijoc.2022.0136 ; https://pure.eur.nl/files/145493951/b_ttcher-et-al-2023-control-of-dual-sourcing-inventory-systems-using-recurrent-neural-networks.pdf .

| l_r | c_e | b | 수요 (개/기간) | CDI 비용/기간 | NNC 비용/기간 | DP 비용/기간 |
|---:|---:|---:|---|---:|---:|---:|
| 2 | 5 | 95 | U{0,4} | 16.87 | 16.80 | 16.77 |
| 2 | 10 | 95 | U{0,8} | 37.42 | 37.24 | 37.24 |
| 3 | 10 | 495 | U{0,8} | 39.10 | 38.97 | 38.89 |

저자들은 36개 조건, 평가 500개 실현×1,000기간, 학습 100~200기간에서 NNC 평균비용이 CDI 이하라고 보고한다. **관측된 quantity fill rate 95%/99%를 고정했다는 뜻이 아니다.** b/(h+b)=0.95 또는 0.99라는 비용 기반 서비스 파라미터와 실제 즉시 수량충족률은 다른 지표이다. 시뮬레이션의 평균비용이 DP 값보다 근소하게 낮게 관측되는 것은 표본오차/정의차이 검토 대상이지 DP 최적성 반증으로 바로 해석할 수 없다. 출처는 같은 원문 §6.2이다.

고정 주문비가 있는 별도 표(Table 2)에서 l_r=2, c_e=5, b=95, U{0,4}, c_r=0, h=5, f_e=10, f_r=5일 때 보고된 NNC와 DP는 24.36 및 23.61 비용단위/기간이다. 평가수평 10,000기간. 일부 큰 DP 설정의 value iteration 최대 실행시간은 7일로 제한되었다. 그러므로 DP를 모든 조건의 정확한 정답으로 단정하지 않고 수렴 상태를 검수해야 한다. https://pure.eur.nl/files/145493951/b_ttcher-et-al-2023-control-of-dual-sourcing-inventory-systems-using-recurrent-neural-networks.pdf (Table 2). 원문 PDF의 텍스트는 조회했으나 페이지 스크린샷 호출은 실패했다. 재현실행 전에 원표/부록을 다시 확인할 것.

### 3.2 운영 정의를 코드의 입력·출력 계약으로 고정

문헌의 period를 TAKT의 30초 틱으로 곧바로 바꾸지 않는다. 프로젝트 기준판은 24,780틱, 약 8.6일이며 이 내부 수치는 사용자 제공 프로젝트 브리프에 근거한다. 주문정책은 발주 가능한 이벤트 또는 사전 설정한 검토주기마다 호출한다. 기간을 Δ (일/검토기간)로 정의하면 리드타임 L(일)을 기간으로 정규화한 값은 L/Δ이고, 틱이 필요한 경우 ceil(L×86400/30)로 변환하되 반올림과 사건 순서를 로그에 기록한다. 아래는 R1의 상태·비용 구조를 참고한 프로젝트 제안이며 문헌의 원 코드를 그대로 옮긴 식은 아니다.

$$
a_t=(q_t^r,q_t^e),\quad 0\le q_t^m\le K_t^m,\quad m\in\{r,e\}.
$$

$$
I_{t+1}=I_t+A_t^r+A_t^e-D_t,\qquad
A_t^m=\sum_{u<t}q_u^m\mathbf1\{u+L_u^m=t\}.
$$

I: 순재고(개, 음수는 backlog); D: 기간의 외생수요(개); A: 입고량(개/기간); K: 실제 가용 주문용량(개/기간); L: 실제 리드타임(검토기간). 부분 입고가 있으면 주문별 한 번 도착 대신 입고 분할 이벤트를 합산한다. 위 상태식은 수율 100%, 폐기 없음, 백오더 허용의 재고 보존식이다.

$$
g_t=c_rq_t^r+c_eq_t^e+f_r\mathbf1(q_t^r>0)+f_e\mathbf1(q_t^e>0)+h[I_{t+1}]^++b[-I_{t+1}]^+.
$$

c: 비용단위/개; f: 비용단위/발주; h,b: 비용단위/(개·기간). 축약 비교용이며 프로젝트의 생산정지비와 WO 지각비를 대체하거나 중복 부과하지 않는다. 논문의 코드·비용 파라미터 확인: https://github.com/INFORMSJoC/2022.0136 ; https://doi.org/10.1287/ijoc.2022.0136 .

비선견 정보 집합 F_t에는 결정 전에 관측된 재고, 미결 주문량/소스, 그 시각의 약속 및 ETA, 당시 예약·가용 용량, 공개된 demand schedule만 포함한다. 실제 미래 도착 시간, 이후 revised promise, 향후 demand path는 제외한다. 빠른 공급원의 실제 lead time이 느린 공급원보다 항상 작은지, 확률분포가 겹치는지는 데이터로 확인해야 한다.

관측 단위: (board, seed, destination, item, decision_id). 주문은 (PO, line, schedule, source, mode), 입고는 receipt_id로 별도 연결한다. 소스는 vendor_site, mode는 regular/expedited로 서로 다른 필드다. 동일 업체의 빠른 운송과 대체 업체 조달을 동일하다고 가정하지 않는다. 아래 세 가지 비율은 독립적으로 기록한다.

$$
\alpha_e^{ord}=\frac{\sum_t q_t^e}{\sum_t(q_t^r+q_t^e)},\quad
\alpha_e^{rec}=\frac{\sum_t A_t^e}{\sum_t(A_t^r+A_t^e)},\quad
u_e=\frac{\sum_t q_t^e}{\sum_t K_t^e}.
$$

단위는 무차원(분모 0이면 NA). 세 번째는 기간별 용량의 중복 없는 합계일 때만 유효하다. 주문/입고 비율의 차이는 미도착 파이프라인을 드러낸다. 입고 후 lot identity가 사라지는 현재 구조라면 공급원별 소비 귀속은 별도 회계 추정일 뿐이다.

### 3.3 CDI와 capacity-aware 변형

Jiankun Sun, Jan A. Van Mieghem (2019), Robust Dual Sourcing Inventory Management: Optimality of Capped Dual Index Policies and Smoothing, Manufacturing & Service Operations Management. 저자 소속기관 요약 https://www.kellogg.northwestern.edu/academics-research/research/detail/2019/robust-dual-sourcing-inventory-management-optimality-of-capped-dual/ ; 재현 구현 https://github.com/INFORMSJoC/2022.0136 .

원래 DIP/TBS는 기존 Q103에 정리되어 있다. 여기서 비교군을 추가할 이유는 CDI가 일반 주문에 cap을 걸어 주문의 급격한 변화를 억제하는 독립적인 기준 규칙이기 때문이다. 다음 식은 가변 약속·실제 공급용량을 가진 TAKT용 변형(최적성 정리는 상속되지 않음)이다.

$$
IP^e_t=I_t+\sum_{j\in P_t}Q_j^{out}\mathbf1(\widehat{a}_{j,t}\le t+\ell_e),\qquad
IP^r_t=I_t+\sum_{j\in P_t}Q_j^{out}.
$$

$$
q_t^e=\min(K_t^e,[S_e-IP_t^e]^+),\qquad
q_t^r=\min(K_t^r,M_t,[S_r-IP_t^r-q_t^e]^+).
$$

P_t: 당시 알려진 미도착 주문 집합; Qout: 미도착 잔량(개); ETA â: 당시 예측 도착시점; ell_e: 긴급 horizon(기간); S_e,S_r: 목표 재고 위치(개); M: CDI식 정책 cap(개/검토기간), DIP 비교에서는 M=∞. K는 물리 용량, M은 정책상의 평활화 cap이므로 혼동하면 안 된다. 고정 lead-time 원 모형에서의 이벤트 순서를 먼저 재현한 후, 이 변형은 새 후보로 별도 시험한다.

실제 lead-time 분산 및 upstream queue 상태를 다루는 공개 부록 후보: Jing-Sheng Song, Li Xiao, Hanqin Zhang (2025), Optimal Dual-Sourcing Inventory Policies with Order Tracking: Backlogging and Lost Sales Under Uncertain Lead Times, Operations Research 73(6), 2867–2885. https://pubsonline.informs.org/doi/10.1287/opre.2022.0401 . 출판사 본문은 코드/데이터/재현 파일 제공을 명시하고 tandem queue의 Erlang 처리시간을 사용하는 모형을 설명한다. 그러나 파일 목록, 용량·분포별 실제 파라미터, 파일 라이선스, 독립 실행 성공은 not found. 접근 가능하다는 선언만으로 R1과 같은 수준의 오픈소스라고 분류하지 않는다.

추가 검토 후보: Songchen Jiang, Zhaolin Li, Sheng Bi, Chung-Piaw Teo, Min Huang (2026), Dual Sourcing Made Easy: Distributionally Robust Optimization of Inventory Systems Under Independent Demand, Operations Research 온라인 게재. https://pubsonline.informs.org/doi/abs/10.1287/opre.2024.1481 . 논문 페이지의 재현자료 제공 선언 확인. 독립수요 가정의 비교 정책 후보로만 등록하며 부록 실제 접근/크기/라이선스/용량 검증값은 not found. 독립수요 전제는 공장 배치·공통 장애의 상관관계에 그대로 적용되지 않는다.

### 3.4 idinn: 가벼운 외부 비교기

Jiawei Li, Thomas Asikis, Ioannis Fragkos, Lucas Böttcher (2025), idinn: A Python Package for Inventory-Dynamics Control with Neural Networks, Journal of Open Source Software 10(112), 8508. https://joss.theoj.org/papers/10.21105/joss.08508 . 코드 https://gitlab.com/ComputationalScience/idinn ; 문서 https://inventory-optimization.readthedocs.io/ ; 패키지 https://pypi.org/project/idinn/ .

~~~sh
python -m pip install idinn==0.2.0.post1
~~~

해당 버전 wheel은 26.8 kB, PyPI 업로드 2025-09-01; SHA256 c0405e3426fc9491fd3a3427290adef24625e23b2138189cd587293d9f092041 (https://pypi.org/project/idinn/). Python >=3.10, PyTorch 기반, MIT. 위 해시는 원 페이지 기재값이며 다운로드하여 자체 계산하지 않았다. 모델의 목표는 비용 최소화이며 유한수평 TAKT의 양품 수령당 비용과 동일하지 않다. 가변 실제 운송시간, 도크/트럭과 함께 최적화된 expedited capacity, 현장 관측 로그에 대한 별도 벤치마크는 not found. 연구 논문과 라이브러리 API의 일치 여부는 버전별 시험을 통해 확인할 것.

## 4. 실제 수요/자동차 구조 데이터: 관측 가능한 것의 경계

### 4.1 Intel microprocessor 수요: 단일 SKU의 외부 수요 재생

Matthew P. Manary, Sean P. Willems (2022년 권호, 2021년 온라인), Data Set: 187 Weeks of Customer Forecasts and Orders for Microprocessors from Intel Corporation, Manufacturing & Service Operations Management 24(1), 682–689. https://doi.org/10.1287/msom.2020.0933 ; https://pubsonline.informs.org/doi/abs/10.1287/msom.2020.0933?journalCode=msom .

실제 Intel 수요 데이터는 한 판매지역 내 5개 DC, 5개 제품세대, 86개 SKU, 연속 187주, 26,114레코드에 대해 주별 예측과 실제 고객 주문 및 가격대 범주를 제공한다. 다운로드는 논문 부록 및 R1에 포함된 data/MSOM_data/를 통해 시도한다(https://github.com/INFORMSJoC/2022.0136). 원자료의 명시적 별도 라이선스/무제한 상업적 재배포 조건은 not found. 따라서 내부 분석·원출처 인용을 우선하고 원자료를 TAKT 배포물에 포함하지 않는다.

이 자료로 다음 입력을 추정할 수 있다. d_t: 주문수요(개/주), f_t: 해당 주에 사용 가능했던 예측(개/주); 같은 단위로 집계하며 0/누락을 구별한다.

$$
\bar d=\frac{1}{n}\sum_t d_t,\quad
s_d^2=\frac{1}{n-1}\sum_t(d_t-\bar d)^2,\quad CV=\frac{s_d}{\bar d}.
$$

$$
Bias=\frac{1}{n}\sum_t(f_t-d_t),\quad
MAE=\frac{1}{n}\sum_t|f_t-d_t|.
$$

실제 공개자료에서 보정값을 추출하지 않았으므로 SKU별 CV, MAE 범위는 not found. 예측의 발행시점/예측 horizon을 파일에서 확인하지 않은 채 같은 주 예측값을 결정시점의 정보로 간주하면 안 된다. 주 단위 데이터로부터 30초 도착 시점 또는 당일 burst를 추정할 수는 없다. 주 수요를 틱에 펼치는 과정은 합성 가정으로 따로 관리한다.

R1 논문 §6.4는 이 데이터로부터 제품수명 115주 프로파일을 구성하고 시변 절단정규 수요를 생성했다. c_r=0, c_e=20, h=5, b=495 또는 95, l_r=2, l_e=0(기간 단위) 조건에서 훈련에 쓰지 않은 1,000개 생성 표본을 평가했으며 다음 평균 비용/기간을 보고한다. https://pure.eur.nl/files/145493951/b_ttcher-et-al-2023-control-of-dual-sourcing-inventory-systems-using-recurrent-neural-networks.pdf (§6.4; Fig. 5).

| b | CDI 평균 비용/기간 | NNC 평균 비용/기간 | 저자 보고 절감 규모 |
|---:|---:|---:|---|
| 495 | 775,797 | 742,820 | 약 4% |
| 95 | 736,018 | 583,873 | 약 20% |

이는 실제 산업 수요를 바탕으로 만든 모형 실험이며 실제 공급업체 가격·배송·실수령을 재현한 결과가 아니다. 특히 μ_t, σ_t를 두 정책에 공급하는 조건과 공급시점에 알려진 예측의 차이에 주의한다. 고정 관측 fill rate에서의 단위당 비용 절감으로 읽을 수 없다. 115주와 TAKT의 8.6일은 수평도 다르다.

추천 보류 방법: 전체 SKU×DC×주 자료를 무작위 행 분할하지 말고 (1) 시간 순서 마지막 구간 가림, (2) SKU 전체 가림, (3) DC 전체 가림을 별도 시험으로 지정한다. 수명주기 맞춤 모델을 뒤 기간을 보고 다시 정렬하면 누설이다. 후보의 수요 정보가 실제 사용 시점에 없는 경우에는 그 후보 자체를 무효 처리한다.

### 4.2 실제 자동차 산업 네트워크: Q103에서 새로 찾은 자료

Mathias Quetschlich, André Moetz, Boris Otto (2021), Optimisation model for multi-item multi-echelon supply chains with nested multi-level products, European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0377221720306950 (초록 확인, 전체 원문 재열기 403). 데이터: Andre Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data V1, https://doi.org/10.17632/pr3sdy5vp3.1 ; https://data.mendeley.com/datasets/pr3sdy5vp3/1 .

| 카탈로그 필드 | 규모/단위 | TAKT 연결 제안 |
|---|---|---|
| 자동차 생산망 | OEM 1곳, tier1 공급사 4곳, tier2 공급사 2곳 | 회사/노드 구분, 공급원 소속 |
| 네트워크 노드 및 연결 | 12 nodes, 11 arcs | 생산/공급/수령 위치, 가능 연결 |
| 다단계 제품구조 | 28,049 products | BOM, 수요의 상하류 연결 |
| 재고 및 생산·운송 | 초기/최대재고, 기간별 생산 또는 운송 가능량, 초기 흐름, 연결 lead time | 물질수지, 병목, capacity 제한 |
| 고객 수요 | 14일 수평, 차종별 수요 | 주문 검증 및 수평 민감도 |
| 다운로드 | 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 1.01 MB | 원본 보존 후 읽기 전용 변환 |

원 카탈로그는 CC BY 4.0을 명시한다. 실제 산업 데이터로 계획 문제에 적용했다고 논문 초록에서 확인된다. 자동차 제조기업의 이름, 지역별 실제 조달 계약, source별 주문→원약속→입고 타임스탬프, 긴급 운송 프리미엄 및 잔여 긴급 capacity의 일별 실측치는 not found. 또한 7개 기업과 12개 노드가 반드시 1대1 대응되는 것은 아니다. XLSB 내부 개별 필드/단위/결측/합계는 아직 내려받아 검사하지 않았으므로 임의의 단위를 채우지 않는다.

변환 절차(제안): 원 XLSB와 SHA256을 고정한 뒤 sheet 명/행수/열/단위 사전을 작성한다. 단일 품목 시험에서는 중간재→상위 조립 경로와 두 합법적 조달수단이 실제로 존재하는지 먼저 확인한다. 두 채널이 실제 자료에 없으면 일반/긴급 arc를 합성 추가하고 별도 표시한다. BOM을 임의 삭제하지 않고 조립재고 동시 충족을 검사한다.

$$
y_{p,t}\le \min_{i:BOM_{ip}>0}\left\lfloor\frac{I_{i,p,t}}{BOM_{ip}}\right\rfloor
$$

여기서 y는 시작 가능한 배치수, BOM은 배치당 구성품 필요수량, I는 가용 실물수량이다. 공유 운송 자원은 예컨대 물량 q에 단위 적재 부피 v를 곱한 합계가 차량/기간 가용 부피 V 이하이어야 한다. 이는 공개 데이터의 BOM·capacity 개념과 프로젝트 조건을 연결한 검증식이지 데이터셋 저자의 실제 수치 추출 결과는 아니다. 데이터가 품목별 질량/부피를 주는지는 not found. 다른 단위 용량을 임의 변환하지 않는다.

이 자료의 우선순위가 높은 이유는 짧은 14일 수평 및 자동차 산업 구조라는 공통점이다. 그러나 Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg의 각 실제 네트워크로 확인된 것은 아니므로 특정 공장 실측이라고 인용하지 않는다.

## 5. 주문·약속·입고 timestamp 데이터 및 결함

### 5.1 USAID Supply Chain Shipment Pricing Data / SCMS

원 제공기관 USAID, PEPFAR 보건 물자 공급망. 공식 메타데이터 사본 https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; 원 포털 https://data.usaid.gov/d/a3rc-nmf6 (이번 열기 실패). 카탈로그상 2017-07-15 수정, 2018-11-12 발행. 원 제공기관은 자료의 주된 용도를 품목 가격의 범위/추세 및 국가별 배송물량으로 설명하며 세부 품목/국가별 운송원가와 lead time 결론이 부정확할 수 있다고 경고한다. SCMS 설명의 보존 페이지 https://datasets.ai/datasets/pepfar-supply-chain-management-system-scms-delivery-history 는 한 주문의 여러 운임·출발점·납품일, 운임/보험 미포함, 통관/보안/내륙 배분비 미포함을 제시한다. 후자는 2차 메타데이터 사본이라는 점을 명시한다.

접근: AmeriGEOSS 카탈로그에서 CSV 리소스 선택 또는 원 USAID endpoint를 확인. 원본에 접근할 수 없을 때 공개 CSV 미러의 존재를 확인했다: https://github.com/MSadriAghdam/Supply-Chain-Prediction_Neural-Network-ML/blob/main/SCMS_Delivery_History_Dataset.csv (표시 크기 3.61 MB) ; https://github.com/UmbertoFasci/Supply-Chain-Pricing-USAID/blob/main/Supply_Chain_Shipment_Pricing_Data.csv (표시 크기 3.64 MB). 동일 버전/동일 해시 여부 not found. 예시 분석 https://github.com/net421/supply-chain-shipment-pricing-analytics 는 10,324 records, 33 원열을 보고하며 https://github.com/LIKHITCH19/supply-chain-delivery-analytics 는 일자 placeholder 및 운임 결측을 구체적으로 설명한다. 이 행수·결함은 제3자 복제본에 대한 보고이며 본 조사가 직접 행을 집계한 수치가 아니다.

| 관측 후보 필드 | 해석 및 결함 |
|---|---|
| PO sent to vendor date | 실제 공급원 발주 전달일 후보. RDC 재고출고에는 신선한 PO일이 없을 수 있음 |
| Scheduled delivery date | 계획납품일. 최초 계약 약속 또는 이후 수정 약속인지 history not found |
| Delivered to client date | 고객 납품일. 공장 사용가능 입고시각과 동일하지 않음 |
| Vendor / 제조 site / product 정보 | 공급원 후보. 동일 item/site를 표준화하지 않으면 잘못된 비교 |
| Shipment mode | 운송방식. Air 등 빠른 모드가 곧 긴급 주문이라는 표지는 아님 |
| PO/shipment/line quantity, freight | 분할·합포장·단위(팩/개) 및 운임 참조/결측을 감사해야 함 |
| 실제 가용 용량, 선택하지 않은 대안의 당시 가격/ETA | not found |
| 모든 미입고/취소 주문, 최초·변경 약속 버전 | not found |

열 설명과 알려진 결함의 출처: https://github.com/LIKHITCH19/supply-chain-delivery-analytics ; https://www.projectwdata.net/dataset/4113 ; https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data . 제3자 분석은 일자 placeholder가 약 1/4, 숫자가 아닌 운임/중량 항목이 약 40%라고 보고하나 직접 검산되지 않아 우리 판의 수치로 쓰지 않는다. 같은 파일로 재검사하더라도 분할 배송의 묶음 단위와 운임 중복 합계를 먼저 확인한다.

사용권의 중요 결함: 공식 카탈로그 사본의 license URL은 http://creativecommons.org/licenses/by-nd/4.0/legalcode 이지만 rights 설명은 파트너 소유 자료를 CC-BY로 게시한다고 되어 있다. 따라서 데이터가 정부 관련 자료라는 이유로 public domain, MIT 또는 변형 재배포 자유라고 판단하지 않는다. 권리자/최신 원 라이선스 확인 전에는 수정된 원자료를 제품이나 Git에 재배포하지 않는다. 개별 행을 자동차 supplier lead-time prior로 채택하는 것도 제공기관 자체의 경고와 충돌한다. 활용 범위는 스키마 감사와 timestamp 처리 smoke test에 제한한다.

### 5.2 BPI Challenge 2019: 일반 조사에서 빠진 메타데이터 보완

Boudewijn van Dongen (2019), 4TU.ResearchData V1. https://data.4tu.nl/articles/_/12715853/1 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; 대회 설명 https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ . 기존 Q103의 라이선스 not found를 여기서 갱신한다. **원 카탈로그 CC BY 4.0 확인.** 원 XES의 카탈로그 기재 크기 728,558,522 bytes, MD5 4eb909242351193a61e1c15b9c3cc814; 데이터 전체 해시 직접 검산은 미수행. 2018년 중심 76,349 purchase documents, 251,734 line cases, 1,595,923 events. 대회가 제공하는 사례 단위는 구매문서+구매항목이며 제품 마스터 SKU와 다르다. Vendor 필드는 익명 공급업체, Source는 원 시스템이지 공급원 ID가 아니다.

검증 후보는 Create Purchase Order Item→Receive Order Confirmation→Record Goods Receipt, 변경/삭제/취소/정정 활동 등이다. 발주/수령 기록은 event timestamp를 이용할 수 있으나 Record Goods Receipt가 물리적 도착 순간과 동일한지는 자료 자체로 검증 불가하다. Change Delivery Date는 변경 이벤트 시간과 새 약속일의 값이 다르므로 이벤트 시각을 promised date로 대체하면 안 된다. 원래 확정 약속일 값, SKU ID, 실물 입고수량의 일관된 열은 원 카탈로그에서 not found. 값은 0을 보존하는 선형 변환으로 익명화되어 절대 단가로 사용할 수 없다. 서비스·임대와 분할 수령이 섞인다(예: 한 임대 PO에 12개 receipt message). 모두 원 카탈로그의 제한에서 직접 도출된다.

검증안: 먼저 PO line을 단위로 기록하고, 유형별로 분리한다. goods receipt 유형과 회계적 값이 존재한다는 이유만으로 제조품의 실제 수량 입고라고 판정하지 않는다. 가능한 수령 이벤트의 첫/마지막 일시를 따로 저장하고, 취소·reversal·관측 종료 미완료를 censoring 유형으로 표시한다. 전체 XES를 스트리밍 처리해 원본 row count와 해시를 검증한다. 공개자료로 제조품 수량충족률을 산출했다는 주장은 허용하지 않는다.

### 5.3 Olist와 국내 공개 조달 자료: 비교 기준의 음성 대조군

기존 Q103의 Olist는 이미 상세히 조사했으므로 보완사항만 기록한다. 공식 자료 https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce : 약 100,000개 주문(2016–2018), CC BY-NC-SA 4.0. 주문과 고객 예상 납품일, 고객 배송완료 및 seller_id를 연결할 수 있다. 여러 seller가 섞인 주문의 최종 고객수령일을 각각의 seller가 직접 완료한 시점으로 간주하지 않는다. NC 조건 때문에 상업 TAKT 배포용 원 데이터 재사용에 부적절할 수 있다. inbound supplier 약속·capacity·mode는 not found.

국내 보조자료: 조달청 나라장터 종합쇼핑몰 납품요구 물품 내역 https://www.data.go.kr/data/15053481/fileData.do ; 메타데이터 https://www.data.go.kr/catalog/15053481/fileData.json . 공식 포털은 CSV, 이용허락범위 제한 없음, 결재일자·납품기한일자·납품수량·단가·물품식별·업체·변경차수 등을 기재한다. 실제 물리적 수령일 및 공급업체 확정 약속일을 동일 키로 연결하는 자료, 긴급 선택/용량, 전체 행수는 not found. 기한 및 주문변경 원장 설계의 참조로는 쓸 수 있으나 실입고 lead time 계산에 쓰지 않는다.

### 5.4 데이터 계약과 누락이 초래하는 식별 문제

상용 추출 스키마의 참고: Judi Zietsman (2025), Netstock, Data Interface Requirements - Completed Purchase Orders, https://help.netstock.com/en/articles/12496295-data-interface-requirements-completed-purchase-orders . 문서는 품목·위치·공급업체·PO/line, 주문일/수량, 예상도착일, 표준/긴급 구분(ST/EM), 입고일/수량, 단가를 명시하며 부분 입고는 별도 행으로 요구한다. **공개 실측 데이터가 아니라 데이터 사양**이다. 권리·자료 규모는 not found/해당 없음. 닫힌 PO만 추출하는 사양이므로 열린 PO의 위험을 평가하려면 추가 상태 스냅샷이 필요하다.

TAKT에 권하는 관측 계약 (제안; 위 사양 및 BPI·SCMS 결함에서 유도):

| 테이블 | 키 | 필수 값과 단위 |
|---|---|---|
| decision | decision_id | tick, item_id, destination_id, 두 source/site·mode, known demand, net stock, 각 source 잔여용량(개/기간), 선택 가능한 대안 및 당시 quote |
| po_line | PO, line, schedule | decision_id, ordered_tick, order_qty(개), source/site, mode, unit_cost, 계약/배송비 및 비용 귀속 |
| promise_history | PO,line,schedule,revision | recorded_tick, promised_tick, original flag, 정보 출처, promised_qty |
| receipt | receipt_id | PO,line,schedule, physical_arrival_tick, available_to_use_tick, accepted_qty, rejected_qty, reversal |
| open_snapshot | snapshot_tick, PO,line,schedule | 잔량, 상태, 취소 이유, 현재 ETA, 당시 가용 용량 |
| demand | requirement_id | release/due_tick, requested_qty, actual served_qty, 연계 WO |

발주 q와 수령 R을 source/site 단위로 맞추고 물량 보존을 검사한다. 입고 timestamp는 실제 도착, ERP posting, 품질 합격 후 사용가능 중 무엇인지 분리한다. 최초 약속 p0와 결정 당시 알려진 최신 약속 p(t)를 저장한다. 예측 시점 t에서 기록시점이 t 이하인 최신 약속만 사용할 수 있다. 예를 들면 PO line j의 분할 receipt k에 대해

$$
L_{jk}=a_{jk}-o_j,\qquad E_{jk}=a_{jk}-p_{j0}.
$$

o: 주문일시, a: 물리적 수령일시, p0: 최초 약속일시; 시간 단위는 tick 또는 day로 통일. E의 부호를 보존한다. 첫 입고 리드타임은 min a-o; 완납 리드타임은 누적 합격수량이 주문량에 처음 도달한 시각-o. 실제 취소량을 분모에서 제거하는 정책은 사전에 명시해야 한다. 수량가중 납기오차는

$$
\overline E_{qty,m}=\frac{\sum_{j,k:m}R_{jk}E_{jk}}{\sum_{j,k:m}R_{jk}}.
$$

단순 행평균과 다르며, 결측 약속/수령의 제외수량을 별도로 보고한다. 업체별 median, P90, P95, P99 및 표본수·결측률을 함께 출력한다. 공개 데이터에서 그 값을 실제 계산하지 않았으므로 숫자는 not found.

관측 종료 H에서 미수령이면 L은 H-o 이후라는 정보만 남는다. 완료된 것만 평균을 내는 관측편향을 막기 위한 참고는 Edward L. Kaplan, Paul Meier (1958), Nonparametric Estimation from Incomplete Observations, Journal of the American Statistical Association 53(282), 457–481, https://doi.org/10.1080/01621459.1958.10501452 . 비정보적 검열 등의 조건이 필요한 생존 추정이며, 긴급처리/취소가 상태에 의존하면 그 가정을 별도로 검사해야 한다. 간단한 KM 추정은

$$
\widehat S_m(\ell)=\prod_{x_j\le\ell}(1-d_j/n_j)
$$

에서 d_j는 리드타임 x_j에서 실제 수령이 관측된 주문 수, n_j는 직전 risk set의 주문 수이다. 수량 단위 분석이나 부분 입고는 사건 정의를 바꿔야 한다. 원래 약속일이 없는 자료에 약속일 분포를 지어내지 않는다.

리드타임 수요의 기본 검산식(독립 동일분포 D_t와 독립 정수 L, 유한 2차 모멘트인 경우 조건부 기대/분산에서 직접 도출):

$$
E[D_L]=E[L]\mu_D,\qquad Var(D_L)=E[L]\sigma_D^2+Var(L)\mu_D^2,\quad D_L=\sum_{u=1}^L D_u.
$$

D는 개/기간, μ_D와 σ_D는 동일 단위, L은 기간수. 실차 혼잡·공통 장애 또는 큰 발주가 lead time을 증가시키면 독립 가정이 깨지므로 실측 조건부 분포/공동 시나리오를 사용한다. 숫자를 이 식에 대입하기 위해 데이터 일자 해상도와 기간 정의를 맞춘다. 이 식과 KM은 각각 수학적 검산, 검열 처리 참고일 뿐 자동차 확률모형의 검증은 아니다.

또한 관측된 regular/expedited 평균비용 또는 평균 리드타임의 차이만으로 정책효과를 식별할 수 없다. 높은 위험이 예상될 때 긴급을 선택한다면 선택 집단의 위험구성이 다르기 때문이다(설계상 반사실 누락). 선택 가능했던 대안의 가격·ETA·가용량, 당시 상태 및 외생 충격을 기록하고 무작위/통제 시뮬레이션으로 대조한다. 공개자료가 이를 모두 포함하는 사례는 not found.

## 6. 벤치마크·경진대회·범용 도구에서 가져올 검증 구조

### 6.1 Stockpyl: 물질수지와 사건 순서의 별도 시험기

Lawrence V. Snyder (2023), Stockpyl: A Python Package for Inventory Optimization and Simulation, INFORMS TutORials in Operations Research, pp.156–197 (공식 README 서지). https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html . MIT. 설치 및 버전 고정은 PyPI https://pypi.org/project/stockpyl/ 에서 확인 후 수행한다. 전체 예제 수·패키지 크기 not found.

주기 검토와 order lead time / shipment lead time 구분, multi-echelon 및 BOM, 외부수요·재고 정책·공급중단·기간별 출력이 문서화되어 있다. 문서상 외부 공급자는 재고가 충분하다고 가정한다. 따라서 일반/긴급 공급에 상한이 있는 시험을 단순 외부 공급 노드만 두고 수행하면 목적과 맞지 않는다. event ordering 또한 R1과 자동 일치하지 않으므로 arrival, review, demand, dispatch의 순서를 양쪽에서 맞춘다. 각 사건마다 inventory conservation을 외부 비교하고, 수요·입고의 단위가 같은 최소망부터 시작한다. truck route/driver rest, 도크, 원래 정지비 및 WO 비용을 Stockpyl 결과로 대체하지 않는다.

### 6.2 InventoryBench: 유한수평/비선견/수요변화 검증

제공자 TianyiPeng 프로젝트, InventoryBench, https://github.com/TianyiPeng/InventoryBench ; https://tianyipeng.github.io/InventoryBench/ ; https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md . 정식 논문 저자 목록/연도/venue는 이번 검색에서 not found, 코드 README 기준으로 인용한다.

720 합성 + 600 H&M 판매 이력 기반 = 1,320 instances. 합성은 10 demand pattern × 4 variant × 2 realization × 3 lead-time setting × 3 cost ratio. 실자료 기반은 200 article × 3 lead-time setting. train.csv의 초기 5 demand observations, test.csv의 합성 50기간/실자료 48기간에 대해 순차 평가한다. 리드타임 설정은 0, 4, stochastic {1,2,3,∞}; 수익/보유비 관련 cost ratio 설정은 0.50/0.80/0.95. MIT 코드; H&M 데이터 원 약관의 재배포/상업 사용은 별개 확인 필요. 출처: 위 공식 저장소와 benchmark 사양. 데이터가 demand와 arrival 실현을 준다고 해서 모든 실제 공급업체의 과거 원장이라는 뜻은 아니다. 단일 조달, lost sales와 판매수익 구조이므로 이중 조달/backlog/생산 정지와 다르다.

코드가 보고하는 normalized reward = agent_reward / perfect_score는 미래를 알고 있는 해를 비교 상한으로 사용한다. 실제 허용 정책은 perfect information을 사용하지 않아야 하며 비용/수익 분모가 0인 사례의 처리도 사전 결정한다. 우리 목표는 이 지표 자체를 수입하는 것이 아니라 공개된 문제·시나리오 묶음, 가림 평가 API, baseline과 oracle 분리다.

재현성 위험: 공개 benchmark.md는 합성 seed 계산에 Python의 hash((42, pattern, variant, "train")) 등을 사용하는 예를 적고 있다. 문자열을 포함한 hash는 Python 실행마다 salt가 달라질 수 있다(공식 문서 https://docs.python.org/3/reference/datamodel.html#object.__hash__ ; https://docs.python.org/3/using/cmdline.html#envvar-PYTHONHASHSEED ). 문서에 있는 산식만 보고 OS/프로세스 간 동일 생성이라고 가정하지 않는다. 저장된 train/test 파일 SHA256을 고정하거나 PYTHONHASHSEED 및 Python 버전을 고정한다. 실제 생성 코드가 이를 이미 보완했는지는 not found. 이는 잠재 재현성 결함이지 확인된 데이터 오염이라고 단정하지 않는다.

### 6.3 VN2 Inventory Planning Challenge: 순차 블라인드 평가

Nicolas Vandeput (2025), VN2 Inventory Planning Challenge, SupChains, 주최자 자료 https://supchains.com/vn2-inventory-competition/ . 주최자 공개 설명에서 297제품, 67점포, 599개 실제 조합, 157주 판매·재고유무, 6주 주문, 2주 고정 공급 lead time, lost-sales 조건을 확인했다. ZIP의 데이터, 순차 실행기 vn2_play.py, 공식 scoring vn2_simulate.py, baseline vn2_benchmark.py를 제공한다고 설명한다. 원 페이지 검색 결과에서 확인한 기준 비용 €4,334, 우승 €3,763, 180개 참가 중 25개가 baseline을 이겼다는 수치는 해당 대회 조건에 한정한다. 이 채팅에서 ZIP 및 전체 원문 재열기 실패; 원 대회 결과 직접 재현/라이선스 세부 문구 not found. 무료 사용 및 대회 인용 요청은 확인되었으나 소프트웨어/데이터의 상업 재배포 권한을 별도로 확인한다.

사용 가치: 매주 이전 관측만 공개하고 주문을 받아 다음 주를 진행하는 평가 방식. 우리 판에서 결정시점까지의 사건만 정책에게 주는 API를 구축하는 데 유용하다. 고정 lead time과 단일 창고 주문, lost sales이므로 직접적인 regular/expedited 증거는 아니다. 순차 가림의 설계 참고로만 사용한다.

## 7. 수치 전이표: 무엇을 외부에서 가져오지 말아야 하는가

| 수치 | 근거와 조건 | 전이 판정 |
|---|---|---|
| R1 l_r 2~4 기간, c_e 5/10/20, b 95/495, U{0,4}/U{0,8} | Table 1의 합성 인스턴스; https://doi.org/10.1287/ijoc.2022.0136 | unit test 입력으로만 사용 |
| R1 500×1,000 평가기간 및 비용표 | §6.2 동일 모형; https://pure.eur.nl/files/145493951/b_ttcher-et-al-2023-control-of-dual-sourcing-inventory-systems-using-recurrent-neural-networks.pdf | 샘플 비교/회귀시험 참고; 우리 seed 수의 정답 아님 |
| Intel 187주, 86 SKU, 5 DC | https://doi.org/10.1287/msom.2020.0933 | 실제 수요의 이질성/예측 오차, 시간 스케일 다름 |
| R1 empirical 모형 4~20% 비용절감 | §6.4, 시변 수요 생성, CDI 대비; https://doi.org/10.1287/ijoc.2022.0136 | 실차 절감 기대치로 사용 금지 |
| 자동차 14일, 12노드, 11연결, 28,049 제품 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 | 네트워크 계획구조와 BOM 시험 |
| InventoryBench 0/4/확률적 lead-time 기간 | https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md | 정규화된 stress test 값으로만 |
| 실제 자동차 동일 SKU별 regular/expedited lead-time 평균, P90/P95, demand CV, 긴급용량, 가격 프리미엄 | 검증 가능한 공개 원장 not found | 내부 실측 또는 명시적 합성 시나리오 필요 |
| 고정 관측 fill rate에서 실제 공장 단위당 절감률 | not found | V4/V5 실험 전 기대효과 수치로 고정 금지 |

확립된 사실은 각 자료의 명시적 구조와 해당 논문 내 비교 결과이다. 이 자료들에서 TAKT의 최적 배분율을 특정하는 주장은 미확립. 독립수요 가정, 무한 공급, 일정 lead time, 비용비 기반 서비스 수준은 각각 현실 시스템에 대해 경쟁 가설로 시험할 대상이지 사실로 옮겨오는 관행이 아니다.

## 8. 고정 충족률 비용비교의 평가 계약

기존 Q103의 기준판·짝 시드·수평 장부 보정을 유지하되, 이 관점에서는 재현 가능한 자료/코드의 입력출력을 명확히 한다. 특히 'delivered unit'과 'consumed unit'을 같다고 놓지 않는다. 아래는 이번 보고서에서 정한 프로젝트 지표이다.

$$
FR_{Q,H}=\frac{\sum_{j\in J_H}Q_{j,\mathrm{served\ by\ due}}}{\sum_{j\in J_H}Q_j},\quad
OTIF_H=\frac{\sum_{j\in W_H}\mathbf1(C_j\le d_j)}{|W_H|}.
$$

J_H: 평가수평 내 요구일시인 품목 요구 집합, W_H: 수평 내 납기인 작업지시 집합, C_j: 완료시각(미완료 ∞), d_j: 납기. 분자 수량은 중복 집계하지 않는다. 주문별 in-full 기준과 수량 기준을 별도 저장한다. 실제 즉시충족률을 쓰는 단일품목 시험에서는 demand 발생 시 즉시 충족한 양을 분자로 한다.

$$
R_H=\sum_{t\le H}(A_t^r+A_t^e),\qquad
CPU_{rec,H}=\frac{C_H^*}{R_H},\qquad
CPU_{served,H}=\frac{C_H^*}{\sum_{j\in J_H}Q_{j,\mathrm{served\ by\ due}}}.
$$

R_H: 해당 item/destination에서 H까지 품질/중복검사 후 받아들인 실물량, 시작재고 제외, 개. C_H*: 경계와 비용 귀속을 고정한 보정 비용(비용단위). CPU_rec는 원 요청의 delivered unit 지표, CPU_served는 과잉 입고와 납기 내 실제 기여를 판별하는 보조 지표다. 소비량을 별도 재고수지로 계산하고 이 두 지표를 혼동하지 않는다. 분모 0은 NA, 숨은 0 나눗셈 보정 금지. 네트워크 전체 장부를 단일 품목 입고량으로 나눈다면 이를 '네트워크 비용/해당 품목 입고'로 표시하고 다른 수요·품목의 변화도 보고한다. 임의 비용 배분으로 품목 단가라고 하지 않는다.

현재 WO 장부의 미완료 비용 누락은 별도 계산한다:

$$
C_{late,H}^*=\sum_{j}w_jQ_j[\min(C_j,H)-d_j]^+ .
$$

w_j 단위는 비용단위/(개·틱). 미완료는 min=H. 원래 장부에 이미 닫힌 주문의 지각비를 두 번 더하지 않는다. H 이후 이미 발주된 물량·열린 작업의 정산 방식, 잔존재고/파이프라인을 두 팔에 동일하게 사전 고정한다. 정산 tail을 한다면 추가 조달 필요 여부·최대 결산시간·미해결 상태 비용 처리도 고정하며 tail의 물량을 본 수평의 R_H 또는 서비스 분모에 몰래 더하지 않는다. 이는 사용자 제공 장부의 대수적 보정이며 원 논문과 다른 목적함수다.

고정 fill rate는 수치적으로 한 점에서 딱 일치하는 것을 강제할 필요는 없으나, 허용 band와 두 팔의 차이에 대한 동등성 마진은 사전에 정한다. 예시 목표 β=0.95, 허용오차 δ=0.01은 이번 축약 시험 설정이며 산업 권고 수치가 아니다. 훈련에서 β±δ에 들어오는 정책 중 비용 최소 후보를 고정한다. 실제 채택에는 별도 서비스 동등성 검정/비열등성 계약과 OTIF/법규/blocked WO 조건이 필요하다. 테스트에서 band 밖이면 비용이 낮아도 fixed-fill 승리는 아니다. 여러 목표를 시험하려면 훈련에서 비용–FR frontier를 고정한 뒤 각 목표의 평가를 별도로 한다.

짝별 차이 및 pooled ratio는 다른 통계량이다.

$$
\widehat{CPU}_{pool}=\frac{\sum_s C_{H,s}^*}{\sum_s R_{H,s}},\quad
d_s=CPU_{rec,H,s}^{cand}-CPU_{rec,H,s}^{base},\quad
\bar d=\frac1n\sum_s d_s,\quad
SE(\bar d)=\frac{s_d}{\sqrt n}.
$$

짝별 표본오차 또는 paired bootstrap을 보고하며, pooled ratio 차이에 대한 불확실성은 시드 쌍을 단위로 재표본화해 두 팔의 분자/분모 합계를 다시 계산해야 한다. \bar d의 SE를 pooled ratio의 SE로 표기하지 않는다. 일반적인 CRN 참고는 Paul Glasserman, David D. Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 (기존 조사와 공통 근거); 벤치마크의 실제 학습/평가 분리는 R1 https://doi.org/10.1287/ijoc.2022.0136 및 VN2 https://supchains.com/vn2-inventory-competition/ 에서 확인했다.

## 9. 직접 실행한 축약 시험 — 공개 문헌 재현과 구별

### 9.1 설계, 조건 및 한계

이번 채팅에서 아래 JS를 실제 실행하여 계산값을 확인했다. 외부 연구 데이터의 재현 결과가 아니다. 공개 재현자료 R1의 두 재고 위치/비용 비교 구조와 §8 계약을 따라 독립 작성한 합성 단일품목 시험이다. 처음 단순 LCG를 사용한 탐색 실행에서는 두 선택 정책이 일치하여 차이가 없었고, 별도의 명시적 새 시드 및 생성기와 비용 설정으로 다음 시연을 실시했다. 따라서 정식 사전등록·독립 실증으로 주장하지 않는다. 아래 최종 시연의 선택은 train에서만 하고 test에서 다시 조정하지 않았다.

34개 검토기간×6시간 = 8.5일(24,480틱)이며 기준판 24,780틱과 같지 않다. 이 단순화를 고지한다. 초기 순재고 16개, 미도착 없음. 기간별 수요 U{0,...,8}; regular 실제 lead time 3기간(80%) 또는 5기간(20%); expedited 1기간(80%) 또는 2기간(20%). 약속은 regular 3, expedited 1기간이며 변경 이력은 없는 합성 환경. 상한 K_r=12, K_e=4개/기간, regular-only는 K_e=0. 정책은 현 재고와 당시 약속일만 사용하고 실제 도착일은 사건 처리기에만 제공한다. 단위 주문비 regular 1, expedited 1.8; 보유비 0.5, backlog비 2 비용단위/(개·기간). 모든 값은 **설명용 합성 설정**이고, 외부 실측치 또는 자동차 권장값이 아니다. backlog는 매 기간 비용 부과, 구매비는 발주 때 부과하므로 미도착 주문을 공짜로 처리하지 않는다. 별도 생산정지, 차량, BOM, 실제 WO, 결산 tail은 모형에 없다. 최종 pipeline과 순재고를 보고하며 실제 TAKT 장부 비교를 대신하지 않는다.

train 128개(2000~2127), 정상 holdout 128개(4000~4127), 스트레스 holdout 128개(3000~3127, 기간 10~16에 수요 +3, regular 5기간 확률 0.35). 각 시드에서 수요·두 채널별 리드타임 스트림을 미리 생성하고 팔 간 동일 trace를 사용한다. 알고리즘은 일단 입고→발주→수요→비용. 긴급 위치는 약속상 다음 기간 안에 오는 미도착량을 포함하되 이미 지연된 약속도 포함한다(의도적으로 단순한 약속 기반 변형; 동적 ETA 갱신은 차기 시험). 양쪽 정책은 실제 미래 lead time을 볼 수 없다.

baseline은 regular-only order-up-to S_r; 후보는 capacity-aware DI-like 규칙 S_r,S_e. 훈련 grid S_r=10..40, S_e=0..min(S_r,18). fill rate [0.94,0.96]인 후보 중 pooled cost per received unit 최소를 선택. 동률은 낮은 S_r, S_e. 비교를 단순화하기 위해 두 팔 간 FR 동등성 별도 통계검정은 하지 않았다. 따라서 대역을 둘 다 통과했더라도 엄밀한 동일 FR 채택 증거라고 간주하지 않는다.

### 9.2 실행 가능한 전체 코드 (외부 패키지 없음)

아래 내용을 별도 로컬 demo.js에 복사해 Node.js로 실행하면 된다. 이번 Git 커밋에서는 사용자 요청에 따라 다른 파일을 만들지 않고 보고서에만 포함한다.

~~~js
function rng(s) {
  let x=s>>>0;
  return ()=>{
    x=(x+0x6D2B79F5)>>>0;
    let z=x;
    z=Math.imul(z^(z>>>15),z|1);
    z^=z+Math.imul(z^(z>>>7),z|61);
    return ((z^(z>>>14))>>>0)/4294967296;
  };
}
function trace(s, stress=false) {
  let d=rng(3*s+100000), r=rng(3*s+100001), e=rng(3*s+100002);
  return Array.from({length:34},(_,t)=>[
    Math.floor(9*d())+(stress&&t>=10&&t<17?3:0),
    3+2*(r()<(stress?.35:.2)),
    1+(e()<.2)
  ]);
}
function run(xs,sr,se,ke) {
  let I=16,P=[],C=0,R=0,F=0,D=0,E=0;
  for(let t=0;t<xs.length;t++){
    let [d,lr,le]=xs[t];
    // P entries = [actual arrival, known promised arrival, quantity]
    let a=P.filter(x=>x[0]===t).reduce((v,x)=>v+x[2],0);
    P=P.filter(x=>x[0]!==t); I+=a; R+=a;
    // Only the known promise, not future actual arrival, enters policy.
    let near=I+P.filter(x=>x[1]<=t+1).reduce((v,x)=>v+x[2],0);
    let qe=Math.min(ke,Math.max(0,se-near));
    let qr=Math.min(12,Math.max(0,sr-I-P.reduce((v,x)=>v+x[2],0)-qe));
    if(qe)P.push([t+le,t+1,qe]);
    if(qr)P.push([t+lr,t+3,qr]);
    E+=qe; C+=qr+1.8*qe;
    F+=Math.min(d,Math.max(0,I)); D+=d; I-=d;
    C+=.5*Math.max(0,I)+2*Math.max(0,-I);
  }
  return [F,D,C,R,I,P.reduce((v,x)=>v+x[2],0),E];
}
let train=Array.from({length:128},(_,s)=>trace(s+2000));
let test=Array.from({length:128},(_,s)=>trace(s+3000,true));
let test0=Array.from({length:128},(_,s)=>trace(s+4000));
function agg(xs,sr,se,ke) {
  let a=xs.map(x=>run(x,sr,se,ke));
  let sums=a.reduce((v,x)=>v.map((p,i)=>p+x[i]),[0,0,0,0,0,0,0]);
  return {f:sums[0]/sums[1],cpu:sums[2]/sums[3],sums,a};
}
function fit(ke) {
  let out=[];
  for(let sr=10;sr<=40;sr++){
    for(let se=0;se<=(ke?Math.min(sr,18):0);se++){
      let {f,cpu}=agg(train,sr,se,ke);
      if(f>=.94&&f<=.96)out.push({sr,se,ke,f,cpu});
    }
  }
  return out.sort((a,b)=>a.cpu-b.cpu||a.sr-b.sr||a.se-b.se)[0];
}
const A=fit(0),B=fit(4);
console.log({A,B});
for(const [name,xs] of [["train",train],["held",test0],["stress",test]]){
  let a=agg(xs,A.sr,A.se,A.ke),b=agg(xs,B.sr,B.se,B.ke);
  let dif=b.a.map((r,i)=>r[2]/r[3]-a.a[i][2]/a.a[i][3]);
  let avg=dif.reduce((v,x)=>v+x,0)/dif.length;
  let sd=Math.sqrt(dif.reduce((v,x)=>v+(x-avg)**2,0)/(dif.length-1));
  delete a.a; delete b.a;
  console.log({name,a,b,pairedMean:avg,pairedSE:sd/Math.sqrt(dif.length)});
}
~~~

재현성 주의: JS 정수 bitwise 연산을 이용한 결정적 생성기이며 외부 라이브러리나 실제 데이터가 필요 없다. 각 공급원의 기간별 실제 lead time을 사전 생성하므로 팔마다 주문 횟수가 달라도 다음 수요 및 lead time draw가 밀리지 않는다. 생성기는 암호학적/통계학적 품질을 독립 검정한 것이 아니며 실제 연구 난수 스트림 선택은 별도 확인한다. 본 예제에는 0 receipt 시드가 관측되지 않았으나 일반 구현에서는 denominator=0 guard를 추가한다.

### 9.3 실제 실행 결과

| 구간 | 팔 | 선택 (S_r,S_e,K_e) | 즉시 충족량/총수요 | FR | 비용 합 | 수령량 합 | CPU_rec |
|---|---|---|---|---:|---:|---:|---:|
| train | A | (26,0,0) | 16480/17309 | 95.2106% | 38853.0 | 16323 | 2.380261 |
| train | B | (23,13,4) | 16277/17309 | 94.0378% | 36665.3 | 16038 | 2.286152 |
| 정상 held-out | A | (26,0,0) | 16842/17792 | 94.6605% | 38825.5 | 16766 | 2.315728 |
| 정상 held-out | B | (23,13,4) | 16704/17792 | 93.8849% | 36756.0 | 16514 | 2.225748 |
| stress held-out | A | (26,0,0) | 15023/20157 | 74.5299% | 48967.0 | 19025 | 2.573824 |
| stress held-out | B | (23,13,4) | 15115/20157 | 74.9864% | 45938.9 | 18758 | 2.449030 |

| 구간 | 평균 짝별 CPU 차이 (B-A) | SE (짝별 차이 기준) | B 긴급 발주량 합 | A/B 종료 미도착량 합 | A/B 종료 순재고 합 |
|---|---:|---:|---:|---|---|
| train | -0.101379 | 0.009417 | 1996 | 1763 / 1664 | 1062 / 777 |
| 정상 held-out | -0.097631 | 0.009286 | 2175 | 1777 / 1645 | 1022 / 770 |
| stress held-out | -0.124221 | 0.013282 | 3433 | 1920 / 1803 | 916 / 649 |

출처: 위 본문 직접 실행 코드(독립 합성 실험), 외부 URL은 이 숫자의 출처가 아니다. 방법의 재현 저장소 참고 https://github.com/INFORMSJoC/2022.0136 . 비용 합은 부동소수 표현을 반올림했다. **판정: 불채택.** 정상 보류에서 후보 FR 93.8849%는 사전 설정 94% 하한 미달이다. CPU가 작고 짝별 평균 차이가 음수라고 해도 고정 서비스 비용개선은 성립하지 않는다. stress에서는 두 팔 모두 서비스 목표 미달이며 특히 용량과 초기재고의 설계 검토가 필요하다는 진단만 가능하다. 정상 보류를 보고 S_e를 다시 맞추는 경우 그 데이터는 이제 훈련자료이고 새로운 보류가 필요하다. 훈련에서 두 팔의 FR 차이가 약 1.17%p인 점도 고정 목표 band와 팔 간 엄밀한 동등성은 다르다는 경고다. **현재 조건에서 목표를 만족하는 동등 서비스의 held-out 우월 결과는 not found**. 이 실패 사례 자체가 판정계약의 필요성을 입증하는 계산 예시이지 자동차 성능의 반증은 아니다.

## 10. TAKT 적용을 위한 단계별 반증 계획과 결과 보존

| 단계 | 입력/기준팔 | 보류 및 판정 | 실패 시 조치 |
|---|---|---|---|
| 1 정책 단위 검증 | R1 입력과 원 비용표, regular-only, SI/DI/CDI/TBS | 일부 인스턴스와 저장된 기준해를 코딩 동안 보류; 동일 사건순서/단위/기대값 확인 | 차이가 허용 오차 밖이면 정책 성능 비교 중단 |
| 2 입력검증 | Intel SKU/DC/주 수요, BPI 이벤트/SCMS 스키마 | 마지막 시간구간, 미사용 SKU/vendor, 결측·검열 audit | 예측 누설·분포 부적합 시 외부 보정 폐기 |
| 3 자동차 구조 | Mendeley XLSB, 생산/운송 arc와 BOM | 연결/용량·재고수지의 의도적 위반 테스트 | 합성으로 추가한 arc를 실제라고 표시하지 않음 |
| 4 TAKT 판 | 현재 sealed baseline, regular-only, DIP, CDI, TBS, 필요한 경우 RNN | 훈련: 예컨대 Leipzig/Regensburg; 보류: 다른 시드 및 한 개 전체 다른 판(예: Asan, 접근/선정은 사전등록); 타 판 전체의 실제 데이터와 판 설정 별도 확보 | FR 하락·OTIF 위반·법규/blocked WO·비용반전이면 기각 |
| 5 현장 자료 | source별 실제 PO/약속 버전/부분 수령/비용/용량 | 기간 및 공급원 블라인드, 정책 사용 이전의 대안과 정보 | 독립 실제 데이터 확보 전 산업 보편 성능 주장 금지 |

판 선택은 보고서의 제안이며 사용자가 Asan 보류로 확정한 것은 아니다. 실험 팔의 물리 규칙·배치 규칙·기존 예약·shared fleet capacity·시작 상태를 고정하고 새 배분 규칙만 바꾼다. 두 채널의 용량을 독립으로 잡는 경우와 공유 트럭/도크로 제한하는 경우를 별도 stress scenario로 둔다. 후보가 사용하지 않는 빠른 공급원을 baseline에게도 사용할 수 있도록 해야 하는 비교 목적이라면 단순 expedite threshold 기준팔을 별도 추가한다. regular-only 대조만으로는 '이중 공급의 유효성'과 '정교한 배분 알고리즘의 추가 가치'가 섞인다.

최소 저장 manifest(제안): dataset URL/version/license/download date/sha256, 원본 파일 행수·열 단위, adapter git SHA, seed list·stream mapping, initial state hash, event order, 정책 코드/파라미터/튜닝 budget, service target/차이 margin, raw ledger와 terminal 보정, 물량·비용·OTIF·법규·미완료, 매 시드 paired raw output, 예외/실패를 남긴다. 공개 벤치마크 행과 TAKT 관측행 및 합성행은 provenance 태그로 분리한다.

반증 조건(제안): (a) 동일 입력에 대한 DP/정책 비교가 정합하지 않음, (b) source별 시간·수량·비용 누락이 사전 허용 기준을 벗어남, (c) holdout fill rate 목표 또는 두 팔 서비스 동등성/비열등성 실패, (d) 용량 제약/수평 장부 보정 후 비용이 역전, (e) 정상 판에서만 개선되고 보류 판 또는 공유 제약에서 개선이 사라짐, (f) 미충족 주문·미도착 주문을 제거해야만 비용우위가 나타남. 확증적 주장은 이 기준을 통과한 범위에만 한정한다.

## 11. 조사 한계 및 원문 확인 상태

일반 웹 검색으로 저자/출판사, 기관 PDF, 저자 코드 README, 데이터 저장소 원 카탈로그, 대회 주최자 설명, 정부 메타데이터를 확인했다. PDF 일부 페이지 스크린샷 실패, ScienceDirect 전체 원문 403, USAID 원본 서버 접근 실패, VN2 원문 재열기 및 ZIP 확인 실패, Song/Jiang 부록의 실제 파일 목록·권리·실행 미확인. 원자료 전체에 대한 통계, checksum 실측, 자동차 동일 SKU의 실측 regular/expedited 비교는 not found. 외부 R1/R2/R3의 프로그램 설치와 실행을 했다고 주장하지 않는다. 직접 실행한 것은 §9의 축약 JS 합성 실험뿐이며 결과는 고정 서비스 채택 실패이다. 기존 보고서의 BPI CC 라이선스는 원 저장소에서 새로 확인했으며 공개 접근과 재사용 허가는 별개라는 기준을 유지했다. 실측값 없는 합성 비용·리드타임·capacity·서비스 목표·시드·판 분할은 본 보고서가 선택한 검증 설정, 산업 표준값이 아니다.

## 12. 이 관점이 우리 경우에 바꾸는 것 → 근거

| 우리 경우에 대한 권고 | 뒷받침하는 원문 URL |
|---|---|
| 신규 레버 도입 전에 공개 DP/DI/CDI/TBS 구현을 기준으로 축약 모형을 검산한다. | https://github.com/INFORMSJoC/2022.0136 ; https://doi.org/10.1287/ijoc.2022.0136.cd |
| 신경망은 비교 후보일 뿐, MIT idinn을 고정 버전 독립 실행기로 사용한다. | https://pypi.org/project/idinn/ ; https://doi.org/10.21105/joss.08508 |
| 실제 수요의 비정상성·예측오차는 Intel 보류 SKU/시간으로 시험하되 공급 lead time은 별도 추정한다. | https://doi.org/10.1287/msom.2020.0933 |
| 실제 자동차 구조의 14일 시험판을 보강하고 BOM·생산/운송 용량을 먼저 검사한다. | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| source/모드/원약속·변경 이력/부분수령/열린 잔량의 계측 원장을 추가한다. | https://help.netstock.com/en/articles/12496295-data-interface-requirements-completed-purchase-orders ; https://data.4tu.nl/articles/_/12715853/1 ; https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data |
| SCMS 운송모드를 긴급 발주로 동일시하거나 실차 단가/lead time을 가져오지 않는다. | https://data.amerigeoss.org/dataset/supply-chain-shipment-pricing-data ; https://datasets.ai/datasets/pepfar-supply-chain-management-system-scms-delivery-history |
| 사건 순서와 공급원 무한용량 가정을 점검하고 수요/lead-time stress와 순차 블라인드 평가를 구축한다. | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://github.com/TianyiPeng/InventoryBench ; https://supchains.com/vn2-inventory-competition/ |
| 실제 관측 충족률 목표를 유지한 held-out 단위수령비와 장부 보정 후에만 정책을 채택한다. 현재 시연은 불채택. | https://doi.org/10.1287/ijoc.2022.0136 ; https://doi.org/10.1287/mnsc.38.6.884 ; 본문 §8–9의 프로젝트 정의 및 직접 실행 합성시험 |
