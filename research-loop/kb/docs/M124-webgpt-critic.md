---
id: M124-webgpt-critic
question_id: M124
domain: manufacturing-processes
source: webgpt-critic
title: 표면실장의 부품 위치 오차와 후속 공정 경계
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SMT_PLACEMENT 행의 공정 모델·실측 연결 한계
---
# M124 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M124 비판적 검토 보고서 — 리플로 전 부품 장착 정밀도: 자기정렬의 실패, 계측의 함정, 외삽의 한계

조사일: 2026-11-29. 대상: TAKT 제조 시뮬레이터의 SMT 장착 공정 어댑터. 딥리서치 미사용. GitHub에서 master의 기존 일반 보고서 research-loop/results/M124/webgpt.md(파일 blob SHA 8a5e242d31867c7d80f3c551ae9ca28441457a4d)를 읽고, 기존 설명을 반복하기보다는 반증·무효 결과·상반된 결과·측정 실패·재현 조건을 찾았다. 기존 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md

## 0. 결론과 증거의 구분

**조건부 채택: 장착 전 위치의 조건부 오차 모델은 사용할 수 있지만, 리플로가 장착 오차를 반드시 줄인다는 모델은 채택하지 않는다. 장착 시점과 리플로 입구의 실제 위치를 보존하고, 장착 실패·들림·비젖음·브리지를 위치 오차와 별도의 상태로 취급해야 한다. 정밀도가 좋은 기계라고 해서 조립품까지 양품이라는 보장이 없다.**

직접적인 반대 근거:

- Cao 등(2019/2020)의 실제 장착 전 데이터 회귀에서는 2차식의 위치 설명력이 낮았고, 3차식도 위치 변동 전체를 설명하지 못했다. 심지어 회귀 전에 이상치를 제거했다. 출처: https://arxiv.org/pdf/2002.07807
- Pan 등(2021)의 커패시터 실험·모델은 폭 방향 정렬이 더 좋다고 보고했다. He 등(2021)의 작은 저항 실험에서는 반대로 길이 방향이 우세했다. 범용 축별 우선순위를 정할 수 없다. https://doi.org/10.1109/TCPMT.2020.3034211 ; https://journal.smta.org/index.php/smt/article/view/16
- Raravikar 등(2012)은 소형 커패시터의 양쪽 단자가 이미 부분적으로 젖은 상태에서도 들림이 발생함을 보였다. Schake(2007)는 특정 저항·패드 조건에서 오히려 더 작은 부품의 들림 빈도가 낮음을 관측했다. https://doi.org/10.1109/TCPMT.2012.2204436 ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf
- 실제 생산 AOI 자료도 장착 전/후 위치의 독립 정답은 아니다. 일부 데이터는 AOI가 이미 불량으로 표시한 경우만 수록하고 물리 단위까지 정규화한다. https://doi.org/10.1016/j.dib.2024.110110 ; https://phm-europe.org/data-challenge-2022

| 구분 | 판정 |
|---|---|
| 확립된 수학·물리 | 좌표 변환, 표면장력과 모멘트의 균형, 측정오차 전파, 동일한 출력으로 여러 계수를 구별할 수 없는 역문제 |
| 관측된 반례·무효 결과 | 장착 전 위치 회귀의 제한, 오프셋·부품 유형·분위기별 결함 역전, 낮거나 높은 장착 하중의 서로 다른 실패, 고정 기준점 적합 잔차의 위험 |
| 일반 실무 | 장착기 성능과 조립품 합격 기준 분리, SPI/AOI 및 실제 운전 로그의 결합, 기준점 및 제품별 교정 |
| 조건 의존 또는 미확정 | 정확한 속도-정밀도 기울기, 축별 자기정렬 순위, 솔더량·질소·소형화에 대한 결함률 단조성, 다른 장비로의 모델 전이 |
| not found | M124의 동일 모델·동일 조건을 타 기관이 독립적으로 재현하거나 반증한 연구, 추적 가능한 전체 원영상·위치·입력 이력 결합 데이터, 보편적인 노즐 반복성 및 자기정렬 계수, 실제 보류 시험 합격 결과 |

근거 범위: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://arxiv.org/pdf/2002.07807 ; https://doi.org/10.1109/TCPMT.2012.2204436 ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf ; https://pubmed.ncbi.nlm.nih.gov/9874293/ . 마지막 행의 not found는 조사 중 확인하지 못했다는 의미이며 존재하지 않는다는 증명은 아니다.

가정 및 설계 선택: 기판 위 솔더 페이스트에 놓이는 양단 수동 칩을 첫 적용 대상으로 정한다. 길이·폭·두께·질량·단자 기하를 명시하고 패키지 이름만으로 변환하지 않는다. WLCSP는 반례 및 별도 어댑터 사례로만 다룬다. 리플로 전 정확도를 주 목표로 삼고 리플로 후 움직임은 경계 조건의 확인을 위한 후속 전이로 다룬다. 아래 독립 변수, 수식의 축약형, 보류 시험 계획 및 판정 계약은 연구자의 제안이며 공개 실험에서 이미 검증된 TAKT 계수는 아니다. 공장 틱은 부품 이벤트 및 물리적 초와 구분한다.

## 1. (a) 공정 경계에서 무엇이 잘못 측정되는가

### 1.1 명령 위치와 실제 부품 위치는 서로 다른 변수다

기존 보고서의 release/pre/post 분리를 유지하되, 인쇄와 장착의 오차 원인이 분리 가능한지 먼저 검사한다. Cao, Parviziomran, Srihari, Park, Won, Statistical Analysis for Component Shift in Pick and Place Process of Surface Mount Technology, Procedia Manufacturing 38 (2019), 217–224, DOI 2020, §1은 장착 전 AOI에서 보이는 명령과 실제 위치의 차이가 장착 변동, 검사 오차 및 환경 효과를 함께 포함함을 설명한다. https://doi.org/10.1016/j.promfg.2020.01.029 ; https://arxiv.org/pdf/2002.07807

보고서 제안 관측식:

$$
y_{pre}=q^*+e_{cmd}+e_f+e_{head}+e_{nozzle}+e_{wet}+\eta_{pre},\qquad
y_{post}=q^*+e_{pre}+\Delta q_{rf}+\eta_{post}.
$$

각 자세 q=(x,y,theta)는 PCB 물리 좌표의 병진 m, 회전 rad이며, q*는 제품 목표 자세, e_cmd는 의도한 명령 오프셋, e_f는 보드 등록 오차, e_head/e_nozzle은 헤드·노즐 영향, e_wet은 해제 이후 및 젖은 상태의 순변위, eta는 측정오차다. e_pre는 참값의 목표 대비 오차이며 y_pre 자체와 동일하지 않다. 각도는 정해진 대칭성과 극성에 따라 wrap한다.

식별 불가능성의 간단한 증명: 어떤 상수 벡터 c에 대해 e_head'=e_head+c, e_wet'=e_wet-c로 바꾸면 y_pre는 동일하다. 독립 기계 기준판 또는 중간 촬영 없이 이 항들을 별도로 추정한 수치에는 고유성이 없다. 이 증명은 위 관측식으로부터 도출했으며 실험의 한계에 대한 근거는 Cao §1이다. 그러므로 S3 해제 영상 없이 S4 AOI만 존재하면 합성 오차 모델이라고 표기한다.

