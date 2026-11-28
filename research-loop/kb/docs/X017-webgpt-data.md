---
id: X017-webgpt-data
question_id: X017
domain: dispatch-loading
source: webgpt-data
title: 운행 중 경로 전환의 손익
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #17 — 가용 차가 거의 없는 상황에서 운행 중 차량도 안전하게 재할당할 수 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X017 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X017 연구 보고서 — 주행·적재 중 트럭 전환을 검증할 수 있는 공개 재현 자산

- 조사일: 2026-11-28.
- 조사 관점: 공개 데이터, 벤치마크 인스턴스, 오픈소스 코드, 검증기, 재현 패키지, 경진대회. 정책 일반론을 반복하기보다 어떤 주장을 어떤 파일과 실행 결과로 반증할 수 있는지에 집중한다.
- 선행 보고서: GitHub master의 research-loop/results/X017/webgpt.md를 GitHub 플러그인으로 읽었다(조회 blob SHA 8fbd6652b2fe0f1abf8ee76b9bc7682c849930f6). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X017/webgpt.md . 선행 보고서의 일반적인 전환 수식, 20개 합성 시험, 법규 설명을 그대로 복제하지 않는다. 이미 소개한 Huawei DPDP, RinSim, EURO–NeurIPS 자료는 새로운 재현 자산과 결합하거나 구체적인 검증 결함을 다룰 때만 다시 사용한다.
- 방법: 일반 웹 검색으로 대학·저자·데이터 저장소·학술지·공식 소프트웨어 문서를 조사했다. Deep Research를 사용하지 않았다. 공개 자료의 메타데이터·열람 가능한 원문 및 코드 문서를 확인했으며, ZIP을 모두 내려받거나 실행하여 논문의 점수를 독립적으로 재현하지 않았다. 따라서 다운로드 안내와 실제 다운로드·검증 성공은 다르다. PDF 페이지 이미지 조회가 실패한 자료는 텍스트 확인에만 의존했다. 확인되지 않은 증거는 not found라고 표기한다.
- 구분: **확립** = 출처에 명시된 데이터·모델·해당 조건에서의 결과 또는 직접 도출되는 산술; **관행/모델 관례** = 벤치마크가 채택한 규칙(산업 전체의 관행이나 법적 보장으로 해석하지 않음); **불확실/논쟁** = 재현 결함, 외삽 또는 증거 공백; **제안** = TAKT에서 새로 검증할 방법. 크기 표기의 KB/MB/GB는 저장소 표기를 따르며 실제 해제 크기를 뜻하지 않는다.
- 내부 조건: 첨부 00-PROJECT-BRIEF.md 5–25행(공개 URL not found). 한 틱 30초, Leipzig 판 24,780틱, 차량·작지·BOM·도크·원래 비용 장부와 짝 시드 비교를 유지한다. 현행 엔진의 모든 세부 구현은 조사하지 않았다. 이 보고서는 코드 도입 결정이나 채택 승인 자체가 아니다.

## 0. 핵심 결론: 하나의 벤치마크가 아니라 독립적인 검증 자산 묶음

현재 조사에서 **운행 중 적재 차량을 새 긴급 자동차 공장으로 보내는 경우를 실도로 분기점·확약·운전자 ACK·트랙터/트레일러 별도 상태·물리적 적재·BOM 결품·기존 제조 비용 장부까지 한꺼번에 검증하는 공개 데이터셋은 not found**이다. 이는 검색 결과의 한계이며 전 세계에 존재하지 않는다는 증명이 아니다.

반면 다음 자산은 직접 재사용할 가치가 있다.

| 우선순위(제안) | 자산 | 독립적으로 검증할 질문 |
|---|---|---|
| P0 | Çalık 등 CSP-MD-AW 공개 팔레트 데이터, Krebs–Ehmke 세미트레일러 축하중 데이터 | 출발 때 적법했어도 한 정류장을 먼저 하역하면 나머지 화물에 접근할 수 없거나 축하중 조건을 위반하는가? https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.24352/UB.OVGU-2021-023 |
| P0 | VeRoLog Swap-Body VRP 대회 데이터와 검증기 | 트럭과 트레일러·스왑바디를 바꿀 때 화물의 물리적 위치 및 각 장비 비용이 보존되는가? https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ |
| P0 | ICAPS DPDP의 별도 구현 dvrpsim, 원본 도크 제약 감사 | 재배차 알고리즘을 바꿔도 수거·배송·LIFO·도크 검사 결과가 보존되는가? https://sztaki-hu.github.io/dvrpsim/src/case_studies/dpdp/1_prob.html ; https://doi.org/10.1007/s12293-025-00462-6 |
| P1 | van Lon–Holvoet 재현 패키지, Jeong–Chae 동적 주문 자료 | 주문 발생 간격 및 촉박함, 차량 수의 변화에 따라 전환 효과가 어떻게 달라지는가? https://doi.org/10.5281/zenodo.27364 ; https://data.mendeley.com/datasets/5h526jk8j9/1 |
| P1 | Eclipse SUMO의 경로 수정 API, BonnTour 이동시간 자료 | 실제 링크의 잔여 이동을 보존하고 합법적으로 연결된 도로를 통해서만 다음 목적지로 갈 수 있는가? https://sumo.dlr.de/docs/TraCI/Change_Vehicle_State.html ; https://doi.org/10.60507/FK2/X22BKR |
| P1 | Goel 운전자 근무시간 인스턴스와 DT-CARGO 실측 운행 자료 | 휴식·운전시간 제약 및 실제 트럭 운행시간·정차시간 분포를 별도로 검사할 수 있는가? https://www.telematique.eu/research/downloads/ ; https://doi.org/10.1016/j.dib.2023.109246 |

판단은 **전환이 가능한가(물리·법규·확약) → 전환이 이득인가(동일 장부의 반사실) → 실제 결과가 좋았는가(고정 외생 입력에서 짝 비교)**의 세 층으로 분리한다. 공개 데이터의 좋은 경로 점수만으로 세 층을 모두 통과했다고 하지 않는다.

## 1. 시드 세 편: 재사용 가능한 부속물의 확인 결과

| 원 논문(저자/연도/게재처) | 재사용 가능한 근거 | 획득·라이선스·한계 |
|---|---|---|
| Jeeu Fong Sze, Said Salhi, Niaz Wassan (2024), An adaptive variable neighbourhood search approach for the dynamic vehicle routing problem, Computers & Operations Research 164, 106531. https://www.sciencedirect.com/science/article/pii/S0305054824000030 ; https://doi.org/10.1016/j.cor.2024.106531 | 교통 지연을 일으키는 사건과 이에 대응하는 적응형 탐색, 수정된 VRP 인스턴스의 고객 수 50–1,200명(대학 저장소 초록). | https://kar.kent.ac.uk/104702/ 에 전문 미제공 표시. 출판사 접근 403. 사건 생성 시드·수정된 인스턴스 ZIP·실행 코드·코드/데이터 라이선스 및 상세 숫자: not found. 원래의 정적 인스턴스를 구해도 논문의 사건을 재현한 것이 아니다. 교통사고 우회와 신규 화물 삽입은 별도. |
| Jean Respen, Nicolas Zufferey, Jean-Yves Potvin (2019), Impact of vehicle tracking on a routing problem with dynamic travel times, RAIRO–Operations Research 53(2), 401–414. https://doi.org/10.1051/ro/2017030 ; https://www.numdam.org/item/RO_2019__53_2_401_0/ | 실시간 위치 관측과 변화하는 이동시간을 사용하는 동적 경로모형의 공개 서지·초록. | Numdam 서지·참고문헌 확인; 전문 수치표와 GPS 입력 파일·소프트웨어·라이선스: not found. 이동시간 예측의 개선을 적재 차량 전환에 따른 공장 결품비 절감으로 대체하지 않는다. |
| Francesco Ferrucci, Stefan Bock (2015), A general approach for controlling vehicle en-route diversions in dynamic vehicle routing problems, Transportation Research Part B 77, 76–87. https://www.sciencedirect.com/science/article/pii/S0191261515000466 ; https://doi.org/10.1016/j.trb.2015.03.003 | 전환 빈도와 운전자 부담을 비교할 때 사용할 연구 질문. 서지 확인: https://www.numdam.org/item/RO_2019__53_2_401_0/ ; https://trid.trb.org/View/1354342 | 출판사 접근 403. 원본 실행 패키지·운전자별 workload 원자료·계수·적재/공차별 표·라이선스: not found. 공개되지 않은 수치나 임의의 전환 페널티를 연구 결과라고 인용하지 않는다. |

세 편을 모두 원형대로 재현할 수 있는 입력·코드·라이선스가 갖춰졌다는 증거가 없다. 따라서 아래에서는 각 메커니즘을 독립적으로 검사하는 다른 공개 자산을 조사한다.

## 2. 동적 수거·배송 — 직접 다운로드할 수 있는 공개 데이터

### 2.1 van Lon–Holvoet: 긴급도와 규모를 통제한 1,350 시나리오

Rinde R. S. van Lon, Tom Holvoet (2015), Towards systematic evaluation of multi-agent systems in large scale and dynamic logistics, PRIMA 2015, LNCS 9387, pp. 248–264, https://doi.org/10.1007/978-3-319-25524-8_16 . 저자 공개 본문: https://lirias.kuleuven.be/bitstream/123456789/512404/1/van-Lon%2C-Holvoet-2015-Towards-systematic-evaluation-of-multi-agent-systems-in-large-scale-and-dynamic-logistics.pdf . 이 논문의 중요한 차별점은 동적 주문의 실험 환경뿐 아니라 생성기와 원시 결과까지 독립적으로 공개하려고 설계한 것이다.

