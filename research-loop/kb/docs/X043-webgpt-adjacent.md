---
id: X043-webgpt-adjacent
question_id: X043
domain: semiconductor-processes
source: webgpt-adjacent
title: 웨이퍼·패키지 열변형 이력
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #20 — 열 이력을 반영한 변형 예측이 없으면 후공정의 이송·정렬 실패를 물리적으로 설명하기 어렵다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X043 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X043 추가 연구 보고서 — 이웃 분야에서 배우는 열기계 휨 모델의 상태 식별, 축약, 전이 검증 및 위험 판정

조사 기준일: 2026-11-28. 대상: TAKT의 전공정 웨이퍼·박막 및 후공정 다이·패키지의 가열, 냉각, 층 추가·제거, 지지 해제에 따른 휨과 잔류 곡률. 관점: 항공우주·자동차용 복합재 성형, 금속·고분자 적층 제조, 열 작동 소재, 유리 열처리, 시스템 식별·실험계획, 물리 제약 기계학습, 운영연구·통계적 위험 관리.

## 0. 조사 방법, 기존 보고서와의 관계 및 결론

기존 일반 보고서(읽은 버전 blob SHA 877d95c26227d26ad3ba6c1f811ceb0b6fc60d0b): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md . 이 보고서에서 이미 다룬 반도체 물성표, Stoney/Timoshenko/CLT 유도, Prony 수치적분, 반도체 실측 사례 및 기본 판정 계약은 재조사하지 않는다. 이번에는 기존 보고서에 없던 이웃 분야의 실험·방법·데이터를 우선하며, 아래 식은 기존 CLT 커널을 확장하거나 반증하기 위해 필요한 것만 기재한다.

시드 재확인:
- Pallavi Praful, Chris Bailey, Frontiers in Electronics 5(2024 권호), 2025-02-03 공개, 종설: https://www.frontiersin.org/journals/electronics/articles/10.3389/felec.2024.1515860/full . 측정·이론·수치해석·AI/ML의 포장 휨 분류를 확인했다. 종설의 모델 성공 사례를 독립 검증 증거로 중복 계상하지 않는다.
- Meng-Kai Shih, Yu-Hao Liu, Calvin Lee, C. P. Hung (2023), Materials 16(12), 4291: https://pmc.ncbi.nlm.nih.gov/articles/PMC10304058/ ; https://doi.org/10.3390/ma16124291 . 방열판 압축 및 열사이클의 FCBGA 솔더 신뢰성 연구이다. 열사이클 시험 조건은 -40~125 °C, 유지/램프 각각 15분이나, 휨 검증은 언더필 경화 직후 150 °C를 무응력 기준으로 둔 실온의 하부면 비교이다. 전체 사이클의 휨 검증이 아님을 확인했다. 출판사 발췌 https://www.mdpi.com/1996-1944/16/12/4291 및 기관 서지 https://researchoutput.ncku.edu.tw/en/publications/reliability-evaluation-of-board-level-flip-chip-package-under-cou/ .

방법: 일반 웹 검색 후 Springer 공개 본문, NIST 공식 데이터·챌린지 설명, ETH 원논문 PDF 텍스트, 저자 arXiv 출판후 원고, 학회 공식 프로시딩, 출판사 공개 초록·본문 발췌를 대조했다. Deep Research 미사용. PMC·PubMed 직접 접속 일부는 CAPTCHA, Elsevier·Wiley 본문 일부는 403, ETH PDF 그림 스크린샷은 cache miss였다. 따라서 일부 논문은 공개 검색 발췌 수준이며, 그림 좌표를 읽었다거나 원시 데이터·FE 덱을 내려받아 실행했다고 주장하지 않는다. 이 문서의 not found는 이 검색에서 확인하지 못한 것이며 존재하지 않는다는 뜻은 아니다. 전 분야의 체계적 문헌고찰이나 2026년 전체 출판물의 완전한 포괄은 아니다.

표기: **[확립]** 일반적인 수학·물리 결과 또는 해당 논문이 직접 측정한 사실(일반화하지 않음); **[관행]** 특정 산업의 실무 모델링 방법; **[조건부]** 검증된 범위에 한하는 결과, 연구 제안, 논쟁 또는 모형 선택에 따른 차이; **[제안]** 본 보고서의 TAKT용 설계·수식 유도·시험 계약. 논문이 보고한 수치와 자체 검산을 구분한다.

### 0.1 이웃 분야의 증거가 바꾸는 결론

기존의 자유 적층판 CLT + 온도의존 Maxwell/Prony 커널을 유지한다. 그러나 이웃 분야를 근거로 다음을 더 강하게 요구한다.

1. **균질 적층판을 정답으로 간주하지 않는다.** 명목상 균질한 단방향 섬유 적층판도 두께 내부의 섬유분율 비대칭으로 실측 곡률이 생겼고, 미세구조를 반영한 CLT도 과대예측했다. 따라서 재료 ID와 평균 두께뿐 아니라 두께 내부의 비대칭 고유변형률 및 독립 계측 여부를 기록한다. Diaz & Baur (2025), Additive Manufacturing 102,104749: https://doi.org/10.1016/j.addma.2025.104749 .
2. **곡률을 상태로 오인하지 않는다.** 접착·경화·금형·압력의 이력이 다른 두 물체는 관측된 형상이 비슷하더라도 다음 지지 해제 시 다르게 변형될 수 있다. 층별 내부변수와 경계조건의 이력을 보존한다. Liu, Sinke, Dransfeld (2025), Applied Composite Materials 32,173–198: https://doi.org/10.1007/s10443-024-10266-5 .
3. **축약 모델의 전이 한계를 시험으로 결정한다.** 금속 적층 제조의 고유변형률법은 빠르지만 특정 시편에 보정한 텐서의 형상 전이가 제한됐고, 열과정을 남긴 block dump가 더 나은 전이를 보였다. Markovic et al. (2026), Progress in Additive Manufacturing: https://doi.org/10.1007/s40964-026-01860-z .
4. **실측 변위와 독립 잔류변형률을 동시에 숨긴 검증 대상으로 만든다.** NIST AM Bench 2022는 CAD, 공정조건, 변형, 회절에 의한 잔류탄성변형률을 별도 제공한다. https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.18434/mds2-2711 .
5. **실험 횟수보다 식별에 필요한 입력 다양성을 확보한다.** 냉각률·hold·지지 해제·두께·층 순서가 서로 다른 실험을 설계하고, 식별되지 않는 계수는 고정하거나 불확실 상태로 남긴다. Gevertz & Kareva (2024), npj Systems Biology and Applications 10,2: https://doi.org/10.1038/s41540-023-00325-1 .
6. **AI는 물리 상태방정식 또는 FE 가속에 한정하고, 실제 취급 판정은 별도의 검증·위험 계약을 따른다.** Masi & Stefanou (2023), JMPS 105245: https://doi.org/10.1016/j.jmps.2023.105245 ; Angelopoulos et al. (2024), ICLR: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; NASA-STD-7009B (2024): https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

[제안] 이웃 분야의 역할은 반도체 재료 수치를 대체하는 것이 아니라 **검증 전략과 실패 반례를 제공하는 것**이다. 서로 다른 소재의 곡률이나 강도를 보편적 허용값으로 옮기지 않는다.

## 1. 다른 산업에서 동일한 문제가 어떻게 나타나는가

| 분야 | 대응되는 물리/의사결정 문제 | TAKT에 이전할 것 | 이전하면 안 되는 것 | 출처 |
|---|---|---|---|---|
| 항공우주·자동차용 열경화 복합재와 금속-복합재 성형 | 성형, 경화, 금형 해제 후 치수 변화(spring-back/spring-in) | 경화도, 금형 접촉, 하중 해제, 두께 실측, 복수 응답 | 탄소섬유·금속판의 방향별 강성 및 금형 허용값을 Si/EMC로 대입 | https://doi.org/10.1007/s10443-024-10266-5 |
| 연속섬유 고분자 적층 제조 | 내부 층 비대칭으로 nominally symmetric plate의 냉각 휨 | 단면 계측에 기반한 두께 방향 유효 물성 구역화; 균질화 반증 | 프린터 토출 경로와 섬유 방향/층두께를 wafer geometry로 직접 환산 | https://doi.org/10.1016/j.addma.2025.104749 |
| 금속 LPBF | 가열·용융·냉각·층 활성화 후 지지 제거와 잔류응력 | 고유변형률 축약의 적용범위, 독립 잔류변형률 + release 변위 시험 | 용융·상변태·금속 점소성 또는 LPBF 열원을 에폭시 모델과 동일시 | https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.18434/mds2-2711 |
| 열 작동 이중층·소프트 액추에이터 | 가열·냉각의 가역 곡률, 비선형 온도의존 변형 | 가역 대조군, 같은 온도 반복·회복 시간, 부호 있는 곡률 비교 | 분자 구조 변화에 의한 특수 열수축 계수를 일반 CTE로 대입 | https://doi.org/10.1002/advs.202102077 |
| 유리 강화 | 표면·내부의 비균일 냉각과 잔류응력 | 표면·하부 열전달과 냉각 공간 비균일성이 무시 가능한지 검사 | 유리의 구조 완화 상수 또는 공기제트 조건을 wafer에 이전 | https://doi.org/10.1016/j.compstruc.2022.106757 |
| 약동학/시스템 생물학 | 제한된 시간 측정으로 내부 상태·계수 식별 | profile likelihood, 정보량 기반 실험 선정 | 해당 ODE·노이즈·파라미터 수치를 기계 물성으로 이전 | https://doi.org/10.1038/s41540-023-00325-1 |
| 구조역학·물리 AI | 내부변수와 재료 구성식의 축약 및 시간 일반화 | 자유에너지/소산 제약과 연속시간 내부변수 | 모사 데이터로 학습한 네트워크를 실측 검증으로 인정 | https://doi.org/10.1016/j.jmps.2023.105245 ; https://doi.org/10.1016/j.compstruct.2025.119718 |
| 운영연구·통계 | 제한 비용 내 실험, 모델 승격, 허용 위험에 따른 의사결정 | 제약 최적화, 모델 사용목적별 검증, abstain/보류 | 평균 예측오차나 비용 절감으로 물리·취급 실패를 상쇄 | https://doi.org/10.1007/s00158-023-03504-0 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |

## 2. 항공우주 복합재에서 얻는 추가 실험 설계와 두께 효과

### 2.1 경화도, 지지 해제, 측정 길이: 재료의 자연상태와 장비 상태를 분리

Shichen Liu, Jos Sinke, Clemens Dransfeld, “Experimental Characterisation of Cure-Dependent Spring-Back Behaviour of Metal-Composite Laminates in a Hot-Pressing Process”, Applied Composite Materials 32,173–198 (2025; online 2024-09-14), 공개 본문 §2–3: https://link.springer.com/article/10.1007/s10443-024-10266-5 .

