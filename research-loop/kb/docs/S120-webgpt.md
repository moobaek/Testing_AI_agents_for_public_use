---
id: S120-webgpt
question_id: S120
domain: semiconductor-processes
source: webgpt
title: 최종 전기검사의 온도·접촉 오차와 오분류
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_FINAL_TEST 행의 공정 모델·실측 연결 한계
---
# S120 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S120 연구 보고서 — 패키지 최종 전기시험의 측정불확도와 빈 배정

- 조사일: 2026-11-28
- 대상: 제조 시뮬레이터의 back-end package final electrical test (FT), 이후 mark & pack 이전의 분류 공정.
- 질문: 이산시간 제조 시뮬레이터에서 규격 근처의 오합격·오불합격, 온도 변화, 재시험 및 최종 bin 배정을 어떤 축약 모델로 표현하고 독립 계측으로 검증할 수 있는가?
- 조사 방식: 일반 웹 검색으로 국제계측 표준, 반도체 시험 논문, 제조사 사양서, 국가표준기관 비교 실험 및 공개 데이터 저장소를 탐색하고 원문 또는 공개 전문을 대조했다. Deep Research 미사용.
- 증거 표기: **확립** = 표준 정의·수학적 귀결 또는 해당 조건에서 직접 측정된 결과; **관행/사례** = 문헌 또는 제조사에 기록된 방법, 모든 공장에 적용되는 규범은 아님; **가정/권고** = 본 보고서의 구현 설계 또는 예시; **쟁점** = 일반화, 분포, 비용/위험 절충 등 아직 제품별 검증이 필요한 것. **not found** = 이번 공개 검색에서 확인되지 않은 증거이며 존재하지 않는다는 뜻은 아니다.

## 0. 결론 및 채택 판정

**온도 조건부 잠재 전기특성 + 계층적 측정오차 + 가드밴드 판정 + 재시험 상태기계**를 최소 축약 모델로 채택할 것을 권고한다. 핵심은 실제 적합 여부와 시험기 표시값 및 최종 빈을 서로 다른 상태로 보존하는 것이다. 이 구성은 JCGM 106:2012의 적합성 판단과 조건부/결합 확률 구조, JCGM 100:2008의 불확도 산정, 그리고 Sandra Healy, Michael Wallace, Eamonn Murphy (2009), *Quality and Reliability Engineering International*, 25:717–730의 반도체 시험 한계·온도 상관 모델을 조합한 **구현 제안**이지, 검증 완료된 특정 양산 FT 디지털 트윈이 아니다. 근거: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1002/qre.1001 ; 공개 논문 전문 https://www.academia.edu/21501390/Mathematical_modelling_of_test_limits_and_guardbands

| 질문 | 조사 판정 |
|---|---|
| (a) 공정 경계 및 측정 | 채택 가능: 제품 규격, 제조 시험 한계, 시험 온도, 개별 DUT 식별, 계측 오차와 유효성 기록 분리 |
| (b) 지배식 | 채택 가능: 정규 CDF 기반 조건부 합격확률, 결합분포 적분, 가드밴드, 재시험 이력. 정규성은 검증할 가정 |
| (c) 계수 | 부분 확인: 공개 장비 성능 한계, 특정 GaN 소자의 온도계수·반복 산포, 기준기 교정 계수. 실제 FT의 보편적인 측정오차 표준편차·공분산·소켓 편향은 not found |
| (d) 참조 실험 | 부분 확인: BIPM의 일련번호 있는 전압표준기 측정표 및 불확도 예산, GaN 패키지의 온도별 반복 측정 그림·통계. 동일 양산 DUT의 온도별 개별 원시값+ATE/기준계 불확도+실제 bin의 완전한 공개 결합 자료는 not found |
| (e) 검증 | 수학·소프트웨어 검증과 공개 대리 실험 및 봉인된 실제 FT 검증을 분리. 실제 FT 예측 성능의 독립 합격은 아직 미실시 |

권고 구현 상태: **model candidate / equation verified by derivation / product parameters uncalibrated / end-to-end validation pending**. 제조 공정 물리 정확도 검증 완료로 승격하지 않는다.

## 1. (a) 공정의 경계, 측정량, 입력/출력

### 1.1 공정 경계와 기본 가정

[가정/권고] 시작은 몰딩 등 패키지 조립을 마친 개별 DUT(device under test)가 시험 셀에 도착할 때, 종료는 시험 프로그램에서 유효한 최종 soft bin을 산출하고 핸들러에서 hard bin/물리적 분류 경로가 확정될 때이다. 이 공정은 정상 시험에서는 물질 조성을 바꾸는 모델이 아니라 **품질 정보와 분류 상태를 바꾸는 사건**으로 다룬다. 시험 중 영구 변화(과전류·과열·접촉 손상·트림·프로그래밍)가 있으면 별도의 상태전이로 모델링한다. 앞 공정에서 넘어온 잠재 결함과 실제 전기특성은 재시험마다 다시 추첨하지 않는다. 데이터 구조 근거: STDF V4–2007 Specification, pp. 30–37의 MIR/PIR/PRR 및 기록 구조 https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf ; 다온도 시험의 결합 빈 산출 사례(특허의 구현 설명이며 보급률 증거 아님) https://patents.google.com/patent/US10386405B2/en

[가정] 첫 모델은 안정된 측정조건에서 하나의 연속형 전기특성(예: 출력전압, 누설전류, 저항, 전파지연)을 판정한다. 후속 모델에서는 여러 항목 및 온도, 기능시험, 타임아웃, 비정상 접촉, 중단 상태를 추가한다. 실제 시험 순서와 온도 및 시간은 제품별 레시피 입력으로 받는다. 모든 양산 제품이 냉·상온·고온을 동일하게 시험한다는 가정은 하지 않는다. Healy et al. (2009) §1, §3는 단일 온도 생산시험과 별도 온도 특성화의 경우를 다룬다. https://doi.org/10.1002/qre.1001 ; https://www.academia.edu/21501390/Mathematical_modelling_of_test_limits_and_guardbands

### 1.2 직접 계측 및 자료 계약

| 필드/단위 | 의미와 계측 방법 | 증거/근거 URL |
|---|---|---|
| L_j(T,c), H_j(T,c), 해당 측정량의 단위 V/A/Ω/s 등 | 제품 데이터시트의 하한·상한, 규격 버전 및 명시된 전원·부하·시험 방법. 설계 보증과 전수 생산시험 한계를 구분. 규격 자체는 확률로 추정하는 계수가 아님 | https://www.ti.com/lit/ds/symlink/lm35.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| a_L,j, a_H,j, 같은 단위 | 현재 ATE 시험 프로그램의 합격 하한·상한. 프로그램 및 변경 이력에서 직접 추출; 데이터시트 한계와 일치한다고 가정하지 않음 | https://doi.org/10.1002/qre.1001 ; https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf |
| x_ref,j, u_ref,j, U_ref,j, k_ref | 추적 가능한 기준기 또는 정밀 벤치에서 동일 DUT·동일 조건으로 산출한 기준값, 표준불확도, 확장불확도, 포함인자. 교정 성적서와 방법을 함께 보존. 기준 측정도 정확한 참값 자체는 아님 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.bipm.org/documents/20126/45254323/APMP.EM.BIPM-K11.4.pdf/a2e6e880-0078-e987-6fe1-06f5367df742 |
| y_ijr, 원 단위, 분해능 q | DUT i의 항목 j, 시험 반복 r의 원시 표시값, 보정값, 범위, 단위, 적분시간, 유효 플래그 | https://www.ni.com/docs/en-US/bundle/calibration-executive/page/pxie-6570-6571-calibration.html ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| T_set, T_ambient, T_case, T_junction, °C; u_T, K 또는 °C | 온도 설정값, 주변온도, 케이스온도, 접합온도를 별개로 기록. 교정된 온도센서 위치, 부착법, 시간, 열평형 판정, 자기발열 여부도 기록. T_junction 직접값이 없으면 추정 또는 unknown으로 표시 | https://www.mdpi.com/2079-9292/15/18/4068 ; https://www.ti.com/lit/ds/symlink/lm35.pdf |
| site, tester, socket, load_board, calibration_epoch, contact status | 측정 셀과 교정/접촉의 이력. 공통 편향과 개별 반복 잡음을 분리할 키 | https://doi.org/10.1002/qre.1001 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc41.htm |
| part_id, lot_id, r, t_start, t_end | 재시험을 같은 DUT에 연결; 시간 단위 s 또는 ms, 중복/중단/미실행 표시 | https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf |
| soft_bin, hard_bin, test_flags, route | 항목 판정과 분류 결과; 출하·재시험·보류·폐기 등 다음 라우팅 | https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf |

[관행/사례] STDF의 MIR.TST_TEMP는 온도 문자열로, 실제 값이 아니라 HOT/ROOM/COLD 같은 코드일 수도 있다. PRR은 PART_ID, HEAD_NUM, SITE_NUM, HARD_BIN, SOFT_BIN 및 TEST_T(ms)를 갖는다. PTR의 원 측정 결과, 단위, 스케일 및 제한 플래그를 별도로 연결하고 누락 필드를 0으로 해석하지 않는다. STDF V4–2007 pp. 30–32, 35–37: https://www.roos.com/roos/documentation.nsf/3d6a93a7e05462cf85256a9c007dcaf3/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf ; PTR 원 명세의 공개 재게시 https://www.scribd.com/document/1040650291/Stdfv4-Spec-1

