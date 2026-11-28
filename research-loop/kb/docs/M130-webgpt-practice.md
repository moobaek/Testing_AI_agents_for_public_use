---
id: M130-webgpt-practice
question_id: M130
domain: manufacturing-processes
source: webgpt-practice
title: 도장품 냉각의 재도장·취급 가능 온도
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_COOL_A,SENSOR_PAINT_COOL_B,SENSOR_PAINT_FINAL_COOL 행의 공정 모델·실측 연결 한계
---
# M130 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M130 실무 연구 보고서 — 코팅 부품의 취급 가능 온도까지의 냉각 시간

조사일: 2026-11-29. 시각: 현장 실무 · 표준 · 벤더. 범위: 배터리·금속가공·도장·조립·이송 라인의 공정 간 건식 냉각. 딥리서치 도구 미사용.

## 0. 결론: 냉각시간을 설비 고정값이 아니라 제품별 계측 가능한 반출 조건으로 관리

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M130/webgpt.md 를 master에서 읽었다. 기존 보고서의 자연대류/강제대류 학술 실험, 평판 Nusselt 상관식, 상세 유한체적 유도, 일반 검증 체계를 재조사하기보다는 이번에는 도료의 적용 지침, 산업체 냉각 라인, 계측·품질 표준, 실제 온도 프로파일러, 상용 해석기 문서 및 현장 검수 방법을 조사했다. 아래에서 필수 지배식만 다시 제시하는 이유는 이 문서를 독립 실행 가능한 구현 계약으로 만들기 위해서이다.

**실무 채택안: 제품·도료·다음 작업별 반출 조건 + 설비/적재별 열전달 맵 + 1노드 또는 소수 RC 노드 + 실측 온도 프로파일에 의한 검수.** 도장 부품의 온도 자체와 도막 경화/적층 내손상 여부는 별도 상태로 관리한다. 단일 수식만으로 작업자 안전, 도막 품질, 로봇 적합성까지 승인하지 않는다.

새로 찾은 가장 중요한 실무 근거는 다음과 같다.

| 현장 질문 | 조사 결과 | 증거 분류 및 출처 |
|---|---|---|
| 실제 도료 제조사는 취급 온도를 명시하는가? | Jotun Super Durable 2903, 2024-08-27 Application Guide p.3에서 경화 후 취급 전 40°C 미만을 요구하고 적층·포장 손상 방지를 별도로 요구한다. | 특정 제품의 벤더 지침. 사람의 모든 접촉 상황에 대한 안전온도 아님. https://jotundatasheetsprod.blob.core.windows.net/ags/AG%C2%A416393%C2%A4Jotun%20Super%20Durable%202903%C2%A4Euk%C2%A4GB.pdf |
| 냉각 구역은 실제로 있는가? | Warner Custom Coating은 건조로 뒤와 경화로 뒤에 두 냉각 구역을 운영하며, 후자는 검사·포장 전에 사용한다. | 운영사 사례, 정량 성능 미공개. https://www.warnercustom.com/process/cooling-tunnel.aspx |
| 중량물에 몇 분을 배정하는가? | TD Finishing의 휠 도장 설비 사례: 최대 275 kg 취급 능력, 컨베이어 3.5 m/min, 가열 구역 60 min, 이후 자연 냉각 구역 77 min. | 벤더 사례에 제시된 설계 체류시간이지 보편 물리계수나 실측 임계 도달시간 아님. https://tdfinishing.co.uk/news-resources/case-studies/powder-coating-facility/ |
| 해석기는 층을 어떻게 축약하는가? | COMSOL은 lumped thermal capacitance와 열저항·용량 네트워크를 제공하고, 코팅층의 열저항 지배 여부에 따라 두께 구배를 무시하거나 해결하는 별도 모델을 제공한다. | 상용 해석기 공식 이론/기능 문서. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.096.html |
| 산업용 냉각곡선은 얻을 수 있는가? | Datapaq 및 PhoenixTM의 공개 제품 온도 프로파일 도표에 냉각 구간이 포함된다. 그러나 부품 물성, 풍속, 실제 임계온도까지의 원시곡선과 해당 계측기의 교정성적서를 모두 연결한 공개 세트는 not found. | 벤더 도표/매뉴얼, 아래 §5 참조. https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf ; https://www.phoenixtm.com/wp-content/uploads/2024/07/PhoenixTM-Editorial_Thru-process-Monitoring-in-Automotive-Coatings_Aug-2020.pdf |

### 0.1 근거 등급과 가정

- 확립: 열수지, Fourier 전도, 대류 열저항, 복사 열교환, 열용량에 따른 시정수. 공식 엔지니어링 자료: 싱가포르 NEA/LJ Energy(2019), SCEM Reference Manual for Steam & Compressed Air Systems, Ch.12, https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf ; COMSOL 6.4 열용량 이론 https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html .
- 일반 실무: 제품과 로 공기의 온도 분리, 부품에 부착한 복수 열전대, 이동 프로파일러, 제품별 cure schedule, 생산설비 온도 프로파일 검수. 근거: PPG 산업 도료 FAQ https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions ; Fluke Process Instruments, Datapaq EasyTrack3 User Manual, MA5700A Issue 1, https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf .
- 조건부/불확실: 실제 공장의 위치별 h 값, fan RPM에 따른 부품 표면의 유속, 부품 간 차폐·치구 전도, 시험쿠폰에서 실물로의 이전. 공장 데이터로 h를 적합하는 사례는 있으나 냉각 구간의 독립적인 계수는 not found. Cavalcante et al.(2020), Progress in Organic Coatings 140, 105479, https://doi.org/10.1016/j.porgcoat.2019.105479 .
- 설계 가정: 열처리 또는 경화 완료 후 건조하고 열 발생이 없는 고체의 공랭. 배터리 충방전 발열, 잔류 용제·경화 발열, 물 분사, 내부 상변화, 액체 충전 용기, 복잡한 이종재료 접촉은 기본 가정 밖이다. 다음 공정의 기계적 취급 압력, 제품별 승인 한계, 실제 현장 계측값은 주어지지 않았다. 본 문서의 예제·시험 허용오차는 연구자가 선택한 제안이지 실측이나 공장 인증이 아니다.
- 조사 한계: 공개 원문/발행기관 초록·벤더 문서 중심. 유료 표준 전문은 입수하지 않았고 공개 범위를 넘는 조항은 주장하지 않는다. PDF 스크린샷은 DOE 팬 자료의 인쇄 p.4에서 확인했으나 Jotun, Interpon, NEA, Datapaq, PhoenixTM 등 요청은 캐시 오류로 실패하여 추출 본문과 그림 설명을 사용했다. 그래프 픽셀 판독이나 원시 CSV 복원은 하지 않았다. 일부 설비 사례와 산업 논문은 직접 페이지 열기가 실패해 검색 색인 또는 공개 초록만 사용했다. 공개 자료의 부재는 이 조사에서 찾지 못했다는 뜻이다.

## 1. (a) 실제 생산 공정의 경계와 반출 게이트

### 1.1 냉각에는 목적이 다른 두 구간이 있다

Warner Custom Coating(연도 미표기), Cooling Tunnels: 건조로 뒤에는 도료 적용을 위한 강제 공랭, 경화로 뒤에는 검사 및 포장을 위한 냉각을 둔다. https://www.warnercustom.com/process/cooling-tunnel.aspx .

Powder Coating Institute(PCI)의 White Paper, How WBS Powder Coating, 2025년 5월 개정, Unloading & Packing 절 역시 경화 후 취급 가능한 상태까지 냉각하고 필요 시 냉각실을 두며, 이후 조립 또는 포장으로 넘어가는 공정 순서를 설명한다. https://cdn.ymaws.com/www.powdercoating.org/resource/resmgr/files/03_-_how_wbs_powder_coating_.pdf .

따라서 모델은 최소 두 개의 profile을 구분한다.

| 구간 | 시작 | 종료/품질 조건 | 근거 |
|---|---|---|---|
| 건조 후 냉각 | 물기 제거 후 실제 기판 상태 인계 | 분체가 조기에 녹거나 과도하게 붙지 않도록 도장 레시피 진입 조건 충족 | PCI 회원 전문가, Powder Coated Tough, 2024년 5/6월호, https://www.powdercoatedtough.com/News/ID/5381/Ask-the-ExpertsMayJune-2024 |
| 경화 후 냉각(M130 본체) | 실제 경화 종료·로 출구의 부품/도막 온도 상태 | 다음 작업의 표면 온도, 필요시 내부 온도, 경화 상태, 포장·접촉 품질 조건 | Jotun 2024, AG p.3, https://jotundatasheetsprod.blob.core.windows.net/ags/AG%C2%A416393%C2%A4Jotun%20Super%20Durable%202903%C2%A4Euk%C2%A4GB.pdf |
| 취급 후 적층/포장 | 반출 및 하역 | 접촉 압력·시간에 대한 실제 도막 내손상 및 포장 적합성 | ISO 9117-2:2010, https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/04/50486.html |

