---
id: M128-webgpt-practice
question_id: M128
domain: manufacturing-processes
source: webgpt-practice
title: 도장 층간 플래시오프·세팅의 잔류 용매
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_FLASH_A,SENSOR_PAINT_FLASH_B,SENSOR_PAINT_SETTING 행의 공정 모델·실측 연결 한계
---
# M128 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M128 연구 보고서 — 플래시 오프의 잔류 용제: 현장에서 측정하고 판정할 수 있는 축약 모델

- 조사일: 2026-11-29
- 관점: 도료 공급사의 작업표준, 산업 계측 표준, 계측기 제조사, 파일럿 생산설비 및 실제 층간 품질 시험. 딥리서치 미사용.
- 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md (master, 열람한 blob SHA 17884448560d6747f7c71ee4c480359a1440d33a). 기존 원문의 PVA 독립 확산계수, 자동차 베이스코트 핀홀 DOE, NMP 전극 건조 및 상세 PDE를 반복 조사하지 않았다. 대신 ISO 계측 계약, 실제 재도장 작업창, 벤더 잔류 용제 분석, 산업 파일럿 및 층간 접착의 새로운 증거를 우선했다.
- 판정: **확립** = 보존법칙 또는 해당 실험이 직접 입증한 결과. **관행** = 표준 시험법, 공급사 작업지침 또는 장치별 계측 절차. **제한/논쟁** = 조건부 상관, 상충 가능성 또는 데이터 부족. **제안** = TAKT 구현 또는 검증을 위해 여기서 도출한 설계이며 표준이나 문헌의 합격기준이 아님.
- 범위 가정: 불투과 금속 기판 위 단층 수성/용제형 막의 물리적 플래시 오프를 기본으로 한다. 배터리 다공성 전극, 반응형 도료, 흡수성 기판, 다층 재용해는 별도 분기다. 물도 제거되는 휘발분으로 관리하되 VOC와 동일시하지 않는다. 생산 안전설계 및 작업 허가는 현장 법규와 승인된 작업표준에 따른다.
- 접근 한계: ISO 표준은 발행기관 공개 범위 및 일부 공개 미리보기까지 확인했으며 유료 원문 전체를 확인한 것은 아니다. 벤더/산업 보고서 PDF는 공개 텍스트를 확인했고 페이지 이미지 조회도 시도했으나 다수는 캐시 오류였다. Shimadzu 응용자료의 표는 페이지 이미지 확인에 성공했다. 따라서 그림의 좌표별 수치 추출 및 원시 데이터 파일 확보까지 완료한 것으로 간주하지 않는다. 문헌에 없는 값은 not found로 표기한다.

## 0. 실무 결론

**채택 권고: 작업창 판정과 질량보존 모델을 병렬로 둔다.** 현장에서 사용하는 재도장 가능 상태는 경과시간, 표면 외관, 온도, 제품별 최단/최장 재도장 간격 등으로 정의된다. 시뮬레이터가 추적해야 하는 물리량은 기판을 제외한 도막의 잔류 용제 질량이며, 두 판단을 동일시하면 안 된다. Hempel의 설명서, BASF Glasurit 90 Line 및 Axalta Standoblue의 실제 작업지침은 모두 조건부 시간/외관 기준을 사용하지만 잔류 용제의 보편적인 질량 임계값은 제시하지 않는다. 출처: https://www.hempel.com/en-us/-/media/files/hempel/52041-hmpp-explan-note-doc_web.pdf ; https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/90_Line.pdf ; https://secure.axalta.com/content/dam/NA/HQ/Public/Standox/Documents/tds-eng/SX-TDS-850-Eng.pdf

추천 최소 모델은 면적당 잔류량 q와 도막 온도 T_f를 보존하고, 초기 외부 증발 용량 J_0과 후기 내부수송 용량 k_s(q−q_eq) 중 제한적인 쪽을 사용한다. 두 계수는 제품과 장치에 종속되며 독립적으로 식별해야 한다. 이는 본 보고서의 축약 제안이다. 산업에 가까운 전극 건조 실험에서도 표면 증발에서 내부 기공 전달로 넘어가는 현상이 관측되므로, 표면이 건조해 보이는 순간 용제량을 0으로 지우면 안 된다. 출처: Kumberg 등(2021), Energy Technology 9, 2000889, https://doi.org/10.1002/ente.202000889 ; https://publikationen.bibliothek.kit.edu/1000127917/104586046

| 의사결정 | 이번 관점의 판정 |
|---|---|
| 게임/공정 스케줄링에서 대기시간을 적용 | 공급사 제품별 작업창을 먼저 채택 가능. 이를 물리모델 검증으로 보지 않음 |
| 공기유속·온도 변경 효과를 예측 | 초기/후기 물질전달 축약 모델 후보 채택; 실측 계수 없는 재료는 미보정 상태 |
| 다음 도장 또는 본소성 승인 | 레시피별 작업창, 잔류량 측정 또는 보정된 예측, 품질 승인 조건을 별도로 평가 |
| 생산 결함 확률 | 아직 채택 보류. 잔류 용제–층간 결함의 동일 시편 원시 매칭 및 독립 검증 not found |
| 안전용 농도 및 환기제어 | 공정 모델과 분리. 적용 법규 및 안전 인터록을 대체하지 않음: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107 |

## 1. (a) 경계와 현장 계측

### 1.1 생산 이벤트 경계

제안: coat_end를 t=0으로 삼는다. 분무 중 비산·도포 이전 배합·도포 중 이미 증발한 물질은 이전 단계의 손실이다. 종료는 next_coat_start 또는 main_bake_entry 직전이다. 중간 대기, 운반, 설비 정지, 송풍, 강제 플래시, 냉각을 실제 시간으로 적산한다. 레시피 타이머는 도포 완료 기준인지 건조실 진입 기준인지 분리 저장한다. 예를 들어 Standoblue는 가열 후 냉각과 재도장 시간 상한을 별도로 안내한다. 출처: https://secure.axalta.com/content/dam/NA/HQ/Public/Standox/Documents/tds-eng/SX-TDS-850-Eng.pdf

면적 A[m²]는 실제 도막이 노출된 면적이다. 웹 이송이 일정할 때 길이 L_zone[m]의 구간 체류시간은 t=L_zone/v_web[s]이다. 변화 속도와 정지를 포함할 때는 위치를 적분하고 실제 진입/출구 이벤트를 기록한다. 이 식은 운동학적 정의이며, 아래 산업 R2R 사례를 적용 대상으로 한다. 출처: Capgemini·RWTH Aachen PEM·Fraunhofer FFB(2025), Quality Excellence in Battery Cell Production, §7.1, https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf

### 1.2 표준이 실제로 측정하는 것

| 표준/발행연도 | 계측 대상과 사용법(관행) | 하지 말아야 할 해석 | 원문 URL |
|---|---|---|---|
| ISO 2808:2019 | 습도막·건조막·미경화 분체의 두께 측정, 방법별 적용 범위 | 건조막 두께를 초기 습도막에 대입 | https://www.iso.org/standard/71583.html |
| ISO 2811-1:2023 | 피크노미터에 의한 도료 밀도 | 혼합 전 수지 밀도를 희석 후 습도막 밀도로 사용 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/33/83323.html?browse=tc |
| ISO 3251:2019 | 지정 가열 조건에서 비휘발분 질량비 | 시험 종료 질량을 물리적으로 완전히 무용제인 고형분으로 단정. 잔류·분해 등 영향에 주의 | https://www.iso.org/cms/render/live/es/sites/isoorg/contents/data/standard/07/38/73848.html |
| ISO 3233-1:2019 | 비휘발분 부피 및 건조막 밀도 산정 | 질량 고형분과 부피 고형분 혼용, 임계 안료 부피농도 이상에 무조건 적용 | https://www.iso.org/standard/77255.html |
| ISO 11890-2:2020, Amd 1:2024 | GC 기반 도료 등의 VOC/SVOC 함량, 공개 범위상 질량 기준 0.01% 초과~100% | 도포 전 규제 VOC 함량을 잔류막 용제 질량과 동일시; 물 정량의 대체 | https://www.iso.org/standard/72823.html ; https://www.iso.org/standard/85394.html |
| ASTM F1884-04(2023) | 포장재에서 지정 시간/온도에 방출되는 잔류 용제의 정적 헤드스페이스 GC 측정 | 시험법을 임의의 자동차 도막에 그대로 적용하거나 방출량을 전체 잔류량으로 단정 | https://store.astm.org/f1884-04r23.html |
| ISO 9117-3:2010 | 작은 유리구슬 등을 이용한 표면 건조 상태 시험 | 표면 건조=무용제 또는 본소성 완료. 스토빙 도료 대상 범위 확인 필요 | https://www.iso.org/standard/51943.html |
| ISO 9117-1:2009 | 도막의 through-dry 상태/시간 | 잔류 용제의 성분별 정량값 | https://www.iso.org/standard/52011.html |
| ASTM D5895-25 | 기계식 기록기에 의한 건조/경화 단계 평가 | 다른 건조 시험법의 시각과 동일하다고 가정 | https://store.astm.org/standards/d5895 |
| ISO 2409:2020 | 크로스컷 박리 저항의 등급/합불 비교. 총 두께 250 µm 초과 또는 텍스처 코팅에는 부적합 | 등급을 절대 접착강도 MPa로 환산 | https://www.iso.org/standard/76041.html |
| ISO 4624:2023 | 단층/다층 도막 인장 pull-off 비교 | 파괴 위치를 기록하지 않고 층간 결합력이라고 단정 | https://www.iso.org/standard/83350.html |
| ISO 4628-2:2016 | 기포(blister) 수량 및 크기의 도해 등급 | 핀홀의 원인이나 면적당 개수를 자동 추정 | https://www.iso.org/standard/66399.html |

