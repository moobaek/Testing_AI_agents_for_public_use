---
id: M130-webgpt-adjacent
question_id: M130
domain: manufacturing-processes
source: webgpt-adjacent
title: 도장품 냉각의 재도장·취급 가능 온도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COOL_A,SENSOR_PAINT_COOL_B,SENSOR_PAINT_FINAL_COOL 행의 공정 모델·실측 연결 한계
---
# M130 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 코팅 부품의 취급 가능 온도까지 냉각 시간 — 이웃 분야의 모델 축약, 계측, 제어 및 검증 (2021–2026)

조사일: 2026-11-29. 대상: 배터리·금속가공·도장·조립·이송 등 이산 공정에서 냉각 후 취급하는 작업물. 범위: 완전 경화된 고체 도막을 가진 부품의 공랭을 중심으로, 이웃 산업의 열 모델·실험 방법·제어·통계가 제공하는 추가 증거를 조사한다. 사람의 화상 안전이나 배터리 열폭주 방지 인증을 대체하는 문서는 아니다.

## 0. 기존 조사와 차별화 및 결론

기존 일반 조사 원문을 GitHub master에서 읽었다(읽은 파일 blob SHA f4f4604f4cef86683fbd87600df2c0cb825a681e). https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M130/webgpt.md

기존 조사는 합산 열용량, 대류·복사 분리, 기판–도막 2상태 RC, 두께 방향 유한체적, 도장 알루미늄 자연냉각, 강판 공랭, 도막 계측 표준, 변동풍속 검증 계약을 이미 다루었다. 본 보고서는 그 내용을 되풀이하기보다 다음 다섯 가지를 추가한다.

| 분야 | 새로 가져올 내용 | 적용 판정 및 근거 |
|---|---|---|
| 수학적 모델 축약 | 형상과 물성의 분포를 반영하는 Biot 오차 지표, 평균온도 근사의 방향과 한계 | 조건부 채택. 2024년 프리프린트의 해석 결과. https://arxiv.org/abs/2412.16357 |
| 식품 냉각·냉장물류 | 실제 열유속을 별도 계측해 열전달계수를 식별하고, 적재 내 가장 느린 위치를 추적 | 실험 방법 채택, 사과의 계수·내부 전도식은 이식 금지. https://doi.org/10.1016/j.ijrefrig.2024.11.023 |
| 배터리·전력전자 | 방향별 열저항망, 열임피던스의 다중 시상수, 독립적인 물성/경계조건 시험 | RC 모델과 식별 절차 채택, 셀·반도체 계수 이식 금지. https://doi.org/10.1016/j.mejo.2023.105742 ; https://doi.org/10.3390/wevj15060270 |
| 적층 금속 제조(WAAM) | 고정 대기시간 대신 온도 기준으로 공정 전환, 시간과 온도 균일성의 다목적 제어 | 스케줄러와 레버 설계에 채택. https://doi.org/10.1007/s40964-024-00597-x ; https://doi.org/10.1007/s00170-026-19374-x |
| 열저장·공개 벤치마크·통계 | 반복 운전 데이터와 교정 정보, 실험 단위의 분리, 도달시간의 단측 보수적 예측 | 부분 검증용 채택. 실제 도막의 독립 검증과 구분. https://doi.org/10.17632/3pp86gdvh4.2 ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |

**추천 모델은 여전히 에너지 보존형 저차 열상태 모델이다.** 그러나 기본 1상태 모델을 승인하는 조건을 형상 의존 오차, 독립적으로 식별 가능한 경계계수, 취급면의 실제 온도 관측이라는 세 조건으로 강화한다. 이웃 분야 문헌은 이 세 조건의 필요성과 구현 방법을 뒷받침한다. 특정 산업의 h를 다른 산업에 복사하거나, 평균온도에 대한 오차 정리를 국부 최고온도 보장으로 바꾸거나, 센서 자체의 정확도를 실제 공정 정확도로 해석하지 않는다.

근거 등급: [확립] 보존법칙·수학적 유도·공개 표준의 확인된 범위, [실험] 문헌에서 실제 측정한 특정 조건의 결과, [실무] 이웃 분야에서 쓰이는 절차, [조건부/논쟁] 이상화 조건 또는 데이터 분포에 종속된 주장, [제안] 본 연구의 설계·시험 계약(실증된 결과 아님). not found는 이번 검색에서 필요한 근거를 확인하지 못했다는 뜻이다.

가정: (1) 시작점은 가열/경화 후 해당 냉각 공정으로 작업물 상태가 인계되는 순간. (2) 공랭 중 재료 반응·증발·상변화·발열이 무시될 수 있을 때만 수동 열망을 적용한다. (3) 온도 한계는 다음 공정의 품질/접촉 조건에서 주어진다. 사람의 피부 접촉 기준을 일반 로봇이나 도막에 그대로 적용하지 않는다. ISO 13732-1의 공개 범위: https://www.iso.org/standard/43558.html . (4) 제조 시뮬레이터의 실제 시간 틱은 미제공이다. 물리시간과 이산 사건 시간을 구별한다. (5) 내부 공통 엔진 브리프(02-COMMON-ENGINE-BRIEF.md, 2026-11-28 작성, 11-23 기준)는 열교환 및 상태 복원 기능을 기술하지만 독립 실험 정확도 승인 사례는 없다고 한다. 따라서 아래는 기존 기능 위에 얹을 검증 제안이며 구현 완료나 승인 결과가 아니다.

검색 범위: 2021–2026의 수치해석, 식품 냉각, 배터리 열관리, 전력전자 패키지, WAAM, 열저장 공개 데이터, AM Bench, 예측구간을 우선 검색하였다. 2021년 이전 자료는 표준과 확립된 방법의 연결에만 썼다. 공개 원문/출판사 페이지/기관 데이터 설명을 확인하였으며 일부 출판사 전문은 접근하지 못해 초록 수준으로 표시하였다. PDF 본문 텍스트와 표 설명은 확인했으나 페이지 스크린샷 요청은 캐시 오류로 실패했다. 그림의 픽셀 수준 재판독, 원시 파일 전체 다운로드·실행, 독립 held-out 점수 산출은 하지 않았다. 2026년까지 발견한 자료를 정리한 것이며 전수 문헌조사는 아니다.

## 1. (a) 공정 경계와 측정 — 냉각계수를 부품 온도곡선에서 분리하는 방법

### 1.1 작업물·경계·관측 위치의 계약

[제안] 배터리 열관리에서 셀 내부와 외표면, 전력전자에서 접합부와 케이스, 식품에서 적재의 서로 다른 위치를 분리하는 것처럼 M130에서도 부품·도막·치구·공기·벽의 상태 소유자를 구분한다. 해당 분야의 실제 방법: Yang, Gao, Zhang, Luo, Duan (2021), Applied Thermal Engineering, 116746, 내부 열전대와 외부 온도에 관한 실험 https://doi.org/10.1016/j.applthermaleng.2021.116746 ; Bai et al. (2023), Microelectronics Journal 135, 105742 https://doi.org/10.1016/j.mejo.2023.105742 ; Hoffmann et al. (2025), International Journal of Refrigeration 170, 60–69 https://doi.org/10.1016/j.ijrefrig.2024.11.023 .

시작 시점에는 직전 설비의 설정온도가 아니라 실제 온도장(또는 독립 측정으로 검증된 초기 열상태)을 인계한다. 끝은 냉각실을 나오는 때가 아니라 다음 공정이 요구하는 위치/기간의 온도 조건을 만족한 때이다. 단, 예측 종료와 실제 반출 명령은 별도 사건이다. 기본 물리: Lienhard & Lienhard (2024), A Heat Transfer Textbook, 6th ed., https://ahtt.mit.edu/ . 공정 전환 방식의 사례: https://doi.org/10.1007/s00170-026-19374-x .

| 측정량 / 계약 키 | 기호·단위 | 독립 측정·경계 조건 | 근거와 한계 |
|---|---|---|---|
| 기판 질량, 도막 질량, 치구 질량 | \(m_s,m_c,m_f\) kg | 동일 ID의 경화 전/후를 계량하되 용제 손실·산화·잔류물이 있으면 차분을 도막 질량으로 확정하지 않는다. 치구 열용량은 별도. | NIST 질량 교정 https://www.nist.gov/programs-projects/calibration-mass-standards ; 도막 측정 https://www.iso.org/standard/71583.html |
| 비열, 열확산율, 밀도 | \(c_{p,i}(T)\) J/(kg K), \(\alpha_i\) m²/s, \(\rho_i\) kg/m³ | 기판·완전 경화 쿠폰을 별도 DSC/열확산율 시험으로 측정; \(k_i=\rho_i c_{p,i}\alpha_i\) W/(m K). 이방성이 있는 경우 방향별 k를 측정하고 단일 값으로 강제하지 않는다. | ASTM E1269-24 https://store.astm.org/e1269-24.html ; E1461 https://store.astm.org/standards/e1461 ; 배터리 열물성 계측의 문제: Shi et al. (2024), eTransportation 20, 100321 https://doi.org/10.1016/j.etran.2024.100321 |
| 코팅 두께 및 면적 | \(\delta_c(x)\) m, \(A_c\) m² | 완성 도막 두께 지도, 로트·모서리·가려지는 면 식별. 계측 방식과 기판 적합성을 기록. | ISO 2808:2019 https://www.iso.org/standard/71583.html ; ASTM D7091-21 https://store.astm.org/d7091-21.html |
| 기판·코팅·치구 온도 | \(T_s,T_c,T_f\) K | 적어도 취급면과 느린 열경로의 내부/뒤쪽, 필요시 치구를 구분. 센서의 정확한 위치·부착·응답 기록. | Yang et al. https://doi.org/10.1016/j.applthermaleng.2021.116746 ; ASTM E220-25 https://store.astm.org/e0220-25.html |
| 국소 공기·벽 온도 | \(T_a(t),T_r(t)\) K | 각각 시계열; 공기 센서의 열복사 영향 관리, IR 반사 배경 및 방사율 기록. | 열전달 교재 https://ahtt.mit.edu/ ; ASTM E1933 https://store.astm.org/standards/e1933 |
| 부품의 상대 풍속 및 방향 | \(u_j(t)\) m/s | 팬 회전수 외에 실제 적재 위치의 풍속 지도와 역류/차폐 기록. 풍속계 교정 범위와 검출한계 확인. | NIST https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed ; 적재 위치별 실험 https://doi.org/10.1016/j.ijrefrig.2024.11.023 |
| 열유속, 유틸리티 | \(q''_j\) W/m², \(P_{\rm fan}\) W, \(\dot V\) m³/s | 기준 쿠폰/센서로 열유속과 온도차를 동시에 측정; 팬 소비전력·공기유량은 별도 장부. | Hoffmann et al. (2025), Eq. 7 및 계측 방법 https://potsdam-summer-school.org/wp-content/uploads/2025/06/Hoffmann-et-al-2025-Heat-transfer-in-large-bins-during-the-apples-cool-down-process.pdf |

