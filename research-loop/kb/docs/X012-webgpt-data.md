---
id: X012-webgpt-data
question_id: X012
domain: logistics
source: webgpt-data
title: 운송 부하를 반영한 작지 투입 제어
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #12 — 트럭을 두고 경쟁하는 내부 작업을 언제 실행 가능 상태로 내보낼지 별도 제어할 필요가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X012 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X012 재사용 근거 연구 보고서 — 반도체 투입 제어를 자동차 인바운드 물류의 실행 허가로 옮길 때 사용할 공개 시험대

- 조사일: 2026-11-28 (KST)
- 판정: **검증 가능한 구성요소는 있다. 29대 공유 차량의 실효성은 미검증이다.**
- 조사 범위: 공개 입력, 비교 알고리즘, 코드, 데이터 라이선스, 경진대회, 재현 절차, 알려진 결함 및 재현에 필요한 관측값에 한정한다. 일반 문헌사·배차 점수 비교는 기존 보고서에 맡긴다.
- 선행 보고서: GitHub 플러그인으로 master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md 를 읽었다(읽은 blob a09086e25392793d8bc80f9a37529a700d1bc5a5). 그 보고서의 SMT2020, PySCFabSim, SMAT2022, MIMAC 및 시드 문헌은 필요한 접점만 인용하고, 이번에는 새 코드와 독립 벤치마크를 우선한다.
- 조사 방법: 일반 채팅에서 웹 검색, 논문·배포기관·저자 저장소·데이터 레코드 열람, 공개 GitHub 소스의 정적 검토를 수행했다. Deep Research 미사용. 바이너리 아카이브 전체 다운로드, 외부 프로그램 빌드·실행, TAKT 정책 구현 및 시뮬레이션 실행은 수행하지 않았다. 일부 PDF 화면 확인과 배포 파일 목록 조회는 실패했다.
- 근거 표지: **[정의/항등식]**은 수식 또는 명시된 정의, **[원전 실험]**은 특정 모형에서의 수치, **[공개 확인]**은 저자/기관의 자료·코드에서 확인한 사실, **[정적 위험]**은 읽은 코드에서 도출한 테스트 필요 사항, **[TAKT 제안]**은 이 연구의 검증 설계, **not found**는 조사 범위에서 확인하지 못한 정보다. 공개 다운로드 가능함, 오픈소스 라이선스, 원문 수치 재현, 산업 현장 타당성은 별개로 평가한다.

## 0. 결론: 하나의 모형이 아니라 검증 사다리를 구성한다

공장 내부의 투입 순서와 실제 차량 경로를 함께 재현하며 고정 외부 수요·납기·법규·29대 제한·우리 장부를 모두 갖춘 공개 벤치마크는 **not found**. 그러나 다음 네 층의 독립 시험은 가능하다.

| 층 | 이번 조사에서 추가 확보한 자료 | 직접 검사할 질문 |
|---|---|---|
| L1 제어 구현 | TUM DAMFC, Haeussler 등의 Adaptive Workload Control 자료 | pool과 dispatch 분리가 실제 코드에서 작동하는가? 주기 상한과 기아 예외는 언제 달라지는가? |
| L2 생산·부하 | 기존 SMT2020/PySCFabSim의 실제 파서 감사, 축소 팹 시드 표, CoJoSim | 경로 단계별 보정부하, 배치, 고장, 제품 혼합, WIP를 올바르게 세는가? |
| L3 공유 이동 자원 | EURO meets NeurIPS 동적 VRP, RinSim 동적 물류 시나리오 | 이미 공개된 요청을 보류했다가 허가하는 것과 허가 후 배차 순위의 차이, 한정 자원과 이동 부하를 검증할 수 있는가? |
| L4 공급망·법규 | Renault inventory routing 71개 실제 산업 인스턴스/해, Goel 운전자 스케줄 및 Herr–Goel 자원 제약 데이터 | 트럭 적재·재고·납기·운전 가능 시간의 제약을 위반하지 않는가? |
| L5 채택 판정 | 우리 Leipzig 등 자체 판의 봉인된 시드 | 가짜 비용 절감 없이 실제 생산·수요 충족을 유지하는가? |

자료: https://github.com/iwb/ce-damfc-simulation ; https://data.mendeley.com/datasets/4n83dt4tzm/2 ; https://github.com/prosysscience/PySCFabSim-release ; https://informs-sim.org/wsc20papers/189.pdf ; https://doi.org/10.3390/app13063615 ; https://proceedings.mlr.press/v220/kool23a.html ; https://rinsim.rinde.nl/about/ ; https://zenodo.org/records/8177237 ; https://www.telematique.eu/research/downloads/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

**가장 가치 있는 신규 발견:** TUM이 공개한 MIT 라이선스 LUMS-COR 구현은 부하 검사와 연속 기아 예외의 분리를 실제 함수로 확인할 수 있다. Renault 데이터는 실제 산업 네트워크와 적재·재고 검증에 유용하다. 동적 VRP 경진대회는 보류 여부 결정에 대한 독립 비교군이다. 그러나 각 자료가 생략한 제약을 그대로 TAKT에서 생략하면 안 된다. 특히 경진대회 차량 수 무제한, DAMFC의 운송 및 설비 고장 미모형화, Renault의 문제 설정과 우리 작지·장부 불일치는 결정적 차이다.

## 1. 신규 재사용 자료 목록과 취득 조건

아래는 출처가 있는 자료만 나열했다. 크기는 확인된 문제 규모 또는 아카이브 크기다. 저장소 표시 용량과 실제 입력 파일 용량은 다르므로 혼용하지 않는다.

| ID | 자료·저자·연도 | 취득 위치·크기 | 라이선스 | 검증 범위 및 주요 한계 |
|---|---|---|---|---|
| D01 | Jordan, Zhang, Wegmann, Streibel, Reuter, Zaeh (2025), IEEE IEEM, DAMFC | https://github.com/iwb/ce-damfc-simulation ; 70주문, 10워크스테이션, 2개 JSON 공정 계획, 9개 조합. 축소 시험 6주문/20 시간단위. 실제 파일 총 바이트 not found | MIT, 저장소 및 그 내용 | LUMS-COR·pool/dispatch·기아 예외. 차량·운송시간·고장 없음. https://github.com/iwb/ce-damfc-simulation/blob/main/LIMITATIONS.md ; https://doi.org/10.1109/IEEM63636.2025.11357707 |
| D02 | Neuner, Haeussler, Thürer (2020), Adaptive Workload Control, Mendeley v2; 대응 Haeussler et al. (2023), FSMJ | https://data.mendeley.com/datasets/4n83dt4tzm/2 ; https://doi.org/10.17632/4n83dt4tzm.2 ; 논문 6개 단일 설비 센터, 주문 경로 1~6 단계. 파일명·바이트 not found | CC BY-NC 3.0 데이터; 실행 코드 라이선스 not found | 적응형 납기창·조기/지각 균형. 독립 실행 모델 파일 존재 not found. https://doi.org/10.1007/s10696-021-09440-9 |
| D03 | Bouvier, Dalle, Parmentier, Vidal (2024), Transportation Science, Renault IRP | 입력 71개, instances.tar.gz 83.2 MB https://zenodo.org/records/8177237 ; 비교 해 solutions.tar.gz 13.8 MB https://zenodo.org/records/8177271 ; 21일, 평균 15 depot·600 customer·30 commodity(코드 설명 기준) | 각 데이터 레코드 라이선스 명칭 not found; Julia 코드 MIT https://github.com/LouisBouvier/InventoryRoutingLNS.jl | 재고·적재·다일 경로·대형 실제 산업 수치. 생산 제어/29대/OTIF 장부 없음. https://doi.org/10.1287/trsc.2022.0342 |
| D04 | Kool, Bliek, Numeroso, Zhang, Catshoek, Tierney, Vidal, Gromicho (2022), NeurIPS Competitions Track/PMLR 220 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 250개 원래 static instance, 200~900 고객 규모, 별도 최종 비공개 시험 100개(논문). 전체 바이트 not found | 코드 MIT, instances CC BY-NC 4.0 | 동적 주문 공개/보류/배차, 시점 제한. 차량 무제한, depot 왕복, 생산 없음. https://proceedings.mlr.press/v220/kool23a.html |
| D05 | van Lon & Holvoet (2012 SASO; 2015 PRIMA), RinSim 및 동적 시나리오 | https://rinsim.rinde.nl/ ; 논문 27개 조건×50반복=1,350 시나리오; https://doi.org/10.5281/zenodo.27364 ; 현 아카이브 파일·바이트 not found | 시뮬레이터 Apache-2.0; 시나리오·결과별 라이선스 not found | 유한 이동 자원·동적 요청의 시뮬레이션, 난이도 축. 제조 BOM 및 우리 법규 없음. https://rinsim.rinde.nl/about/ ; https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf |
| D06 | Goel (2009, 2010), Transportation Science, VRTDSP | https://www.telematique.eu/research/downloads/ 의 VRTDSP_Instances.zip; Solomon 기반, 개수/바이트 not found | 데이터/알고리즘 재배포 라이선스 not found | 차량 용량·시간창·운전/휴식 스케줄. 2010 논문의 별도 erratum 존재. 현행 엔진의 법규 검사를 대체 불가. https://doi.org/10.1287/trsc.1070.0226 ; https://doi.org/10.1287/trsc.1100.0330 |
| D07 | Herr & Goel (2016), EJOR 248, 단일 설비·family setup·자원 제약 | https://www.telematique.eu/research/downloads/ 의 Instances_FamilySchedulingWithResourceConstraints.zip; 개수/바이트 not found | not found | 상류 공급 전 소비 금지, 납기 준수. 단일 기계라 공유 차량·조립 네트워크를 검증 못 함. https://doi.org/10.1016/j.ejor.2015.07.001 |
| D08 | Kopp, Hassoun, Kalir, Mönch (2020), IEEE TSM, SMT2020 및 공개 Python 구현 | https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets ; HVLM/LVHM; 원전 4종, 모든 변형 파일 완전성/바이트 not found | Python 저장소 MIT; 원데이터 별도 권리 not found | 대형 재진입 공정·설비·고장·배치; 원본 코드의 수요 타임스탬프 변환 감사 필요. https://doi.org/10.1109/TSM.2020.3001933 |
| D09 | Lee, Song, Chang, Park (2022), WSC, SMAT2022 | https://github.com/kwoo-lee/SMAT2022 ; LVHM_E xlsx 및 문서 확인; 4종 전체 파일·바이트 not found | 데이터/코드 라이선스 not found | fab AMHS·OHT·port·rail, 공유 운송 제약의 비교. 1 FOUP/차량, 다품목 도로 트럭 아님. https://informs-sim.org/wsc22papers/339.pdf |
| D10 | Bauer, Umgelter, Schlereth, Bauernhansl, Sauer (2023), Applied Sciences, CoJoSim | https://doi.org/10.3390/app13063615 ; 논문 공개; Plant Simulation 기반. 재현용 실행 모델·파일 크기 not found | 논문 공개와 별개로 실행 모델 라이선스 not found | 이질적인 job-shop 모델 구성 기준 및 비교 구조. 논문의 dispatch 성능을 WLC 효과로 사용할 수 없음. |
| D11 | Neuner & Haeussler (2020), Mendeley v3, 시드 1 관련 | https://data.mendeley.com/datasets/jhrzc4wgf5/3 ; https://doi.org/10.17632/jhrzc4wgf5.3 ; 파일명·코드·바이트 not found | CC BY 4.0 데이터 | 원전 결과표 재현의 유력 후보이나 파일 단위 실행 재현 미확인. https://doi.org/10.1080/00207543.2020.1797208 |

