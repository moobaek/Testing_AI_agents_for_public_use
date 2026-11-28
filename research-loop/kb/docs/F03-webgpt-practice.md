---
id: F03-webgpt-practice
question_id: F03
domain: factory-sim
source: webgpt-practice
title: 소모품 — 진짜 수명은 숨어 있고 증상만 보일 때 교체 정책
origin: AMS 소모품 사건 — 5건 중 4건은 이미 승인된 정비 주문이 있어 걸 조치가 없음 · 수명 Weibull β≈3 으로 현실화
---
# F03 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 소모품의 사용량·상태 기반 교체 및 진단: 현장 실무와 표준, 벤더 증거

조사일: 2026-11-29. 범위: 반도체 제조 장비의 교체 가능한 마모부품 및 여과부품, 설비 상태감시, 작업지시, 공정품질, 비용. 기존 F03 일반 조사와 달리 실제 설비 기능, 표준의 적용 범위, 업체 공개 시험과 양산 사례를 우선하였다.

## 1. 요약 및 판정

**결론: TAKT/AMS에는 사용량 상한 + 공정 증상 기반 위험 판정 + 선택적 검사·세정·보정 + 기존 PM 작업지시 연계 + 교체 후 품질 확인의 정책군을 권장한다.** 이 결론은 특정 POMDP 알고리즘이 업계에서 널리 쓰인다는 주장이 아니다. 실제 장비는 부품의 사용량과 상태를 추적하고, 적합한 때에 교체하거나 상태에 따라 조치하도록 설계된다. 반도체 산업에는 이를 직접 다루는 SEMI E189가 2024년에 제정되어 있다. (SEMI E189-0524E: https://store-us.semi.org/products/e18900-semi-e189-specification-for-equipment-management-of-consumables-and-durables-emcd ; Michelle Sun, SEMI Standards Watch, 2024: https://www.semi.org/en/standards-watch-2024-jun/new-standard-on-tracking-consumables-and-durables )

이번 조사에서 특히 유용한 신규 증거는 다음과 같다.

| 증거 | 확인한 사실 | TAKT에서의 의미 |
|---|---|---|
| SEMI E189 (2024) | 장착·제거·검증·사용·위치 상태를 호스트와 장비가 교환하는 인터페이스 | 장비 ID에 카운터 하나가 아니라 부품 인스턴스와 교체 이력 관리 |
| Hitachi/Renesas CMP (2009) | 사용시간과 실제 제거율을 함께 관리. CMP retaining ring 교체 한도를 120→90 h로 앞당겨 다른 부품 소비를 줄이는 현장 실험 | 한 부품 수명 극대화와 전체 경제성 최적화는 다름 |
| Lam Research (2019) | 진공 상태 자동 edge-ring 교환을 포함한 고객 협업에서 365일 유지보수용 청소 없이 생산했다고 보고 | 교체 비용은 정비 방식에 따라 달라짐. 365일은 링 수명이 아님 |
| DISCO DFD6363 | 자동 blade 수명 종료 탐지·교환, 비접촉 팁 위치 측정, blade-웨이퍼 기록 | 직접 상태측정과 추적을 정책에 넣을 수 있음 |
| K&S VersaCap 3 (2021) | 복수 capillary를 사용한 품질 조건부 비교에서 경쟁 제품 대비 평균 bond 수 차이 | 제품·장비·품질 기준을 함께 기록해야 수명을 비교할 수 있음 |
| FormFactor/Elpida (2009) | 일부 양산 parametric probe card가 1,500만~1,600만 접촉을 기록, 당시 사용 중 | 우측 검열 관측의 실제 예. 일반 probe 카드 수명으로 외삽 불가 |
| Entegris/imec/SCREEN | 노후 developer filter와 신규 filter의 패턴 결함 비교 | 유량 정상만으로 필터 건전성을 보장하지 못함 |

각 행의 원문: https://store-us.semi.org/products/e18900-semi-e189-specification-for-equipment-management-of-consumables-and-durables-emcd ; https://doi.org/10.1299/jamdsm.3.47 ; https://newsroom.lamresearch.com/2019-04-24-Record-Productivity-Achieved-with-Lam-Research-Self-Maintaining-Equipment ; https://disco.co.jp/eg/products/dicer/dfd6363.html ; https://www.kns.com/KnS/assets/product-docs/Capillaries/VersaCap3.pdf ; https://www.formfactor.com/press-release/formfactor-reaches-reliability-milestone-with-takumitm-parametric-probe-card/ ; https://www.entegris.com/content/dam/web/resources/application-notes/appnote-point-of-use-filtration-strategy-8591.pdf .

근거의 분류를 다음과 같이 유지한다.

- **[표준]** 표준기관이 발행한 규격·지침의 공개 범위. 규격이 요구하는 인터페이스와 실제 공장 도입률은 다르다.
- **[현장]** 생산 현장 자료 또는 업체·고객 공동 사례. 대상 공장·제품·기간을 넘어 일반화하지 않는다.
- **[시험]** 업체 실험, 제품 비교, 가속시험. 시험 시간과 자연 수명을 구별한다.
- **[벤더]** 공식 제품 기능·사양·사용 권고. 계약상 보증이나 독립 검증으로 해석하지 않는다.
- **[특허]** 구현 가능한 설계와 발명자가 기술한 배경. 설치 대수·양산 채택률의 증거는 아니다.
- **[제안]** TAKT 설계안 및 수식의 도출. 표준 원문이 이 수식이나 수치를 요구한다는 뜻은 아니다.

기존 일반 보고서는 GitHub master에서 확인하였다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F03/webgpt.md (확인 당시 blob 7b416de6eeabe6836da7db9108f4a403ae368e77). 이미 정리된 Barlow–Hunter, delay-time, POMDP 및 여러 학술 VM 논문의 재요약을 최소화한다. 다만 질문의 (a)를 충족하기 위해 이론을 현장 운영 방식과 연결하는 정의 및 비교 기준을 포함한다.

### 1.1 우리 문제와 연구의 경계

질문에서 제공된 AMS 측정치: 62개 고정 시점, 81개 채점 가능 사건, 탐지 59/65 → 장비 14/71(복수 허용 42/71) → 원인 8/71 → 레버 7/71 → 해결 0/81. 실제 고장 장비를 직접 정비한 경우 5/5 해소. 79초 what-if 및 120초 의사결정 예산은 별도의 내부 계측이다. 프로젝트 브리프 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 자료)는 집중시험 소모품 5건 중 4건에 이미 승인된 maintenance order가 있었다고 밝힌다. 이 수치는 외부 산업 통계가 아니다.

주요 12단계 지도에는 CMP와 wafer probe가 명시되지 않았으므로 이 둘은 향후 확장 프로파일 또는 다른 지도에 적용하는 근거로 취급한다. CMP의 retaining ring을 plasma etch focus ring과 동일 부품으로 모델링하지 않는다. Weibull shape 약 3 역시 내부 가정으로 취급한다.

## 2. 현장 표준 지도: 어느 규격이 무엇을 책임지는가

| 규격·발행기관 | 실제 적용 범위 | AMS/TAKT에 대한 적용 제안 | 원문 |
|---|---|---|---|
| SEMI E189-0524E, E189.1-0524 (2024) | 제조 장비 durable/consumable의 제거, 장착, 검증, 위치 상태, 사용에 대한 호스트 통신. E189.1은 SECS-II 프로토콜 | 부품 개체 ID, 위치, 교체 이벤트 및 검증 결과를 분리 | https://store-us.semi.org/products/e18900-semi-e189-specification-for-equipment-management-of-consumables-and-durables-emcd |
| SEMI E133-0524 (2024) | APC의 R2R, FD, FC, FP, SPC 및 공장 시스템 사이의 기능·데이터 인터페이스 | 탐지, 분류, 예후, 제어 및 실행을 별도 결과로 보관 | https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface |
| SEMI E120/E125/E134/E164, E157, E151/E160 | 공통 장비 모델, 자기설명, 수집관리, EDA 메타데이터, 모듈 공정 추적, 데이터 품질 | chamber/recipe/step/run/wafer와 데이터 품질을 함께 저장 | https://www.semi.org/en/products-services/standards/information_and_control |
| SEMI E10 (RAM/Utilization) | 장비 상태 6종의 상호 배타적 시간 계정과 MTBF/MCBF/MWBF, 수리 및 PM 지표 | 계획정비, 비계획정비, 대기 및 정상생산을 별도 기록 | https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| SEMI E116 (Equipment Performance Tracking) | 장비·모듈의 상태·활동 이벤트를 호스트에 전달하여 E10/E79 산정 지원 | 장비 가동·부품교체·재가동 이벤트와 MES 정보 결합 | https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking |
| SEMI E79-0422 (2022) | OEE를 포함한 장비 생산성 지표 | 품질, 가동시간, 생산량을 동시에 판정 | https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity |
| SEMI E35-1022 (2022) | 반도체 생산장비 COO 산정, 비용·품질손실 관련 정의와 방법 | 정상 산출물당 비용, 소모품비와 품질손실을 포함한 장부 | https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment |
| ISO 17359:2018 | 상태감시 프로그램 수립 일반지침 | 설비별 고장모드·관측·경보·점검 계획 수립 | https://www.iso.org/standard/71194.html |
| ISO 13374-1:2003 | 상태감시·진단 정보 처리, 통신, 표시 일반지침 | 감시 정보와 진단 출력의 데이터 계약 | https://www.iso.org/standard/21832.html |
| ISO 13379-1:2025 | 관측된 입력·출력으로 상태를 기술할 수 있는 시스템의 진단 방법 선택·개발 지침 | 센서 패턴을 원인 가설과 연결하고 실행 후 확인 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/80/88027.html?browse=tc |
| ISO 13381-1:2025 | Prognostics 일반 지침 | 수명 종료 기준·예후·불확실성 구분 | https://www.iso.org/standard/88029.html |
| IEC 60300-3-11:2009 | Reliability-centred maintenance(RCM)를 통한 고장관리 정책 수립 | 단일 예지정비 대신 고장모드별 예방·상태감시·다른 조치 선택 | https://webstore.iec.ch/en/publication/1296 |
| SAE JA1011_202411 | RCM 프로세스의 평가 기준 | 도입 절차 검토. 반도체-specific 교체 주기는 아님 | https://saemobilus.sae.org/standards/ja1011_202411-evaluation-criteria-reliability-centered-maintenance-rcm-processes |
| IEC 61649:2008 | 표본의 고장시간, 고장까지의 cycle 등 연속 변수에 대한 Weibull 분석 | 부품별 검열 수명 자료로 모수와 불확실성 추정 | https://webstore.iec.ch/en/publication/5698 |
| IEC 60749-22-1/-22-2:2025 | 파괴적 wire bond pull/shear 시험 | capillary 열화와 접합 품질을 검증할 표본 계측 | https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 |
| VDI 2890 | 정비·검사계획과 작업계획 작성 및 IT 정비시스템과의 연결 | 작업지시, 검사, 계획정비의 기록 | https://www.vdi.de/en/home/vdi-standards/details/vdi-2890-planned-maintenance-instruction-on-creating-of-maintenance-lists |
| ISO 14224:2016 | 석유·가스·석유화학 설비의 신뢰성 및 정비자료 표준화 | 장비·고장원인·정비조치·다운타임 기록 설계에 참고. 반도체 의무규격 아님 | https://www.iso.org/standard/64076.html |