질량으로부터 열용량을 산출하는 식은 공정에 무관하다. 얇고 균일한 도막의 근사 질량과 합산 열용량:

$$
m_c=\sum_j\rho_{c,j}A_{c,j}\delta_{c,j},\qquad
C(T)=\sum_i m_i c_{p,i}(T).
$$

\(C\) [J/K], 각 \(\rho\) [kg/m³], \(A\) [m²], \(\delta\) [m]. 곡률·두께가 큰 도막은 실제 체적 사용. \(1\,\mu{\rm m}=10^{-6}\,{\rm m}\). 이는 질량과 현열의 정의에서 유도된다. 출처: https://ahtt.mit.edu/ ; 도막 두께 측정 https://www.iso.org/standard/71583.html .

### 1.2 식품 냉각의 직접 열유속 계측: 온도곡선 적합과 다른 증거

[실험] T. G. Hoffmann, M. Linke, U. Praeger, A. D. Sonawane, F. Büchele, D. A. Neuwald, R. Jedermann, B. Sturm, P. V. Mahajan (2025), “Heat transfer in large bins during the apples cool-down process”, International Journal of Refrigeration 170, 60–69. https://doi.org/10.1016/j.ijrefrig.2024.11.023 ; 공개 원문 https://potsdam-summer-school.org/wp-content/uploads/2025/06/Hoffmann-et-al-2025-Heat-transfer-in-large-bins-during-the-apples-cool-down-process.pdf .

사과 적재 냉각 연구는 열유속 센서를 실제 과실 표면에 적용하고 공기 및 표면온도를 함께 측정했다. 두 개의 Peltier 센서(각 10×10×4 mm)를 서로 반대편에 부착하고, 기준 열유속 센서를 사용해 보정했다. 온도 센서도 별도 온도범위에서 교정했다. 이 방식은 모든 것을 부품 평균온도 감소율로부터 추정하는 것과 달리 열유속이라는 독립 관측량을 추가한다. 논문의 실험 방법 및 Eq. 7. https://doi.org/10.1016/j.ijrefrig.2024.11.023 .

M130에서는 외향 열유속이 양인 부호를 채택한다.

$$
h_{\rm conv}=\frac{q''_{\rm total}-q''_{\rm rad}-q''_{\rm other}}{T_{\rm surf}-T_a}.
$$

\(h_{\rm conv}\) [W/(m² K)], 열유속 [W/m²], 온도차 [K]. 분모가 센서 분해능과 비슷해지면 역산이 불안정해진다. 복사나 치구 열흐름을 제거하지 않은 값은 대류계수라 부르지 않고 해당 장치의 유효계수 \(h_{\rm eff}\)라고 기록한다. 식은 뉴턴 경계조건의 역산과 에너지수지에서 유도한 제안이다. 물리 근거 https://ahtt.mit.edu/ ; 열유속 계측 사례 https://doi.org/10.1016/j.ijrefrig.2024.11.023 .

[제안] 기준 평판 또는 실제 기판과 동일한 쿠폰의 표면 열유속을 풍속·온도차·설치 방향별로 조사한다. 쿠폰 센서가 유동을 교란하거나 도막 자체 방사율을 바꿀 수 있으므로, 표면과 같은 상태를 유지할 수 있는지 별도 대조 실험이 필요하다. 센서가 붙은 바로 그 냉각곡선은 계수 식별용으로 분류하고 독립 검증용으로 중복 세지 않는다. 도막에 붙인 열유속 센서의 보편적 교란 오차 상한: **not found**.

## 2. (b) 지배식 — 이웃 분야의 축약 모델을 어떻게 이전할 것인가

### 2.1 에너지 보존과 임계값 관측

[확립] 이전 조사의 기본식을 유지하되, 경계를 명시하여 다음 식만 공통 계약으로 둔다.

$$
C(T)\frac{dT}{dt}=
-\sum_j A_j h_j(T-T_{a,j})
-\sum_j A_{r,j}\epsilon_j\sigma(T^4-T_{r,j}^4)
-\sum_l G_l(T-T_l)+P_{\rm int}.
$$

