---
id: X041-webgpt-practice
question_id: X041
domain: semiconductor-processes
source: webgpt-practice
title: 세정 후 자연산화와 공정 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #18 — 공정 사이 대기가 표면 상태를 변화시키므로 세정 완료 여부만으로 후속 공정 적합성을 판단할 수 없다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X041 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 세정 후 웨이퍼 표면의 시간 의존 상태 — 현장 실무·표준·벤더 관점

조사일: 2026-11-28. 범위: 노출된 결정질 Si 표면에 대해 세정, 린스, 건조, 장비 반출, 캐리어 보관, 이송, 다음 공정 투입 및 투입 직전 재처리의 경계. Deep Research 미사용. GitHub의 master 브랜치 research-loop/results/X041/webgpt.md(읽은 blob SHA: d90aa19ca7d3c83a8c06956b4a155999e1c4ba51)를 먼저 확인했다. 기존 보고서의 Miura 두 단계 반응식, Morita 공개 그림의 로그 적합 및 7일 건조 분위기 비교는 반복하지 않는다. 이번에는 표준화된 이벤트, 실제 큐타임 제약, FOUP 미세환경, 생산 장비와 계측 공급사의 공개 시험, 계측법의 차이, 재세정과 후속 공정별 자격판정을 다룬다. 일부 중복 문헌은 요청된 시드 확인 또는 새 검증에 꼭 필요한 경우에만 사용한다.

## 0. 결론과 채택 판정

현장에서는 **표면을 영구 clean으로 취급하기보다, 공정 사이 시간 제한(time link), 보관 분위기 관리, 다음 공정 직전 표면 준비 및 품질 측정의 조합**으로 문제를 관리한다. 시간 제한의 직접 목적은 제품 품질이며, 지나치게 짧은 제약도 재작업과 생산능력 감소를 일으킨다. INFICON FabTime 실무 안내: https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs ; 실제 Seagate Springtown 산업 적용 사례 Konstantelos et al., 2022 WSC: https://doi.org/10.1109/WSC57314.2022.10015364 .

이번 조사에서 TAKT에 추가할 것은 두께식 그 자체보다 다음 다섯 가지이다.

1. **웨이퍼별 공정 시간과 환경 시간의 분리:** SEMI E90·E157에 대응하는 실시간 이벤트로 실제 완료·시작, 슬롯, 레시피 단계, 물리 노출을 연결한다.
2. **FOUP을 이동 가능한 환경 챔버로 취급:** 질소 공급 여부가 아니라 실측 RH, O2, 유량, 도어 및 퍼지 이력으로 경계조건을 정한다. 공급 중단과 도어 개방은 독립 이벤트이다.
3. **표면 상태와 후속 공정 수용 조건의 분리:** HF-last, 산화막 잔류, dry clean, HMDS 등 준비 유형을 나누고, 에피택시·접촉 형성·레지스트 도포에 다른 입구 판정을 둔다.
4. **두 단계 검증:** 기상·액상 환경 예측부터 검증하고, 그 다음 산화막 등가두께 및 종단, 마지막으로 후속 공정의 실측 품질을 검증한다.
5. **큐타임 위반과 물리 초과를 별도 기록:** 실측 합격이라고 이미 정해진 큐타임을 자동 무효화하거나, 큐타임 이내라고 환경 고장에 의한 산화를 무시하지 않는다.

근거: SEMI https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards ; Entegris https://doi.org/10.1109/ASMC.2014.6846999 ; Brabant et al. https://doi.org/10.1016/j.apsusc.2008.06.025 ; MicroChemicals https://www.microchemicals.com/PRODUCTS/Photochemicals/Adhesion-Promoter/ . 위 항목은 우리 설계 제안이지 모든 현장에서 동일한 구현을 한다는 주장이 아니다.

판정: 이벤트·상태·계측 계약 채택 권고. 기존 보고서의 M1 및 M0e는 물리 후보로 유지하되 준비 조건별로 자격을 부여한다. 신규 단시간 기상 전이 검사에서는 환경 무시 모델을 기각하고 환경 의존 후보는 끝점 스크리닝만 통과한다. 단순 DO 비례식은 액상 전이 검사에서 기각한다. 독립 반응계수, 생산용 큐타임 값, 전 조건 원시데이터, DUV 레지스트 수율 함수는 not found. 정량 생산 예측 승인 보류.

## 1. 조사 범위, 출처 수준과 시드 확인

대상은 bare Si 또는 패턴 중 실제로 노출된 Si 영역이다. SiO2/SiN/금속/레지스트 위에 Si의 native oxide 법칙을 무조건 실행하지 않는다. 앞면·뒷면·패턴 노출영역별 상태가 필요하다. TAKT의 기본 공정에서 clean 다음에 resist coat가 있으므로, 예시로 흔히 공개되는 epi 전처리 큐타임을 그 구간에 그대로 넣지 않는다. 30초 틱 같은 물류 시간 단위를 공장 물리 모델에 강제하지 않고 SI 초를 사용하는 것은 이번 설계 선택이다.

증거 분류: [표준] 표준 발행기관의 공개 목적·범위; [실측] 방법과 측정 결과가 제시된 실험(산업 연구·시험기관 포함); [실무] 장비/공정 공급사 문서 또는 실제 배치·운영 사례; [벤더 주장] 제품 보증/홍보/특허 실시예로 외부 독립 검증은 별도; [가설/제안] 이 보고서의 모델·식·검증 기준; [미확인] not found. 특허의 공개 실험은 유용하지만 법적 청구범위 또는 일반화된 제품 성능의 보증으로 취급하지 않는다.

| 시드 | 확인 결과 | URL |
|---|---|---|
| Yasaka, Takakura, Sawara, Uenaga, Yasutake, Miyazaki, Hirose (1992), IEICE Trans. Electronics E75-C(7), 764–769 | 공식 초록 열람. XPS·FTIR-ATR, 결정면·도핑·수중 성장 차이. 현장 허용 큐타임 및 전문 수치표는 not found. | https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng |
| Henrion, Rebien, Angermann, Röseler (2002), Applied Surface Science 202, 199–205 | 직접 접속 403; 출판사 검색 인덱스 초록에서 비파괴 광학 및 전자 상태 계측과 산화 지연 확인. 전문·raw not found. | https://www.sciencedirect.com/science/article/pii/S0169433202009236 ; https://doi.org/10.1016/S0169-4332(02)00923-6 |
| Miura, Niwano, Shoji, Miyamoto (1996), Journal of Applied Physics 79(8), 4373–4380 | 직접 PDF 열기 429. 검색 인덱스의 원문 발췌와 서지, 동 저자의 Applied Surface Science 100/101, 454–459(1996) 초록 확인. 두 단계식과 상세 적합은 기존 보고서 참조. | https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://doi.org/10.1063/1.362670 ; https://doi.org/10.1016/0169-4332(96)00319-4 ; https://cir.nii.ac.jp/crid/1050001202727914752 |

검색은 SEMI·ISO·ASTM·NIST의 표준 범위, GEM300, FOUP door-off purge, wafer queue time, epi HF-last, dry preclean, UPW degassing, lithography adhesion, thickness-time vendor patent, 산업 배치 사례를 대상으로 했다. 아래는 공개 자료 확인 범위 내의 결과이며 유료 표준의 원문 전체나 고객사의 내부 레시피에 대한 검토는 아니다.

## 2. 표준과 실제 현장 운영: 두 종류의 시계

### 2.1 자동화·환경·계측 표준 매핑

