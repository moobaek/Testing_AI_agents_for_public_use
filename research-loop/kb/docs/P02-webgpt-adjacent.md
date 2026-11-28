---
id: P02-webgpt-adjacent
question_id: P02
domain: common-engine
source: webgpt-adjacent
title: 배관망 — 가까이 붙은 엘보의 상호작용 · 임의 3차원 배관 · 변하는 유체 물성
origin: 공통 엔진 남은 작업 — 미지의 3차원 배관망 · 근접 엘보 상호작용 · 가변 유체 물성
---
# P02 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 임의 3차원 배관을 1차원 공통 물리 엔진에서 다루는 방법 — 이웃 산업의 기술 전이와 2021~2026년 동향

조사 기준일: 2026-11-29. 대상: 공통 물리 엔진의 재순환 가열·건조 배관. 기존 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/P02/webgpt.md (master, 확인한 blob a4c58b8ec5149a7717e37943492baabef68eaa92)을 읽은 뒤 작성한 보완 보고서다. 기존 조사에서 상세히 다룬 Rahmeyer/CIBSE 표, Miller·Idelchik의 2차 구현, Crane의 TRANSFORM 수식, Hardy Cross/GGA 및 Modelica 스트림 명세를 그대로 재수록하지 않는다. 대신 건물 설비의 계측, 전력 변압기 냉각, 열교환기 분배관, 상수도·가스 네트워크의 상태 추정 및 최적화, 의료 영상 기반 혈관 모델, 물리 제약 그래프 학습을 비교한다. 2021~2026년 자료를 중심으로, 새로운 결론을 설명하는 데 필요한 이전 실험도 포함한다.

## 0. 결론과 근거의 강도

**권고 결론: 임의 3D를 지원한다는 것은 모든 배관을 3D CFD로 풀겠다는 뜻이 아니다. 3D 형상에서 보존법칙을 만족하는 0D/1D 모델을 생성하고, 누락되는 국소 물리와 불확실성에 따라 필요한 구역에만 충실도를 올리는 기능이다.** 이 구조는 혈관의 자동 모델 생성(Pfaller et al., 2022), 가스 관망의 오차 제어형 모델 계층(Domschke et al., 2022), 국소 CFD 결합(Hilhorst et al., 2025)에서 각각 구현 사례가 있다. 출처: https://doi.org/10.1002/cnm.3639 ; https://doi.org/10.1007/s00186-021-00765-7 ; https://doi.org/10.1002/cnm.70126

프로젝트 브리프의 고정 총유량 10 g/s, 평면 연속 배관, 측정 피드백 성숙도 4/10 및 독립 실험 수용 0건은 내부 자체 평가다. 본 보고서는 이를 사실로 가정하되 외부 검증 결과로 취급하지 않는다. 총유량이 질량 기준인지 체적 기준인지 다른 프로파일에서도 명시해야 한다. 다음 논의의 기본 가정은 단상 연속체, 강체 배관, 저마하수의 습공기이며, 응축·압축성 과도·진공·고농도 분산상은 별도 모델 도메인이다.

| 근거 수준 | 이번 조사에서 새로 얻은 것 | 전이 판정 |
|---|---|---|
| 확립된 보존법칙 및 검증 원칙 | 질량·에너지 보존, 압력손실과 정압차 구분, 검증 대상별 측정/계산 불확도 분리 | 직접 전이. NIST TN 2294: https://doi.org/10.6028/NIST.TN.2294 ; ASME V&V 20: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer |
| 한정된 물리 실험 | 덕트 엘보의 근접 상호작용, 신형 배관 피팅의 Re별 K와 불확도 | 실험 절차와 검증 도메인 직접 전이, 수치 자체는 동일 형상·조건에 한정. https://doi.org/10.1080/23744731.2016.1268904 ; https://doi.org/10.6028/NIST.TN.2342 |
| 수치 비교·동료심사 연구 | 혈관 72개 ROM/CFD 비교, 변압기 냉각 층류 접합부, 관상동맥 국소 CFD | 알고리즘과 검증 설계 전이. 제조 배관의 실험 정확도를 증명하지 않음. https://doi.org/10.1002/cnm.3639 ; https://doi.org/10.1016/j.euromechflu.2022.03.004 ; https://doi.org/10.1002/cnm.70126 |
| 최근 연구·방법론 | 가스 네트워크 GNN의 보존 제약, 상태 추정, 적응형 최적화 | 후보 선별 및 센서 보정용. 현재 엔진의 수리 해법을 대체할 근거 아님. https://arxiv.org/abs/2607.13610 ; https://doi.org/10.1016/j.watres.2024.122201 ; https://doi.org/10.1007/s00186-021-00765-7 |

핵심 산출물을 압력·유량·온도·수분의 벌크값으로 한정하면 1D는 유력하다. 그러나 국소 열유속, 벽면 반응, 혼합 불균일 또는 센서 위치의 유동장을 요구할 때는 별도의 공간 모델이 필요하다. 단일 K가 같은 서로 다른 유동장을 구분하지 못한다는 것은 모델 차원에서의 정보 손실이다. 혈관 ROM 사례의 적용 한계도 이와 같다: https://arxiv.org/abs/2111.04878 . 아래의 설계·시험 계약과 식의 조합은 본 보고서의 제안이며, 외부 논문에서 우리 엔진을 시험했다는 의미가 아니다.

## 1. HVAC와 배관 계측: 두 엘보의 간섭을 독립 계수의 합으로 간주하지 않는 방법

### 1.1 새로운 비교 근거: 동일 평면과 비동일 평면, 비단조성

Petersen, B. T., Gorman, J. M., Sparrow, E. M. (2018), “Pressure losses for turbulent flow through bends in series,” International Journal of Fluid Mechanics Research 45(2), 105–128. https://doi.org/10.1615/InterJFluidMechRes.2018019615 ; 연구기관의 초록: https://experts.umn.edu/en/publications/pressure-losses-for-turbulent-flow-through-bends-in-series/

이 논문은 기존 보고서의 실험 표와 다른 독립적인 수치 연구다. 두 개의 굴곡 조합을 U, S, 비평면으로 나누고, 분리 직관 길이 0~100D 및 세 Re(10,000, 50,000, 200,000)를 계산했다. U 조합은 간격을 줄일수록 손실이 단조롭게 감소했으나 S 및 비평면 조합은 약 3~5D에서 손실 최소값을 보였다. 이 범위는 해당 연구의 스윕 범위이지 다른 곡률·각도·입구 조건의 인증 도메인이 아니다. 구체적인 비평면 K 배열, 곡률별 계수와 최소값의 숫자는 이번에 열람한 연구기관 초록에서 not found.

| 굴곡 순서 | 연구에서 조사한 Re | 간격 | 관찰된 방향 |
|---|---:|---:|---|
| U, 동일 평면 | 10⁴, 5×10⁴, 2×10⁵ | 0~100D | 간격 감소와 함께 손실 감소 |
| S, 동일 평면 | 동일 | 0~100D | 3~5D 근처 최소 |
| 비평면 | 동일 | 0~100D | 3~5D 근처 최소 |

표 전체 출처: https://doi.org/10.1615/InterJFluidMechRes.2018019615 .

**전이:** 보정계수를 단순히 간격에 대한 단조 함수로 제한하면 안 된다. S/U/비평면 여부를 별도 feature로 취급하고 회전 부호 및 실제 두 굴곡의 형상을 보존한다. 보정계수의 물리적 구성은 다음처럼 정의한다(정의 및 산술은 본 보고서).

$$
C_{\rm int}(\mathbf x)=\frac{K_{\rm cluster}(\mathbf x)}{K_1+K_2},\qquad
\mathbf x=(Re,\epsilon/D,R_1/D,R_2/D,\theta_1,\theta_2,L_s/D,\phi,\mathcal I)
$$

$K_1,K_2$는 동일한 기준 동압으로 환산한 독립 굴곡 손실계수(무차원), $L_s$는 출구 접선과 입구 접선 사이 직관 길이(m, 데이터셋이 다른 기준을 쓰면 별도로 저장), $D$ 내경(m), $R$ 중심선 곡률 반경(m), $\theta$ 굴곡각, $\phi$ 연속 굴곡 평면 사이 방향각(rad), $\mathcal I$는 입구 프로파일 또는 유동 상태 클래스다. 평면 법선만으로 U/S를 판별할 때 CAD 면 법선의 자의적 방향을 쓰지 말고 흐름 방향의 접선 벡터를 기준으로 구성한다. 첫 굴곡의 접선 후 두 번째 굴곡의 회전 방향을 보존하고, 역류 시 순서와 각도 정의를 재계산한다. 보정 맵은 중간 직관의 벽 마찰을 포함하는지 명시하고 중복 합산하지 않는다. 압력손실 및 피팅 경계 정의 근거: https://doi.org/10.6028/NIST.TN.2294 .

### 1.2 공조 덕트의 RP-1682 실험: 계수 오차를 두 층으로 분해

Salehi, M., Idem, S., Sleiti, A. (2017), “Experimental determination and computational fluid dynamics predictions of pressure loss in close-coupled elbows (RP-1682),” Science and Technology for the Built Environment 23(7), 1132 ff. https://doi.org/10.1080/23744731.2016.1268904 ; 저자 원고 저장소 https://qspace.qu.edu.qa/bitstream/handle/10576/16432/Experimental%20determination%20and%20computational%20fluid%20dynamics%20predictions%20of%20pressure%20loss%20in%20close%20coupled%20elbows%20RP%201682.pdf?sequence=1 .

시험 형상은 305 mm 원형 5-gore 90° 엘보, R/D=1.5. 단일 엘보 측정값 C=0.12와 당시 ASHRAE DFDB(2015)의 0.18이 다르다. 표 4~5는 결합 피팅의 zero-length loss coefficient와 불확도를 보고한다. 아래는 선택한 두 지점이다. 저자 원문 표와 발행사 제공 자료를 출처로 하며 저자들의 모든 표를 복제하지 않는다.

