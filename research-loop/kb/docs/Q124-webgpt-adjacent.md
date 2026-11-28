---
id: Q124-webgpt-adjacent
question_id: Q124
domain: simulation-evaluation
source: webgpt-adjacent
title: 물류 시뮬레이션(디지털 트윈) 타당성 확인 — 현장이 받아들이는 오차
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q124 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q124 후속 연구 보고서 — 이웃 분야의 현실 검증, 위험 기반 신뢰성 및 시간에 따라 변하는 정책의 평가

조사일: 2026-11-29. 조사 범위: 2021–2026년의 연구와 공식 자료를 우선하고, 직접 연결되는 기존 방법을 비교 기준으로 사용. Deep Research 미사용.

## 0. 결론: 일반 검증 절차를 넘어, 무엇을 새로 검증할 것인가

기존 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q124/webgpt.md ; 열람 당시 blob SHA 22480af6311442cb4b30552f69cd4286ba45bfa3)는 VDI 3633, Sargent, 생산 현장 사례, KPI 사전, 동등성, 짝 비교, 공유 기준판 및 층화, 공장 데이터와 합성 벤치마크의 차이, Q124-V1 시험을 정리했다. 이 후속 보고서는 그것을 재작성하지 않고 다음의 보완 질문에 집중한다.

**결론: 현실의 절대 KPI가 맞는 모델, 미래 상태를 예측하는 모델, 행동의 효과를 맞히는 모델, 그리고 실제 운영을 위임할 수 있는 모델은 서로 다른 주장이다.** 교통 분야는 병목의 시공간 동역학과 조건별 실측 변동폭, 항공우주·의료기기는 결정 위험에 따른 신뢰성 증거, 제어 분야는 시차별 잔차와 입력 반응, OR은 입력 추정 불확실성과 정책 선택, ML은 다중 과제 및 분포 이동, 경제학은 개입의 인과효과, 자율주행은 희귀 사건의 가속 시험이라는 각기 다른 문제를 해결한다. 이 구분을 합쳐 TAKT의 목적별 합격 계약에 추가하는 것이 이 보고서의 제안이다. 근거: https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://www.fda.gov/media/154985/download ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://la.mathworks.com/help/ident/ug/what-is-residual-analysis.html ; https://doi.org/10.1287/opre.2022.2375 ; https://proceedings.mlr.press/v139/koh21a.html ; https://doi.org/10.1287/mnsc.2022.4583 ; https://www.nature.com/articles/s41467-024-49194-0 .

- 확립: 각각의 수학적 방법은 그 방법의 표본 추출, 모형, 식별, 시간 의존성 조건 아래에서만 보장을 준다. 모델 위험과 적용 목적에 따라 근거의 강도를 정해야 한다는 것은 FDA 2023 및 NASA 2024 공식 자료와 일치한다.
- 관행·사례: 교통 시뮬레이션의 대표일·변동폭 보정, 제어계의 잔차 검사, 의료 DES의 체류시간 임계치별 비교, RL의 과제별 성능 프로파일을 실제 사례와 도구에서 확인했다.
- 쟁점: 과제 균등 평균이나 절사 평균을 실제 경제 효과로 해석하는 것, 통계적으로 유의하지 않은 차이를 합격으로 해석하는 것, 과대표집 사건 빈도를 실제 빈도로 해석하는 것, 적응형 예측구간의 장기 coverage를 개별 위기 상황의 보장으로 해석하는 것은 이 보고서에서 불인정한다. 근거: https://doi.org/10.1177/00469580251335799 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1038/s41586-023-05732-2 ; https://jmlr.org/papers/v25/22-1218.html .
- not found: 2021–2026년의 이웃 분야 자료 중 자동차 인바운드 물류의 throughput, lead time, utilisation에 공통 적용되는 보편 오차율 또는 이들 방법을 동일 OEM의 실제 배차 정책 효과까지 검증한 자료. 특정 사업장에 대한 실제 배포 정확도와 실측 원자료 역시 not found.

### 0.1 프로젝트 전제 및 증거의 수준

내부 00-PROJECT-BRIEF.md(2026-11-28, 프로젝트의 잠정 요약)에는 30초 틱, Leipzig 24,780틱(206.5시간), 공장-허브-트럭 네트워크, 동일 시드 정책 비교, 배치 단위 소비 및 유한기간 비용 원장이 명시된다. 빈 복귀 제거 실험에는 정시율 개선과 총비용 방향 미확정이 함께 보고되었고, 종료시 열린 작지의 지각 원장 누락이 의심된다. 내부 01-FACTORY-SIM-BRIEF.md는 AMS의 고장별 평가에서 직접 정비와 경제적 판정 사이의 차이를 보고한다. 두 파일은 내부 배경이며 독립 외부 실측이 아니다. 공개 URL: not found. 공장명으로 모델링한 판이 실제 OEM과 계약하여 검증되었다고 가정하지 않는다.

기존 보고서의 KPI 사전과 허용오차 제안을 유지하되, 여기서 새로 선택하는 시간 구간, 위험 분류, 분석 임계치, 시험 번호는 모두 P(프로젝트 제안)이다. 문헌에서 직접 관측한 수치(B), 공식 방법론·정책 문서(A), 초록·사례·도구 문서(C)를 구별한다. 아래 계산 예시는 실측이 아니라 수식 검산이다. 외부 자료에서 확인한 사실에는 전체 URL을 기재한다.

## 1. (a) 결정 문제를 이웃 분야의 관점에서 다시 정의

### 1.1 의사결정 위험과 정보의 계약

FDA, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions (최종 가이던스, 2023-11, A)는 모델을 이용하는 질문, context of use(COU), 의사결정에 미치는 모델 영향과 잘못된 결정의 결과를 함께 고려한다. 검증 증거를 생성하기 전 충분성을 검토하고 생성 후 다시 평가하며, 부족하면 모델 영향도 또는 적용 범위를 줄이는 선택지도 제시한다. 의료의 물리·기전 모델에 관한 비구속적 가이던스이며 독립 AI 모델 일반을 대상으로 하지 않는다. ASME V&V 40-2018의 공개 설명은 목적별 신뢰성 판단 틀이지 수치적 신뢰성 계산법이 아님을 명시한다. 출처: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-of-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/media/154985/download (Step 1–9, §VI.A 및 D, PDF 인쇄쪽 11, 17, 33–34 관련 부분) ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices .

NASA-STD-7009B(2024-03-05, A)는 개정된 모델·시뮬레이션 수명주기와 프로젝트가 정의하고 권한자가 승인하는 합격기준을 명시한다. 2026-02-03 NASA-HDBK-7009B는 그 실행을 위한 가이드로 공개되었다. 이는 VDI 3633의 물류·생산 V&V에 추가할 수 있는 절차적 관점이며 NASA 규격이 TAKT에 법적으로 적용된다는 뜻은 아니다. 표준 및 핸드북 공식 페이지에서 범위, 버전과 공개 접근 여부를 확인했으며 전문 전체 조항의 검토는 not found. 출처: https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 ; VDI 배경 https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation .

| COU (P) | 결정과 측정량 | 결정 당시 사용 가능 정보 | 잘못되었을 때 결과 및 요구 증거 |
|---|---|---|---|
| 게임/교육 | 작업 흐름 재현, 난이도, 학습 | 판 설정 및 가상 정보 | 실제 정확도를 주장하지 않음; 로직 검증 |
| 계획 지원 | 차량 수·도크 수 후보의 206.5시간 처리량/시간/이용률 예측 | 수요계획 발행 버전, 가동 계획, 당시 재고 및 차량 상태 | 과소 투자/과잉 투자; 독립 현장 기간의 예측과 자원 병목 검증 |
| 배차 추천 | 다음 행동으로 비용 절감, 납기/결품 보호 | 당시 알려진 주문, 가용 트럭, 잔여 휴식, 도크, 관측 재고 | 조립 중단·위법 운행; 행동 효과·제약 검증 및 현장 승인 |
| 자동 운영 | 행동 집행, 다음 시점 상태 반영 | 동일 as-of 정보 및 실제 집행 피드백 | 실물 흐름 변경; 범위 제한, 중지 규칙, 독립 개입 근거, 운영자 권한 |
| AMS 조치 추천 | 감지 이후 고장 제거 및 경제효과 | 그 순간 관측 센서와 작업 승인 상태, 고장 정답 제외 | 잘못된 정비·정상 설비 정지; 원인별 정확도·해소·비용과 희귀 사건의 위험 |

이 표의 위험 등급과 승인 범위는 P이며 FDA의 COU 및 risk 개념에서 유도한 프로젝트 설계다. 수치 위험등급, 법적 승인 요건은 not found. 실제 현장 운영 허가를 받은 것으로 해석하지 않는다.

### 1.2 결정 민감도를 이용한 오차 예산

모형 M의 예측값을 $\hat y=M(a,I_t)$, 실제 대응량을 $y$라 하자. $a$는 선택된 행동, $I_t$는 그 시점의 가용 정보, $t$는 시간이다. 정책의 비용 추정치 $\hat C_A,\hat C_B$ 및 불일치 $\epsilon_A=C_A-\hat C_A,\epsilon_B=C_B-\hat C_B$를 정의하면 다음은 항등식이다(P).

$$
\Delta C_{\rm real}=C_A-C_B
=\widehat{\Delta C}+\epsilon_A-\epsilon_B,\qquad
\widehat{\Delta C}=\hat C_A-\hat C_B.
$$

