---
id: S111-webgpt-data
question_id: S111
domain: semiconductor-processes
source: webgpt-data
title: 평탄화 제거율과 슬러리 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CMP 행의 공정 모델·실측 연결 한계
---
# S111 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# CMP 웨이퍼 제거량과 슬러리 소비량: 공개 검증 자산 조사

조사일: 2026-11-29. 범위: S111의 동일 질문을 공개 실험 데이터, 재현 가능한 벤치마크, 오픈소스, 공개 경진대회 및 재현 패키지의 관점에서만 조사한다. 기존 총론은 master의 다음 파일을 GitHub 플러그인으로 읽어 확인하였다. 동일한 물리 이론과 문헌 목록을 반복하지 않고 새로운 실측표·재사용 자산·검증 결손을 중심으로 구성했다.

- 기존 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S111/webgpt.md
- 읽은 파일 blob SHA: 38364ee977cf7732ed065b29e7afc8ed721d5727
- 조사 방식: 일반 채팅, 웹 검색, 공개 원문·표·저장소 소스 검사. Deep Research 미사용.
- 여기서 **not found**는 공개적으로 획득·검토한 범위에서 해당 증거를 확인하지 못했다는 뜻이지, 그 자료가 존재하지 않음을 입증한 것은 아니다.

## 1. 결론 및 검증 자산 채택 기준

**권고: 공정 어댑터에 Preston 기반 평균 제거 모델과 슬러리 총량 적산을 먼저 구현하고, 유량 부족에 관한 별도 검증 등급을 설정한다. 공개 소프트웨어의 적합도와 PHM 예측 점수만으로 물리 모델을 검증했다고 판정하지 않는다.**

새로 찾은 자료 중 중요한 것은 다음과 같다.

| 우선순위 | 공개 자산 | 검증 가능한 대상 | 검증 불가능하거나 보류할 대상 |
|---|---|---|---|
| 1 | US9499721B2 Example 4 Table 4 | TEOS 하중별 평균 제거율 및 Preston 선형성 반례 | 실제 상대속도, 연마 시간, 원시 두께 맵, 유량 스윕 |
| 1 | Melvin & Suh, MIT 공개 논문 Fig.9–11 | 다중 압력 존 변경에 따른 공간 균일도 및 평균 제거 | 슬러리 유량 응답, 좌표별 전후 raw map, 기기 불확도 |
| 1 | Mu et al., 2016 | 슬러리 residence time, 유효 공급률에 관한 별도 측정 개념 | 직접 측정된 제거율 포화 함수 및 독립적인 Q50 |
| 2 | cmp-sim 소스 및 YAML 데이터 | 운동학·공급 부족 진단·테스트 재사용, 문헌 수치의 구조화 | 해당 소프트웨어 적합도만으로 독립 물리 검증 |
| 2 | PHM Society 2016 CMP Data Challenge | 공정 로그 기반 평균 제거율 예측, 공정 상태 변화·누락·중복 처리 | 물리 단위 압력·유량·속도 복원, 실제 mL/wafer |
| 2 | Hu et al. Mendeley DATA.rar | Co·Cu·TaN의 화학 조성 효과 및 선택비 재현 후보 | 압력/속도/유량의 보편 계수 |
| 3 | Lin et al., 2026 SiC 광학 계측 | 습식 두께 측정 보정의 계측 검증 참고 | 박막 CMP 두께 맵의 측정 불확도 전이 |
| 보류 | Breidung et al., 산업 데이터 | 실제 제조업 수준의 공간 측정 데이터 구성 참고 | 비공개 실측 데이터 재사용 |

근거 URL: https://patents.google.com/patent/US9499721B2/en ; https://web.mit.edu/pccs/pub/2002/melvin-manufacturing.pdf ; https://doi.org/10.1016/j.mee.2016.02.035 ; https://github.com/khleecnce/cmp-sim ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://data.mendeley.com/datasets/v2wvzhs6bt/1 ; https://doi.org/10.3390/mi17030313 ; https://doi.org/10.1007/s10845-025-02753-8 .

증거는 다음처럼 분리한다(본 조사에서 제안하는 내부 등급).

| 등급 | 정의 | 합격 주장 범위 |
|---|---|---|
| E0 | 해석해 또는 코드 단위시험 | 소프트웨어 구현 정확성 |
| E1 | 공개 표·그림의 수치, 조건 명시 | 해당 조건의 평균값·경향 재현 |
| E2 | 원시 실측, 입력 단위와 실험 경계가 공개 | 해당 관측량의 교정 또는 시험 |
| E3 | E2 + 독립 측정·불확도·사전 잠금 holdout | 지정 조건 및 허용오차의 물리 검증 |
| E4 | 새로운 장비/소모품/막에서 독립 반복 | 검증된 범위 내 전이성 |

원문 무료 열람, 재사용 가능한 라이선스, 실제 데이터 다운로드 성공, 코드 실행 성공, 그리고 독립 물리 검증은 각각 별개의 상태다. 이번 조사의 자산 중 요구된 압력×유량 동시 변화, 전후 2차원 두께 raw map, 실측 시계열과 기기 불확도가 모두 있는 E3 공개 세트는 **not found**. 따라서 본 보고서는 검증 계획과 증거 인벤토리이지 검증 성공 보고서가 아니다.

## 2. 공정 경계 및 공개 데이터에 요구할 물리 계약

대상 가정: rotary single-wafer CMP의 단일 노출막. 패드와 슬러리 종류, 컨디셔닝, 온도, 패턴의 변화는 별도 조건이다. 기존 12단계 대표 맵에는 CMP가 명시되어 있지 않으므로 신규 공정 프로파일로 취급한다. 시뮬레이터의 물리시간은 초 단위이고 외부 업무 틱과 동일하다고 가정하지 않는다.

[확립/정의] 아래 측정 계약은 원 데이터와 시뮬레이터 출력의 대응을 명시하기 위한 것이다. 참고: Utah Nanofab CMP SOP(2010), https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Planarization/CMP/cmpSOPv1.pdf ; SEMI MF576, https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry ; NIST 액체 유량 교정, https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow .

| 변수 | 단위 | 데이터 수집 방법/정의 | 주요 결손 |
|---|---|---|---|
| 순하중 F, 명목 면적 A | N, m² | 교정 로드셀, 웨이퍼 실제 지름; P=F/A | 헤드 설정값만 있으면 실제 P 아님 |
| 존 압력 p_j | Pa | 설정 존 압력과 실제 표면 전달압을 구분, 독립 접촉압 실험 또는 검증 전달함수 | Melvin은 nominal zone recipe, PHM은 스케일된 신호 |
| 각속도 ω_p, ω_w, 축 위치 C_p,C_w | rad/s, m | encoder 로그, 방향, offset 및 sweep 이력 | 특허 platen rpm만으로 실제 v 산출 불가 |
| 노즐 유량 q | mL/min | 실제 노즐 채취 질량/밀도/시간 또는 교정 유량계 | 명목 레시피 유량은 실제 적산 실측 아님 |
| 총 공급 Q와 유효 공급 Q_e | m³/s | Q=10⁻⁶q/60; 독립 tracer 실험으로 η=Q_e/Q | Mu 연구도 모델 가정에 의한 간접 추정 |
| 활성 표시 χ 및 시간 t | 무차원, s | 접촉 on/off, actual rotation, dispense, prime/rinse를 공통 시간축에 기록 | PHM stage label은 접촉 시간 계측의 대체물이 아님 |
| h_pre,j, h_post,j | nm | 동일 웨이퍼·좌표·광학 모델·edge mask로 전후 측정 | 대부분 원시 2D map과 기기 불확도 미공개 |
| 독립 소비량 B_obs | mL/wafer | 입력 유량계와 별도 적산/채취 무게·밀도; 준비 공급의 배부 규칙 명시 | 공개 독립 B_obs not found |

공간 위치 x의 상대속도는 회전 중심이 움직이는 경우까지 고려하면

$$
v(x,t)=\left\|\omega_p\hat z\times(x-C_p)-\omega_w\hat z\times(x-C_w)-\dot C_w\right\|,
\qquad \omega=2\pi n/60.
$$

v [m/s], n [rpm], x,C_p,C_w [m], 중심 이동속도 [m/s]. 고정된 두 회전 중심과 같은 방향의 동일 각속도에서 v=|ω|·|C_w−C_p|이다. 공개 구현 확인: https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/models/uniformity.py . 입력이 rpm만 제공하는 경우 이 운동학에 필요한 geometry가 없는 한 SI Preston 계수를 구하지 않는다.