| 조합 | 중심점 간격 Lint/D | 결합계수 2C | 원문 표의 계수 불확도 Δ2C | 실측 독립합 0.24 기준 Cint | 독립합 오차 (0.24−2C)/(2C) |
|---|---:|---:|---:|---:|---:|
| U | 2.36 | 0.174 | 0.059 | 0.725 | +37.9% |
| U | 12.40 | 0.225 | 0.064 | 0.938 | +6.7% |
| Z | 6.40 | 0.243 | 0.062 | 1.013 | −1.2% |

원자료: RP-1682 Tables 4–5, https://doi.org/10.1080/23744731.2016.1268904 ; https://www.researchgate.net/publication/312052489_Experimental_determination_and_computational_fluid_dynamics_predictions_of_pressure_loss_in_close-coupled_elbows_RP-1682 . 마지막 두 열은 보고서의 계산이며 단일 엘보 측정 오차와 결합계수 오차의 상관은 반영하지 않았다. 각 점의 신뢰구간 또는 유의성 판정은 not found/미계산. Lint/D는 이 논문에서 쓰는 중심점 간격이고 Petersen의 직관 Ls/D와 호환되지 않는다. 이 실험의 정확한 Reynolds 구간은 접근한 표·초록에서 not found. 모든 3D 배열의 실측값은 not found.

독립합을 실측 K가 아니라 DFDB 당시 K=0.18로 계산하면 2C=0.36이다. U의 2.36D 지점에서 0.36/0.174−1≈107%가 된다. 이것은 **단일 피팅 계수 선택 오차와 간섭 무시 오차가 결합된 산술 사례**이며, 단순히 “엘보 간섭 때문에 107% 틀린다”라고 해석하면 안 된다. 동일 연구의 CFD(k-ε, 개선된 벽면 처리)는 비교 대상 손실계수를 대체로 15% 미만 오차로 계산했다고 보고한다. 이것 역시 그 형상의 결과이며 보편적인 CFD 정확도 보장은 아니다. 출처: https://doi.org/10.1080/23744731.2016.1268904 .

정확한 정량 분리에는 다음 세 층을 기록하자.

$$
\Delta K_{\rm source}=K_{\rm DB,1}+K_{\rm DB,2}-K_{\rm meas,1}-K_{\rm meas,2}
$$
$$
\Delta K_{\rm interaction}=K_{\rm meas,1}+K_{\rm meas,2}-K_{\rm cluster,meas}
$$
$$
K_{\rm DB,1}+K_{\rm DB,2}-K_{\rm cluster,meas}
=\Delta K_{\rm source}+\Delta K_{\rm interaction}
$$

모두 무차원이며 기준 동압 및 피팅 경계 동일 조건의 대수적 항등식이다. 우리 엔진은 독립 계수 오차를 간섭계수에 흡수하지 않아야 한다. 단일 피팅을 먼저 시험하고 동일 부품을 재배치해 쌍을 시험한다. 프로젝트 전체 압력 오차율은 피팅 오차율과 별개다. 동일한 유량·밀도에서 피팅군의 손실이 전체 손실에서 차지하는 몫이 w이면 전체 오차율은 w 곱하기 해당 군의 상대오차다(다른 항이 불변이라는 가정의 항등식). 유량이 함께 바뀌는 관망에서는 다시 풀어야 한다.

### 1.3 2024~2025년 NIST: 피팅 계수는 계측 연구를 통해 다시 구축 중

Lin, L., Milesi-Ferretti, N., Glaeser, G. (2024), NIST TN 2294, Test Facility for Pressure Losses in Plumbing Pipes and Fittings, §2 Measurement Principles, §4 Instrumentation, §5 Validation Tests for a Straight Pipe. https://doi.org/10.6028/NIST.TN.2294 ; https://nvlpubs.nist.gov/nistpubs/TechnicalNotes/NIST.TN.2294.pdf . NIST의 실험대는 NTS 1/2~1인치, 시험부 약 0.30~4.57 m/s의 물 배관에 맞추어져 있다. 2024년 직관(내경 20.11 mm 구리관)의 마찰계수 반복 시험은 Colebrook과 ±3% 이내였다고 보고한다. 이것은 해당 실험대의 직관 점검 성적이며 엘보/가스/습공기의 검증 성적은 아니다.

Lin, L., Milesi-Ferretti, N., Glaeser, G., Kim, K. Y. (2025), NIST TN 2342, Measurement and Uncertainty Analysis of Pressure Losses in a Push-to-Connect Elbow and Coupling. https://doi.org/10.6028/NIST.TN.2342 ; https://www.nist.gov/publications/measurement-and-uncertainty-analysis-pressure-losses-push-connect-elbows-and-couplings .

| 실험 조건 | 관찰/계수 | 단위 및 적용 한계 |
|---|---|---|
| 상용 무연 황동 push-to-connect, NTS 3/4, 물, Re 약 10⁴~10⁵ | 엘보 K는 Re 상승 시 감소, Re>40,000에서 약 1.0 | 무차원, 해당 상품/형상 |
| 동일 종류의 coupling | 평균 K=0.007 | 무차원, 시험 Re 범위에서 거의 일정 |
| 등가길이 | 엘보 0.8~1.1 m, coupling 4.5~7.5 mm | 실제 부품의 물 시험에 한정 |
| 상류 압력 탭 3개 → 5개 | 확장불확도 최대 75% 감소 | 상대적 감소, 모든 시험의 보장 아님 |

표 출처: NIST TN 2342, https://doi.org/10.6028/NIST.TN.2342 . 정확한 회귀상수 및 불확도 표 전체는 접근 가능한 기관 요약에서 not found; PDF 열기 제한으로 확인하지 못했다. 새 실험은 Re 의존성을 관찰할 수 있다는 근거이지 K=1을 모든 엘보에 입력하라는 근거가 아니다.

**우리 엔진으로의 전이 — 계측 계약:** 상하류 정압 두 점만으로 fitting K를 확정하지 말고, 완전 발달부의 압력 구배를 여러 위치에서 회귀하여 피팅 경계로 외삽하고 속도두 및 고도항을 구분한다. NIST TN 2294 §2 Fig. 2가 이 측정 원리를 제시한다. 동일 밀도 비압축성에서

$$
\Delta p_L=p_1-p_2+\tfrac12\rho(\alpha_1 V_1^2-\alpha_2 V_2^2)+\rho g(z_1-z_2)
$$
$$
K_L=\frac{\Delta p_L}{q_{\rm ref}},\qquad q_{\rm ref}=\tfrac12\rho V_{\rm ref}^2
$$

$p$ 정압(Pa), $z$ 고도(m), $\rho$ 밀도(kg/m³), $V$ 단면 평균 속도(m/s), $g$ 중력가속도(m/s²), $\alpha$ 운동에너지 보정계수(무차원; NIST Fig.2의 단순화는 $\alpha=1$), $q_{\rm ref}$ 기준 동압(Pa). $\Delta p_L$이 직관 마찰을 제외한 국소 손실인지 별도 기록한다. 원형 단면 평균 속도 $V=4Q/(\pi D^2)$, 등가길이 $L_{\rm eq}=KD/f_D$(m). 출처: https://doi.org/10.6028/NIST.TN.2294 .

### 1.4 핸드북 계수 사용에 대한 이웃 분야의 추가 판단

Idelchik Handbook of Hydraulic Resistance, 3rd ed.(1994), Miller Internal Flow Systems, 2nd ed.(1990), Rennels & Hudson Pipe Flow(2012) Ch.15 Bends 및 Ch.16 Tees, Crane TP-410, ASHRAE Duct Fitting Database의 적용조건은 기존 보고서에 정리되어 있다. 이번 조사에서 수치 계수표를 추가로 직접 확보한 것은 위 RP-1682 및 NIST와 2025 ASHRAE의 선택된 tee 자료다. 기존 출처를 다시 인용하되 일반 조사와 중복되는 도표를 복제하지 않는다.

| 계수 라이브러리 | 이웃 분야의 교훈/이번에 확보한 상태 | 출처 |
|---|---|---|
| Idelchik 3판 | 모든 각도의 3D 복합 굴곡 간섭 수치 및 Reynolds 경계의 공개 1차 도표: not found. 원본 판본·도표별 정의 확인이 선행돼야 함 | NIST의 기존 문헌 조사 https://doi.org/10.6028/NIST.TN.2206 |
| Miller 2판, 식 10.1/Fig.10.4 관련 | 공개 2차 구현은 존재, 원본 3D 보정 수치의 신규 직접 확인: not found. 기존 보고서의 제한 조건을 그대로 보존 | https://www.hydraucalc.com/HydrauCalc_Help/topics/Sources%20doc/Composants/Coude/Coudes%20en%20U%20(1%20plan)%20-%20Section%20circulaire/MILLER%20-%20EN.htm |
| Rennels & Hudson 2012 Ch.15~16 | 원본 계수표/식 유효구간 전체: not found. 개별 bend와 tee의 대체 계수 계층 후보 | https://onlinelibrary.wiley.com/doi/book/10.1002/9781118275276 |
| Crane TP-410 | 2009판 기반 공개 코드 및 현행 상용판의 내용은 구별. 현행판의 모든 근접 엘보 보정표: not found | https://tp410.com/ ; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss.html |
| ASHRAE DFDB | 상용 fitting 표 전체: not found. RP-1682 실측과 DB 단일 엘보 K가 달랐음. 2025 Handbook의 Ch.22 공개 시험 요약 사용 가능 | https://www.ashrae.org/technical-resources/bookstore/duct-fitting-database ; https://doi.org/10.1080/23744731.2016.1268904 ; https://handbook.ashrae.org/handbooks/F25/IP/F25_Ch22/F25_Ch22_ip.aspx |

따라서 R/D, θ, Re, L/D에 대해 다른 문헌의 최솟값과 최댓값을 합쳐 하나의 직사각형 검증 도메인으로 만들면 안 된다. 각 상관식은 별개 도메인과 계측 기준을 가진다. 임의 회전각, 서로 다른 곡률과 각도의 쌍, 세 개 이상 연속 굴곡의 쌍별 보정 합성법에 대한 보편적인 오차 보장: not found.

## 2. 전력 변압기·열교환기: 층류 T자관과 분배관의 물리

### 2.1 변압기 냉각유: Re가 낮아지면 tee와 elbow 모델의 구조도 달라진다

