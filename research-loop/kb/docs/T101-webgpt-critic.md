---
id: T101-webgpt-critic
question_id: T101
domain: quality-metrology-maintenance
source: webgpt-critic
title: 레이저 단차 측정의 표면 기울기 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — DEPTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T101 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T101 비판 연구보고서 — 레이저 삼각측량 단차 편향 모델이 실패하는 조건과 반증 실험

조사일: 2026-11-29 (한국 시간). Deep Research 미사용. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T101/webgpt.md 를 먼저 GitHub로 읽고, 신규 문헌을 우선하여 반대 증거만 조사했다. 기존 보고서의 모델과 수치를 다시 모아 제시하는 것이 목적이 아니다.

## 0. 결론: 보정 성공을 기본값으로 설정하지 말 것

**권고 판정: 조건부 채택(측정 실패를 출력할 수 있는 관측 모델). 범용 보정 계수, 임의 경사에서의 보장, 정비 후 정확도 향상에 대해서는 보류.** 단차 측정기는 참 형상에 독립적인 가우시안 오차만 더하는 장치가 아니다. 특정 형상/표면/자세에서 관측 자체가 잘못 정의되거나 사라질 수 있으며, 관측 선택 알고리즘은 거짓 단차를 만들거나 실제 단차를 없앨 수 있다. Curless & Levoy (1995, ICCV), https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html ; Abbasinejad et al. (2009, Computer Graphics Forum), https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf .

기존안의 거리·경사·반사 조건부 경험 편향은 좋은 출발점이지만, 그 함수만으로 검사 정책이나 센서 정비 정책이 개선되었다고 판정하기에는 근거가 부족하다. 특히 다음 반례를 구현 합격 조건으로 격상한다.

| 검토할 가정 | 확인된 반대 증거 또는 반례 | 채택 여부 |
|---|---|---|
| 교정·고해상도이면 에지에서도 정확하다 | 이상적 교정/무한 해상도에서도 비대칭 광점으로 거짓 높이가 생기는 모형 및 실험(Curless & Levoy) | 기각 |
| 에지 오차는 항상 같은 부호·형태이다 | Cyberware와 Minolta/NextEngine에서 상승 에지 오차 형태가 달랐음(Abbasinejad et al.) | 장비 독립 부호 기각 |
| 반복 평균 및 경사 필터로 충분하다 | 24회 평균 뒤 계통오차가 드러남, 단순 30° 절삭과 다방향 균등 평균도 실패(같은 논문 Figs. 9–12) | 반증 시험 필수 |
| 검출점이 많으면 높이도 정확하다 | pitch ±17° 바깥에서 점 수가 유지되더라도 프로파일 악화(Heczko et al. 2025) | 검출과 정확도 분리 |
| 독립 CMM이면 항상 광학계와 동일한 참값을 준다 | 거친 주형 모사 표면에서 CMM 추적성 전이 실패(Mohaghegh et al. 2016, 프린지 투영) | 측정량 동등성 확인 |
| 표준 인수시험 통과면 모든 형상에 보장 | ISO 10360-13 길이 시험조차 구조광 모델 모수 일부에 낮은 민감도(Icasio Hernandez et al. 2024, 구조광) | 과업별 재검증 |
| 정비하면 평균 편향/불량률이 항상 내려간다 | 공개된 해당 장비의 무처치 대조 정비 실험 not found; 수학적 반례는 §6 | 개선 효과 사전 강제 금지 |

위 행의 출처: https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html ; https://doi.org/10.1111/j.1467-8659.2009.01509.x ; https://doi.org/10.3390/s25061772 ; https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf ; https://doi.org/10.1016/j.precisioneng.2024.04.015 .

근거 표시: [확립]은 수학적 관계, 물리 원리 또는 명시 조건에서 실측된 결과; [관행]은 실무 시험/처리 관례; [조건부/논쟁]은 조건에 의존하거나 일반화가 확인되지 않은 주장; [제안/유도]는 본 연구의 반증 계약과 계산이다. [직접]은 레이저 점/선 삼각측량, [인접]은 프린지 투영 등 다른 광학 삼각측량으로 기전·실험 설계만 참고한다. not found는 이번 공개 검색에서 확인하지 못했음을 뜻한다. 논문이 없는 것과 동의어가 아니다.

조사 방법: laser triangulation edge curl, systematic error anisotropic rotating scans, scanner inclination scan depth calibration, laser line scanner settings pitch roll, gauge step height CMM traceability, scanner standards sensitivity, microscopic speckle uncertainty 등의 검색어로 학술지/저자 원문/NIST를 교차 탐색했다. Stanford 저자 HTML, UC Davis 저자 PDF의 본문, NIST 공식 자료와 PDF, euspen 공개 논문을 읽었다. 일부 MDPI/ScienceDirect 페이지 재접근이 429/403, PDF 스크린샷 캐시 누락 등으로 실패해 웹 검색에서 확인된 출판사 본문/초록 및 텍스트·그림 설명까지만 사용했다. 미열람 원시값은 복원했다고 주장하지 않는다. 체계적 문헌고찰(PRISMA), 독립 장비 실험 및 정량 메타분석은 수행하지 않았다. 기존 보고서의 모델/표준에 필수적인 근거는 필요한 경우에만 재인용한다.

## 1. (a) 공정 경계 — 잘못 설정된 참값이 모든 보정을 무효로 만든다

### 1.1 측정량의 동등성 실패

[인접·실측 반례] Mohaghegh, Yazdanbakhsh, Tiedje, De Chiffre (2016), 16th euspen International Conference & Exhibition, “Step-height measurements on sand surfaces: A comparison between optical scanner and coordinate measuring machine”. 공개 원문 https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf ; 대학 서지 https://orbit.dtu.dk/en/publications/step-height-measurements-on-sand-surfaces-a-comparison-between-op/ .

이 시험에서는 접촉식 측정을 가능하게 하려고 결합제로 굳힌 모래 표준편을 만들었다. 광학 스캔의 메시와 실제 접촉 표면은 동일한 공간 필터를 통과한 것이 아니었다. CMM 접촉구를 메시에서 소프트웨어로 모사했음에도 광학 스캔을 CMM으로 추적 가능하게 만드는 목표를 달성하지 못했다고 저자들이 결론 내렸다. 세부 조건은 §2–4 및 Figs. 1–4에 있다.

| 조건/결과 | 원문 수치 |
|---|---|
| 명목 단차 | 0.1, 0.2, 0.5, 1, 2, 5 mm |
| 평균 입자 크기 / 거칠기 | 230 µm / Ra 60 µm |
| CMM 접촉구 지름 | 8 mm |
| 광학 장치 | ATOS III triple, 청색광 프린지 투영(레이저 라인 아님) |
| 광학 점 간격 | 0.104 mm |
| 표면당 점 / 반복 | 50점 / 5회, 6개 시편의 12개 면 |
| 별도 2 mm 게이지 블록 교정 불확도 | 0.1 µm, k=2 |
| CMM MPE | (3+L/250) µm, L은 mm |
| 반복 위치의 최대 표준편차(면별 점 단위) | CMM 30 µm, 광학 37 µm |
| 면 높이의 논문상 최대 error bar | CMM ±12 µm, 광학 ±4 µm |
| 광학-CMM 위치 편향 | 대체로 양수, 결론의 최대 27 µm; 본문에는 5 mm 사례의 최대 32 µm도 언급 |

출처: https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf , §2–4. 27/32 µm가 동일한 집계량인지 원문의 서술만으로 완전하게 분리하기 어려워 둘 다 기록한다. Fig. 4는 면별 높이의 CMM 기준 차이와 95% error bar이며 독립 인증 단차의 전체 불확도 표가 아니다. MPE는 교정 불확도와 같지 않다. 이 논문은 레이저 삼각측량의 계수 자료로 사용할 수 없다. 대신 독립 장치만 바꾸면 참값 문제가 해결된다는 주장에 대한 중요한 인접 반례다.

[제안/유도] 참값을 단일 점의 물리적 높이로 저장하기보다 명시된 측정 연산자의 결과로 정의한다.

$$
H_{\mathrm{ref}}=\mathcal M_{\mathrm{ref}}[z(x,y);\,\Omega_U,\Omega_L,\ell_f,\mathbf e],\qquad
H_{\mathrm{target}}=\mathcal M_{\mathrm{task}}[z(x,y)].
$$

z: 실제 표면 좌표(mm), Ω_U/L: 양쪽 표면의 고정 영역(mm²), ℓ_f: 필터의 특성 길이(mm), e: 평가 축의 단위벡터(무차원), 두 H는 µm 또는 mm로 통일. M은 면 적합, 샘플링, 접촉구 형태, 필터를 포함한 연산자이다.