모든 비용 단위는 같은 기간의 장부 화폐단위이고 양수는 B가 절감한다. 검증으로 각 절대 불일치 상한 $b_A,b_B$를 **동시에** 지지할 수 있고, 동일 적용 영역이라면

$$
|\Delta C_{\rm real}-\widehat{\Delta C}|\le b_A+b_B.
$$

따라서 최소 의미 절감액 $\delta_C\ge0$을 넘어 우월성을 인정하는 충분조건은 $\widehat{\Delta C}>b_A+b_B+\delta_C$이다. 표본 평균의 CI가 아니라 효과 예측의 오류까지 포함할 때의 보수적 경계다. B의 현실 자료가 없는 상황에서는 $b_B$ 자체가 not found이고, A의 오차를 B에 복사하면 안 된다. 공동 추정이 가능하면 $\epsilon_A-\epsilon_B$의 직접 오차 분포가 더 유용하다. 이 수식과 정책 판단은 본 보고서의 유도이며 규격 공식이 아니다. 위험에 비례한 적합성의 근거: https://www.fda.gov/media/154985/download .

예시(P): 예측 절감 3%, 서로 다른 두 정책의 각각 실제 비용 불일치 상한이 같은 기준 비용의 5%라면 순위 오차 상한은 10%로서 우월성을 보증하지 못한다. ±5%를 통과했다고 3% 정책 개선을 입증하지 못하는 이유다. 실제 정책 차이 오차 상한의 TAKT 측정값: not found.

## 2. (b) 표준 방법과 2021–2026 진전: 교통·의료·항공

### 2.1 교통 분야의 시간별 변동폭: 일정 퍼센트가 아닌 물리적 병목

미국 FHWA, Traffic Analysis Toolbox Volume III, 2019 Update, Chapter 5 (A, 비교용 선행 자료)는 교통 조건별 실제 대표일과 관측 변동폭을 이용하고 시간별 통행시간 또는 속도와 병목 동역학을 함께 보정한다. 여러 다른 날의 평균을 합성한 날은 혼잡 발생·해소의 물리적 맥락을 평탄화할 수 있으므로 실제 대표일을 고르는 방식이다. 이 자료는 보정 가이드이지 자동차 공장의 독립 검증 기준이 아니다. 15분 시간 프로파일을 예시한다. 출처: https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

FHWA §5의 네 조건을 TAKT에 옮기기 위한 수식(기호만 재정리): 관측 교통 조건 h 내에 독립적인 대표일 후보 $i=1,\dots,n_h$가 있고 대표일 r의 시간별 실측을 $c_r(t)$, 나머지 날을 $c_i(t)$, 같은 조건의 시뮬레이션을 $s_r(t)$, 관측 표준편차를 $\sigma_h(t)$라 한다. $t=1,\dots,T$는 시간 bin index, 모든 값의 단위는 동일 KPI 단위(예: 분 또는 차량/시간). 

$$
B_k(t)=[c_r(t)-k\sigma_h(t),\ c_r(t)+k\sigma_h(t)],
$$

$$
D_h=\frac{1}{(n_h-1)T}\sum_{i\ne r}\sum_{t=1}^T|c_r(t)-c_i(t)|,\qquad
A_h=\frac1T\sum_t|s_r(t)-c_r(t)|,\qquad
S_h=\left|\frac1T\sum_t(s_r(t)-c_r(t))\right|.
$$

| FHWA 보정 조건 | 수치와 분모(원문) | TAKT에 전이할 후보 |
|---|---|---|
| I | 약 95%의 시간별 모델 값이 $B_{1.96}$ 내부; T<20이면 1개 이탈 허용 | 교대/시간별 처리량과 운송 리드타임, 결품·큐 프로파일의 큰 이탈 |
| II | 시간별 값 중 2/3 및 두 중요 시간 구간이 $B_1$ 내부 | 병목 시작과 해소, 가장 혼잡한 시각 |
| III | $A_h\le D_h$ | 대표 기간과 모델의 평균 절대 차이가 유사 실측 기간 간 차이보다 작음 |
| IV | $S_h\le D_h/3$ | 양·음 오차 상쇄 후에도 체계적 편향 제한 |

출처(각 수치): https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm (식 8–14 및 Criteria I–IV). 해당 표의 95%는 통계 추론의 신뢰수준이나 새 기간 예측구간의 보장과 같지 않다. 표준편차 1.96배도 정규분포가 아닌 경우 정확히 95%라는 분포 보장을 하지 않는다. FHWA는 특정 보정 과정에서 조건별 한 실행을 사용한다. TAKT에서 시드 간 변동이 작다는 전제가 확인되지 않았으므로 반복 횟수나 단일 실행 기준은 전이하지 않는다.

P: 15분과 교대 단위 프로파일 두 개를 비교하되, 실제 이벤트 해상도와 데이터 독립성에 따라 변경한다. 30초 틱은 내부 시간 해상도일 뿐 24,780개 독립 실측이 아니다. 기간 구분은 수요·도크·공급차질 같은 관측 가능한 외생 조건으로 정하고, 대표일 및 $D_h,\sigma_h$는 CAL에서 계산하고 HOLD에 대해 동결한다. 정상/피크/공급장애 간 평균으로 위기를 희석하지 않는다. HOLD에 동일 대표일을 재사용하지 않고 별도 실측 기간의 변동 재현성과 조건부 예측을 추가 검증한다. $n_h<2$면 $D_h$ 추정 불가, $\sigma_h=0$ 또는 측정오차가 큰 KPI는 별도의 물리·측정 오차 계약 필요. 통계상 관측폭이 매우 크더라도 경제적으로 허용되지 않는 편향은 별도 한도로 탈락시키는 교집합 판정을 제안한다.

### 2.2 교통 분야 최근 진전 — 실패 사례도 검증 증거다

| 연구·접근 | 확인된 결과 | 전이 가능 / 불가 | 출처 |
|---|---|---|---|
| Derek Gloudemans, Yanbing Wang, Junyi Ji, Gergely Zachár, William Barbour, Eric Hall, Meredith Cebelak, Lee Smith, Daniel B. Work (2023), Transportation Research Part C 155, 104311 | I-24 MOTION의 도로 차량 궤적 수집시설과 첫 40시간 자료를 공개하는 연구(발행사 서지/초록·공개 데이터 약관 확인) | 개별 이동과 집계 흐름의 동일 데이터 원장 연결; 자동차 조립 자재 흐름 검증은 아님 | https://doi.org/10.1016/j.trc.2023.104311 ; https://github.com/I24-MOTION/I24M_documentation |
| Yanbing Wang, Felipe de Souza, Dominik Karbowski (2024), arXiv:2409.19090, 프리프린트 | SUMO 반복 보정에 거시적 관측을 사용하여 합성 및 I-24 실제 구간에 적용. 초록 확인; 정식 출판처 및 정량 결과 not found | 차량 미시모델을 전체 병목·시공간 관측과 교차 검증. 물류의 BOM·재고에 그대로 적용 불가 | https://arxiv.org/abs/2409.19090 |
| Andreas Keler, Andreas Kunz, Sasan Amini, Klaus Bogenberger (2024 저장소 기록), Calibration of a microscopic traffic simulation in an urban scenario using loop detector data: a case study within the digital twin Munich | flowrouter와 routeSampler로 detector 계수만 이용한 수요 추정 결과가 불만족스러웠다고 보고. 대학 저장소의 초록 확인. 정확한 실패 오차와 별도 권호 not found | 출입 계수만으로 OD 경로, 자재별 이동, 도크 서비스 분포를 식별할 수 없다는 경고로 사용. 모델 구조 및 센서 배치 검증 | https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/year/2024/docId/114180 |

P: 공장 출입 트럭 총량과 생산 처리량만 맞춘 후 경로별 이동량을 추정했다고 주장하지 말 것. 물류 네트워크 관측벡터를 y, 숨은 물류흐름을 x, 집계 연산자를 H라 하면 관측 모형 $y=Hx+\eta$ ($\eta$ 측정오차)로 단순화할 수 있다. $Hv=0$인 0이 아닌 흐름 변화 v가 있으면 $H(x+v)=Hx$이다. 총량이 동일해도 경로별 유량이 달라지는 구조적 비식별성의 예다. x는 단위시간당 수량 또는 건수, H는 매핑/집계 행렬이며 제약과 시계열 추가로 식별성이 달라진다. 이 수식은 보고서의 선형 예시이지 Munich 연구의 계산식이 아니다. 독립 GPS·도크·SKU 입고 사건을 추가하고, 일부는 보정에서 제외하여 검증 자료로 보존한다. 센서 부족으로 인한 한계의 산업 근거: https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/year/2024/docId/114180 .

### 2.3 의료 DES — 평균보다 임계치 위반 분포, 그리고 검증의 오판 사례

Sen-Tian Wang, Shao-Jen Weng, Ting-Yu Yeh, Chih-Hao Chen, Yao-Te Tsai (2025), INQUIRY: The Journal of Health Care Organization, Provision, and Financing, DOI 10.1177/00469580251335799 (B, 원문 방법과 Table 2 확인)는 대만 지역 교육병원의 2022년 응급실 방문 29,718건을 출발점으로 자료를 정제하여 환자 흐름 및 병상 배분 DES를 구성했다. 환자 체류시간(LOS) 임계치별 빈도를 일표본 t 검정으로 비교했다. 원문은 비유의 결과를 현장 반영의 근거로 해석하지만, 같은 해의 자료를 입력에 사용했으며 독립된 새로운 기간에 대한 외부 검증 결과는 not found. 전체 방문 수는 제외 후 분석 분모와 같다고 가정하지 않는다.

