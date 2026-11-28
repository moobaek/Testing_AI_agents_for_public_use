---
id: S120-webgpt-critic
question_id: S120
domain: semiconductor-processes
source: webgpt-critic
title: 최종 전기검사의 온도·접촉 오차와 오분류
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_FINAL_TEST 행의 공정 모델·실측 연결 한계
---
# S120 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S120 비판 보고서 — 패키지 최종시험 빈 배정: 가드밴드·재시험·온도 모델은 언제 실패하는가

조사일: 2026-11-29. 대상: TAKT 제조 시뮬레이터의 몰딩 이후, mark & pack 이전 package final electrical test(FT). 관점: 반대 증거, 실패 사례, 무효 결과, 숨은 가정, 반대로 결론이 성립하는 조건. 일반 채팅의 웹 검색과 GitHub 플러그인만 사용했으며 Deep Research는 사용하지 않았다.

선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S120/webgpt.md (master, 읽은 blob SHA 42f9cde41ebb3806c9b2b75809c1ee25818a9718). 이 보고서의 기본 구조인 온도 조건부 잠재 특성, 계층적 계측오차, 가드밴드, 재시험 상태기계를 전제로 하며 표준 정의·LM35A 예시·GaN 및 전압 기준기 자료를 다시 소개하지 않는다. 새 증거를 우선한다. 정의가 필요한 부분에서만 기존 표준을 재인용한다.

표기: **[확립]** 수학적 귀결·표준 또는 해당 실험의 직접 관측. **[실측 사례]** 특정 장비와 제품에 한정된 관측으로, 독립 재현 일반화는 별개. **[계산 사례]** 문헌의 수치 해석 또는 모형 기반 계산, 실제 양산 결과가 아님. **[관행]** 산업 지침 또는 특정 구현. **[쟁점]** 주장의 일반화·외적 타당성 미확립. **[제안]** 우리 엔진을 위한 선택이며 표준값이나 실측값이 아님. **not found** 이번 검색에서 확인할 수 없었음; 존재하지 않는다는 뜻은 아님.

## 0. 요약 및 반대 측 판정

기본 모델을 폐기할 필요는 없지만, 정규오차 CDF를 제품군 전체의 고정된 물리법칙으로 채택하면 안 된다. 가장 위험한 실패는 시뮬레이터의 평균 수율이 맞더라도 **틀린 이유로 맞을 수 있다**는 점이다. 온도 추정 실패, 특정 site의 편향, 재시험 선택 편향, 제품의 실제 변화, 통계적 선별, 측정 범위·유효성 오류가 모두 같은 fail count를 만들 수 있다.

| 반증/한계 | 실제로 확인한 내용 | 기존 설계에 주는 반대 결론 |
|---|---|---|
| 가드밴드가 넓을수록 무조건 좋다 | Sandia의 계산 비교에서 보수적인 U95가 높은 오불합격을 유발; RP10도 특정 조건에서 목표 오합격을 초과 | 비용·정책·분포 조건 없는 단일 안전계수 금지 |
| TUR 4:1이면 오합격 2% 보장 | 제품 분포 치우침 및 비정규성에서는 보장 실패 | TUR은 성능 요약이지 위험 보증이 아님 |
| 공정 데이터의 상관성이 원인이다 | 실제 다중 site 시험에서 합쳐 보면 상관되지만 site별로는 상관되지 않는 사례 | AMS의 PCA·원인 순위에서 site 교란 제거 전 인과 판단 금지 |
| 온도 코드나 설정온도가 곧 DUT 온도 | 실제 MEMS FT에서 handler 교정 방법에 따라 전압 산포가 크게 달라짐 | 실제 온도와 계측 경로가 독립 확인되지 않으면 품질 변화로 분류 금지 |
| 반복시험의 pass 회복이 품질 개선이다 | 확률의 합집합을 취하면 실제 불량도 통과할 확률이 커짐; 동일 bias에서는 반복의 이득 소멸 | 재시험 정책별 출하 위험을 재계산해야 함 |
| PAT fail은 반드시 규격 부적합이다 | PAT는 규격 적합품도 통계적 이상으로 선별하는 별도 목적 | 전기적 부적합과 신뢰성 선별 및 처분 bin 분리 |
| golden unit 전량 합격이 검증이다 | 동일 golden set 재사용, 경계 대표성 부족, 기준기 불확도 미공개 | 검증 데이터와 보정 데이터 분리, 경계용 표본 확보 |

근거: Collin J. Delker, 2021, Sandia report SAND2021-8069, https://www.osti.gov/servlets/purl/1855029 ; Delker, 2021, NCSLI Measure, https://doi.org/10.51843/measure.13.2.6 ; Delker, 2023, NCSLI Measure, https://ncsli.org/mpage/MJ_V15_A2 ; Nik Sumikawa, Li-C. Wang, Magdy S. Abadir, 2012, IEEE International Test Conference, https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf ; Arianne Marie M. Holgado et al., 2021, International Journal of Electronics and Electrical Engineering, https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; AEC-Q001 Rev-D, 2011, https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf . 재시험 합집합 결론은 §3의 직접 유도.

최종 채택 수준: **모델 후보 채택 / 조건부 수학 검증 가능 / 실제 셀 계수 부분 근거 / 독립 실제 FT 검증 미완료**. 실험실 기준기나 시뮬레이션 기반 논문만으로 생산 불량률 또는 출하 DPPM을 승인하지 않는다.

## 1. (a) 공정 경계에서 생기는 오판: 무엇이 실제로 변화하는가

### 1.1 세 종류의 진실을 구별하지 않으면 정답이 틀린다

[제안] 시작은 동일한 물리 DUT가 시험 셀에 투입되는 사건, 끝은 모든 필수 시험 및 재시험 규칙을 거친 유효한 최종 처분으로 정의한다. 그러나 다음 상태는 같지 않다.

| 상태 | 의미 | 분리해야 하는 이유 |
|---|---|---|
| C_spec | 정해진 온도·전원·부하·시간 조건에서 DUT 자체의 전기적 규격 적합 | 관측오차로 fail할 수 있음 |
| C_reliability | 장기간 사용/스트레스 후 발생하는 잠재 신뢰성 결함에 관한 상태 | 현재 전기시험 pass만으로 확인되지 않음 |
| V_meas | 실제 실행된 시험의 계측 및 자극 유효성 | 접촉 실패·미실행·범위 오류를 물리 불량으로 볼 수 없음 |
| B_attempt | 해당 시도에 부여된 관측 bin | site·온도·규칙에 따라 바뀔 수 있음 |
| B_final | 전체 시도 및 정책에 따른 최종 품질/성능 등급과 출하 처분 | 단일 시도와 동일하지 않음 |

근거: AEC-Q001 Rev-D Appendix 1은 제품 규격과 통계적 이상치 한계를 구별한다. https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; Sumikawa et al. (2012)의 시험 후속 스트레스 사례 https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf . 계측 유효성과 bin 상태 분리는 프로젝트 설계 권고.

정상적 비파괴 FT만 대상으로 하면 C_spec이 보존된다고 가정할 수 있다. 그러나 트림·프로그래밍·실제 스트레스가 포함된 레시피는 다른 사건으로 취급한다. Holgado et al. (2021) §I의 MEMS FT 사례는 교정과 trim을 공정에 포함한다. Sumikawa et al. (2012)은 burn-in 뒤 서로 다른 시점에서 실패가 드러나는 사례이며, 이것을 일반 FT가 항상 DUT를 손상한다는 주장으로 옮겨서는 안 된다. 두 근거: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf .

### 1.2 최소 계측 계약: 누락된 입력은 모델 오차로 숨기지 말 것

