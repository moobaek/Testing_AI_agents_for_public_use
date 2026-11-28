---
id: C103-webgpt-practice
question_id: C103
domain: environment-energy
source: webgpt-practice
title: 배기 세정기의 제거율과 압력손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — EXHAUST_SCRUBBER 행의 공정 모델·실측 연결 한계
---
# C103 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C103 보완 연구 — 습식 배기 스크러버의 현장 계측, 벤더 성능지도, 운전 보증 및 시설 에너지

조사일: 2026-11-29. 조사 방법: 일반 웹 검색과 원문 열람. Deep Research 미사용.

## 0. 결론: 현장에서는 제거율 하나가 아니라 장치의 운전 보증 범위를 인수한다

기존 총론을 GitHub에서 열어 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C103/webgpt.md (master, blob 697bb7506b45586e3d5eafa6071e80aa7ca02650). EPA 비용 매뉴얼, Onda, Le 등의 허니컴 논문, 기존 EPA 현장시험, NIST/ASME 검증론은 그 보고서에 있으므로 다시 광범위하게 정리하지 않는다. 이번 문서는 **표준이 규정하는 측정 경계, 실제 장치의 인수 조건, 패킹 선정표, 설치된 팬 시험, 공개 현장 시험기록**에 집중한다.

**채택 권고:** 장치별 종별 HTU(전달단위 높이) 또는 총괄 전달계수 지도 + 세정액의 유효 용량과 오염물 저장량 + 패킹 및 미스트 제거기의 저항 지도 + 팬의 실제 운전점 및 전력계 모델. 각 지도에는 측정 조건, 단위, 불확도, 유효 영역, 출처, 버전을 붙인다. 공정의 배기 수요, 실제 전달 유량, 오염물 제거, 최종 배출 및 시설의 전력은 서로 다른 관측값이다. 아래 조합은 프로젝트의 설계 제안이지 표준기관이 인증한 단일 모델이 아니다. 근거: VDI 흡수 지침 https://www.vdi.de/en/home/vdi-standards/details/vdi-3679-blatt-2-wet-separators-waste-gas-cleaning-by-absorption-scrubbers ; Raschig USA 패킹 기술자료 https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf ; SEMI S6 https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment ; AMCA 설치 팬 시험 https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html .

판정 기호: **확립** = 물질·에너지 수지, 정의, 해당 시험에서 확인된 관측 또는 표준 공개 범위; **관행** = 설계·인수·모니터링에 실제 사용하는 방법이나 특정 벤더의 선택; **조건부/미확립** = 일반화, 홍보 수치, 특정 장치의 미공개 성능 또는 독립 검증되지 않은 추정. **제안** = 우리 시뮬레이터의 구현·판정 계약. not found는 이번 공개 검색과 접근 범위 내에서 확인하지 못했다는 뜻이지 해당 자료가 세상에 없다는 뜻이 아니다.

가정: 우선 수용성 가스상 오염물의 충전형 습식 흡수기, 국소 배기와 중앙 시설이 연결된 구조를 대상으로 한다. 산성 가스와 NH3는 별도 종·액체 조건으로 등록한다. 실제 자산의 기하, 레시피별 부하, 인수 시험 계약, 법적 적용 조항은 제공되지 않았다(not found). 입자·미스트 포집, PFC 열분해·플라즈마 분해, 응급 처리 및 안전 인증은 별도 모델/업무이다. 반도체뿐 아니라 다른 공장에서 사용할 수 있도록 인터페이스는 공유하되 계수를 공유하지 않는다.

## 1. 현장 표준 지형: 무엇을 보증하고 무엇을 보증하지 않는가

| 문서/발행기관·연도 | 확인한 범위와 실무적 의미 | 모델에 관한 판정 | 원문 URL |
|---|---|---|---|
| SEMI S6-0618, SEMI, 2018 | 반도체 제조장비의 배기 환기 EHS 성능 기준과 시험 지침. 시설 배기에 연결되는 장비의 포집 및 전달 성능과 관계됨. | 장비의 요구 배기와 시설이 전달한 실제 배기를 구분. 스크러버 HTU 또는 특정 팬 효율을 규정하는 문서가 아님. | https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment |
| SEMI F5-1101, SEMI, 2001 | 기체상 배출물 취급 지침. 발생원 및 최종 처리, 배출물 계통의 구분을 다룸. 공식 페이지상 inactive이나 사용 가능한 상태. | 공정별 배기 종류 및 PoU/중앙 처리 topology 등록 근거. 활성 최신 강제 규격으로 취급하지 않음. | https://store-us.semi.org/products/f00500-semi-f5-guide-for-gaseous-effluent-handling |
| SEMI S23-1021E2, SEMI, 2021/2023 편집수정 | 장비의 에너지·유틸리티·재료 절약, 운전 상태별 소비량 및 에너지 등가 보고. 공개 상품 페이지에 Eq. R2-22 정정 명시. | tool 유틸리티 수요와 계측된 시설 전력/에너지 환산을 분리. 원문 식·수치 계수 전체는 not found. | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment |
| VDI 3679 Blatt 2, VDI/DIN, 2014-07 | 기체 오염물 습식 흡수, 흡수액 사후 처리 및 생산 공정과 배기 처리 간 연계. | 직접 관련도가 높은 산업 설계 지침. 액체 처리까지 경계를 확장. 53쪽 유료 전문의 개별 수식 및 허용범위는 not found. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3679-blatt-2-wet-separators-waste-gas-cleaning-by-absorption-scrubbers ; https://www.dinmedia.de/en/technical-rule/vdi-3679-blatt-2/199134807 |
| ISO 16911-1:2013, ISO | 고정 배출원의 축방향 유속·체적유량 주기 측정, 추적성 및 측정 불확도. 제2판은 별도 개발/발행 상태 확인 필요. | 단면 평균 실제 유량과 기준 상태 유량을 함께 보존. 스크러버 차압계를 유량계로 간주하지 않음. | https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/79/57947.html ; https://www.iso.org/standard/85707.html |
| EN 15259, 영국 Environment Agency(EA) 공개 측정 위치 지침 | 측정 단면, 대표성, 접근구, 트래버스 및 균질성 확인. | 굴뚝/덕트의 임의 한 점 농도를 단면 평균으로 사용하지 않음. | https://www.gov.uk/government/publications/monitoring-stack-emissions-measurement-locations/monitoring-stack-emissions-measurement-locations |
| ISO 14956:2002, ISO | 측정법이 요구 측정불확도를 충족하는지 평가. | 모델 정확도 목표보다 불확도가 큰 시험을 검증 완료로 선언하지 않음. | https://www.iso.org/standard/26036.html |
| ISO 5801:2017 및 Amd 1:2025, ISO | 표준화된 공기 통로에서 팬 성능시험. | 벤더 시험곡선 출처를 기록. 설치 상태의 성능은 별도 검증. | https://www.iso.org/standard/56517.html |
| AMCA Publication 203-90 (R2011), AMCA | 설치된 팬 계통의 현장 성능 측정. | 실험실 팬 곡선을 현장 설치 곡선과 대조. | https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html |
| ISO 12759-6:2024, ISO | 팬 효율 분류의 적용 범위와 에너지 성능. 공개 설명상 정압 공기동력 125 W 초과 또는 유량 2 m³/s 초과 등 해당 범위. | 해당 판본 및 장치 적용 범위를 확인한 후 분류를 사용. 운전점 실전력을 효율 등급으로 대체하지 않음. | https://www.iso.org/standard/83063.html |
| IEC 61557-12:2018+A1:2021, IEC | 산업/상업 전력계측·감시 장치(PMD)의 성능 요구. | VFD 전원측의 실제 유효전력·전력량을 기록할 장치의 규격 후보. 개별 기기의 정확도는 데이터시트/교정서 확인. | https://webstore.iec.ch/en/publication/69019 |
| EU 2022/2427, 유럽위원회, 2022 | 화학 산업의 공통 폐가스 관리·처리 BAT 결론. 흡수 등 처리기술. | 해당 산업의 환경 운영 근거이지 모든 반도체 공장에 동일 법적 의무를 부과하는 근거가 아님. | https://eur-lex.europa.eu/eli/dec_impl/2022/2427/oj |
| 대기오염공정시험기준, 국립환경과학원 고시 2026-17 | 한국의 배출원 시험 방법에 대한 현지 기준 후보. | 실제 공장·화학종에 적용하는 세부 시험번호, 허가 조건, 개정된 별표의 완전한 대조는 not found. | https://www.law.go.kr/admRulInfoP.do?admRulSeq=2100000281328 |

