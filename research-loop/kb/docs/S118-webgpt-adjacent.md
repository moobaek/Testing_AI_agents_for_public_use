---
id: S118-webgpt-adjacent
question_id: S118
domain: semiconductor-processes
source: webgpt-adjacent
title: 웨이퍼 면내 계측의 표본 위치와 결함 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_METROLOGY 행의 공정 모델·실측 연결 한계
---
# S118 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S118 보완 연구 — 공간 표본에서 복원한 웨이퍼 맵을 어디까지 믿을 수 있는가: 이웃 분야와 2021–2026년 동향

- 조사 기준일: 2026-11-29.
- 관점: 환경·토양 지도 통계, 제어·축소차수 관측, 운영연구·계측 자원 배분, 항공우주 비파괴검사(NDE), 통계적 학습 및 표면공학.
- 선행 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S118/webgpt.md (master에서 GitHub 플러그인으로 원문과 출처 목록 확인, blob 74e4a686f41a4dfb46a393d954197663bf715453). 선행 문서의 방사 회귀, GP/크리깅, GUM, NIST HfO₂ 및 hBN 원자료 후보를 다시 일반적으로 조사하지 않는다. 이 보고서는 그 구조를 개선하거나 검증하는 외부 근거와 신규 자료에 한정한다.
- 방법: Deep Research 미사용. 일반 웹 검색으로 저자 공개본, 발행처 원문/초록, 정부 기관 지침, 데이터 저장소의 파일 목록을 확인했다. 공개 자료가 있더라도 실제 파일을 다운로드하여 적합·채점하지 않은 것은 명시한다.
- 표기: [확립] 명시한 조건에서의 수학적 결과, 실제 연구 결과 또는 해당 기관 지침; [관행/사례] 타 분야 운용 사례; [논쟁/미확립] 타 공정 전이, 일반적 우월성 또는 보증이 입증되지 않은 사항; [제안] TAKT에 대한 설계 및 사전 검증 계약. not found는 이번 조사에서 요구된 증거를 확보하지 못했다는 뜻이다.

## 0. 요약 및 판정

**기존 축약 모델은 유지하되, 표본 선택·품질 판정·독립 감사의 세 가지 목적을 서로 분리해야 한다.** 방사 성분을 포함한 회귀와 잔차 모델은 연속 품질장을 추정한다. 그러나 표본을 그 모델의 예측력이 큰 곳에 집중시키면, 같은 표본을 사용한 지도 전체의 품질 통계나 모델 정확도 주장은 별개의 문제가 된다. 생태 지도 검증에 대한 Wadoux et al.(2021)의 논점과 공간 균형 확률표본에 대한 Dumelle et al.(2023)이 이 구분을 뒷받침한다. https://doi.org/10.1016/j.ecolmodel.2021.109692 ; https://doi.org/10.18637/jss.v105.i03

[제안] 다음 세 층을 독립적으로 보완한다.

1. **관측과 복원:** 저차 방사/방향 기저 + 독립 dense calibration wafer에서 학습한 저차 잔차 기저(POD/SVD) 또는 기존 GP. 측정잡음과 절단된 모드의 변동을 구분하여 추정한다. 이는 특히 계산량이 작고 반복되는 계측 정책을 비교할 때 유용하다. Yamada et al.(2021), Mechanical Systems and Signal Processing; de Silva et al.(2021), JOSS; Karnik et al.(2025), arXiv 사전 공개본. https://doi.org/10.1016/j.ymssp.2021.107619 ; https://doi.org/10.21105/joss.02828 ; https://arxiv.org/abs/2509.08017
2. **표본과 감사:** 추정용 정보최적 표본 외에 공간적으로 균형 있는 확률표본을 남기고, 고정된 지도에 대해 예측 잔차를 측정하여 전체 영역 평균과 규격 이탈률을 감사한다. 예측 지도를 실제 측정으로 대체하지 않는다. https://doi.org/10.18637/jss.v105.i03 ; https://doi.org/10.1126/science.adi6000
3. **판정:** 평균오차와 위험 구역의 최대 불확도, 국부 결함별 검출 능력(POD: probability of detection), 계측의 공간 분해능을 구분한다. NASA의 2022년 NDE 지침, 2025년 표면형상 다기관 연구, 2026년 지역별 오차분산 제약 연구는 각각 이 구분을 보여준다. https://ntrs.nasa.gov/citations/20220013822 ; https://doi.org/10.1007/s11249-025-02014-y ; https://doi.org/10.1016/j.measurement.2025.120123

최종 판정: **축약 구조 후보 채택 권고 / 정보최적 배치 및 감사 표본 분리 / 물리 계수와 실제 검출곡선 독립 교정 대기 / 외부 실측 held-out 판정 미실행.** 딥러닝이나 diffusion model은 별도 비교 팔이지 기본 엔진을 대체할 근거가 아니다. 2025–2026 유체장 논문에서조차 점별 오차와 물리적 스펙트럼 정확도의 순위가 일치하지 않는다(§6). 웨이퍼 공정별 범용 계수와 모든 요구 조건을 충족하는 신규 dense–sparse 쌍은 not found.

## 1. (a) 문제 경계: 지도 제작, 관측 설계, 품질 감사가 다른 이유

### 1.1 타 분야의 관측 체계에서 가져올 것

| 분야/유사 문제 | 관측량 및 설계 | TAKT로 전이 | 전이할 수 없는 것 |
|---|---|---|---|
| 기상·유체장의 희소 관측 | 시간별 고차원 상태를 소수 센서와 과거 상태의 모드로 추정 | 동일 recipe의 반복적인 공간 패턴, 기저 및 센서 최적화 | 유체 PDE, 시간상수, 해수 온도 계수 자체 | 
| 토양·생태 지도 | 위치별 실측, 공간 균형 확률표본, 지도 정확도 별도 추정 | edge/center/각도 층, 독립 감사, 모집단 분모 | 토양 상관거리·토지 피복을 웨이퍼의 물성으로 전용 |
| 항공우주 NDE | 크기가 알려진 결함의 hit/miss 또는 검출 신호, 운용자·장비 변동 | 결함 크기별 검출확률 및 신뢰하한 | 균열 크기 한계, NASA 허용값을 반도체 품질 규격으로 전용 |
| 마찰·표면공학 | 같은 종류 표면의 서로 다른 해상도/장비 측정 | 신뢰 가능한 공간 대역과 raw coordinate 기록 | 표면 높이를 막 두께·CD로 간주하거나 다른 시편의 픽셀을 동일점 정답으로 사용 |
| 경제·통계 조사 | 예측·보조정보와 소수 실제 관측으로 모집단 통계 추론 | 지도 평균 및 규격 이탈률을 확률표본으로 보정 | 조사 통계를 개별 국부 결함 보증으로 전용 |

근거: 유체/센서 https://doi.org/10.1016/j.ymssp.2021.107619 ; 환경 https://doi.org/10.18637/jss.v105.i03 ; NDE https://ntrs.nasa.gov/citations/20220013822 ; 표면 https://doi.org/10.1007/s11249-025-02014-y ; 예측보조 추론 https://doi.org/10.1126/science.adi6000 . 표의 전이 여부는 본 보고서 판단이다.

[제안/가정] 하나의 wafer_id, layer_id, measurand, 장비 및 recipe의 정적 맵을 대상으로 한다. 예시는 연속 막 두께 [nm], 좌표 [mm]. CD, 저항, 높이, die pass/fail의 단위·관측연산자·손실함수는 개별 adapter로 관리한다. 웨이퍼는 검사 시작 이후 바뀌지 않는다고 가정한다. 장비가 물리 상태를 바꾸거나 시간변화가 큰 경우 적용 범위 밖이다. 상류 공정의 물질 상태를 검사 모델의 추정값으로 바꾸지 않는다.

### 1.2 공간적 표본틀과 실제 관측 분해능

[제안/정의] 선행 보고서의 SEMI M20 좌표, edge mask, 후보점 목록은 그대로 유지한다. 아래는 이웃 분야에서 강조되는 추가 계약이다. Ω는 검사 가능 영역 [mm²의 집합], T={s_1,…,s_N}는 사전 등록한 유한 후보 셀 중심 [mm], a_i는 셀과 Ω의 교차 면적 [mm²], A=Σ_i a_i, w_i=a_i/A. 좌표·notch 방향·spot·실제 stage 위치를 기록한다. 셀 중심을 모두 측정한 것은 실제 연속 면 전체를 관측한 것과 다르다.

| 기록 항목 | 정의·단위 | 목적 |
|---|---|---|
| 후보 간격 Δx,Δy; nearest 거리 d_i=min_{j≠i}‖s_i−s_j‖ | mm, 실제 좌표에서 계산 | 격자 밀도, 중복·군집 탐지 |
| edge exclusion e 및 notch/flat/접근불가 마스크 | mm 및 영역; 유효 반경 R−e | 표본 모집단 동결 |
| 최대 미관측 거리 H=max_{t∈T}min_{s∈S}‖t−s‖ | mm; 유한 격자에서의 fill distance | 빈 영역의 worst case |
| footprint F_i 및 effective lateral resolution l_res | mm²의 영역 및 mm | 픽셀 pitch와 실제 구별 능력 분리 |
| f_site=|S_valid|/N; f_area=area(Ω∩∪F_i)/A | 무차원, 각각 후보 수와 면적 분모 | 지도 렌더링률과 구별 |
| f_audit=|A_sample|/|T_audit| | 무차원, 독립 감사 모집단 기준 | 감사의 검사 비율 |
| π_i=Pr(i∈A_sample), π_ij=Pr(i,j∈A_sample) | 무차원, 사전 확률 설계에 의한 포함확률 | 추정·분산 계산; 단순 관측률과 다름 |
| 측정 σ_r, reload/day/tool 효과, calibrator ID | nm, nm², 식별자 | 추정 오차와 장비 오차 구분 |
| acquisition time t_i, scan order, offset/drift | s, 순번, nm | 실제 입력 history 및 이산시간 replay |

