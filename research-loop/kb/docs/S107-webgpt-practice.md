---
id: S107-webgpt-practice
question_id: S107
domain: semiconductor-processes
source: webgpt-practice
title: 스퍼터 증착의 막 두께 분포와 전력 소모
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PVD 행의 공정 모델·실측 연결 한계
---
# S107 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 스퍼터 박막의 기판 내 두께 분포 — 현장 계측, 장비 조건, 검증 계약

조사일: 2026-11-29. 조사 범위: 반도체 및 박막 제조 장비 공급자, 산업 협회 발표, 공용 나노팹의 실제 공정 지침·시험 결과, 계측 표준의 공개 범위. Deep Research 미사용. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S107/webgpt.md (조회 blob 15e53676aab39c7cd19417bcceedef2552b26759, 489행)를 읽고, 이미 다룬 저압 각도 분포, Keller–Simmons, Monte Carlo 학술 논문 및 실험을 되풀이하기보다 새 산업·시설 자료에 집중했다. 기존 물리 모델과의 인터페이스를 설명하기 위해 필요한 최소한의 식만 다시 정의한다.

## 0. 결론: 물리 커널과 장비별 계측된 증착률을 분리한다

**[제안]** 최초 구현은 비반응성 Ar 금속 DC 마그네트론의 고정 장비·타깃·홀더를 대상으로 한다. 반경별 형상은 유한 면원의 시선(LOS)과 충돌/산란 기저로 생성하고, 절대 증착률은 별도의 QCM 교정 및 기준 기판의 실측값으로 부여한다. 실제 현장 레시피 이력으로 시간 적분한다. 기판의 2차원 비대칭이 확인되면 반경 평균 모델로 숨기지 않는다. 산업 장비 가이드가 제공하는 것은 주로 특정 거리·타깃 지름·전력에서의 증착률과 균일도이며, 타깃 마모와 자석 조정도 실무 변수이다. 근거: Kurt J. Lesker Company(KJLC) https://www.lesker.com/newweb/ped/rateuniformity.cfm ; J. Weichart, Unaxis, 49th SVC Technical Conference(2006) https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf .

**[통상]** 벤더는 거리·기판 회전·마스크·타깃 크기 등을 조정하고, 공용 장비 운영자는 장비별 표준 레시피와 시험편 증착률을 기록한다. 레시피의 동일한 전력만으로 다른 형상에 동일한 nm/s를 적용하지 않는다. 근거: https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes ; https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Cluster-based_multi-chamber_high_vacuum_sputtering_deposition_system ; https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf .

**[확립]** 계측 목적, 측정 위치와 분모, 계측 불확도 및 합부 판정 규칙은 서로 구별된다. SEMI MF1618은 웨이퍼 위 박막의 공간 균일도를 보고하기 위한 실무 표준이지, 임의 공정의 합격 한계를 정하는 표준이 아니다. ISO/IEC 17025에 대응하는 적합성 판단 지침은 측정 불확도와 판정 규칙을 고려하도록 한다. 근거: https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

**[조건부]** 균일도 ±5%라는 공급자 수치가 곧 모델의 허용오차 ±5%라는 뜻은 아니다. 공간 비균일도, 여러 웨이퍼 사이의 재현성, 계측기 오차, 모델 예측 오차의 분모 및 모집단이 다르다. 예를 들어 KJLC의 특정 플랫폼이 명시한 평가 방법은 (최대−최소)/(2×평균)과 측정 간격 및 에지 제외 조건에 결부된다. 근거: https://www.lesker.com/process-equipment-division/thin-film-systems/pro-line-pvd-200-deposition-platform.cfm .

**[not found]** 이번 시각의 공개 자료 중 단일 DC 금속 스퍼터 장비에서 타깃의 전체 형상과 침식, 실제 전력·압력·셔터 이력, 독립적인 각도 방출 및 산란 계수, 절대 두께의 전체 원시 좌표 배열 및 불확도를 모두 제공하는 완전한 데이터 세트. 확인한 Titan 사례에는 조건과 직경 방향 그래프가 있지만 노출 시간이 없고, DTU Si의 시간별 지도에는 거리·독립 산란 계수가 없다. 아래에서 활용 가능한 부분만 명시한다. 현재 판정: 모델 설계 후보 채택, 실제 예측 정확도 승인 보류.

### 0.1 가정, 근거 표기 및 범위

- [확립]: 정의·보존식·표준 공개 범위 또는 명시 조건에서의 실측.
- [통상]: 공급자 지침 또는 시설 운영 사례. 업계 전체의 대표성까지 입증하지 않는다.
- [조건부/논쟁]: 근사, 특정 장비에 종속된 수치, 방법 간 불일치 또는 일반화 제한.
- [제안]: 우리 엔진의 모델, 시험계획, 수치 기준. 자료가 입증한 산업 표준과 구별한다.
- [not found]: 이번에 확인한 자료에서 찾지 못했거나 원문 접근·측정 정의가 충분하지 않은 항목. 세상에 존재하지 않는다는 뜻은 아니다.

첫 구현의 관측량은 개방된 평면 위 새로 성장한 막 두께이다. 접착, 조성, 응력, 저항, 트렌치 step coverage, 기판 바이어스에 따른 재스퍼터링은 별도 모델을 검증해야 한다. RF-Si와 이온빔 스퍼터(IBSD), 반응성 산화막 사례는 실무 방법을 보이는 비교군이지 DC 금속 파라미터의 공급원이 아니다. 공정 시간은 초로 독립 관리하며 공장 물류 틱과 같은 값이라고 가정하지 않는다. 프로젝트 공통 엔진의 상태 저장/재개, 좌표 및 단위, 검증 책임을 유지한다. 이 문장은 구현 범위에 관한 제안이다.

## 1. (a) 공정 경계와 현장 입력 기록

### 1.1 경계 및 실제 로그

[제안] 펌프·가스 조절기·전원과 기판의 경계 입력을 받아, 플라스마를 새로 직접 푸는 대신 타깃 방출/수송 및 기판의 순성장 두께를 상태로 관리한다. 사전 스퍼터 동안 셔터가 닫혀 있다면 기판 성장은 0으로 두되 타깃 수명은 진행시킨다. 장비 레시피, 모듈, 제품 식별자, 단계별 시작/종료 및 이벤트 기록을 묶는 방법은 SEMI E157의 공개 범위와 부합한다(특정 필드를 E157이 모두 강제한다는 의미는 아님). https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking .

| 입력/상태 | 단위 및 실제 계측·기록 권고 | 현장 근거 |
|---|---|---|
| d, L | m; d는 평행한 실제 타깃 노출면과 기판 성장면 간 수직 거리, L은 각 타깃 면원에서 기판점까지의 거리. 경사/오프셋이면 CAD 좌표·법선·자세로 관리. 장비 stage-height 표시를 d로 단정하지 않고 기준면 및 교정 기록을 별도 보존 | KJLC throw 조정 https://www.lesker.com/newweb/ped/rateuniformity.cfm ; UCSB height/tilt 레시피 https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes |
| D_t, D_w, e(s) | m; 실제 타깃/기판 지름, 위치별 타깃 침식 깊이. 타깃 도면과 교체 시점 및 마모 측정·자석 위치 기록 | Unaxis 300 mm 타깃 수명 사례 https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf |
| p_base, p(t), Q_g(t) | Pa 절대압, 공정 Ar 압력과 베이스 압력 분리; 가스 종류 및 MFC 유량(sccm, 기준 조건 포함), 스로틀/펌프 상태, 센서 위치/범위/제로/교정 ID. p(t)는 공정 readback 사용, setpoint와 구별 | MKS https://www.mks.com/docs/ur/barainfo3.aspx ; 실제 압력 레시피 https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes |
| P_set, P_read, V, I | W,V,A; DC 타깃별로 실제 전원 전압·전류·전력과 ramp·arc interruption; RF는 forward/reflected 및 바이어스, 펄스는 모드·파형/평균 구별 | DTU RF/DC 실제 레시피 https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Lesker ; https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes |
| g(t), t_dep | 0/1, s; 기판에 실제 노출된 시간, 셔터 이벤트·기판 이동·전원 ramp 및 pre-sputter를 분리 | UMN 실제 단계 및 ramp https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf ; INFICON SQM-160 shutter/endpoint https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 |
| ω, pose, mask | rad/s, m·rad, 형상; 홀더 회전과 이동 궤적, 마스크/aperture 및 방향, 목표 위치별 노출 | UMN 회전/개구 시험 https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf ; Titan 고정 기판 https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf |
| A_life, shield_state | kWh, 교체·세정 시점, 타깃 ID, 누적 전력량과 실제 침식, 마스크 및 챔버 세정 상태. 단순 wafer count 대신 장비 수명 상태 기록 권고 | Unaxis 마모 실측 https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf |
| h_0(x,y), h_end(x,y) | nm; 초기막과 종료막의 동일 좌표 또는 마스킹한 단차. 도구 종류, 모델, 교정, 불확도, 측정점과 제외 구역 기록 | SEMI MF1618 https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; ISO 4518 https://www.iso.org/standard/78375.html |

공정 이력의 제안 정의:

$$
P_{\mathrm{DC}}(t)=|V(t)I(t)|,\qquad
t_{\mathrm{dep}}=\int g(t)\,dt,\qquad
A_{\mathrm{life}}^{k+1}=A_{\mathrm{life}}^k+\frac{P_k\Delta t_k}{3.6\times10^6}.
$$

P [W], V [V], I [A], t [s], A_life [kWh]이다. DC 계산값은 타깃 전원 readback과 대조하고, RF의 전원 forward−reflected 차이를 플라스마 실제 흡수 전력으로 동일시하지 않는다. 셔터 차단 중 전력량도 A_life에 들어갈 수 있지만 기판 노출 시간과 다르다. kWh 식은 단위 변환으로, Unaxis가 사용한 누적 타깃 전력량의 엔진 표현이다. https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf .

### 1.2 압력과 전력의 계측 실제 수치

