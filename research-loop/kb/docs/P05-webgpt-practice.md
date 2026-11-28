---
id: P05-webgpt-practice
question_id: P05
domain: common-engine
source: webgpt-practice
title: 불확실성을 넣은 조정값 제안 — 예상 범위와 검증 수준을 어떻게 보여 주나
origin: 공통 엔진 급기 수분 시나리오(v1212) — 재료 · 경계조건 · 측정 오차의 불확실성을 조정값 제안에 반영
---
# P05 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P05 · 현장 실무 · 표준 · 벤더
## 공통 물리 엔진의 불확실성 전파, 강건 setpoint, 모델 신뢰도 및 결과 표시

- 조사 기준일: 2026-11-29
- 대상: Modelica / Modelica Buildings / OpenModelica / FMI와 자체 축약 모델을 조합하는 공정 독립형 공장 물리 엔진
- 관점: 산업 표준·가이드, 벤더 기능, 현장 적용 사례, 실제로 쓰이는 수치와 방법의 한계
- 기존 P05 일반 조사와의 구분: 기존 research-loop/results/P05/webgpt.md의 방법론 개관을 반복하지 않고, 표준이 실제로 규정하는 것과 벤더가 제품에 구현한 것, 현장 사례에서 확인되는 운용 관행에 초점을 둔다.

---

## 0. 결론 요약

### 0.1 현장 실무에서 확인되는 기본 패턴

산업 현장에서 가장 성숙한 관행은 하나의 거대한 “모델 정확도 점수”를 만드는 것이 아니다. 보통 다음 증거를 별도로 관리한다.

1. **측정·입력 데이터의 품질**: 교정, 추적성, 반복성·재현성, 측정불확도 예산, 입력 변수 사이의 공분산.
2. **수치 계산의 검증**: 코드 검증, 시간 간격·공간 격자·solver tolerance 민감도, 수렴 실패와 보존법칙 잔차.
3. **물리 모델의 검증**: 독립 실험과 계산 결과의 비교, 검증점별 오차 및 검증불확도, 검증 데이터가 덮는 운전영역.
4. **불확실성 전파**: Monte Carlo / Latin hypercube sampling이 가장 일반적인 제품 기능으로 확인된다. 저차원·매끄러운 모델에서는 polynomial chaos나 surrogate를 사용하고, 확률분포를 정당화할 수 없는 입력에는 interval 또는 probability-box 계열을 쓴다.
5. **의사결정 적합성**: 모델이 어느 결정에 얼마나 영향을 주는지, 잘못된 결정의 결과가 얼마나 큰지에 맞춰 필요한 검증 증거를 정한다.
6. **결과 전달**: 기대값 하나가 아니라 결과 범위, 범위의 의미, 지배적인 불확실성 원인, 검증된 운전영역과 제안점의 거리, 남은 제한을 함께 표시한다.

이 구분은 JCGM GUM, ISO/IEC 17025, VDA 5, VDI 2048, ASME V&V 20, ASME V&V 40, NASA-STD-7009B와 NASA의 결과 표시 지침에서 서로 다른 형태로 확인된다. [R01][R02][R05][R10][R12][R18][R20][R23][R24]

### 0.2 이 프로젝트에 대한 핵심 판단

- **Monte Carlo/LHS는 기본 경로로 채택할 만하다.** 단, stiff DAE를 매 표본마다 다시 풀기 때문에 표본 수와 최적화 반복 수가 바로 계산비용이 된다. [R02][R29][R32][R34]
- **PCE는 모든 공정에 공통 기본값으로 쓰면 안 된다.** 입력 차원이 낮고, 한 운전 모드 안에서 출력이 매끄럽게 변할 때 유리하다. 모드 전환, 접촉 상태 변화, 증발·응축 경계, 유동 천이, solver event처럼 불연속·비매끄러운 현상이 있으면 구간별 모델 또는 sampling이 더 안전하다. [R34]
- **분포를 알 수 없는 불확실성은 억지로 정규분포로 만들지 않는다.** 물성의 측정 분포가 없거나 CAD 의미 분류가 불확실하면 interval, 모델 대안 집합, 또는 p-box 계열로 표현한다. Dakota는 interval-valued probability와 second-order probability를 지원한다. [R34]
- **강건 제약을 통과하는 후보가 없으면 setpoint 제안을 보류해야 한다.** 최선의 후보를 보여줄 수는 있지만, 그것을 승인된 권고와 같은 화면·상태로 표현하면 안 된다. robust optimization과 chance constraint는 서로 다른 가정을 사용한다. [R32][R34]
- **입력 불확실성만 전파한 구간은 실제 공정 결과의 검증된 예측구간이 아니다.** 모델 형식 오차와 검증 데이터의 측정불확도를 따로 다뤄야 한다. [R18][R28][R30]
- **현재 공통 엔진의 65/100은 정확도 65%가 아니다.** 프로젝트 brief에 따르면 독립 실험 정확도가 아직 승인된 사례가 없으므로, 현재 가능한 표시는 “검증된 공개 데이터 조건에 한정한 모델 기반 범위”이며, 운전 승인이나 보증으로 표현할 근거는 부족하다.

### 0.3 무엇이 확립됐고 무엇이 아직 전문 영역인가

| 구분 | 현장 근거 | 판정 |
|---|---|---|
| 측정불확도 예산, 교정·추적성, 반복성·재현성 | GUM, ISO/IEC 17025, ISO 5725, VDA 5, ASTM | 확립된 관행 |
| Monte Carlo, LHS, 민감도 분석, surrogate, 신뢰도 분석 | COMSOL, Ansys, Dakota 제품 문서 | 상용 도구에서 구현된 관행 |
| 검증점별 오차와 검증불확도, 검증영역의 명시 | ASME V&V 20, NIST IR 8298 | 확립된 V&V 관행 |
| 의도된 사용과 위험에 비례한 신뢰도 증거 | ASME V&V 40, FDA 가이드, NASA-STD-7009B | 확립된 위험기반 관행 |
| PCE를 모든 stiff DAE에 일괄 적용 | 공개 표준·벤더 자료에서 보편적 관행 근거 없음 | 적용조건이 제한된 전문 방법 |
| p-box / interval-valued probability | Dakota에서 지원, 일반 상용 UQ UI에서는 확인 제한 | 전문 UQ 방법 |
| Kennedy–O’Hagan discrepancy, Bayesian model averaging | 논문과 Dakota의 일부 기능에서 확인 | 고급·전문 방법, 표준 기본요건은 아님 |
| 모든 산업에 통용되는 정확도 90%/95% 같은 모델 등급 | 확인되지 않음 | not found |
| stiff DAE에 대한 보편적인 Monte Carlo 표본 수 또는 실행시간 배수 | 확인되지 않음 | not found |

산업계의 사용률을 방법별로 비교한 대표성 있는 공개 설문은 not found. 따라서 “대부분의 회사가 PCE를 쓴다” 또는 “p-box는 현장에서 쓰이지 않는다” 같은 빈도 주장은 하지 않는다. 아래의 “일반적”은 공개 표준·제품 문서·사례에서 확인되는 구현 수준을 뜻한다.

---

## 1. 산업 표준과 가이드가 실제로 다루는 범위

중요한 구분은 **측정 시스템의 능력**, **공정의 통계적 능력**, **물리 시뮬레이션의 예측 신뢰도**가 서로 다른 대상이라는 점이다. 표준 이름에 uncertainty, capability, validation이 들어가더라도 그 대상이 동일하지 않다.

| 표준·가이드 | 판·연도·관련 절 | 실제 적용 대상 | 공통 물리 엔진에 주는 의미와 한계 |
|---|---|---|---|
| JCGM 100:2008, GUM | 측정불확도 평가 및 전파 | 측정량의 모델, 입력량의 표준불확도·공분산, 합성표준불확도와 확장불확도 | 입력 물성·경계조건·측정량의 불확도 예산에 직접 활용 가능. 모델 형식 오차를 자동으로 해결하지는 않는다. [R01] |
| JCGM 101:2008 / ISO/IEC Guide 98-3 Supplement 1 | Monte Carlo를 이용한 분포 전파 | 비선형 측정 모델의 입력분포를 출력분포로 전파 | 비선형 물리 모델의 sampling UQ에 유용하다. 다만 계산 모델 자체의 타당성을 보증하지 않는다. [R02] |
| JCGM 102:2011 / Supplement 2 | 복수 출력량 | 여러 출력량의 공동 불확실성 | 온도·잔류수분·압력손실처럼 복수 출력의 상관과 공동 범위를 다룰 때 유용하다. [R03] |
| ISO/IEC 17025:2017 | §7.6 측정불확도 평가, §6.5 측정소급성 | 시험·교정기관의 측정 결과, 불확도 평가, 추적성 | 실험 데이터와 물성 측정값의 출처·교정·불확도를 기록하는 근거다. 시뮬레이션 모델의 정확도 표준은 아니다. [R05] |
| ISO 5725-2:2025 | 반복성·재현성의 기본 방법 | 측정방법의 정밀도, 반복·재현 조건 | 동일 장비·실험실 내 반복성과 실험실 간 재현성을 분리하는 데 쓴다. [R06] |
| ISO 14253-1:2017 | 측정불확도를 고려한 적합성 판정 규칙 | 제품·측정 결과가 규격에 적합한지 판정 | 온도·수분 측정값을 허용한계와 비교할 때 guard band와 판정 규칙의 근거가 된다. 모델 예측값 자체의 검증 규격은 아니다. [R07] |
| ISO 22514-2:2026 | 시간 의존 공정의 능력·성능 | 시간에 따라 변하는 공정 특성의 통계적 능력·성능 | 실제 제조 공정의 시간 변화와 변동을 평가하는 데 관련된다. 물리 solver의 예측오차 표준으로 해석하면 안 된다. [R08] |
| ISO 22514-7:2026 | 측정 프로세스의 능력·성능 | 측정 프로세스의 능력과 불확도 | 입력·검증 측정 시스템을 평가하는 보조 근거다. 다중물리 모델의 정확도 등급은 아니다. [R09] |
| VDA Volume 5, 3rd revised edition | 2021-07, Measurement and Inspection Processes: Capability, Planning and Management | 자동차 산업의 측정·검사 프로세스 | 측정 장비만이 아니라 사람, 환경, 방법, 소프트웨어 등 측정 프로세스 전체를 관리한다. 측정 프로세스의 적합성·능력과 물리 모델 신뢰도를 혼동하지 않아야 한다. [R10] |
| VDA Volume 5.3 | 1st edition, 2024-12, Capability of Optical Sensors and Image Processing Systems | 광학 센서와 영상처리 시스템의 능력 입증 | 센서·영상 알고리즘 결과의 적합성 입증이 별도 표준화 대상임을 보여준다. 일반 물리 모델의 UQ 규격은 아니다. [R11] |
| VDI 2048 Blatt 1 | 2017-09, 운전·감독·인수시험 데이터의 보정 계산 | 에너지·화학 플랜트의 측정 데이터와 불확도 | 물질·에너지 보존식과 중복 측정 정보를 이용해 데이터의 일관성을 개선하고 공분산을 관리하는 실무적 참고다. [R12] |
| VDI 2048 Blatt 2 | 2018-06, retrofit 사례 및 공분산 | 실제 플랜트 데이터의 보정·불확도 예제 | 공분산을 무시하면 통계적 확실성이 왜곡될 수 있음을 실제 예제로 다룬다. [R13] |
| ASTM E2655-14(2020) | 시험결과 불확도 보고 가이드 | ASTM 시험방법의 측정불확도 보고 | 시험 결과에 불확도 용어와 결과를 일관되게 기록하는 참고다. [R14] |
| ASTM E691-23 | 시험방법 정밀도 결정을 위한 실험실 간 연구 | 반복성·재현성 및 실험실 간 비교 | 외부 시험기관 또는 복수 실험실에서 얻은 검증 데이터의 정밀도를 평가할 때 유용하다. [R15] |
| ASTM E2554-18(2024)e1 | 관리도 기법을 이용한 측정 결과 불확도 추정 | 시간에 따라 변하는 측정 프로세스의 불확도 | 실제 측정 피드백과 장기 안정성 감시에 연결할 수 있다. [R16] |
| ASME PTC 19.1-2018 (R2024) | Test Uncertainty | 성능시험의 계측·시험 불확도 | 물리 모델 검증에 쓰는 실험 데이터의 불확도 예산을 만드는 실무 기준이다. [R17] |
| ASME V&V 20-2009 (R2021) | CFD·열전달 모델의 검증 | 지정 변수의 지정 검증점에서 계산과 실험 비교 | 검증오차와 검증불확도를 함께 계산한다. 표준의 범위는 지정 검증점이며, 다른 영역의 보간·외삽 정확도는 공학적 판단 사항이다. [R18] |
| ASME VVUQ 20.1-2024 | Multivariate Metric for Validation | 복수 출력·변수의 검증 | 온도와 수분처럼 여러 응답을 함께 검증할 때 단일 RMSE만으로 판단하지 않도록 돕는다. [R19] |
| ASME V&V 40-2018 | 의료기기 모델의 위험기반 신뢰도 평가 | 의도된 사용, 모델 영향, 잘못된 결정의 결과, 검증 증거 | 의료기기 분야에서 출발했으나 위험에 따라 필요한 모델 신뢰도 증거를 정하는 원리는 다른 공학 모델에도 참고할 수 있다. 공장용 규격으로 그대로 전용하는 것은 아니다. [R20][R30] |
| ASME VVUQ 50.1-2025 | 첨단 제조 모델 생애주기 가이드 | 첨단 제조에서 모델의 개발·검증·사용·관리 | 제조 모델을 단일 검증시험이 아니라 생애주기로 관리하는 최신 ASME 방향이다. [R21] |
| ASME VVUQ 60.1-2025 | 계산 물리 시뮬레이션 소프트웨어 선택 지침 | 물리 시뮬레이션 소프트웨어의 기능·적합성·선택 | OpenModelica, 상용 Modelica, 특수 해석기를 선택할 때 기능·사용 목적·위험을 검토하는 데 유용하다. [R22] |
| SEMI E10-0422 | §9 및 Appendix 1 | 반도체 제조 장비의 RAM 및 이용률, MTBF·MCBF·MWBF | MTBF 등 장비 신뢰도 지표의 불확도 평가 방법을 포함한다. 공정 물리 모델의 불확도 전파 표준은 아니다. [R26] |
| SAE AIR6276 | 2026-03-01 발행, Information Report | 항공기 시스템 개발에서 모델·도구 사용에 따른 위험 | 모델·도구 오류가 의사결정에 미치는 영향을 식별·우선순위화·완화한다. 물리 UQ의 수치 알고리즘이나 계수 범위를 규정하지 않는다. [R27] |
| NASA-STD-7009B | 2024-03-05, Standard for Models and Simulations | NASA 모델·시뮬레이션의 개발 및 결과 신뢰도 평가 | 모델 개발 단계와 특정 결과의 사용 단계에서 신뢰도 증거를 나누어 평가한다. [R23] |
| NASA-HDBK-7009B | 2026년 공개된 핸드북 초안 | NASA-STD-7009B의 실행·보고 예시 | 결과 placard, 검증영역, 불확실성 및 caveat를 사용자에게 전달하는 실무 예시를 제공한다. 표준과 핸드북의 지위를 구분해야 한다. [R24] |
| Sandia PCMM | SAND2007-5948, 2007 | 계산 모델·시뮬레이션의 예측 능력 성숙도 | 여러 성숙도 요소와 단계로 모델 사용의 준비도를 평가한다. 출력 오차가 몇 %라는 보증서가 아니다. [R25] |