| 표준 또는 기관 자료 | 공개 범위에서 확인한 내용 | 시뮬레이터 적용 / 확인하지 못한 것 | 공식 URL |
|---|---|---|---|
| SEMI E30, E40, E87, E90, E94 (GEM300 개요, SEMI 2022) | 제조장비 통신, 공정 실행/레시피, 캐리어, 기판 추적, 제어 작업 | 실제 wafer/lot/job/carrier 추적. 산화 속도나 특정 세정 후 최대 대기시간을 규정한다고 볼 근거 not found. | https://www.semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards |
| SEMI E90-0726, Substrate Tracking | 장비 내부 기판·위치·배치 정보 관리 서비스; 호스트가 기판 정보를 관리 | substrate ID와 위치 인계. FOUP 밖으로 나온 이후에도 공장 상태가 유지되어야 한다는 설계 근거. 공개 범위에서 물리 산화 상태의 표준 필드 not found. | https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking |
| SEMI E157-1125, Module and Substrate Process Tracking | recipe step 단위 시작/종료, process job·recipe·대상 기판과 trace 연결; 연속 처리 및 동시 처리 | HF 종료, 린스, 건조 등 실제 단계 종료 시각을 장비가 제공할 경우 사용. 모든 장비가 실제 HF 접촉 종료 및 모든 센서 값을 제공한다는 근거 not found. | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| SEMI E151, E160, E120, E125, E134, E164 (공식 I&C 목록) | 데이터 품질, 장비 데이터 수집/자기 설명 및 공통 메타데이터의 표준 계열 | 관측 품질 플래그 및 센서 메타데이터 연계 후보. 세부 메시지·필드는 유료 전문 not found. | https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI F63-1224, F75-0521 | 초순수 공급 품질 기준 설정 및 사용점(POU)까지의 감시 안내, F63 범위는 32 nm 이하 제품 제조 시설을 포함 | DO, 온도, 공급/사용점 구분. 가이드 숫자 표 전문 not found; 아래 벤더 DO 값은 SEMI 허용치가 아니다. | https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing ; https://store-us.semi.org/products/f07500-semi-f75-guide-for-quality-monitoring-of-ultrapure-water-used-in-semiconductor-manufacturing |
| SEMI E47.1, E57, E62 관련; M31 공개 페이지 | FOUP 등 캐리어의 기계적 인터페이스 계열; M31은 출하용 FOSB이며 IC 제조 중 사용 목적이 아님 | 출하 박스와 공정용 FOUP을 구분. E47.1 일부 판본은 Inactive로 표기; 현행 purge 성능 기준으로 전용 금지. | https://store-us.semi.org/products/m03100-semi-m31-specification-for-mechanical-features-of-front-opening-shipping-box-used-to-transport-and-ship-300-mm-wafers |
| ISO 14644-8:2022 | 공기 화학 청정도(ACC)의 평가, 물질별 농도 g/m³ 및 시간 고려; 공개 범위 10^0~10^-12 g/m³ | 공기 화학 오염 관측의 분류. 입자 등급을 RH/O2 또는 native oxide 품질로 치환 금지. | https://www.iso.org/standard/76890.html |
| ISO 14644-10:2022 | 고체 표면 화학 청정도 평가; 오염 발생 과정, 시간 의존 영향 및 운송/취급 과정은 범위에서 제외 | 계측 계약과 시간 진화 모델은 별개. 표준 준수만으로 표면 노화 모델이 검증되지는 않는다. | https://www.iso.org/standard/76891.html |
| ISO 14701:2018 (기존 조사와 중복) | XPS에 의한 Si 산화막 두께 측정의 표준 범위 | 측정 기하·방법 ID 고정. 극초기 sub-monolayer에 일반 표준 불확실도를 자동 대입하지 않는다. | https://www.iso.org/standard/74818.html |
| ASTM F576-00, ellipsometry test method | 공개 검색 결과에서 막 두께 및 굴절률, 측정 파장·각도, 해의 비유일성·국소 변동 주의 확인 | 과거 측정법의 근거. 현행 여부 및 전문 직접 확인 실패, 현행 준수 표준으로 단정하지 않는다. | https://store.astm.org/f0576-00.html |
| NIST SRM-2530, Candela et al. (1988), NBS SP 260-109 | 타원측정 기기 평가용 표준물질 보고서 및 서지; 50/100/200 nm 표준막은 초박막 자연산화막 자체의 정확도 보증과 다름 | 표준 시편 기기 교정, 별도로 native oxide 범위의 교차 검증 필요. 이 수치는 보고서 공개 검색 초록 기준이며 인증서 원본 최신 상태 not found. | https://doi.org/10.6028/NBS.SP.260-109 ; https://www.nist.gov/publications/standard-reference-materials-preparation-and-certificaiton-srm-2530-ellipsometric |

SEMI 표준 공개 초록은 목적과 범위 확인에 사용했다. IEC, VDA, VDI, SAE에서 이 특정 Si native oxide 대기 성장률이나 전 공정 공통 Q-time을 직접 규정한 적용 표준은 공개 조사에서 not found. 표준 전체를 검토했다고 주장하지 않는다. 관련 표준이 없다는 보편 명제도 아니다.

### 2.2 관리 시간 Q와 물리 노출 시간의 분리

[실무] INFICON FabTime은 lot의 선행 공정 종료에서 후행 공정 시작까지 허용 시간(time link)을 두고, 위반 시 재처리로 인해 선행 장비에 부하가 추가되는 사례를 설명한다. 시간제약이 과도하거나 설비 다운이 발생하면 병목 및 재작업의 악순환이 나타날 수 있다. https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs .

[실무 사례] Ioannis Konstantelos, Johannes Wiebe, Robert Moss, Sebastian Steele, Dennis Xenos(Flexciton), Tina O'Donnell, Sharon Feely(Seagate), 2022, Winter Simulation Conference, Fab-Wide Scheduling of Semiconductor Plants: A Large-Scale Industrial Deployment Case Study. Seagate Springtown에서 time link, reticle, 흐름 제한 등과 함께 공장 전체 스케줄링을 시험했다. 공개 초록에서 사이클타임 및 수동 개입 개선의 방향을 확인했으나, Si native oxide 특화 효과나 그 생산 레시피의 Q-time 값은 not found. https://doi.org/10.1109/WSC57314.2022.10015364 ; https://www.informs-sim.org/wsc22papers/at_a_glance.html .

[제안] 각 time link l과 wafer i에 대해 다음을 정의한다.

$$
Q_{il}=t_{B,i}^{actual}-t_{A,i}^{actual},\qquad
S_{il}=L_l-(t_{now}-t_{A,i}^{actual}),\qquad
\widehat S_{il}=L_l-(\widehat t_{B,i}-t_{A,i}^{actual}).
$$

A는 해당 링크의 선행 종료, B는 후행 시작, L_l은 승인된 제품/레시피 최대 허용시간(s), S는 현재 잔여시간(s), 예측 잔여시간은 예상 시작 시각 기반(s). 링크별 시작·종료 이벤트 정의를 레시피가 소유해야 한다. 공급사 문서의 예시는 bake 완료를 관리할 수도 있으므로 모든 공정에서 B가 start라고 강제하지 않는다. 위 정의는 표준 수식이 아닌 time link 운용의 구현 제안이다.

물리 노출은 별도의 이력으로 계산한다.

$$
t_{air,i}=\sum_j 1_{\{phase_j=air\}}\Delta t_j,\qquad
u_i=\sum_j g(T_j,p_{w,j},p_{O2,j},prep_i)\Delta t_j.
$$

t_air는 공기 노출 총 초, u는 참조 조건 환산 초, g는 무차원 모델 가설. 낮은 RH, 질소, 진공, 도어 전환의 차이는 g 또는 동적 반응계수에 반영한다. 단순 t_air나 u만으로 모든 준비·액상·고온 조건의 상태를 표현할 수는 없다. 출발점 근거: FOUP 미세환경 https://doi.org/10.1109/ASMC.2014.6846999 ; 수분·산소 영향 https://doi.org/10.1149/1.1946487 .

### 2.3 디스패치 시점 입력 계약

| 객체 | 필수로 남길 입력/단위 | 확보 경로 및 누락 처리 |
|---|---|---|
| WaferSurface | wafer ID, 영역 ID, exposed material, 결정면, 도핑, 준비법, 레시피 버전, x_ox(nm), H/OH/oxide/organic-terminated 상태 또는 unknown | 장비·제품 이력, 마지막 직접 측정 또는 모델 추정. 세정 성공과 x=0을 동일시하지 않는다. |
| ProcessEvent | HF end, rinse end, dry end, tool unload, FOUP close/open, purge start/stop, load-lock pump-down, wafer pick/place, 실제 next recipe start/end, 시각(s), 장비/모듈/레시피/기판 ID | E90·E157 매핑. 장비 보고 원시 시간과 호스트 수신 시각을 분리; 늦은 이벤트는 상태 재계산. |
| CarrierEnvironment | carrier ID, slot, door, purge gas, Q(L/min, 기준 조건 기록), O2(mol fraction 또는 ppmv), RH(%), T(K), P(Pa), dew point(K), 센서 위치·교정·시각 | RH/O2 각각 측정, 필요시 슬롯별 추정. 공급 순도와 내부 실측값을 분리; 센서 없으면 unknown. |
| LiquidBoundary | UPW DO(ppb 또는 µg/L 등 명시), 온도, 사용점 ID, 용액/린스·건조 준비 분류 | F63/F75 관측 계약. 공급수와 약액 희석 후의 DO를 혼동하지 않는다. |
| ProcessAcceptance | time link ID/L(s), x 범위(nm), 종단/접촉각/품질 기준, 자격 버전, 재처리 경로 | 제품·후속공정에서 따로 승인. 공개 산업 보편 x_limit, L not found. |
| Decision | predicted start, predicted x와 예측구간, Q 위반 위험, 물리 초과 위험, 후보 행동, 근거 ID | 미래 추정치; 실제 물리 상태를 미래로 진행하지 않는다. |

