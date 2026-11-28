---
id: L104-webgpt-critic
question_id: L104
domain: dispatch-loading
source: webgpt-critic
title: 드롭 트레일러 교환에서 견인차와 트레일러 수의 균형
origin: platform_all/factory_automation_mvp_web/claude/research-remaining-optimizations-20261109.md — 교환 거점·미리 적재 조건이 실제판에 없음
---
# L104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 트레일러 풀 독립 산정의 반증: 무엇이 실패하고, 언제 트랙터와 묶어 운영하는 편이 나은가

조사일: 2026-11-29. 대상: 지역 제조 물류 시뮬레이터 TAKT, L104. 이 문서는 찬성 근거의 반복이 아니라 실패 가능성, 관측 편향, 숨은 가정과 반증 계약을 기록한다.

## 0. 결론과 조사 경계

**자산을 분리해서 기록해야 한다는 주장과, 트레일러를 더 많이 구매하거나 분리 운영해야 한다는 주장은 다른 명제다.** 전자는 실제 탈착, 재고, 하역 및 제약을 추적하는 상태 표현의 문제다. 후자는 비용·서비스를 함께 고려하는 실험으로 판정해야 한다. 별도 상태 표현을 채택하더라도 최적 수량은 1:1일 수 있다. 반대로 전역 트레일러 수가 충분해도 해당 시간·장소·규격에 적합한 트레일러가 없으면 출발할 수 없다. 이 구별은 본 보고서의 논리적 결론이며 업계의 보편 효과 크기에 관한 실증 주장이 아니다.

가장 유의미한 신규 반대 증거는 다음과 같다.

- 실제 섀시 풀도 공급·수요 불균형과 장기 점유 때문에 부족해질 수 있었다. 미국 GAO는 공유·비공유 모두에서 부족을 피한 사례가 있다고 보고했으며, 항만별 모델의 우열을 일반화할 수 없다고 명시했다. 미국 DOT는 2021년 LA/LB에서 약 2,500개 섀시의 체류가 30일을 넘은 사례를 기록했다. 항만 섀시는 자동차 부품용 세미트레일러와 다른 자산이므로 이는 메커니즘의 유사 사례이지 자동차 공장 수량의 직접 증거가 아니다. 출처: https://www.gao.gov/assets/gao-21-315r.pdf ; https://www.transportation.gov/sites/dot.gov/files/2022-03/EO%2014017%20-%20DOT%20Sectoral%20Supply%20Chain%20Assessment%20-%20Freight%20and%20Logistics_FINAL_508.pdf?_sp=5726264b-ded8-411d-92f8-ef68900773df
- 정상 하역 시간, 차량 대기, 트레일러 점유는 서로 다르다. DOT OIG의 2018년 감사는 전자 기록만으로 정상 작업과 초과 대기를 잘 분리할 수 없다고 판단했다. 30분 미만 정차를 버린 연구 설계는 매우 짧은 교환을 제거할 위험도 있다. 출처: https://www1.oig.dot.gov/library-item/36237 ; https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf
- 별도 트레일러 관리의 실제 기업 기반 모델에도 검증 실패 위험이 있다. Rijnen(2017)의 네트워크는 평균적으로 균형을 맞춘 전이확률만으로는 안정적이지 않았고, 임의의 재배치 규칙을 추가했다. 다수 결과변수의 실측값이 없었다. 출처: https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf
- 모든 정차에서 중량·부피만 검사하는 방식은 충분하지 않다. Krebs와 Ehmke(2021)는 하차 후에도 축하중 초과가 발생할 수 있음을 보였다. 출처: https://doi.org/10.1016/j.ejtl.2021.100043

기존 총론을 GitHub master에서 읽었다. 기존 보고서에는 FHWA 정의, Little의 법칙, 중국 drop-and-pull 사례, TTRP 벤치마크, 영국 LST 추적자료의 비공개성 등이 포함되어 있다. 본 보고서는 그것들을 재설명하는 대신 오류 조건을 확장한다. 기존 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L104/webgpt.md (읽은 blob SHA 7658a5d4ecd43730e8ef7a20c1e658e6209381fe).

내부 전제: 프로젝트 브리프 00-PROJECT-BRIEF.md(2026-11-28, 잠정 내부 계측)에 따르면 EU-LEIPZIG의 한 실행은 24,780틱이고 1틱은 30초이며 같은 시드의 짝 비교를 사용한다. 내부 자료는 공개 실증 문헌이 아니다. 외부 URL: not found. 내부 소스의 실제 엔진 구현을 조사하거나 수정하지 않았다. 본문에 등장하는 새 상태명, 실험군, 비용식, 합성 입력은 제안이다.

증거 표기: **[확립]** 수학적 항등식·물리 제약·자료에서 직접 확인된 사실; **[관행/조건부]** 조사·사례·모델 내부에서만 성립하는 결과; **[미확립/논쟁]** 인과효과나 전이 가능성이 입증되지 않은 주장; **[제안/합성]** TAKT용 반증 설계. 'not found'는 이번 조사에서 발견·확인하지 못했다는 뜻이지 부재 증명이 아니다. 일반 웹 검색과 공개 원문/발행기관 메타데이터를 이용했으며 Deep Research는 사용하지 않았다. 일부 원문 페이지 접근 오류 및 PDF 화면 캡처 cache miss가 있어 PDF는 반환된 텍스트를 근거로 읽었고, 접근 불가 논문의 세부 수치나 표는 추정하지 않았다.

## 1. 무엇을 별도로 산정하는가: 추정 대상의 분리부터 반증한다

### 1.1 세 가설은 별개다

| 가설 | 검증 질문 | 반증 또는 채택 보류 조건 |
|---|---|---|
| H1 상태 표현 | 트랙터·트레일러·화물의 상태를 독립적으로 기록해야 실제 경로를 재현할 수 있는가? | 모든 연결이 고정되고 탈착과 독립 점유가 없는 대상 범위에서는 묶음 표현과 동등한 출력을 보일 수 있다. |
| H2 운영 정책 | 같은 자원·수요로 교환 허용이 live-load보다 낫나? | 교환·야드·재배치 비용이 절약된 대기를 상쇄하거나, 생산 서비스가 악화된다. |
| H3 용량 산정 | 서로 독립적인 수량 탐색으로 얻은 풀 구성이 기존 공동 산정보다 나은가? | 동일 계약의 미사용 판에서 저비용·동등 서비스의 해를 찾지 못하거나 부족 위험을 과소평가한다. |

[제안] H1은 H2/H3의 증명이 아니다. H1의 정답은 보통 자산 식별자·보존 제약이고, H3의 정답은 정책과 함께 산정되는 정수 쌍이다. 공유 자산에서 정비 통제와 가용성이 서로 충돌할 수 있다는 사례 근거: GAO(2021), https://www.gao.gov/products/gao-21-315r.

결정변수는 $K$ (운용 트랙터 대수), $R_g$ (규격·소유권·시설 적합성 유형 $g$의 트레일러 대수), $R=\sum_g R_g$, $\pi$ (디스패치·교환·프리로딩·재배치 정책)으로 정의한다. 보유/임차/외부 풀은 소유권과 사용 가능 시간을 따로 기록한다. 예를 들어 실제 유효 풀은 다음처럼 표현한다.

$$
R^{eff}_{n,g}(t)=\sum_{r\in g}\mathbf1[\ell_r(t)=n,\ ready_r(t),\ permitted_r(t),\ fit_r(t),\ notReserved_r(t)] .
$$

$n$은 위치, $\ell_r$은 트레일러 위치, ready는 하역·적재·점검 완료 여부, permitted는 해당 트랙터/운송권한과 시설 조건, fit은 현재 화물·경로에 맞는 장비 여부, notReserved는 다른 운송 예약이 없음을 의미한다. 단위는 대. 이는 [제안] 유효재고의 정의다. 모든 자산이 상호교환 가능하지 않다는 경험적 근거는 GAO의 섀시 공급 방식과 호환 제한 사례: https://www.gao.gov/assets/gao-21-315r.pdf.

### 1.2 관측 단위와 정보 시점

[제안] 관측 단위는 (자산 ID, 상태구간)과 (교환·적재·도착 사건)이며, 집계 단위는 판×시드×정책이다. 필요한 최소 필드는 아래와 같다.

| 레코드 | 필드 | 관측 편향 방지 |
|---|---|---|
| tractor event | tractor_id, driver_id(익명), event_time, received_time, location, duty, assignment_id | 트랙터 정차를 트레일러 체류로 오해하지 않음 |
| trailer event | trailer_id, type, owner, location, coupled_tractor_id 또는 null, condition, ready, reserved_by, event_time, received_time | 재고·예약·정비·가용을 분리 |
| freight event | freight_id/handling_unit_id, quantity, mass_kg, dimensions_m, position_m, origin, destination, due_time, trailer_id 또는 보관 위치, event_time | 화물을 트레일러 ID와 혼동하지 않음 |
| stop/yard event | stop_id, gate_in/out, spot, dock_id, load/unload_start/end, release_time, coupling_start/end, event_time | 도크·야드·작업 시간과 교환 시간을 분리 |
| decision | decision_id, t, available_options, rejected_reason_bitset, selected_option, source_event_ids | 탈락 후보와 무행동까지 기록 |

