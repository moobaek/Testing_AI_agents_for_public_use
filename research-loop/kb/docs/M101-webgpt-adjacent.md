---
id: M101-webgpt-adjacent
question_id: M101
domain: manufacturing-processes
source: webgpt-adjacent
title: 차체 패널 점용접의 너깃 크기와 접합 품질
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_BODY_JOIN 행의 공정 모델·실측 연결 한계
---
# M101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M101 후속 연구 — 이웃 분야에서 가져오는 점용접의 축약 물리, 상태 추정, 실험 설계와 검증

조사 기준일: 2026-11-29. Deep Research 미사용. 일반 웹 검색 및 공개 출판사·기관 원문/초록 열람. 이 보고서는 일반 조사와 독립적으로 읽을 수 있지만, 일반 조사 내용을 반복하는 것이 아니라 설계 변경점을 제시한다.

## 0. 결론: 새로운 물리 공식 하나보다 '모델 계층 + 관측 계약 + 적용 범위'가 중요하다

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M101/webgpt.md (읽은 버전의 blob SHA a3456635ad777f5e6ce0d404b47f28025d868b91)는 축대칭 환형 저항–엔탈피 열망 R1, 접촉 성장, 용접성 범위, 표준 및 DP600/DP590 자료를 정리했다. 이번에는 그 R1을 폐기하지 않고 다음 세 가지 구분을 추가한다.

- **예측기(predictor)**: 설정한 전류·힘·시간·스택으로, 아직 용접하지 않은 부품의 열·융합 상태를 계산하는 보존식 기반 전방 모델.
- **관측기(observer)**: 실제 용접 중 측정된 전압·전류·변위·힘을 이용하여 보이지 않는 너깃 성장과 전극 상태를 추정하는 모델. 미래의 실측 신호를 미리 제공하지 않는다.
- **의사결정기(decision layer)**: 독립 검증된 범위에서 전류·펄스·힘·전극 정비의 후보를 비교한다. 물리 모델의 오차, 제품 품질 요건, 계측 불확도를 별개로 관리한다.

[제안] 기존 R1을 참조 모델로 남기고, 반복 계산용 R0A(계면별 전기·열 저항을 분리한 보존식 기반 저차 상태 모델), 필요 시 R2(다중 충실도 오차 보정), 별도의 O1(실시간 관측기)를 등록한다. 전방 모델과 O1의 출력은 형식이 같아도 증거의 의미가 다르다. 근거가 되는 이웃 분야 사례: Sulzer 등(2021) https://doi.org/10.5334/jors.309 ; Menon/Basak(2024) https://doi.org/10.1016/j.ijmecsci.2023.108786 ; Song 등(2026) https://doi.org/10.1016/j.jmapro.2026.08.056 .

[판정] 보존식과 검증 설계는 채택, R0A 수치 계수와 R2/O1의 정확도는 조건부, 모든 금속·도금·전극·펄스에서 검증된 단일 범용 모델은 not found. 실시간 관측기의 낮은 예측오차만으로 공장 시뮬레이터의 반사실 설정 최적화를 보증할 수 없다. 이 보고서는 새 물리 엔진 실행 결과가 아니다.

### 0.1 조사 범위와 근거의 구분

[확립] 보존 법칙·수학 정의. [관행] 계측·시험 설계 방식. [실험] 해당 논문이 실제 시험에서 보고한 결과. [피팅] 그 논문의 설정 또는 통계적 계수. [제한] 해당 연구의 가정, 외삽 불가 및 불확도. [제안] 문헌의 아이디어를 TAKT에 전용한 신규 설계(원문에서 검증한 모델이 아님). not found는 이번 공개 자료 조사에서 미확인이라는 의미이며 존재하지 않는다는 증명은 아니다.

대상은 차체 패널 겹침 점용접, 평탄한 두 장의 알려진 강판, 통전 중 축대칭으로 근사 가능한 단일 점이며 스택·도금·팁·냉각·가압 조건을 버전으로 구분한다. 알루미늄 및 배터리 탭은 비교 연구이지 강판 계수의 출처가 아니다. 세 장, 인접 용접점 우회, 실링재, 큰 간극·모서리, 배출은 별도 검증 전에는 미지원. 프로젝트 내부 공통 물리 엔진의 단위·물리 시간·상태 복원·공정별 어댑터 요구를 전제로 한다(내부 brief는 출판 근거 아님). 조사 기간은 2021–2026년 중심이며 일반 보고서와 중복하는 표준은 공통 계약 확인에만 쓴다.

## 1. 2021–2026년에 확인된 전용 후보: 어느 분야의 무엇을 가져오는가

| 분야 / 저자·연도·학술지 | 실제 연구의 범위 | TAKT에 가져올 것 / 가져오지 않을 것 | 출처 |
|---|---|---|---|
| 배터리 모델 소프트웨어: V. Sulzer, S. G. Marquis, R. Timms, M. Robinson, S. J. Chapman (2021), Journal of Open Research Software 9(1), 14 | PyBaMM의 표현식 트리·모듈형 풀이 | 공정별 모델과 공통 적분기 분리, 저차/고차 모델 교체 / 전기화학 반응식 자체는 전용 금지 | https://doi.org/10.5334/jors.309 ; https://ora.ox.ac.uk/objects/uuid%3A862a4fdb-7b85-4ed9-bbaf-686055fc966a |
| 배터리 계수 식별: Yun Young Choi, Seongyoon Kim, Kyunghyun Kim, Sanghyun Kim, Jung-Il Choi (2022; 2021 온라인), Energy Science & Engineering 10, 488–506 | Fisher 정보와 실험 전압 곡선에 기반한 파라미터 식별 | 측정 신호가 독립적으로 식별하는 계수만 보정 / 논문에서 선택된 15개 배터리 계수를 용접에 옮기지 않음 | https://doi.org/10.1002/ese3.1039 |
| 축소 차수: Nihar Sawant, Boris Kramer, Benjamin Peherstorfer (2023; 2021 preprint), Computer Methods in Applied Mechanics and Engineering 404, 115836 | 안정성 정규화·구조 제약을 포함하는 operator inference | 열망의 안정·부호·에너지 제약 / 수치 예제를 용접 실측 증거로 간주 금지 | https://doi.org/10.1016/j.cma.2022.115836 ; https://arxiv.org/abs/2107.02597 |
| 산업 데이터: Baifan Zhou, Tim Pychynski, Markus Reischl, Evgeny Kharlamov, Ralf Mikut (2022), Journal of Intelligent Manufacturing 33, 1139–1163 | 두 생산라인 27대의 데이터로 과거 용접 이력 기반 품질 예측 | 전극 정비 이력·프로그램·시계열 그룹 / 설비 Q 지표를 실측 단면으로 치환 금지 | https://doi.org/10.1007/s10845-021-01892-y ; https://link.springer.com/article/10.1007/s10845-021-01892-y |
| 제어 안전 제약: Xavier Bombois, Marco Forgione (2022), IEEE CCTA | 초기 동특성 모델로 위험한 제어 후보 탐색 제약, 시뮬레이션 예 | 실험 후보의 안전 영역 / 용접 설비 실증이라고 해석 금지 | https://doi.org/10.1109/CCTA49430.2022.9966099 ; https://aris.supsi.ch/handle/123456789/66281 |
| 배터리 탭: Pawan Veeresh, Hongliang Wang, Hui-ping Wang, Jay Oswald (2023), Journal of Materials Processing Technology 322, 118192 | 얇은 고전도 이종 금속의 전기·열 접촉저항을 계산·실험에서 분석 | 열저항과 전기저항의 독립 상태 / 탭의 계면계수를 차체로 복사 금지 | https://doi.org/10.1016/j.jmatprotec.2023.118192 |
| 화학 공정 RTO: Dinesh Krishnamoorthy, Francis J. Doyle III (2023), AIChE Journal 69(4), e17993 | 정상상태 안전 Bayesian 최적화, Williams–Otto 반응기 예 | 외부 제약이 있는 후보 선별 / 정상상태 안전 확률을 용접 펄스의 과도 안전으로 해석 금지 | https://doi.org/10.1002/aic.17993 |
| 도포·이종 접합: Christian Hagen, Franz-Josef Klinkenberg, Ralf Ossenbrink, Vesselin Michailov (2023), International Journal of Advanced Manufacturing Technology 127, 5679–5690 | 냉간 분사 중간층을 통한 Al–강 점용접, 단면·기공 | 별도의 재료 계면과 상태 전이 / 균질 단일 용융원 모델의 무조건 적용 금지 | https://doi.org/10.1007/s00170-023-11897-x |
| 통계: Rina F. Barber, Emmanuel J. Candès, Aaditya Ramdas, Ryan J. Tibshirani (2023), Annals of Statistics 51(2), 816–845 | 교환가능성이 깨지는 분포 이동에서 conformal 예측 | 전극 수명·라인 이동에 따른 불확도 재검증 / 임의 OOD에서 보장 금지 | https://doi.org/10.1214/23-AOS2276 |
| 레이저 적층: Abdullah Al Amin 등(2024), npj Computational Materials 10, 37 | NIST 벤치마크와 물리 유도 열원 보정 | 유효 열원 모양을 기하 관측과 함께 보정 / 레이저 키홀·흡수 계수 자체 금지 | https://doi.org/10.1038/s41524-024-01198-6 |
| 적층 다중 충실도: Nandana Menon, Amrita Basak (2024), International Journal of Mechanical Sciences 263, 108786 | 해석 열원과 SS316L L-DED 실험을 GP로 융합 | 저차 모델과 실제 단면의 오차 학습 / 5% 수준의 저자 결과를 용접 보장으로 전용 금지 | https://doi.org/10.1016/j.ijmecsci.2023.108786 |
| 적층 계측: Jordan S. Weaver, David Deisenroth, Sergey Mekhontsev, Brandon M. Lane, Lyle E. Levine, Ho Yeung (2024), Integrating Materials and Manufacturing Innovation 13, 363–379 | AM Bench 2022 IN718 단면 및 불확도 예산 | 시험 조건 공개·정답 독립·원 이미지와 측정값 보존 / 해당 광학 오차 수치 직접 전용 금지 | https://doi.org/10.1007/s40192-024-00355-5 |
| Al 점용접 정비: A. Nikitin, D. Turabov, E. Ermilova, A. Evdokimov, R. Ossenbrink, H. Seidlitz (2025; 2024 온라인), Welding in the World 69, 449–458 | AW5182 전극 표면 열화와 초기 동저항 | 전극 상태를 공정 간 전달되는 상태로 / Al의 열화 수치와 강판의 수명 혼용 금지 | https://doi.org/10.1007/s40194-024-01872-9 |
| 신규 강종: Vahid Feizollahi, Ali Bahmani, Nima Nadimi, Mohammad Reza Salmani, Majid Pouranvari, Yeong-Do Park, Rouholah Ashiri (2025), Scientific Reports 15, 30012 | QP980 도금/무도금 4펄스, 단면 및 인장전단 | 열원 분배의 상태 및 스택별 홀드아웃 / 일반 강종 계수로 복사 금지 | https://doi.org/10.1038/s41598-025-14174-x |
| 전이학습: Gabriel Antal, Giulia Bruno, Valentino Razza, Manuela De Maddis (2026), International Journal of Advanced Manufacturing Technology 143, 6991–7003 | 전단하중 학습 자료와 너깃 직경 자료 간 전이 | 공통 표현+신규 도메인 재보정 / 하중과 직경을 동일한 관측량으로 간주 금지 | https://doi.org/10.1007/s00170-026-17898-w |
| 통계 실험설계: Wei Li, Liming Zhou (2026), Metals 16(8), 924 | B1500HS/HC340/590DP 순차 실험, 응답면 및 다목적 평가 | 저차 모델의 실험 조건 선별 / 응답면을 시간 진화식으로 전용 금지 | https://doi.org/10.3390/met16080924 |
| 준지도 물리 제약 ML: Qiang Song, YuJun Xia, XuPeng Li, PeiHao Geng, WenLong Xu, SiZhe Niu, ShanHui Chen, YongBing Li (2026-11-15), Journal of Manufacturing Processes 177, 811–830 | RNGPF 실시간 성장 추정, 다중 센서·최종/부분/무라벨 자료 | causal streaming observer, 상태 캐시 / 관측 데이터 없는 반사실 예측 보증 금지 | https://doi.org/10.1016/j.jmapro.2026.08.056 |