| 재현 자산 | 획득 경로 | 범위·이용조건 |
|---|---|---|
| 시나리오 원본 | https://doi.org/10.5281/zenodo.27364 | 1,350개 JSON 기반 .scen 파일이라고 논문 4.2절 명시. DOI 기록 페이지 직접 조회 실패; 실제 ZIP 용량·데이터 라이선스 not found. |
| 생성기 v1.0.0 | https://doi.org/10.5281/zenodo.27362 | 논문이 인용한 공개 생성기. 현행 저장소 및 라이선스 원문 직접 확인 not found. |
| 코드 및 실험 결과 | https://doi.org/10.5281/zenodo.27365 | 논문 5절의 비교 원자료. 기록 페이지 직접 조회 실패; 파일별 라이선스·크기 not found. |
| RinLog v2.0.0 | https://doi.org/10.5281/zenodo.27361 | 논문 5절 삽입·2-opt 구현 참고. 이 버전의 라이선스 not found. |
| RinSim v4.0.0 | https://doi.org/10.5281/zenodo.27360 | 시나리오 형식을 처리하는 버전. 현행 API 및 생성 유틸리티 https://rinsim.rinde.nl/design/scenario-util/ ; 재현용 버전의 파일별 라이선스 not found. |

위 DOI들은 논문의 참고문헌 9–13번에서 확인한 식별자이며, 이번 조사에서 ZIP의 무결성은 검사하지 않았다.

**확립(해당 벤치마크 정의):** 동적성(dynamism) 0.2, 0.5, 0.8; 긴급도 5, 20, 35분; 규모 배수 s=1,5,10; 27가지 조합마다 50개 시나리오. 각 시나리오는 8시간, 240s개의 주문, 10s대의 차량이다(여기서 s는 초 단위가 아니라 규모 배수). 차량 속력 50 km/h, 10×10 km 평면, 수거/배송 서비스 각각 5분이다. 시뮬레이션은 기준 종료시각 이후 차량이 모두 복귀했을 때 끝난다. 출처: 위 논문 표 2 및 4.2절. 즉 다음 식으로 독립적인 샘플 수를 검산할 수 있다.

$$
N_{\mathrm{scenarios}}=3\cdot3\cdot3\cdot50=1350,\quad
N_{\mathrm{orders}}(s)=240s,\quad N_{\mathrm{vehicles}}(s)=10s.
$$

단위는 각각 시나리오, 주문, 차량이다. 긴급도를 신규 주문 r의 수거 시간창 닫힘 시각 b_r^P와 공개 시각 a_r의 차이로 정의한다.

$$
u_r=b_r^P-a_r,\qquad \bar u=\frac{1}{|R|}\sum_{r\in R}u_r .
$$

u_r 및 평균은 분, |R|은 전체 주문 수. 이 값은 공장 재고가 고갈되기까지의 시간과 다른 개념이다. 동적성은 발생시각의 분포 형태를 측정하는 원 논문의 지표이므로 단순히 실행 도중 공개된 주문의 비율로 치환하지 않는다. 별도 지표 논문: van Lon, Ferrante, Turgut, Wenseleers, Vanden Berghe, Holvoet (2016), Measures of dynamism and urgency in logistics, EJOR 253(3), 614–624; 구현 안내 https://rinsim.rinde.nl/design/scenario-util/ .

**결과 및 한계:** 논문은 각 조합 10개, 총 270개 실험/방법에서 중앙집중 삽입과 분산 계약망 방식을 비교했다. 예시 실험에서는 긴급도가 낮은 쪽(시간 여유가 큰 쪽)에서 주문당 비용이 줄어들었고, 사용한 알고리즘에서는 동적성 변화의 영향이 작았다. 저자는 일반화하기에 두 알고리즘이 너무 기본적이며 계산시간을 무시했다고 명시한다. 해당 비교의 적재 상태별 전환 횟수·운전자 부담·정확한 원시 비용 수치: not found(원자료 다운로드 미확인). 이 연구는 적재 트레일러 우회가 유리하다는 증거가 아니다. 출처: 논문 5.2–6절, 위 DOI.

**TAKT 적용 제안:** 원본은 8시간의 주문 발생 시계열 검증에 사용하고, 8.6일 제조 판에 그대로 스케일링하지 않는다. 신규 긴급 외생 주문 수와 발생 시각은 모든 실험 팔에서 고정한다. 시간창 여유와 BOM 결품 위험을 별도의 요인으로 만들어 효과를 분리한다. 원래 재현에서 계산시간을 무시한 관례를 가져오지 않고 정책 실행 지연도 계측한다.

### 2.2 Jeong–Chae 2024: 동적 주문 도착 스냅숏의 누수 방지 시험

Dongjin Jeong, Junjae Chae (2024), Problem data for Dynamic Pickup and Delivery Problem(DPDP), Mendeley Data V1, https://doi.org/10.17632/5h526jk8j9.1 ; https://data.mendeley.com/datasets/5h526jk8j9/1 .

- 획득: 저장소 Download All, Timely ratio / Dynamism / Rep 하위 디렉터리. **CC BY 4.0** 명시.
- 크기: 각 replication은 360개 주문을 포함한다. 전체 replication 수, 압축 크기, 연결 논문·실행 코드: not found.
- 데이터 사전: currOrder(신규 주문), vehicleList, prevOrderList, vehicleScheduleList, vehicleLocation. 수령 시점 차량 위치와 계획을 함께 표현하는 데 참고할 수 있다. 저자 설명은 연구에 currOrder를 사용하도록 안내한다.
- 모델 관례: 특정 시각 정확히 도착해야 하는 timely 유형과 해당 시각까지 도착하는 within 유형 구분. 동적성 설정은 주문 발생 간격의 분포를 변화시킨다.
- 한계/결함 위험: 타 정책의 스냅숏에 들어 있는 vehicleScheduleList나 vehicleLocation을 새 정책의 상태로 강제하면 내생 상태를 외생 입력처럼 고정하게 된다. 이는 본 조사에서 제안하는 누수 방지 점검이며 저자 데이터에 실제 오류가 있다는 주장이 아니다. 데이터 출처는 van Lon–Holvoet 자료를 변형한 것으로, 실제 GPS 추적이나 운전자 ACK 기록이라고 볼 근거는 not found.

**재생 제안:** 외생 주문 이벤트 currOrder만 타임라인으로 추출하고 각 팔은 자신의 차량 위치, 경로, 적재 상태를 다시 계산한다. 원래 timely 유형을 원형 재현할 때는 다음처럼 시간 편차를 별도 집계한다(제안 지표).

$$
E_{\mathrm{within}}=\sum_{r\in R_w}\max(0,t_r-d_r),\qquad
E_{\mathrm{timely}}=\sum_{r\in R_t}|t_r-d_r|.
$$

t_r: 실제 서비스 시각(원본 시간 단위 확인 후 틱으로 변환); d_r: 요청 시각; R_w, R_t: 해당 유형의 고정 주문 집합. 단위는 주문·틱. 미완료 주문은 0으로 넣지 않고 미완료율을 함께 보고한다. 이 지표는 데이터 유형을 활용하기 위한 독자 제안으로 해당 논문의 공식 목적함수나 TAKT의 작지 지각 장부를 변경하지 않는다.

### 2.3 Kilby–Montemanni 동적 VRP: 경로 갱신과 미서비스 검사

Michał Okulewicz (2021), DVRP Kilby's instances for Dynamic Vehicle Routing Problem, Mendeley Data V5, https://doi.org/10.17632/3fwc3twwn6.5 ; https://data.mendeley.com/datasets/3fwc3twwn6/5 . 관련 연구: M. Okulewicz, J. Mańdziuk (2019), A metaheuristic approach to solve Dynamic Vehicle Routing Problem in continuous search space, Swarm and Evolutionary Computation 48, 44–61, https://doi.org/10.1016/j.swevo.2019.03.008 .

- 22개 동적 VRP 인스턴스. 위치 x,y, 화물 수요, 등장 시각. 데이터는 CC BY 4.0. Download All로 획득한다. 전체 ZIP 크기 not found.
- 원 데이터가 명시하는 수동 cut-off 설정은 재현 시 반드시 기록한다. 저장소 설명에 문헌에서 통상 0.5를 사용한다고 되어 있으나 이를 제조 긴급도 임계값으로 채택하지 않는다.
- 관련 소프트웨어 링크 https://sourceforge.net/p/continuous-dvrp/ 및 결과 시각화 https://pages.mini.pw.edu.pl/~mandziukj/dynamic/index.html%3Fpage_id=67.html 을 데이터 저장소가 제공한다. 이번 조사에서 실행 코드 라이선스, 빌드 버전과 독립 검증 여부는 not found.
- **검증 가능:** 신규 수요 공개, 기본 동적 경로 재계산, 거리와 미서비스 보고.
- **검증 불가:** 이미 적재된 제조 운송 쌍의 화물 소유권·3D 배치·축하중·트레일러 결합·BOM. 이 데이터는 동적 VRP로서 PDPTW 및 물리 적재 검증과 동일하지 않다. 주문 공개를 일부 숨기거나 cut-off를 팔마다 변경하면 동일 인스턴스 비교가 아니게 된다.

### 2.4 기타 정적/동적 인스턴스와 재현성

