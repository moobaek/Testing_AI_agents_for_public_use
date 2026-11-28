---
id: T102-webgpt-data
question_id: T102
domain: quality-metrology-maintenance
source: webgpt-data
title: 영상 치수 검사의 배율·왜곡 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIMENSION_VISION_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T102 연구 보고서 — 공개 데이터 · 벤치마크 · 오픈소스: 평면 카메라 길이 계측의 독립 재현

조사일: 2026-11-29. Deep Research 미사용. 기존 종합 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T102/webgpt.md 을 먼저 GitHub로 읽었다(읽은 blob SHA: 6eb48a20dde71647031294924ae2195786f99bc9). 그 보고서의 투영/왜곡/열 드리프트 이론 및 Nogueira, Li, Caja, Oviedo-Montaño, Adamczyk 등의 자료는 재조사 대상에서 제외하고, 재사용할 수 있는 새로운 데이터와 소프트웨어, 계량기관의 실험 기록을 중심으로 조사했다. 기존 보고서의 식을 그대로 재서술하지 않고 데이터로 어떻게 식별·검증할 것인지에 한정한다.

## 0. 결론과 증거의 등급

**채택 제안: 실제 제품 길이와 검사기의 관측값을 분리한 평면 투영 + 역교정 관측 모델을 유지하되, 공개 자료를 단일 정확도 숫자로 합치지 말고 검증 목적별로 네 개의 독립 증거 묶음을 운영한다.**

1. 계량기관 기준기/교정 절차: NIST SRM 2800, 5001 및 SRM 5000 관련 overlay 측정 보고서, NBS의 interferometer-CMM 비교. 추적성·좌표 오차·반복 측정 설계에 사용한다.
2. 산업 이미지: NIST AMMT의 실물 도트 그리드와 별도 checkerboard 이미지, 산업용 면 스캐너의 2D/3D 교정 자료. 실제 영상 처리와 위치별 매핑을 검증한다.
3. 시간·기하 벤치마크: MCalib의 독립 모션캡처 자료, METRIC의 합성/실물 교정 자료, 복수 카메라 및 초점 변경 자료. 기하 모델의 구조 및 적용 범위 검증에 사용한다.
4. 재현 코드: mrcal, Schöps 등의 generic camera calibration, 보조 edge/caliper 테스트. 계산의 정확성·교정 불확도·모델 불일치를 확인한다.

근거와 한계: https://doi.org/10.6028/NIST.SP.260-165 ; https://tsapps.nist.gov/srmext/certificates/archives/2800.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf ; https://doi.org/10.18434/M32233 ; https://doi.org/10.17632/wf2gfcsxch.2 ; https://koonyook.github.io/MCalib/ ; https://doi.org/10.3390/info14060314 ; https://mrcal.secretsauce.net/tour-cross-validation.html ; https://github.com/puzzlepaint/camera_calibration .

| 등급(본 보고서의 분류) | 요구 조건 | 허용되는 주장 |
|---|---|---|
| A | 개별 인증 기준값, 기준기 불확도, 카메라 원영상/좌표, 위치·높이·시간, 별도 교정/검증 분할 | 해당 장비·조건에서 물리적 길이 예측 승인 |
| B | 추적성 있는 기준의 공개 비교값 또는 불확도 예산, 일부 원자료 결손 | 특정 관측량의 제한된 실측 대조 |
| C | 실제 영상·독립 기하 라벨 또는 명목 기준값, 인증 불확도 없음 | 기하/추출/일반화 시험, SI 길이 정확도 승인 금지 |
| D | 합성 입력, 코드·분석적 기대값 | 방정식·단위·상태 전이 검증 |

[확립] 추적성은 문서화된 교정 사슬과 측정 불확도가 전제된다. 논문에서 정밀하다고 보고한 값, 인쇄 격자의 명목 피치, 카메라가 스스로 추정한 픽셀 좌표를 동일한 독립 참값으로 취급할 수 없다. https://www.bipm.org/en/doi/10.59161/jcgm200-2012 ; https://doi.org/10.59161/JCGM100-2008E .

[결손] 위 A의 모든 필드를 포함하는 완전한 공개 평면 길이 데이터(개별 기준기 인증값+불확도+복수 영상 위치 원시 짝측정+standoff/열 이력+정비 개입 및 소요시간): **not found**. 개별 장비별 재교정·청소 전후의 실제 길이오차 및 생산능력 변화가 짝지어진 공개 자료도 **not found**. 공개 영상 수가 많다는 사실로 이 결손을 보충하지 않는다.

### 가정 및 범위

- 대상은 하나의 평면에 있는 정의된 두 점 또는 선 사이의 길이. 선 중심 간격과 외곽 에지 간격은 서로 다른 measurand이다.
- TAKT의 틱 크기와 검사 장비 사양/실제 제품 공차는 미제공. 아래 시험 계약의 수치는 모두 예시 제안이며 제품 기본값이 아니다.
- 재현 자료의 크기는 원문/배포 페이지에 표시된 값이다. 이 조사에서 대형 ZIP의 실제 다운로드, 해시 검산, 재교정 코드 실행, 현장 실험을 수행하지 않았다. 제공된 해시는 배포자가 공개한 해시이지 검산 결과가 아니다.
- 공개 접근 가능과 재배포 허가는 별개이다. 논문의 공개 라이선스가 외부 링크 영상 전체의 라이선스라는 가정을 하지 않는다. 라이선스 또는 원시값을 확인하지 못한 항목은 not found.
- 분류 태그: [확립] 표준·수학 정의, [관행] 계측 및 재현 절차, [조건부] 특정 데이터/실험에서 성립, [논쟁/결함] 해석·모델·자료 문제가 있음, [제안] 이번 조사에서 정한 구현/시험 계약. not found는 조사 범위에서 확보하지 못했다는 의미이다.

## 1. (a) 데이터가 요구하는 공정 경계와 측정 필드

계측과 생산의 분리를 위한 최소 공정 경계(제안): 실제 제품 인계 → 자원 예약 → 표준/제품 배치 → 위치·Z·조명·초점 설정 → 영상/에지 좌표 수집 → 고정된 교정 버전 역변환 → 길이·불확도 → 합격/재검/보류 → 자원 반환. 교정·청소·교체·예열은 별도 자원 점유와 장비 상태 변화로 기록한다. 검사기가 바뀌어도 실제 제품 길이는 자동으로 바뀌지 않는다.

다음 표는 공개 자료를 시뮬레이터에 연결할 때의 수집 계약이다. 출처는 필드가 필요한 이유를 보여주는 원자료이며 모두가 실제 필드 전체를 제공한다는 뜻은 아니다.

| 측정량 | 단위 | 최소 독립 계측/수집 절차 | 신규 공개 실물 사례 |
|---|---|---|---|
| 기준 길이 L_ref, measurand | mm | 인증선의 중심/에지 정의, 인증서·개별값·기준온도·포함인자 | SRM 2800 https://tsapps.nist.gov/srmext/certificates/archives/2800.pdf |
| 객체면 스케일 s_x,s_y | mm/px | 동일 높이에서 인증 간격 및 양 끝 영상 좌표; 전체 FOV 반복 | NIST overlay 보고서 Fig.10 https://doi.org/10.6028/NIST.SP.260-165 |
| 렌즈 왜곡/좌표 잔차 | px 또는 무차원 | 시야 중앙과 주변, 각도별 격자 대응점, 별도 영상으로 잔차 지도 | mrcal https://mrcal.secretsauce.net/tour-cross-validation.html |
| standoff Z, 자세 R,d | mm, rad, mm | 카메라 중심 기준 깊이 또는 독립 기계적 높이+오프셋; 독립 스테이지/레이저 트래커 | 면 스캐너 데이터 https://doi.org/10.17632/wf2gfcsxch.2 |
| 에지/점 국소화 | px | 동일 표준 고정 반복, subpixel phase, 대비/방향별 좌표 오차; 길이의 양 끝 공분산 | NBS 격자 표식 반복 https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ |
| 시간·열·초점 이력 | s, K, 장비별 초점 단위 | 프레임 시각, 전원·온도, 렌즈/초점/노출 버전, 유지보수 구간 | NBS Fig.9–10 https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ ; CIN-CAL https://huggingface.co/datasets/Hurtubisedavid/CIN-CAL |
| 독립 3D 위치/입력 이력 | mm 또는 m(원본 단위 보존), s | 교정과 별개 시스템의 동기화된 좌표 | MCalib https://koonyook.github.io/MCalib/ |
| 개입 효과·자원 소비 | mm, px, s | 전/후 동일 기준기, 대조 세션, 작업 시작/종료, 실제 정지 및 생산 완료 | 완전한 공개 자료 not found; 기준기 안정성 절차 https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc37.htm |

저장 단위 제안: 내부 길이 mm, 시간 s, 픽셀 px, 온도차 K. 원본의 단위·좌표계·영상 원점·방향·crop·binning을 잃지 않도록 별도 메타데이터로 저장한다. NBS의 표 단위 문제(§3.4 참조)처럼 단위가 모호하면 자동 환산하지 않는다. 센서의 픽셀 피치와 객체면의 mm/px를 분리한다.

## 2. (b) 재현에 필요한 최소 수식과 추정량

### 2.1 공간 기하의 검증 계약

[확립/특수화] Zhang, 2000, IEEE TPAMI, 22(11), 평면 교정 https://doi.org/10.1109/34.888718 ; OpenCV 공식 카메라 모델 https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html . 기존 보고서의 모델을 데이터용 기호로 요약한다.