Gustavo A. Patiño Jaramillo, María Inmaculada Iglesias Estrade, Marcos Vera Coello (2022), “Laminar flow and pressure loss in planar Tee joints: Pressure loss coefficients,” European Journal of Mechanics B/Fluids 94, 263–275, §2–7. https://doi.org/10.1016/j.euromechflu.2022.03.004 ; https://researchportal.uc3m.es/display/act552320 . 동반 연구 “Numerical simulations and flow analysis,” 92, 75–89 (2022), https://doi.org/10.1016/j.euromechflu.2021.10.008 .

자연순환 냉각유가 흐르는 변압기 권선의 좁은 채널을 겨냥한 연구다. 층류 정상 2차원 분기 및 합류, 90° sharp elbow에 대해 CFD 자료를 회귀하여 정압 손실계수를 만들었다. 공통 유로 Re와 유량분배비 외에 주유로/측면 채널 폭비를 명시적으로 포함하였다. 회귀의 Re 의존성은 쌍곡 및 로그 형태의 결합이다. 정확한 전체 회귀식의 숫자, Re/폭비/유량비의 완전한 훈련 범위는 본 조사에서 not found. 이 논문은 CFD로 관망을 검증했으므로 독립적인 제조 현장 실험 합격과 구분한다. 원형관 대신 준2D 채널이라는 차이가 특히 중요하다. 출처: https://doi.org/10.1016/j.euromechflu.2022.03.004 .

우리 프로젝트가 전이할 수 있는 것은 계수 숫자가 아니라 상태 의존 모델의 구조다. 원형관 기준:

$$
Re=\rho |V|D/\mu,\quad De=Re\sqrt{D/(2R_c)},\quad
\beta_A=A_b/A_c,\quad r_b=\dot m_b/\dot m_c.
$$

$\mu$ 동점도가 아닌 동적 점도(Pa·s), $De$는 본 보고서에서 채택한 Dean 수 관례(무차원), $R_c$ 중심선 곡률 반경(m), $A_b,A_c$ 측면/공통 단면(m²), $\dot m_b,\dot m_c$ 질량유량(kg/s; 분류된 정상 분기/합류에서 양의 크기). 곡률이 만드는 2차 유동의 특징량은 폐쇄식의 입력 후보이며, 특정 De 한계에서 3D가 반드시 필요하다는 보편 수치는 not found. Dean 효과 및 형상별 비단조 간섭 근거: https://doi.org/10.1615/InterJFluidMechRes.2018019615 .

층류에서 $\Delta p \propto Q$이고 난류 관례에서는 $\Delta p \propto Q|Q|$와 같은 비선형 항을 갖는다. 따라서 K 하나를 영유량까지 연장하는 대신 아래와 같은 저차 형태를 **회귀 후보**로만 제안한다.

$$
\Delta p_e=a_e(T,X)\dot m_e+b_e(T,X)|\dot m_e|\dot m_e
$$

$a_e$ 단위 Pa·s/kg, $b_e$ Pa·s²/kg², $X$ 물질 조성. 2포트 수동 부품에서 $a_e,b_e\ge0$이면 방향을 바꿔도 소산적이다. 이는 Patiño 등의 논문 회귀식을 재현한 식이 아니며, 실제 계수는 독립 실험/CFD로 얻어야 한다. 일반화된 숫자 범위: not found. 좁은 비원형 단면은 hydraulic diameter $4A/P_{\rm wet}$만 같다고 원형관의 회귀값이 같지는 않다. 소스의 형상 분류를 먼저 확인해야 한다. 관련 실용 코드에서 저유량 선형화 및 전이 Re를 별도 파라미터로 둔 사례: https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html .

### 2.2 티의 음수 계수는 비용의 음수가 아니라 기계에너지의 분기 간 전달이다

Schmandt, B., Herwig, H. (2015), “The head change coefficient for branched flows: Why ‘losses’ due to junctions can be negative,” International Journal of Heat and Fluid Flow 54, 268–275. https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 . 합류의 세부 CFD 분석에서 경로별 기계에너지 변화는 점성 소산뿐 아니라 인접 흐름 사이 전달을 포함한다. 개별 경로의 음수 계수는 실제 음의 소산과 구분해야 한다. 이것은 기존 보고서가 설명한 Crane 음수값의 별도 물리적 근거다.

다음은 동일 밀도의 수평, 정상, 단열, 축일 없는 multiport에 한정한 전체 포트 passivity 검사(보존법칙 기반 본 보고서의 식).

$$
P_{\rm mech,in}-P_{\rm mech,out}=
\sum_{i\in I}Q_i p_{t,i}-\sum_{j\in O}Q_j p_{t,j}\ge0,
\quad p_{t,k}=p_k+\alpha_k\rho V_k^2/2.
$$

$Q_i$ 양의 체적유량(m³/s), $p_t$ 총압(Pa), $P_{\rm mech}$ 기계적 에너지 전달률(W). 분기에서 한 공통 입구, 두 출구라면 공통 동압 $q_c$로 두 경로의 head change를 표현할 때 $Q_c=Q_r+Q_b$와 함께

$$
P_{\rm diss}=q_c(Q_r K_r+Q_b K_b)\ge0.
$$

예를 들어 단순 대수 테스트로 $Q_r/Q_c=0.8$, $Q_b/Q_c=0.2$, $K_r=-0.1$, $K_b=0.7$이면 가중합은 0.06으로 양수다. **이는 단위 테스트용 임의 숫자이며 실제 tee의 측정값이나 Crane 유효구간이 아니다.** 같은 방식으로 합류에서는 공통 출구 동압을 기준으로 두 입구의 head change를 가중한다. 밀도 차가 큰 습공기, 상변화, 열원·압축기가 있는 경우 이 단순 부등식을 그대로 적용하지 않고 전체 질량·에너지·엔트로피 및 축일을 정의한다. 참조: https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 ; https://doi.org/10.6028/NIST.TN.2294 .

2025 ASHRAE Handbook—Fundamentals, Ch.22 Pipe and Tube Design, Table 7 Summary of Test Data for Loss Coefficients K for Steel Pipe Tees는 다음 실제 단일 유로 극한의 예를 제공한다. 100% branch, 100% line 등 표 원문의 모드 정의를 준수해야 한다.

| 형상 | 속도 | 100% branch K | 100% line K |
|---|---:|---:|---:|
| 2 in threaded tee | 4 ft/s (1.2192 m/s) | 0.93 | 0.19 |
| 4 in welded tee | 8 ft/s (2.4384 m/s) | 0.57 | 0.06 |

출처: https://handbook.ashrae.org/handbooks/F25/IP/F25_Ch22/F25_Ch22_ip.aspx , Table 7. 단위 환산은 산술. 이 두 조건만으로 연속 유량비 및 음수 구간을 보간할 수 없다. 해당 자료의 정확한 Re와 모든 유량분배 실험 곡선: not found. Crane 기반 공개 컴포넌트는 branch 및 run의 계수를 별도로 계산하고 공통 포트 동압을 쓴다. https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss.html . 단면비의 정의 $\beta_A$와 지름비 $\beta_D$가 혼동되면 제곱 오차가 생긴다. 공통관 지름과 직진관 지름이 같다는 구현 가정을 위반하거나 기하학적 측면 가지가 실질적 공통 포트가 되는 역류에서는 이 구현의 유효성은 not found; 일반 3-port map 혹은 추가 모델이 필요하다.

### 2.3 분배관 균일도: 전체 압력손실 합격만으로는 부족하다

Jiang, Y., Alawee, W. H., Essa, F. A., Abdullah, A. S., Omara, Z. M., Ahmad, H., Ali, R., Wang, F., Menni, Y. (2022), “Effect of area ratio and Reynolds number on the distribution of discharge in dividing manifold,” International Journal of Low-Carbon Technologies 17, 1271–1279. https://doi.org/10.1093/ijlct/ctac018 . 연구에는 직경 101.6 mm 헤더와 50.8 mm 측관 5개, 220 mm 간격의 실제 모형 및 직경을 달리하는 추가 형상이 포함된다. 비교의 독립 축은 헤더와 측관의 단면비 및 Re이다. 정확한 모든 Re 및 실험 오차는 접근한 초록에서 not found.

Nehir, Y., Tokgoz, N., Can, A., Yılmaz, C. (2026), “Experimental and numerical investigation of manifold geometry effects on flow distribution and pressure drop in fin-and-tube heat exchangers,” International Communications in Heat and Mass Transfer, article 111986. https://doi.org/10.1016/j.icheatmasstransfer.2026.111986 . 물 폐회로 시험의 10개 작동점 질량유량 0.0649~0.106 kg/s(난류), 열교환기와 헤더를 함께 비교하는 CFD 프레임을 제안했다. 공개 초록을 확인했으며 각 분기 원자료, 각 작동점 오차 및 정확한 coefficient map: not found. 공장 전이에서 헤더만 검증하고 제품 통과 저항을 빼먹지 말아야 하는 이유다.

헤더를 연속한 3-port 요소로 구성하고 측관의 실제 하류 저항 및 제품 압력손실을 풀어야 한다. 전체 압력차와 별도로 다음 두 지표를 제안한다.

$$
CV_{\dot m}=\frac{\sqrt{N^{-1}\sum_{i=1}^{N}(\dot m_i-\overline{\dot m})^2}}{|\overline{\dot m}|},
\quad \overline{\dot m}=N^{-1}\sum_i\dot m_i
$$
$$
E_{\max}=\max_i \frac{|\dot m_{i,S}-\dot m_{i,D}|}{\max(|\dot m_{i,D}|,\dot m_{\rm floor})}.
$$

$N$ 설계상 동종 분기 수, $S$ 예측, $D$ 실측, $\dot m_{\rm floor}$ 사전 정한 소유량 척도(kg/s). CV는 공급 균일도가 목적일 때만, 서로 다른 요구유량이면 각 목표 대비 편차를 사용한다. 평균이 영에 가까우면 CV는 미정으로 처리한다. 해당 식은 비교를 위한 프로젝트 지표 정의이며 문헌의 보고값은 아니다. 열교환기/분배관 비교의 근거 URL: https://doi.org/10.1093/ijlct/ctac018 ; https://doi.org/10.1016/j.icheatmasstransfer.2026.111986 .