확인 한계: 위 ISO/SEMI/VDI/IEC 유료 표준은 공개 공식 설명을 확인했다. 유료 전문을 읽은 것으로 간주하지 않는다. SAE, VDA, ASTM에서 이 문제의 범용 HTU/팬 소비계수와 함께 단일 이산시간 모델을 규정한 직접적 근거는 이번 범위에서 not found. 법적 배출 허용치와 프로젝트의 모델 정확도 허용치는 다른 값이다.

### 1.1 시설 유틸리티를 실제 전력으로 연결하는 반도체 업계 자료

IEEE IRDS ESSF, 2024, *Tools and Key Components White Paper*, Appendix IV, Exhaust Models from IRDS Energy Model (Figure 19). 기존 SEMI S23 배기 에너지 환산을 배기 종류별로 세분화할 필요를 제시한다. 일반배기와 산/알칼리/유기물/입자 계통을 구분하는 방향이다. 이는 로드맵의 모델·추정이며 특정 팹에서의 공정별 실측 배기 전력 회귀계수가 아니다. 그림 19의 세부 ECF 수치 원자료는 PDF 이미지 접근 실패로 not found. 출처: https://irds.ieee.org/images/files/pdf/2024/2024IRDS_ESHS-ESSF_Tools_and_Key_Components_White_Paper.pdf .

**프로젝트 제안:** 실제 전기 계측이 없을 때만 ECF(electricity conversion factor)로 추정한 유틸리티 에너지를 별도 열에 기록한다. ECF가 kWh/m³이면 $E_{est}=\int Q\,dt\cdot ECF$, 단 $Q$는 ECF가 정의한 온도·압력·습도 기준 및 처리 경계와 동일해야 한다. 단위가 kWh/(m³/h) 등 다른 규약이면 그대로 사용할 수 없다. 스크러버/팬의 실전력이 이미 합산된 시설 경계에서 같은 처리에 ECF를 추가하여 중복 집계하지 않는다. 보충공기 냉각·가열, 별도 순환 펌프, 폐액 처리에 대해서는 ECF의 포함 항목을 확인한다. 근거: 위 IRDS 및 SEMI S23 공식 설명 https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment .

## 2. (a) 현장 계측 경계와 인수 시험용 입력 계약

### 2.1 계측 포인트

다음 표는 표준과 공개 시험 기록에 기반한 프로젝트 측정 계획이다. 태그명 및 센서 배치는 실제 자산 도면에 맞춰 확정한다. S6의 장비 경계, ISO 16911, EN 15259, AMCA 203 참고.

| 위치 | 측정/기록 | 단위와 분모 | 역할 |
|---|---|---|---|
| 각 공정 장비 배기 포트 | 레시피/운전 상태, 요구 유량 $Q_{req,j}$, 전달 유량 $Q_j$, 정압 | actual m³/s, Pa(g) | 장비가 받은 서비스. 포집 부족 별도 상태 |
| 분기 합류부 전후 | 종별 유입 농도와 실제 유량, T, p, 수분, 덕트·댐퍼 상태 | ppmv wet/dry, mg/기준 m³, K, Pa(abs) | 혼합 및 질량 유량 수지 |
| 스크러버 입구/출구 | 독립적으로 계측한 두 유량과 농도, 같은 구간의 시료 수집 | m³/s, mg/m³ 또는 mol/m³ | 희석과 실제 제거의 구분 |
| 충전층, 미스트 제거기, 전체 장치 | 각 경계 전후 정압탭 차이 | Pa | 막힘/유량변동 분리. 팬 총압과 혼동 금지 |
| 액체 분배기 전, 순환 배관 | 순환 유량 $Q_L$, 노즐 압력, 액체 T, 펌프 속도 | m³/s, Pa, K | 실제 액막 공급 |
| 탱크와 유입/배출 배관 | 수위, pH, 전도도, 용존종·적정량, 보충수, 약품, 블로다운, 액적 유실 | m³, mol/m³, mol-eq, m³/s | 용액 수지 및 한계 |
| 팬 및 시설 분전반 | 흡입/토출 압력, 회전속도, 총 실제 유량, 입력 유효전력, 적산 전력량 | Pa, rpm, m³/s, kW, kWh | 설치 팬 운전점 및 시설 전력 |
| 순환펌프/보조부하 | 전력량, 유량, 양정 | kWh, m³/s, m-liquid | 시설 계정에 한 번만 합산 |

출처: https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment ; https://www.gov.uk/government/publications/monitoring-stack-emissions-measurement-locations/monitoring-stack-emissions-measurement-locations ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control .

유량은 단면 적분 $Q=\int_A u_n dA$ [m³/s]이다. $A$는 단면적 [m²], $u_n$은 단면 법선 속도 [m/s]. 가스가 희석 이상기체이고 $y_i$가 습기 포함 몰분율이면 $C_i=py_i/(RT)$ [mol/m³], $\dot n_i=QC_i$ [mol/s]. $p$ [Pa abs], $T$ [K], $R$ [Pa·m³/(mol·K)]. 습기 분율 $w$에 대해 동일 건가스 몰 유량의 기준 유량은 $Q_{d,r}=Q(1-w)(p/p_r)(T_r/T)$. 기준 상태 $(p_r,T_r)$를 별도 저장한다. 이는 정의와 이상기체 수지로부터의 유도이다. 근거(측정 방법): https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/79/57947.html ; https://www.gov.uk/government/publications/monitoring-stack-emissions-measurement-locations/monitoring-stack-emissions-measurement-locations .

공정 수요가 실제로 제공되었는지의 지표를 $D_j=\max(0,Q_{req,j}-Q_j)$ [m³/s]로 제안한다. 누적 부족량은 $\sum D_j\Delta t$ [m³]이다. 단, 유량 조건 하나가 안전한 포집 전체를 보증하지 않는다. SEMI S6에 따른 자산별 포집 시험 자료를 별도 등록한다. 출처: https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment .

### 2.2 어떤 센서를 구매했는지보다 설치된 계측의 불확도가 중요하다

Endress+Hauser의 Promag W 400 전자유량계 공개 사양은 표준 체적유량 최대 측정오차를 ±0.5% of reading ±1 mm/s, 선택 사양을 ±0.2% ±2 mm/s로 제시한다. 이는 전도성 액체에 대한 특정 제품 예시이며 실제 산/알칼리 세정액과 접촉부 재질·온도·만관 조건을 확인해야 한다. 출처: https://www.in.endress.com/en/field-instruments-overview/flow-measurement-product-overview/electromagnetic-flowmeter-promag-w400-5w4c .

예를 들어 표준 사양을 보수적으로 합산하면 속도 $v=1$ m/s일 때 상대 오차 한계 $0.005+0.001/v=0.006$ (0.6%), $v=0.1$ m/s이면 1.5%이다. 이는 명시된 사양으로부터의 계산 예시, 교정 성적서의 확장불확도나 현장 액체 유량의 실제 오차는 아니다. 저유량 부분에서 측정 능력을 따로 확인하는 이유이다.

차압 채널에는 설치 높이, 양압/음압 방향, 측정 호스의 응축/침전, 영점, 범위, 응답시간, 교정 주기를 메타데이터로 지정한다(제안). 수주 높이 차에 따른 정수압 오차는 $\rho_L g\Delta h$이다. 물 밀도를 1000 kg/m³, $g=9.81$ m/s²로 둔 계산 예시에서 1 mm의 높이 차이는 약 9.81 Pa이다. 저차압 장치에서 작은 설치 편차도 중요하다. 실제 현장 압력계의 모델/교정서 및 전체 측정 불확도는 not found. 아래 Agrico 실측에서 수주 마노미터가 쓰였다는 근거: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT .

전기 입력은 계측된 유효전력으로 기록한다. 전류(A)만 가지고 kW를 확정하지 않는다. 전압·역률·파형 및 적절한 전력 측정기를 갖춰야 한다. VFD의 전원측에서 계측하면 포함된 드라이브·모터·팬 경계를 명시할 수 있다. IEC 61557-12의 공개 적용 범위: https://webstore.iec.ch/en/publication/69019 .

### 2.3 배출 시험에서 실제로 사용하는 측정 불확도 수준

