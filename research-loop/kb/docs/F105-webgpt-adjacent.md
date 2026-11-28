---
id: F105-webgpt-adjacent
question_id: F105
domain: factory-sim
source: webgpt-adjacent
title: 관리값 권고의 비용과 공정 편차
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 최적값 단계에서 에너지·비용과 대안을 함께 평가
---
# F105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F105 심화 보고서 — 다른 산업에서 배우는 공정 목표값 선택: 다충실도 탐색, 품질 안전 필터, 지연 피드백 및 재현 가능한 제어 비교

조사 기준일: 2026-11-29. 범위: 2021–2026년 원저 연구를 중심으로 건물·열관리, 폐수처리, 화학 합성 및 배터리 소재, 로봇 제어, 통계·기계학습, 생산공학의 인접 방법론을 비교한다. Deep Research 미사용. 본 보고서는 실제 장비의 공정 인증서 또는 안전 레시피가 아니다.

선행 보고서 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F105/webgpt.md (master, 읽은 blob SHA c3966d0697040e4b281e18e58b1aaf0bb46d94aa). 선행 원문에 있던 반도체 CMP/식각 R2R, EWMA, DOE/RSM, 경제적 MPC 기초, 공정능력, ISO 에너지 기준, 사출·절삭 사례 및 합성 EWMA 실험은 반복하지 않는다. 아래의 주요 외부 연구와 자료는 선행 파일의 URL 목록에 없었던 것들이다. 동일 문제의 관측 단위 및 판정 지표는 일관성을 위해 다시 정의하되, 새 연구의 기여와 적용 경계에 집중한다.

## 0. 핵심 결론

**권고: AMS의 목표값 선택에 '빠른 후보 선별 → 독립 제약 확인 → 실행 또는 보류 → 지연 결과에 따른 모델 갱신' 구조를 도입하고, 서로 다른 공정의 원자료 및 시뮬레이션을 구분하는 공통 검증 계약을 만든다.**

- 제어 관점: 품질 허용대역의 중심을 정확히 추종하는 것과, 대역을 지키며 운전비를 최소화하는 것은 별개다. 건물 제어의 BOPTEST는 에너지, 허용 온도 이탈의 크기·시간, 계산시간을 동시에 평가한다. 이웃 산업의 비교 체계는 TAKT의 공통 물리 엔진 및 AMS에도 직접 옮길 만하다. Blum et al. (2021), Journal of Building Performance Simulation, 14(5), 586–610, https://doi.org/10.1080/19401493.2021.1986574 .
- 실측 관점: 건물의 목표 온도 변경 실험, 화학의 연속 흐름 합성 실험은 목표값 조정이 실제 결과를 바꿀 수 있음을 보여준다. 그러나 건물의 쾌적도, 합성 반응 수율과 반도체 최종 양품률은 서로 다른 결과변수다. 절감률의 직접 전이는 금지한다. Pergantis et al. (2024), Applied Energy 362가 아니라 논문 식별자 122820(권수는 아래 서지 참고), https://doi.org/10.1016/j.apenergy.2024.122820 ; Dunlap et al. (2023), Chemical Science 14, 8061–8069, https://doi.org/10.1039/D3SC01303K ; Jeong et al. (2025), Buildings 15(24), 4568, https://doi.org/10.3390/buildings15244568 .
- 탐색 관점: 배터리 설계 연구는 서로 다른 비용·정확도의 실험을 비동기적으로 결합하며, 기계학습 연구는 확률적 지연이 있는 평가에서 다음 질의를 선택하는 문제를 정식화했다. 따라서 한 번의 정밀 what-if 결과가 나올 때까지 후보 생성 전체를 멈추는 방식은 재검토할 수 있다. Folch et al. (2023), Computers & Chemical Engineering 172, 108194, https://doi.org/10.1016/j.compchemeng.2023.108194 ; Verma, Dai & Low (2022), ICML, PMLR 162, 22145–22167, https://proceedings.mlr.press/v162/verma22a.html .
- 위험 관점: 2026년 폐수처리 모의실험은 품질 여유와 복구 가드를 활용하여 일부 시나리오에서 이탈을 피했지만, 센서 잡음·구동기 불일치·새 교란에서 안전성이 저하됐다. 따라서 대리모델의 높은 예측 정확도 또는 학습 시나리오의 이탈 0건은 자동 채택의 근거가 아니다. Ren, Cao & Zhao (2026), Water Environment Research 98(8), e70520, https://doi.org/10.1002/wer.70520 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ .
- 통계 관점: 실제 과거 행동 범위 밖의 목표를 로그만으로 평가하는 문제는 일반적으로 추가 가정이 필요하다. 정책이 선택한 적 없는 설정의 개선을 점 추정치로 확정하지 않는다. Khan, Saveski & Ugander (2024), ICML, PMLR 235, 23734–23757, https://proceedings.mlr.press/v235/khan24b.html .

근거 수준: **확립**은 명시적 정의·수학 결과 또는 해당 실험에서 실제 관측한 사실, **조건부**는 특정 모델·실험환경 또는 가정 아래 성립한 결과, **제안**은 이를 우리 엔진에 옮긴 설계, **not found**는 이번 조사에서 검증 가능한 자료를 확보하지 못한 항목이다. 전체 12단계 반도체 라인에 적용했을 때 목표값 선택 개선으로 실제 해결률이 얼마나 상승하는지: not found.

### 0.1 우리 문제의 병목과 이번 조사 범위

프로젝트 내부 잠정값(외부 연구 결과가 아님): 62개 고정 시점 및 81개 채점 가능 사건에서 감지 59/65, 정확 설비 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 해결 0/81. 정답 설비 직접 정비 시 5/5 물리 해소, 최상위 의심 설비 정답 16/92. 정밀 평가 1회 약 79초, 결정 예산 120초. 소모품은 추가 행동이 남지 않은 경우가 있으며 사람·사고·차량은 자연 종료가 빠르다. 출처: 사용자 제공 F105 질문, 프로젝트 01-FACTORY-SIM-BRIEF.md(2026-11-28, 내부 문서, 외부 공개 URL 없음); 선행 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F105/webgpt.md .

한 번의 목표값 선택은 이미 특정 공정에서 변경 가능한 입력이 있고, 품질 또는 에너지의 물리 반응을 설명할 모델·자료가 있는 문제로 한정한다. 고장 설비 찾기, 정비 실행, 소모품 수명, 작업자·차량 이벤트 종료는 다른 행동군이다. 이를 목표값 탐색 성과와 혼합하지 않는다. 단계별 분모가 다르므로 진단 퍼널의 수치를 곱해 종단 성공확률로 해석하지 않는다.

현재 기준판을 기준 행동 a0로 두고 승인된 입력, 장비 인터록, 고객 품질 규격, 측정 지연을 고정한다. 사용자가 실제 제품별 규격, 에너지 계측 범위, 승인된 입력 변경 폭을 제공하지 않았으므로 이들의 구체 수치는 not found. 아래의 제안식과 시험용 수치는 실제 레시피가 아니다.

## A. 다른 산업에서 결정하는 것은 무엇인가

| 산업/연구 | 관측 단위와 조절 대상 | 결정 전에 알 수 있는 정보 | 이후 확인하는 결과 | 우리에게 옮길 핵심 / 옮기지 못할 것 |
|---|---|---|---|---|
| HVAC / BOPTEST | 건물·제어 간격, 온도 목표·밸브 등 | 현재 계측, 허용된 외생 예보, 기준 제어기 | 에너지, 온도·IAQ 이탈, 비용, 계산시간 | 시험 API와 허용대역 지표 / 건물 면적을 제품 분모로 그대로 사용 불가. https://doi.org/10.1080/19401493.2021.1986574 |
| 폐수처리 | 2 h 제어 구간, 산소 전달계수 KLa(d^-1) | 현재 방류 질소/DO, 후보 일정, 시간·문맥 | 8 h 미래 품질 위험과 이후 방류 NH4-N | 품질 위험 여유 기반 선별 및 복구 / 현장 환경규제 및 생물반응 계수 직접 전이 금지. https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ |
| 연속 화학 합성 | 한 실험 조건, 온도·체류시간·조성 | 완료 실험의 분석값과 승인 범위 | NMR 수율과 생산속도, STY | 다목적 Pareto 전선과 사람이 승인하는 범위 / 수율%를 양품률로 치환 불가. https://doi.org/10.1039/D3SC01303K |
| 배터리 소재 | 설계 실험과 측정 충실도 | 완료한 실험, 진행 중인 실험, 선택 가능한 평가원 | 코인셀·파우치셀 성능 | 비용이 다른 평가원의 결합 / 두 종류의 결과가 항상 같은 순위라는 가정 금지. https://doi.org/10.1016/j.compchemeng.2023.108194 |
| 로봇 | 제어 정책 파라미터 및 동적 상태 | 안전한 초기 정책, 상태, 학습된 안전/복구 정보 | 성능, 제약 위반·복구 가능성 | 복구 정책 및 상태 기반 안전 판정 / 불량 가공품은 복구 가능 상태가 아닐 수 있음. https://doi.org/10.1016/j.artint.2023.103922 |
| 통계·정책평가 | 문맥-행동-결과 자료 | 과거 정책 및 관측 가능한 문맥 | 정책의 반사실적 기대 결과 | 관측 지지집합과 불확실성 구간 / 미래 검사나 숨겨진 원인을 설명변수로 사용 금지. https://proceedings.mlr.press/v235/khan24b.html |

