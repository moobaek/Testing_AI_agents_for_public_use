---
id: S120-webgpt-adjacent
question_id: S120
domain: semiconductor-processes
source: webgpt-adjacent
title: 최종 전기검사의 온도·접촉 오차와 오분류
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_FINAL_TEST 행의 공정 모델·실측 연결 한계
---
# S120 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 패키지 최종시험 빈 배정의 불확실성 — 이웃 분야와 2021–2026년 동향에서 얻는 설계 변경

- 조사 기준일: 2026-11-29 (한국시간).
- 범위: 최종 전기시험의 측정과 적합성 판정, 재시험 및 출하 빈 배정. 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S120/webgpt.md (master, blob 42f9cde41ebb3806c9b2b75809c1ee25818a9718)를 GitHub 플러그인으로 읽었다. 일반 원문의 온도조건부 잠재 특성, 계층적 측정오차, 정규 CDF, STDF, ATE 사양, Healy et al. 2009, 전압표준 및 GaN 예제를 재조사하지 않는다. 필요한 최소 접점만 기술하고 신규 출처를 우선한다.
- 접근법: 일반 웹 검색으로 계측·화학분석·제약·식품검사·비파괴검사·통계·ML·의료기기 시뮬레이션의 원문, 공식 표준 소개, 공개 표와 보고서를 검색했다. Deep Research 미사용. 문헌의 연도는 발표/개정일이며, 실험 시점이 다르면 별기한다.
- 판정 표기: **확립** = 공식 정의, 명시된 가정에서의 수학적 결과 또는 특정 실험에서 확인된 관측; **관행/사례** = 해당 분야의 지침·실행 사례; **쟁점** = 제품 및 조건에 따라 달라지거나 일반화에 근거가 부족함; **제안/유도** = 본 보고서의 전용 설계 또는 계산; **not found** = 이번 검색의 범위에서 확인하지 못함. 타 산업 규제의 숫자는 반도체 사양이 아니다.

## 0. 요약 및 변경 결론

**기존 축약 모델 위에 세 개의 얇은 층을 추가한다.** 첫째, 이항 판정만 하지 말고 유효성 검증과 불확실 영역을 분리하는 2단계 판정 정책. 둘째, 기준 소자 반복 측정에 의한 계측 드리프트 감시 및 온도 왕복에서의 실제 소자 상태 변화 진단. 셋째, 유한표본 위험 검증과 위험 제약 하에서의 재시험 경제성 평가. 모델 자체의 물리적 생성과 실제 시험 판정, 모델의 신뢰성 검증을 다른 층으로 유지한다.

이는 화학 분석 Eurachem/CITAC 2021 §4.4–4.5의 불확정 결과 및 선별/확증 절차, FDA 2022의 OOS 재시험 통제, 2024년 국제 온도계 비교의 실제 드리프트 사례, 2025년 Learn then Test 위험 통제의 합성 제안이다. 근거: https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://www.fda.gov/media/158416/download ; https://www.bipm.org/documents/d/guest/gulfmet-t-s3 ; https://doi.org/10.1214/24-aoas1998

| 이웃 분야 | 가져올 내용 | 가져오지 않을 내용 |
|---|---|---|
| 화학·식품 분석 | 단계별 선별/확증 한계와 보류 상태, 각각의 위험 계약 | 잔류물 검사의 법정 오류 한도 및 농도 단위 |
| 제약 품질관리 | 최초 OOS 보존, 사전 재시험 횟수·종료 규칙, 다항목의 결합 위험 | 의약품 batch 방출 규정을 개별 칩에 법적 의무로 전용 |
| 국가계측·공정관리 | 기준 소자, 왕복 온도 실험, 독립 기준계, 측정계 드리프트 차트 | 표준실의 낮은 불확도를 생산 ATE 성능으로 전용 |
| 항공우주·비파괴검사 | 한계까지의 거리별 탐지곡선과 신뢰하한, 검증 창 | 균열 크기·탐지율 요구를 전기특성 출하 DPPM으로 전용 |
| 운영연구·경제학 | 오판 손실과 추가 계측비용을 포함한 유한단계 의사결정 | 데이터 없이 비용과 위험 목표를 확정 |
| 통계·ML | 순차 검정, 유한표본 위험 검증, 분포 이동 진단 | 분포 무관이라는 표현을 무조건적인 제품별 안전 보증으로 해석 |
| 의료기기 시뮬레이션 | 사용 목적별 증거 수준 및 사전 검증 계약 | 의료기기 인허가 적합성이나 AI 검증을 자동 주장 |

위 표의 전용 근거는 각각 https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32021R0808 ; https://www.fda.gov/media/158416/download ; https://doi.org/10.1590/s2175-97902024e23564 ; https://www.bipm.org/documents/d/guest/gulfmet-t-s3 ; https://store.astm.org/e2862-23.html ; https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis ; https://doi.org/10.1214/20-aos1991 ; https://doi.org/10.1214/24-aoas1998 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions 이다.

**한계:** 동일 반도체 양산 패키지의 DUT ID, ATE 원 측정, 온도 이력, 독립 기준 측정과 불확도, 최종 빈을 전부 연결한 공개 자료는 not found. 새로 발견한 온도계 국제비교는 전기적 측정과 온도 왕복·기준계 불확도의 공개 대리 자료이지 반도체 FT 실증이 아니다. 본 보고서에서 제시하는 모델 구조·검증 계약은 채택 후보이며 실제 공장 교정과 독립 검증은 미실행.

## 1. (a) 공정 경계 — 타 산업에서는 무엇을 분리하는가?

### 1.1 검사 결과, 실제 적합성, 결정의 분리

[제안] 제조 공정의 전단에서 받은 물리적 상태를 X, 시험 상태를 M, 판정 정책을 D로 나눈다. 최종시험은 보통 분류 정보의 변화이며, 시험이 실제 부품을 바꾸는 경우에는 그 상태 변화도 별도 물리 모델로 기록한다. 일반 원문에서 이미 제안한 상태 구조에 계측 유효성·확증 시험·기준 소자의 독립 상태를 추가한다. 화학 분석 지침의 명시적 시험 한계·불확도·판정 규칙 구조는 이에 잘 맞는다. 출처: Alex Williams, Bertil Magnusson (eds.), 2021, Eurachem/CITAC, *Use of uncertainty information in compliance assessment*, 2nd ed., ISBN 978-0-948926-38-9, §2, §4, §7, https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf

| 경계 계약 | 직접 측정하거나 확인할 것 | 이웃 분야의 근거 |
|---|---|---|
| 참조량 X_j(T,c,h), 원 단위 V/A/Ω/s 등 | 동일 DUT의 추적 가능한 정밀 기준 측정값, 규정한 전원·부하·시간·온도·이력. 기준계도 불확도 u_ref 보유 | https://www.bipm.org/documents/d/guest/gulfmet-t-s3 |
| 제품 한계 L_j,H_j, 시험 한계 a_j, 원 단위 | 사양 문서의 버전과 각 온도에서 적용되는 규격; 실제 시험 프로그램과 확증 시험 별도의 acceptance/rejection 경계 | https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf |
| y_jr, r번째 판독, 원 단위 | 원시값·교정 적용값·기기 ID·범위·분해능·전원·부하·시간. 원시값을 최신값으로 덮지 않음 | https://www.fda.gov/media/158416/download |
| T_set, T_case, T_junction, T_instrument [°C], u_T [K] | 실제 대상 온도와 계측기 환경 별도; 교정된 온도계 위치·온도 안정성·자기발열·상승/하강 경로 기록 | https://www.bipm.org/documents/d/guest/gulfmet-t-s3 ; https://www.nist.gov/pml/sensor-science/thermodynamic-metrology/industrial-thermometer-calibrations |
| validity, OOS, RETEST/HOLD, final bin | 유효성 오류, 유효하나 한계 근처인 불확정, 실제 불합격 추정, 최종 분류를 독립된 상태로 기록 | https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://www.fda.gov/media/158416/download |
| 기준 소자 일련번호·측정계 ID·교정 epoch | 생산제품과 별개로 반복 계측하며 기준기 자체의 드리프트도 조사 | https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; https://www.bipm.org/documents/d/guest/gulfmet-t-s3 |

[제안] 시간축은 물리 엔진의 tick과 시험 이벤트의 발생 시각을 함께 저장한다. 기준기 점검, 온도 안정, 추가 측정이 실제 소요하는 시간은 별도 사건이다. 레시피가 요구하는 여러 온도와 조건의 교집합을 실제 적합성의 정의로 삼되, 생산시험으로 보지 않은 온도를 무조건 합격 처리하지 않는다. 어느 온도가 제품 사용 조건인지, 실제 접합온도를 측정했는지 여부가 없으면 not found/unknown을 남긴다.

