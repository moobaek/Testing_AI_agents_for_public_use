---
id: L101-webgpt-practice
question_id: L101
domain: dispatch-loading
source: webgpt-practice
title: 부분 하차 뒤 축중이 바뀌는 적재 계획
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 축중·총중량·치수 및 적재 레버
---
# L101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 하역 정차점별 축하중 적합성: 현장 실무, 표준, 벤더 및 계량 사례

- 조사 기준일: 2026-11-29
- 대상: TAKT 지역 제조 물류 시뮬레이터의 다중 정차점 운송, 특히 트랙터–세미트레일러와 팔레트/부품 운송.
- 조사 방법: 기존 research-loop/results/L101/webgpt.md를 master에서 읽은 뒤, 그 보고서가 이미 인용한 CTU Code, 영국 과적 일반 지침, OIML R134, 미 육군 교범, 폴란드 목재 부산물 자료, 이탈리아/뉴욕 WIM 자료의 반복을 피하고 신규 산업 지침·제조사 문서·현장 계측 사례를 우선 검색하였다.
- 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L101/webgpt.md
- 근거 구분: **확립** = 법령·공개 표준 범위·평형에서 직접 도출되는 결과; **실무** = 기관 또는 제조사의 권고·실행 절차; **관측** = 특정 사례에서 보고한 수치; **벤더 주장** = 공급자가 공표한 기능으로 독립적 검증은 아님; **제안/합성** = 본 보고서에서 설계한 구현·실험. 보편적 현장 채택률이나 직접 검증 자료가 없는 경우에는 not found로 표시한다.

## 1. 결론 — 현장에서는 무엇을 검사하는가

**[확립/실무]** 이 문제에 가장 직접적인 신규 표준은 독일 VDI 2700 Blatt 4, 2026년 1월판(Load distribution plan, Lastverteilungsplan, LVP)이다. 공개 초록이 다루는 것은 허용 축하중의 상한만이 아니다. 조향축 및 구동축의 최소 하중, 좌우 바퀴 하중 차이, 차량 종류별 적재분포도까지 고려한다. 트럭, 견인봉 트레일러, 강체 견인봉 트레일러, 세미트레일러 조합 등에 적용되는 지침이다. 전문은 유료이므로 공개 초록에서 확인되지 않는 수식이나 세부 요구를 2026년판의 규정으로 단정하지 않는다. 출처: VDI, 2026, VDI 2700 Blatt 4, 공개 카탈로그, https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan

**[실무]** 영국 DVSA의 적재 고정 지침은 운송 도중 화물을 내리거나 추가할 때 축별 질량과 고정·안정성에 미칠 영향을 미리 검토하도록 한다. 일부 하역으로 총중량이 감소하더라도 개별 축은 과부하가 될 수 있는 현상을 diminishing load effect라고 명명한다. NHVR은 차량 제조사 정보와 실제 계근을 통해 화물 배치에 따른 질량 분포를 확인하도록 권고한다. 두 지침을 종합하면 최초 적재 시 합법이라는 판정은 이후 출발점의 합법성을 보장하지 않는다. 출처: DVSA, 2023(웹 지침 갱신본), https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; NHVR, Loading Guide — Load Distribution, 발행연도 not found, https://www.nhvr.gov.au/road-access/loading/loading-guides/load-distribution

**[실무]** 자동차 제조사 Daimler의 공개 공급망 지침(2014년판)도 부분 적재물의 무게중심이 적재분포 포락선 안에 들어가도록 요구하는 방식으로 설명한다. 차체 제조사 Schmitz Cargobull의 적재 안내는 13.6 m 트레일러의 적재분포도와 적재 고정 방법을 함께 보여 준다. 철강 화주 Tata Steel은 차종별 CoG 허용 위치와 적재 길이를 수치로 제시한다. 이는 단순한 총 적재량 제한보다 훨씬 구체적인 현장 도구다. 출처: Daimler, 2014, Load Securing 9.5, §5.5, https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/WTL_01_001.2015-02.EN.pdf ; Schmitz Cargobull, Curtain up for correct load securing, p.25, https://www.cargobull.com/ma/-/media/project/scb-sites/scb-global-site/media-center-en/brochure-lose-raise-the-curtain-for-correct-load-securing.pdf ; Tata Steel, 2013, TIS-0012, https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf

**[관측]** 일반 조사에 없었던 현장 계측 사례를 추가로 발견했다. Jančár와 Csenkey(2024)는 팔레트 적재 5축 세미트레일러의 공차·적재 상태에서 축별 계량값, 트랙터와 트레일러 기여분, 킹핀과 축군의 기하, Truck-Stow로 구한 화물 CoG, 계산 결과를 함께 공개하였다. 단, 이것은 빈 차량과 적재 차량의 비교이며, 배송 중 부분 하역 전후 짝은 아니다. 본문 §6에서 이 사례의 공개 숫자를 이용해 재계산과 잔차 비교를 수행한다. 출처: Arnold Jančár, Jakub Csenkey, 2024, Svet Dopravy, 2/2024, pp.14–23 부근, https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/ ; https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf

**[결론/제안]** TAKT에는 우선 정적 모멘트 기반 축군 계산기와 차량별 LVP 검사기를 넣고, 실제 축별 계측과 축군 내부 분담의 검증 수준을 분리한다. 정차점별 허용 판정은 비용·정시율의 가중치가 아닌 다음 구간 진입의 선행 조건으로 둔다. 직접적인 부분 하역 전후 실측 공개자료는 여전히 **not found**이다. 따라서 구현 가능한 모델과 독립적으로 검증된 모델을 같은 상태로 표기하지 않는다.

## 2. 표준·지침·현장 도구의 역할

| 자료(기관 저자, 연도, 문서/발행처) | 확인한 범위 | TAKT에서의 역할 및 한계 | 원문 URL |
|---|---|---|---|
| ISO/TC 22, 1990, ISO 1176:1990, Road vehicles — Masses — Vocabulary and codes | 제조 상태 차량 질량의 용어/교환 코드; ISO 카탈로그상 2025년 재확인 | 질량 필드 의미 통일. 계량 절차나 오차 기준이 아님. 전체 전문 유료 | https://www.iso.org/standard/5760.html ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A1176%3Aed-2%3Av1%3Aen |
| VDI, 2026-01, VDI 2700 Blatt 4 | LVP, 축상한, 조향/구동 최소하중, 좌우 바퀴 차이; 적용 차종 | 차량별 허용 포락선의 우선 참조. 공개 초록만 확인, 전문 세부식 not found(접근 제한) | https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan |
| DVSA, 2023, Securing loads on HGVs and goods vehicles, §§2,5 | 부분 하역·픽업과 적재 고정, XL 차량 부분 적재 | 재판정 및 재고정 이벤트의 현장 근거. 영국 지침으로 다른 관할에 자동 적용하지 않음 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars |
| NHVR, 2025, Load Restraint Guide 및 Loading Guide | 적재·하역 점검, 무게중심, 조향/제동·축질량 | 적재 작업과 출발 승인 절차; 가이드 자체는 법령이 아님 | https://wws.nhvr.gov.au/road-access/loading/load-restraint-guide ; https://www.nhvr.gov.au/road-access/loading/loading-guides/load-distribution |
| Waka Kotahi NZTA, Heavy vehicle selection guide, 연도 not found | 공차 축별 질량 + payload 및 wheelbase/CoG로 축중 계산; hitch를 트레일러 앞 지점으로 사용 | 정역학 계산 방식의 현장용 공개 근거 | https://www.nzta.govt.nz/resources/heavy-vehicle-selection-guide/calculating-axle-weights.html |
| Waka Kotahi NZTA, 2022, VDAM permitting manual Vol.1 A4.3–4 | 트랙터–dolly–트레일러의 지지반력 전달 예제 | 다단 연결 계산 회귀시험. 예제이지 실제 계근 자료는 아님 | https://nzta.govt.nz/assets/resources/vdam-permitting-manual/VDAM-Permitting-Manual_VOL-1_Pt-A8_1-Aug-2022.pdf |
| Daimler 적재 고정 실무 그룹, 2014, Load Securing 9.5, §§5.5–5.6 | LVP와 부분 적재, load carrier 배치, 바닥 지지 능력 | 자동차 공급망 업무에 가까운 현장 기준. 특정 화주 지침이며 2026년 현재 모든 거래처의 계약 조건으로 간주하지 않음 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/WTL_01_001.2015-02.EN.pdf |
| Tata Steel, 2013, TIS-0012 Issue 1 | 2/3축 트랙터 조합별 적재 길이·CoG·질량 범위 | 실무 수치와 적재분포 민감도. 오래된 예시이므로 법령 최신값 대신 쓰지 않음 | https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf |
| 호주 National Measurement Institute, 2013, Weighbridge Operators Manual v5.0, §§6.3,7.5 | 수평 접근면·축 계량 절차와 표 | 독립 기준 계량의 조건 및 기록 형식. 상거래용 질량표와 축 계량표를 구별 | https://www.industry.gov.au/sites/default/files/2019-03/weighbridgeoperatorsmanual.pdf |
| Transport Certification Australia, 2021, TCA-S09 v1.2, §A.15–17 | 차상 축군 질량 센서(OBM)의 정확도, 표본, 보정, 축 상태 | 계근 비교용 계측 체계. 실제 모델 오차 한도와는 별개 | https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://tca.gov.au/service-offering/on-board-mass-systems/ |

SEMI·IEC·ASTM·VDA에서 배송 정차점별 정적 축하중을 직접 계산하고 부분 하역 전후 축별 검증을 요구하는 구체적 공개 조항은 이번 관점의 검색에서 **not found**. 이 기관의 관련 문서가 존재하지 않는다는 뜻은 아니다. 확인 가능한 VDI·ISO·국가 계량 및 차량 지침을 우선 적용한다.