## 3. 상수도와 다중 에너지 네트워크: 해법은 형상 추출과 독립된 전역 보존법칙

Hardy Cross(1936), 원문 https://www.ideals.illinois.edu/items/4876/bitstreams/19082/data.pdf 및 EPA EPANET 2.2 §12 https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html 는 기존 조사에서 이미 검토됐다. 이번 추가 조사는 다른 분야에서 그 관망 해법을 어떻게 센서·최적화 및 모델 계층으로 확장하는가에 집중한다.

### 3.1 모델 라이브러리에서 전역 잔차와 Jacobian을 구성한다

L. Lohmeier 등의 pandapipes 연구(2020), “Pandapipes: An Open-Source Piping Grid Calculation Package for Multi-Energy Grid Simulations,” Sustainability 12(23), 9899, §3.1. https://doi.org/10.3390/su12239899 . 분야는 전력, 열, 가스의 결합 네트워크다. 공통 테이블에 부품 데이터를 정의하고 부품별 방정식에서 Newton–Raphson 전역 계산을 구성한다. 연결성 확인과 정상/준정상 유동·열 해석을 분리할 수 있는 점이 우리 엔진과 유사하다. 가스 압축성 모델과 습공기 다상 열질량전달의 동일성은 성립하지 않는다.

본 보고서의 그래프 표현(정상 질량수지와 독립 두 포트의 예):

$$
B\dot{\mathbf m}=\mathbf s,\qquad B^\mathsf T\mathbf p=\mathbf F(\dot{\mathbf m},\mathbf T,\mathbf X,\mathbf u)
$$

$B$ 노드-간선 incidence 행렬(간선 출발 노드 +1, 도착 −1, 무차원), $\mathbf s$ 외부 순공급(kg/s), $\mathbf p$ 노드 정압(Pa), $\dot{\mathbf m}$ 간선 질량유량(kg/s), $\mathbf F$ 고도·속도두·손실·구동력 포함 압력 잔차(Pa). $\mathbf u$ 팬/밸브 설정. 단일 tee의 다중 포트는 별도의 block residual을 구성해야 한다. 방향은 좌표 선택이며 실제 유량은 음수 허용. 순환에 필요한 구동 압력은 팬/펌프 곡선이나 외부 경계 조건으로 주어야 하며 고정 총유량은 이를 대체하는 시험 모드일 뿐이다.

압력 기준이 없는 연결 성분의 gauge 자유도를 제거한다. 닫힌 루프의 정압차 합은 0이지만 팬과 손실이 포함된 부품 잔차가 닫히는지도 확인한다. 단순 두 포트 정상계의 Newton block 예는

$$
\begin{bmatrix}0&B\\B^\mathsf T&-J_F\end{bmatrix}
\begin{bmatrix}\delta p\\\delta\dot m\end{bmatrix}=-\begin{bmatrix}B\dot m-s\\B^\mathsf T p-F\end{bmatrix}.
$$

$J_F=\partial F/\partial\dot m$의 단위 Pa·s/kg; 고정압 경계 행 제거, 밀도 및 tee 계수의 교차 미분은 실제 모델에서 추가해야 한다. GGA/Schur 보조 해법은 $J_F$의 대각 및 단조 가정이 유효할 때 편리하나 일반 multiport 상호작용의 비대각 Jacobian을 무시하면 안 된다. 위 식은 일반 보존법칙에서 유도한 구현 예시이며 EPANET 전체 알고리즘 복제는 아니다. 근거: https://usepa.github.io/EPANET2.2/12_analysis_algorithms.html ; https://doi.org/10.3390/su12239899 .

### 3.2 상수도 압력 의존 공급과 팬-부하 교점의 대응

EPA WNTR는 EPANET 기반 수요 고정 및 압력 의존 수요 해석을 제공한다. https://usepa.github.io/WNTR/hydraulics.html . 공장에 전이할 것은 낮은 공급 압력에서도 요구량을 무조건 만족한다고 간주하지 않는 관점이다. 예를 들어 단일 폐회로에서 운전점은

$$
\Delta p_{\rm fan}(\dot m,n,T,X)-\Delta p_{\rm network}(\dot m,T,X,\mathbf u)=0.
$$

$n$ 팬 회전수(단위 rpm 또는 s⁻¹ 명시), $\Delta p$ Pa. 이것은 두 곡선 교점의 정의이며 특정 팬의 상사계수나 압력-유량 숫자는 not found. 압력 의존 물 수요식의 지수 및 최저 수두를 건조기 팬/제품에 그대로 전이하면 안 된다. 우리 엔진에서는 고정 유량 모드와 실제 팬 곡선 모드를 나란히 두고 같은 형상에서 비교한다. 팬의 operating map과 소비 전력, 열 발생 모델의 유효구간은 별도 자료가 필요하다.

### 3.3 영유량과 역류: Modelica 라이브러리가 알려주는 구현상의 함정

Modelica stream 명세의 원리는 기존 보고서 참조: https://specification.modelica.org/master/stream-connectors.html . 추가로 LBL Buildings.Fluid.FixedResistances 문서(최신 공개 버전 및 v8.1.0)를 확인했다. https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html ; https://simulationresearch.lbl.gov/modelica/releases/v8.1.0/help/Buildings_Fluid_FixedResistances.html . 문서는 from_dp 설정에 따라 비선형 방정식 구성이 달라질 수 있고, 초기화 및 열팽창/수축 때문에 역류가 일어날 수 있으며, 역류를 제외할 경우 실제 역류가 없음을 보장해야 한다고 설명한다. 최신 문서 일부 컴포넌트의 m_flow_small 기본은 10⁻⁴|m_flow_nominal| kg/s이고, 유량 저항의 n=1(층류), n=2(난류), deltaM=0.1 등의 기본 파라미터가 보인다. 이들은 소프트웨어 기본값이지 범용 실험 계수가 아니다.

영 근처의 매끄러운 대안으로 다음을 후보로 제안한다.

$$
F_\delta(\dot m)=b\dot m\sqrt{\dot m^2+\delta^2},\quad
\frac{dF_\delta}{d\dot m}=b\frac{2\dot m^2+\delta^2}{\sqrt{\dot m^2+\delta^2}}.
$$

$b$ Pa·s²/kg², $\delta$ kg/s, 결과 Pa. $\delta>0$에서 도함수가 영유량에서 $b\delta$가 된다. 이 자체는 수치 정규화 예이고 실제 laminar law를 대체하지 않는다. $\delta$를 10배 축소·확대했을 때 목적량이 달라지는지 별도 시험하며 수치오차를 물리 오차 예산 안에 둔다. 기존 모델을 사용해 실제 0 근방의 Reynolds 전이를 평가한다.

TRANSFORM의 공개 TeeJunctionVolumeLoss 구현은 Crane TP-410(2009) 기반의 직진/측면 손실과 중심 혼합 체적을 결합하고, 공통 유량 방향에 따라 spliceTanh를 이용해 전환한다. https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss.html . 기존 보고서의 개별 K 함수에 대한 설명을 넘어 직접 컴포넌트 재사용 후보가 된다. 사용 전 공통관/직진관 동일 직경 가정, 모든 유동 역할 변화, 접합부 열혼합 및 passivity, 해석기에서 컴파일/실행을 검증해야 한다. 이번 연구는 해당 컴포넌트 실행이나 우리 엔진과의 비교를 하지 않았다.

## 4. 제어·통계: 계측과 관망 보정이 없는 자동화는 신뢰성 개선과 다르다

Bartos, M., Thomas, M., Kim, M.-G., Frankel, M., Sela, L. (2024), “Online state estimation in water distribution systems via Extended Kalman Filtering,” Water Research 264, 122201. https://doi.org/10.1016/j.watres.2024.122201 ; https://pubmed.ncbi.nlm.nih.gov/39137483/ . 연구는 1D Saint-Venant 기반 상태공간 모델과 희소 센서의 EKF를 결합하여 계측하지 않은 지점의 유량·수두를 추정한다. EPANET의 기존 extended period 계산과 비교하고 holdout을 통해 추정 성능을 평가했다. 전체 센서 배치, 모든 RMSE 숫자와 제조 습공기 성능: not found. 초록 및 논문의 결론을 확인한 범위다.

공통 엔진의 전이식은 표준 EKF 형태의 설계 예시:

$$
x_{k+1}=f(x_k,u_k,\vartheta)+w_k,\qquad y_k=h(x_k)+v_k
$$
$$
P^-_k=A_kP^+_{k-1}A_k^\mathsf T+Q_w,\quad
G_k=P^-_kH_k^\mathsf T(H_kP^-_kH_k^\mathsf T+R_v)^{-1}
$$
$$
x^+_k=x^-_k+G_k(y_k-h(x^-_k)),\qquad
P^+_k=(I-G_kH_k)P^-_k(I-G_kH_k)^\mathsf T+G_kR_vG_k^\mathsf T.
$$

$x$ 상태(압력 Pa, 질량유량 kg/s, 온도 K, 물 질량분율 kg/kg), $u$ 제어 입력, $\vartheta$ 파라미터, $w,v$ 과정 및 관측 잡음, $P,Q_w,R_v$ 공분산(각 항은 해당 상태/관측 단위의 곱), $A,H$ 모델 및 관측 Jacobian, $G$ 칼만 이득. DAE를 쓰는 경우 독립 상태에 적용하거나 보존 제약 위에 상태를 재투영해야 한다. EKF 적용이 실제로 정확한지는 잡음/선형화/가관측성 및 홀드아웃으로 따로 확인한다. 위 식은 본 시스템의 제안이며 해당 논문의 모든 수치 알고리즘을 재현한 것이 아니다. 근거: https://doi.org/10.1016/j.watres.2024.122201 .

### 4.1 보정 가능성과 식별 가능성을 분리