평면 점 $P_i=(X_i,Y_i,0)^T$ (mm), 카메라 좌표 $C_i=R P_i+d$ (mm). $R$은 회전, $d$는 병진(mm), $x=C_{ix}/C_{iz},y=C_{iy}/C_{iz},r^2=x^2+y^2$는 무차원. Brown 계열의 5계수 모델은

$$
a=1+k_1 r^2+k_2 r^4+k_3 r^6,\quad
x_d=xa+2p_1xy+p_2(r^2+2x^2),\quad
y_d=ya+p_1(r^2+2y^2)+2p_2xy.
$$

$k_i,p_i$는 이 정규화에서 무차원. 영상점 $m_i=(f_x x_d+c_x,f_y y_d+c_y)$ (px). $f_x,f_y,c_x,c_y$는 px. 왜곡을 제거한 점의 평면 역변환은 동차 좌표로 $H^{-1}$, $H=K[r_1,r_2,d]$ ($K$ 내참수 행렬, $r_1,r_2$는 $R$의 열). 실제 상태 $\theta_t$로 투영하고 저장된 교정 $\hat\theta_c$로 역변환한다.

$$
m_{i,t}=F_{\theta_t}(P_{i,t})+b_{e,i}(q_t)+\epsilon_{i,t},\quad
Y_t=\|G_{\hat\theta_c}(m_{2,t})-G_{\hat\theta_c}(m_{1,t})\|_2 .
$$

$b_e,\epsilon$는 px 벡터, $q_t$는 조명/초점/에지 유형, $G$는 역투영(mm), $Y$는 관측 길이(mm). 평면 밖의 물체 또는 알려지지 않은 깊이는 이 역변환의 가정 위반이다. 자료에서 raw image가 없으면 좌표 검증으로 제한한다. 참값 $L=\|P_2-P_1\|_2$와 $Y$를 별개 열로 둔다.

정면 동일 평면에서 $s_x=L_{ref,x}/\Delta u$ (mm/px), $s_y=L_{ref,y}/\Delta v$ (mm/px); $Z_0,f_0$에서 교정 후의 길이 배율은

$$
Y/L=(f_t/f_0)(Z_0/Z_t),\quad
\delta Y/L\simeq\delta f/f_0-\delta Z/Z_0 .
$$

$Z$는 mm, $f$는 px. 조건이 유효한 경우의 수학적 귀결이다. $s$의 상대 Z 민감도 $\partial\ln s/\partial Z=1/Z_0$와 관측 길이의 상대 민감도 $\partial\ln Y/\partial Z=-1/Z_0$를 혼동하지 않는다. 텔레센트릭은 실제 Z 스윕에서 민감도를 따로 추정하고 아핀 분기로 처리한다. 근거: https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html ; https://doi.org/10.17632/wf2gfcsxch.2 (독립 자세 자료 후보이며 텔레센트릭 민감도 인증 자료가 아님).

### 2.2 공개 좌표 데이터에서 무엇을 추정할 것인가

[제안] 참조점 $P_j$와 카메라 관측점 $m_j$가 있는 경우, 교정 잔차 $r_j=m_j-F_{\hat\theta}(P_j)$ (px). 교정 이미지가 아니라 독립 이미지의 위치·길이·각도별 평균 잔차를 보고한다.

$$
RMSE_{px}=\sqrt{\frac{1}{N}\sum_{j=1}^{N}\|r_j\|^2},\qquad
e_{L,j}=1000(Y_j-L_{ref,j})\;[\mu m].
$$

$N$은 평가 대응점 수(벡터 norm, 좌표 성분 수로 나누지 않음). 이 두 지표의 단위를 혼합하지 않는다. 동일한 점의 양쪽 에지 오차가 독립·등분산이라는 가정 없이 길이의 반복성을 계산한다. 단일 축에서

$$
u_{L,edge}^2=s^2(\sigma_1^2+\sigma_2^2-2C_{12}).
$$

$s$는 mm/px, $\sigma_i$는 끝점 좌표 표준편차(px), $C_{12}$는 공분산(px²), $u_L$은 mm. 2D에서는 길이 함수의 Jacobian을 사용한다. 동일 기준기의 공유 오차는 반복 횟수에 비례하여 줄지 않는다. GUM 근거 https://doi.org/10.59161/JCGM100-2008E ; mrcal의 projection uncertainty 구현 https://mrcal.secretsauce.net/uncertainty.html .

[조건부] 독립·등분산 잔차의 선형화에서 교정 파라미터 공분산 $C_\theta\simeq\sigma_{px}^2(J^TJ)^{-1}$, $J$는 영상 좌표의 파라미터 Jacobian. 공분산의 각 항은 해당 파라미터 단위의 곱. 실제 가중 최소제곱/게이지 자유도/상관은 해당 구현을 따른다. 모델 불일치가 있으면 이 식의 작은 값이 실제 정확도를 보증하지 않는다. mrcal의 독립 교정 비교 예제 https://mrcal.secretsauce.net/tour-cross-validation.html ; Schöps et al., CVPR 2020 https://openaccess.thecvf.com/content_CVPR_2020/html/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.html .

두 독립 교정으로 같은 점을 예측한 차이 $\Delta$의 공분산은 일반적으로 $C_A+C_B-C_{AB}-C_{BA}$. 독립이면 교차 공분산 0. 동일한 잘못된 표적을 쓰면 두 교정의 공통 편향은 이 비교에서 검출되지 않을 수 있다(수학적 귀결). 따라서 교정 간 일치와 인증 길이 비교를 따로 둔다.

### 2.3 드리프트와 반복성 — 데이터로 분리하는 최소 상태

[관행] NIST 측정 프로세스의 안정성·체크 표준·드리프트 평가 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc37.htm . NBS의 실제 시계열 및 반복 위치 방문 https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ .

[제안] 같은 기준기, 같은 Z·위치·방향·초점·온도 블록 g 안에서 관측 $Y_{g,i}$의 반복성은

$$
s_{rep,g}=\sqrt{\frac{1}{n_g-1}\sum_{i=1}^{n_g}(Y_{g,i}-\overline Y_g)^2},
\quad b_g=\overline Y_g-L_{ref,g}.
$$

$n_g$는 그 그룹의 반복 관측 수, $n_g\ge2$, $s_{rep},b$는 mm. 시간 간격이 길어 드리프트가 혼합된 산포를 순수 반복성으로 사용하지 않는다.

최소 시뮬레이터 상태로 무차원 잔여 배율 편향 $\beta_n$을 사용한다.

$$
\beta_{n+1}=\beta_n+a_T(T_{n+1}-T_n)+v_b\Delta t+
q_b\sqrt{\Delta t}\xi_n,\quad
Y_n=L_n(1+\beta_n+g_m\Delta Z_n)+B_{field,n}+B_{edge,n}+\epsilon_n.
$$

$T$는 측정된 장비 온도(K), $\Delta t$는 s, $a_T$는 K⁻¹, $v_b$는 s⁻¹, $q_b$는 s⁻¹/², $\xi$는 평균 0 분산 1인 제안 난수; $g_m$은 mm⁻¹, $\Delta Z$는 mm, $B,\epsilon$는 mm. 이미 앞의 투영/역교정에서 계산한 효과를 이 잔여항에 중복시키지 않는다. 실제 교정은 저장된 $\hat\theta$ 및 불확도 갱신 사건이고, 물리 렌즈가 반드시 바뀌는 것은 아니다. 느린 잔여 상태의 확률과정 형태, 실제 계수, 청소/교체의 reset 분포: not found. 이 모델은 가정이지 열 드리프트의 보편 법칙이 아니다.

등간격 A-B-B-A 측정의 차이 추정량 $(B_1+B_2-A_1-A_2)/2$는 선형 시간 드리프트를 상쇄한다(각 시점의 합이 같다는 대수적 귀결). 실제 기준기 교정 사례는 SRM 5001의 ABBA 및 NBS 비교 https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ . 시간 차이나 비선형 열 이력이 있으면 상쇄 보장 없음. 기준점 반복 방문의 잔차를 보존하여 별도 drift 적합에 사용한다.

## 3. (d) 추적성에 가장 가까운 새 공개 계량기관 증거

### 3.1 SRM 2800 — 선폭이 아니라 선 중심 간격의 기준

NIST, SRM 2800, *Microscope Magnification Standard*, 공개 보관용 인증서 예시(2002-08-09), 7쪽. https://tsapps.nist.gov/srmext/certificates/archives/2800.pdf . 관련 개발 소개: James E. Potzick, 1996, NIST, https://www.nist.gov/publications/new-nist-certified-length-microscale .

- 입수: 인증서 예시 PDF는 무료 열람. 실물과 그 실물에 대응하는 인증서는 NIST SRM 프로그램 https://www.nist.gov/srm 에서 확인해야 함. 현재 구매 가능 재고 not found.
- 시료: 융융 석영 기판 25×75×2.3 mm, 중심 간 선 간격의 범위 약 ±1 µm에서 ±5 mm. 기준 온도 20°C, 인증 위치는 fiducial 선 부근 수직 중심의 ±15 µm 범위. 인증된 것은 지정 중심 간격이며 선폭 전체가 인증되는 것이 아님.
- 데이터 위치: Table 1 불확도 구성요소, Table 2(7쪽) 개별 인증값 표의 양식, Fig.9 예시 그래프. 공개본에 SAMPLE 표시; 개별 시리얼 실물의 값으로 복사 금지. 인증서에 기재된 확장불확도는 k=2, 약 95%의 취지로 제시된다. 특정 시리얼의 실제 좌표·인증값 not found.
- 라이선스: NIST 저작권 안내 https://www.nist.gov/copyrights-disclaimers ; 제3자 자료 및 별도 표기 예외를 확인. 실물 소유와 데이터의 재배포는 별개.
- 검증: 스케일, 기준 온도·위치의 조건, 참조 불확도 레지스트리. 전체 시야 임의 위치에서 보이는 선폭, 카메라 에지 편향, 정비 효과는 이 인증서만으로 검증 불가.

