---
id: S117-webgpt-adjacent
question_id: S117
domain: semiconductor-processes
source: webgpt-adjacent
title: 패키지 개별 분리의 절단 손실과 박리
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_SINGULATION 행의 공정 모델·실측 연결 한계
---
# S117 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S117 — 몰딩 패키지 배열 분리 수율의 축약 모델: 이웃 분야에서 가져올 것과 버릴 것

조사 기준일: 2026-11-29. 조사 범위: 2021–2026년 중심, 필요한 선행 규격 포함. 대상: 몰딩·경화 완료 배열을 기계적으로 절단하는 공정, 이산시간 제조 시뮬레이터의 물리·수율 어댑터.

## 0. 결론과 기존 조사와의 차이

기존 일반 조사(원본 SHA a9ccda4dd394302be1686fd9a0212c4d8f6b6509)는 직접적인 DFN/QFN singulation, Cu/EMC 파괴인성, kerf·블레이드·냉각, 불량 분모, ENF 수치 검증과 신규 스트립 블라인드 시험을 이미 조사했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md

이번에는 이를 다시 요약하거나 같은 논문으로 결론을 반복하지 않는다. 새 근거는 복합재 천공(항공·수송), 유리·치과용 세라믹 가공, 구조용 접착제, 풍력/복합재 시험 데이터, 적층 제조의 공개 검증, 의료기기의 모델 신뢰성, 비파괴검사 통계, 머신러닝 위험 통제와 안전 최적화에서 찾았다.

**채택 권고: 기존 물리 위험 모델을 유지하되, (1) 힘뿐 아니라 모멘트·지지 변화와 선행 결함을 포함하는 국소 컴플라이언스, (2) 독립 쿠폰–대표 절단–패키지 수율의 계층별 검증, (3) 실제 잠재 손상과 검사 결과를 분리하는 관측모델, (4) 절단/스트립 군집과 드리프트를 반영한 통계, (5) 적용영역 밖에서 예측·제어를 보류하는 승인 게이트를 추가한다.** 이 다섯 가지는 이웃 분야로부터의 설계 제안이지 이미 TAKT에서 검증된 기능이라는 뜻이 아니다.

| 새 관점 | 이웃 분야에서 얻은 근거 | 우리에게 필요한 변경 |
|---|---|---|
| 지지와 전단/회전 | CFRP/금속 적층 천공에서 축방향 힘이 작아도 토크 박리 발생 | 단일 최대힘 임계값 금지; 하중 벡터와 지지 상태별 응답 |
| 선행 손상 | 결함이 포함된 CFRP에서는 힘이 감소하면서 손상이 증가할 수 있음 | 몰딩 이후 초기 박리를 상태로 전달; 낮은 전력=양호라는 규칙 금지 |
| 취성 가공 | 치과용 세라믹과 유리의 치핑은 재료·경계·하중 형태에 따라 달라짐 | 절단 방향, 국소 가장자리 거리, 손상 깊이/폭 분리 |
| 계수와 데이터 | 접착제 쿠폰 물성 및 복합재 DCB/ELS 원자료 공개 | 계수 시험과 제품 불량 시험을 분리; 시험 방식·이력·파일을 카드화 |
| 검증 | NIST AM Bench의 블라인드 문제와 FDA의 사용 목적별 신뢰성 평가 | 수치 verification·물성 validation·공정 validation·수율 승인 분리 |
| 통계·제어 | POD, conformal risk control, safe contextual BO | 관측 오류, 평균 위험의 보장 범위, 제어 제약/보류를 명시 |

위 행의 근거: https://doi.org/10.1016/j.jmapro.2022.11.058 ; https://doi.org/10.1016/j.jmrt.2023.09.065 ; https://doi.org/10.1016/j.dental.2023.04.001 ; https://doi.org/10.1007/s10704-023-00720-z ; https://doi.org/10.3390/polym18030309 ; https://doi.org/10.4121/72B67FBB-DD92-41B0-8D16-BF7679DF01B0 ; https://doi.org/10.1007/s40192-024-00372-4 ; https://www.fda.gov/media/154985/download ; https://store.astm.org/e2862-23.html ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1007/s10845-023-02087-3 .

**승격 보류:** 이웃 분야의 임계힘·파괴인성·관측 수치·ML 성능을 몰딩 배열 불량률로 환산할 독립 자료는 not found. 대상 제품에서 절단 전후 대응 단면·패키지별 실제 신규 불량 정수·기기 불확도·동기화 하중 이력을 모두 공개한 신규 자료도 not found. 따라서 절대 수율·자동 레시피 변경의 승인 근거는 아직 없다.

## 1. 조사 방법, 가정, 근거 구분

검색: CFRP drilling critical thrust, torque-induced exit delamination, pre-existing delamination, tool wear penetrant X-radiography, glass edge chipping, diamond machining dental ceramics, dicing optical profilometry dataset, DCB/ENF/ELS raw data, adhesive cohesive-zone coupon validation, NIST AM Bench blind benchmark, FDA model credibility, POD hit/miss, conformal risk control, safe contextual optimization. Deep Research 도구 없이 일반 웹 검색 및 GitHub 원문 읽기로 수행했다.

근거 태그: [확립] 조건을 명시한 역학·통계 원리 또는 표준의 공개 범위; [실험] 해당 연구의 실측; [관행] 공개 지침·시험 설계; [제한/논쟁] 대안 모형 또는 가정 민감성; [제안] 이번 보고서의 구현·시험 계약; [not found] 검색 범위에서 확인하지 못함. 수치 범위는 관측 연구의 범위일 뿐 제조 일반의 안전범위가 아니다.

가정: 기본 프로파일은 회전 블레이드에 의한 몰딩 배열의 관통 절단이다. 레이저·펀칭·웨이퍼 절단을 같은 계수로 모형화하지 않는다. CFRP의 섬유 브리징과 EMC의 충전 입자 효과는 동일하지 않다. 아래 식은 준정적 선형 응답 또는 명시한 통계 가정을 만족하는 국소 축약이며 물성·하중·센서의 실제 독립 계측이 없으면 unknown을 반환한다. 공통 엔진의 시간·단위·상태 저장/복원에 접속하되 물성카드의 승격은 별도 관리한다.

접근 범위: Hirobe 등의 Springer 공개 논문, De Blasi 등의 공개 논문, Levine 등의 공개 논문, FDA 2023 지침 PDF 및 ICLR 2024 논문 PDF(해당 식/절차 페이지 이미지 확인), TUHH·TU Delft·Zenodo·Mendeley 자료 페이지와 공개 표준 범위를 직접 열었다. ScienceDirect·SAGE 일부 본문 열기는 403, MDPI는 429, PMC 일부는 CAPTCHA를 반환했다. 해당 자료는 검색 엔진이 노출한 출판사 원문 구간 및 기관 서지로 한정했다. 압축 데이터 전체를 다운로드하여 원시 수치를 재계산하거나 새 실험을 수행하지 않았다. 접근 실패 또는 표/그림 전체 미확인은 각 사례에 명기했다. 본 조사는 체계적 문헌고찰의 완전성을 주장하지 않는다.

## 2. (a) 공정 경계·계측: 항공 복합재의 천공을 절단에 옮기는 방법

### 2.1 단순 힘 모델이 실패하는 가장 가까운 반례

Ahn, Kim & Min (2023), Journal of Manufacturing Processes 85, 227–235, “Exit delamination at the material interface in drilling of CFRP/metal stack.” https://doi.org/10.1016/j.jmapro.2022.11.058 ; 기관 서지 https://yonsei.elsevierpure.com/en/publications/exit-delamination-at-the-material-interface-in-drilling-of-cfrpme/

[실험/이론] 항공·수송용 CFRP/Al 적층 천공에서 금속 지지는 축방향 변형을 억제하지만 절삭 토크에 의한 전단변형까지 억제하지는 못한다. 연구는 토크에 의해 계면 박리가 발생하는 상황을 모형화하고 이송 제한을 계산하여 천공 시험과 비교했다. 공개 출판사 텍스트에는 다양한 feed의 토크 및 추력 계측과 두 종류 드릴의 토크-feed 추세를 언급한다. 정확한 토크 변환계수 표와 전체 수치 이력은 not found(본문 직접 접근 실패).