운영 시점 정보집합은 $\mathcal F_t=\{e:e.received\_time\le t,\ e.event\_time\le t\}$ 및 그때 공개된 예약·예측값이다. 미래의 실제 ready 시점이나 실제 교통시간을 사후에 삽입해서 선택하지 않는다. 시뮬레이터 스케줄러가 미래 사건을 큐에 보관하는 것과 정책에 그 결과가 공개되는 것은 별개다. 원문에서 제시된 dynamic repositioning의 정보 제약 사례는 Noguchi(2026), *Future Transportation* 6(3), 125, https://doi.org/10.3390/futuretransp6030125 (검색된 원문 발행정보 및 모형 설명; 합성 실험이지 공장 실측이 아니다). 공개 자료의 실제 결합 가능한 범위는 5절을 참조한다.

## 2. 실제 실패 및 제한 사례: 별도 풀이 만능이 아닌 이유

### 2.1 항만 섀시의 부족: 풀링으로 장기점유를 제거할 수 없다

[관행/조건부·정부 감사] U.S. Government Accountability Office(2021), *Commercial Shipping: Information on How Intermodal Chassis Are Made Available and the Federal Government’s Oversight Role*, GAO-21-315R, 2021-03-08. 원문: https://www.gao.gov/assets/gao-21-315r.pdf ; 요약: https://www.gao.gov/products/gao-21-315r.

이 보고서는 단일 공급자, 운송사 통제, gray pool, pool-of-pools를 비교한다. 공유 방식은 상호운용성이 높을 수 있으나 정비 직접 통제권 약화와 비용 책임 배분 문제가 있고, 단일 공급자의 재배치도 비용이 든다. 이해관계자 면담에 따르면 풀링 여부와 무관하게 부족을 피한 항만이 있었으며 2020년 수요 급락 이후 보관에 들어간 섀시가 이후 반등한 수요에 충분히 대응하지 못한 경우가 있었다. 표본은 일반화할 수 있는 확률표본이 아니다. 따라서 '공유 풀이면 부족이 사라진다'는 결론은 성립하지 않는다. 이 문단은 GAO 면담 결과의 요약이며 보편적인 인과관계나 실패율을 뜻하지 않는다.

[관행/조건부·실제 장애] U.S. Department of Transportation(2022), *Supply Chain Assessment of the Transportation Industrial Base: Freight and Logistics*, §3.6, 인쇄 p.39. 원문: https://www.transportation.gov/sites/dot.gov/files/2022-03/EO%2014017%20-%20DOT%20Sectoral%20Supply%20Chain%20Assessment%20-%20Freight%20and%20Logistics_FINAL_508.pdf?_sp=5726264b-ded8-411d-92f8-ef68900773df.

2021년 여름 LA/LB에서 약 2,500개 섀시가 30일 초과 체류했다. 문서의 비교 기준은 원활한 공급망에서 바람직한 3~4일이다. 보고서는 공급 부족과 공간 불일치, 물리적 정비 상태 및 당시 가격 상승도 지적한다. 2,500은 장기 체류 대수이지 총 풀 대비 부족률이 아니며 분모인 전체 대상 섀시 수는 해당 진술에서 not found. 30일은 평균이 아니다. 자동차 공장의 프리로딩 시간으로 전용할 수 없다.

**TAKT 반증:** 풀의 증가보다 공장의 하역능력·회수정책이 병목이면, 추가 트레일러는 재고만 늘릴 수 있다. 공유 풀 허용 여부, 장기 점유, 정비·규격 불일치, 회수 트랙터의 비용을 각각 변화시키고 병목이 이동하는지 확인한다. 항만의 컨테이너와 공장의 부품 화물 차이를 유지한다.

### 2.2 기업 모델에서 실제로 관측된 문제: 평균 균형이 안정성을 보장하지 않았다

[조건부·학위논문] D.J.F. (Dylan) Rijnen(2017), *Simulation optimisation in trailer management*, Eindhoven University of Technology, 석사학위논문, §3.4.9~3.6. 원문: https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf.

벨기에 FMCG 기업의 세 거점에 대한 시뮬레이션은 측정된 전이확률을 조정해 장기 균형을 맞추었지만 샘플링 변동으로 불균형이 나타났으며 별도 제어 없이 안정적이지 않았다. 표준화된 현장 재배치 규칙이 없어 연구자는 8시간 교대의 최대 출하 건수의 75% 등을 기준으로 트레일러 재배치 임계값을 설정했다. 모델의 많은 출력에 실측값이 없어 이해관계자 검토에 의존했다. 이 연구의 시뮬레이션 최적값을 외부 공장 검증을 통과한 최적값으로 읽을 수 없다. 별도 실측 트랙터-트레일러 결합 로그의 공개 다운로드: not found.

동 논문 §3.4.10은 자체 보유 차량의 결함·정비 등으로 인한 비가용성을 5~10%로 추정하고 기존 한 달 조사값 6.98%를 인용한다. 고장 지속시간의 실측자료는 없어 모델에서 추정했다. 이 수치는 그 회사의 입력·관측에 한정되며 자동차 인바운드 트레일러의 표준 비가용률이 아니다. **실측이 없는 모형에서 모형의 결과로 다시 안전재고를 검증하는 순환검증을 피해야 한다.**

### 2.3 Driver detention 측정 자체의 실패: 수치의 분모와 잘린 분포

[확립·감사에서 확인된 자료 제약] US DOT Office of Inspector General(2018), *Estimates Show Commercial Driver Detention Increases Crash Risks and Costs, but Current Data Limit Further Analysis*, ST2018019, Exhibit B, pp.19–20. https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf ; https://www1.oig.dot.gov/library-item/36237.

2013년 상반기 상용 자료에는 정차 관측 2,984,340건, 운송사·운전자·동력차·정차 식별자 및 도착/출발 시각이 있었다. 분석은 30분~10시간 정차만 남겨 1,052,727건이 되었고, 원표본의 약 65%는 30분 미만이어서 빠졌다. 15분으로 하한을 낮추면 탈락률은 36%였다. 10시간 초과는 원표본의 0.76%였다. 표본 운송사는 28개였다. 전문가에게서 들은 15~20분 교환 가능 시간은 측정된 교환시간 분포가 아니다. 이 감사가 식별한 핵심 공백은 정상 작업과 진정한 대기의 구별이며, 독립 trailer_id 및 연결 이력에 해당하는 필드는 해당 분석 설명에서 not found.

[제안] TAKT가 30분 미만 이벤트를 제거하면 drop-and-hook의 짧은 작업이 과소표집되고, 10시간 초과를 제거하면 풀의 장기 체류 위험이 과소추정될 수 있다. 짧은 기록이 진짜 교환인지 계측 오류인지 사건 유형으로 판정하고, 장기 값은 결측·검열·실제 장기 체류로 구별한다. 제외 기준은 사전에 정하며 필터 전후 결과를 함께 저장한다.

[관행/조건부] FMCSA의 2014년 기술보고서 *Driver Detention Times in Commercial Motor Vehicle Operations*, FMCSA-RRR-13-060, https://doi.org/10.21949/1502646 ; 기관의 후속 연구 페이지 https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations 는 약 10번 중 한 번의 정차에서 기준 2시간을 넘는 평균 1.4시간의 초과 시간(해당 정차의 총 3.4시간)을 보고한다. 동시에 하역 정상시간과 지연시간을 구분하지 못했던 것을 후속 연구의 데이터 공백으로 지목한다. 이 값은 tractor stop 조건부 평균이며 전체 트레일러 체류 평균이 아니다. 조사별 계약 기준이 다르므로 2시간을 물리적인 하역시간으로 설정하지 않는다.

### 2.4 표준 분포를 사용하면 안 되는 실제 적합 실패와 비용지표의 함정

[조건부·음성 결과] Elisa Fankhauser, Ge Li(2019), *Decoupled Capacity with Powerloop*, MIT SCM capstone. 저장소: https://hdl.handle.net/1721.1/121314 ; 공개 요약 원문: https://ctl.mit.edu/sites/ctl.mit.edu/files/theses/43819732-Elisa_Fankhauser_and_Ge_Li%20Executive_Summary.pdf.