출처: https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/f07500-semi-f75-guide-for-quality-monitoring-of-ultrapure-water-used-in-semiconductor-manufacturing ; https://doi.org/10.1109/ASMC.2014.6846999 . 표의 필드명은 모두 TAKT 설계안이며 표준의 정확한 메시지명을 전사한 것이 아니다.

## 3. FOUP: 환경 자체를 상태로 모델링해야 하는 이유

### 3.1 실제 장비 시험과 수치

H. P. Wang, S. C. Kim, B. Liu (2014), 25th Annual SEMI Advanced Semiconductor Manufacturing Conference, pp.120–124, Advanced FOUP purge using diffusers for FOUP door-off application, DOI https://doi.org/10.1109/ASMC.2014.6846999 . Entegris의 동일 시험에 관한 2014년 6월 Zero Defects p.4 공개 그래프 화면을 직접 확인했다: https://www.entegris.com/content/dam/web/resources/zero-defects-newsletter/newsletter-zd-7650-0614-asia.pdf .

| 항목 | 자료에서 확인한 값 | 적용 제한 |
|---|---|---|
| 실험 조건 | 질소 purge, 그래프 표기 100 L/min/port, 미세환경 유속 0.4 m/s, 압력 2.5 Pa | FOUP 전체 유량으로 100 L/min을 쓰면 안 됨. 압력은 해당 시험의 미세환경 표기이며 절대압 2.5 Pa라는 뜻으로 사용하지 않는다. |
| 측정 | slot 01, 13, 25; 각 wafer front/left/right/back의 RH; Dickson TK550 로거 | 한 지점 평균으로 전체 슬롯을 대표하지 않음. |
| 기존 방식, door-open | 그림에서 slot 01/13이 대략 40~50% RH 유지, slot 25는 약 30~35%까지 감소 | 그래프 근사 판독, 원시 시계열 not found. |
| 개선 diffuser | 자료 본문 결론: door-off purge 중 모든 슬롯 10% RH 미만 환경. 그림의 개선군은 180 s에 purge 시작, 480 s에 중단; 이후 RH 재상승 | 공급사 시험 결과. 개선군 그래프 제목 일부에 without Diffusers라고 쓰여 있지만 본문·그림 묶음 설명은 with diffusers임. 표기 불일치가 있어 개별 곡선 모델 적합은 보류. |
| purge 종료 | 그림에서 약 480 s 이후 급격히 RH가 상승, 600 s 무렵 일부 위치 약 40% RH | 해당 door-open 시험의 근사값이며 닫힌 FOUP 저장에 전용 금지. |

이 시험은 **습도 시간곡선**이지 산화막 두께곡선이 아니다. FOUP의 RH/O2 예측이 맞아도 웨이퍼 산화 모델까지 검증된 것은 아니다. 그래프 원문은 위 PDF p.4. 벤더는 폐쇄된 FOUP에서 효과적인 방식도 개방 시 EFEM 하강 유동의 와류 때문에 실패할 수 있다고 설명한다. 같은 장비에서도 door state에 따라 환경 전달함수를 다르게 해야 한다.

Entegris의 추가 실무 안내는 캐리어의 재료·실링·필터 및 퍼지 기능의 관리가 중요하고, 저장·이송·장비 개방 중에도 물과 산소를 관리해야 한다고 설명한다. 캐리어 상태를 자산 ID와 연결하라는 설계의 근거이며 제품별 산화율 수치 근거는 아니다. https://blog.entegris.com/yield-advantages-through-maintaining-and-upgrading-foup-populations?hs_amp=true .

참고로 중국과학원 IME에 게시된 산업 미세환경 기술 기사(2010, 직접 열기 502, 검색 인덱스 발췌만 확인)에서는 A300 FOUP을 25°C, 45% RH에 충분히 노출시킨 후 35 L/min 질소로 130 s 퍼지해 RH 1%까지 내린 시험이 소개된다. 공급 중지 10 min 후 약 7%, 2 h 후 약 20%로 재상승했다고 한다. 원문 화면과 원시 측정값 not found. 따라서 수치를 생산 기본값으로 채택하지 않고 공급 중단 회복 형태를 시험할 후보로만 둔다. https://english.ime.cas.cn/ns/es/201001/t20100108_49906.html .

### 3.2 경계조건 소형 모델 — 공정 공통 물리 엔진 후보

[제안, 물질수지 유도] 등온·등압, 이상기체, 내부가 잘 섞이는 단일 구역을 가정하고 수증기와 산소에 대해 각각 별도 보존식을 계산한다.

$$
\frac{dc_m}{dt}=\frac{Q_p}{V}(c_{m,in}-c_m)+\frac{Q_\ell}{V}(c_{m,ext}-c_m)+\frac{J_m}{V}.
$$

m은 물 또는 O2, c는 mol/m³, V는 실제 내부 기체 용적(m³), Q_p는 실제 부피 유량(m³/s), Q_l은 외기 혼입의 등가 유량(m³/s), J_m은 벽 및 적재 웨이퍼 등에서 방출되는 순 몰수(mol/s). Q는 동일 T/P 기준으로 변환해야 한다. 기체 유입·유출이 부피 균형을 이루며 반응 소모를 무시할 때의 모델이다. 센서의 ppmv는 몰분율이고 RH는 포화수증기압의 비이므로 동일 단위가 아니다.

$$
p_m=c_mRT,\quad y_m=p_m/P,\quad RH=100\,p_w/p_{sat}(T).
$$

R은 기체상수(J mol^-1 K^-1), T는 K, P와 p_m은 Pa, y는 몰분율. 순수 수증기 포화압 함수 p_sat은 별도 검증한 물성 라이브러리에서 취한다. 이 식은 정의와 이상기체 가정에서 도출한 것이며 SEMI 표준 공식이 아니다. 센서 데이터가 보이면 모델 대신 관측을 경계로 사용할 수 있다.

구간 내 계수와 환경이 일정하면 a=(Q_p+Q_l)/V(s^-1), c_inf=(Q_p c_in+Q_l c_ext+J)/(Q_p+Q_l), 정확한 갱신:

$$
c(t+\Delta t)=c_\infty+[c(t)-c_\infty]\exp(-a\Delta t).
$$

a=0인 경우 c'=c+J Δt/V. J가 벽면에 저장된 물의 양에 따라 변화하거나 포화가 발생하면 상수 J 가정이 깨진다. 벽면 저장량 W(mol)을 추가하고 J=k_des W-k_ads c, dW/dt=-J로 확장할 수 있다. k_des는 s^-1, k_ads는 m³/s. 이때 내부 기체와 벽 사이 교환은 총 물질수지에서 상쇄되어야 한다. 이 식과 계수는 보고서 자체 제안이며 실제 FOUP 독립 계수의 공개 수치는 not found.

도어 개방/차단 및 슬롯 차이를 설명하지 못하면 multi-zone 또는 계측된 trace 재생으로 전환한다. Entegris의 위치별 RH 곡선과 혼입 문제 https://doi.org/10.1109/ASMC.2014.6846999 ; Hu, Huang, Fu (2016), Applied Thermal Engineering 108, 951–957, 450 mm FOUP의 CDA purge 및 vacuum 실험은 purge의 지수형 RH 감소와 진공의 별도 선형 상관을 제안했다. 해당 실험 대부분의 95% 습도 제거는 180 s 이내, 360 L/min diffuser 또는 진공의 최단 결과는 90 s였다. 이것은 450 mm 시험 장비의 결과로 질소 300 mm FOUP의 산화율과 무관하다. https://doi.org/10.1016/j.applthermaleng.2016.07.059 .

[운영 지표 제안] 같은 정의와 T/P 하에서 습도 제거율

$$
\eta_w(t)=\frac{c_w(0)-c_w(t)}{c_w(0)-c_{w,in}},\qquad
t_{95}=\inf\{t:\eta_w(t)\ge0.95\}.
$$

분모는 초기 농도에서 공급 농도까지의 제거 가능량(mol/m³). 상대습도로 계산하려면 T가 일정하고 동일 기준이어야 한다. 위 450 mm 연구의 95% 수치와 우리 정의를 비교하기 전에 원문의 분모를 확인해야 한다(전문 수식 not found). 폐쇄 purge, door-open purge, purge-off, 이동을 각각 검증한다.

