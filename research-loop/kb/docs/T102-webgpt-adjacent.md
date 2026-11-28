---
id: T102-webgpt-adjacent
question_id: T102
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 영상 치수 검사의 배율·왜곡 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIMENSION_VISION_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T102 심화 연구 — 이웃 분야에서 배우는 평면 길이 계측의 신뢰성, 교정 상태 추정 및 검사·정비 의사결정

조사 기준일: 2026-11-29. 일반 채팅에서 공개 웹 검색, 논문·기관 자료·데이터 공개처 확인. Deep Research 미사용.

## 0. 결론과 범위

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T102/webgpt.md (읽은 blob SHA: 6eb48a20dde71647031294924ae2195786f99bc9)는 평면 호모그래피, Brown 계열 렌즈 왜곡, 실제 카메라와 저장 교정값 분리, 온도·시간 드리프트, 반복성 및 게이지 블록 자료를 다룬다. 본 보고서는 그것을 다시 정리하지 않고, 다른 산업과 학문이 **기하 오차를 드러내는 시험의 선택, 제품과 계기의 식별 가능성, 참조가 제한된 정책 평가, 시간에 따른 계측 신뢰성 및 생산능력과의 교환관계**를 어떻게 해결하는지 조사한다.

**추천: 기존 투영/역투영 축약 모델 위에 (1) 참조 표준에 대한 차분 관측 및 감도 기반 시험 설계, (2) 느린 계기 상태와 빠른 반복 오차를 분리하는 상태공간 모형, (3) 물리적 정비와 교정 추정치 갱신을 구분하는 개입, (4) 무작위 참조 감사와 검증 영역의 불확도, (5) 시간과 비용을 소비하는 검사 정책을 결합한다.** 이 구조는 문헌에서 얻은 아이디어의 합성이며, 특정 TAKT 카메라에 대한 실험 승인이 아니다.

| 이웃 분야 | 기존 보고서에서 더 나아가는 점 | 판단·출처 |
|---|---|---|
| 로봇 비전·사진측량 | 재투영 오차의 작음과 모델 편향의 작음을 구분 | 채택: https://doi.org/10.1007/s11263-021-01528-x |
| 산업용 3D 광학계측 | 관행적인 중앙/코너 검사에 그치지 않고 모델 파라미터에 민감한 시험선 선택 | 조건부 채택: https://doi.org/10.1016/j.precisioneng.2022.11.005 ; https://doi.org/10.1016/j.precisioneng.2024.04.015 |
| 양자소자 제작·현미경 계량 | AFM과 광학영상의 독립 비교, 기준 표준의 제작 변동과 스케일 불확도 분리 | 채택: https://doi.org/10.1364/OPTICAQ.502464 |
| 실험역학 DIC | 부분픽셀 위상·노이즈·공간분해능을 참조 이동 이력으로 검증 | 조건부 채택: https://doi.org/10.1016/j.dib.2022.108156 ; https://doi.org/10.1007/s11340-021-00806-6 |
| 의료 영상 품질보증 | 화면 위치별 왜곡 지도와 서비스/소프트웨어 변경 후 재검증 | 채택: https://doi.org/10.1002/acm2.13843 |
| 임상 진단통계 | 카메라가 불량으로 판단한 것만 정밀 측정할 때 생기는 검증 선택편향 | 채택: https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 기계학습 | 분포 이동 중 예측구간의 실제 포함률 감시 | 조건부: https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://www.jmlr.org/papers/volume25/22-1218/22-1218.pdf |
| 운영연구·계량기관 | 불완전한 검사, 교정 간격 및 정비 의사결정의 경제적 가치 | 조건부 채택: https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1016/j.ress.2024.110057 ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |

판정 표기: [확립] 수학적 결과 또는 명시된 조건의 이론; [관행] 기관 지침·실무 절차; [조건부] 실험 장치 또는 가정에 한정된 결과; [논쟁/주의] 방법의 한계나 잘못된 전이; [제안] TAKT에서의 설계·시험 계약. not found는 이번 공개 검색에서 확인하지 못했다는 뜻이며 부재의 증명은 아니다.

가정: 단일 카메라의 평면 길이, 알려진 검사 대상 면/끝점, 기계적 높이와 영상 획득 조건 기록 가능, 시간 간격 Δt는 공장 모델에서 정한다. 길이 mm, 미세 오차 μm, 시각 s, 온도차 K, 영상 px. 제품/카메라/교정 추정치/검사자원/정비 사건의 상태 소유자는 다르다. 공장판 내부 설명은 01-FACTORY-SIM-BRIEF.md 및 02-COMMON-ENGINE-BRIEF.md에 따른 설계 배경이며 외부 연구 수치가 아니다. 실제 렌즈, 제품 공차, 카메라 검사 시간, 독립 교정 이력은 미제공이다. 따라서 본 보고서의 예제 허용치와 시험 일정은 제안일 뿐이다.

## 1. (a) 계측 경계 — 실험역학, 현미경, 진단검사에서 가져올 관측 설계

### 1.1 계기의 출력을 제품 진실로 대체하지 않는다

[제안] 물리적 대상 길이 L, 카메라의 순간 실제 파라미터 θ, 마지막으로 소프트웨어에 저장한 교정 추정치 θ̂, 관측된 길이 Y, 독립 기준 측정 R을 각각 관리한다. 교정은 θ̂를 바꿀 수 있지만 그 자체가 L을 바꾸지는 않는다. 검사 레시피 변경은 조명·에지 검출·검사 대상의 선택을 바꾼다. 생산 설비에 별도 개입을 했을 때만 해당 제품 생성 과정에 인과 효과를 부여한다. 이 구분의 경험적 근거는 서로 다른 계측 원리의 비교와 계기 상태 변화 사례다: Copeland et al. (2024), https://doi.org/10.1364/OPTICAQ.502464 ; Lu et al. (2023), https://doi.org/10.1002/acm2.13843 .

| 측정량 | 별도로 확보해야 할 관측 | 이웃 분야에서 가져오는 원칙 |
|---|---|---|
| 객체면 픽셀 스케일 s_x,s_y (mm/px) | 인증된 거리/격자 좌표를 다양한 방향에서 촬영하고 길이와 영상 차이를 저장; 기준 표준의 열팽창 및 공통 스케일 불확도도 기록 | 현미경의 명목 배율에 의존하지 않음: https://doi.org/10.1364/OPTICAQ.502464 |
| standoff Z (mm) | 교정된 Z 스테이지·거리계, 원점 및 카메라 투영 중심 정의, 기울기와 별도 기록; 여러 Z에서 동일 기준기의 동일 길이 측정 | 3D 광학 시험에서 모델에 민감한 위치·거리 선정: https://doi.org/10.1016/j.precisioneng.2022.11.005 |
| 왜곡 및 잔차 지도 D(u,v) (px 또는 mm, 좌표계 명시) | 동일한 독립 기준기를 시야 내 여러 위치·방향에 배치, 원래 좌표와 보정 후 오차를 함께 저장 | NIST의 현미경 위치별 보정; 의료 영상의 공간적 QA: https://doi.org/10.1364/OPTICAQ.502464 ; https://doi.org/10.1002/acm2.13843 |
| 에지 국소화 q (px), σ_e (px) | 고정 기준물 반복 프레임, 독립 참조 스테이지의 부분픽셀 이동, 조명/노출/초점 변화 | DIC에서 부분픽셀 이동과 영상 노이즈를 따로 검증: https://doi.org/10.1016/j.dib.2022.108156 |
| 기준값 R (mm), u_R (mm) | 참조 기관/장비, 추적성, 포함확률, 공분산, 실제 참조 위치 및 측정 온도 | AFM–광학현미경 비교의 공통 스케일 항 분리: https://doi.org/10.1364/OPTICAQ.502464 |
| 검사 계획·정비 | 어떤 부품이 실제 참조 측정되었는지, 선정 확률, 조치·시작/완료·교정 버전, 가용 자원 및 후속 측정 | 임상 검증 선택편향 및 재교정 간격 지침: https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |

위의 구체적인 필드와 저장 방식은 본 보고서의 구현 제안이다. 카메라 노출 중 이동·진동, 비평면, 초점 이탈 및 서로 다른 에지 정의는 경계 밖 상태로 구분한다. 이 경우 결과를 생성할 수 있다는 것과 정확한 길이로 사용할 수 있다는 것을 분리한다.

### 1.2 실험역학에서 가져오는 부분픽셀 시험

Alberto Baldi, Francesco Santucci, Francesco Bertolino (2022), *Experimental image dataset for validation of the noise-induced bias that affects Digital Image Correlation*, Data in Brief 42, 108156. https://doi.org/10.1016/j.dib.2022.108156 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9046951/ . DIC는 영상 패턴의 위치·변위를 추적한다. 이 연구는 제어한 이동과 영상 노이즈를 교차시킨 자료를 공개한다. Reu et al. (2022), *DIC Challenge 2.0*, Experimental Mechanics, https://doi.org/10.1007/s11340-021-00806-6 ; https://www.nist.gov/publications/dic-challenge-20-developing-images-and-guidelines-evaluating-accuracy-and-resolution-2d 는 알고리즘의 정확도뿐 아니라 공간 분해능의 교환관계도 평가한다.

[제안·유도] 에지 위치 q를 추정하는 작은 영상 패치에서, 밝기 모델 I(u-q)와 독립 등분산 Gaussian 밝기 오차를 가정하면 위치의 Fisher 정보와 이상적인 분산 하한은