해당 연구는 live-live/drop-live/drop-drop의 정시와 detention fee를 DES로 비교했다. 대기 자료에 대한 여러 분포의 적합을 시도했지만 테스트한 80개 분포 및 흔히 사용되는 삼각·정규 분포가 카이제곱 적합성 검사를 통과하지 못했다고 보고한다. 15분 구간의 경험적 분포를 구성해 시나리오당 10,000 loads를 모의했다. 모의 결과는 약 2%의 정시 개선과 $11~16/load의 수수료 절감이었다(학위논문 초록). 이는 전체 시스템 비용이나 트레일러 풀 최소 개수의 직접 실측이 아니다. 통계 검정의 유의수준·전체 검정통계 및 독립 공장 재현 결과: 본 조사에서 not found.

더 중요한 것은 이 요약이 정시에 도착한 운송 건에서만 detention fee가 발생하는 계약 조건을 설명한다는 점이다. 창이 길어 정시율이 높아지는 경우 오히려 청구 대상이 늘 수 있다. 이 같은 비용지표는 더 많은 물리적 대기가 아니라 청구 적격 건수의 증가를 나타낼 수 있다. 반대로 지각으로 청구를 회피해도 실제 효율이 개선된 것은 아니다. TAKT의 미종결 작지 지각 장부 누락 가능성과 구조적으로 유사하지만 동일 현상이라고 단정하지 않는다.

위 OIG 자료에서는 절단 로그정규 분포가 비교적 잘 맞았고 Powerloop 자료에서는 시험한 분포들이 실패했다. 두 연구의 관측 대상과 필터가 다르므로 서로의 직접 재현 실패는 아니다. 오히려 하나의 dwell 분포를 모든 운영에 이식할 수 없음을 시사한다. 물리적 dwell, 청구액, 생산지연, 가용 트레일러 수를 다른 열로 저장하라.

### 2.5 상업 조사와 현장 선택 편향: 도입 성공 표본은 효과 검증이 아니다

[관행/조건부] Siqing Liu, Soon Kiat Ker(2022), *Assessment and Determination of Optimal Design Features for a Drop Trailer Service Offering and Network*, MIT Center for Transportation & Logistics, Uber Freight capstone. https://ctl.mit.edu/publications/uber-freight-assessment-and-determination-optimal-design-features-drop-trailer-service ; 저자 요약(2022-11-08): https://www.scmr.com/article/how_can_we_drop_the_trailer_without_dropping_the_ball/MIT_Center_for_Transportation_and_Logistics.

이 연구는 출발지 출하 건수, 시장가격, 거리, 도착지 운송사/출하 건수 비율이 도입 여건을 구분한다고 제안하고, 야드 면적과 부패성 상품의 제약을 언급한다. CART/K-means의 도입 분류는 정책을 무작위로 할당한 효과 검정이 아니다. 이미 운영이 쉬운 고밀도 노선에서 drop이 선택되었다면 live와 drop의 단순 평균 차이는 밀도 효과일 수 있다. 분류기에 나타난 임계값을 자동차 부품 밀크런에 이식할 독립 증거: not found.

[관행/조건부] FreightWaves Research(2022), *Fear and Loathing in Las Trailer Pools: FreightWaves Research into Drop Trailer Detention Rates*. 보고서: https://gosonar.com/wp-content/uploads/2023/08/Fear-and-Loathing-in-Las-Trailer-Pools_FW-Research-into-Drop-Trailer-Detention-Rates.pdf ; 공개 소개일 2022-06-13: https://gosonar.com/white-papers/fear-and-loathing-in-las-trailer-pools-freightwaves-research-into-drop-trailer-detention-rates.

응답 운송사의 85%가 dropped trailer에 대한 무료기간을 1~3일로 보고했다. 일별 청구액 평균 $61.70, 중앙값 $64, 최빈값 $50, 보고 범위 $0~100/trailer-day. 75%는 보유 트레일러 100대 이상이었다. 응답사 수·확률표집 근거·실제 부과/회수와 순비용의 개별 행 자료: not found. 계약상의 무료기간은 dwell 분포가 아니고 청구액은 사회적 비용이나 자본비와 동일하지 않다. 대형 운송사 위주 조사에서 작은 지역 공장 플릿으로 직접 전이하지 않는다.

### 2.6 원 총론의 모델링 선례에 대한 추가 반증

[조건부] 기존 총론의 2022년 중국 drop-and-pull 사례는 대수를 줄이는 결과를 제시하지만, 최적 트랙터 배차에서 빈 세미트레일러 회송과 교환시간을 생략하는 등 제약 범위가 좁다. 출처: https://doi.org/10.1155/2022/3017196. 이 최적화에서 불리한 비용을 되살렸을 때 절감이 유지되는지를 먼저 따져야 한다. 해당 사례의 동일 원자료로 독립적인 재현 결과 또는 실제 전후 트랙터·트레일러별 로그: not found.

[조건부·관련 선례] José Carbajal, Alan Erera, Martin Savelsbergh(2013), *Balancing fleet size and repositioning costs in LTL trucking*, Annals of Operations Research 203, 235–254, https://doi.org/10.1007/s10479-011-0924-1. 확인 가능한 초록: https://ideas.repec.org/a/spr/annopr/v203y2013i1p235-25410.1007-s10479-011-0924-1.html. 실제 LTL 운송사 자료를 사용한 모델에서 추가 트랙터 재배치와 보유비의 교환관계를 분석했다. 트랙터를 한 대 덜 보유하려고 재배치를 무조건 늘려도 이익이라는 결론은 아니다. 원문 세부 수치와 전수 로그를 확인하지 못했으므로 수량 절감률은 not found. 이 논문은 trailer pool 크기를 직접 검증한 자료가 아니라 비용 교환관계의 관련 선례다.

Dong-Ping Song, Christopher F. Earl(2008), *Optimal empty vehicle repositioning and fleet-sizing for two-depot service systems*, European Journal of Operational Research 185(2), 760–777, https://doi.org/10.1016/j.ejor.2006.12.034. 확인 가능한 초록: https://www.sciencedirect.com/science/article/abs/pii/S0377221707000628. 두 거점 확률 모델의 임계값 결과는 차량 회송시간에 대한 지수분포 가정을 기반으로 한다. 다른 분포에 대한 모의실험의 보고는 있으나 복잡한 자동차 네트워크에 동일 임계값이 최적임을 증명하지 않는다. 직접 실측 검증: not found.

## 3. 방법의 실패 조건을 식으로 표현

아래 식은 위 사례에서 확인한 실패 메커니즘을 TAKT에 적용하는 [제안/유도]이며 새 외부 추정치가 아니다.

### 3.1 Little의 법칙이 맞아도 수량은 틀릴 수 있다

평균 점유 $L=\lambda W$는 평균 흐름 관계이지 최악의 필요 재고량·확률제약·위치별 배치의 해가 아니다. J. D. C. Little(1961), *A Proof for the Queuing Formula: L = λW*, Operations Research 9(3), 383–387, https://doi.org/10.1287/opre.9.3.383 (원 총론에도 사용된 정리).

반례: 동일하게 하루 12건의 점유 개시와 각 2시간 점유가 있는 합성 사례에서 개시를 두 시간 간격으로 분산하면 동시 최대 점유는 1대다(끝남 우선 처리). 12건이 한꺼번에 개시하면 최대 점유는 12대다. 점유적분은 둘 다 24 trailer-hours이며 24시간 평균은 1대다. 따라서 평균에 일정 안전계수를 곱하는 것만으로 모든 수요 피크를 보장할 수 없다. 수치 모두 [합성 반례]로 문헌 인용값이 아니다. 동일 평균 균형에서도 모델이 불안정했던 Rijnen 사례와 관련된다: https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf.

유한 창의 정확한 점유식은 다음과 같다.

$$
\int_0^H L(t)\,dt
=\sum_i [\min(b_i,H)-\max(a_i,0)]_+ .
$$

$a_i,b_i$는 점유 구간 개시·종료 시각 [days], $H$는 관측 창 길이 [days], $L(t)$는 동시 점유 대수. $[x]_+=\max(x,0)$이다. 창 끝에서 미완료인 트레일러도 창 내부 점유시간은 실제로 발생했으므로 적분에서 제외하지 않는다. 반면 완전한 cycle time의 평균을 추정할 때는 우측 검열·좌측 절단을 표시해야 한다. 단순히 완료 구간만 평균하면 긴 구간의 누락 가능성이 있다. 이는 유한구간 합산의 항등식에서 유도한 측정 권고다.

### 3.2 공간과 호환성: 합계 가용성이 충분해도 매칭이 실패한다

시각 $t$에 출발 요구 $J_t$와 가용 후보 $R_t$로 이분 그래프를 만들고 다음과 같이 적합성 행렬을 정의한다.

$$
A_{jr}(t)=\mathbf1[\text{위치·규격·화물·소유권·정비·시간·경로 조건 모두 만족}] .
$$