[권고] 온도 코드만 있는 STDF는 열 이력·실제 소자 온도·계측 불확도 검증의 충분조건이 아니다. handler의 시간별 센서 로그, 교정기록, DIB 및 소켓 메타데이터와 결합한다. 시험 누락/timeout은 물리적 불량과 구별하고 출하 적합 여부가 미결정인 상태로 둔다. 다온도 합성 빈 구현 참고: https://patents.google.com/patent/US10386405B2/en

### 1.3 실제 제품 규격의 예: TI LM35A

[확립: 특정 제조사 사양] Texas Instruments, *LM35 Precision Centigrade Temperature Sensors*, SNIS159H, 1999/2017 개정, §6.5, p.5. LM35A의 25°C 정확도 시험 한계는 ±0.5°C, typical은 ±0.2°C이다. -10°C의 design limit은 LM35A ±1°C이며 상·하 온도 끝점의 tested limit은 ±1°C이다. LM35A 적용 접합온도 -55~150°C, 표의 기본 조건 V_S=5 V, I_LOAD=50 µA이다. 평균 센서 gain은 nominal 10 mV/°C. 원문 주석은 전수 tested limit과 설계상 보증되나 전수 시험하지 않는 design limit을 구분한다. https://www.ti.com/lit/ds/symlink/lm35.pdf?ts=1738386615951 ; 제품 페이지 https://www.ti.com/product/LM35

[수학적 예시] 케이스 온도 25°C에서 오차 e=V_out/(10 mV/°C)-25°C로 정의하면 ±0.5°C는 ±5 mV 오차 또는 V_out∈[245,255] mV에 해당한다. 10 mV/°C는 변환의 지정 gain이며 각 DUT의 실제 온도 기울기가 반드시 동일하다는 의미가 아니다. 위 tested limit은 공개 제품 한계이지 실제 제조사의 내부 guard band 또는 ATE σ가 아니다. 실제 내부 a_L,a_H 및 tester 데이터는 **not found**. 근거/계산 입력: https://www.ti.com/lit/ds/symlink/lm35.pdf?ts=1738386615951

## 2. (b) 지배식과 표준

### 2.1 우선 표준 및 연구 문헌

| 문헌(발행자/저자, 연도, 매체) | 적용 범위와 위치 | URL |
|---|---|---|
| JCGM 100:2008 (GUM), JCGM/WG1 | §4.2 Type A, §4.3 Type B, §5 불확도 전파, §6 확장불확도 | https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6 |
| JCGM 106:2012, JCGM | §3 용어, §8 판정 규칙, §9 특정/전역 위험, 식 (17),(18); Fig.10 | https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 |
| ISO/IEC 17025:2017, ISO/IEC | 시험·교정기관의 역량 요구. §7.8.6 관련 판정규칙 해석은 ILAC G8 참고. 이 표준 자체가 모든 생산 FT를 인증하라는 의미는 아님 | https://www.iso.org/standard/17025 |
| ILAC G8:09/2019, ILAC | §4–5, Table 1, 판정규칙과 guard band의 위험 | https://ilac.org/publications-and-resources/ilac-guidance-series/ ; 공개 사본 https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf |
| Sandra Healy, Michael Wallace, Eamonn Murphy (2009), Quality and Reliability Engineering International 25:717–730 | §3 특성화 측정, §4 실제값·시험오차 분산 분리, 온도 상관 및 한계 설정 | https://doi.org/10.1002/qre.1001 ; https://www.academia.edu/21501390/Mathematical_modelling_of_test_limits_and_guardbands |
| NIST/SEMATECH e-Handbook, §2.4, §2.6.1 | Gauge R&R, 변동원 및 실험설계 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm |

### 2.2 잠재 전기특성과 온도

[권고 모델] DUT i, 시험항목 j, 시간 스텝 n에서 기준 온도 T0에 대한 잠재 특성은 다음과 같다.

$$x_{ij,n}=x_{ij,0}+\beta_{ij}(T_{i,n}-T_0)+d_{ij,n}.$$

| 기호 | 뜻과 단위 |
|---|---|
| x_ij,0 | DUT가 가진 기준온도 특성, 원 측정단위 |
| beta_ij | 제품별 국소 온도계수, 원 측정단위/K |
| T_i,n, T0 | 시험에서 요구되는 물리적 위치의 온도, °C 또는 K (차이 단위 K) |
| d_ij,n | 시간 의존 실제 소자 특성 변화 또는 시험에 의한 영구 변화, 원 단위. 비파괴·안정 조건이면 0 |
| i, j, n | DUT, 시험 항목, 시간 스텝 인덱스 |

제품에 따라 beta를 개별 추정하거나 lot·device별 계층분포로 샘플한다. T 범위가 넓거나 비선형/히스테리시스가 있으면 x(T,c,history)를 표·구간 선형·물리식으로 교체한다. 이 선형화의 직접 사례: Kwangsun Lee, Hojoon Lee (2026), *Electronics* 15(18), 4068, 식 (3), Fig.4, https://doi.org/10.3390/electronics15184068 ; https://www.mdpi.com/2079-9292/15/18/4068

[선택적 권고] 온도 센서가 직접 제공하지 않는 DUT 온도는 공통 열 엔진의 lumped RC 상태를 받아 사용한다. 한 스텝 동안 주변 경계 T_b와 전력 P가 일정하고 열저항 R_th와 열용량 C_th가 일정한 단일 노드 가정:

$$C_{th}\frac{dT}{dt}=\frac{T_b-T}{R_{th}}+P,\qquad \tau=R_{th}C_{th},$$

$$T_{n+1}=T_b+P R_{th}+(T_n-T_b-P R_{th})e^{-\Delta t/\tau}.$$

R_th[K/W], C_th[J/K], P[W], Δt와 τ[s], T_b와 T[°C 또는 K]. 상수 입력 ODE의 해를 직접 유도한 식이다. 열평형/자기발열 구분의 근거: Lee & Lee (2026) §2, https://www.mdpi.com/2079-9292/15/18/4068 ; TI LM35 데이터시트 §6.5 주석 5, https://www.ti.com/lit/ds/symlink/lm35.pdf. 대상 FT fixture의 τ 및 R_th, C_th 실측값: **not found**. 따라서 soak time 임의 상수를 실험값으로 등록하지 말고 온도 이력을 계측하거나 독립 step response로 추정할 것. T가 junction인지 case인지 레시피에서 지정해야 한다.

### 2.3 관측 모델과 측정불확도 예산

[권고] 시각 n, site s, 교정 epoch h, 반복 r에서 표시값:

$$y_{ijrs,n}=Q_{q_j}\!\left[x_{ij,n}+b_{j,s,h}+b_{j,T}(T_{\rm inst}-T_{\rm cal})+c_{ijrs,n}+\epsilon_{ijrs,n}\right].$$

- Q_q: 분해능 q로 반올림하는 양자화 함수. y, q, b, c, epsilon 모두 항목의 물리 단위.
- b_j,s,h: site/교정 epoch에 공통인 편향. 알려진 교정 보정은 적용하고 잔여 불확도를 보존.
- b_j,T: 시험기 온도에 따른 표시값 편향 계수[원 단위/K]; T_inst는 시험기 온도, T_cal은 교정 온도.
- c: 소켓 접촉/부하 경로 효과. 안정된 접촉의 작은 오차는 분산 성분, 개방·단락·접촉불량은 이산 상태로 분리.
- epsilon: 단기 반복 측정의 영평균 잡음. 최초에는 조건부 정규분포 N(0,s_rep²)을 후보로 하되 반복 실측으로 확인.
- 제품 T 효과와 시험기 T_inst 효과를 구분. b를 DUT마다 독립 샘플링하면 site 공통 오류가 사라지므로 금지.

이 모형은 Healy et al. (2009) §3–4와 GUM §4–5에 근거한 설계다. https://doi.org/10.1002/qre.1001 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc41.htm ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

[확립/산정식] 고정 DUT와 온도·site에서 반복 n_r회에 대한 단일 판독의 표본 표준편차:

$$\bar y=\frac{1}{n_r}\sum_{r=1}^{n_r} y_r,\qquad s_{\rm rep}^2=\frac{\sum_r(y_r-\bar y)^2}{n_r-1}.$$

독립 반복 평균을 보고하는 경우 평균의 표준불확도 s_rep/√n_r; 개별 1회 시험을 판정하는 경우 s_rep을 사용. 교정성적서의 확장불확도 U_cal과 포함인자 k_cal로부터 u_cal=U_cal/k_cal. 대칭 한계 ±a만 알려져 있고 내부 균등분포가 타당하다는 가정이면 u=a/√3; 독립 균등 반올림 오차는 u_q=q/√12. 이미 관측된 산포에 포함된 성분을 중복 합산하지 않는다. GUM §4.2–4.3, 특히 §4.3.7, §4.3.10: https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6

[확립/산정식] 일반 선형 불확도 전파:

$$u_c^2(y)=\sum_k a_k^2u_k^2+2\sum_{k<l}a_ka_l\,{\rm Cov}(z_k,z_l),\qquad a_k=\partial y/\partial z_k.$$

z_k는 입력량(각각의 원 단위), u_k는 해당 표준불확도, a_k는 출력 단위/입력 단위, u_c는 출력 단위. 독립성 및 1차 선형화가 타당할 때의 예:

$$u_c^2=s_{\rm rep}^2+s_{\rm repro}^2+u_{\rm cal}^2+(\beta u_T)^2+u_q^2+u_{\rm model}^2.$$

s_repro는 site/교정/재장착 등 재현성의 변동 성분으로 독립 측정. u_T는 실제 적용 온도 추정의 표준불확도[K], beta u_T는 전기 단위. u_model은 기준온도 특성 예측 등 판정 대상에 해당하는 모형 오차. U=k u_c[k 무차원]은 확장불확도. GUM §5–6. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

주의: u_c는 측정 결과에서 참값을 추론하기 위한 불확도 예산이고, 실제 시험을 생성하는 조건부 오차분포의 σ_m과 개념적으로 같지 않다. 고정되지만 모르는 bias는 동일 epoch에 유지하며, 단기 σ_m에는 이미 조건부로 주어진 bias를 재합산하지 않는다. 온도 또한 실제 T를 시뮬레이터가 알고 있는 경우에는 이를 무작위 판독 오차로 다시 추가하지 않고, 온도계측 과정/판정에만 그 불확도를 적용한다. 이 구분은 JCGM 106 §9.2, §9.4의 조건부 측정분포와 참값 분포 구분에 따른 구현 권고다. https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 2.4 제품 편차와 시험 편차 분리

[확립: 독립·가산 모형의 귀결] 특성화 벤치의 DUT 간 관측분산을 s_char², 독립 반복 측정의 오차분산을 s_ref,rep²라고 하면:

$$s_x^2\approx s_{\rm char}^2-s_{\rm ref,rep}^2,\qquad s_{\rm production}^2\approx s_x^2+s_{\rm ATE}^2.$$

음의 추정값이 나오면 물리적으로 음의 분산을 채택하지 않고 식별 실패를 보고한다. 하나의 양산 히스토그램으로 제품 편차와 측정 편차를 동시에 자유 적합하면 식별이 불가능할 수 있다. Healy et al. (2009) 식 (2),(4),(6): https://doi.org/10.1002/qre.1001 ; https://www.academia.edu/21501390/Mathematical_modelling_of_test_limits_and_guardbands

[권고] 독립 기준값·온도별 동일 DUT·서로 다른 site의 반복측정이 있다면 mixed-effects/분산성분 분석으로 장비 bias와 실제 제품 기울기를 분리한다. DUT 내 기준값을 통제한 잔차를 분석한다. NIST Gauge R&R 설계: https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

### 2.5 가드밴드와 측정값의 합격 영역

[확립: 정의] 단일 항목의 실제 적합 영역 C=[L,H], 측정값 합격 영역 A=[a_L,a_H]. 내부 가드밴드:

$$a_L=L+w_L,\quad a_H=H-w_H,\qquad w_L,w_H\ge 0.$$

$$w_j=g_jU_j=g_jk_ju_{c,j}.$$

L,H,a_L,a_H,w,U,u_c 모두 원 단위; g,k는 무차원. 편측 시험은 반대쪽 한계를 ±∞로 둔다. a_L>a_H이면 합격 영역이 비어 있으므로 레시피 오류 또는 해당 계측 능력으로 판단 불가로 기록한다. 단순 합격은 w=0, guard acceptance는 양수, guarded rejection은 규칙에 따라 한계를 바깥으로 이동하는 선택이다. 경계 등호, 양자화 및 대체 한계는 명시적 프로그램 정책으로 둔다. JCGM 106 §3.3, §8.2–8.3, Fig.10–11: https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25

[관행/사례] JCGM 106의 w=U=2u 예시는 정규 PDF 가정과 해당 한계 조건에서 약 2.3%의 경계 위험을 설명한다. 그것이 모든 제품의 출하불량률 2.3%라는 뜻은 아니다. ILAC G8 §5.2 Table 1은 U≈2u 조건의 예시로 w=0, 0.83U, U, 1.5U, 3U를 보여준다. 각 선택은 약 50%, 5%, 2.5%, 0.16%, 1 ppm 미만의 특정 위험 예시이지 양산 FT의 요구 DPPM이나 실측 계수 범위가 아니다. https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf

양측에서 가까운 두 규격 경계가 있으면 두 꼬리를 합산한다. 단일 꼬리 근사 또는 한쪽 경계의 계산을 두 꼬리 보증으로 확대하지 않는다.

### 2.6 경계 근처 오합격·오불합격의 지배식

[수학적 귀결] 양자화 무시, 고정 x, 고정 b, 조건부 Y|x~N(x+b,σ_m²), σ_m>0이면 표준정규 누적분포 Φ(z)=∫_{-∞}^z exp(-t²/2)dt/√(2π)를 이용해 다음을 계산한다.

$$p_A(x)=P(Y\in A\mid x)=\Phi\left(\frac{a_H-x-b}{\sigma_m}\right)-\Phi\left(\frac{a_L-x-b}{\sigma_m}\right).$$

$$p_{FA}(x)=\mathbf 1_{x\notin C}p_A(x),\qquad p_{FR}(x)=\mathbf 1_{x\in C}[1-p_A(x)].$$

Φ 인수 및 확률은 무차원, x,b,σ_m,a는 동일 원 단위. σ_m=0이면 직접 구간 비교로 계산. 편측 상한 H, a_H=H-w:

$$p_A(x)=\Phi((H-w-x-b)/\sigma_m).$$

[계산 예시; 관측 데이터 아님] b=0, w=0 또는 2σ_m, 상한 H 한쪽만 존재. 실제 x=H는 적합으로 정의.

| 실제 특성 | w=0 합격률 | w=2σ_m 합격률 | 해석 |
|---|---:|---:|---|
| x=H−3σ_m | 99.865% | 84.134% | 적합이므로 나머지가 FR |
| x=H−σ_m | 84.134% | 15.866% | guard band가 양품 손실을 늘림 |
| x=H | 50.000% | 2.275% | 경계에서 FR은 각각 50%, 97.725% |
| x=H+σ_m | 15.866% | 0.135% | 부적합이므로 합격률이 FA |
| x=H+3σ_m | 0.135% | 약 0.0000287% | 같은 조건의 정규 꼬리 계산 |

표는 위 식의 표준정규 계산값이며 실측 양산 분포가 아니다. 지배 확률의 표준 근거: JCGM 106 §9.4–9.5, 식 (17)–(20), https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 2.7 분모: 특정 위험, 전역 위험, 출하 품질은 다르다

[확립/수학적 귀결] f_X(x)는 제품 잠재 특성의 PDF(단위는 측정량의 역수). 전수 입력 모집단을 대상으로:

$$R_C=P(X\notin C,Y\in A)=\int_{C^c}f_X(x)p_A(x)\,dx,$$
$$R_P=P(X\in C,Y\notin A)=\int_C f_X(x)[1-p_A(x)]\,dx.$$
$$Y_A=P(Y\in A)=\int f_X(x)p_A(x)\,dx,\qquad Y_C=P(X\in C)=\int_C f_X(x)\,dx.$$

JCGM 106 §9.5 식 (17),(18)의 축약 표현. 출처: https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25

| 지표 | 식/분모 | 단위 |
|---|---|---|
| 전역 소비자 위험 R_C | FA 건수 / 전 입력 DUT 수 N | 확률, ×10^6이면 입력 100만 개당 |
| 전역 생산자 위험 R_P | FR 건수 / N | 확률 |
| 조건부 불량 통과율 | R_C/(1−Y_C) = FA / 실제 부적합 개수 | 확률 |
| 조건부 양품 탈락률 | R_P/Y_C = FR / 실제 적합 개수 | 확률 |
| 출하 불량 DPPM | 10^6 R_C/Y_A = 10^6 FA / 출하 합격 개수 (합격이 출하되는 경우) | 불량 제품/출하 100만 제품 |
| 첫 시험 수율 FPY | 최초 유효 시험 합격 고유 DUT / 최초 유효 시험 DUT | 비율 |
| 최종 합격률 | 최종 합격 고유 DUT / 최종 판정 완료 고유 DUT | 비율 |
| 재시험 회수율 | 재시험 후 합격 고유 DUT / 재시험 대상으로 정해진 고유 DUT | 비율; 미완료 별도 |
| 온도별 빈 전이율 | 최초 bin a에서 후속 bin b로 간 고유 DUT / 해당 온도·조건에서 최초 a이고 짝지어진 DUT | 비율 |
| 미완료율 | 종료 시 최종 상태 미결정 고유 DUT / 공정에 진입한 고유 DUT | 비율 |

마지막 다섯 개 운영 지표는 프로젝트용 정의이며, 분모가 0이면 NA로 기록. 보류 또는 출하 전 다른 선별이 있으면 Y_A 대신 실제 출하 이벤트를 조건으로 바꾼다. 시간 지평이 끝나서 미완료인 DUT를 분모에서 사라지게 하지 말고 완료율과 함께 보고한다.

[확립/구분] 특정 측정 y가 합격일 때의 소비자 위험은 P(X∉C|Y=y), 불합격 시 생산자 위험은 P(X∈C|Y=y)이다. 베이즈 조건부 밀도는:

$$f_{X|Y}(x|y)=\frac{f_X(x)f_{Y|X}(y|x)}{\int f_X(v)f_{Y|X}(y|v)\,dv}.$$

