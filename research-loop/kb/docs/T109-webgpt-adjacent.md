---
id: T109-webgpt-adjacent
question_id: T109
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 배치 간 피드백의 지연과 과보정
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — R2R 관련 두 핀 후속
---
# T109 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T109 연구보고서 — 지연 계측 R2R 제어의 안정성을 이웃 분야에서 다시 검증하기

- 조사일: 2026-11-29 (KST).
- 시각: 네트워크 제어·정보 신선도, 운용연구(OR)·정비/검사 최적화, 안전 제어·기계학습, 적응 실험의 통계, 제약·바이오·의료·건물·적층 제조의 검증 관행.
- 방법: Deep Research 미사용. 일반 채팅의 웹 검색으로 원 논문, 학회 및 기관 자료, 데이터 원제공처를 확인하고 독립 합성 비교를 실행했다.
- 선행 보고서: master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt.md (읽은 blob SHA b137040662606d8b92d17781b3843035709ca868). 기존 보고서의 고정/확률 지연 EWMA 특성근, dEWMA/RLS, 사건시간 Kalman, 반도체 CMP/노광 사례, PHM/CMP·BOSCH·SECOM 자료는 재조사하지 않는다. 본 보고서는 그 결론에 추가되는 다른 분야의 근거와 반례를 다룬다. 최소한의 EWMA 표기만 비교 기준으로 재사용한다.
- 근거 표기: **[확립]** 정의 또는 명시한 가정하의 수학적 결과, **[관행/지침]** 해당 분야의 제도나 공개 검증 관행, **[실측]** 실제 계측 또는 임상 관측, **[조건부]** 특정 모델·사례에 의존하는 결과, **[제안/자체 계산]** 본 연구의 이식 설계·유도·합성 실행. not found는 이번 조사에서 확인하지 못했다는 뜻으로, 자료가 존재하지 않는다는 증명은 아니다.
- 가정: 단일 챔버·제품·품질 특성·레시피 보정변수의 스칼라 스트림에서 시작한다. 로트 순서와 물리 시각은 각각 기록한다. 실제 TAKT의 계수, 현행 제어 구현, 기준 비용·정비시간을 확인한 것은 아니다. 예제 nm 및 s는 가상 단위이고 장비 처방이 아니다.

## 0. 요약 — 이웃 분야가 바꾸는 것

**계측 지연에 대한 안정성은 제어기의 가중치 문제만이 아니다. 유효한 최신 정보의 확보, 센서 신뢰성, 관측에 영향을 주는 의사결정, 제약이 있는 행동, 그리고 독립적인 평가라는 다섯 가지 문제가 결합한다.**

1. [확립/조건부] 네트워크 제어는 결과 한 건의 전달 지연과 제어기가 현재 보유한 정보의 나이(Age of Information; AoI)를 구분한다. 2022–2023년 정보 가치(VoI) 연구는 통신 빈도와 제어 성능의 균형을 명시적인 최적화 대상으로 만들었다. 검사 대기열에 이식할 가치가 있지만, 정확한 계측·오류 없는 전송 등의 가정을 제거해야 한다. https://doi.org/10.1109/JSAC.2021.3065072 ; https://doi.org/10.1109/TAC.2021.3113472 ; https://doi.org/10.1109/TAC.2022.3194125
2. [조건부] 제조 OR에서는 2021년 동적 샘플링과 생산·정비를 통합한 모형, 2024년 검사 오분류까지 포함한 모형, 2025년 불완전 정비와 동적 검사를 결합한 모형이 제안되었다. 제어기로서 잘 동작하는 것과 경제적으로 정비하는 것은 동일 문제가 아니다. https://doi.org/10.1016/j.ijpe.2021.108140 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.ress.2025.110896
3. [관행/실측] 제약 연속 제조 지침은 공정 동역학, 검사의 시간·위치·공백, 부적합 물질 추적과 격리를 함께 고려한다. 의료 자동제어 연구는 제어에 사용한 센서 수치와 다른 평가 척도 및 안전성 한계를 함께 사용하고, 센서 정확도를 별도의 기준 측정과 비교한다. https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://doi.org/10.1056/NEJMoa2205225 ; https://doi.org/10.1089/dia.2023.0468
4. [조건부] 로봇 안전 필터, 건물 BOPTEST, 화학 공정 PC-Gym은 후보 제어기를 물리 모델·제약·동결 시험 시나리오와 분리하는 설계의 근거다. 다만 시뮬레이터 상의 우수성이나 RL의 regret 보장은 실제 반도체 R2R의 안정성 인증서가 아니다. https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1080/19401493.2021.1986574 ; https://doi.org/10.1016/j.compchemeng.2025.109363 ; https://proceedings.mlr.press/v306/lee26o.html
5. [자체 실행] 동일한 검사 기회와 계측기 기준시편 결과를 가진 EWMA(B1)와 나이·epoch 검문 및 레시피 변경량 제한을 추가한 후보 C를 비교했다. 지연 폭주 홀드아웃에서 C는 반대 방향 과도응답을 줄였지만 OOS를 7.965에서 13.535 로트/35 로트로 늘렸다. 반대로 계측기 편향만 바꾼 반례에서 0.82에서 0 로트로 줄였다. 따라서 C의 무조건 채택은 **기각**. 기준 계측·정보 나이·판정 계약 자체는 도입 권고. 계산은 7절에 완전 공개한다.
6. [증거 공백] 실제 반도체 생산 로트의 실제 레시피/보정 명령, 측정 획득·공개 시각, 독립 기준 측정, 정비 이력과 소요시간을 모두 결합한 신규 공개 데이터는 **not found**. 이웃 분야에서 부분 증거를 확보했다는 것과 그 공백을 메웠다는 것을 혼동하지 않는다.

## 1. 최근 동향과 전이 가능성: 2021–2026

| 연도 | 저자·발표처·근거 유형 | 진전 및 TAKT에서의 의미 | 출처 |
|---|---|---|---|
| 2021 | Roy D. Yates, Yin Sun, D. Richard Brown III, Sanjit K. Kaul, Eytan Modiano, Sennur Ulukus, IEEE Journal on Selected Areas in Communications 39(5), 1183–1210, 종설 | 통신 대기열·샘플링·추정·제어를 정보 신선도 관점에서 연결. 장비별 age를 계측기 평균 지연과 분리 | https://doi.org/10.1109/JSAC.2021.3065072 |
| 2021 | Kim P. Wabersich, Melanie N. Zeilinger, Automatica 129, 109597, 제어 이론 | 학습/일반 제어기가 제안한 입력을 모델 예측 기반 안전 정책으로 검문. 실제 입력의 책임 분리 | https://doi.org/10.1016/j.automatica.2021.109597 |
| 2021 | Vitor Hadad, David A. Hirshberg, Ruohan Zhan, Stefan Wager, Susan Athey, PNAS 118(15), e2014602118, 통계 | 적응 실험에서 단순 평균과 역확률 가중의 추론 문제가 생김. 검사 정책의 선택 확률을 남길 이유 | https://doi.org/10.1073/pnas.2014602118 |
| 2021 | Abdessamad Ait-El-Cadi, Ali Gharbi, Karem Dhouib, Abdelhakim Artiba, International Journal of Production Economics 236, 108140, OR | 마모에 따라 검사 표본 크기를 바꾸고 생산률·정비와 함께 결정 | https://doi.org/10.1016/j.ijpe.2021.108140 |
| 2021 | David Blum, Javier Arroyo, Sen Huang, Ján Drgoňa, Filip Jorissen 외, Journal of Building Performance Simulation 14(5), 건물 제어 | BOPTEST: 공통 시뮬레이션·기준 제어·API·KPI를 묶어 반복 비교 | https://doi.org/10.1080/19401493.2021.1986574 |
| 2022 | Touraj Soleymani, John S. Baras, Sandra Hirche, IEEE Transactions on Automatic Control 67(7), 3730–3737 | 가우스–마르코프 제어의 통신률-제어비용 균형에서 VoI 및 전송 판단을 유도 | https://doi.org/10.1109/TAC.2021.3113472 |
| 2022 | ICH 전문가 작업반, Q13 Step 4, 2022-11-16; FDA 최종 지침 2023-03 | 제약 연속 제조에서 모니터링과 표본추출을 동역학 및 물질 추적과 연결 | https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products |
| 2022 | Bionic Pancreas Research Group, New England Journal of Medicine 387, 1161–1172, 다기관 무작위 임상시험 | 제어 신호와 구별되는 HbA1c를 주 결과로 하고 위험 구간 체류를 안전성 지표로 평가 | https://doi.org/10.1056/NEJMoa2205225 |
| 2023 | Soleymani, Baras, Hirche, Karl H. Johansson, IEEE Transactions on Automatic Control, VoI: Global Optimality | 특정 통신·제어 모델에서 전역 최적성 결과로 확장; 실제 검사 자원 전체의 최적성은 아님 | https://doi.org/10.1109/TAC.2022.3194125 |
| 2023 | Akash Deep, Shiyu Zhou, Dharmaraj Veeramani, Yong Chen, European Journal of Operational Research 311(2), 533–544 | 관측-열화 관계가 시간에 따라 달라지고 점프할 수 있는 POMDP 정비 모형, 배터리 데이터 사례 | https://doi.org/10.1016/j.ejor.2023.05.022 |
| 2024 | Ait El Cadi, Gharbi, Dhouib, Artiba, Journal of Manufacturing Systems 77, 848–858 | 검사 1종/2종 오류, 생산률, 예방정비 및 샘플링의 통합 최적화·모의 비교 | https://doi.org/10.1016/j.jmsy.2024.10.020 |
| 2024 | Kai-Chieh Hsu, Haimin Hu, Jaime F. Fisac, Annual Review of Control, Robotics, and Autonomous Systems 7, 47–72 | 로봇·자율시스템 안전 필터의 공통 구조 정리. 감지·후보·실행의 분리 | https://doi.org/10.1146/annurev-control-071723-102940 |
| 2024 | Kyung-Soo Kim, Seung-Hwan Lee, Won Sang Yoo, Cheol-Young Park, Diabetes Technology & Therapeutics 26(4), 222–228, 실측 | 연속 혈당 센서를 YSI 기준과 조건별·착용일별로 비교. 계측기의 성능이 일정하다는 가정을 검증 대상으로 변경 | https://doi.org/10.1089/dia.2023.0468 |
| 2025 | Xiaotong Wei, Yalong Wang, Yingdong He, Zixian Liu, Zhen He, Reliability Engineering & System Safety 259, 110896 | 초기 고장 가능성 및 불완전 정비·동적 검사 고려. 정비 후 완전 초기화 가정 재검토 | https://doi.org/10.1016/j.ress.2025.110896 |
| 2026 | Maximilian Bloor, José Torraca, Ilya Orson Sandoval, Akhil Ahmed, Martha White, Mehmet Mercangöz, Calvin Tsay, Ehecatl Antonio Del Rio Chanona, Max Mowbray, Computers & Chemical Engineering, 109363 (2024 preprint, 2025 DOI, 2026-01 호) | PC-Gym, 공정 비선형 동역학·외란·제약·NMPC 기준의 공개 정책 비교 | https://doi.org/10.1016/j.compchemeng.2025.109363 ; https://arxiv.org/abs/2410.22093 |
| 2026 | Harin Lee, Kevin Jamieson, ICML 2026, PMLR 306, 63800–63838 | 확률적 관측 지연을 갖는 tabular MDP에서 지연 길이를 반영한 minimax regret 연구 | https://proceedings.mlr.press/v306/lee26o.html ; https://arxiv.org/abs/2603.03480 |
| 2026 | NIST AM Bench, 2022·2025 실험 결과 공개 지속; Jordan Weaver 외, NIST 2026-07-06 발표 기록 | 통제된 물리 측정과 모델 도전 과제를 공개하고 재사용. 공정 물리 검증과 폐루프 제어 검증을 분리 | https://www.nist.gov/ambench ; https://www.nist.gov/publications/enabling-modelers-test-their-simulations-against-rigorous-highly-controlled-additive |