### 3.3 웨이퍼 표면의 반응과 환경 연결

[제안] 기존 보고서의 두 단계 후보는 h=정규화 H 종단 신호 비율, q=초기 산화 전환 분율(무차원), x=등가두께(nm)를 사용하는 방식이다. 이번 실무 관점에서는 이 반응의 외부 입력을 ambient label이 아닌 실제 계측값과 준비 이력으로 바꾼다.

$$
\dot h=-k_1(z,prep)h,\qquad \dot q=k_2(z,prep)(1-h-q),\qquad
x=x_b+(x_s-x_b)q.
$$

k_i는 s^-1(기존 보고서의 h^-1을 초로 환산), z=(T,p_w,p_O2,phase,...)이다. x_b는 초기 등가두께, x_s는 해당 초기 모델의 포화 두께; nm. 0≤q≤1-h≤1. 미우라 모델의 개념 근거: https://doi.org/10.1063/1.362670 . x_s를 보편 한계로 사용하지 않는다. 액상, 산화성 세정, dry preclean, HMDS, 고온은 별도 전이 모델. 계수의 생산라인 직접 측정값 not found.

벤더의 단순 경험곡선을 사용할 때 비교 후보로 제한된 조건에서 포화형

$$
x(t)=x_\infty-(x_\infty-x_0)e^{-kt}
$$

또는 로그형

$$
x(t)=x_0+a\ln(1+u/\tau),\qquad
\dot x=\frac{a\,g}{\tau+u}
$$

를 둔다. k(s^-1), x_infty, x0, a(nm), u 및 tau(s), g 무차원. 전자는 초기 빠른 성장/둔화를, 후자는 시간에 따른 성장률 감소를 표현하는 자체 비교식이다. 초기 H 소실에 따른 지연 또는 계단을 자동 설명하지 않는다. 실측 모형 식별 필요성의 근거: Applied Materials의 준비 조건별 시간곡선 https://patents.google.com/patent/US7780793B2/en ; Balazs의 초기/장시간 관측 https://doi.org/10.1149/1.1946487 . 온도에 Arrhenius 관계를 도입하려면 동일 준비 및 수증기·산소 분압에서 독립 온도 실험을 해야 한다. 현장 활성화에너지, 습도 반응 차수, pressure dependence, saturation map은 not found.

## 4. 산업 측정값: 준비법, 분위기, 온도 및 다음 공정

### 4.1 공개 산업 측정/사례의 수치 대조

| 자료 및 증거 유형 | 조건 | 결과 및 분모 | 사용 제한 | URL |
|---|---|---|---|---|
| Robert H. Pagliaro Jr., Mitchell L. Doty, Diane M. King, ASM America, 2003, US6620743B2 [벤더 특허] | 일반 HF-last와 최적화한 세정·in-situ rinse·고순도 가스 건조 비교 | 일반 HF-last 약 20 min부터 재산화 및 5–7 Å(0.5–0.7 nm) 재형성이라는 배경 서술; 개선 표면은 3일 초과 공기 노출 후 1 Å 미만, 8일 안정성을 주장 | 초기 20 min에 이미 0.5–0.7 nm라는 정확한 시간점은 아님. 실시예 및 특허 주장; 습도·분산·두께 원시점 not found. | https://patents.google.com/patent/US6620743B2/en |
| Haichun Yang, Xinliang Lu, Chien-Teh Kao, Mei Chang, Applied Materials, 2010, US7780793B2 Fig.6 [벤더 실험] | A wet HF, B/C 다른 dry plasma, D/E 개선 passivation, 이후 공기 약 22°C | 5h A/B/C >0.5 nm, D/E <0.5 nm; 10h >0.7 vs <0.6 nm; 15/20/25h >0.8 vs <0.6 nm; 30h 약 0.9 nm 이상 vs <0.7 nm | RH/측정법/반복·개별값 not found. 기상 조건 동일하지만 준비법이 다름. 특허 텍스트의 근사 부등식. | https://patents.google.com/patent/US7780793B2/en |
| P. Brabant, J. Ferrara, B. Pagliaro, K. Weeks, M. Rittgers, R. Scott, Y. Zhang, T. Landin, T. Irving, J. Spear, J. Italiano, S.G. Thomas, 2008, Applied Surface Science 255, 1741–1743 [산업 공정 시험] | Si(100), 100:1 HF, in-situ degassed DI rinse(공개 본문 발췌 10 ppb DO), lab ambient 22–25°C, RH 35–40%, 이후 H2 pre-bake 2 min, 850 또는 900°C, 10 Torr | 최대 96 h 큐타임 뒤 SIMS 검출 한계 미만의 계면 O를 얻음. 반면 약 100 h에서는 대부분의 wet clean 조건에서 >1 monolayer, 저자 환산 3 Å 상당의 재산화가 관측됨 | 96 h는 **후속 bake 포함 공정**의 성공이지 96 h 산화 0의 뜻이 아님. SIMS의 정확한 DL 및 전체 그래프 수치 not found. | https://doi.org/10.1016/j.apsusc.2008.06.025 ; https://www.sciencedirect.com/science/article/abs/pii/S0169433208014074 |
| Fuhe Li, Marjorie K. Balazs, Scott Anderson, Air Liquide–Balazs Analytical Services, 2005, J. Electrochem. Soc. 152(8), G669 [시험기관 실측, 기존 보고서와 중복; 이번 신규 단시간 검증에만 사용] | HF 후 UPW 2–3 s 잔류 세정, 공기 23°C RH~40%, 10 min; N2 glove box O2 0.5%, 수분 <0.1% | Fig.5 공기 약 0.055 nm, N2 거의 0.001 nm 이하 수준(그림 근사; 검출/정량 한계 고려). Fig.4 10 min UPW DO 6–7 ppm ~0.13 nm, 1 ppm ~0.07 nm, <0.5 ppm <0.01 nm | 추출 SiO2 등가막; 기상 시험 시편의 잔류수분이 실제 공장 건조보다 많을 수 있다고 저자가 명시. 질소 내 수분은 RH가 아닌 기체 함량. | https://doi.org/10.1149/1.1946487 ; https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| Robert Pagliaro, 2017, Solid State Technology Nov/Dec, pp.27–30 [벤더 산업 기사] | APET TeraDox, UPW 및 약액 탈기; Fig.2 DO 1 ppb vs 0.1 ppb; Fig.4 40 ppt, 400 ppb, 약 2 ppm 등 준비 비교 | 저자 보고 <100 ppt DO 능력; 일부 저온 응용 적어도 8 h Q-time 주장. Fig.4는 Q-LIC SRV(cm/s) 대 시간이지 두께가 아님. | 저자 공급사 관련 기술 이해관계. 원시 두께 시계열, 독립 성능보증, 초기 SRV(일부 군 6.5 h 이전) not found. | https://www.semiconductor-digest.com/wp-content/uploads/2020/02/SST-Nov-Dec-2017.pdf |
| Applied Materials Siconi 보도자료, 2005-09-20 [벤더] | 진공 내 건식 화학 preclean, Ni silicide 형성 전 | 산화 Si 제거 및 wet clean 큐타임 제한 감소/제거를 제품사 주장 | 성장률, 최대 진공 대기시간, 잔류 O2/H2O 및 손상·선택비의 완전한 수치 not found. | https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-breakthrough-interface-engineering/ |
| Brabant et al., 2013, Journal of Crystal Growth, RPCVD Si epitaxy moisture study [산업 연구] | 상용 single-wafer RPCVD, p-Si(100), HF clean에서 load lock까지 <1 h; chamber와 gas source 수분 관리 | 공개 출판사 본문 발췌에서 계면 O >5×10^13 atoms/cm²이면 성장 개시 감소 가능, >5×10^14이면 성장 중단 가능이라는 문헌 기반 설명 | 계면 산소 면밀도 기준이지 native oxide 기하학적 두께나 DUV 기준 아님. 온도 및 공정 장치에 국한. 전문 세부 데이터 not found. | https://www.sciencedirect.com/science/article/pii/S0022024813004399 ; https://www2.mathesongas.com/pdfs/nanochem/Moisture%20requirement%20RPCVDSiepitaxy-Brabant.pdf |

단위: 1 Å=0.1 nm. 물의 ppm/ppb/ppt는 원문 표기 그대로 남겼으며, 질량분율인지 용액 질량농도인지 계측기 자료를 확인한 후 mg/L 또는 µg/L로 변환한다. 기체 ppmv와 액체 DO의 ppm을 섞지 않는다. 이 표는 서로 다른 장비 및 측정법의 결과 모음이며 동일 소재상수의 범위로 취합할 수 없다.