### 1.1 표준에서 확립된 것과 표준이 정하지 않는 것

**확립된 것**

- 측정값은 측정불확도와 추적성을 함께 기록해야 한다. [R05][R14]
- 입력량 사이의 상관을 무시하지 않아야 한다. VDI 2048은 공정 데이터 보정과 공분산 산정의 필요성을 다룬다. [R12][R13]
- 계산과 실험의 차이를 비교할 때 계산오차·입력불확도·실험불확도를 함께 고려해야 한다. [R18][R28]
- 모델의 신뢰도는 의도된 사용과 결정 위험에 맞춰 평가해야 한다. [R20][R23][R30]
- 검증점에서 일치했다는 사실만으로 검증되지 않은 영역의 정확도가 보장되지는 않는다. [R18]

**표준에서 찾지 못한 것**

- 모든 제조 물리 모델에 적용되는 공통 허용오차(예: 온도 오차 1 K, 수분 오차 2%).
- 모든 공정에 적용되는 고정 Monte Carlo 표본 수.
- 모든 제조 시뮬레이터에 적용되는 단일 PCE 차수.
- 모든 산업에 적용되는 p-box 계산 절차와 승인 임계값.
- 모든 모델에 적용되는 공통 “정확도 95%” 또는 “신뢰도 80/100” 점수.
- 모델 형식 오차를 반드시 Gaussian process로 모델링하라는 요구.

따라서 공통 엔진은 하나의 숫자형 정확도 기준을 먼저 고정하기보다, **의도된 사용(Context of Use, COU), 물리량별 허용오차, 측정 데이터의 품질, 검증영역, 위험**을 먼저 등록해야 한다.

---

## 2. 현장 도구에서 실제로 제공하는 기능

### 2.1 벤더·도구별 기능 비교

| 도구 | 공개 문서에서 확인되는 기능 | 현장 사용상의 장점 | 확인된 제한·주의 |
|---|---|---|---|
| COMSOL Uncertainty Quantification Module | Monte Carlo, Latin hypercube, 입력 상관을 위한 Gaussian copula, Sobol 민감도, surrogate, EGRA 신뢰도 분석, inverse UQ/MCMC. 결과표에 90%, 95%, 99% 신뢰수준 선택지가 제시된다. [R31] | 물리 모델을 COMSOL 안에서 직접 표본화·민감도 분석·신뢰도 분석하기 쉽다. | 공개 제품 문서에서 p-box, interval-valued probability, Kennedy–O’Hagan discrepancy의 명시적 기본 워크플로는 확인하지 못했다. 표시된 90/95/99%는 제품 기능이지 모든 공정의 승인 기준이 아니다. |
| Ansys DesignXplorer | Monte Carlo, LHS, Weighted LHS(WLHS), reliability 및 failure probability 계산. WLHS는 작은 실패확률에서 표본 효율을 높이는 용도로 설명된다. [R32] | 설계점 탐색과 실패확률 평가를 기존 해석 워크플로에 붙이기 쉽다. | WLHS는 편향된 표본이므로 단순 표본 비율을 그대로 무편향 실패확률로 해석하면 안 된다. Ansys 문서가 제시하는 표본 수는 제품의 실무 규칙이지 표준 요구사항이 아니다. |
| Ansys optiSLang | 설계탐색, 민감도, metamodel, robust design optimization, reliability 및 가상 모델의 실험 데이터 보정. [R33] | 다수의 설계변수·응답을 가진 설계 최적화에 적합하다. | surrogate와 최적화 결과는 원 물리 모델의 독립 실험 검증을 대체하지 않는다. 공개 문서에서 p-box 또는 완전한 KOH discrepancy의 일반 사용자용 기능은 확인하지 못했다. |
| Sandia Dakota | sampling, LHS, polynomial chaos, reliability, optimization under uncertainty, interval estimation, interval-valued probability, second-order probability, Bayesian calibration, model discrepancy 및 model evidence 관련 기능. [R34][R35] | FMU나 자체 실행기를 외부 분석 드라이버로 감싸면 모델을 바꾸지 않고 고급 UQ·최적화를 붙일 수 있다. | 기능마다 가정과 성숙도가 다르다. 예를 들어 model discrepancy의 field-response 구현에는 제한이 있고, p-box형 중첩 계산은 계산량이 커진다. |
| FMI 3.0.2 + OpenModelica | Model Exchange, Co-Simulation, FMU 상태 저장·복원과 직렬화 기능 등 상호운용 인터페이스. OpenModelica 문서는 FMI 3.0.2 지원을 experimental로 표시하고 일부 DAE 관련 기능은 개발 중으로 설명한다. [R36][R37] | UQ 도구가 각 표본의 입력을 바꾸고 FMU를 실행하는 외부 실행 구조를 만들 수 있다. | FMI는 UQ 표준이 아니다. FMI 자체가 Monte Carlo, PCE, p-box, model discrepancy를 제공하지 않는다. 모든 FMU가 모든 선택 기능을 지원한다고 가정하면 안 된다. |
| OpenModelica solver | DASSL, IDA 등 solver 선택과 DAE 처리 옵션을 제공한다. [R38] | stiff DAE를 푸는 실제 solver 설정을 표본별로 기록할 수 있다. | UQ 표본 수를 늘리면 solver의 반복 계산과 수렴 실패도 함께 늘어난다. 표본별 solver 실패를 통계에서 조용히 제거해서는 안 된다. |

### 2.2 벤더 문서에서 보이는 실무적 우선순위

공개 제품 문서를 기준으로 보면, 가장 접근하기 쉬운 경로는 다음 순서다.

1. DOE 또는 LHS로 입력공간을 탐색한다.
2. Monte Carlo로 출력분포와 실패확률을 추정한다.
3. 민감도 분석으로 영향이 큰 입력을 찾는다.
4. surrogate/metamodel로 비싼 solver 호출을 줄인다.
5. reliability 또는 robust optimization으로 설계 후보를 찾는다.
6. 최종 후보를 원 solver로 다시 실행한다.

COMSOL과 Ansys의 공개 제품 문서는 이 흐름을 비교적 직접적으로 지원한다. Dakota는 여기에 PCE, interval, 혼합 aleatory/epistemic uncertainty, model discrepancy 등 더 전문적인 방법을 제공한다. [R31][R32][R33][R34][R35]

다만 제품 문서에서 기능을 찾았다는 사실은 해당 기능이 특정 공정에서 검증됐다는 뜻이 아니다. 예를 들어 PCE 버튼이 있다고 해서 비매끄러운 증발·접촉·유동 전환 모델에 PCE가 잘 수렴한다는 뜻은 아니다.

### 2.3 학술 방법과 현장 제품 기능의 간격

| 방법 | 공개 표준·제품에서의 위치 | 실무 판단 |
|---|---|---|
| Monte Carlo | GUM Supplement 1, COMSOL, Ansys, Dakota에 명시 | 기본 선택지. 단, 계산량이 표본 수에 비례한다. |
| LHS | Ansys, Dakota, COMSOL에 명시 | 비싼 해석의 공간 충진 표본으로 실용적. 극값 보증 방법은 아니다. |
| PCE | Dakota에 명시, COMSOL·Ansys의 공개 UQ 페이지에서 명시적 PCE 워크플로는 확인 제한 | 저차원·매끄러운 응답에서 전문적으로 사용. 일반 DAE에 일괄 적용하지 않는다. |
| Interval | Dakota에 명시 | 분포를 정당화할 수 없는 인식론적 불확실성에 유용. 표본 min/max는 수학적 보증 경계가 아니다. |
| P-box / IVP / SOP | Dakota의 interval-valued probability 및 second-order probability | 분포 자체가 불확실한 경우에 유용하지만 중첩 계산비용이 크다. |
| KOH model discrepancy | 학술 문헌, Dakota의 Bayesian calibration/discrepancy 기능 | 유용하지만 실험자료·prior·식별성 문제가 중요하다. 보편적인 표준 요구사항은 아니다. |
| Bayesian model averaging | 학술 문헌과 일부 Bayesian model evidence 기능 | 후보 모델 집합과 사전확률에 민감하다. 모든 모델을 자동으로 포괄하는 보증이 아니다. |