판정 B의 메타데이터 fixture. 표본 인증값을 채워 넣어 가상의 참값으로 만들지 말 것. 출처: 위 SRM PDF 및 NIST SRM 프로그램.

### 3.2 실제 복수 영상 위치 측정 — NIST overlay 인증 실험

Stocker, Silver, Attota, Jun, 2007, NIST Special Publication 260-165. https://doi.org/10.6028/NIST.SP.260-165 ; 원문 PDF https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-165.pdf .

이 자료가 중요한 이유는 표준을 시야 중앙에 한 번 찍은 예시가 아니라 **기준기와 시야 내 위치/방향을 변화시킨 실제 계량기관 실험**을 기술한다는 점이다. 단, 주 검증량은 두 패턴의 differential overlay이고 일반 평면 제품의 절대 에지 간 길이가 아니다.

| 원자료 위치(인쇄 쪽) | 공개된 증거 | 무엇을 검증/검증 불가 |
|---|---|---|
| p.17 Fig.10 및 관련 본문 | SRM 2800을 100× 조건에서 시야를 따라 이동시키며 4개 각 방향으로 스케일 측정; NIST Linescale Interferometer 추적성 | 위치·방향별 스케일 시험 설계; 실제 좌표별 수치표 not found |
| p.12 §4 | 유효 스케일 약 41.15 ± 0.20 nm/px(저자 표현) | 객체면 배율의 실측 예; ±값을 곧바로 단일 프레임 1σ로 사용 금지 |
| p.11 Table 2 | overlay 불확도 예산, 아래 표 | 항목 구분의 수치 예; 다른 장비 길이 모델 prior로 사용 금지 |
| p.10 Fig.5 | 체크 표준의 관리도 | 시간 안정성 모니터링 구조; 전체 timestamp CSV not found |
| p.16 관련 본문 | 0/180° feature reversal 및 FOV 오차 관련 분석 | 위치·방향에 따른 시스템 편향과 reversal; 일반 에지 영상의 독립 길이 정답 아님 |

출처: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-165.pdf . PDF 본문/그림 설명을 확인했으나 그림 이미지 조회에는 접근 오류가 있었음. 그래프 좌표를 수치화하지 않았다.

Table 2의 항목별 표기값 예(단위 nm, 이 보고서의 재분류가 아니라 원문 overlay 불확도 구성요소):

| 항목 | 보고값 |
|---|---:|
| 측정 반복성 | 전형적으로 1 nm 미만, 1σ |
| pixel placement/response | 1.10 |
| tool-induced shift 보정 | 0.50 |
| 스케일 관련 구성요소 | 0.20 또는 0.40 (절대 overlay ≤63 nm 또는 63–125 nm 구간) |
| 체크 표준의 FF/RR 구성요소 | 0.30/0.25 또는 0.60/0.50 (해당 원문 구간) |

같은 보고서 Table 2 및 §4: https://doi.org/10.6028/NIST.SP.260-165 . 이 수치들은 특정 현미경/overlay 구조에 귀속된다. 41.15 nm/px는 0.00004115 mm/px로 환산된다(계산). FF/RR처럼 다른 운전/방향 모드에 대한 결과를 섞지 않는다. 개별 SRM 인증값과 FOV 위치별 raw pixel 좌표, 프레임 시각·Z, 실제 기준기의 전체 공분산: not found.

입수/규모: 보고서 PDF 본문 인쇄 18쪽. 별도 다운로드 가능한 원시 데이터 패키지와 크기 not found. 저작권 안내 https://www.nist.gov/copyrights-disclaimers . 등급 B: 실제 추적성 있는 FOV 측정의 명시적 근거로 채택하되 절대 길이의 완전한 paired validation에는 사용하지 않는다.

### 3.3 SRM 5001 — 위치별 좌표 인증의 구조와 불확도

NIST SRM 5001, 2D grid 관련 공개 예시 인증서, https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf (12쪽, 2018 개정). 27×27 표식, 피치 5 mm인 석영 격자; 인증 기준점은 한 행/열씩 건너 선택(14×14=196개라는 것은 배치에서의 계산). 개별 좌표 편차는 해당 시리얼의 인증 표를 사용해야 한다. 예시 인증서는 SAMPLE이며 실제 개별 좌표의 수치 자료가 아니다.

원문 Table 1(p.2)의 구성요소 중 다음과 같은 항목이 있다.

| 구성요소 | 보고된 수치/형태 |
|---|---|
| scale comparator 관련 항목 | 1.7 nm |
| Linescale Interferometer | 3 nm + 0.07×10⁻⁶ L (같은 길이 단위) |
| error map | 5 nm |
| line geometry | 6 nm |
| Nikon 반복성 | 3 nm |

p.6의 불확도 식:

$$
u_c(L)=3.5\times10^{-8}L+8.7\ {\rm nm},\qquad U=2u_c .
$$

$L$은 거리(0–183.85 mm의 인증서 범위), 식에서 동일 길이 단위로 환산한다. 예: L=100 mm에서 $u_c=3.5+8.7=12.2$ nm, $U=24.4$ nm(계산 예시이며 실제 카메라의 정확도 아님). p.4–5 Fig.2–3은 scale 비교와 오차 맵 관련 그림. 같은 에지의 반복이 약 2 nm를 약간 넘고 서로 다른 안/밖 에지 비교의 산포가 약 5.5 nm인 사례를 구분하며 line geometry 항목에 6 nm를 배정한다. 인증서 자체가 일부 항목의 보수적 산정(중복 가능성)을 설명한다. 출처: https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf . 예시의 Table 1 페이지 이미지를 확인했다.

입수: 실물 및 개별 인증서는 https://www.nist.gov/srm ; 예시 PDF는 공개. 라이선스 https://www.nist.gov/copyrights-disclaimers . 실제 개별 인증 좌표/불확도 및 여러 영상 위치의 카메라 픽셀 관측 CSV not found. 따라서 nominal grid를 사용한 수학 테스트와 실제 certified grid를 구분한다. 피치가 5 mm라는 명목값으로 나노미터 정확도를 주장하지 않는다. 등급 B(추적성·예산 구조) 및 D(명목 fixture).

### 3.4 NBS의 실제 interferometer-CMM 격자 비교 — 시간·반복·독립 참조

Theodore Doiron, 1988, *Grid Plate Calibration at the National Bureau of Standards*, Journal of Research of the National Bureau of Standards 93(1), 41–51. 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ ; PDF https://nvlpubs.nist.gov/nistpubs/jres/093/jresv93n1p41_A1b.pdf .

입수/크기: 11쪽 공개 논문. 원시 CCD 영상·점별 원시 로그 파일, 별도 소프트웨어 패키지 및 바이트 크기 not found. NIST 저작권 안내 https://www.nist.gov/copyrights-disclaimers .

[조건부] 실제 독립 간섭계 기준과 광학 표식 위치의 반복 측정은 다음 조건으로 설명된다.

| 원문 기록 | 수치 및 해석 |
|---|---|
| 광학 표식 및 배율 논의 | 10–20 µm 선폭의 grid mark 반복 위치 산포 0.2–0.4 px 정도; 약 0.2 µm/px의 고배율 사례 |
| 해상도/적용 범위 논의 | 약 0.15 µm/px보다 높은 배율의 경우 회절의 한계 언급; 20 µm 선폭 예 약 0.5 µm/px, 250 µm 표식 예 약 2 µm/px |
| CMM 및 비교 기준 | 간섭계 위치 분해능 0.02 µm 미만(분해능은 U가 아님), 길이 15 cm 미만의 linescale 기준 불확도 0.02 µm 미만이라는 보고 |
| 측정 방법 Fig.9–10 | 90° 회전 두 방향에서 각 두 번, 총 네 번 패스. 기준 표식 재방문으로 시간 드리프트 기록. 점당 약 2–3분, 5–10점마다 재방문; 열적 안정화 약 2시간 사례 |
| Table 1 | JSB01 81점, 115×115 mm, 보고 불확도 0.33 µm; JSB24 45점, 120×120 mm, 0.45 µm |
| Table 2–3 및 Fig.11 | 서로 다른 길이 구간의 linescale 대조 요약, Table 3의 길이 20–120 mm에서 pooled SD 0.22–0.31 µm |

모든 수치: https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ . 논문의 불확도 산정 방식은 당시의 apparent SD의 세 배 등을 사용하며 현대 GUM의 k=2 확장불확도로 간주하지 않는다. CMM과 기준기 오차를 포함한 산포를 카메라의 개별 에지 sigma로 옮기지 않는다. CMM 시스템의 전형적 불확도 0.3–0.6 µm도 전체 장치에 해당한다.

[논쟁/결함] Table 2/3의 average difference 헤더에 mm로 기재된 항목과 Fig.11의 µm 표기/문맥 사이에 단위상 불일치가 보인다. JSB01의 3σ를 0.035 µm로 적은 본문과 Table 2의 구간별 SD 0.05–0.10 µm 사이에도 동일 분모·동일 집합이라 가정하면 일관되지 않는 부분이 있다. 오탈자 여부 또는 서로 다른 집단을 뜻하는지 not found. 원문 PDF 텍스트와 PMC 표시를 참고했으며 PDF의 해당 페이지 스크린샷 호출은 접근 오류가 발생했다. 따라서 숫자 자릿수를 임의로 고치지 않고 원문 그대로 보존, 단위 불명 평균열을 자동 점수에서 제외한다. 출처: 위 PMC 원문 Table 2–3/Fig.11.