위 표는 최신 논문의 출판 사실과 확인 가능한 결론을 묶은 것이며, 분야별 채택률 조사나 기술 유행 순위가 아니다. 특히 2024–2025 제조 OR 논문 중 유료 전문 접근이 차단된 경우 출판사 초록 및 저자 소속기관 서지에 확인되는 내용까지만 사용했다. 보고된 최대 효과를 실제 공장에 그대로 대입하지 않는다.

## 2. (a) 결정과 관측: 정보 나이가 있는 닫힌 고리

### 2.1 네트워크 제어에서 가져오는 관측 계약

[확립] Yates 등(2021)의 AoI는 수신 측이 마지막으로 보유한 최신 상태 갱신이 생성된 이후 경과한 시간이다. 메시지별 전달 지연과 정보 나이는 다른 양이다. 이 차이는 대기열·패킷 손실·갱신 빈도 문제에 중요하다. 논문 II절 및 Fig. 1: https://doi.org/10.1109/JSAC.2021.3065072 ; 공개 전문 https://user.eng.umd.edu/~ulukus/papers/journal/aoi-survey.pdf

[제안] 로트의 제어 결정 시각 s_k, 물리 종료 f_j, 실제 취득 mtime_j, 승인·공개 a_j를 분리한다. 동일 제품·챔버·제어계열 c에 관해 기준 시각 t에서 공개된 적격 자료 집합을 다음과 같이 정의한다.

$$
\mathcal A_c(t)=\{j:c_j=c,\ a_j\le t,\ valid_j=1\}.
$$

$$
D_j=a_j-f_j,\quad
D_j^{lab}=a_j-mtime_j,\quad
\Delta_c(t)=t-\max_{j\in\mathcal A_c(t)} f_j.
$$

- D_j는 생산 종료부터 결과가 제어기에 도착하기까지의 지연(s). D_j^{lab}는 계측 취득 이후 승인·공개까지의 지연(s). 대기/이송/계측 시간을 더 세분할 수 있다.
- Δ_c(t)는 마지막으로 알려진 최신 물리 상태 정보의 나이(s). 데이터가 없으면 unknown으로 기록하고 예비 보정 정책을 적용한다. 뒤늦게 도착한 이전 로트는 정보 나이를 젊게 만들지 않는다. 해당 데이터가 후방 상태추정에 유용할 수 있다는 점과 최신성은 별개다.
- 결정 수 기준 age는 $A_k=k-\max\{j:a_j\le s_k,valid_j=1,c_j=c_k\}$ (로트 수)로 별도 기록한다. 정비로 물리 시간이 흘렀으나 처리 로트 수는 늘지 않는 상황에서 두 값은 달라진다. 기존 보고서의 추가 지연 d=0은 다음 로트 결정에서 사용 가능, 여기서 A=1인 경우에 해당한다.

시간 평균과 초과율:

$$
\overline{\Delta}_c=\frac{1}{T}\int_{t_0}^{t_0+T}\Delta_c(t)\,dt,\qquad
p_{\mathrm{stale}}(H)=\frac{\sum_{k=1}^N\mathbf1(A_k>H\ \mathrm{or\ unknown})}{N}.
$$

T는 평가시간(s), H는 사전 지정된 로트 나이 한계, N은 전체 대상 제어 결정 수이다. 평균 age는 유효한 초기 기준 관측이 있는 기간에 대해서 정의하고, unknown인 기간 길이/분모도 별도 공개한다. 결과가 도착한 측정만의 평균 D_j로는 장기 미계측 스트림을 발견하지 못할 수 있다. 상기 식은 AoI 개념을 제조에 적용한 자체 정의다.

예: 동일한 검사 처리시간 3분이라도 신규 샘플이 30분에 한 번이면 최신 정보의 나이는 한동안 30분 이상이 될 수 있다. 반대로 샘플을 과다 투입해 검사 대기열이 밀리면 처리시간이 짧아도 전체 나이가 길어진다. 이는 개념 설명용 예시이며 해당 팹 측정값은 아니다. 근거: Yates 등(2021), https://doi.org/10.1109/JSAC.2021.3065072

### 2.2 세 가지 결정과 두 종류의 기준 측정

[제안] 의사결정 단위는 로트 시작 직전 또는 검사/정비 자원 배정 사건이다. 서로 다른 사건에서 같은 정보 집합을 썼다고 가정하지 않는다.

| 결정 | 관측 단위 | 실제로 사용 가능한 정보 | 숨겨야 할 값 |
|---|---|---|---|
| 보정 레시피 u_k | 장비/챔버/제품/로트 | 공개·승인 측정, 그 측정을 만든 실제 입력, 유효한 교정 이력, 확정된 정비 시작/종료 | 미공개 계측, 이후 외란, 잠재 참값 |
| 검사 배정 q_j 및 우선순위 | 계측 요청/웨이퍼/위치 | 당시 대기열, 장비 가용성, 과거 위험도 및 검사 계획, 알려진 교정 상태 | 검사 후 결과, 미래 지연 실현값 |
| 정비 m_k | 공정 장비 혹은 검사 장비의 정비 사건 | 관측된 열화 신호, 알려진 과거 정비, 비용과 시간 예측, 자원 상태 | 정비 후 실제 회복 정도·미래 고장 |
| 독립 성능 평가 | 전체 로트 혹은 미리 뽑은 감사 표본 | 별도 평가용 기준계측, 주입 원인, 실제 적용 레시피·생산결과 | 제어 정책에게 제공하지 않은 평가값은 의사결정에서 계속 차단 |

참고: ICH Q13 §3.1.5–3.1.7 https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; 안전 필터 https://doi.org/10.1016/j.automatica.2021.109597 ; 적응 실험 https://doi.org/10.1073/pnas.2014602118 . 표의 스키마는 본 보고서의 제안이다.

**기준 A(제어 가능 정보):** 교정용 기준시편을 독립된 알려진 특성값과 비교한 결과. 공개가 끝나면 bias 추정에 이용 가능하다.

**기준 B(평가 전용 정보):** 생산 로트의 별도 물리적 품질 참조(예: 다른 원리의 검사 또는 독립 교정 장비). 동일한 제어 루프의 관측값을 그대로 평가 참조로 쓰지 않는다. 시뮬레이션에서는 잠재 참값을 평가용으로 격리할 수 있지만, 실제 기준측정에는 불확도와 표본오차가 남는다. 의료 센서-YSI 대조와 임상 HbA1c 사용은 이러한 구별의 인접 사례이며 반도체 검사 법적 요구라는 뜻은 아니다. https://doi.org/10.1089/dia.2023.0468 ; https://doi.org/10.1056/NEJMoa2205225

이 계약은 기존 보고서의 시간축과 계측 분리 원칙을 유지하면서, 특히 age의 상태변수화·검사 요청의 의사결정 정보·기준 A/B 구분을 추가한다.

## 3. (b) 방법 — EWMA를 정보 나이·예측 불확도·안전 검문으로 감싸기

### 3.1 EWMA 자체의 역할과 한계

[제안 비교 기준] 이전 보고서의 레시피 제거형 EWMA를 이용한다. 스칼라 목표 r=0으로 중심화하고 품질 $y_k^*=Bu_k+x_k+w_k$, 생산 계측 $z_j=y_j^*+g_j+v_j$로 쓴다. B는 품질/입력 감도(nm/s), u는 s, x와 g는 nm(공정 오프셋·계측기 bias), w와 v는 nm(공정 산포·계측 오차). $\widehat g_j$는 해당 측정 취득 시점에 알려진 교정 추정치다.

$$
r_j^{obs}=z_j-\widehat B u_j-\widehat g_j,\qquad
h^+=(1-\lambda_j)h^-+\lambda_j r_j^{obs},\quad
u_k^{prop}=-h_k/\widehat B.
$$

$h$는 공정 오프셋 추정(nm), λ_j는 0~1 사이 가중치. 원래 실제 적용 u_j를 제거하며, 결과가 실제로 공개되었을 때 한 번만 갱신한다. 고정 λ EWMA의 안정성 근거는 선행 T109 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T109/webgpt.md 참조. 여기서는 새로운 공정 논문을 반복하지 않는다.

[조건부/제안] 세 가지 서로 다른 처리 방법을 별도 후보로 둔다.

| 후보 | 지연과 드리프트 처리 | 강점 및 한계 |
|---|---|---|
| 사건시간 EWMA | 유효한 결과 도착마다 고정 λ로 업데이트 | 단순하고 검증 용이. 지난 공정 상태를 현재로 오인할 수 있음 |
| 나이 감쇠 EWMA | $\lambda_j=\lambda_0\,2^{-(A_{kj}-1)/H_{1/2}}$; 일정 나이 초과 및 다른 epoch는 보정 입력에서 제외 | 낡은 자료의 영향·입력 변경을 줄이나 현재 실제 외란에도 느려질 수 있음 |
| 예측 상태추정 | 경과 시간 기반 공정 offset/추세·공분산 예측, 과거 timestamp 업데이트 후 현재 재전파 | 추세·물리 시간·불규칙 지연 반영. 모델 틀림과 편향 식별 실패에 취약 |

$A_{kj}=k-j$ (로트), $H_{1/2}>0$는 가중치 반감기(로트), $\lambda_0$는 무차원이다. 예를 들어 반감기 3, λ_0=0.45인 가상 설정은 A=1일 때 0.45, A=4일 때 0.225, A=7일 때 0.1125다. 이것은 문헌의 반도체 권장값이 아니라 이번 비교의 가설이다. 근거 개념: 정보 age 및 MMSE 관련 논의 https://doi.org/10.1109/JSAC.2021.3065072 . 최신성을 이유로 과거 자료를 무조건 버리는 것이 최적이라는 일반적 결과는 **not found**.