## 3. 재사용할 최소 방정식과 코드 판정

### 3.1 Preston 및 공급 제한

[관행] Preston의 원래 역사적 유리연마 연구(F. W. Preston, 1927, Journal of the Society of Glass Technology): https://sgt.org/store/viewproduct.aspx?id=15737409 . CMP 응용 종설: Zhao & Lu, 2013, Friction, https://doi.org/10.1007/s40544-013-0035-x . 표준적인 첫 후보이지 모든 슬러리·재료의 보편 법칙은 아니다.

[제안] 충분 공급 상태에서의 recipe별 계수 K∞와 무차원 공급함수 f를 분리한다.

$$
r_j=-dh_j/dt=\chi K_{\infty,j}p_jv_jf(q_{e,j}),\qquad
f(q_e)=q_e/(q_e+q_{50}).
$$

r [m/s], h [m], K∞ [Pa⁻¹], p [Pa], v [m/s], χ∈{0,1}, q_e 및 q50 [동일 유량 단위], f∈[0,1]. q50은 이 제안식에서 절반의 점근 제거율을 주는 유효 유량이다. 대안 f=min(1,q_e/q_s). 이 함수는 기존 총론에서도 제안한 경험적 포화 모델이며 특정 공개 논문이 동일한 식을 검증한 것으로 인용하지 않는다. 유량 상한에서 제거율이 다시 감소하는 실측 반례는 기존 총론에 정리되어 있다: https://files.core.ac.uk/download/pdf/4397691.pdf#page=106 . 동일 식을 무리하게 그 구간까지 적합하지 않는다.

$$
D_j=10^9\int_0^{T_p}r_j(t)dt,\qquad
\overline D=\sum_j w_jD_j,\quad \sum_j w_j=1,\qquad
MRR=60\overline D/T_p.
$$

D [nm], MRR [nm/min], T_p [s], w_j는 선언한 면적 또는 측정점 가중. 동일 좌표의 전후 차를 비교한다. 웨이퍼 전역을 면적 가중할 때에는 측정점 단순 평균과 구별한다.

$$
B_{\rm all}=\int_{\rm wafer\ allocation}q(t)dt/60,\quad
B_{\rm polish}=\int \chi(t)q(t)dt/60.
$$

B [mL/wafer]. 공급 전체와 실제 접촉부에 들어간 양을 혼동하지 않는다. Prime 및 공용 패드 준비 공급량은 명시적인 배부 규칙이 필요하다. NIST 유량 교정 참고: https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow .

### 3.2 독립 공급 계측으로 연결 가능한 compact model

Mu et al. (2016), Microelectronic Engineering 157, 60–63, Effect of pad groove width on slurry mean residence time and slurry utilization efficiency in CMP. 대학 연구 기록: https://experts.arizona.edu/en/publications/effect-of-pad-groove-width-on-slurry-mean-residence-time-and-slur/ ; DOI: https://doi.org/10.1016/j.mee.2016.02.035 ; 공개 재게시 본문: https://www.academia.edu/90704432/Effect_of_pad_groove_width_on_slurry_mean_residence_time_and_slurry_utilization_efficiency_in_CMP .

[확립/정의, 논문 방법] 슬러리 조성 전환의 normalized step response F(t)와 residence-time distribution E(t):

$$
F(t)=\frac{C(t)-C_i}{C_f-C_i},\qquad E(t)=dF/dt,\qquad
\tau_{\rm MRT}=\int_0^\infty t E(t)dt.
$$

C는 slurry tracer 농도 또는 농도에 교정된 관측량, F는 무차원, E [s⁻¹], τ [s]. 적분의 정규화와 충분한 응답 길이를 확인한다. 유체가 차지하는 nominal 부피를 land와 groove로 분리:

$$
V_l=(1-g)Ah_l,\quad V_g=gAd_g,\quad
V_{\rm tot}=V_l+V_g,\quad Q_e\approx V_{\rm tot}/\tau_{\rm MRT},
\quad\eta=Q_e/Q.
$$

A [m²], g [groove 면적분율], h_l,d_g [m], V [m³], Q [m³/s], η 무차원. 해당 연구에서 V 및 MRT를 이용하여 유효 공급률을 추정한다. 막 두께 제거율의 동특성을 직접 측정한 것이 아니며, 특히 h_l 가정이 결과에 영향을 준다.

[제안, 코드 비교] 공급부족 진단을 다음처럼 무차원화한다.

$$
t_{\rm pass}=R/v,\qquad S=\frac{Q_e t_{\rm pass}}{V_l},\qquad f_S=\min(1,S).
$$

R [m], t_pass [s], S 및 f_S 무차원. S<1 경고는 설계 가설이다. 공개 구현은 Q_e 대신 입력 total flow를 이용하므로 η가 독립 계측되지 않으면 접촉부 공급 부족을 확증하지 못한다. 이 S를 곧바로 제거율의 비례함수로 쓰는 것은 새 가설이며 별도 calibration이 필요하다. 출처(구현과 연구의 차이를 확인): https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/models/uniformity.py ; https://doi.org/10.1016/j.mee.2016.02.035 .

[제안] 실제 유량 변화에 대한 응답을 1차 상태 a로 나타낼 수 있다.

$$
\dot a=(f(q_e)-a)/\tau_a,\quad
a_{n+1}=f_n+(a_n-f_n)e^{-\Delta t/\tau_a},
$$

$$
I_a=f_n\Delta t+(a_n-f_n)\tau_a(1-e^{-\Delta t/\tau_a}),\quad
\delta h_{j,n}=\chi K_{\infty,j}p_jv_j I_a.
$$

a 무차원, τ_a [s], I_a [s]. 스텝 내부 P,v,q,χ가 일정할 때 정확 적분. τ_MRT와 τ_a의 동일성은 미검증이다. 해당 동적 상태의 독립적인 제거율 응답 계수는 not found. 유량 로그만으로 τ_a를 추정해서 독립 검증했다고 주장하지 않는다.

### 3.3 식별성과 운전 포락선

낮은 유량만 실험하면 f≈q_e/q50이고 K∞/q50의 비만 식별되며, 고유량만 실험하면 f≈1이므로 q50에 대한 정보가 부족하다(제안식으로부터의 수학적 귀결). η가 미지일 때 q_e=ηq를 대입하면 q50/η만 식별 가능하다. 독립적 공급/유량 실험과 충분 공급에서의 P,V 실험을 분리해야 한다.

| 항목 | 공개 근거/조건 | 채택 가능한 범위 |
|---|---|---|
| Cu apparent K | 기존 총론의 Kopanski 2005 원표, nominal 14 kPa, 약 0.75 m/s, 3–45 mL/min에서 약 0.74–2.30×10⁻¹³ Pa⁻¹ | 동일 100 mm Cu recipe의 유량별 역산값; 20 mL/min 이후 감소 반례, 진정한 K∞ 아님 |
| TEOS apparent K | Melvin & Suh의 nominal 5 psi, 0.8 m/s, 2850 Å/min 수치로 환산 약 1.72×10⁻¹³ Pa⁻¹ | 존 조정 상태의 nominal proxy, 로컬 K의 독립 측정 아님 |
| TEOS 압력 slope | US9499721B2 Example 4, 4–6 psi, 100 rpm, 150 mL/min | 동일 조성에서의 rate/pressure 비교, 속도 불명으로 SI K 확정 불가 |
| Q50, qs, η, τ_a의 독립 동시 측정 | not found | 기본값 추정으로 물리 검증 표시하지 않음 |
| 전체 recipe의 보편적인 coefficient range | not found | 서로 다른 막·패드·유량·광학 계측을 합쳐 범위로 선언하지 않음 |

출처: https://files.core.ac.uk/download/pdf/4397691.pdf#page=106 ; https://web.mit.edu/pccs/pub/2002/melvin-manufacturing.pdf ; https://patents.google.com/patent/US9499721B2/en ; https://doi.org/10.1016/j.mee.2016.02.035 .

[조건부/논쟁] 압력·속도가 커질수록 항상 제거율이 커진다는 가설은 아래 실제 수치표가 반박한다. P,V,q의 실험 범위에서라도 조성·패드·온도·홈·노즐·재료가 바뀌면 다른 regime일 수 있다. 안전운전 상하한과 공정 적합성은 별도 승인 대상이다. 데이터 범위를 장비 안전 한계로 사용하지 않는다.

## 4. 신규 공개 실험 데이터의 구체적 인벤토리

### 4.1 US9499721B2: 압력 반례를 포함한 실제 숫자 표