영국 EA의 periodic monitoring 지침은 방법과 배출허용치(ELV)에 대응하는 최대 확장불확도를 공표한다. 아래는 모델 허용오차가 아니라 해당 지침의 규제 측정 품질 기준 예시이다. 구체적 적용은 표의 방법과 해당 허가에 따른다.

| 물질/방법 | EA 최대 불확도 예시 | 분모/주의 |
|---|---:|---|
| gaseous chlorides as HCl, EN 1911 | 30% | 규제 측정 기준 |
| HCl, EN 16429 | 20% 또는 ELV가 5 mg/m³ 미만일 때 1 mg/m³ | 저농도 절대 기준 존재 |
| HF, CEN/TS 17340 | 30% 또는 ELV가 2 mg/m³ 미만일 때 0.6 mg/m³ | 동일 |
| NH3, EN ISO 21877 | 20% | 해당 방법 |
| SO2, EN 14791 | 20% | 해당 방법 |
| SO2, CEN/TS 17021 | 15% | 해당 방법 |

표 출처: Environment Agency, *Monitoring stack emissions: maximum uncertainty values for periodic monitoring*, 공개 지침 https://www.gov.uk/guidance/monitoring-stack-emissions-maximum-uncertainty-values-for-periodic-monitoring ; 시험법 설명 https://www.gov.uk/government/publications/monitoring-stack-emissions-techniques-and-standards-for-periodic-monitoring/monitoring-stack-emissions-techniques-and-standards-for-periodic-monitoring . 이 표로 개별 실측의 오차를 역으로 부여하는 것은 금지한다.