### 4.2 관측 두께 변화율과 절대 두께는 다르다

[정의] 두 직접 측정점에서 구한 평균 증가율은

$$
\bar r_{12}=(x_2-x_1)/(t_2-t_1)
$$

이며 nm/h 또는 nm/s. x0=0 가정의 x/t는 실제 순증가율과 다르다. 4.1 Li Fig.5의 10 min 공기 등가막 0.055 nm를 x0=0으로 가정해 계산한 겉보기 평균값은 약 0.33 nm/h, 산소화 UPW 0.13 nm는 약 0.78 nm/h이다. 이것은 10 min 한 구간의 평균이며 장시간 선형 성장 계수가 아니다. 자료: https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf .

Yang의 특허에서는 약 30 h 공기에서 준비군 간 보고된 두께 차이가 약 0.2 nm 이상이다(0.9 이상 대 0.7 미만의 차이, 근사 부등식). 모든 준비법에 동일한 초기막·속도식을 사용하는 모델은 이 조건을 재현하지 못한다. 하지만 그 차이를 30 h로 나눈 값을 독립 반응계수라 부르지는 않는다. https://patents.google.com/patent/US7780793B2/en .

### 4.3 무엇이 확립되어 있고 무엇이 아직 논쟁/미확인인가

| 질문 | 판정 | 근거 |
|---|---|---|
| 세정 후 대기 중 표면이 변하는가 | [확립] 공개 실험과 장비 공급사의 처리 전략이 일치 | https://doi.org/10.1149/1.1946487 ; https://patents.google.com/patent/US7780793B2/en |
| 준비법이 같은 공기에서 차이를 만드는가 | [산업 실측 보고] Yang의 비교, Brabant의 전처리 비교. 구체적인 원인별 정량 분해는 미확인. | https://patents.google.com/patent/US7780793B2/en ; https://doi.org/10.1016/j.apsusc.2008.06.025 |
| RH와 O2가 중요하다는 사실과 함수 형태 | [확립된 방향/가설] 건조 저산소에서 초기 성장 감소; 물과 O2의 개별 차수·상호작용은 not found. 두 변수가 함께 바뀐 시험에서 인과를 분리할 수 없음. | https://doi.org/10.1149/1.1946487 |
| 온도 의존성 | [범위 제한] 산업 데이터에 22°C, 22–25°C 등 조건은 있지만 T만 바꾼 동일 준비/동일 분위기의 독립 계수 not found. bake 온도는 실온 노화 온도가 아님. | https://patents.google.com/patent/US7780793B2/en ; https://doi.org/10.1016/j.apsusc.2008.06.025 |
| H 종단 및 SiO2 두께의 관측 일치 | [미확인/불일치 보고] Brabant는 XPS와 Si cap/SIMS 실험이 잘 상관되지 않았다고 보고. H 종단과 계면 산소는 별도 관측량. | https://doi.org/10.1016/j.apsusc.2008.06.025 |
| 모든 native oxide를 나쁜 상태로 볼 수 있는가 | [부적절한 일반화] epi·contact에는 산화막이 문제지만, resist 준비에서는 산화 표면의 OH와 HMDS가 작용하는 별도 경로가 있음. | https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-breakthrough-interface-engineering/ ; https://www.microchemicals.com/PRODUCTS/Photochemicals/Adhesion-Promoter/ |
| 한 개의 표준 Q-time과 포화 두께가 있는가 | [not found] 공개 사례마다 다름. 보편 Q-time이나 x_inf/활성화에너지 없음. | https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs ; https://doi.org/10.1016/j.apsusc.2008.06.025 ; https://patents.google.com/patent/US7780793B2/en |

## 5. 다음 공정이 실제로 받는 상태: 계측의 계약

### 5.1 생산측 관측량과 연구측 관측량

| 계측 | 출력/단위 | 현장 사용 및 한계 | 출처 |
|---|---|---|---|
| Spectroscopic ellipsometry 또는 반사율 | optical model thickness(nm), Psi/Delta, 광학상수 | 비파괴 후보. KLA Filmetrics의 Si 광학상수 안내도 매우 얇은 막에서 native oxide를 고려할 필요를 명시. 모델 광학상수와 기준 시편 보존. | https://www.filmetrics.com/products/instruments/refractive-index-database/si/silicon |
| XPS/ARXPS | 산화 상태별 피크 면적, 산화막 등가 두께(nm), 측정 기하 | 기준·교차검증. 측정 장비 이송 자체가 공기 노출을 늘릴 수 있음. | https://www.iso.org/standard/74818.html ; https://doi.org/10.1016/j.mee.2007.04.149 |
| ICP-MS + 화학추출 | SiO2 등가막(nm), 면적당 추출량 | Air Liquide–Balazs의 분석법은 0.1 Å 수준 해상도를 보고. 200 mm 단면 314 cm² 가정 용액 DL 환산 0.003 Å, PQL 0.03 Å; 이는 전체 공정 오차가 아님. 파괴적 분석으로 동일 wafer 재사용 검증과 분리. | https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| SIMS after epitaxial cap | 계면 산소 면밀도 atoms/cm², 검출한계 | 실제 후속 처리 뒤 잔류 O 판정. 공기 중 미처리 표면 두께의 직접 등가값이 아님. | https://doi.org/10.1016/j.apsusc.2008.06.025 |
| FTIR 계열 | Si–H/OH 신호 또는 정규화 비율 | 종단 상태의 교정 후보. 제품 전수 실시간 계측 적용률 not found. | https://doi.org/10.1063/1.362670 |
| Q-LIC SRV | 표면 재결합 속도 cm/s | TeraDox 기사에서 surface preparation에 따른 구별 제시; 여러 오염·거칠기에도 반응. 산화막 nm로 역변환할 보편 함수 not found. | https://www.semiconductor-digest.com/wp-content/uploads/2020/02/SST-Nov-Dec-2017.pdf |

측정 장치 벤더/산업 공동 연구: B. Pélissier, H. Kambara, E. Godot, E. Veran 등, 2008, Microelectronic Engineering 85, 151–155. Alcatel vacuum carrier와 Thermo Electron Theta 300 XPS를 연결하여 full 200 mm wafer를 시험했다는 공개 본문 발췌를 확인했다. 전달 챔버는 10^-7 mbar 범위. 주된 진공 보관 성능 실증은 Ge 웨이퍼이므로 Si 모델의 계수를 그 결과에서 가져오지 않는다. 본문 직접 접근 403, 전체 Si 두께 곡선 및 원자료 not found. https://doi.org/10.1016/j.mee.2007.04.149 ; https://www.sciencedirect.com/science/article/pii/S0167931707005448 .

### 5.2 서로 다른 관측량을 동일한 정답으로 취급하지 않기

[정의/제안] 상태 x를 특정한 관측 모델 M_m으로 변환한다.

$$
y_m=M_m(x,h,roughness,prep)+b_m+\epsilon_m.
$$

y_m 단위는 해당 계측법, b_m은 계측 바이어스, epsilon_m은 반복오차. 광학 등가막, 화학 추출 등가막, XPS oxide thickness, SIMS 계면 산소 면밀도를 구별한다. 대리 측정은 물리 상태 자체의 독립 정답이 아니다.

예를 들어 산소 SIMS 신호의 깊이 프로파일을 c_O(z)(atoms/cm³)로 얻었다면 계면에 할당한 깊이 구간의 적분:

$$
N_O^{area}=\int_{z_1}^{z_2}[c_O(z)-c_{bg}(z)]\,dz .
$$

z는 cm, N_O는 atoms/cm², background 및 적분 범위를 동일 정의로 정한다. 만일 균일 화학양론 SiO2와 알려진 밀도 rho(g/cm³)를 가정하면 단순 질량수지에 의한 대응값

$$
x_{eq}[nm]=10^7\frac{N_O^{area} M_{SiO2}}{2\rho N_A}
$$

를 계산할 수 있다. M은 g/mol, N_A는 mol^-1, 계수 2는 SiO2당 O 수. 실제 cap deposition/pre-bake가 표면의 산소를 제거·재분포시키거나 suboxide가 비화학양론이면 이 환산을 적용하지 않는다. Li의 화학추출 등가막 정의와 Brabant의 계면 산소/표면 XPS 불일치가 바로 구분의 근거다. https://doi.org/10.1149/1.1946487 ; https://doi.org/10.1016/j.apsusc.2008.06.025 . 식은 본 보고서의 정의와 유도이다.

