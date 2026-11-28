---
id: M125-webgpt-practice
question_id: M125
domain: manufacturing-processes
source: webgpt-practice
title: 분사 도장의 층별 전착 효율과 습도막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SPRAY_PAINTING,SENSOR_PAINT_A,SENSOR_PAINT_B,SENSOR_PAINT_C 행의 공정 모델·실측 연결 한계
---
# M125 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M125 — 순차 프라이머·색상·클리어 습식 도막 모델: 현장 실무, 표준, 벤더 관점

조사일: 2026-11-29. 조사 범위: 자동차 및 일반 금속·플라스틱 부품의 액상 분사 코팅. 기존 종합 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M125/webgpt.md 를 GitHub에서 읽고 출처 목록까지 대조했다. 기존의 Gaussian 커널, Kubelka–Munk 이론, EPA ETV 시험, 학술 논문에 대한 재설명 대신, 추가로 확인한 생산공장 규제 시험, 유럽 시험표준, 제품별 TDS, 계측기 매뉴얼, 공장 도입 사례에 집중한다. Deep Research는 사용하지 않았다.

**증거 표시:** [확립]은 보존식 또는 공식 표준의 확인 가능한 정의·범위, [실무]는 특정 공장·벤더의 관측 또는 지침, [조건부]는 사용 조건이 다른 사례·벤더 주장, [제안]은 TAKT에 도입할 설계로 해당 출처에서 직접 검증된 결과가 아니다. **not found**는 이번 조사에서 필요한 공개 증거를 확보하지 못했다는 의미다. 유료 표준 전문을 확보한 것으로 간주하지 않았다. PDF는 본문·표 추출과 페이지 이미지 확인을 병행했다. Dürr EcoBell3 사양표와 Bariska/Kleyer Fig. 5는 페이지 이미지 확인에 성공했으나 Ford 보고서 및 일부 TDS·매뉴얼 페이지는 이미지 도구 캐시 오류로 텍스트 추출에 의존했다. 원본 수치의 생산 적용 전 재대조가 필요하다.

## 0. 요약 및 이번 시각이 추가하는 결론

**[제안] 채택 모델은 '도료 레시피 카드 + 분출 고형분 장부 + 패치별 실측 분사 분포 + 단계별 잔류 휘발분 + 계측 가능한 층별 품질 판정'이다.** 현장에서는 모델의 수학적 정교함만큼 분사기에 실제 공급된 양, 시편의 전후 질량, 열이력, 위치별 도막 두께, 승인된 제품 레시피의 일치가 중요하다.

새로운 핵심 증거는 JLB Industries LLC(2021)의 Ford Michigan Assembly Plant(MAP) 규제기관 제출 시험보고서다. 프라이머·베이스·클리어를 중간 독립 경화 없이 도장하는 3-Wet 라인의 차체 전사효율 네 조건이 **71.6–76.2%**였고, 세 종류의 도료에 대한 개별 패널의 도포 전·부스 출구·소성 전후 질량과 도료 물성을 공개한다. 기존 보고서의 ETV 시험과 달리 실제 생산 차체 및 생산 로봇 프로그램을 이용한 자료다. 단, 차체 TE는 세 층의 통합값이며 층별 TE는 이 값으로 식별되지 않는다. 출처: JLB Industries, LLC, Ford MAP, November 2021, §§1,3–6, Tables 1,3–20, Michigan EGLE 공개 PDF https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

또 하나의 핵심은 동일 분사 기술의 TE가 시험표준에 따라 달라진다는 점이다. Graco의 목재 마감 장비 자료에서 HVLP는 ASTM D5009 시험 25–32%, EN 13966 시험 70–78%이다. 이 범위는 자동차 라인에 직접 이전할 상수가 아니다. EN 13966-1의 공식 범위도 시험에서 얻은 효율이 실제 사용에서 달성된다고 보장하지 않는다. https://www.graco.com/content/dam/graco/ipd/literature/flyers/344795/344795EN-C.pdf ; https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/

Volkswagen Navarra의 다층 두께 검사 설비는 실무 데이터 취득 가능성을 보여 준다. 통합업체 Procon Systems(2020)는 차체의 설정 가능한 200개 지점, 모델·색상별 측정 요청과 추세관리를 설명한다. 반면 이 지점들의 실제 층별 원시값·위치 좌표와 도장 레시피는 공개 페이지에서 **not found**. https://www.proconsystems.net/en/installation-of-robotized-cell-for-the-measurement-of-paint-thicknesses-in-the-vw-navarra-factory-n-56-en

본 보고서에서 숫자를 제시하는 세 종류의 목적을 구분한다. (i) OEM 생산 계측값은 해당 조건의 실측 근거, (ii) 도료 및 분사기 TDS는 공정 입력 제한과 시나리오 후보, (iii) 계측기 사양은 관측 가능성 판단 근거이다. 어느 것도 모든 도료와 형상에 보편적인 모델 계수가 아니다.

## 1. (a) 현장 경계, 계량과 작업 레시피

### 1.1 공정 경계와 공장 형태

[확립/규제] European Commission Implementing Decision (EU) 2020/2009, 2020-06-22, Official Journal of the European Union, BAT 24는 차량 코팅의 수계/혼합계, 프라이머·베이스 기능을 합치는 통합 공정, 중간 건조 없이 프라이머·베이스·클리어를 도장하는 three-wet을 구분한다. 신설·대규모 개조에 대한 해당 항목의 적용 조건도 명시한다. https://eur-lex.europa.eu/eli/dec_impl/2020/2009

[제안] 동일 엔진에서 공정 순서를 고정하지 말고 다음 레시피 유형을 지원한다.

| 유형 | 모델 이벤트 | 상태 전달 | 출처 |
|---|---|---|---|
| 3-Wet OEM | P 분사 → B 분사 → C 분사 → 공동 경화, 필요 시 실제 레시피의 플래시 구간 | 하층의 습막과 잔류 휘발분을 보존, 중간 경화 강제 금지 | https://eur-lex.europa.eu/eli/dec_impl/2020/2009 ; https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| 보수 도장(refinish) | primer/filler → 지정 플래시 또는 경화 → basecoat 여러 번 → 표면 상태 확인 → clear → 건조 | 지정된 층별 건조·재도장 가능 상태 기록 | https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GGF/285-270_Variant_wow_metal.pdf ; https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/100_Line_EN.pdf |
| 통합 공정 | 프라이머·베이스 기능을 결합한 제품/공정 → 상도 | 기능상 층과 실제 물리층을 분리 | https://eur-lex.europa.eu/eli/dec_impl/2020/2009 |

이 보고서에서 P는 전착 이후의 분무 프라이머/필러, B는 색상 베이스, C는 투명 클리어이다. 전착·실러·퍼티는 초기 상태 또는 별도 공정으로 처리한다. 세 레이어를 동일한 소재 밀도나 건조 상태로 가정하지 않는다. 동일 도료라도 OEM 자동 도장과 보수용 중력식 스프레이건을 한 보정군으로 섞지 않는다.

경계를 두 개 둔다. 공정 물리 경계는 혼합 완료 도료의 분사기 실제 출구에서 목표물·비목표물로 이어진다. 공장 원가 경계는 원료 투입, 배관 순환/재고, 색 교체와 세척, 회수, 압축공기, 부스 환기, 오븐 및 폐기물을 포함한다. [제안] 순환 유량 자체를 분출량으로 적산하지 않으며, 색 교체 손실 및 퍼지를 부착질량의 분모와 혼동하지 않는다. EU BAT 2,3의 소비 및 배출 개선 체계와 Ford의 분사기별 사용량 계량을 참고한 경계다. https://eur-lex.europa.eu/eli/dec_impl/2020/2009 ; https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

### 1.2 실제 계측의 기준점과 기록 형식