### 1.2 최근 계측 표준의 방향

[확립: 문서] JCGM GUM-1:2023은 새로운 GUM 문서 체계의 안내서이며 §5.3은 피측정량 정의, 측정 원리 모델링, 모형 선택 및 측정 효과 확인을 GUM-6:2020에 연결한다. 2024년 JCGM/WG1 뉴스는 GUM-1의 ISO/IEC Guide 98-1:2024 발행을 안내한다. 새 문서가 JCGM 106의 적합성 확률을 폐기했다는 근거는 없다. https://www.bipm.org/documents/20126/2071204/JCGM_GUM-1.pdf/74e7aa56-2403-7037-f975-cd6b555b80e6?download=true&t=1706191395655&version=2.0 ; https://www.bipm.org/documents/20126/58020018/News-from-JCGM-May-2024.pdf/26d8c538-8056-f9d6-891b-e859f4f0687f?download=true&t=1718012243798&version=1.1

[제안] 연구 라이브러리의 계수 하나에 물리 단위, 추정 방법, 기준 측정 원문, 보정 대상, 유효 조건, 불확도 유형, 상관 그룹, 관측 데이터 위치, 상태 변화 여부를 함께 부여한다. 즉 "sigma=0.1" 단독 등록 금지. 조건과 분모가 없는 문헌 수치는 참고 표시만 한다.

## 2. (b) 기본식에 대한 타 분야의 확장 — 2단계 판정과 검출곡선

### 2.1 화학 분석: 두 개의 경계로 불확정 구역 만들기

[관행/사례] Williams & Magnusson (2021), Eurachem/CITAC §4.4–4.5, printed pp.9–10, Fig.3–4는 불확정/조건부 결과와 선별 시험 뒤 더 작은 불확도의 확증 시험을 다룬다. 첫 시험과 확증 시험의 측정법이 같을 필요는 없다. 이 가이드는 복수 피측정량의 결합 판단이나 다단계 오판 확률 계산의 일반해를 제공하지 않는다(§2, §4.5). https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf

[제안/유도] 상한 H인 시험항목, 실제값 x, 표시값 Y=x+b+ε, 조건부 독립 잡음 ε~N(0,σ²), 교정 잔여편향 b, σ>0을 가정한다. 두 가드밴드 w_A,w_R≥0를 두면:

$$a=H-w_A,\qquad r=H+w_R,$$
$$D(Y)=\begin{cases}A&Y\le a\\HOLD&a<Y<r\\R&Y\ge r.\end{cases}$$

a=r이면 HOLD는 빈 집합이며 경계 동률은 A 우선이라는 레시피 예시로 정한다. x,H,Y,b,a,r,w,σ는 모두 동일 전기 단위. A는 수락, R은 거절, HOLD는 보류 또는 확증 라우팅. Φ는 표준정규 누적분포, 확률은 0~1.

$$p_A(x)=\Phi((a-x-b)/\sigma),\quad p_R(x)=1-\Phi((r-x-b)/\sigma),\quad p_H(x)=1-p_A(x)-p_R(x).$$

실제 부적합 x>H인 소자의 p_A가 최초 시험의 조건부 오합격이고 적합 x≤H의 p_R가 최초 시험 조건부 오불합격이다. 보류를 거절에 포함하면 또 다른 지표가 된다. x=H+0^+이고 b=0일 때 p_A는 Φ(-w_A/σ)에 접근한다. 이는 참값을 조건으로 한 반복 판독 확률이지 특정 측정값 y가 주어진 뒤의 불량 posterior가 아니다. 후자는 제품 모집단과 계측 likelihood가 필요하다. 기존 원문의 이항 CDF를 3분기화한 직접 유도이며 출처: https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf

예시(합성 단위 시험): H=100 mV, σ=1 mV, b=0, w_A=w_R=2 mV. 실제 100.5 mV에서는 A=Φ(-2.5)≈0.621%, R=1-Φ(1.5)≈6.681%, HOLD≈92.698%. 100 mV의 제품 규격과 98/102 mV의 판단 한계는 서로 다른 수치다. 높은 HOLD 비율 때문에 비용과 후속 확증이 중요하다. 이 수치는 정규식 계산값이며 특정 제품 실측값은 아니다.

[제안/유도] 확증 시험 z에 대한 사전 결정 A_2(z,y)가 있을 때 최종 수락확률은

$$p_{A,\mathrm{final}}(x)=p_A(x)+\int_a^r P(A_2\mid x,y)\,f_Y(y\mid x)\,dy.$$

f_Y는 단위의 역수(mV⁻¹ 등), 적분의 y는 원 단위. 조건부 독립이면 두 번째 확률에서 y를 생략할 수 있지만 소켓·온도·교정이 공유되면 생략 불가. 무효 접촉은 f_Y의 정상 꼬리가 아닌 별도 상태에 둔다. 지침 근거와 본 식의 한계: https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf (§4.5는 단계별 확률을 개별 문제로 남겨 둠).

### 2.2 식품·잔류물 검사: 판정 목적이 단계별로 다르다

[확립: 해당 분야 규정] European Commission Implementing Regulation (EU) 2021/808, Annex I §1.1.2, §1.2.1, Article 5: 잔류물 검사에서 선별법의 false-compliant rate β≤5%, 의심 결과는 확증법으로 확인. 확증법의 false-non-compliant rate α는 금지/비허가 물질에 대해 ≤1%, 허가 물질에 대해 ≤5%를 요구한다. CCα와 CCβ는 별도의 법적 정의와 검증농도를 갖는다. Annex I §2.7에는 해당 조건에서 표준편차의 1.64배를 이용하는 방법과 농도별 20개 fortified blank 분석 방법이 기술돼 있다. 원 규정 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32021R0808 ; 2026-04-19 통합판 Annex I https://eur-lex.europa.eu/eli/reg_impl/2021/808/2026-04-19/eng/pdf (통합판 검색 본문 확인, 원 규정 HTML 대조).

[이전] 선별 단계의 놓침 위험과 확증 단계의 잘못된 거절 위험을 다르게 계약한다. 기준 한계 근처의 의도적으로 조성한 검증 샘플을 계측하고, 적합/부적합을 구분한 분모를 쓴다. [금지] 5%, 1%, 1.64, 20개를 반도체 허용값/최소 표본으로 복사하지 않는다. 특히 해당 규정의 CCα는 위반 확인 관점의 경계이지 양품 출하 보증의 경계가 아니다. 실제 목표 DPPM은 고객/제품에서 별도로 받아야 하며 not found.

### 2.3 항공우주 NDE: 단일 수율 대신 조건부 검출곡선

[확립: 표준 범위] ASTM International, ASTM E2862-23 (2023), *Standard Practice for Probability of Detection Analysis for Hit/Miss Data*, §5.1–5.4: 결함 크기가 확인되고 정해진 검사 조건에서 이진 탐지와 크기 사이 관계가 적절한 GLM으로 표현되는 경우 POD를 산정한다. 모델 적합성과 범위가 중요하며 연속 반응의 경우 E3023을 고려한다. https://store.astm.org/e2862-23.html ; https://doi.org/10.1520/E2862-23

[제안/유도] 패키지 FT에서는 결함 크기 대신 상한까지 실제 부적합 거리 d=x-H [mV 등]를 쓴다. 고정 온도·site·시험 방식에서 독립 참조를 확보하고 이진 검출 R=1(실제 불량을 거절)이라면 다음 간편 경험 모델을 후보로 한다.

$$P(R=1\mid d,T,s)=\operatorname{logit}^{-1}(\eta_0+\eta_d d+\eta_T(T-T_0)+\eta_s).$$

η_0,η_s 무차원, η_d [mV⁻¹], η_T [K⁻¹]. 검출력이 거리에 따라 증가하는 경우 η_d>0. HOLD가 있는 경우 R의 정의를 확정하고 최초 거절과 최종 거절을 따로 적합한다. 상한과 하한에서 d의 방향을 맞추고 구간별로 별도 적합한다. logistic은 실측 판정곡선의 검증/진단용 비교 모형이며 연속 물리 측정 모델을 대체하지 않는다. ASTM의 직접적인 반도체 적용 주장이 아니라 §5에 근거한 전용이다. https://store.astm.org/e2862-23.html