PCI 전문가 답변에서 분말 도장 부스 진입 전에 125°F(약 51.7°C) 이하를 권고하고, 얇은 금속판의 냉각 시간을 5–10분 정도라고 설명한다. 이는 **건조로 후 도장 전** 사례의 경험칙이며 경화 후 사람 취급 한계 또는 모든 도료의 냉각 사양으로 전용하면 안 된다. 그 답변의 알루미늄과 강재 비교 역시 두께·질량·노출면적·열용량을 고정한 독립 실험이 아니므로 물성 일반 법칙으로 채택하지 않는다. https://www.powdercoatedtough.com/News/ID/5381/Ask-the-ExpertsMayJune-2024 .

Jotun Super Durable 2903은 40°C 미만이라는 실제 벤더별 기준을 제공한다. 이 문서의 예시 profile에는 해당 값을 사용하되 다른 코팅의 기본값으로 등록하지 않는다. 벤더는 동일 AG에서 완전 적재된 로에서 가장 두꺼운 부위의 온도 측정과 주간 로 점검도 권고한다. https://jotundatasheetsprod.blob.core.windows.net/ags/AG%C2%A416393%C2%A4Jotun%20Super%20Durable%202903%C2%A4Euk%C2%A4GB.pdf .

### 1.2 반출 온도와 사람/품질 안전을 분리

ASTM C1055-20, Standard Guide for Heated System Surface Conditions that Produce Contact Burn Injuries, ASTM International (2020), Scope 및 Significance and Use: 표면 재질/구성, 예상 접촉시간 및 허용 위험을 바탕으로 평가하는 지침이며 모든 상황에 안전한 단일 온도를 규정하지 않는다. https://store.astm.org/standards/c1055 . 기존 조사에서도 ISO 13732-1:2006을 확인했다. https://www.iso.org/standard/43558.html .

ISO 9117-2:2010, Paints and varnishes — Drying tests — Part 2: Pressure test for stackability, ISO/TC35/SC9: 접촉 압력을 가한 도막의 손상 여부를 확인하여 적층 상태를 모사한다. 이는 사용 가능한 도막 품질 검증 후보이지 모든 경화 분체도장의 40°C 기준을 규정하는 표준이 아니다. 실제 포장 재료, 압력, 유지시간 및 외관 합격 기준은 별도 제품 규격 필요. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/04/50486.html .

권고 계산:

$$
T_{\mathrm{lim},r}=\min_{p\in P_r}T_{\mathrm{lim},r,p},\qquad
M(t)=\max_{r\in R}[T_r(t)-T_{\mathrm{lim},r}].
$$

R은 접촉/품질 평가 위치 집합, P_r은 해당 위치에 적용되는 승인된 제품/작업별 온도 제한 집합이다. T_r 및 T_lim [°C 또는 K], M [K]. 접촉 없는 부위에 접촉 한계를 임의로 부과하지 않는다. 승인된 한계가 비어 있으면 unknown. 반출은 M(t)<0(엄격 미만 조건을 명시한 제품의 경우), 경화 조건 OK 및 취급 품질 조건 OK의 AND 사건으로 한다. 필요하면 실제 반출 이전의 표면 재가열을 막는 유지 조건도 제품별 정의한다. 이것은 연구 설계이며 ASTM 또는 ISO의 고정 판정식이 아니다. 참조: 위 ASTM C1055, ISO 9117-2 및 Jotun AG.

로봇 그리퍼 접촉온도 및 배터리 코팅/접착/포장의 구체적 공통 반출온도: not found. SEMI·VDA·VDI·SAE·IEC 가운데 특정 도료·기판·라인과 무관하게 냉각시간 또는 h를 지정하는 규격: not found. 따라서 현재 적용 가능한 ISO/ASTM/IEC/AIAG/AMCA 문서를 조합해 사용하고, 표준 목록을 채우기 위해 무관한 규격을 적용하지 않는다.

## 2. (a) 계측 계약: 공급사 TDS와 실제 부품 데이터의 분리

### 2.1 필요한 측정량

아래는 현장 모델용 입출력 계약 제안이다. 표준은 해당 계측 방법의 적용범위를 제공하고 모든 필드를 의무화하는 것은 아니다.

| 항목 | 기호 및 단위 | 현장 확보·계측 방법 | 근거 URL |
|---|---|---|---|
| 기판 질량 | m_s [kg] | 도장 전 건조 부품을 저울로 측정. 행거/치구 질량 분리 및 영점·교정·분해능 기록. 로트·부품 ID 연결. | https://www.nist.gov/programs-projects/calibration-mass-standards |
| 도막 질량 | m_c [kg] | 경화 전후가 아니라 건조 무도장 기판과 최종 경화 도막 부품의 질량 차를 기록; 전처리·산화·부착물의 변화가 있으면 별도 쿠폰 및 두께/밀도로 확인. | https://www.nist.gov/programs-projects/calibration-mass-standards ; https://www.iso.org/standard/80807.html |
| 재료 비열 | c_p(T) [J/(kg K)] | 기판은 정확한 소재 등급과 온도에 맞는 자료 또는 독립 측정, 경화된 도막 쿠폰은 DSC 후보. ISO 11357-4:2021은 플라스틱의 DSC 비열 측정법이며 금속의 모든 비열 시험을 포괄하지 않는다. | https://www.iso.org/standard/79998.html ; https://store.astm.org/e1269-24.html |
| 밀도 | rho [kg/m³] | ISO 8130-2:2021은 코팅 **분말**의 가스 비교 피크노미터 밀도법이다. 경화 도막 밀도로 무조건 치환하지 말고 최종 도막 상태의 독립값을 확보. | https://www.iso.org/standard/80807.html |
| 건조 도막 두께 | d_c [m], 원계측은 µm | 자성 기판에 비자성 도막이면 ISO 2178:2016 자기식, 비자성 전도성 기판에 비전도성 도막이면 ISO 2360:2017 진폭감응 와전류식. 곡률·기판·접촉 조건이 맞는지 확인. 앞뒤 및 두꺼운 국소 도막의 두께를 지도에 등록. | https://www.iso.org/standard/63004.html ; https://www.iso.org/standard/69943.html |
| 기판 치수, 열전도율 | d_s [m], A [m²], k_s,k_c [W/(m K)] | CAD/실측 두께, 실제 대류·복사·접촉 면 구분. 열확산율과 비열/밀도에서 k 산출 후보, 경화 도막은 동일 조성/경화조건 쿠폰 필요. | https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.096.html ; https://store.astm.org/standards/e1461 |
| 작업물 온도 | T_r(t) [°C 또는 K] | 각 위치에 고정한 K형 열전대, 두꺼운 부위·가장 가려진 부위·취급면에 부착, 앞뒤와 필요시 내부 채널 추가. 사진/좌표, 센서 부착법, 원시 시각 기록. | https://webstore.iec.ch/en/publication/2521 ; https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf ; https://www.phoenixtm.com/wp-content/uploads/2024/07/PhoenixTM-Editorial_Thru-process-Monitoring-in-Automotive-Coatings_Aug-2020.pdf |
| 주변 공기 및 복사환경 | T_a(t), T_w(t) [K] | 공기용 열전대를 부품과 분리해 같이 이동하거나 구역별로 별도 센싱, 뜨거운 벽과 주변 제품의 복사 경계 기록. 로 제어센서만으로 대체 금지. | https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions ; https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf |
| 풍속·유량 | u_r(t) [m/s], Q_air(t) [m³/s] | 측정면 풍속 지도 및 방향, 실제 적재 상태에서 국소 유속. 덕트 측정과 작업물 표면 근처의 대표 자유유동은 구분. 팬 rpm, 댐퍼, 필터 상태, 외기/재순환 설정 병기. | https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-air-speed |
| 설비 전력과 위치 | P_el [W], x [m], v_chain [m/s] | 팬/VFD 전력계·실제 rpm·컨베이어 엔코더 및 구역 시작/끝 이벤트 기록. 설비 전체 전력과 부품 열손실은 다른 물리량. | https://www.energy.gov/sites/prod/files/2014/05/f16/fan_sourcebook.pdf ; https://www.ipcm.it/en/exclusive-content/energy-efficiency-and-high-performance-new-coating-plant.aspx |
| IR 관측 | T_IR [K], epsilon_band [1] | 흑체/비교 기준으로 검교정, 실제 코팅 표면에서 접촉 온도계와 교차 검증. 반사 배경, 방사율, 시야 내 대상 크기·거리·응답 기록. | https://store.astm.org/e1256-17r22.html ; https://store.astm.org/standards/e1933 |

IEC 60584-1:2013은 열전대 기전력과 허용오차/기준함수를 정의한다. 이는 센서 종류의 표준이며 장착 열저항, 전선 열손실, 냉접점 보상, 로거 및 시간 동기화까지 합친 실제 불확도 성적서가 아니다. https://webstore.iec.ch/en/publication/2521 .

### 2.2 도료 TDS 수치의 올바른 사용