### A1. AMS 행동의 조작적 정의

다음은 이번 보고서의 새 운영 계약이다. 행동을 단순히 목표 숫자 하나가 아니라

$$a_k=(m_k,p_k,r_k,u_k,\ell_k,t_k^{apply},t_k^{expire})$$

로 기록한다. m은 장비/챔버, p는 제품/레시피, r은 출력 제어 목표(해당 품질 또는 제어량 단위), u는 직접 조절 입력(예: W, °C, Pa 등 성분별 물리 단위), ℓ은 평가 충실도(저비용 모델/정밀 모델/실측, 범주), 적용·종료 시각은 물리 시간이다. 한 개 행동의 원칙적 관측 단위는 장비×제품군×작업(run)×결정 시각이다. 최종 채점은 고유 제품 ID 기준이며, 같은 제품의 여러 계측행은 여러 제품이 아니다.

결정 시각 τ에서 정보집합:

$$I_\tau=(x_{\mathrm{obs},\le\tau},u_{\le\tau},D_{\mathrm{arrived},\tau},P_{\mathrm{pending},\tau},C_\tau,\mathcal U_\tau).$$

x는 관측된 상태 및 센서, D는 결과가 도착한 과거 실험, P는 실행됐으나 결과가 도착하지 않은 평가의 ID·적용값·시각(결과값 아님), C는 승인된 문맥/안전규칙, U는 당시 가용한 행동 집합이다. 미래의 고장 정답, 미래 수명 및 검사 결과는 평가자 전용이다. 비동기 BO의 pending 개념은 Verma et al. (2022) https://proceedings.mlr.press/v162/verma22a.html 및 Folch et al. (2023) https://doi.org/10.1016/j.compchemeng.2023.108194 에서 가져왔으며, 이 스키마 자체는 우리 시스템을 위한 제안이다.

권고: 정보간격 추정(센서 샘플 시간)과 의사결정 간격(레시피 변경 가능 시점), 결과 지연(검사 완료까지 시간), 평가 시간(컴퓨터 계산시간)을 서로 다른 네 시계로 취급한다. 어느 것도 다른 시계의 대용으로 사용하지 않는다. 79초는 물리 공정의 응답시간이 아니라 내부에서 측정한 계산시간이다.

## B. 이웃 분야의 방법론과 전이 여부

### B1. 제어 — 건물의 zone 제어·성과 비교를 공정에 옮긴다

Blum, Arroyo, Huang, Drgoňa, Jorissen, Walnum, Chen, Benne, Vrabie, Wetter & Helsen (2021), “Building optimization testing framework (BOPTEST) for simulation-based benchmarking of control strategies in buildings”, Journal of Building Performance Simulation 14(5), 586–610, https://doi.org/10.1080/19401493.2021.1986574 ; 저자 및 서지 확인 https://bies.lbl.gov/publications/building-optimization-testing .

BOPTEST는 건물 모델, 기본 제어기, 제어점 읽기/쓰기 인터페이스, 테스트 시나리오와 KPI 계산을 함께 제공한다. Modelica/FMI 및 컨테이너 기반으로 제어기를 비교하는 구조는 공통 물리 엔진에도 적합하다. 개별 KPI를 제공하지만 전체 제어기에 통용되는 단일 순위는 정하지 않는다. 공식 설명: https://www.energy.gov/cmei/buildings/boptest-building-operations-testing-framework ; https://ibpsa.github.io/project1-boptest/ .

논문의 온도 불쾌 지표를 단순화하면

$$K_{\mathrm{dis}}={1\over Z}\sum_{j=1}^{Z}\int_{t_0}^{t_f}\big[(T_j-T_j^+)_{+}+(T_j^--T_j)_{+}\big]dt,$$

$$(v)_+=\max(v,0).$$

T는 구역 온도(K 또는 °C, 차이는 K), T^-와 T^+는 시변 허용한계, Z는 구역 수, 시간 단위는 h, 지표는 K·h/구역이다. 면적 A(m²), 전력 P(kW)일 때 에너지 지표는 E/A이며 E=∫Pdt(kWh), 계산시간 지표는 평균 $(1/N)\sum_k t_k^{compute}/\Delta t_k^{control}$ (무차원)이다. 출처: 논문 3.4절 https://www.tandfonline.com/doi/full/10.1080/19401493.2021.1986574 .

**전이 제안:** 품질의 불만족 거리와 빈도를 분리한다. 연속 상태의 규격 이탈 심각도는

$$V_j=\sum_k[(y_{jk}-U_j)_+ +(L_j-y_{jk})_+]\Delta t_k,$$

로 기록한다. V의 단위는 해당 물리량×시간(예: K·h, Pa·s)이다. 제품별 CD 규격 이탈처럼 이산 검사 결과라면 시간 적분 대신 고유 제품당 이탈 여부를 사용한다. 한 제품에서 심한 이탈 1건과 가벼운 이탈 10건이 같은 평균거리라고 같은 OOS 빈도는 아니다. 허용대역은 승인된 내부 제어 구간을 의미하고, 외부 고객 규격을 완화하는 방식으로 에너지 절감을 만들어서는 안 된다.

우리 계산 KPI는 $R_{time,k}=t_k^{compute}/120s$, 지연 초과율은 $N(t_k^{compute}>120s)/N_{decisions}$. 내부 값으로 현재 정밀 1회 79/120 ≈ 0.658, 직렬 2회 158/120 ≈ 1.317이다. 정밀 한 번을 쓰고 남는 41초는 고정 지연과 모든 오버헤드를 무시한 최대 잔여시간일 뿐 실제 보장시간이 아니다. 이 숫자의 근거는 사용자 내부 측정, BOPTEST는 계산시간 비율이라는 평가 구조의 근거다.

### B2. 화학공정 제어 — 품질 제약을 독립적으로 지키는 상하위 제어기

Krishnamoorthy (2024), IFAC-PapersOnLine 58(14), 893–898, “ECCBO: An Inherently Safe Bayesian Optimization with Embedded Constraint Control for Real-Time Optimization”, https://doi.org/10.1016/j.ifacol.2024.08.450 ; 확장 논문 Krishnamoorthy (2025), Journal of Process Control 152, 103467, https://doi.org/10.1016/j.jprocont.2025.103467 .

이 방법은 빠른 제약 제어와 느린 경제 최적화 사이의 역할 분담을 이용한다. 2024 논문은 Williams–Otto 반응기 벤치마크, 2025 논문은 여러 예제에서 접근을 검토한다. 정상상태에서의 제약 실현 가능성을 제약 제어기로 확보하는 방법이지 모든 공정 과도상태에서 제품 불량 0건을 보장하는 방법은 아니다. 2025 논문에 따르면 자료는 요청 시 제공되므로 즉시 내려받을 원시 데이터: not found.

AMS식으로 아래 두 층을 제안한다(논문 수식의 직접 인용이 아닌 적용식).

$$r^\star=\arg\min_{r\in\mathcal R} \widehat C_{\mathrm{steady}}(r),\qquad
u_k=\operatorname{shield}(u_k^{suggest},\hat x_k,\mathcal X_{\mathrm{safe}}).$$

r은 상위 목표, R은 승인된 목표 집합, C는 예측 정상운전 비용(통화/run 또는 통화/h 중 하나로 정의), u는 실행 입력, x는 현재 상태 추정, Xsafe는 물리 안전 집합이다. 예측 안전 필터의 간단한 예:

$$\operatorname{shield}(v,x)=
\arg\min_{u\in\mathcal U(x)}\|W(u-v)\|_2^2,\quad
g_j(F(x,u,w))\le 0\quad \forall w\in\mathcal W,\ \forall j.$$

F는 다음 상태의 모델, W는 입력 단위 역수로 정규화하는 가중치 행렬, g는 제약 함수(예: 압력-상한, Pa), W 집합은 검증된 교란 범위. 실행 가능한 해가 없으면 승인된 기준·정지 또는 수동 조치로 보낸다. 다음 상태 한 단계만 안전하다고 전체 배치의 안전성을 증명할 수 없으므로 실장에서는 필요한 예측 구간과 복구 가능성을 확인해야 한다. 이 식은 제안이며 실제 Xsafe, W의 범위: not found.