$$
\widehat H-H_{\mathrm{ref}}
=(\widehat H-H_{\mathrm{target}})+(H_{\mathrm{target}}-H_{\mathrm{ref}}).
$$

첫 항은 원하는 측정 과업의 오차, 둘째 항은 측정량 불일치이다. CMM 기준에서 보정한 회귀가 둘째 항까지 외워 버리면 다른 표면이나 다른 필터를 쓰는 검사에서 실패한다. 참 표면이 매끄럽고 두 연산자가 사실상 같음을 독립 확인한 경우에만 둘째 항을 무시할 수 있다. 이것은 위 정의의 항등식이며, 거친 표면에서의 실제 동기의 출처는 https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf 이다.

### 1.2 조건을 실제로 측정해야 하는 이유

아래는 기존 모델의 입력을 실패 중심으로 보강하는 제안이다. 독립값과 센서 내생값을 같은 열에 넣지 않는다.

| 독립량 (단위) | 측정 방법 및 실패 확인 |
|---|---|
| 하부/상부 거리 d_L,d_U (mm), 기준 거리 d₀ (mm) | 독립 변위 스테이지/간섭계 및 헤드 기준면; 표시 거리로 거리를 정의하면 거리 편향을 제거할 수 없으므로 금지. 실제 자세 변환과 교정 성적서 기록 |
| 입사·수광 법선 각 θ_i,θ_o (rad 또는 deg) | CMM/교정 회전 스테이지로 각도를 측정; 빔 방향 l과 표면 법선 n의 내적에서 θ_i=acos(n·l), 수광 방향 c도 동일 규약. 벡터 방향은 표면에서 광원/카메라로 통일 |
| 경사 방위각 φ, 에지 방향 α (rad 또는 deg) | 경사 방위와 별도로 단차 에지 접선과 삼각측량 기준선의 투영 사이 각 α를 측정. 스캔 왕복 및 에지 상승/하강 부호 저장 |
| R 또는 f_r | 파장·입사/수광 각이 명시된 반사율(무차원) 또는 BRDF(sr⁻¹). 독립 반사 기준기로 측정. 센서 counts는 노출·게인·출력 변경에 의존하는 별도 변수. |
| H_ref, u_ref, k_cov (µm, µm, 무차원) | 인증된 두 면의 거리, 동일 ROI·공통 좌표·필터; 표준 불확도 u_ref 또는 확장 불확도 U_ref와 포함계수 k_cov. 명목치만으로 대체 금지 |
| 광점 σ_u (px), 실제 레이저 프로파일, 노출 T_exp (s), 타임스탬프 (s) | 에지 또는 스폿 교정, 가능하면 raw camera frame, 노출 및 레시피, encoder 기록. 펌웨어 필터가 불명일 때는 end-to-end 관측 모델만 교정 |
| 표면 상태 및 자원 | 재질, 거칠기, 표면 처리, 오염/도막, 온도(°C), 전원/예열 시간(s), 개입 시작·종료(s). 청소한 것이 렌즈인지 제품인지 분리 |

방법의 근거: Van Gestel et al. (2009), Optics and Lasers in Engineering, https://doi.org/10.1016/j.optlaseng.2008.06.001 ; Heczko et al. (2025), https://doi.org/10.3390/s25061772 ; 반사율의 공식 정의 NIST SP 250-101, https://doi.org/10.6028/NIST.SP.250-101 ; 측정 불확도 JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E . 위 구체적인 스키마는 제안이며 장비별 반사 계측 성적서 및 실제 d/각도 교정값은 not found.

### 1.3 반사 변화만으로 참 단차 0이 거짓 단차가 되는 음성 대조

Curless, Levoy (1995), Proceedings of ICCV, pp. 987–994. 저자 원문 §2, §5.1, Figs. 2(a), 3, 9–10: https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html ; https://aperture.stanford.edu/papers/spacetime/ .

[직접·실측] 평탄한 카드에 반사 특성만 바뀌는 경계를 만들자 기존 펄스 중심법은 기하 구조가 없는 곳에 형상 왜곡을 생성했다. 개선된 시공간 방법도 범용 무오차를 보장하지 않는다. 반대로 같은 연구 Fig. 13에서는 실제 양각 글자의 형상을 지워서는 안 된다. 단순 평활화에 의해 두 경우를 모두 평탄화하는 해법은 실패한다.

**제안:** T101에는 반드시 H_ref=0인 반사 경계, 실제 H_ref≠0인 균일 반사 단차, 실제 H_ref≠0인 반사 경계 동반 단차라는 세 종류의 테스트 객체를 넣는다. H=0에서 상대 오차는 정의되지 않으므로 절대 µm 오차, 거짓 단차 검출 수 및 면적을 사용한다.

## 2. (b) 지배식의 취약한 가정 — 중심 픽셀, 스페클, 가림이 서로 대체되지 않는다

### 2.1 이상적인 교정함수의 실패를 보이는 최소 수학 반례

[확립/유도] 거리와 카메라의 보정 함수가 정확하더라도 실제 검출한 좌표가 참 좌표와 다르면 거리 오차가 남는다.

$$
\widehat d=F(u^\ast),\quad b_d=F(u^\ast)-F(u_0)\simeq F'(u_0)(u^\ast-u_0).
$$

u_0: 이상적 반사점 검출 위치(px), u*: 관측 검출 위치(px), F: px→mm의 교정함수, F': mm/px, b_d: mm. Taylor 근사는 작은 편차에서만 유효. 이 문제의 실험·기하 근거는 Curless & Levoy 1995, §2 https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html .

기존 보고서는 두 반사 성분의 가중 평균을 고려했다. 더 엄격한 반증은 **하나의 평면**에서도 반사 경계가 중심을 이동시킨다는 것이다. 본 보고서의 축약 유도(문헌의 일반 보편식이라고 주장하지 않음):

$$
I(u)=
\begin{cases}
A_-\exp[-u^2/(2\sigma_u^2)],&u<0,\\
A_+\exp[-u^2/(2\sigma_u^2)],&u\ge 0 .
\end{cases}
$$

좌표 원점은 참 광점 중심, σ_u>0은 광점의 영상 폭(px), A_±>0은 서로 다른 반사/수광 세기의 가중치(같은 counts 단위). 배경 제거, 무포화, 대칭 가우시안, 완전 수광, 센터가 반사 경계에 있을 때만 적용한다. 연속 intensity centroid:

$$
\delta u=\frac{\int_{\mathbb R}u I(u)\,du}{\int_{\mathbb R}I(u)\,du}
=\sigma_u\sqrt{\frac{2}{\pi}}\frac{A_+-A_-}{A_++A_-}.
$$

분모는 전체 수광량(counts·px); 분자는 counts·px², 결과는 px. r=A_+/A_-이면 δu/σ_u=√(2/π)(r−1)/(r+1). r=1이면 0, 좌우 반사를 뒤집으면 부호가 역전한다. r=10이면 약 0.653σ_u, r=0.1이면 약 −0.653σ_u(유도값, 장비 측정치 아님). 실제 거짓 높이는 F'의 부호·크기에 의존한다. 반사 경계가 광점 중심에 없는 경우, 가림이 있거나 피크 추정/포화가 발생하면 이 식은 적용 불가.

문헌 근거: Curless & Levoy (1995), §2.1–2.2, Fig. 3(반사 경계의 폭 정규화 오차) 및 §5.1, Fig. 9(실측 반사 단계). https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html . 위 식의 r을 독립 BRDF 비율로 동일시하지 말 것. 장비별 σ_u, r→counts 변환의 보편 계수: not found.

### 2.2 피크 선택과 오검출 상태를 고려해야 하는 이유

[제안] 전체 광학 파동방정식을 공장 엔진에 넣을 필요는 없으나, 에지/반사 경계에 대해 센서 내부의 검출 모드를 분기한다.

$$
I_k(u)=\operatorname{clip}\!\left[
B_k+\sum_{j\in\{L,U,W\}}V_{j,k} A_{j,k}K_j(u-u_{j,k})+S_k(u)+n_k(u),\,0,I_{\max}
\right].
$$

k: 센서 내부 샘플, j: 하부/상부/측벽, V_j: 조사·수광 가시성/부분 가시 면적 비율(0~1), A_j: 세기 counts, K_j: 정규화 최대값 1의 펄스 형상, B: 배경 counts, S: 스페클에 따른 intensity 잔차(counts), n: 전자 잡음(counts), I_max: 포화 counts. u_j는 이상 기하의 영상 위치(px). 이 식은 비코히런트 성분합에 경험적인 코히런트 잔차를 더한 축약 가설이다. 상이한 광 경로의 코히런트 상호간섭이 강할 경우 강도 합 자체가 성립하지 않으며 전용 모델 필요. 복합 반사나 투명층을 이 식으로 검증했다고 주장하지 않는다.