단위·분모는 본 보고서 정의. 관련 사례: SEMI M20 https://store-us.semi.org/products/m02000-semi-m20-practice-for-establishing-a-wafer-coordinate-system (선행 인용 유지); GRTS 층화/최소거리/포함확률 https://doi.org/10.18637/jss.v105.i03 ; 해상도 한계와 측정 데이터 대역 https://doi.org/10.1007/s11249-025-02014-y .

Pradhan et al.(2025), Tribology Letters 73:110, §4.5 및 Fig.6은 광학·접촉 계측 결과를 공간 길이 척도별로 비교했다. 픽셀 간격이 작더라도 물리적으로 분해되지 않은 구조는 신뢰할 수 없다는 실측 사례다. 특히 광학 계열에 연구 자체의 보수적인 2 µm lateral cutoff를 적용했다. 이는 그 연구의 선택이며 wafer reflectometer나 CD-SEM의 고정값이 아니다. https://doi.org/10.1007/s11249-025-02014-y

[제안] raw array에 valid_resolution 및 measurement_support를 추가한다. 고해상도 예측 격자를 출력해도 실제 광학 계측의 공간 대역은 증가하지 않는다. 계측값이 복합적인 광학 역산이면 footprint의 단순 면적평균이 유효한지도 따로 시험한다.

### 1.3 계측 불확도: 독립 교정 실험의 실제 참고 사례

Stocker, Renegar, Soons, Griesmann, Young, Stoudt(2024), NIST SP 260-249, §5, Table 2는 표면높이 측정의 반복성과 교정 불확도를 구별한다. 7일 GR&R로 통계적 변동을 추정하고, 각 표준 시편 단계의 10회 반복 평균을 인증값 산정에 사용한다. https://doi.org/10.6028/NIST.SP.260-249 ; 원문 https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-249.pdf (인쇄면 7–10).

| 명목 step 높이 [µm] | GR&R 표준편차 [nm] | 합성 표준불확도 [nm] | 확대불확도 k=2 [nm] |
|---:|---:|---:|---:|
| 10 | 3.1 | 4.2 | 8.4 |
| 50 | 12.9 | 19 | 38 |
| 100 | 15.3 | 31 | 62 |

출처: 동일 NIST Table 2. 이 값은 간섭 현미경에 의한 해당 SRM 교정에 한정된다. nm 막 두께 및 CD에 대한 불확도 사양이 아니다. 참고할 점은 독립 반복/재현성 시험과 인증값을 구하는 반복 측정을 별개로 관리한 방법이다.

[제안] reference wafer의 동일 위치 반복 측정 y_ij [nm]에서

$$
s_{r,i}^2={1\over m_i-1}\sum_{j=1}^{m_i}(y_{ij}-\bar y_i)^2,\qquad
s_r^2={\sum_i(m_i-1)s_{r,i}^2\over\sum_i(m_i-1)}.
$$

m_i는 i 위치 반복수, 최소 2. 독립 반복이 아닌 공통 교정편차는 평균으로 사라지지 않는다. 동일 tool의 여러 지점에서 공통 오차가 b [nm], 독립 읽기 잡음이 ε_i [nm]이면 R_meas=σ_b²11ᵀ+diag(σ_i²) [nm²]로 기록한다. 분산성분은 tool/day/reload를 바꾸는 독립 시험에서 얻고, 최적 표본을 선택하려고 검증 wafer의 잔차를 훔쳐 쓰지 않는다. GUM의 일반 원칙 https://doi.org/10.59161/JCGM100-2008E ; 위 NIST 교정 사례. 공정별 측정 covariance의 실제 수치: not found.

## 2. (b) 제어공학의 축소차수 관측 모델: 방사 편향과 국부 결함을 수식으로 분리

### 2.1 POD/SVD 기반 소형 선형 역문제

de Silva, Manohar, Clark, Brunton B.W., Kutz, Brunton S.L.(2021), Journal of Open Source Software 6(58), 2828의 PySensors는 데이터 기반 희소 센서 배치를 구현했다. Karnik, Bhangale, Abdo, Klishin, Cogliati, Brunton B.W., Kutz, Brunton S.L., Manohar(2025)의 PySensors 2.0 사전 공개본 §3.3–3.4는 공간 제약, 사용자 기저, regularized least squares와 잡음 불확도를 추가하는 접근을 보고한다. https://doi.org/10.21105/joss.02828 ; https://arxiv.org/abs/2509.08017 ; 구현 https://github.com/dynamicslab/pysensors . 2.0 사전 공개본의 peer-review 완료 여부는 이번 조사에서 not found.

[제안/수식] 선행 모델의 방사 기저를 그대로 두고, GP 잔차와 비교 가능한 유한 모드 잔차를 추가한다. h∈R^N [nm]은 실제 유한 공간장; D=Φβ+Ψz라는 저차 예측을 정의한다.

$$
h=m+Bq+d+g_{\perp},\qquad B=[\Phi\ \Psi_r],\qquad
\Phi_i=[1,\rho_i^2,x_i/a,y_i/a].
$$

- m∈R^N [nm]: 독립 교정 wafers에서 고정한 기준 맵(없으면 0으로 설정).
- ρ_i=‖s_i‖/a, a=R−e [mm], Φ와 Ψ_r 무차원 기저; Ψ_r는 중심화/방사 제거된 residual map을 SVD한 처음 r개 모드. 교정 시에는 면적 가중 또는 동일 면적 격자의 내적을 명시한다. 중복 rank를 제거한다.
- q=[β;z]∈R^p [nm]: p개 모드 계수. d [nm]: 국부 이상장; g_perp [nm]: 모형 절단으로 누락된 정상 변동. 기저 고유값·계수는 물성 상수가 아님.
- S 또는 H_S∈R^{n×N}: 후보 중 실제 n개 site의 추출 또는 선형 footprint 평균, 각 행 합 1. C=H_SB [무차원].
- y∈R^n [nm], b [nm] 교정 편차; ε∈R^n [nm] 측정 잡음. 관측은 y=H_Sh+b+ε.

q~N(q₀,P₀)이고 독립 정규 잔차가 있는 선형 관측 모델의 MAP/조건부 평균:

$$
P_S=(P_0^{-1}+C^TR^{-1}C)^{-1},\quad
\hat q=q_0+P_SC^TR^{-1}(y-H_Sm-b-Cq_0),\quad
\hat h=m+B\hat q.
$$

P₀,P_S [nm²], R [nm²]는 관측 오차 공분산. R=R_meas+R_trunc,S로 놓을 수 있는 것은 독립성 및 해당 공분산 추정이 정당화될 때만이다. 같은 절단 잔차가 target에도 존재하면 target–관측 간 교차공분산을 포함해 예측해야 한다. B P_S Bᵀ는 계수 부분의 분산일 뿐 총 예측오차가 아니며, 실제 장비 잡음, 절단 bias, 미관측 결함을 합친 보증도 아니다. 모델 오차를 계측 반복성과 섞지 않는다.

근거: Yamada, Saito, Nankai, Nonomura, Asai, Tsubakino(2021), Mechanical Systems and Signal Processing 158:107619, 공개 저자본 §2.2 식 (14)–(23), https://doi.org/10.1016/j.ymssp.2021.107619 ; https://arxiv.org/abs/1912.01776 . PySensors 2.0의 식 (6)–(8)은 reconstruction solver 및 잡음 유발 오차 공분산을 다룬다. https://arxiv.org/abs/2509.08017 . 위 수식은 S118의 물리단위에 맞춘 선형-가우시안 모델 표현이다.

정규화 없는 일반 최소제곱에서 rank(C)=p가 필요하다. n<p이면 무한히 많은 해를 구분할 수 없다. 사전분포가 있으면 계산상 역행렬이 생겨도 실제 관측으로 식별된 것은 아니다. 유한 기저일 때 Cholesky를 쓰고, 고정 mask의 gain을 캐시한다. 계산 비용의 일반적 스케일(밀집 행렬, q차원 p, n측정)은 CᵀR⁻¹C 형성 비용 외 p×p 분해 O(p³), 예측 O(Np); R을 매번 밀집 분해하면 O(n³)도 든다. 이는 알고리즘 복잡도 유도이지 장비 실측시간 수치가 아니다.

### 2.2 방사형 drift가 낮은 모드로 누락되면 왜 편향되는가

[확립/수학 유도] 고정 기저와 선형 추정 연산자 K=P_SCᵀR⁻¹ [무차원]를 두면, 정해진 실제 맵에 대한 측정잡음 평균 편향은

$$
E_\epsilon[\hat h-h] =
B(KC-I)(q-q_0)+(BKH_S-I)(d+g_{\perp})
$$

(교정편차 b가 정확히 제거된 경우). 각 항 단위 nm. 첫 항은 prior shrinkage 또는 관측 부족으로 인한 계수 편향, 둘째는 기저 밖 결함/정상잔차의 손실이다. 모델이 실제 radial drift 방향을 포함하지 못하면 그 drift가 둘째 항에 들어간다. 만약 b의 추정이 틀리면 BK(b−b_est) 항을 추가한다. 출발점은 §2.1의 관측 및 선형 해; 참고 https://arxiv.org/abs/1912.01776 .

예시 [제안, 합성 수치]: 오직 ρ=0.8 ring에서 측정하면 Φ의 절편과 ρ² 열이 비례한다. 절편 100 nm, 방사계수 +10 nm인 장과 절편 106.4 nm, 방사계수 0인 장은 그 ring의 관측값 106.4 nm가 동일하다. 그러나 완전 원판 면적 평균은 각각 105 nm와 106.4 nm로 1.4 nm 차이가 난다. 이는 계산 예시이며 실제 장비 정확도나 실측 계수가 아니다. 해결은 중심/중간/외곽에 배치를 분산하여 rank를 확보하는 것이다. 더 큰 신경망이나 더 강한 prior로 식별 불가능성을 제거할 수 없다.