[전이] 패키지의 지그 접촉·테이프·리드프레임 지지가 수직 휨을 줄여도 측방 전단이나 모멘트 위험이 사라진다고 가정하지 않는다. 국소 힘 F_x,F_y,F_z(N)와 모멘트 M_x,M_y,M_z(N·m), 실제 절단면 위치 및 지지 강성의 응답행렬을 보존한다. 드릴의 축과 블레이드의 축/이송은 다르므로 이 논문의 허용 feed와 토크 경험계수는 전이하지 않는다.

Chen, Li, Zhou, Qiu, Li, Zhang & Wang (2023), Journal of Materials Research and Technology 26, 6994–7011. https://doi.org/10.1016/j.jmrt.2023.09.065 ; https://www.sciencedirect.com/science/article/pii/S2238785423021907

[실험] PTFE 삽입 결함을 가진 CFRP의 천공에서 저자들은 3000 rev/min, 0.06 mm/rev, 3축 압전 힘센서 Kistler 9253B, KEYENCE VHX-500FE 현미경과 SU1510 SEM을 사용했다(§4.2, Fig.3). 결함 크기가 늘수록 최대 추력이 감소하지만 박리 성장과 출구 손상은 증가하는 방향을 보고했다. 최대 힘 및 출구 손상계수의 모사–시험 상대오차를 각각 8.75%, 4.2%라고 보고했지만, 원문 전체 비교 분모와 개별 오차 데이터는 not found. 이 수치를 우리 모델 허용오차로 사용하지 않는다.

[전이] 절단 전 C-SAM 또는 검증된 다른 검사로 초기 결함 위치와 면적을 측정하고, 초기 결함을 모델 상태에 포함한다. 전력·힘이 낮다고 자동 양품으로 분류하지 않는다. 결함 PTFE 형상 및 CFRP 섬유 구조와 EMC의 실제 초기 결함은 다르다. 직접 대응 결함 크기 분포·힘 감소율: not found.

### 2.2 공구 수명과 경로별 이력 계측의 실제 사례

Arhamnamazi, Aymerich, Buonadonna & El Mehtedi (2021), Polymers and Polymer Composites 29(9 suppl), S729–S740. https://doi.org/10.1177/09673911211023057 ; https://journals.sagepub.com/doi/full/10.1177/09673911211023057 ; https://iris.unica.it/handle/11584/321164

[실험] 탄소/에폭시 직물 적층판 2.1 mm, [0]6, 지름 6 mm 초경 드릴, 18,000 rpm 및 2400 mm/min, 특수 고정구를 사용한 592개 구멍 연속 시험. 힘은 Kistler 9765A 동력계로 계측하여 20 kSamples/s로 기록했다. Fig.4는 힘 이력, Fig.9–11은 표면 검사와 X-ray 손상 비교, Fig.12는 최대 추력과 박리 면적 관계를 제시한다. 해당 시험에서 약 100 N 아래는 손상이 작고 그 이상에서 박리 면적이 거의 선형 증가했다. 이 100 N은 해당 공구·시편·고정구 조건의 현상적 임계점이지 물성이나 패키지 임계하중이 아니다.

[실험/제한] Fig.10의 표시 데이터는 인접 일곱 관측의 평균으로 평활화되었다. 침투액 강화 X-ray의 필름 스캔은 47 pixel/mm이다(명목 픽셀 피치 1000/47=21.28 µm/pixel, 본 보고서의 산술 환산). 픽셀 피치는 실제 공간 분해능·확장불확도가 아니다. 실제 동력계 교정 불확도·개별 592개 힘/박리 CSV·각 구멍의 합불 판정 정수: not found. 보고된 광학 관측은 내부 박리 크기를 과소평가하므로 후술하는 관측 모델이 필요하다. 그림 전체 및 원자료 다운로드는 확인하지 못했다.

### 2.3 제안: 입력 계약에서 달라지는 항목

일반 조사에 이미 정의된 kerf, street, feed, RPM, 온도·냉각, 층·재료 및 불량 분모를 그대로 사용하되 아래 항목을 보완한다. 이 정의는 위 천공 사례 및 아래 세라믹·AM 계측에서 착안한 제안이다.

| 입력/관측 | SI 단위 | 추가로 보존할 측정 방법 및 조건 |
|---|---|---|
| 실제 cut section | m, m² | 등록된 top/mid/bottom 단면에서 두 벽 좌표, 치핑 마스크와 구분; 절단 전후 fiducial, 영상 축척 |
| 실제 feed 이력 v_f(t), tool angle | m/s, rad | 명령값이 아니라 실제 엔코더, 시작/정속/이탈 구간; 방향 전환 |
| 지지 변위 u_s, 하중 q | m, rad, N, N·m | 같은 시편 위치에서 힘·모멘트를 계측; 지그 눌림/측방 미끄럼/회전 구속에 대한 별도 컴플라이언스 |
| 남은 연결부 | m, 범주 | 절단 순서에 따라 topology와 자유단 거리 변경; 국소 브리지 두께·폭 |
| stack | m, Pa, 무차원 | 실제 층 두께/방향/재질, 계면 ID, 온도·수분·경화·잔류응력, 초기 결함 |
| 누적 공구 거리 L_w | m | 드레싱·교체 이력, 실제 wear 관측과 함께; 동일 RPM에서도 독립 변수 |
| 손상 | m, m², 무차원 | 폭, 깊이, 투영면적, 길이당 면적 분리. 정상 kerf와 칩 영역 혼용 금지 |
| 검사 | 범주 및 확률 | 검사기 ID, 축척, 측정 반복, LOD, 검사 불능, 크기별 hit/miss, 참값 확인 방법 |

기하 정의(제안): 정상 절단면의 왼쪽과 오른쪽 좌표를 y_L,y_R(m), 절단 진행 좌표를 s(m), 깊이를 z(m)로 둔다. w_k(s,z)=y_R−y_L, e=(y_L+y_R)/2−y_design. 수직 단면마다 기록하며 절단 후 테이프 확대 또는 풀림으로 바뀐 패키지 간격은 원래 kerf와 구분한다. 절단 거리 L=∫v_f dt(m), 특정 구간의 chip 면적 A_chip(m²) 및 Q_chip=A_chip/L(m)를 따로 저장한다. 평균 Q_chip만으로 최대 침입 깊이를 대신하지 않는다. 근거 및 전이의 한계: https://doi.org/10.1177/09673911211023057 ; https://doi.org/10.1016/j.dental.2023.04.001 ; https://doi.org/10.15480/882.15763 ; https://www.nist.gov/publications/enabling-modelers-test-their-simulations-against-rigorous-highly-controlled-additive .

## 3. (b) 지배 방정식: 힘-모멘트-지지 컴플라이언스, 치핑, 계면 박리

### 3.1 지지별 국소 응답과 임계 하중

[확립 조건부/제안] 균열 면적 A의 증가에 따른 탄성 포텐셜 에너지 감소를 사용하는 에너지 방출률의 일반 정의를 기존 모델의 다중 하중 버전으로 축약한다. CFRP/metal 천공의 토크 박리와 복합재의 C-ELS/ENF 시험에서 얻는 교훈을 사용한다. https://doi.org/10.1016/j.jmapro.2022.11.058 ; https://www.iso.org/standard/55357.html ; https://store.astm.org/d7905_d7905m-19.html .

$$
q=(F_x,F_y,F_z,M_x,M_y,M_z)^T,\quad u=C(A,s)q,\quad U=\tfrac12 q^T Cq.
$$

q의 처음 세 성분은 N, 뒤는 N·m, 대응 u는 병진 변위(m)·회전각(rad; 무차원). C는 국소 컴플라이언스 행렬이고 s는 여기서 지지/연결 상태이다. C의 각 성분 단위는 u_i/q_j. U(J). 선형 탄성, 준정적, 하중 제어, 실제 균열 면적 A(m²), 하중 경계와 나머지 상태를 고정한 미소 변화에서:

$$
G=\frac12 q^T\frac{\partial C}{\partial A}q,\qquad
G_{\rm crit}=G_c(\psi,T,\dot\delta,c,\text{interface ID}).
$$