Grumbine, Dysard, Shen, Cavanaugh, 2016, 미국 등록특허 US9499721B2 (2016-11-22), Cabot Microelectronics. 원문: https://patents.google.com/patent/US9499721B2/en .

입수: Google Patents에서 Example 4 및 Table 4를 직접 읽을 수 있다. PDF도 원문에서 제공된다. 기계 판독 가능한 측정기 원시 파일은 not found. 특허 공개는 측정 데이터의 명시적 오픈 라이선스나 특허 실시 자유(FTO)와 다르다. 재사용 시 사실 수치와 출처를 기록하되 공개 코드의 라이선스로 원 특허·논문 전체를 재허가하지 않는다.

Table 4의 실험 조건: 200 mm TEOS wafer, Mirra 장비, IC1010 pad, 2 wt% colloidal silica, pH 4.7, platen 100 rpm, slurry 150 mL/min, 4/5/6 psi. 7개 입자 조건 × 3개 압력으로 21개 보고된 제거율 값. 이 개수는 21개 독립 반복 실험이라는 뜻은 아니다.

| 입자 조건 | 입자 크기 nm | 4 psi Å/min | 5 psi Å/min | 6 psi Å/min |
|---|---:|---:|---:|---:|
| 4A (구형) | 30 | 1380 | 1570 | 1820 |
| 4B | 43 | 2630 | 3160 | 3620 |
| 4C | 48 | 2670 | 3140 | 3640 |
| 4D | 51 | 2660 | 3200 | 3590 |
| 4E | 54 | 2720 | 3240 | 3160 |
| 4F | 58 | 2780 | 3270 | 1470 |
| 4G | 60 | 2600 | 1820 | 530 |

출처: https://patents.google.com/patent/US9499721B2/en (Example 4, Table 4). 단위 환산: 1 Å=0.1 nm, 1 psi≈6.895 kPa. 따라서 명목 압력은 약 27.58,34.47,41.37 kPa이다.

[확립: 해당 실험에서 보고된 값] 4B–D에서는 압력 증가에 따라 제거율 증가. 4F/4G에서는 같은 고유량·platen 설정에서도 제거율이 하락한다. 4B의 apparent pressure slope인 MRR/P는 657.5,632,603.33 Å/min/psi이고 4F에서는 695,654,245이다(표로부터 계산). 상대속도가 실제 SI 단위로 알려져 있지 않아 Kp [Pa⁻¹]를 복원할 수 없다. 4E의 포화처럼 보이는 현상도 공급 부족 때문에 발생했다는 증거가 없다.

같은 특허 Table 3에는 11개 조건 × 2개 하중의 22개 보고 값이 있어 화학 조건의 효과를 별도로 확인할 수 있다. Table 18은 slurry 농도 희석 관련 수치이며 공급 유량 변경 자료로 분류하면 안 된다. 같은 특허군의 공개 문헌을 새로운 독립 실험으로 중복 계수하지 않는다. 원문 https://patents.google.com/patent/US9499721B2/en .

결손: carrier 회전과 축간 거리의 완전한 이력, actual contact time, 실제 load calibration, independent slurry volume, raw before/after thickness map, 반복 표준편차, 측정 불확도 및 원시 파일 라이선스: not found. 사용 범위는 E1. 특허 표의 수치를 사용한 재현 학습은 평균 MRR 및 선형성 반증이지 1 wafer의 두께와 소비량 검증이 아니다.

### 4.2 Melvin & Suh: 압력 존 조정 실측 공간 그림

J. W. Melvin, N. P. Suh, 2002, ASME International Mechanical Engineering Congress and Exposition, IMECE2002-33446. MIT 저자 공개 PDF: https://web.mit.edu/pccs/pub/2002/melvin-manufacturing.pdf (p.8–9, Fig.9–11).

입수: 위 공개 PDF. 원문 무료 열람, copyright ASME 2002 표기; 별도의 open raw data 라이선스 not found. PDF에서 본문과 그림 주변의 추출 텍스트를 확인했으나 웹 스크린샷 요청은 cache miss였다. 실제 픽셀 좌표를 판독·CSV화하지 않았다.

실험 보고: 200 mm Si 위 약 1 μm CVD TEOS, IC1400 K-groove pad, Rodel Klebosol 1501-50, 120 s, 상대속도 0.8 m/s, nominal 5 psi, wafer 사이 diamond conditioning, optical interferometer의 측정점 사용. 아래 수치는 원문의 해당 그림/본문이다.

| 위치 | 공개 관측 | 쓸 수 있는 범위 |
|---|---|---|
| Fig.9 | 네 개 annular zone 동일 5 psi, removal nonuniformity 본문 16.9%, 캡션 16.8% | 균일 명목 하중의 비교 baseline |
| Fig.10 | center→edge 압력 비 1,1.05,1.10,1.25; removal nonuniformity 1.7%; 평균 2850 Å/min | 존 조정에 따른 균일도 변화 및 평균 MRR |
| Fig.11 | 3D remaining oxide thickness 그림 | 공간 모양의 정성 비교 |
| Fig.9/10의 장비 출력 | Fig.9 49 pts, 평균 5051.72 Å, 표준편차 849.999 Å; Fig.10 81 pts, 평균 4124.21 Å, 표준편차 136.024 Å, 표시 3.298% | 남은 막 두께의 표시 지표; 제거율 NU와 혼동 금지 |

출처: https://web.mit.edu/pccs/pub/2002/melvin-manufacturing.pdf (p.8–9). 계산: 2850 Å/min=285 nm/min, 120 s 동안 일정한 평균이라면 570 nm 제거. P_nom≈34500 Pa, v=0.8 m/s를 이용한 apparent nominal coefficient:

$$
K_{\rm app,nom}=\frac{285\times10^{-9}/60}{34500\times0.8}\approx1.72\times10^{-13}\ {\rm Pa}^{-1}.
$$

실제 존별 하중의 면적 가중 평균과 접촉압을 측정한 값으로 대체하기 전까지 이 숫자는 국소 계수가 아니다. 본문 49개 계측점과 Fig.10의 81 pts 출력 간 차이, Fig.9 16.8%/16.9% 차이를 그대로 기록한다. 남은 막 두께의 표준편차와 제거량의 표준편차는 초기 두께가 동일하고 측정 위치가 같다는 조건을 확인하기 전에는 같은 물리량이 아니다.

유량 명목값·실측 시계열, 원시 좌표, 전후 paired map, pressure transfer function의 실측 불확도, 기기 교정 기록: not found. 따라서 공간 모델을 E1에서 비교하는 후보이며 압력 및 유량 동시 스윕 자료가 아니다.

### 4.3 Mu et al.: 유체 교체 이력 및 유효 슬러리의 별도 실험

Mu, Zhuang, Sampurno, Wei, Ashizawa, Morishima, Philipossian (2016), Microelectronic Engineering 157, 60–63. https://doi.org/10.1016/j.mee.2016.02.035 ; https://www.academia.edu/90704432/Effect_of_pad_groove_width_on_slurry_mean_residence_time_and_slurry_utilization_efficiency_in_CMP .

원문 위치 및 데이터 규모:

| 원문 위치 | 관측/조건 |
|---|---|
| Table 1 | IC1000 pad의 groove width 300,600,900 μm, depth 400 μm, land 1200 μm |
| Fig.3 | 5 psi에서 ceria 농도 0.1,0.25,0.5,1 wt% COF calibration |
| Fig.4–5 | 1 wt%에서 0.1 wt%로 바꾼 뒤 COF/농도 전환과 F(t), COF sampling 1000 Hz, 최종 70 s 관측 |
| Fig.6–7, Table 2 | 3 및 5 psi의 MRT·공급 이용률과 부피 추정 |

출처: https://doi.org/10.1016/j.mee.2016.02.035 및 위 공개 본문. 각 groove와 압력에서 2 wafer라는 보고에 따른 nominal 조합 수는 3×2×2=12 wafer 실험(완전 교차라고 해석한 계산). 이를 raw time series의 실제 파일 개수라고 주장하지 않는다.

[확립: 해당 연구] groove 300→600 μm에서 MRT와 이용률 증가, 900 μm에서는 MRT가 계속 증가하나 이용률 증가는 둔화. 압력 증가 시 MRT 감소, 이용률의 뚜렷한 압력 차이는 보고되지 않는다. COF를 농도 proxy로 교정하고 smoothing한다. h_l=15 μm(3 psi), 10 μm(5 psi)는 모델 부피 계산 가정이며 독립 유체막 실측으로 둔갑시키지 않는다.