| LOS 임계치 | 실측 초과율 | 모델 초과율 | 모델-실측 pp(계산) | 모델/실측 배율(계산) | 논문 p |
|---|---:|---:|---:|---:|---:|
| 6시간 | 2.80% | 2.62% | -0.18 | 0.936 | .8838 |
| 12시간 | 0.42% | 0.47% | +0.05 | 1.119 | .9026 |
| 24시간 | 0.03% | 0.18% | +0.15 | 6.00 | .1738 |

출처: https://journals.sagepub.com/doi/10.1177/00469580251335799 ; https://doi.org/10.1177/00469580251335799 (Table 2, 반올림된 보고 수치 사용). 배율은 원자료가 아닌 표시 수치의 비이다. 연구의 Table 2 검정의 전제 및 표준오차 표기까지 독립 재현한 결과: not found.

이 사례에서 프로젝트가 얻어야 할 교훈은 24시간 초과율을 무시하라는 것이 아니라, 전체 차이가 작아 보이더라도 드문 결과의 위험은 크게 다를 수 있다는 점이다. P: 작지 지각 또는 결품 지속시간 임계치 $\ell$에 대해

$$
p_\ell=\frac{\sum_{j\in \mathcal E}1\{L_j>\ell\}}{|\mathcal E|}.
$$

$L_j$는 작지 리드타임 또는 지각시간 [h], $\mathcal E$는 사전 등록한 release/due cohort, 분자=임계치 초과 작지 건수, 분모=eligible 작지 건수. 결품 지속시간으로 평가할 때는 분모를 공장별 결품 사건 또는 위험 노출시간으로 바꿔 별도 지표로 정의한다. 열린 작지로 인해 초과 여부 미확정이면 검열 규칙과 추적 기간을 명시한다. 실측과 모델에 동일 적용하며 실제 독립 기간 단위로 CI를 계산한다. 차이 pp와 위험비를 병기하되 실측 위험이 0이면 비율을 NA로 한다. 원문이 사용한 의료 임계치(6/12/24 h) 자체는 부품 납기 계약에 전이하지 않는다. 의료에서의 원리 근거: https://doi.org/10.1177/00469580251335799 .

## 3. (b) 제어·통계·OR: 시간 의존성과 파라미터 불확실성

### 3.1 제어의 모델 식별 — 잔차가 입력과 시간에 따라 남는가

MathWorks System Identification Toolbox의 공식 설명(C, R2026b 검색 표시 및 현재 웹 문서)은 검증 데이터의 한 단계 앞 예측 잔차를 구하고 잔차의 자기상관과 과거 입력과의 상관을 점검한다. 출력오차 모델 또는 도구변수 방법에서는 백색성보다 입력과의 독립성에 중점을 두며, 폐루프에서 잔차가 미래 입력에 영향을 줄 수 있음도 설명한다. 출처: https://la.mathworks.com/help/ident/ug/what-is-residual-analysis.html ; https://www.mathworks.com/help/ident/ug/specifying-estimation-and-validation-data.html .

P: 물류 트윈에는 다음 예측 잔차를 기록한다.

$$
e_{t,h}=y_{t+h}-\hat y_{t+h|t},\qquad
r_e(k)=\frac{\sum_{t=k+1}^{n}(e_t-\bar e)(e_{t-k}-\bar e)}{\sum_{t=1}^{n}(e_t-\bar e)^2}.
$$

$h$는 예측 지평(틱·분·시간), $y$는 같은 KPI 실측, $e$는 KPI 단위, $n$은 유효 잔차 수, $k$는 시차, $r_e$는 무차원 표본 자기상관이다. 다른 식별 방법으로 과거 입력 $u_{t-k}$와 $e_t$의 표본 상관 $r_{eu}(k)=\operatorname{Corr}(e_t,u_{t-k})$를 계산한다. 여기서 u는 실제 입력(입고수량, 계획 부하, 도크 가용수), 관측된 시점 정보만 이용한다.

- 현재 상태가 실제 값으로 갱신된 1-step 예측과, 이전 시점에서 시작한 open-loop 15분/교대/206.5시간 예측의 오차를 분리한다. 15분/교대는 P.
- u가 증가한 뒤 특정 시차에 잔차가 반복적으로 커진다면 트럭 도착→입고→배치 가능의 지연 또는 병목 모델 누락 후보로 조사한다. 개별 상관은 인과관계를 입증하지 않는다.
- 서로 겹치는 다단계 예측은 잔차에 구조적 상관을 만들 수 있다. 가령 동일 실제 구간의 2-step 예측과 다음 예측을 독립으로 세지 않는다. 단순 백색성 검정을 절대 합격 규칙으로 적용하지 말고 비중복 구간 및 모형이 예측하는 공분산과 비교한다.
- 시계열 상관 검사와 모델 업데이트를 HOLD에 맞춰 반복하면 새로운 검증 자료가 필요하다.

방법의 원형은 제어계 식별이며, TAKT의 이산적 배치/차량 공유 구조에서 선형 동역학이나 정규 잔차가 확인되지 않았으므로 그 전제는 가져오지 않는다. 2021–2026년 실제 자동차 인바운드 DES에 잔차 백색성 합격 한계를 적용한 독립 사례 수치: not found. 근거: 위 MathWorks 공식 설명.

### 3.2 OR 최근 진전 — 입력 불확실성을 난수 반복으로 지울 수 없다

Di Wu, Yuhao Wang, Enlu Zhou (온라인 2022, 권호 2024), Operations Research 72(2), 781–795, Data-Driven Ranking and Selection Under Input Uncertainty (A: 발행사 초록/권호 및 편집 요약 확인)은 새로 들어오는 입력 자료 묶음에 따라 입력분포 추정이 바뀌는 환경의 simulation ranking and selection을 다룬다. 서로 다른 입력분포로 수행한 출력을 이동 평균 추정과 순차 제거 방법으로 활용하는 연구다. 정식 전문에서 세부 가정 및 알고리즘 상수의 확인: not found. 출처: https://doi.org/10.1287/opre.2022.2375 ; https://pubsonline.informs.org/doi/pdf/10.1287/opre.2024.inthisissue.v72.n2 .

Linyun He, Eunhye Song (2024), Winter Simulation Conference, Introductory Tutorial: Simulation Optimization Under Input Uncertainty는 유한 데이터로 추정된 입력 모형이 최적화 결과에 주는 위험과 고정 자료, 스트리밍 자료, 능동 수집의 세 경우를 논한다(초록 확인). 출처: https://informs-sim.org/wsc24papers/inv219.pdf .

P: 이를 단순하고 재현 가능한 중첩 실험으로 시작한다. 실제 자료로 추정한 입력 모형을 $\theta$ (경로별 소요시간 분포, 고장/수리시간 모형, 도크 서비스분포, 수요의 공동 구조)라 하고 시뮬레이션 확률 입력을 $\omega$라 한다. 정책 개선량 $D(\theta,\omega)=C_A-C_B$ [화폐단위/기간]. 전체 변동은 총분산 법칙으로 구분한다.

$$
\operatorname{Var}(D)=
E_\theta[\operatorname{Var}_\omega(D\mid\theta)]
+\operatorname{Var}_\theta[E_\omega(D\mid\theta)].
$$

첫 항은 입력 모형이 고정되었을 때의 확률 변동, 둘째 항은 입력 모형을 바꾸었을 때 조건부 평균의 변동(모두 화폐단위 제곱)이다. 여기서 $\theta$의 분포는 명시적 추정분포, bootstrap 또는 사전·사후 분포여야 하며 실제 배포 분포와 무조건 동일한 것은 아니다. 모델 구조 불일치도 두 항으로 자동 해결되지 않는다.

독립 현장 블록을 M번 재표집하여 $\theta_m$을 얻고 각 m에서 A/B 동일 외생 사건 키로 R번 실행한다. $\bar D_m=R^{-1}\sum_rD_{mr}$, $\bar D=M^{-1}\sum_m\bar D_m$. 균형 설계, 독립 외부 반복을 가정한 분산 분해 진단은

$$
W=M^{-1}\sum_m s_m^2,\quad
s_m^2=(R-1)^{-1}\sum_r(D_{mr}-\bar D_m)^2,
$$

$$
B=(M-1)^{-1}\sum_m(\bar D_m-\bar D)^2,\quad
\widehat V_{\theta}=\max(0,B-W/R).
$$

W는 조건부 변동 평균, B는 입력 모형별 평균 변동, $\widehat V_\theta$는 조건부 MC 오차를 근사 차감한 진단이다. 실제 배포 평균의 CI는 별도 계층 bootstrap/추정 설계에서 계산하고, 이 진단을 그대로 CI로 오인하지 않는다. 외부 재표집이 동일 실측 자료의 bootstrap인 경우 M은 실제 독립 현장 표본 수가 아니다. 비용 분산이 큰 층은 더 많은 실측을 얻거나 입력 계측을 개선할 필요가 있는지 판단한다. 무작위 시드 R만 늘려 둘째 항이나 모형 편향이 사라진다고 주장하지 않는다. 위 공식은 총분산·조건부 평균 분산을 바탕으로 한 P이며 Wu 등의 정확한 순차 제거 알고리즘과 동일하지 않다. 연구 방향의 근거: https://doi.org/10.1287/opre.2022.2375 ; https://informs-sim.org/wsc24papers/inv219.pdf .