AkzoNobel(2024-05-25), Interpon 700 AS, EMEA Technical Datasheet V2, p.1은 에폭시-폴리에스터 분말의 색상/효과별 대표 밀도 1.2–1.7 g/cm³, 권장 막두께 60–90 µm를 제시한다. 예시 경화 일정도 180°C에서 15–20분, 190°C에서 8–12분, 200°C에서 5–7분으로 서로 다르다. https://powdercoatings.brand.akzonobel.com/m/5c9d84f33abd5678/original/Interpon-700-AS.pdf .

균일하고 실제 경화막 밀도가 별도로 확인되어 동일 범위에 있다는 가정에서만:

$$
m_c/A_c=\rho_c d_c,\qquad
C=m_sc_{p,s}+\sum_i m_{c,i}c_{p,c,i}.
$$

A_c [m²]는 실제 피복 면적, rho_c [kg/m³], d_c [m], C [J/K]. 분말 TDS 밀도를 대리값으로 잠정 계산하면 0.072–0.153 kg/m²(72–153 g/m²)라는 기하적 범위가 나온다. 이는 실측 경화막 질량이 아니며, 제품별 밀도/두께 극단값 조합의 산술 예시이다. 출처: 위 TDS와 COMSOL 열용량 정의 https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html .

해당 Interpon의 경화 도막에 대한 독립 측정 c_p(T), k(T), 계면 저항, 전반구 방사율의 공개 세트: not found. 또한 Interpon 수치를 Jotun Super Durable 2903 물성으로 혼용하지 않는다. Teknos INFRALIT PE 8928-07의 예에서도 별도 기판 온도 기준 경화 일정이 존재한다. 제품별로 TDS와 AG의 버전, 소재 및 도료 제조번호를 등록하는 이유이다. https://www.teknos.com/document/tds/INFRALIT%20PE%208928-07_8928-07_TDS_en.pdf .

### 2.3 품질 관리·표준의 역할

| 발행기관/문서 | 확인한 실제 범위 | M130 적용 판정 |
|---|---|---|
| ISO 2178:2016 / ISO 2360:2017 | 자기식/와전류식 도막 두께 계측 | 기판·피복 전기/자기 특성이 맞아야 적용; https://www.iso.org/standard/63004.html ; https://www.iso.org/standard/69943.html |
| ISO 11357-4:2021 / ISO 8130-2:2021 | 플라스틱 비열 DSC 및 분말 밀도 계측 | 경화 시편과 분말을 분리. https://www.iso.org/standard/79998.html ; https://www.iso.org/standard/80807.html |
| IEC 60584-1:2013 | 열전대 기전력·허용오차 | 센서·채널 추적성; https://webstore.iec.ch/en/publication/2521 |
| ASTM E1256-17(2022) | 단일 파장대 복사온도계의 교정 정확도, 반복성, 시야 및 응답 등 평가 | IR 구매·검수 기준 후보. 카메라 전체 설치 오차 별도. https://store.astm.org/e1256-17r22.html |
| ASTM C1055-20 / ISO 13732-1:2006 | 접촉 화상 위험 평가 | 온도 숫자 하나로 작업자 안전 승인 금지. https://store.astm.org/standards/c1055 ; https://www.iso.org/standard/43558.html |
| ISO 9117-2:2010 | 도막 적층 압력에 대한 건조 상태 시험 | 냉각 완료와 포장 품질 분리. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/04/50486.html |
| AIAG CQI-12 3rd ed., 2020-07 | 자동차 공급망 도장 특수공정의 시스템 평가·결함 예방·변동 관리 | 생산 조건 및 검사 이력과 연결; 구체적인 냉각 모델 요구 조항은 유료 전문 미확인, not found. https://www.aiag.org/training-and-resources/manuals/details/CQI-12 ; https://www.aiag.org/expertise-areas/quality/continuous-quality-improvement |
| QUALICOAT 26th ed. | 건축용 도장 제품, 설비/재료/완성품 품질표지의 요구사항 | 공정 기록과 소재 범위; 공식 사이트는 개요 제공 및 상세 권은 라이선스 기관 문의 안내. https://www.qualicoat.net/main/specifications.html |
| AMCA 203-90 (R2011) | 산업용 팬 시스템의 현장 성능 계측 지침 | 팬 측정과 냉각 구역 계측을 연계, h는 별도. https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html |
| JCGM 106:2012 (BIPM 등) | 계측 불확도를 고려한 규격 적합성 판단 | 사전 의사결정 규칙·guard band의 근거, 특정 냉각 허용오차를 정하지 않음. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

QUALICOAT UK & Ireland의 기술 설명에서는 교정된 로거/시험 패널을 통한 실제 금속 온도 프로파일과 공급사 경화 요구를 비교하고 품질 기록을 보관하는 방식을 설명한다. 이는 건축용 알루미늄 인증 맥락이지 배터리·모든 금속 공정의 의무조항은 아니다. 공식 사이트에서 접근 가능한 범위와 협회 기술 설명을 구분해 사용한다. https://qualicoatuki.org/news/what-is-behind-this-detailed-specification ; https://www.qualicoat.net/main/specifications.html .

## 3. (b) 현장 조정 가능한 축약 지배식

### 3.1 1노드와 구역별 정확 업데이트

상용 해석기 COMSOL 6.4의 Thermal Capacitor/Thermal Mass 이론은 열용량 및 작은 Biot 수의 균일온도 모델을 명시한다. 싱가포르 NEA(2019) Ch.12 Eq.(12.2), Eq.(12.4)는 대류·복사 열유량을 구분한다. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html ; https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf .

경화 완료, 증발/내부 발열 무시, 회색 표면과 대표 주변 복사온도를 가정할 때:

$$
C(T)\dot T=-\sum_j h_jA_j(T-T_{a,j})
-\sum_j\epsilon_j\sigma A_{r,j}(T^4-T_{w,j}^4)
-\sum_l G_l(T-T_{f,l}).
$$

T [K]는 공통 부품온도, T_a [K]는 구역 공기, T_w [K]는 유효 복사 주변, T_f [K]는 치구온도, C [J/K], h [W/(m² K)], A_j 및 A_r,j [m²], G [W/K]는 치구 접촉 컨덕턴스, epsilon [1]은 전반구 방사율, sigma 약 5.67×10^-8 W/(m² K^4). 각 항 [W]. 부품의 방출 에너지는 J로 적분한다. 형상계수와 상호반사가 중요하면 대표 주변온도 모델 대신 별도 복사 네트워크가 필요하다. 근거: 위 NEA Ch.12 및 기존 열전달 참고 https://ahtt.mit.edu/ .

현장에서는 열유속을 모두 분리할 수 없는 경우도 있으므로, 좁은 검증된 운전영역에서 직접 관측한 총 유효 컨덕턴스 H [W/K]를 사용하는 별도 모드를 둔다.

$$
C\dot T=-H(T-T_a),\quad
T_{n+1}=T_a+(T_n-T_a)\exp[-H\Delta t/C].
$$

유효계수 모드는 공기·벽이 거의 같은 대표 온도이고 부품·치구 열교환 조건을 포함한 총 냉각률을 이미 보정한 경우에만 적용한다. H=h_eff A. 복사/치구 항을 다시 더하지 않는다. 물리 분리 모드와 총괄 모드는 상호 배타적이어야 한다. 일정 H와 C에서 온도는 지수적으로 감소하고,

$$
t_*=\frac{C}{H}\ln\left(\frac{T_0-T_a}{T_{\lim}-T_a}\right)
$$

는 T_0>T_lim>T_a, H>0일 때의 연속 도달시간(s)이다. 모든 온도차는 같은 단위. T_0≤T_lim인 경우 초기 열조건 충족(엄격 미만이면 등호에서 아직 미충족), T_lim≤T_a에서 초기온도가 높으면 이 단순 모델로 유한 시간 내 해당 한계 미도달. H=0이면 온도 불변. 수식은 열용량 이론에서 유도한 구현안이다. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html .

설비 구역 j에서 실제 컨베이어 속도 v(t) [m/s]를 적분하여 x(t)=x_0+∫v(t)dt로 구역을 결정한다. 일정 속도면 t_zone=L_zone/v. 로 정지/재기동 또는 팬 설정 변경 시각에서 적분 구간을 분할한다. 공장 틱이 물리 적분 스텝과 같아야 한다는 가정은 하지 않는다. 시간 경계와 물리 상태를 저장하여 중간 복구 시 정확히 같은 입력을 받도록 설계한다. 생산 구역과 속도의 실제 관계 사례: Paolomelo(2025), ipcm, https://www.ipcm.it/en/exclusive-content/energy-efficiency-and-high-performance-new-coating-plant.aspx .

### 3.2 내부 구배, 층별 열저항 및 상용 벤더의 모델 선택

COMSOL 문서에서는 열적으로 얇은 층(두께 방향 온도차 무시), 열적으로 두꺼운 층(법선 방향 열저항 고려), 일반 층(두께·평면 양쪽 전달 고려)을 구분한다. 기하학적으로 얇은 것과 열적으로 얇은 것은 다르다. https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.030.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.096.html .