[확립/유도] full-column rank인 whitened matrix C_w=R^{-1/2}C에 대한 무정규 GLS 추정에서 관측오차의 노름에 의한 계수 오차 상계는 ‖δq‖₂≤‖R^{-1/2}δy‖₂/σ_min(C_w)이다. C_w의 단위 nm⁻¹, σ_min은 최소 특이값 [nm⁻¹]. rank 부족이면 상계가 무한대다. 조건수와 σ_min은 샘플 설계의 진단량이지만 actual defect miss rate가 아니다. 근거 QR/최소제곱 센서 선택 https://doi.org/10.21105/joss.02828 ; https://doi.org/10.1016/j.ymssp.2021.107619 .

### 2.3 시간과 공간의 분리

[제안] wafer 내부의 순차 site 읽기와 wafer 사이의 recipe drift는 서로 다른 시간 인덱스를 사용한다. 필요할 때만 q_{k+1}=F_kq_k+G_ku_k+η_k를 추가한다. k는 처리 순서 또는 정해진 시간 step, F 무차원, u는 공정 입력의 고유 단위, G [nm/입력단위], η covariance [nm²/step의 증가량]. 측정 y_{k,i}는 그때의 실제 상태와 도착한 결과 timestamp에 연결한다. F,G,Q를 독립 시간계열에서 검증하지 못하면 예측 업데이트를 비활성화한다. 축소차수 관측 및 제어 관련 근거 https://arxiv.org/abs/2003.07924 ; 2026 공개 PVD dataset의 wafer history는 §7 참고. 실제 TAKT 공정별 F,G,Q 또는 Kalman update의 시간상수: not found.

## 3. (a,b,c) 운영연구·실험설계: 정보량이 큰 점과 반드시 보아야 할 점

### 3.1 평균분산 최소화와 지역별 한계의 차이

Yamada et al.(2021)은 correlated noise를 반영한 Bayesian Fisher information determinant를 최적화했다. Saito, Yamada, Kanda, Nakai, Nagata, Nonomura, Asai(2021), Computer Modeling in Engineering & Sciences 129(1), 1–30은 under-/oversampling을 벡터 관측 문제에 확장하여 유동장과 기후장 자료에 적용했다. https://doi.org/10.1016/j.ymssp.2021.107619 ; https://doi.org/10.32604/cmes.2021.016603 .

2026년 Paredes-Ahumada, Ferrer-Cid, Barcelo-Ordinas, Garcia-Vidal, Measurement 264:120123, SP-CREC 연구는 대기오염·해수면 온도 재구성에서 서로 다른 관심 구역에 개별 좌표 오차분산 한계를 설정하는 센서 수·배치 최적화를 보고했다. 발행처 초록과 저자 소속 연구팀 설명 확인, 유료 전문을 확인하지 못했으므로 성능의 수치·세부 알고리즘은 not found. https://doi.org/10.1016/j.measurement.2025.120123 ; https://sans.ac.upc.edu/node/286 .

[제안] 후보 위치 집합 S와 그 방문 순서 o를 결정변수로 한다. V_i(S) [nm²]는 모델이 계산한 해당 지점의 조건부 예측오차 분산 중 교정된 항, V₀>0 [nm²]는 로그를 무차원화하는 기준. 다목적 설계:

$$
D(S)=\log\det(P_0)-\log\det(P_S),\quad
A(S)=\sum_i w_i V_i(S),\quad
E_Z(S)=\max_{i\in Z}V_i(S).
$$

D의 두 로그는 같은 단위/차원의 covariance에 대한 비율의 로그이므로 무차원. A와 E_Z [nm²]. 선형 정규 모델에서 D-optimal은 모드 불확도 부피, A는 면적 가중 평균분산, E_Z는 edge 또는 중요 지역 Z의 worst marginal variance에 대한 서로 다른 목표다. 총 실측 시간:

$$
T(S,o)=t_{\rm load}+t_{\rm unload}+\sum_{i\in o}(t_{{move},i}+t_{{settle},i}+t_{{read},i})+t_{\rm compute}.
$$

단위 s, 각 성분은 장비 timestamp로 측정. t_move는 방문 순서의 함수. 후보 제약은 edge/footprint mask, 최소 이동 거리 또는 장비 접근 조건이다. 장비별 이동 시간 식, throughput 수치: not found.

[제안] 위험을 제약으로 두는 설계 예:

$$
\min_{S,o} T(S,o)
\quad{\rm s.t.}\quad
A(S)\le \tau_{\rm avg}^2,\quad
E_Z(S)\le \tau_Z^2,\quad
H(S)\le H_{\rm contract},\quad
|S\cap Z_j|\ge m_j.
$$

τ [nm], H [mm], m_j는 정수. 영역 Z_j는 center, middle, edge, 또는 독립 공정지식으로 정한 zone이다. 모든 조건은 제품 위험과 independent held-out으로 사전 정하고, 모델의 분산 제약 충족만으로 실제 결함 검출을 보증하지 않는다. infeasible이면 시간/샘플을 늘리거나 INDETERMINATE. 임의 제약을 자동으로 완화하여 합격 처리하지 않는다. 관련 연구 https://doi.org/10.1016/j.measurement.2025.120123 ; https://arxiv.org/abs/2509.08017 .

[논쟁/미확립] greedy의 near-optimality는 목적함수와 제약의 성질에 따라 다르다. Yamada et al.의 관련 2021 저자 공개본에서는 correlated noise의 경우 목적함수가 일반적으로 submodular도 supermodular도 아님을 보인다. 따라서 독립잡음에서의 고전적인 greedy 근사율을 우리 장비에 자동으로 붙이지 않는다. https://arxiv.org/abs/2104.12951 . 작은 후보 집합에서 전수 비교로 greedy gap을 확인하고, 큰 집합은 실측된 동일 비용에서 경험적으로 비교한다.

### 3.2 적응형 측정이 만드는 선택 편향

Zhang, Zhu, Liu, Ma, Yang, Zhou(2023), International Journal of Geographical Information Science 37(2), 476–498은 토양 지도에서 고불확도 영역 감소와 전체 예측 불확도 감소를 결합해 추가 관측을 선택했다. Moradi & Brown(2024), Spatial Statistics 60:100820은 넓게 분포한 초기 표본 이후 고변동 지역 인근을 추가 관측하는 설계를 제안했다(발행처 초록 확인). https://doi.org/10.1080/13658816.2022.2125973 ; https://doi.org/10.1016/j.spasta.2024.100820 .

Gray, Evangelou(2023), JRSS Series C 72(4), 1041–1063의 preferential sampling 문제는 관측 대상의 공간장 자체와 선택 위치가 관계있는 상황을 다룬다. https://doi.org/10.1093/jrsssc/qlad040 . 특정 결함처럼 보이는 점만 추가 검사하면 그 자료의 관측값 분포는 모든 위치의 균일 면적 분포와 같다고 전제할 수 없다. 다음 두 정책을 분리한다.

- S_opt: 낮은 reconstruction variance 또는 높은 이상 의심으로 추가 선택. 예측과 경보용.
- S_audit: map과 site 선택 정책을 고정한 후, 독립 확률 설계에 따라 선택. 모집단 통계와 accuracy 검증용. 모델 학습에 쓰지 않고 결과만 감사한다.

[제안] adaptive site의 위험 개선에 대한 기대값(금액 단위)을 이용할 수도 있다. 현재 data D를 기준으로 L(d,h)가 판정 d∈{release, hold, rework}로 생기는 손실 [비용 단위]이면

$$
{\rm EVSI}(i)=\min_d E[L(d,h)\mid D]
-E_{Y_i\mid D}\left[\min_d E[L(d,h)\mid D,Y_i]\right].
$$

EVSI는 관측 i가 줄이는 기대 손실의 가치이며, 계측비 c_i [비용] 및 해당 장비 지연의 기회비용을 초과할 때 선택하는 후보 기준이다. 정확한 조건부 분포와 동일 손실함수 아래에서는 무정보보다 정보를 무시할 수 있는 의사결정이 더 나쁘지 않다는 최소화의 성질에서 EVSI≥0. 실제 경제 손실계수, 결함 사후확률 및 queue 지연비: not found. 수식은 본 보고서의 의사결정 유도이며 토양 논문에 이 식이 실려 있다는 의미가 아니다. 관련 resource allocation 사례 https://doi.org/10.1080/13658816.2022.2125973 ; https://doi.org/10.1177/0282423X241235270 . 품질 위험 상한을 만족하지 못한 상황을 금액만으로 release하지 않도록 계약한다.

## 4. (b,e) 환경통계와 2023년 prediction-powered inference: 평균을 믿을 근거는 따로 만든다

### 4.1 모델이 틀려도 유한 격자 평균을 감사할 수 있는 조건

Dumelle, Kincaid, Olsen, Weber(2023), Journal of Statistical Software 105(3), 1–29, spsurvey는 일반화 무작위 테셀레이션 층화(GRTS), 서로 다른 포함확률, 최소거리, 교체 사이트를 지원한다. 논문에는 NLA12 환경조사 재현 자료와 코드가 연결되어 있다. https://doi.org/10.18637/jss.v105.i03 ; https://www.jstatsoft.org/article/view/v105i03 .

[확립/수학 유도] T의 모든 셀에 대한 참값 y_i [nm]를 고정된 유한 모집단으로 보고, 독립 audit의 inclusion probability π_i>0가 알려져 있다고 가정하자. 측정편향은 별도로 보정한다. 면적 가중 모집단 평균 μ=Σw_i y_i [nm]. Horvitz–Thompson 형태:

$$
\hat\mu_{\rm HT}=\sum_{i\in S_{\rm audit}} {w_i y_i\over \pi_i}.
$$

E_design[1(i∈S_audit)]=π_i이므로 E_design[\hat μ_HT]=μ. 독립 감사의 범위와 분모가 동결되어야 한다. π_i=0인 사각 영역은 그 설계만으로 불편 추정할 수 없다. 이 설계기반 항등식은 spatial autocorrelation에 대한 정규 모델을 필요로 하지 않는다. 표본 설계 이론 및 도구 https://doi.org/10.18637/jss.v105.i03 .

이미 계산한 고정 지도 \hat h_i가 있는 경우 다음 차이 추정량을 사용한다.

