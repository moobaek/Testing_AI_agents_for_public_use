---
id: M124-webgpt
question_id: M124
domain: manufacturing-processes
source: webgpt
title: 표면실장의 부품 위치 오차와 후속 공정 경계
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SMT_PLACEMENT 행의 공정 모델·실측 연결 한계
---
# M124 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M124 연구 보고서 — 리플로 전 SMT 부품 장착 정밀도의 축약 물리·통계 모델

조사일: 2026-11-28. 대상: TAKT 공장 시뮬레이터 및 공통 물리 엔진의 PCB 표면실장(SMT) 공정 어댑터. 일반 웹 검색으로 표준 발행처, 장비 제조사, 학술지, 대학 저장소, 저자 공개 원고를 확인했다. 딥리서치는 사용하지 않았다.

## 0. 요약 및 채택 판정

**추천: 장착 순간의 보드 좌표 오차 전파 + 장비/노즐별 조건부 확률 오차 + 젖은 페이스트 위의 추가 변위 모델을 주 모델로 채택하고, 리플로 자기정렬은 다음 단계의 독립 상태전이로 분리한다.** 단일 장착 정밀도 숫자로 전체 공정을 설명하거나, 리플로 후 AOI 위치를 장착기의 정확도라고 해석하지 않는다.

제안하는 최소 구조:

$$
e_{\rm release}=e_{\rm cmd}+J_f\delta f+b_h+b_n+\epsilon_m,
\qquad e_{\rm pre}=e_{\rm release}+\Delta e_{\rm wet}
$$

$$
e_{\rm post}=e_{\rm pre}+\Delta e_{\rm reflow}.
$$

여기서 각 e는 PCB의 해당 부품 목표 패드 중심 및 설계각에 대한 2차원 위치와 회전 오차다. 첫 번째 식은 본 보고서의 설계 제안이지 표준이 지정한 구성식이 아니다. 장비 자체의 성능 시험과 실제 페이스트 위의 오차를 구별해야 하는 근거는 IPC-9850A(2011) §1.1–1.4 및 Cao 등(2019)의 장착 직후 실험이다. https://www.ipc.org/TOC/IPC-9850A.pdf ; https://arxiv.org/abs/2002.01527 ; https://doi.org/10.1016/j.promfg.2020.01.316

| 항목 | 판정 |
|---|---|
| 기준점 기반 좌표 변환, 계측 불확도 전파, 반복성 및 능력지수 | 확립된 계측·통계 원리. 구현 가능 |
| 노즐/헤드/부품/속도에 따른 조건부 오차 모형 | 채택 제안. 장비별 실측 식별 필요 |
| 젖은 페이스트에서의 위치 변화 | 실험적으로 관측됨. 독립 계측 없이 순수 장비 오차와 분리 불가 |
| 리플로 자기정렬 | 물리적으로 확립. 복원력의 방향·크기·최종 위치는 패드, 부품 및 열 이력에 의존 |
| 장착기 공통의 속도-오차 기울기, 노즐 단독 기계 반복성 범용 계수, 범용 리플로 시간상수 | not found |
| 공개 전후 사진·위치 도표 | 일부 확인. 원본 파일 및 추적 가능한 교정 정보가 모두 있는 정량 데이터셋은 not found |
| 독립 검증 | 계획 수립 가능. 실측 블라인드 합격 판정은 아직 수행하지 않았음 |

근거: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://doi.org/10.1108/SSMT-03-2021-0007 ; https://doi.org/10.3311/pp.ee.2008-1-2.08 ; https://doi.org/10.37665/smt.v34i2.16 ; https://link.springer.com/article/10.1007/s00170-025-17227-7

**적용 가정(설계 선택):** 먼저 강체의 직사각형 몸체와 양단 단자를 가진 수동 칩 저항·커패시터, 평탄 PCB, 광학 인식·진공 흡착 장착, 스텐실로 인쇄한 솔더 페이스트를 대상으로 한다. 부품군은 치수(mm) 및 단자 형상으로 식별한다. 01005/0402와 같이 인치식과 미터식 명칭이 충돌할 수 있어 코드만으로 크기를 추론하지 않는다. BGA, QFN, 커넥터, 플렉스, 접착제 고정 부품, 다이 본딩은 별도 보정 없이 이 모델의 검증 대상에 포함하지 않는다. 시간은 물리적 초(s)를 사용하며, 공장의 거시적 틱 길이와 부품 장착 사건 시간을 구분한다. 공통 엔진의 시간·좌표·상태 소유권·재현 요구에 맞춘 설계 선택이다.

## 1. (a) 공정 경계 및 측정 정의

### 1.1 공정의 입력과 출력

SMT 공정에는 페이스트 인쇄, 부품 장착, 리플로가 있으며 SPI와 리플로 전/후 AOI로 각 단계의 상태를 측정할 수 있다. Cao, Parviziomran, Yang, Park, Won, Procedia Manufacturing 39(2019), 210–217, DOI 발행 2020, Fig.1, §1–2. https://arxiv.org/pdf/2002.01527 ; https://doi.org/10.1016/j.promfg.2020.01.316

| 단계/사건 | 입력 및 상태 | 관측값 / 출력 | 계측 제안 및 근거 |
|---|---|---|---|
| S0 인쇄 완료 | PCB CAD 패드, 실제 기판 기준점, 페이스트 | 각 단자별 페이스트 중심, 체적 V1,V2, 높이, 면적 | SPI; https://arxiv.org/pdf/2001.09619 |
| S1 보드 정렬 | 피듀셜 좌표, 카메라 보정, 클램핑 | PCB→기계 변환, 독립 기준점 잔차 | IPC-9850A 부록 D/E 목차; https://www.ipc.org/TOC/IPC-9850A.pdf |
| S2 픽업·인식·운반 | 부품/노즐 ID, 진공, 픽업 위치, 속도, 가속도, 경로 | 노즐 기준 상대 부품 자세, 흡착 성공, 이동 중 미끄럼/탈락 | https://doi.org/10.1108/SSMT-03-2021-0007 ; https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf |
| S3 장착·노즐 해제 | S1–S2 상태, Z 접근속도, 하중, 유지시간 | 실제 해제 자세 q_release | 독립 카메라 또는 접착 매체 시험; https://www.ipc.org/TOC/IPC-9850A.pdf |
| S4 리플로 입구 | S3 결과, 경과시간, 운반 가속도, 젖은 페이스트 | q_pre, pre-AOI; 리플로 전 정밀도의 주 관측값 | https://arxiv.org/pdf/2002.01527 |
| S5 리플로 및 냉각 | q_pre, 접합부 기하, 합금/젖음성/실제 T(t) | q_post, 위치 변화, 접합/결함 상태 | https://pp.bme.hu/ee/article/download/856/475/4773 ; https://journal.smta.org/index.php/smt/article/download/16/10 |

S3와 S4를 모두 관측하지 않는 생산라인에서는 S3~S4 변위가 식별되지 않는다. 두 효과를 합친 실측 조건부 오차만 보정하는 것이 타당하다. 반대로 S4와 S5만 비교하면 리플로 구간의 순변위는 식별되지만 장착 순간의 순수 기계 오차를 역산할 수 없다. 이는 위 상태 정의에 따른 식별가능성의 결론이며 Cao 등의 계측 한계 설명(§1.2)과 일치한다. https://arxiv.org/pdf/2002.01527

### 1.2 기준 좌표계와 정밀도

추천 좌표: PCB CAD에서 x,y는 고정 기판 축, θ는 PCB 법선 둘레의 회전(rad, 내부 단위). 각 부품별 설계각 θ0으로 회전하여 길이 방향 L, 폭 방향 W로 표시한다. PCB의 실제 패드 중심을 독립 광학 측정기로 확인하고, CAD 패드 오차와 장착기 오차를 따로 남긴다. 피듀셜, 기계 테이블, 부품 인식 카메라, PCB의 서로 다른 좌표계 보정은 Shih & Ruo(2005), International Journal of Advanced Manufacturing Technology 26, 243–250의 연구 대상이다. https://doi.org/10.1007/s00170-003-1765-0

권장 관측량의 정의(본 보고서):

$$
p^*=(p_x^*,p_y^*)^T,\quad e_p=p-p^*,\quad
e_\theta=\operatorname{wrap}(\theta-\theta^*)
$$

$$
d=\sqrt{e_x^2+e_y^2},\quad (e_L,e_W)^T=R(-\theta^*)e_p,
\quad r_L=e_L/L,\quad r_W=e_W/W.
$$

p,p*는 실제/목표 중심(m), e_x,e_y는 부호 있는 편차(m), d는 중심거리(m), L,W는 몸체 길이/폭(m), r은 무차원. 표에서는 μm, °로 변환(1 rad = 180/π °). 각도는 부품의 물리적·전기적 대칭성을 고려해 wrap하되 극성 또는 핀1 오류는 단순 회전 거리의 작은 값으로 숨기지 않는다. 회전으로 인한 단자 끝 변위를 별도로 계산한다. 기준으로 삼는 패드 쌍 중심 및 치수 정규화 방식은 Cao 등 Fig.5/Table 3 및 He 등(2021)의 방향별 분석과 연결된다. https://arxiv.org/pdf/2002.01527 ; https://doi.org/10.37665/smt.v34i2.16