| 입력/출력 | 기호와 단위 | 현장 방법 및 기록 계약 | 근거 |
|---|---|---|---|
| 분사 중 체적 유량 | Q, m³/s 또는 mL/min | 분사기별 교정 유량계 적산, 로봇 ON/OFF와 동기화. 일정 시간 실제 배출액을 포집해 지시량과 대조 | Ford MAP §§3–4 https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| 혼합 도료 질량 유량 | q, kg/s | 직접 질량 계량 또는 q=ρ_l Q; ρ_l은 사용 상태의 도료 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/committee/04/79/47996/x/catalogue/ ; https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| 질량 고형분 | w_s, kg 지정 잔류 고형분/kg 혼합 도료 | 대표 배치별 용기 시료의 전후 질량, 시험 건조·온도·시간 명시; Ford는 ASTM D2369-20 | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://www.iso.org/standard/73848.html |
| 체적 고형분 | φ_s, m³ 경화막/m³ 사용 상태 액체 | 체적 고형분의 별도 실험, 도료 TDS의 기준과 일치 확인 | https://www.iso.org/standard/77255.html ; https://store.astm.org/standards/d4414 |
| TE | η_s, kg 부착 고형분/kg 실제 분출 고형분 | EN 평판, ASTM 비교용 시험 또는 생산 부품 전후 중량법을 식별하여 저장 | https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/ ; https://store.astm.org/d5009-02r23.html |
| 패스 | p,W,z [m], v [m/s], θ [rad] | 로봇 위치·자세·속도 이력, 실측 팬 폭 정의, 부품 좌표계, 피치; half/full/finish coat는 레시피 동작으로 저장 | https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf ; https://www.graco.com/us/en/homeowner/support/magnum-content/spray-techniques.html |
| 분사 보조설정 | 공기 압력 Pa, 기준상태 공기유량 Nm³/s, 회전속도 rpm, 전압 V | 분사 압력 측정 위치(입구/캡), 공기 기준 온도·압력, 벨·성형공기·접지·전압 기록 | https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf |
| 잔류 휘발분 | V, kg | 동일 ID 패널의 부스 출구·오븐 직전·소성 후 중량 | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://store.astm.org/d5087-02.html |
| WFT/DFT | h_w,h_d, µm | 습막 콤 또는 적격 비접촉계, 경화 후 금속 전자식 계측 및 개별층 단면/THz | https://store.astm.org/standards/d4414 ; https://store.astm.org/d7091-12.html ; https://www.itwm.fraunhofer.de/en/departments/processes-materials/layer-thickness-measurement/coating-thickness-measurement-multi-layer.html |
| 광학·표면 품질 | CR, 각도별 색좌표, GU | 흑백 대비 카드, 고정 조명·관측 기하의 분광측색, 금속/간섭 안료 다각도, clear 광택 | https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Coatings-2018-EN.pdf ; https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/d523 |
| 전력·공기·열 | P_el [kW], Q_air [Nm³/s], E [kWh], 연료 질량 [kg] | 계통별 적산계 및 공정 구간과의 시간 정합; 제품에 배분된 사용량은 별도 계정 | https://eur-lex.europa.eu/eli/dec_impl/2020/2009 ; https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf |

[실무] Graco 2010 산업 제품 카탈로그 ProMix 2KS, Flow Meters 표에는 G250 spur gear의 범위 75–3800 cc/min, G250HR 38–1900 cc/min, 두 제품의 점도 범위 20–3000 cP, 1/8-inch Coriolis의 20–3800 cc/min 및 0.1–3000 cP가 명시되어 있다. 이는 장비 선택 범위이며 측정 오차 보증값이 아니다. 저유량이나 정지·기동 구간의 계측 오차는 모델 입력에 반영해야 한다. https://wwwd.graco.com/Distributors/DLibrary.nsf/Files/344762B_Sec4_PlComp/%24file/344762B_Sec4_PlComp.pdf

[제안] 계량된 펄스 수 N, 펄스당 교정 부피 K_Q [m³/pulse]라면 ΔV_out=K_Q ΔN. 질량식은 ΔM_out=ρ_l ΔV_out이다. 실제 포집량 대비 오차, 영점, 펄스 분해능, 압력·점도 조건, 교정일을 보존한다. Ford 보고서처럼 실제 노즐 배출을 포집한 값으로 유량계를 검증한다. 해당 카탈로그의 정확도와 Ford 계측기별 완전한 불확도 예산: **not found**.

### 1.3 혼합·희석과 소비량

[제안/보존식] 각 혼합 성분 i에 대하여 체적 V_i [m³], 액체 밀도 ρ_i [kg/m³], 질량 고형분 w_i [kg/kg]이면

$$M_{\rm mix}=\sum_i\rho_i V_i,\qquad w_{\rm mix}={\sum_i \rho_i V_i w_i\over M_{\rm mix}}.$$

혼합 후 실제 밀도 ρ_mix, 체적 고형분 φ_mix는 독립 측정 또는 유효한 제조사 조성 기준을 쓴다. 부피 비가 곧 질량 비가 아니며, 경화 후 잔류량의 시험 기준이 같아야 위 질량식의 고형분 합성이 성립한다. 희석 시에도 공급 원액의 고형분 값을 그대로 쓰지 않는다. 혼합비의 제품 실례: BASF 285-270 4:1:1, 923-625 3:1:1 체적비. https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GGF/285-270_Variant_wow_metal.pdf ; https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GK/923-625_print.pdf

## 2. (b) 시험표준과 현장형 축약식

### 2.1 시험의 목적을 구분하는 표준 맵

| 발행기관, 연도, 문서 | 확인된 목적과 제한 | TAKT에서의 활용 |
|---|---|---|
| CEN/BSI/SIS, EN 13966-1:2003 | 액상 도료 분사장치의 평판 실험실 TE 비교. 시험 조건과 함께만 해석. https://knowledge.bsigroup.com/products/determination-of-the-transfer-efficiency-of-atomising-and-spraying-equipment-for-liquid-coating-materials-flat-panels ; https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/ | vendor_flat_plate_TE 별도 |
| ASTM International, D5009-02(2023) | 통제된 실험실 분무 TE 비교. 실험실 간 정밀도는 변수 통제에 좌우되며 효과 크기는 현장 경험 필요. https://store.astm.org/d5009-02r23.html | controlled_comparison_TE |
| ASTM International, D5327(공개 확인 판 D5327-97(2007)) | 일반 실험실 조건에서 분무 설정·조성 변화 비교. 현장 효과의 크기를 보장하지 않음. https://store.astm.org/d5327-97r07.html | 상대 경향 검증; 현행 판 전문 not found |
| ASTM International, D5066-91(2023), D5286-25 | 자동차 차체 및 일반 공장 조건의 TE 시험. https://store.astm.org/d5066-91r23.html ; https://store.astm.org/standards/d5286 | production_part_TE; 기존 보고서와 접점 |
| ASTM International, D5087-02 | 용제형 자동차 도료의 제어장치에서 처리 가능한 VOC 산정, 특히 베이크 오븐. https://store.astm.org/d5087-02.html | 휘발분 이동 계정; TE와 CE 구별 |
| ISO, ISO 2811-1:2023 | 피크노미터 밀도 시험. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/committee/04/79/47996/x/catalogue/ | as-applied 밀도 |
| ASTM International, D4414(공개 범위) | 콤/노치 게이지 습막 측정은 근사치이며 비휘발분 검증에 사용하지 말 것. https://store.astm.org/standards/d4414 | 현장 WFT 구간 측정 |
| ASTM International, D7091-12(열람 판) | 금속 기판의 자기/와전류 건조막 계측, 교정·검증·조정과 측정 제한. https://store.astm.org/d7091-12.html | 총 DFT 관측 모델; 현행 구매판 전문 not found |
| ASTM International, E2194-14(2025), E2539-25 | 각각 금속 플레이크, 간섭 플레이크의 다각도 색 측정. https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539 | 색상 판정 프로필 분리 |
| ASTM International, D523(공개 범위) | 비금속 시편의 정반사 광택, 측정 기하 20°,60°,85°. https://store.astm.org/standards/d523 | clear 최종 광택 채널 |
| ILAC, G8:09/2019 | ISO/IEC 17025:2017 적합성 진술 시 판정 규칙에 관한 지침. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ | 검증 사전 판정 계약 |

EN 13966-2의 발행 전문 및 본 작업에 직접 적용 가능한 VDA/VDI/SAE/SEMI의 삼층 질량-두께-광학 통합 축약식 표준: **not found**. 표준은 측정·비교·품질의 계약을 제공하지만, 모델을 자동으로 타당화하는 것이 아니다.

### 2.2 시간별 계량 및 공간 분배 (구현 계약)

[확립: 정의·보존] 다음은 TE 측정 정의를 SI 단위로 바꾼 식이다. q(t)는 혼합액 분출 질량률 [kg/s], w_s(t)는 비휘발분 질량 분율 [kg/kg], l∈{P,B,C}, Δt는 시간 간격 [s]. 분사 ON 이외에는 q=0.

$$\Delta S_{\rm out,l}=\int_{t_k}^{t_k+\Delta t}q_l(t)w_{s,l}(t)dt,\quad
\Delta S_{\rm dep,l}=\int_{t_k}^{t_k+\Delta t}\eta_{l,\rm part}(t)q_l(t)w_{s,l}(t)dt,$$

$$\Delta S_{\rm miss,l}=\Delta S_{\rm out,l}-\Delta S_{\rm dep,l},\qquad
TE_l=100{\sum_k\Delta S_{\rm dep,l}\over\sum_k\Delta S_{\rm out,l}}\ [\%].$$

근거: https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/ ; https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