D01·D02·D03·D04·D05·D06·D07·D10 및 아래 2025년 fab 현실성 비교는 기존 X012 일반 보고서의 출처 목록에 없었던 추가 관점이다. D08·D09·D11은 그 보고서와 중복되는 핵심 접점이지만 이번에는 코드와 재현 가능성의 한계를 확인하기 위해 사용한다. 위의 "not found"는 존재하지 않는다는 뜻이 아니라 이번 열람으로 확인하지 못했다는 뜻이다.

## 2. 가장 직접적인 오픈소스: DAMFC의 LUMS-COR를 실제로 읽은 결과

### 2.1 취득·실행 명세

Patrick Jordan, H. Zhang, M. Wegmann, L. Streibel, C. Reuter, M. F. Zaeh, Simulation Framework For Evaluating Pool Sequencing And Shop Floor Dispatching Rules In Disassembly, 2025 IEEE International Conference on Industrial Engineering and Engineering Management (IEEM), pp. 73–80. DOI https://doi.org/10.1109/IEEM63636.2025.11357707 ; 연구자 저장소 https://github.com/iwb/ce-damfc-simulation ; 대학 서지 https://portal.fis.tum.de/en/publications/simulation-framework-for-evaluating-pool-sequencing-and-shop-floo/ .

[공개 확인] 연구 프로토타입 v2025.09, Python/SimPy, MIT. README의 재현 명령은 다음과 같다(실행하지 않았음). clone 시 실제 생성되는 디렉터리명으로 경로를 정정했다.

    git clone https://github.com/iwb/ce-damfc-simulation.git
    cd ce-damfc-simulation
    pip install -r requirements.txt
    python run_simulation.py
    # 간단한 검사: cd damfc && python test.py

README에 summary_simulation.csv, summary_orders.csv, summary_stations.csv, log_events.csv, log_order_specific.csv, log_station_specific.csv 등 출력 스키마가 있다. 설치 환경은 요구사항과 커밋을 고정하고 기록해야 한다. 설치 성공 여부·실제 실행 시간·우리 엔진과의 출력 일치 여부: not found(미실행). 소스 https://github.com/iwb/ce-damfc-simulation ; https://github.com/iwb/ce-damfc-simulation/blob/main/requirements.txt .

### 2.2 파일별 감사: 투입 제어와 배차가 분리되어 있다

GitHub 플러그인으로 아래 6개 소스를 직접 읽었다. 경로와 읽은 blob SHA를 남겨 비교 구현에 사용할 수 있게 한다. 전체 저장소 커밋을 고정해 실행한 것은 아니므로, 후속 실험에서 실제 HEAD를 별도로 기록한다.

| 파일/읽은 blob | 확인한 실제 동작 | TAKT에서 검사할 항목 |
|---|---|---|
| orderReleaseControl.py / f40824aee989f9cf09062419fdf342c72714c558 | add_order→pool→idle 확인. periodic_release는 정렬 후 순회하며 can_release_order로 부하를 검사. continuous_release는 idle station에서 바로 시작 가능한 주문 하나를 찾아 periodic norm 검사를 거치지 않고 release_order 호출 | 허가 이벤트와 실제 시작 이벤트의 분리, 상한을 넘기는 예외의 사유 기록. https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/orderReleaseControl.py |
| preShopPool.py / 796f2d5600c1065a350303e83100df98297b04f8 | arrival_time과 due_date 보존, 각 task의 process_time/depth 계산. 부모 완료 시 하위 작업 depth를 줄이고 indirect load 재산정 | 고정 route rank 보정과 동적 depth 보정의 구분; 상태 전이/중복 계상 검사. https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/preShopPool.py |
| appConfig.py / 515e320dae6c42be8a1a5448a4d170eeec67e842 | 입력 dpp1.json, dpp2.json; norm=10, 100 시간단위, A2 B2 C2 D3 E1, 최대 depth 4, 70주문, 평균 도착 간격 0.648, 납기 여유 U[40,50] | 입력이 주문 도착 전에 생성되고 보관될 수 있음. 단위와 부하 스케일 확인. https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/appConfig.py |
| main.py / 4e9a45c4aaa4ded1e3a553f3f8a7e218d5ac95f4 | numpy seed 44로 전체 주문 생성, arrival_time 순으로 env.timeout, round_time=4, env.run(until=simulation_time) | 동일 수요 tape와 여러 독립 paired seed 분리. 한 시드 예제를 통계 증거로 보지 않음. https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/main.py |
| kpiTracker.py / a44ccaaf0be508ace6dfe5f28704e5cd8277cf8b | overdue_orders는 완료 주문에서만 계산. unfinished 별도. 평균 lead time도 완료 주문에서만 계산 | 종단 미완료 연체 누락, 완료 0일 때의 분모, 전체 도착 cohort를 재검사. https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/kpiTracker.py |
| LIMITATIONS.md / ad07482c117f9907e487dd94a6396def4bae23b1 | 운송시간 없음, 기계 고장 없음, 가용률 100%, 고정 routing, 단순 선형 비용, 70주문·10센터 규모까지 시험 | 공유 트럭의 성능으로 전이하지 않음. https://github.com/iwb/ce-damfc-simulation/blob/main/LIMITATIONS.md |

[정의/코드에서 유도] 이 구현의 작업 부하는 작업 x에 대해

$$
c_x(t)=p_x/k_x(t),\quad
L_g(t)=\sum_{x\in A(t),g(x)=g}c_x(t)
$$

이다. $p_x$는 처리시간, $k_x(t)$는 현재 남은 트리 깊이(완료 작업 제외), $A$는 이미 허가된 주문의 작업. station의 current_load에 후보의 보정 기여량을 더하여 하나라도 norm을 넘으면 주기 허가에서 거절한다. 연속 허가는 idle trigger를 제공한 station type에 맞는 준비 작업이 있을 때 주문을 풀고 그 주문의 준비 작업들을 배차한다. 이후 준비 작업뿐 아니라 장래 작업의 보정 부하도 예약한다. 따라서 연속 허가는 단순히 주기검사를 더 자주 수행하는 것이 아니다. 소스 위 orderReleaseControl.py 및 preShopPool.py.

가령 p=2,6,9 시간단위, 선형 depth=1,2,3의 3작업 fixture는 최초 보정 기여량이 2,3,3이다. 첫 작업 후 DAMFC식 depth 재조정은 잔여 6/1=6, 9/2=4.5이다. 원래 경로 순번을 유지하는 COLA식은 6/2=3, 9/3=3으로 남는다. **두 방식의 추적값을 별도 golden trace로 저장해야 한다.** 후자가 항상 올바르거나 전자가 오류라는 뜻은 아니다. 분기/합류가 있는 모형에서 동적 depth의 타당성은 별도 검증 대상이다. 문헌 COLA: Neuner, Haeussler, Ilmer (2020 WSC), https://informs-sim.org/wsc20papers/189.pdf ; 구현: https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/preShopPool.py .

### 2.3 코드에서 발견한 구체적 재현 위험

다음은 공개 저자 문서의 제한과 별도로 소스를 읽어 도출한 **[정적 위험]**이다. 재현 실험에서 실제 오류가 발생했다고 주장하는 것이 아니다.

| 위험 | 재현 시험 및 통과 기준 | 근거 |
|---|---|---|
| 미완료 주문이 overdue에 미포함 | due < H, finish 없음 주문을 넣어 finished-overdue는 0이라도 open-overdue는 1이어야 함. 두 수치를 합친 우리 원장을 별도로 계산 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/kpiTracker.py ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/preShopPool.py |
| 완료 0일 때 평균 lead time 나눗셈 | 극단 상한·짧은 종료시간 fixture. N/A 또는 명시적 0완료를 기록; divide-by-zero로 결과 누락 금지 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/kpiTracker.py |
| 전체 생성 주문과 H까지 도착한 주문의 혼동 | 미래 도착 주문을 포함한 tape로 actual arrived cohort만 분모 및 backlog에 넣는지 확인 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/main.py ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/kpiTracker.py |
| 완료 판정에 task_name의 집합 사용 | 동일 이름의 작업을 서로 다른 분기에 넣은 extension 시험. 원본 입력 오류라는 뜻은 아님. 우리 구현은 고유 task ID 사용 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/preShopPool.py |
| gamma 처리시간 생성 | 코드의 min+(max-min)·Gamma(2,1)/2는 max>min이면 상한이 없는 분포. max가 진짜 물리 상한이라는 가정 금지; 원형과 절단형을 별도 명명 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/appConfig.py |
| 부하를 검사할 때 모든 작업 station을 사전 할당 | 동일 유형이지만 현재 위치·법적 가용성이 다른 트럭을 같은 고정 machine처럼 배정하지 않도록 검사 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/orderReleaseControl.py |
| 기아 예외가 상한을 우회 | 실제 norm 초과량, 예외 횟수, 예외로 연쇄 투입된 일 수를 계측. legal/material feasibility는 우회 불가 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/orderReleaseControl.py |

