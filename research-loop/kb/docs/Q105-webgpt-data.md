---
id: Q105-webgpt-data
question_id: Q105
domain: logistics
source: webgpt-data
title: 공용기 회수 실패와 순환 재고
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 귀로 화물과 회수 용기
---
# Q105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 폐루프 운반용기 필요량: 재사용 가능한 데이터와 검증 자산

조사 기준일: 2026-11-29. 조사 범위는 자동차 인바운드의 RTI(Returnable Transport Item), RTP(Reusable Transit Packaging), 빈 용기 재배치, 반복 사용 자산의 개체 단위 로그, 공개 검증 코드와 벤치마크로 한정한다.

## 0. 결론 및 기존 보고서와의 차이

기존 일반 조사본을 master에서 읽었다. 원본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q105/webgpt.md (읽은 blob SHA: eb138c2503f94c7f16c8e9da923975379d72f141). Little의 법칙, Cobb의 RFID 추정 및 손실·수리 모델, Na 등의 자동차 사례, Odette 규격, Lakhmi 등의 풀링 모델에 대한 일반 문헌 정리는 반복하지 않는다. 본문에서 해당 문헌을 다시 인용하는 곳은 데이터의 한계 또는 재현용 검산식에 필요한 경우이다.

**이번 시각에서 가장 중요한 새 발견은 Renault의 자동차 포장재 반환 물류 산업 인스턴스와 기준 해답 및 실행 코드가 공개되어 있다는 점이다.** 71개 인스턴스의 계산 실험을 재현할 수 있는 라이브러리가 존재한다. 다만 이는 공장으로부터 공급업체로 빈 포장재를 공급하는 IRP(inventory routing problem)이고, 개별 용기의 full→empty→repair→available 태그 로그는 아니다. 직접적인 자동차 운송·재고 결합 검증에는 강하지만, 전체 폐루프 fleet 크기의 실측 검증에는 불충분하다. 출처: Bouvier, Dalle, Parmentier & Vidal, 온라인 2023 / 권호 2024, Transportation Science 58(1), 131–151, https://doi.org/10.1287/trsc.2022.0342 ; 저자 공개본 https://arxiv.org/abs/2209.00412 ; 인스턴스 https://zenodo.org/records/8177237 ; 해답 https://zenodo.org/records/8177271 ; 코드 https://github.com/LouisBouvier/InventoryRoutingLNS.jl .

**실제 개별 식별자 기반 반복 사용 사례**로는 2026년 Penn State/Topanga 재사용 식기 연구의 바코드 대여·반납 자료가 있다. 논문은 22,904회 루프와 OSF 자료 위치를 명시한다. 그러나 공개 원시 파일의 실제 내용·개별 용기 ID 포함 여부·재사용 라이선스는 이번 접근에서 확인되지 않았다. 따라서 후보이지 바로 채택할 수 있는 개방형 자동차 데이터가 아니다. 출처: Hong, Dommer & Winterich (2026), Journal of Consumer Research, https://doi.org/10.1093/jcr/ucag007 ; https://osf.io/mbt9q/?view_only=4d680b5e31ce4b2fade25a9ce085f274 .

공개 자동차 인바운드 RTI 개체별 출고·반납·수리·손실·거리·수요 불충족을 동시에 제공하는 다운로드 가능한 데이터 및 명시적 사용 라이선스: **not found**. 조사한 공개 페이지에 대한 결론이지 전 세계에 데이터가 없다는 단정은 아니다. 대안은 (1) Renault의 산업 반환 인스턴스로 경로·재고 검증, (2) GS1 EPCIS 예제와 OpenEPCIS로 이벤트 검증, (3) 반복 사용 자산의 대체 관측 데이터로 체류시간 추정기 검증, (4) MARO·경진대회·독립 합성 fixture로 정책과 회계 검증, (5) 실제 공장 자료를 새로 수집해 외부 타당성 확인의 다섯 층이다.

### 조사 및 판정 규칙

- A: 직접 관련 산업 인스턴스·코드·해답이 실제 공개 페이지에서 확인됨. B: 관측 구조 또는 방법을 검증할 수 있는 다른 산업 자료. C: 표준 예제, 합성 자료, 독립 계산 도구. R: 논문 또는 요청 가능 데이터만 확인되어 재현에 추가 접근 필요.
- 공개 열람, 다운로드 가능, 상업적 재사용, 재배포 가능한 오픈 데이터는 서로 다르다. 라이선스 확인 불가는 not found로 기록한다. 코드 MIT/Apache 라이선스를 데이터에 전용하지 않는다.
- 출처 본문·저장소 README·공식 데이터 카탈로그·문서에서 확인한 규모를 사용한다. 바이너리 압축 파일 전체 다운로드·원시 행 검사·외부 라이브러리 설치 및 실행은 수행하지 않았다. Renault 공개 PDF의 페이지 스크린샷 요청은 실패했으나 본문 텍스트와 출판사·데이터 페이지를 읽었다. OSF는 접근 시 읽을 수 있는 파일 목록이 반환되지 않았다.
- 아래 합성 fixture는 본 보고서에서 직접 JavaScript로 실행하여 산출했다. 자동차 실측이 아니다. 본 프로젝트의 30초 tick, Leipzig 24,780 tick, 8.6일 내외, 비용 장부 및 paired-seed 비교는 질문과 내부 프로젝트 brief에서 제공한 조건이다. 별도의 공개 산업 사실로 취급하지 않는다.

## 1. 의사결정량을 데이터로 고정하기 — (a)