$$
\hat\mu_{\rm diff}=\sum_{i\in T} w_i\hat h_i+
\sum_{i\in S_{\rm audit}}{w_i(y_i-\hat h_i)\over \pi_i}.
$$

[확립/유도] audit에 조건부로 모델이 고정되어 있으면 위와 같은 포함확률 항등식으로 설계기반 불편성이 성립한다. 즉 map 평균과 실측 잔차 평균의 보정이다. 여기서의 truth는 reference 장비 관측에 대응하는 양이다. reference에 계통오차가 남아 있으면 실제 물리장에 대한 불편성은 자동 성립하지 않는다. 이 산식은 유한 모집단에 맞춘 일반화 차이 추정량으로, PPI 논문의 IID 신뢰구간을 그대로 옮기는 것이 아니다.

Angelopoulos, Bates, Fannjiang, Jordan, Zrnic(2023), Science 382(6671), 669–674의 prediction-powered inference는 다량 예측과 소량의 실제 측정 자료를 활용해 통계 추론을 보정하는 일반 틀을 제시했다(저자 공개 원문 §1.1 및 평균 추정 절). https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/abs/2301.09633 . Kim, Kwon, Qiu, Park(2025), Statistics Canada, Survey Methodology는 model-assisted calibration 및 informative sampling의 설계 일관성을 다룬다. https://www150.statcan.gc.ca/n1/pub/12-001-x/2025001/article/00007-eng.htm . 두 방향의 공통 교훈은 예측이 측정을 대체하지 않으며 표본 선택 가정을 명시해야 한다는 점이다.

유한 모집단의 단순한 ring 층화 감사 예 [확립/유도]: h=1,…,H층, N_h개 동일면적 셀 중 n_h개 비복원 단순무작위, W_h=N_h/N. 고정 지도 잔차 r_i=y_i−\hat h_i. 잔차 보정량은 Σ_h W_h\bar r_h, 분산의 추정은

$$
\widehat V=\sum_h W_h^2(1-n_h/N_h){s_{r,h}^2\over n_h},\quad
s_{r,h}^2={\sum_{i\in S_h}(r_i-\bar r_h)^2\over n_h-1}.
$$

s_{r,h}² 및 V 단위 nm². n_h≥2, 층 간 독립 추출 및 동일면적 조건. n_h=N_h인 경우 표본추출 분산 0이나 장비 불확도는 남는다. GRTS 자체에 이 단순 층화 분산식을 그대로 적용하지 않고 해당 설계 분산 추정법을 사용한다. 관련 https://doi.org/10.18637/jss.v105.i03 .

규격이 정해졌다면 z_i=1(y_i∉[LSL,USL])로 바꾸고 \hat z_i를 고정 지도에 대한 0/1 또는 사전 예측확률로 두어 같은 차이식을 쓸 수 있다. 결과는 규격 이탈 면적 비율(0–1의 estimand)이지 개별 결함 인식률이 아니다. 차이 추정량은 유한 표본에서 0–1 밖으로 나올 수 있으므로 표시 clipping과 통계 추론을 섞지 않는다. 정확도 감사에도 고정 지도의 loss e_i²=(\hat h_i−y_i)² [nm²]를 HT로 추정하여 MSE를 얻는다. sqrt(MSE)의 불편성이 자동 성립하지 않으므로 MSE 추정과 RMSE 표시는 구별한다.

### 4.2 공간 block CV를 만능 정확도로 취급하지 말 것

[논쟁] Wadoux, Heuvelink, de Bruin, Brus(2021), Ecological Modelling 457:109692는 지도 자체의 정확도에 대해 확률표본 기반 검증을 우선하라고 주장하며, 생물량 지도 수치 실험에서는 spatial CV가 과도하게 비관적일 수 있음을 보였다. https://doi.org/10.1016/j.ecolmodel.2021.109692 . 반면 Linnenbrink, Milà, Ludwig, Meyer(2024), Geoscientific Model Development 17, 5897–5912는 독립 확률표본이 없는 경우 prediction target까지의 최근접거리 분포에 맞춰 CV fold를 구성하는 kNNDM CV를 제안했다. 4,000개의 강하게 군집된 훈련점 실험에서 fold 할당과 model training에 소요된 시간이 LOO 방식 4.8일에서 k-fold 방식 1.2분으로 줄었다고 보고한다. 이는 해당 지도·코드의 실험이지 TAKT 수행시간 추정치가 아니다. https://doi.org/10.5194/gmd-17-5897-2024 ; 본문 https://gmd.copernicus.org/articles/17/5897/2024/ ; 재현 자료 https://doi.org/10.6084/m9.figshare.23514135.v4 .

[제안] 세 결과를 별도 지표로 표기한다.

| 지표 | 무엇을 예측하는가 | 평가 방법 |
|---|---|---|
| 같은 wafer의 fixed-map audit | 이미 생성한 지도 자체의 평균오차 | 동결한 지도에 대해 독립 확률표본 또는 dense 기준 전체 |
| 거리 일치 검증 | 같은 recipe에서 sparse→dense 할 때 예상할 수 있는 거리 조건의 모델 성능 | train-to-test 거리 분포를 실제 target-to-sample 거리와 맞춤 |
| spatial block/lot holdout | 빈 사분면, edge, 새로운 lot/tool 등의 외삽·전이 실패 | 실제 운영상 해당 상황을 가정한 block 및 lot holdout |

정의: d(t,S)=min_{s∈S}‖t−s‖ [mm]. 실제 대상 T\S의 거리 ECDF F_pred(v)=#(d≤v)/|T\S|; CV test→train 거리의 ECDF F_cv(v). 두 분포의 mismatch를 예를 들어 sup_v|F_pred(v)−F_cv(v)| [무차원]로 보고한다(본 보고서 진단 지표, kNNDM의 정확한 목적함수라고 주장하지 않는다). block CV가 배치된 지도의 감사 RMSE와 동등하다는 근거는 not found. 외삽 stress와 지도 자체 품질의 구분이 핵심이다.

### 4.3 2021년부터의 적용 가능 영역(AOA)과 2024년 공간 conformal

Meyer & Pebesma(2021), Methods in Ecology and Evolution 12, 1620–1633은 predictor space에서 새로운 지점이 학습 데이터와 유사한지를 평가하는 area of applicability를 제시했다. https://doi.org/10.1111/2041-210X.13650 ; 재현 코드 https://doi.org/10.5281/zenodo.4764404 . Mao, Martin, Reich(2024), JASA 119(546), 904–914 (온라인 2023)는 고정 위치 주변의 국소적 근사 교환가능성을 이용한 spatial conformal prediction을 제안했다. 무작위 target에서의 주변적 유효성과 고정 target에서의 근사 유효성을 구분한다. https://doi.org/10.1080/01621459.2022.2147531 ; https://arxiv.org/abs/2006.15640 .

[제안] 두 가지 실무적 적용:

1. OOD 진단: feature a_i=[ρ_i, edge 거리, H/ℓ, tool/recipe, 관측 마스크, 온도/조건]를 정의한다. 연속량은 교정 자료에서 고정한 척도 s_j로 정규화한다. D_i=min_{c∈cal} sqrt(Σ_j v_j((a_ij−a_cj)/s_j)²), v_j≥0 무차원. 알려지지 않은 범주형 tool은 별도 flag. D_i가 calibration-only에서 정한 범위 밖이면 영역별 unknown을 반환한다. 이 산식은 AOA에 영감을 얻은 엔진용 단순 거리이며 논문의 정확한 AOA 구현과 동일하다고 주장하지 않는다. 실제 D 한계: not found.
2. 독립 wafer들에서 예측 구간을 교정. 예를 들어 한 wafer당 M_j=max_{i∈T_j}|y_ji−\hat h_ji| [nm]로 정의하고, 교정 wafer 단위 교환가능성과 고정 예측기를 전제하여 M_j의 ceil((m+1)(1−α))번째 순서통계량을 구간 반폭으로 사용한다. k>m이면 유한 반폭 보증을 못 얻으므로 무한/unknown. m은 독립 교정 wafer 수. α=0.05라면 유한한 순서통계량을 얻기 위한 최소 m=19라는 산술 결과가 나오지만, 이것만으로 제품 위험이나 실제 충분한 정확도를 보장하지 않는다. 같은 wafer의 픽셀 수를 m으로 부풀리지 않는다. local conformal을 적용할 때도 촘촘한 인근 표본과 교환가능성 조건이 필요하다. OOD·선택편향·시간 drift에서 고정점 95% 보증은 not found. 위 wafer-max 방식은 본 보고서의 split-conformal 응용 설계이며 Mao의 LSCP와 동일한 알고리즘은 아니다.

## 5. (b,c,e) 항공우주 비파괴검사: map error가 아닌 결함 검출 능력을 따로 인증

Parker, Koshti, Forsyth, Suits, Walker, Prosser(2022), NASA Technical Memorandum, Guidebook for the Design and Analysis of a NASA Standard Nondestructive Evaluation (NDE) Probability of Detection (POD) Study, NESC-RP-21-01657은 fracture-critical hardware에 대한 POD 시험 지침이다. 해당 체계는 결함크기에 대해 90% 검출확률을 95% 신뢰로 입증하는 개념을 사용한다. https://ntrs.nasa.gov/citations/20220013822 ; 동 저자의 survey https://ntrs.nasa.gov/citations/20220013820 . 이 문서의 공개 기관 초록 및 저자 정보를 확인했다. 본문 직접 열기는 차단되었으므로 세부 요구 시편 개수나 공식 표준 조문을 인용하지 않는다.

[제안] 우리에게 적용할 때 결함군별 폭 w [mm], 진폭 A [nm], 모양, 위치, 계측 footprint, 정상 radial background, drift, 장비 조건을 명시한다. 단일 scalar flaw size로 모든 결함을 표현하는 것은 부적절할 수 있다. seeded defect의 명목 크기는 독립 검사로 확인하고 synthetic 결함과 구별한다.

검출 지표를 다음과 같이 정의한다.