[확립: 해당 실험] 150×40 mm 초기 시편에 0.5 mm Al 2024-T3 또는 stainless steel 304L과 명목 0.18 mm 유리섬유-FM94 또는 0.15 mm 탄소섬유-MTC510 prepreg를 사용했다. 금형 공정은 2 °C/min 가열, 4 °C/min 냉각, 표준 경화 조건 120 °C 및 6 bar이며 조건별 적어도 세 시편을 시험했다. 원곡률 반경 50 mm인 성형 형상에 대해 측정 현 길이가 달라지면 플랜지의 영향이 들어오므로 60 mm를 선택했다. 완전 경화 뒤 알루미늄계 spring-back 비율 0.09–0.15, 스테인리스계 0.08 미만을 보고했다. Fig.15의 단면은 경화 전 명목 두께와 경화 후 두께가 다름을 보이며, Fig.19–21은 온도·hold·경화도·압력의 영향을 다룬다. 출처: https://doi.org/10.1007/s10443-024-10266-5 .

[확립: 논문의 지표, 본 보고서에서 기호 변경] 원호의 길이가 보존되고 상수 곡률을 갖는 구간을 가정한다.

$$
R=\frac{L^2+4d^2}{8d},\qquad K_{\rm sb}=1-\frac{R_0}{R}=1-\frac{\kappa}{\kappa_0}.
$$

L [m]은 측정 현 길이, d [m]는 sagitta, R_0,R [m]는 각각 금형 초기 및 해제 후 반경, κ [m⁻¹]=1/R, K_sb [1]은 무차원 spring-back 비율. d가 0이면 곡률은 0으로 정의하며 반경은 무한대로 취급한다. 이 식은 논문 Eq.(7)–(9)의 원호 기하 관계이고 wafer의 signed bow/warp 정의가 아니다. 출처: https://link.springer.com/article/10.1007/s10443-024-10266-5 .

[검산] R_0=0.050 m이므로 κ_0=20 m⁻¹. 해당 알루미늄계 K_sb 범위에서 같은 원호의 해제 후 κ=(1−K_sb)κ_0=17–18.2 m⁻¹이다. 이는 보고된 비율에서 환산한 수치이지 독립 직접 계측값이나 패키지 허용치가 아니다. 출처: https://doi.org/10.1007/s10443-024-10266-5 .

[제안] 공정 스냅샷에 지지 전·지지 중·해제 직후·해제 후 경과시간을 구분한다. 척 고정 상태의 평평한 w≈0을 응력 0으로 기록하지 않는다. 실제 경화 후 접착층 두께가 주어진 경우 명목 CAD 두께 대신 그 값을 쓰되, 나중에 얻을 측정을 공정 이전 입력으로 누출시키지 않는다. 고정 상태의 하중·반력은 자유 상태에 전이하지 않지만 내부응력과 고유변형률은 전이한다.

경화 속도 모델의 하나의 후보는 이 논문의 식(2)와 같은 형태이다.

$$
\dot q=k_0\exp[-E_a/(R_gT)]q^m(1-q)^n,\quad
q(t)=q(0)+\int_0^t\dot q(s)\,ds .
$$

q [1] 경화도, k_0 [s⁻¹] (차원 없는 q를 쓰는 경우), E_a [J/mol], R_g [J/(mol K)], T [K], m,n [1]. 초기 q=0에서 자기촉매항만으로는 반응이 시작되지 않을 수 있으므로 독립 DSC 초기상태 또는 실제 수지에 적합한 별도 반응항을 사용한다. 실험 논문 Table 2 및 Fig.3–4는 해당 수지의 경화 파라미터 및 공급사 유변학(2 °C/min)을 제공하는 후보이다. Table 2의 수치 셀은 이번 웹 추출에서 직접 확인되지 않아 not found로 둔다. EMC 전이 계수는 not found. 출처: https://link.springer.com/article/10.1007/s10443-024-10266-5 .

### 2.2 수분·시간·층별 계측의 분리

Erik Hörberg, Malin Åkermo, Stefan Hallström (2021), “Moisture effect on shape distortions of curved quasi-isotropic prepreg composite laminates”, Composites Part A 145,106361. L형 carbon/epoxy, 두께 1–12 mm, 90 °C·95% RH 가속 흡습 시험에서 수분에 따른 형상 변화가 경화의 열·화학 수축에 따른 spring-in과 비슷한 차수로 관측되었다. 공개 초록 확인: https://doi.org/10.1016/j.compositesa.2021.106361 ; https://www.sciencedirect.com/science/article/pii/S1359835X21000853 . 이 값을 얇은 반도체 박막의 수분효과 크기로 간주하지 않는다.

Sandeep Chava, Sirish Namilae (2021), Composites Part A 145,106368, “Continuous evolution of processing induced residual stresses in composites: An in-situ approach”: 경화 중 치수변화를 계측하고 DMA의 온도의존 탄성률과 조합한 잔류응력 추정 접근을 제시했다. 잔류응력은 구성식을 거친 계산값이지 치수 센서가 직접 응력을 측정한 것이 아니다. https://doi.org/10.1016/j.compositesa.2021.106368 .

Shuwei Huang, Junjie Zhang, Yanan Ke, Bohong Gu, Baozhong Sun (2024), Composites Communications 47,101875, FBG로 일방향 탄소섬유/에폭시의 경화·열사이클 이력을 관찰, 첫 열사이클 Tg 근방의 잔류변형률 완화 및 방향성을 보고했다. https://doi.org/10.1016/j.coco.2024.101875 . Johannes Wiedemann et al. (2022), Composite Structures 297,115967은 수지 상태 변화 중 FBG와 적층재의 결합이 바뀌는 탓에 절대변형률 기준이 모호해질 수 있음을 지적했다. https://doi.org/10.1016/j.compstruct.2022.115967 . 두 연구의 센서 오차 범위, 완전한 데이터 파일은 이번 검색에서 not found.

[제안] 수분과 경화수축을 곡률의 임의 보정항으로 넣기 전에 같은 온도·기하·지지 조건에서 건조/흡습 시편 또는 다른 경화도의 독립 쿠폰을 비교한다. 수분 상태 c를 질량 기준으로 정의할 때

$$
c=(m_{\rm wet}-m_{\rm dry})/m_{\rm dry},\quad
d\epsilon^{h}=\beta_h dc.
$$

m [kg], c [kg/kg 건조재료], β_h [1/(kg/kg)]이며 수분 방향성은 별도 텐서화한다. 수분 변화가 질량손실·경화 휘발 등과 함께 일어나면 이 질량차를 물만의 질량으로 해석하면 안 된다. 해당 형상·재료의 β_h와 흡습 동역학은 독립 측정 전 not found. 이웃 분야의 실험 설계 근거는 https://doi.org/10.1016/j.compositesa.2021.106361 .

### 2.3 가장 중요한 균질화 반례: 얇은 연속섬유 적층재

Mateo Diaz, Jeffery W. Baur (2025), “Warpage of thin additively manufactured continuous fiber thermoset composites”, Additive Manufacturing 102,104749. 공개 원논문 초록 및 Data availability: https://www.sciencedirect.com/science/article/pii/S2214860425001137 ; https://doi.org/10.1016/j.addma.2025.104749 .

[확립: 실측] 140 °C 최대 경화온도에서 0.3 °C/min으로 무구속 냉각한 단방향 적층재의 횡방향 곡률 크기는 적층 수 n=1에서 8 m⁻¹, n=8에서 1 m⁻¹였다. 균질층 CLT의 예측은 두 경우 모두 0이었다. 단면 광학현미경으로 두께 방향 섬유 체적분율 변화를 계측하여 microstructure-informed CLT를 계산한 결과 n=1에서 26 m⁻¹, n=8에서 약 0.6 m⁻¹였다. 대칭 cross-ply는 거의 평평했으나, 비대칭 cross-ply에서는 층간 박리 때문에 예측된 saddle이 온전히 관찰되지 않았다. 박리 없는 얇은 경우(n≤4, 약 0.24 mm/layer) 실측은 두 근사 예측 사이에 대체로 놓였다. 원시 데이터는 요청 방식으로 공개 CSV not found. 위 숫자의 공통 출처: https://doi.org/10.1016/j.addma.2025.104749 .

| 적층 수 | 실측 곡률 크기 [m⁻¹] | 균질 CLT | 미세구조 CLT | 균질 절대오차 [m⁻¹] | 미세구조 절대오차 [m⁻¹] |
|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 0 | 26 | 8 | 18 |
| 8 | 1 | 0 | ~0.6 | 1 | ~0.4 |

[계산] 표의 오차는 출판사 초록의 수치를 빼서 계산한 것이며, 상대오차의 분모는 실측 곡률 크기이다. n=1에서 균질 모델 100%, 미세구조 모델 225%; n=8에서 균질 100%, 미세구조 약 40%. 미세구조 모델이 언제나 오차를 줄이는 것은 아니라는 정량 반례다. 동일 자료의 n=1/n=8 곡률 비는 실측 8, 미세구조 모델 약 43.3. 따라서 예측 곡률의 두께 순서가 맞더라도 스케일 전이는 실패할 수 있다. 근거 수치: https://doi.org/10.1016/j.addma.2025.104749 . 이것은 냉각 데이터에 대한 발표값 비교이지, 본 보고서에서 가열곡선에 새로 적합하고 냉각을 독립 예측한 실험이 아니다.

[제안] nominal layer를 하나의 균일한 Q(T)로 모델링하기 전, 코팅·필러 침강·RDL 패턴·경화 진행 등 두께 방향 차이를 확인한다. 필요한 때만 층 내부 구역으로 분할한다. 반도체의 특정 필러분율 경사나 미세구조 계수의 독립 측정값 not found. 연속섬유의 직교이방성을 EMC의 물성에 직접 대입하지 않는다. 박리가 관측되면 완전접착 모델은 즉시 적용범위 밖이며, 층 추가만으로 맞추려 하지 않는다.

## 3. 적층 제조의 축약법과 독립 공개 벤치마크

### 3.1 열이력을 생략하는 고유변형률법은 언제 유효한가

Patrik Markovic, Catrin Mair Davies, Joe Kelleher, Christian Leinenbach, Edoardo Mazza, Ehsan Hosseini (2026-07-27), “Residual stress prediction for laser powder bed fusion parts: a critical assessment of inherent strain and block dump modelling strategies”, Progress in Additive Manufacturing. 공개 본문 §2–4 및 Supplementary information: https://link.springer.com/article/10.1007/s40964-026-01860-z .

[확립: 논문의 비교] Hastelloy X LPBF 시편에서 cantilever 해제 변위와 neutron diffraction 잔류응력으로 두 축약법을 비교했다. IS(inherent strain)는 층 묶음을 순차 활성화하고 보정된 방향별 수축을 넣는 방법이며 열해석을 생략한다. Block dump는 층 묶음 활성화와 열전도 및 온도의존 기계 응답을 남긴다. 해당 조건에서는 후자가 형상 전이에서 더 나았지만 계산 비용 및 물성 입력 요구가 컸다. 두 방법 모두 묶음 층 두께에 민감했고, 묶음 두께를 줄이는 것만으로 동일 해로 수렴하지 않았다. 공정조건은 레이저 125 W, 스캔 속도 700 mm/s, hatch 70 µm, 물리 층 30 µm, 층간 스캔 방향 90° 회전, 기판 예열 없음이다. 보정값·연산시간의 정확한 표 숫자는 이번 추출에서 확인하지 않아 not found. 출처: https://doi.org/10.1007/s40964-026-01860-z .