| 관측 단계 | 착각하기 쉬운 측정 | 반증용 독립 측정 및 단위 |
|---|---|---|
| 인쇄 직후 | SPI offset을 부품 위치로 사용 | 두 패드 각각의 페이스트 중심(µm), 체적(mm³), 면적(mm²), 높이(µm); 실제 패드 좌표 |
| PCB 정렬 | 정합에 사용한 피듀셜의 잔차를 부품 위치 정확도로 사용 | 정합에 쓰지 않은 인증 표점 및 실제 패드 중심에서 검사(µm/축) |
| 픽업/운반 | 고정 노즐 영상 반복성을 전체 장착 반복성으로 사용 | 실제 흡착·이동·회전·해제 후 독립 기준판에서 위치/각도 반복; 시도수와 실패수 별도 |
| 장착 속도 | CPH를 헤드 축 속도로 해석 | 축 위치 x(t), v(t), a(t), 정착 시간 s, 픽업/해제 시간, 노즐별 병렬 작동 |
| 장착 압력 | Z 명령값(mm)과 하중(N)을 동일시 | 실제 Fz(t), 접근속도, 접촉 시간, 접촉 전후 페이스트 형상 |
| 리플로 입구 | post-AOI를 pre-AOI의 대용으로 사용 | 리플로 전 동일 부품 자세, 컨베이어 이력 및 시간 |
| 리플로 후 | 중심이 맞으면 접합 성공으로 판정 | 자세+단자 겹침+들림/비젖음/브리지, 필요 시 전기 및 접합 검사 |

표의 시험 설계는 제안이다. 직접적인 측정 근거: https://arxiv.org/pdf/2002.07807 ; https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.ti.com/lit/an/snoa040b/snoa040b.pdf ; https://assets.nexperia.com/documents/application-note/AN10439.pdf

### 1.2 피듀셜: 적합 잔차가 작아도 목표 정확도가 나쁠 수 있다

Fitzpatrick, West, Maurer(1998), Predicting error in rigid-body point-based registration, IEEE Transactions on Medical Imaging 17(5), 694–702, 이론 및 수치시험은 기준점 잔차가 기준점 배열의 질을 반영하지 못할 수 있음을 보여 준다. Datteri & Dawant(2012), Estimation and Reduction of Target Registration Error, IEEE Transactions on Medical Imaging의 등록 연구도 개별 등록의 FRE로 TRE를 예측하기 어렵다고 보고한다. PCB 연구가 아니라 동일한 강체 정합 수학의 외부 반증 사례로 한정한다. https://pubmed.ncbi.nlm.nih.gov/9874293/ ; https://pubmed.ncbi.nlm.nih.gov/23286124/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4423533/

제안 지표:

$$
FRE=\sqrt{\frac1{n_f}\sum_{i=1}^{n_f}\|\hat R f_i+\hat t-z_i\|^2},
\quad
TRE=\sqrt{\frac1{n_t}\sum_{j=1}^{n_t}\|\hat R p_j+\hat t-p_j^{ref}\|^2}.
$$

f_i, z_i는 기준점의 CAD·실측 좌표, p_j는 독립 목표점 CAD 좌표, p_j^ref는 목표의 독립 인증 실측, R과 t는 정합 추정치, n_f와 n_t는 각 점의 수. 길이 m 또는 µm. FLE는 개별 표점 검출 위치와 인증 위치의 오차다. FRE와 TRE는 같은 단위이지만 분모와 대상이 다르다.

**수학적 반례(가상, 실험 수치 아님):** 실제 변환이 항등이고 모든 기준점 검출이 +20 µm만큼 x축으로 편향된 경우, 오차가 있는 기준점에 완벽히 맞춘 해는 FRE=0, 목표점 TRE=20 µm이다. 기준점 영상만 다시 잘 맞추는 자동 보정으로는 공통 편향을 제거하지 못한다. 렌즈·표점 인쇄·기판 변형이 존재하면 강체변환의 모델 오차까지 별도로 보류 검증해야 한다.

TI, Mounting of Surface Mount Components, SNOA040B(1999, 2013 개정), §9.8–9.9 p.13은 CSP 계열 지침에서 국부 피듀셜과 기준 위치, 보드 크기·평탄성이 정확도와 관련됨을 명시한다. 이 자료는 현대 SMT 장착기 전체의 독립 비교 시험이 아니다. https://www.ti.com/lit/an/snoa040b/snoa040b.pdf

### 1.3 속도·노즐·부품 크기의 숨은 교호작용

TI SNOA040B의 장착 소요시간 예시는 일반적인 0.09–0.12 s/부품과 flip-chip의 3.5–5.0 s/회로 구별된다. 거리에 따라 및 인식 절차에 따라 달라지는 시간이지 동일 기계를 속도만 바꿔 얻은 정밀도 곡선이 아니다. 정확도 예시 ±25 µm(국부 기준점)~±100 µm도 표본 산포 및 검정 조건이 공개되지 않아 1σ로 환산 불가. https://www.ti.com/lit/an/snoa040b/snoa040b.pdf

Cen, He, Won(2022), Soldering & Surface Mount Technology 34(2), 69–78은 노즐 크기와 픽업 위치에 관한 개입 시험에서 부적절한 노즐이 위치의 평균·산포·운반 중 탈락에 관여한다고 보고했다. 출판사 초록 확인; 실제 속도 파형, 노즐별 단독 σ, 압력 및 분모별 발생률은 not found. https://doi.org/10.1108/SSMT-03-2021-0007

Schake(2007)의 미소 저항 시험에서는 페이스트가 노즐 끝에 축적되어 픽업 수율에 영향을 미쳤다. 즉 속도를 낮춰도 오염 상태를 초기화하지 않으면 문제가 사라지지 않을 수 있다(우리의 추론). 해당 논문의 카메라 0.4 mil/pixel=10.16 µm/pixel은 픽셀 스케일이며 실제 장착 반복성은 아니다. https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf

추천 독립 시험: 동일 부품·노즐에서 (1) 영상만 반복 (2) 기준판 픽업/해제 반복 (3) 실제 페이스트 반복 (4) 노즐 교환 및 사용 누적 사이클 교차시험. 각 조건에서

$$
b_{n,j}=\frac{1}{N_s}\sum_i r_{ij},\qquad
s_{n,j}^2=\frac{\sum_i(r_{ij}-b_{n,j})^2}{N_s-1},
\qquad p_{drop}=N_{drop}/N_{attempt}.
$$

r_ij=실제-명령의 축별 오차(µm, deg), N_s는 유효 성공 장착 수, N_attempt는 모든 시도 수, N_drop은 운반 중 탈락 수. s² 단위 µm² 또는 deg²; p_drop은 무차원. 노즐 단독 기계 반복성이라고 부르려면 기준판에서 헤드·카메라·보드 불확도를 분리해야 한다. 카메라만 반복한 수치를 넣으면 실제 위치 분포를 지나치게 좁힐 수 있다. 근거 및 방법: https://doi.org/10.1108/SSMT-03-2021-0007 ; https://doi.org/10.59161/JCGM100-2008E

## 2. (b) 표준·지배식의 실패 조건

### 2.1 표준의 용도를 혼합하면 생기는 오판

| 표준/지침 | 잘못된 사용 | 적용 제한 및 근거 |
|---|---|---|
| IPC-9850A, 2011 | 유리 기준판 장착 성능을 생산 기판의 리플로 전·후 불량률로 간주 | 장착기 특성화 문서. 소개 및 목차 공개; 실제 제품의 인쇄/젖음 조건 검증은 별도. https://www.ipc.org/TOC/IPC-9850A.pdf |
| IPC-A-610J, J-STD-001J, 2024 | 완성품 합격 조건을 장착기 σ 또는 모델 예측 허용오차로 간주 | 전자조립품 수용·납땜 요구사항. 등급/패키지별 전체 유료 조항 not found. https://www.electronics.org/news-release/ipc-releases-j-revisions-two-leading-standards-electronics-assembly |
| NXP/Nexperia AN10439 Rev.7, 2016 §4.2 | WLCSP 기준을 양단 저항에 적용, 부품 외곽 인식만으로 단자 위치 보증 | 범프와 금속 패드 지름에 대한 지침이며, 두꺼운 스텐실에서 허용변위가 더 좁아진다. https://assets.nexperia.com/documents/application-note/AN10439.pdf |
| JCGM 106:2012 §8.3.2 | 계측기의 명목 분해능과 실제 측정 불확도를 동일시해 합격 판정 | 계측 불확도와 가드밴드를 고려하는 적합성 판정. https://doi.org/10.59161/JCGM106-2012 |