| 필수 입력 | 측정·기록 방법 (우리 설계) | 실패 판정 근거 |
|---|---|---|
| L_spec,H_spec [V,A,Ω,ps 등] | 제품/고객 승인 규격의 조건과 버전, 보증·시험 한계 분리 | 적합성 기준과 수락 기준을 구분: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| L_test,H_test, PAT limit [동일 단위] | 실행된 프로그램의 실제 한계 및 업데이트 시각; 예외·반올림·등호 포함 | 규격과 PAT를 동일시할 수 없음: https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf |
| y_ref, u_ref, U_ref, k, y_ATE [전기 단위] | 동일 DUT의 교정된 독립 기준계 판독, 불확도 성적서·범위·분해능·자극 조건; 표준불확도 u와 확장불확도 U 구별 | 비선형 불확도 전파: https://www.bipm.org/en/doi/10.59161/jcgm101-2008 |
| T_set,T_handler,T_case,T_junction [°C], u_T [K] | 설정, readback, 물리 측정 위치와 실제 시간 이력, 센서 교정, dwell 및 발열량 | handler와 DUT의 교정 차이 사례: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf |
| site/socket/calibration_epoch/fixture | 동일 DUT를 site 및 장비 간 교차 측정, 재장착·청소 여부와 순서 기록 | site 교란: https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf |
| reference device ID 및 lot, test order | 연속값과 최초·재시험·최종 bin을 원자료로 보존; 최초 pass 표본도 진단 재시험 | 선택된 fail만 반복하면 합격군의 불안정성 추정 불가(§3의 조건부 확률) |
| test validity, timeout, test omission | 필수 시험 목록과 미실행/중단 플래그; invalid, hold, reject를 따로 집계 | 관측이 없으면 실제 적합을 알 수 없다는 논리적 귀결; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |

실제 대상 공장의 내부 프로그램, 장비 교정 성적서, package별 시험온도 및 기준 DUT의 정답: **not found**. 한계나 계수에 가짜 산업 기본값을 부여하지 않는다.

### 1.3 실제 반례: handler 열 교정과 DUT 측정이 일치하지 않음

[실측 사례] Arianne Marie M. Holgado, Christopher M. Salazar, Jon Rainiel R. Jimenez, Glenn V. Magwili, Febus Reidj G. Cruz (2021), International Journal of Electronics and Electrical Engineering 9(3), 52–58, *Test Temperature Calibration Using Inertial MEMS Voltage-Temperature Characteristics for ATE Setup*. NI STS tester와 Delta Matrix handler, chip-scale MEMS accelerometer의 온도 감응 diode voltage를 사용했다. 기존 정적 교정과 DUT 기반 교정의 비교에서 차이가 관측되었다. §III–IV, Table I/II, Figures 10–13. DOI https://doi.org/10.18178/ijeee.9.3.52-58 ; 공개 전문 https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .

이 사례는 열 상태를 handler 설정으로 대체하는 관행을 반박한다. 그렇지만 diode voltage로 온도를 역추정하는 방법 자체도 전기 계측 오차, 소자별 온도 기울기 및 기준전압에 종속되므로 이를 절대 참온도로 등록하면 순환 검증이 된다. 독립 교정계가 필요하다. 실제 관측 수치와 그 해석 한계는 §4–5에 기록한다.

추가 온도/시간 이력 반례: Leoncio D. Lopez, Vidyu Challa, Michael G. Pecht (2009), IEEE Transactions on Device and Materials Reliability 9(1), 80–86, *Assessing the Reliability of Elastomer Sockets in Temperature Environments*. 서버용 IC elastomer socket의 접촉저항이 장시간 시험 중 오히려 감소하는 경우가 보고되었다. 따라서 모든 열화가 삽입 횟수에 비례하여 저항을 증가시킨다는 모델은 보편 법칙이 아니다. 단, 서버의 장기 접속 실험이며 FT 소켓 삽입 수명과는 다른 조건이다. https://doi.org/10.1109/TDMR.2008.2012117 ; 저자 기관 초록 https://www.prognostics.umd.edu/articles/abstracts/2009/Assessing_Reliability_Elastomer.html .

## 2. (b) 정규분포, TUR, 가드밴드의 실패 조건과 대안 지배식

### 2.1 최소 조건부 모형을 유지하되 분포를 고정하지 말 것

[제안] 단일 연속 측정항목을 예로 든다. 제품의 참 특성을 x_i(T,c,h), 관측값을 Y, 실제 적합 영역을 C=[L,H], 수락 영역을 A=[a_L,a_H]라 한다. c는 전원·부하 등 레시피 조건, h는 시험·스트레스 이력, T는 해당 물리 위치의 DUT 온도, x,Y,L,H,a는 V/A/Ω/ps 등 동일 단위다. 내부 가드밴드는 a_L=L+w_L, a_H=H−w_H이고 w 역시 같은 단위다. 시험이 유효하다는 조건에서 다음 모형을 사용한다.

$$Y=Q_q\{x_i(T,c,h)+b_{s,e}+b_T(T_{\rm inst}-T_{\rm cal})+\eta_Z+\epsilon_Z\}.$$

s=site, e=교정 epoch, b=잔여 계통오차[전기 단위], b_T[전기 단위/K], q=양자화 단위, Z=접촉·측정범위 등 유효 상태, η_Z=조건별 편향, ε_Z=단기 오차. 고정되어 있으나 모르는 b를 DUT마다 다시 추첨하지 않는다. 유효 상태에서 양자화를 무시할 수 있을 경우, 편향을 b로 합치고 잔차 누적분포를 F_z라 하면:

$$p_A(x,z)=F_z(a_H-x-b)-F_z((a_L-x-b)^-).$$

왼쪽 극한은 양자화·점질량·등호 처리용이다. 양자화가 중요하면 표시값 자체의 이산 PMF를 합산한다. 정상 Gaussian은 F_z(v)=Φ(v/σ_z)인 특수 사례이며 σ_z는 해당 조건에서의 표준편차[전기 단위]. 반대로 잔차 혼합분포, 경험 CDF, 포화/오버레인지 등이 존재하면 이 형태 또는 측정 함수 전체를 사용해야 한다.

근거: JCGM 101:2008 §5.4, 분포 전파 및 Monte Carlo 적용 조건 https://www.bipm.org/en/doi/10.59161/jcgm101-2008 ; Collin J. Delker (2021), NCSLI Measure 13(2), 45–55, *Evaluating Risk in an Abnormal World: How Arbitrary Probability Distributions Affect False Accept and Reject Evaluation*, https://doi.org/10.51843/measure.13.2.6 ; 공개 발표 SAND2020-8025C https://www.osti.gov/servlets/purl/1812585 . 위 상태식은 기존 모델을 비정규·유효성 조건으로 확장한 제안이다.

### 2.2 오합격의 분모가 바뀌면 같은 숫자의 의미가 사라진다

[확립/직접 유도] 동일한 모집단의 유효시험에서 참값과 상태의 결합밀도 f(x,z)를 사용한다(이산 z는 합). 아래는 두 종류의 최종 처분만 있는 단순 예; hold가 있으면 reject와 구분해서 별도 전이로 확장한다.

$$R_{FA}=\int_{x\notin C}\sum_z p_A(x,z) f(x,z)\,dx,$$
$$R_{FR}=\int_{x\in C}\sum_z [1-p_A(x,z)] f(x,z)\,dx.$$

Y_t=P(A), Y_m=P(C), 모두 무차원 비율. 구분해야 하는 수치는 다음과 같다.