부품 중심만 맞아도 단자 끝은 어긋날 수 있다. CAD상의 단자 또는 리드 끝 위치 벡터 u_j(m)에 대해 기하학적으로

$$
\delta p_j=e_p+[R(e_\theta)-I]u_j,\qquad
\delta p_j\simeq e_p+e_\theta J u_j,\quad J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}.
$$

마지막 근사는 작은 각도에서만 사용한다. 최대 단자 변위 max_j ||δp_j||, 패드-단자 실제 교차 면적과 오버행을 별도 출력한다. IPC-9850A 목차 Fig.3-2는 X/Y/θ를 합친 최대 리드 끝 오차를 다룬다. https://www.ipc.org/TOC/IPC-9850A.pdf

### 1.3 무엇을 어떻게 계측해야 하는가

| 변수 | 권장 직접 계측 | 단위 및 분모 |
|---|---|---|
| 피듀셜 오차 | 인증 좌표 유리판/기판의 여러 점을 반복 촬영; 원시 픽셀·변환 후 좌표·실제 인증 좌표 보존; 적합에 쓰지 않은 점에서 잔차 확인 | μm/축, rad; RMS 분모는 독립 검증점 수 |
| 노즐 영상 검출 반복성 | 고정 노즐을 회전각별로 촬영; 동일 위치, 동일 조명 반복 검출 | μm(1σ), °(1σ); 반복 영상 수 |
| 노즐 기계적 픽업/해제 반복성 | 같은 헤드/노즐/부품과 기준판에서 실제 픽업→인식→이동→해제를 반복; 재장착 및 다른 노즐 교차 시험 | μm(1σ), °(1σ); 성공한 실제 장착 수 |
| 부품 크기 | 데이터시트와 개별 샘플의 광학 치수·두께·단자 기하 및 질량 | L,W,H: mm; 단자 길이/패드 간격: mm; 질량: mg |
| 장착 속도 | 장비 이벤트 로그: pickup, recognition, move, settle, contact, release 및 보드 이송; 축 위치·속도·가속도·jerk 기록 | m/s, m/s², m/s³, s; CPH는 별도 |
| 진공 및 하중 | 흡착구 압력과 공급 압력을 구분; 실제 Z 하중센서 및 접촉 이력 | Pa, N, s; 흡착 성공/실패별 |
| 페이스트 조건 | SPI로 각 패드의 중심, 인쇄 높이/면적/체적; 인쇄→장착 및 장착→AOI 경과시간 | μm, mm², mm³, s |
| 위치 | 동일 board_id/refdes의 S3/S4/S5를 독립 계측기로 피듀셜 정합; 전후 영상 원본 및 측정 알고리즘 버전 기록 | μm, °; 동일 부품을 분모로 대응 |

이 표는 권장 시험 설계다. 근거: IPC-9850A 공개 범위·MSA·optical CMM 목차 https://www.ipc.org/TOC/IPC-9850A.pdf ; NIST 측정과정 특성화(C.M. Croarkin, 2003) https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; Verstegen(2019) TU Delft 박사논문 §5.3, §7 및 부록 A https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf ; Cao 등 https://arxiv.org/pdf/2002.01527

### 1.4 측정 불확도 및 능력지수

참조 좌표 p_ref가 알려진 경우 측정오차 r_i=p_obs,i−p_ref,i. 축별 표본 평균 b_hat=Σr_i/n, 표본 표준편차 s=sqrt(Σ(r_i−b_hat)^2/(n−1)), RMSE=sqrt(Σr_i²/n). n은 해당 조건의 유효 반복 수. 정확도와 반복성을 혼동하지 않는다. 3s는 산포의 지표이며 bias가 포함된 절대 한계가 아니다.

NIST/SEMATECH Engineering Statistics Handbook §6.1.6의 양측 규격 지수:

$$
C_p=\frac{USL-LSL}{6\sigma},\qquad C_{pk}=\min\left(\frac{USL-\mu}{3\sigma},\frac{\mu-LSL}{3\sigma}\right).
$$

USL/LSL은 해당 축의 상/하 규격, μ는 평균, σ는 모집단 표준편차. 같은 물리 단위, 무차원 지수. 대칭 규격 ±A에서는 Cpk=(A−|μ|)/(3σ); 따라서 Cpk≥1이라는 사양만 알면 σ≤(A−|μ|)/3이라는 조건부 상한이지 실제 σ가 A/3이라는 뜻이 아니다. 안정된 공정과 정규성 등 가정을 확인하고 이상치/탈락은 별도 보고한다. https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm

JCGM 100:2008(GUM) 불확도 전파를 사용한다. 측정 모델 y=g(z), Jacobian G, 입력 공분산 Σz에 대해 1차 근사

$$
\Sigma_y=G\Sigma_zG^T,\qquad U_j=k_u\sqrt{(\Sigma_y)_{jj}}.
$$

k_u는 명시한 포함인자(무차원), U_j는 확대불확도. 전후 차의 분산은 σ_pre²+σ_post²−2Cov(pre,post)이며 공유 기준점 보정 오차는 상관될 수 있다. 독립·동일 조건이라는 근거 없이는 두 측정기의 사양을 단순 RSS로 합치지 않는다. https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf

## 2. (b) 지배식: 장착 오차 모델

### 2.1 표준과 관련 문헌의 역할

| 문서/연구 | 용도 | 공개 확인 수준 |
|---|---|---|
| IPC-9850A, 2011, Surface Mount Placement Equipment Characterization | 정밀도-처리량의 동시 특성화, 유리 기준판+점착 매체, MSA | §1 및 목차 직접 열람. 전체 유료 조항·원자료는 not found. https://www.ipc.org/TOC/IPC-9850A.pdf |
| IPC-A-610J / J-STD-001J, 2024 | 각각 조립 후 수용성 및 납땜 요구사항; 장착기 모델 적합오차 기준과 구분 | 발행기관 공지 직접 확인. 패키지/등급별 전체 표는 not found. https://www.electronics.org/news-release/ipc-releases-j-revisions-two-leading-standards-electronics-assembly |
| IPC-7351 | 랜드 패턴 관련 설계 기준. 실제 제품 CAD와 계약 판본 사용 | 공식 관련 표준 안내; 상세 설계 수치 전재 안 함. https://www.ipc.org/TOC/IPC-J-STD-001GA-IPC-A-610GA-toc.pdf |
| Shih & Ruo, 2005, IJAMT 26, 243–250 | 기계·카메라·PCB 좌표 보정 및 노즐 편심 보정 | 초록 및 공개 사본의 그림 설명. https://doi.org/10.1007/s00170-003-1765-0 ; https://www.academia.edu/25004770/Auto_calibration_of_an_SMT_machine_by_machine_vision |
| Cen, He & Won, 2022, Soldering & Surface Mount Technology 34(2),69–78 | 노즐 크기·픽업 오차 실험 | 발행사 초록. https://doi.org/10.1108/SSMT-03-2021-0007 |
| Cao 등, 2019, Procedia Manufacturing 39,210–217 | 페이스트 상태+장착 조건에 따른 리플로 전 오차 | 저자 공개 원고 본문·표. https://arxiv.org/pdf/2002.01527 |
| Krammer & Illyefalvi-Vitéz, 2008, Periodica Polytechnica Electrical Engineering 52,67–75 | 리플로 복원력 및 전후 좌표 | 원문 §2, Eq.24–25, Fig.10–13. https://pp.bme.hu/ee/article/download/856/475/4773 |

### 2.2 강체 정합 및 피듀셜 오차 전파

본 보고서의 구현식: CAD 기준점 f_j 및 기계 좌표의 검출점 z_j(둘 다 m)에서 보드의 강체 변환을 최소제곱으로 구한다.

$$
(\hat R,\hat t)=\arg\min_{R\in SO(2),t}\sum_{j=1}^{n_f}w_j\|z_j-R f_j-t\|^2.
$$

w_j는 상대 신뢰도 가중치, n_f는 기준점 수. 두 개의 구별되는 기준점으로 평면 강체변환을 정할 수 있지만 정합에 사용한 점의 잔차만으로 변환 정확도를 주장하지 않는다. 권장: 추가 기준점을 검사에 남기고 독립 기판/기계 기준 좌표로 검증한다. 독립 등분산의 단순 2점 예에서 기준점 거리 D(m), 각 점의 횡방향 검출 표준편차 σ_f(m)이면 작은 각도 오차의 표준편차는

$$
\sigma_\phi\simeq \sqrt{2}\sigma_f/D .
$$

PCB 원점 또는 정합 기준 중심에서 목표 위치까지 벡터 r=(r_x,r_y)에 대해 보드 변환 오차는

$$
\delta e_{xy}\simeq \delta t+\delta\phi Jr,\qquad
J_f=\begin{bmatrix}1&0&-r_y\\0&1&r_x\\0&0&1\end{bmatrix}.
$$