이 신규 소스는 TAKT에서 먼저 시험할 수 있는 **작은 독립 비교 구현**이다. 단, 원래 코드의 비용이나 정확도를 채택 판정 기준으로 삼는 것은 불가능하다. MIT 고지 유지 하에 모듈을 참조·재구현하되, 원본 동작 및 우리 확장 동작을 각각 시험한다. 분해(disassembly)의 분기와 자동차 조립(assembly)의 합류는 반대 방향의 재료 제약이 있으므로 그래프 변환으로 해결되었다고 가정하지 않는다.

## 3. 생산 벤치마크와 원전 재현의 한계

### 3.1 시드 논문의 실행 가능한 입력과 결과표를 구분

Neuner & Haeussler, Rule based workload control in semiconductor manufacturing revisited, IJPR 59(19), 5972–5991, 2021(온라인 2020), https://doi.org/10.1080/00207543.2020.1797208 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 . 출판사 직접 본문 접근 제한이 있어 일반 보고서에서 확인한 표 및 색인 내용에 교차 확인 가능한 부분만 사용한다. 완전한 Table 2 기본 범위와 원 저자 실행 코드: not found. Mendeley v3의 레코드 DOI·CC BY 4.0은 확인했으나 개별 파일 목록/크기/실행 패키지는 not found: https://data.mendeley.com/datasets/jhrzc4wgf5/3 .

Neuner, Haeussler & Ilmer, Periodic Workload Control: A Viable Alternative for Semiconductor Manufacturing, WSC 2020, pp. 1765–1776, https://informs-sim.org/wsc20papers/189.pdf ; https://doi.org/10.1109/WSC48552.2020.9384083 . 원문 공개 표는 최소 재구성용 명세다. 11센터, 4번에 2대, 나머지 각각 1대, 3제품 22/14/14단계, 광학 병목 방문 6/4/0, 도착 평균 98분 지수분포, 제품 혼합 3:1:1, 병목 목표 90%, EDD pool/FIFO dispatch, 1,440분 주기, 800일 warm-up 후 1,000일 관측, 설정당 80 반복. 초기 재공과 수요·고장 테이프 전체를 포함하는 실행 archive는 not found.

원문 Table 2에 나온 처리시간 분 단위의 입력 중 일부를 재현 fixture로 사용할 수 있다. 표의 값을 보존하고, 글의 설명과 충돌하면 이를 별도 조사 사항으로 둔다.

| 센터 | 평균 처리시간 | 표준편차 | 배치 크기 |
|---|---:|---:|---|
| 1 | 80 | 7 | 2–4 |
| 2 | 220 | 16 | 2–4 |
| 3 | 45 | 4 | 1 |
| 4 | 40 | 4 | 1 (설비 2대) |
| 5 | 25 | 2 | 1 |
| 6 | 22 | 2.4 | 1 |
| 7 | 20 | 2 | 1 |
| 8 | 100 | 12 | 1 |
| 9 | 50 | 4 | 1 |
| 10 | 50 | 5 | 1 |
| 11 | 70 | 2.5 | 1 |

출처: https://informs-sim.org/wsc20papers/189.pdf , Table 2. 본문에 표준편차가 평균 10% 이하라는 설명이 있으나 6번(2.4/22)과 8번(12/100)은 10% 초과한다. **재현 명세의 불일치**로 표시한다. 이 보고서에서 원저자의 실행 입력을 열어 확인하지 못했으므로 수치를 고치거나 truncation 규칙을 추정하지 않는다. 3·7번 설비의 gamma 고장/수리 설정과 제품별 경로도 원문을 확인하여 별도 테이프로 구현해야 한다.

원문 Table 3에 명시된 탐색값만 보존한다. 시간 단위는 분, CONLOAD 한도는 정규화 부하, SA alpha는 무차원, COLA norm은 해당 모형의 보정 시간 부하다.

| 기법 | loose 납기 | tight 납기 |
|---|---|---|
| SA alpha | 2.5,3,3.5,4,4.5 | 3.5,4,4.5,5,5.5 |
| CONLOAD | 2.0–2.4, 0.1 간격 | 2.3–2.7, 0.1 간격 |
| COLA norm | 1900,2000,2100 | 동일 |
| COLA 납기창 | 무한 또는 8640,10080,11520,12960 | 무한 또는 5760,7200,8640,10080 |

[원전 실험] loose 조건에서 SA 3의 총비용 163,157.59, CONLOAD 2.3의 169,031.08, COLA 무한 창/norm1900의 144,643.10, COLA 창8640/norm1900의 125,459.84 (논문 비용 단위). 마지막 설정의 backorder 비용 6,870.62는 SA 3의 3,140.52보다 크다. tight 조건에서는 창5760/norm1900의 BO 37,230.77과 총비용 135,006.35가 더 완화된 창8640/norm1900의 총비용 121,336.82보다 악화된다. 출처: https://informs-sim.org/wsc20papers/189.pdf , Table 4. 따라서 납기창을 과도하게 축소하면 비용·납기 지표가 함께 악화될 수 있는 반례가 공개돼 있다. 기아 시간에 관한 동일 표의 raw trace: not found. 원문의 비용은 기간별 WIP/FGI/BO이지 우리의 종결 시 지각료와 동일하지 않다. 즉시 투입을 pilot로 사용한 사실도 본표가 즉시 투입과 동일 외부 수요의 비교라는 뜻은 아니다.

시드 1에서 전체 센터 제어 norm800–1700(간격100), alpha2,3; 긴 고장 조건 SA alpha4–10, LUMS norm700–1100과 alpha4, CONLOAD 2.45–2.75(0.05 간격)의 탐색이 보고되었다. 일반 보고서에 표와 근거가 있으며, 기존 색인/원문 §5.5.2·§5.5.4 확인 범위를 넘겨 외삽하지 않는다. https://www.tandfonline.com/doi/full/10.1080/00207543.2020.1797208 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X012/webgpt.md .

### 3.2 신규 적응형 투입 제어 데이터

Stefan Haeussler, Philipp Neuner, Matthias Thürer (2023; 온라인 2022), Balancing earliness and tardiness within workload control order release: an assessment by simulation, Flexible Services and Manufacturing Journal 35, 487–508, https://link.springer.com/article/10.1007/s10696-021-09440-9 .

이 연구는 납기 가까운 주문만 검사하는 time limit을 항상 사용/사용하지 않음/부하 상태에 따라 변경하는 방법을 비교한다. 모형은 단일 기계로 구성된 6센터 job shop, 1~6개 공정, 평균 처리시간 1(절단 Erlang, 최대 4), 평균 도착 간격 0.648, 약 90% 부하, 납기 여유 28~38 시간단위이다. 본문이 설명하는 조기완료와 지각 간 trade-off를 가드가 켜지는 조건의 민감도 시험에 활용할 수 있다. 높은 부하일 때 time limit을 사용하도록 하는 적응형 정책이 비교에서 유망하나, 지각만 최소화하는 정책과 동일하지 않다. 원문 https://doi.org/10.1007/s10696-021-09440-9 .

저자들이 공개한 자료 레코드: Neuner, Haeussler, Thuerer (2020), Adaptive Workload Control, Mendeley Data V2, 2020-11-23, https://data.mendeley.com/datasets/4n83dt4tzm/2 ; https://doi.org/10.17632/4n83dt4tzm.2 . CC BY-NC 3.0. V1도 존재: https://data.mendeley.com/datasets/4n83dt4tzm/1 . 상업 목적 활용 권한을 별도로 확인해야 한다. 파일 열람 목록이 웹에 노출되지 않아 파일명, 원 FlexSim 모델 포함 여부, 크기, 실제 실행 절차, 개별 파일 결함: not found. 시드 논문 데이터의 CC BY 4.0과 다른 권리 조건이다. 데이터 레코드의 존재만으로 원전 반복의 완전 재현을 주장하지 않는다.

### 3.3 PySCFabSim — 원 입력을 읽는 실제 파서의 차이

기존 보고서는 데이터 디렉터리를 열었다. 이번에는 Python 구현에서 실제 수요 생성/이동/초기 재공 변환을 확인했다. 원 benchmark Kopp, Hassoun, Kalir, Mönch (2020), SMT2020—A Semiconductor Manufacturing Testbed, IEEE TSM 33(4), 522–531, https://doi.org/10.1109/TSM.2020.3001933 ; 배포 https://p2schedgen.fernuni-hagen.de/index.php/downloads/simulation ; 공개 구현 https://github.com/prosysscience/PySCFabSim-release .

| 입력 접점 | 파일과 용도 | 실제 확인할 내용 |
|---|---|---|
| 수요 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/order.txt | REPEAT, RUNITS, RPT#, START/DUE; 읽을 때 absolute arrival을 어떻게 구성하는가 |
| 설비 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/tool.txt.1l | STNQTY만큼 기계 객체를 생성 |
| 단계 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/route_3.txt ; https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/part.txt | 제품 route mapping, 작업 순서, 처리시간 및 설비 family |
| 이동 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/fromto.txt | FROMLOC/TOLOC별 분포를 route step에 부여. 공유 차량 제약이 입증되는 것은 아님 |
| 초기 재공 | https://github.com/prosysscience/PySCFabSim-release/blob/master/datasets/SMT2020_HVLM/WIP.txt | CURSTEP의 경계 및 시점 |
| 고장/정비 | https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets/SMT2020_HVLM | downcal/pmcal/attach의 고장 및 정비 설정 |

[정적 위험] file_instance.py(읽은 blob 5cb34fe0a81985ce72270afc75769284cf1ceddb, https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/file_instance.py )에서 주문 레코드별 first_release=0을 사용하고 반복 간격을 추가한다. DUE−START는 relative deadline 계산에 쓰지만 해당 주문 START를 absolute first release로 사용하지 않는다. 따라서 이 파서를 그대로 활용할 때 실제 수요 공개 시점이 원 데이터 의미에 맞는지 먼저 검사한다. 또한 반복 생성에서 run_to를 초과한 lot을 append한 후 break하는 순서이므로 H 이후 공개 예정 lot을 cohort에서 제외하는지 확인해야 한다. WIP에서 CURSTEP < len(steps)−1 조건이 있으므로 마지막 공정에 있는 초기 재공 의미도 테스트한다. 이것이 원 작성자의 의도와 다른 결함인지는 not found; 시험을 통해 판정할 사항이다.