$$
u^\ast_k=
\begin{cases}
\sum_m u_m I_m/\sum_m I_m,&\text{centroid mode, valid},\\
\operatorname*{arg\,max}_u I_k(u),&\text{peak mode, valid},\\
\text{NA},&\text{ambiguous/rejected/no return}.
\end{cases}
$$

m은 고정 검출창 안의 픽셀 인덱스, I_m은 배경 제거 후 비음수 신호. 실제 펌웨어는 다를 수 있고 peak switching의 임계값은 not found. 두 피크가 비슷한 세기를 가질 때 작은 조건 변화로 선택이 바뀌면 연속 다항식 b(d,θ,R) 대신 서로 다른 높이의 혼합분포가 필요하다. 중심을 선택하는 경우에도 중간에 실제 표면이 없는 높이가 나올 수 있다. 이러한 경우 결과값이 존재하는 것만으로 올바른 표면을 검출했다고 할 수 없다.

[직접·근거] Curless & Levoy Fig. 2(c,d)는 유효 표면을 반환하지 않아야 할 곳에서 기존 중심법이 위치를 반환할 수 있음을 이상 모델로 보였다. Abbasinejad et al. Fig. 4는 분할 펄스와 비대칭 조명의 기하 해석을 제공한다. https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html ; https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf .

대안 축약(원시 영상에 접근 못하는 경우): 상태 C∈{정상 평탄부, 에지 왜곡, 잘못된 표면, 무검출, 포화, 범위외}의 확률표 π_C(X)를 실측하고 C가 정상일 때만 기존 보고서의 b(d,θ,φ,R)와 σ를 평가한다. 에지 왜곡을 지원할 경우 별도 템플릿으로 등록한다. 잘못된 표면을 검출한 경우의 높이는 가능한 별도 피크 위치에 따른 값으로 저장하고 invalid 플래그와 원시 반환값을 둘 다 보존한다. 참값을 사용해 관측기의 오류를 몰래 삭제하지 말 것. 시뮬레이터 내부에서만 알 수 있는 C와 실제 센서가 공개하는 valid/status도 별도 필드로 구분한다. π_C의 장비 독립 수치: not found.

### 2.3 가림과 삼각측량 각의 상충 — 좋은 각도 하나가 없다

[직접·원리] 작은 삼각측량 각은 광학적 차폐를 줄이는 데 유리할 수 있으나 영상 중심 오차를 거리로 변환할 때 더 크게 확대한다. Curless & Levoy §2.2, Fig. 3에서 동일한 반사 경계에 대해 작은 삼각측량 각에서 오차가 커지는 결과를 제시했다. https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html .

[유도] 단순 정사영 2D 단면에서 카메라 기준선 좌표 u를 물체 길이 단위(mm)로 환산하고 수광각 β를 z축으로부터 측정하면, u=x cosβ+z sinβ(부호는 배치에 따라 선택)이고 조사선 x가 고정되었다면

$$
|\delta z|=\frac{|\delta u|}{|\sin\beta|}.
$$

한편 수직 단차 h>0(mm), 수직 조사·평행 수광 근사에서는 가려지는 낮은 평탄부 길이 L_occ=h|tanβ| (mm). β→0이면 가림 길이는 감소하지만 거리 민감도는 발산한다. β가 90°에 가까워지면 이 근사의 가림 폭이 커진다. 둘 다 실제 유한거리 렌즈 및 광선 가시성 계산으로 대체할 수 있다. 동일 장비에서 β를 자유 조절 가능한 레버로 취급하면 안 되며 헤드의 회전 θ와 광학계 고유 β는 구별한다.

이 관계는 모델 단위 시험에 사용 가능하지만 대상 장비의 최적 β 및 실패 임계각은 not found. 스페클 하한식의 조건은 기존 보고서와 Dorsch, Häusler, Herrmann (1994), Applied Optics, https://doi.org/10.1364/AO.33.001306 을 참고한다. 그 하한이 가림/거짓 피크까지 설명하는 것은 아니다.

### 2.4 스페클의 평균 효과가 0이라는 주장과 반복 평균의 한계

[직접·실측 반례] Abbasinejad et al. (2009), “Rotating Scans for Systematic Error Removal”, Computer Graphics Forum 28(5), 1319–1326. Fig. 9에서 NextEngine 반복 평균 24회로 잡음이 줄어든 뒤 에지 왜곡이 뚜렷해졌다. Fig. 11 기어 스캔에서도 10회 평균이 같은 문제를 드러낸다. https://doi.org/10.1111/j.1467-8659.2009.01509.x ; https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf .

[유도] 반복오차 e_i=b+ε_i, 조건부 E[ε_i]=0, Var(ε_i)=σ², i≠j의 상관이 공통 ρ라고 가정(교환 가능 모형, ρ의 허용범위 −1/(N−1)≤ρ≤1, N≥2).

$$
E[\bar e]=b,\qquad
\operatorname{MSE}(\bar e)=b^2+\sigma^2\frac{1+(N-1)\rho}{N}.
$$

N은 동일 조건의 반복수(분모), b,σ는 µm, MSE는 µm². ρ≥0일 때 N→∞에도 b²+ρσ²가 남는다(고정 ρ 모형의 결과). 같은 광점을 그대로 다시 측정한 경우, 패치 위치/센서 조건이 달라진 경우를 독립 실험군으로 나눠 실제 공분산을 측정한다.

**반대 결론이 성립하는 조건:** 조건부 b≈0이고 독립 재샘플링(ρ≈0)이 성립하면 평균의 정밀도는 N^−1/2로 향상된다. 그러나 그 사실을 확인하기 전에 스페클 평균으로 계통편향까지 제거되었다고 추론하지 않는다. Curless & Levoy §5.3의 개선된 시공간 분석에서도 평균 평면편차 감소는 30–60%였고 잔류 오차가 남았다(절대 높이 표준불확도 감소율이 아님). https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html . Mueller, Poesch, Reithmeier (2015), Microscopy and Microanalysis 21(6), 1443–1454, 13개 기술 표면의 스페클 저감기 비교 연구: https://doi.org/10.1017/S1431927615015330 ; https://pubmed.ncbi.nlm.nih.gov/26502980/ . 해당 연구의 초록은 확인했으나 표면별 저감 실패 수치와 계수 전문은 not found. 거칠기만 알면 어떤 스캐너에나 동일한 스페클 계수가 적용된다고 추정하지 않는다.

## 3. (c) 실측 실패의 규모, 운전 한계, 재현 실패 및 오용

### 3.1 신규 직접 근거: 같은 에지의 오차 모양이 장비마다 다름

Abbasinejad, Kil, Sharf, Amenta (2009), 위 논문 §3, Figs. 2–4, 9–13, §7. https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf .

- 정밀 가공한 원형 동심 홈 표준물의 지름은 큰 홈에서 37 mm, 깊이는 본문 1.0–4.6 mm이다. Fig. 3의 프로파일 캡션에는 2.3, 3.5, 4.7 mm가 별도로 제시된다. 본문과 캡션 사이 4.6/4.7의 차이를 그대로 남기며 인증값으로 합치지 않는다.
- 기준선에 수직인 에지의 오차가 가장 두드러지고, 평행한 방향에서는 해당 계통오차가 나타나지 않았다. 저자 서술의 약 45° 각 범위에서 크기가 줄었다. 이것은 평탄부의 입사 경사 허용치가 아니라 에지의 방향 의존성이다.
- 상승 에지의 계단형 왜곡, 하강 에지의 overshoot가 Minolta Vivid 910 및 NextEngine에서 확인되었다. 저자들은 Cyberware를 사용한 Curless & Levoy의 상승 에지 overshoot와 일치하지 않음을 명시하였다. 가능한 원인은 스캐너의 움직이는 광학 구성 차이이며 원인 확정 실험은 not found.
- 단순한 다방향 균등 평균(Fig. 12)은 오차를 제거하지 못했다. 법선-스캐너 축 30° 초과 점을 잘라 평균하는 대조(Fig. 10)도 일부 에지 오류와 구멍을 남겼다.
- 저자들은 정밀 형상 모델을 갖고도 참 형상과 관측의 등록이 오차 방향으로 조금씩 어긋난다는 점을 인정했고, 범용 계통오차의 계산 모델 구축 목표에는 미달했다고 결론 냈다(§3, §7). 이는 보정 방법의 전면 실패라는 뜻은 아니며 다른 방향의 가중 융합은 개선되었다.

**실험 판정:** 직접적인 교차 장비 비일치이며 동일 조건의 정식 다기관 재현 실패와는 구별한다. T101이 상승/하강 에지의 부호를 기하만으로 고정하면 반증될 수 있다. 오차의 원시 높이 계수, 등록의 추적성 불확도, 공통된 인증 높이 값, 제조사 펌웨어 차이의 정량 효과: not found.