약한 사전정보, 한쪽 상한, 측정 후 X|Y=y~N(y,u_c²)라는 특수 가정에서는 P(X>H|y)=1−Φ((H−y)/u_c). y=H−2u_c이면 0.02275. 실제 제품 분포나 bias가 강하면 이 단순식으로 바꿔 쓸 수 없다. JCGM 106 §7.2, §9.3–9.5: https://www.bipm.org/en/doi/10.59161/jcgm106-2012

### 2.8 재시험 및 다항목·다온도 빈

[권고] 고정 잠재값과 공유 편향 조건에서 두 번 독립인 단기 잡음의 단회 합격확률 p_1,p_2라면:

- 두 시험 모두 합격: p_1 p_2.
- 두 시험 중 하나라도 합격: 1−(1−p_1)(1−p_2).
- 최초 fail만 1회 재시험하고 최초 pass는 확정: 최종 pass=p_1+(1−p_1)p_2.
- 첫 시험 실패 후 두번째 합격의 전 입력 확률=(1−p_1)p_2. 전체 재시험 정책의 회수율은 실제 선정 분모로 나눠 계산.

공유 b, 온도 편차, contact state, latent x에 대해 조건부 적분해야 하므로 전체 모집단의 1차·2차 주변 합격률을 그냥 곱하지 않는다. 예를 들어 고정 온도에서 Y_r=x+b+ε_r, b~N(0,σ_b²), ε_r 독립 N(0,σ_rep²)이면 고정 x에서 반복 측정의 주변 상관은 σ_b²/(σ_b²+σ_rep²)이다(직접 유도). 같은 DUT의 재시험은 제품 자체를 다시 제조하는 것이 아니다. 반복 측정의 반도체 수율 모델 문헌 사례: *Retesting Schemes That Improve Test Quality and Yield Using a Test Guardband*, Eng (2023), https://www.mdpi.com/2673-4117/4/4/169 ; Healy et al. (2009) §5, https://doi.org/10.1002/qre.1001. Eng 연구의 가상 분포 결과는 실제 패키지의 실험증거로 사용하지 않는다.

다온도 특성 벡터 X_i=(x_i(T_1),...,x_i(T_K)), 시험항목 j와 온도를 조합한 벡터 Y에 대해 실제 제품 적합은 고객 요구사항의 논리식 G(X)로 정의한다. 최종 빈은 레시피의 우선순위 있는 결정 함수 B=F(Y,flags,sequence,previous_bin)이다. 필수 독립 시험이 전부 합격할 때만 pass면 조건부 합격 확률은 ∏_j p_j이나, 전원·온도·측정 경로를 공유하면 다변량 분포 또는 Monte Carlo로 계산한다. soft bin과 hard bin의 매핑표는 제품 레시피로 관리한다. 근거: STDF 명세 https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf ; 다온도 합성 빈 사례 https://patents.google.com/patent/US10386405B2/en ; 온도 상관 모형 https://doi.org/10.1002/qre.1001

[쟁점] 단순 normal, 고정 guard band, 모든 실패품 재시험, 최적화된 guard band 중 어느 것이 항상 최선이라는 공개 근거는 **not found**. 생산 수율과 출하 리스크, 재시험 비용의 목적함수 및 제품별 요구에 따라 정책을 선택해야 한다. JCGM 106 §9.4–9.5의 위험 상충 및 Healy et al. (2009)의 온도 상관 모형: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://doi.org/10.1002/qre.1001

## 3. (c) 공개 계수, 측정조건 및 적용 범위

### 3.1 시험기와 계측 계수: 장비의 사양과 실측 σ를 구분

[확립: 제조사 조건부 사양] NI PXIe-6570, *100 MVector/s PXI Digital Pattern Instrument Specifications* (375726E), pp.2, 8–12. 제조사 문서에서 warranted/typical/nominal은 구별된다. 다음 수치는 단일 계측 모듈 사양이고 socket, DIB, handler를 포함한 전체 STS 시험 셀의 표준불확도를 뜻하지 않는다. https://download.ni.com/support/manuals/375726e.pdf

| 수치 | 조건 | 성격 및 근거 |
|---|---|---|
| PPMU measure voltage −2~6 V; q=228 µV, 정확도 ±5 mV | 문서 §PPMU Measure Voltage, p.9, 정해진 접지 조건 | warranted 정확도 한계 및 분해능, https://download.ni.com/support/manuals/375726e.pdf |
| PPMU force voltage −2~6 V에서 ±15 mV; 1 MΩ 부하 | NI-Digital 18.0 이후 확장 6~7 V에서는 ±50 mV typical; normal range와 구별 | p.9, https://download.ni.com/support/manuals/375726e.pdf |
| PPMU force current 범위 ±2 µA, ±32 µA, ±128 µA, ±2 mA, ±32 mA; 가장 작은 범위 분해능 60 pA | Zone 1, ±1% of range의 표에 해당 | force 사양, 측정 σ가 아님, Table 1 p.9, https://download.ni.com/support/manuals/375726e.pdf |
| PPMU 전압 검증 DMM reading ±5 mV, 전류 Zone 1 SMU current reading 기반 ±1% range | Calibration Executive의 검증식, Table 180; Zone 2 조건은 별도 | 교정 검증 한계이지 제품 특성의 σ가 아님, https://www.ni.com/docs/en-US/bundle/calibration-executive/page/pxie-6570-6571-calibration.html |
| 시험기 자체 동작온도 0~45°C, 최근 self-calibration 온도 ±5°C 이내, 권장 교정간격 1년, warm-up 30분 | p.2, 냉각·접지 등 동반 조건 | 이 조건은 DUT의 hot/cold 시험온도가 아님, https://download.ni.com/support/manuals/375726e.pdf |

[권고/계산 예시] 전압 정확도 ±5 mV를 대칭 균등한 미지 잔여 한계로 해석할 타당한 별도 정보가 있는 경우만 u_B=5/√3=2.887 mV, 양자화가 독립 균등하면 u_q=0.228/√12=0.0658 mV. 이것을 측정된 σ_rep=2.887 mV로 기록하지 않는다. 사양이 포함한 불확도/온도 드리프트와 분해능 등이 중복될 수 있으므로 RSS를 자동 적용하지 않는다. GUM §4.3.7, §4.3.10: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; 제조사 수치 https://download.ni.com/support/manuals/375726e.pdf

[운영 창] 특정 시험기의 정상 동작 조건을 벗어나면 그 제조사 정확도 보증을 재사용하지 않는다. 다른 계측 범위, 펌웨어, 핀 구성, 전원, 소켓으로 바꾸면 별도 검증. NI 제조사 설명은 허용 부하와 전류에 의존하는 오차와 과열 위험을 명시한다. https://knowledge.ni.com/KnowledgeArticleDetails?id=kA0VU0000001Cf30AE&l=en-US

### 3.2 직접 측정된 패키지 온도 민감도: GaN 예시

[확립: 해당 시편·실험] Kwangsun Lee, Hojoon Lee (2026), “Calibration Robustness and Cross-Device Transferability of Four Temperature-Sensitive Electrical Parameters in Enhancement-Mode GaN HEMTs”, *Electronics* 15(18), 4068. TOLT 패키지 e-mode GaN HEMT 3개, 정격 650 V, 25°C 최대 드레인전류 37 A, typical Rds(on) 45 mΩ; T3STER 기반 열평형 조건, heat-sink 기준 25/50/75°C, 각 DUT·각 측정량·각 온도에서 30회 판독. Fig.4는 각 30회 중앙값이며 Table 4의 범위는 세 개 DUT의 실험 범위이다. 전체 3×4×3×30=1080 판독은 보고된 설계로부터 계산한 수이며 원시 파일의 행을 확인한 숫자가 아니다. https://www.mdpi.com/2079-9292/15/18/4068 ; https://doi.org/10.3390/electronics15184068

| 측정항목 | 온도계수 절댓값 범위(3개 DUT) | 논문 Table 4 평균/CV | 반복 산포의 온도 환산 평균/최대(°C) |
|---|---:|---:|---:|
| Rds(on) | 0.244–0.251 mΩ/K | 0.247 mΩ/K / 1.60% | 1.760 / 2.351 |
| Vth | 1.375–1.527 mV/K | 1.429 mV/K / 5.93% | 2.436 / 4.181 |
| Vsd | 0.500–1.300 mV/K | 0.873 mV/K / 46.11% | 0.944 / 1.767 |
| Vgs | 2.020–2.080 mV/K | 2.053 mV/K / 1.49% | 0.043 / 0.055 |

수치 위치: Table 4, Fig.5 및 §3.1, Table 7. 절댓값이므로 온도 기울기의 방향은 개별 곡선에서 확인해야 한다. 온도 환산 반복 산포는 s_X/|K|로 정의된 통계량이지 절대 온도 정확도가 아니다. 실험 조건과 계수는 같은 논문의 특정 사례에서만 가져왔다. https://www.mdpi.com/2079-9292/15/18/4068

Table 2의 실험 전기조건: Rds(on)은 Ig=17 mA 및 Id=1 A, 500 µs 펄스; Vth는 Vds=10 V, Vgs 1–3 V(50 mV step), Id=3.3 mA에서 추출; Vsd는 Vgs=0 V, Id=−100 mA, 500 µs; Vgs는 2.6 V 바이어스, Rsense=4.3 kΩ 조건. https://www.mdpi.com/2079-9292/15/18/4068