TE 분모가 0이면 not applicable. S_miss는 목표부품에 남지 않은 고형분이며 VOC나 배출량 자체가 아니다. 차체 전체 TE는 층별 분출 고형분으로 가중한 값이다. [제안] 지그·부스·다른 부품·회수·필터 분기와 재사용은 별도 계정에 둔다.

[제안] 실제 로봇 경로를 처리할 때는 기존 보고서의 커널을 반복 설명하지 않고 교정된 비음수 배분 행렬 f_j(u,path)로 구현한다. A_j [m²]는 표면 패치 면적, u는 유량·거리·각도·분사기 설정·도료 ID. 평판 TE를 η_ref라고 하면 f_j≥0, Σ_j f_j≤1로 제한한다.

$$\Delta S_{j,l}=\int q_l w_{s,l}\eta_{\rm ref,l} f_{j,l}\,dt,\qquad
\Delta h_{d,j,l}={\Delta S_{j,l}\over \rho_{d,l} A_j}.$$

여기서 ρ_d [kg/m³]는 경화막 밀도. 생산 부품 TE를 직접 쓸 경우 Σf_j=1인 조건부 분포로 정규화하여 기하학적 손실을 중복 차감하지 않는다. 근거는 평판 성능과 현장 성능 구별 및 생산 계측이다. https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/ ; https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

직선 평행 패스의 내부 영역, 일정 속도 v [m/s], 피치 p [m], 정상 분출 Q [m³/s], 비행 중 조성 변화 무시, 동일한 액체/고형분 포착 비율 η로 가정하면:

$$\bar h_{w,0}={\eta Q\over vp},\qquad \bar h_d=\phi_s\bar h_{w,0}.$$

이는 면적률 vp [m²/s]와 부착 체적률 ηQ [m³/s]의 비에서 유도한 스케일 모델이다. 도료가 휘발분을 비행 중 잃는 경우에는 도착 직후 WFT에 동일한 η_s와 φ_s를 적용하지 않는다. 부피 고형분과 습·건 두께 관계의 현장 시험 제한: https://store.astm.org/standards/d4414

겹침은 O=1−p/W, W는 사전에 정의한 실측 유효 팬 폭 [m], O 무차원. Graco의 벽면 airless 분사 지침은 약 50% 겹침을 제안하지만 보수용/벨 전용 수치는 아니다. 고정된 유량 및 속도에서 p를 절반으로 줄이면 내부 면적당 평균 공급량이 두 배가 되는 것은 식의 결과이지 광학 은폐율이나 TE가 두 배가 된다는 뜻이 아니다. 경로 시작·끝 및 에지에서는 실제 배분 행렬로 계산한다. https://www.graco.com/us/en/homeowner/support/magnum-content/spray-techniques.html

[제안] 상위 공장 시뮬레이터의 tick이 패스보다 길어도 분사 이벤트마다 트리거 변곡점을 분할하고 실제 적산량으로 상태를 갱신한다. 분사 정지 시 q/v 계산에 의존하지 않는다. 공정의 물리 시간, 배분 행렬 revision, 재료 배치, 이전 층 잔류 상태를 스냅샷에 포함한다.

### 2.3 현장에서 쓰기 쉬운 습막–건막–휘발분 상태

[확립/조건부] ASTM D4414의 공개 범위에 따르면 습막 대비 건조막의 비는 사용 시점의 휘발 성분(희석 포함)에 관련되나 일부 무광 코팅에서는 단순 환산이 맞지 않는다. 콤 계측은 비휘발분 측정의 대체가 아니다. https://store.astm.org/standards/d4414

[제안] 공급 직후 조성이 변하지 않는 조건의 환산은 다음과 같다.

$$\phi_s={w_s\rho_l\over\rho_d},\qquad
h_d=\phi_s h_{w,0},\qquad
V_{\rm purchase,ideal}={A h_d\over\phi_s\eta_v}.$$

여기서 η_v는 체적 기준 고형분 전사효율(질량 TE와 동일하다고 둘 때는 밀도·경화 기준 일치 필요), A [m²], h [m], V_purchase [m³]는 분출에 필요한 혼합액 체적이며 purge 등은 제외한다. 실제 발주량 계산에는 손실과 재고를 별도 더한다. φ_s가 이미 희석액 기준인지 확인한다.

실제 플래시·오븐 단계에서 고형분 S와 잔류 휘발분 V [kg]를 분리한다. 층별 다음 업데이트는 Ford의 중량 계측을 모사한 제안이다.

$$S_{k+1}=S_k+\Delta S_{\rm dep,k},\quad
V_{k+1}=r_{l,z}(u)(V_k+\Delta V_{\rm arrive,k}),\quad
\Delta V_{\rm evap,k}=(1-r_{l,z})(V_k+\Delta V_{\rm arrive,k}).$$

r∈[0,1]은 z 단계의 잔류율, 시간 구간 전체에 도착 성분이 포함되는 편의식이다. 분사와 건조가 동시 발생하면 이벤트를 더 세분화하거나 연속 유입 적분으로 바꾼다. 시간 이력이 확보되면 r=e^{-k_eΔt}의 1차 유효계수 k_e [s⁻¹]를 별도 검증할 수 있다. Ford 공개 자료에는 실제 초 단위 시간 이력이 없어 k_e 범위는 **not found**. 물과 유기용제의 분리를 위한 성분별 계수가 없다면 전체 휘발분 모듈로만 보고한다.

실측 시편에서 m0=도포 전, m1=부스 출구, m2=오븐 직전, m3=지정 bake 후라면

$$S=m_3-m_0,\quad V_{\rm exit}=m_1-m_3,\quad V_{\rm preoven}=m_2-m_3,\quad r_{\rm transit}={m_2-m_3\over m_1-m_3}.$$

동일한 기판 blank 보정 및 건조 후 잔류 고형분 기준이 필요하다. 수계 도료에서 이 질량차 전체를 유기 VOC로 해석하지 않는다. Ford의 해당 시험은 용제형 기준의 CE 계측 목적이며, 기재된 VOC 분율을 사용한다. https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://store.astm.org/d5087-02.html

혼합체적 가법과 검증된 유효 밀도 ρ_v를 가정할 때 $h_w=(S/\rho_d+V/\rho_v)/A$ [m]. 밀도/성분 및 수축 관계가 확인되지 않으면 WFT에 숫자를 내지 않고 질량 상태만 보고한다. 하층이 함께 흐르거나 녹는 경우 독립층 상태의 적용을 중단한다.

### 2.4 광학 품질: 작업자가 실제로 보는 상태와 계측량

[실무] BASF Glasurit 100 Line 기술자료(11/2022), p.2는 full coat와 finish coat를 wet-on-wet으로 적용하고 최종 finish 이후 표면이 완전히 무광 상태가 될 때까지 플래시한다. 이는 경화 DFT 이외에 다음 공정으로 진행할 수 있는 표면 상태가 중요한 실무 사례이다. https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/100_Line_EN.pdf

Axalta Cromax Pro Waterborne Basecoat 제품 카드(연도 미표기)는 중간 코트에서 75% opacity를 목표로 하고 즉시 더 먼 거리에서 가벼운 코트를 적용한 뒤 clear 전에 표면이 flat할 때까지 플래시하도록 설명한다. 이 75%가 표준 시험 대비비인지 작업자의 시각적 지시인지 상세 계측 정의는 **not found**. 따라서 0.75를 엔진의 보편 CR 목표로 사용하지 않는다. https://products.axaltacs.com/dcat/us/en/dr/product/CromaxProBasecoat.html

[확립/측정 정의] BYK-Gardner (2018), QC Solutions for Coatings, p.21 Opacity 측정 설명은 동일 도막을 흑백 기판 위에 형성하여 측정한 반사율 Y의 비를 사용한다.

$$CR_l(h)={Y_{\rm black,l}(h)\over Y_{\rm white,l}(h)},\qquad Opacity_l=100 CR_l.$$

Y는 동일 조명/측정 기하의 상대 삼자극 Y (0–1 또는 0–100, 양쪽 통일), 분모가 양수일 때 사용. BYK의 해당 예는 건축 도료용으로 24시간 이상 건조와 양쪽 각 세 측정의 평균을 설명한다. 이 시간을 자동차 wet-on-wet에 이전하지 않는다. https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Coatings-2018-EN.pdf

[제안] 이 시각에서는 K–M 계수의 추정을 필수화하지 않고 현장 승인 도료마다 h_i [µm], 흑/백 또는 승인 하층의 Y_i, 실제 색좌표를 얻어서 보간한 CR_l(h,substrate,recipe). 데이터 범위 안에서만 평가한다. 여러 층의 CR을 곱하거나 더하지 않는다. 광학 피복률과 기하학적 피복률을 구분한다.