특히 결과가 한참 뒤에 도착하는 비가역적 반도체 제품 특성(CD, 접착 불량 등)은 빠른 피드백으로 회복할 수 있는 압력이나 온도와 다르다. 하드 인터록이 정상이어도 제품 품질 불량이 발생할 수 있다. 이 차이를 무시하고 ECCBO의 정상상태 제약 보장을 반도체 합격률 보장으로 해석하지 않는다.

### B3. 폐수처리 — 값싼 대리모델의 품질 위험 여유를 활용한다 (2026)

Hongyang Ren, Junfu Cao, Wen Zhao (2026), “XGBoost-Assisted Effluent Ammonium Buffer-First Aeration Scheduling for Wastewater Treatment Under Influent Disturbances: A BSM2 Study”, Water Environment Research 98(8), e70520, 2026-08-05, https://doi.org/10.1002/wer.70520 ; 원문 및 표·보조자료 https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ .

연구는 BSM2 롤아웃에서 미래 최대 방류 암모늄 농도, 규격 이탈 위험 및 폭기 유연성을 학습했다. 후보 제어 일정에 대한 위험을 예측하고, 현재 여유가 작거나 안전한 후보가 없을 때 복구 규칙이 개입한다. 학습 자료는 실제 하수처리장 계측이 아니다.

본 문제에 적용하는 여유 정의:

$$B_j(a)=\min\{U_j-\widehat y^{max}_j(a),\widehat y^{min}_j(a)-L_j\}.$$

L,U는 품질 규격, 예측 최대·최소는 지정한 다음 작업/시간 구간 내 예측 출력, B는 y와 같은 단위다. 추정 오차에 대한 보수적 여유 m_j를 빼서

$$a\in S_\tau\Longleftrightarrow a\in\mathcal U_\tau,\quad B_j(a)\ge m_j\quad\forall j,$$

인 후보만 통과시킨다. 이 양방향 식은 우리 사례의 확장이고, 폐수 논문의 암모늄 제한은 상한형이다. 출력이 명확히 제품별 확률이라면 대신 위험 상한을 검사할 수 있다. 이를 위해 위험 보정용 독립 자료를 남겨야 한다. m_j의 실측 보정값: not found.

실험적으로 매우 중요한 수치: 동일 논문의 72 h 결정론적 모의 비교에서 평가 제약은 NH4-N 4.0 mg N/L, 외부 결정 간격 2 h, 내부 적분 간격 0.25 h, 예측 구간 8 h이다. 논문 표 2의 고암모늄 쇼크에서 기준 KLa=120 d^-1의 규격 이탈은 8.33%, 안전 지향 KLa=150은 0%, 가격 위주의 정책은 25%, 가드 결합 정책은 0%였다. 하지만 센서 잡음 및 구동기 불일치가 결합된 고암모늄 조건에서 가드 정책의 이탈률은 7.22%로 상승했고, 보수적인 임계값에서는 3.89%로 감소했다. 분모의 정확한 원시 샘플 식별자를 ZIP으로 대조한 결과는 not found(이번 조사에서 ZIP을 실행하지 않음). 논문의 수치를 제품 불량%로 해석하지 않는다.

이 사례가 AMS에 주는 교훈은 고가 정밀 평가를 늘리는 것만이 아니다. (i) 특정 시점의 공통 초기상태에서 여러 행동의 결과를 모으고, (ii) 같은 초기상태의 후보들을 학습과 평가 양쪽에 흩뿌리지 않으며, (iii) 위험 여유에 따라 검색을 보류하고, (iv) 보류·복구 조건까지 스트레스 테스트한다. 표준 정상조건의 성능이 높아도 입력 실제 적용값이 명령과 다르면 보증을 철회해야 한다. 출처: 위 논문 2–3절 및 보조자료 안내.

### B4. 기계학습·실험계획 — 79초 what-if를 다충실도 및 비동기 선택 문제로 바꾼다

Folch, Lee, Shafei, Walz, Tsay, van der Wilk & Misener (2023), “Combining multi-fidelity modelling and asynchronous batch Bayesian Optimization”, Computers & Chemical Engineering 172, 108194, https://doi.org/10.1016/j.compchemeng.2023.108194 ; 저자 원고 https://arxiv.org/abs/2211.06149 ; https://spiral.imperial.ac.uk/entities/publication/d668c641-dd78-4298-84bb-3f5a9c77cf9a .

이 논문에서 코인셀에 의한 근사를 파우치셀의 성능 최적화 문제와 결합한다. 비동기 다충실도 BO는 저충실도 및 고충실도 실험의 비용, 완료시각, 관측 정보의 차이를 활용한다. 특정 벤치마크에서 단일 충실도 배치 및 순차 다충실도보다 개선을 보였다는 결과이지, AMS에서 정밀 평가가 실제로 몇 초로 감소하는지에 대한 근거는 아니다. 저자 페이지의 구체 실행 비용·비용대비 우월성 수치를 독립 재현한 결과: not found.

우리 적용을 위한 설명용 다충실도 모델:

$$f_H(a,c)=\rho f_L(a,c)+\delta(a,c),$$

f_H는 고충실도 예측 결과, f_L은 저충실도 예측, 둘은 동일한 평가량 및 단위(예: kWh/양품 또는 품질 nm), ρ는 무차원 보정계수, δ는 충실도 간 잔차(동일 물리 단위), c는 상태/제품 문맥. 이 식은 전이 설계의 예이며 Folch 논문의 정확한 모델식을 그대로 옮겼다고 주장하지 않는다. 고충실도 또한 실측과 다르다. 검증은 저↔고, 고↔실측 두 수준을 따로 해야 한다.

예산형 획득함수 예:

$$A(a,\ell)={\mathbb E[\text{최종 결정 손실 감소}\mid I_\tau,a,\ell]\over \hat t_\ell(a)}.$$

분자는 기대 개선 정보가치(통화 또는 정규화 손실), 분모는 예상 계산시간 s. 단위는 통화/s 또는 1/s. 점수가 크더라도 품질 하드 제약을 통과하지 않으면 실제 적용할 수 없다. 저충실도에서 안전으로 예측된 후보도 정밀 수준에서 거부할 수 있어야 한다. 평가 진행 중인 후보의 불확실성은 그대로 남겨 두며 완료된 것처럼 학습하지 않는다.

Verma, Dai & Low (2022), “Bayesian Optimization under Stochastic Delayed Feedback”, ICML 2022, PMLR 162:22145–22167, https://proceedings.mlr.press/v162/verma22a.html . 확률적인 평가 지연에서 다음 실험을 고르는 BO를 제시하고 가정하에 sublinear regret를 분석한다. 원리 설명을 위한 간단한 regret 정의(최소화)는

$$R_T=\sum_{k=1}^T[f(a_k)-f(a^\star)],$$

T는 평가 횟수, f는 같은 문제의 비용, a*는 비교 최적 행동. R_T의 단위는 비용 단위이고 R_T/T→0은 장기 평균 regret가 감소한다는 뜻이다. 이 조건은 임의의 비정상 고장, 안전제약, 결과가 늦을수록 불량 가능성이 커지는 informative delay, 120초 단발 문제의 안전성을 보장하지 않는다. 원 연구의 구체 정리 가정 및 상수는 학회 초록 범위 이상으로 이번 조사에서 검증하지 못했다(not found).

**AMS 예산 계약:** 후보 수를 top-5처럼 고정하지 말고 승인 집합 내에서 저렴한 평가, 실패 위험과 시간의 상한을 사용한다. 예산 내 검증할 후보가 없으면 hold. 정밀 평가 1개와 baseline의 비교는 동일 초기상태의 검증된 replay를 재사용할 때만 가능하다. 동시 평가나 비동기 대기열은 엔진 자원, 버전, 상태 격리가 실제로 확보된 경우에만 도입한다. 사용자 환경에서 병렬 실행의 실측 처리량, 상태 복원 비용, 후보별 비용분포: not found.

### B5. 화학 합성 — 다목적 전선과 사람의 승인

Dunlap et al. (2023), “Continuous flow synthesis of pyridinium salts accelerated by multi-objective Bayesian optimization with active learning”, Chemical Science 14(30), 8061–8069, https://doi.org/10.1039/D3SC01303K ; 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10395269/ .

이 연구는 연속 반응의 수율과 생산속도를 함께 탐색했으며, 초기 반응 범위를 확장할 때 연구자가 열분해 가능성을 확인하고 온도 상한을 설정했다. 실험에서 반응 온도, 체류시간, 조성에 따른 결과를 비교한다. 후보 선택을 알고리즘에 맡겼어도 실험 범위를 설정할 책임까지 자동화한 것은 아니다.

최소화 벡터 $F(a)=(e_{good},q_{OOS},-G)$에 대해, a가 b를 지배한다는 뜻은

$$F_i(a)\le F_i(b)\quad\forall i,\qquad F_j(a)<F_j(b)\quad\exists j.$$