ISO 16911-1 공개 설명에 나오는 20 m/s 조건의 유속 방법별 불확도 수준 1–10% 역시 보편적인 스크러버의 유량 정확도가 아니다. 출처: https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/79/57947.html . 시험 전에 실제 장치 범위와 기준 관측값을 결정한다(ISO 14956: https://www.iso.org/standard/26036.html ).

### 2.4 규제 시험은 운전 한계를 경험적으로 확립한다

미국 40 CFR §63.2262(r)의 특정 목질제품 제조시설 습식 스크러버 사례는 적합한 성능시험 3회에서 액체 유량의 최소 15분 값들을 평균하여 최소 운전값을 정한다. 입자 제거에서는 차압을, HCl 처리에서는 배출 세정액 pH를 같은 방식으로 별도 관리하며, 조건을 변경하려면 규정에 따른 재시험을 통해 범위를 설정하는 구조이다. 출처: https://www.law.cornell.edu/cfr/text/40/63.2262 .

이 사례를 참고한 **제안**: 우리 장치에도 시험으로 확인한 조건집합을 자산별 등록하고, 농도·액체 유량·차압·화학 상태·경보의 적합성을 함께 판정한다. 특정 미국 업종 규정의 숫자를 국내 반도체 설비의 안전 기준이나 15분 틱 요구로 그대로 옮기지 않는다. 안전 인터록은 검증된 설비의 안전 요구 및 허가에 따라 별도 구성한다.

## 3. (b) 구현용 축약식: 벤더 설계자료를 데이터 모델로 변환

### 3.1 기본 모델과 보존식

확립된 흡수 구동력에서 기체 농도 $C_i$ [mol/m³-gas], 평형농도 $C_i^*$ [mol/m³-gas], 액상농도 $c_i$ [mol/m³-liquid], 종별 총괄 물질전달계수 $K_{c,i}a$ [1/s]를 둔다. 기존 총론의 두 막 저항과 HTU/NTU 식을 재사용하되, 산업 설계는 패킹별 HTU 지도를 입력하는 방식으로 단순화한다. $H_{OG,i}$ [m]는 **기체측 총괄 전달단위 높이**, $Z$ [m]는 충전 깊이, $u_G$ [m/s]는 실제 기체 겉보기 속도, $A$ [m²]는 빈 탑 단면적이다.

$$
N_i=\frac{Z}{H_{OG,i}}=\frac{K_{c,i}a\,AZ}{Q_G},\quad
K_{c,i}a=\frac{u_G}{H_{OG,i}},
\quad C_{out,i}=C_i^*+(C_{in,i}-C_i^*)e^{-N_i}.
$$

가정: 희석 가스, 일정 실제 유량과 일정 평형농도, quasi-steady plug flow. $N_i$는 무차원이다. HTU가 액막 기준인지 기막 기준인지 총괄 기준인지 확인되지 않으면 이 변환을 확정값으로 쓰지 않는다. 실제 액상농도의 높이 변화가 크면 역류 운전선과 전달단위 적분 또는 소수의 대향 셀로 대체한다. 가스 저장·응답 지연이 틱과 비슷하면 준정상 가정도 재검증한다. 근거: https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3679-blatt-2-wet-separators-waste-gas-cleaning-by-absorption-scrubbers ; https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf .

선형 희석 평형을 $C_i^*=m_i c_i$ (동일 몰농도 규약의 기체/액체 평형 비, 무차원)로 표현할 수 있다. 실제 이온화·pH·염 농도는 자산에 등록한 평형 또는 실측 적정 자료로 대체한다. 공급업체의 보증 제거율로부터 $H=Z/[-\ln(1-\eta)]$를 역산한 값은 **가정된 평형에서의 apparent HTU**이지 독립 실험 계수가 아니다. 불확실할 때 prior로만 저장한다.

유입 및 유출 기준 유량이 다를 수 있는 현장에서는 다음 질량/몰수지를 사용한다.

$$
\dot n_{tr,i}=Q_{in}C_{in,i}-Q_{out}C_{out,i},\qquad
\eta_{i,W}=1-\frac{\int_W Q_{out}C_{out,i}dt}{\int_W Q_{in}C_{in,i}dt}.
$$

$\eta$의 분모는 동일 화학종·동일 시간창의 유입 몰수이고, 분모 0이면 NA이다. 질량 기준으로 비교할 경우 양쪽에 몰질량을 동일하게 곱한다. 제거율은 음수일 수 있다(§5.1의 현장 기록). 분기 합류 시 종별 몰유량을 더하며 서로 다른 유입 농도를 그냥 산술평균하지 않는다. 농도비로 대체하면 별도의 희석 공기가 들어오는 설비에서 잘못된 판단이 발생한다. 실제 시험 근거: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT ; https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf .

### 3.2 액체 한계와 패킹 한계는 서로 다르다

제안하는 최소 상태는 액체 부피 $V_L$ [m³], 보존 가능한 오염물/원소별 재고 $n_{L,i}$ [mol], 중화 가능한 당량 $B$ [mol-eq], wetting 상태 및 오염/막힘 상태이다.

$$
\frac{dV_L}{dt}=Q_{make}+Q_{dose}-Q_{blow}-Q_{evap}-Q_{drift},
\quad
\frac{dn_{L,i}}{dt}=\dot n_{tr,i}+\dot n_{L,external,i}
-(Q_{blow}+Q_{drift})c_i-\dot n_{solids,i},
$$
$$
\frac{dB}{dt}=\dot B_{dose}+\dot B_{make}-\sum_i\nu_i\dot n_{neut,i}
-(Q_{blow}+Q_{drift})B/V_L.
$$

$c_i=n_{L,i}/V_L$, $Q$ [m³/s], $\dot n$ [mol/s], $\dot B$ [mol-eq/s], $\nu_i$ [mol-eq/mol]. 보존 대상에 따라 침전 및 반응의 생성물을 별도 장부에 기록한다. 순환 유량은 내부 흐름이므로 전체 탱크 체적이나 시설 보충수에 더하지 않는다. 중화가 가스상 제거와 항상 동일한 것은 아니다. pH만으로 중화 당량을 선형 추정하지 않는다.

독립적으로 입증된 단일 액체 통과당 최대 흡수량 $\Delta c_{avail,i}$ [mol/m³-liquid]가 있는 경우에만 $Q_L\Delta c_{avail,i}$ [mol/s]을 순흡수량에 대한 별도 공급 상한으로 사용할 수 있다. 물리 흡수·화학 반응·평형을 섞어 가용량을 이중 제한하지 않는다. 중화량은 틱 중 공급 및 남은 당량보다 클 수 없고 여러 종의 $\nu_i n_{neut,i}$ 합으로 공통 B를 소비한다. 탈착은 액체·고체 재고와 해당 반응으로 실제 공급되는 양을 넘어서는 안 된다. 비음수 재고를 유지하되 $\dot n_{tr}$를 0 이상으로 임의 clip하지 않는다.

패킹은 별도의 최소 젖음 유량, 분배기 사용범위, 최대 유속/침수, 압력강하 한계로 정의한다. 이 범위를 벗어날 때 효율을 일정하게 유지하거나 단순히 HTU를 선형 외삽하지 않고 OUT_OF_DOMAIN을 표시한다. 참고: VDI의 흡수액 처리 경계 https://www.vdi.de/en/home/vdi-standards/details/vdi-3679-blatt-2-wet-separators-waste-gas-cleaning-by-absorption-scrubbers ; 벤더 패킹 자료 https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf ; 현장 NH3 방출 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT .

### 3.3 패킹의 압력손실과 팬의 전력을 분리

벤더의 air-water 압력곡선은 패킹 종류, 기액 부하, 물성을 조건으로 가진다. 예로 패킹의 capacity factor는 $C_f=u_G\sqrt{\rho_G/(\rho_L-\rho_G)}$ [m/s]이며, 가스/액체 밀도 $\rho$ [kg/m³]를 사용한다. Raschig Bulletin 600의 곡선은 원래 ft/s 및 gpm/ft² 단위를 사용한다. 출처: https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf (pp.3–6). 원본 축과 단위를 보존한 2차원 보간 자료를 구축하고 보간 알고리즘과 근거점을 버전 관리한다.

$$
\Delta p_{scr} = Z\,d_p(u_G,u_L,\rho_G,\rho_L,\text{packing})+
\Delta p_{dist}+\Delta p_{mist}
$$

$d_p$ [Pa/m]는 패킹 압력구배(직경이 아님), $u_L=Q_L/A$ [m/s], 나머지 항은 분배기 및 미스트 제거기 등 경계별 압력손실 [Pa]이다. 벤더 표가 전체 장치인지 패킹만인지 반드시 구분한다. 전압/정압의 정의 및 측정 면적에 따른 동압의 차이는 팬 시험의 규약에 맞춘다.

공용 배기는 실제 팬 속도 $s$, 설치 곡선, 헤더 및 가지 저항으로 운전점을 찾는다.

$$
\Delta p_{fan}(Q,s,\rho)=\Delta p_{sys}(Q,\{Q_j\}),\qquad
P_{air}=Q\,\Delta p_{fan},\qquad
P_{wire}=\frac{P_{air}}{\eta_{wire-air}}.
$$

$Q$ [m³/s], $\Delta p$ [Pa], $P$ [W], $\eta_{wire-air}$는 동일 압력 기준의 유체동력/실제 전원 입력 비이다. 전체 팬 유량과 공정 분기 합은 동일 기체 상태로 환산할 때 일치한다. 온도·압력이 달라지면 몰·질량 수지로 합류를 처리한다. 팬 대수, 예비 팬, 속도와 댐퍼 제어에 따라 공정 수요가 달라져도 팬 소비전력이 같은 구간이 있을 수 있다. 단순 $Q^3$ 전력 법칙은 유사 운전점에서만 근사하며 설치된 계통에 무조건 적용하지 않는다. 근거: https://www.iso.org/standard/56517.html ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf .

AMCA의 Fan Energy Index는 같은 유량 및 압력의 기준 팬 전기입력과 해당 팬 전기입력의 비로 보는 지표이다. $FEI=FEP_{ref}/FEP_{actual}$, 두 FEP는 같은 운전점의 전력 단위이며 FEI는 무차원이다. FEI를 $\eta_{wire-air}$로 놓아 역산하지 않는다. 출처: https://www.amca.org/advocate/energy-efficiency-and-system-performance/about-fan-energy-index/ .

시설 전력량의 정의:
$$
E_{facility,kWh}=\frac{\sum_k(P_{wire,fan,k}+P_{wire,pump,k}+P_{aux,k})\Delta t_k}{3.6\times10^6}.
$$
$\Delta t$ [s], 전력 [W]. 펌프는 $P_{pump}=\rho_LgQ_LH/\eta_{pump,wire}$ [W] ($H$ [m-liquid]) 또는 실제 전력 지도. 실측 전력을 사용할 때 이론식을 중복 적산하지 않는다. 시설 계정 배분값과 실제 공정의 한계 절감량을 별도 표기한다. 후자는 전체 네트워크를 다시 풀어 두 조건 간 $\Delta E$로 계산하는 회계/정책 평가 제안이다. 근거: https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf ; https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment .

## 4. (c) 현장 설계 계수, 수치의 의미와 유효 영역

### 4.1 Raschig USA: 패킹별 HTU를 고르는 제조사 설계표

Raschig USA, *Bulletin 600, Tower Packing* (발행 연도 표기 not found), p.8의 Tellerette 패킹 HTU 표에서 일부 조건을 확인했다. 원문 스크린샷으로 표를 확인했다. 다음은 표의 원 단위를 유지한 발췌 수치이다.

| 처리 대상/세정액 | 기체 질량 플럭스 lb/(h·ft²) | 액체 질량 플럭스 lb/(h·ft²) | T °F | 1 in HTU [in] | 2 in HTU [in] | 3.5 in HTU [in] |
|---|---:|---:|---:|---:|---:|---:|
| HCl / 물 | 11792 | 2048 | 77 | 7.0 | 10.6 | 12.0 |
| HCl / NaOH | 1567 | 2048 | 68 | 6.1 | 8.8 | 10.0 |
| NH3 / H2SO4 | 492 | 1024 | 68 | 4.1 | 6.0 | 7.0 |
| NH3 / 물 | 512 | 4096 | 68 | 3.6 | 5.4 | 6.2 |
| SO2 / NaOH | 1946 | 4096 | 140 | 8.1 | 12.0 | 14.0 |
| H2S / NaOH | 1229 | 1331 | 68 | 13.0 | 19.4 | 22.0 |

원문 위치/출처: https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf (p.8). HCl-물의 큰 기체 플럭스도 원문 표기대로 보존했다. 교정 근거 없이 수정하지 않았다. 세정액 약품 농도, 입·출구 농도, 시험별 기압, HTU의 명시적 개별/총괄 전달 기준, 기기 불확도, 독립 재현자료는 not found. 제조사가 제시한 조건표이지 우리 장치에서 새로 계측한 값은 아니다.

단위 환산: $1\ {\rm in}=0.0254$ m, $1\ {\rm lb/(h\,ft^2)}=0.00135623$ kg/(m²·s), $T_{^\circ C}=(T_{^\circ F}-32)5/9$. 위 선별 항목의 HTU 범위는 0.09144–0.5588 m (표 수치에서 계산)이며, 서로 다른 종·약품·패킹·부하를 합친 범위이다. 동일 종의 확률적 신뢰구간으로 해석할 수 없다.

시뮬레이터 변환 예시: HCl/NaOH 행을 총괄 기상 HTU로 가정하고 1 m 충전 깊이와 $C^*=0$이라는 조건을 붙이면, 1 in 패킹의 $H=0.15494$ m 및 3.5 in 패킹의 $H=0.254$ m로부터 계산되는 $\eta=1-\exp(-Z/H)$는 각각 약 99.84%와 98.05%이다. 이는 **제조사 표를 조건부로 변환한 산술 예시**일 뿐 실측 제거율이나 성능보증이 아니다. 실제 해당 HTU 기준/기체 플럭스/액체 조건이 일치하지 않으면 등록을 보류한다. 출처: 위 Bulletin 600 p.8.

### 4.2 같은 벤더의 유효 설계영역: 저압손실 수치도 자산에 종속된다

| 공개 설계값 | 원 단위 | SI 환산(계산) | 의미 |
|---|---|---|---|
| 전형적 기체 겉보기 속도 | 100–500 ft/min | 0.508–2.54 m/s | 패킹 벤더 일반 안내 |
| 전형적 액체 면적부하 | 2–10 US gpm/ft² | 0.00136–0.00679 m/s | 전형적 범위, 최대/최소 보증 아님 |
| 탑 직경/패킹 크기 | 12:1 | 무차원 12 | 설계 안내 |
| 전형적 충전층 압력구배 | 0.02–0.2 inH2O/ft | 약 16–163 Pa/m | 특정 벤더 형식의 설계값, 팬 전체 차압 아님 |

출처: Raschig USA Bulletin 600, 제품 선정 및 설계 안내 https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf . 곡선 pp.3–6은 air-water, 70°F 및 대기압 조건이다. 표의 전형적인 부하와 개별 HTU 시험의 기액 부하가 서로 다를 수 있으므로 교차 적용하지 않는다. 높은 오염도·다른 점도/표면장력·분배 불균일·침수 영역에 대한 독립 오차 자료 not found.

추가 산업 발표: Chester M. Morton (2016), *Packing and Its Role in Packed Tower Design*, Water Environment Federation, Odors and Air Pollutants proceedings, DOI 10.2175/193864716821122883. 공개 초록의 예시 HTU는 H2S/NaOH 0.45–0.56 m, NH3/H2SO4 0.15–0.18 m, SO2/NaOH 0.30–0.36 m이며 압력손실 안내는 8–21 mm water/m(약 78–206 Pa/m 환산). 해당 발표의 세부 유량, packing별 원실험, 신뢰구간은 공개 초록으로 확인되지 않아 not found. 출처: https://www.accesswater.org/publications/proceedings/-279052/packing-and-its-role-in-packed-tower-design?pdfdownload=true . 이를 Raschig 표의 불확도처럼 합산하지 않는다.

### 4.3 벤더 계산서가 제공하는 내부 일관성 시험: 아일랜드 시설 사례

Huntstown Anaerobic Digestion Plant, *Odour Management Plan*, Rev.3 (2019-07), Table 5, p.25, Lantec Products(2018)의 예시 설계 계산. 이 자료는 시운전 원자료가 아니라 장치 선정 계산이다.

| 설계 항목 | 보고값 |
|---|---:|
| NH3 입구 / 출구 | 112 / 0.6 ppmv |
| 실제 가스 유량 | 115817 m³/h |
| 순환량 / 블로다운 | 140 / 0.1 m³/h |
| 액체 조건 | 37°C, pH 3 |
| 탑 직경 / 채택 깊이 | 3.8 / 2 m |
| HTU / NTU | 0.236 m / 5.64 |
| 패킹 차압 | 2.4 mbar |
| 이론 팬동력 | 7.6 kW |

출처: https://leap.epa.ie/docs/d78fb540-f7e1-4b22-b5fe-a08313046b97.pdf , Table 5. PDF 텍스트 확인, 표 이미지 스크린샷은 cache miss. $5.64\times0.236=1.331$ m; 1.5 설계 여유를 적용하면 약 2.00 m이다. $Q\Delta p=115817/3600\times240\approx7.72$ kW, 이론 유체동력으로서 보고치에 근접한다. $-\ln(0.6/112)=5.229$는 완전 흡수 가정에서 단순 역산한 NTU로, 표의 5.64를 기계적으로 동일시하지 않는다. 구체적인 평형 계산 원파일과 팬 효율/전력계 원자료는 not found. 설계 계산의 차원 및 단위 회귀 테스트로만 쓴다. 설비 실측 검증 합격으로 쓰지 않는다.

### 4.4 운전 영역을 벗어난 경우의 판단 계약

| 상황 | 실무 자료/근거 | 프로젝트 규칙 |
|---|---|---|
| 유량 증가로 패킹이 loading/flooding 영역에 접근 | Raschig 압력강하 곡선 | 등록 범위 밖은 OOD, 정상 효율·압력 추정값에 합격 표시 금지 |
| 액체 분배기 저유량 또는 막힘 | Raschig 설계 범위 및 현장 운전값 계측 사례 | 펌프 명령과 실제 유량 분리. 잔류 젖음 시간상수 측정 없으면 not found |
| 액체의 오염물 축적·탈착 | Agrico NH3 실측 | 음의 제거율 허용, 액체 재고를 보존 |
| 팬/덕트 설치 변경, 예비 팬 전환 | AMCA 203 현장시험 | 설치곡선을 다시 확인하고 팬 부하 지도를 버전업 |
| 미스트 또는 입자 혼입 | VDI 3679 기체 흡수 범위, DAS case | 종별 가스 모델과 입자/액적 모델 분리 |
| 배출 기준 적합 여부 | §63.2262의 조건 확립 예 | 인수시험된 영역과 법적 판정은 별도 필드 |

표 출처: https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3679-blatt-2-wet-separators-waste-gas-cleaning-by-absorption-scrubbers ; https://www.das-ee.com/en-us/case-study-wet-bench-processes/ ; https://www.law.cornell.edu/cfr/text/40/63.2262 .

## 5. (d) 새로 찾은 공개 산업 실측 및 벤더 사례

### 5.1 P1: Agrico 비료 공장 — 같은 시험의 농도·압력강하, 그리고 음의 제거율

TRC, Willard A. Wade III (project manager), Reed W. Cass (project engineer), 1979-10-30 EPA 계약 68-02-2820, Work Assignment 6의 Agrico 비료 공장 과립기 배출원 시험보고서. 시험은 1978년 10월 수행되었다. EPA NEPIS 원문: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT .

Table 6 (인쇄 p.17), 동일 시험 번호의 입/출구 농도 및 질량 유량, 차압을 재구성했다. 농도는 grain/dscf(건가스, 68°F, 29.92 inHg), 질량 유량은 lb/h, 차압은 inH2O이다. 장치는 비료 과립기 스크러버 계통이며 반도체 기상 충전형 산성가스 스크러버와 같지 않다.

| 시험 | 날짜 | NH3 유입 [gr/dscf] | NH3 유출 [gr/dscf] | 유입 [lb/h] | 유출 [lb/h] | 차압 [inH2O] | 액체 유입/유출 pH |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | 1978-10-10 | 0.09337 | 0.1936 | 39.19 | 86.31 | 17.9 | 9.9 / 8.9 |
| 2 | 1978-10-10 | 0.0942 | 0.361 | 38.77 | 164.3 | 16.3 | 10 / 8.9 |
| 3 | 1978-10-11 | 0.08123 | 0.2821 | 35.28 | 134.0 | 14.6 | 10 / 8.6 |

출처: 위 NEPIS Table 6; OCR 형태로 공개됨. 차압과 농도는 시험 구간별 대표값이지 동일 초의 순간값이 아니다. Run 1–2의 양측 시작·종료 시간도 완전히 동일하지 않다. Run 1 표준 건유량 일부 OCR이 불명확해 확정하지 않았다. Run 2 건가스 표준 유량은 50020/53090 dscfm, Run 3은 50670/55420 dscfm으로 보고됨(같은 표). Run 2 실제 가스 유량은 60480/58260 acfm. 실제 유량과 건가스 기준유량을 혼용하지 않는다.

질량 기준 제거율을 위 값에서 재계산하면 run 1 약 -120.2%, run 2 약 -323.8%, run 3 약 -279.8%이다. 이는 모델 계산이 아니라 보고된 배출 질량 유량에서 유도한 수치이다. 차압을 SI로 변환하면 17.9, 16.3, 14.6 inH2O는 약 4459, 4060, 3637 Pa이다(환산 249.09 Pa/inH2O). 농도를 SI로 변환할 때는 $1$ gr/dscf = $64.79891/0.0283168466$ mg/dscm ≈ 2288.35 mg/dscm이다. 해당 보고서의 dry standard 조건은 유지한다. 관측은 양의 압력강하가 양의 기체 제거를 보증하지 않는 구체적 사례이다.

Table 17의 세정액 NH3 농도(보고 단위 mg/L)는 run 1 7420/1350, run 2 22780/2550, run 3 11510/1500이다. 보고서 p.16은 NH3 stripping을 원인으로 해석한다. 다만 유량·액체 저장량을 포함한 독립 인과 식별은 이 보고서만으로 충분하지 않으므로 **조건부 해석**으로 둔다. 출처: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT (Table 17, 결과 설명).

**원자료/계측 한계:** Table 16에는 물 U자 마노미터를 이용한 차압 시간표(15분 간격 측정)가 있다. 시험 기간 관측 차압 14–20.5 inH2O, 예를 들어 run 2의 15:00–17:00에 여러 번 16.25 inH2O가 기록됨. Table 18은 액체 pH/온도, Table 21은 팬 전류 및 일부 공급 흐름 관련 운전기록을 제공한다. NH3 분석은 Nessler 발색법, 405 nm 및 검량선 관련 설명이 있으나 실험별 교정서, 완전한 원시 데이터 및 측정 확장불확도는 not found. 보고서에 appendices 미제공이라고 명시되어 있어 완전한 현장 기록·보정자료·공정 로그 복원은 불가능하다. 팬 전류로부터 실전력 kW를 확정할 수도 없다. 출처: 같은 EPA NEPIS 원문 Tables 16–18, 21 및 분석 방법/목차.

판정: 현장 농도+차압 동시 시험의 비교 자료로 채택. **탈착/재방출을 구조적으로 허용해야 함**을 확인하는 반례로 채택. 이 수치로 반도체 패킹 HTU/압력 모델 계수를 보정하거나 동적 재현 검증 완료 선언하는 것은 보류.

### 5.2 P2: Voss 철강 산세 공장 — 여러 유입구와 실측 HCl의 질량수지

BT Environmental Consulting, Inc. (BTEC), 2017-07-31, *Pickle Line Scrubber HCl Emissions Test Report*, Voss Industries, Taylor, Michigan, Project No. 17-5048.00. 시험일 2017-06-01. Michigan 환경기관 공개 보고서: https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf .

§3.a: 충전형 2개, 각각 직경 84 in, 패킹 깊이 96 in 및 60 in, 두 번째 탑에는 미스트 제거 패드가 있으며 팬은 운전 1대·예비 1대 구성. 시험은 입구 두 위치와 출구 한 위치에서 각각 3회 시행. Methods 1–4와 26A 사용. Table 2(인쇄 p.6)는 다음 평균 결과를 보고한다.

| 측정 위치 | HCl dry ppmv | HCl 질량 유량 lb/h |
|---|---:|---:|
| 주 유입 | 1666 | 78.03 |
| 보조 유입 | 435 | 0.91 |
| 출구 | 22 | 1.15 |

출처: 위 Voss 보고서 Table 2, §§3–5. 계산한 전체 제거율 $100(1-1.15/(78.03+0.91))=98.54\%$, 보고 제거율 98.5%와 일치한다. 이 사례에서 선택된 규제 옵션은 97% 제거 또는 출구 18 ppmv 이하로, 보고서는 전자 충족, 후자 초과로 판단했다. 우리 공장의 기준이라고 해석하지 않는다.

상세 Table 3–5는 시험별 샘플부피, 수분, 가스 유량, 농도와 배출량 등을 제공한다. Table 3의 주 유입 run별 건농도는 1668.6/1712.3/1617.0 ppmv, 질량유량은 80.13/80.09/73.86 lb/h이다. §4.a에 피토관 계수 0.84, cyclonic flow 확인 및 Method 26A 시료 회수 설명이 있다. §2.a는 보충 및 순환수를 15분 단위로 기록하는 요구를 설명하며 Appendix E가 현장 공정 기록 위치이다. 이 PDF의 표는 텍스트로 확인했고 스크린샷 접근은 cache miss였다. 동시 스크러버 차압과 완전한 개별 기기 측정불확도 및 실제 팬 전력은 not found. 따라서 농도/질량 수지 및 복수 유입 모델의 독립 사례 후보이며 농도+차압 동시 검증 자료로 과장하지 않는다. 출처: https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf .

### 5.3 P3: 반도체 wet bench — 배기 분리와 시설 수요의 실제 벤더 선택

DAS Environmental Expert, *Case Study Wet Bench Processes* (발행일 not found), SALIX 장치 적용. 벤더는 입/출구 FTIR 고객 시험, 12개의 6 in 유입 연결, 처리 유량 1000–4000 m³/h, 팬 입구 압력 안정성 ±10 Pa, 기존 구성과 비교한 배기/클린룸 공기 수요 약 1/3 수준 등을 소개한다. 이는 **벤더의 고객 적용 보고**이지 독립 규제 성능시험 원시 로그가 아니다. 특히 ±10 Pa는 압력 제어 성능의 주장으로서 스크러버 충전층 차압 또는 차압계 불확도가 아니다. 구체적인 동시 농도/압력/전력 기록, 시험별 FTIR 교정, 실제 절감량의 분모 및 오차 범위는 not found. 출처: https://www.das-ee.com/en-us/case-study-wet-bench-processes/ .

이 사례가 추가하는 설계 관점: 공정별 배기 계통 분리, 실제 사용중인 분기 수에 대응한 수요, PoU와 중앙 장치의 연계, 처리 경로 및 우회 경로의 명시적 모델링. 우회는 배출을 허용한다는 뜻이 아니며 적합한 별도 처리와 설비 허가·안전 로직을 전제로 한다. 요구 유량을 줄였다고 실제 소비전력과 제거율이 같은 비율로 변한다고 가정하지 않는다.

Monroe Environmental, 2021, *Scrubbing System — Semiconductor Manufacturer*, 사례 문서는 수평 충전형 시스템 30,000 CFM, 98% DRE 및 팬 예비 구성/자동화 등의 벤더 보고를 제공한다. 어떤 종·농도·유량 조합에서의 원시 측정인지, 동시 차압, 전력 및 계측 불확도는 not found. PDF 텍스트 확인, 이미지 접근 실패. 출처: https://www.monroeenvironmental.com/wp-content/uploads/Scrubbing_System_Semiconductor_Manufacturer-Case_Study-Monroe_Env.pdf . 98%를 모든 공정의 고정 제거율로 등록하지 않는다.

### 5.4 데이터 가용성 최종 판정

| 자료 | 실제 농도 | 실제 차압 | 실제 유량·상태 | 측정 불확도/독립 시험 지위 |
|---|---|---|---|---|
| P1 Agrico | 입출구, Table 6 | 같은 시험 Table 6, 시간표 Table 16 | 기체·일부 액체/pH | 개별 기기 U, 완전 액체 이력, 전력 not found; 반례/후향 후보 |
| P2 Voss | 복수 입구·출구, Tables 2–5 | not found | 표준/실제 기체 유량, 일부 공정 기록 위치 | 시험법 및 일부 교정 설명, 완전 U not found |
| P3 DAS/Monroe | 벤더 시험/성능 주장 | 원시 데이터 not found | 장치 범위와 일부 운전 조건 | not found; 사양/prior |
| Huntstown | 예시 설계 농도 | 예시 설계 차압 | 설계 조건 | 실측 아님 |
| Raschig | 개별 농도 not found | 제조사 성능곡선 | 조건표 및 대표 범위 | 원시 실험 및 U not found; 조건부 설계계수 |
| 실제 반도체 연속 시간축에서 C_in/C_out, 차압, 기액 유량, 화학 상태, 팬 kW, 모든 U를 동시 공개한 자료 | not found | not found | not found | not found |

출처: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT ; https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf ; https://www.das-ee.com/en-us/case-study-wet-bench-processes/ ; https://www.monroeenvironmental.com/wp-content/uploads/Scrubbing_System_Semiconductor_Manufacturer-Case_Study-Monroe_Env.pdf ; https://leap.epa.ie/docs/d78fb540-f7e1-4b22-b5fe-a08313046b97.pdf ; https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf .

## 6. (e) 실제 FAT/SAT 방식의 held-out 검증 계약

### 6.1 기존 공개 자료에서 가능한 것과 불가능한 것

후향 후보 C103-PUBLIC-AGRICO-03: P1의 run 1–2를 개발용으로 사용하고 run 3(1978-10-11, 16:16–18:32 시험창)을 잠근다. 입력 후보는 해당 시험의 실제/기준 기체 유량, 유입 NH3, 초기 및 유입/유출 액체 화학상태, pH, 온도, 설비조건, 시간 이력이다. 예측 목표는 출구 NH3 gr/dscf 또는 mg/dscm, 전체 차압 Pa, 질량 배출량 lb/h 또는 kg/s. Table 6의 유출농도 및 차압과 Table 16의 시간 기록은 결과 레이블이므로 예측 입력으로 쓰지 않는다. Table 17–18과 공정 입력에 대한 동기화가 필요하다. 필수 액체 유량·초기 재고·팬 곡선·U의 완전 배열은 not found. 게다가 조사자가 결과를 이미 읽었으므로 본 보고서는 독립 블라인드 시험이 아니다. 잠긴 입력/출력 분리를 다른 담당자가 준비하고 독립 시험을 다시 실행할 때만 후향 hold-out으로 사용 가능하다. 출처: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT .

C103-PUBLIC-VOSS: 개별 성능시험 중 1–2로 개발, 3으로 평가하는 방법은 복수 유입의 몰수지와 정상 흡수에서 가능한 후보이다. Table 3–5와 Appendix E의 시간 경계를 확인한다. 차압/전력 및 액체 상태가 완비되지 않아 공동 목표의 검증은 불가능하다. 출처: https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf .

### 6.2 전향적 시험 C103-PRACTICE-SAT-01 — 입력 이력과 관측 정의

아래는 **프로젝트 제안**, 실제 설비의 운전 조작 지시나 배출 허가가 아니다. 실제 안전/인수 범위가 제공되지 않았으므로 $Q_0,Q_{L0},C_0$는 인수된 정상운전점에서 실측해 고정한다. 설비 승인된 자연 레시피 변동 로그를 우선 재생하고, 별도 시험이 필요하면 담당 엔지니어가 승인한 안전한 파일럿/시운전 범위 내에서 수행한다. 오염 가스의 인위적 발생, 정상 인터록 해제, 승인되지 않은 저유량은 요구하지 않는다.

| 시간 [s] | 사전 지정 입력 조건(예시) | 독립 관측 대상 |
|---|---|---|
| 0–600 | 안정화된 기준 장비군 A, 기준 순환량, 초기 탱크 용량·pH/성분 측정 | C_out, Δp, 실제 Q 및 fan kW 기준점 |
| 600–1200 | 정상 공정 한 분기 추가되는 승인된 상태 B, 예시 목표 $1.15 Q_0$, 동일 액체 설정 | 분기별 전달 유량과 새로운 압력/전력 |
| 1200–1800 | Q를 동일하거나 측정 가능한 상태로 유지하며 다른 승인된 레시피의 유입 부하 이력, 예시 $1.2 C_0$ | C_out, 적산 배출량, 액체 상태 |
| 1800–2400 | 승인된 다른 순환 설정, 예시 $0.9 Q_{L0}$가 인수 범위 안일 경우에 한함 | Q_L, C_out, Δp, 펌프 kW |
| 2400–3000 | 정상 레시피와 순환 설정 복귀 | 회복 구간, 화학 상태 기억 및 시설 에너지 |

모든 시간과 배수는 검증 설계 예시이며 실측 수치가 아니다. 실제 가스/액체 목표는 인수 영역에서 사전에 결정한다. 계측 시간창이 위 plateau보다 길면 실험 전에 plateau를 늘린다. 공통 엔진 틱은 실제 물리시간 $\Delta t$로 처리하고 30 s는 가능한 예시일 뿐 해당 공정의 고정 물리 시간상수가 아니다. 순환의 변화가 빠르면 하위 스텝 또는 정확한 상태 적분으로 처리한다.

입력 manifest: 장치 serial/model, 실제 형상, 패킹 타입/세척 이력, 독립 유량계 및 농도계 시간열, 온도/절대압/수분, 약품 투입과 탱크 초기량/적정 당량, 분기 장비 상태, 팬 속도/댐퍼, 경계 압력, 센서 응답 및 유효 측정 시간창. 예측 단계에서 C_out, Δp, fan kW 및 누적량은 마스킹한다. 
- 시험 S(스크러버 단품): 실제 측정 $Q_G,Q_L$를 강제 입력, C_out 및 Δp를 예측.
- 시험 F(시설 연성): 동일 계통의 수요/팬 제어/경계압을 입력, 실제 Q와 fan kW까지 예측. 시험 S의 관측 유량을 F의 결과와 입력에 동시에 사용하지 않는다.

측정계 및 성능시험 설계 근거: https://www.iso.org/standard/26036.html ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www.law.cornell.edu/cfr/text/40/63.2262 ; https://www.gov.uk/government/publications/monitoring-stack-emissions-measurement-locations/monitoring-stack-emissions-measurement-locations . 해당 표준이나 규정이 위 시나리오를 강제한다는 의미는 아니다.

### 6.3 사전 허용오차: 법적 한계, 시험의 해상도, 제품의 사용 목적을 구분

예측 $\hat z_j$와 실제 관측 $z_j$는 동일 경계 및 시간창에서 비교한다. 시료 채취 유량이 일정한 농도계에는 시간 가중 평균, 다르면 실제 시료 유량 가중 관측 연산자를 사용한다. 배출 질량 적산은 별도로 공정 유량과 농도의 곱을 적분한다. 응답시간·시료 운송 지연은 시험 전에 기록한다. ND는 0이 아니라 검출한계로 정한 검열 구간으로 취급한다.

$$
e_j=\hat z_j-z_j,\quad
MAE_z=\frac{1}{n}\sum_{j=1}^n|e_j|,\quad
RMSE_z=\sqrt{\frac{1}{n}\sum_{j=1}^ne_j^2},\quad
bias_z=\frac{1}{n}\sum_{j=1}^ne_j.
$$

$n$은 사전 등록한 유효 관측창 수; 단위는 원 관측량과 같다.

| 관측값 | 오차 단위 | 허용치 선정 시 사용할 목적 |
|---|---|---|
| 출구 종별 농도 | mg/dscm 또는 dry ppmv | 배출/경보 판정의 최소 구분 폭 |
| 종별 제거율 | percentage points | 유입량이 충분한 경우 보조 지표 |
| 충전층 및 전체 차압 | Pa | 정상/막힘 및 팬의 여유 압력 구분 |
| 분기 실제 유량 | m³/s | 공정 서비스 부족 판단 |
| 팬 유효전력/시설 에너지 | kW, kWh | 후보 정책의 최소 절감 차이 |
| 오염물 배출량 | kg 또는 mol | 같은 시간창의 누적 환경부하 |
| 액체 상태 | mol, mol-eq, pH | 재고 보존 및 과도 회복 |

사전 결정 방법(제안): (1) 대상 의사결정에서 구별해야 하는 최소 차이, 안전/법적 한계와 정상 목표 사이의 여유를 정한다. (2) 계측 오차, 경계 입력의 불확도 및 수치 시간 수렴 오차를 평가한다. (3) 이를 충족하는 센서/시험설계를 확보한 후, 출력 잠금을 풀기 전에 $\delta_z$ 및 평가 창·제외 기준을 서명한다. 영국 EA 표의 측정 허용불확도를 모델 정확도 수치로 복사하지 않는다. ISO 14956은 측정의 적합성 평가 근거이다. 출처: https://www.iso.org/standard/26036.html ; https://www.gov.uk/guidance/monitoring-stack-emissions-maximum-uncertainty-values-for-periodic-monitoring .

결과 비교 시 $u_{exp},u_{inp},u_{num}$은 각각 실험, 입력 전달, 수치 오차의 표준불확도이다. 독립 가정에서 $u_v^2=u_{exp}^2+u_{inp}^2+u_{num}^2$. 상관 항이 있으면 공분산을 반영한다. $U=k u_v$는 합의한 포함인자 $k$의 확장불확도. 모델 구조 불일치를 측정 불확도 예산에 숨기지 않는다. 프로젝트 보수 판정으로 $|e|+U\le\delta_z$이면 PASS, $|e|-U>\delta_z$이면 FAIL, 그 외 INCONCLUSIVE를 제안한다. 불확도 전파의 원칙: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 이 합격식 자체는 표준 강제 규정이 아니다.

예시(순수 가정): 허용차압 오차 20 Pa 및 검증 확장불확도 5 Pa 이하, 출구 농도 허용오차 0.5 mg/dscm 및 확장불확도 0.2 mg/dscm 이하라는 계약은 그러한 차이를 실제로 구별해야 하는 사용 목적이 있을 때만 선택 가능하다. 실제 프로젝트/설비에서 승인된 수치, 해당 값의 기기 불확도, 배출 안전 여유는 not found. 허용치를 실제 시험 결과를 본 뒤 키우는 행위는 금지. 별도 검증 세트에서 다시 평가해야 한다.

### 6.4 보정, 인수, 모니터링의 분리

FAT/SAT라는 이름 아래 보정 데이터를 전부 재사용하지 않는다. 다음은 제안하는 순서이다.

1. 제조사의 단품 fan curve, packing chart, pump curve 및 측정계 교정서로 자산 프로파일을 구성한다.
2. 현장에서 기체·액체 유량별 저항을 측정하고, 열/화학 모델의 피팅 없이 먼저 수력 지도를 고정한다.
3. 승인된 일정 부하에서 종별 전달/평형/화학 용량을 보정한다. 개별 물질전달과 면적을 출구농도 하나에서 동시 식별하지 않는다.
4. 다른 운전일 또는 장비군/레시피 이력 전체를 독립 홀드아웃으로 보관한다. 연속 시계열의 임의 행 분할을 피한다.
5. 모델/계수/관측창/판정 계약 hash, 입력 및 마스킹된 출력 hash를 고정한 다음 독립 관측값을 해제한다.
6. 회귀 또는 인수 시험을 실패하면 원인을 진단하고 모델 변경 후 새 홀드아웃을 준비한다. 운전 한계가 변경되면 사전 검증된 새 영역을 등록한다.

근거(실무 시험/판정 방법): https://www.iso.org/standard/56517.html ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www.law.cornell.edu/cfr/text/40/63.2262 ; https://www.iso.org/standard/26036.html . 이 보고서에서 실제 물리 설비 시험이나 시뮬레이터 예측 실행을 수행하지 않았으므로 독립 RMSE/실측 대비 오차/합격 결과는 **not found**.

## 7. 산업 실무와 학술적 모델 사이의 차이: 우리 엔진에서의 처리

| 관점 | 현장에서 실제 확인한 자료의 형태 | 엔진 설계 변경 |
|---|---|---|
| 전달계수 | 벤더 HTU 표와 기액 부하 조건, 개별 원실험은 미공개 | Kca 계산기뿐 아니라 HTU 지도 어댑터. 기준 미상은 prior |
| 압력 | 패킹만의 차압, 계통 전체 차압, 설치 팬 성능은 다른 자료 | pressure_tap_pair 및 경계 ID 필수 |
| 농도 | 가스 기준 상태/시료 채취 시간창/복수 입구 | 관측 연산자 별도, 유입·유출 몰수지 |
| 제거율 | 비료 현장에서는 NH3 유출량이 유입량보다 큼 | 탈착/저장 상태 및 음의 제거율 허용 |
| 보증 | 벤더 성능 수치는 계약 조건/장치 범위에 한정 | spec/estimated/measured 구분, 모델 정확도와 분리 |
| 운전 | 최소 액체 유량/pH/차압을 성능시험에서 확립하는 규제 사례 | validated envelope + 운영 규칙 + OOD |
| 에너지 | 공장 공유 팬·펌프, ECF와 실전력의 차이 | 물리 소유권 시설, 공정 비용 배분은 별도 장부 |
| 불확도 | 규제 측정 최대 U와 실제 기기 오차, 설계표 미공개 U | uncertainty type·coverage·calibration ID 필수. not found를 0으로 대체하지 않음 |

표 근거: https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf ; https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT ; https://www.law.cornell.edu/cfr/text/40/63.2262 ; https://irds.ieee.org/images/files/pdf/2024/2024IRDS_ESHS-ESSF_Tools_and_Key_Components_White_Paper.pdf ; https://www.gov.uk/guidance/monitoring-stack-emissions-maximum-uncertainty-values-for-periodic-monitoring .

공통 엔진에 제안하는 자산 등록 필드: device_id, topology, pressure_taps, gas_basis, liquid_basis, packing_id, HTU_map, HTU_basis, species, reagent_composition, saturation/equilibrium_model, liquid_state, fouling_state, pressure_drop_map, fan_curve, electrical_meter_boundary, design_envelope, measured_envelope, calibration_id, observation_window, uncertainty_type, coverage, source_url, source_location, evidence_class, holdout_manifest. 각 지도는 원 단위와 SI 변환, 시료 조건 및 측정/계산 여부를 저장한다. 상태 저장/복원 시 탱크 용량·화학종 재고·중화 용량·젖음/막힘·제어 상태·누적 배출/전력을 함께 저장한다. 정상 범위에서 계산을 빠르게 하고, 범위 밖에서는 예측 신뢰도를 낮추거나 별도 모델로 전환한다. 계수의 정확도 미확인과 실제 물리 오류를 다른 상태로 표기한다.

### 7.1 남은 조사 한계와 명시적 선택

- 기존 총론의 학술 상관식이나 동일 데이터셋을 반복하지 않고 산업 표준, 최신 판본의 공개 범위, 벤더 문서와 추가 현장 시험에 집중했다.
- 일부 유료 표준 전문을 열지 못했다. Raschig p.8 표는 이미지로 확인했으나 IRDS Figure 19, Huntstown, Monroe, Voss의 일부 PDF 스크린샷은 cache miss였다. 접근 가능한 텍스트 및 공식 공개 설명만 근거로 사용했다.
- Agrico 보고서는 공개 OCR이며 첨부 원자료가 빠져 있다. 불명확한 값은 배제하거나 명시했다. Voss는 차압이 없어 단품 공동검증이 불가능하다. 실제 반도체 장치의 모든 동시 시계열, 독립 측정계수와 계측 불확도는 not found.
- 벤더의 수치는 독립 측정이 아닌 설계/고객 적용 보고일 수 있다. 표에 명시한 조건 외의 적용은 보류한다. 새 공정의 법적 적용성 및 장비 안전 기준을 이 보고서가 확정하지 않는다.
- 예시 판정식, 실험 시간과 상대 목표, 모델 필드, 데이터 경계 및 구현 순서는 사용자 지정값이 아닌 제안이다. 별도 승인·실측이 필요하다.

## 8. 최종 권고–출처 대응표: 이번 실무 시각이 우리 사례에 바꾸는 것

| ID | 우리 사례에서 바꿀 점 | 근거 URL |
|---|---|---|
| P-R01 | 공정 요구/포집 서비스/최종 시설 배출을 별도 인터페이스로 등록 | https://store-us.semi.org/products/s00600-semi-s6-environmental-health-and-safety-guideline-for-exhaust-ventilation-of-semiconductor-manufacturing-equipment ; https://store-us.semi.org/products/f00500-semi-f5-guide-for-gaseous-effluent-handling |
| P-R02 | 대표성 있는 입출구 유량과 농도·수분, 동일 시간창 및 기준 상태를 필수화 | https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/79/57947.html ; https://www.gov.uk/government/publications/monitoring-stack-emissions-measurement-locations/monitoring-stack-emissions-measurement-locations ; https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf |
| P-R03 | 자산별 HTU 및 저항 지도, 원단위/부하/패킹/평형 기준을 저장; 유료 지침 전문 미확인은 not found | https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3679-blatt-2-wet-separators-waste-gas-cleaning-by-absorption-scrubbers |
| P-R04 | 용액 재고, 순흡수·재방출의 부호, shared chemical capacity를 보존 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3679-blatt-2-wet-separators-waste-gas-cleaning-by-absorption-scrubbers |
| P-R05 | 인수 시험을 바탕으로 실제 운전영역 확립, 유량/pH/차압은 목적별 신호로 관리 | https://www.law.cornell.edu/cfr/text/40/63.2262 ; https://raschig-usa.com/wp-content/uploads/2020/pdf/Bulletin_600%20TPs%20w%20TM.pdf |
| P-R06 | 시설 팬은 설치 운전점 및 wire power, 펌프/보조부하 별도. FEI는 효율이 아님 | https://www.iso.org/standard/56517.html ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www.amca.org/advocate/energy-efficiency-and-system-performance/about-fan-energy-index/ ; https://webstore.iec.ch/en/publication/69019 |
| P-R07 | 계통별 에너지 환산 ECF와 시설 실제 kWh의 중복 제거, PoU/중앙 처리 구분 | https://store-us.semi.org/products/s02300-semi-s23-guide-for-conservation-of-energy-utilities-and-materials-used-by-semiconductor-manufacturing-equipment ; https://irds.ieee.org/images/files/pdf/2024/2024IRDS_ESHS-ESSF_Tools_and_Key_Components_White_Paper.pdf ; https://www.das-ee.com/en-us/case-study-wet-bench-processes/ |
| P-R08 | 실제 비료 현장 농도·차압 자료는 반례/별도 산업 프로파일, Voss는 복수 유입 질량수지, 계산서는 구현 확인용 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100DZBO.TXT ; https://www.egle.state.mi.us/aps/downloads/srn/B3472/B3472_TEST_20170601.pdf ; https://leap.epa.ie/docs/d78fb540-f7e1-4b22-b5fe-a08313046b97.pdf |
| P-R09 | 실제 유량계/차압계/농도계의 교정과 불확도 등록, 측정능력을 모델 허용치와 구분 | https://www.in.endress.com/en/field-instruments-overview/flow-measurement-product-overview/electromagnetic-flowmeter-promag-w400-5w4c ; https://www.gov.uk/guidance/monitoring-stack-emissions-maximum-uncertainty-values-for-periodic-monitoring ; https://www.iso.org/standard/26036.html |
| P-R10 | 단품 및 시설 연성 홀드아웃을 분리하고 입력 이력·출력 잠금·오차 단위·허용치 사전 고정. 실제 공동 검증 결과는 not found | https://www.iso.org/standard/26036.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www.law.cornell.edu/cfr/text/40/63.2262 |