dataset_preprocess.py(읽은 blob ecb8243a3eac8b72b901f9bb7071dc358bb0a0bd)는 RemoveWIP, RemoveBreakdowns, RemovePreventiveMaintenance, RemoveRework, RemoveSampling 변환을 포함한다. 그 변환들이 선택적으로 입력 상태를 바꾸므로 실험 팔마다 활성화 여부가 일치하는지 봉인해야 한다. https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/dataset_preprocess.py .

reproduce_dispatcher_experiments.sh(읽은 blob 93389fcb903c4daa0a99abb9e3c451f794446020)는 greedy_runner.py 실행 및 eval_results.py 결과 수집이다. 공개 디스패처 재현 경로이지 CONLOAD/SA/LUMS-COR의 시드 연구 전체 재현 명령은 아니다. https://github.com/prosysscience/PySCFabSim-release/blob/master/reproduce_dispatcher_experiments.sh . MIT 코드와 원 SMT2020 입력 재배포 권리는 별도로 확인한다. 공개 데이터가 있다고 해서 실제 wafer 공장 주문 이력이라고 간주하지 않는다.

### 3.4 SMAT2022 및 실제 팹 데이터와의 외적 타당성

Lee et al. (2022), A New AMHS Testbed for Semiconductor Manufacturing, WSC, https://informs-sim.org/wsc22papers/339.pdf ; https://github.com/kwoo-lee/SMAT2022 . 기존 보고서에서 확인한 파일 경로: https://github.com/kwoo-lee/SMAT2022/blob/main/General%20Data/dataset%204/SMAT_2022_Model_Data_-_LVHM_E.xlsx ; https://github.com/kwoo-lee/SMAT2022/blob/main/SMAT_2022_generic.docx . SMT2020의 공정 외에 차량 및 이동 환경을 명시적으로 다루는 보조 시험대이나 OHT는 1 FOUP 운반, rail 기반이라는 설정이다. 차량 이동, 포트 점유, 이동 대기 검증에는 가치가 있으나 공장 간 다품목 truck tour·운전자 휴식·BOM 동시 충족의 실증 증거는 아니다. 라이선스, 전체 4종 binary와 executable demo의 확인은 not found.

신규 독립 반례: P. Stöckermann, H. Südfeld, A. Immordino et al. (2025), Scalability of reinforcement learning methods for dispatching in semiconductor frontend fabs: a comparison of open-source models with real industry datasets, International Journal of Advanced Manufacturing Technology 139, 4395–4415, https://link.springer.com/article/10.1007/s00170-025-16117-2 ; https://doi.org/10.1007/s00170-025-16117-2 . 저자들은 Minifab·SMT2020 공개 시험대와 실제 산업 데이터를 비교한다. 공개 축소 모형(예: Minifab 6단계·5기계)과 대형 공개 모형(해당 논문의 SMT2020 모델 1,071–1,265대, 500개 초과 단계)은 실제 fab과 혼합·제약의 차이가 남는다. 논문에서 공개 모형의 dispatch 결과는 실제 데이터에서의 효과보다 클 수 있음을 보였다. 실제 산업 사례에서는 지각 관련 개선 최대 약 4%, throughput 최대 약 1% 규모라는 보고가 있으나 이는 해당 논문의 RL dispatch 실험값이지 WLC 효과가 아니다. 공개 모형에서 더 큰 향상이 나타난 것을 근거로 실제 공장에 이식할 성능을 추정할 수 없다. Data availability에서 상업적 이유로 실제 산업 데이터 공개가 제한된다. 논문 CC BY 4.0이 그 데이터 권리를 의미하지 않는다. 구체적 실제 주문 tape·입력 파일 크기·재현 코드 not found.

CoJoSim의 공개 논문도 재현성을 평가하는 비교 틀로 유용하다. Dennis Bauer, Daniel Umgelter, Andreas Schlereth, Thomas Bauernhansl, Alexander Sauer (2023), Applied Sciences 13(6), 3615, https://doi.org/10.3390/app13063615 . 모델 참조 구현은 Siemens Plant Simulation 기반이고 논문에는 release 및 dispatch의 분리, CSV/COM 등의 접점이 있다. 하지만 실행 모델 다운로드와 코드 라이선스 not found. 논문에서 보고된 dispatch 변경의 납기 준수 개선을 workload gating 효과로 전용하지 않는다. 상이한 논문의 SMT2020 기계 수를 단일 동일 instance의 수치라고 합치지 않고, 실제 사용할 입력 파일의 기계 수를 직접 세어야 한다.

### 3.5 설비 기아의 재현 가능한 반증 목표

[원전 실험] Glassey & Resende (1988), IEEE Transactions on Semiconductor Manufacturing 1(1), https://www.resende.info/mauricio/doc/sa-ieee.pdf 는 병목의 가상 재공 부족을 방지한다. Thürer, Stevenson, Silva, Land & Fredendall (2012), Production and Operations Management, https://doi.org/10.1111/j.1937-5956.2011.01307.x 는 주기형 release가 발생시킬 수 있는 불필요한 유휴를 완화하기 위한 연속 요소를 사용한다. 이들 원전의 실행 소스 및 동일 난수 tape not found.

따라서 재현 시험은 단순히 WIP가 감소했는지가 아니라 (i) 준비 작업이 pool에 있는데 상한에 막혀 설비/차량이 쉬는 경우, (ii) 작업이 풀렸어도 배치 최소 크기 및 재료 부족으로 다음 병목에 못 도달하는 경우, (iii) 연속 예외가 켜져 실제 처리량을 회복하는지, (iv) 그 예외가 지나치게 많이 작동해 상한 기능이 사라지는지로 구성한다. WSC 축소 팹의 초기 batching과 재진입 구조는 (ii)의 구체적인 fixture 설계 근거이며, DAMFC 공개 구현은 (i), (iii)의 코드 비교 근거다. 이들 자료가 실제 차량 가용성 하락량을 제공하지는 않는다. https://informs-sim.org/wsc20papers/189.pdf ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/orderReleaseControl.py .

## 4. 운송 쪽 독립 시험대: 실제 데이터, 경진대회, 동적 시나리오

### 4.1 Renault 실제 산업 inventory routing: 가장 강한 규모 검증 자료

Louis Bouvier, Guillaume Dalle, Axel Parmentier, Thibaut Vidal, Solving a Continent-Scale Inventory Routing Problem at Renault, Transportation Science 58(1), 131–151 (2024; 온라인 2023), https://doi.org/10.1287/trsc.2022.0342 ; 저자 원고 https://arxiv.org/abs/2209.00412 . 데이터는 Renault Group과 CERMICS의 산업 협력 산물이며 대상은 회수·재사용 포장재의 공급 네트워크다. 자동차 관련 산업의 실제 자료라는 점은 중요하지만 부품 생산·완성차 조립의 inbound 작업 이력과 동일하지 않다.

| 파일 | 확인된 배포 메타데이터 |
|---|---|
| instances.tar.gz | v1, 2023-07-24, 83.2 MB, MD5 5a557a2edd50bb308bf955f754b22503, https://zenodo.org/records/8177237 ; DOI https://doi.org/10.5281/zenodo.8177237 |
| solutions.tar.gz | v1, 2023-07-24, 13.8 MB, MD5 3c8c66e0a567c818b6f60443d0e9087f, https://zenodo.org/records/8177271 ; DOI https://doi.org/10.5281/zenodo.8177271 |
| InventoryRoutingLNS.jl | MIT, 소스·Project.toml·Manifest.toml 및 test, https://github.com/LouisBouvier/InventoryRoutingLNS.jl |

저자 저장소는 71개 인스턴스, 평균 15 depot·600 customer·30 commodity, 21일 계획 구간, 다일 경로를 제시한다. 다품목의 적재 조합은 bin packing을 수반한다. 일부 논문 설명의 depot 평균과 배포 레코드의 숫자 표현은 차이가 있을 수 있어 여기서는 배포기관/저장소의 15를 인용하고 실제 71개 파일을 읽어 재집계할 것을 권고한다. https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://zenodo.org/records/8177237 .

취득 후 Julia REPL에서(저자 명령, 미실행):

    using Pkg
    Pkg.activate(".")
    Pkg.instantiate()
    include("test/run_example.jl")
    # 전체 71개 실험: include("test/main.jl")

데이터 자동 취득 및 CSV→Instance 변환 read_instance_CSV, flow relaxation lower_bound, paper_matheuristic!가 공개되어 있다. lower bound는 relaxation이므로 항상 실제 실행 가능한 최적 경로를 뜻하지 않는다. solutions 레코드는 저자 알고리즘과 비교 방법에서 얻은 해이지 모든 인스턴스의 증명된 전역 최적해가 아니다. 실행 비용 및 최적성 격차는 직접 재현하지 않았다. 코드가 MIT라도 데이터 두 레코드의 실제 라이선스 값은 접근한 메타데이터에서 not found(license 항목 표시만 확인). 공개 다운로드를 상업 재배포 허가로 해석하지 않는다. https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://zenodo.org/records/8177271 .

[TAKT 제안] 이 데이터의 가장 좋은 재사용은 물류계획의 물리적 불변식 검사다. 다음은 우리 테스트의 수량 정의이며 Renault의 원 목적함수를 그대로 전사한 것이 아니다.

$$
I_{n,c,t+1}=I_{n,c,t}+A_{n,c,t}-D_{n,c,t}+P_{n,c,t}-U_{n,c,t},
$$

$$
0\le I_{n,c,t},\qquad
\sum_c v_c q_{r,c,l}\le V_r
$$

$I$는 노드 n의 품목 c 재고, $A,D$는 입출고량, $P,U$는 생산/소비량, $q_{r,c,l}$은 순회 r 구간 l 적재수량, $v_c$는 단위 부피 또는 해당 데이터의 적재 길이, $V_r$는 동일 단위 용량. 실제 포장 제약은 스칼라 용량만으로 충분하지 않을 수 있으므로 원 인스턴스의 packing 규칙도 사용해야 한다. 입고 시점까지 트럭 재고와 공장 재고를 동시에 소유하지 않도록 하고, 다수 요청의 공유 순회에 공차/이동시간을 중복 합산하지 않는다.

확인 가능한 것은 물류 네트워크 규모, 재고·용량·경로 계산의 일관성 및 baseline 대비 대형 인스턴스 스트레스다. 확인 불가능한 것은 실제 우리 자동차 공장의 설비별 생산량, 공급원별 BOM, 29대의 법적 가용량, 내생 생산 중단, 우리 close-only tardiness, gate의 현장 효과다. 오프라인 전 기간 수요를 아는 해를 온라인 의사결정의 공정한 경쟁자로 사용하지 않는다. 미래 정보를 사용한다면 오프라인 참고 하한/별도 대안으로 이름을 붙인다.

