---
id: T102-webgpt-critic
question_id: T102
domain: quality-metrology-maintenance
source: webgpt-critic
title: 영상 치수 검사의 배율·왜곡 보정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DIMENSION_VISION_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T102 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T102 비판적 연구 보고서 — 평면 길이 카메라 검사의 교정이 맞았다는 증거는 무엇인가

조사일: 2026-11-29. 일반 채팅 웹 검색, Deep Research 미사용.

## 0. 검토 범위 및 결론

기존 일반 조사 `research-loop/results/T102/webgpt.md`를 master에서 읽었다(조회 blob SHA 6eb48a20dde71647031294924ae2195786f99bc9). 기존 보고서의 핀홀/평면 호모그래피, Brown 왜곡, 텔레센트릭 분기, GUM 불확도, 열 드리프트, 독립 기준 측정의 설명은 반복하지 않는다. 그 모델이 실패하는 조건, 반례 및 검증 계약의 반증 능력을 조사한다. 기존 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T102/webgpt.md .

**판정: 조건부 채택.** 카메라 검사에 대한 축약 관측 모델은 유용하지만, 평균 재투영 오차, 반복 측정 표준편차, 제품 합격률의 개선을 각각 실제 치수 정확도·계기 건전성·제품 품질 개선으로 간주해서는 안 된다. 특히 교정판 형상 오차, 미모델링 시야 왜곡, 픽셀 위상에 따른 에지 편향, 조명과 에지 극성, 열이력, 검사 선택편향은 서로 다른 실패 경로이다.

| 반증 질문 | 문헌에서 확인한 반대 증거 | TAKT에 대한 판정 |
|---|---|---|
| 교정 RMS가 작으면 길이도 정확한가? | 틀린 교정판과 제한된 모델의 구조적 오류; 정밀판에서 복잡한 재교정의 추가 이득이 작았던 비교 | 재투영 RMS는 교정 적합 지표로만 사용 |
| 서브픽셀 검출은 무편향인가? | 포물선 보간에서 픽셀 위상에 따른 반복적 편향 | 고정 피처 반복 SD로 정확도 보증 금지 |
| 밝을수록 정확한가? | 내경/외경에서 조명 편향 부호가 반대, 원형도는 변화가 작음 | 조명 레버는 measurand별로 구분 |
| 온도 보정은 항상 재현되는가? | 가열·냉각 경로와 자세 의존, 장치 개조 전 보정 곤란 | 열상태 모델은 선택적, 미확인 구간 무효 |
| 교정을 더 자주 하면 좋은가? | 고정 보편 주기 없음, 관리도 안정성도 교정 오류를 보장하지 못함 | 정비 효과·점유·재검을 모두 비교 |
| 공개 표를 가져오면 독립 검증인가? | 공개 요약·상대 편차·좌표 데이터와 SI 추적 가능한 길이의 짝자료는 서로 다름 | 데이터 등급 분리; 미확보는 보류 |

근거: Strobl & Hirzinger https://elib.dlr.de/71888/1/strobl_2011iccv.pdf ; Schöps et al. https://openaccess.thecvf.com/content_CVPR_2020/html/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.html ; Mikulastik et al. https://www.tnt.uni-hannover.de/papers/data/487/2006MikHoeUrf.pdf ; Harmatys et al. https://doi.org/10.3390/s21072509 ; Adamczyk et al. https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; NIST https://www.nist.gov/calibrations/recommended-calibration-interval .

### 0.1 가정과 증거 등급

- 대상은 단일 카메라의 평면상 두 에지 간 길이 또는 직경. 제품은 검사 시 순간적으로 정지한 것으로 가정하되 이동/노출의 영향은 유효성 조건으로 둔다. 반도체 회절한계 CD, 투명막, 고도차가 큰 3D 에지는 이 축약 모델의 외부이다.
- 길이 mm(표의 편차는 μm 또는 px), 시간 s, 각도 rad, 온도차 K, 객체면 스케일 mm/px. 공정 틱 크기, 카메라·렌즈·제품 공차·실제 정비 소요는 미제공. 물류판의 틱을 적용하지 않는다.
- [확립] 수학적 귀결 또는 계량 표준 원칙. [관행] 권위 기관의 측정·관리 지침. [실험/조건부] 해당 논문에 한정된 결과. [논쟁/미확정] 다른 장치로 일반화 불가 또는 자료 부족. [제안] TAKT에 대한 반증 시험/설계이며 실험 결과가 아님.
- 여기서 반대 증거는 무효화 조건·부정적 비교·재현성 제한을 포함한다. 출판된 정식 철회, 모든 표준 방법의 실패율, 동일 설비에서 제3자가 수행한 다기관 재현성 실패율: not found. 개별 연구의 저자 주장과 독립 복제의 차이를 유지한다.
- 기존 보고서와 중복되지 않는 원자료 우선. 기존 문헌은 해당 반증에 필요한 경우만 재사용. 검색 인덱스의 본문 발췌와 직접 열람한 PDF/HTML의 구분을 마지막에 명시한다.

## 1. (a) 공정 경계: 우리가 길이를 잰 것이 맞는가?

### 1.1 계측 정의와 독립성의 실패

[확립·유도] 실제 평면 길이 L, 영상 길이 n, 배율 m을 가정하면 n=mL이다. 영상만으로는 L과 m의 곱밖에 알 수 없다. 예를 들어 L'=aL, m'=m/a는 임의 양의 a에서 같은 n을 만든다. 기하 교정의 잔차가 0이라도 기준 길이의 공통 스케일 오차는 외부 길이 표준 없이 식별할 수 없다. 평면 기준판을 추정하는 경우에도 절대 길이를 부여할 독립 기준이 필요하다. 근거: Strobl & Hirzinger, ICCV Workshops 2011, §2–3, §5, https://elib.dlr.de/71888/1/strobl_2011iccv.pdf ; 계량학 추적성 정의 JCGM 200:2012, https://www.bipm.org/en/doi/10.59161/jcgm200-2012 .

따라서 제품의 외곽, 모따기 경계, 광학 임계 밝기선 중 어떤 것을 측정하는지 먼저 고정한다. 실제 정의가 다른 두 기기를 비교하여 차이를 모두 카메라의 무작위 오차로 돌리면 모델이 잘못된다. NIST Silver, Attota, Bishop, Jun, Marx, Davidson, Larrabee (2004), High-Resolution Optical Overlay Metrology는 광학적 인접 효과 및 선폭에 대한 물리 에지 모델의 필요성을 설명한다. 이는 광학 나노계측 자체가 불가능하다는 주장이 아니라 단순 밝기 임계값 모델의 적용 한계이다. https://www.nist.gov/publications/high-resolution-optical-overlay-metrology .

[제안] 공정 경계에는 검사로 관측되는 부분뿐 아니라 관측되지 않는 부분도 포함한다. 부품 진실 생성 → 검사 대상 선정 → 셋업/노출 → 에지 알고리즘 → 저장된 교정으로 역변환 → 관측값/판정/보류 → 출하 또는 재검. 병렬로 독립 참조 측정과 개입 기록을 유지한다. 카메라 검사만 바꾼 경우 물리적 생산 품질 방정식은 변경하지 않는다. 재작업/생산 중단 등 실제 품질을 바꾸는 경로가 있으면 별도 사건으로 연결한다.

| 항목 | 잘못 측정하는 방법 | 반증 가능한 독립 측정 방법 |
|---|---|---|
| 객체면 스케일 s (mm/px) | nominal pitch 또는 CAD 길이를 인증값처럼 사용; sensor pitch와 객체면 스케일 혼동 | 인증된 두 길이 이상과 방향·위치를 바꾸고 기준기 불확도·좌표 보존 |
| standoff Z (mm) | 하우징과 물체 거리만 재서 유효 투영 깊이로 단정 | 독립 Z 스테이지/거리계, 실제 기준면과 유효 중심 차이 확인, 고정 길이의 Z 스윕 |
| 왜곡 d(u,v) (px) | 이미지 중심 잔차 또는 평균 RMS로 시야 전체 대표 | 동일 피처를 독립 XY 스테이지로 전 시야 이동; 훈련과 다른 격자/길이/방향으로 검증 |
| 에지 위치 q (px) | 반복 촬영 SD를 총 정확도라고 해석 | 인증 이동으로 1 px 미만 위상·에지 극성·초점·대비를 변화, 끝점별 편향과 분산 확인 |
| 열상태 | 환경 온도 하나 또는 촬영 횟수만 기록 | 내부 온도, 렌즈/환경 온도, 전원·촬영률·자세·가열/냉각 이력, 시간 동기화 |
| 제품과 기준기 | 검사 결과로 참 불량 라벨 생성 | 측정 정의가 일치하는 독립 기준, 기준기 U 및 k, 애매한 라벨·미검사까지 포함 |
| 정비 효과 | 정비 직후 합격률이 올라가면 성공 | as-found/as-left 독립 기준기, 대조 세션, 실제 점유 및 미완료 큐 기록 |