권고: K, roughness, fan curve, 유량계 bias를 동일한 총압차 한 개에 맞추는 방식은 피한다. 예를 들어 동일 유량에서 $\Delta p=c(K_1+K_2)$라면 두 계수에 대한 Jacobian의 열이 동일해서 개별 K는 식별 불가능하다. 여기서 $c=q_{\rm ref}$ Pa. 여러 유량점만 추가해도 두 독립 K가 같은 형태로 들어가면 동일 문제가 남을 수 있다. 따라서 피팅의 국소 압력탭 및 적어도 일부 분기 유량 측정이 필요하다. 이는 선형대수의 직접적 결과이며 NIST의 압력탭 연구와 일치한다. https://doi.org/10.6028/NIST.TN.2342 .

가중 최소제곱 역문제를 제안한다.

$$
\hat\vartheta=\arg\min_{\vartheta\in\Theta}
(y-\hat y(\vartheta))^\mathsf T R_v^{-1}(y-\hat y(\vartheta))
+(\vartheta-\vartheta_0)^\mathsf T\Sigma_0^{-1}(\vartheta-\vartheta_0).
$$

$y$ 측정 벡터, $\Theta$ 계수의 물리·실험 도메인, $\Sigma_0$ 사전 공분산. 단위는 각각의 측정 변수 단위를 일치시켜 최종 목적함수를 무차원으로 만든다. 감도 행렬 $S_{ij}=\partial \hat y_i/\partial \vartheta_j$의 whitened singular value 또는 Fisher information $S^\mathsf T R_v^{-1}S$를 점검한다. 노이즈, 단위 정규화, prior에 민감하므로 보편적인 최소 특이값 기준은 not found. 실험 후 조정한 K는 calibration이고 다른 형상·운전점의 prediction은 validation으로 기록한다. 출처: 계측 설계 https://doi.org/10.6028/NIST.TN.2294 ; 상태 추정 https://doi.org/10.1016/j.watres.2024.122201 ; 검증 원칙 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

## 5. 열물성: HVAC에서 단상 습공기 물성 계산을 표준화하는 최근 동향

Herrmann, S., Kretzschmar, H.-J., Aute, V. C., Gatley, D. P., Vogel, E. (2021), “Transport properties of real moist air, dry air, steam, and water,” Science and Technology for the Built Environment 27(4), 393–401, ASHRAE RP-1767. https://doi.org/10.1080/23744731.2021.1877519 . 기존 보고서는 2025 ASHRAE Handbook의 표를 주로 사용했으나, 그 이전인 2021년의 수송물성 모델 연구를 별도로 확인했다. 이 연구는 실재기체 혼합물 점도 및 열전도도에 대한 Vesovic–Wakeham 혼합 모델 수정안을 제시했다.

| 자료/물성 범위 | 압력(절대) | 온도 | 습도비 W | 제한 |
|---|---|---|---|---|
| RP-1767 점도·열전도도 계산 범위 | 0.01 kPa~10 MPa | −70~300°C | 0~10 kg 물/kg 건조공기 | 실제 상 상태 및 입력 조합의 물리적 허용성 별도 |
| CoolProp humid-air API 문서의 일반 식 범위 | 0.01 kPa~10 MPa | −143.15~350°C | 0~10 kg/kg 건조공기 | API 전체 설명이며 RP-1767의 수송물성 범위로 간주 금지 |

출처: https://doi.org/10.1080/23744731.2021.1877519 ; https://coolprop.org/fluid_properties/HumidAir.html ; https://github.com/CoolProp/CoolProp/blob/master/Web/fluid_properties/HumidAir.rst . CoolProp 구현은 기존 RP-1485에 기반한다고 문서가 설명한다. 두 연구를 동일 모델로 취급하지 않는다. 프로젝트가 선택한 Modelica Medium과 버전별 일치 여부는 not found(실행 비교 안 함). ASHRAE Handbook—Fundamentals 2025 Ch.1 Psychrometrics, transport properties Tables 4–5 https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx 도 별도 참조 표로 사용 가능하다.

물성 어댑터의 기본 상태를 $p$ Pa(abs), $T$ K, $X_w$ kg 수증기/kg 습공기로 정의하자는 제안이다. 건조공기 기준 습도비 $W$와 변환은 질량 정의로부터

$$
X_w=\frac{W}{1+W},\qquad W=\frac{X_w}{1-X_w},\qquad
\rho_{\rm moist}=\frac{1+W}{v_{da}}.
$$

$v_{da}$는 m³/kg 건조공기. $h_{da}$ J/kg dry air와 $h_{ma}$ J/kg moist air의 동일 영점 기준 변환은 $h_{ma}=h_{da}/(1+W)$이다. 각 라이브러리가 쓰는 기준과 영점 차를 별도로 확인한다. Modelica/FMI 연결에 질량 기준을 타입으로 넣어야 한다. CoolProp 문서에는 건조공기 기준 엔탈피 및 물성 검증 예제가 있다: https://coolprop.org/fluid_properties/HumidAir.html .

### 5.1 상수 물성 허용 기준을 출력별 감도에서 역으로 결정한다

같은 관에서

$$
\Delta p = K\frac{\dot m^2}{2\rho A^2},\quad
Re=\frac{|\dot m|D}{A\mu},\quad
Pr=\mu c_p/k,\quad Sc=\mu/(\rho D_{wa}).
$$

$K$ 무차원, $A$ m², $c_p$ J/(kg·K), $k$ W/(m·K), $D_{wa}$ m²/s. $Nu$와 $Sh$는 선택한 형상/유동/경계조건의 상관식으로 평가하고, $h=Nu\,k/D$ (W/m²/K), $k_m=Sh\,D_{wa}/D$ (m/s; 질량 플럭스 기준 농도차를 별도로 정의)로 변환한다. 이 식들은 정의 및 기존 압력손실 식에서의 유도이며 특정 Nusselt·Sherwood 상관식의 보편 적용을 주장하지 않는다. 출처: https://doi.org/10.6028/NIST.TN.2294 ; https://doi.org/10.1080/23744731.2021.1877519 ; https://handbook.ashrae.org/handbooks/F25/SI/F25_Ch01/F25_Ch01_si.aspx .

고정 질량유량에서는 로그 미분으로

$$
d\ln\Delta p=d\ln K-d\ln\rho,\qquad
d\ln Re=-d\ln\mu
$$

이고 고정 체적유량에서는 $d\ln\Delta p=d\ln K+d\ln\rho$이다. 팬 곡선이 유량까지 바꾸면 $2d\ln|\dot m|$ 항도 필요하다. 이는 대수적 결과다. 따라서 기준 물성의 선택은 네트워크 압력과 분기유량, 물질전달계수 및 잔류수분의 최종 변화량을 함께 검사하는 방식으로 한다. 특정 온도차 또는 RH 차만으로 constant property를 보장하는 범용 숫자: not found. 응축 전후 및 포화 접근에서는 단상 모델의 적용 상태를 별도로 판단한다. 상대습도는 온도와 압력의 함수인 상태 파생량이지 보존되는 수분 종 자체가 아니다. 수분/열 수지는 다음 §6의 질량 분율 또는 건조공기 기준으로 통일한다. 실제 측정으로 승인된 모델이 아직 없으므로 허용오차 수치는 이 보고서에서 결정하지 않는다.

## 6. 가스 수송·제어: 시간 변화를 적응형 모델 계층으로 풀기

Domschke, P., Kolb, O., Lang, J. (2022), “Fast and reliable transient simulation and continuous optimization of large-scale gas networks,” Mathematical Methods of Operations Research 95, 475–501. https://doi.org/10.1007/s00186-021-00765-7 ; https://link.springer.com/article/10.1007/s00186-021-00765-7 . 논문은 시간·공간별 물리 모델을 충실도 계층에서 선택하고 감도 기반 모델 오차 추정 및 적응 공간·시간 격자를 적용하며, 이산 adjoint 및 SQP를 이용하여 압축기 운전영역과 압력 제약이 포함된 과도 최적화를 수행한다. 제조 엔진의 압력손실 맵에 적용된 논문은 아니다. 정확한 공장 후보 평가 시간 개선치: not found.

**전이:** 압력은 준정상, 온도·수분·제품은 동적으로 놓는 현재 구성을 첫 계층으로 사용하고, 급격한 유량 변화·압력 축적이 무시되지 않는 경계에서 동적 1D로 승격한다. 가스관의 압축성 방정식을 습공기 저속 루프에 그대로 대입하지 않는다. 다음은 물질 및 에너지 저장이 있는 제어체적의 기본식(부호는 유입/유출 양의 크기).

$$
\frac{dM}{dt}=\sum_{in}\dot m-\sum_{out}\dot m+\dot m_{\rm src}
$$
$$
\frac{d(MX_w)}{dt}=\sum_{in}\dot m X_{w,in}-\sum_{out}\dot m X_{w,out}+\dot m_{w,\rm src}
$$
$$
\frac{dU}{dt}=\sum_{in}\dot m h_{in}-\sum_{out}\dot m h_{out}+\dot Q+\dot W_{\rm in}
$$

$M$ kg, $U$ J, $h$ J/kg moist mixture, $\dot m_{\rm src}$ kg/s, $\dot Q,\dot W_{\rm in}$ W. 강체 제어체적, 유출입의 운동/위치에너지 무시 및 단상이라는 기본 가정; 증발/응축이나 경계 물질 공급 시 그 엔탈피를 유입출 항 또는 소스에 일관되게 포함해야 한다. 건조 제품에서 사라진 물은 유체에 추가하거나 배출 응축량으로 닫혀야 한다. 내부 에너지에는 상태에 맞는 EOS/열용량이 필요하다. 이러한 상태는 Modelica stream connector로 결합한다. 참고: https://specification.modelica.org/master/stream-connectors.html ; 동적 모델 계층 https://doi.org/10.1007/s00186-021-00765-7 .

공통 엔진의 모델 승격 판단을 위한 무차원 시간 척도 제안:

$$
\tau_a=L/c,\quad \tau_f=L/|V|,\quad \tau_b=\text{공급·제어 변화의 대표 시간},\qquad
\Pi_a=\tau_a/\tau_b,\quad \Pi_f=\tau_f/\tau_b.
$$