[한계] 연구는 절대 접합온도와 heat-sink 사이 잔여 온도구배 및 온도제어 불확도를 독립 정량화하지 않았다고 밝힌다(§2.1). 개별 30개 판독의 원시 테이블 및 전체 교정성적서: **not found**. 따라서 이 수치를 양산 ATE의 noise σ, 기기 절대 U, 보편적인 열계수로 전용하지 않는다. 해당 논문에서 관찰된 온도 범위 25~75°C 밖, 다른 게이트 구동 조건, 다른 패키지, 동적 자기발열에서는 재검증 전 extrapolation flag를 세운다. https://www.mdpi.com/2079-9292/15/18/4068

[확립: 그 데이터의 교차검증 결과] Table 6의 leave-one-device-out 온도 환산 RMSE는 Rds(on) 5.600°C, Vgs 6.324°C, Vth 55.368°C, Vsd 94.631°C이다. 각 DUT에서 선형성이 좋더라도 절편·기울기 차이로 장치 간 전이가 나쁠 수 있다는 사례다. Table 5는 세 온도 중 하나를 제외하는 내부 일관성 분석으로 저자 스스로 독립 검증으로 보지 않는다. https://www.mdpi.com/2079-9292/15/18/4068

### 3.3 정책계수와 실험계수의 분리

| 계수 | 공개 증거 | 프로젝트 사용법 |
|---|---|---|
| g=w/U | JCGM·ILAC의 정책 예시: §2.5 참조 | 정책 레버, 제품 실측계수 아님. 고객 리스크 예산과 판정 규칙으로 사전 결정 |
| σ_rep,j(T,site), σ_repro,j | 반도체 실제 FT의 제품별 독립 raw 수치 범위: not found | 같은 조건 반복 및 site/일/소켓 교차 Gage R&R로 추정 |
| b_j,s,h, b_j,T | NI 정확도 한계·교정식은 공개; 실제 셀의 편향/온도계수: not found | 추적 가능한 기준기의 다점 교정과 교정 epoch별 오프셋 기록 |
| β_ij | GaN 사례의 조건부 측정 범위, §3.2 | 해당 소자에서만 적용. 다른 제품은 데이터 필요 |
| ρ_T, 시험 간 공분산, 재시험 상관 ρ_r | Healy et al.의 상관 모형; 특정 FT 셀의 독립 실측 범위: not found | 동일 ID의 다온도 측정과 교차 장착 반복 데이터에서 산정 |
| τ, R_th, C_th | 대상 handler/fixture의 독립 계수: not found | 실제 DUT 온도 step response/공통 열 엔진에서 취득 |
| 접촉 이상률, timeout률, 실제 fail bin 전이행렬 | 해당 제품·장비·온도별 자료: not found | 전체 최초 시험과 재시험 로그, 중단 건수 포함 |

이 표의 수치/모형 출처: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://download.ni.com/support/manuals/375726e.pdf ; https://doi.org/10.1002/qre.1001 ; https://www.mdpi.com/2079-9292/15/18/4068 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

### 3.4 운영 범위 밖의 모델 실패 모드

[쟁점/권고] 모델 적용 전 아래 조건을 확인한다. 모든 조건을 통과하더라도 ppm 꼬리 검증은 별도의 문제다.

| 가정 | 실패/경고 조건 | 대안 및 근거 |
|---|---|---|
| 가산 정규 오차 | 드문 접촉 실패, clipping, 범위 변경, 심한 비대칭/두꺼운 꼬리 | 접촉 상태 혼합분포, censored measurement, empirical CDF, 장비 범위 검사. GUM 불확도 분포 및 NIST bias 연구 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc41.htm |
| 독립 오차 | 공통 site/온도/교정오차 또는 시간 상관 | 공유 latent bias, 실측 공분산. https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1002/qre.1001 |
| 선형 T 관계 | 보정 범위 밖, 자기발열, 히스테리시스, 비선형 누설전류 | 온도별 실측 곡선/조건부 모델. https://www.mdpi.com/2079-9292/15/18/4068 ; https://www.analog.com/media/en/technical-documentation/data-sheets/ADR318.pdf |
| DUT 불변 | 시험 자체가 트림·스트레스·영구 상태를 변경 | 상태 업데이트 이후 재평가; 일반 transition 확률 not found |
| 단일 성능축 | 기능시험, 순서 의존 벡터, 여러 fail 모드 | 별도 functional state와 실제 레시피 결정함수. https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf |
| 실측 범위 대표 | 제품·lot·site·온도 조합 부족 | 외삽/미검증 플래그. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |

## 4. (d) 공개 참조 자료와 원시 데이터 위치

핵심 요구: (1) ID가 유지되는 동일 DUT, (2) 온도 및 구동 이력, (3) ATE 측정값과 독립 기준값, (4) 각각의 불확도와 반복 측정, (5) 실제 규격 및 실제 적용 시험 한계, (6) 최초/재시험 bin 및 중단 이력을 동시에 확보하는 것. 이 조합 전체를 제공하는 공개 package FT 데이터셋은 **not found**. 다음 자료들은 각각 부분적인 대리 검증을 지원한다. 공개 결과의 실측/설계/모형을 섞지 않는다.

### 4.1 대리 데이터 A — KRISS/VMI 표준기 비교 (독립 기준과 불확도)

[확립: 실제 비교 실험] Kyu-Tae Kim, Phung Thi Kien Linh (2013), *Comparison of 1.018 V and 10 V Standards between the VMI and the KRISS*, APMP.EM.BIPM-K11.4 Final Report, 2013-08-31. 두 Fluke 732B 이동용 Zener 전압표준기를 두 기관에서 비교. 2012-07-02~08-17 비교이며 온도·기압 보정은 사전 특성화 계수에 근거한다. 원문: https://www.bipm.org/documents/20126/45254323/APMP.EM.BIPM-K11.4.pdf/a2e6e880-0078-e987-6fe1-06f5367df742

| 원문 위치 | 이용 가능한 관측/수치 | 검증용 의미 |
|---|---|---|
| Table 2, Fig.1–2 | 10 V TZS-K의 온도 영향 계수 1.4±0.2 nV/Ω, TZS-V 3.1±0.2 nV/Ω; 1.018 V는 각각 −0.27±0.03, +0.29±0.02 nV/Ω | 내부 thermistor 저항에 대한 전압계수이며 °C당 계수 아님. ±는 k=1 결합표준불확도 |
| Table 3 및 Fig.4, §6 | 일자, ambient 온도, RH, 기압, thermistor 저항, 평균 전압, 표준편차(nV), 보정 전압 | 동일 기준기별 시계열 및 환경 보정 재현; 일자별 집계 수준 공개 |
| Table 4–6, §6 | 기관 간 차이, 회귀·이동·환경 보정과 측정 불확도 예산 | 기준/시험기 오차 분리와 교차검증의 대리 자료 |
| Table 5 (D=VMI−KRISS의 표 정의) | 10 V D=0.935 µV, u=0.757 µV, U=1.486 µV; 1.018 V D=0.017 µV, u=0.107 µV, U=0.212 µV | 95% 확장불확도. 표의 부호 convention 사용. 보고서 초록의 10 V 차이 부호는 반대이므로 비교 방향을 혼용하지 말 것 |

모든 수치 및 위치: 위 BIPM 보고서 원문 https://www.bipm.org/documents/20126/45254323/APMP.EM.BIPM-K11.4.pdf/a2e6e880-0078-e987-6fe1-06f5367df742

[권고] 이 자료는 개별 장치 ID가 있고 환경 변수와 측정불확도를 제공한다. 그러나 온도별 정해진 양산 DUT의 반복 전기시험이 아니며, 장비는 기준 전압표준기 전체 시스템이다. FT의 실제 bin 전이와 개별 판독 수준 raw는 not found. Table 3의 집계값은 출처 PDF에서 전사하고, 소수점 및 단위는 이미지와 대조해야 한다. 검색 중 일부 PDF 페이지 스크린샷 조회 실패로 이번 조사에서 전체 Table 3을 수치 추출·재계산하지는 않았다.

### 4.2 대리 데이터 B — GaN 패키지 온도별 반복 측정

[확립: 논문 결과] Lee & Lee (2026), *Electronics* 15(18), 4068. §2.1–2.2 및 Table 1–2에 측정구성, Fig.4에 장치별 3개 온도의 반복측정 중앙값, Table 4에 온도 기울기, Fig.5·Table 7에 반복 산포, Table 5–6에 LOTO/LODO 집계 예측오차. https://www.mdpi.com/2079-9292/15/18/4068

- 동일 ID에 대응되는 온도별 관측: Fig.4의 Device 1/2/3 곡선과 각 점.
- 시험 온도 및 입력조건: §3.2 및 원문 Table 2. 25,50,75°C에서 30회/항목/장치.
- 반복 측정의 불확도와 instrument uncertainty는 구분. 논문의 반복 산포는 전기값의 단기 산포를 온도로 환산한 것이며 기준 온도 시스템의 절대 U 및 ATE 교정 성적은 **not found**.
- 개별 30회 원시 판독 파일, 실제 제품 출하 한계, 양산 guard band 및 실제 bin: **not found**.
- 열평형에서 온도 특성의 대리 검증 가능. 그림의 중앙값을 digitize할 경우 축 단위·그림 분해능·전사 오차를 기록. 그 결과를 독립 계측으로 확정하지 않는다.