[제안] 온도 층별로 d 구간마다 독립 기준으로 확인한 부적합 DUT 수 N_bad(d,T), 그중 검출된 수 n_detect(d,T)를 기록하고 POD=n_detect/N_bad와 신뢰하한을 보고한다. 특정 검출력과 신뢰도를 만족하는 최소 d를 별도 출력하면 한계에 바짝 붙은 불량을 놓치는 구간이 보인다. 항공 분야의 a90/95 용어는 빌릴 수 있지만 90%/95% 자체를 칩 출하 규격으로 채택하지 않는다. 참조: ASTM E2862-23, https://store.astm.org/e2862-23.html ; Alexander Mendler, Michael Döhler, Christian U. Grosse (2023 online, 2024 권호), *Structural Health Monitoring*, 23(3), *Predictive probability of detection curves based on data from undamaged structures*, https://doi.org/10.1177/14759217231193088 (공개 초록 확인; 모델 보조 POD, 정규 근사 조건). 이 연구는 손상 없는 구조의 계측과 수치 모델을 이용하는 사례이지 실제 결함 검증을 생략하라는 보편 규칙은 아니다.

### 2.4 제약: 다항목의 결합 위험

[사례] Cintia Margueiro da Silva, Felipe Rebello Lourenço (2024), *Brazilian Journal of Pharmaceutical Sciences* 60:e23564, *Multivariate guard-bands and total risk assessment on multiparameter evaluations with correlated and uncorrelated measured values*는 의약품의 복수 시험에서 개별 가드밴드와 전체 위험을 다루며 공분산을 고려한 Monte Carlo 기반 다변량 포함계수 방법을 제시한다. 본문 검색 결과에서는 계산 방법을 확인했고 대학 저널 페이지에서 서지사항을 대조했다. DOI 직접 본문 접근은 403. 초록 내 제품명이 일관되지 않는 부분이 있어 특정 안약 종류와 수치 결과는 인용하지 않는다. https://doi.org/10.1590/s2175-97902024e23564 ; https://revistas.usp.br/bjps/en/article/view/231031 ; https://www.scielo.br/j/bjps/a/pPKfs5jstVY5ZhFJYvZv3dH/

[유도] 측정값/이력을 조건으로 j번째 요구 실패 사건 F_j가 있을 때, 각 위험 r_j=P(F_j|data)라 하면

$$\max_j r_j\le P(\cup_j F_j\mid data)\le \min(1,\sum_j r_j).$$

조건부 독립인 경우에만

$$P(\cup_j F_j\mid data)=1-\prod_j(1-r_j).$$

예를 들어 가상 20항목, r_j=0.005라면 독립 시 1-0.995^20≈0.09539, 동일 사건이면 0.005, 합집합 상한은 0.10. 이는 수학적 예시(9.54%, 0.5%, 10%)이며 반도체 실제 오판율이 아니다. 개별 시험의 posterior 위험과 제품 전체 출하 위험은 다르다.

[제안] 불합격 우선순위와 온도 요구를 정의하는 실제 bin 프로그램 전체를 재현하고, 조건부 공분산 또는 동일 공유오차의 Monte Carlo를 쓴다. 공분산 추정 자료가 없으면 합집합 상한을 보수적 후보로 제시하되 빈별 유일 경로와 실제 적합성의 결합 정의를 검토한다. 목표 total risk ρ에 대한 개별 예산 ρ_j의 합 ≤ρ는 충분조건일 뿐 최적 조건은 아니다. 전용 근거: https://doi.org/10.1590/s2175-97902024e23564

## 3. 재시험의 경제성 — 운영연구·통계의 의사결정 층

### 3.1 오판 비용과 정보 가치

[확립: 문헌의 관점] Steven D. Phillips, Michael Krystek (2014), *Technisches Messen* 81(5), *Assessment of Conformity, Decision Rules and Risk Analysis*, NIST 저자 페이지는 측정불확도 평가 자체와 경제적 손실을 고려한 판정 규칙 선택을 구별한다. 이는 오래된 이론적 연결점이며 2021년 이후 새 연구라고 하지 않는다. https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis

[제안/유도] 관측 이력 h에서 p=P(실제 부적합|h), C_FA=부적합 출하 손실, C_FR=적합 폐기 손실 [원/DUT 또는 비용단위/DUT]. 옳은 판정의 추가 손실을 0으로 둔 단순 Bayes 손실:

$$L_A=pC_{FA},\qquad L_R=(1-p)C_{FR}.$$

수락이 유리할 조건은 p≤C_FR/(C_FA+C_FR) (두 비용 양수). 이는 선택 비용의 계산이지 고객 위험 상한을 바꿀 권한이 아니다. 예시: 비용 비 99:1이면 임계 p=0.01, 즉 이 가상 모형에서는 1% 이하여야 수락 비용이 더 작다. 실제 고객 ppm 목표가 더 엄격하면 이를 별도 제약으로 강제한다. 비용·계약 데이터 not found.

한 번 더 확인 시험을 수행하는 비용 c_test(h)와 대기 손실 c_queue(h) [비용/DUT], 최대 추가 횟수 m을 두고 유한 단계 DP를 정의한다.

$$V_0(h)=\min(L_A,L_R,L_H),$$
$$V_m(h)=\min\{L_A,L_R,L_H,\ c_{test}+c_{queue}+\mathbb E[V_{m-1}(h,Z)\mid h]\}.$$

L_H는 보류 후 외부처리/조사 비용. Z는 더 좋은 측정 또는 다른 site·온도에서 얻을 다음 관측이며, 해당 시험의 물리/계측 조건이 적합해야 한다. 기대값 항의 단위는 모두 비용/DUT. 현재 최소 손실에서 추가시험 후 기대 최소 손실을 뺀 값이 비용보다 클 때에만 정보가 경제적으로 유리하다는 Bellman 형태의 직접 유도다. 시간 큐/장비 점유의 외부효과는 공장 시뮬레이터에서 측정·전파해야 하며 이 식만으로 전체 큐 최적화를 보장하지 않는다. 참조: https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis ; https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf §4.5.

[제안] 구현 초기는 복잡한 POMDP 대신 사전 결정된 세 정책(A: 단순 판정, B: 고정 guard, C: 불확정에서만 다른 장비로 확증)을 동일 잠재 DUT와 같은 공통 계측 원인 아래 비교한다. 비용과 위험을 동시에 기록하고 최저 총비용이라도 위험 한계 위반이면 탈락시킨다. 시험 추가 때문에 발생한 미완료/보류 재공을 집계에서 누락하지 않는다. 실제 비용·처리 시간·참조기 용량 not found이므로 결과 숫자를 주장하지 않는다.

### 3.2 FDA의 OOS 통제와 선택편향

[관행/지침: 제약] US FDA CDER (2022년 5월), *Investigating Out-of-Specification (OOS) Test Results for Pharmaceutical Production*, revision 1, §IV.B.1, pp.7–8. 재시험 수와 종료 절차를 SOP에 미리 정의하고, 원 시험 오류를 확인할 증거 없이 나중에 합격한 결과만 취해 최초 OOS를 지우는 절차를 부적절하게 본다. 오류가 확인된 경우에도 원 기록 및 근거를 보존한다. https://www.fda.gov/media/158416/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/investigating-out-specification-oos-test-results-pharmaceutical-production-level-2-revision

[유도] 실제 부적합 DUT에서 고정 x, b, T 하의 독립 판독마다 잘못 합격할 확률이 q라면, 최대 n회 중 한 번이라도 합격하면 출하하는 정책의 오합격확률은 1-(1-q)^n. 예시 q=0.01, n=3이면 0.029701(2.9701%), 한 번의 약 2.97배다. 독립 가정이 성립하지 않으면 이 수식으로 계산하면 안 된다. 동일 DUT에서 공유편향 B를 주변화해야 할 때 E_B[1-(1-q(B))^n]가 해당 구조의 확률이다(고정 B를 조건으로 판독 독립). 제품 실제 상태가 바뀌면 q도 바뀌어 위 공식은 불성립.

재시험 회복률은 최초 유효 fail 중 최종 pass 수 / 최초 유효 fail 수이다. 실제 적합 상태의 레이블 없이 recovery가 곧 줄어든 오불합격이라고 주장하지 않는다. 최초 무효 측정은 별도 분모. 모든 최초 fail만 반복하면 최초 pass의 오류율이 식별되지 않는다. [제안] 경계 양쪽에서 별도로 무작위 추출한 DUT를 고정 반복수로 교차 장비/온도 검증하고 그 자료를 정책 재시험 기록과 구분한다. FDA 지침의 기록·종료 원칙을 이전한 것이지 제약 CGMP의 반도체 직접 적용은 아니다. https://www.fda.gov/media/158416/download