지배되지 않는 실행가능 후보를 Pareto 전선으로 남긴다. $e_{good}$는 kWh/양품, $q_{OOS}$는 무차원 비율, G는 양품/h이다. 품질과 에너지에 단일 가중치를 부여하기 전에 현장 승인자가 제약을 확정한다. 에너지·양품수·처리량의 벡터를 보여주되 안전하지 않은 후보를 '좋은 절충안'이라고 표시하지 않는다.

정확한 공정 에너지 대신 화학의 생산속도를 사용한 연구이므로, Pareto 계산은 전이되지만 반응 수율 수치와 반도체 에너지 절감 계수는 전이되지 않는다.

관련 실제 계측 충실도 비교: 같은 연구는 60 MHz와 400 MHz NMR 자료에 기반한 전선의 예측을 비교했고, 낮은 충실도의 자료를 이용한 경우 실험 데이터의 전선과 예측 hypervolume의 차이가 12%라고 보고했다. 이는 낮은 충실도의 계측이 특정 문제에서 유용할 수 있다는 증거이나 12%가 제품 개별 오차나 범용 허용 기준이라는 뜻이 아니다. 출처: https://doi.org/10.1039/D3SC01303K .

### B6. 로봇 안전 탐색 — 회복 가능성을 먼저 정의한다

Sukhija, Turchetta, Lindner, Krause, Trimpe & Baumann (2023), “GoSafeOpt: Scalable safe exploration for global optimization of dynamical systems”, Artificial Intelligence 320, 103922, https://doi.org/10.1016/j.artint.2023.103922 . 선행 GoSafe (2021), IEEE ICRA, https://doi.org/10.1109/ICRA48506.2021.9560738 .

이 방법들은 안전 정책·복구 정책을 이용하는 탐색을 로봇 동적 제어에서 연구했다. GoSafeOpt는 가정하에서의 안전 탐색 및 전역 최적화와 로봇 팔 실험을 제시한다. 그 보증은 해당 안전집합·복구 능력·모델 가정에서 성립하며, AMS가 물리 공정에서 동일한 가정을 충족하는지 검증 자료: not found.

전이 개념(우리 정의):

$$\mathcal R_{\mathrm{recover}}=\{x:\exists\pi_b,\ \text{허용 시간 안에 }x_{\mathrm{safe}}\text{에 도달하고 그 과정의 하드 제약을 만족}\}.$$

π_b는 승인된 복구 정책. 추천 당시 상태뿐 아니라 입력 변경 후에도 복구 집합에 남을지를 검사한다. 데이터가 도착하면 중단할 수 있는 반복 제어와 이미 식각한 웨이퍼의 복구 불가능성은 구별해야 한다. AMS가 보류를 선택한 동안 제품이 계속 불량해질 수도 있으므로 기준 행동의 위험도 별도 평가한다. 기준 레시피는 성능 비교의 기준이지 무조건 안전한 fallback이라는 뜻이 아니다.

### B7. 통계·경제학 — 과거 정책의 자료에서 관측되지 않은 행동을 평가하는 한계

Khan, Saveski & Ugander (2024), “Off-policy Evaluation Beyond Overlap: Sharp Partial Identification Under Smoothness”, ICML 2024, PMLR 235, 23734–23757, https://proceedings.mlr.press/v235/khan24b.html .

관측 문맥 X, 과거 행동 A, 결과 Y, 과거 행동정책 b(a|x), 평가할 정책 π(a|x)가 주어졌다고 하자. 일단 단일 결정이며 관측 교란이 적절히 통제되고 일관성과 overlap 조건이 성립한다면 일반적인 이산 행동 중요도 가중 평가식은

$$\widehat V_{\mathrm{IPW}}={1\over n}\sum_{i=1}^n{\pi(A_i\mid X_i)\over b(A_i\mid X_i)}Y_i.$$

Y가 kWh라면 V의 단위도 kWh; OOS 지시변수이면 무차원 위험 추정치다. b=0인 영역에서 목표 정책이 양의 확률로 행동하면 해당 값은 이 방식으로 식별할 수 없다. 공정에서 한 레시피만 반복 운전한 로그를 가지고 다른 레시피의 효과를 평가할 때 정확히 이 문제가 생긴다. 연속 입력에는 밀도 및 추가 매끄러움 가정이 필요하고, 순차 제어에서는 경로의 의존성도 고려해야 한다. 식의 일반적인 overlap 쟁점과 매끄러움에 의한 부분 식별 방법의 근거는 위 ICML 논문이다.

예를 들어 조건부 평균 결과 $m(x,a)$가 알려진 거리 d에 대해 Lipschitz라면

$$|m(x,a)-m(x',a')|\le L_d d((x,a),(x',a')),$$

라는 제약을 고려할 수 있다. d가 무차원이면 L_d는 결과 단위. 관측된 영역과 미관측 영역 간 거리로 상·하한을 계산하는 연구가 위 논문에 있다. 그러나 반응 임계점, 설비 고장 전환, 인터록에서 Lipschitz 상한을 신뢰할 수 없으면 이 접근도 적용하지 못한다. 실제 AMS의 L_d 및 유효 거리 함수: not found. 따라서 로그 밖 후보에는 모델 결과·물리 실험·보류 중 하나를 표시하고 로그 기반 실측 보증으로 포장하지 않는다.

에너지와 제품 결과는 각기 분자를 추정한 후 비교한다. 정책 가치로 E와 N_good을 추정할 때 E/N_good의 비선형성을 무시하여 불량을 삭제한 평균 에너지와 바꿔서는 안 된다. 실제 결정 근거에는 관측 support, 사용한 입력 범위, extrapolation flag, 불확실성 등을 포함한다(제안).

### B8. 통계적 보정 — 2024년 conformal risk control의 제한적 사용

Angelopoulos, Bates, Fisch, Lei & Schuster (2024), “Conformal Risk Control”, ICLR 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 저자 원고 https://arxiv.org/abs/2208.02814 .

이 연구는 단조 손실함수에 대해 기대 위험을 통제하는 보정 방법을 제시한다. 교환가능한 보정 사례, bounded loss, 단조 규칙 등의 조건이 중요하다. 일반 원리를 예시하면 $L_i(\lambda)\in[0,B]$가 λ 증가에 따라 단조 비증가하는 손실(무차원 이탈/누락 비용)일 때 다음과 같은 보수 보정식을 사용할 수 있다.

$$\hat R_n(\lambda)={1\over n}\sum_{i=1}^nL_i(\lambda),\qquad
{n\over n+1}\hat R_n(\lambda)+{B\over n+1}\le \alpha.$$

n은 보정 사례 수, B는 손실 상한, α는 허용 기대 위험. 위 논문의 표준적 보정 구조를 설명하는 식이지 임의의 에너지-품질 선택 규칙에 자동 적용되는 보증은 아니다. AMS 후보 선별에서 '위험한 후보를 통과시킨 비율'을 손실로 삼되 임계값 단조성과 적절한 보정 사례를 확보해야 한다. 임계값을 변화시킬 때 전체 정책의 행동 및 후속 상태가 달라지면 최종 OOS가 반드시 단조라는 보장은 없으므로 해당 공식으로 최종 양품률을 보증할 수 없다. 신규 챔버나 급변 상태의 교환가능성 및 보정 표본 수의 충분성: not found.

## C. 2021–2026 수치 근거와 적용 한계

다음 표는 직접 연구 결과 또는 자료 공개 시 확인한 숫자다. 단위, 분모, 대상 및 모의/실측을 구별한다. 비슷한 숫자의 평균을 내어 AMS 절감률을 추정하지 않는다.