[통상] MKS의 Baratron 설명은 capacitance manometer의 다이어프램 변형으로 압력을 측정하며 기체종에 대한 감도가 원리상 독립적인 계기를 설명한다. 예시 Type 622A의 사양은 reading의 0.25% 수준이고, 0–10 V 출력과 전형적인 측정/제어 범위를 구분한다. 장비 종류에 따라 사양은 달라진다. 센서 사양을 실제 챔버 국소 압력 불확도로 대입하지 않는다. 특히 영점 및 온도, 센서 위치, 계기 범위, 교정과 공정 중 응답의 영향은 설치 시 확인해야 한다. 근거: MKS, Baratron Basics(연도 not found, 벤더 기술문서) https://www.mks.com/docs/ur/barainfo3.aspx .

단위 변환: 1 Torr ≈ 133.322 Pa, 1 mTorr ≈ 0.133322 Pa. 따라서 아래 레시피의 3/5/7.2/10/15/20 mTorr는 각각 약 0.400/0.667/0.960/1.333/2.000/2.666 Pa이다. 변환은 SI 단위 계산이며, 이 수치들을 하나의 장비 공통 운전범위로 해석하지 않는다.

[통상] UCSB Nanofab의 안내는 타깃 점화 조건과 실제 증착압을 구분하며 특정 레시피에서 10 또는 30 mTorr로 점화한 뒤 3 mTorr 공정압으로 변경하는 절차를 제시한다. 중요 공정은 증착률을 직접 다시 확인하도록 안내한다. https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes . 따라서 3 mTorr를 점화부터 종료까지 항상 유지한 것으로 기록하는 것은 부적절하다. 실제 도달 시계열이 없는 레시피는 명목 구간 상수로만 재구성하고 결측 표시한다.

### 1.3 두께를 무엇으로 측정하는가 — 표준의 역할

아래는 발행기관의 공개 scope 기준이다. 유료 전문 조항, 장비 상세 허용오차는 직접 확인하지 못한 경우 not found로 두었다. 발행기관 페이지에 표시된 판본을 기록했으며, 계약 적용 전 실제 표준 전문과 개정 상태를 재확인한다.

| 표준/지침(발행기관·판본) | 적용 가능 범위 | 적용하면 안 되는 해석 | URL |
|---|---|---|---|
| SEMI MF1618-1110(Reapproved 0322), Practice for Determination of Uniformity of Thin Films on Silicon Wafers | 좌표 패턴, 공간 균일도 및 보고 방식 | 웨이퍼 내 균일도의 합격 숫자, 로트 간 재현성, 특정 스퍼터 물리식을 지정하지 않음. 세부 패턴/공식 전문 not found | https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers |
| ASTM F1618-96(과거 문서) | 위 계열 방법의 역사적 공개 범위 확인 | 현행 ASTM 표준으로 인용하지 않음 | https://store.astm.org/f1618-96.html |
| SEMI MF1529-0923 | dual-configuration 인라인 4점 탐침에 의한 면저항 균일도 평가; 가장자리에서 세 탐침 간격 이내 구역은 제외되는 방법 범위 | 박막 두께 직접 측정과 동일시 금지, 비저항이 공간에서 변하면 두께 역산은 모호 | https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure |
| ISO 4518:2021, Metallic coatings — Measurement of coating thickness — Profilometric method | 마스킹/단차 프로파일의 금속 코팅 두께, 공개 범위 0.01–1000 µm(10–1,000,000 nm); 10 nm 미만은 기판·막의 평탄도와 거칠기 영향에 주의 | 모든 두께·막 재질에서 위 범위 전체가 동일 불확도라는 뜻이 아님 | https://www.iso.org/standard/78375.html |
| ISO 3497:2000 / ASTM B568-98(2021) | X-ray spectrometric coating thickness; 질량/면적 기반, 밀도를 알면 길이 단위 환산. ASTM 공개 범위 약 0.01–75 µm(재료/기판에 따라 달라짐) | 모든 금속·두께에서 가능하다고 가정하지 말 것; 밀도·교정표준 없이 질량/면적을 nm로 간주 금지 | https://www.iso.org/standard/20319.html ; https://store.astm.org/b0568-98r21.html |
| SEMI E157-1125, Specification for Module Process Tracking | 모듈 공정 단계와 trace/event/context 연결 | 이 표준이 스퍼터의 수송물리 또는 모든 입력 센서 항목을 규정하는 것은 아님 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| JCGM 106:2012 | 불확도가 있는 측정량의 적합성 판단, guard band와 오판 위험 | 합격 공차를 모든 공정에 공통 제공하지 않음 | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 |
| ILAC G8:09/2019 | ISO/IEC 17025의 decision rule 및 conformity statement 관련 적용 지침 | 본 시뮬레이터 자체의 인증 획득을 의미하지 않음 | https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |

[not found] 조사 범위에서 ISO/IEC/SEMI/VDI/VDA/SAE 등이 모든 마그네트론의 반경별 두께를 하나의 LOS·산란 방정식과 물리 계수 범위로 강제하는 공개 표준. 확인한 표준은 주로 계측과 정보 전달, 적합성 평가를 다룬다. 표준 번호의 존재 자체로 물리 모델 검증을 주장하지 않는다.

[확립/조건부] 막이 균일한 비저항을 가진다고 볼 수 있을 때 면저항 R_s [Ω/□], 전기 비저항 ρ_e [Ω m], 두께 h [m]의 정의 관계는 다음과 같다.

$$
R_s(x,y)=\rho_e(x,y)/h(x,y),\qquad
\frac{h(r)}{h(r_0)}=\frac{R_s(r_0)}{R_s(r)}
\quad\text{only if }\rho_e(r)=\rho_e(r_0).
$$

4점 탐침 지도를 두께 지도로 사용하는 실무 사례: Titan, Unaxis. https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf ; https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf ; 방법의 공개 범위 https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure . 비저항 조건이 확인되지 않은 경우 관측량을 R_s 또는 1/R_s의 정규화 값으로 분리한다. Si의 spectroscopic ellipsometry 사례는 별도 광학 모델을 사용하는 DTU 자료를 참고한다: https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker .

## 2. (b) 축약 지배식 — 벤더식의 적용 한계 및 권고 모델

### 2.1 실제 장비에서의 단순 거리법칙과 한계

[통상/조건부] KJLC의 Magnetron Performance Optimization Guide(회사 기술문서, 발행년 not found)는 흔한 throw를 약 3–4 inch로 설명하며 4 inch 기준 1 inch 가까워질 때 약 35% 증가, 1 inch 멀어질 때 약 25% 감소하는 대략적인 rate 변화 예를 제공한다. 같은 문서에서 거리 증가와 gas scattering, 타깃 크기/전력 밀도, 기판 위치 및 confocal 방식의 영향도 설명한다. 이 수치는 특정 시스템을 설계하기 위한 경험적 지침이지 보편적인 역제곱 법칙의 검증 계수도, 절대 rate도 아니다. https://www.lesker.com/newweb/ped/rateuniformity.cfm .

[통상/조건부] KJLC sputtering technical notes는 원형 타깃에서 throw를 타깃 지름보다 충분히 길게 할 경우 원형 침식 영역의 비균일도가 완화되는 기하 효과를 설명한다. 생산용 선형 소스 및 이동 기판은 다른 형상이다. https://www.lesker.com/newweb/deposition_sources/technotes_sputtering.cfm?init=skip&section=tech .

이로부터 우리 모델의 거리는 단순 1/d² 보간에 그쳐서는 안 된다는 설계 결론을 낸다. 산업 발표에서도 자석/침식과 수송 최적화, 시제품 확인이 함께 사용된다: Weichart(2006) https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf .

### 2.2 직접 수송과 가스 산란의 형상 기저

[제안: 기존 일반 조사의 면원 물리를 실무 rate 모형에 연결하는 최소 재정의] 타깃 분할면 i, 웨이퍼 측정 또는 계산 셀 j의 위치를 s_i,x_j [m], 상대 거리 L_ij=||x_j−s_i|| [m], 타깃 방출 법선과 광선이 이루는 각 θ_ij, 기판을 향해 입사하는 각 α_ij [rad], 가시성 V_ij∈{0,1}, 면원 방출 분율 q_i≥0, Σ_i q_i=1로 둔다. 타깃 원형 침식 링의 측정 또는 마모 지도를 q_i의 입력으로 사용한다. 방출 각도 기저의 한 선택은

$$
f_n(\theta)=\frac{n+1}{2\pi}\max(0,\cos\theta)^n,\qquad n\ge0
$$

이며 f_n [sr⁻¹]은 방출 반구에서 적분하면 1이 되는 분포, n은 무차원이다. n=0의 경우 반구 밖에는 0으로 따로 정의한다. n=1은 초기 참조 가정이지 특정 장비의 교정값이 아니다.

$$
K^0_{ij}=V_{ij}\, f_n(\theta_{ij})\frac{\max(0,\cos\alpha_{ij})}{L_{ij}^2}.
$$

K^0 [m⁻²]는 단위 기판 면적당 방출 도달 분율로, 각도와 투영 면적을 모두 포함한다. 참고: 기존 조사에서 이미 사용한 S. Swann(1988), Vacuum 38, 791–794, 유한 면원의 기하 계산 https://doi.org/10.1016/0042-207X(88)90465-4 . 이번에 추가로 확인한 산업적 적용 근거 Weichart(2006) https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf 와 KJLC 기술 노트 https://www.lesker.com/newweb/deposition_sources/technotes_sputtering.cfm?init=skip&section=tech . 산업 자료가 위 n의 보편 수치를 제공하는 것은 아니다.

평행면 중심 점원이라는 특수 극한에서만 d가 고정일 때

$$
\frac{h(r)}{h(0)}=\left[1+(r/d)^2\right]^{-(n+3)/2}.
$$

이는 앞의 K^0에서 직접 도출한 비율이다. 유한 링·기판 이동·마스크에는 전체 면원을 합산하며, 중심에서만 r=0이고 1/d² 관계에 대응한다.

가스 충돌과 직접 성분의 설계식:

$$
n_g=\frac{p}{k_BT_g},\quad
\chi_{ij}=\int_0^{L_{ij}}n_g(l)\sigma_{\mathrm{eff}}(l)\,dl,\quad
B_{ij}=e^{-\chi_{ij}},\quad
D^*_j=\sum_iq_i K^0_{ij}B_{ij}.
$$

n_g [m⁻³]는 기체 수밀도, k_B [J/K]는 Boltzmann 상수, p [Pa]는 공정 절대압, T_g [K]는 기체온도(기판 온도와 다름), σ_eff [m²]는 정의가 명시된 수송 단면적, l [m]는 광선 경로 좌표, χ와 B는 무차원, D* [m⁻²]는 직접 도달 분포이다. 공간 균일 p,T_g,σ_eff이면 λ=k_BT_g/(pσ_eff) [m], χ=L/λ. 실제 무충돌 확률이라면 σ_total을 사용해야 하고, 운동량 전달 또는 방향성 상실 유효 단면적이라면 B의 의미가 달라진다. 이 식은 기존 일반 조사에서 정의한 감쇠와 호환되는 설계식이다. 산업 자료에서 gas scattering이 거리/균일도에 영향을 주는 설명 https://www.lesker.com/newweb/ped/rateuniformity.cfm ; SEMATECH/AGC/Veeco 등의 IBSD 비교 연구 Kearney 등(2010) https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf . 학술 측의 일반 조사와의 연결 근거 https://doi.org/10.3390/ma15217770 (기존 조사 출처, 식의 근거로만 제한 재사용).

[조건부] 직접 빔의 감쇠는 기판에서 사라진 증착 질량과 같지 않다. 충돌 후 기판에 도달할 수 있기 때문이다. 산란 커널이 없으면 절대 질량 수송이 닫히지 않는다. 산업 발표에서 장비별 Monte Carlo/기판 형상 최적화가 수행된 이유와도 일치한다. https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf ; https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf . 위 식만으로 특정 장비의 산란량을 독립 예측했다고 하지 않는다.

### 2.3 현장형 2단계 모델: 절대 rate × 정규화 지도

[제안] 실무에서 측정 가능한 독립적인 전체 평균 성장률 R_ref [nm/s]와 공간 형상 F를 분리한다. 셀 면적 A_j [m²], 고정된 기판 유효 영역 A=Σ_j A_j, 면적 가중치 w_j=A_j/A. 동일 반경 띠에서는 A_j=π(r_out²−r_in²). 관측점 평균과 면적 평균은 구분하며, edge exclusion을 동일 영역에 적용한다.

$$
D_j=\frac{D^*_j}{\sum_l w_lD^*_l},\qquad
S_j=\frac{S^*_j}{\sum_l w_lS^*_l},\qquad
F_j=(1-\eta)D_j+\eta S_j,\quad 0\le\eta\le1.
$$

D, S, F 무차원이며 Σ_j w_j F_j=1. S*_j≥0은 산란 수송의 공간 기저(단순 균일, 또는 독립 측정/오프라인 수송 계산으로 만든 표). η는 해당 기판 영역에 최종 도달하고 성장에 기여하는 두 기저 중 산란 기여 비율이지 단순히 1−exp(−χ)가 아니다. 이 정규화 모형은 전체 방출량의 질량 보존을 증명하는 수송 모델이 아니라, 독립적인 전체 rate가 있는 조건에서 공간 분포를 만드는 모형이다. 전체 방출/벽 손실을 요구하면 일반 조사에서 정의한 보존형 커널을 사용한다.

$$
R_{\rm ref}(P,p,d,a,\ldots)=R_0
\left(\frac{P}{P_0}\right)^b
C_p(p)\,C_d(d)\,C_{\rm age}(a)
$$

R_0 [nm/s]은 기준 조건의 실측 평균 성장률, P/P_0는 전력비, b는 무차원 경험 지수, C는 기준점에서 1인 무차원 보정 함수, a [kWh]는 타깃 수명 상태. 분리곱은 1차 제안이다. 압력·거리 상호작용 또는 전력·마모에 따른 형상 변화가 확인되면 조합별 표 또는 검증된 회귀로 바꾼다. 이미 실측된 R_ref에 전체 가스 감쇠율을 중복해서 곱하지 않는다. 보정 범위 밖에서 외삽하면 out-of-domain이다. 실무 증착률이 전력뿐 아니라 형상·압력에 의존하는 직접 시설 근거 https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes ; https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf ; 수명 의존 https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf .

$$
h_j^{k+1}=h_j^k+g_k\Delta t_k R_{\rm ref,k}F_{j,k}.
$$

h [nm], Δt [s], g는 셔터 노출 0/1(또는 적분한 유효 duty). 압력/전력/셔터/회전 등이 변하는 내부 이벤트에서 구간 분할한다. 위치별 면원 가시성을 계산한 후 실제 회전 이력에 대해 평균한다. 모델의 초기 상태 h^0는 해당 막의 초기 두께이며, 기존 기판 산화막 두께를 새 금속 증착량과 합치지 않는다. 위 식은 본 보고서의 구현 제안이며 벤더의 공식이나 이미 검증된 결합 모델이 아니다.

## 3. (c) 실무에서 얻을 수 있는 계수, 범위, 보정 조건

### 3.1 QCM: 장비 벤더가 제공하는 독립 두께 교정 방법

INFICON, SQM-160 Operating Manual, 문서 074-511-P1-G(판본 식별; 발행연도 not found), §4.4.2–4.4.3, §10 및 material table. https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 .

[확립/통상] QCM은 센서 위에 축적되는 질량의 영향으로 공진 주파수가 달라지는 계측이다. 막 두께 환산에는 막 밀도와 acoustic impedance 보정(Z-ratio), 센서와 기판의 위치 차이에 따른 tooling factor가 들어간다. QCM이 측정하는 위치는 웨이퍼 전체가 아니다. 이 매뉴얼은 증착률 제어, 두께 종료점 및 셔터 제어를 지원한다. 위 매뉴얼의 교정 절차를 따른 독립 witness wafer를 별도로 운영한다.

| 항목 | 장비 입력 또는 사양 | 해석 |
|---|---|---|
| Density 입력 | 0.50–99.99 g/cm³ | 허용 입력값, 실제 금속막 물성 범위가 아님 |
| Tooling factor | 10–399% | 센서 위치·기판 위치 차이 및 교정에 따라 결정 |
| Z-ratio | 0.10–10.00 | 수정 acoustic impedance 비 입력 가능 범위 |
| 표본 시간 | 0.10–2.00 s | 계측기 설정 범위, 공장 틱이나 적분 시간상수 아님 |
| Rate 표시 분해능 | 0.01 또는 0.1 Å/s | 표시 설정에 따른 분해능, 계측 불확도 아님 |

표 전체 출처: https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 . 실제 사용 센서, 장비 firmware, 설정은 설치 시 확인.

매뉴얼 material table의 선택 사례:

| 재료 | 참고 밀도 g/cm³ | Z-ratio |
|---|---:|---:|
| Al | 2.700 | 1.080 |
| Cu | 8.930 | 0.437 |
| Ti | 4.500 | 0.628 |
| Ta | 16.600 | 0.262 |

출처: INFICON 같은 매뉴얼의 material table, https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 . 이는 라이브러리의 초기 참고 입력이며 동일 PVD 막의 실측 밀도·Z-ratio 불확도가 아니다. 벌크와 성장막 밀도의 차이는 별도 교정한다.

단위 면적당 부착 질량 m'' [kg/m²], 성장막 밀도 ρ_f [kg/m³]이면

$$
h[\mathrm{nm}]=10^9m''/\rho_f.
$$

Z-ratio의 acoustic impedance 정의(매뉴얼의 물성 관계):

$$
Z=\sqrt{\frac{\rho_q\mu_q}{\rho_f\mu_f}},
$$

ρ_q,ρ_f [kg/m³]는 수정과 막의 밀도, μ_q,μ_f [Pa]는 전단탄성률, Z 무차원. 출처: INFICON 매뉴얼 https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 .

현장 교정의 핵심은 다음 두 실험을 혼동하지 않는 것이다.

1. 밀도 교정: 센서에 가까운 witness와 독립 단차 측정. 매뉴얼의 예는 밀도 초기값 D_i, Z=1, tooling=100%에서 비교 가능한 두께(1,000–5,000 Å, 즉 100–500 nm)의 증착을 이용한다. 초기 센서 표시 두께 T_x와 witness 실측 T_m으로 D_new=D_i T_x/T_m. 이 값은 선택 조건에서의 유효 보정값일 수 있다.
2. 위치 보정: 독립적으로 보정한 밀도를 고정하고 실제 기판과 센서의 차이를 측정하여 TF_new=TF_i T_m/T_x. TF [%]가 이미 계측기 출력에 적용되어 있으면 엔진에서 다시 곱하지 않는다. 매뉴얼은 반복 증착(최소 3회)을 통한 tooling 확인을 안내한다. 해당 절의 증발 증착 예를 스퍼터에 적용할 때에는 별도 재현성 확인이 필요하다.
3. 평균 rate: 웨이퍼 면적 평균을 목표로 할 경우 별도 기준 wafer 지도와 QCM readback의 비를 정의하여 R_ref를 만든다. 센서 단일 위치의 rate를 그대로 전체 평균으로 가정하지 않는다.

위 1–2의 절차 및 수식 출처: https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 ; 3은 우리 엔진 제안. 실제 교정 결과의 표준불확도, 타깃별 tooling 수치, 막별 실측 Z-ratio: not found. 사용자가 해당 장비에서 새로 측정하여 provenance와 함께 보관한다.

### 3.2 장비별 레시피와 유효 rate 계수

#### 3.2.1 DTU Nanolab: cluster 장비의 실제 시설 기준

DTU Nanolab, LabAdviser, Cluster-based multi-chamber high vacuum sputtering deposition system(시설 운영 문서, 단일 발행연도 not found). https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Cluster-based_multi-chamber_high_vacuum_sputtering_deposition_system .

공개 표의 6-inch 기판, 3 mTorr(약 0.400 Pa) 선택 사례:

| 타깃/모드 | 전력 W | 증착률 nm/min | 보고 uniformity % | R/P (nm/min/W, 계산) |
|---|---:|---:|---:|---:|
| Ni DC | 500 | 23.3 | 2.5 | 0.0466 |
| Cu DC | 500 | 52.2 | 2.2 | 0.1044 |
| Al DC | 200 | 7.9 | 3.2 | 0.0395 |
| SiO₂ RF(서로 다른 source 사례) | 140 | 2.3 / 2.6 | 0.5 / 3 | 0.0164 / 0.0186 |

출처: 위 DTU 공개 표. 마지막 열은 해당 관측점의 증착률/명목 전력으로 계산한 결과이지 물리적인 atom/J 방출 수율 또는 다른 전력에서 검증된 기울기가 아니다. 표의 uniformity 공식, 완전한 타깃-기판 거리 및 위치별 원시점·실제 계측 불확도: not found. 동종 재료라 해도 다른 source를 하나의 계수로 합치지 않는다.

DTU의 별도 구형 Lesker 장비 문서에서는 3–10 mTorr 운전 안내와 재료별 전원 ramp/상한을 제공한다. 2013-06-03 표의 Al/Cu 314 W·20 W/s, Ni 188 W·10 W/s, Ge 126 W·0.5 W/s는 해당 시설의 당시 장비별 한도이다. cluster 표의 500 W와 모순되는 것이 아니라 다른 장비다. 동일 문서의 cathode 500 V 기준 상대 rate 표(Al=1, Cu=1.42, Ti=0.53, W=0.57, Ag=2.88, Mo=0.66)는 추정용이며 독립 절대 증착률 측정값은 아니다. 출처: https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Lesker .

#### 3.2.2 UCSB Nanofab: 같은 재료/압력/전력, 다른 홀더 설정

UCSB Nanofab, Sputtering Recipes(시설 운영 wiki, 개별 행 연도 not found). https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes .

AJA ATC2000-F Sputter 3의 Ni 예: 150 W, Ar 25 sccm, 5 mTorr에서 height-tilt 설정 44-4의 rate 5.23 nm/min, 25-9의 rate 1.82 nm/min. 두 명목 설정의 rate 비는 약 2.87(직접 계산)이다. 물리적인 실제 d와 각도의 정확한 좌표 변환 및 교정 불확도는 not found. 즉 stage height 숫자를 실제 throw로 치환하거나 이 차이를 압력 감쇠만으로 설명할 수 없다.

Ning Cao, UCSB Nanofab, Ni and Ta Films using Sputter-3(시설 시험 보고서, 연도 not found), p.1 Table 1–2 및 후속 단면 SEM 이미지. https://wiki.nanotech.ucsb.edu/wiki/images/b/b6/24-Ni_and_Ta_Films_using_Sputter-3.pdf .

| 사례 | 명목 조건 | 1800 s 실측 두께 |
|---|---|---:|
| Ni | 5 mTorr, 25 sccm, 150 W, 44-4 | 157.0 nm |
| Ni | 위와 동일한 홀더 설정, 75 W | 75.1 nm |
| Ni | 150 W, 25-9 | 54.6 nm |
| Ta | 같은 보고서의 150 W 사례 | 284.0 nm |
| Ta | 같은 보고서의 75 W 사례 | 151.0 nm |

출처: 같은 보고서 표(Å에서 nm로 0.1배 환산). Ta 표 머리글의 Ni 표기가 남아 있는 점에 유의하고 섹션 제목에 따라 Ta로 분류했다. 샘플은 절단 단면 SEM을 이용한 국소 계측이며 웨이퍼 반경 전체 원시지도 또는 측정 불확도는 not found.

[계산/조건부] 일정 시간, 동일 형상·압력에서 h∝P^b라는 2점 근사를 하면

$$
b_{\rm pair}=\frac{\ln(h_2/h_1)}{\ln(P_2/P_1)}.
$$

Ni의 경우 ln(157/75.1)/ln2≈1.064, Ta의 경우 ln(284/151)/ln2≈0.911. 2점으로 구한 경험 지수이며 실제 입사 이온 수율, 독립 측정된 미시 계수, 신뢰구간을 제공하지 않는다. 다른 거리로의 전이도 검증되지 않았다. 동일 보고서에서 75 W만 기준으로 선형 b=1을 가정하면 Ni 150 W의 예측은 150.2 nm, 관측과 차이는 −6.8 nm이다(계산). 이미 양쪽 데이터를 확인했으므로 이는 회고적 산술 검사이지 맹검 실험이 아니다.

#### 3.2.3 University of Minnesota: 생산형 이동 소스의 개구·압력·전력

Lage Matzke(2009-03-02), DC Sputter Testing, University of Minnesota Nano Fabrication Center, 공정 장비 시험 자료, p.3 결과 표. https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf .

공정 조건: Perkin Elmer 장비, Al, 6-inch Si, 회전/이동 기판, 약 3 rpm; Ar 표에는 5.1 sccm(본문에는 약 5.2), ramp 2.5 kW/min, pre-sputter 2분. KLA-Tencor P16 profilometer, 직경 위 마스크 간격 1 cm. H/L 높이 설정 차이 약 1 inch, 절대 throw not found. 총 sputtering time 6.8 min 표기; 실제 셔터 이력은 not found이므로 전체 시간을 노출 시간이라고 강제하지 않는다. 이 조건 및 아래 모든 원 수치는 p.3 표와 본문 출처이다.

| Run | p mTorr | P kW | 높이 | 개구 | rate Å/min | (max−min)/(max+min) % | σ Å | σ/평균 % |
|---|---:|---:|---|---|---:|---:|---:|---:|
| 1 | 7.2 | 5 | H | 없음 | 904.7 | 31.5 | 1050 | 17.1 |
| 2 | 7.2 | 5 | L | 없음 | 876.7 | 30.8 | 1005 | 16.9 |
| 3 | 10 | 5 | H | 없음 | 883.7 | 29.6 | 1025 | 17.1 |
| 4 | 15 | 5 | L | 없음 | 668.9 | 31.6 | 798 | 17.6 |
| 5 | 7.2 | 2.5 | H | 없음 | 414.9 | 28.2 | 432 | 15.3 |
| 6 | 7.2 | 5 | H | 1 | 436.9 | 17.6 | 346 | 11.6 |
| 7 | 7.2 | 5 | H | 2 | 526.3 | 13.9 | 235 | 6.6 |

출처: https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf . p.3의 표를 화면으로도 확인했다. 측정점별 절대 nm 배열 및 반복/교정 불확도는 not found. σ는 위치별 산포이지 계측기의 표준불확도라는 의미가 아니다.

[계산] 1→3의 rate 비 883.7/904.7≈0.977, 압력만 변경한 두 조건에서 약 2.3% 감소. 1→5의 2점 전력 지수 ln(904.7/414.9)/ln2≈1.125. 1→7의 rate 비 0.582로 약 41.8%의 rate 감소가 발생한 동시에 표의 비균일도는 31.5→13.9%로 개선되었다. 이 값들은 위 표에 대한 계산이며 마스크 도입을 무조건 권장하는 것이 아니다. 원 보고서에는 특정 측정점(0,1,2 cm) 제외 후 3.3%의 별도 결과도 나오는데, 제외하지 않은 결과와 같은 지표로 합치면 안 된다. 제외 기준은 사전에 고정해야 한다.

[실무 의미] 모델 최적화는 uniformity와 throughput 두 관측량을 동시에 기록한다. 개구의 가시성 변화가 rate 감소를 만들 때 이를 임의의 압력 계수로 흡수하지 않는다.

### 3.3 공급자 운전 범위와 예측 유효 범위는 다르다

| 공급자/조건 | 공개 수치 | 판정 |
|---|---|---|
| KJLC confocal 지침, 3-inch magnetrons, 약 30° 경사와 4-inch throw의 예 | 4-inch 기판 ±1–2%, 6-inch ±3–5%, 8-inch ±7%의 예시 uniformity | 여러 배치에 공통 보증된 불확도가 아니며 원시 지도·상세 조건 not found. https://www.lesker.com/newweb/ped/rateuniformity.cfm |
| KJLC PRO Line PVD200 | 선택 source/wafer 조합에서 기대 균일도 ≤±5%; 2/3-inch source는 ≤150 mm wafer, 4-inch source는 ≤200 mm; 명시된 시험 범위 압력 <20 mTorr, Al/Ni DC ≥1500 Å, SiO₂ RF ≥500 Å | 특정 플랫폼의 구성·측정 조건이 있는 기대 사양이지 공통 모델 정확도 아님. https://www.lesker.com/process-equipment-division/thin-film-systems/pro-line-pvd-200-deposition-platform.cfm |
| PVD Products Titan 3-inch 모델 | 명시 장비 등급 DC 2000 W, RF 750 W, 0.5 mTorr–1 Torr, 200–1000 V, max 5 A; 아래 비교 지도는 DC 1000 W 및 5 mTorr | 장비 사양의 양끝에서 두께 모델이 검증되었다는 뜻이 아님. https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf |
| KJLC 진단 가이드의 bonded target | 20 W/in²(약 3 W/cm²) 권고 상한 | 특정 bonding/장비 조건. 다른 냉각/비접합 타깃에 보편화 금지. https://mobile.lesker.com/process-equipment-division/service-and-support/sputter-process-diagnostics-form.cfm |

전력밀도 [W/cm²]를 비교할 경우 분모를 전체 타깃 노출 면적 A_t인지 실제 침식 링 면적 A_erosion인지 명시한다. 3-inch(7.62 cm) 원형 타깃의 전체 면적 기준 1000/(π×3.81²)≈21.9 W/cm²(직접 계산)이다. Titan과 bonded-target 지침의 조건 차이로 인해 이를 일반 안전 상한으로 채택하지 않는다.

### 3.4 독립 물리 계수 확보 수준과 실패 영역

| 항목 | 이번 시각에서 확보한 근거 | 채택 판정 |
|---|---|---|
| R_0, 국소 R/P | DTU, UCSB, UMN의 장비별 측정/시설 rate | 특정 장비·재료·형상·모드에 한정하여 사용. 전체 범위 통합 금지. https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes ; https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf ; https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Cluster-based_multi-chamber_high_vacuum_sputtering_deposition_system |
| b, C_p | UMN 2점 계산 b≈1.125, UCSB Ni/Ta 예 위 참조 | 경험적 식별, 미시 물리계수의 독립 측정 아님. 온도·방전·기하 등 통제 범위만 사용 |
| ρ_f, Z, TF | INFICON 재료 표와 교정 절차 | 참고 물성/장비별 교정 구분; 독립 실측값과 불확도 not found. https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 |
| q_i, 침식 | Unaxis 새/사용 타깃 침식 profile, 타깃 수명에 따른 자석 조정 | 해당 장비 Fig.4/5 사용 가능; 재사용 가능한 모든 면원 q_i 원 배열·오차 not found. https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf |
| n, σ_total(E), σ_eff, η, S_j | SEMATECH 산업 연구의 독립 방출 분포 측정 및 산란을 포함한 수송 계산 절차 | 해당 스퍼터 모델을 직접 교정할 수 있는 수치 배열 및 불확도, 일반 금속 DC용 계수 범위 not found. https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf |
| 부착률, 재스퍼터 손실, gas rarefaction의 적용 상한 | 특정 공급자 장비의 권장 operating window는 확인 | 모든 재료/장비에 대한 수치 실패 문턱 not found. 장비 한도와 모델 유효 범위를 별도 등록 |

[제안] 범위 판정은 단일 압력 cut-off 대신 (gas, material, source, mode, P, p, d, mask, substrate pose, target-age)의 교정 영역 membership으로 한다. χ가 작으면 LOS 기준 결과를 생성하되 실제 지도와 비교한다. χ가 커지면 독립 산란 자료 없이는 상대 profile도 예측 승인하지 않는다. 마스크·자석·타깃 교체, 반응성 타깃 포이즈닝, RF/DC 및 펄스 모드 변경, 온도·바이어스 변경은 별도 profile로 승격한다. 이 경계 규칙은 우리 제안이며 산업의 공통 수치 문턱은 not found.

## 4. (d) 공개 산업/시설 지도 — 어디에서 무엇을 얻을 수 있는가

### 4.1 P1: PVD Products Titan Planar Magnetrons, 벤더 카탈로그(발행년 not found)

https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf .

공개 PDF의 p.2–4 원 그래프/설명에서 명목 설정을 확인했다. 공급자가 Cu 박막을 산화막을 가진 비회전 Si에 증착하고 orthogonal X/Y 방향 4-point probe를 사용한 지도이다. 막은 약 100 nm로 보고된다. 따라서 관측량은 직접 profilometry map이 아니라 면저항에서 얻은 상대 두께 계열로 분류한다.

| PDF 위치 | 소스/명목 입력 | 공급자 보고 공간 성능 |
|---|---|---|
| p.2, 2-inch Titan 균일도 지도 | Cu 2-inch target, DC 300 W, Ar 5 mTorr, throw 4 inch(101.6 mm), 비회전 | 지름 90 mm에서 약 ±5% |
| p.3, 3-inch Titan Film Thickness Uniformity Map | Cu 3-inch, DC 1000 W, Ar 5 mTorr, throw 4 inch 및 6 inch(101.6, 152.4 mm), 비회전 | ±5% 영역 지름 약 70 mm(두 거리); ±10% 영역 지름 약 80 mm와 100 mm(각각 4, 6 inch) |
| p.4, 4-inch Titan 지도 | Cu 4-inch, DC 2000 W, Ar 5 mTorr, throw 6 inch, 비회전 | 2/4/6-inch wafer 영역에서 약 ±2.5/±6.5/±10% |

원자료 위치는 위 PDF 각 페이지의 그래프와 본문이다. p.3은 wafer 직경 방향 위치 약 −60~+60 mm 및 X/Y 방향의 정규화된 두께를 그림으로 제공한다. 원 그래프의 전자 숫자 배열 CSV 및 보충 자료: not found. 실제 노출 시간, 타깃 침식과 shielding의 치수, 지도별 비저항의 독립 측정, uniformity 정규화 분모의 완전한 정의 및 계측 불확도: not found. 3-inch 자료의 완전한 wafer 외경/edge exclusion 기록도 not found. PDF 페이지의 스크린샷 렌더링을 시도했으나 일부 cache 오류가 있었고, 공개 텍스트에서 확인한 조건/요약만 기록했다. 그림 점 좌표의 수치 digitization은 하지 않았다.

[판정] 요구된 radial thickness map에 가장 가까운 새 벤더 자료다. X/Y 각 축의 signed diameter trace를 분리해 사용한다. 같은 반경의 +r/−r와 X/Y 차이가 크면 축대칭 가정에 경고를 준다. 절대 두께와 실제 시간 검증에는 부족하다. 다른 업체의 4-point probe 불확도를 빌려 이 지도에 붙이지 않는다.

### 4.2 P2: Unaxis 300 mm 양산형 source — 수명 변화 지도

J. Weichart(2006), Unaxis, 49th Society of Vacuum Coaters Annual Technical Conference, pp.409–412. https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf .

- Fig.3: 산업 장비의 자석 설계/침식/방출 및 수송 계산과 최적화 절차.
- Fig.4: 300 mm wafer용 source의 타깃 침식과 사용량에 따른 형상 비교. 대표 400 mm target, rotating magnet 최대 약 5 rps, Cu target 두께 12 mm, 약 950 kWh까지의 사례와 약 54% utilization. 초기(0–300 kWh) 및 후기(600–900 kWh) 구간을 구별한다. Cu 6/26 kW에서 자석 조정과 균일도 약 1.5%(σ/mean) 사례를 보고한다.
- Fig.5(p.412): Ti 박막의 300 mm wafer 직경 방향 측정, Tencor RS100 면저항 역수 기반 정규화 profile. 신규 target의 약 ±2% 이내, 1500 kWh 사용 후 약 11 mm groove가 형성된 조건에서 보정된 자석 설정의 약 ±3% 이내 사례. edge exclusion 10 mm. Ti 개별 곡선의 전력/노출시간은 not found; 앞의 Cu 전력을 Ti에 붙이지 않는다.

모든 값 출처: https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf . 원문 그림을 공개 PDF에서 찾았지만 일부 스크린샷 렌더링 실패; 그래프 점의 재추출은 미실시. 실제 압력·전체 기하·막의 독립 비저항·계측 불확도 및 raw CSV: not found. 산업 발표의 공정 성능과 본 엔진 예측 오차를 동일시하지 않는다.

[판정] 타깃 교체/침식/자석 설정이 모델 상태와 검증 범위에 들어가야 한다는 직접 산업 근거. 한 지도만으로 장비의 전 수명을 대표하는 고정 LOS 각도 n을 승인하면 안 된다. 교정은 신규 타깃, 수명 중간, 교체 직전 등의 별도 상태로 설계한다.

### 4.3 P3: DTU Nanolab — 실제 시간과 절대 nm 지도의 두 사례

Evgeniy Shkondin(2022; 실험 2021–2022), DTU Nanolab, LabAdviser, Sputtering of Si using RF mode. https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker . 이 자료는 RF-Si 별도 profile이며 금속 DC의 수송계수를 주지 않는다.

공개 본문 "Sputtering of Si using RF mode"의 레시피: Sputter-System (Old Lesker), source #5 RF, power 90 W, Ar 3 mTorr, 20°C(no heating), measured DC bias 427 V, 150 mm Si wafer 위 300 nm dry thermal oxide. Spectroscopic ellipsometry 사용, 광학 모델 Tauc-Lorentz + 두 Lorentz oscillator(TL+L+L).

원자료 위치: 같은 페이지 "Uniformity measurements. Thickness distribution across 6-inch wafer" 아래 두 그림 "Deposition time 1800s", "Deposition time 3600s"; 그 아래 "Deposition results on 150mm wafers" 표. 이어지는 Thickness as a function of time 그림의 전체 데이터 기반 fit rate는 약 0.0139 nm/s이다.

| 시간 s | 평균 nm | 공간 표준편차 nm(페이지 표의 표기) | 최소 nm | 최대 nm |
|---|---:|---:|---:|---:|
| 1800 | 23.343 | 3.1715 | 15.326 | 26.687 |
| 3600 | 50.534 | 4.980 | 41.953 | 57.411 |

원 수치 및 그림 위치 출처: https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker . 표준편차가 위치별 산포인지 반복 계측 오차인지 상세 정의는 not found이므로 공간 산포 후보로만 저장한다. 광학 fit covariance, 교정 불확도, raw 2D 좌표-두께 표, 실제 throw·target 크기·각도와 전력/압력 로그: not found. 이 그림은 표의 평균/최소/최대에만 의존하는 것보다 공간 형상 연구에 유용하지만, 좌표 배열이 확보되기 전에는 실제 radial RMSE를 계산하지 않는다.

### 4.4 P4: UMN 및 UCSB 시설 시험 — 지도와 혼동하지 않는 보조 증거

UMN p.3 표는 직경의 단차를 측정했지만 전체 위치별 관측 배열이나 그래프는 not found: https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf . UCSB p.1 Table 1–2와 단면 SEM 그림은 국소 절대 두께 증거이며 반경 지도는 아니다: https://wiki.nanotech.ucsb.edu/wiki/images/b/b6/24-Ni_and_Ta_Films_using_Sputter-3.pdf . 두 자료 모두 rate와 형상·전력의 연관성을 확인하는 보조 자료로 쓰되 P1의 Cu source와 합쳐 가상의 완전한 검증 세트를 만들지 않는다.

### 4.5 P5: SEMATECH 산업 공동 연구 및 Fraunhofer 산업 발표 — 독립 계수의 측정 방법

Kearney 등(2010), SEMATECH/AGC/Veeco/Koolerheadz, International Symposium on Extreme Ultraviolet Lithography, poster MA-P01. https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf . IBSD(EUV mask용), Ar 0.14 mTorr(약 0.0187 Pa), 계산에 사용한 기체 온도 50°C, 초기 입자 에너지 0.1–10 eV의 비교 계산, ion beam 600 V/300 mA(빔 전력의 계산 180 W, DC magnetron 타깃 전력과 다름), 12-inch target, 약 3-inch erosion spot. Fig.4a의 방출 분포 측정용 fixture, Fig.4b의 각도 및 위치 관계, Fig.5의 균일도 최적화가 핵심이다. EUV mask 목적의 ±0.5% 수준 요구는 해당 적용의 조건이지 일반 반도체 박막 모델의 허용오차가 아니다. 자료 전문의 모든 숫자 배열 및 센서 교정, 독립 error bar, 일반 DC magnetron으로 전이하는 검증: not found. PDF 그림 화면 확인 시 일부 렌더링 실패. 산업계가 실제로 사용하는 독립적인 방출 측정 및 기하/산란 최적화 방법의 근거로 제한 사용한다.

H. Bartzsch, P. Frach, K. Lau, J. Weber(2008), Fraunhofer FEP, 51st SVC Annual Technical Conference, pp.433 ff. https://www.svc.org/clientuploads/directory/resource_library/08_433.pdf . Double Ring 방식의 별도 타깃 제어로 200 mm에 걸쳐 약 ±1% 수준의 uniformity를 보고하는 산업 기술 사례이다. 반응성 pulsed 6 kW 실험의 Table 1에는 SiO₂ rate가 p=0.2/1/3 Pa에서 4/3.7/3 nm/s, 거칠기 0.08/1.0/2.6 nm로 제시된다. 이것은 막 거칠기의 값이지 두께 계측 불확도가 아니다. 이런 다른 공정 모드는 같은 압력 단위라도 DC 비반응성 금속의 C_p나 η로 전용하지 않는다. 논문 첫 페이지 스크린샷 확인; 전체 반경 raw array/계측 불확도 not found.

### 4.6 공개 데이터 품질 등급(우리 제안)

| 자료 | 시간 | P,p | 절대 거리 | 지도/관측량 | 불확도 | 사용 범위 |
|---|---|---|---|---|---|---|
| P1 Titan p.3 | not found | 있음 | 2조건 있음 | 직경 X/Y 그래프, 면저항 proxy | not found | 거리 변경 상대 형상 후보 |
| P2 Unaxis Fig.5 | not found | Ti 개별 값 not found | 불충분 | 타깃 수명별 직경 proxy | not found | 수명 상태·형상 drift |
| P3 DTU RF-Si | 2조건 있음 | 있음 | not found | nm 지도 그림 및 요약 표 | not found | 시간 적분과 평균의 회고적 검사 |
| P4 UMN | 총 시간/시퀀스 일부 | 있음 | H/L 차이만 | 요약 rate 및 균일도 | not found | 장비별 rate·마스크 효과 |
| P4 UCSB | 명목 시간 있음 | 있음 | holder 설정만 | 국소 nm, SEM | not found | 전력 및 위치 조건의 rate |
| P5 SEMATECH/FEP | 일부 조건 | 일부 | 기하 일부 | 독립 방출 fixture 또는 특정 반응성 공정 성능 | not found | 별도 모드의 실험 설계 |

출처는 각 절의 원 URL에 연결되어 있다. P1–P5의 공개 자료 각각을 독립적인 evidence asset으로 등록한다. 서로 다른 장비의 결측을 다른 자료로 메우는 것은 금지한다.

## 5. (e) 사전 판정 계약과 홀드아웃 검증

### 5.1 현장 지표를 먼저 통일한다

[통상/확립: 해당 문서 정의] KJLC PRO Line PVD200의 예는 radial 측정 간격 약 12.7 mm, edge exclusion 5 mm 및 profilometer/reflectometer/ellipsometer 등의 보정된 도구에 기반해 다음 uniformity를 설명한다: https://www.lesker.com/process-equipment-division/thin-film-systems/pro-line-pvd-200-deposition-platform.cfm .

동일 측정 영역과 샘플 점 집합 j=1,…,N에서 다음 세 지표는 구분한다.

$$
\bar h_{\rm points}=\frac1N\sum_{j=1}^N h_j,\quad
U_{\rm avg}=100\,\frac{h_{\max}-h_{\min}}{2\bar h_{\rm points}},
$$

$$
U_{\rm extreme}=100\,\frac{h_{\max}-h_{\min}}{h_{\max}+h_{\min}},\qquad
CV=100\,\frac{\sigma_h}{\bar h_{\rm points}}.
$$

h와 σ_h [nm], U와 CV [%]. σ_h는 이 보고서 구현에서 전체 정의된 측정점에 대한 population standard deviation인 sqrt(Σ(h_j−mean)²/N)으로 정의한다. 다른 source가 N−1을 사용했는지 확인되지 않으면 CV의 직접 재비교는 보류한다. 면적 평균 Σw_jh_j를 별도 출력한다. U_extreme은 UMN 자료가 사용한 지표, U_avg는 KJLC 예의 지표, CV는 Unaxis와 UMN에서 비교 가능한 별도 산포 지표다. 출처: https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf ; https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf ; https://www.lesker.com/process-equipment-division/thin-film-systems/pro-line-pvd-200-deposition-platform.cfm . SEMI MF1618의 공개 범위도 보고 패턴·균일도 통계를 구별한다: https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers .

[계산 예] P3 DTU 표의 1800 s에서 U_avg=100×(26.687−15.326)/(2×23.343)≈24.33%; 3600 s에서 약 15.29%. 표의 산포를 같은 정의의 σ_h라고 가정하면 CV는 약 13.59%, 9.85%이다. 이것은 공개 표에서 계산한 지표이며 DTU의 명시 합격 기준이나 계측 불확도가 아니다. 출처 https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker .

### 5.2 H-P1: Titan 거리 변경, 상대 형상만 평가(실행 계획)

근거 자료: https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf p.3.

| 필드 | 사전에 고정할 조건 |
|---|---|
| 보정군 | 3-inch Cu, 4-inch throw(101.6 mm), DC 1000 W, 5 mTorr Ar, 고정 산화 Si 기판의 X/Y 곡선; 가능하면 별도 침식 측정·QCM·pressure sweep |
| 홀드아웃 | 6-inch throw(152.4 mm) X/Y 곡선 전체; d 이외 명목 설정 동일 |
| 명목 입력 이력 | 0≤t<t_dep 동안 P=1000 W, p=0.66661 Pa, 고정 기판, g=1, 종료 g=0. 실제 t_dep 값/파형 not found. 정상 상태라는 가정만 표기. 상대 형상 테스트는 t_dep를 소거하되 절대 rate 시험에서는 사용하지 않음 |
| 고정 영역 | 각 축 signed radius의 공통 영역 예: −35…+35 mm, 정규화·보간 규칙을 먼저 봉인. 영역 밖 결과도 보조 보고하되 평가 영역을 사후 변경 금지 |
| 출력 | 각 축 상대 두께 또는 면저항 역수 profile; hhat/hhat(0)와 관측 h/h(0) 비교, 중앙점은 정규화에 사용되므로 점 오차에서 제외 |
| 오차 | relative thickness 차이 ×100 [percentage point], U의 차이 [pp]; 중심을 관측으로 강제 맞추는 방식은 절대 예측으로 인정하지 않음 |
| 제한 | 정확한 t_dep, 그림 정규화 분모, 직접 막 비저항, 원시 배열/계측 불확도 not found. 실제 수치 지도 추출과 실행 미실시 |

거리 변경은 단일 데이터 내에서 일부 좌표만 무작위 분할하는 것보다 더 어려운 형상 전이를 요구하는 제안이다. 보고서 작성자가 공급자 요약 성능을 이미 확인했으므로 완전 맹검이라고 부르지 않는다. 새 실험에서는 다른 담당자가 6-inch 지도 원자료를 숨긴 뒤 계산 코드/계수/시험 영역/허용치를 해시로 기록하여 잠근다.

### 5.3 H-P3: RF-Si 절대 평균에 대한 회고적 시간 적분 검사

근거 자료: DTU Nanolab P3, https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker .

RF-Si라는 별도의 모델 프로필로, 1800 s 데이터만 calibration이라는 가정에서 평균 rate를 구하고 3600 s 전체 조건을 시간 외삽 테스트로 둔다. 이미 양 데이터가 공개되어 있고 작성자가 읽었으므로 사전 봉인된 실제 blind validation이 아니다.

| 입력/출력 | 값 |
|---|---|
| 타깃/모드 | Si, RF source #5 |
| 기판 | 150 mm Si + 300 nm thermal oxide |
| 초기 새 Si 막 두께 | 0 nm 가정 |
| 명목 노출 구간 | 0–1800 s(보정), 0–3600 s(시험), 구간 상수 |
| P,p,gas | 90 W RF, 3 mTorr(0.400 Pa), Ar |
| 온도·bias | 20°C(no heating), DC bias 427 V |
| 거리/회전/실제 readback | not found; 동일 장비 설정 유지 가정 |
| 예측 | 3600 s 끝의 새 Si 막 평균 두께 [nm] |

[계산] 단순 선형 시간 적분 R_0=23.343/1800=0.0129683 nm/s. 공개 자료의 양쪽 시간을 이용한 0.0139 nm/s fit은 사용하지 않는다.

$$
\widehat{\bar h}(3600)=3600(23.343/1800)=46.686\,\mathrm{nm}.
$$

$$
e_{\rm mean}=46.686-50.534=-3.848\,\mathrm{nm},\quad
100 e_{\rm mean}/50.534\approx-7.61\%.
$$

분모는 실제 3600 s 평균 두께 50.534 nm. 평균 시간 적분 결과가 두 배 성장 가정에서 벗어난 예를 보일 뿐이다. raw map 좌표와 반복 오차, 실제 노출 이력, 실제 throw가 없어 이 결과의 차이가 장비 재현성인지, 광학 모델인지, rate 변화인지 식별할 수 없다. 사전 판정 계약 부재로 pass/fail not found. 공간 형상 예측이나 기체 산란 모델의 검증과는 별개이다.

### 5.4 H-NEW: 완전한 독립 장비 실측을 위한 구체적 입력 이력(제안)

P1에 가까운 명목 조건을 예로 든 신규 시험계획이다. 실제 장비 소유자의 냉각/전원/안전 및 허용 recipe 승인 없이는 실행하지 않는다. 수치는 본 시험 설계의 가정이며 기존 벤더의 레시피가 그대로 검증되었다는 의미가 아니다. Titan의 공칭 장비 조건을 참고한다: https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf .

| 구간/필드 | 시험 계약(예시) |
|---|---|
| Geometry | Cu 3-inch target, d=152.4 mm, 고정 산화 Si, 실측 2D 좌표·침식·마스크·벽·홀더 자세. 사전에 기록한 원시 치수와 ID 사용 |
| 기준 상태 | 독립 QCM 밀도/TF, 기판 기준 지도, 공정 센서 교정, 침식·자석 위치, 누적 kWh 기록. 새 막 h_j^0=0 |
| pre-sputter | 공정 허용 범위의 ramp와 안정화 단계; g=0. 실제 P,p,V,I를 기록하고 타깃 수명 적산. 구간 길이는 장비 승인·로그로 확정 |
| t=0–60 s | g=1, DC 1000 W, Ar 5 mTorr 명목, 실측 p와 P를 입력 |
| t=60–120 s | g=1, DC 750 W 명목, p 동일; 실제 power ramp 및 transient 이벤트 시 구간 분할 |
| t≥120 s | g=0, 성장 종료. 후속 측정까지의 대기·환경은 기록 |
| Calibration | 동일 장비 d=101.6 mm의 별도 기준 wafer, 각 전력 수준의 rate/witness와 독립 압력 sweep; 별도 도달 분포/침식 측정. 152.4 mm mixed-power wafer는 보정에 사용 금지 |
| 홀드아웃 출력 | 최종 hhat(x,y) [nm], 고정 영역 면적 평균 [nm], U_avg [%], 정규화 radial shape. 산란 기저와 절대 scale 계수를 사전 동결 |
| metrology | 중심·직경 두 축 및 여러 반경/방위각의 raw points, 동일 좌표 mask step profilometer 또는 적합하고 교정된 다른 직접 두께 계측; 독립 witness, 계측 반복과 웨이퍼 반복 구분 |

pre-sputter의 ramp·안정화 기록은 UMN 실제 공정 시퀀스를 참고했다: https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf . QCM 교정 절차 https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 ; 균일도 측정 패턴 SEMI https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers . 모델이 mixed-power 구간을 적분할 때 단순히 마지막 전력으로 전체 시간을 재계산하면 안 된다. 상태 저장/재개 시 kWh, h_j, 마지막 셔터 이벤트와 기판 pose가 보존되는지 별도 코드 검증한다.

실제 H-NEW 측정/독립 검증 결과: not found(미실시).

### 5.5 오차 정의, 사용 목적 기반 사전 허용치와 불확도

[제안] 검증점 j에 대한 오차 e_j=hhat_j−hobs_j [nm]. 고정된 가중치 w_j≥0, Σw_j=1에 대해

$$
{\rm Bias}=\sum_jw_je_j,\quad
{\rm RMSE}=\sqrt{\sum_jw_je_j^2},\quad
E_{\max}=\max_j|e_j|.
$$

상대 profile은 y_j=h_j/h_ref로 정의한 별도 결과에 대해 e_j^(rel)=100(yhat_j−yobs_j) [pp]로 계산한다. 정규화 기준 h_ref는 calibration 또는 동일 지도의 자체 중심(형상 전용)인지 명시한다. 후자의 경우 절대량 오차는 평가하지 않는다. 균일도 차이는 |Uhat−Uobs| [pp]. 평균값 상대 오차의 분모는 실제 평균이며 0 근처의 관측량에서는 절대 단위를 사용한다.

독립 가정에서 비교 표준불확도:

$$
u_{{\rm cmp},j}^2=
u_{{\rm obs},j}^2+u_{{\rm input},j}^2+
u_{{\rm numerical},j}^2+u_{{\rm digitize},j}^2.
$$

각 u [nm 또는 상대 profile pp]는 계측, 입력, 수치해상도, 그림 판독의 표준불확도. 상관된 오차(공통 QCM tooling, 정규화 분모)는 공분산 행렬로 전파한다. 위치 사이의 표준편차는 u_obs 자체가 아니며, 디지털 표시 분해능만으로 u_obs를 정하지 않는다. 모델 형태의 결함을 허용 범위 확대에 사후 사용하지 않는다. 근거: JCGM106의 판정 및 위험 고려 https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; ILAC G8 https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ .

사전 선택 절차(제안):

1. 제품/공정 소유자가 목표 두께와 에지 제외 영역, 공간 균일도 및 허용 편차의 정의를 정한다. 시뮬레이터의 사용 목적(초기 후보 탐색, recipe 추천, 품질 합부 판정)을 명시한다.
2. 총 제품 허용오차에서 측정과 실제 공정 변동, 모델 오차 예산을 할당한다. 모델이 실제 제품 spec과 같은 허용차를 모두 가져가서는 안 된다. 같은 데이터에서 측정 불확도가 없어 판정 규칙을 실현할 수 없으면 provisional.
3. 예를 들어 절대 점별 모델 허용오차 T_model [nm]를 먼저 정하고 비교 불확도를 포함한 guard-band 방식 |e_j|+k u_cmp,j≤T_model의 사용 여부 및 coverage factor k를 결과 열람 전에 결정한다. 다점 동시 판정 시 가족단위 위험·coverage를 별도로 명시한다. k=2를 무조건 95%라고 간주하지 않는다. 실제 계약은 JCGM106/ILAC G8의 적용 가능한 위험·분포를 검토한다.
4. 모델 식, 계수, calibration IDs, holdout run ID, 입력 파일 해시, 원시지도 위치, 지표와 가중치, 평가 제외 규칙, 허용치, 불확도 예산을 봉인한다. 이후 raw 결과를 공개하여 한 번 평가한다.
5. 실패 후 조정한 모델은 새 버전으로 기록하고 새로운 홀드아웃을 필요로 한다. 기존 시험 결과를 지우지 않는다.

| 제안 시험 | 예시 계약(사용 목적에 따라 사전 변경 가능) | 승인 범위 |
|---|---|---|
| 코드 검증 | Δt 반분·격자 반분에서 사전 모델 오차 예산의 10% 이내 변화, ΣwF=1, h 증가·셔터 닫힘·재개 테스트 | 수치 검증만 |
| Titan 형상 H-P1 | 예를 들어 RMSE≤2 pp, max≤3 pp; 축별 평가, 실제 불확도가 예산에 적합한지 확인. 이 수치는 임시 내부 시험 가정이며 벤더 ±5%에서 유도된 표준 아님 | 상대 profile만 |
| H-NEW 절대 두께 | 예를 들어 제품 사양이 목표 100 nm±5 nm라고 가정할 때 모델 점별 오차 예산 2 nm 및 평균 bias 1 nm 등의 초기안을 검토; 남은 오차 예산과 측정 위험을 별도 배분 | 제품 사양과 계측이 실제 확보되면 정식 검증 가능 |
| H-P3 회고 검사 | −3.848 nm를 보고 난 뒤 허용치 선택 금지. 기존 계약 not found | 탐색 비교 |
| 데이터 결측 | 원시지도/기하/불확도 결측일 경우 승인 보류, 대체 데이터 출처를 투명하게 표기 | 증거 품질 |

우리 공장 실제 sputter product specification 및 허용오차: not found. 위 임시 숫자는 검증 결과를 보고 조정한 합격 기준이 아니며, 문헌 표준이나 제품 품질 보증값도 아니다.

## 6. 현장 실무와 학술 방식의 차이 — 엔진에 무엇을 넣을까

| 관심 | 현장 자료가 실제 제공하는 것 | 학술 모델과 연결 시 주의 |
|---|---|---|
| 장비 recipe | 시설마다 전력·압력·시간·holder setting과 rate를 기록 | 전력만의 함수로 줄이면 같은 UCSB Ni의 약 2.87배 차이를 설명할 수 없음. https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes |
| 절대 scale | witness·QCM·단차 및 tooling 보정 | ion current×sputter yield와 물리 보존식의 교정은 별도. QCM의 센서 위치를 wafer 평균으로 동일시 금지. https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 |
| uniformity | 정규화 지도·edge exclusion·측정 패턴과 제품 사양 | 다른 분모를 하나의 정답으로 비교하지 않음. https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://www.lesker.com/process-equipment-division/thin-film-systems/pro-line-pvd-200-deposition-platform.cfm |
| 생산 속도 vs 균일도 | 개구 변경 시 rate와 균일도 간 trade-off | 하나의 shape loss 함수로 제조 성능을 대표할 수 없음. https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf |
| 시간 변화 | 타깃 kWh·자석 조정·장비 유지보수 | 고정 n과 q_i는 수명 전 구간에 검증되지 않음. https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf |
| 독립 물리/최적화 | 특수 목적 산업 실험은 독립 방출 fixture와 수송 계산을 이용 | 일반 DC magnetron에 그대로 전이 불가. https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf |
| 공개 근거 | 카탈로그 성능 지도와 공용시설의 제한된 표 | raw·불확도·상태 이력이 결측된 자료에서 validated physics라는 결론 금지. https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf ; https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker |

[제안] 현장의 접근이 항상 간단한 empirical fit만 사용하는 것은 아니다. Unaxis와 SEMATECH 자료는 기하·침식 및 Monte Carlo 또는 독립적인 방출 측정이 실제 산업 연구에도 쓰인다는 반례다. 따라서 물리 커널을 제거하는 대신, 장비별 측정 가능한 입력/출력 및 보정·운영영역을 명시하는 방향으로 구현한다. https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf ; https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf .

### 6.1 공통 엔진 프로필과 데이터 계약

다음은 구현 제안이다.

| 엔진 객체 | 필수 필드 및 실패 동작 |
|---|---|
| SourceAsset | target material/ID, power mode, face geometry, erosion map ID, magnet/holder/shield config, target-life kWh; source 변경 시 기존 검증 ID의 자동 이전 금지 |
| RunTrace | 실제 시작·종료 timestamp, P_set/P_read, p_set/p_read, V/I, flow, shutter, rotation/pose, event provenance. 측정이 아니라 명목 recipe일 경우 nominal flag |
| Calibration | rate_ref, pressure/power/domain table, QCM density/Z/TF, witness geometry, repeated-run uncertainty, independent or fitted flag, source URL |
| GeometryTransport | LOS kernel, sigma definition, direct/scattered shape, normalization area, mask visibility, orientation, separate total-rate vs relative-shape mode |
| FilmState | h_j[nm], previous time, layer material, target life, interpolation key, last event; 원인과 결과를 재개 가능한 단위로 저장 |
| Measurement | raw x,y,z_or_h, method, unit, optical model/ρ_e if proxy, instrument/model/serial, calibration ID, uncertainty and coverage, coordinate frame, mask and exclusion |
| ValidationContract | calibration/holdout split by run and geometry, freeze timestamp/hash, output units, weights, error definition, tolerance allocation, status (planned/provisional/pass/fail/out-of-domain) |
| EvidenceLibrary | full source URL, author/year/venue, figure/table/page, extracted vs digitized, declared missing field, source conditions and provenance |

레시피 이벤트 문맥은 SEMI E157의 공개 범위를 참고하고, 계측과 적합성 필드는 MF1618/JCGM106과 연결한다. https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://www.bipm.org/en/doi/10.59161/jcgm106-2012 .

### 6.2 도입 순서 및 판정

- M0: SI 단위, 물리 시간, 초기 두께, source/wafer 좌표, 셔터/전력·압력 이벤트 기록. 출력 지표의 분모 계약 및 수치 검증.
- M1: 동일 장비의 독립 rate/witness 및 QCM 교정으로 절대 scale 구현. DTU/UCSB/UMN은 형식과 회고적 단위 테스트로 사용.
- M2: Titan 지도 유형에 맞춘 상대 형상 및 거리 변경 홀드아웃. 면저항 proxy는 별도 관측량으로 보존.
- M3: 새 장비 실험에서 erosion, pressure sweep, 산란 기저 및 target-life 별 검증. 동일 최종 지도에서 모든 파라미터를 추정하지 않음.
- M4: 사전 tolerance와 실제 교정 불확도를 갖춘 H-NEW 및 별도 조건의 반복 시험 통과 후 공정 setpoint 추천에 사용.

현재 수행: 기존 조사 읽기, 외부 공개 실무 자료 탐색, 출처 및 조건/지표/결측 정리, 일부 표 수치의 직접 산술 검산. 미수행: 실제 모델 코딩, 원 그림 전 점 digitization, 본 엔진 실행, 새로운 독립 실험, 정식 맹검 또는 측정 불확도를 반영한 적합 판정. M4 승인은 보류한다.

## 7. 조사 출처 및 한계

본 보고서에서 새로 우선한 출처(회사/시설 문서는 기관 저자, 별도 발행일 미확인 시 not found):

| 기관/저자 | 연도/venue | 자료 URL |
|---|---|---|
| SEMI | MF1618-1110(Reapproved 0322), standards catalog | https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers |
| SEMI | MF1529-0923, standards catalog | https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure |
| SEMI | E157-1125, standards catalog | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking |
| ISO | ISO 4518:2021 및 ISO 3497:2000, 공개 catalog | https://www.iso.org/standard/78375.html ; https://www.iso.org/standard/20319.html |
| ASTM International | B568-98(2021), F1618-96 역사 문서 | https://store.astm.org/b0568-98r21.html ; https://store.astm.org/f1618-96.html |
| JCGM / ILAC | 2012 / 2019, measurement conformity guidance | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| MKS Instruments | 연도 not found, Baratron Basics | https://www.mks.com/docs/ur/barainfo3.aspx |
| INFICON | 연도 not found, SQM-160 Operating Manual, 074-511-P1-G | https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 |
| Kurt J. Lesker Company | 연도 not found, vendor technical notes/specification | https://www.lesker.com/newweb/ped/rateuniformity.cfm ; https://www.lesker.com/newweb/deposition_sources/technotes_sputtering.cfm?init=skip&section=tech ; https://www.lesker.com/process-equipment-division/thin-film-systems/pro-line-pvd-200-deposition-platform.cfm ; https://mobile.lesker.com/process-equipment-division/service-and-support/sputter-process-diagnostics-form.cfm |
| DTU Nanolab | 시설 운영 wiki, 표별 연도 상이 | https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Cluster-based_multi-chamber_high_vacuum_sputtering_deposition_system ; https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Lesker |
| Evgeniy Shkondin | 2022, DTU Nanolab, LabAdviser | https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker |
| UCSB Nanofab / Ning Cao | 연도 not found, facility wiki and process report | https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes ; https://wiki.nanotech.ucsb.edu/wiki/images/b/b6/24-Ni_and_Ta_Films_using_Sputter-3.pdf |
| Lage Matzke | 2009-03-02, UMN Nano Fabrication Center, DC Sputter Testing | https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf |
| PVD Products | 연도 not found, Titan magnetron vendor brochure | https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf |
| J. Weichart, Unaxis | 2006, 49th SVC Annual Technical Conference, pp.409–412 | https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf |
| Kearney 등, SEMATECH/AGC/Veeco/Koolerheadz | 2010, EUVL Symposium, MA-P01 | https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf |
| H. Bartzsch, P. Frach, K. Lau, J. Weber | 2008, 51st SVC Annual Technical Conference, pp.433 ff. | https://www.svc.org/clientuploads/directory/resource_library/08_433.pdf |

한계: 표준 유료 전문 대신 공개 scope를 확인했다. 벤더 기술문서의 일부 발행일 및 개별 지도에 대한 실험 반복·불확도·원시 파일이 공개되지 않았다. PDF는 텍스트/표를 읽고 스크린샷 확인을 시도했으나 INFICON, Titan, Unaxis, SEMATECH 일부 페이지 렌더링이 실패했다. 따라서 그래프의 원시점 수치·정규화 정의·불확도를 임의 복원하지 않았다. DTU 및 UCSB는 공용 나노팹의 운영 사례로, 양산 fab의 전체 대표 레시피는 아니다. 수치 범위와 조건을 혼합하지 않았다. 현장 실무적 계측·운영 관점에서 추가 권고하되, 독립 산란 계수 자체의 공개 근거가 부족하다는 사실은 기존 일반 조사의 결론을 뒤집지 않는다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| ID | 바뀌는 설계/판정 | 근거 URL |
|---|---|---|
| S107-P01 | 물리시간·실제 readback·셔터와 pre-sputter·모듈 이벤트를 함께 저장 | https://store-us.semi.org/products/e15700-semi-e157-specification-for-module-process-tracking ; https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf |
| S107-P02 | 절대 rate와 LOS/산란 형상을 분리하고 동일 장비의 QCM/witness로 rate를 교정; tooling 중복 금지 | https://www.inficon.com/media/4271/download/SQM-160-Operating-Manual.pdf?language=en&v=4 ; https://www.lesker.com/newweb/ped/rateuniformity.cfm |
| S107-P03 | 전력만으로 rate를 보간하지 않고 실제 거리·자세·마스크·장비 ID를 포함 | https://wiki.nanofab.ucsb.edu/wiki/Sputtering_Recipes ; https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf |
| S107-P04 | 타깃 수명 kWh·침식·자석 설정을 상태로 추가, 교체/조정 후 재교정 | https://www.svc.org/clientuploads/directory/resource_library/06_409.pdf |
| S107-P05 | 반경 지도와 절대 두께, 면저항 proxy, edge exclusion·분모·CV를 별도 기록 | https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure ; https://www.lesker.com/process-equipment-division/thin-film-systems/pro-line-pvd-200-deposition-platform.cfm |
| S107-P06 | 공개 Titan 4/6-inch throw 자료로 상대 형상 전이를 시험하되 시간·불확도 결측으로 절대량 승인 금지 | https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf |
| S107-P07 | DTU 시간별 RF-Si 지도는 별도 profile로, 시간 적분 회고 검사에만 사용; DC 금속 계수로 전용 금지 | https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Deposition_of_Silicon/Si_sputter_in_Sputter-System_Lesker |
| S107-P08 | uniformity 개선과 throughput 감소를 모두 관측·최적화; 측정점 제외 사후 변경 금지 | https://apps.mnc.umn.edu/pub/equipment/dc-sputter_testing.pdf |
| S107-P09 | 독립 방출 fixture 및 압력 sweep·수송 계산을 보정 실험에 활용하되 IBSD/반응성 모드 구별 | https://euvlsymposium.lbl.gov/pdf/2010/pres/MA-P01.pdf ; https://www.svc.org/clientuploads/directory/resource_library/08_433.pdf |
| S107-P10 | 장비 운전 사양과 모델 검증 영역을 구분; pressure/power/geometry/source 변경에서 out-of-domain | https://www.pvdproducts.com/hubfs/PVD%20Products%20Titan%20Magnetrons.pdf ; https://labadviser.nanolab.dtu.dk/index.php/Specific_Process_Knowledge/Thin_film_deposition/Lesker |
| S107-P11 | 실제 계측 불확도 및 사전 판정 규칙에 따라 별도 H-NEW를 봉인하고 정식 승인 | https://www.bipm.org/en/doi/10.59161/jcgm106-2012 ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.iso.org/standard/78375.html |