$$
\mathcal I_q=\frac{1}{\sigma_I^2}\sum_{j=1}^{m}[I'(u_j-q)]^2,
\qquad
\operatorname{Var}(\widehat q)\ge \mathcal I_q^{-1}.
$$

u_j,q는 px, I 및 σ_I는 DN(디지털 밝기 단위), I'는 DN/px, 정보량은 px⁻². m은 이용한 표본 수이다. 배경·대비·블러 폭도 함께 추정하면 전체 정보행렬 역행렬의 위치 성분을 사용해야 한다. 픽셀 노이즈 상관, 포화, 잘못된 에지 모델, 반사에 의한 위치 이동이 있으면 이 간단한 하한은 달성 성능이 아니다. 본 유도는 Gaussian likelihood에 대한 수학적 결과이며 위 DIC 연구가 카메라 끝점에 대해 이 정확도를 보장한다는 의미가 아니다.

부분픽셀 위상에 따라 반복되는 잔차를 시험할 때 다음 작은 주기 모형을 후보로 둔다.

$$
b_e(\varphi,c)=a_0(c)+a_1(c)\sin(2\pi\varphi)+a_2(c)\cos(2\pi\varphi),\quad
\varphi=q-\lfloor q\rfloor.
$$

b_e와 a_i는 px, 위상 φ는 무차원, c는 대비/블러/노출 조건이다. 독립 참조 스테이지의 이동으로 위상을 바꾸고 반복 촬영한다. DIC의 공개 이동 자료는 이 설계의 근거이지 에지 검출기의 a_i를 직접 제공하지 않는다. 주기항을 넣지 않은 모형과 홀드아웃 예측 성능으로 비교하고 유의미한 이득이 없으면 제거한다. 에지마다 같은 공통 위치 편향을 넣어 길이오차를 이중 계산하지 않는다. 근거: https://doi.org/10.1016/j.dib.2022.108156 ; https://doi.org/10.1016/j.optlaseng.2022.107012 .

## 2. (b) 관측 지배식, 식별 가능성, 감도 시험

### 2.1 기하를 유지하면서 오차의 원인을 식별할 수 있게 한다

기존 보고서의 투영식을 사용한다. 본 절은 그 식을 다시 개발하는 것이 아니라 시험에서 어떤 항을 분리할 수 있는지 다룬다. 로봇 비전의 Annika Hagemann, Michael Knorr, Holger Janssen, Christoph Stiller (2022), *Inferring Bias and Uncertainty in Camera Calibration*, International Journal of Computer Vision 130, 17–32 (온라인 2021), https://doi.org/10.1007/s11263-021-01528-x ; https://arxiv.org/abs/2107.13484 는 교정의 체계적 편향 및 불확도를 구분해 추정하는 방법을 제시한다. 이 문제의 요지는 fitting residual이 작다는 사실만으로 투영 모델의 편향이 작다고 할 수 없다는 점이다. Hagemann, Knorr, Stiller (2022 관련 기록), *Modeling dynamic target deformation in camera calibration*, https://publikationen.bibliothek.kit.edu/en/1000144247 ; https://doi.org/10.48550/arXiv.2110.07322 는 움직이는 교정 대상의 변형까지 모형에 반영하는 접근을 연구한다. 기준판의 오차가 카메라 파라미터로 흡수되는 문제와 연결된다.

[제안·유도] 교정 평면의 두 끝점 P_1,P_2를 실제 카메라 함수 F_θ로 영상에 보낸 뒤 저장 교정값으로 역투영한다.

$$
m_i=F_{\theta}(P_i)+b_{e,i}+\epsilon_i,\qquad
Y=\|G_{\widehat\theta}(m_2)-G_{\widehat\theta}(m_1)\|_2,\quad
L=\|P_2-P_1\|_2 .
$$

P_i와 G 출력은 mm, m_i,b_e,i,ε_i는 px 벡터. θ의 구성은 픽셀 단위 초점거리, 위치/자세, 무차원 왜곡계수 등이며 θ̂는 그 추정치다. F는 원근 투영과 왜곡을 포함, G는 평면에 제한된 역변환이다. 실제 대상 높이와 저장 높이가 다르면 그 차이도 모델의 독립 입력으로 둔다.

정면 평면, 왜곡 제외, 동일 초점의 국소 근사에서 n=f L/Z, 저장 스케일 s_0=Z_0/f_0을 사용하면

$$
Y=s_0 n=L\frac{f}{f_0}\frac{Z_0}{Z},\qquad
\frac{\delta Y}{L}\simeq \frac{\delta f}{f_0}-\frac{\delta Z}{Z_0}.
$$

f,f_0는 px, Z,Z_0는 mm, n은 px, Y,L은 mm. 이 식의 미분에서 동일 Z의 표준 하나로 f의 변화와 Z의 변화를 분리할 수 없음을 알 수 있다. 실제 길이 변동까지 자유롭게 두면 식별 불가능성이 더 커진다. 따라서 기계적 Z의 독립 측정 또는 복수 높이 시험이 필요하다. 이 결과는 식의 대수적 귀결이며 로봇 교정 연구의 편향 구분 원칙과 부합한다. https://doi.org/10.1007/s11263-021-01528-x .

또 다른 이웃 분야의 방향은 영상만으로 카메라 파라미터를 추정하는 연구다. Hagemann et al. (2023), *Deep Geometry-Aware Camera Self-Calibration from Video*, ICCV, pp.3438–3448, https://openaccess.thecvf.com/content/ICCV2023/html/Hagemann_Deep_Geometry-Aware_Camera_Self-Calibration_from_Video_ICCV_2023_paper.html 는 기하 기반 자기교정을 영상과 결합한다. [논쟁/주의] 영상에서 절대 스케일을 확인하지 않은 자기교정은 인증 길이를 제공하지 않는다. 핀홀 투영은 모든 3D 좌표와 병진을 같은 배수로 바꾸어도 정규화 좌표가 유지되기 때문이다. 움직임이 제한된 고정 카메라의 생산 영상에서 학습 모델이 교정 상태를 스스로 승인하도록 해서는 안 된다. 이 연구의 전이 대상은 보조 진단이며 추적성 대체가 아니다.

### 2.2 NIST의 모델 민감 시험선 — 기존의 고정 위치 표준을 확장

Jaganmohan, Muralikrishnan, Lee, Ren, Icasio-Hernández, Morse (2023), *VDI/VDE 2634-1 performance evaluation tests and systematic errors in passive stereo vision systems*, Precision Engineering 79, 310–322, https://doi.org/10.1016/j.precisioneng.2022.11.005 ; https://www.nist.gov/publications/vdivde-2634-1-performance-evaluation-tests-and-systematic-errors-passive-stereo-vision . CMM으로 옮긴 패턴을 이용하여 스테레오 기하 모델의 체계오차를 시험선 길이오차에서 드러내는 방법을 연구한다. 논문의 모델 파라미터 수는 26, 후보 시험선은 31,626, 비교한 지침 시험선은 42이며 Table 3/4와 Figs.5–8이 핵심이다. 두 카메라의 CCD 2448×2048, 픽셀 피치 3.45 μm, 렌즈 12 mm, 약 690 mm 카메라 간 거리 및 약 45° 광축 배치라는 해당 장치의 조건이다. https://www.sciencedirect.com/science/article/pii/S0141635922002318/pdf (공개 검색 추출에서 확인; 전문 PDF의 직접 접근 제한, 세부 표 전체 미검산).

Icasio-Hernández et al. (2024), *VDI/VDE 2634-2 and ISO 10360-13 performance evaluation tests and systematic errors in structured light systems*, Precision Engineering 88, https://doi.org/10.1016/j.precisioneng.2024.04.015 ; https://www.nist.gov/publications/vdivde-2634-2-and-iso-10360-13-performance-evaluation-tests-and-systematic-errors 는 구조광 장치로 이 문제를 확장했다. ISO 시험이 특정 모델 오차에 더 민감하더라도 모든 파라미터에 항상 충분히 민감하지는 않음을 분석한다. 두 논문은 해당 3D 시스템의 실험·모델 비교이며 본 평면 카메라의 ISO 인증 근거가 아니다.

[제안] 우리 장치의 후보 시험선 i마다 예상 길이 잔차 h_i(θ)와 다음 행을 계산한다.

$$
J_{ij}=\frac{\partial h_i}{\partial\theta_j},
\quad
A=W^{1/2}JS,\quad
\mathcal I=A^T A .
$$

h_i는 mm, J_ij는 mm/(θ_j 단위), S는 각 파라미터의 사전 설정된 교란 규모를 대각에 둔 행렬(각 θ_j 단위), W는 참조와 계기 잔차의 공분산 역행렬(mm⁻²)이며 A와 I는 무차원이다. 서로 다른 단위의 파라미터에 대해 무척도 J의 조건수를 그대로 최적화하지 않는다. 후보 길이·방향·화면 위치·높이의 조합을 만든 뒤 제한된 시간으로 다음 조건을 충족하는 집합 \mathcal T 를 선택한다.

$$
\mathcal T^*=\arg\max_{|\mathcal T|\le B}
\log\det(\lambda I+\mathcal I_\mathcal T).
$$

B는 이용 가능한 시험선 수, λ>0은 수치적 정칙화 상수, I는 단위행렬이다. D-optimal 성격의 제안으로, 가장 약한 방향의 감도도 별도로 최소 특이값으로 검사한다. 정칙화만으로 관측 불가능한 방향을 관측했다고 선언하지 않는다. 예컨대 중앙의 짧은 수평선만 있으면 방사 왜곡 또는 화면 바깥의 왜곡을 판별할 정보가 부족할 수 있다. 긴 대각선과 서로 다른 높이·방향을 포함하고, 최종 성능은 선택에 사용하지 않은 독립 시험선으로 확인한다. 설계 후 목표 파라미터별 민감도, 예상 표준오차, 제외된 후보를 저장한다. 근거는 위 두 NIST 논문이며 목적함수는 본 보고서의 전이 제안이다.

실제 시험선은 교정된 물리 공간 안에서 선택하고, 양 끝점이 지원 FOV를 벗어나거나 대상이 비평면이면 선택하지 않는다. 계산 감도만 높고 실제 참조 측정의 불확도가 더 큰 시험선은 W에 의해 평가를 낮춘다. 특정 장치의 최적 시험선 수·최소 특이값 기준: not found. 제품 공차와 시험 예산으로 사전 계약한다.

### 2.3 반복성과 계기 상태를 구분하는 시간 모형

계량기관의 OIML D 10:2022 / ILAC G24:2022, *Guidelines for the determination of recalibration intervals of measuring equipment*, https://www.oiml.org/en/files/pdf_d/d010-e22.pdf , §4.8–4.10, §6.2–6.6은 교정 이력, 중간 점검, 관리도, 사용시간, in-service checking 및 통계적 접근을 교정 간격의 근거로 다룬다. 중간 점검은 그 점검이 보지 못하는 파라미터에 대해서는 보증하지 못하며 점검 표준도 관리해야 한다. [관행] 고정 달력 주기만 유일한 방식으로 강제하지 않는다. 해당 문헌은 권고 지침이며 모든 장치에 같은 교정 주기를 부과하지 않는다.

[제안] 이미 기하 보정한 국소 모형에서, 기준 길이 j의 차이 d를 다음처럼 표현한다.

$$
d_{jt}=Y_{jt}-R_{jt}=
L_j b_t+L_j g_Z(Z_{jt}-Z_0)+\psi(p_{jt},\phi_{jt},L_j)^T\beta+
b_{\rm edge}(c_{jt})+\epsilon_{jt}-\eta_{jt}.
$$

L_j,R,Y,d는 mm; b_t는 시간 의존 잔여 배율 편향(무차원), g_Z는 mm⁻¹, Z는 mm; p는 정규화 위치, φ는 방향(rad); ψ는 무차원 공간 기저, β는 mm 단위 계수; b_edge와 ε,η는 각각 에지 편향, 빠른 계기 반복 오차, 참조 오차(mm). ψ에는 이미 기하 모델로 보정한 변형을 다시 넣지 않는다. R이 독립 측정값이고 참조오차 η가 반복 간 공통일 수 있다는 점을 보존한다.

느린 상태의 선택지는 랜덤워크 외에 평균회귀 OU(Ornstein–Uhlenbeck) 축약식이다.

$$
b_{k+1}=\rho b_k+(1-\rho)b_\infty(T_k,u_k)
+\sigma_\infty\sqrt{1-\rho^2}\xi_k,\qquad
\rho=e^{-\Delta t/\tau}.
$$

Δt,τ는 s; b,b_∞,σ_∞는 무차원; ξ는 독립 표준정규. b_∞는 온도 T와 사용상태 u의 함수, τ>0은 완화 시간. 위 식은 해당 OU 가정의 구간 내 상수 입력에 대한 정확 이산 갱신이다. 온도·상태에 따른 함수 형태는 교정 실험을 통해 정하며 일반 카메라의 OU 계수는 not found. 랜덤워크 대안은 Δb=vΔt+√(qΔt)ξ, v는 s⁻¹, q는 s⁻¹ (b²/s)이다. 두 모형은 겉보기 반복성만으로 결정하지 않는다.

[유도] 같은 길이의 기준물, 동일 온도 및 조건, 개입 없는 구간에서 길이 단위 잔차 x(t)의 시간 간격별 반분산을 계산한다.

$$
\widehat V(\ell)=\frac{1}{2N_\ell}\sum_{(i,j)\in\mathcal P_\ell}
[x(t_j)-x(t_i)]^2 .
$$

ℓ는 s 단위 지연, \mathcal P_ℓ은 해당 지연 구간의 관측쌍, N_ℓ은 쌍 수, V는 mm². 추세를 제거하고 독립 반복성 오차의 분산이 σ_r²이며 느린 상태가 길이 단위 랜덤워크(q_L mm²/s)라면 E[V(ℓ)]=σ_r²+q_L ℓ/2이다. 정상 OU 상태라면 E[V(ℓ)]=σ_r²+σ_d²(1-e^{-ℓ/τ}). 공통 참조 오차는 같은 표준·조건의 차분에서 상쇄될 수 있으나 서로 다른 참조나 열이력이면 그렇지 않다. 시간차가 큰 쌍을 무조건 독립 표본으로 보지 않는다.

이것은 상태모형 선택을 위한 본 보고서의 수학적 시험이다. 지침이 OU를 지정한 것이 아니다. 관측된 온도, 전원 켜진 시간, 실제 검사 횟수 또는 사용시간, 달력 시간을 별도로 보관해야 위 모형을 시험할 수 있다. 지침의 근거: https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

[제안] 기준물 관측이 도착할 때만 상태의 추정치를 갱신한다. 선형화한 참조 관측의 예측오차 ν_t=d_t-\widehat d_{t|t-1}, 예측분산 S_t(mm²), 정규화 혁신 NIS=ν_t²/S_t (무차원)를 감시한다. 추정기는 실제 숨은 상태를 직접 읽지 않는다. 생산 부품의 Y만으로 계기 편향을 보정하면 공정 변화 자체를 제거해 버릴 수 있으므로 독립 참조가 없으면 보류한다. 이 상태 추정 구조는 제안이며 특정 장비의 q,τ, NIS 경계 및 센서 상관계수: not found.

## 3. (c) 2021–2026에 보고된 수치와 운전 한계

다음은 기존 일반 조사에서 사용하지 않은 대표 사례들이다. 물리량이 다른 숫자를 한 범위에 합치거나 공장 카메라의 운영 기본값으로 사용하지 않는다.

| 출처/수치 위치 | 보고 수치와 조건 | 전이 가능성 |
|---|---|---|
| Copeland et al. (2024), Optica Quantum 2(2), 72–84, Figs.2–5, Table 1 | 명목 배율의 스케일 오차 3.1%; AFM 참조 피치 평균 5000.71 ± 0.54 nm(스케일 불확도 포함); AFM 분해능 <0.1 nm, 스케일 상대 불확도 약 10⁻⁴, 68% 포함확률의 보고 조건. https://doi.org/10.1364/OPTICAQ.502464 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11089896/ | 명목 배율의 사용 금지, 공통 스케일과 위치별 편향 분리. nm 정확도는 산업 카메라 기본값 아님 |
| Baldi et al. (2022), Data in Brief 42, 108156, §2, Figs.1–3 | 0.9× 텔레센트릭, 센서 피치 7.4 μm, 물체면 약 8.2 μm/px; HeNe 파장 632.8 nm와 1/100 fringe 가정에서 간섭계 이동 분해능 3.16 nm; 약 0.2 μm 간격 이동, 시퀀스 46 프레임. https://doi.org/10.1016/j.dib.2022.108156 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9046951/ | 부분픽셀 실험의 설계. 분해능≠확장불확도, DIC 위치오차≠에지 길이오차 |
| Malakhov, Kelemenová, Kelemen (2026), Applied Sciences 16(15), 7439, Table 2 | 1×에서 선형/원형 표준에 의한 스케일 0.006099/0.005874 mm/px, 3×에서 0.200 mm 특징의 해당 값 0.001813/0.001953 mm/px. https://doi.org/10.3390/app16157439 ; https://www.mdpi.com/2076-3417/16/15/7439 | 스케일을 표준의 형태 및 측정 레시피와 함께 저장. 이 차이를 보편적 렌즈 왜곡률로 해석하지 않음 |
| 같은 연구 Fig.11 및 본문 | 1×/2×에서 대략 7 μm 확장불확도, 4×에서 약 4.8–5 μm. 독립 비교에 1.00504, 1.29999, 1.50007 mm 게이지 블록 사용; 표준에 ±1 μm, 블록에 ±0.20 μm, 현미경에 ±4–6 μm의 MPE 기재. https://www.mdpi.com/2076-3417/16/15/7439 | MPE를 인증값 불확도와 동일시하지 않음. 다른 배율에 자동 외삽하지 않음 |
| Liu, Fan, Zhang, Tian, Li (2026), Measurement 282, 122038, 공개 초록/검색 추출 | 10개 참조점 초기화, 400개 이상 평가점, 기울기 8.9°,18°,27°,44.5°,55.5°,65° 및 10×10 cm 격자 셀을 이용한 여러 조건; 98.6–99.3% 허용 범위 내, 평균 절대 편차 <0.03 mm라는 저자 보고. https://doi.org/10.1016/j.measurement.2026.122038 | 심하게 기울어진 평면에서 별도 참조점/재구성 필요. 허용오차 분모·독립 인증서·불확도 전체 예산 직접 검증: not found |
| Lu et al. (2023), JACMP 24, e13843, Tables 2A/2B | 의료 MRI의 위치별 왜곡 크기 평균: 중심 반경 100 mm 범위 0.44±0.18 mm, 200 mm 범위 0.84±0.45 mm. 연구는 2016–2022 장비 이력 14대(한 이상 장비 제외 후 비교 13대)를 다룸. https://doi.org/10.1002/acm2.13843 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9859981/ | 위치·장비별 품질보증이라는 방법만 채택. 자기장 왜곡과 카메라 렌즈 왜곡은 다른 물리량 |
| Walker et al. (2022), JACMP e13735 | MRI 왜곡 실험에서 최대치가 측정 방법과 범위에 따라 2.2–19.4 mm, 적용 가능 반경 약 17–22 cm라는 해당 연구 조건. https://doi.org/10.1002/acm2.13735 | 평균 또는 중앙의 값만으로 주변부를 승인하지 않음. 수치는 카메라와 무관 |

[논쟁/주의] Malakhov et al.의 공개 검색에서 확인되는 Eq.(19)에는 0.20/√3=0.155 μm라는 표기가 있다. 산술적으로 0.20/√3≈0.11547 μm이므로 일치하지 않는다. 표준불확도의 계산인지 원문 오기인지, 해당 값이 후속 합성 예산에 어떻게 쓰였는지 원자료 전체로 재검산하지 못했다: not found. 이 불일치를 숨기지 않고 해당 불확도 예산의 운영 채택은 보류한다. https://www.mdpi.com/2076-3417/16/15/7439 .

### 3.1 계수 레지스트리: 무엇을 실제로 사용할 수 있는가

| 모델 계수 | 출판물에서 얻은 증거 | 등록 상태 |
|---|---|---|
| s_0 (mm/px) | DIC의 약 0.0082 및 현미경의 위 스케일 값은 서로 다른 장치의 조건부 값. https://doi.org/10.1016/j.dib.2022.108156 ; https://doi.org/10.3390/app16157439 | 문헌 재현 fixture만. 실제 장치의 범위: not found |
| g_Z (mm⁻¹) | 핀홀의 국소 -1/Z_0은 위 식의 미분. 실제 텔레센트릭 잔류 값과 높이 범위는 장치 의존 | 전이 가능한 독립 측정 수치: not found |
| 왜곡계수 및 β (mm) | Hagemann의 모델 편향과 NIST의 민감 시험은 계수·실험 설계 필요성을 보인다. https://doi.org/10.1007/s11263-021-01528-x ; https://doi.org/10.1016/j.precisioneng.2024.04.015 | 우리 장치와 호환되는 범용 k_i, 위치 잔차 지도: not found |
| a_0,a_1,a_2,σ_e (px) | DIC의 독립 이동 실험은 적합한 측정법을 제공하나 실제 에지 검출기의 계수가 아니다. https://doi.org/10.1016/j.dib.2022.108156 | 보편 범위: not found |
| τ (s), q (s⁻¹), σ_∞ (무차원) | 재교정 지침은 이력·중간 점검을 권고한다. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf | 계량기관 지침이 OU/RW를 규정하지 않음; 범용 수치: not found |
| 유지보수 소요시간 D (s), 개입 후 상태변화 | MRI 서비스 전후 사례, OR 모델의 불완전 검사 고려. https://doi.org/10.1002/acm2.13843 ; https://doi.org/10.1016/j.ress.2024.110057 | camera-specific paired duration/effect: not found |

### 3.2 운전 영역은 파라미터의 정당화 영역이다

[제안] 검증된 FOV의 위치, 양 끝점 간 길이·방향, Z·기울기, 조명·에지 형태, 온도·시간·교정 버전, 노출 중 이동을 지원영역 E로 정의한다. 이 범위에서만 길이와 예측구간을 일반적인 검사 결과로 취급한다. 지원영역 밖의 예측은 별도의 상태로 반환한다. NIST의 민감 시험, DIC의 해상도–노이즈 시험 및 MRI 공간 QA가 이 설계의 실증적 근거다. https://doi.org/10.1016/j.precisioneng.2022.11.005 ; https://doi.org/10.1007/s11340-021-00806-6 ; https://doi.org/10.1002/acm2.13843 .

다음 경우 낮은 차수의 관측식은 실패할 수 있다: 대상이 비평면, 이미지 에지가 실제 길이의 정의와 다름, 자동초점/줌/해상도 변경으로 교정 버전 불일치, 심한 기울기로 좌표 역변환의 조건 악화, 왜곡 지도 지지영역 바깥, 열이력이 단일 온도 함수로 설명되지 않음, 에지 신호가 포화·가려짐·비대칭임. 이 항목들은 사전 검증할 물리·수학 가정 또는 설계상의 중단 조건이다. 실제 최대 기울기, 초점·온도·높이 및 대비의 범용 안전 경계: not found. Liu의 65° 결과를 모든 카메라의 허용각으로 선언하지 않는다. https://doi.org/10.1016/j.measurement.2026.122038 .

## 4. (d) 공개 기준물·복수 위치·독립 참조 데이터의 새 후보

### 4.1 가장 강한 신규 사례: 광학현미경과 AFM의 추적 가능한 길이 비교

C. R. Copeland, A. L. Pintar, R. G. Dixson, A. Chanana, K. Srinivasan, D. A. Westly, B. R. Ilic, M. I. Davanco, S. M. Stavis (2024), *Traceable localization enables accurate integration of quantum emitters and photonic structures with high yield*, Optica Quantum 2(2), 72–84. https://doi.org/10.1364/OPTICAQ.502464 ; https://www.nist.gov/publications/traceable-localization-enables-accurate-integration-quantum-emitters-and-photonic ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11089896/ ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=931906 .

이 논문은 영상 내 위치 오차와 기준 표준의 제작 오차를 구분하려고 AFM과 광학현미경(OM)을 비교한다. 기준은 미세가공한 aperture array이며 추적 가능한 1차원 격자로 AFM 스케일을 연결하고 스캔 왜곡을 보정한다. 아래 숫자는 본문/Fig.2–5 및 Table 1의 보고값으로 해당 실험에 한정된다.

| 자료 위치 | 실제 확인 내용 |
|---|---|
| Fig.2, 관련 본문 | 왼쪽 열과 아래쪽 행의 22개 인접 aperture pair를 AFM으로 측정(21 pair는 3회, 1 pair는 2회). 전체 배열은 최적 초점 부근에서 1,000장 광학 영상 수집. |
| Fig.3(b–d) | 스케일 및 위치 의존 오차를 단계적으로 보정한 지도. |
| Fig.4 | AFM과 OM의 pair 간격 분포 및 평균·68% 구간 비교. |
| Table 1 | 통계·공통 계량 성분 분리. AFM 평균 피치 5000.71±0.13 nm는 스케일 항 포함 전, 포함 후 5000.71±0.54 nm. |
| 본문 대각선 비교 | 반대편 두 코너의 거리: AFM에서 22개 거리의 합으로 구성한 경로 기반 대각선 77792.76±1.94 nm, OM 직접 비교 77792.36±0.82 nm. 공통 스케일 불확도를 제외한 비교라는 조건이 붙음. |
| Fig.5, Fig.6 | 위치별 불확도 지도 및 극저온 환경의 보정 사례. |
| 보충자료 | Table S1의 pair 자료 및 Table S2의 스케일 불확도 구성에 대한 안내 확인. 보충자료 실제 파일의 개별 행과 해시: not found. 논문 data availability는 합리적인 요청에 따른 원자료 제공을 안내하며, 프레임별 원시 자료의 공개 다운로드: not found. |

모든 항목의 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC11089896/ ; https://doi.org/10.1364/OPTICAQ.502464 .

대각선 비교 차이를 OM−AFM 방향으로 계산하면 -0.40 nm이다. 이것은 보고된 두 평균의 단순 차이이며 절대 정확도 승인값이 아니다. 두 방법이 스케일의 공통 불확도 성분을 공유하면 그 차이가 작아도 독립 절대 스케일 검증에는 부족하다. 불확도 성분의 공분산을 모르는 상태에서 독립이라는 가정으로 단순 제곱합하여 인증하는 것도 피한다.

[조건부] 양자소자 연구에서 여러 제작 표준 사이의 피치 변동을 따로 분석한다는 점이 중요하다. 동일 논문의 여러 배열 분석에서는 평균 피치 4999.80±0.98 nm, 제작 표준편차 2.70 nm, 68% 예측범위 4997.42–5002.13 nm를 보고한다. 이 물리적 제작 변동은 계기의 반복성이나 교정 스케일과 동일한 양이 아니다. https://doi.org/10.1364/OPTICAQ.502464 .

판정: A 후보(공개 논문 수준의 강한 추적성·다중 위치 근거), 실제 데이터 파일 전체는 미확보. 미세현미경의 불확도와 우리 산업 카메라의 길이 불확도가 같다고 간주하지 않는다. 구현할 것은 동일한 독립 원리의 비교, 공유 스케일 성분, 위치 지도의 구조다.

### 4.2 공개 원영상 + 참조 이동의 부분픽셀 데이터

Baldi, Santucci, Bertolino (2022), Data in Brief 42, 108156. 논문 https://doi.org/10.1016/j.dib.2022.108156 ; 데이터 저장소 https://data.mendeley.com/datasets/2423jdt345/1 ; 데이터 DOI https://doi.org/10.17632/2423jdt345.1 ; 상세 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9046951/ .

공개 데이터 설명의 구조:

| 항목 | 위치 및 의미 |
|---|---|
| 실험계 | §2.1 및 Figs.1–2: 텔레센트릭 영상과 이동 스테이지, strain-gauge 신호를 간섭계로 교정 |
| 노출 조건 | 디렉터리 1000, 200, 50; 노출 조건별 시퀀스 |
| 반복 평균 조건 | 하위 디렉터리 x1, x2, x4, x8: 각각 1,2,4,8회 영상 평균 |
| 이미지 | 헤더 없는 1600×1200 grayscale 8-bit .bin; row-major. 논문은 첫 바이트의 특수값도 설명 |
| 참조 입력 | .um 및 .px 파일의 한 열 이동값; 첫 번째 원점 영상은 별도이며 실제 이동 간격은 명목 간격과 다름 |
| 길이 환산 | 저자 비교에서 물체면 스케일 약 8.23 μm/px. 독립 인증 길이로 간주하지 않고 동일 변위의 단위 변환에 주의 |
| 계측 불확도 | HeNe 간섭계의 조건과 분해능은 보고됨. 완전한 확장불확도·인증서 및 공분산 행렬: not found |

근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC9046951/ ; https://data.mendeley.com/datasets/2423jdt345/1 . 공개 설명 및 파일 제공처를 확인했으나 이번 조사에서 원영상과 .um 원시 행을 내려받아 실제 계산하지 않았다. 판정: B(변위·부분픽셀 반복성/편향 검증), 평면 절대 길이 및 FOV 전체 왜곡과 교정 시간 이력의 승인에는 부족.

DIC 자체는 점 또는 패턴의 이동을 추정하는 방식이므로 에지 길이 측정으로 그대로 치환하지 않는다. 참조 이동이 주어졌을 때 영상 알고리즘의 출력 편향을 검증하는 독립 하위 시험으로 사용한다. 이 자료의 기술적 분석 연구: https://doi.org/10.1016/j.optlaseng.2022.107012 . DIC Challenge 2.0도 정확도/공간 분해능 비교용 후보이며, 절대 길이 인증서와 우리 목적의 원시 좌표·시간 이력은 not found. https://doi.org/10.1007/s11340-021-00806-6 .

### 4.3 최근 2026년 평면 측정 데이터 공개처 및 교정 표준 비교

Liu, Fan, Zhang, Tian, Li (2026), Measurement 282, 122038, https://doi.org/10.1016/j.measurement.2026.122038 . 논문의 공개 검색 추출에서 기울기 및 높이 변화의 평가를 확인했다. 관련 공개 GitHub 데이터 저장소 https://github.com/lwl81839-commits/elsevier 의 실제 루트 목록을 GitHub 읽기 기능으로 확인했다.

- 예시 이미지: https://github.com/lwl81839-commits/elsevier/blob/main/27_830_0.jpg
- 예시 이미지 묶음: https://github.com/lwl81839-commits/elsevier/blob/main/3_1.jpg 에서 https://github.com/lwl81839-commits/elsevier/blob/main/3_9.jpg
- 원시 데이터/코드로 보이는 ZIP: https://github.com/lwl81839-commits/elsevier/blob/main/%E8%AE%BA%E6%96%871%E6%95%B0%E6%8D%AE%E4%BB%A3%E7%A0%81.zip (목록에서 360460 bytes, blob SHA f63443de022c36076fc237632e4028873786b160).
- 실험 전체의 실제 기준점 좌표, 카메라/스테이지 교정성적서, 참조 길이의 개별 표준불확도, ZIP 내부 파일명 및 행, 위치별 잔차, 시간 이력: not found. 이번 조사에서 ZIP의 바이너리 내용을 열어 확인하지 못했다. 논문과 저장소의 각 파일 대응도 완전 검증하지 못했다.

따라서 공개 목록은 실제로 확인되었으나 원시표를 읽었다고 주장하지 않는다. 적합한 매니페스트가 확보되면 복수 기울기의 홀드아웃 후보가 된다. 판정: B 후보(자세/높이 변화), 추적성 미확정.

Malakhov, Kelemenová, Kelemen (2026), Applied Sciences 16(15), 7439, https://doi.org/10.3390/app16157439 ; https://www.mdpi.com/2076-3417/16/15/7439 . Table 2의 배율별 교정 스케일, Fig.11의 불확도 결과, 독립 블록 비교 수치를 §3에 정리했다. 이 연구의 배율별·표준 형태별 비교는 검증 fixture의 measurand 정의를 바꾸면 결과가 달라질 수 있다는 조건부 증거다. 각 블록의 이미지 좌표, 프레임별 원자료, 독립 인증서, 위 산술 불일치의 원자료 확인은 not found. 완전한 원자료가 없는 상태에서는 새로운 불확도 계수를 운영 승인하지 않는다.

### 4.4 의료 영상의 위치별 QA와 개입 이력

Lu et al. (2023; 온라인 2022), Journal of Applied Clinical Medical Physics 24, e13843, https://doi.org/10.1002/acm2.13843 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9859981/ . 치료계획용 영상의 왜곡 검증에서 여러 MRI 장치, 여러 공간 범위 및 장기간 QA를 비교한다. Table 2A/2B는 위치 범위별 왜곡 통계, Fig.5와 관련 본문은 2022년 소프트웨어 변경 후 왜곡 이상, 독립 CT 대조, 엔지니어 수정 후 재검증 사례를 제시한다. 2022년 5월 22일의 평균 왜곡이 약 2 mm로 나타났고 별도 CT 마커 비교에서 약 3 mm의 차이를 확인했으며, 수정 후 6월 17일 다시 시험했다는 해당 연구 사례다. 문제가 있는 동안 Gamma Knife 사용을 중지했다는 본문의 운용 기록은, 계측 변경을 생산성 또는 작업 가능 여부의 사건으로 기록해야 하는 이유를 보여준다. 무작위화된 개입 시험은 아니므로 소프트웨어 변경의 보편적인 인과효과 크기로 사용하지 않는다.

Walker et al. (2022), JACMP e13735, https://doi.org/10.1002/acm2.13735 ; Walker, Chlap (2023), 공개 CT/MRI 팬텀 자료 https://zenodo.org/records/7545767 . 공개 레코드의 원시 CT/MRI 자료 ZIP(약 206.3 MB) 목록은 확인했다. 바이너리 전체 다운로드 및 표준물의 인증서·참조 불확도·개입 전후 일대일 이력 확인: not found. 이 자료의 MRI 위치 왜곡은 자기장·재구성 방식에 의존하므로 카메라 파라미터로 이식하지 않는다. 전이할 것은 독립 기준과 공간별 오차를 저장하고 서비스 변경 후 적용범위를 재판정하는 운영 방식이다.

### 4.5 데이터 등급 및 충족 여부

| 신규 데이터 | 복수 위치 | 독립 참조·불확도 | 접근 확인 수준 | 적합성 |
|---|---|---|---|---|
| Copeland 2024, Fig.2–5/Table 1/S1 | 예, 배열의 위치/거리 | AFM 추적성 및 스케일 불확도 보고 | 공개 본문·그림/표 설명, S1 실제 파일 not found | 공간 오차와 공유 계량 항의 강한 후보 |
| Baldi 2022, .bin/.um | 부분픽셀 이동 | 간섭계 교정 이동, 완전 인증 불확도 not found | DOI·공개 설명·구조 확인, 실제 행 미계산 | 국소화 편향 하위 시험 |
| Jaganmohan 2023, Tables 3/4, Figs.5–8 | CMM으로 이동한 복수 시험선 | CMM 참조 사용, 상세 인증 불확도 not found | 논문·기관 요약·검색 추출 | 시험선 선택법 |
| Liu 2026, 공개 GitHub | 여러 기울기·평가점 | 독립 인증값·불확도 not found | 실제 파일 목록, 바이너리 미열람 | 자세 변화 후보 |
| Malakhov 2026, Table 2/Fig.11 | 배율/표준 형태, 정확한 위치 not found | 블록 비교·MPE, 전체 인증서 not found | 원문 검색 추출 | 레시피 교정 비교 |
| Lu 2023 및 Walker 데이터 | 공간적 팬텀 비교 | 독립 CT 대조 사례, 인증서 not found | 논문 및 별도 Zenodo 레코드 | 운영 QA 개입 방식 |

출처: https://doi.org/10.1364/OPTICAQ.502464 ; https://doi.org/10.17632/2423jdt345.1 ; https://doi.org/10.1016/j.precisioneng.2022.11.005 ; https://doi.org/10.1016/j.measurement.2026.122038 ; https://github.com/lwl81839-commits/elsevier ; https://doi.org/10.3390/app16157439 ; https://doi.org/10.1002/acm2.13843 ; https://zenodo.org/records/7545767 .

**요구한 모든 요소(복수 실제 영상 위치, 인증된 개별 길이, 참조기 불확도·공분산, 실제 시각과 개입, 원시 이미지/좌표)가 공개적으로 동시에 존재하고 이번 조사에서 읽을 수 있었던 데이터: not found.** Copeland 연구의 표와 그림은 높은 수준의 비교 근거지만 공개 원시 프레임 전체는 확인되지 않았다. 다른 후보들에서 부족한 부분을 혼합하여 하나의 실험처럼 만들지 않는다.

## 5. (e) 독립 검증 — 공개 홀드아웃과 현장 사전등록의 이중 경로

### 5.1 모델 신뢰성의 단계 구분

미국 FDA (2023), *Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions*, https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions 는 사용 맥락·의사결정 위험을 고려한 모델 신뢰성 근거를 제시한다. 별도 도구 *Threshold-Based Approach to Determining the Acceptance Criterion for Computational Model Validation*, https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation 는 수용 기준의 결정에 관한 참고 자료다. 공장 시뮬레이터의 인증 규칙은 아니며, 위험이 큰 사용에서 더 강한 독립 근거가 필요하다는 설계 원칙만 적용한다.

[제안] 다음 단계를 서로 대체하지 않는다.

| 단계 | 검증 대상으로 삼는 것 | 아직 승인하지 않는 것 |
|---|---|---|
| V0 코드 검증 | 알려진 기하·수학적 해, 단위, 좌표계, 저장/복원 및 시간 간격의 일관성 | 실제 카메라 정확도 |
| V1 공개 하위 모델 | DIC 참조 이동, AFM/OM 공간 비교, 기울기 데이터 중 독립 분할 | 실제 카메라 정비·검사 정책 전체의 인과효과 |
| V2 새 물리 검증 | 독립 인증 타깃, 여러 위치/온도/높이 및 실제 개입 후 길이 | 다른 카메라/레시피까지의 외삽 |
| V3 정책 검증 | 독립 참조 감사로 실제 합격 위험·생산성·정비 자원 비용 비교 | 자료 없는 상황에서 경제적 우월성 주장 |

위 단계 이름은 본 보고서의 제안이며 FDA의 공식 단계 이름이 아니다. 근거는 위 FDA 문서 및 OIML 교정 주기 지침 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf 이다.

### 5.2 공개 데이터 기반 부분픽셀 홀드아웃: 실행 전 계약

Baldi 자료를 실제로 내려받을 수 있게 되면 다음을 그대로 실행할 수 있다. 논문에 이미 발표된 자료이므로 새로운 맹검 임상시험과 같은 의미의 blind가 아니다. 본 보고서는 원시값을 열어 계산하지 않았다.

| 항목 | 사전 등록할 내용(제안) |
|---|---|
| 입력 이력 | 공개 시퀀스의 .um 참조 변위 및 프레임 순번; 원점 frame 0; 노출 및 평균 장수(x1/x2/x4/x8); 스테이지 제어 이력의 실제 timestamps: not found. 따라서 실시간 드리프트 검증 대신 순서 기반 국소화 시험 |
| 학습 | 노출 폴더 1000/200에서 x1,x2,x4 등 사전에 정한 시퀀스. 동일 프레임 평균의 원천이 공유된다면 이를 하나의 블록으로 취급하고 동일 raw frame이 검증으로 넘어오지 않도록 한다. 원천 공유 여부 not found, 확인 전 독립 승인 보류 |
| 홀드아웃 | 200/x8 전체 시퀀스를 후보로 동결하되 원천 공유 확인이 안 되면 별도 노출 50/x1의 전체 블록을 홀드아웃 또는 분포이동 시험으로 재설계하여 결과 열람 전에 확정 |
| 예측 관측량 | 주어진 참조 이동과 이미지 조건에서 특정 영상 알고리즘이 보고할 이동 Ŷ(μm), 잔차 평균·산포 및 조건별 예측구간. 영상 출력 자체는 frozen 알고리즘으로 .bin에서 산출 |
| 단위 | 입력 이동 μm, 위치 오차 px 및 μm. .px를 독립 물리 기준으로 재사용하지 않으며 환산 스케일 불확도를 따로 보관 |
| 비교 | 실제 영상에서 추정한 변위와 .um의 차이, 그리고 모형이 예측한 편향과 관측 편향의 차이를 각각 비교 |
| 실패 조건 | 매니페스트 원본·참조행·영상 디코딩·기준 스케일·독립 블록이 확인되지 않으면 not found/inconclusive; 절대 길이·시간 드리프트를 검증했다고 표시 금지 |

자료 구조의 근거: https://doi.org/10.17632/2423jdt345.1 ; https://doi.org/10.1016/j.dib.2022.108156 .

예를 들어 알고리즘의 이동 관측을 Y_i^{img}, 참조 이동 R_i, 모형이 예측하는 편향을 μ_i라 두면

$$
d_i=Y_i^{img}-R_i,\quad e_i=\mu_i-d_i,\quad
{\rm RMSE}_e=\sqrt{\frac{1}{N}\sum_{i=1}^N e_i^2}.
$$

모두 μm 단위로 계산할 수 있고 N은 사전 정의한 유효 비교 관측 수다. 이 시험은 DIC 이동/국소화 관측량의 모델 편향을 평가한다. 두 끝점 길이 자체의 불확도 검증은 별도의 V2에서 수행한다. 원시 결과 및 RMSE 실제 수치: not found.

추가 공개 후보: Liu 2026의 ZIP을 확보하면 27° 등 사전 지정한 자세 전체를 학습에서 빼고 다른 기울기·높이의 데이터만으로 투영 파라미터를 적합한다. 실제 참조기 및 자세 정보와 좌표계가 확인될 때만 실행한다. 홀드아웃 이미지 위치의 진짜 길이를 역투영의 입력으로 미리 사용하지 않는다. 예측 관측량은 각 위치의 길이 오차 μm이고, 실제 장치의 불확도·허용오차가 미확인이라 이번 보고서에서 통과 수치를 결정하지 않는다. https://doi.org/10.1016/j.measurement.2026.122038 ; https://github.com/lwl81839-commits/elsevier .

### 5.3 독립 현장 사례 — 시험선, 시간 및 개입의 동결

[제안] 기존 일반 보고서의 정규 격자 검증에 추가하여, 민감 시험선과 계기의 상태 식별을 검증하는 블록을 구성한다. 아래 수치는 물리 장치의 허용 운전조건 안에서 사전에 수정·동결할 예시이며 실측치나 권고 규격의 숫자가 아니다.

| 시간/블록 | 입력 이력 및 개입 라벨 | 기록·예측 |
|---|---|---|
| 훈련일 A | 독립 Z 측정값과 인증된 훈련 표준, 시야 위치·방향·높이의 균형 설계; 예열과 정상상태 | 기하 민감도, 에지 반복성, 느린 상태 계수 추정 |
| 홀드아웃일 B, 0–30 min | 전원 off 상태에서 시작 후 on, 온도 실측, 인증된 별도 표준으로 고정 반복 | 온도 경과에 따른 길이 평균 및 반복 산포; 시야 전체가 동시에 측정된다고 가정하지 않음 |
| 30–60 min | 독립 Z 스윕, 감도 기준으로 고른 시험선과 그와 다른 검증선, 위치·방향 변경 | 위치/높이의 길이 잔차 μm 및 예측구간 |
| 60 min | calibration-only, sham, 기계적 조정+재교정의 실험군을 날짜/카메라 블록에서 배정; 모든 조치 시작·완료의 실제 시각 기록 | θ̂만 바꾸는지, 물리 상태도 바꾸는지 구분; 실제 점유 s |
| 개입 종료 후 30 min | 동일한 검증 표준과 자세 순서; 검사 자원이 이용 가능할 때만 측정 | 편향 변화, 반복성, 실패율, 다운타임; 공정 제품 진실은 별도 기록 |
| 홀드아웃일 C | 환경온도·전원 이력이 B와 다른 독립 날; 온도는 명령값이 아니라 실제 센서 이력 | OU/RW 예측 및 적용범위 확인 |

시험선 설계 근거 https://doi.org/10.1016/j.precisioneng.2022.11.005 ; 재교정 및 중간 점검 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf ; 서비스 후 독립 확인 https://doi.org/10.1002/acm2.13843 . 시간은 제안 시험 스케줄이다. 기계 조정은 제조사의 안전 범위 안에서만 한다.

실제 제품은 시험선이 아닌 별도의 독립 참조 감사로 평가한다. 참조기를 공유한 측정들에서 공통 불확도를 반복 표본 수로 나누지 않는다. 데이터 파일에는 run_id, artifact_id, reference_calibration_id, u_R, calibration_version, frame timestamp, 실제 Z·자세·온도, 원영상 및 끝점, 개입 시작/종료, 자원 점유 및 코드 버전을 포함한다.

### 5.4 결과 열람 전 허용치의 선택 및 판정

[제안] 제품 규격 하한 LSL, 상한 USL(mm)에서 반공차 H=(USL−LSL)/2를 정의한다. 독립 모델 검증의 허용 오차 δ_model은 제품 공차와 허위 합격/불합격 위험, 기준기의 계량 능력, 후속 의사결정 민감도를 바탕으로 배정한다. 예시로 가상의 제품 반공차 H=20 μm, 모델 평균 오차 예산 δ_model=4 μm, 독립 참조 확장불확도 예산 U_R≤1 μm를 사용할 수 있다. 이 숫자는 문헌의 표준이나 현장 운영 허용치가 아니다. 실제 사양과 검사 정책의 허용 위험이 제공되지 않았으므로 승인용 값은 not found. 위험 기반 허용 기준의 참고: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation .

정확도 지표를 사전 구분한다.

$$
e_{gi}=\widehat\mu_{gi}-d_{gi},\qquad
\bar e_g=\frac{1}{n_g}\sum_{i=1}^{n_g}e_{gi},\qquad
{\rm RMSE}_{g}=\sqrt{\frac{1}{n_g}\sum_i e_{gi}^2}.
$$

g는 시야 위치·조건 또는 독립 날짜 블록, i는 사전 정한 반복 단위, n_g는 그 유효 반복 수, d는 실제 영상−참조 잔차, μ̂는 모형의 평균 잔차 예측. 단위 μm. 두 조건의 비교에서 평균 오차의 신뢰구간 전체가 [-δ_model,+δ_model] 안에 들어가야 동등하다고 판정하는 계약을 고려한다. 차이의 p값이 유의하지 않다는 이유로 동등하다고 결론 내리지 않는다. 독립 블록 수, 참조 불확도, 공통 항, 그룹 다중성을 반영한 동시 구간 구성법을 결과 전에 선택한다. 부적합한 참조 또는 표본 부족은 inconclusive.

예측구간은 평균 편향 검증과 독립적으로 평가한다.

$$
\widehat C=\frac{\sum_{i=1}^{N_{\rm obs}}1\{Y_i^{obs}\in PI_i\}}{N_{\rm obs}},
\qquad
\widehat F=\frac{N_{\rm invalid}+N_{\rm missing}}{N_{\rm plan}}.
$$

PI_i는 사전 동결한 예측구간(μm), C는 유효 관측의 포함률, F는 전체 예정 검사에 대한 실패·누락률(서로 중복 없이 집계), N_obs와 N_plan을 각각 명시한다. 구간 폭도 동시에 제한하여 구간이 무한히 넓어지는 방식의 합격을 막는다. 데이터의 상태별 포함률을 추가 보고한다. 이 지표와 계약은 제안이며 아래 conformal 연구의 한계와 연결된다.

표본수 설계의 단순 예: 서로 독립인 n개의 감사 단위에서 위험 사건이 0회라면 이항 가정 아래 사건 확률의 단측 95% 상한은 1−0.05^(1/n)이다. n=59이면 약 4.95%이다(수학적 계산). 이는 실제 허용 위험 5%를 권고하는 것이 아니며 같은 프레임·같은 부품·같은 교정 세션의 상관을 무시할 수 있는 표본이 아니다. 실제 검사 목표 및 오류율에 필요한 독립 표본수: not found.

## 6. 통계·기계학습: 참조가 제한된 검사 정책의 함정

### 6.1 임상 진단검사의 verification bias

Michael A. Kohn (2022), *Studies of diagnostic test accuracy: partial verification bias and test result-based sampling*, Journal of Clinical Epidemiology 145, 179–182, https://doi.org/10.1016/j.jclinepi.2022.01.022 . 진단검사의 양성 결과에 집중해 기준검사를 실시할 경우 검증된 대상만을 분석하면 선택편향이 생길 수 있다. FDA의 진단검사 통계 지침도 기준검사와 비교한 결과의 정의 및 보고를 다룬다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda . 최근 교재 장 Zhou, Sun, Pennello, Obuchowski, McClish (2026 관련 판본), verification bias, https://doi.org/10.1002/9781394220243.ch10 은 연속·이진 검사 자료의 검증 문제를 다룬다(전문 직접 확인 제한; 주요 근거는 Kohn 및 FDA 지침).

TAKT의 동일한 위험: 카메라 불합격품만 CMM으로 보내면 정작 허위 합격품을 발견하기 어렵다. 검사 빈도나 판정 임계값을 변경하면 참조를 받은 모집단 자체가 달라진다. 단순 합격률 비교는 참조 기반 품질 개선의 검증이 아니다.

[제안·유도] 각 대상 i에 대해 A_i는 최종 합격 여부(1=합격), D_i는 독립 참조로 확정한 실제 불량 여부(1=불량), V_i는 참조 감사 여부, π_i=P(V_i=1|기록한 샘플링 층)는 알려진 양의 선정 확률이다. 설계에 의해 참조 선정 확률을 기록하고 모든 평가 대상 층에서 π_i>0이 되게 한다. 다음은 inverse probability weighting에 의한 비율 추정이다.

$$
\widehat{\mathrm{FAR}}=
\frac{\sum_i (V_i/\pi_i)1\{A_i=1,D_i=1\}}
{\sum_i (V_i/\pi_i)1\{D_i=1\}},\qquad
\widehat{\mathrm{FRR}}=
\frac{\sum_i (V_i/\pi_i)1\{A_i=0,D_i=0\}}
{\sum_i (V_i/\pi_i)1\{D_i=0\}}.
$$

FAR의 분모는 실제 불량으로 추정되는 수, FRR은 실제 정상품 수. 가중 분자와 분모 각각은 Horvitz–Thompson 형태이며 비율은 Hájek 형태의 추정으로 유한 표본에서 정확히 불편하다고 주장하지 않는다. 참조를 받지 않은 대상에서 D는 결측이고 V=0인 항은 합에 넣지 않는다. 분모가 0이면 undefined. 보류·미검사·불확정 참조는 최종 이진 결정과 분리하여 별도 집계한다. 실제 출하품의 불량 비율은 위 FAR과 다른 분모(출하 수)를 가진다.

[논쟁/주의] 아무런 감사도 받지 않는 층이 존재하거나 참조 여부가 미관측된 실제 불량에 의존할 경우 가중치만으로 문제를 해결할 수 없다. 참조 측정 자체에 오류가 있으면 그 오류까지 독립적으로 분석해야 한다. 경계 근처의 불확정 D를 무리하게 정상 또는 불량으로 결정하지 않는다. 무작위 참조 감사와 설계기반 불확도, 샘플링 층별 표본 수를 함께 관리한다. 이 원칙의 외부 근거: https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda .

### 6.2 예측구간이 지속적으로 틀어지는 문제: adaptive conformal

Isaac Gibbs, Emmanuel Candès (2021), *Adaptive Conformal Inference Under Distribution Shift*, NeurIPS, https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html . 후속 Gibbs, Candès (2024), *Conformal Inference for Online Prediction with Arbitrary Distribution Shifts*, Journal of Machine Learning Research 25(162), 1–36, https://www.jmlr.org/papers/volume25/22-1218/22-1218.pdf ; https://www.jmlr.org/beta/papers/v25/22-1218.html . 변화하는 분포에서 온라인 구간을 조정하는 방법을 개발하며 장기 포함률과 국소적 적응을 논의한다.

[제안] 정지된 검증 조건에서 독립 calibration 블록 n개의 절대 잔차를 r_i=|Y_i^{obs}−μ̂_i|로 둔다. 교환가능성을 가정한 split-conformal의 일반적인 순위 선택은

$$
k=\lceil(n+1)(1-\alpha)\rceil,\quad Q=r_{(k)},\quad
PI(x)=[\widehat\mu(x)-Q,\widehat\mu(x)+Q].
$$

r,Q,μ̂,PI의 경계는 μm 또는 mm로 통일한다. α는 목표 미포함률(무차원). k>n이면 유한 Q로 해당 보장을 제공하지 않는다. 프레임 상관 및 미래 시간의 분포 이동으로 교환가능성이 깨지면 동일한 보장을 전제하지 않는다.

독립 참조 감사 결과가 순차적으로 도착할 때의 한 온라인 방법은 2021 연구의 갱신식

$$
\alpha_{t+1}=\alpha_t+\gamma(\alpha-\mathrm{err}_t),\qquad
\mathrm{err}_t=1\{Y_t^{obs}\notin PI_t\}
$$

을 참고하는 것이다. α_t와 γ는 무차원, t는 참조 결과가 도착한 순서이다. 2024 논문은 시간에 따라 조정하는 접근을 발전시킨다(특히 Eq.4와 관련 논의). https://www.jmlr.org/papers/volume25/22-1218/22-1218.pdf .

[조건부] 이 방법은 계측 모델 자체의 편향을 제거하지 않는다. 장기적인 평균 포함률이 잘 맞더라도 특정 화면 모서리, 정비 직후 또는 좁은 시간창에서 포함률이 낮을 수 있고 구간 폭도 과도할 수 있다. 따라서 독립 물리검증, 상태/위치별 포함률, 최대 폭과 invalid 정책을 없애지 않는다. 참조값이 선택적으로 도착하면 해당 참조 층의 포함률이며 전체 생산품의 보장으로 해석하지 않는다. 참조 결과가 지연되는 경우 실제 도착 시각과 원 관측 ID를 사용한다. 구간 보정에 사용한 결과는 다시 홀드아웃 승인에 쓰지 않는다. 카메라 드리프트에 대한 adaptive conformal의 범용 γ 및 현장 검증: not found.

## 7. 운영연구·제어·경제학: 검사의 정보 가치와 정비의 생산능력

### 7.1 정비가 정보 개선인지 물리 수리인지 분리

OIML D 10:2022 / ILAC G24:2022 §6은 달력, 사용시간, 관리도, 중간 점검 등 재교정 간격 결정 방법을 설명한다. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf . 이를 카메라에 옮길 때 교정 이후 경과시간만 아니라 실제 사용시간과 참조 점검 결과를 구분할 수 있다. 의료 영상에서 서비스 변경 후 재검증 및 이용 중지 사례는 이러한 장부가 실제 운영과 연결됨을 보여준다. https://doi.org/10.1002/acm2.13843 .

[제안] 조치 a에 따라 다음 변화를 분리한다.

| 라벨 | 실제 제품 L | 계기 물리 상태 θ | 저장 교정값 θ̂ | 자원 점유 |
|---|---|---|---|---|
| no_action | 정상 공정 경로 | 상태식 진행 | 유지 | 정상 작업 |
| reference_check | 별도 인과경로가 없으면 유지 | 보통 유지 | 점검 결과 기록; 자동 수정 없음 | 참조 측정 시간 |
| calibration_only | 유지 | 실제 변화 없다는 시험 가정 | 새 추정값 | 교정/확인 시간 |
| lens/jig_service | 유지 | 물리 개입 분포를 기록 | 기존 값의 유효성 재판정 | 수리 및 재확인 시간 |
| illumination_recipe | 유지 | 광학 조건/에지 관측 변경 | 해당 설정 버전 기록 | 설정 및 검사 시간 |
| process_maintenance | 독립적으로 정의한 공정 모델에 따라 변동 가능 | 관련 있을 때만 변화 | 필요한 경우만 갱신 | 생산·정비 자원 점유 |

이 표는 모델의 인과 제약이며 실제 모든 현장 교정이 물리 상태에 영향을 주지 않는다는 사실 주장으로 읽지 않는다. 조정까지 포함된 교정 작업이라면 calibration_only가 아니라 별도의 물리 개입으로 라벨링한다. 실제 개입별 효과와 소요시간: not found.

### 7.2 불완전 검사를 고려한 유지보수 정책

Guo, Liang (2022), Reliability Engineering & System Safety 226, 108683, https://doi.org/10.1016/j.ress.2022.108683 ; Fengxia Zhang, Liao, Shen, Ma (2024), Reliability Engineering & System Safety 246, 110057, https://doi.org/10.1016/j.ress.2024.110057 . 이 운영연구 계열에서는 불완전 검사/관측, 유한기간 및 정비 의사결정을 다룬다. 후자의 관측·검사 조건 변화에 따른 오류 고려는 검사 오차 자체가 일정하지 않은 공장판과 연결할 수 있다. 원문 전체의 파라미터 및 비용 수치 미확보; 현장에 그 수치를 이식하지 않는다. 2024년 관련 생산·검사·정비 비용 모형 사례: Yanjing Zhang, Linhan Ouyang, Xiaohua Meng, Xiaoya Zhu, Computers & Industrial Engineering, article 109856, https://doi.org/10.1016/j.cie.2023.109856 . 수치 최적화 연구를 실제 카메라 경제 효과의 실측으로 간주하지 않는다.

[제안] 완전 상태를 정책이 아는 시뮬레이터를 피하기 위해 다음 신념 상태를 정의한다. s는 카메라의 잠재 건강/드리프트 상태 및 필요한 생산 상태; a는 정비/교정/검사/유지 중 실제 조치; o는 기준 점검 또는 검사 관측; b(s)는 정책이 가진 상태 확률. 간단한 이산 형태의 갱신은

$$
b'(s')=
\frac{P(o\mid s',a)\sum_s P(s'\mid s,a)b(s)}
{\sum_z P(o\mid z,a)\sum_s P(z\mid s,a)b(s)}.
$$