$L$ 관심 구간 길이(m), $c$ 음속(m/s), $V$ 평균 속도(m/s), 모든 시간 단위 s. $\tau_a$는 압력 정보 전달, $\tau_f$는 물질의 체류 척도이며 동일하지 않다. $\tau_a/\tau_b$가 충분히 작아도 $\tau_f/\tau_b$가 무시할 수 없으면 온도·수분의 이송 지연은 남는다. 특정 허용 수치 및 팬 변화 조건별 임계값은 not found; 비교 시험으로 정한다. 영유량이면 $\tau_f$는 발산하고 분자 확산/저장 항의 상대 중요도를 검토한다. 기존 고정 10 g/s 결과를 과도 상태 검증으로 승격하지 않는다.

후보 최적화의 권고(본 보고서):

$$
\min_{u(t)}\int_0^H [P_{\rm fan}(t)+P_{\rm heater}(t)]\,dt,\qquad
T_{\rm product}(H)\ge T_{\min},\quad W_{\rm product}(H)\le W_{\max}
$$

$H$ horizon(s), $P$ W, 목적 J, $W_{\rm product}$ 제품 수분 함량이며 kg 물/kg 건조고체인지 별도 타입으로 명시한다. 온도 제약이 목표 범위라면 상하한 모두 둔다. 여기에 설비 한계, 물성·계수 검증 도메인, 불확도 및 시간 변화 조건을 붙인다. 각 후보를 가장 비싼 모델로 반복할 필요는 없지만 제약 경계 및 최종 채택 후보는 더 높은 충실도 혹은 독립 측정에서 재검사한다. 실험 없이 비용 절감률을 추정할 수 없음(not found). 근거: https://doi.org/10.1007/s00186-021-00765-7 .

## 7. 의료 공학: 3D 형상에서 0D/1D 자동 생성, 국소 CFD 결합

### 7.1 SimVascular의 72개 모델 벤치마크

Pfaller, M. R., Pham, J., Verma, A., Pegolotti, L., Wilson, N. M., Parker, D. W., Yang, W., Marsden, A. L. (2022), “Automated generation of 0D and 1D reduced-order models of patient-specific blood flow,” International Journal for Numerical Methods in Biomedical Engineering 38(10), e3639. https://doi.org/10.1002/cnm.3639 ; 공개 원문 https://arxiv.org/abs/2111.04878 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9561079/ . 저자들은 3D 환자별 기하로부터 중심선, 혈관 접합부, 협착을 추출하고 CFD의 사전 계산값 없이 0D/1D 모델을 생성하는 SimVascular 구현을 제공했다. 공개된 72개 다양한 혈관 모델의 말단 유량·압력에서 3D 강체벽 CFD 대비 일반적인 평균 상대 근사오차는 1~10%, 0D 모델 시간은 대략 1D의 1/3이었다. 이것은 3D 계산과의 비교이지 환자 측정과의 직접 독립 실험 검증은 아니다. 코드: https://github.com/SimVascular/svZeroDSolver ; https://simvascular.github.io/docsROMSimulation.html .

| 이전 가능한 기능 | 이전하면 안 되는 것 |
|---|---|
| 중심선 그래프와 접합/축소 영역의 자동 분류, 토폴로지의 구조적 검증 | 혈관의 탄성벽/생리 경계 조건을 공장 강체 배관에 동일 사용 |
| 한 입력 형상에서 여러 차원의 계산 모델을 생성 | 혈관의 1~10% 오차를 공장 배관 허용오차로 채택 |
| 공개 형상 집합과 말단별 QoI 비교, 자동화 도구 제공 | 단순 ROM으로 국소 벽 전단·와류장·국소 물질전달을 검증했다고 간주 |

출처: https://doi.org/10.1002/cnm.3639 ; https://arxiv.org/abs/2111.04878 . 우리 엔진은 CAD에서 중심선과 통로 단면이 추출되면 모든 face role을 자동 확정하지 말고, feature 분류 근거와 애매한 접합부 목록을 남겨야 한다. 축소 모델의 그래프 생성 성공과 그 모델의 물리 정확도는 다른 시험으로 기록한다.

### 7.2 2025년 연구: CFD를 매 시간스텝 호출하지 않아도 되는 경우

Hilhorst, P. L. J., Vermeer, A. J. E., Zając, K., van 't Veer, M., Rezaeimoghaddam, M., van de Vosse, F. N., Huberts, W. (2025), “A Comparison of Coupling Strategies for 1D–3D Simulations of Coronary Hemodynamics,” International Journal for Numerical Methods in Biomedical Engineering 41(12), e70126. https://doi.org/10.1002/cnm.70126 ; https://pubmed.ncbi.nlm.nih.gov/41369131/ . 세 형상(대칭, 편심, 불규칙)과 50%, 70%, 80% 협착 심각도 조건에서 1D 동적 계산과 3D 국소 모델을 결합하였다. 평균 유량에 대한 정상 CFD, 매 시간스텝의 과도 결합, 심장 주기마다의 결합을 비교했다. FFR이라는 압력비 목적량에서는 세 접근이 유사했고 정상 3D가 가장 효율적이었다. 불규칙 형상은 단순 lumped 협착 모델과 손실 결과가 달랐다. 원시 데이터는 저자 요청 방식으로 공개 대용량 파일의 즉시 접근은 not found. 제조 배관에서의 속도 배수도 not found.

이 연구의 모델 연결은 1D 유량을 3D의 경계로 주고 CFD의 구간 손실에서 연장관 손실을 빼서 1D 저항에 반영하는 방식이다. https://onlinelibrary.wiley.com/doi/full/10.1002/cnm.70126 . 우리 엔진의 유사한 반복은

$$
\dot m^{(j+1)}=\operatorname{Solve1D}(\mathcal K^{(j)},u),\qquad
\mathcal K^{(j+1)}=\operatorname{MapCFD}(\dot m^{(j+1)},T,X,\text{CAD cluster})
$$

로 나타낼 수 있다. $\mathcal K$는 같은 포트 경계 및 기준 동압에 정의한 손실 map, 반복 $j$는 실제 물리 시간이 아님. 실제 온도/수분 변화가 느리고 국소 흐름이 정상 map으로 대표되는지는 검증으로 판단한다. 명시 결합이 발산하거나 순서 의존성이 나타나면 under-relaxation, 동시 반복 또는 더 높은 충실도의 컴포넌트가 후보가 된다. 위 식은 구현 제안이지 논문의 수치 절차를 그대로 재현한 것이 아니다.

## 8. 물리 제약 기계학습: 계산 가속과 물리 보증을 분리하는 2024~2026년 연구

Truong, H., Tello, A., Lazovik, A., Degeler, V. (2024), “Graph Neural Networks for Pressure Estimation in Water Distribution Systems,” Water Resources Research 60, e2023WR036741. https://doi.org/10.1029/2023WR036741 . 무작위 센서 배치 학습과 실제 시간 패턴/노이즈를 모사한 시험 프로토콜을 사용한 GAT+residual 연결 모델은 여러 상수도 벤치마크에서 이전 연구 대비 절대 오차를 평균 약 40% 줄였다고 보고한다. 이것은 상대 개선율이지 절대 압력 오차 40%가 아니다. 제조 환경의 새로운 유동 토폴로지에서의 일반화 근거: not found.

Zhang, Z., Tian, W., Lu, C., Liao, Z., Yuan, Z. (2024), “Graph neural network-based surrogate modelling for real-time hydraulic prediction of urban drainage networks,” Water Research 263, 122142. https://doi.org/10.1016/j.watres.2024.122142 . 우수 배수망의 상태 및 제어·경계조건을 포함한 GNN에 유량수지 및 침수 조건을 제한하는 구조를 추가했다. 여기서 배수 개수로 물리 자체는 공장 배관에 부적절하지만, 예측에 물리 제약을 적용하는 구조는 적절하다.

Jiang, D., Garcke, J., Akca, O., Hollnagel, J., Klaassen, B., Anvari, M., Müller-Kirchenbauer, J. (2026), “Accelerating gas-network feasibility screening with a physics-informed graph neural network surrogate,” 2026-07-15 공개 preprint arXiv:2607.13610, https://arxiv.org/abs/2607.13610 . 발행사 페이지는 Energy and AI 26, 100876, 2026년 12월호로 표시(조사일보다 미래의 호수이므로 공개된 7월 원문을 근거로 함), https://doi.org/10.1016/j.egyai.2026.100876 . 582 노드의 GasLib-582, 5,000 학습 시나리오에서 보고한 압력 MAE 1.05 bar, 실현 압력 범위 대비 1.3%, 유량 R²=0.972; 질량수지 잔차 약 10⁻⁵~10⁻⁴ Nm³/s, 가장 큰 시험망 추론 40 ms 미만. 데이터의 강한 국소 수요 집중 등 한계 근처 조건은 정밀 해법 재확인을 요구했다. Nm³는 표준 상태 체적이므로 공장 실제 m³/s와 직접 비교하지 않는다. 공개 재현 자료 링크(실행 확인하지 않음): https://doi.org/10.5281/zenodo.20075820 ; https://github.com/cceekkigg/PIGNN-Gas-Surrogate .

### 8.1 보존 투영과 물리 잔차에 의한 수락

위 연구의 projection 관점을 단순 선형 질량수지에 전이하면, 예측 유량 $\tilde m$을 다음과 같이 보정할 수 있다(본 보고서의 유도).

$$
m^*=\arg\min_{Bm=s}\tfrac12(m-\tilde m)^\mathsf T W_m(m-\tilde m)
$$
$$
m^*=\tilde m-W_m^{-1}B^\mathsf T(BW_m^{-1}B^\mathsf T)^+(B\tilde m-s).
$$

$W_m$ 양의 정부호 가중치(단위를 통일할 경우 역유량분산), $+$ Moore–Penrose 역행렬, $B$ incidence. $s$가 정합하고 경계 제약이 충족될 경우 질량수지를 만족한다. 이것만으로 에너지·압력·tee 수동성은 보장되지 않는다. 고정압 경계와 유량 부등식 제약이 있다면 식을 확장해야 한다. 압력 재구성과 실제 국소 잔차를 별도 검사한다.

$$
r_p=B^\mathsf T p^*-F(m^*,T,X,u).
$$