$$
x_{jr}\in\{0,1\},\quad x_{jr}\le A_{jr},\quad
\sum_r x_{jr}\le1,\quad \sum_j x_{jr}\le1.
$$

$j$는 현재 출발 요구 ID, $r$은 트레일러 ID, $x$는 매칭 여부(무차원). 요구 세 개와 트레일러 세 개가 있어도 그 중 두 요구가 동일한 한 트레일러만 사용할 수 있으면 최대 동시 매칭은 두 건이다. 합성 예다. 실제 호환 제한 근거: https://www.gao.gov/assets/gao-21-315r.pdf.

거점별로 사용 가능한 **유형별** 트레일러에 대한 회송 보존은 다음 구조로 둔다.

$$
I_{ng,t+1}=I_{ng,t}+a_{ng,t}+m^{in}_{ng,t}-b_{ng,t}-m^{out}_{ng,t}-q_{ng,t}+u_{ng,t}.
$$

$I$는 가용 대수, $a$는 unload/preload 등 필요한 작업 후 ready로 돌아온 대수, $b$는 예약 또는 신규 작업으로 가용에서 벗어난 대수, $m$은 가용 재고 관점의 재배치 유출입, $q$와 $u$는 정비로 제외/복귀한 대수 [trailers/interval]. 한 사건을 여러 항에 중복 산입하지 않는다. 이동 중에는 출발·도착 사이 가용 재고에 포함하지 않는다. 동시 사건은 동일 틱 내 자원 해제→유효 재고 갱신→예약/결합→출발 순서를 고정하되, 실제 작업의 양의 시간은 건너뛰지 않는다. 전체 폐쇄 네트워크에서는 장소·이동 중·정비·예약 상태의 상호배타적 개수 합이 총수와 같아야 한다. 재배치 모델의 관련 근거: https://doi.org/10.1016/j.ejor.2006.12.034 ; https://doi.org/10.1007/s10479-011-0924-1.

### 3.3 프리로딩은 대기를 옮길 수는 있어도 공정시간을 없애지 못한다

트레일러 $r$에 대하여 $t^{ready}_r=t^{start}_r+d^{load}_r+d^{inspect}_r+d^{release}_r$로 놓는다. 단위는 시간(h), $d$는 순차 작업 소요시간. 병렬 작업이 있으면 단순 합 대신 precedence DAG의 최장 경로와 실제 자원 가용성을 적용한다. 도크 $n$의 평균 작업 개시율 $\lambda_n$ [jobs/hour], 평균 처리시간 $E[S_n]$ [hours/job], 병렬 독 수 $c_n$ [doors]라 하면 단순 균질 서비스 용량의 부하율은 $\rho_n=\lambda_nE[S_n]/c_n$이다. 장기간 유입 업무량이 처리 용량을 초과하는 일정 입력에서는 미처리 업무가 쌓인다. 이는 처리 용량의 산술적 결과이며 실측값이 아니다.

[제안] 도크 포화, 작업자 부족, QA hold, 공장 가동 중단, 야드 공간 부족을 그대로 두고 $R$만 올리는 팔을 만든다. 각각 별도 사건을 발생시킨다. 기다리던 트랙터가 떠나도 unload 미완료 트레일러, 그 안의 재고, 미도착 작업 지시가 늘면 비용의 이동이지 생산 서비스 개선이 아니다. 병목 사례 근거: https://www.gao.gov/assets/a315300.html ; https://www.gao.gov/assets/gao-21-315r.pdf.

### 3.4 경제적 역전 조건: 저장공간·회송·교환을 무료로 만들지 않는다

동일 기간과 서비스 수준에서 분리 정책 S와 기존 정책 B의 비용 차를 다음 장부로 정의한다.

$$
\Delta C=c_K\Delta K H+c_R\Delta R H+c_Y\Delta YH+
c_h\Delta W+c_x\Delta X+c_m\Delta D+
\Delta C_{\mathrm{handling}}+\Delta C_{\mathrm{maint}}+
\Delta C_{\mathrm{holding}}+\Delta C_{\mathrm{stop}}+
\Delta C_{\mathrm{late}}+\Delta C_{\mathrm{terminal}} .
$$

| 기호 | 단위와 의미 |
|---|---|
| $\Delta$ | S-B, 동일 관측 기간 |
| $H$ | days |
| $K,R,Y$ | 트랙터 대수, 트레일러 대수, 유료 야드 슬롯수 |
| $c_K,c_R,c_Y$ | 비용 단위/대·일 또는 슬롯·일 |
| $W,c_h$ | 유급 비생산 대기시간 [tractor-hours], 추가 시간비 [비용/tractor-hour] |
| $X,c_x$ | 교환 작업 횟수 [exchanges], 추가 작업비 [비용/exchange] |
| $D,c_m$ | 추가 빈 이동 거리 [km], 한계거리 비용 [비용/km] |
| 나머지 C | 취급·정비·재고·정지·지각·종료 잔존 의무의 비용 단위 |

고정 자본비와 시간비·정비·거리비가 중복되지 않도록 원가 계정 범위를 고정한다. 운전자 임금이 이미 모든 근무시간에 계상된다면 $c_h$에는 중복해서 같은 임금을 넣지 않는다. $c_x$는 $W$에 이미 잡힌 시간비 외 비용만 포함한다. 유료 야드가 아니라면 비용 계정은 0이지만 물리적인 슬롯 제약은 유지한다. 비율을 독립적으로 탐색하는 것이 비용을 독립적으로 최적화한다는 뜻이 아니다.

[제안] $\Delta C\ge0$이거나 서비스 계약을 위반하면 분리 운영을 경제적으로 채택하지 않는다. 동일 $K$를 비교하는 경우 보유 트랙터 절감액을 주장할 수 없고, 실제로 줄인 $K$의 별도 팔을 재실행해 검증해야 한다. 회송비와 차량 보유비 교환관계의 문헌: https://doi.org/10.1007/s10479-011-0924-1 ; 장비 풀의 비용·정비 제약: https://www.gao.gov/products/gao-21-315r.

## 4. 정차 이후 재검사가 반드시 필요한 물리적 반례

### 4.1 적재중량 총합만 맞추는 최적화의 실패

[확립·논문에서 입증] Corinna Krebs, Jan Fabian Ehmke(2021), *Axle Weights in combined Vehicle Routing and Container Loading Problems*, EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 ; 원문: https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf (CC BY-NC-ND). 하중 위치에 따라 특정 축을 누르거나 반대 축을 덜 누르게 할 수 있기 때문에 화물 제거 이후에도 과하중이 가능함을 보였다.

[확립·논문] Hatice Çalık, Marc Juwet, Hande Yaman, Greet Vanden Berghe(2023), *Cargo securing under multi-drop and axle weight constraints*, European Journal of Operational Research 307(1), 157–176, https://doi.org/10.1016/j.ejor.2022.08.031. 다중 하차, 축하중, 적재 고정 문제를 결합한다. 본 조사는 공개 초록 및 발행정보 범위에서 확인했고 알고리즘의 성능 수치를 전용하지 않았다.

[조건부·논문] Seung Hwan Jung, Yunsi Yang(2023), *On the value of operational flexibility in the trailer shipment and assignment problem: Data-driven approaches and reinforcement learning*, International Journal of Production Economics 264, 108979, https://doi.org/10.1016/j.ijpe.2023.108979. 공개 초록에서 제3자 트랙터의 불확실한 자체중량과 총중량 규정 하의 화물 할당 문제를 확인했다. 실제 최적화 수치, 원자료 접근 조건은 not found (본문 접근 제한). 트레일러가 같아도 트랙터 교환 후 총중량 적합성은 별도 확인해야 한다.

### 4.2 단순 정역학 반례 (TAKT 합성 회귀 테스트)

수평 강체, 수직 반력 두 지점, 정적 하중을 가정한다. 트레일러의 kingpin 지점을 $x=0$, 뒤 축군 중심을 $x=L$로 둔다. 중력가속도는 $g$ [m/s²]. 트레일러 자체질량 $m_0$ [kg] 및 중심 $x_0$ [m], 화물 $i$의 질량 $m_i$ [kg]와 위치 $x_i$ [m]를 이용한다.

$$
F_{\mathrm{rear}}=\frac{g(m_0x_0+\sum_i m_ix_i)}{L},\quad
F_{\mathrm{pin}}=g(m_0+\sum_i m_i)-F_{\mathrm{rear}}.
$$