$$C_{l,\rm opt}={\sum_j A_j \mathbf{1}[CR_{l,j}\ge CR_{l,\min}]\over\sum_j A_j},\qquad
C_{l,\rm thick}={\sum_j A_j \mathbf{1}[h_{l,\min}\le h_{d,j,l}\le h_{l,\max}]\over\sum_j A_j}.$$

위 두 C는 [0,1] 면적 분율이고 개별 위치의 CR과 다른 양이다. 하층 색상과 조성, 전체 제품 승인 기준은 독립 자료로 보존한다. CR_min, 도막 하한·상한은 OEM/도료 승인 사양에서 얻어야 하며 실제 프로젝트 사양 **not found**.

| 층 | 주요 현장 목적 | 권고 관측량 | 제한과 근거 |
|---|---|---|---|
| P | 지정 기판 균일화, 다음 코트의 하층 | 두께, 승인 하층 위 색/대비, 전후 상태 | primer filler의 용도 및 지정 두께가 제품별 다름 https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GGF/285-270_Variant_wow_metal.pdf |
| B 단색 | 지정 바탕의 은폐와 색 | CR(h), 색좌표, 색차·균일성 | https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Coatings-2018-EN.pdf |
| B metallic/pearl | 관측각별 외관 | 각도 α별 L*,a*,b* 및 승인 기준 | ASTM E2194/E2539의 소재 범위 구별. 각도 색이 같아도 표면 조직·광택·안료 방향 차이 가능 https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539 |
| C | 색상층 보호와 외관 | DFT, gloss(측정 각도와 GU), 필요 시 DOI/haze, 아래층 색 영향 | CR을 1로 만들 목표가 아님. 광택 측정과 표면 외관은 별개 https://store.astm.org/standards/d523 |

[제안] 고정 관측 조건에서 단순 CIELAB 색차를 쓰면 $\Delta E_{ab}^*=\sqrt{(\Delta L^*)^2+(\Delta a^*)^2+(\Delta b^*)^2}$ (무차원 색차 지표)이며, 각 측정 각도별 승인 표본을 비교한다. 이는 색차 정의이며 특정 OEM의 판정 방식이 아님. metallic/pearl의 단일 계수 K, S나 clear의 투과·광택을 두께만으로 예측하는 범용 계수: **not found**. BYK 다각도 제품 및 ASTM 표준은 각도 의존 외관을 관측하는 근거이며 위의 두께-색차 관계를 인증하지 않는다. https://www.byk-instruments.com/product/bykmac-i-color/01t5I0000023DAOQA2 ; https://store.astm.org/e2194-14r25.html

### 2.5 유틸리티와 물리량의 연결 — 과분사, 공기, 열

[제안] 목표 건막 질량 S* [kg]가 고정되어 있고 η_s>0이면 필요한 분출 고형분 S_out=S*/η_s, 부착되지 않은 고형분 S_miss=S*(1/η_s−1). 같은 면적·목표 건막 조건에서 도료 절감 효과를 계산하는 회계식이다. 그러나 설정 변경에 따라 품질 및 실제 η가 바뀌는 효과는 현장 데이터로 확인해야 한다. https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/ ; https://store.astm.org/d5009-02r23.html

공기 적산 $V_{\rm air,N}=\int Q_{\rm air,N}(t)dt$ [Nm³], 전력 적산 $E=\int P_{\rm el}(t)dt/3600$ [kWh, P_el kW 및 t 초]. 실제 소비량 계량 또는 확인된 공장 압축공기 원단위를 통해 부품별 비용에 배분한다. 공기압만으로 kWh를 결정하지 않는다. Dürr 사양은 성형 공기 유량의 가용 범위를 제공하지만 공장 압축기·오븐 효율의 보정값은 아니다. https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf

[확립/규제] EU 2020/2009 BAT 24 Table 7의 승용차 총 VOC BAT-AEL은 신설 8–15, 기존 8–30 g VOC/m²(연간 평균, 규제의 표면적 정의)이다. 일반 금속 표면 도장 Table 9는 연간 평균 kg VOC/kg 고형분 투입량을 사용한다. 이 지표에는 지정된 여러 공정과 세척 등이 포함되므로 단일 도장 tick의 손실에 직접 대입하지 않는다. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32020D2009

## 3. (c) 공개 수치와 적용 범위

### 3.1 분사기 종류 및 시험방법에 따른 TE 차이

[조건부/벤더] Graco, Wood Finishing Solutions, 문서 344795EN-C, Spray Technologies 표의 수치. 제품군 목재용 비교자료이며 원시 반복 측정치, 도료 종류·시험편 치수·불확도: **not found**.

| 분사기 | ASTM D5009 TE % | EN 13966 TE % | 유량 조건으로 함께 표시된 최대 분사량 |
|---|---:|---:|---|
| Air spray | 17–25 | 60–70 | 20 oz/min |
| Compliant | 25–32 | 70–78 | 15 oz/min |
| HVLP | 25–32 | 70–78 | 10 oz/min |
| Air-assisted | 30–40 | 75–85 | 35 oz/min |
| Airless | 27–35 | 70–80 | >40 oz/min |

출처: https://www.graco.com/content/dam/graco/ipd/literature/flyers/344795/344795EN-C.pdf . oz의 부피/질량 해석은 이 표만으로 확정하지 않아 유량 SI 변환에 사용하지 않는다.

Graco의 실무 해설은 두 시험의 목표물 차이로 설명하며 웹 본문에는 EN 번호가 13699-1로 적혀 있다. 공식 표준 및 자사 카탈로그와 대조하여 본 보고서는 13966-1을 채택한다. https://www.graco.com/us/en/in-plant-manufacturing/solutions/articles/tips-for-improving-transfer-efficiency.html ; https://knowledge.bsigroup.com/products/determination-of-the-transfer-efficiency-of-atomising-and-spraying-equipment-for-liquid-coating-materials-flat-panels

[실무/규제] South Coast AQMD의 승인 안내는 개별 규칙에 따라 전사효율 65% 달성 또는 HVLP 등가·상회 증명을 요구할 수 있으며 사전 시험계획 승인과 서면 승인 절차를 안내한다. 이 수치는 지역 규제 맥락의 기준으로 모든 운전에서 보장되는 TE가 아니다. https://www.aqmd.gov/home/permits/spray-equipment-transfer-efficiency

### 3.2 자동 벨의 현실적 운전 입력 범위

Dürr Systems, EcoBell3 Technical Data (©2021), p.2. [벤더 사양/조건부] 표의 도료 및 응용 분류를 유지한다.

| 적용 | 도료 체적 유량 mL/min | 속도 m/s | 회전수 rpm | 전압 |
|---|---:|---:|---:|---|
| Metallic basecoat 2차 적용 | 50–300 | 0.3–0.7 | 30,000–70,000 | HV 사용/미사용 |
| 범퍼 | 50–600 | 0.4–0.8 | 8,000–60,000 | HV 사용/미사용 |
| 외판 clearcoat | 450–700 | 0.3–0.8 | 30,000–60,000 | 70–85 kV |

같은 사양표에는 하전 시 이격 150–300 mm, 비하전 시 <200 mm, 성형공기 각 50–600 NL/min, 두 경로 합 최대 1000 NL/min, 최대 회전범위 8,000–70,000 rpm, DIN EN 13966-1 기준 95% 초과 TE 달성 가능성이 제시되어 있다. 벨 디스크·성형공기 링 및 부품/도료 조건에 종속되고 계약 보증이 아니다. 실제 차체 TE로 그대로 쓰지 않는다. https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf

[제안] 95% 이상은 vendor_flat_plate의 가능 성능으로 보관하고, 생산부품 기본값은 해당 부품으로 측정된 자료가 있을 때만 채택. primer에 대한 이 벨의 별도 권장 q,v,η 및 도료별 팬 분포 원시값 **not found**. 표의 단일변수 범위를 직교 조합해서 전 구간이 가능한 레시피라고 판정하지 않는다.

### 3.3 보수 도료 제품별 레시피: OEM과 분리

BASF Coatings GmbH Glasurit 기술자료, [실무/조건부]. 제품별 'Film thickness' 명시값이며 시험편·실측 표준편차가 아니라 목표 적용 정보이다. 상호 호환성 전체를 독립 시험한 것은 아니다.

| 제품/원문 페이지 | 혼합·점도·가용시간 | 적용 순서 | 표시 두께와 플래시 |
|---|---|---|---|
| 285-270 grey variant Wet-on-Wet Filler for metal, p.1 | 4:1:1 체적비, DIN4 15–20 s(20°C), pot life 90 min | ½ 코트는 퍼티 영역, 1 코트 전체 영역. compliant 2 bar 또는 HVLP 2–3 bar(노즐 0.7 bar) | 30–40 µm; 20°C 25–30 min |
| 100 Line Basecoat, p.1–2, 11/2022 | 수희석; 고온·저습·큰 표면에서 지정 혼합재 변경 가능 | full + finish, wet-on-wet, compliant 입구 2 bar | 10–15 µm; finish 이후 완전 무광 표면까지 |
| 923-625 HS clearcoat universal, p.1 | 3:1:1 체적비, DIN4 18–21 s(20°C), pot life 2 h | ½+1 무중간 플래시 방식 또는 2 코트 사이 약 3 min 플래시 대안 | 40–60 µm |