범용 PCB 품질 허용치가 아니라 제품별 기준을 확보해야 한다. IPC-9850A 전문 및 시험 원로그는 not found. AN10439의 수치는 제조사 권고이지 규범적 모든 SMT 합격값이 아니다.

### 2.2 장착 전 축약식의 실패: 작은 잔차만 회귀하면 꼬리를 잃는다

Cao 등(2019), Procedia Manufacturing 38, §4.1–4.2, Table 5의 비판적 재검토(기존 일반 보고서에 DOI는 있으나 이 회귀의 부정적 결과에 초점을 두지 않았음). 6개 부품 유형×33설정×20반복이며, 한 설정의 반복은 한 PCB에서 측정되었다. 저자들은 Tukey fence로 반응변수의 이상치를 제거하고 변수 표준화 및 치수 정규화를 수행했다.

| 회귀 차수 | 위치 X ratio의 예측 R² | 위치 Y ratio의 예측 R² | 회전각의 예측 R² |
|---|---:|---:|---:|
| 완전 2차식 | 37.31% | 37.65% | 69.41% |
| 완전 3차식 | 56.47% | 59.95% | 75.07% |

원자료 위치: https://arxiv.org/pdf/2002.07807 , Table 5(인쇄된 본문 6쪽 부근, PDF index 5); DOI https://doi.org/10.1016/j.promfg.2020.01.029 . 이는 논문의 predicted R² 보고치이며 외부 독립 보드 R²로 해석하지 않는다. Fig.6에서 C0402의 장착 하중 및 체적차 영향은 다른 주요 인자에 비해 작았다. 그러나 다른 부품·하중 범위의 무효 효과를 증명하지 않는다. 회귀 적합에 사용된 전체 행과 제외된 이상치 수·실패 이력의 재현 자료는 not found.

정의(일반 예측 지표):

$$
R^2_{test}=1-\frac{\sum_{i=1}^n(y_i-\hat y_i)^2}{\sum_{i=1}^n(y_i-\bar y)^2}.
$$

n=보류 관측 수, y와 예측은 같은 단위(치수로 나눈 값 또는 각도), ybar=보류 평균. 분모가 0이면 미정의. 이 정의는 논문의 predicted R² 계산 방식과 동일하다고 가정하지 않는다. 3차식의 높은 설명력이 극단값·기계 장애까지 예측한다는 결론은 성립하지 않는다.

제안: 위치 상태를 단일 정규분포로 끝내지 않는다.

$$
P(Z=z\mid u)=\pi_z(u),\quad \sum_z\pi_z=1,\qquad
q_{pre}\mid Z=placed,u=q_{cmd}+b(u)+\epsilon(u).
$$

Z=placed, mispick, drop, release_failure, invalid_measurement 등의 기록 상태. u는 헤드/노즐/오염·부품·실제 운동·페이스트 조건. pi는 무차원 조건부 확률. 실패는 좌표 0을 부여하지 않는다. invalid_measurement는 물리 실패가 아니라 관측 상태이며 이 구별은 실제 구현에서 별도 플래그로 둔다. residual 분포와 pi는 보정되지 않았으면 null/not found로 둔다.

기존 회귀 모델을 재검토할 때 제거 전·후의 다음 두 수를 병기한다.

$$
p_{outlier}=N_{excluded}/N_{measured},\quad
p_{bad}=N_{physical\ failure}/N_{attempt}.
$$

이상치가 전부 진짜 불량이라고 추정하지 않고 독립 확인한다. 근거: https://arxiv.org/pdf/2002.07807 ; https://doi.org/10.1108/SSMT-03-2021-0007

### 2.3 장착 하중을 올리면 정확도가 항상 개선되는가 — 아니오

Shea, Hozer, Kida, Tsunoda(2005), A Feasibility Study of 01005 Chip Components in a Lead-Free System, Proceedings of SMTA International, Chicago. Fig.11–15 및 관련 본문은 Z 설정이 너무 낮을 때 젖음 실패, 너무 높을 때 페이스트 과도 확산 및 분리된 미융합 페이스트가 관측되는 사례다. 중간 설정에서 들뜸이 해소되었다. -0.2, 0, +0.2 mm는 해당 장비의 Z 설정이지 힘 N이 아니다. Fig.14–15의 인접 패드 끝 사이 0.07 mm와 0.05 mm 사례도 브리지에 대한 조건별 경계를 보인다. https://www.circuitnet.com/news/uploads/1/CE.1.A_Feasibility_study_2.pdf

NXP/Nexperia AN10439 §4.2(p.9)는 WLCSP의 장착력을 충분한 부착과 페이스트 번짐·범프 변형·다이 균열 사이에서 제한한다. 권고값 약 10 gram-force/bump(약 0.098 N/bump로 해석한 단위 환산)와 금속 패드 지름 대비 30%의 최대 권고 오프셋은 해당 범프 패키지의 지침이며, 150 µm 스텐실에서는 더 엄격하다. https://assets.nexperia.com/documents/application-note/AN10439.pdf

제안: 장착 접촉의 물리량을

$$
p_z(t)=F_z(t)/A_{eff}(t),\qquad
I_z=\int_{\rm contact} F_z(t)\,dt
$$

로 기록한다. p_z=평균 접촉 압력(Pa), F_z(N), 유효 접촉 면적 A_eff(m²), I_z=충격량(N·s). 실제 국부 압력장이나 점탄성 페이스트의 힘-이동 법칙은 이 두 요약값으로 결정되지 않는다. 독립 검증된 F_z→오차 전달계수 및 모든 페이스트의 최소/최대 하중 범위: not found. 부착 실패와 압착 과다를 별개 경쟁 상태로 정의하고, 양자의 존재를 하나의 선형 기울기로 삭제하지 않는다.

### 2.4 리플로의 안정 평형 근사와 반례

기존 보고서는 정상적인 두 단자 젖음 상태에서 과감쇠 이산화를 제안했다. 아래는 이를 반증하기 위한 일반화이지 추가 실측 법칙이 아니다.

$$
M\ddot q+C(q,T)\dot q=-\nabla_q U(q,T)+f_{ext},\qquad
U=\sum_s\gamma_s A_s(q)+U_g(q).
$$

q의 각 좌표는 m 또는 rad, 병진/회전 질량 항은 kg 또는 kg·m², C의 병진 단위 N·s/m, 회전 단위 N·m·s/rad, U(J), gamma(N/m), A(m²), 일반화 힘은 N 또는 N·m. 경계가 일정한 평형 근방에서 양의 Hessian K와 양의 C를 가정하고 관성을 무시할 때만 기존 exp(-kΔt) 수렴식이 정당화된다. 실제 힘 모형은 Krammer & Illyefalvi-Vitéz(2008), Periodica Polytechnica Electrical Engineering 52, 67–75, https://doi.org/10.3311/pp.ee.2008-1-2.08 ; 커패시터 평형 모델 Pan 등 https://doi.org/10.1109/TCPMT.2020.3034211 .

스칼라 모형의 반례(수학 예제, 측정치 아님):

$$
e_{post}=e_{eq}+a(e_{pre}-e_{eq}),\quad 0\le a\le1.
$$

e_pre=10 µm, e_eq=80 µm, a=0.5이면 e_post=45 µm. 평형으로 안정적으로 이동했음에도 CAD 목표로부터의 오차는 35 µm 증가한다. 따라서 '자기정렬'과 '목표 정확도 개선'은 동일하지 않다. 분모가 0인 e_pre에 대해 1-e_post/e_pre를 계산하지 않는다. 비대칭 체적이 평형을 이동시키는 실제 근거: https://researchconnect.suny.edu/en/publications/an-analysis-of-solder-joint-formation-and-self-alignment-of-chip-/ .

끝점으로만 k를 식별하는 함정:

$$
a=\exp(-\int_{t_0}^{t_1}K(t)/C(t)\,dt).
$$