[관행/조건부] 금속 제조의 IS는 특정 제조 레시피 전체의 비가역 변형을 하나의 고유변형률 텐서로 대체하는 유용한 종점 모델이지만, 가열과 냉각 중간 및 변경된 레시피의 곡률을 요청받으면 같은 수축 텐서를 재활용할 근거가 부족하다. 본 사례의 형상 전이 한계와 층 묶음 민감도가 직접 근거다. 반대로 block dump가 실측에 더 가까웠다는 사실을 모든 wafer 열해석에서 보장하는 것은 아니다. https://doi.org/10.1007/s40964-026-01860-z .

[제안] 엔진에 세 가지 model capability를 명시한다.

| 모델 | 허용되는 사용 | 금지하는 사용 |
|---|---|---|
| Endpoint-IS: 고정된 공정의 보정 고유변형률 | 같은 검증 레시피에서 동일한 최종 경계조건의 변위 screening | 가열·냉각 중간, 램프율/경화 조건·두께의 무검증 외삽 |
| State-CLT: 온도 의존 내부변수 + 자유판 평형 | 검증된 공간 균일성·구조 범위의 공정 경로 및 저장·복원 | 접촉, 박리, 큰 변형 모드가 발생한 제품의 자동 합격 |
| Zoned/shell/3D reference: 공간 열-구조 결합 | 구역·접촉·큰 변형/비선형 재료, 축약법 반증 및 가속 모델 학습 | FE 결과만으로 생산 실측 합격 선언 |

근거: https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.1016/j.addma.2025.104749 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 . Endpoint-IS는 상태 보존 엔진의 대체재가 아닌 속도-정확도 비교용 기준 팔이다.

### 3.2 구성식부터 분리 검증하는 좋은 선례

P. Markovic, P. Scheel, R. Wróbel, C. Leinenbach, E. Mazza, E. Hosseini (2024), “Cyclic mechanical response of LPBF Hastelloy X over a wide temperature and strain range: Experiments and modelling”, International Journal of Solids and Structures 305,113047. https://doi.org/10.1016/j.ijsolstr.2024.113047 ; ETH 공개본 https://doi.org/10.3929/ethz-b-000692696 ; https://www.research-collection.ethz.ch/server/api/core/bitstreams/99e1b02d-09e3-4a9f-868e-a933b772375a/content .

[확립: 실험·적합] 등온 순환응답 22–1000 °C로 온도의존 점소성 Chaboche 모델을 보정하고, 비등온 200–1000 °C의 별도 out-of-phase 열기계 반복 시험으로 예측을 평가했다. Fig.10 및 Table 4는 온도의존 파라미터 함수 및 적합값, Fig.11–12는 등온 순환응답, §5는 비등온 검증, 부록/보충자료는 consistent Jacobian 및 UMAT를 다룬다. 원문 텍스트에서 확인했으며 PDF 그림 스크린샷 요청 실패로 곡선 수치화는 하지 않았다. 논문의 물성은 금속 HX에 한정된다. 정확한 함수별 계수·단위는 Fig.10 및 Table 4, 해당 함수 정의를 함께 추출해야 하므로 이번 보고서에서는 옮기지 않는다. 반도체 폴리머에 적용 가능한 그 계수: not found. https://doi.org/10.1016/j.ijsolstr.2024.113047 .

[제안] 이 사례의 유용한 점은 온도별 독립 재료시험에서 파라미터를 먼저 확정하고, 변화하는 온도·변형률의 경로로 검증했다는 **실험의 분리**이다. 기존 X043의 DMA/TMA/DSC 선행 전략에 다음을 더한다.
- 독립 coupon의 등온 relaxation/creep 및 열팽창 실험으로 재료 함수를 먼저 등록한다.
- 다음 독립 재료 시험은 비등온 heating–hold–cooling과 인장/굽힘 하중을 조합해 constitutive path를 검증한다.
- 그다음 패키지 heating만으로 초기 유효 고유변형률 등 최소 nuisance 변수를 맞춘다.
- 패키지 냉각, 다른 두께, release 변위, 다른 램프를 일절 재적합 없이 시험한다.

Hastelloy X의 Chaboche 모델은 소성 근거가 있는 금속에만 검토할 것이고, Si/EMC/PI에 통째로 적용하지 않는다. 재료별 구성식과 구조 평형을 분리하는 architecture는 https://doi.org/10.1016/j.ijsolstr.2024.113047 및 https://doi.org/10.1007/s40964-026-01860-z 에서 근거를 얻는다.

### 3.3 NIST AM Bench 2022: 공개 데이터와 실험 계약의 구조

NIST, AMB2022-01, https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; 결과/챌린지 https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results ; 공식 원자료 DOI https://doi.org/10.18434/mds2-2711 ; 카탈로그 https://catalog.data.gov/dataset/am-bench-2022-residual-elastic-strain-residual-stress-and-part-deflection-measurements-for ; 데이터 연결 안내(2026년 확인) https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance .

[확립: 공개 명세] IN718 브리지의 길이 75 mm, 높이 12 mm, 폭 5 mm, 다리 7 mm, 기판 100×100×12.5 mm. STEP/STL 형상, 공정·계측 조건을 제공한다. CHAL-AMB2022-01-RS(내부 잔류탄성변형률)와 -PD(부분 절단 후 변위)를 별도로 정의한다. 변위는 δ_i=z_i,cut−z_i,initial이며 6개 ridge에서 비교한다. 동일 좌표에서의 절단 전후 차를 직접 정의하는 것이 핵심이다. 출처: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems .

Maxwell Praniewicz, Jason Fox, Jared Tarr (2023), “Part Deflection Measurements of AM-Bench IN718 3D Build Artifacts”, Integrating Materials and Manufacturing Innovation, CMM으로 부분 분리 후 변위 측정: https://doi.org/10.1007/s40192-023-00310-w ; https://www.nist.gov/publications/part-deflection-measurements-am-bench-in718-3d-build-artifacts .

Thien Phan, Hazar Șeren, Amlan Das, Peter Ko, Kelly Nygren, Lyle Levine (2025), Integrating Materials and Manufacturing Innovation 14,14–24, 에너지 분산 싱크로트론 XRD로 2248개 위치에서 두 직교방향 탄성변형률을 측정하고 불확도를 평가하여 모형 제출값과 비교했다. https://doi.org/10.1007/s40192-024-00388-w .

| 자료 | 공개 수준 확인 | TAKT 적용 |
|---|---|---|
| 입력 CAD 및 공정 | 챌린지 본문에서 STEP/STL 디렉터리와 스캔 전략 연결 확인: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems | CAD→영역/지지→해제 이벤트 및 좌표계 연결 시험 |
| 잔류탄성변형률·응력·절단 후 변위 | 데이터 카탈로그의 파일 목록 및 공식 DOI 확인: https://doi.org/10.18434/mds2-2711 | 복수 물리 출력·독립 계측과 불확도 시험 포맷 |
| 회절 및 CMM 측정 논문 | https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.1007/s40192-023-00310-w | 형상만으로 보이지 않는 잔류 상태 검증 |
| 2026 Hastelloy X FE 참조 | Markovic et al. Supplementary files 2–10 .inp 및 11–12 .for, 보충 PDF 1 확인: https://link.springer.com/article/10.1007/s40964-026-01860-z | 외부 Abaqus FE 연결 및 모델 승격의 재현 후보 |
| 반도체 가열·냉각 곡률/패키지 두께 계측 | AM Bench는 금속 브리지 데이터이므로 해당 목적의 직접 데이터 not found | 반도체 시험 별도 필요 |

[한계] 이번 조사에서는 실제 다운로드·원자료 수치 추출·ABAQUS 실행·라이선스 또는 UMAT 호환 확인을 하지 않았다. 2026 논문은 보충 FE 입력파일·서브루틴을 공개했으나 실측 원자료는 저자 요청 방식이다. 기존 보고서의 “반도체 공개 실행 덱 not found”를 뒤집지 않는다. 공개된 것은 이웃 분야의 FE 참조 후보이다.

## 4. 단순한 선형 적층판에서 상태공간·열구배·모드 선택으로

### 4.1 최소 모델과 숨은 응력 상태: 평형의 영공간

[확립: 기존 CLT/직접 유도] 단위 폭당 막력 및 굽힘모멘트는 두께 좌표 z에 대한 응력 적분이다. 기존 보고서의 선형 열기계 평형을 다음과 같이 쓴다.

$$
K_{\rm ABD}(T,q,h)\,u
=\binom{N_{\rm ext}}{M_{\rm ext}}+\sum_i\int_{z_i^-}^{z_i^+}
\binom{I}{zI}\,[\bar Q_i\epsilon_i^*-\ell_i]\,dz,\quad
u=\binom{\epsilon_0}{\kappa}.
$$

u는 면내 기준 변형률 [1]과 곡률/공학적 twist [m⁻¹] 6성분, K_ABD는 A,B,D의 6×6 강성 블록, N_ext [N/m], M_ext [N], z,h [m], I는 3×3 항등행렬, Q̄ [Pa]는 plane-stress 축약 강성(점탄성 증분에서는 algorithmic stiffness), ε_i* [1]는 고유변형률, ℓ_i [Pa]는 이력 응력항이다. 자유 판의 외력·외모멘트는 0이다. 기존 유도 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md ; 기초 출처 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf .

[직접 유도] 기하 중심 z=0의 균일 두께 H에서 다음 스칼라 응력 분포를 생각한다.

$$
\delta\sigma(z)=s\left[(2z/H)^2-\frac13\right],\quad -H/2\le z\le H/2.
$$

s [Pa] 임의 응력 스케일. 적분하면 ∫δσ dz=0, 대칭 때문에 ∫zδσ dz=0이다. 원래 응력에 δσ를 더해도 합력·합모멘트는 변하지 않는다. 따라서 동일 곡률·평형에서 보이지 않는 자기평형 응력 성분이 존재할 수 있다. 실제 적층에서 가능한 δσ는 재료 구성식·제조 이력·호환성의 추가 조건을 만족해야 하며 이 예제는 존재 가능한 관측 영공간을 보이는 수학적 예시이지 실제 wafer 응력 프로파일이 아니다. 지지 해제·층 제거·서로 다른 완화시간에서 그 영공간이 이후 곡률에 영향을 미칠 수 있음을 시험해야 한다. 실험 근거는 AM Bench의 독립 잔류변형률과 release 변위 https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.1007/s40192-024-00388-w .

### 4.2 내부 상태 및 재시작 계약

[제안] 연속시간의 상태와 공정 이벤트를 분리한다.