| 자산(서지) | 규모·라이선스·획득 | 용도 및 한계 |
|---|---|---|
| Emmanouil Nisyrios (2026), Dynamic PDPCDPG with Rolling-Horizon, Mendeley Data V2, https://data.mendeley.com/datasets/93w8ynrk59/2 | 위치 파일·시간창 파일의 짝; 원천 Wen 등 crossdock 자료 https://doi.org/10.11583/DTU.11786763.v1 . V1 비교 메타데이터는 CC BY 4.0; V2 개별 라이선스 및 전체 개수·크기 not found. | 물류센터에서 인계하는 경우를 별도 확장 팔로 시험할 후보. 동적 부패성 제품 문제를 현재 자동차 부품의 실제 권리/환적 허용 계약으로 오인하지 않는다. |
| Emeline Leloup, Celia Paquay, Thierry Pironet, José Fernando Oliveira (2024), Three-dimensional loading vehicle routing problem with split pickups and time windows: instances and results, Mendeley Data V1, https://doi.org/10.17632/y9rf4nj7rd.1 ; https://data.mendeley.com/datasets/y9rf4nj7rd/1 | 벨기에 서비스 제공자 조사 특성을 반영한 240개 실용 인스턴스, Krebs 원 인스턴스 및 새 인스턴스의 휴리스틱 결과 폴더. Download All; 개별 라이선스·ZIP 크기 not found. | 다회 수거 후 3D 적재/시간창 조합, 분할 수거를 허용하는 별도 변형. 동적 주문/실시간 GPS나 고정된 배송 확약의 적재 차량 전환 실측이 아니다. |
| Carolin Hasse, Stefan Irnich (2025), Branch-price-and-cut for the vehicle routing problem with simultaneous delivery and pickup, time windows, and load-dependent cost, Mainz 기술보고서 LM-2025-03, https://github.com/carolinhasse/VRPSDPTW-LDC ; https://logistik.bwl.uni-mainz.de/tech-reports/ | FleetFiles, instances, results, data_description.pdf, LICENSE 파일 목록 확인. 개별 라이선스 종류, 전체 개수 및 바이트 크기 not found. | 같은 정류장에서 수거와 배송이 일어날 때 적재량에 따라 이동비가 달라지는 검사에 적합. 동적 수거-배송 짝의 귀속 변경과는 다른 정적 SPD 문제이며, 제공 결과는 독립 실측이 아니다. |

이 후보는 개별 파일 라이선스 확인 후에만 재배포·통합한다. 읽을 수 있다는 사실을 오픈소스 허가로 해석하지 않는다.

## 3. 정류장별 적재 물리 — 가장 직접적인 추가 공개 데이터

### 3.1 Çalık–Juwet–Yaman–Vanden Berghe: 다중 하역·축하중·화물 고정

Hatice Çalık, Marc Juwet, Hande Yaman, Greet Vanden Berghe (2023), Cargo securing under multi-drop and axle weight constraints, European Journal of Operational Research 307(1), 157–176, https://doi.org/10.1016/j.ejor.2022.08.031 ; 원문 색인 https://www.sciencedirect.com/science/article/pii/S0377221722006749 . 데이터: 저자 동일, 2022, Mendeley Data V1, https://doi.org/10.17632/4zhjc3sj8d.1 ; https://data.mendeley.com/datasets/4zhjc3sj8d/1 .

- 획득: Download All 또는 개별 TXT. 데이터 **CC BY 4.0**. 페이지에 21개 TXT 항목 표시(전체 데이터 개수가 이와 같다고 단정하지 않음); 예제 NII-P7C3M.txt 122 B. 전체 압축 크기 및 원 MIP 실행 코드 라이선스 not found.
- 첫 줄: 고객/그룹 수, 팔레트 수. 후속 행: item ID, 고객 ID, 긴 변(cm), 짧은 변(cm), 질량(kg). 예제는 고객 3개와 팔레트 7개이다. 저장소 공개 예제에서 첫 두 팔레트가 각 120×80cm/500kg, 다음 세 팔레트가 각 120×80cm/1,500kg, 마지막 두 팔레트가 각 120×100cm/2,400kg이다. 데이터 출처: 위 Mendeley 페이지.
- **직접 산출한 검산:** 총 화물 질량은 2×500+3×1500+2×2400=10,300kg, 팔레트 총 바닥면적은 5×1.20×0.80+2×1.20×1.00=7.20m². 고객 그룹 1,2,3의 화물 질량은 각각 1,000, 4,500, 4,800kg이다. 이 수치는 제공 예제에서 산출한 것이며 차량 적법 적재량이나 최적 배치 결과가 아니다.
- 논문 모델은 정해진 방문 순서, 후면 출입구, 팔레트를 쌓지 않는 평면 배치, 팔레트 90도 회전, 다른 고객 팔레트의 재취급 금지를 둔다. 차량 하중과 고정 상태를 각 고객 정류장에서 재검사한다. 이것은 구체적인 산업 응용에 따른 보수적 모델 관례이지 모든 트럭의 법적 하역 방식은 아니다. 위 EJOR 논문.
- **검증 가능:** 동일한 화물 수량이라도 순서·접근성·고정·하중 분포가 다르면 판정이 달라짐; 화물 ID 및 수하인 보존.
- **검증 불가:** 주행 중 긴급 주문의 실시간 도착, 운전자 근무시간, 실제 차량 길이·축하중 한도와 고정 장치 정보가 모두 들어 있다는 확인, 화물 동역학 실차 실험. 공개 TXT에는 위 항목 외의 차량 파라미터가 제시되지 않으므로 논문 차량 모델 또는 검증용 명시적 합성 차량 제원이 별도로 필요하다.
- 알려진 한계: 논문에서 MIP 격자화에 따라 변수 및 제약 수가 커질 수 있다고 설명한다. 일반적인 2D bin packing이 이 문제를 자동으로 풀어주는 것이 아니다. 이번 조사에서 최적 정답 파일의 수와 실제 실행시간의 전체 표는 not found.

### 3.2 Krebs–Ehmke–Koch: 3D 적재·시간창과 세미트레일러 축하중

| 저자 공개 자료 | 크기·조건 | 획득 및 라이선스 |
|---|---|---|
| Corinna Krebs, Jan Fabian Ehmke, Henriette Koch (2020), Instances for combined 3D Loading and Vehicle Routing Problems, OVGU 연구데이터, https://doi.org/10.24352/UB.OVGU-2020-139 | 20/60/100 고객, 200/400 품목, 3/10/100 품목 유형. 시간창, 축하중, 취약성, 지지 강도, 차량 용량. Overview.zip 1.51 MB. | 대학 저장소 파일 다운로드, **CC BY-SA 4.0**. 라이선스 원문 메타데이터 https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full |
| Corinna Krebs, Jan Fabian Ehmke (2021), Instances for the Axle Weight Constraint in Combined Vehicle Routing and 3D Loading Problems, OVGU, https://doi.org/10.24352/UB.OVGU-2021-023 | Semi-Truck_Trailer_2021.zip 241.33 KB; Gendreau_et_al_2006.zip 65.26 KB. 새로운 세미트레일러 자료 고객 30/60/90/120, 품목 200/400, 품목 유형 10/100. | **CC BY 4.0**. https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full |

대학 메타데이터는 원래 Gendreau 등의 2006 3L-CVRP 자료에 축하중 계산에 필요한 정보가 없어서 실제 차량 자료를 이용해 추가했다고 명시한다. 따라서 원본 3L-CVRP 결과를 축하중까지 검증한 기준으로 쓰면 안 된다. 전체 조합 수, 차량별 세부값, 원 솔버 공개 라이선스: not found(압축 파일 미검사). 관련 연구 링크 https://doi.org/10.24352/UB.OVGU-2020-140 . 위 자료의 실제 차량 제원 사용은 축하중 인스턴스에 한정된 사실이며 전체 배차의 실제 관측이라는 뜻은 아니다.

**제안:** 동일한 경로·화물에 대해 ① 단순 총중량 ② 3D 충돌/지지 ③ 각 하역 후 접근 ④ 각 하역 후 축하중 검사의 통과/실패 차이를 기록한다. 2020년 BY-SA 데이터에서 파생된 데이터를 외부 배포할 때 동일조건변경허락의 적용 여부를 확인하고 원 파일·파생 파일을 구분한다. 라이선스: https://creativecommons.org/licenses/by-sa/4.0/ ; https://creativecommons.org/licenses/by/4.0/ .

### 3.3 축하중과 접근성의 독립 검증기: 간단한 정답부터

이 절 수식과 예제는 위 자료의 물리적 제약에서 착안한 **TAKT용 제안**으로, 공개 논문 표에서 복사한 결과가 아니다.

정류장 j의 각 작업 전후 남은 화물 집합 B_j와 단위 u의 질량 m_u(kg), 1차원 무게중심 좌표 x_u(m)를 유지한다. 빈 장비 질량·중심을 포함하여 두 지지점이 x=0, L(m)에 있는 강체의 단순 정적 평형 정답을 만들 수 있다.

$$
M_j=m_0+\sum_{u\in B_j}m_u,\qquad
F_{2,j}=\frac{g(m_0x_0+\sum_{u\in B_j}m_ux_u)}{L},\qquad
F_{1,j}=gM_j-F_{2,j}.
$$

F_1,F_2: 지지 반력 N; m_0: 빈 장비 질량 kg, x_0: 빈 장비 중심 m, g: 모델에서 정한 중력가속도 m/s². F/g를 kg 상당 하중으로 비교한다. 적용 조건은 평평한 도로의 정적 강체와 두 지지점이다. 세미트레일러의 킹핀 반력과 트랙터 전후 차축으로의 전달은 두 단계 평형으로 계산해야 하며 모든 축을 한 쌍으로 축약하면 개별 축 규제 검사로 사용할 수 없다. 원천 근거: https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejor.2022.08.031 .

재현용 최소 사례(합성): L=6m, 빈 장비 m_0=2,000kg, x_0=3m, 앞 화물 A=1,000kg/x=1m, 뒤 화물 B=1,000kg/x=5m. 두 화물 적재 때 반력은 각각 2,000kg 상당; A를 하역한 후 앞 지지점 1,166.67kg, 뒤 지지점 1,833.33kg 상당이다. 가상의 최소 앞쪽 하중 조건 1,500kg 상당을 설정하면 출발은 통과, A 하역 이후는 실패한다. 이 가상 한도는 법규 수치가 아니다. 참고로 고정 위치에서 양의 질량을 단순 제거할 때 각 지지점 반력이 항상 증가하는 것은 아니다. 하역 후 위반을 시험하려면 최소 하중·하중 비율·지지점 밖 오버행 또는 재배치 등 실제 제약과 조건을 명시한다.