$r_p$ Pa. 이 잔차가 큰 경우 수치해를 얻기 위한 초기 추정으로만 쓰고 최종 승인하지 않는다. 학습 모델은 현 시점에서 공장 독립 실험 자료가 부족한 상황이므로 반드시 물리 기준 해법과 비교한다. 센서 노이즈 및 train/test 분리는 형상군 단위로 하고 비평면 각도, 미관측 간격, 서로 다른 분기 수, 역류를 holdout한다. 학습된 대리모델의 uncertainty가 정확한지는 별도 검증해야 한다. 근거: https://doi.org/10.1029/2023WR036741 ; https://arxiv.org/abs/2607.13610 .

## 9. 1D를 넘어가는 기준: QoI별 오차 예산, 모델 승격, 독립 실험

1D/3D의 구분은 회전각 그 자체가 아니다. 3차원 배관의 상호작용으로 프로파일 왜곡이 생기고 국소 유동장까지 필요한 경우가 문제다. Petersen의 U/S/비평면 비교, SimVascular의 국소 혈류장 한계, Hilhorst의 불규칙 형상 사례는 세 분야에서 일치하는 교훈이다. https://doi.org/10.1615/InterJFluidMechRes.2018019615 ; https://arxiv.org/abs/2111.04878 ; https://doi.org/10.1002/cnm.70126 .

모델 승격 기준은 아래와 같이 제안한다.

| 레벨 | 모델 | 승격 조건 | 결과 |
|---|---|---|---|
| L0 | 독립 fitting + 직관 정상 | 출처 도메인 밖 또는 서로 간섭하는 피팅의 검증 부족 | 기존 기준 모델; 자동 합격 금지 |
| L1 | 피팅 cluster map, 다중 포트 | 입구 프로파일 또는 국소 열질량전달의 영향이 출력 허용차를 넘을 가능성 | 정상 bulk 응답 |
| L2 | 동적 1D/유한체적, 열·수분 저장 | 시간 변화로 준정상 가정 실패 | 수송 지연, 압력/유량/온도 상태 |
| L3 | 국소 3D CFD의 offline map/ROM 또는 필요시 online coupling | 검증 도메인 밖, 박리/혼합/벽 전달 등 1D 부족 | 국소장 또는 새로운 closure |
| L4 | 문제 전체 3D 혹은 별도 multiphysics | 국소 영역 분해 불가, 다상/복합 유동 또는 측정에 의한 모델 부적합 | 계산 비용과 검증 요구 증가 |

순차로 모든 레벨을 실행할 필요는 없다. 예를 들어 정상 유동의 국소 박리는 L0에서 L3로 직접 승격하고, 느린 건조와 빠른 압력응답은 L1+L2의 결합으로 처리할 수 있다. 표는 프로젝트 설계안이며 표준화된 산업 등급은 아니다. 근거: https://doi.org/10.1007/s00186-021-00765-7 ; https://doi.org/10.1002/cnm.70126 .

### 9.1 선택적인 국소장 특징과 ROM

CFD의 단면 속도에 대해 진단값을 정의한다(보고서 제안):

$$
I_{\rm sec}=\frac{\sqrt{A^{-1}\int_A|\mathbf u_\perp|^2\,dA}}{|V_{\rm bulk}|},
\qquad
I_{\rm ax}=\frac{\sqrt{A^{-1}\int_A(u_z-V_{\rm bulk})^2\,dA}}{|V_{\rm bulk}|}.
$$

$\mathbf u_\perp$ 단면 내 횡방향 속도(m/s), $u_z$ 축방향 속도(m/s), $V_{\rm bulk}$ 면적 평균 축속도(m/s), $A$ m², 지표는 무차원. 영 평균에서는 미정이며 절대 속도 기준으로 대체한다. 회전 유동의 signed swirl 수가 필요한 경우 별도 각운동량 지표를 사용한다. 이 두 지표의 수용 한계(예: 특정 0.1 또는 몇 D)는 not found; 전산/실험에서 목표 출력의 변화와 연결해 교정한다. Petersen은 단면 왜곡을 무차원량으로 분석하였으나 본 식은 논문의 정확한 지표 복제가 아니다. https://doi.org/10.1615/InterJFluidMechRes.2018019615 .

ROM의 수학적 일반 형태는 $\mathbf u(\mathbf x,t)\approx\bar{\mathbf u}(\mathbf x)+\sum_{i=1}^r a_i(t)\boldsymbol\phi_i(\mathbf x)$이다. $r$ 축약 차수, $\boldsymbol\phi_i$ 기저, $a_i$ 계수이며 단위 분담은 정규화에 따른다. 압력과 온도도 대응 기저를 쓸 수 있으나 필드 재구성 자체가 질량보존, 수동성, 예측 안정성을 자동 보장하지 않는다. 기존 보고서의 POD/Galerkin 등 일반론을 확장하여, 본 프로젝트의 첫 선택은 72개 사례가 있는 의료 분야처럼 geometry-to-network 및 bulk closure의 benchmark를 먼저 확장하는 것이다. 국소 wall flux가 실제 의사결정을 바꾸는 경우에만 필드 ROM을 도입한다. 근거: https://arxiv.org/abs/2111.04878 ; https://doi.org/10.1002/cnm.70126 . 임의 3D 공장 배관의 swirl propagation ROM의 범용 훈련 데이터/감쇠상수: not found.

### 9.2 검증과 불확실성: ASME V&V 및 최근 표준

ASME V&V 20-2009 (R2021), Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer는 지정된 validation point에서 변수별 비교 정확성을 평가하는 방법을 다룬다. 시험하지 않은 도메인의 보간·외삽 정확도까지 자동 보장하지 않는다. ASME VVUQ 20.1-2024 Multivariate Metric for Validation도 별도로 존재한다. 출처: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty . 20.1의 상세 유료 표준 내용 및 적용 수식은 not found.

동일 QoI에서 $E=S-D$이며 독립 불확실성 성분을 같은 커버리지 또는 표준불확도 기준으로 통일했다면

$$
u_{\rm val}=\sqrt{u_D^2+u_{\rm num}^2+u_{\rm inp}^2}
$$

로 비교 불확실성을 합성할 수 있다. 상관이 있으면 공분산 항을 추가한다. $D$ 측정, $S$ 시뮬레이션, $u_D$ 측정, $u_{\rm num}$ 수치 및 $u_{\rm inp}$ 입력 불확실성으로 동일 QoI 단위(Pa, kg/s, K 등). 이것은 독립 불확실성 합성의 예이며 ASME 원문에 대한 완전한 표준 구현이 아니다. 불확도 비교의 근거: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; 적용 연구 https://doi.org/10.1080/14685248.2024.2360195 . 불확도가 크다는 이유로 부정확한 모델에 합격을 주는 방식이 아니다.

실험 전 정한 목적별 허용오차 $\tau_y$에 대해 보수적 프로젝트 수용 규칙 후보를 다음과 같이 제안한다.

$$
|E|+k u_{\rm val}\le\tau_y \Rightarrow \text{accept within tested condition};
\quad
|E|-k u_{\rm val}>\tau_y \Rightarrow \text{reject};
$$

나머지는 불확실/inconclusive. $k$는 사전에 정의한 커버리지 계수이며 실제 분포와 요구 신뢰도에 맞춰 정한다. 여러 변수의 동시 판정에서는 상관·다중비교를 별도로 고려한다. 이는 자체적인 conservative gate 제안이며 ASME 표준의 의무 조항이라고 주장하지 않는다. 제조 배관 압력/제품수분의 사전 허용오차 수치: not found. 따라서 현재 내부의 정확도 성숙도 점수나 기존 데이터셋 크기를 근거로 물리 정확도 합격 선언을 하지 않는다.

## 10. 구현용 검증 계약 — 기존 엔진을 어떻게 변경할 것인가

다음은 앞선 분야별 연구를 합성한 설계안이며, 신규 실험 성과가 아니다.

### 10.1 CAD -> 그래프 -> 물리 closure의 계약

| 객체 | 필수 메타데이터/단위 |
|---|---|
| FluidPort | 3D 위치(m), 방향 단위벡터, 단면 A(m²), 기준 압력 단위 Pa, 질량유량 kg/s, 온도 K, 물질 분율과 엔탈피 기준 |
| Straight | 길이 m, 단면/내경 m, 거칠기 m, 고도 프로파일, 벽 열 포트, friction convention |
| Bend | 중심선 곡률 m, 각도 rad, 실제 제작형태(매끈한 굴곡/용접 segment/가이드 베인), 원천 CAD face/edge 식별자 |
| FittingCluster | fitting 순서, 간격 m 및 datum, plane/tangent 방향, 입구 발달 조건, 손실 포함 범위, 기준 포트, 맵 출처 |
| Junction | 포트별 면적, 실제 각도, 공통/직진/측면 정의, 가능한 유동 부호 패턴, 혼합 및 손실 모델 |
| ClosureEvidence | 출처 URL/연도/판/장/식·표, 방법(실험/CFD/2차 구현), 적용 형상과 유체, Re/각도/곡률/간격/유량비/상태 영역, 검증 QoI와 오차, 불확도, 사용권/버전 |
| Result | 수렴 잔차, 물리적 passivity(해당 단상 수동 부품), 사용한 모델과 validity 상태, 경계조건, 오차 예산, 검증 또는 외삽 여부 |
| Snapshot | 열·수분 및 동적 유체 상태, 제어기 내부 상태, 경계 시계열, 난류/ROM memory가 물리 상태라면 그것도 포함; algebraic 해는 재계산 및 warm start 가능 여부 구분 |

근거 URL: CAD 자동 생성 https://doi.org/10.1002/cnm.3639 ; NIST 계측 https://doi.org/10.6028/NIST.TN.2294 ; 다중 포트 https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 ; 스트림 https://specification.modelica.org/master/stream-connectors.html ; 부품 예시 https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss.html .

세 개 이상의 굴곡이 근접한 경우에 pair correction을 차례로 적용하는 방식은 비가산적 기억 효과를 중복 적용할 수 있다. 그러므로 그래프에서 상호 영향이 의심되는 피팅을 한 cluster로 묶고 도메인 내 map이 없는 경우 미확인 표시한다. 보편적인 cluster 분리 거리: not found. 불명확한 CAD role은 임의 확정 대신 검증되지 않은 상태로 남긴다.