두 반력은 N, 질량환산값은 $F/g$ [kg]. 후방 축을 벗어난 위치의 화물은 pin 반력을 감소시킬 수 있다. 트랙터에서도 앞축에서 뒷축까지 거리를 $B$ [m], pin의 앞축 기준 위치를 $a$ [m], 자체 앞/뒤 반력을 $F^0_f,F^0_b$ [N]로 두면 단순화된 결합의 반력은 $F_b=F^0_b+F_{\mathrm{pin}}a/B$, $F_f=F^0_f+F_{\mathrm{pin}}(1-a/B)$다. 실제 축군 간 하중분배, 현가, 동적 안정, 개별 타이어 및 도로 법규는 이 2지점 모형의 범위를 넘는다. 정역학 적용 근거: https://doi.org/10.1016/j.ejtl.2021.100043.

예시: $L=8$ m, $m_0=4,000$ kg, $x_0=4$ m, 화물 A 4,000 kg ($x_A=2$ m), 화물 B 4,000 kg ($x_B=10$ m, 뒤축보다 뒤쪽), 허용 pin 질량환산 상한 4,500 kg, 허용 rear 상한 9,000 kg, 화물 용량 8,000 kg. 트레일러의 허용 적재길이가 10m 지점을 수용한다는 가정이다. 이 값들은 **합성 테스트용**으로 법적·제조사 기준이 아니다.

| 정차 상태 | 총 트레일러 질량 kg | rear 환산 kg | pin 환산 kg | 중량·반력 판정 |
|---|---:|---:|---:|---|
| 출발 A+B | 12,000 | 8,000 | 4,000 | 합성 상한 통과 |
| B를 먼저 하차 | 8,000 | 3,000 | 5,000 | pin 상한 초과 |
| 대신 A를 먼저 하차 | 8,000 | 7,000 | 1,000 | 합성 상한 통과 |

위 결과는 모멘트 합의 직접 산술이다. 양쪽 경로의 총 적재중량이 같거나 감소하더라도 결론이 달라진다. 단, pin 반력 한계 통과가 전체 차량 축별 법규 만족을 보장하지는 않는다. 트랙터가 바뀔 때 새 트랙터의 자체중량·축거·결합 위치에 따라 다시 검사한다.

### 4.3 stop 직후와 교환 직후에 검사할 불변식

[제안] 물리·시간 제약을 동시에 재평가한다.

- 각 화물 위치는 장비, 야드, 도크, 창고 중 한 곳에만 존재한다. 분할이 허용되는 화물은 handling-unit 또는 보존량으로 나누어 추적한다.
- 트랙터 1대는 동시에 하나 이하의 세미트레일러와 결합한다(본 대상의 단일 견인 가정). 트레일러 1대는 동시에 하나 이하의 트랙터와 결합한다.
- 적재/하차/재배열 후 실제 남은 화물의 기하, 질량, 축하중, 고정·하차 접근성을 검사한다. 부피 합만으로 3D 적합을 승인하지 않는다.
- $s_{i+1}\ge s_i+p_i+h_i+\tau_{i,i+1}$: $s$는 서비스 개시 시각 [h], $p_i$는 정차에서의 작업시간 [h], $h_i$는 중복되지 않는 검사·탈착·결합시간 [h], $\tau$는 이동시간 [h]. 서비스 개시 창이면 $e_i\le s_i\le l_i$, 완료 창이면 $s_i+p_i+h_i\le l_i$를 명시한다. 선적 완료 전 출발, 인도 전 선행 픽업 누락, 기사 가용시간 위반을 불허한다.
- 타임라인 검사는 차량 재배치와 후속 화물 운송에도 적용한다. 양의 이동시간을 지나는 동안 트레일러를 두 장소에서 사용하지 않는다.

출처와 연결: 정역학과 다중 하차 https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; 호환 제약 및 정비 https://www.gao.gov/products/gao-21-315r. 각 지역 실제 축하중 법정 상한과 장비 사양은 이 조사에서 not found (국가별 법률 검토의 대체물이 아님).

## 5. 공개 검증자료: 자료가 있는 것과 필요한 이력이 있는 것은 다르다

### 5.1 신규 공개 후보: FMCSA 검문 단위별 연결 스냅샷

[확립·공개 카탈로그] FMCSA, *Inspections Per Unit*, https://catalog.data.gov/dataset/inspections-per-unit ; 포털 https://data.transportation.gov/d/wt8s-2hbx ; CSV https://data.transportation.gov/api/v3/views/wt8s-2hbx/export.csv?accessType=DOWNLOAD ; 열 메타데이터 https://data.transportation.gov/api/views/wt8s-2hbx/columns.json. 동일 검문에 여러 차량 단위가 있고 차량 유형, VIN, 번호판, 회사번호 등이 기록된다고 설명한다. 카탈로그 accessLevel은 public이다.

연결 대상 FMCSA *Vehicle Inspection File*: https://data.transportation.gov/Trucking-and-Motorcoaches/Vehicle-Inspection-File/fx4q-ay7w ; 공식 설명 https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program. INSPECTION_ID, INSP_DATE, INSP_START_TIME, INSP_END_TIME 등으로 검문 기록과 단위 기록을 연결할 수 있다. 공개 정책은 운전자 개인정보를 제외하며 검사 데이터는 실시간 상태가 아니다. 기관 설명에 따르면 공개 검사파일은 생성 시점 이전 3년 이력이다. 다운로드 가능한 카탈로그 메타데이터를 확인했으나 원행 대량 다운로드와 실제 VIN별 결합 재현은 실행하지 않았다. 명시적 재배포 라이선스 상세는 not found; 공개 접근과 모든 이용권을 동일시하지 않는다.

[제안] 고정된 추출일, 원본 파일 hash, INSPECTION_ID 조인, 차량 유형 코드표, 단위 번호와 결측률을 먼저 기록한다. 동일 검사에 트랙터·트레일러 단위가 모두 있을 때만 익명화한 결합 스냅샷을 구성한다. 같은 트랙터 VIN이 다른 날 다른 트레일러 VIN과 관측되는지를 검사할 수 있으나 두 검문 사이 결합/해제 시각, 공장별 정차, 화물 ID, 트레일러 가용시간을 복원할 수 없다. 검문 표본은 운행시간의 무작위 표본이 아니다. 따라서 이 데이터는 ID 조인 및 조합 제약 테스트 후보이지 dwell·wait·fleet sizing의 정량 검증 자료가 아니다.

### 5.2 증거 수준별 사용 허용 범위

| 자료/출처 | 실제 단위 및 접근 | 실패하는 검증 |
|---|---|---|
| FMCSA 검사단위/검문 파일 | 공개 CSV 카탈로그; 차량 유형과 VIN, 시간 있는 검사 스냅샷. https://catalog.data.gov/dataset/inspections-per-unit ; https://data.transportation.gov/Trucking-and-Motorcoaches/Vehicle-Inspection-File/fx4q-ay7w | 검사 사이 사건은 미관측. 결합·하역·프리로딩 전수 이력 not found |
| DOT OIG ST2018019 | 2018년 공개 감사와 통계; 상용업체의 동력차 정차자료 분석. https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf | 분리 트레일러 ID·화물 ID·공개 원행 다운로드 not found; 필터 편향 |
| Rijnen TU/e 석사논문 | 공개 논문, 개인 연구용 사본 허용, 재배포/상업 이용 제한 명시. https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf | 일부 출력의 실측 검증 부재, 트랙터-트레일러의 연속 원로그 not found |
| Powerloop MIT 2019 | 공개 서지·요약·연구 결과. https://hdl.handle.net/1721.1/121314 ; https://ctl.mit.edu/sites/ctl.mit.edu/files/theses/43819732-Elisa_Fankhauser_and_Ge_Li%20Executive_Summary.pdf | 제공된 사업 데이터의 분리 이벤트 원행과 이용 라이선스 not found |
| GAO/DOT 섀시 자료 | 공개 감사/정책 문서. https://www.gao.gov/assets/gao-21-315r.pdf ; https://www.transportation.gov/sites/dot.gov/files/2022-03/EO%2014017%20-%20DOT%20Sectoral%20Supply%20Chain%20Assessment%20-%20Freight%20and%20Logistics_FINAL_508.pdf?_sp=5726264b-ded8-411d-92f8-ef68900773df | 항만별 장기체류 집계이지 공장 replay가 아니다 |
| 영국 LST 원 총론 확인 자료 | 공개 집계 보고서, 상업 민감 운영자 원자료는 비공개. https://assets.publishing.service.gov.uk/media/5f44e435e90e0752a489b45b/Evaluation-Longer-Semi-Trailer-Trial-Annual-Report-2018-Update.pdf | 원행 재현 불가. 기존 조사에 이미 포함 |
| TTRP 인스턴스(원 총론) | 공개 다운로드 합성 경로 인스턴스. https://juangvillegas.com/download/ | 운행 실측 없음. 실제 트랙터 대기 및 trailer-days/move의 외적 검증 불가 |

