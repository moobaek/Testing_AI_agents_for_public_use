---
id: C102-webgpt-practice
question_id: C102
domain: environment-energy
source: webgpt-practice
title: 순환 냉각기의 부분 부하 성능과 전력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CHILLER 행의 공정 모델·실측 연결 한계
---
# C102 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공정 냉각 수요에서 냉동기·시설 전력까지: 현장 계측, 규격, 제조사 성능표 기반 축약 모델

조사일: 2026-11-29. 기존 종합 조사와 별도의 현장 실무 관점 보고서. Deep Research 미사용.

## 0. 결론 및 조사 경계

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C102/webgpt.md 를 GitHub에서 읽었다. 기존 보고서의 ElectricEIR, ReformulatedEIR, NIST IBAL, Modelica 장치 레코드, R410A 실험과 TECNALIA 자료를 다시 조사하는 대신 산업용 에너지 규제, 공정 냉동기 신고자료, 제조사 시운전 조건, 실측 시설 사례와 산업 데이터 교환 형식을 우선했다. 기존 모델과 결합하는 데 필요한 식만 재기술한다.

**실무 권고: 냉동기 본체는 장치별 정상상태 성능 맵 또는 EIR 곡선으로, 저부하는 제조사 운전한계와 타이머가 있는 이산 상태 모델로, 공정에서 시설까지는 냉수 열수지와 펌프·냉각탑 전력의 별도 계측 경계로 구성한다.** 제조사 선정표가 없을 때만 ASHRAE 90.1-2022 Appendix J의 기본 곡선을 제한된 탐색용으로 사용한다. 냉각 수요만을 입력한 고정 COP 모델, 표준의 계절 효율을 매 틱 전력으로 사용하는 방식, 냉동기 본체 효율을 시설 전체 효율로 사용하는 방식은 채택하지 않는다. 권고 근거: 미국 DOE, Performance Rating Method Reference Manual for ASHRAE 90.1-2022, https://www.energycodes.gov/sites/default/files/2025-01/PerfRatingMethodRefMan9012022.pdf ; COMNET Chillers, https://comnet.org/index.php/modeling-guidelines/382-chillers ; 싱가포르 NEA 산업 냉수시설 MEES, https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/industrial-sector/minimum-energy-efficiency-standards ; Carrier 시운전 매뉴얼, https://brandportal.carrier.com/m/690bd61e7fb89851/original/13474_IOM_02_2025_30XW_V_580_1710.pdf .

가정: 전동 증기압축식 수냉 냉동기와 단상 물 또는 조성이 알려진 냉각액을 기본으로 한다. 공정 도구별 PCW(process cooling water) 열교환기와 다수 도구가 공유하는 시설 냉수 루프를 구별한다. 공랭식, 흡수식, 직접 냉매식, 냉각탑 직접 냉각, 글리콜 저온식은 별도 프로필이다. 내부 프로젝트 브리프의 공통 엔진이 물리 시간·상태·복원·결합을 관리한다는 점을 전제로 연결 인터페이스를 제안한다. 30초는 비교·구현 예시이지 제조 시뮬레이터의 고정 틱이라고 단정하지 않는다. 실제 팹의 공정 요구온도, 냉동기 형식, 배관과 제어 설정은 주어지지 않았다.

| 근거 구분 | 의미 | 본 보고서에서의 예 |
|---|---|---|
| 확립/규범 | 보존법칙 또는 적용 범위가 명시된 공식 요구사항 | 물측 열량, NEA의 계측 요구사항, EU 공정 냉동기 시험점 |
| 현장 관행 | 제조사·설계 가이드가 권고하는 방법 또는 기기별 조건 | 최소 유량·루프 수량, 제어기 락아웃, 성능표, 입·출수 계측 |
| 조건부/논쟁적 | 설비·경계·부하·운전상태에 따라 달라지는 결과 | 저부하 효율, 응축온도 최적화, 병렬 대수제어, 보편적 회귀계수 |
| 제안 | 이번 연구에서 결정한 모델·데이터·검증 계약 | 보간 범위, 상태기계, 사전 허용치, 증거 등급 |
| not found | 공개 자료로 확인하지 못한 항목 | 팹의 완전한 실측 Q/P/lift 맵, 모든 센서 교정 이력, 동적 기동손실 |

## 1. (a) 공정 요구와 시설 전력의 측정 경계

### 1.1 반도체 제조 현장에서 PCW를 하나의 냉동기로 보지 않는 이유

SEMI S23-1021E2, Guide for Conservation of Energy, Utilities and Materials Used by Semiconductor Manufacturing Equipment는 제조장비의 운전상태 및 유틸리티 소비를 다루는 가이드이다. Kevin Nguyen(SEMI HQ), 2021년 12월 SEMI Standards Watch의 개정 설명에서는 PCW-C(냉동기 냉각), PCW-T(냉각탑 냉각), PCW-D(두 방식 조합)를 구별한다. 따라서 같은 도구 냉각열량에 동일한 전력 환산계수를 적용하면 냉각 경로의 차이를 잃는다. S23 전문 수식 및 해당 팹의 유틸리티 환산계수는 not found. 공개 상품 안내의 E2 편집판과 2021년 개정 기사 확인에 한정한다.
출처: https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published .

다음 경계 분리는 본 보고서의 설계 제안이다. SEMI S23의 장비 경계와 NEA의 시설 전력·냉량 계측을 연결한다.

| 경계 | 입력/서비스 | 직접 측정 | 계산 출력 |
|---|---|---|---|
| 도구 내부 | 공정 상태, 열발생, 목표온도 | 공정온도, 도구 전력, 내부 냉각 상태 | 요구 열제거율 Q_req,i [kW_th] |
| 도구 PCW 접속점 | 공급온도·압력·유량 | 공급·환수온도, 분기 유량 | 실제 제거열 Q_del,i [kW_th], 부족량 |
| PCW 중간 열교환기 | 시설 CHW와 도구 PCW 사이 | 양측 유량·온도 | 열교환량, 접근온도, 미충족 서비스 |
| 냉동기 본체 | 증발기·응축기 물 경계, 전기 접속점 | 양측 온도·유량, kW, 속도/단계/운전 허가 | Q_e, Q_c, P_ch, PLR, COP |
| 냉수시설 | 냉동기, 1·2차 펌프, 응축수 펌프, 냉각탑 | 각 분전반 kW, 헤더 유량/온도, 바이패스·축열 | 시설 공급냉열, P_fac, 누적 kWh |
| 별도 장부 | 장비 국소 부스터, 기타 공정 펌프 | 독립 전력계 | P_local, 중복계상 방지 |

출처: SEMI https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published ; NEA, Requirements and Guidelines on Measurement and Verification for MEES, 계측 및 시스템 경계 도면, 특히 pp.7–15,18, https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf .

주변 공기온도·습도는 도구 열발생 및 공조 코일, 외부 습구온도는 냉각탑 경계, 응축기 물 입수온도는 냉동기 성능 경계에 각기 연결한다(제안). 이를 모두 room_temperature 한 변수로 대체하지 않는다. 직접 냉각탑 운전에는 압축기 전력 대신 해당 펌프·탑 경로가 필요하다. 근거: SEMI 위 PCW 구분 및 Trane Engineers Newsletter, Hydronic System Loop Volume, Vol.55-3, 2026년 5월, https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf .

### 1.2 물측 열량·부하율·lift 정의

물측 정상상태 경계에서, 온도에 따라 물성이 크게 변하지 않을 경우:

$$
Q_e=\dot m_e(h_{ei}-h_{eo})\simeq\rho_e\dot V_e c_{p,e}(T_{ei}-T_{eo}),\qquad
Q_c\simeq\rho_c\dot V_c c_{p,c}(T_{co}-T_{ci}).
$$

| 기호 | 의미 및 단위 |
|---|---|
| Q_e, Q_c | 증발기 제거열 및 응축기 방출열 [kW_th], 양수 |
| m_dot, V_dot | 질량유량 [kg/s], 체적유량 [m³/s] |
| rho, cp, h | 밀도 [kg/m³], 정압비열 [kJ/(kg·K)], 비엔탈피 [kJ/kg] |
| T_ei, T_eo | 증발기 입수(환수), 출수(공급) [°C] |
| T_ci, T_co | 응축기 입수, 출수 [°C] |
| P_ch | 명시한 본체 전원 경계의 유효전력 [kW_e] |

NEA M&V 가이드 p.13의 물측 계산 관례는 냉수 cp 약 4.19, 응축수 cp 약 4.18 kJ/(kg·K), 물의 L/s를 kg/s와 근사하는 방식이며 1 RT = 3.517 kW_th를 사용한다. 글리콜/브라인에는 농도별 rho, cp 또는 엔탈피를 적용해야 한다. 출처: https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf ; NEA 적용 제외 및 범위 https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/industrial-sector/minimum-energy-efficiency-standards .

$$
L_w=T_{co}-T_{eo},\quad L_{in}=T_{ci}-T_{eo},\quad
L_{ref}=T_{sat}(p_{cond})-T_{sat}(p_{evap}).
$$

L_w, L_in, L_ref [K]는 각각 수측 출수 차, 입수 기반의 대리지표, 냉매 포화온도 차이다. L_ref를 계산할 때 p는 냉매 절대압력이며 냉매 종류와 포화온도 기준이 필요하다. 실제 냉매 lift를 수온차와 동일시하지 않는다. 일반 EIR의 x,y는 증발기 출수와 응축기 입수, reformulated 계열에는 응축기 출수 기반 모델이 있다. 출처: DOE 90.1-2022 PRM 매뉴얼 https://www.energycodes.gov/sites/default/files/2025-01/PerfRatingMethodRefMan9012022.pdf ; EnergyPlus Engineering Reference https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html ; Trane 냉동기 저 lift 제약 https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf .

$$
f_{rated}=Q_e/Q_{rated},\qquad p=Q_e/Q_{av}(x,y),\qquad
COP=Q_e/P_{ch},\qquad kW/RT=3.517P_{ch}/Q_e .
$$

Q_rated는 고정 시험조건 정격 냉량 [kW_th], Q_av는 해당 온도 등에서의 가용능력 [kW_th], p는 모델의 PLR [1], f_rated는 정격 분모의 부하율 [1]. 정격 대비 전류(FLA)는 열적 PLR이 아니다. COP는 kW_th/kW_e, kW/RT는 냉동톤당 전력. 분모가 0일 때 효율은 결측으로 둔다. 모델 PLR 분모 출처: https://www.energycodes.gov/sites/default/files/2025-01/PerfRatingMethodRefMan9012022.pdf ; FLA와 열량의 구분은 NREL Haile 등(2022), Table 2 및 Eq.3, https://www.nrel.gov/docs/fy23osti/83649.pdf .

전력 경계 및 에너지 장부(제안):

$$
P_{fac}=\sum_jP_{ch,j}+\sum_lP_{CHWP,l}+\sum_mP_{CWP,m}+\sum_nP_{CT,n}+P_{aux},
\quad E_{fac}=\sum_k P_{fac,k}\Delta t_k/3600.
$$

P [kW_e], E [kWh_e], 시간 [s]. 시설 냉열 E_c [kWh_th]는 같은 경계와 시간창에서 공급한 냉열 적분. 시설 EIR=E_fac/E_c로 두며 순간 COP 산술평균을 사용하지 않는다. NEA는 공유 펌프를 유량비, 공유 냉각탑을 열방출 비율 등으로 배분하는 계측 지침도 제시한다(p.13 및 인접 절). 이런 배분은 회계용이지 도구 한 대의 수요 변화가 초래하는 시설 한계전력을 보장하지 않는다. 출처: https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf .

### 1.3 실무 기준에서 요구하는 센서 정확도와 데이터 유효성

싱가포르 NEA는 산업용 water-cooled chilled water systems(WCCWS)의 최소 에너지 효율 규제(MEES)를 운영한다. 공식 안내 기준 설치 총 냉각용량(대기기 포함) 1,055 kW(300 RT) 이상, 냉수 공급온도 3°C 이상인 적용 대상 전동 수냉식 시스템을 설명한다. 오직 글리콜/브라인 또는 공랭 방식인 경우의 제외 등 상세 적용 범위가 있다. 한국 또는 전 세계에 동일 법규가 적용된다는 뜻은 아니다. 출처: NEA, 2026년 7월 1일 갱신 안내 https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/industrial-sector/minimum-energy-efficiency-standards ; 싱가포르 2020년 규정 제정본 https://sso.agc.gov.sg/SL-Supp/S972-2020/Published/20201130?DocDate=20201130 (역사적 문서, 최신 개정 조항과 혼동하지 않음).

| 계측 항목 | NEA 지침의 현장 요구 또는 사례 |
|---|---|
| 온도센서 | 온도 채널마다 end-to-end ±0.05°C |
| 유량 | 유량 측정 ±1% |
| 유효전력 | 전력 측정 ±2% |
| 시스템 효율 결합 불확도 | 전체 5% 이내 요구 |
| 기록 | 1분 간격 기록 및 EMS 요구사항 |
| 전력계 위치 | VSD 사용 시 인버터 입력 전원 측에서 계측 |
| 유량계 설치 | 인라인 전자유량계의 직관부 예: 상류 5D, 하류 3D 및 제조사 지침 |
| 열수지 | 운전 자료의 유효성에 대한 ±5% 조건 및 적용 기간 내 80% 이상 기준 |

출처: NEA M&V requirements, 파일명 280425, pp.7–12(계측 정확도·설치·기록·열수지); https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf ; 공식 MEES 안내의 연간 최소 14일 연속 모니터링 및 열수지 조건 https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/industrial-sector/minimum-energy-efficiency-standards . 온도센서 보호관, 설치 위치, 교정과 배관 단열도 이 지침과 기기 지침에 맞춰 기록한다. 인용 표준 예시는 ISO 4185:1980(및 정오표), ISO 8316:1987, IEC 62053-22:2003, IEC 61869-2:2012 등이다(지침에 명시된 판을 소개하는 것이며 현재 최신판 보증이나 한국 법령 적용 판정은 아님). 각 전문은 not found.

NEA의 정확도 수치를 사용하여 독립적인 성분을 RSS로 결합한다고 가정한 예시(표준불확도나 95% 신뢰구간으로 재해석하지 않는다):

$$
u_{\Delta T}=\sqrt{u_{Ts}^2+u_{Tr}^2},\quad
u_{rel,EIR}\simeq\sqrt{(u_{\Delta T}/|\Delta T|)^2+u_F^2+u_P^2}.
$$

u_Ts,u_Tr [K]; u_F,u_P [1] 유량·전력 상대오차 성분. cp와 밀도, 시간축, 상관관계 등은 별도 고려할 항목이다. 두 온도 채널 0.05 K, 유량 0.01, 전력 0.02를 넣으면:

| ΔT [K] | RSS 계산값 [%] | 해석 |
|---:|---:|---|
| 5 | 2.65 | 5%보다 작음 |
| 2 | 4.18 | 5%에 근접 |
| 1 | 7.42 | 5% 초과 |
| 0 | 정의 불가 | 전력과 열량은 기록하되 효율 결측 |

계산 근거: 위 NEA p.7의 불확도 구조와 계측 요구, https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf . 같은 가정에서 5% 이내가 되는 최소 ΔT는 약 1.58 K이다(본 보고서 계산값). 실제 센서 편향·상관·저유량 오차를 포함하면 달라진다. 따라서 저부하 냉량 오차는 전력계 정확도만으로 정당화할 수 없다.

열수지 점검:

$$
H=100(Q_e+W-Q_c)/Q_c .
$$

H [%], W [kW_th 상당]는 응축열에 기여하는 순 입력을 지침의 장치 구성에 맞춰 사용한다. NEA pp.12–13에는 밀폐형 압축기, 개방형 전동기, VSD 및 유의한 펌프 열 기여에 대한 보정이 있다. 전기 계량 P와 냉매로 실제 전달된 열 W를 동일 변수로 덮어쓰지 않는다. 빠른 과도상태에서는 내부 저장열·외기 방열이 열수지 잔차에 섞일 수 있으므로 정상상태 계측 필터와 과도 검증을 별도 관리한다(제안). 출처: https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf .

## 2. (b) 표준은 각각 무엇을 검증하는가

### 2.1 규범·표준·산업 가이드 지도

| 기관/연도/문헌 | 용도 | 이번 연구에서 적용할 부분 및 한계 |
|---|---|---|
| SEMI S23-1021E2, 2021 개정 및 편집판 | 반도체 제조장비 유틸리티·에너지 보고 | 도구와 시설 경계 분리; 전문 세부 계수 not found. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| ANSI/ASHRAE/IES 90.1-2022 Appendix J | 건물 에너지 등급 평가의 표준 성능곡선 | 장치 데이터 부재 시 기준 모델; 실제 공정 냉동기 시험 맵 아님. https://www.energycodes.gov/sites/default/files/2025-01/PerfRatingMethodRefMan9012022.pdf ; https://comnet.org/index.php/modeling-guidelines/382-chillers |
| ASHRAE 205-2023 RS0001 | 냉동기 성능표의 기계 판독 가능 교환 | 장치 ID와 맵/단위의 교환 형식; 물리 정확도 자체 보증 아님. https://data.ashrae.org/standard205/schema.html |
| European Commission (2016), Regulation (EU) 2016/2281 Annex II–III | 고온 공정 냉동기 제품 효율·신고 | 공정용 SEPR 시험조건. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32016R2281 |
| European Commission (2015), Regulation (EU) 2015/1095 | 중·저온 공정 냉동기 등 | 저온 공정은 별도 시험온도·기준을 사용. https://eur-lex.europa.eu/eli/reg/2015/1095/2017-01-09/eng |
| Eurovent Recommendation 18/3-2024, Measurement Tolerance for Process Chillers | 시험 허용오차 및 측정 불확도 권고 | 저부하 측정 오차의 증가; 인용 EN 전문은 not found. https://www.eurovent.me/wp-content/uploads/publications-files/eurovent-rec-18-3-measurement-tolerance-for-process-chillers.pdf |
| Singapore NEA, 산업 WCCWS MEES, M&V 가이드 | 설치 후 실제 시설의 효율·계측 | 연속 기간의 전체 시설 EIR 및 열수지; 장치 순간 오차 허용치 아님. https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/industrial-sector/minimum-energy-efficiency-standards |
| ISO 50006:2023 | 에너지 성과지표(EnPI)와 기준선(EnB) | 관련 변수, 비교 경계 및 에너지 성과 기준선 관리; 냉동기 고유 식은 제공하지 않음. https://www.iso.org/standard/79367.html |

AHRI 550/590 및 ASHRAE 30 시험 방법의 역할은 기존 종합 조사에서 검토되었다. 본 보고서는 규제 목적이 다른 EU 공정 냉동기 정격과 실제 시설 M&V를 추가한다. VDA·VDI·ASTM·SAE에서 이 특정 공정 냉동기의 독립적인 부분부하 계수와 과도 전력까지 제공하는 공개 규격: not found. 모든 단체의 유료 전문을 조사했다는 의미는 아니다.

### 2.2 EU 공정용 시험점은 공조 IPLV와 다르다

EU 2016/2281 Annex III Table 23은 고온 공정 냉동기(규정상 범위와 예외 적용)에 대해 다음 조건을 설정한다. 수냉식 A점은 증발기 12/7°C, 응축기 30/35°C. 냉수 출수는 7°C이고, 후속 시험점에는 표에서 지정하는 정격점 유량 조건이 적용된다. 공정의 부분부하는 A–D 경로의 외기 기준온도와 함께 변화한다.

| 시험점 | 참조 외기 건구 [°C] | 수냉식 응축기 입수 [°C] | 요구 정격 부하비 |
|---|---:|---:|---:|
| A | 35 | 30 | 1.00 |
| B | 25 | 23 | 0.93 |
| C | 15 | 16 | 0.87 |
| D | 5 | 9 | 0.80 |

$$
f_j=0.8+0.2(T_j-T_D)/(T_A-T_D),\qquad
SEPR=E_{cool,annual}/E_{electric,annual}.
$$

T_j,T_A,T_D는 표의 외기 기준온도 [°C]; f_j는 정격 냉각능력 분모의 무차원 비율(표 반올림). SEPR는 정해진 계절·부하분포의 총 냉열 [kWh_th]/총 전력량 [kWh_e]. 실제 팹 시간별 부하비와 같은 것은 아니다. Annex II Table 15에서 제조사가 선언하는 정격 및 A–D 냉량·EER·degradation coefficient를 확인할 수 있다. 기본 C_dc=0.9는 해당 규정의 보정계수 관례이지 0.9의 운전률이나 압축기 기동전력 계수가 아니다.
출처: European Commission, 2016, Official Journal of the EU, https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32016R2281 .

EU 2015/1095는 중온·저온 공정 냉동기에서 각각 -8°C와 -25°C 출수 기준을 정의한다. 서로 다른 온도 수준의 규정 효율을 한 회귀 맵에 합치지 않는다. 패키지 경계에서 전력에 포함되는 구성요소도 규정 정의를 확인한다. 출처: https://eur-lex.europa.eu/eli/reg/2015/1095/2017-01-09/eng ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32015R1095 .

Eurovent 18/3-2024 p.4는 EN 14825:2022의 부분부하 계산에 사용하는 요구 능력의 허용차 ±3% 및 전력 측정 불확도 허용치를 인용한다.

$$
U_{P,max}=(2+3/f)\ \%.
$$

f는 해당 부분부하 비율 [1]. 이 식으로 f=1, 0.8, 0.5, 0.25에서 각각 5%, 5.75%, 8%, 14%가 된다(계산값). 이 수치는 인용된 시험 불확도 요구이고 모델의 실제 예측오차나 모든 냉동기의 허용 오차는 아니다. 낮은 f에서 커지는 비율을 절대 kW 오차 없이 비교하지 않는다. 출처: Eurovent Recommendation 18/3-2024, https://www.eurovent.me/wp-content/uploads/publications-files/eurovent-rec-18-3-measurement-tolerance-for-process-chillers.pdf . EN 14825:2022 및 EN 14511 최신 전체 전문: not found.

### 2.3 실제 구현할 두 가지 정상상태 모델

**A. 제조사 선정 데이터가 충분한 경우: 표 보간 모델.** 다음 식은 본 보고서의 구현 제안이다.

$$
Q_{av}=M_Q(T_{eo},T_{ci},\dot m_e,\dot m_c,s),\qquad
P_{on}=M_P(q,T_{eo},T_{ci},\dot m_e,\dot m_c,s).
$$

M_Q [kW_th], M_P [kW_e]는 동일 장치·동일 데이터 경계의 보간 함수, q [kW_th]는 on 구간의 부하, s는 압축기 단계·속도 영역 또는 제어모드. 축별 보간은 그리드가 완비된 동일 모드에서만 허용하고, 성능표가 정의되지 않은 조합은 invalid/unknown으로 내보낸다. 가용 냉량과 부분부하 전력 맵을 분리할 수 있다. 성능 데이터 교환 근거: ASHRAE 205 RS0001 https://data.ashrae.org/standard205/schema.html ; XLSX 템플릿 https://data.ashrae.org/standard205/templates.html ; 205-2023 Addendum c, 2024년 2월 29일 https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/205_2023_c_20240229.pdf .

**B. 선정표/독립 실측이 부족할 경우: 공개 EIR 곡선.** 기존 보고서의 식을 간략히 연결한다. DOE PRM Reference Manual 및 ASHRAE 90.1-2022 Appendix J:

$$
B(x,y;a)=a_0+a_1x+a_2x^2+a_3y+a_4y^2+a_5xy,\quad
Q_{av}=Q_{ref}B(x,y;a),
$$
$$
P_{on}=\frac{Q_{av}}{COP_{ref}}B(x,y;b)G(z),\quad
G(z)=g_0+g_1z+g_2z^2.
$$

x=T_eo, y=T_ci; 온도 척도는 계수 원문에 맞춘다. Q_ref [kW_th], COP_ref [kW_th/kW_e], B,G 무차원, a,b 계수는 각각 차수에 따라 무차원, 역온도척도 또는 역온도척도 제곱, g는 무차원. P_on [kW_e]. 장치의 물측 실제 부하 p=Q_e/Q_av, p_min 최소 연속 운전 또는 모델의 최소 PLR, p_unl 최소 언로딩, p_max 상한(모두 무차원). 원 EIR 모델의 평균 사이클링은

$$
r=\min(1,p/p_{min}),\qquad z=\max(p,p_{unl}),\qquad P_{avg}=r P_{on}.
$$

p>0, Q_av>0이고 운전 허가 상태에서 적용한다. P 식에 p를 다시 곱하지 않는다. p=0이면 주전력 0 및 별도 대기전력을 사용한다. Q_e는 수요와 가용능력·온도·유량 제약을 모두 만족해야 한다. 공조 규정의 곡선 자체는 기동·사이클링 손실을 포함한 실측 동적 모델이 아니다. 출처: https://www.energycodes.gov/sites/default/files/2025-01/PerfRatingMethodRefMan9012022.pdf ; https://comnet.org/index.php/modeling-guidelines/382-chillers ; https://bigladdersoftware.com/epx/docs/25-2/engineering-reference/chillers.html . 가변속에서 온도와 PLR 상호작용을 표현해야 하는 경우 PRM의 다변량 부분부하 곡선이나 reformulated EIR을 비교 모델로 두되, 제조사 자료가 빈약한 경우 계수를 늘리지 않는다.

### 2.4 저부하: 평균 운전률보다 먼저 물량과 제어기를 확인한다

Carrier 30XW-V 580–1710 Variable-Speed Water-Cooled Liquid Chillers 설치·운전·유지보수 지침(파일판 02/2025)의 시운전 체크리스트는 공조용 냉수 루프를 명목 kW당 3.25 L, 공정 냉각용을 6.5 L로 확인한다. 동일 계열 고정/단계형 30XW/30XW-P 매뉴얼은 급격한 부하 변화에서 냉수 수량 및 유량 변화 제한(해당 조건에서 분당 10% 등)을 다룬다. 이는 해당 장비 매뉴얼의 최소 수량·설치조건이지 모든 팹의 보편 물리상수나 시간상수는 아니다.
출처: Carrier, 2025, https://brandportal.carrier.com/m/690bd61e7fb89851/original/13474_IOM_02_2025_30XW_V_580_1710.pdf ; https://brandportal.carrier.com/m/56f052fd4727ba5b/original/13458_IOM_02_2025_30XW_254_1762.pdf .

Trane Engineers Newsletter, Vol.55-3, 2026-05, Hydronic System Loop Volume는 루프 시간과 유효 수량을 논의한다. 일반 냉수 제어 반응 및 루프 시간의 권고 예는 2–3분 수준이며, 모듈형 기기의 경우 5분 타이머와 2–5분 루프 시간 예가 나타난다. 실제 장치 설정을 확인하지 않은 이산 모델에서 이를 타이머로 고정하지 않는다. 30초 예시 틱에서는 2–3분이 4–6틱, 5분이 10틱에 해당하므로 모든 틱에서 즉시 on/off 상태를 바꾸는 것은 물리 제어기와 다를 수 있다. Trane은 최소 압력차를 필요로 하는 저 lift 제한 및 응축수 바이패스 등의 제어도 논의한다. 출처: https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf .

냉수 버퍼의 최소 동적 방정식(제안):

$$
C_{loop}=\rho V_{active}c_p,\qquad
T_{k+1}=T_k+\frac{\Delta t_k}{C_{loop}}
(\sum_i Q_{del,i}+Q_{gain}-Q_e).
$$

C_loop [kJ/K], V_active [m³]는 실제 흐름에 참여하는 수량, T [°C], Q_gain [kW_th]는 배관 열취득과 펌프 전달열 등, Δt [s]. 저장량을 전체 배관 기하 부피로 무조건 대체하지 않는다. 1,000 kW 명목 장치에서 위 Carrier의 두 기준을 적용하면 3.25/6.5 m³, 물의 cp=4.19 kJ/(kg·K), rho=1,000 kg/m³ 근사에서 순 열불균형 100 kW가 30초 지속될 때 혼합온도 변화는 각각 약 0.220/0.110 K다(보고서가 만든 예시 계산). 실제 장비의 계측 결과가 아니다. 출처: Carrier 시운전 수량 기준 https://brandportal.carrier.com/m/690bd61e7fb89851/original/13474_IOM_02_2025_30XW_V_580_1710.pdf ; 물성 근사 NEA https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf .

권고 상태기계(모든 타이머와 임계값은 장치 프로필에 등록):

| 상태 | 전이 조건/계측 | 전력 처리 |
|---|---|---|
| OFF/READY | 정지, 공급 허가 및 센서 유효 확인 | 측정 대기전력 |
| START | 승인된 기동, 유량 및 압력 조건 충족 | 측정 기동 전력·시간 또는 미확인 상태 |
| RUN/MODULATE | 안정 운전, 용량/속도/단계 제어 | 장치 성능 맵 |
| UNLOAD | 최저 언로딩 영역, 필요한 제어·바이패스 | 해당 모드의 측정 맵 |
| LOCKOUT | 최소 정지시간, 고장/보호 조건 | 재시작 금지, 별도 전력 |
| OUTSIDE_ENVELOPE | 유량·온도·lift·조합 범위 밖 | 제약 위반/미충족량, 검증 제외 사유 |

$$
E_{ch,k}=(P_{on,k}t_{on,k}+P_{off,k}t_{off,k})/3600+N_{start,k}E_{start}.
$$

t [s], P [kW_e], E [kWh_e], N_start [회], E_start [kWh_e/회]는 정상 운전 에너지와 중복되지 않는 추가 기동 에너지. 시간적분과 E_start를 동시에 계측했으면 중복 가산하지 않는다. 평균 r 방식 또는 실제 on-time 방식 중 하나만 적용한다. 공개 제조사 고유 기동손실, 모든 압축기 최소 on/off 타이머, 기동 중의 Q/P 시간 이력: not found. 실제 제어기에서 보호상태를 우회하는 명령을 주지 않는다. 위 상태기계는 Carrier/Trane 문서에 근거한 모델링 제안이지 제조사 내부 펌웨어의 복제품이 아니다.

## 3. (c) 공개 계수·제품 숫자·유효영역

### 3.1 ASHRAE 90.1-2022 Appendix J: 규정용 곡선 계수의 추가 사례

기존 보고서의 Modelica Buildings 세 장치 회귀계수 대신, 현장 건물 에너지 모델에서 쓰는 **표준 기본값**의 대표 두 세트를 조사했다. ASHRAE 90.1-2022 Appendix J, Table J-2/J-3/J-7(인쇄 pp.360–366, J-7 SI 계수)에 규정용 유형별 곡선이 수록되어 있다. DOE PRM Reference Manual이 계산식을 공개하고 COMNET이 I-P 계수와 입력 조건을 공개한다. 아래 수치는 표준 공개 사본의 SI 계수 두 세트를 발췌한 것으로, 실측 원시 데이터 또는 제조사 보증계수가 아니다. 이 표준의 규정용 사용 목적을 유지해야 한다.
출처: ANSI/ASHRAE/IES 90.1-2022 공개 사본(제3자 호스트), https://nclose.us.com/wp-content/uploads/2024/02/ASHRAE-90.1-2022-.pdf ; DOE 공식 매뉴얼 https://www.energycodes.gov/sites/default/files/2025-01/PerfRatingMethodRefMan9012022.pdf ; COMNET Tables 98–99, 110–113 https://comnet.org/index.php/modeling-guidelines/382-chillers .

| 계수 벡터 (SI, °C) | X: 수냉 용적식 ≥150 및 <300 RT | AB: 수냉 원심식 ≥300 RT |
|---|---:|---:|
| a0 | 0.850133 | 0.988289 |
| a1 | 0.050234 | 0.031128 |
| a2 | -0.001951 | -0.001550 |
| a3 | 0.000606 | -0.003349 |
| a4 | -0.000161 | -0.000147 |
| a5 | 0.000118 | 0.000503 |
| b0 | 0.627193 | 0.563967 |
| b1 | -0.015646 | -0.034331 |
| b2 | 0.001067 | 0.001015 |
| b3 | 0.008270 | 0.033941 |
| b4 | 0.000331 | -0.000432 |
| b5 | -0.000515 | -0.000025 |
| g0 | 0.250801 | 0.309752 |
| g1 | 0.345915 | 0.153649 |
| g2 | 0.399138 | 0.536462 |

출처: 위 표준 Table J-7, p.366. 두 세트에서 관찰한 계수별 최솟값/최댓값은 해당 두 열의 min/max일 뿐이고 독립 샘플링할 수 있는 물리적 범위가 아니다. 예컨대 a0=0.850133–0.988289, a2=-0.001951–-0.001550, b0=0.563967–0.627193, g0=0.250801–0.309752, g1=0.153649–0.345915, g2=0.399138–0.536462이다(두 세트에서의 계산). 전체 표준 계수 세트의 통계 분포와 실측 계수 신뢰구간은 not found. 원문에는 다른 용량/형식의 완전한 세트도 있으므로 분류 후 하나의 세트를 통째로 선택한다.

| Appendix J 물측 곡선 조건 | 공개 범위 |
|---|---|
| 증발기 출수 x | 39–60°F, 약 3.89–15.56°C |
| 응축기 입수 y | 55–104°F, 약 12.78–40°C |
| 기준점 x/y | 44/85°F, 약 6.67/29.44°C |
| PLR 곡선의 정의 범위 | 0–1 |
| COMNET의 Appendix J 사용 모델 최소 PLR 및 최소 언로딩 | 각각 0.25 |
| COMNET 기본 곡선 사용 조건 중 하나 | 설계 응축기 물 온도차 10°F(약 5.56 K), 제조사 성능표가 없는 경우 |

출처: Table J-3 및 COMNET, https://nclose.us.com/wp-content/uploads/2024/02/ASHRAE-90.1-2022-.pdf ; https://comnet.org/index.php/modeling-guidelines/382-chillers . 변환은 °C=(°F−32)×5/9, 온도차는 ×5/9. 곡선 정의 범위 0–1과 실제 연속 운전 가능 영역을 구별한다. 이 범위가 실제 장치의 안전 영역이라는 증거는 없다. 기준점에 대한 곡선 근사값이 정확히 1이 되지 않는 경우도 원문 값을 보존하고 재정규화 여부를 명시한다. 0.25는 이 규정용 모델의 관행이며 실제 VSD 냉동기 turndown 측정값이 아니다.

ASHRAE 205 예제는 이러한 Appendix J 유형을 CBOR, XLSX, JSON, YAML 등으로 제공한다. 예컨대 D(용적식 75–150 RT)는 COP 4.88, IPLV 6.28, F(300–600 RT) 5.77/6.76, Q(600 RT 이상) 6.01/9.25이다. 이것은 표준 예제 생성 데이터로 구별한다. 원시 실험으로 취급하지 않고 수치 구현·단위 변환 테스트에만 사용한다.
출처: ASHRAE 205 Resource Files, https://data.ashrae.org/standard205/examples.html .

### 3.2 벤더의 공개 A–D 신고값: Carrier 30XW-V 0580A

Carrier 30XW-V 0580A의 공개 SEPRHT 제품 신고 PDF(파일명 1710)는 수냉 가변속 스크루 제품의 고온 공정 조건을 제시한다. 냉각 유체는 물, 농도 0, R134a, 냉수 출수 7°C, 신고 SEPR 8.80이다. 아래 Q와 EER/P는 제조사 공개 신고 자료의 수치이지 제3자 원시 측정 로그가 확인된 것이 아니다. 표의 반올림을 유지한다.

| 점 | 냉각능력 [kW_th] | 전력 [kW_e] | 신고 EER [kW_th/kW_e] | EU 조건 응축기 입수 [°C] |
|---|---:|---:|---:|---:|
| A | 588 | 108 | 5.45 | 30 |
| B | 549 | 75.6 | 7.25 | 23 |
| C | 510 | 57.1 | 8.92 | 16 |
| D | 470 | 49.8 | 9.45 | 9 |

출처: Carrier, 30XWV-B 580 TDS SEPRHT, 첫 페이지 신고표, https://brandportal.carrier.com/m/45af115558579d17/original/30XWV-B_580_1710_TDS_SEPRHT.pdf ; 조건: EU Annex III Table 23 https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32016R2281 . 신고 문서가 참조하는 EN 시험 방법의 원문·기기별 인증 시험 보고서·기구 교정 성적서·안정화 시간·반복 측정 원시 로그: not found. PDF 텍스트를 확인했으나 페이지 이미지 확인은 실패했다. 0580A의 Eurovent 독립 시험 성적과 이 표 각 행의 실측 여부는 확인하지 못했다. Eurovent 프로그램 일반 설명: https://www.eurovent-certification.com/en/cms/news/programme-focus-chillers-lcp-hp .

이 수치만으로도 실무적으로 다음을 확인할 수 있다(계산, 독립 실험 아님).

| 계산 | 결과 |
|---|---:|
| A점 EIR=108/588 | 0.18367 kW_e/kW_th |
| D점 EIR=49.8/470 | 0.10596 kW_e/kW_th |
| A–B 경로 전력차/냉량차 | 0.831 kW_e/kW_th |
| B–C 경로 전력차/냉량차 | 0.474 kW_e/kW_th |
| C–D 경로 전력차/냉량차 | 0.183 kW_e/kW_th |

출처/계산 입력: 위 Carrier 신고표. 부하와 응축기 온도가 동시에 변하므로 이 세 기울기를 고정 lift에서의 한계전력 dP/dQ라고 해석할 수 없다. 정격 EIR과 D점 EIR의 차이를 모두 VSD 제어 효과로 귀속할 수도 없다. 4개 점으로 온도별 능력, EIR, 저부하 사이클링의 15개 독립 계수를 식별할 수 없다. 특히 25%, 10%, 5% 부하점이 없으므로 낮은 부하로 외삽하지 않는다.

현장 요구사항(제안): OEM selection software 또는 선정 성적표에서 공급온도, 응축기 입수온도, 유량, 부하·속도/단계 조합을 독립 변경한 Q_max/P 점을 요청한다. 냉매, 전원, 유체 농도, 옵션, 오염계수, 물측 압력손실, 전력 경계, 자료 생성 방식(선정계산/실측/인증) 및 운전 가능 mask를 함께 확보한다. ASHRAE 205에서 RS0001을 활용할 수 있다. 근거: Carrier 신고표의 축 부족 및 ASHRAE 205 데이터 교환 https://data.ashrae.org/standard205/schema.html ; https://data.ashrae.org/standard205/templates.html . 해당 0580A의 완전한 다차원 선정표/실측 맵: not found.

### 3.3 장치 운전 가능 범위: 회귀식의 직사각형과 실제 보호 영역은 다르다

Carrier 30XW/30XW-P 50Hz 매뉴얼 §6 및 물리 데이터와 30XW-V 매뉴얼 §6의 일부 명시 조건:

| 항목 | 제조사 공개 사례 | 적용 시 주의 |
|---|---|---|
| 증발기 출수 | 3.3–20°C (30XW 계열 조건표) | 옵션 및 장치별 조합 제한 |
| 증발기 정격 부하 시 온도차 | 2.8–11.1 K | 최소유량 및 물질 제약과 함께 |
| 증발기 기동 시 입수 상한 예 | 35°C | 기동 조건과 지속 운전 범위 구별 |
| 응축기 기동 입수 하한 예 | 13°C | 저온 옵션, 냉각수 제어밸브 등 확인 |
| 응축기 출수 범위 예 | 19–50°C | 모든 x,y 조합이 가능하다는 뜻 아님 |
| 일부 고정/단계형 모델의 표기 최소 용량 | 15% 또는 30% | 명목/조건표의 용량; EIR p_min, p_unl과 바로 동일시 금지 |
| 유량 변화 예 | 10%/분 제한(매뉴얼 해당 조건) | 해당 장치의 최소·최대 유량 및 버퍼 수량을 지킴 |
| 루프 수량 사례 | 공조 3.25, 공정 6.5 L/명목 kW | 30XW-V 시운전 체크리스트 및 적용조건 |

출처: Carrier 30XW/30XW-P IOM, 파일판 02/2025, pp.13–15,23–24, https://brandportal.carrier.com/m/56f052fd4727ba5b/original/13458_IOM_02_2025_30XW_254_1762.pdf ; 30XW-V IOM, 파일판 02/2025, §6.1 및 최종 시운전 체크리스트 https://brandportal.carrier.com/m/690bd61e7fb89851/original/13474_IOM_02_2025_30XW_V_580_1710.pdf . 이 행들을 하나의 장치의 동시 만족 직사각형으로 합성하지 않는다. 제조사별 제약과 옵션을 실제 모델 ID로 확인해야 한다.

저 lift에서 응축기 온도를 계속 낮추면 언제나 유리하다는 주장은 조건부이다. Trane 문서는 냉동기 작동에 필요한 최소 압력차, 응축수 제어 등의 제약을 명시한다. 냉각탑과 펌프 전력까지 최적화해야 하므로 본체 COP만으로 시설 최적화를 판단하지 않는다. 실제 장치의 서지 경계, 저 lift 보호 로직, 오일관리·동결 보호의 상세 수치: not found.
출처: Trane, 2026, https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf ; Carrier 매뉴얼 위 링크.

## 4. (d) 현장 실측 냉량·전력 자료의 공개 정도

### 4.1 산업시설 효율의 법적 비교 기준: NEA, 실제 장부에 넣을 분모

NEA 일반 공정용 및 공정+공조 혼합 시설의 기준표에서 공급온도와 허용 시설 EIR은 다음과 같다. 이 값은 모델 피팅 계수가 아니며, 해당 법 적용 대상 시설에서 기간 전체 성과를 비교할 기준이다.

| CHWS [°C] | 최대 시설 kW_e/kW_c | 대응 kW/RT (공식 표 반올림) |
|---:|---:|---:|
| 3 | 0.203 | 0.71 |
| 4 | 0.200 | 0.70 |
| 5 | 0.197 | 0.69 |
| 6 | 0.194 | 0.68 |
| 7 | 0.191 | 0.67 |
| 8 | 0.188 | 0.66 |
| 9 | 0.185 | 0.65 |

출처: NEA MEES 표(공정용/혼합), https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/industrial-sector/minimum-energy-efficiency-standards . 10°C 이상에는 공식 안내의 온도 상승에 따른 별도 계산 규칙(1°C당 0.003 감소)을 적용하며 범위·시행조건을 확인한다. 2026년 4월부터 적용되는 공간 냉방 전용의 다른 기준을 공정용에 혼용하지 않는다. 냉각 요구가 큰 팹 전체의 순간 전력이나 냉동기 본체 정격 COP를 이 값으로 고정하지 않는다.

### 4.2 NREL의 실제 운영 산점도 및 시간자료 후보

Haile, Xiong, Burkett, Earle (2022), Case Study: NREL Campus Chilled Water System, NREL/TP-5500-83649, 미국 국립연구소 시설 분석 기술보고서. https://www.nrel.gov/docs/fy23osti/83649.pdf .

| 항목 | 공개 위치 및 내용 |
|---|---|
| 장치 용량 | Table 1: #1/#2 각각 300 RT, #3 450 RT |
| 입력 및 관측 채널 | Table 2, pp.3–4: CHW Energy Rate [kBtu/h], CHW flow [gpm], 물 온도 [°F], CHLR Elec Power [kW], CHLR Load [%] 등 |
| 시간 해상도/기간 | 2019-01-22~2021-12-31 시간별 자료; #3의 분석은 2019–2020 |
| 직접 전력 | #1 및 #2의 전력 측정 채널 |
| #3 전력 | 부하 신호로 추정한 값, 독립 실측 정답으로 사용 금지 |
| 실측 관계 | Fig.2: #2의 전력과 부하 신호; Figs.4–5(p.6): #1/#2의 COP와 열적 PLR; Fig.6(p.7): #3(추정 전력 포함) |
| 결과 예 | #1/#2/#3의 보고된 최대 COP 위치 PLR은 71%, 62%, 86%; Table 3에서 그 이상 운전시간 비중 3%, 10%, 2% |
| 원자료 위치 | 보고서 p.5가 Benchmark Datasets Data Portal 업로드를 명시: https://bbd.labworks.org/ ; 검색 포털 https://bbd.labworks.org/dataset-search |
| 계측 불확도 | 각 센서의 교정 성적서 및 시간별 합성 불확도: not found |
| 원시 행 검증 | 공개 보고서의 표와 그림은 확인했으나 해당 CSV 원시 행의 직접 다운로드·검증은 not found |

출처: 위 NREL 보고서, Tables 1–3, Eq.2–3, Figs.2,4–6. PDF 이미지 조회 실패로 텍스트와 공개 그림 위치를 사용했다. 그림을 디지타이징하지 않았다.

이 데이터의 PLR은 설계 냉량 분모 f_rated이다. COP 산점도에서 Q=3.517×정격 RT×f_rated [kW_th], P=Q/COP [kW_e]로 역산 가능하나 그래프 판독 오차를 포함하며 원시 전력계 값과 동일하지 않다. CHLR Load(전류의 정격 비율)로 열적 부하를 대체하지 않는다. 표 2에서 독립 응축기 온도 이력과 냉매측 lift가 완전히 제공되는지는 not found. 이 자료는 실제 1시간 조건부 Q→P 예측과 대수제어의 참고 근거이지 30초 공정 부하 변화나 모든 lift에서의 검증은 아니다.

### 4.3 IEA DHC 산업 공동 실무 연구: 실측 월별 수치와 실험 사이트

IEA District Heating and Cooling, Annex VIII, Assessing the Actual Annual Efficiency of Building Chiller Systems, 2008년 6월, 프로젝트 8DHC-08-04. 저자 표기는 보고서 표지/서지의 Thornton, Miller, Robinson, Gillespie 등(기관 공동보고서). https://www.iea-dhc.org/fileadmin/documents/Annex_VIII/Final_Report_Draft_8DHC_08_04.pdf .

Appendix 2의 측정 사이트 사례:

| 위치 | 공개 측정/집계 | 제한 |
|---|---|---|
| Site 1, p.36, 2005년 7–12월 | 냉동기 kW와 양측 물 계측, 1분 자료에서 15분 집계; 냉동기 부하 평균 783 RT, 최소 245, 최대 1,211 RT; 평균 효율 약 0.64 kW/RT | 기동/정지 등 일부 배제, 2차 펌프 전력 별도; 시간별 원시 행과 교정 이력 not found |
| Site 5, p.40, 2006년 1–7월 | 450 RT 장치, 약 20분 자료, 평균 부하 73 RT, 최대 306 RT, 약 0.55 kW/RT | 전체 시설 경계로 확대 금지; 계측 불확도 not found |
| Rochester MN, Table 9(p.22), Fig.7 및 Fig.11/부록 F11 | 2007년 냉동기별 월 효율과 평균 부하율 | 월 집계, lift·시각별 열량과 개별 전력 미제공 |

출처: 위 IEA DHC 원문 Appendix 2 및 Table 9. 특히 #8의 Table 9 및 부록 F11에서 읽은 숫자(그림상의 대략적인 좌표가 아니라 표의 월 집계값):

| 2007년 월 | 평균 정격 부하비 [%] | 냉동기 효율 [kW/RT] |
|---|---:|---:|
| 3 | 94 | 0.53 |
| 4 | 58 | 0.64 |
| 5 | 89 | 0.57 |
| 6 | 92 | 0.56 |
| 7 | 94 | 0.58 |
| 8 | 92 | 0.58 |
| 9 | 89 | 0.57 |
| 10 | 89 | 0.57 |
| 11 | 81 | 0.58 |

출처: https://www.iea-dhc.org/fileadmin/documents/Annex_VIII/Final_Report_Draft_8DHC_08_04.pdf , Table 9 및 Appendix F11. 동일 94%의 월별 효율이 0.53 또는 0.58, 동일 92%가 0.56 또는 0.58이라는 것은 이 집계 데이터에서 동일 부하율에 하나의 효율만 대응한다고 보기 어렵다는 직접 예다. 원인(lift, 오염, 제어, 평균화, 계측 등)은 이 표만으로 식별하지 못한다. 월별 가동시간, 두 집계값의 가중 방식 완전 일치, 온도와 기구 불확도는 not found. 따라서 월 평균 부하와 월 효율을 곱해 실제 순간 kW의 원자료로 만들지 않는다. 표의 PDF 이미지 확인은 실패했으며 텍스트 표와 부록을 대조했다.

### 4.4 국내 현장 계측 논문: 계측기 정확도를 동반한 비교

Sung Won Kim, Young Il Kim (2025), Energies, 18(11), 2779, https://doi.org/10.3390/en18112779 ; 원문 https://www.mdpi.com/1996-1073/18/11/2779 . 서울 건물의 수냉 냉동기 운영 자료를 분석한 연구로, 산업 팹 장치 성능 검증과 동일하지 않지만 센서 및 자료 필터링의 현장 사례다.

| 공개 항목 | 위치 및 값 |
|---|---|
| 유량계 | Table 1, AUDS-100M, 정확도 ±1%, 측정 유속 범위 ±0.02–15 m/s |
| 온도센서 | Table 1, NT-320G, 정확도 ±0.5%, 범위 -50~150°C; 백분율의 구체적 기준은 not found |
| 전력계 | Table 1, GEMS3512, ±0.5%, 0–415 VAC 표기 |
| 관측 COP | §3.2.2, 주간 4.04±0.073 및 야간 2.26±0.036(95% 수준으로 보고) |
| 열수지 필터 | Table 4 및 관련 절, ±5% 필터 후 두 장치 유효자료 3,236 및 524개(각 59,232개 원자료 대비) |
| 그림 | Figs.3–4의 운전 자료 관계; Fig.12 등 보완/추정 데이터는 실제 측정값과 분리 |
| 원자료 | 논문 데이터 안내에 따라 저자 문의 가능; 공개 짝지은 Q/P 원시 파일 not found |

출처: 위 논문, Table 1, Table 4, §3.2.2 및 데이터 이용 안내. 수치는 저자의 보고값이고 모든 장치의 보증값이 아니다. 15분 서버 자료와 시간별 자료 설명은 메타데이터를 재확인해야 한다. ±5% 열수지를 만족하는 안정구간만 평가하면 동적 상태를 체계적으로 잃을 수 있으므로 안정 상태 데이터와 과도 검증 데이터를 구별하자는 것이 본 보고서의 해석이다. 추정·보간한 P를 독립 정답으로 사용하면 안 된다.

### 4.5 실제 반도체 팹 사례: 본체 효율과 시설 비용의 차이

EPRI 및 International SEMATECH(1999), TR-113499, 공개본(2002년 공개 해제 표기), 산업 반도체 에너지 특성 조사. https://restservice.epri.com/publicdownload/TR-113499/0/Product . 원문 인쇄 p.3-20의 Fab 14 사례에는 냉동기 평균 1,442 kW, 냉동기 냉량 1,620 RT, 냉각탑 60 kW, 냉수 펌프 375 kW가 기재되어 있다. 경계별 파생 계산:

$$
I_{ch}=1442/1620=0.890\ {\rm kW/RT},\quad
I_{subtotal}=(1442+60+375)/1620=1.159\ {\rm kW/RT}.
$$

두 값은 위 집계값을 나눈 단순 계산이며, 모든 시설 전력 경계의 완전한 효율을 뜻하지 않는다. 같은 보고서의 PCW 관련 Fab 14 항목에는 펌프측 약 52 kW, 약 3,100 gpm, 물온도 약 12/14°C 등 다른 경계의 집계 수치가 제시되지만 시각 동기화·대상 계통 대응이 확인되지 않아 냉동기 Q/P의 같은 행으로 합치지 않는다. 특정 팹의 독립 시간별 Q/P/lift/PCW 수요 짝자료 및 불확도는 not found. 오래된 사례를 현재 팹의 평균 효율로 일반화하지 않는다. PDF 페이지 이미지 조회 실패로 공개 원문의 텍스트를 사용했다.

제조사 현장 사례: Trane의 Singapore 고기술 시설 냉수 플랜트 개선 사례(게시 연도 명시 not found)는 35,000 RT, 냉동기 26대, 펌프 70대, 냉각탑 52대 규모 및 2021년 기준선 대비 2022년 1,500만 kWh, 2023년 2,500만 kWh 절감, 2024년 3,400만 kWh 전망을 보고한다. 이는 벤더 보고 및 전망이지 냉동기 단품의 독립 실험이 아니다. 부하·날씨·개별 기기 전력 동시 원자료, 기구 불확도, 제어 변경의 독립 효과는 not found.
출처: https://www.trane.com/commercial/asia-pacific/ph/en/about-us/case-studies/high-tech/driving-energy-efficiency-in-high-tech-facilities-with-chiller-p.html .

### 4.6 라이브러리의 데이터 등급

| 데이터 | 공개 Q/P 근거 | 실측 여부 | 라이브러리 사용 |
|---|---|---|---|
| ASHRAE 90.1 J / 205 examples | 전체 곡선/생성 맵 | 표준 기본값, 원실측 아님 | baseline, 구현 검산 |
| Carrier 0580A SEPR | A–D 정확한 신고 수치 | 시험 원시값 여부 not found | 정격 경로 제한 비교 |
| NREL #1/#2 | 실제 운영 COP/PLR 그림, 시간자료 포털 | 보고서상 전력 실측, raw 미확인 | 독립 시간 홀드아웃 후보 |
| NREL #3 | COP/PLR 그림 | P가 추정 | 참고만, 실측 정답 금지 |
| IEA DHC | 월별 정확한 집계 수치 및 현장 사이트 | 운영 측정 집계 | 월/운전구간 비교, 과도시험 불가 |
| 국내 Kim & Kim | 계측 정확도 표, 운전 결과 | 측정 및 별도 보완 자료 | 센서·필터 비교, 원시 파일 필요 |
| EPRI/SEMATECH 및 Trane | 팹/고기술 시설 집계 | 보고된 실무 사례 | 경계/시설 효과의 규모 참고 |

근거 URL: https://data.ashrae.org/standard205/examples.html ; https://brandportal.carrier.com/m/45af115558579d17/original/30XWV-B_580_1710_TDS_SEPRHT.pdf ; https://www.nrel.gov/docs/fy23osti/83649.pdf ; https://www.iea-dhc.org/fileadmin/documents/Annex_VIII/Final_Report_Draft_8DHC_08_04.pdf ; https://doi.org/10.3390/en18112779 ; https://restservice.epri.com/publicdownload/TR-113499/0/Product ; https://www.trane.com/commercial/asia-pacific/ph/en/about-us/case-studies/high-tech/driving-energy-efficiency-in-high-tech-facilities-with-chiller-p.html .

이번 관점의 핵심 성과는 정량적으로 인용 가능한 현장 표와 공개 성능표를 더 확보한 것이다. **특정 반도체 공정의 입력 이력, 동기화된 실제 냉동기 Q/P/lift, 저부하 기동, 각 계측 불확도를 모두 담은 다운로드·검증 완료 데이터 세트는 not found.** 공개 PDF나 표의 존재를 원시 파일 수집 성공으로 표시하지 않는다.

## 5. (e) 결과를 보기 전에 봉인하는 현장 검증 계약

### 5.1 기존 현장 자료의 시간 홀드아웃: 조건부 P 검증

NREL #1은 Table 1의 설계 냉량 300 RT(약 1,055.1 kW_th, 변환 계산)를 가진 실측 전력 장치로서 다음 사전 계약의 후보이다. NREL 보고서의 그래프 및 요약은 확인했으나 원시 시간별 전력값은 아직 확인하지 못했다. 따라서 지금 실제 합격 판정은 하지 않는다. 원문 및 데이터 위치: https://www.nrel.gov/docs/fy23osti/83649.pdf ; https://bbd.labworks.org/ .

| 구분 | 사전 지정 |
|---|---|
| 장치 | FTLB Chiller #1, 다른 장치와 혼합 금지 |
| 학습 기간 | 2019-01-22~2019-12-31 |
| 2020 | 다른 운영 패턴 가능성을 고려해 이번 학습/시험에서 제외(제안) |
| 홀드아웃 | 2021-01-01~2021-12-31 전체 시간 이력 |
| 시간 해상도 | 원자료 1시간, 불규칙 간격은 실제 Δt; 30초로 보간해 정답 생성 금지 |
| 입력 | CHW Energy Rate 또는 독립 유량×물 온도차, 사용 가능한 출수온도, 실제 기록 시각; 주어진 센서로 Q 관측 |
| 단위 변환 | 1 kBtu/h ≈ 0.293071 kW, °C=(°F−32)×5/9; gpm은 원문의 US gallon인지 확인 후 변환 |
| 비교 정답 | CHLR Elec Power [kW_e]; 추정 전력 및 보간된 결측 구간 제외 및 개수 보고 |
| 기준 모델 | 학습자료에서 얻은 고정 EIR 또는 단순 load-only 곡선 |
| 후보 모델 | 부하별 성능표 및 확보된 환경 입력을 이용하는 제한된 모델 |
| 제한 | 응축기 입력이 없으면 full lift EIR의 검증 불가; 실제 공정 요청을 주는 검증이 아님 |

위 기간과 모델 선택은 본 보고서 제안이고 원문이 시행한 블라인드 시험이 아니다. 실제 독립 부하·온도 이력과 파일 해시, 누락 및 불확도는 not found. 파일을 확보하는 담당자가 먼저 입력 열과 학습 정답만 분리하고 2021년 P 열을 봉인하여야 한다. 공개된 COP 요약값에 맞춰 임계값을 조정하지 않는다. IEA DHC Rochester 월별 값은 본 조사에서 이미 열람했으므로 사후 검산·탐색용이며 블라인드 홀드아웃이라고 부르지 않는다.

### 5.2 실물 bench/현장 수요 변화 시험: prospective held-out

현장에서 제어기·제조사 허용 범위 확인 후 시행할 **독립 미관측 시험 설계**이다. 아래는 실측 이력이 아니라 사전 계획이다. 장치 정격 Q_ref, 승인된 최소 유량, 출수 설정 T_sp, 승인된 두 응축기 경계 y_1,y_2, 최소 운전부하 p_min을 시험 전에 입력한다. 고온 공정 냉동기라면 EU 신고 조건 7°C 등에서 시작 가능하나 실제 공정의 허용범위·장치 조건을 우선한다. 근거: EU 시험 경로 https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32016R2281 ; Carrier 운전범위 https://brandportal.carrier.com/m/690bd61e7fb89851/original/13474_IOM_02_2025_30XW_V_580_1710.pdf ; Trane 루프 및 제어조건 https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf .

| 구간 [분] | 독립 열부하 요청 | 응축기 입력 | 시험 목적 |
|---|---|---|---|
| 0–30 | 0 | y_1 | 초기 루프 열상태, 대기전력 |
| 30–60 | 0.50 Q_ref | y_1 | 기준 부분부하 |
| 60–90 | 0.90 Q_ref | y_1 | 수요 증가·회복 |
| 90–120 | 0.50 Q_ref | y_2 | 같은 수요에서 lift 변화 |
| 120–150 | 0.5 p_min Q_av의 사전 추정값 | y_2 | 최소부하 미만 요청, 버퍼/정지 사이클 |
| 150–180 | 0 | y_1 | 정지 및 재시동 대기 |
| 180–210 | 0.75 Q_ref | y_1 | 복귀 후 미관측 검증 |

구간 길이·부하비는 연구 설계 예이지 제조사 권고값이 아니다. Q_av 사전 추정값은 학습 데이터에서 산정해 고정하며 시험 중 실제 냉각량을 보고 요청을 역산하지 않는다. 유량, 공급 설정, 응축수 설정과 시간은 독립 입력 이력으로 저장하고 실제 값도 계측한다. 제어기 보호 기능이 허용하지 않는 조합은 시험하지 않으며 그 사실을 남긴다. 구간별 안정화 시간을 확인하고 30분을 임의로 정상상태 보증으로 취급하지 않는다.

제안 계측: 동기화한 1–10초 원시 로그(실제 제어기/계측기의 허용주기 이내), 별도 30초 에너지보존 집계 및 NEA 기준 비교용 1분 집계; 독립 전력계로 기동과 대기전력을 측정하고, 실제 ON/OFF와 단계/속도 및 에너지 상태를 보존한다. NEA의 1분 기록은 시설 성과 관측을 위한 실제 기준이며 본 연구의 1–10초는 과도 분석용 제안이다. 근거: https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf .

검증을 두 층으로 분리한다.

| 검증 | 입력 | 예측할 관측량 |
|---|---|---|
| V1 장치 조건부 전력 | 실측 Q_e, x, y, 해당 유량·상태 | P_ch [kW_e], E_ch [kWh_e] |
| V2 공정→시설 end-to-end | 독립 열부하 요청, 외부 조건, 초기 U, 설정값·제어 명령 | Q_del,i, Q_e [kW_th], T_eo [°C], 미충족 열량 [kWh_th], P_ch/P_fac [kW_e], E_fac [kWh_e], 시작 횟수 |

V2에서 실제 T_eo, 실제 Q_e를 입력으로 주고 그 값을 정확히 예측했다고 판정하지 않는다. V1이 통과해도 V2는 독립 검증이 필요하다. 동적 데이터와 대상 장치의 기동손실 및 안전한 시험 승인: not found.

### 5.3 평가식 및 사전 합격선

$$
e_k=\hat P_k-P_k,\quad MAE_P={\sum_k |e_k|\Delta t_k\over\sum_k\Delta t_k},\quad
RMSE_P=\sqrt{{\sum_ke_k^2\Delta t_k\over\sum_k\Delta t_k}},
$$
$$
\Delta E={\sum_k e_k\Delta t_k\over3600},\quad
RE_E=100{\Delta E\over E_{obs}},\quad E_{obs}={\sum_kP_k\Delta t_k\over3600}.
$$

e, MAE, RMSE [kW_e], ΔE/E_obs [kWh_e], RE_E [%]는 분모가 충분히 양수일 때만 정의한다. 공급온도 RMSE [K], 냉량 RMSE [kW_th], 부족 에너지 [kWh_th], 시작 횟수 [회]도 별도로 사용한다. 평균 예측 잔차와 RMSE는 다른 지표이다. 실제 시간 가중치를 쓰고 측정 결측과 운전범위 밖을 구분한다. 식은 이 연구의 판정 계약이다.

합격 허용치의 사전 결정(제안):
1. 결과를 보기 전에 사용목적과 모델에 맡길 최소 의사결정 단위를 정한다. 최소 구분할 전기비용 C_min [원], 비교 기간 전력 단가 c [원/kWh]이면 E_min=C_min/c [kWh]. 동일 단가라는 단순 예시에 한정한다. 전력 오차예산 τ_E를 예컨대 E_min/3 이하로 배정하고, 두 정책의 차이 판정에는 두 예측의 오차·공분산을 포함한다. 공정 허용온도 τ_T [K]와 허용 미충족 열량 τ_Q [kWh_th]는 공정 계약에서 얻는다.
2. 교정 성적서 및 입력 민감도에서 결합 측정 불확도/예측 비교 불확도를 계산한다. 독립 근사 u_e²=u_P²+J_f Σ_x J_f^T (J_f는 입력에 대한 P 예측 민감도, Σ_x는 입력 오차 공분산). 시간 상관이 있는 구간 평균에서 n개를 독립 표본으로 간주하지 않는다. NEA 계측 기준은 참고하되 모델 허용치와 분리한다. 계측 근거 https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf ; 에너지 성과 기준선 관련 변수 관리 https://www.iso.org/standard/79367.html .
3. 사전 예시 계약으로 RMSE_P ≤ 0.05 P_ref [kW_e], |RE_E| ≤ 5%, 단 별도 τ_E [kWh]도 충족하고, Q/T는 공정 서비스 계약에 따르게 할 수 있다. P_ref=Q_ref/COP_ref. 이 5% 수치는 사용자 승인 전 연구 예시이지 NEA 열수지·Eurovent 시험 오차의 전용이 아니며 모든 기기의 실제 기대오차라는 주장도 아니다. 저부하/OFF의 허용치는 절대 kW로 정한다. 최소 절감 효과가 작을수록 더 엄격한 허용치가 필요하다.
4. 확대불확도 U가 있으면 사전에 정의한 보수적 판정으로 오차 지표+U≤허용치일 때 합격, 오차−U>허용치일 때 불합격, 그 사이 또는 계측 불확도 과대 시 불확정/추가계측으로 처리한다. 비선형 RMSE의 U는 적절한 불확도 전파 및 구간 단위 평가를 별도 설계한다.
5. 학습/시험 데이터 해시, 모델과 계수 버전, 모든 제외 기준, 초기 상태, 예상 서비스·비용 지표 및 임계값을 예측 비교 전에 봉인한다. 합격선을 사후 수정하면 기존 시험은 탐색으로 내리고 새로운 독립 데이터를 확보한다. 각 OFF/저부하/정상/높은 lift/기동 구간별 표본수, 누락률, 유효 영역 비중, 잔차를 기록한다.

이 절차의 허용치는 연구의 설계 선택이며 실제 팹의 계약 수치와 시험 결과는 not found. 공개 시간자료를 실제 내려받아 학습 또는 홀드아웃 실행을 수행하지 않았고, 벤더 신고점에서 얻은 적합도를 독립 검증으로 대체하지 않았다.

## 6. 현장 적용과 학술 모델 사이의 간극: 구현 순서

### 6.1 관행을 그대로 상수화할 때 생기는 문제

| 흔한 간소화 | 실무상 반례·근거 | 처리 제안 |
|---|---|---|
| 정격 COP 한 개 | Carrier A–D 경로의 서로 다른 EIR | 정격·온도·부하 변수를 분리 |
| 저부하에도 연속 운전 | Carrier 루프 수량 및 Trane 타이머/최소 lift | 타이머와 열용량 상태 |
| 공정 전력 절감=본체 절감 | EPRI Fab14 펌프·탑 분리 | 시설 합산 및 서비스 제약 |
| 효율곡선의 온도범위=운전범위 | Carrier 조합·옵션 제약 | 실 장치 envelope mask |
| FLA를 PLR로 간주 | NREL Table 2와 Eq.3 | 물측 냉량/가용능력 분모 |
| 표준 시험 허용오차=예측 합격선 | Eurovent, NEA의 서로 다른 목적 | 계측과 용도별 모델 판정 분리 |
| 공개 예제=측정 정답 | ASHRAE 205 Appendix J examples | provenance 유형 강제 |

각 행 출처: https://brandportal.carrier.com/m/45af115558579d17/original/30XWV-B_580_1710_TDS_SEPRHT.pdf ; https://brandportal.carrier.com/m/690bd61e7fb89851/original/13474_IOM_02_2025_30XW_V_580_1710.pdf ; https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf ; https://restservice.epri.com/publicdownload/TR-113499/0/Product ; https://www.nrel.gov/docs/fy23osti/83649.pdf ; https://www.eurovent.me/wp-content/uploads/publications-files/eurovent-rec-18-3-measurement-tolerance-for-process-chillers.pdf ; https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf ; https://data.ashrae.org/standard205/examples.html .

### 6.2 공통 엔진/TAKT 연결 데이터 계약(제안)

| 레코드 | 필수 필드 |
|---|---|
| equipment_profile | ID, 냉동기 형식, 명목 Q_ref/COP_ref, 온도·유량·속도 범위, 물성, 제어기/옵션 버전 |
| performance_map | Q_max 맵, Q/P 맵, 모드, 유효점 mask, 단위, source_url, data_kind |
| curve_set | EIR 벡터 전체, temperature_scale, 기준점, 범위 및 원본 데이터 버전 |
| service_port | 도구/PCW/CHW 접속, Q_req, Q_del, 유량·입출수, 설정값, 미충족량 |
| metering_boundary | 냉동기 본체/펌프/탑/부스터의 계량 소유권, 포함/제외, CT/VSD 위치 |
| dynamic_state | U 또는 T, 실제 운전모드, 남은 타이머, 단계/속도, 시작 횟수, 누적 냉열·전력량 |
| observation | 시각, 물 온도, 유량, 전력, 품질 플래그, 기구 ID/교정/불확도 |
| validation_contract | 학습/홀드아웃 해시, 예측 관측량·단위, 시험범위, 허용치, 통과/실패/불확정 |
| evidence_level | normative_default / manufacturer_declared / certified_test / measured_field / estimated / synthetic |

RS0001 교환 모델과 ASHRAE 205 addendum c의 스케일링 데이터 조건을 존중한다. 다른 정격 용량의 장치에 맵 전체를 임의로 곱하지 않는다. 표준 예제 변환 시 입력과 출력의 기준 단위·보간 방식·유효 범위를 기록한다. 출처: https://data.ashrae.org/standard205/schema.html ; https://data.ashrae.org/standard205/templates.html ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/205_2023_c_20240229.pdf .

틱별 실행은 (1) 도구 열발생/냉각 요청, (2) 국소 열교환 및 실제 냉량, (3) 혼합/축열 상태에서 시설 냉각 요구, (4) 장치별 enable·대수·가용능력·유량 제약, (5) P 및 실제 Q_e, (6) 시설 열수지·전력 장부, (7) 서비스 미충족 및 계측 플래그, (8) 타이머·누적값의 저장 순서로 구성한다. 강결합된 경우 반복/서브스텝 및 수렴 검사 필요. OFF와 유량 0에서 COP/PLR의 영분모를 막고 부족열을 숨기지 않는다. 저장 복원에는 운전 타이머 및 에너지 누계를 포함한다. 내부 프로젝트의 정확 복원 목표와 결합하기 위한 설계이며 실제 코드 반영은 하지 않았다.

채택 순서(제안):
- L0: 기존 EIR 수식 구현 검산 및 ASHRAE 205 표준 예제 재현.
- L1: OEM 선언 맵과 조건 재현; 이는 정격 경로 적합성이지 현장 측정 정확도가 아님.
- L2: 동일 장치 실측 Q/P/lift의 정상상태 교차 검증 및 불확도 산정.
- L3: 독립 저부하·기동·수요변화 시계열 검증.
- L4: 공정 도구→공용 시설의 서비스/전력/비용 동시 검증.

## 7. 명시적인 미발견 사항과 조사 한계

| 요청 사항 | 조사 결과 |
|---|---|
| 현장 물측 계측·전력 경계 및 불확도 요구 | NEA 공식 M&V 및 SEMI 공개 설명 확보 |
| 고온 공정용 시험점 및 효율 정의 | EU 규정 원문 및 Carrier 제품 신고표 확보 |
| 표준용 EIR 계수·범위 | ASHRAE 90.1-2022 J-7 두 SI 세트, J-3 범위, COMNET 지침 확보 |
| OEM별 독립 계수의 통계적 범위, 공분산과 피팅 원시행 | not found |
| 제조사 시운전 조건·루프 수량 | Carrier, Trane 자료 확보 |
| 실제 압축기 기동 에너지·정지시간·저 lift 보호맵 전체 | not found |
| 실제 시설에서 관측한 Q/P 관계 | NREL 그림/데이터 위치, IEA 월별 집계, 국내 현장 계측 및 팹 사례 확보 |
| 원자료의 직접 다운로드 및 전체 행 검증 | not found |
| 모든 계측기 교정 불확도와 완전한 동기화 | not found; NEA 요구와 국내 논문 기기 사양은 확보 |
| 독립 팹 수요→냉각 서비스→시설 전력 시계열 | not found |
| 표준 전문 | EU 규정·NEA 지침 및 90.1 공개 사본/DOE 참조 확보; SEMI S23, EN 14511/14825 등 유료 전문 not found |
| 실제 사전 봉인된 독립 홀드아웃 합격 결과 | not found; 데이터 분할 계약과 prospective 시험만 제안 |

일반 웹 검색으로 원기관·규정·벤더 문서와 공개 현장 보고서를 확인했다. 기존 종합 조사의 중복 출처는 핵심 계산 인터페이스에 한해 다시 사용했다. PDF는 페이지 이미지 조회도 시도했으나 일부(Carrier 신고표, ASHRAE 90.1 사본, NREL, IEA DHC, EPRI 등)는 캐시 또는 형식 오류로 이미지 확인이 불가해 공개 텍스트와 표 위치에 의존했다. 원시 CSV 수집, 계수 회귀, 측정 그래프 디지타이징, 장치 제어 시험, 독립 홀드아웃 계산 및 실제 코드 구현은 수행하지 않았다. 저작권이 있는 유료 규격 전문을 확보했다고 주장하지 않는다. 현장 적용 전 실제 장치 선정서·공정 서비스 계약·계측 교정표를 확보해야 한다.

## 8. 이번 관점이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| ID | 우리 시뮬레이터에 반영할 변경 | 근거 URL |
|---|---|---|
| C102-P01 | PCW-C/T/D 및 도구 접속점과 공용 CHW 계통을 분리한다. | https://www.semi.org/en/standards-watch-2021Dec/revisions-to-semi-s23-published ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| C102-P02 | 양측 온도·유량·실효전력을 계측하고 시간·기구·경계·열수지 유효성을 기록한다. 저 ΔT의 불확도를 별도 관리한다. | https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf |
| C102-P03 | 시설 효율은 냉동기/펌프/탑을 합산한 같은 기간 냉량 분모로 평가한다. NEA 법적 기준은 참조이지 순간 모델 상수가 아니다. | https://www.nea.gov.sg/our-services/climate-change-energy-efficiency/energy-efficiency/industrial-sector/minimum-energy-efficiency-standards ; https://restservice.epri.com/publicdownload/TR-113499/0/Product |
| C102-P04 | 공정 SEPR 조건과 공조 IPLV 및 실제 PLR을 구별하고, Carrier A–D를 해당 경로에서만 사용한다. | https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32016R2281 ; https://eur-lex.europa.eu/eli/reg/2015/1095/2017-01-09/eng ; https://brandportal.carrier.com/m/45af115558579d17/original/30XWV-B_580_1710_TDS_SEPRHT.pdf |
| C102-P05 | 장치 맵 우선, 불충분할 때 규정용 Appendix J EIR 세트 전체를 제한적 기본값으로 채택한다. | https://www.energycodes.gov/sites/default/files/2025-01/PerfRatingMethodRefMan9012022.pdf ; https://comnet.org/index.php/modeling-guidelines/382-chillers ; https://nclose.us.com/wp-content/uploads/2024/02/ASHRAE-90.1-2022-.pdf |
| C102-P06 | ASHRAE 205 RS0001 호환 자료 계약과 출처 등급을 둔다. 임의 맵 스케일링·혼합 금지. | https://data.ashrae.org/standard205/schema.html ; https://data.ashrae.org/standard205/examples.html ; https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/205_2023_c_20240229.pdf |
| C102-P07 | 제조사별 수량·유량·온도·lift·타이머를 저장 상태와 운전 제약에 반영한다. | https://brandportal.carrier.com/m/690bd61e7fb89851/original/13474_IOM_02_2025_30XW_V_580_1710.pdf ; https://brandportal.carrier.com/m/56f052fd4727ba5b/original/13458_IOM_02_2025_30XW_254_1762.pdf ; https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf |
| C102-P08 | 공개 현장 Q/P 관계는 NREL #1/#2, IEA 집계를 우선 사용하되 추정치·집계치·실측 원자료를 구분한다. | https://www.nrel.gov/docs/fy23osti/83649.pdf ; https://bbd.labworks.org/ ; https://www.iea-dhc.org/fileadmin/documents/Annex_VIII/Final_Report_Draft_8DHC_08_04.pdf |
| C102-P09 | 국내 센서·열수지 필터 사례를 참조하되 과도구간을 별도 검증하고 누락을 공개한다. | https://doi.org/10.3390/en18112779 ; https://www.nea.gov.sg/docs/default-source/cmd-documents/energy-efficiency/requirements-and-guidelines-on-mv-for-mees_280425-3.pdf |
| C102-P10 | 시험 불확도와 예측 허용치를 분리하고 실제 정책 비용·서비스 기준에 따라 절대 kW/kWh/K의 홀드아웃 계약을 결과 전 봉인한다. | https://www.eurovent.me/wp-content/uploads/publications-files/eurovent-rec-18-3-measurement-tolerance-for-process-chillers.pdf ; https://www.iso.org/standard/79367.html ; https://www.nrel.gov/docs/fy23osti/83649.pdf |
| C102-P11 | 실제 원시 시계열과 독립 동적 시험을 확보하기 전까지 구현/정격 재현과 공정→시설 물리 검증을 별도 상태로 관리한다. | https://data.ashrae.org/standard205/examples.html ; https://www.nrel.gov/docs/fy23osti/83649.pdf ; https://www.trane.com/content/dam/trane-commercial/north-america/en/document/engineers-newsletter/ADM-APN101-EN.pdf |