해당 표준들은 시험 계약을 정한다. 범용 표층 확산계수, 플래시 오프 지배 방정식, 재도장 허용 잔류량을 규정하는 ISO/ASTM/IEC/SEMI/SAE/VDA/VDI의 공개 표준: **not found**. 특히 규제 VOC 시험, 외관 건조, 최종 접착, 실제 잔류 용제의 질량수지를 분리해야 한다.

### 1.3 습도막 초기값의 교차 측정

ISO 2808:2019의 공개 미리보기 §4.3에는 질량차 및 면적과 밀도로 습도막 두께를 계산하는 방법이 제시된다. 휘발이 빠른 막에는 측정 시각이 특히 중요하며 해당 방법의 적용 제한을 확인한다. 출처: https://www.iteh.us/catalog/standards/iso/c7cf7cf8-dc3c-44ae-859c-d23c57debccd/iso-2808-2019

$$
h_0=\frac{m_{\rm coated}(0)-m_{\rm bare}}{\rho_{\rm wet} A}.
$$

h_0[m], m[kg], ρ_wet[kg/m³], A[m²]. 질량 g, 밀도 g/cm³, 면적 m²를 사용하는 경우 동일 식의 수치 결과는 µm이다. 이는 체적/면적의 정의에서 유도된다.

벤더 계측 사례: Elcometer 115 스테인리스 습도막 콤은 20–325 µm 모델 등 총 4개 범위(최대 1250 µm)로 제공된다. 20–325 µm 제품의 75 및 100 µm처럼 인접 눈금 사이에서 판독한다. 제조사 명시 눈금 정확도는 표시값 5% 또는 3 µm 중 큰 값이다. 출처: https://www.elcometer.com/en/coatings-inspection/industrial-finishing-inspection-products/wet-film-powder-thickness/elcometer-115-wet-film-combs-stainless-steel.html ; 사용자 안내서 §3.1 https://downloads.elcometer.com/PDFs/InstructionManuals/MultiLingual/112_115_154_3230_3236_3238.pdf

예시(제안·산술): 75 µm 눈금은 젖고 100 µm 눈금은 젖지 않았다면 명목상 75–100 µm 구간이다. 위 눈금 제조 정확도만 최악 방향으로 적용하면 약 71.25–105 µm 구간이다. 이는 측정불확도 전체가 아니다. 표면 거칠기, 누르는 힘, 콤 각도, 도포 후 지연, 위치 편차는 따로 취급한다. 중앙값 87.5 µm를 정확한 관측값으로 저장하지 말고, lower/upper 및 시각을 함께 저장한다. 동일 도막의 공질량과 즉시 측정한 습질량을 이용해 면적평균을 교차 확인한다.

### 1.4 유틸리티와 실제 경계조건

| 물리 입력 | 현장 권고 | 근거/제한 |
|---|---|---|
| 국소 기상 유속 u[m/s] | 분무 노즐 출구, 건조 노즐, 챔버 평균, 실제 도막 인접부를 구분. 코팅 면의 위치별 유속 지도를 저장 | Kumberg 등, 제트 열전달의 위치 편차 계측 https://doi.org/10.1002/ente.202000889 |
| 유입·배기·재순환 유량 Q[m³/s] | 덕트 유량과 부품에서의 u를 별도 저장. 용제 농도 로그와 결합 | 미국 OSHA 1910.107(d), https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107 |
| 온도 T_g, T_f[K] | 공급 공기, 부품/도막 표면 및 가열판 온도 로그를 구분. IR 방사율 검증 또는 접촉 센서와 교차 비교 | Kumberg 등, §2 및 Fig.6–8 https://publikationen.bibliothek.kit.edu/1000127917/104586046 |
| 유입 습도 RH[%] / 용제 농도 c_g[kg/m³] | 물은 기온과 상대습도/이슬점, 유기용제는 해당 분석기 또는 GC를 사용. 총 VOC 값과 종별 농도를 구분 | ISO 11890-2의 분석 대상 https://www.iso.org/standard/72823.html ; Kumberg 등 https://doi.org/10.1002/ente.202000889 |
| 체류시간 t[s] | PLC/MES 시각 및 실제 웹 속도, 정지, 재가동·구간 변경 로그 | R2R 장치 사례 https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf |
| 도막 초기 성분별 m_i[kg] | 승인 배합, 희석비, 로트 밀도, NV 시험 및 필요한 성분분석으로 결정 | ISO 3251 https://www.iso.org/cms/render/live/es/sites/isoorg/contents/data/standard/07/38/73848.html ; Shimadzu HS-GC 사례 https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/applications/application_note/24537/an_01-00738-en.pdf |

풍속계 숫자 사례(관행): TSI VelociCalc 9565 Series Operation and Service Manual, revision H(2023), Appendix A의 열식 센서 스펙은 0–50 m/s, 정확도는 판독값의 3% 또는 0.015 m/s 중 큰 값, 표시 분해능 0.01 m/s다. 온도 −10~60°C에서 ±0.3°C, RH 5–95%에서 ±3%RH라는 해당 센서 사양도 제시한다. 출처: https://tsi.com/getmedia/a5a9f877-42e7-438b-b589-2911018f0acb/9565-VelociCalc_Op_Svc_Mnl_6004851%3Fext%3D.pdf

산술 예: 0.1 m/s에서 제조사 풍속 정확도 하한 0.015 m/s는 판독값 대비 15%, 0.5 m/s에서 3%이다. 저속 조건의 k_g 보정은 이러한 한계와 공간 편차를 고려한다. 장비의 공정 온도 및 가연성 분위기 사용 적합성, 교정 조건·프로브 종류·실제 센서 성적서는 현장 확인이 필요하다. 위 사양은 폭발위험 장소 사용 허가나 완성된 계측불확도 예산이 아니다.

미국 OSHA 1910.107(b)(5)(i)의 건식 필터형 분무 부스에 대한 기준은 통상 비정전 분무의 단면/전면 평균 100 ft/min(0.508 m/s), 정전 도장은 조건에 따라 60 ft/min(0.3048 m/s)이다. 이것은 분무 부스의 해당 법적 환기 조건이지 도막 경계의 물질전달 유속 또는 플래시 오프 적정 유속이 아니다. (d)의 분무 배기 및 환기 지속 요구, (j)의 건조/경화 관련 안전 요건을 별도로 검토한다. 미국 규정을 한국/유럽 현장의 준수 판정으로 자동 이식하지 않는다. 출처: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107

## 2. (a의 연장) 용제 휘발성 및 실제 작업표의 수치

### 2.1 벤더 상대 증발속도: 순위에만 사용

Eastman의 용제 비교 도구는 n-butyl acetate=1로 정규화한 상대 증발속도(RER)를 제공한다. 출처: Eastman, E-solvents property comparison, https://ws.eastman.com/Wizards/Esolvents/ESolvProperty.asp?Property=288&Solvent=1&printer=true