### 3.2 신규 직접 근거: 센서 설정 최적화가 검출과 정확도를 분리해야 하는 이유

Heczko, Chlebek, Mlotek, Kot, Scalera, Dekan, Zeman, Bobovský (2025), Sensors 25(6), 1772, “Enhancing Data Collection Through Optimization of Laser Line Triangulation Sensor Settings and Positioning”. https://doi.org/10.3390/s25061772 ; https://www.mdpi.com/1424-8220/25/6/1772 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11946083/ . 이는 기존 보고서가 인용한 2021년 논문의 후속 실험이다.

| 조건/관찰 | 측정 조건과 한계 |
|---|---|
| 장치와 실험 범위 | KEYENCE LJ-X8080, 405 nm, 기준거리, pitch −40°~+45°, roll −70°~+40°; Algorithm 1 |
| 정확도 악화 | pitch가 −17°~+17° 범위를 벗어나면 수집점 수가 크게 줄지 않아도 프로파일 잡음/부정확성이 늘어남. 이 장치와 설정의 결과 |
| 온도와 점 수 | 전원 직후 및 30분 간격, 90분까지 비교. 점 수에는 영향이 없었지만 전체 프로파일에서 약 ±0.016 mm 차이. 독립 인증 단차 오차 또는 일반 drift rate가 아님 |
| 정반사/노출 | 알루미늄의 정반사 영역에 과노출 점 손실. 매끈한 Ra 0.8 µm 시험편에서 극단 roll/pitch 방향으로 검출이 특히 부족 |
| 자동/수동 설정 | 수동 노출을 늘려 검출점을 늘릴 수 있으나 잡음이 증가할 수 있고 짧게 하면 점이 사라질 수 있음. Table 3–4, 실험 및 결론 |
| 위치 이력 | 이전 로봇 배치의 정지 후 진동 및 관절 가열에 따른 위치 정확도 저하 때문에 안정화 가능한 3축 지그를 새로 사용(§2–3) |

출처: 위 논문 §2–4, Algorithm 1, Tables 3–4, Figs. 12–16 및 결론. 저자들의 pitch 정의는 해당 설치의 in-plane 방향이다. ±17°를 모든 레이저의 정확도 보장 범위로 해석하지 않는다. ±16 µm는 특정 조건 프로파일 비교값이지 90분당 단차 편향률이 아니다.

**직접 반증:** 검출점 수가 일정한 상태에서 정확도가 악화되고, 온도에 따른 점 수 변화가 관측되지 않는 경우가 실제로 존재한다. 시뮬레이터에서 신호 세기/점 수 한 개로 센서 건강도를 표현하는 설계는 기각한다. 논문은 특정 센서·재질·기준거리 조건에 한계를 명시한다. 각도별 독립 인증 단차, 원시 프로파일/U, 온도 시간별 단차 변화의 원시 표: not found.

### 3.3 제조사 반복성/선형성 사양을 정확도로 바꾸는 오용

[직접·초록/공개 본문 확인] Feng, Liu, Xi (2001), Precision Engineering 25, 185–191, “Analysis of digitizing errors of a laser scanning system”, https://doi.org/10.1016/S0141-6359(00)00071-4 ; https://www.sciencedirect.com/science/article/pii/S0141635900000714 . 검사 평면 내 각도 보정만으로는 스캔 깊이와 평면 밖 법선 방향에 따른 오류를 다 설명할 수 없었다. 무작위 오차는 제조사 명목치와 유사했으나 계통오차는 최대 약 160 µm, 제시한 이중선형 경험 모델의 최대 예측 편차는 약 25 µm였다. 두 수치를 보편 계수 또는 95% 불확도라고 볼 수 없다. 구체 모수·원시 독립 블록 데이터 및 전문 접근: not found.

Van Gestel et al. (2009), Optics and Lasers in Engineering, “A performance evaluation test for laser line scanners on CMMs”, https://doi.org/10.1016/j.optlaseng.2008.06.001 ; https://www.sciencedirect.com/science/article/abs/pii/S0143816608001292 . 평탄한 시험편을 이용해 평면 내/밖 각도 및 scan depth를 분리했으며 출판사 초록의 교정 후 계통오차는 약 10 µm이다. 주의: 공개 2차 미러 https://www.academia.edu/7794039/A_performance_evaluation_test_for_laser_line_scanners_on_CMMs 의 텍스트에는 10 mm라고 잘못 표현되어 있어 1,000배 단위 차이가 발생한다. 해당 수치는 출판사 원문 초록의 µm를 사용하며 미러의 자동 요약을 수치 근거로 채택하지 않는다. 표본별 오차 및 불확도 전문: not found.

두 연구가 서로 다른 수치를 얻은 사실은 서로 모순이라기보다 장비·교정·정의가 다름을 경고한다. 공통 단차에서 두 모델을 같은 방식으로 직접 비교한 독립 재현 자료는 not found.

### 3.4 보정 알고리즘의 순환성 및 형상 의존

Vlaeyen, Haitjema, Dewulf (2021), Measurement, “Error compensation for laser line scanners”, https://www.sciencedirect.com/science/article/abs/pii/S0263224121001159 . 저자들은 앞선 오차 모형을 적용할 때 기준 원통의 직경·방향·중심이 알려져 있어야 한다는 어려움을 지적하고, 산업에서는 이 값 자체가 측정의 목적이기 때문에 반복적인 보정 알고리즘을 제안하였다. 검증은 교정 링 게이지와 게이지 블록으로 이루어졌다. 초록은 오차모형 취득 표준물과 표면 특성이 유사한 링 게이지에서 검증했음을 명시한다. 다른 재질로의 일반화 수치, 원시 게이지 표, 실패 반복 횟수: not found(공개 초록/섹션 발췌만 확인).

[제안] 시뮬레이터는 실제 H를 아는 관측 생성기와 H를 모르는 검사기의 추정 알고리즘을 서로 다른 인터페이스로 만든다. 검사기가 편향을 보정할 때 접근할 수 있는 것은 측정된 위치, 교정표, 센서가 반환한 품질 상태, 검사 계획뿐이다. 생성기 내부의 참 자세·참 표면·오류 라벨을 검사기에 제공하면 보정 성공률이 부풀려진다.

수학적 식별 불능의 가장 작은 예:

$$Y=H+b+\epsilon.$$

임의의 길이 상수 a에 대해 H'=H+a, b'=b−a이면 Y의 분포는 변하지 않는다. 관측 하나만으로 제품 변화와 센서 편향을 동시에 식별할 수 없음을 보이는 항등식이다. 별도 H_ref 및 기지 개입의 필요성은 위 반례에서 직접 도출된다.

### 3.5 표준 시험이 과업별 편향을 보장하지 못하는 사례

[인접·공신력 있는 부정 결과] Rachakonda, Muralikrishnan, Sawyer (2019), SPIE Defense and Commercial Sensing, “Sources of Errors in Structured Light 3D Scanners”, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927473 ; https://www.nist.gov/publications/sources-errors-structured-light-3d-scanners . 2019년 당시 VDI/VDE 2634 Parts 2/3 시험의 표준물과 실제 사용 조건 차이 및 모든 오차 원인에 대한 민감도가 불명확함을 지적한다. Table 1(p. 4)의 기구/위치/구형 표준물·평탄도 시험 비교를 확인하였다. 이 논문의 표준 발행 현황 설명은 2019년 기준이며 2026년 현재 표준이 없다는 주장으로 읽으면 틀린다.

Icasio Hernandez, Rocha De La Cruz, Muralikrishnan, Lee, Ren, Gonzalez-Barbosa (2024), Precision Engineering 88, “VDI/VDE 2634-2 and ISO 10360-13 Performance Evaluation Tests, and Systematic Errors in Structured Light Systems”. https://doi.org/10.1016/j.precisioneng.2024.04.015 ; https://www.nist.gov/publications/vdivde-2634-2-and-iso-10360-13-performance-evaluation-tests-and-systematic-errors . 실측 구조광 장비 데이터를 기반으로 한 모수 오류 민감도 모의실험에서 ISO 시험은 VDI 시험보다 높은 민감도를 보였지만 일부 모수에 여전히 민감하지 못했다. 이 연구는 구조광 투영 카메라 시스템의 결과이지 레이저 점 변위계의 ISO 적합성 실패를 실측한 결과는 아니다. 세부 모수별 민감도 수치 및 본문 표는 이번 접속에서 not found(NIST 원문 다운로드가 지원되지 않는 형식으로 반환됨).

[유도/권고] 시험 조건 X_i의 예측값 f_i(p)에 대해

$$
J_{ij}=\partial f_i/\partial p_j,\qquad
\delta\mathbf y\simeq J\,\delta\mathbf p.
$$