[제안] 이 자료를 S111 공급부족의 핵심 검증 자산 후보로 쓰되 MRT, η, τ_a, K∞, q50을 각각 다른 의미로 저장한다. MRT는 tracer residence time, η는 접촉부 유량 추정비, τ_a는 제거율 응답에 대한 후보 시간상수이다. 논문 raw COF trace, 정확한 MRT·η의 기계판독 수치표, 계측 불확도, raw 재사용 라이선스: not found. 공개 열람 가능 범위와 저작권 Elsevier를 구별한다.

### 4.4 실제로 데이터 라이선스가 명시된 저장소

| 자산 | 입수 방법/크기/라이선스 | 활용 | 결손 |
|---|---|---|---|
| Hu et al. (2020), Materials Science in Semiconductor Processing 108, 104883, Co CMP 연구 | Mendeley Data v1 (2019-12-16), DATA.rar 1.05 MB, CC BY 4.0. https://data.mendeley.com/datasets/v2wvzhs6bt/1 ; https://doi.org/10.17632/v2wvzhs6bt.1 ; 논문 https://doi.org/10.1016/j.mssp.2019.104883 | silica, H2O2, tartrate 등 화학 요인과 Co 및 다른 재료 선택비, electrochemistry의 별도 검증 후보 | raw archive를 실제 풀어 보지는 못함. 내부 파일·행 수, 독립 load/flow sweep, 맵·기기 불확도 not found |
| Yang et al. (2019), Materials Science in Semiconductor Processing 99, 114–124; 저장소 기여자 Zhang et al. | Mendeley Data v1 (2019-04-22), CC BY 4.0. https://data.mendeley.com/datasets/xtdv7rtn5h/1 ; https://doi.org/10.17632/xtdv7rtn5h.1 ; https://doi.org/10.1016/j.mssp.2019.04.023 | Si0.5Ge0.5, DTPA-5K chemistry, XRD/XPS/Raman 등 재료·화학 메커니즘 분리 | 파일 크기, 내부 raw row, 압력/유량/전후 맵·기기 불확도 not found |

위 저장소 페이지는 공개 데이터 및 CC BY 4.0을 명시한다. 실제 다운로드·해시·archive 내부 구조 확인은 미수행이다. 저장소의 문구가 모든 열이 독립 원시 계측임을 보증하지 않는다. 논문 출판사와 데이터의 라이선스 또한 구분한다.

이들을 이용해 slurry chemistry dependence를 별도 파라미터 pack으로 관리할 수 있다. 단, 조성 sweep을 Q sweep으로 해석하거나 조성의 효과를 K∞가 아니라 공급 부족 f에 임의 전가하는 것은 허용하지 않는다.

## 5. 공개 경진대회: PHM Society 2016 CMP Data Challenge

공식 제공자: PHM Society, Annual Conference 2016, CMP material removal rate prediction challenge. 공식 페이지: https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ ; CFP: https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf .

### 5.1 획득 및 규모

공식 페이지에서 제공하는 원 다운로드 주소:

- 초기 dataset: https://www.phmsociety.org/sites/phmsociety.org/files/2016%20PHM%20DATA%20CHALLENGE%20CMP%20DATA%20SET.zip
- validation: https://www.phmsociety.org/sites/phmsociety.org/files/2016%20PHM%20DATA%20CHALLENGE%20CMP%20VALIDATION%20DATA%20SET.zip
- 공개 답안: https://www.phmsociety.org/sites/phmsociety.org/files/PHM16TestValidationAnswers.zip
- CFP에 연결된 대체 Dropbox 후보: https://www.dropbox.com/s/1ihr7wkmrj7nfyw/2016%20PHM%20DATA%20CHALLENGE%20CMP%20DATA%20SET.zip?dl=0

공식 ZIP 요청은 웹 도구에서 redirect 실패했다. 서버가 영구 폐쇄되었다는 뜻은 아니다. Dropbox 실제 획득 미검증. 원자료의 명시적 재배포 라이선스 not found. 경쟁 참가 목적 다운로드 가능성과 임의의 상업적 재배포 권리를 구분한다.

공개 mirror의 실제 CSV 예: https://github.com/akangel0307/PHM-Data-Challenge/blob/master/data/2016%20PHM%20Data%20Challenge/2016%20PHM%20DATA%20CHALLENGE%20CMP%20VALIDATION%20DATA%20SET/validation/CMP-validation-000.csv (웹 페이지 표시 379 KB, header 포함 1814줄, 따라서 1813 data rows; 한 파일이 한 웨이퍼라는 주장은 하지 않음). mirror가 원 데이터의 라이선스를 변경하지 않는다.

Li, Wu, Yu (2019), Journal of Manufacturing Science and Engineering 141, 031003, Prediction of Material Removal Rate for Chemical Mechanical Planarization Using Decision Tree Based Ensemble Learning. https://doi.org/10.1115/1.4042051 ; 저자 공개 본문 https://mae.ucf.edu/dazhongwu/wp-content/uploads/2019/06/Prediction-of-Material-Removal-Rate-for-Chemical-Mechanical-Planarization-Using-Decision-Tree-Based-Ensemble-Learning.pdf . Table 4 및 데이터 설명의 규모:

| 분할 | sensor rows | wafer-stage 라벨 수 |
|---|---:|---:|
| Train | 672744 | 1981 |
| Validation | 144148 | 424 |
| Test | 156262 | 424 |

출처: 위 Li et al. 논문. Train 185 CSV, 전체 약 187 MB라는 보고도 해당 논문 기준이다. 이번 조사에서 전체 ZIP을 내려받아 직접 집계한 것은 아니다. 이 규모를 2830개 독립 wafer 실험으로 단순 합산하지 않는다(단위는 wafer-stage 관측). Li 논문 PDF 스크린샷은 도구 접근 실패로 수치 표의 추출 텍스트를 사용했다.

### 5.2 스키마 및 물리 단위의 결손

CFP Table 1, Table 2를 확인했다(PDF 표의 스크린샷도 확인). Table 1은 25개 센서/식별 열이고 Table 2의 목표 파일에는 WAFER_ID, STAGE, AVG_REMOVAL_RATE의 세 열이 있다. CFP 본문에 두 열이라는 설명이 있어 실제 표와 불일치한다.

| 열 그룹(공식 Table 1 순번) | 내용 | S111에서의 처리 |
|---|---|---|
| 1–6 | machine/chamber/wafer/stage/time 등의 식별·로그 | join key 및 순서, split |
| 7–10,16–17 | 사용량/소모품 상태 신호 | pad aging 등의 proxy |
| 11–15,25 | pressure 관련 신호 | scaling 미상, Pa 아님 |
| 18–20 | slurry flow line 신호 | 다른 종류의 공급 라인; physical mL/min으로 더하지 않음 |
| 21–23 | 회전 관련 신호 | 실제 encoder rpm이라고 확정하지 않음 |
| 24 | 상태 신호 | 접촉 여부 proxy; actual contact timestamp 대체 불가 |

출처: https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf . 공식 설명에 신호 스케일이 숨겨져 있다. timestamp는 초로 설명되나 scaling에 대한 문구와 함께 실제 시간을 보존하는지 확인이 필요하다. 압력·속도·유량의 원래 calibration mapping, offsets, 물리적 geometry는 not found. 공식 라벨 Table 2 자체는 unit을 명확히 표시하지 않으므로 뒤의 연구에서 그래프에 표시된 nm/min을 공식 원자료 전체에 자동 적용하지 않는다.

[확립] CFP에서 점수는 예측 MSE에 높은 비중(90%), 접근법 평가에 나머지(10%)를 두는 경진대회 규칙이다. https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf . 이는 실제 제거 두께나 독립 슬러리 소비량의 검증 기준과 다른 목적의 점수다.

$$
{\rm MSE}=\frac1{N_{\rm ws}}\sum_{i=1}^{N_{\rm ws}}(\hat y_i-y_i)^2,\quad
{\rm RMSE}=\sqrt{\rm MSE}.
$$

N_ws는 라벨이 있는 wafer-stage 쌍 수, y_i는 공식 removal-rate label의 수치, MSE 단위는 label-unit², RMSE는 label-unit. 물리 단위가 확인되지 않으면 그대로 label-unit으로 표시한다. 전체 sensor row 수를 분모로 하여 긴 wafer의 예측을 과대 가중하지 않는다.

### 5.3 알려진 데이터 품질 문제 및 재현 패키지