산업계에서 PCE·p-box·BMA가 실제로 쓰이는 비율은 not found. “연구 방법이므로 현장에 없다”도, “벤더가 지원하므로 현장 표준이다”도 근거가 부족한 주장이다.

---

## 3. (a) 입력·경계조건·측정불확도의 시스템 모델 전파

### 3.1 먼저 불확실성의 종류를 나눈다

공통 물리 엔진의 입력은 하나의 무작위 벡터로 뭉뚱그리면 안 된다.

| 종류 | 예 | 우선 표현 |
|---|---|---|
| 물성·모델 파라미터 | 열전도도, 비열, 확산계수, 접촉 열저항, 반응속도 상수 | 측정 분포가 있으면 확률분포, 없으면 구간 |
| 초기조건 | 초기 온도, 초기 수분, 초기 압력 | 측정불확도와 배치 간 변동 분리 |
| 경계조건 | 공급 온도·습도·유량·압력·히터 출력 | 시간 상관을 가진 확률 과정 또는 구간 |
| 측정불확도 | 온도센서, 습도센서, 유량계, 중량 측정 | 교정성적서·반복성·분해능·환경 영향 기반 불확도 예산 |
| 기하 불확실성 | 두께, 포트 직경, 엘보 간격, 접촉면 | 치수 공차 분포 또는 interval |
| 모델 형식 불확실성 | 유동 저항식, 물질전달 상관식, 표면 반응식, CAD face-role 분류 | 대체 모델·모델 discrepancy·적용영역 제한 |
| 수치 불확실성 | 시간 간격, 적분 오차, nonlinear solver tolerance, 수렴 실패 | 수치 검증 항목으로 분리 |

입력의 분포는 계측 자료나 공정 이력에서 정해야 한다. 단순히 규격 상·하한이 있다는 이유로 uniform distribution을 부여해서는 안 된다. GUM은 입력량의 분포와 공분산을 포함한 측정 모델을 다루고, VDI 2048은 플랜트 측정 데이터의 공분산과 보정 계산을 실무적으로 다룬다. [R01][R12][R13]

특히 다음은 독립 정규변수로 두면 위험하다.

- 같은 재료 배치에서 함께 측정한 열전도도·비열·밀도.
- 같은 센서 교정에서 파생된 여러 온도 측정값.
- 같은 공급계통에서 파생된 온도·습도·유량.
- 하나의 시간 프로파일에서 파생된 여러 시점의 경계조건.

시간에 따라 변하는 공급조건은 매 시간 step마다 독립 표본을 생성하기보다, 저차원 계수 \(\beta\)로 표현한 프로파일 \(b(t;\beta)\)와 그 계수의 공분산을 샘플링하는 편이 실무적으로 다루기 쉽다. 이는 프로젝트의 “time-varying supply” 미해결 항목에 직접 해당한다.

### 3.2 GUM의 1차 불확도 전파

출력 \(y\)가 입력 벡터 \(\mathbf{x}=(x_1,\ldots,x_d)\)의 함수라고 하자.

\[
y=f(\mathbf{x})
\]

입력 표준불확도 \(u(x_i)\)와 공분산을 사용한 1차 근사식은 다음과 같다.

\[
u_c^2(y)
=
\sum_i
\left(\frac{\partial f}{\partial x_i}\right)^2u^2(x_i)
+
2\sum_{i<j}
\frac{\partial f}{\partial x_i}
\frac{\partial f}{\partial x_j}
u(x_i,x_j)
\]

행렬 형태로는

\[
u_c^2(y)=\nabla f^\mathsf{T}\Sigma_x\nabla f
\]

이다.

- \(x_i\): 입력량. 단위는 해당 물리량의 단위(예: K, Pa, kg/s, m, W/(m·K)).
- \(u(x_i)\): 입력의 표준불확도. \(x_i\)와 같은 단위.
- \(u(x_i,x_j)\): 입력 \(i,j\)의 공분산. 두 입력 단위의 곱.
- \(\Sigma_x\): 입력 공분산 행렬.
- \(u_c(y)\): 합성표준불확도. 출력 \(y\)와 같은 단위.
- \(\partial f/\partial x_i\): 국소 민감도. 출력 단위/입력 단위.

확장불확도는

\[
U(y)=k\,u_c(y)
\]

로 쓴다. \(k\)는 무차원 coverage factor다. 정규분포와 충분한 유효 자유도에서 \(k\approx2\)는 약 95% coverage를 나타내는 흔한 공학 관행이지만, 분포가 비대칭·다봉형이거나 자유도가 작으면 이를 95%로 단정할 수 없다. GUM의 coverage interval과 빈도주의 confidence interval, 공정의 실제 성공확률은 서로 다른 개념이다. [R01][R02]

다중 출력 \(\mathbf{y}=(T,X,p,\dot m,\ldots)\)에 대해서는

\[
\Sigma_y \approx J\Sigma_xJ^\mathsf{T}
\]

를 사용한다. \(J\)는 출력 벡터에 대한 Jacobian이고, \(\Sigma_y\)는 출력들 사이의 공분산을 포함한다. JCGM 102:2011은 여러 출력량의 불확도 평가를 다룬다. [R03]

**유효 범위**: GUM의 1차 전파는 모델이 선형에 가깝거나 현재 불확실도 범위에서 선형화가 충분할 때 적절하다. 비선형성이 크거나 분포가 심하게 비대칭이면 Monte Carlo 등 분포 전파가 필요하다. BIPM/JCGM의 2026년 GUM 자료에는 비선형 측정 모델에 대한 추가 지침도 포함돼 있다. [R04]

### 3.3 Monte Carlo와 LHS

입력 표본 \(\mathbf{x}^{(r)}\)를 입력의 공동분포에서 뽑고, 매 표본마다 전체 시스템 모델을 실행한다.

\[
y^{(r)}=M(\mathbf{x}^{(r)}),\qquad r=1,\ldots,N
\]

출력분포에서 중앙값, 평균, 표준편차, 분위수 및 제약 위반률을 계산한다. 예를 들어 95% 중앙 coverage interval은

\[
[Q_{0.025}(Y),Q_{0.975}(Y)]
\]

로 표시할 수 있다. 이것은 **선택한 입력분포와 모델을 조건으로 한 출력 범위**이지, 독립 실험으로 검증된 실제 공정의 95% 보증구간은 아니다. [R02][R28]

LHS는 각 입력의 누적분포를 층화해 표본을 공간에 분산시킨다. 같은 표본 수의 단순 무작위 sampling보다 입력공간을 더 고르게 채울 수 있지만, 유한 표본의 최소·최대값이 진짜 최악값을 보장하지 않는다. 입력 간 상관이 있으면 상관을 보존하는 공동표본 생성이 필요하다. [R32][R34][R44]

### 3.4 Polynomial chaos expansion(PCE)

표준화된 무작위 입력 \(\boldsymbol{\xi}\)에 대한 출력을 직교 다항식으로 근사한다.

\[
Y(\boldsymbol{\xi})
\approx
\sum_{\alpha\in\mathcal A}
c_\alpha\Psi_\alpha(\boldsymbol{\xi})
\]

- \(\boldsymbol{\xi}\): 표준화된 무차원 확률 입력.
- \(\Psi_\alpha\): 입력분포에 맞춘 직교 다항식 기저.
- \(c_\alpha\): PCE 계수. 출력 \(Y\)와 같은 단위.
- \(\mathcal A\): 선택한 다항식 차수·기저의 지표 집합.
- \(d\): 불확실 입력의 차원.
- \(p\): 전체 다항식 차수.

전체 차수 \(p\)의 다항식 기저 항 수는

\[
N_{\text{basis}}=\binom{d+p}{p}
\]

이다. 따라서 차원과 차수를 올리면 필요한 기저 항이 빠르게 증가한다. 텐서 곱 quadrature를 쓰면 각 변수당 \(q\)개 노드일 때 평가점이 \(q^d\)로 증가한다. Sparse grid와 sparse PCE는 이 비용을 줄일 수 있지만, 항상 충분한 정확도를 보장하지는 않는다. [R34]

**적합 조건**

- 한 운전 모드 안에서 입력-출력 관계가 매끄럽다.
- 중요한 입력 차원이 낮거나 sparse 구조를 쓸 수 있다.
- surrogate 오차를 별도 표본으로 확인할 수 있다.

**주의 조건**

- 유동 천이, 상변화, 접촉 on/off, 증발 종료, 포화, event-driven mode switching 등에서 응답이 불연속이거나 미분 불가능하다.
- 서로 다른 물리 모드가 섞여 다봉형 출력이 생긴다.
- 입력 차원이 크고 상관 구조가 복잡하다.

Dakota 문서는 PCE가 매끄럽고 저차원인 응답에 효율적일 수 있음을 보여주지만, 비매끄럽고 다봉형인 문제에는 sampling이나 다른 신뢰도 방법이 더 적절할 수 있음을 설명한다. [R34]

### 3.5 Interval 방법

입력의 확률분포를 정당화할 수 없고 단지 허용 구간만 알고 있다면

\[
x_i\in[x_i^-,x_i^+]
\]

로 둔다. 출력 범위는

\[
Y^-=\inf_{\mathbf{x}\in\mathcal X}M(\mathbf{x}),
\qquad
Y^+=\sup_{\mathbf{x}\in\mathcal X}M(\mathbf{x})
\]

이다.

- \(Y^-\), \(Y^+\): 출력 단위로 표시한 하한·상한.
- \(\mathcal X\): 물리적으로 가능한 입력 구간의 집합.

Interval은 “이 범위 안에서 어떤 값이 나올 수 있는가”를 다루며 확률을 말하지 않는다. 상관·물리 제약을 무시한 직사각형 입력 구간은 실제 불가능한 조합까지 포함해 지나치게 보수적일 수 있다.

Dakota의 interval estimation에는 LHS로 표본 min/max를 구하는 방법과 surrogate/global optimization을 이용하는 방법이 있다. 표본 min/max는 **경험적 범위**일 뿐 엄밀한 최악값 보증이 아니다. 강건 제약을 주장하려면 전역 극값 탐색 또는 보증된 interval arithmetic 등 경계의 신뢰도를 별도로 확인해야 한다. [R34]

### 3.6 Probability box(p-box), IVP, SOP

확률분포 자체가 불확실할 때 단일 CDF를 쓰지 않고 CDF의 하한·상한으로 표현한다.

\[
\underline F_Y(y)\le F_Y(y)\le\overline F_Y(y)
\]

- \(\underline F_Y(y)\): 가능한 분포들이 갖는 CDF의 하한.
- \(\overline F_Y(y)\): 가능한 분포들이 갖는 CDF의 상한.
- \(y\): 출력량과 같은 단위.
- CDF 값은 무차원 확률.

이 방법은 실제 공정의 aleatory variability와 지식 부족에 따른 epistemic uncertainty를 분리해 다룰 수 있다. 예를 들어 열전도도에 대해 배치 간 변동은 분포로 표현할 수 있지만, 측정자료가 부족해 그 분포의 모수도 불확실하다면 p-box 또는 Dakota의 interval-valued probability(IVP), second-order probability(SOP) 계열이 적절할 수 있다. [R34]