p_j는 교정 모수, J_ij의 단위는 y 단위/해당 모수 단위. 무차원 비교를 위해 y 오차 예산 T_i와 교정 모수 변화 스케일 s_j로 J^\star_ij=J_ij s_j/T_i를 만든다. J^\star의 작은 특이값에 대응하는 모수 변화는 인수시험에서 잘 드러나지 않는다. 단차 과업 자체의 민감도에 맞춘 양/음 각도·거리·방위각·에지 종류·재질을 선택해야 한다. 물리 모수의 비식별성을 더 많은 같은 평면 점으로 해결했다고 표시하지 말 것. 이 선형대수 유도는 표준 조항이 아니라 제안이다.

ISO 10360-8 공식 범위 https://www.iso.org/standard/54522.html ; ISO 10360-13 공식 범위 https://www.iso.org/standard/74957.html . 유료 규격 전문의 상세 실패 판정 조항·해당 센서 적용 적합성: not found. 표준 적합성은 과업별 적합성의 필요 조건이 될 수 있으나 충분조건이라고 증명되지 않았다.

### 3.6 개선 개입의 반대 효과: 스프레이, 스캔, 재교정

[관행/인접 권위 자료] EURAMET IND62 TIM, “Good practice guide for generating …” optical scanning 안내, PTB 호스팅 https://www.ptb.de/emrp/fileadmin/documents/tim/GPG_optical_scanning.pdf . 검색으로 확인한 §3.3–3.5에서는 표면 처리로 반사 문제를 줄이는 방법에도 처리 두께/작업자에 따라 수십 µm 규모의 측정 정밀도 영향이 있을 수 있고 작업장 진동/주변 조명이 문제임을 경고한다. 정량 범용 도막두께 분포나 레이저 단차 개입 무처치 비교는 not found. 이 안내는 원 논문이 아니며 직접 레이저 단차 계수로 채택하지 않는다.

[유도] 표면을 실제 두께 t_U,t_L(µm)의 도막으로 덮은 뒤 법선 높이를 비교하면 동일 법선 평행부 근사에서 새 단차는 H_coated=H_bare+t_U−t_L이다. t_U=t_L이면 높이 차이는 유지될 수 있으나 측벽/에지 형상과 반사 특성은 바뀔 수 있다. 도막으로 신호가 좋아져도 원래 제품의 단차를 그대로 추적하는 것은 별도 검증 문제다.

재교정에 의한 새 편향 \(\widehat b\)를 빼는 경우 보정 전 오차는 b, 보정 후는 b−\widehat b이다. 동일 분산 조건에서 \(|b-\widehat b|>|b|\)이면 절대 오차가 오히려 증가한다. 특히 참 b=0일 때 잘못 추정된 0이 아닌 보정은 반드시 평균 절대 편향을 증가시킨다. 특정 장비에서의 정비 과보정 확률 및 개선 실패율: not found. 가상의 수식 반례를 실측 실패율로 기록하지 말 것.

### 3.7 출판된 규모와 이식 금지 항목

| 신규 문헌 / 대상 | 수치가 의미하는 것 | 모델에 이식할 수 없는 것 |
|---|---|---|
| Curless & Levoy, 1995, ICCV, §5.1–5.3. https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html | 반사 단계 약 1:1~10:1의 카드, 특정 방법의 최대 오차 감소 85%; 종이 스트립의 edge curl 평균 길이 1.1→약 0.35 mm; 평면 편차 평균 감소 30~60% | 단차 높이 편향 µm 계수, 스페클 분산 감소 일반화 |
| Abbasinejad et al., 2009, CGF, §3,7. https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf | 원형 홈 깊이와 방향에 따른 계통오차 형상, 반복 평균/경사 필터 실패 | 일반 에지 오차 부호, 모든 장비의 제거 폭, 인증 불확도 |
| Feng et al., 2001, Precision Engineering. https://doi.org/10.1016/S0141-6359(00)00071-4 | 특정 3D 스캐너 계통오차 최대 약 160 µm, 경험식 최대 편차 25 µm | 160 µm를 표준편차로 사용, 계수 분포 추정 |
| Van Gestel et al., 2009, Optics and Lasers in Engineering. https://doi.org/10.1016/j.optlaseng.2008.06.001 | 교정 후 특정 장비 계통오차 약 10 µm | 모든 장비의 MPE 또는 허용 기준 |
| Heczko et al., 2025, Sensors. https://doi.org/10.3390/s25061772 | pitch ±17° 경계 관련 프로파일 결과, 90분 후 ±16 µm의 비교 편차 | 각도 보편 임계값, 확률분포, µm/분 드리프트 |
| Mohaghegh et al., 2016, euspen(인접). https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf | 광학/CMM 거친 면 차이; 2 mm 블록 교정 U=0.1 µm | 광학 레이저 편향 계수, 블록 U를 거친 모래 단차 U로 복사 |
| Mueller et al., 2015, Microscopy and Microanalysis. https://doi.org/10.1017/S1431927615015330 | 13개 표면과 speckle reducer 비교라는 시험 설계(초록) | 표면별 실측 σ 및 보편적인 개선계수: not found |

이 표의 수치는 서로 다른 길이·각·측정량의 조건별 관찰치이지 합쳐서 분포를 만들 수 있는 모집단 표본이 아니다. 경사 회귀계수의 신뢰구간 및 장비 간 분포, 반사율 회귀계수 범위, 스페클의 위치/시간 상관 길이, 오검출 확률의 보편적 계수, 정비 후 효과와 정비 소요시간의 결합 분포는 not found. 해당 파라미터를 자동으로 0이나 낙관적인 상수로 대입하지 않는다.

## 4. (d) 공개 기준물 및 원문 위치 — 반례 라이브러리와 정식 검증 데이터의 구별

요청하는 것은 한 실험에서 여러 경사의 인증 단차와 장비 불확도, 관측 원시 배열을 모두 갖는 데이터이다. 기존 보고서의 SRM 및 단차 CMM 대조 표는 중복 조사하지 않고 신규 후보가 이 기준에 맞는지 검사했다.

| 출처 / 공개 그림·표 | 실제로 얻을 수 있는 정보 | 확인되지 않은 것 / 판정 |
|---|---|---|
| Curless & Levoy (1995), §§2,5, Figs. 2–4,9–13. https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html | 반사만 바뀌는 평면의 거짓 높이, 기계 가공 알루미늄 웨지의 다양한 코너각, 종이의 에지 왜곡 비교 그림 | 각 웨지·단차의 추적성 있는 교정값/U, 자세 이력, raw frames: not found. 기전 확인용 |
| Abbasinejad et al. (2009), §3 Figs. 2–4, §6 Figs. 9–13, §7. https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf | 동심 홈의 다양한 방향·깊이, 동일 장비에서 방향을 회전한 결과 및 단순 필터 실패 | 면 자체의 여러 인증 경사와 단차별 U, 독립 등록 오차, 시계열 배열: not found. 특히 저자들이 참값 등록의 한계 명시 |
| Heczko et al. (2025), Algorithm 1, Tables 1,3–4, Figs. 12–16, 결론. https://doi.org/10.3390/s25061772 | 2축 자세·설정별 점 검출 실험, 프로파일 정확도 경고, 예열 관찰 | 여러 경사의 인증 단차·장비별 단차 U·원시 시계열: not found. 검출 모형 반례 |
| Mohaghegh et al. (2016), pp. 1–2, Figs. 1–4. https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf | 별도 교정 2 mm 블록, CMM MPE, 모래 표준편 6개, 면별 반복 및 95% error bar | 기울기별 교정 단차/레이저 삼각측량 장비/원시 paired scans: not found. 인접 측정량 불일치 반례 |
| Vlaeyen et al. (2021), 출판사 초록/working principle. https://www.sciencedirect.com/science/article/abs/pii/S0263224121001159 | 게이지 블록/교정 링 게이지 보정 검증이라는 방법 | 상세 raw table·경사·U: not found. 숫자로 검증하지 않음 |
| 기존 SRM 2323 및 Widjanarko 데이터. https://doi.org/10.6028/NIST.SP.260-249 ; https://www.euspen.eu/knowledge-base/ICE16-P1.65.pdf | 기존 일반 조사에서 확인한 높이 교정 및 CMM 대조. 이번에는 재추출하지 않음 | 신규 다중 경사·반사·시간 조건부 통합 자료: not found |

동심 홈의 방향 변화는 표준물의 전체 기울기를 바꾼 것과 다르며 코너각 변화도 법선 단차의 인증 경사와 다르다. 이런 그림을 여러 경사의 독립 단차 교정 표로 부르면 안 된다. 이번 조사에서 그래프를 수치 디지타이징하지 않았다. PDF 시각 렌더링을 시도했으나 UC Davis/euspen 일부 페이지는 캐시 누락으로 실패하여 접근 가능한 원문 텍스트와 캡션만 근거로 삼았다. NIST 2019 p.4 Table 1은 페이지 이미지 확인. 최종 **요청 수준의 다중 경사 공개 원시 데이터: not found**. 물리 재현 가능성과 실험 합격 여부는 미검증 상태로 유지한다.

