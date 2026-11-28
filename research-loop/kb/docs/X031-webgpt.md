---
id: X031-webgpt
question_id: X031
domain: dispatch-loading
source: webgpt
title: 전기트럭 충전 대기와 잔량 제약
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #7 — 전기트럭을 도입했을 때 운송 능력과 전력 설비 병목을 함께 계산할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X031 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X031 연구보고서 — 전기 트럭의 경로 타당성, SOC 의존 충전곡선 및 공유 차고지 충전기 배차의 결합

조사일: 2026-11-28. 일반 채팅의 웹 검색 및 공개 원문 확인. Deep Research 미사용. 연구 대상: 지역 제조업 공장 간 집배송 시뮬레이터의 전기 트랙터/트럭, 분리 가능한 트레일러, 화물, 정차 작업 및 공용 차고지 충전설비.

## 0. 결론과 증거 수준

**권고: 경로 생성기와 충전기를 별개로 최적화한 후 합치는 것이 아니라, SOC·적재·시간 상태를 전파하는 경로 타당성 판정기와 유한 용량의 충전기 예약/실행 달력을 함께 사용한다. 충전시간은 차량별 SOC-전력 곡선을 적분하여 계산하고, 충전기 점유·사이트 전력·고장·실제 도착시각을 반영한 뒤 매 정차점에서 남은 계획을 재판정한다.**