접근 수준: Springer·Nature 및 NIST의 여러 공개 HTML 전문을 읽었다. Veeresh, Menon, Song 등은 출판사 초록과 공개 섹션/기관 기록까지 확인했으며 전문 미확인 부분은 아래 구체적으로 표시한다. Li/Zhou의 출판사 검색 색인에서 식·표·부록 설명까지 확인했으나 직접 open은 실패했다. 위 출처의 계측/수치 의미를 서로 섞지 않는다.

## 2. (a) 공정 경계: 전기화학·배터리 제조와 산업 통계가 알려주는 상태 소유권

### 2.1 세 개의 물리적 시간층

[제안] 배터리의 모듈형 모델 아키텍처를 따라 다음 계약을 고정한다. (1) spot 내부 squeeze/on/off/hold/release의 물리 시계(s); (2) 연속 spot 사이 전극 냉각·오염·마모 상태; (3) 공장 사건 시계, 로봇 이동·정비·부품 완료 및 자원 원장. 전극은 설비 자산, 응고된 용접부는 부품/조인트, 전기 공급은 외부 자원 계통이 소유한다. 식별한 모델 구조가 동일해도 각 소재·도금·전극의 물성 및 유효계수는 독립 버전으로 관리한다. 전용 근거: https://doi.org/10.5334/jors.309 ; https://doi.org/10.1007/s10845-021-01892-y ; https://doi.org/10.1007/s40194-024-01872-9 .

### 2.2 측정 항목: 명령과 실제 응답을 구분

| 변수·단위 | 측정 경계 및 권고 기록 | 전용 근거 |
|---|---|---|
| 스택 각 장 t_i [mm], 겹침 길이 [mm], 코팅 두께 [µm] | 교정 마이크로미터·단면; 강종/heat/표면/순서, 각각의 두께 및 코팅 포함 여부, 앞선 용접점 위치 | QP980 Table 1, Fig.1: https://doi.org/10.1038/s41598-025-14174-x |
| I_cmd(t), I_meas(t) [A]; U_meas [V] | 2차측 전류계와 전압 탭, 동기 시계, RMS/peak 및 AC 주파수, upslope·downslope·pulse/rest, 원시 샘플 | https://www.iso.org/standard/39997.html ; https://doi.org/10.1007/s40194-024-01872-9 |
| F_cmd,F_meas [N], 공급압 p_air [Pa], 변위 s_e [m] | 힘 교정 또는 교정된 스트레인 센서, 실제 팁 힘·정착·열팽창 반응, 공압을 힘으로 직접 대입 금지 | https://www.iso.org/standard/44795.html ; https://doi.org/10.1007/s00170-026-17898-w |
| t_sq,t_on,t_off,t_hold [s] | 컨트롤러 설정과 계측 시각 모두 보관, pulse별 이력, 샘플 시각과 지연 기록 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12357880/ ; https://doi.org/10.1007/s00170-026-17898-w |
| 팁 형상 d_e, 곡률 [mm], 표면 거칠기 S_z [µm], 용접 횟수 n_w [회] | 팁 형상, 드레싱 직전/직후, 냉각수·이력, 표면 현미경; 전극 접촉 면적·융합 직경과 별도 | https://doi.org/10.1007/s40194-024-01872-9 |
| 냉각 유량 q_v [L/min 또는 m³/s], T_in,T_out [K] | 공급·귀환, 공유 설비의 배분 경계; 순환량과 실제 보충수 분리 | https://doi.org/10.1007/s40194-024-01872-9 ; https://doi.org/10.1007/s00170-026-17898-w |
| 단면 d_FZ, h_FZ, 압흔 [mm] | 측정 축·중심 위치·에칭·이미지 스케일 및 판독자, SS 계면별 치수 | https://www.iso.org/standard/81124.html ; https://doi.org/10.1038/s41598-025-14174-x |
| 전단 F_peak [kN], 파단까지 에너지 [J], 모드 | 동일 조건 별도 시편의 lap-shear, 하중–변위 및 파괴 모드; 하나의 시편을 단면 절단과 파단시험 양쪽의 동일 개체로 가정하지 않음 | https://www.iso.org/standard/61273.html ; https://doi.org/10.1038/s41598-025-14174-x |

[실험] Antal 등(2026)의 표적 DP590 연구는 공압 설정과 실제 힘의 과도 반응을 구분했다. 힘 신호 취득은 Kistler 9232A, NI cRIO 9035, 40 kHz, 단면의 실제 치수는 금속조직 시험으로 확보했다. §2.2–2.3 및 Figs.3–4 https://link.springer.com/article/10.1007/s00170-026-17898-w . 센서 전체 교정 불확도는 not found. 샘플링 주파수가 곧 물리 모델 정확도를 의미하지 않는다.

[확립/정의] 전압 탭 사이의 유효 전기 에너지와 저항:

$$
E_{\mathrm{tap}}=\int_0^{t_f}U_{\mathrm{res}}(t)I(t)\,dt,\quad
R_{\mathrm{eq},k}=\frac{\int_{t_k}^{t_{k+1}}U_{\mathrm{res}}I\,dt}{\int_{t_k}^{t_{k+1}}I^2dt}.
$$

U_res [V]는 유도 성분 보정 후 전압, I [A], t [s], E_tap [J], R_eq [Ω]. 분모 0은 미정의. 구간의 전류 제곱 평균을 사용하여 AC 및 MFDC 파형을 구분한다. 에너지 원장 전체는 1차 입력 전력의 별도 적산으로 관리한다. 근거 https://www.iso.org/standard/39997.html ; https://doi.org/10.1007/s40194-024-01872-9 . 냉각 에너지의 열수지 및 전극 경계 정의는 기존 보고서에 따르되 레시피에 실제 냉각 이력을 붙인다.

## 3. (b) 모델 구조의 전용: 계면 저항, 공간 축약, 관측기

### 3.1 접촉 저항을 합성하는 방법 — 배터리 탭과 코팅의 교훈