## 5. (e) held-out 검증 — 이 모델이 틀렸다는 결론을 얻을 수 있도록 설계

### 5.1 비교 가설을 먼저 봉인한다

[제안] 일반 조사에 있는 거리/경사/반사 회귀와 검출 모델은 기준 모형으로 사용한다. 새 모형이 무조건 더 좋다는 가정을 하지 않는다.

| 모형 | 형태 | 기각될 수 있는 조건 |
|---|---|---|
| M0 | 기하 보정 + 상수편향 + 경험 σ | 방향/반사 경계에 따라 차이가 커짐 |
| M1 | 장비·거리·경사·재질별 편향 표 + 검출확률 | 동일 (d,θ,R)에서 에지 방향/피크/노출에 따라 서로 다른 오차분포 |
| M2 | M1 + 에지 방향/오검출 상태/온도 이력/측정 계획 + 필요한 경우 펄스 모형 | 실제 다른 표준기나 세션에서 오차를 줄이지 못하거나 새로운 거짓 경보/결측 생성; 비용 증가 |

문헌이 M2를 TAKT에 대해 검증한 것은 아니다. 반증 가설의 근거: https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html ; https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf ; https://doi.org/10.3390/s25061772 .

성능 비교에서 M0가 단순하면서 과업의 허용치를 만족하면 M2를 강제로 채택하지 않는다. 새 재질·새 헤드는 외삽 검증이 별도 목표로 선언된 경우에만 합격 조건으로 삼는다. 모델·교정표·코드·입력/평가 해시를 봉인하고 타임스탬프를 남긴다. 공개 그림을 이미 열람한 이상 그 그림을 독립 홀드아웃이라고 부르지 않는다.

### 5.2 홀드아웃 입력 이력 및 필수 반증 팔

아래의 값은 신규 실제 실험을 위한 예시 설계값이다. 센서 성능·제조사 보증 범위가 아니다. 실제 장비 선택과 제품 단차 허용치는 아직 not found. 일반 조사에서 고려한 80 mm급 장비를 예시로 하되, 독립 거리 교정 후 전체 두 면이 유효 범위에 들어올 때에만 실행한다.

- 기준물 A: 실제 단차가 0에 가까운 평탄부+반사 경계, 독립 표면 맵으로 남은 형상도 측정.
- 기준물 B: 명목 H_n=1.000 mm, 균일 재질의 인증 단차.
- 기준물 C: 명목 H_n=1.000 mm, 별도의 두 반사 특성/에지 방향을 갖는 인증 시편. 표면처리가 높이를 바꾼 경우 별도 성적서 필요.
- 학습용은 다른 시리얼/세션의 A,B,C 유형. 홀드아웃에는 실제 사용하지 않은 시리얼과 별도 세션, 부호 있는 각도/방위각을 사용한다. 같은 원시 프레임의 인접 점으로 나누지 않는다.
- 온도 기록과 각 위치 정착 기준, 실제 노출/이득/조도/BRDF/교정버전은 사전 등록하되 실측 전 숫자로 가정하지 않는다. 참 각도/거리 확인에 실패하면 invalid input.
- 샘플러 Δt_sensor는 장비 확인 후 고정한다. 공장 틱 Δt_prod=1 s는 예시; 실험 단계의 t는 벽시계 초 단위. 생산 정지/검사 자원 점유는 실제 시간으로 기록한다.

| 블록(예정 초) | 대상 | 하부 거리 d (mm) | 기울기 θ (deg) | 에지 방향 α / 검사 계획 | 개입 |
|---|---|---:|---:|---|---|
| 0–59 | A | 80 | 0 | 0°와 90° 방향, 같은 노출 | 반사 경계 음성 대조 |
| 60–119 | B | 79 | +15 | 0°/90°, 양방향 | 실제 단차 양성 대조 |
| 120–179 | C | 81 | −15 | 같은 조건, 반사 좌우 반전한 별도 시편 포함 | 부호/피크 반증 |
| 180–239 | B,C | 80 | +25 | 양 방향, 고정·자동 노출 별도 | 점 수와 정확도 상충 |
| 240–299 | A,B | 80 | 0 | 같은 위치 및 충분히 이동한 위치의 반복, 예시 1/10/24회 | 평균의 분산·편향 분리 |
| 300 이후 | B,C | 80 | 0 또는 ±15 | 같은 계획, 열 상태 기록 | 정비, 가짜 정비(sham), 무처치 대조 |
| 종료 전후 | A,B,C | 각 사전과 동일 | 동일 | 독립 측정 및 표준편 확인 | 기준물 자체 변화 확인 |

각 블록의 60초는 의도된 순서이지 실제 장비 처리시간이 아니다. 위치 변경/정착/다수 스캔에 더 오래 걸리면 시험 전에 실제 시간표를 확정한다. 예열 0/30/60/90분의 별도 블록을 포함할 수 있으나 이것은 Heczko 연구에서 착안한 제안으로 실제 장비에서는 열적 안정화 기준을 사전 결정한다. https://doi.org/10.3390/s25061772 . A·B·C 조건 순서를 균형 있게 교차하거나 무작위화하여 각도와 예열을 혼동하지 않도록 하고, 개입 비교는 독립 세션·장비 단위로 무작위 배정 또는 안전한 순서 교차 설계. 같은 장비에서 되돌릴 수 없는 수리를 sham 이후에 강제로 교차시키지 않는다. 실제 개입의 반복 자료 및 독립 라벨: not found.

### 5.3 예측해야 하는 관측량 및 반증 지표

단위는 모두 µm(길이 오차) 및 초(시간), 확률은 0~1. N_attempt는 사전 정한 모든 검사 시도, N_valid는 센서가 유효 단차를 반환한 시도. 독립 기준팀은 가려짐, 잘못 선택된 면, 실제 제품 합격 여부를 센서의 판정과 분리해 라벨링한다.

$$
e_i=\widehat H_i-H_{\mathrm{ref},i},\quad
b_g=\frac{1}{n_g}\sum_{i\in g:A_i=1}e_i,\quad
\operatorname{RMSE}_g=\sqrt{\frac{1}{n_g}\sum_{i\in g:A_i=1}e_i^2}.
$$

g: 고정한 조건 셀(거리, 각도, α, 표면, 검사 계획), A_i: 유효 관측 여부, n_g: 해당 셀의 유효 관측 수. n_g=0이면 bias/RMSE=undefined, 합격 처리 금지. 유효 관측만의 오류와 별도로

$$
p_{\mathrm{miss}}=1-\frac{N_{\mathrm{valid}}}{N_{\mathrm{attempt}}},\quad
p_{\mathrm{wrong}}=\frac{N_{\mathrm{wrong\,surface\,but\,reported}}}{N_{\mathrm{attempt}}}.
$$

N_wrong은 센서가 값을 반환했으나 독립 기준으로 해당 면이 아니라고 판정된 시도 수. 이 라벨을 실제 장비가 스스로 아는 것으로 모델링하지 않는다. 예측해야 할 것은 b_g, RMSE_g, p_miss, p_wrong 및 에지 오차의 부호·폭, 기준물 A의 거짓 단차 검출률, B/C 실제 에지 유지율, 평균의 상관, 개입 대비 효과이다.

반사 경계 음성 대조:

$$
p_{\mathrm{false\,step}}=\frac{\sum_{i\in A}1_{\{\text{step declared}\}}}{N_A}.
$$

실제 단차 양성 대조:

$$
p_{\mathrm{lost\,step}}=\frac{\sum_{i\in B,C}1_{\{\text{step not correctly detected}\}}}{N_{B,C}}.
$$

N_A와 N_B,C는 해당 기준물의 모든 예정 시도 수, 미검출·결측 포함. 'step declared'의 임계 높이와 실제 단차의 'correctly detected' 기준은 사전 고정. 모델이 실제 측정기의 거짓 단차나 실패율을 정확히 예측하는 것과 측정 장치 자체가 양호하다는 것은 서로 다른 채점 대상이다.

예측 모델의 편향 오차는 \(r_g=\widehat b_g-b_g\) [µm], 검출 오차는 \(\widehat p_g-p_g\) [확률, ×100이면 %p]로 채점한다. 조건 셀의 RMSE_b와 worst-cell error를 비교하고, 모델이 실패할 조건을 정상으로 처리했는지 별도 판정한다. 물리적 측정량과 위험 판정의 근거 JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012, https://doi.org/10.59161/JCGM106-2012 . 위 지표와 분모는 연구 설계 정의이다.

### 5.4 사전에 허용치를 정하고, 불확도 때문에 판단을 유보할 수 있어야 한다