접근성은 화물의 운반 단위별 순서와 충돌 검사로 분리한다. 출입문이 한쪽이며 선형 스택일 때는 B_j의 맨 뒤에 놓인 ID가 요청된 하역 ID와 같은지 검사한다. 2D/3D에서는 예정 하역 단위의 이동 경로가 잔류 팔레트나 벽체와 교차하지 않아야 한다(위 Çalık 연구의 직선 후면 하역 관례). 다른 단위를 임시 하역하여 경로를 만드는 것은 현재 기본 팔에 없던 재취급 권한·시간을 새로 도입하는 것이다.

검증기 정확도는 다음으로 집계한다.

$$
\mathrm{FAR}=\frac{N(\text{정답 불가능, 검사기 가능})}{N(\text{정답 불가능})},\quad
\mathrm{FRR}=\frac{N(\text{정답 가능, 검사기 불가능})}{N(\text{정답 가능})}.
$$

비율 또는 ×100한 %. 분모는 사전 작성한 독립 정답이 있는 후보/정류장 상태 수이며, 분모 0이면 N/A. 경로 전체 성공은 모든 작업 전후 및 주행 구간 검사를 통과한 경우만 1. 검사기가 스스로 생성한 정답으로 자기 정확도를 주장하지 않는다.

## 4. 트랙터·트레일러·화물 분리의 벤치마크: VeRoLog Swap-Body VRP

KU Leuven 공개 Swap-Body Vehicle Routing Problem automated benchmarks, First VeRoLog Challenge 문제(Clautiaux 등 2014 문제 설명), https://benchmark.gent.cs.kuleuven.be/sbvrp/ ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ . 세부 저자 전원 및 논문 서지 확인 not found; 본 절은 대회 공식 문제·파일 형식에서 확인한 사실에 한정한다.

| 자산 | 웹페이지 표기 크기 | 획득 |
|---|---:|---|
| 대회 인스턴스 | 38 Mb | 위 문제 페이지 ZIP |
| 추가 인스턴스(상세 형식) | 53 Mb | 위 문제 페이지 ZIP |
| 추가 인스턴스(압축된 유클리드 형식) | 0.3 Mb | 위 문제 페이지 ZIP |
| 대회 솔버 결과 | 70 Kb | solution ZIP |
| 추가 인스턴스 솔버 결과 | 350 Kb | solution ZIP |
| 검증기 및 시각화 | 크기 not found | 홈페이지 Resources 안내 |
| 데이터·검증기 라이선스 | not found | 공개 배포 안내만 확인, 라이선스 확인 전 코드를 재배포하지 않는다 |

파일 명세 https://benchmark.gent.cs.kuleuven.be/sbvrp/media/input_output.pdf 에 의하면 상세 형식은 Locations.txt, Vehicles.txt, SwapActions.txt, DistanceTimeCoordinates.txt, DistanceTimesData.txt의 조합이다. Locations에는 depot/swap location/customer와 트레인 접근 허용 여부, 교환 가능 여부가 있고, Vehicles에는 TRUCK, SEMI_TRAILER, SWAP_BODY 각각의 용량·거리당 비용·시간당 비용·사용 고정비가 있다. 공개된 형식 문서의 단위는 용량 load unit, 거리비 monetary unit/km, 시간비 monetary unit/hour이다. 공식 검증기 실행·라이선스 확인과 PDF 페이지 이미지 검증은 이번 조사에서 수행하지 못했다.

**확립(모델 구조):** 차량과 별개 운반 장비에 비용·용량을 귀속하는 벤치마크가 있다. 다만 스왑바디는 우리 모델의 단일 트랙터+세미트레일러와 구조적으로 같은 장비라고 할 수 없다. 정적 대회 결과를 운행 중 신규 긴급 공장 전환의 성과로 일반화할 수 없다.

**TAKT 매핑 제안:**

- tractor/truck ID: 주행·운전·임금·연료 비용 귀속. trailer 및 swap body ID: 자체 점유·자본/감가와 고정비 귀속. freight ID: 단위 질량·원 소유자/수령인·현재 장비. 차량의 집합을 교환할 때도 물리 화물은 원래 놓인 장비에 남는다.
- 결합의 유일성: 동일한 시간 t에 한 트랙터가 동시에 둘 이상의 트레일러에 연결되지 않도록 현재 판의 차량 조합을 검사한다. 여러 장비를 끄는 대회 모형 자체를 재현할 때는 해당 모형의 연결 규칙을 따르되 이를 별도 프로필로 보관한다.
- 화물 보존: 각 화물 u의 위치 후보 집합 L_u에 대해 \(\sum_{\ell\in L_u}x_{u,\ell,t}=1\). x는 해당 물리 장소(공장, 트레일러, 명시적 인계 중 상태 등)에 존재하면 1, 아니면 0인 지시변수이다. 인계가 원자적으로 완료되지 않으면 상대 트레일러의 소유/보관 상태를 수정하지 않는다.
- 공차, 빈 트레일러 견인, 무트레일러 트랙터(bobtail), 적재 주행을 별도 거리 장부로 만든다. 차량별 고정비·변동비를 기존 장부의 계산 단위로 매핑하되 새 고정비를 임의 추가하지 않는다.

위 검사는 대회 장비와 비용 분리 개념에서 도출한 제안이며 실제 TAKT 장비 매핑 파일·트레일러 교환 실측 시간·물류 계약은 not found.

## 5. 시뮬레이션 코드 — 독립 실행 오라클과 실제 도로 분기

### 5.1 dvrpsim: 공장 DPDP의 다른 실행 구현

Markó Horváth, Tímea Tamási (2025), A general modeling and simulation framework for dynamic vehicle routing, EURO Journal on Transportation and Logistics 14, 100159, https://doi.org/10.1016/j.ejtl.2025.100159 ; https://www.sciencedirect.com/science/article/pii/S2192437625000081 .
코드 https://github.com/sztaki-hu/dvrpsim (**MIT**, 저장소 표시), 설치 https://pypi.org/project/dvrpsim/ 및 https://sztaki-hu.github.io/dvrpsim/ : Python 3.8 이상에서 python -m pip install dvrpsim. PyPI 페이지의 릴리스 날짜 2024-11-04 확인. 압축 코드 크기 및 고정 커밋 SHA not found.

기본 문서 https://sztaki-hu.github.io/dvrpsim/src/introduction/basics.html 는 이벤트/주기 기반 의사결정, 차량·주문·방문·수거/배송 목록, 시간창, 용량, LIFO, 도크 용량 및 결정 연기 등의 모델 특성을 설명한다. 실제 도로상의 법적 전환 노드·운전자 ACK·화물 소유권을 자동으로 모두 지원한다는 증거는 not found.

핵심 새 자산은 ICAPS DPDP 별도 예제이다. https://sztaki-hu.github.io/dvrpsim/src/case_studies/dpdp/1_prob.html . 원래 대회와 같은 LIFO, 도크 수, 선착순 대기, 도크 접근 절차, 10분 의사결정, 파일 교환을 예제로 모델링한다. 문서에는 **dummy routing algorithm의 proof of concept이며 기존 해법 재현을 시도하지 않았음**이 명시되어 있다.

따라서:
1. 같은 ICAPS 입력을 원 시뮬레이터와 dvrpsim에 제공하여 도착, 서비스 시작/종료, 수거/배송, 도크 대기, 점수를 대조한다.
2. 먼저 두 구현의 규칙 차이를 해소한다. 10분은 TAKT 기준 20틱이지만 원본 초/분 단위 및 반올림은 원본 재현에서 유지한다.
3. dvrpsim을 독립 이벤트 검사기로 활용할 수 있는지 시험한다. 아직 실제 이벤트 일치율 not found.
4. 두 엔진이 동일한 불완전 경로를 통과시킨다고 제조 물리·법규가 안전하다고 결론내리지 않는다.
5. 전환 허용 위치를 실도로 링크로 확장할 때는 별도 이동 모델과 ACK 검사기가 필요하다.

### 5.2 Eclipse SUMO: 목적지 변경의 물리적 위치 보존

코드 및 획득 https://github.com/eclipse-sumo/sumo ; 공식 문서 https://sumo.dlr.de/docs/TraCI/Change_Vehicle_State.html ; 라이선스 안내 https://sumo.dlr.de/docs/Libraries_Licenses.html (기본 EPL-2.0, 개별 데이터 및 의존성 예외 확인; OSM 기반 테스트 입력은 ODbL). 정해진 릴리스의 바이너리 크기·이번 실행 커밋 not found.

공식 API 문서상 다음 차이가 중요하다.

| 기능 | 검증에 이용할 수 있는 동작 | 위험한 혼용 |
|---|---|---|
| setRoute / setRouteID | 새 경로가 현재 edge를 포함하도록 구성, 해당 위치에서 계속 운행 | 현재 edge 제거 또는 주행이 이미 진행된 부분을 삭제하는 전환 |
| insertStop / replaceStop | 경로와 정류장 목록의 변경을 실행하는 테스트 | 이미 완료된 수거·하역까지 대체해 버리는 작업 |
| rerouteTraveltime | 기존 목적지까지의 이동 경로를 수정 | 기존 목적지로 가는 도로 우회와 다른 공장 방문을 삽입하는 것을 혼동 |
| moveTo / moveToXY | 별도의 위치 조작 기능 | 긴급 배차 구현에 사용하여 이동거리·진행 상태·법적 방향을 우회하는 순간이동 |
| vClass / lane permissions | truck/trailer 유형별 도로 접근 제한 검사 | 접근 속성이 없는데 실제 법적 통행을 보장한다고 가정 |

출처: https://sumo.dlr.de/docs/TraCI/Change_Vehicle_State.html ; https://sumo.dlr.de/docs/Simulation/VehiclePermissions.html ; https://sumo.dlr.de/docs/Definition_of_Vehicles%2C_Vehicle_Types%2C_and_Routes.html .