제품별 원문: https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GGF/285-270_Variant_wow_metal.pdf ; https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/100_Line_EN.pdf ; https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GK/923-625_print.pdf

비교: Axalta Cromax Pro 제품 카드에는 중간 코트 거리 8–10 inch(203–254 mm), light coat 12–15 inch(305–381 mm), DFT 0.4–1.5 mil(10.16–38.10 µm)을 명시한다. 많은 색에서 1.5코트이지만 모든 색에 동일하지 않다. https://products.axaltacs.com/dcat/us/en/dr/product/CromaxProBasecoat.html

[제안] half coat의 의미가 면적 제한인지, 유량·속도 변경인지, finish coat인지 구분하여 레시피 ID에 넣는다. half라는 명칭만으로 유량을 0.5배 할당하지 않는다. TDS의 포트라이프, 입구와 노즐 압력, 플래시 시간/상태를 지원범위 체크에 사용한다. 위 세 제품의 실제 as-applied w_s, φ_s, η_s, 광학 계수, 도장별 WFT 원시 계측 지도는 **not found**. TDS상 VOC g/L을 1−w_s로 바로 환산하지 않는다.

### 3.4 실제 생산공장 Ford MAP의 계수

[실무/현장 실측] JLB Industries LLC(2021), Ford MAP 규제 제출 PDF, Tables 1,3–6, pp.1,7–10. 실제 세 층 통합 TE:

| 조건 | 차체·색 | 통합 고형분 TE % |
|---|---|---:|
| Enamel 2, 5-door | Cactus Gray | 73.9 |
| Enamel 1, 5-door | Cactus Gray | 71.6 |
| Enamel 2, 3-door | Velocity Blue | 76.2 |
| Enamel 1, 3-door | Carbonized Gray | 72.6 |

출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf . 차체와 도료·부스 조건이 함께 바뀌므로 차이의 인과 효과(예: 색상만의 효과)를 추정할 수 없다.

Tables 11–13,18–20의 Material Properties로부터 추출한 CE 시편에 대응하는 재료 물성 및 평균 막두께(TE 차체용 Table 3–6 물성과는 시료를 구별). lb/US gal 밀도는 약 119.826 kg/m³를 곱해 SI화, 1 mil=25.4 µm.

| 시험 | 층 | ρ_l lb/gal | w_s | φ_s | 보고 평균 film build mil (µm, 환산) | ρ_d lb/gal |
|---|---|---:|---:|---:|---:|---:|
| E2, Tables 11–13 | P | 9.60 | 0.5545 | 0.4950 | 0.71 (18.03) | 10.76 |
| E2 | B | 8.22 | 0.5057 | 0.4460 | 0.75 (19.05) | 9.32 |
| E2 | C | 8.31 | 0.5341 | 0.4900 | 2.05 (52.07) | 9.05 |
| E1, Tables 18–20 | P | 9.61 | 0.5553 | 0.4950 | 0.65 (16.51) | 10.79 |
| E1 | B | 8.31 | 0.5043 | 0.4460 | 0.83 (21.08) | 9.39 |
| E1 interior | C | 8.30 | 0.5332 | 0.4900 | 0.67 (17.02) | 9.04 |
| E1 exterior | C | 8.30 | 0.5332 | 0.4900 | 2.18 (55.37) | 9.04 |

출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf . ρ_d는 원표에서 ρ_l w_s/φ_s로 계산한 값이다. 독립적으로 측정한 건조막 밀도와 혼동하지 않는다. 평균막은 위치별 raw map이 아니다. 내부·외부 clear 막두께가 크게 다르다는 사실은 전체 차체 단일 두께값을 품질 판단에 쓰기 어렵다는 구체적 근거다.

## 4. (c) 적용이 끝나는 곳과 실무–이론의 차이

| 실패 또는 전이 위험 | 현장 근거 | 엔진 동작 제안 |
|---|---|---|
| 실험실 높은 TE를 생산부품에 그대로 대입 | EN 13966-1 적용 범위 및 ASTM D5009 제한 https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/ ; https://store.astm.org/d5009-02r23.html | test_method+geometry+material+path로 계수 키 고정. 미확인 전이는 unvalidated |
| 분사기·도료·거리·속도 범위가 달라짐 | EcoBell3 표는 적용별 서로 다른 영역 https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf | 범위 밖 자동 외삽 금지. 확인용 단일패스 시험 |
| 실제 고형분 변동, 희석 및 포트라이프 | Glasurit 제품별 혼합 및 사용시간 https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GGF/285-270_Variant_wow_metal.pdf | mixed-batch ID 및 w_s 변경; 미계측시 정량 품질 판정 중지 |
| 지나친 단순 습→건 환산 | ASTM D4414는 비휘발분 확인에 콤을 쓰지 말도록 명시 https://store.astm.org/standards/d4414 | 휘발분/수축 상태 검증. 측정 시각 포함 |
| 층간 혼합, 처짐·흐름·주름, 재용해 | EU BAT 24의 서로 다른 공정 형태 및 TDS의 공정 제한 https://eur-lex.europa.eu/eli/dec_impl/2020/2009 ; https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/100_Line_EN.pdf | 독립층 선형 모델의 범위 밖. 실제 발생 임계 두께·점도·기울기의 보편 계수 not found |
| 기판 뒤편, 코너 및 내·외부 두께 차 | Ford E1 clear 내외 평균 0.67/2.18 mil https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf | interior/exterior, recess/edge 별 데이터; 평균만으로 품질 합격 금지 |
| 동일 두께라도 metallic 색·외관 불일치 | ASTM E2194(2025), E2539(2025) https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539 | 광학 하위 모델 분리; clear와 단색 은폐 지표 구분 |
| 현장 측정값이 실제 개별층과 다름 | DeFelsko의 자동차 플라스틱 사례는 하층 합성 응답 https://www.defelsko.com/resources/ultrasonic-paint-thickness-measurement-on-plastic-substrates | 센서별 관측 연산자 및 층 분해 가능 여부를 기록 |

학술적 커널 또는 유동장 계산은 분사 플럭스의 분포를 설명할 수 있지만, [제안] 실무에서는 공정별 보정된 도료·기판·부스·로봇 프로파일을 먼저 확보하는 것이 모델 선정의 기준이다. 실험실에서 얻은 영향의 방향과 생산 라인에서의 크기가 다를 수 있다는 ASTM D5009의 명시적 제한을 구현 계약으로 삼는다. https://store.astm.org/d5009-02r23.html

## 5. (d) 공개 원자료와 계측 불확도: 확보된 것과 부족한 것

### D1. Ford MAP: 실제 생산용 시험의 차체·패널 질량 자료 (가장 우선)

JLB Industries, LLC(2021), Ford MAP, Michigan Department of Environment, Great Lakes, and Energy 공개 compliance environmental testing report. 2021년 9월 및 11월 시험, 보고서 November 2021, 수신 표시 2021-12-21. 출처 https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

위치: §3 pp.3–5, Diagram 1 p.5, §4 pp.5–6, 차체 Tables 3–6 pp.7–10, 패널 Tables 7–20 pp.11–24. PDF 추출의 페이지 표시는 보고서 인쇄 페이지 기준이다.

- 차체에는 생산 실러 및 전착 상태가 존재하며 무도장 대조 차체를 운영했다. 분사기별 체적 유량계 검증, 도료 시료 밀도 및 질량 고형분 시험, 차체 전후 중량, 대표차체 휴대용 Elcometer 계측을 시행.
- 패널은 자석으로 차체에 부착하고 생산 분사 프로그램으로 처리하였다. 도장 전, 부스 출구, 오븐 전, 소성 후를 구분한 개별 패널 표가 존재한다.
- 차체 저울 VWS는 문서상 0.05 lb보다 좋은 정확도(약 22.7 g), Class F 교정추로 교정·선형성 확인. 패널 저울은 0.001 g 계량 능력, 300 g 교정추, 50/10/1 g 확인추, blank를 각 계량 시점에 검사한다. 0.001 g은 계량 능력이지 95% 확장불확도라고 단정하지 않는다.

원문 위치 확인용으로 Enamel 2 패널 P1/B1/C1의 질량 일부를 SI g 단위로 옮겼다. B는 표의 P0/P1/P4/P5를 대응시켰다. 표의 숫자 자체는 원문 사실 자료이며 모델 예측이 아니다.