실험 근거: https://elib.dlr.de/71888/1/strobl_2011iccv.pdf ; https://www.tnt.uni-hannover.de/papers/data/487/2006MikHoeUrf.pdf ; https://doi.org/10.3390/s21072509 ; https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility ; https://doi.org/10.2197/ipsjtcva.1.12 ; https://www.nist.gov/calibrations/recommended-calibration-interval . 표의 측정 계약은 제안이다.

## 2. (b) 표준 방법의 숨은 가정과 지배식

### 2.1 원근과 교정 스케일: 영상만으로 원인 분리 불가

[확립·유도] 정면 핀홀에서 n=f_x L/Z. n,f_x는 px, L,Z는 mm. 교정 당시 f_0,Z_0로 s_0=Z_0/f_0 (mm/px)를 보관했다면

$$
Y=s_0n=L\frac{f_x}{f_0}\frac{Z_0}{Z}.
$$

Z>0. 측정한 길이 Y의 미분형 상대오차는

$$
\delta Y/Y \simeq \delta L/L+\delta f_x/f_x-\delta Z/Z
$$

이다(작은 상대 변화의 1차 근사). 세 항 모두 무차원. 제품 길이 변화·초점 변화·높이 변화는 다른 신호가 없으면 식별 불가. 기하 출처: Zhang (2000), IEEE TPAMI 22(11), https://doi.org/10.1109/34.888718 ; Strobl, Sepp, Hirzinger (2009), IROS, On the Issue of Camera Calibration with Narrow Angular Field of View, https://elib.dlr.de/62660/1/Strobl-Iros09_calib.pdf (공개 초록/발췌). 후자는 좁은 각 시야에서 원근 정보가 약해 표준 perspective calibration의 정확도가 낮아질 수 있음을 지적한다. 다중 평면 자세를 확보할 수 없는 장비라면 해당 검사면 전용 2D 매핑을 검증하거나 별도 자세 기준을 제공해야 한다.

[제안·계산 반례] Z0=200 mm, f0=1000 px, L=20 mm. 영상 길이 n=100 px. 제품 길이가 20.2 mm가 되었으나 Z도 202 mm로 변하면 n은 그대로 100 px이다. 초점 f를 고정한 경우이다. 따라서 실제 200 μm의 변화가 관측에서 완전히 사라질 수 있다. 반대로 제품이 일정한 채 Z만 증가하면 제품이 줄어든 것처럼 관측된다. 이는 문헌의 계수값이 아니라 위 수식의 단위 시험이다.

[확립·유도] 이상적인 직교 투영에서도 기울어진 평면의 길이 L을 무조건 평면 길이로 읽으면 안 된다. 광축에 수직한 평면으로부터 각 θ(rad)만큼 회전된 선분의 투영은 L cosθ이고, 편향은 L(cosθ-1). 20 mm, 5°이면 약 -76.1 μm(가상 예시). 따라서 텔레센트릭을 쓴다는 사실만으로 자세 민감도가 0이 되지 않는다. 아핀 모델의 근거: Caja, Gómez, Maresca (2015), Precision Engineering 40, https://doi.org/10.1016/j.precisioneng.2014.10.006 .

### 2.2 낮은 재투영 RMS의 의미와 무의미

[확립·유도] 교정 훈련 점 i=1,…,N의 관측 m_i 및 예측 F(P_i;θ_hat)가 모두 px의 2차원 벡터일 때

$$
R_{\rm reproj}=\sqrt{\frac{1}{N}\sum_{i=1}^N\|m_i-F(P_i;\widehat\theta)\|^2}
$$

(px; N은 점 수이며 축 성분 수 2N이 아님). P_i는 객체 좌표 mm. 다른 프로그램의 RMS가 좌표 성분 기준인지 점 기준인지 확인한다. 이 식은 훈련 타깃의 영상 좌표 적합도일 뿐, 실제 길이 오차의 보장 상한이 아니다.

[실험/조건부] Hagemann, Knorr, Janssen, Stiller (2022), International Journal of Computer Vision 130, 17–32, Inferring Bias and Uncertainty in Camera Calibration은 교정의 모델 편향과 파라미터 산포를 구별하고, 비이상 조건의 재표집 불확도 평가를 제안한다. 출판사 공개 초록·주석에서 확인했으며 전체 arXiv PDF가 크기 제한으로 열리지 않았다. 해당 논문의 편향 검정 공식, 모든 실험 수치의 독립 검산은 not found. https://doi.org/10.1007/s11263-021-01528-x ; https://arxiv.org/abs/2107.13484 .

[제안] 검증 표준의 공간 그룹 g에서 잔차 r_i=m_i-F(P_i;θ_hat)라면, 그룹별 평균 b_g=Σ_{i∈g}r_i/n_g, 반복 분산 s_g²=Σ||r_i-b_g||²/(n_g-1). b_g는 px 벡터, s_g²는 px²(2축 합산), n_g≥2. 공분산을 보존하며 맵으로 출력한다. 각 조건에 충분한 반복이 있을 때 평균 편향과 산포가 구분된다. 한 지점의 평균이 0이라도 공간 전체가 무편향이라는 결론은 성립하지 않는다. 원 논문의 bias ratio를 위 지표와 동일하다고 주장하지 않는다.

교정 파라미터 Jacobian J의 열이 선형 종속이면 JᵀWJ의 역행렬 기반 공분산이 안정적으로 정해지지 않는다. W는 관측 잔차 역공분산, J는 px 단위 잔차의 θ에 대한 미분. [제안] 파라미터를 사전 스케일링하고 rank·조건수·상관을 검사한다. 교정판 형태 오류나 시간 상관을 무시한 공분산은 모델 오차를 설명하지 못한다. Hagemann 위 연구와 Strobl & Hirzinger 근거: https://doi.org/10.1007/s11263-021-01528-x ; https://elib.dlr.de/71888/1/strobl_2011iccv.pdf .

### 2.3 고차 왜곡을 더 넣는다고 반드시 좋아지지는 않는다

[실험/조건부] Thomas Schöps, Viktor Larsson, Marc Pollefeys, Torsten Sattler (2020), IEEE/CVF CVPR, 2535–2544, Why Having 10,000 Parameters in Your Camera Model Is Better Than Twelve. Fig.1의 휴대폰 렌즈에서 제한적 파라미터 모델에 남은 공간 잔차 패턴이 일반화 모델에서 줄어든다. 연구의 검증은 스테레오 깊이·자세로 수행되므로 산업 평면 치수에 대한 추적성 있는 직접 시험과 동일하지 않다. 코드가 공개되어 있다. https://openaccess.thecvf.com/content_CVPR_2020/papers/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.pdf ; https://github.com/puzzlepaint/camera_calibration .

[제안] 평면 고정 설비에서는 복잡한 3D 일반화 광선 모델 대신, 기존 물리 모델 G_c의 검증 잔차를 mm 단위 벡터장 d_c(u,v)로 저장하는 방식을 대안으로 시험한다. 끝점별 길이 보정:

$$
\widehat{\mathbf P}_i=G_c(\mathbf m_i)+\mathbf d_c(\mathbf m_i),
\qquad
Y=\|\widehat{\mathbf P}_2-\widehat{\mathbf P}_1\|.
$$

G_c는 저장된 역투영, m_i는 px, d_c와 P_hat은 mm의 2D 벡터. 잔차 벡터장은 독립 기준으로 P_ref-G_c(m) 방향으로 정의한다. 전방 왜곡과 같은 항을 중복 적용하지 않는다. 한 점의 보정량을 전체 길이 보정량으로 간주하지 않는다. 공간적으로 동일한 보정은 길이 차에서 상쇄된다. 성긴 위치로 고차 보정 모델을 적합한 후 미측정 ROI를 자신 있게 외삽하는 것은 금지한다. 평면·높이가 바뀌면 벡터장을 다시 검증한다. 일반화 모델의 실험 동기: 위 Schöps 원문.