G 및 G_c의 단위 J/m²=N/m. ψ는 혼합모드 지표(정의·기준길이 고정), T(K), 분리속도 δdot(m/s), c는 정의된 수분 질량분율. 열·경화 잔류응력은 하중 벡터로 무조건 대체하지 말고 별도 에너지 항 또는 일관된 오프라인 응답에 포함한다. 변위제어에서는 해당 경계에서 포텐셜 미분을 다시 유도한다. 큰 소성·동적 충돌·마찰 접촉 전환에서는 이 식의 준정적 가정을 검증해야 한다.

특정 국소 상태에서 q=P r (P[N], r의 힘 성분 무차원, 모멘트 성분 m)로 하중 비율을 고정한 경우 C_A=∂C/∂A라고 하면:

$$
P_{\rm crit}=\sqrt{\frac{2G_c}{r^TC_A r}}
$$

단, r^TC_A r>0, 고정된 mode mixity 등 전술 조건을 만족할 때. 단위는 N. 같은 P라도 r 또는 지지가 바뀌면 임계힘은 달라진다. P_crit의 패키지별 실측 범위 및 C_A: not found. 본 식은 에너지 미분에서의 유도이며 Ahn의 드릴 원식을 그대로 복제한 것이 아니다.

### 3.2 유리·치과 세라믹에서의 edge chipping: 하중 형태와 형상

Hirobe, Sato, Takato & Oguni (2023), International Journal of Fracture 243, 31–45. https://doi.org/10.1007/s10704-023-00720-z ; https://link.springer.com/article/10.1007/s10704-023-00720-z .

[실험 비교/제한] 소다석회 유리에 강구 충돌을 가한 edge chipping의 3차원 수치 연구. 저자들은 충돌체 형상, 속도, 가장자리 거리 조건을 바꾸어 균열 형상을 분석하고 기존 실험과 비교했다. 치핑 높이와 폭의 충돌체 형상 의존성이 달랐다. 이 연구의 서론은 기존 압입시험에서 임계힘 F와 가장자리 거리 d의 선형 관계와 d^(3/2) 관계가 모두 보고되었음을 명시한다. 따라서 한 지수로 전 산업의 절삭 손상을 고정하는 것은 부당하다. 충격과 다중 그릿 절단은 별도 현상이며 비교 모델이 직접 패키지 수율을 입증하지 않는다.

[제안] 독립적인 단일 그릿 또는 대표 압입 쿠폰에서 비교할 두 후보를 둔다.

$$
F_c(d)=k_1d\quad\text{또는}\quad F_c(d)=k_{3/2}d^{3/2}.
$$

d(m)는 국소 하중점과 가장자리 거리, F_c(N)는 해당 시험에서 치핑 발생 임계하중. k_1(N/m), k_3/2(N/m^(3/2)). 파괴인성 K_c(Pa√m)의 차원은 k_3/2와 같지만 무차원 기하계수를 별도 검증해야 한다. log(F_c/F_ref)=b+m log(d/d_ref)의 경우 m은 무차원 지수, F_ref,d_ref는 고정 기준 단위. 쿠폰군을 분리해 지수 m=1,1.5 혹은 적합된 값을 비교하고 임계힘 잔차(N), 최대 칩 깊이 잔차(µm)를 평가한다. 패키지용 k 또는 m: not found. 절단기 총 하중을 단일 그릿 힘에 대입하지 않는다.

Juri, Belli, Lohbauer, Ebendorff-Heidepriem & Yin (2023), Dental Materials 39(6), 557–567. https://doi.org/10.1016/j.dental.2023.04.001 ; https://www.sciencedirect.com/science/article/abs/pii/S010956412300091X .

[실험] 리튬 실리케이트 유리 세라믹에서 결정화 전후 소재 및 초음파 보조 다이아몬드 가공의 치핑을 SEM으로 평가했다. 일반 가공에서 결정화 전 소재가 결정화 소재보다 손상 깊이는 1.8배, 길이당 면적은 1.6배였으며, 저자들은 3 µm 진동 진폭의 시험에서 가장 작은 깊이를 관측했다. 가장 큰 세 손상 깊이의 평균·표준편차와 길이당 면적을 사용한 평가라는 점이 중요하다. 표본의 최악 쪽 요약량이지 전체 부품의 불량률은 아니다. 원래 시험의 개별 손상 원자료 및 확장불확도는 not found. 초음파 진폭이나 배율을 패키지 레시피로 전이하지 않는다.

### 3.3 계면 물성 식별과 실제 공정 이력: R-curve를 허용

[확립 조건부] 별도 시험에서 하중 P(N), 변위 δ(m), 컴플라이언스 C=δ/P(m/N), 시편 폭 b(m), 균열 길이 a(m)인 선형 탄성 하중 제어 쿠폰의 경우:

$$
G=\frac{P^2}{2b}\frac{dC}{da}.
$$

G(J/m²). 폭을 곱해 균열 면적 dA=b da를 얻는 가정이다. ISO 15114의 C-ELS는 유효 균열길이 접근을 채택하며, 단방향 CFRP/GFRP가 명시 적용 대상이다. ASTM D7905/D7905M-19는 단방향 복합재 Mode II ENF의 공개 범위를 규정한다. https://www.iso.org/standard/55357.html ; https://store.astm.org/d7905_d7905m-19.html . 이 규격의 시편 치수를 그대로 Cu/EMC에 적용하여 규격 준수라고 주장하지 않는다.

[제안] 쿠폰이 균열 성장에 따른 저항 증가(R-curve)를 보이면 G_c=R(Δa,ψ,T,c)를 저장한다. Δa(m), R(J/m²). 개시 인성 G_init과 성장 저항 G_prop을 별도 보존한다. 단일 값이 허용되는 조건은 선언된 검증 범위에서 단일 값과 R-curve 모델의 차이가 사전 허용오차 이하인 경우다. DCB-UBM 원자료는 섬유 브리징이 큰 시편의 사례로 이러한 차이의 중요성을 보여주나, EMC에 같은 브리징 함수를 강제할 근거가 아니다. Erives, Sørensen & Goutianos (2023), Composites Part A 165, 107346, https://doi.org/10.1016/j.compositesa.2022.107346 ; 데이터 https://data.mendeley.com/datasets/tck7k5257y/3 ; Data in Brief 설명 https://pmc.ncbi.nlm.nih.gov/articles/PMC10090237/ .

[제안] 선택적 bilinear cohesive law를 쓰는 경우, 단일 순수 모드에서

$$
T_{\max}=K_\delta\delta_0,\qquad G_c=\int_0^{\delta_f}T(\delta)d\delta=\tfrac12 T_{\max}\delta_f.
$$

T(traction)는 Pa, K_δ(Pa/m), δ_0,δ_f(m), G_c(J/m²), 0<δ_0<δ_f. 동일 G_c만으로 T_max와 K_δ를 식별할 수 없다. 독립 초기 강성·국소 분리 관측·파괴 하중을 함께 측정하며, 혼합모드·재하/제하·속도 의존은 이 단순 삼각형의 외부 조건이다. Špirk & Kalina (2026), Polymers 18(3), 309, https://doi.org/10.3390/polym18030309 ; Khazraei, Gheibi, Arjomandi & Googarchin (2026), Theoretical and Applied Fracture Mechanics, https://doi.org/10.1016/j.tafmec.2026.105691 . 식은 단일 모드의 삼각형 면적 정의로서 제안 구현이다.

### 3.4 이산시간 상태 갱신

[제안] 한 공장 틱 안에서도 실제 절단 경로의 구간을 나눠 하중 최대와 지지 변경을 놓치지 않는 event/substep을 둔다. 공정 물리 시간 Δt(s)는 공장 스케줄링 시간과 분리한다. 구간 k에서 Δl_k=∫v_f dt(m), 누적 공구 마모 거리 L_w,k+1=L_w,k+Δl_k, 드레싱 및 교체는 별도의 상태 전이다.