δf=(δt_x,δt_y,δφ), δt의 단위 m, δφ rad; J_fδf는 위치 2축+회전 오차. 이 식은 회전 행렬의 미분으로 얻은 본 보고서의 1차 유도이며 표준의 원문 계수는 아니다. 기준점이 가까울수록 각도 오차의 영향이 커지고 먼 부품에서는 회전 레버암이 커진다는 수학적 결과다. 근거 및 적용 방향: https://doi.org/10.1007/s00170-003-1765-0 ; https://doi.org/10.59161/JCGM100-2008E

기판 스케일·전단이 관측될 때는 검증점 오차를 기준으로 affine 보정/국부 변환을 별도 시험한다. 본 기본 모델은 비평면 뒤틀림, 렌즈 왜곡 잔차 또는 열팽창을 자동으로 해결하지 않는다.

### 2.3 장착 시점의 혼합효과 모델

부품 i, 보드 b, 노즐 n, 헤드 h, 조건 벡터 u_i:

$$
e_{{\rm release},i}=e_{{\rm cmd},i}+J_{f,i}\delta f_b+
b_h+b_n+B_c z_i+\epsilon_i .
$$

$$
b_n(\alpha)=b_{n,0}+[R(\alpha)-I]c_n
$$

(회전각 0에서 보정된 노즐 편심 예.) c_n은 노즐 회전중심 편심 벡터(m), α는 노즐 회전각(rad). 이 편심항은 XY에만 작용하며 각도 편향은 별도 추정한다. e_cmd는 레시피로 의도적으로 넣은 목표 대비 오프셋, b_h/b_n은 장비/노즐 고정 편향, B_c는 부품군 c의 회귀계수, z는 중심화·정규화된 관측 설정값, ε는 해제 시 잔차. 같은 보드의 δf_b, 같은 노즐의 bias는 부품마다 새로 뽑지 않는다. 정상 상태의 시작 모델로 ε~N(0,Σ_c(u))를 제안하되, 정규성 및 공분산 구조를 데이터로 점검하고 꼬리·드롭은 혼합분포나 별도 사건으로 처리한다. 이 식은 공통 엔진의 제안 모형이며 계수의 범용 물리 상수화를 주장하지 않는다. 노즐 중심 보정 및 회전의 근거: https://doi.org/10.1007/s00170-003-1765-0 ; 노즐 오류와 탈락의 근거: https://doi.org/10.1108/SSMT-03-2021-0007

속도·가속도와 설정값의 후보 특징:

$$
z=(v/v_0-1,\ a/a_0-1,\ t_{\rm settle}/t_0-1,\ 
\Delta P_{\rm vac}/P_0-1,\ F_z/F_0-1,\ L/L_0-1,\ W/W_0-1,\dots)^T .
$$

기준 v0,a0,t0,P0,F0,L0,W0는 각각 양의 보정 기준값, z 무차원. B_c의 각 위치행은 m, 회전행은 rad. 직접 계측된 속도와 가속도 없이 CPH만 가지고 속도 계수를 식별하지 않는다. 잔차 표준편차는 예를 들어 log(σ_j/σ_{j,0})=β_j^T z로 양수 제약을 줄 수 있다(제안, β 무차원). 고정 편향의 드리프트는 별도 상태 b_{n,k+1}=b_{n,k}+η_k로 선택적 구현; η의 분산은 시간당/사이클당 데이터로 보정하며 not found인 범용 수치를 설정하지 않는다.

독립 성분인 경우 Σ_release=J_fΣ_fJ_f^T+Σ_m+Σ_n+…; 상관이 있으면 교차항을 포함한다. Σ를 장비 전체 반복성 사양과 하위 오차의 합으로 중복 적용하지 않는다. 이 분해는 GUM의 공분산 전파와 Verstegen의 장비 오차예산에 기반한 제안이다. https://doi.org/10.59161/JCGM100-2008E ; https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf

### 2.4 속도, 유틸리티 및 흡착 한계

속도와 처리량은 구별한다. 실효 CPH=3600 N_good/t_elapsed, t_elapsed(s)는 명시된 생산 구간의 보드 장착·보드 이송 포함 경과시간, N_good은 성공 장착 수(시뮬레이터 제안 지표). 표준 시험의 CPH는 해당 표준 시험 정의에 따른 별도 필드다. 멀티헤드의 CPH는 개별 헤드 운동속도가 아니다. IPC의 처리량/정밀도 결합 시험 및 제조사 자료: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.juki-smt.com/en/products/placement.php

단일 축 이동거리 d_m, 최고속 v_max, 가속 a_max, 시작/끝 속도 0, jerk 제한 무시라는 가정 아래 시간의 운동학적 제안식:

$$
t_{\rm move}=\begin{cases}2\sqrt{d_m/a_{\max}}&d_m\le v_{\max}^2/a_{\max}\\
d_m/v_{\max}+v_{\max}/a_{\max}&d_m>v_{\max}^2/a_{\max}\end{cases}
$$

d_m(m), a(m/s²), v(m/s), t(s). 영상 인식과 이동이 중첩될 때 단순 합산하지 않고 스케줄의 critical path를 적용한다. Verstegen(2019)은 부록 A에서 jerk가 포함된 3차 궤적 및 동시 인식의 처리량을 분석했다. 위 식은 이를 대체하는 저차 근사이며 servo overshoot를 예측하지 않는다. https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf

흡착 유지의 1차 안전 스크리닝(보고서 유도, 마찰 Coulomb, 균일 유효 흡착 면적, 평면 수직 노즐):

$$
F_{\rm vac}=\Delta P_{\rm vac}A_{\rm eff},\qquad
F_{\rm vac}\ge S m(g+a_z),\qquad
\mu_f[F_{\rm vac}-m(g+a_z)]\ge S m\|a_{xy}\|.
$$

ΔP_vac=p_atm−p_nozzle(Pa), A_eff(m²), 질량 m(kg), g와 a(m/s²; a_z 위쪽 양의 가속), 마찰계수 μ_f와 안전계수 S≥1 무차원. 수직/수평 하중의 근사 평가로, 편심에 의한 토크·누설·흡착 면적 변동·동적 진공 유량을 설명하지 못한다. 실험으로 안전계수 및 조건부 드롭 확률 p_drop을 추정한다. 노즐 흡착과 가속 제한에 대한 근거: Verstegen §3.2.5 https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf ; Cen 등 https://doi.org/10.1108/SSMT-03-2021-0007

유틸리티 연결은 공정 상태와 분리: 실제 유효 전력 P_el(W), 유량 Q_air(m³/s; 계측 기준 상태 명시) 적분으로 E_el=ΣP_el Δt(J), V_air=ΣQ_air Δt(m³), 단위당 값은 성공 장착 수 또는 보드 수로 나눈다. 장착기 공기 공급압과 노즐 절대압은 별도 센서 입력이다. 실제 소비와 사양상의 피상전력(kVA)을 혼동하지 않는다. 제조사 공개 운전조건 예: https://www.juki-smt.com/en/products/placement.php ; 진공에서 오차까지 직접 측정된 범용 전달계수: not found.

### 2.5 젖은 페이스트 위 추가 오차

측정 가능한 무차원 특징 예: 페이스트 쌍의 중심 오프셋 s_L/L, s_W/W, 평균 체적 (V1+V2)/(2V_nom), 체적차 (V1−V2)/V_nom, 설계 오프셋 e_cmd,L/L, e_cmd,W/W, 페이스트 회전, Z 하중. V_nom은 한 단자당 설계 인쇄체적. 단위 정의를 고정한다. 이 특징은 Cao 등 Table 3에 근거한다. https://arxiv.org/pdf/2002.01527

단순 모델:

$$
\Delta e_{\rm wet}=B_{\rm wet,c}z_{\rm wet}+\epsilon_{\rm wet},\quad e_{\rm pre}=e_{\rm release}+\Delta e_{\rm wet}.
$$

필요하면 제한된 조건 안에서 2차 항 또는 잔차 룩업을 추가한다. 이 모델은 제안식이며, S3과 S4를 따로 관측하여 계수를 식별해야 한다. S3이 없다면 e_pre−e_cmd에 대해 하나의 합성 B,Σ를 적합하여 모델 명칭을 combined_preplacement_error로 둔다. 장착 논문의 SVR 결과는 비선형 가능성을 보여주지만, 모든 조건에서 다항식 또는 특정 커널이 우수하다는 증거는 아니다. https://doi.org/10.1016/j.promfg.2020.01.316 ; https://doi.org/10.1016/j.promfg.2020.01.029

## 3. (b 계속) 리플로 변위의 독립 물리 모델

### 3.1 복원력과 평형

확립된 물리: 젖음 및 액체 솔더 계면장력, 곡률에 의한 압력, 중력과 점성 저항을 고려할 수 있다. Krammer & Illyefalvi-Vitéz(2008) Eq.1,12,17–24의 3차원 힘 모형을 참조한다. https://pp.bme.hu/ee/article/download/856/475/4773

$$
\gamma_{SG}-\gamma_{SL}=\gamma_{LG}\cos\theta_c,\qquad
\Delta p=\gamma_{LG}(1/R_1+1/R_2),\qquad p_h=\rho g h .
$$