이 권고의 연구적 기반은 적재용량·시간창·충전 제약의 결합(Schneider, Stenger, Goeke, 2014, Transportation Science 48(4), 500–520, https://doi.org/10.1287/trsc.2013.0490), 비선형 충전의 경로 타당성 영향(Montoya, Guéret, Mendoza, Villegas, 2017, Transportation Research Part B 103, 87–110, https://doi.org/10.1016/j.trb.2017.02.004), 제한된 충전기 개수까지 포함한 연속시간 최적화(Froger, Jabali, Mendoza, Laporte, 2022, Transportation Science 56(2), 460–482, https://doi.org/10.1287/trsc.2021.1111)이다. 이들 연구의 알고리즘 성능은 해당 연구의 벤치마크 결과이지 TAKT 공장망에 대한 검증 결과가 아니다.

| 판정 | 내용 | 근거 URL |
|---|---|---|
| 확립: 물리/수학 | 에너지는 kWh 단위로 보존되어야 하고, 양의 충전 전력의 역수를 SOC 구간에서 적분하면 충전시간을 얻는다. 한 포트는 동일 시각에 두 차량에 할당할 수 없다. | https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.1287/trsc.2021.1111 ; https://doi.org/10.4271/2015-01-0973 |
| 실측으로 확인 | 대형 EV의 피크 충전전력은 전 구간 평균 전력과 다르며, 차량/초기 SOC/조건에 따라 충전 프로파일이 다르다. | https://www.osti.gov/biblio/2293478 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| 실측으로 확인, 국소적 | 독일 지역운송 eActros 19대의 소비전력은 질량·온도·고도·운행 패턴에 영향을 받는다. 교대 방식에 따라 체류·충전 패턴도 다르다. | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| 통상적인 모델링/운영 접근 | 차고지 체류 구간에 충전을 배치하고 출발 요구에 맞춰 충전 스케줄을 조정한다. | https://doi.org/10.1038/s41560-021-00855-0 ; https://data.nlr.gov/submissions/162 |
| 조건부/논쟁 가능 | 부분 충전, FCFS, 우선순위 충전, 저전력 야간충전 중 어떤 것이 최적인지는 운행창·공유 자원·비용과 제약에 따라 달라진다. 평균 소비율/정격 충전율의 보편적 적용은 근거 부족. | https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.1287/trsc.2021.1111 ; https://doi.org/10.1038/s41560-021-00855-0 |
| 본 보고서의 설계 제안 | 30초 이벤트 엔진, 차량별 에너지 원장, 매 정차 재판정, 예비 SOC 강제, 고장 주입 및 미관측 운행일 재생. 아래 수식·시험 기준은 문헌 기반의 제안이며 자체 실측으로 검증된 제품 사양이 아니다. | https://doi.org/10.1287/trsc.2013.0490 ; https://doi.org/10.1287/trsc.2021.1111 ; https://www.nlr.gov/transportation/drive-cycle-tool |

### 0.1 가정, 범위, 한계

- 프로젝트 제공 내부 배경(00-PROJECT-BRIEF.md, 2026-11-28, 비공개 요약; 공개 URL: not found): 1틱 30초, Leipzig 기준 24,780틱(약 8.6일), 공장·허브·트럭의 유한기간 모의실험. 동일 시드 짝 비교와 비용/정시율/법규 위반 판정 계약 사용. 이는 내부 입력이며 외부 사실과 분리한다.
- 첫 구현은 배터리 전기차(BEV), 차량에 탑재된 하나의 구동용 배터리, 지정 차고지에서의 전도식 충전, 분리 가능한 비구동 트레일러를 기본으로 가정한다. 보조 배터리·전기 구동 트레일러·배터리 교환·V2G는 별도 상태를 갖는 확장으로 남긴다. 이는 프로젝트 설계 선택이다.
- 유럽, 미국, 일본, 한국 판은 동일한 차량 클래스나 배터리 팩, 법정 적재 제약을 공유한다고 가정하지 않는다. 유럽 중량·치수 규제 원문 안내: https://transport.ec.europa.eu/transport-modes/road/weights-and-dimensions_en . 각 지역별 실제 허용값·노선 제한은 프로젝트 차량별 입력으로 관리하고 이 보고서에서 일괄 수치 확정하지 않는다.
- 현지 제조공장 입출고 기록, 실제 VIN별 배터리 가용량/충전곡선, 정차별 적재·축하중·포트 고장 로그의 공개 결합자료: not found. 현지 검증을 했다고 주장하지 않는다.
- 아래에서 '실측'은 출처가 보고한 관측 또는 시험, '재계산'은 공개 CSV에 대한 본 조사 계산, '모델/예시'는 가정 또는 수학적 유도, '권고'는 구현/판정 방법이다. 검색에서 못 찾거나 열 수 없는 항목은 not found로 표시한다.

## 1. 상태 모델과 계측: 트랙터·트레일러·화물·정차·충전기의 분리

### 1.1 최소 입력과 상태 소유권

다음은 제안 데이터 계약이다. 근거: Fleet DNA의 차량/업종별 운행 자료(https://www.nlr.gov/transportation/fleettest-fleet-dna), DriveCAT의 속도 시계열(https://www.nlr.gov/transportation/drive-cycle-tool), 실제 대형 EV 충전 조건(https://publications.anl.gov/anlpubs/2024/01/187073.pdf), 시간창·적재 제약(https://doi.org/10.1287/trsc.2013.0490), 제한 충전기(https://doi.org/10.1287/trsc.2021.1111). 표의 필드 이름은 외부 표준의 원문 스키마가 아니라 본 엔진 설계안이다.

| 소유 객체 | 최소 필드(단위) | 변경 이벤트 및 검증 |
|---|---|---|
| Tractor | tractor_id, class, curb_mass_kg, GVWR/GCWR_kg, axle ratings_kg, pack_id, connector_type, max_dc_power_kw, max_current_a, drive/regen power limits, position, driver_id | 출발/도착, 연결/해제, 교대; 구동 및 충전 SOC는 트랙터 배터리에 귀속 |
| Battery | nominal_kwh, usable_kwh, SOC_raw, SOC_usable, SOH, pack_temp_c, soc_mapping_version, BMS charge/discharge limits, acceptance curve ID, time stamp | 차량/온도/열화별 유효 용량·허용 전력 갱신, 에너지 원장 |
| Trailer | trailer_id, tare_kg, axle arrangement, load positions, volume_m3, pallet slots, drag/rolling parameters, reefer_source, own_battery_id(있을 때) | 연결/해제·적하/하역; 분리 시 화물과 트레일러는 현 위치에 남음 |
| Freight | load_id, item, qty, mass_kg, volume_m3, dimensions, origin, destination, release/due, pickup/delivery precedence, compatibility | 정차 작업 완료마다 인수/인도; 수량·질량·위치 원장 보존 |
| Stop | stop_id, facility_id, arrival_pred/actual, time window, dock_id, service duration, pickup/drop list, coupling operation, charging compatibility | 도착/대기/작업시작/완료/출발 별도 기록 |
| Route segment | from/to, distance_km, predicted/actual duration_s, speed trace/cycle ID, grade/elevation, weather, traffic, expected energy_kwh, uncertainty | 출발 당시 실중량과 환경 사용, 도착마다 잔여 경로 갱신 |
| Depot/site | site_id, port_id, physical bay, connector, max output/current, shared cabinet/power group, grid/transformer/site limit_kw, background_kw | 고장·전력 저감·복구·예약 변경; 물리 포트와 공용 전력 구분 |
| Charging session | session_id, tractor_id, port_id, arrival, queue entry, reservation, plug-in, power_start/end, unplug, actual departure, meter energy AC/DC, SOC begin/end, requested/allocated/delivered power, error code | 접속 중이나 무전력인 상태도 점유로 관리 |
| Driver | duty clock, driving/rest limits, availability, legal configuration | 운전·도크·대기·충전 시 법규상 활동 분류, 자동 휴식 처리 금지 |

관측 시각과 예측 시각을 구분하고 모든 시계열에 UTC 또는 명시적 시간대, 원천·품질 플래그를 저장한다. OCPP의 거래·장치 관리와 충전 상태 기록은 충전기 로그 어댑터 후보이나, 차고지 실제 입출차와 트랙터/화물 결합관계는 별도 물류 원장 필요(설계 제안). OCA 공식 안내: https://openchargealliance.org/faq/ .

### 1.2 가용 SOC의 정의: 총 용량, 가용 용량, 안전 예비량을 혼동하지 않는다

가정: BMS가 제공하는 SOC를 가용 에너지 좌표로 보정한다. 차량별 제조사 SOC 정의를 확인해야 한다. 배터리 물리 총 에너지와 운행 가능 영역의 차이는 모델 입력으로 다루며, 시험 차량의 rated usable energy 항목의 근거는 ANL 보고서 Appendix EV12/13(https://publications.anl.gov/anlpubs/2024/01/187073.pdf)이다.

$$
B_v=B_{\mathrm{usable},v}(T_{\mathrm{pack}},SOH),\quad
s_v=E_v/B_v,\quad 0\le s_v\le1
$$

$B_v$: 현재 보정된 운행 가능 용량[kWh]; $E_v$: 그 가용 영역 하한에서부터의 저장 에너지[kWh]; $s_v$: 가용 SOC(0–1); $SOH$: 명시적으로 정의된 용량/상태 지표; $T_{\rm pack}$: 팩 온도[°C]. 계측 SOC가 다른 좌표(총 용량 기준 또는 제조사 표시값)이면 mapping $s=f_{\rm BMS}(SOC_{\rm raw},T,SOH)$을 먼저 적용한다. 제조사 usable 용량이 이미 버퍼를 뺀 값이면 버퍼를 다시 차감하지 않는다. SOC가 곧 에너지 비율이 아닌 팩은 $E(s)$ 테이블을 사용하고 충전 적분에서 $B\,ds$ 대신 $dE(s)$를 쓴다. 용량이 온도 때문에 변할 때 단순히 E를 재설정하지 말고 에너지 상태와 일시적 접근 가능 에너지를 구분하는 방식으로 보존한다(설계 제안).

$$
E_{\mathrm{res},v}=B_v s_{\mathrm{res},v},\qquad
E_{\mathrm{dispatchable},v}=\max(0,E_v-E_{\mathrm{res},v})
$$

$s_{\rm res}$는 법정/보편값이 아니라 운영정책과 실제 BMS 제한에서 정할 예비 SOC이다. 차량별 운행 권장 reserve, 극저온/노화별 가용량 감소곡선 및 허용 전력의 보편적인 수치: not found. 출처의 충전 시험 구간 10–80%를 일률적인 안전 reserve로 해석하지 않는다. 출처: https://www.osti.gov/biblio/2293478 .

### 1.3 적재 및 시간의 순차 타당성

정차 $i$에서 인도한 화물 집합 $D_i$, 인수한 화물 집합 $P_i$를 기록한다. $L_i^-$와 $L_i^+$는 작업 전/후 탑재 화물 집합이다.

$$
D_i\subseteq L_i^- ,\quad
L_i^+=(L_i^-\setminus D_i)\cup P_i
$$

$$
m_i=m_{\mathrm{tractor}}+m_{\mathrm{trailer},i}
       +\sum_{\ell\in L_i^+} m_{\ell}+m_{\mathrm{other},i}
$$

모든 질량 kg; m_other는 운전자·별도 장비 등 공차 질량 정의에 포함되지 않은 항목만 더한다. 다음 구간은 작업 후 질량 및 현재 연결한 트레일러로 계산한다. 정차 내부 작업 순서에 따른 중간 적재 상태도 검사한다.

$$
\sum_{\ell\in L_i}m_{\ell}\le M_{\mathrm{payload,allow}},\quad
m_i\le M_{\mathrm{combination,allow}},\quad
\sum_{\ell\in L_i}V_\ell\le V_{\mathrm{allow}}
$$

부피 합은 필요조건이지 기하학적 적재 가능성의 충분조건이 아니다. 차축별 반력, 회전·진입 공간, 팔레트 위치·고정·혼재 금지, 인수 후 인도 순서 등을 독립 판정한다. 단순 두 지지점 정적 트레일러의 예로, 지지점 A에서 각 질량 중심까지 거리 $x_\ell$[m], 지지점 간격 $l$[m], 질량 $m_\ell$[kg]이면 $R_B=\sum m_\ell g x_\ell/l$[N], $R_A=\sum m_\ell g-R_B$[N]. 킹핀 반력은 트랙터 축배분으로 전달한다. 실제 다축 서스펜션·동하중·법규는 해당 차량 형상 및 지역별 허용 모델로 대체해야 한다. 근거 방향: https://transport.ec.europa.eu/transport-modes/road/weights-and-dimensions_en ; https://doi.org/10.1287/trsc.2013.0490 . 위 수식은 정역학/집합 보존의 본 보고서 유도다.

시간 단위는 초 또는 시각의 일관된 축. $a_i$ 도착, $b_i$ 작업 시작, $d_i$ 출발, $e_i,l_i$ 시간창, $h_i$ 서비스 시간, $\tau_{ij}$ 주행시간이다.

$$
b_i=\max(a_i,e_i,t_{\mathrm{dock,free},i}),\quad
b_i\le l_i,\quad
d_i\ge b_i+h_i,\quad a_j=d_i+\tau_{ij}
$$

예시는 작업 시작 시간창이며 완료 마감이면 $b_i+h_i\le l_i$로 명시한다. 납품 작지 due가 soft라면 지각비용은 별도, 차량/안전 제한은 hard로 처리한다. 충전과 도크 작업의 병행은 실제 같은 위치의 전원/안전·운전자 요건이 허용할 때만 인정하며, 순차 작업이면 시간을 합한다. 참고: https://doi.org/10.1287/trsc.2013.0490 ; 독일 사례의 하역장 인접 충전: https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf .

## 2. 지배식: 주행 에너지와 충전곡선

### 2.1 구간별 에너지 균형

권고 모델은 FASTSim과 같은 종방향 동역학 기반으로 계산하거나 그 결과를 보간한다. Brooker, Gonder, Wang, Wood, Lopp, Ramroth (2015), SAE World Congress, SAE Technical Paper 2015-01-0973: https://doi.org/10.4271/2015-01-0973 ; 도구 https://www.nlr.gov/transportation/fastsim ; 공개 문서 https://natlabrockies.github.io/fastsim/ . 다음 수식은 프로젝트에서 쓸 SI 단위 축약 형태(바람/마찰/등판/가감속). 계수는 특정 차량의 측정값을 요구한다.

$$
F_{\rm wheel}=m_{\rm eff}\dot v+mgC_{\rm rr}\cos\theta+
mg\sin\theta+\tfrac12\rho C_d A v_{\rm rel}|v_{\rm rel}|
$$

$$
P_{\rm wheel}=F_{\rm wheel}v/1000
$$

$v$ 차량속도[m/s], $\dot v$ 가속도[m/s²], $v_{\rm rel}$ 순방향 상대풍속[m/s], $\theta$ 경사각[rad], $m$ 실제 결합 질량[kg], $m_{\rm eff}$ 회전 관성을 포함한 등가질량[kg], $g$ 중력가속도[m/s²], $C_{\rm rr}$ 구름저항계수[-], $\rho$ 공기밀도[kg/m³], $C_d A$ 유효 항력면적[m²]. $F$ N, $P$ kW. 바람 방향을 1차원으로 단순화했고, 실제 공력은 트랙터와 트레일러 결합 형상에 대해 보정한다.

$$
P_{\rm draw}=\max(P_{\rm wheel},0)/\eta_{\rm drive}
$$
$$
P_{\rm regen}=\min\{\eta_{\rm regen}\max(-P_{\rm wheel},0),P_{\rm regen,max}(s,T),P_{\rm energy\,headroom}\}
$$
$$
P_{\rm net}=P_{\rm draw}+P_{\rm aux}+P_{\rm reefer,tractor}-P_{\rm regen}
$$
$$
E_{i\to j}=\int_{t_i}^{t_j} P_{\rm net}(t)\,dt/3600,\quad
E_j^-=E_i^+-E_{i\to j}
$$

$t$ 초; $P$ kW; $E$ kWh; $\eta$ 무차원 효율. $P_{\rm aux}$는 HVAC, 펌프, 열관리 등 배터리측 부하, $P_{\rm reefer,tractor}$는 트랙터 팩에서 실제로 공급되는 냉장·화물 보조 부하만 포함한다. $P_{\rm energy\,headroom}$은 서브스텝에 저장 가능한 회생 전력 상한. 예를 들어 단순 스텝에서 $(B-E)/\Delta h$ [kW], 동시 소비가 있다면 그 소비를 포함해 에너지 보존에 맞게 갱신한다. 제동 회생으로 SOC가 상승할 수 있지만 허용 전력을 넘는 잉여는 마찰 제동 등에 배정하고 에너지원으로 추가하지 않는다. 방전/모터 최대 전력·최대 등판력에 미달하면 속도 추종 실패로 표시하고 계획대로 도달했다고 처리하지 않는다.

충전 없는 도크/대기/휴식에도 시간 의존 보조부하를 소비시킨다. 트레일러의 독립 냉장 전원은 별도 원장으로 다룬다. 매 구간 내부 최저 SOC를 검사해야 한다. 오르막에서 reserve를 위반한 뒤 내리막 회생으로 복구되는 구간은 종점 SOC만 보아서는 타당하지 않다. 수식은 에너지 보존에 따른 권고이며, 실제 차종별 효율, 구름저항·항력·열관리·회생지도 수치: not found. 모델·기초 근거 https://doi.org/10.4271/2015-01-0973 ; https://www.nlr.gov/transportation/drive-cycle-tool ; 질량·온도·고도 영향 https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf .

### 2.2 빠른 배차 판정용 축약 모델과 기여도 분리

상세 주행 사이클 계산은 후보마다 반복하지 않고 (차종, 연결형상, 적재질량 구간, 도로, 속도 패턴, 경사, 기후, SOC 등) 키로 미리 계산한 에너지/최소 SOC 경계 테이블을 사용할 수 있다(제안). 거리가 $d$ km인 구간의 단순 예측식:

$$
\hat E_{ij}=d_{ij}\,c_\theta(m_{\rm tractor},m_{\rm trailer},m_{\rm load},z_{ij},T)
+P_{\rm dwell}\Delta h_{\rm dwell}+E_{\rm start}
$$

$c_\theta$: 이동 중 net kWh/km (정차 보조부하와 시동에너지를 빼고 보정한 경우에만 뒤 항을 더함); $z$: 속도·정차·경사 등 사이클 특징; $P_{\rm dwell}$ kW; $\Delta h$ h; $E_{\rm start}$ kWh. 0 km 대기에는 소비율을 나누지 말고 kWh/h를 사용한다. 평균 소비율만 쓰는 단순 모델보다 실제 계수의 보정이 필요하다. DriveCAT/FASTSim: https://www.nlr.gov/transportation/drive-cycle-tool ; https://natlabrockies.github.io/fastsim/ .

트랙터/트레일러/화물 기여의 식별을 위한 동일 속도·경사·기후의 대조 실험(제안):

$$
E_{\rm tractor}=F(T,0,0),\quad
\Delta E_{\rm trailer}=F(T,R,0)-F(T,0,0),\quad
\Delta E_{\rm freight}=F(T,R,L)-F(T,R,0)
$$

$F(T,R,L)$은 동일 조건에서 계산한 배터리 사용량[kWh], $T,R,L$은 각각 트랙터·트레일러·화물 구성. 합은 $F(T,R,L)$이다. 이것은 순서가 정해진 반사실적 분해로, 항력/열관리/효율 상호작용이 있어 독립적인 물리 실측 분해와 같지 않다. 실제 탈착 운전이 불가능하면 가상 대조임을 표시한다. 추가로 (i) 트랙터 공차, (ii) 빈 트레일러, (iii) 부분 적재, (iv) 가득 적재 동일 코스를 각각 시험하는 것을 권고한다. 이들 구성의 공개 동일 코스·동일 날씨·동일 팩 에너지 쌍 데이터: not found. 참조 https://doi.org/10.4271/2015-01-0973 ; https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf .

### 2.3 SOC 의존 충전: 상수 kW 대신 충전 수용곡선과 전력 제한

충전기 정격 kW는 항상 배터리로 들어가는 전력이 아니다. Montoya 등의 비선형 충전 문제와 ANL 실측이 이 차이를 뒷받침한다. https://doi.org/10.1016/j.trb.2017.02.004 ; https://www.osti.gov/biblio/2293478 .

정의: 포트 $c$, 차량 $v$, 시각 $t$. $P_{\rm DC}(t)$는 커넥터에서 차량으로 전달하는 DC 전력[kW]. $A_v(s,T,SOH,h)$는 차량이 DC 입력에서 수용 가능한 전력[kW]; $h$는 충전 이력/예열 상태 등 필요 조건. $P_{\rm alloc}$은 전력 분배기 DC 기준 할당량. $P_{\rm port}$ 포트 출력, $I_{\rm port}$ 최대 A, $V_v$ 팩 충전전압[V]. $x_{vc}(t)$는 점유 여부, $u_c(t)$는 사용 가능 여부(0/1). 점유하되 고장인 경우는 $x=1,u=0$이 가능하다.

$$
0\le P_{{\rm DC},vc}(t)\le x_{vc}(t)u_c(t)
\min\left\{P_{\rm port,c},V_v I_{\rm port,c}/1000,
A_v(s,T,SOH,h),P_{\rm alloc,vc}\right\}
$$

$$
P_{\rm store}=\eta_{\rm batt}(s,T,P)\,P_{\rm DC}-P_{\rm aux,ch,batt},\qquad
\frac{dE}{dt}=P_{\rm store}/3600
$$

여기서 $\eta_{\rm batt}$는 커넥터 DC부터 저장 에너지까지의 명시적 효율이며, 이미 차감된 충전 중 보조부하를 재차 차감하지 않도록 계측 경계를 고정한다. 충전기 계통효율을 $\eta_{\rm EVSE}$라 하면 AC 입력은 $P_{\rm DC}/\eta_{\rm EVSE}$에 EVSE 자체 보조전력을 더한다. 현장 AC 미터와 차량 DC 미터, 팩 에너지/SOC를 따로 보관한다. 데이터에 따라 direct pack power 관측값을 사용하여 효율항을 생략할 수도 있다. 전력 제한이 일정하고 $B$ 및 곡선 조건이 고정된 동안, $P_{\rm store}(s)>0$일 때:

$$
t_{\rm charge,h}(s_0,s_1)=
\int_{s_0}^{s_1}\frac{B}{P_{\rm store}(s)}\,ds
$$

$B$ kWh, $P$ kW, $t_{\rm charge,h}$ h. $E(s)$가 선형이 아니면 $B$ 대신 $dE/ds$를 넣는다. 고장·사이트 전력변동·온도/이력 변화 중에는 시간적분 또는 이벤트 단위 ODE로 풀어야 하고, 정격전력을 이용한 $(E_1-E_0)/P_{\max}$는 최선 조건의 하한일 뿐이다. 목표 SOC에서 P가 0이고 적분이 발산하면 목표는 해당 조건에서 도달불가 또는 타임아웃이다. 원문 근거 https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.1287/trsc.2021.1111 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf .

### 2.4 구간 선형 보간 및 수치 처리

최소 구현: 차량/BMS 펌웨어/온도 구간/시작 SOC/충전기 종류별로 (SOC, 수용 DC kW)의 관측 knots를 저장한다. 곡선은 반드시 단조 감소할 필요가 없다(ANL의 EV12에는 단계적으로 올라가는 구간도 있다: https://publications.anl.gov/anlpubs/2024/01/187073.pdf , EV12 profile). 고 SOC에서의 저전력 구간을 잘라내지 않는다.

각 구간 $[s_a,s_b]$에서 순저장 전력이 $P(s)=P_a+k(s-s_a)$, $k=(P_b-P_a)/(s_b-s_a)$ [kW per unit SOC], $P_a,P_b>0$인 경우:

$$
\Delta h=
\begin{cases}
B(s_b-s_a)/P_a & k=0,\\
(B/k)\ln(P_b/P_a) & k\ne0.
\end{cases}
$$

이 식은 위 적분의 해이며 실측의 경험계수는 아니다. 실제 power min 연산의 교차점에서 구간을 더 나눈다. 또는 SOC-충전누적시간의 구간선형 테이블을 저장하고 차분 $H(s_1)-H(s_0)$를 사용하되 전력제한/온도가 바뀌면 새 조건의 테이블에서 현재 SOC부터 재시작한다. 충전 완료 후 남은 서브스텝은 대기/이동 가능 여부에 따라 처리한다. 30초 = 1/120h라는 내부 틱에서 $\Delta E=P_{\rm store}/120$ kWh이나, 경계 통과·고장·회복 시각에 틱 내부를 분할한다. 불가능하면 소요시간을 안전 방향으로 ceil하며 절삭으로 트럭 시간 창을 부풀리지 않는다. 차종별 실제 곡선 원시 knots: not found(ANL 보고서는 그래프와 요약 제공).

### 2.5 실제 대형 EV 충전 시험에서 확인되는 차이

Sam Thurston, Landon Wells (2023), Argonne National Laboratory, EV Profile Capture: A Next-Gen Profiles Project Report, ANL/TAPS-24/1. 메타데이터 https://www.osti.gov/biblio/2293478 ; 원문 https://publications.anl.gov/anlpubs/2024/01/187073.pdf . 시험은 13개 EV(경량 11, 대형 2), 차량 및 EVSE 10 Hz 기록. 아래는 원문 Appendix EV12, EV13의 nominal preconditioned 값이며 차량은 익명이고 구체 GVWR는 not found.

| 항목 | EV12 (2019 HD) | EV13 (2021 HD) | 출처 |
|---|---:|---:|---|
| rated usable energy | 300–350 kWh | 300–350 kWh | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| rated max charge | 350–400 kW | 350–400 kW | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| 10–80% 시간 / 평균 DC / 에너지 | 82분 / 177 kW / 235 kWh | 69분 / 242 kW / 272 kWh | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| 10–100% 시간 / 평균 DC / 에너지 | 123분 / 150 kW / 303 kWh | 144분 / 150 kW / 347 kWh | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| 측정 피크 | 약 350 kW | 약 350 kW | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| 80–100% 시간(차분, 재계산) | 41분 | 75분 | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| 80–100% 평균(차분 에너지/시간, 재계산) | 68/(41/60)=99.5 kW | 75/(75/60)=60.0 kW | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |

보고서의 요약 에너지와 평균전력은 표시 정밀도·계측 구간 정의 때문에 정확히 일치하지 않을 수 있어 원문 표시값 그대로 기록했다. DC 계측 에너지와 팩 저장에너지는 동일시하지 않는다. 예를 들어 EV13을 피크 350 kW로 10–100% 전체를 단순 계산하면 347/350 h=59.5분 대 실제 144분이다(같은 원문 수치의 산술 예시, 효율 및 대기 추가 제외). EV12는 123분 대비 51.9분이다. 이는 차고지 포트 및 트럭 시간을 크게 과대 예측할 수 있는 구조적 이유다. EV12 cold preconditioned 기록은 10–80% 80분, 10–100% 114분으로 nominal보다 오히려 빠른 해당 시험 결과도 보인다. EV12/13 전체 온도별 배터리 실측 온도 및 cold soak 곡선은 표에서 X 또는 미제공: not found. 따라서 저온은 항상 특정 배수로 충전시간이 증가한다고 일반화하지 않는다. 출처 https://publications.anl.gov/anlpubs/2024/01/187073.pdf .

## 3. 공유 차고지 충전기의 대기열·사이트 전력·시간 제약

### 3.1 용량 및 예약 제약

Froger 등의 E-VRP-NL-C는 비선형 충전 및 충전소 용량을 함께 고려하는 명시적 선행 연구이다. https://doi.org/10.1287/trsc.2021.1111 . 아래는 차고지 전용 물류 시뮬레이터에 맞춘 이산/연속시간 혼합 설계안.

$$
\sum_v x_{vc}(t)\le1,\qquad
\sum_c x_{vc}(t)\le1,\qquad
x_{vc}(t)\le K_{vc}
$$

$K_{vc}\in\{0,1\}$는 커넥터·전압·물리 진입·안전 조건의 호환 여부. 공유 전력 모듈 $g$의 DC 합산 상한 $P_g$[kW], 사이트의 배경 부하 $P_{\rm base}$[kW], AC 인입 한도 $P_{\rm site}$[kW].

$$
\sum_{v,c\in g}P_{{\rm DC},vc}(t)\le P_g(t)
$$
$$
P_{\rm base}(t)+\sum_{v,c}\left(P_{{\rm DC},vc}(t)/\eta_{{\rm EVSE},c}+P_{{\rm aux},c}(t)\right)\le P_{\rm site}(t)
$$

EVSE 보조전력은 실제로 켜진 장치 기준으로 한 번만 더한다. 전력은 공유·동적 배분하되 커넥터 수를 가상의 무한 서버로 만들지 않는다. 실제 충전기/배터리 한계, 공용 공급 계통의 병목의 근거: https://publications.anl.gov/anlpubs/2024/01/187073.pdf ; https://doi.org/10.1038/s41560-021-00855-0 .

차량 $v$의 차고지 도착 $a_v$, 포트 할당/접속 시작 $b_v$, 전력 종료 $f_v$, 분리 완료 $r_v$, 예정 출발 $d_v^{\rm req}$, 실제 출발 $d_v$. 물리 점유 구간은 $[b_v,r_v)$이며 $f_v$까지로 단축하면 안 된다.

$$
a_v\le b_v\le f_v\le r_v,\qquad
r_v\le d_v,\qquad W_v=b_v-a_v
$$
$$
[b_v,r_v)\cap[b_w,r_w)=\varnothing\quad(v\ne w,\text{ 동일 포트})
$$

$W_v$[h 또는 s]는 충전 요청이 도착과 동시에 가능하다는 가정의 대기시간. 적재/검사 선행 시 큐 진입 $q_v\ge a_v$, $W_v=b_v-q_v$로 기록하고 차고지 체류 $d_v-a_v$와 분리한다. 예약은 계획이지 실제 사용 보장이 아니다. 실제 도착이 빨라지거나 늦어지면 달력을 재계산한다. 충전 완료 후 케이블 분리 인력, 차량 이동 시간, 도크와 공유하는 공간, 트레일러 탈착 대기 또한 자원으로 모델링한다. 근거 방향: https://doi.org/10.1287/trsc.2021.1111 ; https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf .

### 3.2 대기 규칙, 출발 목표와 경로 재검사

다음 정책은 실험할 후보이지 보편적 최적 정책이라고 주장하지 않는다. $R_v$는 현재 노드에서 다음 확보된 충전기까지 계획된 구간 에너지 최대 누적 소비, $\epsilon_v$는 불확실성 대비 여유[kWh]. 구간별 양·음의 순에너지와 중간 최소 SOC를 포함한다.

$$
R_v=\max_{0\le k\le n}\left(\sum_{j=1}^{k}E_j\right),\qquad
E_v^{\rm target}\ge E_{\rm res,v}+R_v+\epsilon_v
$$

정확한 시간 순서 및 회생 clipping으로 재생하는 것이 필요하며 단순 합은 고 SOC 회생 손실을 놓칠 수 있다. $E^{\rm target}>B_v$이면 현재 차량·경로·충전 위치 조합 불가. 확보된 충전기란 호환성·전력·도착시간·대기·고장을 포함한 실행 가능한 계획이 있는 충전 자원을 의미한다. 단순히 지도상 가까운 충전소라는 의미가 아니다.

충전 목표 달성 예상시간 $t_v^{\rm need}$[h]와 예정 출발까지 여유 $d^{\rm req}_v-t_{\rm now}$[h]에서 설정시간·출차준비시간 $h_{\rm setup,v}$[h]를 뺀 slack:

$$
\sigma_v=d^{\rm req}_v-t_{\rm now}-t_v^{\rm need}-h_{\rm setup,v}
$$

FCFS(선착순), earliest-deadline-first, 최소 slack, 생산 정지 회피가치 기반 우선순위를 동일 데이터로 비교한다. 예비 SOC를 어기는 정책은 점수와 무관하게 불합격. 음수 slack이면 계획된 출발을 맞출 수 없다는 경보이지 시간 단축 허가가 아니다. 배차기는 순위만 산출하지 말고 충전 슬롯/전력까지 가예약해 재생 검사를 거친다. 정책 우선순위 효과는 Froger 연구의 충전용량 제약 및 Borlaug 등의 전략 비교에서 동기를 얻었지만 위 slack 정책은 본 보고서 제안이다. https://doi.org/10.1287/trsc.2021.1111 ; https://data.nlr.gov/submissions/162 .

최소 실행 흐름:

~~~text
dispatch candidate -> snapshot/branch of route + charger calendars
 -> validate load, pickup precedence, time and driver
 -> project segment energy + internal min SOC and ETA
 -> schedule compatible charging session with real curve, queue, power and outages
 -> validate all remaining stops, deadlines, return/next safe depot, reserve
 -> atomically reserve route/vehicle/port or reject/replan
on stop-completion / late arrival / outage / repair / power cap change:
 -> update observed tractor SOC, freight, trailer, port occupancy
 -> recompute remaining route and all affected charger sessions
 -> if infeasible: shorten/reassign/delay or use verified alternative
 -> never silently lower reserve, fabricate charge, or double-book
~~~

재계산 시 다른 차량의 기존 예약도 영향을 받는 경우 모두 검사한다. 허용된 작업 중 충전 중단은 실제 분리/재접속 비용과 포트 점유를 반영한다. 오프라인 평가와 달리 온라인 운영은 미래 실제 고장 시각·미래 실제 도착시각을 미리 알 수 없으므로 관측 또는 예측 가능한 정보만 사용한다. 근거: https://doi.org/10.1287/trsc.2021.1111 ; https://doi.org/10.1287/trsc.2013.0490 .

## 4. 공개 관측값과 적용 한계

### 4.1 독일 실차: 지역 운송의 에너지 분포

Le Corguillé, Hacker, Göckeler, Mottschall, Dolinga (2025), Öko-Institut, ELV-LIVE 2nd report, July 2025. 원문 https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf ; 학회판 Le Corguillé, Hacker, Dolinga (2025), EVS38, Göteborg, https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks-operating-in-Germany.pdf . 보고서는 2023년–2025년 초 eActros 300/400 19대, 5개 파트너의 운송 자료. Table 4-1은 전체 차군의 단일 보편 소비율이 아닌 제한된 부분표본이다.

| 표 4-1 부분표본 | 값 | 조건 / 출처 |
|---|---:|---|
| 표본 수 | 211 | 11–18 t, 외기 19–21°C, 순고도차 절대값 200m 미만, TCU 없음 |
| 에너지율 평균 | 0.96 kWh/km | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| P25 / P50 / P75 | 0.66 / 0.74 / 0.92 kWh/km | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| 표준편차 | 0.75 kWh/km | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |

P25/P50/P75는 에너지율 관측치 기준이며 거리 가중 평균과 다르다. 0.96을 만재 대형 트랙터, 냉동화물, 한국의 혹서/혹한 조건으로 바로 이식하지 않는다. 표본의 원시 차량별·거리별 데이터 공개 다운로드: not found.

보고서 Eq. (2), Table 3-1 및 4-2에 따른 TCU 제외 OLS 모델:

$$
C=5.1304e^{-0.17u}-0.0132T+0.0183w+0.0015\Delta z+0.7091
$$

$C$ kWh/km, $u$ 평균속도 km/h, $T$ °C, $w$ 총 결합 중량 tonnes, $\Delta z$ 구간 순고도차 m. 표의 계수 단위 및 조건:

| 항 | 계수 | 95% 구간(원문 반올림) | 관측범위 / 단위 |
|---|---:|---:|---|
| 지수 앞 | 5.1304 | 4.981–5.280 | kWh/km |
| 지수 속도 상수 | 약 0.17 | not found | (km/h)^−1; 별도 fit |
| 온도 | −0.0132 | −0.015~−0.011 | −7~36°C; (kWh/km)/°C |
| 총 질량 | 0.0183 | 0.016–0.021 | 11–40 t; (kWh/km)/t |
| 고도차 | 0.0015 | 0.001–0.002 | −785~786m; (kWh/km)/m |
| 절편 | 0.7091 | 0.652–0.766 | kWh/km |

전체 표 출처: https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf (Table 3-1, Table 4-2 및 Eq.2). 5,431행, 속도 관측 0.02–90 km/h, 저자 권장 정확도가 상대적으로 나은 범위 20–90 km/h. 원문 Table 4-2의 R²=0.474, 본문은 0.463으로 불일치한다(둘 다 기록). 계수 CI는 모델 내 추정 불확실성이고 차량별 미래 구간 예측구간이 아니다. -10°C 차이는 모델에서 +0.132 kWh/km, +10 t는 +0.183 kWh/km(본 보고서 산술, 외삽 금지). 고도차 계수는 구간 길이와 상세 경사를 대신할 수 없고 구간을 잘게 나누면 결과가 달라질 수 있으므로 에너지 보존 모델의 직접 대체로 사용하지 않는다. 온도와 평균속도의 상관·시동효과 및 운행 유형 혼입, 계측 오류 가능성 때문에 보편 인과 계수로 취급하지 않는다. 같은 연구의 좁은 조건(TCU 여부 비교)에서 약 +0.092 kWh/km는 조건부 추정치이고 독립적인 냉장 kW 모델은 not found. 출처 위 원문 §3.1, §4.1.2, §4.1.5.

### 4.2 실제 운행·체류 패턴과 충전 가능성

| 독일 관측·분석(ELV-LIVE, 2025) | 단일 교대 | 2교대 | 근거 |
|---|---:|---:|---|
| 사용일 주행거리 평균 | 160 km/일 | 280 km/일 | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| 충전 이벤트 평균 | 1.4/일 | 4.1/일 | 같은 원문 https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| 평균 충전시간 합 | 9 h | 4 h (표준편차 약 2 h) | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| 야간 차고지 정차/비가동 | 14–18 h | 평균 7–8 h 비가동 | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |

출처 §4.2.1–4.2.3. 저자 자료는 운행 배치가 차량 특성에 맞춰 이미 선택된 초기 도입 사례이며, 전체 산업의 랜덤 표본이 아니다. 충전시간은 관측 누락 등 오차 가능성이 있고 보고서 내부 정차시간 대비 충전시간 서술과 단순 평균은 같은 표본/분모라는 보장이 없다. 따라서 P95 대기 및 포트 필요 수는 이 평균만으로 추정할 수 없다. 해당 분포 및 포트 단위 점유 시간표: not found.

### 4.3 미국 Class 8 차고지 자료에서 직접 계산한 운행일 분포

Borlaug, Muratori, Gilleran, Woody, Muston, Canada, Ingram, Gresham, McQueen (2021), Nature Energy 6, 673–682. https://doi.org/10.1038/s41560-021-00855-0 ; 데이터 https://data.nlr.gov/submissions/162 ; 공개 코드/운행일 CSV https://github.com/NatLabRockies/hdev-depot-charging-2021 . 원 논문의 분석 대상은 단거리 대형 트럭의 실운행 일정 기반 가상 전동화이며, 논문에서 원시 위치 기반 주행사이클은 공개하지 않는다고 명시한다. 본 조사에서 공개 저장소의 다음 CSV 전체를 읽어 직접 P10/P50/P90을 재계산했다. 따라서 실제 전기트럭의 SOC/에너지 실측 분포로 둔갑시키면 안 된다.

계산: veh_op_days.csv의 각 행이 차량-운행일 1개. vmt는 mile/day, time_off_shift_s/3600은 h/day, time_on_shift_s/3600도 h/day. N개를 오름차순 정렬하고 $i=(N-1)p$의 인덱스에서 선형 보간(p=0.1,0.5,0.9; 인덱스 0부터). 행 모두 네 수치 필드가 유효함을 확인했다. 아래는 소수 둘째자리 반올림.

| 운행 차군 | N(차량-운행일) | 일 거리 P10/P50/P90 (mile) | 비근무 합 P10/P50/P90 (h) | 근무 합 P10/P50/P90 (h) | CSV 출처 |
|---|---:|---|---|---|---|
| 1 음료 배송 | 76 | 47.62 / 75.44 / 106.79 | 12.88 / 14.19 / 16.51 | 7.49 / 9.81 / 11.12 | https://github.com/NatLabRockies/hdev-depot-charging-2021/blob/master/data/fleet-schedules/fleet1-beverage-delivery/veh_op_days.csv |
| 2 창고 배송 | 100 | 26.98 / 81.35 / 147.01 | 14.06 / 15.35 / 17.26 | 6.74 / 8.65 / 9.94 | https://github.com/NatLabRockies/hdev-depot-charging-2021/blob/master/data/fleet-schedules/fleet2-warehouse-delivery/veh_op_days.csv |
| 3 식품 배송 | 236 | 23.41 / 104.79 / 304.32 | 10.21 / 13.03 / 16.39 | 7.61 / 10.97 / 13.79 | https://github.com/NatLabRockies/hdev-depot-charging-2021/blob/master/data/fleet-schedules/fleet3-food-delivery/veh_op_days.csv |

검증 가능한 읽기 버전(blob SHA): fleet1 86eca6c967c303b4967070b252b5a2ddc4ca6d66, fleet2 40da94de4fb29cf27e511e0bca0f9399cc8c8738, fleet3 be43abf4122de4befa8d50bb980f08631b3e2bca. 저장소 URL 위와 같다.

재현 코드(제안; 위와 동일한 선형 보간):

~~~python
import pandas as pd
root = "https://raw.githubusercontent.com/NatLabRockies/hdev-depot-charging-2021/master/data/fleet-schedules/"
for fleet in ("fleet1-beverage-delivery", "fleet2-warehouse-delivery", "fleet3-food-delivery"):
    df = pd.read_csv(root + fleet + "/veh_op_days.csv")
    vals = df.assign(off_h=df.time_off_shift_s/3600, on_h=df.time_on_shift_s/3600)
    print(fleet, len(vals))
    print(vals[["vmt","off_h","on_h"]].quantile([.1,.5,.9], interpolation="linear"))
~~~

주의: off-shift 합은 이 자료의 운영 일정으로부터 유도된 충전 가능성의 대용치이지 실제 접속 가능 포트 또는 연속적인 체류구간의 확정치가 아니다. 각 CSV 내 P10/P90의 근무·비근무 값은 서로 다른 행일 수 있다. 독립 추출로 합 24시간을 위반하는 가상 차량일을 만들지 말고 행 또는 세부 일정 단위로 재생한다. veh_schedules.csv의 실제 예시 헤더는 veh_op_day_id,start_time,end_time,total_time_s,on_shift,vmt 이다. fleet1 day 1은 00:00:00–07:57:32 off, 07:57:32–19:24:55 on, 19:24:55–23:59:59 off로 기록되어 있다. 출처 https://github.com/NatLabRockies/hdev-depot-charging-2021/blob/master/data/fleet-schedules/fleet1-beverage-delivery/veh_schedules.csv . 자정 양단 구간을 별개 충전창으로 과대 계상하지 않도록 실제 연속 날짜/차량 관계를 확인한다. 원시 차량 ID·위치·충전기 점유·배터리 관측이 이 두 CSV에 없음: not found.

논문에서 연구 대상 운행 및 모형 조건에 대해 100kW 이하 충전으로 요구량 충족 가능성을 보고했으나, 모든 고장 상황이나 고빈도 교대 운행의 충분조건은 아니다. https://doi.org/10.1038/s41560-021-00855-0 .

### 4.4 전국 통계와 관측의 구별

Bruchon, Borlaug, Liu, Jonas, Sun, Le, Wood (2024), NREL/TP-5400-88241, February 2024. 원문 미러 https://docs.nlr.gov/docs/fy24osti/88241.pdf ; 자료 https://data.nlr.gov/submissions/231 . 사용자 제공 보고서 URL https://www.nlr.gov/docs/fy24osti/88241.pdf 은 열기 실패했으나 공식 docs.nlr.gov 미러에서 원문 확인.

미국 트럭 부문은 2022년 Geotab 자료를 지역/차량 총중량 등급/운행 스타일/요일로 구분하여 전국화했다. 차량이 운행한 날만 대상으로 P10–P90 거리 및 domicile 체류를 제공한다. domicile은 분석기간 가장 오래 주차한 위치이고 차고지 체류 합은 연속 충전창과 다르다. 실제 차량별 domicile 체류 백분위는 Geotab API에서 바로 반환하지 않으므로 보고서 §2.1.3은 다음과 같은 추정식을 사용한다.

$$
f_{\rm dom}=\frac{T_{\rm dom}}{T_{\rm dom}+T_{\rm nondom}},\qquad
D_{p,\rm fixed}=(24-H_{{\rm drive},100-p})f_{\rm dom}
$$

$T_{\rm dom}$, $T_{\rm nondom}$은 그룹의 총 체류 h, $f$ 무차원, $H$는 해당 주행시간 백분위 h/day, $D$는 domicile 추정 체류 h/day. 저자들은 그룹 내 변동을 반영하는 조정 버전도 제시한다. Figure 9/10/11과 §3.1에서 Door-to-Door/Local의 전형적 중앙값은 60–80 mile/운행일, Hub-and-Spoke Classes 6–8 중앙값 95–115 mile/운행일로 보고한다. Regional/Long Distance의 체류시간은 상대적으로 짧다. 정규화된 충전부하 곡선은 체류 동안 균등하게 배치한 가정에 따른 모델 값이며 실제 충전기 SOC 곡선은 아니다. 상하위 꼬리는 모형화하지 않았다. 출처 https://docs.nlr.gov/docs/fy24osti/88241.pdf (pp. 9–11, 23–26, 32). XLSX 개별 셀 다운로드는 리디렉션 오류로 이번 조사에서 확인하지 못함; 정확한 등급별 domicile P10/P50/P90 셀 수치: not found. 대체로 위 3개 차군의 공개 CSV에서 재계산한 분포를 초기 시간검증에 사용한다.

### 4.5 이전 가능성 및 반증 대상

| 이전 대상 | 이전하면 안 되는 값 / 필요한 조치 | 근거 |
|---|---|---|
| 소형 배송차 → 대형 트랙터 | 총 질량, 구동계·항력·회생능력·배터리별 곡선 분리; 주행사이클 형상만 조건부 공유 | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://doi.org/10.4271/2015-01-0973 |
| 독일 eActros → 미국 Class 8 또는 한국/일본 | 0.96 kWh/km나 회귀계수는 초기 prior에 한정; 현지 운행·중량·기후·장비로 재보정 | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf |
| 외기온도 → 팩온도 | 동일 변수 아님; 예열/냉각/주차 이력 및 BMS 허용전력을 따로 계측 | https://www.osti.gov/biblio/2293478 |
| 동일 모델 내 배터리 팩 변경/노화 | 가용 용량, 곡선, 전류/전압 제한, 펌웨어 별도 버전 | https://publications.anl.gov/anlpubs/2024/01/187073.pdf |
| 미국 전국 통계 → 특정 공장 | 현지 교대/도크·방문 순서·차량일 상관 및 계절 검증; P10–90 밖 꼬리 별도 시험 | https://docs.nlr.gov/docs/fy24osti/88241.pdf |
| 공개 충전소 uptime → 사설 차고지 | 장애 시점·지속·동시고장과 물리 점유 로그가 필요; 동일 uptime 비율의 다른 장애패턴 시험 | https://www.energy.ca.gov/sites/default/files/2025-12/CEC-600-2025-044.pdf |

## 5. 공개 자료와 검증 가능한 접근경로

| 자료 / 저자·기관·연도 | 공개 접근 및 내용 | 용도 / 한계 |
|---|---|---|
| Fleet DNA, NLR, 조회 2026-11-28 | https://www.nlr.gov/transportation/fleettest-fleet-dna | 미국 차량 실운행 요약. 웹 표시: Class 3–6 delivery vans 94대/974일, Class 3–7 delivery trucks 36대/553일, Class 7–8 tractors 70대/1,150일. 원시 위치/SOC/포트 점유를 보장하지 않음. |
| DriveCAT, NLR | https://www.nlr.gov/transportation/drive-cycle-tool | 표준/실운행 기반 고해상도 사이클 다운로드. 속도-시간, 거리 및 주행 특성. 특정 공장 실제 트럭일 충전기 연결 로그가 아님. |
| FleetREDI/Livewire, NLR/DOE | https://livewire.energy.gov/ds/fleetredi/fleetredi-summaries | Fleet DNA 차량-운행일 요약 링크. 이번 접근에서 상세 UI/원시 파일 열람 실패. |
| Bruchon et al., 2024, NREL 보고서/데이터 #231 | https://data.nlr.gov/submissions/231 ; https://docs.nlr.gov/docs/fy24osti/88241.pdf | MHDV_Operations_Summaries.xlsx(카탈로그 103KB); 전국화된 주행거리·추정 domicile 체류·모형 충전부하. XLSX 셀 직접 확인 실패. |
| Borlaug et al., 2021, Nature Energy / 데이터 #162 | https://data.nlr.gov/submissions/162 ; https://doi.org/10.1038/s41560-021-00855-0 | 3개 업종, 10/50/100대, 3가지 충전전략, 3가지 날짜형(평균/최소/피크), 81개 15분 부하 프로파일. 모델 출력이며 실제 포트 가용성 기준 아님. |
| Borlaug et al., 공개 저장소 | https://github.com/NatLabRockies/hdev-depot-charging-2021 | 차량-운행일 요약 및 on/off-shift interval CSV 실제 열람·재계산 가능. 코드/자료 재생용. |
| Öko-Institut ELV-LIVE 2025 | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf | 독일 실측 소비/교대/충전활동의 분포 및 제약. 원시 개별 차량 시계열 공개 파일: not found. |
| DOE EVs@Scale, ANL, 2023 | https://www.osti.gov/biblio/2293478 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf | EV12/13 대형 차량의 실측 충전 프로파일/요약. 차량·온도·충전기별 보정용. 원시 10Hz 공개 다운로드: not found. |
| NACFE Run on Less – Electric DEPOT, 2023 시연 | https://nacfe.org/research/run-on-less/run-on-less-electric-depot/ | 10개 차고지 850대 중 294 BEV, 139개 충전기, 18일 관측 행사. Geotab SOC·주행거리·회생 지표 수집. 데이터 다운로드 안내 있으나 무료 계정 로그인 필요; 원시파일 직접 검증 못함. |
| CALSTART MHDV EV Deployment Data Collection | https://calstart.org/projects/medium-heavy-duty-ev-deployment-data/ | DOE 지원 차종/주행거리/운행시간/온도별 효율 요약 대시보드. 원시 충전기 연결/고장 및 화물 조인 자료: not found. |
| FASTSim, Brooker et al. 2015, SAE | https://doi.org/10.4271/2015-01-0973 ; https://natlabrockies.github.io/fastsim/ | 공개 구동계 모형/사이클 재생. 독립 실측이 아닌 모델 비교값과 구별. |

### 5.1 DriveCAT에서 바로 확보할 비교 사이클

웹의 공식 표에서 발췌(조회일 상동). 거리 mile, 시간 min, 평균속도 mph, stops는 사이클에 대한 개수다. 에너지 값은 차종을 입력해 산출하거나 별도 측정해야 한다.

| 사이클 | 시간 min | 거리 mile | 평균속도 mph | stops | 출처 |
|---|---:|---:|---:|---:|---|
| Port Drayage Creep Queue | 22.18 | 0.26 | 0.70 | 6 | https://www.nlr.gov/transportation/drive-cycle-tool |
| Port Drayage Near Dock | 21.03 | 1.17 | 3.34 | 5 | https://www.nlr.gov/transportation/drive-cycle-tool |
| Port Drayage Local | 23.95 | 7.12 | 17.85 | 9 | https://www.nlr.gov/transportation/drive-cycle-tool |
| Port Drayage Metro Highway | 52.83 | 26.66 | 30.28 | 7 | https://www.nlr.gov/transportation/drive-cycle-tool |
| Parcel Delivery Truck Baltimore | 64.23 | 20.46 | 19.11 | 41 | https://www.nlr.gov/transportation/drive-cycle-tool |
| Class 6 Electric Vehicle | 61.63 | 16.09 | 15.66 | 26 | https://www.nlr.gov/transportation/drive-cycle-tool |
| HHDDT Cruise | 34.73 | 23.07 | 39.86 | 6 | https://www.nlr.gov/transportation/drive-cycle-tool |

권고: 저속 도크 대기, 단거리 공장 셔틀, 고속도로를 분리한 뒤 동일 사이클·다른 적재에서 에너지 민감도를 비교한다. 고해상도 원본에서 가감속·회생을 계산한 후 30초 단위 누적에너지를 집계한다. 30초 평균속도로 원본을 먼저 다운샘플하면 가감속·제동을 잃을 수 있다. 이번 조사에서는 사이클 다운로드 인터페이스와 표를 확인했으며 실제 FASTSim 실행/차량 파라미터 검증은 하지 않았다.

## 6. 고장 주입 및 held-out 재생 — 거짓 타당성의 반증

### 6.1 장애는 평균 가용률이 아니라 시간 구간

California Energy Commission (2025), WattEV, The 21st Century Truck Stop, Final Project Report, CEC-600-2025-044, Chapter 8, pp.27–28: https://www.energy.ca.gov/sites/default/files/2025-12/CEC-600-2025-044.pdf . 이 대형차 공용 충전시설의 보고된 운영 개시 이후 평균 uptime은 약 89%, 제어보드·케이블/커넥터 고장 등이 주된 원인. 이 수치는 특정 시설의 보고값이며 사설 자동차 부품공장 차고지의 고장 확률이나 MTTR을 정하는 데이터가 아니다. 차량 접속에 실패하거나 전력 공급이 중단되는 별도 장애 유형을 둔다. 고장/수리 시각의 원시 로그, 차고지 별 MTBF·MTTR 분포, 포트간 동시고장 상관: not found.

제안 지표:

$$
A_{\rm port}=\frac{\int_0^H\sum_c u_c(t)\,dt}{N_{\rm port}H}
$$

분모는 관측 기간 전체의 설치 포트 시간(계획정지 포함 여부를 사전 선언). $U_{\rm occ}=\int\sum_{vc}x_{vc}(t)dt/(N_{\rm port}H)$는 물리 점유율, $U_{\rm power}=\int\sum_c1[\sum_vP_{vc}>0]dt/(N_{\rm port}H)$는 전력 공급시간 비율. $A$는 점유 가능 여부·충전성공률과 같은 지표가 아니다. 고장으로 중단된 채 꽂혀 있는 차량을 가용 차량으로 돌려놓지 않는다.

### 6.2 재생 및 독립성

다음은 실제 검증 절차 제안. 공개 운영일 자료의 한계는 §4–5 참조.

1. 데이터의 해시, 차량 클래스/차종, 운행일 또는 운행 차군, 기후·배터리 상태, 측정 경계와 결측 플래그를 등록. 훈련/보정·validation·held-out을 차량/차고지/시간 블록 수준에서 나눈다. 동일 차량일에서 만든 여러 구간을 무작위로 나눠 양쪽에 넣는 것은 금지. 공개 CSV는 지속 VIN을 노출하지 않으므로 보수적으로 fleet 하나 전체를 hold-out하는 leave-one-fleet-out을 기본 실험으로 하고 실제 차량별 분리를 했다고 주장하지 않는다.
2. DriveCAT에서 보정하지 않은 사이클을 별도로 선정해 상세 엔진과 축약 엔진의 적분 에너지·중간 최소 SOC를 비교한다. 동일 차량 실측 에너지가 없으면 이는 수치/모델 검증이지 실측 validation이 아니다. 독일 자료의 외기·질량 조건과 ANL의 익명 HD 충전 프로파일은 각각 독립적인 에너지/충전 단위 검증 근거로 쓰고 서로 같은 차량으로 조인하지 않는다.
3. 공개 veh_schedules.csv의 on/off-shift 구간을 날짜별 재생하고, on-shift를 경로/정차 세그먼트로 분해할 때는 DriveCAT 또는 프로젝트 자체 실측을 이용한다. 정차별 세부 구성은 synthetic이라고 표기한다. 시간표상 off-shift를 전부 포트 연결로 만들지 않는다. 데이터 원문: https://github.com/NatLabRockies/hdev-depot-charging-2021 ; https://www.nlr.gov/transportation/drive-cycle-tool .
4. 실제 관측 가능 정보로 계획을 생성하고 별도 독립 replay checker가 실현 상태를 검증한다. 고장과 교통, 도착지연, 하역시간 변동은 시드별 공통 외생 이벤트로 공급한다. 이벤트 난수는 정책의 호출 순서가 아닌 차량/운행일/사건 ID에 귀속하는 것을 권고한다.
5. 고장 시나리오: 정상, 포트 하나 불능, 충전 진행 중 불능(재접속과 분리시간 포함), 공용 전력모듈의 동시 저감, 전체 차고지 정전, 복구 후 피크 대기, 늦은 도착+고장. 장애 시작은 출차 마감 인근과 비혼잡 시간으로 대비시킨다. 동일 uptime이어도 시간적 위치/연속 고장이 달라지는 경우를 비교한다. 실측 고장 분포가 없으므로 범위·지속시간은 명시적 synthetic sensitivity이며 근거 있는 실제 확률이라고 주장하지 않는다.
6. 기준 팔: A 상수 정격 충전+무한 포트(음성 대조), B 비선형+무한 포트, C 비선형+유한 포트, D C+사이트 전력/실제 ETA/고장/재배차. A→B, B→C, C→D의 기여를 분리하고 각 후보를 동일 held-out 사건열로 독립 검증한다. 이 팔들은 제안이며 수치 실험 결과 not found.

충전 연구 배경: https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.1287/trsc.2021.1111 ; https://doi.org/10.1038/s41560-021-00855-0 . 장애 현장 근거: https://www.energy.ca.gov/sites/default/files/2025-12/CEC-600-2025-044.pdf .

### 6.3 판정 지표와 분모

아래는 본 프로젝트의 사전등록 판정 계약 권고(외부 논문에 나오는 기준값이 아님). 보존/물리/시간 제약 위반은 경제 성과보다 우선한다. $H$는 모의실험 시간[h], $N$ 차량수. 관측 단위를 명시한다.

| 지표 | 정의 및 단위 | 판정/의미 |
|---|---|---|
| 최소 SOC 마진 | $\min_{v,t}(s_v(t)-s_{\rm res,v}(t))$ (SOC fraction; ×100이면 pp) | 음수이면 해당 실행계획 기각, 수치 허용오차 별도 선언 |
| reserve 위반 비율 | 위반 차량-운행일 / 계획된 전체 차량-운행일; 취소/실패 별도 보고 | 출발 자체를 안 한 정책의 착시 방지, 허위 타당성 count 별도 |
| 거짓 타당성 | 계획상 feasible이지만 replay에서 hard 위반한 후보 수 / 계획상 feasible 후보 수 | 분모 0이면 NA, 통과 아님 |
| 에너지 원장 오차 | $E_H-E_0-\sum E_{\rm store,in}+\sum E_{\rm net,out}$ [kWh] | 전 차량 및 원장 경계별 보존; 회생 및 충전 aux 중복 금지 |
| 에너지 오차 | $\mathrm{MAE}_E=\sum|\hat E_j-E_j|/n$ [kWh/구간], $\mathrm{Bias}_E=\sum(\hat E_j-E_j)/n$ | 계측 구간에 대해서만 계산, 0 km를 에너지율 분모에 넣지 않음 |
| 에너지율(이동) | $\sum_j E_j/\sum_j d_j$ [kWh/km] | 거리 가중, 포함하는 aux/정차 경계 선언. 전체 0 km는 NA |
| 충전시간 오차 | $\sum|\hat T_j-T_j|/n$ [min/session] | 접속시간과 실제 전력공급시간 분리 |
| 충전 대기 | 평균, P50/P90/P95 of $b_v-q_v$ [min/request] | 완료 요청 외에 미처리 요청 개수와 관측기간 끝까지 누적 대기 별도 |
| 출발 실패율 | 실제 출발이 예정 시각 초과 또는 미출발인 요청 수 / 해당 horizon 내 예정 출발 수 | 누락/취소를 분모에서 제외하지 않음 |
| 사이트 전력 | 최대 AC kW, $\int P_{\rm AC}dt$ [kWh] | 공유 그룹/사이트 상한 위반 0 |
| 포트 초과예약 | 동일 포트 중복 점유시간 합 [port-h] | 0 |
| 물류 KPI | due가 기간 내인 작지 중 정시 마감 수 / 기간 내 due 작지 수 | 프로젝트 내부 정의. 미완료 포함. 비용 장부와 별개로 제시 |

실제 'available truck-hours'의 정의를 미리 고정한다. 동일한 요청/경로 집합을 평가하는 경우 $I_v^{ready}(t)=1$은 트랙터·운전자·필요 트레일러가 사용 가능하고, 다른 주행/도크/충전/정비에 묶여 있지 않고, 지정된 다음 작업의 reserve/시간/충전 계획을 만족하여 지금 출발 가능한 상태다. 준비에 필요한 분리·연결 시간을 반영한다. 임의의 매우 짧은 작업 하나가 가능하다고 모든 배차에 가용으로 간주하지 않는다. 운행 중 차량의 생산적 시간은 별도 계정으로 기록한다.

$$
H_{\rm ready}=\sum_{v=1}^N\int_0^H I_v^{ready}(t)\,dt,\quad
f_{\rm ready}=H_{\rm ready}/(NH)
$$
$$
\Delta H_{\rm optimistic}=\hat H_{\rm ready}-H_{\rm ready,replay},\quad
r_{\rm optimistic}=\frac{\hat H_{\rm ready}-H_{\rm ready,replay}}{H_{\rm ready,replay}}
$$

시간 단위 h, 결과 vehicle-h. 상대 지표에서 분모 0이면 NA 및 절대오차 병기. 실측 재생값이 아닌 synthetic replay는 별도 라벨. 주행/생산적 서비스/큐/접속충전/분리대기/정비/법정휴식/배차준비/비가용 등 겹치지 않는 주 상태를 정의해 각 트랙터의 합이 H가 되도록 하고 병행작업은 보조 플래그로 기록한다. 트레일러 사용시간을 트랙터 시간에 더하지 않는다.

**반증 규칙**: 임의의 hard 위반 한 건이면 그 계획을 기각한다. 차량시간은 측정오차 허용한계 $\delta_H$를 의사결정 용도에 맞춰 사전에 정하고 paired day/seed 차이의 단측 상한이 허용한계를 넘으면 가용시간 예측을 인증하지 않는다. 관측된 명백한 과대예측은 해당 사례를 반증한다. 표본 부족으로 상한을 넘는 것과 통계적으로 과대 편향이 확립된 것은 구분한다. 보편적인 $\delta_H$, MAE 허용치, 프로젝트에서 사용할 reserve 실측 기준: not found. 기준은 사용자가 검증 목적에 맞춰 확정해야 한다. 근거 방향: https://doi.org/10.1287/trsc.2021.1111 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf .

통계 제안: 같은 외생 사건/초기 에너지/차량일을 가진 팔 간 짝 차이를 $D_r=M_{r,\rm new}-M_{r,\rm base}$, $\bar D=\sum D_r/n$으로 보고, 독립 시드의 분산을 이용해 구간을 계산하거나 차량/차고지/일 블록 부트스트랩을 사용한다. 틱 수를 독립 표본수로 사용하지 않는다. 기존 프로젝트의 동일 시드 비교는 내부 입력이다.

### 6.4 결정적 합성 반례(재현 가능한 정답지)

아래 숫자는 실차 데이터가 아닌 **의도적으로 지정한 합성 테스트 상수**이다. 목적은 소프트웨어가 보존과 용량 제약을 위반하는 계획을 기각하는지 검증하는 것. 동기 문헌: https://doi.org/10.1016/j.trb.2017.02.004 ; https://doi.org/10.1287/trsc.2021.1111 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf .

T1 비선형 충전과 공유 포트: 두 트랙터 A/B, 가용 용량 300kWh, 도착 SOC 60%, 목표 90%, 예비 10%, 동일 시각 0에 도착. 포트 한 개(설정/분리시간 0이라는 테스트 단순화), 순저장 전력 60–80%에서 150kW, 80–90%에서 50kW. 차량당 요구량 90kWh = 60+30, 시간 60/150+30/50=1h. 상수 150kW 모델은 0.6h로 착각한다. 두 차량 모두 1.5h에 출발 요구.

| 모델/상황 | A 완료 h | B 완료 h | 결과 |
|---|---:|---:|---|
| 상수 150kW + 단일 포트 | 0.6 | 1.2 | 둘 다 가능이라는 거짓 결론 |
| 비선형 + 무한 포트 | 1.0 | 1.0 | 둘 다 가능이라는 거짓 결론 |
| 비선형 + 단일 포트 | 1.0 | 2.0 | 한 대 출발 실패 |
| 비선형 + 단일 포트, 0.5–1.0h 전력 완전 중단, A 접속 유지 | 1.5 | 2.5 | 한 대 지연, A 중단 시간에 타 차량 충전 금지 |

마지막 행은 고장 복구 시 기존 조건 그대로 충전 재개, 손실/재접속시간 없음 가정. 30초 틱에서는 각각 1h=120틱, 1.5h=180틱, 2h=240틱. 독립 이벤트 replay에서 정확히 맞아야 한다. 예컨대 0–1.5h에 충전 완료 이후부터만 '다음 출발 가능'으로 정의하면 상수 단일 포트의 가용시간 0.9+0.3=1.2 truck-h, 실제 비선형 단일 포트 0.5+0=0.5 truck-h, 과대예측 0.7 truck-h; 두 대 모두 이 시간 동안 별도 출발/서비스가 없다는 시험 가정이다.

T2 중간 reserve: 300kWh, reserve 30kWh, 출발 60kWh, 연속 구간의 net 소비 +35kWh 후 회생 −20kWh. 중간 25kWh<30kWh, 종점 45kWh≥30kWh. 종점만 보는 모델의 통과를 반증.

T3 정차 후 적재: 트레일러 payload 한도 10t, 현재 8t, 정차에서 4t 인수, 이후 별도 정차 5t 인도. 최종 7t라도 중간 12t이므로 기각. 같은 정차에서 먼저 5t 인도 가능하고 실제 작업순서를 그렇게 배치하면 7t으로 허용될 수 있으나 다른 축하중/기하/시간/선행 제약까지 확인한다.

T4 전력 공유: 호환 포트 2개, 각 정격 DC 150kW, 공용 DC 모듈 한도 150kW. 두 차량 각각 필요 75kWh, 효율 1, 수용전력 150kW, 보조부하 0(시험). 두 대를 0.5h 동시 완료시키면 150kWh를 75kWh 공급가능 시간에 채우는 에너지 위반. 75kW씩 배분하면 각 1h. 포트 수만 검증하는 모델 반증.

T5 도착과 고장: 미래 충전 예약 슬롯이 10:00–11:00이고 실제 도착이 10:30, 필요 충전시간 1h라면 11:00 출발 불가. 10:45 고장, 11:15 복구라면 기존 1h 충전의 완료는 12:00(중단 전 15분, 복구 후 45분, 설정시간 0). 늦은 ETA를 갱신하지 않은 모델 기각.

T6 트랙터 교체: 트랙터 A가 20% SOC, 트랙터 B가 80% SOC인 상태에서 동일 화물 트레일러를 B로 넘긴다. SOC는 트랙터 B 배터리에서 읽고 A의 SOC를 트레일러 또는 화물에 복사하지 않는다. A가 충전기로 이동 중이면 별도 위치·점유 사건. 양쪽의 운전자/연결 시간까지 검증.

T7 경계: horizon 끝 직전 충전 요청 또는 작지 미완료 시, 남은 SOC·충전량·점유·미완료 목록을 저장한다. 종료점 이후의 충전이나 트럭시간을 당기지 않는다. 서로 다른 정책의 종료 SOC가 다를 경우, 종료 에너지 kWh와 정책 비교용 잔존가치/차기 운행 의무를 별도 표시한다(가치 산정 방식은 사용자 판정 필요).

## 7. TAKT 구현 순서와 연구 라이브러리 산출 계약

제안(기존 코드 및 실측 장비를 검토한 구현 완료 판정 아님). 출처 방향은 마지막 매핑 표에 정리한다.

| 단계 | 구현 | 합격 증거 |
|---|---|---|
| P0 상태/계측 | tractor/trailer/freight/stop/port/pack ID, 에너지와 시간 원장, 틱 내부 경계 | 저장/복원 결과 동일, 적재량·에너지·vehicle-hours 보존 |
| P1 에너지 | DriveCAT 고해상도 입력, FASTSim 또는 축약 모델 lookup, 온도/질량/경사/대기 | held-out 사이클 에너지와 최저 SOC 비교; 실측 부재 시 모델 검증만 |
| P2 충전 | SOC-dependent knots, 효율경계, 포트/모듈/사이트 제한, 시작/종료/분리 | ANL의 측정 충전시간 및 구간 평균과 대조, T1/T4 통과 |
| P3 연동 | 시간창·적재·reserve·충전 예약 달력, ETA 지연 및 정차 이후 재판정 | T2/T3/T5/T6, false-feasible=0(결정적 시험) |
| P4 장애/운행일 | 현장/합성 outage, 공유 자원, 재배차, 3개 차군 held-out 재생 | 차량시간 과대예측·미출발·큐·정시율 paired 평가 |
| P5 현지 검증 | 현지 차량별 SOC/전력/트레일러/화물/충전기 이벤트 결합 | 외부값 전이 오차, hold-out 실제 운행일, 사용자 사전 허용계약 |

라이브러리 케이스별 필수 메타데이터: evidence_id, source_url, authors/year/venue, source_file/hash/version, acquisition_date, measured/simulated/synthetic 라벨, vehicle class, vehicle/trailer config, battery usable energy and mapping, climate, payload/duty cycle, measurement boundary, time resolution, denominator, missingness, train/holdout partition, tolerance_contract, expected invariants, result. 출처가 없는 계수는 unknown 또는 not found로 보관하고 편의를 위해 상수값을 자동 채택하지 않는다. 모델에 제공된 시드 및 재생 명령까지 동결하는 것이 권고다.

프로젝트 비용 원장은 주행 비용, 충전전력량(AC측), 충전대기/운전/도크 등 실제 자원 사용시간을 구분한다. 동일한 트럭 비용을 이미 시간 기반으로 누적한다면 큐 시간에 임의로 두 번 가산하지 않는다. 물류 정시율·정지비용 비교와 reserve 판정은 독립이다. 프로젝트의 지각비용이 마감시점만 기록되는 현재 내부 가정으로는 미완료 작업 누락 위험도 있어 horizon 경계 미완료·잔존 SOC 기록을 함께 검토한다. 내부 프로젝트 브리프에 따른 제안(공개 URL: not found).

## 8. 문헌 검증 기록, 미확인 항목 및 채택 판단

| 확인 상태 | 출처 및 설명 |
|---|---|
| 사용자 시드 3개 | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://data.nlr.gov/submissions/231 모두 열어 확인. #231 XLSX 직접 읽기는 실패; 방법론은 https://docs.nlr.gov/docs/fy24osti/88241.pdf 원문으로 확인. |
| 2017 비선형 E-VRP 논문 | Montoya, Guéret, Mendoza, Villegas, Transportation Research Part B 103:87–110. https://doi.org/10.1016/j.trb.2017.02.004 ; https://www.sciencedirect.com/science/article/pii/S0191261516304556 . 검색 색인에서 출판사 초록/하이라이트 확인, 출판사 직접 열기는 403. 전체 논문 직접 열람: not found. |
| 2022 충전소 용량 E-VRP | Froger, Jabali, Mendoza, Laporte, Transportation Science 56(2):460–482. https://doi.org/10.1287/trsc.2021.1111 . 출판사 초록 직접 확인. 전체 출판 PDF는 초록으로 리디렉션되어 본문 전체 확인: not found. |
| 2014 시간창 E-VRP | Schneider, Stenger, Goeke, Transportation Science 48(4):500–520. https://doi.org/10.1287/trsc.2013.0490 . 출판사 초록 확인. |
| 실제 충전 실험 | Thurston, Wells, 2023, ANL/TAPS-24/1, https://publications.anl.gov/anlpubs/2024/01/187073.pdf ; https://www.osti.gov/biblio/2293478 . 보고서 본문 및 appendix EV12/13 텍스트/표 확인, 해당 페이지 이미지 렌더 일부 실패. |
| 실제 독일 운송 | Le Corguillé et al., 2025, ELV-LIVE 2nd report, https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf . 원문 및 Table 4-2/충전 패턴 페이지 이미지 대조. |
| 미국 차고지 일정 | Borlaug et al., 2021, Nature Energy, https://doi.org/10.1038/s41560-021-00855-0 ; https://github.com/NatLabRockies/hdev-depot-charging-2021 . 논문 초록 및 공개 데이터/코드 가용성, 3개 차량일 CSV 직접 확인 및 재계산. |
| not found | 동일 차량의 실제 SOC, 연결 트레일러/화물 중량, 정차별 속도/경사, 팩 온도, 포트 전력 및 오류·고장 구간, 출발시간을 연결한 공개 통합 데이터. 각 판의 직접 실측 모델 계수·reserve·battery aging 지도, 차고지별 고장 복구 분포. 위 자료는 대체 증거이지 동일 통합 자료가 아니다. |
| 본 조사에서 미실행 | DriveCAT 원시 파일 전부의 다운로드 및 FASTSim 실행, 실제 TAKT 코드 변경 또는 held-out 시뮬레이션, NACFE 계정 다운로드, 전체 논문 원문 일부 접근 제한. 따라서 정확도나 개선효과 실험 결과 not found. |

채택 판정: 비선형 충전곡선 및 유한 공유 자원은 구조적으로 채택 권고. 차종별 수치 파라미터는 조건부, 현지 실측으로 확정 전까지 미검증. 보편적인 최적 충전 정책·정시율 개선률·포트 필요 대수·안전 SOC 수치는 not found. 세 차군의 CSV 재계산은 초기 시간창 검증 자료로 채택 가능하되 EV 실측으로 승격하지 않는다.

## 9. 최종 권고–근거 URL 매핑

| ID | 권고 | 근거 URL(전문) | 판정/제약 |
|---|---|---|---|
| X031-R01 | 가용 용량·SOC 좌표·예비량·팩 전력 제약을 분리 | https://publications.anl.gov/anlpubs/2024/01/187073.pdf ; https://www.osti.gov/biblio/2293478 | 원리 채택, 차종별 수치 미검증 |
| X031-R02 | 트랙터/트레일러/화물 분리, 매 정차 후 실제 적재·축/시간창 재판정 | https://doi.org/10.1287/trsc.2013.0490 ; https://transport.ec.europa.eu/transport-modes/road/weights-and-dimensions_en | 설계 채택, 현지 규제/형상 입력 |
| X031-R03 | 주행사이클의 에너지 보존, 구간 중 최소 SOC·회생·보조부하 검증 | https://doi.org/10.4271/2015-01-0973 ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://natlabrockies.github.io/fastsim/ | 원리 채택, 차량 효율지도 보정 |
| X031-R04 | SOC-전력 곡선 적분 및 차량/온도/충전기별 곡선 버전 | https://doi.org/10.1016/j.trb.2017.02.004 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf | 채택, 상수 피크 충전율 기각 |
| X031-R05 | 충전 포트 점유 및 사이트/공유 모듈 전력을 별도 제약 | https://doi.org/10.1287/trsc.2021.1111 ; https://doi.org/10.1038/s41560-021-00855-0 | 구조 채택 |
| X031-R06 | 실제 도착·충전 목표·정차 후 잔여 경로의 동시 재배차 | https://doi.org/10.1287/trsc.2013.0490 ; https://doi.org/10.1287/trsc.2021.1111 | 정책별 성과는 검증 대상 |
| X031-R07 | 온도/총질량/운행조건별 소비 prior, 이전 금지 범위 명시 | https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks.pdf ; https://calstart.org/projects/medium-heavy-duty-ev-deployment-data/ | 조건부 채택, 현지 재보정 |
| X031-R08 | Fleet DNA, DriveCAT, #231의 서로 다른 데이터 분모·범위를 보존 | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://data.nlr.gov/submissions/231 ; https://docs.nlr.gov/docs/fy24osti/88241.pdf | 자료 분류 채택 |
| X031-R09 | 3개 차군 차량일/일정 CSV를 통한 체류 및 주행거리 재생 | https://github.com/NatLabRockies/hdev-depot-charging-2021 ; https://data.nlr.gov/submissions/162 ; https://doi.org/10.1038/s41560-021-00855-0 | 412행 재계산 확인, 실측 SOC 자료 아님 |
| X031-R10 | 충전 중단/동시 전력 저감/포트고장 시간 구간 주입 및 복구 | https://www.energy.ca.gov/sites/default/files/2025-12/CEC-600-2025-044.pdf ; https://doi.org/10.1287/trsc.2021.1111 | 시험 채택, 사설 차고지 고장 확률 not found |
| X031-R11 | 실측·모델·합성 증거 분리, held-out 차량일 및 reserve/트럭시간 반증 | https://www.nlr.gov/transportation/drive-cycle-tool ; https://github.com/NatLabRockies/hdev-depot-charging-2021 ; https://publications.anl.gov/anlpubs/2024/01/187073.pdf | 검증 절차 제안, 제품 replay 미실행 |
| X031-R12 | 현장 SOC·AC/DC 에너지·포트 거래·화물·실제 출발 로그 결합 | https://openchargealliance.org/faq/ ; https://nacfe.org/research/run-on-less/run-on-less-electric-depot/ ; https://www.osti.gov/biblio/2293478 | 계측 권고, 공개 통합자료 not found |