| 지표 | 식 | 분모 |
|---|---|---|
| 전역 오합격 R_FA | P(A∩¬C) | 전체 입력 모집단 |
| 부적합 조건 오합격 | R_FA/(1−Y_m) | 실제 부적합 |
| 출하 부적합 DPPM | 10^6 R_FA/Y_t | 수락/출하품 |
| 전역 오불합격 R_FR | P(¬A∩C) | 전체 입력 모집단 |
| 적합품 조건 오불합격 | R_FR/Y_m | 실제 적합품 |
| 개별 측정 특정 위험 | P(¬C\mid Y=y,z) | 해당 판독·조건의 조건부 확률 |

특정 위험은 사후분포 p(x|y,z)로 계산한다. 베이즈식 p(x|y,z) ∝ f(y|x,z)f(x|z); 정규 측정오차를 가정해도 제품 prior가 평탄하지 않으면 사후분포가 그대로 정규/대칭이라고 단정할 수 없다. 분모가 0이면 0%가 아니라 undefined다. 출하품 DPPM과 전역 false accept를 혼용하면 안 된다. 최종 정책에서 hold, scrap, rework, ship을 구별하고 unique DUT로 분모를 고정할 것. 근거: JCGM 106:2012 §9 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; Chung-Huang Yeh, Jwu E. Chen (2023), Journal of Electronic Testing 39, 207–225, 식 (3)–(4), https://doi.org/10.1007/s10836-023-06051-0 ; 공개 원문 https://www.eng.auburn.edu/~vagrawal/JETTA/FULL_ISSUE_39-2/P06_39-2_Yeh_p207-225.pdf .

### 2.3 TUR 4:1의 보장 실패: 분포 중심과 꼬리

[계산 연구] Collin J. Delker (2023), *A Guardbanding Method for Managing False Accept Risk under Process Bias*, NCSLI Measure 15(1), 24–29. 전통적인 TUR 기준은 제품 분포가 규격 중심에 놓이는 경우에 의존하며 한쪽 한계로 이동하면 목표 전역 PFA 2%를 달성하지 못할 수 있다고 지적한다. 제품 편향에 대응하는 방법을 제안했으나 모든 분포와 임의 편향에 대한 보장으로 해석하지 않는다. 공개 초록 확인, 전문 및 새로운 계수의 독립 재현: not found. https://doi.org/10.51843/measure.15.1.2 ; https://ncsli.org/mpage/MJ_V15_A2 .

대칭 규격 중심 m=(H+L)/2, 반폭 S=(H−L)/2, 확장불확도 U=k u_c인 경우 TUR=S/U이다. 단위는 분자·분모 동일, 비율은 무차원. TUR이 높아도 제품분포가 경계에 집중되는 경우 위험이 높아진다. 예를 들어 한계 H 바로 위에 대부분의 불량이 몰리고 오차가 대칭이며 w=0이면, 해당 부적합의 수락확률은 경계에서 약 1/2로 접근한다. 이는 식의 직접 귀결이지 실제 양산 비율이 아니다. 근거: Delker (2021) 위 발표 슬라이드 8, https://www.osti.gov/servlets/purl/1812585 .

[직접 유도] 동일 표준편차라도 tail은 다르다. 상한시험 A=(-∞,H], 참값 x=H+3u, unbiased noise. 분포 N(0,u²)이면 p_A=Φ(−3)≈0.00135. 대조 분포는 ε=0(확률 0.99), −10u 및 +10u(각 0.005)이다. 평균 0, 분산 u²는 같지만 p_A=0.005로 약 3.7배이다. 합성 점질량 예제이며 실제 ATE의 꼬리 비율이라는 주장은 아니다. Monte Carlo만 적용해도 입력 분포를 잘못 지정하면 같은 오류를 반복한다. 근거/동기: https://doi.org/10.51843/measure.13.2.6 ; https://www.bipm.org/en/doi/10.59161/jcgm101-2008 .

정규성을 아예 가정하지 않고 평균 0과 유한 분산 u²만 알 때 한쪽 Cantelli 부등식은 다음과 같이 직접 얻는다. t>0에 대해 P(ε≤−t)≤u²/(u²+t²). 경계 바로 밖에서 t=w이고 w=2u이면 상한은 0.2이다(정규 CDF 0.02275와 다름). 예를 들어 임의의 a≥0에 대해 P(−ε≥t)≤E[(−ε+a)²]/(t+a)², a=u²/t로 최소화한다. 이 상한은 느슨하고 제품별 실제 위험 추정값도 아니다. 의미는 평균·분산만으로 2σ 안전성을 보증할 수 없다는 것이다. 이 식은 직접 수학 유도; 실제 적용 배경 https://www.osti.gov/servlets/purl/1812585 .

### 2.4 비정규성은 항상 위험을 늘리는 것도 아니다

[계산 사례] Delker (2020 발표, 2021 저널), NCSLI/Sandia. 비선형 계측식 Y_corr=(X_cal/X_meas)Y_meas의 예에서 모든 입력은 정규라도 분모가 확률변수이므로 출력이 비대칭이다. 입력은 Y_meas=698±20 nm, X_meas=180±20 nm, X_cal=182±5 nm (k=1). 발표 자료의 특정 위험 비교:

| 규격 | 정규 근사 | Monte Carlo 히스토그램 |
|---|---:|---:|
| Y_corr <900 nm | 0.90% | 2.97% |
| Y_corr >550 nm | 2.75% | 0.80% |

출처: https://www.osti.gov/servlets/purl/1812585 , 슬라이드 13 및 인접 예제, https://doi.org/10.51843/measure.13.2.6 . 전기 FT 자체의 데이터는 아니며 비선형 보정, 비율 특성 및 비대칭 잔차를 잘못 정규화하는 모델의 반례다. 위험의 과대평가도 과소평가도 가능하다. 기존 선형 모델을 무조건 복잡하게 할 이유는 없으며 입력 분포와 해당 경계에서의 적합성부터 시험해야 한다.

### 2.5 지나친 가드밴드: 품질 개선과 수율 손실의 비대칭

[계산 연구] Delker (2021), Sandia SAND2021-8069, *Evaluation of Guardbanding Methods for Calibration and Product Acceptance*, §2–4, Figures 3-1/3-2. 대칭 규격·unbiased normal의 조건에서 RSS 수락 반폭은

$$A_{\rm RSS}=S\sqrt{1-1/TUR^2}.$$

기존 Dobbert 방식은 다음과 같이 수락 반폭을 정한다.

$$A_{\rm D}=S(1-M/TUR),\quad M=1.04-\exp(0.38\ln(TUR)-0.54).$$

S,A_RSS,A_D는 측정량 단위, M 무차원. 위 1.04, 0.38, 0.54는 특정 계산 목표를 위해 적합한 경험계수이며 ATE 물리계수가 아니다. RSS의 제곱근은 TUR≥1에서 실수이고, 논문 비교/권고 창과 같다는 뜻은 아니다. 보고서 §4는 Dobbert 식을 TUR>4에 적용하면 수락 한계가 규격 바깥으로 이동할 수 있어 권고하지 않는다. 해당 비교에서 ITP=95%, TUR 1.5–4의 RSS 및 Dobbert 전역 PFA는 약 0.6% 수준인 반면 U95는 오불합격이 큰 선택이며 RP10은 조건에 따라 PFA 2%를 넘는다. 이 수치는 모델 비교이지 제품 검증이 아니다. https://www.osti.gov/servlets/purl/1855029 ; https://doi.org/10.2172/1855029 .