**결손 판정: 독립적인 tractor_id, trailer_id, freight_id 및 각 stop별 couple/uncouple, preload, unload, ready timestamp를 동시 제공하는 공개 접근 가능한 실제 자동차 인바운드 운송 이벤트 이력: not found.** 독립적인 현장 비교에서 separate-pool sizing의 실패 또는 무효과를 인과적으로 추정한 공개 재현 연구: not found. 공장별 동일 자료와 독립 코드에 의한 재현 실패율: not found. 이는 음성 결과가 없다는 주장이 아니라 공개 검증 부족이다. 합성 자료의 정확한 답을 맞혔다는 사실과 현실에 대한 정확성을 별도 등급으로 기록해야 한다.

## 6. 수치의 의미와 전이 가능성을 다시 분리한 표

| 수치 | 단위/분모 | 근거 등급 및 적용 한계 | 출처 |
|---|---|---|---|
| 약 2,500, 30일 초과; 비교 3~4일 | 장기 체류 섀시 대수, 개별 체류 일수. 전체 분모 not found | 정부 집계. 항만 비정상 장기점유. 공장 dwell 입력값 아님 | https://www.transportation.gov/sites/dot.gov/files/2022-03/EO%2014017%20-%20DOT%20Sectoral%20Supply%20Chain%20Assessment%20-%20Freight%20and%20Logistics_FINAL_508.pdf?_sp=5726264b-ded8-411d-92f8-ef68900773df |
| 30분~10시간 필터; 약 65% 제거, 15분 하한시 36% 제거 | 원래 truck-stop 관측 대비 하한 미만 비중 | 2013 자료 분석. 교환시간/트레일러 dwell 분포가 아님 | https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf |
| 5~10%, 한 달 조사 6.98% | 한 FMCG 기업 보유 차량 비가용 비율 | 논문의 회사 한정 추정. 고장 지속시간 실측 없음 | https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf |
| 80개 분포 적합 시도, 15분 bin, 시나리오당 10,000건 | 분포 후보 수, 시간구간, 모의 load 수 | 실제 자료에 대한 적합 실패와 시뮬레이션. 공장별 독립 검증 아님 | https://ctl.mit.edu/sites/ctl.mit.edu/files/theses/43819732-Elisa_Fankhauser_and_Ge_Li%20Executive_Summary.pdf |
| 약 2% 및 $11~16/load | 모의 정시 개선(저자의 표기), 모의 detention fee 절감/건 | 장비비 포함 총비용 효과와 동일하지 않음 | https://hdl.handle.net/1721.1/121314 |
| 1~3일, 응답 85%; $0~100/day | 무료기간에 대한 응답 운송사 비중; 일별 청구 요율 | 상업조사·대형사 위주. 실제 dwell 아님 | https://gosonar.com/wp-content/uploads/2023/08/Fear-and-Loathing-in-Las-Trailer-Pools_FW-Research-into-Drop-Trailer-Detention-Rates.pdf |
| 보편 trailer:tractor 비율 | 트레일러 대수/트랙터 대수 | not found | 관련 조건부 연구 https://doi.org/10.1155/2022/3017196 |
| 자동차 공장별 교환시간 분포, 장기 dwell의 꼬리, 비용 최적 안전재고 계수 | h/exchange, days/cycle, 무차원 | not found. 자체 계측 필요 | 데이터 한계 근거 https://www1.oig.dot.gov/library-item/36237 |

## 7. 재현 가능한 반증 비교: 측정량을 다시 설계한다

### 7.1 두 개의 tractor wait를 구별한다

[제안] 트랙터가 준비된 시점부터 departure-ready trailer를 얻기까지의 대기와 trailer 부족만의 인과 대기를 따로 정의한다. $H$는 관측 창, $k$는 트랙터, $B_k(t)$는 의무가 있는 다음 운송을 시작할 수 있는 근무/법규 상태, $E_k(t)$는 당시 유효한 ready 트레일러 후보 집합, $G_k(t)$는 다른 선행조건(운전 가능, 작업자, 도크, 화물의 준비 등)이 만족됨을 나타낸다.

$$
W^{ready}=\sum_k\int_0^H \mathbf1[B_k(t),\ |E_k(t)|=0]dt,\qquad
W^{only}=\sum_k\int_0^H \mathbf1[B_k(t),G_k(t),\ |E_k(t)|=0]dt .
$$

시간 단위 h, 분자는 tractor-hours. $G_k$는 트레일러가 없기 때문에 발생한 하위 조건을 다시 원인으로 넣지 않도록 정의한다(예: 프리로드할 화물이 공장에 있다는 조건과 해당 트레일러 위에 실제 적재가 끝났다는 조건을 구별). 공장에 작업자도 없고 트레일러도 없다면 blocker bitset에 양쪽을 남긴다. 배타적 $W^{only}$는 동시 병목 상황에서 0이 될 수 있으므로 이를 총 대기 개선의 충분조건으로 사용하지 않는다. 트레일러의 유효성 기준은 팔마다 동일하게 유지하되 실제 허용 교환 정책으로 인한 후보 집합 차이는 기록한다.

$$
P_{\mathrm{only}}=W^{only}/\sum_k H_k^{on},\quad
P_{\mathrm{ready}}=W^{ready}/\sum_k H_k^{on}.
$$

$H_k^{on}$은 분석창에서 실제 운용·근무 상태인 시간 [tractor-hours]. 보조적으로 같은 수요의 출발 요청 수를 분모로 한 차단 건수 비율과 동시에 기다리는 트랙터 대수의 시계열, 평균·상위 분위수를 기록한다. 정책이 요청을 만들지 않아 분모를 줄이는 것을 방지하기 위해 외생 운송 요구 ID 기준으로 미처리·미배차도 계수한다. 0 분모는 not applicable로 기록한다. 실제 관측에서 대기와 작업을 구분하기 어려웠다는 근거: https://www1.oig.dot.gov/library-item/36237.

별도 인과 실험: 동일 snapshot에서 (유효 트레일러 1대 추가, 도크 용량 1 증가, 프리로딩 완료시각 변경, 재배치 허용) 팔을 비교한다. 효과는 로컬 조건 차이와 전체 재실행 차이를 구분한다. 여러 병목이 동시에 해소되어야 하는 경우 단일 증분 효과가 0인 것과 물리적 상태 표현이 불필요한 것은 다르다.

### 7.2 trailer-days per move에 빈 트레일러 비용을 포함

$D^{cap}=\int_0^H R_{\mathrm{controlled}}(t)dt$ [trailer-days], $D^{busy}=\int_0^H R_{\mathrm{occupied}}(t)dt$ [trailer-days]. 여기서 시간 단위는 days이고 controlled는 비용을 부담하는 자체·임차·예약 풀의 전체 대수, occupied는 운송·프리로딩·하역·화물 보관·정비 등 정의된 점유 상태다. 미사용·비가용도 총 보유일수에는 포함한다. 외부 임시 이용은 비용·사용일수를 별도 표시한다.

$$
TDM^{cap}=\frac{D^{cap}}{N_L},\quad
TDM^{busy}=\frac{D^{busy}}{N_L}.
$$

$N_L$은 분석창에 완료된 유효 적재 운송 leg의 수 [moves]. 같은 leg에는 여러 화물이나 정차가 있더라도 1회만 세며, 트레일러 교환만으로 move를 만들지 않는다. 빈 이동 $N_E$와 단독 트랙터 이동 수는 별도 보고한다. $N_L=0$이면 TDM은 정의되지 않는다; 0으로 표시하지 않는다. 기존 총론이 제시한 occupied-days만 사용하면, 비용을 내지만 활용되지 않은 여분 장비가 사라지는 문제가 있다. $TDM^{cap}$을 주 KPI로, $TDM^{busy}$와 상태별 구성은 진단용으로 둔다. 분모 부풀림을 막기 위해 완료 주문량·kg·톤km·OTIF를 함께 보고하고 불필요한 leg 분할 여부를 고정한다. 수학적 근거는 3.1의 적분 항등식이며 비용 구분의 운영 근거는 https://www.gao.gov/products/gao-21-315r 및 https://doi.org/10.1007/s10479-011-0924-1.

### 7.3 합성 소형 replay를 실제로 실행한 결과

[합성·본 조사 실행] 외부 관측치가 아닌 아래 2거점 사례를 Python으로 계산했다. 목적은 평균 dwell만으로 선택한 최소 풀이 held-out에서 실패할 수 있고, 대기 감소와 자산효율 개선이 동일하지 않음을 재현하는 것이다.