모서리 위험 r_b=F_local/F_c(거리, 상태) 또는 기존 K/K_c, 계면 위험 r_i=G/G_c. 모두 무차원. 피크 H_i,k+1=max(H_i,k,r_i,k). H≥1은 조건부 성장 개시 위험 표시일 뿐 곧바로 패키지 불량 판정이 아니다. 전진 균열의 실제 길이를 추적할 경우 아래는 시험 가능한 최소 경험 가설이다.

$$
a_{k+1}=\min(a_{\rm geom},a_k+\ell_0[\max(r_{i,k}-1,0)]^\gamma\Delta l_k/\ell_{\rm ref}).
$$

a와 a_geom, ℓ_0, ℓ_ref는 m, γ 무차원, r_i 무차원. a_geom은 적용 형상 상한, ℓ_ref는 고정 기준길이. 이 식은 순수 기하 노출에 따른 비가역 갱신 가설이다. ℓ_0,γ의 독립 계측값은 not found. 계면 성장 kinetics의 권위 있는 보편식으로 주장하지 않으며, 누적거리 의존 검증 전에는 비활성화한다. 시간 의존 성장, 진동 반복, 정지 상태의 균열성장은 별도 모델 필요. 구간 분할 시 동일 입력 history로 결과가 수렴하는지 확인한다. 2021년 공구 마모 이력 근거 https://doi.org/10.1177/09673911211023057 ; 선행 결함 효과 https://doi.org/10.1016/j.jmrt.2023.09.065 ; 유리의 형상별 하중 효과 https://doi.org/10.1007/s10704-023-00720-z .

## 4. (c) 2021–2026년 공개 수치 및 운영영역: 사용 가능한 것은 무엇인가

| 문헌/연도·venue | 수치 및 실험 조건 | 사용 가능 범위/금지 |
|---|---|---|
| Arhamnamazi et al., 2021, Polymers and Polymer Composites | 2.1 mm 탄소/에폭시; 6 mm 드릴; 18,000 rpm; 2400 mm/min; 592 holes; 약 100 N 손상 전환점. Fig.4, 9–12 | 공구 wear/추력/박리 응답의 예시. 패키지 100 N 임계값 금지. 독립 Gc 및 제품별 불량 분모 not found. https://doi.org/10.1177/09673911211023057 |
| Chen et al., 2023, JMRT | 3000 rev/min; 0.06 mm/rev; PTFE 선행 결함; 3축 힘·SEM. 저자 보고 힘/출구 손상 최대 상대오차 8.75/4.2% | 선행 결함 검증 필요성. 정확한 원시 시계열 및 오차 분모 not found; 패키지 기준값 금지. https://doi.org/10.1016/j.jmrt.2023.09.065 |
| Juri et al., 2023, Dental Materials | 일반 가공에서 결정화 전/후 손상 깊이 1.8배, 특정 손상 면적 1.6배; 3 µm 진폭 비교 | 재료와 경계에 따른 치핑 모형 비교. EMC 배율이나 냉각/진동 처방 금지. https://doi.org/10.1016/j.dental.2023.04.001 |
| Špirk & Kalina, 2026, Polymers 18(3),309, §2.5 및 Fig.8 | SikaPower 1277, GG200t 탄소 적층 양쪽 ENF 보; 0.5 mm/min, Zwick/Roell Z050; 파단 전 최대 힘 570–680 N; 모드 II 파괴에너지 1979–2816 N/m(=J/m²); 저자 산출 E_S 590–770 MPa | 독립 쿠폰 응답을 공정과 분리하는 사례. E_S는 논문 정의 확인 후 카드화할 파라미터, 보편 계면 강성 아님. 고속 절단·EMC에 수치 전이 금지. https://doi.org/10.3390/polym18030309 ; https://zenodo.org/records/18130892 |
| Khazraei et al., 2026, Theoretical and Applied Fracture Mechanics | AV138 에폭시 접착층 0.2–1.0 mm, DCB/ENF CBBM 산출 G_Ic 약 0.25 kJ/m², G_IIc 3.2→2.8 kJ/m²; SLJ 비교 | 두께별 물성과 혼합모드 구조 시험의 분리. 단위 환산하면 약 250 및 3200→2800 J/m². 출판 초록/공개 발췌 근거, 온도·속도·시편별 원자료 및 불확도 not found. https://doi.org/10.1016/j.tafmec.2026.105691 |

2026년 수송용 연구의 파괴에너지 범위는 각 연구의 특정 접착제와 시험 기하 조건에 관한 값이다. 실리카 충전 EMC와 실제 Cu 도금 계면의 파괴에너지 범위를 이 숫자로 확장할 수 없다. 특히 Špirk & Kalina의 ENF 보가 모두 탄소 적층재라는 사실과 차량 규모 적용 시뮬레이션이 실제 전복 시험의 독립 검증과 동일하지 않다는 점을 구분한다. 출처: https://doi.org/10.3390/polym18030309 ; https://pubmed.ncbi.nlm.nih.gov/41682017/ .

### 4.1 적용영역은 단순 min–max 박스가 아니다

[제안] 물성 영역 D_mat=(계면 ID, 표면처리, 층 두께, 온도, 수분, 속도, 혼합모드), 공정 영역 D_proc=(blade/fixture ID, 지지 topology, 실제 feed, RPM, 절입, 냉각, wear, 초기 결함), 계측 영역 D_obs=(장비, 검출능, 시편 전처리)로 분리한다. 실제로 검증한 조합의 합집합과 선언한 보간 규칙만 허용한다. 서로 다른 논문의 최소 feed와 최대 RPM을 합쳐 안전 박스를 만들지 않는다. 영역 경계에 대한 모델 검증 요구의 근거: FDA 2023, https://www.fda.gov/media/154985/download ; 다른 기계 및 wear의 분포 변화에 대한 실증적 동기: De Blasi et al., https://doi.org/10.1007/s10845-023-02087-3 .

새 EMC·표면처리, 기존 응답표에 없는 지지, 큰 박리/접촉 전환, 비선형 플라스틱 변형, 온도/분리속도 외삽, 급격한 blade 파손·마모, tape 미끄럼, 새로운 검사 설정에서는 unknown 또는 out_of_domain. 대상 제품의 수치 경계·독립 반복 오차는 not found. 사용자가 원하는 공정 속도를 입력했다고 모델 적용영역이 확장되는 것은 아니다.

## 5. (d) 실제 공개 측정 데이터·도표·계측 불확도

다음은 이번 관점에서 새로 찾은 데이터의 목록이다. 실측 형상과 계면 원자료는 서브모델 및 데이터 파이프라인에 쓸 수 있으나 실제 패키지 불량 정수를 대체하지 않는다.