### 3.3 순차 통계: 언제 멈춰도 되는 위험 계약

[확립: 조건부 통계 이론] Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon (2021), *The Annals of Statistics* 49(2):1055–1080, *Time-uniform, nonparametric, nonasymptotic confidence sequences*, https://doi.org/10.1214/20-AOS1991 ; 저자 논문 공개본 https://par.nsf.gov/servlets/purl/10251927 . 시간 전체에 대해 동시에 유효한 신뢰수열을 구성하는 이론이다. 반복 결과를 보면서 멈출 때 일반적인 고정 표본 신뢰구간의 명목 보증을 그대로 사용할 수 없다는 문제에 대응한다.

[제안/직접 유도] 조건이 변하지 않는 동일 대상의 독립 평균 측정 Z_i∈[l,u] (원 단위), 실제 평균 μ에 대해 Hoeffding bound와 합집합 부등식으로 간단한 보수적 시간 균등 구간을 설계한다. δ 전체 실패 확률, δ_n=6δ/(π²n²)로 할당하면 Σδ_n=δ.

$$\bar Z_n=\frac1n\sum_{i=1}^n Z_i,\quad h_n=(u-l)\sqrt{\frac{\log(2/\delta_n)}{2n}},\qquad I_n=[\bar Z_n-h_n,\bar Z_n+h_n].$$

따라서 가정 하에 P(∀n:μ∈I_n)≥1-δ. l,u는 실제로 보장된 판독 범위이며 관측 후 임의로 선택하면 안 된다. [제안] I_n에 잔여 편향의 보수적 한계 B [원 단위]를 더 넓혀 [lower-B, upper+B]를 만들고, 이 구간 전체가 규격 안이면 수락, 규격 밖 한쪽에 완전히 놓이면 거절, 아니면 예산 내에서 측정/보류. 독립 조건이나 신뢰 가능한 B가 없으면 적용하지 않는다. 이 단순 유도는 Howard 논문의 구체적 최적 구간을 복제하는 것이 아니며 순차 보증 원칙의 시험용 구현이다. 신뢰구간은 빈도주의 평균의 보증이지 개별 부품의 사후확률이 아니다. 온도 이동, 열이력, drift, 공통 바이어스가 있는 연속 시험에는 조건을 다시 모델링한다.

## 4. (c) 실제로 측정된 계수·운영 창 — 타 분야 숫자의 사용법

### 4.1 임상검사의 불확실 구역: 계수의 종류에 따라 결과가 다르다

[직접 사례] Canan Karadağ, Nafi Demirel (온라인 2022, 2023 권호), *Laboratory Medicine* 54(2):153–159, *Total Analytical Error and Measurement Uncertainty for Analytical Performance Evaluation and Determination of Gray Zones of Glucose Critical Value Limits*. Table 1–2, Eq.4–5에서 3개 농도 수준의 내부 품질관리(IQC) 재현 변동 및 교정 불확도를 사용한다. https://doi.org/10.1093/labmed/lmac077 ; 공개 본문 https://academic.oup.com/labmed/article/54/2/153/6687153

| 농도층 | 상대 확장불확도 U, k=2 | 총 분석오차 TAE |
|---|---:|---:|
| level 1 | 6.8% | 8.4% |
| level 2 | 5.8% | 7.4% |
| level 3 | 6.2% | 7.7% |

출처: 위 논문 Table 2. 저자 계산의 핵심은 상대 표준불확도 u_rel=√(u_cal,rel²+u_RW,rel²), U_rel=k u_rel, TAE_rel=k CV+|bias_rel|이다. CV는 상대 반복/재현 표준편차, k는 무차원 포함계수이며 상대량은 %로 일관되게 표현한다. Table 2의 u_cal,rel=1.3415%, u_RW,rel≈2.62–3.15%는 해당 실험 범위다. TAE는 이 논문에서 쓰인 오차 지표이며 표준불확도와 같은 확률분포의 σ가 아니다. 논문에서 TAE 기반 gray zone이 MU 기반보다 더 많은 환자 결과를 포함했다. 절대 기기 오차나 모든 농도/기기별 성능 범위는 이 값만으로 알 수 없다.

[이전] 시험량 범위별 u(y) 및 반복성·교정 성분을 독립 등록한다. 누설 전류의 near-zero 구간과 고전류 구간을 하나의 상대 %로 두지 않는다. [쟁점] TAE와 MU 중 어느 하나가 모든 FT 판정에 우월하다는 결론은 not found. 임상검사의 생물학적 편차, 임상 위급값, 위 숫자 자체는 반도체 계수로 전용하지 않는다.

### 4.2 온도계 교정 서비스의 불확도와 실제 DUT 온도

[기관 공개 수치] NIST, *Industrial Thermometer Calibrations*, 2025-12-22 업데이트 표시, 표 Calibration Measurement Uncertainties. 산업용 백금저항온도계(IPRT)의 확장불확도(k=2)는 -70~0.5°C에서 2.3 mK, 0.5~95°C에서 2.4 mK, 95~275°C에서 4.8 mK이다. Thermistor는 0.5~95°C에서 2.0 mK, 95~100°C에서 3.0 mK. 디지털 판독기 부착 프로브 표의 각주에는 판독기 자체의 불확도가 포함되지 않는다고 명시한다. https://www.nist.gov/pml/sensor-science/thermodynamic-metrology/industrial-thermometer-calibrations

[이전] 교정 센서 자체의 u와 handler 내부 위치/온도 구배, 접촉, 전력에 따른 접합온도 추정 오차는 별개다. 위 수치의 표준불확도는 포함계수 2를 나눈 것이지만 생산 설비의 u_T와 같다고 할 수 없다. 접합온도-챔버 설정 차이, 실제 package 열시정수, ATE/site/소켓별 오차와 상관의 전용 가능한 보편 범위: not found. NIST 표는 대리 기준기 선정과 계측 능력 비교에만 사용한다.

### 4.3 제어: 기준 소자의 공통 편향 감시

[관행/기존 이론] NIST/SEMATECH e-Handbook, §2.2.2 및 §2.2.2.1.1은 check standard의 시간 이력을 통해 편향과 장기 변동을 모니터링한다. EWMA 가중치 0.2–0.3을 흔히 제안하며 0.15도 언급한다. 한계 계수 k는 일반적으로 2 또는 3으로 설명한다. 이는 기존 계측 통계 방법이지 2021년 이후 발견된 방법이나 모든 FT에서 최적인 값은 아니다. https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm

[제안/유도] 기준 소자 잔차 e_t=y_check,t-x_ref,t [원 단위]의 EWMA:

$$z_t=\lambda e_t+(1-\lambda)z_{t-1},\qquad
UCL,LCL=\mu_0\pm k s_e\sqrt{\lambda/(2-\lambda)}.$$

λ∈(0,1], k 무차원, μ_0 및 s_e는 안정 상태 잔차 평균과 표준편차. 위 한계의 분산은 독립이고 동일 분산인 입력의 정상상태에서 적용하는 근사이며 초기 구간, 시간 상관, 교정 이벤트의 변경에서는 재검증한다. e_t는 생산 제품의 raw yield가 아니라 독립 기준의 잔차라는 것이 중요하다. 경보는 원인 확정이 아니며 기준 소자 자체 변화도 의심해야 한다.

[제안] 기준기 건강 상태 NORMAL / SUSPECT / INVALID와 검사기 교정 상태를 따로 저장하고, 온도 왕복 후 참조량 변화가 재현되는지 독립 기준기로 확인한다. 새로운 교정 또는 site 이동에서 상태를 갱신한다. AMS는 공정 결함 증가와 계측기 공통 편향을 다른 원인 후보로 다루고 서로 다른 레버(공정 조건/교정/온도 안정화)를 연결한다. 실제 λ, k, 기준 소자 주기, 드리프트 과정분산은 운영 목적 및 실측에 맞춰야 하며 not found. 근거: NIST 위 두 페이지 및 2024년 국제비교 https://www.bipm.org/documents/d/guest/gulfmet-t-s3

### 4.4 운영 범위를 벗어나는 때