Veeresh 등(2023)의 배터리 접합 연구는 고전도 얇은 이종 금속에서는 계면 전기·열 저항이 전력 발생 위치와 열 이력을 좌우한다고 보고했다. https://doi.org/10.1016/j.jmatprotec.2023.118192 . Hagen 등(2023)의 중간층 접합에서는 다공성 코팅의 변화와 이종재 접합이 함께 나타났다. https://doi.org/10.1007/s00170-023-11897-x . [제한] 이는 강판의 열원 위치나 계수를 정하는 직접 증거가 아니다. 그러나 모든 인터페이스를 동일한 하나의 상수로 처리하는 엔진 설계의 위험을 보여준다.

[확립/이상화] 계면 j에서 균일한 전류 경로와 유효 면적 A_j를 갖는 막형 저항과 열컨덕턴스를 쓰면

$$
R_{c,j}=\frac{r''_j}{A_j},\qquad
G_{c,j}=h_j A_j,\qquad
P_{c,j}=I_j^2R_{c,j},\qquad
q''_{c,j}=P_{c,j}/A_j.
$$

R [Ω], r'' [Ω m²], A [m²], h [W/(m² K)], G [W/K], I_j [A], P [W], q'' [W/m²]. j는 ES(전극–판재) 또는 SS(판재–판재). r''는 실접촉과 겉보기 접촉을 분리할지에 따라 정의가 달라지므로 실제 계측 방법과 면적 정의를 고정한다. 수축저항 및 막 효과의 구분은 일반 보고서의 Babu/Rogeon 자료에 이미 있다: https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127 .

동일 전류 경로에서 r'' 고정, A_j 증가라면 P_c∝A_j^(-1), q''∝A_j^(-2); 일정 전압 또는 우회전류가 존재하면 이 추론은 달라진다. 이것은 위 식의 수학적 귀결이지 실험적 성장법칙은 아니다. 접촉 면적 성장과 금속 연화, 막 분해, 국소 전기·열 전도의 상호작용을 별도 상태로 둔다. 열접촉계수 h_j를 r''_j로부터 모든 재질에 대해 자동 도출할 근거는 not found. 특히 산화막·다공성 층·열저항을 무시한 동일 재질 상수 전용을 금지한다.

### 3.2 R0A: 에너지 보존형 저차 모델 제안

레이저 적층 분야는 모든 유체·증기 현상을 직접 풀기보다 관측량에 적합한 유효 열원 분포를 보정하기도 한다. Al Amin 등(2024)은 NIST AM Bench의 열 이력과 단면을 비교하기 위해 원통형 열원 모형을 보정하고 열원 파라미터화의 영향을 평가했다. https://doi.org/10.1038/s41524-024-01198-6 . 레이저의 에너지 흡수율, 스캔 속도, 키홀 경험식을 점용접에 직접 이식하지 않고, **복잡한 물리를 축약할 때 에너지 보존과 공간 관측량을 함께 유지한다**는 원리만 가져온다.

[제안] R1의 전기–열망을 다음의 소수 상태로 집계한다. 최소 후보는 각 판재 중심과 계면 인접 영역, 주변 판재와 전극 열싱크를 구분하고, 접촉 반경과 누적 용융 반경을 구분한다. 도금의 발열이 벌크로 이동하는 경우를 지원하기 위해 적어도 SS 열원과 벌크 열원은 독립 링크로 둔다. 한 개의 최고온도만으로 직경과 침투를 동시에 식별했다고 주장하지 않는다.

$$
E_i^{k+1}=E_i^k+\Delta t\left[\sum_j w_{ij}P_j+\sum_l G_{il}(T_l-T_i)+G_{ic}(T_c-T_i)\right],
\quad P_j=I_j^2R_j,\quad \sum_i w_{ij}=1.
$$

i,l: 열 노드, j: 전기 링크, E_i [J], Δt [s], w_ij 무차원 발열 배분, P_j [W], G_il=G_li [W/K] (대칭 내부 링크), T [K], c는 냉각 경계. E_i는 고상·액상 엔탈피의 적분 상태이며 온도는 단조 엔탈피 관계로 역산한다. 모든 내부 열교환은 전체 합에서 상쇄된다. 접촉이 끊긴 상태는 전기 경로 없음으로 처리한다. 일반 열수지 근거 https://eagar.mit.edu/publications/Eagar069.pdf ; 공간 보정의 이웃 근거 https://doi.org/10.1038/s41524-024-01198-6 .

[제안] 간소화된 접촉 반경 a_j 상태:

$$
a_{j,k+1}=a_{j,k}+(1-e^{-\Delta t/\tau_j})(a_{\rm eq,j}(F,T,z_j)-a_{j,k}),\qquad
A_j=\pi a_j^2.
$$

a 및 a_eq [m], τ [s]는 이력 완화 시간, z_j는 도금/표면 상태, F [N]. a_eq는 별도 가압·가열 시험에서 측정한 곡선 또는 작은 표로 정의한다. 출처의 접촉 물리를 응용한 상태식이며 논문이 이식을 검증한 것이 아니다. https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2023.118192 . τ_j와 a_eq 전체 독립 측정값 및 강종별 유효 범위: not found.

[제안] R0A의 용융 체적·너깃 크기 계산은 다음 중 하나를 선택한다.

- R1의 축대칭 환형 셀을 매우 적은 구간으로 축소하고 각 셀의 용융 이력을 기록.
- 온도·엔탈피의 공간 모드 몇 개로 재구성한 T(r,z,t)에서 각 SS 계면의 융합 경계를 찾음. 데이터가 부족하면 전체 융합 부피와 두께는 미지원으로 표시.

$$
d_{{\rm FZ},j}=2\sup\{r:\text{중심과 연결된 융합 이력이 계면 } j \text{ 에 존재}\}.
$$

d와 r [m], 출력을 mm로 환산한다. 실제 금속조직 경계에 해당하는 고상선/액상선 기준은 별도 선언하고 검증한다. 최대 용융 이력은 재응고 후에도 남기지만 배출 또는 파손 후 최종 건전한 융합 영역과는 일치하지 않을 수 있다. 단일 축대칭 경계가 성립하지 않는 경우는 별도 R1/3D 해석 또는 미지원. 공간 치수의 관측 근거 https://doi.org/10.1038/s41598-025-14174-x ; 이웃 분야의 단면 모델 검증 근거 https://doi.org/10.1007/s40192-024-00355-5 .

[계산 선택] R0A의 상태 수, 온도 모드 수, Δt는 실제 R1 대비 수렴 및 성능 비교 전 확정하지 않는다. 에너지 잔차, 직경 오차 mm, 침투 오차 mm, 시뮬레이션 실행시간 s/spot 및 상대 속도비를 함께 측정한다. 빠른 것만으로 채택하지 않는다. R0A의 공개 구현과 실측 오차: not found.

### 3.3 안정성 보존 축소 모델 — 수치해석·제어의 전용

Sawant, Kramer, Peherstorfer(2023)는 고차 계산의 상태 이력에서 저차 동역학 연산자를 추정하면서 구조·안정성을 유도하는 정규화를 연구했다. https://doi.org/10.1016/j.cma.2022.115836 ; https://arxiv.org/abs/2107.02597 . [제한] 보고된 성공은 그 연구의 수치 예제이며 RSW 엔탈피·접촉 상변화의 검증이 아니다.

[제안] R1의 계산 상태를 무차원화하고 적절한 저차 상태 z [무차원]로 투영한 뒤 필요할 때만

$$
\dot z=A z+H(z\otimes z)+B u+b,
$$

를 학습한다. u는 사전 스케일링한 전류제곱, 힘, 경계온도 등의 무차원 입력; A,H,B,b의 시간 차원은 s⁻¹, ⊗는 Kronecker 곱. 예시 목적함수:

$$
\min_{\Theta}\sum_{k=1}^{N}\|\dot z_k-\hat f_{\Theta}(z_k,u_k)\|^2+\lambda\|H\|_F^2.
$$

잔차는 s⁻¹, λ는 선택한 정규화의 무차원 가중치(잔차와 H가 같은 단위인 경우), N은 학습 시점 수이지 독립 실험 수는 아니다. 추가로 양의 열용량, 비음수 열저항·열컨덕턴스, 내부 열유량 상쇄 및 엔탈피 역산 가능성을 검사한다. 임의 A의 음의 대칭부만으로 비선형 상변화 전역 안정성을 보증하지 않는다. 이 식은 원문의 아이디어를 사용한 제안이며 전체 계수 및 검증값 not found.

### 3.4 O1: 소프트 센서와 인과적인 순차 추정

[제안] 전방 상태 x=(E_i,a_j,z_j,융합 이력,전극상태)를 사용하고 관측 y=(U,F_meas,s_e,필요한 경우 실제 냉각 계측)로 추정한다.

$$
x_{k+1}=f(x_k,u_k;\theta)+w_k,\qquad
y_k=g(x_k,u_k;\theta)+v_k.
$$

각 성분은 위 절의 SI 단위, w,v는 같은 단위의 모델·관측 오차. 상태·관측마다 서로 다른 단위를 사용하므로 필터 또는 학습 시 스케일과 공분산을 명시한다. 관측 갱신은 실제 센서가 존재할 때만 시행한다. 순방향 상태 추정에 EKF, UKF, 제약 최적화 또는 causal TCN을 비교할 수 있으나 정확도·관측가능성이 입증된 특정 선택은 not found. 근거가 되는 최신 RSW 관측: https://doi.org/10.1007/s00170-026-17898-w ; https://doi.org/10.1016/j.jmapro.2026.08.056 .