$$
\dot x=f(x,T,\dot T,c_{\rm env},b;\theta),\quad
0=F_{\rm mech}(u,x,T,h,b),\quad
y=g(u,x,b)+v,
$$

$$
x(t_e^+)={\cal R}_e(x(t_e^-),u(t_e^-),m_e),\qquad
u(t_e^+)={\rm SolveEq}(x(t_e^+),T,h(t_e^+),b(t_e^+)).
$$

x에는 층별 Maxwell 내부변형률/응력, 경화도 q [1], 화학·흡습·소성 고유변형률 [1], 활성화 시 자연상태, 필요시 층별 실제 온도 [K]가 포함된다. θ는 독립 물성, b는 구속·지지·접촉 등 경계조건, c_env는 수분·환경 입력, h는 층 두께 벡터 [m], y는 곡률/높이/반력 계측, v는 측정오차, t_e [s]는 물리 이벤트 시각, m_e는 이벤트 메타데이터, R_e는 층 추가·삭제/지지 변화에 따른 상태전이 함수이다. 기존 층의 상태를 임의로 초기화하지 않는다. 새 층의 무응력 온도·자연 형상·고유변형률·접착 기준을 한 가지 일관된 기준으로 초기화한다. 이력 상태와 이벤트를 분리하는 접근의 근거: https://doi.org/10.1016/j.jmps.2023.105245 ; https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.1007/s10443-024-10266-5 .

| 공정 시작 직전 입력 계약 추가 | 획득/분류 | 누락 시 조치 |
|---|---|---|
| 실제 층두께와 두께 방향 유효물성 분할 | 단면·프로파일·기존 제품 추적, 관측 전/후 시각 구분 | 명목만 있으면 공차 시나리오; 구역 물성 not found이면 균질 가정 표시 |
| T_sf 또는 birth 자연상태, 접착 시 q 및 층 경계 | 제조 이력, 쿠폰 변형률·경화도 | 단일 평탄 온도로 전체 응력 상태 단정 금지 |
| 이전 θ와 내부 상태 x, 상태의 관측 가능 여부 | 독립 재료 시험, snapshot 및 추정 공분산 | unknown이면 초기 상태 범위로 시작; 정확한 이전 상태 복원이라고 표시 금지 |
| 실제 제품 T(t), 상·하면 온도, 가열/냉각률, hold | 계측 또는 검증된 열모델 | 온도만 있는 시간 미상 자료로 τ 식별 금지 |
| 지지 하중·위치·방향, 지지 전/후 형상 및 반력 | CAD, 계측, 상태 이벤트 | 자유판과 접촉 결과를 별도 기록 |
| 곡률 지도, 측정 ROI/반경/부호/시간, 장비 간격 | 자유 상태 광학 계측 및 실제 장비 공차 | 안전 관련 입력 not found이면 합격 판정 보류 |

표는 설계 제안으로, 출처는 https://doi.org/10.1007/s10443-024-10266-5 ; https://doi.org/10.1016/j.addma.2025.104749 ; https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.1016/j.coco.2024.101875 .

### 4.3 온도 구배: 유리 열처리 및 금속 제조에서 옮길 교훈

A. Iglesias, M. Martinez-Agirre, I. Torca, I. Llavori, J.A. Esnaola (2022), “Numerical methodology based on fluid-structure interaction to predict the residual stress distribution in glass tempering considering non-uniform cooling”, Computers & Structures 264,106757. 공기제트 배치와 비균일 냉각을 포함하는 계산을 다루고, 잔류응력 분포에 제트 구성이 중요함을 보고했다. 출판사 발췌 https://doi.org/10.1016/j.compstruc.2022.106757 . 수치 모델의 유효 온도·두께 조건 전체 및 원시 실측 not found. 이를 실제 wafer의 냉각 경계조건에 대한 직접 증거로 사용하지 않는다.

[제안/직접 유도] 1차 열모델에 상·하부 최소 두 개의 열 용량 노드를 둘 수 있다. i번째 노드에 대해

$$
C_i\dot T_i=\sum_j G_{ij}(T_j-T_i)+G_{ib}(T_b-T_i)+P_i .
$$

C_i [J/K]는 질량×비열, G [W/K]는 열전달 컨덕턴스, P [W]는 가열·반응열 등 순입력. 기계 평형에 필요한 것은 공기 설정온도가 아니라 각 적분점의 T_i(t) 및 필요시 z 방향 보간이다. 온도균일 가정의 영향은

$$
Bi=\frac{h_c L_c}{k_{\rm th}},\quad Fo=\frac{a_{\rm th}t}{L_c^2},\quad
a_{\rm th}=\frac{k_{\rm th}}{\rho c_p}
$$

로 정성 screening할 수 있다. h_c [W/(m² K)] 대류계수, L_c [m] 명시한 특성길이, k_th [W/(m K)] 열전도율, ρ [kg/m³], c_p [J/(kg K)], a_th [m²/s]. 본 보고서는 보편적 Bi/Fo 숫자 경계를 선언하지 않는다. 같은 재료라도 한쪽 척 접촉·비대칭 가열이면 구배의 굽힘 효과가 남을 수 있기 때문이다. 검증된 상하온도차 또는 모델의 온도구배 민감도에서 승격 기준을 정한다. 근거: https://doi.org/10.1016/j.compstruc.2022.106757 ; https://doi.org/10.1007/s40964-026-01860-z .

[직접 유도] 단일 자유 균질 등방 판이 일정 α [K⁻¹]이고 선형 두께온도 T(z)=T_m+G_T z(구배 G_T [K/m])를 갖는다면, ε0=α(T_m−T_ref), κ=α G_T (두 면내 방향, 기존 ε=ε0+zκ 부호 convention)로 응력 없는 열 고유변형을 만족시킨다. 평균온도만 쓰는 모델은 이 κ를 0으로 예측한다. 예제의 α·G_T는 물성값이 아니라 기호다. 온도구배가 있을 때의 단위시험으로 채택하고 실제 다층 구조에는 ABD 적분을 사용한다. 기초 평형 출처 https://ntrs.nasa.gov/api/citations/19950009349/downloads/19950009349.pdf .

### 4.4 가역 대조군 및 형상 모드 반례

Michael Leveille et al. (2021), “Directional, Low-Energy Driven Thermal Actuating Bilayer Enabled by Coordinated Submolecular Switching”, Advanced Science 8(23),e2102077. 정렬 CNT층과 DBCOD polymer 이중층이며 SEM에서 CNT 0.1 µm, polymer 14 µm. Fig.3a는 1.4 cm 필름의 원호 곡률 1/R과 oven 온도(실온~65 °C)의 가열·냉각 데이터를 보여주며, Fig.3b는 반복 가열/냉각 사진, Fig.S4는 램프, Fig.S5는 각 setpoint에서의 시간 변화이다. 25→55 °C에서 약 6.4 mm 변위 보고. 연구의 설명은 특수 분자 전이에 의한 열수축과 가역 변형이고, 낮은 온도에서의 작은 차이는 수분 회복 시간과 관련된 가능성이다. https://doi.org/10.1002/advs.202102077 ; https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/advs.202102077 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8655216/ . 원시 곡률 배열 not found, 공개 그림/검색 발췌만 확인.

[조건부] 가역적인 비선형 변형도 있다는 점이 중요하다. 곡선의 비선형성만 보고 점탄성 히스테리시스를 강제하지 않는다. 특수 작동 소재이므로 이 결과를 반도체 CTE나 relaxation rate로 옮기지 않는다.

Vishrut Deshpande, Oliver Myers, Georges Fadel, Suyi Li (2021), Composites Science and Technology 211,108871: 비대칭 점하중을 받는 bistable laminate의 snap-through 과정 곡률 및 형상 변화를 다룬다. https://doi.org/10.1016/j.compscitech.2021.108871 . Zhimin Zhang, Chungang Lou, Yong Liang, Diankun Pan (2024), Composite Structures 329권 여부는 이번 검색에서 확정하지 못함, article 117654: clamp-clamp 경계의 hybrid laminate 안정 형상과 snap-through를 FE 및 실험으로 비교했다. https://doi.org/10.1016/j.compstruct.2023.117654 . 이 사례의 경계가 자유 wafer와 동일하지 않으며 정량 전이 한계 not found.

[제안] 열-구조 비선형 해의 총 퍼텐셜을 Π(a) [J], 형상 모드 좌표를 a [m] 또는 정의된 무차원 좌표라 하면 안정한 평형 후보는 ∇_aΠ=0 및 제약 허용방향의 Hessian 양의 정부호 조건으로 판정한다. 이 조건은 보존적·준정적 문제의 국소 안정성 검사이며 점탄성의 모든 동적 안정성을 보장하지 않는다. 복수 국소 최소 또는 snap-through가 나타나면 단일 κ(T)로 형상을 결정하지 않는다. 큰 회전·접촉·박리에서 작은 변형 CLT를 기각하고 shell/3D로 승격한다. 근거: https://doi.org/10.1016/j.compstruct.2023.117654 ; https://doi.org/10.1016/j.addma.2025.104749 .

## 5. 시스템 식별과 통계: 독립 측정, 관측 가능성 및 최적 실험 계획

Jana L. Gevertz, Irina Kareva (2024), “Minimally sufficient experimental design using identifiability analysis”, npj Systems Biology and Applications 10,2. 약동학/약력학 모델에서 시간별 계측 조합이 파라미터를 실질적으로 식별하는지 profile likelihood로 분석하여 최소 충분 실험설계를 연구했다. 논문은 수학적 접근의 폭넓은 적용 가능성을 제안하지만 이 방법을 wafer에 실제 검증한 것은 아니다. 공개 본문 Methods 및 실험 예제: https://www.nature.com/articles/s41540-023-00325-1 .

### 5.1 단일 가열곡선에서 무엇이 식별 불가능한가

[직접 유도] 탄성 이중층의 선형화된 관측식을

$$
\kappa(T)=c_h\{ \Delta\alpha(T-T_{\rm sf})+\epsilon_b\}
$$

라 두자. c_h [m⁻¹]는 기하·탄성률로 결정되는 곡률 감도, Δα [K⁻¹]는 CTE 차, ε_b [1]는 형성 고유변형률 차. 임의의 온도 이동 d [K]에 대해 T_sf'=T_sf+d, ε_b'=ε_b+Δα d로 바꾸어도 κ(T)는 동일하다. 가열 곡선이 아무리 정밀해도 이 모형에서 T_sf와 ε_b를 분리 식별할 수 없다. c_h·Δα 자체도 독립 탄성률·두께가 없다면 상관될 수 있다. 이는 통계 노이즈가 아닌 구조적 비식별의 간단한 예다. 근거 평형은 기존 CLT https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md ; 식별 접근 https://doi.org/10.1038/s41540-023-00325-1 .