균질체에 대한 1차 선별:

$$
Bi=\frac{hL_c}{k_s},\quad L_c=V_s/A_{\rm exposed},\quad
Fo=\frac{\alpha t}{L_c^2},\quad \alpha=\frac{k}{\rho c_p}.
$$

Bi,Fo [1], L_c [m], V_s [m³], k [W/(m K)], alpha [m²/s]. 양면 냉각하는 넓은 평판에서 V/A는 근사적으로 반두께; 한 면이 단열이면 해당 경계에 맞춰 길이 재정의. COMSOL은 일반적으로 Bi<0.1을 집중열용량 근사의 기준으로 소개한다. 복사·접촉이 중요하면 관련 열전달 경로까지 고려해 내부 구배를 확인한다. 단일 Bi 기준을 다층 제품·비대칭 유동의 정확도 증명으로 사용하지 않는다. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html ; https://ahtt.mit.edu/ .

두께 방향 다층 열저항의 면적당 값:

$$
R''_{\rm layers}=\sum_i d_i/k_i + R''_{\rm int},\qquad
G=A/R''_{\rm layers}.
$$

d_i [m], k_i [W/(m K)], R'' [m² K/W], G [W/K]. R''_int는 별도 계면저항; 독립 실측값 없으면 unknown 또는 민감도 범위로 두며 검증값으로 간주하지 않는다. COMSOL의 Thin Layer 이론 Eq.(4-76)–(4-79)는 층의 직렬 열저항/등가 열전도율을 다룬다. https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.031.html .

실무적으로는 코팅이 대류 저항에 비해 무시 가능한지 h R''_layers를 선별 지표로 사용하고, 면별 열유속 q''에서 두께 방향 온도차의 규모 |q''|R''_layers [K]를 추정한다. 이 값이 사전 허용온도차 예산보다 크면 1노드 불가. 정상 직렬 저항의 규모 판별이며 급격한 과도응답에 대한 정확도 보증은 아니다.

2노드 예:

$$
C_s\dot T_s=-G_{sc}(T_s-T_c)-H_b(T_s-T_{a,b}),
$$

$$
C_c\dot T_c=G_{sc}(T_s-T_c)-h_fA_f(T_c-T_{a,f})
-\epsilon_f\sigma A_f(T_c^4-T_{w,f}^4).
$$

C_s,C_c [J/K], G_sc [W/K]는 노드 중심 사이 열전도(기판/도막 반두께+계면 등 해당 거리 기준), H_b [W/K]는 후면 유효 열전달(예시에서 후면 복사 포함 시 중복 금지), T_s,T_c [K]는 기판·도막 노드의 대표온도. 앞/뒤가 서로 다른 코팅이면 앞뒤 노드를 분리한다. 도막 노드 중심과 표면의 차가 유의하면 도막 표면온도를 열저항으로 복원하거나 격자를 추가한다. 두 노드를 합하면 내부 교환항이 상쇄된다. COMSOL의 Lumped Thermal System 및 Thin Layer에 대응하는 독립 구현 제안: https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_interfaces.08.47.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.096.html .

최소 1D 기준식(두께 방향 z):

$$
\rho_i c_{p,i}\partial_t T_i=\partial_z(k_i\partial_z T_i)
$$

왼쪽/오른쪽 표면의 외향 법선에 대한 전도 열유속을 각각 실제 대류·복사·치구 경계와 일치시킨다. 완전접촉 계면은 온도/열유속 연속; 계면저항이 있으면 동일한 통과열유속에 대해 온도점프 q''R''_int. 각 항 단위 W/m³, z [m]. 평면 방향 구배/유동 차폐가 큰 형상은 1D가 아니라 여러 영역 네트워크 또는 2D/3D 검증 해석을 사용한다. 상용 참조: https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.030.html .

### 3.3 유틸리티를 실제 열전달로 연결

DOE/AMCA, Improving Fan System Performance: A Sourcebook for Industry (2003), 인쇄 p.4에 동일 계열 팬의 회전속도에 따른 affinity laws가 제시된다. 실제 PDF 페이지를 열어 식을 확인했다. https://www.energy.gov/sites/prod/files/2014/05/f16/fan_sourcebook.pdf .

$$
Q_2/Q_1=N_2/N_1,\quad
\Delta p_2/\Delta p_1=(N_2/N_1)^2,\quad
P_2/P_1=(N_2/N_1)^3.
$$

Q [m³/s], N [rpm], delta p [Pa], P [W] (동일 정의의 팬 축동력), 각 분모는 기준 운전점이며 0이 아님. 팬·유체·시스템이 비교 가능한 조건에서의 유사법칙이다. 실제 설비 전기 입력은 모터/VFD 효율까지 포함하며 다를 수 있고, 필터·덕트·댐퍼·부품 적재가 달라지면 기준 운전점과 유동장이 변한다. AMCA 203은 설치 현장 팬 성능 측정을 다룬다. https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html .

즉 RPM→Q→국소 풍속 지도→h 맵→부품 냉각 순서로 구현한다. 구역 평균풍속 Q/A를 부품 모든 표면에 적용하지 않는다. 교정 모델 후보 h_j=f_j(u_rel,T_a,T_s, rack_load, orientation, zone_id). 유효계수 모드는 동일한 검증된 조건에 한정한다. 별도 전력장부:

$$
E_{\rm fan}[\mathrm{kWh}]=\sum_n P_{\rm el,n}[\mathrm W]\Delta t_n[\mathrm s]/3.6\times10^6.
$$

설비 전체 전력과 부품당 배분을 분리하고 같은 팬을 여러 부품이 공유할 때 설비 에너지를 중복 청구하지 않는다. 부품 냉각열은 Q_part=Σ_i m_i∫c_p,i(T)dT [J]. 설비 전력비와 냉각시간을 함께 최적화하되 동일 양으로 취급하지 않는다. 위 DOE/AMCA 및 NEA 열전달 자료에 기반한 설계 제안: https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf .

적재가 많아 공기가 가열되는 재순환 냉각실에서는 공기 온도도 입력이 아니라 상태로 승격할 수 있다. 제안 식:

$$
C_a\dot T_a=\sum_i h_iA_i(T_i-T_a)+\dot m_a c_{p,a}(T_{\rm in}-T_a)-UA_w(T_a-T_w)-\dot Q_{\rm cooler}.
$$

C_a [J/K], m_dot_a [kg/s]는 외부 유입 및 대응 배기 질량유량, UA_w [W/K]는 벽 열전달, Q_dot_cooler [W]는 냉각 코일 제거열. 재순환 내부 공기는 외기 유입량으로 중복 계상하지 않는다. 계수 및 혼합 가정 검증이 필요하다. 다수 이동 부품과 행거·공기 스트림을 분리한 산업용 오븐 축약 접근의 참고: P. P. Rao (2013), Applied Thermal Engineering 61(2), 381–392, https://doi.org/10.1016/j.applthermaleng.2013.07.040 . 이는 가열 오븐 모델로 냉각실에서의 정확도는 not found.

## 4. (c) 실무 숫자와 유효범위: 보편 상수로 등록하지 말 것

### 4.1 공개 엔지니어링 계수 범위

NEA/LJ Energy(2019), SCEM Reference Manual, Table 12.3, Eq.(12.3), Fig.12.8, Example 12.2, 인쇄 pp.170–172는 엔지니어링 실무 참고값이다. 원 시험 장치의 독립 측정 프로토콜이 제시된 특정 코팅 연구가 아니다. https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf .

| 계수/조건 | 수치 | 원자료의 성격과 한계 |
|---|---:|---|
| 공기 자연대류, 온도차 100°C 미만 | 1–10 W/(m² K) | Table 12.3 참고 범위; 치수/적재별 통계 범위 아님 |
| 기체 강제대류 | 10–1000 W/(m² K) | 같은 표의 넓은 기체 범위; 공랭 도장 라인 초기값으로 그대로 사용 불가 |
| 수직 평판 표면 70°C, 공기 30°C, 자연대류 | 약 6.5 W/(m² K) | Example 12.2, Fig.12.7을 이용한 계산 예 |
| 같은 예의 상대풍속 10 m/s 강제대류 | 약 32 W/(m² K) | Example 12.2, Eq.(12.3)을 이용한 계산 예 |
| 해당 매뉴얼의 풍속식 그래프 | 0–20 m/s 표시 | Fig.12.8 그래프 축; 검증된 상관식 운전 범위를 증명하지 않음 |
| 산화된 연강 / 연마 연강 방사율 | 0.79 / 0.07 | Table 12.4 대표값. 도막이 있는 표면 또는 IR 대역 방사율로 전용 금지 |

출처(표 전체): https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf .

매뉴얼 Eq.(12.3)의 실무 간이식은 숫자 u를 m/s로 넣는 형태이다.

$$
h_{\rm guide}=10.45-u+10\sqrt{u}\quad [\mathrm{W/(m^2K)}].
$$