**알려진 구현 제약:** 문서에서 경로 변경은 차량이 교차로 내부에 있지 않을 때 가능하고, 현재 edge가 새 경로에 없으면 오류가 발생한다고 설명한다. moveToXY가 기존 경로 외 edge로 차량을 보내면 경로가 한 edge가 되어 다음 명령이 없을 경우 차량이 사라질 수 있다는 경고도 있다. 이것은 SUMO의 API 제약이고 법령에서 규정한 모든 의사결정 지점의 목록은 아니다. TAKT는 주행 중 계산과 실제 경로 적용을 분리하고, 적용 시 허용된 연결·차량 제약을 검사해야 한다.

**재현 가능한 최소 시험(제안):** 네트워크를 진입 링크 e, 합법적 후속 링크 a,b, 접근 금지 링크 c로 만든다. e에서 신규 요청이 발생했을 때 e의 주행거리를 삭제하지 않으며, 승인된 후보만 a 또는 b로 연결한다. c는 접근 권한으로 거절한다. 교차로 내부에서는 적용을 연기한다. 동일한 초기 위치·속도·시뮬레이션 시드로 A/B/C를 비교하고 차량 ID와 실제 거리·시간 연속성을 확인한다. 이것은 SUMO 코드가 특정 실제 공장 길에서 합법성을 보증한다는 주장이 아니다.

### 5.3 이동시간 검증 입력: BonnTour

Jannis Blauth, Stephan Held, Dirk Müller, Niklas Schlomberg, Vera Traub, Thorben Tröbst, Jens Vygen (저자 명단은 데이터 페이지), BonnTour: benchmarks & solutions for vehicle routing with time-dependent travel times, University of Bonn 데이터 저장소, 2024-09-20 V1.0, https://doi.org/10.60507/FK2/X22BKR ; https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/ .

- 획득: 데이터 카탈로그의 live repository. **CC BY-NC 4.0**. 원 지도 OpenStreetMap ODbL, 원 속도 Uber Movement 비상업 조건도 명시한다. 따라서 공개 상업 게임에 직접 번들할 자산으로 분류하지 않는다. 정확한 파일 수·용량·원 연구의 전체 성적 및 별도 솔버 라이선스 not found.
- 검증 가능: 시간 의존 이동시간과 도로상 출발 시각을 반영한 경로 계산·ETA 시험. 정적 거리만 사용한 근사와 비교하는 데 적합하다.
- 검증 불가: 실제 배송 계약·화물 귀속·운전자 인지 부담·공장 정지비. 기존 노선과 새 배송 정류장 변경의 효과를 직접 분리한 실측 원자료 not found.
- 합법적인 차량 종류별 진입 제한이 모두 들어 있는지 확인되지 않았다. 따라서 지도 자료만으로 법규 준수 판정 금지. NC 조건: https://creativecommons.org/licenses/by-nc/4.0/ .

## 6. 운전자 법규와 실측 운행 자료

### 6.1 Goel: 운전자 법적 시간 예제

Asvin Goel (2009), Vehicle Routing and Scheduling with Drivers' Working Hours, Transportation Science 43(1), 17–26, https://doi.org/10.1287/trsc.1070.0226 ; 저자 배포 https://www.telematique.eu/research/downloads/ 의 VRTDSP_Instances.zip. 관련 Asvin Goel, Stefan Irnich (2017 인쇄권호, 2016 온라인), An Exact Method for Vehicle Routing and Truck Driver Scheduling Problems, Transportation Science 51(2), 737–754, https://doi.org/10.1287/trsc.2016.0678 .

- 공개 ZIP은 Solomon 시간창 인스턴스를 개조한 것으로 저자 페이지가 명시한다. 시간 단위 분, 주행시간은 좌표 간 유클리드 거리의 소수점 아래를 버린 값, 주행거리는 그 주행시간을 12로 나눈 값이다. 다운로드 페이지의 환산 관례를 원형 재현에서 지킨다. ZIP 크기, 개수, 배포 라이선스, 정확 최적해 전체 파일 not found.
- 저자 페이지는 Goel (2010), Truck Driver Scheduling in the European Union, Transportation Science 44(4), 429–441, https://doi.org/10.1287/trsc.1100.0330 의 정오표 다운로드도 안내한다. 원 논문의 오류를 교정하는 자산이므로 사용할 규칙 버전·정오표의 확인 여부를 기록한다. 정오표 내용 자체의 검증 not found.
- 검증 가능: 고객 시간창을 지키면서 운전과 휴식의 일정이 가능한지; 초기 운전 시간 및 남은 근무 시간 차이에 따른 거절.
- 검증 불가: 운전자 메시지 피로의 실제 측정, 신규 목적지 ACK 시간, 2026년 모든 지역 법규. 오래된 모형의 시간 제약을 최신 법규의 대체물로 쓰지 않는다.
- EU 공식 규정 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ 및 미국 공식 규정 안내 https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations 에서 해당 판의 법규 프로필을 별도로 확인한다. 일본/한국 판 현행 완전 프로필 not found. 기존 판의 법규 모델은 이번 비교에서 임의 변경하지 않는다.

### 6.2 DT-CARGO: 독일 대형 트럭 실제 운행·정차 특성

Georg Balke, Lennart Adenaw (2023), Heavy commercial vehicles' mobility: Dataset of trucks' anonymized recorded driving and operation (DT-CARGO), Data in Brief 48, 109246, https://doi.org/10.1016/j.dib.2023.109246 ; 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ .

| 자료 | 크기 및 획득 | 라이선스·검증 한계 |
|---|---|---|
| 2023 데이터 V1.0 | 5.7 GB dt_cargo.zip, https://zenodo.org/records/7599687 ; https://doi.org/10.5281/zenodo.7599687 | 데이터 별도 라이선스 유형 not found(논문은 CC BY 4.0). |
| 2025 공개 데이터 기록 | 9.7 GB dt-cargo.zip, https://zenodo.org/records/16411298 | 변경사항과 개별 데이터 라이선스 not found; 2023 버전과 파일 해시가 다르므로 같은 파일로 간주하지 않는다. |
| 전처리/시각화 관련 코드 | https://github.com/TUMFTM/dt-cargo ; https://doi.org/10.5281/zenodo.7599656 | 코드 라이선스·고정 버전·실행 여부 not found. |

확립(논문 및 아카이브 기술): 독일 운송사 네 곳의 N3급 트럭 54대에 GPS 기록 장치를 설치했으며, 주행 데이터 누적 126만 km, 위치/속도 기록 주파수 10Hz. 익명화를 위해 원 GPS 좌표를 제거하고 트랙 거리 및 목적지의 의미 분류 등으로 바꾸었다. 논문 초록의 조사 기간은 7개월, 데이터 아카이브 설명에는 12개월로 되어 있어 두 기록의 기간 차이가 있다. 동일한 표본 기간으로 환산하지 않고 분석 전에 버전을 선택한다. 원천: 위 Data in Brief 논문과 Zenodo 기록.

검증 가능: 주행 구간 거리·시간·속도 분포, 정차 유형/시간 분포, 실제 차량 운행 특성의 범위. 독일 판에 적용하는 근사 검증용 실측 후보이다.
검증 불가: 제거된 GPS 경로를 되살려 법적 분기점의 실도로 위치를 검증하거나, 특정 주문을 언제 받았고 운전자가 어느 지시를 ACK했는지, 적재 화물 단위 또는 전환 전후 제조 정지비를 관측하는 것. 이러한 정보를 완전히 갖춘 공개 실제 차량 기록은 not found.

제안: 공개 속도 시계열 v_i(m/s)에서 30초 단위 주행 거리를 적분하고 엔진 거리와 비교한다.

$$
d_k=\sum_{i\in I_k}v_i\Delta t_i/1000,\qquad
\mathrm{MAE}_{d}=\frac{1}{K}\sum_{k=1}^{K}|\hat d_k-d_k|.
$$

d_k: 관측 k번째 30초 구간 거리 km, I_k: 해당 구간의 유효 측정, Δt_i: 초, K: 완전 관측 구간 수, \hat d_k: 모델 예측 km. 누락·중복·속도 단위·10Hz 표본 시계열의 실제 간격을 확인하고 유효 구간만 포함한다. 장거리/도심/정차 등 코호트별 오차를 분리한다. 데이터에 근거한 실제 TAKT 거리·정차 오차 값은 not found(분석 미수행).

## 7. 대회 재현성의 실제 결함 — ICAPS DPDP를 그대로 가져오면 안 되는 이유

기존 종합 보고서가 소개한 Huawei DPDP와 EURO–NeurIPS를 재차 일반 설명하지 않고, 비교 타당성에 필요한 정량 결함에 집중한다.

Jianye Hao 등 (2022), Introduction to the dynamic pickup and delivery problem benchmark—ICAPS 2021 competition, arXiv:2202.01256, https://arxiv.org/abs/2202.01256 ; 원 데이터 및 시뮬레이터 https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; 모 저장소 https://github.com/huawei-noah/xingtian 은 MIT를 표기하지만 대회 입력 및 승리팀 제출물에까지 동일 라이선스가 적용된다는 증거는 not found. 승리팀 소스 링크 https://competition.huaweicloud.com/information/1000041411/Winning (후속 논문의 공개 링크, 이번에 직접 다운로드하지 않음).

Markó Horváth, Tamás Kis (2025), On recent computational results for a dynamic pickup and delivery problem, Memetic Computing 17, article 27, https://doi.org/10.1007/s12293-025-00462-6 ; https://link.springer.com/article/10.1007/s12293-025-00462-6 .

