---
id: T102-webgpt
question_id: T102
domain: quality-metrology-maintenance
source: webgpt
title: 영상 치수 검사의 배율·왜곡 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIMENSION_VISION_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T102 연구 보고서 — 카메라 검사에서 평면 길이의 측정 불확도를 표현하는 이산시간 축약 모델

조사일: 2026-11-28. 조사 방식: 일반 채팅에서 공개 웹 검색 및 원논문·표준기관 자료 열람. Deep Research 미사용.

## 0. 요약 및 채택 판정

**추천: 평면 투영/역투영 + 렌즈 왜곡 + 시간 상관을 가진 교정 드리프트 + 끝점의 반복 측정 오차 + 독립 기준기로 평가하는 검사 정책을 결합한 관측 모델.** 첫 버전은 핀홀 카메라의 평면 호모그래피와 Brown 계열 왜곡식을 사용하고, 텔레센트릭 장비는 별도의 아핀 분기로 처리한다. 광선추적과 픽셀 이미지 전체의 렌더링은 필수로 하지 않는다. 이는 본 보고서의 설계 제안이며, TAKT 장비에 대해 검증된 계수라는 뜻은 아니다.

핵심은 제품의 실제 치수 상태와 계측기의 관측 상태를 분리하는 것이다. 검사 빈도·교정·조명 변경으로 합격률이 바뀌더라도 제품 치수 자체가 바뀌었다고 처리하지 않는다. 교정의 정의, 계측 추적성, 정밀도 및 계기 드리프트에 관한 근거는 JCGM VIM(https://www.bipm.org/en/doi/10.59161/jcgm200-2012), 측정 불확도 전파의 근거는 NIST TN 1297(https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty), 평면 카메라 교정의 근거는 Zhang(2000, IEEE TPAMI, https://doi.org/10.1109/34.888718)이다.

| 항목 | 판정 | 이유 |
|---|---|---|
| 투영/왜곡 수학 | 채택 | 확립된 기하학 및 구현 레퍼런스 |
| 반복오차/기준기 불확도/상관성의 분리 | 채택 | VIM, GUM, NIST 측정시스템 지침 |
| 온도·시간에 따른 드리프트 | 조건부 채택 | 실험 근거는 있으나 장비별 계수·이력 의존성 |
| 문헌의 숫자를 TAKT 기본 물성으로 그대로 사용 | 기각 | 조건이 서로 다르고 보편 계수 부재 |
| 공개 데이터로 장비별 절대 정확도 승인 | 보류 | 교정 이미지, 기준기의 인증값·공분산, 위치·시간의 완전한 짝자료 미확보 |
| 유지보수에 따른 생산량 개선 효과 | 검증 전 보류 | 검사 설비의 관측 개선과 생산 공정 개선은 다른 개입 |

위 판단의 근거: https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ ; https://www.mdpi.com/2076-3417/16/20/10161 .

### 0.1 범위와 가정

- 평면상 두 물리적 끝점 또는 정의된 두 평행 모서리 사이의 길이. 예: 웨이퍼 표면의 패턴 길이, 평면 부품 외곽 치수. CD-SEM, 다층 투명막 내부 구조, 일반 3차원 형상, 광학 회절 한계 근처의 나노미터 CD 계측은 이 버전의 검증 대상이 아니다.
- 카메라 1대, 고정 초점/초점 설정, 고정 또는 계측 가능한 자세, 검사 순간의 대상은 정지하거나 노출 중 이동량을 평가할 수 있다고 가정한다. 광학계와 좌표계가 바뀌면 교정 버전을 분리한다.
- 내부 단위는 길이 mm, 시간 s, 온도 K 또는 온도차 °C, 각 rad, 픽셀 px로 정한다. 표시할 때 μm로 변환한다. 틱 크기는 파라미터이며 물류판의 30초를 공장판에 강제하지 않는다.
- '확립'은 수학/표준의 정의, '관행'은 기관 지침 또는 실무 방법, '조건부/논쟁'은 특정 실험에서만 지지되거나 논문의 주장과 원자료가 불일치하는 경우, '제안'은 본 보고서의 모델/시험 계약이다. not found는 이 조사에서 확보하지 못했다는 뜻이지 존재하지 않는다는 선언이 아니다.
- 장비 사양, 제품 허용오차 및 교정 주기는 사용자에게서 주어지지 않았으므로 실제 승인값을 임의로 정하지 않는다. 이하 수치 예제·시험 일정은 명시적으로 제안 또는 계산 예시이다.

## 1. (a) 공정 경계와 계측량

### 1.1 공정 경계

제안 경계: 제품 인계 → 검사 예약/지그 고정 → 위치·높이·조명 설정 → 이미지 획득 → 모서리 추출 → 역투영 → 길이·불확도 → 판정/보류/재검 → 검사 자원 반환. 교정·점검·청소·렌즈 교체·예열은 동일 검사 자원 또는 지정된 정비 자원을 점유하는 사건으로 기록한다. 제품 공정 상태 업데이트와 검사 상태 업데이트는 별도이다.

NPL의 Tim Coveney, *Dimensional Measurement using Vision Systems*, Measurement Good Practice Guide 39, 2014 개정판, Ch. 7(이미지 교정, 조명, 임계값, 왜곡, 불확도)은 이 경계에서 필요한 영상 계측 요소를 설명한다. https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; https://www.npl.co.uk/resources/gpgs/dimensional-measurement-using-vision-systems-gpg39 .

| 입력/관측량 | 단위 | 독립 측정·기록 방법(제안) |
|---|---|---|
| 제품 참조 길이 L_ref, 끝점/선의 정의 | mm | 교정된 CMM/간섭계/인증 선척·게이지 블록; 기준값, 인증서 ID, 불확도·포함인자, 기준 온도, 기하학적 정의 |
| 영상 끝점 m1,m2 | px | 원영상 또는 특징 좌표 저장, ROI, 조명, 에지 검출기·버전 |
| 객체면 픽셀 스케일 s_x,s_y | mm/px | 해당 높이·초점에서 인증된 길이/격자 피치와 픽셀 간격을 비교 |
| 센서 픽셀 피치 p_x,p_y | mm/px | 센서 사양 또는 독립 교정; 객체면 스케일과 별개 |
| standoff Z_c | mm | 교정된 높이 게이지, Z 스테이지 또는 거리계; 렌즈 하우징 기준면과 유효 투영 중심의 오프셋 기록 |
| 기울기 R, 자세 | rad, 무차원 행렬 | 교정판과 지그의 상대 자세, 스테이지 각/수평계, 다중 자세 교정 |
| 렌즈 왜곡 k_i,p_i 및 위치 잔차 | 무차원(정규화 좌표식), px | 인증 격자, 화면 전체 다중 위치·방향, 교정과 별개인 체크 타깃 |
| 에지 국소화 σ_e, bias | px | 동일 정지 표준의 반복 영상, subpixel phase/대비/조명 변화, 별개 기준과 비교 |
| 카메라 및 렌즈 온도 T, 환경 온도 T_a | K 또는 °C | 시각 동기화된 센서값, 분해능/교정 상태; 제품 온도 T_p 별도 |
| 검사 및 정비 시각/소요 | s | 설비 사건 로그(시작/종료), 유형·개입 ID, 교정 전후 버전, 실제 정지 여부 |
| 관측 결과 Y, u_c, U, valid | mm, mm, mm, bool | 보정 전후 길이, 표준/확장 불확도, 적용범위 판정 |

방법 근거: NPL GPG39 Ch. 4, 7 https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; NIST optical aperture area and coordinate measurement facility https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility ; Zhang https://doi.org/10.1109/34.888718 ; Nogueira, Barca, Pimenta (2023) https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ ; Adamczyk, Liberadzki, Sitnik (2018) https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ . 위 표의 필드 구조는 구현 제안이다.

### 1.2 픽셀 스케일과 standoff

정면, 동일 평면, 왜곡이 무시되거나 이미 교정된 국소 구간에서

$$
s_x=\frac{L_{ref,x}}{\Delta u},\quad s_y=\frac{L_{ref,y}}{\Delta v},\quad
L=\sqrt{(s_x\Delta u)^2+(s_y\Delta v)^2}.
$$

여기서 L_ref,x와 L_ref,y는 축 방향 기준 거리(mm), Δu, Δv는 px 단위 영상 좌표차, s_x,s_y는 mm/px이다. 한 개의 길이만으로 비등방성, 기울기 및 위치별 왜곡을 모두 식별할 수 없으므로 격자에 여러 길이와 방향을 포함한다. 시야 중심, 네 모서리 및 중간 영역에서 같은 기준기를 옮겨 측정하고, 원점과 양 끝점 위치를 보존한다. 근거: NPL GPG39 Ch. 7 pp. 61–65, Fig. 28–31 https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; NIST 전 시야 왜곡 측정 방식 https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility .

핀홀 근사에서 s_x=Z_c/f_x, f_x는 px 단위 유효 초점거리이다. 렌즈 명목 초점거리(mm)를 센서 피치(mm/px)로 나눈 값은 초기 근사일 뿐이다. 초점·렌즈 위치 변화가 있으면 교정값을 다시 측정한다. Z_c는 카메라 좌표계의 광축 깊이로, 하우징에서 물체까지의 기계적 working distance와 같다고 가정하지 않는다. 근거: OpenCV projection model https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html ; 초점 설정에 의한 유효 초점거리 변화 논의 https://pmc.ncbi.nlm.nih.gov/articles/PMC7570703/ .

독립 Z 스윕에서 동일 기준기의 길이를 각 높이에서 여러 번 재서 국소 민감도 g_Z=∂ln(s)/∂Z (mm^-1)를 추정한다. 텔레센트릭이면 명목상 작은 값이 기대되지만 0으로 고정하지 않는다. 실제 유효 범위는 별개 Z 검증에 의해 정의한다. 근거: NPL GPG39 Ch.4 https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; Nogueira et al. 2023 §2.4 https://www.mdpi.com/1424-8220/23/13/5994 .

### 1.3 에지 국소화 측정

제안: 원영상에서 에지 법선 방향 위치 q(px)를 추출한다. 조명 프로파일의 단순한 검증 모델은 다음과 같다.

$$
I(q)=I_0+\frac{A}{2}\left[1+\operatorname{erf}\left(\frac{q-q_e}{\sqrt{2}w}\right)\right]+\epsilon_I.
$$

I_0,A,ε_I는 디지털 밝기값, q_e는 에지 위치(px), w는 블러 폭(px). 이상적인 대칭 스텝의 Gaussian 블러에 해당하는 가정이며 실제 광학/반사면에 맞지 않으면 사용하지 않는다. 에지 검출 방식의 근거: NPL GPG39 pp. 62–64(임계값·프로파일) https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; Nogueira et al. 2023 §2.3(모델 기반 subpixel 처리) https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ .

반복 영상에서 평균 위치와 표준편차를 계산한다. 위치를 아주 조금씩 바꾸는 독립 스테이지 실험은 pixel-phase 편향을, 조명·초점·노출 스윕은 조건별 편향을 분리한다. 두 끝점의 공분산도 추정한다. 에지 전체가 흔들리는 공통 병진은 길이 차에서 상쇄될 수 있으므로 좌표 드리프트와 길이 드리프트를 동일시하지 않는다(수학적 귀결). subpixel 보간을 사용했다는 사실만으로 정확도가 0.1 px라는 보장은 없다. 근거: NIST Gauge R&R https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

## 2. (b) 표준과 지배 방정식

### 2.1 표준 및 원문

| 문헌·기관 | 적용 목적 | 원문 URL |
|---|---|---|
| JCGM 200:2012, VIM 3판 | measurand, calibration, repeatability, instrumental drift, metrological traceability | https://www.bipm.org/en/doi/10.59161/jcgm200-2012 |
| JCGM 100:2008, GUM | 입력량의 불확도 및 전파; JCGM 출판 목록에서 후속 지침도 확인 가능 | https://doi.org/10.59161/JCGM100-2008E |
| JCGM 101:2008, GUM Supplement 1 | 비선형 모델의 Monte Carlo 전파 | https://doi.org/10.59161/JCGM101-2008 |
| JCGM GUM-6:2020 | 측정 모델 구성 | https://doi.org/10.59161/JCGMGUM-6-2020 |
| JCGM 106:2012 | 측정 불확도와 적합성 판정, 위험 기반 acceptance interval | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| ISO 10360-7:2011 | 영상 프로브 Cartesian CMM의 선형치수 인수/재검증 시험; 일반 고정 카메라에 자동으로 적용되는 규격은 아님 | https://www.iso.org/standard/43904.html |
| C. M. Croarkin, 2003, NIST/SEMATECH Engineering Statistics Handbook Ch.2 | 반복성·재현성·안정성 및 Gauge R&R | https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm |
| NIST TN1297, Appendix A | 공분산 포함 불확도 전파 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| Tim Coveney, 2014, NPL GPG39 | 영상 기반 치수 측정 실무 | https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf |
| Zhengyou Zhang, 2000, IEEE TPAMI 22(11), 1330–1334 | 평면 패턴을 이용한 카메라 교정 | https://doi.org/10.1109/34.888718 ; https://cecas.clemson.edu/~stb/ece847/internal/classic_vision_papers/zhang_calibration_pami2000.pdf |
| OpenCV calib3d 4.x, 공식 API | 좌표계·왜곡계수 순서와 구현 | https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html |

ISO 전문의 모든 조항, 해당 TAKT 설비의 인증 적합 여부: not found. ISO 공개 범위 설명만으로 인증 준수를 선언하지 않는다.

### 2.2 실제 카메라의 전방 모델

월드 끝점 P_i=(X_i,Y_i,Z_i)^T (mm), 카메라 좌표 C_i=R_t P_i+d_t=(X_c,Y_c,Z_c)^T (mm). R_t는 무차원 회전행렬, d_t는 병진(mm), t는 시뮬레이션 시각(s)이다.

$$
x=X_c/Z_c,\quad y=Y_c/Z_c,\quad r^2=x^2+y^2
$$

$$
a(r)=1+k_1r^2+k_2r^4+k_3r^6
$$

$$
x_d=xa(r)+2p_1xy+p_2(r^2+2x^2),\quad
y_d=ya(r)+p_1(r^2+2y^2)+2p_2xy
$$

$$
u=f_x x_d+c_x,\quad v=f_y y_d+c_y .
$$

x,y,r,x_d,y_d 및 k_1,k_2,k_3,p_1,p_2는 정규화된 좌표계에서 무차원; f_x,f_y,c_x,c_y,u,v는 px. 축 skew=0으로 가정한다. 더 높은 차수, rational, prism 모델은 잔차와 별도 검증에서 필요할 때만 추가한다. 이 방정식은 OpenCV 5계수 모형의 특수한 경우이다. https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html .

평면 Z=0, 왜곡 제거 영상의 동차좌표 m~=(u,v,1)^T, P~=(X,Y,1)^T에 대해

$$
\lambda \widetilde m=H\widetilde P,\qquad H=K[r_1\ r_2\ d].
$$

K는 위 내참수로 구성한 카메라 행렬, r_1,r_2는 R의 첫째·둘째 열, λ는 깊이에 대응하는 동차 스케일. 해당 평면에서 H 역변환으로 실세계 X,Y를 얻는다. Z=h로 알려진 평면은 d 대신 d+r_3 h를 사용한다. Zhang (2000), §2–3: https://doi.org/10.1109/34.888718 . 단일 평면의 투영만으로 임의의 물체 깊이를 동시에 결정하지 않는다. 서로 다른 기울기를 가진 교정 영상으로 파라미터를 식별하고 교정 후 별개 표준으로 길이를 확인한다.

### 2.3 관측값의 생성: 실제 계기와 저장된 교정값 분리

제안: θ_t=(K_t,k_t,p_t,R_t,d_t)는 실제 계기의 숨은 상태, θ_hat,c는 마지막 교정 버전의 추정치. F_θ는 위 전방 함수이고 G_θhat는 왜곡 역변환과 평면 역투영을 포함한 역함수이다.

$$
m_{i,t}=F_{\theta_t}(P_{i,t})+b_{e,i}(q_t)+\varepsilon_{i,t},\qquad
\widehat P_{i,t}=G_{\widehat\theta_c}(m_{i,t};h_{\rm used})
$$

$$
L_t=\|P_{2,t}-P_{1,t}\|_2,\qquad
Y_t=\|\widehat P_{2,t}-\widehat P_{1,t}\|_2.
$$

m,b_e,ε는 2차원 px 벡터; q_t는 조명·초점·모서리 유형 등 조건; P_hat는 객체 좌표(mm), L,Y는 mm. h_used는 검사 소프트웨어가 사용한 높이(mm)이며 실제 높이와 다를 수 있다. 양쪽 끝점의 에지 편향과 오차를 각각 발생시킨 뒤 역투영한다. 동일 끝점에 이미 들어 있는 왜곡·교정오차를 다시 길이 오차로 중복 가산하지 않는다.

이 모델 구조는 연구 제안이다. 투영식 및 높이 보정의 근거는 https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ 이다.

### 2.4 스칼라 축약식과 원근 오차

고정 정면 평면, 같은 초점, 등방 스케일 s_0=Z_0/f_0 (mm/px), Z_t=Z_0+ΔZ이고 왜곡·기울기를 무시하면 실제 영상 길이는 n_t=f_t L/Z_t (px). 저장된 s_0를 쓰는 계기의 관측은

$$
Y=L\frac{Z_0}{Z_0+\Delta Z}\frac{f_t}{f_0}.
$$

따라서 Δf=f_t-f_0, |ΔZ|/Z_0와 |Δf|/f_0가 충분히 작을 때

$$
\frac{Y-L}{L}\simeq \frac{\Delta f}{f_0}-\frac{\Delta Z}{Z_0}.
$$

이는 위 핀홀 식으로부터의 본 보고서 유도이며, ΔZ>0이면 길이가 작게 측정되는 부호에 유의한다. 예를 들어 Z_0=200 mm, ΔZ=+1 mm, L=20 mm, f_t=f_0로 가정하면 Y=19.9004975 mm, 편차 -99.5025 μm이다. 이 숫자는 문헌 측정값이 아닌 계산용 단위 테스트이다. 원근식 근거: https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html .

평면이 기울면 각 끝점 깊이가 달라지므로 단일 s 사용을 중단하고 H 또는 양 끝점 전방 모델을 사용한다. 관련 원근 민감도 실험: *Effects of camera external parameters error on measurement accuracy in monocular vision*, Measurement, 2024, https://www.sciencedirect.com/science/article/pii/S0263224124002987 (초록/공개 부분 확인, 원문 저자·수치 표: not found; 보조 근거만 사용).

빠른 시뮬레이션에서 이미 보정된 영역이라면 아래 국소식으로 대체 가능하다.

$$
Y_{j,t}=L_{j,t}(1+\beta_t+g_m\Delta Z_t)
+B_{\rm field}(x_j,y_j,\phi_j,L_j)+B_{\rm edge}(q_{j,t})
+\epsilon_{L,j,t}.
$$

β_t는 무차원 잔여 배율 편향, g_m은 관측 배율의 Z 민감도(mm^-1; 위 정면 핀홀에서 -1/Z_0), ΔZ는 mm, B_field와 B_edge는 mm, x_j,y_j는 정규화 영상 중심 위치, φ_j는 길이 방향(rad), ε_L은 mm. B_field는 실제 왜곡이 아니라 교정 후 잔차이며 이미 전방 모델로 포함했다면 사용하지 않는다. 길이가 넓은 시야를 가로지르면 끝점별 모델로 돌아간다.

### 2.5 텔레센트릭 분기

$$
m=A P_{xy}+c+\delta_{\rm opt}(P_{xy},Z)+\varepsilon
$$

A는 2×2 행렬(px/mm), P_xy는 평면 좌표(mm), c·δ_opt·ε는 px. 깊이 민감도는 유효 텔레센트릭 범위 내 독립 Z 스윕으로 적합한다. 이상적인 객체측 텔레센트릭 가정에서는 Z에 따른 배율 변화가 작지만, 잔여 왜곡과 초점 제한 및 물체 기울기에 따른 투영 길이 변화는 남는다. NPL GPG39 Ch.4 https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; J. Caja, E. Gómez, P. Maresca, 2015, *Precision Engineering* 40, Part I, https://doi.org/10.1016/j.precisioneng.2014.10.006 .

### 2.6 시간 드리프트와 반복오차

[확립] VIM은 계기 드리프트와 반복성 등 측정 정밀도의 조건을 구분한다. https://www.bipm.org/en/doi/10.59161/jcgm200-2012 . NIST는 게이지 연구에서 시간에 따른 안정성 및 편향을 별도로 분석하도록 안내한다. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm .

[제안] 온도 관측값과 경과시간을 사용한 최소 상태식:

$$
T_{t+\Delta t}=T_{\infty,t}+(T_t-T_{\infty,t})e^{-\Delta t/\tau_T},\quad
T_{\infty,t}=T_{a,t}+\Delta T_{\rm on} I_{\rm on,t}
$$

$$
\beta_t=\beta_{\rm off,c}+a_T(T_t-T_c)+b_t,\qquad
b_{t+\Delta t}=b_t+v_b\Delta t+\sigma_b\sqrt{\Delta t}\xi_t .
$$

T,T_a,T_c,T_inf는 온도, ΔT_on은 온도차(K), τ_T>0은 열 시정수(s), I_on은 전원 상태 0/1; β_off,c 및 b는 무차원, a_T는 K^-1, v_b는 s^-1, σ_b는 s^-1/2, ξ_t는 독립 평균0·분산1 확률변수. θ의 특정 파라미터(예: f_x)에도 같은 방식으로 적용 가능하지만 β와 동시에 동일 효과를 적용하지 않는다.

온도 센서값을 입력할 수 있으면 첫 식 대신 실측을 사용한다. 드리프트가 랜덤워크라는 문헌의 보편적 결론은 없으며 본 제안은 느린 편향의 축약 상태이다. 독립적인 전원/온도 이력 실험으로 τ_T,a_T,v_b,σ_b를 추정하고, 잔차의 자기상관과 온도 상승/하강 이력을 확인한다. 실험 근거: Marcin Adamczyk, Paweł Liberadzki, Robert Sitnik, 2018, *Sensors* 18(11), 3685, https://doi.org/10.3390/s18113685 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ . 해당 연구는 일반 장비의 온도 히스테리시스와 특수 개조된 장비의 보정 성능을 구분한다.

정비·교정 이벤트 c의 경우 (제안):

- 교정만 시행: θ_hat,c를 새 교정 추정치로 변경한다. 실제 θ_t 및 제품 L은 변경하지 않는다.
- 렌즈 교체/지그 조정: 실제 θ_t에 별도의 물리적 개입을 기록하며 교정 버전을 무효화하고 검증 후 재개한다.
- 청소/조명 변경: 에지 편향·검출 실패율에 대한 해당 개입의 측정된 효과만 반영한다.
- 전원 재시작: 열 상태를 이력에 따라 이어가며 자동으로 편향을 0으로 만들지 않는다.

계수의 보편적인 드리프트 속도, 확산계수, 교정 후 초기 잔차 분포, 정비 효과량: not found. 현장 독립 실험이 필요하다.

### 2.7 반복성, 재현성과 불확도 전파

동일 기준기를 동일 조건에서 n회 촬영한 Y_r(mm):

$$
\bar Y=\frac{1}{n}\sum_{r=1}^{n}Y_r,\quad
s_{\rm rep}=\sqrt{\frac{\sum_{r=1}^{n}(Y_r-\bar Y)^2}{n-1}},\quad
u_A(\bar Y)=s_{\rm rep}/\sqrt n .
$$

마지막 식은 독립 반복에만 적용한다. 단일 검사 결과의 반복성 성분은 s_rep이지 s_rep/√n이 아니다. 날짜·로딩·조작자·카메라 차이는 중첩/교차 게이지 연구로 별도 분산성분을 추정한다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm .

GUM의 일차 전파를 위 모델에 적용하면

$$
u_c^2(Y)=J\Sigma J^T=\sum_i J_i^2u_i^2+2\sum_{i<j}J_iJ_j\operatorname{cov}(q_i,q_j),
\qquad J_i=\partial Y/\partial q_i .
$$

q_i는 입력량, u_i는 해당 단위의 표준불확도, Σ는 입력 공분산 행렬, J_i의 단위는 mm/(q_i 단위), u_c(Y)는 mm. 비선형성이 크거나 분포 비대칭이면 Monte Carlo로 같은 입력 공동분포를 전파한다. U=k u_c는 확장불확도(mm)로 k는 무차원 포함인자이며 원하는 포함확률과 분포에 근거해 선택한다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

특수하게 Y=s n이고 1차원 끝점 좌표 u_1,u_2에서 n=u_2-u_1>0, s와 좌표 오차가 독립이면

$$
u^2(Y)=n^2u^2(s)+s^2[u^2(u_1)+u^2(u_2)-2\operatorname{cov}(u_1,u_2)].
$$

추가로 높이의 불확도 u(Z)와 국소 왜곡 잔차 등을 해당 민감도와 함께 포함한다. 다만 배율 교정의 불확도가 이미 s의 공분산에 들어 있으면 중복 산입하지 않는다. 정수 픽셀 반올림만 있고 반올림 오차가 균등·독립인 가정에서는 끝점당 u=1/√12 px, 두 끝점 차의 u=1/√6 px이다. 이는 계산상 예시이며 실제 에지 검출기의 성능은 아니다. 근거: NIST TN1297 Appendix A https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

또한 제품 사이의 변동과 계기 변동은 독립인 단순 모형에서 Var(Y)=Var(L)+Var(error)이고, 상관이 있으면 2Cov(L,error)를 추가한다. 생산품 Y만으로 각각 식별하는 것은 불가능하므로 참조 측정과 반복 촬영이 필요하다(분산의 대수 및 실험설계 제안). 측정 불확도와 공정 공차, 계기의 최대허용오차(MPE), 관측된 bias, RMSE는 서로 바꿔 쓰지 않는다.

## 3. (c) 문헌 수치, 조건, 적용 한계

아래 수치는 서로 다른 장비 및 관측량이다. 하나의 균일분포 prior로 섞지 않는다. 특히 픽셀 재투영 잔차, 에지 반복오차, 객체 길이오차, 배율 편차, 렌즈 왜곡률은 서로 다른 양이다.

| 출처/위치 | 보고값 또는 보고값에서의 계산 | 조건과 해석 |
|---|---|---|
| Coveney, NPL GPG39 (2014), Ch.4 pp.47–49 | 일반 렌즈 가장자리 왜곡 1–3%; 고해상도 렌즈 일반적으로 1% 미만; macro 일반적으로 0.1% 미만; 텔레센트릭 0.1–0.9% | 기관 실무 가이드의 예시 범위, 특정 렌즈 인증값이 아님. 왜곡률은 k_i가 아니고 반경 변위/배율 관련 사양 정의를 확인해야 함. https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf |
| Oviedo-Montaño, Icasio-Hernández, Valenzuela-Galván, Benitez, Brau-Ávila, 2026, *Applied Sciences* 16(20) 10161, Table 2 | f_x=2373.91 px, f_y=2375.51 px; k_1=0.3989, k_2=0.2834, k_3=-0.2201, p_1=0.000045, p_2=-0.00073; MRE=0.093 px | 산업용 Basler, 2448×2048 px, 29 교정 영상. 단일 실험의 교정 파라미터이며 범용 계수 아님. https://www.mdpi.com/2076-3417/16/20/10161 |
| 같은 논문 §2, Fig.4–5, Table 3 | GSD=0.03231 mm/px; 독립 세션 10일에 걸친 GSD CV=0.038%; 핀 게이지 CV=0.0073–0.0119%; 에지 10–90% 상승폭 2.98 px, SD 0.35 px (n=10) | 인증 핀으로 배율 설정, 후속 핀 비교; edge rise는 위치 σ가 아님. CV는 SD/평균×100%, 배율 드리프트 속도 아님. https://www.mdpi.com/2076-3417/16/20/10161 |
| Nogueira, Barca, Pimenta, 2023, *Sensors* 23(13) 5994, §2.5, Table 1 | 일반 16 mm 렌즈, 카메라 약 0.8 m 높이, 센서 피치 2.4 μm, 70 mm 고정 게이지의 3σ=0.004 mm → σ=1.33 μm(계산) | 움직이지 않은 반복 영상의 길이 산포; 제품 높이 보정 조건. https://www.mdpi.com/1424-8220/23/13/5994 |
| 같은 논문 Table 2 | 40–80 mm 게이지, 높이 약 8.88–8.98 mm(각 ±0.02 mm), 세 sequence의 3σ=0.005–0.019 mm → σ=1.67–6.33 μm(계산) | 임의 자세·높이 제약하 반복, 해당 측정량의 총 산포; 끝점 σ_px로 직접 사용 불가. https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ |
| Adamczyk, Liberadzki, Sitnik, 2018, *Sensors* 18(11) 3685, §3/Fig.3–6 | 예열 중 카메라 몸체 약 +20°C, 렌즈 약 +16°C, 수평/수직 평균 좌표 드리프트 0.3/1.1 px | 500 ms 프레임 간격, 노출 100 ms, 약 3600 프레임; 방향과 열이력 의존. 길이 편향 계수와 다름. https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ |
| 같은 논문 §5–7/Fig.11–15 | 개조한 장비의 10–52°C 시험; 독립 온도 영상에서 좌표 RMS(px) I: 0.191→0.100, J: 0.576→0.090 | 4차 다항식 보정; 일반 카메라 보장값 아님. https://www.mdpi.com/1424-8220/18/11/3685 |
| Oviedo-Montaño et al., 2026, Table 12 | 치수별 k=2 확장불확도 0.0126–0.0514 mm | 실제 부품, CMM 대조 및 GUM 예산; 논문이 반공차를 분모로 사용함. https://www.mdpi.com/2076-3417/16/20/10161 |

### 3.1 계수 레지스트리에 넣을 수 있는 것과 없는 것

| 계수 | 등록 판정/권고 |
|---|---|
| k_1,k_2,k_3,p_1,p_2 | 위 Oviedo-Montaño 등 Table 2의 단일 실제 세트는 문헌 재현용 fixture로 저장할 수 있음. 서로 다른 좌표 정규화의 계수는 비교 불가. 보편적인 범위: not found. |
| s_0 | 해당 설비·해당 교정 버전에서 기준기로 측정한 값만 운영 계수. 문헌 예시 0.03231 mm/px의 조건은 위 표 참조. |
| g_m | 핀홀의 이론 -1/Z_0(국소); 텔레센트릭의 실제 잔차 민감도 범위: not found. 독립 Z 스윕 필요. |
| σ_e (개별 끝점) | 길이 산포/재투영 오차/edge-rise로 대신할 수 없음. 장비에 독립적으로 측정된 전이 가능한 범위: not found. |
| a_T,τ_T,v_b,σ_b | 온도 및 열이력의 실험 근거는 있으나 공통 수치: not found. 좌표 드리프트를 L 배율계수로 해석 금지. |
| B_field | 기준 격자를 이용한 위치·방향·길이별 잔차 맵; 본 조사에서 범용 맵/독립 공분산: not found. |
| 정비 소요시간·수리 효과 | 카메라 청소/재교정/교체의 보편적인 분포: not found. 실제 설비·작업자 로그 필요. |

근거: https://www.mdpi.com/2076-3417/16/20/10161 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html .

### 3.2 적용 가능한 운전 범위와 실패 조건

[제안] 모델의 valid flag는 교정 데이터와 독립 검증으로 정한 지원영역 안에서만 true로 한다.

| 범위 | 중단 또는 상위 모델 전환 조건 |
|---|---|
| 공간 | 양 끝점이 교정/검증된 ROI 밖, 왜곡 역함수의 비가역성, 지그 이동 후 새 자세 미확인 |
| 높이·자세 | Z 스윕 또는 평면 기울기 검증 범위 초과, 비평면 대상, 가려진 모서리/서로 다른 높이의 에지 |
| 광학·영상 | 초점/조리개/줌/해상도·crop 변경 후 버전 미갱신, 포화/대비 부족/블러 증가로 에지 추출 실패 |
| 온도·시간 | 관측한 예열/냉각 범위 밖, 검증된 드리프트 기간 초과, 열이력에 따른 다중 경로 |
| 대상·정의 | 모따기·반사·투명층 등으로 이미지 경계가 기준기의 정의와 불일치, 제품 실제 길이의 기준온도 불일치 |
| 통계 | 편향의 절댓값 및 예측 오차·불확도가 사전 계약을 초과, 새로운 조건에서 오차 분포 이동 |

근거: OpenCV 왜곡모델과 역변환 https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html ; NPL GPG39 Ch.7 https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; Nogueira et al. §2.4–4(가려짐/모따기) https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ ; Adamczyk et al. §3 https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ .

범용 최대 기울기, 최대 Z 편차, 최소 대비, 허용온도·초점범위의 수치: not found. 이러한 값은 개별 렌즈/카메라/ROI/공차와 검증 데이터에 의존한다. 설비별 수치가 없으면 extrapolated/invalid로 반환한다.

## 4. (d) 공개 기준기와 여러 영상 위치의 측정 데이터

### 4.1 가장 직접적인 공개 길이 자료: 게이지 블록 다중 자세

Vinicius V. E. Nogueira, Luiz F. Barca, Tales C. Pimenta (2023), *A Cost-Effective Method for Automatically Measuring Mechanical Parts Using Monocular Machine Vision*, Sensors 23(13), 5994.
원문: https://doi.org/10.3390/s23135994 ; https://www.mdpi.com/1424-8220/23/13/5994 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ .

원자료 위치: §3.1, Fig.8(게이지 블록과 모서리), Table 1(고정 70 mm 반복), Table 2(다중 임의 자세/높이의 요약), §3.2 및 Table 3(CMM 대조 원형 시편). Table 2는 프레임별 원시표가 아니라 sequence별 요약표이다.

다음은 Table 2의 데이터에서 본 보고서가 산출한 각 sequence 평균과 명목값 차이의 범위, 보고된 3σ의 범위이다. 불확도 열은 논문의 게이지 블록 표기이며 포함인자·인증서 원문은 not found.

| 기준 명목 길이 (mm) | 기준 불확도 표기 | 높이(mm) | 세 sequence 평균 - 명목값 범위(μm, 계산) | 3σ 범위(μm) |
|---:|---|---:|---:|---:|
| 40 | <0.15 μm | 8.98 ± 0.02 | -5 ~ +5 | 5–10 |
| 50 | <0.15 μm | 8.96 ± 0.02 | -5 ~ +4 | 9 |
| 60 | <0.15 μm | 8.88 ± 0.02 | -8 ~ 0 | 6–8 |
| 70 | <0.15 μm | 8.98 ± 0.02 | -2 ~ +2 | 6–19 |
| 80 | <0.15 μm | 8.92 ± 0.02 | 0 ~ +7 | 8–12 |

출처: https://www.mdpi.com/1424-8220/23/13/5994#sec3-sensors-23-05994 ; 원문 Table 2는 https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ 에서도 검색 가능. 모든 숫자는 그 표 또는 그 표의 단위 변환 및 차이 계산이다. 이 자료는 반복 및 자세 변경의 크기를 점검할 수 있지만, 각 프레임의 영상 (u,v), 정확한 Z·각도·시각, 개별 게이지의 인증 보정값, 원영상과 교정 공분산의 완전한 짝자료는 not found. 따라서 위치별 Brown 계수의 독립 식별 및 시간 드리프트 모델의 승인용으로는 불충분하다. CMM 비교에서 원형 시편의 모따기는 기준 measurand 차이를 유발할 가능성이 있어, 서로 다른 정의의 길이를 합치지 않는다.

### 4.2 명확한 시야 내 위치 실험 — 추적성 한계 및 원자료 이상

Xianyou Li, Shun Wang, Ke Xu (2022), *Automatic Measurement of External Thread at the End of Sucker Rod Based on Machine Vision*, Sensors 22(21), 8276.
원문: https://doi.org/10.3390/s22218276 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9658888/ .

§2.4, Fig.6의 시야 내 다섯 위치, Fig.7의 블록 영상, Table 3의 길이값(각 3자세, 3종 블록, 총 45개 길이 측정)을 공개적으로 확인했다. 블록 5, 8, 20 mm의 명목 정확도 편차는 각각 ±0.2, ±0.2, ±0.3 μm라고 보고된다. 저자들은 실제 길이를 별도로 측정하지 못하여 명목값을 참값으로 간주했다고 밝힌다. 따라서 독립적 인증값이 있는 추적성 자료라고 판정하지 않는다.

원자료 이상 점검: 공개 Table 3의 Position3 두 번째 5 mm 값은 5.235 mm(명목과 235 μm 차이)이고 8 mm 블록의 Position3 세 번째 값은 8.089 mm이다. 반면 저자는 MPE_E=(30+L/10) μm (L은 mm)를 보고한다. 5 mm에서 식의 값은 30.5 μm이므로, 표에 보이는 모든 개별 오차의 상한이라고 해석하면 불일치한다. MPE 산출의 정의/오탈자 여부/해당 행의 제외 근거: not found. 데이터의 이상치를 임의로 고치거나 버리지 않는다. 위치별 회귀·강건성 테스트에는 유용하지만 절대 정확도 승인용으로 기각한다. 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC9658888/ Table 3, §2.4.

§4.3, Table 4, Fig.24–25에는 별도 UTM 기준 측정이 존재한다. UTM의 명시 사양은 길이 눈금 1 μm, MPE_E=(2.25+L/40) μm, MPE_P=1.5 μm, 실내 20°C이다. 이는 MPE이지 교정성적서의 확장불확도와 같지 않다. 해당 UTM 데이터는 나사 형상 비교이며 위 다섯 위치의 블록을 UTM으로 인증한 자료가 아니다. https://pmc.ncbi.nlm.nih.gov/articles/PMC9658888/ .

### 4.3 국가 계량기관의 추적성 높은 후보

J. Caja, E. Gómez, P. Maresca (2015), *Optical measuring equipments. Part I: Calibration model and uncertainty estimation*, Precision Engineering 40, DOI https://doi.org/10.1016/j.precisioneng.2014.10.006 ; Part II: *Measurement traceability and experimental study*, Precision Engineering 40, 305–308, DOI https://doi.org/10.1016/j.precisioneng.2014.10.005 .

Part II 공개 본문 일부 https://www.sciencedirect.com/science/article/pii/S0141635914001615 에서 CEM(스페인 국가 계량기관)의 간섭계 비교로 교정된 선척, 명목 100 mm 길이, 눈금 간격 0.1 mm, Table 1의 0.4 mm까지의 인증값, 0.62×0.47 mm 시야와 X/Y/45° 방향 측정을 확인했다. Mitutoyo Ultra-QV350의 표시 분해능 0.01 μm라는 수치는 불확도가 아니라 분해능이다. Part I에는 dot 직경 65 μm·피치 125 μm의 타깃과 CEM 장비 적용이 설명된다. https://www.sciencedirect.com/science/article/pii/S0141635914001627 .

이 조사의 공개 접근에서는 Part II Table 1 실제 인증값 및 불확도 숫자, 개별 방향별 결과표와 실제 영상 위치 좌표를 모두 확보하지 못했다: not found. 따라서 추적성 높은 우선 입수 후보로 분류하되 원문 수치를 추정하지 않는다.

NIST, *Optical Aperture Area and Coordinate Measurement Facility*: https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility . 해당 시설은 간섭계 추적 XY 스테이지 및 NIST SRM-5001 격자 표준을 이용하고, fiducial을 시야 내 이동시켜 광학 왜곡을 특성화한다고 설명한다. 이는 독립 위치 맵을 생성하는 실험 설계의 권위 있는 근거이다. 그러나 공개 페이지에는 각 영상 위치의 원시 좌표/길이 짝표 및 개별 측정 불확도가 제공되지 않는다: not found. 따라서 시설 소개를 원시 검증 데이터로 계산에 사용하지 않는다.

### 4.4 부품별 카메라–CMM 짝자료와 기준기의 불확도

Angel Adrian Oviedo-Montaño, Octavio Icasio-Hernández, Margarita Valenzuela-Galván, Victor H. Benitez, Agustin Brau-Ávila (2026), *Vision-Based Measurement System for Automated Quality Inspection of CNC Turned Components*, Applied Sciences 16(20), 10161.
원문: https://doi.org/10.3390/app162010161 ; https://www.mdpi.com/2076-3417/16/20/10161 .

- 보충자료 Table S1: 108부품 ID, CMM의 D1–D4,L1, GSD(mm/px), VMS의 leave-one-out 오프셋 보정 후 치수(mm). 저자가 CSV 공개를 명시한다. 보충 링크: https://www.mdpi.com/article/10.3390/app162010161/s1 . 이 조사에서는 보충 파일의 실제 바이트/행을 열 수 없었다. 실제 파일명·해시·행 검산: not found. 본문 원문/검색 추출에서 데이터 구조를 확인한 것이며 CSV를 직접 분석한 것이 아니다.
- 기준 Mitutoyo CRT-P504 CMM, 인증서 MTKD-256864, 분해능 0.5 μm, 기록 간격 2.54 μm, MPE=±(1.7+3L/1000) μm (L mm). 논문 §4.1/4.4는 MPE를 균등분포로 모델링하여 u_ref=MPE의 절댓값/√3을 사용한다. 인증서 전체 및 개별 기준값의 공분산: not found. 예시: L=20 mm이면 MPE=1.76 μm, 이 논문의 분포 가정으로 u_ref≈1.016 μm(계산).
- Fig.5, Table 3에는 12.5984 mm 인증 핀으로 배율을 고정하고 다른 두 핀의 길이 잔차를 비교한 결과가 있다. 12.5476/12.5730 mm 명목 핀에 대해 nominal-minus-measured 방향으로 +1.9/-0.7 μm를 보고한다. 인증서 전체와 핀의 정확한 화면 좌표: not found.
- Table 6, Fig.11은 보정 후 비교 결과, Table 12는 불확도 예산이다. 논문은 leave-one-out 구조 때문에 치수별 평균 편향이 0이 되는 점을 명시한다. 보고된 RMSE 상한 0.02558 mm는 해당 교차검증 결과이다. 제3의 신규 설비/날짜/부품에서의 완전 독립 시험과 동일하지 않다.

이 자료는 검사 정책에서 false accept/reject를 평가하기 위한 실측 짝자료의 좋은 후보다. 하지만 각 관측의 영상 (u,v), 높이·노출·온도·정비 이력이 결합된 좌표 원자료는 not found. 이미 보정된 VMS 자료만으로 원래 오프셋을 재학습하고 동일 자료에서 독립 승인하지 않는다.

### 4.5 시간·온도와 개입이 표시된 보조 자료

Adamczyk, Liberadzki, Sitnik (2018), Sensors 18(11) 3685, https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; https://www.mdpi.com/1424-8220/18/11/3685 .

Fig.2의 타깃은 6×9 원 마커(직경 8 mm, 명목 피치 30 mm)를 CMM 광학 헤드로 검사했다. Fig.3–6은 예열/온도 이력, Fig.11은 온도 보상 전후 좌표 RMS, Fig.12는 온도별 RMS, Fig.13–14는 자세, Fig.15 및 Table 1은 보정 전후 별도 자세의 이동 편차를 제공한다. 검사 타깃 자체의 전체 인증 좌표표, 기준기의 교정 불확도(광학 헤드 분해능만으로 대체 불가), 모든 프레임별 CSV: not found. 위치 안정성·개입 효과의 보조 자료이지 독립적으로 추적 가능한 평면 길이 검증 자료는 아니다.

### 4.6 데이터 확보 결론

| 데이터 | 복수 영상 위치/자세 | 참조 수준 | 공개 원자료 상태 | 사용 등급(본 보고서) |
|---|---|---|---|---|
| Nogueira 2023 Table 1/2 | 임의 다중 자세, 정확 좌표 미공개 | 기준 블록 불확도 표기 | 길이 요약표 열람, 프레임별 not found | B: 분산 범위 대조 |
| Li 2022 Table 3 | 5 위치×3 자세 | 블록 명목값/정확도 편차, 실제 인증값 없음 | 개별 길이값 열람 | C: 이상치·공간 민감도 |
| Caja 2015 Part II | X/Y/45° | CEM 간섭계 교정 | 표 위치 확인, 숫자 전문 not found | A 후보: 입수 필요 |
| Oviedo-Montaño 2026 S1 | 부품별, 위치 좌표 not found | 인증 CMM, MPE/불확도 예산 | CSV 공개 안내, 직접 열람 not found | A 후보: 실제 CSV 확보 후 |
| Adamczyk 2018 Fig.3–15 | 마커·자세·온도 | CMM 확인 타깃, 전체 불확도 not found | 그래프/요약, 프레임별 not found | B: 드리프트 구조 |
| NIST 시설 | 전 시야 이동 fiducial | SI 추적 스테이지/표준 | 계측 절차 공개, 원시 짝표 not found | 방법론 |

출처는 각 위 절의 원문 URL. 다중 영상 좌표, 독립 기준 길이 인증값 및 불확도, standoff/온도/조명 시간 이력, 개입 전후 값을 모두 포함하는 완전 공개 데이터셋: **not found**. 이 결손을 숨기고 독립 검증 완료라고 선언하지 않는다.

## 5. (e) 홀드아웃 검증 및 사전 판정 계약

### 5.1 분리된 3단계 검증

[제안] (V0) 수학/단위 검증: 시뮬레이터 자체의 관측식이 해석해와 일치하는지 확인. (V1) 공개 자료의 재현: 문헌의 조건과 같은 관측량에 한해 값 또는 범위를 대조. (V2) 현장 독립 기준기 실험: 학습/교정에 쓰지 않은 기준기, 영상 위치, 높이, 날짜, 개입 이력에 대한 사전 고정 예측을 평가. V0/V1 성공만으로 V2를 통과 처리하지 않는다. 근거: 교정과 별도 검증의 구분은 https://www.bipm.org/en/doi/10.59161/jcgm200-2012 ; https://www.iso.org/standard/43904.html ; 측정 위험과 acceptance interval은 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

### 5.2 V0 재현 가능한 결정론 시험

모든 수치는 시험 정의(문헌 실측값 아님). Δt=1 s, L=20 mm, Z0=200 mm, f_x=f_y=1000 px, c_x,c_y 임의 고정, R=I, 두 점은 광축에 수직인 평면에서 동일 높이, 왜곡/잡음 0, 저장된 교정 s0=0.2 mm/px.

| t(s) | 실제 Z(mm) | 교정 상태 | 예측 영상 길이(px) | 예측 관측 Y(mm) |
|---|---:|---|---:|---:|
| 0–9 | 200 | s0 | 100 | 20 |
| 10–19 | 201 | s0 | 99.50248756 | 19.90049751 |
| 20–29 | 201 | 새 s=0.201 | 99.50248756 | 20 |
| 30–39 | 200 | s=0.201 유지 | 100 | 20.1 |

위 값은 §2.4의 수학적 계산이다. 예측 오차 e=Y_sim-Y_analytic(mm), 사전 수치 허용오차 예시 10^-8 mm(배정밀도 구현 시험용; 물리 허용오차와 무관). 모든 시점에서 제품 L=20 mm 불변, 교정시각 이후 버전 확인, 저장/복원 후 같은 시드 및 상태면 같은 출력이 나오도록 검사한다. 실제 설비 계수 검증이 아니다.

### 5.3 V1 공개 홀드아웃 후보(기존 공개 결과이므로 사후 맹검이라고 주장하지 않음)

- Nogueira Table 2에서 40/50/70 mm 자료로 집계 반복성의 탐색적 범위를 정하고, 60/80 mm 및 별도 sequence를 나중에 읽는 재현 절차를 새 실행자에게 제공한다. 단, 본 조사자는 이미 공개 결과를 보았으므로 이 보고서 자체는 맹검 시험이 아니다. 공개 데이터 부족으로 정확한 영상 좌표 입력 이력을 구성할 수 없다: not found.
- Li Table 3의 위치1–4를 공간 범위의 탐색 자료로, 위치5를 별도 그룹으로 고정한다. 기준값이 명목이므로 추적성 승인에는 사용하지 않는다. 포즈·높이의 상세값이 없으므로 완전한 물리 입력 이력: not found.
- Adamczyk Fig.11 및 Fig.14–15의 저자 검증 조건을 재현 후보로 등록한다. 기준 온도에서의 마커좌표, 온도 히스토리와 검증 자세를 입력하여 좌표 변위(px)와 보상 전후 RMS를 비교하는 것이 목표. 원시 프레임·정확한 입력 이력은 not found. 좌표 오차를 길이 정확도 승인으로 바꾸지 않는다.
- Oviedo-Montaño S1이 확보되면 부품 ID 단위로 분리하여 동일 부품이 교정·검증 양쪽에 들어가지 않게 한다. 공개 VMS 값은 이미 LOO 보정된 자료이므로 새 배율 모델의 독립 학습/검증에 필요한 보정 전 관측과 정확한 영상 위치는 not found. 공개 파일은 우선 정책 오분류 계산에만 활용한다.

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9658888/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; https://www.mdpi.com/article/10.3390/app162010161/s1 .

### 5.4 V2 현장용 사전등록 검증 사례 — 계획이며 미실행

목적: 평면 길이의 위치별 평균 오차, 단기 반복성, 높이 민감도 및 느린 드리프트를 동시에 검증하고, 재교정이 제품 길이를 바꾸지 않고 관측만 개선하는지 확인한다.

시험 전에 calibration/train manifest와 test manifest를 별도 파일로 만들고 모델 버전, 파라미터 및 검증 계약을 해시로 고정한다. 모델 개발자가 test의 결과를 보기 전에 독립 실험자가 원영상과 인증 기준값을 보관한다.

다음 수치는 현장 장비 사양 미제공에 따른 구체적인 예시 시험 계획이다. 실제 mm 높이/온도/공차는 장비의 안전하고 검증된 운전 범위 안에서 사전 수정하고 동결한다. 특정 논문의 실제 입력 이력이 아님.

| 구분 | 사전 고정 입력 이력(예시) |
|---|---|
| 기준기 | 훈련 블록 10/30 mm, 홀드아웃 블록 20/40 mm(모든 개별 인증 길이·u_ref·온도·기하 정의 확보) |
| 위치 | 검증된 FOV의 정규화 위치 -0.6,0,+0.6의 3×3 격자, 방향 0/45/90°; 검증 표준은 교정 표준과 별개 |
| 높이 | Z0, Z0±0.5 mm; 해당 장비에서 합법·안전·초점 범위 확인 후 고정 |
| 온도/시간 | t=0 전원 on, 기준 환경 20°C; 0–45 min 예열 관찰; t=45–75 min 일정 상태; t=75–105 min 환경 22°C로 설정; t=105–135 min 20°C 복귀; 온도 센서 시계열 실제값 기록 |
| 프레임 | 각 위치/길이/방향/높이의 조합에서 독립 프레임 10회; 고정 반복과 재로딩 반복 분리. 순서와 노출시각을 manifest에 저장 |
| 개입 | 별도 실험 세션에서 0–135 min 동일 계획, t=75 min 점검/교정 또는 sham 대조, 정비 시작/완료 실제 시각 기록. 순서 무작위화/날짜 단위 블록화 |
| 입력 | 각 프레임의 L_ref, P1/P2 또는 기준기 위치·각, 실제 Z, 카메라/환경 온도, 조명·노출·초점, 교정 버전, 개입 로그 |
| 출력 | Y_pred(mm), 위치별 평균 편향(μm), 단일 프레임 s_rep(μm), 예측 구간, invalid 여부, 정비 점유(s) |
| 동결 | 입력 manifest, 기준기의 인증정보 공개 범위, 모델/코드 버전, seed, scoring script, 수용 계약. 결과는 독립 파일에서 나중에 합침 |

실제 온도 전이 속도는 환경 제어의 실측 이력으로 입력하며 명령값 22°C가 카메라 내부온도라고 가정하지 않는다. 스테이지/게이지 인증값과 좌표계 공분산을 함께 기록한다. 실험 근거: NPL 공간별 스케일 확인 https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; NIST R&R https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; Adamczyk 온도 실험 https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; CEM 선척 비교 https://www.sciencedirect.com/science/article/pii/S0141635914001615 .

검증 측정은 두 종류의 차이를 명확히 구분한다.

$$
d_i=Y^{obs}_i-L^{ref}_i,\quad
\widehat d_i=E[Y^{sim}_i\mid X_i]-L^{ref}_i,\quad
e_i=\widehat d_i-d_i.
$$

모두 mm, 출력 보고는 1000배 한 μm. X_i는 고정한 관측 조건, Y_obs는 독립 카메라 관측값, L_ref는 독립 기준값. 확률 모델은 단일 노이즈 실현값의 일치가 아니라 반복 평균과 분포를 검증한다. 위치/조건 그룹 g의 반복 평균을 비교할 때는 각 그룹의 n_g와 표준오차, 공통 기준기 불확도를 보존한다.

$$
{\rm bias}=\frac{1}{N}\sum_i e_i,\quad
{\rm RMSE}=\sqrt{\frac{1}{N}\sum_i e_i^2},\quad
{\rm MAE}=\frac{1}{N}\sum_i |e_i|,\quad
C=\frac{1}{N}\sum_i 1\{Y_i^{obs}\in PI_i\}.
$$

N은 사전 정의한 유효 검증 관측 또는 그룹 수(프레임/그룹을 혼합하지 않고 명시), PI_i는 동결한 관측 예측 구간(mm), C는 포함률. 분모가 0이면 undefined. invalid율은 전체 예정 관측 N_plan이 분모이며 누락·검출실패를 숨기지 않는다. 동일 기준기를 공유하는 비교는 오차 간 상관을 반영한다. 통계식의 근거와 적용: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm . 위 e_i, C 및 시험 분할은 본 보고서가 정의한 검증 지표이다.

### 5.5 결과를 보기 전에 허용 기준 정하는 방법

제품 규격의 하한 LSL, 상한 USL(mm)에서 H_tol=(USL-LSL)/2 (mm)를 반공차로 명시한다. 모델에 할당된 오차 예산 δ_model, 관측 시스템 예산 δ_meas, 기준기·시험 설계 예산 δ_ref를 검사 정책의 허위 합격/불합격 허용 위험으로부터 정한다. 예측 불확도와 참조 불확도를 포함하는 비교와 결정 경계는 JCGM 106의 위험 기반 취지에 부합한다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

제안 계약 예시(사용자 지정 수치가 없어 채택 미정): H_tol=50 μm인 가상의 제품에 대해 그룹 평균 모델 오차 허용 δ_model=10 μm, RMS 한도 10 μm, 기준기의 확장불확도 예산 2.5 μm, 95% 예측구간의 목표 포함률 95%로 사전 등록한다. 실제 제품 공차가 바뀌면 결과 열람 전에 계약 전체를 다시 정한다. 이는 규격의 요구값이 아니며 문헌 계수가 아니다.

판정의 한 방법(제안): 각 중요 조건에서 |e_bar,g|의 동시 신뢰상한 또는 보수적 상한이 δ_model 이내인지, 그룹 RMS의 상한이 계약 이내인지, 구간 포함률의 사전 지정 신뢰하한이 목표와 부합하는지, 반복성 비율 s_sim/s_obs가 사전 허용대 내인지 확인한다. 다중 비교 보정과 독립 표본 단위(날짜/부품/프레임 블록), 시험력 및 최소 반복수는 훈련 자료의 분산으로 사전 산정한다. 한 번의 실험으로 효과 없음을 단정하지 않는다. 참조값·관측값·예측값 사이에 공통 계수가 있으면 차이의 불확도는

$$
u^2(A-B)=u^2(A)+u^2(B)-2\operatorname{cov}(A,B).
$$

참조 불확도가 크거나 검증 조건 밖이면 승인하지 않고 inconclusive로 판정한다. 95% 구간에 개별 표본이 모두 들어가야 한다고 요구하지 않는다. 불확도와 판정 근거: https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

실제 독립 현장 검증의 측정 이력, 시험력에 필요한 현장 분산, 사전 승인 공차 및 합격 결과: not found. 위 계약은 재현 가능한 제안이지 이미 시행한 실험의 결과가 아니다.

## 6. 검사 정책·정비와 생산능력의 결합

### 6.1 제품/관측 분리 및 의사결정 위험

제안: L_true를 생산 공정에서 갱신하고, 관측 모델은 Y를 생성한다. 제품 사양에 따른 진짜 불량 라벨은 기준 L_true 또는 독립 참조 L_ref로만 생성한다. 검사 정책은 Y와 U만 볼 수 있도록 한다. 시뮬레이터 분석가는 숨은 L_true를 평가에 사용하되 정책에는 전달하지 않는다.

단순 guard band 정책의 한 예:

$$
A=1\{LSL+g\le Y\le USL-g\},
\qquad D=1\{L_{\rm true}<LSL\ {\rm or}\ L_{\rm true}>USL\}.
$$

g≥0은 mm 단위 가드밴드(사용자 위험 계약으로 선택), A=1은 합격, D=1은 실제 불량. invalid 또는 구간이 애매한 경우 보류/재검으로 별도 분기한다. 분모를 구분한 정책 성능:

$$
FAR=\frac{\#(A=1,D=1)}{\#(D=1)},\qquad
FRR=\frac{\#(A=0,D=0)}{\#(D=0)}.
$$

위 FRR은 최종 이진 결정에 한해서 사용하며 보류 건은 따로 기록한다. 출하 불량률=합격·불량 수/최종 합격 수, 측정 불가율=검사 실패 수/검사 시도 수, 검사 커버리지=실제 검사된 고유 제품 수/검사 대상 제품 수. 검사하지 않은 제품을 정상으로 표시하지 않는다. 분모가 0이면 undefined. 해당 비율은 본 보고서의 지표 정의이며 적합성 위험 및 허용 영역의 원칙은 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

실제 기준기에도 오차가 있으므로 경계에 가까운 L_ref는 불확도 구간을 포함해 확정 라벨, 모호 라벨을 구분하고 모호 라벨 수와 판정 규칙을 보고한다. 공차를 바꾸어 겉보기 검사 정확도를 높이는 것과 장비 개선은 구분한다. 실증 사례: Oviedo-Montaño et al. 2026 §4/6, https://www.mdpi.com/2076-3417/16/20/10161 (공차별 성능과 불확도 예산).

### 6.2 정비 및 생산능력 장부

[제안] 다음 상태를 검사 자원 단위로 관리한다: OFF, WARMUP, READY, INSPECT, CALIBRATION, MAINTENANCE, FAULT. 자원 점유가 겹치지 않게 사건의 실제 기간을 관리하며, 작업 중 교정/정비를 수행할 수 없는 설정이면 큐를 막는다.

$$
A_{\rm inspect}=\frac{T_{\rm eligible}-T_{\rm down}}{T_{\rm eligible}},\quad
T_{\rm down}=\left|\bigcup_j [a_j,b_j)\cap W_{\rm eligible}\right|.
$$

T_eligible은 계획 검사 가능 시간(s), T_down은 해당 자원의 예열·교정·정비·고장 중 계획 시간과 겹치는 실제 점유의 합집합 길이(s), [a_j,b_j)는 개입 구간(s), W_eligible은 계획 시간구간 집합. 이는 제안한 자원 가용률 정의이지 표준 OEE 공식의 완전한 구현이 아니다.

Throughput=기간 중 최종 완료 수/관찰 시간(s 또는 h), reference good throughput=독립 참조 정상 최종 완료 수/같은 시간. 측정 완료, 생산 완료, 출하 완료의 경계를 명시한다. 다음과 같은 비용을 개별 항으로 비교한다.

$$
C_{\rm total}=C_{\rm inspection}+C_{\rm maintenance}+C_{\rm capacity}+C_{\rm scrap/rework}+C_{\rm escape}.
$$

단위는 동일한 통화 또는 시뮬레이션 비용 단위. capacity 비용에 정지 손실을 이미 포함했다면 같은 정비시간을 또 다른 항에서 중복 부과하지 않는다. 수리로 개선되는 관측 편향, 실제 제품 품질, 자원 점유량은 다른 출력으로 평가한다. 위 수식들은 시뮬레이터 설계 제안이다. 검사 시간·현장 CMM 대조의 실증 사례는 Oviedo-Montaño et al. (2026) https://www.mdpi.com/2076-3417/16/20/10161 (해당 장치의 4.72 s/부품 결과를 다른 설비에 그대로 이식하지 않음). 구체적인 카메라 정비 생산성·비용 계수의 공공 독립 실측: not found.

### 6.3 개입의 독립 효과 검증

같은 기준기/부품의 개입 전후를 고유 ID로 연결하고 sham 대조군을 둔다. 편향 개선의 차이의 차이(제안):

$$
\Delta b=(b_{\rm post}-b_{\rm pre})_{\rm intervention}
-(b_{\rm post}-b_{\rm pre})_{\rm control},
\quad b=E[Y-L_{\rm ref}]
$$

단위 mm; 같은 온도·시간·위치 분포에서 비교하거나 사전 정한 층화 방법을 사용한다. 편향 절댓값, 반복성, false accept/reject, 처리량, 총비용을 함께 보고한다. 단순히 편향이 감소했다는 것이 항상 개선을 뜻하지 않으므로 0에 대한 거리를 비교한다.

검사 정책 시뮬레이션은 동일 제품 발생·외란을 공통 시드로 사용하고, 검사 랜덤 스트림과 정비 랜덤 스트림을 분리해 사건 순서 변화가 제품 진실을 바꾸지 않도록 한다. 생산 흐름 변경으로 실제 품질이 바뀌는 물리적 원인이 있다면 별도 인과 경로로 모델링한다. 실제 개입의 원인 라벨과 독립 기준기 결과로 검증하며, 단지 같은 시뮬레이터 내부에서 검사 파라미터를 조정하여 얻은 합격률로 승인하지 않는다. 근거: 안정성·bias 실험설계 https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; 보정 전후 온도 실험 https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; 적합성 판정 위험 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . 정책 시드와 장부 구조는 본 보고서의 제안이다.

## 7. 공통 물리 엔진/TAKT 구현 계약

제안 컴포넌트: PlanarVisionInspection. 공통 엔진이 시간, 좌표계, 상태 저장/복원, 단위를 관리하고, 프로세스 어댑터가 CAD의 검사 대상 면·끝점, 목표 치수와 장비 교정 버전을 연결한다.

| 레지스트리 | 필수 필드 |
|---|---|
| geometry | part_id, surface_id, P1/P2, plane, true_length_mm, measurand_definition |
| calibration | camera/lens_id, calibration_id, K,D,R,d, covariance, units, ROI, valid_z/angle/temp/time, artifact_id, reference_uncertainty, method/source_url |
| instrument_state | power, temperature/history, actual vs stored parameter state, drift_state, illumination, focus, resource_state, RNG |
| observation | timestamp_s, part_id, position/pose/height, raw endpoints_px, length_mm, u_mm, U_mm, coverage, quality_flag, calibration_id |
| intervention | label, action_type, start/end_s, downtime, before/after calibration_id, resource_id, affected_param, validation_ref |
| truth | independent_reference_id, certified_length_mm, u_ref_mm, coverage_factor, traceability_document, true_quality_label_or_ambiguous |
| verdict | training/test_manifest_hash, metric/units/denominator, acceptance_contract, pass/fail/inconclusive |

권장 실행 순서(설계 의사코드):
    
    advance_instrument_state(dt, power, temperature, disturbances)
    apply_events(calibration_or_maintenance, physical_and_estimated_states)
    if not available: queue_or_mark_uninspected()
    else if not supported(geometry, pose, condition, calibration): invalid()
    else:
        endpoints = project(true_geometry, actual_camera)
        noisy_endpoints = localize(endpoints, edge_bias, correlated_noise)
        estimate = inverse_project(noisy_endpoints, frozen_calibration)
        uncertainty = propagate(calibration_covariance, residuals, conditions)
        disposition = decision_rule(estimate, uncertainty, specification)
        emit_observation_and_resource_events()

유효성 플래그는 예측값이 그럴듯한지와 별개로 반환한다. 상태 복원에는 교정 버전, 열상태, 느린 편향, 난수 상태, 검사 대기열을 포함한다. 현장 독립 계수 미확보 시 모델의 검증 상태를 'equations verified / parameters not found / experimental validation pending'으로 표시한다. 투영과 불확도 구현의 근거: https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html ; https://doi.org/10.59161/JCGMGUM-6-2020 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

## 8. 조사 방법과 한계

일반 웹 검색에서 'machine vision dimensional measurement calibrated gauge block multiple image positions', 'traceable line scale optical measuring machine uncertainty', 'thermal drift camera calibration temperature', 'camera calibration homography distortion', 'NIST measurement process characterization', 'vision inspection CMM paired dataset' 등으로 검색했다. BIPM/NIST/NPL/ISO와 OpenCV의 기관 자료 및 학술 원문을 우선했다. Zhang 원문 PDF의 교정 그림과 식을 확인했고 NPL PDF 본문을 열람했으나 NPL 페이지 이미지 조회에는 실패했다. MDPI 일부 직접 열기에서 429, PMC 일부 직접 열기에서 브라우저 확인 화면, 일부 출판사에서 전문 제한이 발생하여, 해당 논문의 공개 검색 인덱스에서 반환된 원문 텍스트/표와 별도 접근 가능한 기관 페이지를 대조했다. 따라서 일부 논문은 모든 페이지와 부록을 직접 검토하지 못했다.

확립된 기하학 및 계측 정의는 코드에 적용할 수 있으나 실측 파라미터와 독립 검증의 승인 상태는 분리한다. 특히 완전한 다중 위치·높이·시각·온도·인증값의 짝자료, 정확한 위치별 에지 편향/공분산, 온도 드리프트 계수, 정비 소요·효과의 독립 자료는 not found. 보충 CSV의 접근 실패, 표의 오류 가능성, 실제 시험을 실행하지 않았다는 점을 판정 기록에 남긴다. 실제 장비 공차·운전범위·시뮬레이션 틱은 미제공이므로 본 보고서는 시험 예시와 모델 구조를 제안했으며, 임의 수치를 제품 운영 기본값으로 채택하지 않았다.

## 9. 권고사항–근거 URL 대응표(최종)

| ID | 권고 | 근거 원문 URL 및 검증 상태 |
|---|---|---|
| R01 | 제품 치수와 계기 관측/교정 상태 분리 | https://www.bipm.org/en/doi/10.59161/jcgm200-2012 ; https://doi.org/10.59161/JCGMGUM-6-2020 — 정의 확립, 구조 제안 |
| R02 | 독립 인증 기준기로 객체면 mm/px, 위치별 scale map 교정 | https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf ; https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility — 기관 관행 |
| R03 | pinhole + 평면 H + 5계수 Brown 계열 왜곡 | https://doi.org/10.1109/34.888718 ; https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html — 기하 확립 |
| R04 | standoff와 자세를 별도 실측하고 높이 보정 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7570703/ — 조건부 실험 |
| R05 | 텔레센트릭 아핀 분기, 실제 Z 민감도 확인 | https://doi.org/10.1016/j.precisioneng.2014.10.006 ; https://eprintspublications.npl.co.uk/2042/1/mgpg39.pdf — 범위 제한 |
| R06 | 에지 반복성, 위치·조명 편향, 두 끝점 공분산 식별 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ — 계측 실무 |
| R07 | 시간·온도 편향을 느린 상태로 분리, 히스테리시스 검증 | https://doi.org/10.3390/s18113685 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ — 실험 지지, 범용 계수 not found |
| R08 | GUM 공분산 전파 및 비선형 Monte Carlo | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty — 확립 |
| R09 | 검증 영역 밖 invalid, MPE와 불확도를 구분 | https://www.iso.org/standard/43904.html ; https://legacy-docs.opencv.org/4.x/d9/d0c/group__calib3d.html ; https://www.bipm.org/en/doi/10.59161/jcgm200-2012 — 표준 범위/구현 제안 |
| R10 | 게이지 블록 다중 자세 공개표로 분산의 규모 점검 | https://doi.org/10.3390/s23135994 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10346874/ — Table 1/2, raw 위치 not found |
| R11 | 5위치 실험의 원자료 이상을 보존, 명목값을 인증값으로 사용 금지 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9658888/ — Fig.6/Table 3 |
| R12 | CEM 교정 선척의 원문 표와 불확도 입수 우선 | https://doi.org/10.1016/j.precisioneng.2014.10.005 ; https://www.sciencedirect.com/science/article/pii/S0141635914001615 — 표 위치 확인, 수치 미확보 |
| R13 | 독립 CMM–카메라 부품별 짝자료로 검사 정책 검증 | https://www.mdpi.com/2076-3417/16/20/10161 ; https://www.mdpi.com/article/10.3390/app162010161/s1 — 보충 CSV 안내 확인, 직접 열람 실패 |
| R14 | 개입 전후 및 홀드아웃의 온도·위치·시간 이력 고정 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm — 실험설계 제안 |
| R15 | 결과 열람 전 공차·오차예산·위험·분모를 계약 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty — 판정 원칙, 실제 승인값 not found |
| R16 | 교정·정비의 자원점유와 관측 개선을 별개로 장부화 | https://www.mdpi.com/2076-3417/16/20/10161 ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm — 검사시간 실증/상태 모델 제안, 정비 계수 not found |
| R17 | 파라미터 출처·교정 버전·참조 불확도·상태를 저장, 검증 등급 분리 | https://doi.org/10.59161/JCGMGUM-6-2020 ; https://www.bipm.org/en/doi/10.59161/jcgm200-2012 — 계측 원칙과 엔진 설계 제안 |