γ(N/m)는 고체-기체(SG), 고체-액체(SL), 액체-기체(LG) 계면장력, θ_c 접촉각(rad), R1,R2(m)는 부호 있는 곡률반경, Δp,p_h(Pa), ρ(kg/m³), h(m). 접촉각 식은 평형 이상조건이고 접촉각 히스테리시스는 별도 고려한다.

에너지 표현(각 액상 접합부의 계면 면적과 부피 기여 및 부품 중력 포함):

$$
U(q)=\sum_{s\in\{SL,SG,LG\}}\gamma_s A_s(q)+
\int_{V_{\rm solder}}\rho g z\,dV+m g z_{\rm cm}.
$$

U(J), A(m²), V(m³), z(m), q=(x,y,θ) 혹은 확장 6자유도. 부피와 젖을 수 있는 면, 접촉선 조건이 주어졌을 때 필렛 형상을 구하고 −∇_q U에서 힘(N)과 토크(N·m)를 얻는 제안적 표현이다. 기계 운동 방정식:

$$
m\ddot p=F_\gamma+F_{\rm pressure}+F_g-F_{\rm visc},\qquad
I_z\ddot\theta=M_z.
$$

I_z(kg·m²), M_z(N·m). 점성의 단순 전단 근사는 F_visc≈(η A_w/h_s) v_rel, η(Pa·s), 젖은 면적 A_w(m²), 솔더 간극 h_s(m), 상대속도 v_rel(m/s). 실제 필렛/유동을 완전히 나타내지 않는다. 근거: 위 Krammer 논문의 Eq.22–24 및 Krammer(2014), Microelectronics Reliability 54(2),457–463. https://doi.org/10.1016/j.microrel.2013.10.010

### 3.2 공장용 이산시간 축약식

정상 접합부 형상·충분한 단자 겹침·안정한 평형 근방·관성 무시가 가능한 경우에만 제안한다. 축별 평형을 e_eq,j라 하고

$$
C_j\dot e_j=-K_j(e_j-e_{{\rm eq},j}),\quad
k_j=K_j/C_j,\quad j=L,W,\theta.
$$

병진 K(N/m), C(N·s/m), 회전 K(N·m/rad), C(N·m·s/rad), k(1/s). 물리적으로 K는 U의 해당 방향 2차 미분, C는 유효 감쇠다. e_eq는 패드/페이스트의 비대칭에서 발생할 수 있는 평형 오차이며 0으로 강제하지 않는다. K,C>0 가정. 용융 플래그 또는 액상 게이트 g_m(t)∈[0,1](무차원)를 정의한다. 각 틱 내부에서 계수가 일정하다고 가정한 해:

$$
e_{j,k+1}=e_{{\rm eq},j}+(e_{j,k}-e_{{\rm eq},j})
\exp[-k_j(T_k,z_k)\,\Delta t_{{\rm liquid},k}],
\quad
\Delta t_{{\rm liquid},k}=\int_{t_k}^{t_{k+1}}g_m(t)\,dt.
$$

시간 s. 액상 진입과 종료 시점을 틱 내 분할하거나 적분하여 전부 용융된 것으로 가정하지 않는다. 고체화 완료 후에는 위치를 동결한다. 예열 중 변위가 측정되면 별도 모델로 추가한다. 위 식의 전제는 독립 축과 과감쇠이며, 일반 해는 행렬 exp(-A Δt) 사용. 복원력의 기초: https://doi.org/10.3311/pp.ee.2008-1-2.08 ; 열 프로파일 영향의 실험적 근거: Zhang, Kim & Won(2025), Soldering & Surface Mount Technology 37(4),258–268, 발행사 초록 https://doi.org/10.1108/SSMT-08-2024-0052

끝점 자료만 있는 경우, 고정 레시피에서

$$
e_{\rm post}=e_{\rm eq}+A_{\rm recipe}(e_{\rm pre}-e_{\rm eq})+\xi,
\quad a_j=\exp(-\int k_jg_m dt),\quad \lambda_j=1-a_j .
$$

A는 무차원 행렬(가장 단순히 diag(a_L,a_W,a_θ)), ξ는 잔차. λ는 평형으로 접근한 비율이다. e_eq=0이고 동일 부호에서만 λ=1−e_post/e_pre로 단순화되며 분모가 0 근처인 자료에서는 비율을 계산하지 않는다. 독립 측정된 실제 액상 시간 없이 k_j와 액상 시간을 따로 식별할 수 없고, 끝점만으로 K와 C 각각을 식별할 수 없다. 비대칭 및 외란으로 정렬이 악화되는 경우 단순 λ∈[0,1]을 강제하지 말고 e_eq, 교차항, 실패 상태를 점검한다. 이 식은 물리에서 유도한 저차 제안이며 공개 논문이 범용 계수를 제시한 것은 아니다.

비선형 대안: 부품/패드/페이스트와 위치에 따른 로컬 회귀 또는 에너지 표에서 힘을 계산. Barot, Kim, Won, Yoon(2026), IJAMT의 EMLS/영상 생성 실험이 에너지 모델의 활용 사례이지만 해당 데이터는 공개되어 있지 않다. https://link.springer.com/article/10.1007/s00170-025-17227-7 ; Surface Evolver 공식 페이지 https://kenbrakke.com/evolver/evolver.html

## 4. (c) 실측 수치, 보정 조건, 적용 한계

### 4.1 장비 사양과 측정 결과 — 서로 다른 종류의 숫자를 분리

| 공개 근거 | 수치와 시험 조건 | 엔진 사용/금지 | URL |
|---|---|---|---|
| Yamaha 표면실장기 카탈로그 | YRM20DL ±15 μm(3σ), YRM20 ±25 μm(3σ), YRM10 ±35 μm(3σ); Cpk≥1, 제조사 표준 평가 재료와 최적 조건. 카탈로그 장착 능력 각각 120k,115k,52k CPH | 제조사 장비별 사전 상한/참조. 고속 모드와 고정밀 모드의 사양을 동시 실측이라고 가정 금지 | https://global.yamaha-motor.com/business/smt/mounter/ ; https://global.yamaha-motor.com/business/smt/mounter/yrm20/spec/ |
| JUKI LX-8 | P20 ±40 μm, Takumi ±35 μm, Cpk≥1. 조합별 IPC9850 처리량 65k/63.5k/62k CPH. 공급 공기 0.5±0.05 MPa, 공기소비 사양 50 L/min | 실제 설치 사양과 모드 확인. 공기 공급과 노즐 진공 분리 | https://www.juki-smt.com/en/products/placement.php |
| Mycronic MY200SX 공개 사양서 p.10/14(제조사 문서 사본) | 칩 IPC9850 20k CPH, 3σ XY 30 또는 45 μm, θ 1.8°; 미세피치 3.2k CPH, 3σ XY 21 μm, θ 0.05°. Cpk1.33 정확도 칩 50/75 μm, 미세피치 35 μm. 설정과 시험판이 다름 | 실제로 보고된 3σ를 3으로 나눈 비교용 1σ: 칩 10/15 μm 및 0.6°, 미세피치 7 μm 및 약 0.0167°. 계산값이지 독립 노즐 산포가 아님 | https://h24-files.s3.amazonaws.com/35043/627166-9gVTN.pdf |
| Verstegen, 2019, TU Delft, Fig.5.18, §5.3.2 | 고정 노즐의 1,000장 영상, 물체 픽셀 9.3×9.3 μm, 인식 반복성 x 1.0 μm(1σ), y 0.7 μm(1σ) | 영상 계측 산포 사례. 실제 픽업-해제 기계 반복성 또는 위치 정확도 아님 | https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf |
| 같은 논문 §3.2/Table 3.4 | 정렬 광학계 설계/벤치마크 예산, FOV 4×4 mm, 목표 1.2 μm(1σ) 영상 반복성, 전체 보드 정렬 목표 6.0 μm(1σ) | 설계 예산이지 새 기계의 실측 보증 아님 | https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf |
| He 등, 2021, JSMT 34(2),7–15 §실험 | SPI/AOI ±15 μm, P&P ±34 μm(장비 제조사 보고치). Koh Young Aspire3/Zenith, Universal Fuzion | 실험의 측정 능력 경계 참고. 1σ 또는 확대불확도로 자동 변환 금지 | https://journal.smta.org/index.php/smt/article/download/16/10 |
| Cen 등, 2022 | 부적절 노즐 크기가 위치 편향·산포·드롭에 영향, 픽업 위치가 회전 오차에 영향. 수치별 계수/원자료 not found(초록 확인) | 노즐별 상태 및 이산 실패 사건 분리 | https://doi.org/10.1108/SSMT-03-2021-0007 |

Mycronic 사양서는 검색으로 확인한 문서 사본이며 이번 열람에서 원본 발행 호스트나 전체 시험 로그는 확인하지 못했다. 사양 범위와 논문의 실측이 동일 통계량인 것처럼 통합하지 않는다. 장비를 알 수 없을 때 제조사 수치를 임시 시나리오 prior로만 표시한다. 범용 독립 측정 계수는 아니다.