| 층/ID | 도포 전 g | 부스 출구 g | 오븐 전 g | 소성 후 g | 원문 |
|---|---:|---:|---:|---:|---|
| P1 | 187.948 | 189.208 | 189.142 | 189.000 | Tables 7,11 pp.11,15 |
| B1 | 188.119 | 189.228 | 189.104 | 188.952 | Tables 8,12 pp.12,16 |
| C1 | 187.181 | 190.069 | 189.907 | 189.229 | Tables 10,13 pp.14,17 |

출처: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf . B의 중간 이동/clear zone carryover 계량은 Table 9 p.13 참조. 세 시편은 개별 층 시험용이지 하나의 동일 다층 패널을 순차 계량한 세 기록은 아니다.

2.3 식으로 재계산한 예(반올림):

| 층 | S g | V_exit g | V_preoven g | r_transit |
|---|---:|---:|---:|---:|
| P1 | 1.052 | 0.208 | 0.142 | 0.683 |
| B1 | 0.833 | 0.276 | 0.152 | 0.551 |
| C1 | 2.048 | 0.840 | 0.678 | 0.807 |

이 r은 각 시편에서 해당 구간에 남은 휘발분 비이며 k_e나 공장 전반의 층별 상수는 아니다. 미공개 체류 초 단위와 환경 계측 없이 k_e로 변환하지 않는다. CE(휘발분 포집 효율)와 TE(고형분 부착률)를 구분한다.

**자료 결손:** 공개본의 §4는 §7 유량 검증자료를 언급하지만 검색에서 확보한 PDF의 텍스트는 p.24/Table 20에서 끝난다. 초 단위 유량·경로 이력, 계측기 Elcometer 세부 모델과 위치별 막지도, 밀도/고형분/유량의 전체 불확도 예산, 시편 면적 및 개별 시편에 대응된 두께 지도, 각 층 차체 TE는 **not found**. 따라서 D1은 실제 질량수지 및 단계별 잔류량의 독립 부분검증에는 유용하나 삼층의 공간 예측 전체 검증은 불가하다.

### D2. Volkswagen Navarra: 실제 다층 지도 계측 시스템

Procon Systems, 2020-11-20, Installation of a Robotized Cell for the Measurement of Paint Thicknesses in the VW-Navarra Factory (설치업체 공개 사례): 일곱 번째 축을 갖춘 로봇의 200개 설정 가능한 차체 지점, 모델/색상별 측정 요청 및 추세 기록, self-calibration. https://www.proconsystems.net/en/installation-of-robotized-cell-for-the-measurement-of-paint-thicknesses-in-the-vw-navarra-factory-n-56-en

Fraunhofer ITWM, 2026, Terahertz in Automotive Production: Precise Paint Thickness Measurement With Das-Nano (기관 사례)는 2019년 설치, 2020년 7월부터 운영을 기술한다. 원문이 보고한 5% 도료 사용량 감소, 3% 재작업 감소, 15% 공정비 절감은 해당 협업의 실적 주장이다. 독립 대조군의 전체 원가·표본 및 지표 분모는 **not found**. 시뮬레이터의 기본 경제계수로 사용하지 않는다. https://www.itwm.fraunhofer.de/en/departments/processes-materials/latest-news/success-story-automotive-production-terahertz.html

das-Nano, SURCAR Europe 2025 공개 발표 요약은 다층 THz 측정과 현미경의 차이가 ±1 µm 이내, 50회 측정의 SD가 0.5 µm 미만이었다고 보고한다. 이는 업체가 공개한 비교 성능으로 특정 공정의 불확도 전부와 동일하지 않다. https://das-nano.com/volkswagen-group-and-das-nano-redefining-coating-thickness-control-at-surcar-europe-2025/

**원시자료 위치:** 설치사 공개 페이지와 SURCAR 발표 요약. 실제 200개 좌표의 P/B/C 값, 측정 시간 및 도료 공급 이력, 개별 차체와 현미경 쌍의 표, 독립 U: **not found**. 이 자료는 어떤 입력/출력 계약을 현장에서 요구할 수 있는지 보여 주지만 공개 benchmark CSV는 아니다.

### D3. 현장용 센서 사양과 실제 층 분해의 함정

DeFelsko, PosiTector 200 B3 제품 사양(연도 미표기), 비금속 기판·폴리머 막, 13–1000 µm, 개별층 최소 13 µm(재료 의존), accuracy ±(2 µm + 판독값의 3%). https://www.defelsko.com/positector-200

같은 회사의 Ultrasonic Paint Thickness Measurement on Plastic Substrates, Fig.5에서는 실제 자동차 플라스틱의 네 층 중 접착 촉진층·프라이머·베이스의 합 43 µm와 clear 43 µm, 전체 86 µm를 관측한다. 즉 '개별층 측정 가능' 장비여도 실제로는 여러 하층을 합쳐 출력할 수 있다. https://www.defelsko.com/resources/ultrasonic-paint-thickness-measurement-on-plastic-substrates

[제안] 센서별 관측 연산자 y=Hh+ε로 저장한다. h=[h_P,h_B,h_C]^T이며 예를 들어 총합 센서는 H=[1,1,1], 하층 합/clear 분리 센서는 H=[[1,1,0],[0,0,1]]이다. 추가 하층이 있으면 상태 벡터에 포함한다. 계측 한계 밖의 층을 0으로 저장하지 않는다. 정확도 사양에 의하면 43 µm에 대한 명시 한계는 ±3.29 µm(계산), 이를 그대로 통계적 U로 부르지 않는다.

[조건부] coatmaster 3D 제품 데이터는 금속 기판에서 건조 전 wet coating 20–300 µm, 건조 후 30–1000 µm, typical 200 ms, 최대 640×512 측정점, <5% 상대 SD를 제시한다. 단 상대 SD의 주석은 60 µm 미경화 분체도료 및 알루미늄·5 cm 거리의 조건이며 액상 삼층에 이전할 수 없다. https://coatmaster.com/en/coatmaster/produkte/coatmaster-3d/

coatmaster 3D User Manual (©2020, 표지 May 2020 v1.0), §§5.4.2–5.4.3 pp.30–31, §5.8 pp.47–48은 wet 시점의 solvent/solids 비가 변화하므로 동일 상태에서 reference 측정해야 한다고 설명한다. 미리 정한 최소·최대 두께의 여러 참조 부품, 위치 표시, 경화 후 현미경 등 기준법, 별도 wet/cured application 설정 및 데이터 export를 안내한다. https://coatmaster.com/wp-content/uploads/2022/04/coatmaster_3D_Operator_Manual_V1.1_en_.pdf

[제안] 이러한 계측기의 제품 페이지에 제시된 지도 픽셀 수를 실측된 유효 독립 표본수로 간주하지 않는다. 좌표, 센서 footprint, 공간 상관, 결측, 교정 시점, 해당 층 관측 가능 여부를 함께 보존한다.

### D4. 산업 계측 벤더의 비교 그래프: 금속 표면 zinc flake 사례 (습막 상태 검증의 유사자료)

Andor Bariska & Tobias Kleyer (2020), “Non-Contact Coating Thickness Measurement Ensures Protection Against Corrosion,” IST International Surface Technology, 1|20, pp.58–59의 Figs.4–6. 출처 https://coatmaster.com/wp-content/uploads/2022/04/Non-Contact_Coating_Thickness_Measurement_Ensures_Protection_Against_Corrosion.pdf

Fig.4는 zinc flake base와 top coat의 광학 단면, Fig.5는 건조 및 미경화 단계의 비접촉 센서와 현미경 기준 두께의 쌍을 비교한다. 그림에서 R²=0.998, 현미경 표준오차 <1.5 µm, Flex 표준오차 <0.3 µm가 보고된다. 이 값들은 그림에 표시된 해당 계측 실험의 지표이며 삼층 자동차 막의 물리 예측 RMSE가 아니다. Fig.6의 플래시 시간 사례에서는 도포 후 45초 시점에 교정한 기기를 0 또는 90초에 사용하면 증발 때문에 최대 약 10% 차이가 날 수 있음을 설명한다. Fig.5는 페이지 이미지로 확인했으며 Fig.6 페이지 이미지 확인은 캐시 오류, 설명 텍스트에 의존했다.

**한계:** 공개 그래프와 단면은 존재하나 원시 수치 CSV, 실제 액상 프라이머·색상·클리어의 동일 ID 지도는 **not found**. zinc flake 보호 코팅과 자동차 외관용 clear를 같은 소재로 간주하지 않는다. 그래프는 '센서 출력이 측정 시간 및 교정 상태에 의존한다'는 독립 실무 근거로만 채택한다.

### 5.1 원시자료 사용 가능성 종합

