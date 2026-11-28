---
id: X023-webgpt-data
question_id: X023
domain: logistics
source: webgpt-data
title: 부족 작지 건너뛰기와 재삽입
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #23 — 배차가 모든 부족을 해결할 수 없을 때 생산 순서 자체를 제한적으로 바꾸는 것이 유효한지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X023 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X023 보완 연구 보고서 — 공개 데이터로 조립 작지 재순서화·재삽입의 효용과 실패를 재현하는 방법

조사일: 2026-11-28 KST. 대상: TAKT 자동차 인바운드 물류, EU-LEIPZIG 29대 기준판. 관점: 재사용할 수 있는 증거(데이터, 인스턴스, 공개 코드, 검증기, 결과 파일, 대회). 딥리서치 미사용.

## 0. 요약 및 판정

**조건부 검증 추진, 기본값 채택 보류.** 이번 조사에서 중요한 새 발견은 차량 순서 제약만 푸는 자료 이외에, 부품 사용과 저장공간의 상충을 검증하는 공개 자료, 실제 자동차 OEM 자료를 바탕으로 생성된 작업 선후관계, 부품 공급 방식의 입력·출력 데이터, 그리고 Renault 산업 재고–운송 문제의 인스턴스·해·MIT 코드가 각각 공개돼 있다는 점이다. BOM 결합·재고 보존의 독립 참조 구현도 확보할 수 있다. 그러나 이 자료들 중 어느 것도 TAKT의 29대 트럭, 원래 고객 작지·납기·JIS 호출, 각 공장의 입고 사건, 법규 및 기존 장부를 한꺼번에 포함하지 않는다. 그러한 종단간 공개 벤치마크와 실제 효과: **not found**.

새 자료의 주요 출처:
- Boysen, Fliedner & Scholl의 저장공간 제약 level scheduling 인스턴스: https://assembly-line-balancing.de/further-data-sets/level-scheduling-with-storage-constraints/
- Schmid의 OEM 기반 작업 선후관계 12개: https://data.mendeley.com/datasets/tsp5gfd559/1
- Adenipekun, Limère & Schmid의 혼류 조립 부품 공급 36개 인스턴스 및 최적화 결과: https://data.mendeley.com/datasets/tjfdttxvd5/1 ; https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY
- Bouvier, Dalle, Parmentier & Vidal의 Renault 산업 IRP: https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl
- Stockpyl의 BOM·다단계 재고·공급중단 모형과 실행 소스: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://github.com/LarrySnyder/stockpyl
- XCSP3 제약 인스턴스와 별도 모형: https://xcsp.org/instances/ ; https://github.com/xcsp3team/PyCSP3-models/tree/main/realistic/CarSequencing

권고: 공개 자료는 부품별 검증(verification)과 대조 해법 작성에 쓰고, 실제 29대 판의 성능 타당성(validation)은 반드시 별도의 봉인된 내부 데이터와 실험으로 확인한다. 순서 최적화의 점수 개선을 곧바로 결품 정지 감소 또는 OTIF 개선으로 옮기지 않는다. 부품 버퍼나 작업자·트럭을 추가하는 개선과 동일 자원에서의 순서 변경을 구분한다.

### 0.1 일반 조사와의 중복 제거, 방법 및 증거 수준

GitHub 플러그인으로 master의 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md 를 읽었다(열람 blob SHA b1256212b593b16d0047d58abfaf1b8c5cb38539). 기존 4절에서 CSPLib, ROADEF 2005, MiniZinc, Brammer 등의 2,160개 데이터, 지정 논문의 공식 코드 부재 및 재삽입 모형을 이미 다루므로 이를 다시 일반 문헌 조사로 풀지 않는다. 여기서는 미사용 자료를 중심으로, 기존 자료는 대회 실패·권리·정답 검증·변환 방법이라는 새로운 실무 정보가 있을 때만 포함한다. 검색 범위는 car sequencing, mixed-model sequencing, level scheduling, assembly line feeding, production/inventory routing, reproducibility, BOM inventory simulation, XCSP3, OEM precedence graph 및 공개 자료의 결함과 권리 조건이다.

자료 분류:
- [확립/공개 사양] 원 발행자·대회·저자 저장소가 제공하는 인스턴스 구조, 라이선스, 공개 범위.
- [사례/저자 보고] 해당 논문 또는 대회에서 비교한 지표. 실측과 합성, 계획과 실행을 구분.
- [코드 관찰] 공개 소스나 문서에 나타난 동작 또는 잠재 결함. 실행 재현 여부 별도 표시.
- [제안/유도] TAKT용 변환, 실험 설계, 검산식 및 반증 테스트. 데이터 원 발행자가 주장한 사실이 아님.
- [내부] 사용자 제공 프로젝트 전제 및 기존 보고서. 내부 수치는 OEM 실측으로 간주하지 않는다.
- not found: 조사 범위에서 확인 가능한 자료·정확한 값·라이선스·실행 결과를 찾지 못했음. 존재하지 않는다는 단정이 아님.

접근 등급 A: 입력·해·코드·재현 안내를 제공하는 출처 확인, B: 입력과 결과 또는 문제·코드 일부 확인, C: 다운로드 위치나 연구 자료의 서지만 확인. 이 등급은 이번 조사에서 실제 다운로드 및 실행 완료를 의미하지 않는다. 웹 검색 결과 및 원 발행 페이지/README/코드 문서를 읽었고, 일부 압축 파일·원문·API는 접근 실패했다. 아카이브 내부 파일 수, 수치, 해의 정확성 및 라이선스를 직접 확인하지 못했을 때는 명시한다.

## 1. 공개 자료가 풀어야 할 검증 문제의 분해

[내부] 작지에는 원래 공개 틱, 수량, 납기 틱이 있고, 생산은 모든 부품이 존재해야 배치 착수 가능하다. 재고는 (공장, 품목)의 수량이고 입고 뒤 물리 로트 ID는 유지되지 않는다는 프로젝트 설명을 전제로 한다. Leipzig의 지평은 24,780틱, 틱당 30초다. 29대·동일 시드 비교에서 기존 비용 장부와 원래 정시율을 보존한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

[제안] 공개 증거를 다음처럼 분해하면 순서 최적화 점수와 자재 부족 정지의 혼동을 방지할 수 있다.

| 검증 층 | 필요한 관측/데이터 | 확보한 자료 | 통과의 의미 |
|---|---|---|---|
| V1 순서 형식 | 주문 ID의 순열, 클래스 수요, 옵션 창, 전일 경계, 잠금 | XCSP3, ROADEF Revival | 중복·누락·순서 위반을 잡음 |
| V2 물리적 생산 가능성 | 작업 선후관계, 스테이션 작업시간, 전환시간, 사이클 | Schmid 12개 DAG, Brammer 데이터, Kim 혼류 라인, ALS | 과부하/셋업/선후관계 계산이 맞음 |
| V3 자재 이종성 및 공급 | 제품별 BOM, 준비 수량, 이산 운반용기, 공급 정책, 공간 | Boysen level-storage, Adenipekun 등 ALFP, Stockpyl | 자재 보존·준비 판정·공간 제약을 검사 |
| V4 공장 네트워크 | 재고·출하·보충·수요·트럭 운송량과 비용 | Renault IRP, HEC Montréal PRP | 물류·재고·생산량의 독립 검산 및 스트레스 테스트 |
| V5 실패 후 복구 | 원래 순서, 결품/품질 실패, 준비 회복, 재삽입 시점, 납기·수량 | 지정 연구의 알고리즘 및 결과표, 새 합성 fixture | 보류 누적, 늦은 주문 누락, 과부하 위험을 검출 |
| V6 실제 효과 | 29대, 동일 수요·비용·법, 모든 공장의 사건 원장 | TAKT 내부에서 별도 생성 필요 | 원래 연구 가설의 유효성을 판정 |

V1~V5는 V6의 충분조건이 아니다. 특히 car sequencing의 0개 옵션 위반은 all-BOM 준비를 뜻하지 않는다. 공장 간 IRP의 비용 최적해도 고객 단위 조립 납기를 보장하지 않는다. 출처: https://www.csplib.org/Problems/prob001/ ; https://doi.org/10.1016/j.ejor.2020.10.004 ; https://doi.org/10.1287/trsc.2022.0342 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .

## 2. 신규 공개 자료: 생산 순서와 부품 공급의 결합

### 2.1 D01 — 저장공간 제약을 가진 혼류 부품 사용 평준화

Nils Boysen, Malte Fliedner, Armin Scholl (2009), “Level scheduling of mixed-model assembly lines under storage constraints”, International Journal of Production Research 47(10), 2669–2684. 논문 https://doi.org/10.1080/00207540701725067 ; 공개 자료 https://assembly-line-balancing.de/further-data-sets/level-scheduling-with-storage-constraints/ .

- 획득: 저자 제공 Databases_level_storage ZIP. 직접 링크 https://assembly-line-balancing.de/wp-content/uploads/2017/01/databases_level_storage.zip . 다운로드 링크는 확인했으나 이번 웹 환경에서는 압축 파일 응답 cache miss. 실제 파일을 풀어 읽지 못함.
- 크기: 정확한 인스턴스 개수, 압축 크기 및 파일별 레코드 수 not found(아카이브 미열람).
- 라이선스: 명시적 데이터 재배포·상업 이용 허가 not found. 연구용 열람과 상업적 배포를 구분.
- [확립/공개 사양] 논문은 JIT 공급을 위해 자재 사용량을 평준화하는 순서가, 이산 운반용기 단위 입고에서는 용기가 더 오래 스테이션에 남아 저장공간 부족을 만들 수 있는 문제를 다룬다. 저장공간을 명시적으로 제한한 모형 및 정확/휴리스틱 해법을 제시한다. 출처: https://www.tandfonline.com/doi/abs/10.1080/00207540701725067 .
- 검증 가능: 동일 수요 합계의 순서 변화가 순간별 사용량·운반용기 점유에 미치는 영향. 기존 라인사이드 용량에 대한 feasibility checker. 변형된 인스턴스에 보충 도착을 부여해 all-BOM 검사.
- 검증 불가: 29대 실제 운송 사건, 원래 고객 납기, 복구 확률 및 다른 공장 결품. 이 자료의 실제 OEM 계측 시간열인지 여부·공식 정답/실행 코드·오류 정정 내역 not found. 정확한 파일 구조를 읽기 전에는 논문 모형과 아카이브 스키마를 같다고 가정하지 않는다.