$$
{\rm POD}(a)=\Pr({\rm hit}\mid {\rm true\ defect},a),\qquad
\widehat{\rm POD}_a={n_{\rm hit,a}\over n_{\rm defect,a}}.
$$

a는 결함군에서 단일 크기 변수로 정한 양(예: 폭 [mm]); 분모는 사전 정의한 실제 결함 instance의 수. 하나의 결함이 여러 점에서 hit되어도 하나의 instance다. no-defect sample에서 FPR=n_false_alarm/n_normal [무차원]. 위치·폭·진폭의 분포가 다르면 각 층에서 별도 추정한다.

[제안/정의] 간단한 hit/miss logistic curve:

$$
\log {p(a)\over1-p(a)}=\theta_0+\theta_1\log(a/a_0).
$$

a₀>0 [mm], θ₀,θ₁ 무차원, p(a)=POD; θ₁>0일 때 증가 모형. 여러 변수인 경우 log(w/w₀), |A|/σ_r 및 edge indicator를 이용하되 결함군별 독립 평가가 필요하다. 실제 독립 실측 θ 범위: not found. 아래 한계 개념만 이식한다.

$$
a_{90/95}=\inf\{a: {\rm LCB}_{95\%}[p(a)]\ge 0.90\}.
$$

단위 mm 또는 선정한 flaw size의 단위. 0.90/0.95는 NASA의 해당 fracture-critical NDE 문맥의 목표이며 TAKT 제품의 지정 성능이 아니다. 구체적인 curve fit과 신뢰띠 절차는 본 보고서에서 검증하지 않았다.

[확립/수학 유도] 독립 동일 성공확률 p인 이항 시험에서 n개 결함 모두 검출되었을 때 단측 1−α 정확 하한은 α^(1/n)이다(Pr_p(X=n)=p^n을 α와 같게 놓음). 따라서 n=29, α=.05인 경우 약 0.902의 하한. 이는 단일 고정 조건에 대한 설명용 계산이며 NASA의 공식 시편 수 요건이 아니다. 결함이 같은 wafer에 몰렸거나 공통 장비 bias를 공유하면 독립성 가정이 깨진다. 결함군 여러 개에서 동시에 보증하려면 별도 위험예산과 시험 설계를 사용한다.

[제안] 실제 S118은 map RMSE가 낮은데 defect miss가 높은 경우와 그 반대의 경우를 각각 판정할 수 있어야 한다. 국부 결함 검증이 없는 공정은 map estimation만 CALIBRATED로 표기하고 release용 detection certification은 not found/UNVERIFIED로 둔다. 탐지실패의 2가지 원인(측정 위치가 결함을 포함하지 않았는가, 측정했지만 신호/알고리즘이 실패했는가)을 기록한다. 확률의 곱 p_hit_geometry × p_detect_given_hit는 조건부 확률 정의로 사용할 수 있으나 실제 값은 독립 실측이 필요하다. no-defect wafer에서 recall 분모 0을 100%로 보고하지 않는다.

## 6. 2021–2026 동향 및 정량 사례: 무엇이 달라졌고 무엇은 그대로인가

| 연도 | 저자·학술지 또는 기관 | 실제로 확인한 진전 및 공개 조건 | S118 적용과 제한 |
|---|---|---|---|
| 2021 | de Silva et al., JOSS 6(58):2828 | PySensors 희소 배치 구현 | QR/SVD baseline, 위치의 중요도와 계수 식별. https://doi.org/10.21105/joss.02828 |
| 2021 | Yamada et al., MSSP 158:107619 | truncated modes를 고려한 correlated noise의 Fisher information 목적함수 | R_meas 및 R_trunc 분리; 해당 논문의 기후/유동 계수를 nm 막 두께로 사용 불가. https://doi.org/10.1016/j.ymssp.2021.107619 |
| 2021 | Wadoux et al., Ecological Modelling 457:109692; Meyer & Pebesma, MEE 12:1620–1633 | 지도 정확도 감사와 CV 논쟁, 적용 가능 영역 | audit holdout 및 OOD. https://doi.org/10.1016/j.ecolmodel.2021.109692 ; https://doi.org/10.1111/2041-210X.13650 |
| 2022 | Parker et al., NASA NESC-RP-21-01657 | fracture-critical NDE POD study 지침 | 결함별 검출곡선과 신뢰하한의 도입; 목표 수치는 별도 승인. https://ntrs.nasa.gov/citations/20220013822 |
| 2023 | Dumelle et al., JSS 105(3):1–29; Angelopoulos et al., Science 382:669–674 | 공간 균형 확률표본 소프트웨어, 예측을 활용한 통계 추론 | 모델용 표본과 모집단 통계 감사 분리. https://doi.org/10.18637/jss.v105.i03 ; https://doi.org/10.1126/science.adi6000 |
| 2023–2024 | Zhang et al., IJGIS 37(2):476–498; Moradi & Brown, Spatial Statistics 60:100820 | 전역 coverage 후 고불확도/고변동 지역의 추가 표본 | 장비 자원·위험을 함께 평가하는 순차 측정. https://doi.org/10.1080/13658816.2022.2125973 ; https://doi.org/10.1016/j.spasta.2024.100820 |
| 2024 | Linnenbrink et al., GMD 17:5897–5912; Mao et al., JASA 119:904–914 | 실제 예측 거리 분포를 고려한 검증, spatial conformal | validation target 명시; 점별 무조건 보증 금지. https://doi.org/10.5194/gmd-17-5897-2024 ; https://doi.org/10.1080/01621459.2022.2147531 |
| 2024 | Stocker et al., NIST SP 260-249 | 표준 step 높이에 대한 독립 GR&R과 SI 추적성 | 계측과 모델 오차의 분리; 수치는 해당 artifact 한정. https://doi.org/10.6028/NIST.SP.260-249 |
| 2025 | Pradhan et al., Tribology Letters 73:110 | 동일 계열 시편의 다기관·다중 길이척도 표면 측정 | 측정 유효 공간 대역, 원시 배열 및 불확도 metadata. https://doi.org/10.1007/s11249-025-02014-y |
| 2025 | Karnik et al., PySensors 2.0, arXiv | 공간 제약 배치, regularization, uncertainty heatmap | 고정 중요점·최소거리 설정. 사전 공개본의 실제 웨이퍼 성능은 not found. https://arxiv.org/abs/2509.08017 |
| 2025 | Zhuang, Cheng, Duraisamy, CMAME 435:117623 | 희소 관측 위치 인코딩과 diffusion 비교; 저자들이 noisy 조건과 noiseless 조건의 상대적 차이 보고 | 비교 팔에만 사용. https://doi.org/10.1016/j.cma.2024.117623 ; https://arxiv.org/abs/2409.00230 |
| 2026 | Amorós-Trepat, Medrano-Navarro, Liu, Guastoni, Thuerey, Physics of Fluids 38:015112 | 제한된 유체 데이터에서 diffusion guided reconstruction 및 다중 metric 평가 | 평균오차·고주파 구조의 차이를 검증. https://doi.org/10.1063/5.0304492 |
| 2026 | Paredes-Ahumada et al., Measurement 264:120123 | 지역별 분산 제약을 만족하는 배치와 센서 수 최적화 | 평균 RMSE에 더해 edge/critical zone별 기준. https://doi.org/10.1016/j.measurement.2025.120123 |
| 2026 | Yi, Zhang, Zhou, Wang, Su, Lai, Journal of Computational Physics 115214 (2026-11-15) | 극희소 물리장에 대한 autoencoder–diffusion cascade; 공개 발행처 초록에서 다봉 posterior와 noise 민감도 문제 제기 | 여러 가능한 지도 후보의 시각화 연구용. 세부 benchmark 성능 및 공정 전이 not found. https://doi.org/10.1016/j.jcp.2026.115214 |

### 6.1 2026년 유체장 사례가 보여주는 metric 간 충돌

Amorós-Trepat et al.(2026)의 Table V에는 3D 난류 데이터에서 1.5625% 관측을 사용한 결과가 있다. 아래는 해당 표에서 사용한 수치 스케일 그대로이며 nm 환산 불가. uncertainty ±의 구체적 통계 정의와 normalized RMSE의 정확한 scaling을 이 보고서에서 독립 재현하지 않았으므로 이를 계측 표준불확도로 부르지 않는다.

| 비교 팔 | 논문 표의 RMSE | 논문 표의 E.spectrum |
|---|---:|---:|
| Supervised baseline | 0.16 ± 0.01 | 0.71 ± 0.02 |
| Masked diffusion (제안법) | 0.20 ± 0.01 | 0.09 ± 0.01 |

출처: Table V, https://pubs.aip.org/aip/pof/article/38/1/015112/3376992/Guiding-diffusion-models-to-reconstruct-flow ; https://doi.org/10.1063/5.0304492 . 이 연구에서 제안 diffusion은 spectral 지표에 유리하나 RMSE는 supervised baseline이 더 작다. 이 수치가 웨이퍼 모델에서도 그대로 나타난다는 증거는 not found. 교훈은 smooth map의 낮은 RMSE와 작은 구조의 복원이 동일 목표가 아니라는 점이다. 웨이퍼에서는 E.spectrum 자체보다 실제 제품의 결함 recall·오차 및 공간 대역별 오차를 우선한다.

[제안] 생성형 모델을 이용한 여러 후보 맵은 conditional simulation에 사용 가능하지만, 생성한 국부 결함의 위치를 실제 결함 측정으로 등록하면 안 된다. 운영 기본은 설명 가능하고 비용이 낮은 기존 방사 회귀/GP 및 선형 축소모델. 데이터·속도·불확도·독립 정확도가 모두 개선된 경우에만 복잡한 모델 승격.

### 6.2 (c) 계수와 작동범위의 증거 수준