[실험/2026 동향] Song 등, RNGPF(2026-11-15, Journal of Manufacturing Processes)는 저항·변위·누적 에너지와 용접 메타데이터를 사용해 성장 궤적을 추정했다. 출판사 초록상 13종 AHSS 스택, 1693 welds; 다섯 미관측 조건 시험 집합의 평균 제곱 오차가 0.10 mm² 미만, 평균 허용대 포함률 92% 초과, 상태 캐시 추론 0.3043 ms/step을 보고한다. 0.10 mm²의 제곱근은 약 0.316 mm이나 연구의 MSE 집계 및 시험별 분포를 확인하지 않고 개별 오차 한계라고 해석하면 안 된다. 수치 출처: https://www.sciencedirect.com/science/article/abs/pii/S1526612526008133 ; https://doi.org/10.1016/j.jmapro.2026.08.056 . 출판사 섹션 미리보기에 6 mm CuZr 팁, 냉각 11.3 L/min, 일부 최대 전류 9 kA의 테스트 설명이 있다. 전체 원시 시계열, 궤적 라벨의 각 출처와 계측 불확도, 상세 허용대 정의, 코드·학습 가중치: not found; 직접 전문 열람 실패. 따라서 자체 재현·생산 배포로 격상하지 않는다.

[제안] 초기 지연, 정상 성장, 포화의 궤적 제약을 정상 비배출 융합 이력에만 적용한다. 예를 들어

$$
L_{\rm grow}=\frac{1}{N_t-1}\sum_{k=1}^{N_t-1}\max(0,\hat d_k-\hat d_{k+1})^2
$$

d는 mm, N_t는 한 spot 내 샘플 수, 손실은 mm². 배출·분리·현재 액상 직경에는 강제 단조 규칙을 적용하지 않는다. 가중치는 검증 전 결정하고 소실된 에너지를 단조성으로 은폐하지 않는다. 출처의 물리 제약 아이디어를 재구성한 식이지 원문의 정확한 loss 수식이 아니다. https://doi.org/10.1016/j.jmapro.2026.08.056 ; https://doi.org/10.1038/s41598-025-14174-x .

### 3.5 생산 이력 및 전극 상태 — 산업 통계와 설비 정비의 전용

Zhou 등(2022)은 생산 프로그램과 이전 spot의 의존성을 활용하여 다음 용접의 설비 품질지표를 예측했다. 일부 고급 특징에서 오히려 과적합이 나타났고 해석되지 않는 이상점도 남았다(§Results, Tables 3–8). https://link.springer.com/article/10.1007/s10845-021-01892-y .

Nikitin 등(2025)은 AW5182의 전극 표면 열화와 통전 초기 저항을 관련지었다(Figs.8–9, §3). https://doi.org/10.1007/s40194-024-01872-9 . 초기 저항은 너깃 그 자체가 아닌 표면 상태의 정보일 수 있다.

[제안] 설비 상태 w_m=(n_w,S_z,a_e,T_e,z_surface,정비 ID)를 spot m과 m+1 사이 전달. n_w [회], S_z [µm], a_e [m], T_e [K], 기타는 분류 또는 보정된 연속값. 상태 전이 w_(m+1)=g_w(w_m,u_m,냉각시간,정비)로 처리한다. 드레싱 시 새 팁과 동일하다고 가정하지 않고 재측정된 상태로 재초기화. 현장 강판의 g_w 계수, 드레싱 후 초기 분포 및 전극 수명: not found. 용접 횟수만으로 고정 수명을 단정하지 않는다. 이웃 근거 위 두 논문.

## 4. (c) 계수 식별 및 유효 범위: 수치의 종류부터 분리

### 4.1 배터리 시스템 식별의 전용

Choi 등(2022)은 배터리 방전 데이터로 모델 파라미터의 식별가능성을 진단하고 정보가 있는 부분집합을 고르는 방법을 제안했다. https://doi.org/10.1002/ese3.1039 . 이는 전압 하나로 모든 내부 파라미터를 결정할 수 없다는 용접 모델의 문제에 적용할 수 있다.

[확립/정의, 적용은 제안] 독립 계수 θ를 기준값 θ_ref로 스케일링한 무차원 p, 측정벡터 y의 단위에 맞는 공분산 Σ_y로

$$
S_{mi}=\partial y_m/\partial p_i,\qquad \mathcal I=S^\top\Sigma_y^{-1}S.
$$

m은 관측 성분·조건·시각, i는 파라미터 번호. S의 각 행은 y_m 단위, Σ_y의 m,n 성분은 y_m y_n 단위, 정보행렬 I는 무차원. I의 고유값과 민감도 열의 선형 종속을 조사하고 상대적으로 식별 불가인 조합은 하나의 유효계수로 묶거나 독립 계측을 추가한다. 전체 데이터가 독립이라고 가정하지 말고 같은 시편의 시계열 상관을 반영한다. D-optimal 실험선택은 식별 가능한 공간에서 log det(I) 증가를 사용할 수 있다. 임의 작은 regularizer로 진짜 식별가능성의 결손을 가리지 않는다. 출처 https://doi.org/10.1002/ese3.1039 .

[제안] 접촉저항·접촉 면적·냉각·물성·열원 배분을 동시에 단면 하나로 피팅하지 않는다. 예를 들어 R=r''/A에서는 r''와 A를 동일 비율로 곱해도 R이 같다. 저항 측정만으로 둘을 분리할 수 없다는 것은 대수적 반례다. 정상온도 접촉 시험, 온도 및 힘 변화, 단면 또는 압흔, 냉각 독립 시험, 서로 다른 pulse/rest를 순서 있게 사용한다. 후보 계수, 단위 및 독립 자료:

| 계수 | 단위 | 측정 제안 및 확보 상태 |
|---|---|---|
| r''_ES,r''_SS(p,T,z) | Ω m² | 별도 접촉 시험과 전압 탭·면적; 신규 Veeresh 논문의 수치표 전문 not found. 기존 Babu/Rogeon은 일반 조사 참조. https://doi.org/10.1016/j.jmatprotec.2023.118192 |
| h_ES,h_SS | W/(m² K) | 열유량과 계면 ΔT, 압력·표면·온도별; 이번 인접분야 조사에서 차체 대상 독립 수치 범위 not found. https://doi.org/10.1016/j.jmatprotec.2023.118192 |
| a_eq, τ | m, s | 가압 중 접촉/압흔 이력과 관측 지연 분리; R0A용 독립 실측 not found. https://doi.org/10.1007/s00170-026-17898-w |
| w_ij | 무차원 | 열원 분배, 온도/단면 검증; 2025 QP980은 열원 위치 변경의 근거이나 독립 배분율 not found. https://doi.org/10.1038/s41598-025-14174-x |
| 열용량·열전도 및 잠열 | J/K, W/(m K), J/kg | 강종별 온도 의존 측정물성 및 소재 certificate; 이번 보고서에서 신규 차체 물성표 not found. 기존 일반 조사 참조. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M101/webgpt.md |
| 전극 상태 전이계수 | 상태별 상이 | 여러 팁의 반복 수명 이력 및 실제 단면 연계; 강판에 적용 가능한 수치 범위 not found. https://doi.org/10.1007/s40194-024-01872-9 |

### 4.2 공개된 수치: 계수, 측정 조건, 적용 범위를 혼동하지 말 것

| 연구 | 논문의 수치·조건 | 성격과 전용 한계 / 출처 |
|---|---|---|
| Li/Zhou, 2026, Metals, Al–Si-coated B1500HS/HC340/590DP | Eq.(1): 포화 직경 약 6.3 mm, k 약 1.2 kA⁻¹, I0 약 5.1 kA. 고정 F=3.0 kN, 첫/둘째 펄스 12/15 cycle, I1=4.0–8.5 kA, I2=I1+0.5 kA | 피팅값, 해당 스택·펄스의 최종 직경-전류 곡선, 시간 성장 계수 아님. https://www.mdpi.com/2075-4701/16/8/924 |
| 같은 연구 | Eq.(6), Table 10: 20-run CCD, d_L=6.509+0.184x1−0.099x3+0.051x4−0.143x1²−0.120x3²−0.153x4²−0.028x1x3−0.010x1x4 [mm]. x1=(I1[kA]−7.65)/0.15, x3=(F[kN]−3.15)/0.35, x4=(t1[cycle]−12.5)/1.5. x는 무차원 | 국소 응답면 회귀계수 모두 mm. 원문 Eq.(7) 전단 응답면의 전체 30-run 원장 not found, 연구 자체도 국소 보정으로 한정. https://doi.org/10.3390/met16080924 |
| Feizollahi 등, 2025 | QP980 2 mm 두 장, GI 두께 5.94 µm, 팁 8 mm, AC 50 Hz, 5–11.5 kA를 0.5 kA씩, 5 kN, 네 펄스 | 스택별 실제 실험 설계 범위이지 모든 해당 구간이 합격 lobe가 아님. https://pmc.ncbi.nlm.nih.gov/articles/PMC12357880/ |
| Antal 등, 2026 | GI40/40-U DP590 1 mm, 팁 5 mm, 냉각 4 L/min, 8–14 kA, 공압 1–2.2 bar, 250 ms(25/200/25 ms) | 실험 설정, 힘의 Pa→N 환산계수 not found, 정상·불량 모두 포함. https://link.springer.com/article/10.1007/s00170-026-17898-w |
| Nikitin 등, 2025 | AW5182 0.85 mm Ti-Zr 코팅, 1000 Hz MFDC, 냉각 9 L/min; SPATZ Multi04 20 kHz, 전압 ±16 V 범위에서 읽기값 ±1%, 전류 200 kA까지 읽기값 ±3% | 장비 명시 정확도 및 실험 조건, 강판의 센서나 계수로 전용하지 않음. https://link.springer.com/article/10.1007/s40194-024-01872-9 |
| Song 등, 2026 | MSE <0.10 mm², 허용대 평균 포함률 >92%, 0.3043 ms/step | 연구의 관측 예측 성능, 물리 계수가 아니며 다른 설비의 수락 한계 아님. https://doi.org/10.1016/j.jmapro.2026.08.056 |
| Menon/Basak, 2024 | 레이저 SS316L 융합 폭·깊이가 연구에서 실험치 대비 5% 이내라고 보고 | 인접 공정의 성능 사례; 점용접 공차와 무관. https://doi.org/10.1016/j.ijmecsci.2023.108786 |