| 실패 조건 | 왜 기존 단순 모델이 실패하는가 | 조치/근거 |
|---|---|---|
| 온도 왕복에서 비가역 변화·히스테리시스 | x(T)의 단일 값 가정 무효 | 상승/하강 구분, 건강/열 이력 상태; https://www.bipm.org/documents/d/guest/gulfmet-t-s3 |
| site 공통 드리프트 또는 기준 소자 변질 | 독립 정규오차로 넣으면 공통 변화가 희석 | 기준기/시험기 별도 상태, 시간별 check; https://itl.nist.gov/div898/handbook/mpc/section2/mpc22.htm |
| 비정규 제품 특성·비선형 판독 | 정상 분포 기반 모집단 꼬리의 수율/손실 예측 오류 | 경험분포/조건부 잔차와 비교, 미검증 꼬리 금지; https://doi.org/10.1016/j.measurement.2026.122908 |
| 다항목 및 재시험 공유오차 | 독립 곱셈 무효 | 결합 샘플 또는 보수 상한, 사전 레시피; https://doi.org/10.1590/s2175-97902024e23564 ; https://www.fda.gov/media/158416/download |
| 새로운 온도/제품/레시피 | 학습 때 위험 보증이 신규 모집단에 자동 유지되지 않음 | OOD/HOLD, 새 기준 데이터로 검증; https://proceedings.mlr.press/v266/almeida25a.html |

실제 FT가 정상인 온도·시간·전류·전압·접촉저항의 공통 수치 창: not found. 위 대리 자료는 반드시 자신의 측정조건과 계측기 정보와 함께 저장한다.

## 5. (d) 새로운 공개 기준 소자/온도 왕복 대리 자료

### 5.1 GULFMET.T-S3 — 동일 일련번호 소자의 온도 왕복과 계측 불확도

[확립: 특정 실험] Miltiadis Anagnostou (2024년 10월), Emirates Metrology Institute (pilot), *GULFMET.T-S3 Supplementary Comparison on a Platinum Resistance Thermometer Calibration from -70°C to 250°C*, Metrologia 61 Technical Supplement 03007. BIPM KCDB에 approved로 등재. 계측은 2019–2020년 수행, 보고서가 2024년 공개된 사례다. https://www.bipm.org/kcdb/comparison?id=1652 ; https://doi.org/10.1088/0026-1394/61/1A/03007 ; 공개 보고서 https://www.bipm.org/documents/d/guest/gulfmet-t-s3

- 보고서 §6, p.5: 두 여행용 100 Ω PRT를 대상으로 0.01 → -70 → -35 → 0.01 → 50 → 100 → 200 → 250 → 100 → 0.01°C 순서, 네 단자, 1 mA 저항 측정 및 자기발열 확인. 안정화 후 각 set-point에서 최소 10회, 10–20분 동안 기준 온도와 저항을 측정하고 평균 및 표준편차 산출. 일부 기관의 범위 밖 값은 미측정.
- §7, Table 4, p.6: 각 기관의 기준 SPRT/PRT, bridge/판독기, bath/block calibrator, 추적성 정보.
- §8–9 및 Table 5–7, pp.7–9: 일련번호 906541, 883912의 명목온도 환산 저항(Ω)과 표준불확도(°C)를 기관/회차별로 공개.
- Appendix 1: 비교 프로토콜의 측정·보고 양식, Appendix 2 pp.33–45: 참가 기관이 제출한 불확도 예산 사례. 개별 최소 10회 판독 전부의 시각별 원자료 파일은 not found. Table 5–7은 집계 관측값이며 원 판독과 혼동하지 말아야 한다.

위 항목의 단일 공개 원문: https://www.bipm.org/documents/d/guest/gulfmet-t-s3

대표값(원문 Table 7, p.9, PRT 883912, 일부 행만 발췌):

| 온도 [°C], 이력 | EMI 초기 R [Ω] | u_T [°C] | EMI 마지막 R [Ω] | u_T [°C] |
|---|---:|---:|---:|---:|
| 0.01, 최초 | 100.0439 | 0.002 | 100.0438 | 0.002 |
| 100, 상승 | 139.3065 | 0.006 | 139.3061 | 0.006 |
| 250 | 195.9733 | 0.008 | 195.9754 | 0.008 |
| 100, 하강 | 139.3055 | 0.006 | 139.3064 | 0.006 |

이 표는 온도 환산 표준불확도 열과 저항 단위의 관측열이 다르다는 점을 보여준다. Ω로 전환하려면 해당 PRT의 감도 dR/dT [Ω/K]가 필요하다. Table 7, EMI 초기의 50°C 119.8236 Ω와 상승 100°C 139.3065 Ω로부터 이 구간의 할선 감도 ≈0.389658 Ω/K(두 점의 차이/50 K), 이 근방에서 u_T=0.006 K를 u_R로 변환하면 약 0.00234 Ω. 이는 온도 환산된 합성 불확도의 재표현 예시이며 순수 단기 판독잡음 σ의 추정값이 아니다. 정확한 국소 감도·기관 공분산은 원문 기준과 예산으로 다시 계산한다. 출처: https://www.bipm.org/documents/d/guest/gulfmet-t-s3 §9–10, Table 7.

[특히 중요: 실제 상태의 변화] 같은 보고서 p.8의 PRT 906541은 순회 중 안정적이었으나 EMI에서 두 번째 측정 중 200 및 250°C에서 불안정해지고 물의 삼중점 저항이 온도 환산 약 10 mK 낮아졌다고 보고한다. 세 번째 교정 이후 약 17 mK 낮아졌고 420°C에서 3시간 anneal 후 실시한 네 번째 교정에서도 이전 수준으로 돌아오지 않았다는 기술과 Table 6이 있다. 반면 PRT 883912는 p.9에서 비교 기간에 상당히 안정적이라고 설명된다. 원인에 대한 확정 물리 설명을 보고서 이상으로 확대하지 않는다. https://www.bipm.org/documents/d/guest/gulfmet-t-s3

[이전] 왕복 온도 이력 뒤 기준기의 표시값이 변하면 매번 독립 ε를 더하는 모형만으로 설명하지 말고 장치 상태 자체가 변한 가능성을 표시한다. 열에 의한 실제 부품 변화와 시험기 오차를 구분하는 구조적 검증 사례로 매우 유용하다. 반도체 패키지에 이 보고서의 200°C, 250°C, 420°C를 적용하라는 의미가 아니다. 실제 FT 온도 창은 제품 사양과 안전한 시험 방법에 따른다.

[한계] 이 공개 자료에는 생산용 soft/hard bin, 반도체 스크리닝 사양, ATE 장비 계측 불확도, 반복별 raw file이 없다. 실제 반도체 오합격/오불합격 검증 자료로 분류하면 안 된다. BIPM PDF의 텍스트와 Table 5–7, §6–10을 열람했으나 해당 페이지의 웹 화면 캡처는 cache miss로 실패했으므로 데이터 적재 전에 원 PDF 화면과 대조 권고.

### 5.2 공개 진행중 비교와 기준계 서비스

[확립: 공개 상태] BIPM KCDB SIM.T-S11: 2021–2023년, 두 4단자 Pt-100 IPRT, 온도 -40, -20, 0, 30, 83, 125, 160, 200, 320, 420°C. 확인한 페이지는 report in progress, draft A로 표시한다. 따라서 확정 결과 표·불확도·개별 재측정 원자료는 not found. 후보 레퍼런스로 등록만 한다. https://www.bipm.org/kcdb/comparison?id=1708

| 자료 | 공개 접근 위치 | 검증 가능 범위 | 누락 |
|---|---|---|---|
| GULFMET.T-S3 (2024) | https://www.bipm.org/documents/d/guest/gulfmet-t-s3 Tables 4–7, Appendix 2 | 온도층 평균·반복 방향·교정 불확도·드리프트 상태 | 원시 판독 파일/FT bin not found |
| NIST 온도교정 (2025 갱신) | https://www.nist.gov/pml/sensor-science/thermodynamic-metrology/industrial-thermometer-calibrations Calibration Measurement Uncertainties 표 | 기준 센서별 교정 가능 범위, U/k | 개별 DUT retest not found |
| Karadağ & Demirel (2023) | https://academic.oup.com/labmed/article/54/2/153/6687153 Tables 1–2 | 측정 수준별 상대 오차·불확도 비교 | 온도층 및 실제 DUT bin not found |
| SIM.T-S11 (진행중) | https://www.bipm.org/kcdb/comparison?id=1708 | 실험 설계/추후 출처 | 공개 완료 결과 not found |

## 6. 2021–2026년 통계·ML 발전을 검증 계층에 적용

### 6.1 위험을 보증하는 캘리브레이션 (Learn then Test)