[반대 조건] 이미 작은 독립 길이오차와 충분한 안정성이 확인된 ROI에 고차 모델을 추가할 필요는 없다. 복잡한 모델의 운전영역 밖 성능과 TAKT에 대한 최적 자유도 수: not found. M0(스칼라), M1(호모그래피/Brown), M2(국소 residual map)를 동일한 미사용 위치에서 비교해 최소 합격 모델을 택한다. 가장 작은 훈련 RMS를 자동 승자로 지정하지 않는다.

### 2.4 교정 피처의 자체 편향: 원 마커와 에지

[확립·실험] 투영된 원의 영상 타원 중심은 기울기가 있는 경우 원의 실제 중심을 투영한 점과 일반적으로 같지 않다. 렌즈 왜곡이 추가되면 타원 적합의 위치 오차가 더 복잡해진다. Frank Liebold & Hans-Gerd Maas (2024), ISPRS Archives XLVIII-2/W7, 65–72, Eccentricity Correction Methods for Circular Targets in Perspective Projection, https://doi.org/10.5194/isprs-archives-XLVIII-2-W7-2024-65-2024 ; Xieliu Yang & Suping Fang (2014), Measurement Science and Technology 25, 025007, https://doi.org/10.1088/0957-0233/25/2/025007 . 공개 초록에서 보정 실험을 확인했다. 이심률 크기의 수치 원표 및 산업 평면 길이 적용 계수: not found.

[실험/조건부] Mikulastik, Höver, Urfalioglu (2006), SITIS, Error analysis of subpixel edge localisation, pp.531–541 부근. 포물선 보간의 피크 위치가 실제 영상 경사 프로파일의 피크와 일치하지 않는 조건을 이론과 CCD 영상으로 확인하였다. https://www.tnt.uni-hannover.de/papers/data/487/2006MikHoeUrf.pdf , §3–4, Fig.2–5.

[확립·유도] 최대 기울기 주변의 3개 표본 g_{-1},g_0,g_{+1} (밝기 단위/px 또는 동일한 정규화 단위)를 포물선으로 보간한다면 국소 피크는

$$
\widehat q=q_0+\frac{g_{-1}-g_{+1}}{2(g_{-1}-2g_0+g_{+1})}\ {\rm px}.
$$

q_0는 정수 픽셀 위치; 분모는 0이 아니고 국소 최대를 가져야 한다. true q와 픽셀 위상 φ=q-round(q) (px, -0.5≤φ<0.5)에 따라 b_e(φ)=E[q_hat-q|φ] (px)가 생긴다. 비대칭 에지와 포화 등은 단순 대칭 곡선 가정 자체를 깨뜨린다. 위 식은 3점 포물선 꼭짓점의 유도이고 편향 실험은 위 논문 §3–4에 대응한다.

[제안] 기존 에지 반복오차 ε에 주기적 성분을 별도 저장한다.

$$
b_e(\phi,q)=a(q)\sin(2\pi\phi/1{\rm px})+c(q)\cos(2\pi\phi/1{\rm px}),
$$

a,c는 px, q는 조명·에지 유형·초점 등 조건의 벡터. 이는 설명 가능한 최소 기저이지 논문에서 검증된 공통 회귀식이 아니다. 잔차가 비정현파이면 위상 bin 또는 물리적 에지 프로파일로 전환. 고정 에지 위치만 100번 찍어 a,c를 추정하지 않는다.

[추가 조건부 증거] Matthew J. Edwards, Michael P. Hayes, Richard D. Green (2020), IVCNZ, Experimental Validation of Bias in Checkerboard Corner Detection, https://doi.org/10.1109/IVCNZ51579.2020.9290652 . 공개 학회 프로그램의 연구 초록에서 실제 영상의 코너 검출 잡음이 픽셀 내부 위치에 따라 달라졌으나 렌즈 잔차 때문에 실제 영상에서 편향을 분리하지 못한 사실을 확인. 모의 영상의 편향을 실제 계측기로 보편화할 수 없다. https://ecs.wgtn.ac.nz/foswiki/pub/Events/IVCNZ2020/WebTopBar/IVCNZ_2020_Programme.pdf (검색 발췌, 전문 미확보). 이 자체가 시뮬레이션 진실과 실제 기준의 차이를 보여준다.

### 2.5 드리프트와 반복성의 분리: iid 모델의 반례

[확립·유도] 동일 기준기 j의 측정 Y_{jt}=L_ref,j + B_t + B_field,j + B_edge,jt + ε_jt. 각 B 및 ε는 mm. 동일 시각 동일 기준기를 반복하면 고정 B는 반복 SD에 나타나지 않는다. ε의 분산이 σ²이고 등간격 반복 오차의 자기상관 ρ_k가 존재한다고 가정하면

$$
\operatorname{Var}(\bar\epsilon_n)=\frac{\sigma^2}{n}\left[1+2\sum_{k=1}^{n-1}(1-k/n)\rho_k\right].
$$

n은 반복 횟수, ρ_k는 무차원 lag-k 자기상관. 독립일 때만 σ²/n. B_t가 동일한 불확도 성분이면 n으로 나누지 않는다. 두 끝점 길이 오차의 1차 근사 또한 s²(σ_1²+σ_2²-2Cov(e_1,e_2)) (mm²), s는 mm/px, e_i는 해당 길이 축 px 오차이다. 공통 병진이 상쇄되는 경우와 배율 편향처럼 길이에 남는 경우를 분리한다. 근거: NIST TN1297 불확도 전파, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; 측정 관리의 비상관 가정 https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm .

[관행] NIST Engineering Statistics Handbook §2.4.5.3은 드리프트가 긴 기간 동일한 속도·방향으로 계속될 것으로 전제하지 않고, 기준기를 일정 기간 측정해 그 크기와 형태를 확인하도록 안내한다. 단기 선형 드리프트는 측정 순서 설계로 상쇄할 수 있지만 모든 장치의 모든 드리프트에 해당하지 않는다. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm .

[조건부 제안] 온도 하나에 즉시 반응하는 모델이 미흡한 경우 상태 z_1,z_2 (K)를 각각 열적 저역통과 상태로 두고, z_{i,t+1}=T_eq,i+(z_{i,t}-T_eq,i) exp(-Δt/τ_i), τ_i>0(s), Δt(s). B_t=L(a_1 z_1+a_2 z_2)+b_t, a_i(K^-1), b_t(mm). 온도 의존성은 기준 온도에서 중심화한다. 한 상태만으로 홀드아웃을 통과하면 두 상태를 추가하지 않는다. 이 모델은 경로 의존성의 일부를 표현하지만 비가역 응력 완화/렌즈 교환을 재현한다고 보장하지 않는다. Handel (2009), IPSJ Transactions on Computer Vision and Applications 1, 12–20, https://doi.org/10.2197/ipsjtcva.1.12 의 이중 지수 열 드리프트와 기존 보고서가 사용한 Adamczyk et al. (2018) https://doi.org/10.3390/s18113685 의 히스테리시스가 동기이다. 실제 τ_i,a_i 및 개입 후 상태전이의 보편값: not found.

### 2.6 표준 문서에서 보장하지 않는 것

| 문헌 | 올바른 범위 / 흔한 과대해석 |
|---|---|
| JCGM 200:2012 VIM | 교정/정밀도/추적성 정의. 교정 성적서 존재만으로 모든 영상 위치의 길이 정확도를 보장하지 않는다. https://www.bipm.org/en/doi/10.59161/jcgm200-2012 |
| JCGM 100:2008, JCGM 101:2008 | 측정모델 불확도 전파 및 Monte Carlo. 누락된 입력 영향은 표본 수를 늘려도 자동 보완되지 않는다(모델에 대한 논리적 귀결). https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 |
| ISO 10360-7:2011 | 영상 프로빙 시스템을 장착한 Cartesian CMM 성능 시험의 범위. 범용 단안 카메라 인증과 동일하지 않음. 전문 조항·해당 장비 적합 판정: not found. https://www.iso.org/standard/43904.html |
| JCGM 106:2012 | 불확도를 포함한 적합성 결정 위험. 단일 guard band를 모든 생산 정책에 강제하지 않음. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| NIST Recommended Calibration Interval | 기관은 일반적인 고정 재교정 주기를 권고하지 않음. 요구 정확도, 안정성 및 환경 등에 따른 개별 결정. https://www.nist.gov/calibrations/recommended-calibration-interval |
| NIST Statistical Control §2.2.1 | 측정 절차나 교정이 잘못되면 안정성 제어는 비교 가능성만 보장할 수 있음. https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm |

## 3. (c) 실제 실패 및 null 결과의 숫자: 사용 가능한 범위와 불가능한 전이

### 3.1 교정판 오차: 개선 폭이 큰 경우와 작은 경우

Strobl & Hirzinger (2011), More Accurate Pinhole Camera Calibration with Imperfect Planar Target, IEEE ICCV Workshops, 1068–1075, https://doi.org/10.1109/ICCVW.2011.6130369 ; 원문 https://elib.dlr.de/71888/1/strobl_2011iccv.pdf .

§4.1, Tables 3–4 및 Fig.4, §4.2 Fig.9, §4.3을 확인하였다. 고의로 구겨진 종이 교정판과 금속 정밀판을 비교하는 연구로, 정밀판을 쓴 정상적인 교정에 비해 종이판 사용이 실패를 크게 만드는 실증이다. 아래는 논문 수치의 발췌 및 해석이다.

| 조건 | 표준 교정 | 타깃 구조 동시 추정 | 위치 |
|---|---:|---:|---|
| 구겨진 종이, stereo 전체 RMS | 2.133 px | 0.113 px | Table 3 |
| 구겨진 종이, monocular RMS | 2.105 px | 0.069 px | Table 4 |
| 정밀 금속 타깃, 왼쪽 영상 RMS | 0.151 px | 0.063 px | Fig.5 |
| 독립 stereo, 약 220 mm 점쌍, 0.3–1 m 범위 | 종이 표준법 거리 변화 약 2 mm; 금속판 약 0.5 mm | 종이 구조 보정 후 금속판과 비슷 | §4.2 Fig.9 |

종이판 굴곡의 추정 범위는 약 6 mm(Fig.4). 금속판의 독립 거리 일관성에 대한 추가 개선은 작았다는 저자 논의가 핵심이다. 절대 길이의 인증을 목표로 한 실험은 아니며 두 점 간 실제 거리는 수작업 스케일의 한계가 있어 거리의 범위 내 일관성으로 평가했다. 단안 고정 평면 검사로 이 수치를 이식하거나 독립 길이 인증으로 승격시키면 안 된다. 이 자료에서 정밀판 조건의 효과가 통계적으로 0이라는 증명, CI, 개별 원자료: not found.

[제안] 정확한 기준판과 충분한 관측이 있는 상황에서는 추가 구조 최적화를 무조건 적용하지 않는다. 독립 판으로 절대 스케일을 검증한다. 모서리만 따로 찍은 데이터에서 분리된 파라미터가 나오는지, 비강체 판을 움직일 때 형상이 바뀌지 않는지도 검사한다. 실패 사례를 별도의 회귀시험 fixture로 둔다.

### 3.2 서브픽셀 및 조명: 평균 오차보다 구조가 중요하다

| 문헌 | 보고 수치/조건 | 의미와 전이 금지 |
|---|---|---|
| Mikulastik et al. (2006), SITIS §4 | 3점 포물선 보간의 편향 최대 약 0.025 px; 인용된 별도 잡음 연구의 PSNR 42 조건 SD 약 0.044 px; LCD 경계를 1000프레임 평균해 비교 | 한 알고리즘/신호 조건. 잡음 SD는 해당 논문의 직접 재측정값이 아님. 진실 에지 위치 역시 영상 선 적합이므로 추적성 있는 실제 길이가 아님. https://www.tnt.uni-hannover.de/papers/data/487/2006MikHoeUrf.pdf |
| Edwards et al. (2020), IVCNZ 초록 | 실제 코너 잡음 약 0.0072–0.013 px, 모의 최대 편향 0.043 px; 실제 편향 분리 실패 | 코너 위치 통계이지 제품 길이 에지 계수 아님. https://ecs.wgtn.ac.nz/foswiki/pub/Events/IVCNZ2020/WebTopBar/IVCNZ_2020_Programme.pdf ; https://doi.org/10.1109/IVCNZ51579.2020.9290652 |
| Wiktor Harmatys, Adam Gąska, Piotr Gąska, Maciej Gruza, Jerzy A. Sładek (2021), Sensors 21(7), 2509 | Zeiss O' Inspect 442 최대 확대, 내경 5.5 mm 및 외경 피처 0.254 mm, L50 초과 조명에서 내경과 외경 편향 반대 방향; 원형도 효과 미미 | 해당 소프트웨어/백라이트 조건이며 L50은 공통 lux 임계값이 아님. https://doi.org/10.3390/s21072509 |

Harmatys 등 논문 §4 Eq.(8)–(9)에서 저자가 보고한 내경 편차 근사식을 변수명 r로 정리한다.

$$
r=\frac{I-I_{\rm smax}}{I_{\rm max}-I_{\rm smax}},
\quad
\Delta d(r)=10^{-5}[-163.170r^3+128.205r^2+501.398r-8.881]\ {\rm mm}.
$$

I는 해당 장비 조명 설정량, I_smax=L50, I_max=L100, r∈(0,1] 무차원. 계수는 10^-5 mm 단위로 기록된 다항식 계수. Δd는 L15–L50의 안정 구간 평균 대비 직경 변화량이다. 논문의 최대 적합 잔차 0.00013 mm는 별도 장치에서의 예측 오차가 아니다. r=1을 대입하면 +0.00457552 mm(약 +4.576 μm)로 계산된다. 저자 적합식을 독립 검사로 평가한 결과가 아니라 단위 테스트에 적합한 계산이다. L50보다 낮은 범위에 이 다항식을 외삽하지 않는다. 원문 https://www.mdpi.com/1424-8220/21/7/2509 ; https://doi.org/10.3390/s21072509 .

[반대 방향 조건] 조명 개선이 원형도에는 거의 영향을 주지 않으면서 크기에는 편향을 줄 수 있다. 실제 조명을 제어했을 때 동일 피처에서 반대 부호가 나타났으므로 단일 조명–치수 계수는 부적절하다. 단순 회귀의 높은 R²를 근거로 외경/내경·다른 렌즈·다른 영상 방향에 복사하지 않는다. 운영용 공통 조명 임계값 및 교정 계수의 범위: not found.

### 3.3 예열 보정과 재현성 문제

Holger Handel (2009), IPSJ TCVA, 1, 12–20, Analyzing the Influences of Camera Warm-Up Effects on Image Acquisition, https://www.jstage.jst.go.jp/article/ipsjtcva/1/0/1_0_12/_article . 전원 시작 시 수십분의 몇 픽셀 규모의 이동이 발생하고 열평형에서 멈추는 실험, 장치마다 다른 특징과 이중 지수 설명을 보고하였다. 상세 카메라별 τ, 계수 표: not found(공개 초록 확인).

기존 문헌인 Adamczyk, Liberadzki, Sitnik (2018), Sensors 18(11), 3685, §3.2를 반증 관점에서 다시 확인했다. 온도 상승 및 하강 시 좌표가 같은 경로로 되돌아오지 않고 반복 실험에서 히스테리시스가 예측되지 않았으며 다른 카메라에서도 재현성 문제가 있었다. 개조한 시스템에서야 개선이 나타났다. 이는 원래 카메라를 그대로 두고 단일 온도 보정식만 적합하는 방법의 구체적 실패 근거이다. https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ . 단, 저자가 확인한 좌표 이동은 길이 편향으로 직접 전환할 수 없다. 동일 방향으로 두 에지가 이동하면 상쇄될 수 있기 때문이다.