[제안] 고정 정책에서 가드밴드 확대는 수락 집합의 부분집합 관계 A_new⊂A_old 때문에 전역 PFA를 늘리지 않고 PFR을 줄이지도 않는다. 그러나 수율, 폐기, 재시험 비용이 함께 변한다. 가드밴드를 완화하는 선택도 위험과 비용 목적상 정당할 수 있지만 실제 제품 및 고객 허용 위험 안에서만 허용한다. 고객 요구, 제품 분포, 비용 가중치가 없으면 최적 w는 not found. 모든 guard-band 계산은 정책 모듈이고 공통 물리의 상수로 기록하지 않는다.

## 3. 재시험·다항목·선별: 좋은 성과가 오히려 더 나쁜 출하품을 뜻할 수 있음

### 3.1 반복의 이익은 독립성 및 합격 조합에 의존한다

[직접 유도] 같은 x와 조건의 각 시도에 합격확률 p=p_A(x), 시도 수 m을 가정한다. 조건부 독립이면 any-pass와 all-pass는 각각

$$p_{\rm any}(x)=1-(1-p)^m,\qquad p_{\rm all}(x)=p^m.$$

예를 들어 합성 DUT의 1회 p가 0.1인 실제 부적합과 p가 0.9인 실제 적합이라면:

| DUT 조건 | 1회 수락 | 3회 중 1회라도 수락 | 3회 모두 수락 |
|---|---:|---:|---:|
| 실제 부적합 | 10% | 27.1% | 0.1% |
| 실제 적합 | 90% | 99.9% | 72.9% |

이는 조건부 확률 예시로 양산 관측값이 아니다. 단순 fail→pass 허용은 회복률을 늘리지만 불량도 더 많이 통과시킬 수 있다. 반대로 모두 통과 규칙은 적합품을 더 많이 폐기할 수 있다. 움직이는 가드밴드와 다른 조건을 쓰는 논문의 정책은 이 단순 예와 동일하지 않다.

계측 편향 B가 공유되는 경우 p_B(x)=P(A|x,B)이고, B에 대한 기댓값 E를 사용한다.

$$p_{\rm all}=E_B[p_B(x)^m],\quad p_{\rm any}=1-E_B[(1-p_B(x))^m].$$

m≥1에서 볼록성 때문에 E[p_B^m]≥(E[p_B])^m, 1−E[(1−p_B)^m]≤1−(1−E[p_B])^m. 완전 공유오차로 모든 시험이 같다면 두 방식 모두 단일 시도의 p와 같다. 따라서 반복을 독립으로 가정하면 all-pass가 줄일 escape와 any-pass가 회복할 양품을 과대평가할 수 있다. b가 교정 오프셋이면 같은 site 재시험과 교정 후 타 site 재시험은 다른 전이다.

또한 평균을 판정할 때 m회 오차가 분산 σ², 모든 서로 다른 쌍의 상관 ρ를 가지면

$$\operatorname{Var}(\bar\epsilon)=\frac{\sigma^2}{m}[1+(m-1)\rho].$$

σ[측정 단위], ρ 무차원. ρ=1이면 평균화 이득 없음. 공통 B+독립 ε의 경우 σ_B²+σ_ε²/m. 이러한 계산은 직접 유도했고 실제 FT의 ρ는 not found.

문헌 비교: Yeh & Chen (2023), Journal of Electronic Testing, *Multiple Retest Systems for Screening High-Quality Chips*는 정규 DUT/시험 타이밍 모형과 IRDS 입력을 사용해 움직이는 한계 및 반복 정책을 평가한다. §2–3, Table 1, Data Availability. 모형의 개선 결과는 독립 참값과 온도별 실제 bin을 모두 가진 검증이 아니며 데이터는 요청을 통한 제공으로 명시된다. https://doi.org/10.1007/s10836-023-06051-0 ; https://www.eng.auburn.edu/~vagrawal/JETTA/FULL_ISSUE_39-2/P06_39-2_Yeh_p207-225.pdf . 이 결과가 틀렸다는 독립 재현 논문은 not found. 본 비판은 해당 결론을 범용 FT 실측 법칙으로 사용할 수 없다는 것이다.

### 3.2 다중 site의 가짜 상관과 실패 가림

[실측 사례] Nik Sumikawa, Li-C. Wang, Magdy S. Abadir (2012), IEEE International Test Conference, paper 19.3, *An Experiment of Burn-In Time Reduction Based On Parametric Test Analysis*. 자동차용 3축 가속도계 8 lots, burn-in 누적 10/24/48 h 뒤에 약 60개 파라미터를 hot/cold/room에서 반복한 연구. §4.1 Figures 7–10은 site를 합친 분포의 상관성이 개별 site에서 사라지고, 실패품의 이상치가 타 site의 정상 분포에 가려지는 현상을 보여준다. https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf .

[직접 유도] 두 측정항목 Y1,Y2의 전체 공분산은

$$\operatorname{Cov}(Y_1,Y_2)=E_s[\operatorname{Cov}(Y_1,Y_2|s)]+\operatorname{Cov}_s(E[Y_1|s],E[Y_2|s]).$$

첫 항이 0이어도 site 평균끼리 공변하면 전체 상관이 발생한다. 단위는 항목1×항목2의 물리 단위. 표준화·PCA 전에 실제 DUT의 차이를 지우지 않으면서 site/교정 편향을 분리해야 한다. site마다 할당된 lot가 다르면 site 평균을 무조건 빼는 방법도 실제 lot 차이를 제거할 수 있으므로 교차 기준 DUT가 필요하다. 실제 논문 Figure 8의 원시 전체 관측·독립 계측 불확도 및 site별 수치 상관계수는 not found.

별도의 실제 wafer probe 자료에서도 비슷한 현상이 있었다. Manuel J. Moreno-Lizaranzu, Federico Cuesta (2013), Sensors 13(10), 13521–13542, *Improving Electronic Sensor Reliability by Robust Outlier Screening*, §6.2 및 Figure 13과 후속 성능 비교. 289,080 dice, 알려진 고객 품질사건(CQI) 26건을 활용한 분석에서 다중 site를 구분하는 방법이 기존 방법보다 불필요한 선별을 줄이는 사례를 보고했다. CQI 발견은 전기적 허용 한계 기준 FA/FR와 다른 결과이며, wafer probe 사례를 package FT로 수치 이전하지 않는다. https://doi.org/10.3390/s131013521 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3859076/ ; https://www.mdpi.com/1424-8220/13/10/13521 .

### 3.3 다항목 독립 가정의 양방향 오류

[직접 유도] 모든 필수 항목을 통과해야 하면 전체 수락은 P(∩_j A_j|x,z)이다. 각각의 통과확률 p_j만 알고 독립성은 모르면

$$\max(0,1-\sum_j(1-p_j))\le P(\cap_j A_j)\le\min_j p_j.$$

이는 합집합 상한과 포함관계에서 유도했다. 예를 들어 두 항목 모두 p=0.99면 가능한 전체 수락은 0.98–0.99이고 독립이면 0.9801. 완전 공통 원인과 상호 배타 실패의 결과는 다르다. 상관된 측정에서 개별 위험을 단순 합산·곱셈하면 보수적일 수도 낙관적일 수도 있다. 반도체 site 교란의 사례: https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf . 제품군의 전체 항목 공동분포 및 온도별 공분산 범위 not found.

### 3.4 PAT(통계 선별)와 규격 가드밴드는 같지 않다

[관행/지침] Automotive Electronics Council, AEC-Q001 Rev-D (2011-12-09), Guidelines for Part Average Testing, §3 및 Appendix 1. 안정된 공정에서 규격과 별개로 통계적 이상치를 선별한다. Static PAT는 robust mean±6 robust sigma 규칙을 제시하고, 비정규 분포이면 다른 타당한 방법을 요구한다. PAT의 결과는 ELFR 등 잠재 신뢰성 결함과 일대일 대응한다고 볼 수 없다. AEC 공식 PDF 접근 timeout으로 공개 미러의 지침 원문을 확인했다. https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf .

[실측 사례] Moreno-Lizaranzu & Cuesta (2013)에서 site별 계측 이동 때문에 합쳐진 PAT 모집단이 다봉형으로 나타나는 현상을 확인한다(§6.2). 표준의 robust 방법이라고 하더라도 실제 물리 원인·제품군 분리 없이 단일 분포를 적합시키면 선별이 실패할 수 있다. https://doi.org/10.3390/s131013521 .

[제안] 규격 충족 및 측정오차로 인한 FR와, 고신뢰성 고객이 승인한 추가 PAT 선별을 별도 정의한다. PAT를 오불합격 통계에 무조건 합산하는 것도, PAT 통과를 실제 신뢰성 정답으로 삼는 것도 잘못이다. 동적 한계가 동일 lot의 데이터를 참조할 때 drift와 이상치의 발생 순서, freeze/recalculation, 통계 모집단과 버전을 엔진에 저장한다. 사용자 승인 없는 동적 완화는 하지 않는다.

## 4. (c) 실제로 확보한 수치와 독립성의 한계

아래 수치들은 이 프로젝트의 기본 파라미터가 아니다. 문헌마다 측정량과 장비가 다르기 때문에 전용을 금지한다.

| 출처 | 계수/수치 | 측정/계산 조건 | 전용 불가 이유 |
|---|---|---|---|
| Holgado et al., 2021, Figure 10, §IV.B | ATE diode 전압-온도 회귀 slope 약 −2.2 mV/K (4 sites, 그림의 표시 정밀도), site 온도 offset −0.34, −0.38, +0.85, +0.84°C | 해당 MEMS diode, 장비 및 전기조건의 교정 결과 | 개별 DUT slope·다른 장비와 다를 수 있으며 정확도·교정 불확도 미제공 |
| Holgado et al., Figure 13 | 두 test flow의 전압 SD 약 1.5233, 2.683 mV | 같은 20 golden unit, 4-site, 2.3 s 대 0.2 s | DUT 간 산포와 측정 산포가 섞임; 순수 반복 σ 아님 |
| Holgado et al., Table II | 기존 handler의 lot별 SD 5.7, 7.8, 10 mV 대 새 교정 handler 1.1, 1.1, 1.2 mV | 각 lot 350개, 이전 시험 후 A에서 재시험 | 순서·장비·site와 교정 효과가 교락될 수 있음 |
| Lopez et al., 2009 | 접촉저항 초기값 대비 최대 약 50% 감소 | elastomer socket, 25/55/75°C, 2,000 h, 서버용 접속; 일부 더 장기간 관측 | package FT test socket의 삽입·탈착 계수 아님 |
| Rubin & Oettinger, 1979, NBS SP 400-14, Appendix IV/Table IV-1 | junction–case 온도차에 대응하는 표본 SD 0.4–0.6°C; lot AA의 열저항 25°C 0.75±0.01, 60°C 0.78±0.01°C/W | power transistor, 6 mA 감응 측정, 가열 전압 20 V; TO-3 2 A, TO-66 1 A | 풀링된 반복 결과, 절대 측정불확도 및 FT bin 오차가 아님 |
| Delker, 2021, SAND2021-8069 | TUR 1.5–4, ITP 95% 비교; RSS/Dobbert PFA 약 0.6% | 대칭·normal·unbiased 제품/오차를 가정한 계산 | 전기 FT의 실측계수 아님 |

각 행 출처(전문·기관 초록): Holgado https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; Lopez https://www.prognostics.umd.edu/articles/abstracts/2009/Assessing_Reliability_Elastomer.html ; Rubin, Sherwin 및 Frank F. Oettinger (1979), *Semiconductor Measurement Technology: Thermal Resistance Measurements on Power Transistors*, NBS Special Publication 400-14, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-14.pdf ; Delker https://www.osti.gov/servlets/purl/1855029 .

실제 운영창에서 필요한 독립 계수에 관한 판정:

- DUT의 실측 온도계수 β: 일부 특정 device 자료 확인. 다른 제품 또는 온도창의 β는 not found.
- handler 열 시정수·실제 시험 순간 junction T, 자가발열량: 위 MEMS 시험 흐름의 시간은 관측했지만 열 전달계수로 역산할 독립 step response 및 입력 전력 이력은 not found.
- ATE 단독 반복 오차 σ_rep, site 공유 편향 분산 σ_site², socket별 접촉 상태 전이행렬, 열 이력 의존 상관 ρ: 본 대상 FT에 대한 독립 측정값 not found.
- 비정규 꼬리 가중치 π, 실제 제품별 고온·저온 FA/FR, calibration drift의 범위: not found.
- 계측기 표준불확도 u_ref, u_ATE, 온도 기준계 U_T와 포함인자: Holgado 논문에서 수치가 갖춰진 성적서 not found. 위 보고된 표본 SD를 이 값으로 대체하지 않는다.
- 실제 생산 제품의 규격 및 내부 온도별 guard-band, bin 우선순위: not found.

### 4.1 열 변화와 계측 편향의 식별 불능

전압 감응 온도계의 국소 모델을 y=a_i+β_i(T−T0)+b_s+ε라고 하자. 다른 값을 고정하고 T를 δT만큼 증가시키면서 b_s를 β_i δT만큼 감소시키면 y가 동일하다. β_i≠0인 경우조차 온도와 오프셋을 단일 판독으로 식별할 수 없다. 이는 직접 수학 유도다. 역추정 온도 \hat T=T0+(y−a_i−b_s)/β_i 의 불확도는 선형 독립 근사에서

$$u_T^2 \simeq \frac{u_y^2+u_a^2+u_b^2+(T-T_0)^2u_\beta^2}{\beta_i^2},$$

공분산이 있으면 추가 항을 넣는다. y,a,b는 V, β는 V/K, u_β는 V/K, u_T는 K. β가 0에 가깝거나 곡선이 단조가 아니면 역산 불안정/다중해이다. β를 DUT마다 독립 측정하지 않으면 실제 온도 차이와 DUT 고유 전압 차이의 혼동이 남는다. 근거: JCGM 101:2008 https://www.bipm.org/en/doi/10.59161/jcgm101-2008 ; Holgado et al. 식 (1)–(2) https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .

### 4.2 운영창 밖에 대한 결정

| 조건 | fallback(제안) |
|---|---|
| 검증 온도·전기자극·dwell·package 외삽 | out_of_domain, 보류. 알려진 방향으로 임의 보정하지 않음 |
| 열 구배, 미안정 및 self-heating | 실제 온도 계측 또는 독립 검증된 동적 열 상태 사용; 아니면 unknown |
| 공통오차·site 분포가 calibration 범위를 벗어남 | calibration alarm/hold; 제품 불량률로 흡수 금지 |
| 판독 해상도가 가드밴드 또는 위험 변화와 비슷함 | 양자화와 실제 등호 규칙으로 정확한 이산 판정, 부족한 계측 능력 명시 |
| 접촉·전원·자극 무효, timeout | invalid attempt, 필요한 자원 및 실제 재시험 규칙만 반영 |
| stress/trim 이후 DUT 특성 변화 | 비가역 상태 전이 추가, 동일 DUT의 새로운 상태를 저장 |
| 통계 선별 모집단 변화 | PAT 버전 동결/재검증; 이전 위험 모델의 자동 재사용 금지 |

근거: Holgado et al. https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; Sumikawa et al. https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf ; Lopez et al. https://doi.org/10.1109/TDMR.2008.2012117 ; AEC-Q001 Rev-D https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; JCGM 101 https://www.bipm.org/en/doi/10.59161/jcgm101-2008 .