### 3.3 OR 실험 도구: seed 숫자 대신 난수의 의미를 고정

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), INFORMS Journal on Computing 35(2), 495–508, SimOpt: A Testbed for Simulation-Optimization Experiments (A/C, 발행사 초록/서지 및 저장소 확인)은 Python 구조, stream/substream/subsubstream을 지원하는 난수 생성기, 공통 난수 자동 사용, bootstrap 및 입력에 따른 data farming을 제공하는 재설계를 보고한다. 소프트웨어는 별도의 시뮬레이션 최적화 검증 도구이며 현실 모델 적합성을 대신하지 않는다. 출처: https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 ; https://github.com/simopt-admin/simopt .

P: TAKT는 단일 seed ID 외에 난수 사용 목적을 고정해야 한다. 예: key=(episode_id, source_process, external_event_id, draw_kind). 외생 수요, 운행시간, 설비 고장 등 스트림을 분리하고 정책 내부의 난수는 따로 기록한다. 두 정책의 호출 횟수 차이 때문에 난수가 밀리는지 trace로 검사한다. 상태나 행동에 따라 실제 고장/서비스 발생이 달라지는 경우까지 동일 실현 사건을 강제하면 안 된다. 공통 난수는 의미 있는 외생 충격/잠재 난수의 coupling이고 정책 의존 메커니즘의 삭제가 아니다.

공유 기준판 A에 대해 $D_{br}=C_{Ar}-C_{br}$로 정의한다. $b$는 후보, $r$은 짝 시드(동일 episode 내); 부호는 비용 절감. 같은 기준판으로 B·C 비교 시

$$
D_{Br}-D_{Cr}=C_{Cr}-C_{Br}.
$$

따라서 B와 C 간 직접 차이를 원본 동일 블록에서 계산하면 A의 수치가 소거된다. 공유 A에 대한 두 추정치의 독립 CI를 서로 합산해 B/C의 CI를 만들지 말고 A/B/C 벡터를 함께 재표집한다. 중복 기준판·후속 실험이 전체 발견 수를 늘리는 것과 독립 현장 표본을 늘리는 것은 다르다. 위 설계는 SimOpt의 스트림·공통난수 접근에서 영감을 받은 P이며 기존 일반 조사 §3.5의 통계 계약을 구현 쪽으로 구체화한다. 출처: https://doi.org/10.1287/ijoc.2023.1273 .

### 3.4 언제까지 시드를 추가할 수 있는가: 순차 추론

Steven R. Howard, Aaditya Ramdas, Jon McAuliffe, Jasjeet Sekhon (2021), Annals of Statistics 49(2), 1055–1080, Time-uniform, nonparametric, nonasymptotic confidence sequences는 시간 전체에 걸쳐 유효한 confidence sequence를 개발한다. 고정 n CI와 달리 정해진 조건을 충족할 때 중간 결과에 따른 정지를 고려할 수 있다. 발행사 링크는 iframe으로 본문 접근이 제한되어 공개 저자 설명과 서지·초록 확인에 한정한다. 출처: https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 ; https://www.stevehoward.org/ .

P: 평균 개선 $\mu$에 대해 신뢰수열의 요구는 다음이다.

$$
P(\forall n\ge1:\mu\in [L_n,U_n])\ge1-\alpha.
$$

n은 순차적으로 관측한 **독립 단위** 수(또는 선택한 martingale 조건에 맞는 관측 단위), $\alpha$는 사전 오류 수준, $\mu,L_n,U_n$은 동일 KPI 단위다. 첫 구현에서는 고급 신뢰수열 대신 사전 지정한 $K$회의 중간 시점에 각 $\alpha/K$ 수준의 유효 구간을 계산하여 전체 오류를 union bound로 제한할 수 있다. 이는 간단한 보수적 P 대안이지 Howard 논문 고유 경계식이 아니다. 정지 기준: 비용 효과의 하한이 의미 마진 초과 및 필수 서비스·법규 통과, 또는 상한이 마진 이하, 아니면 예산 종료 시 미확정. 비용이 비유계이거나 극단적이면 제한형 경계에 그대로 넣지 않고 조건을 점검한다. 이미 반복적으로 고른 후보를 같은 HOLD에서 또 선택하는 행위는 단일 후보의 신뢰수열로 해결되지 않는다. 후보 가족과 분석 시점을 별도 오류계획으로 묶는다.

## 4. (b) 머신러닝·자율주행: 다중 시나리오와 희귀 사건

### 4.1 고정 벤치마크와 모집단은 다르다

Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron C. Courville, Marc G. Bellemare (2021), NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice (A, 학회 원문 초록 및 저자 구현 확인)는 다수 과제를 적은 반복으로 비교할 때 점추정만으로 결론이 달라질 수 있음을 지적하고 성능 프로파일, 층화 bootstrap CI, IQM(interquartile mean)을 제안했다. 출처: https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://github.com/google-research/rliable .

P: 동일 판 b·환경 층 h의 paired 개선량 $d_{bhr}$를 사전에 정의한 경제적 또는 서비스 척도 $s_{bh}>0$로 나눈 $z=d/s$ (무차원)를 benchmark 전용으로 만든다. 실제 효과 $\Delta$는 원래 비용 또는 pp로 별도 보고한다. benchmark 과제 균등 가중 성능 프로파일은

$$
G(x)=\frac1K\sum_{k=1}^K\frac1{n_k}\sum_{r=1}^{n_k}1\{z_{kr}>x\}.
$$

K는 고정 과제 수, $n_k$는 과제 k의 반복 수, x는 무차원 성능 문턱, G는 해당 문턱을 넘는 점수의 과제 균등 비율이다. IQM을 고정 과제 균등 분포 F의 분위수로 정의하면

$$
IQM=2\int_{0.25}^{0.75}F^{-1}(p)dp.
$$

중간 50%의 요약량이다. 비용 원장의 전체 기대값, 희귀 고장 안전 확률, 최대 손실을 대체하지 않는다. 예를 들어 희귀 장애에서 큰 비용 손실이 발생하면 IQM이 개선되는 동안 실제 기대비용은 악화할 수 있다. bootstrap은 과제를 고정한 비교라면 과제 내 독립 episode/seed **벡터**를 재표집하고, 새로운 공장까지 일반화하려면 공장 수준 추출·모집단 모델을 따로 설계한다. 공유 baseline을 포함하는 rliable 원형의 함수가 TAKT의 paired cluster 구조를 그대로 지원한다는 확인: not found. 코드의 bootstrap 구현을 검토·변형하고 의존성이 보존되는지 합성 시험한다.

Pang Wei Koh 외 22인 (2021), ICML/PMLR 139, 5637–5664, WILDS: A Benchmark of in-the-Wild Distribution Shifts (A, 학회 원문 초록)은 병원·위치·시간 등에 따른 실제 분포 이동을 반영하는 10개 데이터셋을 구성했다. 출처: https://proceedings.mlr.press/v139/koh21a.html . TAKT도 판 내 seed holdout(동일 분포)과 공장·제품군·피크 부하·새 고장 유형 holdout(조건 이동)을 분리하고 worst-stratum 결과를 보고한다. WILDS의 분류 정확도와 공장 처리량을 직접 비교하거나, 실제 비중을 모르는 다섯 지역 판을 전체 OEM 모집단이라고 부르지 않는다.

### 4.2 희귀 고장 — 자율주행 가속 시험의 편향 보정

Shuo Feng, Haowei Sun, Xintao Yan, Haojie Zhu, Zhengxia Zou, Shengyin Shen, Henry X. Liu (2023), Nature, Dense reinforcement learning for safety validation of autonomous vehicles (A/C, 논문 초록 및 공개 발췌 확인)는 자연 주행 중 희귀 위험사건 검증의 높은 비용을 줄이기 위해 학습된 주변 차량 에이전트로 시험 환경을 구성하고 비편향 추정을 유지하는 가속 접근을 제시한다. 발행사 본문은 접근 오류, 구체 가속 배수·세부 실험 조건의 독립 확인은 not found. 출처: https://doi.org/10.1038/s41586-023-05732-2 ; https://pubmed.ncbi.nlm.nih.gov/36949337/ .

Henry X. Liu, Shuo Feng (2024), Nature Communications 15, 4808, Curse of rarity for autonomous vehicles (Comment, C)는 고차원 희귀 사건에서 중요도 표집의 분산 및 복잡한 시나리오 생성의 한계를 지적한다. 출처: https://www.nature.com/articles/s41467-024-49194-0 . 이 문헌의 주장을 공장 위험 발생률에 대한 확증으로 사용하지 않는다.

P: 실제 사건/시나리오 분포 $p(x)$, 과대표집 제안분포 $q(x)$, 지표 또는 비용 $g(x)$에 대해 다음은 중요도 표집 항등식이다.

$$
\mu=E_p[g(X)]
=E_q\left[\frac{p(X)}{q(X)}g(X)\right],\qquad
\hat\mu=\frac1N\sum_{i=1}^{N}w_i g(X_i),\quad w_i=p(X_i)/q(X_i).
$$

x는 완전한 시나리오·외생 경로, g는 실패 표시(0/1), 비용차(화폐) 또는 기타 정의된 결과, N은 q에서 독립 추출한 단위 수, 가중치 w는 무차원이다. p의 g 관련 support를 q가 포함해야 하며 p/q가 실제 알려져야 한다. 가중치 집중의 간단한 진단은

$$
ESS_w=\frac{(\sum_i w_i)^2}{\sum_i w_i^2}.
$$

ESS는 가중치 집중의 진단 수치이지 의존성과 모형 불일치를 보정한 실제 독립 표본 수가 아니다. 여러 사고/고장이 동시에 영향을 미치거나 시나리오가 순차 선택되면 전체 경로의 likelihood ratio가 필요할 수 있다. 보정이 불가능하면 스트레스 검증으로만 보고한다. 임의 잘라내기, 알려지지 않은 p를 균등 분포로 대체, q에서의 평균을 실제 성공률이라 부르는 것은 불인정.