이 실험의 격자 위치는 CMM의 물리 측정 위치이며 카메라 시야 내부의 pixel position sweep과 동일하지 않다. 기준 표식을 반복 방문한 드리프트 기록을 검사기 상태 추정 구조에 참고할 수 있지만 실시간 열 계수의 원시 timestamp/온도/픽셀 짝자료는 not found. 등급 B. 검사기의 반복성 및 시야 내 실제 길이 정확도는 서로 다른 실험으로 평가해야 한다.

## 4. 실제로 다운로드 경로가 있는 산업용 영상과 기하 데이터

### 4.1 NIST AMMT layer camera — 산업 영상, 별개 두 종류의 교정 타깃

Brandon Lane, Ho Yeung, 2020, *Process Monitoring Dataset from the Additive Manufacturing Metrology Testbed (AMMT): Overhang Part X4*, Journal of Research of NIST 125:125027. https://doi.org/10.6028/jres.125.027 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10871811/ . 데이터 DOI https://doi.org/10.18434/M32233 ; 조사에서 고정한 버전 1.1 배포 https://data.nist.gov/pdr/lps/ark%3A/88434/mds2-2233/pdr%3Av/1.1.0 .

| 파일/범위 | 배포 표시 및 재사용 |
|---|---|
| Layer Camera Metadata.zip | 21.2 MB; 게시 SHA-256 2a67742c02844d8584a0e61e88c2356b9dc36ec5b9f39935eb08386cd11a3ebc; 먼저 받을 최소 자료 |
| DotGrid_2000x2000.tif | 2,000×2,000 px, 도트 그리드 영상; §5.2, Table 2/Figs.13–15 |
| Checkerboard_2000x2000.tif | 별도 checkerboard 영상; §5.2, Figs.13–15 |
| SecondaryCamera_Laser00.tif | 보조 카메라 관련 좌표 연결 예 |
| LayerCamera_PNGs.zip | 8.27 GB, 실제 적층 공정 영상 |
| DAQ.zip | 1.21 GB, 수집 데이터 |
| XYPT Commands.zip | 388.7 MB, 명령 데이터 |

배포 링크: https://data.nist.gov/pdr/lps/ark%3A/88434/mds2-2233/pdr%3Av/1.1.0 ; 논문 https://doi.org/10.6028/jres.125.027 . NIST 데이터 이용/저작권 조건 https://www.nist.gov/copyrights-disclaimers (파일별 별도 제한이 있으면 우선). 데이터 패키지 실제 파일 다운로드·해시 검증은 미실행.

측정 조건: Basler acA3800-10gm, Edmund #58-000 8.5 mm 렌즈, 센서 피치 1.67 µm/px, 잘린 영상 2000×2000 px. 보고된 객체면의 국소 스케일은 X 약 63–71 µm/px, Y 약 58–63 µm/px. 도트 그리드는 50×50점, 명목 원 지름 0.5 mm, 명목 피치 1 mm; checkerboard #12-202 명목 피치 1.4 mm. 조명은 470 nm 청색의 세 방향 조건. 근거: 같은 논문 §5.2, Table 2, Figs.13–15 https://doi.org/10.6028/jres.125.027 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10871811/ . 픽셀 피치와 객체면 스케일 차이를 보여주는 유용한 실물 fixture이다.

결함/한계: 표준의 개별 인증 위치·길이·불확도 not found. 카메라가 계산한 영상 간 정합과 상대 좌표를 독립 참값으로 취급하지 않는다. 두 타깃 이미지의 정확한 촬영 시간/동일 Z 여부, raw standoff 시계열, 에지 참값, 교정 작업의 소요시간 not found. 격자 중심 추출 및 국소 역투영의 현실 검증(C), 실제 절대 길이 정확도 승인(A)은 아님.

추가 독립 계측 후보: Praniewicz, Lane, Kim, Saldana, 2020, Journal of Research of NIST 125:125031, XCT 자료 https://doi.org/10.6028/jres.125.031 ; https://doi.org/10.18434/mds2-2291 ; 배포 규모 https://data.nist.gov/metrics/mds2-2291 (표면 ZIP 각각 약 193–210 MB, cropped 자료 ZIP 각각 약 248–257 MB). NIST 이용 조건 위와 동일하게 확인. XCT는 독립 장비라는 점은 유용하나 카메라 이미지와 동일 시각·평면·동일 measurand의 길이 라벨이 자동으로 존재하지 않는다. 좌표 정합 및 기준기 불확도 전파가 필요하다. paired planar raw lengths not found. 자료를 임의로 조인해 truth로 만들지 않는다.

### 4.2 실물 대형 부품용 면 스캐너 교정 데이터 — 레이저 트래커 및 CMM 후보

Kraszewski, Wójcik-Mróz, 2025, Mendeley Data, v1 https://doi.org/10.17632/wf2gfcsxch.1 ; https://data.mendeley.com/datasets/wf2gfcsxch/1 ; v2 https://doi.org/10.17632/wf2gfcsxch.2 ; https://data.mendeley.com/datasets/wf2gfcsxch/2 .

| 버전 | 입수/규모 | 라이선스(배포 페이지) |
|---|---|---|
| v1 | data.zip 876 MB, Readme.docx 13.5 KB, Readme.txt 329 B | CC BY 4.0 |
| v2 | 이미지, 2D/3D 교정 대응점, extrinsic 교정용 자료 제공 설명; 압축파일 크기/파일 전체 목록 not found | CC BY-NC 3.0 |

출처: 각 버전 페이지. 두 버전의 라이선스가 다르므로 v1의 허가를 v2에 적용하지 않는다. TAKT의 사용 목적이 상업적이면 v2를 재배포·통합하기 전에 권리자 허가를 검토한다.

v2 설명: 100×100 mm 스캐너 영역과 1×1 m 이상의 부품 적용을 위한 교정, 이미지와 2D/3D 점, 도트 표적, vision target+laser tracker의 외참수, single dot 및 CMM 관련 자료. 수십 µm급 해상도 언급이 있으나 인증된 길이의 표준불확도가 아니다. 원문 배포 설명 https://data.mendeley.com/datasets/wf2gfcsxch/2 .

가치: 위치별 실제 대응점을 사용해 투영 잔차와 별개 위치의 역투영을 평가할 수 있는 후보. 제일 먼저 Readme와 단위 정의를 읽고, 레이저 트래커/CMM이 생성한 좌표와 카메라 자체 추정 좌표를 구분한다. 버전별 실제 좌표 단위, 표준물 인증서/시리얼별 값, CMM/레이저 트래커 불확도, 온도·정비 시계열, 교정과 완전히 독립인 타깃 분할 not found. 파일을 내려받지 못했으므로 물리적 추적성은 확인 대기(C→A 후보)이다. 운영계수 직접 채택 금지.

## 5. 벤치마크와 동적 입력 — 실제 기하/교정 성능 검증

### 5.1 MCalib — 독립 모션캡처 궤적 및 공개 벤치마크

Jatesiktat, Lim, Ang, 2024, Sensors 24(23), 7416. https://doi.org/10.3390/s24237416 ; 프로젝트 https://koonyook.github.io/MCalib/ ; 벤치마크 코드 https://github.com/koonyook/calibBenchmark .

입수: 프로젝트 페이지의 공개 데이터 다운로드 안내, 원시 자료는 약 220 GB, 미리 추출된 벤치마크 데이터 약 17 MB. 처음에는 작은 전처리 패키지와 benchmark 코드만 받는다. 논문은 research purposes로 설명한다. 데이터의 일반 상업 재배포 라이선스 및 코드의 명시 라이선스: not found. 공개 repo라는 이유로 무조건 재사용하지 않는다.

실험: 7대 동기화 global-shutter 카메라, 카메라별 chessboard 영상 30장, 70 코너, 유형별 1분짜리 반복 33개. 영상 50 fps, Qualisys 모션캡처 200 Hz. 원시 및 전처리 자료의 설명·다운로드 위치: https://koonyook.github.io/MCalib/ ; 원 논문 https://doi.org/10.3390/s24237416 . 전처리 구조는 boardCornerXYZ/UV, Rvec/Tvec, centroidsUV*.pkl 등의 예시를 제공하며 검출 누락은 None으로 표현된다. pickle은 신뢰된 출처/격리 실행에서만 로드하는 것이 구현 권고다. Python 3.7 및 NumPy/OpenCV 기반 실행 예는 repo의 main.py 안내 참조.

**독립성의 핵심**: benchmarkRecord를 교정 학습에 사용하지 않는다. 독립 모션캡처 좌표의 투영과 관측된 2D 중심을 비교하여 px 단위 시야별 오차를 측정한다. 모션캡처 자체의 인증 불확도·평면 선 길이 기준의 전체 추적성 not found. 따라서 절대 길이 승인 대신 동적 기하/시간 정합 검증(C). occlusion, demosaicing/compression, 초점/블러 및 검출 누락을 모형의 실패율에 포함한다. 출처: 프로젝트와 논문 위 URL. 재현 실행 결과 not found.

### 5.2 여러 카메라의 교정 이미지 및 합성/실물 교정판