K/C의 단위 s^-1. K와 C에 동일 양수 배수를 곱해도 a는 불변이다. 고정 a에서 실제 액상 유지시간이 불명확하면 k도 고유하지 않다. e_eq까지 모를 때 단일 시작/끝점에서는 a와 e_eq가 함께 미식별이다. 독립 힘·점성 또는 시간별 궤적이 필요하다. 온도 설정만으로 실제 단자별 용융 시간을 만들면 외삽임을 표시한다.

### 2.5 평면 모델이 특히 실패하는 들림: 양쪽 단자의 젖음 모멘트

Raravikar, Panat, Jadhav(2012), Tombstone Initiation Model for Small Form-Factor Surface Mount Passives, IEEE Transactions on Components, Packaging and Manufacturing Technology 2(9), 1486–1491, §II–IV, Eq.(1), Fig.3,5,8은 한쪽 단자만 젖는 기존 가정이 작은 수동소자에서 항상 유효하지 않음을 보여준다. https://doi.org/10.1109/TCPMT.2012.2204436 ; 저자 측 대학 공개 PDF https://s3.wp.wsu.edu/uploads/sites/238/2014/10/Tombstone-Initiation-Model-for-Small.pdf

저자 모형의 모멘트 균형(Eq.1, Fig.5에 근거해 정리):

$$
\tau_N=(n_1\sin\theta_1-n_2\sin\theta_2)\gamma Wt
-n_2\cos\theta_2\,\gamma(W+2T_w)L-\frac{mgL}{2}+\rho VgL.
$$

N은 회전 지점, tau_N(N·m), n1,n2는 단자 젖음 높이의 분율(무차원), theta1,theta2는 논문 Fig.5의 접촉각(rad), gamma(N/m), W=부품 폭, t=두께, Tw=단자 폭, L=길이(모두 m), m(kg), g(m/s²), rho(kg/m³), V=배제된 솔더 부피(m³). n1=1을 가정한 근접 수평 초기 상태의 모형이며 양의 모멘트는 들림 개시 위험을 뜻한다. 각 항의 차원은 N·m. 동역학 전체나 실제 불량 확률은 이 식으로 바로 결정되지 않는다. 논문은 Fig.3의 잔여 메니스커스에서 들림 쪽의 사전 젖음을 약 20–25%로 추정했고, 단자 폭을 25% 줄인 별도 비교에서 들림 및 변동이 증가했다고 보고했다. §IV에서 젖음 속도, 실제 순간 접촉각 차이와 솔더량의 경쟁 효과가 정량 예측을 제한한다고 밝혔다.

TAKT에서 제안하는 게이트:

$$
G_j=\frac{|S_{terminal,j}\cap S_{paste,j}|}{|S_{terminal,j}|},\qquad
B_G=G_1-G_2 .
$$

S는 평면 투영 영역(m²), G_j는 각 단자의 면적 겹침 분율, B_G는 차이(무차원). Schake의 grab 개념에서 가져온 스크리닝 지표이며 그의 정량 지표와 동일하다고 주장하지 않는다. https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf

G_j가 0인 경우나 tau_N 양의 위험 영역, 브리지 가능 영역에는 정상 2D 복원식을 무조건 실행하지 않는다. G_j>0이라고 해서 젖음 성공이 증명되지는 않는다. tau_N 계산에 필요한 시간별 n_i, theta_i의 공개 측정 계수 범위: not found. 해당 값이 없을 때는 위험 플래그 또는 조건부 empirical failure model만 반환하고 deterministic tombstone 판정을 금지한다.

## 3. (c) 상반된 실험·공개 수치 및 실패 범위

### 3.1 상반된 결과를 하나의 평균으로 합치지 말 것

| 주장과 반대 결과 | 연구와 조건 | 시뮬레이터에서 금지할 가정 |
|---|---|---|
| 길이 방향의 자기정렬이 항상 강하다 ↔ 폭 방향 우세 | He, Cen, Li, Park, Won (2021), Journal of SMTA 34(2), 7–15: 저항 R0402M/R0603M/R1005M. Pan, Ha, Wang, Xu, Park(2021), IEEE TCPMT 11(1),161–168: SAC305·ENIG의 C1005/C0603 커패시터. https://doi.org/10.37665/smt.v34i2.16 ; https://doi.org/10.1109/TCPMT.2020.3034211 | 부품군 공통 k_L>k_W. 저항과 커패시터의 축 방향, 단자 구조를 정규화한 뒤 비교 |
| 더 작을수록 들림이 무조건 증가한다 ↔ 특정 01005 저항이 더 안정 | Schake(2007), Mass Reflow Assembly of 01005 Resistors, Circuits Assembly 및 IPC 공개 기술 원고, Stencil 3 Builds 11–13 Fig.14–15: 한쪽 패드 인쇄, 질소에서 0201 저항의 들림이 01005보다 많았으며 공기에서는 비슷. 양쪽 패드를 인쇄한 대조에서 두 유형 모두 들림 없음. https://circuitsassembly.com/ca/editorial/menu-features/371-magazine-articles/2007-articles/13852-mass-reflow-assembly-of-01005-resistors.html ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf | 크기 또는 질량만의 단조 결함 확률. 커패시터의 경향을 저항에 바로 적용 |
| 무연이 들림을 반드시 증가시킨다 ↔ 무연에서 미관측 | Ramkumar 등(2006), Microelectronics Reliability 46, 244–262, Lead-free 0201 manufacturing, assembly and reliability test results, 결론: 시험한 무연 페이스트의 들림 미관측. Schake의 Build 3/4도 해당 조합에서 SnPb의 들림과 SAC305의 무결함을 관찰. https://www.sciencedirect.com/science/article/abs/pii/S0026271405003185 ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf | 합금 이름만으로 불량 배수 결정. 실험의 0건을 모집단 0으로 채택 |
| 오븐 진행 방향이 지배적 ↔ 무효 결과와 혼동 | Raravikar 등(2012) §II가 Ramkumar의 무상관 및 Neathway의 방향-장착 오프셋 혼동을 검토. Schake 2007의 01005 방향 비교에서도 수율 영향 미관측. https://doi.org/10.1109/TCPMT.2012.2204436 ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf | 방향을 원인으로 단독 귀속. 동일 위치 오프셋·패드에서 방향만 바꾸는 실험 필요 |
| 페이스트를 늘리면 항상 좋다 ↔ 과량 또는 비대칭에서 실패 | Pan 등(2021)은 복원력 측면에서 체적 이점을 보고했지만 양단의 불일치는 중심에서 벗어나는 평형을 만든다. Raravikar 등(2012) §IV는 더 큰 젖음력과 점착 안정화의 경쟁을 지적한다. https://doi.org/10.1109/TCPMT.2020.3034211 ; https://doi.org/10.1109/TCPMT.2012.2204436 | 체적↑→정밀도↑→수율↑를 단일 관계로 연결 |

이들은 정확히 동일 조건을 재실행한 replication failure가 아니다. 소재·부품·공정이 달라 방향이 바뀐 반례다. Ramkumar 발행사 검색 노출 결론과 공개 사본 검색 텍스트는 확인했으나 원문 재열람 403/캐시 실패; 정식 검정 통계량·원시 표는 not found. Pan 연구는 저자 소속 대학의 초록과 서지를 직접 확인; 독립 원표는 not found.

### 3.2 제조업 실험에서 지표 정의만 바꾸어도 결론이 바뀐다

Neathway, Butterfield, Chu, Tokotch, Haddick, Peallat, Shea, Chouta, A Study of 0201's and Tombstoning in Lead-Free Systems, Phase II, IPC 공개 산업 기술 원고(Phase I는 2007 SMTA International, Phase II 정확한 발표년도·행사: not found; 서버 업로드 날짜를 발표년도로 대체하지 않음). Experimental Design 및 Results & Discussion에서 공기/질소, 패드, 재료, 검사 지표의 상충을 확인했다. https://www.ipc.org/system/files/technical_resource/E9%26S07_02.pdf