\(t\) [s], \(T\) [K], \(C\) [J/K], \(h\) [W/(m² K)], \(A,A_r\) [m²], \(G\) [W/K], \(P_{\rm int}\) [W], \(\epsilon\) 무차원, \(\sigma\) Stefan–Boltzmann 상수 [W/(m² K⁴)] (NIST https://physics.nist.gov/cgi-bin/cuu/Value?sigma ). 각 항 W. 복사는 절대온도를 사용하며 주변 복사온도와 공기온도가 같다고 가정하지 않는다. 발열·증발이 없다면 \(P_{\rm int}=0\); 존재한다면 별도 물리 모듈로 연결한다. 근거: https://ahtt.mit.edu/ .

일정 \(C,h,A,T_a\)와 순수 대류에서 \(\tau=C/(hA)\) [s], \(T(t)=T_a+(T_0-T_a)e^{-t/\tau}\), \(t_*=\tau\ln[(T_0-T_a)/(T_{\lim}-T_a)]\) [s], \(T_0>T_{\lim}>T_a\). 이 식을 단위시험 기준으로만 사용한다.

목표 관측은 평균이 아니라 관심 위치 집합 \(\mathcal H\)의 최대값이다.

$$
y(t)=\max_{j\in\mathcal H}T_j(t),\quad
t_*=\inf\{t\ge0:y(s)\le T_{\lim}\;\forall s\in[t,t+d]\}.
$$

\(d\) [s]는 공정이 정한 유지시간(0 가능). 실제 반출은 적어도 \(t_*+d\) 이후다. 모델이 미래 조건을 예상하더라도 이미 확보한 유지시간과 예측 유지시간을 혼동하지 않는다. 이는 고정된 시간 대신 온도 조건으로 제조를 재개하는 WAAM 연구에서 가져온 제어 설계이며, 정해진 보편 취급온도를 주장하지 않는다. https://doi.org/10.1007/s00170-026-19374-x ; https://www.iso.org/standard/43558.html .

### 2.2 2024 수치해석: 단순 Biot 수의 형상 의존 한계

[조건부/수학적 결과] K. Kaneko, C. Le Bris, A. T. Patera (2024), arXiv math.NA, “Error Estimators for the Small-Biot Lumped Approximation for the Conduction Dunking Problem”, https://arxiv.org/abs/2412.16357 ; 본문 https://arxiv.org/pdf/2412.16357 . 이번 조사에서 최종 동료평가 학술지 게재처: **not found**. 프리프린트로 구분한다.

연구는 초기 균온, 일정한 주변온도, 공간 및 시간에 대해 일정한 Robin 대류계수, 고정된 양의 등방성 물성(공간상 이질 가능)을 가진 비정상 전도 문제를 다룬다. 단일 Biot 수만으로 복잡한 형상의 평균온도 오차를 설명하는 것 대신 형상·물성 의존 감도 문제를 푼다. 기존 교재의 균질체 Bi<0.1이라는 경험적 판정과 구별된다.

논문의 무차원화에 맞추어 길이 척도 \(\ell\) [m], 무차원 영역 \(\Omega\), \(\kappa=k/k_{\rm ref}\), \(k_{\rm ref}=\inf k\) [W/(m K)], \(\sigma_c=\rho c_p/\overline{\rho c_p}\), \(\gamma=\ell A/V\), \(B=h\ell/k_{\rm ref}\), \(Bi_{\rm dunk}=B/\gamma=hV/(Ak_{\rm ref})\)를 둔다. \(A\) [m²]는 대류 표면적, \(V\) [m³]는 체적. 무차원 보조장 \(\xi\)는 논문 Eq. 19–22의 감도 문제:

$$
-\nabla\cdot(\kappa\nabla\xi)=|\Omega|^{-1/2}\gamma\sigma_c,\qquad
\kappa\partial_n\xi=-|\Omega|^{-1/2},\qquad
\int_\Omega\sigma_c\xi\,d\Omega=0,
$$

$$
\phi=\int_\Omega\kappa|\nabla\xi|^2\,d\Omega,\qquad
\beta=\phi Bi_{\rm dunk}.
$$

\(\xi,\phi,\beta\)와 위 좌표는 무차원이다. 용량 가중 평균 과잉온도를 초기 과잉온도로 나눈 \(\theta_{\rm avg}\)에 대한 1차·2차 근사(논문 Eq. 26–29를 물리 시간으로 다시 표기):

$$
\theta_1(t)=e^{-t/\tau},\quad
\theta_{2P}(t)=e^{-t/[\tau(1+\beta)]},\quad
\tau=C/(hA).
$$

1차 근사는 해당 가정하에서 실제 평균 냉각온도보다 낮거나 같다. 논문 Eq. 32–36은 작은 \(B\)에서 정규화된 평균 오차의 선도항 \(\beta/e+O(B^2)\), 그리고 보수적인 균일 오차 상한 \(\tfrac12\sqrt{\beta}\)를 다룬다. 후자는 선도항과 달리 작은 수에 대한 정확도 보장이 훨씬 느슨할 수 있다. 원문 https://arxiv.org/abs/2412.16357 .

| 형상(논문 Table 1, §5·§7) | 균질체의 \(\phi\) 또는 특성 | M130에 주는 의미 |
|---|---|---|
| 1D 대칭 구간 | 1/3 | 얇은 균일 평판 선별 후보 |
| 원판 | 1/2 | 원통 단면의 이상화; 유한 길이 실제 원통은 재계산 |
| 구 | 3/5 | 대칭 균질 구의 평균값 기준 |
| 가느다란 직각삼각형 | 폭비 \(W\to0\)일 때 약 \(2/(3W^2)\); 논문의 수치 예에 매우 큰 \(\phi\) | 형상이 복잡할수록 단순 V/A로 위험을 놓칠 수 있음 |

출처: https://arxiv.org/pdf/2412.16357 . 이 표는 수치해석 형상 값이지 코팅 물성 데이터가 아니다.

예시(본 연구의 산술 가정): 구에서 \(Bi_{\rm dunk}=0.02\), \(\phi=0.6\)이면 \(\beta=0.012\). 초기 과잉온도가 100 K라면 평균온도 오차의 선도항은 약 0.44 K이나 보수 상한은 약 5.48 K이다. 선도항을 확정 상한처럼 사용하지 않는다. 이는 위 논문 식에 대한 계산이지 실험값이 아니다.

해당 정리 가정이 모두 충족되고 \(\theta_{\lim}=(T_{\lim}-T_a)/(T_0-T_a)\), \(b=0.5\sqrt{\beta}\), \(\theta_{\lim}>b\)이면 평균온도 도달시간에 한해 다음 보수 구간을 유도할 수 있다.

$$
\tau\ln(1/\theta_{\lim})\le t_{\rm avg,*}\le
\tau\ln[1/(\theta_{\lim}-b)].
$$

하한은 \(\theta_1\le\theta_{\rm avg}\), 상한은 \(\theta_{\rm avg}\le\theta_1+b\)에서 유도한다. \(\theta_{\lim}\le b\)라면 이 상한은 유한한 정보를 주지 않는다. 출처(정리): https://arxiv.org/abs/2412.16357 ; 시간 구간은 본 보고서의 유도.

**이전 가능:** CAD 형상별로 오프라인 감도/전도 해석을 한번 수행하고, 평균온도 추정 오차에 관한 근거를 모델 레지스트리에 저장한다. **이전 불가:** 평균오차 상한으로 취급면의 국소 최고온도를 보장하거나, 시간가변 팬, 비선형 복사, 큰 유한 계면저항, 국소 가열/접촉 경계에 정리를 그대로 적용하는 것. 이러한 확장에 대한 동일 상한: **not found**. 복잡 형상에는 다영역 RC/전도 기준 모델로 승격한다.

### 2.3 전력전자·배터리의 다중 시상수 및 방향별 RC

[실무/실험] Bai, Feng, Li, Pan, Lu, Feng, Zhang (2023), Microelectronics Journal 135, 105742, 과도 열 측정을 이용한 Cauer 열망 보정 https://doi.org/10.1016/j.mejo.2023.105742 . 상세 원시 측정표 및 개별 계수 불확도는 이번 조사에서 확인하지 못했다. JEDEC JESD51-14의 단일 지배 열경로 조건에 대한 배경 https://ieeexplore.ieee.org/document/5767204/ ; 2024년 적용 범위 해설 https://www.electronics-cooling.com/2024/04/the-applicability-of-jesd51-14-for-the-determination-of-junction-to-case-thermal-resistance/ .

열계단 입력 \(P_0\) [W]에 대한 측정 열임피던스의 Foster 근사는

$$
Z_{\rm th}(t)=\Delta T(t)/P_0=
\sum_{i=1}^{r} R_i(1-e^{-t/(R_i C_i)}).
$$

\(Z_{\rm th},R_i\) [K/W], \(C_i\) [J/K], \(R_i C_i\) [s], \(r\)은 모드 수, \(\Delta T\) [K]. 동일 선형 시불변 경계에서 충분히 정상 상태에 도달한 뒤 전력을 차단하면 감소하는 지수들의 합으로 냉각을 표현할 수 있다. Foster 모드의 각 내부 상태를 실제 도막/기판 온도로 해석해서는 안 된다. Cauer 형태나 물리적 열망은 서로 연결된 열용량과 열전도 경로를 따로 식별하는 선택지이다. 근거: 위 전력전자 과도열 연구 및 열전도 교재 https://ahtt.mit.edu/ .

M130에 사용할 보존형 열망:

$$
C_i\dot T_i=\sum_{j\in N(i)}G_{ij}(T_j-T_i)+P_i-Q_{i,\rm ext},\qquad
G_{ij}=G_{ji}>0.
$$

\(G_{ij}\) [W/K]이며 층 중심의 거리가 \(L_i,L_j\) [m], 계면저항 \(R''_{\rm int}\) [m² K/W], 면적 \(A_{ij}\) [m²]이면

$$
G_{ij}=\frac{A_{ij}}{L_i/k_i+R''_{\rm int}+L_j/k_j}.
$$

내부 교환열의 합은 0이며, 이산화에서도 이 성질을 검사한다. 방향별 다른 \(G_{ij}\)는 면적·길이·방향별 열전도도에서 산출한다. 배터리의 이방성 열망 사례: Meng, Sun, Jiang, Huang, Yu (2024), World Electric Vehicle Journal 15, 270, 여러 표면을 갖는 이방성 등가 열회로 https://doi.org/10.3390/wevj15060270 (초록 및 서지 확인; 전체 수치표 접근 제한). Kumar, Akula, Balaji (2024), Applied Thermal Engineering 236, 121752, 직교이방·온도 의존 열물성과 발생열의 역추정 https://doi.org/10.1016/j.applthermaleng.2023.121752 (초록 수준). Shi et al. (2024), eTransportation 20, 100321, 배터리 열물성·열발생 계측 리뷰 https://doi.org/10.1016/j.etran.2024.100321 .

[제안] 모델 선택 순서:
1. 1상태 보존 모델.
2. 적합한 이상 경계에서 형상 보정 1상태 평균 모델을 검토하되 국소 관측과 분리.
3. 기판–도막–치구 또는 면별 2~수 개의 Cauer 노드. 노드 수는 독립 센서와 식별 가능한 시상수에 맞춤.
4. 두께 전도 또는 2D/3D 기준 해석으로 승격, 저차 모델의 출력 오차를 평가.

고정 개수의 열노드를 모든 형상에 강제하는 근거: **not found**. 셀에서 보정한 저항/열용량/열발생 값을 금속 또는 도막에 이식할 수 있다는 근거: **not found**.

### 2.4 두께 구배의 기준 방정식과 시간 이산화

[확립] 층별 전도 기준 모델은

$$
\rho_i c_{p,i}\frac{\partial T_i}{\partial t}=
\frac{\partial}{\partial x}\left(k_i\frac{\partial T_i}{\partial x}\right)+\dot q_i''',
\quad
-k\partial_nT=h(T_{\rm surf}-T_a)+\epsilon\sigma(T_{\rm surf}^4-T_r^4).
$$

\(x\) [m], \(\rho\) [kg/m³], \(c_p\) [J/(kg K)], \(k\) [W/(m K)], \(\dot q'''\) [W/m³]. 외법선 방향을 외향으로 하고 계면 열유속을 연속으로 유지한다. 온도 의존 cp·반응이 중요하면 엔탈피 상태를 사용한다. https://ahtt.mit.edu/ .

상수 계수로 선형화한 RC에서 온도 상태벡터 \(x\) [K], 경계 입력벡터 \(u\), \(F\) [1/s], \(B_u\) (입력의 단위에 따라 열상태 변화율로 변환), \(\dot x=Fx+B_u u\)이면, 입력이 물리 스텝 \(\Delta\) [s] 동안 일정할 때

$$
x_{n+1}=\exp(F\Delta)x_n+
\left(\int_0^\Delta\exp(Fs)B_u\,ds\right)u_n.
$$

이는 선형 미분방정식의 직접 적분이다. 온도 의존 복사·물성이 크면 고정 \(F\)를 사용하지 말고 비선형 적분과 스텝 축소 검증을 수행한다. 예제 구성요소 https://doc.modelica.org/Modelica%204.0.0/Resources/helpOM/Modelica.Thermal.HeatTransfer.Components.html ; 근거인 저차 열망 연구 https://doi.org/10.1016/j.mejo.2023.105742 . 이 수식은 공통 엔진의 이미 존재하는 상태 복원 기능에 적용할 설계안이지 해당 코드가 구현되어 있다는 주장이 아니다.