엄밀한 차원식으로 해석하려면 u를 1 m/s로 정규화한 무차원 속도값으로 대입한다. 1, 4, 10 m/s에서 각각 19.45, 26.45, 약 32.07 W/(m² K)(식의 산술 평가). u=0의 값 10.45는 별도 자연대류 범위의 상단과 일치하지 않고, 충분히 큰 풍속에서는 비물리적 추세가 생긴다. 따라서 이 식을 전 운전영역의 범용 물리법칙으로 채택하지 않는다. 원 실험의 형상·유동 방향·난류·측정불확도·회귀 구간: not found. 개념 설계의 비교용 reference로만 유지한다. 실제 h의 독립 측정 맵이 우선이다.

### 4.2 생산 라인에서 공개된 수치

| 실제 또는 제안된 라인 | 산업 숫자 | 사용 가능 범위와 출처 |
|---|---|---|
| PCI 전문가 답변, 2024 | 건조 후 도장 전 125°F 이하; 얇은 판 5–10 min 정도 | 부스 진입 목적, 경험칙; 두께·질량·h·온도곡선 not found. https://www.powdercoatedtough.com/News/ID/5381/Ask-the-ExpertsMayJune-2024 |
| TD Finishing, Powder Coating Facility (웹 사례, 날짜는 명시 확인 못함) | 최대 275 kg 휠, 3.5 m/min, 로 60 min/200°C, 자연 냉각 77 min | 벤더가 밝힌 라인 능력과 구역 체류. 실측 초기/반출온도·실물별 질량·h·계측 불확도 not found. 직접 페이지 열기 실패, 검색 색인 근거. https://tdfinishing.co.uk/news-resources/case-studies/powder-coating-facility/ |
| Ilaria Paolomelo, 2025-12-03, ipcm International Paint&Coating Magazine, OFAS/Verona Impianti | 최대 부품 두께 30 mm, 가열구역 약 50 min, 컨베이어 1.80 m/min, 가열 트랙 90 m, 60 kg/m 체인하중 능력 | 경화 후 긴 냉각 과정 명시. 냉각 트랙 길이·시간·말단온도·h not found. https://www.ipcm.it/en/exclusive-content/energy-efficiency-and-high-performance-new-coating-plant.aspx |
| Jotun 2024-08-27 | Super Durable 2903의 후취급 기준 40°C 미만 | 특정 도료 AG의 품질 지침, 실제 냉각 시간·풍속·h not found. https://jotundatasheetsprod.blob.core.windows.net/ags/AG%C2%A416393%C2%A4Jotun%20Super%20Durable%202903%C2%A4Euk%C2%A4GB.pdf |

TD 사례의 77 min × 3.5 m/min = 269.5 m는 연속 일정 속도를 가정한 이동 경로 길이 환산값이다(건축 평면 길이 또는 실제 냉각기 사양으로 발표된 수치 아님). OFAS의 50 min × 1.80 m/min = 90 m는 공개 가열 트랙 수치와 일치한다. 이를 냉각에 적용할 때에는 실제 경로 길이, 정지·대기 및 공기 구역을 확인해야 한다.

### 4.3 현장과 학술 모델의 차이

- Cavalcante, E. S.; Vasconcelos, L. G. S.; Farias Neto, G. W.; Ramos, W. B.; Brito, R. P. (2020), Progress in Organic Coatings 140, 105479, Automotive painting process: Minimizing energy consumption by using adjusted convective heat transfer coefficients. 산업 자동차 Elpo 가열/경화로 데이터에서 서로 다른 차체 부위의 대류계수를 조정하는 다목적 적합 절차를 제안했다. 공개 초록/Highlights 근거이며 전문 열기는 403으로 실패. 부위별 h 숫자표, 독립 냉각구역 계수 및 전체 원시 데이터: not found. https://doi.org/10.1016/j.porgcoat.2019.105479 ; https://www.sciencedirect.com/science/article/pii/S0300944019311865 .
- Rao, P. P. (2013), Applied Thermal Engineering 61(2), 381–392, A heat exchanger analogy of automotive paint ovens. 공개 초록은 차량과 운반구 및 공기의 3개 스트림, 정상 CFD로 추출한 대류계수·공기온도와 시험자료 보정의 조합을 제시한다. 실제 공정에는 계산 절약을 위한 축약이 유용하다는 근거이지만 본 과제의 냉각 정확도를 직접 검증한 결과는 아니다. https://doi.org/10.1016/j.applthermaleng.2013.07.040 .
- 현장 도료 업체 PPG의 FAQ는 제품별 경화곡선, 금속 두께 차이, 적재·로 위치 차이, 컨베이어 정지에 따른 과열 가능성을 설명한다. 따라서 열해석에서 재현한 평균 부품 온도만으로 제조 허용 여부를 판정하지 않는다. https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions .

확립된 보존법칙과 현장 보정법의 차이는 h가 물질의 고유 상수가 아니라 경계 조건의 유효 파라미터라는 점이다. 현장에서는 센서 프로파일에 맞는 조건부 값이 생산 제어에 쓸모 있지만, 그 값을 검증 없이 다른 형상/부품/적재로 이전하는 것은 근거가 부족하다. 본 연구에서는 대류·복사·치구를 분리 측정하지 못하는 경우 total effective conductance라고 이름 붙이고 조건의 범위를 저장한다.

### 4.4 운전영역 계약 및 모델 승격 조건

| 조건 | 처리 제안 | 근거 |
|---|---|---|
| 평판·균질 초기온도·작은 Bi | 1노드 후보, 실제 관심 위치의 최대 편차도 검수 | COMSOL 6.4, https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html |
| 저전도 코팅, 두꺼운 적층, 비대칭 냉각 | 두께 방향 RC/1D, 앞뒤 온도 관측 | COMSOL thin layer, https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.096.html |
| 복잡 형상, 얇은 판과 두꺼운 브래킷 혼재, 적재 차폐 | 위치별 H 또는 h, 다영역 모델; 실제 센서 지도 및 필요시 별도 CFD | 산업 차체 모델 및 PPG https://doi.org/10.1016/j.porgcoat.2019.105479 ; https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions |
| 팬/댐퍼/필터/적재 변경 | 운전점과 국소 풍속 재측정, 검증 맵 바깥이면 out_of_domain | AMCA 203 https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html |
| 공기 온도가 취급 기준에 근접/초과 | 열조건 도달 불가/불확실을 표시, 벽·치구까지 다른 냉각 경계가 있는지 점검 | 열수지 https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf |
| 미경화 도막, 잔류용제, 내부 발열/상변화 또는 물 냉각 | 건식 무발열 모델 중지, 별도 반응/물질/상변화 에너지 모델 필요 | 경화 온도 이력과 품질에 대한 PPG https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions ; 기존 반응 열수지 https://doi.org/10.1016/j.ijthermalsci.2005.04.004 |
| 표면은 식었지만 내부 고온, 적층 후 재가열 가능 | 최대 관련 위치·유지조건과 적층 후 경계 변경을 포함 | COMSOL 층 이론 및 ISO 적층 시험 https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_theory.07.030.html ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/04/50486.html |

검증된 제조 대상 전체를 커버하는 공랭 h(T,u) 독립 측정 범위, 특정 경화 도막의 계면 열저항 범위, 주어진 풍속식의 생산라인 허용 오차: **not found**. 이 때문에 문헌 숫자는 sensitivity sweep의 초기 범위나 비교값으로만 사용하고 승인된 모델 파라미터로 승격하지 않는다.

## 5. (d) 공개 산업 온도 프로파일: 그림 위치, 교정 자료, 재현 수준

### 5.1 실제 벤더/실무 사례의 데이터 장부