예시(P, 가상 수치): 실제 정상 99%, 희귀 원인 1%, 시험에서는 각각 50%를 할당했다. 정상의 정책 개선이 +1 비용단위, 희귀 원인의 개선이 -20이면 benchmark 평균은 -9.5이나 실제 비중이 맞다는 조건의 기대 개선은 0.99×1+0.01×(-20)=+0.79이다. 희귀 층의 큰 손실이 허용된다는 뜻은 아니며 안전·서비스에 별도 금지 조건을 둔다. 반대로 해당 실제 비중이 not found이면 +0.79도 주장할 수 없다. 실제 고장 유형별 p, 사건 경로 확률, 가중치의 신뢰성은 TAKT 자료에서 not found.

### 4.3 2021→2024: 운영 중 분포 이동과 conformal 예측구간

Isaac Gibbs, Emmanuel Candès (2021), NeurIPS 34, Adaptive Conformal Inference Under Distribution Shift는 변화하는 데이터 스트림의 장기 예측구간 coverage를 제어하는 접근을 제안한다. 같은 저자 (2024), Journal of Machine Learning Research 25(162), 1–36은 local time interval에서의 regret 및 변화 속도에 맞는 적응적 step size 방법으로 확장하고 주가 변동성과 코로나19 사례 자료에 적용한다(학회/저널 공식 초록 및 공개 코드 링크 확인). 출처: https://proceedings.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html .

P: 우선 시점 교환가능성에 맞는 별도 calibration episode로 split conformal을 비교하고 그 다음 online 방법을 도입한다. 잔차 점수 $s_i=|y_i-\hat y_i|$ (KPI 단위), $m$은 독립 CAL 수. 목표 오류율 $\alpha$에 대해 정렬된 점수의 $k=\lceil(m+1)(1-\alpha)\rceil$번째 $q$를 이용한다. $k>m$이면 무한 폭을 포함한 보수적 처리 필요.

$$
\mathcal I(x)=[\hat y(x)-q,\hat y(x)+q],\qquad
\widehat{\operatorname{coverage}}=\frac1n\sum_{i=1}^n1\{y_i\in\mathcal I(x_i)\}.
$$

물리적으로 불가능한 값의 절단은 support를 보존할 때만 허용하고 폭을 같이 기록한다. $\alpha=0.1$을 제안 초기 목표로 쓰는 경우 90%는 **예측구간 포함률 목표**, KPI ±10% 오차 허용이나 90% CI와 다른 수치이다.

간단한 2021 ACI 갱신 형태:

$$
a_{t+1}=a_t+\gamma(\alpha-\mathrm{err}_t),\quad
\mathrm{err}_t=1\{y_t\notin\mathcal I_t(a_t)\}.
$$

$a_t$는 다음 예측구간의 조절용 오류수준, $\gamma>0$는 무차원 step size, err는 실제 관측 이후 확인된 이탈 여부. 이탈하면 $a_t$ 감소로 구간을 넓히는 방향이다. 원 논문의 경계 처리 및 정리 조건을 구현 시 확인하며, 임의 clipping이나 지연 피드백으로 정리의 보장이 유지된다고 가정하지 않는다. 2024년 논문은 step-size 적응을 추가한다. 2021 방식의 장기 포함률은 개별 공장·고장 층의 조건부 포함률이나 단일 중요한 시점 보장이 아니다. 입력과 결과의 관계가 변하는 drift에서 넓은 구간으로 coverage만 만족해도 운영 의사결정에 무용할 수 있다.

추가 연구: Jef Jonkers, Glenn Van Wallendael, Luc Duchateau, Sofie Van Hoecke (2024), PMLR 230, 406–423, Conformal Predictive Systems Under Covariate Shift는 likelihood ratio로 가중하는 예측분포 방법을 제안하고 이론 일부의 추측과 실험을 구분한다. 출처: https://proceedings.mlr.press/v230/jonkers24a.html . TAKT에서 공장 비중 변화는 가중이 가능할 수 있지만 $P(Y|X)$ 자체의 변경(새 작업 방식·고장 인과·도크 변경)은 단순 covariate shift 가정으로 해소되지 않는다. 실제 분포비와 독립 검증, 적용 시 성능 수치는 not found. 

## 5. (b) 경제학 및 플랫폼 실험: 정책 자체의 현실 검증

### 5.1 Switchback — 공유 트럭·재고로 인한 간섭을 인정

Iavor Bojinov, David Simchi-Levi, Jinglong Zhao (온라인 2022, 2023 권호), Management Science 69(7), 3759–3777, Design and Analysis of Switchback Experiments는 차량호출·온라인 시장 등의 시간 전환 실험에서 carryover 길이에 맞는 설계와 randomization inference 및 보수적 점근 추론을 연구했다. 원문 발행사 초록·서지 확인. 출처: https://doi.org/10.1287/mnsc.2022.4583 .

P: 동일 네트워크 내 트럭 또는 개별 작지를 임의로 A/B에 배정하면 공유 재고·차량·도크 상태를 통해 정책이 간섭할 수 있다. 실제 적용의 안전 승인이 있다면 네트워크×시간블록 전체를 무작위 배정하는 switchback을 고려한다. $Z_t\in\{0,1\}$은 기간 t에 A/B 배정(0=A,1=B), $Y_t$는 블록별 비용 또는 정시율, $m$은 결과에 영향이 남는 이전 기간 수. 잠재결과를 $Y_t(Z_{t-m:t})$로 모델링하고 m 이후 영향이 사라진다는 가정을 별도 확인한다.

$$
\tau_m=\frac{1}{T-m}\sum_{t=m+1}^{T}
[Y_t(\mathbf1_{m+1})-Y_t(\mathbf0_{m+1})].
$$

이 식은 같은 역사 길이 내 계속 B와 계속 A의 평균 효과를 뜻하는 P의 estimand이다. 비용 Y일 때 음수가 개선이며 정시율이면 양수 pp가 개선이다. $T$는 총 기간 수, 분모는 양쪽 역사 노출을 정의할 수 있는 기간의 수다. 단순 독립 A/B t 검정 대신 사전 배정 설계에서 실제 발생 가능한 전체 역사 노출 확률 $\pi_t(z)$를 사용하는 HT 형태를 예시할 수 있다.

$$
\hat\tau_m=\frac{1}{T-m}\sum_{t=m+1}^T
\left[\frac{1\{Z_{t-m:t}=\mathbf1\}Y_t}{\pi_t(\mathbf1)}
-\frac{1\{Z_{t-m:t}=\mathbf0\}Y_t}{\pi_t(\mathbf0)}\right].
$$

두 노출 확률이 양수이고 배정 규칙이 알려져 있으며 유한 기억·일관성 가정이 맞는 조건에서 이 추정량을 해석한다. 위 식은 기본 노출 가중 추정 예시이지 논문의 minimax 설계·분산 공식 전체가 아니다. 무작위화 검정은 실제 전체 배정 시퀀스에 대해 수행한다. 여러 틱을 독립 결과로 간주하지 않는다.

2025-09 온라인, Efficient Switchback Experiments with Surrogate Variables: Estimation and Experimental Design, Management Science, https://doi.org/10.1287/mnsc.2023.03818 은 과거 시간 간섭을 충분히 포착할 수 있는 surrogate 변수에 관한 특정 인과구조 하에서 중요도표집 추정과 효율적 설계를 연구한다(발행사 초록 확인; 저자/권호 및 전문 세부 가정의 독립 확인 not found). 프로젝트의 재고, 열린 작지, 트럭 상태가 충분한 surrogate라는 증거는 not found; 단순히 저장/복원할 수 있다는 것으로 대체하지 않는다.

현장에서는 수일 이상의 backlog/정비 효과가 남는지 먼저 점검한다. m을 짧게 놓으면 순위가 바뀔 수 있으므로 m 후보 및 washout 민감도와 사전 정책 상태를 등록한다. 교대별 반전이 현실적으로 위험하거나 carryover가 매우 길면 병렬 독립 네트워크 시험 또는 단계별 도입을 검토하며, 시험되지 않은 효과는 시뮬레이션 효과로 한정한다. 근거: https://doi.org/10.1287/mnsc.2022.4583 .

### 5.2 무작위화 불가: Synthetic Difference-in-Differences(SDID)

Dmitry Arkhangelsky, Susan Athey, David A. Hirshberg, Guido W. Imbens, Stefan Wager (2021), American Economic Review 111(12), 4088–4118, Synthetic Difference-in-Differences (A, 발행사 초록 및 저자 NBER 공개 기록)는 패널 자료의 DID와 synthetic control 장점을 결합한 추정기를 제안하고 특정 잠재요인 모형 하에서 일치성과 점근성 조건을 분석한다. 출처: https://doi.org/10.1257/aer.20190159 ; https://www.nber.org/papers/w25532 ; 구현 https://github.com/synth-inference/synthdid .

P: 공장 한 곳에서 B 정책이 도입되고 유사한 실제 독립 네트워크 자료가 있으면 다음 단순 DID를 출발점으로 한다.

$$
\hat\tau_{\rm DID}=(\bar Y_{B,post}-\bar Y_{B,pre})-(\bar Y_{A,post}-\bar Y_{A,pre}).
$$