### 4.2 장착 전 오차의 실험 수치와 한계

Cao 등(2019) 저자 공개 원고 §2, Tables 1–5: 400×200, 600×300, 1000×500 μm의 저항 및 커패시터 각 3종, 총 3960개. 각 DOE 33조건×20 반복×6종; SPI는 단자당 하나씩 7920개. Table 1 예시에서는 하중 설정 0 및 150 gram-force(150 gf≈1.471 N, 단위 변환), 평균 페이스트 체적 80/120%, 체적차 0 또는 −40%의 설정이 나타난다. 이는 모든 DOE 조합의 전체 범위가 아니라 공개 표에 보이는 예다. 실제 하중 파형, 헤드 이동속도, 시간별 진공 계수: not found. https://arxiv.org/pdf/2002.01527

같은 논문의 C0402(1000×500 μm) Table 4, 설정 1에서 리플로 전 실측−명령 위치 차이의 평균 (6.8,−12.4) μm, 표준편차 (9.9,22.6) μm 및 회전 평균 2.7°, 표준편차 0.5°가 보고된다. 이 값은 설정 1의 합성 오차(계측 및 페이스트 영향 혼재)이며 장비 단독 repeatability가 아니다. PDF의 수식 텍스트 추출에서 축 기호 일부가 누락되어 원표를 다시 대조한 후 자동 수치 적재를 권장한다. https://arxiv.org/pdf/2002.01527

| 방법 | 위치 L 방향 MAE/RMSE(무차원) | 위치 W 방향 MAE/RMSE(무차원) | 각 MAE/RMSE(°) |
|---|---:|---:|---:|
| SVR linear | .023/.029 | .083/.112 | 2.113/3.055 |
| SVR RBF | .016/.021 | .037/.065 | 1.798/2.748 |

출처: Cao 등, Table 5, §4, 10-fold CV. 축 위치는 각 해당 부품 치수로 나눈 오차이며 회전은 도 단위. 원문은 비선형 모델의 우위를 보였지만 각도 예측이 충분하지 않다고 설명한다. 예를 들어 1000×500 μm에 .021/.065를 곱하면 21/32.5 μm라는 단위 환산 예가 되나 특정 부품군의 실측 RMSE를 새로 얻은 것은 아니다. 모델 가중치, 전체 원 데이터, 독립 보드/조건 홀드아웃 결과: not found. https://arxiv.org/pdf/2002.01527 ; https://doi.org/10.1016/j.promfg.2020.01.316

### 4.3 리플로 물성의 외부 계수

Fima, Gancarz, Pstrus, Bukat, Sitek(2012), Soldering & Surface Mount Technology 24(2),71–76. 근공정 SAC 합금의 Roach–Henein 방법에 의한 점도·표면장력·밀도 측정 및 Cu 젖음성 연구. 공개 초록의 523 K(약 250°C) 결과:

| Cu 함량(wt%) | γ (N/m) | η (Pa·s) | ρ (kg/m³) |
|---:|---:|---:|---:|
| 0.41 | 0.5381 | 0.002173 | 7097 |
| 1.01 | 0.5535 | 0.002227 | 7186 |
| 1.61 | 0.5567 | 0.002467 | 7232 |

출처(단위 SI 환산): https://doi.org/10.1108/09540911211214640 ; https://hero.epa.gov/reference/7168831/ . 이는 해당 합금 액상 물성 사례이며 SAC305 실제 페이스트(플럭스 포함)의 점성이나 기판-부품 접촉선 감쇠계수로 직접 사용해서는 안 된다. 정확히 동일 SAC305 조성의 독립 측정 전 온도구간 η(T), 동적 접촉각, 유효 k_L,k_W,k_θ: not found. 발행사의 전체 논문은 접근 제한이 있어 측정별 불확도·원자료는 not found.

### 4.4 자기정렬의 관측 범위 및 결과 불일치

| 실험 | 조건 / 적용 범위 | 결과·경계 |
|---|---|---|
| Krammer & Illyefalvi-Vitéz(2008), §2.2 Fig.11–13 | 0603(1.5×0.75×0.4 mm) 칩 저항, SAC305 type 3, 스텐실 150 μm, x 명령 오프셋 0–900 μm(100 μm 간격), y=0/280/380 μm, θ=0/10/20°. 저자 x는 짧은 변에 평행, y는 긴 변에 평행 | 해당 조합에서 자기정렬이 일어난 x 오프셋 범위는 Fig.12에서 200–500 μm. 이는 허용공차 또는 모든 부품의 완전 복원 보증이 아님. x,y 평균 이동 각각 249,75 μm. https://pp.bme.hu/ee/article/download/856/475/4773 |
| He, Cen, Li, Park, Won(2021), JSMT 34(2),7–15 | 81 PCB, 182250 부품; R0402M/R0603M/R1005M. 인쇄 오프셋은 길이·폭 치수 대비 각각 −20,−10,0,10,20%, 장착 설정은 −20~20% 5%p 간격. SAC305 Indium8.9HF, 질소, 7존 Heller, 벨트 1.27 cm/s | 이 작은 칩군에서 길이 방향의 자기정렬이 폭 방향보다 우세. Table VI의 최종 중심 거리 평균: 0°의 경우 31.82,40.19,51.91 μm, 90°의 경우 34.56,41.08,50.02 μm. 절대거리와 크기 정규화 품질은 다를 수 있음. https://journal.smta.org/index.php/smt/article/download/16/10 |
| Najib, Abdullah, Saad, Samsudin, Che Ani(2018, JAMT Special Issue iDECON 2016, pp.355ff, 원고 수락 2017) | 0603 저항, 100 μm 스텐실, SAC 피크 제한 250°C, 오프셋 0–300 μm, 광학 현미경 | 해당 시험의 외관 기준 충족 보고. 이미지 해상도 최대 1.78 μm/pixel. 이는 계측 정확도나 불확도가 아니다. Fig.4–6은 방향/합금별 이동거리. https://jamt.utem.edu.my/jamt/article/download/4292/3399/ |
| Liukkonen, Nummenpää, Tuominen(2004), Soldering & Surface Mount Technology 16(1),44–47 | 유연/무연 페이스트 비교 | 무연 페이스트에서 자기정렬의 변동 폭이 더 클 수 있다고 보고. https://doi.org/10.1108/09540910410517040 |
| Zhang, Kim, Won(2025), Soldering & Surface Mount Technology 37(4),258–268 | ramp/cooling slope, peak, TAL을 고려한 DOE | 최적화 프로파일에서 10% 이상 개선 및 15 μm 이내 시뮬레이션 오차를 보고. 초록만 확인했으며 세부 지표 분모 및 정확한 학습 계수 not found. https://doi.org/10.1108/SSMT-08-2024-0052 |

**논쟁/조건 의존성:** Krammer 2008의 방향별 관측과 He 2021의 방향별 관측은 좌표를 실제 몸체 변에 대응시킨 뒤에도 동일한 방향 우위를 보장하지 않는다. 부품 치수, 측벽 금속화, 패드·페이스트의 형상과 오프셋 조합이 다르다. Krammer(2014)는 측벽 금속화의 영향을 별도 연구했다. 따라서 λ_L=λ_W 혹은 항상 λ_L>λ_W라는 규칙은 채택하지 않는다. https://doi.org/10.3311/pp.ee.2008-1-2.08 ; https://doi.org/10.37665/smt.v34i2.16 ; https://doi.org/10.1016/j.microrel.2013.10.010

Parviziomran, Cao, Srihari, Won(저자 공개판 2020, Data-Driven Prediction Model of Components Shift during Reflow Process in SMT, Procedia Manufacturing 게재판 2019/2020) arXiv 본문 §3–4에서 RF의 RMSE 평균 13.47 μm, 12.02 μm, 1.52°를 제시한다. 저자 공개판과 게재판의 저자 표기 차이가 있어 공개판 저자 및 수치를 사용했다. 이 값은 해당 데이터의 모델 비교 지표이지 독립 검증 공차나 물성 계수가 아니다. https://arxiv.org/pdf/2001.09619 ; https://www.sciencedirect.com/science/article/pii/S2351978920300147

### 4.5 실패 영역/모델이 답하지 않아야 하는 영역

| 조건 | 모델의 판정 및 대체 |
|---|---|
| 부품이 떨어짐/진공 알람, 노즐 크기 불일치, 부품 인식 실패 | Gaussian 위치 오차 대신 pick_failure/drop/misrecognition 사건. 결측을 0 오차로 처리 금지. 근거 https://doi.org/10.1108/SSMT-03-2021-0007 |
| 기준점 검증 잔차 과다, 보드 변형 및 교정 범위 초과 | 강체정합 비적용; local calibration/warp 모델 또는 보류. 근거 https://doi.org/10.1007/s00170-003-1765-0 |
| 단자-페이스트-패드 중 하나의 겹침이 소실, 과도한 초기 회전, 브리지, tombstone/부품 들림, 불완전 젖음 | 선형 자기정렬 금지; 접촉 상태 전환, 결함 분류 또는 3D 모델 필요. 근거 https://pp.bme.hu/ee/article/download/856/475/4773 ; https://doi.org/10.1016/j.microrel.2013.10.010 |
| 보정되지 않은 속도·가속도, 하중, 진공, 온도, 부품 유형 | OUT_OF_DOMAIN. 예측을 반환하더라도 외삽 표시, 신뢰 구간 부여를 정당화할 자료 not found. 근거 https://www.ipc.org/TOC/IPC-9850A.pdf ; https://doi.org/10.1108/SSMT-08-2024-0052 |
| 장착 중 실제 장비 속도와 위치 이력이 없어 CPH만 있음 | 속도 계수 식별 불가. 시간/처리량과 정밀도 분리; 계측 후 보정. 근거 https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf |

권장 초기 도메인은 실제 보정에 사용한 부품군, 패드, 페이스트, 헤드/노즐, 시간·속도·압력 조건의 지지집합으로 한다. DOE 범위가 물리적 실패 경계와 같다고 해석하지 않는다. 실제 적용 가능 경계는 추가 시험으로 좁히거나 확장한다. 보편적인 수치형 속도 실패 한계: not found.

## 5. (d) 공개 전후 이미지, 정합 및 원자료 판정

**중요한 조사 결과:** 전후 사진 또는 대응 좌표 그림은 공개되어 있으나, 동일 부품별 원본 영상 두 장, 개별 명령·실측 배치, 피듀셜 정합 변환, 축척 및 추적 가능한 장비 불확도, 전체 공정 이력을 모두 포함한 공개 다운로드 데이터셋은 본 검색에서 not found. 다음 후보를 증거 등급별로 보존한다.

| 출처(저자/연도/학술지) | 공개 위치 | 제공되는 자료 | 결손과 채택 판정 |
|---|---|---|---|
| Krammer & Illyefalvi-Vitéz 2008, Periodica Polytechnica EE | p.67 Fig.1, p.72 Fig.10–12, p.73 Fig.13, Eq.25. https://pp.bme.hu/ee/article/download/856/475/4773 | 전후 예시 사진 및 5개 부품의 전후 대응 좌표 도표, 패드 주변 기준점 측정식, 의도 오프셋 조건·열 프로파일 | 기계 판별·도표 재현 가능. 원본 TIFF/좌표 CSV/개별 조건 매핑/기기 교정 불확도: not found |
| Najib 등 2018, JAMT | pp.358–361, Fig.1–4, Fig.5–6. https://jamt.utem.edu.my/jamt/article/download/4292/3399/ | Fig.2(a,c)/(b,d) 리플로 전후 저항 영상; 현미경+대각 모서리 측정, 최대 1.78 μm/pixel | 논문 그림에 한정. 그림별 원 픽셀 스케일과 정확한 명령 위치 매핑, 교정 성적서 및 raw paired files: not found |
| Heilmann 2008, IPC Printed Circuits Expo/APEX/Designers Summit, 01005 Assembly Process | 발표자료 '01005 Self-Alignment – Study'의 인쇄→장착→리플로 사진. https://www.electronics.org/system/files/technical_resource/E9%26S17_02.pdf | 명령상 인쇄 오프셋 50 μm, 장착 오프셋 0, 패드 200×180 μm², 75 μm 페이스트 조건의 연속 사진 | 정성적으로 매우 유용. 실제 장착 중심의 측정값·정합 행렬·확대불확도·원본 파일: not found. 공차 보증으로 사용 금지 |
| He 등 2021, JSMT | Tables III–V, Fig.8, Fig.11(a–f), Tables VI–IX. https://journal.smta.org/index.php/smt/article/download/16/10 | 보드별 SPI/PRE/POST 집계 좌표, 각 점은 한 부품군 750개의 평균, DOE 보드 81개 | 집계 수준의 대응 실험. 개별 이미지/개별 raw CSV/보드별 교정 불확도 not found. ±15 μm는 제조사 사양 |
| Cao 등 2019, Procedia Manufacturing | Table 1(일부 설정), Table 3(정의), Fig.6–7/Table 4(리플로 전 결과). https://arxiv.org/pdf/2002.01527 | 장착 입력과 pre-AOI 집계; 리플로 전 모델 후보 | 원본 SPI/AOI 기록 및 같은 부품의 이미지 쌍 not found |
| Barot, Kim, Won, Yoon 2026, IJAMT | §3, Fig.2–5, §Data Availability. https://link.springer.com/article/10.1007/s00170-025-17227-7 | SPI, pre-AOI 수치와 post-AOI 이미지 2250장 기반 연구 | 데이터 비공개라고 저자가 명시. 요청 시 제공 가능하나 공개 데이터셋으로 계산하지 않음 |
| SolDef_AI 2024, Journal of Manufacturing and Materials Processing 8(3),117 | §2, Tables 2–5, Fig.5–6. https://doi.org/10.3390/jmmp8030117 | 납땜 완료된 부품 이미지 1150장과 일부 픽셀 주석 | 전후 시간쌍이 아니라 완성품 결함 이미지. 검출기 보조자료 후보; 직접 자기정렬 검증에는 불가. 발행사 검색 결과 확인, 원문 재열람 429 오류 |

공개 도표를 숫자로 읽을 때는 digitized=true, figure/page, URL, 좌표 축의 단위와 해상도, 추출 코드 및 오차를 저장한다. 논문 이미지의 픽셀은 원 센서 픽셀과 다를 수 있다. Fig.13 같은 대응 도표의 수치 추출과 현미경 사진의 정합은 서로 다른 데이터 작업이다.

### 5.1 실제 등록 이미지의 수집 및 검증 절차(제안)

동일 board_id/refdes를 부품의 영구 ID로 사용. 세션별 인증 표준자 또는 보정 그리드를 촬영한 뒤 렌즈 왜곡, 축척, 원근을 보정한다. S3, S4, S5 이미지를 같은 PCB 좌표로 변환하고, 변환 적합에 사용하지 않은 기준점의 잔차를 저장한다. CAD와 실제 패드/단자 경계는 따로 관리하고 몸체 방향으로부터 부품 중심 및 각도를 검출한다. 장비 로그의 명령 위치와 독립 계측자의 위치를 구분한다.

픽셀 피치 s_pix(m/pixel), 영상 좌표 u_pix, 정합 행렬 H를 사용한 예:

$$
p=\pi(H[u_{\rm pix},v_{\rm pix},1]^T),
\quad \pi([a,b,c]^T)=(a/c,b/c)^T.
$$

H는 보정 후 픽셀→PCB 길이 좌표 매핑이고, 직교·유사변환에서는 s_pix가 스케일 성분이다. 픽셀 양자화만 고려한 균등분포 가정에서 표준불확도 u_quant=s_pix/√12. 1.78 μm/pixel이면 약 0.514 μm라는 계산 예이나 실제 확대불확도는 렌즈, 정합, 특징 추출, 시료 평탄성, 표준자의 불확도까지 포함해야 한다. 따라서 Najib의 그림에 0.514 μm를 전체 측정 불확도로 기재하면 잘못이다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://jamt.utem.edu.my/jamt/article/download/4292/3399/

원시 데이터 저장 권장 항목: raw_pre_image, raw_post_image, reference_grid_image, calibration_id, transform_pre, transform_post, check_fiducial_residual, pixel_scale, uncertainty_covariance, command_pose, actual_pre_pose, actual_post_pose, timestamps, head/nozzle/feeder ID, component dimensions, SPI volumes and centers, thermal_trace_id, defect_flag. 모든 측정은 단위와 기준계·시점을 함께 저장한다.

## 6. (e) 독립 보류 검증(held-out validation)

### 6.1 검증 수준 A — 공개 자료 재현, 아직 독립 합격 아님

**공개 case P:** Cao 등 C0402, Table 1/4의 설정 1을 파서/통계 재현 테스트로 사용한다. 저자 원고 https://arxiv.org/pdf/2002.01527 . 명령 및 인쇄 설정, 결과 통계는 같은 논문에 이미 공개되었으므로 이 보고서 작성자가 블라인드 홀드아웃을 수행했다는 주장 금지. 해당 부품의 DOE 전체 입력/원본 SPI·AOI: not found.

**공개 case R:** Krammer Fig.13의 5개 대응점을 원래 도표에서 디지타이즈하고, Fig.11의 실제 온도 이력 및 Fig.12의 복원 여부 영역과 함께 보존한다. 사용 목적은 e_pre→e_post 좌표 방향 및 단위 변환, 전후 차의 부호가 올바른지 확인하는 것이다. Fig.13의 개별 부품별 인쇄·장착 레시피와 시간 이력, 계측 불확도는 not found이므로 전체 모델의 엄밀한 홀드아웃 합격 기준으로 삼지 않는다. https://pp.bme.hu/ee/article/download/856/475/4773

He 등 Fig.11은 집계된 보드별 전후 값의 재현 비교에 더 적합하다. 명령값은 Table III–IV, 오븐 설정은 Table V(100,140,155,170,190,270°C 및 냉각 존), 실제 온도는 Fig.8, 결과는 Fig.11에서 확인한다. 해당 그림은 개별 부품이 아니라 부품군/보드 평균이므로 개별 RMSE로 환산하지 않는다. https://journal.smta.org/index.php/smt/article/download/16/10