확률은 무차원이다. 상태와 시간의 연속 확장은 별도 수치근사로 처리한다. 관측 오류가 환경에 의존하면 P(o|s',a,c)처럼 조건을 추가한다. 관측이 없을 때에는 전이만 수행한다. 이는 POMDP 형태의 일반적인 Bayes 갱신을 이 사례에 적용한 유도다. 위 OR 문헌을 전이의 근거로 사용하되 논문이 우리 상태변수와 동일한 모형을 발표했다고 주장하지 않는다.

조치가 D_a틱 동안 자원을 소비한다고 하면 유한기간 Bellman 후보는

$$
V_t(b,q)=\min_{a\in\mathcal A_t}\mathbb E[
C_t(b,q,a,D_a)+ V_{t+D_a}(b',q')].
$$

q는 검사 대기열/생산 상태, 비용 C와 V는 동일 통화 또는 비용 단위, D_a는 양의 틱 수(원래 시간 s를 틱 또는 사건 시각에 변환), t는 남은 유한기간에 대응하는 현재 틱. 종료 시 열린 검사/대기열에 대한 계약은 사전에 정한다. 같은 정지 손실을 이미 생산원가에 반영했다면 별도 항에서 중복 부과하지 않는다. 즉각적인 교정 정확도 개선만으로 최적 조치를 정하지 않는다.

검사의 순정보가치 후보를 다음처럼 정의한다.

$$
\mathrm{VOI}_{net}(b,q)=
\min_a E[C+V\mid b,q,{\rm no\ check}]
-
E_o[\min_a E[C+V\mid b_o,q_o,{\rm check}]]-C_{\rm check}.
$$

두 분기의 V는 서로 다른 경과 시간 및 대기열을 반영한다. C_check는 아직 다른 항에서 비용 처리하지 않은 검사·자원 비용만 포함한다. 값이 양수이면 그 모형에서 참조 점검이 유리할 가능성을 의미하지만, 정책의 실제 우월성은 독립 검증을 거쳐야 한다. 단일 단계 정보가치로 장기적인 경로의존 효과를 모두 해결할 수는 없다. 이 공식은 본 보고서의 경제적 비교 제안이다. 인접 근거 https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1016/j.ress.2024.110057 ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf .

### 7.3 개입의 실제 평가 — 관측 개선과 생산 개선을 다른 축으로

[제안] 물리적 수리, 교정, 검사 레시피 변경, 무조치를 실험 블록 내에서 비교한다. 기준기 길이, 시각·환경 및 제품 생성의 외생 조건을 맞추고, 조치 전후의 독립 참조 관측을 남긴다. 단순 전후 비교가 시간 경과와 온도의 영향을 수리 효과로 오인할 수 있으므로 가능한 블록 무작위화·sham을 사용한다. MRI 사례는 그러한 개입 라벨의 운영상 필요성을 보여주지만 무작위 인과 효과의 자료는 아니다. https://doi.org/10.1002/acm2.13843 .

동일한 참조에서 e=Y−R라 할 때, 평균 제곱 오차 개선의 비교를 다음처럼 계약할 수 있다.

$$
\Delta_{\rm met}=
[E(e^2)_{\rm post}-E(e^2)_{\rm pre}]_{\rm act}
-[E(e^2)_{\rm post}-E(e^2)_{\rm pre}]_{\rm sham}.
$$

단위 mm²(또는 μm²). 분모는 블록별 예정 유효 참조 관측 수이고, 결측 및 invalid는 따로 기록한다. 음수는 관측 제곱오차 개선을 뜻한다. 별도로 실제 정상품 처리량 Q_good=N_ref-good-completed/T_eval (개/s 또는 개/h), 참조 감사 가중치 및 총 검사 커버리지, 정비 점유 s, 총 비용을 보고한다. Q_good에서 미검사품을 정상품으로 간주하지 않으며 참조 표본 기반이면 추정치라고 표시한다. 위 정책 지표는 본 보고서의 정의다.

시뮬레이터의 paired run에서는 제품의 외생 변동, 계기 반복성, 참조 감사 및 수리 효과의 난수 흐름을 분리하고 동일한 물리적 사건에 대응하도록 ID를 관리한다. 검사 빈도 변경 때문에 다른 제품 난수가 사용되는 방식의 비교는 피한다. 물리 경로가 실제로 달라져 품질이 변화한다면 그것은 별도 인과효과로 기록한다. 실제 camera-specific 무작위 개입 및 경제성 효과의 공개 짝자료: not found.

## 8. 최근 동향의 평가: 무엇을 채택하지 않을 것인가

| 연도 | 확인한 변화 또는 연구 | 적용 판단 |
|---|---|---|
| 2021–2022 | camera calibration bias/uncertainty 추정 연구 및 adaptive conformal; DIC 독립 이동 자료; 재교정 간격 지침 2022판 | 체계 편향과 반복성의 분리, 데이터로 검증하는 주기·구간 채택. https://doi.org/10.1007/s11263-021-01528-x ; https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://doi.org/10.1016/j.dib.2022.108156 ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf |
| 2023 | 스테레오 민감 시험, MRI의 장기 QA, 영상 기반 자기교정, FDA 모델 신뢰성 지침 | 시험선 자동 선택, 지원영역·서비스 검증 채택. 자기교정을 참조기 대체로 사용하지 않음. https://doi.org/10.1016/j.precisioneng.2022.11.005 ; https://doi.org/10.1002/acm2.13843 ; https://openaccess.thecvf.com/content/ICCV2023/html/Hagemann_Deep_Geometry-Aware_Camera_Self-Calibration_from_Video_ICCV_2023_paper.html ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| 2024 | 구조광 민감도 평가, 추적 가능한 현미경- AFM 비교, 온라인 conformal 발전, 불완전 검사 유지보수 연구 | 공간·시간·참조 공분산·경제성 모형의 연결. https://doi.org/10.1016/j.precisioneng.2024.04.015 ; https://doi.org/10.1364/OPTICAQ.502464 ; https://www.jmlr.org/papers/volume25/22-1218/22-1218.pdf ; https://doi.org/10.1016/j.ress.2024.110057 |
| 2025 | 본 질문에 직접 추가할 만한 독립 추적성·다중 위치·개입·공개 원자료를 동시에 충족하는 신규 문헌 | not found. 이 연도의 모든 연구 부재를 의미하지 않음 |
| 2026 | 서로 다른 현미경 교정 표준 비교 및 다양한 평면 자세의 측정 연구 | 조건부 재현 fixture 후보, 출판 수치의 산술 점검과 원시자료 확인 필요. https://doi.org/10.3390/app16157439 ; https://doi.org/10.1016/j.measurement.2026.122038 |

채택하지 않을 것: 복잡한 학습기 자체를 길이 참조로 사용, 영상 재투영 RMSE를 곧바로 μm 길이 불확도로 변환, MRI/현미경의 수치 범위를 다른 카메라에 이식, 모델을 동일 자료에 적합하고 같은 잔차로 독립 승인, 임상 진단의 선택편향 보정 공식을 무검증 데이터에 자동 적용, OR의 최적 정책 수치로 현장 정비 비용을 대체. 위 항목은 앞의 각 연구가 보여준 조건과 관측 식별성에서 도출한 본 보고서의 판단이다.

## 9. 엔진에 넣을 최소 추가 계약

기존 일반 보고서의 PlanarVisionInspection을 교체하지 않고 다음을 확장한다. 공통 엔진에 기하 광선추적 전체를 요구하지 않는다.

| 추가 컴포넌트 | 상태/입출력 계약(제안) |
|---|---|
| ReferenceArtifact | 독립 참조 원리, 길이/좌표와 불확도, 포함확률·공분산, 표준 ID 및 위치별 관측 기록 |
| SensitiveTestDesigner | 후보 시험선, 파라미터 단위·감도행렬, 참조 공분산, 시험 소요 시간, 선택/제외 근거, holdout flag |
| InstrumentDynamics | 온도·전원·사용시간·물리 편향 상태·추정 상태·OU/RW 버전, 지원조건 |
| InterventionEvent | 실제 상태 변경 대상, θ̂ 갱신 여부, 자원 점유 구간, 전후 참조 관측, 원인 라벨 |
| AuditSampler | 검사 결과와 참조 감사 층, π_i, 감사 여부, 독립 참조 라벨의 확정/불확정, 결측 이유 |
| PredictionMonitor | 관측 예측 평균/구간, 실제 독립 관측, 상태별 포함률·폭, 시간별 혁신, 계수 갱신 버전 |
| ValidationContract | 훈련/교정/홀드아웃 manifest hash, 독립 참조, 사전 허용치, 지표 분모, invalid/inconclusive 규칙 |
| CapacityLedger | 검사 자원·정비 자원 점유, 실제 생산 및 출하 완료, 참조기 비용, 미완료 상태의 종료 계약 |

단계 실행(의사코드):

    advance_physical_product_state(dt)
    advance_instrument_physical_state(dt, thermal_and_usage_history)
    apply_labeled_intervention_if_due()
    update_resource_occupancy()
    if inspection_is_due_and_resource_is_ready:
        compute_supported_domain_and_predict_observation()
        emit_camera_observation_or_explicit_invalid()
        decide_accept_reject_hold_using_only_policy_visible_state()
    if independent_reference_audit_is_available:
        record_reference_and_sampling_probability()
        update_estimated_instrument_state_only_if_training_or_online_contract_allows()
    emit_capacity_and_cost_events()
    if holdout_run:
        score_frozen_predictions_against_independent_reference_without_refitting()

저장/복원에는 물리 상태와 추정 상태, 교정/검사 레시피 버전, 기준 표준의 공통 계량 항, 참조 감사 추출 상태, 정비 사건의 시작·종료, 대기열 및 난수 흐름을 함께 포함한다. 이는 프로젝트의 상태 소유·재생 원칙과 맞추기 위한 설계 제안이다. 상태식을 채택하는 것과 계수 검증을 승인하는 것은 별도 판정으로 관리한다.

## 10. 조사 방법과 한계

기존 파일의 내용 및 출처를 확인하고, 겹치지 않는 문헌을 우선했다. 검색 축은 camera calibration bias uncertainty, model-sensitive length tests NIST VDI VDE, traceable optical microscopy AFM pitch, DIC noise induced bias experimental dataset, geometric distortion MRI phantom quality assurance software upgrade, OIML recalibration interval, diagnostic partial verification bias, adaptive conformal inference distribution shift, imperfect inspection maintenance finite horizon 등이었다. 권위 있는 기관 원문, DOI, 저자 공개본 및 데이터 레코드를 열람했다.

일부 출판사에서 전문 PDF 접근이 제한되어 공개 초록·검색 추출·NIST/기관 페이지를 교차 확인했다. OIML와 JMLR의 관련 PDF 페이지를 확인했으나 일부 NIST/DIC PDF 페이지 이미지 열람은 실패했다. Malakhov 및 Liu의 전문 전체와 보충 파일은 직접 검산하지 못했다. 관련 GitHub 데이터의 목록은 실제 조회했으나 ZIP·원영상 바이너리는 이번 조사에서 내려받거나 실험하지 않았다. Copeland 논문의 보충자료 S1/S2는 본문에서 언급을 확인했으나 실제 표 파일을 확보하지 못했다. 현장의 실제 스케일, 기하 파라미터, edge 편향, 드리프트 계수, 교정/수리 소요, 제품 공차·감사 비용 및 운영별 개선효과의 독립 추적성 자료는 not found. 따라서 특정 시뮬레이터 모델의 물리 실험 승인이나 실제 경제적 우월성은 선언하지 않는다.

## 11. 최종 — 이 관점이 우리 사례에서 바꾸는 것과 출처

| ID | 변경 권고 | 근거 원문 URL 및 판정 |
|---|---|---|
| A01 | 재투영 잔차와 모델 편향을 별도 평가; 기준판 변형도 독립 확인 | https://doi.org/10.1007/s11263-021-01528-x ; https://publikationen.bibliothek.kit.edu/en/1000144247 — 채택 |
| A02 | 단순 고정 시험 위치 대신 표준화된 감도·공분산으로 시험선 선택, 별도 검증선 확보 | https://doi.org/10.1016/j.precisioneng.2022.11.005 ; https://doi.org/10.1016/j.precisioneng.2024.04.015 — 방법 채택 |
| A03 | 참조기와 광학계의 공유 스케일 및 위치 불확도 구분 | https://doi.org/10.1364/OPTICAQ.502464 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11089896/ — 채택, 보충 원시 파일 not found |
| A04 | 독립 이동으로 부분픽셀 편향·조건별 반복성 시험 | https://doi.org/10.1016/j.dib.2022.108156 ; https://doi.org/10.17632/2423jdt345.1 ; https://doi.org/10.1007/s11340-021-00806-6 — 하위 검증 조건부 |
| A05 | 표준 형태/배율·기울기별 교정 레시피를 분리하여 저장 | https://doi.org/10.3390/app16157439 ; https://doi.org/10.1016/j.measurement.2026.122038 ; https://github.com/lwl81839-commits/elsevier — 원시 자료 검산 전 운영 보류 |
| A06 | 교정 주기를 달력·사용시간·중간 점검의 관측으로 관리, OU/RW를 독립 기준물 이력에서 비교 | https://www.oiml.org/en/files/pdf_d/d010-e22.pdf — 지침 채택, 상태식은 제안·계수 not found |
| A07 | 위치별 QA 및 서비스/소프트웨어 변경 후 독립 재검증과 자원 이용 중지 라벨 | https://doi.org/10.1002/acm2.13843 ; https://doi.org/10.1002/acm2.13735 ; https://zenodo.org/records/7545767 — 방법 채택 |
| A08 | 모든 판정 층의 양의 참조 감사 확률과 가중 위험 추정 | https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda — 채택, 참조 불완전성 주의 |
| A09 | 독립 참조에서 구간 포함률·폭·상태별 실패 감시, 온라인 조정은 보조 기능 | https://papers.neurips.cc/paper/2021/hash/0d441de75945e5acbc865406fc9a2559-Abstract.html ; https://www.jmlr.org/papers/volume25/22-1218/22-1218.pdf — 조건부 |
| A10 | 검사·교정·정비의 정보가치와 자원 점유를 정책 비용에 결합 | https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1016/j.ress.2024.110057 ; https://doi.org/10.1016/j.cie.2023.109856 — 설계 제안, 실제 경제성 not found |
| A11 | 코드 검증, 공개 하위 모델, 현장 독립 검증, 정책 검증을 분리; 공차/위험 기반 수용 기준을 미리 고정 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation — 방법 채택, 승인 기준 수치 not found |