## 3. (a) 의사결정량과 현장 업무 단위

### 3.1 실제 판단 흐름

**[제안]** 차량 조합별 운행의 각 정차점에서 다음 상태를 나누어 기록한다.

1. 계획 상태: 예정된 하역/픽업과 접근 방향, 예정 화물 위치로 다음 구간 모두를 검사한다.
2. 도착 상태: 이전 출발의 적재 상태를 연결하되 실제 변화가 보고되면 갱신한다.
3. 작업 상태: 팔레트 단위 하역·픽업·재배치, 빈 용기 반환, 트랙터/트레일러 교환을 각각 기록한다.
4. 출발 승인: 실제 작업 종료 직후의 화물과 지지 상태로 다시 계산하고 다음 구간 제한을 검사한다. 미달/초과/불확실의 원인과 수정안을 구분한다.
5. 수정: 재배치가 필요한 경우 도크 장비와 인력, 작업 소요시간이 실제로 가능한지를 확인한 뒤 다시 검사한다. 변경 전 계획이 가능했다고 하여 실제 출발을 승인하지 않는다.

이 절차는 DVSA의 부분 하역 효과 검토, NHVR의 하역 계획 및 다른 화물의 고정장치 보존 권고와 정합하도록 설계한 것이며 특정 기관의 법정 이벤트 형식을 그대로 옮긴 것이 아니다. 출처: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://wp2.nhvr.gov.au/safety-accreditation-compliance/chain-of-responsibility/regulatory-advice/loading-and-load-restraint ; https://www.nhvr.gov.au/road-access/loading/loading-guides/load-distribution

**관측 단위**: (trip_id, stop_index, phase, tractor_id, trailer_id, axle_id 또는 group_id, configuration_version). phase는 계획/도착/작업 완료/출발 중 하나다. 측정과 모델 결과는 동일 상태키에 연결하지만 origin을 구분한다. 동일 트레일러가 다른 트랙터에 연결되면 조합 판정이 달라질 수 있으므로 차량 ID 하나로 합치지 않는다. 2013 Tata 지침에서 동일 트레일러라도 2축/3축 트랙터에 따라 다른 CoG 위치를 권고하는 것이 이러한 구분의 실무적 근거다. URL: https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf

### 3.2 결정 시점에서 이용 가능한 정보와 데이터 계약

다음은 구현 제안이다. 제조사 공차 질량·차축 배치·차량별 허용값을 취득하는 NZTA 절차, Daimler LVP, TCA 센서 기록 명세를 근거로 필드를 구성했다. URL: https://www.nzta.govt.nz/resources/heavy-vehicle-selection-guide/calculating-axle-weights.html ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/WTL_01_001.2015-02.EN.pdf ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf

| 엔터티 | 출발 전 정보 | 출처/검증 |
|---|---|---|
| Tractor | 공차 조향/구동 축군 질량 kg, 유효 wheelbase m, fifth-wheel 위치 m, 연료·운전자·옵션 질량의 포함 여부, axle ratings | 실제 트랙터 분리 계근, 제조사 VIN/형식 자료 |
| Trailer | 공차 kingpin 지지질량 및 bogie 지지질량 kg, headboard–kingpin 거리 m, kingpin–bogie 거리 m, 개별 축 위치·간격·lift 상태, 바닥/결합부 한도 | 제조사 적재분포도, 명판, 적절한 연결 높이에서 공차 측정 |
| Load unit | 물품·빈 용기·팔레트·받침을 포함한 gross mass kg, 각 CoG x/y/z m, 위치·회전·쌓임·하역 목적지, 측정/추정 구분 | 출하 지시·라벨·포장 명세·실측 |
| Stop | 실제 제거/추가/이동 ID와 수량, 순서, 완료 시각, 작업 장비와 소요시간 | 작업 기록; 미래 실측을 계획 모델에 누설하지 않음 |
| Route limit | 국가/도로/교량/차량 조합별 총질량·축·축군·연속축 집합 한도, 시행일·예외/허가 | 관할별 규칙 버전 |
| Measurement | 장비 ID, axle/group, 판독 kg, 보정 버전, 정지/수평 여부, 브레이크·lift 상태, 반복 측정·해상도 | 공인 계량표 또는 별도 OBM 기록 |

ISO 1176:1990에서 정의하는 kerb mass에는 지정 조건의 연료와 부속품 등이 포함된다. 공개 미리보기에서 연료 탱크 기준은 적어도 90% 충전이다. 따라서 모델의 tare라는 문자열만으로 어느 연료·인원·부속물이 포함됐는지 알 수 없다. 위 계약에서 포함 범위와 측정 시점을 별도로 저장하라는 것은 본 보고서의 권고다. 출처: ISO, 1990, https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A1176%3Aed-2%3Av1%3Aen

**[실무와 모델의 차이]** 실제 현장은 필요시 포장 서류, 제조사 분포도, 재계근, 차상 표시기를 사용한다. 모든 정차점에 공인 축별 계량대가 배치돼 있거나 모든 차량이 차상 계량기를 갖춘다는 보편적 실측 비율은 **not found**. TAKT에는 계획값, 현장 확인값, 계측값, 값 없음이라는 상태를 구분하고, 후자의 경우 물리 모델만으로 실제 법적 인증을 했다고 표기하지 않는 것이 타당하다. 근거: NHVR 적재분포 지침 및 TCA OBM 소개, https://www.nhvr.gov.au/road-access/loading/loading-guides/load-distribution ; https://tca.gov.au/service-offering/on-board-mass-systems/

## 4. (b) 현장용 계산식 — 측정 tare와 지지점의 분리

### 4.1 차량별 적재 분포 계산

**가정:** 정지·수평, 차량과 화물의 수직 하중, 변형 및 결합부 종방향 모멘트 무시, 지정 주행 높이와 lift 상태 유지, 타이어가 지면에 접촉, 화물별 종방향 위치를 알고 있음. 각 식은 힘을 g로 나눈 질량 등가량(kg)으로 표현한다. 힘이 필요하면 N 단위로 R = g m을 사용한다. NZTA는 공차 축별 질량과 payload의 위치를 이용하며 세미트레일러의 hitch를 앞 지지점으로 취급하고 트랙터의 payload를 fifth wheel에 작용하는 hitch load로 놓는 현장 계산 절차를 공개한다. 출처: https://www.nzta.govt.nz/resources/heavy-vehicle-selection-guide/calculating-axle-weights.html

트레일러 앞벽을 종방향 좌표 원점으로 하고 뒤쪽이 양수다. 다음 기호는 본 보고서의 정의이다.

| 기호 | 의미 | 단위 |
|---|---|---|
| d_K, d_A | 앞벽에서 kingpin, 트레일러 축군 유효 지지점까지의 거리 | m |
| L_T = d_A - d_K | kingpin과 축군 사이 거리(양수) | m |
| m_i, x_i | 화물 i의 총 질량, 앞벽 기준 CoG 위치 | kg, m |
| P, H | 남은 화물 합계 질량, kingpin 기준 질량 모멘트 | kg, kg·m |
| T_K, T_A | 트레일러 자체 공차 상태 kingpin/축군 지지질량 | kg |
| K, A | 현재 트레일러의 kingpin/축군 총 지지질량 | kg |
| S_0, D_0 | 트레일러가 없는 트랙터의 공차 조향/구동 축군 질량 | kg |
| L_R, f | 트랙터 조향축군–구동축군 거리, 조향 기준 fifth-wheel 거리 | m |
| S,D | 트랙터 조향/구동 축군 총 지지질량 | kg |

화물 목록 I_s에서:

$$
P_s=\sum_{i\in I_s}m_i,\qquad H_s=\sum_{i\in I_s}m_i(x_i-d_K).
$$

$$
x_{C,s}=d_K+\frac{H_s}{P_s}\quad(P_s>0).
$$

공차에서는 CoG를 0으로 기록하는 대신 null로 기록한다. 반력 계산은 H와 P만으로 계속 가능하다.

$$
A_s=T_A+\frac{H_s}{L_T},\qquad K_s=T_K+P_s-\frac{H_s}{L_T}.
$$

$$
S_s=S_0+K_s\left(1-\frac f{L_R}\right),\qquad D_s=D_0+K_s\frac f{L_R}.
$$

질량 보존 확인:

$$
S_s+D_s+A_s=S_0+D_0+T_K+T_A+P_s.
$$

킹핀 K는 내부 전달량이며 총중량에 다시 합산하지 않는다. 이 방식은 tare를 따로 측정하는 NZTA 계산 절차와 동등하며, 팔레트 실측 사례 Jančár·Csenkey(2024)에서 제시한 두 지지점 계산과도 일치한다. 출처: https://www.nzta.govt.nz/resources/heavy-vehicle-selection-guide/calculating-axle-weights.html ; https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/

**tare 관리의 중요한 차이:** 공차 연결 차량의 S_empty, D_empty, A_empty를 별도로 측정해 기준 벡터로 사용할 수도 있다. 그러나 그 경우 추가해야 하는 것은 화물에 의한 킹핀 증가분 ΔK=K−T_K뿐이다. 이미 결합된 공차 조향축에 K 전체를 더하는 오류는 트레일러 tare를 중복 계산한다. 트랙터가 교체되면 연결 공차 기준은 다시 구해야 한다. 이는 위 평형의 직접적인 귀결이다.

### 4.2 정차점별 증가분 계산, 부분 하역의 역설