### 2.5 통계·제어의 식별성: 좋은 적합도와 독립 물리계수는 다르다

[확립/수학적 유도] 한 개의 순수 대류 냉각곡선에서 추정 가능한 것은 우선 \(hA/C\) [1/s]이다. \(C\to aC,\ hA\to a hA\) (\(a>0\), 무차원)로 바꾸어도 동일 곡선을 얻는다. 선형화 복사와 대류가 같은 외부 온도에 연결되면 양자의 합만 보이는 경우도 있다. 따라서 독립 열용량 및 열유속 자료 없이 모든 물성을 자유롭게 적합하는 것은 권장하지 않는다. 식의 근거 https://ahtt.mit.edu/ ; 독립 계측의 사례 https://doi.org/10.1016/j.ijrefrig.2024.11.023 .

[제안] 파라미터 벡터 \(p\), 측정 \(y_k\), 모델 \(\hat y_k(p)\), 표준불확도 \(u_k\)를 놓고

$$
J(p)=\sum_{k=1}^N[(y_k-\hat y_k(p))/u_k]^2,\qquad
S_{ki}=\partial\hat y_k/\partial p_i,\qquad
\mathcal I=S^T W S,\quad W_{kk}=1/u_k^2.
$$

\(J\) 무차원, \(N\)은 유효 센서-시간 쌍 수. \(\mathcal I\)는 국소 식별성 진단용이다. 파라미터 단위가 다르면 사전에 무차원화하여 조건수를 비교한다. 열유속·서로 다른 방향의 표면·내부센서·팬 단계·치구 분리 조건으로 감도행렬을 개선한다. 시간상 상관된 측정은 독립으로 가정한 대각 \(W\) 대신 공분산 모형을 고려한다. 실제 WAAM 계수 식별과 Hessian 기반 불확도 평가: Tröger et al. (온라인 2024, 권호 2025), Progress in Additive Manufacturing 10, 1–14, Eq. 31–37 https://doi.org/10.1007/s40964-024-00597-x . 위 수식의 M130 적용은 제안이며 해당 논문의 모든 데이터 처리와 동일하다는 뜻은 아니다.

센서 지연을 별도 상태로 표현할 수 있다.

$$
\tau_{\rm sens}\dot y=T_{\rm local}-y.
$$

\(\tau_{\rm sens}\) [s]는 독립 응답 시험에서 얻은 센서 시상수, \(y\) [K]는 실제 비교 관측이다. 공정의 열 시상수와 센서 시상수를 같은 냉각 곡선에서 무제약으로 함께 추정하지 않는다. 계측 기준 https://store.astm.org/e0220-25.html ; 과도 열 측정 사례 https://doi.org/10.1016/j.mejo.2023.105742 . 특정 코팅에 대한 센서 지연 및 부착 보정값: **not found**.

## 3. (c) 문헌 계수와 운전 영역 — 숫자는 조건과 함께만 사용

| 문헌/산업 | 공개 수치 및 계측 조건 | M130 이전 가능/불가 |
|---|---|---|
| Hoffmann et al. (2025), International Journal of Refrigeration 170, 60–69, Table 2, §3.3 | 사과 대형 적재, 냉장실 1±0.5°C, 9일, 첫날 이후 RH>90%. 상부 적재 위치별 유효 h의 한 그룹은 2.7–5.9 W/(m² K), 문 쪽은 5.0–7.0 W/(m² K). 국소 풍속 범위 각각 0.010–0.050, 0.019–0.057 m/s. 열유속 및 표면/공기온도를 함께 측정. | 약한 유동에서도 배치 위치가 중요함을 이전. 과실 곡률·수분·적재·자연대류가 다른 도장품에 h 범위를 그대로 넣지 않음. https://doi.org/10.1016/j.ijrefrig.2024.11.023 |
| Hoffmann et al. (2025), Thermal Science and Engineering Progress 59, 103257 | 대형 사과 적재 조건에서 보고된 h 2.1–7.9 W/(m² K). 팬 유동을 더 증가시킬 때 약 2 m/s 이후 냉각 개선의 한계가 나타난 해당 연구 결과. 이는 모든 국소 지점의 풍속이 2 m/s라는 뜻이 아니다. 데이터 요청 제공. | 팬 운전과 실제 적재 내부 풍속의 분리 및 한계효용 시험은 이전. 2 m/s를 금속 팬 냉각 최적값으로 이전 불가. https://doi.org/10.1016/j.tsep.2025.103257 |
| Hussain, Kamal, Alam, Hafiz, Ahmad (2021), Measurement: Food 3, 100006 | 오렌지 강제냉각 연구, 풍속 0.5, 1, 2, 2.5, 3 m/s 조건의 비교 및 해당 조건의 약 2 m/s 전후 변화. 실험/계산의 세부 교정 불확도는 이번 조사에서 not found. | 유량-체류시간 스윕의 방법만 이전. 작물의 최적 유속이나 계수는 이식하지 않음. https://doi.org/10.1016/j.meafoo.2021.100006 |
| Tröger, Hartmann, Treutler, Potschka, Wesling (온라인 2024, 2025), Progress in Additive Manufacturing 10, 1–14, §4.2 | 금속 적층 열모델의 바닥 접촉 경계에 100 W/(m² K)를 설정, 주변 23.5°C, 계산 시간 간격 0.4 s. 2개 열전대, 219 시각에 총 438개 관측으로 온도 의존 경계를 보정. | 100은 설정된 접촉 경계 대리계수이지 직접 측정한 공기 대류 h가 아니다. 계수 추정/신뢰구간 절차와 관측점 선택만 이전. https://doi.org/10.1007/s40964-024-00597-x |
| Weber et al. (2025), Data in Brief 61, 111743, Table 2·5 | 공기-충전층 열저장 실험에서 냉각 표준 체적유량 15 또는 38 Nm³/h, 가열/냉각 온도영역 약 300–773 K; 장치별 유량계 사양/온도 센서가 공개됨. 이는 국소 속도나 직접 h 범위가 아니다. | 다점 온도 및 경계 데이터 기반의 추정법은 이전. 압력·기준상태·유로 단면 없이는 Nm³/h를 m/s로 바꾸지 않음. https://elib.dlr.de/216089/1/1-s2.0-S2352340925004706-main.pdf |
| Meng et al. (2024), World Electric Vehicle Journal 15, 270 | 다표면 방향별 이방성 등가 회로 모델. 이 연구에서 도장 부품의 h, k 또는 도막 계면저항에 적용할 수 있는 독립 측정 범위: not found. | 방향별 열경로만 이전. https://doi.org/10.3390/wevj15060270 |

위 계수들은 서로 다른 관측 정의, 형상 및 환경에서 얻은 결과이다. 통합해 하나의 공장 공랭 h의 분포를 만들지 않는다. 범위에 들었다는 이유만으로 모델이 유효하다는 판정도 금지한다. 같은 연구진의 두 사과 연구는 독립 복제 증거 두 건으로 과대계상하지 않는다.

### 3.1 한계효용과 공정 제어: 계수 범위 대신 열경로를 비교

Hoffmann et al.의 사과 연구는 내부 전도 보정을 포함한 축약 식(Eq. 8)을 사용한다.

$$
m c_p\dot T_p=\frac{A(T_a-T_p)}{1/h+R/(4\lambda)}.
$$

\(m\) [kg], \(c_p\) [J/(kg K)], \(A\) [m²], \(h\) [W/(m² K)], 과실 반지름 \(R\) [m], 열전도율 \(\lambda\) [W/(m K)]. \(R/(4\lambda)\) [m² K/W]는 그 모델의 내부 저항항이다. 논문의 적용 조건은 과실 모델에 한정되므로 Bi의 정의 및 내부 저항 계수를 다른 형상에 이식하지 않는다. 근거: https://doi.org/10.1016/j.ijrefrig.2024.11.023 .

M130의 일반적인 직렬 열저항 모형(본 보고서 유도)에서 내부 열저항 \(R_{\rm int}\) [K/W]를 일정하다고 가정하고 동일한 면적·열용량·온도차의 준정상 근사를 쓰면

$$
t_*\approx C(R_{\rm int}+1/(hA))
\ln\frac{T_0-T_a}{T_{\lim}-T_a},\qquad
\frac{\partial\ln t_*}{\partial\ln h}=-\frac{1}{1+hA R_{\rm int}}.
$$

좌변 탄력성은 무차원이다. 내부 열저항이 커지면 h를 증가시켜도 시간 단축의 비율이 낮아진다. 이는 특정 직렬 열망의 수학적 결과이며 팬의 실제 전력-풍속 관계나 국소 온도 균일성의 보장이 아니다. 물리 근거 https://ahtt.mit.edu/ ; 인접 산업의 실험 근거 https://doi.org/10.1016/j.tsep.2025.103257 .

### 3.2 공간 편차: 적재 평균은 반출 가능의 증거가 아니다

[실험] Hoffmann et al. (2025)의 Table 2에서 한 그룹 상부 위치의 7/8 냉각시간은 0.34~1.90일, 그룹 평균은 1.21일이다. 가장 늦은 위치는 해당 평균의 약 1.57배(본 보고서 산술 계산)이다. 논문의 7/8 냉각은 초기 과잉온도 대비 1/8까지 감소하는 기준으로, 절대 취급 온도와 같지 않다. 공기온도 변화가 포함된 정규화 정의는 논문 Eq. 1–2 참조. https://doi.org/10.1016/j.ijrefrig.2024.11.023 .

따라서 배치 냉각에서는 랙의 평균 풍속 또는 평균온도만으로 가장 늦은 부품까지 반출시키지 않는다. 서로 다른 부품 ID와 랙 위치를 상태에 보존하고, 해당 작업의 반출 조건에 맞춰 최대값 또는 지정 위치를 판정한다. 균일화를 위한 풍향 반전 연구도 있다: Kumar, Kumar, Subudhi (2023), Journal of Food Engineering, 111684, https://doi.org/10.1016/j.jfoodeng.2023.111684 (초록 수준; 장치별 정량 효과와 독립 검증 불확도 not found). 풍향 반전을 곧바로 성능 개선으로 확정하지 말고 M130의 별도 레버 후보로 시험한다.

### 3.3 운영 중 유효범위 판정

| 범위 밖의 신호 | 이유 | 대응 |
|---|---|---|
| 평균온도 예측은 맞지만 취급면/내부와 차이가 큼 | 평균에 대한 작은 Bi 근사는 국부 오차를 보장하지 않음. | 지정 위치를 포함한 열망/전도 모델. https://arxiv.org/abs/2412.16357 |
| 새로운 랙, 적재수, 바람 방향 | 열유속 분포가 달라질 수 있음. | 적재 위치별 계수 식별과 OOD 플래그. https://doi.org/10.1016/j.ijrefrig.2024.11.023 |
| 냉각기 고온 배경, 센서 범위 초과 | 복사 측정·보정 범위 위반. WAAM의 고온 관측 제한 사례. | 센서 유효 범위 기록, 관측 불명 상태. https://doi.org/10.1007/s00170-026-19374-x |
| 배터리 충방전 또는 경화 반응 지속 | 수동 냉각의 에너지 항이 불충분함. | 독립 발생열/반응 모듈. https://doi.org/10.1016/j.applthermaleng.2023.121752 ; https://ahtt.mit.edu/ |
| 새 도막 재질·두께·계면에 대한 cp·k 미측정 | 같은 온도곡선이 서로 다른 물성을 숨길 수 있음. | 별도 쿠폰 측정 후 모델 승격/검증. https://store.astm.org/e1269-24.html ; https://store.astm.org/standards/e1461 |
| 냉각수/침지/비등 | 공랭 경계와 물리·매체가 달라짐. | 별도 공정 프로파일. 배터리 침지 실험 데이터 사례 https://data.mendeley.com/datasets/2nf557wdyk/1 |

범용 공업용 경화 도막의 독립 측정 h·k·계면저항·방사율이 함께 제공되는 2021–2026 공랭 계수집: **not found**. 따라서 이 보고서는 새 소재의 기본 물성 범위를 임의로 채우지 않는다.

## 4. (d) 공개 온도 이력과 데이터 위치: 무엇을 검증할 수 있는가

### D-A. 열저장 실험 — 원시 파일과 계측 사양이 함께 있는 공개 자료

[실험/공개 데이터] Weber, Schürg, Roeder, Grobbel, Neises-von Puttkamer, Sattler (2025), Data in Brief 61, 111743. 공개 논문 https://elib.dlr.de/216089/1/1-s2.0-S2352340925004706-main.pdf ; 데이터 버전 2 https://data.mendeley.com/datasets/3pp86gdvh4/2 ; 영구 DOI https://doi.org/10.17632/3pp86gdvh4.2 .

고체 충전층과 공기의 열저장/냉각을 위한 9개 운전, 열전대와 열화상·주변조건·유량 등 계측이 제공된다. 냉각 대상은 실제 도막 부품이 아니며 층 안의 공기/고체 상태 및 여러 열경로를 구별해야 한다. 원문 Table 1–3 및 5에 파일 설명, 실험 조건, 반복운전, 계측기 사양을 확인할 수 있다.

| 데이터 위치 | 관측 및 용도 |
|---|---|
| 0_GeneralInformation/StartingTimes.xlsx | 운전 시작·단계 시각 정렬 |
| 0_GeneralInformation/EmissivityMeasurement.xlsx | 방사율 측정 기록 |
| 0_GeneralInformation/Overview_MeasurementDevices.xlsx | 계측기 사양 |
| 각 운전 폴더 MeasurementData.CSV | 온도 °C, 유량 Nm³/h, 압력 mbar 및 제어 신호. 정확한 채널/단위는 매니페스트와 원파일 확인 필요. |
| 각 운전 폴더 EnvironmentData.CSV | 주변 조건 |
| 각 운전 폴더 Average_PackedBed_SurfaceTemp.asc 및 irdata*.irb | 열화상 요약(평균/최소/최대) 및 카메라 원형식 파일 |
| 10_AllPlots 및 논문 Fig. 3–7 | 열전대와 공기 온도 이력 확인 |
| 논문 Fig. 8–10 | 열화상 위치별 분포 및 비교 |

전체 출처: https://doi.org/10.17632/3pp86gdvh4.2 ; https://elib.dlr.de/216089/1/1-s2.0-S2352340925004706-main.pdf . 위 파일들은 데이터 설명서의 명시 위치이다. 이 채팅에서 파일 내부의 실제 측정 행을 내려받아 계산하지는 않았다.

계측의 수치적 조건(원문 Table 5): N형 열전대 기반 계측 체인의 공개 정확도 사양은 323–523 K 영역 ±4.57 K, 573–823 K 영역 ±2.28 K. 주변온도 계측은 233–398 K 영역 ±0.1 K. 유량 계측 공개 범위 0.3–148 m³/h 및 정확도 항 ±1.5% reading, ±0.3% full scale. 방사율 측정에는 423–750 K에서 ±0.5 K의 K형 온도 계측이 설명되며 표면 열화상은 평균 방사율 0.965를 사용한다. 이는 장치 명시 정확도이지 모두 동일 신뢰수준의 확장불확도라는 뜻은 아니다. 열화상 절대온도의 전체 합성불확도(방사율과 반사 포함): **not found**. 구간 사이 사양을 임의로 보간하지 않는다. 출처 https://elib.dlr.de/216089/1/1-s2.0-S2352340925004706-main.pdf .

가치: 원시 데이터의 공개, 반복시험·교정 사양·공간 온도 관측·교란 조건이 한 연구에 존재한다. 한계: 열저장 충전층은 대류가 결합된 별도 공정이다. 공장 코팅 부품의 직접 검증은 불가능하며, 공통 엔진의 경계 입력 처리·다중 노드·재현·검증 프로토콜을 확인하는 부분 벤치마크로만 사용한다.

### D-B. 사과 냉각 — 공간 편차 및 열유속, 수치표와 온도곡선

Hoffmann et al. (2025), International Journal of Refrigeration 170, 60–69. 원문 https://potsdam-summer-school.org/wp-content/uploads/2025/06/Hoffmann-et-al-2025-Heat-transfer-in-large-bins-during-the-apples-cool-down-process.pdf ; DOI https://doi.org/10.1016/j.ijrefrig.2024.11.023 .

- Fig. 3(a–c): 정규화 냉각 곡선과 계산 비교. Table 2: 각 적재 위치의 h 및 7/8 냉각시간. Fig. 4: 온도/열유속과 제상 영향. Fig. 6: 공간별 풍속.
- 0–25°C 범위의 온도 센서 교정, 과실 근접 IR 계측과 Peltier 열유속 센서 교정을 실험 방법에서 설명한다. 개별 사과의 절대 온도 및 열유속에 대한 완전한 불확도 예산: **not found**. 이 센서는 열전대가 아니라 교정된 온도 센서(필름 서미스터 포함)와 IR이다.
- 논문은 모델과 온도 관측 간 차이가 0.9°C 미만인 결과를 보고하지만 이를 모든 지점의 독립 held-out RMSE나 센서 정확도로 읽지 않는다. 공개된 전체 원시 냉각 시계열 CSV: **not found**. 후속 논문 데이터는 요청 기반 제공. https://doi.org/10.1016/j.tsep.2025.103257 .

M130 가치: 적재 내부 느린 위치와 열유속을 계측한 방법, 다점 비교. 수분·과실 호흡·형상 및 냉장 경계로 인해 수치를 그대로 이식하지 않는다.

### D-C. WAAM — 냉각 구간의 열전대 데이터와 공정 전환

Tröger et al. (온라인 2024, 2025), Progress in Additive Manufacturing 10, 1–14. https://doi.org/10.1007/s40964-024-00597-x . Fig. 5의 열전대 이력/모델 비교, Table 2의 추정 및 불확도, Eq. 31–37의 계수 식별을 참고할 수 있다. 2개 열전대·219 시각은 계수 보정에 사용한 데이터이므로 동일 곡선에 대한 적합을 독립 검증으로 세지 않는다. TC 교정 이력 전체 및 공개 원시 CSV: **not found**.

Bernhardt, Saldaña, Fu (2026), International Journal of Advanced Manufacturing Technology, 2026-10-20, https://doi.org/10.1007/s00170-026-19374-x . Fig. 3의 층별 온도 프로파일, Fig. 4의 냉각/대기 시간 비교를 참고한다. 고정 대기 10–120 s와 목표온도 150–500°C를 비교한 특정 단일벽 실험이며 IR 최대온도를 보고 작업자가 재개한 조건이다. 짧은 대기의 일부 온도는 센서의 약 550°C 측정 상한을 넘는다. 범위 초과값을 정확한 온도 실측으로 읽지 않는다. 이 연구의 IR 절대온도 합성불확도 및 공개 원시 파일: **not found**(데이터 요청 제공).