## 5. (d) 공개 참조 소자 및 온도별 재시험: 어디까지 확인했는가

### 5.1 가장 직접적인 새 자료: MEMS golden device 20개

[실측 사례] Holgado et al. (2021), pp.54–57. 원문 https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .

| 자료 위치 | 공개 내용 | 공개되지 않은 핵심 |
|---|---|---|
| §III.B 및 Table I (인쇄 p.55, PDF index 3) | bench의 serial number 1–20에 대한 −40, 25, 125°C diode voltage. 챔버 soak 120 s | 교정 성적서 수치, 개별 T의 참값, 기준계 전기 불확도, 시점별 실제 온도 이력 not found |
| Figure 5 (p.54) 및 §IV.B/Figure 10 (pp.55–56) | ATE target±10°C의 측정 계획, 4개 site 온도 회귀와 offset | 모든 serial/site/온도에서의 개별 ATE y와 반복 원시 시계열 not found |
| Figures 12–13 (p.56) | 동일 20개 기준 DUT의 교정 후 판정과 두 흐름의 대응 그래프 및 기술통계, 모두 통과 | 각 온도별 paired attempt table, 실제 bin ID, 독립 기준 정답, 계측 uncertainty budget not found |
| Table II 및 Figure 14 주변 (p.57) | 3개 lot의 handler 전후 전압 산포 비교 | 원시 pairing table, 랜덤화 및 교차 순서의 완전한 데이터 not found |

논문의 ±3°C는 허용창이지 센서 표준불확도 u_T가 아니다. golden set은 온도 보정과 평가 모두에 사용되므로 Figure 13의 모두 통과를 새로운 DUT의 blind validation이라고 부를 수 없다. 정상 기준품에서 fail을 관측하지 못한 결과도 경계 근처 불량의 escape에 대해 정보가 약하다.

Table I의 두 행을 사용한 **사후 수치 반례**(전체 표는 논문 참조; 숫자는 원문 V를 그대로 사용):

| serial | −40°C [V] | 25°C [V] | 125°C [V] |
|---|---:|---:|---:|
| 1 | 0.7901 | 0.6561 | 0.4515 |
| 3 | 0.7560 | 0.6439 | 0.4428 |

기준 온도 두 점에서의 할선 β_c=(V25−V−40)/65 [V/K], 고온 할선 β_h=(V125−V25)/100 [V/K]. 저온 두 점의 직선을 고온으로 외삽한 값 \hat V125=V25+100β_c, 잔차 e=V125−\hat V125이다.

| serial | β_c [mV/K] | β_h [mV/K] | 예측 V125 [V] | 잔차 e [mV] |
|---|---:|---:|---:|---:|
| 1 | −2.0615 | −2.0460 | 0.44995 | +1.55 |
| 3 | −1.7246 | −2.0110 | 0.47144 | −28.64 |

직접 계산이며 통계적 유의성 판정은 하지 않는다. Serial 3의 큰 잔차는 비선형성, 온도 측정 편차, 실험 조건 변화 또는 기록 문제 중 무엇인지 이 표만으로 식별할 수 없다. 그 이유로 모델을 다시 적합해 잔차를 없앤 뒤 검증 성공이라고 보고하지 말 것. 이미 값을 열람했으므로 이 계산은 사후 반례이며 봉인된 hold-out 아님. 출처: Table I https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .

### 5.2 다른 반례 자료의 실제 공개 위치 및 부적합한 전용

| 문헌 | 표/그림·관측 범위 | 검증에 쓰지 못하는 부분 |
|---|---|---|
| Rubin & Oettinger, 1979, NBS SP 400-14 | Appendix IV pp.59–60, Table IV-1. 10주 동안 25°C에서 7개에 12–15세트, 60°C에서 3개에 22세트. TO-3는 두 온도에서 측정. 감응 전류 및 가열 조건 명시 | 각 반복의 원시행 및 독립 absolute uncertainty가 표에 결합되어 있지 않음. 물리량은 thermal resistance, bin이 아님. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-14.pdf |
| Sumikawa et al., 2012 ITC | Figures 7–10(site 교란), Figures 1–3(시간/온도별 fail 분포), §4.1 | 개별 DUT raw file, 절대 계측 uncertainty, 새 FT 제품의 정답 not found. burn-in 조건에서의 시간 변화가 추가됨. https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf |
| Moreno-Lizaranzu & Cuesta, 2013 Sensors | §6.2 Figure 13, CQI 기반 평가 | wafer probe의 선별이며 제품 전기규격 기반 FT FA/FR과 다름. 측정기 불확도/개별 원자료 not found. https://doi.org/10.3390/s131013521 |
| Delker, 2020/2021 | SAND2020-8025C slide 13 및 SAND2021-8069 Figures 3-1/3-2 | 비정규·가드밴드 산술의 검산용, 실제 전기 소자 retest 아님. https://www.osti.gov/servlets/purl/1812585 ; https://www.osti.gov/servlets/purl/1855029 |
| Yeh & Chen, 2023 | Table 1, Figure 6, 후반 IRDS 기반 예측, 데이터 제공 문단 | 모델 입력 및 시나리오이지 공개 온도층별 실측·independent truth 데이터가 아님. https://www.eng.auburn.edu/~vagrawal/JETTA/FULL_ISSUE_39-2/P06_39-2_Yeh_p207-225.pdf |

이 질문에서 요구한 **동일 package DUT의 전기특성 원시 반복값, 저온/상온/고온별 실제 센서 온도 이력, ATE·기준계의 불확도 예산, 실제 규격 및 bin과 재시험 전이를 동시에 제공하는 완전 공개 자료**는 not found. MEMS Table I은 기존 일반 보고서에서 찾지 못한 직접적인 참조 소자 온도별 표이지만 완전한 검증 데이터는 아니다.

## 6. (e) 반증 가능한 독립 검증 계약 — 결과를 먼저 보고 허용오차를 고르지 않는다

### 6.1 공개 데이터의 역할: 검산·사후 스트레스만 허용

[제안] V0 수식 검산: §2.3의 같은 분산·다른 꼬리, §3.1의 독립/공통오차, §3.3의 다항목 결합 반례를 고정 fixture로 만들어 analytic/수치 적분 결과와 이벤트 시뮬레이션을 비교한다. 확률 단위는 무차원 또는 pp, bin count는 unique DUT. 예시 코드 계약은 단일 사건·정규 CDF 절대오차 10^-8(결정적 계산에서만), Monte Carlo 검산은 목표 신뢰구간으로 판단한다. 이 값은 임의 프로젝트 수치 정밀도 제안이며 물리계측 허용오차가 아니다.

V1 공개 benchmark: Holgado Table I로 선형 모델의 온도 외삽을 사후 스트레스 검사한다(§5.1). 후속 담당자는 별도 검증자에게 serial별 고온 행을 숨기게 하고, 사용할 serial·모형·입력 순서와 δ를 먼저 동결한 뒤 같은 표에서 검산할 수 있다. 이미 공개 값이 확인된 이 보고서에서는 진짜 blind 검증을 완료했다고 주장하지 않는다. 기준기 불확도와 실제 bin이 없으므로 해당 벤치마크를 물리 검증으로 승격하지 않는다. 근거: https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .

### 6.2 V2 실제 FT held-out: 교차 온도 및 재시험 반증 실험

[제안; 아직 미실행] 제품으로 온도 감응 diode가 있는 packaged MEMS를 선택(연구자의 선택이며 사용자 지정 제품 아님). 실제 제품에서 승인된 전기자극 및 온도창을 확보할 수 없으면 계획 실행을 보류한다. 아래 온도는 Holgado의 사례를 재현하려는 조건이며 모든 제품의 승인 온도는 아니다. 실측 구성 참고 https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .

| 항목 | 사전 등록 내용 |
|---|---|
| 훈련군 | 기준 lot A의 DUT. 교정된 온도 기준계, 전압계 및 ATE의 교차 측정으로 β_i 또는 계층 β, 잔여 bias, site·재장착·시간 효과 및 잔차분포 추정. 기준 DUT와 양/부적합 경계 표본을 모두 포함. |
| hold-out 군 | 새로운 lot B, C의 DUT 전체; 추가로 훈련에서 보지 못한 site/교정 epoch를 별도 층으로 검증. DUT 반복이 훈련·검증에 분산되지 않도록 그룹 단위 봉인. 모델 고정 이후 기준값, ATE y, 실제 bin 및 추후 출하 라벨 공개. |
| 초기 상태 | 장비 교정기록, socket 상태, 제품 ID, 기존 이력, 기준 전원/부하, 환경, 초기 실제 T, 레시피 및 한계 버전. 알 수 없는 값은 누락 표시. |
| 온도 입력 이력 | 예시: 25→−40→25→125→25°C 또는 역순 대조군. 각 층에서 참조 챔버는 사례의 120 s soak를 시작 후보로 사용하되 독립 안정화 기준으로 확인. 실제 T_case/T_junction 또는 검증된 추정값, timestamp, 전력 기록. |
| 시험 시간 | 2.3 s와 0.2 s의 두 흐름을 사례 비교로 선택하되, 레시피의 실제 측정 aperture, stimulus 및 자원 점유 시간 구분. 순서 무작위화 및 교차 설계. |
| 반복 정책 | 최초 1회 필수, 결과와 무관하게 사전 선정된 DUT는 같은 site의 반복과 재장착 후 타 site의 진단 반복을 수행. 진단 반복은 생산 출하 결정에서 분리. fail-only 정책과 비교용 별도 팔. 실제 생산 정책은 동결. |
| 예측할 연속 관측 | 같은 DUT/온도/site/시도에서의 ATE y [mV], 독립 reference voltage [mV], 참조 기준의 온도 추정오차 [K], 반복 잔차 분포 및 site 간 paired difference. |
| 예측할 결정 관측 | 최초/재시험/최종 수락확률, unique DUT별 bin 전이, invalid/hold, 조건별 수율·FA/FR·DPPM. 실제 참조 적합 여부는 별도 봉인. |
| 대조 모형 | M0: pooled Gaussian/독립 반복/설정온도. M1: 실제 온도+계층 site/epoch bias. M2: M1+비정규 잔차·접촉 상태·실제 열 이력. 가장 작은 모형이 사전 조건을 통과하면 복잡화하지 않음. |
| 실패 시 | 특정 층 또는 꼬리가 실패하면 pooled 결과가 좋아도 물리 검증 승격 금지. 실패 위치와 원인 후보만 기록; 재적합하면 새로운 hold-out 필요. |

실제 제품 승인 온도/자극, sample ID, 기준기 성적서, 기존 bin, 허용 출하 품질 및 결과: not found. 따라서 데이터 확보 후 실행할 검증 명세이지 실제 독립 검증의 성공 보고가 아니다.

### 6.3 허용오차 사전 설정과 오차 단위

[제안] 먼저 고객/공정 목적에서 검증하고 싶은 최소 guard-band 변경폭 w_min [mV], 허용되는 출하 위험 D_max [DPPM], 양품 조건 오불합격 r_max, 수율 정책 비열등 한계 Δ_Y [pp], 관측 누락 한계를 정한다. 제품 규격 자체를 모델 허용오차로 자동 사용하지 않는다. 허용오차를 결과에 따라 완화하면 새 시험으로 처리한다.

예시 전압 예산 δ_V=w_min/4, w_min=4 mV인 합성 설계이면 δ_V=1 mV. 독립 기준계+실제 온도 오차의 전압 환산 확장불확도가 이 예산을 소진한다면 합격 판정을 내리지 않고 measurement capability insufficient로 기록한다. 이 4와 1은 예시 선택이며 Holgado의 실제 생산 한계가 아니다. 기준계의 불확도는 u_ref, 실제 DUT 온도의 u_T[K], 독립 계측 β[mV/K]를 이용하여 필요한 경우 u_eq²=u_ref²+(βu_T)²+...로 산정한다. 중복 성분 및 공분산 반영. 출처: https://www.bipm.org/en/doi/10.59161/jcgm101-2008 ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

| 검증량 | 식/단위/분모 | 사전 통과 조건(제안) |
|---|---|---|
| 층별 연속 bias | e_i=y_i−μhat_i [mV], bias=Σe_i/N_g [mV]; N_g는 해당 층의 유효 DUT 기준 첫 판독 수 | bias의 양측 불확도/신뢰구간이 ±δ_V 이내. 개별 잔차 분포도 확인 |
| 연속 RMSE | sqrt(Σe_i²/N_g) [mV] | 사용 목적에 맞춘 δ_RMSE와 계측 불확도 고려, 보정 후에 새 기준 설정 금지 |
| 온도 이력 | \hat T−T_ref [K] 및 max/MAE [K]; 기준 센서 위치 일치 | β의 보수적 범위를 이용해 온도 오차 전압 환산이 할당 예산 이내 |
| 수락 확률 | Brier=Σ(p_i−a_i)²/N_g, a_i=0/1, 무차원 | 미리 고정한 M0 대비 기준; 경계 거리별 calibration curve의 편차도 점검 |
| 층별 수율 | 100[Σa_i/N_g−Σp_i/N_g] [pp] | ±Δ_Y, 각 층별 독립/cluster 불확도 구간을 함께 보고 |
| FA·FR | §2.2에 명시한 분모별 비율/ppm | DPPM 및 FR 상한을 고객/내부 계약으로 각각 동결; 기준 indeterminate는 별도 |
| 재시험 전이 | 각 최초 bin과 조건에서 최종 bin count / 해당 최초 bin의 unique DUT count | 전이 행별 pp 오차; 지원 표본 부족은 not enough evidence |
| 결정 불능 | invalid 및 indeterminate DUT / 전체 투입 DUT, 비율 | 사전 허용 한도; 누락을 분모에서 조용히 제외하지 않음 |

기준 정답은 불확도를 가진 reference 결과에서 나온다. 기준 구간이 규격과 교차하면 확정 적합/부적합으로 강제하지 말고 indeterminate 상태로 보존한다. 데이터에서 원하는 성공 사례만 선택하지 않는다.

[직접 유도] 실제 부적합·출하품 등 해당 독립 위험 분모에서 관측 오류 0건이어도 신뢰수준 95%의 단측 이항 상한은 1−0.05^(1/N)이다. N=20의 합성 독립 검증이면 약 13.9%이고, 같은 20 golden unit 재사용을 독립 표본으로 셀 수 없으므로 실제 정보는 더 제한적이다. 희귀 DPPM 검증은 필요한 독립 분모를 계약에서 역산한다. 제품 lot/site/epoch의 군집성이 존재하면 독립 이항 근사를 그대로 쓰지 않는다. 이항식은 P(0)=(1−p)^N에서 직접 유도. 참고 위험 정의 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

### 6.4 실패를 가리지 않는 실험 설계