### 4.3 대리 데이터 C — 공개 전압표준기 환경 계수

Yi-hua D. Tang, June E. Sims (2001), “Complete Characterization of Zener Standards at 10 V for Measurement Assurance Program (MAP)”, *IEEE Transactions on Instrumentation and Measurement*, 50(2). NIST 공개 기록에서 조사한 Zener 기준기의 온도 영향 계수는 내부 thermistor 저항을 독립변수로 1–4 nV/Ω, 기압 계수 1–20 nV/hPa이며, 상대습도 응답 시간척도는 수일에서 사실상 응답 없음에 이르렀다. https://www.nist.gov/publications/complete-characterization-zener-standards-10-v-measurement-assurance-program-map-0 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=20460

이 값은 전압 기준기 보정 문제의 자료이지 FT 제품 계수가 아니다. 별도 원문 다운로드 URL은 확인했으나 이번 조사에서는 초록의 수치 이상으로 해당 데이터 전체를 독립 전사하지 않았다. 원시 판독·FT bin: not found.

### 4.4 대리 데이터 D — 오차 예산과 온도별 제품 규격

| 출처 | 원자료 위치 | 적합한 용도 / 못 하는 용도 |
|---|---|---|
| TI LM35A (2017 Rev.H) https://www.ti.com/lit/ds/symlink/lm35.pdf?ts=1738386615951 | §6.5, p.5의 tested/design limits와 주석; 제품 특성 그래프는 데이터시트 | 규격 parser와 정상 온도별 판정 입력 테스트 / 개별 DUT 실제 반복, ATE U, bin not found |
| NI PXIe-6570 https://download.ni.com/support/manuals/375726e.pdf ; https://www.ni.com/docs/en-US/bundle/calibration-executive/page/pxie-6570-6571-calibration.html | pp.2,8–12; Table 180 | 계측기의 조건부 정확도/분해능 및 교정점 테스트 / 실제 개별 제품 판독 산포 not found |
| NIST/SEMATECH e-Handbook https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc61.htm | §2.6.1 Background and data, Analysis and interpretation, 그래프 및 Dataplot 재현 | 실리콘 웨이퍼 비저항 probe의 Gauge R&R 분석 대리 예제 / 패키지 FT 데이터는 아님 |
| Hülya Doğan, Yunis Torun (2026), Zenodo https://zenodo.org/records/22968314 | 공개 레코드의 ZIP, 메타데이터상 Au/Ni/n-GaN diode I-V 5,189점·19개 온도(40–400 K), LOTO 코드 | 온도 보간 수치실험 후보. 이번 검색에서 직접 파일 열기 실패; 파일 자체 미검사. 독립 기준기 U·재시험·FT bin: not found |

마지막 후보의 원 논문 연결: H. Doğan, S. Elagöz (2014), *Physica E* 63:186–192, https://doi.org/10.1016/j.physe.2014.04.019 ; Y. Torun, H. Doğan (2021), *Superlattices and Microstructures* 160:107062, https://doi.org/10.1016/j.spmi.2021.107062 . 원시 파일 내용 및 계측 불확도는 이번 조사에서 검증하지 못했으므로 확정적 데이터셋 채택 판정은 보류한다.

## 5. (e) 사전 봉인된 held-out 검증 설계

### 5.1 V0 — 식과 구현의 독립 기준 계산 (소프트웨어 검증)

[권고, 합성 검증] 측정 단위 mV인 편측 한계 H=250 mV, σ=1 mV, b=0, w=0 또는 2 mV. 입력 DUT 잠재값 x∈{247,249,250,251,253} mV, 동일 온도·동일 site, 단회 시험. 먼저 §2.6 수식의 CDF를 독립 라이브러리 또는 적분으로 계산해 기준치를 봉인한다. 시뮬레이터 analytic CDF 결과와 비교. 절대 오차 단위는 확률[0,1]과 percentage point. 사전 구현 허용오차 예: |Δp|≤10^-8(analytic double precision 비교를 위한 설계 기준이며 제품 정확도 주장이 아님), 극단 꼬리는 상대오차 및 log probability 추가 확인. Monte Carlo는 같은 허용오차를 적용하지 않는다. 재시험은 p² 및 1−(1−p)²와 비교하고, 공유 bias를 넣은 경우 조건부 적분과 비교한다. 난수와 판정 경계 등호, 양자화, 누락 플래그를 별도로 회귀 시험한다. 근거 수학: https://www.bipm.org/en/doi/10.59161/jcgm106-2012

V0의 합성 계수는 실험 계수가 아니다. V0를 통과해도 실제 FT의 검증 점수를 부여하지 않는다.

### 5.2 V1 — 공개 표준기 실제 관측의 held-out 대리 검증

[권고: 실행 전 계획; 아직 검증하지 않음] BIPM APMP.EM.BIPM-K11.4 원문 Table 2,3,4,6을 이용. 독립 기준기의 환경 보정과 시간 drift를 실제 데이터로 시험할 수 있는 대리 사례다. 전체 표를 보지 않은 별도 실행자 또는 데이터 관리자가 결과 열을 가리고 파일 해시를 봉인해야 한다. 이 보고서 작성 중에는 공개된 요약 Table 5를 확인했으므로 그 표를 독립 블라인드 정답으로 주장하지 않는다.

| 요소 | 사전 계약 |
|---|---|
| 입력 이력 | 10 V TZS-K와 TZS-V를 분리. Table 3의 날짜·시각(있는 범위), 기준기 ID, ambient T, 내부 thermistor R, 기압 P. 교정 환경 조건 및 Table 2의 독립 계수와 표준불확도(k=1). |
| 학습 | Table 3의 시간순 최초 KRISS 구간에서 기준 출력 절편과 선형 drift만 추정. 온도/기압계수는 Table 2에서 고정. VMI 결과 및 뒤쪽 KRISS 결과 전압은 열람 금지. |
| 모형 | V_pred=V0+c_t(t−t0)+α_R(R−R0)+α_P(P−P0)+b_lab. 계수 단위를 변환: V[V], c_t[V/s 또는 V/day], α_R[V/Ω], α_P[V/hPa]. R0/P0는 Table 2의 값. b_lab=0 또는 독립 사전 교정값; VMI held-out 결과로 적합하지 않음. |
| 관측량 | 먼저 뒤쪽 KRISS의 원 mean voltage(환경 보정과 drift 비교); 추가 시험은 VMI mean voltage 또는 보정 전압(정의 일치 시). Table 3에서 μV 오차로 비교하고 불확도 예산 별도 계산. |
| 예측오차 | e_l=10^6(V_pred−V_obs) [µV], bias, MAE, RMSE 및 최대 절대오차. |
| 사전 허용오차 | 제품/기관 간 비교에서 필요한 절대 µV 허용오차 δ_V를 결과를 보지 않고 독립 교정능력과 목적에서 정한다. 이 비교에 대한 프로젝트 요구 δ_V는 not found. 계측 호환성은 U_diff=k√(u_pred²+u_obs²−2cov)를 사전 설정한 k 및 포함범위로 계산해 별도 평가. |
| 평가 | N은 유효한 held-out 날짜/기준기 조합, 중복 측정은 그룹 처리. |e|≤δ_V 및 불확도 정규화 잔차를 동시에 점검하고 합격 조건을 봉인. 시간 extrapolation, 기관 오프셋, 보정 부호 오류는 실패 원인으로 보고. |
| 상태 | not run. Table 3의 모든 원시행 및 PDF 화면 일부 미확인. 실제 제품 bin 검증으로 간주하지 않음. |

원문 및 근거: Kyu-Tae Kim, Phung Thi Kien Linh (2013), APMP.EM.BIPM-K11.4, https://www.bipm.org/documents/20126/45254323/APMP.EM.BIPM-K11.4.pdf/a2e6e880-0078-e987-6fe1-06f5367df742 ; 불확도 전파 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

### 5.3 V2 — 실제 package FT: 온도별 blind bin 검증 (최종 목표)

[권고/사전 실험 설계] TI LM35A를 실측 후보로 선택한다. 공개 tested limit이 있어 판정 경계 예시가 명료하고 전압과 온도를 물리량으로 매핑할 수 있기 때문이다. 사내 실제 테스트 대상 제품이 제공되면 그 제품으로 대체할 수 있다. 이 선택은 사용자 지정이 아닌 본 보고서의 선택이다.

**기준조건**: 25°C 케이스 온도, 5 V 전원, 50 µA 부하; 고객 규격 예시 e∈[−0.5,+0.5]°C. 실제 V_out 기준은 §1.3. 별도 온도층은 −10°C, 25°C, 75°C를 실험 설계의 예로 선택(75°C 자체의 별도 전수시험 허용오차는 not found; 이 지점에서는 특성 곡선 검증만 하거나 사전 계약된 별도 규격 사용). LM35A 데이터시트 허용 온도/전기조건과 각 한계: https://www.ti.com/lit/ds/symlink/lm35.pdf?ts=1738386615951