| 연도·연구 | 원 연구의 조건 및 보고 결과 | 실제 의미와 전이 한계 |
|---|---|---|
| 2021 Blum et al., J. Building Performance Simulation | 에너지 kWh/m², 불쾌 K·h/구역, 계산시간 무차원 등 | 공통 평가 틀. 반도체 에너지/양품 값은 제공하지 않음. https://doi.org/10.1080/19401493.2021.1986574 |
| 2022 Blum et al., Applied Energy 318, 119104 | 사무실 HVAC 2개월 실험에서 기존 제어 대비 약 40% HVAC 에너지 저감 보고. 모델 생성뿐 아니라 데이터 수집·설치에도 상당한 작업 필요 | 해당 건물·기간의 실측이며 공장 전체 개선율 아님. https://doi.org/10.1016/j.apenergy.2022.119104 ; https://eta-publications.lbl.gov/publications/field-demonstration-and |
| 2023 Dunlap et al., Chemical Science | 중심 조건 85°C, 체류 23 min, 조성 0.50에서 4회 seed 반응의 평균 수율 15.03%, 표준편차 1.74%p. 생산속도 평균 0.21 g/h | 화학 반응 반복 실험이지 반도체 양품률 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC10395269/ |
| 2024 Pergantis et al., Applied Energy, 122820 | 미국 인디애나 208 m² 주택, 2023년 1–3월, 외기 최저 -15°C. 일별 난방 에너지 절약 평균 19%(95% CI 13–24%), 백업열 에너지 -38%, 최고 단계 19 kW 백업열 사용 빈도 -83% | 전기저항 보조 난방의 비중과 난방 환경의 영향을 받음. 쾌적도와 칩 규격은 다름. https://doi.org/10.1016/j.apenergy.2024.122820 |
| 2025 Jeong et al., Buildings 15(24), 4568 | 울산 공공 건물 2024-07-23~28의 6일 교대 시험, 고정 531.2 kWh/3일, 적응 목표 490.3 kWh/3일, 7.7% 감소 보고; 별도 2022년 4개월 모의 9.0% | 날짜·날씨·재실자 차이와 계절, 단일 건물의 한계. 설문은 제품 검사와 다름. https://www.mdpi.com/2075-5309/15/24/4568 |
| 2026 Leyendecker et al., Frontiers in Manufacturing Technology 5:1614335 | 8개 합성 문제의 잡음/무잡음 변형을 대상으로 총 15,360개의 BO 벤치마크 실험, 설정별 성능 차이 | 저차원·연속·단일 목적·무제약 문제 중심. 실제 제약 제조 전체에 대한 최적 커널·획득함수 증거 아님. https://doi.org/10.3389/fmtec.2025.1614335 |
| 2026 Ren et al., Water Environment Research 98:e70520 | BSM2 결정론적 3조건에서 가드 정책의 피크 폭기 proxy 저감 17.86%, 9.92%, 11.11%; 센서·구동기 불일치에서 이탈 상승 | 실제 kWh 절감률이 아님. 부하·시스템·품질 여유 제한. https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ |
| 2026 Bloor et al., Computers & Chemical Engineering 109363 | PC-Gym에서 CSTR·추출·결정화 등 동적 공정의 RL과 NMPC oracle 비교 | 공개 벤치마크이며 RL에 성능 차이가 있음을 보임. 실제 제조 현장 절감량은 not found. https://doi.org/10.1016/j.compchemeng.2025.109363 |

### C1. 에너지 수치와 제약 수치를 동시에 보아야 하는 실제 이웃 사례

Ren et al. 논문 표 2–3, 고암모늄 교란 조건 일부를 비교한다. proxy는 원 논문에서 사용한 동일 모델의 폭기 지표이며 kWh로 변환하지 않는다.

| 방법 | 최대 NH4-N (mg N/L) | 이탈률 (%) | 총 폭기 proxy | 피크 폭기 proxy |
|---|---:|---:|---:|---:|
| 고정 KLa 120 d^-1 | 6.35 | 8.33 | 7200 | 4200 |
| 고정 KLa 150 d^-1 | 3.42 | 0.00 | 9000 | 5250 |
| 가격 위주 적극 조절 | 14.69 | 25.00 | 6550 | 2800 |
| 품질 여유 기반 가드 | 3.87 | 0.00 | 6117 | 3783 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ . 논문은 72 h benchmark에서 초기 조건과 유입 교란을 정의한다. 위 비교에서 기준 120에 대한 가드의 피크 proxy 감소는 (4200−3783)/4200=9.93%(원 논문 반올림 표기 9.92%). 가격 위주 팔의 피크 지표는 더 낮지만 품질 이탈은 크다. 이 수치들은 전력계로 측정한 에너지가 아니고, 분모도 반도체 양품 수가 아니다. 현장 실측 에너지/합격 방류수량: not found.

### C2. 실제 목표 변경에 의한 다목적 절충

Dunlap et al. (2023) 논문의 실험 표에서 선택된 관측 결과:

| 실험 조건 | 온도(°C) | 체류(min) | 조성 χ_pyr(무차원) | 수율(%) | 생산속도(g/h) | STY(mmol/mL/h) |
|---|---:|---:|---:|---:|---:|---:|
| 초기 탐색, 수율 우선 | 138 | 33 | 0.63 | 90.24 | 0.66 | 0.61 |
| 초기 탐색, STY 우선 | 135 | 1 | 0.63 | 9.25 | 2.22 | 2.05 |
| 확장 탐색, 수율 우선 | 156 | 29 | 0.66 | 94.48 | 0.72 | 0.66 |
| 확장 탐색, STY 우선 | 168 | 1 | 0.39 | 22.14 | 5.60 | 5.18 |
| 선택 조건 | 138 | 21 | 0.66 | 85.86 | 0.90 | 0.84 |
| 선택 조건, 분리 회수 | 138 | 21 | 0.66 | 82.97 | 0.87 | 0.81 |

원자료 표 및 실험 조건: https://pmc.ncbi.nlm.nih.gov/articles/PMC10395269/ ; https://doi.org/10.1039/D3SC01303K . STY는 반응기 부피당 시간당 생산 몰수이다. 저자들은 일부 고온에서 분해를 시사하는 NMR 선폭 변화도 보고했다. 높은 생산속도 하나만으로 최고 품질을 선택할 수 없음을 보여준다. 위 열·시간·화학조성 수치는 해당 실험에만 속하며 TAKT 레시피로 채택하지 않는다. 전기 소비량과 검사 완료 제품별 합불 원자료: not found.

### C3. 2026년 동향의 경계: 제어와 최적화가 발전해도 문제 정의가 먼저다

- Leyendecker, Gonzalez Degetau, Bata, Emonts, Schmitz & Schmitt (2026-01-08), Frontiers in Manufacturing Technology 5:1614335, https://www.frontiersin.org/journals/manufacturing-technology/articles/10.3389/fmtec.2025.1614335/full . 광범위한 구성 비교 결과는 BO의 커널·획득함수·초기 표본 구성에 민감하다는 근거다. 다만 논문 방법론 2.4의 범위는 단일 목적, 단일 점 평가, 수치형 연속 무제약 문제다. 따라서 우리처럼 승인 제약, 이산 레버, 시간 예산, 지연 결과가 있는 문제에서는 추가 검증 없이 권장 설정을 복사하면 안 된다.
- Bloor, Torraca, Sandoval, Ahmed, White, Mercangöz, Tsay, Del Rio Chanona & Mowbray (2026), “PC-Gym: Benchmark environments for process control problems”, Computers & Chemical Engineering, 109363, https://doi.org/10.1016/j.compchemeng.2025.109363 ; 2024 사전공개 https://arxiv.org/abs/2410.22093 . 여러 제어 알고리즘을 같은 물리 환경에서 비교하는 연구가 최근 제도화되는 사례다. 논문은 RL 및 NMPC oracle 간 성능 격차를 보여준다. oracle은 이상적인 모델·상태 정보를 가진 비교 대상이 될 수 있어 실운전 정책과 같은 정보집합인지 별도로 명시해야 한다. AMS에서 RL이 더 낫다는 직접 검증: not found.
- Aran Domingo, Fraile Alonso, Rius Torrentó, Agost Batalla, Barri Vilardell, Vilaplana Mayoral & Mateo Fornés (2026), “A reproducible method to generate multi-building, multi-climate HVAC operation datasets with a stochastic exploratory controller”, MethodsX 16, 103866, https://doi.org/10.1016/j.mex.2026.103866 . 기존 규칙 제어와 제한 안의 확률적 목표 변화(점프·경사·진동·유지 등)를 통해 15분 간격의 공통 형식 자료를 만드는 방법이다. 이전 설정을 반복한 로그보다 다양한 행동 범위의 물리 시험 자료를 설계하자는 제안에 적합하다. 데이터는 시뮬레이션 자료이며 현장의 실측 대체는 아니다.

## D. 공개 검증 자료: 조절값과 결과가 연결된 자료를 어떻게 사용할 것인가

원 자료에 명시된 조건, 결과의 유형, 이용 조건을 구별한다. 공개 논문이라고 원시자료와 재배포 권리까지 자동으로 공개된 것은 아니다.