하역 화물 집합 U, 픽업 집합 V, 남은 화물 중 재배치 집합 W, 재배치 전후 x_i, x'_i를 사용한다.

$$
P' = P-\sum_{i\in U}m_i+\sum_{j\in V}m_j
$$

$$
H'=H-\sum_{i\in U}m_i(x_i-d_K)+\sum_{j\in V}m_j(x_j-d_K)+\sum_{k\in W}m_k(x'_k-x_k).
$$

지지 형상이 동일하다면:

$$
\Delta A=(H'-H)/L_T,\quad \Delta K=(P'-P)-\Delta A
$$

$$
\Delta S=(1-f/L_R)\Delta K,\quad\Delta D=(f/L_R)\Delta K.
$$

이 식은 화물 변화량만 반영하는 증분 구현이 가능함을 보인다. 참조: NZTA 두 지점 공식, https://www.nzta.govt.nz/resources/heavy-vehicle-selection-guide/calculating-axle-weights.html

특히 질량 q의 화물을 kingpin 기준 z=x−d_K 위치에서 제거하면:

$$
\Delta A=-qz/L_T,\qquad \Delta K=-q(1-z/L_T).
$$

- 0≤z≤L_T이고 0≤f≤L_R이며 다른 변화가 없다면 제거 자체는 두 지지점의 반력을 증가시키지 않는다.
- z>L_T(트레일러 축군보다 뒤의 overhang 화물)라면 제거할 때 ΔK>0이므로 트랙터 구동축 하중이 증가할 수 있다.
- z<0(kingpin보다 앞의 화물)을 제거하면 ΔA>0이 될 수 있다.
- f가 구동축군보다 뒤에 있는 등 지지점 범위 밖이면 트랙터 내부 반력의 부호도 다시 검토해야 한다.
- 재배치, 픽업, 슬라이딩 탠덤·fifth-wheel 변경, lift axle 작동은 별도의 형상/화물 변경이다.

즉 부분 하역 때문에 축하중이 상승한다는 지침을 모든 하역의 일반 법칙으로 오해해서는 안 된다. 상기 조건은 정적 평형에서 도출한 결과다. 실제로 하역 효과를 검토하라는 실무 근거: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

### 4.3 제조사 LVP를 수치 규칙으로 표현

Daimler와 Tata의 포락선 방식은 물리 계산기로 역으로 생성할 수 있다. 지지점과 tare가 고정된 동안 각 제한 대상 a의 질량은 다음과 같은 형태다.

$$
m_a=t_a+c_aP+d_aH.
$$

t_a는 연결 공차 지지질량 [kg], c_a는 무차원 계수, d_a는 [1/m] 계수다. 예를 들어 트레일러 축군에서는 t_A=T_A, c_A=0, d_A^{coef}=1/L_T이며, 트랙터 구동축군에서는 t_D=D_0+fT_K/L_R, c_D=f/L_R, d_D^{coef}=−f/(L_R L_T)이다. 앞 절의 좌표 기호 d_A와 혼동하지 않도록 구현에서는 coefficient_d라는 이름을 쓴다.

$$
l_a\le t_a+c_aP+d_aH\le u_a.
$$

P>0이고 CoG의 kingpin 기준 위치가 z이면 H=Pz. 상한 방향의 계수 c_a+d_a z>0인 제약에 대해:

$$
P\le \frac{u_a-t_a}{c_a+d_a z}.
$$

계수가 음수일 때 부등호 방향이 바뀐다. 0일 때는 공차값만 검사한다. 모든 하한·상한·총중량·결합부 조건을 교집합하여 허용 영역을 만든다. 이 영역을 CoG–payload 평면에 그린 것이 본 구현의 LVP다. 제조사의 배치도와 동일 원리로 비교하되, 실제 LVP에는 별도의 바닥 하중·바퀴 편차·차체 제한이 더 들어갈 수 있으므로 단순 모델의 곡선을 그대로 제조사 인증 곡선이라고 부르지 않는다.

근거: Daimler 2014 §5.5, https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/WTL_01_001.2015-02.EN.pdf ; VDI 2700 Blatt 4 2026 공개 초록, https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan ; Tata Steel 2013, https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf

### 4.4 다단 관절 및 축군 분해

**[실무 계산 예시]** NZTA VDAM manual(2022), A4.4는 특수 운송 조합에 대해 40,000 kg payload를 트레일러에서 dolly와 트레일러 bogie로, 다시 dolly에서 트랙터로 단계적으로 전달한다. 계산 예제의 payload 분담은 조향 1%, 구동 탠덤 각 7%, dolly 36%, 트레일러 탠덤 각 24.5%이다. 분모는 공차를 포함하지 않은 40 t 화물 질량이다. 공차를 더한 예제의 6축 질량은 5.15, 6.90, 6.90, 17.90, 12.40, 12.40 t이다. 원문은 반올림을 명시한다. 이것은 계량 관측치도 일반 물류 트럭의 허용 한도도 아닌 계산 사례다. 출처: https://nzta.govt.nz/assets/resources/vdam-permitting-manual/VDAM-Permitting-Manual_VOL-1_Pt-A8_1-Aug-2022.pdf

**[확립/한계]** 여러 축의 개별 반력은 강체의 합력과 모멘트만으로 유일하게 결정되지 않는 경우가 있다. 본 모델에서 축군 합력 A를 물리적으로 계산한 후 개별 축 a에 대해

$$
\hat m_a=\alpha_a A,\quad \alpha_a\ge0,\quad\sum_{a\in G}\alpha_a=1
$$

로 배분한다. 균등 분담 α=1/n은 명시적 근사이며 실제 서스펜션을 식별한 값이 아니다. NZTA의 위 예제는 walking beam tandem을 전제한다. 현장 팔레트 사례는 trailer tridem의 관측값이 서로 조금 다르고, 계산은 거의 동일 분담을 사용했다(§6). 출처: https://nzta.govt.nz/assets/resources/vdam-permitting-manual/VDAM-Permitting-Manual_VOL-1_Pt-A8_1-Aug-2022.pdf ; https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf

정확한 개별 축별 spring stiffness, equalizer 마찰, 하중 분배율의 범용 실측 범위 및 자동차 부품 조합용 좌우 wheel-load 계수는 **not found**. 이를 고정 상수로 채우지 않는다. 축군 정보만 있으면 축군 결과는 출력하되 individual_axle_estimated 또는 unknown으로 표시한다. 가능한 개별 축 분담 범위가 주어지면 worst-case 상한/하한을 추가하고, 범위 근거가 없으면 개별 축의 실제 검증은 보류한다. 횡방향 치우침·급제동·경사면·서스펜션 변형·유체 슬로싱은 기본 정적 모델의 적용 범위 밖이다.

## 5. (c) 실무 수치, 단위, 전이 조건

### 5.1 화주/제조사에서 제시한 적재 허용 위치

Tata Steel(2013-10-01), Technical Information Sheet TIS-0012 Issue 1, pp.1–3의 13.6 m 트레일러 사례를 원문 표와 도식에서 확인하였다. 5축 차량 공차 14.8 t, 6축 차량 공차 15.9 t를 대표값으로 가정한다. 아래 숫자는 그 예제의 차량 가정과 화물 조건에만 적용된다. URL: https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf

| 사례 | 2축 트랙터 + 3축 트레일러 | 3축 트랙터 + 3축 트레일러 |
|---|---:|---:|
| 예시 GTW [t] | 40 | 44 |
| 예시 만재 payload [t] | 25 | 28 |
| 만재 화물 CoG: 트레일러 앞벽 기준 [m] | 6.8 ± 0.2 | 6.2 ± 0.4 |
| 12.2 m 트레일러 사용 시 예시 CoG [m] | 6.4 ± 0.2 | 5.6 ± 0.4 |
| 6 m 길이 화물을 앞벽에 밀착한 경우 최대 payload [t], 13.6 m 트레일러 | 10.6 | 15.9 |
| 12 m 길이 화물을 앞벽에 밀착한 경우 최대 payload [t], 13.6 m 트레일러 | 20.3 | 28.1 |

**해석:** 동일 13.6 m 길이 트레일러라도 트랙터 구성에 따라 만재 화물의 예시 CoG가 0.6 m 차이난다. 이 값은 실제 차종 전체에 대한 측정 평균/표준편차가 아니라 대표 조합의 적재 안내값이다. Tata 문서는 연료, suspension, axle spacing, fifth-wheel/kingpin 위치 등을 변수로 들고, 대륙 유럽에서 2축 트랙터로 교체될 가능성이 있으면 처음부터 그 구성에 맞춰 적재할 것을 권고한다. 2026년 현행 국가별 법정 한도를 검증하는 용도로 2013년 표를 쓰면 안 된다. URL: https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf

Schmitz Cargobull 브로슈어 p.25의 실무 팁은 만재 상태의 고른 분포 예로 유로 팔레트당 750 kg 이하를 제시한다. 이는 그 적재 안내 조건의 예이며 모든 유로 팔레트의 허용질량, 모든 13.6 m 트레일러의 payload 또는 부분 하역 후의 안전을 보장하는 기준이 아니다. 자동차 부품 자체가 더 무거울 때에는 개별 load unit의 실제 gross mass 및 적재분포를 계산한다. URL: https://www.cargobull.com/ma/-/media/project/scb-sites/scb-global-site/media-center-en/brochure-lose-raise-the-curtain-for-correct-load-securing.pdf

### 5.2 관할별 제한 예시: 동일 물리 결과, 다른 판정