[확립: 연구 이론] Anastasios N. Angelopoulos, Stephen Bates, Emmanuel J. Candès, Michael I. Jordan, Lihua Lei (2021 preprint; 2025), *The Annals of Applied Statistics* 19(2), *Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control*. 사전에 학습한 예측기와 별도의 calibration set에서 후보 파라미터에 대한 위험 검정을 다중검정 문제로 구성한다. 논문은 유한표본 위험 보증을 다룬다. https://arxiv.org/abs/2110.01052 ; https://doi.org/10.1214/24-aoas1998 ; https://www.gsb.stanford.edu/faculty-research/publications/learn-then-test-calibrating-predictive-algorithms-achieve-risk ; 재현 코드 https://github.com/aangelopoulos/ltt/tree/revision (Stanford 저장소 서지에서 확인, 코드 실행 미실시).

[제안] 기계학습이 없더라도 같은 논리를 쓸 수 있다. 예를 들어 후보 정책 θ는 guard 폭, 보류 영역, 확증 방식 조합이다. 독립 기준 적합 여부가 있는 검증 DUT i의 B_i=1(실제 부적합), A_i(θ)=1(최종 출하), F_i(θ)=1(최종 거절)로 정의한다. 목표 출하 위험 α_ship은 P(B=1|A=1)이며 출하 분모가 양수일 때만 정의한다.

$$\frac{\mathbb E[B A(\theta)]}{\mathbb E[A(\theta)]}\le \alpha_{\rm ship}
\ \Longleftrightarrow\
\mathbb E[Z(\theta)]\le0,\quad Z=(B-\alpha_{\rm ship})A(\theta).$$

Z의 범위는 [-α_ship,1-α_ship]로 길이 1. n개의 독립이며 동일분포인 완전한 DUT 관측이 있고 K개의 사전 지정 후보를 시험한다면, Hoeffding 및 Bonferroni를 이용한 간단한 충분조건은

$$\bar Z_\theta+\sqrt{\log(K/\delta)/(2n)}\le 0.$$

조건이 충족된 후보에 대해 위험 위반 후보를 잘못 채택할 확률을 전체 δ 이하로 제한한다는 직접 유도다. δ는 통계적 실패 확률이며 α_ship은 출하 위험, K와 n은 개수. 후보를 데이터에 맞추어 무제한 늘리거나 같은 DUT 반복을 독립 표본으로 세면 보증을 잃는다. 출하 분모가 0인 정책은 위험이 0인 좋은 정책으로 처리하지 말고 별도 coverage 제약을 둔다. 이 충분조건은 희귀 위험에 매우 보수적일 수 있다. 논문의 구체적 절차 전체를 재현한 것이 아니며 핵심 다중검정 원칙을 이용한 단순 유도다.

오불합격(적합품 중 최종 거절) 목표 α_FR에 대해서도 Z_FR=(1-B)(F-α_FR)와 같은 구조로 검증한다. 온도층/제품/장비별 보증이 필요하면 각 층의 검정과 후보 전체의 오류 예산을 사전 분배한다. 참조값의 불확실 레이블을 임의 삭제하면 결과는 그 하위 모집단에만 유효하다. 모호한 참조에는 보수적 최악 레이블 또는 독립 고정된 판정 모델과 미결정 비율을 함께 명시해야 한다. 실제 데이터가 없으므로 risk certificate는 not found.

### 6.2 Conformal Risk Control (2024) — 보류를 집합으로 표현

[확립: 연구 범위] Anastasios Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster (2024), ICLR, *Conformal Risk Control*, 공개 학회 페이지와 논문은 교환가능성 등 조건에서 단조 loss의 기대값 제어로 split conformal을 확장한다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

[제안] 전기 측정에 의해 결정할 수 있는 잠재 bin의 예측집합 S_λ(h)를 만든다. S가 한 개이면 자동 분류, 둘 이상이면 추가시험 또는 보류(실제 출하 규칙에 맞게 적용). λ가 커질수록 집합이 넓어지는 단조 구조라면 손실 l=1{실제 bin∉S}은 λ에 대해 비증가한다. N개의 검증 DUT에 대한 평균 미포함률 Σl_i/N의 분모는 전체 검증 DUT이며 자동 출하된 것만의 불량률이 아니다. 특정 위험, 전체 기대 위험, 신뢰도 1-δ에서의 위험 보증을 서로 혼동하지 않는다. 특히 모든 DUT를 보류하면 미포함률이 낮아져도 제조 성능이 개선된 것이 아니다. 모델의 불확실성 계층/검증 보조로만 고려하며 물리 계수의 대체재가 아니다.

### 6.3 분포 이동 (2024–2025) 및 2026년 동향

[사례] Hengyue Liang, Le Peng, Ju Sun (2024), *Selective Classification Under Distribution Shifts*, 공개 전문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12470254/ ; 재현 코드 https://github.com/sun-umn/sc_with_distshift . 분포가 달라지는 조건에서 분류 보류와 confidence score를 연구한다. 영상/분류 문제의 방법이며 반도체 계측값의 물리적 오차를 직접 추정한 논문이 아니다.

[확립: 연구의 범위] Duarte C. Almeida, João Bravo, Jacopo Bono, Pedro Bizarro, Mário A. T. Figueiredo (2025), *Proceedings of the Fourteenth Symposium on Conformal and Probabilistic Prediction with Applications*, PMLR 266:133–152, *High Probability Risk Control Under Covariate Shift*. calibration/target의 동일분포 가정 문제에 중요도 가중 방식의 LTT 확장을 제시하며 사기 탐지 합성실험 및 영상 분류에서 평가했다. https://proceedings.mlr.press/v266/almeida25a.html

[제안/유도] 측정 환경 c=(T,site,recipe,range)에서 P_target(c)/P_cal(c)=w(c)가 정의되고 P_target(B,A|c)=P_cal(B,A|c)라는 covariate shift 조건이 실제 성립한다면 E_target[Z]=E_cal[w(c) Z]. 실제 w는 학습/검증 데이터의 환경 분포로 추정하고 target에서 확률이 있는 영역의 calibration support가 비어 있으면 계산 불가. 공정이 바뀌어 잠재 품질이나 측정계 조건부 오류도 바뀌면 단순 reweighting으로 보증을 옮길 수 없다. 새 온도/site/시험기라면 첫 선택은 실측 검증 후 배포이지 자동 중요도 가중 보증이 아니다. 이 수식은 일반 중요도 가중의 직접 유도이며 논문의 세부 UCB를 구현·실험한 결과가 아니다.

[최근 동향, 초록 수준] Douglas Mader, David Simpson (2026-11-15 권호), *Measurement* 290 Part C, 122908, *Evaluating the risk and economic impact of Gaussian measurement error for non-normal quality characteristics*. 공개 출판사 검색 결과는 비정규 품질 특성의 여러 형태에 대해 Gaussian 측정오차와 판정 위험/비용을 연결하는 분석 틀을 소개한다. https://doi.org/10.1016/j.measurement.2026.122908 ; https://www.sciencedirect.com/science/article/pii/S0263224126026187 . 전문 직접 열기는 cache miss 및 유료 접근 안내로 확인하지 못했으므로 구체적인 14개 분포의 유도, 계수, 실험 수치의 독립 확인은 not found. 현재 단계에서는 생산 품질분포를 정규라고 고정하지 말아야 한다는 조사 방향으로만 등록한다.

### 6.4 연도별 흐름과 근거의 강도

| 연도 | 문헌/기관 | 새 설계에 주는 의미 | 확인 수준 |
|---|---|---|---|
| 2021 | Williams & Magnusson, Eurachem/CITAC 2판 https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf | 비이진 및 선별/확증 | 본문·Fig.3 화면 확인 |
| 2021 | Howard et al., Annals of Statistics https://doi.org/10.1214/20-aos1991 | 순차 신뢰수열 | 공개 초록/본문 검색 확인 |
| 2022 | FDA CDER OOS https://www.fda.gov/media/158416/download | 최초 결과 보존, 시험 종료 계약 | 본문·p.8 화면 확인 |
| 2023 | ASTM E2862-23 https://store.astm.org/e2862-23.html | 한계거리별 POD와 적용 창 | 공식 범위/§5 공개 부분 |
| 2023 | FDA CM&S https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions | 용도·위험에 맞춘 증거 | 공식 문서 소개 |
| 2024 | Anagnostou, Metrologia Tech. Suppl. https://www.bipm.org/documents/d/guest/gulfmet-t-s3 | 동일 장치의 온도 왕복, 기준기 변화 | 보고서 본문·표 텍스트 |
| 2024 | da Silva & Lourenço, BJPS https://doi.org/10.1590/s2175-97902024e23564 | 다항목 상관 위험 | 초록 및 본문 검색, 직접 본문 접근 제한 |
| 2024 | Angelopoulos et al., ICLR https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 단조 위험의 기대값 제어 | 학회 원문 페이지 |
| 2025 | Angelopoulos et al., AOAS https://doi.org/10.1214/24-aoas1998 | 후보 위험 검정 | 저자/기관 서지, 공개 preprint |
| 2025 | Almeida et al., PMLR https://proceedings.mlr.press/v266/almeida25a.html | covariate shift 위험 통제 | 학회 공개 초록 |
| 2026 | Mader & Simpson, Measurement https://doi.org/10.1016/j.measurement.2026.122908 | 비정규 제품 특성의 위험/경제성 | 초록만, 전문 not found |