[제안] θ를 measured(독립 측정), derived(알려진 입력에서 계산), fitted(가열 curve에 보정), latent(상태 추정), unknown으로 분리한다. 독립 실험이 없어 식별되지 않는 변수에는 수치 하나를 부여하지 말고 결합 파라미터 또는 사전범위를 저장한다. 단일 무응력 온도로 모델 물리성을 주장하지 않는다.

### 5.2 민감도 및 profile likelihood

[제안] 측정 벡터 y_j(곡률/두께/변형률/응력 등 각 SI 단위)와 표준불확도 u_j>0를 두고 θ_k를 자체 스케일 d_k>0(해당 계수의 단위)로 정규화한 λ_k=(θ_k−θ_k,ref)/d_k를 사용한다.

$$
r_j=\frac{\hat y_j-y_j}{u_j},\quad
J_{jk}=\frac{\partial r_j}{\partial\lambda_k},\quad
{\cal I}=J^TJ .
$$

r_j, λ_k, J, I는 무차원. 상관된 계측은 잔차에 공분산의 역제곱근을 곱해 whitening한다. I는 국소·가우시안 근사 정보행렬; 거의 종속인 열은 실질 비식별 가능성을 나타낸다. 유일해의 충분조건으로 해석하지 않고 전역 최적화·profile을 병행한다.

$$
\chi^2(\theta)=\sum_j r_j^2,\qquad
P_k(v)=\min_{\theta:\theta_k=v}\chi^2(\theta)-\min_\theta\chi^2(\theta).
$$

P_k [1], v는 θ_k와 같은 단위. 독립 정규오차 및 적절한 likelihood 가정이 성립하면 −2 log likelihood ratio와 대응한다. 유한한 허용 likelihood 구간이 없거나 허용 물리 범위 전체에 걸치면 해당 계수를 실제로 식별하지 못한 것으로 표시한다. 정확한 threshold는 모델·표본·경계·오차 조건에 따라 결정하고, 작은 표본과 비정규 분포에 근사 χ² 임계값을 자동 적용하지 않는다. 출처: Gevertz & Kareva Methods https://doi.org/10.1038/s41540-023-00325-1 .

### 5.3 다음 실험을 고르는 운영연구 설계

[제안] 후보 레시피/측정 조합 e의 비용 C_e [원 또는 공통 cost unit], 설비 사용시간 t_e [s], 정보 기여 I_e를 미리 계산한다. 독립 실험의 국소 근사에서

$$
\max_{z_e\in\{0,1\}}\ \log\det\left({\cal I}_0+\sum_e z_e{\cal I}_e\right),\quad
\sum_e C_e z_e\le B_C,\quad\sum_e t_e z_e\le B_t .
$$

I_0는 독립 계측 또는 명시적 양의 정부호 regularizer(정보가 없으면 그 사실을 기록), B_C [비용], B_t [s]. logdet의 의미는 정규화된 파라미터의 국소 정보량이며 실제 위험이 최소가 된다는 보장은 없다. 비용보다 식별할 변수를 좁히는 것이 먼저다. 독립적으로 시험을 수행하기 어려우면 상관 구조를 I에 반영한다. 최적 실험 개수·hold 길이·램프 값은 실제 material ID와 장비조건이 없으므로 not found. 방법의 근거 https://doi.org/10.1038/s41540-023-00325-1 .

| 실험 후보 | 분리하려는 변수 | 미리 정할 출력·증거 |
|---|---|---|
| 별도 등온 hold 여러 시간/온도 | 시간 완화 vs 단순 온도 함수 | 응력 relaxation 또는 자유 곡률 경시 변화 |
| 두 가열률/냉각률에서 동일 T 범위 | 재료 완화시간 및 시간-온도 변환 | 같은 T에서의 branch 차이 및 시간축 |
| 같은 온도에서 구속→해제 | 숨은 자기평형 응력, 경계 반력 | release Δw, 반력, 독립 변형률 |
| 기준 두께 + 별도 얇고 두꺼운 시편 | Q·α·두께와 형성 고유변형의 전이 | 단면 실제 두께, signed κ 및 높이 지도 |
| 동일 기하, 다른 경화도·습도 | 경화·수분·완화의 혼동 | DSC/흡습 질량, κ, 시간 |
| 동일 재료·레이어 순서 반전/대칭판 | 부호·좌표·구조 가정 | 부호 반전, 대칭 대조군, 잔류 오프셋 |

실험 표는 본 보고서 제안이다. 근거: https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.ijsolstr.2024.113047 ; https://doi.org/10.1007/s10443-024-10266-5 ; https://doi.org/10.1016/j.compositesa.2021.106361 ; https://doi.org/10.1016/j.addma.2025.104749 .

### 5.4 내부 상태의 관측 가능성 및 스냅샷

[제안] 이력 모델을 기준 궤적 주변에서 선형화해 δx_{k+1}=A_k δx_k, δy_k=H_k δx_k로 둔다. 초기 오차의 전달 Φ_{k,0}=A_{k−1}⋯A_0, Φ_{0,0}=I. 측정 공분산 R_k>0를 써서

$$
W_o=\sum_{k=0}^{N}\Phi_{k,0}^T H_k^T R_k^{-1}H_k\Phi_{k,0}.
$$

δx는 각 상태 스케일로 무차원화하고 δy는 출력 단위(또는 정규화 단위)를 사용한다. H_k는 출력/상태의 선형 감도, R_k는 출력 단위 제곱의 공분산, W_o는 정규화 초기 상태 공간의 국소 관측 정보행렬이다. rank 부족은 해당 실험 경로에서 관측 불가능한 상태 조합을 시사한다. 상태가 비선형이거나 입력/계수 불확도가 크면 국소 진단으로만 쓴다. 본 식은 상태 전달과 선형 관측 잔차로부터 직접 구성한 것이다. 실험 정보량 근거 https://doi.org/10.1038/s41540-023-00325-1 , 연속 내부변수 근거 https://doi.org/10.1016/j.jmps.2023.105245 .

같은 T,κ라도 x가 다를 수 있다는 §4.1의 결과와 연결된다. 저장 시 x와 상태 초기화 근거를 함께 기록한다. 공정 시작에서 κ를 관측해 x를 추정하되 W_o의 약한 방향을 자의로 확정하지 않는다. 불확실 초기 상태의 여러 가능한 궤적이 서로 다른 handling 판정을 내면 추가 계측 또는 FE 검증을 요구한다.

## 6. 최근 물리 AI와 축약 해석: 무엇을 채택하지 말아야 하는가

### 6.1 TANN → 연속시간 eTANN → recurrent neural operator

| 연구 | 발표/원문 | 입증 범위 | TAKT 판단 |
|---|---|---|---|
| Filippo Masi, Ioannis Stefanou, Paolo Vannucci, Victor Maffi-Berthier (2021), Journal of the Mechanics and Physics of Solids 104277, TANN | https://doi.org/10.1016/j.jmps.2020.104277 ; https://arxiv.org/abs/2005.12183 | strain-rate independent 탄소성 구성식에 열역학 구조를 내장하는 연구 | 원리만 채택, Maxwell을 곧바로 교체하지 않음 |
| Masi & Stefanou (2022), CMAME 398,115190, multiscale TANN | https://doi.org/10.1016/j.cma.2022.115190 | 미세구조 비탄성의 상태변수 및 다중스케일 대리모델 | FE를 내부 변수 학습에 활용할 후보 |
| Masi & Stefanou (2023), JMPS 105245, eTANN | https://doi.org/10.1016/j.jmps.2023.105245 ; https://arxiv.org/abs/2209.13269 | 내부 변수 진화 ODE를 시간 증분법에서 분리 | 물리 시간·state snapshot·서로 다른 dt 검증에 적합한 원칙 |
| Min Shen, Sheng Mao (2025), Composite Structures 119718 | https://doi.org/10.1016/j.compstruct.2025.119718 | RVE FE 데이터에 학습한 recurrent neural operator로 큰 변형 점탄성 복합재의 이력 응답을 축약 | 구역 물성의 대리모델 후보; 실제 wafer 냉각 실측 검증 not found |
| Jiawei Guo et al. (2024), Composite Structures 339,118139 | https://doi.org/10.1016/j.compstruct.2024.118139 | 복합재 cure-induced distortion의 transfer learning, 새 소재 소량의 실측 활용 제안 | 같은 계열에서만 검증 후 보정; 소재 변경시 물성 자체를 대체하지 않음 |

[확립: 연구의 구조] eTANN은 내부변수의 연속시간 진화식으로 재료 표현과 증분 알고리즘을 분리하는 접근이다. [조건부] 물리 법칙을 만족시키는 구조는 비물리적 예측을 줄이는 데 도움을 줄 수 있지만, 미관측 경화·박리·접촉이나 새로운 패키지에 대한 오차를 보장하지 않는다. 위의 연구 성과는 각 시뮬레이션·구성식 사례에 국한한다. 출처: https://doi.org/10.1016/j.jmps.2023.105245 ; https://doi.org/10.1016/j.compstruct.2025.119718 .

### 6.2 열역학 제약이 있는 최소 Maxwell 상태와 AI 승격

[직접 유도/제안] 기존 Maxwell 분기에서 e [1]를 고유변형률 제거 후의 국소 기계 변형률, a_m [1]을 분기별 점성변형률, Q∞,Q_m [Pa]를 대칭 양의 (준)정부호 강성으로 둔다. 온도·경화도 고정, 작은 변형, 평면응력, τ_m(T)>0 조건에서

$$
\psi(e,a)=\frac12 e^TQ_\infty e+\sum_m\frac12(e-a_m)^TQ_m(e-a_m),
$$

$$
\sigma=\frac{\partial\psi}{\partial e}
=Q_\infty e+\sum_m Q_m(e-a_m),\qquad
\dot a_m=\frac{e-a_m}{\tau_m(T)}.
$$

$$
{\cal D}=-\sum_m\frac{\partial\psi}{\partial a_m}\cdot\dot a_m
=\sum_m\frac{(e-a_m)^T Q_m(e-a_m)}{\tau_m(T)}\ge0.
$$

ψ [J/m³=Pa], σ [Pa], D [W/m³], τ [s]. 이 부등식은 등온·고정 경화의 기계 소산 검사이다. 비등온·경화·수분 변화 때는 엔트로피, 열전달 및 반응 자유에너지와 결합된 전체 열역학 조건이 따로 필요하므로 σ·ε 그래프의 면적 하나를 전체 엔트로피로 해석하지 않는다. 열역학 구성식의 접근 출처 https://doi.org/10.1016/j.jmps.2020.104277 ; https://doi.org/10.1016/j.jmps.2023.105245 ; 기존 Maxwell 모델 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X043/webgpt.md .