[제안/유도] 논문의 발상에서 독립 검증용 지표를 다음처럼 정의한다(원 논문의 정확한 목적함수를 그대로 옮긴 것이 아님). 모델 m의 단위제품 부품 k 소요량 b_mk [품목 단위/제품], 수요 d_m [제품 수], 총 차량 N=Σ_m d_m, 생산 순열 π_j (j=1,…,N)라 할 때

$$
U_k(j)=\sum_{\ell=1}^j b_{\pi_\ell k},\qquad
\bar u_k=\frac{\sum_m d_m b_{mk}}{N},\qquad
D_k(j)=U_k(j)-j\bar u_k.
$$

U는 누적 사용량, D는 이상적 균등 사용량과의 편차 [품목 단위]이다. |D| 또는 D²를 후보의 진단 지표로 쓸 수 있다. 자재 k의 누적 실제 도착 A_k(j)와 초기재고 I_k(0)를 두면

$$
I_k(j)=I_k(0)+A_k(j)-U_k(j)\ge 0 .
$$

이산 용기가 품목별로 독립이고 동일 용량 Q_k [품목 단위/용기], 남은 재고는 필요한 최소 개수의 용기에 압축 보관할 수 있다고 **가정한 단순 하한/모형**은

$$
\sum_k s_k\left\lceil I_k(j)/Q_k\right\rceil \le S
$$

(s_k: 용기당 공간 단위, S: 주어진 공간 용량)이다. 실제 여러 개의 부분 소진 용기가 남거나 차량 지정 키트가 따로 보관되면 이 계산은 실제 점유보다 작을 수 있다. 그 경우 기존 실물 용기 상태를 직접 추적해야 한다. 즉 순서 변경이 재고의 양과 점유시간을 바꾸어도 버퍼 용량을 추가로 주지 않는다. 근거 및 모형 발상의 출처: https://doi.org/10.1080/00207540701725067 ; TAKT 재고 전제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 2.2 D02 — ALFP와 슈퍼마켓 배치의 공개 입력·출력 (2026)

Ebenezer Olatunde Adenipekun, Veronique Limère, Nico André Schmid (2026), “Jointly optimizing assembly line feeding and supermarket layouts”, Mendeley Data v1, 2026-03-27. DOI https://doi.org/10.17632/tjfdttxvd5.1 ; 데이터 https://data.mendeley.com/datasets/tjfdttxvd5/1 ; 저자 기관 상세 레코드 https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY .

| 항목 | 공개 레코드에서 확인된 사항 |
|---|---|
| 규모 | 인공 생성 36개 인스턴스, 7개 스테이션, 49–74개 부품, 19–35개 부품군 |
| 입력 | 공급 빈도, 처리 요구, 거리, 보충·준비·운반·사용 관련 비용 |
| 출력 | 부품별 공급 방식, 셀 할당, 배치·크기. Input, Output-Gurobi, Output-VISBC, Output-Heuristic, Output-Case1~5 등의 구조가 기관 레코드에 설명됨 |
| 접근 | DOI 또는 Mendeley 다운로드; 형식 text/csv. 직접 열기는 이번에 cache miss였으나 저자 기관 레코드 열람 성공 |
| 권리 | CC BY 4.0(기관 레코드 명시) |
| 파일 바이트/전체 CSV 열·실행 코드 | not found; 원시 아카이브와 solver 실행 미확인 |
| 데이터의 성격 | 문헌 기반 인공 인스턴스; 실제 공장 결품 시간열이 아님 |

출처: https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY ; https://data.mendeley.com/datasets/tjfdttxvd5/1 .

[제안] 이 자료로 부품별 공급 방식(line stocking, boxed supply, sequencing, kitting 등)의 차이를 태그하는 입력 스키마를 시험한다. 기존 저장공간을 넘는 안의 infeasible 판정과 기존 비용 항별 검산을 별도로 구현할 수 있다. 저자가 최적화한 셀 위치·크기와 TAKT에서 고정할 셀 크기는 다르므로, 주 비교에서는 원래 크기를 봉인하고 공급 정책·버퍼 크기 최적화는 별도 팔로만 수행한다. JIS라고 표시된 부품을 임의로 다른 차종에 전용하지 않는다. 데이터의 실제 주문별 키트 ID, 납기·ETA·차량별 커밋, 결품 사건 및 공개 시각은 not found. 저자들이 보고한 레이아웃 개선을 TAKT 순서 레버의 효과로 환산할 수 없다.

### 2.3 D03 — 자동차 OEM 기반 선후관계 데이터 (2024)

Nico André Schmid (2024), “Generated assembly line balancing precedence graphs from automotive OEM”, Mendeley Data v1, https://doi.org/10.17632/tsp5gfd559.1 ; https://data.mendeley.com/datasets/tsp5gfd559/1 .

연계 논문: Nico André Schmid, Benoit Montreuil, Veronique Limère (2024), “Modeling and solving integrated assembly line balancing, assembly line feeding, and facility sizing problems”, International Journal of Production Economics 277, 109354. https://doi.org/10.1016/j.ijpe.2024.109354 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0925527324002111 .

- [확립/공개 사양] 미국 대형 자동차 기업 3개 조립 라인 관측에 근거해, 기존 스테이션의 작업 할당을 이용하여 order strength 20, 40, 60, 80인 그래프를 구성했다. 총 12개 선후관계 그래프, 그래프당 CSV와 시각화 PDF. 실제 작업 선후관계 전체를 그대로 공개한 것은 아니며 관측 기반 **생성** 데이터다. 크기(노드/간선 수, 바이트) not found. Mendeley Download All. CC BY 4.0. 출처: https://data.mendeley.com/datasets/tsp5gfd559/1 .
- [사례] 연계 논문은 실제 및 재구성 데이터를 이용한 조립 라인 밸런싱·부품 공급·공간 크기 공동 최적화에서 최대 20% 비용 감소를 보고하지만, 전체 논문 데이터는 요청 시 제공이라고 표기한다. 공개 DAG만으로 논문 전체 수치가 재현되는 것은 아니다. 출처: https://www.sciencedirect.com/science/article/pii/S0925527324002111 .
- 검증 가능: 조립 작업의 위상순서, 선후관계 보존, 순서 변경 후 작업을 기존 스테이션에서 실행할 수 있는지의 구조 제약. DAG 간 밀도 변화에 대한 solver 스트레스 테스트.
- 검증 불가: 서로 다른 차량/작지 간 고객 순서, JIS의 시간창, BOM의 실제 부품 수량, 트럭 수 및 지각 비용. 공개 그래프만을 BOM이라고 간주할 수 없음. 데이터 오류 정정 및 원 OEM 식별은 not found.

[제안] 그래프 G=(V,E)에서 작업 a→b이면 S_b≥C_a를 확인한다. |V|≥2일 때 order strength의 일반적인 계산으로 추이폐쇄의 비교 가능한 방향 쌍 수 |E⁺|를 사용하여 OS=2|E⁺|/(|V|(|V|-1))로 둘 수 있다(제공 파일 정의와 대조 후 사용). 이는 조립 작업의 순서이고 고객 작지들의 대기열 순위와 다른 층이다. 두 그래프를 별도 ID 공간으로 관리한다. 원자료 및 모형 개념: https://data.mendeley.com/datasets/tsp5gfd559/1 ; https://developers.google.com/optimization/scheduling/job_shop .

### 2.4 D04 — 혼류 라인 배치·순서 결합 벤치마크 (Kim 계열)

원 저자들이 제공한 DOC 파일을 조립 라인 연구자 공동 사이트에서 배포한다. https://assembly-line-balancing.de/further-data-sets/mixed-model-line-balancing-and-scheuduling/ ; 직접 링크 https://assembly-line-balancing.de/wp-content/uploads/2017/01/data-mmulbs.doc .

연계 서지(사이트 명시):
- Y.K. Kim, S.J. Kim, J.Y. Kim (2000), “Balancing and sequencing mixed-model U-lines with a co-evolutionary algorithm”, Production Planning and Control 11, 754–764.
- Y.K. Kim, J.Y. Kim, Y. Kim (2000), “A coevolutionary algorithm for balancing and sequencing in mixed model assembly lines”, Applied Intelligence 13, 247–258.
- Y.K. Kim, J.Y. Kim, Y. Kim (2006), “An endosymbiotic evolutionary algorithm for the integration of balancing and sequencing in mixed-model U-lines”, European Journal of Operational Research 168, 838–852.
서지/데이터 링크: https://assembly-line-balancing.de/further-data-sets/mixed-model-line-balancing-and-scheuduling/ .

접근 등급 C. 데이터 파일 존재 링크는 확인, 웹 도구가 DOC 형식을 열지 못함. 인스턴스 수, 실제 크기, 정확한 열, 사용 권리, 공식 실행 코드, 알려진 오류 not found. 공개 다운로드라는 이유로 MIT/CC라고 표시하지 않는다. 활용은 조립 라인 작업 할당과 제품 순서의 연계 구조를 확인하는 보조 실험에 한정하며, 현물 부품 입고/고객 납기 검증에는 부적합하다. U-line 구조를 TAKT의 실제 조립 라인과 같다고 가정하지 않는다.