| 판/관할 예시 | 확인한 공개 규정의 수치 | 전이/주의 | URL |
|---|---|---|---|
| Leipzig/Regensburg, 독일 | StVZO §34: 일반 단축 10 t, 단일 구동축 11.5 t; 트레일러 tandem은 간격에 따라 11/16/18/20 t; tridem은 명시 간격 범위에서 21/24 t; 4축 초과 조합 일반 총중량 40 t | 축간격·타이어·서스펜션·허가 및 특수운송 예외 별도. 차량 명판 한도도 적용 | https://www.gesetze-im-internet.de/stvzo_2012/__34.html |
| Asan, 대한민국 | 도로법 시행령 제79조 제2항 제1호(2026-09-18 시행 표시본): 축하중 10 t 초과 또는 총중량 40 t 초과 차량은 도로관리청 운행 제한 대상 | 제한 및 허가의 법적 구조를 별도로 구현. 독일 구동축 11.5 t를 한국에 복사하지 않음 | https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032385005 |
| Spartanburg, 미국 | FHWA 2019 Interstate 안내: single axle 20,000 lb, tandem 34,000 lb, gross 80,000 lb 및 Federal Bridge Formula | 주별·노선별 예외와 허가 별도. 모든 연속축 조합 검사 필요 | https://ops.fhwa.dot.gov/Freight/publications/brdg_frm_wghts/index.htm |
| Mlada Boleslav, 체코 / Mikawa, 일본 | 이번 추가 조사에서 해당 지역의 실제 운행 경로, 특례, 세부 축군 조합 전체를 독립적으로 확인하지 못함: not found | 개별 관할 규칙 미확정 상태. 기존 일반 보고서의 EU 근거와 별도로 해당 국가의 원문 및 차량 구성 확인 후 등록 | not found |

미국 Bridge Formula(FHWA, 2019, FHWA-HOP-19-028)는 다음과 같다.

$$
W=500\left[\frac{LN}{N-1}+12N+36\right].
$$

W는 2축 이상 연속 축 집합의 허용 총질량을 lb 단위로 표현한 값(가장 가까운 500 lb 기준), L은 집합의 양끝 축간거리 [ft], N은 해당 축 개수 [개, N≥2]이다. 단축·탠덤 및 총중량 제한, 공식의 예외를 별도로 적용한다. 예컨대 FHWA 예제에서 개별 축과 총중량이 허용 범위인 조합도 일부 연속축 합계가 68,000 lb로 해당 집합의 한도 65,500 lb를 초과한다. 이는 공차나 화물 배치를 계산하는 물리식이 아니라 도로 규정식이다. 출처: https://ops.fhwa.dot.gov/Freight/publications/brdg_frm_wghts/index.htm

따라서 적합성 함수는 차량 축 a의 제조사 제한과 해당 지역 제한의 교집합, axle group G에 대한 제한, 결합부 제한, 총중량 및 필요시 연속축 집합에 대한 제한을 모두 만족해야 한다. 상한뿐 아니라 해당 관할/제조사의 최소조향 및 구동하중도 적용한다. VDI가 상·하한을 구분하는 근거: https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan

### 5.3 계측의 정밀도와 계량 보정: 서로 다른 수치

**[확립된 명세]** TCA-S09 v1.2(2021-11), A.15.4–A.15.10은 차상 계량 시스템의 mass sensor unit(MSU)에 대해 다음 조건을 명시한다. 출처: https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf

| 명세 항목 | 값/조건 |
|---|---|
| 축군 절대 기준값 | 법정 요건을 만족하는 허가 계근시설에서 축하중 방식으로 측정 |
| 정지·수평·보정·정상 작동 시 정확도 | 허용 최대 축군 질량의 2% 이내인 관측이 98% |
| 적용 적재 상태 | 공차, 부분 적재, 만재 |
| 계량 가능 범위 | 허용 최대 축군 질량의 적어도 150%까지 |
| 질량 분해능 | 10 kg 또는 더 좋음 |
| 수집 주파수 및 구간 | 30–255 Hz, 10–20초(품질 기록용 요구) |
| lift axle 상태 | 없음 / 있음-상태 모름 / 상승 / 하강의 구분 |

명세를 수식으로 다시 쓰면, 적합 조건에서