[자체 유도] 상수 x, 정확한 B 및 bias 교정, 잡음 없음, 포화 영향 없음이면 r_j^{obs}=x이고 $e=h-x$에 대해 $e^+=(1-\lambda_j)e^-$. 받아들인 갱신이 M건이면 $e_M=e_0\prod_{i=1}^M(1-\lambda_i)$. $\sum_i\lambda_i=\infty$이면 0≤λ_i<1일 때 $1-\lambda_i\le e^{-\lambda_i}$에 의해 수렴한다(λ_i=1인 갱신은 즉시 오차 0). 반면 오래된 측정을 모두 거부하여 유효 갱신이 끊기면 이 조건이 깨질 수 있다. 시간당 수렴 속도를 보장하려면 갱신 간격과 가중치에도 하한/상한이 필요하다. 모델 감도 불일치, 시간변동 x, bias 오차, saturation은 이 간단한 증명 밖이다.

### 3.2 나이에서 예측 불확도로: 왜 age만 최소화해서는 안 되는가

[확립/자체 유도] 네트워크 추정에서 정보 신선도와 추정오차의 연결은 공정의 시간 동역학에 의존한다. Yates 등(2021) VI절: https://doi.org/10.1109/JSAC.2021.3065072

가상 스칼라 오프셋이 random walk $x_{j+1}=x_j+\eta_j$이고 $\eta$가 독립, 평균 0, 분산 Q(nm²/step)라고 하자. 최근 유효한 측정 뒤 오차분산이 P_j(nm²)일 때, 추가 정보 없이 A번 전파하면

$$P_{j+A|j}=P_{j|j}+A Q.$$

공정 상태가 $x_{j+1}=F x_j+\eta_j$이면

$$P_{j+A|j}=F^{2A}P_{j|j}+Q\sum_{i=0}^{A-1}F^{2i}.$$

F는 무차원 상태 전이계수, A는 상태 전파 횟수(여기서는 동일 로트 간격). 물리시간이 불규칙하면 $A Q$ 대신 기간별 Q(Δt) 누적을 사용한다. 일정 drift가 있을 때는 x에 추세 상태를 추가한다. 과거 계측의 표준불확도 및 drift와 bias의 오차가 다르면 동일한 A에서 P도 다르다. 오래된 계측이라도 정밀하고 오프셋이 거의 일정하면 정보 가치가 높을 수 있다. 반대로 최신이라도 고장난 센서라면 쓸모가 없다.

[제안] 완전한 확률 모델 없이 안전 검문을 시작할 수 있는 보수적 식:

$$
|x_k-\widehat x_j|\le E_j+L_x(s_k-f_j).
$$

E_j는 이전 기준시점 추정 오차의 입증된 절대 상한(nm), L_x는 drift 크기의 입증된 상한(nm/s). 계측기 bias의 불확실성은 E_j에 별도로 포함한다. 급격한 step이 가능하면 해당 점프의 상한을 더하거나 이 식을 적용하지 않는다. 가우스 잡음의 표준편차를 절대 상한으로 오인하지 않는다. 실제 L_x와 E_j의 독립 반도체 실측 범위는 **not found**. 이 식은 나이와 오차의 관계를 설명하는 삼각부등식 유도이다.

### 3.3 OR와 네트워크 제어: 검사 요청의 정보 가치

Soleymani, Baras, Hirche(2022), IEEE TAC 67(7), 3730–3737은 선형 가우스–마르코프 공정 및 분산 의사결정의 rate-regulation trade-off를 다룬다. 주어진 균형에서 패킷 전송 여부가 VoI의 부호로 결정되고, VoI는 두 쪽의 상태추정 차이의 함수이다. 후속 Soleymani 등(2023)은 해당 모델에서 전역 최적성 문제를 다룬다. 이는 단순히 가장 늦은 패킷을 먼저 보내는 규칙과 구별된다. 원문: https://doi.org/10.1109/TAC.2021.3113472 ; https://johnbaras.com/wp-content/uploads/2022/08/18-20-Pub-Vers_-Value_of_Information_in_Feedback_Control_Quantification.pdf ; https://doi.org/10.1109/TAC.2022.3194125 ; 저자 기관 https://openaccess.city.ac.uk/id/eprint/33335/

[제안] 검사 요청 i의 우선순위를 다음으로 평가한다. 네트워크 논문의 정리식을 그대로 복사한 것이 아니라 물류·검사 자원에 맞춘 유한 지평 의사결정 모델이다.

$$
V_i(\mathcal I_t)=
\min_\pi E[C_{t:t+H}\mid\mathcal I_t,\mathrm{no\ inspect}\ i]
-\min_\pi E[C_{t:t+H}\mid\mathcal I_t,\mathrm{inspect}\ i].
$$

C는 품질손실·검사비·대기/생산 기회비·정비비를 모두 포함한 같은 화폐 또는 게임 비용 단위, H는 평가기간(s 또는 로트 수로 명시), $\mathcal I_t$는 검사 배정 시각 t에 사용 가능한 정보다. 두 분기 모두 미래 관측의 가능한 분포를 적분해야 하며, 실제 미래 계측 값을 먼저 읽은 다음 유리한 요청을 선택해서는 안 된다.

단순 휴리스틱으로는

$$
S_i=\frac{E[\text{회피 가능 OOS 비용}_i]-c_i}{E[\tau_i]},
$$

c_i는 추가 검사 직접비용, τ_i는 검사 장비 점유시간(h), S_i는 비용단위/h. 다른 요청의 지연·장비 셋업·실제 정비와 생산에 미치는 간접 효과를 고려하지 못하므로 완전한 최적화가 아니다. 공유 검사 장비의 총 요구시간과 가용시간 비율을

$$
\rho_{\rm load}=\frac{\sum_i E[\tau_i]}{H_{\rm gauge,available}}
$$

로 기록한다. 분모·분자는 같은 기간의 gauge-hour. ρ_load≥1이면 해당 계획은 기대 요구시간부터 가용시간 이상이라는 산술적 용량 경고다. ρ_load<1만으로 짧은 지연이나 개별 로트의 적시 완료가 보장되는 것은 아니다. 대기열·age 관련 이론 근거: https://doi.org/10.1109/JSAC.2021.3065072

**이식 판정:** VoI를 검사 대기열의 후보 평가에 적용하는 것은 권고. 네트워크의 무오류 전송, 가우스 선형 시스템, 전송비용 가정을 그대로 fab 검사에 적용하는 것은 기각. 검사 자체가 생산 자원을 점유하고 실제 품질의 표본일 수 있으며, 계측 오류가 있고 보정 권한도 별도다. 경제 계수·검사 자원별 service-time 분포의 TAKT 실측: **not found**.

### 3.4 로봇·학습 제어에서 가져오는 안전 필터

[조건부] Wabersich 및 Zeilinger(2021), Automatica 129, 109597은 학습 알고리즘이 요청한 입력을 모델 예측 제어 기반 안전 필터가 그대로 허용할지 수정할지 판단하는 구조를 제시한다. Hsu, Hu, Fisac(2024)은 여러 안전 필터의 구조를 정리했다. 안전 보장은 각 모델, 불확도, 초기 조건, 제약·종단 조건 등 정리의 가정에 의존한다. https://doi.org/10.1016/j.automatica.2021.109597 ; 저자 공개본 https://arxiv.org/abs/1812.05506 ; https://doi.org/10.1146/annurev-control-071723-102940

[제안] 후보 레시피와 실제 적용 레시피 사이에 독립적인 안전 검문을 두고, 둘을 모두 이력에 남긴다.

$$
\min_{u\in U}(u-u^{prop})^T W(u-u^{prop})
$$

$$
u_{\min}\le u\le u_{\max},\quad |u-u_{prev}|\le \Delta u_{\max},\qquad
LSL\le \widehat y_{k+\ell}(u,w)\le USL\quad \forall w\in\mathcal W,\ \ell=1,\dots,H_p.
$$

u,u^{prop},u_prev는 동일 입력 단위의 실제·제안·직전 레시피, W는 양의 가중행렬(단위를 맞춰 비용 또는 무차원으로 정규화), $\Delta u_{\max}$는 한 결정당 허용 변경량, H_p는 예측 로트 수, $\mathcal W$는 공정 불확실성 집합. LSL/USL 및 예측 품질은 nm 등. 실제 MPC는 미래 여러 제어입력을 최적화해야 할 수 있으며, 위 식은 단일 후보·고정 미래 정책에 대한 축약 검문이다.

정규 예측오차를 가정하고 양측 꼬리에 α/2씩 배정할 때의 단일 로트 chance constraint 예:

$$
\mu_y-\Phi^{-1}(1-\alpha/2)\sigma_y\ge LSL,\qquad
\mu_y+\Phi^{-1}(1-\alpha/2)\sigma_y\le USL.
$$

μ_y, σ_y는 예측 평균·표준편차(nm), Φ는 표준 정규 누적분포함수, α는 로트당 허용 확률(무차원). 여러 로트/품질 지표의 동시 안전성에는 위험 배분 또는 별도 보장이 필요하다. 예측오차 정규성·분산 교정이 성립하지 않으면 위 확률 해석을 사용할 수 없다. 해당 식은 자체 이식 설계이지 원 논문의 보장 정리를 그대로 재현한 것이 아니다.

검문을 만족하는 후보가 없으면 현재 레시피 유지(보정 동결), 독립 확인 검사, 또는 생산 hold 중 승인된 별도 모드로 넘긴다. 동결은 제품 품질이 안전하다는 뜻이 아니며, hold는 생산능력 소비를 뜻한다. 이번 7절 후보 C의 단순 clip과 slew 제한은 이 안전 필터의 완전한 구현도 아니고 recursive feasibility 증명도 아니다.

### 3.5 ML 최신 동향: 지연을 상태에 포함하되 regret와 안정성을 혼동하지 않는다

[확립/조건부] Harin Lee 및 Kevin Jamieson(2026), ICML, PMLR 306, 63800–63838은 관측이 무작위 지연된 tabular MDP에서 상태 확장과 UCB 접근을 연구하고, 로그 요인을 생략한 regret 상한과 이에 대응하는 하한을 제시한다.

$$
\widetilde O\!\left(H\sqrt{D_{\max}SAK}\right).
$$

H는 episode horizon(결정 수), D_max는 최대 지연(step), S와 A는 상태 및 행동의 수, K는 episode 수. 여기서 A는 action cardinality이고 앞 절의 AoI와 다른 기호다. 출처: https://proceedings.mlr.press/v306/lee26o.html ; https://arxiv.org/abs/2603.03480