| ID / 저자·연도·매체 | 공개 원표/그림 위치 및 데이터 | 계측 정보·불확도·한계 | 출처 |
|---|---|---|---|
| P1 Datapaq, Cambridge, 1999-12-23 수집, 2011-05-05 출력, EasyTrack2 예시 보고서 | 공개 배포 PDF 후반부의 제목 Datapaq Insight for EasyTrack Report, Product: Garden Chair, Temperature Profile. 공기 1채널 및 제품 높이별 5채널, 샘플 간격 5 s. 추출된 도표 설명상 약 16분부터 냉각, 약 21분 종료 시 부품 약 70–90°C. | 배포처는 제3자이고 Datapaq 로고/보고서 내 날짜가 있는 예시. 도표 근사값이지 원시 수치 아님. 같은 PDF의 EasyTrack2 사양은 로거 ±0.5°C이나 이 1999년 런의 교정 이력·실제 센서 총불확도는 not found. 40°C 도달 데이터는 not found. | https://5.imimg.com/data5/SELLER/Doc/2021/3/UL/GJ/AX/1010636/esic.pdf |
| P2 Datapaq EasyTrack3 User Manual, MA5700A Issue 1 (2017 계열) | Data Analysis, View Data, 인쇄 pp.83–84. 공기/제품별 Powder Coat File(Plot Zoom) 그래프와 부분 숫자 그리드. Data Export 절에 원시 time-temperature를 CSV로 내보내는 기능 명시. | Type K, 로거 사양은 pp.12 및 27 별도. 그림은 소프트웨어 예시로 냉각 구간 전체 raw table, 물성, 교정성적서 및 작업물 풍속 not found. | https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf |
| P3 Steve Offley (2020-08), PhoenixTM 벤더 기술기사, Innovations in Oven Monitoring in the Automotive Coating Industry | p.6 Fig.9(반복 가열·냉각 온도 프로파일), p.7 Fig.11 Automotive Report Phoenix Factor의 차체 다점 온도-시간 그래프, 센서 위치 그림 및 구역 설정 표. | 실제 생산체 계측 방법의 예시/보고 양식. 특정 그래프의 로거 모델 및 개별 교정 불확도와 원시 CSV, 임계온도 교차 구간의 정확 수치는 not found. 광고 자료이므로 독립 검증용 데이터셋으로 승격 금지. | https://www.phoenixtm.com/wp-content/uploads/2024/07/PhoenixTM-Editorial_Thru-process-Monitoring-in-Automotive-Coatings_Aug-2020.pdf |
| P4 Steve Offley (2019 Jan/Feb), Aluminium International Today, Driving powder coating quality in the architectural aluminium industry | Fig.1 제품을 따라가는 프로파일러, Fig.6 실제 알루미늄 도장용 분석 화면 및 센서 위치·온도/시간 프로파일. | 제조사 실무 기사; 원시 온도표·냉각 완료 온도·계측 불확도 not found. | https://www.phoenixtm.com/wp-content/uploads/2024/07/New-Aluminium-International-Today-Article-Jan-2019-Aluminium-Powder-Coating.pdf |
| P5 Roger Cummings & Mike Huddleston, H.B. Fuller (1995), FINISHING '95 Conference and Exposition, A Powder Coating Line Audit | 첨부 CURE OVEN TEMPERATURE CURVE 및 printout 인쇄 pp.15–16. 공기 1 및 부품 3 위치의 peak/시간 요약, 그래프. 약 125 lb 캐비닛의 감사 예시; 로 공기 및 부품 온도가 다름. | 문서에 익명화/예시 업체명 사용. 냉각 도달시간을 읽을 전체 원시표, 실제 풍속 및 온도 불확도 not found. 스크린샷 오류로 그래프 하강부 수치 미추출. | https://p2infohouse.org/ref/25/24169.pdf |
| P6 CAS DataLoggers, Monitoring Paint Curing Oven Temperature, 2019 공개 application note (PCI Magazine 2020-05-01에도 소개) | 제설 장비와 브래킷 등 서로 다른 부품이 동일 라인을 통과하는 현장의 로 프로파일링 적용 사례. 공개 PDF p.1부터 장치 도입 배경. | 벤더 사례, 외관과 박리 불량에 대한 문제 해결 맥락; 완전 냉각곡선 및 교정 불확도 not found. | https://www.dataloggerinc.com/wp-content/uploads/2019/09/19-Monitoring-Paint-Curing-Oven-Temperature.pdf ; https://www.pcimag.com/articles/107378-monitoring-paint-curing-oven-temperature?v=preview |

P1의 도표에 대한 숫자는 검색/문서 추출 결과의 근사적인 읽기이다. 스크린샷 원본 확인에 실패하여 이 값을 정밀 데이터로 내보내거나 회귀하지 않는다. P2의 숫자 그리드는 일부 구간 예시이며 전체 냉각 raw CSV가 아니다. P3/4는 그림을 찾았으나 해당 그림의 독립적인 온도 교정 증거를 찾지 못했다. 계측기 사양을 각 그래프의 실제 계측 불확도로 붙이는 오류를 피한다. 위 모든 자료는 신규 실무 시각의 후보이며, 일반 조사에 이미 수록된 학술 실험을 반복 나열하지 않았다.

### 5.2 로거 및 센서의 실무 성능 숫자

Fluke/Datapaq, EasyTrack3 User Manual, MA5700A Issue 1, 인쇄 pp.12, 27:

| 항목 | 벤더 사양 |
|---|---|
| 열전대 | Type K, 로거 계측 범위 -150–500°C |
| 로거 자체 정확도 | -100°C 초과 범위에서 ±0.5°C, 로거 교정온도와 운전온도 차에 따른 추가 오차 1°C당 0.01°C 명시 |
| 로거 분해능 | 0.1°C |
| 샘플링 간격 | 0.5 s–60 min (1 s 이상은 정수 초 설정) |
| 실제 로거 내부 운전온도 | 0–85°C |
| 벤더 제공 열전대 정확도 | 0–1250°C 범위에서 ±1.1°C 또는 ±0.4% 중 큰 값 |

표 출처: https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf . Fluke의 2017-06-14 발표는 EasyTrack3 로거 및 열전대의 결합 정확도 ±1.6°C도 제시한다. 이는 해당 사양 설명이며 전체 측정 온도 범위/추가 조건은 매뉴얼과 함께 확인해야 한다. 특정 생산 런의 확장불확도 U, 포함인자 k, 신뢰수준이 주어진 값이 아니다. https://www.flukeprocessinstruments.com/en-us/about-us/press-releases/easytrack3-heat-protection-range-temperature-profiling-paint-operations .

PhoenixTM Compact Finishing System, PTM1-006C 데이터시트(공개 영문/미국판): 6채널 K형, 로거 측정범위 0–500°C, 정확도 ±0.3°C, 분해능 0.1°C, 운전 내부온도 상한 80°C. 이는 로거 사양이지 열전대 설치와 도막 표면 온도 대표성을 포함한 총불확도는 아니다. https://www.phoenixtm.com/assets/PDF-Uploads/PDF/Brochures/us/US-V11-Literature/PhoenixTM_Compact-Brochure_V4.00_US_Email.pdf .

IR을 사용한다면 ASTM E1256-17(2022)의 교정·응답·시야 평가와 ASTM E1933의 방사율 보정 절차가 후속 근거가 된다. IR의 픽셀 평균, 표면 최대값, 접촉면 영역을 명확히 구분한다. 실제 코팅 완성품의 calibrated IR 냉각곡선과 해당 카메라 교정증명서 및 raw table을 함께 공개한 산업 자료: not found. https://store.astm.org/e1256-17r22.html ; https://store.astm.org/standards/e1933 .

### 5.3 실측 데이터 수집을 재현 가능한 작업으로 만드는 방법

Datapaq EasyTrack3 매뉴얼 Data Export에 따르면 Raw Measurements 선택, Export Every=1 설정, CSV 복사가 가능하다. https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf .

공장 검수 시 보고서 PDF뿐 아니라 아래를 요청한다(우리의 요구 계약 제안):
 
- 원시 paq 또는 해당 벤더의 원본 프로파일 파일, 모든 샘플의 CSV, 시간 기준 및 로/냉각 구역 이벤트.
- 공기/부품/치구 온도 채널 배치 사진 및 위치 좌표, 로거·열전대 교정일·성적서·부착 방식.
- 같은 물리 시각으로 기록한 RPM, 유량·국소풍속, 전력, 컨베이어 위치, 도료 ID, 질량, 두께, 부품 적재 구성.
- 생산 정상·최대 적재 상태, 예상되는 외기 범위, 팬 off/저속/고속 등 승인 운전 범위의 실제 계측과 계수 산정 방법.
- 제품별 도장 TDS·AG·경화 품질 결과 및 반출/적층/그리퍼 한계. 개인정보나 생산 기밀은 현장 승인을 거쳐 비식별화.

이 계약을 충족한 공개 코팅 부품의 전체 자료는 not found. P1–P6는 현장 프로파일링 방법·관측 채널 설계 및 데이터 요청 양식 참고이며, 기존 일반 조사에 있는 학술 원표를 대체하는 완전 검증 세트가 아니다.

## 6. (e) Held-out 검증: 공장 인수 시험(FAT/SAT)에 추가할 블라인드 런

### 6.1 독립 계수와 시험 런의 분리

다음은 실제 공장을 대상으로 새로 실행해야 하는 시험 제안이다. 이미 수행되었거나 합격했다는 주장이 아니다. 계측 불확도를 포함한 합부 판정은 JCGM 106:2012, https://www.bipm.org/en/doi/10.59161/JCGM106-2012 와 기존 보고서의 ASME V&V 20, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 의 관점을 참고한다.

1. 보정군 A: 부품과 같은 소재/도막의 별도 쿠폰 또는 형상군. 질량·c_p·k·방사율 등은 독립 자료/시험으로 확보한다. 정상상태 전기 가열 쿠폰에 투입한 전력에서 복사/치구/배선 손실을 빼거나 별도 냉각 시험으로 H를 얻는다.
2. 정상상태 대류 계수의 면 평균 산정 후보:
   