Li et al. (2019)은 극단 라벨 4개를 제외한 전처리를 설명한다. https://doi.org/10.1115/1.4042051 . 후속 Luo et al. (2026), Systems Science & Control Engineering 14, article 2753948, https://doi.org/10.1080/21642583.2026.2753948 ; https://www.tandfonline.com/doi/full/10.1080/21642583.2026.2753948 의 공개 색인 §4.1에서는 1819 duplicate rows, removal-rate label 이상치 4개(4129.49–4326.15, 나머지 53.43–162.64), stage A/chamber 1을 보고한다. 이상치의 원인이 실측 오류인지 실제 공정 사건인지는 not found. 저자 목록 순서와 원문 전문 접근에 제약이 있었으므로 색인에 근거한 보고값으로만 취급한다.

같은 연구의 Figshare 재현 자산: https://doi.org/10.6084/m9.figshare.33184149 . 논문 설명상 전처리된 데이터와 분석 출력, calibration partition, score/candidate logs 및 Fig.3–10 자료의 재현을 지원하는 패키지 후보. DOI 원 파일 접근은 도구에서 실패해 실제 내용·파일 크기·라이선스 not found. 저자의 재현 패키지 소개 자체와 우리가 실행해 확인한 사실을 구별한다. PHM 자료의 재가공이므로 별도의 독립 물리 실험으로 계산하지 않는다.

참가자 공개 구현 예: https://github.com/honghcy/2016-phm-challenge-society (저장소의 자체 보고 MSE 7.06). 원 코드 전체 테스트, 데이터 버전, 분할 일치, 라이선스, 최신 재현 여부 및 파일 규모는 not found. 점수는 다른 preprocessing 및 split이면 비교할 수 없으며 자체 보고를 독립 검증으로 보지 않는다.

[제안] PHM을 TAKT에 들여올 때에는 다음을 수행한다.

1. 원 파일 해시를 잠그고 waiver 없이 원자료 및 raw row 수를 기록한다.
2. 완전 중복, 키 중복, 극단 라벨, 시간 역전, 결측을 별개 quality flag로 기록한다. 이상치를 지우는 규칙은 학습 데이터만 보고 정한다. 삭제/유지 민감도 분석 결과를 함께 남긴다.
3. wafer-stage 그룹을 분리 단위로 사용한다. 동일 wafer의 로그 조각을 train/test에 섞지 않는다. pad lifecycle·machine/chamber·시간순 holdout을 추가하되 데이터가 실제 허용하는 단위만 사용한다.
4. train에서만 전처리 및 정규화 계수를 학습한다. 단순 기준선(학습 stage별 median, 스케일 신호의 경험적 pressure×rotation proxy)과 비교한다.
5. 공개 답안이 존재하므로 오래된 test는 회고적 벤치마크다. 새로운 블라인드 시험은 결과를 숨기는 평가자가 별도로 구성한다.
6. 라벨 예측에 성공하더라도 K∞, η, q50, 실제 B, 공간 두께 맵, 안전 운전영역은 검증되지 않았다고 표시한다.

## 6. 공개 코드: cmp-sim 및 재사용 가능성 감사

### 6.1 실제 저장소, 설치, 데이터 크기, 라이선스

프로젝트: khleecnce/cmp-sim, 2026 공개 CMP 모델 구현, 공식 학술 심사 논문/venue는 not found. https://github.com/khleecnce/cmp-sim . README와 일부 실제 Python 및 YAML 목록을 확인했다. MIT License 파일: https://github.com/khleecnce/cmp-sim/blob/main/LICENSE (2026 CMP-Sim contributors). 저장소 자체 code/author parameter files에 적용되며 인용 논문과 특허를 재허가하지 않는다고 명시한다.

https://github.com/khleecnce/cmp-sim/blob/main/pyproject.toml 에 version 0.1.0, Python >=3.9, numpy/scipy/PyYAML/pint 의존성, 선택적 pytest 및 UI 테스트 환경 명시.

| 자료 | 직접 확인한 목록/크기 |
|---|---|
| dataset directory | 52개 파일(템플릿 1 + 후보 YAML 51); https://api.github.com/repos/khleecnce/cmp-sim/contents/cmp_sim/data/validation/datasets?ref=main |
| TEOS 압력·농도 YAML | 11212 bytes; https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/data/validation/datasets/us9499721b2_teos_colloidal_silica_pressure_conc.yaml |
| PE-TEOS ceria 3×3 후보 | 7553 bytes; https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/data/validation/datasets/mariscal2020_peteos_ceria_pressure_velocity_3x3.yaml |
| Cu 압력·속도 2×3 후보 | 9744 bytes; https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/data/validation/datasets/us6918821b2_cu_ic1000_pressure_speed_2x3.yaml |
| Cu composition holdout 후보 | 14864 bytes; https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/data/validation/datasets/jani2025_cu_rsm_composition_heldout.yaml |

파일 이름과 크기는 GitHub API 목록을 조회한 결과이며, 각 YAML 내부 전체의 직접 수치 대조와 독립 데이터 검증은 미수행이다. README가 밝히는 과거 집계(예: 320 points)와 현재 디렉터리 개수는 다른 단위를 세므로 통합하지 않는다. 공개 코드 버전은 mutable main이므로 실제 가져올 때 commit SHA를 고정한다.

설치/재현 제안(실행하지 않음): git clone https://github.com/khleecnce/cmp-sim.git ; git rev-parse HEAD로 revision 고정; 격리 venv에서 python -m pip install -e '.[dev]' ; 프로젝트 CLI 도움말과 validate/accuracy 명령을 확인한 뒤 실행; pytest. 원 README 및 packaging 근거 https://github.com/khleecnce/cmp-sim ; https://github.com/khleecnce/cmp-sim/blob/main/pyproject.toml . 결과에는 OS/Python, dependency lock, data hashes, CLI arguments, test 결과를 저장한다.

### 6.2 실제 코드를 읽어 발견한 사용 가능한 부분과 결함

검사한 주요 소스: https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/models/uniformity.py (blob SHA 9eda1bc016033e258b563ac6322e0fd03b583564), https://github.com/khleecnce/cmp-sim/blob/main/docs/limits.md (blob SHA 0475a92fc75a6e3c0db464835fb0e48c78bd1a59).

| 코드 | 재사용 가능 부분 | 한계 및 결함 |
|---|---|---|
| relative_speed_profile | 동일 rpm일 때 공간 속도가 일정한 운동학 단위시험 | 정확한 실제 geometry 필요 |
| zone_pressure_profile, edge_pressure_profile | 공간 압력 후보 입력, zone recipe의 구조화 | 독립 surface pressure 측정 아님, edge concentration 계수 필요 |
| metrics | 면적 가중 NU, 제거량 0에서 undefined 처리 | 광학 측정점의 단순 평균 NU와 같은 정의가 아님 |
| diagnose_supply | q→SI 변환, Vland/t_pass의 유량 요구, Vtotal/q의 MRT proxy | 입력 q에 접촉부 공급 η를 적용하지 않음; 유체막 h≈μv/P는 독립 실측 아님 |
| starvation_profile | 보정 길이 없을 때 None 반환, 가설의 명시적 보류 | 보정된 길이와 공급-제거 관계에 대한 독립 데이터 not found |
| pyproject package data | YAML을 패키지에 포함하는 수정 | 이전 glob이 CSV 등을 잘못 가리켜 설치본에서 validation YAML이 빠졌다는 주석; 설치 후 실제 확인 필요 |

특히 uniformity.py 모듈 문서에는 S=Q/(A_swept V_rel h_film)라고 되어 있다. A_swept [m²], V_rel [m/s], h [m]이면 분모는 m⁴/s이므로 Q [m³/s]와 나누어 무차원 S가 되지 않는다. 실제 함수 구현은 V_land [m³]/t_pass [s]를 사용하므로 차원적으로 맞는다. 코드와 문서가 불일치한다는 점을 별도 결함으로 기록한다. 후자의 구현을 참고하되 total flow와 effective flow 구분을 개선해야 한다.

starvation_profile의 실제 함수:

$$
w(r)=s+(1-s)\exp(-(R-r)/L),\qquad s=\min(S,1).
$$

r,R,L [m], w 무차원. L이 없거나 0 이하이면 None 반환. docstring은 s를 중심에서도 가용한 분율로 설명하지만 정확히 w(0)=s+(1−s)exp(−R/L)이며 s는 하한 또는 R/L이 충분히 큰 극한에 해당한다. 이 차이를 테스트하고 w(0), w(R)를 명시한다. 이 함수의 공간 모양을 실험 없이 채택하지 않는다. 출처: https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/models/uniformity.py .