Y는 동일 KPI 단위(비용이면 동일 물량·기간 계약 또는 사전 단위당 정의), B/A는 처리·비처리 집단, pre/post는 전후 기간. 단순 DID의 식별에는 개입이 없었을 때의 평행 추세 등 전제가 필요하다. SDID는 단위 가중치 $\omega_i$와 시간 가중치 $\lambda_t$를 이용한 가중 이중차이 또는 가중 고정효과 회귀를 구성한다. 그 아이디어의 표현은

$$
\min_{\tau,\mu,\alpha_i,\beta_t}
\sum_{i,t}\omega_i\lambda_t(Y_{it}-\mu-\alpha_i-\beta_t-\tau W_{it})^2.
$$

i는 패널 단위(현장), t는 기간, W는 실제 개입 여부, $\mu,\alpha_i,\beta_t$는 절편과 단위/시간 효과, $\tau$는 효과, 가중치는 사전 기간과 대조군으로 학습하는 비음수 가중치(정확한 정규화·정칙화는 원 방법 참고). 모형의 반사실적 효과 $\hat\tau_{\rm sim}$과 현장 추정 $\hat\tau_{\rm field}$를 같은 단위로 비교할 수 있다. 공장 간 공급망 연결에 의해 A도 영향을 받는 경우 대조군을 오염시킨다. 사전 기간 일치가 우수해도 처리 이후의 공통 충격 변화가 없다는 보증은 아니다. placebo, 사전 추세, donor 제외 민감도와 대체 설명을 확인한다. 대조군·개입 전후 자료가 없는 경우 SDID 추정은 not found. 가상 Škoda/BMW 판으로 실제 대조군을 대신하지 않는다. 문헌의 이론 조건 밖 인과 보장은 주장하지 않는다. 출처: https://doi.org/10.1257/aer.20190159 .

## 6. (c) 수치 범위: 이전할 수 있는 숫자와 그렇지 않은 숫자

아래는 인접 분야의 원문이 제시한 수치와 그 의미의 구분이다. 보편적인 실제 공장 수치로 대체하지 않는다.

| 항목 | 문헌 수치와 분모·조건 | 유형 | TAKT 적용 |
|---|---|---|---|
| 교통 시간별 처리량/통행시간 | 95% 시간 bin이 대표일 ±1.96σ, 2/3 및 중요 시간 bin ±1σ; MAE≤대표일-다른 실제일 간 MAE, 편향≤그 1/3; FHWA 2019 조건별 보정 | A, 기관 보정 조건 | 조건별 시간 프로파일 후보. 시드 단일 실행 조건은 이전 불가. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm |
| 의료 LOS | 6/12/24h 초과 실제 2.80/0.42/0.03%, 모델 2.62/0.47/0.18%; 같은 연구의 2022년 자료, 분석 분모 상세 독립 확인 not found | B, 관측-모델 차이 | 희귀 초과율 및 실용 마진의 중요성; 지각 시간의 임계치 자체 전이 불가. https://doi.org/10.1177/00469580251335799 |
| 의료 이용률 | 전략 4 모델 간호 이용률 45.65%, 논문 95% CI 45.60–45.71%; 전략별 30회 실행 보고. 현실 동일 이용률과의 오차는 not found | B, 시뮬레이션 출력 CI (정확도 아님) | 작은 MC CI는 실측 오차가 작다는 증거가 아님. https://journals.sagepub.com/doi/10.1177/00469580251335799 |
| RL | IQM 중앙 50%, 정해진 과제 점수의 robust 요약 | A, 지표 정의 | benchmark만; 실제 위험 평균 대체 금지. https://github.com/google-research/rliable |
| I-24 | 초기 공개 자료 40시간(논문), 4.2 mile 관측 구간; 차량 궤적 자료 | B, 측정 규모 | 도로 부분 검증; 공장 보정용 분포라고 가정 불가. https://doi.org/10.1016/j.trc.2023.104311 |
| conformal | 예시 90% coverage 목표(P); 실제 TAKT 90% 포함률 not found | P, 목표 | 구간 폭과 층별 실패 동시 표시. 방법: https://jmlr.org/papers/v25/22-1218.html |
| throughput 허용 상대오차(자동차 전역), 평균/꼬리 lead time 허용오차, utilisation 허용 pp | 2021–2026 인접 분야에서 자동차 공장에 보편 적용되는 수치 not found | 미확인 | 기존 Q124-V1의 제안 마진을 실제 민감도, 측정오차, 비용 계약으로 승인하기 전 규범으로 사용 금지 |

P: 현실 변동폭과 위험 기반 마진을 동시에 적용한다. 각 KPI k·상태 h별로 사전 승인한 편향 한도를 $\delta_{kh}$, 조건별 실측 변동 기준을 $D_{kh}$라고 하면 평균 편향의 허용한도 후보를 $\min(\delta_{kh},D_{kh}/3)$로 둘 수 있다(둘의 단위 일치). 평균 차이 신뢰구간이 이 영역 안에 있어야 한다. FHWA 식의 응용이지 규격 규정은 아니다. 오차가 0에 가까운 저빈도 지표는 상대 오차 대신 pp/절대 건수/노출당 비율 계약을 둔다. 관측폭의 샘플 불확실성도 보존한다. 데이터가 부족하여 $D_{kh}$ 또는 $\delta_{kh}$를 정의하지 못하면 not found, 합격 아님.

## 7. (d) 공개 자료·벤치마크·구현 — 기존 조사에 없던 재현 후보

| 자료·버전/저자 | 접근 조건 | 무엇을 검증하는가 / 검증하지 못하는가 | URL |
|---|---|---|---|
| I-24 MOTION (Gloudemans et al., 2023, Transportation Research Part C) | 프로젝트 사이트 무료 다운로드; 공식 DUA(2023-09-19)는 학술·상업 이용, 조건 유지하 공유·파생 허용, 재식별·유해 이용 금지 및 학술 인용 요구. 버전별 변경 확인 | 도로의 실제 개별 궤적에서 링크 흐름·속도·이동시간·정체 프로파일 산출; 공장 수요·도크·재고는 없음 | https://i24motion.org ; https://github.com/I24-MOTION/I24M_documentation ; https://doi.org/10.1016/j.trc.2023.104311 |
| SUMO | 공식 소스 EPL-2.0, 조건에 따라 GPL-2.0-or-later의 2차 라이선스; 실제 재배포 전에 해당 버전 조건 확인 | 동일 도로 경계에서 별도 traffic engine으로 민감도 비교; 실제 궤적 없이 SUMO-TAKT 일치만으로 현실 검증 불가 | https://eclipse.dev/sumo/docs/ ; https://github.com/eclipse-sumo/sumo |
| MIMIC-IV-ED v2.2, Johnson, Bulgarelli, Pollard, Celi, Mark, Horng (2023), PhysioNet | 약 425,000 ED stays, 2011–2019, 신원 인증·교육·DUA, Credentialed Health Data License 1.5.0 | 실제 arrival/discharge 기록 기반 체류시간·검열 테스트의 방법론 보조. 자원 로그의 완전성, 정책 개입과 공장 대표성 not found | https://physionet.org/content/mimic-iv-ed/2.2/ ; https://doi.org/10.13026/5ntk-km72 |
| MIMIC-IV-ED Demo v2.2, 위 저자 (2023), PhysioNet | 100명 subset, 공개, ODbL 1.0 조건. 해당 선택 표본은 전체 응급실 모집단의 확률표본이라고 가정하지 않음 | CSV 이벤트 조인과 체류시간·임계치 파이프라인 검산. 희귀 확률/실제 혼잡률 추정에는 부적절 | https://physionet.org/content/mimic-iv-ed-demo/2.2/ ; https://doi.org/10.13026/jzz5-vs76 |
| SimOpt (Eckman et al., 2023) | 논문 재현 저장소 및 공개 패키지; PyPI simoptlib 기록(2026-05-22)은 MIT 및 Python >=3.11,<3.14 표시. 적용 버전의 LICENSE 재확인 | 입력 불확실성·CRN·재현 실험 구조. 실제 공장 절대오차의 증거가 아님 | https://github.com/INFORMSJoC/2022.0011 ; https://github.com/simopt-admin/simopt ; https://pypi.org/project/simoptlib/ ; https://doi.org/10.1287/ijoc.2023.1273 |
| rliable (Agarwal et al., 2021) | Apache-2.0; 공개 저장소는 2025-10-15 archive 상태로 읽기 전용 | 과제별 프로파일/IQM/층화 bootstrap 구현 참고. TAKT 공유 기준판 보존 추가 구현·테스트 | https://github.com/google-research/rliable ; https://github.com/google-research/rliable/blob/master/setup.py ; https://github.com/google-research/rliable/blob/master/rliable/library.py |
| Gibbs & Candès (2024) | JMLR 논문 공개, 공식 논문 페이지 코드 링크; 코드 라이선스의 직접 확인 not found | 스트리밍 예측구간 알고리즘 비교, 현장 지연 피드백은 별도 확인 | https://jmlr.org/papers/v25/22-1218.html |
| SDID 저자 복제 자료/구현 | AER 복제 자료와 NBER 연결 R 패키지; 세부 파일 라이선스와 해당 데이터 접근조건 not found | 개입 효과 추정기를 검산할 수 있으나 실제 TAKT 실험 데이터 필요 | https://www.aeaweb.org/articles?from=f&id=10.1257%2Faer.20190159 ; https://www.nber.org/papers/w25532 ; https://github.com/synth-inference/synthdid |

공개 저장소 설명·공식 기록에서 접근조건을 확인했지만, 데이터 바이트의 다운로드·checksum·파일 내용 재분석과 실행은 하지 않았다. 같은 엔진 또는 공개 합성 데이터를 통한 비교는 verification/benchmark라는 별도 상태로 등록한다.

