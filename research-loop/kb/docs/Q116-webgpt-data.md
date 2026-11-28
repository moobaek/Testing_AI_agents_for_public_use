---
id: Q116-webgpt-data
question_id: Q116
domain: logistics
source: webgpt-data
title: 부품 보완성이 있는 동적 배차의 근사 동적계획 — 결정 뒤 상태와 가치 함수
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q116 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 조립 배치의 상보적 투입물을 운송하는 동적 차량 배차: 재사용 가능한 증거와 재현 시험

조사 기준일: 2026-11-29. 이 문서는 Q116의 일반 조사에 대한 독립적인 **공개 데이터·벤치마크·오픈소스 관점**의 보완 보고서다. 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md , 읽은 blob SHA 0688da0921b85ff0d2560fc264de168c5f9b6065)에 이미 있는 TLC 택시 자료, Shah 등의 NeurADP, Gioia 등의 ATO, Coelho IRP 및 고전적 차량 ADP 문헌의 일반 설명을 반복하지 않는다. 대신 새 자료의 실제 획득 경로, 사용 권한, 검증 가능한 주장, 재현 실패 가능성을 조사한다.

**방법 및 판정:** 일반 웹 검색과 원 논문·저자 자료·공식 대회 및 저장소 페이지를 열어 확인했다. 확립 = 정의/수학적으로 도출되는 성질, 보고됨 = 저자가 특정 조건에서 얻은 결과, 공개 = 공개 페이지에서 배포가 확인됨, 제안 = TAKT에 대한 시험 설계이며 아직 실측하지 않음. not found = 이번 검색 범위에서 확인할 수 없었음(존재하지 않는다는 뜻은 아님). 공개 열람과 재배포 권한, 코드 라이선스와 데이터 라이선스를 분리한다. 실제 아카이브 내려받기·실행, 라이선스 법률 검토, TAKT 코드 수정/실험은 하지 않았다. 일부 출판사와 대회 페이지는 직접 열 때 접근 오류가 있어 공개 초록/저자 원고·공식 검색 결과와 저장소 문서를 사용했다. Akkerman 등의 PDF는 텍스트로 확인했으며 페이지 스크린샷 시도는 캐시 오류로 실패했다. 아래 표에 제시한 자료 크기는 확인된 파일/인스턴스/문제 규모를 구분한다.

## 0. 결론: 하나의 벤치마크가 아니라 세 가지 독립 검증이 필요하다

가장 직접적인 새 자료는 실제 산업 사례 기반의 **다단계 자동차 생산망 BOM·물량·능력 데이터**다. Moetz·Quetschlich·Otto의 2020년 공개 데이터는 28,049개 제품 구조, 12개 노드와 11개 연결, 14일 수요를 포함한다. 차량 배차 원시 이벤트는 아니지만, 조립과 상류 생산의 결합을 단순한 임의 2부품 예제로만 시험하던 한계를 줄일 수 있다. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005

ADP 방법의 재현에는 Akkerman·Mes·van Jaarsveld의 2025년 비교 연구 코드 및 Zhang 등의 2023년 동적 차량경로 재현 패키지를 우선한다. 전자는 선형/신경망 VFA와 정책함수 근사를 비교하고, 후자는 동일한 요청 인스턴스에서 차량별 남은 여력과 미래 잠재량을 근사한다. https://github.com/frakkerman/dynamic_vrp_rl ; https://doi.org/10.1016/j.cie.2024.110747 ; https://github.com/amflorio/dvrp-stochastic-requests ; https://doi.org/10.1016/j.ejor.2022.07.015

대회 인스턴스와 독립 검산 도구는 별도로 사용한다. EURO-NeurIPS VRP는 온라인 정보 공개·숨은 평가 인스턴스·고정 시간 예산을, DIMACS IRP는 재고보존·운송 제약·정답 검사기를, Stockpyl은 다품목 BOM 및 재고 전이를, SVRPBench는 확률적 이동시간의 분포 변화에 대한 스트레스를 검증한다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://huggingface.co/datasets/MBZUAI/svrp-bench

그러나 BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 실제 운송·BOM·작지·도크·시각·동일 난수·정지 및 지각 원가를 모두 포함하는 공개 PDS-VFA 평가 자료: **not found**. 공개 자료의 부분적 합격을 실제 OEM 또는 TAKT 전체 합격으로 대체해서는 안 된다. 공개 자료의 구조 검증 → 작은 정확 확률 모형 → TAKT 내부의 동결한 미학습 판으로 연결하는 증거 사다리가 필요하다.

| 검증 층 | 가장 먼저 사용할 자료 | 검증 단위 | 합격해도 주장할 수 없는 것 |
|---|---|---|---|
| E1 자동차 구조 | Moetz et al. 자동차 데이터 | BOM, 다단계 흐름, 능력·수요·기간 변환 | 실제 차량 궤적, 지각 및 정지 비용, ADP 성과 |
| E2 물리·제약 | Stockpyl, DIMACS IRP | 재고 보존, 투입 및 출하, 경로와 용량 | 실제 정수 배치와 동적 공유차량의 전체 최적성 |
| E3 정책 알고리즘 | Akkerman et al., Zhang et al. | 사후결정 상태, VFA/PFA, 여력과 후보 행동, 실행시간 | 조립 BOM 상보성의 실제 증분 효과 |
| E4 외표본·분포 | EURO-NeurIPS, SVRPBench | 미래 정보 차단, 확률적 ETA, 숨은 인스턴스 | 실제 OEM 운행분포 및 TAKT OTIF |
| E5 정확 반례 및 TAKT | 이 보고서의 합성 시험 + 내부 판 | BOM 결합 가치와 비용·정시율의 공동 반증 | 실제 공장 현장 실증 |

E1–E5는 제안한 증거 등급이지 문헌의 표준 분류가 아니다. 위 자료별 URL은 다음 절에 다시 명기한다.

## 1. (a) 공개 자료를 연결할 최소 데이터 계약

내부 프로젝트 전제: 30초/틱, Leipzig 기준 24,780틱 약 8.6일, 작지에 수요·수량·기한이 있으며 배치는 모든 BOM 부품이 동시에 충족돼야 시작할 수 있다. 정지는 자재 부족으로 시작할 수 없는 틱별 비용, 지각은 작지 종료 시 한 번 계상한다. 내부 브리프 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL not found) 및 사용자 설명을 사용했다. 내부 수치는 잠정값이며 외부 데이터와 동일한 단위/원가가 아니다.

공개 자료의 레코드를 어떤 의미로 변환할지 먼저 정한다. 차량 \(v\), 후보 투어 \(r\), 공장 \(p\), 품목 \(i\), 제품 \(k\), 작지 \(o\), 결정 틱 \(t\)를 사용한다. \(x_{vr}=1\)이면 차량에 해당 투어를 예약한다. 하나의 결정에서 여러 차량의 결합 행동을 선택할 수 있어야 한다. 수량 \(q_{vrpi}\)의 단위는 품목별 원래 재고단위, \(b_{ki}\)는 제품 배치 한 단위당 부품 소요량이다.

| 최소 필드 | 단위·의미 | 어떤 공개 자료를 매핑하는가 | 현재 공백 |
|---|---|---|---|
| node_id, arc_id, plant_role | 식별자; 공급/생산/조립/허브 | 자동차망, IRP 경로 | OEM 실제 공장 대응 not found |
| product_id, parent_id, component_id, bom_qty, uom | 부모 1단위당 자식 필요량과 단위 | 자동차 BOM, Stockpyl | 변환 시 실제 배치 크기와 로트 규칙 확인 필요 |
| capacity, stock, period, lead_time | 제품수/기간, 재고단위, 기간, 시간 | 자동차 데이터, IRP | 일별 능력을 30초 정수 배치로 분배할 규칙은 제안 |
| vehicle_id, location, free_time, load, duty_remaining | 위치, 틱, 용량, 합법 가용시간 | 차량 ADP 및 경로 인스턴스 | 실제 운전자·도크·휴식 로그 not found |
| order_id, release_tick, due_tick, qty, known_at | 공개 시점, 기한, 작지수량 | 동적 대회의 요청 공개를 모사 | 자동차 공개 일별 수요는 작지 도착 로그가 아님 |
| scenario_id, exogenous_event_key, distribution_id | 외생 정보 식별자 | 확률 이동·요청 인스턴스 | 실제 운송 지연 상관구조 not found |
| snapshot_id, action_id, ledger_delta | 상태 해시·실행 행동·비용 증분 | TAKT 내부 생성 | 외부 완전 동등 자료 not found |

위 스키마는 제안이다. 원본 데이터 필드명이라고 주장하지 않는다. 원자료·변환·시뮬레이터 가정은 별개의 층에 보존한다. 예를 들어 일별 자동차 수요를 2,880개의 30초 틱으로 균일 분할하는 것은 실제 주문 발생의 측정이 아니다. 업무 교대/작지 발생 규칙을 생성기에 명시하고, 분할 방식 자체를 실험 층으로 둔다. 일별 수요가 계획상 미리 알려진 것인지, 당일 공개되는 실현값인지는 정보 계약으로 구분한다.

### 1.1 상보성을 표현하는 최소 관측량

(확립: 단일 제품, 다른 소비·예약이 없는 단순 재고 모델에서의 대수적 정의.)

$$B_{pk}(t)=\min_{i:b_{ki}>0}\left\lfloor {I_{pi}(t)\over b_{ki}}\right\rfloor.$$

\(I_{pi}\)는 실제 사용 가능 재고, \(B\)는 완성 가능 배치 수다. 여러 제품이 동일 부품을 경쟁하면 각 제품의 \(B\)를 합산해 총 생산 가능 배치라고 부를 수 없다. 물리 엔진의 생산 우선순위 또는 공동 배분 제약이 필요하다.

결정 당시 알 수 있는 값으로 각 부품의 필요량 도착 시점을 추정한 \(\hat\tau_{pi}(x)\)가 있고 중간 소비가 없을 때, 공동 가용 예상 시각은