| 필요한 증거 | 이번에 추가 확보 | 판정 |
|---|---|---|
| 3-Wet 실제 생산 차체의 도료 투입량과 질량 증가 | D1 Tables 3–6, 네 조건 | 통합 TE 보정 및 부분 검증 가능 |
| 각 도료의 도포 전/부스 출구/오븐 전/소성 후 패널 질량 | D1 Tables 7–20 | 개별층 단계별 질량·잔류분 검증 가능 |
| 개별층 물성 및 평균 두께 | D1 Tables 11–13,18–20 | 범위 및 평균 비교; 위치별 예측 검증 아님 |
| 현장의 실제 층별 지도 수집 | D2, 200 지점의 생산 사례; D3 계측 제품 | 원시 지도/시간 이력 not found |
| 계측 정확도·반복성 | D1 저울 사양, D2 벤더 발표, D3 센서 사양, D4 계측 비교 | 개별 실험의 전체 확장불확도 not found |
| 동일 workpiece의 삼층별 공급, 패스, WFT, DFT, CR, 위치 및 U가 모두 연결된 완전한 공개 데이터 | not found | 통합 외부 검증 합격 선언 금지 |

## 6. (e) 실무형 held-out 검증 계약

### 6.1 이미 공개된 생산 자료의 재실행 계획 H-PROD

[제안] D1의 동일 5-door/Cactus Gray 안에서 E2의 Table 3을 보정용, E1의 Table 4를 검증용으로 분리한다. 목표는 공간 커널이나 광학이 아니라 분출 고형분에서 차체 건조 질량 증가를 예측하는 aggregate 모델의 부스 간 이전이다. 원문 공개 결과를 이번 작성자가 이미 읽었으므로 진정한 블라인드 독립 시험이라고 주장하지 않는다. 별도 실행자가 응답 열을 가리고 수행할 회귀시험이다.

| 항목 | 입력·출력 계약 |
|---|---|
| 보정 | E2 5-door, 통합 η_train=0.739. 세 층 개별 η 추정 금지 |
| holdout | E1 5-door, TE 3/4/7의 순차 P→B→C→공동 bake. 각 차체 실제 적산 체적과 Table 4 도료별 ρ_l,w_s 사용 |
| 보정군 물성과 별도인 검증 입력 | E1 평균 P 0.216 gal, 9.63 lb/gal, w_s 0.5580; B 0.601 gal, 9.00 lb/gal, w_s 0.5216; C 0.554 gal, 8.32 lb/gal, w_s 0.5421. 실제 초 단위 역사 not found |
| 출력 | 각 차체 전체 고형분 건조 질량 증가 lb 또는 g, TE % 및 비부착 고형분 g |
| 오차 | 예측−측정의 g; TE 차이는 %p; 차체 단위로 계산 |
| 금지 | 검증 차체의 도장 후 질량을 η 보정에 사용하거나 실측 DFT로 입력 계수를 역산한 뒤 DFT 검증이라고 선언하는 행위 |

원문: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf Tables 3,4. 표의 합계 반올림값 6.48 lb를 쓴 설명용 산술 예측은 $0.739\times6.48=4.78872$ lb; 공개 관측 평균은 4.64 lb. 따라서 약 +0.149 lb(+67.5 g) 차이다. 이것은 이미 알려진 자료의 계산 예시이며 사전 등록된 허용치가 없어 통과/실패가 정해지지 않았다. 비동일 부스에 상수 η를 옮겼을 때 나타나는 집계 오차의 규모를 보여 준다. 정확한 평가 때에는 각 차량별 입력과 반올림 전 데이터, blank 보정 기준을 확인한다.

### 6.2 쿠폰 단계별 잔류량 검증 H-FLASH

[제안] Ford D1의 Enamel 2 primer Tables 7,11의 P1–P3를 훈련, P4를 holdout으로 분리하여 단계 사이의 조건부 질량 예측을 검증한다. 추가적인 예측 누수를 피하기 위해 이 실험에서는 소성 후 질량 S를 검증 입력으로 주지 않고 도포 전과 부스 출구까지의 중량만 입력한다.

$$a={\sum_{i\in train}(m_{2,i}-m_{0,i})\over\sum_{i\in train}(m_{1,i}-m_{0,i})},\qquad \widehat m_{2,i}=m_{0,i}+a(m_{1,i}-m_{0,i}).$$

a는 부스 출구에서 오븐 전까지의 순 습도막 질량 유지 비이며 휘발분만의 잔류율 r과 다른 지표다. 출구 도포 질량 중 고형분이 포함되므로 소재/플래시 경로가 같을 때의 축약 측정 응답이다. train의 P1–P3 질량합을 쓰면 a=3.329/3.506≈0.9495. P4의 공개 입력 m0=187.187 g, m1=189.074 g을 대입하면 약 188.979 g. 공개 오븐 직전 측정 189.026 g과의 차이 약 −0.047 g이다. 데이터 및 시각 위치: https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf Tables 7,11, Diagram 1. 이 역시 이미 공개된 결과의 회귀 예시로 실제 사전 허용치 합격 선언 아님. 새 부품·도료·플래시 시간에 a를 이전하기 전에 추가 검증이 필요하다.

### 6.3 실제로 새로 실행할 삼층 held-out 실험 H-LAYER

[제안] 아래는 제조용 레시피 추천이 아니라 계측 연구의 설계다. 제품 TDS 및 생산 안전·품질 담당자가 승인한 범위만 사용한다. 진정한 held-out 검증은 아직 실행되지 않았으며 원시 결과 **not found**.

1. 실제 라인의 보정용 별도 패널/부품군에서 P/B/C별 q, w_s, φ_s, ρ_d 또는 밀도 측정 기준, TE 및 단일패스 프로파일을 동결. 단계별 잔류 휘발분을 중량법으로 계측. 광학은 별도 흑백 및 실제 승인 하층 위의 두께 단계별 시편에서 CR(h)와 색차/광택 보정.
2. 검증용 소재·부품 ID 및 로봇 프로그램을 별도로 보존. 동일 패널의 인접 격자점을 훈련과 시험에 무작위 분할하지 않고 새 부품 단위로 나눔. 한 레시피 범위 내에서 승인된 피치 또는 속도의 조합을 보정에 사용하지 않은 검증 조건으로 선택.
3. 입력 이력을 먼저 고정: 초기 기판/전착, 면적 패치/법선, P 첫/마지막 분사 시작·종료 초, B와 C의 각 패스 시작·종료 초, q(t)·분사 ON/OFF, 이동 좌표·속도·피치·이격·자세·공기·벨·전압, 배치별 혼합 및 온습도, 플래시·오븐 경로와 실제 시간 및 온도. 데이터가 없으면 해당 항목을 missing으로 명시; 제조사 명칭을 시간 대신 사용하지 않는다.
4. 층별로 도포 직후, 플래시 종료, 경화 후를 구분한 위치별 WFT/DFT, 질량(g), 흑백 대비/색차, clear GU를 응답으로 측정. 층간 젖은 상태를 손상시키는 경우 대응 witness 쿠폰 또는 적격 비접촉 계측을 사용한다. 동일 위치 ID를 사전 표기.
5. 독립 시험 담당자가 측정 응답을 보관하고, 모델·교정·단위·출력 필드·허용치·결측 정책의 revision을 고정한다. 이후 공개하여 평가하고 실패하면 기존 holdout으로 재보정하여 통과율을 재보고하지 않는다.

현장 구현 근거: Ford 생산 계측 https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; coatmaster의 위치 기준 측정 절차 https://coatmaster.com/wp-content/uploads/2022/04/coatmaster_3D_Operator_Manual_V1.1_en_.pdf ; 실제 차체 다층 200개 지점 https://www.proconsystems.net/en/installation-of-robotized-cell-for-the-measurement-of-paint-thicknesses-in-the-vw-navarra-factory-n-56-en . 구체적인 패스 시간 및 승인 조건은 프로젝트 데이터 필요: **not found**.

### 6.4 오차 단위, 계측 불확도, 허용치의 사전 선택

[제안] 제품 적합성 판정과 모델 검증 판정을 분리한다. ILAC G8:09/2019가 ISO/IEC 17025:2017 적합성 진술의 판정 규칙을 다루는 점을 참고하되 다음 공식을 표준이 직접 명령했다고 주장하지 않는다. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://ilac.org/publications-and-resources/ilac-guidance-series/

측정값 y_i, 동결 예측 ŷ_i, e_i=ŷ_i−y_i. N은 사전 정의 유효 위치 또는 부품 개수. 오차는 DFT/WFT µm, 질량 g, TE %p, CR 무차원 또는 %p, 색차 해당 단위, 광택 GU.

$$Bias={1\over N}\sum_i e_i,\quad MAE={1\over N}\sum_i|e_i|,\quad RMSE_A=\sqrt{{\sum_i A_i e_i^2\over \sum_i A_i}}.$$