[제안] 실제 도면 또는 기능 허용 오차 ±T_prod(µm), 그 중 계측모델에 할당한 T_b(µm), 독립 기준 불확도 및 장비 요구 불확도를 승인한다. 예: 일반 보고서와 일관되게 ±50 µm 제품 허용치, 모델 몫 20%=10 µm를 비교를 위한 가상 계약으로 사용한다. 20%는 표준 규정도 실제 제품 요구도 아니다. 외부 근거가 있는 실제 T_prod/T_b: not found.

모델과 기준값의 공유 불확도는 독립이라고 가정하지 않는다.

$$
u_r^2=u_{\mathrm{pred}}^2+u_{\mathrm{obs}}^2-2\operatorname{Cov}(\widehat b_g,b_g),\qquad U_r=k_{\mathrm{cov}}u_r.
$$

u_pred, u_obs, u_r는 표준불확도(µm), Cov는 µm². u_obs에는 독립 기준기, 자세, 반복 평균 등의 불확도를 중복 없이 포함한다. k_cov는 무차원, 포함 확률과 분포/자유도에 따라 정한다. 공통 기준의 불확도를 여러 차례 독립 복제하면 안 된다. 출처: https://doi.org/10.59161/JCGM100-2008E .

모델 정확도에 관한 예시 보수 판정: 모든 필수 셀에서 |r_g|+U_r≤10 µm이면 합격. |r_g|−U_r>10 µm이면 실패. 그 사이 불확실한 경우 inconclusive. 실제 측정기 적합성은 별도의 b_g/불확도/사용 목적 허용치로 판정한다. 확률 지표는 예를 들어 절대 0.05의 목표 오차를 사전에 정하고 신뢰구간을 함께 비교한다. 이 수치들도 제안이다. 데이터가 부족하여 구간이 넓으면 합격하지 않는다. 많은 셀을 동시에 검정할 경우 가족단위 오류율/동시구간 적용 여부와 방법을 사전 명시한다. 측정 불확도와 적합성 판단의 원칙: https://doi.org/10.59161/JCGM106-2012 .

예측 평가 세트에서 독립 세션 수 n을 정하는 근사식(유도/제안): 목표 평균 차이 신뢰구간 반폭 w(µm), 사전 파일럿의 독립 세션 차이 표준편차 s_D(µm), 정규 근사 분위수 z_1−α/2에 대해 \(n\ge (z_{1-\alpha/2}s_D/w)^2\). n은 세션 수이며 raw 픽셀 수가 아니다. 작은 n에는 t 또는 적절한 블록 부트스트랩/계층 모델을 사용. 파일럿 분산과 원하는 폭이 확인되기 전 실제 n은 not found.

## 6. 검사·정비 정책에 대한 반대 증거와 경제적 반전 조건

이 절은 공개 레이저 계측 실패 사례에서 유도한 TAKT용 실험 설계이다. 레이저 검사와 정비의 경제 효과를 직접 실측한 공장 자료는 이번 조사에서 not found. 공장 정책에 대한 임의 개선율을 문헌 사실로 쓰지 않는다.

### 6.1 정비 효과를 센서 결과 자체로 판정하지 말 것

정비 전후 제품의 참 단차 H, 센서 b 및 다른 조건 X의 변화가 모두 Y에 나타난다.

$$
\Delta Y=\Delta H+\Delta b+\Delta\epsilon .
$$

정비 직전에는 나쁜 센서 결과로 정비가 선택될 수 있으므로 정상 상태에서도 선택 효과가 생긴다는 반례를 구성할 수 있다. 두 독립 오차 ε_pre, ε_post의 평균이 0이고, H와 b가 유지되며 ε_pre>c>0인 경우에만 정비하는 가상 정책이라면

$$
E[Y_{\mathrm{post}}-Y_{\mathrm{pre}}\mid\epsilon_{\mathrm{pre}}>c]
=-E[\epsilon_{\mathrm{pre}}\mid\epsilon_{\mathrm{pre}}>c]<0 .
$$

c의 단위는 µm, 음수는 관측값 감소. 효과가 전혀 없는 정비도 좋은 결과처럼 나타난다. 이는 수학적 선택 반례이지 실측 정비 실패율이 아니다. 따라서 무처치/가짜 정비 대조와 독립 표준기의 전후 검증이 필수다.

개입 대비 추정값(제안):

$$
\tau_b=
(\bar b_{M,\mathrm{post}}-\bar b_{M,\mathrm{pre}})
-(\bar b_{C,\mathrm{post}}-\bar b_{C,\mathrm{pre}}).
$$

M은 정비 배정군, C는 대조 배정군, 각각의 평균 분모는 해당 독립 실험 세션 수이며 결측 처리 규칙을 사전 고정한다. 같은 조건의 시간 경과, 예열, 표준기 이동, 온도 등의 영향을 분리해야 한다. 무작위 배정·동일 이력 또는 평행 추세가 보장되지 않으면 이 차분을 인과 효과로 주장하지 않는다. τ_b 부호만으로 정확도 개선을 정의할 수도 없다. 예를 들어 정비 전 음의 편향이면 양의 변화가 더 좋을 수 있으므로 |b| 또는 손실 함수를 별도로 평가한다. 센서 온도 이력 교란의 직접 실험 근거: Heczko et al. 2025, https://doi.org/10.3390/s25061772 .

정비 라벨에는 target=sensor optics/controller/fixture/process equipment, action=inspect/clean/adjust/replace/sham/none, actual start/end, 다운타임, 냉각·예열, 교정 버전, 독립 표준기 before/after 및 제품 독립 참값을 저장한다. 정비를 완료했다고 b=0으로 자동 리셋하지 않는다. 모델 내 정비 효과 0, 역효과, 효과 불명확을 실제 실험 가능 상태로 둔다.

### 6.2 검사 강화가 품질 개선처럼 보이는 분모의 함정

독립 제품 불량 지표를 D_i∈{0,1}, 검사 대상 여부 S_i, 관측 유효 여부 A_i, 합격 판정 P_i로 정의한다. D는 실제 독립 기준 측정의 라벨. S,A,P는 검사/정책의 결과다. 시뮬레이터 안에서는 생성된 true state로 독립 D를 채점할 수 있으나 실험에서는 센서 출력만으로 D를 만들지 않는다.

[유도] 검사한 유효 제품만 분모로 한 센서 합격률과 실제 양품률은

$$
Y_{\mathrm{obs}}=\frac{\sum_i S_i A_i P_i}{\sum_i S_i A_i},\qquad
Y_{\mathrm{true}}=\frac{\sum_i(1-D_i)}{N_{\mathrm{produced}}}.
$$

첫 분모가 달라지는 두 정책을 단순 비교하면 불량 제품의 누락이 개선으로 보일 수 있다. 예시(합성 반례): 동일 생산 100개(진짜 양품 90, 불량 10). 기존 정책 100개 유효 판정으로 90% 합격, 새 정책은 불량 10개 모두 관측 불가이고 양품 90개만 유효하여 100% 합격. 실제 양품률은 90%로 동일하며 새 정책의 생산물 처리 결과에 따라 출하 불량이 오히려 늘 수도 있다. 모든 수치는 가정이며 논문 실측값이 아니다.

권고하는 추가 지표:

$$
p_{\mathrm{escape}}=\frac{\sum_i 1_{\{\mathrm{shipped}_i=1,D_i=1\}}}{N_{\mathrm{shipped}}},\quad
p_{\mathrm{unresolved}}=\frac{N_{\mathrm{uninspected}}+N_{\mathrm{inspected\,invalid\,unresolved}}}{N_{\mathrm{eligible}}}.
$$

분자는 중복되지 않는 상태만 집계한다. 실제 공장에서는 불합격·무효·미검사도 독립 기준으로 무작위 감사하여 선택편향을 줄이고, 불량 표본만 확인하거나 검사기가 양품으로 선언한 표본만 확인하는 검증을 금지한다. 감사 추출 확률 q_i>0가 사전에 기록되면 전체 생산 불량률의 Horvitz–Thompson 형태 추정량 \(\widehat p_D=N^{-1}\sum_{i:\mathrm{audited}}D_i/q_i\)를 설계 기반으로 사용할 수 있다(포함확률이 실제로 맞고 독립 라벨이 존재할 때; 유도된 추정량, 분모 N은 생산수). q_i=0인 계층의 불량률은 식별 불가. 검사 계획의 위험 평가에 관한 공식 근거: https://doi.org/10.59161/JCGM106-2012 . 계측 valid와 실제 오차의 독립 평가 동기: https://doi.org/10.3390/s25061772 .

### 6.3 더 좋은 측정이 더 좋은 공장 정책이 아닌 경우