| 자료 | 접근/이용 조건 | 검증에 사용할 입력·결과 | 검증하지 못하는 내용 |
|---|---|---|---|
| BOPTEST, 2021 | 코드·모델·공개 API; 수정 3-clause BSD + 개선사항 관련 추가 문단, 구성 요소별 조건 확인. https://github.com/ibpsa/project1-boptest ; https://github.com/ibpsa/project1-boptest/blob/master/license.md ; https://api.boptest.net/ | 동일 건물, 기간, 기본 제어, 명령 목표/계측 및 KPI를 비교 | 물리 반도체 정확도, 칩 양품 분모. 실시간 API 가용성·재현 결과는 이번 조사에서 실행하지 않음 |
| Dunlap 화학 합성, 2023 | Chemical Science OA 논문; ESI에 실험 조건, 데이터와 Python notebook을 제공한다고 명시. https://pubs.rsc.org/en/content/articlehtml/2023/sc/d3sc01303k ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10395269/ | 온도·체류·조성 변경과 실제 수율/STY, NMR 충실도 비교 | ESI raw 파일을 직접 실행·재배포 권리를 파일별로 검증한 결과 not found; 전력계와 합불 원자료 not found |
| PC-Gym, 2024 preprint/2026 저널 | MIT 소프트웨어. https://github.com/MaximilianB2/pc-gym ; https://github.com/MaximilianB2/pc-gym/blob/main/LICENSE ; https://maximilianb2.github.io/pc-gym/ | CSTR 등에서 목표 변화, 입력 제한, 교란, 정책 평가. 예제 노트북 제공 | 물리 실험이 아님. 에너지/제품 단위는 별도 정의·검증 필요 |
| Ren et al. BSM2, 2026 | 논문 및 Supporting Information, 5.3 MB ZIP에 코드·모델·가공 자료·그림이 있다고 명시. https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ | 기준 폭기, 조절 일정, 가드 및 학습/홀드아웃 교란, 표 2/3 비교 | full-scale 현장 실측 없음, ZIP 실행/파일별 라이선스 not found, kWh/양품 없음 |
| Jeong et al. 공공건물, 2025 | 논문 공개, 상세 에너지·운전·쾌적도 자료는 저자 요청(독점 제한). https://www.mdpi.com/2075-5309/15/24/4568 | 6일 고정/적응 온도 실험 및 측정 에너지, 설문 | 바로 내려받을 원자료 not found. 일별 날씨·재실 등 차이를 통제한 완전 동일 조건 대조가 아님 |
| KIT Living Lab Energy Campus, 2026 | Zenodo 버전 레코드 https://zenodo.org/records/21157950 ; 기관 레코드 https://publikationen.bibliothek.kit.edu/1000197784 ; 공개 페이지에 CSV 2개 및 metadata 파일 목록. 라이선스 및 다운로드 후 무결성 확인 not found | 실제 3개 건물, 2025-12-20~25 주간 21°C/야간 19°C 및 2025-12-28~2026-01-06 고정 20°C; 1 min 온도, 목표, 전력 W, 에너지 kWh, 날씨. 열유량은 B3만 | 무인·동절기·서로 다른 기간, B3 공급 목표 40°C 고정. 생산품 검사 없음. 버전별 저자·이용 조건은 레코드에서 추가 확인 필요 |
| MethodsX 확률 탐색 자료, 2026 | 코드 https://doi.org/10.5281/zenodo.18378593 ; 데이터 https://doi.org/10.57967/hf/7507 ; 논문 https://doi.org/10.1016/j.mex.2026.103866 . 세부 라이선스 not found | 15 min 시뮬레이션의 실내 온도, 외기, 냉난방 목표, HVAC 전력 | 실측 데이터가 아니며 실제 건물/제조 공정의 인과 검증은 아님 |
| Folch 다충실도 연구, 2023 | 논문 데이터 가용성에 GitHub 공개라고 명시. https://doi.org/10.1016/j.compchemeng.2023.108194 ; 저자 원고 https://arxiv.org/abs/2211.06149 | 평가 비용·충실도·지연·배터리 소재 최적화 실험 설계 | 이번 검색에서 원시자료의 정확한 repo/파일별 라이선스를 확보하지 못함(not found). 반도체 에너지와 OOS는 없음 |

PC-Gym 공식 quick-start 예제는 CSTR 농도 목표 Ca=0.85에서 0.9로 변경하고, 100 step·시뮬레이션 시간 25 및 행동 경계 [295,302]를 지정한다. 수치는 해당 예제의 입력으로만 사용하며 문서에서 확인하지 못한 물리 시간 및 온도 단위는 not found. 목표 변경 API 검증에는 좋은 출발점이다. 출처: https://maximilianb2.github.io/pc-gym/ .

**우선 활용 순서:** ① 실제 목표/전력/온도 동시 기록이 있는 KIT 자료로 상태와 지연 계측의 예측을 검증(원자료 권리·메타데이터 확인 뒤); ② BOPTEST 또는 PC-Gym에서 동일 초기상태·교란으로 정책 비교와 시간 초과 검증; ③ BSM2 연구를 참고해 상태별 위험 모델, 복구 가드 및 미사용 교란 시험; ④ 화학 ESI로 다목적 전선과 충실도 비교; ⑤ 실제 TAKT 공정의 자체 개입 시험. ①–④가 성공하더라도 ⑤의 물리 정확도를 입증한 것으로 보지 않는다.

정확히 요청한 '동일 반도체 생산라인의 문서화된 목표 변경 + 에너지 계측 + 제품별 최종 합불 + 지연 결과 + 대조군'을 모두 갖춘 즉시 공개 자료는 not found. 위 자료는 요소별 검증에 사용하는 차선책이다.

## E. 재현 가능한 비교 및 반증

### E1. 실측 공통 장부

한 개 제품에 요구되는 모든 필수 품질검사 집합 J_i가 고정되어 있다고 가정한다.

$$I_i=\prod_{j\in J_i}\mathbf 1\{L_{ij}\le y_{ij}\le U_{ij}\},\quad
N_{good}=\sum_{i\in \mathrm{complete}}I_i.$$

$$E=\sum_h\sum_{k}P_{hk}\Delta t_{hk},\qquad e_{good}={E\over N_{good}}\quad[\mathrm{kWh/양품}].$$

h는 정해진 계측 경계의 에너지 사용 장치, k는 계측 구간, P는 kW, Δt는 h. 양품은 고유 완제품 수로 집계하고 N_good=0이면 비율은 미정의·실패이다. 비전기 에너지는 단위와 환산 근거를 구분해 별도 장부로 유지한다. 제품 합격 수는 필수 검사 결과가 모두 도착했을 때만 증가한다.

$$q_{\mathrm{OOS}}={N_{\mathrm{fail,complete}}\over N_{\mathrm{tested,complete}}},\qquad
q_{\mathrm{unknown}}={N_{\mathrm{pending}}+N_{\mathrm{uninspected}}\over N_{\mathrm{eligible}}}.$$

각 N은 고유 제품 수; OOS 분자는 한 품질이라도 규격 이탈한 검사 완료 제품 수, 분모는 필수 검사 완료 제품 수. 시작 코호트에서 완제품이 되지 못한 것과 선행 폐기도 별도로 기록한다. 고정된 추적 종료까지 미판정 결과를 정상으로 채우지 않는다. 전체 양품률, 처음 검사 양품률, 양품/시간 및 미판정률도 병기한다. 정의는 AMS 적용 계약으로, 공통 평가의 구조적 근거는 BOPTEST https://doi.org/10.1080/19401493.2021.1986574 및 여러 KPI를 구별한 BSM2 연구 https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ 이다.

절약 후보 B의 에너지 우월 조건은 분모가 둘 다 양수일 때 다음과 같이 정확하게 표현된다.

$$e_B<e_A\iff {N_{good,B}\over N_{good,A}}>{E_B\over E_A}.$$

비용 최소화만으로는 에너지량 감소가 증명되지 않는다. 시간대별 전력비는 $\sum c_kP_k\Delta t_k$ (c_k는 통화/kWh)이며, 가격이 낮은 시간으로 이동만 해도 감소할 수 있다. 두 지표를 별도로 저장한다. 근거: BOPTEST 논문 에너지와 비용 KPI의 분리 https://doi.org/10.1080/19401493.2021.1986574 .

### E2. 공개 자료의 실제 수치를 이용한 재계산

Jeong et al. (2025)에서 고정 3일 에너지 531.2 kWh 및 적응 목표 3일 490.3 kWh. 산술로 총 에너지 비는 490.3/531.2≈0.923, 절감은 약 7.7%이다. 출처: https://doi.org/10.3390/buildings15244568 . 제조의 가상 대응으로 보면 양품 수의 비율이 약 0.923보다 커야 양품당 에너지도 개선된다. 이 문턱은 공개된 총에너지 수치의 산술적 변환일 뿐 건물의 양품 수가 존재한다는 뜻이 아니다. 건물 실험의 고유 양품/OOS 빈도는 not found. 실제 절감률과 설문 자료는 각기 다른 분모이므로 합치지 않는다.

BSM2 원 논문 표로는 폭기 proxy 및 암모늄 기준 이탈을 함께 비교할 수 있다(C1). 그러나 실제 kWh 및 합격 방류량이 공개 표의 해당 지표에 없으므로 kWh/합격 단위 재계산은 not found. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ . 동일 결과가 양품 분모를 가진 제조에서도 나타나는지를 다음 합성 실험으로 검토한다.

### E3. 실제 이 채팅에서 실행한 합성 반증 시험 — 위험 필터와 늦은 피드백

목적: 선행 F105의 EWMA 예제를 재사용하지 않고, 이웃 분야에서 제안한 저비용 후보 선별 및 지연 실패 가드가 잘못된 교란에서 실패할 수 있음을 검증한다. 실제 공정 계수로 추정하지 않는다. 다음 12개 작업의 결정론적 소형 모형은 저자가 구성한 fixture다. 외부 실측 수치가 아니다.