### 2.5 D05 — Assembly Line Simulator (ALS), 외부 독립 생산 참조

Lorenzo Tiacci (2012), “Event and object oriented simulation to fast evaluate operational objectives of mixed model assembly lines problems”, Simulation Modelling Practice and Theory 24, 35–48; Tiacci (2015), “Simultaneous balancing and buffer allocation decisions for the design of mixed-model assembly lines with parallel workstations and stochastic task times”, International Journal of Production Economics 162, 201–215. 저자 배포 안내 및 서지: https://assembly-line-balancing.de/further-data-sets/assembly-line-simulator/ .

- [공개 사양] Java 시뮬레이터, 확률 작업시간, 병렬 스테이션, 고정 모델 순서, 스테이션 내부 버퍼를 지원한다고 안내한다. 작업시간 배열, 라인 구성, 모델 투입 순서가 입력이며 throughput 평가가 가능하다.
- 획득: 위 배포 페이지의 ALS-Homepage(ResearchGate) 링크에서 코드·테스트 데이터·문서 다운로드를 안내. 파일별 접근과 실제 실행은 미확인. 버전, 규모, 테스트 수 not found.
- 권리: 사이트는 비상업용(non-commercial use) 목적을 명시한다. OSI 오픈소스 라이선스는 not found. 상업 제품에 직접 복사하거나 번들하는 것은 보류.
- 적합성: 같은 라인·작업시간·버퍼에서 서로 다른 **고정** 모델 순열을 외부에서 입력해 생산 처리량을 비교하는 독립 참고. 온라인 재삽입 동작, JIS 키트, BOM 결품, 트럭법, 29대 공장 네트워크는 검증 범위 밖. 공개 이슈 기록·확인된 소프트웨어 결함 not found.
- 이번 연구에서는 신규 버퍼를 최적화하거나 ALS throughput을 정지 비용으로 변환하지 않는다.

출처: https://assembly-line-balancing.de/further-data-sets/assembly-line-simulator/ .

## 3. 신규 공개 자료: 공장 간 보충·운송 및 BOM 검증

### 3.1 D06 — Renault 산업 규모 IRP: 인스턴스, 결과 파일, 재현 코드 한 세트

Louis Bouvier, Guillaume Dalle, Axel Parmentier, Thibaut Vidal, “Solving a Continent-Scale Inventory Routing Problem at Renault”, Transportation Science 58(1), 131–151(2024 권호, 2023-10-31 온라인). https://doi.org/10.1287/trsc.2022.0342 ; 저자 공개 사전논문 https://arxiv.org/abs/2209.00412 .

**이번 관점에서 가장 중요한 네트워크 측 신규 자료.** Renault의 역물류/반환물류 산업 파트너십에서 만들어진 IRP이고, 조립 차종의 재삽입 문제는 아니다. 조립 작지 순서가 아니라 고객·품목을 운송 해에 재삽입하는 이웃 연산이 포함된 연구이므로 용어가 같아도 같은 레버가 아니다.

| 재현 자산 | 규모·획득 | 권리·검증 한계 |
|---|---|---|
| 입력 데이터 v1, 2023-07-24 | https://zenodo.org/records/8177237 에서 instances.tar.gz 83.2 MB, MD5 5a557a2edd50bb308bf955f754b22503 | Zenodo의 Rights 항목에서 구체적 라이선스명이 이번 응답에 표시되지 않았고 API도 접근 실패: not found. 자료 배포권 확인 전 내부 검증용 열람만 |
| 결과 데이터 v1, 2023-07-24 | https://zenodo.org/records/8177271 에서 solutions.tar.gz 13.8 MB, MD5 3c8c66e0a567c818b6f60443d0e9087f | 알고리즘과 비교 해법의 해를 포함. 최적해 보증으로 오인하지 말 것. 정확한 데이터 라이선스 not found |
| 구현·README·테스트 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; Julia 코드, Project.toml, Manifest.toml, test 폴더 및 논문 재현 지침 | MIT(저장소 표시). 데이터와 의존성의 라이선스는 별도. 코드 바이트 수, 실제 실행에 필요한 라이선스/버전의 전체 목록 not found |
| 문제 규모 | README가 논문 실험 71개 인스턴스를 명시. 평균 약 600 고객, 15~16 depot(저장소 설명과 논문 초록 각각의 집계), 30개 품목, 21일 계획, 여러 날 지속하는 운송 | 29대 TAKT 판의 8.6일·30초 틱과 다른 시간·지리·수요 단위. 고객 수요는 고객 작지 BOM이 아님 |

근거: https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://pubsonline.informs.org/doi/abs/10.1287/trsc.2022.0342 .

저자 안내 재현 절차(이번 조사에서 미실행; README의 구조를 요약):

~~~sh
git clone https://github.com/LouisBouvier/InventoryRoutingLNS.jl.git
cd InventoryRoutingLNS.jl
julia --project=.
~~~

Julia에서 프로젝트 의존성을 활성화하고 설치한다. 짧은 예제 파일부터 실행하고, 전체 71개는 별도로 실행한다.

~~~julia
using Pkg
Pkg.activate(".")
Pkg.instantiate()
include("test/run_example.jl")
# 전체 실험: include("test/main.jl")
~~~

README에 따르면 Zenodo 인스턴스를 자동 내려받으며, CSV 기반 로더, flow relaxation 하한, 초기화/국소탐색 및 LNS를 제공한다. 71개 전체 실행은 시간 소모가 크다고 저자가 경고한다. 소스의 개별 Project.toml 및 test/main.jl 직접 접근은 cache miss였으므로 의존 solver 종류/비용을 단정하지 않는다. 직접 README/코드 위치 및 공개 데이터 존재는 확인, 아카이브 해시 계산과 실행 결과는 미검증. 출처: https://github.com/LouisBouvier/InventoryRoutingLNS.jl .

[제안] 기존 solver를 통합할 필요 없이 CSV 파서, 재고 balance checker, 적재 용량 검사, 운송 수량·거리 단위 검산을 독립 테스트로 작성한다. 반환물류의 수거/공급 흐름을 우리 인바운드 생산 흐름에 그대로 복사하지 않는다. 중간 데이터 모델에서 방향을 표시한 후, 원 인스턴스를 먼저 원 논문 스키마 그대로 검산한다. 변환 시 단위, 기간, 원 수요, 허용 경로, 재고 및 차량 수를 별도 manifest에 기록한다. Renault 해를 TAKT에 입력하여 법 위반이 없다고 간주해서는 안 된다. 두 모델의 운전 휴식·도크·고객 납기·초기 상태 차이는 별도 audit한다.

[제안] 물류 참조 모형에서 노드 p의 품목 k 재고 상태를 I_pkt, 입고 A_pkt, 생산 유입 G_pkt, 출고 O_pkt, BOM 소비 M_pkt [모두 동일 품목 단위]라 두면 시간 경계의 잔차:

$$
e_{pkt}=I_{pk,t+1}-I_{pkt}-A_{pkt}-G_{pkt}+O_{pkt}+M_{pkt}.
$$

모든 p,k,t에서 e=0(정수 수량이면 정확히 0), 또는 엔진의 부동소수 단위에 맞춘 사전 허용오차 이내가 되어야 한다. 운송 호의 적재량은 품목 단위로 환산한 부피/무게 합이 차량 허용량 이하이며, 동일 출고가 두 노드의 입고로 복제되지 않아야 한다. IRP의 하한 LB와 비교 해 UB가 동일 목적·같은 인스턴스에서 제공된 경우, 확인한 feasible 해 J에 대한 진단 gap=(J−LB)/|LB| (LB≠0), 또는 (J−UB)/|UB|를 별도로 기록한다. 이는 원 IRP 내부 검산식이며 TAKT 기존 장부와 직접 비교하지 않는다. 출처: IRP 문제·하한 https://doi.org/10.1287/trsc.2022.0342 ; 내부 물류/재고 규칙 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 3.2 D07 — 생산과 재고·운송을 함께 다루는 PRP 공개 자료

Yossiri Adulyasak, Jean-François Cordeau, Raf Jans (2014; 2012 온라인), “Optimization-Based Adaptive Large Neighborhood Search for the Production Routing Problem”, Transportation Science 48(1), 20–45. https://doi.org/10.1287/trsc.1120.0443 ; 연구기관 https://www.gerad.ca/en/papers/G-2011-52 .

HEC Montréal 연구팀의 배포 페이지 https://chaireanalytique.hec.ca/en/codes-and-scientific-data/ 에서 Archetti 계열 A, Boudia 계열 B, 상세 계산 결과 및 별도의 multi-vehicle PRP/IRP 인스턴스와 결과 링크를 제공한다. 원자료/상세 결과 Google Drive 링크는 페이지에서 확인했으나 이번에 실제 아카이브를 열어 레코드 수를 확인하지 않았다.

- 규모: A/B 배포본 파일별 크기 및 정확한 인스턴스 개수 not found(다운로드 미확인).
- 권리: 명시적 재배포/상업 이용 라이선스 not found.
- [확립/모형] 해당 논문은 생산·재고·배송·경로 결정을 함께 최적화하는 PRP에서 셋업/경로 이산 결정과 생산·재고·출하량의 흐름 부분문제를 분리한다. 출처: https://pubsonline.informs.org/doi/abs/10.1287/trsc.1120.0443 .
- 검증 가능: 생산능력, 셋업과 배송·재고의 결합이 총비용에 미치는 효과, 기간별 수량 보존, 배송과 생산의 정합성. 동일 자원 예산 아래 네트워크 비용을 함께 고려해야 함을 보여 주는 보조 자료.
- 검증 불가: 개별 자동차 주문의 순번/재삽입, JIS, 다품목 all-BOM 조립의 실시간 시작 여부, 30초 사건·법규. 공개 해법 코드 및 구체적 데이터 결함 not found.
- 주의: 셋업 이진변수와 생산량·운송량 연속변수가 포함되는 PRP 모형을 우리 배치 단위와 같다고 가정하지 않는다. 기간별 생산을 일괄 허용하는 것은 실제 틱별 라인 착수 규칙을 대신하지 못한다.