## 8. (e) 재현 가능한 후속 시험 — Q124-ADJ-V1 (전부 P)

기존 Q124-V1의 현장 데이터·KPI 사전·장부 해시·기준판·분할 계약을 재사용한다. 이 후속 시험은 독립 현장 자료가 있을 때에만 운영 정확도를 평가할 수 있다. 대상 A는 당시 켜진 현행 정책(기준판), B는 빈 복귀 제거 **한 가지** 후보를 예시로 선택한다. 실제 기존 연구에서 사용된 시드/판 여부를 확인한 후 미사용 기간과 시드로 봉인한다. 이미 탐색한 판이면 HOLD-S를 새 판 또는 새 운영 조건으로 교체한다. A/B 동일 원장을 적용하고 지각 비용의 열린 작지 누락 가설을 별도 불변식 테스트로 먼저 확인한다. 비정상 원장을 기반으로 정책 검증하지 않는다.

### 8.1 표본과 정보 계약

| 독립 단위/시험 팔 | 데이터와 분할 | 기준 | 해석 |
|---|---|---|---|
| 현실 운영 단위 | 동일 공장 네트워크의 서로 겹치지 않는 206.5h 에피소드, 실제 교대/계절·수요·공급층 h; 독립성 불충분하면 더 큰 클러스터 | 이전 기간 DEV, 다음 CAL, 이후 HOLD-T | 시드 개수는 독립 현장 기간을 대체하지 않음 |
| 현실 부분모형 | I-24 실제 궤적에서 겹치지 않는 구간/날짜. CAL과 HOLD-T 구분. 필요하면 MIMIC 공개 demo는 이벤트 계산만 검산 | 측정 기반 도로 시간·유량, 독립 SUMO 비교 | 도로 모델에 한정, 실제 OEM 검증 아님 |
| 내부 반복 | 동일 초기 상태와 외생 난수 키를 공유하는 A/B run vector; 정책 고유 난수 분리 | A baseline_run_id와 모든 팔의 common_shock_id | 시뮬레이션 개선 불확실성 |
| 입력 재추정 | 독립 현장 블록 bootstrap 및 모형 재추정; 모든 팔에서 동일 theta_m | 고정 입력 분포에서 R회 한 기준 실험과 비교 | 입력 불확실성 vs MC 오차 |
| 외부 조건 | 이전 판과 다른 미사용 board/부하/공급 조건, 희귀 고장 층 | 현행 정책 A, 동일 정의 | benchmark OOD; 실제 외부 분포 자료 없으면 전이 주장 불가 |
| 현장 정책 시험 | 안전 승인 이후 독립 네트워크 또는 배정된 기간, carryover m 및 충분한 사전 상태 | 실제 A와 실제 B의 개입 대비; 미배정이면 인과 조건 명시 | 모델의 반사실적 효과 확인, 불가능하면 not found |

현장 블록 수 n과 시드 R, M, 시간 bin T를 별개로 등록한다. 초기 계획 예시 R=30, M=100 bootstrap 반복은 계산 비용과 안정성에 따른 출발값일 뿐 독립 현장 표본 수를 의미하지 않는다. 외부 블록 수와 추정 정밀도는 pilot 및 사전 허용오차에 근거해 확정한다. 실제 배포 고장 비중 p가 없으면 층별·동일 과제 가중 평균과 민감도 범위만 제시한다. 근거: https://doi.org/10.1287/opre.2022.2375 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://doi.org/10.1287/mnsc.2022.4583 .

### 8.2 실행 가능한 분석 절차의 의사코드

아래는 결과 재현 계약을 설명하는 의사코드이며 현 저장소 코드와 호환된다는 확인 또는 엔진 실행 결과는 not found.

    freeze(A, B, simulator, ledger, kpi, info_cutoff, splits, h, margins)
    check_quantity_conservation_and_terminal_open_orders()
    freeze(seed_stream_keys, baseline_ids, risk_use_contract)
    for observed_condition in CAL:
        make_observed_profiles_and_representative_episode()
        compute_sigma_and_BDAE_from_real_episodes()
        fit_input_distribution_from_DEV_or_CAL_as_predeclared()
    freeze(profile_envelopes, theta, forecast_calibration)
    for real_episode in HOLD_T:
        real = measure(real_episode, frozen_kpi)
        info = snapshot_as_of(real_episode.forecast_origin)
        for seed in predeclared_seeds:
            X = keyed_exogenous_potential_randomness(info, seed)
            a = simulate(A, info, X, horizon=24780)
            b = simulate(B, info, X, horizon=24780)
            save_joint_block(real_episode.id, seed, a, b, real)
        evaluate_profiles_and_peak_times()
        evaluate_one_step_and_open_loop_residuals()
        evaluate_heldout_prediction_interval_coverage_and_width()
    for outer_bootstrap in predeclared_input_bootstrap:
        theta_m = fit_resampled_independent_real_clusters()
        run_joint_A_B_under_theta_m()
    report_fixed_input_vs_input_uncertainty()
    resample_full_independent_cluster_vectors_for_contrasts()
    report_stratum_effects_and_benchmark_profile_IQM()
    report_deployment_weighted_effect_only_if_weight_source_verified()
    if approved_field_policy_trial_available:
        estimate_field_effect_under_registered_assignment_and_carryover()
        compare_effect_forecast_with_field_effect()
    else:
        label("field policy validation: not found")
    publish_risk_gate_results_and_all_failures()

모든 원본 사건에 발생시각·관측 가능 시각·모델 버전·정책 버전·공유 기준판·외생 난수 키를 남긴다. 도크 대기, 처리량, 리드타임, 이용률, 정시율, 결품 지속시간 및 비용의 기존 사전 정의를 적용한다. 입력 예측 오류와 실제 미래를 제공한 사후 replay는 별도 보고한다. 위 의사코드의 방법 근거: https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://la.mathworks.com/help/ident/ug/what-is-residual-analysis.html ; https://doi.org/10.1287/ijoc.2023.1273 ; https://jmlr.org/papers/v25/22-1218.html ; https://doi.org/10.1287/mnsc.2022.4583 .

### 8.3 실제 숫자가 없더라도 구현을 반증할 수 있는 소형 대조 시험(P)

| Test | 합성 입력 및 baseline | 사전 기대 결과 및 반증 |
|---|---|---|
| T-ENV | 실제 관측을 흉내낸 CAL 3기간, 4bin: 대표 [10,20,30,20], 다른 날 [11,19,31,19], [9,21,29,21]; A 모형 [10,20,30,20], B 모형 [20,20,20,20] | D=1, A MAE=0; B MAE=5이지만 평균 편향=0. B가 동역학 조건 III를 통과하면 구현 오류. 단위는 임의 처리량. 이 소형 예제는 FHWA 실제 표본 크기 권고가 아님 |
| T-SEED | 같은 외생 주문 생성 스트림으로 A는 매회 경로 중간 난수 1회 추가, B는 추가 없음 | 외생 order_id별 충격이 동일해야 함; 스트림 밀림으로 주문량이 바뀌면 비교 부적합 |
| T-SHARED | 한 seed에서 A 비용 100, B 95, C 96 | D_B=5, D_C=4, B-C 개선 차=1. 공유 A를 중복 표본으로 세거나 부호 반대면 분석 오류 |
| T-WEIGHT | 정상/희귀를 1:1 시험, 실제 비중 0.99/0.01, 개선 +1/-20 | benchmark -9.5, 실제비중 가중 +0.79; 가중치 근거를 제거하면 배포 결과 not found가 되어야 함 |
| T-CARRY | A/B 전환 후 이전 정책 재고를 계속 이월하는 작은 네트워크; 모든 이력 기록 | 직전 정책이 현 결과에 영향이 남는데 현재 Z만으로 처리 효과를 확정하면 carryover 평가 오류 |
| T-TERMINAL | A는 지각 작지 미완료, B는 같은 작지 지각 종료; 종료 틱까지 누적된 지각 노출은 동일하게 설정 | 원장 검산에서 미완료의 누적 지각 노출 누락이나 작지 분모 변화가 감지되어야 함; 미검출이면 정책 검증 중단 |

이 표의 수치는 전부 합성 예제이며 외부의 산업 수치가 아니다. 공식 구현으로 옮긴 후 실제 결과를 기록해야 한다. 기법 대응: https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://doi.org/10.1287/ijoc.2023.1273 ; https://www.nature.com/articles/s41467-024-49194-0 ; https://doi.org/10.1287/mnsc.2022.4583 ; 내부 장부 문제 배경: 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q124/webgpt.md .

### 8.4 방법을 반증하거나 합격을 보류할 조건