| 공개 자료(저자, 연도, venue) | 파일/표/그림 위치와 측정 내용 | 불확도 및 사용 판정 |
|---|---|---|
| Rennpferdt, Bohne & Trieu, 2026-01-29, TU Hamburg TORE dataset v1 | 1 mm fused-silica wafer를 Disco DAD3350으로 여러 feed에서 절단. Keyence VK-X3000 백색광 간섭 프로파일러 측정. 저장소 Files의 data_raw.zip (24.28 MB), README.txt, README.pdf. https://doi.org/10.15480/882.15763 ; https://tore.tuhh.de/entities/product/21dd92af-fd07-45c9-b51d-159ccf2d8638 | 공개 절단면 높이/거칠기 원자료의 위치 확인. README/ZIP 내부 미확인으로 정확한 feed 목록, 절단 깊이/정상 kerf 좌표, 개별 높이 수치와 교정 uncertainty not found. 다층 패키지 단면·제품 불량률 아님. |
| Arhamnamazi et al., 2021, PPC | Fig.4 force-time, Fig.9–11 출입면과 X-ray 이미지 및 면적, Fig.12 force–area. 592 holes. https://journals.sagepub.com/doi/full/10.1177/09673911211023057 | 그림 위치와 본문 수치 확인, 원시점 미확보. 스캔 47 pixel/mm는 uncertainty가 아님. 592는 가공 수이지 불량 개수 아님. |
| Chen et al., 2023, JMRT | Fig.3 시험 설계, §4.2 힘/현미경/SEM, §4.3 출구 손상 평가. https://doi.org/10.1016/j.jmrt.2023.09.065 | 실제 비교 시험이나 원문 그림 및 개별 표본 raw/uncertainty not found. |
| Erives et al., 2023, Data in Brief 및 Mendeley dataset | 유리/에폭시 DCB-UBM, 공개 설명에 44 valid tests, load cell 최대 2 kN, extensometer 및 LVDT ±5 mm. Input data/DCB specimen and material data.xlsx; Raw data/Daisy_lab/*.asc, README.txt; 분석 J 및 변위. https://pmc.ncbi.nlm.nih.gov/articles/PMC10090237/ ; https://data.mendeley.com/datasets/tck7k5257y/3 | 최대 용량/범위는 정확도가 아님. 데이터 설명의 열 번호에 중복 표기가 있으므로 README 확인 전 자동 파싱 금지. 실제 센서 uncertainty not found. 계면 R-curve 모듈용. |
| Tu, Pascoe & Alderliesten, 2024, 4TU.ResearchData | 16층 CFRP, 6종 적층/초기계면 조건, ELS의 힘-변위, 박리 길이와 면적, AE events, J-integral R-curve. https://doi.org/10.4121/72B67FBB-DD92-41B0-8D16-BF7679DF01B0 ; https://research.tudelft.nl/en/datasets/mode-ii-delamination-test-results-for-unidirectional-and-multidir/ | 저장소 설명 확인; 세부 raw 파일명, 시편별 하중 이력, 측정 불확도 not found(아카이브 미열람). |
| Urcelay Oca, Jensen, Bak, Shakibapour & Lindgaard, 2024, Mendeley Data v1 | 풍력 탄소/유리 이종 계면의 준정적·피로 파괴, 별도 보의 flexural moduli, ANSYS mode-mixity 입력. https://data.mendeley.com/datasets/v23hnsnns2/1 | 독립 모듈러스와 계면 실험 구조가 적합한 예. 실제 파일 내부의 측정 불확도 not found. |
| Monticeli et al., 2025, D-STANDART/Zenodo v1 | DCB (Fibre Orientation effect) - Quasi-static Mode I.rar, ELS (Fibre Orientation effect)- Quasi-static Mode II.rar, MMB (Fibre Orientation effect) - Quasi-static Mixed-Mode.rar, Environmental Effect (Mode I delamination).rar, 각 시험 CHADA 메타데이터. https://doi.org/10.5281/zenodo.15049770 ; https://zenodo.org/records/15049770 | 환경/방향/모드별 비교의 구조. 공개 v1에는 새 버전 존재 안내가 있으므로 재사용 시 버전 고정. 개별 수치·기기 uncertainty not found(압축 내부 미확인). |
| Špirk & Kalina, 2025 dataset/2026 Polymers | Dataset_Polymers_SikaPower1277_Steel-CFRP.zip (7.1 GB): DCB, ENF, 인장, lap shear, hollow-beam bending 및 사진. 논문 §2.5 Fig.8 force–displacement. https://doi.org/10.5281/zenodo.18130892 ; https://doi.org/10.3390/polym18030309 | 계수 측정→구조 응답 비교의 후보. 7.1 GB 원자료 내부와 교정 증명서 not found. 제품 수준 불량 개수 아님. |

결손을 분명히 한다. [not found] 새 공개 몰딩 배열 동일 ID의 절단 전/후 raw cut section, 실제 package k/N, 측정된 기기 불확도를 한 자료 안에서 결합한 사례. [not found] 목표 제품에 필요한 blade-to-local load, 실제 지그의 동적 컴플라이언스, 초기 결함 분포, 불량 판정별 sensitivity/specificity. 기존 일반 조사에서 확인한 DFN 사례 이상의 직접 자료를 찾았다고 주장하지 않는다. 위 데이터의 숫자를 package ppm으로 재계산하지 않는다.

### 5.1 검사기는 관측 모델이지 파괴 상태가 아니다

ASTM E2862-23, “Standard Practice for Probability of Detection Analysis for Hit/Miss Data”, 공개 scope는 특정 비파괴시험 설정의 hit/miss 검출확률 분석과 검증을 다룬다. https://store.astm.org/e2862-23.html . [관행/전이] 항공 NDT식 결함 크기별 POD를 C-SAM/외관 검사의 별도 검증으로 가져온다. 유료 규격 본문 전체 준수 여부는 확인하지 않았다.

[제안] 실제 결함 크기 a(m), 검출 결과 D∈{0,1}, a_ref(m) 고정 기준길이에 대해:

$$
P(D=1\mid a,\text{setup})=\operatorname{logit}^{-1}(\beta_0+\beta_1\log(a/a_{\rm ref})).
$$

β_0,β_1은 무차원, a>0. 크기에 따른 단조 증가 가설은 β_1≥0. 독립 기준(희생 단면 또는 검증된 reference artefact)으로 hit/miss를 측정하고 non-defect 시험을 포함하여 위양성 확률도 얻는다. POD 곡선은 검사 설정에 종속된다. a90은 POD=0.90인 크기, a90/95는 95% 단측 하한 곡선이 0.90을 넘는 크기라는 별도 정의를 사용할 수 있으나 실제 C-SAM a90/95 수치는 not found.

잠재 실제 불량 B∈{0,1}, 검사 불량 D∈{0,1}, Se=P(D=1|B=1), Sp=P(D=0|B=0), p=P(B=1)라면 [확률의 전개]:

$$
q=P(D=1)=Se\,p+(1-Sp)(1-p).
$$

Se+Sp>1이고 Se,Sp가 동일 조건에서 독립적으로 알려진 경우 p=(q+Sp−1)/(Se+Sp−1). 각 확률 무차원. Se/Sp가 크기·lot·표면에 따라 변하면 단일 보정식이 성립하는지 검증한다. 샘플 변동으로 추정치가 [0,1]을 벗어날 수 있으므로 기계적 clipping으로 데이터 문제를 숨기지 말고 제약 우도와 불확도 구간을 사용한다. 보정 안 된 q를 진짜 신규 손상률이라고 보고하지 않는다. 광학/X-ray 차이의 실험 근거 https://doi.org/10.1177/09673911211023057 ; POD 방법의 근거 https://store.astm.org/e2862-23.html .

[제안] kerf의 경우 w=s_pix(n_R−n_L)이며 s_pix(µm/pixel), n(pixel). 독립 오차를 가정한 1차 전파:

$$
u_w^2=(n_R-n_L)^2u_s^2+s_{\rm pix}^2(u_{n_R}^2+u_{n_L}^2).
$$

u_w(µm), u_s(µm/pixel), u_n(pixel). 독립이 아니면 공분산 항 추가. 장비 교정, repeatability, registration, 단면 연마 및 마스크 경계 차이, 표본 대표성은 별도 항목이다. 여기서 47 pixel/mm 등을 u_w라고 치환하지 않는다. 직접 참고: 2026 Weaver et al.의 반복 단면 및 불확도 분석 사례 https://www.nist.gov/publications/enabling-modelers-test-their-simulations-against-rigorous-highly-controlled-additive .

## 6. 통계·머신러닝·운영연구·제어로 옮길 것

### 6.1 군집·드리프트·경제 비용

[제안] 신규 손상률은 선행 양품이며 절단 전후 판정 가능한 고유 package N개 중 새 불량 k개를 분모로 한다. 결측/검사 제외/분실을 함께 보고한다. 같은 cut 양쪽 패키지와 한 strip/lot의 공유 원인을 확률모델에 반영한다. 예로 lot 효과 b_l와 cut 효과 b_c를 둔 제한적 로지스틱 모델:

$$
p_i=\operatorname{logit}^{-1}(\theta^T z_i+b_{\mathrm{lot}(i)}+b_{\mathrm{cut}(i)}),\quad E[K\mid z,b]=\sum_i p_i .
$$

z_i는 무차원으로 정규화한 물리 위험, 지지 상태, 초기 결함, 마모량 등. θ,b 무차원. 패키지가 여러 cut에 노출되면 cut 효과를 사전 선언한 노출 함수 또는 다중 소속 구조로 합친다. 물리적으로 중복되는 결함은 불량 집계에서 한 번만 세며, 공유 원인은 시뮬레이터 시드에서 같은 잠재변수로 재현한다. θ와 군집분산의 독립 측정값: not found. 공구 순서에 따른 변화의 근거는 https://doi.org/10.1177/09673911211023057 이며 모델 식은 본 보고서 제안이다.

동일 크기 m_p개를 갖는 독립 군집 C개, 군집 내부 이진 관측의 공통 상관 ρ를 가정하면 합계 N=Cm_p에서 평균 분산의 독립표본 대비 배율은 1+(m_p−1)ρ, 유효 표본수 근사 N_eff=N/[1+(m_p−1)ρ]. 이는 공분산 합의 산술 유도로 균등 군집 가정에만 맞는다. strip 크기가 다르거나 cut 간 교차 의존성이 강하면 독립 lot/strip 수준으로 부트스트랩 또는 계층 모델을 사용한다. 이 근사를 희귀 불량의 exact binomial에 그대로 대입하지 않는다. 실제 ρ: not found.

경제 의사결정에서는 검출 실패와 잘못된 폐기를 분리한다. [제안] 후보 레시피 x에 대해 원/strip 단위 기대비용:

$$
J(x)=c_t t_{\rm cut}+c_w\Delta W+c_sE[K_{\rm scrap}]+c_eE[K_{\rm escaped}]+c_I N_{\rm inspect}.
$$

c_t(원/s), t_cut(s), ΔW는 정의한 공구 마모량(예: m의 wear), c_w(원/m), c_s,c_e,c_I(원/package). K_scrap 및 K_escaped는 상호 배타적으로 정의된 고유 패키지 개수, N_inspect는 검사 건수. 가용 비용·고객 품질한계 not found. 가설의 비용함수이므로 의료기기 규제나 NDT 표준에서 이 금액을 규정한다고 주장하지 않는다. 불량의 경제 가중치와 안전·고객 품질 하드 제약을 섞지 않는다. 근거가 되는 모델 위험·사용 목적 구분 https://www.fda.gov/media/154985/download ; 산업 최적화의 품질 제약 https://doi.org/10.1007/s10845-023-02087-3 .

### 6.2 2024 conformal risk control: 위험한 예측을 선별하는 보조층

Angelopoulos, Bates, Fisch, Lei & Schuster (2024), ICLR, “Conformal Risk Control”, §1.1 식 (3),(4). https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf .

[확립: 논문 조건부 정리] 교환가능하며 상한 B가 있는 비증가 손실 함수 L_i(λ)를 사용한다. λ가 커질수록 검사 대상으로 지정하는 범위를 확대하여 놓친 불량의 손실이 감소하도록 만들 수 있다.

$$
\widehat R_n(\lambda)=\frac1n\sum_{i=1}^nL_i(\lambda),\qquad
\widehat\lambda=\inf\{\lambda:\frac{n}{n+1}\widehat R_n(\lambda)+\frac{B}{n+1}\le\alpha\}.
$$

해당 정리의 적절한 연속성·교환가능성·달성 가능성 조건에서 E[L_{n+1}(λ_hat)]≤α. 손실과 α는 무차원. 공정에 제안하는 예: i를 독립 strip으로 하고 L_i=놓친 진짜 불량 수/진짜 불량 수, 진짜 불량이 0인 경우 0으로 정의, B=1. 전수 참값 또는 타당한 reference 표본이 필요하다. 이 정의로 얻는 것은 새 strip에 대한 평균 손실 위험이지 전체 패키지의 pooled FNR, 특정 lot의 최대 위험, 또는 매번 보장되는 불량률 상한이 아니다. 물리 계수 및 G_c를 학습하는 정리도 아니다. 데이터가 부족해 조건을 만족하는 λ가 없다면 가장 보수적인 동작(모두 검사/보류)이 필요하다.

Farinhas, Zerva, Ulmer & Martins (2024), ICLR, “Non-Exchangeable Conformal Risk Control.” https://proceedings.iclr.cc/paper_files/paper/2024/hash/de04896f011beff76c91e094f72727f4-Abstract-Conference.html . [최근 동향] 교환가능하지 않은 손실 및 관련도 가중을 연구한다. [제한] 공구 wear의 변화, 재료 변경, 새로운 검사기의 분포 변화가 자동으로 해결된다는 의미가 아니다. 우리 데이터에서 가중 규칙·shift bound·교환가능성의 실증은 not found. 기본 운영은 lot/기계/재료별 캘리브레이션 분리와 새 영역에서 보류다.

### 6.3 산업 제어의 safe contextual BO와 제약의 한계

De Blasi, Bahrami, Engels & Gepperth (online 2023; Journal of Intelligent Manufacturing 35, 885–903, 2024). https://doi.org/10.1007/s10845-023-02087-3 ; https://link.springer.com/article/10.1007/s10845-023-02087-3 . [실험] 공업용 강재/톱날 교정기의 edge control에 안전 contextual 최적화를 적용했다. 공구 마모나 기계별 차이를 context로 취급하고 지역 근사·데이터 폐기 등을 사용했다. 톱날을 교정하는 기계이지 패키지를 절단한 실험은 아니다.

Fiedler, Menn, Kreisköther & Trimpe (2024, arXiv preprint로 확인), “On Safety in Safe Bayesian Optimization.” https://arxiv.org/abs/2403.12948 . [제한/논쟁] SafeOpt류의 구현에서 GP 신뢰구간을 휴리스틱으로 정하면 이론적 안전보장이 사라질 수 있으며, RKHS norm bound 등의 가정이 실제 적용에서 중요하다고 분석한다. 실제 패키지 절단 안전 제어 검증: not found.

[제안] 먼저 물리적으로/실험적으로 승인된 D_safe를 고정하고 그 안에서만 최적화한다. g_j(x,c)≤0인 품질·장비 제한을 두고 검증된 확률모델이 제공하는 상한 U_j(·)가 모두 0 이하인 후보만 평가한다.

$$
\min_{x\in D_{\rm safe}}J(x,c),\quad U_j(x,c)\le0\ \forall j,\quad
U_j=\mu_j+\kappa_j\sigma_j.
$$

c는 blade wear·stack/lot 등 context, μ_j,σ_j는 해당 제약의 단위(예: µm, pp 또는 N), κ_j는 무차원. 이 식은 GP 등의 검증된 상한을 사용할 수 있다는 운영 제안이지 κ=2가 자동으로 안전을 보장한다는 주장이 아니다. 고속 피크·관측 지연·동적 파손으로 인해 평균 제약이 만족되어도 실제 위반이 생길 수 있다. 승인된 레시피/기계 interlock을 유지하고 공장 틱 사이 위험 발생에 별도 중단 규칙을 둔다. D_safe, κ, 실제 비용값 및 안전성 실측: not found.

## 7. (e) held-out 검증: 다른 산업에서 실제로 운영하는 방식

### 7.1 NIST AM Bench의 교훈: 측정 팀과 모델 팀 분리

Levine, Lane, Becker et al. (2024), Integrating Materials and Manufacturing Innovation 13, 598–621. https://doi.org/10.1007/s40192-024-00372-4 . NIST AM Bench 2022는 블라인드 모델링 제출 138세트를 실제 in-situ/ex-situ 측정과 비교했다고 보고한다. 이는 적층 제조 성과이지 패키지 절단 정확도 수치가 아니다.

NIST AM Bench 2025는 2025-08-29 제출 마감 및 challenge-specific 결과표를 지정했다. https://www.nist.gov/ambench/am-bench-2025-measurements-and-challenge-problems . Weaver, Deisenroth, Redford, Mekhontsev, Young, Lane & Levine (2026), 2026 ASPE-euspen Summer Topical Meeting, 위치별 반복 단면과 기계 파라미터·단면 계측 불확도를 정량화한 시험을 기술한다. https://www.nist.gov/publications/enabling-modelers-test-their-simulations-against-rigorous-highly-controlled-additive . 이 구조를 절단선 시작/중앙/끝과 남은 연결부 상태마다 반복 측정하도록 옮긴다. 최신 데이터 목록 https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance .

[제안] 측정 담당자만 진짜 결과를 보며, 입력 공개 시각, 결과 봉인, 물성·코드 해시, 단위, 비교량, 평가 코드, 사전 허용오차를 고정한다. 공개 답안을 읽은 사례는 과거 블라인드 시험으로 소급 주장하지 않는다.

### 7.2 실제 공개 자료를 활용하는 계층형 검증 후보

| ID | 입력/이력 | 출력·오차 | 사전 허용오차 결정 및 상태 |
|---|---|---|---|
| Adj-V0 코드 검증 | 고정 q, 선형 C(A)=C0+A C_A인 합성 예제, 지지 변경 없고 G_c 일정. q와 C는 SI로 생성한 인공 값; 동일 history를 시간 구간만 분할 | G(J/m²), a(m), 복원 전후 상태 및 사건 순서 | 분석해와 차분 수렴을 기준으로 수치 오차 예산 사전 설정. 물리 validation 아님. |
| Adj-V1 복합재 계면 | Erives DCB-UBM input.xlsx 및 raw .asc, 시험 담당자가 moment ratio 한 그룹과 모든 반복을 holdout으로 봉인. 나머지 그룹으로 보정. 시간/하중/두 모멘트 및 시편기하 history를 공개하고 최종 개구/저항 곡선을 숨김 | 정규/전단 개구(mm), J 또는 R(J/m²), 균열개시 하중(N), 시편별 RMSE·bias | 설계 사용 목적에서 ΔG/Δδ 예산 설정, load cell/변위 uncertainty 확인 후 결과 봉인 해제. 선택 그룹의 정확한 moment ratio, specimen IDs 및 actual timestamp raw는 미열람으로 not found. 데이터 위치 https://data.mendeley.com/datasets/tck7k5257y/3 . |
| Adj-V2 가공 형상 | TUHH 1 mm silica, DAD3350, VK-X3000, feed level 중 하나 및 반복 cut을 봉인, 나머지로 응답 보정. README에서 실제 feed, blade, 절입, 시간/길이, 단면 좌표와 기준면을 확인 | 같은 측정면의 높이 맵 z(s,u) (µm), Sa 또는 명시한 거칠기(µm) | 실제 instrument uncertainty와 사용 목적 기준 고정. feed/시간 전체 history, z-map 원시 내용 및 허용오차 not found. raw archive 위치 https://doi.org/10.15480/882.15763 . Kerf 위치나 제품 defect count가 없으면 해당 항목 검증 불가. |
| Adj-V3 새 패키지 | 아래 별도 프로토콜, 독립 로트/공구 이력/지지 상태 | kerf, 칩, 박리, 진짜 신규 불량률 및 검사 오류 | 목표 제품 전용 검증. 실제 측정 및 사전등록 미수행. |

위 Adj-V1/V2는 데이터셋 후보와 명시적 분할 계획이지 이미 수행된 held-out 결과가 아니다. 파일 미열람 때문에 정량 수치 입력을 확인하지 못했다. 공개 자료를 새 모델 구현자가 보지 않은 holdout으로 운영하는 경우에도 측정 담당자가 사전에 선택을 고정해야 한다.

### 7.3 새 패키지의 실제 held-out 계약 — 이웃 분야에서 달라지는 내용

[제안] 기본 레시피와 별도의 승인된 경계조건 레시피를 기존 제조 규격에서 선정한다. 기존 보고서의 일반적인 스트립 블라인드 프로토콜에 추가할 비교는 동일 stack·blade·feed에서 지지 연결 순서만 바꾸는 팔 및 동일 지지에서 wear 또는 선행 결함 상태가 다른 팔이다. 초기 결함을 만들기 위해 실제 제품을 임의로 손상시키지 않으며, 승인된 연구용 쿠폰 또는 자연 발생 분류를 사용한다. 근거: https://doi.org/10.1016/j.jmapro.2022.11.058 ; https://doi.org/10.1016/j.jmrt.2023.09.065 ; https://doi.org/10.1177/09673911211023057 .

입력 history의 구체적인 형식: 하나의 실험 케이스는 같은 stack/fixture ID의 새 스트립을, cut A부터 cut B까지 이송하는 기록이다. t0=접촉 전, t1=진입, t2=정속 시작, t3=지지 브리지 단절, t4=정속 종료, t5=이탈, t6=다음 cut 시작; 각 시각을 encoder의 초 단위로 기록한다. feed는 t0~t1 접근/정지, t1~t2 실제 가속, t2~t4 실제 feed profile, t4~t5 감속/이탈, t5~t6 위치 이동으로 구분한다. t3 이벤트 전후 C_A 및 국소 r_i를 별도로 계산하고, force/torque 기록과 blade wear를 봉인한다. 각 cut의 (t,x,y,z,F_x,F_y,F_z,M_x,M_y,M_z,N,Q,T,p_vac,remaining bridges)와 재료 쿠폰 카드, pre-cut C-SAM map, 실제 stack 단면을 입력으로 한다. 실제 t0~t6의 수치, feed, 센서 교정 및 기하값은 현재 not found; 이것은 실험 계약이며 숫자를 임의로 생성한 가짜 실측 사례가 아니다. 비교 팔은 실제 장비 승인 영역 안에서 담당자가 선정한다.

예측을 먼저 봉인한다. 사전 지정 위치와 단면 깊이에서 w_k, e, c_max(µm), 계면 A_delam/A_ref(%), cut별 신규 손상 위험, 패키지별 I 또는 확률 p_i, 예상 신규 불량 수 Σp_i를 제출한다. 측정팀은 사전 상태와 사후 상태를 등록한 검사, 무작위 단면과 위험 층화 단면을 확보한다. 층화 추정 시 알려진 포함확률 π_i>0를 보존하며 예시 가중 불량률은 Σ(I_i/π_i)/Σ(1/π_i), 분모가 전체 대응 양품의 확률 표본인 경우. 선택이 불명확한 희생 단면만으로 전체 수율을 평가하지 않는다.

오차: 동일 측정 지점의 e_j=ŷ_j−y_j, RMSE=sqrt(Σe_j²/n), n은 유효 paired 지점 수. 폭/깊이는 µm, G는 J/m², 힘 N, 토크 N·m, 실제 신규 불량률과 예측의 절대차는 100|Σp_i/N−k/N| pp. 동일 참값 N개의 확률 예측 Brier=Σ(p_i−I_i)²/N(무차원). 숨겨진 lot의 검사 POD 오차와 물리 손상 예측 오차를 따로 낸다.

### 7.4 허용오차를 먼저 고르는 방법: FDA 2023 위험 기반 모델 신뢰성

FDA (2023-11-17 문서 표기; 2021-12-23 draft), “Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions”, §V–VI 및 Appendix 1–2. https://www.fda.gov/media/154985/download ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions . [관행/권위 지침] 관심 질문, context of use, 모델 위험 및 증거 수준을 연결하는 지침이다. 물리·기계론 모델에 관한 비구속 권고이며 standalone ML은 그 적용범위에 포함되지 않는다. 의료기기 규정이 반도체 공정의 법적 요구라고 전이하지 않는다.

[제안] 허용오차는 세 가지 예산으로 미리 고른다.

1. 제품의 가장 작은 중요 치수/칩 여유 또는 결정 차이 D_eng(µm), 공정에서 모델이 사용할 수 있는 몫 f_model(0~1)을 품질팀이 정하고 τ_w=f_model D_eng.
2. 의미 있는 공정 수율 차이 Δ_decision(pp)와 검사 false negative의 고객 한계, 경제 비용을 정하여 τ_p와 위험 상한 α를 결정한다. 공정 모델 오차가 레시피 순위를 뒤집지 않도록 결정 여유 내에서 정한다.
3. 모델 수치 수렴 및 측정의 결합 불확도 u_diff를 계산한다. 불확도가 허용오차보다 큰 시험은 결과를 보기 전에 계측 개선 또는 불확정 판정을 선언한다. τ 값의 실제 제품 규격과 uncertainty budget은 not found.

예시 합격 규칙(제안): 연속 관측에서는 |bias|+U_diff≤τ, U_diff는 같은 물리량 단위의 선언한 coverage 불확도. 개별 치수에 대한 계약이라면 평균 bias가 아니라 각 지정 최대오차 또는 꼬리 오차를 적용한다. 수율은 사전 정의한 독립 lot/strip 군집에 대한 예측–실측 차이의 신뢰구간 전체가 [−τ_p,+τ_p] 안에 들어오는지 확인한다. 결함 발생 확률의 허용치와 오차 동등성의 허용치를 구분한다. 관측 후 τ를 늘리거나 보고할 endpoint를 고르는 것은 금지한다. 이 식은 FDA가 정한 패키지 규격이 아닌 우리의 계약이다. AM Bench의 시험 구조 https://doi.org/10.1007/s40192-024-00372-4 ; FDA 신뢰성 지침 https://www.fda.gov/media/154985/download .

## 8. 2021–2026년 동향과 확립/관행/논쟁 판정

| 시기 | 새 근거와 현상 | 이 보고서의 판정 |
|---|---|---|
| 2021 | 복합재 천공에서 장기 wear와 내부 X-ray 박리 비교. https://doi.org/10.1177/09673911211023057 | 실험; 검사 층과 마모 상태의 독립성 채택 |
| 2022–2023 | 적층 금속 지지로 억제되지 않는 토크 박리, 선행 결함의 하중/손상 역방향 사례. https://doi.org/10.1016/j.jmapro.2022.11.058 ; https://doi.org/10.1016/j.jmrt.2023.09.065 | 실험; 단일 힘·지지 강성·저전력 규칙 기각 |
| 2023 | 의료 모델 신뢰성 지침 확정, 유리·치과 소재 치핑 비교, NDT hit/miss 표준. https://www.fda.gov/media/154985/download ; https://doi.org/10.1007/s10704-023-00720-z ; https://doi.org/10.1016/j.dental.2023.04.001 ; https://store.astm.org/e2862-23.html | 관행·실험; 목적별 승인 및 검사 관측모델 |
| 2024 | 공개 ELS/풍력 계면 자료, AM Bench 결과, conformal risk control 및 안전 BO의 이론 한계. https://doi.org/10.4121/72B67FBB-DD92-41B0-8D16-BF7679DF01B0 ; https://data.mendeley.com/datasets/v23hnsnns2/1 ; https://doi.org/10.1007/s40192-024-00372-4 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2403.12948 | 조건부 통계 보장; drift시 자동 승인 금지 |
| 2025–2026 | D-STANDART 자료, 차량 접착 모델 쿠폰 및 구조 비교, silica 절단 표면 raw dataset, AM Bench의 위치별 계측. https://doi.org/10.5281/zenodo.15049770 ; https://doi.org/10.3390/polym18030309 ; https://doi.org/10.1016/j.tafmec.2026.105691 ; https://doi.org/10.15480/882.15763 ; https://www.nist.gov/publications/enabling-modelers-test-their-simulations-against-rigorous-highly-controlled-additive | 독립 검증 및 공개 계측의 사례. 실제 package-level yield 승인 근거로는 불충분 |

[확립] 역학 에너지 미분·기하 정의·조건부 통계 정리를 올바른 단위와 가정에서 쓰는 것. [관행] 독립 쿠폰 계수, 측정기 설정별 POD, 블라인드 입력/출력 분리, 위험이 높은 사용에 엄격한 증거. [논쟁/제한] edge toughness의 지수, 단일 G_c와 R-curve 선택, 지지 효과의 방향 및 강도, conformal 교환가능성, GP 안전상한, 통계가 물리적 제어 안전을 대체할 가능성. 이들은 같은 대상 조건의 독립 비교로 판단한다.

## 9. 공통 엔진에 넣을 구현 계약 (제안)

기존 package_singulation_mechanical_v0를 덮어쓰지 말고 신규 실험 capability를 별도 버전으로 추가한다.

- A: load_response_card: geometry/fixture topology, force/moment 좌표계, C(A) 또는 오프라인 응답표, 온도/속도/결함 적용영역 및 추적 URL.
- B: fracture_card: 시험 종류, mode, thickness, load/displacement history, precrack, R-curve 또는 traction-separation, 독립 강도와 인성 및 상관/불확도.
- C: observation_card: 검출 장비, 크기별 POD/위양성, calibration, 좌표 정합, 참값 기준, 검사 가능 면적.
- D: yield_card: 신규 불량 분모, lot/cut 상관, 비용함수, 보정 집합·held-out 집합 및 data version.
- E: credibility_gate: context_of_use, valid_domain, input_missing, code_verified, material_validated, cut_validated, yield_validated, authorization, prediction hash.

상태 저장/복원 시 국소 피크, 이미 손상된 길이·면적, 검사 전 잠재 상태, blade wear, 지지 graph, 공유 난수 상태를 복원하고 동일 history로 상태 재현성을 시험한다. 아직 계수가 not found인 카드는 null과 원인으로 기록한다. 가상의 숫자로 검증됐다고 표시하지 않는다. 승인 단계는 기하/상태 replay → 독립 물성·하중 → 대표 절단면 → 제품 수율과 관측 오류 → 최적화 허용이다. 본 조사에서 코드 구현 및 실험은 하지 않았고 명명·단계 분리는 제안이다. 기반 근거: https://www.fda.gov/media/154985/download ; https://doi.org/10.1007/s40192-024-00372-4 ; https://doi.org/10.1007/s10845-023-02087-3 .

## 10. 최종표 — 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경 권고 | 출처 URL (원문 전체 주소) |
|---|---|
| 지지별 힘·모멘트 응답과 토크 박리 경로를 추가 | https://doi.org/10.1016/j.jmapro.2022.11.058 |
| 선행 결함을 몰딩에서 전달하고 힘 감소를 양품 신호로 단정하지 않음 | https://doi.org/10.1016/j.jmrt.2023.09.065 |
| 마모 누적거리, 내부와 표면의 검사 차이, 경로별 힘 피크를 독립적으로 추적 | https://doi.org/10.1177/09673911211023057 |
| 가장자리 거리·하중 형상별 치핑 모델과 최대 침입/면적 지표를 분리 | https://doi.org/10.1007/s10704-023-00720-z ; https://doi.org/10.1016/j.dental.2023.04.001 |
| mode별 독립 쿠폰 시험 및 R-curve/층 두께에 따른 유효 영역 정의 | https://www.iso.org/standard/55357.html ; https://store.astm.org/d7905_d7905m-19.html ; https://data.mendeley.com/datasets/tck7k5257y/3 ; https://doi.org/10.1016/j.tafmec.2026.105691 |
| 공개 raw 자료를 서브모델 검증에만 사용; 계면 수치와 양산 수율을 혼용하지 않음 | https://doi.org/10.15480/882.15763 ; https://doi.org/10.4121/72B67FBB-DD92-41B0-8D16-BF7679DF01B0 ; https://data.mendeley.com/datasets/v23hnsnns2/1 ; https://doi.org/10.5281/zenodo.15049770 ; https://doi.org/10.5281/zenodo.18130892 ; https://doi.org/10.3390/polym18030309 |
| 실제 잠재 불량과 검출 결과 분리, 검사기 크기별 POD 검증 | https://store.astm.org/e2862-23.html ; https://doi.org/10.1177/09673911211023057 |
| 절단/스트립 단위 holdout, 단면 반복, 사전 허용오차와 승인 목적 고정 | https://doi.org/10.1007/s40192-024-00372-4 ; https://www.nist.gov/ambench/am-bench-2025-measurements-and-challenge-problems ; https://www.nist.gov/publications/enabling-modelers-test-their-simulations-against-rigorous-highly-controlled-additive ; https://www.fda.gov/media/154985/download |
| 보조 검사 위험 통제는 교환가능성 및 손실 정의 검증 후에만 적용 | https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/de04896f011beff76c91e094f72727f4-Abstract-Conference.html |
| 공정 최적화는 검증 영역과 실제 장비 제약을 우선, 외삽/GP 휴리스틱 자동 승인 금지 | https://doi.org/10.1007/s10845-023-02087-3 ; https://arxiv.org/abs/2403.12948 |
| 새로운 직접 패키지 raw 단면+불량 정수+계측 uncertainty가 확보되기 전 절대수율 승인 보류 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S117/webgpt.md ; https://www.fda.gov/media/154985/download ; 신규 직접 자료 not found |