| 요구 계수/수치 | 독립 획득 방법 | 이번 조사에서 얻은 범위 및 판정 |
|---|---|---|
| β_r, β_x, β_y [nm] | 동일 공정의 dense wafer를 방사 및 방향 기저에 적합, lot/chamber별 분포 | 범용 독립 실측 범위 not found. 아래 NbN 사례는 관측량 변화이지 해당 회귀계수 아님 |
| SVD modes Ψ_r, eigenvalue [nm²] | 교정 wafer 간 SVD, rank를 validation 이전 고정 | 웨이퍼 독립 모드 계수 범위 not found. PySensors https://doi.org/10.21105/joss.02828 |
| σ_rep 및 R_meas [nm,nm²] | 반복 및 교정, reload/day/tool 설계 | NIST의 10/50/100 µm step 교정 사례는 §1.3. TAKT의 nm CD 및 막 두께 전용 수치 not found. https://doi.org/10.6028/NIST.SP.260-249 |
| R_trunc, ℓ [nm²,mm] | 교정 dense residual covariance 및 공간거리 분석 | Yamada 논문은 절단 모드 covariance 절차, 해당 값의 wafer 전이 범위 not found. https://doi.org/10.1016/j.ymssp.2021.107619 |
| l_res [mm] | 독립 공간분해능 artifact 및 실제 footprint calibration | 표면공학의 광학 2 µm cutoff는 연구 처리 규칙. wafer용 보편 cutoff not found. https://doi.org/10.1007/s11249-025-02014-y |
| defect amplitude/width, POD θ | 독립 결함 크기 및 blind hit/miss | NDE 절차 확인, 웨이퍼 결함군별 계수 not found. https://ntrs.nasa.gov/citations/20220013822 |
| τ_zone, τ_RMSE, C_miss | 제품/공정 사양 및 위험·비용 배분 | 실제 TAKT 사양과 산업별 보편 허용값 not found. 2026 설계 연구의 임계값 설정 구조만 전이. https://doi.org/10.1016/j.measurement.2025.120123 |

[제안] 모델이 실패하는 작동범위는 rank(C)<p, calibration과 다른 feature combination, 검증 범위 밖 H/ℓ 또는 footprint/w, 미확인 reference uncertainty, 변화하는 measurand, 불확실한 국부 결함, 지나치게 큰 noise/model mismatch의 합집합으로 정의한다. 모든 지표의 실제 numeric cutoff는 independent calibration 및 held-out에서 확정해야 한다. 샘플링 간격 Δ에 대한 Nyquist형 한계는 규칙적인 간격의 이상적 band-limited 신호에만 해당하며 원형 마스크와 미지 결함의 보증에 직접 쓸 수 없다. 길이척도 제한의 실증 근거 https://doi.org/10.1007/s11249-025-02014-y ; AOA https://doi.org/10.1111/2041-210X.13650 .

## 7. (d) 새로운 공개 실측·재현 자료와 증거의 결손

### 7.1 양자소자용 NbN 박막의 위치별 계측 — 새 물리단위 근거

Knehr, Ziegler, Linzen, Ilin, Schanz, Plentz, Diegel, Schmidt, Il’ichev, Siegel(2021), Journal of Vacuum Science & Technology A 39(5), 052401, Wafer-level uniformity of atomic-layer-deposited niobium nitride thin films for quantum devices. https://doi.org/10.1116/6.0001126 ; 공개 논문 본문 §II, III-A, Fig.1(a), Table II https://pubs.aip.org/avs/jva/article/39/5/052401/281001/Wafer-level-uniformity-of-atomic-layer-deposited . 데이터: Knehr, Linzen, Ziegler(2022), https://zenodo.org/records/6675357 .

- 기판 테이블 중심에 맞춘 십자 모양 21개 Si chip, (100) Si 위 300 nm thermal oxide. 원형 6-inch 범위를 대표하는 실험이지 한 장의 연속 dense wafer map이 아니다.
- 두께 측정용 target 6 nm, 130 ALD cycles, 20 nm Al₂O₃ etch-stop; FRT MicroProf AFM 장비, non-contact mode line speed 9 µm/s, 각 chip의 patterned step에서 21개 profile 평균. 위치 좌표는 deposition table center 기준.
- Fig.1(a) 4-inch 범위 평균 약 6.1 nm, 논문에서 보고한 inhomogeneity 3.6%; 6-inch로 넓힐 경우 9.1%. 논문의 inhomogeneity 정확한 분모식을 이번 접근에서 독립 확정하지 못했으므로 WIW σ 또는 range와 등치 금지. 성장률 0.469 Å/cycle 보고. 이 수치들은 해당 레시피·재료 조건의 실측 요약이며 GP correlation length 또는 radial β의 범위는 아니다.
- Fig.1(a)의 error bars는 95% confidence intervals. 이것은 독립 교정 표준불확도 전체와 동일하지 않다. profile 간 상관, 독립 reload/day reproducibility, site별 절대 calibration error: not found.
- 실제 raw/fitted 파일 목록에서 Fig_1a_Film_thickness_data_over_wafer_position.csv (709 bytes, MD5 173d6c785b7ea974c072597dbd892559), Fig_1b_AFM_roughness_data_over_wafer_position.csv, Fig_1c_AFM_measured_data_NbN_2020_04_U3.sdf를 확인. CSV preview 직접 열기는 cache miss, 원본 행의 실제 위치·error bar 열 이름과 값은 not found. 원자료 수치 채점 미실행.

위 모든 실험 수치 및 조건: 논문 §II-A/B, §III-A 및 Fig.1 https://doi.org/10.1116/6.0001126 ; 원자료 https://zenodo.org/records/6675357 . S118에서는 1D radial drift/방향차와 과소 모델링을 시험하는 부분 후보. 이 자료를 2D local defect의 밀집 정답으로 사용하지 않는다.

### 7.2 2025년 Surface-Topography Challenge — 새로운 다기관 dense patch 검증 자산

Pradhan, Müser, Miller et al.(2025), Tribology Letters 73:110. https://doi.org/10.1007/s11249-025-02014-y . 데이터: Pradhan, Müser, Pastewka, Jacobs(2025), https://doi.org/10.5281/zenodo.15341939 ; https://zenodo.org/records/15341939 .

원문 Fig.1, §2–4 및 Appendix A에 따르면 CrN을 smooth Si 및 isotropic RIE로 거칠게 만든 backside Si에 코팅하여, 10-cm wafers를 1-cm 시편으로 분할했다. 153명이 64개 그룹/기업에서 2,088개 측정을 수행했다. 여러 도구의 길이척도를 고려하지 않으면 결과가 일치하지 않는 문제가 발견되었다. raw data와 제출 보고서(공개 동의한 경우) 모두 제공된다. 이 값들은 표면 높이 연구이며 wafer-scale thickness reconstruction 결과가 아니다.

원자료 경로: 저장소의 _index.txt, _README.md, allData_wafer_a.zip 등의 파일 목록 및 개별 digital surface twin. 구체적인 후보:

| 자료/위치 | 측정 정보 및 근거 | 적합/부적합 |
|---|---|---|
| Lee & Eriten (2023), Surface Topography Challenge (C27/C28), v1, https://doi.org/10.57703/ce-nq7wx ; https://contact.engineering/ui/dataset-detail/2673/ | 공개 인덱스에서 20,178×20,178 NPY 데이터와 reliability cutoff 4.3×10⁻⁷ m 항목 확인. 정확한 scan area, scan ID, 장비 모델, 반복 불확도 및 파일 header는 직접 페이지 접근 실패로 not found | 실제 배열/metadata 확인 후 같은 scan을 희소화하는 dense-patch 비교 후보. 전체 원판 정답 아님 |
| Kinzelberger & Dienwiebel (2025), smooth 1st CrN sample, v2, https://doi.org/10.57703/ce-66ke3 ; https://contact.engineering/ui/dataset-detail/4514/ | 공개 인덱스에 CRN-SB1.XYZ, CRN-SB-WLI.XYZ와 tilt removal 후 통계량 보고. 동일 좌표인지, raw uncertainty는 not found | 장비별 lateral resolution/footprint mismatch 시험. 두 파일이 픽셀 수준 동일 위치 측정이라는 보증 없음 |
| 전체 대회 데이터, https://zenodo.org/records/15341939 | 2025년 배포된 전체 raw·reports, Fig.2는 서로 다른 측정 기법의 예시, Fig.6은 PSD와 resolution cutoff | 공간 주파수·마스킹·노이즈 파이프라인 시험. 정합되지 않은 다른 시편을 같은 위치 정답으로 사용 금지 |

[제안] height [m]를 읽어 nm로 단위를 변환하고 metadata의 실제 patch 크기로 mm 좌표를 복원한 뒤 raw grid의 실제 계측값을 deterministic mask로 subsample한다. downsampling/averaging으로 격자를 줄일 경우 실제 effective resolution을 기록하고 원본과 처리 배열을 구분한다. 모델의 외삽·noise/footprint 시험은 가능하지만, 위 NPY의 모든 픽셀을 독립 measurement 또는 certified truth로 간주하지 않는다. 계측 불확도 및 원본 파일은 아직 검토·다운로드하지 않았으므로 held-out 수치 결과는 not found.

### 7.3 2025–2026 인접 가상계측 사례: 실제 공정 history와 17개 위치

Mević, Laber, Krivić(2025), Application of Multi-Output Regression and Feature Selection Methods in Semiconductor Manufacturing, ECAI 2025 PAIS, IOS Press, https://doi.org/10.3233/FAIA251482 . 후속 2026년 공개 버전: https://doi.org/10.5281/zenodo.23442538 ; https://zenodo.org/records/23442538 . 실제 반도체 PVD의 AlCu 및 WTi 장비시험 자료. 공개 인덱스상 AlCu의 센서 요약값, wafer/lot ID, 처리 시작·끝, equipment, slot, stable_state와 17개 위치별 thickness·sheet resistance·derived resistivity를 제공한다. APC는 기밀 보호를 위해 개별 scaling을 적용하여 물리 단위를 보존하지 않으며, 정확한 측정 좌표와 원 센서 시계열은 공개하지 않는다. 두께와 sheet resistance 측정은 인접하지만 같은 물리 위치가 아니다.