$$\hat\tau_{pk}^{kit}(x)=\max_{i:b_{ki}>0}\hat\tau_{pi}(x).$$

이는 가정 아래의 계산식이지 실제 확률적 가용시각의 보증이 아니다. 일반적으로 \(\mathbb E[\max_i\tau_i]\)와 \(\max_i\mathbb E[\tau_i]\)는 동일하지 않다. 재현 자료에는 ETA의 주변 분포뿐 아니라 동시 도착 상관관계도 기록한다. 도크 대기, 추가 생산, 예약 경쟁이 있으면 단순 max 대신 사건 진행으로 공동 가용성을 구한다. BOM 입력 예시와 재고 흐름 검산에 이용할 새 원자료: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html

### 1.2 사후결정 상태의 정보 공개 경계

(확립된 ADP 분해를 TAKT 비용 부호로 작성.)

$$S_t^x=f^x(S_t,x_t),\qquad S_{t+1}=f^W(S_t^x,W_{t+1}).$$
$$\pi_\theta(S_t)=\arg\min_{x\in X(S_t)}[c_t^d(S_t,x)+\bar V_\theta(S_t^x)].$$

\(S_t\)는 결정 전 관측, \(S_t^x\)는 예약/출발 등 확정된 효과가 반영된 직후 상태, \(W_{t+1}\)은 새롭게 공개되는 외생 정보, \(X\)는 물리·법규상 실행 가능한 행동, \(c_t^d\)는 결정 시 확정 인식하는 비용, \(\bar V\)는 이후 비용의 근사다. 아직 하역하지 않은 부품은 운송 예정량이지 목적지 물리 재고가 아니다. 값 함수 학습·결정에는 전체 저장 상태의 숨겨진 난수 실현을 전달하지 않는다. 8.6일 동안 실제 합계 비용을 비교할 때 할인율 1은 제안이며, 이벤트 간격이 서로 다르면 해당 구간 장부를 실제로 누적한다.

공개 재현 연구의 PDS 및 VFA/PFA 구현: Akkerman et al. (2025), §4 및 Appendix A.1, https://doi.org/10.1016/j.cie.2024.110747 ; https://github.com/frakkerman/dynamic_vrp_rl . 동적 정보 공개의 독립 비교 도구: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

## 2. (d) 새 증거 A — 자동차 다단계 생산망 원자료 (최우선)

### A1. Dataset of an automotive production network

**서지 및 접근**

- André Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data, V1, Dataset of an automotive production network. DOI: https://doi.org/10.17632/pr3sdy5vp3.1 ; 다운로드: https://data.mendeley.com/datasets/pr3sdy5vp3/1 .
- 관련 논문: Mathias Quetschlich, André Moetz, Boris Otto (2021), European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005 .
- 데이터 페이지 제공 파일: 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 1.01 MB. 라이선스 CC BY 4.0. 출처 및 변경 표시 조건: https://creativecommons.org/licenses/by/4.0/ . 라이선스는 데이터 페이지의 해당 판본에 적용한다. 논문이나 별도 소프트웨어까지 같은 라이선스라고 단정하지 않는다.

**규모와 필드:** 1 OEM, 4 tier-1, 2 tier-2 조직, 데이터의 물류/생산 네트워크는 12 노드와 11 arcs, 28,049개 제품 구조, 14일의 자동차 수요. 제품의 생산 노드 할당, 초기 및 최대 재고, 기간별 생산·운송 능력, 초기 흐름/공정 리드타임, BOM 정보를 제공한다. 논문은 수렴·발산 및 혼합 생산 구조를 다룬다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 . 조직 수와 네트워크 노드 수는 동일 개념이 아니다.

**무엇을 재현할 수 있는가:** 실제 산업 사례 기반의 다층 BOM, 품목 공유, 상류 생산 리드타임, 다단계 생산·운송 능력 제약이 성립하는 구조를 읽어 엔진 입력으로 변환하는 시험에 적합하다. 공개 원자료를 활용해 일정 기간 동안 물량 보존·능력 제약·BOM AND 조건을 재현하고, 서로 다른 BOM 구조에서 VFA 특징이 표현 가능한지를 시험한다. 실제 OEM의 실시간 배차 정책을 검증하는 데 필요한 차량 GPS/도크 로그, 운전자 가용시간, 30초 작지, 정지/지각 원가, 미래 난수 테이프, 정책별 기준 장부, 차량 배차 최적해: **not found**. 제품별 정확한 수량 단위와 workbook 시트별 행 수는 실제 파일을 내려받아 검증하지 않았으므로 **not found**. 원 데이터의 확인된 오류 목록도 **not found**.

**획득/변환 절차(제안):**

1. 위 DOI의 V1 파일을 내려받고 SHA-256을 기록한다. 파일을 읽을 수 있는 XLSB 파서를 버전 고정한다. 파일에서 실제 헤더·행·단위·결측치·중복 키를 점검한다. 공개 페이지에 명시된 제품 수를 BOM 관계 행 수로 잘못 사용하지 않는다.
2. BOM을 방향 있는 부모–자식 관계로 구성한다. 0/음수 계수, 단위 불일치, 중복 부품 ID, 순환, 공장 배정 누락, 초기/최대 재고 불일치를 검사하고 원본과 변환 보고서를 분리한다.
3. 각 arc의 생산/운송 리드타임과 기간별 능력을 분리한다. 차량 단위 운행표가 없는 arc를 임의의 실측 트럭 경로로 표시하지 않는다. 시간 단위가 확인되면 \(\ell^{tick}=\lceil \ell^{sec}/30\rceil\) 등의 반올림 규칙을 명시한다. 실제 단위가 다르면 먼저 초로 환산한다.
4. 기본 실험은 원 14일/일 단위 모델의 제약을 확인하고, 그 다음 8.6일 접두 구간을 새 실험으로 만든다. 기간 끝에 수요가 잘리지 않도록 due-cohort 정의와 마지막 부분 일의 처리 방식을 사전등록한다. 재고, 반제품, 진행 중 운송을 초기화 시점에 손실하지 않는다.
5. 원본 네트워크에 없는 트럭 수, 도크, 시간 분포, 비용, 작업 배치 크기는 별도 synthetic overlay 파일로 표시한다. 공개 데이터와 변환물에 원저자/DOI/CC BY 4.0/변경 내역을 유지한다.
6. 데이터의 정확한 최적 목적함수 값/실행 패키지 **not found**이므로 논문 결과를 그대로 복원했다고 주장하지 말고, 작은 연결 부분망에 독립 완전탐색 또는 정수 모델 검산을 추가한다.

이 자료는 TAKT 판이 자동차 BOM을 실제에 가까운 구조로 모사할 수 있는지 묻는 새로운 검증 기반이다. 차량 PDS-VFA의 개선율은 별개의 가설이다.

## 3. 새 증거 B — 실제 정책 코드를 실행하는 ADP 재현 패키지

### B1. Dynamic vehicle routing: reinforcement learning methods and decision formulations

Fabian Akkerman, Martijn Mes, Willem van Jaarsveld (2025, online 2024), Computers & Industrial Engineering 200, 110747. https://doi.org/10.1016/j.cie.2024.110747 . 저자 기관 공개 본문: https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf . 연구 구현: https://github.com/frakkerman/dynamic_vrp_rl .

| 항목 | 확인 내용 |
|---|---|
| 접근 | 공개 저장소, git clone --recurse-submodules https://github.com/frakkerman/dynamic_vrp_rl.git |
| 코드 라이선스 | 연구 저장소 MIT 표시. 라이선스는 해당 저장소 코드에 한정해 판단. 의존 엔진/연구 데이터 별도 확인 |
| 규모 | 차량 5대·용량 5의 비교용 사례; Amsterdam 사례 약 81 km², 기대 주문 300건/일, 차량 용량 20, 최대 100대; AS/RS 30×30, 로봇 15대, 워크스테이션 4개. 압축 바이트/실제 주소 자료 전체 크기 not found |
| 재현 | 이동/할당/혼합 결정 표현 비교; 선형 VFA(LVFA), 신경 VFA(NNVFA), 선형/신경 정책함수 근사(PFA), PPO 등; 실험 설정과 구현의 분리 |
| 검증 불가 | BOM·상류 생산·정지비용·작지 OTIF·법정 휴식·TAKT 실시간 성능 |
| 실행상 주의 | C++20 및 당시 연구 브랜치 의존. 현재 엔진 배포 방식과 논문 코드가 달라질 수 있음. 실제 빌드 실패 여부 not found |

표의 출처: https://github.com/frakkerman/dynamic_vrp_rl ; https://doi.org/10.1016/j.cie.2024.110747 ; https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf .

#### B1.1 표준 방법을 코드 검증 가능한 형태로 비교하기

논문 §4의 PDS 기반 값 근사 형태를 비용 최소화로 요약하면

$$\bar V_\theta^{linear}(s^x)=\theta^\top\phi(s^x)+b,$$
$$x^*=\arg\min_{x\in X(s)}\{c(s,x)+\gamma\bar V_\theta(s^x)\}.$$

\(\phi\)는 상태 특징, \(\theta,b\)는 학습 계수, \(\gamma\)는 할인인자다. 신경망 값 근사는 스칼라 후속 비용을 출력하는 함수로 교체한다. PFA는 값 추정과 달리 관측 상태로부터 행동 점수/정책을 직접 근사하므로 비교 대상을 구분한다. Appendix A.1의 AVI 구현은 가능한 행동 및 전이에서 생성한 데이터에 반복적인 근사 가치 갱신을 적용한다. TAKT에서 시험할 배치 AVI의 개략 목표(기호를 통일한 제안)는