기존 일반 보고서의 물리적 fleet 정의를 유지하되, 검증용으로 다음 세 수량을 구분한다. 이 절의 식은 프로젝트용 명시적 정의이다. 산업적 근거는 Renault의 유형별·거점별·일별 반환재고 문제(https://arxiv.org/pdf/2209.00412), GS1의 returnable asset process(https://ref.gs1.org/guidelines/epcis-cbv/1.2.0/)이다.

| 의사결정/관측량 | 단위 | 관측 및 결정 시점 | 검증 범위 |
|---|---|---|---|
| 초기 물리 보유량 $F_{pr}(0)$ | 용기 개 | pool p·용기형 r별 실사 | 조달 및 풀 크기 |
| 즉시 사용 가능량 $A_{ir}(t)$ | 용기 개 | 공급사 i에서 비어 있고 검사 통과·사용 가능 | 포장 부족 |
| 빈 용기 재배치 $x_{ijr}(t)$ | 용기 개/운송 건 | 출발 직전 재고, 차량 여유, 알려진 일정 | 라우팅 |
| 신규 구매/대체 $B_{pr}(t)$ | 용기 개/이벤트 | 발주 시점, 도착 예정; 입고에서만 fleet 증가 | 손실 보충 |
| 순환 종료·검사 결과 | 개체-회차 | 이벤트 발생·시스템 수신 시점 | 체류, 손실, 수리 |
| 수요 $D_{ir}(t)$ | 용기 개/요청 | 필요한 부품 수량을 용기 규격·혼적 규칙에 따라 변환 | 서비스 분모 |

전용 용기는 lane별 할당량을 합산할 수 있으나 공유 pool에서 모든 lane에 동일 개체를 중복 계상하면 안 된다. 요청당 컨테이너 수를 예컨대 단일 품종·혼적 금지에서 $D=\lceil q/u_r\rceil$ (q: 부품 수, $u_r$: 해당 용기당 부품 수)로 정의하되, 혼적·다단 적재·접이식 빈 용기 등은 별도 packing constraint로 둔다. 실제 lane별 적재수·수리 가능률·접이식 비율의 공개 수치: not found. 운송 차량 수를 용기 fleet 크기로 해석하지 않는다. 이 구분의 산업 근거: https://doi.org/10.1287/trsc.2022.0342 및 https://www.mdpi.com/2071-1050/14/24/16796 .

의사결정 정보 집합 $\mathcal I_t=\{e:recordTime(e)\le t\}\cup\{\text{시점 t까지 수신한 발주·예측·차량 상태}\}$. 미래 실제 귀환시간, 미래 실제 수요, 아직 수신하지 못한 태그 판독을 사용하지 않는다. GS1 EPCIS의 eventTime과 recordTime 개념 및 산업 동적 IRP의 수요 예측/실제값 분리 참조: https://ref.gs1.org/standards/epcis ; https://arxiv.org/abs/2402.04463 (Greif, Bouvier, Flath, Parmentier, Rohmer & Vidal, 2024, arXiv preprint; 이 연구를 Renault 원 인스턴스의 실측 로그로 보지는 않는다).

권장 최소 관측 테이블(본 보고서 제안):

| 필드 | 정의 |
|---|---|
| asset_id, type_id, pool_id | 자산 고유 ID, 호환 용기형, 소유·공유 범위 |
| event_id, event_time, record_time | 중복 제거 키, 발생 시각, 결정 시스템 도달 시각 |
| location_id, from_id, to_id, movement_id | 거점, 출도착지, 차량 구간과 조인 |
| cycle_id, request_id | 개체의 반복 회차와 요청 연결; 부품 lot ID와 별개 |
| event_kind, load_state | issue, arrive, unload, empty_ready, empty_dispatch, inspect, repair_start/end, confirmed_loss, scrap, purchase_arrival 등; full/empty/unknown |
| observation_flag, reason_code | 실제 판독/추정/합성/검열 구분, 파손·분실·스캔 누락 등 |
| distance_km, route_leg_id | 실주행 또는 시뮬레이션 구간 거리, 동일 구간 중복 합산 금지 |
| requested_qty, fulfilled_qty | 미충족 포함한 요청 분모 및 충족 개수 |

GS1 예제와 구현 자료는 https://ref.gs1.org/docs/epcis/examples 및 https://ref.gs1.org/standards/epcis/artefacts 에서 얻는다. event_kind 등의 내부 문자열은 프로젝트 어휘이며 GS1 CBV 공식 문자열과 무조건 동일하지 않다. 부품 입고 후 lot identity가 없다는 기존 제약 때문에도 용기 엔티티는 별도로 보존한다.

## 2. 재사용 자산 카탈로그 — (d)

### 2.1 A1 — Renault의 산업 반환물류 인스턴스·해답·코드 (최우선)

Bouvier, Dalle, Parmentier & Vidal, Solving a Continent-Scale Inventory Routing Problem at Renault, Transportation Science 58(1), 131–151 (2024; 온라인 2023-10-31), DOI https://doi.org/10.1287/trsc.2022.0342 . 저자 공개본 v4 https://arxiv.org/abs/2209.00412 ; 본문 https://arxiv.org/pdf/2209.00412 .

| 자산 | 획득 경로 및 규모 | 라이선스/접근 | 검증하는 것 | 검증하지 못하는 것 |
|---|---|---|---|---|
| 입력 | https://zenodo.org/records/8177237 의 instances.tar.gz, 83.2 MB, MD5 5a557a2edd50bb308bf955f754b22503, v1, 2023-07-24 | Open 데이터 레코드 및 다운로드 링크 확인; 명시 라이선스 문자열은 이번 페이지 추출과 API 접근에서 not found. 원자료 재배포 전 확인 | 다중 거점·용기형·일별 반환 물량 및 용량 결합 | 개별 태그 이력, 손실·수리율 |
| 해답 | https://zenodo.org/records/8177271 의 solutions.tar.gz, 13.8 MB, MD5 3c8c66e0a567c818b6f60443d0e9087f, v1 | Open 레코드; 명시 라이선스 not found | 저자 알고리즘 및 비교 기준의 해답 검산 | 현장 실주행, 최적성 보증 |
| 코드 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; README의 71개 실험 사례, Manifest/Project 및 테스트 디렉터리 | MIT(코드); 상용 Gurobi 의존은 별도 확인 https://www.gurobi.com/ | 입력 파싱, 제약, 비용 및 LNS 기준 해답 | 30초 DES, 차량 고장, 물리 용기 손실 |
| 문서 | https://arxiv.org/pdf/2209.00412 의 모델·실험·부록 | 공개 열람; 코드와 별도 | 입력·해답 의미와 논문 결과 교차 확인 | BMW·Skoda·Toyota·Hyundai 실측 |

공장(부품 수령처)이 빈 포장재 release를 제공하는 depot, 부품 공급사가 포장재를 소비하는 customer인 **반환 방향 관점**이다. 논문은 약 600개 고객, 16개 depot, 30개 품목형, 21일 계획창과 최대 10일 수준의 이동을 설명한다. Zenodo 설명의 depot 평균은 15개이며, 논문 초록의 16개와 표현이 다르므로 각각 그대로 기록한다. 공개본 7장에서는 Julia/JuMP/Gurobi를 사용하고 90분 제한의 산업 계획 환경을 설명한다. 개별 트럭이 부족한 프로젝트와 달리 논문의 차량 fleet 가정은 동질적이고 수량 제한이 없다. 출처: https://arxiv.org/pdf/2209.00412 (서론·§7), https://zenodo.org/records/8177237 .

**검증할 입력 구조:** 일별 거점·품목별 초기 재고, release, demand, 차량 적재 관련 속성, 구간 거리·시간, 비용을 그대로 가져오는 어댑터를 먼저 만든다. 저자 문서의 시계와 이벤트 처리 순서를 고정하고, 재현하는 원본 문제에는 TAKT의 line-stoppage나 작업지시 지각 비용을 임의로 추가하지 않는다. 재고 전이의 일반적 검산식은 $I_{irt+1}=I_{irt}+R_{irt}+\sum_j a_{jirt}-\sum_j x_{ijrt}-U_{irt}$ (I: 가용 빈 포장재, R: 외생 release, a: 도착, x: 출발, U: 실제 소비; 모두 개/일 구간)이다. 이는 검산용 재정의이며 원 논문의 shortage/초과재고 비용 정의와 정확한 일중 사건 순서는 논문 및 코드로 맞춘다. 실제 폐루프를 만들 때는 외생 release를 내부 full→empty 전환으로 바꾸고, 원본과 동일 문제로 취급하지 않는다.

코드 README에 명시된 재현 절차:

```sh
git clone https://github.com/LouisBouvier/InventoryRoutingLNS.jl.git
cd InventoryRoutingLNS.jl
julia --project=. -e 'using Pkg; Pkg.instantiate(); include("test/run_example.jl")'
# 전체 재현은 test/main.jl (시간과 솔버 자원 별도 필요)
```

README는 인스턴스 자동 다운로드와 기준 해답 비교를 안내한다. 실제 사용 시 Julia/패키지/솔버 버전, Gurobi 라이선스, 입력 SHA256 및 공개 MD5, CPU 제한을 manifest에 고정한다. 실행·설치 성공은 이번 조사에서 not found(직접 실행하지 않음). 특정 입력 파일의 원시 필드명·실제 행수는 archive 미검사로 not found. 가장 작은 사례부터 비교하고 전체 71개에 확장한다. 출처: https://github.com/LouisBouvier/InventoryRoutingLNS.jl .

**알려진 한계:** 역방향만 외생 공급·수요로 표현하는 IRP이므로 완전한 RTI 물리 수명 모델이 아니다. 공개 해답이 참 최적해라는 뜻도 아니다. 원 논문 부록은 긴 600분 실행에서 90분 대비 20개 사례 평균 비용 4% 추가 감소를 보고하므로 시간 제한을 고정해야 한다. 일부 hyperparameter도 전체 71개를 활용해 선정되므로 공개 자료에 대한 새 분할의 독립성은 별도로 관리한다. 교통 혼잡에 따른 출발 시간별 이동시간 변화는 원 연구에서 제외된다. 출처: https://arxiv.org/pdf/2209.00412 (§1, 부록 E–F). 데이터 오류 목록 및 자동차 개체 태그 측정 정확도: not found.

### 2.2 C1 — Microsoft MARO: Container Inventory Management

Microsoft의 MARO는 항만과 선박 사이의 컨테이너 흐름·빈 컨테이너 재배치를 시뮬레이션하는 코드이다. 관련 연구: Li, Zhang, Bian, Tong & Liu (2019), AAMAS, A Cooperative Multi-Agent Reinforcement Learning Framework for Resource Balancing in Complex Logistics Network; Shi, Wei, Zhang, Ni, Jiang, Bian & Liu (2021), AAMAS, Cooperative Policy Learning with Pre-trained Heterogeneous Observation Representations. 코드와 문서: https://github.com/microsoft/maro ; https://github.com/microsoft/maro/blob/master/maro/README.rst ; https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst .

- 획득: git clone 또는 README의 pip install pymaro. 문서상 별도 입력 처리 없이 topology를 지정할 수 있으며 4·5·6항만 toy 및 22항만 global topology를 제공한다. global은 2019년 1~10월 WTO 교역 비중 기반 생성 사례이다. 코드 라이선스 MIT; 개별 외부 원천 데이터의 라이선스 및 실측 원시 레코드의 크기는 not found.
- 모델: 화주 보유·운송·수하인 보유 후 재가용, 빈 용기 load/discharge, 항만/선박의 남은 용량. 주문 생성 및 반환 시차의 합성 상태전이 검증에 사용 가능하다. 상태/행동의 시점 명시, 제한 용량, 재배치 없음·무작위 정책 비교를 재현하는 데 적합하다.
- 알려진 제한: 항만 단위 집계, 일 단위 tick 및 합성 수요이므로 자동차 30초 tick 및 공장 도크의 개체별 dwell과 repair/손실을 실측하는 데이터는 아니다. 수요·반납을 완전히 독립적으로 추출할 수 있는 원시 RFID 로그는 not found. 설치 지침에 오래된 Torch 버전이 포함되어 있으므로 환경 고정 및 최신 환경 호환성 시험 필요. 소스의 오픈 라이선스가 WTO 데이터 이용 허락을 대신하지 않는다.

문서에 보고된 1,120일(tick=day) 실험 중 toy.4p_ssdd_l0.0 비교(숫자는 원 문서의 shortage 및 repositioning number 단위이며, 거리 아님):

| 정책 | 총 requirement [개] | resource shortage [개, 문서 집계] | repositioning number [개, 문서 집계] |
|---|---:|---:|---:|
| 재배치 없음 | 2,240,000 | 2,190,000 | 0 |
| 무작위 재배치 | 2,240,000 | 1,497,138 ± 30,423 | 4,185,080 ± 185,140 |

출처: https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst (Naive Baseline). ± 통계량의 정확한 정의와 반복수는 이 표에서 확인되지 않아 not found. shortage 감소가 과도한 이동 증가를 상쇄하는지는 이 표만으로 결정할 수 없다. 컨테이너-km는 이동 수에 거리까지 곱하여 별도 산출해야 한다.

```python
from maro.simulator import Env
env = Env(scenario="cim", topology="toy.5p_ssddd_l0.0",
          start_tick=0, durations=100)
metrics, event, done = env.step(None)
while not done:
    metrics, event, done = env.step(None)
print(env.metrics)
```

위는 공식 README의 인터페이스를 이용한 재현 진입점이지 실행 결과가 아니다. 100일 예제를 1,120일 공개 기준표와 직접 비교해서는 안 된다. 먼저 no-action 재현, 그 후 동일 topology/seed 및 기간으로 random과 새 정책 비교를 권한다.

### 2.3 B1/R1 — 바코드로 확인한 실측 재사용 식기 루프: Penn State/Topanga

Yuly Hong, Sara Loughran Dommer & Karen Page Winterich (2026), Received! How Acknowledgment Increases a Company’s Sustainability Image and Drives Repeat Customer Participation in Take-Back Programs, Journal of Consumer Research, ucag007, https://doi.org/10.1093/jcr/ucag007 . Study 7 및 Data Collection Statement. 자료: https://osf.io/mbt9q/?view_only=4d680b5e31ce4b2fade25a9ce085f274 .

| 항목 | 확인된 내용 |
|---|---|
| 관측 | 대여 시 사용자 QR과 용기 바코드, 반환 시 바코드 스캔; 대여·반납 타임스탬프 |
| 표본 | 710명, 22,904개 완료 루프; 관측 2024-01-27~2025-05-09, 참가자-일 패널 332,990행 |
| 운영조건 | 반환 기한 3일, 14일 미반환 시 5 USD 부과, 연구는 3일 이내 반환 80%라고 보고 |
| 접근 | 논문에 OSF 프로젝트 링크 명시; 이번 도구에서는 파일 목록을 읽지 못함 |
| 라이선스 및 파일 바이트 | not found |
| 직접 적용 가능성 | 접근 및 사용권이 확인되면 checkout→return 시간 분포 및 검열 처리 코드 검증 후보 |
| 결함·제한 | 반환 이벤트 일괄 등록, 5분 이하 루프 제외, 이전 및 실험기간 이용자 선택; 논문의 loops 데이터 설명은 사용자 ID와 시각이고 자산별 바코드가 원시 파일에 남아 있는지 not found |

출처: https://doi.org/10.1093/jcr/ucag007 (Study 7). 80%라는 수치는 논문의 운영 설명을 따른 것이며 정확한 원시 분모를 재계산한 것이 아니다. 반납은 세척 완료/재가용이 아니며, 고객 행동 및 보증금의 결과를 자동차 JIT 협력사에 이식할 수 없다. 원시 미반환 전체 대여 건, 확인 분실, 세척·수리 시작/종료, 거리: not found. 데이터 사용 조건 확인 전 사용자 식별 데이터를 내려받거나 재배포하지 않는다. 실제 자동차 로그 부재라는 결론을 뒤집는 자료가 아니라 **현실의 태그 기반 귀환 관측이 가능한 다른 분야의 접근 후보**이다.

### 2.4 B2 — 반복 사용 자산의 공개 개체별 관측: Chicago Divvy / Capital Bikeshare

Chicago 공식 데이터 포털: https://data.cityofchicago.org/Transportation/Divvy-Trips/fg6s-gzvg/about_data . 2013–2019 기간의 trip-level 21.2M행, 18열로 표시되고 BIKE ID, 시작·종료 시각, 시작·종료 정류장, 초 단위 duration 등이 존재한다. Export 또는 포털 제공 API로 획득한다. 운영사 데이터 제공 페이지 https://divvybikes-marketing.lyft.net/system-data ; 약관 https://divvybikes.com/data-license-agreement . 공개 포털과 운영사 파일의 제공 조건을 구분하여 사용권 확인 후 분석한다. 운영사 약관은 제한적 사용권이며 독립 데이터 재배포, 고객 식별 시도, 비인가 추출 등 제한이 있다. 원자료를 GitHub에 재배포하지 않는다.

Capital Bikeshare 공식 페이지 https://capitalbikeshare.com/system-data 역시 이전 trip 형식에 Bike Number, 시각·정류장 필드를 명시하고 있다. 월별 다운로드; 실제 파일별 bike ID 보유 여부를 header에서 확인할 것. 행수/압축 바이트는 이번 조사에서 not found; 해당 사이트의 Data License Agreement를 따라야 하며 라이선스 세부 원문은 이번에는 확인하지 못했다. 이 두 자산을 모두 사용할 필요는 없으며 명확한 개체키가 있는 Chicago 역사 자료가 우선이다.

재사용 가능 테스트: 같은 bike ID의 연속 trip을 연결하여 이용시간, 정류장 연속성, 관측창 종료 후 미관측, 개체별 이벤트 정렬을 시험한다. $g_k=start_{k+1}-end_k$ [초]는 두 관측 여행 사이의 공백이지 실제 정류장 가용 dwell을 반드시 의미하지 않는다. $dest_k\ne origin_{k+1}$ 이면 관측되지 않은 이동 가능성이 있으므로 이를 repair 또는 loss로 단정하지 않는다.

**알려진 결함:** 운영사 페이지는 직원의 정비·검사 여행 및 60초 미만 여행을 제거했다고 명시한다. 최신 운영사 schema에는 역사 파일의 물리 bike ID와 같은 열이 항상 존재하지 않는다. 이동 경로 실측 거리, 실패한 대여 시도, 정비 중 개체 상태, 분실 확정 여부, 재배치 차량 기록은 이 trip 자료에서 not found. 사람의 교통 수요와 자동차 용기 수요의 동질성을 주장할 수 없다. 출처: https://data.cityofchicago.org/Transportation/Divvy-Trips/fg6s-gzvg/about_data ; https://divvybikes-marketing.lyft.net/system-data ; https://capitalbikeshare.com/system-data . 용도는 **태그 관측 정렬·누락·분포 추정의 방법 검증**, 자동차 fleet 수량의 보정이 아니다.

### 2.5 B3 — 실제 재사용 컵 재고수지의 집계 수치

Valdonė Šuškevičė & Jolita Kruopienė (온라인 2020-12-29, 권호 2021), Improvement of Packaging Circularity through the Application of Reusable Beverage Cup Reuse Models at Outdoor Festivals and Events, Sustainability 13(1), 247, https://doi.org/10.3390/su13010247 ; https://www.mdpi.com/2071-1050/13/1/247 .

리투아니아 7개 여름 행사에서 3개 재사용 모형을 비교한 공개 논문이다. §3.1.2는 행사 전체 컵의 손상·손실 합계 13.92%, 파손되어 재활용으로 보내진 비율 8.18%, 미반환 분실 5.74%를 보고한다. 분모는 논문 행사 재사용 컵 자료의 집계 기준으로, 자동차 1회 운송당 손실 위험률이나 연율이 아니다. 상세한 모집단별 원시 개체 기록, 기계 판독 가능한 raw dataset 및 라이선스는 not found. 논문 본문 표·그림에 접근할 수 있으나 논문 공개 라이선스와 데이터 자체의 재배포 권리는 별개이다.

사용 가치: 집계 유실과 파손 폐기를 분리하는 재고수지의 단위·합계 검산 및 정성적 stress scenario. 수리 가능량·수리시간은 not found이며 이 연구의 파손 폐기를 수리율로 치환하면 안 된다. 행사의 일회성 방문자 행동·반납 인센티브는 기업 간 폐루프와 다르므로 5.74%나 13.92%를 BMW/현대 용기 분실률로 사용하지 않는다.

### 2.6 C2 — GS1 EPCIS/CBV의 기계 검증 자료

GS1, EPCIS/CBV Implementation Guideline 1.2(2017), returnable asset management의 표 5-18~5-19: https://ref.gs1.org/guidelines/epcis-cbv/1.2.0/ . GRAI를 이용해 생성·빈 자산 수취·검사·수리·폐기·세척·재고 투입·피킹·빈 자산 발송의 V1~V9 이벤트를 보여 준다. 이는 9개 업무 단계의 예시이지 9개의 실측 용기나 실측 시간자료가 아니다.

- 규범 파일: https://ref.gs1.org/standards/epcis/artefacts (열람 시 EPCIS 2.0.1/CBV 2.0.0 표기). JSON Schema, SHACL, XSD, JSON-LD context, REST OpenAPI 등을 내려받아 schema 검사를 수행한다.
- 비규범 예제: https://ref.gs1.org/docs/epcis/examples ; XML/JSON/JSON-LD 예제. 이 예제의 총 건수·전체 바이트 및 구체 재배포 라이선스는 not found. 예제는 실제 관측이 아니다.
- 개발 저장소: https://github.com/gs1/EPCIS ; https://github.com/gs1/EPCIS/blob/master/JSON/README.md . 공개 개발 초안과 examples는 정식 표준을 대체하지 않는다. 저장소 LICENSE 파일 확인 후 사용하고 이번에 라이선스 전문을 검증하지 못했으므로 not found로 기록한다.
- 실행 도구: https://github.com/openepcis 및 https://openepcis.io . 공개 프로젝트 안내는 Apache 2.0의 open-core 도구, EPCIS test-data generator, test resources, schema validation, repository CE를 명시한다. 각 개별 저장소의 고정 버전·라이선스를 재확인한다. 테스트 이벤트 생성량은 사용자가 정하는 것이며 실측 데이터 규모는 not found.

유용한 독립 검증은 동일 GRAI의 중복 이벤트, 불가능한 상태전이, recordTime 지연, 출도착 역전, 폐기 후 재사용 금지를 검출하는 것이다. Schema 통과만으로 물리적 재고 보존이나 정확한 손실 추정이 보장되지 않으므로 상태 머신 검사를 추가한다. 기존 Odette 기반 일반 보고서가 물리 식별 표준을 이미 다뤘다면 이번에 추가하는 것은 자동 검증 가능한 schema·test generator·API이다. 특정 실제 RFID 판독 누락률, 공장별 dwell 분포, 거리: not found.

### 2.7 C3 — ROADEF/EURO 2016 Air Liquide 산업 IRP 경진대회

주최 ROADEF/EURO, Air Liquide, 2016, https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/finalResults.php ; https://roadef.org/challenge/2016/en/QualifResult.php . 공개 인스턴스, checker, 결과 순위가 존재한다. Version 2의 A(v2.1), B(v2.5), 당초 숨겨진 X, checker v2.2를 제공한다. 최종 결과 페이지에는 B+X 20개 인스턴스(V_2.12~V_2.31)와 30분 CPU 제한 비교가 표시된다. 초기 qualification 결과는 11개 instance를 표시한다. 구버전과 새 버전의 결과를 섞지 않는다. 다운로드 페이지에서 각 묶음과 checker를 얻는다. 공개 접근은 확인했으나 데이터·checker의 명시 재배포 라이선스 및 archive 용량은 not found.

자동차 용기 자료가 아닌 단일 상품 재고 라우팅 산업 문제이다. Renault 논문도 이 문제와 자사의 다품목 문제를 구분한다(https://arxiv.org/pdf/2209.00412). 독립 checker로 제약을 검증하고 숨은 인스턴스에서 평가하는 경진대회 운영 방법은 차용 가능하다. 개별 용기의 회전, 손실, 수리, empty-container-km, 자동차 공장 정지 비용의 직접 검증은 불가능하다. 본 연구에서는 X를 tuning에 사용하지 않는 사후 holdout 규칙을 채택할 수 있지만 이미 공개된 X는 진정한 비공개 blind test가 아님을 표시한다.

### 2.8 C4 — 오픈소스 독립 추정기 및 라우팅 검증기

| 자산 | 접근·라이선스·규모 | 검증 | 한계와 알려진 제약 |
|---|---|---|---|
| lifelines (Cameron Davidson-Pilon) | https://github.com/CamDavidsonPilon/lifelines ; MIT: https://github.com/CamDavidsonPilon/lifelines/blob/master/LICENSE ; pip install lifelines; RTI 실측 건수 not found | 검열 생존분포 및 경쟁사건 누적발생 | AalenJohansenFitter는 동률 시간에 jitter를 가하므로 30초 tick 다수 동률에 주의; seed 고정 및 그룹화된 정확한 검산기와 비교. https://lifelines.readthedocs.io/en/latest/fitters/univariate/AalenJohansenFitter.html |
| PyVRP (Niels Wouda, Leon Lan, Wouter Kool 및 기여자) | https://github.com/PyVRP/PyVRP ; MIT https://github.com/PyVRP/PyVRP/blob/main/LICENSE.md ; pip install pyvrp; 벤치마크 https://pyvrp.readthedocs.io/en/stable/setup/benchmarks.html ; RTI 실측 규모 not found | 동시 수거·배송, 적재 용량, time window, 다거점의 고정 시점 route 비용 검산 | 재고와 용기 수리/손실의 시계열 결합은 외부 DES 필요. 공식 문서상 EU/US 운전자 휴식 자동계획은 Enterprise 기능이므로 무료 코드가 이를 자동 보증하지 않음. https://pyvrp.org/ |
| OpenEPCIS | Apache 2.0 open-core, 위 2.6절 https://github.com/openepcis | event capture/query, 합성 이벤트 및 schema | 상용판 기능과 공개판 구분; 모델 정확도 증명 아님 |

이들을 TAKT TypeScript 엔진의 필수 런타임으로 편입할 필요는 없다. 버전 고정한 독립 offline oracle로 먼저 사용한다. 소스 코드 결함 전체 목록 및 이번 환경에서의 설치 성공: not found.

### 2.9 R2 — 관련 연구이지만 아직 독립 실행 자료가 없는 후보

Guzmán, Andrés & Poler (2026), Hybrid MILP-deep reinforcement learning approach for reusable container flows in the automotive industry, International Journal of Production Economics 295, 109927, https://doi.org/10.1016/j.ijpe.2026.109927 . 합성 stable/peaks/volatile 시나리오, 자동차 2차 공급사의 생산 순서·반환량과 초기 빈 RTI 재고를 결합한다. 논문은 데이터 요청 제공 조건을 명시한다. 코드 저장소, 완전한 인스턴스 묶음의 공개 라이선스, 원시 태그 자료, 독립 다운로드 파일 크기: not found. 시나리오 구성 참고로만 사용하며 수치 성능을 재현했다고 주장하지 않는다.

또한 기존 보고서에서 이미 인용한 Cobb (2016) 태그 연구 https://doi.org/10.1080/00207543.2016.1162920 와 Giubilato, Zhang & Alfieri (2019), IFAC-PapersOnLine 52(13), 325–330, https://doi.org/10.1016/j.ifacol.2019.11.127 는 자동차 또는 RTI 태그 연구의 직접적 선행 근거이다. 공개 원시 태그 자료의 파일·크기·라이선스는 이번에도 not found. 실제 자동차 데이터 확보를 위한 문의 후보로 유지한다.

## 3. 데이터로 검증할 모델 — (b)

### 3.1 보존식과 가용성: 독립 검산기의 최소 요구

아래는 기존 방법론을 실제 데이터 재현으로 연결하기 위한 프로젝트용 모델이다. 출처 근거: Cobb의 손실·수리 모형 https://www.sciencedirect.com/science/article/pii/S1366554515301848 (2016, Transportation Research Part E 86, 53–68), Renault 일별 재고 https://arxiv.org/pdf/2209.00412 , GS1 이벤트 모델 https://ref.gs1.org/guidelines/epcis-cbv/1.2.0/ .

$$
F_{pr}(t+1)=F_{pr}(t)+B_{pr}(t)-L_{pr}(t)-S_{pr}(t)+M^{in}_{pr}(t)-M^{out}_{pr}(t)
$$

B는 신규 입고, L은 확인 분실, S는 폐기, M은 pool 경계를 넘는 이관(개/tick). 내부 재배치는 fleet를 변화시키지 않는다.

$$
F_{pr}(t)=\sum_i(A_{ir}+P_{ir}+W_{ir}+J_{ir})+\sum_e(V^{full}_{er}+V^{empty}_{er})
$$

A: 사용가능 빈 용기, P: 포장·적재 또는 사용 중, W: 회수 대기·검사 대기, J: 수리 중, V: 운송 중. 각 시점의 상태는 상호배타적이어야 한다. 위치 불명이나 판독 지연은 미관측 상태 U로 별도 추가하여 수지에 포함하며, 확인 분실과 구분한다. 모든 항의 단위는 용기 개이다. 위 식은 U=0인 완전 관측 fixture의 기본형이다. 음수·중복·누락 수지는 즉시 실패 처리한다.

정상상태 baseline $F_0=\lceil\lambda E[T]\rceil$은 개/시간 × 시간으로 평균 순환 점유량의 근사이다. Little (1961), Operations Research 9(3), 383–387, https://doi.org/10.1287/opre.9.3.383 . 실제 finite horizon에서 손실 상태가 흡수 상태이면 단순 평균 식을 안전재고 보증으로 해석할 수 없다. 비교 가능한 재고 확보 단위의 실제 수요와 회복기간을 정의하고 초기 파이프라인을 통제한다.

### 3.2 태그 자료의 손실·수리·체류 추정

발행 시각 $s_i$, 마지막 재가용 시각 $a_i$, 관측 종료 H, 경쟁사건(회복 또는 확인 영구손실) 시각 $l_i$가 있을 때 관측값 $y_i=\min(a_i,l_i,H)-s_i$ [tick 또는 시간] 및 이벤트 종류 $\delta_i\in\{0,1,2\}$ (0 우측 검열, 1 재가용, 2 영구 손실/폐기)를 구성한다. 수리 대상은 수리 완료 시 회복하며, 검사→수리 시작 및 시작→종료 시간을 별도로 보존한다. 발행 이전에 이미 순환 중인 개체는 시작 시점의 age 정보를 포함하거나 별도 좌측 절단 처리한다.

검열 자료에서 회복과 손실을 경쟁사건으로 다루는 독립 검산식(집계 시각별 risk set):

$$
\hat S(t)=\prod_{u\le t}\left(1-\frac{d_1(u)+d_2(u)}{Y(u)}\right),\qquad
\hat C_j(t)=\sum_{u\le t}\hat S(u^-)\frac{d_j(u)}{Y(u)},\quad j=1,2.
$$

Y(u): 직전 아직 사건을 겪지 않은 관측 회차 수, $d_j(u)$: 시각 u의 유형 j 사건 수(개체-회차), S: 두 사건 중 아무것도 아직 발생하지 않을 확률, C: 누적발생 확률(무차원). 동일 시각 event 처리/검열 순서를 사전 고정한다. 표준 Aalen–Johansen 경쟁위험 방법의 검증 구현 문서 https://lifelines.readthedocs.io/en/latest/fitters/univariate/AalenJohansenFitter.html . 단순 Kaplan–Meier에서 손실을 무조건 검열로 취급하면 실제 회복확률을 과대 추정할 수 있다. 반대로 tag 누락을 영구손실로 계상하면 손실을 과대 추정한다. Cobb (2016), International Journal of Production Research 54(14), 4356–4367, https://doi.org/10.1080/00207543.2016.1162920 는 partial tagging과 장기 회차 보정의 선행 근거이다.

- 수리 발생률 $\hat p_{rep}=n_{repair\ required}/n_{inspected}$, 분모는 검사 완료 개수, 수리가능 여부와 구분.
- 확인 손실 누적발생 $\hat C_2(\tau)$, 분모는 회차별 risk set. 기간 단위 사망위험과 연간 보유량 손실률을 섞지 않는다.
- 수리 dwell $T_{rep}=t_{repair\ end}-t_{repair\ start}$ [tick]. 검사 대기, 수리 대기, 실제 수리 각각 별도 정의하며 미완료는 우측 검열.
- 누락 판독률은 전수 진실 자료에 접근한 경우에만 $p_{miss}=n_{missed\ expected\ reads}/n_{expected\ reads}$로 검산한다. 실제 태그 자료만으로 기대 판독 총수를 알 수 없는 경우 not found.

독립 censoring 가정, 위험집합의 정의, 반복 회차의 개체 내 상관과 같은 거점의 공동 충격을 검토한다. 불확실성은 개체·lane·날짜 블록 단위 재표본화 등으로 보존하되 적용 방식과 분모는 사전 등록한다. 자료에 미확인 손실이 많으면 영구손실률 식별 자체가 어려울 수 있다. 결과는 점추정 외에 '미확인 모두 지연'과 '미확인 모두 손실'의 경계 또는 독립 실사와 함께 표시한다. 관련 구현 제약: lifelines의 tied-time jitter 문서 https://lifelines.readthedocs.io/en/latest/fitters/univariate/AalenJohansenFitter.html . 원 논문의 RTI 태그 원시 데이터는 not found이므로 실제 fitting 결과를 보고하지 않는다.

### 3.3 분포 기반 재고 정책의 관측 계약

동일 반환 정책 R과 동일 초기화 규칙에서, 후보 정수 fleet F에 대해 요청 부족을 평가하고 목표 기준을 만족하는 최소 수량을 선택한다.

$$
F^* = \min\{F\in \mathbb Z_{\ge0}:\widehat{\Pr}(CS(F,R)>0)\le\alpha,\ 
\widehat{E}[CS(F,R)]/\widehat{E}[D]\le\epsilon\}
$$

여기서 CS는 한 run의 최초 요청 미충족량, D는 동일 run의 전체 요청 개수, $\alpha$는 run 단위 shortage 허용확률, $\epsilon$은 수량 기준 불충족 비율 한계. 두 기준은 별개이며 사업 요구에서 정한다. Monte Carlo 추정치는 유한 표본이고 보증이 아니다. 8.6일 평가창에서의 최적 초기 수량과 다년 수명기간 총 구매량은 다른 의사결정이다.

fleet을 늘려도 라우팅이나 우선순위가 달라져 shortage의 단조성이 항상 성립한다고 전제하지 않는다. 소규모 grid에서 단조성 검사 후 탐색 가속 여부를 결정한다. 실제 손실·수리·재배치·대기 joint distribution을 추정할 원시 자료가 없다면 $\hat F^*$의 현실 보정은 not found이며, 합성 parameter sweep으로만 표시한다. 이 정책의 구조적 근거는 기존 Cobb 모형, MARO의 상태·행동, Renault의 재고 라우팅에 있다: https://www.sciencedirect.com/science/article/pii/S1366554515301848 ; https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst ; https://doi.org/10.1287/trsc.2022.0342 .

## 4. 보고된 수치와 적용 가능성 — (c)

이번 표는 일반 조사에서 이미 제시한 Na/Lakhmi 수치를 재나열하지 않고, 공개 재현 자산에서 확인한 숫자 중심으로 구성했다. 용기 수 또는 용기 부족, 여행 수, 기간, 바이트는 서로 다른 분모이므로 통합 평균을 만들지 않는다.

| 수치 | 단위 및 조건 | 전이 가능성 | 근거 URL |
|---|---|---|---|
| Renault 71개 | 계산 인스턴스 수, 코드 README | 경로·재고 알고리즘 시험 수; 실측 용기 수 아님 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| Renault 약 30종, 600 고객, 15~16 depot | 유형·거점 수, Zenodo와 논문 표기의 차이 | 산업 네트워크 규모 및 다품목 적재 제약 | https://zenodo.org/records/8177237 ; https://arxiv.org/pdf/2209.00412 |
| Renault 21일, 이동 최대 10일 | 계획창/이동일, 유럽 규모 | 8.6일 run에서 미완료 운송·terminal state 보존 필요성의 시험; 거리 및 체류 파라미터 전이 불가 | https://arxiv.org/pdf/2209.00412 |
| MARO 4·5·6·22 항만, 1,120일 | toy/global topology; 합성 tick=day | 빈 자산 재배치 비교 및 규모 stress; 자동차 dwell 아님 | https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst |
| Topanga 22,904 루프, 3일, 80% | 완료 루프 수, 기한, 논문 보고 반환 비율; 식기 | 타임스탬프 기반 회복 분포 접근 후보; 분모·미반납 건 원자료 확인 전 재산출 금지 | https://doi.org/10.1093/jcr/ucag007 |
| Divvy 21.2M행·18열, 2013~2019 | 역사 trip records | 개체키 연속 관측 및 시간 공백 검산; 용기 손실/정비로 치환 불가 | https://data.cityofchicago.org/Transportation/Divvy-Trips/fg6s-gzvg/about_data |
| 리투아니아 행사 5.74% 미반환, 8.18% 파손 폐기 | 전체 행사 집계 reusable cup 수 기준, 7개 행사 | 분실과 폐기의 집계 분리 참고; 자동차 수리 또는 회차별 손실률 아님 | https://www.mdpi.com/2071-1050/13/1/247 |
| 자동차 lane별 실제 물리 fleet 수·재가용 dwell P50/P90/P95·수리시간·분실률·태그 누락률 | 개, 일 또는 tick, 기간·회차별 분모 | BMW Leipzig/Regensburg, Skoda Mlada Boleslav, Mikawa, Asan, Spartanburg별 공개 원시자료 not found | 직접 관련 문헌은 https://doi.org/10.1080/00207543.2016.1162920 ; https://doi.org/10.1016/j.ifacol.2019.11.127 ; 공개 Renault 자료는 해당 개체 필드가 아니라 IRP |

확립된 것은 데이터 구조·공개 파일 존재 및 각 원 연구가 보고한 조건이다. 다른 산업 수치의 전이, 합성 수요의 현실성, 안전재고 목표의 적정성은 확립되지 않았다. 특히 위의 행사 손실률 및 식기 3일 기한을 자동차 simulator default로 채택하지 않는다.

## 5. 실행 가능한 최소 비교 — (e)

### 5.1 지표 계약: shortage와 empty-container-km

용기 부족은 부품 부족과 구분한다. 최초 요구량 $D_{ir,k}$와 해당 요구 이벤트에서 즉시 충족한 $Q_{ir,k}$를 모두 기록한다.

$$
CS^{new}=\sum_{i,r,k}(D_{ir,k}-Q_{ir,k}),\qquad
Fill=\frac{\sum Q_{ir,k}}{\sum D_{ir,k}}.
$$

단위는 개/평가창, fill은 무차원. 분모 0이면 NA. 동일 미충족 요청이 다음 tick에 재시도될 때 신규 수요로 중복 계산하지 않는다. backlog는 별도 $CS^{time}=\sum_t\sum_{i,r}B_{ir}(t)\Delta t$ [용기·tick 또는 용기·시간], 여기서 B는 남은 요청 수량이고 프로젝트 tick 단위에 맞춰 $\Delta t=1$ tick 또는 30초. 요청이 차단되어 생성되지 않은 현상도 잠재 요청과 reason code를 통해 기록한다. 이는 프로젝트 정의이다.

$$
EKM=\sum_{e\in\mathcal E}d_e n^{empty}_e\quad[\text{용기·km}],\qquad
VKM=\sum_{e\in\mathcal E}d_e\quad[\text{차량·km}]
$$

e는 실제 주행한 차량 구간, $d_e$는 구간 km, $n^{empty}_e$는 그 구간에 실린 빈 물리 용기 수. 빈 용기가 실리지 않은 무화물 차량과 빈 용기 운송차량을 구분한다. 접이식 용기와 nested racks는 capacity 모델을 별도로 하고 실제 개수를 합산한다. 구간 시작 이후 적재 변경이 있으면 구간 분할, horizon에서 중단된 주행은 실제 진행 거리만 집계한다. $EKM/\sum D$도 보고하여 served requests가 많은 정책이 단지 더 많이 운송한 효과를 식별한다. 단, 비율만 보고 절대값을 숨기지 않는다. Renault의 차량 거리·적재량 분리와 MARO의 재배치 수량 지표를 바탕으로 한 프로젝트 정의: https://arxiv.org/pdf/2209.00412 ; https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst .

### 5.2 실제 실행한 합성 fixture

목적: 독립적 수지·검열·손실·수리·부족·거리 계산 검산이다. 숫자는 모두 이 보고서가 만든 합성 입력이며 실제 자동차 사례에서 가져오지 않았다. 12 tick의 추상 시계, 전용 lane 1개, 초기 용기는 공급사에 전량 가용, 요청마다 1개, 미충족은 이 작은 사례에서 lost request(재시도 없음), 빈 용기 편도 10km, 돌아오는 운송 시간 1 tick, 반환차량 왕복 20km를 비용·거리로 기록, 한 회 최대 2개, 미리 차량을 예약하지 않고 반환차량은 ready 시점에 있다고 가정한다. 이는 일부 물리 시간/거리 불일치도 허용하는 추상 검산 fixture이며 실제 운전 계획으로 사용하지 않는다. 외생 상태 ok/repair/lost는 요청에 미리 묶어 공통 난수를 대신하고 정책에게 미래 값을 공개하지 않는다. loss는 실제 발행 건에서 그 상태가 관측되는 시점에만 차감한다. 보충 없음. 운행거리 집계는 1 tick 반환편을 출발 시 계산하며 마지막 tick에도 다음 시점 도착(평가창 밖)까지의 해당 tick 이동을 포함하는 규칙이다.

R0: 3 tick마다 반환 출발 가능. R1: 빈 용기가 준비되면 즉시 출발. R1은 단순 거리-서비스 trade-off 확인용이지 최적 shortage-aware 정책이 아니다. F0: train에서 수리·손실·배차 대기를 무시한 평균 순환 proxy. F1: 동일 R0에서 train의 신규 부족 0을 만족하는 최소 초기량을 1~10 grid에서 선택. holdout은 더 긴 dwell과 동시 요청을 가진 별도 합성 배열이며 F1을 선택할 때 사용하지 않았다.

실행 가능한 독립 JavaScript (Node 또는 일반 JS 런타임; 외부 패키지 없음). 실제 본 조사 중 이 코드와 동일한 계산을 실행했다.

```js
// row = [request_tick, time_until_empty_ready_or_loss, outcome, repair_ticks]
const train = [
  [0,2,"ok",0],[1,2,"repair",2],[2,3,"ok",0],
  [3,2,"ok",0],[4,3,"lost",0],[5,2,"ok",0],
  [6,2,"ok",0],[7,3,"ok",0],[8,2,"ok",0],[9,2,"ok",0]
];
const holdout = [
  [0,3,"ok",0],[1,2,"ok",0],[1,4,"repair",3],
  [2,2,"ok",0],[3,4,"lost",0],[4,2,"ok",0],
  [5,3,"ok",0],[5,2,"repair",2],[6,3,"ok",0],[7,2,"ok",0]
];
function run(rows,F,route,H=12) {
  let A=F,live=F,up=[],ready=[],repair=[],back=[];
  let short=0,ekm=0,truckkm=0,issued=0,lost=0;
  for(let t=0;t<H;t++){
    // Arrival and repairs complete before new demand.
    for(const [_,s,r] of back.filter(x=>x[0]===t)){
      if(s==="repair")repair.push(t+r);else A++;
    }
    back=back.filter(x=>x[0]!==t);
    A+=repair.filter(x=>x===t).length;
    repair=repair.filter(x=>x!==t);
    for(const [_,s,r] of up.filter(x=>x[0]===t)){
      if(s==="lost"){lost++;live--;}else ready.push([s,r]);
    }
    up=up.filter(x=>x[0]!==t);
    for(const [_,d,s,r] of rows.filter(x=>x[0]===t)){
      if(A===0)short++;
      else{A--;issued++;up.push([t+d,s,r]);}
    }
    if((route==="R0"?t%3===0:ready.length>0)&&ready.length){
      const load=ready.splice(0,2);
      for(const [s,r] of load)back.push([t+1,s,r]);
      ekm+=10*load.length;
      truckkm+=20;
    }
    if(A+up.length+ready.length+back.length+repair.length!==live
       ||live!==F-lost)throw Error("conservation");
  }
  return {short,ekm,truckkm,issued,lost,
    terminal:[A,up.length,ready.length,back.length,repair.length]};
}
const F0=Math.ceil(train.reduce((s,x)=>s+x[1]+1,0)/12);
const trainRes=Array.from({length:10},(_,i)=>[i+1,run(train,i+1,"R0")]);
const F1=trainRes.find(x=>x[1].short===0)[0];
console.log({F0,F1,trainRes,
  holdout:[F0,F1].flatMap(f=>["R0","R1"].map(r=>[f,r,run(holdout,f,r)]))});
```

직접 실행 결과: train F0=3, F1=6. R0에서 fleet 후보 1~6의 부족량은 각각 8, 6, 4, 2, 1, 0개. train R0/F0의 EKM=40, VKM=60, R0/F1의 EKM=60, VKM=60. holdout은 다음과 같다(각 arm 요청 10개).

| F [개] | 반환 정책 | 미충족 [개] | 즉시 fill [%] | EKM [용기·km] | 반환차량 VKM [차량·km] | 확인 분실 [개] | 종료 A/up/ready/back/repair [개] |
|---:|---|---:|---:|---:|---:|---:|---|
| 3 | R0 | 4 | 60 | 60 | 60 | 0 | 3/0/0/0/0 |
| 3 | R1 | 4 | 60 | 60 | 100 | 0 | 3/0/0/0/0 |
| 6 | R0 | 1 | 90 | 60 | 60 | 1 | 2/0/2/0/1 |
| 6 | R1 | 0 | 100 | 90 | 140 | 1 | 5/0/0/0/0 |

해석: 같은 F=3에서는 즉시 반환 정책이 부족을 개선하지 못하고 트럭 주행만 늘렸다. 같은 R0에서 F를 3→6으로 늘리면 부족 4→1, EKM 불변이다. F=6의 R1은 부족 1→0이지만 EKM 60→90, 반환차량 VKM 60→140이므로 무조건 채택할 수 없다. R0/F1의 종료 회수 대기 2개와 수리 중 1개는 확인 손실이 아니다. F=3에서 확인 분실 0이라는 수치가 낮은 진짜 손실률을 뜻하지도 않는다. 발행하지 못한 요청에 해당하는 사건이 발생하지 않았기 때문이다. 같은 요청 ID에 외생 사건을 배정하는 이유가 여기에 있다.

이 fixture는 loss/repair 분포의 통계적 추정 성능을 검증하지 않는다. 단 두 배열이므로 일반화·신뢰구간도 제공하지 않는다. **검산 결과만 재현되었고 외부 산업 benchmark나 TAKT engine을 실행한 결과는 not found**. 이 한계를 명시해야 synthetic verification을 현실 검증으로 잘못 보고하지 않는다.

### 5.3 외부 벤치마크 단계별 재현 프로토콜

| 단계 | 입력 및 기준 | 평가 | 기각 조건 |
|---|---|---|---|
| V0 이벤트 | GS1 examples, 자체 9상태·중복·검열 fixture | JSON Schema, 시간순서, 물리 수지 | 중복 처리, 음수·폐기 후 재사용, 종료 미회수를 손실로 오인 |
| V1 추정 | ID 및 시간이 있는 Divvy 역사 자료; 허가 시 Topanga | 관측 구간별 회복/공백 예측, held-out 시계열 | 동일 ID 시간 연결 실패, 미관측 정비·손실을 진실로 간주, 확률 수지 오차 |
| V2 라우팅 | Renault 원 문제 인스턴스와 기준 해답 | 동일 원본 목표 비용, 용량, 재고, 운송시각, 거리 | 독립 feasibility 실패 또는 비용 재계산 불일치 |
| V3 재배치 | MARO no-action/random 및 자체 정책 | 동일 topology/초기량에서 shortage 및 이동 수; 거리 입력 보유 시 EKM | 미래 정보 사용, 이동 또는 수지 누락, baseline 검산 실패 |
| V4 산업 검증 | ROADEF의 A/B/X 구조를 차용한 사전 분리; 실제 공장 태그 로그 확보 시 사용 | 귀환 수·분포, loss/repair, 실제 재고/shortage/거리 | holdout 외부자료에서 예측 오차 허용 범위 초과 또는 서비스 악화 |

각 단계 출처: V0 https://ref.gs1.org/standards/epcis/artefacts ; V1 https://data.cityofchicago.org/Transportation/Divvy-Trips/fg6s-gzvg/about_data 및 https://doi.org/10.1093/jcr/ucag007 ; V2 https://zenodo.org/records/8177237 및 https://zenodo.org/records/8177271 ; V3 https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst ; V4 https://roadef.org/challenge/2016/en/instances.php .

Renault 분할은 예컨대 인스턴스 명을 정렬 후 고정 해시의 나머지로 train/dev/test를 나누되 동일 기간·유사 파생본이 있으면 그룹 단위로 분리한다. 정확한 그룹 관계·일자 필드가 archive에서 확인되지 않았으므로 분할 목록은 not found이며 실제 도입 전에 생성·봉인해야 한다. 공개 해답은 평가자만 읽도록 하고, 원 문제 결과 재계산에만 사용한다. 본 프로젝트 실험용 holdout과 별개다.

### 5.4 TAKT 8.6일 보드의 평가 제안

사용자가 제시한 paired seed와 판정 계약을 유지한다. Leipzig 개발, 나머지 일부 보드에서 calibration, 예시로 Asan 전체를 완전 held-out으로 미리 지정한다. 어느 판을 최종 선정할지는 사업적 선택이며 본 보고서는 Asan을 제안할 뿐 실제 데이터 보유 여부와 보드 특성을 검증한 것이 아니다. 선택 뒤 변경하지 않는다. 실제 물리별 자료가 부족하면 합성 holdout으로 표시한다.

1. 동일 요청/운행/외생 환경을 고정하고 R0(현행 반환 규칙) 아래 F0(평균 proxy), F1(분포 기반 후보)를 비교. F 자체, 보충량, 부족, 거리를 모두 함께 보고한다.
2. 동일 F0 및 F1 각각에서 R0와 R1(사전 정의한 shortage-aware return)을 비교하여 2×2 요인효과를 분리한다. 필요하다면 모든 F에 대해 shortage–EKM Pareto frontier를 작성한다. 단순 즉시 반환은 위 toy의 독립 검산 정책이고 실사용 R1과 동일하다고 간주하지 않는다.
3. 동일 초기 상태(재고 위치와 이미 진행 중인 용기 age) 생성 규칙을 사용한다. 크기가 다른 F는 초기 위치 배분 알고리즘을 동일하게 하고 초기 pipeline을 추가하거나 비우는 효과를 별도 보고한다. 합리적 실제 초기 분포는 not found.
4. 동일 seed에 더해 요청·lane·회차·사건 종류를 키로 한 난수 stream으로 공통 외생 충격을 유지한다. 분기마다 RNG 호출 횟수가 달라져 동일 seed만으로 동일 조건이 보장되지 않는 위험을 통제하기 위한 구현 제안이다.
5. 고정 창 H에서 terminal open orders와 지각누적액, 용기 상태를 별도로 기록한다. 기존 정시율 정의는 유지하되 요청 미충족/작지 미종료를 추가 보고한다. 완료 시에만 tardiness가 발생하는 기존 장부는 부족 개선을 정확하게 평가하지 못할 수 있으므로 주지표로 단독 사용하지 않는다. 이미 발생한 지각 노출을 진단값으로 계산하고 기존 장부를 덮어쓰지 않는다.

각 seed s의 paired difference $\Delta CS_s=CS_{new,s}-CS_{base,s}$, $\Delta EKM_s=EKM_{new,s}-EKM_{base,s}$ 및 $\Delta VKM_s$, $\Delta F_s$, $\Delta OTIF_s$를 저장한다. $n$쌍 평균 $\overline{\Delta}=\sum_s\Delta_s/n$, 표본분산 $s_\Delta^2=\sum_s(\Delta_s-\overline{\Delta})^2/(n-1)$, 표준오차 $s_\Delta/\sqrt n$. 추정량의 단위는 원 지표와 동일하다. n 및 서비스 마진, EKM 상한, 비용 마진, 판정 신뢰수준은 사전에 결정하고 데이터 본 뒤 완화하지 않는다. 실제 적절한 숫자: not found. seed별 분포와 효과 방향도 보고하며 신뢰구간에 0이 포함되면 개선을 확정하지 않는다. 이 통계는 기본 산식이며 프로젝트 평가 프로토콜의 일부이다.

사전 판정 문구(제안): 동일 R에서 F1이 요구 서비스 수준을 held-out에서 만족하지 못하거나 같은 서비스 수준에서 더 적은 자원으로 달성한다는 가설을 지지하지 않으면 채택 보류. 동일 F에서 R1의 shortage가 개선되지 않거나, 개선되더라도 사전 EKM/VKM·비용·OTIF·법규 및 blocked-order 한계를 위반하면 라우팅 개선 가설은 기각한다. 불확실해 결론을 못 내린 경우와 충분한 자료에서 악화가 확인된 경우를 별개로 표시한다. 기존 project brief에 기재된 legal constraints와 open work order 판정도 유지한다.

외부적으로는 held-out 태그 로그의 age별 누적 귀환·손실·수리완료 곡선, 주기별 가용재고 및 미충족을 재현하지 못하면 fleet sizing의 현실 보정 주장을 철회한다. distance가 짧아지는 대신 terminal return queue가 커지는 정책은 미완료량을 포함한 장기창 민감도 또는 drain 진단이 필요하다. 실제 장기 run과 별개로 8.6일 본 평가창은 봉인한다.

## 6. 재현 패키지의 증거 등급과 남은 공백

권장 파일 배치는 아래와 같다. 이는 향후 프로젝트 구현 제안이고 이번 GitHub 커밋은 이 보고서 한 파일만 생성한다.

| 파일/산출물 | 필수 내용 |
|---|---|
| source_manifest.json | 원 URL·DOI·버전·날짜·라이선스·파일 크기·checksum·코드 commit, 다운로드 가능 여부 |
| raw_inventory.md | 비공개/조건부 파일의 원본 위치만 관리, 재배포 금지 확인 |
| schema.json, states.json | GS1 매핑, 상태 보존 계약, 시간·거리 단위, 검열 코드 |
| fixtures.json, expected.json | 본문의 train/holdout과 직접 실행 결과 |
| split_manifest.json | 원본 인스턴스 ID, train/dev/test, grouping 및 holdout 봉인 해시 |
| experiment_plan.md | seed stream, 초기 파이프라인, 비용·거리·shortage 정의, 실패 판정, 분석 전 고정 |
| runs.jsonl | board, seed, arm, F, shortage, EKM, VKM, loss, repair, terminal state, total cost, OTIF |
| validation_report.md | V0~V4 통과 여부 및 현실 검증 여부를 서로 다른 항목으로 기록 |

공개 재현 자산의 직접 확인, 본 조사에서 실행한 합성 검산, 실제 현장 검증을 구분하는 것이 핵심이다. 외부 benchmark의 raw archive 행 단위 점검·전체 실행은 미실시, Renault 데이터 라이선스 문자열과 Topanga OSF 자료 접근권은 미확인이다. BMW·Škoda·Toyota·Hyundai의 lane별 실제 tagged closed-loop, 분실/수리의 발생·완료 및 빈 용기 실제 구간거리, 실패한 포장 요청까지 동시에 제공하는 자료는 not found. 독립 실측 확보 없이 자동차 fleet 권장 숫자 및 현실 정확도를 발표하지 않는다.

확립: Renault 인스턴스·해답·코드 공개, MARO 정책 기준표, GS1의 기계검증용 artefacts와 ROADEF의 경진대회 자료. 조건부: 바코드 연구의 OSF 파일 접근과 원시 개체 식별자, 데이터 사용권, 공개 자전거 이력의 역사 schema. 미확립: 자동차 lane별 dwell/loss/repair의 범용 수치, 합성 fixture의 외적 타당성, R1의 실제 비용 개선. 각 출처 및 제약은 위 절의 URL을 따른다.

## 7. 이 시각이 우리 사례를 바꾸는 최종 권고

| 기존 사례에 대한 변경 | 근거 URL |
|---|---|
| 외부 산업 반환물류 테스트를 즉시 설계할 수 있다. Renault 입력·기준 해답·코드를 독립 oracle로 우선 검토하되 라이선스 및 Gurobi 환경 확인 | https://doi.org/10.1287/trsc.2022.0342 ; https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl |
| 실제 개체 순환 추정 검증과 집계 반환 경로 검증을 분리한다. 태그 로그의 자동차 원자료는 not found, 식기 연구는 접근 및 라이선스 확인 후보 | https://doi.org/10.1093/jcr/ucag007 ; https://osf.io/mbt9q/?view_only=4d680b5e31ce4b2fade25a9ce085f274 ; https://doi.org/10.1080/00207543.2016.1162920 |
| material lot과 분리한 RTI event schema, 중복·수리·폐기·시간 검사를 추가 | https://ref.gs1.org/guidelines/epcis-cbv/1.2.0/ ; https://ref.gs1.org/standards/epcis/artefacts ; https://github.com/openepcis |
| 우측 검열과 실제 확인 손실의 경쟁위험을 구별하고 동률 tick을 독립 검산 | https://lifelines.readthedocs.io/en/latest/fitters/univariate/AalenJohansenFitter.html ; https://data.cityofchicago.org/Transportation/Divvy-Trips/fg6s-gzvg/about_data |
| 초기 F와 반환 정책을 2×2 비교하고 shortage·빈 용기-km·트럭-km를 함께 평가. 합성 fixture는 검산만 수행 | https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst ; https://arxiv.org/pdf/2209.00412 |
| 숨은 인스턴스 방식의 holdout과 별도 checker를 도입하고 benchmark 결과를 현실검증과 구분 | https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/finalResults.php |