### 5.3 실제 TAKT clean → resist coat에서 필요한 차이

[실무] MicroChemicals의 adhesion promoter 기술 안내에 따르면 공기 습기에 노출된 산화성 표면의 극성 OH 결합은 레지스트 친화도를 떨어뜨릴 수 있고 HMDS 등의 표면 개질로 젖음 및 접착 조건을 조절한다. 이는 native oxide 존재 자체가 언제나 불합격이라는 뜻이 아니다. https://www.microchemicals.com/PRODUCTS/Photochemicals/Adhesion-Promoter/ ; https://www.microchemicals.com/Hexamethyldisilazan-HMDS-1.00-l-VLSI-EVE-EUD/THMV1010 . HMDS 제품 안내에서 수분이 없는 75–120°C 기판에 기상 공급하는 예를 설명하나, 특정 제품 안내 수치를 TAKT DUV 양산 레시피로 사용하지 않는다.

[제안] resist coat는 최소한 surface material, hydroxylation/termination class, adsorbed moisture, particles, organic residue, HMDS 적용 상태를 입력으로 받는다. 접촉각 theta(deg)를 정해진 물방울 체적·시간·온도에서 측정하고, 접착/박리 결함 및 CD/패턴 결과를 별도 기록한다. 양산 DUV resist별 접촉각, native oxide nm 허용값, HMDS 표면 커버리지·수율 함수 not found. 접촉각이 두께 또는 H coverage를 단독 식별한다는 근거도 not found.

반대로 epi 및 silicide/contact는 산화 제거 및 계면 산소/접촉저항과 연결할 수 있지만 96 h 등 큐타임을 resist에 옮기지 않는다. Applied Materials의 Siconi 및 Endura iLB II 자료는 산화막 제거를 contact interface engineering과 연결한다. https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-breakthrough-interface-engineering/ ; https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-delivers-key-technology-45nm-contacts-endura/ .

## 6. 데이터·그림·코드 공개 여부

| 데이터 | 얻을 수 있는 내용 | 가용성 및 파일화 판정 |
|---|---|---|
| Yang et al. 2010, Applied Materials 특허 Fig.6 | 약 22°C 동일 공기에서 A–E 준비별 native oxide(Å)-Q-time(h) | 텍스트 Examples의 부등식 확인. PDF 그림 screenshot 및 PNG 직접 열기 cache miss. 원시 좌표·반복·코드 not found. 부등식 기반 censored dataset으로 등록 가능. https://patents.google.com/patent/US7780793B2/en ; https://patentimages.storage.googleapis.com/3d/81/4e/eb54a08d1214b2/US7780793.pdf |
| Brabant et al. 2008 | XPS 및 cap/SIMS의 큐타임별 산소; wet/dry 전처리·bake 비교 | 공식 초록/본문 발췌 접근, 전문 직접 403. Fig.1은 계면 산소 면밀도이므로 thickness-time과 구분. raw/code not found. https://doi.org/10.1016/j.apsusc.2008.06.025 |
| Entegris Wang 2014 | 슬롯/위치별 RH-time, purge on/off, 기존 방식 대비 diffuser | 공개 PDF p.4 화면 열람 완료. RH 데이터로 태그. 데이터/코드 not found. https://www.entegris.com/content/dam/web/resources/zero-defects-newsletter/newsletter-zd-7650-0614-asia.pdf |
| Pagliaro 2017 | Fig.1 문헌 재인용 산화막-time, Fig.2/3 SIMS, Fig.4 SRV-Q-time | PDF 텍스트 확인, p.28/30 화면 요청 cache miss. Fig.1은 Morita 재인용이므로 독립 데이터셋 아님. 원시 SRV·SIMS data/code not found. https://www.semiconductor-digest.com/wp-content/uploads/2020/02/SST-Nov-Dec-2017.pdf |
| Li/Balazs 2005 | Fig.4/5 초기 DO/분위기별 10 min endpoint, Fig.7 시간곡선 | 기존 조사에서 쓴 문헌이나 이번 별도 검사에 사용. p.3 실제 화면에서 Fig.4/5 확인. 반복별 원시값, 원저자 code not found. https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| Hu, Huang, Fu 2016 | 450 mm FOUP RH-time, purge/진공 correlation | 출판사 공개 초록 및 결과 확인, 전체 원시 측정/code not found. https://doi.org/10.1016/j.applthermaleng.2016.07.059 |

산업 데이터 우선순위: 원시 센서·측정쌍 > 업체 시험의 공개 그래프 좌표 > 문장 속 부등식 > 제품 홍보. DOI나 특허의 여러 공개 버전을 별개의 독립 실험으로 중복 집계하지 않는다.

연구 라이브러리에는 dataset_id, source_url, figure/table, original_quantity, method, material, sample_count, prep, ambient, time origin, units, extraction_method, censoring, repeatability, digitization_uncertainty, source_version을 기록한다. 원시가 없으면 null 및 not found를 남기고 그림에서 보이지 않는 시간점을 선형 보간하여 실측값이라 부르지 않는다.

## 7. 신규 수치 검사: 짧은 기상·액상 노출 및 준비 조건 전이

기존 일반 보고서는 Morita 1990의 장시간 공기 적합과 7일 건조 조건 검사를 수행했다. 그것을 재실행하는 대신, 산업 시험기관 Li/Balazs의 10 min 초기 endpoint를 별도 활용한다. 이는 같은 문헌 내 다른 조건의 검사이며 사후적으로 자료를 열람하고 모델 가설을 선택한 탐색이다. 생산 검증이나 사전 블라인드 시험이 아님을 명시한다.

### 7.1 기상: 공기 하나에서 계수 맞추고 질소 끝점 예측

Fig.5의 실제 PDF 화면을 확인했다. 공기 A 막대 약 0.55 Å(0.055 nm), N2 B는 거의 0(약 0.01 Å, 즉 0.001 nm 수준이지만 정확한 값은 not found), C는 analytical control. 온도 23°C, 공기 RH 약 40%(수분 몰분율 약 0.01), 질소 box O2 0.005, 질소 수분 함량 <0.001. 저자들은 잔류수분 차이를 주의시켰다. https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf (Fig.5, p.3).

[모델 가정] 10 min만 다루는 국소 선형 surrogate, 초기 등가막을 0으로 근사(독립 측정 초기값 없음), 대기 참조 O2 몰분율 0.20으로 근사, 물과 산소 모두에 1차 비례한다는 단순 가설. 실제 산소 차수/수분 차수는 추정하지 않는다.

$$
x_{M0}(t)=rt,\qquad
x_{M1}(t)=rt\,g,\qquad
g=(y_w/0.01)(y_{O2}/0.20).
$$

여기서 M0/M1은 이 절의 단시간 국소 모델 이름이며 기존 보고서의 두 단계 M1과 다른 별칭이다. 아래 코드에서는 constant 및 product로 표기한다. t는 시간 h, r은 nm/h. 공기 한 점만으로 r=0.055/(10/60)=0.33 nm/h. 초기막이 알려지지 않은 상태의 겉보기 계수이고 포화·로그 및 H 소실 모델의 계수를 식별할 수 없다.

N2에서 g< (0.001/0.01)(0.005/0.20)=0.0025, 따라서 x_product(10min)<0.0001375 nm. 표의 상한을 예측에 이용했으며 N2 실측 막대값을 적합하지 않았다.

| 노출(10 min) | 관측 x nm | constant 예측 nm | product 예측 nm | 판정 |
|---|---:|---:|---:|---|
| 공기 학습 | ~0.055 | 0.055 | 0.055 | 한 점 맞춤, 잔차 0은 검증 아님 |
| 저수분 N2 홀드아웃 | 거의 0; 그림 약 0.001 | 0.055 | 0–0.0001375 | constant: 환경 차이를 0으로 예측, 두께 과대. product: 감소 방향 맞고 끝점은 정량 불확실 범위. |

[제안 판정 규칙] 예비 연구 기준 δ_x=0.02 nm, δ_dir=0.02 nm로 설정한다. 이것은 공개된 제품 허용치가 아니라 비교를 위한 선택이다. 그래프의 극소값은 정밀 수치 대신 보수적으로 0~0.01 nm의 관측 해석 구간으로 두었다(실험법의 보고된 가능한 0.1 Å 해상도 참고; 통계적 신뢰구간 아님). N2에서 constant의 최소 오차는 0.045 nm로 기준 초과이고 공기 대비 감소도 못 맞춘다. **constant 기각.** product의 구간 내 최대 불일치는 0.01 nm 이하이며 감소 방향이 맞으므로 **이 한 끝점 스크리닝에서만 생존.** 실제 product 법칙의 반응차수, 초기막, 10 min 이외, 서로 다른 준비·온도, 반복 시계열 검증은 not found. 특히 두 환경에서 O2와 수분이 동시에 변하여 각 변수의 독립 효과를 증명하지 못한다.