| 코드 | 사전 판정 | 후속 조치 |
|---|---|---|
| ADJ-F1 | HOLD의 필수 KPI가 사전 경제 마진 밖, 또는 관측폭 기준을 벗어난 병목 시작·해소 실패 | 해당 COU 모델 실패, 원인 재식별 |
| ADJ-F2 | 1-step 예측만 맞고 실제 open-loop 지평에서 편향·잔차 입력 연관이 반복 | 장기 계획 신뢰성 불인정, 단기 진단만 별도 평가 |
| ADJ-F3 | 고정 입력 분포에서만 우월하고 현실 입력 재추정 또는 실제 가중치 민감도에서 순위가 역전 | 개선 주장 보류, 관측 부족 파라미터 계측 |
| ADJ-F4 | benchmark IQM은 개선되나 드문 원인의 안전/서비스 필수 조건 위반 | 배포 불합격 또는 범위 축소, 실제 분포 불명이면 위험률 not found |
| ADJ-F5 | 예측구간 coverage가 필수 층에서 승인 목표 미달, 또는 폭이 너무 넓어 경제적 결정의 유용성을 상실 | 신뢰도 낮춤·운영 추천 보류; 구간만 넓혀 합격 금지 |
| ADJ-F6 | 현장 switchback 또는 신뢰할 만한 개입 추정에서 의미 있는 반대 효과, 또는 carryover 가정 실패 | 정책 효과 예측 반증/재설계; 식별 실패만으로 효과 방향 자체를 반증했다고 하지 않음 |
| ADJ-F7 | 실제 데이터 부족, 실제 비중·위험 허용폭·정책 효과 식별 not found 또는 CI가 경계와 겹침 | 미확정, 통과로 집계 금지 |
| ADJ-F8 | 공유 기준판이나 기간을 중복 독립 표본으로 세는 분석, 사후 HOLD 재튜닝, 미래 정보 사용 | 해당 추론 무효; 새 독립 HOLD에서 재시험 |

실제 자동 배포는 최소 위험 조건과 현장 승인에 종속한다. 위 실패 규칙은 이웃 분야의 COU·변동폭·입력 불확실성·시간 간섭·분포 이동 방법의 P 합성이다. 근거: https://www.fda.gov/media/154985/download ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://doi.org/10.1287/opre.2022.2375 ; https://jmlr.org/papers/v25/22-1218.html ; https://doi.org/10.1287/mnsc.2022.4583 .

## 9. 지식베이스에 추가할 주장 단위의 필드

기존 Q124-V1의 evidence/claim schema에 다음의 차분만 추가한다(P). 근거의 의미를 명확히 하기 위한 설계로, 특정 표준이 이 필드명을 의무화하지 않는다.

| 새 필드 | 값/의미 |
|---|---|
| context_of_use_id, model_influence, consequence, risk_signoff | 사용 목적별 위험과 모델 의존도, 승인자 |
| error_budget_by_decision, margin_source | KPI별 오차가 실제 정책 손실과 어떻게 연결되는지 |
| profile_bin, representative_episode, observed_variability_source, critical_periods | 조건별 실측 변동폭 및 중요 병목 구간 |
| forecast_origin, forecast_horizon, residual_lags, residual_mode | open-loop vs one-step, 잔차·입력 반응 |
| theta_version, input_data_version, input_resample_cluster, inner_seed, variance_components | 입력 오차와 MC 오차의 계층 |
| random_stream_schema, paired_vector_id, shared_baseline_family | 외생 충격 coupling과 기준판 공유 |
| population_vs_benchmark, normalization_scale, tail_gate | benchmark IQM, 실제 기대 비용, 꼬리 위험 분리 |
| proposal_distribution, target_distribution, weight_source, ESS_weight, support_check | 희귀 과대표집의 정정 가능 여부 |
| coverage_type, alpha, interval_width, drift_epoch, calibration_window | 한계 coverage·층별·시간별과 보정 이력 |
| assignment_schedule, assignment_prob, interference_scope, carryover_m, effect_identification | 실제 개입 여부, 추정 가능 조건 |
| sequential_plan, look_count, candidate_family | 선택 후 분석과 중간 판단의 오류 계획 |
| holdout_epoch, evidence_access, invalidation_event | 재검증에 필요한 시간/판/조건 변경 및 실패 |

근거: https://www.fda.gov/media/154985/download ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm ; https://doi.org/10.1287/opre.2022.2375 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://doi.org/10.1214/20-AOS1991 ; https://doi.org/10.1287/mnsc.2022.4583 ; https://jmlr.org/papers/v25/22-1218.html .

## 10. 조사 한계 및 적용 우선순위

이번 조사에서는 기존 webgpt.md의 원문을 GitHub로 조회하고 제목·URL 목록 및 내용을 검토하였다. 원본 전체 반환이 화면에서 일부 잘렸으나 제목과 출처 목록은 다시 추출하였다. VDI, Sargent, 기존 제조 산업 사례의 반복은 최소화했다. 2021–2026년에 해당하는 자료를 중심으로 검색하고, FHWA 2019 및 ASME V&V 40-2018은 후속 방법의 대비 기준으로 포함했다. 검색은 주로 영어 자료이며 모든 2026년 문헌의 체계적 전수조사가 아니다.

FDA 공개 가이던스, FHWA 온라인 본문, 의료 사례 원문 표, NASA 공식 표준/핸드북 페이지, 학회·저널 공식 초록, 데이터/소프트웨어 공식 페이지를 이용했다. 일부 유료 논문, Nature·Wiley·MDPI 및 다른 발행사 직접 열기에서 제한이 있었으므로 확인하지 못한 정량 결과와 원문 조건은 not found로 표시했다. NASA 표준·핸드북 전문 전체 및 VDI 유료 본문은 열람하지 않았다. 일부 PDF 기반 자료는 검색 제공 초록에 한정했다. 실제 파일 데이터의 다운로드, 데이터 재분석 및 코드 실행, 실제 OEM 운영 로그, 독립적인 실제 정책 효과의 확보는 하지 못했다.

P 수식·합성 예시·시간 구간·R/M·위험 등급·실험 후보 B는 사용자 명시 승인 없이 제안한 선택이다. 실제 공장의 허용오차와 운영 계약을 대체하지 않으며 프로젝트 책임자와 검토한다. 주요 수치나 사례의 출처는 각 표와 단락에 적었다. 외부 사례에서 보고된 값은 그 문헌에서의 관측/모형 결과이며 원자료 재현 결과가 아니다.

도입 순서 제안: (1) 공유 기준판과 난수 키를 보존하고 장부 불변식 확인, (2) 실측 병목/잔차/변동폭을 추가하여 운영 검증 강화, (3) input UQ와 benchmark 프로파일, (4) 가중치 확보와 희귀 원인 별도 위험 관문, (5) 실제 운영 승인 및 자료 확보 후 switchback 또는 독립 개입 추정, (6) 운영 중 예측구간·drift 재검증. 실측 데이터 없이 도입 5의 결과를 만들 수 없다.

## 11. 최종 대응표 — 이웃 분야 관점이 TAKT에서 바꾸는 것 → 근거 URL

| ID | 이번 관점으로 바꿀 사항 | 근거 URL(전체) |
|---|---|---|
| ADJ-01 | 목적별 위험·모델 영향도에 맞는 별도의 합격 관문 및 책임자 | https://www.fda.gov/media/154985/download ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009 |
| ADJ-02 | 고정 % 외에 실제 조건별 변동폭·병목 시작/해소·편향의 네 가지 검사 | https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm |
| ADJ-03 | 실제 이동·도크·SKU 관측으로 집계 KPI의 비식별성을 교차 점검 | https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/year/2024/docId/114180 ; https://arxiv.org/abs/2409.19090 ; https://doi.org/10.1016/j.trc.2023.104311 |
| ADJ-04 | 희귀 지각·결품 지속시간 임계치의 절대 차이와 위험비, 실제 독립 기간 평가 | https://doi.org/10.1177/00469580251335799 |
| ADJ-05 | 제어계처럼 예측 지평별 잔차·과거 입력의 상관을 점검 | https://la.mathworks.com/help/ident/ug/what-is-residual-analysis.html |
| ADJ-06 | 입력 분포 추정 불확실성과 MC 반복 변동을 분리하여 정책 순위 민감도 평가 | https://doi.org/10.1287/opre.2022.2375 ; https://informs-sim.org/wsc24papers/inv219.pdf |
| ADJ-07 | 공통 난수의 의미 기반 스트림 및 공유 기준판 벡터를 보존 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt |
| ADJ-08 | 중간 결과로 시드를 추가·정지할 때 사전 순차 오류 계획 | https://doi.org/10.1214/20-AOS1991 ; https://arxiv.org/abs/1810.08240 |
| ADJ-09 | 고정 판 benchmark의 IQM·프로파일과 실제 모집단 가중 평균을 분리; 미사용 조건 검증 | https://proceedings.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html ; https://github.com/google-research/rliable ; https://proceedings.mlr.press/v139/koh21a.html |
| ADJ-10 | 과대표집 고장에 실제 likelihood ratio가 있을 때만 배포 위험 추정; 꼬리 별도 안전 계약 | https://doi.org/10.1038/s41586-023-05732-2 ; https://www.nature.com/articles/s41467-024-49194-0 |
| ADJ-11 | 보정된 예측구간을 운영 중 검사하되 폭·층별 실패·drift를 함께 보고 | https://proceedings.neurips.cc/paper_files/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://jmlr.org/papers/v25/22-1218.html ; https://proceedings.mlr.press/v230/jonkers24a.html |
| ADJ-12 | 실제 A/B 배정 단위를 네트워크-기간으로 설계하고 carryover를 추정·검사 | https://doi.org/10.1287/mnsc.2022.4583 ; https://doi.org/10.1287/mnsc.2023.03818 |
| ADJ-13 | 무작위화 불가하면 독립 실측 패널의 SDID 등 인과 식별 검토; 자료 없으면 not found | https://doi.org/10.1257/aer.20190159 ; https://www.nber.org/papers/w25532 |
| ADJ-14 | 도로 실측, 의료 이벤트 demo, OR/ML 분석 구현의 증거 층위를 분리하고 접근 약관 기록 | https://github.com/I24-MOTION/I24M_documentation ; https://eclipse.dev/sumo/docs/ ; https://physionet.org/content/mimic-iv-ed-demo/2.2/ ; https://github.com/simopt-admin/simopt ; https://github.com/google-research/rliable |