파일: apc_spc_AlCu_inputs_outputs.csv (MD5 e62fe8e15a1fa330588ef1b30765c5fa); WTi의 X_pvd_WTi.csv 및 Y_pvd_WTi.csv는 자료 설명에 기재됨. dataset landing 직접 열기는 cache miss였으나 상세 공개 검색 인덱스의 설명 및 파일명을 확인했다. 실제 파일 행, SPC의 절대단위 및 instrument uncertainty, 17점 사이 spacing/edge exclusion, dense reference: not found.

전이: 이산시간의 공정 history, lot/time split, 같은 변수/다른 unit을 섞지 않는 데이터계약 검산용. 17점 밖 공간 보간, nm 단위 acceptance 검증, 실제 optical calibration 용도로는 부적합.

### 7.4 타 산업의 재현 데이터와 웨이퍼 직접 검증을 구분

- spsurvey의 2023년 JSS replication data(NLA12) 및 R replication code는 https://www.jstatsoft.org/article/view/v105i03 에 연결되어 있다. spatially balanced sampling과 design-based audit의 구현을 비교하는 외부 자료이지 dense wafer truth는 아니다.
- NOAA OISST 자료는 위성·선박·부이 등 관측으로부터 보정·보간한 1/4° 일별 격자이다. https://www.ncei.noaa.gov/products/optimum-interpolation-sst ; 공개 데이터 접근 예 https://upwell.pfeg.noaa.gov/erddap/griddap/noaa_psl_1151_06d6_0e60.html . PySensors의 SST notebook은 별도의 NOAA weekly 자료로 sensor placement를 실습한다. https://python-sensors.readthedocs.io/en/stable/examples/sea_surface_temperature.html . 두 데이터 버전을 동일시하지 않는다. OISST는 실제 미관측 곳도 보간된 지도이므로 알고리즘 benchmark이지 dense physical observations로 분류하지 않는다.
- 선행 일반 조사에 있는 NIST 2025 HfO₂ reference, hBN 자료 후보는 그대로 유지한다. 해당 자료의 원시표/좌표별 불확도 확보가 완료됐다는 새 근거는 not found. 선행에서 못 찾은 2026 MOVPE/AlN F1990B 등 41점 자료의 정확한 원자료 DOI 역시 추가 검색에서 not found (다른 AlN optical constants 단일층 데이터 https://zenodo.org/records/12743500 를 잘못 대체하지 않는다).
- 결론: 신규 자료는 실측 십자 chip, dense patch 표면계측, 가상계측 history라는 서로 다른 부분 문제를 지원한다. **동일 실제 whole-wafer에 대한 촘촘한 물리단위 reference 좌표표, 문서화된 동일 measurand sparse subset, 독립적인 site별 불확도, 완전한 공정 이력**을 모두 갖춘 신규 공개 자료는 not found. 이 부족을 숨기지 않는다.

## 8. (e) held-out 검증 계약 — 검증을 실제 계측과 분리하고 허용오차를 먼저 봉인

[제안] 선행 일반 조사의 NIST ALD held-out 계획을 변경하지 않고, 여기서는 새로운 검증 단계 3개를 추가한다. 실제 자료 열람/모델 실행 없이 설계한 계약이다. 새 합성/현장/외부 benchmark 간 evidence class를 구분한다.

### 8.1 독립 합성 unit test: selection bias를 검사

- D=200 mm, e=2 mm, 좌표 격자 1 mm, 원형 mask. q의 방사·방향 입력 history를 fixed seed로 보관한다. 예측 field는 h=100+8ρ²+2x/a [nm]에 Gaussian 국부 결함을 선택적으로 추가한다. 모두 본 연구자가 선택한 합성 수치.
- 이 산식의 면적 평균은 연속 원판 정상장 기준 104 nm. 실제 유한 grid에서는 해당 점/면적 가중으로 별도 정답을 계산한다. 검사 순서별 timestamp, mask hash, noise seed, model revision을 동결.
- 모형 SVD 학습에는 서로 다른 합성 drift history만 사용한다. held-out 결함 중심은 sensor mask 선정에 사용하지 않는다.
- 비교: fixed ring(식별 실패), geometry-balanced, D-optimal, A/zone-constraint, adaptive + 독립 audit. 같은 총 acquisition budget 또는 같은 n으로 따로 비교. 동일 seed로 모든 팔의 material truth와 reference error를 공유한다. audit sample은 해당 팔의 미측정 모집단에서 추출하거나 별도로 전체 T에서 추출하여 두 목적을 구분한다.
- 정확한 선형 정상장의 rank-full noiseless reconstruction 최대오차 10⁻⁸ nm 이하는 수치 코드 검산용 예시 tolerance이며, 제품 사양이 아니다. 결함 미관측에서 confident release가 나오는지, audit HT 추정 평균이 여러 독립 추출의 평균에서 고정 truth와 맞는지 확인한다. 반복횟수·Monte Carlo CI 및 허용차는 실행 전에 계획에 고정. 이 보고서에서 실제 실험 결과: not found.

근거 및 설계 연결 https://doi.org/10.1016/j.ymssp.2021.107619 ; https://doi.org/10.18637/jss.v105.i03 .

### 8.2 외부 measured-patch 및 radial profile held-out

| 항목 | 외부 A: NbN radial profile | 외부 B: CrN topography patch |
|---|---|---|
| 원자료 version | Zenodo 6675357 v1, Fig_1a CSV | Zenodo 15341939 v1 또는 C27/C28의 v1 공개 scan |
| 입력 history | 130 ALD cycles, 논문 §II의 deposition setup 및 측정 방식; 전체 기기 로그 not found | Fig.1 및 Appendix A의 wafer preparation, 분할 시편 ID 및 scan metadata; 개별 실제 instrument history 확인 필요 |
| 선택 기준 | CSV에서 valid 위치와 방향이 분리되면 center와 inner/outer 좌표의 일부만 공개; 한 방향 또는 outer 위치를 봉인 | raw measured array에서 valid mask 및 l_res를 확인하고 사전에 등록한 geometry-only sparse sites; grid ID 및 SHA256 |
| 예측 observable | 같은 표의 위치별 AFM step thickness [nm] | 같은 scan의 surface height [nm], declared spatial band; 막두께가 아님 |
| 평가 | 미측정 row의 RMSE, signed bias, radial residual [nm] | 미관측 grid의 RMSE, MAE, edge/block별 error [nm], 길이척도별 오차 |
| instrument uncertainty | Fig.1의 CI; 독립 절대 calibration budget not found | scan의 독립 repeatability/traceability not found |
| 결과 및 수락 | 실제 행 확인 전 not found; 보수적 판정 PENDING | 실제 배열 및 uncertainty 확인 전 not found; PENDING |

원자료 및 근거 https://doi.org/10.1116/6.0001126 ; https://zenodo.org/records/6675357 ; https://doi.org/10.1007/s11249-025-02014-y ; https://doi.org/10.5281/zenodo.15341939 ; https://doi.org/10.57703/ce-nq7wx . 공개 문헌의 이미 알려진 aggregate 결과를 신규 blind score인 것처럼 다시 사용하지 않는다. 외부 A의 십자 배치에서는 2D local defect 확인을 금지한다. 외부 B의 같은 scan 내부 subsampling은 독립 wafer 전이를 검증하지 않는다.

### 8.3 현장 독립 wafer 시험: 사전에 선택한 계약

[제안] 대상 제품·recipe·chamber·측정량을 승인받아 calibration lots, interval calibration lots, final blind test lots로 나눈다. 그룹 내 다수 웨이퍼를 사용할 경우 상관을 고려해 lot 단위 검증을 별도로 한다. calibration에서 모델 차수·kernel·noise covariance·OOD 경계를 선택하고, interval calibration에서만 구간을 교정한다. final blind truth는 절대 사용하지 않는다. 다음 기록을 동결한다.

| 항목 | 사전 등록 |
|---|---|
| 물리 입력 | recipe/tool/layer/wafer id, 시작/끝 시각, 모든 변경 input history, mask, site coordinates, measurement support |
| 참조 | 실제 측정 grid와 정합된 독립 고정 reference map, repeatability 및 tool bias; 원자료 hash, units, resolution |
| 비교 팔 | M0 방사 WLS, 기존 residual GP, 새 residual SVD/GLS, 필요시 deep 모델; site selection과 estimator 효과를 분리 |
| fairness | 같은 sparse subset을 모든 추정기에 입력하여 추정기 성능 비교. site 정책 비교는 동일 실제 시간 또는 동일 n; 동일 wafer, 동일 seed |
| 독립 audit | 최종 지도를 고정한 뒤 무작위 audit; 후보 격자와 π_i, 면적 w_i, 추출 seed. model update 금지 |
| 운영 stress | edge holdout, 사분면 holdout, 같은 recipe의 다른 lot, 새 chamber, 결함군별 blind detection |
| 결과 로그 | 모델 version, 입력 공개 시각, prediction hash, 이후 reference reveal 및 비교 시각 |

실제 오차의 정의 e_i=\hat h_i−y_ref,i [nm], T_eval은 입력에서 제외한 실제 reference 위치 집합, m=|T_eval|.

$$
{\rm Bias}={1\over m}\sum_i e_i,\quad
{\rm RMSE}=\sqrt{{1\over m}\sum_i e_i^2},\quad
E_{\max}=\max_i|e_i|.
$$

균일하지 않은 위치는 w_i≥0, Σw_i=1로 면적 가중 RMSE=√Σw_i e_i²를 별도 보고. Z_j 안의 RMSE_Z는 그 영역의 면적 또는 실제 평가점 분모로 재정규화한다. 양쪽 구분을 명시. CI coverage = #{i:y_ref,i∈I_i}/m이며 한 점의 marginal coverage와 전체 wafer의 simultaneous coverage를 구분한다. 결함 recall=TP/(TP+FN), FPR=FP/(FP+TN), 분모는 독립 결함 instance/정상 검사단위. 면적 이탈 비율의 감사값은 §4 차이 추정량. 측정과 추정의 차이에 공통 오차가 있으면 var(e)=var(\hat h)+var(y_ref)−2cov(\hat h,y_ref)로 계산한다. 수식은 본 보고서 지표 정의 및 분산 항등식; 근거 https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.18637/jss.v105.i03 ; https://doi.org/10.1080/01621459.2022.2147531 ; https://ntrs.nasa.gov/citations/20220013822 .

### 8.4 수락 tolerance를 결과에 맞추지 않는 방법

[제안] 제품 사양의 half-width L [nm], 재구성 오차에 할당할 fraction γ [무차원], 위험 구역별 tolerance, defect FN 예산을 품질·공정 담당자가 calibration 전에 승인한다. τ_RMSE=γL, τ_bias, τ_zone, τ_max, τ_FNR를 별개 등록하고, actual reference uncertainty의 허용 수준도 먼저 정한다. 예를 들어 L=2 nm, γ=.25이면 τ_RMSE=.5 nm라는 산술 예시(실제품 사양 아님). reference의 동시 오차 상한 U_i [nm]가 확보되면 같은 포함 사건에서 삼각부등식으로

$$
{\rm RMSE}_{\rm truth}\le {\rm RMSE}_{\rm obs}+
\sqrt{\sum_i w_i U_i^2}.
$$

개별 95% interval을 동시 95% upper bound로 오인하지 않는다. 실제 tolerance, 충분한 reference uncertainty, 독립 POD curves: not found. reference 자체가 tolerance보다 부정확하면 결과가 좋아 보여도 PENDING. 관련 적합성 평가 지침 https://doi.org/10.59161/JCGM106-2012 ; 독립 계측 사례 https://doi.org/10.6028/NIST.SP.260-249 ; NDE https://ntrs.nasa.gov/citations/20220013822 .

감사 추정량의 불확도는 sampling design에 맞춰 추정하고, 여러 lot 결과는 독립 lot 또는 그룹 단위로 비교한다. 세 가지 통과 조건(지도 평균/영역 오차, 검출 능력, 시간 및 검사 비용)을 동시에 평가한다. 평균값만 좋아진 모델은 국부 결함의 실패를 숨길 수 있으므로 전체 release 판정을 내리지 않는다.

## 9. 엔진 반영과 우선순위

[제안] 기존 truth/observation/reconstruction 분리를 존중하며 세 종류의 레코드를 추가한다.

| 레코드 | 필수 필드 | 실행 규칙 |
|---|---|---|
| sampling_plan | candidate_mask_hash, site ID, design_type, π_i/π_ij 또는 추출 알고리즘, region quota, time budget, seed | opt와 audit 구분, hidden truth 접근 불가 |
| reconstruction_state | basis/GP version, q,P, observed IDs, noise covariance version, residual truncation diagnostics, OOD mask, unit | 동일 관측 history에서 deterministic replay, 물질의 truth를 변경하지 않음 |
| validation_contract | reference version, target population, audit seed, tolerance version, site/block/lot split, POD classes, result reveal time | calibration/test 분리, acceptance 수정은 새로운 계약으로만 |
| decision_log | map metrics, site coverage, uncertainty class, defect status, reason for next site, wall time | estimate, verified detection, unknown을 별도 전달 |

구현 순서: (1) 독립 audit와 계산 검산 (2) 기존 방사 모델과 선형 잔차 기저 비교 (3) calibration에서 noise/feature domain과 공간 제약 설정 (4) POD 및 resolution-aware validation (5) optional adaptive 설계 (6) 복잡한 생성모델은 실제 검증에서 유용할 때만. 문헌 연결: https://doi.org/10.18637/jss.v105.i03 ; https://doi.org/10.21105/joss.02828 ; https://arxiv.org/abs/2509.08017 ; https://doi.org/10.1007/s11249-025-02014-y ; https://doi.org/10.1016/j.measurement.2025.120123 .

이산시간 step Δt [s]에 대해서는 검사를 시작한 tick에 결과가 곧바로 생기는 것이 아니라 실제 acquisition time의 완료 event를 예약한다. 이전 wafer의 data history와 현재 wafer에서 아직 도착하지 않은 관측을 구별한다. 재실행 시 관측 seed, 방문 순서, 이전 estimate, uncertainty 및 audit 공개 전/후를 저장하고 복구한다. 이는 TAKT 구현 제안이다. 독립 장비 처리 시간 및 runtime 측정: not found.

## 10. 확립·관행·논쟁 및 한계

| 구분 | 이번 관점의 결론 |
|---|---|
| 확립 | 명시한 선형-Gaussian 가정에서의 축소차수 posterior, 포함확률이 알려진 고정 유한 모집단의 HT/차이 추정량 불편성, 지도 accuracy와 detection의 상이한 지표. 근거 https://doi.org/10.1016/j.ymssp.2021.107619 ; https://doi.org/10.18637/jss.v105.i03 ; https://ntrs.nasa.gov/citations/20220013822 |
| 관행/실험 사례 | 지구과학의 공간 균형/추가 표본, 다기관 표면계측 resolution cutoff, 항공우주 hit/miss, 유체장의 희소 센서/생성 복원. 근거 https://doi.org/10.1080/13658816.2022.2125973 ; https://doi.org/10.1007/s11249-025-02014-y ; https://doi.org/10.1063/5.0304492 |
| 논쟁/미확립 | spatial CV를 지도 정확도 추정으로 일반화하는 문제, OOD에서 conformal coverage, GP/low-rank/diffusion의 보편적 우월성, posterior variance와 실제 국부 결함 위험의 등치. 근거 https://doi.org/10.1016/j.ecolmodel.2021.109692 ; https://doi.org/10.5194/gmd-17-5897-2024 ; https://doi.org/10.1080/01621459.2022.2147531 ; https://doi.org/10.1063/5.0304492 |
| not found | 범용 독립 β,ℓ,σ 및 defect coefficient ranges, nm wafer full-map dense–sparse 및 calibrated uncertainty 완전 세트, 실제 수락 tolerance, 실제 blind test 결과, 타 공정의 계수 전이성 |
| 작업상 제한 | GitHub 선행 보고서를 확인했다. 2021/2023/2024/2025 공개 저자본·본문 및 2026 Physics of Fluids 본문, NIST SP PDF 본문과 화면, Zenodo 파일 목록을 열었다. NASA NDE 문서·일부 Elsevier/Wiley 전문 및 Zenodo/Contact.Engineering 일부 상세 페이지 직접 접근은 403/cache miss로 실패하여 기관 초록/공개 인덱스/저자 연구팀 페이지에서 확인된 범위만 인용했다. 신규 CSV/NPY/ZIP을 내려받거나 적합하지 않았다. 실제 구현·성능 측정·독립 검증을 수행하지 않았다. 모델과 사전 수치 예시, 팔 구성 및 우선순위는 연구자의 제안이지 사용자 승인 또는 출판된 wafer coefficient가 아니다. |

## 11. 최종 권고 — 이 관점이 우리 사례를 바꾸는 것과 근거 URL

| ID | 이번 관점이 추가로 바꾸는 것 | 근거 URL 및 적용 범위 |
|---|---|---|
| S118-A01 | 추정에 좋은 표본과 품질 감사 확률표본을 별도 저장 | https://doi.org/10.18637/jss.v105.i03 ; https://doi.org/10.1016/j.ecolmodel.2021.109692 |
| S118-A02 | 기존 GP 외 방사+독립 SVD 잔차, rank/조건수/상관잡음 진단 | https://doi.org/10.21105/joss.02828 ; https://doi.org/10.1016/j.ymssp.2021.107619 ; https://arxiv.org/abs/2509.08017 |
| S118-A03 | 평균오차 최적화만 하지 말고 edge·critical zone의 예측분산과 coverage를 제약 | https://doi.org/10.1016/j.measurement.2025.120123 ; https://arxiv.org/abs/2509.08017 |
| S118-A04 | 추가 검사를 기대 정보/위험 감소 및 실측 시간에 따라 선택하되 안전 제약 우선 | https://doi.org/10.1080/13658816.2022.2125973 ; https://doi.org/10.1016/j.spasta.2024.100820 ; https://doi.org/10.1093/jrsssc/qlad040 |
| S118-A05 | 고정 지도 평균 및 이탈률을 확률표본 잔차로 보정, HT로 accuracy 감사 | https://doi.org/10.18637/jss.v105.i03 ; https://doi.org/10.1126/science.adi6000 |
| S118-A06 | fixed-map audit와 거리 일치 및 spatial block·lot stress 검증을 따로 보고 | https://doi.org/10.1016/j.ecolmodel.2021.109692 ; https://doi.org/10.5194/gmd-17-5897-2024 |
| S118-A07 | OOD 영역과 독립 wafer 단위 uncertainty calibration, 고정 지점의 무조건 보증 금지 | https://doi.org/10.1111/2041-210X.13650 ; https://doi.org/10.1080/01621459.2022.2147531 |
| S118-A08 | 계측 반복성·교정·절단 모드 오차 분리; 해상도보다 조밀한 출력은 가상 추정으로 표시 | https://doi.org/10.6028/NIST.SP.260-249 ; https://doi.org/10.1007/s11249-025-02014-y |
| S118-A09 | 국부 결함 POD/FPR 별도 인증, 제품별 사전 risk budget | https://ntrs.nasa.gov/citations/20220013822 ; https://ntrs.nasa.gov/citations/20220013820 |
| S118-A10 | 양자소자 NbN radial profile과 CrN dense patch, 17-point PVD history를 각각 부분 검증에 사용 | https://doi.org/10.1116/6.0001126 ; https://zenodo.org/records/6675357 ; https://doi.org/10.5281/zenodo.15341939 ; https://doi.org/10.5281/zenodo.23442538 |
| S118-A11 | 생성형 재구성의 spectral/point metric을 분리하고 기본 모델 교체를 보류 | https://doi.org/10.1016/j.cma.2024.117623 ; https://doi.org/10.1063/5.0304492 ; https://doi.org/10.1016/j.jcp.2026.115214 |
| S118-A12 | 참조 불확도와 허용오차를 결과 열람 전에 봉인하고 not found는 PENDING 처리 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.6028/NIST.SP.260-249 ; https://doi.org/10.5194/gmd-17-5897-2024 |