### D-D. NIST AM Bench 2022 — 공개 입력/출력 분리의 모범

[공개 벤치마크] NIST AM Bench 2022, AMB2022-01, https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; 데이터 링크 안내 https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance .

| 자료 | 위치와 내용 |
|---|---|
| 공정 및 열전대 입력 | https://doi.org/10.18434/mds2-2607 ; Thermocouples 디렉터리 및 빌드별 시계열. 플레이트 아래의 K형 TC 및 챔버 관측을 구분. |
| 적외선 출력 | https://doi.org/10.18434/mds2-2715 ; staring thermography 및 처리 스크립트. |
| 과제 정의 | https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; 공정 입력과 예측해야 할 열 관측량 구분. |

고온 냉각률을 정의할 때 두 온도 교차 시각을 사용하는 발상은 M130의 도달시간 관측에 유용하다. 예를 들어 높은 온도 1260°C에서 낮은 1150°C까지 단조 냉각 구간의 양의 평균 냉각률은 \(110/(t_{1150}-t_{1260})\) [K/s]이며 분모는 초 단위 시간차이다(본 보고서의 부호 정의). AM Bench의 열화상 자료는 방사율 가정 0.5를 사용한 부분이 있으므로 교정된 M130 절대 표면온도의 증거가 아니다. 관련 전체 절대 IR 불확도: **not found**. 가열원이 움직이며 상변화가 있는 금속 적층의 측정은 단순 코팅 공랭의 직접 검증이 아니다. 데이터 공개 방식과 예측 대상 명시만 이전한다.

### D-E. 배터리 열관리 — 데이터는 있으나 발열/매체가 다름

Solai, Guadagnini, Beaugendre, Daccord, Congedo (2021), 공개 배터리 침지 열관리 데이터, Mendeley Data v1 https://data.mendeley.com/datasets/2nf557wdyk/1 . 셀 8개, 두 운전 사이클의 온도·질량유량·전압·전류를 제공하는 자료이며 README.txt 및 ExpSetup_legend.pdf가 설명 위치이다. 전체 온도 계측 불확도 및 공랭 코팅과 동일한 경계조건: **not found**. 배터리 활성 발열과 액체 침지가 포함되므로, 모델 입력/발열 항 분리의 사례이지 공랭 h의 근거가 아니다.

### 4.1 데이터 채택 판정

| 자료 | 원시 파일 공개 | 온도/시간 관측 위치 | 불확도 | M130 직접 검증 |
|---|---|---|---|---|
| D-A | 공개 저장소 v2 | CSV, TC, IR, Fig. 3–10 | 계측 정확도 사양 있음, 완전한 IR 예산 not found | 아니오: 공통 엔진 부분 검증 |
| D-B | 전체 CSV not found | Fig. 3, Table 2 | 교정 방법 있음, 수치 예산 not found | 아니오: 공간/열유속 방법 |
| D-C | not found | 두 연구의 Fig. 3–5 | TC/IR 전체 예산 not found | 아니오: 제어·식별 방법 |
| D-D | 공개 저장소 | 빌드별 TC, IR | 절대 IR 전체 예산 not found | 아니오: 공개 과제 설계 |
| D-E | 공개 저장소 | 배터리 이력 파일 | 전체 계측 예산 not found | 아니오: 별도 발열/액체 냉각 |

출처는 위 각 D-A~E의 URL과 동일하다. 결론: **직접 대응되는 경화 도장 부품에 대해 질량·비열·도막 두께·풍속·초기장·모든 관심면 온도 이력·교정 불확도·독립 계수 자료를 동시에 제공하는 추가 공개 데이터셋은 not found.** 기존 일반 조사의 도장판 자료를 다시 발견한 것으로 세지 않는다.

## 5. (e) Held-out 검증 계약 — 실측을 보기 전에 정하는 절차

두 가지를 구분한다. 첫째, 이미 공개된 이웃 분야의 원시 데이터로 공통 엔진을 부분 검증한다. 둘째, 실제 도막·기판 조합의 신규 실험을 별도 독립 검증한다. 전자는 엄격한 비공개 블라인드 시험이 아니며 후자의 대체물이 아니다.

### 5.1 공개 데이터의 반복 운전 분리: 열저장 D-A

Weber et al. (2025), Table 2는 저유량·고유량 및 유동을 교란한 조건을 나누어 제시한다. 예를 들어 고유량 일반 반복 운전 #6, #7, #8은 각각 약 82, 86, 82분 가열 후 38 Nm³/h 냉각 조건이며 #9는 D50 교란판을 포함한 고유량 조건이다. 출처 https://elib.dlr.de/216089/1/1-s2.0-S2352340925004706-main.pdf ; 자료 https://doi.org/10.17632/3pp86gdvh4.2 .

[제안] #6, #7을 파라미터 식별/수치 검증용, #8을 고정 조건의 held-out, #9를 미검증 형상에 가까운 OOD 시험으로 분리한다. 원문에 공개된 운전 설계 및 설명은 확인했지만 #8의 원시 측정 출력에 대한 예측 적합은 하지 않았다. 엄격한 제3자 블라인드를 위해서는 독립 평가자가 출력 파일을 관리해야 한다.

| 시험 계약 | 미리 고정할 값 |
|---|---|
| 입력 이력 | 해당 실험의 측정된 냉각 유량 시계열, 냉각 공기 유입온도, 주변온도 및 초기 열상태. 38 Nm³/h는 명목 조건이며 원파일 시간열을 우선. |
| 모델 | 공기·고체/충전층 구역별 보존 RC 또는 분포모델. TC가 측정한 물리 영역 및 깊이를 매니페스트에서 확인. 측정된 공기 온도를 고체온도로 간주하지 않음. |
| 금지된 입력 | 검증용 TC 출력의 냉각 중 시계열, IR 출력 및 출력에서 역산한 계수. 초기 한 시점의 측정 상태는 허용 입력으로 동결. |
| 관측 | 사전에 선택한 TC 층/위치의 온도 이력, 지정된 센서 그룹이 423.15 K 이하로 300 s 유지되기 시작하는 시각(예시 기준, 실험 규격 아님). |
| 오차 | 온도 잔차 K, 시간 잔차 s, 조기 예측 방향, 에너지수지 및 수치 적분 수렴. |
| 허용오차 | 예시 검토값: 지정 센서 이력의 RMSE 10 K, 도달시간 절대오차 600 s. 이 값은 산업 허용기준이 아니고 공개 장치의 계측 사양 및 검증 목적에 맞춰 사전 승인해야 할 제안. |

이 예시의 423.15 K, 300 s, 10 K, 600 s는 문헌의 실증 결과가 아니라 입력·출력·허용오차를 사전에 분리하기 위해 고른 값이다. 특히 TC ±4.57 K 사양을 정규분포 표준불확도 4.57 K라고 가정하지 않는다. 냉각 기울기가 가정상 0.02 K/s라면 온도 편차 4.57 K는 일차적으로 약 229 s의 교차시각 편차에 해당한다. 실제 기울기·불확도는 검증 출력을 보기 전 #6/#7에서 평가한다. 근거: 위 장치 사양 및 NIST TN1297 불확도 전파 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

현재 상태: split 계획은 구체화했으나 원시 파일을 실제 내려받아 파싱하고 모델을 실행한 결과는 **not found**. held-out 성능 통과를 주장하지 않는다.

### 5.2 M130 직접 신규 실험: 적재와 풍향의 변화

[제안] 기존 일반 조사에서 제안한 단일 평판 변동풍속 시험을 확장한다. 아래 수치는 실제 사용자 공정의 물성 또는 안전 기준이 제공되지 않은 상태에서 정한 시험 설계값이다. 실제 채택 전에 재료 규격·설비 허용 범위·계측기 분해능에 맞춰 승인한다.

| 계약 항목 | 시험 설계 |
|---|---|
| 보정 로트 A | 실제 기판 및 경화 도막의 별도 쿠폰으로 cp, k, 질량, 두께, 방사율 측정. 양쪽 풍향과 랙의 지정 위치에서 정상 열유속 시험, 독립 공랭 반복 운전. |
| 동일 분포 held-out B | 새로운 작업물 로트의 동일 규격, 동일 랙 적재·풍향 변경 프로그램; 출력 보관 담당자가 냉각곡선 비공개. 모델/물성/계수/코드 해시 동결 후 실행. |
| OOD C | A/B와 다른 도막 두께 또는 막힌 랙 위치. B와 섞어 성능 평균을 좋게 하지 않으며 검증 범위 밖 판정이 작동하는지 확인. |
| 예시 경계 이력 | 시작 명목 120°C, 실내 명목 25°C. 0–90 s: 풍향 +, 1.0 m/s; 90–180 s: 풍향 −, 1.0 m/s; 180 s 이후: 풍향 −, 2.0 m/s. 실제 부품 위치별 \(T_a,T_r,u\) 시계열 및 팬 전력을 입력. 명목값만으로 예측하지 않는다. |
| 센서 및 위치 | 교정 TC(기판 내부/뒤쪽, 앞쪽 취급면 및 풍하측)와 표면 IR 교차 확인. 관측 위치, 방사율, 반사온도, 부착 응답, 시간 동기화 기록. |
| 종료 | 예시 시험 한계 55°C, 지정된 모든 취급면/필요 내부 온도가 20 s 동안 기준 이하. 미도달 시 종료 horizon 기록. 55°C는 안전 승인값이 아님. |
| 측정 주기 | 예시 1 s 이하, 풍향 변경·급격한 기울기 구간은 계측 및 모델 수치오차 예산에 맞게 조정. |
| 입력/출력 | inputs.csv, materials.json, sensors.json, calibration.json, model-manifest.json, withheld_temperatures.csv 분리. |