혼합 불확실성은 바깥쪽에서 분포 자체의 불확실성을 표본화하고, 안쪽에서 각 분포의 확률전파를 수행하는 중첩 계산이 된다. 단순 구현의 계산량은 대략

\[
N_{\text{runs}}\approx N_{\text{outer}}N_{\text{inner}}
\]

이다. 여기에 setpoint optimizer가 \(K\)개의 후보를 평가하면 대략 \(K N_{\text{outer}}N_{\text{inner}}\)회의 모델 평가가 필요할 수 있다. Surrogate로 줄일 수 있지만 surrogate 오차를 다시 검증해야 한다. [R34]

### 3.7 stiff DAE 모델의 실제 계산비용

공통 엔진의 한 표본은 대체로 다음의 전체 실행이다.

\[
F(\dot{\mathbf{x}},\mathbf{x},\mathbf{z},u,\theta,b,t)=0
\]

- \(\mathbf{x}\): 미분 상태.
- \(\mathbf{z}\): 대수 상태.
- \(u\): setpoint.
- \(\theta\): 물성·모델 파라미터.
- \(b(t)\): 시간 의존 경계조건.
- \(F=0\): 미분-대수 방정식 시스템.

표본마다 파라미터·경계조건을 바꾸고 전체 transient를 풀면, Monte Carlo의 직접 비용은

\[
C_{\mathrm{MC}}\approx N\,C_{\mathrm{DAE}}
\]

이다. \(C_{\mathrm{DAE}}\)는 한 번의 전체 DAE 실행 비용이다. \(K\)개의 optimizer 후보에 대해 매번 \(N\)개 표본을 실행하면 단순 비용은

\[
C_{\mathrm{search}}\approx K N C_{\mathrm{DAE}}
\]

가 된다. 병렬 실행으로 벽시계 시간은 줄일 수 있지만 총 solver work가 사라지는 것은 아니다. solver 수렴 실패, 강한 stiffness, 이벤트 수, Jacobian 계산량에 따라 표본별 실행시간도 달라질 수 있다.

**보편적인 stiff DAE의 표본 수·실행시간 배수는 not found.** 실제 엔진에서는 평균시간만이 아니라 중앙 실행시간, P95 실행시간, solver 실패율, 재시도 횟수, 표본당 nonlinear iteration을 계측해야 한다.

#### 공개 자료에서 확인되는 실무 수치

| 출처 | 공개된 수치 | 올바른 해석 |
|---|---:|---|
| JCGM 101:2008 | 약 \(10^6\)회 Monte Carlo | 복잡한 비선형 모델에서 95% coverage interval의 길이를 1~2 유효숫자로 추정하는 데 이 정도 표본이 쓰일 수 있음을 설명한다. 모든 공정의 고정 최소 표본 수는 아니다. [R02] |
| JCGM 101:2008의 고비용 FE 예 | 50~100회 근사 | 계산이 비싼 모델에서 출력이 Gaussian에 가깝다고 가정해 평균·표준편차를 추정하는 예다. 전체 출력분포와 tail을 충분히 재현한다는 뜻은 아니다. [R02] |
| Ansys DesignXplorer | 대략 \(N\sim100/P_f\)라는 Monte Carlo 표본 수 규칙 | \(P_f\)는 실패확률. 제품 가이드의 실무 규칙이지 표준 보증이 아니다. \(P_f=10^{-3}\)이면 약 \(10^5\), \(10^{-6}\)이면 약 \(10^8\)회의 규모가 된다. [R32] |
| Ansys DesignXplorer WLHS | 단순 MC보다 약 20~40% 적은 실행 수라는 제품 설명 | 특정 구현과 작은 실패확률의 설계탐색에 대한 벤더 설명이다. WLHS는 편향 표본이므로 확률 추정에 가중치·추정량의 의미를 확인해야 한다. [R32] |
| Wilks 1-sided 95/95 | 59회 | 독립 표본 가정 아래 95% 모집단을 95% 신뢰로 덮는 단측 tolerance bound에 쓰이는 순서통계 방법이다. 일반적인 양측 95% 예측구간이나 민감도 분석과 같지 않다. [R29][R43] |
| IAEA CANDU 중대사고 분석 사례 | 100회 Monte Carlo 예비 분석, 일부 계산은 24시간 이상 | 실행이 비싸고 일부 계산 실패가 있어 100회로 우선 경향을 파악한 사례다. 충분히 수렴한 전체 분포를 얻었다는 뜻은 아니다. [R29] |
| IAEA 사례의 추가 분석 논의 | 10,000~100,000회 규모가 언급됨 | 고비용 안전해석에서 출력분포의 충분한 특성화를 위한 계산 부담을 보여준다. 공장 DAE에 그대로 적용할 표본 수는 아니다. [R29] |
| COMSOL UQ Module | 90%, 95%, 99% 표시 선택지 | 제품 UI의 confidence level 선택지다. 사용자 의도·위험·분포에 따라 선택해야 하며 보편적인 규격값은 아니다. [R31] |
| Dakota PCE 예제 | 단순 2차원 4차 다항 예에서 15회 평가 | 정확한 다항식 예제의 교육용 결과다. 일반적인 다중물리 DAE가 15회로 충분하다는 뜻은 아니다. [R34] |

IAEA의 사례는 고비용 시스템 코드에서 “100회 실행”이 반드시 충분한 UQ가 아니라 예비 분석일 수 있음을 보여준다. 반대로 Wilks의 59회는 특정 단측 tolerance bound에 대한 표본 수이지, 모든 종류의 출력분포를 정확하게 추정하는 일반 규칙이 아니다. [R29][R43]

### 3.8 Modelica/FMI 경로에서의 구현

FMI 3.0.2는 Model Exchange와 Co-Simulation 등의 인터페이스 및 FMU 상태 저장·복원 관련 기능을 정의하지만 UQ 알고리즘은 정의하지 않는다. OpenModelica 문서는 FMI 3.0.2 지원을 experimental로 표시하고, DAE layer 등 일부 기능의 상태를 구분한다. 따라서 FMU마다 실제 capability를 확인해야 한다. [R36][R37]

권장 실행 구조:

1. 외부 UQ orchestrator가 입력 표본 \((\theta^{(r)},b^{(r)})\)을 만든다.
2. 각 표본에 맞게 FMU 파라미터·입력을 설정한다.
3. 동일한 초기화 규칙으로 전체 transient를 실행한다.
4. 결과량과 solver 진단을 함께 저장한다.
5. 실패한 표본을 통계에서 조용히 제외하지 않고, 물리적 infeasibility인지 수치 실패인지 분류한다.
6. 최종 후보는 surrogate가 아니라 원 FMU/원 solver로 다시 실행한다.

Dakota와 Modelica/FMI 사이의 공식 turnkey UQ adapter는 확인하지 못했다. 외부 실행 드라이버 또는 Python wrapper로 FMU를 호출하는 구성이 현실적인 출발점이다. FMI의 state save/restore는 같은 모델·상태·초기화 조건의 분기 실행을 줄이는 데 도움을 줄 수 있지만, 파라미터나 구조를 바꾼 뒤 기존 상태를 무조건 재사용해도 된다는 뜻은 아니다. [R34][R36][R37]

---

## 4. (b) Robust 및 chance-constrained setpoint 탐색

### 4.1 먼저 제약을 명시한다

예를 들어 heater power \(P_h\)와 가열·건조 시간 \(t_f\)를 정한다고 하자.

\[
u=(P_h,t_f)
\]

물리 모델은 온도 이력 \(T(t;u,\xi)\)와 잔류수분 \(X_{\mathrm{res}}(u,\xi)\)를 출력한다. \(\xi\)는 물성·초기조건·경계조건·측정 불확실성을 모은 입력이다.

가능한 제약은 다음과 같다.

\[
g_1(u,\xi)=T_{\min}-T(t_f;u,\xi)\le0
\]

\[
g_2(u,\xi)=T(t_f;u,\xi)-T_{\max}\le0
\]

\[
g_3(u,\xi)=X_{\mathrm{res}}(u,\xi)-X_{\max}\le0
\]

\[
g_4(u,\xi)=\max_{0\le t\le t_f}T(t;u,\xi)-T_{\mathrm{safe}}\le0
\]

\(T\)의 단위는 K 또는 °C, \(X_{\mathrm{res}}\)는 사전에 정한 수분 기준의 단위, \(P_h\)는 W, \(t_f\)는 s다. 수분 기준은 dry basis인지 wet basis인지, kg-water/kg-dry-solid인지 질량 %인지 명시해야 한다. 현재 요청에는 그 기준이 정해져 있지 않으므로 수분 허용치의 숫자는 not found.

### 4.2 Robust optimization

입력 불확실성이 확률분포가 아니라 가능한 집합 \(\mathcal U\)로 주어졌다면, 최악 조건에서도 모든 제약을 만족하는 setpoint를 찾는다.

\[
\min_u\ \max_{\xi\in\mathcal U}J(u,\xi)
\]

subject to

\[
\max_{\xi\in\mathcal U}g_j(u,\xi)\le0,\qquad \forall j
\]

- \(J\): 에너지·시간·비용 등 목적함수.
- \(\mathcal U\): 허용 가능한 입력 불확실성 집합.
- \(g_j\): 제약 함수.

이 방식은 분포를 가정하지 않아도 되지만, 불확실성 집합이 지나치게 넓거나 서로 물리적으로 불가능한 입력 조합을 포함하면 지나치게 보수적일 수 있다. 반대로 LHS 표본의 최소·최대만으로 최악값을 주장하면 실제 최악값을 놓칠 수 있다. [R34]

### 4.3 Chance-constrained optimization

입력의 확률분포를 실험·공정 이력으로 정당화할 수 있을 때는 제약 만족확률을 직접 관리한다.

\[
\min_u\ \mathbb E[J(u,\xi)]
\]

subject to

\[
\Pr\left(g_j(u,\xi)\le0\ \text{for all }j\right)\ge1-\alpha
\]

- \(\alpha\): 허용 실패확률. 무차원.
- \(1-\alpha\): 모든 제약을 동시에 만족할 확률.
- \(P_f\): 실패확률, 무차원.

중요한 것은 **개별 제약의 주변확률을 각각 통과시키는 것과 모든 제약의 공동 성공확률을 통과시키는 것은 다르다**는 점이다. 온도와 수분이 서로 상관돼 있으면 공동 사건을 직접 계산해야 한다.

실패확률 추정은

\[
\hat P_f=\frac{1}{N}\sum_{r=1}^N
\mathbf 1\{\exists j:g_j(u,\xi^{(r)})>0\}
\]

이다. \(\mathbf 1\)은 조건이 참이면 1인 지시함수다.

표본에서 실패가 0회 관측됐다고 실패확률이 0이라는 뜻은 아니다. 독립 Bernoulli 표본에서 \(N\)회 동안 실패가 0회일 때, 신뢰수준 \(\gamma\)의 단측 상한은

\[
P_{f,U}=1-(1-\gamma)^{1/N}
\]

로 쓸 수 있다. 예를 들어 \(\gamma=0.95\)이면 \(P_{f,U}\approx3/N\)이다. 이는 관측 실패가 없다는 사실만으로 희귀 실패확률을 보증하기 어렵다는 뜻이다.

### 4.4 분포 자체가 불확실하면

입력분포가 확정되지 않은 상태에서 chance constraint를 계산하면, 분포 가정이 결과를 지배할 수 있다. p-box 계열에서는 가능한 분포 집합 \(\mathcal F\) 전체에 대해

\[
\inf_{F\in\mathcal F}
P_F\left(g_j(u,\xi)\le0\ \text{for all }j\right)
\ge1-\alpha
\]