[제안] 전체 수율 차이만으로 모델 채택을 결정하지 않는다. 동일 제품 seed와 동일 입력 history에서 M0/M1/M2의 차이를 비교하되, 확률 예측은 다수 반복으로 계산하고, 관측자료의 실제 불확도와 분리한다. 경계 전용 표본은 위험 곡선을 검증하고 자연 발생률 표본은 전역 위험을 검증한다. 의도적으로 oversample한 경계 표본의 FA count를 전역 DPPM으로 보고하면 안 된다. 제품 조건별 자연 비중 ω_h를 독립적으로 얻었다면 R_FA=Σ_h ω_h R_FA,h, Σ_hω_h=1. ω_h가 없으면 조건부 위험만 보고한다. held-out 측정과 레이블에 접근하지 않은 사람이 계획 및 판정을 관리하는 방법을 권고한다. 근거: https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; site 교란과 실제 온도 사례 https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf ; https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .

## 7. 엔진과 AMS에 반영할 최소 변경

아래는 모두 프로젝트 제안이다. 일반 보고서의 상태기계를 다시 작성하지 않고, 실패 방지에 필요한 차이만 정의한다.

1. **분포 계약**: gaussian, empirical CDF, bounded, mixture 등을 선택 가능한 잔차 모듈로 둔다. 각 분포에 실제 추정 표본, 검증 온도, site, 시간, 불확도, 분포 적합 상태를 연결한다. 데이터가 부족하면 tail prediction unvalidated. JCGM 101 https://www.bipm.org/en/doi/10.59161/jcgm101-2008 .
2. **오차의 시간 소유권**: DUT 잠재 특성, 교정 epoch의 공유오차, site/socket 상태, 재장착·시도별 잔차를 분리한다. 같은 상태에서 snapshot/restore하면 공유 오차가 유지된다. 같은 불량의 재시험에서 잠재 DUT를 재추첨하지 않는다. site 자료 https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf .
3. **열 관측 계약**: 설정온도와 온도 readback, 실제 온도 및 불확도를 서로 다른 필드로 둔다. 동적 열 모델의 입력/출력이 없으면 hold 또는 explicit unknown. 전압 역산으로 교정하고 같은 전압만으로 검증하는 순환을 금지한다. https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf .
4. **정책/물리 분리**: 제품 규격, ATE acceptance, PAT, retest route, 최종 출하 조건을 각각 버전화한다. 규격 완화와 실제 품질 개선을 다른 레버로 분류한다. https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf .
5. **bin ledger**: unique DUT로 투입=대기+처리 중+hold+재작업+최종 처분 보존식을 점검한다(분류는 서로 배타적으로 구현). retest attempt는 별도 수. pass 증가가 투입 불량 또는 출하 위험 감소를 뜻하지 않으므로 둘을 독립 보고한다. https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .
6. **AMS 입력**: site별 편향 및 분산, 교정 후 경과, T_actual−T_set, contact flag, 반복 조건, 실제 DUT의 기준계 잔차 및 PAT 변화율. 전체 raw correlation만으로 원인 순위를 만들지 않는다. 온도·site 조건부 분석 전후를 비교한다. https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf ; https://doi.org/10.3390/s131013521 .
7. **승격 규칙**: 물리 특성의 예측과 최종 관측 bin의 예측, 정책 경제성의 세 판정을 분리한다. 공인 표준·교정 사례·소프트웨어 검산이 있다는 사실만으로 생산 end-to-end verified를 부여하지 않는다. https://www.bipm.org/en/doi/10.59161/jcgm101-2008 ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

## 8. 한계 및 재현 실패 여부

- 독립된 다른 연구자가 동일 package FT 재시험·가드밴드 정책의 개선 결과를 같은 원자료로 재현했다가 실패했다는 논문: **not found**. 이는 해당 방법의 효과가 없다는 증거가 아니라 독립 재현의 공백이다.
- 반대 근거로 확보한 것은 (i) 실제 생산 관련 site 교란 및 handler 편차, (ii) 특정 소자 열/접촉 실험, (iii) 계측 위험 모형의 명시적 계산 반례, (iv) 표준/지침의 적용 조건이다. 각각의 증거 종류를 분리했다.
- 실제 FT의 장비별 범용 σ/ρ, 온도별 참값과 독립 uncertainty 및 최종 bin의 결합 raw table: **not found**. MEMS 벤치의 20개 온도별 참조 전압표는 찾았으나 이 공백을 모두 메우지 않는다.
- Yeh & Chen의 계산된 개선을 반박하는 실제 수율·DPPM 비교시험: **not found**. 단순 확률 반례는 모든 재시험 정책을 부정하는 것이 아니다.
- Delker 2023 논문 전문은 확보하지 못해 초록 범위에서만 이용. Lopez 2009는 저자 기관 초록의 조건과 결과만 이용. AEC 공식 URL 접근이 실패해 공개 원문 미러를 사용. 주요 PDF 전문에서 표와 그림의 텍스트 표현을 열어 읽었으나 screenshot 요청이 캐시 오류로 실패했다. 그림의 육안 재판독 및 원시 파일 복원은 수행하지 않았다. 공개 표를 그대로 읽은 두 개 DUT의 계산은 사후 분석이며 독립 검증이 아니다.
- 검색 범위: semiconductor package final test, test handler temperature calibration golden device, multisite test correlation, contact resistance temperature, semiconductor retest false accept, TUR process bias nonnormal distribution, PAT limitations, NBS transistor repeatability. 일반 채팅 웹 검색의 비체계적 조사이며 문헌 누락 가능성이 있다.
- 대상 제품이 정해지지 않았으므로 MEMS diode를 공개 실험과 반증 설계의 대표 예로 선택했다. 다른 패키지에 수치 전용하지 않는다.
- 실제 사내 FT 데이터 수집, 새로운 블라인드 실험, acceptance tolerance 계약 및 결과 관측은 수행하지 않았다. **최종 상태: conditional model candidate / published counterexamples located / production validation not run.**

## 9. 반대 관점으로 달라지는 우리 사례 ↔ 근거 URL

| ID | 우리 사례에서 바꿀 것 | 근거 URL |
|---|---|---|
| S120-C01 | TUR·2σ를 위험 보증으로 사용하지 않고 조건부 잔차 및 prior 확인 | https://doi.org/10.51843/measure.13.2.6 ; https://doi.org/10.51843/measure.15.1.2 ; https://www.bipm.org/en/doi/10.59161/jcgm101-2008 |
| S120-C02 | 가드밴드의 FA/FR 및 비용을 동시에 판단; 지원 TUR 범위 명시 | https://www.osti.gov/servlets/purl/1855029 ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| S120-C03 | pooled correlation으로 AMS 원인을 단정하지 않고 site/epoch 교차 계측 | https://mtv.ece.ucsb.edu/licwang/PDF/2012-ITCb.pdf ; https://doi.org/10.3390/s131013521 |
| S120-C04 | MEMS 기준기 온도별 전압표를 회귀 반증용 자료로 등록; 설정온도와 실제 온도 분리 | https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf |
| S120-C05 | 접촉·열 이력 계수의 보편 전용 금지; 상태 및 유효창 명시 | https://doi.org/10.1109/TDMR.2008.2012117 ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nbsspecialpublication400-14.pdf |
| S120-C06 | 재시험 독립성·합격 조합·출하 DPPM을 재검증 | https://doi.org/10.1007/s10836-023-06051-0 ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| S120-C07 | PAT 통계 선별과 제품 규격 적합 및 잠재 신뢰성 정답 분리 | https://datasheet.datasheetarchive.com/originals/crawler/aecouncil.com/f73e6864367ec7f8ea337b500c324db1.pdf ; https://doi.org/10.3390/s131013521 |
| S120-C08 | 봉인한 새 DUT/lot/site, 실제 기준기 불확도 및 사전 허용오차를 갖추기 전에는 검증 완료로 승격하지 않음 | https://www.ijeee.net/uploadfile/2021/0917/20210917052420720.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://www.bipm.org/en/doi/10.59161/jcgm101-2008 |