| 자료(저자/연도/venue) | 획득/크기/라이선스 | 검증과 결함 |
|---|---|---|
| CameraCalibrationDataset, José Henrique Brito; 발표연도/venue not found | https://github.com/jhbrito/CameraCalibrationDataset ; README의 10 조합×25장=250장(계산), 10×7 squares, 26 mm 인쇄 vinyl 격자; MIT, 실제 바이트 크기 not found | 조명·카메라 차이, 교정 반복 코드; 명목 인쇄판의 인증값·온도·독립 Z·개별 길이 U not found |
| Han, Cai, Wu, 2025, Zenodo v1, https://doi.org/10.5281/zenodo.16728769 | https://zenodo.org/records/16728769 ; dataset_v1.zip 6.7 GB, 배포 MD5 72d9de561539983052be2d0874802e96; 라이선스/실제 이미지 수 not found | Sony A6400/GoPro Linear·Wide/Insta360 등과 고정/이동 시나리오의 모델 적용 범위 후보; 레코드 직접 열기 제한, 인증 길이/원시 pose 불확도 not found |
| METRIC, Allegro, Terreran, Ghidoni, 2023, Information 14(6) 314, https://doi.org/10.3390/info14060314 | https://zenodo.org/records/7976059 ; v1.1 https://zenodo.org/records/7976757 ; 논문 기준 10,000장 이상 합성/실물, 4종 카메라; v1 표시 ZIP 8.0 KB를 전체 영상 크기로 해석하지 않음, 실제 전체 archive 크기/데이터 라이선스 not found | Kinect V2, RealSense D455/L515 등의 카메라, 합성 교정판 조건·ground truth 검증; 실물 명목 피치와 합성 정확값 구분, 실물 인증 불확도 not found |
| SynthCal, Ray, Zhou, Krupp, Suh, Lukowicz, 2023, arXiv | https://arxiv.org/abs/2307.01013 ; 공개 논문, 배포 데이터·코드 실제 파일 크기/라이선스 not found | 네 가지 target과 두 카메라 유형, 조명·노이즈·왜곡을 제어하는 합성 시험의 설계 근거; 실물 계측 증명 아님 |

모든 수치와 조건은 해당 행의 1차 배포/논문 URL에 귀속. 직접 다운로드 및 코드 실행 결과 not found. Zenodo 접속 제한이 있었던 자료는 검색에 노출된 레코드 정보까지만 확인했다. 합성 ground truth는 방정식과 검출기 오류를 알고 있는 상태에서 평가할 수 있으나 실물의 에지 물리·열변화·실제 유지보수를 검증하지 않는다.

### 5.3 초점 변경 및 공개 리더보드

- Hurtubise-Martin, Ziou, Auclair-Fortier, 2026, CIN-CAL 공개 레코드 https://huggingface.co/datasets/Hurtubisedavid/CIN-CAL . ARRI ALEXA LF, Cooke S4/i 40/65 mm 렌즈, 44 shots 65,955 frames; 40 mm T4.2 subset 26 shots 42,966 frames. 데이터 카드의 배포 표시 CC BY-ND 4.0, 코드 Apache-2.0; 별도 권리와 파생 배포 제한 확인. 전체 영상 바이트 크기 not found. JSON 메타데이터(예: cincal_optical_annotations_v9.json, gt_cincal_annotations.json, video_frame_count_and_split_v1.json)를 먼저 확인하고, 실제 교정 LUT에 근거한 라벨과 보간된 예측값을 분리한다. hf download Hurtubisedavid/CIN-CAL --repo-type dataset 으로 선택 파일을 얻는 방법이 있으나 이 조사에서는 실행하지 않았다. 접근 제한으로 검색 인덱스에 노출된 카드의 내용을 확인; 원시 파일 및 발표 venue not found. 초점 변경 후 교정이 달라지는 조건별 fixture로는 후보이나 열 드리프트나 독립 SI 길이 라벨은 not found.
- Calibench-VI 공개 벤치마크 및 리더보드 https://huggingface.co/calibench-vi ; https://openmvis.com/ . 여러 visual-inertial rig와 데이터셋, 결과, 평가 설정을 묶는 공개 평가 구조. 데이터 카탈로그 및 리더보드를 내려받아 버전을 고정하는 방식을 추천한다. 자체 배포 자료의 카드별 CC BY 4.0 표기와 게이트 여부를 확인하고, 타사 자료는 각 원 라이선스를 따로 적용. 사이트 버전별 rig/구성 수가 다르게 나타나 정확한 고정 시점 수 및 전체 다운로드 크기는 not found. camera/IMU calibration benchmark는 검사기 인증 평면 길이 대회가 아니다. 특정 FOV의 추적 가능한 길이·reference U 및 정비 capacity ground truth not found.

[결론] 다중 영상 위치에서 인증된 planar length 및 기준기 불확도, 실제 정비 개입까지 함께 채점하는 공개 경진대회/리더보드: not found. 기존 기하 리더보드의 순위를 공장 길이 검사기의 우열로 해석하지 않는다.

## 6. 오픈소스 구현과 재현 패키지

### 6.1 mrcal — projection uncertainty와 독립 교정 비교

Dima Kogan, mrcal, https://github.com/dkogan/mrcal ; 문서 https://mrcal.secretsauce.net/uncertainty.html ; https://mrcal.secretsauce.net/tour-cross-validation.html ; https://mrcal.secretsauce.net/tour-initial-calibration.html . Apache-2.0 코드. 조사 중 문서 버전 2.5.2; 코드 archive 크기 및 재현 예시 전체 영상 바이트 크기, 예시 영상의 독립 데이터 라이선스 not found.

예제 조건: Sony Alpha7III, Samyang 12 mm fisheye, F22, infinity, 14×14 내부 코너와 5.88 cm 간격의 교정판, honeycomb 기반 판. 문서에 영상과 corners.vnl 링크가 있다. 예시 코너 파일 링크 https://mrcal.secretsauce.net/external/2022-11-05--dtla-overpass--samyang--alpha7/2-f22-infinity/corners.vnl (직접 요청 실패; 내용/크기 not found). 문서의 교정 절차를 따라 코너 데이터 및 모델 파라미터를 고정하고 projection_uncertainty(), mrcal-show-projection-diff를 이용하는 재현 경로가 있다. 불확도 검증 코드는 analyses/validate-uncertainty.py 경로 후보. 출처 위 공식 코드/문서.

가치: 같은 장비의 서로 독립적으로 추정한 교정 모델 사이에 공간별 불일치가 있는지 검증한다. 좁은 영역의 작은 reprojection RMS만으로 전체 기하 정확도가 보장되지 않는다. cross-validation 예제는 교정 거리와 비중심성 등의 문제를 드러낸다. 문서 https://mrcal.secretsauce.net/tour-cross-validation.html ; 실무 주의점 https://github.com/dkogan/mrcal/blob/master/doc/how-to-calibrate.org (원형 표식의 기울기에서 중심 편향, 코너·상관, rolling shutter 등). 원형 중심을 인증한 선 중심의 에지 위치와 바꿔 쓰지 않는다. 교정용 표적의 실제 인증 불확도 not found. 재현용 코드와 관측 불확도 구조(C/D); 실제 길이 모델 승인 아님.

권고: 공통 엔진의 매 검사 틱에서 대형 최적화기를 돌리지 말고, 오프라인 교정/검증기에서 $K,D,R,d,C_\theta$ 및 적용 범위를 내보내고, 틱에는 경량 투영 함수만 사용한다. 이는 엔진 설계 제안이다.

### 6.2 generic camera model — compact 모델이 실패할 때의 대조군

Thomas Schöps, Viktor Larsson, Marc Pollefeys, Torsten Sattler, 2020, *Why Having 10,000 Parameters in Your Camera Model Is Better Than Twelve*, CVPR, 2535–2544. https://openaccess.thecvf.com/content_CVPR_2020/html/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.html ; PDF https://openaccess.thecvf.com/content_CVPR_2020/papers/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.pdf ; BSD 코드 https://github.com/puzzlepaint/camera_calibration .

원문 Fig.1은 저차 카메라 모델의 위치별 구조적 잔차를 시각화한다(그림 이미지 확인). 특정 장비·실험에서 고차 generic 모델이 더 잘 설명하는 결과이지 모든 카메라에 10,000개 파라미터가 필요하다는 일반 정리가 아니다. [조건부/논쟁] 낮은 파라미터 수의 compact 모델은 빠르고 추정이 안정적일 수 있으나 위치별 잔차가 남는지 독립 자료로 평가해야 한다.

코드: central_opencv, central_generic, noncentral_generic 분기, feature 데이터 및 잔차 리포트. 문서의 시험 환경은 Ubuntu 14/18 계열을 포함하고 CUDA 기능도 설명한다. libvis를 범용 라이브러리로 재사용하는 데는 저자의 주의가 있고 noncentral 모델의 resampling에는 근사 특성이 있다. 공식 README https://github.com/puzzlepaint/camera_calibration . 코드 archive 크기/원 논문의 원시 영상 전체 다운로드 패키지·그 라이선스·인증 기준기 U not found. 라이선스와 빌드 의존성을 검사하고 커밋을 고정한다.

권장 비교: 동일 held-out 점에 Brown 5계수와 generic 모델을 적합하지 않고 각각 train에서 동결, test의 위치별 px/µm 오차를 비교한다. generic이 크게 개선되면 compact 모델의 valid 영역 축소 또는 별도 residual map 도입을 고려한다. 원래 정답을 알고 있는 test를 사용해 최적화하지 않는다.

### 6.3 CaliperBench — 에지 측정과 실제 길이의 구분 자체를 테스트

Vitaly Vorobyev, CaliperBench 공개 repo https://github.com/VitalyVorobyev/CaliperBench . MIT 코드, 외부 원본 영상은 원 데이터셋의 라이선스 적용. 공식 논문 venue/연도 not found.

README에 실제 사진 49장, mask-proxy task 185개가 표시되고 12장 검토 pilot이 설명된다. 실제 사진이 독립적으로 인증된 에지/길이 정답이라는 의미는 아니다. 원본 영상 전체가 repo에 포함되어 있지 않으며 adjudicated real-label release 및 개별 기준기 불확도, 최종 데이터 크기 not found. 도구의 scoring 예:

    uv run caliperbench score data/annotations.jsonl outputs/baseline.jsonl --output outputs/report.json