### 6.3 저장소 스스로 밝힌 반례와 평가 한계

docs/limits.md는 fitting한 속도 지수 범위 −0.42~1.10, 동일 압력·속도 자료에서 lubrication λ가 V/P와 비례하여 독립 regime 판별자로 부족함, 압력과 산화제의 상호작용이 없는 경우 반례, ceria pH 응답의 다중 형태, 실제 반복 자료가 있는 dataset은 당시 5개뿐이라는 한계를 기록한다. https://github.com/khleecnce/cmp-sim/blob/main/docs/limits.md .

같은 문서는 측정 반복 산포와 그림에서 디지털 판독한 transcription error를 구별하고, 하나의 재료에 맞춘 보정이 다른 재료에서 성능을 무너뜨리는 사례를 기술한다. 이것들은 저자 자체의 corpus 분석이므로 독립적으로 재실행한 사실과 구분한다. 특히 shape error가 작더라도 최적 scale factor를 적용한 값이면 절대 MRR 검증이 아니다. README의 절대 오차 및 적합도 자체 보고값은 해당 버전의 재실행 전에는 TAKT의 채택 판정 근거로 삼지 않는다.

[제안] 채택 단위는 전체 프로그램이 아니라 (1) 운동학, (2) 단위 및 유량 적산, (3) 공급 부족 diagnostic, (4) 데이터 provenance schema, (5) 실패 회귀시험이다. MIT 코드의 저작권·라이선스 고지를 보존하고 데이터의 원 라이선스를 별도 보존한다. 외부 솔버와 공통 엔진의 state ownership을 명시한다.

### 6.4 다른 오픈소스 도구와 경계

ViennaPS (ViennaTools): https://github.com/ViennaTools/ViennaPS . Reiter & Filipovic (2025), SoftwareX 32, 102453, 코드 저장소 인용 정보 참조. GPL-3.0의 형상 공정 시뮬레이션 도구로서 etch/deposition 등 topography의 수치 구현과 비교할 후보이다. CMP 슬러리 부족 및 독립 웨이퍼 제거율 검증 패키지로 확인된 것은 아니다. 정확한 코드·데이터 규모와 해당 CMP 물리 검증 사례 not found. GPL 코드 도입 시 배포 의무를 따로 검토한다. 상용 ANSYS CFD 기반 공개 연구도 식·그림이 공개되었다고 오픈소스 솔버로 분류하지 않는다.

## 7. 두께 지도 및 계측 불확도: 요청 수준의 근접 자산

### 7.1 공간 맵과 load/flow sweeps의 실제 접근성

| 자료 | raw table/figure 위치 | 하중 변화 | 유량 변화 | 공간 정보 | raw map·불확도 |
|---|---|---|---|---|---|
| US9499721B2 | Example 4 Table 4 | 4/5/6 psi | 고정 150 mL/min | 평균 MRR | not found |
| Melvin & Suh, 2002, ASME | Fig.9–11 p.8–9 | 4-zone pressure ratio | not found | 공개 색/3D remaining thickness, 보고 NU | paired raw xy not found; 기기 불확도 not found |
| Mu et al., 2016, Microelectronic Engineering | Table 1–2, Fig.3–7 | 3/5 psi | tracer 농도 전환, groove geometry | fluid residence 및 이용률 | 두께 맵 아님; 기기 불확도 not found |
| 기존 총론의 Kopanski 2005 MIT | Appendix B Table B.3, p.106 | nominal 고정 | 0–45 mL/min | 전체 질량차→평균 제거 | raw map not found |
| 기존 총론의 Wang et al. 2013 J. Semicond. | Table 1, Fig.1–2 | sweep | sweep | 평균 및 WIWNU | raw paired map 및 계측 불확도 not found |
| 기존 총론의 Cho et al. 2022 Applied Sciences | Fig.11b | 고정 recipe | 고정 recipe | 50-point line removal profile | 2D map 및 기기 불확도 not found |
| PHM 2016 | CFP Tables 1–2, 공개 CSV | scaled sensor | scaled sensor | 평균 rate label | raw map, SI scale, 불확도 not found |

출처: https://patents.google.com/patent/US9499721B2/en ; https://web.mit.edu/pccs/pub/2002/melvin-manufacturing.pdf ; https://doi.org/10.1016/j.mee.2016.02.035 ; https://files.core.ac.uk/download/pdf/4397691.pdf#page=106 ; https://doi.org/10.1088/1674-4926/34/12/126001 ; https://doi.org/10.3390/app12094339 ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf .

완전한 압력×공급유량 factorial, actual time history, 독립 계측 불확도, 2D pre/post map이 합쳐진 공개 데이터: not found. 이 결손을 다른 논문의 개별 P sweep과 Q sweep을 합쳐 채운 것처럼 표시하면 안 된다.

### 7.2 최근 산업 데이터의 규모와 비공개 문제

Breidung et al. (2025), Journal of Intelligent Manufacturing, https://doi.org/10.1007/s10845-025-02753-8 ; 공개 본문 https://link.springer.com/article/10.1007/s10845-025-02753-8 ; correction https://doi.org/10.1007/s10845-026-02872-w . 연구는 13,675 wafer runs, 13개월, 두 장비, 17개 전후 reflectometry 위치의 spatial removal 관련 데이터를 설명한다(Fig.4 참조). 그러나 Data Availability는 산업 데이터의 기밀성으로 공유 불가임을 명시한다. 따라서 재사용 규모는 공개 raw 0건(공개 접근 관점), 산업 원자료 라이선스 not found. 논문은 data contract의 참고만 되고 벤치마크로 다운로드할 수 없다. 원시 관측 위치의 완전한 파일, 기기 uncertainty, 전체 pressure/flow history not found.

### 7.3 독립적인 계측 보정 후보: SiC 두께

Lin et al. (2026), Micromachines 17, 313, https://doi.org/10.3390/mi17030313 ; https://www.mdpi.com/2072-666X/17/3/313 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13028248/ .

Table 5는 SiC 연마 실험의 head/platen 20/80 rpm, 2 kg으로 표기된 하중, 5000 mesh diamond slurry 3%, 10 mL/min, 25±2°C 조건을 제공한다. 2 kg는 질량 또는 하중의 장비 표기이며 면적·순힘 없이 Pa로 바꾸지 않는다. Table 6은 5개 알려진 SiC 두께에서 dry/wet/보정 측정값 및 보고된 산포를 제시한다. 예: reference 345.48 μm, corrected 345.308±0.067 μm. 차이 h_corrected−h_ref는 −0.172 μm이지만 표의 error 표기는 +0.172이다. 이는 sign convention 또는 부호 불일치로 기록하며 절댓값 또는 원문 표기 그대로 보존한다. 저자가 보고한 보정 후 online RMSE 0.47471 μm(474.71 nm), deviation ±1 μm를 박막 TEOS 계측의 uncertainty로 전이하지 않는다.

논문 공개 및 일부 데이터 제공, 다른 자료는 요청 기반. 전체 raw 파일, 크기, 독립 교정성적서, 두께 측정 확장불확도, 얇은 막 CMP용 paired map: not found. 논문 공개 라이선스가 별도의 비공개 데이터까지 자동 적용되는 것으로 간주하지 않는다.

[제안] 이 사례는 실제 두께 측정에서 slurry 상태 및 센서 보정이 오차를 크게 바꿀 수 있음을 보여주는 계측 독립 검증 후보이지, 직접적인 Preston 물리 계수 검증이 아니다.

### 7.4 측정 자료 추출 시 반드시 구별할 오차

NIST TN 1297: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

$$
D_j=h_{\rm pre,j}-h_{\rm post,j},\quad
u^2(D_j)=u^2(h_{\rm pre,j})+u^2(h_{\rm post,j})-2\,{\rm cov}(h_{\rm pre,j},h_{\rm post,j}).
$$

u [nm]는 표준불확도, cov [nm²], 확장불확도 U=k_u u_c [nm], k_u는 coverage factor. 공통 offset이 있으면 단순히 N점 평균으로 1/√N 감소시킬 수 없다. 기기 불확도, wafer-to-wafer 산포, 그림 판독 오차, model discrepancy는 각각 저장한다. 그림에서 읽은 error bar의 정의가 명시되지 않으면 표준편차/표준오차/확장불확도 중 하나로 추정하지 않는다. 그림 디지털 판독값은 raw로 분류하지 않는다.

## 8. Held-out 검증: 공개 표의 회고적 시험과 실제 블라인드 시험

### 8.1 공개 수치로 완전히 계산 가능한 반례 벤치마크 H-data-01