### 4.2 EURO Meets NeurIPS 2022 — 보류 여부를 직접 평가한 경진대회

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, The EURO Meets NeurIPS 2022 Vehicle Routing Competition, Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49 (공식 서지 2022), https://proceedings.mlr.press/v220/kool23a.html ; PDF https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .

정적 instance는 익명화된 미국 식료품 배송 데이터 250개, 고객 수 200~900. 동적 판에서는 시간 단위 epoch 5~9개, epoch마다 새 요청 최대 100개를 샘플링하고 불가능한 요청을 거른다. 최종 평가에 비공개 100개를 사용한 설명이 있다. 현재 공개 quickstart에서 숨은 평가 입력까지 전부 얻을 수 있다는 증거는 not found. 논문과 코드의 목적은 고정 공개 상태에서 이번 epoch에 출발할 주문을 선택하거나 뒤로 미루는 것이다. must-go 요청은 현재 처리해야 하며 마지막 epoch에서는 모두 must-go. 차량은 **무제한**, 순회는 depot 출발/복귀, 운행시간 비용 중심이고 생산·유한 차량의 대기는 없다. https://proceedings.mlr.press/v220/kool23a/kool23a.pdf .

공식 코드/데이터: https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 코드 MIT, instances CC BY-NC 4.0. controller.py·environment.py·solver.py·instances·results 및 README의 실행 안내를 이용한다. 전체 archive 크기와 현 환경 실행 결과 not found. 상업 적용에서 데이터 사용 권리는 별도 검토 대상이다. 후속 해법 논문: Baty, Jungel, Klein, Parmentier, Schiffer (2024), Transportation Science 58(4), 708–725, https://doi.org/10.1287/trsc.2023.0107 . 공개 후보 구현 https://github.com/N-Wouda/Euro-NeurIPS-2022 (개별 코드 권리/버전 확인 전 도입 보류).

이 경진대회가 제공하는 독립 비교군은 "이미 도착한 요청을 이번 epoch에 보내느냐"라는 의사결정이다. 논문 baseline의 즉시 공개된 모든 요청 선택(greedy), must-go만 선택(lazy), must-go 외 요청을 확률적으로 선택(random)을 TAKT의 허가 전후 분리 검사에 쓸 수 있다. 아래는 우리 구현의 변환 정의이다.

$$
R_e=\{i:a_i\le e,\ i\text{ 미완료·미확정}\},\quad
G_e\subseteq R_e,\quad
M_e\subseteq G_e .
$$

$R_e$는 현재 알려진 요청, $G_e$는 이번 결정의 허가/출발 후보, $M_e$는 경진대회 문맥의 must-go. 원 경진대회와 달리 TAKT에서 must-go라도 법적/물리적으로 불가능하면 강제 배차하지 않고 infeasible/overdue를 남긴다. 또한 원 경진대회는 차량 무제한이어서 WLC 상한의 직접 검증이 아니다. [TAKT 제안] greedy vs lazy 자체를 동일 장부에서 시험할 수 있지만, WLC의 핵심 비교는 동일 배차법 아래 immediate vs workload gate다. 원전의 목적함수 점수와 우리 총비용을 합산하지 않는다.

### 4.3 RinSim — 난이도 제어 및 동일 사건 tape의 독립 모델

R. R. S. van Lon & T. Holvoet (2012), RinSim: a simulator for collective adaptive systems in transportation and logistics, IEEE SASO, pp. 231–232, https://doi.org/10.1109/SASO.2012.41 ; 공식 홈페이지 https://rinsim.rinde.nl/about/ . Java 기반의 공개 시뮬레이터, Apache 2.0이며 버전별 Zenodo 기록을 권장한다.

van Lon & Holvoet (2015), Towards systematic evaluation of multi-agent systems in large-scale and dynamic logistics, PRIMA, 공개 저자 원고 https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf . 이 논문은 동적 물류에서 단순히 주문 건수만 늘리지 않고 다음 축을 분리했다.

| 축 | 논문 시나리오 설정 |
|---|---|
| dynamism | 0.2, 0.5, 0.8 (생성 허용 오차 약 0.01) |
| urgency | 5, 20, 35분 |
| scale | 1, 5, 10; 차량 10, 50, 100 및 이벤트 240, 1200, 2400 |
| 시간 구간 | 8시간 시나리오 |
| 반복 | 3×3×3=27조건 × 50 시나리오 = 1,350개 |

원고의 수치와 DOI를 기반으로 한 취득 후보: dataset https://doi.org/10.5281/zenodo.27364 , generator https://doi.org/10.5281/zenodo.27362 , code/results https://doi.org/10.5281/zenodo.27365 , RinSim v4.0.0 https://doi.org/10.5281/zenodo.27360 . DOI 레코드의 현재 실제 다운로드·크기·데이터 라이선스는 not found. PDF의 화면 확인 일부는 실패했다. 직접 내려받은 1,350개 파일을 실행하거나 검증한 것은 아니다. 원고의 시나리오 종료는 운송 완료·차량 복귀 등과 결합되어 있으므로 우리 고정 H의 미완료 검열과 다르다.

[TAKT 제안] 세 축 중 차량 수는 29로 고정하고, 요청 공개 시각의 집중도·납기 여유는 별도 사전 정의된 대안 시나리오에서만 변경한다. 주 실험은 동일 외부 수요 tape와 동일 납기를 유지하고 도크·이동 지연/가용량의 외생 스트레스 축을 바꾸는 방식으로 한다. 이 방식으로 같은 요청을 부하가 높은 조건과 낮은 조건에서 반복해 gate의 보호 효과와 기아 유발 여부를 검증한다. 해당 공개 논문의 29대 시나리오: not found.

### 4.4 법규·자재 가드의 독립 데이터

Asvin Goel (2009), Vehicle Routing and Scheduling with Drivers' Working Hours, Transportation Science 43(1), 17–26, https://doi.org/10.1287/trsc.1070.0226 ; Goel (2010), Truck Driver Scheduling in the European Union, Transportation Science 44(4), 429–441, https://doi.org/10.1287/trsc.1100.0330 . 저자 배포 https://www.telematique.eu/research/downloads/ 에 VRTDSP_Instances.zip이 있다. Solomon VRPTW의 변형이며 시간값 분 단위, 이동시간은 유클리드 거리의 소수 부분을 버린 값, 이동거리는 그 이동시간/12로 생성된다고 명시한다. 예를 들어 좌표 차 3,4는 생성 규칙상 5분이고 TAKT의 30초 tick 환산은 10틱이다(합성 fixture). 이것이 실제 도로 속도·거리라는 뜻은 아니다. 2010 논문에 저자 배포 erratum이 있어, 원문/정정본을 함께 보아야 한다. erratum 상세 및 archive 전체 크기·라이선스 not found. 출처 https://www.telematique.eu/research/downloads/ .

Olga Herr & Asvin Goel (2016), Minimising total tardiness for a single machine scheduling problem with family setups and resource constraints, European Journal of Operational Research 248, 123–135, https://doi.org/10.1016/j.ejor.2015.07.001 . 동일 저자 사이트 Instances_FamilySchedulingWithResourceConstraints.zip으로 입수 후보. upstream 자원이 시각별로 공급되며 누적 소비가 누적 공급을 넘으면 안 된다. 목표는 총지각 최소화. 형식화한 검사:

$$
\sum_{j:s_j\le t}r_j\le R_0+\sum_{\tau\le t}S_\tau \quad\forall t,
\qquad
\min \sum_j[C_j-d_j]_+ .
$$

$r_j$는 시작에 필요한 자원량, $S_\tau$는 상류 공급량, $R_0$는 초기 자원량. 실제 원문 자원 차감 시점은 입력 정의를 확인한다. 우리 제어에선 동일 검사를 부품별로 수행한다. 데이터 개수·바이트·권리 및 실행 코드 not found. 두 자료는 가드의 feasibility 검증에 사용하되 기존 EU 운전시간·휴식 법규 및 엔진의 tick 경계를 바꾸지 않는다. 공개된 과거 논문에 맞추기 위해 현재 프로젝트의 법규를 축소하는 것은 금지다.

## 5. 재사용 가능한 규칙 명세 — 우리 엔진에서 비교할 최소 구현

이 절은 일반 보고서의 이론 전개를 반복하는 대신 공개 코드/입력에 연결할 **실행 계약과 fixture**를 정의한다. 원전 그대로인 팔과 전용 팔을 구분한다. 문헌 기반: Oliver Rose (1999), CONLOAD, WSC pp.850–855, https://www.informs-sim.org/wsc99papers/123.PDF ; Glassey & Resende (1988), IEEE TSM, https://www.resende.info/mauricio/doc/sa-ieee.pdf ; Neuner et al. (2020), WSC, https://informs-sim.org/wsc20papers/189.pdf ; Thürer et al. (2012), POM, https://doi.org/10.1111/j.1937-5956.2011.01307.x ; 신규 코드 https://github.com/iwb/ce-damfc-simulation .

### 5.1 상태 원장과 외부 수요 보존

| 기호 | 의미 및 단위 |
|---|---|
| $a_j,d_j,q_j$ | 원 작지 공개 tick, 납기 tick, 수량; 시드별 불변 tape |
| $e_x,u_x,s_x,f_x$ | 내부 실행 의무 x의 발생, 허가, 실제 시작, 완료 tick; 미발생 이벤트는 null |
| $P(t)$ | 발생하였으나 미허가인 내부 의무 집합. 선행 미충족과 준비 후 norm 거절을 분리 |
| $A_T(t),A_{P,g}(t)$ | 허가되었으나 완료되지 않은 운송 의무, 생산군 g의 실행 의무 |
| $Y_j(t)$ | 외부 작지 충족량(상류 생산/트럭 하역 자체를 최종 충족으로 세지 않음) |
| $I_{n,c}(t)$ | 실제 물리 재고. 예약, 운송 중 물량, ETA, downstream WIP는 별도 필드 |
| $C_j$ | 원 작지 완료 시각; H까지 미완료면 관측상 미완료(수식에서 +∞) |