위 연도는 문헌 발표/개정 연도이며 산업 전체의 보급률 추세를 측정한 것은 아니다. 2021–2026년의 실제 FT 상용 시스템별 적용 비중, 위 접근의 독립 실공장 벤치마크: not found.

## 7. (e) held-out 검증 — 사용 목적과 판정 계약을 먼저 확정

### 7.1 의료기기 V&V에서 빌리는 신뢰성 구조

[관행/지침] US FDA CDRH (2023년 11월), *Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*는 물리/기전 기반 계산모델의 위험 기반 신뢰성 평가를 안내한다. FDA 프로그램 설명은 standalone ML/AI에는 이 지침이 적용되지 않는다고 명시한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/medical-device-regulatory-science-research-programs-conducted-osel/credibility-computational-models-program-research-computational-models-and-simulation-associated

[제안] 용도별 세 단계: (i) 게임/흐름 재현용(형태·재시험 큐), (ii) 정책 비교용(쌍시드 비용, 위험 및 수율 차이의 정확도), (iii) 실공장 출하 의사결정 지원용(추적성, 충분한 희귀 사건 검증, 위험 상한). 단계 (i)의 성공으로 (iii)를 인증하지 않는다. 계수 보정, 소프트웨어 검증, 대리 물리 실험, 실제 FT 예측 검증을 별도 판정한다.

### 7.2 대리 held-out 사례 H1: 온도 왕복에서의 저항과 잔류 상태

출처: Anagnostou (2024), https://www.bipm.org/documents/d/guest/gulfmet-t-s3 Table 5–7, Appendix 2.

| 항목 | 사전 계약 제안 |
|---|---|
| 입력 history | PRT 883912, 4단자 1 mA, 0.01→-70→-35→0.01→50→100→200→250→100→0.01°C, 안정 후 최소 10판독/10–20분, 보고서의 기관 조건과 실제 미측정 표시. |
| calibration | EMI 최초 상승측 및 독립 기준계 감도/불확도 사용. 온도별 예측 곡선과 보정계수의 수치·적합법을 동결. |
| retrospective hold-out | 데이터 관리자가 EMI 마지막 회차의 100°C 하강과 최종 0.01°C 또는 특정 독립 기관 전체를 숨긴 후 실행자가 예측 제출. 기존 보고서는 본 조사에서 일부 결과를 이미 읽었으므로 본 저자의 완전한 prospective blind 검증이라고 할 수 없음. |
| 추가 스트레스 | 다른 일련번호 906541의 고온 이후 상태 변화는 OOD/상태변화 경보 대상으로 평가. 정상 모델의 계수를 해당 실패 자료에 다시 맞추지 않음. |
| 예측 | R_hat(T,history) [Ω], R_return−R_up [Ω], 상태 건강 플래그, 온도 환산 잔차 [mK]. |
| 오차 | e_R=R_obs−R_hat [Ω]; e_T=1000 e_R/S(T) [mK], S=dR/dT [Ω/K] (감도가 0이 아니고 국소 선형 근사가 유효할 때). |
| 불확도 | u_obs, u_pred 및 공분산을 원 단위로 변환해 u_e²=u_obs²+u_pred²−2Cov. z=e/u_e 무차원. 공통 기준계이면 독립을 가정하지 않는다. |
| 합격 계약 | 사용 목적(예: 10 mK 이동을 구별해야 하는 가상의 기준기 모니터)을 미리 명시하고, 해당 변화보다 작은 오차 예산 δ_T를 결과 보기 전에 배분. 가령 δ_T=5 mK는 목적에서 유도한 예시이지 표준값이 아니다. 계측 불확도로 분해가 불가능하면 판정불가. 정상회차와 스트레스회차의 판정 기준을 별도로 봉인. |
| 상태 | 설계만 제시. 공개 데이터의 진정한 신규 blind hold-out 및 실제 시험 실행: not run. 개별 10판독 원자료 not found. |

이 프로토콜이 검증하는 것은 온도 조건부 측정·상태 변화 처리, 불확도 변환이다. 두 기준기만으로 제품 분포/불량률 또는 ATE bin 정확도를 추정하지 않는다. 사전 허용오차가 u_e보다 작아서 판별 능력이 부족한 경우 허용오차를 결과에 맞춰 변경하지 말고 기준계를 개선한다.

### 7.3 최종 목표 H2: 실제 FT의 독립 봉인된 시험

[제안] 일반 원문의 실제 DUT 검증을 아래처럼 강화한다. 장비와 실제 제품 레시피는 사용자가 제공해야 하므로 특정 온도값을 기본 적용하지 않는다.

| 요소 | 사전 확정 내용 |
|---|---|
| 입력 | 제품 lot·DUT 고유 ID, 각 전기특성의 L(T),H(T), 전원/부하, 시험기·site·소켓·교정 epoch, T_set 및 측정 T_case/T_junction 여부, 초기 물리 상태, 온도 순서 T_mid→T_low→T_mid→T_high→T_mid(모두 제품 승인 창에서), 온도 시간로그와 soak 기준. |
| 독립 계측 | 같은 DUT/전기조건의 고정밀 참조값, 불확도 예산 및 계측 추적성. 안정화 후 각 온도에서 동일 DUT 고정 반복수; 온도순서를 별도 교차/왕복 계획. 같은 기준을 생산시험 결과를 모르고 적용. |
| 표본 분리 | 계수 추정 lot, 정책 위험 calibration lot, 최종 봉인 test lot 세 구획. 동일 DUT 반복 전체를 한 구획에 둔다. 새 site와 새 교정 epoch의 외삽 평가 별도. |
| 관측 | 첫 시험 y, 확증 y, 실제 T history, 최초/최종 bin, 보류/무효/미완료, 시험 수와 시간. 참조값이 규격과 불확도 구간으로 교차하면 indeterminate를 기록. |
| 예측 | 온도·site별 연속 전기값의 평균·산포, 조건부 경계별 p_accept/p_reject/p_hold, 후속 bin transition, 출하위험, 총비용/처리량. |
| 오차 단위 | 잔차 mV/µA/Ω/ns 등 원 단위, 확률/비율의 차이는 percentage point, 출하 위험은 DPPM, 시험시간 초, 비용 원/DUT. |
| 사전 허용오차 | 제품 위험 상한과 변경하려는 guard의 최소 유의 폭 w_min에 맞춰 독립 δ_bias, δ_RMSE, δ_Y, δ_bin, α_ship, α_FR, δ_stop를 결과 공개 전 확정. w_min의 일부를 bias 예산에 할당하는 것은 예시일 뿐 수치 사용자 승인 not found. |
| 비교 | 고정 정책 3개를 동일 DUT의 잠재 특성 및 공통 계측 원인으로 비교, 독립 장비 확증의 비용·시간 포함. 위험 제약 위반은 경제 개선과 별개로 탈락. |
| 결과 | 실제 반도체 hold-out 관측 및 합격 결과 not found / not run. |

출처/설계 연결: https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://www.fda.gov/media/158416/download ; https://www.bipm.org/documents/d/guest/gulfmet-t-s3 ; https://doi.org/10.1214/24-aoas1998 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions

### 7.4 분모·오류 지표의 판정 계약

[정의/제안] N은 투입된 고유 DUT 수, G=1은 기준 적합, B=1은 기준 부적합, A=1은 최종 출하, F=1은 최종 거절이다. 참조가 미결정이면 G와 B를 모두 확정하지 않는다. 이진 참조가 완전한 층의 분모를 사용하고 전체 기준 미결정 비율도 기록한다.