프로젝트는 gradient 기반 subpixel 추정, edge/paired-edge/physical 측정을 분리하는 형식을 보여준다. 공식 repo 위 URL. 실행/성능 수치 재현 not found. 초기 개발용 mask-proxy는 알고리즘의 형식·실패 사례 평가(D/C)만 허용하고 인증된 픽셀 위치로 사용하지 않는다.

### 6.4 계측 데이터 메타데이터/오류 라벨 시험 후보

Bartl, Gasca-Aragon, Hutzschenreuter, Koops, Lassila, Lewis, Zechner, 2026, 가상 gauge block 비교 DCC 데이터, Zenodo https://zenodo.org/records/19852085 . 배포 레코드 검색 정보에 XML 패키지 약 3.7 MB, 의도적 합성 outlier가 있는 비교 사례가 설명된다. 직접 열기 제한으로 파일 내부·라이선스·실제 outlier 위치 not found. 디지털 교정성적서 입력 구조와 의도적인 이상 라벨에 대한 소프트웨어 시험 후보(D)일 뿐, 실제 카메라 개입 결과는 아니다. 다운로드/검증 전 생산 모델에 포함하지 않는다.

## 7. (c) 새로 확보한 계수 범위, 조건, 물리적 의미와 적용 한계

공개 자료에서 얻을 수 있는 수치를 모두 동일 분포로 적합하는 것은 기각한다. 다음 수치는 앞의 자료에서 추가로 얻은 **조건별 fixture**이며 통계적 모집단의 범용 범위가 아니다.

| 측정량/계수 | 값 또는 범위 | 측정 조건·해석·근거 |
|---|---|---|
| 객체면 s | 약 41.15 ±0.20 nm/px | NIST 100× overlay, 스케일 기준 SRM 2800. 불확도 표현의 뜻은 원문 참조, 독립 프레임 sigma 아님. https://doi.org/10.6028/NIST.SP.260-165 |
| 객체면 s_x,s_y | X 63–71, Y 58–63 µm/px | AMMT 8.5 mm 렌즈, 2000² px 영상, 특정 평면 국소 스케일; 센서 1.67 µm/px와 별개. https://doi.org/10.6028/jres.125.027 |
| 표식 좌표 반복성 | 약 0.2–0.4 px | NBS 10–20 µm 선폭, 영상 표식 위치, CMM 포함 시스템. 끝점 길이 sigma가 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ |
| 배율/회절 한계 예 | 0.15–0.2 µm/px 부근의 논의 | NBS의 당시 광학계·표식 조건. 산업용 렌즈의 보편 임계치 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ |
| 기준기의 불확도 식 | $u_c=3.5\times10^{-8}L+8.7$ nm | SRM 5001 예시 인증서의 좌표 거리, k=2, 0–183.85 mm 범위. 카메라 모델 계수가 아님. https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf |
| 렌즈 $k_1,k_2,k_3$ 숫자 fixture | −0.4320~−0.4064; 0.257588~0.272369; −0.140394~−0.100312 | MCalib 페이지 형식 예시의 5개 표기 행에서 읽은 최소~최대. 측정된 전체 데이터셋 모집단 범위/인증값이라는 근거 not found. https://koonyook.github.io/MCalib/ |
| 접선 $p_1,p_2$ 및 초점 px fixture | $p_1$ −0.00077748~0.00065826, $p_2$ −0.0000508229~0.00223889; $f_x$ 1485.27–1854.07 px, $f_y$ 1490.44–1859.01 px | 위 동일 형식 예시의 수치 읽기. 정규화와 순서 일치 확인 후 parser/투영 회귀시험에만 사용. https://koonyook.github.io/MCalib/ |
| $g_m$ Z 민감도 | 정면 핀홀 $-1/Z_0$ mm⁻¹ (이론) | 독립 Z 스윕에서 실측한 장비별 범위 not found. https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html |
| $a_T,v_b,q_b$ | not found | NBS Fig.10은 안정성 기록/시계열 구조의 근거이지만 범용 열/시간 계수 제공 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ |
| 에지 편향·두 끝점 공분산, 청소/정비 reset, 소요시간 | not found | 공개 교정·기하 자료에서 물리 길이/개입을 동시에 제공하지 않음. https://koonyook.github.io/MCalib/ ; https://doi.org/10.18434/M32233 |

특히 MCalib 숫자는 웹 페이지의 **예시 구조**에서 읽은 값이며 논문에서 발표된 보편 계수 범위가 아니다. 독립 실측한 산업 장비의 transferable coefficient range는 not found. 예시 행의 파라미터 순서/렌즈 설정이 다르면 같은 이름으로라도 비교 금지.

### 모델 적용영역 판정(제안)

| 조건 | 데이터 기반 중단 조건 | 근거 |
|---|---|---|
| 시야 공간 | 독립 검증 FOV 밖, 구조적 잔차가 허용오차 초과 | https://mrcal.secretsauce.net/tour-cross-validation.html ; https://doi.org/10.6028/NIST.SP.260-165 |
| 높이/자세 | 기준면과 높이가 다르거나 Z/기울기 sweep 미검증 | https://doi.org/10.17632/wf2gfcsxch.2 ; https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html |
| 광학 | 초점/카메라 모드 변경, 해상도/crop 변경, 에지 대비·포화·블러 실패 | https://huggingface.co/datasets/Hurtubisedavid/CIN-CAL ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ |
| 시간/열 | 관찰된 시간·온도 범위를 넘어 외삽, 관리도상 안정성 변화 | https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc37.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ |
| 모델 | Brown의 systematic residual이 독립 검증에서 남음, noncentral optics | https://openaccess.thecvf.com/content_CVPR_2020/html/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.html |
| 기준 정의 | 선 중심과 선폭, 다른 높이·모따기·반사체의 경계가 불일치 | https://tsapps.nist.gov/srmext/certificates/archives/2800.pdf |

보편 최대 Z·각도·온도·노출·광학 blur 범위: not found. 장비별 데이터가 없는 변수는 미검증 범위로 표시한다. 실험 범위의 convex hull 안이라는 사실만으로 그 안 모든 조건의 정확도가 보장되는 것은 아니므로 극단 조합을 별개 시험한다.

## 8. (e) 홀드아웃 검증 — 공개 실물 데이터와 현장 참조를 분리

### 8.1 즉시 재현할 수 있는 공개 실물의 기하 검증 계약 G1(제안)

NIST AMMT §4.1 자료를 사용한다. **실제 관측 영상은 이미 공개되어 있지만 이번 조사에서 픽셀을 추출하거나 오차 결과를 보지 않았다.** 따라서 새로운 실행자는 결과를 보기 전에 아래 계약을 고정할 수 있다. 이미 원문이 공개된 자료를 새로운 맹검 임상시험 같은 것으로 표현하지 않는다.

| 항목 | 고정 입력/규칙 |
|---|---|
| 버전/파일 | DOI https://doi.org/10.18434/M32233 버전 1.1, Metadata.zip 게시 해시 및 두 TIFF; 획득 경로 §4.1 |
| 학습 | DotGrid_2000x2000.tif의 명목 1 mm 중심 격자, 고정 ROI와 품질 규칙. 한 평면에서의 homography/잔차 map만 fit; 단일 장면에서 모든 내참수·Z를 식별했다고 주장하지 않음 |
| 홀드아웃 | Checkerboard_2000x2000.tif의 명목 1.4 mm 피치. 미리 지정한 네 개 비공선 anchor 코너를 pose 정합에만 사용; 다른 모든 가시 코너와 anchor가 아닌 인접 코너 쌍을 평가. anchor 선정 규칙은 코너 격자 인덱스의 외곽 네 점으로 고정, occlusion으로 불가하면 실패/보류 |
| 입력 이력 | t=0 학습 이미지와 교정 동결; t=1 별도 checkerboard를 입력하고 anchor로 위치/방향 정합; t=2 나머지 위치/길이 예측. 이는 프레임 ID를 이용한 논리적 실행 순서이며 실제 촬영의 초 단위 온도/시간 이력이 아님 |
| 좌표 변환 제약 | 두 표적이 동일 객체면 및 광학 설정인지 Readme/원문 확인. 별도 타깃의 강체 평면 위치·방향만 정합하며 배율·왜곡을 다시 학습하지 않음. 4 anchor의 자유로운 projective fit으로 기존 scale 오류를 없애지 않음. 동일 면 여부 확인 불가시 C 한정 또는 보류 |
| predicted observable | anchor 외의 코너 예측 좌표(px), 인접한 기준 간격을 역변환한 길이(mm), 위치별 signed residual(px/µm) |
| observed/reference | 실제 영상의 독립 코너 좌표와 명목 피치; 에지 추출기 버전 고정, 수동 검토는 사전 규칙으로만 수행 |
| 오류 단위 | $e_{px,j}=\|\hat m_j-m_j^{obs}\|$ px, $e_{nom,k}=1000(Y_k-1.4)$ µm (인접한 한 칸 수평/수직), 별도로 invalid율 |
| 결과 열람 전 예시 허용 | G1은 소프트웨어 proxy이며 제품 공차가 아님: 명목 간격 RMSE ≤100 µm 및 공간 그룹 최대 절대 평균오차 ≤100 µm, 모든 사전 계획 위치를 평가하거나 invalid 원인을 기록(검출 불가 그룹을 생략해 통과 금지); 100 µm는 예시로 가정한 사용 목적의 계산 허용량이며 데이터에서 추정한 값 아님 |