를 요구하는 distributionally robust chance constraint를 고려할 수 있다. 이는 단일 분포의 chance constraint보다 보수적이며 계산비용이 커질 수 있다. Dakota의 IVP/SOP가 이러한 혼합 불확실성 표현의 구현 근거다. [R34]

### 4.5 후보를 보류하는 규칙

권고 상태를 다음처럼 분리하는 것이 좋다.

| 상태 | 조건 | 사용자에게 보여줄 내용 |
|---|---|---|
| 권고 가능 | 검증영역 안, 불확실도 계산 완료, 모든 robust 또는 chance 제약 통과, 최종 원 solver 재실행 통과 | setpoint와 결과 범위, 제약 만족 근거 |
| 조건부 | 확률 제약은 통과하지만 검증영역 가장자리이거나 모델 형식 오차의 증거가 제한됨 | 조건부 후보, 추가 측정 또는 시험 필요 |
| 보류 | robust 후보 없음, chance 상한이 목표를 넘음, 검증영역 밖, 입력분포 미정, solver 실패 원인 미확정 | “현재 증거로 승인 가능한 후보 없음” |
| 물리적 infeasible | 검증된 모델과 허용 입력 집합에서 제약을 만족하는 후보가 없음 | “현재 모델/조건에서는 제약 동시 만족 불가” |

**“강건한 후보 없음”과 “물리적으로 불가능”을 같은 메시지로 표시하면 안 된다.** 전자는 불확실성 또는 증거 부족 때문일 수 있고, 후자는 검증된 모델 내에서의 infeasibility 주장이다.

Ansys와 COMSOL은 reliability/failure probability 기능을 제공하고, Dakota는 uncertainty와 optimization을 연결한다. 하지만 허용 실패확률 \(\alpha\)의 보편적 기본값을 제공하는 제조 물리 표준은 not found. \(\alpha\)는 제품 품질, 설비 손상, 안전, 에너지 비용, 재작업 등 결정 결과에 따라 사전에 정해야 한다. [R31][R32][R34][R20]

---

## 5. (c) 모델 형식 불확실성, 제한된 검증, KOH 및 BMA

### 5.1 검증오차와 검증불확도

ASME V&V 20의 기본 비교는 검증점에서 계산값과 실험값의 차이를 보는 것이다.

\[
E=S-D
\]

- \(S\): simulation result.
- \(D\): 실험 측정값.
- \(E\): 검증점의 비교오차. 출력량과 같은 단위.

서로 독립인 수치·입력·실험 불확도 성분을 가정하면 검증불확도의 기본 결합은

\[
u_{\mathrm{val}}=
\sqrt{
u_{\mathrm{num}}^2+
u_{\mathrm{input}}^2+
u_{\mathrm{exp}}^2
}
\]

이다.

- \(u_{\mathrm{num}}\): 수치해석 오차의 표준불확도.
- \(u_{\mathrm{input}}\): 입력량 불확도의 출력 전파 성분.
- \(u_{\mathrm{exp}}\): 실험 데이터의 표준불확도.
- 각 항은 같은 검증 출력량의 단위를 가진다.

상관이 있으면 공분산 항을 추가해야 한다. 모든 성분을 독립이라고 가정해 무조건 RSS로 합치는 것은 정당하지 않다. NIST IR 8298은 수치·입력·실험 불확도를 구분하고, 특히 인식론적·상관된 불확실성을 무조건 RSS로 결합하지 말아야 함을 설명한다. [R18][R28]

검증점에서 모델 형식 오차를 해석할 때는 \(E\)와 \(u_{\mathrm{val}}\)을 함께 보고한다. NIST의 CFD V&V 실무 보고서는 모델 형식 오차의 추정치를 검증오차와 검증불확도에 연결해 설명한다. 다만 이 결과는 **해당 검증점의 증거**이며, 다른 기하·물성·운전영역으로 자동 확장되지 않는다. ASME V&V 20도 검증점 외의 보간·외삽은 문제군별 공학적 판단으로 남겨 둔다. [R18][R28]

### 5.2 Kennedy–O’Hagan calibration과 discrepancy

컴퓨터 모델이 실험을 완전히 설명하지 못할 때 관측값을 다음처럼 쓴다.

\[
y_{\mathrm{obs}}(x)
=
\eta(x,\theta)+\delta(x)+\epsilon
\]

- \(\eta(x,\theta)\): 파라미터 \(\theta\)를 가진 컴퓨터 모델.
- \(\delta(x)\): 모델 형식 오차 또는 discrepancy.
- \(\epsilon\): 실험 측정오차.
- \(x\): 운전조건·기하·경계조건.
- \(y_{\mathrm{obs}}\): 관측 출력.

Kennedy와 O’Hagan(2001)은 \(\delta(x)\)를 Gaussian process 등으로 표현하고, 물리 파라미터의 보정과 모델 discrepancy를 Bayesian 방식으로 함께 다루는 틀을 제시했다. [R39]

하지만 \(\theta\)와 \(\delta(x)\)는 서로의 효과를 흉내 낼 수 있다. 예를 들어 열전도도 \(\theta\)를 조정해 온도 잔차를 줄이거나, discrepancy가 그 잔차를 흡수할 수 있다. 데이터가 적거나 운전조건의 범위가 좁으면 두 효과를 식별하기 어렵다. Brynjarsdóttir와 O’Hagan(2014)은 물리 파라미터 추론에서 모델 discrepancy를 무시하면 파라미터 추론이 왜곡될 수 있고, discrepancy를 도입해도 식별성과 prior 선택 문제가 남는다는 점을 논의한다. [R40]

Tuo와 Wu(2015)는 불완전한 컴퓨터 모델의 효율적 보정 문제를 다룬다. 이 계열의 방법은 학술적으로 확립된 접근이지만, ISO·SEMI·VDA가 모든 제조 물리 모델에 KOH 보정을 요구하는 것은 아니다. [R41]

### 5.3 실무에서 calibration과 validation을 분리해야 하는 이유

- Calibration 데이터: 파라미터를 추정하거나 모델을 맞추는 데 사용한다.
- Validation 데이터: 보정에 사용하지 않은 독립 조건에서 예측 성능을 확인한다.
- Test/acceptance 데이터: 의도된 사용과 사전 정의한 허용오차에 따라 실제 사용을 승인하는 데 쓴다.

같은 데이터로 파라미터를 맞추고 같은 데이터의 RMSE를 “독립 검증 정확도”라고 부르면 안 된다. FDA의 2023년 모델 신뢰도 가이드는 calibration evidence와 validation evidence를 구분하고, 독립 검증 데이터가 모델 신뢰도를 판단하는 데 더 강한 증거임을 설명한다. [R30]

데이터 분할은 시간 행을 무작위로 섞기보다 실험 run, 재료 배치, 기하, 운전조건을 기준으로 분리하는 것이 적절하다. 같은 실험에서 연속 취득한 1,000개 시점은 1,000개의 독립 실험과 같지 않다. 이 프로젝트의 공개 데이터 1,202점과 gypsum sorption 37점도 점 개수만으로 독립 검증의 폭이나 운전영역 커버리지를 주장할 수 없다.

### 5.4 Dakota에서 확인되는 discrepancy 기능과 제한

Dakota의 Bayesian calibration 문서는 보정 후 잔차를 사용해 model discrepancy를 구성하는 GP 기반 기능을 설명한다. 따라서 KOH 계열은 논문에만 있는 방법이 아니라 전문 UQ 소프트웨어에서 구현 사례를 찾을 수 있다. 다만 공개 문서에는 field response, scalar/field 혼합, 실험분산과 discrepancy 분산의 결합 등 구현상 제한이 명시돼 있다. [R35]

공통 엔진은 다음 순서가 안전하다.

1. 먼저 실험 측정불확도와 파라미터 보정의 불확도를 분리한다.
2. 보정에 사용하지 않은 조건에서 residual field를 수집한다.
3. 데이터가 충분하면 bias envelope 또는 GP discrepancy를 추정한다.
4. discrepancy의 예측 범위를 validation domain 안에서만 사용한다.
5. domain 밖으로 나가면 “모델 기반 외삽”으로 표시하고, 검증된 정확도라고 부르지 않는다.

독립 검증 데이터가 승인되지 않은 현재 엔진에서는 정량적인 KOH discrepancy posterior를 검증된 실제 오차 범위라고 표현할 수 없다. 실험자료가 부족하면 전문가가 정한 interval을 사용할 수 있지만, 그 값은 “전문가 가정에 의한 epistemic bound”라고 표시해야 한다.

### 5.5 Bayesian Model Averaging(BMA)

여러 물리 모델 \(M_m\)이 있을 때 예측분포를 모델별 posterior probability로 평균한다.

\[
p(y\mid D)
=
\sum_{m=1}^{M}
p(y\mid D,M_m)\,P(M_m\mid D)
\]

- \(M_m\): 후보 모델 또는 closure.
- \(D\): 관측 데이터.
- \(p(y\mid D,M_m)\): 모델 \(m\)의 예측분포.
- \(P(M_m\mid D)\): 데이터와 prior를 반영한 모델 posterior probability.

Hoeting 등(1999)은 Bayesian Model Averaging의 이론과 적용을 정리했다. [R42]

실무상 제한은 다음과 같다.

- 모델 집합에 빠진 물리가 있으면 평균해도 누락된 모델 오차를 자동으로 포함하지 않는다.
- 모델 prior와 데이터 선택에 따라 posterior weight가 달라진다.
- 후보 모델이 같은 편향을 공유하면 평균해도 그 편향이 남는다.
- 물리적 근거가 없는 임의의 동일 가중치는 Bayesian posterior probability가 아니다.

Dakota에는 model evidence와 posterior model plausibility를 다루는 기능이 있다. 그러나 공개 문서에서 모든 후보 모델의 예측분포를 자동으로 결합하는 일반 사용자용 BMA 워크플로는 확인이 제한적이다. 모델별 posterior probability를 계산한 뒤 예측분포를 가중합하는 별도 aggregation이 필요할 수 있다. [R35]

### 5.6 현장형 대안: 모델 ensemble envelope

독립 실험이 충분하지 않을 때는 BMA 가중치를 억지로 만들기보다 다음을 먼저 할 수 있다.

- 마찰계수·유동저항 상관식의 대체 모델.
- 건조의 표면 물질전달식 대안.
- 흡착·반응 속도식 대안.
- CAD face-role 또는 영역 분류의 대안.
- 각 대안 모델의 예측 범위를 별도로 계산한 후 envelope로 표시.

모델별 가중치의 실험적 근거가 없으면 envelope는 “후보 모델 집합에서의 범위”이지 확률적 95% 구간이 아니다. 이것이 현재 엔진의 미검증 모델 형식 불확실성을 과장 없이 전달하는 더 안전한 첫 단계다. [R18][R28][R30]

---

## 6. (d) Credibility와 maturity: NASA, PCMM, ASME V&V 40

### 6.1 NASA-STD-7009B

NASA-STD-7009B는 M&S의 개발 단계와 실제 결과 사용 단계에서 신뢰도 평가를 나눈다. 표준의 부록은 평가 요소를 0~4 수준으로 평가하는 구조를 사용한다. 개발 쪽에는 데이터 pedigree, verification, validation, 기술 검토 및 개발 프로세스 관리 등이 있고, 결과 사용 쪽에는 입력 pedigree, 불확실성 특성화, 결과 robustness, 사용·분석 기술 검토 및 사용 프로세스 관리 등이 포함된다. [R23]

실무상 중요한 점은 하나의 전체 평균점수보다 각 요소의 근거를 따로 기록하는 것이다. 예를 들어 코드는 잘 검증됐지만 입력 물성의 출처가 약하거나, 모델은 검증됐지만 현재 setpoint가 검증영역 밖이면 결과 사용의 신뢰도는 낮아진다.