| 성분 | RER (무차원, 해당 벤더 표) |
|---|---:|
| Acetone | 6.3 |
| Ethyl acetate, urethane grade | 4.1 |
| MEK | 3.8 |
| Isopropanol | 1.7 |
| n-Butyl acetate (기준) | 1 |
| EB (ethylene glycol monobutyl ether) | 0.09 |
| NMP | 0.04 |
| DB (diethylene glycol monobutyl ether) | 0.003 |

해당 도구의 시험 온도, 노출 면적, 경계층, 원시 곡선 및 불확도: not found. 위 값으로 배합 설계의 빠른/느린 용제 후보를 식별할 수 있지만 s⁻¹ 단위의 속도상수, 수지 내부 D[m²/s], 생산 플래시 시간으로 직접 바꾸지 않는다. 특히 혼합용제의 조성 변화와 수지 표면 농축은 순수 용제 상대값으로 설명되지 않는다. 현장의 구체 사례 및 기작 근거: 덴마크 환경청(2006) §2.1.1, https://www2.mst.dk/udgiv/publications/2006/87-7052-137-9/html/kap02_eng.htm ; 기존 M128 기작 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md

### 2.2 도료 제조사별 작업창

| 공급사 문서 | 구체적인 작업표 지침(관행) | 시뮬레이터에 저장할 내용 / 해석 한계 |
|---|---|---|
| BASF Glasurit 90 Line, 02/2024, pp.1–2 | 매트해지는 표면 상태와 시간으로 플래시 안내. 클리어코트 적용 전 약 2–3분의 지침과 각 코트 사이 20°C에서 약 5분의 별도 지침이 있음. 명시 막두께 10–15 µm를 습도막으로 가정하지 않음 | 코트 사이와 최종 플래시를 구분. 송풍, 온도, 배합에 따른 제품별 선택지. https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/90_Line.pdf |
| Axalta Standox Standoblue TDS 850, p.6 | 마지막 베이스코트 완전 매트 상태, 강제 조건의 한 선택지는 45°C 5–10분 및 5분 냉각. 20°C에서 72시간 안에 재도장 | 최단 및 최장 시간, 냉각 종료, 표면상태의 별도 검사. 모든 Standox 제품에 확대 금지. https://secure.axalta.com/content/dam/NA/HQ/Public/Standox/Documents/tds-eng/SX-TDS-850-Eng.pdf |
| Hempel, Explanatory Notes, p.6 | 지정 막두께·온도·양호한 환기 등을 전제로 재도장 최소시간을 안내. 막두께가 50% 증가하면 최소 재도장 시간이 약 1.7배, 100% 증가하면 약 2.4배라는 경험적 예 | 두께 보정은 해당 지침의 영역에 한정. 최장 재도장 간격은 높은 표면온도 등과 관련. https://www.hempel.com/en-us/-/media/files/hempel/52041-hmpp-explan-note-doc_web.pdf |

Hempel 지침을 간단히 근사하는 **작업창** 모델 제안:

$$
t_{\min}(h)\simeq t_{\min,0}(h/h_{\rm ref})^{n_h}.
$$

h와 h_ref는 같은 정의의 막두께, t_min[s], n_h[1]. 지침의 두 수치에서 각각 n_h=ln(1.7)/ln(1.5)=1.31, ln(2.4)/ln(2)=1.26. h_ref~2h_ref 구간의 보간 편의를 위해 n_h≈1.3을 시험 후보로 삼을 수 있다. 이는 제품군의 경험적 시간 보정에서 유도한 값이지 분자 확산계수 또는 물리적 잔류량의 실측 지수는 아니다. 제품별 TDS의 동일 두께 기준을 사용하고 그 밖의 막두께로 외삽하지 않는다. 출처: 위 Hempel 설명서. 벤더가 제시하는 보정식의 반복 분산 및 개별 제품 독립 검증: not found.

### 2.3 배합별 초기 상태를 만드는 사례

Standoblue TDS 850 p.6의 ready-to-spray 성상 데이터에는 점도 조절제 비율에 따라 다음 값이 제시된다. 출처: https://secure.axalta.com/content/dam/NA/HQ/Public/Standox/Documents/tds-eng/SX-TDS-850-Eng.pdf

| TDS 구분 | 밀도 g/L | 총 휘발분 질량% | 물 질량% | 차감으로 구한 물 이외 휘발분 질량% |
|---|---:|---:|---:|---:|
| Solid, 20% viscosity adjuster | 1086 | 75.3 | 68.7 | 6.6 |
| Effect, 30% viscosity adjuster | 1031 | 80.1 | 70.1 | 10.0 |

마지막 열은 두 질량비의 차로 계산한 값으로 규제상 VOC와 동일한 정의라고 주장하지 않는다. 예시 계산: 첫 번째 배합으로 h_0=100 µm를 임의로 가정하면 q_wet,0=108.6 g/m², 초기 총 휘발분 81.78 g/m², 물 74.61 g/m², 물 이외 휘발분 7.17 g/m², NV 차감 26.82 g/m²다. 100 µm는 설명을 위한 가정이며 해당 제품 추천 두께가 아니다. 또한 NV 시험 정의 때문에 26.82를 실제 절대 고형분으로 사용하기 전 회수율을 확인한다(ISO 3251:2019). 출처: 위 Axalta TDS 및 https://www.iso.org/cms/render/live/es/sites/isoorg/contents/data/standard/07/38/73848.html

## 3. (b) 현장 계측에 맞춘 지배식

### 3.1 질량수지와 분모

제안하는 최소 데이터는 각 부품/노출면/코트의 초기 습윤 면적질량, 비휘발 기준 질량, 물 및 대표 유기 용제 질량, 온도와 실제 시간 이력이다. 현장 TDS는 초기값의 범위를 제공할 수 있으나 보정된 질량계 및 별도 NV/GC 시험을 우선한다. 출처: ISO 2808·3251 및 위 Standoblue 문서.

$$
q_i=\frac{m_i}{A},\quad
q_d=\frac{m_d}{A},\quad X_i=\frac{q_i}{q_d},\quad
R_i=100\frac{q_i}{q_i(0)},\quad
w_s=\frac{\sum_i q_i}{q_d+\sum_i q_i}.
$$

q_i, q_d[kg/m²]; m_i는 현재 잔류 성분 질량[kg], m_d는 기준 고형분 질량[kg]. X_i[kg/kg dry solid], R_i[% initial solvent], w_s[kg/kg current wet coating]. 초기 q_i=0이면 R_i는 정의하지 않는다. 한 번의 총질량 변화만으로 개별 성분의 q_i를 식별할 수 없으므로, 단일 용제 모델 또는 묶음 유효 용제 모델의 적용범위를 명시한다.

$$
\dot q_i=-J_i,\qquad
q_i(t_{n+1})=q_i(t_n)-\int_{t_n}^{t_{n+1}}J_i(t)\,dt .
$$

J_i[kg/(m²·s)]는 외부 방향 플럭스. 기판 불투과, 비휘발분 일정, 반응에 따른 질량 변화 무시 가정의 물질보존식이다. 산화 건조에서는 산소 흡수 때문에 중량만으로 잔류 용제를 계산할 수 없다. 실제 도료의 물리/화학 건조 구분: 덴마크 환경청(2006), Working Report No.20, §2.1, https://www2.mst.dk/udgiv/publications/2006/87-7052-137-9/html/kap02_eng.htm

### 3.2 초기 외부 증발: 측정된 경계로부터 산정

$$
p_i^*=a_i(\mathbf q,T_f)p_{\rm sat,i}(T_f),\quad
c_i^*=\frac{M_i p_i^*}{R_g T_f},\qquad
J_{g,i}=k_{g,i}(c_i^*-c_{g,i}).
$$

p_i^*, p_sat[Pa], 활동도 a_i[1], M_i[kg/mol], R_g[J/(mol·K)], T_f[K], 기체 질량농도 c[kg/m³], k_g[m/s]. 희박 기상·일관된 계면 농도 기준의 선형 전달식. 온도차/증기분율이 큰 경우 열·물질전달 결합 및 적합한 농도 기준을 사용한다. 기존 원문의 기작 및 기체 물성 자료를 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md . 산업에 가까운 제트 전달 및 실험 검증 예: https://doi.org/10.1002/ente.202000889