| 지표 | 식 | 단위·판정 |
|---|---|---|
| 출하 품질 | 10^6 ΣBA / ΣA | DPPM, 출하분모 양수, 기준 미결정 위험 별기/보수 bound |
| 불량품 오합격 | ΣBA / ΣB | 부적합 DUT 중 출하 비율; 출하 DPPM과 다름 |
| 양품 오불합격 | ΣGF / ΣG | 적합 DUT 중 최종 거절 비율; HOLD는 별도 |
| 자동화 coverage | 최초 자동 수락 또는 거절한 DUT / N | 무차원; 위험 감소와 처리량 함께 판단 |
| 보류/미완료 | 종료 시 미결정 DUT / N | 단순 폐기나 무비용 누락 금지 |
| 조건부 검출 곡선 | ΣBF / ΣB (온도·거리층) | 검출 확률 및 사전 신뢰하한 |
| 연속값 | RMSE=√(Σ(y−μ_hat)²/N_valid) | 원 단위; N_valid의 고유 DUT/판독 규칙 고정 |
| 재시험 비용 | Σ추가계측 비용/N, Σ추가시간/N | 비용/DUT, s/DUT |
| 위험 인증 | 위험 상한의 검정(§6.1) | δ는 신뢰 실패, α는 실제 위험 목표 |

[유도] 예를 들어 실제 부적합 기준 표본의 조건부 놓침률을 검증할 때 독립 부적합 n개에서 놓침 0이면 정확한 단측 1-δ 상한은 1-δ^(1/n). 이때 n은 전체 입력이 아니라 기준 부적합의 수다. 출하 DPPM을 검증할 때는 출하 표본의 독립성·대표성과 분모가 별개이며, 경계 근처로 인위적 농축한 자료를 양산 분포로 곧바로 사용하지 않는다. 제조 lot·공유 site 때문에 독립성 가정이 성립하지 않으면 군집 표본 계획 및 별도 불확도 평가가 필요하다. 위험 검증 원칙 및 후보 검정: https://doi.org/10.1214/24-aoas1998 ; 경계 조건별 검출 근거: https://store.astm.org/e2862-23.html

## 8. 엔진 구현에 실제로 추가할 얇은 계층 (제안)

기존 모델의 X(T), y 및 bin mapping을 바꾸지 않고 새 정책/검증 상태를 추가한다.

| 객체 | 추가 필드 |
|---|---|
| ReferenceArtifact | artifact_id, traceability, health_state, reference_curve_id, uncertainty_budget, history, last_check |
| MeasurementState | validity, reference_residual, drift_statistic, site_epoch, domain_id, uncertainty_components, joint_error_group |
| DecisionPolicy | screening limits, confirmation limits, accept/reject/hold, max_attempts, invalidation_reason, cost model, risk target, rule version |
| RiskCertificate | product/temperature/site domain, denominator, sample unit, calibration/heldout split IDs, policy candidates, α, δ, confidence method, hold fraction, status |
| AttemptLog | original immutable value, repeat reason, actual conditions, validity flag, cumulative cost/time, final disposition link |

이산시간 절차:

1. 물리 엔진에서 동일 DUT의 잠재 특성·실제 온도를 읽는다. 측정계 domain 및 기준기 건강 상태 확인.
2. 유효하지 않은 계측은 무효/보류; 유효한 시험만 정해진 acceptance/rejection rule로 평가. 보류면 확증 가능 여부·남은 시간·정해진 추가 시도 수를 확인.
3. 다른 방법/범위/장비에서의 확증 시험은 해당 계측 likelihood와 공유오차 구조로 실행. 실제 물리적 상태 변화 시 별도의 상태 업데이트.
4. 최종 결과가 확정되면 빈을 한 번만 기록. 최초 OOS와 모든 재시험은 보존. 마지막 tick까지 미결정은 재공/보류로 기록.
5. 기준 소자 잔차 모니터, 온도 왕복 차이 및 bin flip을 AMS에 공급. 검증 창 밖 또는 인증 만료이면 예측을 unsupported로 표시.
6. 정책 후보는 위험 한계와 보류/coverage 제약을 먼저 만족한 것 중 비용을 비교. 위험 인증과 최종 실험 결과를 원시 계측과 함께 기록한다.

근거: https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://www.fda.gov/media/158416/download ; https://itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://doi.org/10.1214/24-aoas1998 ; https://www.bipm.org/documents/d/guest/gulfmet-t-s3

## 9. 검색 범위·한계·판정

- 검색 주제: measurement uncertainty conformity assessment 2021–2026, Eurachem compliance, pharmaceutical multiparameter guard-bands, glucose gray zone, FDA OOS retest, EU 2021/808 screening, NDE POD, national metrology thermometer comparison, temperature hysteresis and reference check, sequential confidence sequences, learn then test, conformal risk control, covariate shift, economic impact of non-normal quality characteristics. 체계적 전수 문헌고찰은 아님.
- 실제 제품별 규격과 ATE/기준기의 uncertainty, 전체 온도별 반복 개별 원자료, bin 및 출하 확인의 완전한 공개 데이터: **not found**. GULFMET 표는 평균과 온도 환산 표준불확도가 있는 온도 왕복 대리 자료.
- 독립 제품별 온도계수, 시험기·소켓 공분산, 시간 상관 및 재시험 비용: **not found**. 해당 제품의 검증된 운영 창도 **not found**. 임상/온도계 실측 수치를 제품 계수로 이식하지 않는다.
- 2026년 논문의 전문, 제약 다변량 논문의 직접 전문 접근, BIPM 표 화면은 접근 제한/cache miss. 해당 자료의 본문 검색/초록 또는 PDF 텍스트에서 확인된 범위만 사용. Eurachem Fig.3 및 FDA OOS p.8의 화면 확인은 성공. GUM-1, Howard, CRC, EU 통합판 PDF의 경우 검색 제공 본문/서지 또는 공식 HTML과 대조한 제한적 인용이며 전체 페이지 화면 검토는 하지 않았다.
- 실제 FT의 hold-out, 새로운 기준 소자 blind 실험, 최신 통계 알고리즘의 코드 실행 및 성능 비교: **not run**. 가상 계산과 관측값을 구분하고 사용자 미지정 비용·위험·온도는 예시 또는 미정으로 명시.
- 채택 판정: 기존 생성 모델을 유지하고 보류/확증 및 최초 결과 보존은 우선 구현 후보. 기준 소자 드리프트 감시와 온도 왕복 검증을 독립 시험으로 추가. 다변량 위험·LTT·순차 신뢰수열은 실제 기준 레이블 확보 뒤 적용. 실제 공장 성능 승격은 보류.

## 10. 최종 매핑 — 이 시각이 우리 사례에서 바꾸는 것

| 변경 권고 | 신규 근거 URL | 판정 |
|---|---|---|
| 양자택일 대신 수락/거절/불확정, 다른 방법의 확증 | https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32021R0808 | 채택 후보; 법정 수치 전용 금지 |
| 최초 OOS 보존, 사전 종료 계약 및 검증용 무작위 반복 | https://www.fda.gov/media/158416/download | 채택 후보 |
| 전체 다항목 위험과 개별 항목 위험 분리 | https://doi.org/10.1590/s2175-97902024e23564 | 공분산 실측 pending |
| 참조 기준 소자와 온도 왕복/비가역 상태 검사 | https://www.bipm.org/documents/d/guest/gulfmet-t-s3 ; https://www.nist.gov/pml/sensor-science/thermodynamic-metrology/industrial-thermometer-calibrations | 대리 자료 확보; FT 원자료 not found |
| 기준기 잔차 기반 drift 경보, 제품 품질과 시험 오류 분리 | https://itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm | 교정·드리프트 계수 pending |
| 한계 거리별 검출 곡선 및 신뢰하한 | https://store.astm.org/e2862-23.html | 직접 FT 실험 필요 |
| 위험 제약을 지키는 확증 비용/정보 가치 최적화 | https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis ; https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf ; https://doi.org/10.1016/j.measurement.2026.122908 | 경제 계수 not found; 2026 논문 초록만 |
| 반복 종료에도 유효한 통계 방법 | https://doi.org/10.1214/20-AOS1991 | 독립·안정성 검증 후 |
| 유한표본 후보 위험 검증, coverage와 출하위험 분리 | https://doi.org/10.1214/24-aoas1998 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html | 실제 기준 레이블 확보 후 |
| 분포 이동 감지와 새 조건의 보증 중단 | https://proceedings.mlr.press/v266/almeida25a.html | 재검증 필수 |
| 사용 목적별 검증 수준과 봉인 허용오차 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.bipm.org/documents/d/guest/gulfmet-t-s3 | 검증 설계, 실제 FT not run |