$$
h_j=\frac{P_{\rm heat,j}-\dot Q_{\rm rad,j}-\dot Q_{\rm parasitic,j}}{A_j(T_{s,j}-T_{a,j})}.
$$

분자 W, 분모 m² K; h_j W/(m² K). T_s는 실제 표면온도, Q_dot_parasitic은 접촉·배선 등 미포함 손실. 한 쿠폰에서 총 전력만 재고 면별 기여를 구분할 수 없으면 단일 평균값으로 보고한다. 열수지 근거 NEA Eq.(12.2), Eq.(12.4) https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf . 이 식은 독립 교정 실험 설계로, 본 조사에서 실험 실행 결과는 not found.
3. 검증군 B: 다른 생산 로트 및 다른 시편 ID, 보정에서 사용하지 않은 실제 적재 구성과 운전 시퀀스를 정한다. 단, B가 검증 대상 운전영역 안에 있도록 구성하고, 범위 밖 실험은 외삽 한계 탐색으로 별도 분류한다. B의 온도 출력은 별도 평가자가 보관. 입력과 보정 계수, 버전, 모델 종류, 관측 위치, 적분 스텝, 반출 사건 정의 및 허용오차를 먼저 동결한다. 동일 런의 인접 시간점 랜덤 분할은 하지 않는다.
4. 로거 열전대 프로파일, 원본 및 교정성적서, 팬 계측과 제품 품질 확인을 동시에 수집한다. Datapaq의 Raw Measurements 전체 내보내기 기능을 이용한다. https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf .

### 6.2 구체적인 held-out 시나리오와 계산 예시

제품 선정: Jotun Super Durable 2903 같은 AG가 있는 승인 제품의 코팅 부품을 선택하는 시나리오. 40°C 미만은 해당 AG에 실제로 나온 값이다. 나머지 숫자는 아래에서 **명목 예시**로 표시한 연구 설계이며 해당 도료의 실측 물성/계수라고 주장하지 않는다. https://jotundatasheetsprod.blob.core.windows.net/ags/AG%C2%A416393%C2%A4Jotun%20Super%20Durable%202903%C2%A4Euk%C2%A4GB.pdf .

| 시험 필드 | 사전 명목 설정(실험 시작 전 실제 계측값으로 교체 후 동결) |
|---|---|
| 시편 | 판형 알루미늄 기판 500×200×5 mm, 기판 질량 1.35 kg, 양면 피복; 본 계산 예시에서는 가장자리 열손실을 생략하고 유효 노출면적 A=0.20 m². 실제 시편은 가장자리·행거 면적을 포함해 검수한다. |
| 열용량 | 기판 cp=900 J/(kg K), 도막 두께 70 µm 및 가정 밀도 1500 kg/m³에서 m_c=0.021 kg, cp_c=1200 J/(kg K). 가정값이며 Jotun 인증 물성 아님. C=1240.2 J/K. 실제 경화막/기판 물성 독립 확보가 우선. |
| 초기 이력 | t=0의 실제 부품 초기온도 지도 입력. 명목 균일 180°C. 경화 품질 별도 합격; 로 제어 설정값을 대체하지 않음. |
| 외기/벽/치구 | 명목 공기와 대표 복사환경 25°C, 실제 각각 시간 이력. 이 예시에서는 총괄 H가 복사 등을 포함하며 별도 항 추가하지 않음. |
| 풍속·전력 | t=0–120 s: 낮은 팬 운전, 명목 상대풍속 1 m/s; t≥120 s: 명목 4 m/s. 실제 팬 rpm, u, P_el, 컨베이어 속도 및 위치 기록. H는 독립 보정 A에서만 확정. |
| 보정 계수(수식 테스트용 가정) | 0–120 s H=3 W/K (h_eff=15 W/(m² K)), 이후 H=6 W/K (h_eff=30 W/(m² K)); 설명용 총괄계수로 임의 지정한 값이며 측정값 아님. |
| 출력 채널 | 가장 두꺼운 위치·앞뒤 중심·풍하측/그리퍼 지정면 온도 [°C], 센서와 동일한 위치의 모사온도, 최대 표면온도, 40°C 미만 도달시간 [s], 구역별 에너지 [J, kWh], quality flags. |
| 실측 종료 | 최소 1200 s 또는 모든 지정 위치가 사전 유지조건을 만족할 때까지. 예시 유지시간 20 s, 샘플 간격 1 s; 명목 계약이며 현장 목적에 따라 시험 전 승인. |
| 데이터 잠금 | A 계수 파일과 B 입력 이력/초기조건/센서 위치는 공개, B 결과 온도는 비공개. B 출력 공개 전 acceptance contract 및 예측 파일 해시 저장. |

위 명목값에서 1노드 해를 사용한 검산 예:

$$
T(120)=25+(180-25)e^{-3(120)/1240.2}\approx141.0^\circ C,
$$

$$
\hat t_{40}=120+\frac{1240.2}{6}
\ln\frac{T(120)-25}{40-25}\approx543\ {\rm s}.
$$

40°C의 교차시각이며 실제 엄격 미만 판정은 이후의 시간, 20 s 유지까지 요구하면 명목 563 s 이후이다. 실제 물리 틱/스케줄러 틱을 고려하여 반출한다. 이 수치가 실측 부품의 냉각시간을 검증했다는 의미는 전혀 없다. 공식의 근거: https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html . 실제 독립 B 런의 온도곡선, 계수, 예측 오차, 판정: not found.

### 6.3 오차 지표와 불확도

사전 정의한 채널·시각 비교에서:

$$
e_{r,k}=\hat T_r(t_k)-T_{r,\rm obs}(t_k),\quad
RMSE_T=\sqrt{\frac1N\sum_{r,k} e_{r,k}^2},\quad
E_{\max,T}=\max_{r,k}|e_{r,k}|.
$$

r은 센서 위치, k는 시간 인덱스, N은 유효한 센서-시각 비교쌍의 수(결측 제외 규칙 사전 고정), 온도 오차 [K]. 위치별 오차와 최대 관심 위치의 오차를 따로 보고한다. 시각 보간은 실제 샘플 이력에 맞추며 임계 교차는 동일한 기준·유지조건으로 계산한다.

$$
e_t=\hat t_* -t_{*,\rm obs}\quad [s],\qquad
E_{\rm early}=\max(0,-e_t)\quad [s].
$$

음수 e_t는 너무 이른 반출 예측. 미도달 런은 관측 종료 이후의 우측 검열로 처리하며 가짜 0초 또는 종료초를 정확 도달시간으로 기록하지 않는다. 센서 및 시간 비교의 가중/제외 규칙도 동결한다.

측정·입력·수치 불확도를 독립으로 볼 수 있는 경우 u_val²=u_meas²+u_input²+u_num². 상관된 입력은 공분산 포함. 모든 성분 단위가 K 또는 s로 일치해야 한다. U_val=k_cov u_val, k_cov는 포함인자. NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty 및 JCGM106 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 참고.

특히 임계부근의 냉각 기울기가 작으면 온도 불확도가 시간 불확도로 확대된다.

$$
u_{t,T}\approx\frac{u_T}{|dT/dt|_{t_*}}.
$$

위 명목 검산에서 |dT/dt|=6(40-25)/1240.2≈0.0726 K/s. 1.6 K의 온도오차 규모를 대입하면 약 22 s의 시간오차 규모이다(선형화 예시). Fluke의 ±1.6°C 사양을 그대로 u_T 또는 특정 확장불확도로 해석해서는 안 되며, 여기서는 계측 성능 규모를 보여주는 산술 예이다. 센서가 불충분하면 시간 허용오차를 무리하게 좁혀 합격시키지 않고 계측을 개선해야 한다. Fluke 사양: https://www.flukeprocessinstruments.com/en-us/about-us/press-releases/easytrack3-heat-protection-range-temperature-profiling-paint-operations .

### 6.4 사전 허용오차 결정과 반출 승인 분리

다음은 가상의 스케줄링용 인수시험 계약이다. 프로젝트의 실제 택트, 품질비용, 작업자 위해 평가, 계측 불확도가 주어지지 않았으므로 숫자 자체는 승인 대기가 필요하다. 모델 검증의 목적은 물리 온도와 시간 예측의 신뢰성을 평가하는 것이며, 작업자 화상 안전을 승인하는 시험은 별도이다.