현장 보정 절차(제안): 기판 위 알려진 액막의 초기 면적당 질량 기울기에서 J_0를 산정하고, 같은 시각 T_f 및 c_g와 별도 평형자료로부터 k_g=J_0/(c_i^*−c_g)를 구한다. 분모가 계측 노이즈 수준이면 식별하지 않는다. 순수 액막은 기막 보정용이며 수지막의 후반 계수를 동시에 정하는 시험은 아니다. 로딩된 설비의 열전달 계수 α를 별도 실험으로 확보한 후 열·물질전달 상사를 검토할 수 있지만 상사 가정과 기체 물성·형상이 맞아야 한다(Kumberg 등, Table 4, https://publikationen.bibliothek.kit.edu/1000127917/104586046).

### 3.3 농축층/스킨: 물리적 경계와 최소 경험식

스킨이 실제로 존재하고 그 안에서 준정상 일차원 전달이 가능하면

$$
J_{\rm skin,i}=\frac{D_{{\rm skin},i}}{\delta}(C_{b,i}-C_{s,i}).
$$

D_skin[m²/s], δ[m], 내부 및 표면 농도 C_b,C_s[kg/m³]. 외부와 내부의 계면 플럭스는 같아야 한다. 선형 국소 평형 c_i^*=H_i C_s,i를 쓰면

$$
J_i=\frac{C_{b,i}-c_{g,i}/H_i}
{\delta/D_{{\rm skin},i}+1/(H_i k_{g,i})}.
$$

H_i[1], 각 저항[s/m]. 이 식은 두 플럭스의 연립으로 유도한다. 농도 의존 D 및 활성도를 가진 상세 모델은 기존 원문을 참조한다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md . 스킨의 존재/두께는 중량곡선만으로 증명되지 않는다. 배터리 전극에서 내부 기공 비움 및 수송은 치밀 수지의 스킨과 다르다: Kumberg 등 https://doi.org/10.1002/ente.202000889 .

**실무 최소 축약 제안(P0):** 재료/설비 조합별 한 성분 또는 유효 성분 묶음의 초기 용량 J_0와 후기 감률계수 k_s를 계측해

$$
x=q-q_{\rm eq},\qquad \dot q=-\min(J_0,k_s x),\quad x\ge 0.
$$

J_0(T_f,u,c_g)[kg/(m²·s)], k_s(T_f,h,\mathrm{recipe})[s⁻¹], q_eq[kg/m²]는 지정 환경에서의 평형 잔류량. 기막 지배 구간은 일정속도에 가깝고 후기에는 내부 저항을 나타내는 감률 구간이 된다. 전극 파일럿/제트 시험의 건조속도 변화가 설계 동기이며, 이 min 함수 자체를 문헌이 검증한 보편식이라고 주장하지 않는다. 출처: https://doi.org/10.1002/ente.202000889 ; https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf

예를 들어 단순 C_b≈q/h_eff 가정 아래 k_s≈D_skin/(δ h_eff)로 해석할 수 있다. h_eff[m]와 δ[m]를 따로 관측하지 못하면 k_s를 유효 속도상수로만 기록한다. J_0가 일정하고 x>J_0/k_s라면 선형 감소, 이하에서는 지수 감소다. 이 경험식은 두 저항을 정확히 직렬 합산한 식과 동일하지 않다. 경계 전환 근처에서 실제 실험과 일치하지 않으면 위 비선형 직렬저항 또는 두 구획 모델로 승격한다.

가열 이력이 빠르게 변하거나 가열 초기의 증발 지연이 크면 T_f(t)를 측정해 J_0에 반영한다. 기존 공통 엔진의 열수지와 연결하는 선택지는

$$
C_{\rm th}\frac{dT_f}{dt}=\alpha A(T_g-T_f)+\dot Q_{\rm rad}+\dot Q_{\rm contact}-A\sum_i J_i\Delta H_{{\rm vap},i}.
$$

C_th[J/K], α[W/(m²·K)], 각 열량률[W], 증발잠열[J/kg]. 해당 방정식은 집중 열용량 에너지보존식의 축약이며 내부 온도구배, 반응열, 복사·접촉 조건에 맞춰 확장한다. 산업 시험에서 도막 온도와 공기 설정온도를 구분해야 함을 보여주는 자료: https://doi.org/10.1002/ente.202000889 ; 위 Capgemini 보고서 Fig.7.

### 3.4 이산 갱신: 이벤트 사이 정확 적분

상수 J_0>0, k_s>0, q_eq를 가정하는 한 서브스텝 Δt[s]에서 x_*=J_0/k_s, x_n=q_n−q_eq이다. 아래는 P0의 직접 해이며 경험계수 보정과 별개의 수치 구현이다.

- x_n≤x_*: x_{n+1}=x_n exp(−k_s Δt).
- x_n>x_*이고 Δt≤τ_*=(x_n−x_*)/J_0: x_{n+1}=x_n−J_0Δt.
- x_n>x_*이고 Δt>τ_*: x_{n+1}=x_* exp[−k_s(Δt−τ_*)].
- q_{n+1}=q_eq+x_{n+1}. J_0=0인 건조전용 모델은 제거량 0, k_s 미식별인 경우에는 후반 예측을 보류한다.

실제 송풍/온도/농도 변경, 도포 및 이송 이벤트에서 스텝을 자른다. 입력 변화가 심하면 시간 수렴시험 및 작은 서브스텝을 사용한다. x<0인 흡수/응축 영역을 0으로 잘라 정상으로 처리하지 않고 별도 상태로 보고한다. 다음 코트가 추가되면 이전 잔류량을 다음 단계에 이관한다. 가스 농도 동적 결합에는 증발분을 공기/회수 계정에 같은 질량으로 넣는다. 수치 검사: 무증발 보존, 선형/지수 구간 해석해, 전환 연속, 잔류 비음수, Δt/2 비교, 이벤트 분할 및 상태 저장-복원 일치. 이것들은 본 보고서의 구현 및 시험 제안이다.

## 4. (c) 실무 계수의 크기, 측정 조건, 적용 한계

### 4.1 산업적으로 재현 가능한 독립 계측 사례

Jana Kumberg, Michael Baunach, Jochen C. Eser, Andreas Altvater, Philip Scharfer, Wilhelm Schabel (2021), Investigation of Drying Curves of Lithium-Ion Battery Electrodes with a New Gravimetrical Double-Side Batch Dryer Concept Including Setup Characterization and Model Simulations, Energy Technology 9, 2000889. 원문 https://doi.org/10.1002/ente.202000889 ; 공개 PDF https://publikationen.bibliothek.kit.edu/1000127917/104586046 .

| 보고 위치 | 숫자와 종류 | 사용 제한 |
|---|---|---|
| §2, Table 2 | 흑연계 수성 전극 건조 시험, 슬러리 고형분 44%; 주 건조부 80°C, 하부 50°C, 노즐 간격 20 mm | 특정 양면 가열 및 제트 장치 |
| Fig.4 | 20 mm 조건에서 국소 계측을 종합한 열전달 계수의 대표값 약 30–55.8 W/(m²·K) | 대류 열전달 α이지 용제 확산 D 아님 |
| Table 4 | 독립 액정 열전달 계측 기반 α=35 W/(m²·K), 계산 초기 건조속도 0.79 g/(m²·s). 질량곡선 기반 역추정 α=39.3 W/(m²·K), 초기속도 0.89 g/(m²·s) | 앞 값과 뒤 값의 식별 경로 다름; 같은 곡선으로 맞춘 계수는 독립 검증 아님 |
| §3, 모델 계수 | 상사로 구한 β=0.0381 m/s 및 기공 유효확산 9.5×10⁻⁶ m²/s, Bi′=0.3529 | 유효 기공 수송이며 밀집 수지 스킨 D로 사용 불가. β의 구동력과 상사 조건 유지 |
| Table 3 | 건조 도막 로딩 72±5 g/m², 두께 83±5 µm, 기공률 0.57 | 해당 전극 구조. ±는 표의 산포이며 전체 확대불확도와 구별 |

위 수치는 개별 실험과 모델의 비교이며 다른 분무 도막에 권장하는 계수 범위가 아니다. 특히 열전달 독립 측정과 건조 질량 역추정의 차이를 보정 이력으로 저장할 만하다. Fig.8에서 필름 수축 종료 이후에도 일정속도 구간이 이어지므로 수축 종료 하나만으로 후기 확산 모드를 켜지 않는다. 출처: 위 논문 §3 및 Fig.8–10. 원시 시간별 데이터 및 각 센서 교정성적서: not found.

### 4.2 정부 산업보고서의 용제 증발 모델 숫자: 참조 민감도이지 측정 데이터가 아니다

덴마크 환경청, Working Report No.20 (2006), §2.1.1 Table 2.1은 탄화수소계 용제 Exxsol D60을 90 wt% undecane, 10 wt% butylcyclohexane으로 근사하고 초기 약 50 g/m²의 증발을 계산한다. 출처: https://www2.mst.dk/udgiv/publications/2006/87-7052-137-9/html/kap02_eng.htm

| 공기온도 °C | 유속 m/s | 초기 계산 J g/(m²·min) | 50% 증발 min | 90% 증발 min |
|---:|---:|---:|---:|---:|
| 23 | 0.1 | 0.16 | 170 | 320 |
| 23 | 0.2 | 0.26 | 110 | 200 |
| 23 | 0.3 | 0.34 | 80 | 150 |
| 30 | 0.1 | 0.27 | 100 | 185 |
| 30 | 0.2 | 0.44 | 60 | 115 |
| 30 | 0.3 | 0.58 | 46 | 87 |

이는 계산 결과이며 수지 스킨을 독립 실험한 표가 아니다. J의 SI 환산은 값×10⁻³/60 kg/(m²·s). 온도 및 유속 증가에 대한 외부 증발 모듈의 방향성 검사 후보로만 사용한다. 23°C의 0.1→0.3 m/s에서 초기 플럭스는 계산상 약 2.13배이다. 이를 모든 도료가 같은 비율로 가속된다는 주장으로 사용하지 않는다. 입력 물성의 불확도 및 해당 혼합물 독립 중량곡선: not found.

### 4.3 실제 작업창/계수와 엔진의 관계

| 항목 | 실무 근거의 종류 | 채택 여부 |
|---|---|---|
| 희석제 상대 휘발성 약 0.003–6.3 (위 선택 사례) | Eastman 상대 비교, 시험조건 미확인 https://ws.eastman.com/Wizards/Esolvents/ESolvProperty.asp?Property=288&Solvent=1&printer=true | 분류용, s⁻¹ 변환 금지 |
| 두께 의존 최소시간 n_h≈1.3 | Hempel 작업창 수치에서 본 보고서가 계산 https://www.hempel.com/en-us/-/media/files/hempel/52041-hmpp-explan-note-doc_web.pdf | 조건부 시간 보간 후보; D/h² 지수로 대체 금지 |
| α, β, 기공 D | Kumberg 등 실험/역추정/상사 https://doi.org/10.1002/ente.202000889 | 그 장치·재료에서만 비교 |
| 모든 도료의 D_skin, δ, k_s, q_eq 및 전환 임계 잔류량 | 독립 계수 범위 및 교정불확도 | not found |
| 실무 최소/최대 재도장 간격 | 제품 TDS https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/90_Line.pdf ; https://secure.axalta.com/content/dam/NA/HQ/Public/Standox/Documents/tds-eng/SX-TDS-850-Eng.pdf | 제품/배합/온도/막두께/방법별 별도 레코드 |

### 4.4 모델을 중단하거나 확장할 조건

- 온도·유속·습도·두께·배합이 보정 영역 밖: 계수를 고정 외삽하지 않는다. Hempel 및 Axalta TDS는 실제 작업조건을 전제로 한다. https://www.hempel.com/en-us/-/media/files/hempel/52041-hmpp-explan-note-doc_web.pdf ; https://secure.axalta.com/content/dam/NA/HQ/Public/Standox/Documents/tds-eng/SX-TDS-850-Eng.pdf
- 표층 농축 및 확산 제한 때문에 총량과 표면 상태가 달라짐: 표면 건조 시험으로 전체 질량을 지우지 말고 내부 상태 또는 두 구획으로 승격. ISO 9117-3의 측정 대상 https://www.iso.org/standard/51943.html ; 기존 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M128/webgpt.md .
- 다공 전극, 기공 수송, 바인더 이동, 국소 노즐 불균일: 전극 전용 모드 및 위치 분할. https://doi.org/10.1002/ente.202000889 .
- 반응성 도료, 산화 중 산소 흡수, 화학적 경화로 인한 비휘발 기준 변화: 중량법의 단순 고형분 불변 가정을 중단하고 독립 성분 정량 및 반응 상태를 도입. https://www2.mst.dk/udgiv/publications/2006/87-7052-137-9/html/kap02_eng.htm ; https://www.iso.org/cms/render/live/es/sites/isoorg/contents/data/standard/07/38/73848.html
- 최장 재도장 간격 초과, 재용해, 층간 결합력 저하: 물리적 잔류량이 감소했다고 해서 품질이 단조롭게 좋아진다고 가정 금지. 아래 Heller 등 층간 연구 https://link.springer.com/article/10.1007/s11998-025-01140-5 .
- 안전성: 배기, 방폭 적합성, 인터록 등은 별도 규정에 의한 설계. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107 .

보편적으로 사용할 수 있는 작동영역의 수치 경계(예: 스킨 임계 Bi, D_skin의 공통 하한, 재도장 허용 g/m²): not found.

## 5. (d) 공개 중량곡선, 잔류 용제 분석, 후속 층간 품질 데이터

### 5.1 데이터 등록표 — 무엇이 실제 관측값인가

| ID | 저자·연도·발행처 | 공개 위치 | 관측량 및 불확도 / 제약 |
|---|---|---|---|
| P1 | Kumberg 등(2021), Energy Technology 9, 2000889 | Fig.8 시간별 건조곡선 및 온도(약 p.10), Fig.10 측정–모델 비교, Table 2–4 조건·계수 | §2 Sartorius MC1 LC12005 저울, 이송 후 약 1초 규모의 계측 지연, 노출면 약 9×9 cm. Fig.8은 반복 실험 평균. 점별 저울 확대불확도와 CSV not found. https://publikationen.bibliothek.kit.edu/1000127917/104586046 |
| P2 | Capgemini·RWTH Aachen PEM·Fraunhofer FFB(2025), 산업 백서 Quality Excellence in Battery Cell Production | §6.1–6.2, pp.18–19 Fig.7/9, §7.1 pp.20–21 Eq.(8), Table 2는 다음 면 pp.22–23 | 중량 신호 평활 후 공개 비교곡선, R2R 출구 수분 및 인장강도. 센서별 정확도, 미평활 시계열, 전체 반복수 및 분모가 명확한 모델오차 표 not found. https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf |
| P3 | Arisa Suzuki, Yu Nagao(2024), Shimadzu Application News 01-00738-EN | p.1 Table 1–3, Fig.2; 후반 Fig.7–8 건조조건별 크로마토그램/비교 | 잔류 NMP GC-FID, 표준 용액 피크면적 RSD 및 전극별 ppm. 기지 매트릭스 회수율/전체 불확도 및 질량-시간 동시 로그 not found. https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/applications/application_note/24537/an_01-00738-en.pdf |
| P4 | Luis Heller, Pascal Guth, Markus Schackmann, Søren Kiil, Kim Dam-Johansen(2025 온라인, 2026 권호), Journal of Coatings Technology and Research 23, 391–401 | Table 3 코팅 구성/재도장 간격, Fig.3 측정 반복성, Fig.4–5 강도·파괴 양상 | 해양용 다층 실리콘계 도막의 정량 pull-off. 표준 계측 조건 수정, 반복 산포. 잔류 용제 정량과 짝지은 원자료 not found. https://link.springer.com/article/10.1007/s11998-025-01140-5 |

데이터 상태를 구분한다: 공개 그림/표 있음 ≠ 원시 CSV 있음 ≠ 독립 정확도 승인. 공개 보고서에 개별 기기의 교정 추적성/불확도가 없으면 제조사 사양을 시험 당시 실측 오차로 채워 넣지 않는다.

### 5.2 산업 백서의 실험 및 R2R 품질 표

Capgemini·RWTH Aachen PEM·Fraunhofer FFB, 2025, §6.1–6.2는 건조 조건을 바꾼 시험과 모델 보정을 보고한다. 대표 Fig.9 조건은 80°C 공급공기, 2.3 m/s, 건조 로딩 7.75 mg/cm²(77.5 g/m²)다. 순수 물로 근사한 모델은 저자 보고 최대 약 20% 편차, 한 시험에 보정한 모델은 곡선 대부분에서 약 10% 이내 편차였다. 모델 보정 시 사용한 동일 곡선을 독립 검증이라 할 수 없고, 이 수치는 논문의 표현에 따른 편차이지 본 보고서가 계산한 RMSE나 허용오차가 아니다. 출처: https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf

별도의 R2R 설비는 3 m 건조 길이, 1–3 m/min의 이송속도, 목표 건조막 로딩 약 7 mg/cm²를 다룬다. 운동학으로 계산한 체류시간은 각각 180–60 s이다. 동일 백서 Table 2의 공개 세 행:

| 이송 m/min | 노즐 유량 m³/h | 출구 잔류 수분 % | 인장강도 N/cm² | 저자 평가 |
|---:|---:|---:|---:|---|
| 1 | 990 | 2.1 | 90.4 | 과건조 |
| 1 | 810 | 3.2 | 90.8 | 품질 충분 |
| 1 | 690 | 8.2 | 88.4 | 건조 부족 |

출처: 위 백서 §7.1–7.2, Eq.(8–9), Table 2. 이 수치는 공개 산업 사례의 일부이며 합격 한계의 보편성, 배치 반복 분산, 개별 조건 온도/유속장 및 수분 이력 전체는 not found.

백서 Eq.(8)의 잔류 수분 분모:

$$
x_M=\frac{m_{\rm wet}-m_{\rm dry}}{m_{\rm wet}-m_{\rm cc}}.
$$

m_wet[kg]은 오븐 출구 전극(집전체 포함)의 질량, m_dry[kg]은 해당 시험에서 건조 후 질량, m_cc[kg]은 집전체 질량이다. x_M은 현재 습윤 코팅 질량 대비 수분 비율이며 표의 %는 100x_M이다. 단일 물 용제 및 일정 기준 고형분 가정 아래 q_water=q_d x_M/(1−x_M). 예시로 목표 q_d=70 g/m²를 대입하면 세 조건에서 약 1.50, 2.31, 6.25 g/m²이다(목표 로딩을 사용한 산술 예시; 개별 시편 실측 q_d not found). Eq.(9)의 인장강도는 최대 파괴력/인장 시험면적, 1 N/cm²=0.01 MPa. 이 전극의 시험은 전극 구조의 기계적 안정성 비교이며 자동차 다층 도장 결함 시험은 아니다.

**실무적 차이:** 이 사례에서는 가장 낮은 수분 조건을 최적이라고 선택하지 않았다. 그러나 세 행만으로 통계적 차이, 수분 단독의 인과관계 또는 일반적인 최적값을 확정할 수 없다. 생산 레시피는 잔류량 상한뿐 아니라 품질 및 비용과 함께 판단할 필요가 있다는 설계 동기다.

### 5.3 벤더가 제공하는 실제 ppm 측정 및 표 오류

Shimadzu Application News 01-00738-EN, Suzuki & Nagao, 2024, Measurement of Residual NMP in Lithium-Ion Battery Electrodes 관련 HS-GC 분석 자료. 출처: https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/applications/application_note/24537/an_01-00738-en.pdf

- Table 1: 10 mm 정사각 전극 시료를 20 mL 바이알에 넣고 180°C, 30분의 헤드스페이스 조건으로 분석. 시험기 내부에서의 추출 조건이지 생산 건조 조건 또는 무용제 보장 조건이 아니다.
- Table 2: NMP 표준량 20.6, 206, 2060 ng에서 피크면적 RSD(n=5)가 각각 3.18%, 1.19%, 1.94%. Fig.2 검량선의 R²>0.9999. RSD는 반복성, R²는 선형 관계의 지표이지 회수율 또는 절대 정확도의 증명 아님.
- Table 3: 공개 전극 시료의 질량 및 NMP 추정량. 아래 표에서 원문 표시값과 직접 계산값을 분리했다.

| 시료 | 시료 질량 mg | 원문 NMP ng | 원문 ppm | ng/mg로 계산 ppm |
|---|---:|---:|---:|---:|
| 1 | 11.30 | 32.30 | 3.12 | 2.86 |
| 2 | 12.51 | 34.40 | 2.75 | 2.75 |
| 3 | 12.79 | 30.85 | 2.41 | 2.41 |

$$
c_{\rm NMP,ppm}=\frac{m_{\rm NMP}[{\rm ng}]}{m_{\rm sample}[{\rm mg}]}.
$$

단위는 µg/g=질량 ppm이다. 시료 1의 직접 계산과 원문 표기 불일치 및 원문 평균 NMP 33.5 ng와 개별값의 산술 평균 약 32.52 ng 불일치를 확인했다. 원자료 수정 사유/정정판: not found. 시료 1은 정답지 사용 보류, 원문/계산 컬럼 모두 보존한다. 분모에서 금속 집전체를 제외했는지도 명확한 근거를 확보하지 못했다. 검량·매트릭스 회수율·바이알 가열 중 반응/분해·검출한계를 포함하는 전체 불확도 not found.

Fig.7–8에는 80°C에서 10/30/60분, 120°C에서 30분 및 80°C 30분 후 120°C 진공 overnight 조건의 비교가 있다. 공개 피크면적 비교를 용제 질량의 전체 건조곡선으로 간주하지 않는다. 실무에서는 GC 결과와 연속 칭량을 독립 관측량으로 매칭하는 편이 적합하다.

### 5.4 다음 도장 후 층간 결함: 실제 접착 측정에서 무엇이 달라지는가

Heller, Guth, Schackmann, Kiil, Dam-Johansen, Accurate adhesion measurements of silicone-based marine coatings: an optimized pull-off method procedure, Journal of Coatings Technology and Research 23, 391–401 (2026; 온라인 2025-09-16). https://link.springer.com/article/10.1007/s11998-025-01140-5 ; DOI https://doi.org/10.1007/s11998-025-01140-5

해양용 실리콘계 다층 코팅은 접착 및 파괴 방식의 특성 때문에 일반 pull-off 시험을 그대로 적용하기 어렵다. 연구진은 접착제, 돌리 부착, 하중 증가율, 표면 준비 및 파괴면 영상 판독을 개선했다. 실제 코팅 조립 조건의 예는 25°C, 75% RH, primer→tie coat 2.5–3.5시간, tie→top coat 16–18시간이다. 최장 간격 및 해수 침지로 층간 실패 위치가 변할 수 있었으며, 강도만으로 모든 약한 계면을 설명할 수 없었다. 출처: 위 논문 Experimental section, Table 3, Fig.5.

계측 사례: Elcometer 510, 20 mm 돌리, 0.1 MPa/s 하중 상승률. 장비 제조 정확도 약 ±1%라는 기술과 실험 산포는 별개다. Fig.3의 개선 전후 상대 산포는 약 25%에서 4–8%로 낮아졌으며 조건별 7–10개 인장 시험이 수행됐다. Fig.4의 primer/tie 사례 약 2.08±0.06 MPa는 응집파괴, primer/top 사례 약 1.32±0.06 MPa는 주로 접착파괴라는 서로 다른 적층 구조의 결과다. 두 숫자를 간격 하나의 효과로 보지 않는다. 출처: 위 논문 Fig.3–4 및 시험방법. 원시 시편별 하중–시간 및 잔류 용제 측정량: not found.

품질 관측량의 정의(ISO 4624에 맞춰 본 프로젝트가 제안):

$$
\sigma_{\rm pull}=\frac{F_{\rm break}}{A_{\rm dolly}}\quad[\mathrm{Pa}],\qquad
f_j=100\frac{A_{\rm failure,j}}{A_{\rm dolly}}\quad[\%].
$$

F_break[N], A_dolly[m²], A_failure,j[m²]는 파괴면 중 위치 j의 면적. 도막–기판, primer–tie, tie–top, 응집 파괴 및 시험용 접착제 파괴를 분리한다. 등급 시험에서는 ISO 2409의 순서척도를 그대로 저장한다. 출처: https://www.iso.org/standard/83350.html ; https://www.iso.org/standard/76041.html ; 위 Heller 연구.

핀홀/기포의 직접 계수는 N_def/A_inspected[개/m²], 면적률 100A_def/A_inspected[%]로 설계하며 관찰한 면적, 최소 검출 크기, 결함 유형을 기록한다. ISO 4628-2의 기포 도해 등급은 면적당 개수와 서로 다른 관측량으로 저장한다. 출처: https://www.iso.org/standard/66399.html ; 기존 M128의 자동차 핀홀 직접 관측 사례 https://doi.org/10.1016/j.cep.2010.08.021 (이번 보고서의 중복 최소화를 위한 교차참조).

**요청한 동일 시편에서 플래시 종료 성분별 잔류량, 다음 도장 후 핀홀/층간 박리, 실제 T/u/dwell 전체, 계측 불확도까지 함께 공개한 원시 표: not found.** P1–P4를 억지로 연결해 가짜 짝 데이터로 만들지 않는다.

## 6. (e) 사전 고정 독립 검증

### 6.1 공개 사례를 이용한 조건 이동 시험(조건부)

우선 후보 P1 Kumberg 등 Fig.8 및 Table 2–4: 액정법으로 독립 측정한 α=35 W/(m²·K)를 사용하고, 실제 슬러리/기판 정보 및 장치 조건을 입력한 뒤 Fig.8의 중량 및 온도 이력을 평가한다. 건조곡선을 보고 보정한 α=39.3은 이 시험의 독립 입력으로 사용하지 않는다. 출처: https://doi.org/10.1002/ente.202000889 ; https://publikationen.bibliothek.kit.edu/1000127917/104586046

| 항목 | 동결 후보 |
|---|---|
| 보정 입력 | 독립 열전달 측정, 용제/기판 물성, 별도 쿠폰 초기/후기 감률 실험. Fig.8 시험의 출력 사용 금지 |
| 시험 입력 이력 | 80°C 건조 공급 및 50°C 하부, 20 mm 노즐 간격, 실제 습도/온도/유량 계측 이력. 슬러리 44% 고형분에서 명목 X_0=0.56/0.44=1.273 kg/kg. 실측 초기질량/이송 손실 우선 |
| 예측 관측량 | Fig.8의 dry basis X(t)[kg/kg], q_water=Xq_d[g/m²], 도막 온도[°C], 지정 시점의 종료 잔류량 |
| 오차 | X의 kg/kg, q의 g/m², 온도 °C, 목표 도달시간 s를 별도 채점 |
| 공개자료 한계 | 전체 습도/국소 유속/시편별 초기 질량/온도와 불확도 원시 로그 not found. 완전한 입력 조건 확정 전 합격 판정 보류 |

P2 산업 R2R의 810 m³/h 행도 입력 이동 시험 후보로 등록한다. 3 m, 1 m/min의 180 s 통과, 명목 70 g/m² 건조 로딩, 물 기반 조성 및 공급 노즐 유량을 입력으로 고정할 수 있다. 그러나 이 행의 결과(3.2%)는 이미 공개 표에서 확인했으며 전체 온도·습도·초기 로딩 기록도 없다. 따라서 retrospective benchmark이지 진정한 블라인드 검증은 아니다. 동일 명목 조건의 새로운 봉인 배치, 전체 로그와 저울 성적서가 확보돼야 한다. 출처: https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf

### 6.2 H-PRACTICE: 새로운 봉인 쿠폰 실험(본 프로젝트의 명시적 제안)

공개 원문에서 완전한 동일 시편과 불확도 포함 시험을 찾지 못했으므로, 아래는 실제로 수행할 수 있도록 정의한 신규 held-out 시험이다. **현재 미실행이며 아래 명목 설정값·판정 여유는 문헌이나 공급사의 품질 보증값이 아니다.** 선택한 승인 재료의 현장 작업표, 장비 및 안전 조건에 맞춰 시험 전 최종 확정한다. 기기/시험법 근거: ISO 2808, ISO 3251, ISO 4624, Shimadzu 자료 및 위 산업 계측 사례.

| 항목 | 입력/수행 규칙 |
|---|---|
| 시험체 | 같은 승인 배합의 수성 도료, 불투과 평판 쿠폰, 예시 한쪽 면적 A=0.0100 m². 별도 새 로트에서 검증. 습도막은 제품 허용범위 내 h_0을 실제 측정하고 질량/면적도 측정 |
| 보정용 | 먼저 서로 다른 승인된 두께, 일정한 공급조건의 별도 쿠폰으로 J_0와 k_s, q_eq를 추정. 내부 농도 관련 관측을 추가할 경우에만 D와 δ를 개별 식별 |
| 검증 입력 이력 | 예시 t=0–60 s: 국소 u=0.5 m/s; 60–180 s: u=1.0 m/s, 공기 20°C, RH 50% 명목 일정. 승인된 실험장비의 실제 로그 T_g(t), T_f(t), u(t), RH(t), 기상 용제농도, 압력과 이벤트 시각을 동결. 급격한 송풍 변화에 대한 미사용 시험이다. 해당 조건을 허용하지 않는 재료/장치면 시험 전 설계 변경 기록 |
| 종료 | 180 s에서 코트 간 플래시 모델을 종료하고 실제 다음 도포 또는 소성 전 상태를 예측. 작업창 기준 미충족 시 무리하게 다음 도장하지 않음 |
| 중량 측정 | t=0, 30, 60, 90, 120, 180 s에서 연속 칭량 또는 시간별 별도 쿠폰, 기준 고형분 별도 시험. 관측 q_total, 성분별 GC가 가능한 경우 q_i. 예시 각 시각 5개 독립 쿠폰; 반복수를 파일럿 분산에 따라 결과 공개 전에 확정 |
| 층간 평가 | 별도의 동일 이력 쿠폰을 승인 재도장 및 경화 후 ISO 4624 pull-off, 파괴면 종류, 핀홀 관찰면적/개수 평가. GC는 파괴시험이므로 인접 매칭 쿠폰 ID와 로트 정보를 보존하며 물리적 동일 쿠폰 측정이라고 주장하지 않음 |
| 동결 및 블라인드 | 입력 로그와 기기 교정/기준 질량을 평가자에게 받고, 출력 질량곡선·품질 레이블은 봉인. 코드 hash, 계수 버전, 단위, 초기값 산정 규칙, 평가 시각, 허용오차를 등록 후 예측 저장. 재보정하면 새 테스트 배치로 판정 |

관련 현장 계측 방법: https://www.iso.org/standard/71583.html ; https://www.iso.org/cms/render/live/es/sites/isoorg/contents/data/standard/07/38/73848.html ; https://www.iso.org/standard/83350.html ; https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/applications/application_note/24537/an_01-00738-en.pdf ; https://doi.org/10.1002/ente.202000889

### 6.3 오차 단위와 사전 tolerance

측정식(비휘발 기준이 검증된 경우):

$$
q_{\rm obs}(t)=\frac{m_{\rm coupon}(t)-m_{\rm bare}-m_d}{A}.
$$

오차는 e_j=q_pred(t_j)−q_obs(t_j)[g/m²]로 보고한다. N은 선정한 관측 시각의 개수(시계열 점 수를 독립 시편 수로 취급하지 않음). 개별 쿠폰별 계산과 반복 간 산포를 구분한다.

$$
{\rm bias}=\frac1N\sum e_j,\quad
{\rm MAE}=\frac1N\sum|e_j|,\quad
{\rm RMSE}=\sqrt{\frac1N\sum e_j^2}.
$$

종료시점 e_end, 최대 |e_j|, 작업창 통과 시각 오차[s]를 별도 보고한다. R_i는 초기 용제 대비 %의 오차를 percentage point로, GC는 동일 시료 분모를 확정한 뒤 ppm 또는 ng/mg로 평가한다. 층간 강도 MPa와 파괴면 %, 결함 개/m²의 판정은 질량 RMSE와 분리한다.

JCGM 계측불확도 전파의 일반 원리에 따라(기존 원문 참조, https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty), 서로 독립한 표준불확도라는 가정 아래

$$
u_{q}^2=\frac{u_m^2+u_{\rm bare}^2+u_d^2}{A^2}
+\left(\frac{q}{A}\right)^2u_A^2+
\left(\frac{dq}{dt}\right)^2u_t^2.
$$

여기서 각 u_m[kg], u_A[m²], u_t[s], q[kg/m²]. 질량값의 상관, 온도 부력, 이송 지연, 기준 고형분 정의의 오차가 있다면 공분산 또는 별도 항을 넣는다. 계산과 관측의 차이에 대해 독립 조건을 가정할 때 U_val=k sqrt(u_obs²+u_input²+u_num²), 동일 단위로 환산한다. 제조사 정확도, 분해능, 반복 RSD, 모델 적합 오차를 혼용하지 않는다.

허용오차의 결정 순서(제안):

1. 승인 제품의 q_lim, 또는 실제 측정으로 연결된 잔류량–품질 허용 여유를 먼저 확보한다. 공개 자료의 보편 한계: not found. 제품 TDS의 시간은 질량 임계값의 대용물이 아니다.
2. 의사결정 여유에서 모델에 배정한 오차 예산을 문서화한다. **가령** 실제 공학적 여유 5 g/m² 중 20%를 모델오차에 배정한다면 ε_end=1.0 g/m²이다. 별도로 ε_RMSE=2.0 g/m², U_end≤0.5 g/m² 같은 연구용 목표를 정할 수 있다. 숫자는 사전 승인용 예시이며 문헌 규격이 아니다. A=0.0100 m²에서 1 g/m²는 10 mg의 도막 질량차다. 요구 정밀도가 계측기로 충분하지 않으면 실험설계를 바꾸거나 판정 보류한다.
3. 결과 공개 전에 계수와 시각, 허용오차, 포함인자, 데이터 제외 규칙을 고정. 불확도 정보가 없으면 보완 전에는 inconclusive.
4. 종료점 보수 판정 제안: |e_end|+U_end≤ε_end이면 pass; |e_end|−U_end>ε_end이면 fail; 나머지는 inconclusive. 곡선 RMSE, 최대오차 및 품질 시험도 별도 사전 계약으로 판단한다. 실측 목표가 설정되지 않은 연구실 조건에서 통과하더라도 생산 승인으로 전환하지 않는다.

실제 held-out 예측, 잔류량 측정 및 RMSE 산출: **미실행/not found**. 본 보고서의 성과는 검증 계약을 구체화하고 공개 증거의 위치를 확보한 것이며 합격 결과를 주장하지 않는다.

## 7. 실무와 학술 모델 사이의 간극 및 TAKT 도입 순서

| 간극 | 현장 근거 | 우리 시스템의 결정(제안) |
|---|---|---|
| 외관·시간 판정 대 질량예측 | 제품별 TDS 및 ISO 9117-3 | recipe_window와 solvent_state를 독립 레코드로 운영 |
| 도막 두께와 측정 시점 | ISO 2808 및 콤 판독의 구간 | 실측 초기 질량 교차 확인, interval/uncertainty 저장 |
| 모델 계수와 현장 숫자 | 벤더 RER, Hempel 시간 보정, 장치별 α·β는 정의가 다름 | 계수의 물리량 차원과 식별 종류에 태그, 혼용 금지 |
| 입력 이력이 빠진 좋은 적합도 | 산업 백서 단일 보정곡선 및 제한적 R2R 표 | 보정/검증 run 분리, 새 배치 블라인드 |
| ppm 분석기의 높은 선형성 대 실제 회수율 | Shimadzu 표의 RSD와 산술 불일치 | 분모/회수율/산술 검사 후 데이터 승인 |
| 잔류량과 품질의 단조 관계 | R2R 과건조 평가와 Heller의 파괴면 변화 | 수율/품질모델 분리, 과건조 및 작업창 초과 플래그 |
| 연구 데이터 공개와 공정 승인 | 원시 로그 및 불확도 결손 | source-qualified, calibrated, validated, production-approved를 서로 구분 |

출처: https://www.iso.org/standard/51943.html ; https://www.iso.org/standard/71583.html ; https://www.hempel.com/en-us/-/media/files/hempel/52041-hmpp-explan-note-doc_web.pdf ; https://ws.eastman.com/Wizards/Esolvents/ESolvProperty.asp?Property=288&Solvent=1&printer=true ; https://doi.org/10.1002/ente.202000889 ; https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf ; https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/applications/application_note/24537/an_01-00738-en.pdf ; https://link.springer.com/article/10.1007/s11998-025-01140-5

구현 계약 제안: 공통 엔진은 상태·SI 단위·시간적분·이벤트·보존·저장복원을 관리한다. 공정 어댑터는 product_id, revision, batch_id, wet_thickness_interval, solids_mass_basis, solvent_species, density, gas/film temperatures, local_velocity_map, humidity_or_partial_pressure, kg, ks, qeq, coefficient_kind(independent/fitted/assumed), validity_bounds, source_url, uncertainty, recipe_window(min/max time, temperature, coat-to-coat, cooling, surface_state), observation_method, validation_case_id를 소유한다. 품질 판정은 물리 플래시 결과와 별개이다.

권고 상태: 작업창 데이터 스키마, 단위와 질량보존, 계측법은 구현 후보 채택. P0는 단일 성분 물리 축약 후보로 구현·검산 후 재료별 보정. 두 구획은 실패 조건을 입증한 경우 선택. 생산 합격은 독립 시험 미실행이므로 보류. 보편 계수와 보편 허용 잔류량은 not found. 유료 표준 원문, PDF 그림 재확인 및 원시 데이터 요청이 필요하다.

## 8. 최종: 이 관점이 우리 경우에 바꾸는 것 → 출처

| 권고 | 근거 URL |
|---|---|
| 실제 습도막은 시각·면적·밀도·칭량 및 콤 구간으로 저장 | https://www.iso.org/standard/71583.html ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/33/83323.html?browse=tc ; https://www.elcometer.com/en/coatings-inspection/industrial-finishing-inspection-products/wet-film-powder-thickness/elcometer-115-wet-film-combs-stainless-steel.html |
| 비휘발분·VOC·잔류 용제·표면 건조의 분모와 정의 분리 | https://www.iso.org/cms/render/live/es/sites/isoorg/contents/data/standard/07/38/73848.html ; https://www.iso.org/standard/72823.html ; https://store.astm.org/f1884-04r23.html ; https://www.iso.org/standard/51943.html |
| 공급사 작업창은 별도 레시피로 관리; 두께·냉각·최장 간격도 반영 | https://www.hempel.com/en-us/-/media/files/hempel/52041-hmpp-explan-note-doc_web.pdf ; https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/90_Line.pdf ; https://secure.axalta.com/content/dam/NA/HQ/Public/Standox/Documents/tds-eng/SX-TDS-850-Eng.pdf |
| 유속 및 온도 실측, 상대 휘발성은 분류값으로만 사용, 안전 요구와 분리 | https://tsi.com/getmedia/a5a9f877-42e7-438b-b589-2911018f0acb/9565-VelociCalc_Op_Svc_Mnl_6004851%3Fext%3D.pdf ; https://ws.eastman.com/Wizards/Esolvents/ESolvProperty.asp?Property=288&Solvent=1&printer=true ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.107 |
| 초기/후기 질량수지 P0를 보정 후보로, 기공 수송과 스킨 분리 | https://doi.org/10.1002/ente.202000889 ; https://publikationen.bibliothek.kit.edu/1000127917/104586046 ; https://www2.mst.dk/udgiv/publications/2006/87-7052-137-9/html/kap02_eng.htm |
| 파일럿 출구 수분과 품질을 별개로 채점, 새 배치 held-out 시험 | https://www.capgemini.com/de-de/wp-content/uploads/sites/8/2025/04/Quality-Excellence-in-Battery-Cell-Production-2025-1.pdf ; https://www.nist.gov/itl/sed/topic-areas/measurement-uncertainty |
| 잔류 용제 GC의 분모·회수율·산술 검사와 확대불확도 확보 | https://www.shimadzu.com/an/sites/shimadzu.com.an/files/pim/pim_document_file/applications/application_note/24537/an_01-00738-en.pdf ; https://store.astm.org/f1884-04r23.html |
| 층간 강도 및 파괴 위치·결함 등급을 독립 검증, 범용 잔류량–불량 함수 보류 | https://www.iso.org/standard/83350.html ; https://www.iso.org/standard/76041.html ; https://www.iso.org/standard/66399.html ; https://link.springer.com/article/10.1007/s11998-025-01140-5 |