### 7.2 액상: DO 단순 비례가 다른 DO 조건에 통하는가

Li Fig.4에서 10 min oxygenated UPW(6–7 ppm DO)의 ~0.13 nm로만 고정. x0=0, DO 기준 6.5 ppm(구간 중앙값, 자체 선택), 국소 DO 비례 가설:

$$
x_{aq}(10\ min;D)=0.13\,D/6.5 \quad [nm].
$$

D는 원문 DO ppm 단위. 홀드아웃 1 ppm은 예측 0.020 nm, 관측 약 0.070 nm, 오차 -0.050 nm. 초기막 0 가정을 바꾸면 결과도 변할 수 있으므로 이 결과는 가정 전체의 실패이지 DO 기작 부정이 아니다. <0.5 ppm 군은 예측 상한 0.010 nm이고 관측 <0.01 nm; 저산소 방향은 맞지만 1 ppm에서 δ_x=0.02 nm를 넘으므로 **단순 DO 비례 모델 전체 기각**. 0.5 ppm 미만은 glove box도 함께 사용하였으므로 DO만의 효과로 해석하지 않는다. 관측 출처: https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf Fig.4, p.3.

### 7.3 벤더 준비 조건별 부등식 검증

Yang et al. 특허의 A/B/C vs D/E 10 h 및 30 h 구간을 새 데이터로 등록한다. 예를 들어 10 h에서 x_A>0.7 nm, x_D<0.6 nm. 동일 초기상태·동일 준비계수를 가정해 한 곡선을 두 조건 모두에 적용하면 어느 수치도 두 부등식을 함께 만족할 수 없다. 30 h에서 약 0.9 이상 vs 0.7 미만도 동일하다. **준비 무시 모델 구조 기각**. 이는 동일 기상에서의 준비 차이 검사이지 RH 홀드아웃이 아니다. Fig.6의 정확한 측정 좌표는 화면 오류로 not found. 원문 부등식을 넘는 적합치나 RMSE를 만들지 않았다. https://patents.google.com/patent/US7780793B2/en .

### 7.4 재현용 코드 (본 보고서 자체 작성, 표 수치는 아래 산술의 직접 계산)

~~~python
# Units nm, h, gas mole fractions and original DO ppm.
# Source: Li et al. 2005 Fig. 4, 5:
# https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf
# One air endpoint fits one local coefficient; no raw time-series fit.
t = 10.0 / 60.0
air = 0.055
r = air / t
eps = 0.02  # proposed screening threshold, not a standard
n2_observed_interval = (0.0, 0.01)
g_upper = (0.001/0.01) * (0.005/0.20)
p_constant = r*t
p_product_upper = r*t*g_upper
min_error_constant = max(0.0, p_constant-n2_observed_interval[1])
max_error_product = max(n2_observed_interval[1], p_product_upper)
direction_constant = 0.0
direction_product_min = air-p_product_upper
observed_direction_min = air-n2_observed_interval[1]
print("r", r, "N2 const", p_constant, "product upper", p_product_upper)
print("const min err", min_error_constant, "product max err", max_error_product)
assert min_error_constant > eps and direction_constant == 0
assert max_error_product <= eps and direction_product_min > eps
assert observed_direction_min > eps

# Aqueous DO fit and held-out endpoint
hi_do, hi_x = 6.5, 0.13
pred_1 = hi_x / hi_do
obs_1 = 0.07
print("DO 1 ppm prediction", pred_1, "error", pred_1-obs_1)
print("DO <0.5 ppm upper", hi_x*0.5/hi_do)
assert abs(pred_1-obs_1) > eps

# Vendor censored preparation comparison, nominal 10h:
# https://patents.google.com/patent/US7780793B2/en
a_lower, d_upper = 0.7, 0.6
assert a_lower > d_upper  # no common thickness meets both constraints
~~~

이 코드는 원저자 공개 코드가 아니며 별도 제품 엔진이나 Python 런타임에서 실행한 것은 아니다. 표의 산술 결과는 식에서 직접 계산했다. 초기막, 장시간 포화형 및 2단계 반응계수의 적합에는 전체 곡선과 독립 관측이 필요하다.

## 8. 생산 자격 판정과 시뮬레이터 시험 계약

### 8.1 데이터 수집 순서

[제안] 세정 직후의 x0/h0을 관측할 monitor wafer(또는 별도 동일 준비 시편)를 지정한다. 다음으로 FOUP 슬롯별 RH/O2 및 purge flow를 실제 장비 조건에서 독립 측정하여 환경 모델부터 승인한다. 이후 한 준비법, 한 노출 조건으로 시간곡선을 적합하고 다른 분위기·온도군을 봉인한다. 물/산소 효과를 분리하려면 습한 공기·건조 공기·가습 불활성·건조 불활성을 각각 실제 경계 측정값으로 비교한다. DO 실험은 별도로 준비한다. x/h를 각자 관측하며, 서로 다른 시편 및 방법의 분모를 명시한다. 마지막에 next-process 품질 측정(예: epi 계면 O 또는 resist adhesion)을 연결한다. 근거: https://doi.org/10.1109/ASMC.2014.6846999 ; https://doi.org/10.1149/1.1946487 ; https://doi.org/10.1016/j.apsusc.2008.06.025 .

권장 실험 시각의 예(설계안, 산업 규격 아님): 초기, 10 min, 1 h, 5 h, 10 h, 24 h, 그 이후는 제품 승인된 대기 범위까지. 벤더 Fig.6 및 Balazs 초기 측정의 시간대와 연결하기 위한 예이다. 온도 실험의 실제 허용 상하한 및 습도 설정점은 대상 장비/제품에서 정한다. 고위험 화학과 고온·진공 설비 시험은 승인된 제조 안전 절차 내의 계측 계획을 의미하며 이 보고서를 제조 레시피로 사용하지 않는다.

### 8.2 판정 지표

$$
RMSE_x=\sqrt{\frac1N\sum_i(\hat x_i-x_i)^2},\quad
B_x=\frac1N\sum_i(\hat x_i-x_i),\quad
E_{max}=\max_i|\hat x_i-x_i|.
$$

단위 nm, N은 실제 평가 관측점 수. 반복 wafer/lot/day를 독립 실험 단위로 취급한다. 검출한계 미만 또는 특허 부등식의 경우 점값으로 바꾸지 않고 예측과 허용 구간의 거리 d(z,[l,u])=max(l-z,0,z-u)를 사용한다. 열린 경계와 one-sided censoring은 별도 표시한다. 검출한계 미만을 물리적 0으로 정의하지 않는다.

분위기 방향의 검사:

$$
D_{obs}=x_A-x_B,\quad D_{pred}=\hat x_A-\hat x_B .
$$

동일 preparation과 t에서 관측 차이가 사전 지정 검출 한계 δ_dir를 넘으면 sign 일치 및 |D_pred-D_obs| 허용치를 모두 만족해야 한다. 두께 또는 방향 중 하나라도 실패하면 해당 model/recipe/environment 자격을 기각한다. 단순 계산의 정확성, 경험 적합, independent validation을 각각 다른 상태로 표시한다. 독립 계수 없는 모델은 exploration_only로 기록한다. 이들은 본 보고서 판정식이며 표준 수식이 아니다. 산업 실측 근거: https://doi.org/10.1149/1.1946487 ; https://patents.google.com/patent/US7780793B2/en .

운영 시험 KPI(제안):

$$
R_Q=N_{\mathrm{violated\ links}}/N_{\mathrm{closed\ evaluable\ links}},
\qquad R_X=N_{\mathrm{surface\ fail}}/N_{\mathrm{measured\ evaluable\ entries}},
\qquad R_{rework}=N_{\mathrm{reworked\ wafers}}/N_{\mathrm{eligible\ wafers}} .
$$

각 분모의 링크와 wafer를 혼합하지 않는다. 런 종료 시 열린 링크와 이미 만료한 링크는 별도 집계하고 숨기지 않는다. 측정 누락은 unknown으로 남기며 R_X 분모에서 빠진 수량과 측정 커버리지도 보고한다. 재세정의 추가 대기·물·약액·설비 처리 시간·품질 위험을 각 장부에 구분한다. 실제 재작업 부하의 방향 근거: https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs .

### 8.3 실무 정책과 학술 반응식의 연결