이 결과는 지연을 무시한 상태 표현보다 관측-행동 히스토리를 명시적으로 고려할 근거가 된다. 다만 regret는 누적 보상과 비교 정책의 차이이지, 특정 공정 특성근·overshoot·OOS 상한의 보장이 아니다. 연속 레시피, 비선형 장비, bias와 누락, 정비 후 파라미터 점프 및 안전 제약을 가진 TAKT에 이 경계를 그대로 적용할 수 없다. 실제 학습 R2R의 보장 및 성능 수치: **not found**. 먼저 동결 EWMA와 검문을 사용하고 학습기는 오프라인 후보 생성으로만 평가한다.

## 4. 검사 오류와 유지보수: 생산 손실을 함께 결정하는 OR

### 4.1 불완전한 관측과 검사 혼동행렬

Ait-El-Cadi 등(2021)은 생산률, 정비 및 동적 표본 검사 크기를 결합했다. 2024년 후속 모형은 1종·2종 검사 오류와 예방정비 임계값, 안전재고 및 샘플 크기를 다룬다. 2025년 Wei 등은 불완전 정비와 초기 고장을 포함하는 통합 문제를 제기한다. 결과는 모형과 시뮬레이션에 의존하며 반도체 현장의 개선율과 동일하지 않다. https://doi.org/10.1016/j.ijpe.2021.108140 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; 저자 기관 https://pure.etsmtl.ca/en/publications/joint-production-maintenance-and-quality-control-in-manufacturing/ ; https://doi.org/10.1016/j.ress.2025.110896

[제안] 독립 기준 품질 판정 $Y\in\{0,1\}$ (1=실제 OOS), 검사 판정 $M\in\{0,1\}$ (1=OOS 판정). 분류 오류를 아래처럼 별도 계상한다.

$$
\alpha=P(M=1\mid Y=0)=\frac{FP}{FP+TN},\quad
\beta=P(M=0\mid Y=1)=\frac{FN}{FN+TP}.
$$

두 비율은 무차원, 각 분모는 독립 기준상 실제 정상/실제 OOS인 표본 수다. 기준측정의 불확실성으로 분류가 애매한 표본은 회색 구간으로 별도 보고하며, 분모 0이면 not estimable이지 0%가 아니다.

동일 대상 집단·고정 검사 정책에서 p=P(Y=1)라고 두면

$$
P(M=1)=\alpha(1-p)+(1-\beta)p,\quad
p=\frac{P(M=1)-\alpha}{1-\alpha-\beta}.
$$

후자는 α,β가 해당 대상에 적합하고 1-α-β가 0이 아닐 때의 대수적 역산이다. 근사 0이면 불안정하고, 검사 대상 선택이 바뀌면 전체 모집단 p로 곧바로 환산할 수 없다. 예시: p=0.02, α=0.01, β=0.1이면 관측 OOS는 0.0278, 즉 2.78%다. 제품은 변하지 않아도 α만 상승하면 관측 불량률이 늘 수 있다. 예시는 가상이며 팹 검사기의 오류율이 아니다. 검사 불완전성의 문제 설정 근거: https://doi.org/10.1016/j.jmsy.2024.10.020

정확도·반복성만이 아니라 제품 규격 경계, 사용 계측기, 검사 계획, 경과시간별 혼동행렬을 별도로 추정한다. 연속값의 bias 및 σ_m이 동일해도 규격과 분포의 위치에 따라 α,β는 달라질 수 있다.

### 4.2 시간에 따라 변하는 관측·열화의 POMDP

[조건부] Deep, Zhou, Veeramani, Chen(2023), EJOR 311(2), 533–544는 열화-관측 관계가 일정하다는 가정을 완화하고 시간 의존적 구간 선형 관계 및 점프를 포함하는 POMDP 정비를 다루며 실제 배터리 데이터로 방법을 시연했다. https://doi.org/10.1016/j.ejor.2023.05.022 ; https://ideas.repec.org/a/eee/ejores/v311y2023i2p533-544.html . 반도체 레시피 보정의 성능 증명은 아니다.

[제안] 실제 물리 상태와 계측 상태의 결합 belief를 유지한다. 간단한 이산 상태 s=(x,g,e)에서 x는 공정 건강/열화 상태, g는 계측기 정상·편향·불안정 상태, e는 정비/교정 epoch다. $b_k(s)=P(S_k=s\mid\mathcal I_k)$, 무차원 확률. 제어 행동 a∈{생산, 레시피 보정, 기준 검사, 공정 정비, 계측기 교정, hold}로 두고, 실제로는 동시행동 가능성·자원 제약을 별도 모델링한다.

$$
b^-_{k+1}(s')=\sum_s P(s'\mid s,a_k)b_k(s),
$$