동일 평면 여부, 실제 촬영시간/온도, 인증 피치 및 U_ref not found. 이 때문에 G1 통과는 명목 기하 재현까지만 유효하며 **실물 절대 길이 승인 불가**. 예상 오차 또는 실측 통과 결과 not found. 시험 설계 출처: https://doi.org/10.6028/jres.125.027 ; https://data.nist.gov/pdr/lps/ark%3A/88434/mds2-2233/pdr%3Av/1.1.0 ; 독립 교정 비교 https://mrcal.secretsauce.net/tour-cross-validation.html .

### 8.2 공개 독립 시간 이력의 보조 계약 G2(제안)

MCalib에서 카메라별 chessboard 및 허용된 교정 시퀀스만 학습에 사용한다. test는 benchmarkRecord의 전체 반복 시퀀스를 독립 블록으로 유지한다. 프레임 랜덤 분할 금지. 실제 50 fps 영상과 200 Hz 독립 mocap 타임스탬프를 원본 동기화 규칙대로 매칭하고 위치 $\mathbf X(t)$ 및 frozen camera를 입력한다. 한 카메라/다른 날짜/반복을 나중에 여는 방식으로 결과 노출을 통제한다. 원시 좌표계/시각 offset의 확실한 확인 전에는 전처리 제공 쌍만 사용한다.

예측은 $\hat m(t)=F_{\hat\theta}(\mathbf X(t))$ (px), 관측은 target centroid UV(px), 오류는 벡터 norm의 RMS(px), missing rate는 누락 관측 수/예정 target-frame 수. 전체 시퀀스를 블록으로 집계하고 가시성 필터를 사전 동결한다. 예시 소프트웨어 사용 목적의 요구량 1 px RMS 및 누락률의 별도 공개를 사전 동결할 수 있으나 실제 요구 정밀도/통과값은 not found. threshold는 데이터 분석 후 조정하지 않는다. 모션캡처 U 및 평면 길이 기준기의 인증값이 없으므로 C 등급 동적 투영 검증. 공식 자료 https://koonyook.github.io/MCalib/ ; https://doi.org/10.3390/s24237416 ; https://github.com/koonyook/calibBenchmark . 모델 오차와 동기화 오차가 분리되는지도 확인한다.

### 8.3 가장 중요한 A 등급의 실제 독립 길이 시험 P1 — 공개 자료에서 부족한 부분을 직접 수집

다음은 실험 제안이며 실제 공개 결과가 아니다. SRM 2800/5001 또는 대상 치수에 맞는 독립 교정 선척을 사용하되 해당 실물의 인증서를 확보한다. 선 중심의 measurand 정의를 고정한다. 원본 근거: https://tsapps.nist.gov/srmext/certificates/archives/2800.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf ; 위치 sweep https://doi.org/10.6028/NIST.SP.260-165 ; drift 체크 https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ .

| 사전 등록 대상 | P1의 구체 예시(실험 전 사용자 장비 범위에 맞춰 결정) |
|---|---|
| 기준기 | train 인증 표준 A, test 별개 인증 표준 B; 각 실제 길이·기준온도·확장 U·k·인증번호. 실제 시리얼 not found |
| FOV | 중앙/중간/주변을 포함하는 정규화 3×3 위치, 각 위치 0°/90°/180°/270° 방향. train의 위치 일부와 전체 날짜·다른 기준기를 held out. 끝점이 시야 밖인 조합 사전 제외 또는 invalid로 기록 |
| 높이 | Z0 및 Z0±0.2 mm(예시); 실제 장비의 작업거리·초점·안전 범위에서 허용되는지 먼저 판단. 높이 측정기 인증값/실제값 기록 |
| 광학 | 카메라/lens/초점/노출/crop 고정; 조명 변경은 개입 실험으로 명시. 표준 B의 영상 길이 관측 결과는 모델 훈련자에게 숨김 |
| 시간 이력 | 전원 on t=0, 0–30분 예열, 30–60분 정상 운전, t=60분 개입 시작, 작업 완료 실제 시각까지 검사 자원 unavailable, 이후 t=120분까지 관측; 기준기는 5분마다 반복 방문. 조건별 최소 반복수는 train 분산과 시험력으로 사전 산정 |
| 개입 label | 재교정, 청소, 또는 sham 대조를 별도 날짜 블록에 무작위 배정; 실제 시작/종료, 조작자, calibration version, 온도 기록. 열 드리프트 및 정비 소요를 가상값으로 관측 결과에 주입하지 않음 |
| 입력 | 기준기 인증 길이 및 geometry, 계획 위치와 실제 pose/Z, 시간·온도·전원·조명·초점, 개입 유형/시간, frozen θ와 그 공분산 |
| 출력 | predicted length distribution, 그룹별 bias/반복성/예측구간, 실제 측정기의 observed length와 참조값; error µm, resource busy/down s |
| 재현 기록 | 훈련·검증 manifest SHA-256, 코드 버전, RNG 상태, 캘리브레이션 및 독립 인증서 ID, 평가 계약을 실제 결과 열람 전에 동결 |

원문의 실제 시계열을 복원한 실험이 아니다. 숫자는 예시 일정이며 표준 요구사항은 아니다. 비동기 정비가 다른 자원을 사용하면 그 자원만 점유하도록 모델링한다. 실제 검증 날짜·관측값·효과는 not found.

### 8.4 오차 정의·허용 계약

[제안] P1의 조건 그룹 g의 평가에서 실제 제품 오차와 예측 모형 오차를 구분한다.

$$
d_{gi}=1000(Y^{obs}_{gi}-L^{ref}_g),\quad
\hat d_g=1000(E[Y_g^{sim}\mid X_g]-L^{ref}_g),\quad
e_g=\hat d_g-\frac{1}{n_g}\sum_i d_{gi}.
$$

$d,\hat d,e$는 µm, $X$는 동결 입력, $n_g$는 해당 그룹 유효 관측 수. model accuracy는 $RMSE_g=\sqrt{\sum_g e_g^2/G}$, $G$는 사전에 정한 평가 그룹 수. 그룹 수와 프레임 수를 함께 보고하고, 평가 불가능한 그룹이 있으면 전체 계약을 보류하거나 사전 지정 방식으로 처리한다. 참조와 예측이 공통 기준값을 사용하면 상관을 고려한다. 차이의 불확도 $u^2(A-B)=u^2(A)+u^2(B)-2\operatorname{cov}(A,B)$, 단위 일치. 근거: https://doi.org/10.59161/JCGM100-2008E .

$C=N_{covered}/N_{eligible}$는 동결한 예측구간의 포함률, $N_{eligible}$는 독립 유효 관측 수. invalid율 $N_{invalid}/N_{scheduled}$의 분모는 예정 전체 측정 수. 동일 아티팩트·날짜·프레임 블록 내 상관을 반영하여 신뢰상한/하한을 산정하고 표본수가 부족하면 inconclusive.

허용 기준은 사전에 다음 순서로 정한다(위험 기반 적합성 판단의 근거 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ).
- 실제 사양 $[LSL,USL]$와 의사결정 오류 허용 위험, 검사기 적용 범위를 정한다.
- 총 허용 측정/모델 오류 예산에서 독립 참조 및 예측 오차를 분리 배정하고 기준기가 충분한지 확인한다.
- 예시(아직 채택되지 않은 가정): 제품 반공차 100 µm, 모델 그룹 평균오차 예산 20 µm, 기준기 확장 U 예산 5 µm, RMS 예산 20 µm. 각 중요 그룹의 |e|에 불확도를 포함한 사전 지정 상한이 20 µm 이내이고 RMS 기준을 충족해야 한다. 실제 예측구간 포함률·반복성 비율의 허용대 및 시험력은 train 정보로 정하고 결과를 보기 전 동결한다.
- 5 µm 기준 U를 넘는 아티팩트, 참값의 부재, 사양 변경, 충분치 않은 시험력은 보류. 결과를 보고 공차를 변경하거나 누락값을 버려 통과시키지 않는다.

모델의 오차예산과 실제 판정 guard band는 별도다. 숫자는 논문 권고값/표준 규정이 아닌 설계 예시. 실제 TAKT 제품별 허용오차와 승인값 not found.

### 8.5 D 등급의 시간 상태/단위 회귀 테스트

실측이 없더라도 해석적으로 생성 가능한 새로운 fixture(제안)를 만들어 상태 전이를 확인한다. 가상 L=5 mm, Z0=250 mm, f0=5000 px, s0=0.05 mm/px, 정면 무왜곡/무잡음. 각 틱 1 s, 저장된 교정은 별도 이벤트 전까지 유지.

| 논리 시간(s) | Z (mm) | 실제 f (px) | 저장 교정 s (mm/px) | 예상 Y (mm) |
|---|---:|---:|---:|---:|
| 0–9 | 250 | 5000 | 0.05 | 5 |
| 10–19 | 250.5 | 5005 | 0.05 | 4.99500998004 |
| 20–29 | 250.5 | 5005 | 250.5/5005 | 5 |

예상값은 §2.1 식의 계산이다. 10–19 s에서 실제 길이 변화 0, 관측 편차 약 −4.99002 µm. 20 s 교정은 실제 렌즈/제품의 변경이 아닌 저장값 갱신. 수치 회귀 허용치 10⁻⁸ mm(배정밀도 코드 시험 예시, 물리 공차가 아님), save/restore 후 동일 상태와 RNG에서 재생. 근거 식 https://docs.opencv.org/4.x/d9/d0c/group__calib3d.html . 이 테스트의 통과는 물리적 모델 계수나 정비 정책의 실제 개선을 검증하지 않는다.

## 9. TAKT 적용: 관측 오분류와 정비 생산능력을 평가할 수 있는 데이터 계약