가정: A/B의 양방향 동일 종류 화물 요구가 항상 충분하고, 트랙터 1대가 A에서 출발한다. 운행 2h/leg, 다른 트레일러로 교환 시 1h, 도착한 트레일러는 하역과 다음 프리로드가 모두 완료될 때까지 $d$시간 동안 사용 불가. 야드·도크 무제한, 운전 법규 및 실제 화물 질량 제약은 이 단위 테스트에서 적용하지 않는다. 운송 leg는 도착 시 완료된다. 초기 트레일러는 ID 순서 A(0), B(1), A(2) 위치에 있고 모두 준비되어 있다. 고정결합 정책은 0만 사용하며 추가 보유 장비는 놀린다. 교환 정책은 현재 위치에서 이미 준비된 트레일러 중 연결된 것이 있으면 우선, 아니면 가장 작은 ID를 선택한다. 선택한 트레일러는 교환 동안 예약한다. 준비되지 않았으면 다음 ready 사건에서 재판정한다(정책에 실제 미래 dwell을 알려주지 않는 이벤트 처리). 분석창은 24h, 이동을 창 안에 완료할 수 없으면 출발하지 않는 결정론적 테스트 규칙. 모든 값은 의도적인 합성값이며 교환 1h를 현실 추천값으로 쓰지 않는다.

아래 코드를 그대로 실행하면 표의 핵심 수치를 얻는다. 시간은 h, 마지막 TDM 값은 trailer-days/move.

~~~python
def replay(n, d, drop, H=24):
    trailers = [['A', 0], ['B', 0], ['A', 0]][:n]
    t, loc, attached = 0, 'A', 0
    wait = swap = moves = 0
    while t < H:
        eligible = [
            i for i, (p, ready) in enumerate(trailers)
            if p == loc and (drop or i == attached)
        ]
        ready = [i for i in eligible if trailers[i][1] <= t]
        if not ready:
            nt = min([trailers[i][1] for i in eligible], default=H)
            wait += min(H, nt) - t
            t = nt
            continue
        i = attached if attached in ready else min(ready)
        if i != attached:
            if t + 1 >= H:
                break
            swap += 1
            t += 1
            attached = i
        if t + 2 > H:
            break
        t += 2
        moves += 1
        loc = 'B' if loc == 'A' else 'A'
        trailers[i] = [loc, t+d]
    tdm = (n * H / 24 / moves) if moves else None
    return moves, wait, swap, tdm

for label, d in [('calibration', 2), ('held_out', 8), ('null', 0)]:
    for n, drop in [(1, False), (3, False), (2, True), (3, True)]:
        print(label, n, drop, replay(n, d, drop))
~~~

| 입력 $d$ h | 트레일러 수 | 정책 | 완료 moves | ready 트레일러 대기 h | 교환 h | cap-TDM days/move |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 1 | 고정 B1 | 6 | 12 | 0 | 0.1667 |
| 2 | 3 | 고정 B3(동일 보유 대조) | 6 | 12 | 0 | 0.5000 |
| 2 | 2 | 분리 S2 | 7 | 6 | 3 | 0.2857 |
| 2 | 3 | 분리 S3 | 8 | 0 | 7 | 0.3750 |
| 8 | 1 | 고정 B1 | 3 | 18 | 0 | 0.3333 |
| 8 | 3 | 고정 B3 | 3 | 18 | 0 | 1.0000 |
| 8 | 2 | 분리 S2 | 4 | 14 | 2 | 0.5000 |
| 8 | 3 | 분리 S3 | 7 | 4 | 6 | 0.4286 |
| 0 | 1 | 고정 B1 | 12 | 0 | 0 | 0.0833 |
| 0 | 3 | 고정 B3 | 12 | 0 | 0 | 0.2500 |
| 0 | 2 | 분리 S2 | 12 | 0 | 0 | 0.1667 |
| 0 | 3 | 분리 S3 | 12 | 0 | 0 | 0.2500 |

$d=2,8$의 8개 결과는 실제 Python 단위 테스트로 확인했다. $d=0$의 네 행은 동일 규칙에서 연결 트레일러가 언제나 즉시 준비되므로 교환 없이 12회 이동한다는 산술적 영가설 예측이다. 전체 수치는 공개 실측과 무관하다. 이 테스트에서 실제 화물은 동질적인 처리 요구로 추상화했고, 대기는 $W^{ready}$에 해당하며 정상 프리로드 대기와 순수 수량 부족을 구분하지 않으므로 $W^{only}$를 계산했다고 주장하지 않는다. 창 말미에 출발하지 않는 경우 남은 시간은 자동으로 trailer wait에 넣지 않는다. 출발 cutoff 이전 실제 발생한 wait는 창 내부에서 계산한다.

반증 판정:

1. 교정 사례 $d=2$에서 '대기 0'을 계약으로 두면 시험한 분리 후보 중 3대가 선택된다.
2. $d=8$의 held-out에서 그대로 3대를 쓰면 4h 대기가 남는다. 따라서 교정된 풀로 모든 체류 조건에서 대기 0이 된다는 명제는 기각된다.
3. $d=0$의 구조적 null에서는 분리 허용과 추가 자산이 완료 건수나 대기를 개선하지 못하고 cap-TDM만 악화시킨다. 동일 서비스에서 트레일러 일당 비용이 양수라면 불필요한 추가 2대는 비용을 늘린다.
4. 교정 사례에서도 B1에서 S3로 바꾸면 대기는 12h 감소하지만 cap-TDM은 0.1667에서 0.3750으로 증가한다. 목표가 단순 대기 최소화라면 채택될 수 있지만, 서비스 수준과 자산비를 함께 판단하지 않으면 잘못된 최적화다. B3와 S3의 동일 보유 대조는 교환 효과를, B1과 S3의 비교는 자원 수까지 변경한 전체 효과를 나타낸다.

이 예의 구조적 관련 근거: https://doi.org/10.1016/j.ejor.2006.12.034 ; https://www.gao.gov/assets/gao-21-315r.pdf ; https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf. 수치 자체의 외부 출처: 해당 없음(위 코드 및 입력이 원천).

### 7.4 실제 TAKT 판에서의 사전등록 비교

[제안] 기존 프로젝트의 짝 시드와 30초 틱을 활용하되 원 엔진에서 실험을 수행했다는 의미가 아니다.

| 팔 | 자원 및 정책 | 어떤 혼입을 제거하는가 |
|---|---|---|
| A0 | 현재 배차·고정 결합, 현재 수량 | 변경 전 실제 기준판 |
| A1 | 독립 ID 및 상태 계측만, A0와 행동 동일 | 계측 변경에 의한 회귀 방지 |
| A2 | A1과 동일 트랙터·트레일러 수, 교환 허용 | 순수 정책 효과 |
| A3 | A2와 동일 정책·트랙터 수, trailer pool 후보 변경 | 추가 장비의 한계효과 |
| A4 | A3과 동일 서비스 계약, 트랙터 수 후보 변경 | 실제 트랙터 절감의 검증 |
| A5 | A3과 동일 수량, 도크·야드·회수 규칙 대안 | 트레일러 외 병목의 대조 |

비용 함수와 물리 제약을 모두 고정한다. A0/A1의 핵심 출력을 동일하게 유지하지 못하면 모델 표현을 바꾼 효과와 운영 효과를 구별할 수 없으므로 중단한다. 실험 재현에 필요한 기록: 엔진 버전 hash, 설정 hash, 수요/이동/하역/고장 스트림 ID, 초기 상태 snapshot, 사건 순서, 평가 장부 버전, tie-break 규칙, 원 이벤트 로그와 요약 결과.

교정판은 EU-LEIPZIG로 제안하고 미사용 판은 HYUNDAI ASAN 또는 BMW SPARTANBURG 중 하나를 사전 고정한다(판 식별자의 실제 코드 문자열은 확인하지 않았음). 교정에서 노드 배치·dwell 분포·수량 정책을 정하고 held-out에 대해 사후 재튜닝하지 않는다. 교정 데이터와 held-out 시드 범위를 구분한다. 정책별 동일한 난수 시드는 난수 생성 순서가 다를 수 있으므로, 가능한 경우 외생 사건을 order_id/asset_id/operation_id에 키잉하거나 미리 고정한 외생 입력 테이프를 사용한다. 초기 프리로딩·기존 WIP·끝 잔존 물량을 포함하며 추가 트레일러가 이미 실린 무료 화물로 시작하지 않도록 한다.

stress family(다음은 추천 합성 조작이지 실측 수치가 아님): 정상·짧은 dwell(효과 0 확인), 긴 꼬리, 거점 간 dwell 상관, 출하 burst, 공장 휴무, 도크 병목, 야드 포화, 호환 규격 분할, 교환 지연·오결합, 빈 트레일러 재배치 제한, 정비 비가용 및 지연 관측. 같은 수량과 같은 수요로 비교한 다음 실제 수량 결정을 비교한다.