| 계약 항목 | 결과를 보기 전 승인할 예시 | 선택 근거 및 실패 시 |
|---|---|---|
| 온도 오차 | RMSE_T ≤ 2 K 및 E_max,T ≤ 4 K | 다음 공정 온도 여유/센서 불확도에 맞춰 승인. 숫자는 제안값. |
| 도달시간 | e_t의 늦은 방향 ≤30 s, 이른 방향 ≤15 s | 늦음은 체류·생산성, 이른 예측은 조기 반출 위험을 구분한 예. |
| 의사결정 규칙 | e_t+U_val,t ≤30 s AND -e_t+U_val,t ≤15 s; 온도 최대오차에도 정한 불확도 여유 반영 | JCGM106의 guard-band 원리를 적용한 보수적 제안. U가 지나치게 크면 불확정/재계측. |
| 제품별 반출 | 측정 또는 검증된 예측 상한이 40°C 미만, 실제 경화/포장 품질 별도 OK | Jotun 예시 AG와 ISO 9117-2 범위 참고. 사람의 접촉 조건은 ASTM C1055 별도 위험평가. |
| 검증 분리 | 적재/형상별 반복 및 다른 로트, 최소 1개의 독립 검증 시퀀스. 실제 필요 반복 수는 불확도·공정 변동 및 위험으로 정함 | 출력 공개 후 모델 변경하면 재시험. 통계적 보장에 필요한 표본수는 not found(현장 정보 부족). |
| 수치 정확도 | 1 s 적분과 0.5 s 등 수렴 검토, 사전 수치오차 예산 | 숫자는 테스트 제안. 변화 이벤트에서 적분 분할. |

JCGM 106:2012, The role of measurement uncertainty in conformity assessment, https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; ISO 9117-2 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/04/50486.html ; ASTM C1055-20 https://store.astm.org/standards/c1055 ; 제품 AG https://jotundatasheetsprod.blob.core.windows.net/ags/AG%C2%A416393%C2%A4Jotun%20Super%20Durable%202903%C2%A4Euk%C2%A4GB.pdf .

불확도 여유를 보고 나서 임의로 줄이거나 허용오차를 늘리지 않는다. 허용오차는 실제 공정의 반출시간 여유, 하역·포장 압흔 허용기준, 설비 정지 비용, 소비자/생산자 위험 및 측정능력으로 사전 결정한다. 제품/설비가 달라지면 기존 합격을 그대로 이전하지 않는다.

## 7. TAKT 및 공통 물리 엔진의 실무 구현 단위

공통 엔진이 물리 시각·형상·단위·상태 저장과 복원을 담당한다는 프로젝트 전제에 따라 M130을 다음 어댑터로 구현할 것을 제안한다. 코드 수정 및 실제 공장 승인 작업은 이 보고서 범위 밖이다.

| 자료 객체 | 핵심 필드 |
|---|---|
| part_thermal_spec | substrate_id, coating_id, TDS/AG version, measured_mass_kg, cp_curve, k_curve, density, DFT_map, emissivity_kind, exposed/contact/handling face roles |
| cooling_zone | geometry/length, ambient_temperature_history, wall_temperature_history, fan_id, rpm, relative_air_velocity_map, electric_power, rack_load, fixture_state |
| cooling_coefficient | model_kind=separate_h_rad_contact 또는 effective_H, measurement_ref, calibration_run_ids, units, condition_min/max, uncertainty, allowed_part_family |
| handling_contract | next_stage_id, product_limit, surface_contact_roles, core_condition_if_needed, cure_ok, stackability_ok, strict_limit, dwell_s, decision_rule, approval_status |
| thermal_state | physical_time_s, conveyor_position_m, T_nodes_K, current_zone, hold_elapsed_s, energy_J, validity, threshold_crossed_at_s |
| evidence | profile_raw, CSV, logger/probe_id, calibration_certificate, sensor_location, frozen_model_and_inputs_hash, heldout_case_id, tolerance_contract_hash, pass/fail/inconclusive |

운영 모델 승격 규칙은 COMSOL의 열용량·thin layer 선택을 참고하되 도료·형상·적재별 실제 오차로 최종 선택한다. https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.096.html .

최소 테스트: (i) 일정 H 해석해와 수치해의 일치, (ii) 외부 열유량 0일 때 총열량 보존, (iii) 구역 전환 및 컨베이어 정지/재기동, (iv) 치구 열교환/두께구배로 인한 표면 재가열, (v) 외기≥한계에서 미도달, (vi) 저장 복원 후 동일 입력의 결과 일치, (vii) 물성/풍속/온도 제한 누락 시 unknown, (viii) 제품별 strict threshold와 계측 guard band, (ix) 실측 검증 영역 밖의 외삽 경고. 이는 제안한 내부 시험으로 수행 결과는 not found.

현장에서는 우선 라인 속도와 팬 설정을 바꾸어 체류시간·열성능·전력비를 비교할 수 있도록 만들되, 실제 온도 프로파일의 독립 검증을 통과하기 전에는 해당 레버의 최적값을 생산 적용 권고로 표시하지 않는다. 공급사 제품별 품질 기준과 실제 운전조건이 반드시 연결되어야 한다. 참고: PPG https://www.ppg.com/en-US/industrialcoatings/frequently-asked-questions ; DOE/AMCA https://www.energy.gov/sites/prod/files/2014/05/f16/fan_sourcebook.pdf ; AIAG CQI-12 https://www.aiag.org/training-and-resources/manuals/details/CQI-12 .

## 8. 최종 판정과 이 시각이 우리 사례에 바꾸는 것

(a) 측정 항목 및 적용범위: 표준/벤더 자료 확보. 실제 생산 대상의 물성·질량·두께·풍속은 미제공. (b) 집중열용량과 층별 구배: 벤더 이론 문서 및 엔지니어링 방정식 확보. (c) 실무 참고 h 범위: 일부 확보, 실제 코팅 냉각의 독립 측정 계수 및 유효범위는 not found. (d) 공개 산업 TC 프로파일·그림과 장치 정확도: 확보, 특정 런의 불확도·40°C까지 원시곡선과 완전 입력을 연결한 세트는 not found. (e) 독립 검증: 재현 가능한 블라인드 시험 계약 및 명목 계산 제시, 실제 held-out 결과 not found. 기존 조사 대비 벤더의 실제 40°C 기준, 산업 라인의 체류시간, 실제 로거 CSV 절차, 표준에 연결한 반출 조건이 핵심 추가 근거이다. 다음 표로 채택 후보를 정리한다.

| 이 시각이 우리 사례에 바꾸는 것 | 근거 URL |
|---|---|
| M130 기본 모델을 제품별 취급온도 사건으로 하고, 40°C 미만은 Jotun 특정 도료의 profile에만 저장 | https://jotundatasheetsprod.blob.core.windows.net/ags/AG%C2%A416393%C2%A4Jotun%20Super%20Durable%202903%C2%A4Euk%C2%A4GB.pdf |
| 경화로 전·후 냉각을 분리하고 설비 체류시간과 물리 도달시간을 분리 | https://www.warnercustom.com/process/cooling-tunnel.aspx ; https://www.powdercoatedtough.com/News/ID/5381/Ask-the-ExpertsMayJune-2024 ; https://tdfinishing.co.uk/news-resources/case-studies/powder-coating-facility/ |
| 사람 안전·도막 적층·기계 취급의 승인 기준 분리 | https://store.astm.org/standards/c1055 ; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/05/04/50486.html |
| 기판/도막 실측 열용량·두께·분말/경화막 밀도를 분리 관리 | https://www.iso.org/standard/79998.html ; https://www.iso.org/standard/80807.html ; https://www.iso.org/standard/63004.html ; https://www.iso.org/standard/69943.html ; https://powdercoatings.brand.akzonobel.com/m/5c9d84f33abd5678/original/Interpon-700-AS.pdf |
| 1노드에서 RC/다층으로 필요 시 승격하고 thin layer의 열적 판정 수행 | https://doc.comsol.com/6.4/doc/com.comsol.help.heat/heat_ug_theory.07.039.html ; https://doc.comsol.com/6.3/doc/com.comsol.help.heat/heat_ug_ht_features.09.096.html |
| h 참고값은 초기 비교에만 쓰고 팬 현장 성능 및 적재별 풍속·온도 프로파일로 독립 보정 | https://www.nea.gov.sg/docs/default-source/our-services/energy-efficiency/industrial-sector/scem/scas.pdf ; https://www.amca.org/publish/publications-and-standards/amca-publications/amca-publication-203-90-%28r2011%29-field-performance-measurement-of-fan-systems.html ; https://doi.org/10.1016/j.porgcoat.2019.105479 |
| 팬 전력·풍량·압력과 제품 방출열을 별도 장부로 관리하고 컨베이어 위치/체류시간을 계산 | https://www.energy.gov/sites/prod/files/2014/05/f16/fan_sourcebook.pdf ; https://www.ipcm.it/en/exclusive-content/energy-efficiency-and-high-performance-new-coating-plant.aspx |
| 생산 프로파일러 원본·CSV·센서 위치·개별 교정성적서를 데이터 계약에 포함, 공개 그림과 장치 스펙만으로 검증 통과 금지 | https://www.flukeprocessinstruments.com/sites/default/files/ma5700a-insight-et3-en-v1.pdf ; https://www.phoenixtm.com/wp-content/uploads/2024/07/PhoenixTM-Editorial_Thru-process-Monitoring-in-Automotive-Coatings_Aug-2020.pdf ; https://webstore.iec.ch/en/publication/2521 ; https://store.astm.org/e1256-17r22.html |
| 다른 로트의 held-out 시험, 사전 계약, 불확도 여유 및 조기 반출 오차를 별도 판정 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