[피팅/한계] Li/Zhou의 logistic 식 d(I)=d_max/[1+exp(−k(I−I0))]에서 d [mm], I 및 I0 [kA], k [kA⁻¹]. 그 자체로 I가 매우 낮아도 양의 d를 반환하므로 미융합 검출에는 별도 문턱이 필요하다. 포화식은 고전류 배출 후 건전 치수 감소를 표현하지 못한다. 전류 변화의 정적 곡선에서 d(t)의 시간상수 τ를 추론할 수 없다. 이 식의 독립 계측 계수라고 부르면 안 된다. 출처 https://www.mdpi.com/2075-4701/16/8/924 .

### 4.3 중요한 외삽 실패: 새 근거가 바꾸는 operating envelope

| 조건 | 실패 메커니즘 또는 관측 | 모델 결정 / 출처 |
|---|---|---|
| 도금/무도금 변경 | QP980 논문의 코팅 시편은 저전류 너깃 형성이 늦으나 그 이후에는 더 큰 너깃이 관측됨. 두 열원 분포가 다르고 모재 탄소 함량도 다름 | 단일 접촉저항 배율로 전 구간을 일반화 금지, 스택별 모델·계수와 교란 표시. https://doi.org/10.1038/s41598-025-14174-x |
| 알루미늄 전극 열화 | Nikitin 등 초기 저항과 전극 표면 변화의 연관; 양극 중심의 실험 | 초기 저항을 직접 너깃 반경으로 변환하지 않으며 팁 상태 별도. https://doi.org/10.1007/s40194-024-01872-9 |
| 박막·이종 전도재 | 배터리 탭 연구는 전기 및 열 접촉저항의 역할을 강조 | 동일 열원 위치·강판 계수 복사 금지. https://doi.org/10.1016/j.jmatprotec.2023.118192 |
| 코팅 다공성 중간층 | Hagen 등의 50 ms에는 결합이 형성되지 않았고, 100–200 ms 사이 너깃이 시작되며 중간층 조직도 변함(해당 연구) | 도금 상태/이종 계면 전이 없으면 미지원. https://doi.org/10.1007/s00170-023-11897-x |
| LME | Arun Lalachan, Siva Prasad Murugan, Woo-Sung Jin, Yeong-Do Park (2023), JMPT 318, 118009: 너깃이 전극 접촉보다 커지는 시점과 열구배·균열의 관계를 연구 | d_FZ와 전극 접촉 직경을 독립 출력, LME를 직경 증가만으로 안전 판단 금지. 전문/범용 임계치 not found. https://doi.org/10.1016/j.jmatprotec.2023.118009 |
| 높은 열입력·배출 | QP980에서 고전류의 너깃 폭 감소 및 압흔 증가 관측 | 비배출 단조 성장 모델에서는 OOD; 불량 발생률은 독립 자료가 있어야 출력. https://doi.org/10.1038/s41598-025-14174-x |
| 펄스 사이 휴지 및 열 축적 | NIST의 레이저 pad와 단일 track은 열 이력이 달라 단면 차이 발생. RSW에도 누적 에너지와 경계 열손실이 경쟁한다는 모델적 유비 | 같은 E_tap이어도 궤적을 보존하고 별도 시간 이력 검증. 레이저 수치 전용 금지. https://doi.org/10.1007/s40192-024-00355-5 |

[제안] 프로파일 유효 범위를 소재/도금/스택/전극/장비의 범주형 일치, 전류·힘·펄스·냉각의 시험 범위, 접촉 및 초기 상태, 배출·LME·우회 여부로 정의한다. 단순 각 입력의 min/max 상자만으로 미시험 조합을 검증 범위라고 표시하지 않는다. 스택별 확정된 차체 운전 한계와 확률 모델: not found. 실제 용접성 시험의 표준 경계는 ISO 18278-2:2016 https://www.iso.org/standard/52317.html 를 사용한다.

## 5. (d) 공개 단면·인장전단과 불확도: 일반 조사에 없는 추가 자료

### 5.1 A-D1: Feizollahi 등(2025) — 실제 차체용 QP980, 네 펄스 비교

Scientific Reports 15, 30012, https://www.nature.com/articles/s41598-025-14174-x ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12357880/ ; DOI https://doi.org/10.1038/s41598-025-14174-x .

| 찾을 위치 | 관측·실험 조건 |
|---|---|
| Table 1 및 Fig.1 | QP980 2 mm, 도금 약 5.94 µm; 무도금 C=0.216 wt%, 도금 C=0.183 wt%. 따라서 도금만 무작위로 바꾼 완전 통제 실험으로 간주하지 않음 |
| Table 2 및 Fig.2 | AC, 1 cycle=0.02 s; 힘 5 kN, squeeze 65 cycles, 9-2-9-2-9-2-9 cycles, hold 20 cycles, 전류 5–11.5 kA / 0.5 kA 단계, RWMA Class 2 절두원추형 팁 면 8 mm |
| Fig.3b | 인장전단 시험편 및 하중 방향; 시편 25×100 mm, 금속조직용 25×25 mm |
| Figs.6–7 | 단면 및 치수 라벨, 광학·SEM, 무도금/도금 비교 |
| Fig.10(a–e) | 너깃 치수, corona bond, 압흔 및 정의; 축·도표를 먼저 확인하고 직경·침투 명칭 혼용 금지 |
| Fig.11 | 8 kA 미세경도, 하중 200 g, 15 s 유지, 200 µm 간격(장비 설정) |
| Fig.12, Table 3 | 8 kA 무도금 F_peak=28.1 kN, 최대 변위 L_max=2.09 mm; 도금 24.0 kN, 2.16 mm |
| Table 4, Fig.13 | 파괴 모드 비교, 해당 연구가 보고한 전이 전류 무도금 9.5 kA, 도금 9.0 kA |

모든 표 값의 위치와 출처 위 논문(출판사 본문과 PMC 검색 색인 Table 1–3 확인). 기기: Zeiss Axio Imager Z2m, Philips XL30 SEM 등은 Experimental procedure에 명시. 현미경 배율별 교정 오차, 힘·전압·전류 실제 교정 성적서, 단면 편차·반복 원시값, 인장전단 로드셀 교정·실제 하중 시계열 파일, 냉각 실제 이력: not found. 논문의 Data availability는 논문 자체에 포함된 데이터라고 설명한다. 원시 CSV 확인 아님. Fig.7 및 10의 전체 숫자를 이미지에서 디지털화하지 않았다.

[관측 해석] 단면이 크더라도 전단하중이 자동으로 증가하지 않는 사례를 새 자료로 확인할 수 있다. 8 kA에서 표의 두 하중 차이는 4.1 kN이며 위 수치에서 계산한 값이다. 도금과 모재 조성 차이 등 교란 때문에 이 차이를 순수한 Zn 효과의 인과 추정으로 사용할 수 없다. 이 사례는 직경·강도 모델 분리의 필요성을 보여준다.

### 5.2 A-D2: Antal 등(2026) — 힘 신호에서 단면으로의 전이학습

https://link.springer.com/article/10.1007/s00170-026-17898-w ; DOI https://doi.org/10.1007/s00170-026-17898-w .

- 표적 48 spots, GI40/40-U DP590 1 mm, 앞 절 조건; Fig.3b 금속조직 단면, Fig.4 힘과 전류의 예시 파형. 소스 108개는 세 과거 캠페인의 전단하중을 사용(§2.5, Table 2).
- Tables 3–5에서 평가·분포 확인: 표적 평균 직경 5.24 mm, 표준편차 0.94 mm, 범위 1.8–6.7 mm; 6-fold 평균 MAPE 기본 특징 선택 모형 7.71%, 전이 특징 추출 모형 5.76%를 보고한다(약 25% 상대 감소). 단위는 %이고 mm 오차 또는 신규 공장 성능은 아니다.
- 학습 설정 선택과 검증 MAPE가 같은 folds에서 이루어지는 설계이므로, 본 보고서가 요구하는 최종 외부 장비·스택 holdout과 구분한다. 하나의 평균 지표는 미융합에 가까운 시편을 과도하게 가중하거나 표본 불균형을 숨길 수 있다.
- raw force series, 개별 48개 단면값, 108개 소스의 동일 개체 단면–하중 완전 페어, 교정 불확도: not found. 공개 본문 기준.