설계 근거: 공간 편차·열유속 측정 https://doi.org/10.1016/j.ijrefrig.2024.11.023 ; 풍향 반전의 별도 연구 https://doi.org/10.1016/j.jfoodeng.2023.111684 ; 내부/외부 열측정 https://doi.org/10.1016/j.applthermaleng.2021.116746 ; 공개 벤치마크 https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; V&V https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

### 5.3 오차·불확도·許容差 결정의 사전 계약

온도 잔차 \(e_{j,k}=\hat T_{j,k}-T_{j,k}\) [K]. \(N\)은 사전에 정한 관측 위치와 시각에 대한 유효 관측 쌍의 수이다.

$$
RMSE_T=\sqrt{\frac1N\sum_{j,k}e_{j,k}^2}\ [K],\qquad
E_{\max}=\max_{j,k}|e_{j,k}|\ [K].
$$

같은 부품의 시간점이 다수라는 이유로 독립 실험의 수를 부풀리지 않는다. 작업물/로트별 값과 각 위치의 최대값을 함께 공개한다. 시간 오차 \(e_t=\hat t_*-t_{*,\rm obs}\) [s]이며 음수는 조기 반출 가능성이다. 평균 시간오차로 음·양 방향을 상쇄하지 않는다.

온도 교차 전후 두 관측시각 \(t_k,t_{k+1}\)의 동일 관측이 단조 감소한다면

$$
t_{\rm cross}=t_k+(t_{k+1}-t_k)
\frac{T_k-T_{\lim}}{T_k-T_{k+1}}.
$$

분모는 K, 비율 무차원. 복수 위치 및 유지 조건은 각 시계열에서 함께 평가한다. 구간 내 재가열·결측·분모 0이 있으면 교차 불확정. 도달 전 관측 종료는 우측 검열로 남겨두고 임의로 horizon을 참값으로 치환하지 않는다. 위 식은 평가 계약의 정의 및 선형 보간이다. 검증 근거 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

일차 불확도 전파의 예:

$$
u_t^2\simeq u_{\rm clock}^2+u_{\rm interp}^2+
\left(\frac{u_T}{|\dot T|_{\rm cross}}\right)^2,\qquad
u_{\rm val}^2=u_{\rm meas}^2+u_{\rm input}^2+u_{\rm num}^2
$$

독립 성분 가정이며 상관이 있는 경우 공분산을 포함한다. \(u_T\) [K], \(\dot T\) [K/s], \(u_t\) [s]; 두 번째 식의 각 성분은 비교 관측량과 같은 단위를 가진다. NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty . 기울기가 거의 0이면 시간에 대한 선형 불확도 전파가 부적절해질 수 있으므로 전체 온도구간과 관측가능성을 재평가한다.

허용차를 고르는 순서(제안):
1. 의도한 용도(스케줄링인지 실제 반출 판단인지)를 승인한다.
2. 설비 사이클·버퍼에서 허용할 최대 지연 \(\delta_{\rm late}\) [s], 조기 반출 허용오차 \(\delta_{\rm early}\) [s], 온도 오차 \(\delta_T\) [K]를 독립적인 품질/위험 근거로 정한다.
3. 센서·입력·수치오차 예산을 각각 할당하고 보정 시험 A만으로 측정 능력을 평가한다. 측정 능력이 허용차보다 나쁘면 검증 보류 및 계측 개선.
4. 결과를 보기 전에 예를 들어 \(e_t+U_{\rm val,t}\le\delta_{\rm late}\), \(-e_t+U_{\rm val,t}\le\delta_{\rm early}\)라는 비대칭 보수 계약을 고정하고 \(RMSE_T,E_{\max}\) 한계도 각각 확정한다.
5. 모든 예측 해시를 봉인하고 B의 실측을 공개하여 판정한다. 변경 시 신규 holdout 사용.

\(U_{\rm val,t}\) [s]는 정의된 포함인자의 확장불확도이며 적용 계약은 사용자 선택이다. 단순 RMSE나 유의성 검정으로 안전을 보장하지 않는다. 실제 M130의 승인된 \(\delta_{\rm early},\delta_{\rm late},\delta_T\): **not found**. ISO 13732-1 https://www.iso.org/standard/43558.html ; ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

## 6. 2024–2026 최신 통계 및 제어 접근의 적용

### 6.1 통계/ML: 예측 오차의 단측 구간을 이용하되 보장 범위를 명시

[확립된 방법/조건부 적용] split conformal prediction은 정해진 점수와 교환가능성을 전제로 새로운 관측의 주변적(marginal) 포함률을 제어하는 접근이다. Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, “Conformal Risk Control”, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; Angelopoulos, Barber, Bates (2024), “Theoretical Foundations of Conformal Prediction”, https://arxiv.org/abs/2411.11824 . 아래 식은 보다 단순한 단측 split-conformal 점수의 M130 적용이며 Conformal Risk Control 논문의 모든 알고리즘을 구현한 것이 아니다.

독립된 교정 운전 \(i=1,\ldots,n\)에 대해 \(s_i=t_{*,i}^{\rm obs}-\hat t_{*,i}\) [s]를 둔다(양수가 조기 예측). 정렬한 \(s_{(1)}\le\cdots\le s_{(n)}\), \(k_q=\lceil(n+1)(1-\alpha)\rceil\). \(k_q>n\)이면 유한한 보정 한계를 만들지 않는다.

$$
U_t(x)=\hat t_*(x)+\max(0,s_{(k_q)}).
$$

\(U_t\) [s], \(\alpha\in(0,1)\)는 사용자가 정한 미포함률. 독립 학습 모델에 대한 교환가능한 교정 운전과 신규 운전이라는 조건이 충족되는 경우 \(P(t_*^{\rm obs}\le U_t)\ge1-\alpha\)라는 주변적 보장에 대응한다. 새로운 도막·랙·팬·계절의 데이터 분포가 바뀌면 그대로의 보장은 없다. 동일 작업물의 매초 온도점을 \(n\)개의 독립 냉각운전으로 세지 않는다.

위 순위식에서 유한한 보정 한계가 나오려면 예를 들어 95% 수준에서 최소 19개, 99% 수준에서 최소 99개의 교정 운전이 필요하다(산술 유도). 이것은 실무적으로 충분한 샘플 수 또는 안전등급을 뜻하지 않는다. 매우 작은 표본에서는 극단 순위만 사용하고 이질적인 그룹별 성능을 설명하기 어렵다. 각 소재/장치/위치에 대한 조건부 보장, 우측 검열을 포함하는 M130 특화 공식 및 안전 인증 검증: **not found**. 미도달 데이터를 무시하여 순위식을 적용하지 않는다. 적절한 별도 검열 모형이 검증되기 전에는 해당 사례를 유한한 반출 보장의 대상에서 제외하고 불명 상태를 보고한다.

독립 B의 조기 예측 비율을 보고할 때 분모는 유효 독립 운전 수 \(N_{\rm runs}\)이며 분자는 \(\hat t_{*,i}<t_{*,i}^{\rm obs}\)인 해당 운전 수이다. 전체 등록 운전 수, 미도달 수, 제외 수를 따로 기록한다. \(U_t\)의 포함률과 원래 예측의 조기오차 비율은 다른 지표이다. 이는 통계 평가 계약의 정의다.

### 6.2 제조 제어: 온도 기반 사건 전환과 생산성

[실험] Tröger et al. (온라인 2024, 2025), Progress in Additive Manufacturing, https://doi.org/10.1007/s40964-024-00597-x 은 금속 적층 온도 제어에 축약 열모델과 최적화를 이용한다. 논문의 특정 3층 사례에서 공정 시간 98.5 s와 50.6 s를 비교한다. 산술상 약 49% 감소이나 해당 실험에 국한되며 도장 냉각의 절감률이 아니다.

[실험] Bernhardt, Saldaña, Fu (2026), International Journal of Advanced Manufacturing Technology, https://doi.org/10.1007/s00170-026-19374-x 은 고정 대기시간과 온도 기준 재개를 비교했다. 논문의 한 조건에서 목표 200°C 대비 150°C의 총 제조시간은 약 30분 10초에서 38분 41초로 증가했다(약 28%, 본 보고서 계산). 온도 한계를 엄격하게 만들수록 생산성의 비용이 발생할 수 있음을 보이는 사례다. 장비·형상에 특유한 60 s 또는 200°C 부근의 변화 양상을 M130의 최적 대기시간/취급온도로 복사하지 않는다. 작업자가 온도를 보며 재개한 실험은 자동 폐루프 제어 검증과 구분한다.

[제안] TAKT의 냉각 완료는 두 사건으로 모델링한다.
- 물리 사건: 관심면의 온도 기준 도달 및 유지의 실제/예측 시각.
- 운영 사건: 다음 설비, 운반, 랙, 작업자/로봇 등의 가용성과 온도 조건을 함께 확인한 반출 시각.

일정 스케줄 틱 \(\Delta_{\rm sched}\) [s], 시작이 해당 틱 격자에 정렬되고 물리 시각이 \(t_{\rm ready}\) [s]일 때,