### 6.2 검증 수준 B — 사전등록 실측 홀드아웃 (추천)

공개 자료에서 완전한 블라인드 입력-정답 쌍을 확보하지 못했으므로 아래 시험은 수행 계획이며, 측정값·합격 결과는 not found. 본 설계의 수치는 시험 조건을 정하기 위한 제안값 또는 He 등 공개 DOE에서 선택한 명령값이지 신규 실측치가 아니다.

| 항목 | 사전등록 case H124-P (장착 전) 및 H124-R (리플로) |
|---|---|
| 대상 | 실제 1.00×0.50 mm 수동 저항(R1005M), 실제 측정된 패드 기하, 동일 SAC305 페이스트. 선택 근거 https://journal.smta.org/index.php/smt/article/download/16/10 |
| 보류 조건 | 새 기판/작업일의 생산 보드를 독립 보류. 길이 명령 +10% = +100 μm, 폭 −5% = −25 μm, 회전 0°. 인쇄 목표 오프셋 L +10%, W 0% = (+100,0) μm. He DOE Table III–IV 내의 조건을 고른 설계안 |
| 장착기 설정 | 보정 범위 내 표준 속도 v0와 가속 a0, 정상 노즐, 진공 및 Z 하중 F0. 실제 숫자는 장비 로그에서 개봉 전 고정. 고정 헤드/노즐의 사용 사이클과 교정 상태 기록 |
| H124-P 입력 이력 | SPI 완료 시각 및 V1/V2 실제값, 기준점 원 좌표, 픽업/인식/운반/정착/접촉/해제 시각, v(t), a(t), P_nozzle(t), Fz(t), pre-AOI 시각. 예측 입력에 pre-AOI 위치 자체를 사용하지 않음 |
| H124-R 입력 이력 | 독립 pre-AOI 위치를 입력으로 삼아 리플로 모델만 시험. He 논문의 레시피를 참고하여 6존 설정 100,140,155,170,190,270°C, 7존 냉각, 질소, 벨트 1.27 cm/s. 실제 보드 T(t) 및 액상 시간은 별도로 취득. 오븐 설정과 실제 부품 온도는 동일하지 않음 |
| 훈련/검증 분리 | 위 명령/인쇄 조합 및 보류 기판을 계수 적합·튜닝에서 제외. 같은 보드/노즐 시계열을 랜덤 행 단위로 나누지 않음. 모델 구조, 계수, 난수 시드, 코드 해시, 좌표 변환, 입력 스냅샷, 공차를 동결 |
| H124-P 정답 | 독립 pre-AOI의 e_L,e_W(μm), e_θ(°); 원영상, 측정 불확도 및 탈락 유무. 가능하면 S3 별도 촬영 |
| H124-R 정답 | e_post 및 Δe_reflow=e_post−e_pre, 같은 단위. 접합 결함을 별도 보류 정답으로 유지 |
| 규모 | 제안: 각 팔에서 여러 독립 보드, 보드별 반복 장착을 수집하고 필요한 보드 수는 훈련 단계의 보드간 산포와 원하는 신뢰구간으로 산출. 사전등록 후 증가 규칙을 고정. 측정 실제 표본 수 not found |

원 논문 레시피 출처: https://journal.smta.org/index.php/smt/article/download/16/10 . 단위·불확도 근거: https://doi.org/10.59161/JCGM100-2008E . 제안된 홀드아웃의 특정 속도, 가속도, 실제 체적, 실제 열 이력은 본 조사만으로 not found. 이를 임의의 실측 숫자로 채우지 않고 데이터 취득 조건으로 둔다.

추가 홀드아웃을 노즐 교체와 속도 모드 변경에 각각 배정한다. 첫 실험은 정상 조건 재현, 두 번째는 보정 범위 내 조건 변화의 검증, 세 번째는 OOD 감지 확인이다. 노즐/속도 조합을 바꾸는 검증에서 다른 변수를 함께 바꾸지 않고, 교호작용 검증이 필요하면 factorial DOE를 사전등록한다.

### 6.3 관측량, 오차 정의와 판정 계약

정량 모델과 확률 모델을 구분한다. 표본 n에 대해 조건부 평균 예측 \hat e_j와 독립 실측 e_j:

$$
{\rm Bias}_j=\frac{1}{n}\sum_{i=1}^n(\hat e_{ij}-e_{ij}),\quad
{\rm MAE}_j=\frac{1}{n}\sum_i|\hat e_{ij}-e_{ij}|,\quad
{\rm RMSE}_j=\sqrt{\frac{1}{n}\sum_i(\hat e_{ij}-e_{ij})^2}.
$$

각 j=L,W,θ에 대해 각각 μm 또는 °; 각도 오차는 사전에 정한 wrap 사용. 위치 벡터 RMSE_2D=sqrt(Σ[(\hat e_L−e_L)²+(\hat e_W−e_W)²]/n), 단위 μm; 두 축 평균 RMSE와 분모가 다르다. n은 유효하게 짝지어진 성공 장착 수. 실패를 누락시키는 문제를 방지하기 위해 N_attempt, N_pick_fail, N_drop, N_AOI_missing도 기록한다.

확률 모델 검증에서는 단일 샘플의 난수 예측을 실제 부품 위치와 일대일로 맞히도록 요구하지 않는다. 보드/부품군별 편향, 산포, 공분산, 예측구간 coverage를 별도로 평가한다. coverage=(구간 안에 있는 관측 수)/(유효 관측 수), 규격 밖 비율=(규격을 벗어난 수)/(전체 유효 측정 장착 수), 성공률=N_good/N_attempt. 구간 예측의 수준은 사전 고정. 자료의 보드내 상관을 감안한 보드 단위 bootstrap 또는 계층 모형으로 신뢰구간을 얻는다. 이 지표는 제안 정의이고 계측 통계의 근거는 https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process 이다.

**결과 열기 전에 공차를 선택하는 절차:**

1. intended_use를 먼저 고정: 예컨대 노즐 교체와 장착 모드 선택의 비교, 또는 실제 납땜 후 품질 예측. 후자는 별도 post 기준이 필요하다.
2. 제품 도면, 실제 단자/패드 겹침의 허용 위치, 계약된 IPC/J-STD 등급 및 고객 기준을 확인. 공정 판정 규격과 모델 예측오차 예산을 분리한다. 표준의 상세 조항 접근 불가: not found. https://www.electronics.org/news-release/ipc-releases-j-revisions-two-leading-standards-electronics-assembly
3. 사용 목적에서 허용 가능한 추가 모델 오차 δ_L,δ_W,δ_θ를 배정한다. 예를 들어 폭 방향 위치 여유 M_W가 사전 정의되면 그 일부 qM_W를 모델 오차 예산으로 지정하고 q는 설계자가 사전 승인한다. δ_θ는 가장 민감한 단자 거리 r_max에 대한 길이 오차 예산 δ_tip에서 δ_θ(rad)≤δ_tip/r_max로 작은 각도 기준을 산출할 수 있다. 이들은 기하적 설계 규칙이지 IPC 수치가 아니다.
4. 측정시스템의 확대불확도 U_j 및 도표 판독 오차를 사전 계산한다. 예시적인 보수 판정은 |잔차|+U_j≤δ_j, 집계 비교에서는 RMSE의 사전 선택한 신뢰상한 및 계측오차 예산을 함께 고려한다. δ_j에 비해 U_j가 크면 더 정밀한 계측을 마련하거나 판정 불가로 처리한다. 불확도를 무시하거나 시험 뒤 δ를 크게 만드는 것은 허용하지 않는다. https://doi.org/10.59161/JCGM100-2008E
5. 독립 보드/조건에서 편향과 RMSE, coverage, 탈락율을 모두 평가하고 기본 모델(명령 위치+보정 편향, 리플로 변위 0)보다 나은지 비교한다. 실제 판정의 수치 공차는 제품의 요구사항이 주어지지 않아 not found; 승인되기 전 모델 상태는 UNVALIDATED이다.

예시적 수치(실측 아님): 0.50 mm 폭의 부품에서 제품 여유가 폭의 10%=50 μm라고 가정하고 그 절반을 모델 예산으로 배정하면 δ_W=25 μm. 만일 독립 계측으로 얻은 확대불확도가 10 μm라면 위 개별점 guard-band 식의 관측 잔차 한도는 15 μm다. 이 예의 10%, 1/2, 10 μm는 설명용 가정이며 표준 수치나 He 등의 검증 결과가 아니다. 제품 여유가 더 작거나 실제 측정 불확도가 크면 달라진다.

## 7. 구현 사양 — 공통 엔진의 시간·상태 및 검증 레벨

아래는 본 연구의 구현 제안이며, 실제 코드를 변경하거나 공정을 검증했다는 뜻이 아니다.