이 자료는 관측기 및 특징 전용의 근거이며 전방 물리 검증에 사용하려면 실제 힘 이력의 입수 및 목표 라벨 격리가 필요하다.

### 5.3 A-D3: Li/Zhou(2026) — DOE와 응답면

https://www.mdpi.com/2075-4701/16/8/924 ; https://doi.org/10.3390/met16080924 . 본문의 검색 색인에서 Table 6(인자 수준), Table 7(16개 그룹 평균), Table 10(너깃 CCD), Eq.(1),(6),(7), Appendix A/B와 Table A2(직경·전단력 평균 및 정규화 계산)를 확인. L16 직교 설계의 16조건×3회=48 raw datasets를 그룹 평균한 것으로 서술되어 있다. Table A2의 일부 공개 쌍: run 1 6.27 mm/14.02 kN, run 10 5.72 mm/14.99 kN, run 12 6.95 mm/14.15 kN. 개별 반복 수치는 평균과 다르다. 힘과 직경의 전반적 관계를 단일 단조식으로 정해선 안 되는 이유를 보여준다. 전체 TSS CCD 30-run 워크시트는 논문 자체가 미제공이라고 명시. 단면 개별 원 이미지·장비 교정 불확도·모든 행의 원시 실험과 파형: not found. 원문 직접 open 실패로 해당 연구의 검증 수치는 색인에서 확인 가능한 범위에 한정하며, 원시 자료 입수 후 재평가한다.

### 5.4 A-D4: Al 전극 — 실제 센서 정확도의 문헌 사례

Nikitin 등(2025), https://link.springer.com/article/10.1007/s40194-024-01872-9 . §2의 전류/전압 계측 및 Figs.3–4,8–9의 전극 표면·저항. 장비 정확도가 ±1%(U), ±3%(I)라고 제시된 것은 실제 해당 전압·전류에서의 완전한 불확도 예산과 다르다. 단순 독립 상한의 산술 예로 오프셋·위상·기타 오차를 무시하면 R=U/I의 최대 양의 상대 변화는 1.01/0.97−1≈4.12%, 최대 음의 변화는 0.99/1.03−1≈−3.88%이다. 이는 장비 표기에서 계산한 경계 예시이지 교정 결과나 표준불확도가 아니다. RSW 단면·lap shear와 동기화한 원시 파일 및 해당 스택의 실제 힘 불확도: not found. Al 사례의 목적은 전극 상태와 센서 관리다.

### 5.5 A-D5: NIST AM Bench — '원자료의 형태'가 바로 전용 대상

Weaver 등(2024), https://link.springer.com/article/10.1007/s40192-024-00355-5 . AMB2022-03은 레이저로 IN718을 용융시킨 것이지 차체 용접 데이터가 아니다. 따라서 단면·온도 센서의 증거 관리 양식만 전용한다.

| 자료 및 위치 | 내용 | 출처 |
|---|---|---|
| 챌린지 문제, 제출 기한 및 결과 | 사전 입력 설명·제출 템플릿과 이후 정답. 2022-07-15 23:59 ET 제출 기한 | https://www.nist.gov/ambench/am-bench-2022-measurements-and-challenge-problems ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results |
| 원 단면 자료 | AMB2022-718-SH1-MeltPool_Cross-Section_Measurement_Results.xlsx, 2718_README.txt 및 TIFF 단면 이미지 | https://doi.org/10.18434/mds2-2718 ; https://data.nist.gov/metrics/mds2-2718 |
| 열 이력 및 scan 정보 | in-situ thermography, 측정·처리 자료 | https://doi.org/10.18434/mds2-2716 |
| 논문 Appendix 3, Table 7 | optical resolution 0.5 µm, 경계 선택 ±6 pixels, track 방향 변동 추정 깊이 5%, 폭 2%, 반복 평균 및 합성 확대 불확도 k=2 | https://doi.org/10.1007/s40192-024-00355-5 |
| Appendix 4, Tables 8–9 | pad에서 경계 선택 ±10 pixels, 단면 위치 표준불확도 ±0.2 mm 추정, 추가 serial section 필요 | https://doi.org/10.1007/s40192-024-00355-5 |
| 추가 데이터의 공식 색인 | 열 이력·단면·미세조직 등을 분리한 DOI 목록 | https://www.nist.gov/ambench/direct-am-bench-data-links-and-referencing-guidance |

위 파일명은 저장소 색인에서 확인했으며 파일을 다운로드·재계산하지 않았다. 광학·단면 위치·경계 선택·반복 변동을 분리하는 관행을 옮기되 0.5 µm 및 5% 등의 값은 RSW에 적용하지 않는다. 강판 RSW에 대해 동일한 수준의 공개 시험 조건, 정답 격리, 원시 시계열, 단면, 인장전단 및 전체 계측 불확도까지 갖춘 벤치마크는 이번 조사에서 not found.

## 6. 다중 충실도 및 독립 수락 — 이웃 분야의 검증 방식을 적용

### 6.1 다중 충실도 오차 보정과 통계적 불확도

Menon/Basak(2024)은 SS316L 레이저 용융의 해석적 계산 및 실제 단면을 결합해 Gaussian process 예측기를 만들었다. https://doi.org/10.1016/j.ijmecsci.2023.108786 ; https://pure.psu.edu/en/publications/prediction-of-melt-pool-geometry-by-fusing-experimental-and-simul/ . [제안] 다음과 같은 단순 다중 충실도 형태를 R1/실험 사이에 사용할 수 있다.

$$
y_{\rm exp}(u)=\rho\,y_{\rm R1}(u)+\delta(u)+\varepsilon,\qquad
\delta\sim GP(0,K_\delta).
$$

y는 직경 [mm] 또는 하중 [kN] 중 하나, ρ는 무차원, δ와 ε는 동일 출력 단위, K는 출력 단위의 제곱, u는 스택·힘·전류·시간·전극 상태를 포함하는 입력. R1 결과를 수천 개 만든다고 실측 표본 수가 증가하지 않는다. R1의 편향을 GP가 학습할 수 있지만 독립 실험이 없는 상태에서 계수 또는 예측 불확도가 사실로 확정되지는 않는다. 모델 검증은 R1, R0A, R2를 동일 실측 holdout에서 각각 평가한다. δ의 커널·ρ·실제 성능 not found.

[확립/통계] Barber 등(2023)은 분포 이동 시 교환가능성 위반이 conformal coverage에 미치는 문제와 완화 방식을 다뤘다. https://doi.org/10.1214/23-AOS2276 . 정상 조건에서 사용할 기본 split conformal 제안:

$$
r_i=|y_i-\hat y(u_i)|,\quad
q=r_{(\lceil(n+1)(1-\alpha)\rceil)},\quad
C(u)=[\hat y(u)-q,\hat y(u)+q].
$$

r,q [mm 또는 kN], n은 독립 calibration 표본 수, α는 사전 선택한 미포함률, 순위가 n을 초과하면 유한 상한을 임의로 만들지 않고 무한값 규칙을 사용한다. 실제 coverage=Σ 1(y_i∈C_i)/n_test [%로 표현할 때 ×100], 평균 interval width [mm/kN]도 함께 보고한다. 보장은 학습과 분리된 교환가능 표본의 주변(marginal) coverage이고 스택별 조건부 보장이나 OOD 보증은 아니다. 전극 수명 방향의 drift가 의심되면 새 검증 집합과 조건별 coverage를 요구하고 실패 시 미지원 상태를 반환한다. 분포 이동 시 적용 가능한 정확한 RSW 보장과 필요한 표본수는 not found.

### 6.2 순차 실험 설계와 의사결정

Li/Zhou(2026)은 직교설계 → CCD → 다목적 평가 → 확인 실험의 순서로 진행했다. https://doi.org/10.3390/met16080924 . [제안] 초기에 강판 스택·팁·냉각을 고정하고 전류·힘·시간·휴지의 주효과를 찾되, pulse끼리 상호작용을 무시할 수 있는지 추가 실험으로 확인한다. 최적 조건 주변에서 소규모 실험을 설계하고 독립 holdout은 최적화에 절대 사용하지 않는다. 배출 및 LME 영역은 안전성 시험 전 실제 설비 자동 탐색 금지.

화학 공정의 Krishnamoorthy/Doyle(2023)는 정상상태 안전 제약 하 Bayesian optimization을 연구했고 Bombois/Forgione(2022)은 초기 동역학 모델을 이용한 제어 후보 제약을 제안했다. https://doi.org/10.1002/aic.17993 ; https://doi.org/10.1109/CCTA49430.2022.9966099 . 용접에는 정상상태 가정이 없으므로 과도 경계와 전체 펄스 이력의 제약을 별도 검증한다.

[제안] 후보 u의 의사결정은 다음처럼 두 단계로 한다.

$$
\min_{u\in\mathcal U_{\rm verified}} (c_E E_{\rm grid}(u)+c_t t_{\rm cycle}(u)+c_w c_{\rm wear}(u)),
$$
$$
d_{\rm low}(u)\ge d_{\min},\qquad
F_{\rm low}(u)\ge F_{\min},\qquad
p_{\rm bad,up}(u)\le p_{\max}.
$$

u는 명시된 물리 입력, E_grid [J], t_cycle [s/spot], c_wear [정의한 정비 소비 단위/spot], c_E·c_t·c_w는 해당 단위의 통화 환산율. d [mm], F [kN], p_bad 및 p_max [0–1]. low/up은 사전 교정된 하한/상한이며 공동 안전확률을 필요로 할 때 개별 marginal interval을 독립 사건처럼 곱하지 않는다. 품질 기준 d_min,F_min,p_max는 제품 담당자 및 표준으로부터 사전 승인하고, 불확도/위험 모델이 없으면 자동 최적화 불가. 실측 강판의 품질 불량 확률·비용 계수·의사결정 임계값: not found. 권고 근거: https://doi.org/10.1002/aic.17993 ; https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.1038/s41598-025-14174-x . 이웃 분야의 안전 최적화 논문이 차체 용접의 안전을 인증하는 것은 아니다.

## 7. (e) 새로운 홀드아웃 검증: QP980 네 펄스, 스택별 조건

### 7.1 H-A1: 공개 자료에서 실행할 수 있는 명목 파형 비교

NIST AM Bench식으로 입력 패키지와 정답 패키지를 분리한다. 본 보고서 작성자는 결과 도표/텍스트의 일부를 이미 보았으므로 진짜 블라인드 결과는 아직 없고, 재현 실행 담당자가 목표 자료를 열람하지 않도록 별도 지정해야 한다. 근거 https://www.nist.gov/ambench/am-bench-2022-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-024-00355-5 .

[제안] A-D1 QP980의 무도금 및 GI 스택을 각각 별도 프로파일로 만들고, 아래 세 조건(5.5, 6.0, 8.0 kA 중 6.0과 8.0은 주 시험, 5.5는 미융합 경계 점검)을 그룹 홀드아웃으로 봉인한다. 필요하면 나머지 조건을 보정에 사용하되 이 경우 동일 문헌 내 조건 holdout이지 완전 외부 검증은 아니다. 더 엄격한 경우 다른 실험에서 QP980 물성과 접촉·열 계수를 확보하고 A-D1 전체를 시험에 둔다. 다른 강종의 계수로 동일한 정확도를 가정하지 않는다. 목표 결과는 A-D1 Fig.7, Fig.10, 8 kA Table 3, Fig.12 및 Table 4. https://pmc.ncbi.nlm.nih.gov/articles/PMC12357880/ .

입력 계약(실측 파형 대신 공개 Table 2와 Fig.2의 명목 해석):

| 시간 구간 s, 통전 시작 t=0 | I의 명목값 | 명목 F |
|---|---|---|
| −1.30~0 | 0 | 5 kN에 도달·정착 가정, 실제 힘 이력 not found |
| 0~0.18 | I_set=5500/6000/8000 A 중 한 조건 | 5000 N |
| 0.18~0.22 | 0 | 5000 N |
| 0.22~0.40 | I_set | 5000 N |
| 0.40~0.44 | 0 | 5000 N |
| 0.44~0.62 | I_set | 5000 N |
| 0.62~0.66 | 0 | 5000 N |
| 0.66~0.84 | I_set | 5000 N |
| 0.84~1.24 | 0 | 5000 N hold |
| 1.24 이후 | 0 | 해제 |

실제 Table 2 1 cycle=0.02 s, 65/9/2/20 cycles를 위 시간으로 환산. 총 통전 0.72 s, pulse 사이 휴지 0.12 s, 통전 시작부터 hold 종료까지 1.24 s. 전류의 RMS 정의·실측 파형·상승 및 하강 이력 not found. RMS임을 별도 확인할 경우 순수 사인 가정 I(t)=√2 I_set sin(2π50t) 또는 AC 주기 적분에 등가인 I² 평균을 사용하며 어느 가정을 썼는지 표시. 그 전에는 명목 비교만 허용한다. 소재 무도금/GI QP980 2+2 mm, GI 두께 5.94 µm, 팁 면 8 mm, 단면용/기계시험용 시편 형상 분리. 실제 냉각 유량·온도, 전극 마모, 힘 과도 응답, 초기 온도와 고온 물성: not found. 출처 위 논문.

### 7.2 평가량 및 오차 정의

| 예측 출력 | 기준 | 지표 |
|---|---|---|
| 미융합/융합 | Fig.7의 금속조직 관찰 | false fusion rate=미융합인데 융합 예측한 조건 수/실제 미융합 조건 수; false no-fusion rate 반대. 해당 분모 0이면 undefined |
| 최종 SS 단면 직경 및 두께 방향 침투 | Fig.7 및 Fig.10(a,b,e); 차원 정의가 일치하는 경우만 | e_d=예측−측정 [mm], bias, MAE, RMSE [mm], 최대 절대오차 |
| 압흔, corona bond | Fig.10(c,d,e) | e [mm], 물리 모델이 지원하는 출력만 평가 |
| 기계 성능 | Table 3, Fig.12 | peak load 오차 [kN], 변위 [mm], 별도 강도 모델이 없는 R0A에는 not supported |
| 비배출 예측의 적합성 | 실험 기록 및 단면 결함, Table 4는 파괴 모드이지 배출 레이블 자체가 아님 | 실제 배출 분모로 검출률 계산; 원시 배출 레이블 not found |
| 실행시간 및 복원 | 동일 입력, 하드웨어·solver version | wall-clock s/spot, 상대 속도비 t_R1/t_R0A, 복원 전후의 차이 및 에너지 잔차 J |

$$
{\rm RMSE}=\sqrt{\frac1n\sum_{i=1}^n(\hat y_i-y_i)^2},\quad
{\rm MAE}=\frac1n\sum_i|\hat y_i-y_i|,\quad
{\rm bias}=\frac1n\sum_i(\hat y_i-y_i).
$$

n은 비교 가능한 독립 시편 또는 조건 평균의 개수(둘을 혼용 금지). MAPE=100/n Σ|e_i/y_i| [%]는 y_i=0에서 미정의이므로 미융합까지 포함하는 주 평가량으로 사용하지 않는다. 근거: Antal의 MAPE 사용 및 분포 https://doi.org/10.1007/s00170-026-17898-w ; NIST 독립 관측·불확도 https://doi.org/10.1007/s40192-024-00355-5 .

### 7.3 허용차는 정답 개봉 전 고정

[제안] 제품 허용한계와 모델 허용차는 다르다. 예를 들어 설계의 최소 용접 직경 d_min [mm]와 제어 후보들의 사전 예상 품질 여유 M_d [mm]를 실제 결과를 보지 않은 상태에서 품질 담당자가 정의한다. 모델 오차 δ_d는 그 여유 중 독립 측정·입력·수치 오차를 차감하여 실제 후보 선택에 사용할 수 있는 보수적인 몫을 할당한다. 측정 정밀도가 나쁘다고 δ_d를 늘려 자동 합격시키지 않는다. 구체적인 예시 정책(신규 제안, 표준값 아님): 연구 용도의 상한 δ_d=0.50 mm, δ_h=0.30 mm, δ_F=1.0 kN을 사전 검토 상한으로 사용하고 실제 의사결정 여유가 더 좁으면 더 작은 값으로 사전 결정하거나 평가 불가 판정. 실제 대상 제품의 허용차 및 품질 기준 not found.

계측 합성 불확도 예:

$$
u_{\rm meas}^2=u_{\rm optical}^2+u_{\rm boundary}^2+u_{\rm section}^2+u_{\rm repeat}^2+u_{\rm digitize}^2,
\qquad
U=k_{\rm cov}\sqrt{u_{\rm meas}^2+u_{\rm inputs}^2+u_{\rm numerical}^2}.
$$

각 u는 y와 같은 단위; 독립일 때 합의 제곱근, 상관 시 공분산 포함. 반복 평균의 불확도와 개별 시편 산포 구분, k_cov는 포함인자. 근거 https://doi.org/10.1007/s40192-024-00355-5 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . NIST 레이저 수치를 RSW에 대입하지 않는다.

사전 판정: 중요 조건 모두에서 |e|+U≤δ이고 유효 범위·미융합 조건 충족이면 PASS; 하나라도 |e|−U>δ이면 FAIL; 그 중간 또는 불확도·입력 이력 미확보이면 INCONCLUSIVE; 도메인 이탈이면 OUT_OF_DOMAIN. 수치 수렴은 별도 확인한다. 예측을 봉인한 뒤 허용차·학습 split·단면 정의 변경 금지. 이 사전 판정은 연구용 제안이며 표준 합격 판정이 아니다. 공개 QP980 자료는 불확도와 완전 파형이 없으므로 현재 판정 INCONCLUSIVE(제한적 문헌 비교 가능). 실제 모델 예측값, 실제 RMSE 및 독립 PASS: not found.

### 7.4 H-A2: 신규 장비·전극 이력 외부 검증

A-D1의 공개 실험을 모방한 후보 입력은 안전하고 품질이 확보된 현장 레시피라는 의미가 아니다. 신규 시험은 현장 승인된 lobe 안에서 수행하고, 스택별로 팁 드레싱 직후와 사전에 정한 중간 수명 시점의 독립 반복을 확보한다. 평가 담당자가 정확한 조건·표본수·목표를 봉인한다. 전체 I,U,F,s_e,T_in/out,q_v의 시간표, 팁 형상 및 단면·전단 시편 ID, 교정·원시 파일·불량 상태를 묶는다. pulse 중단을 별도 시편으로 수행하여 시간별 응고 후 단면과 실제 액상 궤적의 정의 차이를 기록한다. 반복 수는 파일럿 산포와 검정력·허용차를 통해 사전 결정한다. 신규 원시 데이터와 실제 결과 not found. 근거: https://www.iso.org/standard/52317.html ; https://doi.org/10.1007/s40194-024-01872-9 ; https://www.nist.gov/ambench/am-bench-2022-measurements-and-challenge-problems .

## 8. 공통 물리 엔진에 실제로 달라지는 구현

[제안] 물리 엔진은 다음 모듈을 같은 공정 프로파일에 연결하되 별개 능력으로 판정한다.

| 모듈 | 입력 → 출력 | 승격 조건 |
|---|---|---|
| R1_REF | geometry, materials, I_cmd/F_cmd, cooling → 기준 전기·열·융합 이력 | 물성·접촉·수치검증 및 외부 단면 |
| R0A_FAST | R1과 같은 입력 → 빠른 저차 열·접촉 상태, 단면 치수 | R1 비교만이 아니라 독립 실험의 mm 오차와 실제 실행시간 |
| O1_OBSERVER | 실제 측정된 과거/현재 I,U,F,변위 및 이력 → 추정 너깃·불확도 | 시간 순서와 장비·스택 분리, online latency; 전방 모델과 별도 시험 |
| R2_DISCREPANCY | R0A/R1 출력 + 식별된 입력 → 실험 기반 오차보정 및 interval | 실제 holdout, 보정 자료의 스택 일치 및 coverage |
| JOINT_MECHANICS | 응고 단면, 스택 물성, 압흔·결함 → 전단하중·모드 | ISO 방식 별도 기계시험, 강도 모델 미지원 시 결과 미정 |
| DECISION | 후보 설정, 검증 범위, 모델·제품 한계 및 비용 → 조건부 Pareto 후보 | 위험 영역 차단, 신규 holdout 및 제품 담당 승인 |

전용 근거: https://doi.org/10.5334/jors.309 ; https://doi.org/10.1016/j.cma.2022.115836 ; https://doi.org/10.1016/j.ijmecsci.2023.108786 ; https://doi.org/10.1016/j.jmapro.2026.08.056 ; https://doi.org/10.1002/aic.17993 .

프로파일 필수 필드(제안): model_id, solver_version, calibration_version, stack_id, coating_id, electrode_id, boundary_id, input_kind(command/measured), evidence_ids, validity_domain, uncertainty_method, parameter_units, train_group_ids, validation_group_ids, status. spot 상태 저장은 열 엔탈피, 접촉·융합 이력, 시각 및 현재 pulse, 누적 입력/경계 열량, 전극 상태 연결 ID를 포함한다. 동일 restore 후 전방 모델의 다음 상태가 동일하도록 상태 순서를 고정하고, 관측기는 필터/신경망 캐시와 마지막 수신 시각을 포함한다. 상태 복원의 실측 성능과 전체 공장 처리량 개선: not found. 전용 근거: https://doi.org/10.5334/jors.309 ; https://doi.org/10.1016/j.jmapro.2026.08.056 .

최소 검증 단계(프로젝트용 제안): 먼저 R1과 R0A의 보존식 및 수렴을 시험; 식별 가능한 계면 계수만 보정; 신규 QP980 명목 비교(엄밀 수락은 보류); 원시 파형이 있는 새로운 현장 홀드아웃; 이후에만 R2 또는 관측기 추가로 얻는 개선분을 같은 홀드아웃으로 비교. 반복 사용되는 검증 자료로 모델을 선택했다면 새 최종 집합이 필요하다. 전방 예측에 미래 측정값을 사용하지 않는다. 이웃 근거 https://doi.org/10.1002/ese3.1039 ; https://doi.org/10.1007/s40192-024-00355-5 ; https://doi.org/10.1007/s00170-026-17898-w .

## 9. 조사 한계 및 의사결정

기존 webgpt.md의 원문을 GitHub로 읽고, 중복 출처 목록을 확인한 뒤 배터리 계수 식별, 레이저 적층 및 NIST 공개 벤치마크, 축소 차수, 통계, 제어 및 새 RSW 논문을 검색했다. 공개 HTML을 중심으로 조사했고 일부 출판사의 접근 실패 때문에 최신 Song(2026), Li/Zhou(2026), Veeresh(2023), Lalachan(2023), Menon/Basak(2024)의 전문 또는 원시 표 전체는 확보하지 못했다. 검색 색인에서 확인된 초록·섹션/표와 기관 메타데이터에 한정했다. 원 이미지에서 수치를 추출하거나 원시 CSV/XLSX를 다운로드해 재계산하지 않았다. 2021–2026년 연구를 폭넓게 찾았으나 전수 문헌 검색은 아니다. 모델을 실제로 구현하거나 실행하지 않았고 새 실험의 안전성·독립 정확도·계수 범위를 입증하지 않았다. 요구된 원자료/교정 불확도 및 독립 측정계수가 미확인인 부분은 not found로 기재했다. R0A/O1/R2, 사전 허용차 예시 및 검증 후보의 선택은 연구 제안으로서 사용자가 승인한 기존 설계가 아니다.

**최종 판정:** 기존 전기–엔탈피 모델의 물리 구조를 유지하고, 축약·관측·오차 보정·정비·의사결정을 분리한다. 최신 RSW의 실시간 예측은 O1 후보로 유망하지만 반사실 공정 예측을 대신할 증거는 아니다. 새 QP980과 AM Bench 양식을 도입하면 검증의 깊이는 향상되나 현재 공개 근거만으로 독립 수락 PASS를 줄 수 없다.

## 10. 최종 권고–출처 매핑: 이 시각이 우리 사례에서 바꾸는 것

| ID | 이웃 분야가 바꾸는 설계 | 출처 URL |
|---|---|---|
| M101-A01 | 전방 물리, 관측기, 공정 결정기 구분; 공정별 모델 모듈화 | https://doi.org/10.5334/jors.309 ; https://doi.org/10.1016/j.jmapro.2026.08.056 |
| M101-A02 | 전극 상태는 설비가 소유하고 spot 사이 유지; 정비/프로그램 그룹별 검증 | https://doi.org/10.1007/s10845-021-01892-y ; https://doi.org/10.1007/s40194-024-01872-9 |
| M101-A03 | 전기 접촉저항·열 접촉저항·실접촉 면적의 독립 측정 | https://doi.org/10.1016/j.jmatprotec.2023.118192 ; https://doi.org/10.1002/ese3.1039 |
| M101-A04 | R1 참조 모델과 보존식·안정성 제약 R0A, 스택별 열원 분리 | https://doi.org/10.1016/j.cma.2022.115836 ; https://doi.org/10.1038/s41524-024-01198-6 ; https://doi.org/10.1038/s41598-025-14174-x |
| M101-A05 | 도금·벌크 열원 이동·이종 중간층·LME·배출을 별도 도메인 조건으로 관리 | https://doi.org/10.1038/s41598-025-14174-x ; https://doi.org/10.1007/s00170-023-11897-x ; https://doi.org/10.1016/j.jmatprotec.2023.118009 |
| M101-A06 | 센서 기반 관측 모델 및 데이터 부족 시 전이학습, 미래 신호 누출 금지 | https://doi.org/10.1007/s00170-026-17898-w ; https://doi.org/10.1016/j.jmapro.2026.08.056 |
| M101-A07 | 저차/고차 시뮬레이션과 실제 단면 간 다중 충실도 보정 | https://doi.org/10.1016/j.ijmecsci.2023.108786 |
| M101-A08 | 순차 DOE 및 국소 응답면으로 실험 비용 절감, 누락 원장 표시 | https://doi.org/10.3390/met16080924 |
| M101-A09 | 안전성 제약을 후보 탐색과 분리하고 실제 제품 품질 한계를 사전 등록 | https://doi.org/10.1002/aic.17993 ; https://doi.org/10.1109/CCTA49430.2022.9966099 ; https://www.iso.org/standard/52317.html |
| M101-A10 | 분포 이동 및 전극 이력 시 예측구간 재검증, OOD 자동 보장 금지 | https://doi.org/10.1214/23-AOS2276 ; https://doi.org/10.1007/s10845-021-01892-y |
| M101-A11 | QP980 4펄스 도금/무도금 별도 holdout, 단면·하중 분리 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12357880/ ; https://doi.org/10.1038/s41598-025-14174-x |
| M101-A12 | NIST식 입력/정답 분리, 원 이미지·경계 판독·단면 위치·반복 불확도·사전 허용차 | https://www.nist.gov/ambench/am-bench-2022-measurements-and-challenge-problems ; https://doi.org/10.1007/s40192-024-00355-5 ; https://doi.org/10.18434/mds2-2718 ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