A_i는 공간 지도에서 대표하는 표면적 [m²]. 격자별 면적이 일정하면 일반 RMSE로 환원. 총합 오차가 작아도 층별·내외부·가장자리 오차를 별도 판정. 분출 고형분 대비 부착/이탈 residual은 수치보존 검사이지 예측 오차 검증의 대체가 아니다.

저울 정확도 한계 b만 알 경우 최악의 독립적이지 않은 두 중량 차의 절대 한계는 2b라는 보수적 산술 경계를 사용할 수 있다. 예를 들어 Ford VWS의 보고 0.05 lb를 상한으로 두면 차체 전후 차에 0.10 lb(45.36 g), 추가 blank 차를 더하는 경우 0.20 lb(90.72 g)의 계량항 한계가 된다. 이 값들은 표준편차나 95% U가 아니며 실제 U에는 교정·환경·블랭크·반복성·유량·고형분 등을 포함한다. 패널의 0.001 g 계량 능력만으로 이 한계를 추론하지 않는다. https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf

일반 불확도 전파(독립을 가정할 수 없는 경우 포함):

$$u_c^2=J\Sigma J^\top,\quad U=k u_c,\qquad
u^2(h_l)=u^2(h_{\rm after})+u^2(h_{\rm before})-2\,{\rm Cov}(h_{\rm after},h_{\rm before}).$$

J는 관측 함수 감도 벡터, Σ는 입력 공분산, k는 커버리지 인자. DFT 장비의 정확도 사양, 실제 반복성, 좌표 정합, 단면 기준법, 층 분해 한계, 그림 디지털화 불확도를 별도 기록한다. 근거: NIST TN1297 (Taylor & Kuyatt, 1994) §§5–6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

허용치를 정하는 순서:

- 실제 승인 TDS/OEM 품질 상하한에서 모델이 의사결정에 써도 되는 최대 오류 T_model을 독립적으로 할당. 예컨대 제품의 두께 허용 반폭이 10 µm이고 담당자가 모델에 그 절반을 허용한다면 T_model=5 µm. 이 값은 설명을 위한 설계 예시이며 어떤 OEM의 표준값도 아님.
- 도료 원가에 필요한 질량 오차 한도(g/part), 부착 효율 허용 오차(%p), 표면 품질 면적 오차(면적 분율)를 각각 정한다. 허용치의 단위·집계 대상·판정 목적을 동결한다.
- 검증 측정과 모델 입력 불확도를 오차의 동일 단위로 결합한 U_e를 확보하고, 예시 가드밴드 $|e|+U_e\le T_{\rm model}$이면 합격, $|e|-U_e>T_{\rm model}$이면 불합격, 나머지는 불확정. 공간 RMSE와 bias도 사전 한도를 별도 설정한다. 계측 능력이 부족하면 합격 범위를 사후 확대하지 않는다.
- 실제 현장 T_model, 검증용 전체 불확도, 진정한 held-out 결과: **not found**. H-PROD 및 H-FLASH의 사후 예시는 이 판단을 대신하지 않는다.

## 7. 라이브러리 구현과 증거 승격 기준

[제안] 다음의 저장 구조를 채택한다. 모델의 상태와 도료 TDS/공장 측정의 상태를 혼동하지 않는다.

| 저장 항목 | 필수 필드 |
|---|---|
| material_recipe | material_id, supplier, batch, mixture_ratio_basis, viscosity_test, w_s, φ_s, ρ_l, ρ_d, cure_basis, pot_life, approved_substrate |
| gun_and_path | gun_id, nozzle_or_bell, actual_flow_history, pressure_location, air_flow_reference_state, gun_pose, trigger, robot_program_revision, pitch, width_definition, substrate_region |
| transfer_profile | eta_basis, test_method, target_geometry, coating_id, calibration_range, deposition_distribution_revision, sample_count, uncertainty, source_url |
| per_layer_state | patch_id, dry_solids_kg, volatile_kg, WFT_m, DFT_m, process_clock, phase, preceding_layer_id, optical_model_id |
| measurement_record | raw_value, unit, layer_or_sum, sensor, observation_operator, location, timestamp, blank, calibration_id, uncertainty_type, measurement_id |
| resource_ledger | sprayed_kg, deposited_solids_kg, non_target_solids_kg, flush_kg, recovered_kg, air_Nm3, electrical_kWh, thermal_energy, allocation_basis |
| validation_contract | holdout_id, freeze_hash, input_history, observable, tolerance, error_metric, acceptance_rule, evidence_status, failure_reason |

권고 구현 단계: (1) 차체/부품 전체 질량 장부와 층별 입력의 정합부터 구현; (2) Ford D1의 개별 쿠폰 단계별 질량 비교 및 현장 별도 시험; (3) 패치/위치 및 센서 관측 모델; (4) 소재별 광학·플래시 상태; (5) 새 부품에 대한 봉인된 합격 시험. 제품에 대한 임의 글로벌 상수는 scenario_assumption, 벤더 수치는 vendor_claim, 생산 규제시험은 production_observed, 보정 후 독립 검증된 프로파일만 validated 로 구분한다. 근거는 생산계량, 다층 지도 및 시험방법 구분이다. https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://www.proconsystems.net/en/installation-of-robotized-cell-for-the-measurement-of-paint-thicknesses-in-the-vw-navarra-factory-n-56-en ; https://store.astm.org/d5009-02r23.html

## 8. 최종 권고–출처 매핑: 이 시각이 우리 모델을 어떻게 바꾸는가

| 우리 사례에 대한 변경 | 근거 URL |
|---|---|
| TE를 숫자 하나가 아니라 EN 평판/ASTM 실험실/생산 부품 기준으로 분리한다. | https://www.sis.se/en/produkter/paint-and-colour-industries/paint-coating-equipment/ssen139661/ ; https://store.astm.org/d5009-02r23.html ; https://www.graco.com/content/dam/graco/ipd/literature/flyers/344795/344795EN-C.pdf |
| Ford 2021 3-Wet 실제 생산 시험을 새로운 외부 부분검증 데이터로 등록한다. 통합 TE만 확인되고 개별층 TE는 미식별이다. | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf |
| 층별 잔류 휘발분은 패널의 부스 출구·오븐 전·소성 후 중량으로 보정한다. 시간 상수는 시간 데이터 없이는 산출하지 않는다. | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://store.astm.org/d5087-02.html |
| OEM과 보수 도장 레시피를 분리하고 half/full/finish 및 플래시 상태를 명시한다. | https://eur-lex.europa.eu/eli/dec_impl/2020/2009 ; https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GGF/285-270_Variant_wow_metal.pdf ; https://techinfo.glasurit.com/en_UK/PKW_VOC/Chapter_G/GD/100_Line_EN.pdf ; https://techinfo.glasurit.com/en_UK/PKW/Chapter_G/GK/923-625_print.pdf |
| 유량·벨·성형공기 등의 사양은 탐색 후보 범위이지 전체 운전 보증이 아니다. | https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf |
| 습막 측정 시각을 고정하며 두께·고형분 계측을 대체하지 않는다. | https://store.astm.org/standards/d4414 ; https://coatmaster.com/wp-content/uploads/2022/04/coatmaster_3D_Operator_Manual_V1.1_en_.pdf ; https://coatmaster.com/wp-content/uploads/2022/04/Non-Contact_Coating_Thickness_Measurement_Ensures_Protection_Against_Corrosion.pdf |
| 위치별 다층 측정과 센서의 실제 관측 대상(하층 합/개별층)을 계약에 기록한다. | https://www.proconsystems.net/en/installation-of-robotized-cell-for-the-measurement-of-paint-thicknesses-in-the-vw-navarra-factory-n-56-en ; https://www.defelsko.com/resources/ultrasonic-paint-thickness-measurement-on-plastic-substrates ; https://www.defelsko.com/positector-200 |
| 광학 판정은 단색 은폐, 금속/간섭 다각도 색, clear 광택으로 분리한다. | https://media.byk-instruments.com/shop/Misc/Brochures/Solutions/EN/QC-Solutions-for-Coatings-2018-EN.pdf ; https://store.astm.org/e2194-14r25.html ; https://store.astm.org/standards/e2539 ; https://store.astm.org/standards/d523 |
| 원가의 압축공기·전력·세척과 고형분 이탈/VOC를 독립 계정으로 유지한다. | https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32020D2009 ; https://www.durr.com/fileadmin/durr.com/01_Products/02_Paint_Shop_Application_Technology/06_Paint_Application/01_EcoBell_Rotary_Atomizer/duerr-datasheet-ecobell3-en.pdf |
| 공개 생산 자료는 부분 검증으로, 신규 삼층 모델은 불확도와 사전 허용치가 있는 독립 시험 이후에만 승격한다. | https://www.deq.state.mi.us/aps/downloads/SRN/A8650/A8650_TEST_20210920.pdf ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