| 단계 | 미리 지정할 입력과 수집 방법 |
|---|---|
| 기준기 | 교정된 온도 센서로 DUT 케이스 온도 확인, 정밀 전압계로 같은 DUT를 측정. 전원, 부하, 접촉법 및 열평형 조건 일치. 교정 성적서 U,k, 분해능, 평균화 절차, 시간에 따른 drift 기록. |
| 계수 데이터 | 훈련 lot의 동일 DUT를 각 온도에서 반복; 여러 site, 날짜 및 재장착의 교차/중첩 실험. 기준 온도별 잠재 특성·beta는 기준계에서, s_rep와 site bias는 ATE−ref 잔차에서 추정. |
| 분할 | DUT/lot 단위로 calibration/held-out 분리. 같은 DUT의 반복이 양쪽에 섞이지 않게 한다. 별도로 새로운 site 또는 교정 epoch 전이 검증을 운영. 온도 입력 history 및 초기 조건은 공개하되 hold-out ATE 측정값·bin 및 독립 기준 정답은 봉인. |
| 시간 이력 | 예시: 25°C 안정 → −10°C 안정 → 25°C 복귀 → 75°C 안정 → 25°C 복귀. 각 층에서 시간·실제 case 온도·공급/부하·site·range·재장착 상태를 기록. 시간·안정화 기준은 실측 계측 능력에서 정한다. 각 DUT는 사전에 정한 최초 1회와 동일 조건의 진단용 반복(양품/불량 모두)을 실행. |
| 실제 레시피 | 규격 L,H, 가드밴드 w_L,w_H, 재시험 정책, fail 우선순위 및 soft/hard bin mapping을 데이터 보기 전에 확정. |
| hold-out 관측 | 각 y[mV], 참값 추정 x_ref와 U_ref[mV], 온도별 residual, 최초 bin, 재시험 bin, 최종 bin, 실제 시험시간[s], 보류/무효 여부. |
| 기대 출력 | 모델의 각 DUT 및 전체 층의 합격확률 p_A, 예상 bin count/transition, 수율 및 FA/FR 위험과 95% 구간; 기준 측정의 애매함은 별도 카테고리. |

참고 실험 설계: Healy, Wallace, Murphy (2009) §3에서는 독립 생산 lot에서 약 100개를 상온·온도 극한에서 특성화하고 소규모 약 5개로 반복성 실험을 설명한다. 이는 문헌의 절차 예시이며 본 검증의 충분 표본 수를 보장하지 않는다. https://doi.org/10.1002/qre.1001 ; https://www.academia.edu/21501390/Mathematical_modelling_of_test_limits_and_guardbands ; NIST Gauge R&R https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

### 5.4 정답 레이블과 예측오차, 허용오차의 사전 결정

기준측정값 x_ref와 확장불확도 U_ref가 주어졌을 때 [x_ref−U_ref,x_ref+U_ref]가 규격 C에 완전히 포함되면 reference-conforming, 완전히 밖이면 reference-nonconforming, 규격과 교차하면 indeterminate로 정의한다. 이는 기준 레이블을 위한 보수적인 프로젝트 판정 규칙이며, 엄밀한 참값이 아님을 표시한다. 기준계의 오판을 무시하지 않으며 indeterminate 수/전체 수도 보고한다. JCGM 적합 판단 근거: https://www.bipm.org/en/doi/10.59161/jcgm106-2012

| metric | 수식과 단위 | 사전 허용오차 정하기 |
|---|---|---|
| 전기특성 오차 | e_i=y_i−μhat_i, mV(항목별 V/A/Ω 가능), MAE=Σ|e_i|/N, RMSE=√(Σe_i²/N) | 예상 guard-band 변경에 필요한 분해능과 독립 기준기 불확도를 고려한 δ_y, δ_RMSE를 동결. 데이터시트 규격 ±5 mV 자체를 자동으로 모델 허용오차로 사용하지 않는다. |
| 온도 층별 bias | Σe_i/N, mV; N은 해당 층 유효 DUT 또는 사전 정의된 반복 관측 수 | δ_bias를 허용 guard-band 오차 예산의 할당분으로 계약 |
| 합격률 오차 | 100×(N_pass/N−Σp_i/N), percentage point | 사업적으로 의미 있는 최소 차이 δ_Y, 표본오차와 구분. 전체와 각 온도/site 층 모두 |
| FA, FR | §2.7의 각 분모와 동일, pp 또는 DPPM | 고객 출하 DPPM 상한과 내부 양품 폐기 허용률을 독립 설정. not found이면 미판정 |
| 확률 예측 품질 | Brier score=Σ(p_i−a_i)^2/N, a_i∈{0,1}; 값은 무차원 | pre-registered baseline(고정 합격률 또는 온도 무시 모형) 대비 우월성/비열등 허용폭을 설정 |
| 재시험 전이 | 최초 bin별 조건부 전이율의 절대오차 pp, 각 행의 N 명시 | 각 온도/site/재시험 정책에서 요구되는 재검사 용량과 출하 위험에 따라 δ_transition 지정 |
| 시간/물류 | 시험 종료 시각 오차 s, 재시험 큐 대기 s 및 unique DUT count | 기계 cycle time 계측과 공정 모델 용도에 따라 별도 허용오차 지정 |

위 지표는 직접 정의한 검증 계약이며 δ는 제품·사용자가 정하지 않았으므로 실제 수치 합격 판정은 **not found / pending**. 불확도와 결정규칙의 사전 합의 근거: https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

**사전 수치 선택 예시(모형 허용오차 설계이며 산업 표준값이 아님)**: guard band w가 변경되어도 잔여 예측 bias가 한계 이동의 1/4보다 작아야 하는 사용 목적이면 δ_bias=w_min/4로 둔다. w_min=2 mV라면 δ_bias=0.5 mV. 기준계 및 실제온도 불확도의 결합이 이보다 크면 합격으로 완화하지 말고 시험 능력 부족으로 보류한다. 25°C에서 LM35A 오차 한계는 §1.3의 ±5 mV이고, 위 w와 δ는 실측 내부 guard band가 아님. 다른 목적에 맞게 결과 공개 전에 고정한다.

**표본 수 계산 예시**: 독립 Bernoulli 표본 N개, 비율 p의 표준오차는 √[p(1−p)/N]. 정규근사 95% 반폭 δ의 보수적 계획은 N≥1.96²/(4δ²). δ=0.02(2 pp)이면 N≥2401(계산값), 독립성이 깨지는 동일 DUT 반복에는 적용하지 않는다. 희귀 FA가 0건일 때 독립 시행의 정확한 95% 단측 상한은 1−0.05^(1/N)≈2.996/N(이항 영사건 식 (1−p)^N=0.05에서 유도). 예를 들어 10 ppm 상한 입증에 필요한 독립 관련 분모는 약 299,572개 이상이다. 이 분모는 어떤 위험을 검증하느냐에 따라 실제 부적합 DUT 수, 출하 합격 DUT 수 또는 전체 입력 수로 달라진다. 100개 단위의 특성화 또는 30회 판독으로 ppm 수준의 출하품질을 실증했다고 주장할 수 없다. 위험 분모 근거: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; 이항 계산은 위 정의로부터 직접 유도. 층화·cluster bootstrap 또는 계층적 모델로 동일 lot/site의 의존성을 반영하는 것은 프로젝트 권고다.

### 5.5 검증 판정 로직

[권고] 다음을 모두 충족해야 end-to-end verified로 승격한다.

1. 단위·경계·CDF·재시험 공식·상태복원 등 V0 소프트웨어 계약 통과.
2. 실제 셀 계수의 독립 계측 출처 및 불확도 예산 확보.
3. 봉인한 실제 FT hold-out의 연속 측정값, 온도별 수율, FA/FR, bin transition이 사전 계약 내에 들어옴.
4. 기준 레이블 미결정, 데이터 누락, 중단, 미완료의 비중을 보고하고 사전 허용 범위 충족.
5. 전기조건·온도·site가 검증 창을 벗어날 때 unknown/out-of-domain 판정이 작동함.

공개 대리 실험을 이용하는 V1은 방법 검증에 도움이 되지만 2–4를 대체할 수 없다. 근거: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

## 6. 이산시간 엔진 구현 명세 (제안)

### 6.1 데이터 구조 및 상태 전이

| 엔진 객체 | 저장 항목 |
|---|---|
| ProductState | id, lot, x0[j], beta[j], intrinsic defects, thermal state, irreversible change state |
| TestCellState | tester/site, contact state, calibration_epoch, shared offsets, range, calibration validity, temperature |
| TestRecipe | version, temperature sequence, applied stimuli, dwell, spec limits, acceptance limits, risk target, validity rule, bin map, retest budget |
| TestAttempt | unique part ID, step and timestamp, attempt index, actual sensor values, y, units, flags, soft/hard bin, rule version |
| ValidationEvidence | coefficient ID and units, source URL, experimental conditions, sample sizes/df, uncertainty type, applicability envelope, fit/held-out split, evidence status |

이 항목은 프로젝트 설계 권고이며 참고 표준/형식은 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf

상태기계: WAIT → LOAD → CONDITION → MEASURE → DECIDE → (RETEST/CONDITION 또는 HOLD 또는 SORT) → RELEASE. 프로그램의 조건에 따라 여러 측정 사건을 같은 스텝 안에서 처리하거나 실제 종료시각으로 이벤트 예약. 사용자의 time tick이 전기신호 대역폭을 뜻하지 않는다. 시험 시간, soak, 핸들러 용량은 입력 계측에서 가져오고 bin 판정은 유효 시험 완료 시 한 번만 반영한다.