Phase II는 179,200개 장착, 보고된 전체 결함률 26,814 ppm이다. Phase I의 7,845 ppm(솔더볼 제외)과는 시험 조건이 달라 저자 자신도 직접 비교를 금한다. 동일 문서에서 Phase I 공기는 질소에 비해 들림이 적지만 비젖음·기울어짐을 포함한 전체 결함이 많았다고 서술한다. 또한 솔더볼의 포함 여부로 통계 모델 적합성이 달라졌다. 위치오차 정의는 단자 길이/폭 대비 50% 초과 오버행이며 이 연구의 검사 기준이지 보편 IPC 규격이 아니다.

| Phase II 원문 위치 | 보고값·조건 | 감사할 점 |
|---|---|---|
| Fig.8, Table 3 | 저항/커패시터 치수 표본 각 10개; 결함의 약 95%가 커패시터 | 동일 이름·기하 크기로만 합치지 말 것 |
| Fig.10 | 페이스트 7종, 결함 664–21,445 ppm | 동일 SAC305도 플럭스 및 분말 유형을 분리 |
| Fig.11 | 오븐 진행 평행 17,400 ppm, 수직 6,563 ppm | 자세와 의도 장착 오프셋이 교호작용할 수 있음 |
| Fig.14 | OSP 10,033 ppm, ENIG 13,929 ppm | 다른 패드·플럭스 조건에 이전 금지 |
| ASSEMBLY 및 AOI | 장착기 및 AOI의 Gage R&R을 실행 전 수행하지 않음 | µm 단위 계측 확증 아님 |

출처: https://www.ipc.org/system/files/technical_resource/E9%26S07_02.pdf . 주의: 위 도표별 ppm의 그룹 분모 및 복수 불량 집계 원시 표를 확인하지 못했다. 전체 26,814 ppm와 방향·표면 처리 수준별 ppm이 동일한 조건부 분모·집계 방식을 쓰는지는 not found. 합산하거나 원래 불량 개수를 역산하지 않는다. 문서 내 인쇄 오프셋 4조합의 나열에는 같은 항목이 중복되어 실제 스텐실 레이아웃 확인 전 정정하지 않는다.

TAKT 정의 제안:

$$
DPPM=\frac{\#\{i:\exists d,\ defect_{i,d}=1\}}{N_{attempt}}\cdot10^6,\qquad
D_{mode,d}=\frac{N_d}{N_{attempt}}\cdot10^6 .
$$

N_attempt=모든 장착 대상 시도, N_d=특정 결함 모드의 부품 수. DPPM은 적어도 하나의 물리 불량이 있는 고유 부품을 분자로 하므로 모드별 D의 합과 일반적으로 다르다. AOI가 검사하지 못한 부품·미분류는 별도 분모와 함께 보고한다. 수율을 계산할 때 모든 검사 실패를 실제 불량으로 처리하지 않는다.

### 3.3 직접 측정값과 '계수'의 구별

| 수치 | 출처 및 측정/운전 조건 | 적용 가능성과 실패 |
|---|---|---|
| 위치 예측 R² 37.31–59.95% (2/3차식, 위치 두 축) | Cao 등(2019), Table 5, 이상치 제거·치수 정규화 데이터. https://arxiv.org/pdf/2002.07807 | 모델 성능이며 노즐 σ, 회귀 기울기 또는 규격이 아님 |
| 0.09–0.12 s/부품 및 ±25–100 µm 예시 | TI(1999/2013), CSP 지침 §9.8–9.9; 실제 동시 동일조건 곡선 not found. https://www.ti.com/lit/an/snoa040b/snoa040b.pdf | 속도와 정확도 관계를 선형 보간 금지 |
| -0.2/0/+0.2 mm Z | Shea 등(2005) Fig.13 및 인접 본문, 01005 납땜 실험. https://www.circuitnet.com/news/uploads/1/CE.1.A_Feasibility_study_2.pdf | Z 명령이다. 측정한 접촉력·페이스트 강성·접촉면적 없이 N 및 Pa 환산 금지 |
| 10 gf/bump 수준, 30% pad diameter, 150 µm stencil 주의 | NXP/Nexperia(2016), AN10439 §4.2, 350/400/500 µm 피치 WLCSP 적용 지침. https://assets.nexperia.com/documents/application-note/AN10439.pdf | 수동 칩 범용 공정 계수 아님 |
| 0.5 및 1.0 mil 인쇄 오프셋(12.7 및 25.4 µm 환산) | Schake(2007), Stencil 1 Builds 3–4, Fig.8–9, 01005 저항, Cu-OSP, 질소, 합금별 프로파일. https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf | 인쇄 명령이며 실제 부품 중심 오차 아님 |
| 약 20–25% 젖음 분율 추정; 단자 폭 25% 감소 비교 | Raravikar 등(2012), Fig.3 및 Fig.8, 특정 소형 커패시터. https://doi.org/10.1109/TCPMT.2012.2204436 | 순간 젖음의 범용 계수나 정확한 시간 이력 아님 |
| 장착기/노즐별 기계 σ(v,a,압력), k_L,k_W,k_theta, K,C, 실제 페이스트 tack(온도/경과시간), 압착-확산 기울기 | not found | 입력별 독립 계측과 보정 필요 |

이 표의 숫자는 문헌이 실제 제공하는 범위 또는 지침이다. 일반 보고서에 이미 있는 제조사 수치와 액상 SAC 물성 표를 다시 나열하지 않는다. 액상 솔더의 물성으로 상온 플럭스 포함 페이스트의 점착력을 계산하는 계수는 not found. 공기량(L/min)·공급 압력(Pa)·전력(W)에서 독립적으로 e_pre를 예측하는 실험 전달함수도 not found. 전기 소비를 계측하고 E=∫P(t)dt(J)를 계산하는 것은 가능하지만 에너지 자체를 정확도의 대용으로 삼는 것은 제안하지 않는다.

## 4. (d) 공개 이미지와 원자료 — 자료가 있어도 검증 자격이 없을 수 있다

### 4.1 전후 사진 및 명령 오프셋이 있는 신규 후보

| 자료 (원자료 위치) | 무엇을 확인할 수 있는가 | 무엇이 없어 정량 검증이 불가능한가 |
|---|---|---|
| Shea, Hozer, Kida, Tsunoda (2005), SMTA International, Fig.11–12, Fig.10, Fig.13–15. https://www.circuitnet.com/news/uploads/1/CE.1.A_Feasibility_study_2.pdf | 10° 의도 회전의 전·후 사진, X/Y 각 0.05 mm 오프셋의 후속 사진, 압착 실패 사례 | Fig.11–12의 정확히 대응하는 개별 refdes, 원영상 파일, 각도/위치별 교정 및 불확도: not found. 캡션 확인; 스크린샷 캐시 오류 |
| Schake(2007), IPC 공개 원고, Fig.9/13/14/15, Tables 8–10. https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf | 알려진 인쇄 명령과 grab 조건의 들림 예시, 한쪽 인쇄 실험의 집계 도표 | 명령 위치가 실제 위치와 같다는 보증, 동일 부품별 정합된 전후 영상, AOI uncertainty: not found. Fig.9는 예시·기하 설명으로 취급 |
| Raravikar 등(2012), Fig.1/3/5/8. https://s3.wp.wsu.edu/uploads/sites/238/2014/10/Tombstone-Initiation-Model-for-Small.pdf | 들림 및 단면의 사후 사진, 개시 모멘트 도식, 단자 폭별 비교 | 동일 부품 전후 영상이 아니며 실제 시각별 접촉각, 이미지 교정: not found |
| Neathway 등 Phase II, Table 1–3, Fig.4–6, Fig.7–14 및 Appendix A. https://www.ipc.org/system/files/technical_resource/E9%26S07_02.pdf | 전후 AOI 사용, 결함 사진, 온도 프로파일, 집계 결과 | AOI 및 장착기 사전 Gage R&R 미실시; 열 프로파일은 미실장 보드에서 측정. 원시 대응 사진·좌표·불확도 not found |
| Cao 등(2019), Fig.4, Table 4. https://arxiv.org/pdf/2002.07807 | 명령 및 실제 위치의 도식, 설정별 집계 | Fig.4의 사각형은 데이터 시각화이지 실제 카메라 원본이 아니다. 원행·불확도 not found |

기존 보고서의 Krammer Fig.13 대응 좌표와 Najib Fig.2 사진은 중복 요약하지 않되, 이들 역시 원시 센서 이미지/교정 자료가 없어 엄밀한 독립 검증에 제한이 있다는 기존 판정을 유지한다. https://pp.bme.hu/ee/article/download/856/475/4773 ; https://jamt.utem.edu.my/jamt/article/download/4292/3399/

**완전한 공개 데이터셋 — not found:** 같은 실제 board/refdes, 알려진 명령, 독립 pre 및 post 실측 자세, 원영상 두 장, 기준점의 정합 변환, 독립 검증점, 인증 스케일, 장비 불확도·공정 이력이 모두 결합된 공개 자료.

### 4.2 실제 공개 데이터셋을 '위치 물리 검증'으로 잘못 승격하지 않기

| 자료 | 공개 내용 및 출처 | 적격성 판정 |
|---|---|---|
| PHME Data Challenge 2022, PHM Society/Bitron | SPI CSV: PanelID, FigureID, ComponentID, PinNumber, PadID, 시간, pad 위치(mm), 페이스트 Volume(% 및 µm³), Height(µm), offset(%). AOI CSV는 검출 불량만 기록하고 사람 판정을 포함. https://phm-europe.org/data-challenge-2022 ; https://github.com/PHME-Datachallenge | 인쇄 특성과 후단 불량의 관계·조인·검사 선택편향 시험에 유용. 부품의 pre/post µm 좌표 정답 및 원사진 없음. 파일 전체는 이번 조사에서 다운로드하지 않았음 |
| Pfab, Eichler, Mallandur, Rothering (2024), Data in Brief 53, 110110 | Siemens 실제 라인의 132일간 440,274행, AOI 불량 호출로 수동 검사에 전달된 표본. 수치 정규화 및 사람 레이블 오차 가능성. 논문 https://doi.org/10.1016/j.dib.2024.110110 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10847760/ ; 원자료 https://data.mendeley.com/datasets/99jzmh9658/1 | false-call 및 시간 드리프트 시험용. 정규화 물리값을 µm로 복원 불가. 모집단 수율 추정용 아님. 데이터 게시자가 용도를 논문 관련 비상업 시험에 제한하므로 재배포 및 상업 TAKT 사용 권리 확인 필요 |
| Mineo, Sorrenti, Faro, Mineo, Cancelliere, Faro(2025), IEEE/CVF ICCV Workshops, PCB-SAID | 175 RGB 사진, 66세부 클래스, §3.1/Table 1/Fig.1; 웹 등 여러 출처에서 모은 조립품 사진. https://openaccess.thecvf.com/content/ICCV2025W/VISION%2725/papers/Mineo_PCB-SAID_A_Low-Cost_Camera-Based_Dataset_for_Few-Shot_SMD_Assembly_Inspection_ICCVW_2025_paper.pdf ; https://doi.org/10.1109/ICCVW69036.2025.00145 | AOI 분류/마스크 검증 후보. 논문은 요청 시 공개한다고 설명하며 직접 원자료 다운로드는 not found. 시점이 짝지어진 공정 실험 아님 |
| Bare PCB 템플릿/결함 대응 이미지 | 조립 전 기판의 패턴 결함 검출이 목적 | 부품의 리플로 전후 자료와 다른 문제. 후보를 물리 검증 데이터로 등록하지 않음 |

PHME와 Pfab 자료를 함께 보더라도 pre-AOI의 절대 위치가 생기지 않는다. AOI의 호출 여부를 A, 실제 불량을 D라고 하면 관측 자료에서 P(D=1|A=1)을 구할 수 있어도

$$
P(D=1)=P(D=1|A=1)P(A=1)+P(D=1|A=0)P(A=0)
$$

을 구하는 데 필요한 호출되지 않은 모집단의 불량률을 추가로 알아야 한다. 모든 확률은 무차원이고 분모가 각각 호출/비호출 표본이다. PHME에서 AOI 행이 없다는 것은 검출 호출이 없다는 뜻이지 독립적인 물리 무결함이 증명된 것은 아니다. 이는 데이터 설명에 근거한 확률적 추론이다. https://phm-europe.org/data-challenge-2022 ; https://doi.org/10.1016/j.dib.2024.110110

### 4.3 측정 불확도의 함정: 보정 스케일과 차분 오차

측정 모델은 y_pre=q_pre+b_pre+epsilon_pre, y_post=q_post+b_post+epsilon_post이다. 보고서 유도:

$$
\widehat{\Delta q}=y_{post}-y_{pre}=\Delta q+(b_{post}-b_{pre})+(\epsilon_{post}-\epsilon_{pre}),
$$
$$
u_{\Delta}^2=u_{post}^2+u_{pre}^2-2\,Cov(\epsilon_{post},\epsilon_{pre}).
$$

길이 축은 µm, 각도는 deg. u는 표준불확도, Cov는 제곱단위. 같은 정합 오차가 일부 상쇄될 수 있으나 독립 장비 간 오차가 반대로 나타날 수도 있다. JCGM 100:2008 및 JCGM 101:2008의 불확도 전파 원칙: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 .

또 다른 수학적 함정: 실제 리플로 이동이 전혀 없고 측정오차만 독립이라고 하자. 관측 pre=y=q+epsilon_1, post=q+epsilon_2, 관측 변화 d=post-pre=epsilon_2-epsilon_1. 이 경우 Cov(y,d)=-Var(epsilon_1)<0. 따라서 pre가 큰 경우 d가 음수라는 회귀 경향이 순수한 계측 효과로도 나타날 수 있다. 양의 물리적 복원 계수에 대한 증거로 단독 사용해서는 안 된다. q와 오차가 독립이라는 설명용 가정의 수학적 결과이며 SMT 논문에 이런 오류가 실제 있었다는 주장이나 확인된 부정행위는 아니다.

권장 시험: 열을 가하지 않은 동일 기판을 두 계측기에 통과시키는 sham arm, 독립 기준판 반복, 동일 사진의 반복 분석, 기준점 홀드아웃. 공통 오차가 크거나 독립 장비의 편향이 불명확하면 리플로 변위는 판정 불가로 둔다.

## 5. (e) 보류 검증 — 모델이 실패할 기회를 의도적으로 만든다

### 5.1 공개 반례로 가능한 검증과 불가능한 검증

Cao의 공개 Table 5는 회귀 결과를 확인하는 벤치마크이며 동일 실험 데이터로의 재적합과 독립 홀드아웃을 구별한다. Schake의 Fig.14와 Shea의 Fig.11–15는 실패 모드의 존재·조건을 점검하는 regression test 후보이다. 공개 논문의 결과는 이미 보았으므로 블라인드가 아니다. 논문 데이터의 점 단위 raw table과 독립 uncertainty가 결여되어 실제 모델 RMSE를 계산하지 않는다. https://arxiv.org/pdf/2002.07807 ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf ; https://www.circuitnet.com/news/uploads/1/CE.1.A_Feasibility_study_2.pdf

### 5.2 사전등록 반증 시험 H124-C — 실험 계획, 미실시

아래 수치들은 설계 선택이거나 문헌 조건에서 가져온 시험 조건이다. 원자료 및 실측 결과가 아니라 우리 모델이 통과해야 할 새로운 실험이다. 절대 장착 속도·압력·온도 이력은 장비와 페이스트가 정해지기 전에는 not found. 의도적 불량 시험은 시험판에서 수행하며 양산 판정에 직접 적용하지 않는다.

| 항목 | H124-C 계획 |
|---|---|
| 부품/보드 | 0.40×0.20 mm 수동 저항(치수 실측), 별도 동일 크기 커패시터 팔; Cu-OSP 시험 PCB의 실제 pad/terminal geometry 저장. Schake 및 Cao 근거 https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf ; https://arxiv.org/pdf/2002.07807 |
| 인쇄 입력 | 한 쌍 정상 인쇄, 의도 대각 1 mil(25.4 µm) 인쇄 오프셋, 한쪽 인쇄의 스트레스 팔; 양쪽 SPI 실제 위치/체적/높이 및 인쇄 완료 시각 저장. Schake Stencil 1/3에서 영감. 실제 체적은 개봉 전 계측 |
| 장착 입력 | 명령 오프셋 L=0, W=0 및 별도 L=+50 µm, W=0, theta=10° 시험 조건(가상 설계); 실제 속도 이력 v(t), a(t), 정착·픽업·진공·Z 하중·해제 시각, nozzle ID 및 사용 누적 사이클, 카메라·피듀셜 원좌표 저장 |
| 노즐/속도 | 학습용 승인된 정상 모드 두 개의 조합으로 보정 후, 독립 날짜의 보류 노즐 교체 및 승인 모드 조합을 별도 시험. 속도를 바꿀 때 가속·정착 변화를 함께 기록; 단독 속도 효과는 다른 조건을 고정할 수 있을 때만 식별 |
| S3/S4 관측 | 해제 직후 독립 영상과 리플로 입구 영상, 동일 refdes 및 검사점 정합. 장착 전 모델은 pre 실측을 입력으로 사용 금지 |
| sham 대조 | 동일 기판의 비가열 검사기 왕복, 이동하지 않은 인증 표점과 실제 부품의 차분을 기록해 검사기 편향·운반 변위 분리 |
| 리플로 입력 | 별도 R 팔은 독립 pre 위치, 측정된 각 단자 근처 T1(t), T2(t), 레시피·분위기·액상 시간, belt 이력, 페이스트 lot를 사용. 공기/질소의 효과 비교는 다른 인자를 고정하거나 교호작용 실험으로 처리 |
| 예측 대상 | P 팔: pre e_L,e_W(µm), e_theta(deg), 실패 확률. R 팔: Delta e_L,Delta e_W(µm), Delta theta(deg), 최종 오차, 들림·브리지·비젖음 모드별 발생 확률 |
| 보류 분리 | 새로운 기판과 날짜, 노즐 교체를 묶어 분리; 모든 팔의 동일 보드 행은 함께 보류. 스트레스 조합은 모형 구조/임곗값 조정에 미사용. 입력 로그 해시, 코드/계수 버전, 난수 시드 및 판정 계약을 정답 열기 전에 동결 |
| 표본 규모 | 여러 독립 PCB 및 실험 배치. 훈련 단계에서 측정한 보드간 분산과 목표 오차 구간 폭으로 표본수를 결정; 중단/증가 규칙을 사전 고정. 보류 실제 n과 측정 결과 not found |

Roberts 등(2017), Ecography 40(8), 913–929는 시간·공간·계층 구조를 무시하는 검증이 예측오차를 과소평가할 수 있음을 논의한다. 이 통계 연구는 SMT 전용 연구가 아니며 보드·노즐·작업일 의존성에 적용하는 방법론적 근거다. https://doi.org/10.1111/ecog.02881

### 5.3 비교할 모형 및 반증 기준

M0: 명령+고정 평균 편향, 리플로 이동 0. M1: 기존 보고서의 조건부 위치오차 및 독립 축 exp 수렴. M2: 본 보고서의 혼합 상태·이동 평형 및 도메인 게이트 추가. M2가 더 복잡하므로 보류 데이터의 성능 향상이 없으면 M0 또는 M1을 선택한다. 모든 모형은 동일한 보류 단위와 원자료를 사용한다. 보류 성능이 낮다고 결과 공개 후 모델과 동일 시험을 반복 튜닝하지 않고 새로운 시험판을 분리한다.

$$
Bias_j=\frac1n\sum_i(\hat e_{ij}-e_{ij}),\quad
RMSE_j=\sqrt{\frac1n\sum_i(\hat e_{ij}-e_{ij})^2},
\quad
RMSE_{xy}=\sqrt{\frac1n\sum_i[(\hat e_{iL}-e_{iL})^2+(\hat e_{iW}-e_{iW})^2]} .
$$

j=L,W,theta; n은 유효 위치 쌍 수, 각 단위 µm 또는 deg. 2D RMSE는 µm이고 분모 n이지 2n이 아니다. 확률 모델의 경우 난수 한 샘플을 실제 한 개 위치와 맞히는 오차보다 조건부 평균·분산과 확률 평가를 따로 수행한다.

$$
BS_d=\frac1{N}\sum_{i=1}^N(\hat p_{id}-z_{id})^2,\quad
r_{worse}=\frac{\#\{i:\|e_{post,i}\|_2>\|e_{pre,i}\|_2\}}{n_{paired}} .
$$

BS는 모드 d의 Brier score(무차원), z=0/1 실제 결함, N=모드가 판정된 전체 시도. r_worse는 병진 오차(m 또는 µm)만 비교하며 회전·전기·들림 품질을 별도 보고. 불확도보다 차이가 작은 경우 방향 판정 보류를 추가한다. 지표는 우리 평가 정의다.

비율 0의 함정(독립 Bernoulli라는 설명용 가정): n개의 실제 독립 시행에서 0건 관측의 단측 95% 이항 상한은

$$
p_U=1-0.05^{1/n}\simeq3/n.
$$

이는 (1-p_U)^n=0.05를 푼 결과다. n은 모든 유효 독립 시도. 보드 공유 오차가 있을 때 전체 부품수를 독립 n으로 사용하면 안 된다. 무효 결과의 신뢰구간 폭을 함께 기록하고 무효를 입증하는 시험은 사전 정한 동등성 여유 내의 구간 포함 여부로 판정한다.

### 5.4 결과 보기 전에 허용오차를 결정하는 방법

제품의 실제 허용 여유 M_L,M_W(µm) 및 회전시 가장 민감한 단자까지의 거리 r_max(µm)를 제품 도면에서 먼저 확보한다. 모델 사용 목적이 속도 모드 비교인지, 실제 납땜 후 합격 판정인지 분리한다. 예측 허용오차 δ와 제조 규격은 다른 값이다.

$$
\delta_L=f M_L,\quad \delta_W=f M_W,\quad
\delta_{\theta,rad}\le \delta_{tip}/r_{max},\qquad
A_j=\delta_j-w_j,\quad w_j=r_u U_j .
$$

f는 사전 승인한 모델 오차 배분 비율, δ_tip은 단자 끝 길이오차 예산(µm), U_j는 해당 잔차의 확대불확도, r_u는 선택한 가드밴드 배수, A_j는 수용 한계. 각도는 rad에서 deg로 환산하고 작은 각도 근사를 검증한다. JCGM 106:2012 §8.3.2의 guarded acceptance 개념을 모델 잔차 판정에 응용한다. https://doi.org/10.59161/JCGM106-2012 ; 공식 문서 목록 https://www.bipm.org/en/committees/jc/jcgm/publications

설명용 예: 제품 여유 50 µm, 모델 배분 f=0.4 → δ=20 µm. 잔차 확대불확도 U=8 µm, r_u=1을 사전에 정하면 수용 한계 12 µm. 이 숫자는 가상이고 IPC나 문헌의 측정치가 아니다. U≥δ이면 검증 장치의 판별 능력 부족을 선언한다. 개별 잔차 guard band를 집계 RMSE에 무비판적으로 적용하지 않고, 보드 단위 신뢰상한 및 계측 오차 모델을 사전 결정한다.

제품 규격, 실제 U, 계수, 예측 성능, 블라인드 합격 결과: not found. 계획만으로 검증됨으로 승격하지 않는다.

## 6. 공통 물리 엔진에 요구되는 실패 처리

기존 정상 모델을 대체하는 단일 범용 식을 발견한 것이 아니다. 다음은 축약 모형을 거짓으로 자신 있게 실행하지 않게 하는 구현 계약이다.

- placement_pre: 대상 부품과 실제 pad 좌표, 노즐/헤드 상태, 측정/명령 이력, 부품 크기, SPI를 받는다. 조건부 분포와 실패 상태를 한 번 샘플링하고 동일 이력 재생 시 다시 샘플링하지 않는다.
- measurement: 독립 상태. 관측오차를 물리 변위와 분리하고, 서로 다른 측정 장비의 편향을 기록한다. 이미지 좌표 변환에 사용한 기준점과 검사점을 구별한다.
- reflow: 두 단자 젖음·겹침과 실제 프로파일이 보정 도메인에 있으면 수렴식 후보, 그렇지 않으면 failure_risk/OOD/unknown. 2D 해로 들림을 흡수하지 않는다. 단순 평형식으로 동작 시간 상수를 역산할 수 없으면 endpoint_only로 선언한다.
- calibration: 데이터 출처, 측정장비, 단위·분모·계측 불확도, 제외 전후 n, 그룹 분리, 예측 공차, 보정·검증 ID, 지지 조건을 계수마다 첨부한다. 0과 null/not found를 구별한다.
- validation: verification(수식 및 코드), calibration(계수 적합), validation(독립 실측), policy evaluation(운영 레버) 각각의 상태를 관리한다. 보드 위치 정밀도와 납땜 양품률을 분리한다. 검증용 보류 결과가 없으면 UNVALIDATED.
- 유틸리티 레버: 압축공기 공급·노즐 진공·전력·운동 시간·실제 하중을 계측하지만 단순 비례로 정밀도 개선을 가정하지 않는다. 노즐 청소, 장착 설정, 인쇄 조건의 개입 효과는 별도 실험으로 판정한다.

근거: https://arxiv.org/pdf/2002.07807 ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf ; https://doi.org/10.1109/TCPMT.2012.2204436 ; https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1111/ecog.02881

## 7. 조사 한계 및 남은 증거

검색어: component placement accuracy, pre-reflow component shift, fiducial target registration error, solder paste tack and placement force, SMT self-alignment failure, 01005/0201 tombstoning no effect, reflow wetting torque, paired AOI SPI open dataset, PCB inspection data, grouped cross-validation, conformity uncertainty. 기존 일반 보고서의 출처와 중복을 줄이고 Schake 2007, Shea 등 2005, Raravikar 등 2012, Neathway Phase II, Pan 등 2021, Ramkumar 등 2006, Fitzpatrick 등 1998, Datteri & Dawant 2012, PHME 2022, Pfab 등 2024, Mineo 등 2025, JCGM 106 및 Roberts 등 2017를 새로 검토했다. Cao의 통계 회귀는 기존 보고서에 DOI가 있어도 부정적 Table 5 및 이상치 제거를 새 관점으로 분석했다.

원문 텍스트를 읽은 PDF와 초록만 확인한 연구를 구별하였다. Nexperia p.9 스크린샷으로 지침을 직접 확인했다. 일부 PDF(Shea, Schake, Neathway, Raravikar, Cao, TI 및 PCB-SAID)는 스크린샷 캐시 오류로 본문 텍스트·캡션·표를 사용했다. 그래프의 정밀 픽셀 값을 읽었다고 주장하지 않는다. Pan은 대학 기관 초록을 사용했고 Ramkumar는 발행사 검색 결과 및 공개 사본의 검색 텍스트만 확인했다. 외부 데이터셋의 전체 원시 파일 다운로드·재분석은 수행하지 않았다. Phase II 발표년도와 행사, 일부 그룹 ppm 분모는 not found. 저자·연구소의 결과는 개별 조건의 관찰이고, 연구 간 다른 결과를 정식 재현 실패로 단정하지 않았다.

추가 not found: 독립 타기관 반복 실험의 원래 분산·검정 통계량; 모델 계수 전체 및 단일 부품 위치 시계열; 추적 가능한 교정과 대응 이미지; 장비 설정과 실제 노즐 압력/하중/속도 전달계수; 검증된 범용 동적 젖음률, 회전 복원/감쇠 계수; 사용자 제품 요구사항 및 최종 수용 허용치; 실제 H124-C 시험 결과.

임의 설계 선택은 양단 칩 우선, 정상/실패 상태의 혼합, sham 대조, 보드 기준 보류, 모형의 비교 기준 M0–M2 및 가드밴드 예시다. 문헌에 없는 계수는 설정하지 않았다. 이 검토만으로 시뮬레이터 코드 수정 또는 물리 검증 합격이 이루어진 것은 아니다.

## 8. 최종 표 — 반대 증거가 우리 공장 모델에서 바꾸는 것

| 변경 권고 | 근거 URL | 판정 |
|---|---|---|
| C1. 정합 적합 잔차를 목표 정확도로 사용 금지. 독립 표점의 TRE 검증 | https://pubmed.ncbi.nlm.nih.gov/9874293/ ; https://pubmed.ncbi.nlm.nih.gov/23286124/ | 계측 변경 |
| C2. 해제/리플로 입구 분리; 이상치 제외 전후 및 모든 장착 시도 기록 | https://arxiv.org/pdf/2002.07807 ; https://doi.org/10.1108/SSMT-03-2021-0007 | 모델 상태/분모 변경 |
| C3. CPH, 축 속도, Z 위치, 실제 하중, 노즐 오염 및 압력 분리 | https://www.ti.com/lit/an/snoa040b/snoa040b.pdf ; https://www.circuitnet.com/news/uploads/1/CE.1.A_Feasibility_study_2.pdf ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf | 범용 속도 계수 not found |
| C4. 하중·체적의 단조 개선 가정 삭제; WLCSP/칩 별도 적용 | https://assets.nexperia.com/documents/application-note/AN10439.pdf ; https://doi.org/10.1109/TCPMT.2020.3034211 ; https://doi.org/10.1109/TCPMT.2012.2204436 | 조건부 모형 |
| C5. 축별 복원 순위 고정 금지 및 비영점 평형 허용 | https://doi.org/10.37665/smt.v34i2.16 ; https://doi.org/10.1109/TCPMT.2020.3034211 | 보정 필요 |
| C6. 양단 젖음, 겹침, 들림 및 브리지 게이트. 크기/분위기 단조 규칙 삭제 | https://doi.org/10.1109/TCPMT.2012.2204436 ; https://www.ipc.org/system/files/technical_resource/E10%26S28_02.pdf ; https://www.sciencedirect.com/science/article/abs/pii/S0026271405003185 | 위험 조건부 |
| C7. ppm 분모, 복수 결함, 전체 불량과 모드별 불량 구분 | https://www.ipc.org/system/files/technical_resource/E9%26S07_02.pdf | 지표 변경 |
| C8. 도표와 대응 원이미지, 검사 분류와 물리 검증의 증거 등급 구별 | https://www.circuitnet.com/news/uploads/1/CE.1.A_Feasibility_study_2.pdf ; https://phm-europe.org/data-challenge-2022 ; https://doi.org/10.1016/j.dib.2024.110110 ; https://data.mendeley.com/datasets/99jzmh9658/1 ; https://doi.org/10.1109/ICCVW69036.2025.00145 | 완전 정합 자료 not found |
| C9. 비가열 대조로 계측 차분 검증, 보드/노즐/날짜 보류 및 사전 공차 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.1111/ecog.02881 | 독립 실험 미실시 |
| C10. 정상 상태 모델이 기준 모형보다 낫지 않으면 복잡화하지 않음; OOD에서 검증되지 않은 값 반환 금지 | https://arxiv.org/pdf/2002.07807 ; https://doi.org/10.1109/TCPMT.2012.2204436 ; https://doi.org/10.1111/ecog.02881 | UNVALIDATED 유지 |