[논쟁/조건부] Improvement of photogrammetric accuracy by modeling and correcting the thermal effect on camera calibration, ISPRS Journal of Photogrammetry and Remote Sensing 148 (2019), 142–155, https://doi.org/10.1016/j.isprsjprs.2018.12.012 . 공개 본문 일부에서 센서 온도 기반의 배율·회전·병진 보정이 유효한 사례를 확인했으나, 저자와 전체 원표 수치: not found(이 조사에서 원문 메타데이터 완전 확인 못함). 많은 열 파라미터를 영상별로 추정하면 상관 및 과잉 파라미터 문제가 있다는 논의와, 열 효과가 결정론적으로 재현되는 때 보정 가능하다는 조건을 참고한다. 고정 산업 카메라의 보편 모델이라는 주장은 하지 않는다.

### 3.4 운전영역의 실패 판정

| 원인 | 유효성 계약의 반증 항목 | 보편 한계값 여부 |
|---|---|---|
| 기준판 변형/스케일 오차 | 별개 인증 판의 길이·방향·위치에서 실패 | 최대 허용 판 휨: not found |
| 좁은 시야와 거의 평행한 교정 영상 | 파라미터 rank 부족, 새 높이에서 결과 이탈 | 공통 최소 FOV 각: not found |
| 고차 왜곡 또는 영상 ROI 변화 | 홀드아웃 residual field의 방향성/크기 및 역함수 Jacobian | 공통 k_i 범위: not found |
| 초점/반사/에지 극성/위상 | 고정 표준을 이동·조명 변화 시 오차 부호 또는 산포 변경 | 공통 edge bias/blur cutoff: not found |
| 열상태/재가동/자세 | 같은 온도에서 상승/하강 길이 잔차가 다름 | 공통 τ_T, K^-1 drift, 허용 시간: not found |
| 작업 중 재교정/부품 교체 | 버전 전환 뒤 새 기준 시험 미통과, 가용 시간 손실 | 공통 정비 시간/효과: not found |

출처: https://elib.dlr.de/71888/1/strobl_2011iccv.pdf ; https://elib.dlr.de/62660/1/Strobl-Iros09_calib.pdf ; https://openaccess.thecvf.com/content_CVPR_2020/papers/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.pdf ; https://doi.org/10.3390/s21072509 ; https://www.tnt.uni-hannover.de/papers/data/487/2006MikHoeUrf.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; https://www.nist.gov/calibrations/recommended-calibration-interval .

[제안] 실제 운전 지원영역은 Z, 위치, 방향, 온도/열이력, 조명, 렌즈/소프트웨어 버전의 조합으로 기록한다. 독립 실험이 없는 조합을 각 변수의 단순 min/max 사각형 안이라는 이유만으로 valid로 처리하지 않는다. 안전한 국소 보간 영역, 경계 검증, 실패 조건을 별개 저장한다.

## 4. (d) 공개 데이터의 적격성 감사: 원표는 곧 추적성이 아니다

기존 보고서의 Li 2022 다섯 위치 표, Nogueira 2023 게이지 블록 표, Caja 2015 CEM 선척, Oviedo-Montaño 2026 보충자료는 재서술하지 않는다. 새 자료에서 위치 및 조건, 독립 기준, 불확도, 원자료 접근성의 교집합을 확인한다.

### 4.1 새로운 다중 위치/개입 자료: 조명 실험

Harmatys et al. (2021), Sensors 21(7) 2509, §2, Fig.2, §3 Fig.4–11, Table 1, §4 Eq.8–9.
https://doi.org/10.3390/s21072509 ; https://www.mdpi.com/1424-8220/21/7/2509 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8038391/ .

구멍판의 기계 좌표상 80×80 mm 영역, 명목 간격 20 mm, 직경 5.5 mm 및 유리판 피처를 사용하였다. 여러 조명에서 원 중심·직경과 에지점 반복 타원을 평가했다. Fig.4–7에는 표준불확도 오차막대가 있으며 Table 1은 각 조명에서 측정점의 평균 위치와 타원 반축 a,b(mm), 면적 S(mm²)를 나타낸다. 타원은 독립 참값에 대한 편향의 신뢰구간과 동일하지 않다.

Table 1을 이용해 같은 측정점에서 L100−L50의 X좌표 변화 및 a 반축을 비교한 계산 예:

| 측정점 | ΔX (μm, 계산) | a_L50 (μm) | a_L100 (μm) |
|---|---:|---:|---:|
| circle 254, point 0 | -0.45 | 1.25 | 1.26 |
| circle 1, point 0 | +1.67 | 0.79 | 0.78 |
| circle 13, point 0 | +1.60 | 0.80 | 0.89 |
| circle 25, point 0 | +2.49 | 0.63 | 0.67 |

출처: 위 논문의 공개 Table 1. ΔX=(X_L100−X_L50)×1000, a는 mm에서 μm로 변환. 동일 반복 타원 규모에도 평균이 움직일 수 있다는 보조 근거다. 외부 측정기로 인증된 각 피처의 참 좌표 및 인증서 불확도, 점의 영상 픽셀 좌표, 프레임별 시계열: not found. 위 X는 판/기계 좌표이며 동일 표준을 단일 카메라 영상의 여러 위치에 옮긴 좌표로 간주하지 않는다. Data Availability Statement에 따르면 전체 자료는 저자 요청 방식이다. 공개 원표만으로는 완전한 독립 검증 부적격.

### 4.2 NIST MEMS 비교: 서로 다른 방법의 표준불확도

J. C. Marshall (2001), NISTIR 6779, MEMS Length and Strain Measurements Using an Optical Interferometer, §2.5, Tables 2–3, pp.19–21; Appendix A.4 pp.48–49. 공개 원문: https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir6779.pdf .

첫 ASTM MEMS residual stress round robin에서 NIST가 비교한 동일 구조의 다섯 평면 길이/변위에 대해 보고한 결합 표준불확도 u_c를 비교한다.

| 대략적 측정 치수 (μm) | 간섭계 u_c (μm) | 광학현미경 u_c (μm) |
|---:|---:|---:|
| 1100 | 2.0 | 4.0 |
| 700 | 1.7 | 2.0 |
| 200 | 0.53 | 0.6 |
| 40 | 0.15 | 0.20 |
| <1 | 0.07 | 0.12 |

이는 2001년 보고서의 Type B 분석 및 Gaussian 가정에 따른 수치이며 최신 카메라의 정확도 일반 범위가 아니다. 동일 대상의 다른 측정법이 있어도 불확도 값 자체를 관측값 차이로 해석할 수 없다. Appendix A.4는 반사 격자 자를 시야 내 이동하여 대표 데이터와 위치별 보정표를 생성하는 절차를 설명한다. 실제 인증 길이/원 프레임의 각 이미지 위치를 결합한 숫자표와 두 측정법의 공분산: not found. Tables 2–3은 불확도 비교용이지 카메라 홀드아웃용 paired raw table이 아니다. PDF 본문 텍스트 확인, 페이지 스크린샷 조회 실패.

### 4.3 교정 실패의 독립 검증이지만 절대 추적성은 없는 자료

Strobl & Hirzinger (2011) Fig.9의 표준법/구조 보정법과 금속판/종이판에 대한 stereo distance-vs-range 곡선은 훈련 교정과 별도의 시험이라는 장점이 있다. 그러나 독립적으로 인증된 220 mm 실제 길이를 제시하지 않고 거리 일관성을 측정한다. 원 프레임 위치, 인증값, 기준 불확도: not found. 원문 p.1075 Fig.9: https://elib.dlr.de/71888/1/strobl_2011iccv.pdf . 절대 정확도 대신 상대 거리 민감도를 반증하는 보조 자료로 저장한다.

Schöps et al. CVPR 2020 Fig.1은 시야 잔차의 구조를 구별할 수 있는 공개 그림이다. 일반화 광선 모델 소프트웨어도 공개되지만, 공장 대상의 SI 추적 가능한 평면 길이 데이터인 것은 아니다. 원문 p.2535: https://openaccess.thecvf.com/content_CVPR_2020/papers/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.pdf . 해당 저장소의 원자료를 다운로드하여 인증값·불확도·행을 검산한 결과: not found.

### 4.4 국가 계량기관의 신규 입수 후보

Ulf Griesmann (2026), Optical Measurement of Radiometric Aperture Areas, NIST SP 250-102, https://doi.org/10.6028/NIST.SP.250-102 ; 기관 페이지 https://www.nist.gov/publications/optical-measurement-radiometric-aperture-areas . SI 길이 단위 추적 XY 간섭계 스테이지와 광학현미경으로 에지 좌표 및 면적을 측정하는 절차와 불확도 성분을 다루는 보고서. NIST 시설의 시야별 fiducial 이동 절차와 직접 연결되는 입수 후보로 가치가 있다. https://www.nist.gov/laboratories/tools-instruments/optical-aperture-area-and-coordinate-measurement-facility .