NASA-HDBK-7009B의 2026년 공개 초안은 결과 placard, 검증영역, uncertainty/caveat 전달의 예를 제공한다. placard에는 결과의 최소값·가장 가능성 높은 값·최대값, 불확실성 설명, 사용 제한을 함께 표시하는 방식이 제시된다. [R24]

### 6.2 Sandia PCMM

Sandia의 PCMM(Predictive Capability Maturity Model)은 계산 모델·시뮬레이션의 예측 능력 성숙도를 여러 요소로 평가한다. SAND2007-5948은 6개 요소와 0~3 수준의 성숙도 구조를 설명한다. [R25]

PCMM은 “예측값의 오차가 3% 이하”라는 정확도 인증이 아니다. 모델의 개발·검증·사용·적용환경과 관련된 성숙도 평가다. 그러므로 PCMM 레벨을 그대로 확률이나 예측 오차로 바꾸면 안 된다.

### 6.3 ASME V&V 40의 위험기반 신뢰도

ASME V&V 40은 의도된 사용(Context of Use)에 대한 모델 영향(Model Influence)과 잘못된 결정의 결과(Decision Consequence)를 함께 고려해 필요한 credibility evidence를 정한다. 위험은 단순히 모델의 복잡도만으로 결정되지 않는다. [R20][R30]

실무적 해석은 다음과 같다.

- 모델 출력이 단순한 탐색·설명용이면 결정 영향이 낮을 수 있다.
- 모델 출력이 heater power와 공정시간을 자동 승인하거나 안전 한계에 직접 연결되면 모델 영향이 커진다.
- 잘못된 setpoint가 제품 폐기·설비 손상·안전 문제로 이어지면 결정 결과가 커진다.
- 따라서 동일한 모델도 사용 목적이 달라지면 요구되는 검증 증거가 달라진다.

ASME V&V 40은 NASA나 PCMM과 같은 하나의 보편적 maturity 숫자를 제공하는 방식이 아니다. 위험에 맞춘 credibility goal과 증거를 정하는 프레임워크다. FDA 2023 가이드는 이를 의료기기 제출 맥락에서 실행하는 방법을 구체화한다. [R20][R30]

### 6.4 공통 엔진에 적용할 사용자 표시 4단계

아래는 NASA·PCMM·ASME의 공식 등급 변환표가 아니라, 공통 엔진의 사용자 UI를 위해 제안하는 **자체 표시 체계**다.

| 사용자 단계 | 이름 | 최소 증거 | 가능한 표시·행동 |
|---|---|---|---|
| L0 | 탐색용 | 모델 구조와 입력 가정이 문서화됐지만 독립 검증이 없거나 적용영역이 미정 | 시각화·경향·가정 시나리오만 제공. 승인 setpoint 금지 |
| L1 | 비교용 | 코드·계산 검증과 공개 benchmark 또는 제한된 실험 비교가 있음. 입력 UQ가 일부 수행됨 | 조건부 출력 범위와 비교 결과 표시. 정확도 보증 금지 |
| L2 | 조건부 권고 | 의도된 운전영역의 독립 실험 검증, 측정불확도 예산, 모델 discrepancy 또는 residual envelope, robust/chance 제약 평가가 있음 | 해당 영역 안에서 조건부 setpoint 후보 제공 |
| L3 | 운전 의사결정용 | 운전영역을 대표하는 독립 검증, traceable measurement, 수치·입력·모델 형식 불확도, 위험 검토, 지속적 실측 피드백 및 변경관리 | 승인된 COU 안에서 운영 의사결정에 사용 가능 |

참고용 대응은 L0가 NASA 0~1/PCMM 0에 가깝고, L1은 NASA 2/PCMM 1, L2는 NASA 3/PCMM 2, L3는 NASA 4/PCMM 3에 가까울 수 있다. 그러나 이는 **공식 등급 변환이 아니며**, ASME V&V 40의 위험에 따라 요구수준을 높이거나 낮춰야 한다. 서로 다른 평가 요소를 단순 평균해 레벨을 올리면 안 된다. [R20][R23][R25]

### 6.5 현재 엔진의 잠정 위치

프로젝트 brief에 기재된 현황을 이 자체 표시 체계에 대입하면 다음이 타당하다.

- 공개 온도 제어 데이터와 gypsum sorption 표에 대한 비교가 있는 물리 모듈: **L1 비교용 후보**. 다만 독립 실험 정확도가 아직 승인되지 않았으므로 L2 이상으로 표시하지 않는다.
- arbitrary 3-D pipe network, closely spaced elbows, variable fluid properties, arbitrary surface topology, reaction heat, time-varying supply 등 미해결 항목: **L0 탐색용** 또는 “검증범위 밖”.
- 공통 엔진 전체: 하나의 L2/L3 점수를 부여할 근거가 없다. 모듈·재료·기하·운전모드별로 별도 평가해야 한다.

현재의 65/100은 내부 기능 성숙도 점수다. NASA-STD-7009B의 factor level, PCMM, ASME V&V 40 risk-based credibility와 수학적으로 대응하지 않는다.

---

## 7. (e) 엔지니어가 실제로 봐야 할 결과와 오해 방지

### 7.1 결과 화면에 필요한 최소 정보

NASA-HDBK-7009B의 결과 placard 개념, ASME V&V 20의 검증점·검증불확도, VDA·ISO의 측정 프로세스 관리를 조합하면 다음을 한 화면에서 보여주는 것이 실용적이다. [R18][R10][R23][R24]

| 표시 항목 | 예시 | 반드시 밝혀야 할 것 |
|---|---|---|
| 의도된 사용 | porous drying, material A, thickness range | 공정·재료·기하·운전모드 |
| setpoint | heater power, duration | 단위, 허용 범위, 제약 |
| 예측 결과 | \(T_{\mathrm{peak}}\), \(T_{\mathrm{end}}\), \(X_{\mathrm{res}}\) | 단위, 수분 기준, 측정 또는 계산 정의 |
| 결과 범위 | P05/P50/P95 또는 interval min/max | 확률분포 기반인지, 구간 기반인지, model discrepancy 포함 여부 |
| 제약 만족 | joint pass probability 또는 worst-case pass | 주변확률이 아니라 공동 제약인지 |
| 불확실성 원인 | material property 42%, inlet humidity 27% 등 | 실제 민감도·분산 기여도 계산에서 나온 수치인지 |
| 검증영역 | within / near edge / extrapolation | 검증 데이터가 실제로 덮는 물성·기하·경계조건 |
| 검증 증거 | dataset, experiment ID, measurement uncertainty | calibration과 validation 데이터의 분리 여부 |
| 수치 검증 | solver, tolerance, time step, convergence | 수치 오차가 입력·모델 형식 오차와 분리됐는지 |
| 권고 상태 | recommend / conditional / withhold | 어떤 규칙으로 이 상태가 결정됐는지 |
| 재현 정보 | model version, FMU hash, parameter set, seed, UQ method | 같은 입력·모델로 결과를 재현할 수 있는지 |

### 7.2 결과 범위의 종류를 섞지 않는다

같은 “95% range”라도 의미가 다르다.

1. **확률적 출력구간**: 입력 변동의 확률분포를 전파한 출력 분위수. 예: P05/P50/P95.
2. **측정 coverage interval**: GUM 방식의 측정불확도 범위. \(k\)와 coverage probability를 명시.
3. **강건 최악값 구간**: 입력 허용집합 전체에서 계산한 min/max.
4. **p-box 범위**: 가능한 분포 집합이 만드는 CDF band.
5. **모델 discrepancy 범위**: 검증 잔차에서 추정한 모델 형식 오차의 범위.
6. **수치 오차 범위**: solver·시간간격·근사해법에서 비롯한 수치 불확도.

입력 파라미터만 Monte Carlo로 전파했다면 결과 카드에는 “입력·경계조건 전파 범위, 모델 형식 오차 및 독립 검증은 미포함”이라고 적어야 한다. 이를 “실제 공정 결과의 95% 예측 보증”으로 표현하면 안 된다. [R01][R02][R18][R28]

### 7.3 지배적인 불확실성 원인

독립 입력에서 Sobol total-effect index는 다음처럼 쓸 수 있다.

\[
S_{T_i}
=
1-
\frac{\mathbb E[\operatorname{Var}(Y\mid X_{\sim i})]}
{\operatorname{Var}(Y)}
\]

- \(S_{T_i}\): 입력 \(X_i\)의 total-effect sensitivity index, 무차원.
- \(X_{\sim i}\): \(X_i\)를 제외한 나머지 입력.
- \(Y\): 출력량.

단, 고전적 Sobol 분해는 입력 독립성 가정에 민감하다. 입력이 상관돼 있으면 상관을 반영한 민감도 방법을 사용하거나, 결과 카드에 “상관 입력으로 인해 개별 변수 기여도를 분리하기 어려움”이라고 표시한다. 민감도 순위와 불확실성 기여도는 다르다. 민감도가 높더라도 입력의 실제 변동폭이 작으면 출력분산 기여도는 작을 수 있다. [R31][R34]

### 7.4 검증 데이터에서 얼마나 떨어져 있는가

표준에서 모든 물리 모델에 적용할 공통 “validation distance” 수식이나 임계값은 not found. 다만 ASME V&V 20은 검증점에서의 정확도를 다루고, NASA와 FDA는 적용영역·의도된 사용·검증 데이터의 관련성을 평가하도록 한다. [R18][R23][R24][R30]

공통 엔진에서는 다음과 같은 **제안 지표**를 둘 수 있다.

\[
d_{\mathrm{val}}(\mathbf{x})
=
\min_{\mathbf{x}_i\in D_{\mathrm{val}}}
\sqrt{
\sum_k
\left(
\frac{x_k-x_{ik}}{s_k}
\right)^2
}
\]

- \(\mathbf{x}\): 제안 setpoint의 물성·기하·경계조건 벡터.
- \(\mathbf{x}_i\): 독립 검증 실험 조건.
- \(s_k\): 변수 \(k\)의 사전 정의된 scale(예: 검증 범위 폭 또는 공학적 기준 폭).
- \(d_{\mathrm{val}}\): 무차원 최근접 검증조건 거리.

이 값은 표준 지표가 아니라 화면용 보조 지표다. 고차원 공간에서는 최근접 거리 하나가 적용가능성을 보장하지 않는다. 따라서 다음 상태도 같이 표시한다.

- **검증범위 안**: 각 주요 입력이 검증 범위 안이고, 시험된 조합과 유사한 조건.
- **검증범위 가장자리**: 검증 데이터의 경계에 가깝거나 일부 변수의 범위 끝에 있음.
- **조합 외삽**: 각 변수의 개별 min/max 안에 있어도 검증되지 않은 조합임.
- **외삽**: 하나 이상의 핵심 입력이 검증 데이터 범위를 벗어남.
- **구조적 미지원**: 임의 3-D 배관, 상호작용 엘보, 반응열 등 모델 구조 자체가 검증되지 않음.

### 7.5 실제로 자주 생기는 오해