한 run 한 제품, 조절 a∈{0,1,2} (무차원 수준), 현재 가용 문맥 z∈{0,1,2}, 저비용 예측 품질 $\hat y=8+2a+z$, 실제 품질 $y=\hat y+d$ (임의 품질 단위), 에너지 $E_i=2+0.5a$ kWh/run(임의), 규격 [9,13]. d는 채점자만 아는 교란이다. 결과 도착은 개발 1 run, 홀드아웃 3 run이다. baseline은 a=1. cheap은 예측 규격에 든 최저 에너지 후보. guard는 예측에 1단위 여유를 두고, 도착한 OOS가 한 번이라도 발견되면 기준으로 돌아가 나머지 시험에서 변경하지 않는다. guard의 여유 확인은 이 예제에서 정밀 시뮬레이터가 아니라 단순 대리 필터다. nonbaseline 선택의 수를 정밀 평가 필요 후보 수로만 기록한다. 79초 비용을 실제 측정한 것이 아니다.

재현 코드(Python 표준 라이브러리만 필요):

~~~python
cases = {
    "development": ([0,1,2,0,1,2]*2,
                    [0,.5,-.5,0,.5,-.5]*2, 1),
    "heldout": ([0,1,2,0,1,2]*2,
                [0,0,0,-2,-2,-2,-2,-2,-2,0,0,0], 3),
}
for name,(zs,ds,lag) in cases.items():
    for policy in ["fixed","cheap","guard"]:
        hist = []
        locked = False
        ncheck = 0
        for k,z in enumerate(zs):
            if (policy == "guard" and k >= lag
                and not 9 <= hist[k-lag][1] <= 13):
                locked = True
            a = 1
            if policy != "fixed" and not locked:
                m = int(policy == "guard")
                opts = [v for v in range(3)
                        if 9+m <= 8+2*v+z <= 13-m]
                if opts:
                    a = min(opts)
                if policy == "guard" and a != 1:
                    ncheck += 1
            y = 8+2*a+z+ds[k]  # 평가용 실제 결과
            hist.append((a,y))
        E = sum(2+.5*a for a,y in hist)
        good = sum(9<=y<=13 for a,y in hist)
        print(name, policy, E, good, 12-good,
              round(E/good,6) if good else None,
              ncheck, [i for i,(a,y) in enumerate(hist)
                       if not 9<=y<=13])
~~~

본 채팅에서 실행한 결과(각 팔과 사례는 12개 제품, 끝까지 추적하여 품질 결과를 전부 채점):

| 사례 | 정책 | E(kWh) | 양품/전체 | OOS/전체 | kWh/양품 | guard 비기준 후보 검사 필요 수 | OOS run(0부터) |
|---|---|---:|---:|---:|---:|---:|---|
| 개발 | fixed | 30 | 12/12 | 0/12 | 2.500000 | 0 | 없음 |
| 개발 | cheap | 26 | 12/12 | 0/12 | 2.166667 | 해당 없음 | 없음 |
| 개발 | guard | 28 | 12/12 | 0/12 | 2.333333 | 4 | 없음 |
| 홀드아웃 | fixed | 30 | 10/12 | 2/12 | 3.000000 | 0 | 3,6 |
| 홀드아웃 | cheap | 26 | 6/12 | 6/12 | 4.333333 | 해당 없음 | 3,4,5,6,7,8 |
| 홀드아웃 | guard | 29 | 9/12 | 3/12 | 3.222222 | 2 | 3,5,6 |

개발 사례에서 guard는 기준보다 에너지/양품을 6.67% 줄이며 OOS는 같다. 하지만 교란과 검사 지연을 바꾼 별개 홀드아웃에서 총 에너지는 기준 30→29 kWh로 감소하면서 양품당 에너지는 3→3.222222 kWh로 약 7.41% 증가하고, OOS는 2/12→3/12(+8.33%p)로 악화된다. cheap의 경우 총 에너지가 더 작음에도 4.333333 kWh/양품으로 더욱 악화한다. **따라서 이 가드 후보는 채택 실패**다. 이미 본 홀드아웃에서 임계값을 재조정하고 같은 결과를 독립 검증이라고 주장하지 않는다.

이 사례에서 baseline도 완전히 안전하지 않으므로 복귀는 비용 비교상 기준이지 안전 보장이 아님을 보여준다. fixture의 d=-2는 1단위 여유를 넘으며 결과 지연 탓에 새로운 실패를 알아내기 전에 다음 실행이 일어난다. AMS에 필요한 것은 구간 폭을 무작정 증가시키는 것이 아니라 새로운 상태에서의 검증된 위험 상한, 실행 전 가드, 즉시 정지·보류 가능한 행동 및 결과를 재확인하는 계약이다.

이 합성 코드와 실행 결과 자체의 외부 URL은 not found(본 보고서가 재현 원본). 방법론적 연결은 Ren et al.의 가드 및 미사용 교란 시험 https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ ; Verma et al.의 지연 평가 https://proceedings.mlr.press/v162/verma22a.html ; Krishnamoorthy의 제약 제어 분리 https://doi.org/10.1016/j.jprocont.2025.103467 . 독립 현장 자료로 학습하거나 무작위로 표본추출한 통계적 실험은 아니다.

### E4. 실제 AMS 검증 계획 — 개발, 미사용 시험, 현재 기준판

1. 의사결정 로그를 기록한다. decision_id, snapshot_hash, process_profile_version, tool/chamber, product/lot/wafer ID, old/new recipe, approved_range, decision_time, actual_apply_time, event_end_time, measurement_time, available_time, pending IDs, predicted_quality/energy with uncertainty, actual_quality, final_quality, meter/energy_boundary, candidate_support, fidelity, wall_clock_time, guard_reason, fallback, seed 및 실행 결과. 제안식과 데이터 계약은 프로젝트 설계이며, 외부 근거는 BOPTEST의 제어점/API 및 KPI https://ibpsa.github.io/project1-boptest/ 와 비동기 실험 https://doi.org/10.1016/j.compchemeng.2023.108194 .
2. 비교 팔을 고정한다. A: 현재 활성화 정책 및 목표값(기준판); B: 동일 레버에서 빠른 경제 후보 선택만; C: 위험 보정·가드·1회 정밀검증; D: 오프라인 예산 무제한에 가까운 검증 후보(oracle 참고용, 실제 제품 팔과 혼합 금지). 진단 oracle 및 물리 목표값 oracle을 구별한다. 원인·레버 정보가 정책 간에 동일해야 목표 선택 효과를 분리할 수 있다. 벤치마크에 oracle을 두는 사례: https://doi.org/10.1016/j.compchemeng.2025.109363 .
3. 동일 스냅샷에서 여러 행동 결과를 생성하는 오프라인 학습 자료를 구축하고 시나리오·초기상태별 묶음으로 분리한다. 개발에서만 모델, 가드, 비용가중치 및 후보 생성기를 확정한다. 홀드아웃은 새 챔버/제품군/드리프트·계측 지연·구동기 불일치와 레버 부재 사례를 포함하되 개발에서 조정하지 않는다. 같은 원 상태에서 분기한 후보를 train/test로 무작위 분할하면 위험 예측을 과대평가할 수 있으므로 초기상태 단위의 grouped split을 사용한다. 근거: Ren et al. https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ ; 2026 MethodsX의 재현 가능한 행동 범위 확대 https://doi.org/10.1016/j.mex.2026.103866 .
4. 시작 WIP, 외부 수요, 교란 시드, 재공품 추적 종료를 맞추고 제품별 실제 입력 및 품질 결과를 기록한다. 에너지 모델의 경계와 폐기·재작업·대기 전력 포함 여부를 고정한다. 실제 계측 오차 및 유틸리티 배분은 별도 보정한다. 한 판에서 다수 제품·샘플이 나오더라도 독립 판 반복으로 잘못 세지 않는다. 제어 계산 예산 초과, hold율, 필터의 잘못된 통과/거부, 적용 후의 실제 물리 반응도 병기한다. 근거: BOPTEST KPI 및 공통 시나리오 https://doi.org/10.1080/19401493.2021.1986574 .
5. 판단 기준을 사전에 고정한다. 독립 seed pair 또는 독립 생산 블록 s에서 $D_{e,s}=e_{C,s}-e_{A,s}$, $D_{q,s}=q_{C,s}-q_{A,s}$, $D_{G,s}=G_{C,s}-G_{A,s}$를 계산한다. 통계 추론은 독립 블록 단위로 하고 지연 미완료 결과에 대한 최악/최선 범위를 동시에 보고한다. 예시 채택 규칙은 $UCB(D_e)<-\delta_e$, $UCB(D_q)\le\delta_q$, $LCB(D_G)\ge-\delta_G$, 신규 안전 위반 0, 계산 시간 계약 만족. UCB/LCB는 사전 정의한 동시 신뢰상·하한, δ는 각각 에너지 절약 및 OOS·처리량 비열등성 한계. 사용자 실제 허용 수치와 충분 표본수는 not found. 실제 OOS 위험 보정과 독립 평가의 근거: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 행동 지지집합 근거 https://proceedings.mlr.press/v235/khan24b.html .