[제안] 학습이 필요하더라도 첫 시도는 자유에너지와 양의 소산 계수를 갖는 구성식 보정 또는 FE reduced-order surrogate로 한정한다. 네트워크가 Q_m의 양의 강성을 출력해야 한다면 Q_m=L_m L_m^T, τ_m=exp(η_m) τ_ref로 파라미터화한다(L_m [Pa^1/2], η_m [1], τ_ref [s]>0). τ의 수치 범위는 독립 실험으로 제한한다. 임의의 temperature→warp MLP 또는 타임스텝 수를 입력으로 고정한 RNN을 공통 엔진 기본으로 채택하지 않는다. 연속시간 함수를 timestep, tick 스케줄, 모델 snapshot에서 분리한다. 동일 열이력의 dt 변경 및 중단-복원 테스트를 통과해야 한다. 이 원칙의 근거 https://doi.org/10.1016/j.jmps.2023.105245 .

### 6.3 FE 가속 및 운영연구의 역할

Christopher Cameron, Dženan Hozić, Fredrik Stig, Sjoerd van der Veen (2023), Structural and Multidisciplinary Optimization 66,51: cure-induced distortion 완화를 위해 CAD/FE와 ply-stack 변경을 결합하고, 구조를 제약하는 스프링의 탄성에너지를 목적함수에 사용했다. stiffened panel 사례에 대한 설계 연구이며 wafer의 처리 clearance를 검증한 결과가 아니다. https://doi.org/10.1007/s00158-023-03504-0 .

Madhura Limaye, Yezhuo Li, Qiong Zhang, Gang Li et al. (2026-01-02 online), Journal of Composite Materials: Gaussian process 및 constrained Bayesian optimization으로 평판/L형 복합재 cure-induced distortion의 최적화 문제를 연구했다. 공개 초록 수준 확인, 비교 비용·최적 조건·원자료 not found. https://doi.org/10.1177/00219983251406709 .

[제안] 공정 후보 레시피 r마다 에너지 E(r) [J], 소요시간 t(r) [s], 재작업 등 비용 C(r) [통화], 실제 최소 장비 여유 g_min(r) [m], 공정완료 조건 q(r) [1]을 쓴다.

$$
\min_{r\in\mathcal R}\ C(r)+c_E E(r)+c_t t(r)
\quad\text{s.t.}\quad g_L(r)\ge g_{\rm req},\
q_L(r)\ge q_{\rm req},\ r\in{\cal V}.
$$

c_E [통화/J], c_t [통화/s], g_L [m], q_L [1]는 불확도 포함 하한, V는 해당 용도에서 검증된 조건 집합. 설비 제약을 비용으로 상쇄하지 않는다. 가속 FE/GP를 후보 탐색에 쓰더라도 최종 경계 근방에서는 reference 및 독립 실측 증거가 요구된다. 적층 설계 최적화 근거 https://doi.org/10.1007/s00158-023-03504-0 ; constrained BO 사례 https://doi.org/10.1177/00219983251406709 ; 용도별 모델 신뢰도 https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

[조건부] 같은 계열 시편의 학습 전이와 새로운 재료/형상에서의 물리 전이는 다르다. 다른 lot/형상, 새로운 Tg 근방, 접착 구속이 달라지는 조건은 단순히 학습자료의 범위만 늘리는 것으로 승인되지 않는다. 본 사례의 축약 커널 실제 성능, FE 비용 대비 속도 향상 또는 대리모델 최적화 이득 not found.

## 7. 공개 실험·곡선·FE 참조 카탈로그와 검증 범위

아래 목록은 일반 보고서의 반도체 사례와 달리 새로 찾은 이웃 분야 자료이다. D=공개 원자료 파일/카탈로그 확인, F=공개 논문 그림/그림 설명으로 수치화 후보, R=공개 FE/UMAT 파일 목록 확인, A=출판사 초록/발췌만 확인. D/F/R 모두 이번 조사에서 원파일 수치 추출·실행하지 않았음을 명시한다. 물성 P는 독립 재료시험/공급사 자료가 명시된 후보이며 그 수치가 다른 공정에 전이됨을 뜻하지 않는다.

| ID | 자료·저자/연도/게재지 | 관측 조건과 확보 가능한 항목 | 수준 | 원문 URL 및 판정 |
|---|---|---|---|---|
| A01 | Chava & Namilae 2021, Composites Part A 145,106368 | 경화 중 치수 및 DMA 온도의존 modulus | A,P | https://doi.org/10.1016/j.compositesa.2021.106368 ; 원수치 not found |
| A02 | Hörberg, Åkermo, Hallström 2021, Composites Part A 145,106361 | 1–12 mm L형 복합재, 90 °C/95% RH, 각도 vs 흡습 | A | https://doi.org/10.1016/j.compositesa.2021.106361 ; 곡률-온도 가열/냉각 세트 not found |
| A03 | Leveille et al. 2021, Advanced Science 8,e2102077 | Fig.3a 가열/냉각 κ(T), Fig.S4 시간/온도, Fig.S5 κ(t), 0.1/14 µm CNT/polymer | F(그림 설명·발췌) | https://doi.org/10.1002/advs.202102077 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8655216/ ; 원수치 not found |
| A04 | NIST 2022 AM Bench; Praniewicz et al. 2023, IMMI; Phan et al. 2025, IMMI | 75×12×5 mm IN718 bridge; CAD, 공정, 독립 strain, release displacement | D,F | https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.1007/s40192-023-00310-w ; https://doi.org/10.1007/s40192-024-00388-w ; 반도체 열사이클 κ(T)는 아님 |
| A05 | Markovic et al. 2024, IJSS 305,113047 | 등온 22–1000 °C 및 비등온 200–1000 °C 순환 응답, Fig.10–12 및 Table 4, UMAT | F,P,R(보충 명시) | https://doi.org/10.1016/j.ijsolstr.2024.113047 ; https://doi.org/10.3929/ethz-b-000692696 ; 자유 패키지 곡률이 아닌 구성식 검증 |
| A06 | Huang et al. 2024, Composites Communications 47,101875 | FBG 경화 및 열사이클, 방향별 잔류 변형률 | A | https://doi.org/10.1016/j.coco.2024.101875 ; 원수치 not found |
| A07 | Liu, Sinke, Dransfeld 2025 (online 2024), Applied Composite Materials 32,173–198 | Fig.2 인장응답, Fig.4 유변학, Fig.15 단면, Fig.16/19–21 spring-back, 경화·압력·두께 | F,P | https://doi.org/10.1007/s10443-024-10266-5 ; 자유 flat wafer κ(T)는 아님 |
| A08 | Diaz & Baur 2025, Additive Manufacturing 102,104749 | 140 °C 후 0.3 °C/min 냉각, n=1/8의 곡률, 균질/비균질 CLT 비교 | A (수치 초록) | https://doi.org/10.1016/j.addma.2025.104749 ; 실측 파일은 요청 방식 |
| A09 | Markovic et al. 2026, Progress in Additive Manufacturing | §3–4, Fig.11 등 IS/block dump 비교, neutron diffraction와 cantilever, Abaqus inp/UMAT | F,R | https://link.springer.com/article/10.1007/s40964-026-01860-z ; raw data 요청 방식 |
| A10 | Fatih Uzun, Alexander M. Korsunsky (2026), International Journal of Mechanical Sciences 328,112032 | LPBF AlSi10Mg 큐브, 두 orthogonal projection과 물리 제약 eigenstrain tomography, FE 비교 | A, 데이터 embargo | https://doi.org/10.1016/j.ijmecsci.2026.112032 ; 논문 Data availability의 공개 예정 2027년, 현재 파일 not found |

A10의 연구는 희소 관측에서 평형·호환성 제약을 포함한 잔류응력 역문제를 다루며, 일반 곡률만의 역산이 충분하다는 뜻은 아니다. 논문 보고에 따르면 diffraction에서 얻은 국부 변화와 FE의 이상화 연속체가 구분되었다. 원문 초록·Data availability만 확인: https://www.sciencedirect.com/science/article/pii/S0020740326008866 . 2026년 말까지 기다리면 확보될 것이라고 추측하지 않고, 이번 조사에는 미공개로 표시한다.

### 7.1 2021–2026의 실제 진전과 전이 가능성

| 연도 | 확인된 대표 진전 | 우리가 취할 변화 |
|---|---|---|
| 2021 | in-situ 경화 추정·흡습 영향, 가역 열작동 이중층, 열역학 내장 학습 | 측정·상태·가역 대조군 분리: https://doi.org/10.1016/j.compositesa.2021.106368 ; https://doi.org/10.1016/j.compositesa.2021.106361 ; https://doi.org/10.1002/advs.202102077 ; https://doi.org/10.1016/j.jmps.2020.104277 |
| 2022 | NIST의 공개 제조 benchmark, 구배 냉각, 센서 절대 기준의 문제 | 형상/상태 이중 검증: https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.1016/j.compstruc.2022.106757 ; https://doi.org/10.1016/j.compstruct.2022.115967 |
| 2023 | 내부변수 ODE와 CAD/FE 기반 제조 변형 최적화, AM Bench 변위 계측 논문화 | 시간 스텝 독립성, 레시피·설계 최적화 구분: https://doi.org/10.1016/j.jmps.2023.105245 ; https://doi.org/10.1007/s00158-023-03504-0 ; https://doi.org/10.1007/s40192-023-00310-w |
| 2024 | 실용 식별성 실험설계, 등온 보정/비등온 검증, conformal risk, NASA 표준 개정 | 필요한 실험을 고르고 위험·수치오차·물리오차 분리: https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.ijsolstr.2024.113047 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
| 2025 | 균질 CLT의 실측 반례, microstructure-aware 구성식, 고해상도 회절 잔류 strain 비교 | 두께 내부 비대칭의 검사 및 모델 오차 구간화: https://doi.org/10.1016/j.addma.2025.104749 ; https://doi.org/10.1016/j.compstruct.2025.119718 ; https://doi.org/10.1007/s40192-024-00388-w |
| 2026 | LPBF 축약법의 전이/층 묶음 민감도 직접 비교 및 FE 덱 공개, 희소 역문제, cure constrained BO | 축약법 적용범위 등급화·FE 참조·비용 절감 후보: https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.1016/j.ijmecsci.2026.112032 ; https://doi.org/10.1177/00219983251406709 |

이는 연도별 대표 사례의 나열이며, 이후 연구가 앞선 방법을 항상 능가했다거나 각 분야 최초라는 주장 아님.

## 8. 가열 적합 → 숨긴 냉각 및 두께 검증 → 기각: 이웃 분야의 추가 판정 계약

### 8.1 데이터 동결, 물성 적합과 구조 적합의 분리

[제안] 실제 단위 공정별 검증을 다음 4개 데이터 그룹으로 분리한다.

| 그룹 | 자료 | 보정 가능한 것 | 다른 그룹으로부터의 누출 금지 |
|---|---|---|---|
| D0 material | 독립 TMA/DMA/DSC, 등온 완화, 단면, 필요한 경우 응력 및 비등온 coupon | 온도 의존 α,Q,τ,q, 수축률, 측정 불확도 | 제품 냉각 결과로 재료계수를 임의 변경 금지 |
| D1 fit | 기준 두께, 실제 온도–시간이 있는 첫 가열 및 공정 직전 계측 | 식별 가능한 초기 상태와 최소 보정 nuisance 변수 | 냉각 및 다른 두께를 적합·조기종료·모델 선택에 사용 금지 |
| D2 development validation | D1과 별도 시편의 재료 비등온, 다른 hold 또는 pilot 형상 | 모델 계층 선택, 필요시 사전 정의된 진단 | 결과를 사용하면 최종 blind test가 아님 |
| D3 blind test | D1 시편의 첫 냉각 전체, 다른 두께/형상 lot, 해제 후 잔류 경시 | 없음; 모델·θ·preprocessing·판정 동결 | D3가 실패한 뒤 재적합하면 새 D3 필요 |