$$
b_{k+1}(s')=\frac{P(o_{k+1}\mid s',a_k)b^-_{k+1}(s')}{\sum_{\tilde s}P(o_{k+1}\mid \tilde s,a_k)b^-_{k+1}(\tilde s)}.
$$

여기서 P(s'|s,a)는 상태 전이확률, P(o|s',a)는 관측 likelihood, o는 승인된 측정 또는 결과 없음. 일반 POMDP 식은 현재 상태 관측에 대한 필터링이다. 과거 로트의 결과가 늦게 들어오면 해당 시점의 상태와 현재의 상관을 보존한 확장 상태 또는 과거시점 갱신 후 재전파가 필요하다. 임의로 현 시점의 o로 간주하지 않는다.

시간 지평 비용의 예:

$$
J^\pi=E_\pi\!\left[\sum_{k=0}^{K-1}
(c_{\rm OOS}n_{\rm OOS,k}+c_{\rm inspect}q_k+
c_{\rm maint}m_k+c_{\rm idle}h_k+c_{\rm hold}w_k)
+C_{\rm terminal}\right].
$$

n_OOS는 해당 구간 새로 발생한 실제 OOS 수(로트), q는 검사 건수, m은 정비 건수, h는 생산능력 손실 tool-hour, w는 로트-hour hold, 각 c는 비용/해당 단위, K는 결정 수, C_terminal은 평가 종료 시 남은 미완·미판정 로트 관련 사전 정의 비용. 각 항이 같은 손실을 중복 계상하지 않게 정의한다. 비용의 가중치가 품질 안전 제한을 임의로 완화하도록 두지 않는다.

**교정 ≠ 정비 ≠ 제품 변화:** 동일한 센서 residual 변화가 공정 열화인지 계측기 편향인지 식별하려면 독립 관측이나 교정/정비 개입이 필요하다. 동일한 z=x+g인 관측에서 x에 δ를 더하고 g에서 δ를 빼도 z는 바뀌지 않는다는 직접적인 식별성 반례가 있다. 데이터가 부족한 상태에서 joint POMDP는 불확실성을 표현할 수 있어도 참 원인을 자동으로 식별할 수는 없다.

### 4.3 생산 장부와 정비 라벨

[제안] 다음 시간·수량·비용을 사건으로 결합한다. Ait El Cadi 등 2021/2024의 통합 모델과 Wei 등 2025의 불완전 정비 문제를 우리 DES에 대응시키는 작업이다.

| 라벨 | 필수 기록 | 검증 대상 |
|---|---|---|
| process_disturbance | 발생 시각, 장비, 실제 주입 유형/세기, 물리 상태 변화 | 과도응답·OOS·회복 |
| gauge_fault | 계측기, 알려진 교정 전후 bias/불확도, 실제 발생과 발견 시각 | 불필요 레시피 보정 및 거짓 판정 |
| inspection_policy_change | 샘플링 확률/크기, 위치, 우선순위, 적용 시각, 대기 | 정보 age와 감사 기준 OOS |
| process_maintenance | 제안/승인/시작/종료/재자격, 교체 대상·상태·회복 정도 | 정비 효과와 생산 중단 분리 |
| gauge_calibration | 기준시편, 기준값·불확도, 계측기/교정 버전, 결과 공개 시각 | bias 수정 및 결과 사용 범위 |
| recipe_correction | 제안/안전검문/승인/실제 적용, 이전 recipe, 근거 result IDs | 정책 효과·포화·반응속도 |

$$
U_{\rm loss}=\frac{\sum_h|\bigcup I_{h,\rm unavailable}|}{\sum_h T_{h,\rm scheduled}},\qquad
R_{\rm good}=\frac{N_{\rm good,completed}}{T_{\rm wall}}.
$$

h는 장비, 분자와 분모는 동일 기간 tool-hour, U_loss는 무차원. T_wall은 공장 평가기간(h), R_good은 정상 완료 로트/h. 겹치는 동일 장비 정비/자격시험/hold 구간은 합집합으로 중복을 피한다. 병목 생산량 효과는 별도 DES 반사실 비교로 측정한다. 시간당 좋은 제품 생산이 줄었는데 생산된 제품 중 OOS 비율만 개선하는 정책을 승격하지 않는다. 실제 정비·검사 용량 손실량의 독립 현장 분포는 **not found**. 출처: https://doi.org/10.1016/j.ijpe.2021.108140 ; https://doi.org/10.1016/j.ress.2025.110896

## 5. (c) 수치와 전이 조건: 이웃 분야의 값은 공정 파라미터가 아니다

### 5.1 의료 센서와 폐루프 평가의 수치 근거

[실측] Kim, Lee, Yoo, Park(2024), Diabetes Technology & Therapeutics 26(4), 222–228은 CareSens Air 연속혈당 모니터의 15일 사용 동안 YSI 기준과 비교했다. 논문에서 83명/83개 센서의 10,029쌍을 분석했다. 정확도는 다음처럼 분모를 명확히 보고했다. 원문 및 색인: https://doi.org/10.1089/dia.2023.0468 ; https://pubmed.ncbi.nlm.nih.gov/38133642/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10979678/

$$
MARD=\frac{100}{n}\sum_{i=1}^{n}\left|\frac{m_i-r_i}{r_i}\right|\quad(\%).
$$

m_i와 r_i는 각각 센서 및 기준 측정(mg/dL), n은 대응된 유효 측정쌍 수. MARD는 기준값이 0에 가까울 때 불안정하므로 반도체 중심화 잔차에 무조건 사용하지 말고 절대오차(nm) 또는 규격폭 정규화를 사용한다.

| 실측 항목 | 보고값과 분모 | 조건·한계 |
|---|---|---|
| 15일 센서 MARD | 전체 10.42%; 10,029 대응쌍, 83명·센서 | 해당 CGM 및 YSI 기준, 다른 계측 원리·단위에 전이 불가 |
| 15/15 및 20/20 일치율 | 전체 78.55%, 89.04% (대응쌍 기준) | 기준 100 mg/dL 이상에서는 상대 %, 미만에서는 절대 mg/dL |
| 20/20 일치율의 착용일 차이 | 1일 88.11%, 3–5일 90.11%, 8–10일 92.09%, 15일 85.63% | 각 날 그룹의 대응쌍 비율, 로트별 독립 실험으로 간주하지 않음 |
| 해당 연구의 20/20 착용일 범위 | 85.63–92.09% | 동일 센서 연구의 조건별 결과이지 모든 CGM 범위가 아님 |

수치 출처: https://journals.sagepub.com/doi/full/10.1089/dia.2023.0468 (Table 3); https://pubmed.ncbi.nlm.nih.gov/38133642/ . 위 수치의 실제 의료 사용 권고를 하는 것이 아니라 독립 대조·조건별 보고 방식만 차용한다. 상대 오차 기준, 임계값, 시간 단위는 반도체에 복사하지 않는다.

[실측] Bionic Pancreas Research Group(2022), NEJM 387, 1161–1172: 다기관 13주 무작위화 비교에서 자동 제어군 219명, 표준관리군 107명. 주 결과 HbA1c는 각각 7.9→7.3%와 7.7→7.7%, 조정 군간 차이 −0.5 percentage points(95% CI −0.6, −0.3). 안전성 지표로 CGM <54 mg/dL인 시간 비율의 비열등성 마진 1 percentage point를 사전 설정했고, 조정 차이는 0.0 percentage points(95% CI −0.1, 0.04). https://doi.org/10.1056/NEJMoa2205225 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10028490/

이 사례의 직접 이식은 **별도 주 결과와 안전성 한계의 동시 평가**다. 생리학적 반응·연속 혈당 센서 지연·환자별 치료는 공정 lot별 recipe 보정과 다르다. 이 임상 결과는 선형 시스템 안정성이나 반도체 OOS율의 실증 근거가 아니다. 단순히 센서의 평균 성능이 좋아졌다고 폐루프 위험 구간도 개선된다고 가정하지 않는다.

### 5.2 다른 분야에서 보고한 수치, 이식 가능 항목

| 출처 | 관측·보고된 수치 | TAKT 이식 |
|---|---|---|
| Blum 외 2021 BOPTEST MPC 시연 | 기준 제어로 수집한 4주 운전자료로 회색상자 모형 학습·검증. 시험 기간과 학습 기간의 중첩을 피하는 구조 | 기준판 동결, 개발/시험 분리. 4주를 TAKT의 표준 학습시간으로 지정하지 않음. https://doi.org/10.1080/19401493.2021.1986574 |
| Ait El Cadi 외 2024 OR | 기관 초록은 대안 대비 총비용 최대 87% 감소를 보고. 비교 시나리오별 정확한 분모·가격·현장 재현 여부는 이번 전문 접근 제한으로 not found | 최대 효과를 예상 절감액으로 사용 금지. 검사 오류 포함 통합 장부만 이식. https://pure.etsmtl.ca/en/publications/joint-production-maintenance-and-quality-control-in-manufacturing/ |
| Goldrick 외 2019 IndPenSim (최근 연구 이전의 데이터 자산) | 100,000 L 발효기의 100개 합성 배치, 30 recipe·30 operator·30 APC·10 fault | 배치별 정책·외란 라벨, 고정 레시피와 동적 제어를 구분. 실제 팹 생산자료 아님. https://doi.org/10.17632/npt257bjxn.1 |
| NIST AM Bench 2022/2025 | 2022 AMB2022-03에서 다른 레이저 출력·속도·빔직경 조건의 트랙/패드를 열화상 및 광학 현미경, 단면 조직 측정으로 비교 | 실측 입력-출력 참조 검증의 구조. 실제 광학/열 계수나 레이저 운전 범위를 반도체에 대입하지 않음. https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance ; https://doi.org/10.18434/mds2-2716 ; https://doi.org/10.18434/mds2-2718 |
| Lee–Jamieson 2026 ICML | $D_{\max}$·$H$·$S$·$A$·$K$의 regret 차수 | 지연을 명시한 ML 비교 구조. nm·OOS·overshoot 범위는 not found. https://proceedings.mlr.press/v306/lee26o.html |

실제 TAKT의 EWMA λ, 허용 나이 H, 반감기, 감도 B, 공정 drift 분포, 검사 bias·분산, 게이지 가용시간, 정비 회복계수·비용의 검증 가능한 독립 실측 범위: **not found**. 상기 분야의 수치를 해당 파라미터의 prior로 자동 등록하지 않는다. 사용자 입력·실측·별도 DOE가 필요하다. 이번 자체 시험의 파라미터는 오직 검문 반례를 만들기 위한 값이다.

## 6. (d) 공개 검증 자료 — 실제 관측과 재현 가능한 모형을 구분

### 6.1 데이터셋/벤치마크 목록 (선행 T109와 중복 제외)

| 자료·원제공자 | 실제/합성, 관측 단위 | 입력·보정·측정·개입 보유 여부 | 접근 조건과 알려진 한계 |
|---|---|---|---|
| IndPenSim, Stephen Goldrick, Karolis Jankauskas, Barry Lennox, Suzanne Farid, David Lovett, Carlos A. Duran-Villalobos (2019), Mendeley Data v1 | 산업 규모를 모사한 합성 fed-batch 발효, 100배치, recipe/운전자/APC/fault 집단 | 공정·Raman 및 여러 입력/출력, 제어 전략과 fault 그룹. 실제 lot별 반도체 correction command와 공개 타임스탬프는 없음 | CC BY 4.0, 약 2.5 GB로 설명된 CSV와 배치 통계. 다운로드 페이지 및 라이선스 확인, 전체 원자료 미다운로드. https://data.mendeley.com/datasets/npt257bjxn/1 ; 논문 https://doi.org/10.1016/j.compchemeng.2019.05.037 |
| OhioT1DM, Cindy Marling, Razvan Bunescu (2020), 6th International Workshop on Knowledge Discovery from Healthcare Data, CEUR 2675, 71–74 | 실제 12명, 각 8주 | CGM 5분 간격, 간헐적 손끝혈당, 기저/볼루스 인슐린, 식사·생활 사건. 원천 혈당 기준 측정도 오차 있음 | 공개 설명, 원자료는 신청 및 DUA 필요. 2024-05 호스팅 중단 후 별도 서명 절차 안내. 의료자료 목적 제한 준수. 자동 보정 의사결정 상태·모든 측정 공개시각은 not found. https://webpages.charlotte.edu/rbunescu/ohiot1dm.html ; https://webpages.charlotte.edu/rbunescu/data/ohiot1dm/OhioT1DM-dataset.html ; https://pubmed.ncbi.nlm.nih.gov/33584164/ |
| BOPTEST, Blum 외 (2021), IBPSA/LBNL 등 | Modelica/FMI 건물 에뮬레이터, 동결 기간별 실행 | 기본 제어, 센서·구동 입력, 외란 시나리오, API 결과·KPI. 정책별 제어 이력을 생성 가능 | 공개 소프트웨어. 수정 BSD 3-clause 계열이며 추가 개선물 제공 조항이 있어 재배포 전 원문 확인. 실제 측정이나 반도체 로트 로그가 아님. https://ibpsa.github.io/project1-boptest/ ; https://github.com/ibpsa/project1-boptest/blob/master/license.md ; https://doi.org/10.1080/19401493.2021.1986574 |
| PC-Gym, Bloor 외 (2024 preprint/2026 저널 호) | 합성 화학 동역학(CSTR, 추출, 결정화 등) | 사용자 정의 setpoint, action/observation, 외란, 제약, reward, NMPC 비교. 관측 지연/독립 교정 이력을 기본 제공하는지는 not found | MIT 소스, 공개 코드. 실제 로트 데이터 아님. 동일한 정보 집합인 기준 제어와 완전 상태 oracle을 혼용 금지. https://arxiv.org/abs/2410.22093 ; https://github.com/MaximilianB2/pc-gym ; https://github.com/MaximilianB2/pc-gym/blob/main/LICENSE ; https://doi.org/10.1016/j.compchemeng.2025.109363 |
| NIST AM Bench 2022 AMB2022-03 | 실제 IN718 레이저 트랙·패드 실험 | 입력 scan strategy, in-situ 열화상, 독립적인 광학 현미경 및 단면 조직 결과. 설계된 조건 변경은 확인 가능. 보정 폐루프 명령 및 공개시각은 not found | NIST 공개 PDR의 DOI 연결·인용 안내 확인. 개별 DOI landing 재열기 실패, 개별 파일 라이선스/결합 키는 not found. 데이터셋의 파일별 조건 확인 후 수집. https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance ; https://doi.org/10.18434/mds2-2716 ; https://doi.org/10.18434/mds2-2718 ; https://doi.org/10.18434/mds2-2775 |
| NIST AM Bench 2025/2026 공개 캠페인 | 실제 통제 측정, 금속 및 고분자 여러 과제 | 공정-구조-물성 참조 측정. 일부 데이터는 후속 공개 진행 | 공개 아카이브; 항목별 DOI·인용·파일 사용 조건 확인. 공정 전체 R2R 보정 이력은 not found. https://www.nist.gov/ambench ; https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance |

**중요:** 위 목록을 서로 합쳐도 원 질문이 요구하는 실제 로트별 recipe, correction history, delayed metrology, independent product measurement, intervention label을 하나의 반도체 스트림에서 완성하지 못한다. **not found**. 합성 실행의 이력 생성 능력은 공개 실측 이력의 대체 증거가 아니다.

### 6.2 검증 라이브러리에 편입할 때 필요한 계약

[제안] 세 가지 검증 트랙을 분리한다.

| 트랙 | 증거·시험 | 판정할 수 없는 것 |
|---|---|---|
| V1 물리 측정 검증 | NIST AM Bench와 같은 독립 물리 산출물, 실측 레시피·공정조건의 결합 | 지연 폐루프의 안정성·경제성 |
| V2 관측 모델 검증 | 다른 검사기·기준시편 대응쌍, 검사 위치, 시간·교정 epoch, MSA 성격의 참조 | 보정 정책을 바꿨을 때의 반사실 결과 |
| V3 정책 폐루프 검증 | BOPTEST·PC-Gym 스타일로 동결 플랜트, 외란, 자원, 정책 API 및 독립 평가를 한 곳에 구현 | 실제 생산과 일치한다는 검증(별도 V1/V2 필요) |

근거: https://www.nist.gov/ambench ; https://doi.org/10.1089/dia.2023.0468 ; https://doi.org/10.1080/19401493.2021.1986574 ; https://doi.org/10.1016/j.compchemeng.2025.109363

자료 메타데이터는 dataset_id@version, 원 URL, 파일 checksum, 단위, 사용 조건, 실제/합성, 레시피·측정·개입 결합 키, 원 관측기와 독립 평가기, 사전/사후 공개 여부, 학습/홀드아웃 구분을 기록한다. AM Bench의 데이터 공개 방식에서 영감을 받은 스키마이며 표준 의무항목을 인용한 것은 아니다.

### 6.3 제약 산업의 지침에서 가져오는 외란 구간과 격리

[관행/지침] ICH Q13(2022 Step 4, FDA 2023 최종 지침), §3.1.5–3.1.7 및 부속 사례는 표본 위치·빈도·검사 소요시간·동역학·교정 공백의 위험과 부적합 물질 diversion 시작/종료를 고려한다. RTD(Residence Time Distribution)는 입력 물질이 하류로 이동하는 시간을 분포로 기술하는 개념이다. https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products

[자체 이식 모델] 일정 흐름·선형 전달 근사가 성립하는 연속 공정에서 입력 오염 분율 c_in(t)과 출력 분율 c_out(t)의 관계를 예시하면:

$$
c_{\rm out}(t)=\int_0^\infty E(\tau)c_{\rm in}(t-\tau)d\tau,\qquad
\int_0^\infty E(\tau)d\tau=1.
$$

E(τ)는 체류시간 확률밀도(s^-1), τ는 s, c는 무차원 분율. 질량유량 $\dot m(t)$가 kg/s이고 diversion 플래그 d(t)∈{0,1}라면 분리량은 $M_{\rm diverted}=\int \dot m(t)d(t)dt$ (kg). 이 식은 분포에 따른 물질 이동을 설명하는 단순 근사이지 ICH가 특정 선형 모델을 의무화한 것이 아니다.

반도체의 이산 wafer/lot에서는 공정 이력과 물리적 로트 identity로 외란 영향 로트 및 미확인 구간을 추적하는 편이 적합하다. RTD를 임의로 wafer 이동에 부여하지 않는다. 재료가 실제로 혼합되는 화학/공통 물리 공정에서는 독립 tracer 시험으로 E(τ)를 검증한 뒤 사용한다. 실제 TAKT 공정의 RTD/격리 폭 수치: **not found**.

## 7. (e) 재현 실험 — age 검문은 항상 좋은가?

### 7.1 실험 설계와 사전 선언된 모델

[자체 계산] 기존 보고서는 사건시간 Kalman 추세 후보를 비교했다. 이번에는 다른 문제, 즉 **나이 감쇠·계측 신뢰 epoch·입력 변경 제한이 같은 EWMA 위에서 어떤 실패를 만드는지** 시험했다. 데이터 없이 공정 계수의 적합성을 주장하는 대신 반례를 명시한다. 실제 개발 등록부에 사전등록한 실험은 아니며, 아래 파라미터/시드 구분을 코드에서 고정하여 실행했다. 따라서 개발과 홀드아웃 구분은 합성 시나리오 설계상 구분이고 독립 기관의 블라인드 시험이 아니다.

$$
y_k^*=u_k+x_k+\epsilon_k^p,\quad
m_k=y_k^*+g_k+\epsilon_k^m,\quad
c_k=g_k+\epsilon_k^c.
$$

u는 가상 레시피 변화(s), y*, x, m, g, c는 nm(목표 0), B=1 nm/s. 코드의 c는 교정 기준시편에서 관측한 bias 추정치이며, 생산 참값을 제어기에 공개하는 것이 아니다. $\epsilon^p,\epsilon^m,\epsilon^c$는 독립 합성 정규오차(표준편차 0.20, 0.35, 0.12 nm). 독립 평가자는 y*를 이용하고 각 제어기는 실제 승인된 생산 측정과 해당 시점 교정 이력만 이용한다. 명시한 σ·감도·한계는 논문의 실측 수치가 아니다.

| 항목 | 값(모두 합성 가정) |
|---|---|
| 지평 | 로트 0–99, 총 100로트/시드/팔 |
| 샘플링 | 짝수 순번 로트 검사 기회, 각각 8% 결과 유실(코드상 미도착), 동일한 난수. 유실 로트도 평가 |
| 지연 | 일반적으로 1·2·3 중 균등한 추가 결정 수 k-j; 다음 로트에 반영 가능할 때 1. heldout/gauge/maint에서 j=26–41이면 6을 추가, maint에서는 j=44–49에도 추가 |
| 교정 기준 | 8로트마다(0,8,...,96, 총 13회) 해당 결정 전에 이용 가능. 모든 팔 동일 검사 기회/교정 비용 가정, B0만 보정에 미사용 |
| 품질 규격·입력 | y*=0±1.5 nm, |u|≤6 s. 후보 C는 |u_k-u_{k-1}|≤0.6 s |
| 기준 B0 | 고정 λ=0.45 EWMA, 과거 실제 입력 제거, 생산계측 bias는 무시 |
| 기준 B1 | B0와 같되 해당 측정의 취득 당시 교정 추정치 c를 제거 |
| 후보 C | B1에 λ의 3로트 반감기, 도착 age>6 폐기, 이미 더 최신 로트를 적용했다면 역순 도착의 보정 반영 제외, 공정정비 또는 교정 추정치 변화>0.75 nm로 epoch 변경 시 과거 in-flight 자료 격리, 추정 h는 유지, 입력 slew 제한 |
| dev | x=0.025k+2.4·1(k≥30), g=0; 시드 0–99 |
| heldout | x=0.025k−2.4·1(k≥30), g=0; 지연 폭주, 시드 1000–1199 |
| gauge | x=0, g=2.2·1(k≥33); 지연 폭주, 동일 홀드아웃 시드 |
| maint | x=0.025k+2.4·1(k≥30)−3.2·1(k≥50); k=50 알려진 정비 완료 사건, bias 0, 지연 폭주 및 두 번째 지연 구간, 동일 홀드아웃 시드 |

C의 교정 epoch는 기준시편 차이로만 바뀐다. 이 가상 임계값은 기준측정 σ로부터 통계적으로 검증한 값이 아니다. 정비 사건은 물리 상태 점프 라벨이고 실제 정비 지속시간·비용은 구현하지 않았다. 이 점은 8절 생산 용량 시험으로 이어질 별도 과제다.

### 7.2 지표

외란 후 창 W는 dev/heldout/gauge의 경우 k=30,...,64, maint는 k=50,...,84, 모두 35로트다. gauge의 실제 bias 시작은 33이므로 초기 세 로트도 포함한 동일 고정 창이다.

$$
N_{\rm OOS}=\sum_{k\in W}\mathbf1(|y_k^*|>1.5),\qquad
f_{\rm OOS}=N_{\rm OOS}/|W|.
$$

$$
O=\max_{k\in W}\max(0,-s_d y_k^*),\qquad
RMSE=\sqrt{\frac{\sum_{k\in W}(y_k^*)^2}{|W|}},
\qquad TV_u=\sum_{k=1}^{99}|u_k-u_{k-1}|.
$$

s_d는 물리 step의 부호(+1 dev, −1 heldout·maint), O는 목표 반대 방향 최대 과도편차(nm), RMSE는 nm, TV_u는 100로트 지평의 총 레시피 변동량(s). gauge에는 공정 step이 없으므로 O 대신 $\max_{k\in W}|y_k^*|$를 사용한다(이 값을 물리 step overshoot라고 부르지 않는다). 지연/epoch에 의해 C가 거부한 결과 수(건/100로트 지평)도 기록한다. OOS 계산에 생산검사 결과를 사용하지 않는다.

### 7.3 실행한 코드 — Python 표준 라이브러리만 사용

아래 코드는 이번 채팅에서 실제로 실행한 실험을 재현한다. 난수는 팔별로 동일한 seed와 배열 순서에서 생성하여 제어 동작에 의해 난수 소비 순서가 변하지 않게 한다. Python random.Random의 gauss 및 choice를 사용한다. 외부 데이터나 패키지가 없다.

~~~python
import random, math, statistics as st
N=100
ARMS=('B0','B1','C')
CASES=('dev','heldout','gauge','maint')

def run(case, arm, seed):
    rng=random.Random(seed)
    pn=[rng.gauss(0,.20) for _ in range(N)]
    mn=[rng.gauss(0,.35) for _ in range(N)]
    an=[rng.gauss(0,.12) for _ in range(N)]
    ds=[rng.choice([1,2,3]) for _ in range(N)]
    drops=[rng.random()<.08 for _ in range(N)]
    u=h=cal=0.; epoch=0; wm=-1
    pending={}; ys=[]; us=[]; ages=[]; rej=0
    for k in range(N):
        a=.025*k if case in ('dev','heldout','maint') else 0.
        if case=='dev' and k>=30: a+=2.4
        if case=='heldout' and k>=30: a-=2.4
        if case=='maint' and k>=30: a+=2.4
        if case=='maint' and k>=50: a-=3.2
        g=2.2 if case=='gauge' and k>=33 else 0.
        if case=='maint' and k==50:
            epoch+=1
            if arm=='C': wm=-1
        if k%8==0:
            newcal=g+an[k] # check standard available before decision
            if arm=='C' and abs(newcal-cal)>.75:
                epoch+=1; wm=-1 # quarantine older calibration epoch
            cal=newcal
        for j,m,uj,cj,ej in sorted(pending.pop(k,[])):
            age=k-j
            if arm=='C' and (ej!=epoch or j<=wm or age>6):
                rej+=1; continue
            z=m-uj-(cj if arm!='B0' else 0.)
            w=.45 if arm!='C' else .45*2**(-(age-1)/3)
            h=(1-w)*h+w*z
            if arm=='C': wm=j
            ages.append(age)
        target=max(-6,min(6,-h))
        u=target if arm!='C' else max(u-.6,min(u+.6,target))
        y=u+a+pn[k]
        ys.append(y); us.append(u)
        if k%2==0 and not drops[k]:
            d=ds[k]
            if case in ('heldout','maint','gauge') and 26<=k<42:
                d+=6
            if case=='maint' and 44<=k<50: d+=6
            pending.setdefault(k+d,[]).append((k,y+g+mn[k],u,cal,epoch))
    lo,hi=(50,85) if case=='maint' else (30,65)
    v=ys[lo:hi]
    s=1 if case=='dev' else -1
    ov=max(0,max(-s*y for y in v)) if case!='gauge' else max(map(abs,v))
    return (sum(abs(y)>1.5 for y in v),
            ov,math.sqrt(st.mean(y*y for y in v)),
            sum(abs(us[i]-us[i-1]) for i in range(1,N)),rej)

def main():
    for case in CASES:
        seeds=range(100) if case=='dev' else range(1000,1200)
        res={arm:[run(case,arm,s) for s in seeds] for arm in ARMS}
        print(case,len(res['B0']))
        for arm in ARMS:
            print(arm,[round(st.mean(x),4) for x in zip(*res[arm])])
        for a,b in [('B1','B0'),('C','B1')]:
            diffs=[tuple(x-y for x,y in zip(v,w))
                   for v,w in zip(res[a],res[b])]
            print(a+'-'+b,[(round(st.mean(d),4),
                            round(1.96*st.stdev(d)/math.sqrt(len(d)),4))
                           for d in zip(*diffs)])
if __name__=='__main__': main()
~~~

유의: 코드에서 g를 사용해 생산계측 및 기준시편 관측을 생성하는 환경 역할과, 제어기가 c 및 m을 소비하는 역할은 논리적으로 구분된다. 실제 TAKT 통합에서는 별도의 객체/권한으로 분리하고 oracle leak 검사를 수행해야 한다. 측정 취득은 처리 직후로 단순화, 공개는 정수 결정 시각으로 가정, physical clock은 구현하지 않았다. B1/C에는 당시 추정 교정값만 전달된다. 교정 이후 과거 계측을 새로운 bias로 소급 수정하지 않는다.

### 7.4 결과 — 직접 실행한 평균값

각 셀은 해당 시드에 대한 지표 평균이다. OOS 분모는 매 시드 35로트, dev 3,500로트/팔, 각 홀드아웃 7,000로트/팔. TV 및 거부 결과는 전체 100로트/시드 지평에서 계산했다.

| 조건(시드 수) | 팔 | OOS 로트/35 | 반대 과도편차 또는 최대절대편차 nm | RMSE nm | TV_u s | 거부 건/100로트 |
|---|---|---:|---:|---:|---:|---:|
| dev (100) | B0 | 3.100 | 0.3798 | 0.8303 | 9.0481 | 0 |
| dev (100) | B1 | 3.110 | 0.3993 | 0.8348 | 9.2074 | 0 |
| dev (100) | C | 4.370 | 0.3237 | 0.9317 | 7.8791 | 0 |
| heldout (200) | B0 | 8.040 | 0.6429 | 1.0976 | 8.3672 | 0 |
| heldout (200) | B1 | 7.965 | 0.6538 | 1.1010 | 8.5191 | 0 |
| heldout (200) | C | 13.535 | 0.4850 | 1.3332 | 5.8916 | 7.470 |
| gauge (200) | B0 | 20.555 | 2.6775 | 1.6991 | 8.2600 | 0 |
| gauge (200) | B1 | 0.820 | 1.5012 | 0.5284 | 9.0430 | 0 |
| gauge (200) | C | 0.000 | 0.6664 | 0.2856 | 4.6913 | 7.470 |
| maint (200) | B0 | 4.965 | 0.6248 | 1.0171 | 12.1519 | 0 |
| maint (200) | B1 | 5.015 | 0.6318 | 1.0237 | 12.3190 | 0 |
| maint (200) | C | 0.345 | 0.6555 | 0.4499 | 5.9143 | 10.175 |

짝 차이 $\delta_i=C_i-B1_i$에 대해 평균과 95% 근사 구간 $\bar\delta\pm1.96s_\delta/\sqrt{n_{\rm pair}}$를 계산했다. n_pair는 독립적인 seed 짝 수, s_δ는 짝 차이 표준편차. 아래 구간은 합성 seed에 대한 기술적 정규근사이며 다중검정 보정이나 현장 모집단 추론이 아니다.

| 조건 | C−B1 OOS 차이 로트/35 [구간] | 과도편차 차이 nm [구간] | RMSE 차이 nm [구간] | TV 차이 s [구간] |
|---|---|---|---|---|
| dev | +1.260 [1.0618,1.4582] | −0.0755 [−0.0872,−0.0638] | +0.0969 [0.0901,0.1037] | −1.3283 [−1.3970,−1.2596] |
| heldout | +5.570 [5.2909,5.8491] | −0.1689 [−0.1896,−0.1482] | +0.2322 [0.2178,0.2466] | −2.6275 [−2.7192,−2.5358] |
| gauge | −0.820 [−0.9545,−0.6855] | −0.8349 [−0.8910,−0.7788] | −0.2428 [−0.2575,−0.2281] | −4.3517 [−4.4965,−4.2069] |
| maint | −4.670 [−4.9071,−4.4329] | +0.0237 [0.0139,0.0335] | −0.5738 [−0.5905,−0.5571] | −6.4047 [−6.5713,−6.2381] |

독립 교정의 효과를 분리한 gauge 조건 B1−B0의 OOS 차이는 −19.735 로트/35 [−19.9148,−19.5552]이다. 이 차이는 독립 기준시편의 신뢰할 수 있는 가상 관측을 추가 사용한 효과이며, 교정이 정확하거나 싸다는 현장 실증은 아니다.

### 7.5 해석과 반증

- heldout: B1은 1,593/7,000 OOS(22.76%), C는 2,707/7,000(38.67%)이다. +15.91 percentage points. C는 stale 결과를 거부하며 새 결과 부족 기간에 따라잡지 못했고, 반대 방향 overshoot는 더 작다. 더 작은 overshoot가 전체 품질 우위를 뜻하지 않는다는 반례다.
- gauge: B0 4,111/7,000(58.73%), B1 164/7,000(2.34%), C 0/7,000. 물리 외란이 없음에도 B0가 계측기 편향을 공정 오프셋으로 해석했다. C의 0은 이 합성 seed에서의 관측이고 미래 위험 0의 증명이 아니다. 이 사례는 의도적으로 지연 폭주와 bias 변화가 중첩하므로 일반적인 bias 발생 시기의 효과는 다른 시험이 필요하다.
- maint: B1 1,003/7,000(14.33%), C 69/7,000(0.99%)로 정비 이후 창에서 개선되었다. 그러나 C가 정비 전 외란에 이미 덜 반응한 효과도 섞여 있다. 정비 후 창만으로 전체 생산기간의 우월성을 주장할 수 없다. overshoot 차이도 소폭 증가했다.
- dev에서도 C의 OOS와 RMSE가 증가했다. 감쇠, stale cutoff, epoch 격리, slew를 묶은 후보이므로 개별 요소의 인과적 기여는 이 시험만으로 식별할 수 없다. 이후 개별 ablation을 분리한다.
- **판정:** B1과 비교하여 heldout OOS가 큰 폭으로 악화되었으므로 C의 일반적 도입은 기각. B0→B1의 독립 교정 사용 여부는 별도 검문/현장 보정 시험 대상으로 유지한다. 위 결과는 nominal B=1, 독립 오차, 가상 편향·지연에서만 성립한다. 감도 불일치, 다변량 품질, 검사/정비 queue의 내생 변화, 실제 물리 안정성 및 경제성 검증은 **not found**. 직접 합성 실행 결과이므로 외부 논문에 수치를 귀속하지 않는다.

## 8. 적응 검사와 실제 개입 평가 — 통계·경제에서 가져오는 반사실

### 8.1 적응적 표본선택과 추론

[확립/조건부] Hadad, Hirshberg, Zhan, Wager, Athey(2021), PNAS 118(15), e2014602118은 적응 실험에서 단순 평균의 편향과 선택 확률이 0에 가까워지는 역확률 가중의 문제를 지적하고, augmented inverse propensity estimator 항의 적응 가중으로 추론을 개선하는 방법을 분석했다. https://doi.org/10.1073/pnas.2014602118 ; 공개본 https://arxiv.org/abs/1911.02768

[제안/자체 유도] 위험한 로트만 검사할 경우 검사된 로트 중 OOS를 전체 OOS로 해석하면 안 된다. 독립 감사 대상으로 뽑힐 사전 확률 $p_i=P(S_i=1\mid\mathcal I_i)$가 알려지고 0보다 크며, 해당 조건부 표본추출 설계와 참조 측정이 유효하다면 전체 N로트의 OOS 평균을 Horvitz–Thompson형 식으로 추정할 수 있다.

$$
\widehat f_{\rm OOS}=\frac1N\sum_{i=1}^N\frac{S_iY_i^{ref}}{p_i}.
$$

S_i는 감사 표본 포함 여부, $Y_i^{ref}$는 독립 기준상 OOS 여부(0/1), N은 대상 전체 생산 로트 수, p_i는 무차원 포함 확률. 조건부로 $E[S_iY_i^{ref}/p_i]=Y_i^{ref}$인 설계를 가정한다. 독립 기준 측정 누락이나 선택 확률 미기록·0인 층에서는 이 식이 전체 모집단을 복원하지 못한다. 감사 확률은 생산 검사 요청 확률과 분리하고, 희귀 strata에서도 독립 검사 기회를 유지한다.

단일 정책 결정에 대한 off-policy 평가의 개념적 가중치는 $\pi(a_i|H_i)/e(a_i|H_i)$로, e는 실제 행동 선택확률, π는 평가 대상 행동확률, H_i는 당시 정보 이력이다. 제어 동작이 다음 상태·정비·관측에 영향을 주는 다단계 폐루프에서는 한 단계 가중만으로 충분하지 않다. 경로 확률, 순차적 교란, positivity와 모델 오류를 검토해야 한다. 따라서 과거에 실행되지 않은 정책의 안전·품질·비용을 센서 row 재가중만으로 증명했다고 하지 않는다. Hadad 등의 적응 가중 추론은 중요한 경고이지 이 문제 전체에 대한 해결 정리가 아니다.

[제안] 실험 라이브러리에는 다음을 남긴다. 정책 버전과 적용 범위, feasible action set, 실제 선택과 확률(확정 정책이면 0/1), 공개 정보 cutoff, 모든 검사 요청과 미도착, 독립 감사의 포함확률, 장비/제품/lot 그룹, 유지보수 승인과 완료, 그리고 관측되지 않은 결과 여부. 난수 seed는 환경, 검사/교정, 정책 무작위화 등 독립 스트림으로 관리한다. 출처 근거: https://doi.org/10.1073/pnas.2014602118 ; https://doi.org/10.1016/j.jprocont.2007.07.005 (기존 보고서의 직접 검사전략 근거, 개념 연결에만 재인용).

### 8.2 비교 시험 구조 — BOPTEST와 PC-Gym의 적용

[관행] BOPTEST의 공통 실행환경은 물리 에뮬레이터, 기준 제어, API를 분리하고 KPI를 환경 쪽에서 계산한다. Blum 외(2021)는 학습/검증 운전 기간과 시험 기간의 구분을 논의한다. PC-Gym은 화학 공정의 여러 외란·제약·보상에서 RL을 NMPC와 비교하는 공개 환경을 제공한다. 출처: https://doi.org/10.1080/19401493.2021.1986574 ; https://ibpsa.github.io/project1-boptest/ ; https://doi.org/10.1016/j.compchemeng.2025.109363 ; https://arxiv.org/abs/2410.22093

[제안] TAKT에서 실험 API와 평가 책임을 다음과 같이 나눈다.

- reset(snapshot_id, seed, scenario_version): 고정 물리 환경·장비상태·대기 중 관측·정비 epoch·난수 상태 복원.
- observe(decision_time): 승인된 정보만 반환. 계측 공개 이벤트 이전 참조 결과에 접근 불가.
- propose(action): 제어 후보, 근거 결과 IDs, 정책 버전 기록.
- apply(action): 안전 검문 결과와 실제 레시피, 시작/종료 이벤트 기록. 개입 후 행위에 따라 환경을 실제로 재진행.
- score(evaluator): 별도 독립 평가값 및 사전 합의 KPI로 평가; 정책은 평가자의 잠재 참값에 접근하지 못함.
- trace(): 결과의 원 시각, 제어 적용 시각, 평가 분모, 정책 변경 및 정비/검사 자원 이벤트를 감사 가능하게 보존.

BOPTEST에서 온도 불편을 시간과 zone 수로 정규화하는 방식(논문 §3.4.1)을 참고해 OOS 개수만이 아니라 규격 이탈 크기 및 생산 영향도 공개한다.

$$
D_{\rm spec}=\frac{1}{N}\sum_{k=1}^N
\bigl[\max(LSL_k-y_k^{ref},0)+\max(y_k^{ref}-USL_k,0)\bigr].
$$

D_spec은 로트당 규격 외 편차(nm/로트의 산술 평균, nm), N은 독립 판정된 전체 대상 로트 수. 미판정 로트는 0 편차로 넣지 않는다. 전체 집단에 참조가 없으면 평가 가능 수, 결측, 감사추정 방식을 표기한다. 생산 hold로 미완 로트가 증가했는지도 별도 장부와 연결한다. 건물의 degree-hour 수치·비용 가중치를 그대로 쓰지 않는다. 근거: https://doi.org/10.1080/19401493.2021.1986574

### 8.3 다음 시험의 기준판·홀드아웃·무효 조건

| 시험 팔 | 동결 조건 | 판정 |
|---|---|---|
| P0 현행 기준판 | 현재 활성 정책, 동일 시나리오·seed·검사/정비 상태 | 반드시 실제 구현 확보, 현재 자료는 not found |
| P1 기준 A/B 검증 | 동일 제어기·검사 계획, 교정 기준시편 사용 여부와 bias/공정 step 개입만 변경 | 실제 품질과 측정 오차를 분리, 기준기 불확도 포함 |
| P2 제어 후보 ablation | age weighting만, epoch만, slew만, 전체 검문; 동등한 관측·자원 | heldout OOS, overshoot, 제약, 장기 미갱신, 처리량 비교 |
| P3 검사 계획 | 동일한 제어기, periodic vs age vs VoI; 같은 검사·교정 용량 한도 | 공유 대기열·정보 age·실제 OOS·검사비 및 독립 감사 |
| P4 공동 정비 정책 | 불완전 정비 회복 및 duration 분포, 공정/계측기 정비 분리, DES 지평 동일 | 정비 후 회복과 good lots/h, 미완 로트, 비용·품질 공동 비교 |
| P5 실제 참조 시험 | 학습/개발에 사용하지 않은 제품·챔버·교정 epoch·지연 패턴·외란 규모 | 현장 기준값과의 일치도 및 가정 파괴 확인 |

다음의 기본 무효/기각 계약은 **제안**이며 실제 승인된 TAKT 임계값은 not found. 홀드아웃에서 paired OOS 차이의 상한이 사전에 정한 비열등 마진보다 크거나, 절대/반대 방향 overshoot가 사전 안전한계를 넘거나, 제품이 안정인데 계측기 편향 개입으로 불필요한 recipe 보정이 실제 불량을 증가시키면 채택하지 않는다. 정비/검사 때문에 평가 기간 생산량·미완량·비용이 사전 마진을 넘으면 경제적 채택을 기각한다. 미래 정보 유출, 독립 평가의 사후 변경, seed의 선택적 제외, 평가 도중 임계값 조절은 실험 무효. 현행 기준판 및 운영 허용 마진의 확정이 필요하다. 이번 C는 7절의 OOS 반례 때문에 이러한 보수적 판정의 개선 후보로 남길 수는 있어도 기본 제어기로 승격할 수 없다.

## 9. 확립·관행·조건부 주장 및 조사 한계의 최종 구분

| 분류 | 채택할 내용 | 채택하지 않을 내용 |
|---|---|---|
| 확립된 정의/조건부 정리 | 정보 신선도와 지연 구분, 특정 선형/가우스 통신 모델 VoI, 명시한 조건의 EWMA 수렴 계산 | age가 짧으면 무조건 안전, 모든 지연에서 EWMA 안정, regret=OOS 보장 |
| 해당 분야의 검증 관행 | Q13의 동역학·표본·격리 고려, 센서 기준 비교, BOPTEST/PC-Gym 공통 벤치마크, NIST 독립 실측 | 의약 규제 기준 또는 의료 수치가 반도체에 직접 적용됨 |
| 조건부 최적화·논쟁적 이식 | 생산·정비·불완전 검사 결합, 불확실성 안전 필터, 적응 검사 추론 | 문헌 최대 비용 절감율과 RL 개선율을 TAKT 상수로 쓰기, 실측 없는 모델 최적화를 현장 안정성으로 부르기 |
| 직접 계산 | C의 stale/epoch/slew 묶음은 현재 합성 비교에서 장단점이 명확, 일반 승격 기각 | 실제 공정 coefficients 및 실제 OOS/처리량 개선 검증 완료 |

근거: https://doi.org/10.1109/JSAC.2021.3065072 ; https://doi.org/10.1109/TAC.2021.3113472 ; https://doi.org/10.1016/j.automatica.2021.109597 ; https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1073/pnas.2014602118 ; https://proceedings.mlr.press/v306/lee26o.html

조사 한계 및 의사결정 공개:

- 기존 GitHub 보고서의 전체 텍스트를 읽어 제목과 URL 목록을 추출했다. 기본 R2R 이론·반도체 데이터는 선행 문서에 맡기고 새로운 자료 중심으로 작성했다.
- AoI 및 ICH 원문 PDF의 관련 페이지를 이미지와 텍스트로 확인했다. VoI 저자 공개 PDF는 텍스트/정리 확인, 해당 페이지 이미지 요청은 실패했다. 일부 Elsevier, NEJM, PMC, PNAS 관련 페이지의 재열기에 403 또는 보안 확인이 발생했다. 해당 항목은 확보한 초록·출판사 표·저자 소속기관 기록·공개 사본의 범위로 제한했다. 예를 들어 2024 OR의 최대 87% 효과의 비교 조건과 분모 세부사항은 not found로 남겼다.
- NIST 개별 DOI 상세 페이지 재열기가 실패했다. 공식 직접 데이터 목록과 인용 지침은 확인했으나 실제 파일 결합 키·개별 라이선스의 추가 확인은 남았다. OhioT1DM 자료 신청 및 원자료 수집, IndPenSim/NIST 파일 원자료 다운로드와 재분석, 실제 TAKT 소스 실행은 수행하지 않았다.
- 2021–2026 연구는 직접 찾은 근거 범위이고 완전한 체계적 문헌고찰/메타분석이나 산업 채택률 조사로 볼 수 없다. 요청된 완전한 실제 로트 단위 데이터셋, 공정별 coefficient와 검증된 실제 지연 한계, 정비 경제효과는 **not found**.
- 7절 합성 시험의 가중치, cutoff, 기준시편 빈도, seed와 허용 규격은 본 연구의 가정이다. 사용자 승인값이 아니며 산업 권장값도 아니다. 실제 경제성과 실제 불확실성 보장은 검증되지 않았다. 이를 명시한 반례로만 사용한다.
- 최종 판정: 새로 도입할 것은 age 및 정보 가치 관측, 기준 A/B 분리, 독립 정책 검문과 공동 자원·비용 시험 설계이다. 단순 나이 감쇠 제어기의 무조건 도입은 기각한다.

## 10. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | 이번 시각이 바꾸는 것 / 근거 수준 | 원 출처 URL |
|---|---|---|
| T109-A01 | 결과별 latency만 보던 지표에 스트림별 AoI, 미갱신 꼬리, 물리시간과 로트 나이를 추가 [확립 개념/제안] | https://doi.org/10.1109/JSAC.2021.3065072 |
| T109-A02 | 검사 요청의 가치를 회피 가능 품질손실과 검사·대기 비용으로 비교하되 공유 용량을 고려 [조건부/제안] | https://doi.org/10.1109/TAC.2021.3113472 ; https://doi.org/10.1109/TAC.2022.3194125 ; https://doi.org/10.1016/j.ijpe.2021.108140 |
| T109-A03 | 검사 bias 교정 기준과 평가 전용 제품 참조를 분리, 검사 오류율을 독립 분모로 추정 [실측 방법/제안] | https://doi.org/10.1089/dia.2023.0468 ; https://doi.org/10.1056/NEJMoa2205225 ; https://doi.org/10.1016/j.jmsy.2024.10.020 |
| T109-A04 | 제안 레시피와 실제 적용 레시피 사이에 불확실성·제약 검문을 배치, 불가 시 별도 보정 동결/hold [조건부/제안] | https://doi.org/10.1016/j.automatica.2021.109597 ; https://doi.org/10.1146/annurev-control-071723-102940 |
| T109-A05 | 정비 후 완전 복구를 당연시하지 않고 공정과 계측기의 상태·시간의존 관측·정비비를 별개로 모델링 [조건부/제안] | https://doi.org/10.1016/j.ejor.2023.05.022 ; https://doi.org/10.1016/j.jmsy.2024.10.020 ; https://doi.org/10.1016/j.ress.2025.110896 |
| T109-A06 | 외란 영향 로트와 검사 공백을 추적, 격리 시작/종료 및 품질 회복을 독립 판정 [지침의 전이] | https://database.ich.org/sites/default/files/ICH_Q13_Step4_Guideline_2022_1116.pdf ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/q13-continuous-manufacturing-drug-substances-and-drug-products |
| T109-A07 | 적응 검사 로그에 사전 포함확률을 저장하고 독립 감사층을 유지, 단순 검사 불량률로 정책 우위 주장 금지 [통계/제안] | https://doi.org/10.1073/pnas.2014602118 |
| T109-A08 | 물리 실측 검증과 제어 벤치마크 분리, 동결 baseline·외란·seed·정보 API·평가자 도입 [공개 검증 관행] | https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance ; https://doi.org/10.1080/19401493.2021.1986574 ; https://doi.org/10.1016/j.compchemeng.2025.109363 |
| T109-A09 | 합성 배치 전략과 실제 독립 참조 데이터의 메타데이터를 다르게 표시. 실제 완전 로트 기록은 not found [공개 자료] | https://doi.org/10.17632/npt257bjxn.1 ; https://webpages.charlotte.edu/rbunescu/ohiot1dm.html ; https://doi.org/10.18434/mds2-2716 ; https://doi.org/10.18434/mds2-2718 |
| T109-A10 | 지연 ML을 독립 후보로 시험하고 regret와 안정성/규격을 분리; C 후보의 무조건 승격 기각 [조건부 이론/7절 합성 반례] | https://proceedings.mlr.press/v306/lee26o.html ; https://doi.org/10.1109/JSAC.2021.3065072 ; https://doi.org/10.1016/j.automatica.2021.109597 (7절 수치는 본 보고서 자체 실행이며 외부 실측 아님) |
| T109-A11 | 동일한 결정 시간/자원 한도와 실제 품질 OOS·overshoot·좋은 로트 처리율·비용의 홀드아웃 판정 계약을 먼저 동결 [제안] | https://doi.org/10.1080/19401493.2021.1986574 ; https://doi.org/10.1056/NEJMoa2205225 ; https://doi.org/10.1016/j.ijpe.2021.108140 |
