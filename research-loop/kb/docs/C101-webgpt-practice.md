---
id: C101-webgpt-practice
question_id: C101
domain: environment-energy
source: webgpt-practice
title: 압축기 부하·무부하 사이클의 비에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AIR_COMPRESSOR 행의 공정 모델·실측 연결 한계
---
# C101 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C101 — 압축공기 공급 단위당 전력 에너지: 구매 사양, 인수시험, 현장 계측 및 운영 검증

조사일: 2026-11-29. 조사 관점: 현장 실무 · 표준 · 벤더. Deep Research 미사용.

## 0. 결론과 이번 보고서의 차별점

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C101/webgpt.md (master, 읽은 파일 blob 096d9b3a91c973c00f26f5c5e4f139ce21640d35)를 확인했다. 기존 보고서가 제안한 압축기 전력–유량 맵, 부하/무부하 상태기계, 저장조 질량수지, 공급·전달·수요 경계는 유지한다. 기존 Kaeser 예시와 학술적 모델 비교를 반복하지 않고, 실제 공급자 사양과 인수시험, 2024년 산업 디지털 계측 권고, 반도체 장비 유틸리티 표준, 현장 M&V 사례로 모델의 계약과 검증을 강화한다.

**최우선 권고: 압축기 정격표를 곧바로 공장의 kWh/m³로 사용하지 말고, 개별 패키지 시험곡선 → 운전제어 → 건조·배관 → 공정 포트 계측의 네 층을 연결한다.** 전력과 전달량은 독립 계측하고, 수요를 만족했는지 함께 평가한다. 공급 효율은 유량·압력·활성 압축기 조합에 따라 달라지므로 용량·압력·전력의 동기 자료가 필요하다. 근거: Kulterer 등, 2024, IEA 4E EMSA, §6.1–6.3, https://www.iea-4e.org/wp-content/uploads/publications/2024/06/EMSA-DIG-Part_II_Technical_recommendations_final_2024_June.pdf ; ISO 11011:2013, https://www.iso.org/standard/46580.html?browse=tc .

| 판정 | 요지 |
|---|---|
| 확립된 시험·계측 원칙 | 시험 경계의 실제 전력과 동일 기준상태 유량을 비교한다. 제품 시험조건과 시스템 효율을 구별한다. |
| 통상 실무 | 정속은 부하·무부하 점, 가변속은 제품별 구간 맵; 압력과 시간 이력을 계측하여 제어 상태 및 압력 손실을 진단한다. |
| 조건부·미확정 | 가이드의 무부하 비율을 모든 압축기에 동일하게 적용하는 것, 가변속이면 항상 효율적이라는 것, 전류만으로 토출량을 정확히 재현한다는 것. |
| 증거 부족 | 특정 반도체 공장 CDA의 공정별 시간 이력·공급기 상태·계측기 교정증명서·독립 전력 관측을 모두 담은 공개 동기 원시 데이터: not found. |

근거: Atlas Copco 시험표 https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; Marshall, 2024, Compressed Air Best Practices, https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement ; Kleinhenz 등, 2013, ACEEE Summer Study on Energy Efficiency in Industry, https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2013/4_214.pdf .

가정: 전동 산업용 압축기와 공장 공기 헤더를 대상으로 한다. 반도체 CDA(clean dry air 또는 compressed dry air라는 현장 명칭)는 질소나 클린룸 공조 공기와 구분한다. 기준체적은 기존 C101의 건조공기 20 °C, 100 kPa(abs)를 유지하되, 원본의 ACFM/SCFM 정의와 계기별 기준을 변환하기 전에는 덮어쓰지 않는다. 실제 제조사 데이터의 흡입 온도·대기압·습도 기록이 공개되지 않으면 그 점은 ACFM 원단위의 시험점으로 남긴다. 30초 틱은 이하 예시이지 제조 엔진 고정 요구가 아니다. 모델과 판정 규칙은 본 보고서의 설계 제안이며, 실제 현장 검증 완료의 주장과 구별한다.

## 1. (a) 현장 공정 경계와 계측

### 1.1 표준이 요구하는 것과 현장이 실제로 하는 일

| 관측 경계 | 계측 위치 및 기록 | 분자/분모 |
|---|---|---|
| 압축기 개별 패키지 | 패키지 전원 인입, 토출 단자; 흡입 온도/절대압/습도 | 패키지 kWh / FAD 기준체적 |
| 공기 처리 전 | 수분 분리기 후·건조기 전의 적절한 습공기 계측기 | 생산 공기량 |
| 공급소 출구 | 건조·여과 후 헤더; 건조기 전력, 퍼지, 노점 | 공급소 총 kWh / 헤더 공급 기준체적 |
| 공정 포트 | 분기 유량, 압력, 온도, 요구 노점·오염 등급, 생산 모드 | 실제 공정 전달량과 품질 충족량 |
| 시설 전체 | 모든 공급소 전기 및 분기 전달량, 누설·퍼지 및 저장량 변화 | 시설 kWh / 유효 전달 기준체적 |

위는 ISO 11011 공급/전달/수요 개념과 IEA 4E의 현장 계측점을 적용한 설계안이다. IEA 4E EMSA 보고서(Konstantin Kulterer, Deyan Dimov, Peter Bennich, Roger Nordman, Maarten van Werkhoven, Rita Werle, 2024, *Digitalisation in electric motor systems – Part II: Technical recommendations for industrial end-users*, §6, 인쇄 pp.22–24)는 전원반에서 전력을 측정하고, 건조·처리 후에는 건조공기에 적합한 열식 센서를, 필요시 수분 분리 후 건조 전에는 습공기용 차압센서를 사용하도록 설명한다. 측정 범위와 원리에 따른 정확도 차이도 지적한다. URL: https://www.iea-4e.org/wp-content/uploads/publications/2024/06/EMSA-DIG-Part_II_Technical_recommendations_final_2024_June.pdf .

흡입 상태는 압축기 흡입단에서 측정하고 공정실 국소 공기 상태와 구분한다. 토출압은 패키지·헤더·공정 포트 세 위치로 분리한다. 로컬 실린더나 밸브가 필요로 하는 서비스는 공정 포트의 압력과 품질이지 압축기 토출 게이지압 자체가 아니다. 차압 필터와 압력밴드도 별도 기록한다. 근거: IEA 4E EMSA 2024 §6.2–6.3 위 URL; ISO 8573-1:2010 압축공기 오염물 순도 등급 https://www.iso.org/standard/46418.html .

### 1.2 SEMI와 공장 에너지 평가 표준의 역할을 분리

| 문헌(발행기관/연도) | 적용 범위·현장 연결 |
|---|---|
| SEMI S23-1021E2, SEMI (2021판, 2023 편집 수정) | 반도체 제조 장비가 사용하는 에너지·유틸리티·재료의 효율 분석과 측정. 공정 어댑터에 유틸리티 사용량 기록을 요구할 근거. 공개 초록이며 전문 확인 not found. https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| ISO 11011:2013 | 압축공기 시스템 에너지 평가의 공급·전달·수요 경계. https://www.iso.org/standard/46580.html?browse=tc |
| ISO 1217:2009 및 개정 | 변위식 압축기 인수시험 및 패키지 성능 맵 비교. https://www.iso.org/standard/44769.html ; https://www.iso.org/standard/66998.html |
| ISO 7183:2007 | 건조기 시험: 노점, 유량, 차압, 압축공기 손실, 전력 등. 적용 게이지압 0.5 bar 초과~16 bar 이하, 흡착·막·냉동식 등. https://www.iso.org/standard/39401.html |
| ISO 6358-1:2013, -3:2014 | 공압 부품 및 조합의 정상 유동 특성 시험/계산. 히스테리시스가 큰 부품, 내부 피드백 조절기 및 에너지를 교환하는 실린더·축압기는 -1의 일반 시험 범위에서 제외된다. https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/56616.html |
| ISO 6358-1:2013/Amd 2:2026 | 측정불확실성 평가에 대한 개정(2026-04). 본문 계산 규칙 확인 not found. https://www.iso.org/standard/88078.html |
| ISO 50006:2023, ISO 50015:2014 | EnPI·에너지 기준선(EnB) 및 에너지 성과 M&V 지침. 모델 독립 검증의 목적·기준선 기록에 적용할 참조. https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html |

SEMI Standards Watch, 2025-08, *Discussion on Energy-Saving Design of Semiconductor Equipment Based on SEMI S23* (Mige Lab 출처의 산업 해설)는 장비 에너지에서 CDA가 약 0.1–3%라고 서술하며 밸브 구동 및 불필요한 사용 억제를 언급한다. URL: https://www.semi.org/en/standards-watch-2025-aug/discussion-on-energy-saving-design-of-semiconductor-equipment-based-on-semi-s23 . 이 수치는 장비 수준의 해당 해설 예시이며, 전체 팹 공기 공급소 전력 비율도, 개별 공정의 독립 계측 분포도 아니다. 표본·계측 기준·상세 원시 데이터: not found. SEMI의 공정별 CDA 보편 L/min 값이나 공통 kWh/m³ 계수: not found. 따라서 반도체 장비 프로파일에 고정된 전력비를 박아 넣지 않는다.

IEC, VDA, VDI, ASTM, SAE 가운데 이번 질문에 직접 적용되는 **산업용 압축공기 패키지 부분부하와 개별 팹 전달량을 동시에 규정하는 공개 원문**: not found. 이들 기관에 관련 문서가 전혀 없다는 뜻이 아니다. 위 표준들은 공개 초록과 제조사 시험표에 명시된 시험법의 범위로만 인용하였다.

### 1.3 FAD와 실제 단면 유량, 흡입 상태

제조사 Atlas Copco의 CAGI 형식 시험표(예: GA7-125, 2023-10-24, p.1 Notes a)는 ISO 1217 Annex C를 따르는 패키지 토출 단자 계측 및 흡입상태 기준 ACFM임을 명시한다. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-125%20CAGI%20Data%20Sheet.pdf .

아래는 건조공기 질량 보존 및 이상기체에 따른 계산식(프로젝트 유도)이다.

$$p_{abs}=p_g+p_a,\qquad
p_{da}=p_{abs}-p_v,\qquad p_v=\phi p_{sat}(T)$$

$$
q_r=q_{act}\frac{p_{da}}{p_r}\frac{T_r}{T}
$$

| 기호 | 단위 | 의미 |
|---|---|---|
| $p_g,p_a,p_{abs}$ | Pa | 게이지압, 대기 절대압, 계측 단면 절대압 |
| $p_v,p_{da},p_{sat}$ | Pa | 수증기 분압, 건조공기 분압, 포화수증기압 |
| $T,T_r$ | K | 측정 상태 온도, 기준온도 |
| $\phi$ | 1 | 상대습도 |
| $q_{act},q_r$ | m³/s | 현장 실제 체적유량 및 공통 기준체적유량 |
| $p_r$ | Pa(abs) | 건조공기 기준압력 |

실제 압축공기 유량이 이미 기준상태로 환산되어 출력된다면 다시 절대압으로 곱하지 않는다. 현장의 계기 예시는 VPInstruments VPFlowScope M 삽입형 브로셔의 기준상태 0 °C/1013.25 mbar(DIN 1343)이고, Atlas Copco FD100 VSD 건조기 시트는 20 °C/1 bar(abs)/건조 상태를 SCFM 기준으로 명시한다. 출처: https://shop.vpinstruments.com/download/82/brochure-vpflowscope-m/1fJwGcWiHslPoF4lfY7_L1I4yQw6VUAfP/Brochure%20VPFlowScope%20M%20-%20US.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/fd-100-300-2020/fd-100-300-updated-nov-2020/FD%20100%20VSD%20-%20Oct%2028%202020.pdf . 두 기준이 같다고 가정하면 안 된다. 건조 이상기체 동일 질량에서 전자의 1 m³는 후자의 약 1.0874 m³(위 두 기준으로 직접 계산)이다. 압축기 성능시험의 정확한 습도 보정 및 응축수 보정에 대해서는 ISO/공개 DOE 시험법을 따르며 위 단순식을 그 대체 시험법으로 주장하지 않는다. https://www.law.cornell.edu/cfr/text/10/appendix-A_to_subpart_T_of_part_431 .

흡입 조건을 보존하는 필드: inlet_p_abs, inlet_T_K, inlet_RH, barometric_p, flow_basis, ref_p_abs, ref_T_K, ref_RH, meter_location, pressure_basis, gas_id. 제조사별 실제 해당 시험의 흡입상태 시간 이력: not found.

### 1.4 계측기 정확도: 제품 공차와 구별

| 공급자 사양(계측 제품) | 범위·정확도 | 현장 적용 |
|---|---|---|
| VPInstruments VPFlowScope M Thermal In-line, 웹 사양 Specifications(연도 미표기) | 1/1.5/2 inch 형식별 250/600/1000 m³/h 최대, 순방향 ±(읽음값 2%+full scale 0.3%), 역방향 5% reading, 0–16 bar(g), 0–50 °C, 1 s 로깅 | 작은 분기 또는 공정 포트 건조공기. https://shop.vpinstruments.com/product/vpflowscope-m-thermal-in-line-flow-meter/ |
| VPInstruments VPFlowScope In-line 35 bar, 매뉴얼 Specifications(2018년경 공개 문서) | 80/250/1000 m³/h 모델, 교정조건에서 전용 튜빙 포함 0.5% FSS, 미포함 5% FSS; 압력 0–35 bar(g), 1.5% FSS | 설치조건이 달라지면 계기 카탈로그의 숫자만으로 불확실성을 정할 수 없다. https://vpinstruments.com/download/4951/manual/40243/manual-35-bar.pdf |
| PJM M&V 계측 요구를 인용한 Kleinhenz 등(2013), ACEEE, p.4-2 | 해당 전력 요구에 true RMS 및 ±2% 이하 정확도, 3상 또는 동등 계측 | 해당 당시 프로그램 요구의 사례이지 모든 공장의 강제 요구는 아니다. https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2013/4_214.pdf |

FSS는 full scale span(전체 측정 범위) 기준이다. 예를 들어 첫 행의 250 m³/h 모델에서 10 m³/h를 측정하면 사양상 절대 오차 한계는 0.02×10+0.003×250=0.95 m³/h, 읽음값의 9.5%다. 200 m³/h이면 4.75 m³/h, 2.375%다. 이는 사양으로부터 계산한 예시이며 계측 불확실성의 실제 확률분포나 교정결과가 아니다. 저유량 누설 평가에는 유량계 선정이 중요하다.

실무 체크: 계측기 정확도의 기준(%reading/%FS), 배관 내경, 설치 직관부, 흐름 방향, 기체 조성, 계기 보정온도·압력, 로그 시각과 적산 방식, 교정 성적서, 센서 포화·결측·시간동기 오차를 함께 보관한다. 근거: IEA 4E 2024 §6.2 위 URL; VPInstruments 위 두 사양. 해당 제품을 사례 공장들이 실제 사용했는지와 개별 현장 교정성적서는 not found.

## 2. (b) 현장 제어의 축약식과 시뮬레이터 계약

### 2.1 에너지·유량 장부와 실전력

틱 길이 $\Delta t_k$ [s], 패키지 실전력 $P_{j,k}$ [kW], 건조기 및 기타 시설 보조전력 $P_{aux,k}$ [kW], 포트 전달유량 $q_{i,k}$ [m³(ref)/s]로 정의한다.

$$
E_W=\sum_{k\in W}(\sum_j P_{j,k}+P_{aux,k})\Delta t_k/3600
$$

$$V_{W,del}=\sum_{k\in W}\sum_i q_{i,k}\Delta t_k,\quad
SEC_W=E_W/V_{W,del}\quad[\mathrm{kWh/m^3(ref)}]$$

공정 품질 및 최소압력 조건을 모두 충족하는 동안의 전달량을 별도 합계 $V_{W,good}$로 보관한다. 서비스 분모가 0인 구간은 SEC를 undefined로 두되 전력과 누적 에너지는 빠짐없이 적산한다. $SEC_{good}=E_W/V_{W,good}$는 본 보고서의 서비스 품질 지표 제안이다. 근거: ISO 11011 https://www.iso.org/standard/46580.html?browse=tc ; IEA 4E 2024 §6.2 https://www.iea-4e.org/wp-content/uploads/publications/2024/06/EMSA-DIG-Part_II_Technical_recommendations_final_2024_June.pdf .

균형 정현파 3상의 근사 실전력은 $P=\sqrt3 V_{LL}I_L PF/1000$ kW이다. $V_{LL}$ 선간전압(V), $I_L$ 선전류(A), $PF$ 실제 역률(무차원). VFD 및 비정현파에서는 직접 실전력 측정이 우선이다. Kleinhenz 등(2013), Case 1, Table 3 및 Fig.1 부근에는 한 장비의 부하/무부하 역률 0.89/0.70과 전류 128.3/63.7 A가 제시되어 있다. 따라서 전류비만으로 전력비를 계산하면 차이가 난다. 동일 전압을 가정한 계산 예: 전류비 0.4965, 역률을 포함한 전력비 0.3905. 출처: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2013/4_214.pdf . IEA 4E §6.1도 저부하 역률의 변동에 유의한다. 공급업체 모터 정격 hp를 실전력으로 대입하지 않는다.

### 2.2 부하/무부하/정지와 저장량

정속 장비 한 대의 최소 축약형(기존 모델 유지):

$$
a=P_U/P_L,\quad x_Q=\bar q/Q_L,\quad
f_s=t_s/T_W,\quad \sum_s f_s=1
$$

$$\bar P=f_LP_L+f_UP_U+f_OP_O+f_BP_B,\quad
\bar q=f_LQ_L+f_UQ_U+f_OQ_O+f_BQ_B$$

$s$는 부하 L, 무부하 U, 정지 O, 블로다운/과도 B; $P_s$는 해당 평균 실전력 kW, $Q_s$는 토출 기준유량, $t_s$와 $T_W$는 동일 단위 시간이다. 기동에너지를 별도로 추가한다면 이미 포함된 과도구간 에너지와 중복 계상하지 않는다. 무부하/정지의 공급 유량이 0이고 과도 무시, 정지 없이 반복하는 경우에 한해 $f_L=x_Q$이며,

$$\bar P=P_L[a+(1-a)x_Q]$$

$$SEC_{pkg}=SEC_L\left[(1-a)+a/x_Q\right],\quad x_Q>0$$

이다. 위 식은 시간분율의 직접 유도이며, $SEC_L$은 전부하 단위체적 에너지다. 제조사별 전력점은 Atlas Copco 시험표 https://www.atlascopco.com/en-us/compressors/cagi-data-sheets 에서 수집한다. 제어 방법에 따라 다른 성능이라는 근거는 NREL 2021 Evaluation Protocol https://www.nrel.gov/docs/fy21osti/77820.pdf 및 현장 사례 https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement 이다.

기기별 토출용량비와 공장 수요율을 동일시하지 않는다. 부하시간비, 속도비, 정격 모터 부하율, 토출량비, 헤더 수요/전체 가용용량비는 별도 열로 저장한다. 저장조는 등온 근사에서 다음처럼 처리한다.

$$
V_R(p_{k+1}-p_k)=p_r(T_R/T_r)\Delta t_k
(\sum_j q_{j,k}-q_{del,k}-q_{leak,k}-q_{purge,k})
$$

$V_R$은 유효 저장체적 [m³], $p_k$는 저장 절대압 [Pa], $T_R$은 균일 저장온도 [K]; 모든 유량은 동일 기준 [m³(ref)/s]. 위 식은 건조 이상기체 질량보존의 유도이며, 블로다운·퍼지 유량은 해당 경계에서 한 번만 차감한다. $p_{low},p_{high}$, 제어기의 최소 운전시간/정지시간, 무부하 후 정지 타이머, 가변속 최소속도를 상태에 포함한다. 압력 이벤트가 틱 내부에서 발생하면 해당 구간을 분할하고, 최대 공급 부족은 압력·미전달량으로 남긴다. 참고: NREL https://www.nrel.gov/docs/fy21osti/77820.pdf ; 현장 저장·제어 https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement .

정확한 제조사별 기동에너지, 블로다운 시정수, 열적 저장 변화 및 제어기 펌웨어 알고리즘: not found. 제품 제로 유량 전력을 기동 또는 블로다운 전력으로 해석하지 않는다.

### 2.3 다중기기 VSD trim 제어와 공정 연결

각 VSD의 시험압력에 대해 수집한 두 인접 점 $(q_a,P_a),(q_b,P_b)$ 사이만 다음과 같이 보간한다.

$$P(q)=P_a+(P_b-P_a)(q-q_a)/(q_b-q_a)$$

$q_{min}$ 미만은 운전구간 밖이다. 정지/무부하 및 저장 상태를 이용하는 별도 제어 경로가 필요하다. $q_{max}$를 넘는 수요는 다른 압축기 또는 부족으로 연결한다. $q$와 $P$는 동일 압력과 기준상태의 시험점이다. 다음 장의 서로 다른 GA15VSDS-150/-175는 모두 102 psig 시험이므로 서로 다른 압력 시험으로 오인하면 안 된다.

Marshall(2024) 현장 감사에서는 trim VSD가 잘못된 속도 한계·압력밴드로 무부하 운전했다. 이 사례를 적용하여 단순히 VSD를 먼저 켠다는 규칙이 아니라 base/trim 가용용량, 실제 주파수 상한, 밴드, 기동 지연을 기록한다. URL: https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement .

공정 측에서는 레시피/상태별 공기 사용량을 포트 계측으로 식별한다. ISO 6358 부품의 정상 유량 특성은 배관·밸브 유량 모델의 후보이지만, 가동 실린더·피드백 조절기의 과도수요는 그 정상 특성만으로 대체하지 않는다. https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/56616.html . 수요 모델의 우선 입력은 공정별 측정 펄스 또는 상태별 유량표이며, 부품 모델은 자료가 있는 곳에만 추가한다. 공정의 비용 배분은 $E_i^{alloc}=E_{facility}V_i/\sum_i V_i$ 같은 명시적 회계 규칙으로 구현할 수 있으나, 실제 절감 가능 전력은 동일 시설 상태와 수요 조건에서 해당 공정을 변화시킨 반사실 시뮬레이션 차이 $\Delta E=E_{base}-E_{changed}$이다. 이 두 값은 별개로 출력한다(본 보고서 제안).

## 3. (c) 제조사 성능표의 수치, 계수와 유효영역

### 3.1 Atlas Copco 정속 GA7 비교: 압력에 따라 다른 SKU

아래는 Atlas Copco (2023-10-24), CAGI ROT 030.1, ISO 1217 Annex C, 공랭·단일단 스크류·10 hp, 각 PDF p.1 Items 3–13의 제조사 **preliminary data**다. 독립 시험 원시기록 not found. CAGI 양식 하단의 면책 및 참가자 시험 검증 조건을 그대로 구분한다.

| 제품 | 시험압 psig | 최대 전유량압 psig | 전부하 acfm | 전부하 kW | zero-flow kW | 표기 kW/100 acfm | 계산 $P_U/P_L$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| GA7-100 | 100 | 107 | 45.8 | 9.8 | 3.1 | 21.5 | 0.316 |
| GA7-125 | 125 | 132 | 42.6 | 10.2 | 3.0 | 23.8 | 0.294 |
| GA7-150 | 150 | 157 | 36.0 | 9.5 | 2.7 | 26.4 | 0.284 |

각 행 원문(모델별 문서):
- GA7-100: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-100%20CAGI%20Data%20Sheet.pdf
- GA7-125: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-125%20CAGI%20Data%20Sheet.pdf
- GA7-150: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-150%20CAGI%20Data%20Sheet.pdf

이 표본에 한해 무부하 전력비 약 28.4–31.6%, 전부하 비전력 21.5–26.4 kW/100 acfm. 이는 표본 세 개의 범위이지 업계 분포나 신뢰구간이 아니다. 동일 10 hp여도 패키지 입력이 다르며, 서로 다른 제품 사양을 단일 장비의 압력별 실험으로 간주하여 압력 보정계수를 식별하지 않는다. 125 psig 시트의 전부하 kW와 acfm을 나누면 23.94 kW/100 acfm으로 표기 23.8과 작은 차이가 난다. 원본 표기와 계산을 별도 보존한다. 내부 정밀도/반올림의 원래 자료는 not found.

가상의 GA7-125 운전 예: 동일 압력에서 $x_Q=0.5$, 정지 없이 L/U, 장시간 평균이면 $\bar P=6.6$ kW, 유량 21.3 acfm, 30초 적산 0.055 kWh. 같은 유량을 기준으로 정격 대비 비에너지가 $1+a=1.294$배가 된다. $x_Q=0.1$이면 3.72 kW, 4.26 acfm, 비에너지 3.647배. 실제 30초마다 해당 평균이 실현된다는 뜻은 아니며, 주기·저장량에 따라 구간 평균은 달라진다. 근거: GA7-125 시험표 위 URL, 식 §2.2의 계산.

### 3.2 가변속 실제 맵: 윤활 스크류 및 오일프리 tooth

Atlas Copco GA15VSDS-175, 2024-02-21, CAGI Annex E, 공랭 단일단 스크류, 시험압 102 psig, 20 hp. PDF p.1 Item 8, 그래프 Item 11. **페이지 이미지로 행과 열을 대조한 값**이다. URL: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/GA15VSDs-175%20102psi%20CAGI.pdf .

| acfm | kW | kW/100 acfm (원표) |
|---:|---:|---:|
| 14.5 | 3.2 | 21.8 |
| 32.3 | 5.7 | 17.6 |
| 52.6 | 9.2 | 17.5 |
| 73.2 | 13.8 | 18.8 |
| 82.5 | 16.4 | 19.8 |
| 84.0 | 16.8 | 20.0 |

최소 유량비 14.5/84=0.173, 안정 운전 선언 비전력 범위 17.5–21.8 kW/100 acfm. 제로 유량 전력 0.0 kW로 선언되지만 Note c에 따르면 Annex E의 1% 미만 조건에서 0 표기가 가능하다. 0.0은 순간 무부하 전력이 영임을 입증하지 않고, 최소유량 미만의 제어 구간을 말해주지도 않는다. 위 PDF의 그래프는 수치표의 시각화이므로 수치 입력은 Item 8을 우선한다.

오일프리 2단 tooth Atlas Copco ZT22 VSD STD-8.6 HAV, 2024-07-30, 시험압 124.7 psig, 29.5 hp, PDF p.1 Item 8–9. 원문 텍스트 추출 확인; 페이지 이미지 조회 실패. URL: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/tooth-vsd/ZT22%20VSD%20STD%20HAV%20-%208.6%20bar%20-%20125%20psi.pdf .

| acfm | kW | kW/100 acfm (원표) |
|---:|---:|---:|
| 48.9 | 13.8 | 28.2 |
| 65.2 | 16.7 | 25.6 |
| 81.4 | 20.4 | 25.0 |
| 97.7 | 24.6 | 25.1 |
| 114.0 | 28.5 | 25.0 |

제로 유량 전력 4.5 kW, 최소용량비 48.9/114=0.429, 제로 유량/최대 입력전력 4.5/28.5=0.158. GA15 예와 달리 이 제품은 제로 유량 전력이 명시되어 있다. 서로 다른 압력, 기술, 용량이므로 두 제품의 비전력을 기술 우열로 단정하지 않는다. 반도체 공기용으로 오일프리 압축기를 사용한다고 해도 포트의 ISO 8573 품질 충족 여부는 별도 측정 대상이다(https://www.iso.org/standard/46418.html).

추가 제품 소스: Atlas Copco CAGI index https://www.atlascopco.com/en-us/compressors/cagi-data-sheets . GA15VSDS-150, 2024-02-21의 Item 8은 시험압 역시 102 psig이고 12.2–104.7 acfm, 3.1–18.2 kW의 양 끝점을 가진다. URL: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/g2-7-series/GA15VSDs-150%20102psi%20CAGI.pdf . 텍스트 확인, 페이지 이미지 확인 실패로 중간 점의 행 대응은 이번 자료 등록에서 보류한다. 시험압·SKU 혼동을 막기 위해 반드시 모델 번호와 원문 Item 3을 함께 읽는다.

### 3.3 시험 허용차와 유효영역

GA7-125 및 GA15VSDS-175 데이터시트 p.1 하단에는 각각 Annex C/E의 다음 공차를 명시한다.

| 유량 범위(m³/min) | 선언 유량 허용차 | 선언 비에너지 허용차 | no-load 전력 허용차 |
|---|---:|---:|---:|
| 0.5 미만 | ±7% | ±8% | ±10% |
| 0.5–1.5 | ±6% | ±7% | ±10% |
| 1.5–15 | ±5% | ±6% | ±10% |
| 15 초과 | ±4% | ±5% | ±10% |

출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-125%20CAGI%20Data%20Sheet.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/GA15VSDs-175%20102psi%20CAGI.pdf . 범위 끝점의 공식 분류와 표준 전문은 실제 구매시험 계약에서 확인할 것. 이 공차는 계측기의 읽음 오차나 모델 검증 합격기준과 다르다. 특히 0.0 kW 선언에 상대 공차를 기계적으로 곱해 모든 운전 조건의 무부하 전력은 정확히 0이라고 판단하지 않는다. PVP 참여 및 별표 항목 조건과 실제 해당 SKU 독립 인수시험을 구분한다. https://www.cagi.org/performance-verification/ .

| 운전 조건 | 모델 판정 |
|---|---|
| 고정 압력, 알려진 시험 유량 범위 안 | 패키지 P–q 보간 사용(선언치 수준) |
| 최소유량 아래, 압축기 시퀀싱 충돌 | 명시된 제어/저장 모델 및 현장 계측 필요 |
| 다른 SKU·다른 압력·흡입온도·습도 | 측정 맵 없이는 외삽 검증 not found |
| 원심식 압축기, surge/blow-off | 위 변위식 예의 전이 not found; 해당 기종 별도 맵 필요 |
| 압력대가 크게 변하거나 열적 저장 영향이 있는 상황 | 등온·고정압 맵의 물리 정확도 검증 not found |
| 필터 막힘, 건조기 퍼지 이상, 누설, 공정 요구품질 변화 | 별도 서비스 경계와 손실 계측 |

근거: 제조사 위 시트의 시험점 및 제어 관련 Notes; ISO 1217 범위 https://www.iso.org/standard/44769.html ; Marshall 현장 사례 https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement .

### 3.4 건조기를 누락하지 않는 숫자: FD 100 VSD

Atlas Copco (2020-10-28), Refrigerant Dryer Data Sheet, REF 010 Rev 8, FD 100 VSD, p.1 Items 8–12 및 Notes. 시험조건 ISO 7183 Table 2 Option A2를 명시: 입구 압축공기 38 °C, 100 psig, 상대습도 100%, 최대 주변온도 38 °C. SCFM 기준 1 bar(abs), 20 °C, 건조. 출처: https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/fd-100-300-2020/fd-100-300-updated-nov-2020/FD%20100%20VSD%20-%20Oct%2028%202020.pdf .

| 항목 | 전유량 | 10% 유량 |
|---|---:|---:|
| 시험 SCFM | 210 | 21 |
| 출구 압력노점 °F | 39.2 | 39.2 |
| 차압 psi | 2.32 | 0.5 |
| 총 입력 kW | 1.45 | 0.74 |
| 원표 비전력 kW/100 scfm | 0.69 | 0.35 |
| 재계산 비전력 kW/100 scfm | 0.6905 | 3.5238 |

원표 Notes c의 정의 $S=100P/q$에 따르면 10% 유량에서 표기 0.35와 재계산 3.52가 약 10배 불일치한다. 저유량 원시 전력/유량이 잘못된 것인지 비전력만 오기인지 확인할 제조사 정오표 및 원시 시험 데이터: not found. 페이지 이미지 조회도 실패하여 공개 텍스트에서 확인된 값임을 표시한다. 검산 결과를 근거로 전체 제품 성능을 임의 수정하지 않고 문제 행은 공급자 확인 전까지 승인 보류한다. 이 사례는 **압축기 이외 보조기기도 유량 비례로 가정하면 안 되고, 제조사 표에 대한 단위/산술 검사가 필요하다**는 구현 근거다. 적용 조건: ISO 7183 https://www.iso.org/standard/39401.html .

## 4. (d) 공개 현장 계측 프로파일: 어디에 수치가 있고 어디에는 없는가

### 4.1 Tom Taranto(2019) 현장 시간대 분석

Tom Taranto (Data Power Services), 2019-07-01, *Use Baseline Measurements to Improve Compressed Air Supply Performance*, Compressed Air Best Practices. URL: https://www.airbestpractices.com/system-assessments/compressor-controls/use-baseline-measurements-improve-compressed-air-supply-perfo .

공개 Figure 1(일별 KPI/EnPI 시간평균표)은 100 ms 샘플/6 s 기록 기반의 시간별 집계이다. 본문에 직접 공개된 수치만 추출하였다.

| 관측 항목 | 04시 | 17시 |
|---|---:|---:|
| 공급 비전력(kW/100 scfm) | 19.1 | 30.0 |
| 공급 효율(CASE, scf/kWh) | 314.8 | 200.3 |
| 가동 용량−평균 유량(scfm) | 1212 | 1469 |

17시 토출압이 04시보다 14.7 psi 높았고, 17시에 한 압축기가 유량 없이 46 kW를 소비하는 연속 무부하 상태였다고 보고한다. 위 CASE 지표는 $6000/SP$ (SP가 kW/100 scfm일 때 scf/kWh)로 계산되므로 19.1과 30.0에서 각각 약 314.1, 200.0이며 원표의 반올림 차이를 감안한다. 이 자료는 압력·제어 상태·유량을 동시에 평가해야 함을 보여주는 실무 관측이다. Figure 2는 생산일 유형별 평균 프로파일, Figure 3 이후는 수요 분포 분석이며, 본문에 13일간 6초 간격 187,200개의 유량기록 예가 나온다. Figure 1 이미지 직접 조회는 cache miss였으므로 본문 수치만 사용하였다. 압력·유량·전력의 원시 CSV와 계기 오차, 개별 장비 시험 맵: not found.

### 4.2 Ron Marshall(2024) 플라스틱 압출 공장: 퍼지와 제어 용량 공백

Ron Marshall (Marshall Compressed Air Consulting), 2024-10-31, *Plastics Plant Audit Improves VSD Air Compressor Arrangement*, Compressed Air Best Practices. URL: https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement .

| 항목 | 공개된 관측/기록 | 원문 위치 |
|---|---|---|
| 설비 | 50 hp 정속 2대+50 hp VSD 1대, 공랭 윤활 스크류, 합계 정격 약 580 cfm @125 psi | 서두 |
| 저장 | 배관 포함 유효 약 1,600 gallon | 서두 |
| 계측 | 4주 동안 전류 기반 계산전력, 압력, 유량, 노점 기록 | Non-Traditional VSD, Fig.1 |
| 속도 설정 | 최대 요구 88 Hz인데 60 Hz로 제한 | 같은 절 |
| 감사 기간 비전력 | 건조기 퍼지 포함 28 kW/100 cfm | 같은 절 |
| 공급/수요 분리 | 생산 330 cfm, 실측 수요 250 cfm | Fig.2 |
| 고장 시 용량 | 1대 정지 중 510 cfm 피크를 충족하지 못할 수 있음 | Fig.2~3 전후 |
| 비전력 목표 | 유사 규모 약 100 psi 시스템에서 18 kW/100 cfm 이하를 감사자가 목표로 제시 | 같은 절 |

330−250=80 cfm, 공급량의 24.24%가 차이로 남는다. 해당 기사에서는 건조기 퍼지 문제를 지적하지만 이 차이를 모두 영구적 누설 또는 일정 퍼지 계수로 간주하지 않는다. 같은 시간 경계의 에너지와 유량이라는 추가 가정 하에서 $SEC_{demand}/SEC_{generated}=330/250=1.32$다. 유량 분모의 차이가 상당함을 보여주는 계산이며 기사에 직접 발표된 SEC 비율은 아니다.

28에서 18로의 약 35.7% 감소는 감사자가 제시한 개선 잠재량이지 완료된 개선의 독립 실측 결과가 아니다. Figure 1 시간 이력, Figure 2 로그, Figure 3 flow-power plot, Figure 4 노점/건조기 문제가 위치 식별 가능한 공개 그래프다. 원시 파일·동기 타임스탬프·계기 모델·계측불확실성·완료 후의 독립 측정: not found. 제어 모델의 구조 점검 및 시설 경계 반례로 유용하지만 절대 정확도 검증용 전체 입력은 부족하다.

### 4.3 Tim Tensing(2012) 실제 공장의 이벤트 수요

Tim Tensing(DirectAIR), 2012-03-05, *Plastics Processor Outsources Compressed Air as the 4th Utility*, Compressed Air Best Practices. URL: https://www.airbestpractices.com/system-assessments/compressor-controls/plastics-processor-outsources-compressed-air-4th-utility .

현장 평가 1주씩 두 번, 기본 수요 약 1250 cfm @105 psig, 최대 2957 cfm, 공압 이송 이벤트 평균 하루 8회·최장 45분. 저장조 1000 gallon 두 개. 300 hp 장비가 무부하에서 약 30% 전력을 소비했다고 서술한다. 위치: *The System Assessment Establishes a Demand Profile*, Pressure/Dew Point 그림 및 Table 2 전후. 공급자 사업 사례이므로 이익관계를 기록한다. 개별 부하의 연속 원시 이력, 기준 유량의 상세 정의, 전력 및 유량 계기의 정확도, 독립 확인: not found.

TAKT에서는 이 값들을 **실제 시험을 대신하지 않는 스트레스 시나리오의 형상**으로 사용 가능하다. 예를 들어 1250 cfm을 기반으로 2957 cfm까지의 펄스 수요를 별도 배열로 정의하되, 실제 발생 시각·형상은 공개되지 않았으므로 모의 입력이라고 표시한다. 펄스 용량, 피크 부족, 압력 회복을 검증할 수 있는 소스는 아니며 관측 파형의 수치화가 필요하다.

### 4.4 Kleinhenz 등(2013): 현장 계측과 추정값의 구별, 절감 판정의 반전

Peter Kleinhenz, John Servak, Franc Sever, Shawn Brown (Go Sustainable Energy), 2013, *Comparison of Metering and Verification Methodologies of Compressed Air Systems for Utility-Based Energy-Efficiency Programs: A Case-Study*, ACEEE Summer Study on Energy Efficiency in Industry, pp.4-1–4-12. URL: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2013/4_214.pdf .

Case 1은 전류 20초 간격으로 10일, 일부 전류 2초 간격으로 24시간 계측 후 7일씩 분석하고, 역률 및 압력을 사용해 전력을 추정했다. Figure 1 전류 로그, Tables 3–4 spot 전기 판독, Tables 5–8 에너지 집계, p.4-8 제어별 무차원 곡선(FC=유량 용량비, FP=전력비)이 공개된다. 이 사례에서 유량은 전력과 곡선으로 계산되므로 독립적인 유량-전력 검증 자료가 아니다. 원문에 다음 식이 제시된다.

$$FP_{mod}=0.30FC+0.70,\quad FP_{LU}=0.69FC+0.39,\quad
FP_{VFD}=0.85FC+0.15$$

여기서 LU를 FC=1에 대입하면 1.08이 된다. 따라서 이 식을 전부하 정규화의 보편적 물리법칙으로 채택하지 않는다. Table 6의 기종별 정격 매칭도 Tables 3–4의 spot 전력과 대조해 확인이 필요하므로 이 보고서에서는 계수 승인하지 않는다. 원래 회귀점/보정 조건 및 원시 이력은 not found.

| Case 1 분석 | 연간 절감 kWh/yr | 최대수요 감소 kW |
|---|---:|---:|
| 정규화하지 않음(Table 5/9) | 317325 | 38.4 |
| 개선 전 수요를 공통 적용(Table 7/9) | 221789 | -16.5 |
| 개선 전·후 14일 이력 공통 적용(Table 8) | 166837 | -22.0 |

수요를 맞추면 최대 전력 절감의 부호가 바뀐다. Case 3은 실제 설치 유량계가 있었던 사례로, 평균 1640 cfm(개선 전) / 2063 cfm(개선 후), 30분 최대 2953 cfm을 보고한다. Table 11/12에서 비정규화 연간 절감 570798 kWh와 수요 정규화 1325327 kWh를 비교한다. 개선 전후 평균 비전력은 약 0.24/0.16 kW/cfm. 위 숫자는 해당 연구의 계측 및 연간화/정규화 결과이고 새 시뮬레이터의 검증값은 아니다. 정확한 20초·2초 원시 기록 파일, Case 3 유량계 모델·설치 및 교정 불확실성: not found. 동일 수요를 고정한 A/B 비교의 중요성을 뒷받침하지만 실제 입력으로부터 유량을 예측해야 한다면 독립 유량계 데이터가 필요하다.

### 4.5 데이터 자산 등급과 계측불확실성

| 자료 | 데이터 유형 | 등록 판정 |
|---|---|---|
| Atlas Copco GA7 3종 p.1 | 시험 규격에 따른 선언된 정격/zero-flow | 정적 L/U 초기값, 동일 제품 독립 시험 미확보 |
| GA15VSDS-175 p.1 Item 8 | 6점 수치 맵, 이미지 대조 완료 | 해당 압력의 보간 모델 후보 |
| ZT22 VSD p.1 Item 8 | 5점 수치 맵, 텍스트 확인 | 오일프리 비교; 원시 시험/이미지 확인 not found |
| FD100 VSD p.1 | 2부하점, 시험 조건 및 차압/노점 | 저유량 비전력 불일치, 승인 보류 |
| Taranto 2019 Fig.1–2 | 공개 집계 및 현장 프로파일 | 동적 검증 후보, 원시 데이터 not found |
| Marshall 2024 Fig.1–4 | 실측 유량과 계산전력 및 노점 | 퍼지/제어 사례; 원시 데이터 not found |
| Tensing 2012 압력/노점 그림 | 실제 수요 스파이크의 집계 | 모의 입력 형상 참고, 원시 시간 이력 not found |
| Kleinhenz 등 2013 Fig.1, Tables 3–13 | 전류 로그, 계산 전력/유량, Case 3 실측 유량 집계 | M&V 검증 설계 근거; 독립 동기 원자료 not found |

각 자료의 직접 URL은 §3 및 §4 각 절에 기재하였다. 이번 검색에서 실제 공장별 입력 수요·압력·기기별 소비전력을 독립적으로 동기 계측한 다운로드 가능한 완전한 원시 CSV와 교정 성적서: not found. 기존 C101의 공개 데이터 후보를 실무 보고서에 재수록하지 않았다. 계측기 사양과 공개 데이터의 실제 계기를 임의로 연결하지 않는다.

## 5. (e) held-out 검증 사례 — 공급자 선언 보간과 실제 공장 독립 시험 구별

### 5.1 정적 공개 맵 재현 시험(제조사 선언치에 대한 pseudo-held-out)

데이터: §3.2 GA15VSDS-175, 102 psig, 공랭 VSD, 2024-02-21, Item 8. https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/GA15VSDs-175%20102psi%20CAGI.pdf .

제안 분할: 학습용 14.5, 32.3, 73.2, 84.0 acfm의 입력-전력 쌍을 사용하고 52.6, 82.5 acfm의 전력은 평가 전 봉인. 모델은 §2.3 선형 보간, 전력의 관측 단위 kW. 일정 102 psig, 원표와 동일 흡입 기준의 다음 1시간씩 두 구간을 **합성 재생**한다. 이 시트는 동적 현장 시간 이력이 아니다.

| 구간 | 입력 유량 acfm | 시간 h | 예측 kW | 원표 kW(사후 평가 열) |
|---|---:|---:|---:|---:|
| 0–1 h | 52.6 | 1 | 9.720 | 9.2 |
| 1–2 h | 82.5 | 1 | 16.383 | 16.4 |

계산: $P_{52.6}=5.7+(13.8-5.7)(52.6-32.3)/(73.2-32.3)=9.7203$ kW. $P_{82.5}=13.8+(16.8-13.8)(82.5-73.2)/(84-73.2)=16.3833$ kW. 따라서 MAE 약 0.269 kW, RMSE 약 0.368 kW, 두 구간 예측 에너지 26.104 kWh 대비 원표 합 25.6 kWh, 에너지 편차 약 +0.504 kWh(+1.97%). 동일 체적분모에서는 SEC 상대오차도 +1.97%다. 개별 최대 상대전력 오차 약 5.66%. 본 보고서가 이미 데이터를 읽은 뒤 분할을 선택했으므로 **독립적인 blind validation 성공으로 주장하지 않는다**. 또한 공개표의 허용차와 실제 시험 결과의 확률적 불확실성은 별개다. 사용 목적에 따라 사전에 모델 오차 한계를 정한 후 제3자가 새로운 제조사 점 또는 실제 인수시험을 보관해야 한다.

### 5.2 실무 동적 독립 검증 계약 — 실제 현장 4주 사례 확장

대상 후보: Marshall 2024의 3대 압축기·흡착 건조기·약 1600 gallon 저장·4주 기록. URL: https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement . 공개 그래프와 수치만으로는 동적 검증을 실행할 수 없으므로 독립 계측 재수집을 다음과 같이 구체화한다.

| 항목 | 사전 등록 계약(프로젝트 제안) |
|---|---|
| 보정 자료 | 개별 압축기 인수시험/spot test, 별도의 첫 3주 중 정상·무부하·피크 상태, 건조기 전력·퍼지·저장 체적 및 압력밴드. |
| 평가 구간 | 연속된 마지막 7일을 날짜와 UTC offset으로 사전 고정. 특정 이벤트 누락 방지를 위해 근무일/주말, 피크, 기기 교대가 있는지 관측 출력의 개방 없이 입력에서 점검. |
| 입력 이력 | 1초~6초 동기 기록으로 공정/건조 후 헤더의 실제 수요 유량, 흡입 절대압·온도·습도, 설정 압력과 각 기기 가용성, 초기 저장 압력·온도, 최초 제어 상태/타이머, 공급 노점 목표. 1~6초는 권고 샘플링 예시이며 타사 시스템의 의무 규격이 아니다. Taranto의 1–10초 권고 및 6초 사례를 참조. |
| 은닉 관측 | 독립 전력계의 기기별/시설 kW·kWh, 생산 및 전달 유량, 헤더·공정 포트 압력, 노점·품질과 미충족 이벤트. 단, 수요로 제공된 동일 유량은 다시 예측 성공으로 인정하지 않는다. |
| 조건부 검증 | 실제 압력을 입력으로 준 모델은 전력·에너지만 검증한다. |
| 결합 검증 | 실제 압력은 은닉하고 설정 및 초기값만 입력하여 압력·모드·전력·전달량 예측. 입력 경계와 관측 경계를 각각 고정한다. |
| 시간 합산 | 내부 제어 이벤트 계산은 원래 샘플보다 충분히 세분화하고, 결과를 실제 기록창으로 적산/평균한 뒤 비교한다. 30초 외부 틱을 사용한다면 내부 사건을 버리지 않는다. |
| 현재 실행 가능 여부 | 원시 CSV 및 계기 교정, 초기 상태, 별도 시험 맵 not found. 따라서 아직 검증 미실행. |

계측 방식 근거: https://www.iea-4e.org/wp-content/uploads/publications/2024/06/EMSA-DIG-Part_II_Technical_recommendations_final_2024_June.pdf ; https://www.airbestpractices.com/system-assessments/compressor-controls/use-baseline-measurements-improve-compressed-air-supply-perfo ; ISO 50015 https://www.iso.org/standard/60043.html . 전력에서 역추정한 유량을 입력으로 사용하는 방식의 주의 근거: https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2013/4_214.pdf .

실제 검증의 전력, 에너지, 압력 및 서비스 오차(프로젝트 정의):

$$
e_i=\hat y_i-y_i,\quad MAE=\frac{1}{n}\sum|e_i|,
\quad RMSE=\sqrt{\frac1n\sum e_i^2}
$$

$$
e_E=\hat E-E\ [\mathrm{kWh}],\quad
r_E=100e_E/E\ [\%],\quad
e_{SEC}=\widehat{SEC}-SEC\ [\mathrm{kWh/m^3(ref)}]
$$

$n$은 같은 길이의 유효 계측창 수, $y_i,\hat y_i$는 관측/예측 평균 전력(kW) 또는 압력(bar), $E>0$은 동일 창 측정 에너지. 서비스 미달 시간은 $D=\sum_i \Delta t_i 1[p_{port,i}<p_{required,i}]/60$ min, 미전달량은 $\sum_i (q_{req,i}-q_{del,i})_+\Delta t_i$ m³(ref); 여기서 $(z)_+=\max(z,0)$이다. 압력 및 유량 조건이 독립적으로 평가되어야 한다. 유량 0 근처에서 순간 SEC의 상대오차는 정의가 불안정하므로 적산 kWh와 유량 절대오차를 우선한다.

### 5.3 사전 허용오차와 불확실성 계산 — 구매 공차에서 자동 유도하지 않음

ISO 50006:2023(EnPI/EnB) 및 ISO 50015:2014(M&V)의 공개 범위에 맞춰 사용 목적과 기준선을 먼저 정한다. https://www.iso.org/standard/79367.html ; https://www.iso.org/standard/60043.html . 구체적인 아래 통과기준은 이 표준의 의무 수치가 아닌 제안이다.

1. 사용자와 평가자가 실제 의사결정의 최소 의미 있는 에너지 차이, 공정 최소 압력, 허용 서비스 중단량을 정한다.
2. 독립 계측기의 불확실성, 계측창 동기 오차, 기기맵 및 초기 상태 불확실성을 별도로 정한다.
3. 입력 열, 맵/제어 버전, 시간창, 유량 기준, 학습/평가 분리, 결측처리, 계산 수렴 기준과 판정식을 봉인하고 결과를 열지 않는다.
4. 허용한계는 위 응용 요구로 설정한다. 예를 들어 시설 에너지/SEC 상대오차 5%, 압력 RMSE 0.2 bar라는 가상의 계약을 쓸 수 있으나 사용자 요구 및 계측능력 없이 채택하지 않는다. 실제 TAKT와 팹의 요구 허용오차: not found.
5. $U_{diff}$가 확대불확실성(해당 지표와 동일 단위), $T_{app}$가 응용 허용한계라면 $|e|+U_{diff}\le T_{app}$일 때 pass, $|e|-U_{diff}>T_{app}$일 때 fail, 그 외 inconclusive로 하는 보수적 판정 제안. 표준이 이 유일한 수식을 지정했다고 주장하지 않는다.

비에너지 $S=E/V$에 대한 1차 불확실성 전파는

$$
u_S^2\approx\frac{u_E^2}{V^2}+
\frac{E^2u_V^2}{V^4}-
\frac{2E}{V^3}\operatorname{Cov}(E,V)
$$

이다. $u_E$ 표준불확실성(kWh), $u_V$ 표준불확실성(m³(ref)), 공분산 단위 kWh·m³(ref), $u_S$ 단위 kWh/m³(ref). 이는 비율의 편미분을 이용한 유도이며 JCGM 100:2008 일반 원칙 참조 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e . 제품 허용차나 계기 최대 허용오차를 그대로 표준편차로 사용하지 않는다. 전력과 유량의 동일 계측 파이프라인이 만들어내는 상관도 고려한다. 불확실성이 커서 응용 허용한계를 분간 못 하면 계측을 개선한다.

## 6. 현장 실무와 학술적 모델의 간극 및 구현 우선순위

| 실무에서 확인된 문제 | 시뮬레이터에 추가할 계약 |
|---|---|
| 동일 명목 hp, 다른 시험압력 및 패키지 효율 | 제품 SKU, 자료판, 시험압력, 최소/최대 유량, 원본 표 값을 키로 맵 등록 |
| VSD zero-flow 0.0과 실제 무부하 운전의 차이 | 선언치의 시험 정의, 정지/운전 중 무부하, 과도 분리 |
| 건조기 퍼지 및 전력이 시설 SEC를 변경 | 패키지 생산과 포트 전달을 각각 적산, 손실 및 보조전력 분리 |
| 계산된 유량·전력의 순환 검증 | 관측 원본의 생성경로(직접 계측/간접 추정/제조사 선언/계산)를 명시 |
| 실제 교대·펄스·생산 변경 | 수요 이력 고정 A/B, 일별 유형 분리, 초기/말 저장 및 가용성 기록 |
| 계측기 설치·교정 및 유량 기준 차이 | 측정 위치, 단위기준, 정확도 함수, 교정 증명, 데이터 품질 flag |
| 표의 산술 불일치 | 원본 표/계산/차이/승인 상태 분리, 자동 dimensional check |

근거: Atlas Copco index https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; FD100 시험표 https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/fd-100-300-2020/fd-100-300-updated-nov-2020/FD%20100%20VSD%20-%20Oct%2028%202020.pdf ; Marshall 2024 https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement ; Kleinhenz 등 2013 https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2013/4_214.pdf ; IEA 4E 2024 https://www.iea-4e.org/wp-content/uploads/publications/2024/06/EMSA-DIG-Part_II_Technical_recommendations_final_2024_June.pdf .

구현 제안: 1단계에는 sourceURL, locator, evidenceType, rawValue, normalizedValue, testConditions, validityRange를 포함한 성능 맵 저장소와 전력/유량 장부를 추가한다. 2단계에는 유효 저장용량 및 제어 상태기계, 기동/정지 타이머, trim/base 제어를 넣는다. 3단계에는 ISO 7183 기반 건조기 성능/퍼지와 ISO 6358 기반 적용 가능한 부품 특성 및 공정 포트 서비스 계약을 연결한다. 4단계는 독립 계측 재생으로 검증한다. 단순 상수 SEC는 초기 계획 또는 동일 수요·압력·제어·품질 구간에서의 집계값으로만 제공한다. 공통 엔진 상태 저장 시 저장질량, 온도, 제어상태·타이머와 계측창 장부까지 보존한다. 이는 프로젝트 설계 제안이며 외부 표준이 특정 소프트웨어 구조를 요구하는 것은 아니다.

## 7. 조사 제한 및 명시적 결정

- 기존 보고서의 전체 내용을 GitHub로 확인하고 기존 소스 목록을 추출하여 신규 실무 자료를 우선했다. 기존 ISO/DOE/NREL 근거는 공통 정의에 한해 재인용했다.
- GA15VSDS-175 PDF 페이지 이미지를 확인했다. 다른 일부 PDF(IEA, GA7, ZT22, GA15VSDS-150, FD100, ACEEE)의 스크린샷 조회는 cache miss/internal error로 실패했고 공개 텍스트와 표로 확인하였다. Taranto Fig.1 이미지도 접근 실패했다. 그림 좌표를 수치화한 것처럼 주장하지 않는다.
- ISO/SEMI 유료 전문, 원시 제조사 시험 로그, 특정 모델의 PVP 개별 시험성적서, 현장 동기 원시 파일과 교정 증명: not found.
- 제품 맵의 정적 재현 시험은 공개값을 이미 확인했으므로 진정한 held-out 또는 blind 검증이 아니다. 실제 독립 동적 검증 실행: not found.
- 참조상태 20 °C/100 kPa(abs), 등온 저장조, 구간선형 보간, 7일 평가창과 예시 오차한계 및 데이터 등급은 기존 C101과 이번 조사의 명시적 설계 선택이며 사용자 채택 전 검토 사항이다.
- FD100 표의 10% 유량점 비전력 불일치는 공개 텍스트를 이용한 검산이며 이미지 확인과 제조사 정오표는 not found. 문제행은 원본 그대로 보존하고 승인 보류하였다.
- 현장 기사 수치는 현장 경험·벤더/컨설턴트 발표이고 전체 업계의 대표 분포나 독립 검증 결과가 아니다. SEMI 산업 해설의 에너지 비율 역시 표본 원시자료가 없어 설계 기본값으로 쓰지 않는다.

## 8. 이 관점이 우리 사례에 바꾸는 것 → 근거 URL (최종표)

| ID | 우리 사례에 바꾸는 것 | 근거 URL |
|---|---|---|
| C101-P01 | 반도체 공정은 SEMI S23에 맞춰 유틸리티 사용량을 기록하고 시설 측 SEC와 분리 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://www.iso.org/standard/46580.html?browse=tc |
| C101-P02 | 습공기 생산계와 건조 후 헤더계 및 포트계 분리, 독립 실전력 계측 | https://www.iea-4e.org/wp-content/uploads/publications/2024/06/EMSA-DIG-Part_II_Technical_recommendations_final_2024_June.pdf ; https://shop.vpinstruments.com/product/vpflowscope-m-thermal-in-line-flow-meter/ |
| C101-P03 | FAD/ACFM/SCFM의 원본 기준·압력 단위 및 계기 기준상태 보존 | https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/ga5-11/GA7-125%20CAGI%20Data%20Sheet.pdf ; https://shop.vpinstruments.com/download/82/brochure-vpflowscope-m/1fJwGcWiHslPoF4lfY7_L1I4yQw6VUAfP/Brochure%20VPFlowScope%20M%20-%20US.pdf |
| C101-P04 | 정속 무부하 비율을 제품별로, 가변속은 최소/최대 용량과 시험압력별 맵으로 관리 | https://www.atlascopco.com/en-us/compressors/cagi-data-sheets ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/2024-updates/GA15VSDs-175%20102psi%20CAGI.pdf ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/tooth-vsd/ZT22%20VSD%20STD%20HAV%20-%208.6%20bar%20-%20125%20psi.pdf |
| C101-P05 | 건조기 차압·노점·전력·퍼지 모델을 공급소 경계에 연결, 제조사 표 검산 | https://www.iso.org/standard/39401.html ; https://www.atlascopco.com/content/dam/atlas-copco/local-countries/united-states/documents/cagi-data-sheets/fd-100-300-2020/fd-100-300-updated-nov-2020/FD%20100%20VSD%20-%20Oct%2028%202020.pdf |
| C101-P06 | 공압 부품 정상 유량과 실린더/조절기 과도를 구분 | https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/56616.html ; https://www.iso.org/standard/88078.html |
| C101-P07 | 저장·base/trim·가용성·주파수 제한·퍼지의 상태 이벤트 반영 | https://www.airbestpractices.com/industries/plastics/plastics-plant-audit-improves-vsd-air-compressor-arrangement |
| C101-P08 | 수요 스파이크와 무부하 지속을 스트레스 시험에 포함, 실제 이력과 합성 이력 구분 | https://www.airbestpractices.com/system-assessments/compressor-controls/plastics-processor-outsources-compressed-air-4th-utility ; https://www.airbestpractices.com/system-assessments/compressor-controls/use-baseline-measurements-improve-compressed-air-supply-perfo |
| C101-P09 | 동일 수요 A/B 및 독립 유량 측정; 평균 에너지와 피크 전력 별도 판단 | https://www.aceee.org/wp-content/uploads/proceedings-1980-2020/2013/4_214.pdf ; https://www.iso.org/standard/79367.html |
| C101-P10 | 현장 로그의 원시성·계측 불확실성·사전 허용오차·독립 검증 결과를 모두 구분해 승인 | https://www.iso.org/standard/60043.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://www.iea-4e.org/wp-content/uploads/publications/2024/06/EMSA-DIG-Part_II_Technical_recommendations_final_2024_June.pdf |