| 오해 | 왜 잘못인가 | 방지 방법 |
|---|---|---|
| “95% interval이므로 실제 공정도 95% 확률로 목표를 만족한다.” | 입력분포 전파의 coverage와 실제 공정 성공확률은 다르다. 모델 discrepancy·공정 변동·검증영역이 빠질 수 있다. [R01][R02][R30] | 범위의 의미와 포함된 불확실성 종류를 명시한다. |
| “k=2면 언제나 95%다.” | 분포와 자유도에 따라 coverage가 달라진다. [R01][R02] | 분포를 확인하고 비정규이면 Monte Carlo 분위수를 쓴다. |
| “100회 표본에서 최솟값과 최댓값을 찾았으니 worst case다.” | 유한 표본의 극값은 입력집합 전체의 극값을 보장하지 않는다. [R34] | worst-case optimizer 또는 보증된 interval 방법을 별도 사용한다. |
| “실험 데이터에 잘 맞췄으니 validation을 통과했다.” | calibration 데이터는 파라미터 보정에 사용됐으므로 독립 검증이 아니다. [R30][R39] | 실험 run·조건·배치를 분리한 holdout validation을 둔다. |
| “검증점 한 곳에서 일치했으니 전체 운전영역에서 정확하다.” | ASME V&V 20의 범위는 지정 검증점이다. 보간·외삽은 별도 판단이다. [R18] | 검증영역과 제안점의 거리를 함께 표시한다. |
| “solver가 수렴했으니 물리 모델이 맞다.” | 수치해석 수렴은 수학적 방정식을 풀었다는 증거이지 실제 공정을 재현했다는 증거가 아니다. [R18][R28] | verification과 validation을 분리한다. |
| “민감도 순위가 높은 변수가 곧 불확실성의 주원인이다.” | 민감도는 입력 변화에 대한 반응이고, 불확실성 기여도는 입력의 실제 분산도 반영한다. [R31][R34] | sensitivity와 variance contribution을 따로 표시한다. |
| “실패한 solver 표본은 통계에서 빼면 된다.” | 실패가 특정 불확실 입력 영역에 집중되면 출력분포가 편향된다. | solver failure를 별도 결과로 기록하고, 원인 미확정이면 권고 보류. |
| “PCMM 3 또는 NASA 4면 정확도 100%다.” | maturity/credibility는 증거·사용 맥락의 수준이지 정확도 퍼센트가 아니다. [R23][R25] | 평가 요소별 근거와 COU를 표시한다. |
| “BMA가 모든 모델 오류를 평균해 없앤다.” | 후보 모델 집합이 불완전하거나 모든 모델이 같은 편향을 가지면 오차가 남는다. [R42] | 모델 대안, prior, posterior weight, 공통 누락 물리를 공개한다. |

---

## 8. 공통 엔진에 권장하는 최소 구현

### 8.1 최소 단계

**1단계 — COU와 물리 모델 프로파일을 고정**

각 모델별로 공정, 재료, 기하 유형, 경계조건, 운전모드, 출력량, 제약, 사용 목적을 정의한다. “건조 모델” 하나가 아니라 재료·두께·습도·유량·온도 범위까지 포함한 적용영역을 둔다. ASME V&V 40과 NASA-STD-7009B의 의도된 사용 관점을 따른다. [R20][R23]

**2단계 — 입력·측정 불확실성 레지스트리**

각 입력에 대해 다음을 저장한다.

- 단위와 기준(예: 수분 wet basis/dry basis).
- nominal, 하한, 상한.
- 확률분포가 있으면 근거 데이터와 분포 모수.
- 표준불확도 또는 측정불확도.
- 다른 입력과의 상관.
- 측정 장비·교정·날짜·배치.
- aleatory인지 epistemic인지.
- 시간 의존 입력이면 시간 상관 또는 profile 계수.

측정 데이터의 추적성과 불확도는 ISO/IEC 17025, VDA 5, ASTM E2655, VDI 2048을 참고한다. [R05][R10][R12][R14]

**3단계 — 수치 검증을 별도 수행**

각 물리 프로파일에 대해 solver·tolerance·시간 간격을 바꾼 계산을 수행한다. 보존식 잔차, solver 실패, 초기화 민감도, state restore의 재현성을 기록한다. CFD의 mesh GCI 계수를 그대로 DAE 시간적분에 적용하지 않는다. NIST IR 8298의 격자 수렴 예시는 CFD 공간 이산화에 대한 예시이며, DAE에는 시간 간격·적분 오차·solver tolerance에 맞는 검증을 설계해야 한다. [R28][R38]

**4단계 — UQ 방법 선택 규칙**

| 조건 | 기본 방법 |
|---|---|
| 측정분포가 있고 출력이 비선형 | Monte Carlo 또는 LHS |
| 입력 차원이 낮고 한 운전모드에서 응답이 매끄러움 | PCE 또는 surrogate + 원 solver 검증 |
| 분포를 정당화할 수 없고 범위만 있음 | interval |
| 분포 모수 자체가 불확실 | p-box/IVP/SOP 또는 보수적 envelope |
| 여러 물리식·closure 후보가 있음 | 모델별 결과 envelope, 데이터가 충분하면 BMA |
| 희귀 실패확률이 중요 | reliability method/importance sampling/Wilks 등 목적에 맞는 방법, 독립 검증 포함 |

**5단계 — setpoint 후보 탐색**

- aleatory distribution이 신뢰 가능하면 chance constraint.
- 물성·모델 형식이 interval이면 robust constraint.
- 혼합이면 p-box/분포강건 chance constraint.
- 최종 후보는 원 solver로 재실행.
- 후보가 robust 기준을 통과하지 못하면 보류.

**6단계 — 검증 증거와 discrepancy 관리**

- calibration과 validation 데이터 분리.
- 독립 실험에서 출력별 잔차와 측정불확도 저장.
- 검증영역과 외삽 영역 분리.
- 데이터가 충분해지면 residual envelope 또는 GP discrepancy.
- 모델 대안이 여러 개면 model evidence와 모델별 편향을 함께 기록.

**7단계 — 결과 placard와 maturity 표시**

결과마다 range basis, dominant uncertainty, validation distance, solver diagnostics, model version, evidence level을 표시한다. NASA-HDBK-7009B의 placard 방식과 ASME VVUQ 50.1의 model life-cycle 관점을 참고한다. [R21][R24]

### 8.2 현재 공통 엔진의 기능별 우선순위

| 현재 검증 범위·미해결 항목 | 최소 다음 조치 | 권고 표시 |
|---|---|---|
| Vacuum pump-down | 압력 측정·펌프 곡선의 불확도, 유동 regime 경계, 독립 pump-down test | 검증된 regime 안에서만 범위 제공 |
| Solid heat treatment | 열전대 교정·위치 불확도, 재료 물성 분포, contact resistance, 독립 온도 이력 | 조건부 결과; 다중 열원·실제 설비 경계는 별도 검증 |
| Porous drying | 초기 수분, 재료별 확산·흡착 물성, inlet humidity, 두께·비대칭 경계, 독립 잔류수분 측정 | 측정 basis와 검증범위를 함께 표시 |
| Recirculating heating/drying loop | 유량·압력손실 계측, 물성 변화, 3-D 배관·엘보 상호작용 시험 | 현재 지원 기하에 한정. 임의 3-D 배관은 보류 |
| Surface reaction/adsorption | 반응속도·확산계수의 독립 측정, reaction heat, 비균일 표면 검증 | uniform surface / constant-section blind channel에 한정 |
| Inlet humidity | 시간 변화 경계조건의 공동분포와 실측 프로파일 확보 | 두 선언 경계 사이 결과와 연속 범위 보증을 구분 |
| CAD topology/face roles | CAD 분류 대안과 모델 선택 불확실성, geometry test set | 미지원 토폴로지는 자동 setpoint 제안 금지 |

### 8.3 실험 데이터가 적을 때의 권고

현재 공개 데이터가 1,202점의 온도 제어 실험 키트와 37점의 gypsum sorption table이라는 점은 좋은 출발점이다. 하지만 점 개수만으로 실험 독립성·운전영역·측정불확도·실제 설비 재현성이 입증되는 것은 아니다.

우선순위는 다음과 같다.

1. 데이터 포인트 수보다 **독립 실험 run 수, 운전조건의 범위, 반복 측정 수, 측정불확도**를 기록한다.
2. 보정에 사용한 조건과 검증에 남겨둔 조건을 분리한다.
3. 검증 실험은 평균적인 조건뿐 아니라 목표 제약에 가까운 조건과 운전영역의 가장자리를 포함한다.
4. 단위 공정의 검증과 연결된 multi-physics 시스템 수준 검증을 따로 수행한다.
5. 실측 피드백을 통해 예측 잔차와 센서 안정성을 계속 갱신한다. ASTM E2554의 control-chart 기반 불확도 추정은 측정 프로세스의 장기 안정성 관리에 참고할 수 있다. [R16][R18][R19][R30]

현재 단계에서 물리 파라미터의 보편적인 숫자 범위는 not found. 열전도도(W/(m·K)), 비열(J/(kg·K)), 확산계수(m²/s), 표면 전달계수(m/s), 접촉 열저항(K/W) 등은 재료·온도·압력·기하·공정별로 달라진다. 이 보고서는 특정 재료나 공정을 지정하지 않았으므로 그 값을 추정하지 않는다.

---

## 9. 이 관점에서의 최종 권고

1. **모델별 COU와 검증영역을 먼저 데이터 구조로 만든다.** 공통 엔진 전체에 하나의 credibility score를 붙이지 않는다.
2. **입력·측정 불확실성 레지스트리를 공통 엔진의 핵심 객체로 둔다.** 분포, interval, 상관, 단위, 출처, 측정일을 모델 실행과 함께 저장한다.
3. **기본 UQ는 LHS/Monte Carlo로 시작한다.** 50~100회는 screening 또는 평균·표준편차의 예비 추정일 수 있지만, 희귀 실패확률이나 전체 예측분포의 충분한 추정으로 표현하지 않는다.
4. **PCE는 운전모드별로 제한 적용한다.** 한 모드에서 매끄럽고 저차원인 모델만 후보로 삼고, 원 solver로 surrogate 오차를 확인한다.
5. **분포가 불명확하면 interval/p-box를 사용한다.** 분포를 임의로 정규화하지 않는다.
6. **robust/chance constraint의 통과 여부를 setpoint 승인 규칙으로 만든다.** 후보가 없으면 “제안 보류”라고 표시한다.
7. **모델 형식 오차를 입력 파라미터 불확실성에 숨기지 않는다.** 독립 검증 residual을 별도 관리하고, 데이터가 충분해진 뒤 KOH discrepancy 또는 모델 ensemble을 도입한다.
8. **NASA/PCMM/ASME를 단일 점수로 평균하지 않는다.** 사용 목적과 위험에 따라 사용자용 L0~L3를 표시하고, 가장 약한 핵심 증거가 승인 수준을 제한하게 한다.
9. **결과 화면에는 결과 범위, 지배적 불확실성, 검증영역 거리, 근거와 제한을 함께 표시한다.**
10. **현재 엔진은 L1 비교용과 L0 탐색용을 구분한다.** 독립 실험 정확도가 승인되기 전에는 L2 조건부 권고 또는 L3 운전 의사결정용으로 표시하지 않는다.

---

## 10. 참고문헌·표준·벤더 문서

아래의 [Rxx]는 본문 인용 번호다. 표준은 발행기관·판·연도·관련 절을 기재했고, 논문은 저자·연도·학술지와 DOI를 기재했다. 접근 가능한 공식 URL을 우선했다.

### 측정불확도·ISO·VDA·VDI·ASTM

**[R01]** JCGM, 2008, *Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM)*, JCGM 100:2008, BIPM.
https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf

**[R02]** JCGM, 2008, *Evaluation of measurement data — Supplement 1 to the GUM — Propagation of distributions using a Monte Carlo method*, JCGM 101:2008, BIPM.
https://www.bipm.org/documents/20126/2071204/JCGM_101_2008_E.pdf

**[R03]** JCGM, 2011, *Evaluation of measurement data — Supplement 2 to the GUM — Extension to any number of output quantities*, JCGM 102:2011, BIPM.
https://www.bipm.org/documents/20126/2071204/JCGM_102_2011_E.pdf