[정의/항등식] 초기 수요를 중복 계상하지 않도록 초기 집합 $J_0$와 신규 $J_{\rm new}(t)$를 분리한다.

$$
D(t)=\sum_{j\in J_0\cup J_{\rm new}(t)}q_j,\quad
B(t)=D(t)-\sum_jY_j(t),\quad 0\le Y_j(t)\le q_j .
$$

미허가 pool에서의 대기는 B를 감소시키지 않는다. 여러 내부 의무가 같은 외부 작지를 지원하면 작업 수와 주문 수를 구분한다. 재고에 lot identity가 없는 기존 TAKT에서는 회계상 수량 귀속만 기록한다. 기존 demandExists 판단은 권한 플래그와 분리하고, 생산의 재료 부족은 허가가 없더라도 원래 조건으로 정지 비용을 계산해야 한다. 실제 내부 replenish 의무가 정책에 따라 달라질 수 있지만 그 원래 생성 규칙은 바꾸지 않는다. 프로젝트 전제 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 5.2 비교할 부하식: 세 원전 방식과 이동 자원 변형

[원전 정의] CONLOAD의 자원군 g에 대한 제품/작지 j의 총 필요 작업량 $b_{jg}=\sum_{k:g(k)=g}p_{jk}$, 평균 투입 후 체류시간 $\bar F_{h(j)}$에 대해

$$
w_{jg}=b_{jg}/\bar F_{h(j)},\qquad L_g=\sum_{j\in A}w_{jg}.
$$

$p,b$는 자원·시간, $\bar F$는 시간, $w$는 동시 요구 자원 수에 대응하는 무차원 값. prospective cap 구현에서는 후보를 포함한 $L_g+w_{jg}$가 한도 $m_g\rho_g^*$ 미만이면 허가한다. 원전의 정적 기여량은 lot 전체 완료 시 제거한다. 현재 부하가 한도 미만이면 한 번 더 release하는 trigger variant와 혼동하지 않는다. 문헌 https://www.informs-sim.org/wsc99papers/123.PDF ; https://informs-sim.org/wsc20papers/189.pdf .

[원전 정의] SA는 병목을 조만간 방문할 작업들의 가상 재공에 기반한다. 다음 병목 방문까지의 예상 시간이 첫 투입부터 병목까지의 기준 리드타임보다 짧은 작업을 포함하여, 가까운 미래 병목의 처리량을 시간으로 환산한다. $L$을 첫 병목 방문까지의 기준 시간, $m$을 병렬 설비 수, $V$를 해당 가상 재공의 병목 처리시간 합, $\alpha$를 안전 여유로 두면, 단순화한 정상 가용 상태의 기아 검사 $V<m\alpha L$로 이해할 수 있다. 원전의 수리 중 설비와 정확한 집합 정의·규칙은 원문을 따른다. 위 식은 모든 시간 지연/기계 고장을 포함한 원전 전체의 복제라는 주장이 아니다. https://www.resende.info/mauricio/doc/sa-ieee.pdf ; https://informs-sim.org/wsc20papers/189.pdf .

[원전 정의] COLA는 route의 원래 공정 순번 k로 자원별 예상 부하를 보정한다.

$$
L_g^{\rm corr}(t)=\sum_{j\in A(t)}\sum_{k\in {\rm remaining}(j):g(k)=g}\frac{p_{jk}}{k}.
$$

단위는 해당 자원의 시간. 허가 후보 기여량을 더한 각 $L_g^{\rm corr}$가 norm을 넘지 않는 조건에서 주기 허가한다. 단계 완료 시 그 단계의 기여량을 차감한다. LUMS-COR는 주기 corrected load와 idle-trigger 연속 허가를 결합한다. 시드 1의 수정형은 gateway 때문에 연속 요소를 SA로, 주기 기본형을 병목 중심으로 바꾼다. DAMFC의 동적 depth는 추가 비교 구현이지 원 COLA와 동일한 상태식이 아니다. https://informs-sim.org/wsc20papers/189.pdf ; https://doi.org/10.1111/j.1937-5956.2011.01307.x ; https://doi.org/10.1080/00207543.2020.1797208 ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/preShopPool.py .

[TAKT 제안] 먼저 실제 잔여 부하 방식으로 운송과 생산을 분리한다. 공차 이동·상차·주행·하차·차량 점유 대기·기존 필수 복귀를 순회의 미래 구간으로 정의한다.

$$
W_T(t)=\widehat W(A_T(t),t),\quad
\Delta_T(x)=\widehat W(A_T(t)\cup\{x\},t)-W_T(t).
$$

공유 순회의 같은 구간을 여러 배송에 중복 가산하지 않는다. $\widehat W$ 단위는 truck-tick. 미배차 작업의 추정치와 확정 순회 잔여량을 구분하고, 예측 부하가 재계획 때문에 변경되는 경우 전체 합계의 재계산 일관성을 검사한다. 차량이 점유되지 않는 단순 자재 대기는 차량 부하에 넣지 않는다. 생산군 g의 $W_{P,g}$는 해당 군의 남은 예상 machine-tick이다.

$$
K_T(t,h)=\sum_{\tau=t}^{t+h-1}\sum_{v=1}^{29}e_v(\tau),\quad
K_{P,g}(t,h)=\sum_{\tau=t}^{t+h-1}\sum_{m\in g}e_m(\tau).
$$

$e$는 현재 상태와 공개 달력으로 예측한 자원 가용 비율(0~1), 미래 실제 난수나 실제 종료 이후 자료를 읽지 않는다. 운전자 휴식을 가용량에서 제외했다면 잔여 작업시간에 같은 휴식을 다시 가산하지 않는다. 물리적으로 양립 불가능한 위치/적재 제약의 자원은 한계가 별도로 존재한다.

$$
W_T+\Delta_T(x)\le \beta_T K_T(t,h_T),\qquad
W_{P,g}+\Delta_{P,g}(x)\le \beta_{P,g} K_{P,g}(t,h_{P,g}).
$$

$h$는 tick, $\beta$는 무차원. 해당 작업이 사용하는 자원과 명시적으로 예약하는 후속 의무에만 상한을 적용한다. 29대를 고정하고도 운전자/차량 위치 등으로 $K_T$는 변할 수 있다. 이것은 원전 CONLOAD의 이름을 빌린 실제 잔여량 모델이지 원전식 자체가 아니다. 시험 근거: DAMFC의 독립 주기 상한 https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/orderReleaseControl.py ; Renault의 공유 적재·순회 https://zenodo.org/records/8177237 ; 고정 차량 운전시간 제약 https://www.telematique.eu/research/downloads/ .

### 5.3 하류 관측값과 기아 예외

[TAKT 제안] 완성 준비 재고를 부품별로 보지 않고 BOM의 최소 충족 배치로 검사한다.

$$
{\rm readyKit}_{n,j}(t)=\min_{c:b_{jc}>0}\left\lfloor
\frac{[I_{n,c}(t)-{\rm reserved}_{n,c}(t)]_+}{b_{jc}}\right\rfloor .
$$

$b_{jc}$는 배치당 필요한 부품 수. 동일 재고를 여러 작지에 대해 중복 예약하지 않는다. 실제 가용 kit와 ETA가 붙은 예측 kit는 분리한다. $\widehat t_{\rm shortage}$를 공개된 수요/재고/공급계획으로 계산한 예상 부족시각, $\widehat L_{\rm refill}$을 재보충 예상 리드타임으로 두면

$$
\widehat t_{\rm shortage}-t\le \alpha\widehat L_{\rm refill}
$$

인 경우를 예외 검토 대상으로 한다. 후보 운송/생산이 다음 kit 완성 또는 임박 납기를 실질적으로 개선하며 기존 법규·물량·도크·설비 제약을 모두 충족하는 경우에만 최소 실행 단위 허가를 고려한다. 재료가 있는데 norm으로 못 들어오는 경우와 실제 재료 부족을 구분하여 guard_idle로 기록한다. 이 식은 SA의 병목 가상 재공 아이디어를 조립 합류로 확장한 미검증 제안이다. DAMFC의 idle 예외 https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/orderReleaseControl.py ; 원 SA https://www.resende.info/mauricio/doc/sa-ieee.pdf ; 상류 자원 공급 제약 https://www.telematique.eu/research/downloads/ .

## 6. 검증 패키지 설계 및 29대 paired stress 비교

### 6.1 단계별 실행 순서와 최소 fixture

아래 모든 fixture는 이번 보고서의 생성 제안이며 이미 실행된 테스트가 아니다.

| ID | 독립 자료 | 검증할 사건/기대값 |
|---|---|---|
| U01 | DAMFC | 하나의 주문, 상한 미만/초과, pool과 release가 별도인지. norm=∞일 때 기존 처리 순서 유지 |
| U02 | DAMFC/COLA | 3단계 p=2,6,9; 초기 기여량 2,3,3, 첫 단계 완료 후 고정 rank 3,3 vs 동적 depth 6,4.5 |
| U03 | DAMFC | 주기 중간에 idle, 준비 주문 존재; periodic-only는 대기, hybrid는 조건부 허가. 법규 위반 예외 금지 |
| U04 | WSC 축소 팹 | 초기 설비 batch min=2인데 lot 하나만 있음. 추가 투입 제한으로 다음 병목 공급이 지연되는지 trace |
| U05 | PySCFabSim | START/DUE와 반복 공개시각, H 이후 lot, 초기 WIP, preprocess flag별 입력 hash와 due cohort를 대조 |
| U06 | SMAT2022 | 두 요청/공유 이동 자원/포트에서 동시 예약 금지, 이동·대기 시간 합 |
| U07 | EURO dynamic VRP | 아직 공개되지 않은 요청의 미래 정보 차단. 즉시 허가/보류 모두 동일 request ID 보존 |
| U08 | Renault | 다품목 적재와 한 순회 공유 구간을 중복 계산하지 않음; 실제 데이터로 재고 보존 검증 |
| U09 | Goel, Herr–Goel | 법정 제약에 막힌 차량, 재료 없는 생산 배치. 기아 예외로도 강제 실행되지 않음 |
| U10 | TAKT | 완료 0 및 H 이후 미완료, 외부 공개는 모두 존재, OTIF 분모/종단 백로그 정확 |
| U11 | TAKT | 서로 다른 두 부족 부품의 합류. 한 부품만 배송해도 readyKit=0; 진짜 동시 충족을 검사 |
| U12 | TAKT | 기존 법적 휴식·도크·출력·정지 비용과 동일. norm=∞가 기준판과 정확히 일치 |