원 자료: US9499721B2 Example 4 Table 4, https://patents.google.com/patent/US9499721B2/en . 목적은 고정 유량에서 nominal pressure에 대한 Preston 선형성의 반례를 확인하는 것이다.

| 입력/프로토콜 | 고정 조건 |
|---|---|
| 막/장비 | 200 mm TEOS, Mirra, IC1010 |
| 조성 | 2 wt% colloidal silica, pH 4.7; 각 입자 그룹 독립 |
| 설정 | platen 100 rpm, q=150 mL/min |
| calibration | 4 psi, 5 psi의 공개 rate |
| held-out label | 6 psi의 rate |
| 시간 이력 | 각 run이 일정 recipe라는 공개 명목 조건; 실제 contact duration과 ramp 시계열 not found |
| 출력 | 평균 MRR Å/min 및 nm/min |
| 평가 | 예측−실측 [nm/min], 제안의 baseline은 zero-intercept pressure linear |

동일 그룹 내에서 y=bP를 least squares로 적합:

$$
\hat b=\frac{\sum_{i\in cal}P_i y_i}{\sum_{i\in cal}P_i^2},\quad
\hat y_{\rm test}=6\hat b.
$$

P [psi], y [Å/min], b [Å/(min·psi)]. 상대속도 미상으로 SI Preston K가 아니다.

| 그룹 | 4/5 psi calibration Å/min | b Å/min/psi | 예측 6 psi Å/min | 관측 6 psi Å/min | signed error nm/min |
|---|---|---:|---:|---:|---:|
| 4B | 2630 / 3160 | 641.951 | 3851.707 | 3620 | +23.171 |
| 4F | 2780 / 3270 | 670.000 | 4020.000 | 1470 | +255.000 |

계산 근거: https://patents.google.com/patent/US9499721B2/en Table 4. 4B의 상대오차 약 +6.4%, 4F 약 +173.5%(관측 rate 분모). 선형성을 안정적으로 보이는 그룹과 큰 반례를 동시에 넣어 평균 점수에 숨겨지지 않도록 한다. 합격 기준은 실제 공정의 허용오차와 실험 불확도를 미리 받아야 하므로 현재 pass/fail은 미정이다. 두 그룹의 모든 공개 관측을 이미 확인한 상태에서 시험을 설계했으므로 이것은 **회고적 holdout 예제이지 진짜 블라인드 검증이 아니다**. 정밀 허용오차 선정, 원 기기의 uncertainty, 실제 mL/wafer 및 nm/wafer는 not found. 시간 정보를 임의의 60 s로 채워 실측 두께를 만들지 않는다.

### 8.2 실제 새 wafer 블라인드 H-data-02

다음은 우리 프로젝트용 제안이며 공개 실험으로 이미 수행되었다는 의미가 아니다. 200 mm TEOS 4B 유형 recipe가 실제 장비에서 재현·승인된 경우를 예로 든다. 5 psi nominal pressure, 실제 상대속도 v(t)는 encoder와 geometry를 통해 독립 계산한다. q_L, q_M, q_H는 사전 calibration과 승인된 포락선 안에서 정한다. 아래 수치는 소프트웨어 input replay 검증을 위한 **합성 예시**이고 실제 장비에서 안전한 범위라는 근거는 없다. 새 물리 시험은 공정 책임자의 승인 후에만 이력을 동결한다.

| 시간 s | χ | P 설정 | q 예시 mL/min | 의도 |
|---|---:|---|---:|---|
| −15–0 | 0 | no contact | 150 | prime |
| 0–30 | 1 | 5 psi nominal | 75 | 저유량 |
| 30–90 | 1 | 5 psi nominal | 150 | 고유량 |
| 90–120 | 1 | 5 psi nominal | 112.5 | 중간 유량 |

actual P,v,q 이력의 기록이 우선이다. 이 표의 150 mL/min 고정 recipe 명목 앵커는 https://patents.google.com/patent/US9499721B2/en 에 있다. 저유량/중간유량 선택과 스텝 길이는 본 조사 제안이다. 75,112.5의 실제 TEOS 안전 범위 및 성능 증거: not found.

합성 스케줄의 장부 정답은 다음과 같다.

$$
B_{\rm all}=(15\cdot150+30\cdot75+60\cdot150+30\cdot112.5)/60
=281.25\ {\rm mL}.
$$

$$
B_{\rm polish}=243.75\ {\rm mL}.
$$

prime 포함/제외의 차이는 37.5 mL. 이는 적산 코드의 해석해 시험이지 공개 실측값이 아니다. 새 실험에서는 별도의 gravimetric 또는 calibrated totalizer를 B_obs로 사용한다. 입력 q 센서를 단순 재적산한 값을 독립 검증 대상으로 삼지 않는다.

동일 총 소비량이나 평균 유량을 갖는 일정 유량 비교군을 추가할 수 있다(연마만 평균 121.875 mL/min, 위 120 s에 대해 산술 계산). 모델을 먼저 calibration data로 고정하고 일정/스텝 이력에서 서로 다른 공급 가용도 및 제거량을 예측한다. 동적 모델이라면 a0의 측정 또는 초기 준비 조건을 함께 잠근다.

예측 observable: 실제 스텝 입력을 이용한 평균 D_hat [nm/wafer], 원 좌표에서 D_hat,j [nm], MRR_hat [nm/min], B_hat [mL/wafer]. 독립 관측: h_pre,j,h_post,j, flow gravimetry, actual P/v 로그, T,pad state, instrument calibration. 공급 단계별 제거량을 구하려면 중간 endpoint 실측 또는 별도 wafer stopping 실험이 추가로 필요하다. 새 wafer 결과 및 K∞,q50,τ_a를 제공받지 않았으므로 실제 수치 예측 및 합격 결과는 not found.

### 8.3 사전 허용오차, 집계 단위 및 계약

$$
e_{D,i}=\widehat D_i-D_i\quad[{\rm nm}],\qquad e_{B,i}=\widehat B_i-B_i\quad[{\rm mL}],
$$

$$
{\rm RMSE}_D=\sqrt{\sum_i e_{D,i}^2/N_w},\qquad
{\rm bias}_D=\sum_i e_{D,i}/N_w,\qquad
{\rm RMSE}_B=\sqrt{\sum_i e_{B,i}^2/N_w}.
$$

N_w는 독립 wafer 수. 좌표별 오차는 별도 N_p 또는 면적 가중치로 집계. 제거량 균일도는 표본 기준

$$
NU_{\rm SD}=100\,s_D/\overline D,\quad
s_D=\sqrt{\frac{\sum_{j=1}^{N_p}(D_j-\overline D)^2}{N_p-1}}.
$$

평균 0일 때 NU undefined. 면적가중 분산이나 half-range NU는 다른 지표로 기록하고 퍼센트 차이는 percentage points로 표시한다. 관련 공개 코드 정의 및 0 처리 https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/models/uniformity.py ; 공개 공간 측정 사례 https://web.mit.edu/pccs/pub/2002/melvin-manufacturing.pdf .

[제안] 결과를 보기 전에 다음을 잠근다.

- 공정 소유자가 사용 목적(막 잔여량, 재고, 비용, 제어 정확성)에 따라 최대 모델 허용오차 T_D [nm], T_B [mL], 필요시 T_map [nm], T_NU [pp]를 정한다. 실제 요구 허용값 not found. 문헌 모델의 RMSE를 곧바로 허용오차로 정하지 않는다.
- calibration 계측 불확도와 prediction input propagation을 따로 추정한 뒤 U_e=k_u√(u_pred²+u_obs²−2cov(pred,obs))를 사용한다. 이때 불확도 단위는 비교량과 동일하다. NIST 지침 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .
- 보수적인 개별 wafer guard band 제안: |e|+U_e≤T이면 pass, |e|−U_e>T이면 fail, 그 사이는 inconclusive. 측정 capability 부족 때문에 T를 사후에 넓히지 않는다. 가상의 산술 예로 T_D=20 nm, U_e=5 nm라면 |e_D|≤15 nm가 pass 조건이다. 이 수치는 문헌 기준이 아니다.
- calibration과 holdout wafer id, recipe, 반복수, timebase, edge mask, coefficient version, code hash, acceptance policy, excluded conditions를 봉인한다. 독립 evaluator가 holdout label을 보유한다.
- 실패 시 그 결과를 보면서 적합한 새 모델은 같은 holdout으로 독립 성공을 주장할 수 없다. 새 wafer와 새 검증 계약으로 이동한다.