**[R04]** BIPM/JCGM, JCGM publications catalogue. Includes the GUM suite and later guidance on nonlinear measurement models.
https://www.bipm.org/en/committees/jc/jcgm/publications

**[R05]** ISO/IEC 17025:2017, *General requirements for the competence of testing and calibration laboratories*, especially clauses 6.5 and 7.6.
https://www.iso.org/standard/66912.html

**[R06]** ISO 5725-2:2025, *Accuracy (trueness and precision) of measurement methods and results — Part 2: Basic method for the determination of repeatability and reproducibility of a standard measurement method*.
https://www.iso.org/standard/90054.html

**[R07]** ISO 14253-1:2017, *Geometrical product specifications (GPS) — Inspection by measurement of workpieces and measuring equipment — Part 1: Decision rules for verifying conformity or nonconformity with specifications*.
https://www.iso.org/standard/70137.html

**[R08]** ISO 22514-2:2026, *Statistical methods in process management — Capability and performance — Part 2: Process capability and performance of time-dependent process models*.
https://www.iso.org/standard/88883.html

**[R09]** ISO 22514-7:2026, *Statistical methods in process management — Capability and performance — Part 7: Capability of measurement processes*.
https://www.iso.org/standard/89276.html

**[R10]** VDA QMC, 2021, *Volume 5 Measurement and Inspection Processes: Capability, Planning and Management*, 3rd revised edition, July 2021; and *Volume 5 Practical Guide*, 1st edition, April 2022.
https://webshop.vda.de/QMC/en/publications?pagenumber=14&viewmode=grid

**[R11]** VDA QMC, 2024, *Volume 5.3 Capability of Optical Sensors and Image Processing Systems*, 1st edition, December 2024.
https://webshop.vda.de/QMC/en/publications?pagenumber=14&viewmode=grid

**[R12]** VDI 2048 Blatt 1, 2017-09, *Control and quality improvement of process data and their uncertainties by means of correction calculation for operation and acceptance tests*.
https://www.vdi.de/en/home/vdi-standards/details/vdi-2048-blatt-1-control-and-quality-improvement-of-process-data-and-their-uncertainties-by-means-of-correction-calculation-for-operation-and-acceptance-tests

**[R13]** VDI 2048 Blatt 2, 2018-06, *Control and quality improvement of process data and their uncertainties by means of correction calculation for operation and acceptance tests — Examples, especially retrofit measures*.
https://www.vdi.de/en/home/vdi-standards/details/vdi-2048-blatt-2-control-and-quality-improvement-of-process-data-and-their-uncertainties-by-means-of-correction-calculation-for-operation-and-acceptance-tests-examples-especially-retrofit-measures

**[R14]** ASTM E2655-14(2020), *Standard Guide for Reporting Uncertainty of Test Results and Use of the Term Measurement Uncertainty in ASTM Test Methods*.
https://store.astm.org/e2655-14r20.html

**[R15]** ASTM E691-23, *Standard Practice for Conducting an Interlaboratory Study to Determine the Precision of a Test Method*.
https://store.astm.org/e0691-23.html

**[R16]** ASTM E2554-18(2024)e1, *Standard Practice for Estimating and Monitoring the Uncertainty of Test Results Using Control Chart Techniques*.
https://store.astm.org/e2554-18r24e01.html

### ASME·NASA·Sandia·SEMI·SAE

**[R17]** ASME PTC 19.1-2018 (R2024), *Test Uncertainty*.
https://www.asme.org/codes-standards/find-codes-standards/test-uncertainty

**[R18]** ASME V&V 20-2009 (R2021), *Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer*. The scope explicitly concerns specified validation variables at specified validation points.
https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer

**[R19]** ASME VVUQ 20.1-2024, *Multivariate Metric for Validation*. Listed in the ASME VVUQ standards portfolio.
https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty

**[R20]** ASME V&V 40-2018, *Assessing Credibility of Computational Modeling through Verification and Validation: Application to Medical Devices*.
https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty

**[R21]** ASME VVUQ 50.1-2025, *Guide to a Model Life Cycle Approach that Incorporates Verification, Validation, and Uncertainty Quantification*.
https://www.asme.org/codes-standards/vvuq-standards

**[R22]** ASME VVUQ 60.1-2025, *Considerations and Questionnaire for Selecting Computational Physics Simulation Software: An ASME Guideline*.
https://www.asme.org/codes-standards/find-codes-standards/vvuq-60-1-considerations-and-questionnaire-for-selecting-computational-physics-simulation-software-an-asme-guideline

**[R23]** NASA, 2024, *NASA-STD-7009B: Standard for Models and Simulations*.
https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

**[R24]** NASA, 2026, *NASA-HDBK-7009B*, public handbook draft/implementation guidance for model and simulation credibility and result reporting.
https://standards.nasa.gov/system/files/tmp/NASA-HDBK-7009B_Final%2002-03-2026.pdf

**[R25]** W. L. Oberkampf, M. Pilch, and T. G. Trucano, 2007, *Predictive Capability Maturity Model for Computational Modeling and Simulation*, Sandia National Laboratories, SAND2007-5948.
https://www.osti.gov/servlets/purl/1480395

**[R26]** SEMI E10-0422, *Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization*, current SEMI E10 revision.
https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

**[R27]** SAE International, 2026-03-01, *AIR6276: Use of Models and Tools for Aircraft Systems Development — A Strategy for Development Assurance Aspects with Examples*, Information Report.
https://saemobilus.sae.org/standards/air6276-use-models-tools-aircraft-systems-development-a-strategy-development-assurance-aspects-examples

### 산업 보고서·규제 가이드·벤더 문서

**[R28]** DongHun Yeo, 2020, *Industrial Verification and Validation Procedures for CFD Applications*, NISTIR 8298, National Institute of Standards and Technology.
https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8298.pdf

**[R29]** International Atomic Energy Agency, 2024, *Advancing the State of the Practice in Uncertainty and Sensitivity Methodologies for Severe Accident Analysis in Water Cooled Reactors of CANDU Types*, IAEA-TECDOC-2058.
https://www.iaea.org/publications/15580/advancing-the-state-of-the-practice-in-uncertainty-and-sensitivity-methodologies-for-severe-accident-analysis-in-water-cooled-reactors-of-candu-types

**[R30]** U.S. Food and Drug Administration, 2023, *Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*.
https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions

**[R31]** COMSOL, *Uncertainty Quantification Module* product and feature documentation.
https://www.comsol.com/uncertainty-quantification-module

**[R32]** Ansys, 2025 R1, *DesignXplorer User's Guide*.
https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/pdf/DesignXplorer_Users_Guide.pdf

**[R33]** Ansys, 2025 R1, *optiSLang User's Guide*.
https://ansyshelp.ansys.com/public/Views/Secured/corp/v251/en/pdf/optiSLang_Users_Guide.pdf

**[R34]** Sandia National Laboratories, *Dakota User's Manual — Uncertainty Quantification, Sampling, Polynomial Chaos, Reliability, Interval and Mixed Aleatory/Epistemic Methods*.
https://snl-dakota.github.io/docs/latest_release/users/usingdakota/studytypes/uq.html

**[R35]** Sandia National Laboratories, *Dakota User's Manual — Bayesian Calibration, Model Discrepancy and Model Evidence*.
https://snl-dakota.github.io/docs/latest_release/users/usingdakota/studytypes/calibration.html

**[R36]** Modelica Association, *Functional Mock-up Interface (FMI) 3.0.2 Specification*.
https://fmi-standard.org/docs/3.0.2/

**[R37]** OpenModelica, *OpenModelica User's Guide — FMI and FMU export*.
https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/fmitlm.html

**[R38]** OpenModelica, *OpenModelica User's Guide — Simulation and solver options*.
https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/solvers.html

### 논문·통계 방법의 원전

**[R39]** M. C. Kennedy and A. O’Hagan, 2001, “Bayesian calibration of computer models,” *Journal of the Royal Statistical Society: Series B*, 63(3), 425–464.
https://doi.org/10.1111/1467-9868.00294

**[R40]** V. Brynjarsdóttir and A. O’Hagan, 2014, “Learning about physical parameters: The importance of model discrepancy,” *Inverse Problems*, 30(11), 114007.
https://doi.org/10.1088/0266-5611/30/11/114007

**[R41]** R. Tuo and C. F. J. Wu, 2015, “Efficient calibration for imperfect computer models,” *The Annals of Statistics*, 43(6), 2331–2352.
https://doi.org/10.1214/15-AOS1314

**[R42]** J. A. Hoeting, D. Madigan, A. E. Raftery, and C. T. Volinsky, 1999, “Bayesian Model Averaging: A Tutorial,” *Statistical Science*, 14(4), 382–417.
https://doi.org/10.1214/ss/1009212519

**[R43]** S. S. Wilks, 1941, “Determination of Sample Sizes for Setting Tolerance Limits,” *The Annals of Mathematical Statistics*, 12(1), 91–96.
https://doi.org/10.1214/aoms/1177731788

**[R44]** M. D. McKay, R. J. Beckman, and W. J. Conover, 1979, “A Comparison of Three Methods for Selecting Values of Input Variables in the Analysis of Output from a Computer Code,” *Technometrics*, 21(2), 239–245.
https://doi.org/10.1080/00401706.1979.10489755

---

## 11. 이 관점이 우리 사례에서 바꾸는 것

| 우리 사례에 대한 변경·권고 | 근거 |
|---|---|
| 65/100을 정확도·신뢰도로 표시하지 않고, 모델·COU별 L0~L3 증거수준으로 분리 | NASA-STD-7009B, Sandia PCMM, ASME V&V 40 [R20][R23][R25] |
| 입력 물성·경계조건·측정값에 분포·구간·공분산·단위·출처를 붙이는 공통 uncertainty registry 도입 | GUM, ISO/IEC 17025, VDI 2048, VDA 5 [R01][R05][R10][R12] |
| 기본 전파는 LHS/Monte Carlo, 매끄러운 저차원 모드에만 PCE, 분포가 불명확하면 interval/p-box | JCGM 101, COMSOL, Ansys, Dakota [R02][R31][R32][R34] |
| stiff DAE의 표본 수를 고정하지 않고 실행시간·실패율·분위수 수렴을 계측 | JCGM 101, IAEA TECDOC-2058, Ansys DesignXplorer [R02][R29][R32] |
| heater power·시간 setpoint는 robust 또는 joint chance constraint로 승인하고, 후보가 없으면 제안 보류 | Ansys, Dakota, ASME V&V 40 [R20][R32][R34] |
| calibration 데이터와 독립 validation 데이터를 분리하고, 모델 형식 오차를 입력 UQ와 별도 표시 | ASME V&V 20, NIST IR 8298, FDA 2023 [R18][R28][R30] |
| 다중 출력 온도·수분의 공동 검증과 결과 범위 표시 도입 | JCGM 102, ASME VVUQ 20.1 [R03][R19] |
| 임의 3-D 배관, 엘보 상호작용, variable properties, reaction heat, time-varying supply는 검증 전까지 외삽·미지원 상태로 표시 | ASME V&V 20, NASA-HDBK-7009B, FDA 2023 [R18][R24][R30] |
| 결과 화면에 범위의 의미, 지배 불확실성, 검증거리, 모델 버전, caveat를 표시 | NASA-HDBK-7009B, VDA 5, ASTM E2554 [R10][R16][R24] |
| 실측 피드백을 센서 교정·반복성·공분산·잔차 관리와 연결 | ISO/IEC 17025, ISO 5725-2, VDI 2048, ASTM E2554 [R05][R06][R12][R16] |