SEMI E189의 중요한 용어 차이: 일상적으로 소모품이라고 부르는 blade, ring, capillary 등 교체형 마모부품은 E189의 구분상 durable로 모델링하기 적합할 수 있다. E189 소개는 반복 사용하다 마모되어 교환하는 절삭 공구 등과 제조과정에서 소비되는 wire·mold compound·접착제 등을 구분한다. TAKT에서 둘을 통칭하더라도 장착·수명·사용량·교체 행동은 따로 표현한다. E189의 실제 객체 필드와 장비별 구현 적합성은 유료 본문 및 계약 사양 검토가 필요하다. https://www.semi.org/en/standards-watch-2024-jun/new-standard-on-tracking-consumables-and-durables

**주의:** E10/E79에 대해서는 2026-09-23 개정 제안(Doc 7521)이 존재한다. 이는 2022판의 문제 해결과 정기 검토를 위한 제안이며, 제안 자체를 신판 발행으로 해석하지 않는다. https://downloads.semi.org/web/wstdsbal.nsf/18a679096dfd445188256d35007d447d/02b3ade5fabf203a88258eaa006f4d18%21OpenDocument

반도체 소모품 공통 교체시간, 공통 Weibull beta, 단일 RUL 확률 임계치, 고장 진단의 단일 점수 등을 규정한 ISO/SEMI/IEC/ASTM/VDA 표준: **not found**. IEC 63287-1:2021은 IC 제품 신뢰성 qualification의 가이드이지 생산장비 소모품 사용한도의 규격은 아니다. https://webstore.iec.ch/en/publication/66370

## 3. 현장 교체 방식과 불완전 관측의 모델

### 3.1 달력·카운터·상태 경보가 실제 시스템에 공존한다

[벤더] IBM Maximo Manage의 PM frequency는 경과시간, meter 사용량, 또는 둘을 결합한 작업지시 발행을 지원한다. 공식 예시는 6개월 또는 300시간 중 먼저 도래하는 조건이다. 이는 시스템 예시이며 반도체의 추천 수치가 아니다. 고정 일정은 이전 계획 시작일, floating 일정은 이전 작업 완료일을 기준으로 계획할 수 있다. Condition Monitoring에서는 허용 meter 범위를 정의하고 경보에 따라 정비 작업지시 또는 지정 job plan을 만들 수 있다.
출처: https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-master-pm-frequency-schedules ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-condition-monitoring ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-work-orders .

[벤더] SAP의 Measuring Points and Counters는 설비의 상태값과 카운터 값을 구분하고, performance-based PM 계획은 카운터와 예상 사용량을 이용해 작업일정을 계산한다. 실측 카운터를 갱신하지 않으면 예상 사용량에 따라 작업지시가 발생할 수 있다고 공식 문서가 경고한다. 별도의 condition-based maintenance 예시에서는 정기 교환과 차압 경보에 의한 조기 조치를 함께 사용한다.
출처: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e72f747389b340229f7fa343975bfa57/3b6db65334e6b54ce10000000a174cb4.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f7d969cde600466b96094e772632c3f3/bfa7ce5314894208e10000000a174cb4.html?q=Scoping+Order ; https://help.sap.com/docs/SAP_ERP/74e3a7c646574f0696d3eee0a1c8241a/356db65334e6b54ce10000000a174cb4.html .

[제안] 그러므로 AMS의 실제 행동 목록은 단순 replace/wait가 아니라 다음과 같다.

| 행동 | 언제 | 무엇을 바꾸는가 |
|---|---|---|
| 유지/감시 | 품질과 사용량이 허용범위, 위험 낮음 | 다음 평가 시점 |
| 추가 계측 | 원인 불명확, 검사 결과가 행동을 바꿀 가능성 높음 | 정보, 진단 확률 |
| 세정/dressing/보정 | 회복 가능한 오염·형상/높이/표면 문제 | 가역 상태 또는 보상량; 누적 마모는 유지 |
| 다음 PM에 포함 | PM까지 안전하게 운전 가능 | 기존 작업 범위, 재고·인력 준비 |
| 교체 시점 앞당김 | 승인작업이 있으나 대기 위험 과다 | 기존 작업 일정 |
| 즉시 보류/교체 | 공정규격·장비 안전상 허용한도 위반 | 장비 상태, 부품 인스턴스 |
| 교체 후 검증/재승인 | 작업 완료 후 | 공정 재가동 자격, 물리적 해소 증거 |

세정·보정과 교환을 구분하는 근거: DISCO의 interval dressing 및 자동 교환 기능 https://disco.co.jp/eg/products/dicer/dfd6363.html ; Lam edge-ring erosion compensation 특허 https://patents.justia.com/patent/12444579 ; FormFactor probe cleaning https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; ISO 13379-1 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/80/88027.html?browse=tc .

### 3.2 Age replacement: 사용량 카운터는 기준 정책의 핵심이다

[확립된 수학/표준] 부품마다 누적 사용량 단위 u를 정하고 T를 기능적 수명으로 정의한다. Weibull 생존함수 S(u), 위험률 h(u), Bp 수명은 다음과 같다.

$$
S(u)=\exp[-(u/\eta)^\beta],\qquad
h(u)=\frac{\beta}{\eta}(u/\eta)^{\beta-1},\qquad
B_p=\eta[-\ln(1-p)]^{1/\beta}.
$$

u, T, eta, Bp는 RF h, polishing h, cut m, bond 또는 touchdown 수 등 동일한 사용량 단위이며 beta는 무차원, h는 단위 사용량당 위험률이다. p는 누적 고장확률이다. NIST/SEMATECH e-Handbook, Weibull: https://itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; IEC 61649: https://webstore.iec.ch/en/publication/5698 .

현재까지 기능적으로 생존한 부품이 다음 구간 Δu 안에 고장날 연령 기반 위험은

$$
p_0(u,\Delta u)=1-\frac{S(u+\Delta u)}{S(u)}
=1-\exp[-((u+\Delta u)/\eta)^\beta+(u/\eta)^\beta].
$$

이것은 위 생존함수에서 직접 도출한 조건부 확률이다. 노후도 prior로 쓰되 nominal life가 평균인지 B10인지 보증치인지 먼저 지정한다. beta=3이라는 내부 가정만으로 eta 또는 허용 교체시간을 정할 수 없다. 부품별 beta 및 eta 실측 공개 값은 아래 표와 같이 **not found**.

기존 보고서의 age-replacement 식을 baseline으로 남긴다. 예방교체비 C_P와 고장교체 총비 C_F, 교체 연령 a, 교체 시 완전 재생 및 독립 수명이라는 조건 아래:

$$
g(a)=\frac{C_P S(a)+C_F[1-S(a)]}{\int_0^a S(v)\,dv}.
$$

g는 원/사용량, a는 사용량 단위. Barlow & Hunter(1960), Operations Research 8(1), 90–100, https://doi.org/10.1287/opre.8.1.90 (기존 F03와 중복되는 기준식). 이 식은 공유 정비시간, 검사 오류, 점진적 품질손실, 유한 판 종료 시점 효과를 반영하지 않으므로 실제 COO 비교를 위한 단독 목적함수로 쓰지 않는다.

### 3.3 Delay-time: 검사 주기를 정하는 단순 모델

정상 → 검출 가능한 열화 → 기능적 실패. 첫 검출 가능한 증상부터 기능적 실패까지 지연 H를 정의한다. 완전 검사, 일정한 검사주기 Δ, 결함 발생 위상이 검사주기에서 균일하다는 단순 모델에서는

$$
P(\text{검사 전 실패}\mid\text{결함 발생})=\frac{1}{\Delta}\int_0^\Delta F_H(v)\,dv.
$$

H와 Δ는 같은 시간 또는 사용량 단위이며 F_H는 누적분포다. Christer & Waller(1984), Journal of the Operational Research Society, 35, 401–406, https://doi.org/10.1057/jors.1984.80 (기존 F03의 이론 근거).

[제안] 실제 운영에서는 점검 sensitivity가 1보다 작고 metrology 결과 도착까지 지연 l이 있다. 다음 검사 시각만이 아니라 검사 결과 확인, 승인, 교체 준비, 실제 완료까지의 시간을 사용해야 한다. H가 이 시간보다 짧으면 predictive replacement가 아니라 공정 차단, 보다 빈번한 직접검사 또는 보수적 사용상한이 적합하다. 품목별 H 분포, detection probability, 실제 승인 lead time: **not found**. ISO 17359의 상태감시 프로그램 지침 및 실제 CMP의 sampling 사례를 참조한다: https://www.iso.org/standard/71194.html ; https://doi.org/10.1299/jamdsm.3.47 .