### 10.2 공개 근거와 자체 측정의 검증 매트릭스

아래 숫자 중 논문 시험값(출처 표시) 이외의 조건은 **제안 시험 설계값**이고 제조 엔진의 보증 범위가 아니다. 논문 원자료를 얻지 못한 경우에는 원문 그래프에 대한 사용 가능한 원천 자료인지 확인하고 측정값을 추정하지 않는다.

| 시험 | 조건/스윕 | 관찰값 및 성공 조건 | 근거 |
|---|---|---|---|
| V0 직관 | NIST ID 20.11 mm 물 직관 조건 재현 또는 자체 동일 유체 직관 | Darcy 마찰계수, 계측 불확도, grid/time convergence | https://doi.org/10.6028/NIST.TN.2294 |
| V1 단일 부품 | NTS 3/4 물의 Re 약 10⁴~10⁵ 참고; 우리 공기 장치 별도 | K(Re), 압력 tap 및 정압/총압 구분 | https://doi.org/10.6028/NIST.TN.2342 |
| V2 복합 굴곡 | U/S/비평면, 직관 간격 0,1,3,5,10,20,50,100D(제안 DOE), 세 Re는 Petersen의 10⁴, 5×10⁴, 2×10⁵ 참고, 추가 각도/곡률 및 역방향 홀드아웃 | cluster K, 독립합 오차, 비단조 구간, 입구·출구 단면 상태. RP-1682와 거리 정의를 구분 | https://doi.org/10.1615/InterJFluidMechRes.2018019615 ; https://doi.org/10.1080/23744731.2016.1268904 |
| V3 티 | dividing/combining, 0~1 분기비, 포트 역할 전환, 다양한 단면비; 출처 도메인에 한해 시험 | 각 포트 정압·총압·유량, 전체 passivity, 보존 및 방향 전환의 연속성 | https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 ; https://doi.org/10.1016/j.euromechflu.2022.03.004 |
| V4 분배관 | 동종/상이한 제품 부하, 불균일한 헤더, 팬 곡선 변경 | 모든 분기유량, 전체 Δp, CV 및 최대 편차 | https://doi.org/10.1093/ijlct/ctac018 ; https://doi.org/10.1016/j.icheatmasstransfer.2026.111986 |
| V5 물성·결합 | 건조/고습/가열의 승인 도메인; 질량·체적 고정 모드를 분리 | ρ, μ, k, cp, Dwa, Re, h, km 및 최종 제품 T·W 차이 | https://doi.org/10.1080/23744731.2021.1877519 ; https://coolprop.org/fluid_properties/HumidAir.html |
| V6 과도 및 재시작 | 공급/팬 step·ramp 및 0 통과, snapshot 후 동일 경계 재생 | 시간 응답, 수치 잔차, 보존, 이벤트 시점, 동일 history의 재현 | https://doi.org/10.1007/s00186-021-00765-7 ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html |
| V7 형상 일반화 | 중심선/접합 검출, 완전히 분리한 신규 CAD 군 | topology와 모델 정확도의 별도 합격; CFD·실측 각각 구분 | https://doi.org/10.1002/cnm.3639 |
| V8 상태 추정 | 압력/온도/습도/일부 분기 센서의 calibration & holdout | 센서 bias, identifiability, 가려 둔 위치/시간의 예측 정확도 | https://doi.org/10.1016/j.watres.2024.122201 |

네트워크의 수치 gate는 최대 질량 잔차(Pa가 아닌 kg/s), 최대 압력방정식 잔차(Pa), 물 종 잔차(kg/s), 에너지 잔차(W)를 각각 스케일링한 값으로 기록한다. 전체 체적을 포함하는 동적 수지는 시간 적분한 저장량 차를 포함한다. 절대/상대 수치 tolerance의 구체값은 물리적 허용차가 정해진 다음 배정한다. 문헌에서 본 엔진과 동일한 tolerance: not found.

### 10.3 상태와 판정의 분리

추천 상태는 다음과 같다: VERIFIED_NUMERICAL(수치·보존 시험), COMPARED_CFD(정의한 CFD와 비교), CALIBRATED(측정에 맞춤), VALIDATED_EXPERIMENT(독립 실험과 사전 수락 계약 통과), OUT_OF_DOMAIN, INCONCLUSIVE. 각 상태는 물리 모델/형상/운전조건/QoI별 기록이지 모델 전체의 단일 라벨이 아니다. 기존 65/100은 개발 성숙도이고 위 독립 정확도와 분리해야 한다. 이 분류는 프로젝트 제안, 근거는 ASME V&V 20의 지정된 변수/검증점과 불확도 개념이다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer .

### 10.4 후보 탐색에서의 최종 판정

아직 계수 데이터가 제한된 단계이므로 전부를 대규모 GNN으로 학습하거나 고정 규칙으로 3D 전체를 CFD 계산하는 방식은 후순위다. 먼저 CAD 그래프 및 mass/energy closure를 결정론적으로 만들고, 단일→쌍→분기→전체 회로의 독립 실험을 늘린다. 검증 도메인 내에서는 일반 map, 바깥에서는 CFD/ROM을 선택한다. 센서가 붙으면 먼저 국소 계수의 식별을 검증하고 이후 온라인 상태 추정에 사용한다. 후보 경계가 불확실하면 보수적으로 재평가한다. 가스 최적화의 오차 적응법과 2026년 surrogate의 물리 투영·경계 검증은 이 구조의 이웃 분야 근거다. https://doi.org/10.1007/s00186-021-00765-7 ; https://arxiv.org/abs/2607.13610 .

## 11. 조사 한계 및 다음 검증에 필요한 자료

- P02 기존 파일을 읽고 새 출처를 우선하였으나 보존식 및 기존 모델 라이브러리의 참조는 연결을 위해 의도적으로 일부 재사용했다.
- Petersen 등 2018 및 RP-1682의 2017 자료는 최근 2021~2026년 출처가 모든 간격·평면의 문제를 대체하지 않아 포함했다. 2021~2026년의 모든 조합(연속 회전각·다른 R/D·분기 근접)을 포괄하는 공개 실측 범용 보정표는 not found.
- NIST TN 2342의 정확한 회귀식 상수 전체 및 측정불확도 전체 테이블은 PDF 열람 제한으로 not found. 2024 TN 2294는 기관 PDF의 계측 원리와 도표를 확인했다. 일부 발행사의 전체 본문 접근이 실패하여 해당 경우 연구기관/출판사 초록, 접근 가능한 표 및 공개 원문을 근거로 범위를 제한했다.
- Idelchik/Miller/Rennels/Crane/DFDB의 유료 원문 표를 독립적으로 완전히 재검증하지 못했다. 기존 보고서에 없는 원자료, 정확한 Re/spacing datum 등은 위에 not found로 표시했다. 구독 또는 원저자 자료가 필요하다.
- 혈관 72개와 CFD 결과는 공장 배관 독립 실험이 아니다. EKF, GNN, pandapipes, TRANSFORM, CoolProp 및 SimVascular를 우리 코드에서 실행하지 않았다. 시뮬레이션 실행 결과나 속도 개선치를 주장하지 않는다.
- 공통 엔진에 대한 상관식 선택, 검증 계약, 실험 tolerances는 별도 결정이 필요하다. 위에서 제시한 파라미터 스윕과 수학적 구조는 연구 제안으로, 사용자 승인 또는 실제 측정으로 확정된 값이 아니다.

## 12. 이번 시각이 우리 사례에서 바꾸는 것 — 최종 권고와 출처

| 권고 | 뒷받침하는 출처 URL |
|---|---|
| 독립 fitting 오차와 cluster 간섭 오차를 분리하고, U/S/비평면 별 비단조 맵과 거리 기준을 저장 | https://doi.org/10.1615/InterJFluidMechRes.2018019615 ; https://doi.org/10.1080/23744731.2016.1268904 |
| 단일 피팅과 직관부터 실제 계측; 다중 압력탭 회귀 및 불확도 기록 | https://doi.org/10.6028/NIST.TN.2294 ; https://doi.org/10.6028/NIST.TN.2342 |
| 층류용 별도 closure, tee의 음수 경로 계수 허용 및 전체 포트 수동성 검증 | https://doi.org/10.1016/j.euromechflu.2022.03.004 ; https://doi.org/10.1016/j.ijheatfluidflow.2015.06.004 |
| 실제 팬-부하 교점 및 모든 분기 유량을 풀고 균일도와 압력손실을 별도 평가 | https://usepa.github.io/WNTR/hydraulics.html ; https://doi.org/10.1093/ijlct/ctac018 ; https://doi.org/10.1016/j.icheatmasstransfer.2026.111986 |
| 수치 solver와 부품 metadata를 분리하고 영유량·역류·다중 포트 전환 시험 | https://doi.org/10.3390/su12239899 ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_FixedResistances.html ; https://build.openmodelica.org/Documentation/TRANSFORM.Fluid.FittingsAndResistances.TeeJunctionVolumeLoss.html |
| 습공기 물성 adapter에 단위·질량 기준·상태 범위를 명시하고 상수 물성의 최종 출력 감도 검증 | https://doi.org/10.1080/23744731.2021.1877519 ; https://coolprop.org/fluid_properties/HumidAir.html |
| 시간 변화 공급에서 계층형 모델 승격과 오차 제어, 물리 제약 후보 재평가 | https://doi.org/10.1007/s00186-021-00765-7 |
| 3D 기하에서 0D/1D를 자동 생성하고 별도 형상 홀드아웃 및 필요 영역만 CFD 결합 | https://doi.org/10.1002/cnm.3639 ; https://doi.org/10.1002/cnm.70126 |
| 압력/유량 등의 실측 피드백은 식별성 및 홀드아웃을 갖춘 상태 추정으로 확장; GNN은 후보 필터/초기화로 제한 | https://doi.org/10.1016/j.watres.2024.122201 ; https://doi.org/10.1029/2023WR036741 ; https://arxiv.org/abs/2607.13610 |
| 허용오차를 실험 전에 확정하고 물리 정확도 승인과 소프트웨어 개발 성숙도를 분리 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty |
