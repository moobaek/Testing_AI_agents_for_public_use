---
id: C103-webgpt-adjacent
question_id: C103
domain: environment-energy
source: webgpt-adjacent
title: 배기 세정기의 제거율과 압력손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — EXHAUST_SCRUBBER 행의 공정 모델·실측 연결 한계
---
# C103 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C103 연구보고서 — 이웃 분야에서 가져오는 습식 스크러버의 전달·용량·부하 모델

조사일: 2026-11-29. 대상: 제조 공정의 국소 배기와 시설 공용 습식 배기 처리 설비. 2021–2026년을 우선 조사하되, 현재 방법의 기초가 되는 공개 원자료가 있는 과거 연구도 포함한다. Deep Research는 사용하지 않았다.

기존 보고서 확인: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C103/webgpt.md (master, 읽은 blob SHA 697bb7506b45586e3d5eafa6071e80aa7ca02650). 기존 보고서는 EPA, Onda, Henry 상수, 반도체 허니컴 장기 실측, 일반적인 NTU/용량/팬 모형, NIST/ASME 검증을 충분히 다루므로 이 보고서에서는 그 일반론을 재작성하지 않는다. 아래의 핵심 인접 분야 문헌과 데이터는 기존 보고서의 URL 목록에 없었다.

## 0. 결론: 추가해야 할 것은 또 하나의 제거율 공식이 아니라 세 가지 분리된 시험과 운전 상태다

**채택 제안: 기존 2막/NTU 흡수 모형을 유지하되, ① 화학적으로 전달 가능한 양과 액체에 실제로 남는 양, ② 유량/젖음/액체 체류량에 따른 수력 저항 및 팬 전달 서비스, ③ 계측기가 실제 관측하는 값과 참값을 분리한다.** 충전탑과 팬은 공용 설비의 상태를 한 번만 보유한다. 고정 제거율, 고정 팬 전력, 차압만으로 제거율을 추정하는 방법보다 독립 시험을 설계하기 쉽고, 다른 장치에도 형태를 전이할 수 있다. 이 조합은 프로젝트 설계 제안이지 반도체 시설에서 독립 실측 검증이 완료된 모형이 아니다.

이웃 분야에서 확보한 가장 실용적인 신규 증거:

| 인접 분야 | 가져올 것 | 가져오지 말아야 할 것 | 근거 URL |
|---|---|---|---|
| CO₂ 분리용 구조화 충전탑 | 같은 시험 행에서 입·출구 농도, 액체 부하, 가스 속도, 차압, 추정 유효면적을 함께 제공하는 공개 부록 | CO₂–NaOH에서 얻은 계수를 HF/HCl 허니컴으로 직접 적용 | https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf |
| 화학공학 CO₂–물 충전탑(2023) | 건조 차압, 침수 곡선, 흡수 실험을 분리하고 상관식 오차를 별도로 판정 | 실험실 Raschig ring의 유량 한계를 팹에 직접 적용 | https://doi.org/10.2298/HEMIND230120014B |
| 선박 배기가스(2021–2024) | 부하별 운전 영역, 기체 종별 반응/흡수/액상 잔류의 분리, 응축에 의한 관측 실패 처리 | SO₂/CO₂ 선박 기준을 반도체 배출 허용기준으로 사용 | https://doi.org/10.1007/s11356-021-16155-9 ; https://doi.org/10.1029/2023JD040389 ; https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MEPCDocuments/MEPC.340%2877%29.pdf |
| 축산 환기(2021–2022) | 배기 서비스 부족과 농도 저감의 상충, 기온·세정수·체류시간의 영향 | NH₃ 산성/생물학적 세정 계수 및 제거율을 산성 가스 제거에 복사 | https://doi.org/10.11109/JAES.2021.23.1.014 ; https://doi.org/10.1016/j.agee.2022.108021 ; https://snu.elsevierpure.com/en/publications/evaluation-of-wet-scrubber-for-mitigation-of-ammonia-emission-fro/ |
| 탄소포집(2024–2026) | 무차원 상사, 축 방향 축약, 초기 액상 상태·기동 이력·부하 추종을 별도 검증 | 아민 재생탑 증기 에너지/반응 계수 자체를 세정탑으로 전이 | https://doi.org/10.1016/j.xcrp.2024.102019 ; https://doi.org/10.1016/j.ijggc.2026.104671 |
| 건물 공조/제어 | 말단 수요 신호 → 공용 팬 압력 설정 → 전달 서비스 피드백 및 부분부하 팬 곡선 | 쾌적성용 허용 오차와 요청 무시 규칙을 화학 배기에 적용 | https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Controls_OBC_ASHRAE_G36_AHUs_MultiZone_VAV_SetPoints.html ; https://doi.org/10.20357/B77G80 |
| 통계/기계학습(2024) | 기하·유량에 따른 전이 계수의 대리모형, 범위 내 보간, 시험 그룹 단위 분할 | 관측하려는 출구 농도에서 계산된 특징으로 그 출구 농도를 예측하는 누출, 랜덤 행 분할로 타 장치 검증 주장 | https://www.nature.com/articles/s41598-024-70339-0 |

판정 표기:
- **확립**: 수지·단위·정의·검증된 해당 실험의 관측 결과. 관측 결과의 다른 장치로의 일반화는 별도 문제다.
- **통상 관행/권고**: 운전 범위를 지정하고 성능곡선을 보정하는 방법, 시운전 및 계측 절차, 공개 지침의 해당 산업 적용.
- **조건부/미확립**: 상관식의 범위 밖 사용, 타 화학종/패킹/규모로의 계수 전이, 단일 계측으로 복수 상태를 식별하는 주장.
- **프로젝트 제안**: 아래 수식의 조합, 제어·시험 설계, 데이터 계약. 수식이 문헌으로부터 유도되더라도 시뮬레이터의 구현 정확도는 검증 전에는 not found.

가정: 희석 가스상 오염물의 물리/화학 흡수, 독립적인 공용 팬과 순환 펌프, 액체 탱크가 있는 장치가 주 대상이다. 기체 내 입자·산 미스트, PFC 분해, 고온 연소, 생물학적 탈질 등은 다른 과정으로 등록한다. 틱 길이는 공통 물리 엔진에서 지정 가능한 시간으로 두며, 30 s는 시험 설계 예시일 뿐 C103 실제 틱으로 확정하지 않았다. 실제 팹의 스크러버 형상, 운전 승인 한계, 팬 곡선, 액상 조성, 농도계 검출한계 및 목표 정확도는 제공되지 않았다(not found). 그러므로 이 보고서는 산업별 비교 연구이고 현장 운전 설정 지시가 아니다.

## 1. (a) 선박·축산·HVAC에서 배우는 경계와 계측 계약

### 1.1 경계: 배기 수요와 배출 처리 능력을 동일 변수로 보지 않는다

축산 환기 연구는 배기 유량을 낮추면 체류시간이 길어져 NH₃ 제거 비율이 높아지는 한편, 팬 속도가 낮을 때 스프레이 구성에 의한 압력손실의 영향이 커진다고 보고한다. Choi, Kim, Yeo, Lee, Park, Decano, Cho, Jeong, Kang, Lee, Kim, Lee (2022), 10th European Conference on Precision Livestock Farming, pp. 977–984, 초록. https://snu.elsevierpure.com/en/publications/evaluation-of-wet-scrubber-for-mitigation-of-ammonia-emission-fro/

이를 팹에 전이하면, 공정에서 요구한 배기량을 줄여 시설 출구 농도가 좋아진 것을 정책 개선이라고 간주하면 안 된다. 아래는 제안하는 분리된 서비스/오염 수지(정의 및 유도식)이다. HVAC 말단 요청과 공용 팬 제어의 참고: https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Controls_OBC_ASHRAE_G36_AHUs_MultiZone_VAV_SetPoints.html

$$
Q_d=\sum_j q_{d,j},\quad Q_G=\sum_j q_j+q_{\rm leak},\quad
F_{i,\rm in}=\sum_j q_j C_{i,j}+q_{\rm leak} C_{i,\rm leak}.
$$

$$
S_j=\max(0,q_{d,j}-q_j),\qquad
D_{j,W}=\sum_{k\in W}S_{j,k}\Delta t_k.
$$

$q_{d,j}$는 공정 j의 요청 배기량 [m³/s], $q_j$는 실제 전달된 배기량 [m³/s], $q_{\rm leak}$는 외부 유입(모형에서 고려할 때) [m³/s], $Q_G$는 스크러버 통과 실제 가스 유량 [m³/s], $C_{i,j}$는 동일 실제 온도·압력·습도 기준 화학종 i 몰농도 [mol/m³], $F_i$는 몰 유량 [mol/s], $S_j$는 서비스 부족 [m³/s], $D_{j,W}$는 기간 W의 부족 적산량 [m³], $\Delta t_k$는 시간 간격 [s]이다. 온도/압력이 다른 분기는 몰 유량으로 먼저 합산한 뒤 헤더 조건으로 체적유량을 환산한다.

국소 포집률 $\chi_{ij}$를 별도 보유할 수 있다. 공정 발생률 $g_{ij}$ [mol/s]에서 실제 배기 포집률이 알려진 경우 배기 이송은 $\chi_{ij}g_{ij}$, 국소에 남는 양은 $(1-\chi_{ij})g_{ij}$이다. 실내 재순환과 외부 유입은 별도 질량 흐름으로 추적한다. 단순히 $\chi=q/q_d$라고 설정할 물리 근거는 not found; 실험/포집 모형이 필요하다. 이 값은 스크러버 제거율과 동일하지 않다.

$$
\eta_{i,W}=1-\frac{\sum_k F_{i,\rm out,k}\Delta t_k}{\sum_k F_{i,\rm in,k}\Delta t_k},\quad
M_{i,\rm escape}=M_i\sum_kF_{i,\rm out,k}\Delta t_k .
$$

$M_i$ [kg/mol], $M_{\rm escape}$ [kg]; 분모는 해당 기간에 실제 들어온 동일 종의 몰수다. $F_{\rm in}=0$인 기간은 효율 NA, 배출량은 기록한다. 농도비만 사용한 선박 연구의 제거율(Chin et al. Eq. 1)과 달리 위 식은 체적 유량 차이를 허용하는 프로젝트 정의다. https://doi.org/10.1007/s11356-021-16155-9

### 1.2 계측 위치 및 원자료: 선박 기준을 참고한 운전 레코드

IMO, Resolution MEPC.340(77), 2021-11-26, 2021 Guidelines for Exhaust Gas Cleaning Systems, §2, §4, §5.4, §6, §7: 선박 장치의 승인 운전 영역에는 배기가스 유량/온도와 최대 장치 차압 등이 포함되고, 기체 성분의 샘플링 위치 및 시간 정합을 요구하며 SO₂와 CO₂를 동일 수분 기준으로 비교하도록 한다. §6은 채취 배관에서 응축으로 SO₂가 손실되지 않게 해야 한다고 명시한다. 이는 선박 전용 권고이지 팹 표준은 아니다. 원문: https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MEPCDocuments/MEPC.340%2877%29.pdf ; 공식 색인(정오표 존재): https://www.imo.org/en/ourwork/environment/pages/index-of-mepc-resolutions-and-guidelines-related-to-marpol-annex-vi.aspx

| 계측점 | 무엇을 측정할 것인가(프로젝트 제안) | 참조 사례 및 위치 |
|---|---|---|
| 공정 도구의 분기 | 실제 유량 q, 요구량 q_d, 댐퍼/배기압, 발생 종별 농도와 발생률, 공정 상태 | G36의 말단 요청과 팬 피드백 개념: https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Controls_OBC_ASHRAE_G36_AHUs_MultiZone_VAV_SetPoints.html |
| 헤더 후 스크러버 전/후 | 시간 정합된 가스 유량, CO₂ 등 추적종 및 목표종 농도, T/p/수분, 건습 기준, 외부 공기 혼합 전후 표시 | IMO 2021 §§5–6: https://www.imorules.com/GUID-BB5F34BA-EA50-4D43-A7FF-75652F604478.html |
| 충전층 구간 | 상·하 압력 포트, 필요 시 중간 포트로 구간별 차압, 응축/막힘 상태 | Balaban et al. (2023) Fig. 1 및 §2: https://doiserbia.nb.rs/ft.aspx?id=0367-598X2302099B |
| 순환 및 탱크 | 순환량(기액 접촉), 보충/블로다운(사용량), 온도, 적정 용량, 용존물, pH, 전도도, 필요 시 ORP | Chin et al. (2022) Methods: https://link.springer.com/article/10.1007/s11356-021-16155-9 |
| 팬과 펌프 전기 경계 | 팬 흡·토출 압력, 속도, 유량, 전기 입력 W/kWh, 펌프·보조 설비 별도 계량 | Modelica Buildings Movers 데이터 정의: https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_Movers.html |
| 계측 보조 데이터 | zero/span, 측정 범위, 측정 정지, 지연, 수분 처리, 센서 응답시간, 교정 시점, 데이터 결손 | IMO §§5.4, 6, 7: https://www.imorules.com/GUID-BB5F34BA-EA50-4D43-A7FF-75652F604478.html |

선박에서는 SO₂(ppm)/CO₂(%)라는 배출 지표를 사용한다. MEPC.340(77) Table 1의 0.50%/0.10% 황 함유 연료에 대응하는 비율은 각각 21.7/4.3이다. 이 지표는 해당 연료 및 탄소 수지 가정에 한정된다. 팹처럼 CO₂가 독립적으로 흡수되거나 발생률이 공정별로 달라지는 경우 그대로 사용해서는 안 된다. 기준 이산가스 tracer를 쓸 수 있는 조건을 독립 검증해야 한다. 문서 §6.9는 EGCS 내 CO₂ 감소 상황의 별도 기준 측정을 다룬다. https://www.imorules.com/GUID-BB5F34BA-EA50-4D43-A7FF-75652F604478.html

**실패를 센서 상태로 명시할 근거:** Santos, Salo, Kong, Hartmann, Sjöblom, Thomson (2024), Journal of Geophysical Research: Atmospheres 129(5), e2023JD040389, §3.1. 실험실 선박 디젤 스크러버의 고습 출구 시료가 가스 분석기 응축기 문제와 펌프 정지를 유발했다. 따라서 출구 신호가 안정되기 전 측정이 종료된 경우가 있었고 저자들은 SO₂ 저감 관측을 최소 저감으로 설명했다. 원문 https://doi.org/10.1029/2023JD040389 ; 공개 본문 https://research.chalmers.se/publication/540299/file/540299_Fulltext.pdf

이를 관측 연산자에 반영한다(제안):

$$
z_{i,k}=\alpha_{i,k}z_{i,k-1}+(1-\alpha_{i,k})C_i(t_k-d_i)+b_{i,k}+\epsilon_{i,k},\quad
\alpha_{i,k}=\exp(-\Delta t_k/\tau_i).
$$

$z,C,b,\epsilon$는 동일 농도 단위(ppmv 또는 mol/m³), $\tau_i$ 센서 시상수 [s], $d_i$ 운송 지연 [s]. 작동 불량일 때는 수식으로 가짜 유효 관측값을 만들지 않고 status=invalid/settling/condensation/maintenance로 표시한다. 센서 하나의 실패 시 지속 준수 판단과 장치 실패 대응을 별도로 다룬 IMO MEPC.1/Circ.883/Rev.1(2021)도 이 분리의 참고 사례다. https://wwwcdn.imo.org/localresources/en/OurWork/Environment/Documents/Air%20pollution/MEPC.1-Circ.883-Rev.1.pdf

액체 유량 측정은 수위/유량계 및 적산을 분리하고, 순환량이 곧 소비량이라고 간주하지 않는다. 농도계 및 차압계의 측정 범위와 실제 현장 불확도 수치는 별도 자산 레코드로 보존한다. 프로젝트 장치에 맞는 센서 모델/계측 주기 not found.

## 2. (b) 인접 분야의 모형 구조를 공통 엔진으로 옮기는 방법

### 2.1 탄소포집: 무차원 상사와 작은 축 방향 모형

Lin, Moore, Nguyen, Roy, Dudukovic, Seung, Troksa, Walton, Hahn, Duoss, Baker (2024), Cell Reports Physical Science 5, 102019, *Advancing carbon capture from bench to pilot scale using dynamic similitude*. 저자들은 1D 균질화 흡수 모델에서 얻은 무차원군을 맞추어 0.6 m 실험실 장치에서 공개된 파일럿 탑의 열 프로파일을 재현하는 접근을 보였다. 작은 탑의 액체 분포를 개선할 별도의 패킹도 개발했다. 이는 열·물질전달·스케일 전이에 대한 실험 사례이며 반도체 배기 농도 또는 팬 전력을 검증한 연구가 아니다. https://doi.org/10.1016/j.xcrp.2024.102019 ; https://www.sciencedirect.com/science/article/pii/S2666386424002881

공개 재현 코드(LLNL, MIT 라이선스 표기): https://github.com/LLNL/DynamicSimCCS — NaOHModel_10Point.jl, NaOHModel_50Point.jl, NaOHModel_expcompare.ipynb, Scaling Absorber Model For Manuscript.ipynb. README는 농도/온도 분포 및 실험 비교를 명시한다. 코드 실행이나 패킹별 차압 데이터 존재까지 검증하지 않았다. 파일 내부 raw dataset, 정확한 라이선스 적용 범위 및 독립 실험 오차 not found.

우리의 전이 후보는 다음 일반화한 1D 분할 모형이다(아래의 무차원 수 및 이산화는 이 보고서의 제안/수지 유도이며 Lin 논문 식을 복제한 것은 아니다). 기체가 N개의 구간을 통과하고 액체는 반대 방향에서 공급된다고 가정한다.

$$
J_{i,j}=K_{c,i,j}(C_{G,i,j}-C^*_{G,i,j}),\quad
R_{i,j}=a_{e,j}V_j J_{i,j}.
$$

$$
\frac{d(\varepsilon_{G,j} V_j C_{G,i,j})}{dt}
=F_{G,i,j-1}-F_{G,i,j}-R_{i,j},
$$

$$
\frac{d(V_{L,j}c_{L,i,j})}{dt}
=F_{L,i,j+1}-F_{L,i,j}+R_{i,j}+V_{L,j}r_{i,j}^{chem}.
$$

$V_j$ 구간 벌크 부피 [m³], $\varepsilon_{G,j}$ 기체 점유율 [1], $V_{L,j}$ 구간 액상 체류 부피 [m³], $C_G,c_L$ 각 상 기준 몰농도 [mol/m³], $J$ 계면 몰 플럭스 [mol/(m² s)], $K_c$ 기상 농도 기준 총괄 계수 [m/s], $a_e$ 유효 계면적 [m²/m³-bed], $R$ 구간 전달 [mol/s], $F_G=Q_G C_G$, $F_L=Q_L c_L$ [mol/s], $r^{chem}$ 액상 체적 기준 화학 반응에 의한 종 생성/소멸률 [mol/(m³ s)]. 화학 반응항은 원소 수지를 보존하며 산화/중화 생성종도 별도 저장한다. 빠른 기체 상태는 준정상 근사로 제거할 수 있고 액체 체류 상태는 유지한다. 고정 유량·평형에서 기존 C103의 해석 NTU 모델로 수렴해야 한다.

유사성 확인용 무차원군의 후보(정의):

$$
\mathrm{NTU}=\frac{K_c a_e Z}{u_G},\qquad
\mathrm{Da}=\frac{\tau_{\rm res}}{\tau_{\rm chem}},\qquad
\mathrm{AF}=\frac{L_m}{m G_m},\qquad
\Psi=\frac{u_G}{u_{G,\rm flood}(u_L,\ldots)}.
$$

$Z$ [m], $u_G=Q_G/A$ [m/s], $\tau_{\rm res},\tau_{\rm chem}$ [s], $L_m,G_m$ 액체/기체 몰유량 [mol/s], $m$ 선형 평형 기울기(동일 몰분율 규약) [1], $\Psi$ 침수 한계 대비 속도 [1]. 추가로 $Re=\rho u\ell/\mu$, $Sc=\mu/(\rho D)$, $We=\rho u^2\ell/\sigma$ 등도 사용할 수 있다. $\rho$ [kg/m³], $\ell$ 특징 길이 [m], $\mu$ [Pa s], $D$ [m²/s], $\sigma$ [N/m]. $\ell,u$의 상/정의 및 형상 종류를 함께 저장해야 비교할 수 있다. 무차원군을 맞추는 접근의 근거: Lin et al. (2024) 및 Tsai et al. (2011): https://doi.org/10.1016/j.xcrp.2024.102019 ; https://doi.org/10.1002/aic.12345

적용 판단: 서로 다른 규모에서 NTU만 같다고 해서 액체 분배, 압력손실, 침수 및 열응답까지 같다고 판정하지 않는다. 1, 2, 4 등 셀 수를 비교해 수치 오차 및 목적 적합성을 평가하는 것은 프로젝트의 선택이며 특정 셀 수의 실측 정확도 not found. 온도 변화가 평형/반응에 중요한 운전 조건이면 기액 에너지 수지를 추가한다.

### 2.2 선박: 화학적 변환과 순 제거를 분리하는 최소 반응망

Chin, Tam, Yin (온라인 2021, 권호 2022), Environmental Science and Pollution Research 29, 8873–8891, *Comparison of various chemical compounds for the removal of SO2 and NOx with wet scrubbing for marine diesel engines*. 실험은 산화·흡수·액상 보유의 세 단계가 서로 다르고, NO의 산화가 일어나도 생성 NO₂의 최종 흡수/보유가 보장되지 않음을 보여준다. 기액 상의 계측과 시간 적분을 사용한다. https://doi.org/10.1007/s11356-021-16155-9 ; https://link.springer.com/article/10.1007/s11356-021-16155-9

후속 2023 Chemical Engineering Journal, article 142299, *Wet scrubbing process with oxidation and reduction in series for removal of SO2 and NO from marine diesel engine exhaust*, §3.4, Figs. 20–23은 순환액 고정·가스 유량 변화에 대해 SO₂와 NOₓ 반응이 다르며, NO 산화와 후속 NO₂ 흡수가 구분되어야 함을 보고한다. 전문 열기는 HTTP 403으로 실패했으므로 여기서는 공개 색인으로 확인한 정성 결론만 사용한다. 전체 저자 목록/정확한 계측 불확도 not found. https://doi.org/10.1016/j.cej.2023.142299

프로젝트의 반응망 표현: A와 B는 서로 다른 기상 종이며 A→B 전환과 B의 액상 포집을 예시로 둔다. 특정 세정제 혼합이나 실제 화학 운전 지시가 아니다.

$$
F_{A,out}=F_{A,in}-r_{AB}-r_{A,cap},\qquad
F_{B,out}=F_{B,in}+r_{AB}-r_{B,cap}.
$$

$$
\frac{dN_{B,L}}{dt}=r_{B,cap}-r_{B,return}-r_{B,react}-F_{B,bleed}.
$$

여기서 $F,r$ [mol/s], $N_{B,L}$ [mol]. 첫 식은 1:1 몰 변환을 가정하며 일반 반응에는 화학양론 행렬 $S$를 이용해 $\dot{\boldsymbol N}=S\boldsymbol r+\boldsymbol F_{in}-\boldsymbol F_{out}$를 사용한다. 원소수지 행렬 $A_{\rm elem} S=0$을 만족시킨다. 액상 재방출 $r_{B,return}$가 있다면 기상 출구에도 동일 양을 추가한다. 원래 성분의 제거율과 원소/반응군 제거율은 서로 다르다.

액체 가용량 $B$ [mol-eq], 각 포집/반응의 요구 당량 $\nu_i$ [mol-eq/mol], 실제 틱 소비량 $r_i\Delta t$ [mol]을 다음과 같이 제한한다.

$$
0\le r_i\Delta t\le F_{i,\rm available}\Delta t,\qquad
\sum_i\nu_i r_i\Delta t\le B_k+B_{\rm supply,k}.
$$

$B_{\rm supply,k}$는 틱 내 실제 반응에 가용한 공급 당량 [mol-eq]. 지연되어 도착하는 약품은 포함하지 않는다. 단순 중화형에서만 이 제약을 사용한다. 물리 흡수, 가역 탈착, 산화제 소비는 별도 종·반응으로 분리한다. 포화 용액의 물리적 보유량은 총 알칼리도와 동일하지 않다. 경쟁 종의 우선순위를 임의로 고정하지 않고 측정된 반응모형이나 제약 내의 근사 해법을 기록한다. 실제 팹 다성분 경쟁 흡수 계수 not found. 이 전이의 실험적 근거는 위 Chin 연구이며 수지와 가용량 제한의 구체식은 프로젝트 제안이다.

### 2.3 축산: 실내 농도와 배기 스크러버는 함께 풀어야 하지만 출력은 따로 평가

Cao, Zheng, Zhang, Wang, Cong, Wang, Dong (2022), Agriculture, Ecosystems & Environment 336, article 108021(권호/논문 식별자는 DOI 참조), *Pilot study on gaseous pollution removal efficiency of acid scrubbing in a broiler house*. 연구는 실제 축산 배기에 대해 pH 및 기체 체류시간을 중앙합성실험 설계(CCD)와 반응표면법(RSM)으로 평가했다. 최적 조건으로 보고된 pH 4.0, 체류시간 1.7 s에서 NH₃ 제거율 83.4%였다. 메탄은 입구 농도가 검출되지 않아 효율 미정이었다. 이 숫자는 해당 실험 초록의 결과이며 팹 운전값 또는 보편 최적값이 아니다. https://doi.org/10.1016/j.agee.2022.108021 ; https://www.sciencedirect.com/science/article/pii/S0167880922001700

국소 구역이 잘 혼합된 경우의 프로젝트 모델(발생·희석·포집 수지):

$$
V_j\frac{d C_{room,i,j}}{dt}=g_{ij}^{\rm uncap}+q_{\rm supply,j} C_{\rm supply,i}
-q_{\rm room,exh,j}C_{room,i,j}-r_{\rm other,ij}.
$$

$V_j$ [m³], $g^{uncap}$ 미포집 발생률 [mol/s], $q_{\rm supply},q_{\rm room,exh}$ [m³/s], $r_{\rm other}$ 기타 제거 [mol/s], $C$ [mol/m³]. 구역 압력/환기량이 유체 네트워크에서 결정될 경우 그 실제 값을 넣는다. 혼합 구역 모형은 국소 고농도 plume이나 공간 불균일을 해결하지 않는다. 2026년 *Optimisation of wet scrubber design for ammonia and odour mitigation in air recirculation ventilation systems for pig house*, Biosystems Engineering 공개 색인은 실내 NH₃ 수지와 스크러버 성능 모형을 결합한 실험실·현장 설계 방법을 제시한다. 전문/저자 및 정량 데이터 not found(색인 확인에 한정). https://www.sciencedirect.com/science/article/pii/S1537511026001157

국소 서비스와 시설 배출을 함께 비교할 필요는 Choi et al. (2022)의 팬 차압-체류시간 실험과도 일치한다. https://snu.elsevierpure.com/en/publications/evaluation-of-wet-scrubber-for-mitigation-of-ammonia-emission-fro/

### 2.4 압력손실: 독립적인 수력 상관식, loading 구간은 별도 상태

Balaban, Nikolovski, Perušić, Tadić (2023), Hemijska industrija 77(2), 99–109, *Experimental and modeling studies of mass transfer and hydrodynamics in a packed bed absorption column for CO2 – water system*. 이 연구는 여러 건조 차압·침수·전달 모형을 비교했다. 건조 차압에는 Billet 모형의 평균절대백분율오차(MAPE)가 6.5% 수준, 침수에는 Lobo 13.2%, Leva 17.4%, Takahashi 14.1%, Sherwood 23.2%, Bertetti 35.4%를 보고했다. Onda 전달계수로 계산한 총괄 전달단위 높이의 평균백분율오차는 15.5%였고 계산 높이는 대체로 실험 높이보다 작았다. 즉 전달계수를 과대평가하는 방향이었다. Table 3, Figs. 2, 5, §3. https://doi.org/10.2298/HEMIND230120014B ; https://doiserbia.nb.rs/ft.aspx?id=0367-598X2302099B

이 결과로부터 우리가 선택하는 저차 수력 모형:

$$
\frac{\Delta p_{\rm dry}}{Z}=a_D u_G+b_D u_G |u_G|,\qquad
\frac{\Delta p_{\rm wet}}{Z}=\frac{\Delta p_{\rm dry}}{Z}\Phi(h_L,\Psi,\rho,\mu,\ldots).
$$

$\Delta p/Z$ [Pa/m], $a_D$ [Pa s/m²], $b_D$ [Pa s²/m³], $u_G$ [m/s] (정방향에서 양), $h_L=V_{L,bed}/V_{bed}$ 액체 holdup [1], $\Phi$ 무차원 물 뿌림/체류량 보정. 건조-습윤 차이를 독립 보정하며, loading/flooding의 근접에 따라 $\Phi$ 또는 분리된 구간 함수를 실측 자료에 맞춘다. $\Psi$가 승인 범위를 벗어나면 모델 상태를 out_of_domain으로 전환하며, 단순 증가식을 외삽해 정상제거율을 내지 않는다. 이 식은 특정 논문에 대한 식 번호 인용이 아닌 Darcy형+관성항의 저차 프로젝트 근사다. Tsai (2010) Chapter 7의 실측은 건조와 습윤 상관식의 오차가 다르며, 외부에서 측정한 holdup을 일부 모형에 넣으면 개선되는 경우를 보였다. https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf

액체가 충전층을 적시는 시간의 영향이 중요하면 다음 수지로 holdup 상태를 구성한다.

$$
V_{\rm bed}\frac{dh_L}{dt}=Q_{L,in}-Q_{L,drain}(h_L,u_G,\theta_h)-Q_{L,entrain}-Q_{L,evap}.
$$

모든 Q는 [m³/s]이며 서로 같은 액체 체적 기준이다. $h_L$ 범위는 패킹의 빈 공간과 일치해야 한다. 초기 검증에서는 증발·미스트가 무시 가능한지를 별도 확인한다. 시간 파형의 $\theta_h$는 독립 드레인/추적자 시험 없이는 식별됐다고 표시하지 않는다. 연구 라이브러리에 $a_D,b_D,\Phi,\theta_h$의 보편 계수 not found.

최신 사례로 Krótki, Spietz, Więcław-Solny, Tatarczuk (2026), International Journal of Greenhouse Gas Control, *Experimental benchmarking of pressure-drop models for random packings in MEA-based CO₂ absorption columns*는 95 mm 탑에서 30 wt% MEA 및 네 랜덤 충전재의 건조/관수 차압을 비교한다. 공개 색인에는 건조 구간에서 금속 스프링의 저항이 더 큰 등 형상 간 차이가 보고되어 있다. 전문, 정확한 수치 표·차압 불확도 및 DOI not found; 따라서 수치 채택 금지. https://www.sciencedirect.com/science/article/pii/S1750583626002045

### 2.5 HVAC: 공용 팬은 공정의 입력이 아니라 제한된 공급자

LBL Modelica Buildings에는 팬/펌프 속도 제어, 압력 제어, 이상 유량 제어 구성 및 성능 데이터 레코드가 있다. 이상 유량 제어 모델도 닫힌 액추에이터에 무한 압력을 강제하는 문제에 대해 상한을 갖는다. 자료: https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_Movers.html ; https://simulationresearch.lbl.gov/modelica/releases/latest/help/Buildings_Fluid_Movers.html ; https://simulationresearch.lbl.gov/modelica/releases/v11.1.1/help/Buildings_Fluid_Movers_Data.html

공통 엔진에는 속도-압력-유량-전력을 함께 푸는 모델을 우선 도입한다. 유량을 강제하는 장치는 측정 입력으로 부여하는 component-test에서만 사용하거나 실제 제어의 제한을 구현한다. 제안한 네트워크 및 전력 정의:

$$
\Delta p_{\rm fan}(Q_G,s_f)=\Delta p_{\rm scrub}(Q_G,Q_L,h_L)+\Delta p_{\rm duct,net}(Q_G,\{q_j,d_j\})+\Delta p_{\rm other},
$$

$$
P_{\rm el,fan}=\frac{Q_G\Delta p_{\rm fan}}{\eta_{\rm tot}(Q_G,s_f)},\qquad
E_{\rm fac,W}=\frac{\sum_{k\in W}(P_{\rm el,fan,k}+P_{\rm el,pump,k}+P_{\rm aux,k})\Delta t_k}{3.6\times 10^6}.
$$

$s_f$ 정규화 회전수 [1], $d_j$ 분기 댐퍼 개도 [1], $\Delta p$ 동일 총압/정압 정의에서의 손실 및 상승 [Pa], $P$ 전기입력 [W], $\eta_{\rm tot}$ 팬·모터·구동기의 포함 범위에 맞춘 전체 효율 [1], $E$ [kWh]. 실제 팬 입·출구 총압 기준을 맞춘다. 측정된 전기입력 맵을 쓰면 별도로 효율을 다시 나누지 않는다. 정지/공회전 등 $Q_G=0$ 부근에는 실제 대기전력·속도 맵을 사용한다. 장치 압력차 하나를 팬 전체 압력으로 치환하지 않는다. 유효 팬 곡선·효율 맵이 없는 상태에서 $P\propto Q^3$만 사용해 실제 전력을 보증할 수 없다. 성능곡선과 효율/전력 구분 참고: https://simulationresearch.lbl.gov/modelica/releases/v4.0.0/help/Buildings_Fluid_Movers_UsersGuide.html ; https://simulationresearch.lbl.gov/modelica/releases/v11.1.1/help/Buildings_Fluid_Movers_Data.html

G36에서 채용하는 trim-and-respond는 말단 요청 집합을 이용해 덕트 정압 설정을 점진 조절한다. LBL Buildings.G36 SupplyFan 설명에는 요청 수, 압력 피드백, 설정 한계, 응답량·샘플 주기가 별개 신호로 정의된다. 이 API 형태를 전이하되 HVAC 기본값은 전이하지 않는다. https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Controls_OBC_ASHRAE_G36_AHUs_MultiZone_VAV_SetPoints.html

프로젝트용 안전제약 제어(개념식):

$$
p_{set,k+1}=\operatorname{clip}
\left[p_{set,k}-a\,{\bf1}_{R_k=0}+b R_k,\ p_{\min},p_{\max}\right],
\quad R_k=\sum_j {\bf1}_{q_j<q_{d,j}-\delta_j}.
$$

$a,b$ [Pa/제어갱신], $R$ 요청 수 [1], $\delta_j$ 서비스 부족 판정 여유 [m³/s]. 실제 화학 배기에서는 부족 신호를 단순히 무시하지 않고 승인된 인터록 및 독립 제약을 우선한다. 센서 invalid 상태에서는 최적화/trim을 신뢰하지 않는다. 압력 조정의 응답은 고정된 제어 갱신 시간과 slew limit를 갖는다. 이 식은 G36 원문 알고리즘 그대로가 아니라 공정 배기 적용의 개념적 예시다.

Deshpande, Casillas, Velmurugan, Granderson (2026), LBL 공개 회의논문 *Enter the AHU (36th Chamber of ASHRAE): A Multi-site Field Study of ASHRAE G36*, 17개 프로젝트 측정 결과를 종합한 초록은 제어 재프로그래밍의 HVAC 에너지 절감이 2–49%, 중앙값 18%였다고 보고한다. 공급온도 reset, 덕트 정압 reset, economizer 등 다양한 전략의 프로젝트별 결과이므로 팬 단독 절감률도, 스크러버 에너지 절감률도 아니다. 전체 원자료/불확도 및 각 전략 단독 인과 효과 not found. https://doi.org/10.20357/B77G80 ; https://bies.lbl.gov/publications/enter-ahu-36th-chamber-ashrae-multi

### 2.6 OR/경제성: 배출·서비스는 제약으로, 에너지·소모품은 목적함수로

다목적 최적화가 물리 모형을 대신할 수는 없다. 다음은 건물 공조의 수요 기반 제어와 선박의 부하별 허용영역에 착안한 프로젝트용 유한 시간 최적화 정의다(특정 논문 최적화 결과 아님).

$$
\min_{s_{f,k},Q_{L,k},b_k}
\sum_k\left[\pi_{e,k}P_{{fac},k}\Delta t_k/(3.6\times10^6)
+\pi_{w,k}Q_{{make},k}\Delta t_k+\pi_{b,k}b_k\Delta t_k\right]
$$

subject to

$$
q_{j,k}\ge q_{j,\min,k},\quad
F_{i,out,k}\le F_{i,\max,k},\quad
B_k\ge B_{\min},\quad \Psi_k\le \Psi_{\rm approved},\quad
(s_f,Q_L,p)\in\mathcal U_{\rm approved}.
$$

$\pi_e$ [통화/kWh], $\pi_w$ [통화/m³], $\pi_b$ [통화/mol-eq], $b_k$ 보충 약품 당량률 [mol-eq/s], $B$ [mol-eq], $F$ [mol/s], $\mathcal U$ 승인된 구동기/시설 운영 영역. 실제 배출 기준이 농도·질량·시간평균 중 무엇인지에 맞춰 제약을 별도 설정한다. 비용으로 화학적 안전 또는 최소 포집 요구를 상쇄하지 않는다. 실제 기준값·단가 not found. 운영 구간 및 계측이 선행한다는 근거: https://www.imorules.com/GUID-BB5F34BA-EA50-4D43-A7FF-75652F604478.html ; https://doi.org/10.20357/B77G80

공용 팬의 한 공정에 대한 한계 에너지 비용은 다른 수요를 동일하게 두고 해당 공정 수요를 변경한 반사실 운영점 비교로 정의할 수 있다.

$$
\Delta E_j=E_{\rm fac}(\boldsymbol q_d+\delta q_j\boldsymbol e_j)-E_{\rm fac}(\boldsymbol q_d).
$$

$\delta q_j$ [m³/s], $\boldsymbol e_j$ 단위벡터, $\Delta E_j$ [kWh] 동일 초기 상태와 입력 경로를 비교한 차이다. 한계비용은 일반적으로 모든 도구의 비용 배분 합과 같아야 하는 지표가 아니다. 회계용 배분과 정책 민감도는 별도 출력으로 둔다. 이 지표와 실제 팹의 최적화 절감률은 not found. 프로젝트에서 정의한 차분이다.

## 3. (c) 계수·운전 범위: 다른 산업의 출판값을 prior와 benchmark로 쓰기

### 3.1 구조화 충전재: 유효면적 독립 계측의 기초

Tsai, Seibert, Eldridge, Rochelle (2011; online 2010), AIChE Journal 57, 1173–1184, *A dimensionless model for predicting the mass-transfer area of structured packing*, https://doi.org/10.1002/aic.12345. 0.427 m ID 탑에서 공기 중 CO₂를 0.1 kmol/m³ NaOH에 흡수시키는 방법으로 구조화 패킹 9종을 평가했다. 아래 범위는 출판 초록의 실험 조건이다. https://aiche.onlinelibrary.wiley.com/doi/10.1002/aic.12345

| 실험 변수 | 출판 범위 | 단위 및 해석 |
|---|---:|---|
| 패킹 명목 비표면적 | 125–500 | m²/m³-bed |
| 액체 부하 | 2.5–75 | m³/(m² h), 순환 체적 유량/빈 단면적 |
| 겉보기 기체 속도 | 0.6–2.3 | m/s |
| 액체 점도 | 1–15 | mPa s |
| 액체 표면장력 | 30–72 | mN/m |
| 유효면적 비율 상관식 | ±13% | 해당 실험 데이터베이스를 설명한 범위; 센서 정확도나 외부 검증 오차가 아님 |

출처: https://doi.org/10.1002/aic.12345 . 해당 범위 내에서 면적과 액체 부하의 영향이 중요했으며 기체 속도·점도 변화가 면적에 미치는 영향은 상대적으로 미미하다고 보고했다. 이 주장은 해당 화학계·패킹·측정 범위에 제한된다. 높은 기체 유량이 차압에 미치는 영향과는 다른 관측량이다.

Tsai (2010), University of Texas at Austin 박사논문, *Mass Transfer Area of Structured Packing*, Eq. 4.13 및 Appendix D: 독립 반응속도·확산계수·평형 상수를 이용해 흡수 실험에서 계면적을 역추정한다. 이 연구에서는 화학 흡수법에 필요한 반응속도 모델을 wetted-wall column으로 확인하는 절차도 포함한다. https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf

이를 일반화한 원리(기상 저항이 충분히 작고 pseudo-first-order 액막 반응이 유효할 경우의 도출식):

$$
J= k_{L,\mathrm{eff}}c_L^*,\quad k_{L,\mathrm{eff}}\simeq\sqrt{k_2 c_B D_L},\quad c_L^*=p_i/H^{pc}.
$$

$k_2$ [m³/(mol s)], $c_B$ 반응액 성분 농도 [mol/m³], $D_L$ [m²/s], $k_{L,eff}$ [m/s], $H^{pc}$ [Pa m³/mol], $p_i$ [Pa]. $J$ [mol/(m² s)]. 액상 벌크 용존량 무시·반응물 과량 등 조건이 충족되지 않으면 이 근사식은 부적합하다. 같은 전달 시험으로 $a_e,k_2,H,D_L$ 전부를 보정해서는 독립 계측이 아니다. 기상 유출입에서 총괄값만 식별되는 경우에는 계면적을 실측으로 표시하지 않는다.

### 3.2 새 공개 실험: 범위 밖으로 나가면 액체 공급이 오히려 가스 처리 용량을 줄인다

Balaban et al. (2023), §2–3, Table 2: Armfield UOP7-MKII 0.08 m ID 탑, 두 구간 각각 약 0.58 m, 10×10 mm 유리 Raschig ring, 비표면적 440 m²/m³. 건조 시험 공기 20–150 L/min; 흡수 실험 공기 40–70 L/min, 물 1–5 L/min, 추가 CO₂ 3 또는 4 L/min. 수돗물과 공기를 사용한 실험이다. CO₂ 액상 농도는 0.0277 M NaOH 적정으로 각 분석을 3회 반복했다. https://doiserbia.nb.rs/ft.aspx?id=0367-598X2302099B

| 물 유량 [L/min] | 침수 시 공기 유량 [L/min] | 침수 시 기체 겉보기 속도 [m/s] |
|---:|---:|---:|
| 2 | 190 | 0.63 |
| 4 | 106 | 0.35 |
| 6 | 57 | 0.19 |
| 8 | 35 | 0.12 |

출처: 위 논문 Table 2, p.104. 전체 표에는 3, 5, 7 L/min 조건도 있다. 위는 원자료 위치를 식별하기 위한 선택 행이다. 다른 패킹/유체로 이 수치를 사용하면 안 된다. 의미는 더 많은 액체를 넣으면 물질전달이 좋아지는 상황이라도 기체가 통과할 수 있는 운전 영역은 줄어들 수 있다는 것이다. 같은 실험에서 Onda의 HOG 오차 평균 15.5%였다는 사실은 범위 내에서도 총괄 전달과 수력 모형을 별도로 평가해야 한다는 실증 근거다. 위 수치는 모두 해당 논문 결과이며 실제 팹 침수곡선 not found.

### 3.3 선박과 축산: 출판된 관측 성능과 미계측 계수

| 연구(연도, venue) | 조건 및 관측값 | 의미와 전이 한계 |
|---|---|---|
| Santos et al., 2024, JGR Atmospheres 129(5), §3.1 | 디젤 부하 25%: SO₂/CO₂ 비율 0.9까지 저감 보고; 50%: 4.3–6.3; 75%: 8.2 | 같은 장치의 부하별 처리 제한; 고습 계측 실패로 완전한 제거율 계측 아님. Kca·차압·전력 계수 not found. https://doi.org/10.1029/2023JD040389 |
| Chin, Tam, Yin, 2022, Environmental Science and Pollution Research 29, Methods | 약 100 mm ID 유리 실험장치, 세정액 보유량 2.5 L, 순환 60 min; 별도 저 L/G 시험 15 L/m³, 30 min | 보유량과 재순환량 구별, 화학종별 시간 이력; 반도체 산성 가스 계수나 팬 곡선 not found. https://doi.org/10.1007/s11356-021-16155-9 |
| Roh, Kim, Shin, Lee, Wi, Ahn, 2021, Journal of Animal Environmental Science 23(1), 14–20 | 축산장 NH₃, 유입 농도 보고 범위 18.0±2.9~21.8±3.4 ppmv. 저자 초록의 저감률 18–25% | 평균 효율이 높지 않을 수도 있음; 주야간·세정수 조건 영향. ±는 초록 보고값이며 센서 표준불확도라고 볼 근거 not found. https://doi.org/10.11109/JAES.2021.23.1.014 |
| Cao et al., 2022, Agriculture, Ecosystems & Environment, 108021 | pH 4.0, 체류시간 1.7 s의 연구 내 최적 조건, NH₃ 83.4% | 실험계획법 사례; 메탄 입구 미검출로 효율 미정. 차압/독립 Kca 범위 not found. https://doi.org/10.1016/j.agee.2022.108021 |
| Jessop, Mobley, Tanthana, Gupta, Lail, 2026, International Journal of Greenhouse Gas Control 153, 104671 | 2022 TCM 파일럿 시험; 냉간/열간 기동 및 부하 추종, 열간 기동에서 90% 포집까지 시간 70% 단축(초록의 비교), 평균 포집률 82.3% 대 냉간 63.5% | 이전 액상 상태·기동 순서가 중요하다는 증거. 재생기 온도·증기 제어 자체는 단순 팹 세정수 모델에 해당하지 않음. https://doi.org/10.1016/j.ijggc.2026.104671 ; https://www.rti.org/publication/dynamic-operation-with-non-aqueous-solvent-at-technology-centre-m |

Jessop et al. (2026)의 논문 색인 Table 1 설명은 동적 파일럿 시험 캠페인 14건 중 공개 동적 검증 데이터셋이 있는 경우가 6건이라고 기술한다. 이는 저자들의 문헌 집계이지 전체 산업의 완전한 통계가 아니다. 전문은 HTTP 403으로 열리지 않아 해당 6개 파일의 직접 다운로드·독립 검증은 not found. https://www.sciencedirect.com/science/article/pii/S1750583626001015

### 3.4 계수를 고를 때 중요한 통계적 구분

관측만으로 얻은 겉보기 계수(아래 정의)는 고정 평형농도, 정상 기체 플러그 흐름, 유량·농도 기준 일치 때만 총괄 전달계수로 해석된다.

$$
\kappa_{\rm app}=-\frac{u_G}{Z}
\ln\left(\frac{C_{\rm out}-C^*}{C_{\rm in}-C^*}\right).
$$

$\kappa_{\rm app}$ [s⁻¹]; $u_G/Z$ [s⁻¹], $C$ 동일 단위, $C^*$ 별도 계측/평형 계산. $C^*=0$으로 가정하면 $\kappa_{\rm app}=-(u_G/Z)\ln(C_{\rm out}/C_{\rm in})$. 농도차가 양수이고 비가 0보다 클 때만 적용. 검출한계 이하 농도는 상하한 구간으로 표현한다. Tsai의 반응성 면적 실험과 Balaban의 HTU 평가가 이러한 역산의 참고이며, 여기서는 프로젝트용 유도식을 사용한다. https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf ; https://doi.org/10.2298/HEMIND230120014B

겉보기 계수 하나를 독립적인 $k_g,k_l,a_e,C^*$ 네 계수인 것처럼 기록하면 안 된다. 예컨대 $K_c a_e$만 관측에 들어가는 식에서 $K_c\to\lambda K_c$, $a_e\to a_e/\lambda$로 바꾸어도 예측은 같다. 별도의 물질전달 면적 시험이나 막 계수 시험 없이는 두 값이 구조적으로 식별되지 않는다(위 식의 대수적 귀결).

## 4. (d) 공개 데이터: 이번 시각의 핵심 신규 자료

### D-A. UT Austin 구조화 충전탑: 실제 입·출구 농도와 충전층 차압이 같은 행

출처: Robert Edison Tsai (2010), *Mass Transfer Area of Structured Packing*, University of Texas at Austin, PhD dissertation, §4, Appendix B.3 Table B.8(인쇄 p.308부터), Table B.9(수력 데이터), Appendix D(인쇄 pp.351–354). 전체 공개 PDF: https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf

Table B.8의 M250Y — SRP 0803 — Packing Config. 2 — 높이 Z=3.1 m의 선택 행을 다음에 전사한다. 원본의 실측/계산된 파생량을 구분하기 위해 유효면적 비율은 열 이름 그대로 별도 표시한다. 부록 데이터의 운전 조건 중 $T_{\rm corr}$는 액체와 가스 온도의 보정 평균이며 독립 열역학 입력으로 간주하려면 원문의 정의를 사용한다.

| SRP 0803 행 | L [m³/(m² h)] | uG [m/s] | Tcorr [°C] | ΔP/Z [Pa/m] | CO₂ in [ppm] | CO₂ out [ppm] | OH⁻ [kmol/m³] | ar [1, 역추정] |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.45 | 1.47 | 13.5 | 87 | 411 | 302 | 0.1055 | 0.67 |
| 2 | 5.98 | 1.47 | 13.1 | 91 | 410 | 286 | 0.1020 | 0.80 |
| 5 | 24.46 | 1.47 | 11.3 | 124 | 409 | 276 | 0.0997 | 0.91 |
| 6 | 36.63 | 1.47 | 11.0 | 324 | 408 | 268 | 0.0974 | 0.99 |
| 7 | 2.70 | 0.98 | 10.2 | 39 | 408 | 273 | 0.0951 | 0.66 |
| 8 | 6.15 | 0.98 | 10.0 | 41 | 408 | 250 | 0.0928 | 0.81 |
| 11 | 24.46 | 0.98 | 9.2 | 59 | 407 | 234 | 0.0922 | 0.93 |
| 14 | 60.96 | 0.98 | 8.8 | 400 | 406 | 216 | 0.0895 | 1.08 |

원문 위치: Appendix B.3, Table B.8, M250Y/SRP0803 블록. 수치는 PDF 본문 추출에서 확인했다. 페이지 이미지 재확인 요청은 cache miss였으므로 별도 재전사가 필요하다. 자료는 CO₂ 흡수시험의 실제 장치별 정상 조건이지 팹의 실측값이 아니다.

예를 들어 행 1에서 $C^*=0$의 겉보기 근사로 $\eta_c=1-302/411\approx26.5\%$, $\kappa_{\rm app}=(1.47/3.1)\ln(411/302)\approx0.146\ {\rm s^{-1}}$, 충전층 전체 $\Delta p=87\times3.1=269.7\ {\rm Pa}$이다. 행 6에서는 $\eta_c\approx34.3\%$, $\kappa_{\rm app}\approx0.199\ {\rm s^{-1}}$, $\Delta p=1004.4\ {\rm Pa}$이다. 농도 저감은 약 7.8 pp 증가하는 동안 충전층 차압은 약 3.7배가 된다. 입력 온도와 OH⁻도 변하므로 L 변화만의 인과효과로 판정하지 않는다. 이 수치는 위 공개 행에서 계산한 파생량이며 논문이 별도로 검증한 계수가 아니다.

또한 $a_r$가 1을 조금 넘는 행은 기하 표면적에 대한 유효 계면적 추정 비율이지 확률이 아니다. 단순히 1로 잘라내면 원자료를 변조한다. 액적/액상 계면, 계산 불확도, 명목 면적 정의 등 원인별 구분이 필요하며 행 14의 정확한 원인 not found. 물리 모델의 젖음 분율 $w\in[0,1]$과 유효면적 비율 $a_e/a_p$는 별도 필드로 둔다.

계측 불확도(원문 §4 및 Appendix D):
- Horiba VIA-510 IR 분석기, 0.05 vol% CO₂ 범위(500 ppm), 원문 기기 재현성 ±0.5% full scale. Appendix D에서 사용한 농도 불확도는 ±5 ppm이다. 기기 재현성 사양과 계산에 채택한 불확도는 동일한 개념이 아니다.
- Appendix D: 온도 ±1.8 K; 공기 유량 계산용 annubar 압력 전달기 ±4.2 Pa; 정압 ±27.2 Pa. annubar 차압은 충전층 자체 차압이 아니다.
- 충전층 차압은 Rosemount 병렬 저·고 범위 전달기(상한 750/6215 Pa)로 측정했다(인쇄 p.92). 각 장치 범위에서의 실제 교정 정확도/확장불확도는 not found. 범위를 센서 오차로 사용하지 않는다.
- Appendix D의 예시(25°C, 1 m/s, 3.048 m, 0.1 mol/L NaOH, CO₂ 400→250 ppm)에서 유효면적 계산의 절대 오차는 13.8 m²/m³였다. 저자는 해당 예시에서 온도 불확도의 영향을 중요하게 보았다. 모든 행에 동일한 면적 오차를 부여하지 않는다.

독립 계측의 한계: 원문은 기상 분석을 입구 또는 출구에서 수행한다고 설명한다. 동일 행은 시험 조건에서의 입·출구 짝이며 완전한 동시 연속 로그가 아니다. raw 시간순 센서 데이터, 각 행의 측정 시간·정확한 공분산·팬 전력 및 시설 전체 에너지 not found. 원문은 대학 PDF 표이지 CSV가 아니다. 그래도 C103의 농도+차압 동시 조건 검증 후보로서 가장 유용하다.

### D-B. Balaban 2023: 독립 dry/flood/absorption 시험

논문 PDF https://doiserbia.nb.rs/ft.aspx?id=0367-598X2302099B ; DOI https://doi.org/10.2298/HEMIND230120014B .

| 원문 위치 | 측정/비교 항목 | 사용 가능한 것과 결손 |
|---|---|---|
| Fig. 1, §2 pp.100–101 | 장치/계측 배치, 상·하·중간 압력, 가스 농도 센서, 물/기체 전자 유량계 | 입력 배치/실험 단계는 확인; 기종별 표준불확도 not found |
| Fig. 2 p.104 | 건조 차압 대 기체 유량과 여러 상관식 | 건조 수력 시험; 개별 raw 숫자 표/CSV not found |
| Table 2 p.104; Table 3 p.105 | 유량별 침수와 상관식 MAPE | 실제 운전 한계 비교; 압력/농도 동시 행 아님 |
| Figs. 4–5 p.106 | 물 유량별 흡수율 및 HOG 실험/계산 비교 | 흡수 모델 비교; 기상 출구가 액상 적정 수지에서도 계산됨. 동일 행 실측 CO₂ in/out+wet ΔP의 raw 표 not found |

공개 본문에서 표·본문 위치를 확인했으며 PDF 페이지 스크린샷은 서버 오류로 열리지 않았다. 시각 자료 숫자를 임의 추출하지 않았다. 이 연구는 하나의 장치에 대한 독립 시험 분리 프로토콜로 채택하고, D-A의 구조화 패킹과 수치 합산하지 않는다.

### D-C. 선박의 부하별 농도 관측과 실패 데이터

Santos et al. (2024), JGR Atmospheres, §3.1의 수치와 고습 센서 실패를 위 §1, §3에 명시했다. https://doi.org/10.1029/2023JD040389 ; https://research.chalmers.se/publication/540299/file/540299_Fulltext.pdf . 출구 SO₂/CO₂를 부하별 지표로 사용할 수 있지만 이 자료에서 동일 행의 독립 측정된 SO₂ in/out ppm, 가스 유량, 세정액 유량, 압력손실, 팬 전력과 각 센서 불확도를 모두 확인한 원표 not found. PDF 스크린샷 요청은 cache miss였다.

Chin et al. (2022) Methods, Table 1–2, Figs. 9–10, Table 5는 반응물 종류에 따른 기상/액상 분석과 시간 적분 관측을 제공한다. https://link.springer.com/article/10.1007/s11356-021-16155-9 . 시료 전환 밸브를 사용한 점에 유의한다. 농도와 동일 시간 차압의 원표, 전체 가스 분석기 정확도/불확도, 팬 전력 not found. 반응망 및 관측 시간 계약의 참고이지 팬 부하 보정용 데이터가 아니다.

### D-D. 국내 축산 현장: 정상 제거율에 대한 조건부 성능

Roh et al. (2021), *세정수 유형에 따른 소규모 습식 스크러버의 암모니아 저감효율 평가*, Journal of Animal Environmental Science 23(1), 14–20, DOI https://doi.org/10.11109/JAES.2021.23.1.014 ; 공개 초록 https://www.jaes.or.kr/articles/article/x40e/ . 세정수, 염기성 제제, 미생물 제제를 사용할 때 출구 NH₃ 농도가 각각 17.3±2.7, 15.5±1.9, 13.0±1.5 ppmv로 보고되었다. 초록에서 주야간 효율 차이를 온도와 연관지었지만 다른 교란 변수를 모두 제거한 인과 실험이라고 볼 근거는 not found. 논문 초록이 제시하는 유입 범위와 출구 평균을 임의로 대응시켜 개별 짝 제거율을 계산하지 않는다. 실제 raw 동시 유량·농도·차압과 센서 표준불확도 not found. 이번 조사에서는 초록 페이지만 확인했다.

### D-E. 최근 1D 축약모형 재현 코드 및 2026 탄소포집

Lin et al. (2024), 논문 코드 https://github.com/LLNL/DynamicSimCCS . 1D 축약 모델 구현/실험 비교 노트북이 공개된 후보이다. 실험 입력과 raw concentration/pressure 데이터 원파일은 코드 실행/감사 전까지 not found. Jessop et al. (2026) 연구 초록 https://www.rti.org/publication/dynamic-operation-with-non-aqueous-solvent-at-technology-centre-m 는 부하 추종·기동 상태 실험이 존재함을 확인해 준다. 전체 동적 로그와 계측 불확도, 팬 전력 원표 not found. 해당 데이터를 실제 held-out 수행했다고 주장할 수 없다.

### D-F. 자료의 증거 사용 범위 정리

| 후보 | 농도 in/out | Δp | 불확도 | 시간 이력 | C103 사용 등급 |
|---|---|---|---|---|---|
| Tsai B.8 | 짝 수치 | 동일 행 Pa/m | 농도·유량/온도 일부 확인, bed Δp 오차 not found | not found | 우선 정상상태 독립 벤치마크 후보(별도 CO₂ 프로파일) |
| Balaban 2023 | 흡수 효율과 HOG 도표 | dry 및 침수 별도 | 기기별 정량 not found | not found | 독립 구성요소·한계 실험 |
| Santos 2024 | SO₂/CO₂ 부하 지표 | not found | 센서 실패 확인, 수치 not found | 불완전, raw not found | 관측 실패/부하 시나리오 |
| Chin 2022 | 종별/액상 반응 관측 | 동시값 not found | not found | 실험 시간/적분 | 반응망 및 시간 상태 |
| Roh 2021 | 보고 평균·변동 | not found | 표준불확도 not found | raw not found | 온도/세정액 교란의 근거 |
| Jessop 2026 | 포집률 요약 | not found | not found | 동적 시험 존재, raw not found | 기동/부하 추종 검증 설계 |

자료 위치와 출처는 D-A~D-E 각각의 공개 URL을 사용한다. 우리가 찾은 2021–2026년 연구 중 실제 제조시설의 여러 도구 수요·전달 배기량·스크러버 동시 입출구 농도·충전층 차압·팬 및 펌프 전력·계측 불확도·전체 입력 이력을 한 번에 담은 공개 데이터는 not found. 그러므로 D-A가 해당 빈칸을 완전히 해소하지 않는다.

## 5. (e) 검증 방법: 보정과 독립 검증의 구체적 분리

### 5.1 통계·ML: 높은 예측 R²가 물리 모형 식별을 보장하지 않는다

Foroughi, Naderi, Ghaemi, Kalami Yazdi, Mosavi (2024), Scientific Reports 14, 19711, *Analysis of effective area and mass transfer in a structure packing column using machine learning and response surface methodology*. https://www.nature.com/articles/s41598-024-70339-0 ; https://doi.org/10.1038/s41598-024-70339-0 .

원문 Methods는 Wang의 실험 데이터셋(약 0.428 m 탑, 공기 중 400 ppm CO₂의 NaOH 흡수)을 재사용했다. $a_f$, $k_L$, $k_G$ 자료 수를 각각 1976, 927, 472로 보고하며, 여러 ML 회귀와 RSM을 비교한다. 90/10, 80/20, 70/30, 60/40 train/test 분할 및 k-fold를 사용한다(Methods, Fig. 6, Tables 13, 15, 17). 저자들은 가스막 계수의 일부 RBF 평가에서 R²=0.99를 보고한다. 그러나 Table 4/Methods에는 일부 계수 예측의 입력으로 출구 농도, NTU, HTU도 포함된다. 이러한 값은 이미 결과를 측정한 inverse problem에는 쓸 수 있지만 미지 출구농도 예측에서는 사용할 수 없는 경우가 있다. 이는 우리 목적에 대한 누출 위험 분석이지 원 논문의 사기/오류 판정이 아니다. 분할별 타 설비·미지 패킹에 대한 외부 예측 성능, 미래 팹 출구농도/차압 예측, 원 실험 장치와 완전히 다른 계측 조건의 오차 not found.

프로젝트 제안: 기존 물리식의 총괄계수 또는 수력 보정만 대리모형으로 학습한다. 입력 $x$는 기하, 실제 유량, 온도, 공급 액상 상태처럼 예측 시점에 알 수 있는 것에 한정한다.

$$
\log\kappa(x)=\log\kappa_{\rm phys}(x)+g_\theta(x),\qquad
\log\Phi(x)=\log\Phi_{\rm phys}(x)+h_\theta(x).
$$

$\kappa$ [s⁻¹], $\Phi$ [1], $g,h$ [1]. 로그는 실제 구현에서 동일 기준값으로 나눈 무차원 비율에 적용한다(위 식은 그 표기 생략). 양수 조건의 보정에만 사용하고 zero-flow, dry-bed, 탈착 등은 물리 분기에서 처리한다. 훈련 영역 밖에서는 신뢰도가 없는 ML 보정을 끄거나 보수적 미판정으로 반환한다.

가중 최소제곱의 예:

$$
\mathcal L(\theta)=\sum_{g\in\mathrm{cal}}\sum_{k\in g}\sum_z
\frac{(\hat z_{gk}-z_{gk})^2}{u^2_{gk,z}}+\lambda\|\theta-\theta_0\|^2 .
$$

$z$는 농도 [ppm], 차압 [Pa], 전력 [W] 등의 관측량, $u$는 해당 단위의 표준불확도(정량 미확인 시 가중치 선정 근거/가정 기록), $\lambda$ 정규화 강도(단위 일치한 $\theta$ 사용), $g$는 장치 또는 실험 run 그룹. 센서 오차를 독립이라고 무조건 가정하지 말고 공분산이 알려지면 벡터 잔차의 공분산 역행렬을 사용한다. 시간상 인접한 행을 무작위 분리하면 공통 초기 상태나 반복 운전 조건을 공유할 수 있으므로 장치-패킹-시험 campaign 단위로 분할한다. 이 설계는 프로젝트 제안이며 Foroughi 연구에서 동일한 분할을 사용했다는 뜻이 아니다.

식별 가능성 확인: $J_{ab}=\partial \hat z_a/\partial\theta_b$의 스케일을 정규화한 후 특이값과 유효 랭크를 보고한다. 민감도 열이 거의 비례하면 계수를 묶거나 별도 관측을 추가한다. 여러 계수의 임의 적합보다 단순한 총괄계수와 독립 측정 우선. 특정 허용 조건수/특이값 절단 기준 not found; 센서 오차와 허용 예측 오차에 맞춰 사전 정한다.

### 5.2 공개자료 독립 시험 후보 H-ADJ-STATIC (정상상태 재생)

목적: 실제 반도체 스크러버의 검증에 앞서 독립된 CO₂–NaOH 구조화 충전탑에서 두 관측을 동시에 예측하는지 검사한다.

원자료 D-A: https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf (B.8–B.9 및 Appendix D). 단일 파일 안에는 여러 SRP run/configuration이 있으므로 동일 run에서 나온 행은 그룹으로 묶는다. 이번 조사에서 SRP0803의 일부 출력값을 열어 보았으므로 이 보고서 작성자가 이 데이터를 블라인드라고 주장할 수 없다. 정확한 독립 hold-out은 별도의 실행자/자료 관리자에게 맡겨야 한다.

| 단계 | 입력 및 제한(제안) | 결과 |
|---|---|---|
| H0 | 모델 형식/solver/코드 고정. D-A의 M250Y 다른 run/configuration 및 허용된 독립 면적·수력 시험만 보정에 사용. | parameter source, split manifest |
| H1 | SRP0803 전체 그룹을 재생 후보로 지정. 각 정상 입력 행에 대해 L, uG, Tcorr, inlet CO₂, OH⁻, 패킹 및 높이만 공급. Tcorr가 실제로 결과를 사용하는지 별도 점검. | CO₂ out ppm과 ΔP/Z Pa/m 예측 |
| H2 | 보정 중 해당 run 출구 농도·차압·역산 ar 값 금지. 전사 자료 관리자가 별도 신규 run을 완전히 보류하면 진정한 held-out으로 인정 가능. | 결과 봉인 후 관측 열 공개 |
| H3 | 전체 group의 예측 오차, 불확도, 영역 위반, 각 분모를 보고. | 성능判定은 출구 농도/차압 개별 및 결합 |
| H4 | 압력 오차 때문에 수력 계수를 바꾸거나 농도 오차 때문에 전달 계수를 바꾼 경우 기존 test를 개발 데이터로 승격. | 새 독립 run 요청 |

H1의 공개표는 정상상태 입력의 순서/집합만 있으며 실제 각 plateau의 유지시간과 초기 액체 이력은 not found. 따라서 이 시험은 정상상태 재생이며 동적 입력 역사 검증으로 대체하지 않는다. 표에 등장하는 OH⁻를 실제로 측정된 입력 조건으로 사용하되, 이를 이용하여 탱크 농도 상태 모델까지 독립 검증했다고 주장하지 않는다. 각 행의 차압을 전달계수 입력으로 사용하는 변형과 독립 차압 예측을 구분한다.

### 5.3 전향적 held-out H-ADJ-DYN: 부하 및 초기 상태의 독립 시험

동적 탄소포집 연구의 핵심은 동일 정상 조건이라도 기동 초기 액상 상태나 이전 부하 이력에 따라 목표 회복이 다르다는 것이다. Jessop et al. (2026) 출처 https://doi.org/10.1016/j.ijggc.2026.104671 ; https://www.rti.org/publication/dynamic-operation-with-non-aqueous-solvent-at-technology-centre-m . H-ADJ-DYN은 이 원리를 팹 스크러버에 옮기는 **미실행 사전등록안**이며, 아래 비율은 실측 또는 승인 운전 설정이 아니다.

실제 시설 담당자가 승인한 기저 유량 $Q_{G,0},Q_{L,0}$, 유입 몰농도 $C_0$, 안전한 화학 가용량 $B_0$, 팬 제어 모드를 먼저 확인한다. 승인된 범위 안의 작은 변동만을 실제 계측 로그로 재생하거나 검증된 시험 장치에서 수행한다. 공급 부족·침수·안전 인터록 조건은 실제 위험한 상태를 만들지 않고 기 확보 기록 또는 격리된 검증 장치 데이터로 검사한다.

| 시간 [min, 예시] | 실제 시험 입력 목표(정규화 예시) | 구별하려는 현상 |
|---|---|---|
| 0–10 | 기준 $Q_G/Q_{G,0}=1,\ Q_L/Q_{L,0}=1,\ C_{in}/C_0=1$ | 관측기 안정 및 초기 액체 조성 기록 |
| 10–20 | 가스 유량 0.9, 액체 유량 1, 농도 1 | 기체 체류시간·팬 서비스 영향 |
| 20–30 | 가스 유량 0.9, 액체 유량 0.9, 농도 1 | 액체 분배/holdup 및 차압 |
| 30–40 | 가스·액체 유량 1, 농도 1.1 | 화학 용량의 순간 부하 응답 |
| 40–60 | 모든 목표 1로 복귀 | 농도·차압·전력 회복시간 |
| 반복 campaign B | 같은 입력 역사, 다른 승인된 초기 액상 상태(실측 조성) | 상태 저장/복원과 화학 용량의 경로 의존성 |

시간 간격은 센서 응답과 실제 hold 시간에 따라 사전 고정하며 위 10분은 예시일 뿐이다. 실제 입력은 목표가 아니라 계측된 전체 기록 $Q_G(t),Q_L(t),C_{in}(t),p(t),T(t),B_{\rm supply}(t)$, 초기 탱크 조성/holdup, 팬 속도, 댐퍼 요청, 운전/계측 상태다. 각 경계에 대해 두 개의 실험 모드를 분리한다.

1. Component replay: 측정한 가스·액체 유량을 경계 입력으로 주어 출구 농도와 장치 차압을 예측한다. 이 모드에서 유량 예측을 통과했다고 주장하지 않는다.
2. Facility replay: 측정 팬 속도/제어 요청과 도구 수요, 네트워크 경계 및 액체측 실제 제어 입력을 주고 전달 유량, 충전층/전체 차압, 전기 입력, 출구 농도를 동시에 예측한다. 측정 유량·전력을 숨긴다.

유량/온도 변동 시 인·출구 농도 센서의 sampling window와 delay, 압력 기준, 분석기 zero/span 기록을 정합한다. 일부 습윤 시료 측정이 무효가 된 실제 사례는 Santos et al. (2024) §3.1에 있다. https://doi.org/10.1029/2023JD040389 . 초기 상태와 제어기 내부 적분기 상태를 저장하여 동일 입력으로 replay할 수 있게 한다. 실제 검증 입력 로그와 봉인된 관측값 not found; 실험은 실행하지 않았다.

### 5.4 오차 단위·분모 및 사전 판정 계약

모든 시험에서 예측과 관측의 차이를 물리단위로 평가한다(다음은 정의 및 프로젝트 계약).

$$
e_{z,k}=\hat z_k-z_k,\quad
{\rm RMSE}_z=\sqrt{\frac{1}{n_z}\sum_{k\in W_z} e_{z,k}^2},\quad
{\rm bias}_z=\frac{1}{n_z}\sum_{k\in W_z}e_{z,k}.
$$

$n_z$는 사전 정의한 유효 관측창의 수. 서로 다른 관측창 길이일 때는 사전 고정된 시간 가중 RMSE로 계산한다. 단위는 z와 동일하다. MAPE는 $\frac{100}{n}\sum |e/z|$ [%], 0/검출한계 근처에서 불안정하므로 그런 구간에서는 절대오차/검열구간을 우선한다. Balaban et al. (2023)은 상관식 비교에서 MAPE를 사용했다. https://doi.org/10.2298/HEMIND230120014B

| 관측 z | 오차 단위 | 사전 고정할 관측창/의사결정 분모 |
|---|---|---|
| C_out | ppmv 또는 mg/기준 m³ | 실제 센서 평균창, 건습·T/p 기준 및 검출한계 |
| ΔP/Z, ΔP_bed | Pa/m, Pa | 충전층 포트와 Z, 별도 미스트 제거기 압력 |
| 실제 전달 q_j | m³/s | 각 공정의 안전상 최소 요구량, 동일 실측 유량 기준 |
| 팬 및 펌프 전력 | W 또는 kW | 전기 경계, 공회전 포함 여부 |
| 총 에너지 | kWh | 동일 전체 horizon 및 facility 자산 |
| 누적 배출 | kg 또는 mol | 같은 화학종, 기간 유입몰수 및 배출몰수 |
| 회복시간 | s 또는 min | 사전에 정한 목표 대역과 최소 지속 시간 |
| 제거율 | percentage points | 동일 유입량 가중 및 기준기간; 낮은 유입에 주의 |

사전에 책임자가 결정해야 하는 허용 오차 $\delta_z$: 첫째, 두 정책의 실제 차이를 구별하는 최소 효과 크기 또는 배출/공정 요구 안전 여유를 근거로 $\delta_z$를 설정한다. 둘째, 센서 교정/재현성·입력 오차·수치 수렴에서 불확도를 추산한다. 셋째, 허용오차보다 측정 불확도가 크면 결과가 미결정일 수 있음을 명시한다. 데이터 조회 전에 값을 봉인한다. 기존 C103의 불확도 계약 및 Tsai Appendix D의 실험오차 전파를 참조한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C103/webgpt.md ; https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf

$$
u_z^2 \simeq \nabla_x z^\mathsf{T}\Sigma_x\nabla_x z,\qquad
u_{\rm val}^2=u_{\rm exp}^2+u_{\rm inp}^2+u_{\rm num}^2
$$

두 번째 식은 독립인 경우에 한정한다. $u$ [z와 동일 단위], $\Sigma_x$는 입력 공분산. 시간대 및 공통 교정에서의 상관을 무시하지 않는다. 모형 불일치 자체는 오차 예산에 숨기지 않는다. 사전 계약 예시:

$$
|e_z|+U_z\le\delta_z\Rightarrow PASS;\quad
|e_z|-U_z>\delta_z\Rightarrow FAIL;\quad
\text{otherwise INCONCLUSIVE}.
$$

$U_z=k_{\rm cov}u_{\rm val}$, 포함확률과 포함계수는 자료의 분포/교정 정보에 따라 미리 선택한다. 안전과 배출 기준은 단측 제약으로 별도 평가한다. 이는 기존 C103 계약의 재사용이며 여기서 추가하는 것은 **회복시간, 공용 팬 전체 전력, 개별 도구 전달량, sensor invalid 판정**이다.

H-ADJ-STATIC의 Tsai 실험에 대해 예를 들어 농도 허용오차 15 ppm과 차압/높이 20 Pa/m를 사전 논의용으로 설정할 수 있지만, 이 숫자는 문헌의 허용범위나 실제 시설 요구값이 아니다. 차압계 불확도가 not found이므로 이 예시 계약으로 실제 PASS를 선언할 수 없다. H-ADJ-DYN 역시 실제 장치 허용오차와 실측계기 사양 not found. 이 보고서에는 예측 RMSE, 독립 validation PASS, 팬 전력 절감 결과가 없다.

통계적 판정은 하나의 전체 평균이 큰 오류를 숨기지 않게 사전에 group별 평가를 포함한다. run별 $e_z$와 worst group, 정상/기동/부하 전이, invalid 개수를 함께 보고한다. 인접 행의 상관을 고려해 반복 run 단위 요약 또는 block bootstrap을 검토한다. 시험 횟수·블록 길이는 독립 실험 수와 상관 구조를 보고 사전 결정할 사항이며 보편 수치 not found.

## 6. 2021–2026 동향의 전이 판정 및 엔진 통합

| 시기 | 연구·지침 | 신규로 얻는 방법 | 판정 |
|---|---|---|---|
| 2021 | IMO MEPC.340(77), Circ.883/Rev.1 | 승인 구간과 분석기 실패를 기록하는 계약 | 채택(구조), 수치/법령 적용 금지. https://www.imo.org/en/ourwork/environment/pages/index-of-mepc-resolutions-and-guidelines-related-to-marpol-annex-vi.aspx |
| 2021–22 | Roh et al.; Cao et al.; Choi et al. | 세정수·기체 체류시간·팬 영향의 교차 조건 실험 | 별도 프로파일, 농도 효율만 최적화 금지. https://doi.org/10.11109/JAES.2021.23.1.014 ; https://doi.org/10.1016/j.agee.2022.108021 ; https://snu.elsevierpure.com/en/publications/evaluation-of-wet-scrubber-for-mitigation-of-ammonia-emission-fro/ |
| 2022–23 | Chin et al. 및 후속 해양 연구 | 반응 전환과 포집 및 액상 보유를 구별 | 필요 종에만 선택적 반응망. https://doi.org/10.1007/s11356-021-16155-9 ; https://doi.org/10.1016/j.cej.2023.142299 |
| 2023 | Balaban et al. | dry/wet/flood/HTU를 나누는 실험 | 독립 검증 단위로 채택. https://doi.org/10.2298/HEMIND230120014B |
| 2024 | Santos et al. | 고습 시료 계측 실패와 부하별 성능 | invalid를 물리상태와 분리. https://doi.org/10.1029/2023JD040389 |
| 2024 | Lin et al. 및 LLNL 공개 코드 | 상사 기반 저차 모델/실험 비교 | 코드 검토 후보, 형태 전이. https://doi.org/10.1016/j.xcrp.2024.102019 ; https://github.com/LLNL/DynamicSimCCS |
| 2024 | Foroughi et al. | 반응표면 및 ML 대리 계수 모형 | 미래 입력만 이용한 제약 보간으로 제한. https://www.nature.com/articles/s41598-024-70339-0 |
| 2025–26 | 건물 제어의 현장 검증 및 2026 TCM 부하 추종 | 에너지 제어의 실측 평가, 초기 상태와 기동 순서 | 시설 경계/동적 테스트 채택. 2025년 팹 전용 통합 실측은 not found. https://doi.org/10.20357/B77G80 ; https://doi.org/10.1016/j.ijggc.2026.104671 |

### 6.1 기존 공통 물리 엔진과 연결하는 최소 구현

아래 명칭은 새 인터페이스 설계 제안이고 기존 코드의 존재를 주장하는 것이 아니다. 기체-액체 화학 계수에 대해 Tsai/Balaban/Chin의 실험, 외부 팬 실행기에 대해서 Modelica Buildings의 문서가 근거다. https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf ; https://doi.org/10.2298/HEMIND230120014B ; https://doi.org/10.1007/s11356-021-16155-9 ; https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_Movers.html

| 모듈(제안) | 상태 소유권/입력 | 반환 계약 | 독립 시험 |
|---|---|---|---|
| LocalDemand | 도구별 recipe, 실제 발생량/포집 모형, 요구량 | mol/s, m³/s 요청 및 포집 부족 | 분기 유량·국소 농도 |
| GasNetwork/Fan | 시설 하나, 팬 속도/댐퍼/압력 controller 상태 | 실제 전달 q_j, ΔP_fan, W | 독립 팬 맵, 압력·유량·전력 |
| WetHydraulics | packing id, holdup, wetting, fouling | ΔP_bed, flooding/invalid | dry/wet/배수 및 침수 시험 |
| AbsorptionReaction | 종별 평형, 유효 Kca, 기액 체류/액상 용량 | species flux, C_out, reaction products | NTU 해석, 독립 흡수 시험 |
| LiquidUtility | 탱크·순환 펌프·보충/블로다운·약품 상태 | L/G, 사용량 및 전력, 초기/종료 상태 | 액체 계량·적정·물질수지 |
| Observation | 계측 위치, 시간창, 지연·상태·교정 | measured-equivalent, valid flag | 응답·영점·동기 시험 |
| Ledger/Policy | 시설 자산 ID별 한 번의 적산, q_d vs q | kWh, 물, 약품, 배출 kg, 부족 m³ | 저장/복원·이중계산 방지 |

네트워크와 스크러버의 결합에서는 같은 틱의 실제 가스유량과 차압을 맞출 때까지 수력 계산을 반복하고, 수렴한 유량으로만 오염물 이동 및 전력 적산을 확정한다. 반복 과정 중의 잠정 물질 이동을 여러 번 누적하지 않는다. 수렴 실패는 별도 flag로 남긴다. 기체 흐름은 물리적 네트워크 엔진에서, 전달·용량의 저차 모형은 공통 엔진의 독립 stateful adapter에서 처리할 수 있다. FMI 통합의 실제 성능이나 구현 검증은 수행하지 않았다(not found).

운전 영역 등록 키는 chemical_system, packing_geometry, gas_velocity, liquid_load, temperature, viscosity, surface_tension, chemistry_capacity, flood_margin, sensor_basis, run/config, time_resolution, validation_status 등으로 둔다. 독립 측정값·역산값·계산값·가정값·센서 불확도를 태그로 구별한다. $a_e/a_p$와 젖음 분율의 다른 의미도 유지한다. 물리식과 ML 보정은 각각 버전/hash를 갖는다.

### 6.2 우선순위와 채택 기준

1. 먼저 기존 NTU 모형을 유지하면서 facility fan/network와 scrubber Δp, liquid state, observation을 분리한다. source/units 검증과 저장복원 테스트.
2. D-A를 구조화 CO₂ 패킹 전용 정상상태 데이터로 등록하고, D-B의 독립 수력/전달 시험을 별도 프로파일로 평가한다. 숫자를 실제 팹 계수 DB에 넣지 않는다.
3. 현장 센서 맵, 팬 속도-유량-압력-전력 실측, 세정수 적정/약품 공급 및 초기 상태의 로그를 확보한다. 이 단계가 없으면 facility 에너지와 농도 예측의 실제 성능은 미결정.
4. H-ADJ-STATIC/ H-ADJ-DYN 판정 계약을 사전 고정하고 독립 run을 봉인한다. 동일 모델 구조의 파라미터 전이 여부를 검증한다.
5. 충분한 독립 데이터가 모이면 물리 계수 보간을 대리모형으로 검토한다. 그렇지 않으면 ML 없이도 작동하는 baseline을 유지한다.

근거 URL: https://doi.org/10.2298/HEMIND230120014B ; https://doi.org/10.1016/j.ijggc.2026.104671 ; https://www.nature.com/articles/s41598-024-70339-0 ; https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_Movers.html

## 7. 조사 한계 및 명시적인 판단

- 일반 웹 검색과 GitHub의 기존 문서 읽기만 수행했다. 기존 보고서가 인용한 EPA/Onda/반도체 HWS 원문을 반복 조사하는 대신 인접 분야 문헌을 우선했다.
- Tsai 2010 박사논문에서 B.8 행 및 Appendix D 불확도, §4 기기 배치를 실제 공개 PDF 텍스트로 확인했다. 페이지 스크린샷 요청은 cache miss였다. Balaban 2023, Santos 2024 및 IMO 2021 원문 PDF도 읽었지만 해당 스크린샷 도구 호출은 오류였다. 추출 본문/표를 사용했으므로 페이지 이미지와 재전사 확인 권장.
- Foroughi 2024와 Chin 2022 본문은 공개 HTML로 읽었다. Cao 2022, Choi 2022, Roh 2021은 공개 초록 위주, Lin 2024는 출판 초록·공개 코드 목록, Jessop 2026은 연구기관 공개 초록과 출판 색인으로 확인했다. 일부 ScienceDirect 전문이 403, LBL 문서 및 출판 페이지 직접 열기는 cache miss여서 해당 공개 색인/초록까지만 사용했다. 최신 2026 연구 중 전문 미확인 논문의 상세 수치, 저자/venue 정보가 확인되지 않은 경우 명시적으로 not found 처리했다.
- 완전한 반도체 산업의 동기화 원자료, 젖은 충전층 차압계 표준불확도, 시설 팬·펌프 동시 전기입력, 특정 팹의 안전 승인 범위 및 실제 허용오차 not found. 공개 raw CSV/전체 동적 입력 이력도 not found. Tsai 표의 정상 자료를 동적 validation으로 바꾸지 않았다.
- 적용 장치를 수용성 희석 가스의 충전탑으로 우선 선택했고 팬과 탱크 상태를 시설에 귀속했다. 셀 수, 가용량 상태 및 제어 방식은 설계 제안이며 사용자 확정값이 아니다. 실제 장치 시험/코드 실행/계수 적합/독립 검증은 하지 않았다.
- 결론의 전이 범위는 실험 방법·모델 구조·상태 소유권·판정 계약이다. 타 산업 수치/배출 기준/화학 처리 방식의 직접 전용은 보류한다.

## 8. 이 시각이 우리 C103에 바꾸는 것 → 출처(최종 권고표)

| ID | 우리 모델/연구 라이브러리에서 바꿀 것 | 근거 및 원문 위치 / URL |
|---|---|---|
| A01 | 제거율, 국소 포집·배기 서비스, 시설 배출을 별개 지표로 등록 | Choi et al. ECPLF 2022 초록: https://snu.elsevierpure.com/en/publications/evaluation-of-wet-scrubber-for-mitigation-of-ammonia-emission-fro/ ; G36 fan request: https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Controls_OBC_ASHRAE_G36_AHUs_MultiZone_VAV_SetPoints.html |
| A02 | 가스/액체 흐름 및 센서 경계를 명시하고 zero/span·시간 정합·응축 invalid를 기록 | IMO MEPC.340(77) §§5–7: https://www.imorules.com/GUID-BB5F34BA-EA50-4D43-A7FF-75652F604478.html ; Santos §3.1: https://doi.org/10.1029/2023JD040389 |
| A03 | 기존 NTU에 선택적 1D 구간·holdup 상태를 추가하고 무차원 유사성 점검 | Lin et al. 2024: https://doi.org/10.1016/j.xcrp.2024.102019 ; 코드 https://github.com/LLNL/DynamicSimCCS |
| A04 | 변환·흡수·액상 잔류 및 재방출을 종별 반응망으로 분리 | Chin et al. 2022 Methods/Results: https://doi.org/10.1007/s11356-021-16155-9 ; 후속 연구 2023: https://doi.org/10.1016/j.cej.2023.142299 |
| A05 | 물 공급량과 침수 여유를 별도 제한; dry/wet/HTU 시험 분리 | Balaban et al. 2023 Tables 2–3/Figs.2–5: https://doiserbia.nb.rs/ft.aspx?id=0367-598X2302099B |
| A06 | 구조화 CO₂ 충전탑의 실제 농도+차압 짝 표를 신규 benchmark 등록 | Tsai 2010 B.8–B.9/Appendix D: https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf |
| A07 | 유효면적, 젖음 분율, 총괄계수를 구별하고 원 측정 범위·불확도를 기록 | Tsai et al. 2011: https://doi.org/10.1002/aic.12345 ; Tsai 2010 Eq.4.13/App.D: https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf |
| A08 | 공용 팬의 실제 운전점/압력·전기 맵을 Modelica Movers로 검토; 이상 유량 강제와 분리 | LBL Movers: https://simulationresearch.lbl.gov/modelica/releases/v12.1.0/help/Buildings_Fluid_Movers.html ; https://simulationresearch.lbl.gov/modelica/releases/v11.1.1/help/Buildings_Fluid_Movers_Data.html |
| A09 | G36의 수요 피드백 구조만 전이하고 공정 안전 여유를 비용으로 상쇄하지 않음 | LBL G36: https://simulationresearch.lbl.gov/modelica/releases/v13.0.1/help/Buildings_Controls_OBC_ASHRAE_G36_AHUs_MultiZone_VAV_SetPoints.html ; 현장 사례 https://doi.org/10.20357/B77G80 |
| A10 | RSM/ML은 물리계수 보간으로 제한하고 출구 기반 특징과 그룹 분할 누출을 점검 | Foroughi et al. 2024 Table 4, Fig. 6, Tables 13–17: https://www.nature.com/articles/s41598-024-70339-0 |
| A11 | 초기 용량·기동 이력 및 부하 추종의 독립 동적 시험 H-ADJ-DYN을 추가 | Jessop et al. 2026: https://doi.org/10.1016/j.ijggc.2026.104671 ; https://www.rti.org/publication/dynamic-operation-with-non-aqueous-solvent-at-technology-centre-m |
| A12 | 정적 재생과 진짜 hold-out을 구별; 농도 ppm·차압 Pa·전력 W·kWh·회복시간 s의 허용오차를 사전에 고정 | Tsai Appendix D: https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf ; 기존 C103 계약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C103/webgpt.md |
| A13 | 반도체 시설 실제 동시 로그·차압계 불확도·전력 곡선이 없으면 정확도 PASS 보류 | Tsai 및 Balaban 데이터의 경계: https://sites.utexas.edu/rochelle/wp-content/uploads/sites/3310/2015/02/Mass_Transfer_Area_of_Structured_Packing.pdf ; https://doi.org/10.2298/HEMIND230120014B ; 습도 계측 실패 https://doi.org/10.1029/2023JD040389 |