[제안] 공개 데이터가 결손인 만큼 다음 필드로 증거를 저장하고, 제품 truth는 정책과 분리한다.

| 레지스트리 | 추가 필드 |
|---|---|
| evidence | URL, author/year/venue, data_version, obtained_at, declared_license, archive_size, declared_hash, verified_hash, raw_path, figure/table/page, evidence_grade, known_defects |
| truth | artifact_serial, certificate_id, measurand, L_ref_mm, u_ref_mm, k, temperature, coordinates, common_covariance_id, independent_source |
| capture | part_id/frame_id, time_s, XY/Z/angle, camera/lens, pixel coordinates, raw_image_uri, focus, illumination, temperature, operating_state, calibration_version |
| calibration | train_manifest, test_manifest, model_family, K/D/H, parameter_units, covariance, valid_domain, location_residual_map, uncertainty_definition |
| intervention | action_id, action_type, control/sham label, start/end_s, resource, pre/post version, measured effect, evidence_id |
| score | observable, error_units, denominator, invalid_count, sealed_contract_hash, status, source_url |

기존 엔진의 상태 저장/복원은 calibration version, drift state, inspection resource queue, RNG를 보존하는 것으로 확장한다. 이미지 전체 렌더링은 모든 틱에서 필요하지 않고, 외부 모델 검증용으로만 이미지/좌표를 이용한다. 공통 엔진에 실제 계수와 예제 계수를 섞지 않는다. 측정 모델 기록의 근거 https://doi.org/10.59161/JCGMGUM-6-2020 ; 교정 추적성 https://www.bipm.org/en/doi/10.59161/jcgm200-2012 .

### 검사 정책의 실제 결과 및 분모

실제 제품 불량 $D$는 독립 참조의 사양 판정, 검사 합격 $A$는 관측 모델이 내린 최종 이진 판정이다. 참조 U가 사양 경계에 걸치면 ambiguous로 기록하고 제외 수를 공개한다. 미검사/재검/보류는 final binary 판정과 구분한다.

$$
FAR=\#(A=1,D=1)/\#(D=1),\qquad
FRR=\#(A=0,D=0)/\#(D=0).
$$

분모는 참조로 판정 가능한 실제 불량/정상 건 중 이진 판정이 내려진 수로 계약하고, 미판정까지 포함한 전체 대상 대비 수를 별도로 표시한다. 분모 0이면 undefined. 관측 판정 위험의 근거 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . 식 및 분모는 본 보고서의 정의.

정비에 의한 관측 편향 변화(제안):
$$
\Delta b=(b_{post}-b_{pre})_{action}-(b_{post}-b_{pre})_{sham},
\qquad b=E[Y-L_{ref}] .
$$
단위 mm. 부호만으로 개선을 정의하지 않고 |b|, 반복성, invalid율, 오류 판정 위험 및 독립 참조 정상 처리량을 함께 확인한다. 정비와 시간의 교락을 줄이기 위한 reference check 설계 근거 https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc37.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ .

$$
T_{down}=\left|\bigcup_j ([a_j,b_j)\cap W_{eligible})\right|,\quad
Availability=1-T_{down}/T_{eligible},\quad
Q_{good}=N_{reference\ good,completed}/T_{obs}.
$$

$a_j,b_j$는 실제 정비/교정/예열로 해당 검사 자원이 사용 불가였던 시작·종료(s); $W_{eligible}$은 계획 가동 시간구간, $T_{eligible}$는 그 길이(s), $T_{obs}$는 전체 관찰 시간(s 또는 h로 표기). 중복 시간을 합산하지 않는다. 분모 0이면 undefined. $Q_{good}$는 동일 참조 정의 및 기간에 대한 정상 완료량/시간. 검사기 가용성 개선은 전체 생산라인 throughput 개선과 동일하지 않다. 이 장부는 표준 OEE의 전체 구현이 아닌 시뮬레이터 계약 제안이다.

실제 제품 발생, 독립 기준기, 검사/정비 난수 스트림을 분리한 paired runs를 권한다. 단지 교정을 자주 하여 측정 합격률이 증가했다는 사실로 제품 품질이 개선되었다고 판정하지 않는다. 실제 정비 소요·before/after 참조길이·생산량 라벨의 결합 데이터: not found. 공개 자료만으로 실제 생산 이득을 수치화하지 않는다.

## 10. 입수 순서와 한계

| 순서 | 작업(제안) | 이번 조사에서 확인된 입수 상태 |
|---|---|---|
| 1 | NIST 예시 인증서, overlay/NBS 원문을 증거 레지스트리에 등록; sample/실물 구분 | PDF/본문 확인, 일부 페이지 스크린샷 조회 실패, 인증서 실물값 not found |
| 2 | AMMT metadata 21.2 MB 및 도트/checkerboard만 받아 G1 구성 | 배포 목록과 해시 확인, 실제 ZIP/해시 검산 미실행 |
| 3 | 스캐너 v1/v2 Readme·라이선스·기준 좌표 확인; 추적성 필드 있으면 A 후보 | 배포 레코드 확인, 내부 파일 not found |
| 4 | MCalib 17 MB 전처리, mrcal 독립 교정 및 generic 대조 | 공식 문서/코드/패키지 안내 확인, 코드 실행·실측 재현 미실행 |
| 5 | G1/G2 결과 동결 후 scoring, P1 현장 기준 실험 | 계약 제안, 실제 결과 not found |
| 6 | P1에 정비·sham 및 자원 장부 결합 | 실제 정비 이력/비용 및 효과 not found |

검색 범위: NIST SRM 및 optical grid/linescale/interferometric comparison, camera calibration dataset with laser tracker and CMM, industrial camera calibration image archive, multi-camera benchmark mocap, calibration uncertainty open source, subpixel edge benchmark, focus-dependent calibration dataset, camera calibration competition 등의 검색으로 공개 기관·논문·배포 페이지·공식 저장소를 비교하였다. 특히 SRM 2800/5001, NIST AMMT 및 NBS의 실제 원문과 새 벤치마크를 기존 종합 조사에 추가하였다. 일부 PMC/Zenodo/Hugging Face 직접 열기 제한 및 링크 다운로드 실패가 있었으므로 검색 인덱스에 노출된 원문/배포 설명만 확인한 경우 표시했다. PDF는 접근 가능한 주요 인증표/논문 그림 이미지도 확인했으나 모두 성공하지는 않았다. 코드를 실행하거나 원시 데이터를 내려받아 숫자를 새로 적합한 연구가 아니다.

최종 판정: 새로운 증거는 compact 모델의 **검증 라이브러리 설계**를 구체화한다. 독립 reference measurement와 실제 intervention을 완전히 연결한 데이터는 여전히 부족하다. 이 결손 때문에 공개 자료만으로 물리 모델의 accuracy accepted 또는 maintenance benefit accepted를 선언하는 것은 기각한다.

## 11. 최종 대응표 — 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경/권고 | 재사용 근거 원문 URL 및 상태 |
|---|---|
| A/B/C/D 등급과 인증서 SAMPLE 분리; 명목값으로 절대 정확도 승인 금지 | https://tsapps.nist.gov/srmext/certificates/archives/2800.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/5001.pdf ; https://www.bipm.org/en/doi/10.59161/jcgm200-2012 |
| 복수 FOV 위치·방향 sweep 및 overlay와 평면 길이 구분 | https://doi.org/10.6028/NIST.SP.260-165 — Fig.10, Table 2; 위치별 raw not found |
| reference uncertainty, 분해능, 반복성, 시간 drift의 분리와 단위 이상 격리 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ ; https://doi.org/10.59161/JCGM100-2008E — 원문 표 결함 표시 |
| 실제 산업 이미지의 작은 패키지를 우선 입수하여 G1 수행 | https://doi.org/10.18434/M32233 ; https://data.nist.gov/pdr/lps/ark%3A/88434/mds2-2233/pdr%3Av/1.1.0 ; https://doi.org/10.6028/jres.125.027 — 명목 기하, 인증 불확도 not found |
| 독립 CMM/laser tracker 대응점 확보 후보의 버전별 라이선스 확인 | https://doi.org/10.17632/wf2gfcsxch.1 ; https://doi.org/10.17632/wf2gfcsxch.2 — 인증서 및 U 확인 대기 |
| 동적 기하 G2와 초점 변경 모드 검증, 전체 시퀀스 단위 분할 | https://koonyook.github.io/MCalib/ ; https://doi.org/10.3390/s24237416 ; https://huggingface.co/datasets/Hurtubisedavid/CIN-CAL — 시간/기하 검증, SI 길이 승인 아님 |
| mrcal의 교정 공분산 및 교정 간 비교를 오프라인 검증기로 사용 | https://github.com/dkogan/mrcal ; https://mrcal.secretsauce.net/uncertainty.html ; https://mrcal.secretsauce.net/tour-cross-validation.html |
| Brown의 검증영역을 residual map과 generic 대조로 정함 | https://openaccess.thecvf.com/content_CVPR_2020/html/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.html ; https://github.com/puzzlepaint/camera_calibration |
| 합성·mask proxy의 검증범위 제한; 실물 에지/길이 truth와 별개 | https://doi.org/10.3390/info14060314 ; https://arxiv.org/abs/2307.01013 ; https://github.com/VitalyVorobyev/CaliperBench |
| 독립 표준 P1, 기준기 재방문·회전 및 sham 개입 | https://doi.org/10.6028/NIST.SP.260-165 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5178309/ ; https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc37.htm — 시험 설계 제안 |
| 결과 전 허용오차·불확도·분모 동결, 정비 효과/자원 점유를 따로 검증 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM100-2008E — 실제 정비 결합 자료 not found |