Abbasinejad et al. 2009 §7에서는 반복 스캔 수집이 많은 시간을 요구하는 문제를 명시하였다. https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf . 이 문헌에서 TAKT 공장의 다운타임이나 비용률을 얻을 수는 없다.

[제안/유도] 같은 생산기간, 같은 제품 투입/공통 외생 조건을 비교하며 경제 차이를

$$
\Delta C=C_{\mathrm{new}}-C_{\mathrm{base}}
= -c_E\Delta N_E-c_R\Delta N_R+C_I+C_M+C_L .
$$

c_E, c_R: 불량 유출/오거절 1건당 손실(화폐/건), ΔN_E, ΔN_R: 기준 정책 건수에서 새 정책 건수를 뺀 감소량(건, 음수 가능), C_I: 추가 검사 비용, C_M: 추가 정비 직접 비용, C_L: 순 생산손실 기회비용(모두 동일 화폐). 다른 비용 변화는 별도 항으로 추가. 검사 또는 정비 비용이 감소했다면 해당 차이도 음수 허용. 비용 장부는 회계상 중복 금지.

$$
c_E\Delta N_E+c_R\Delta N_R>C_I+C_M+C_L
$$

일 때에만 위 정의의 경제적 개선이다. 물리적 오차가 줄어도 부등식이 거짓이면 반대 결론이 성립한다. 필수 고객 품질·안전 제약을 만족하지 못하면 비용 이득만으로 합격할 수 없도록 별도 제약을 둔다(설계 선택).

실제 병목 설비의 가용시간은 \(\sum_{k\in\mathrm{scheduled}}A_{r,k}\Delta t_{\mathrm{prod}}\) [s], A는 설비 r의 가용 상태(0/1). 독립 검사기 정지와 생산 설비 정지를 혼동하지 않으며 정비 시간 중 이미 고장으로 불가용인 시간을 두 번 차감하지 않는다. 시뮬레이터의 버퍼·병목·작업 지시 완료로부터 실제 생산 차이를 계산한다. 정비에 따른 손실을 모든 자원에서 단순 시간×처리율로 계산하는 것은 병목과 버퍼가 고정된 경우에만 근사적으로 가능하다. 실제 생산능력의 반응 계수 및 비용 자료: not found.

모형 추천 레버는 계측 품질, 독립 제품 품질, 생산능력이라는 세 가지 축에서 평가한다. 예: 다방향 스캔이 에지를 개선할 수 있어도 생산 검사 속도와 가림 개선의 절충을 평가해야 한다. 음성대조에서 거짓 형상만 없애고 실제 양성대조의 에지를 보존하는가가 먼저다.

## 7. 연구 라이브러리 판정 및 잔여 불확실성

### 7.1 반증 우선 검증 등급 (제안)

| 등급 | 요건 | 현재 상태 |
|---|---|---|
| C0 기하/수학 단위 시험 | 반사 대칭이면 0 편향, 반전이면 부호 역전(가우시안 모형 조건), 두 피크 모드, 가림/유효성 및 무효 분모 | 수식 유도 완료, 코드 실행 및 장비 확인 not found |
| C1 문헌 반례 재현 | 방향별 에지 왜곡, 검출수와 정확도의 불일치, 거친 표면 기준 불일치의 문헌 조건에서 정성·가능한 정량 재현 | 원문 그림/표 위치 확보, 코드 재현 not found |
| C2 독립 교정 | 동일 장비/펌웨어의 참 단차 및 각도·거리·반사 조건별 추적성 및 모수·불확도 | 대상 장비 정보 및 자료 not found |
| C3 독립 홀드아웃 | 사전 봉인된 신규 시리얼·세션·반증 팔에서 오차/검출·오검출/양성·음성 대조 합격 | 프로토콜 제안, 실제 예측/실측 결과 not found |
| C4 공장 개입 | 무처치 대조 정비/검사 정책 비교, 독립 품질과 처리량·다운타임·비용의 판정 | 생산라인 실측 자료 및 결과 not found |

정식 복제 실패 연구 또는 메타분석, 다양한 장비를 동일 인증 단차의 여러 경사에서 비교한 원시 데이터, 여러 표면의 부호 있는 편향 계수 신뢰구간, 라벨링된 독립 정비 효과의 무처치 실험은 not found. 2009년 논문의 장비별 에지 형태 비일치와 정성적 실패는 실제 근거지만 통계적 재현 실패율을 제공하지 않는다. 2016년 CMM 모래 연구는 인접 광학 방식의 부정 결과이다. 서로 다른 원문을 섞어 이 자료들이 하나의 인증 데이터 세트인 것처럼 사용하지 않는다.

### 7.2 기존 보고서에 추가할 변경 요청

1. 기본 관측 함수의 상태에 false-return/ambiguous와 실제 반환 valid를 분리하고 실패 시 NA 및 이유를 허용한다.
2. 부호 있는 입사·수광 경사 외에 에지 기준선 방위각 α와 광학 구성/펌웨어 교정 버전을 추가한다.
3. 반사 경계에서 참 높이 0인 음성 대조 및 실제 단차 양성 대조를 추가한다. 평균 편향만 적합하지 말고 평활화가 실제 단차를 지우는 오류도 채점한다.
4. 독립 기준기의 측정 연산자 일치 및 불확도/등록을 먼저 검증한다. CMM 명목값을 참값으로 자동 사용하지 않는다.
5. 기준 모형 M0/M1을 남겨 과도한 모형 확장을 기각할 수 있게 한다.
6. 장비별 충분한 데이터가 없는 모수는 unsupported/not found로 등록하며 합성 계수는 검증된 계수로 승격하지 않는다.
7. 검사 계획·정비의 성능 향상을 별도의 미리 정한 반증 계약과 대조군으로 평가한다. 편향 감소와 생산 손실을 각각 기록한다.

위 사항은 기존 모델을 대체하기보다 적용 범위와 검증에 실패할 경로를 명시한다. 표준 전문이나 공개 데이터가 확인되지 않은 부분은 소프트웨어 구현에 수치를 가정해서 메울 수는 있으나 교육용 합성 모드로만 취급한다. 실측 기반 검증 완료를 주장할 근거는 없다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 출처 매핑

| ID | TAKT/공통 물리 엔진에서 바꿀 것 | 근거 URL |
|---|---|---|
| C01 | 평면 반사 경계를 음성 대조로, 진짜 단차를 양성 대조로 두고 가짜 높이와 과평활화를 모두 검사 | https://graphics.stanford.edu/papers/spacetime/paper_1_level/paper.html |
| C02 | 에지 방위·광학 구성·검출 방식별 오차 모드; 같은 편향 부호를 강제하지 않음 | https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf ; https://doi.org/10.1111/j.1467-8659.2009.01509.x |
| C03 | 다방향 단순 평균/경사 필터 및 반복 수만 증가시키는 정책의 실패를 별도 테스트 | https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf |
| C04 | 검출점 수와 높이 오차, 예열/노출의 영향을 분리하고 ±17°를 보편 한계로 쓰지 않음 | https://doi.org/10.3390/s25061772 |
| C05 | 기준기의 측정 연산자와 등록 오차를 확인; 거친 표면에 CMM 추적성을 자동 전이하지 않음 | https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf ; https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf |
| C06 | 사양/반복성/선형성 수치로 계통오차를 대체하지 않고 평면 밖 각도 검증 | https://doi.org/10.1016/S0141-6359(00)00071-4 ; https://doi.org/10.1016/j.optlaseng.2008.06.001 |
| C07 | 보정기의 입력에서 시뮬레이터의 참 형상·참 오류 라벨을 차단 | https://www.sciencedirect.com/science/article/abs/pii/S0263224121001159 |
| C08 | 표준 인수시험과 과업별 반증 시험 분리; 모수 민감도가 낮은 조건 추가 | https://doi.org/10.1016/j.precisioneng.2024.04.015 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=927473 |
| C09 | 여러 경사의 인증 단차·원시 측정 및 U의 통합 자료가 확보되기 전 독립 정확도 승인 보류 | https://doi.org/10.3390/s25061772 ; https://www.euspen.eu/knowledge-base/ICE16-P1.50.pdf ; https://doi.org/10.6028/NIST.SP.260-249 |
| C10 | 홀드아웃 허용치를 사전 승인하고 불확도/결측을 반영해 실패·판정 유보 허용 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |
| C11 | 센서 정비/제품 처리/sham/무처치 대조, 독립 전후 측정, 시간·검사 가용성 기록(정비 효과 계수 not found) | https://doi.org/10.3390/s25061772 ; https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf ; https://doi.org/10.59161/JCGM106-2012 |
| C12 | 독립 제품 품질·전 검사 대상 분모·생산능력 비용을 공동 비교(경제식은 본 연구의 제안) | https://doi.org/10.59161/JCGM106-2012 ; https://www.cs.ucdavis.edu/~amenta/pubs/RotatingScans.pdf |