### E5. 반증 표 — 무엇을 발견하면 채택하지 않는가

| 홀드아웃에서 관측한 결과 | 판정 및 다음 작업 |
|---|---|
| 총 E 감소, E/양품 증가 또는 OOS 악화 | 해당 정책 기각 또는 미확정. E3에서 이미 반례 |
| 가드의 예측 안전 통과 후보가 실제 규격을 이탈 | 가드 위험 모델 및 적용범위 재검증, 자동 시행 금지 |
| 저비용 모델과 정밀 모델이 후보 순위를 다르게 평가 | 충실도 잔차, 순위 뒤집힘, 저비용 필터 거부율 재검토. 정밀 검증 불가이면 보류 |
| 기준/후보 모두 물리적으로 효과 없음, 또는 사건 자연종료 | 목표값으로 제어 가능한 사건 아님. 단순 자연회복을 조치 성과로 집계 금지 |
| 미사용 설비·제품·급변에서 이탈 증가 | 전이 실패, 사전 승인 범위 축소 및 별도 재보정 |
| 지연으로 결과 미확정 또는 기준 대비 개선 신뢰구간이 겹침 | 결론 보류, 데이터 누락을 성공으로 기록하지 않음 |
| 비용상 유리한 해가 120초 이후에만 도착 | 현재 온라인 제품 정책으로 채택하지 않음; 오프라인 참조로만 평가 |
| 실행 가능한 입력이 이미 사용 중이거나 추가 행동 없음 | 후보 생성 단계에서 종료; 입력 숫자를 강제로 추천하지 않음 |

표는 이번 연구의 제안 판정 계약이며 근거로 삼은 이웃 연구는 위험 가드의 스트레스 실패 https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ , 충실도와 비동기 탐색 https://doi.org/10.1016/j.compchemeng.2023.108194 , 공통 시나리오 및 KPI https://doi.org/10.1080/19401493.2021.1986574 , support 한계 https://proceedings.mlr.press/v235/khan24b.html 이다.

## F. TAKT와 공통 물리 엔진의 구체적 변경 제안

| 구현 계층 | 변경 계약(제안) | 성공 여부 확인 |
|---|---|---|
| 레버/목표 등록 | 허용 입력, 물리 영향 대상, 적용 시각, 품질 지연, 상태별 가용성, 회복 불가능 여부, 출처와 버전 | 등록된 레버가 없는 사건에 추천을 생성하지 않는지 |
| 빠른 후보 평가 | 공정별 대리모델; 고충실도-저충실도 쌍으로 에너지 및 품질 잔차 보정 | 새 초기상태에서 안전 후보 누락 및 잘못 통과율, 순위 역전율 |
| 위험 필터 | 품질 여유·예측 불확실성·안전 제약을 별도로 확인 | 정상/급변/명령-실제 입력 차이/긴 지연에서 OOS |
| 고충실도 확인 | 온라인 시간 예산에서 선택된 후보만 검증, 검증 실패/시간 초과 시 보류 | 실제 평가 wall time, timeout율, 기준 replay 동등성 |
| 지연 결과 연결 | 고유 제품·결정 ID와 실제 적용값을 결과 도착 시각에 연결; pending 별도 보관 | 미래정보 누출 0, 중복 반영 0, 결과 지연과 변화점 후 회복 측정 |
| 검증 실행기 | BOPTEST식 reset/advance/observe/metrics 계약, 버전 및 문맥 고정, oracle 분리 | 타 제어기를 붙여 동일 판과 같은 지표로 재현 가능한지 |
| 화면 | 기준값·후보값, 에너지/양품, OOS 위험, 품질 여유, 예측 지연·불확실성, 보류 사유 | 숫자 하나 대신 실행 가능 대안을 명확히 표시, 안전하지 않은 제안 제외 |

외부 근거는 각 계층별로 Krishnamoorthy https://doi.org/10.1016/j.jprocont.2025.103467 ; Folch et al. https://doi.org/10.1016/j.compchemeng.2023.108194 ; Ren et al. https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ ; Verma et al. https://proceedings.mlr.press/v162/verma22a.html ; BOPTEST https://github.com/ibpsa/project1-boptest ; PC-Gym https://doi.org/10.1016/j.compchemeng.2025.109363 . 이 표의 구현 계약 자체는 아직 사용자 승인 또는 실측 검증을 거치지 않았다.

우선 12단계 전체를 동시에 자동 최적화하기보다는 실제 조절 레버와 에너지·품질 측정이 동시에 있는 공정 하나를 선정하되, 설비 번호를 고정하는 것이 아니라 데이터 가용성·실행 가능성·독립 검증 조건에 따라 선정한다. 예: 열 공정이라면 공개 열제어 자료로 먼저 목표 변경과 지연 모델을 확인한 뒤 그 공정 제품의 실제 품질함수를 검증한다. 반대로 환경 목표, 설비 정비, 소모품 교체 및 자연종료 이벤트가 혼합된 상태에서 공정 목표 선택 알고리즘 하나에 모두 해결 책임을 주지 않는다.

### F1. 조사 범위 및 미확인 사항

일반 웹 검색에서 2021–2026 논문, 저자/학회/기관 페이지, 원문 HTML·표 및 공개 코드·자료 레코드를 확인했다. 일부 DOI/출판사 페이지는 403/429 또는 캐시 오류가 있었으며, 해당 경우 검색에 제공된 출판사 본문/초록, 기관 레코드 및 PMC의 공개 원문 발췌로 확인 가능한 내용만 활용했다. 외부 ZIP·CSV 및 BOPTEST/PC-Gym의 실제 설치·실행을 이번 채팅에서 완료하지 않았고, 외부 실측 자료에 대한 통합 재계산은 수행하지 않았다. E3만 실제로 실행한 합성 시험이다. 각 자료의 라이선스가 명시적으로 검증되지 않은 경우 not found로 표시했다. 공정 에너지 계측 경계, 실설비 안전 승인범위, 실제 가드밴드, 120초 내 다충실도 모델의 속도·정확도, 실제 AMS 개선율은 not found. 제안된 1단위 가드·12개 사례·입력값은 검증용 임의 설정이며 현장 수치가 아니다.

특히 검색 결과의 출판 연도와 실제 실험 기간을 구분했다. KIT 실험은 2025년 12월~2026년 1월이고 공개 레코드는 2026년이다. Ren et al.은 2026년 8월 발표 논문이지만 모의 결과다. 최신 연구라는 이유만으로 실제 공장 적용의 증거 수준이 높아지지는 않는다.

## G. 최종 권고 — 이웃 분야 관점이 우리 사례에서 바꾸는 것

| 이번 시각으로 바뀌는 결정 | 지지 출처 URL |
|---|---|
| 중앙점 추종만이 아니라 허용대역 이탈·에너지·계산시간을 각각 검증하는 공통 실행기 구축 | https://doi.org/10.1080/19401493.2021.1986574 ; https://github.com/ibpsa/project1-boptest |
| 느린 경제 목표 선택과 빠른 물리 제약 가드를 분리하고 회복 불가능 품질은 자동 안전 보증에서 제외 | https://doi.org/10.1016/j.jprocont.2025.103467 ; https://doi.org/10.1016/j.artint.2023.103922 |
| 저비용 대리모델을 이용해 정밀 평가를 선별, pending 실험 관리 및 불확실성에 따라 보류 | https://doi.org/10.1016/j.compchemeng.2023.108194 ; https://proceedings.mlr.press/v162/verma22a.html |
| 정상 조건과 별도로 센서·구동기 불일치·긴 지연·미사용 교란에 대해 가드의 실패를 검사 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ |
| 품질·생산성·에너지의 실행 가능한 Pareto 대안만 표시하고 범위 확장은 전문가가 승인 | https://doi.org/10.1039/D3SC01303K ; https://doi.org/10.3389/fmtec.2025.1614335 |
| 과거 로그에 없던 조절값의 효과는 점 추정치로 보증하지 않고 지원범위·가정·위험 보정을 기록 | https://proceedings.mlr.press/v235/khan24b.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 실측 열제어 자료와 공개 화학 자료로 각각 모델 검증, 공개 시뮬레이터로 정책 검증; 실제 AMS 성과는 별도 확인 | https://zenodo.org/records/21157950 ; https://doi.org/10.3390/buildings15244568 ; https://doi.org/10.1039/D3SC01303K ; https://doi.org/10.1016/j.compchemeng.2025.109363 |
| 합격 제품당 에너지와 OOS가 동시 판정계약을 통과해야 채택하며 총 에너지 감소 단독 판정 금지 | https://doi.org/10.1080/19401493.2021.1986574 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13439487/ ; https://doi.org/10.1016/j.apenergy.2024.122820 |