$$
t_{\rm dispatch}=\Delta_{\rm sched}
\left\lceil\frac{t_{\rm ready}}{\Delta_{\rm sched}}\right\rceil .
$$

이는 가장 이른 격자 정렬 사건일 뿐 실제 자원 배정이나 재가열을 보장하지 않는다. 시간이 지난 후 실제 온도 조건을 다시 확인한다. 제조 틱이 30 s라고 확정할 근거: **not found**. 물류 판과 공장 물리 엔진의 시간을 혼동하지 않는다. 제어 사례 https://doi.org/10.1007/s00170-026-19374-x ; 물리 근거 https://ahtt.mit.edu/ .

### 6.3 OR/경제: 대기시간과 팬 에너지를 분리해 최적화

[제안] 이웃 분야의 한계효용과 온도 기반 제어를 결합한다. \(a\)는 풍량·풍향·적재 위치·이송 등의 허용 레버, \(t_{\rm dispatch}\) [s]는 물리·자원 제약을 만족하는 반출 시각, \(P_{\rm fan}(t;a)\) [W]는 실측 설비 전력, \(p_e(t)\) [화폐/kWh]는 전력 단가, \(c_w\) [화폐/s]는 추가 체류시간의 비용이다.

$$
E_{\rm fan}(a)=\frac{\int_0^{t_{\rm dispatch}}P_{\rm fan}(t;a)\,dt}{3.6\times10^6}\ [kWh],
$$

$$
\min_a \left[
\frac{\int_0^{t_{\rm dispatch}}p_e(t)P_{\rm fan}(t;a)\,dt}{3.6\times10^6}
+c_w t_{\rm dispatch}+C_{\rm other}(a)
\right].
$$

제약: 취급 관심면의 보수적 온도 및 유지 조건, 팬 허용 운전범위, 랙/설비 용량, 품질 제약, 모델의 검증범위. \(C_{\rm other}\) [화폐]는 사전에 정의한 기타 비용. 공유 팬은 설비 장부에 한 번만 계상한다. 단가·비용은 실제 공정에서 제공받아야 하며 이 식은 비용의 공학적 정의이지 특정 업체의 절감 효과에 대한 예측이 아니다.

시간·온도 정책의 사례 https://doi.org/10.1007/s40964-024-00597-x ; https://doi.org/10.1007/s00170-026-19374-x ; 풍량 한계효용의 사례 https://doi.org/10.1016/j.tsep.2025.103257 . M130의 실측 전력-풍속-온도-비용 Pareto 곡선: **not found**.

## 7. 공통 물리 엔진에 추가할 레지스트리와 연구 우선순위

[제안] 기존 합산 열용량과 RC 계층을 바꾸기보다 검증 계약에 다음을 더한다.

| 저장 필드 | 의미 |
|---|---|
| geometry_id, face_role, handling_region | 형상·대류면·복사면·치구·취급면 연결 |
| thermal_path, material_measurement_ref | 각 노드 용량 및 방향별 전도 경로의 독립 측정 출처 |
| model_class, applicability_domain | lumped/geometry_corrected/RC/conduction, 물성 및 경계 가정 |
| bi_dunk, phi, beta, error_bound_kind | 평균 오차 지표의 가정·형상·관측 정의. 국부온도 보장과 구분. |
| h_map, h_identification_method | 독립 열유속 계측/온도 역적합/문헌 가정의 구분 |
| observation_model, sensor_response | 센서 위치·관측 물리량·교정·지연 |
| validation_split, calibration_manifest, holdout_hash | 학습/보정/검증/외삽 조건을 독립 관리 |
| event_definition, limit_source, hold_s | 허용 온도 출처·유지시간·관심 위치 |
| result_status, uncertainty, censor_flag | 검증 통과/실패/불명/OOD/미도달 및 불확도 |
| physical_time_s, release_time_s, equipment_energy_J | 물리 시각·실제 운영 사건·설비 에너지 분리 |

근거 연결: https://arxiv.org/abs/2412.16357 ; https://doi.org/10.1016/j.ijrefrig.2024.11.023 ; https://doi.org/10.1016/j.mejo.2023.105742 ; https://doi.org/10.17632/3pp86gdvh4.2 ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 .

추천 연구 순서: (1) 열망 에너지보존·지수해·스텝 세분화 수치시험, (2) D-A 반복 실험 부분 벤치마크, (3) 형상 보정과 다영역 RC의 시간/관측 오차 비교, (4) 실제 기판·도막의 독립 열물성 및 국소 열유속 시험, (5) 신규 B/C 검증 및 운영 반출 정책 비교. 이 순서 및 필드는 본 보고서의 설계 판단이며 현재 구현 상태에 대한 진술이 아니다.

### 7.1 2021–2026의 변화와 불확실성

| 시기 | 확인한 인접 분야의 연구 | 현재 채택할 근거 수준 |
|---|---|---|
| 2021 | 배터리 내·외부 온도 계측, 침지 공개 데이터 | 센서 위치와 물리 매체 분리의 실험 사례. https://doi.org/10.1016/j.applthermaleng.2021.116746 ; https://data.mendeley.com/datasets/2nf557wdyk/1 |
| 2022 | NIST AM Bench의 입력/예측출력 데이터 공개 | 평가 프로토콜의 권위 있는 사례. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems |
| 2023 | 전력전자 열망 보정, 식품 냉각의 풍향 연구 | 계수 식별·레버 후보. 일부 전문 미확인. https://doi.org/10.1016/j.mejo.2023.105742 ; https://doi.org/10.1016/j.jfoodeng.2023.111684 |
| 2024 | 형상 의존 Bi 오차 추정 프리프린트, 배터리 다표면 열회로, 예측 위험 제어 | 정리의 조건부 채택, 열회로·단측 통계 도구. https://arxiv.org/abs/2412.16357 ; https://doi.org/10.3390/wevj15060270 ; https://arxiv.org/abs/2411.11824 |
| 2025 | 대형 사과 적재 냉각의 국소 열유속, 공개 충전층 실험, WAAM 제어 | 실험 방법과 독립 검증 데이터 구조. https://doi.org/10.1016/j.ijrefrig.2024.11.023 ; https://doi.org/10.17632/3pp86gdvh4.2 ; https://doi.org/10.1007/s40964-024-00597-x |
| 2026 | WAAM의 고정 대기 및 온도 기준 재개 비교 | 온도 기반 운영 전환의 사례, 자동 제어나 도장 공정의 성능 보장 아님. https://doi.org/10.1007/s00170-026-19374-x |

범용 ML 대체모델이 새 재질·도막·형상에서 보존법칙 기반 모델보다 정확하고 안전하다는 독립 비교: **not found**. 새 도막의 범용 h·방사율 및 물성 범위: **not found**. 실제 M130 held-out 성능: **not found**. 신규 연구를 검증된 공장 성능으로 오인하지 않는다.

## 8. 최종 대응표 — 이 시각이 우리 사례에서 바꾸는 것

| 변경할 것 | 근거 및 적용 범위 |
|---|---|
| 단일 Bi 기준 대신 형상 감도 \(\phi\) 및 평균오차 지표를 추가하고 국부 관측은 별도 승인 | Kaneko et al. (2024), arXiv 프리프린트 https://arxiv.org/abs/2412.16357 |
| 대류 h를 단일 냉각곡선의 적합값으로 확정하지 말고 열유속·온도차의 독립 시험을 추가 | Hoffmann et al. (2025), International Journal of Refrigeration https://doi.org/10.1016/j.ijrefrig.2024.11.023 |
| 방향별 열경로와 물리적 Cauer 노드, 내부/표면 센서 매핑을 유지 | Meng et al. (2024) https://doi.org/10.3390/wevj15060270 ; Bai et al. (2023) https://doi.org/10.1016/j.mejo.2023.105742 ; Yang et al. (2021) https://doi.org/10.1016/j.applthermaleng.2021.116746 |
| 랙 평균이 아니라 취급 위치·가장 늦은 작업물로 배치 종료를 판단 | Hoffmann et al. (2025) https://doi.org/10.1016/j.ijrefrig.2024.11.023 |
| 고정 대기 대신 온도 기준 사건과 운영 자원 제약을 연결, 팬 전력·시간 비용을 분리 | Tröger et al. (2025) https://doi.org/10.1007/s40964-024-00597-x ; Bernhardt et al. (2026) https://doi.org/10.1007/s00170-026-19374-x ; Hoffmann et al. (2025) https://doi.org/10.1016/j.tsep.2025.103257 |
| 공통 엔진 부분 검증용으로 반복운전 원시 데이터·계측 사양을 채택, 실제 도막 검증과 분리 | Weber et al. (2025) https://doi.org/10.17632/3pp86gdvh4.2 ; https://elib.dlr.de/216089/1/1-s2.0-S2352340925004706-main.pdf |
| 입력 파일·검증 출력·관측 정의·코드 해시 분리 및 사전 허용오차 | NIST AM Bench https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; ASME V&V 20 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
| 로트/운전 단위 단측 교정과 조기 반출 지표, 분포 변화와 검열의 별도 판정 | Angelopoulos et al. (2024) https://arxiv.org/abs/2411.11824 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 새 재질의 h·cp·k·도막 두께를 실제 독립 계측으로 교체, 데이터 없는 범위에서는 검증 보류 | https://store.astm.org/e1269-24.html ; https://store.astm.org/standards/e1461 ; https://www.iso.org/standard/71583.html ; https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed |
