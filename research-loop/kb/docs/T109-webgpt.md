---
id: T109-webgpt
question_id: T109
domain: quality-metrology-maintenance
source: webgpt
title: 배치 간 피드백의 지연과 과보정
origin: platform_all/factory_automation_mvp_web/claude/ams-funnel-root-cause-20261110.md — R2R 관련 두 핀 후속
---
# T109 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T109 연구보고서 — 지연 계측을 이용한 로트 간 제어(Run-to-Run Control)의 안정성 근거

- 조사일: 2026-11-28
- 대상: 반도체 생산라인 시뮬레이터의 레시피 보정, 계측 지연, 검사 계획, 계측기 이상, 유지보수 개입 및 독립 품질 판정.
- 방법: 일반 채팅에서 직접 웹 검색, 출판사·학회·대학 공개 논문 및 데이터 원제공처 확인, 별도의 합성 폐루프 실험 실행. Deep Research 미사용.
- 증거 구분: **[확립]** 명시된 가정하에서 증명되었거나 정의된 결과, **[현장]** 해당 논문이 보고한 산업 사례(타 공정에 대한 일반화는 별도), **[관행]** 교재·기관 지침 또는 문헌에 보고된 실무, **[조건부/논쟁]** 모델·데이터·비교방법에 의존하는 주장, **[제안/자체 계산]** 본 보고서의 설계 또는 계산. **not found**는 이번 검색에서 해당 수준의 근거를 확인하지 못했다는 뜻이며, 자료가 존재하지 않는다는 증명은 아니다.
- 가정: 처음에는 제품/공정/챔버가 동일한 하나의 제어 스트림에서 로트마다 한 개의 연속 품질 특성과 한 개의 조절 가능한 레시피 변수를 사용한다. 측정은 비동기적이며 보정은 다음 로트 시작 전에만 적용한다. 예시 공정은 식각 깊이 또는 막 두께로 생각할 수 있으나 합성 실험의 모든 수치는 실제 생산 레시피가 아니다.

## 0. 요약 및 도입 판정

**지연 계측 기반 R2R은 조건부로 안정하게 설계할 수 있다. 하지만 EWMA라는 이름만으로 안정성을 보장할 수 없고, 폐루프 안정성이 규격 내 생산 또는 경제성 개선을 보장하지도 않는다.**

- [확립] 고정된 계측 지연과 공정 모델 불일치의 결합은 안정 영역을 바꾼다. Good 및 Qin(2006)은 MIMO EWMA에 대해 필요충분조건과 지연 길이에 독립적인 충분조건을 유도했다. 출처: https://doi.org/10.1109/TSM.2005.863211
- [확립] 확률적 지연은 지연 모드를 가진 확장 상태와 확률적 안정성 조건으로 분석할 수 있다. Ai 등(2011)은 SISO EWMA에 대해 이 접근을 적용했다. 출처: https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf
- [관행/조건부] 드리프트가 있는 공정에서는 이중 EWMA, 선형 추세 RLS, 상태 추정 및 지연 보상 방식이 후보가 된다. 어느 방법이 우수한지는 외란, 지연, 불일치 및 튜닝에 따라 달라진다. 출처: https://doi.org/10.1109/TSM.2005.846819 ; https://qlab.ieda.ust.hk/upload/paper85.pdf
- [현장] AMD의 노광 오버레이 제어에서는 Kalman 필터와 선형 모델 예측 제어를 포함하는 방법의 현장 적용 사례가 있다. 다만 여러 개선을 함께 시행한 전후 비교이므로 제어기만의 무작위화된 효과 추정은 아니다. 출처: https://doi.org/10.1016/S0967-0661(03)00154-0 ; https://skoge.folk.ntnu.no/prost/proceedings/ifac2002/data/content/01480/1480.pdf
- [제안] 시뮬레이터 기본형은 **로트 ID 및 실제 적용 레시피를 결합한 인과적 EWMA + 지연/결측 기록 + 독립 기준계측 + 안정성 검문**으로 한다. 사건시간 기반 추세 추정기를 선택 가능하게 하되, 실제 측정에 의해 보정 성능이 입증되기 전에는 자동 승격하지 않는다. 근거: 위 문헌과 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
- [자체 계산] 아래 공개 재현 코드의 독립 합성 외란 조건에서 사건시간 Kalman 추세 제어는 EWMA 대비 규격 이탈 로트를 줄였으나 반대 방향 과도응답을 더 크게 만들었다. 계측기 편향만 변한 반례에서는 두 제어기 모두 불필요한 공정 보정으로 실제 품질을 악화시켰다. 따라서 해당 추세 제어기의 무조건적인 채택은 **기각**, 기본 관측 계약과 검증 실험의 도입은 **권고**, 실제 물리 공정에 대한 검증 완료 판정은 **보류**한다.
- 요구된 공개 자료 중 실제 생산 로트별 레시피 원본, 적용된 보정 명령 이력, 계측 취득·공개 시각, 독립 기준측정 및 유지보수 시작/종료를 모두 결합한 재현 가능 데이터셋: **not found**. 부분 증거는 5절에서 구분한다.

## 1. 조사 범위 및 근거 수준

R2R은 연속 시간의 장비 내부 제어 루프와 달리, 하나의 실행이 끝난 뒤 이전 실행에서 얻은 정보를 바탕으로 다음 실행의 입력을 조정하는 감독 제어다. 반도체에서 CMP, 증착, 식각, 노광 등이 대표적인 응용으로 다뤄진다. 기본 개념 및 산업 적용 범위: James Moyne, Enrique del Castillo, Arnon M. Hurwitz(편), 2001, CRC Press, Run-to-Run Control in Semiconductor Manufacturing, https://www.routledge.com/Run-to-Run-Control-in-Semiconductor-Manufacturing/Moyne-Khan-del-Castillo-Chen-Guo-Hurwitz-Moyne-Patel-Smith-Boning-Chen-Soper-Yeh-Chapple-Sokol-Chaudhry-Colt-El-Chemali-Nadeau-Parikh-Rundensteiner-Smith-White-Solakhian/p/book/9780849311789 ; James Moyne(2014), Encyclopedia of Systems and Control, https://doi.org/10.1007/978-1-4471-5102-9_255-1

이 보고서는 센서 데이터로 결함을 분류하는 FDC, 계측기의 통계적 공정관리(SPC), 제품 품질을 목표로 레시피를 바꾸는 R2R, 정비를 시행하는 유지보수 정책을 서로 다른 문제로 취급한다. SPC와 피드백의 결합에 관한 고전적 근거는 Sachs, Hu, Ingolfsson(1995), IEEE Transactions on Semiconductor Manufacturing 8(1), 26–43, https://doi.org/10.1109/66.350755 이고, 계측 시스템 자체의 특성화는 NIST/SEMATECH Engineering Statistics Handbook, C. M. Croarkin(2003), Chapter 2, https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process 에 근거한다.

### 1.1 연구 근거의 분류

| 분류 | 이 보고서에서 인정하는 내용 | 인정하지 않는 내용 |
|---|---|---|
| 수학적 증명 | 특정 선형 모델, 업데이트 정의, 지연 및 불일치 조건하의 안정성 | 비선형 장비·포화·정비·임의 결측까지 자동 확장 |
| 산업 사례 | 해당 현장의 적용 가능성 및 저자 보고 성능 | 다른 팹에서 동일한 개선율 보장 |
| 공개 실험/데이터 | 공개 스키마가 제공하는 변수와 관측된 산출물 | 공개되지 않은 제어 명령과 지연을 복원했다고 주장 |
| 자체 합성 실험 | 명시된 모델의 구현 및 반례 재현 | 실제 반도체 공정에서의 검증·현장 계수 식별 |

검색은 run-to-run control, EWMA/dEWMA, metrology delay, stochastic/irregular sampling, recursive least squares, Smith predictor, Kalman intermittent/out-of-sequence observations, CMP/STI/overlay 산업 적용, 공개 wafer recipe/metrology data, gauge R&R 및 SEMI 장비 상태 정의를 중심으로 수행했다. 학회 PDF와 대학 공개 사본을 열어 본문과 표를 확인했고, PHM 공고 및 Bode 학회 논문은 페이지 이미지도 확인했다. 일부 논문 PDF는 페이지 이미지 요청이 실패했으나 추출 텍스트를 읽었다. 일부 IEEE 페이지는 봇 확인, Elsevier는 403, Zenodo 상세 재열기는 429가 발생했으므로 해당 자료는 검색에서 확보한 출판사 초록·대학 서지·원제공처 기록 수준으로 제한했다. 모든 원시 데이터 다운로드나 유료 전문 확보를 수행한 것은 아니다.

## 2. (a) 조작적 정의 — 무엇을 언제 관측하고 무엇을 결정하는가

### 2.1 단위와 시간축

[제안] 시뮬레이터에서 아래 계약을 고정한다. 로트 대신 웨이퍼를 단위로 사용할 수 있지만 한 제어 스트림 내에서 두 단위를 혼용하지 않는다. 문헌의 wafer-to-wafer 및 lot-to-lot 구분과 계측·샘플링 지연 논의: An-Jhih Su, Cheng-Ching Yu, Babatunde A. Ogunnaike(2008), Journal of Process Control 18(3–4), 266–276, https://doi.org/10.1016/j.jprocont.2007.07.005 ; 공개 전문 https://scholars.lib.ntu.edu.tw/server/api/core/bitstreams/b57c653e-9975-479d-a68f-822330495da6/content

| 변수 | 단위/관측 단위 | 의미 |
|---|---|---|
| k, j | 로트 순번, 정수 | 동일 제어 스트림에서 물리적으로 처리된 순서 |
| s_k, f_k | s | 로트 k의 시작 및 종료 시각 |
| t_j^m, t_j^a | s | 계측 시각, 결과가 제어기에 실제 공개된 시각 |
| A_j | 로트 순번 | 결과 j를 사용할 수 있는 첫 레시피 결정 |
| d_j=A_j-j-1 | run | 추가 지연. d=0이면 다음 로트에 반영 가능 |
| L_j=t_j^a-f_j | s | 공정 종료부터 결과 공개까지 실제 시간 |
| u_k | s, W, Pa 등 변수별 단위 | 로트 시작 전에 확정한 실제 적용 레시피 또는 기준 대비 변화량 |
| y_k^* | nm 등 | 계측과 독립적인 실제 제품 품질(시뮬레이터 잠재 참값) |
| m_j | nm 등 | 검사 계획으로 측정된 관측값 |
| r_k | nm 등 | 해당 제품의 품질 목표 |
| LSL_k, USL_k | nm 등 | 제품 규격 하한 및 상한 |
| q_j | 0/1 | 유효한 생산 계측 결과가 존재하고 승인되었는지 |
| v_j | nm 등 | 측정 오차 |
| g_j | nm 등 | 계측기 편향 |
| x_k | nm, nm/run 등 | 공정 상태(오프셋·드리프트 등) |
| c_k | 분류값 | 제품/공정 단계/공정 장비/챔버/정비 epoch |

본 보고서의 d와 문헌의 delay 표기는 다를 수 있다. Su 등(2008)의 N_m=1은 측정 로트의 결과가 다음 run에서 이용 가능한 관례이고, 본 보고서의 d=0에 해당한다. 반드시 타임스탬프에서 결정 시점까지 직접 재계산한다. 출처: 위 Su 등 공개 전문 2.1절 및 https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf

[제안] 시작 직전 정보 집합은 다음과 같다.

$$
\mathcal I_k=\{r_k,c_k,u_{0:k-1},\, (j,m_j,t_j^m,t_j^a,u_j,c_j):t_j^a\le s_k,\ q_j=1;\ \text{시각 }s_k\text{까지 알려진 장비/정비/교정 사건}\}.
$$

$$u_k=\pi(\mathcal I_k),\qquad u_{\min}\le u_k\le u_{\max},\quad |u_k-u_{k-1}|\le \Delta u_{\max}.$$

동일 시각 사건의 우선순위를 결과 공개 → 승인/제어 상태 갱신 → 레시피 확정 → 공정 시작으로 명문화한다. 이미 시작된 로트는 소급 변경하지 않는다. 품질 참값, 미래 지연, 미래 정비 결과, 미래 측정값은 제어기에서 차단한다. 판정 전용 기준계측은 결과 판정자만 보거나 별도의 사전 선언된 교정 정책에 한해 제어기가 볼 수 있게 한다. 이 계약의 근거는 이전 run 자료로 다음 레시피를 계산하는 R2R 정의 및 지연 모델이며, 구체 스키마는 본 보고서의 제안이다. https://doi.org/10.1007/978-1-4471-5102-9_255-1 ; https://doi.org/10.1109/TSM.2005.846819

### 2.2 공정 변화와 계측 오차 분리

[제안 모델] 기준 레시피 주변 선형 근사:

$$
y_k^* = r_0 + B(u_k-u_0)+a_k+\epsilon_k^p,
\qquad
m_{kj\ell}=y_{kj}^*+g_{h,t}+\epsilon_{kj\ell}^m.
$$

여기서 B는 실제 감도(nm/s 등), u_0와 r_0는 기준 입력 및 기준 품질, a_k는 체계적인 공정 오프셋(nm), \epsilon^p는 진짜 공정 산포, j는 웨이퍼 또는 위치, \ell은 반복 계측, h는 계측기 ID, g_{h,t}는 장비별 시간 의존 편향이다. 제품 위치별 참값 y^*_{kj}의 평균이 반드시 로트 대표값과 같다고 가정하지 않는다. 대표값을 정의하는 웨이퍼·위치 가중치와 검사 계획을 분리한다.

$$
m_k^{S}=\sum_{j\in S_k} w_{kj}\bar m_{kj},\qquad \sum_{j\in S_k} w_{kj}=1.
$$

S_k는 실제 추출 위치/웨이퍼 집합이고 w는 무차원이다. 전량 기준 참값을 동일 가중치로 정의한 y_k^*와 m_k^S의 차에는 표본추출 오차, 계측기 편향 및 반복오차가 모두 포함될 수 있다. 동일한 측정 데이터만으로 a와 g를 따로 식별할 수 없다는 것은 위 식에서 a+g가 동일하면 관측값이 동일하다는 직접적인 식별성 결과다.

독립·영평균인 경우에만 단순 분산 분해를 적용한다.

$$
\operatorname{Var}(m)=\sigma_p^2+\sigma_m^2+\sigma_S^2,
$$

$\sigma_p^2,\sigma_m^2,\sigma_S^2$는 각각 제품, 측정, 표본추출 분산이며 단위는 nm²이다. 상관 또는 편향이 있다면 공분산 항과 평균 편향을 별도 모델링한다. 같은 웨이퍼의 여러 위치를 독립 로트로 간주하지 않는다.

[관행] NIST는 반복성, 재현성, 안정성 및 편향·선형성·드리프트를 게이지 연구의 구분된 항목으로 다룬다. 측정 추적성은 측정 결과의 성질이며 기록된 교정 사슬과 불확도가 필요하다. 출처: NIST/SEMATECH, Gauge R&R Studies, https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; NIST, Metrological Traceability, https://www.nist.gov/metrology/metrological-traceability

[제안] 같은 기준 시편을 두 장비에서 반복 측정하고, 장비별 교정 전/후 결과 및 교정 기준값을 독립적으로 보관한다. 기준 측정도 완전한 참값이라고 간주하지 않고 불확도 U_ref, 단위 및 교정 버전을 보관한다. 제품 규격 경계 근처에서는 기준값 불확도에 따른 OOS 판정 민감도를 보고한다.

### 2.3 개입과 정비

[제안] 실제 물리 공정 변화와 관측 변화의 원인 라벨을 서로 다른 사건으로 저장한다.

| 사건 | 물리 공정 상태 | 관측 상태 | 용량 영향 |
|---|---|---|---|
| 공정 마모/드리프트 | a 또는 B 변화 | 결과에 반영되나 지연 가능 | 공정시간 변화 가능 |
| 공정 레시피 보정 | u 변화 | 이후 제품에 반영 | 레시피별 시간/자원 |
| 계측기 드리프트/교정 | 원칙적으로 불변 | g, R, 측정 불확도 변화 | 계측 자원 점유 |
| 검사 계획 변경 | 직접 변화 없음 | S_k, q_k, 대기·공개 지연 변화 | 검사 시간, 대기, 시험 시편 |
| 장비 예방/고장 정비 | a, B, 마모 상태 점프 가능 | 별도 기준 검증 필요 | 장비 정지, 재자격 시험 |
| 공정 hold | 가공 중단 | 미결 결과 대기 | 생산 능력 및 납기 손실 |

정비 전후 상태의 불연속과 마모에 관한 사례: Sachs 등(1995), https://doi.org/10.1109/66.350755 ; Chen 및 Guo(2001), https://doi.org/10.1109/66.909650 ; 장비 상태 및 RAM 지표: SEMI E10 공식 개요 https://www.semi.org/en/Standards/CTR_031244 ; 공식 표준 판매 페이지 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

정비가 항상 공정을 정상화하거나 계측 교정이 제품을 개선한다고 가정하지 않는다. 실제 정비 후 공정 회복계수, 검사 및 정비의 평균 소요시간·분포를 특정 반도체 장비에 공통 적용할 수 있다는 공개 근거는 **not found**.

## 3. (b) 알고리즘과 안정성 방정식

### 3.1 기준형: 지연을 가진 단일 EWMA

Ingolfsson 및 Sachs(1993), Journal of Quality Technology 25(4), 271–287, https://doi.org/10.1080/00224065.1993.11979473 ; Good 및 Qin(2006), IEEE Transactions on Semiconductor Manufacturing 19(1), 78–86, https://doi.org/10.1109/TSM.2005.863211 ; Ai 등(2011), IFAC Proceedings Volumes 44(1), 12354–12359, https://doi.org/10.3182/20110828-6-IT-1002.01041 가 기본 근거다.

기호를 단순화하여 입력 u는 기준 대비 보정량, 목표는 r, 실제 모델은 $y_j^*=B u_j+a_j$로 둔다. 예측 모델 감도 $\hat B$를 이용해 **그 측정값을 발생시킨 과거 실제 레시피**를 제거한다.

$$
z_j=m_j-\hat B u_j,
\qquad
\hat a_k=(1-\omega)\hat a_{k-1}+\omega z_{k-1-d},
\qquad
u_k=\frac{r-\hat a_k}{\hat B}.
$$

$\omega$는 무차원 EWMA 가중치, $0<\omega\le1$; $z_j,\hat a_k$는 품질과 동일 단위(nm 등), B와 $\hat B$는 품질/입력 단위, d는 추가 지연 run 수. 이 식은 매 결정마다 고정 지연의 새 측정 하나가 들어오는 모델이다. 출처(지연 EWMA 식 3–4): https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf

실제 이벤트에서는 결과가 없으면 이전 추정치를 유지하고, 결과가 여러 개면 사전에 선언한 순서로 각 결과를 한 번만 처리한다. 오래된 데이터에 새 로트의 레시피를 빼는 구현, 동일 결과를 여러 run에 걸쳐 반복 반영하는 구현, 현재 계측값을 지연 전부터 사용하는 구현은 이 기준과 다르다. 본 보고서의 구현 제안.

#### 3.1.1 고정 지연 안정성: 직접 유도

[자체 유도; 위 논문의 선형 EWMA 모델을 같은 표기로 재작성] 외란과 목표를 평형 주변에서 제거하고, $B/\hat B=\rho$로 둔다. $e_k=\hat a_k-\hat a_{\rm eq}$라 하면

$$e_k=(1-\omega)e_{k-1}+\omega(1-\rho)e_{k-1-d}.$$

따라서 특성다항식은

$$
p_d(\zeta)=\zeta^{d+1}-(1-\omega)\zeta^d-\omega(1-\rho).
$$

모든 근이 단위원 내부, 즉 $\max_i|\zeta_i|<1$일 때 해당 무잡음 선형 동차식은 점근 안정이다. $\zeta$ 및 $\rho$는 무차원.

- d=0: $p_0(\zeta)=\zeta-1+\omega\rho$, 따라서 $0<\omega\rho<2$가 필요충분.
- d=1: $p_1(\zeta)=\zeta^2-(1-\omega)\zeta+\omega(\rho-1)$. 실수 계수의 단위원 근 조건을 적용하면 $0<\rho<1+1/\omega$ (가정 $0<\omega\le1$).
- 임의의 고정된 유한 d에 대한 간단한 충분조건: $0<\rho<2$. 이유는 $|e_k|\le(1-\omega)|e_{k-1}|+\omega|1-\rho||e_{k-1-d}|$이고 계수 절댓값 합이 1 미만이기 때문이다.

| 가중치 $\omega$ | d=0 허용 $\rho$ 상한 | d=1 허용 $\rho$ 상한 | 유한 고정 d 전체에 대한 단순 충분영역 |
|---:|---:|---:|---|
| 0.2 | 10 | 6 | 0 < ρ < 2 |
| 0.5 | 4 | 3 | 0 < ρ < 2 |
| 1.0 | 2 | 2 | 0 < ρ < 2 |

표는 본 보고서의 계산이며, 실제 공정에서 측정된 감도 범위가 아니다. 예를 들어 $\omega=0.5,\rho=3.5$이면 d=0의 근은 -0.75여서 안정하지만, d=1은 공액 복소근의 절댓값이 $\sqrt{1.25}>1$이어서 불안정하다. 작은 지연이라도 모델 오류가 결합하면 안정 여부가 바뀐다는 구체적 반례다. 원리 근거: https://doi.org/10.1109/TSM.2005.863211 ; https://doi.org/10.1080/00224065.1993.11979473

주의: 같은 이름의 EWMA 제어라도 지연된 오차를 바로 적분하는 $u_k=u_{k-1}-K(m_{k-1-d}-r)$는 위의 레시피 제거형과 다르다. 후자의 특성식은 $\zeta^{d+1}-\zeta^d+KB=0$이다(자체 대입 유도; K의 단위 입력/품질). 두 구현의 안정 영역을 혼용하지 않는다.

#### 3.1.2 다변수 모델

[확립/제안] 정방 비특이 모델에 한정하여 출력 y, 입력 u를 벡터로 일반화하고 감도행렬을 B, 예측 감도행렬을 $\hat B$로 둔다. $M=B\hat B^{-1}$는 같은 출력 좌표계에서 모델 불일치를 나타낸다. Good 및 Qin(2006)은 고정 지연 MIMO EWMA에서 불일치 행렬 고유값이 복소평면 중심 1, 반경 1인 원 안에 있을 때 지연 길이와 무관한 충분조건을 보고했다.

$$|\lambda_i(M)-1|<1\quad \forall i.$$

이 조건은 그 논문의 제어 구조를 전제로 하며, 가중치가 다른 채널, 비정방 역행렬, 제약 최적화, 포화, 시간 변화 행렬에 그대로 적용하지 않는다. 해당 논문: Richard P. Good, S. Joe Qin(2006), IEEE TSM 19(1), 78–86, https://ieeexplore.ieee.org/document/1588865/ ; https://doi.org/10.1109/TSM.2005.863211 . 출판사 초록에서 조건을 확인했으며 이번 열람에서 IEEE 원문 전체는 접근 제한.

### 3.2 드리프트: 이중 EWMA와 실제 시간/나이

[자체 유도] $\hat B=B$, 일정 드리프트 $a_k=a_0+\delta k$, 무잡음 및 고정 d 조건에서 단일 EWMA 오프셋 추정의 정상 추적오차는

$$
a_k-\hat a_k\longrightarrow \delta(d+1/\omega).
$$

$\delta$는 nm/run, 괄호는 run 단위의 유효 나이, 결과는 nm. 즉 안정해도 선형 드리프트에서 상시 목표 편차를 낼 수 있다. 예: $\delta=0.1$ nm/run, $\omega=0.2,d=2$라면 0.7 nm; 합성 계산이며 현장 권장값이 아니다. 이 현상과 대응 근거: https://doi.org/10.1109/66.909650 ; https://doi.org/10.1109/TSM.2010.2088990

[확립/관행] Chen 및 Guo(2001), IEEE TSM 14(1), 11–19, age-based double EWMA; Fan 등(2012), Journal of Process Control 22, 823–828, dEWMA/RLS-LT. 먼저 사건 순서 i에서 유효 관측 간격 $h_i>0$를 run 수 또는 실제 시간으로 둔다. $z_i$는 과거 레시피를 제거한 residual이며 아래는 해당 age-based 구조를 일반화한 제안이다.

$$
a_i^- = a_{i-1}+h_i D_{i-1},
$$
$$
a_i=\omega_1 z_i+(1-\omega_1)a_i^-,
$$
$$
D_i=\omega_2\frac{z_i-a_{i-1}}{h_i}+(1-\omega_2)D_{i-1},
$$
$$
\hat a(t)=a_i+(t-t_i)D_i,\qquad u_k=\frac{r-\hat a(s_k)}{\hat B}.
$$

$a_i$는 품질 단위, $D_i$는 품질/run 또는 품질/s, $h_i=t_i-t_{i-1}$는 같은 시간 기준, $\omega_1,\omega_2\in[0,1]$는 무차원. t_i를 장비 나이(누적 사용시간, 처리 수량 등)로 선택할 경우 s_k에 대응하는 나이로 예측해야 한다. 동일 시각 반복 측정은 먼저 합치거나 별도 측정 갱신을 한다; h_i=0으로 나누지 않는다. 원 논문의 age-based 제거율 예측 (25)–(27)과 Fan 논문의 run별 dEWMA (3)–(4): https://www.ie.ntu.edu.tw/dr_chen/Files/Publication/Age-based.pdf ; https://qlab.ieda.ust.hk/upload/paper85.pdf

이중 EWMA의 두 가중치와 지연을 동시에 고려해야 한다. Gong, Yang, Pan, Lee(2016), IEEE TSM 29(1), 9–16은 논문에서 정의한 공정 gain mismatch가 4/3을 초과하면 계측 지연이 feasible weighting region을 좁힌다고 보고했다. 이 수치는 해당 구조의 이론 조건이며 일반 장비의 허용 감도 오차가 아니다. https://doi.org/10.1109/TSM.2015.2504951 ; 저자 공개 초록 https://www.researchgate.net/publication/285630472_Stability_and_Control_Performance_Analysis_of_Double_EWMA_Controller_with_Metrology_Delay

[조건부] 드리프트 추정이 갑작스러운 계단 변화를 지속 추세로 오인하면 지나치게 큰 미래 보정을 만들 수 있다. 아래 6절의 합성 반례로 확인한다. 급격한 변동·정비 개입은 trend와 step을 구분하고, 상태 초기화, 혁신 제한, 독립 계측 검증 등 별도 정책으로 시험한다. 고전적인 rapid/gradual 모드의 현장 근거: https://doi.org/10.1109/66.350755

### 3.3 시간 가변 계측 지연 및 샘플링

#### 3.3.1 규칙적 샘플링의 지연 단위

Su 등(2008), Journal of Process Control 18, 266–276, 식 (1)은 규칙적 샘플 간격 $N_s$와 측정 로트가 이용 가능해지는 지연 $N_m$을 사용하여 측정된-run 영역의 유효 지연을 다음으로 표현한다.

$$D_{\rm eff}=\left\lceil\frac{N_m}{N_s}\right\rceil.$$

$N_s,N_m$의 단위는 run, $D_{\rm eff}$는 sampled-run 수. 본 보고서의 d는 규칙적이고 다음 결정 인덱스가 일치할 때 $N_m-1$이다. 이 환산을 불규칙 샘플링 및 결과 역순 도착에 그대로 쓰지 않는다. 출처: https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://scholars.lib.ntu.edu.tw/server/api/core/bitstreams/b57c653e-9975-479d-a68f-822330495da6/content

#### 3.3.2 확률적 지연/스위칭 안정성

[확립] Ai, Wong, Jang, Zheng(2011), IFAC World Congress, IFAC Proceedings Volumes 44(1), 12354–12359는 지연의 확률 전이를 가진 EWMA를 확장 상태로 변환하고 Lyapunov 행렬 부등식에 의한 안정성 조건을 제시했다. 공개 원문: https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf ; https://doi.org/10.3182/20110828-6-IT-1002.01041

[제안/표준형으로 특수화] 최대 d가 D라면 동차 오차 상태 $X_k=[e_k,e_{k-1},\ldots,e_{k-D}]^\top$를 만들고 가능한 모드 i를 실제 갱신 유형으로 정의한다.

$$X_{k+1}=A_i X_k,\qquad p_{ij}=\Pr(i_{k+1}=j\mid i_k=i).$$

$A_i$의 첫 행은 3.1의 계수, 나머지는 상태 시프트; 결측/hold 모드는 첫 원소를 유지한다. $p_{ij}$는 무차원 전이 확률이며 행의 합은 1이다. 동차, 유한 상태, 시간 불변 Markov 전이 및 적절한 독립성 가정의 평균제곱 안정성 검문은 다음과 같이 표현할 수 있다.

$$\exists P_i\succ0:\quad A_i^\top\left(\sum_j p_{ij}P_j\right) A_i-P_i\prec0\quad\forall i.$$

위는 Ai 등의 시간 가변 표현을 시간 불변 모드로 특수화한 형태다. 여기서 $P_i$는 Lyapunov 가중 행렬이고 측정 공분산과 별개다. 실제 관측 주기·복수 도착·역순·손실·재측정이 지연 모드만으로 충분히 표현되지 않으면 상태를 확장한다. 확률 행렬은 지연 로그에서 전이 횟수 $n_{ij}/\sum_j n_{ij}$로 추정하고 홀드아웃에서 검증한다. 표본이 적거나 꼬리 지연이 관측되지 않았으면 안전성 결론을 보류한다.

[자체 유도] 3.1의 $0<\rho<2$와 동일 가중치, 지연 상한 D, 매 run 정확히 한 번 유효 residual을 사용한다는 더 강한 가정에서는 최대노름으로 지연이 바뀌어도 D+1회 단위 수축을 보일 수 있다. 그러나 결과가 무한히 누락될 수 있는 정책은 이 증명의 가정 밖이다. 모든 개별 고정 지연 모드가 안정하다는 것만으로 일반 스위칭 안정성을 판정하지 않는다. Ai 등의 Markov 검문을 사용하는 이유다. 장비별 실제 전이행렬 수치: **not found**.

#### 3.3.3 지연 추정 RLS, Smith–EWMA 및 다른 방법

[관행/조건부] Wang, He, Qin, Bode, Purdy(2005), IEEE TSM 18(2), 309–319는 RLS와 EWMA 계열을 비교하고 STI 식각을 산업 예로 다루었다. https://doi.org/10.1109/TSM.2005.846819 ; https://scholars.cityu.edu.hk/en/publications/recursive-least-squares-estimation-for-run-to-run-control-with-me/

추세 RLS의 일반적인 가중 최소제곱 형태를 본 보고서의 관측 계약에 맞추면 다음과 같다.

$$
\hat\theta_k=\arg\min_{\theta}\left[
\sum_{j:A_j\le k} \lambda_f^{k-j}(z_j-\phi_j^\top\theta)^2+\eta\|\theta-\theta_0\|_W^2
\right],
\quad \phi_j=[1,\tau_j]^\top.
$$

$z_j=m_j-\hat B u_j$, $\theta=[a_0,\delta]^\top$는 절편(nm)과 추세(nm/run 또는 nm/s), $\tau_j$는 원래 처리 시점의 run 또는 s, $\lambda_f\in(0,1]$는 무차원 망각계수(위 식에서는 run 기준), $\eta\ge0$ 및 W는 단위를 일치시킨 정칙화 항이다. 한 측정을 사건 순서에 맞게 한 번 사용하며 미래 결과를 포함하지 않는다. 정상방정식 $S_k=\sum w_j\phi_j\phi_j^\top+\eta W$, $b_k=\sum w_j\phi_j z_j+\eta W\theta_0$, $\hat\theta=S_k^{-1}b_k$로 재현 가능하다. 실제 구현에서는 수치 안정적인 QR/분해 또는 RLS 갱신을 권고한다. 위는 본 보고서의 구현 방정식이며 원 논문의 모든 튜닝을 복제한 것은 아니다.

Fan, Lo, Chang, Lin, Tsung(2012), Journal of Process Control 22, 823–828은 실제 지연 $t'$와 예측 지연 $t_p$를 가진 결정론적 선형 드리프트 모델, 감도비가 약 1인 경우에 다음 정상 기대값을 유도했다.

$$E[y_t]-r\approx\delta(t'-t_p).$$

$\delta$는 품질/run, 두 지연은 run. 이들은 이동평균 관리도 및 구역 규칙을 사용한 지연 추정 갱신을 시뮬레이션하였다. https://qlab.ieda.ust.hk/upload/paper85.pdf . 시뮬레이터가 결과 공개와 로트 ID를 정확히 기록한다면 이미 지난 로트의 실제 나이는 알 수 있으므로, 미래 지연 예측 문제와 과거 데이터 정렬을 불필요하게 섞지 않는다.

Ming Jin, Fugee Tsung(2009), IIE Transactions 41(4), 346–358은 Smith predictor와 EWMA를 결합하는 방법을 제안하고 고정 지연 및 모델 불확실성 조건에서의 안정 영역과 모의 성능을 비교하였다. https://doi.org/10.1080/07408170802331243 ; https://researchportal.hkust.edu.hk/en/publications/smith-ewma-run-to-run-control-schemes-for-a-process-with-measurem/ . 실제 불규칙 지연 전체에서 항상 우수하다는 일반 증명은 **not found**.

Jianhua Zhang, Chih-Chiang Chu, Jose Munoz, Junghui Chen(2009), Journal of Process Control 19(10), 1688–1697은 불확실·비정규 지연 및 외란을 확률분포와 최소 엔트로피 방식으로 취급하고 tungsten CVD 모의 사례를 제시했다. https://doi.org/10.1016/j.jprocont.2009.05.004 . 확률분포 추정 및 계산 복잡성을 감안해 첫 compact model에서는 보류한다.

### 3.4 사건시간 Kalman 필터: 추천 후보이지 검증 완료품은 아님

[제안] 오프셋과 드리프트를 상태로 둔다.

$$
x_k=\begin{bmatrix}a_k\\v_k\end{bmatrix},\quad
F(h)=\begin{bmatrix}1&h\\0&1\end{bmatrix},\quad
x_{k+1}=F(h_k)x_k+w_k,\quad z_j=H x_j+\nu_j,\quad H=[1,0].
$$

a: nm, v: nm/run(또는 nm/s), h: run(또는 s). w는 모델 상태 변화, Q(h)는 그 공분산; $\nu$는 residual의 잡음, R은 nm². 선형·독립 영평균 잡음 및 알려진 모델에서는 예측과 측정 갱신:

$$\hat x^-_{k+1}=F(h_k)\hat x^+_k,\qquad P^-_{k+1}=F(h_k)P^+_kF(h_k)^\top+Q(h_k),$$
$$S_j=HP^-_jH^\top+R_j,\qquad K_j=P^-_jH^\top S_j^{-1},$$
$$\hat x^+_j=\hat x^-_j+K_j(z_j-H\hat x^-_j),$$
$$P^+_j=(I-K_jH)P^-_j(I-K_jH)^\top+K_jR_jK_j^\top.$$

P는 상태 오차 공분산, S는 혁신 분산, K는 상태/측정 단위의 Kalman gain. 측정이 없으면 갱신 없이 예측한다. 지연 결과가 도착하면 원래 j 시점의 상태에 삽입하고, 그 시점 이후 이미 수신한 측정값들을 사건 순서로 재계산해 현재 상태를 얻는다. 이때 과거 레시피 및 물리 결과는 불변이다. 데이터 정렬 및 지연 상태추정의 일반 원리 근거: Y. Bar-Shalom(2002), IEEE Transactions on Aerospace and Electronic Systems 38(3), 769–777, https://doi.org/10.1109/TAES.2002.1039398 ; Bruno Sinopoli, Luca Schenato, Massimo Franceschetti, Kameshwar Poolla, Michael I. Jordan, Shankar S. Sastry(2004), IEEE Transactions on Automatic Control 49(9), 1453–1464, https://doi.org/10.1109/TAC.2004.834121 ; 공개 전문 https://web.eng.ucsd.edu/~massimo/Papers_files/Kalman.pdf

Sinopoli 등은 간헐 관측 모델에서 관측 도착 확률과 추정 오차 공분산의 유계성 사이의 임계 현상을 분석했다. 그 논문은 통신·추정 모델의 결과이지 반도체 R2R의 허용 검사율을 직접 제공하지 않는다. 특히 추정기 공분산 안정과 모델 불일치가 있는 제어 폐루프의 안정은 별도다. 위 사건시간 재계산을 실제로 구현한 코드는 6절에 있다.

[제안] Q(h)를 물리 시간으로 설정할 때 예를 들어 연속 white-noise slope 모델에서 $Q(h)=q\begin{bmatrix}h^3/3&h^2/2\\h^2/2&h\end{bmatrix}$로 적분할 수 있다. q의 단위는 nm²/s³(또는 nm²/run³). 이는 해당 가속 잡음 가정에서 얻는 모델 선택 예이고 실제 장비 식별 결과가 아니다. 합성 실험은 간단하게 h=1 및 대각 Q를 사용한다.

계측기 바이어스를 별도 상태 g로 추가하는 경우, 관측식은 $z=a+g+\nu$가 된다. 두 상태가 동일하게 변화한다면 단일 관측으로는 식별 불가다. 독립 기준값, 교정 개입 라벨 또는 충분히 검증된 다른 관측식이 필요하다. 장비별 Q, R, 교정 후 bias 분포 및 드리프트율을 실제 생산 데이터로 독립 검증한 공개 수치: **not found**.

### 3.5 폐루프의 검문 및 안전한 상태 전이

[제안] 아래 네 가지 상태를 분리한다: observe-only, controlled, frozen correction, process hold/requalification. 검문 항목은 계측기 교정 상태, 결과 나이, 장비/제품/챔버/정비 epoch 일치, 혁신, 유효 감도 범위, 입력/변경 제한, 다음 로트 규격 위험이다. 계측기의 고장이나 교정 전 데이터는 물리 공정 드리프트 추정에 자동 사용하지 않는다.

혁신 검문 후보:

$$
\mathrm{NIS}_j=\frac{(z_j-H\hat x^-_j)^2}{S_j}
$$

NIS는 무차원. 영평균 정상 Gaussian 혁신, 정확한 공분산, 단일 관측 조건에서 제곱 표준 정규(자유도 1인 카이제곱)로 검문할 수 있으나 실제 임계치와 반복 검정의 오경보는 학습/검증 구간에서 결정한다. 불합격이 곧 계측기 고장 확정이라는 뜻은 아니다. 실제 외란도 큰 혁신을 만들기 때문이다. 판단 근거: Kalman 모델 https://web.eng.ucsd.edu/~massimo/Papers_files/Kalman.pdf ; 계측기 특성화 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; rapid/gradual 모드 https://doi.org/10.1109/66.350755

## 4. (c) 문헌에서 확인된 수치·단위·적용 조건

수치의 성격을 구분한다. 계산상의 안정 영역, 논문 저자가 택한 튜닝, 실제 산업 성능 및 공개 데이터 크기는 동일한 종류의 계수가 아니다. 아래 범위는 해당 연구의 조건이며 일반적인 산업 상수로 이식하지 않는다.

| 문헌 및 수준 | 보고값 | 단위/분모 및 조건 | 전이 가능성과 제한 | 원문 URL |
|---|---|---|---|---|
| Good & Qin(2006), IEEE TSM 19(1), 78–86, 이론 | 중심 1, 반경 1의 열린 원 안에 mismatch 고유값 | 무차원 복소수; 논문의 MIMO EWMA 및 고정 유한 지연 | 모델 구조 일치 필요; 확률 지연·포화 자동 보장 아님 | https://doi.org/10.1109/TSM.2005.863211 |
| Good & Qin(2011), Industrial & Engineering Chemistry Research 50(3), 1400–1409, 이론+모의 | 지연 0–2 runs의 성능 경계 | run, MIMO EWMA와 모델 불일치 | 안정성 외 성능 검문 필요; 다른 지연에 대한 이 논문의 수치 보간은 금지 | https://doi.org/10.1021/ie1008053 |
| Ai et al.(2011), IFAC World Congress, 이론+모의 | Poisson 평균 1, 10,000개 생성; 예시 안정 영역은 최대 지연 2 runs | run 지연; 논문은 지연 제약을 적용해 전이를 구성하고 꼬리 모드를 절단 | 실측 지연 분포가 아님; 실제 꼬리 지연을 삭제하여 보증해서는 안 됨 | https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf |
| Gong et al.(2016), IEEE TSM 29(1), 9–16, 이론+사례 | mismatch >4/3일 때 지연 증가에 따른 가중치 허용 영역 축소 | 무차원 감도비, 해당 dEWMA 구조 | 다른 제어 구조의 감도 허용한계가 아님; 전문 세부 계수는 not found | https://doi.org/10.1109/TSM.2015.2504951 |
| Fan et al.(2012), J. Process Control 22, 823–828, 모의 | 고정 실제 지연 1, 추정 0/1/2; RLS λ_f=0.85, dEWMA ω_1=0.2775, ω_2=0.0225 | run 및 무차원; 목표·절편 0, gain ratio 1, 잡음 N(0,1²); 200 runs × 200 cycles; 드리프트 예시 ±0.1, ±0.5, ±1, ±1.5, ±2, ±2.5, ±3 단위/run | 물리 nm로 바꿀 근거 없음; 동일 하나의 튜닝 자유도 비교 | https://qlab.ieda.ust.hk/upload/paper85.pdf |
| Fan et al.(2012), 동일 모의 | 100 runs, 지연 0→1→2, EWMA ω=0.7, RLS λ_f=0.8; 500 runs, 지연 후보 {0,1,2,3,4}를 25 runs마다 변경 | run 및 무차원; 논문 Fig.2, Tables 3–4 | 지연이 매 run 급변하거나 다른 외란이 있을 때 추가 검문 필요 | https://qlab.ieda.ust.hk/upload/paper85.pdf |
| Su et al.(2008), J. Process Control 18, 266–276, 모의 설계 사례 Example 4.3 | 목표 100 Å, 규격 ±25 Å, IMA θ=0.4, 혁신분산 24 Å²(식의 차원), 성능지수 2.87; 매 wafer 계측 시 D_eff≤4, D_eff=1이면 N_s≤5 | Å, Å², run 및 sampled-run; 완전 모델, 3σ 설계 기준 | N_s=5에서 논문 예시의 감도비 0.61–1.42 조건. 실제 팹 규격이나 검사율 일반 기준 아님 | https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://scholars.lib.ntu.edu.tw/server/api/core/bitstreams/b57c653e-9975-479d-a68f-822330495da6/content |
| Chen & Guo(2001), IEEE TSM 14(1), 11–19, CMP 예측 사례 | EWMA, dEWMA, age-based dEWMA 예측 MSE 각각 191.683, 178.484, 158.163; 저자 표의 개선율 6.88%, 17.48% | 논문 Table I의 제거율 예측오차 제곱 척도, 물리 단위 및 정확한 평가점 분모는 이번 열람에서 not found; disc 1 모델로 다른 disc 예측, 4 discs의 그래프 | 폐루프 OOS 개선율이 아님; 원시 수치 로그 not found | https://www.ie.ntu.edu.tw/dr_chen/Files/Publication/Age-based.pdf ; https://doi.org/10.1109/66.909650 |
| Sachs, Hu & Ingolfsson(1995), IEEE TSM 8(1), 26–43, 산업 적용 | 외란 뒤 rapid mode 3 runs 이내 복구; gradual mode의 변동이 역사자료 대비 2.7배 감소했다고 보고 | run 및 변동비; 실리콘 에피택시 배럴 반응기; 정확한 표본 수·변동 척도·지연 이력은 이번 초록에서 not found | 다른 외란과 지연의 보장값 아님 | https://doi.org/10.1109/66.350755 ; https://ieeexplore.ieee.org/document/350755/similar |
| Bode, Ko & Edgar(2002), IFAC World Congress, 393–398; 2004 Control Engineering Practice 12(7), 893–900, 산업 적용 | 수동 대비 제어 masking operation의 평균 최대 위치 오차 43% 감소; 허용 오차 대비 약 90%→51%; LMPC와 동시 개선에 따른 EWMA 대비 평균 overlay error 9% 개선 | 오버레이 오차의 상대비; AMD Fab 25의 장기간 전후 비교; EWMA 단계 23개월, LMPC 1년 이상 | 여러 개선이 함께 시행됨. OOS 로트 비율, 지연 분포, 보정 원시 로그 not found | https://skoge.folk.ntnu.no/prost/proceedings/ifac2002/data/content/01480/1480.pdf ; https://doi.org/10.1016/S0967-0661(03)00154-0 |
| NIST/SEMATECH Engineering Statistics Handbook, EWMA 관리도 | 통상 λ=0.2–0.3, 0.15도 사용 | 무차원; 관리도 민감도 설정이며 폐루프 제어기 튜닝이 아님 | R2R controller의 기본값으로 그대로 정당화할 수 없음 | https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc2211.htm ; https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc314.htm |

Fan 등의 표는 특히 주의가 필요하다. 추출된 Table 4의 b=3, EWMA 항목은 MSE 1.9525, Mean 2.5087을 표시한다. 목표 0에 대한 동일 자료의 평균제곱오차라면 $E[e^2]\ge E[e]^2$이어야 하나 $2.5087^2\approx6.29>1.9525$이다(본 보고서 계산). 따라서 표의 MSE가 실제 어떤 방식으로 계산되었는지 또는 표기/추출 오류인지 독립 확인하기 전 해당 수치를 목표 MSE와 동일시하지 않는다. 원시 데이터·평가지표 계산코드: **not found**. 출처: https://qlab.ieda.ust.hk/upload/paper85.pdf . 이 논문의 이론식, 실험 지연 설정과 저자의 조건부 비교 결론은 별도로 인용한다.

### 4.1 이식 전에 직접 측정해야 하는 파라미터

| 항목 | 단위 | 독립 식별 계획(제안) | 공개 범위 확인 |
|---|---|---|---|
| B, $\hat B$, 공분산/불확도 | nm/s, nm/W 등 | 승인된 레시피 주변 DOE, 반복·블록화, 보정값이 아닌 실제 입력과 독립 품질값 회귀 | 특정 TAKT 공정에 대한 유효 범위 not found |
| 드리프트 δ | nm/run, nm/h, nm/wafer | 동일 레시피를 유지한 실험, 장비 사용 나이와 독립 측정 | 공개 일반 범위 not found |
| 공정 잡음 $\sigma_p$ | nm | 동일 조건의 별도 로트 반복 | 공정 독립적 상수 not found |
| 측정 오차 $\sigma_m$ 및 bias | nm | 동일 시편 반복/교차 계측, 교정 전후, 추적성 및 불확도 기록 | 장비·계측 계획별 값 not found |
| 샘플링 주기 및 지연 | run, s, 분 | 종료·계측·공개 시각의 원시 로그, 95/99 분위수와 최대값 및 결측 원인 | 실제 현장 공통 분포 not found |
| 정비 회복률, 정비 시간 | nm 또는 무차원, s | 부품 교환/정비 전후 독립 계측 및 작업 시간 | 공정 공통 분포 not found |
| 레시피 제한 및 변경량 | s, W, Pa 등 | 장비 사양과 제품 공정창, 승인된 제조 레시피 | 실제 시뮬레이터 해당 제한 not found |

독립 식별 계획은 본 보고서 제안이다. 기초 근거: Ai 등(2011)에서 사전 DOE 감도 식별, https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf ; NIST 계측기 연구 및 추적성, https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.nist.gov/metrology/metrological-traceability ; SEMI RAM 상태, https://www.semi.org/en/Standards/CTR_031244

### 4.2 논쟁 및 비이식 영역

- [확립] 명목 선형 모델의 동차 안정성은 증명 가능하다. [조건부] 제한된 지연과 gain mismatch에서 설계된 증명을 비선형 레시피 응답, chamber switching, 유지보수 점프, 측정기 편향 및 선택적 검사에 확대하는 것은 근거 부족. https://doi.org/10.1109/TSM.2005.863211 ; https://doi.org/10.3182/20110828-6-IT-1002.01041
- [조건부] RLS가 언제나 dEWMA보다 우월하다는 근거는 없다. Fan 등은 단일 튜닝 인자 조건의 비교와 두 가중치를 별도로 조정하는 경우를 구분한다. https://qlab.ieda.ust.hk/upload/paper85.pdf
- [조건부] 더 빈번한 계측이 경제성까지 늘 좋다는 주장은 지연·검사 비용 및 자원 병목을 무시한다. Su 등은 품질 제약 내에서 샘플 주기와 허용 지연을 공동 설계한다. https://doi.org/10.1016/j.jprocont.2007.07.005
- [조건부] virtual metrology를 물리 측정과 같은 독립 기준으로 사용할 수 있다는 일반 근거는 not found. 예측값은 같은 공정 센서나 모델에 의존할 수 있으므로 검증된 물리 계측과 별도로 취급할 것을 제안한다. https://doi.org/10.1007/978-1-4471-5102-9_255-1 ; https://www.nist.gov/metrology/metrological-traceability
- [제안] 입력 한계, 장시간 결과 미도착, 감도 부호 반전, 강한 포화, 장비 컨텍스트 미식별, 정비 직후 비정상 전이, 기준계측 미검증은 모델 적용 범위를 벗어난 것으로 분류하고 보정 보류·재식별 대상으로 한다.

## 5. (d) 공개 검증 자료 조사

### 5.1 검증 자료의 최소 요구 사항

실제로 정책을 비교하려면 한 로트에서 과거에 알 수 있었던 정보, 실제 적용한 행위, 실제 관측 결과의 연결이 필요하다. 다음은 본 보고서의 데이터 요구 계약이며, 자료를 검색할 때 사용한 기준이다. 원천 연구 근거: https://doi.org/10.1109/TSM.2005.846819 ; https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

필수 식별자/시간: lot_id, wafer_id, run_id, product, process_step, tool_id, chamber_id, recipe_version, actual_recipe, recipe_commit_time, process_start/end, measurement_id, sample_sites, acquisition_time, publication_time, controller_version, proposed/applied correction, applied_decision_time, prior state, target/LSL/USL, metrology_tool/calibration_version, reference_measurement/uncertainty, maintenance_id/type/start/end/qualification, intervention_reason, rework/scrap/hold/disposition.

실제 생산 폐루프에 대한 반사실 비교에는 관측 자료만으로는 충분하지 않다는 것은 본 설계의 인과적 제한이다. 과거 로그에 없던 입력을 주었을 때의 결과는 관측되지 않았기 때문이다. 실제 로그로는 우선 당시 정책의 동작과 측정 결과를 재현한다. 새로운 레시피 정책의 효과는 별도의 검증된 물리 모델, 승인된 실험, 또는 정책별 비교 실험이 필요하다.

### 5.2 자료별 평가

| 공개 자료 / 1차 제공처 | 확인한 항목 | 접근 조건 및 제약 | T109 사용 판정 |
|---|---|---|---|
| PHM Society 2016 CMP Data Challenge; Nicholas Propes·Justinian Rosca(대회 운영), Annual Conference of the PHM Society 2016 | wafer_id·stage A/B·machine·chamber; 공정 중 기록 25개 필드, usage/pressure/flow/rotation 등; 별도 wafer-stage 평균 제거율 라벨은 전후 두께 측정에서 계산 | 공개 대회 종료, train/test/validation 및 정답 공개 안내. 보호를 위한 비공개 스케일 적용. 범용 오픈 재배포 라이선스 및 실측 감도 단위는 not found. 원본 ZIP은 링크 안내까지만 확인, 이번 조사에서 다운로드·해시 검증 안 함. | 장비 마모·제거율 예측 및 독립 공정 후 결과 후보; 실제 적용 보정 명령/로트 계측 공개 시각 not found. 폐루프 검증 불가 |
| Sayyed, Seifert, Zieger, Schwarzenberg, Deshmukh, Haase, Langer(2025), Zenodo, BOSCH plasma etching v1 | OES 185–884 nm, 3648 channels, 25 Hz; 31개 장비 변수 5 Hz; 식각 전후 산화막 두께와 step-height 공간 계측(9 및 89 points); 컨디셔닝 조작 조건 | Zenodo 공개 레코드, CC BY 4.0(대학 서지 확인); 7.9 GB로 안내. NetCDF 및 CSV, 문서와 Python 예제. 원시 파일 다운로드 안 함; 상세 페이지 재열기 429. | T109의 실물 식각·컨디셔닝 조건·독립 계측 부분 검증에 우선. R2R 보정 명령과 공개 시각 not found. 효과 자체도 제공자가 inconclusive로 표시 |
| McCann & Johnston(2008), UCI SECOM | 1,567 생산 엔티티, 591 features(공식 설명 기준), 104 fail; pass/fail 및 검사시점 timestamp, 결측 | CC BY 4.0. 공식 페이지와 파일 설명 확인. 실제 로트/챔버·레시피·감도·연속 목표값·원인 라벨이 명확한 공개 스키마 not found | FDC·검사 결측 처리 또는 분류 실습. R2R 폐루프 검증 불가 |
| Chen & Guo(2001) CMP | 4개 disc 제거율 변화 그래프, pad change 표시, disc 1 모델로 disc 2 등 예측 | 공개 대학 PDF. 실제 시계열 원자료와 correction commands 다운로드 not found. | 노화 모델/유지보수 epoch 필요성 근거, 정량 실험 복제는 제한 |
| Wang et al.(2005) STI 식각 | RLS/EWMA 지연 분석 및 산업 예 보고 | 출판사 초록/대학 서지 확인; 완전한 공개 로트 로그 not found | 알고리즘 설계 참고, 독립 재실행 데이터로는 불충분 |
| Bode et al.(2002/2004) AMD overlay | 현장 정책 전후 성능·성능 평가 방식, 8 manipulated / 8 controlled variables는 2004 저널 본문 요약에 보고 | 공개 IFAC 전문, 저널 초록/본문 미리보기; 실물 로트별 레시피·보정·독립 측정 타임스탬프 원자료 not found | 실제 도입 가능성 근거. 효과율 이식 및 반사실 비교 금지 |

자료 원문 URL:

- PHM Society 대회 공지 및 데이터 링크: https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/
- PHM 2016 원 공고(스키마와 보호 스케일): https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf
- 공고에 기재된 train/test ZIP 링크(직접 다운로드 성공은 확인하지 못함): https://www.dropbox.com/s/1ihr7wkmrj7nfyw/2016%20PHM%20DATA%20CHALLENGE%20CMP%20DATA%20SET.zip?dl=0
- BOSCH dataset: https://zenodo.org/records/17122442 ; https://doi.org/10.5281/zenodo.17122442 ; TU Chemnitz 원소속기관 서지 및 라이선스: https://www.archiv.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040
- SECOM 원제공처: https://archive.ics.uci.edu/dataset/179/secom ; https://doi.org/10.24432/C54305
- CMP age-based 원문: https://www.ie.ntu.edu.tw/dr_chen/Files/Publication/Age-based.pdf
- STI RLS: https://doi.org/10.1109/TSM.2005.846819
- AMD overlay: https://skoge.folk.ntnu.no/prost/proceedings/ifac2002/data/content/01480/1480.pdf ; https://doi.org/10.1016/S0967-0661(03)00154-0

### 5.3 부분 검증의 재현 절차

**PHM CMP**: wafer-stage로 라벨과 공정 시계열을 결합한다. 같은 wafer의 여러 시간 행을 같은 분할에 둔다. 시간/장비/소모품 사용 구간을 기준으로 train/validation을 분리하고, test/validation 정답으로 튜닝하지 않는다. 예측 removal rate의 RMSE는 제공 라벨 척도로 명시한다. 제공자 스케일을 모르는 상태에서 실제 nm/s 감도나 유지보수 비용으로 해석하지 않는다. 사용량 리셋은 정비 후보 시점이지 확정 개입 라벨이 아니다. 원제공처 https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf

**BOSCH 식각**: 먼저 제공자가 정의한 conditioning block과 wafer ID, 공정 신호 및 공간 측정의 결합을 검증한다. 독립 참조 산출물은 공개 문서에 정의된 step-height/막두께 측정을 우선한다. 한 conditioning block/날짜 또는 lot 전체를 홀드아웃하고, 동일 wafer의 공간점이 양쪽 분할에 나타나지 않게 한다. 특정 공정 변수의 인과 감도 식별 가능 여부는 실제 설계 조작과 반복 수를 확인한 다음 판정한다. 제공자가 컨디셔닝 효과를 확정하지 못했으므로 데이터를 정비 성공의 정답지로 바꾸지 않는다. 원제공처 https://zenodo.org/records/17122442

**SECOM**: 이진 라벨은 원인 라벨이 아니다. 평가 단위는 공식 제공 production entity로 명시하고, 기록상의 timestamp가 해당 검사시점임을 고려한다. 제품/공정/챔버와 적용 레시피가 명시되지 않으면 레시피 제어 검증에서 제외한다. 원제공처 https://archive.ics.uci.edu/dataset/179/secom

결론: 실제 보정 이력까지 있는 공개 ground-truth benchmark는 **not found**. 부분 데이터만으로 새로운 제어기의 실제 공정 안정성이 확인되었다고 주장하지 않는다.

## 6. (e) 재현 가능한 폐루프 비교 — 자체 합성 실험 및 결과

### 6.1 설계 및 가정

이 절은 외부 논문 결과를 인용한 것이 아니라 본 채팅에서 직접 실행한 합성 수치실험이다. 방정식과 방법론의 근거는 3절에 인용한 Good/Qin, Fan, Sinopoli 및 NIST 문헌이며, 모든 아래 수치는 시험용 가정 또는 첨부된 코드의 출력이다. 실제 식각 장비의 허용 범위·측정된 coefficients가 아니다. 외란 뒤 과도응답, 측정기 편향에 의한 잘못된 제어, 지연 중 결과 사용 가능성의 반례를 재현하는 용도다.

$$
y_k^*=100+B u_k+z_k+w_k,\qquad m_k=y_k^*+g_k+v_k
$$

여기서 $y,m$는 nm, u는 기준 대비 초, B는 nm/s, z는 실제 외란(nm), g는 계측 편향(nm), $w\sim N(0,0.2^2)$ nm는 공정 잡음, $v\sim N(0,0.3^2)$ nm는 계측 잡음. 잡음들은 시드별 공통으로 생성한다. 목표 100 nm, 규격 98.5–101.5 nm. 100개 로트(k=0…99), 외란 발생 k=40, 외란 후 60개 로트 평가. 계측 결과는 $A_j=j+1+d_j$에서만 공개한다. 마지막까지 결과 미도착 로트도 참값 판정에 포함한다.

| 항목 | 기준/개발 조건(dev) | 독립 홀드아웃(heldout) | 계측기 편향 반례(gauge) |
|---|---|---|---|
| 시드(각 100개) | 0–99 | 1000–1099 | 2000–2099 |
| 실제 감도 B (nm/s) | 1.0 | 1.2 | 1.2 |
| 추정 감도 (nm/s) | 1.0 | 1.0 | 1.0 |
| 지연 d (run) | 1 고정 | 각 로트 0–4 균등 정수 | 홀드아웃과 같은 분포 |
| 샘플링 | 전량 | 독립 Bernoulli(0.8) | 독립 Bernoulli(0.8) |
| 실제 외란 z, k≥40 | +4 nm | +4+0.12(k-40) nm | 0 |
| 계측 바이어스 g, k≥40 | 0 | 0 | +4 nm |
| 실제 개입 | 물리 오프셋 step | 물리 step+drift, 모델 불일치, 불규칙 지연 | 측정기 변화만, 물리 공정 정상 |

모든 팔 공통: $-12\le u\le12$ s, 로트 간 변경량 최대 2 s, 초기 보정 0. 기준팔의 EWMA는 도착한 결과의 원래 u를 빼고 각 결과를 한 번만 반영한다. 튜닝은 후보 실행 결과에 맞춰 재조정하지 않았다. 별도 개발 조건과 홀드아웃 시드 및 외란 패턴을 사전에 구분하여 코드 작성 후 실행했다. 이 홀드아웃은 실제 팹의 외부 데이터가 아닌 합성 분포 변경 검문이다.

| 팔 | 이름 | 정책 |
|---|---|---|
| A | hold (무보정 기준) | u=0 고정. 공정 hold 정지가 아니라 레시피 보정 미실시 |
| B | ewma (기본 R2R 기준) | 도착 순으로 $\hat a\gets0.7\hat a+0.3(m_j-100-\hat B u_j)$; 새 결과 없으면 추정 유지 |
| C | kalman (사건시간 추세 후보) | 도착한 결과를 원래 로트 순서에 넣고 필터를 재실행, 현재 오프셋 예측으로 보정. 초기 P=diag(1,0.1²), Q=diag(0.35²,0.06²), R=0.2²+0.3² nm²; 상태 단위 nm, nm/run |

C는 실제 감도 불일치 및 계측기 편향을 완벽하게 모델링하지 않은 의도적인 단순 후보이다. 별도의 bias 교정, shock reset, 혁신 제한 및 유지보수 검문은 **이번 실행에 포함하지 않았다**. 이 기능이 이미 효과적으로 구현됐다고 주장하지 않는다.

### 6.2 성능 지표와 분모

외란 발생 k_0=40, 평가 끝 K=99, n=60. 독립 참값으로 $e_k=y_k^*-r$ (nm)라고 한다.

$$
O^-=\max(0,\max_{k_0\le k\le K}(-e_k)),\qquad O^+=\max(0,\max_{k_0\le k\le K}e_k).
$$

단위 nm. 양의 물리 step에 대한 반대 방향 과도응답은 $O^-$로 정의한다(음의 외란이면 부호 반전). 초기 외란 크기 자체와 반대 방향 초과보정을 분리하는 것이 목적이다. 규격 초과 손실은 방향과 무관하게 아래로 집계한다.

$$
N_{\rm OOS}=\sum_{k=k_0}^{K}\mathbf1(y_k^*<LSL\ \lor\ y_k^*>USL),\qquad f_{\rm OOS}=\frac{N_{\rm OOS}}{n}.
$$

$$
\mathrm{RMSE}=\sqrt{\frac1n\sum e_k^2},\quad \bar e=\frac1n\sum e_k,\quad TV_u=\sum_{k=0}^{K}|u_k-u_{k-1}|,\quad u_{-1}=0.
$$

N_OOS는 로트 수, f는 무차원 비율, RMSE와 평균은 nm, TV는 s(전체 100개 로트에 대한 누적 변경량). 끝 10개 로트 OOS 수도 별도 집계한다. overshoot와 OOS는 본 보고서의 사전 지정 지표이며 관리한계와 제품 규격을 혼동하지 않는다. 평가에 쓰이는 독립 계측의 근거: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; 규격 기반 성능 검문의 근거: https://doi.org/10.1016/j.jprocont.2007.07.005

### 6.3 재현 코드(실제로 실행)

Python 3 + NumPy, 별도 데이터 다운로드 불필요. 난수는 numpy.random.default_rng(seed)이며 공통 외란/계측 잡음과 샘플링을 동일 시드로 생성한다. 표의 수치는 아래 코드에서 나온 출력이다. 제어기는 공개된 residual만 읽으며 이전 lot의 물리 결과를 바꾸지 않는다.

~~~python
import numpy as np
from math import sqrt

N=100; K=40; TARGET=100.; LIMIT=1.5; BHAT=1.
R=.2**2+.3**2
F=np.array([[1.,1.],[0.,1.]])
Q=np.diag([.35**2,.06**2])
P0=np.diag([1.,.1**2])
H=np.array([1.,0.]); I=np.eye(2)
ARMS=('hold','ewma','kalman')

def scenario(name, seed):
    rng=np.random.default_rng(seed)
    w=rng.normal(0,.2,N)
    v=rng.normal(0,.3,N)
    if name=='dev':
        b=1.; d=np.full(N,1)
        sample=np.ones(N,dtype=bool)
        z=np.where(np.arange(N)>=K,4.,0.)
        bias=np.zeros(N)
    elif name=='heldout':
        b=1.2; d=rng.integers(0,5,N)
        sample=rng.random(N)<.8
        z=np.where(np.arange(N)>=K,4.+.12*(np.arange(N)-K),0.)
        bias=np.zeros(N)
    elif name=='gauge':
        b=1.2; d=rng.integers(0,5,N)
        sample=rng.random(N)<.8
        z=np.zeros(N)
        bias=np.where(np.arange(N)>=K,4.,0.)
    return b,d,sample,z,bias,w,v

def run(name,seed,arm):
    b,d,sample,z,bias,w,v=scenario(name,seed)
    u=np.zeros(N); y=np.zeros(N); m=np.zeros(N)
    a=0.; seen={}; arrivals={}
    for k in range(N):
        # Only events released before this recipe decision are read.
        for j in sorted(arrivals.get(k,[])):
            seen[j]=m[j]-TARGET-BHAT*u[j]
            if arm=='ewma':
                a=.7*a+.3*seen[j]
        if arm=='kalman':
            # Replay ONLY observations already received, at their
            # original lot times. Never recompute old physical outputs.
            x=np.zeros(2); P=P0.copy()
            for j in range(k):
                if j in seen:
                    V=H@P@H+R
                    G=P@H/V
                    x=x+G*(seen[j]-H@x)
                    A=I-np.outer(G,H)
                    P=A@P@A.T+R*np.outer(G,G)
                x=F@x; P=F@P@F.T+Q
            a=x[0]
        if arm!='hold':
            prev=u[k-1] if k else 0.
            u[k]=np.clip(np.clip(-a/BHAT,prev-2.,prev+2.),
                         -12.,12.)
        y[k]=TARGET+b*u[k]+z[k]+w[k]
        m[k]=y[k]+bias[k]+v[k]
        if sample[k]:
            arrivals.setdefault(k+1+int(d[k]),[]).append(k)
    e=y[K:]-TARGET
    return np.array([
        np.maximum(0,-e.min()),              # opposite-side overshoot
        np.sum(abs(e)>LIMIT),                # all actual OOS lots
        np.sqrt(np.mean(e**2)),              # RMSE of true product
        np.mean(e),                         # mean deviation
        np.sum(abs(np.diff(np.r_[0.,u]))),    # total recipe moves
        np.sum(abs(e[-10:])>LIMIT)           # last 10 lots OOS
    ])

for name,seeds in [('dev',range(0,100)),
                   ('heldout',range(1000,1100)),
                   ('gauge',range(2000,2100))]:
    print(name)
    results={arm:np.array([run(name,s,arm) for s in seeds])
             for arm in ARMS}
    for arm,a in results.items():
        print(arm,np.round(a.mean(axis=0),4),
              'OOS total',int(a[:,1].sum()))
    diff=results['kalman']-results['ewma']
    mu=diff.mean(axis=0)
    se=diff.std(axis=0,ddof=1)/sqrt(len(seeds))
    print('paired',np.round(mu,4),'95% approx',
          np.round(np.vstack((mu-1.984*se,mu+1.984*se)),4))
~~~

### 6.4 실행 결과

각 행은 100개 시드에서 시드별 지표를 계산한 뒤 평균한 값이다. OOS 합계는 각 팔의 외란 후 6,000개 생산 로트 전체를 분모로 한다. 반대 방향 overshoot 평균은 각 시드의 최대 음의 오차를 평균한 수치이다. 표의 수치는 모두 위 코드의 직접 실행 결과(반올림)이며 출판물 측정치가 아니다.

| 조건 | 팔 | 평균 반대 overshoot nm | OOS 평균 개/60 | OOS 합/6000 | OOS % | 평균 RMSE nm | 평균 편차 nm | TV_u s | 끝 10 OOS 평균 개 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dev | A hold | 0.0000 | 60.00 | 6000 | 100.00 | 4.0057 | 4.0009 | 0.0000 | 10.00 |
| dev | B ewma | 0.5185 | 4.25 | 425 | 7.08 | 0.9163 | 0.2855 | 12.1364 | 0.00 |
| dev | C kalman | 1.3882 | 3.29 | 329 | 5.48 | 0.9024 | 0.0316 | 33.2313 | 0.01 |
| heldout | A hold | 0.0000 | 60.00 | 6000 | 100.00 | 7.8270 | 7.5426 | 0.0000 | 10.00 |
| heldout | B ewma | 0.0745 | 6.80 | 680 | 11.33 | 1.2655 | 0.9162 | 11.7971 | 0.00 |
| heldout | C kalman | 2.0460 | 5.53 | 553 | 9.22 | 1.1093 | 0.1093 | 29.0302 | 0.04 |
| gauge | A hold | 0.4594 | 0.00 | 0 | 0.00 | 0.1959 | 0.0006 | 0.0000 | 0.00 |
| gauge | B ewma | 4.5819 | 56.22 | 5622 | 93.70 | 3.7858 | -3.6546 | 8.7994 | 10.00 |
| gauge | C kalman | 6.4625 | 57.14 | 5714 | 95.23 | 4.1188 | -3.9547 | 26.8572 | 10.00 |

paired 차이는 C−B이고 음수일수록 OOS, RMSE, overshoot 및 TV에 유리하다. 시드별 차이의 표본표준편차를 $s_\Delta$로 하여 근사 95% CI를 $\bar\Delta\pm1.984s_\Delta/\sqrt{100}$로 계산했다(자유도 99의 t 계수 근사). 단위와 분모는 위 표와 같다. 구간은 각 지표별 기술적 구간이며 동시 추론이나 실제 공정 모집단의 추론이 아니다.

| 조건 | OOS 차이, 로트/시드 [95% 근사 CI] | overshoot 차이 nm [CI] | RMSE 차이 nm [CI] | TV_u 차이 s [CI] |
|---|---|---|---|---|
| dev | -0.96 [-1.129,-0.791] | +0.8697 [0.8094,0.9300] | -0.0139 [-0.0222,-0.0056] | +21.0949 [20.7434,21.4464] |
| heldout | -1.27 [-1.8086,-0.7314] | +1.9716 [1.8493,2.0938] | -0.1562 [-0.1840,-0.1284] | +17.2330 [16.7406,17.7255] |
| gauge | +0.92 [0.7058,1.1342] | +1.8806 [1.6921,2.0692] | +0.3330 [0.3050,0.3610] | +18.0578 [17.4436,18.6719] |

해석:

1. **고정 지연:** 두 폐루프가 무보정에 비해 개선했다. C는 OOS를 감소시켰지만, 오차 반대쪽 overshoot 및 누적 레시피 변경량이 증가했다. 평균 RMSE 개선폭은 작다.
2. **홀드아웃:** C는 B보다 OOS 127개/6,000개를 줄였다(2.12 percentage points). 그러나 평균 반대 방향 최대 편차는 약 2.05 nm로 시험용 규격 반폭 1.5 nm보다 크고, B 대비 overshoot 차이 구간 전체가 양수다. 따라서 단지 OOS 평균과 RMSE가 줄었다는 이유만으로 우수 판정을 할 수 없다.
3. **측정기만 변화한 반례:** 물리 참값 기준으로 무보정은 OOS 0/6,000인데, B와 C는 각각 5,622/6,000 및 5,714/6,000을 만들었다. 원인은 시뮬레이터에 주입된 bias를 공정 오프셋으로 잘못 해석한 것이다. 제어기 관측에 의한 자체 평가가 아닌 독립 y를 사용해야 한다는 이유다.
4. 본 실험에는 실제 정비 시간이나 계측기 queue의 내생적 변화가 없다. 따라서 처리량 및 경제성 우위는 **not found**. 본 모델의 클리핑은 무한대 입력을 방지하지만 포화 내부 폐루프의 수학적 안정성 증명이 아니다.

### 6.5 사전 판정 계약 및 반증 조건

[제안] 현재 켜져 있는 실제 정책을 기준으로 삼되, 실제 저장소의 현행 R2R 구현 및 승인된 허용 마진을 이번 조사에서 열어 검증하지 않았으므로 B는 문헌형 합성 기준이다. 현행 정책과의 직접 비교 결과: **not found**.

아래는 구현팀이 실제로 실험 전에 동결할 보수적인 기본 판정 계약 예다. 숫자 마진은 현장 규격/불확도/손실함수에서 승인받아야 하므로 이번 보고서에서는 미확정이다.

- 안정성 검문: 명목 및 불일치 경계에서 선형 동차근이 단위원 밖으로 나가거나, 확률 지연 검문이 실패하면 자동 보정 승격 금지.
- 1차 성능: 홀드아웃에서 paired OOS 차이의 상한이 사전 허용한 비열등성 마진 이하이고, 개선 주장 시에는 상한이 0보다 작을 것.
- 2차 성능: 반대 방향 overshoot의 상한이 사전 안전 한계를 넘지 않고, 기준보다 허용 마진을 초과하여 악화되지 않을 것. 입력 제약 위반·지속 포화 및 회복 실패가 없어야 한다.
- 계측 반례: 독립 기준에서 제품이 안정인데 센서만 교정/편향 변동이 있을 때 불필요한 보정으로 OOS를 늘리면 기각한다.
- 경제성: 측정 및 정비 시간을 포함한 paired 품질/생산/비용 판정이 통과해야 한다.
- 재현성: 같은 정보 컷오프, seed, snapshot, controller version에서 같은 결정을 만들고 미래 자료 접근이 검출되면 결과 무효.

위 합성 후보 C는 OOS 지표에는 통과 가능성이 있지만 overshoot 증가와 gauge 반례를 보였으므로 무조건 채택 판정은 **기각**한다. 개선은 bias 확인 및 step/trend 분리, 입력 변경량·불확도 안전 검문을 새로운 팔로 등록하여 별도 홀드아웃에서 시험할 사항이다. 이 결론은 본 합성 실험의 직접 결과다.

## 7. 계측·정비 자원까지 포함한 다음 단계

[제안] 실험 축을 제어기와 검사 계획, 정비 정책으로 분리한다. 첫 시험에서는 샘플링·지연·정비를 동일하게 고정하여 제어기 차이를 비교하고, 다음 시험에서 같은 제어기에 대해 검사 정책을 변경한다. 마지막에 joint policy를 시험한다. 동일 seed를 사용하는 경우 난수 스트림은 로트·장비·원인 ID 기준으로 나누어 정책이 실행 순서를 바꿔도 외생 난수가 동일한 의미를 유지하도록 한다.

### 7.1 평가 장부

$$
f_{\rm samp}=\frac{N_{\rm production\ lots\ sampled}}{N_{\rm production\ lots\ processed}},\qquad
f_{\rm timely}=\frac{N_{\rm valid\ results\ before\ specified\ decision}}{N_{\rm measurements\ requested}}.
$$

각 로트에 복수 측정이 있는 경우 timely 분모는 측정 요청 건수, sampled 분모는 고유 생산 로트로 유지한다. 지연 시간은 공개된 결과에서 $L=t^a-f$로 계산하고 아직 미도착한 결과는 별도 right-censored 대기시간 및 개수로 표시한다. 미도착값을 0 지연으로 코딩하지 않는다.

$$
H_{\rm lost}=\sum_{\rm tools}\operatorname{duration}\left(\bigcup I_{\rm unavailable}\right)
$$

H_lost는 tool-hour 단위이며 같은 장비에서 겹치는 정비, hold, 자격 시험 불가 구간은 합집합으로 계산한다. 실제로 병목에서 잃은 생산 기회를 추정하려면 별도의 DES 비교가 필요하다. 처리율은 $N_{\rm good}/T_{\rm horizon}$ (좋은 로트/h), 가용시간 손실률은 $H_{\rm lost}/H_{\rm scheduled}$ (무차원)로 표시한다. $H_{\rm scheduled}$는 같은 평가기간의 예정 장비시간 합계이다. 이들은 이 프로젝트용 정의이지 SEMI E10의 모든 공식 지표를 재현한 식이 아니다. 장비 상태의 근거: https://www.semi.org/en/Standards/CTR_031244

$$
C=C_{\rm scrap}+C_{\rm rework}+C_{\rm metrology}+C_{\rm maintenance}+C_{\rm hold}+C_{\rm delivery}
$$

각 C는 같은 화폐 또는 게임 비용 단위. 스크랩/재작업을 중복 계상하지 않고 생산 기회 비용과 실제 직접비용을 구분한다. 총비용과 함께 OOS, good lots/h, 지연 꼬리, 유지보수별 회복률 및 독립 기준 불확도를 공개한다. 서로 다른 생산 수량의 팔을 단순 OOS 비율로만 비교하지 않는다. 기간 종료 미완 로트의 수량과 상태를 별도 보고한다.

Su 등의 검사 전략은 품질 제약과 샘플링/지연을 함께 고려할 근거를 제공하고, SEMI E10은 장비 시간·상태의 공통 정의를 제공한다. 실제 장비별 검사비·정비비·정비 손실시간에 대한 공정 공통값: **not found**. 출처: https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

### 7.2 구현·검증 단계

| 단계 | 산출물 및 판정 |
|---|---|
| P0 관측 계약 | 제품 참값과 계측 관측 분리, 로트/원래 레시피/공개 시각, 검사 계획과 기준 계측, 정비 epoch를 event log에 저장. 미래 접근 금지 테스트 |
| P1 기준형 | 동결 EWMA 구현, d=0/1 및 감도 불일치의 특성근 회귀 테스트, 결측/복수/역순 도착의 단위 테스트 |
| P2 추세 후보 | dEWMA/RLS-LT/사건시간 Kalman 중 후보 비교. 6절 코드를 포함한 합성 regression; overshoot 반례·센서 편향 반례를 그대로 보존 |
| P3 자료 연결 | PHM과 BOSCH의 실제 관측 스키마·단위·원천 체크섬·라이선스 기록. 독립 품질 기준, 지연 및 개입의 부족한 자료는 not found로 표시 |
| P4 현장 식별 | 승인된 DOE와 교차 계측, 정비 전후 기준, 레시피 제약의 실제 단위. 현행 정책 기준판 동결 |
| P5 생산 판정 | 동결 조건과 홀드아웃 seed, OOS/overshoot/회복시간/처리량/비용의 paired 검문. 전제 불충족이면 observe-only 유지 |

홀드아웃에는 개발 중 본 적 없는 장비나 제품/레시피 가족, 정비 epoch, 지연 폭주와 측정기 편향 유형을 포함한다. 단순 랜덤 row split 대신 그룹/시간 분할을 제안한다. 동일 로트에 여러 웨이퍼 및 위치가 있다면 최상위 독립 단위에서 효과와 불확도를 추정한다. 실제 공정의 홀드아웃 수, 임계값, 기준 장비 및 사전 마진은 **not found**이며 구현팀의 결정이 필요하다.

## 8. 참고문헌, 조사 한계 및 최종 권고

### 8.1 주요 1차·권위 문헌 목록

1. Ingolfsson, A.; Sachs, E. (1993). Stability and Sensitivity of an EWMA Controller. Journal of Quality Technology, 25(4), 271–287. https://doi.org/10.1080/00224065.1993.11979473
2. Sachs, E.; Hu, A.; Ingolfsson, A. (1995). Run by run process control: combining SPC and feedback control. IEEE Transactions on Semiconductor Manufacturing, 8(1), 26–43. https://doi.org/10.1109/66.350755
3. Moyne, J.; del Castillo, E.; Hurwitz, A. M. (eds., 2001 copyright). Run-to-Run Control in Semiconductor Manufacturing. CRC Press. https://www.routledge.com/Run-to-Run-Control-in-Semiconductor-Manufacturing/Moyne-Khan-del-Castillo-Chen-Guo-Hurwitz-Moyne-Patel-Smith-Boning-Chen-Soper-Yeh-Chapple-Sokol-Chaudhry-Colt-El-Chemali-Nadeau-Parikh-Rundensteiner-Smith-White-Solakhian/p/book/9780849311789
4. Chen, A.; Guo, R.-S. (2001). Age-based double EWMA controller and its application to CMP processes. IEEE Transactions on Semiconductor Manufacturing, 14(1), 11–19. https://doi.org/10.1109/66.909650 ; https://www.ie.ntu.edu.tw/dr_chen/Files/Publication/Age-based.pdf
5. Bode, C. A.; Ko, B. S.; Edgar, T. F. (2002). Run-to-run control and performance monitoring of overlay in semiconductor manufacturing. IFAC Proceedings Volumes, 35(1), 393–398. https://doi.org/10.3182/20020721-6-ES-1901.01619 ; https://skoge.folk.ntnu.no/prost/proceedings/ifac2002/data/content/01480/1480.pdf . 저널판(2004), Control Engineering Practice 12(7), 893–900. https://doi.org/10.1016/S0967-0661(03)00154-0
6. Wang, J.; He, Q. P.; Qin, S. J.; Bode, C. A.; Purdy, M. A. (2005). Recursive least squares estimation for run-to-run control with metrology delay and its application to STI etch process. IEEE Transactions on Semiconductor Manufacturing, 18(2), 309–319. https://doi.org/10.1109/TSM.2005.846819
7. Good, R. P.; Qin, S. J. (2006). On the stability of MIMO EWMA run-to-run controllers with metrology delay. IEEE Transactions on Semiconductor Manufacturing, 19(1), 78–86. https://doi.org/10.1109/TSM.2005.863211
8. Su, A.-J.; Yu, C.-C.; Ogunnaike, B. A. (2008). On the interaction between measurement strategy and control performance in semiconductor manufacturing. Journal of Process Control, 18(3–4), 266–276. https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://scholars.lib.ntu.edu.tw/server/api/core/bitstreams/b57c653e-9975-479d-a68f-822330495da6/content
9. Jin, M.; Tsung, F. (2009). Smith–EWMA run-to-run control schemes for a process with measurement delay. IIE Transactions, 41(4), 346–358. https://doi.org/10.1080/07408170802331243
10. Zhang, J.; Chu, C.-C.; Munoz, J.; Chen, J. (2009). Minimum entropy based run-to-run control for semiconductor processes with uncertain metrology delay. Journal of Process Control, 19(10), 1688–1697. https://doi.org/10.1016/j.jprocont.2009.05.004
11. Good, R.; Qin, S. J. (2011). Performance Synthesis of Multiple Input–Multiple Output (MIMO) Exponentially Weighted Moving Average (EWMA) Run-to-Run Controllers with Metrology Delay. Industrial & Engineering Chemistry Research, 50(3), 1400–1409. https://doi.org/10.1021/ie1008053
12. Ai, B.; Wong, D. S.-H.; Jang, S.-S.; Zheng, Y. (2011). Stability Analysis of EWMA Run-to-Run Controller Subjects to Stochastic Metrology Delay. IFAC Proceedings Volumes, 44(1), 12354–12359. https://doi.org/10.3182/20110828-6-IT-1002.01041 ; https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf
13. Lee, A.-C.; Pan, Y.-R.; Hsieh, M.-T. (2011). Output Disturbance Observer Structure Applied to Run-to-Run Control for Semiconductor Manufacturing. IEEE Transactions on Semiconductor Manufacturing, 24(1), 27–43. https://doi.org/10.1109/TSM.2010.2088990 ; https://ir.lib.nycu.edu.tw/bitstream/11536/25822/1/000287085900004.pdf
14. Fan, S.-K. S.; Lo, L.-C.; Chang, Y.-J.; Lin, C.-j.; Tsung, F. (2012). Prediction of time-varying metrology delay for dEWMA and RLS-LT controllers. Journal of Process Control, 22, 823–828. https://qlab.ieda.ust.hk/upload/paper85.pdf
15. Gong, Q.; Yang, G.; Pan, C.-C.; Lee, M.-S. (2016). Stability and Control Performance Analysis of Double EWMA Controller With Metrology Delay. IEEE Transactions on Semiconductor Manufacturing, 29(1), 9–16. https://doi.org/10.1109/TSM.2015.2504951
16. Bar-Shalom, Y. (2002). Update with out-of-sequence measurements in tracking: exact solution. IEEE Transactions on Aerospace and Electronic Systems, 38(3), 769–777. https://doi.org/10.1109/TAES.2002.1039398
17. Sinopoli, B.; Schenato, L.; Franceschetti, M.; Poolla, K.; Jordan, M. I.; Sastry, S. S. (2004). Kalman Filtering With Intermittent Observations. IEEE Transactions on Automatic Control, 49(9), 1453–1464. https://doi.org/10.1109/TAC.2004.834121 ; https://web.eng.ucsd.edu/~massimo/Papers_files/Kalman.pdf
18. Croarkin, C. M. (2003). NIST/SEMATECH Engineering Statistics Handbook, Chapter 2: Measurement Process Characterization. NIST. https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm
19. SEMI E10 — Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization. SEMI 공식 개요. https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization
20. PHM Society (2016). Annual Conference of the PHM Society, PHM Data Challenge CMP. https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf
21. Sayyed, M. A.; Seifert, T.; Zieger, S.; Schwarzenberg, S.; Deshmukh, A.; Haase, M.; Langer, J. (2025). A Multi-Model Dataset for BOSCH Plasma-Etching: Optical Emission Spectra, Process Parameters, and Wafer Measurements for Data-Driven Plasma Modeling. Zenodo. https://doi.org/10.5281/zenodo.17122442
22. McCann, M.; Johnston, A. (2008). SECOM. UCI Machine Learning Repository. https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom

### 8.2 남은 증거 공백과 판정

- 실제 TAKT 레시피 감도, 지연 분포, 검사기 R&R, bias/교정 라벨 및 공정별 규격: **not found**. 이번 조사는 내부 구현이나 저장소의 물리 모델을 직접 수정·검증하지 않았다.
- 공개 산업 자료에서 연속된 실제 lot-level recipe, correction history, measurement acquisition/release time, 독립 기준 측정과 정비 라벨의 동시 확보: **not found**.
- 공개 데이터의 원시 ZIP 다운로드 및 원자료로부터 계수 재추정은 수행하지 않았다. 일부 저널 전문 접근 제한과 PDF 이미지 열람 실패가 있었다. 수치를 원문 전체로 확인하지 못한 항목은 초록/공개 표의 범위로 한정했다.
- 계산 결과는 합성 검증이다. 실제 팹에서 정비 비용을 포함한 생산량 증가 및 실제 OOS 감소: **not found**.
- 판정: 계측 관측 계약·안정성 검문·재현 실험은 도입 권고. 추세 Kalman 후보의 무조건 자동 보정 채택은 기각. 보호 기능을 추가한 새 후보는 독립 데이터와 실제 기준 정책 비교 후 다시 판정한다.

### 8.3 최종 권고와 근거 URL 매핑

| ID | 구현/연구 권고 | 근거 수준 및 연결 이유 | 근거 URL(전체 주소) |
|---|---|---|---|
| T109-R01 | 제어 의사결정을 lot/wafer 단위로 고정하고 처리·계측·공개·보정 시각 및 실제 입력을 함께 보존 | 확립된 R2R 구조 및 지연 정의 | https://doi.org/10.1007/978-1-4471-5102-9_255-1 ; https://doi.org/10.1016/j.jprocont.2007.07.005 |
| T109-R02 | 참값, 검사 표본, 계측 bias·분산 및 독립 reference를 분리 | NIST 계측기 반복성/재현성/추적성 및 본 보고서 gauge 반례 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.nist.gov/metrology/metrological-traceability |
| T109-R03 | 과거 실제 레시피를 제거하는 EWMA를 기준으로 만들고 고정 지연별 특성근을 확인 | 선형 안정성 증명 및 모델 불일치 | https://doi.org/10.1080/00224065.1993.11979473 ; https://doi.org/10.1109/TSM.2005.863211 ; https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/1041.pdf |
| T109-R04 | 유효 감도 범위 및 지연 상한을 DOE와 로그로 식별하고 안정성 외 성능 경계 검사 | 고정 지연 MIMO 성능 및 샘플링 설계 | https://doi.org/10.1021/ie1008053 ; https://doi.org/10.1016/j.jprocont.2007.07.005 |
| T109-R05 | 불규칙 지연·결측·역순 도착을 별도 사건으로 기록, 동일 측정 중복 반영 금지, Markov 모드 또는 보수적 검문 | 확률적 지연의 안정성 및 사건 역순 상태추정 | https://doi.org/10.3182/20110828-6-IT-1002.01041 ; https://doi.org/10.1109/TAES.2002.1039398 ; https://doi.org/10.1109/TAC.2004.834121 |
| T109-R06 | 마모 추세가 확인되면 age-based dEWMA 또는 RLS-LT를 후보로 평가 | CMP 및 STI 연구, 시간가변 지연에 대한 모의 결과 | https://doi.org/10.1109/66.909650 ; https://doi.org/10.1109/TSM.2005.846819 ; https://qlab.ieda.ust.hk/upload/paper85.pdf ; https://doi.org/10.1109/TSM.2015.2504951 |
| T109-R07 | 계측 신뢰 검문, 급격한 shift와 gradual drift 구분, 보정 동결/공정 hold 분리 | SPC+피드백의 모드 구분, 검사 지연 우선순위, 독립 계측 | https://doi.org/10.1109/66.350755 ; https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| T109-R08 | PHM CMP 및 BOSCH 데이터를 공정 산출물 부분 검증에 사용; SECOM은 분류·결측용으로 격리 | 원데이터 스키마와 접근 조건. 완전한 R2R correction history는 not found | https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://zenodo.org/records/17122442 ; https://archive.ics.uci.edu/dataset/179/secom |
| T109-R09 | 외란 후 OOS, overshoot, 입력 변경량을 독립 참값으로 paired 비교하고 개발/홀드아웃 분리 | 성능 경계 문헌 및 본 보고서 6절 합성 결과(외부 실측 아님) | https://doi.org/10.1021/ie1008053 ; https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| T109-R10 | 정비/계측/자격시험/hold를 별도 자원 상태로 계상하고 좋은 로트 처리율·총 비용까지 비교 | SEMI 시간상태 기준 및 계측 전략의 경제성 고려 | https://www.semi.org/en/Standards/CTR_031244 ; https://doi.org/10.1016/j.jprocont.2007.07.005 ; https://skoge.folk.ntnu.no/prost/proceedings/ifac2002/data/content/01480/1480.pdf |
| T109-R11 | 사건시간 Kalman 추세 후보는 검증 모드로 제한하고 bias·overshoot 반례를 통과하기 전 자동 승격 금지 | Kalman 지연/결측 이론, 계측 신뢰 및 본 보고서 6절의 실제 실행 반례 | https://doi.org/10.1109/TAES.2002.1039398 ; https://doi.org/10.1109/TAC.2004.834121 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