원 자료 접점: https://github.com/iwb/ce-damfc-simulation ; https://informs-sim.org/wsc20papers/189.pdf ; https://github.com/prosysscience/PySCFabSim-release ; https://github.com/kwoo-lee/SMAT2022 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://zenodo.org/records/8177237 ; https://www.telematique.eu/research/downloads/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 6.2 데이터 표준: 벤치마크를 변환하되 원본을 바꾸지 않는다

[TAKT 제안] public benchmark importer와 TAKT 원본 간 교환 스키마를 만든다. 원본을 읽기 전용으로 두고 아래 테이블을 생성하며, 각 입력에 source_url, license, source_version, sha256, transform_version, units 필드를 연결한다.

| 테이블 | 최소 열 | 검증 목적 |
|---|---|---|
| orders | seed, order_id, external_release_tick, due_tick, quantity, product_id, destination | 외부 수요 tape 봉인 |
| recipe/route | task_id, parent IDs, original_rank, family, mean_duration, quantity/BOM | CONLOAD/COLA/DAG 검산 |
| resources | resource_id, type, eligibility, location, legal calendar, capacity | machine vs truck 단위 분리 |
| inventory_init | location, item, amount, initial_reserved | 외부 수요 보존, kit |
| exogenous_events | event_id, time_tick, type, resource_id, realized_duration | 난수 순서 분기 문제 방지 |
| authorization_events | task_id, timestamp, before/after workload, cause, policy_id, decision input hash | pool, periodic/continuous/override 추적 |
| physical_events | assignments, start/end, travel legs, load/unload, production, stock deltas | 이동/물량/설비 시간의 물리 검증 |
| terminal | open_orders, open_tasks, overdue_qty, completed_qty, age, unfinished cost lower bound | 종단 가짜 성능 방지 |
| metrics | run_id, seed, stress, policy, exact original ledger fields, auxiliary measures, legal violations | 원 장부와 추가 지표 분리 |

위 테이블은 기존 시뮬레이터를 교체하자는 것이 아니다. 입력/출력 어댑터를 구축하여 DAMFC 또는 동적 VRP와 비교 가능한 projection을 생성하고, 더 복잡한 TAKT 물리를 별도로 유지하자는 것이다. DAMFC event log, RinSim scenario, Renault CSV는 각각 형식의 참고 사례다. https://github.com/iwb/ce-damfc-simulation ; https://rinsim.rinde.nl/about/ ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl .

공개 benchmark 실험물에는 원 데이터를 복제하여 무단 커밋하지 말고 URL/해시/취득 방법을 남긴다. MIT·Apache 2.0 코드 고지와 CC BY-NC 데이터 사용 목적을 따로 관리한다. 권리 not found 자료는 사내 재배포/상업 통합 전 확인 대기다.

### 6.3 29대 고정 설계

프로젝트 자료에 따르면 Leipzig H=24,780 ticks, 1 tick=30s, 약 8.6일. 이전 29대의 15짝 빈 복귀 변경 실험은 별도 정책이고 현재 WLC 근거가 아니다. 원 판정 계약의 비용·OTIF 마진 수치 자체는 이번 자료에서 not found. 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 팔 | 외부 demand | 내부 실행 허가 | 나머지 |
|---|---|---|---|
| A | 고정 | 기존 즉시 허가 | 기존 정책, 배차, 생산, 장부, 법규 그대로 |
| A∞ | A와 동일 | 새로운 허가 레이어, 상한 무한/예외 불활성 | A와 물리 trace·ledger 일치 필수 |
| B | 동일 | 운송 잔여부하 상한만 | 기존 생산 허가·기존 배차 |
| C | 동일 | 생산 상한만 | 기존 운송 허가·기존 배차 |
| D | 동일 | 운송/생산 별도 상한 | 기존 우선순위 |
| E | 동일 | D + 기아/kit 보호 | 기존 법규·물량 feasibility 유지 |
| F1/F2 | 동일 | 문헌 CONLOAD/COLA 또는 LUMS-COR의 명시된 전용 변형 | 동일 dispatch. 논문 원형은 외부 생산 시험대에서만 따로 실행 |

허가된 작업 순위를 바꾸는 방법은 이 비교의 주효과와 섞지 않는다. 즉시 기준과 gate가 동시에 배차 점수·빈 복귀 정책·트럭 수·법규를 변경하면 연구 질문에 답할 수 없다.

스트레스의 실제 기존 수준명·정확한 수치: not found. 이번 보고서는 고정 29대에 대해 **제안한 구간**을 다음처럼 설계한다. 기준 S0는 기존 원판 그대로. S1/S2/S3는 동일한 외부 수요 및 납기를 사용하면서 실제 데이터 또는 봉인된 pilot에서 사전에 정한 외생 도크 지연/운송 지연/가용량 충격 수준으로 저·중·고를 구성한다. 정확한 충격 파라미터는 기존 입력에서 확인하기 전 not found. 수요량 자체를 변화시키는 stress 대안은 외부 수요 변경이라는 이름으로 별도 실험하고 같은 stress 내 paired 팔에서만 일치시킨다.

비교 난이도를 기록하는 지표는 offered load와 admitted load를 구분한다.

$$
\rho_T^{\rm offered}(t,h)=
\frac{\widehat W_{\rm required\ by\ all\ arrived\ demand}(t,h)}{K_T(t,h)},\quad
\rho_T^{\rm admitted}(t,h)=\frac{W_T(t)}{K_T(t,h)}.
$$

분모 0이면 비율을 N/A/불능으로 기록한다. offered에는 허가 거부된 의무도 포함하고 누적 backlog-to-clear를 별도로 계산한다. 생산도 동일 구조다. stress 축을 제어 정책이 내생적으로 줄인 admitted load로 구분하면 결과의 순환 정의가 된다. 동적 난이도 축을 별도로 두는 근거: https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf .

29대에 최적인 공개 tuning 값: not found. 탐색은 pilot에서 다음과 같은 무차원/시간 조합으로 제한할 수 있다(예시, 산업 실측값 아님).

| 값 | 제안 탐색 |
|---|---|
| $\beta_T,\beta_{P,g}$ | 0.5, 0.75, 1, 1.5, 2, ∞ 중 순차 pilot |
| $h_T,h_{P,g}$ | 기준판 리드타임 중앙값/상위 분위수에 맞춘 시간창 |
| review interval | 이벤트 기반 또는 1,10,30,60 ticks (0.5,5,15,30분) |
| $\alpha$ | 1,1.5,2,3,4의 pilot 예시; 관측 ETA 오차와 함께 검사 |
| oversize | 작업 하나가 상한보다 큰 경우의 사유 기록, 불가능한 작업은 무기한 숨기지 않음 |
| pool 순서 | 우선 기존 순서 고정, 후속 별도 FCFS/EDD/CR 민감도 |

WSC 원전의 alpha 2.5~5.5 및 분 단위 norm과 직접 동치 아님. DAMFC norm=10/review=4 역시 단위가 다른 작은 시험값이다. 자료 https://informs-sim.org/wsc20papers/189.pdf ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/appConfig.py ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/main.py . Pilot과 최종 holdout을 분리하며, 한 최적점 대신 stress별 안정 영역을 보고한다. 이미 다른 정책 실험에 사용한 시드로 튜닝한 뒤 동일 시드만 최종 시험하면 안 된다.

### 6.4 가장 중요한 종단 검열 검사 — 원래 장부를 바꾸지 않는다

[정의] 기존 line-stoppage 원장을 $C_{\rm stop}$, 기존 운행/재고/기타를 $C_{\rm rest}$로 두면

$$
C_{\rm legacy}=C_{\rm stop}+\sum_{j:C_j\le H}r_jq_j[C_j-d_j]_+ +C_{\rm rest}.
$$

$r_j$의 단위는 cost/(unit·tick), $q_j$는 원 작지 수량. 수요가 있는데 재료 부족으로 배치를 시작할 수 없는 상태의 매 tick 비용은 기존 조건 그대로 사용한다. 허가 플래그로 demand를 false로 만들지 않는다.

$$
{\rm OTIF}=\frac{\sum_{j:d_j\in\mathcal H}\mathbf1\{C_j\le d_j\}}
{|\{j:d_j\in\mathcal H\}|}.
$$

$\mathcal H$는 기존 엔진의 납기 관측 구간. 분모는 gate 통과 여부와 무관하게 같다. 0분모 N/A. 이 정의는 프로젝트의 주문 단위 정시율이며 다른 OTIF 정의를 강제하지 않는다. 원장 근거 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[TAKT 제안/항등식] 원 장부를 유지하되 이미 발생한 연체의 보조 원장을 함께 출력한다.

$$
C_{\rm open,accrued}=\sum_{j:a_j\le H,\ C_j>H}r_j q_j[H-d_j]_+,\qquad
C_{\rm diagnostic}=C_{\rm legacy}+C_{\rm open,accrued}.
$$

기존 초기 주문·tick 경계 규약은 그대로 맞춘다. 이 값은 미래 종료비용의 보수적 하한 성격이며 H 이후 실제 지연시간이나 나중의 운행·정지 비용까지 알려주는 것은 아니다. 부분 충족량을 고려한 적체 수량 면적은 별도 지표:

$$
BO_{\rm qty,ticks}=\sum_{t=0}^{H-1}\sum_{j:a_j\le t,\ d_j<t}[q_j-Y_j(t)]_+ .
$$

완료·미완료 포함 주문 체류량은, 관측 시작 시점 이전 공개된 주문을 0에서 절단할 때,

$$
\sum_{t=0}^{H-1} B_N(t)=\sum_{j:a_j<H}[\min(C_j,H)-\max(a_j,0)]_+,
$$

여기서 $B_N(t)$는 도착했지만 완료하지 않은 외부 주문 수다. 사건 경계를 일치시켜야 정확한 항등식이 된다. 이 면적은 pool 대기와 투입 후 대기를 모두 포함한다. 완료 주문 평균 lead time과 같지 않다.

숫자 fixture: $H=120,d=100,q=10,r=1$일 때 A가 110에 닫으면 기존 late=100, gate B가 미허가 상태로 끝나면 legacy late=0이나 accrued=200, 완료량은 10만큼 적다. **B는 원 장부 비용만 보면 100을 절약했지만 성능 개선으로 판정하지 않는다.** 이 예는 산술 검사이며 실제 실험 결과가 아니다. DAMFC가 완료 주문만 overdue로 세는 구현은 이 위험이 우리만의 코드 작성 문제가 아님을 보여주는 독립 검사 접점이다. https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/kpiTracker.py .

### 6.5 짝 비교와 반증 계약

[정의/TAKT 제안] 같은 스트레스·같은 seed에서 A와 gate의 차이 $D_s=M_{G,s}-M_{A,s}$를 계산한다.

$$
\bar D=n^{-1}\sum_sD_s,\quad s_D^2=(n-1)^{-1}\sum_s(D_s-\bar D)^2,\quad
CI_{95\%}=\bar D\pm t_{n-1,0.975}\,s_D/\sqrt n .
$$

독립 짝 반복과 t 근사의 전제가 맞을 때 사용한다. paired effect를 시드 단위로 보고하고 tick/주문을 독립 반복으로 부풀리지 않는다. CRN 원전 Clark (1990), WSC, https://informs-sim.org/wsc90papers/1990_0066.pdf ; Ehrlichman & Henderson (2008), WSC, https://informs-sim.org/wsc08papers/027.pdf . seed 숫자만 같아도 RNG 호출 순서가 정책에 따라 달라질 수 있으므로 external demand, 공개 달력, 외생 고장/지연 등을 ID 기준 tape로 분리한다. 내생 이벤트의 실제 발생 결과를 강제로 동일하게 만드는 것이 아니다.

| 판정 항목 | 반증 조건 |
|---|---|
| A∞ 동치 | 기존 비용, 수요 tape, 완료·물리 trace 불일치면 구현을 먼저 고친다 |
| 기존 판정 계약 | 정확한 기존 비용·OTIF 마진 위반, 새로운 법규 위반/blocked work order 발생 시 탈락 |
| conservation | 공개 수요/납기/수량 삭제·변경, 미허가 주문이 분모에서 사라지면 탈락 |
| output guard | guard 때문에 완성차/외부 충족량이 감소하면 비용 절약과 무관하게 해당 개선 주장 기각 |
| terminal | open overdue를 포함한 보조 장부에서 apparent gain이 사라지면 개선 주장 기각 |
| 전체 backlog | WIP 감소가 pre-shop pool과 backlog 면적 악화로 이동한 것이라면 개선 주장 보류/기각 |
| starvation | 설비 준비 상태에서 norm 때문에 작업 없음, kit shortage, 예외가 유휴를 회복하는지 보고 |
| 재현성 | source hash, tape hash, code revision, 법규 설정, gate parameter, paired seed, 사건 log 누락 시 증거 미충족 |

통계적으로 구별할 수 없는 효과는 성공이 아니라 결론 보류로 표시한다. output의 비교 범위와 허용 오차는 기존 판정 계약과 합의해 봉인해야 하며 정확한 수치 not found. 사후 정지 시점 이후 backlog를 모두 처리하는 run-off는 같은 후속 입력과 사후 정책의 별도 민감도 분석으로만 쓴다. 고정 H의 원 장부를 대체하지 않는다.

이번 보고서의 실제 비교값(미실행, 빈칸을 문헌값으로 채우지 않음):

| 스트레스·차량 | A∞ 동치 | B 운송 | C 생산 | D 이중 | E 이중+SA | F 원전 변형 |
|---|---|---|---|---|---|---|
| S0 / 29 | not found | not found | not found | not found | not found | not found |
| S1 / 29 | not found | not found | not found | not found | not found | not found |
| S2 / 29 | not found | not found | not found | not found | not found | not found |
| S3 / 29 | not found | not found | not found | not found | not found | not found |

각 셀에는 다음의 원자료를 연결한다: paired seeds, 절대/상대 legacy cost, accrued diagnostic, 고정 due cohort OTIF %p, 완성 수량과 주문 수, backlog 수량·age·면적, guard-idle, 실제 차량 이동/대기/휴식, 예외 건수·초과량, legal violations, 새 blocked 주문, CI, 사전 정의 판정. 기존 15짝 실험을 WLC 결과로 전용하지 않는다.

## 7. 재현 패키지의 채택 기준과 미발견 사항

재사용 자료의 존재와 실행 성공은 다르다. 아래 순서는 연구 발주를 위한 제안이다.

| 우선 | 작업 | 산출물/완료 조건 |
|---|---|---|
| P0 | DAMFC 원 소스/입력 고정 및 작은 비교 구현 작성 | 원 주기 norm/연속 idle trace 및 동적 depth를 독립 fixture로 검증; 미완료 overdue test 포함 |
| P0 | 우리 A∞와 U10·U11·U12 | external demand hash, 원 장부, 법규, output/terminal 일치 |
| P1 | 공개 팹 및 AMHS 파서 비교 | WSC 표 fixture와 SMT2020 입력 스키마, 최초 release 및 초기 WIP, 공유 자원 여부를 기록 |
| P1 | 동적 VRP 및 RinSim의 공개/보류 테스트 | 현재까지 알려진 요청만 읽음, 미래 누출 없음, 29대 제한 variant를 별도 명명 |
| P1 | Renault data 및 Goel 자원/법규 fixture | 원 데이터 권리 확인, 입력 hash, 적재·재고·운전자·자재 공급 feasibility |
| P2 | 29대 paired pilot/holdout | 기존 계약 및 output/terminal 반증 통과, 별도 board 평가 |
| P2 | 재현 기록 배포 | 원본 URL/버전/라이선스, 변환 스크립트, manifest, 난수 tape/해시, 원 결과와 판정 로그. 데이터 복제는 권리 확인 후 |

공개 검증 패키지의 다운로드 링크, 모델 수, 알고리즘 이름을 제시할 수는 있지만 다음은 여전히 not found다.

- 5개 실제 자동차 공장의 공개된 작업지시 ID별 공개·납기·수량·BOM·운송·생산의 완전한 입력 이력, 29대의 실험 원장과 동일 조건 실증.
- 시드 1·2의 원 모델과 전체 입력·난수·출력 raw trace를 함께 제공하는 실행 가능한 완전 패키지, Mendeley의 개별 파일 크기.
- SMAT2022의 확인되지 않은 전체 모델 파일 및 코드/데이터 라이선스, SMT2020 원 입력 재배포 권리, Renault 두 데이터 레코드의 명시적 라이선스 값, RinSim 과거 scenario archive의 현 다운로드와 권리, Goel 자료의 archive 크기와 라이선스, CoJoSim 실행 모델.
- 공유 이동 차량에서 SA alpha나 CONLOAD/COLA norm을 정하는 독립 실측식, 29대 최적 파라미터, 필요한 최종 시드 수, 정확한 현 판정 계약 마진.
- 외부 공개 프로그램을 실제 실행하여 얻은 재현 결과와 우리 판의 WLC 결과(모두 미실행).

문헌의 정량 성능 결과는 원전 시험 환경에 한정된다. 이번 조사에서 확립할 수 있는 것은 독립 코드와 데이터의 활용 가능성, 직접 검사해야 할 위험, 부하 제한을 시험 가능한 단위로 분해한 방식이다. 원문 접근이 실패하거나 PDF 화면 확인이 실패한 부분은 가용한 텍스트/서지 및 기존 보고서 확인 범위까지만 사용했다. 저자들의 공개 결과에 대한 새로운 실험적 재현 주장은 하지 않는다.

별도 지시 없이 내가 정한 부분은 자료 우선순위, code audit의 potential-risk fixture, 운송/생산 한도식의 구현 형태, 독립 시험 계층, 29대 스트레스 구성과 pilot 예시, 종단 보조 원장, 재현 manifest이다. 전부 제안이며 정책 변경·원 장부 교체·법규 변경·기존 수요 변경의 승인이 아니다. 최종 판정은 **연구 후보 채택, 정책 적용 보류**다.

## 8. 이 시각이 우리 사례에 바꾸는 것 → 지원 출처

| 우리 사례에 바꾸는 것 | 지원 출처(전체 URL) |
|---|---|
| LUMS-COR를 말로만 구현하지 않고 MIT 공개 비교 코드로 주기 상한·연속 예외·pool/dispatch를 분리 검증 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/orderReleaseControl.py ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/preShopPool.py ; https://doi.org/10.1109/IEEM63636.2025.11357707 |
| 고정 rank COLA와 동적 depth 구현을 따로 시험하고 원전 tuning을 truck-tick으로 직접 전환하지 않음 | https://informs-sim.org/wsc20papers/189.pdf ; https://www.informs-sim.org/wsc99papers/123.PDF ; https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/appConfig.py |
| 공개 팹 입력의 수요·초기 WIP·preprocess를 감사하고 실제 fab로 외삽하지 않음 | https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/file_instance.py ; https://github.com/prosysscience/PySCFabSim-release/blob/master/simulation/dataset_preprocess.py ; https://doi.org/10.1007/s00170-025-16117-2 ; https://github.com/kwoo-lee/SMAT2022 |
| 실제 산업 물류 데이터로 적재·순회·재고 보존을 별도 검산(데이터 권리 확인 후) | https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; https://doi.org/10.1287/trsc.2022.0342 |
| 동적 요청의 보류/출발 결정과 실제 배차 순위를 분리; 차량 무제한 경진대회 가정을 TAKT에 이식하지 않음 | https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://rinsim.rinde.nl/about/ ; https://doi.org/10.5281/zenodo.27364 |
| 운전자 휴식 및 상류 재료 공급을 예외로 우회할 수 없는 hard feasibility로 유지 | https://www.telematique.eu/research/downloads/ ; https://doi.org/10.1287/trsc.1070.0226 ; https://doi.org/10.1016/j.ejor.2015.07.001 ; https://www.resende.info/mauricio/doc/sa-ieee.pdf |
| 공개 구현의 완료-only overdue/lead-time 결함 위험을 반증 fixture로 사용, 원 장부와 별도의 미완료 연체·출력 원장 추가 | https://github.com/iwb/ce-damfc-simulation/blob/main/damfc/kpiTracker.py ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 납기창 적응은 별도 가설로 시험하고 29대의 동일 수요·납기·시드·법규·장부 조건에서만 최종 채택 | https://doi.org/10.1007/s10696-021-09440-9 ; https://data.mendeley.com/datasets/4n83dt4tzm/2 ; https://informs-sim.org/wsc08papers/027.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