| 출처에 명시된 수치·결과 | 의미 |
|---|---|
| 64 인스턴스, 153 공장, 8개 인스턴스 세트, 10분마다 정책 호출(2025 논문 2절) | 도크·차량·주문·거리 및 이동시간으로 구성된 공개 대회 모델이다. 주문 모두 배송 뒤 종료하며 TAKT의 고정 종료 장부와 다르다. |
| 도크 무제한 변형에서 silver 알고리즘 95%, bronze 88% 더 좋은 결과(2025 논문 Observation 2의 표현) | 동일 알고리즘도 제약을 완화하면 점수가 크게 변한다. 보고된 개선율은 이 논문이 사용한 대회 점수의 비교이지 긴급 공장의 정지비 절감률이 아니다. |
| Set 2의 8개 인스턴스 중 silver 7개가 기술적 제약으로 실패(2025 논문 Remark 2) | 계산 7/8=87.5%. 대상 세트의 실행 실패율이며 운전자 서비스 실패율이 아니다. 저자들은 simulate_environment.py 128–130행을 제거하여 해당 실행을 수행했다고 밝힌다. |
| gold 알고리즘은 비결정적, 비공개 memetic 알고리즘은 재현 대상에서 제외(2025 논문 Remark 1) | 실행 가능한 코드를 가진 방법만 동일한 재현 증거를 확보할 수 있다. 실행 실패를 누락한 채 성공한 사례만 평균하지 않는다. |

출처: 위 Springer 원문. 저자들은 Zhou 등 2024년 논문의 도크 무제한 완화가 원 대회 문제로 표시된 점을 지적하고 두 공개 방법으로 재현 비교했다. 이는 문서화된 기술 비판이며, 연구자 의도나 부정행위를 추정하지 않는다. 원 논문의 모든 결과에 대한 독립 검증 또는 저자들의 별도 응답: not found.

**이 사례가 X017에 주는 경고:** 실제 전환이 도크 대기·기존 배송을 악화시킬 수 있는 상황에서, 경로 후보 평가 중 도크 예약을 빼거나 모든 차량의 도크 가용을 가정하는 순간 실험의 질문이 바뀐다. 기본 A/B/C 모두에서 원래 도크 제약을 유지하고, 도크 무제한은 별도의 D(relaxation)라는 명시적 대안만 허용한다.

**공개 점수와 운전자 서비스의 구분:** 기존 보고서의 Ichoua–Gendreau–Potvin(2000) 및 Regan–Mahmassani–Jaillet(1998)은 전환 정책에서 기존 지각 또는 미수거 요청이 영향을 받는 근거로 이미 소개되었다. https://doi.org/10.1287/trsc.34.4.426.12325 ; https://rosap.ntl.bts.gov/view/dot/60886 . 원 연구의 실행 시드·적재별 로그·완전한 재현 프로그램은 not found. 본 조사에서 더 찾은 수치(위 95/88%, 7/8, van Lon 270개 비교)는 재현 제약 및 데이터 규모의 증거이지, 적재 차량의 전환이 운전자의 부하를 몇 % 늘린다는 실측 증거가 아니다. Ferrucci–Bock의 정량적 운전자 workload 원시 데이터와 공차/적재별 서비스 실패 교차표는 not found. 대회 출전 결과를 대신하여 그 수치를 추정하지 않는다.

## 8. 통합 데이터 계약: 외부 자산을 원형 보존하고 내부 확장을 분리

이 절은 위 자료를 실제로 사용하는 X017용 설계 제안이다. 프로젝트 코드 수정이 아니다.

### 8.1 입력/상태/실행 추적 스키마

| 파일 또는 이벤트 표(제안) | 최소 필드 | 근거·검증 자산 |
|---|---|---|
| source-manifest | source_url, version, download_date, license, archive_sha256, raw_file_count, importer_commit, known_limitations | 공개 아카이브와 버전 https://data.mendeley.com/datasets/3fwc3twwn6/5 ; https://zenodo.org/records/7599687 |
| external_orders | order_id, reveal_tick, pickup, delivery, quantity, hard/soft window, due_tick, consignee, urgency_source | Jeong–Chae currOrder https://data.mendeley.com/datasets/5h526jk8j9/1 |
| cargo_units | unit_id, order_id, owner, consignee, mass_kg, dims_m, securing_profile, current_holder_id, pose | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.24352/UB.OVGU-2021-023 |
| equipment | tractor_id, trailer_id, coupling_state, vehicle_type, empty_mass, geometry, axle_limits, costs | https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ |
| driver_duty | driver_id, tractor_id, driving_clock, duty_clock, last_rest, remaining_legal_time, ack_version | https://www.telematique.eu/research/downloads/ ; EU 법규 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| graph/events | edge_id, directed successors, distance, position, position_time, travel_time, legal_class, closure, next_safe_node | https://sumo.dlr.de/docs/TraCI/Change_Vehicle_State.html ; https://sumo.dlr.de/docs/Simulation/VehiclePermissions.html |
| plans and decisions | route_version, immutable_prefix, committed_next_stop, proposed_suffix, legal_decision_node, proposal_time, ack_time, reject_reason | https://sztaki-hu.github.io/dvrpsim/src/introduction/basics.html ; https://doi.org/10.1016/j.trb.2015.03.003 |
| stop trace | arrival, dock_queue_start, service_begin, pickup/delivery action order, load_before/after, feasibility_result, usable_time, departure | https://sztaki-hu.github.io/dvrpsim/src/case_studies/dpdp/1_prob.html ; https://doi.org/10.1016/j.ejor.2022.08.031 |

모든 외부 인스턴스에 이 필드들이 들어 있다고 주장하지 않는다. 존재하지 않는 것은 missing/unknown 또는 명시적 synthetic으로 표시한다. 소유권·화물 배치·운전자 ACK·제조 결품 정보가 부족한 자료는 해당 검사에서 N/A로 분류하고, 합성값을 넣은 확장판만 새 실험에 사용한다.

### 8.2 단위 변환과 정보 시점

원본 시각 초 단위 t_s를 사용하면 보수적인 발행/서비스/납기 변환을 다음과 같이 정의할 수 있다.

$$
a_{\rm tick}=\lceil a_s/30\rceil,\qquad
s_{\rm tick}=\lceil s_s/30\rceil,\qquad
b_{\rm tick}=\lfloor b_s/30\rfloor .
$$

a_s: 공개·가능 시작 시각, s_s: 비음수 소요 시간, b_s: hard window 종료시각, 모두 초. 변환 후 창이 사라지면 원래 문제가 불가능하다고 하지 않고 이산화로 생긴 불가능으로 따로 기록한다. 원본 점수 재현은 원본 시간 단위를 유지한 실행을 우선한다. 발행시각보다 먼저 정책에 신규 주문을 전달하지 않는다. 각 팔의 가용 정보 집합은 같은 외생 관측을 받지만 정책의 내부 상태는 독립적으로 진화한다.

공개 자료와 시뮬레이터가 제공하는 시간 단위의 근거: van Lon 논문 https://doi.org/10.1007/978-3-319-25524-8_16 ; Goel https://www.telematique.eu/research/downloads/ ; 프로젝트 30초 틱 내부 자료(공개 URL not found).

## 9. 공개 자산을 사용한 잔여경로 삽입 및 전환 정답 생성

### 9.1 비교 가능한 후보 집합

현재 결정 시각 t에서 완료 접두부는 변경하지 않고, 모든 이전 확약 중 변경 불가인 접두부를 P, 변경 가능한 잔여 순서를 R이라고 한다. 실제 다음 합법적 적용 지점 z는 현재 방향 링크에서 도달 가능한 지점이어야 한다. 링크 내 이동거리, 위치 관측시각, ACK 버전을 스냅숏으로 보존한다.

신규 미수거 주문 r의 수거 p_r와 배송 d_r를 남은 n개 정류장 사이에 삽입한다. 기존 순서를 그대로 두고 삽입 위치 i,j를 선택할 때, 같은 간격에서 수거 후 배송하는 것을 포함하면 후보 수 상한은

$$
N_{\mathrm{insert}}=\frac{(n+1)(n+2)}{2}.
$$

여기서 n은 잔여 정류장 수, i,j는 순서 인덱스이며 시간창·적재·도크·법규 검사 전의 조합 수이다. 복수 주문 동시 삽입, 동일 시설 병합, 기존 방문 재순서화는 이 숫자에 포함되지 않는다. 이미 적재 중인 주문은 수거 삽입을 반복하지 않고 배송 위치만 변경 가능한 범위에서 고려한다(최대 n+1개 간격). 이 계산은 조합론에서 직접 도출한 것이며 실제 솔버 탐색 복잡도를 보장하지 않는다. 알고리즘 출처 구조: van Lon–Holvoet (2015) 삽입 의사코드 https://doi.org/10.1007/978-3-319-25524-8_16 ; dvrpsim 방문·수거/배송 구조 https://sztaki-hu.github.io/dvrpsim/src/introduction/basics.html .

### 9.2 동적 가능성 재검증

정류장 j에서 시간 a_j(도착), e_j(서비스 가능 시작), w_j(도크 등 대기), s_j(서비스 소요), b_j(실제 서비스 시작), c_j(완료), t_j^{usable}(생산에 쓸 수 있게 된 시각)를 구분한다.

$$
a_{j+1}=c_j+\tau_{j,j+1}(c_j)+r_{j,j+1},
\qquad b_j=\max(a_j,e_j)+w_j,\qquad c_j=b_j+s_j .
$$

모든 시각/시간 단위는 틱. τ는 시각 의존 주행시간, r은 구간 중 필요한 휴식 등 별도 소요시간이며 중복 계상하지 않는다. w_j는 max 항에서 이미 반영한 시간창 대기를 제외한 추가 대기. 하역·검수 후 실제 사용 가능 시각 t_j^{usable} ≥ c_j를 기록한다(내부 공급 가능 시점 정의에 맞춘다).

$$
Q_{j,k}^{\mathrm{after}}=Q_{j,k}^{\mathrm{before}}+
\sum_{r\in P_j}q_{r,k}-\sum_{r\in D_j}q_{r,k},
\qquad 0\le Q_{j,k}\le K_k.
$$