$$
\frac{\#\{|m^{OBM}_{G,r}-m^{ref}_{G,r}|\le0.02\,L_G^{perm}\}}{N_{valid}}\ge0.98
$$

이다. r은 계측 관측, G는 축군, L_G^{perm}은 그 축군의 허용 최대 질량 [kg], N_valid는 명세의 시험 조건을 만족한 관측 수이다. 분모는 실제 측정 질량이 아니라 **허용 최대 축군 질량**을 오차 크기 기준으로 삼는다는 점에 유의한다. 예를 들어 최대 24,000 kg인 축군에는 ±480 kg, 11,500 kg에는 ±230 kg의 크기가 된다(명세로부터의 산술 예시). 이는 축군 센서의 인증 요구이며 개별 축 정역학 모델의 통과 기준이 아니다. URL: https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf

**[관측/불확실]** Newton, W. H.(1987), Transport and Road Research Laboratory, report 103은 상용 차상 축중 계량기 3종의 6개월 시험에서 이상적인 조건에서도 일관된 ±2% 정확도를 얻지 못했다고 보고한다. 경사, 적재 위치, 타이어 공기압 차이가 영향을 줄 수 있다고 보고하였다. 오래된 장비의 결과를 현대 인증 기기의 성능으로 일반화할 수 없으며 당시 측정 기준과 2021년 TCA 명세의 분모도 동일하다고 가정하지 않는다. 공개 초록 이외 원자료는 not found. 출처: https://trid.trb.org/View/1186617

Davis, Karl, Cai, Bunker, Germanchev, Eady, Blanksby(2010), On-board mass monitoring of heavy vehicles: results of testing program, 공개 TRID 초록은 2008년 호주 실증에서 총조합 질량에 대해 약 ±500 kg 또는 해당 계근값의 약 ±2% 정확도를 보고한다. 이는 총조합 질량 결과이며 각 축 또는 각 정차점에 ±500 kg을 일괄 부여할 근거가 아니다. 전체 시험 원시 행과 부분 하역 시점·화물 위치: not found. 출처: https://trid.trb.org/View/935001

**[제조사 계측]** Schmitz Cargobull 세미트레일러 tipper 매뉴얼 pp.54–55는 공기스프링 압력과 축군 질량을 공차와 적재 상태의 두 기준점으로 연결하는 예를 제시한다. AC387 3축 공기 서스펜션의 예시로 0.3 bar에서 3 t, 4.3 bar에서 27 t를 기술한다. 제조사는 압력에 의한 결과를 대략적인 참고값으로 한정하고 실제 축하중 확인에는 보정된 저울을 요구한다. URL: https://www.cargobull.com/en/-/media/project/scb-sites/scb-global-site/scb-global-images/betriebsanleitungen-ski/en_1465114_ski-man-de2gb-10370-3521.pdf

두 점 사이의 단순 선형 모델을 쓰면:

$$
\hat A(p)=A_0+(A_1-A_0)\frac{p-p_0}{p_1-p_0}.
$$

p는 공기스프링 압력 [bar], A는 축군 합계 [t], 0/1은 각각 공차·적재 보정 상태이다. 위 예제의 기울기는 6 t/bar, p=3 bar이면 계산상 19.2 t이다. 제조사 문서의 도식 읽기 예시인 약 19 t와 정합하는 근사다. 단, 다른 suspension으로 계수를 이전하지 않으며 운행 높이, lift 상태, 온도·압력 변동 등에 대한 독립 검증이 필요하다. 매뉴얼의 두 점은 공개 설명 예시일 뿐 부분 하역 전후의 원시 계근 자료가 아니다.

**[집행과 물리 분리]** NHVR의 mass measurement adjustment(MMA) 집행 안내에는 계량값에서 정해진 보정량을 차감한 assessed mass가 나온다. 예를 들어 일반 계량에서 tandem dual tyres는 사이트 등급별 0.5/0.5/1.0 t, gross mass는 0.25/0.5/1.0 t의 표가 제시된다. MMA는 물리적 현장 계량에 적용되고 다른 방법으로 계산한 질량에는 적용하지 않는다고 설명한다. 이 수치를 과적 허용 보너스나 게임의 법정 제한 상향으로 사용하지 않는다. 출처: https://wp2.nhvr.gov.au/safety-accreditation-compliance/on-road-compliance-and-enforcement/measurement-adjustment

### 5.4 작업 시간과 하역 순서

Daimler §5.6은 적재 고정 및 하중분포, 빈 공간 회피, 무거운 화물 하단 배치 등 적재 순서와 배치의 실무 우선순위를 함께 설명한다. NHVR의 책임 지침은 다중 배송지의 하역을 쉽게 하기 위한 팔레트 순서를 운전자와 협의하고, 부분 하역 시 다른 화물의 고정장치를 해치지 않도록 권고한다. URL: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/WTL_01_001.2015-02.EN.pdf ; https://wp2.nhvr.gov.au/safety-accreditation-compliance/chain-of-responsibility/regulatory-advice/loading-and-load-restraint

**[제안]** 물리적으로 가능하지만 지게차 재배치가 필요하면 재배치를 무료·즉시로 수행했다고 가정하지 않는다. 시뮬레이터의 정차점 시간에 작업 소요를 더하고 재출발 후 배송 시간창을 평가한다. 뒤에서만 하역할 수 있는 트레일러와 옆에서 하역할 수 있는 트레일러는 다른 접근 제약을 갖도록 모델링한다. 축중 확인·재고정·팔레트 재배치의 보편적인 분/팔레트 값과 제조사별 도크 평균 작업시간: 이번 조사에서 **not found**. 공장·도크 실측으로 보정할 입력이지 임의의 표준값으로 채우지 않는다.

## 6. (d) 공개 검증 자료: 실제로 새로 확보한 것과 확보하지 못한 것

### 6.1 팔레트화물 현장 비교 사례 — 기존 보고서보다 강한 근사 검증

Arnold Jančár, Jakub Csenkey(2024), Load distribution of the axles in the transportation of lime-cement plaster: a case study, Svet Dopravy, 2/2024. 논문 웹 본문 및 PDF의 Table 1, Table 2와 계산 절을 직접 확인하였다. 이는 학술 알고리즘의 조사보다는 실제 상용 트랙터·트레일러, 저울, 차상 표시기, Truck-Stow를 함께 사용한 **현장 적용 사례**로만 채택한다. URL: https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/ ; https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf

- 2017 Volvo FH 2축 트랙터 및 Schwarzmüller 3축 커튼사이드 세미트레일러.
- 주 화물: 석회-시멘트 미장재 16 팔레트, 합계 22,400 kg. 빈 팔레트도 배치했다고 기술한다. 빈 팔레트 각각의 독립 질량은 not found.
- 해당 사례의 보고 한도: 조향 7,500 kg, 구동 11,500 kg, 트레일러 개별 8,000 kg.
- 앞축은 강판 스프링식이어서 차상 압력식 계량 정보가 불완전하다고 설명한다. 따라서 휴대형 PW–10 저울을 사용한다.
- 공개 Table 1에 연결 공차와 적재 상태의 축별 수치, 트랙터 공차와 트레일러 기여분이 있다. Table 2에는 portable scales로 표기한 적재상태 축별 값과 모델 계산을 함께 제시한다.

출처: 같은 원문 §§2–3 및 표 1–2, https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/

아래는 해당 표의 주요 수치를 축을 행으로 재구성하고 추가로 잔차 계산에 사용할 수 있게 정리한 것이다. 단위 kg, 관측 표본은 하나의 차량 조합의 두 상태이다.

| 축 | 연결 공차(논문 Table 1) | 적재 관측(Table 2) | 논문 계산(Table 2) | 해당 사례 한도 |
|---|---:|---:|---:|---:|
| 1 조향 | 6180 | 7360 | 7112 | 7500 |
| 2 구동 | 3660 | 10540 | 11048 | 11500 |
| 3 트레일러 | 1640 | 6460 | 6367 | 8000 |
| 4 트레일러 | 1680 | 6460 | 6367 | 8000 |
| 5 트레일러 | 1700 | 6440 | 6366 | 8000 |
| 합계 | 14860 | 37260 | 37260 | 별도 총중량 제한 |

원문 URL: https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf (Tables 1–2).

**입력 분해:** 트랙터 분리 공차는 5,820 kg(조향), 2,640 kg(구동), 합계 8,460 kg으로 표기했다. 트레일러 공차는 6,400 kg이며 공차 tridem 합은 5,020 kg, kingpin은 1,380 kg이다. 기하와 화물 입력은 a_R=3,800 mm, fifth-wheel이 구동축 앞으로 떨어진 거리 a_F=506 mm, b_F=1,734 mm(앞벽–kingpin), b_R=7,586 mm(kingpin–tridem 중심), x_C=6,502.429 mm(앞벽 기준, Truck-Stow 산출)이다. 출처: 동일 논문 §3.2, https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf

본 보고서의 4.1식에 이 값을 사용하면(단위 m 또는 mm 일관):

- A=5020+22400×(6502.429−1734)/7586 ≈19,100 kg.
- K=6400+22400−A≈9,700 kg.
- S=5820+9700×506/3800≈7,112 kg.
- D=2640+9700×(3800−506)/3800≈11,048 kg.
- tridem 균등분담 근사는 약 6,366.7 kg/축이다.

이는 논문 수식의 결과를 재현한 것으로, 본 보고서가 직접 측정한 것이 아니다. 출처: https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf

**품질 경고 및 불일치:** 차상 표시기 수치는 적재 상태 구동축 10,100 kg 및 tridem 22,300 kg으로, 휴대형 저울 표의 10,540 kg 및 19,360 kg과 각각 −440 kg, +2,940 kg 차이가 난다(본 보고서의 뺄셈). 연결 공차에서도 차상 표시 tridem 5,900 kg과 표의 5,020 kg이 다르다. 또한 표의 연결 공차 조향 기여분 360 kg은 위 fifth-wheel 기하에서 공차 킹핀 1,380 kg을 전달했을 때의 약 184 kg과 일치하지 않는다. 서술의 차량 운행질량 8,218 kg도 표의 분리 공차 8,460 kg과 같지 않다. 측정 절차, 계측 보정, 빈 팔레트 질량, 좌표 오차 및 각 차이를 설명할 원시 기록은 not found. 따라서 이 사례에서 보고된 높은 정확도라는 표현을 정량적인 일반 정확도 보증으로 받아들이지 않는다. 특히 5축 중 조향 실측값은 해당 사례 한도까지 140 kg밖에 남지 않았지만 모델은 388 kg의 여유를 예측한다. 이는 동일한 합법 판정만으로는 모델 위험을 확인할 수 없다는 예다. 원문: https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/ ; https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf

관련 후속 문헌 후보: Arnold Jančár, Ján Ondruš, Jakub Csenkey, 2025, Assessment of the axle loads on the semi-trailer: case study, Transportation Research Procedia 87, pp.205–216, DOI 10.1016/j.trpro.2025.04.124. 공개 초록은 상용 차량의 차상 표시기, 휴대형 저울, Truck-Stow 사용을 확인한다. 이번에는 출판사 전문 열람이 HTTP 403으로 실패했고 ResearchGate에서 전문 요청만 가능했다. 따라서 이 문헌의 별도 부분 하역 관측 여부나 수치, 원시자료는 not found이며 2024년 사례와 독립적인 반복 측정으로 세지 않는다. https://doi.org/10.1016/j.trpro.2025.04.124 ; https://www.sciencedirect.com/science/article/pii/S2352146525003710 ; https://www.researchgate.net/publication/391885730_Assessment_of_the_axle_loads_on_the_semi-trailer_case_study

### 6.2 공개 자료 접근과 목적 적합성 등급

| 자료 | 포함/접근 조건 | 부분 하역 전후 동일 축 계근 여부 | 등급 |
|---|---|---|---|
| Jančár·Csenkey 2024, Svet Dopravy | 무료 웹 본문 및 PDF, 공차/적재의 개별 축 계량 표, 기하와 CoG. 원시 CSV와 재사용 데이터 라이선스 명시 확인 not found. 숫자 인용·검증 비교 가능, 대량 원문 재배포는 별도 권리 확인 | 없음. 공차↔만재 비교 | B: 가장 유용한 근사 현장검증 |
| Jančár·Ondruš·Csenkey 2025, TR Procedia | 출판사 open access 표기, 이번 전문 접근 403; ResearchGate 서지 CC BY-NC-ND 4.0 표기. 별도 원시 데이터 not found | 확인하지 못함 | C: 후보, 초록만 |
| TCA-S09 및 호주 OBM 실증 보고 | 명세 공개 PDF, 2021 문서에 저작권 명시. 시험 요약 공개. 원시 delivery-level 행 not found | 명세는 부분 적재 조건을 포함하지만 실제 부분 하역 측정 행은 제공 확인 못함 | C: 계측 설계 |
| Tata Steel, Daimler, Schmitz Cargobull | 공개 제조사 PDF, 예제 및 포락선. 공개 배포가 데이터 오픈 라이선스를 뜻하지 않음 | 없음, 계산/안내 예제 | C: 모델/운영 검증 |
| NZTA VDAM manual | 공개 정부 매뉴얼, 40 t payload 계산 예제 | 없음, 계산 예제 | C: 수식 회귀시험 |
| 조건 완전 충족 자료 | 동일 트랙터·트레일러의 부분 하역 전후 개별 축/축군의 실제 계근, 제거 화물 질량·위치, 지지 상태, 원시 데이터, 접근·재사용 조건 | **not found** | A: 미확보 |

각 자료 URL: https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/ ; https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf ; https://doi.org/10.1016/j.trpro.2025.04.124 ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://trid.trb.org/View/935001 ; https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/WTL_01_001.2015-02.EN.pdf ; https://www.cargobull.com/en/-/media/project/scb-sites/scb-global-site/scb-global-images/betriebsanleitungen-ski/en_1465114_ski-man-de2gb-10370-3521.pdf ; https://nzta.govt.nz/assets/resources/vdam-permitting-manual/VDAM-Permitting-Manual_VOL-1_Pt-A8_1-Aug-2022.pdf

검색에는 "diminishing load effect", "multi-drop axle weight", "partial unloading weighbridge measurement", "palletised goods axle loads portable weighing scales", "Lastverteilungsplan", "on-board mass axle group calibration" 및 논문 제목/DOI를 사용하였다. 찾지 못했다는 판정은 이번 공개 검색 범위의 결과이며 전 세계의 자료 부존재 증명이 아니다. 일부 PDF 페이지의 웹 스크린샷은 캐시 오류로 실패하여 검색·열람 가능한 본문과 표 추출 결과를 사용했다. Tata TIS-0012 p.3은 페이지 이미지도 직접 확인하였다.

### 6.3 다음 현장 계측을 어떻게 수집할 것인가

**[실무 근거]** 호주 NMI, Weighbridge Operators Manual(2013), §6.3은 개별 축/축군 계량 시 접근부가 매끄럽고 수평이며 플랫폼과 같은 수평면이어야 한다고 안내한다. 계량 중 브레이크·기어 등이 작동하지 않아야 하며 서스펜션 조작 또는 다른 측정 방해 요인이 없어야 한다. 해당 계량표는 상거래용 직접 계량과 구분한다. 실제 현장 작업은 해당 계량시설의 안전 절차와 자격 있는 담당자 지시에 따른다. 출처: https://www.industry.gov.au/sites/default/files/2019-03/weighbridgeoperatorsmanual.pdf

**[제안]** 아래 프로토콜은 위 계량 절차와 TCA의 보정/축군 기록을 참조해 제안한 신규 검증 계획이며, 공인 표준의 시험 횟수 규정은 아니다.

- 동일 조합에서 빈 트랙터, 빈 결합 차량, 만재, 부분 하역 A, 부분 하역 B, 필요한 픽업 또는 재배치를 순차 계량한다. 빈 트레일러의 지지 질량은 실제 결합 높이를 유지한 조건에서 별도로 확보한다.
- 실제 주행 없이도 계량장 내부 통제된 시험에서 위험 상태를 평가할 수 있다. 법적으로 초과한 차량을 시험 목적으로 도로에 출발시키지 않는다.
- 차량 및 화물의 고유 ID, 화물/포장/빈 용기 gross mass와 CoG, 제거 위치와 남은 적재 사진/좌표, kingpin·fifth-wheel·axle spacing, 연료·인원, lift, 센서·저울 ID, 보정 날짜 및 불확도를 기록한다.
- 각 상태의 저울 판독 반복 횟수와 원시값을 사전에 정하고 보존한다(예시 3회는 연구 설계 선택). 여러 판독을 독립 배송 사례처럼 집계하지 않는다.
- 보정에 사용한 트랙터·트레일러 쌍과 held-out 조합을 구분한다. held-out의 실제 축 계량값은 모델 출력 및 판단 임계값을 고정한 후 개봉한다.
- 공개 시 차량 번호·고객 및 운전자 개인정보를 제거하고 데이터 사전, 계량기 조건, 허용 라이선스, 변경 불가 원본 hash를 동봉한다.

출처: https://www.industry.gov.au/sites/default/files/2019-03/weighbridgeoperatorsmanual.pdf ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf

최소 CSV 스키마(제안):

    case_id,trip_id,stop_id,phase,tractor_id,trailer_id,axle_id,group_id
    measure_type,observed_kg,reading_index,scale_id,scale_resolution_kg,uncertainty_kg
    timestamp,ground_level,brake_state,lift_state,calibration_id,config_id
    load_id,action,gross_kg,x_m,y_m,z_m,old_x_m,new_x_m
    legal_limit_kg,manufacturer_limit_kg,rule_id,rule_version

실제 구현에서는 axle observations와 cargo events를 별도 테이블로 나누어 행 수가 곱해지지 않게 한다.

## 7. (e) 재현 가능한 비교: 실측 근사 검증, 합성 반례, 미래 held-out

### 7.1 공통 평가 규약

**[제안]** 실제 비교 기준은 현장 저울의 개별 축 또는 축군 값을 독립 참조값으로 삼는다. 장비의 정확도와 모델의 오차를 별도로 기록한다. 다음 metric은 연구용 정의이며 VDI나 TCA가 모델에 요구하는 수치를 옮긴 것이 아니다. 계측 참고: https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://www.industry.gov.au/sites/default/files/2019-03/weighbridgeoperatorsmanual.pdf

B0 — 공차를 아는 위치 무시 기준선:

$$
\hat m^{B0}_{a,s}=t^{coupled}_{a}+\frac{P_s}{n_s}
$$

t_a^{coupled}는 연결 공차에서 측정한 해당 축 질량 [kg], n_s는 실제 지지 축 수, P_s는 남은 화물 질량 [kg]이다. 공차까지 균등 분배하는 기존 보고서의 기준선보다 더 강한 비교 기준을 택했다.

B1 — 최초 적재 관측에서 정한 고정 화물분담률 기준선:

$$
w_a=\frac{m^{obs}_{a,0}-t_a^{coupled}}{P_0},\qquad
\hat m^{B1}_{a,s}=t_a^{coupled}+w_aP_s.
$$

최초 상태의 축별 참조 계량을 실제 의사결정 시점에 알고 있고 공차 및 configuration이 동일할 때만 사용할 수 있다. 최초 상태는 B1을 보정한 데이터이므로 held-out 오차 계산에서는 제외한다.

M — 4절의 트레일러/트랙터 모멘트와 축군 분담 모델. 공차 입력, 배치, 축군 구성은 고정하고 관측 후 임의로 α를 바꾸지 않는다.

각 측정 가능한 실제 축 a 및 평가 정차점 상태 s에서 다음을 계산한다.

$$
e_{a,s}=\hat m_{a,s}-m^{ref}_{a,s}\quad[\mathrm{kg}]
$$

$$
MAE=\frac{\sum_{a,s}|e_{a,s}|}{N_{axle}},\quad
RMSE=\sqrt{\frac{\sum_{a,s}e_{a,s}^2}{N_{axle}}},\quad
Bias=\frac{\sum_{a,s}e_{a,s}}{N_{axle}}.
$$

N_axle은 유효 개별 축–정차점 관측 수이다. 양의 잔차는 과대추정, 음의 잔차는 과소추정이다. 축군 MAE는 별도 N_group 분모로 계산하며 한 축과 그 축이 속한 축군을 같은 MAE에 중복 합산하지 않는다. 다음과 같은 합계 잔차와 변화량 잔차도 기록한다.

$$
e^{mass}_s=\sum_a\hat m_{a,s}-(m_R+m_T+P_s)
$$

$$
e^{\Delta}_{a,s}=(\hat m_{a,s}^{post}-\hat m_{a,s}^{pre})-(m^{ref,post}_{a,s}-m^{ref,pre}_{a,s}).
$$

차축 초과 판정(y)과 초과량(o)은 적용 가능한 개별 축 상한 L_{a,s} [kg]에 대해:

$$
y_{a,s}=\mathbf1(m^{ref}_{a,s}>L_{a,s}),\quad
\hat y_{a,s}=\mathbf1(\hat m_{a,s}>L_{a,s}),\quad
o_{a,s}=\max(0,m^{ref}_{a,s}-L_{a,s}).
$$

$$
OLR=\frac{\sum y_{a,s}}{N_{axle}},\quad
\widehat{OLR}=\frac{\sum\hat y_{a,s}}{N_{axle}},\quad
FNR=\frac{FN}{TP+FN},\quad FPR=\frac{FP}{TN+FP}.
$$

분모 0이면 N/A(정의 불가)라고 표시하고 0%로 대체하지 않는다. OLR은 관측 축–정차점 비율이지 트럭 수 비율이나 주행거리 위반율이 아니다. 실제 과부하 판정의 stop-level miss는 실제 위반 정차점 중 모델이 허용한 정차점 수의 비율이며, 차량 총질량·축군·하한·기타 안전 제약은 별도 실패율로 보고한다.

계량 불확도를 고려한 회색 영역은 실제 적용 기준 L±u_a [kg]로 표시한다. u_a는 사용 계량기의 검교정/계량 조건에서 얻은 값이다. 이 영역을 전체 관측에서 몰래 제거하지 말고 경계건 수 및 이를 제외했을 때의 별도 민감도 결과를 함께 기록한다. 현장 규정의 허용오차를 물리 모델의 자유 과적 허용량으로 쓰지 않는다.

### 7.2 실측 근사 사례의 재계산 (2024 팔레트 화물)

공개 Table 1의 연결 공차를 B0에 넣고, 남은 화물 22,400 kg을 5축에 동일하게 분배(축당 4,480 kg)한다. M은 원 논문의 계산값(반올림한 정수 kg)을 사용한다. 다음 표는 해당 자료를 바탕으로 본 보고서가 계산한 비교값이다. 출처: https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf

| 축 | 측정 적재 kg | B0 예측 kg | B0 잔차 kg | M 예측 kg | M 잔차 kg |
|---|---:|---:|---:|---:|---:|
| 1 | 7360 | 10660 | +3300 | 7112 | −248 |
| 2 | 10540 | 8140 | −2400 | 11048 | +508 |
| 3 | 6460 | 6120 | −340 | 6367 | −93 |
| 4 | 6460 | 6160 | −300 | 6367 | −93 |
| 5 | 6440 | 6180 | −260 | 6366 | −74 |

| 지표, N=5 | B0 | M |
|---|---:|---:|
| MAE [kg/축] | 1320 | 203.2 |
| Bias [kg/축] | 0 | 0 |
| 최대 절대 잔차 [kg] | 3300 | 508 |
| 예측 OLR | 1/5=20% | 0/5=0% |
| 관측 OLR | 0/5=0% | 0/5=0% |
| FNR | N/A (실제 과적 없음) | N/A |
| FPR | 1/5=20% | 0/5=0% |

절대잔차 기준 M은 B0보다 이 한 사례에서 약 84.6% 개선된다. 그러나 최대 508 kg의 잔차는 남고, 축군 tridem의 잔차는 19,100−19,360=−260 kg이다. 모든 과적을 탐지할 수 있는지는 관측된 과적이 하나도 없어 시험하지 못했다. 이 표의 결과는 논문의 입력을 고정하여 공개 계량과 비교한 회고적 현장 사례 재현이다. 진정한 전향적 held-out이 아니며 부분 하역 검증도 아니다. B1은 최초 적재 계량을 이용하면 동일 상태에 맞춰지므로 이 한 상태에서 B1 성능을 주장하지 않는다.

### 7.3 합성 held-out 후보 — 뒤쪽 화물을 제거하면 구동축 과적

다음 숫자는 **본 보고서가 설계한 합성 반례**이며 상용차 실측값이 아니다. NZTA의 지지점 계산과 DVSA의 diminishing load effect를 재현하기 위해 선정했다. 합성 기준의 차량 한도와 위치는 연구자 선택이다. 출처(방법의 근거, 수치의 실측 출처가 아님): https://www.nzta.govt.nz/resources/heavy-vehicle-selection-guide/calculating-axle-weights.html ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

모든 질량 단위 t(코드에서는 1000을 곱해 kg), 거리 단위 m. 킹핀을 트레일러 x=0으로 한다.

| 입력 | 값(합성) |
|---|---:|
| 분리 트랙터 조향 공차 S_0 | 5.5 t |
| 분리 트랙터 구동 공차 D_0 | 2.5 t |
| 트레일러 공차 kingpin T_K | 1.5 t |
| 트레일러 공차 tridem T_A | 5.0 t |
| tractor wheelbase L_R, fifth-wheel f | 3.6 m, 3.24 m |
| kingpin–bogie L_T | 8 m |
| 화물 A(여러 팔레트의 합성 CoG) | 14 t, x=3 m |
| 화물 B(뒤 overhang에 있는 여러 팔레트의 합성 CoG) | 4 t, x=10 m |
| 트레일러 내부 개별 축 분담 | 1/3씩(합성 가정) |
| 예시 개별 축 상한(조향, 구동, 트레일러 각 축) | 7.5, 11.5, 8 t |
| 예시 총조합 상한 / tridem 상한 / 트랙터 총중량 상한 / kingpin 상한 | 40 / 24 / 18 / 11.5 t |

화물 A,B가 트레일러에 물리적으로 들어가는 세부 팔레트 배치는 별도 검증을 전제로 한다. 본 예제의 수직 반력만을 검증하며 모든 적재 고정·차체·도로 조건까지 적합하다고 주장하지 않는다.

| 상태 | payload t | 화물 CoG m | kingpin K t | 조향 S t | 구동 D t | tridem A t | 총 t |
|---|---:|---:|---:|---:|---:|---:|---:|
| 연결 공차 | 0 | N/A | 1.5 | 5.65 | 3.85 | 5.0 | 14.5 |
| 출발/하역 전: A+B | 18 | 4.55556 | 9.25 | 6.425 | 10.825 | 15.25 | 32.5 |
| 첫 정차점 B 제거: A만 남음 | 14 | 3 | 10.25 | 6.525 | 11.725 | 10.25 | 28.5 |

계산에서 초기 H=82 t·m, 하역 후 H=42 t·m이다. B 제거로 총중량 −4 t, trailer bogie −5 t, kingpin +1 t, 조향 +0.1 t, 구동 +0.9 t가 된다. 구동축은 하역 전 허용 범위였지만 하역 후 225 kg 초과하며, 트랙터 합계도 18.25 t로 예시 18 t 상한을 250 kg 초과한다. 화물 B가 지지점 뒤에 있어 하역할 때 그 음의 kingpin 기여분이 제거된 것이 원인이다.

다음은 이 합성 정답을 대상으로 한 모델별 예측(kg, 트레일러 축 3~5는 대칭 가정으로 동일)이다. B0에는 공차, B1에는 공차 및 하역 전 계량만 제공하며 M에는 질량 및 기하를 제공한다. 모델은 하역 후 참조값으로 보정하지 않는다.

| 상태/축 | 합성 참조 | B0 | B1 | M |
|---|---:|---:|---:|---:|
| 전 / 조향 | 6425 | 9250 | 6425 | 6425 |
| 전 / 구동 | 10825 | 7450 | 10825 | 10825 |
| 전 / 트레일러 각 축 | 5083.333 | 5266.667 | 5083.333 | 5083.333 |
| 후 / 조향 | 6525 | 8450 | 6252.778 | 6525 |
| 후 / 구동 | 11725 | 6650 | 9275 | 11725 |
| 후 / 트레일러 각 축 | 3416.667 | 4466.667 | 4324.074 | 3416.667 |

| 비교 지표 | B0 | B1 | M |
|---|---:|---:|---:|
| 하역 후 MAE, N=5 [kg/축] | 2030 | 약 1088.9 | 0 |
| 하역 후 예측 과적 비율 | 1/5(조향을 잘못 경고) | 0/5 | 1/5(구동) |
| 하역 후 실제 과적 비율(합성 참조) | 1/5 | 1/5 | 1/5 |
| 하역 후 과적 FNR | 1/1=100% | 1/1=100% | 0/1=0% |
| 하역 후 과적 FPR | 1/4=25% | 0/4 | 0/4 |
| 하역 후 구동축 잔차 kg | −5075 | −2450 | 0 |

B0는 OLR 숫자만 보면 정답과 같지만 과적 축이 틀렸다. 그러므로 동일한 OLR만으로 모델을 채택할 수 없다. B1은 최초 상태 계량을 완벽히 맞춰도 화물 모멘트를 갱신하지 못한다. 위 합성 시험은 설계 수식과 정답 생성 원리가 동일하므로 모델 구조와 코드 회귀시험에만 쓰며, M의 실제 물리 정확도를 입증하지 않는다. 독립 시험 구현에서는 아래처럼 미지 반력의 선형방정식을 직접 풀어 참조를 생성하고 엔진의 증분식을 비교할 수 있다.

    # Python 3 + numpy, 단위 t/m, 합성 단위시험
    import numpy as np
    # 미지수 순서 K,A,S,D. 우변에는 자체 공차와 화물 모멘트 포함.
    # K+A=T_K+T_A+P; 8A=8*T_A+H;
    # S+D-K=S_0+D_0; 3.6D-3.24K=3.6*D_0.
    Q=np.array([[1,1,0,0],[0,8,0,0],[-1,0,1,1],[-3.24,0,0,3.6]],float)
    tare=np.array([5.65,3.85,5/3,5/3,5/3])
    limits=np.array([7.5,11.5,8,8,8])
    def reference(cargo):
        P=sum(m for m,x in cargo)
        H=sum(m*x for m,x in cargo)
        K,A,S,D=np.linalg.solve(Q,[6.5+P,40+H,8,9])
        return np.array([S,D,A/3,A/3,A/3])
    before=[(14,3),(4,10)]
    after=[(14,3)]
    y0,y1=reference(before),reference(after)
    w=(y0-tare)/18
    b0=tare+14/5
    b1=tare+w*14
    K=1.5+14-(14*3)/8
    A=5+(14*3)/8
    pred=np.array([5.5+0.1*K,2.5+0.9*K,A/3,A/3,A/3])
    for label,p in [('B0',b0),('B1',b1),('M',pred)]:
        y=y1>limits
        yh=p>limits
        print(label,'MAE kg',np.mean(abs(p-y1))*1000,
              'pred OLR',np.mean(yh),
              'FNR',np.sum(y & ~yh)/np.sum(y),
              'FPR',np.sum(~y & yh)/np.sum(~y))
    assert np.allclose(pred,y1)
    assert np.isclose(y1.sum(),28.5)
    assert y1[1]>limits[1] and y0[1]<limits[1]

코드는 합성 사례의 재현 명세이다. 실제 TAKT 소스코드나 실제 도크 계근으로 실행 검증한 것은 아니다.

### 7.4 진정한 held-out 실측 시험 및 반증 조건

**[제안]** 확보하지 못한 부분 하역 전후 짝을 새로운 실측으로 수집하여 블라인드 검증한다. 최소한 2개의 독립 차량 조합을 목표로 하나를 보정, 다른 하나를 held-out에 두며(표본수는 연구 선택이지 표준 아님), 가능하면 더 많은 차종과 서로 다른 정차점을 포함한다. 검증 세트에는 실제 법정 초과를 유발하지 않는 통제된 계량장 시험과 다양한 하역 순서를 포함하고, 계량에 근거해 합법 여부를 오프라인으로 비교한다. 과적의 양성 예시가 없으면 FNR은 계속 N/A이며 안전 판정의 성능을 확인했다고 주장하지 않는다.

| 시험 축 | 사전 고정할 판단 계약(제안) | 반증 또는 판정 유보 |
|---|---|---|
| 질량/모멘트 보존 | 합성 케이스마다 잔차가 코드 수치 허용오차 이내, 제거·추가·재배치의 부호 일치 | 어느 한 케이스라도 질량 이중 계상 또는 음의 접촉 지지값을 정상으로 승인하면 모델/구현 실패 |
| held-out 축별 예측 | 동일 관측에 대한 M MAE, bias, 최대 절대잔차, 변화량 잔차를 B0/B1과 비교 | M의 MAE가 더 낫지 않거나 특정 축군의 체계적 과소예측이 반복되면 채택 보류 및 가정 재검토 |
| 과적 탐지 | 계량 불확도 밖의 실제 과적 축을 놓치지 않는 보수적 출발 승인 규칙을 사전 등록 | 경계 밖 과적을 하나라도 허용하면 해당 승인 규칙 실패(안전 우선의 연구 선택); 양성 사례 없음은 검증 불가 |
| 축군/개별 축 분해 | 축군 합력과 개별 축 분담 결과를 별도 평가 | 축군 정확도만으로 개별 축 적합 주장 금지; lift 또는 suspension 변화에서 반복 불일치하면 분해 모델 부적합 |
| 실무 전이 | 트랙터 교체·배치 변화·관할별 제한에 대해 파라미터 출처와 버전을 고정 | 차종 변경마다 독립적으로 설명 못하는 계수를 사후 맞춰야 하면 범용 모델 주장 철회 |

계량기 오차보다 작거나 동등한 모델 오차를 목표로 하려면 해당 장비의 검교정 성적과 운영 목적에 따라 별도의 허용치를 사전 선택해야 한다. 모든 차종의 보편적 50/100/200 kg 모델 통과 한도는 **not found**. TCA의 ±2%와 98% 명세를 정역학 모델의 보편적 안전 인증값으로 전용하지 않는다. 출처: https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf

## 8. 벤더가 실제로 제공하는 기능과 학술 방법의 간극

| 벤더/기관 | 공개 기능 | 확인되지 않은 것 | URL |
|---|---|---|---|
| Scania, Vehicle Optimizer (VO) | 차량·트레일러 조합의 제원, 축하중, payload, 회전·안정성 계산. Bodybuilder용 도구 | 자동 부분 하역별 실측 비교 데이터, 내부 계산식 및 독립 정확도 not found | https://bodybuilder.scania.com/bbb-master/en/tools-and-services/the-vehicles-main-components.html |
| MAN Body Builder Management | MANTED 차체 제작 기술 지침 및 차축 하중 정보, 등록/로그인 필요 | 현재 상세 전문 및 내부 계산 검증 데이터 not found | https://www.man.eu/bodybuilder/en/bodybuilder/truck.html ; https://www.man.eu/bodybuilder/en/bodybuilder/portals.html |
| KRONE Trailerparts | 차량별 load distribution plan PDF 제공 안내, 주문·가격은 등록 필요 | 해당 개별 차량 문서와 데이터 재사용 조건 미확인 | https://www.krone-trailerparts.com/documents/load-distribution-plan |
| Hansatic, multi-stop distribution planning | 정차점별 배치 및 kingpin/bogie 하중을 배송지마다 확인한다는 공개 제품 설명 | 개별 축 분담/독립 계근 정확도·고객 원자료 not found. 공급자 주장이지 독립 성능 결과가 아님 | https://hansatic.com/en/solutions/multi-stop-distribution-planning |
| Truck-Stow (Jančár·Csenkey의 실사용) | 팔레트 배치와 CoG 모델링에 이용된 현장 사례 | 소프트웨어 코드·버전별 보정/최적화 알고리즘·원시 부분 하역 사례 not found | https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/ |
| TCA, OBM ecosystem | 호주 축군 계량 시스템 형식승인 및 제조사 목록 | 도크별 배송-하역과 화물 위치가 연결된 공개 원시 검증 데이터 not found | https://tca.gov.au/service-offering/on-board-mass-systems/ |

**확립된 차이:** 위 도구와 지침은 차량 제조사 제원, 적재분포도, 직접 계량 또는 차상 계량 정보를 서로 다른 목적에서 사용한다. 제조사 적재 계산기나 차상 계량 기능이 존재한다는 사실은 해당 도구가 모든 정차점의 개별 축 실제 질량을 정확히 예측한다는 증거가 아니다. Hansatic의 매 정차점 확인 기능은 vendor claim 수준이며 검증 결과나 산업 전체 사용률은 not found. Schmitz의 압력식 차상 표시조차 실제 축중 저울로 확인할 필요가 있음을 명시한다. 출처: https://hansatic.com/en/solutions/multi-stop-distribution-planning ; https://www.cargobull.com/en/-/media/project/scb-sites/scb-global-site/scb-global-images/betriebsanleitungen-ski/en_1465114_ski-man-de2gb-10370-3521.pdf

**[제안]** 학술 경로최적화에서 한 차량의 payload capacity를 하나의 상수로 다루는 모델과 비교하여, 현장 요구를 다음 층으로 구현한다. (1) 배차 후보 및 배송 시간창, (2) 실제 화물별 적재·접근 및 고정 제약, (3) 차종별 모멘트 계산, (4) 관할별 제한, (5) 출발 승인/재배치, (6) 계량과 사후 재판정. 이 계층화는 기존 보고서를 대체하지 않고 보완하는 설계 선택이다. 학술 방법 대비 현장 도구의 속도, 정확도, 최적화 성능 및 산업 채택률에 대한 독립 직접 비교 자료: not found.

## 9. TAKT 구현 순서와 남은 공백

**P0 — 물리 계산과 이벤트 분리.** cargo event에서 화물의 mass와 moment를 갱신하고, 차량/결합 구성 변경 시 전체 계산을 다시 한다. kg/m 단위 정규화, tare 중복 여부, kg 질량의 합, coupling load, lift axle, 축군/개별축 추정 수준을 로그로 남긴다. 미래 계량값을 계획 모델에 넣지 않는다.

**P1 — 차량별 LVP와 관할 규칙.** 독일·한국·미국의 확인된 일반 규칙을 해당 판의 실제 route-limit 세부 조사 후 버전별 적용한다. 확인하지 못한 체코·일본의 세부 규칙은 unknown으로 둔다. 차량 제조사 rating과 관할 한도를 둘 다 검사한다. 축상한만 만족하면 출발 가능하다는 판정은 피한다.

**P2 — 출발 전후의 추적 가능한 판정.** plan_id, cargo_position_version, tractor/trailer configuration, stop ID, 법규 출처/버전, 각 한도까지 남은 margin, 예상 axle/group 및 수정 조치를 저장한다. 차량 변경, 재배치, 빈용기 회수는 독립 이벤트로 기록한다. 기존 물류 시뮬레이터의 틱마다 동일한 정역학을 반복할 필요는 없고, 상태가 변하는 이벤트와 다음 출발 승인에서 재계산하는 것을 기본으로 한다(성능 실측은 not found, 설계 선택).

**P3 — 증거 레벨 별도 관리.** 현장 표본(2024 팔레트 사례)은 입력/계량/잔차를 재현하는 고정 테스트로, 합성 overhang은 코드의 불변 조건과 과적 판정의 반례로, 신규 전향적 부분 하역 계근은 물리 성능의 held-out으로 등록한다. 코드 단위시험 성공을 현장 검증 성공으로 승격하지 않는다.

**남은 한계:** 공개된 완전한 부분 하역 전후 계근 짝, 현지 실차 구성의 독립 측정, 차종별 개별 축 분담률과 타이어/바퀴 불균형, 도크 재배치 시간, 벤더의 독립 성능 비교는 not found. VDI 2026 전문과 MAN 현재 상세 제작 지침은 유료 또는 로그인 접근 제한으로 확인하지 못했다. 2025 팔레트 사례 전문 접근 실패도 명시하였다. 본 보고서의 합성 임계값, 지표와 도입 순서, 차량별 판정 구조는 사용자 대신 선택한 연구 설계이며 기존 TAKT 구현에 이미 들어 있다는 의미가 아니다. 실차 계량 시험은 수행하지 않았다.

## 10. 이 관점이 우리 사례에 바꾸는 것 — 권고와 출처 매핑

| 이 관점에서 바꿀 것 | 적용 요점 | 지원 원문 URL |
|---|---|---|
| 총중량 제한 → 정차점별 axle/group 및 최소하중 검사 | diminishing load와 실제 출발 상태 재확인 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.vdi.de/en/home/vdi-standards/details/vdi-2700-blatt-4-securing-of-loads-on-road-vehicles-load-distribution-plan |
| 단일 트럭 질량 → 트랙터, 트레일러, 화물 기여분 | 공차와 kingpin 전달을 분리; 중복 금지 | https://www.nzta.govt.nz/resources/heavy-vehicle-selection-guide/calculating-axle-weights.html ; https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf |
| 차량 유형별 대표 payload → 차량별 LVP/CoG 허용 영역 | 적재 위치·fifth-wheel·트랙터 교체 고려 | https://products.tatasteelnederland.com/sites/producttsn/files/TIS-0012%20Axle%20loads%20and%20weight%20distribution.pdf ; https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/WTL_01_001.2015-02.EN.pdf |
| 배차 시간과 물리 배치의 결합 | 계획과 실제 하역 순서, 재배치·재고정 및 승인 이벤트 | https://wp2.nhvr.gov.au/safety-accreditation-compliance/chain-of-responsibility/regulatory-advice/loading-and-load-restraint ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars |
| 모든 판에 동일 법규 → 관할별 rule pack | 독일·한국·미국 한도 분리 및 연속축 집합 확인 | https://www.gesetze-im-internet.de/stvzo_2012/__34.html ; https://law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lsJoLnkSeq=1032385005 ; https://ops.fhwa.dot.gov/Freight/publications/brdg_frm_wghts/index.htm |
| 표시 숫자=실측 → 출처와 불확도 분리 | 공인 저울·OBM·모델의 값을 별개로 기록 | https://www.industry.gov.au/sites/default/files/2019-03/weighbridgeoperatorsmanual.pdf ; https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://www.cargobull.com/en/-/media/project/scb-sites/scb-global-site/scb-global-images/betriebsanleitungen-ski/en_1465114_ski-man-de2gb-10370-3521.pdf |
| 과적률 하나 → 축별 잔차·FNR·FPR·stop miss | 실제 5축 계근 공개 사례와 합성 반례를 분리 | https://www.svetdopravy.sk/rozlozenie-zatazenia-naprav-pri-preprave-vapennocementovej-omietky-pripadova-studia/ ; https://www.svetdopravy.sk/wp-content/uploads/2024/12/PDF-2_2024.pdf |
| 현장 정확도 미확인 → 새로운 held-out 계량 | 동일 조합·화물 위치·부분 하역 전후 개별 축 관측; 독립 데이터 확보 후에만 현장 검증 승격 | https://tca.gov.au/wp-content/uploads/2021/11/Specification-OBM-System-FTS-v1.2.pdf ; https://www.industry.gov.au/sites/default/files/2019-03/weighbridgeoperatorsmanual.pdf ; 직접 조건 충족 공개 데이터: not found |