PDF 직접 조회 캐시 실패(https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=961177). 보고서의 구체적 figure/table 위치, 위치별 인증 길이 및 수치, 원자료 링크: not found. 면적 검증을 평면 두 점 길이의 검증으로 자동 전환하지 않는다.

### 4.5 데이터 채택 등급

| 신규 자료 | 접근 수준 | 독립 기준/불확도 | 다중 위치의 정의 | 사용 |
|---|---|---|---|---|
| Harmatys 2021 Table 1, Fig.4–11 | 공개 표/그림 설명 | 반복 타원/표준불확도, 인증 좌표 not found | 기계/판 좌표와 조명 조건 | 개입 방향·편향 반증 |
| Marshall 2001 Table 2–3, A.4 | 공개 PDF 텍스트 | 방법별 Type B u_c, 길이 인증 짝표 not found | 시야 이동 절차, 실제 위치별 원표 not found | 불확도 비교 및 시험 설계 |
| Strobl 2011 Fig.9 | 공개 PDF 그림 | 독립 거리 일관성, 절대 인증값 not found | 거리 Z 변화 | 교정 타깃 실패 재현 목표 |
| Mikulastik 2006 Fig.2–5 | 공개 PDF 텍스트 | 영상 적합 선, 인증 이동량 not found | slanted edge의 픽셀 위상 | 에지 편향 기전 |
| Griesmann 2026 SP250-102 | 기관 초록 | SI 추적 원리, 본문 수치 not found | 광학 위치 측정, 원표 not found | 기준기 절차 입수 후보 |

**요구조건 전체를 충족하는 신규 공개 자료(추적 가능한 기준 길이·불확도 + 동일 대상의 여러 이미지 위치 + 원시 짝표 + 시간/개입 이력): not found.** 부분 자료의 표/그림을 확보했으나 이를 전체 물리 모델의 실험 승인으로 간주하지 않는다. 추적성은 결과의 문서화된 교정 연쇄의 속성이며 단순히 NIST 또는 CMM이라는 장비명으로 성립하는 것이 아니다. https://www.bipm.org/en/doi/10.59161/jcgm200-2012 .

## 5. (e) 홀드아웃 검증: 성공을 확인하기보다 틀렸음을 발견할 수 있게

### 5.1 공개 실패 자료로 제한적 재현

V0: 수식 기반 단위 시험(실험 검증 아님). §2.1에서 제안한 f0,Z0,L의 동시 변경으로 카메라 길이가 동일함을 확인한다. 두 끝점의 공통 이동은 길이 오차를 만들지 않고, 차등 이동은 만들어야 한다. 다음으로 조명 함수의 r=1 입력에서 Δd=4.57552 μm(수식 반올림)를 재현한다. Eq.(8)–(9) 재현은 논문 적합식 계산 확인일 뿐 그 논문을 재검증한 것은 아니다. https://doi.org/10.3390/s21072509 .

V1: 공개 상대검증 후보인 Strobl 2011 Fig.9. 독립 교정판에 의한 훈련 후 실제 동일 점쌍 거리(약 220 mm), 거리 입력 0.3–1 m, 종이/금속 기준 및 보정 방법 라벨을 갖춘 모사 시험. 예측량은 Z에 따른 거리 변화(절대 편향이 아니라 상대 범위 mm)와 stereo triangulation ray gap(mm). 공개 그림의 값은 이미 알려졌으므로 결과를 보지 않은 진정한 홀드아웃이 아니다. 원 카메라 영상, 정확한 자세/시각 입력, 파라미터 및 실제 참조 불확도 전체: not found. 따라서 재현 가능성 후보로만 등록하고 임의 픽셀·자세 이력을 만들어 실제 재현이라고 표시하지 않는다. 출처 https://elib.dlr.de/71888/1/strobl_2011iccv.pdf .

V2: 아래의 신규 실측을 해야 비로소 시뮬레이터를 평가할 수 있다.

### 5.2 제안: 부정적 제어 및 장비 개입을 포함한 사전등록 V2

가상 프로토콜(실제 수치·안전 범위는 장비별로 사전에 수정): 실제 TAKT 장비에 대한 실험을 실행하지 않았다. 훈련과 홀드아웃 세션은 각각 별도 날짜·별도 기준기 ID·다른 위치 및 온도 순서로 분리한다. 광학 검사 정책에는 기준값이 보이지 않는다. 실험 관리자가 reference 자료를 보관하다가 예측 해시 등록 후 합친다.

| 입력 이력 | 검증 단계(예시 설계값; 문헌 운영값 아님) |
|---|---|
| 기준기 | 서로 다른 인증 10/20/30 mm 표준 중 훈련 10/30, 테스트 20; 인증값·기준온도·U·k·상관 기록; 현장 규격상 안전한 길이로 변경 |
| 공간 | 훈련에서 사용하지 않은 중간 위치와 ROI 경계, 방향 0/45/90°, 독립 XY 위치 및 subpixel phase 변화 |
| 높이 | 검증 범위에서 Z0→Z0+0.5→Z0−0.5→Z0 mm; 실제 Z 입력 기록. 고정 기준 길이로 기하 민감도 반증 |
| 온도·전원 | t=0 on, 0–30 min 예열, 30–60 min T0+2 K, 60–90 min T0 복귀, 90 min off/on 개입, 90–120 min 관찰. 설정 온도 대신 실제 센서 이력 사용, 느린 장비는 기간을 사전 변경 |
| 조명 | 정상 설정, 안전한 허용 범위 내 낮음/높음, 정상 복귀; 실제 조도/설정과 내경·외경 유형을 기록 |
| 음성 대조 | 검사기만 교정/조명 변화시키되 동일 기준 부품의 실제 치수는 바뀌지 않게 고정(열팽창은 독립 측정·보정); 별개로 제품 길이만 바꾼 조건 |
| 양성 대조 | 독립 Z 이동과 확인 가능한 스케일 변화, 특정 기준 길이 변화 |
| 정비 개입 | 실제 정비, sham(정비하지 않고 동일한 시점에 체크), 동일 경과시간 무개입; 날짜/장비 단위 배정; 개입 시작/완료·as-found/as-left 관측 |
| 관측 | 조건별 10회 프레임(예시), 독립 재로딩 반복 별도, 실제 타임스탬프와 온도·초점·자세·ROI·알고리즘 버전 |
| 동결 | 모델 코드/계수 및 covariance, 장비·참조 manifest, 조건 그룹, random seed, 반복수·검정·허용오차·누락 규칙·scoring script |

시험의 구조적 근거: NIST 데이터 수집 https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc222.htm ; NIST 교정주기/as-submitted 기록 https://www.nist.gov/calibrations/recommended-calibration-interval ; 열이력 https://doi.org/10.2197/ipsjtcva.1.12 ; 조명과 에지 유형 https://doi.org/10.3390/s21072509 ; 교정판 독립 비교 https://elib.dlr.de/71888/1/strobl_2011iccv.pdf .

예측량은 Y_sim의 조건부 평균 및 반복 분포(mm), 위치별 길이 편향(μm), 높이·온도 변화에 대한 편향 차(μm), invalid 확률, 실제 품질과 관측 합격률, 정비 자원 점유(s)이다. 실측량은 동일 조건에서 독립 카메라가 출력한 Y_obs 및 독립 기준값 L_ref, 실제 개입 시간이다. 모델 예측은 개별 무작위 프레임의 잡음 실현값을 맞추려 하지 않는다.

### 5.3 검증 지표, 허용치 및 무효 판정

$$
d_{ig}=Y_{ig}^{obs}-L_{ig}^{ref},\quad
\widehat d_{ig}=E[Y_{ig}^{sim}|X_{ig}]-L_{ig}^{ref},\quad
e_g=\overline{\widehat d}_g-\overline d_g .
$$