k는 질량/부피/적재 슬롯 등 서로 다른 용량 성분, q와 K는 각 성분과 동일 단위. 실제 처리 순서마다 다시 검사하며 정류장 최종 합계만 통과하면 충분하다고 보지 않는다. 이미 수거한 화물은 해당 운반 장비의 현재 화물 집합에 있고, 원래 수하인에게 하역하기 전까지 위치와 수량을 보존한다. 변경 불가한 확약을 건너뛰지 않으며 합법적 운전시간을 다음 안전 휴식 지점까지 확인한다. 도크는 다른 차량과 공유하는 자원이다. 출처(구조의 근거): https://sztaki-hu.github.io/dvrpsim/src/case_studies/dpdp/1_prob.html ; https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://www.telematique.eu/research/downloads/ ; https://sumo.dlr.de/docs/TraCI/Change_Vehicle_State.html .

독립 검사기는 다음 항목 각각의 true/false/unknown 및 증거 ID를 남긴다: 위치와 합법 분기, 기존 확약, 화물 권리·현재 보관자, 용량, 접근/고정, 각 차축, 도크, 시간창, 법적 근무시간, ACK 버전. 기본 팔은 필수 검사 unknown을 통과로 간주하지 않는다.

### 9.3 비용·히스테리시스와 정답

원래 정책에서 같은 결정 지점의 무전환 잔여 순회 A와 후보 정책 x를 같은 평가 범위·외생 사건으로 비교한다. 신규 긴급 주문은 A에서도 사라지지 않으며 이후 배차에서 서비스 가능하다. 현재 배차 전체를 고정하는 별도 기준을 둔다.

$$
G_U=\sum_{p\in U}(C^{A}_{stop,p}-C^{x}_{stop,p}),
\qquad
L_{\bar U}=\sum_{p\notin U}(C^x_{stop,p}-C^A_{stop,p}),
$$
$$
G_{\rm net}=G_U-L_{\bar U}-
(C^x_{\rm late}-C^A_{\rm late})-
(C^x_{\rm other}-C^A_{\rm other}).
$$

U: 동일 관측으로 정의한 긴급 공장 집합; C_stop: 기존 정지비; C_late: 기존 완료 시 청구 지각비; C_other: 원 장부의 나머지 비용; 전부 CU(게임 비용 단위). 절감의 부호를 양으로 정의한다. L_{\bar U}는 다른 공장 손실이며 음수일 수도 있다. 단순 거리 절감이나 근접성으로 G_U를 대체하지 않는다. 다른 부품 부족으로 해당 공장의 생산이 시작되지 못한다면 빠른 공급만으로 정지 절감이 생긴다고 가정하지 않는다. 원래 장부 근거: 첨부 00-PROJECT-BRIEF.md 11–25행(공개 URL not found). 외부 제약별 비용 비교 근거: https://doi.org/10.1007/s12293-025-00462-6 ; https://doi.org/10.1016/j.trb.2015.03.003 .

정책의 점수(장부 밖 제어 변수):

$$
G_{\rm policy}=G_{\rm net}-\lambda_1 N_{\rm changes}
-\lambda_2\sum_{j\in P_{\rm soft}}|\mathrm{ETA}_j^x-\mathrm{ETA}_j^A| .
$$

N_changes: 이번 후보의 새 전환 지시 건수, P_soft: 시간 변동이 허용된 기존 확약 정류장, λ_1 CU/건, λ_2 CU/(정류장·틱). 정책 비용을 실제 지급된 임금·재취급비로 간주해 중복해서 원 장부에 더하지 않는다. 실제 발생한 비용만 기존 장부 항목으로 계상한다. 히스테리시스 θ_on 및 θ_reverse(CU, 후자가 작지 않게 설정), 쿨다운 k_c(틱)을 학습 시드에서 선택해 고정한다. 신규 승인에는 G_policy > θ_on, 되돌림에는 G_policy > θ_reverse 및 쿨다운 충족을 요구한다. 최적 임계값과 현장 운전자 부담의 교정값은 not found. 이것은 제안이지 Ferrucci–Bock의 실제 계수라고 주장하지 않는다.

모든 물리·시간·법규·확약 검사 및 ACK를 통과하지 못하거나 계산 시한을 넘으면 기존 안전한 잔여 경로를 유지한다. 기존 경로 자체가 도로 폐쇄 등으로 불가능하면 전 팔 공통 안전 복구 로직으로 처리하고 우회 정책 성공으로 집계하지 않는다.

## 10. 재현 시험 계획 및 반증 조건

### 10.1 검증 자산별 게이트

아래는 앞 절의 자료를 서로 대체하지 않고 사용하는 추가 실험 계획이다. 일반 보고서 F01–F20을 되풀이하지 않고 외부 자산에 대응하는 테스트를 붙인다.

| 게이트 | 입력/정답 근거 | 기대 산출 및 반증 |
|---|---|---|
| D01 | Çalık 예제 NII-P7C3M https://data.mendeley.com/datasets/4zhjc3sj8d/1 | import 총 질량 10,300kg, 총 면적 7.20m²; 원본 ID와 고객 수 일치. 값 불일치면 중단. 독립 배치/차량 제원 없는 경우 적재 가능 정답 미부여. |
| D02 | Krebs–Ehmke 원본 축하중 https://doi.org/10.24352/UB.OVGU-2021-023 | 모든 정류장 작업 전후 하중 검사. 원 Gendreau 자료는 축하중 데이터 누락을 unknown으로 처리하고 통과 처리하지 않는다. |
| D03 | SBVRP 공식 인스턴스/결과 https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ | 트럭·트레일러·스왑바디 별 장비 사용비와 화물 위치 일치. 원 검증기와 새 검사기 불일치 원인 확인. |
| D04 | van Lon–Holvoet 27개 범주 https://doi.org/10.5281/zenodo.27364 | 원본 시나리오 수/단위/발행시각/주문·차량 수를 검산; 가용성/라이선스 확인 실패 시 Jeong–Chae로 제한된 검증을 하되 동일 벤치마크로 표시하지 않는다. |
| D05 | Jeong–Chae https://data.mendeley.com/datasets/5h526jk8j9/1 | currOrder 순서 고정, 다른 정책의 vehicleLocation/vehicleScheduleList 주입 금지. 미래 주문 누수 테스트. |
| D06 | dvrpsim과 Huawei 원본 https://sztaki-hu.github.io/dvrpsim/src/case_studies/dpdp/1_prob.html ; https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition | 적재·도크·서비스 trace 비교. 도크 원래 값 고정. 2025년 보고된 7/8 실행 실패 및 수정 여부 별도 기록. |
| D07 | SUMO 도로 접근 및 경로 변경 https://sumo.dlr.de/docs/TraCI/Change_Vehicle_State.html | 금지 링크·교차로 적용·이미 지나간 위치 등 거절. 이동 상태를 리셋하여 생긴 가짜 거리 이득은 실패. |
| D08 | Goel 운전자 시간 https://www.telematique.eu/research/downloads/ | 운전 한도 임박과 서비스 대기·휴식 인정 구분. 현재 법적 프로필을 별도 보존. |
| D09 | DT-CARGO https://doi.org/10.1016/j.dib.2023.109246 | 거리·주행시간·정차시간 분포의 외부 검산. 미관측 화물/ACK 정보는 unknown. |
| D10 | 고정 horizon의 TAKT 내부 합성 및 재생 | BOM·기존 정지/지각 비용·원래 수요를 유지하여 전환 A/B/C 비교. 외부 정적 데이터가 제공하지 않는 공장 경제성은 이 게이트에서 처음 검증한다. 내부 공개 URL not found. |

### 10.2 실험 팔·변경 범위

| 팔 | 허용 범위 | 같은 조건 |
|---|---|---|
| A 무전환 | 현 순회 종료까지 새로운 긴급 주문 때문에 기존 차량의 잔여 경로를 변경하지 않음. 새 주문은 대기하거나 기존 규칙으로 가용 차량에 배정. | 기존 차량·화물·도로·도크·법규·외생 수요·원장 |
| B 자유 전환 | 합법 결정점, 화물·물리·확약·운전시간 등의 필수 제약을 만족하는 모든 삽입 후보 허용. 변경비·추가 히스테리시스는 0. 기존 전체 장부를 기준으로 후보 선택. | A와 같음 |
| C 페널티 전환 | B와 같은 후보 집합, 변경 페널티 및 히스테리시스·쿨다운만 추가. | A/B와 같음 |
| D 선택적 명시 대안 | 도크 무제한, 계약 승인된 환적, 수하인 변경, 종료 정산 변경 등 하나의 다른 문제 | 기본 결과와 별도; 원 정책 채택 근거로 혼합 금지 |

각 팔에서 차량 부류를 적재/공차로만 단순 구분하지 않고 결합된 실제 trailer 상태를 확인한다. 새 주문을 처리하는 차량의 상태가 이전에 적재 중인지, 미수거 주문만 재배정하는지, 공차 repositioning인지, 실제 적재 배송 순서를 바꾸는지를 이벤트로 분리한다. 장비 분리·환적·수하인 변경은 기본 팔에는 추가하지 않는다. 근거(검증 대상 차이): https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://doi.org/10.1016/j.trb.2015.03.003 ; https://doi.org/10.1007/s12293-025-00462-6 .

### 10.3 성적표: 분모가 정책마다 달라지지 않게