추가 탐색 후보: Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), “New benchmark instances for the inventory routing problem”, European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 . 저자 보고는 실무를 닮은 270개 생성 인스턴스, 고객 10–200명, 최대 12기간, 비정상 수요와 실제 규모 차량, 상·하한 계산을 제시한다. 출처 https://www.sciencedirect.com/science/article/pii/S037722172300615X . 기존 IRP 인스턴스가 실제 상황을 충분히 대표하지 못할 수 있다는 동기 자체가 벤치마크 선택의 알려진 한계다. 이번에 독립 원시 다운로드와 라이선스를 확정하지 못했으므로 즉시 통합 대상에서는 제외한다(not found).

### 3.3 D08 — Stockpyl: BOM과 다단계 재고의 소형 독립 검산 도구

Lawrence V. Snyder (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation”, INFORMS TutORials in Operations Research, 156–197, https://doi.org/10.1287/educ.2023.0256 . 코드 https://github.com/LarrySnyder/stockpyl ; 패키지 https://pypi.org/project/stockpyl/ ; MIT(저장소 및 PyPI 표시).

[공개 사양] 다품목 BOM, 다단계 재고, 확률 수요, 공급중단, 주문/운송 리드타임, 백오더, 비용, 노드·기간별 상태 CSV를 지원한다. 내장 인스턴스는 텍스트북 예제 등을 포함하며 전체 수 및 설치 아카이브 크기 not found. 특히 assembly_3_stage(2 창고, 1 소매/조립 노드, 3단계라 명명된 소규모 네트워크)와 rosling_figure_1의 조립 구조를 확인했다. 데이터 명세와 로더: https://stockpyl.readthedocs.io/en/latest/api/other/instances.html ; 시뮬레이션 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .

재현 예시(실행 제안, 미실행):

~~~sh
python -m pip install stockpyl
~~~
~~~python
from stockpyl.instances import load_instance
from stockpyl.sim import simulation
from stockpyl.sim_io import write_results

network = load_instance("assembly_3_stage")
simulation(network=network, num_periods=20, rand_seed=42,
           progress_bar=False)
write_results(network=network, num_periods=20)
~~~

위 예시의 20기간·42는 본 보고서의 임의 테스트 설정이지 논문 또는 실제 공장 계측값이 아니다. 버전 고정 및 내장 데이터 권리/제3자 출처를 별도 기록한다.

[공개 사양/중요 차이] Stockpyl은 periodic review 모형이다. 노드의 외부/하류 주문 수신, 상류 주문, 입고, 출고, 상태와 비용 반영의 순서가 문서에 명시되어 있다. 통상적인 order-first 사건 순서와 다를 수 있다고 저자가 설명한다. 동일 시각 입고와 착수의 순서가 결과에 영향을 주므로 TAKT와 일치하는 경계만 검산한다. Stockpyl의 fill rate는 우리 작지 단위 OTIF가 아니다. 트럭 차량 ID, 도크, 법적 휴식, 작지 단위 생산 시간 및 JIS 잠금이 없는 이 모형에서 29대 효과를 재현할 수 없다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .

[코드 관찰/잠재 결함, 미재현] 공개 sim 모듈의 다품목 원자재 배분 부분을 읽었다. 잔여 원자재를 첫 제품에 할당한다고 설명하는 분기에서 덧셈식에 대입 연산이 없다. Python 수치 객체라면 이 줄은 배분 상태를 수정하지 않는다. 저자의 주석은 해당 분기가 반올림 외에는 거의 발생하지 않을 것으로 본다는 취지다. 또한 생산 가능량과 pending finished goods의 최솟값을 사용한다는 주석과 달리 해당 부분에서 실제 할당은 원자재로 환산한 최소량만 사용한다. 이전 단계의 불변식이 생산량을 이미 제한하는지 확인하기 전에는 두 번째 관찰을 확정 버그라고 단정하지 않는다. 백오더 검산 실패 시 warning을 내고 결과가 부정확할 수 있음을 나타내는 분기도 소스에 있다. 해당 조건의 실제 재현, 유지관리자 이슈/수정 내역 및 최신 배포본에 동일 코드가 존재하는지 not found. 원문 위치: https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html (원자재 share/extra, pending_finished_goods, backorder consistency check 부분; 이 조사에서 문서 렌더링 줄 772–810, 847–877).

[제안] 따라서 이 도구의 생산 결과를 무조건 golden answer로 삼지 않는다. 공용 원자재 1종을 두 제품이 요구하는 경우, 한 제품의 다른 필수 부품이 없어 생산 불가능한 경우, 이미 생산할 pending 수가 적은 경우를 직접 열거하여 비교한다. 보존, 음수재고, pending 음수, 동일 시각 소비의 원자성 검사를 통과한 버전에서만 비교한다. 소량 정수 생산의 상한은

$$
n_m^{\max}=\min_{k:b_{mk}>0}\left\lfloor V_k/b_{mk}\right\rfloor
$$

(단일 제품, 정수 생산, 공용 재고의 다른 제품 동시 소비 없음이라는 가정)이다. n_m^{max} 미만의 생산도 가능하지만 실제 TAKT 배치 크기·공개 수요·설비 가능시간을 적용해야 한다. b_mk와 V_k는 동일한 품목 단위, n은 제품 개수. 여러 제품이 동시 착수하면 Σ_m b_mk n_m≤V_k를 추가한다. 이는 우리 all-BOM 규칙의 수학적 귀결이지 Stockpyl의 모든 생산 정책과 동일하다는 뜻이 아니다. 근거: https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 4. 순서 검사기, 독립 최적화 도구, 경쟁 데이터의 알려진 결함

### 4.1 D09 — XCSP3 / PyCSP3 모델과 독립 검사

XCSP3 인스턴스 배포 https://xcsp.org/instances/ ; 프로젝트 https://xcsp.org/ ; 모델링 도구 https://pycsp.org/ ; 코드 https://github.com/xcsp3team/pycsp3 ; 공개 모델 https://github.com/xcsp3team/PyCSP3-models/tree/main/realistic/CarSequencing .

[공개 사양] XML 기반 제약문제 인스턴스 형식이며, PyCSP3의 CarSequencing 디렉터리에 모델 파일, data 폴더, dingbas.json 예시 및 논리식/테이블 제약 두 변형의 실행 안내가 있다. 사양 CC BY-SA 4.0, 프로젝트의 파생 소프트웨어·벤치마크는 MIT라고 공식 사이트에 명시되어 있다. 원 CSPLib/Renault 등 제3자 자료의 권리를 MIT라고 자동 재분류하지 않는다. 직접 raw 파일과 LICENSE 열기는 실패했으므로 이 하위 폴더의 개별 원본 권리·파일 수·정확한 버전은 not found. 출처: https://xcsp.org/ ; https://pycsp.org/ ; https://github.com/xcsp3team/PyCSP3-models/tree/main/realistic/CarSequencing .

획득 경로:
- CarSequencing.tgz: https://www.cril.univ-artois.fr/~lecoutre/seriesSiteXCSP/CarSequencing.tgz
- Renault.tgz: https://www.cril.univ-artois.fr/~lecoutre/seriesSiteXCSP/Renault.tgz
- RenaultMod.tgz: https://www.cril.univ-artois.fr/~lecoutre/seriesSiteXCSP/RenaultMod.tgz
- 위 세 파일은 공식 인스턴스 페이지에서 연결되지만 이번 환경에서는 cache miss. 정확한 아카이브 개수, 크기, SAT/UNSAT 해 목록은 not found.
- 모델 획득 후 README 예시: CarSequencing.py에 JSON 데이터를 주고 기본 변형 또는 table 변형을 컴파일해 XCSP3 인스턴스로 만든다. 컴파일과 실제 solver로 푸는 작업을 구분한다.

~~~sh
git clone https://github.com/xcsp3team/PyCSP3-models.git
cd PyCSP3-models/realistic/CarSequencing
python CarSequencing.py -data=dingbas.json
python CarSequencing.py -data=dingbas.json -variant=table
~~~

실행 전 PyCSP3 및 외부 solver 버전을 별도로 고정. 이번 실행 미수행. 대회 및 결과/trace: https://xcsp.org/competitions/ . 경쟁 기록은 solver의 제약 충족 성능을 비교하는 참고이지 우리 29대 재순서화 효과에 대한 검증은 아니다.

[제안] 동일 인스턴스의 두 표현과 직접 작성한 H/N 검사기를 교차 확인한다. 위치 j의 모델 m을 나타내는 x_mj∈{0,1}, 모델별 수요 d_m [대], 옵션 a_mo∈{0,1}, 옵션 o에 허용되는 N_o대 중 최대 H_o대라 하면

$$
\sum_m x_{mj}=1,\qquad \sum_j x_{mj}=d_m,\qquad
\sum_{\ell=j}^{j+N_o-1}\sum_m a_{mo}x_{m\ell}\le H_o.
$$

기존 생산 구간 경계를 넘어서는 창은 이미 확정된 전일/이전 차량을 포함하여 평가한다. 모든 수요를 만족하는 feasible 해가 없을 수도 있고, 미탐색/시간 초과를 UNSAT으로 오판하지 않는다. 옵션 이진 열을 실제 부품 단위 수량으로 해석하지 않는다. 근거: https://www.csplib.org/Problems/prob001/ ; https://github.com/xcsp3team/PyCSP3-models/tree/main/realistic/CarSequencing ; https://roadef.org/challenge/2005/en/sujet.php .

### 4.2 D10 — ROADEF 2005의 추가 증거: 실패, 검사기, 버전 문제

기존 일반 보고서에 원 대회 데이터가 있으므로 여기서는 대회 운영의 오류 방지 지식만 추가한다.

- [공개 사양] 대회 주최자 최종 평가 페이지에는 A 15, B 45, X 19개라고 명시되어 있으며 X만 최종 평가했다. 입력 파일의 공개 버전은 A 2003-10-10, B 2004-07-15 갱신, X 2005-03-16 갱신. 검사기와 평가 계수도 변경되었다. 다운로드: https://roadef.org/challenge/2005/en/sujet.php ; 평가: https://roadef.org/challenge/2005/en/procedure_eval.php . Solnon 등 2008년 대회 리뷰에서 A 16개라고 기술한 기록도 검색 확인되므로 특정 배포본 개수는 실제 압축 파일 manifest와 일치 여부를 재확인해야 한다. 이번 아카이브 미열람; 개수 차이의 원인 not found. 저자 리뷰 출처: https://www.sciencedirect.com/science/article/pii/S0377221707004468 ; 대회 제공 리뷰 https://roadef.org/challenge/2005/files/review.pdf .
- [실제 보고된 실패] 예선 결과 페이지에서 미공개 시험 인스턴스에 대한 비정상 종료, 무한 실행, 해 미생성, 최대 도장 배치 길이 위반 등을 명시했다. 그 실패를 보인 입력도 DOU_EP_RAF_ENP_chA.zip / tar.gz로 제공하는 링크가 있다. 반드시 별도 회귀 fixture로 보존할 만하다. 출처: https://roadef.org/challenge/2005/fr/resultats.php .
- [공개 사양] 예선 평가 가중치는 10,000 / 100 / 1에서 최종 1,000,000 / 1,000 / 1로 변했다. 원 평가에서 목적 간 보상 문제 및 후보 간 정규화의 단점이 보고되었다. 우리 장부를 이런 가중치로 바꾸지 말고 원래 계약을 hard gate로 검증한다. 출처: https://roadef.org/challenge/2005/fr/resultats.php ; https://roadef.org/challenge/2005/en/procedure_eval.php .
- [공개 사양/결함] Revival은 2005 기록을 기준으로 하는 새 점수 정규화와 Java checker, 도장 제약 제외 선택지를 제공한다. 조사 시 Revival ladder 페이지에 PHP include 파일 부재 오류가 노출되어 현재 리더보드 전체를 확인하지 못했다. 대회 안내와 과거 기록은 남아 있으나 현재 랭킹의 정상 동작 not found. 출처: https://roadef.org/challenge/2005/fr/revival2005.php?Instance=All&active=1&candidate=All .
- [권리] Renault가 대회 및 연구 목적 제공이라고 명시했다. 정확한 MIT/CC 라이선스와 상업적 재배포 허용 not found. 검사기의 별도 OSS 권리도 not found. 아카이브 바이트 및 실제 실행 not found. 출처: https://roadef.org/challenge/2005/en/sujet.php .
- [한계] 차량 전일 경계, 도장, H/N 제약, 차량 일회 출현, 비정상 solver 결과를 검사하기에 유용하지만 작지별 BOM, 실시간 자재 도착, JIS 계약, 재삽입된 주문이 최종 납기에 맞았는지는 없음. 예선 실패를 결품 재삽입 실측 실패라고 부르면 안 된다.

대회 평가식(해당 대회에만 적용):

$$
J_{\rm ROADEF}=10^6 o_1+10^3 o_2+o_3.
$$

o_1,o_2,o_3는 인스턴스에서 정한 목적 우선순위의 세 위반/변경 계수. 실제 원 대회 목적 정의와 검사기가 계산하는 값을 그대로 따르고, 가중치 순서를 고정된 물리 비용으로 해석하지 않는다. 출처: https://roadef.org/challenge/2005/en/procedure_eval.php .

### 4.3 D11 — Brammer 데이터의 재사용 시 오류 방지(기존 자료의 새 관점)

Janis Brammer, Bernhard Lutz, Dirk Neumann (2020), Mendeley Data v1, https://doi.org/10.17632/zkn62szg9k.1 ; https://data.mendeley.com/datasets/zkn62szg9k/1 . 기존 보고서가 2,160개 인스턴스, CC BY 4.0을 이미 기록했다. 추가로 주의할 점:

- 메인 집합은 Boysen 원 인스턴스의 10개 변형이며 수요 계획을 다항분포로 생성한다. 같은 원 인스턴스의 변형을 무작위로 학습/테스트 분할하면 원형의 작업시간·스테이션 구조가 양쪽에 들어갈 수 있으므로 **원형 단위 그룹 분할**을 제안한다. 이는 잠재적 누출 위험이지 데이터 작성자의 오류로 확정한 것이 아니다.
- 단기 교란 집합은 한 모델의 수요량을 0으로 하고 나머지 모델에 제거 수량을 배분한다. 이는 외부 주문 보존을 요구하는 TAKT의 한 쌍 안에서는 허용되지 않는다. 별도의 스트레스 시나리오로만 사용하고, 그 새 수요 계획 자체를 두 팔에 동일하게 고정한다.
- 추가 기계 집합은 1~5 기계/스테이션을 더한 변형이다. 순서 변경 효과와 설비 증설 효과를 혼합하지 않는다.
- 공개 소스/실제 작업 부하 정답 파일의 전체 제공 여부, 압축 크기, 개별 인스턴스 검산 및 알려진 파일 오류 not found. 실제 공장의 주문별 자재 준비·납기 데이터가 아니라는 제약은 그대로다.

위 데이터 설계의 근거: https://data.mendeley.com/datasets/zkn62szg9k/1 .

### 4.4 T01/T02 — 소형 정답 탐색과 독립 DES

| 도구 | 획득·라이선스·규모 | 검증 가능/한계와 알려진 결함 |
|---|---|---|
| Google OR-Tools CP-SAT | https://github.com/google/or-tools ; Apache-2.0 https://github.com/google/or-tools/blob/stable/LICENSE ; Job Shop 예제 https://developers.google.com/optimization/scheduling/job_shop ; 버전별 설치 크기·X023 전용 인스턴스 수 not found | 정수 틱, interval, NoOverlap, 작업 선후관계로 소형 정답/불가능 증명. 물류 DES를 자동 재현하지 않음. UNKNOWN을 불가능으로 간주하지 말 것. X023 관련 확인된 결함 not found |
| SimPy | https://simpy.readthedocs.io/ ; MIT, Ontje Lünsdorf 및 Stefan Scherfke(2013) https://simpy.readthedocs.io/en/latest/about/license.html ; Python 설치 패키지로 획득, 버전·크기 not found | 직접 작성한 소형 DES에서 사건 우선순위, 자원, 큐, 입고를 독립 재현하는 실행 기반. 주문/재고/차량 규칙과 장부는 별도 구현해야 하며 OEM 데이터가 아님. 이 연구에 해당하는 확인된 결함 not found |

[제안] 작은 창의 모든 순열(최대 W!개)을 완전 열거한 결과를 CP-SAT 및 생산 정책의 선택과 비교한다. OR-Tools를 제품 안에 새 엔진으로 넣지 않고 오프라인 정답 검산기로 우선 사용한다. 사건 순서가 중요한 합성 fixture는 짧은 독립 DES 또는 손계산과 대조한다. 단, 미래 실제 도착을 알고 푼 최적해는 clairvoyant upper bound로만 표기하고 online 정책의 성능으로 보고하지 않는다.

## 5. 지정 자동차 사례에서 재사용 가능한 것과 없는 것

기존 보고서가 연구 내용을 이미 비교했으므로, 여기서는 재현성에 필요한 최소 정보만 기록한다. 제공된 세 seed URL을 직접 열기 시도했으나 ScienceDirect 403, Taylor & Francis 접근 오류였고, 검색에서 확보한 출판사 초록과 기관/저자 공개 기록을 교차 확인했다. 원문 전체/부록/공식 코드 미확인 사항은 not found. 저자 학위논문 저장소는 추가적인 연구 자료 탐색 경로다.

| 출판 연구(저자/연도/venue) | 보고 효과 및 실패의 유형 | 확보 가능한 증거 / 미확보 |
|---|---|---|
| Hottenrott, Waidner, Grunow (2021), EJOR 291(3), 983–994 | 실제 유럽 제조사 데이터 기반 시뮬레이션의 기대 작업 과부하가 산업 해법 대비 72%, 실패 무시 해법 대비 80% 감소. 결품/품질 문제로 차량을 빼고 당겨 채우면 부하·JIS 공급의 추가 교란 가능 | 출판사 초록 https://www.sciencedirect.com/science/article/pii/S0377221720308638 ; 기관 https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ ; DOI https://doi.org/10.1016/j.ejor.2020.10.004 ; OEM 원자료·재현 패키지·권리·원시 규모 not found |
| Yilmazlar, Kurz, Rahimian (2024), EJOR 319(1), 206–221 | 실패 고려 순서로 기대 과부하 20% 초과 감소, 산업 파트너를 참고한 인스턴스. 실패 차량을 제거하고 뒤를 당기는 것의 물류 및 스케줄 영향 | https://www.sciencedirect.com/science/article/pii/S0377221724004673 ; https://doi.org/10.1016/j.ejor.2024.06.019 ; https://arxiv.org/abs/2306.12618 ; 공식 코드·완전한 인스턴스 다운로드·라이선스 not found |
| Yilmazlar, Kurz, Rahimian (2024), IJPR 62(23), 8485–8504 | 동적 재삽입 모형에서 저자가 과부하 약 20% 감소와 실패 차량 대기시간 감소를 보고. 적절한 재삽입 위치가 부족하면 보류 누적 또는 나쁜 위치 삽입이라는 실패 상충 발생 | https://www.tandfonline.com/doi/full/10.1080/00207543.2024.2343819 ; https://doi.org/10.1080/00207543.2024.2343819 ; 저자 목록·초록 https://hamedrahimian.github.io/publications.html ; 공개 사전논문 https://arxiv.org/abs/2307.11869 ; 박사논문 Yilmazlar(2023), Clemson University https://open.clemson.edu/all_dissertations/3414/ ; 원시 복구 시간열·실패 확률의 실측 샘플·코드·권리·완전한 인스턴스 not found |

이 수치는 정지틱·고객 OTIF·트럭 비용의 개선률이 아니다. 동적 재삽입의 보류 대기/과부하 상충은 확인되지만, 실제 OEM 배포 이후 결품 전가 없이 원래 납기를 지킨 비율, 원래 JIS 약속별 위반율, 공장별 정지틱, 29대 조건의 개선은 not found. 정식 원문과 사전논문 데이터의 완전 일치도 not found. 새로 제안하는 재현 패키지는 이 간극을 직접 시험하기 위한 것이다.

## 6. 공개 데이터 변환 규격 — 데이터가 없는데 있다고 가정하지 않기

### 6.1 원본/변환/실제 판의 구분

[제안] source_manifest.json과 immutable_order_manifest를 따로 둔다. 외부 데이터에서 유도한 값, 합성한 값, 내부 계측값을 열별 provenance에 기록한다. 데이터 없는 필드는 0 대신 null 또는 not_found. 공급시간, 셋업, JIS 정책의 출처와 단위를 명시하고 실제 OEM 보정값이라고 주장하지 않는다.

| 테이블 | 최소 열 및 단위 | 공개 자료에서 얻을 수 있는 부분 | 반드시 내부에서 제공/별도 합성 |
|---|---|---|---|
| orders | order_id, plant, model, q [제품], release_tick, original_due_tick, original_position, customer_id | CSPLib/ROADEF 클래스별 수요·차량, Brammer 모델별 demand plan | 실제 공개/납기/고객, 배치 분할 |
| bom | model_id, item_id, units_per_product, effective_version, reserved_for | level scheduling의 부품 소요 문제, ALFP 부품/부품군 구조 | 실제 다단계 BOM 및 수량, 품질 승인, 대체 가능성, 품목별 단위 |
| operations | task_id, model_id, station, predecessors, processing_ticks, setup_ticks | Schmid DAG, Brammer 작업시간·사이클 | 엔진 배치 시간 및 전환 규칙, 실제 공정 자격 |
| commitments | promise_id, order_id, kit_id, supplier, slot, time_window, freeze_flag, revision_accepted | 대회 전일 순서·도장 제약은 단순 analogue | 실제 전달/확정 JIS 호출과 키트 접근/잠금·허용 변경 |
| stock_events | tick, event_order, plant, item, qty, type, reservation_id | IRP 수량/공급, Stockpyl 상태·pipeline | 실제 입고 시점, 운송 중 재고, 품질 보류 및 동시 사건 |
| replenishment | vehicle_id, route_id, depot, item, load, arrival, dock, legal_history | Renault IRP 입출고·경로·품목 구조, PRP 수량 | TAKT 실제 29대, 30초 운행·도크 및 법 감사 이력 |
| decisions | tick, observed_state_hash, head_id, candidate_ids, selected, rejection_reason, bypass_count | 공개 CP 모델은 순서 feasibility 참조 | 실제 online 정보집합, 의사결정, 재삽입 및 동결 상태 |
| evaluation | original_order_id, close_tick, remaining_q, stop_ticks, ledger_terms, legal_audit | 외부 정답과 checker 결과는 원 목적 기준만 | 기존 장부, 공장별 정지, 원래 납기 OTIF, 새 미완료 |

출처 및 구조 참고: https://www.csplib.org/Problems/prob001/ ; https://data.mendeley.com/datasets/zkn62szg9k/1 ; https://data.mendeley.com/datasets/tsp5gfd559/1 ; https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY ; https://zenodo.org/records/8177237 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; 프로젝트 정의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

원래 option vector를 BOM으로 바꾸려면 명시적으로 합성 adapter를 선언한다. 예: 모든 모델이 공통 부품 C를 1개 필요로 하고, 옵션 o가 켜져 있으면 별도 부품 P_o 1개를 필요로 한다는 테스트 가정. 실제 옵션 1개가 실제 부품 1개라는 의미는 아니다. H와 N의 주 비교 각각에서 원래 작지 수량·ID·공개·납기·총수요를 유지한다. 서로 다른 H/N 판을 만들며 BOM을 바꾸면 보충 초기 재고·수요 구조가 달라질 수 있으므로 H−N 비용 자체는 정책 효과가 아니다. 정책 효과는 각 판 내부의 R−F 짝 차이로 비교한다.

### 6.2 재삽입 제약을 독립 검사할 최소 모형

[제안/유도] 각 배치 i의 실제 필요 벡터 a_ik, 공개시각 r_i, 원래 납기 d_i, 잔량 q_i, 처리시간 p_i(틱), 셋업 s_ij(틱), 원래 순위 pos0_i, 시간 t의 물리·품질 승인 및 예약을 반영한 가용량 V_ikt. 공개·미착수·물리 접근 가능 집합을 Q(t)라 둔다.

$$
R_i(t)=1\{i\in Q(t),\;t\ge r_i,\;\forall k:V_{ikt}\ge a_{ik}\}.
$$

선두 h(t)의 R_h=0인 때에만 lookahead 후보를 고려한다. W는 검사할 공개 대기 배치 수(선두 포함), D_max는 최대 누적 추월 허용 수, B_max는 최대 보류 주문 수, H_max는 최초 보류부터의 최대 대기 틱이다. 공개 자료에서 특정 대상 공장의 실측 W,D_max,B_max,H_max 및 공급사 계약 값은 not found. 예비 단위시험 수준 W=2,D_max=1은 임의 검증 인자이며 제품 권장 실측값이 아니다.

실행 순서의 위치 pos_i, 실제로 앞지른 선두 집합과 누적 추월 횟수 K_i에 대하여 |pos_i−pos0_i|의 최종 순서 차이와 K_i를 함께 검사한다. 최종 위치가 복원되어도 과거에 여러 번 추월당한 사실은 사라지지 않으므로 K_i≤D_max를 별도 하드 제약으로 둔다. 일시 보류 때문에 순서에 없는 ID를 완료 처리하지 않는다.

재삽입 선택에서 현재 공개 물리 재고를 쓰고 확정/예측 도착은 별도 정보로 둔다. 확정 고객·JIS 순서를 지나는 경우 모든 crossed commitments가 실제 승인된 변경 가능 관계인지 검사한다. 자료가 없으면 잠금 유지. 이미 착수한 배치·부품의 예약을 몰래 해제하지 않는다. 같은 공장의 복수 후보에 공용 부품이 있을 때 원자적 재고 차감이 필요하다. 기존 셋업 및 설비 제약이 있으면 연속 작업 i,j의 S_j≥C_i+s_ij를 검사한다. 과부하 계산은 기존 보고서가 정리한 문헌 모형과 D11의 작업시간을 사용하되, 새 보조 작업자나 새로운 장부 항을 자동 추가하지 않는다.

시나리오 ω의 실제 공급·수요 충격 확률 p_ω가 있을 때 기대 목적은 Σ_ω p_ω J_ω, 독립 Monte Carlo 시드에 동일 가중치를 주면 표본평균이다. 온라인 정책의 정보는 \mathcal F_t(시각 t까지 관측 가능했던 주문·재고·확정 메시지)로 한정한다. 미래 actual arrival을 이미 안 것처럼 순서를 결정하지 않는다. 공용 공급자나 트럭이 야기하는 상관 결품은 독립 베르누이 실패로 바꾸지 않는다. 출판 모형의 참고: https://doi.org/10.1016/j.ejor.2024.06.019 ; https://doi.org/10.1080/00207543.2024.2343819 ; 작업 제약 https://developers.google.com/optimization/scheduling/job_shop ; 프로젝트 전제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[제안] 생산 재순서화는 원래 재고와 생산능력·공간에서 배치의 착수 순서를 바꾸는 것. 라인사이드 버퍼 추가는 I(0), S, 보충/용량 정책을 바꾸는 별도의 처치이며, 물리 차체 버퍼 및 고객 주문 재할당 역시 별도 팔이다. 새로운 저장능력·부품 대체·설비 증설·트럭은 주 실험에서 금지. 참고: https://doi.org/10.1080/00207540701725067 ; https://biblio.ugent.be/publication/01KT6TGCD73CG2NGBQ0NGZ2CRY .

### 6.3 정답을 손으로 계산할 수 있는 새로운 반증 fixture

다음 숫자는 실측 또는 공개 데이터의 원래 값이 아니라 [제안/합성] 최소 회귀 테스트 입력이다. 모든 배치 1제품, 처리시간 1틱, r=0, 라인 하나, 셋업 0, T=4(틱 0,1,2,3에서 착수, t+1에 닫힘), 같은 틱 입고 후 착수, 원래 순서 A→B. 납기 A=3, B=3. 초기 재고 X=0,Y=1,C=2, t=2에 X=1 입고. A 필요량(X,C)=(1,1), B 필요량(Y,C)=(1,1). W=2, 최대 추월 1, A가 준비되면 우선 재삽입. 두 팔 모두 원래 demand와 납기 유지.

| 합성 검사 | Frozen (F) | Bounded (R) | 예상 판정 |
|---|---|---|---|
| H 이종 양성 | t=0,1 결품, A t=2 착수/3 닫힘, B t=3 착수/4 닫힘 | B t=0 착수/1 닫힘, t=1 결품, A t=2 착수/3 닫힘 | 정지 2→1, 정시 1/2→2/2, 두 주문 모두 완료. 생산능력·수요 보존 |
| N 동종 음성 (A와 B 모두 X+C 필요, t=2에 X=2 입고로 고정, N 안에서 동일) | t=0,1 결품, t=2,3 두 배치 착수 | 선두 불가일 때 뒤도 불가, 동일 | 정지 2→2, 동일 준비·착수·완료·재고. 물리적 차이가 있으면 구현 오류/가정 불일치 |
| 잠금 | B는 준비되나 순서를 잠그는 JIS 약속 존재 | B 우회 금지, F와 동일 | 새 JIS 위반 0 |
| 공용품 선점 | A가 기다리는 공용품 C가 타 공장 출고 확정으로 예약됨 | 예약된 C를 B에 쓰려는 후보 거절 | 예약을 뺀 실제 가용량으로 판단 |
| 반복 건너뛰기 | A의 X가 오지 않는 장기 결품 | 허용 추월/보류 만료 이후 새 우회 금지, A open 상태 유지 | 정지가 다시 발생하더라도 원래 수요·장부 보존 |
| 지평 말 | d=1, q=1인 C주문이 T까지 미완료 | 원래 납기·수량 그대로, 열린 작지 진단 기록 | 기존 닫힘식 지각 0일 수 있으므로 accrued late 하한 별도 기록 |
| 셋업/과부하 | B를 앞당길 경우 추가 셋업 또는 H/N 제약 위반 | 가능한 물리 순서만 수락 | 단순 Ready=true를 생산 feasible로 오인하지 않음 |

H에서 F의 B는 1틱 지각, R은 두 주문 정시. 이 fixture의 기존 장부에서 정지·닫힘 지각 두 항만 고려하면 차이는 −c_stop−c_late(q_B=1). 트럭 직접비·재고비 등은 이 작은 fixture에 지정하지 않았으므로 전체 J 개선 여부는 not found. 실제 29대 비교 결과라고 해석하지 않는다.

N에서 동일한 전체 배치 요구 벡터 a_k, 동등한 예약/품질/접근, 공개 상태의 공통 물리 조건이라면 R_i(t)=R_h(t)이다. R_h=0인 순간 다른 배치도 불가능하므로 우회 기회가 없다. 동일 처리시간/셋업, 동일 초기 상태와 외생 입고, 선두가 준비되었을 때는 동일하게 선두를 처리하는 정책에서 상태와 생산·정지가 귀납적으로 일치한다. 같은 제품군 이름만 같고 수량·예약·배치 크기가 다르면 해당 음성 대조가 아니다. 납기 우선순위만 바꾸는 다른 정책에서는 고객별 납기가 달라질 수 있으므로 물리 무효과와 서비스 지표 무효과를 구분한다. 근거: 내부 all-BOM 전제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 위 수식 및 합성 입력의 직접 유도. 유사한 공개 BOM 연산 참조 https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html .

## 7. 29대 최종 비교의 재현 패키지(제안, 실행하지 않음)

### 7.1 팔과 시드

[내부] 원래 사업 요구, 비용 장부, 법 제약, 외부 수요 고정. 다른 운송/복귀 레버는 변경하지 않는다. 현재 정책이 이미 EDD 외의 후보를 탐색하는지는 실제 엔진 버전에서 확인해야 하며 기존 보고서에도 미확인으로 기록됐다. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

| 팔 | 입력 | 순서 정책 | 역할 |
|---|---|---|---|
| H-F | 실제 이종 작지, 트럭 29대 | 봉인된 원래 순서 | 기전 대조 |
| H-C | 동일 H 입력/시드/차량 | 현재 제품의 실제 정책 | 제품 개선 판단의 대조(현재≠Frozen이면 반드시 별도) |
| H-R | 동일 H 입력/시드/차량 | 제한 탐색과 보류 재삽입, 원래 약속 보존 | 시험 정책 |
| N-F | 별도 동종 벡터 판, 차량 29대 | 고정 | 음성 대조 |
| N-R | 같은 N 입력/시드 | H-R과 동일 정책·상한 | 물리적 개선이 없어야 함 |
| H-X | 같은 H 입력/시드 | 무제한 건너뛰기 진단 팔 | 개선이 미완료/무한 지연에서만 나온다는 반증용, 채택 금지 |
| B (별도 선택) | 독립 대안 | 명시적 라인사이드 버퍼 변경 | 순서 정책 효과로 합산 금지 |

H-R 후보의 W,D_max,H_max 등은 공개 자료의 실측값이 없으므로 검증 인자로 사전 등록한다. 최초 W=1의 회귀 해시가 Frozen과 일치해야 한다. H/N 각각 동일 원래 수량, BOM, 원래 납기, 공개 시각, 29대의 초기 위치/상태, 동일 도크·법 제약·수요를 짝 단위로 고정한다. 외생 공급사 장애/수요/생산 충격은 사건 키/개체별 스트림으로 결합하고 내생적 보충·배송 경로는 실제 정책에 따라 달라질 수 있도록 한다. 동일 난수 시드 번호만으로 외생 사건이 동일함을 가정하지 않는다. 공통난수 근거: Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 .

주 실험 전에 고정 외생 입고 trace를 넣는 국소 open-loop 검산을 실행할 수 있다. 그러나 실제 효과 판정에는 공장 생산/소비→보충 요청→29대 배차→입고를 모두 되먹임하는 closed-loop를 반드시 사용한다. open-loop의 정지 감소만으로 다른 공장에 결품을 이전하지 않았다고 결론내리면 안 된다.

### 7.2 기존 장부, 서비스 및 종료 지평 감사

[내부 정의/유도] 원래 평가 경계의 유효 틱 t, 공장 p의 자재 부족으로 인한 기존 정지비 청구 표시 z_pt, 기존 단가 c_p^stop [G/(공장·틱)], 주문 i의 원래 납기 d_i, 닫힘 틱 C_i, 원래 주문 수량 q_i, 기존 단가 c_i^late [G/(수량·틱)]에 대해

$$
S_p=\sum_{t<T}z_{pt},\quad
J_{\rm stop}=\sum_p c_p^{stop}S_p,
$$

$$
J_{\rm late,closed}=\sum_{i:\text{closed by }T}q_i c_i^{late}[C_i-d_i]_+,
$$

$$
J_{\rm existing}=J_{\rm stop}+J_{\rm late,closed}+J_{\rm truck}
+J_{\rm inventory}+J_{\rm other}.
$$

t의 포함 경계 및 닫힘 처리 순서는 기존 엔진 기준으로 양쪽을 일치시킨다. 모든 기존 항을 그대로 사용하고 외부 데이터의 목적함수·화폐·비용을 넣지 않는다. D_T는 원래 납기가 판 내부에 있는 주문 ID 집합이며

$$
OTIF=\frac{\sum_{i\in D_T}1\{\text{closed by }T,\ C_i\le d_i\}}{|D_T|}.
$$

분모가 0이면 NA, 미완료는 분자 0. 원래 고객 납기를 수정하지 않으며, 단위수량 가중률로 대체하지 않는다. 원래 정시에 맞춘 ID가 새로 늦어졌는지도 별도 확인한다.

닫힘식 지각의 지평 말 회피를 검출하기 위한 별도 진단(원 장부를 변경하지 않음):

$$
U_T=\sum_{i\in D_T}1\{\text{open at }T\},\qquad
L_{\rm open,LB}=\sum_{i:\,r_i\le T,\ \text{open at }T}q_i c_i^{late}[T-d_i]_+.
$$

LB는 현재 이미 경과한 지각에 대해 원래 전체 주문 수량 기준 비용식의 하한이고, 미래 추가 지각이나 확정 비용은 아니다. 기존 J와 J_existing+L_open,LB를 나란히 보여주되 후자는 진단용 대안 장부. 원래 장부와 OTIF의 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 기존 상세 수식 및 종료 취약성 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

법 및 약속은 별도 hard gate. EU 판의 원래 법 감사 및 시작 이전 운전 기록을 유지한다. 법 원문 https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; 유럽위원회 안내 https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en . 공개 IRP/제약 벤치마크의 feasible 표기가 법 준수를 보증하지 않는다. 외국 판의 법 모델은 기존대로 유지하며 본 조사에서 각국 법 구현을 검증하지 않았다(not found).

### 7.3 재현성과 반증 규격

[제안] 아래 항목을 저장한다. 보고서 작성 외에 저장소 파일을 새로 생성하는 작업은 하지 않았다. 이 목록은 향후 재현 패키지 규격이다.

| 파일/자료 | 반드시 포함할 내용 |
|---|---|
| source_manifest.json | 원 URL, DOI, 다운로드 시각, 원본 파일명/해시, 라이선스, 자료 버전, 접근 제한, 변환 코드 SHA |
| baseline_manifest.json | 엔진 commit SHA, 판 ID, 24,780틱과 사건 순서, 29대 차량, 초기 재고·트럭·JIS·설비 상태 해시, 원래 비용계수, 법 감사 버전 |
| orders.csv / bom.csv | 원래 작지 ID, r,d,q, 목적지, BOM 버전 및 필요량, 원래 순위, 변경 금지 필드 해시 |
| exogenous_events.csv | seed, stable_event_key, 외생 수요/공급 충격, 공개/관측 시점, 분포/단위/근거 |
| decision_trace.csv | 시드/팔/틱/공장, 선두, 후보 준비 여부와 결품 품목, JIS 잠금, cumulative bypass, 보류/재삽입, 거절 사유 |
| stock_transport_trace.csv | 물류·생산 입출고 및 예약, 실제 입고/출고, 트럭/도크, 품목별 보존 잔차 |
| orders_outcome.csv | 원래 ID별 실제 닫힘, 잔량, 원래 due, 지각, 최초 보류·재삽입·대기 최대치 |
| ledger_by_plant_seed.csv | 기존 전체 장부 항, 각 공장 S_p, OTIF 분자·분모, 종료 U_T 및 L_open,LB, 법 위반과 JIS 위반 |
| paired_results.csv | 시드별 F,C,R 및 H-X, N-F,N-R의 차이, 정지·비용·OTIF·각 공장 및 주문별 새 악화, 통계 방법 |
| checker + fixtures | 소형 완전열거·독립 CP/재고검산, SAT/UNSAT/UNKNOWN, H/N·공용재고·종료·잠금·셋업·동일 틱 입고 |
| reproduce.md | 의존성/버전·실행 커맨드, seed 목록, 사전등록 계약, 튜닝/확인 분리, 실패 로그 |

공개 재현 패키지의 예시 출처: https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; 입력과 출력 분리 https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; 외부 검사기 및 실패 사례 https://roadef.org/challenge/2005/fr/resultats.php ; https://xcsp.org/competitions/ .

각 시드 s에서 Δ_s=Y_R,s−Y_F,s, 또는 실제 현재 정책과 R의 차이를 계산한다. 독립 시드 짝 n에 대해

$$
\bar\Delta=\frac{1}{n}\sum_s\Delta_s,\qquad
CI_{95\%}=\bar\Delta\pm t_{n-1,0.975}\frac{s_\Delta}{\sqrt n}.
$$

짝 분산 Var(R−F)=Var(R)+Var(F)−2Cov(R,F). 신뢰구간과 시드별 원시 결과를 함께 저장한다. 초기 탐색으로 15짝을 사용할 수 있으나 효과를 확인하기 위한 충분한 n이라고 주장하지 않는다. 실제 판정 마진은 기존 계약을 봉인하고, 튜닝 시드와 확인 시드를 분리한다. 이전 15짝 실험의 결과를 이번에 재활용하지 않는다. 근거: https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md .

[제안] 반증 조건:
- 어떤 공장 S_p가 증가하거나 원래 정시였던 고객 ID를 새로 놓치면, 강한 무이전·고객 약속 보존 주장을 지지하지 못한다. 합계의 감소가 개별 공장 악화를 감추지 못하게 한다. 시드별 엄격 판정과 통계적 비열등 판정은 구분하고 기존 계약을 우선한다.
- 기존 J의 동일 비용 또는 비증가 조건 아래 네트워크 정지 개선이 없다면 레버를 채택하지 않는다. 엄격 비증가를 증명하려면 ΔJ의 상측 신뢰한계≤0을 별도 목표로 둔다. 단순히 유의한 차이가 없다는 사실은 동등성을 입증하지 못한다. 사전 지정 비용 예산 또는 비열등 마진이 있는 기존 계약을 임의 수정하지 않는다.
- U_T, 잔량, L_open,LB, 재삽입 대기 최대치가 증가하거나 H-X에서만 개선이 나면 무한 보류/지평 말 회피를 의심하여 기각.
- 원래 JIS/납기 재작성, 주문 삭제/복제, 과부하/셋업·법 위반, 신규 버퍼·차량·운송 레버 혼입은 불합격.
- N-F/N-R의 기전상 Ready 기회가 0이 아닌 경우 먼저 실제 배치 요구량/예약/공개·처리시간을 점검한다. 동일성 전제가 확인되었는데도 물리적 이득이 있으면 코드/난수/정지 분류 오류로 판단한다.
- 여러 W 후보를 확인용 시드에서 비교한 후 유리한 것만 선택하지 않는다. 사전등록된 후보·마진, 모든 실패와 timeout을 보고한다.

근거: 프로젝트 판단 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 대회 평가 실패 https://roadef.org/challenge/2005/fr/resultats.php ; 재삽입 상충 https://doi.org/10.1080/00207543.2024.2343819 ; CRN https://doi.org/10.1287/mnsc.38.6.884 .

### 7.4 실행 결과와 미확보 데이터(정직한 결과표)

| 비교 | 실제 29대 시드 수 | 전 공장 정지 | 원래 OTIF | 기존 총비용 | 전가·법·JIS | 판정 |
|---|---:|---|---|---|---|---|
| H-F vs H-R | 0 | not found | not found | not found | not found | 미실행 |
| H-C vs H-R | 0 | not found | not found | not found | not found | 미실행 |
| N-F vs N-R | 0 | not found | not found | not found | not found | 이론상 물리적 동일성만 유도, 미실행 |
| H-X 반증 | 0 | not found | not found | not found | not found | 미실행 |

지정 OEM들의 생산 BOM, 원래 고객 작지별 공개/납기, 공급사 JIS 호출·동결·재확정 기록, 원시 재료 입고·정지·재삽입 trace, 29대 실제 엔진 실행 버전과 봉인된 시드별 입력 및 결과, 정확한 기존 판정 마진은 이번에 확보하지 못했다(not found). 본 보고서는 일반 채팅에서 공개 웹 조사와 검증 방법 설계를 수행한 것이며, 실제 엔진이나 공개 solver를 실행하지 않았다. 합성 fixture 값은 직접 유도한 예상값이다. 각 공개 아카이브의 체크섬 검증, 파일 정합성, 전용 라이선스, 패키지 동작 및 원 논문 수치의 독립 재현은 아직 수행하지 않았다. 원래 자료와 데이터 정책은 사용 전 다시 확인해야 한다.

## 8. 도입 순서 및 자산별 권리·증거 우선순위

아래는 [제안]의 실행 순서다. 기존 보고서의 일반 문헌 목록을 재정리하는 것이 아니라, 확보한 입력/정답/코드를 어떤 검증용으로 분리하여 쓸지에 대한 판단이다.

| 우선 | 자료 | 직접 도입 방식 | 권리·결함·미검증 |
|---|---|---|---|
| 1 | D09 PyCSP3 / T01 CP-SAT | 독립 순서/제약 checker, 작은 해 전수 비교 | MIT/Apache-2.0, 원본 제3자 데이터 권리 별도. 개별 파일·실행 미확인 |
| 2 | D01 level-storage | BOM 사용량·운반용기·공간 검산 | 아카이브 접근 실패, 정확한 크기/라이선스 not found |
| 3 | D08 Stockpyl / T02 SimPy | 결합 부품·다단계 재고·사건 보존 소형 reference | MIT, Stockpyl 잠재 코드 결함·사건 순서 차이 때문에 독립 검산 필수 |
| 4 | D02 ALFP 36개, D03 OEM 기반 12개 | 부품 공급 방식 및 작업 선후관계·공간 fixture | CC BY 4.0, 실제 BOM/고객 계약 없음. 합성/생성 데이터임 |
| 5 | D06 Renault IRP 71개 | 원 입력/해/검산·네트워크 운송 스트레스 | 코드 MIT, 데이터 라이선스 not found, 실제 다운로드·Julia 실행 미수행 |
| 6 | D10 ROADEF 대회/Revival | 미공개 검증, solver timeout/오류/비정상 해 회귀 검사 | 연구 목적 제공, A 집합 개수 상이, Revival PHP 오류, 배포권 not found |
| 7 | D07 PRP, D04 Kim, D05 ALS, D11 Brammer | 보충·셋업/혼류 과부하에 대한 보조 검증 | PRP/Kim 라이선스 not found, ALS 비상업용 안내, Brammer CC BY 4.0. 원형 그룹 분할 및 외부 수요 유지 |
| 8 | TAKT 실제 H/N 29대 짝 | 닫힌 네트워크 검증, 기존 장부와 고객 계약 그대로 | 내부 원시 자료/정확한 엔진 버전 및 실행 결과 not found |

권리 원문/근거는 각 자료 절의 URL 및 CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ , CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/ , Apache-2.0 https://www.apache.org/licenses/LICENSE-2.0 , MIT 구현 예 https://github.com/LouisBouvier/InventoryRoutingLNS.jl 및 https://simpy.readthedocs.io/en/latest/about/license.html . 오픈액세스 논문, 공개 다운로드, 공개 소스코드, 데이터 재배포 권한은 서로 다른 속성이다. 명시적 권리가 없는 자료는 링크와 provenance만 유지하고 제품 또는 공개 저장소로 원자료를 복사하지 않는 것을 제안한다.

## 9. 이 관점이 우리 경우에 바꾸는 것 → 출처

| 권고 / 변경 | 지지 출처 URL |
|---|---|
| 순서·옵션·고객 ID 제약을 독립 검사하고 미공개 실패·타임아웃 fixture를 포함 | https://github.com/xcsp3team/PyCSP3-models/tree/main/realistic/CarSequencing ; https://roadef.org/challenge/2005/fr/resultats.php ; https://developers.google.com/optimization/scheduling/job_shop |
| 부품 사용량 평준화만으로 충분하다고 보지 말고 기존 용기/공간 및 실제 가용 재고를 고정하여 검사 | https://assembly-line-balancing.de/further-data-sets/level-scheduling-with-storage-constraints/ ; https://doi.org/10.1080/00207540701725067 ; https://doi.org/10.17632/tjfdttxvd5.1 |
| 자동차 OEM 기반 선후관계와 BOM/JIS 약속을 별개 데이터로 관리 | https://data.mendeley.com/datasets/tsp5gfd559/1 ; https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ |
| BOM 결합·공용품 배분·사건 순서의 독립 검산 및 동종 음성 대조부터 통과 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/sim.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 공장 간 부족 이전을 별도 검증하기 위해 Renault의 공개 IRP 입력·해·MIT 코드 및 PRP 자료 재사용 | https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://chaireanalytique.hec.ca/en/codes-and-scientific-data/ |
| 실측 복구/JIS 로그 부재 시 잠금 유지; 보류 누적과 지평 말 미완료를 숨기지 않음 | https://doi.org/10.1080/00207543.2024.2343819 ; https://open.clemson.edu/all_dissertations/3414/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X023/webgpt.md |
| 29대 봉인된 H/N 짝 실험의 입력·해·검사기·전체 장부·법 감사·원래 납기를 패키지로 남기고 실제 결과가 없으면 not found | https://doi.org/10.1287/mnsc.38.6.884 ; https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