참고: 독립 비등온 검증 https://doi.org/10.1016/j.ijsolstr.2024.113047 ; NIST 독립 strain와 release https://doi.org/10.18434/mds2-2711 ; 실험 식별성 https://doi.org/10.1038/s41540-023-00325-1 . 가열·냉각이 같은 시편의 연속 이력이라는 이유로 물리 상태 전달은 반드시 유지하지만, 냉각 관측값은 모델에 입력하지 않는다. 두께 변형 시편은 동일 재료·공정이면 measured geometry만 변경한다. 레시피에 따라 실제 물성이 달라지면 별도 독립 측정으로 확인한 함수/상태를 사용한다. 시편 내 여러 시간 표본을 임의 분할하여 독립 lot 시험으로 세지 않는다.

데이터 확보 우선순위: A03 Fig.3a/S4/S5의 원그림 축·시간·곡률 및 온도 부호를 확보하여 가역 대조군 실험을 만들고, A07 Fig.19–21로 release/cure 측정 경계를, A08의 실측 n=1/8 숫자로 균질화 실패를 재현한다. A04 파일과 A09 FE 덱은 이웃 분야 구조 solver 및 이벤트의 검증에 사용한다. 이들을 하나의 동일 재료 적합·검증 세트처럼 섞지 않는다. 본 조사에서 직접 그림을 수치화하지 않았으므로 A03 가열 적합→숨긴 냉각의 수치 RMSE not found. 반도체의 가열곡선, 시간 이력, 독립 물성, 실제 여러 두께와 냉각 원자료를 모두 포함한 신규 공개 세트 not found. 원본 보고서의 자료 확보 계획을 유지한다.

### 8.2 히스테리시스의 원인이 식별되지 않을 때의 반증용 작은 모델

[직접 유도/제안] 부호 있는 곡률의 진단용 단일 시간상수 모델을

$$
\kappa(T,t)=a+b(T-T_0)+s(t),\quad
\dot s+\frac{s}{\tau}=d\dot T
$$

로 정의한다. a,s [m⁻¹], b,d [m⁻¹/K], τ [s], T,T_0 [K]. 이 식은 CLT를 대체하는 구성식이 아니라 온도 궤적만으로 식별의 어려움을 보이는 축약 응답 예제이다. 일정 램프율 v [K/s]에서

$$
s(t)=d v\tau+(s_0-dv\tau)e^{-t/\tau}.
$$

가열 후 hold에서 v=0이면 s(t_h+\Delta t)=s(t_h)e^{-\Delta t/\tau}. 이어서 냉각 램프 v_c<0이면 s_c(t)=d v_c\tau+(s_h-dv_c\tau)e^{-t/\tau}. hold 끝 상태 s_h를 저장해야 한다. 두 분기가 같은 온도에서 다르게 나타나는 것은 이 상태가 달라지기 때문이다. 단일 선형 heating ramp의 초반만 관측하거나 전체가 거의 정상인 경우 d와 τ가 교환될 수 있으므로 hold·램프율 변화·독립 relaxation이 필요하다. 근거는 내부상태 ODE https://doi.org/10.1016/j.jmps.2023.105245 ; 실험 설계 https://doi.org/10.1038/s41540-023-00325-1 .

**합성 수치 단위시험(실측 아님):** a=0, b=0.02 m⁻¹/K, d=0.01 m⁻¹/K, τ=100 s, s_0=0, v=0.1 K/s로 100 s 가열(10 K 상승), 100 s hold, −0.1 K/s로 100 s 냉각(원래 T_0)하는 가상 문제. 다음은 위 식의 해석 계산이다.

| 지점 | t [s] | T−T_0 [K] | s [m⁻¹] | κ [m⁻¹] |
|---|---:|---:|---:|---:|
| 시작 | 0 | 0 | 0 | 0 |
| 가열 끝 | 100 | 10 | 0.0632121 | 0.2632121 |
| hold 끝 | 200 | 10 | 0.0232544 | 0.2232544 |
| 냉각 끝 | 300 | 0 | −0.0546573 | −0.0546573 |

계수 및 램프는 본 보고서가 임의로 정한 단위시험 입력값이며 문헌 물성 범위가 아니다. 냉각 후 잔류값의 대기 시간이 100 s 더 지나면 κ≈−0.0201073 m⁻¹이다. 온도만으로 반환하는 모델은 원래 T에서 κ=0이고 이 가상 반례의 잔류와 부호를 놓친다. 이 테스트는 수치 재시작/상태 전달 오류를 잡을 뿐 실측 정확도 검증을 하지 않는다. 실제 재료 a,b,d,τ not found.

### 8.3 판단 지표: 단순 평균오차가 아닌 부호, 형상, 경로, 여유 간격

[제안] 보통의 점별 RMSE 외에 다음을 추가한다.