짝 $b=1,\ldots,m$의 측정량 $Z$에 대해 $d_b=Z_{S,b}-Z_{B,b}$, $\bar d=\sum_b d_b/m$, $s_d^2=\sum_b(d_b-\bar d)^2/(m-1)$, 평균차의 표준오차 $s_d/\sqrt m$. 단위는 측정량과 동일하다. 표본이 독립이고 평균차에 적절한 정규 근사가 가능하면 짝 t 구간, 그렇지 않으면 판×시드 단위의 짝 bootstrap 등 사전 선택한 절차를 사용한다. 정차 이벤트 수를 독립 표본 수로 부풀리지 않는다. 시드 수·허용 마진은 필요한 정밀도와 내부 판정계약을 바탕으로 결정한다. 자동차 인바운드에 보편적으로 통용되는 수치 마진: not found. 하나의 시드가 안 좋았다는 이유로 정책을 보편 기각하거나 불확실한 평균을 확정적인 우월로 읽지 않는다.

서비스 제약: 동일한 due-order cohort의 OTIF, 미완료 작지, 정지 비용, 총비용, 법규 및 stop 후 물리적 위반, 완료 운송량. 끝 시점에 미완료인 작지의 누적 지각을 보조 장부에 산정한다. [제안] 선형 지각료의 유한 창 보조 계산은 다음과 같다.

$$
C^{accrued}_{late}(H)=\sum_{j:\ d_j\le H}q_jc_j[\min(C_j,H)-d_j]_+
$$

$d_j$는 due tick, $C_j$는 완료 tick(미완료이면 $+\infty$), $q_j$는 작지 수량, $c_j$는 비용/단위수량/틱. 창 이전에 이미 누적된 지각은 별도 기초잔액으로 차감하는 설계가 필요할 수 있다. 현 장부를 바꾸었다고 주장하지 않으며, 중복 계상 방지를 위해 기존 완료 지각 비용과 독립 보조값으로 먼저 비교한다. 내부 브리프의 잠정 결손에 대한 제안이다. 외부 직접 검증: not found.

### 7.5 반증 계약과 결론의 강도

- **물리적 기각:** 보존 위반, 유령 트레일러, 이중결합, 유효 자산이 없는 출발, 축하중·하차 접근·시간창 위반 중 하나라도 발생하면 해당 실행/해는 infeasible. 비용 절감으로 상쇄하지 않는다.
- **효과 없음/보류:** 독립 모델이 기준보다 개선된다고 사전 설정한 최소 효과를 보이지 못하면 채택 보류. 신뢰구간이 양방향을 모두 허용하는 경우 무효과 입증이 아니라 불확실성이다. 효과가 실질적으로 무시할 만큼 작다는 결론은 사전 등가성 범위 안에 구간이 들어갈 때만 내린다.
- **우월성 기각:** held-out에서 같은 서비스·법규 계약을 만족하면서 비용 또는 사전 primary KPI의 불리한 차이가 마진을 넘어선다면 제안된 수량/정책의 우월성을 기각한다. ready wait 감소만 있고 cap-TDM이 커질 경우 우열은 비용·서비스 계약으로 정한다.
- **전이 기각:** 교정에서 고른 최소 풀이 미사용 판에서 목표 부족률/대기 계약을 지속적으로 어기거나 새 거점에 재배치 불가능 상태가 발생하면 전역 비율·평균 dwell 기반 산정법의 전이 주장을 기각한다. 분리 식별자 자체는 유지할 수 있다.
- **대체 설명:** A5의 도크/회수 변경만으로 A3보다 비용과 정시가 좋아지면 trailer 확대를 우선할 근거가 약하다. 외부에서 동일한 비용이 발생하는데 트레일러 점유를 장부 밖으로 옮겼다면 개선으로 인정하지 않는다.

공개 재현 연구 부재로 통계적 판정 마진 자체는 본 프로젝트의 설계 선택이다. 경험적 근거와 연결: 대기 원인 구분 https://www1.oig.dot.gov/library-item/36237 ; 공간 불균형과 제어 불안정 https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf ; 정차 후 축하중 https://doi.org/10.1016/j.ejtl.2021.100043 ; 장비 비용과 재배치 https://doi.org/10.1007/s10479-011-0924-1.

## 8. 조사 한계 및 증거 판정

검색은 drop trailer detention, live/drop 비교, stochastic fleet/reposition sizing, chassis shortage/pooling, tractor trailer event histories, axle load after unloading 등을 중심으로 수행했다. 일반 총론에서 사용하지 않은 자료를 우선했다. 2018 OIG, 2021 GAO, 2022 DOT 보고서, 2017 TU/e 논문, 2019 MIT 요약, FreightWaves의 공개 PDF 텍스트, 2021 축하중 논문 원문을 열어 핵심 구절을 확인했다. 일부 PDF 스크린샷 요청은 캐시 오류였고 포털·논문의 일부 전체본문 접근도 실패했다. 그림에서 읽어야 하는 수치나 접근 못 한 논문의 상세 알고리즘은 주장하지 않았다. 이 조사는 체계적 문헌고찰이나 자동차 공장 현장 실험이 아니며, 음성 결과의 전체 모집단 또는 출판 편향의 크기는 not found. FMCSA의 공개 데이터는 메타데이터와 조인 가능성만 검토했고 실제 row 다운로드/조인은 하지 않았다. 7절은 별도로 실행한 합성 반례 및 제안된 실제 시험계획이지 엔진의 실험 결과가 아니다.

최종 판단은 **분리 상태 표현을 검증하고, 독립 수량을 탐색하되, 추가 트레일러 구매·교환 정책의 경제적 채택을 조건부로 남긴다**는 것이다. 전역 평균, 계약상 대기, 시뮬레이션 최적 비율 및 ID가 없는 GPS 집계는 그 자체로 검증에 충분하지 않다.

## 9. 이번 시각이 TAKT에서 바꾸는 것 → 근거 URL

| 바뀌는 판단/권고 | 지원 근거 URL |
|---|---|
| 독립 상태 표현과 운영·구매 결정을 분리; 1:1과 공유·비공유를 모두 기준 후보로 유지 | https://www.gao.gov/products/gao-21-315r ; https://doi.org/10.1007/s10479-011-0924-1 |
| 트레일러 가용성은 노드·타입·정비·예약별로 검증; 회송 제약·장기점유를 강제 | https://www.gao.gov/assets/gao-21-315r.pdf ; https://www.transportation.gov/sites/dot.gov/files/2022-03/EO%2014017%20-%20DOT%20Sectoral%20Supply%20Chain%20Assessment%20-%20Freight%20and%20Logistics_FINAL_508.pdf?_sp=5726264b-ded8-411d-92f8-ef68900773df ; https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf |
| 짧은 교환과 긴 체류를 임의 절단하지 말고 정상 작업·동시 병목·계측 오류를 분리 | https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf ; https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations |
| dwell 분포는 자체 자료에서 검증; 청구액·무료기간을 물리시간 또는 자산비로 사용 금지 | https://hdl.handle.net/1721.1/121314 ; https://ctl.mit.edu/sites/ctl.mit.edu/files/theses/43819732-Elisa_Fankhauser_and_Ge_Li%20Executive_Summary.pdf ; https://gosonar.com/wp-content/uploads/2023/08/Fear-and-Loathing-in-Las-Trailer-Pools_FW-Research-into-Drop-Trailer-Detention-Rates.pdf |
| 프리로딩·도크·야드·회수 용량을 대안 레버로 시험하고 평균 균형 안전재고 가설을 반증 | https://www.gao.gov/assets/a315300.html ; https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf ; https://doi.org/10.1287/opre.9.3.383 |
| stop 및 교환 뒤 축하중·총중량·고정·적재 접근성을 재계산 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.1016/j.ijpe.2023.108979 |
| ready 대기와 trailer-only 대기를 따로, 총 보유 trailer-days/move와 완료량을 함께 보고 | https://www1.oig.dot.gov/library-item/36237 ; https://doi.org/10.1287/opre.9.3.383 ; https://doi.org/10.1007/s10479-011-0924-1 (KPI의 구체적 정의는 본 보고서 제안) |
| FMCSA 검사단위 자료는 ID 결합 스냅샷에만 사용; 실제 전수 공장 이벤트는 not found로 남김 | https://catalog.data.gov/dataset/inspections-per-unit ; https://data.transportation.gov/Trucking-and-Motorcoaches/Vehicle-Inspection-File/fx4q-ay7w ; https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program |
| 동일 장비 대조군, 무효과 사례, 긴 dwell held-out으로 반증; 외부 실측 검증과 합성 회귀를 구별 | https://doi.org/10.1016/j.ejor.2006.12.034 ; https://research.tue.nl/files/90848811/Dylan_Rijnen_Thesis_Simulation_optimisation_in_trailer_management.pdf ; https://www.gao.gov/assets/gao-21-315r.pdf (반증 입력과 코드는 본 보고서 제안) |