## 9. TAKT/common physics 엔진용 재현 가능한 저장 규약

본 절의 경로와 스키마는 구현 제안일 뿐 저장소에 생성한 파일이 아니다. 이번 커밋은 이 보고서 한 파일로 한정한다.

| 레코드 | 필수 필드 |
|---|---|
| source manifest | evidence_id, author/year/venue, exact URL, source type, access date, source revision/hash, data license, code license, download status, raw/derived/digitized 분류 |
| wafer-run | wafer_id, material/stack, tool, recipe_id, pad/slurry batch, conditioning, temperature, diameter, actual contact interval |
| time series | t_s, F_N, P_zone_Pa 또는 nominal flag, spindle rpm, direction, centers, q_ml_min, dispense/contact flags, calibrated input uncertainty |
| thickness map | x_mm,y_mm,h_pre_nm,h_post_nm,valid_mask,method,uncertainty_nm,correlation information, coordinate matching |
| volume | B_input_integrated_ml, B_independent_ml, prime allocation, measured density, measurement method |
| coefficients | name, SI unit, estimate, uncertainty, calibration_ids, conditioning and domain, derived/independent status |
| split | group unit, calibration_ids, test_ids, data freeze hash, prediction freeze hash, evaluator, hidden label status |
| score | observable, unit, error definition, denominator, tolerance, uncertainty, pass/fail/inconclusive/out-of-domain |

저장된 문헌 표와 독립 실측 데이터를 동일한 calibration corpus에 넣더라도 provenance가 보존되어야 한다. 동일 특허군·동일 논문·같은 경진대회 파일을 다른 URL로 얻었다고 독립 실험 수를 늘리지 않는다. MIT 코드와 GPL 코드, CC BY 4.0 데이터, 공개 열람만 가능한 논문을 각각 별도로 분류한다. 근거: https://github.com/khleecnce/cmp-sim/blob/main/LICENSE ; https://github.com/ViennaTools/ViennaPS ; https://data.mendeley.com/datasets/v2wvzhs6bt/1 ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf .

이산시간 구현에서 스텝 안의 contact/flow/endpoint 이벤트를 분할하고 물리 상태 h,a와 장부 B를 분리한다. 층이 끝나면 다음 막 모델로 전환하거나 미검증이면 정지한다. 적산식은 다음과 같다.

$$
h_{n+1}=\max(0,h_n-\delta h_n),\qquad
B_{n+1}=B_n+q_n\Delta t/60.
$$

h [m], q [mL/min], B [mL], Δt [s]. 접촉 off에서도 공급이 on이면 B는 증가한다. 정확 적분 및 layer crossing의 처리 결과를 save→restore→replay에서 확인한다. 기존 모델의 이벤트·상태 복원 기능과 연결할 설계다.

### 9.1 우선 실행할 테스트와 합격 표시

| 시험 | 기대 결과 | 판정 수준 |
|---|---|---|
| q 일정 + contact off | 제거 모델의 기계적 항 0, B는 적산 | E0 |
| 동일 방향·동일 rpm, 고정 중심 | v 일정, 균일 압력·공급 가정에서 NU=0(양의 제거량에 한함) | E0 |
| zero removal | NU undefined | E0 |
| 동일 스텝의 분할/복원 | h,a,B 동일 | E0 |
| H-data-01 4B/4F | 명시한 수치 회고적 재현 및 반례 flag | E1 |
| Melvin Fig.9–10 | 존 조정 효과, 동일 NU 정의의 조건부 비교 | E1 |
| Mu residence experiment | slurry state의 물리량 및 단위 비교, τ_a와 구분 | E1, raw 확보 후 E2 가능 |
| PHM 그룹 split | label-unit MSE/RMSE, 전처리 민감도 및 누락 처리 | 데이터 기반 예측 검증, 물리 E3 아님 |
| H-data-02 새 독립 실험 | 사전 허용오차로 D와 B 공동 판정 | E3 후보, 미수행 |

## 10. 조사 한계 및 결정 사항

- 기존 S111 총론을 GitHub 플러그인으로 읽었으며, Preston·Kopanski 등의 반복 설명을 최소화했다. 새로운 자료의 해석상 필요할 때만 교차 참조했다.
- 실제 특허 원문 Table 4 수치 및 오픈소스 소스·라이선스·파일 목록은 직접 확인했다. MIT PDF, Li et al. PDF의 스크린샷 접근은 실패하여 본문 추출 텍스트에 의존했다. PHM 공식 CFP 표 스크린샷은 확인했다. 일부 학술 저장소는 색인·서지·공개 재게시본을 이용했고 전문/원시 첨부파일 전부를 읽었다고 주장하지 않는다.
- 공식 PHM ZIP의 redirect 오류 및 Figshare 자산 접근 오류 때문에 전체 다운로드, hash 확인, raw CSV 재집계를 수행하지 못했다. Mendeley archive 내부 및 cmp-sim 실행도 미수행이다. 보고된 크기/수량과 직접 확인한 디렉터리 파일 개수를 구분했다.
- **not found:** 압력과 유량의 결합 sweep에 대한 2D 전후 두께 원시 맵, 실제 P/v/Q/t 이력, 별도 소비량 계측, 계측 불확도, 독립적인 보편 q50/τ_a, 실제 공정 허용오차. 이 결손 때문에 평균 MRR의 부분 검증과 공급·공간·소비량 물리 검증을 분리했다.
- 사용자 별도 지정 없이 설정한 연구 결정: 200 mm TEOS 특허를 압력 반례 anchor로, MIT 실험을 공간 비교 anchor로, Mu 실험을 transport anchor로 선정; E0–E4 등급과 H-data-02 입력 스케줄 및 guard band는 제안. 실제 장비의 안전성 및 수치 허용기준을 승인한 것이 아니다.
- 공개 표의 6 psi label을 이미 확인했으므로 H-data-01은 회고적 시험이다. 새 블라인드 실측 H-data-02는 미수행. 공통 엔진의 코드/설계 수정도 하지 않았다.

## 11. 최종 권고와 출처 대응표 — 이 관점이 우리 사례를 바꾸는 것

| 우리 사례에 반영할 변경 | 근거 URL |
|---|---|
| Preston 구현은 4B 정상군과 4F 역전군을 모두 포함하는 공개 수치 반례 테스트로 시작 | https://patents.google.com/patent/US9499721B2/en |
| 공간 균일도는 제거량 NU와 남은 두께 NU를 별도 저장하고 실제 존별 실험과 비교 | https://web.mit.edu/pccs/pub/2002/melvin-manufacturing.pdf |
| 유효 공급률, MRT, 제거 응답 시정수를 서로 독립 변수로 두고 실제 공급 부족은 별도 계측 | https://doi.org/10.1016/j.mee.2016.02.035 ; https://files.core.ac.uk/download/pdf/4397691.pdf#page=106 |
| cmp-sim의 운동학·단위·provenance·실패 회귀시험만 선별 재사용하고 문서 차원 불일치 및 η 누락을 수정 검토 | https://github.com/khleecnce/cmp-sim/blob/main/cmp_sim/models/uniformity.py ; https://github.com/khleecnce/cmp-sim/blob/main/docs/limits.md ; https://github.com/khleecnce/cmp-sim/blob/main/LICENSE |
| PHM은 scaled label 예측 benchmark로 격리하고 중복/이상치 및 그룹 분할 검증, SI 계수와 slurry 소비 검증에서는 제외 | https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://doi.org/10.1115/1.4042051 ; https://doi.org/10.1080/21642583.2026.2753948 ; https://doi.org/10.6084/m9.figshare.33184149 |
| 화학·재료 의존성은 CC BY 4.0 데이터로 별도 교정 후보를 구성 | https://data.mendeley.com/datasets/v2wvzhs6bt/1 ; https://data.mendeley.com/datasets/xtdv7rtn5h/1 |
| 실제 공간 맵은 비공개 산업 연구를 데이터 계약 참고로만 삼고 자체 paired map 수집 | https://doi.org/10.1007/s10845-025-02753-8 ; https://doi.org/10.1007/s10845-026-02872-w |
| 습식/건식 두께 계측 및 독립 적산 유량계를 별도 검증, 기기 오차를 문헌 모델오차로 대체 금지 | https://doi.org/10.3390/mi17030313 ; https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| 새 wafer에서 입력 이력·허용오차·계수·예측을 결과 공개 전에 동결하고 평균 제거 nm 및 소비 mL를 공동 판정 | https://patents.google.com/patent/US9499721B2/en ; https://doi.org/10.1016/j.mee.2016.02.035 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