### 3.4 불완전 관측: 진단 확률과 RUL 위험을 분리

[제안] AMS에는 먼저 가벼운 Bayesian belief 갱신을 구현한다. 상태 s는 정상/마모/오염/기능상 실패 및 기타 원인 가설로 구성한다(실제 상태 수는 교정 데이터에서 결정). 전이 P(s'|s,a,u), 관측모델 L(y|s',recipe,state)를 사용한다.

$$
b_{t+1}(s')=
\frac{L(y_{t+1}|s')\sum_s P(s'|s,a_t,u_t)b_t(s)}
{\sum_v L(y_{t+1}|v)\sum_s P(v|s,a_t,u_t)b_t(s)}.
$$

관측이 없으면 전이만 적용하고 missing을 정상 관측으로 대체하지 않는다. 원인 c의 확률과 품질한도 초과 확률은 각각 P(c|history), P(T_quality ≤ t+d|history, future exposure)로 산출한다. RUL을 하나의 평균값으로 표시하기보다 다음 작업 완료시점까지의 조건부 위험을 계산한다.

$$
R_t=T_{\rm limit}-t,\qquad
p_d=P(R_t\le d|\mathcal Y_t,u_t,\text{planned recipe}).
$$

T_limit은 기계 파손이 아니라 정의한 품질 또는 기능 한계의 첫 도달 시점일 수 있다. R_t와 d는 시간 단위(사용량 단위 RUL이면 향후 생산계획으로 변환), y는 실제 또는 추정 계측, b 및 p는 확률이다. ISO 13381-1: https://www.iso.org/standard/88029.html ; ISO 13379-1: https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/80/88027.html?browse=tc .

POMDP는 불완전 관측·검사·교체를 순차적으로 비교하는 모델 구조이며, 위 belief를 유지한 뒤 다음처럼 비용을 비교한다.

$$
V_t(b)=\min_{a\in A_t}\{c_t(b,a)+E[V_{t+1}(b')|b,a]\}.
$$

유한 판에서 V_H는 잔존 상태·미완료 위험에 대한 동일한 종료규칙으로 정의한다. 기존 연구 Ohnishi, Kawai & Mine(1986), European Journal of Operational Research 27, https://www.sciencedirect.com/science/article/abs/pii/S0377221786800145 ; imperfect monitoring POMDP 사례 https://www.sciencedirect.com/science/article/pii/S2405896322011831 . 이는 이론 근거이며, 특정 반도체 제조사에서 생산장비 소모품 교체를 full POMDP로 배포한 사례, 산업 보급률, 실측 POMDP 대 고정주기 비용 우위의 일반 수치: **not found**. 현장 제품의 공개 기능은 오히려 카운터·한도·경보·작업지시 같은 해석 가능한 실행 단계를 명확히 보여준다(IBM/SAP 문서, 위 3.1).

### 3.5 언제 고정 사용량보다 나은가 — 산업 사례와 조건

[현장·업체 보고] Edwards Vacuum은 STMicroelectronics Catania의 vacuum pump fleet 감시를 통해 1~2년차 평균 corrective maintenance 연 10건에서 4~5년차 연 1.5건, 예방정비 간격 약 10,000 h에서 20,000 h, 마지막 2년 비계획교체가 전체 교체의 10%라고 보고한다. 대상은 펌프이고 소모품별 수명시험은 아니다. 운영기간·fleet 조건·동시 변경의 영향을 통제한 비교나 원시데이터는 공개 페이지에서 **not found**. 그럼에도 장비 상태 판단으로 예방교체와 돌발교체를 함께 줄인 현장 협업 사례로 유용하다. Edwards, 고객사 사례, 발행일 미표시: https://www.edwardsvacuum.com/en-us/semiconductor/knowledge/innovation-hub/predictive-maintenance-reduced-costs-casestory .

[제안] CBM/PdM을 채택할 조건은 (1) 같은 사용량의 부품 사이 실제 상태 차이를 신호가 구분, (2) 정보가 조치 완료 전에 도착, (3) 불량·정지 회피 가치가 검사·조기교체 비용보다 큼, (4) 조치 가능, (5) 기존 PM보다 추가로 개선 가능한 여지가 존재하는 경우다. 반대로 상태가 사실상 usage의 함수이거나 경보 정확도가 낮고 검사비가 크면 고정한도에 비해 우위를 기대할 근거가 약하다. 정책 선택은 RCM과 상태감시 프로그램의 지침 및 실제 조건부 작업지시 구현과 부합한다. https://webstore.iec.ch/en/publication/1296 ; https://www.iso.org/standard/71194.html ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-condition-monitoring .

## 4. 소모품별 공개 정량 근거: 수명분포와 권장값의 구분

| 품목·노출단위 | 직접 확인한 정량 근거 | 증거의 종류·한계 | 다수 개체 T 분포(Weibull beta/eta 또는 평균·분산/CI) |
|---|---|---|---|
| Etch focus/edge ring, RF h·recipe-step exposure | Applied Materials 계열 공개 특허 배경의 chamber 300 h 교환 지침 예. Lam 고객 사례에서는 365일 maintenance cleaning 없이 생산, 자동 edge-ring 교체 포함 | 300 h는 특허 내 예시이며 365일은 chamber clean 간격 실적이지 링 한 개의 수명 아님. https://patents.google.com/patent/JP2017050535A/en ; https://newsroom.lamresearch.com/2019-04-24-Record-Productivity-Achieved-with-Lam-Research-Self-Maintaining-Equipment | not found |
| CMP pad, polishing h/wafer | Hitachi/Renesas(2009) 사례의 response-surface 중심 한도 20 h, 모델 최적 18 h. LSI Logic 계열 2005 공개특허 배경에는 18–25 h 소진, 이른 예 15 h. 다른 2003 특허 배경에 약 1,000 wafers 교환 예 | 한도/특허 기술의 경험 예, 모집단 통계가 아님. https://doi.org/10.1299/jamdsm.3.47 ; https://patents.google.com/patent/US20050287927A1/en ; https://patents.google.com/patent/US20030060127A1/en | not found |
| CMP dresser/conditioner, conditioning h | 2009 CMP 사례 중심 40 h, 모델 최적 33 h. 3M 2010 가속시험 6 h 뒤 경쟁 disk의 cut rate 초기값 대비 약 15%, 자사 sharp diamond 55–65% 유지 | 사용시간 한도와 가속 마모 성능이지 자연수명 표본이 아님. https://doi.org/10.1299/jamdsm.3.47 ; https://multimedia.3m.com/mws/media/667824O/design-characteristics-performance-of-diamond-pad-conditioners.pdf?fn=DesignCharDiaPadCond.pdf | not found |
| CMP retaining ring, use h | 2009 실제 운영에서 한도 120→90 h, 모델 최적 86 h | 공정·부품 조합별 교체 한도. etch focus ring과 구별. https://doi.org/10.1299/jamdsm.3.47 | not found |
| Dicing blade, cutting m, wafer, 반경 손실 µm | DISCO DFD6363 자동 수명종료 판단/교체 및 광학적 팁 위치 감시. ZH05는 diamond grit concentration 5수준 제공, 마모와 chipping의 균형을 설명 | 제품 기능·설계. blade별 절단거리 평균이나 분위수는 공개 본문에서 not found. https://disco.co.jp/eg/products/dicer/dfd6363.html ; https://www.disco.co.jp/eg/products/blade/zh05.html | not found |
| Bonding capillary, bonds | K&S 2021, 1515 RGB LED/0.7 mil Cu wire: OptoLux 30개 시험, 경쟁품 대비 평균 bond 수 +45%, ASM383 11개 시험 +33%. 2121 RGB LED/0.7 mil Cu: ConneX 44개 시험 +84% | 복수 개체 비교 및 상대평균, 개별 수명과 그룹별 표본수/분산은 공개 설명문에서 not found. https://www.kns.com/KnS/assets/product-docs/Capillaries/VersaCap3.pdf | not found |
| Wafer probe card/probe, touchdown | FormFactor Z Probe Power 전형값 100만 touchdown; Takumi parametric 카드 Elpida 양산 사례에서 일부 카드 1,500만~1,600만 접촉, 2년 이상 사용 및 당시 사용 중 | 서로 다른 제품·기능. 후자는 고장 전 우측검열 사례. https://www.formfactor.com/product/probes/z-probe/z-probe-power/ ; https://www.formfactor.com/press-release/formfactor-reaches-reliability-milestone-with-takumitm-parametric-probe-card/ | not found |
| Final-test socket/contactor, insertion/contact cycle | Cohu cBoa 공식 페이지 1M life span 표기, tri-temp -55~155 °C, pitch 300 µm까지 | 제품 주장. 페이지에는 수명 시험 단위·하중·고장 판정·분포의 상세가 명시되지 않아 1M을 확정 cycles 수명으로 사용하지 않음. https://www.cohu.com/cboa | not found |
| Photolithography POU resist/chemical filter, calendar h·처리 L·dispense | Entegris photolithography POU filters 최소 연 1회 교환 권장, 출하 기준 보증 1년. Negative-tone developer filter의 fresh/old 결함 비교 | 일반 유지보수 권고 및 별도 developer 실험. 특정 DUV resist filter의 실제 L 또는 wafer life는 not found. https://www.entegris.com/en/home/resources/technical-information/chemical-compatibility/chemical-compatibility-photolithography-pou-filters-and-flushing-shells.html ; https://www.entegris.com/content/dam/web/resources/application-notes/appnote-point-of-use-filtration-strategy-8591.pdf | not found |

자료를 혼합하여 수명 모수를 만들지 않는다. 특히 광고/권장 상한, 평균 고장시간, 도달한 무고장 접촉 수, 사용 후 폐기시간, 가속시험의 6시간, 보증기간은 모두 통계적 의미가 다르다. 이 표의 not found는 이번 공개 검색의 한계이지 업체 내부에 자료가 없다는 단정이 아니다.

### 4.1 Etch: 교체가 자동화되면 정비 정책 자체가 달라진다

[현장·벤더] Lam Research, 2019-04-24, 고객 협업 보도자료. 통상 etch module 유지보수 청소가 월간 또는 주간으로 시행될 수 있다고 설명하며, Kiyo 모듈, Corvus R 교환형 edge ring, 진공 이송, long-life chamber components, waferless autoclean을 결합한 사례를 보고했다. 365일의 실적은 여러 기능의 결합으로 달성했으므로 ring 하나의 수명 또는 예지 알고리즘 단독 효과로 계산할 수 없다. https://newsroom.lamresearch.com/2019-04-24-Record-Productivity-Achieved-with-Lam-Research-Self-Maintaining-Equipment .

[특허] Tokyo Electron, US12567568 (2026-03-03 등록), 교체 필요 판단과 교체 가능 판단을 분리한다. 누적 RF time, RF power 관련 누적값, recipe 특정 step 기준을 예로 들며, wafer 또는 lot 작업 중에는 교체 가능 상태가 될 때까지 기다리는 구현을 설명한다. 교환 전후 cleaning, 진공 이송 및 seasoning도 포함된다. https://patents.justia.com/patent/12567568 .

[특허] Lam Research, US12444579 (2025-10-14 등록), RF 노출시간 및 침식률에서 ring별 높이 보정값을 추정하여 이동 가능한 ring을 보정하는 방식이다. https://patents.justia.com/patent/12444579 .

[제안] TAKT etch adapter에 다음 노출변수를 추가한다.

$$
u_{\rm RF}=\sum_k I_{\rm RF,on}(k)\Delta t_k,\quad
E_{\rm RF}=\sum_k P_{\rm RF}(k)\Delta t_k,\quad
u_{\rm eff}=\sum_k w_{\rm recipe,step}\Delta t_k.
$$

u_RF는 h, E_RF는 Wh(입력이 W 및 h인 경우), w는 기준 공정 대비 무차원 가중치, u_eff는 등가 RF h이다. 에너지 적분 자체는 정의일 뿐이며, RF 발생기 출력이 실제 ring 침식에 전달되는 에너지와 같다고 가정하지 않는다. 가중치는 측정으로 추정한다. 생산 제품군별 w, ring 두께 폐기 기준 mm, 보정 가능한 stroke, 경제적 보정 횟수: **not found**. 특허가 제안한 recipe-step 노출 기준을 참고하되 장비 공급사의 승인범위를 넘어 임의 보정하지 않는다.

### 4.2 CMP: 현장 연구가 보여주는 다중 소모품 최적화

[현장 연구] Toshihiro Morisawa(Hitachi), Hisahiko Abe, Kousaku Tachikawa, Toshihiro Nakajima(Renesas Technology), 2009, Journal of Advanced Mechanical Design, Systems, and Manufacturing 3(1), 47–57, Consumption Optimization in CMP Processes. DOI https://doi.org/10.1299/jamdsm.3.47 ; 공개 본문 https://www.jstage.jst.go.jp/article/jamdsm/3/1/3_1_47/_pdf .

이 연구는 실제 oxide-film CMP APC 자료로 pad/dresser/retaining-ring 사용시간과 반경별 제거율을 모델링하였다. 제품 lot는 25 wafers, blanket wafer로 별도 제거율 분포를 측정하는 간격은 10 polishing h(하루 1~2회), 규격 이탈 또는 교체 때 추가 계측이었다. 특정 공정 사례이지 다른 장비의 의무 sampling 주기는 아니다.

| 부품 | 설계 실험 중심값(h) | 모델 최적(h) | 현장 적용 |
|---|---:|---:|---|
| CMP retaining ring | 90 | 86 | 종전 120 → 90 h |
| Pad | 20 | 18 | 기존 한도 유지 |
| Dresser | 40 | 33 | 기존 한도 유지 |

위 논문 식 (5.1)의 소모 비용 구조는

$$
C=N_{\rm pad}P_{\rm pad}+N_{\rm dresser}P_{\rm dresser}+N_{\rm ring}P_{\rm ring}.
$$

N은 해당 평가기간 소비 개수, P는 개당 가격 및 교환 인건비를 포함하는 비용이다. 연구는 5수준×3품목에 대해 125가지 조합의 모의시험을 예시하며, 모델 기반 제어한도 설정에서 종전 대비 22% 소비비 감소를 보고한다. 이는 모델 계산 결과이며 실제 총 제조원가 감소율이나 모든 seed에서의 절감률이 아니다.

실험 Table 6-1/6-4 및 저자의 기간 환산은 retaining ring을 더 일찍 교환할 때 pad 소비가 감소하는 방향을 보여준다. 비교대상의 장비 수와 기간이 달라 단순 전후 평균을 인과효과로 간주하지 않는다. 논문의 가정 단가 ring $100, pad $200으로 계산한 1.5년 $35,000 절감 예도 실제 구입단가나 현장 실현액은 아니다. 출처는 위 DOI, §§5–7.

[시험] Doug Pysher, Brian Goers, John Zabasajja(3M), 2010, Materials Research Society Symposium Proceedings 1249, E02-04, Design, Characteristics and Performance of Diamond Pad Conditioners. https://multimedia.3m.com/mws/media/667824O/design-characteristics-performance-of-diamond-pad-conditioners.pdf?fn=DesignCharDiaPadCond.pdf . Fig. 5–6: Strasbaugh polisher의 in-situ conditioning 가속시험, IC1000 pad, DI-water 대 여러 slurry 비교. W slurry Fig. 6 조건은 IC1000 Perforated/Suba IV, W2000(1:1), 3% H2O2, 6.5 lbs이다. 6 h 후 cut-rate 유지율 15%와 55–65%는 conditioner 설계별 결과다. Fig. 6의 가로선은 시험 EoL의 cut-rate 한도를 나타낸다. 그림상의 임계값을 범용 숫자로 사용하지 않는다. 해당 가속시험에서의 임계 도달 결과를 실제 fab 수명으로 환산하는 acceleration factor, 반복 개수와 신뢰구간: **not found**.

[벤더] 3M의 Trizact CMP pad는 특정 설계에서 diamond conditioner를 없애는 방향을 제시하고, Trizact conditioner T-series는 pad wear-rate decay를 최대 4배 줄인다고 홍보한다. 이 숫자는 제품 비교 주장이다. Pad/conditioner가 항상 한 쌍으로 존재하거나 pad wear-rate가 단순히 높을수록 나쁘다고 가정하지 않는다. https://www.3m.com/3M/en_US/p/d/b40045199/ ; https://www.3m.com/3M/en_US/p/d/b5005469002/ .

### 4.3 Dicing: 직접 마모계측이 가능하다는 점이 중요하다

[벤더] DISCO DFD6363 제품 페이지: ABC(Automatic Blade Changer) 옵션은 수명 종료를 자동 감지하여 blade 교체 및 가공 재개를 수행하고, 사용 blade와 wafer를 기록한다. NCS(Non-Contact Setup)는 투과 센서로 blade tip 위치를 측정한다. 3D profiler 옵션으로 가공 홈의 폭과 깊이를 측정할 수 있다. 중간 dressing 기능도 있다. https://disco.co.jp/eg/products/dicer/dfd6363.html .

[벤더] DISCO ZH05 제품 설명은 diamond grit 농도에 따라 마모 속도와 chipping 크기가 함께 변한다고 설명한다. 농도 100은 체적 25% diamond grit를 뜻하는 예시다. 이것은 wear model의 재질 입력 근거이며 교체 한도는 아니다. https://www.disco.co.jp/eg/products/blade/zh05.html .

[벤더] DISCO troubleshooting에는 절단 깊이 이상 원인으로 blade 불균일 마모 외에 잘못된 setup, 변경된 절단조건, wafer/chuck 이물, vacuum, 오염된 NCS 센서 등을 열거한다. NCS 이상이면 blade 위치의 측정오류일 수 있다. https://www.disco.co.jp/eg/support/machine_trouble/ .

[제안] 절단거리 L, radius r, chipping width c의 직접 계측을 구별한다.

$$
L=\sum_{\rm cuts}\ell_i\ [{\rm m}],\qquad
w_b=\frac{r_{\rm start}-r_{\rm now}}{L}\ [\mu{\rm m/m}],\qquad
m_c=P(c>c_{\rm spec}\mid \mathcal Y).
$$

c는 µm, 제품별 최대 허용 chipping 및 관측 위치를 명기한다. blade radius와 돌출 높이를 혼동하지 않는다. spindle current(A)나 motor load는 다른 절단부하에도 영향을 받으므로 cutting material, feed, depth, speed를 조건으로 삼는 보조 신호로만 쓴다. 장비별 spindle current 대 blade RUL의 독립 검증식과 universal chipping limit는 **not found**.

### 4.4 Capillary: 사용량과 품질기준을 같이 관리한다

[시험] Kulicke & Soffa, 2021, VersaCap 3 제품자료 APS-001-02/2021. https://www.kns.com/KnS/assets/product-docs/Capillaries/VersaCap3.pdf .

| LED 패키지/bonder | 기재된 시험 개수 | wire | ball diameter | 품질 요구조건(자료의 gr 표기를 gram-force로 해석) | 경쟁 capillary 대비 평균 bond 수 |
|---|---:|---|---|---|---:|
| 1515/OptoLux | 30 | 0.7 mil Cu | 45–50 µm | shear >12 gf, pull >5 gf | +45% |
| 1515/ASM383 | 11 | 0.7 mil Cu | 45–50 µm | shear >12 gf, pull >5 gf | +33% |
| 2121/ConneX | 44 | 0.7 mil Cu | 43–47 및 47–55 µm | shear ≥20 gf, pull ≥5 gf | +84% |

원문 표기의 gr는 질량과 힘을 구별해 데이터 스키마에 보존한다. 0.7 mil=17.78 µm(단위 변환). 이 시험에 적용한 기준이며 일반 wire-bond 공정의 기준값으로 채택하지 않는다. 그룹별 원시 수명, censoring, test allocation, SD, CI: **not found**. 위 PDF의 제품 설명은 비교 평균과 조건을 확인하는 데 사용했다.

[표준] IEC 60749-22-1:2025는 wire bond pull과 파괴 양상 측정, -22-2:2025는 ball bond shear 측정의 범위를 규정한다. 두 시험 모두 파괴 시험이다. shear 시험의 thermosonic ball wire 적용 직경 15–76 µm; 일관된 shear 측정을 위해 ball height 4 µm 이상을 공개 초록에 명시한다. 이 숫자는 시험 적용조건이지 합격 shear 하중이나 capillary 수명은 아니다. https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 .

[제안] capillary의 bond count와 품질 판정을 별도로 저장한다. 표본 pull/shear force(N 또는 gf), ball diameter(µm), 파괴 양상, NSOP/NSOL의 원인분류, recipe의 force/ultrasonic/time과 lot/leadframe 정보를 연결한다. 표본 shear/pull은 모든 bond에서 실시간으로 제공되지 않으므로 측정되지 않은 wafer/die의 진짜 shear를 AMS에 보여주지 않는다. 시뮬레이션에서 공정조건 및 실제 오염/마모 상태로부터 발생한 관측과 실제 파괴시험 이벤트를 분리한다. capillary 마모에 대한 업체별 false alarm, sensitivity, 허용 shear 감소율: **not found**.

### 4.5 Probe card / final-test socket: 세정으로 회복되는 상태와 마모의 분리

[현장·벤더] FormFactor, 2009-08-11, Takumi parametric probe card 고객 Elpida Memory 보도자료: 다수 중 일부 생산 카드가 2년 넘게 가동하며 1,500만~1,600만 contact cycles에 도달하고 계속 사용 중이었다. 관찰 종료까지 생존한 카드로 해석해야 하며 파손시간과 혼동하지 않는다. https://www.formfactor.com/press-release/formfactor-reaches-reliability-milestone-with-takumitm-parametric-probe-card/ .

[벤더] FormFactor의 Pyramid Probes 세정지침(2022)은 청소 overtravel로 35–75 µm가 자사 환경에서 유용했다고 하며, 세정당 10–30 touchdowns, 초기 10 touchdowns부터 최적화할 수 있다고 설명한다. 2019 기술자료는 청소 빈도가 너무 낮으면 테스트 수율이 저하되고 너무 높으면 probe 수명·설비 활용이 저하되는 trade-off를 설명한다. 이것은 특정 probe family 지침이며 제품 시험의 touchdown 주기가 아니다. https://www.formfactor.com/blog/2022/3-recommended-abrasive-cleaning-media-for-online-pyramid-probes-cleaning/ ; https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ .

[벤더] Cohu cBoa는 고주파 final test 또는 wafer test용 contactor/probe head이며 저항 안정성과 청소 간 운전시간을 강조한다. 또 다른 Cohu probe-card 제품은 field-replaceable probes를 제공한다. https://www.cohu.com/cboa ; https://www.cohu.com/interface-solutions/probe-card/ . 부품 단위의 replacement가 card 전체 교환보다 적합할 수 있는 구조적 근거이나 실제 가격 차이와 수리시간: **not found**.

[제안] 접촉저항은 가능하면 Kelvin 측정 기준을 기록한다.

$$
R_c=\Delta V/I\ [\Omega],\qquad
r_{\rm retry}=N_{\rm contact\ retry}/N_{\rm tested}.
$$

R_c의 측정 경로, 전류, temperature, overdrive 및 DUT/패드 재질을 함께 저장한다. r_retry의 분모는 동일한 시험 시도 정의를 적용한 DUT 수(재시험 중복 여부를 계약에 명시). 실제 test yield, contact-failure bin 및 재시험 회복률을 구분한다. 높은 저항이 발견되면 세정 후 회복 및 known-good check를 수행하고, 비가역 마모나 반복 경보이면 probe/head/socket 교체를 검토한다. 기존 F03에 수록된 Tektronix의 직접적인 세정 비용·수율 trade-off도 참고한다: https://www.tek.com/en/documents/whitepaper/probe-card-tutorial . 저항 공통 limit, cleaning 간 실제 수명 분포, socket별 평균 삽입 life: **not found**.

### 4.6 Resist / developer filter: 압력차와 결함을 함께 사용

[벤더] Entegris의 photolithography POU filter compatibility 자료에는 적어도 매년 교환을 권고하는 내용이 있다. 보증 1년은 출하 기준이며 달력 교환 권고를 Weibull 평균수명으로 사용할 수 없다. https://www.entegris.com/en/home/resources/technical-information/chemical-compatibility/chemical-compatibility-photolithography-pou-filters-and-flushing-shells.html .

[시험] L. D’Urzo, A. Xia, Aiwen Wu(Entegris), P. Foubert(imec), H. Stokes, Y. Thouroude(Dainippon Screen Deutschland), Point-of-Use Filtration Strategy for Negative Tone Developer in Extended Immersion and Extreme Ultraviolet Lithography, Entegris application note, 2018년경(정확 발행일 not found). https://www.entegris.com/content/dam/web/resources/application-notes/appnote-point-of-use-filtration-strategy-8591.pdf . 193 nm lithography에 사용되는 n-BA developer, L45P100 patterned wafer, 5 nm UPE 및 10 nm PTFE 비교. Fig. 4의 fresh/old UPE는 노화에 따른 embedded particle 및 micro-bridge 증가를 보여준다. 관측값은 정규화 defect count이지 절대 불량수 또는 사용시간이 아니며, raw counts와 정규화 분모·교체시간·처리 L의 상세는 **not found**. Developer filter 실험을 photoresist filter lifetime으로 그대로 전이하지 않는다.

[제안] 차압 ΔP=P_in−P_out(Pa), 여과 유량 Q(L/min), 누적 여과량 V=∑Q Δt(L), 유출 particle count 또는 제품 wafer defect count/wafer를 함께 기록한다. 동일 유량·점도·온도에서만 차압의 변화가 막힘 신호로 비교 가능하다는 모델 조건을 두고, 멤브레인 자체의 열화·용출에 대한 독립 품질 신호를 둔다. gas filter에 대해서도 Entegris가 유량 제어로 차압 증가·오염 위험이 가려지는 문제를 설명한다. 단, gas filter 자료는 liquid resist의 계수 근거가 아니다. https://info.entegris.com/hiding-in-plain-sight-technical-wp . Resist별 차압 교환 기준, throughput-to-failure 분포, membrane shedding threshold: **not found**.

## 5. 센서 신호와 가상계측(VM): 현장에서 어떤 근거를 사용해야 하나

| 부품 | 주요 관측(권장 단위) | 교란 및 구별해야 할 상태 | 근거 |
|---|---|---|---|
| Etch ring | Edge/center etch-rate 차이(nm/min), CD 차이(nm), profile tilt(°), ring thickness/height(µm), RF step exposure(h), OES intensity | chamber seasoning, RF/gas/recipe, 온도, wafer 차이; OES endpoint 자체는 ring 진단이 아님 | Wang, Lee, Nam, Kushner(2021), JVST A 39, 063002, 정확 DOI https://doi.org/10.1116/6.0001225 ; Lam 보정 특허 https://patents.justia.com/patent/12444579 ; Oxford Instruments https://plasma.oxinst.com/service-support/upgrades/endpoint-detectors |
| CMP pad/conditioner/ring | MRR(nm/min), 반경별 제거율, WIWNU(%), groove depth(µm), pad cut rate(µm/h), slurry/pressure/speed | Pad glaze/conditioner aggressiveness/retaining ring/슬러리 교체가 서로 영향 | https://doi.org/10.1299/jamdsm.3.47 ; https://multimedia.3m.com/mws/media/667824O/design-characteristics-performance-of-diamond-pad-conditioners.pdf?fn=DesignCharDiaPadCond.pdf ; https://patents.google.com/patent/US20050287927A1/en |
| Blade | NCS tip 위치, radius loss(µm), kerf width/depth 및 chipping(µm), cut length(m) | 테이프/chuck 이물, setup 오류, sensor 오염, 재질 및 가공조건 | https://disco.co.jp/eg/products/dicer/dfd6363.html ; https://www.disco.co.jp/eg/support/machine_trouble/ ; https://www.disco.co.jp/eg/products/blade/zh05.html |
| Capillary | bond count, destructive shear/pull, ball diameter, 파괴모드, 공정 조건 | wire/pad/material/force/ultrasound/temperature, capillary 오염 또는 마모 | https://www.kns.com/KnS/assets/product-docs/Capillaries/VersaCap3.pdf ; https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 |
| Probe/socket | contact resistance(Ω), contact fail/retry bin, touchdown/insertion, clean 전후 회복 | 표면오염, contact force/overdrive, DUT 불량과 접촉불량 구분 | https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; https://www.cohu.com/cboa ; https://www.tek.com/en/documents/whitepaper/probe-card-tutorial |
| Resist/developer filter | ΔP(Pa), Q, throughput(L), particle count와 defect/wafer | 화학물질/점도·온도, 펌프 보상, 필터 재질 및 용출 | https://www.entegris.com/en/home/resources/technical-information/chemical-compatibility/chemical-compatibility-photolithography-pou-filters-and-flushing-shells.html ; https://www.entegris.com/content/dam/web/resources/application-notes/appnote-point-of-use-filtration-strategy-8591.pdf |

[제안: 명확한 KPI 정의] film removal rate와 edge residual의 예:

$$
MRR_i=(h_{i,\rm before}-h_{i,\rm after})/\tau,\quad
e_{\rm edge}=\overline{MRR}_{\rm edge}-\overline{MRR}_{\rm center},\quad
WIWNU_{\sigma}=100\,s(MRR_i)/\overline{MRR}.
$$

h는 nm, τ는 min, MRR 및 e_edge는 nm/min, WIWNU_sigma는 %. Edge 및 center 계측 위치, n개 측정값 및 표본 표준편차의 정의를 고정한다. 이는 TAKT에서 사용할 수 있는 정의이며 SEMI가 이 WIWNU 분모를 지정한다는 주장 아님. 현장 CMP 연구는 반경별 분포 및 제거율의 관리 근거를 제공한다. https://doi.org/10.1299/jamdsm.3.47 . Max–min 기반 등 다른 공정 WIWNU 정의와 섞지 않는다.

### 5.1 업체가 실제로 보고한 VM 배포

[현장·벤더 공동체 발표] Hideki Matsuhashi, Weldom Xie, Luo Hong, Hansel Lo, Dane Bailey, Patrick Fernandez, Nobuchika Akiya, Michael Yu, Jim Jensen, PDF Solutions, 2009 AEC/APC Symposium Asia, Online Deployment of Robust Metrology Prediction Model. https://www.pdf.com/wp-content/uploads/2020/02/online_deployment_robust_met_pred_model_aec-apc_Asia09.pdf .

65 nm 양산 CVD SiC cap layer 사례에서 step별 센서 요약 및 wafer ID 정렬로 optical thickness VM을 만들고 1년 이상 온라인에서 사용했다고 보고한다. 측정·예측 상관계수 >0.9, 사례 lot 25장 중 4장 optical 측정, 나머지 21장은 예측이었다. 실제 측정값만 요동하고 VM은 안정적일 때 계측기 광원 이상을 발견한 사례가 중요하다. VM 오차가 크다고 공정 장비의 부품 마모로 바로 확정하는 것은 잘못이다. 원시 데이터, RUL error, 전체 운영 false-alarm rate, 모델 calibration 및 교체정책 경제성: **not found**.

[현장 연구] Hitachi/Renesas의 위 CMP 연구는 기존 APC 및 blanket-wafer 분포를 교체제어 한도에 연결한 사례다. https://doi.org/10.1299/jamdsm.3.47 . SEMI ASMC 2023 session 4에는 STMicroelectronics 참여 CMP R2R random forest 발표와 GaussLabs의 adaptive online VM 발표가 포함된다. 이는 산업에서 해당 주제를 개발하고 있음을 보여주지만 행사 목록만으로 성공률이나 RUL 검증 수치를 추정할 수 없다. https://www.semi.org/en/connect/events/advanced-semiconductor-manufacturing-conference-asmc/2023-session-4-advanced-process-control .

### 5.2 AMS에 필요한 VM 계약

[제안] 실제값 y_i, 해당 시점까지 관측된 입력 x_i로 예측한 yhat_i, recipe/state/maintenance epoch별 예상오차 분포를 구분한다.

$$
\widehat y_i=f_\theta(x_{i,\rm observed}),\qquad
e_i=y_i-\widehat y_i,\qquad
z_i=e_i/\widehat\sigma_{\rm recipe,epoch}.
$$

y, yhat, e의 단위는 동일. z는 무차원. 계측 y_i가 존재할 때에만 e_i를 계산한다. 실제값이 없으면 VM의 예측분포와 기존 관측만 사용한다. 계측기 자체의 불량 가설을 AMS 원인 tree에 포함한다.

검증을 다음 3단계로 나눈다.

1. VM: 실측이 존재한 표본에서 RMSE, bias 및 예측구간 coverage를 평가. 장비·recipe·부품 인스턴스·교체 epoch를 분리하여 시간순 외부검증.
2. 원인진단: 교체·검사·실물검증으로 확인된 소모품 단위 원인 분류의 precision/recall, 미확정 건의 비율. 공정결과 예측 성능과 다름.
3. 예후: horizon별 위험확률의 calibration, 예고시간 및 검사·조치 가능 비율. 목표 고장수명 T가 검사에서만 확인되면 interval censoring을 반영. 실제 POMDP/RUL 대 age-only 현장 benchmark는 not found.

[제안 지표]

$$
RMSE=\sqrt{\sum_{i=1}^{n_m}(y_i-\widehat y_i)^2/n_m},\qquad
BS_d=\sum_{i=1}^{n_d}(p_{i,d}-I_{i,d})^2/n_d.
$$

n_m은 실측-예측 대응 건수, n_d는 d 시점까지 사건 유무가 확인된 평가 건수, I=1은 정의한 실패 발생, p는 예측 확률. 검열이 있으면 단순 Brier score의 평가 가능한 표본이 편향될 수 있으므로 검열을 별도로 분석한다. 규격 적합, 시간 순 검증, uncertainty 조건부 품질을 별도 출력한다. 근거: ISO 13379-1 및 13381-1의 진단/예후 범위 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/80/88027.html?browse=tc ; https://www.iso.org/standard/88029.html ; 실제 VM 계측 이상 사례 위 PDF Solutions 발표.

## 6. 실제 수명 데이터를 얻는 방법 — E189 기반 이력과 검열

### 6.1 필요한 자료 구조

SEMI E189가 정의하는 제거·설치·검증·사용·위치 상태를 참고하여 아래 필드를 TAKT가 추가로 요구한다(제안이며 E189의 정확한 객체 schema라고 주장하지 않음). ISO 14224의 장비·고장·정비 데이터 분류도 참고하되 산업 적용범위를 구분한다.

| 데이터 | 최소 저장 필드 |
|---|---|
| 부품 인스턴스 | part_instance_id, part_number, manufacturer, material/revision, supplier_lot, installed_location, chamber/module/head/site |
| 장착 및 검증 | install_ts, removal_ts, approved_by, verification_result, first_qualified_run, prior_part_id |
| 사용량 | raw_counter, counter_unit, counter_reset_reason, delta_usage, calendar_age, recipe_id, step_id, wafer/lot/DUT association |
| 상태 | signal_id, sensor_quality, observation_ts, result_available_ts, measurement_unit, measured/VM flag, recipe/state, detection_limit, health_indicator |
| 정비 | work_order_id, approved_ts, scheduled_start, scheduled_finish, actual_start, actual_finish, tasks, spares, labor, qualification_status |
| 제거원인 | quality_limit, physical_failure, scheduled_PM, opportunity, upgrade, contamination, unknown, reason_confirmed |
| 검열 | last_known_good, first_known_bad, event_observed, right/interval censoring, final_followup, censor_reason |
| 비용·결과 | part_cost, labor_cost, extra downtime, dummy wafers, qualification, scrap/rework, false reject, accepted good units |

원문: https://store-us.semi.org/products/e18900-semi-e189-specification-for-equipment-management-of-consumables-and-durables-emcd ; https://www.iso.org/standard/64076.html ; https://www.semi.org/en/products-services/standards/information_and_control ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-work-orders .

nominal usage cap과 실제 사용량, 실제 관측된 고장시점과 단순 교체시점을 명시적으로 분리해야 한다. NIST/SEMATECH e-Handbook, censored data: https://www.itl.nist.gov/div898/handbook/apr/section4/apr41.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm .

### 6.2 Weibull 피팅의 현장 함정

각 부품 i의 관측 사용량 u_i와 실제 실패 여부 δ_i(1=관측된 실패, 0=기능적으로 살아 있는 채 관측 종료)를 알고 검열이 조건부 비정보적이라는 가정이면

$$
\mathcal L(\beta,\eta)=\prod_i f(u_i)^{\delta_i}S(u_i)^{1-\delta_i}.
$$

정상 확인 시점 l_i와 최초 불량 확인 r_i 사이에 실패한 경우에는 기여도가 F(r_i)−F(l_i)다. f는 해당 사용량 단위당 확률밀도, S/F는 무차원. NIST/SEMATECH의 MLE 및 multicensoring 설명과 일치한다. https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; IEC 61649 https://webstore.iec.ch/en/publication/5698 .

[제안] 품질 이상을 감지하여 일찍 교체하면 censoring이 잠재수명 및 관측 신호에 의존할 수 있다. 이를 무작위 검열과 동일하게 처리한 단순 Weibull은 실제 기능수명을 잘못 추정할 수 있다. 원인별 event definition, 위험에 기반한 제거 정책, covariate를 기록하고 condition-dependent removal을 반영한 모델 또는 민감도 분석을 수행한다. 주기 교체 이력에서 단순히 관측된 교체 간격에 Weibull을 적합하여 latent failure distribution이라고 부르지 않는다.

실제 개체 자료가 없을 때는 내부 beta=3에서 복수의 beta/eta 및 관측 잡음 조건을 가정해 정책의 민감도만 평가한다. 그 결과는 현실 수명 검증과 다른 항목으로 보고한다. 수명 추정 코드의 검증에는 NIST의 검열 예제가 공개되어 있다(10개 failure times와 500 h에서 10개 생존 종료 관측; 반도체 소모품 데이터는 아님): https://www.itl.nist.gov/div898/handbook/apr/section4/apr413.htm .

### 6.3 내부 simulator에서 관측 불가능한 값

[제안] 물리 엔진은 true life, latent wear, injected cause를 보유할 수 있다. 그러나 AMS 정책에는 사용량, 적법하게 생성된 계측, 실제 작업지시와 관측 가능한 부품 ID만 전달한다. true life를 feature로 쓰거나 작업 이후 결과를 판단 이전 관측처럼 제공하면 불완전 관측 실험이 성립하지 않는다. 판정기(oracle)는 별도로 유지한다.

물리상태의 예: x=(irreversible wear, reversible contamination, compensation, actual functionality). CLEAN은 contamination을 줄일 수 있으나 wear를 자동으로 0으로 만들지 않는다. REPLACE는 신규 개체 생성 및 상태 초기화를 수반하지만 설비가 qualification을 통과한 후 생산을 재개한다. 근거: 실제 probe cleaning의 수명 trade-off https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; DISCO dressing/ABC https://disco.co.jp/eg/products/dicer/dfd6363.html ; Lam chamber 교체·재qualification 설명 https://newsroom.lamresearch.com/2019-04-24-Record-Productivity-Achieved-with-Lam-Research-Self-Maintaining-Equipment .

## 7. 정기 PM과 기회정비: 기존 작업지시가 있다고 진단이 실패한 것은 아니다

### 7.1 실제 작업지시를 기준으로 한 행동

[벤더] Maximo는 meter 한도 초과에서 작업지시를 생성할 수 있고, PM record 계층에서 관련 작업지시를 함께 생성할 수 있으며, condition-monitoring 측정점 및 job plan을 연결한다. https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-work-orders ; https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=records-master-pm-frequency-schedules . VDI 2890은 검사·정비 작업계획의 통합을 다룬다. https://www.vdi.de/en/home/vdi-standards/details/vdi-2890-planned-maintenance-instruction-on-creating-of-maintenance-lists . TEL 특허는 교체 필요와 생산 중 교체 가능 여부를 분리한다. https://patents.justia.com/patent/12567568 .

[제안] 정비 작업이 존재하는 것, 승인되었는지, 동일 part_instance가 포함되었는지, 필요한 시점 전에 완료되는지를 별도로 비교한다.

| 기존 작업 상태 | AMS 진단 결과 | 실제 권장 조치 | 추가 경제가치 판정 |
|---|---|---|---|
| 동일 소모품, 정상 예정, 위험 낮음 | 원인 적중 | existing work_order에 진단 증거 첨부/확인 | 일정·범위가 그대로면 0 |
| 동일 부품 승인, 그러나 예정 완료까지 위험 높음 | 원인 적중 | 앞당김 또는 그때까지 lot hold/추가검사 | 종전 대비 추가 위험 감소−추가 비용 |
| 장비 PM만 승인, 소모품 미포함 | 해당 part 원인 적중 | 기존 job plan에 교체/검사 추가 | 독립 작업 대비 공유 downtime의 한계비용 |
| 예약됐으나 검사상 불필요, 절대 cap 아님 | 위험 낮음, 불확실성 관리 가능 | 승인권자에 연기 제안 | 회피한 조기교체비−증가 위험 |
| 작업 없음, 높은 위험 | 원인·행동 후보 확보 | 신규 작업 발행 또는 lot hold | baseline 대비 순비용 |
| 조치 불가능 또는 사건 자가종료 | 원인 적중 가능 | 진단 또는 기록·감시만 | 발생하지 않은 조치에 해결 credit 부여 금지 |

원래 작업지시를 실제로 지우거나 안전한도·공급사 절대 한도를 초과시키는 자동 변경은 정책에 넣지 않는다. 작업지시 수정 권한, 선행 조건과 품질 검증을 별도 gate로 둔다.

기회정비 모델의 이론 근거(기존 보고서 참조): scheduled/unscheduled maintenance opportunities https://link.springer.com/article/10.1007/s11134-019-09627-w ; https://research.tue.nl/p/en/research-outputs/condition-based-maintenance-at-both-scheduled-and-unscheduled-opp . 반도체 업계에서 아래 AMS 점수 체계를 그대로 사용하는 표준은 **not found**.

### 7.2 AMS funnel의 새 점수 제안

현재 4/5 소모품 사건의 승인된 작업 때문에 레버가 없는 현상을 진단 실패와 섞지 않는다.

$$
D_e=I(\widehat c_e=c_e^{\rm true}),\quad
A_e=I(\text{실현 가능한 추가 행동 존재}),\quad
M_e=I(\text{기존 승인 작업과 동일 원인/부품의 범위 일치}).
$$

D는 diagnostic correctness, A는 actionable 여부, M은 existing-order matching 여부다. 추가 행동이 없더라도 D=1, M=1이 가능하다. 사건 수준 상태는 아래처럼 정의한다.

$$
\Delta J_e=J_e(\pi_{\rm frozen\ baseline})-
J_e(\pi_{\rm baseline}+\Delta a_e).
$$

J는 동일 기간 총비용, 비용 단위는 판 장부의 통화 또는 비용 점수. 동일 기존 schedule, seed, 상태로 비교한다. 승인된 작업을 그대로 시행해 fault가 없어지면 physical clearance 자체는 기록할 수 있으나 AMS 추가 해결 credit은 0이다. 교체 후 동일 증상이 사라져도 함께 교체된 다른 부품이 있으면 개별 원인 확인은 아직 불완전할 수 있다.

별도로 다음 분모를 명시한다.

- 진단 성공률 = 적중 사건 수 / 원인을 채점 가능한 전체 사건 수.
- 승인작업 매칭률 = 정확히 일치한 사건 수 / 비교 가능한 기존 승인작업 보유 사건 수.
- actionable coverage = 추가 조치 후보가 있는 사건 수 / 채점 가능한 전체 사건 수.
- 실행 성공률 = 실제 추가 조치를 실행하여 물리적으로 확인된 성공 건수 / 실제 추가 조치 실행 건수.
- end-to-end incremental resolution = 기준 정책 대비 개선이 확인된 사건 수 / 채점 가능한 전체 사건 수.
- 경제성은 paired ΔJ, 품질 및 안전 위반을 별도 보고. 비개입이나 자가종료는 원인 정답과 추가 효과를 분리.

기존 AMS 총 81건의 종전 funnel은 그대로 보존한다. 분모가 다른 성공률을 곱하지 않으며, 기존 불합격을 새 분류로 소급하여 성공으로 바꾸지 않는다. SEMI E133의 분리된 공정제어 기능, E189의 부품 추적, E10의 상태기록과 연계할 수 있는 프로젝트 제안이다. https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; https://store-us.semi.org/products/e18900-semi-e189-specification-for-equipment-management-of-consumables-and-durables-emcd ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization .

## 8. 경제성: 수명 연장보다 양품 단위당 비용과 위험이 중요

### 8.1 표준과 실제 비용

SEMI E35-1022의 공개 설명은 unit production cost effectiveness를 목표로 하며 직접 측정한 입력값을 우선하고, 수율손실에 연동된 비용 및 기업 기밀자료가 필요하다는 점을 명시한다. https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment . SEMI E10의 RAM 지표와 E79의 장비 생산성은 비용 및 가동 손실 해석을 지원한다. https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity .

[제안: E35의 취지에 맞춘 TAKT 간소 장부이지 E35 공식 전체 산식은 아님]

$$
C_{\rm total}=
C_{\rm part}+C_{\rm labor}+C_{\rm inspection}
+C_{\rm qualification}+C_{\rm rework/scrap}
+C_{\rm downtime}+C_{\rm inventory}+C_{\rm energy},
$$

$$
COO_{\rm sim}=C_{\rm total}/N_{\rm accepted}.
$$

C 항목은 같은 비용단위, N_accepted는 동일 공정 경계에서 품질 통과한 생산단위 수. N_accepted=0일 때 비율을 0으로 만들지 않고 미정의/생산실패로 표시한다. 다운타임과 생산량 감소를 이미 COO 분모가 반영한다면 별도의 lost-output 비용을 동일 손실에 중복 계산하지 않도록 회계 경계를 정의한다.

실제 조기 교체는 부품비뿐 아니라 대기·설비 재승인·dummy/monitor wafers를 포함할 수 있다(Lam 실제 교환 설명 및 Hitachi/Renesas의 blanket wafer 계측). https://newsroom.lamresearch.com/2019-04-24-Record-Productivity-Achieved-with-Lam-Research-Self-Maintaining-Equipment ; https://doi.org/10.1299/jamdsm.3.47 . 장비별 실제 계약가격, 정비 공수, 품질 손실 원가, 분당 lost margin, 승인 소요시간의 공통 산업값은 **not found**. 논문 가정단가를 fab 실제 단가로 사용하지 않는다.

### 8.2 한계비용과 PM 선택

[제안] 다음 정비 완료까지 d, 믿음상태 b, 행동 a의 공통 horizon H에 대한 경제적 차이를 계산한다.

$$
Q_H(a|b)=
C_{\rm direct}(a)+E[C_Q+C_F+C_{\rm downtime}+C_{\rm future}|b,a],
\quad
a^*=\arg\min_{a\in A_{\rm feasible}}Q_H(a|b).
$$

C_direct는 검사·부품·작업·재승인 직접비용, C_Q는 품질손실, C_F는 직접비용에 이미 포함되지 않은 고장 후 추가 손실, C_downtime은 동일 경계에서 계상한 가동손실, C_future는 horizon 말 잔존상태 및 미래 정책 비용의 공통 평가분이다. 중복 항목을 명확히 제외한다.

기존 PM의 작업 종료가 T0, 부품을 포함한 뒤 종료가 T1이면 추가 다운타임은

$$
\Delta t_{\rm down}=\max(0,T_1-T_0),
$$

단 다른 생산제약이 동일할 때의 단순 근사이며 작업 병렬성, 자원·검증 제약에 따라 실제 schedule로 다시 계산한다.

단일 위험 임계치 근사:

$$
p_d L_F+E[L_Q(d)|b] > \Delta C_{\rm replace}
$$

이면 앞당김 검토. p_d는 예정 완료 전 사건확률, L_F는 현재 대기 대비 추가고장 손실(품질과 중복되지 않도록 정의), L_Q는 대기 동안의 점진적 품질 손실, ΔC_replace는 기존 일정 대비 조기 교체가 만드는 순비용 차이. 단순 risk threshold p_d > ΔC_replace/L_F는 L_F>0, 품질손실을 별도 무시, 동일 후속정책, 교체가 해당 위험을 제거한다는 조건에서만 적용된다. 따라서 고정 0.9나 0.5 같은 공통 확률을 쓰지 않는다. 품질·안전의 필수 기준 위반은 기대비용과 별도로 금지한다.

공식 숫자가 아닌 비용관계의 실무 근거: E35 https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment ; probe cleaning의 수율/수명 절충 https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; CMP의 다중 부품 소비 최적화 https://doi.org/10.1299/jamdsm.3.47 .

### 8.3 검사 가치와 AMS의 79초 제한

[제안] 관측 z를 추가로 얻는 검사의 기대 정보가치:

$$
EVSI(z)=\min_a E[C(a)|b]-
E_z[\min_a E[C(a)|b,z]],
$$

$$
NVSI=EVSI-C_{\rm inspect}-C_{\rm delay}.
$$

비용 단위는 원 또는 판 비용. z는 추가 검사의 확률변수이며 a는 검사 결과 후 실제 선택 가능한 행동이다. 첫 항은 검사 없이 최적 행동, 두 번째 항은 결과를 본 뒤 최적 행동의 기대비용이다. 단순 예상 교체 절감액은 EVSI가 아니라 조치 순가치다. 검사 결과가 행동을 바꾸지 않는다면 이상적 EVSI는 0이다. 실제 양산의 검사·작업시점과 기존 PM 계획을 반영한다(IBM Maximo condition monitoring, https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-condition-monitoring ; CMP의 blanket wafer 계측 비용 고려, https://doi.org/10.1299/jamdsm.3.47 ).

79초짜리 full what-if를 모든 부품에서 실행하지 않는다. E189 기반 현재 부품 목록에서 실제 변경 가능한 후보를 만들고 위험과 추가 비용으로 inexpensive screening한다. 추정값 및 오차한계로 보아 유망한 후보를 순서화하고 남은 실측 실행예산에 맞춰 평가한다. 고정 top 5 장비가 아니라 관측과 실제 작업 가능성으로 후보를 제한한다. 계산예산 내 후보가 불충분하면 미평가 상태로 보고하고 해결을 보장하지 않는다.

## 9. 권장 정책군 및 검증 계획

다음 실험 팔은 새 설계 제안이며 현장 도입률·효과 크기를 주장하지 않는다. E189/E133의 인터페이스, E35의 비용 취지, RCM, 위의 현장·벤더 사례가 근거다.

| 팔 | 정책 | 비교 목적 |
|---|---|---|
| P0 | 현재 활성화된 nominal usage + 승인 PM 정책 | 원래 baseline, 동일 seed·scenario |
| P1 | 부품별 usage/calendar cap과 quality alarm | 실무적 counter+condition limit |
| P2 | P1 + reversible contamination에 대한 검사/clean/dress/허가된 compensation | 교체와 상태회복 구별의 효과 |
| P3 | P2 + 관측 history 기반 posterior failure/quality-risk | 불완전 관측 활용의 추가 가치 |
| P4 | P3 + PM 작업지시 범위·앞당김·기회교체 및 비용비교 | schedule 중복 제거와 경제성 |
| Oracle | true cause/latent life를 판정 실험에서만 사용 | 물리적 해결 가능성 및 정보 상한, 제품에는 배포하지 않음 |

각 팔에서 cap, 상태 정의, 신호의 observation error, metrology latency, 부품 공급/작업 리드타임, 실제 생산계획, 승인작업을 고정 또는 명시적으로 변경한다. P0를 의도적으로 나쁜 정책으로 만들지 않는다. 내부 공통 seed 설계에 더해 동일 part_instance의 수명을 교체 정책 간 어떻게 짝지을지도 사전 정의한다. 동일 부품 종류의 설치 순번 또는 독립 랜덤 스트림을 사용하되 정책이 달라 추가 부품이 생기는 경우 잘못된 공통난수 대응을 피한다.

필수 시험:

- 같은 nominal usage의 서로 다른 latent lifetime 두 개체를 생성하고 AMS가 실제 증상 차이만으로 구별할 수 있는지.
- 상태정보가 무의미하거나 지연된 경우 P3가 P1보다 나빠지는 영역을 보고하는지.
- ring 보정·probe 세정·dressing이 오염/형상만 회복하고 마모가 남는 경우 및 교체가 필요한 경우.
- 기존 PM 동일 부품 포함/누락, 이미 승인됐지만 늦은 경우, 작업 취소 불가, 재고 없음.
- CMP처럼 부품간 상호작용이 있을 때 개별 수명 연장이 전체 소모비 증가를 만들 수 있는지.
- 센서 고장, 계측기 이상, recipe 변경, 교체 직후 seasoning 및 verification으로 인한 false alarm.
- 유한 horizon 종료 직전 조기교체가 부품비만 계상되거나 미실현 고장위험이 누락되는 문제. 동일 horizon 잔존상태 처리와 실제 good output을 보고.
- 평균 비용, seed별 paired difference, 극단 품질손실, 잘못된 경보, 검사횟수, 실제 소모량 및 정비 다운타임을 별도로 보고.

정책 선택은 안전·품질 hard gate, 기준 정책 대비 경제성, 진단 정확도의 세 축으로 분리한다. 사용자의 내부 판정 계약이 현재 모든 seed에서 경제손실이 없어야 한다면 그 계약은 유지하되 평균 기대비용과 전 seed 통과율을 별도 표시하여 해석한다. 어느 기준으로 production release할지 별도 의사결정이 필요하다. 외부 표준은 이 프로젝트의 all-seed 계약을 요구하지 않는다.

## 10. 공개 연구의 공백과 한계

1. focus ring, CMP pad/conditioner, blade, capillary, probe/socket, resist filter 각각의 실제 fab 개체별 complete/censored lifetime dataset, fitted beta/eta 및 confidence interval: **not found**. 수명 기준에 관한 특허/벤더 설명과 현장 소비량/시험 평균은 확보했으나 대체할 수 없다.
2. 공개적으로 접근 가능한 품목별 process symptom–실제 수명–정비결과가 연결된 원시 데이터, 노화 구간별 민감도/특이도, 품목별 delay-time 분포: **not found**.
3. 업계 공통 고장비/부품가격, wafer 손실원가, 품목별 경제적 최적 임계값 및 full-POMDP 생산배포 비율: **not found**. SEMI E35도 실측·기업 내부자료 필요성을 밝힌다. https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment
4. 실제 고객 사례는 벤더 보고와 특정 업체의 공정 연구를 구분하였다. 선택된 성공 사례의 대표성과 독립 검증은 별개다. 특히 Lam 365일을 링 하나의 수명으로, FormFactor 1,500만~1,600만 접촉을 완결된 failure time으로, K&S 상대평균을 Weibull 분산으로, 3M accelerated hours를 양산 pad 수명으로 사용하지 않는다.
5. SEMI/ISO/IEC/SAE 유료규격의 본문 전 조항은 열람하지 못했으므로 공개 공식 초록과 표준기관 자료만 사용하였다. 그 이상 조항별 규정·인증 적합성은 판정하지 않았다. 3M 및 Entegris PDF 그림은 페이지 이미지 확인, K&S/PDF Solutions/Morisawa 논문은 공개 텍스트를 읽었으나 페이지 이미지 요청이 cache miss로 실패했다. 해당 자료의 텍스트에 명시된 값만 사용하고 그림의 정밀한 수치 추출은 하지 않았다.
6. 기존 일반 보고서와 불가피한 중복은 age replacement, delay-time/POMDP 기준식, ISO 13381 및 일부 원래 센서 물리 근거에 한정했다. 신규 핵심은 SEMI E189, E133/E35/E10, CMMS 구현, Hitachi/Renesas 현장 연구, DISCO/Lam/TEL, FormFactor/K&S/3M 및 Entegris의 직접 자료다. 공개 자료가 부족한 범위에서 수치 보정 대신 계측·검열·진단·작업지시 계약을 제안하였다.

## 11. 우리 경우에 무엇이 달라져야 하는가 → 근거

| 권고 | 출처(원문 URL) |
|---|---|
| 부품 개체 ID, 설치/제거/사용/검증 이벤트를 별도 엔터티로 만든다. 고장 주입과 교체 작업지시를 부품 개체에 결속한다. | SEMI E189-0524E https://store-us.semi.org/products/e18900-semi-e189-specification-for-equipment-management-of-consumables-and-durables-emcd |
| 기존 사용량 기준은 유지하고 recipe-step 노출 및 품질 기준을 추가한다. 장비마다 단위와 절대상한을 등록한다. | Tokyo Electron US12567568 https://patents.justia.com/patent/12567568 ; Hitachi/Renesas 2009 https://doi.org/10.1299/jamdsm.3.47 |
| 교체만이 아니라 검사/세정/dressing/승인된 보정을 레버로 모델링한다. 회복 가능한 오염과 비가역 마모를 분리한다. | DISCO https://disco.co.jp/eg/products/dicer/dfd6363.html ; FormFactor https://www.formfactor.com/blog/2019/probe-cards-online-cleaning-frequency-vs-trade-offs/ ; Lam https://patents.justia.com/patent/12444579 |
| 공정 예측, 진단, RUL을 별도로 검증하고 계측기 자체의 이상을 원인 후보에 넣는다. | SEMI E133 https://store-us.semi.org/products/e13300-semi-e133-specification-for-automated-process-control-systems-interface ; PDF Solutions 2009 https://www.pdf.com/wp-content/uploads/2020/02/online_deployment_robust_met_pred_model_aec-apc_Asia09.pdf |
| 이미 승인된 PM이 있으면 기존 작업의 대상·완료시각을 비교하고 진단적중과 추가 실행가치를 분리한다. | IBM Maximo https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=overview-work-orders ; VDI 2890 https://www.vdi.de/en/home/vdi-standards/details/vdi-2890-planned-maintenance-instruction-on-creating-of-maintenance-lists |
| 소모품별 실제 수명 분포는 not found로 유지하고 검열된 개체 자료를 수집한다. β≈3은 시뮬레이터 가정으로만 둔다. | IEC 61649 https://webstore.iec.ch/en/publication/5698 ; NIST https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; E189 https://store-us.semi.org/products/e18900-semi-e189-specification-for-equipment-management-of-consumables-and-durables-emcd |
| 단품의 수명 최대화 대신 공유 정비·다중 소모품 상호작용·품질 및 양품당 비용으로 교체 정책을 선택한다. | SEMI E35 https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment ; Hitachi/Renesas https://doi.org/10.1299/jamdsm.3.47 |
| 단일 full what-if 예산에는 상태·위험·경제성 pre-screening을 사용하되, 제품 진단에 simulator true life를 노출하지 않는다. | ISO 13379-1 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/80/88027.html?browse=tc ; IEC RCM https://webstore.iec.ch/en/publication/1296 ; 실무 condition monitoring https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=module-condition-monitoring |