| 관측/이벤트 | 제안 행동 | 금지 또는 유보 |
|---|---|---|
| 선행 clean 시작 전 후속 장비 일정 불확실 | 후속 준비 확인, release 제어 또는 후보 장비 비교 | 모든 lot을 빨리 clean해 대기시킨 후 물리 가정을 완화 |
| 승인된 time link 위반 | 승인된 hold/reclean/review 경로 | 산화 추정값이 낮다고 자동 출하/투입 허용 |
| FOUP purge 실패/door open | 관측 환경 변경, wafer별 상태 적분, 재평가 | 질소 label을 이유로 물리 시계를 멈춤 |
| next process 직전 dry preclean/HMDS | 실제 레시피 결과의 상태 전이와 추가 처리비용 기록 | clean flag만 다시 true; 다른 종단, 잔류 수분·화학막을 무시 |
| 관측치와 모델 불일치 | 모델 버전/장비/준비/센서 이력 저장, 품질 담당 검토 | 표준 합격이나 다른 벤더 96h 사례를 사용해 결과를 덮음 |

출처: https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs ; https://doi.org/10.1109/ASMC.2014.6846999 ; https://doi.org/10.1016/j.apsusc.2008.06.025 ; https://www.microchemicals.com/PRODUCTS/Photochemicals/Adhesion-Promoter/ .

### 8.4 공통 물리 엔진 구현의 최소 범위

프로세스 독립적인 CarrierEnvironment state와 WaferSurface state, recipe adapter, measurement adapter, ProcessAcceptance, dispatch query를 별개 소유자로 두는 것을 권고한다. 환경의 event 구간에 맞춰 적분하고, save/restore는 실제 마지막 시각, x/h/q 또는 모델별 내부 상태, carrier 환경 농도·벽 저장량, 센서/recipe/모델 버전, 상태 불확실성 및 환경 이력 인덱스를 함께 보존한다. 외부 Modelica/FMI 연동 여부와 상관없이 물리 시각의 재현을 우선한다. 이는 내부 프로젝트의 엔진 원칙에 맞춘 구현 선택이며 아직 제품에 통합·시험하지 않았다.

회귀 시험: 동일 경계조건 구간 분할과 1회 적분 비교; 저장 복원; 서로 다른 슬롯의 이력; 퍼지 중단 및 도어 열림; 동일 wafer의 준비법 변경; 액상→기상→진공 전환; 측정 누락; 만료한 링크; 다음 공정 입구 판정의 제품별 분리; 실측 홀드아웃 실패 시 해당 프로파일 승인 금지. 공개 기준의 support 밖에서는 extrapolated 또는 unsupported로 반환한다. 근거: GEM300 이벤트 https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; purge 시험 https://doi.org/10.1109/ASMC.2014.6846999 ; 실제 preparation 차이 https://patents.google.com/patent/US7780793B2/en .

## 9. 한계와 확인하지 못한 항목

- 기존 일반 조사와의 중복을 최소화했지만 사용자 지정 시드 3개, ISO 14701, Li/Balazs 2005는 확인 및 신규 단시간 전이 시험 때문에 재사용했다. Morita 1990의 7일 적합은 반복하지 않았다.
- 일부 유료 표준은 공개 목적·범위만 확인. ASTM F576의 직접 열람 실패와 현행 상태 미확인. IEC·VDA·VDI·SAE의 직접 적용 규격은 not found.
- Miura PDF 429, Henrion 및 Brabant 출판사 직접 접근 403, Yang Fig.6 화면/PNG cache miss, Pagliaro 기사 그림 화면 cache miss. Entegris p.4와 Balazs p.3은 실제 화면 확인. Yang은 원문 Examples의 부등식을 사용했고 Pagliaro는 공개 텍스트에 근거했다.
- 웨이퍼별 산업 원시 thickness-time, FOUP sensor CSV, 공급사 연구 code, 동일 조건의 H 종단 원시 데이터, 실온 T만 독립 변화시킨 계수, 산소/습도 분리 차수, 실제 DUV 제품별 queue time 및 x/h 한계: not found.
- 단시간 기상 검사는 한 공기 endpoint로 맞춘 겉보기 계수와 N2 끝점의 방향·두께를 확인한 제한적 검사. 실제 다점 kinetics 적합 및 사전등록 독립 시험은 아니다. 초기 x0=0, O2 참조 0.20, DO 중앙값 6.5, 0.02 nm 허용치, 기체 1차 비례 가설은 연구자의 선택. 코드 실행 및 제품 통합은 하지 않았다. 수치의 생산 사용은 보류한다.
- 산업 사례에서 얻은 Q-time 수치는 후속 레시피, 측정 방법, 검출한계의 함수이다. 특정 시간 이내의 산화막이 0이라거나, 96 h 후 공정 성공이 모든 공정의 96 h 허용을 뜻하지 않는다.
- 현장 운영 모델에서는 물리 기준과 관리 시간 기준을 독립 검증하고 승인한다. 이번 보고서의 결정은 설계 권고이며 사용자가 승인한 운용 기준이 아니다.

## 10. 최종 권고-근거 매핑: 이번 관점이 우리 사례에서 바꾸는 것

| ID | TAKT에 추가/변경할 사항 | 판정 및 직접 근거 URL |
|---|---|---|
| P01 | wafer/slot/recipe step별 실제 시간 이벤트, MES 큐타임과 물리 노출 분리 | 구조 채택 권고. https://store-us.semi.org/products/e09000-semi-e90-specification-for-substrate-tracking ; https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs |
| P02 | FOUP을 독립 환경 상태로, door/purge/slot/RH/O2 로그 및 센서 검증 | 채택 권고, 구체 계수 미검증. https://doi.org/10.1109/ASMC.2014.6846999 ; https://www.entegris.com/content/dam/web/resources/zero-defects-newsletter/newsletter-zd-7650-0614-asia.pdf |
| P03 | 린스 사용점 DO·약액 탈기·건조 방식으로 초기 x0/h0 조건 구별 | 채택 권고, 보편 DO 기준 보류. https://store-us.semi.org/products/f06300-semi-f63-guide-for-ultrapure-water-used-in-semiconductor-processing ; https://store-us.semi.org/products/f07500-semi-f75-guide-for-quality-monitoring-of-ultrapure-water-used-in-semiconductor-manufacturing ; https://www.semiconductor-digest.com/wp-content/uploads/2020/02/SST-Nov-Dec-2017.pdf |
| P04 | 준비별 성장곡선, dry preclean/reclean을 실제 상태 변환으로 | 채택 권고, 특허 계수의 범용 전용 금지. https://patents.google.com/patent/US7780793B2/en ; https://patents.google.com/patent/US6620743B2/en ; https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-breakthrough-interface-engineering/ |
| P05 | x/h와 XPS·SE·ICP·SIMS·SRV의 관측량 구분, 검출한계/측정 시각 보존 | 채택 권고. https://www.iso.org/standard/74818.html ; https://www.filmetrics.com/products/instruments/refractive-index-database/si/silicon ; https://doi.org/10.1016/j.apsusc.2008.06.025 ; https://doi.org/10.1149/1.1946487 |
| P06 | clean→resist coat는 epi/contact와 다른 수용 계약; 습윤/OH/HMDS 상태 별도 | 채택 권고, DUV 수치 허용값 not found. https://www.microchemicals.com/PRODUCTS/Photochemicals/Adhesion-Promoter/ ; https://www.microchemicals.com/Hexamethyldisilazan-HMDS-1.00-l-VLSI-EVE-EUD/THMV1010 |
| P07 | 환경 독립 국소 모델과 단순 액상 DO 비례식 기각, 환경 의존 모델은 검증 후보로만 | 단시간 끝점 시험 결과; 전체 kinetics 미검증. https://www.balazs.com/sites/balazs/files/2023-03/pub0022-effects-of-ambients-and-dissolved-oxygen-native-oxide-growth.pdf |
| P08 | 시간제약 위반, 물리 초과, 재작업 및 대기 비용의 별도 평가, 후속 가용성 반영 | 채택 권고. https://www.inficon.com/en/news/managing-time-constraints-between-process-steps-in-wafer-fabs ; https://doi.org/10.1109/WSC57314.2022.10015364 |
| P09 | FOUP 환경·산화막·종단·후속 품질의 독립 단계별 측정 및 조건 홀드아웃, 실패 시 해당 프로파일 승인 금지 | 검증 계약 채택 권고; 생산 모델 승인 보류. https://doi.org/10.1109/ASMC.2014.6846999 ; https://doi.org/10.1149/1.1946487 ; https://doi.org/10.1016/j.apsusc.2008.06.025 |