$$
\begin{aligned}
E_{\rm sign}&=\frac{\#\{j:|\kappa_j|>u_j,\ S(\hat\kappa_j)\ne S(\kappa_j)\}}{\#\{j:|\kappa_j|>u_j\}},\\
A_{\rm hyst}&=\int_{T_l}^{T_h}[\kappa_c(T)-\kappa_h(T)]\,dT,\qquad
A_{\rm abs}=\int_{T_l}^{T_h}|\kappa_c(T)-\kappa_h(T)|\,dT,\\
E_{\rm release}&=\max_i|(\hat w_i^+-\hat w_i^-)-(w_i^+-w_i^-)|,\\
\Delta\kappa_{\rm res}(t_d)&=\kappa(T_0,t_{\rm end}+t_d)-\kappa(T_0,t_{\rm start}).
\end{aligned}
$$

S는 사전에 정한 불확도 고려 부호(예측이 명확한 부호를 내지 못하면 불확실), κ_h,κ_c [m⁻¹]는 같은 공통 온도구간의 heating/cooling 분기, u_j [m⁻¹] 측정 불확도 임계, E_sign [1]의 분모는 명확한 실측 부호의 관측 수(0이면 not found), A_hyst,A_abs [K/m], w^± [m]는 같은 ROI 및 datum의 해제 전/후 높이, t_d [s]는 공정 후 대기시간, E_release [m]. 반복 루프는 cycle마다 별도 정의하고 signed loop area는 서로 반대인 부분이 상쇄되므로 A_abs와 함께 검사한다. 예측 부호, 교차 온도, saddle/dome 모드, 잔류값 시간 추이를 사전에 정한 공차로 판정한다. 곡률 부호 오차를 다른 온도구간의 평균 좋은 오차로 상쇄하지 않는다. 근거: https://doi.org/10.1016/j.addma.2025.104749 ; https://doi.org/10.1002/advs.202102077 ; https://doi.org/10.18434/mds2-2711 .

두께 전이는 기준의 κ 예측 비율 하나만 확인하지 않는다. A08처럼 8→1 m⁻¹의 방향성은 맞아도 오차 크기가 바뀔 수 있다. 실제 두께별 개별 시편 오차와 부호·모드를 보고한다. 기하·경계가 달라지면 비교 분모/ROI도 기록한다. 예측 가능한 handling-clearance는 대상 장비 CAD와 실제 지지조건에서 정한 최소 간격이고, 보편적 수치 허용치는 not found.

### 8.4 통계적 안전 여유와 'not found'의 운영적 의미

[제안] g_j [m]는 검증 시편의 최소 실측 간격, ĝ_j [m]는 예측 간격, g_req [m]는 실제 설비 허용 간격이다. 고정된 모델의 **낙관 오차** s_j=ĝ_j−g_j를 독립 calibration 시편별로 만든다. 허용 위해를 고려해 분포가 교환가능한 n개 calibration score를 오름차순으로 정렬하고

$$
k=\lceil(n+1)(1-\alpha)\rceil,\quad q=s_{(k)},\quad
g_L(x)=\hat g(x)-\max(0,q).
$$

α [1]는 사전 지정한 miscoverage level, k는 정수 순위, n은 독립 시편 또는 사전 정의한 그룹 수, q [m]는 단측 보정값이다. k>n이면 q=+∞로 두어 유한한 보증 하한을 만들지 않는다. 시간 전구간의 최소 clearance를 score로 쓰거나 시편별 최악 낙관오차를 쓰는 등 동시성 단위를 사전에 고정한다. g_L≥g_req일 때만 검증된 분포 내에서 안전 후보로 분류한다. 이는 교환가능성 아래 **새 표본의 주변적(marginal) 하한**이지 모든 형상·각 시점·각 lot 조건부 안전 보증은 아니다. 실제 handling 실패의 조건부 false-safe rate와도 동일하지 않다. 통계 이론 및 위험 일반화 근거: Angelopoulos, Bates, Fisch, Lei, Schuster (2024), ICLR, “Conformal Risk Control” https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

[조건부] 공변량 변화에 대해서 Tibshirani, Barber, Candès, Ramdas (2019), NeurIPS, weighted conformal 연구는 P(Y|X) 불변과 likelihood ratio 조건으로 보정했다. Jonkers, Van Wallendael, Duchateau, Van Hoecke (2024), PMLR 230,406–423은 이를 predictive distribution으로 확장한 연구이다. 새로운 접착재·상변화·박리 등으로 조건부 응답 자체가 달라지면 단순 covariate shift 전제가 깨질 수 있으므로 보증을 그대로 가져오지 않는다. https://proceedings.neurips.cc/paper_files/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html ; https://proceedings.mlr.press/v230/jonkers24a.html .

[제안/직접 유도] 위해 실측 집합에서 false-safe 비율은

$$
\hat p_{\rm fs}=
\frac{\#\{g_j<g_{\rm req},\ g_L(x_j)\ge g_{\rm req}\}}
{\#\{g_j<g_{\rm req}\}} .
$$

실측 위해가 n_bad개이고 그중 false-safe가 0개면, 독립 동일 Bernoulli 위험이라는 가정 아래 1−δ 단측 exact upper bound는 p_U=1−δ^{1/n_bad}이다. 유도: P(0 failures|p)=(1−p)^{n_bad}=δ. n_bad=0이면 해당 조건부 위험은 평가 불능(not found)이다. 예를 들어 δ=0.05에서 p_U≤0.05를 주장하려면 n_bad≥ceil(log 0.05/log 0.95)=59; p_U≤0.01이면 n_bad≥299. 이는 통계적 계산 예시이지 승인된 TAKT 판정 수치나 실측 횟수는 아니다. 같은 시편의 59개 온도점을 독립 59개 위해 시편으로 세면 안 된다. 비용과 위험을 분리하는 실무 기준 근거: https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; monotone loss 기반 risk control의 별도 연구 근거 https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

[제안] 기존 X043 계약대로 실제 위해를 안전 판정한 사례가 하나라도 나오면 해당 모델·운전창을 기각한다. 조건부 false-safe 빈도와 그 신뢰상한을 별도로 기록하고, 위해 실측이 없는 경우 “안전성 입증”이 아니라 “위해 표본 not found”로 표시한다. 온도/두께가 검증창 밖이면 conformal interval이 유한하더라도 보류한다.

## 9. 구현·연구 라이브러리 추가 계약과 우선순위

NASA Office of the Chief Engineer (2024-03-05), NASA-STD-7009B, “Standard for Models and Simulations”, https://standards.nasa.gov/standard/nasa/nasa-std-7009 . 공식 표준 페이지는 프로젝트가 허용 기준을 정의하고 승인하도록 요구하며 모델의 개발·사용 단계 신뢰도 평가를 구분하는 범위임을 확인했다. 우주 시스템의 의무 등급을 반도체 제품에 그대로 적용하는 규정은 아니다.

[제안] TAKT에서는 검증의 종류를 서로 다른 상태로 저장한다.

| 상태/판정 단계 | 필요한 증거 | 합격이 뜻하지 않는 것 |
|---|---|---|
| formula_verified | 대칭/비대칭, 영공간 예제, 자유 단층 구배, Maxwell 합성 해석해 | 재료 계수 실측 정확도 |
| numerical_verified | 시간/공간 수렴, force/moment residual, step size 변경, snapshot 복원, 양의 분기 소산 | 실제 제조 결함의 예측 |
| constitutive_validated | 독립 물성 및 비등온 경로 coupon | 특정 패키지의 휨 |
| geometry_validated | 실제 기준 두께와 숨긴 두께, 부호·형상, release, heating/cooling | 장비의 취급 위험 자동 합격 |
| decision_validated | 실제 설비·ROI·경계·허용값, 위험 검증, 승인된 오류 공차 | 다른 설비/lot/새로운 재료의 안전성 |
| out_of_domain / unknown | 자료 없음, 박리/비균일/큰 변형, 측정 모델 불일치 | 안전·불안전 확정이 아님; 보류/승격 |

근거: NASA 7009B https://standards.nasa.gov/standard/nasa/nasa-std-7009 ; 공개 제조 검증 https://doi.org/10.18434/mds2-2711 ; 물성 분리 검증 https://doi.org/10.1016/j.ijsolstr.2024.113047 ; 균질화 반례 https://doi.org/10.1016/j.addma.2025.104749 .

연구 라이브러리 레코드에 최소한 다음 필드를 추가할 것을 권고한다. 기존 엔진 실제 코드에는 변경하지 않았다.

| 묶음 | 필드 [제안] |
|---|---|
| provenance | source_url, authors, publication_year, venue, figure/table_id, access_level(D/F/R/A), citation_version, license, source_file_hash, extraction_method, data_is_simulated |
| material | material_id, lot_id, specimen_geometry, layer_zone_id, orientation, measured_vs_fitted, valid_T_K, valid_rate_K_s, valid_cure_fraction, uncertainty, model_parameters_with_units, independent_test_id |
| state | physical_time_s, layer_activation_event, boundary_event, state_vector_and_units, observable_rank, initial_state_source, initial_state_uncertainty, solver_version, frame/sign |
| geometry & output | CAD/actual thickness version, local cross-section, ROI, temperature sensors, κx/κy/κxy, signed height, residual strain, reaction/release delta, clearance_min |
| evaluation | split_id, specimen/lot_id, model_frozen_hash, calibration_ids, withheld_case_ids, metrics_and_denominators, envelope, fail_reason, false_safe_count, harmful_specimen_count, uncertainty_contract |
| execution | stepper_dt, convergence_test, replay_test, branch dissipation test, fallback_solver, speed_accuracy_profile, intended_use |

이 필드는 실제 제품 연구 기록을 위한 구조 제안이며 특정 외부 표준의 필수 schema라고 주장하지 않는다. 출처: https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1016/j.jmps.2023.105245 ; https://doi.org/10.1038/s41540-023-00325-1 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

### 9.1 지금 할 수 있는 것과 차단점

**1단계:** 기존 CLT–Prony를 baseline으로 고정하고 §4.1 영공간, §4.3 열구배, §8.2 분석해를 단위시험으로 추가. 실제 층·온도·지지 이벤트가 있는 경우 상태 저장/복원 테스트. 단위시험 구현 및 실행 결과 not found.

**2단계:** A03의 가역 곡률 그림 및 시간정보 확보, A07 release/두께·경화 메타데이터와 A08 균질화 반례를 별개 테스트로 등록. A04 파일의 실제 변위·strain 포맷과 A09 입력 덱의 FE 실행 의존성을 확인. 데이터 권리·실행 환경 확인 후 진행; 현재 원시 파일 수치 추출 및 FE 실행 not found.

**3단계:** 실제 반도체용 coupon 및 패키지에서 별도 온도·두께·curvature·경화·지지 조건을 계측한다. Gevertz & Kareva 식별성 방법으로 후보 측정의 정보량을 평가하고, Markovic et al.의 등온 보정→비등온 검증 순서를 적용한다. 승인된 공정 실제 재료 ID, 독립 TMA/DMA/DSC 및 자연 기준 온도 not found.

**4단계:** 가열 fit 동결, 숨긴 냉각 및 두께 blind test 후 부호·모드·히스테리시스·release·clearance 중 하나라도 계약 위반이면 모델 기각/운전창 축소. 허용오차·설비 gap·실측 위해 분모 not found. AI/FE 가속은 정확도 확인 이후에만 비교.

근거: https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.ijsolstr.2024.113047 ; https://doi.org/10.1007/s40964-026-01860-z ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 .

### 9.2 확립·관행·논쟁/미해결의 구분

- [확립] 적층 평형과 내부 상태를 갖는 완화 모델의 수학, 독립 실측의 필요성. 다른 산업 실험에서 냉각 후 휨, 지지 해제 변위, 방향 의존 잔류 변형률이 관측되었다. https://doi.org/10.1016/j.addma.2025.104749 ; https://doi.org/10.18434/mds2-2711 ; https://doi.org/10.1016/j.coco.2024.101875 .
- [관행] 특정 공정의 고유변형률 기반 빠른 종점 계산, 온도의존 재료 모델 및 FE, 독립 물성 계측. 어느 축약도가 적당한지는 사용목적·비용·형상에 따른다. https://doi.org/10.1007/s40964-026-01860-z ; https://doi.org/10.1016/j.ijsolstr.2024.113047 .
- [조건부/미해결] 균질화를 세밀하게 하면 항상 오차가 개선되는가, 어떤 상태가 식별 가능한가, 희소 계측으로 얼마나 복원 가능한가, AI 대리모델이 새로운 온도·두께·재료에서도 맞는가. 반례와 연구 사례는 있으나 모든 패키지에 대한 보장은 없다. https://doi.org/10.1016/j.addma.2025.104749 ; https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.ijmecsci.2026.112032 ; https://doi.org/10.1016/j.compstruct.2025.119718 .
- [not found] 이웃 분야로부터 직접 전이 가능한 Si/EMC/PI의 온도의존 물성 수치, 자연온도, 전체 heating/cooling 및 held-out 두께의 동시 원자료, 실제 취급 한계, 이번 조사에서 적합한 모델의 독립 실측 결과. 기존 보고서의 반도체 물성/데이터 계획으로 해결해야 한다.
- [제안] 여기서 선택한 모델 계층, 실험 순서, 소산 검사, 정보행렬 및 위험 하한은 사용자 승인된 요구조건이 아니라 설계 후보이다. 합성 계산 및 논문 발표값 오차의 직접 검산을 실제 엔진 검증과 구분한다.

## 10. 이 관점이 우리 사례에서 바꾸는 것 → 출처 (최종 표)

| 변경 ID | 이웃 분야·최근 동향으로 추가하는 변경 | 근거 URL |
|---|---|---|
| X043-A01 | 두께 내부 비대칭·층간 박리 검사; 균질 CLT의 0곡률 반례를 회귀시험에 등록 | https://doi.org/10.1016/j.addma.2025.104749 |
| X043-A02 | 공정별 자연상태·경화도·실제 층두께 및 금형/척 해제 이력 보존, 지지 전후 ROI 고정 | https://doi.org/10.1007/s10443-024-10266-5 |
| X043-A03 | 수분·경화·완화의 독립 계측, 센서 절대 기준 점검 | https://doi.org/10.1016/j.compositesa.2021.106361 ; https://doi.org/10.1016/j.compstruct.2022.115967 ; https://doi.org/10.1016/j.coco.2024.101875 |
| X043-A04 | endpoint 고유변형률법과 경로 의존 축약 모델을 분리하고 두께 묶음·형상 전이 감도 검사 | https://doi.org/10.1007/s40964-026-01860-z |
| X043-A05 | 공개 AM Bench CAD·잔류탄성변형률·release 변위를 검증 포맷의 본보기로 등록; 공개 FE 입력 덱을 별도 참조 | https://doi.org/10.18434/mds2-2711 ; https://www.nist.gov/ambench/amb2022-01-benchmark-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-024-00388-w ; https://doi.org/10.1007/s40964-026-01860-z |
| X043-A06 | 독립 등온 물성 보정과 비등온 구성식 검증을 패키지 가열 fit보다 선행 | https://doi.org/10.1016/j.ijsolstr.2024.113047 |
| X043-A07 | profile likelihood·정규화 민감도·정보량으로 hold/램프/두께 시험 선정; 비식별 변수는 불확실 상태 유지 | https://doi.org/10.1038/s41540-023-00325-1 |
| X043-A08 | 상·하면 열구배 진단, 접촉·좌굴·다중 안정 모드에서 shell/3D 승격 | https://doi.org/10.1016/j.compstruc.2022.106757 ; https://doi.org/10.1016/j.compstruct.2023.117654 |
| X043-A09 | 가역 곡률 대조군을 추가하여 없는 히스테리시스를 만들어 내는 모델도 기각 | https://doi.org/10.1002/advs.202102077 |
| X043-A10 | 연속시간 물리 상태·소산 제약을 유지하고 학습은 구성식/FE 가속에 한정 | https://doi.org/10.1016/j.jmps.2023.105245 ; https://doi.org/10.1016/j.compstruct.2025.119718 |
| X043-A11 | 비용 최적화에서 물리 검증창·취급 clearance를 hard constraint로 분리 | https://doi.org/10.1007/s00158-023-03504-0 ; https://doi.org/10.1177/00219983251406709 ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
| X043-A12 | 시편 단위 단측 불확도·false-safe 분모·분포이동 및 abstention 계약, 실측 없는 안전 승인 금지 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://proceedings.neurips.cc/paper_files/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html ; https://standards.nasa.gov/standard/nasa/nasa-std-7009 |