i는 프레임/부품 ID, g는 사전 지정 위치·조건·세션 그룹, X는 기준 길이·실제 높이·온도 등의 관측 전 입력. 단위 mm; 출력 μm=1000×mm. 같은 참조가 양쪽에서 소거되는 경우와 참조가 모델의 입력으로 작용하는 경우를 구별한다. 공유 기준 불확도와 교정 파라미터 covariance를 불확도 전파에 남긴다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

$$
E_{\rm worst}=\max_{g\in\mathcal G}|e_g|,
\quad
E_{\rm RMS}=\sqrt{\frac{1}{G}\sum_{g=1}^{G} e_g^2},
\quad
I_{\rm miss}=\frac{N_{\rm missing}+N_{\rm invalid}}{N_{\rm planned}}.
$$

G는 예정된 중요 그룹 중 유효 관측을 확보한 수(누락 그룹 별도 보고). N_planned는 모든 예정 획득 수; missing과 invalid는 상호 배타적으로 분류. 0 분모는 undefined. 그룹마다 같게 가중하되 생산 빈도 가중 보조점수도 별도 산출 가능. 평균 오차의 부호 상쇄를 허용하지 않도록 worst를 반드시 포함한다.

검증 허용오차 δ_g(mm)는 제품 공차의 반폭 h=(USL−LSL)/2와 허용 오판 위험을 정한 후 모델 오차에 할당한다. 모델용과 제품 판정용 허용치를 분리한다. 사용자 실제 공차와 허용 위험: not found. 예를 들어 h=0.050 mm인 가상 사례에서 δ=0.010 mm, 기준 측정 U_ref≤0.0025 mm라는 시험 예산을 설정할 수 있지만 산업 표준의 규정값이 아니며 승인치가 아니다. 근거 원칙: JCGM 106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

[제안] 동시 신뢰구간 CI_g=[l_g,u_g]를 평균 모델 오차 e_g에 대해 사전 지정한 신뢰수준으로 계산한다. 모든 중요 g에서 CI_g 전체가 [-δ_g,+δ_g] 안이고 누락/예측구간 포함률·분산 계약도 충족하면 pass. 어느 g에서 CI_g가 허용구간과 겹치지 않거나 사전 지정 필수 무효/누락 한도를 넘기면 fail. 그 외 inconclusive. 다중 조건과 날짜별 상관을 고려해 가족 단위 신뢰수준, 최소 날짜·반복 수를 훈련 자료로 사전 결정한다. 귀무가설 '차이 없음'을 기각하지 못한 결과를 동등성의 증거로 간주하지 않는다. 기준기 오차가 크거나 유효성 범위 밖이면 inconclusive/invalid. 실제 시험 결과, 신뢰구간, 사전 등록된 합격 결과: not found.

[반증 설계] M0 일정 스케일+무작위, M1 평면 투영/왜곡, M2 위치/열/에지 상태 모델을 동일 홀드아웃에서 비교한다. M1이 검증을 통과하고 M2가 통계적·실용적 우위를 증명하지 못하면 작은 모델을 유지한다. 반대로 평균 RMS만 개선하고 worst가 악화되면 모델 승격 금지. 이러한 선택 계약은 연구 제안이다.

## 6. 검사 선택 및 정비: 관측 개선이 생산 개선을 의미하지 않는 조건

### 6.1 검사 계획의 선택편향 — 수학적 반례

제품 j의 독립 불량 라벨 D_j=1{L_true,j∉[LSL,USL]}, 검사 선택 S_j∈{0,1}. D와 S는 무차원 이진 변수. 진짜 불량률 p=ΣD/N과 검사된 제품 불량률 p_S=ΣS D/ΣS는 동일한 분모가 아니다. 검사 선택이 실제 품질 또는 조건과 관계있으면 p_S를 p의 추정값으로 단정할 수 없다. 이는 조건부 확률의 수학적 귀결이며 제품 판정 위험의 근거는 JCGM 106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

가상 반례: 100개 중 독립 불량 10개. 전체 검사에서는 10/100=10%. 검사 정책 변경으로 양품 90개만 검사하고 나머지는 미검사하면 검사 불량률 0/90=0%가 된다. 실제 제품 불량률은 10/100 그대로이고 커버리지는 90/100이다. 검사를 덜 했다고 불량이 사라졌다는 결론은 잘못이다. 문헌 실험 수치가 아닌 분모 시험이다.

[제안] 실제 평가 출력에는 검사 커버리지, 보류/미검사 수, 독립 참 불량률, 최종 합격된 참 불량/전체 불량, 최종 불합격된 참 양품/전체 양품, 출하 중 참 불량/전체 출하, 정비로 남은 미완료 WIP를 함께 기록한다. 보류가 포함될 때는 3분류 혼동행렬을 보존한다. 독립 기준으로 라벨을 확정할 수 없는 경우 ambiguous로 분리하고 분모·라벨 커버리지를 명시한다. 기준 측정 선택도 검사 결과의 양성만 대상으로 하지 않도록 층화 또는 무작위 검증 표본을 확보한다. 전수 진실을 시뮬레이터 내부에서 볼 수 있는 경우에도 정책에는 노출하지 않는다.

### 6.2 정비 빈도를 늘리는 것의 역효과

[관행] NIST Recommended Calibration Interval은 보편 고정 주기를 요구하지 않고 측정요구, 환경·안정성, as-submitted/as-left 확인을 안내한다. https://www.nist.gov/calibrations/recommended-calibration-interval . NIST §2.3.5.2는 체크 표준의 반복 이상이 기준기 손상 또는 장기 변동성 변화 등에서도 나타날 수 있어 원인 조사 필요성을 설명한다. https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc352.htm . 따라서 관리도 경보를 무조건 카메라 교체로 연결하지 않는다.

[제안·유도] 고정 horizon H(s), 완전히 포화된 단일 검사 병목에서 검사 1건 시간 t_ins(s), 별도 겹치지 않는 정비 점유 t_m(s)를 사용하면 정비 전후 검사 완료수의 상한 차는

$$
\Delta Q=\left\lfloor H/t_{\rm ins}\right\rfloor-
\left\lfloor (H-t_m)/t_{\rm ins}\right\rfloor.
$$

가령 가상의 H=3600 s, t_ins=10 s, t_m=300 s이면 360→330, 최대 완료수 30 감소. 실제 공장에서 손실이 정확히 30개라는 예측은 아니다. 비병목이거나 버퍼·대체 자원·유휴 시간을 이용할 수 있으면 영향은 작거나 0일 수 있다. 검사 품질 개선으로 재작업을 줄이면 반대 방향으로 생산 효과가 생길 수 있다.

정비 정책 A/B의 기대 비용 차(동일 비용 단위):

$$
\Delta C=\Delta C_{\rm action}+\Delta C_{\rm capacity}+
\Delta C_{\rm rework}+\Delta C_{\rm escaped}+\Delta C_{\rm backlog}.
$$

각 Δ는 개입 정책−대조 정책, 비용 항목은 상호 배타적. 이미 정지 손실이 backlog/throughput 손실에 반영되면 중복 비용 금지. 기준기의 안정성 및 최종 품질 손실이 줄어도 ΔC>0이면 경제 기준에서는 실패 가능. 반대로 대체 설비가 유휴이고 품질 오류 비용이 크면 정비 이득이 클 수 있다. 실제 비용 계수와 카메라 정비 소요/수리 개선의 독립 짝자료: not found. 위는 의사결정 모델의 제안·수학적 예시.

### 6.3 개입 효과의 귀속: 평균회귀와 자연 예열을 정비 성공으로 착각하지 않기

[제안] 잔차 Y−L_ref의 그룹 평균 b를 기준으로, 시간 변화와 개입 효과를 구별하는 시험:

$$
\Delta b_{\rm DID}=(b_{post,A}-b_{pre,A})-(b_{post,B}-b_{pre,B})
$$

A는 정비 개입, B는 비교 가능한 대조(동일 시간의 sham 또는 무개입), 단위 mm. 단순한 전후 차이를 인과 효과로 부르지 않는다. 선택적으로 이상이 큰 때만 정비하면 평균회귀와 자연 예열이 정비와 섞일 수 있다. 차이의 차이도 평행한 변화 경향/비교 가능성 및 다른 개입 부재가 요구된다. 본 시험에서는 경보 전후와 안정기, 날짜·위치·온도 블록을 미리 정하고 실제 기준기 결과를 맹검 비교한다. 열평형에 도달하면 이동이 멈춘 사례가 있어 자연 회복의 혼동 가능성이 특히 중요하다. 근거: Handel https://doi.org/10.2197/ipsjtcva.1.12 ; NIST의 시간별 점검 및 교정 전후 기록 https://www.nist.gov/calibrations/recommended-calibration-interval . 현장 인과 효과의 크기 및 일반화된 정비 효과 분포: not found.