$$y_j=c_j^W+\min_{a\in X(S'_j)}[c^d(S'_j,a)+\bar V_{\theta^-}(f^x(S'_j,a))],$$
$$\theta^+=\arg\min_\theta\sum_j(\bar V_\theta(S_j^x)-y_j)^2+\lambda\|\theta\|^2.$$

\(S'_j\)는 다음 결정 전 상태, \(c_j^W\)는 사이의 실제 발생 비용, \(\theta^-\)는 동결 목표모델, \(\lambda\)는 규제계수. 말기에는 후속 행동 최소화를 말기값으로 대체한다. 이는 논문 식을 문자 그대로 전사한 것이 아니라 같은 검증을 위해 비용 정의를 맞춘 구현 후보이다. 출처: https://doi.org/10.1016/j.cie.2024.110747 ; https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf .

TAKT 실험에서 순수 차량 특징과 BOM 결합 특징을 분리하면, 신경망으로 바꾸기 전에 선형 특징의 추가로 어느 정도 성능이 생기는지 확인할 수 있다. 아래 제안에서 \(R^x_a\)는 속성 그룹 \(a\)의 차량 자원수, \(G^x_{pi}\)는 품목 부족 상태 특징, \(K^x_{pk}\)는 공동 가용 특징이다.

$$\bar V_{\theta,sep}=\sum_a\theta_a R^x_a+\sum_{pi}\eta_{pi}G^x_{pi},$$
$$\bar V_{\theta,joint}=\bar V_{\theta,sep}+\sum_{pk}\beta_{pk}K^x_{pk}+\sum_g\zeta_g H^x_g.$$

\(H_g\)는 공유 부품/상류 생산/도크의 상호작용에 대한 추가 특징이다. 차량 그룹 및 시간/마감 버킷의 고정 정의가 없으면 동일 계수 비교가 성립하지 않는다. 모델의 차원과 학습 데이터/연산 예산도 함께 기록한다. 이 식은 B1의 직접 구현물이 아니라 TAKT의 ablation 제안이다.

#### B1.2 수치와 조건 — 무엇을 기준으로 비교할 수 있는가

원문 Table 6의 Amsterdam 계산 실험(비용이 낮을수록 좋음):

| 정책 | 평균 비용(논문 단위) | 평균 대기시간(논문 단위) | 차량 수(보고 통계) | myopic 대비 비용 감소율(재계산) |
|---|---:|---:|---:|---:|
| myopic | 3763 | 49 | 16 | 0% |
| PPO | 3099 | 46 | 23 | 17.6% |
| LVFA | 2953 | 32 | 24 | 21.5% |
| LPFA | 3056 | 32 | 25 | 18.8% |
| NNVFA | 2921 | 29 | 28 | 22.4% |
| NNPFA | 2886 | 29 | 27 | 23.3% |

감소율은 \(100(3763-J)/3763\)이며 원 표의 비용을 사용한 반올림이다. NNVFA의 LVFA 대비 추가 감소는 약 \(100(2953-2921)/2953=1.08\%\)로, 이 특정 사례에서 선형 VFA의 큰 효과와 신경망의 추가 효과를 구별할 수 있다. **TAKT에서 21~23% 개선된다는 의미가 아니다.** 평균 비용은 논문의 대기 패널티(지수적 형태)와 운영 차량 관련 비용이며 TAKT의 연료·임금·정지·지각 비용 구성과 다르다. 평균 대기시간의 TAKT 30초 환산은 하지 않았다. 출처: https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf (Table 6) ; https://doi.org/10.1016/j.cie.2024.110747 .

동일 연구의 Amsterdam 학습 시간은 LVFA 약 8분(1 노드), LPFA 약 4분, NNVFA 약 1시간(3 노드), NNPFA 약 9시간(3 노드), 추론은 1초 미만으로 보고된다. 부록의 연산 환경은 AMD Rome 7H12, 노드당 128코어다. 논문의 자동창고 낮은 수요 사례에서는 LVFA 27.3%, LPFA 25.3%, NNPFA 25.5%, PPO 19.1%의 개선이 보고되지만 높은 균일 수요에서는 기준 대비 유의한 개선이 없는 사례가 있다. 이는 복잡한 모델이 늘 좋은 것이 아니라는 보고다. 차량 수요·시간 간격·경로 제약·컴퓨팅 자원이 다른 TAKT에 학습시간/개선율을 직접 전이할 수 없다. 논문의 원시 실험별 seed manifest, 정확한 실시간 p95 및 TAKT 동일 하드웨어 측정: **not found**. 출처: https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf (Appendix E 및 실험 절).

#### B1.3 알려진 재현 위험 — DynaPlex의 버전 변화

연구 저장소는 당시의 DynaPlex 연구 브랜치/서브모듈을 사용한다. 현재 배포는 다음을 구분해야 한다.

- 기존 소스 보관소: https://github.com/DynaPlex/DynaPlex-legacy .
- 현재 저장소: https://github.com/DynaPlex/DynaPlex .
- 현재 문서와 Python 배포: https://dynaplex-documentation.readthedocs.io/ ; https://pypi.org/project/dynaplex/ .

현재 배포의 설명에는 연구 및 상업 이용이 가능한 별도 DynaPlex 이용 조건과 Python 패키지가 나타나지만, 현행 엔진 소스 자체가 공개된 것으로 볼 수 없다. 문서의 MIT와 엔진 이용 조건을 혼동해서는 안 된다. 보관된 구버전 엔진의 정확한 라이선스 판본 및 논문과 일치하는 서브모듈 SHA는 이번 조사에서 확인하지 못했다(**not found**). 현재 최신 pip 설치로 2025년 논문이 재현된다고 가정하지 말고, 논문 저장소의 gitlink SHA와 당시 엔진을 먼저 고정한다. 저장소 이동으로 구형 URL 또는 서브모듈 가져오기가 실패할 가능성은 검증 항목이며 실제 실패가 확인된 것은 아니다.

실행 가능 여부, 테스트 통과, 의존 라이선스 검토 후에만 코드를 이식한다. 소스가 열람 가능하더라도 종속 엔진·데이터의 권리가 자동 이전되는 것은 아니다.

### B2. 차량 남은 여력의 가치 — DVRP with stochastic requests

Jian Zhang, Kelin Luo, Alexandre M. Florio, Tom Van Woensel (2023), European Journal of Operational Research 306(2), 596–614. https://doi.org/10.1016/j.ejor.2022.07.015 ; 저자 공개 원고(2022): https://arxiv.org/abs/2202.12983 . 공개 재현 저장소: https://github.com/amflorio/dvrp-stochastic-requests .

**획득:** 저장소 README에서 in/, reqs/, offline_plans/, results/, src/ 등 입력, 요청, 오프라인 계획, 결과, C++ 구현을 확인할 수 있다. MIT 코드 라이선스 표시. Boost 및 IBM CPLEX가 필요한 Makefile을 각 환경에 맞춰 조정한다. CPLEX의 학술 무료 접근 조건은 README에서 안내하지만 일반 상업 이용의 무제한 권한을 의미하지 않는다. 지도 데이터의 별도 권리, 전체 데이터 바이트 크기, 학술 조건 외 재배포 권한: **not found**. 출처: https://github.com/amflorio/dvrp-stochastic-requests .

**문제 크기 및 분포:** Vienna 그래프 16,080 노드, 36,424 arc, 일정 속력 20 km/h, 600분 운영, 차량 2~20대. 요청 도착률 \(\lambda\in\{0.2,0.4,0.8,1.5\}\)건/분이면 600분 동안 동적 기대 요청은 120~900건이다. UTI(균일·시간 불변), CTI(집중·시간 불변), CTD(집중·시간 변동)를 비교한다. 서비스시간은 평균 10분, 표준편차 150초의 모사 분포를 사용한다. 가장 큰 일부 실험은 원고 표의 단일 trajectory 조건에 주의한다. 출처: https://arxiv.org/abs/2202.12983 ; https://doi.org/10.1016/j.ejor.2022.07.015 .

**정책의 재사용 가치:** 요청을 하나 더 받는 현재 보상과 이후 차량 여력 손실을 비교한다. 논문의 potential-based policy는 잔여 자원을 미래 수요 시나리오의 배정 가능량으로 근사한다. 간략화한 다중 배낭 모형(설명용, 실제 논문의 모든 경로 제약 및 계수와 동일하지 않음):

$$\Phi^\omega(s)=\max_z \sum_{v,j} z_{vj}^\omega,$$
$$\sum_j a_{vj}^\omega z_{vj}^\omega\le L_v(s),\qquad
\sum_v z_{vj}^\omega\le1,\qquad 0\le z_{vj}^\omega\le1.$$
$$\hat\Phi(s)=M^{-1}\sum_{\omega=1}^M\Phi^\omega(s).$$

\(L_v\)는 차량별 남은 시간/여력, \(a_{vj}^\omega\)는 시나리오 \(\omega\)의 요청을 담당할 때 사용하는 여력, \(z\)는 배정 여부의 완화 변수, \(M\)은 표본 시나리오 수다. 보상형 문제에서 현재 요청 수락을 비교하는 개념적 식은 \(1+\hat\Phi(s^{accept})\ge\hat\Phi(s^{reject})\)이다. 논문은 독립 차량별 근사에서 같은 미래 요청이 여러 차량의 잠재량에 중복될 수 있는 문제 및 보정/근사 정책을 비교한다. 출처: https://arxiv.org/abs/2202.12983 (§4, §6) ; https://doi.org/10.1016/j.ejor.2022.07.015 .

TAKT에서는 이 아이디어를 '작지를 수락할지 거절할지'에 직접 쓰지 않는다. 이미 요구되는 부품은 단순 거절할 수 없기 때문이다. 대신 같은 미래 조립 수요를 차량 또는 부품별로 중복 평가하지 않는 결합 점수의 비교 모델로 사용한다.

**재현 가능한 README 예:** src에서 실행 파일을 빌드한 후 다음의 명령과 제공 입력을 이용한다.

~~~sh
./dvrpsr 21 V-0.4-UTI-5-50 ../reqs/V-0.4-UTI.1.req ../offline_plans/V-0.4-UTI-5.pb.op
~~~

README 예시 결과: 정적 요청 42건, 동적 요청 228건 중 135건 수락, 93건 거절, 수락률 135/228 = 0.592105; 평균 결정시간 0.872298초, 최대 2.067초. 이 값은 재현 시 확인할 비교 기준이지 직접 실행한 결과가 아니다. 원본 README 출처: https://github.com/amflorio/dvrp-stochastic-requests .

**논문의 수치와 한계:** 공개 원고 Table 5에 보고된 해당 소규모 조건(도착률 0.2/0.4, 차량 2/3/5의 표 내 비교)의 PbP 수락량 상대 개선 17.7~42.4%, 평균 27.1%; 간략 S-PbP 평균 23.9%. Table 6에서 PbP의 최대 결정시간 사례 0.6~2.4초, rollout 최대 34.5초 사례. 더 큰 실험에서 표본 50개 PbP는 요청당 최대 약 150초가 보고되어, 작은 사례의 연산시간을 전체 판의 시간 보장으로 볼 수 없다. 오프라인 potential-based 계획의 변경 효과는 동적 수락 정책 변경 효과와 별개다. 원문 조건·비교 상대를 유지해서 해석해야 한다. 출처: https://arxiv.org/abs/2202.12983 ; https://doi.org/10.1016/j.ejor.2022.07.015 .

이 패키지는 동적 요청의 미래 가치 및 다차량 경합을 재현할 수 있다. 조립의 필수 공동 도착·작지 지각 원가·공장 생산은 검증하지 않는다. 정확한 코드 결함 목록, 반복실험 seed 수와 모든 결과의 원시 난수 로그는 **not found**. 위 중복 잠재량은 문헌에서 다루는 근사 구조의 한계이지 저장소 소프트웨어 버그를 단정하는 것이 아니다.

### B3. 추가 후보 — 온라인 주문 묶음과 가용 차량의 재현 자료

Arash Dehghan, Mucahit Cevik, Merve Bodur (2026, online), IISE Transactions. https://doi.org/10.1080/24725854.2026.2640217 ; https://www.tandfonline.com/doi/full/10.1080/24725854.2026.2640217 . 저자 제공 코드 및 데이터 폴더 링크: https://drive.google.com/drive/folders/1bnOek5vpGd6WV1KOYNplp62lQHAqydzC?usp=sharing .

관련 본문은 주문 묶음/배송자 할당과 대기 정보를 고려하는 ADP 계열 비교에 활용할 수 있다. 공개 페이지에 보충 재현 자료(61.3 KB 보고서, 3.1 MB supplement 표시), Python 3.6.13, PyTorch 및 CPLEX 12.10 환경에 관한 설명이 있다. Brooklyn 수요 사례의 평균 요청 수 1363.30±6.97, 가장 좋은 정책 약 817건/일이라는 논문 결과는 주문 처리량 문맥이다. 정확한 파일 내려받기, 데이터·코드 라이선스, 전체 파일 크기, 실행 가능 여부, ± 통계량의 상세 정의: **not found**(이번 조사에서 폴더 직접 확인 불가). 이 때문에 우선 재현 패키지 B1/B2와 동일한 가용성 등급으로 올리지 않는다. 즉시 배송이라는 낙관적 비교 가정 및 적재/픽업 지연 관련 한계가 있으며, 실제 여러 부품이 동시에 있어야 하는 조립 배치의 성과율을 검증하지 않는다. 출처: 위 논문 URL. 확실한 배포 권한과 실제 실행파일을 확인하기 전에는 참고 후보로만 둔다.

## 4. 새 증거 C — 외표본 경쟁 및 정확한 제약 검사

### C1. EURO Meets NeurIPS 2022 Vehicle Routing Competition

공식 대회: https://euro-neurips-vrp-2022.challenges.ortec.com/ ; 공식 안내 및 결과: https://ortec.github.io/euro-neurips-vrp-2022/ ; quickstart 및 평가 컨트롤러: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

- 코드: MIT. 인스턴스 데이터: CC BY-NC 4.0(https://creativecommons.org/licenses/by-nc/4.0/). 데이터의 비상업 조건을 상용 시뮬레이터 프로젝트가 무조건 충족한다고 가정하지 않는다. 상용 적용/재배포 전 별도 허가 필요 여부를 검토한다.
- 인스턴스: 실제 기반 비대칭 도로 소요시간 행렬, 수요·서비스시간·시간창, 약 200~1,000 고객 규모. 동적 변형은 시간 epoch마다 새 주문이 알려지며 마지막 epoch의 must-go 주문을 처리해야 한다. 이미 출발한 경로를 다시 수정하는 것은 이 문제의 허용 행동이 아니다. 전체 숨은 시험 인스턴스 수/바이트 및 최종 데이터 원본의 추가 권한: **not found**.
- 대회 목표는 운송 소요시간의 합을 최소화하는 것. 지각·미완료 주문을 정지 비용으로 평가하는 TAKT 목적과 다르다. 이 대회는 PDS-VFA만을 겨루는 대회도 아니다.

출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; 관련 저자 페이지 https://batyleo.github.io/publications/ . 직접 공식 사이트의 일부 요청은 오류가 있어 저장소와 공개 검색 결과로 확인하였다.

공식 quickstart README의 실행 구조를 따른 예(실행 결과 미확인):

~~~sh
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
cd euro-neurips-vrp-2022-quickstart
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

Python 3.8 이상 및 C++ 빌드 환경을 사용하는 공식 baseline HGS를 기준으로, static/dynamic 변형과 epoch 시간 제한을 검증할 수 있다. 파일명은 제공 예제이며 현재 체크아웃에 존재하는지 먼저 확인한다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

공개 순위 결과에서 dynamic Kleopatra 348831.6, OptiML 359270.1이 보고되었다(낮을수록 좋음). 이 둘의 상대 격차는 \(100(359270.1/348831.6-1)\approx2.99\%\). 대회 합산 점수의 비교이며 TAKT 한 판 비용 또는 동일 seed paired 효과가 아니다. static의 순위와 혼용하지 않는다. 원시 시험 인스턴스별 점수/독립적인 신뢰구간: **not found**. 출처: https://ortec.github.io/euro-neurips-vrp-2022/ .

관련 논문: Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer (2024), Transportation Science 58(4), 708–725, https://doi.org/10.1287/trsc.2023.0107 . 이 논문의 구조적 학습은 PDS-VFA 그 자체와 동일하지 않으므로 강력한 외부 비교 정책으로만 사용한다. OptiML 대회 코드 https://github.com/N-Wouda/Euro-NeurIPS-2022 는 2022-12-07 보관 처리된 저장소로, benchmark_dynamic.py 및 미래 시나리오 표본을 활용하는 접근을 포함한다. 해당 저장소 LICENSE.md는 https://github.com/N-Wouda/Euro-NeurIPS-2022/blob/main/LICENSE.md 에 있으나 이번 조사에서 정확한 라이선스 유형을 확정하지 못했다(**not found**). 원대회의 비상업 데이터 조건은 별도 유지된다. 버전 및 서브모듈이 오래된 재현 패키지의 현재 빌드 가능 여부는 미검증.

**우리 시스템에 대한 기여:** controller가 공개한 현재 epoch 상태만 정책이 읽고, 실행된 행동은 외부 checker가 검증하도록 하며, 최종 숨은 인스턴스를 정책 학습에서 분리하는 운영 규격을 차용한다. 데이터 사용 권한 문제 때문에 코드 아이디어/평가기 인터페이스만 독립 구현해도 가치가 있다. 본 자료에는 BOM, 정지 비용, upstream 생산, 작지 종료 장부가 없으므로 ADP의 조립 효과를 검증할 수 없다.

### C2. DIMACS VRP Implementation Challenge — Inventory Routing

공식 문제 규격, 인스턴스와 해 및 checker 배포: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

이미 일반 보고서에서 소개한 Coelho IRP 데이터의 반복이 아니라, 이번에는 **대회 규격·정답 검증기·인스턴스 결함과 재현 규칙**을 별도로 다룬다.

| 항목 | 내용 |
|---|---|
| 규모 | small 800개, large 240개, 총 1,040개 명목 인스턴스. small 3/6기간, large 6기간 |
| 획득 | 공식 페이지 small/large zip 및 best-known solutions 표, Stephan Beyer의 Python checker |
| 라이선스 | 공개 다운로드 가능; 데이터와 checker 각각의 명시적 재사용 라이선스 not found |
| 명확한 결함 | small의 Sabs5n5_5_L6 및 Sabs5n5_5_H6는 대회 페이지에 infeasible이라고 명시됨 |
| 완전성 | 제공 BKS 표는 small 600/800과 large 240개를 포함; 일부 6기간·30노드 초과 small 해가 누락됨 |
| 재현 주의 | 거리 반올림과 차량 용량 입력 해석을 원 Coelho 인스턴스와 혼동하지 않는다. BKS는 증명된 최적해와 다르다 |
| 평가 환경 | single thread와 PassMark에 따른 시간 보정 등 대회 규칙을 따른다. TAKT의 실제 latency는 별도 측정 |
| 확인 불가 | 압축 파일 실제 바이트 크기, 현재 checker 버그 목록, 전체 인스턴스별 최적성 증명 not found |

출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing . 일부 직접 열기 오류가 있어 공식 검색 결과에 포함된 규격과 배포 안내를 확인했다. 실제 zip/checker 실행 미실시.

**정확한 재고·경로 검산(단일 품목):** \(q_{it}\)는 기간 \(t\)에 고객 \(i\)로 배송한 수량, \(r_{it}\)는 소비량, \(I_{it}\)는 기간 말 재고, \(U_i\)는 상한으로 두면

$$I_{it}=I_{i,t-1}+q_{it}-r_{it},\quad I_{it}\ge0,\quad I_{i,t-1}+q_{it}\le U_i.$$

공급지 \(0\)의 외생 공급량을 \(r_{0t}\)로 정의하면

$$I_{0t}=I_{0,t-1}+r_{0t}-\sum_i q_{it}.$$

거리 규칙의 정수 반올림은 \(d_{ij}=\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\rfloor\). \(x_i,y_i\)는 좌표다. 경로 집합 \(\mathcal R_t\)에서 각 차량은 허브로 돌아오고, \(Q\)는 차량 용량, 각 고객은 한 기간에 최대 한 번 방문하는 규칙을 적용한다. 목적은 기간별 재고 보유비와 경로 거리 비용의 합이다. 웹 문장 일부의 \(q\) 소비/배송 표기 불일치를 그대로 복제하지 말고 물량 보존 식·원 규격·checker로 대조한다. 출처: 위 DIMACS 공식 URL.

TAKT에 적용할 때는 한 품목, 고정 기간, 결정론 수요, 하드 no-stockout, 차량 복귀, 동일 용량 등 대회의 조건을 의도적으로 강제한 별도 검산 판을 만들어야 한다. 해당 조건을 해제하고 기존 BKS와 바로 비교하면 다른 문제를 평가한 것이다. 특히 대회에는 품절 허용 및 자재 부족 정지비용이 없기 때문에 상보성 VFA의 증거로 보지 않는다.

**후속 연구 및 수치:** Skålnes, Vadseth, Andersson, Stålhane (2023), Computers & Operations Research 159, 106353, https://doi.org/10.1016/j.cor.2023.106353 ; https://www.sciencedirect.com/science/article/pii/S0305054823002174 . 대회 계열의 878개 비교 사례 중 741개 BKS를 찾았다는 보고가 있다. 이 분모는 위 명목 1,040개 전체와 다르므로 합치지 않는다. 전수 최적성 증명 여부와 개별 최적값은 원자료 확인 전 **not found**로 둔다.

Skålnes, Ben Ahmed, Hvattum, Stålhane (2024), European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 는 270개 신규 인스턴스, 10~200 고객, 최대 12기간, 비정상적 수요 및 보다 현실적인 능력·비용에 대한 benchmark를 보고한다. 즉시 사용할 수 있는 직접 데이터 URL 및 라이선스는 **not found**이므로 수치만 보고된 추가 후보로 분류한다. 기존 deterministic single-product benchmark보다 복잡한 수요 모형의 필요성을 보여 주지만 BOM 동시 충족은 여전히 별도 시험 대상이다.

## 5. 새 증거 D — 독립 BOM·재고 전이 검산 코드

### D1. Stockpyl: multi-product supply chain simulation

Lawrence V. Snyder (2023), INFORMS TutORials in Operations Research, 156–197, https://doi.org/10.1287/educ.2023.0256 . 코드 및 라이선스(MIT): https://github.com/LarrySnyder/stockpyl . 패키지 및 문서: https://stockpyl.readthedocs.io/en/latest/ ; 인스턴스 API: https://stockpyl.readthedocs.io/en/latest/api/other/instances.html .

다품목 예제: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html . 시뮬레이션 API: https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html .

**획득:** pip install stockpyl 또는 저장소 내려받기 후 버전 고정. 문서·소스·테스트·예제 인스턴스 사용. 전체 코드/데이터 압축 크기: **not found**. 문서 예제는 2노드, 3품목, 10기간, BOM 관계를 설정한 뒤 seed 17로 실행하는 소형 예시다. set_bill_of_materials와 simulation(network, num_periods=10, rand_seed=17) 같은 문서 API를 제공하며, step의 order_quantity_override를 이용한 주문량 변경 경로도 있다. 출처: 위 API 및 다품목 튜토리얼 URL.

**검산할 물리량(단순화한 물량 보존식):**

$$I_{pi,t+1}=I_{pi,t}+A_{pi,t}-D_{pi,t}-\sum_k b_{ki}Y_{pk,t}.$$

\(A\)는 실제 입고, \(D\)는 기타 출고/소비, \(Y\)는 생산에 들어간 제품수 또는 배치수이며 \(b\)의 단위와 일치해야 한다. 실제 소요/입고/출고 시각의 순서가 같은 경우에만 양 엔진을 비교한다. 재고뿐 아니라 raw material(RM), pending finished goods(PFG), 출하, 보유비, backorder 등 문서 출력에서 비교 가능한 필드를 활용한다. 위 수식은 보존 검산용이지 Stockpyl 내부 구현 전부의 명세가 아니다.

**중요한 차이(실제 관측된 문서 사례):** 다품목 튜토리얼 출력에는 RM 및 생산량이 1.6667 등 분수로 나타나는 예가 있다. 따라서 정수 배치를 강제하는 TAKT와 한 치도 차이 없는 정답 oracle이라고 부를 수 없다. BOM이 제품에 설정되는 구조, 암묵적 dummy BOM 계수 1의 처리, 외부 공급을 명시하는 방식, 순환이 없는 네트워크를 요구하는 API 및 period별 사건 순서를 확인해야 한다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html .

**검증 가능한 것과 불가능한 것:** 여러 품목/공정 재고의 소비·생산·주문 리드타임을 독립 구현과 대조할 수 있다. 분수 생산 조건을 허용하는 검산 판 또는 모든 수량이 정수로 맞는 결정론 사례에서만 수치 일치를 요구한다. 문서의 분수량을 임의 반올림하여 오류를 은폐하지 않는다. 차량 경로, 도크, 운전자 휴식, 시작 불가 틱 비용, 종료 지각비용, 실제 ADP 차량 정책은 모델 범위 밖이다. 확인된 프로그램 버그 목록은 **not found**.

이 도구의 역할은 예측 성과 측정이 아니라 BOM·재고 전이 구현 자체의 독립적 검사다. A1의 실제 복잡한 BOM 입력을 처리하기 전 D1의 최소 케이스부터 통과시키는 것이 제안 순서다.

## 6. 새 증거 E — 확률적 운송시간의 분포 변화 검증

### E1. SVRPBench, NeurIPS 2025 Datasets and Benchmarks

Ahmed Heakl, Yahia Salaheldin Shaaban, Salem Lahlou, Martin Takac, Zangir Iklassov (2025), NeurIPS 2025 Datasets and Benchmarks Track. 공식 proceedings 저자 순서를 사용했다. https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; 공개 원고 https://arxiv.org/abs/2505.21887 .

- 데이터: https://huggingface.co/datasets/MBZUAI/svrp-bench , MIT 표시. viewer의 test split 560 rows, 56개 subset 이름, 고객 규모 10~1,000, single/multi 차량 및 CVRP/TWCVRP 계열. 행은 인스턴스 레코드로, 차량 운행 이벤트 한 건이라는 뜻이 아니다.
- 코드: https://github.com/yehias21/svrpbench ; MIT 파일 https://github.com/yehias21/svrpbench/blob/main/LICENSE . 저장소가 fork 표기를 가진 경우 원 upstream과 판본을 확인한 뒤 고정한다.
- 예제 획득: Python datasets의 load_dataset("MBZUAI/svrp-bench", split="test"). 실제 파일 및 revision을 내려받아 shape, 배열 타입, seed, 서브셋 구성을 검사한다.
- 데이터 카드의 size category 10K<n<100K 표기와 viewer의 test 560 rows는 계수 기준이 다르거나 메타데이터가 일치하지 않는다. 이번 조사에서 정확한 기준의 차이는 **not found**. 다운로드 후 실제 row 수와 각 row의 배열 길이, 전체 바이트를 별도 기록한다.

논문은 시간에 따라 달라지는 교통 혼잡과 확률적 이동시간, 로그정규형 지연 및 사고를 이용한 평가를 제공한다. 저자는 학습 기반 POMO/AM 등의 정책이 분포 변화에서 20% 이상 성능 저하하는 사례를 보고한다. 이는 논문의 VRP 기준 평가량에 대한 결과로 TAKT OTIF의 20%p 저하라고 해석할 수 없다. 해당 초록만으로 각 모델·서브셋별 정확한 분모와 신뢰구간을 확정할 수 없는 부분은 **not found**. 출처: https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/abs/2505.21887 ; https://huggingface.co/datasets/MBZUAI/svrp-bench .

**TAKT 적용(제안):** 차량 ETA 분포의 shift에 대한 외부 스트레스 입력을 만든다. 예를 들어 학습 때 쓰지 않은 혼잡 유형·사고 유형을 test로만 사용하며, 시간창 및 수요 인스턴스를 차량 상태로 옮길 때 원시 단위를 기록한다. 실제 도로·차량 클래스가 다르면 단위 변환 및 분포 생성 가정을 따로 표시한다. 이 데이터의 확률적 이동은 실측 OEM 트럭 GPS가 아니며, 부품 공동 가용성, 생산·도크·법규 및 장부 단가를 제공하지 않는다. 공식 test split을 보고 학습/규제/ETA 버킷을 튜닝하면 외표본 주장이 무효다. 실제 코드 결함, 압축 크기 및 OEM 조건과의 캘리브레이션 자료: **not found**.

## 7. (c) 재사용 우선순위·수치의 전이 조건·부정적 증거

| 자료 | 확인된 규모 또는 성과 범위 | 성과 분모와 유효 조건 | TAKT로 이전 가능한 것 | 금지할 외삽 |
|---|---|---|---|---|
| A1 자동차 BOM | 28,049 제품 구조, 12 nodes/11 arcs, 14일 | 네트워크 및 데이터 크기, 정책 개선율 아님 | BOM, 리드타임, 재고·능력 변환 | 실제 OEM 실시간 정책 성능 |
| B1 VFA/PFA | Amsterdam myopic 대비 LVFA 21.5%, NNVFA 22.4%, NNPFA 23.3% | 원 표 비용의 상대 감소. 차량수와 대기패널티가 다름 | 동일 문제에서 모델 복잡성별 비교 설계 | 동일 개선율, 30초 실시간 보증 |
| B2 stochastic requests | PbP 17.7–42.4% 특정 표 조건, 작은 경우 0.6–2.4초 최대 결정시간, 큰 경우 최대 약 150초 | 수락 요청량과 논문 환경의 시간 | 차량 여력 가치, 시간 예산, 중복 가치 검사 | 작지 OTIF/정지비 감소율 |
| C1 대회 | 200~1,000 고객, 공개 dynamic 두 팀 간 약 2.99% 차이 | 대회 소요시간 합산 비교 | 정보 공개 controller 및 숨은 평가 | 산업 비용 비교 |
| C2 IRP | small 800, large 240; 일부 명시적 infeasible 및 BKS 누락 | 고정 단일 품목, 품절 금지, 결정론 | hard constraint/경로 checker | 다품목의 정확 최적 가치 |
| D1 Stockpyl | 문서 2노드/3품목/10기간 예제 | 연속/분수 생산·기간 모델 | 재고 전이 회귀 시험 | 실제 정수 배치 완료/정지 정확도 |
| E1 SVRPBench | 560 test rows; 10–1,000 고객, 저자 20%+ shift 저하 보고 | 확률 VRP의 논문 지표 | ETA 외삽 스트레스 | 공장망 정시율 저하 폭 |

각 행의 출처: A1 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; B1 https://research.tue.nl/files/351367438/1-s2.0-S0360835224008696-main.pdf ; B2 https://arxiv.org/abs/2202.12983 ; C1 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; C2 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; D1 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html ; E1 https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://arxiv.org/abs/2505.21887 .

**확립된 사실:** 문제 정의와 데이터 스키마가 다른 자료에서 목적함수 수치를 직접 비교할 수 없다. 같은 평가량/분모/제약/정보 공개 조건을 정해야 한다. 이 보고서의 정확한 수치 계산은 제시한 원문 표의 산술 또는 명시된 합성 모델에서 나온 것이다.

**보고된 부정적 결과와 구조적 결함:** B1의 높은 균일 수요에서는 일부 학습 정책의 기준 대비 유의한 효과가 없었고, B2는 큰 문제에서 결정시간이 크게 늘어난다. C2의 infeasible 인스턴스와 누락 BKS는 실제 대회 페이지에 명시된 자료 결함이다. D1의 분수 생산 및 E1의 데이터 카드 계수 차이는 모델/메타데이터 제약이다. 원래 구현의 코드 결함이라고 단정하지 않는다. 위 자료 URL 참조.

**공통 관행/제안:** 위 자료에서 학습 시간을 별도 기록하고 비교 후보·예산·테스트 세트를 동결하는 방식을 가져오되, 특정 도구의 기본 가중치나 하이퍼파라미터를 TAKT의 최적값으로 간주하지 않는다.

**직접 미검증:** TAKT에 필요한 적정 VFA 특징 차원, 최적 학습률, 결정 시간 한도, 필요한 시드 수, 실제 개선율, OEM별 원가·ETA 상관관계·동일 실현 자료: **not found**. 숫자를 타 분야의 개선율로 추정하지 않는다.

## 8. (e) 재현 가능한 정확 반증 시험 — 두 부품의 확률적 공동 가용성

다음은 공개 자료에서 발견한 벤치마크가 아니라, 위 재사용 자료들이 모두 직접 검증하지 못하는 상보성 문제를 **분리하여 새로 제안한 완전 명세 합성 벤치마크**다. 계산값은 가정 아래에서 정확한 기대 비용이며 시뮬레이터의 실측이 아니다. B1의 PDS/VFA 표현, B2의 결합 차량 가치, A1/D1의 BOM 구조를 각각 참조한 시험이다. https://doi.org/10.1016/j.cie.2024.110747 ; https://arxiv.org/abs/2202.12983 ; https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html .

### 8.1 작은 확률 모형의 전체 규격

- 30초 틱, \(t=0\)에 유일한 배차 결정; \(t=1,2\)가 생산/정지 평가 틱; \(H=3\)에서 종료.
- 조립 작지 한 건, 수량 1, due tick 2, 생산에 A와 B 각 1개 필요. 초기 목적지 재고 A=0, B=0. t=1부터 조립 수요가 있다.
- 차량 2대는 각 부품 1개를 운송할 수 있다. 행동 \(\varnothing,A,B,AB\) 네 가지. 운송 하나당 비용 2, 출발 확정 시 한 번 계상.
- 운송을 선택한 부품은 t=1에 확률적으로 도착한다. 도착에 실패하면 종료까지 공급되지 않는다. 초기 시험에는 각 성공확률 \(p=0.8\), 독립. 확률 실현은 t=0의 정책에게 숨긴다.
- 두 부품 모두 t=1에 실제 도착하면 t=1에 생산을 시작해 t=2에 종료한다. 하나라도 없으면 t=1,2마다 정지 비용 10, 작지는 H=3까지 열린다. 다른 수요/비용은 0. 지각률은 3 비용단위/(개·틱)으로 정한다.
- 따라서 성공 시 정지·지각 0, OTIF=1. 실패 시 정지 20, 원 장부의 종료 지각 0, OTIF=0. 누적 미결 지각 진단값은 \(3(3-2)=3\). 모델을 단순화하기 위해 후속 배차 기회는 없다.

여기서 \(s^x\)는 선택된 차량의 예약 상태와 예정량이며 실제 도착 여부는 아직 없다. 같은 \(S_t\)에 대해 행동별 \(s^x\)를 만들고, 확률 실현을 모두 열거하여 정확한 \(J(x)=\mathbb E[\text{총비용}\mid x]\)를 계산한다.

### 8.2 기대 비용 정답 및 상보성의 증분

\(P_{11}\)은 A와 B가 둘 다 t=1에 도착할 조건부 확률이다. 독립 가정에서 \(P_{11}=p_Ap_B=0.64\). 선택하지 않은 부품은 도착할 수 없다.

$$J_{\mathrm{raw}}(AB)=4+20(1-P_{11}),\quad J_{\mathrm{raw}}(A)=J_{\mathrm{raw}}(B)=22,\quad J_{\mathrm{raw}}(\varnothing)=20.$$

종료 열린 작지의 관측된 누적 지각을 더한 진단값은

$$J^*(AB)=4+23(1-P_{11}),\quad J^*(A)=J^*(B)=25,\quad J^*(\varnothing)=23.$$

| 행동 | 기대 원 비용 | 기대 보정 비용 | 기대 OTIF |
|---|---:|---:|---:|
| 보류 | 20 | 23 | 0 |
| A | 22 | 25 | 0 |
| B | 22 | 25 | 0 |
| AB | 11.2 | 12.28 | 0.64 |

원 장부 기준 결합 상호작용은

$$\Delta_{AB}=J(AB)-J(A)-J(B)+J(\varnothing)=-12.8.$$

비용 최소화에서 이 음의 값은 두 행동을 합친 효과가 각각의 비용 변화의 합보다 좋다는 의미다. 보정 장부에서는 \(-14.72\). 선형 독립 항만 \(J(a,b)=\theta_0+\theta_Aa+\theta_Bb\)로 표현하면 이 이중차분은 항상 0이다(대수적 증명). 공동 행동을 우연히 선택할 수는 있어도 네 행동의 정확한 비용과 결합효과를 모두 재현할 수 없다. \(\theta_{AB}ab\)를 추가하면 이 4점 표를 표현할 수 있다. 이는 하나의 반례에서의 표현력 비교이지 모든 고차 BOM의 충분조건은 아니다.

### 8.3 미학습 확률 조건 및 결정 역전

훈련/개발에서는 독립 \(p=0.8\)의 사례와 단일 부품 사전 재고 사례를 사용하고, 다음 정확 케이스를 코드와 모델 선택이 동결될 때까지 숨긴다.

| 미학습 케이스 | A/B 각각의 주변 성공확률 | 공동 성공확률 \(P_{11}\) | 기대 원 비용 AB | 기대 보정 비용 AB | 정확한 결정 |
|---|---|---:|---:|---:|---|
| 공통 성공/실패(완전 양의 상관) | 0.8, 0.8 | 0.8 | 8 | 8.6 | AB |
| 가능한 음의 상관 | 0.8, 0.8 | 0.6 | 12 | 13.2 | AB |
| 독립 저신뢰 공급 | 0.2, 0.2 | 0.04 | 23.2 | 26.08 | 보류 |
| 독립 기준(검산용) | 0.8, 0.8 | 0.64 | 11.2 | 12.28 | AB |

음의 상관은 \(P(11)=0.6,P(10)=0.2,P(01)=0.2,P(00)=0\)으로 명시한다. 양의 상관은 \(P(11)=0.8,P(00)=0.2\). 독립 저신뢰에서 양 장부 모두 보류가 최소 비용이며, 항상 모든 부족품을 보내는 규칙이 정확한 최적 정책이 아님을 보여 준다. 보류보다 AB가 원 장부 기준 유리하려면 \(4<20P_{11}\), 즉 \(P_{11}>0.2\); 보정 장부 기준 \(P_{11}>4/23\). 두 기준 모두 고정 비용과 확률의 인과 구조가 주어진 경우에만 성립한다. 주변확률이 같은 두 상관 사례에서 예상 장부가 다르므로 ETA 평균만 기록하는 모델의 검증 한계도 나타난다.

추가로 B가 처음부터 재고에 있는 사례를 분리한다. 이때 A만 운송하면 성공률 \(p_A\)로 배치를 시작하므로 독립 품목 가치가 원 사례와 달라져야 한다. 고정된 독립 부품 계수가 두 상태에서 동일한 값이라면, 그 모델의 관측 특징 또는 표현력이 부족한 것이다. 실제 TAKT에서 다른 생산이 재고를 소비하거나 차량 여력이 경합하면 더 복잡한 값이 필요하다.

### 8.4 실행/검사 및 합격 정의

정확한 작은 모델에서 모든 확률 실현을 열거하여 행동별 값과 실제 롤아웃의 장부를 대조한다. 아래 의사코드는 독립 검산용이다.

~~~text
for case in exact_cases:
    for action in [hold, A, B, AB]:
        expected_raw = 0
        expected_corrected = 0
        expected_otif = 0
        for realization, probability in case.arrival_distribution:
            simulate(action, realization)
            expected_raw += probability * raw_ledger
            expected_corrected += probability * corrected_ledger
            expected_otif += probability * otif
        assert compared_to_analytic_values
    assert no_unobserved_realization_in_policy_inputs
    compare chosen_action, predicted_value, exact_regret
~~~

\(regret=J(x_{\rm chosen})-\min_xJ(x)\), 단위는 비용/실행. 정확 계산에서 허용 수치 오차 예시 \(10^{-9}\)는 부동소수점 검산용 제안이다. 학습 근사의 예측 오차를 같은 임계값으로 요구하지 않는다. 학습 모델의 정확 케이스 선택 오답, 결합 차분 방향의 오류, held-out 확률 조건에서 결정 역전을 놓친 경우는 해당 모델의 기작 실패로 기록한다. 실제 엔진이 대수 정답 자체를 못 맞추면 학습 모델을 비교하기 전 평가기부터 수정한다. 학습할 때 미학습 케이스 실현값을 미리 주는 것은 금지한다. 행동 선택의 오라클은 확률 분포를 알 수 있지만 숨은 실현값은 모른다.

## 9. TAKT 실험 재현 패키지의 제안 명세

기존 일반 보고서의 실험 팔/held-out 계약을 변경하지 않고, 이 보고서는 공개 데이터로 검증할 계층과 **재현 패키지의 실제 파일 구조·검사 규칙**을 추가한다. 시드·임계값은 사전등록 예시이며 승인된 정책이 아니다.

### 9.1 외부 데이터와 내부 판을 분리한 실험 사다리

| 단계 | 입력 | 기준/비교 | 결과 |
|---|---|---|---|
| L0 | §8 정확 확률 합성판 | 4행동 전수열거, 독립 값 vs 결합 값 | 장부와 공동효과 정답, regret |
| L1 | D1 다품목 예제, A1에서 추출한 소형 BOM | 같은 사건 순서의 독립 재고 계산 | 물량 보존·배치 가능량·초기/최종 재고 |
| L2 | C2 규격을 충족하는 한 품목 검산판 | 제공 checker, BKS/증명된 작은 최적값 | 거리 반올림, 용량, 재고 제약 |
| L3 | B1 및 B2의 제공 인스턴스 | 공개 baseline 및 논문 설정 | VFA/PFA 성과·추론 시간·재현 편차 |
| L4 | C1 평가 프로토콜, E1 미학습 test split | 동결 기준 정책, 시간 제한 | 정보 누출 및 ETA 분포 변화에 대한 실패율 |
| L5 | A1 자동차 BOM의 14일 원 모델 및 합성 차량 overlay | 동일 overlay의 정책 팔 | 상류·조립·차량 동시 연결 |
| L6 | TAKT 원 판 | 현재 기준판, rollout, 분리 VFA, 결합 VFA | 실제 장부·정시율·제약·성능 |

C1 데이터의 비상업 조건 및 C2 재사용 권한 미확인 때문에 L2/L4에 원자료를 배포하기 전 권리를 확인한다. 권리가 부족하면 공개 규격에 맞춘 독립 생성 인스턴스로 별도 표기하여 검사할 수 있으나 '공개 대회 원 데이터 재현'이라고 표시하지 않는다. A1과 E1 등 외부 파일에는 원본/변환 출처를 남긴다. 외부 코드와 내부 TypeScript 엔진을 강제로 결합할 필요 없이 검산 결과와 입력 계약으로 연결할 수 있다.

### 9.2 실제로 필요한 manifest 및 재현 산출물

아래는 구현 제안이며 이번 GitHub 커밋에서 실제로 생성하는 파일 목록이 아니다.

~~~text
Q116-bench/
  assets.lock.json
  licenses/
  transformations/
  schemas/
  exact-cases/
  reference-outputs/
  manifests/train.json
  manifests/dev.json
  manifests/test-sealed.json
  config/ledger-contract.json
  config/policy-arms.json
  runs/<board>/<seed>/<arm>/
  report/paired-differences.csv
  report/replay-audit.json
~~~

assets.lock.json에는 URL, 논문 DOI, 저장소 commit, 데이터 revision, 원본 SHA-256, byte size, 라이선스 ID와 텍스트 링크, 획득 날짜, 파일 목록, 사용 제한을 기록한다. 다운로드하지 않은 자료의 hash/bytes/SHA는 **not found**로 표시하고 임의 값을 채우지 않는다. 재현 시 다음 원칙을 따른다.

1. 원본은 변경하지 않는다. 파서 버전, 단위 변환, 반올림, 합성 오버레이 seed, 누락 처리, 그래프 검사 결과의 SHA를 기록한다.
2. 기대 정답, 공개 BKS, 현재 실측 출력, 분석 예상값을 서로 다른 필드로 저장한다. BKS와 proven optimum의 플래그를 구분한다.
3. 현재 기준 정책, 엔진 SHA, BOM 특징 정의, 상태 관측 경계, 후보 집합 및 순서, 의사결정 시간 제한, fallback, 비용 인식 시점, 처리 틱의 순서를 동결한다.
4. exogenous_event_key로 같은 의미의 난수를 짝맞춤한다. 동일 seed라도 호출 순서가 달라지면 외생 사건이 바뀔 수 있다. 행동으로 인해 사건 자체가 존재하지 않는 경우 원래의 조건부 분포를 보존한다. 고정한 외생 테이프는 재생기만 읽고 정책 입력에서 숨긴다.
5. 공개 재현 코드의 환경을 OS/컴파일러/solver/library 버전까지 기록한다. B1 구 엔진과 최신 배포판, B2의 CPLEX, C1의 controller 및 시간제한을 혼용하지 않는다.
6. 허가받은 데이터만 함께 배포한다. 외부 라이선스 문서는 원문 링크/저작자 표시를 유지한다. not found인 자료는 권리가 확인될 때까지 코드 이식·재배포하지 않는다. GitHub 공개 여부와 라이선스의 차이: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository .

### 9.3 기준 정책과 결합 특징의 제거 실험

| 팔 | 고정할 내용 | 바뀌는 내용 |
|---|---|---|
| A0 | 현재 합법 투어 생성기, 기준판 및 장부 | 기존 점수/정책 그대로 |
| A1 | A0 후보 및 예산 | 제한된 공통 시나리오 rollout의 do-vs-hold |
| A2 | A0 후보 및 제약, 동일 학습분할 | 선형 차량/독립 품목 VFA |
| A3 | A2 기본 구조 및 후보 | BOM 공동 가용성·상류 생산 결합 특징 추가 |
| A4 (선택) | A3 관측 및 후보, 동결 비교 예산 | 신경 VFA로 복잡성 추가 |

동일 예산이라도 평가할 후보 집합의 크기가 달라지면 그 수와 fallback을 기록한다. A3가 A2보다 결합 행동 후보가 많을 때에는 순수 특징 효과와 후보 생성 효과가 섞이므로 별도 팔에서만 후보를 확장한다. 이 비교는 B1의 단순/복잡 정책 비교를 본 문제의 상보성 제거 실험으로 옮긴 설계다. https://doi.org/10.1016/j.cie.2024.110747 ; https://github.com/frakkerman/dynamic_vrp_rl .

예시 분할은 기존 일반 보고서와 정렬한다. Leipzig/Skoda/Mikawa의 학습 시드 10000–10199, 개발 20000–20029; Leipzig 내부 외표본 30000–30029; Asan 및 Spartanburg의 판 단위 held-out 각 40000–40029; 별도의 분포/도크 스트레스 50000–50029. 현재 실제 각 판의 이용 가능 여부/seed manifest는 **not found**. 실제 운영 시 판별 승인된 시드 계약을 우선하고, 외부 SVRPBench test는 학습에서 전부 제외한다. 판정에 필요한 짝 수는 파일럿에서 추정한 짝별 분산과 사전 정의 최소 효과로 결정한다. 30짝을 통계 검정력의 보증으로 해석하지 않는다.

### 9.4 장부 및 OTIF 검사 — 평가기 자체를 별도로 반증한다

\(H\)는 실행 종료 틱, \(d_o\)는 작지 기한, \(q_o\)는 수량, \(r_o\)는 지각 단가(비용/개/틱), \(C_o\)는 완료 틱. \([u]_+=\max(u,0)\)라 두면 현재 정의에 의한 원 지각 장부는

$$L_{\rm raw}=\sum_{o:C_o\le H}q_or_o[C_o-d_o]_+.$$

미완료 작지는 0을 부담하므로 닫지 않는 것이 유리해지는 평가 편향을 탐지하기 위해 관측 기간 내 누적 지각 진단을 병기한다.

$$L^*=L_{\rm raw}+\sum_{o:\mathrm{open\ at}\ H}q_or_o[H-d_o]_+.$$
$$J^*=J_{\rm raw}+(L^*-L_{\rm raw}).$$

이는 사용자가 제공한 장부 정의의 대수적 보정 후보이다. 실제 미래 완료일을 예측하지 않으며, 말기 이후 지각의 전체 비용도 아니다. 공식 장부를 임의 변경하지 않고 두 수치를 같이 출력한다. 누적 지각의 의미 및 미완료/부분완료 수량 정의는 엔진 원래 장부 계약과 맞춰야 한다. 실제 엔진의 H 경계 이벤트 순서, 부분 완료 적용 규칙은 **not found**(미감사).

$$\mathrm{OTIF}=\frac{\#\{o:d_o\text{가 평가기간 안},\, C_o\le d_o\}}{\#\{o:d_o\text{가 평가기간 안}\}}.$$

분모에 미래에 공개되는 작지가 없는지, 두 팔의 due-cohort가 동일한지 점검한다. 분모 0인 판의 OTIF는 정의되지 않으므로 별도 NA로 처리하고 사전에 집계 규칙을 정한다. 대회의 고객 서비스율, backorder fill rate, 운송 거리와 동일 지표가 아니다. 출처: 사용자 정의 및 내부 브리프(공개 URL not found). 외부 IRP/대회와의 차이: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

다음의 독립 계측을 각 팔에서 기록한다.

| 지표 | 분모/단위 | 오류를 탐지하는 방법 |
|---|---|---|
| 정지 비용 | 비용/실행, 공장-틱 | 정지 reason이 자재 부족인 경우만 계산; 가용 라인/수요와 대조 |
| 지각 원/보정 | 비용/실행 | 종료 전후 및 open order 기록으로 독립 재계산 |
| 재고 보존 | 품목별 수량 | 초기+생산+입고−소비−출고−손실−최종=0 검사 |
| 결합 가치 | 비용, 후보별 Δ, 공동 가용 틱 | §8의 정확 케이스 및 상태 저장/복원 반사실 비교 |
| 서비스 | 작지 단위 %, due-cohort 수 | 마감과 종료 이벤트 일치 |
| 차량/도크 | 트럭-틱, 슬롯, 위반 건수 | 중복 예약·용량·운행 규칙·재고 경합 검사 |
| 추론 | ms/결정 p50/p95/p99, fallback 비율 | 동일 장비 및 경과시간 측정 |
| 실행 전체 | 비용/실행, 정시율 | 같은 외생 시드의 짝별 차이 |

차량 임금·연료 등을 PDS 결정에서 예상 전액으로 계상한 뒤 실제 틱 장부에 중복 부과하지 않는다. 외부 baseline을 도입할 때도 공식 장부는 동일한 계산기로 평가한다.

### 9.5 paired 판정과 무효·반증·미확정의 구분

짝 \(i\)에서 \(\delta_i=100(J^*_{i,A3}-J^*_{i,A0})/J^*_{i,A0}\), 기준 비용이 양수라는 조건이다. \(O_i=100(\mathrm{OTIF}_{i,A3}-\mathrm{OTIF}_{i,A0})\)는 %p. \(n\)은 독립 seed 짝 수이지 틱 또는 작지 개수가 아니다. 짝별 차이 \(D_i\)의 평균과 표본 표준편차를 이용한 양측 95% t 구간은

$$\bar D\pm t_{n-1,0.975}s_D/\sqrt n.$$

짝 공통난수가 줄일 수 있는 분산은 \(\operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)-2\operatorname{Cov}(X,Y)\)로 표현된다. 양의 공분산이 보장되지 않으면 무조건 분산 감소를 주장하지 않는다. Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . 이 부분은 기존 일반 보고서의 원리를 실제 외부 데이터/판별 실행 manifest에 적용하는 것이다. 극단적인 비대칭 차이에서는 짝 단위 재표집/원시차를 함께 보고한다.

권장 판정 계약 예시(기존 일반 보고서의 제안을 그대로 이어받은 값이며 외부 실증 임계값 아님):

- A3 vs A0: 교정 비용 상대차 단측 95% 상한 < -1%; OTIF 차 단측 95% 하한 ≥ -0.5%p.
- A3 vs A2: 동일 후보/연산에서 결합 특징의 교정 비용 이득을 별도로 검정한다. A1보다도 복잡성이 유용한지 평가한다.
- 법규·실행 불가능 예약/재고 위반·새 차단 작지: 새 위반 0이라는 기존 계약을 적용한다. 추론 SLA/fallback 한계는 별도 사용자 계약에 따른다(실제 SLA not found).
- held-out 각 판별 동일 계약을 적용하고 어느 판도 숨기지 않는다. 판별 기준 비용·비용 비율·서비스 분포가 다르므로 평균 하나만으로 공통 적용을 주장하지 않는다.

**반증 결과:** 다음 결과가 나오면 현재 PDS-VFA 구현의 가설을 축소하거나 철회한다.

| 결과 | 판정 |
|---|---|
| §8의 행동별 정확한 장부를 엔진이 맞추지 못함 | 평가기/물리 모델 검증 실패. 전체 정책 성과 판정 무효 |
| 동일 주변확률·다른 상관관계의 비용차를 구별하지 못함 | 사용한 관측/특징 표현 가설 반증 |
| 합법 행동 AB가 후보에서 빠지거나 정수·차량 제약 위반 | 후보/실행 정책 무효; 학습 성능과 분리 |
| B1/B2 연구 코드의 공식 예제가 정해진 환경에서 재현되지 않음 | 외부 패키지 재현 실패; 다른 문제 성과로 대체 금지 |
| 원래 장부에서만 개선되며 열린 지각 진단값·OTIF에서 사라짐 | 종료 편향 이용 가능성; 승격 보류 |
| A3가 held-out에서 유의하게 악화되거나 제약/SLA 위반 | 해당 판·구현의 전이 가설 반증 |
| A3 vs A2 또는 A1의 이득이 신뢰구간상 불명확 | 추가 복잡성의 우월성 미확정(모든 ADP의 반증이 아님) |
| 미래 정보 누출·시험 데이터 재학습·테스트 seed 선택·권한 없는 자료 사용 | 실험 무효; 새 독립 시험 필요 |

이 단계는 실행할 수 있는 상세 제안이며 실제 TAKT 데이터나 라이브 코드를 조사·실행한 결과는 아니다.

## 10. 자산 우선순위, 확인할 권리 및 남은 공백

| 우선순위 | 자산 | 배포/사용 판단 | 확보 후 첫 검증 |
|---|---|---|---|
| P0 | A1 자동차망 V1 | CC BY 4.0, 원저자/변경 표시 | XLSB 원본 해시와 BOM/능력/수요 변환 |
| P0 | D1 Stockpyl | MIT 코드 | 분수 생산과 정수 생산의 차이를 드러내는 소형 검산 |
| P0 | §8 합성 판 | 본 보고서의 명시적 자체 생성 규격 | 4행동 정확값과 누출 방지 |
| P1 | B1 연구 코드 | MIT 연구 코드; 구 의존 엔진 조건 재확인 | 공식 예제 빌드, LVFA/NNVFA/PFA 성과 재현 |
| P1 | B2 DVRP | MIT 코드; 입력과 CPLEX 조건 별도 | README 수락률 135/228의 예제 |
| P1 | E1 SVRPBench | 데이터 MIT 표시 및 코드 MIT; 판본/원본 확인 | test 560 rows 확인 및 held-out 분포 |
| P2 | C1 대회 | 코드 MIT; 데이터 CC BY-NC 4.0 | 독립 controller/checker, 사용권 확인 |
| P2 | C2 DIMACS | 데이터와 checker 라이선스 not found | 명시적 허용 확인, 불가능/미확인 BKS 구분 |
| P3 | B3 추가 논문 자료 | 폴더 직접 접근·라이선스 not found | 파일 목록과 배포 권한 확인 전 참고만 |

근거 URL: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://github.com/LarrySnyder/stockpyl ; https://github.com/frakkerman/dynamic_vrp_rl ; https://github.com/amflorio/dvrp-stochastic-requests ; https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://github.com/yehias21/svrpbench ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://doi.org/10.1080/24725854.2026.2640217 .

기존 일반 보고서에서 제시했던 ATO 코드, TLC, Coelho IRP, NeurADP 및 HiGHS는 이미 보고된 자산으로 남기고 새 자산과 함께 중복 집계하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q116/webgpt.md . 특히 ATO 공개 코드의 연속형 문제와 실제 정수 배치의 차이, NeurADP 라이선스 미확인을 본 보고서로 해소했다고 주장하지 않는다.

남은 핵심 자료 공백:

- 자동차 OEM별 실시간 물류·상류 생산·BOM·작지·원가·동일 시드·배차 정책이 하나로 연결된 공개 패키지: not found.
- 차량 PDS-VFA와 BOM 결합 VFA를 직접 비교한 산업 데이터의 정책별 원시 결과: not found.
- 물류 ETA의 실제 공동분포, 도크 경합, 자동차 라인 정지 단가, 주문 미완료 비용의 독립 측정값: not found.
- 공개 코드의 현재 버전 실제 실행 성공, 데이터 전체 SHA/bytes, 라이선스 미확인 자료의 권리, 내부 엔진 API와 정확 실험값: not found.

이번 보고서의 독자적 선택은 데이터 구조 검증과 정책 검증 분리, A1 자동차 공개 자료 우선, 구 엔진 버전 고정, 데이터 사용권 gate, 확률적 2부품 정확 벤치마크, 교정 장부의 병기, 위 seed/승격 계약 제안이다. 사용자 확정 사양이나 채택된 레버라고 표시하지 않는다. 보고서 내 외부 자료는 페이지·문서 확인 수준이며 실제 파일·실행·성능·원가를 검증하지 못했다. 다음 의사결정은 '공개 자료 확인 → 권리·해시 확보 → 정확 모델 및 외부 예제 재현 → TAKT 미학습 판 실측' 순서로 나누어야 한다.

## 11. 최종 권고 — 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 우리 사례에서 바꿀 것 | 지원하는 원문/데이터 URL |
|---|---|
| 임의 BOM만 쓰지 말고 실제 산업 기반 다단계 BOM/능력/14일 수요로 구조 검증을 추가 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 차량 분리형 LVFA, BOM 결합형 LVFA, 선택적 신경 VFA 및 PFA의 추가 이득을 각각 시험하고 구 엔진 버전을 고정 | https://doi.org/10.1016/j.cie.2024.110747 ; https://github.com/frakkerman/dynamic_vrp_rl ; https://github.com/DynaPlex/DynaPlex-legacy |
| 차량별 미래 여력과 동일 미래 수요의 중복 평가를 점검, 결정시간 상한 포함 | https://doi.org/10.1016/j.ejor.2022.07.015 ; https://github.com/amflorio/dvrp-stochastic-requests |
| 정책에서 미래 공개 정보를 차단하고 독립 평가기와 미학습 인스턴스, 고정 시간 제한을 사용 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1287/trsc.2023.0107 |
| 재고·경로 검사에서 BKS와 최적해, 불가능 인스턴스 및 거리 규칙을 구분 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://doi.org/10.1016/j.cor.2023.106353 |
| BOM 소비 및 재고 전이를 독립 검산하되 연속 수량과 실제 정수 배치의 차이를 유지 | https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_multiproduct_sim.html |
| ETA의 분포 변화 및 공동 도착 상관관계에 대한 별도 held-out 스트레스 추가 | https://huggingface.co/datasets/MBZUAI/svrp-bench ; https://arxiv.org/abs/2505.21887 ; §8 자체 정확 반례 |
| 종료 지각 누락을 병기 검산하고 paired 비용·OTIF·결합 가치·제약을 모두 만족할 때만 승격 | 사용자 장부 정의 및 §8의 대수적 시험(공개 외부 URL not found); https://doi.org/10.1287/mnsc.38.6.884 |