```text
on_arrival(part):
    preserve latent electrical properties and upstream defects
    reserve handler and tester slot
    load recipe revision; validate units, bounds, calibration window

on_conditioning(dt):
    propagate thermal state or ingest measured T history
    when recipe stabilization criterion met: schedule MEASURE

on_measure(test, part, attempt):
    if unsupported conditions: flag OUT_OF_DOMAIN; route HOLD
    if contact or instrument invalid: record invalid attempt; apply explicit policy
    else:
        x = latent_property(part, test, actual_T, history)
        b = shared_bias(tester, site, calibration_epoch)
        eps = keyed_random(part.id, test.id, attempt, "repeatability")
        y = quantize(x + b + contact_effect + eps, resolution)
        evaluate exact programmed acceptance interval and flags
        append immutable test record (do not overwrite previous attempt)

on_decide(part):
    combine required item and temperature results
    apply finite retest policy / soft-hard bin mapping
    update shipment status only once after final disposition
    record actual conforming state separately from observed decision
```

[권고] 공통난수 비교에는 제품/항목/측정 시도/원인별 결정적 키를 사용하여 정책에 따라 재시험 경로가 달라져도 앞선 잠재값과 공통 계측원인을 재추첨하지 않게 한다. snapshot에는 상태, 난수 키/카운터, 교정 epoch, 레시피 버전, pending events, 반복 이력을 포함한다. 시뮬레이션의 고유 DUT 개수는 대기+시험+보류+최종분류로 보존. 이 부분은 표준 요구가 아닌 재현 가능한 프로젝트 구현 설계다.

### 6.2 계수 취득 순서 및 AMS 연계

[권고] 계수는 순서대로 독립 취득한다.

1. 데이터시트와 실제 프로그램을 대조해 제품 한계와 시험 한계 분리.
2. 기준기와 ATE를 여러 값·온도에서 교차 측정해 bias와 uncertainty budget 작성.
3. 동일 DUT 온도별 측정으로 제품 beta 및 실제 특성분포를 추정.
4. 고정 조건 반복과 site/재장착/시간 변화로 σ_rep, σ_repro, covariance 추정.
5. 조건부 합격확률 모형으로 첫 수율을 예측하고, retest 관측으로 transition 검증.
6. 규격 자체와 guard band, 계측기 교정, 온도 안정화, 접촉 점검을 다른 레버로 제공.

근거: https://doi.org/10.1002/qre.1001 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012

AMS에 제공할 관측은 원 측정값, 기준기 잔차, 온도별 bin flip, site bias, contact/timeout flag, 실제 시험 온도와 설정 차이, 교정 이후 경과시간, guard-band revision 등이다. 공통 온도나 site 편향으로 yield가 하락해도 잠재 제품 품질이 나빠졌다고 자동 확정하지 않는다. 반대로 실제 제품 편차 증가를 단순 tester noise로 지워서도 안 된다. 이 구분이 제조/시험 공정 원인 및 대응 레버를 분리하는 목적이다.

## 7. 검색 한계와 남은 증거 (명시적 not found)

- 실제 양산 package FT의 개별 DUT별 온도·반복·시험 규격·가드밴드·bin·기준계 및 ATE 불확도를 모두 결합한 공개 원시 데이터: **not found**.
- 보편적으로 적용 가능한 ATE Gaussian σ 범위, 시험기–site–socket 상관계수, 온도별 false-accept/false-reject 실측 비율, 실제 제품별 내부 guard band: **not found**.
- 대상 공장/패키지의 온도 안정화 시간, 열시정수, 개별 장치의 실제 고온·저온 재시험 결과: **not found**.
- 공개 GaN 논문은 온도별 중앙값·통계 및 실험조건을 확인했으나 개별 30회 원시 파일과 독립 절대 온도/전기 계측불확도: **not found**.
- 실제 FT 검증의 고객 DPPM, 비용 목적, 허용오차 및 봉인 데이터가 주어지지 않음: **not found**. 따라서 검증 계약의 수치 예시는 설계 제안이고 실제 합격 판정 아님.
- 원문 접근 한계: JCGM PDF와 BIPM 비교 보고서 일부 페이지를 열고 스크린샷을 확인했지만 일부 다른 페이지와 NI PDF 스크린샷은 캐시 실패. NI 텍스트 원문은 열람했다. Lee & Lee의 MDPI 직접 열기 및 일부 DOI 접속은 실패했으나 검색에서 반환된 논문 전문 본문·표를 확인했다. ILAC 공식 다운로드는 timeout으로 공개 사본을 병용했다. Zenodo ZIP 내용은 열지 못했다. 공개 원문 및 표 위치의 확인 범위를 넘는 주장은 하지 않는다.
- 조사 검색어 범위: JCGM conformity assessment guard band, ILAC G8 decision rules, semiconductor final test test limits guardbands, ATE golden device retest temperature, multisite GR&R, temperature sensitive electrical parameter packaged GaN, STDF V4, reference device uncertainty and interlaboratory comparison, Zener voltage standards, Zenodo temperature electrical measurement datasets. 일반 웹 검색의 범위 내 결론이며 체계적 전수 문헌고찰은 아니다.

**최종 판정**: 확립된 확률식과 독립 계측을 결합한 모델 구조는 채택 권고. 장비와 제품 계수는 출처에 명시된 조건 외에는 이식하지 않는다. 실제 패키지 FT의 bin assignment 정확도는 미검증으로 남긴다.

## 8. 권고 ↔ 근거 URL 최종 매핑표

| ID | 채택 권고 | 근거 및 원문 URL | 증거 수준/남은 일 |
|---|---|---|---|
| S120-R01 | 제품 규격과 ATE acceptance limit, soft/hard bin 분리 | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://doi.org/10.1002/qre.1001 ; https://www.ti.com/lit/ds/symlink/lm35.pdf ; https://roos.com/roos/documentation.nsf/0c32be87a150d6a988256915007beaf9/92102f712ce51df48825783800832332/%24FILE/STDF%20Spec%20V4%202007.pdf | 정의·제품/파일 형식 사례 확인 |
| S120-R02 | 실제 온도 및 동일 DUT의 잠재 특성 보존, 온도별 beta | https://www.mdpi.com/2079-9292/15/18/4068 ; https://doi.org/10.1002/qre.1001 | 선형 모델 직접 사례; 제품별 재계측 |
| S120-R03 | Type A/B, 교정·반복·재현·양자화 불확도 분리, 공분산 기록 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.ni.com/docs/en-US/bundle/calibration-executive/page/pxie-6570-6571-calibration.html | 확립 계측법, 실제 셀 예산 pending |
| S120-R04 | ATE 사양을 σ로 오인하지 않고 기기 유효조건 강제 | https://download.ni.com/support/manuals/375726e.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e | 제조사 수치 확인; 잔여 bias 독립 측정 |
| S120-R05 | CDF 합격확률 및 FA/FR 결합분포 적분 | https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf/fe9537d2-e7d7-e146-5abb-2649c3450b25 ; https://doi.org/10.1002/qre.1001 | 식 및 정의 확립; 정규/독립 가정 검증 |
| S120-R06 | 가드밴드 폭을 정책변수로 두고 특정 위험·전역 위험·출하 DPPM 분리 | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://www.isobudgets.com/wp-content/uploads/2021/12/ILAC-G8-09-2019-Guidelines-on-Decision-Rules-and_Statements-of-Conformity.pdf | 표준/유도; 제품 위험 한계 not found |
| S120-R07 | 재시험 이력·공유오차 및 다온도 합성 bin 상태기계 | https://doi.org/10.1002/qre.1001 ; https://patents.google.com/patent/US10386405B2/en ; https://www.mdpi.com/2673-4117/4/4/169 | 모델·구현 사례; 실제 전이 데이터 not found |
| S120-R08 | 대리 실험: BIPM 전압 기준기 보정/측정 불확도와 일자별 자료 | https://www.bipm.org/documents/20126/45254323/APMP.EM.BIPM-K11.4.pdf/a2e6e880-0078-e987-6fe1-06f5367df742 ; https://www.nist.gov/publications/complete-characterization-zener-standards-10-v-measurement-assurance-program-map-0 | 국가기관 실측; Table 2–6, FT bin 아님 |
| S120-R09 | 온도별 GaN 반복 데이터로 온도 특성/반복성 검토, 보편 계수 전용 금지 | https://doi.org/10.3390/electronics15184068 ; https://www.mdpi.com/2079-9292/15/18/4068 | 특정 조건 직접 측정, 원시/절대 불확도 not found |
| S120-R10 | 독립 lot, DUT, site hold-out과 사전 허용오차·미완료 기록 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://ilac.org/publications-and-resources/ilac-guidance-series/ ; https://doi.org/10.1002/qre.1001 | 검증 프로토콜 제안; actual FT not run |
| S120-R11 | 희귀 결함의 분모를 구분하고 미검증 꼬리 예측을 표시 | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 | 확률 정의와 이항식 직접 유도; 목표별 표본 필요 |
| S120-R12 | 열평형/온도 창 및 비선형·히스테리시스·접촉 이상을 별도 상태로 모델링 | https://www.mdpi.com/2079-9292/15/18/4068 ; https://www.analog.com/media/en/technical-documentation/data-sheets/ADR318.pdf ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc41.htm | 측정 사례/권고; 대상 셀 열계수 not found |