| 지표 | 수식/정의 및 단위 | 데이터 근거 |
|---|---|---|
| 전환 실행률 | 승인되어 실제 경로 변경을 적용한 건수 / 발송 전환 제안 수, %, 분모 0 N/A | 정책 이벤트·ACK 기록 제안, https://doi.org/10.1016/j.trb.2015.03.003 |
| 적재 전환율 | 실제 적재 전환 건수 / 적재 상태의 전환 판단 기회 수, %, 공차는 독립 분모 | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ |
| 운전자 변경 부담 proxy | 실제 수락 변경 건수 / 실제 운전시간(h), 건/h; 교대당 변경 건수 및 재변경 건수 별도 | https://doi.org/10.1016/j.trb.2015.03.003 ; 실제 피로 측정 원자료 not found |
| 공차·적재·bobtail 거리 | 각 차량의 실제 km를 배타적 주행 상태별 합산, km/판; 합계는 총 트랙터 km | https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://doi.org/10.1016/j.dib.2023.109246 |
| 이전 확약 위반율 | 위반한 공통 초기 확약 서비스 수 / 공통 초기 확약 전체 수, %; 각 팔 실행 중 새로 약속한 건은 별도 코호트 | https://data.mendeley.com/datasets/5h526jk8j9/1 |
| 미서비스/미완료 | 고정 외생 요청 코호트 중 미완료 수 / 해당 코호트 전체, % | https://sztaki-hu.github.io/dvrpsim/src/introduction/basics.html |
| 정류장별 물리 위반 | 정답이 있는 처리 이벤트에서 실패한 수, 건/판·유형별; 검사기의 FAR/FRR은 3.3절 | https://doi.org/10.1016/j.ejor.2022.08.031 |
| 정지비·지각비·총원장 | 기존 수식·정산 시점 그대로, CU/판 | 내부 00-PROJECT-BRIEF.md, 공개 URL not found |
| OTIF | 실행 내 납기 작지 중 납기 내 종료한 수 / 실행 내 납기 작지 전체 수, % | 내부 자료, 공개 URL not found |
| 새 막힘 | 후보 팔에서 막힌 고유 작지 ID 집합에서 A의 집합을 뺀 건수, 건/판 | 내부 판정 계약, 공개 URL not found |

기존 종료 장부가 미완료 지각비를 청구하지 않는 경우의 착시를 원 장부 변경 없이 진단한다.

$$
E_{\mathrm{open}}(T)=\sum_{i:C_i\text{ 없음},\,d_i<T}q_i r_i(T-d_i).
$$

T: 종료 틱, d_i: 작지 납기 틱, C_i: 완료시각, q_i: 수량, r_i: CU/(수량·틱). 단위 CU. 기존 비용에 더하지 않고 미완료 노출 감사로 따로 보고한다. 내·외부 벤치마크의 종료조건을 섞지 않는다. 원형 ICAPS의 모든 주문 완료 종료와 현재 제조의 고정 T 비교는 별도이다. 출처: 내부 자료 및 https://doi.org/10.1007/s12293-025-00462-6 .

### 10.4 짝 비교 및 반증

동일 외생 이벤트 파일과 시드 s를 A,B,C에서 사용한다. 같은 시드만 주고 정책이 다른 개수의 난수를 소비하여 미래 수요를 바꾸는 오류를 막기 위해 주문 발생·고장·도로 사건 등은 가능하면 사건 ID별 재현 가능한 스트림으로 분리한다(제안). 생산 진행과 차량 상태는 정책의 결과이므로 고정하지 않는다.

$$
D_s(x)=100(C_{x,s}-C_{A,s})/C_{A,s},\qquad
\bar D(x)=\frac{1}{n}\sum_{s=1}^n D_s(x).
$$

C: 전체 기존 장부 CU, n: 사전 지정한 평가 시드 짝 수, D: %. C_A=0인 경우 상대율 N/A 및 절대 차이를 별도 보고. OTIF 차이는 pp. 짝 단위 재표본화로 불확실성을 계산할 수 있다. 표본 크기, 현행 판정 계약의 정확한 비용·거리·약속 허용폭은 not found. 임의 허용폭 채택 없이 내부 계약을 확인한다.

반증 조건(제안): 법규·물리·화물 권리·변경 불가 확약 위반 0을 요구하고, A에 없던 새 막힘의 발생은 기존 계약을 따른다. 이전 약속·정시율·총 비용·거리 한계가 위반되거나 긴급 공장의 절감이 다른 공장 정지·지각·실제 운영비 증가를 상쇄하지 못하면 전환 채택 가설을 기각한다. 전환 부담 proxy가 감소했다고 해서 실제 안전/피로가 개선됐다고 선언하지 않는다. 2025 ICAPS 도크 완화 검증이 보여준 제약 고정의 필요성: https://doi.org/10.1007/s12293-025-00462-6 . 실제 X017 실험 결과: not found.

## 11. 재사용 도입 및 라이선스 판정

제안하는 도입 절차는 원본 획득 → 해시 고정 → 라이선스 확인 → 원본 평가 재현 → 독립 검사 → 명시적인 확장 입력 생성 → 동일 엔진에서 고정 A/B/C 시험 순이다. 여기서 저장소가 공개라는 사실만으로 재배포·제품 내장 권리가 발생한다고 가정하지 않는다.

| 상태 | 자료 및 활용 권고 |
|---|---|
| 명시된 허용적 조건 | dvrpsim 코드 MIT https://github.com/sztaki-hu/dvrpsim ; Jeong–Chae, Kilby V5, Çalık 및 Krebs 2021 데이터 CC BY 4.0 https://data.mendeley.com/datasets/5h526jk8j9/1 ; https://data.mendeley.com/datasets/3fwc3twwn6/5 ; https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full . 출처·변경 사항·고지 의무 준수. |
| 조건부 | Krebs 2020 CC BY-SA 4.0 https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full ; SUMO 기본 EPL-2.0 https://sumo.dlr.de/docs/Libraries_Licenses.html . 원본과 파생물·코드/데이터를 구분하고 각각의 의무 검토. |
| 비상업 제한 | BonnTour CC BY-NC 4.0 https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/ . 상업적 게임 직접 배포 또는 그 목적의 이용은 권리 확인 전 보류. |
| 라이선스 추가 확인 | van Lon 재현 아카이브, Goel ZIP, SBVRP, DT-CARGO 데이터/코드, 대회 제출물, 시드 3편의 재현 패키지: 해당 개별 라이선스 not found. 확인 전 파일을 제품이나 공개 저장소로 복제하지 않고 출처/메타데이터 중심 조사에 한정. |

법률적 최종 권리 검토를 대신하는 표가 아니다. 원본 다운로드에 성공하지 못했거나 라이선스를 확인하지 못한 자료는 ‘재현 완료’가 아닌 후보 목록에 둔다.

## 12. 미확인 사항 및 조사 한계

| 질문 | 결과 |
|---|---|
| 실도로의 적재 차량 신규 긴급 공장 전환 A/B/C 비교 원시 로그(동일 외생 수요 및 트럭 수) | not found |
| 전환 전후 트랙터·트레일러·화물·운전자 ACK·실제 제조 정지비의 완전한 공개 결합 데이터 | not found |
| 실차에서 하역 순서 변경 후 실제 축하중·화물 고정력을 반복 측정한 공개 동적 전환 데이터 | not found |
| 적재 차량과 공차의 전환별 운전자 피로/서비스 실패 교차표, 공장용 보정 계수 | not found |
| 시드 Sze/Ferrucci/Respen 원 실행 패키지 및 전체 수치표 | not found |
| van Lon 재현 아카이브의 실제 다운로드·라이선스 원문·해시, DT-CARGO 버전 간 차이, SBVRP 검증기 라이선스 | not found |
| 원본 대회 모든 인스턴스와 dvrpsim의 정류장 trace 일치 여부 | not found |
| 실제 도로 분기·차량 제한, 제조 계약, 통신 실패 분포, 현재 판의 정확한 판정 계약 | not found |
| 새 전환 정책의 최적 페널티, 쿨다운, 이득률과 실험 결과 | not found |

자료별 크기·수치·라이선스는 열람한 공개 메타데이터에 근거했다. 원본 ZIP 실행·검증, 라이선스 원문 전수 확인, 데이터의 실제 무결성 및 독립 엔진 대조는 수행하지 않았다. 따라서 ‘확립’은 해당 출처의 정의와 연구 결과 범위에서 사용한다. 현장 적용 성공은 별도의 내부 짝 실험이 필요하다.

## 13. 최종 대응표 — 이 관점이 우리 사례를 어떻게 바꾸는가

| 우리 사례에서 바꿀 점(제안) | 근거 URL |
|---|---|
| 단순 총량이 아니라 하역할 때마다 화물 접근·고정·축하중을 검증 | https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejor.2022.08.031 |
| 트랙터, 트레일러, 운반 장비, 화물 위치·비용을 분리한 정답 시험 | https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://benchmark.gent.cs.kuleuven.be/sbvrp/media/input_output.pdf |
| 동일 동적 주문 발생·긴급도·규모로 여러 정책 비교, 스냅숏 누수 금지 | https://doi.org/10.1007/978-3-319-25524-8_16 ; https://doi.org/10.5281/zenodo.27364 ; https://data.mendeley.com/datasets/5h526jk8j9/1 |
| 동적 VRP 원형 재현 시 cut-off·시간 단위와 공개 입력을 고정 | https://data.mendeley.com/datasets/3fwc3twwn6/5 |
| 원 공장 도크를 유지한 이중 시뮬레이션 검증, 실패 인스턴스·수정 공개 | https://sztaki-hu.github.io/dvrpsim/src/case_studies/dpdp/1_prob.html ; https://doi.org/10.1007/s12293-025-00462-6 |
| 현재 링크·실제 이동·합법적 접근 제약을 보존, 위치 조작으로 전환 구현 금지 | https://sumo.dlr.de/docs/TraCI/Change_Vehicle_State.html ; https://sumo.dlr.de/docs/Simulation/VehiclePermissions.html |
| ETA 시각 의존 모델과 운전자 시간 검증을 독립적으로 수행 | https://doi.org/10.60507/FK2/X22BKR ; https://www.telematique.eu/research/downloads/ ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 실제 트럭 운행·정차 분포를 보정하되 익명화 자료에서 실제 경로·화물·ACK 추정 금지 | https://doi.org/10.1016/j.dib.2023.109246 ; https://zenodo.org/records/7599687 |
| 원 장부 고정 A/B/C, 기존 확약·새 막힘·운전자 변경 부담·총거리의 반증 조건 분리 | https://doi.org/10.1016/j.trb.2015.03.003 ; https://doi.org/10.1007/s12293-025-00462-6 ; https://data.mendeley.com/datasets/5h526jk8j9/1 ; 내부 00-PROJECT-BRIEF.md(공개 URL not found) |