## 7. 기존 모델을 유지하면서 추가할 반증 장치

다음은 공통 물리 엔진/TAKT의 상태와 검증 계약에 대한 제안이다. 기존 모델의 정상 경로를 다시 구현하지 않고 위험 항목만 추가한다.

| 필드/상태 | 필수 의미 |
|---|---|
| truth_geometry, independent_ref_id | 제품 진실과 별개 기준기; 단위·인증값·u/U/k·측정 정의 |
| cal_target_id, target_geometry_status | 교정용 기준판과 검증 기준판 분리; 인증 스케일·판 휨/불확도 |
| observation_context | 위치·방향·실제 Z·온도 이력·초점·조명·edge polarity 및 phase |
| residual_field_version | 독립 위치 자료에서 확인한 mm/px 좌표계와 맵, 지원영역, 공분산 |
| calibration_diagnostics | 훈련 RMS, 독립 치수 worst, 파라미터 식별성, 모델 종류; 각각 분리 |
| drift_state | 전원·온도 이력·잔여 편향·uncorrectable 플래그; 저장/복원 |
| intervention | action_id, 실제 조치·점유, as_found/as_left, sham/control, 재검 결과 |
| selection_log | 검사 대상/미검사/보류/실패, 기준 참조 선택 확률 또는 설계 |
| validation_manifest | 출처 URL, 데이터 수준, artifact/날짜/조건별 split, 결과 보기 전 허용오차 |
| verdict | pass / fail / inconclusive / invalid, 이유와 분모 |

권장 판정 순서: 검사 조건 유효성 → 모델 파라미터·교정판 유효성 → 독립 길이 잔차 → 반복 분포/시간·공간 편향 → 정책 리스크/가용성. 미지원 조건에서 더 큰 Gaussian noise를 임의로 붙여 정상 관측을 만들어서는 안 된다. 교정과 정비를 서로 다른 사건으로 정의하여 교정은 저장된 추정치를 바꾸고, 실제 렌즈/기구 상태가 변하는 정비만 물리 상태를 바꾸도록 한다. 예열 중 관측 불가 또는 검사 처리량 감소를 명시할 수 있게 한다.

출처에 근거한 설계 동기: https://doi.org/10.1007/s11263-021-01528-x ; https://doi.org/10.3390/s21072509 ; https://www.nist.gov/calibrations/recommended-calibration-interval ; https://www.bipm.org/en/doi/10.59161/jcgm200-2012 .

## 8. 연구 방법, 한계 및 확인하지 못한 것

검색어: camera calibration low reprojection error bias uncertainty; imperfect planar target; narrow angular field of view; generic camera model residual distortion; subpixel edge localization systematic bias; checkerboard corner detection bias validation; optical coordinate measuring machine illumination accuracy; optical microscope traceable calibration field of view; NIST optical aperture area; NIST check standard drift calibration interval. 일반 검색으로 기관 원문과 출판사·저자 공개 원고를 확인하였다.

- 직접 열람: Strobl & Hirzinger 원문 PDF 텍스트 및 Table 3–4/Fig.4(p.1073), Fig.9(p.1075) 페이지 이미지; Schöps et al. 원문 PDF 및 Fig.1 페이지 이미지; Mikulastik et al. 원문 PDF 텍스트 §3–4/Fig.2–5(페이지 이미지 조회 실패); Marshall NISTIR 원문 PDF 텍스트 Tables 2–3/A.4(페이지 이미지 조회 실패); Handel 출판사 초록; Hagemann 출판사 초록/주석; NIST 교정주기 기관 페이지.
- Harmatys 및 Adamczyk의 원문 검색 발췌/표/식은 확인하였으나 PMC 직접 열기에서 인증 페이지, MDPI DOI 직접 열기에서 429가 발생하였다. 원자료 전체 다운로드/검산은 못 했다. Edwards 2020은 학회 프로그램 검색 초록 및 서지로 제한되었다. NIST SP250-102는 기관 초록 확인, 본문 직접 열기 실패. 다른 출판사에서 전체 원문 제한이 있는 경우 초록 근거임을 명시하였다.
- 추가 공개 자료의 모든 이미지 좌표·인증서·공분산·시간/개입 이력을 갖춘 원시 짝자료, 모든 카메라에 적용되는 Brown 계수·열시정수·에지 편향·정비 효과의 범위, 실제 장비의 사전등록 허용치·홀드아웃 결과: not found.
- 독립적인 실제 현장 실험을 수행하지 않았다. 숫자 단위 시험과 개입 계약은 가상 설계이다. 본 보고서는 기존 일반 보고서를 대체하지 않으며 반례와 도입 조건을 더 엄격하게 설정한다.
- 카메라가 반드시 복잡해야 한다는 결론도 기각한다. 적용영역에서 독립적 정확도·안정성·경제성이 확보된 작은 모델은 유지할 수 있다. 근거가 미흡한 곳을 성공 또는 실패로 단정하지 않는다.

## 9. 이 관점이 우리 사례를 무엇을 바꾸는가 — 권고와 출처

| 변경 권고 | 근거 URL |
|---|---|
| 1. 교정 RMS만으로 실제 길이 정확도 승인 금지. 별개 인증판과 미사용 위치에서 평가 | https://doi.org/10.1007/s11263-021-01528-x ; https://elib.dlr.de/71888/1/strobl_2011iccv.pdf |
| 2. 좁은 시야·높이·초점의 식별 불능을 테스트하고 독립 Z 및 mm/px 확보 | https://elib.dlr.de/62660/1/Strobl-Iros09_calib.pdf ; https://doi.org/10.1109/34.888718 |
| 3. 저차 왜곡 실패 시 위치 residual map을 시험, 정밀 영역에서는 최소 모델 유지 | https://openaccess.thecvf.com/content_CVPR_2020/papers/Schops_Why_Having_10000_Parameters_in_Your_Camera_Model_Is_Better_CVPR_2020_paper.pdf ; https://elib.dlr.de/71888/1/strobl_2011iccv.pdf |
| 4. 원 마커 중심과 물리 중심을 구분, subpixel phase bias 및 끝점 공분산 보존 | https://doi.org/10.5194/isprs-archives-XLVIII-2-W7-2024-65-2024 ; https://www.tnt.uni-hannover.de/papers/data/487/2006MikHoeUrf.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| 5. 조명 영향은 내경/외경과 조건별 모델로, 원형도 변화가 없다고 정상 판정하지 않음 | https://doi.org/10.3390/s21072509 |
| 6. 재가동·열경로·시간 상관을 검증, 단일 온도 보정 실패 시 적용범위 축소 | https://doi.org/10.2197/ipsjtcva.1.12 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6263942/ ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc453.htm |
| 7. 참조기의 불확도와 원시표 위치를 확인; 부분 데이터는 부분 검증에만 사용 | https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nistir6779.pdf ; https://doi.org/10.3390/s21072509 ; https://doi.org/10.6028/NIST.SP.250-102 ; https://www.bipm.org/en/doi/10.59161/jcgm200-2012 |
| 8. 미사용 기준기·날짜·위치/온도/조명 이력, 결과 전 허용치 및 동등성 계약; invalid/누락 분모 고정 | https://www.itl.nist.gov/div898/handbook/mpc/section2/mpc222.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 9. 안정된 관리도가 정확한 계기를 보장한다고 가정하지 말고 as-found/as-left와 대조 실험 유지 | https://itl.nist.gov/div898/handbook/mpc/section2/mpc21.htm ; https://www.nist.gov/calibrations/recommended-calibration-interval |
| 10. 검사 선택편향과 정비 자원 점유까지 장부화하고 독립 참 불량·처리량·비용으로 비교(설계 제안) | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.nist.gov/calibrations/recommended-calibration-interval |

최종 판정: 기하 모델은 구현 가능, 편향/드리프트/선택 정책의 반증 계약은 필수. 설비별 계수와 완전한 독립 검증은 아직 승인하지 않는다.