- 모델 ID placement_pre_reflow_pose_v1 및 reflow_self_alignment_v1.
- SI 내부 값: pose=(x_m,y_m,theta_rad), CAD 목표, 패드 좌표계, L/W/H/mass, nozzle state, board calibration state, paste state, thermal state, event timestamp.
- 장착 사건 시 e_release를 한 번 샘플링하고 영구 상태에 기록. 보드 단위 변환 오차, 노즐 편향, 부품별 잔차의 난수 스트림을 분리. 매 틱 장착 위치를 무조건 새로 샘플링하지 않는다.
- 페이스트 이동 구간에서 모델 적용 조건을 체크하고 e_pre를 저장. 측정이 개입되면 measurement record와 physical state를 구분한다.
- 다음 리플로 어댑터는 e_pre를 입력으로 사용. 실제 온도와 용융 게이트가 있는 경우에만 시간상수 기반 상태전이. 끝점 모델은 고정 레시피 프로파일만 인정.
- 범위 밖/부족 입력에서는 OOD/NOT_CALIBRATED/NOT_FOUND/EVENT_FAILURE 상태를 반환한다. 사용자 화면의 불확실성을 숨기지 않는다.
- 저장·복원에는 부품 ID, 보드 공유 오차, 헤드/노즐 상태, 난수 상태, 이미 발생한 사건, 실제 물리 시각 및 공분산, 모델/계수 해시를 포함. 같은 이력을 재생하면 동일 결과가 나오는지 구현 시험한다.
- 물리 검증과 게임/운영 정책 평가를 분리한다. 정상 설정에서 표본 통계가 일치하는 것과 노즐 유지보수 레버를 변경해 실제 결함률이 개선되는 것을 별도의 검증으로 취급한다.

추천 적재 스키마: coefficient_id, physical_or_empirical, value, unit, component_family, head_nozzle, recipe, test_conditions, source_url, source_locator, measurement_method, measurement_uncertainty, calibration_dataset_id, validation_dataset_id, applicability, evidence_status. 값이 없으면 null+not found 사유를 둔다. 제조사 사양, 문헌 측정값, 프로젝트 fitting 결과, 설명용 가상 숫자의 provenance를 구분한다. 근거: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://doi.org/10.59161/JCGM100-2008E ; https://arxiv.org/pdf/2002.01527 ; https://pp.bme.hu/ee/article/download/856/475/4773

추천 검증 사다리: V0 차원/단위·좌표 변환 단위시험 → V1 접착 유리판 장비 반복성 → V2 실제 젖은 페이스트 pre-AOI → V3 실제 온도 프로파일의 리플로 전후 → V4 제품/노즐/속도 독립 조건 검증 → V5 운영 레버의 독립 현장 효과 검증. 현 단계 문헌 검토에 의해 V0 설계를 할 수 있지만 V1–V5 합격은 not found. 장비 사양을 실제 정확도에 대한 독립 검증으로 승격하지 않는다.

## 8. 조사 한계 및 증거 판정

확립된 결과: 강체 좌표변환 및 공분산 전파, 계면에너지/곡률압력/점성 저항의 물리, 공개 실험에서 관찰한 전후 위치 변화. 관련 근거는 https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.3311/pp.ee.2008-1-2.08 ; https://doi.org/10.37665/smt.v34i2.16 이다.

일반적인 실무 기준: IPC-9850A에 따른 장비 처리량/정밀도 시험, SPI/pre-AOI/post-AOI의 구분, 생산 제품의 별도 검증. https://www.ipc.org/TOC/IPC-9850A.pdf ; https://arxiv.org/pdf/2002.01527

조건 의존/논쟁: 부품 크기에 따른 방향별 복원력 및 합금별 자기정렬의 정도, 비선형 회귀의 성능과 다른 보드로의 일반화. https://doi.org/10.37665/smt.v34i2.16 ; https://doi.org/10.1108/09540910410517040 ; https://arxiv.org/pdf/2002.01527

not found 목록: 범용 노즐 단독 기계 σ, 속도별 기울기 B 및 β, 피듀셜 단독 기계 오차의 보편값, 진공/전력 소비에서 장착 오차를 직접 예측하는 독립 측정계수, 동일 SAC305 페이스트의 전 온도 범위 유효 감쇠 및 독립 K,C, 모든 부품군의 λ 또는 k, 완전히 등록된 원본 전후 이미지/정확한 명령/불확도/이력 결합 공개 데이터셋, 실제 독립 홀드아웃 결과. 검색어에는 SMT component shift pick and place, self-alignment reflow, fiducial nozzle repeatability, IPC-9850, AOI paired images, open dataset, SAC viscosity/surface tension을 포함했다. 일부 출판사 원문은 403/429 또는 캐시 오류가 발생했다. IPC 공개 파일은 목차와 소개만 확인 가능했다. PDF 스크린샷은 IPC 공개 소개에서 성공했고 여러 논문 PDF에서는 캐시 오류로 실패하여 공개 원문의 텍스트·그림 설명을 읽었다. 따라서 시각적으로 확인되지 않은 정밀 그래프 좌표를 원자료처럼 사용하지 않았다. 미발견은 부존재의 증명이 아니다.

본 보고서의 임의 설계 선택: 강체 수동 칩 우선, 혼합효과 및 과감쇠 축약식, SI 단위, 상태분리, 보드 기준 데이터 분할, H124-P/R 조건 및 판정 예산 방식. 모두 검증 전 제안이며 제조 공차로 채택하려면 실제 제품 요구와 측정능력의 승인이 필요하다.

## 9. 권고 사항별 출처 URL 매핑 (최종 표)

| ID | 권고 / 엔진 판정 | 직접 지지하는 출처 URL | 남은 검증 |
|---|---|---|---|
| R1 | IPC-9850A 시험과 실제 페이스트 장착 오차를 분리 | https://www.ipc.org/TOC/IPC-9850A.pdf ; https://arxiv.org/pdf/2002.01527 | 실제 제품별 보정 |
| R2 | 피듀셜 기반 좌표 변환, 독립 검사점, 편심/리드 끝 오차 | https://doi.org/10.1007/s00170-003-1765-0 ; https://www.ipc.org/TOC/IPC-9850A.pdf ; https://doi.org/10.59161/JCGM100-2008E | 장비 교정 행렬·불확도 |
| R3 | 보드/노즐 공유 편향과 부품별 산포, 실패 사건 분리 | https://doi.org/10.1108/SSMT-03-2021-0007 ; https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf | 독립 노즐 반복성/드롭 확률 |
| R4 | 처리량과 축 운동속도/정착시간 분리, 진공·가속·하중 실측 | https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.juki-smt.com/en/products/placement.php ; https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf | 속도-정밀도 계수 not found |
| R5 | 사양을 prior로만 사용하고 Cpk/σ/편향 분리 | https://global.yamaha-motor.com/business/smt/mounter/ ; https://www.juki-smt.com/en/products/placement.php ; https://h24-files.s3.amazonaws.com/35043/627166-9gVTN.pdf ; https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm | 동시 동일조건 시험 |
| R6 | SPI 기반 젖은 페이스트 위치 보정 및 pre-AOI 검증 | https://arxiv.org/pdf/2002.01527 ; https://doi.org/10.1016/j.promfg.2020.01.029 | S3/S4 분리 측정과 독립 fitting |
| R7 | 리플로는 독립 전이, 계면 에너지·감쇠 기반 축약식 | https://pp.bme.hu/ee/article/download/856/475/4773 ; https://doi.org/10.1016/j.microrel.2013.10.010 ; https://doi.org/10.1108/09540911211214640 | 유효 K,C,k, 접촉각 및 온도 이력 |
| R8 | 방향별 계수 및 부품군/단자/패드별 적용범위 | https://doi.org/10.37665/smt.v34i2.16 ; https://doi.org/10.3311/pp.ee.2008-1-2.08 ; https://doi.org/10.1108/09540910410517040 | 방향별 독립 검증 |
| R9 | 실제 열이력·액상 시간 반영, 고체화 이후 위치 동결 근사 | https://doi.org/10.1108/SSMT-08-2024-0052 ; https://journal.smta.org/index.php/smt/article/download/16/10 | TAL/온도별 동적 위치 데이터 |
| R10 | 공개 전후 사진은 정성 또는 도표 재현 자료로 한정 | https://pp.bme.hu/ee/article/download/856/475/4773 ; https://jamt.utem.edu.my/jamt/article/download/4292/3399/ ; https://www.electronics.org/system/files/technical_resource/E9%26S17_02.pdf ; https://link.springer.com/article/10.1007/s00170-025-17227-7 | 완전 원본 정합 이미지 not found |
| R11 | 보류 데이터, 독립 계측, 사전등록 공차 및 제품 규격 분리 | https://doi.org/10.59161/JCGM100-2008E ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.electronics.org/news-release/ipc-releases-j-revisions-two-leading-standards-electronics-assembly | 블라인드 검증 미실시, 제품 공차 not found |
| R12 | 공장 틱과 실제 부품 사건 분리, 입력/계수/좌표/상태 재현 | https://research.tudelft.nl/files/52608995/Mechatronic_design_for_repeatability_PPH_Verstegen.pdf ; https://arxiv.org/pdf/2002.01527 ; https://doi.org/10.59161/JCGM100-2008E | 프로젝트의 구현·재생 검증 |

