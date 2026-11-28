---
id: M113-webgpt-practice
question_id: M113
domain: manufacturing-processes
source: webgpt-practice
title: 프레스 스트로크의 성형력과 유압 에너지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — HYDRAULIC_PRESS 행의 공정 모델·실측 연결 한계
---
# M113 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M113 현장 실무 보고서 — 판재 프레스 1스트로크 에너지 모델: 장비 성능곡선, 실제 생산 계측, 인수시험

조사일: 2026-11-29. Deep Research 미사용. 범위: 금속 판재 냉간 프레스 성형, 특히 유압식 프레스와 서보유압식 프레스. 비교를 위해 기계식 및 전동 서보 프레스도 제한적으로 다룬다. 절삭, 압출, 단조, 핫스탬핑, 롤 성형 및 배터리 전극 압연에 숫자를 무조건 전용하지 않는다.

## 0. 결론: 현장이 요구하는 것은 설비별 에너지 계약이다

기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M113/webgpt.md 를 GitHub 플러그인으로 읽었다. 이미 제시된 하중–변위 적산, 양측 실린더 압력, 펌프 효율, ISO 14955의 계측 경계, Brose 사례를 반복 조사하지 않고 이번에는 WorldAutoSteel의 AHSS 지침, Bosch Rexroth 및 Parker 장비 특성곡선, IEC 전기계측/드라이브 표준, Ford Valencia 생산 현장, 계측기 벤더와 공개 저장소의 접근 조건을 중심으로 보완한다. 핵심 식은 구현의 독립성을 위해 필요한 부분만 재기재한다.

**채택 권고: 금형별 하중–변위 응답표 + 설비별 구동 경로 + 구간별 에너지 원장.** 하나의 성형 일에 공장 공통 효율을 곱하거나 나누는 방식은 장비 구매, 레시피 변경, 저속 운전, 회생형 설비 비교에 충분하지 않다. WorldAutoSteel 지침은 하중과 에너지와 동력의 허용 한계를 별도로 검토하도록 안내한다. Bosch Rexroth의 2024년 딥드로잉 장치는 상부 램 공급과 쿠션 회생의 경로 자체를 바꾼다. 근거: https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ ; https://www.boschrexroth.com/en/de/company/press/servo-hydraulic-drive-solution-26752.html

| 질문 | 이번 관점의 답 | 근거 수준 |
|---|---|---|
| a. 무엇을 재는가 | 소재 실두께, 실제 슬라이드/금형 변위, 직접 또는 구조 변형 기반 하중, 양측 압력, 전원 유효전력, PLC 상태 | 표준 범위 및 산업 계측 |
| b. 무엇을 적산하는가 | 금형 하중 적분과 전원 적분을 분리; 펌프 축동력, 드라이브 손실, 반환/쿠션 회생, 보조전력을 별도 계상 | 물리 정의 및 벤더 계산법 |
| c. 어떤 계수인가 | 기종/유온/압력/회전수/용적별 효율곡선. 카탈로그 한계와 검증 한계가 별개 | 벤더 성능 자료 |
| d. 공개 실측은 | 유압 시험대의 압력·유량·모터 전력 원시 데이터는 공개. 완전한 판재 프레스의 압력+변위+유효전력+계측 불확도 원시 데이터: not found | 저장소 공개 여부를 직접 확인 |
| e. 어떻게 검증하는가 | 독립 부하 계측, 빈 금형 운전, 부하 시험, 미사용 생산 로트/레시피에서 전원 에너지 검증. 시험대 부분 검증과 실제 프레스 검증 분리 | 제안하는 현장 인수 계약 |

판정 어휘: **확립**은 물리 정의 또는 표준의 확인 가능한 적용 범위, **현장 관행**은 산업 가이드/제품 문서 및 실공장 사례에서 확인한 방법, **벤더 대표값**은 기종에 종속된 공표값(독립 인증 아님), **조건부/논쟁 가능**은 다른 기종 또는 생산량에 일반화할 수 없는 비교, **제안**은 우리 엔진을 위한 설계 판단이다. not found는 이번 검색에서 그 조건을 만족하는 근거를 확인하지 못했다는 의미다.

## 1. (a) 공정 경계와 현장 계측

### 1.1 에너지 원장과 부품 상태의 경계

ISO 14955-4:2019(ISO, Machine tools — Environmental evaluation of machine tools — Part 4)는 금속 성형 공작기계의 에너지 효율 평가를 다룬다. 기계 평가와 특정 금형의 재현성은 같은 문제가 아니다. 공개 미리보기에서는 실제 금형의 소재, 변형 정도, 온도, 마찰, 마모에 따른 반복조건 확보 문제와 스페이서를 통한 재현 가능한 모의 생산 사이클을 논한다. 공식 표준 범위: https://www.iso.org/standard/68764.html ; 공개 미리보기: https://www.theiteh.com/catalog/standards/iso/f956c742-0ddc-47c1-a1ac-a04b0d656605/iso-14955-4-2019 . 전문을 구매해 모든 절차를 확인하지는 않았다.

이를 바탕으로 현장 인수와 생산 예측을 구별한다.

| 경계 ID | 포함 대상 및 시간 경계(제안) | 관측량 | 의미 |
|---|---|---|---|
| PART | 금형 접촉부터 이형까지; 펀치/홀더/쿠션의 실제 운동 | W_tool [J], 성형 깊이 [mm], 부품 두께/형상, 품질 | 작업물 물리 상태 변경 |
| MACHINE | 동일한 기준 위치 및 동작 상태 사이 한 완전 사이클; 주 구동, 쿠션, 내장 유압/제어/냉각 | E_import, E_export, E_net [kWh/stroke], peak [kW] | 프레스 설비 에너지 |
| CELL | MACHINE 및 명시한 이송·외부 보조 설비 | kWh/완성 부품, kWh/양품, kWh/교대 | 생산관리/전력비 |
| BENCH | 판재 대신 재현 가능한 표준 하중/스페이서 등 | 동일 하중별 일과 전력 | 설비 인수 및 반복 비교, 실제 소재 성형성 보증 아님 |

근거: ISO 14955-2:2018 https://www.iso.org/standard/66354.html ; ISO 14955-4:2019 위 URL. 산업용 프레스에서 주모터, 이송, 쿠션, 보조 구동을 별도 계통에서 계측한 사례: Carrillo 등, 2023, Energies 16(19), 6972, https://doi.org/10.3390/en16196972 .

1스트로크에서 양품 하나가 나온다고 고정하지 않는다. 다단 이송 프레스의 경우 동시에 여러 공정의 부품이 진행될 수 있고, 빈 스트로크, 금형 교체 및 시험 타발이 포함될 수 있다. Carrillo 등의 다단 이송 프레스 연구는 생산 상태 및 제품 종류를 식별해 에너지를 평가한다. https://www.mdpi.com/1996-1073/16/19/6972 . 다음은 우리 원장에 넣을 지표 정의다.

$$
\mathrm{EPS}=\frac{E_{\rm machine,production}}{N_{\rm complete\ strokes}},\qquad
\mathrm{SEC}_{\rm good}=\frac{E_{\rm cell,window}}{N_{\rm good}},\qquad
\mathrm{SPM}=\frac{60 N_{\rm complete\ strokes}}{t_{\rm production}[s]}.
$$

EPS 단위 kWh/stroke, SEC_good 단위 kWh/good part, SPM 단위 stroke/min. E_cell,window는 선택한 관측기간 전체의 셀 에너지이며 비생산 전력 포함 여부를 명시한다. 분모가 0이면 미정의로 저장하고 0을 대입하지 않는다. 주 구동 전력만 적산한 EPS를 셀 SEC와 직접 비교하지 않는다.

### 1.2 소재, 변위, 하중, 압력 측정 계약

| 변수 | 현장에서 확보할 값 | 주의점 및 출처 URL |
|---|---|---|
| 소재 두께 h0 [mm] | 발주 공칭치, 코일/블랭크 실측, 측정 위치, 표면 코팅 포함 여부, 로트 및 재료성적서 | ASTM A568/A568M-25a의 강판 일반 요구사항과 SI 허용차 체계를 적용 소재에 한해 참조. 개별 소재 사양 우선. https://store.astm.org/a0568_a0568m-25a.html |
| 초기 실두께/최종 두께 hf [mm] | 교정 마이크로미터, 접근이 어려운 영역의 별도 검증된 측정법, 위치 좌표; 초기와 성형 후 같은 부품 ID | 외측 마이크로미터 표준 ISO 3611:2023 https://www.iso.org/standard/77951.html ; 완전한 현장별 두께 위치/게이지 불확도 표: not found |
| 램 위치 x [mm] | 실린더 내 자왜식 로드형 변위센서 또는 외부 슬라이드 엔코더; 상사점 원점 및 부호 지정; 명령/실제 분리 | Temposonics 산업 센서 선택 가이드는 실린더 직접 스트로크 측정용 로드형을 제공. https://www.temposonics.com/docs/temposonicslibraries/literature/sensor_selector_guide_industrial_551814_en.pdf?sfvrsn=5fde8874_12 |
| 직접 하중 F [kN] | 교정된 로드셀/힘 센서; 편심이 중요하면 코너별 계측; 펀치 및 쿠션 구분 | Kistler의 산업 힘–변위 모니터링은 직접 힘 경로와 구조 변형 간접 측정 양쪽을 소개. https://www.kistler.com/GB/en/force-displacement-measurement/C00000111 |
| 간접 하중 F_est [kN] | 양측 챔버 압력, 유효면적, 램 질량, 마찰 또는 구조 변형 환산계수 | 벤더/설비별 직접 하중과 비교 후 사용. 참고 Hercík & Svoboda, 2023, Data 8(4), 72, https://doi.org/10.3390/data8040072 |
| 압력 pA,pB,pS,pT [bar] | 양측 챔버, 펌프 토출/흡입, 리턴과 별도 쿠션 분기; 기준압 및 센서 위치 | HYDAC HDA 4700 사양 사례 https://catalog.hydac.com/item/pressure-transducers/hda-47xx-general-pressure-transducers/907281 ; Bosch 펌프 데이터시트 https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf |
| 전기 유효전력 P [kW] | 주전원 전력계 및 가능하면 모터/쿠션/보조 분리; 부호와 실제 계측 시간창 | IEC 61557-12:2018/AMD1:2021 (저압 배전 전력 계측·모니터링 장치) https://webstore.iec.ch/en/publication/30065 ; https://webstore.iec.ch/en/publication/65510 |
| 유량 Q [L/min], 펌프 회전수 n [rpm], 용적 Vg [cm³/rev] | 실제 유량계 또는 모델명·회전수·스와시플레이트 위치 기반 독립 환산; 유온과 점도 기록 | Rexroth RE 92050, pp. 6–16 https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf |
| 상태 및 시간 | PLC의 cycle_id, 금형 ID, 레시피, 실제 타각/슬라이드 위치, 상태, 기준 동기 펄스, 제품 ID, 알람 | Ford 현장의 PLC 데이터 수집 사례 https://doi.org/10.1016/j.heliyon.2024.e29432 ; 기계 에너지 정보 교환 표준 OPC 40001-4 https://reference.opcfoundation.org/specs/OPC-40001-4 |

위 표의 위치/필드 및 경계 ID는 본 보고서의 설계 제안이다. 구매 규격의 두께 허용차는 소재 합격 규격이며, 계측기의 불확도나 성형 후 허용 박육률과는 다르다. ASTM 해당 최신 공개 소개에서 소재 종류별 실제 수치표 전체는 not found. 제조사/고객의 금형별 제품 허용 두께는 not found. 소재/표면·시험조건 없이 대표적인 박육률을 전 공정에 강제하지 않는다.

### 1.3 실제로 구매 가능한 계측기 사양과 불확도

| 계측기·기관 | 공개 사양 또는 현장 방법 | 해석 |
|---|---|---|
| HYDAC, HDA 4700 Part 907281, 연도 미표기 카탈로그 | DIN 16086 단자기준 typical 정확도 ±0.25% FS; BFSL 최대 ±0.25% FS; 히스테리시스 최대 ±0.1% FS; 상승시간 ≤1 ms | FS 분모는 센서 전 범위, typical과 최대 오차는 다른 정의. 모든 HDA에 동일 적용 금지. https://catalog.hydac.com/item/pressure-transducers/hda-47xx-general-pressure-transducers/907281 |
| Yokogawa WT5000, 제조사 제품 자료 | AC 기본 유효전력 정확도 0.01% of reading + 0.02% of range (50/60 Hz); 데이터 갱신 최대 10 ms 조건, 설정 및 스트리밍 모드 확인 | 정확도식의 분모 두 개를 구분. 외부 센서와 역률, 상 결선, 동기 시간 오차 추가 필요. https://tmi.yokogawa.com/us/solutions/products/power-analyzers/wt5000/ ; https://tmi.yokogawa.com/kr/solutions/products/power-analyzers/wt5000/ |
| Kistler maXYmos, 제품 기술 설명 | X축 변위/각도, Y축 힘·토크·압력의 연동 곡선을 평가. 압입/조립을 포함한 품질 OK/NOK 구분 | 형상 합격률과 에너지 적산은 서로 다른 관측량. 판재 대형 프레스 전체의 동적 교정 불확도는 not found. https://www.kistler.com/GB/en/force-displacement-measurement/C00000111 |
| Fluke 1760, 제품 자료 | 공통 클록에 의한 입력 채널 동기 샘플링; 지정 전압센서·정격 기준 0.1% 전압 불확도 사례 | 2026 Zenodo 프레스 데이터가 사용한 기기 계열. 이것은 해당 스트로크 유효전력의 확대불확도가 아니다. https://www.fluke.com/en-us/product/electrical-testing/power-quality/1760-basic ; https://zenodo.org/records/18369327 |

예를 들어 가상의 250 bar FS 압력계가 ±0.25% FS 사양이라면 오차한계는 ±0.625 bar다. 25 bar 운전점에서 상대값 2.5%, 200 bar에서 0.3125%다. 이는 FS 정의에서 계산한 예시로 위 제품의 실제 선택 범위 또는 실제 설치 불확도가 아니다. 전력계 또한 가정 reading 5 kW, range 100 kW에서 위 WT5000 기본식만 적용하면 0.0205 kW의 기본 정확도 한계가 된다. 두 예시는 센서 범위 선정의 영향 설명용이며 교정성적서나 GUM 표준불확도로 치환하지 않는다.

자동차 공급망 실무의 측정시스템 분석에 대해서는 AIAG MSA-4 (2010, 4th edition) 공식 소개가 계측 시스템의 품질 평가 및 개선을 안내한다. https://www.aiag.org/training-and-resources/manuals . 본 보고서는 교정된 기준기, 반복성, 작업자/금형 설치에 따른 재현성, 센서 드리프트를 별도로 기록하도록 권고한다. AIAG의 구체적인 Gage R&R 합격 수치를 에너지 모델 오차 허용값으로 가져올 근거: not found.

## 2. (b) 표준과 벤더 계산법을 적용한 축약 모델

### 2.1 표준 적용 매트릭스

| 표준·기관·판 | 다루는 범위 | 이번 모델에서 사용하지 않을 오해 |
|---|---|---|
| ISO 14955-2:2018, ISO | 공급 에너지 계측 | 금형별 전기에너지 고정 계수 아님. https://www.iso.org/standard/66354.html |
| ISO 14955-4:2019, ISO | 금속 성형 기계 에너지 효율 평가 | 특정 제품의 성형성 검증과 별도. https://www.iso.org/standard/68764.html |
| ISO 4409:2019, ISO | 양변위 펌프/모터의 정상상태 성능 평가 | 동적 프레스 전체의 효율 아님. https://www.iso.org/standard/68410.html |
| IEC 60034-2-1:2024, IEC TC2 | 회전 전기기기의 시험 기반 손실·효율 결정, 주로 전원 직결 정격 기기 범위 | 펌프 및 밸브 효율, 전 사이클 포함 효율이 아님. https://webstore.iec.ch/en/publication/67756 |
| IEC 61800-9-2:2023, IEC TC22/SC22G | 가변속 전동 구동계 CDM/PDS 손실, IE·IES 분류 및 운전점 기반 평가 방법 | 모터 IE/구동계 IES 라벨을 성형 작업 효율로 사용 금지. https://webstore.iec.ch/en/publication/62107 |
| IEC 61557-12:2018 및 2021 개정, IEC | 단상/삼상 저압 계측 및 모니터링 장치의 성능 요건 | PLC가 표시하는 전류만으로 정확한 유효전력 보증 불가. https://webstore.iec.ch/en/publication/30065 ; https://webstore.iec.ch/en/publication/65510 |
| ASTM A568/A568M-25a, ASTM A01.19 | 해당 냉·열연강판 일반 요구사항, 치수 허용차 | 성형 후 두께/에너지 예측 회귀식이 아님. https://store.astm.org/a0568_a0568m-25a.html |
| AIAG MSA-4, 2010 | 제조 측정시스템 분석 가이드 | 에너지 모델 검증 규격 그 자체가 아님. https://www.aiag.org/training-and-resources/manuals |
| OPC 40001-4 v1.00, 2025-11-01, OPC Foundation | Machinery Part 4: Energy Management | 센서가 실제로 존재하거나 동기 교정되었다는 보증이 아님. https://reference.opcfoundation.org/specs/OPC-40001-4 |

해당 계산식과 일치하는 강제 SEMI, VDA, VDI 또는 SAE의 범용 프레스 1스트로크 효율/손실 계수와 공통 수용오차: not found. 위 표준은 공개된 소개와 일부 미리보기에서 확인된 범위만 사용했고 유료 전문의 준수 인증을 주장하지 않는다.

### 2.2 공구 하중과 부품 변경의 관계

확립된 역학 정의:

$$
W_{\rm ram}=\int_{t_c}^{t_e}F_{\rm ram}(t)\dot x(t)\,dt
=\int F_{\rm ram}\,dx,\quad
W_{\rm tool\to part}=\sum_j\int \mathbf F_{j\to part}\cdot d\mathbf x_j .
$$

t_c,t_e는 실제 성형 접촉의 시작/종료 시각 [s], F [N], x [m], v [m/s], W [J]; j는 움직이는 공구 자유도. 1 kN·mm = 1 J. 이 식을 장비의 가용 에너지 용량과 비교하는 산업적 근거: WorldAutoSteel AHSS Guidelines, Press Requirements, https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ .

공구 램에서 계산한 일에 블랭크홀더 반력이 이미 포함되었으면 해당 반력으로 소모한 에너지를 유용 성형 일로 중복 계상하지 않는다. 압력 기반 단축 복동 유압 램의 보정식(자유물체도에서 유도한 구현 제안):

$$
A_A=\pi D^2/4,\quad A_B=\pi(D^2-d^2)/4,\quad
F_c=p_AA_A-p_BA_B+mg-m\dot v-F_{\rm res}.
$$

D,d [m]는 보어/로드 지름, p [Pa] 동일 기준압, m [kg] 램 이동부 질량, g [m/s²], F_res [N] 하향 기준 부호 있는 마찰/가이드 저항, F_c는 하향 운동에 대항하는 접촉 반력. 실제 기종의 플런저 및 다중 실린더 구조에 맞게 합력으로 확장. 간접 하중 계측의 근거 https://doi.org/10.3390/data8040072 . 정적 pA 근사를 사용할 경우 직접 하중계와 대조한다.

산업 가이드의 소재 교체 시 근사(단순 형상 및 기존 생산 데이터 전제):

$$
\widehat F_2(x)=F_1(x)\frac{h_2R_{m,2}}{h_1R_{m,1}}.
$$

h는 초기 두께 [mm], R_m은 인장강도 [MPa], F [kN]; 비는 무차원. WorldAutoSteel가 소개한 것은 전체 곡선 보편식이 아니라 하중 규모의 비교이다. 곡선 전체에 동일 배율을 적용하는 것은 검증을 요하는 본 보고서의 확장이다. https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ . 형상, 비드, 윤활, 가공경화 또는 변형 경로가 달라지는 경우 외삽하지 않는다.

작업물 업데이트의 최소 표현(제안):

$$
h_f(\mathbf r)=G_h(\mathbf r;h_0,{\rm material,die},x(t),F_{\rm holder}(t),\ldots),
\quad r_{\rm thin}=(h_0-h_f)/h_0 .
$$

G_h는 금형·소재별 독립 실측 또는 검증된 성형 해석 응답, h_f 및 h_0는 대응하는 소재 위치 [mm], r_thin은 국소 상대 박육률(무차원). 에너지 값 한 개로 h_f나 균열을 추정하지 않는다. RDDAC는 초기 두께, 힘 및 최종 형상 등의 다중 계측을 독립적으로 제공하는 사례다. https://doi.org/10.18419/DARUS-5589 ; https://doi.org/10.1007/s12666-026-03870-5 . 성형 후 두께 G_h의 장비 공통 계수: not found.

### 2.3 벤더의 실무 단위에서 펌프를 연결

Bosch Rexroth RE 92050/2023-06-15, pp. 11, 13–16; Danfoss Technical Information, June 2022, p.18: https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf ; https://assets.danfoss.com/documents/latest/203160/BC152886484177en-000307.pdf . 다음은 이를 일관된 공학 단위로 재정리한 식이다.

$$
Q_p=\frac{V_g n\eta_v}{1000}\quad [L/min],
\qquad
M=\frac{V_g\Delta p}{20\pi\eta_{hm}}\quad [N\,m],
$$

$$
P_{\rm hyd}=\frac{\Delta p Q_p}{600}\quad[kW],
\qquad P_{\rm shaft}=\frac{P_{\rm hyd}}{\eta_t},
\quad\eta_t=\eta_v\eta_{hm}.
$$

V_g [cm³/rev]는 실제 운전 용적, n [rpm], Δp [bar] 펌프 토출-흡입 압력차, η_v 토출 유량/이론 유량, η_hm 이론 토크/실제 축토크, η_t 유압 출력/축 입력. 카탈로그 최대 용적을 부분 용적 상태에 사용하지 않는다. η_t는 이미 η_v를 포함하므로 P_shaft를 계산할 때 또 η_v로 나누지 않는다.

현장 스프레드시트용 검산 예(인공 조건, 측정 아님): Δp=200 bar, Q=60 L/min이면 P_hyd=20 kW이다. 축효율 0.85를 가정할 때 P_shaft=23.53 kW. 드라이브 합성효율 0.90을 가정할 때 전원 입력 약 26.14 kW. 여기에 독립적으로 계측한 보조전력이 있다면 합산한다. 숫자는 단위 테스트에만 쓴다.

실측 펌프 성능곡선에 전동 구동계의 운전점 손실을 연결하는 권고:

$$
\widehat P_{\rm in}(t)=P_{\rm shaft}(t)+L_{\rm PDS}(n,M,T_m)+P_{\rm aux}(s,t),
$$

여기서 L_PDS는 인버터와 모터 등 선택한 경계의 손실 [kW], T_m은 모터 온도 또는 열 상태, P_aux [kW]는 해당 전원 경계 안의 별도 냉각/제어 등, s는 PLC 구간. 직접 계측·벤더 지도 기반의 비율 대신 절대 손실로 표현하면 작은 출력에서 효율 나눗셈을 피할 수 있다. IEC 61800-9-2:2023 공개 설명의 운전점 기반 손실 평가에 근거한 구현 제안: https://webstore.iec.ch/en/publication/62107 . 실제 선정된 드라이브의 손실 지도와 온도별 계수: not found.

### 2.4 반환, 압력 유지, 회생은 기종별 모드

유압 회로 내부를 구분해서 보는 모델(확립된 동력 정의 및 제안하는 비중복 장부):

$$
P_{\rm cyl}=p_AQ_A+p_BQ_B,\qquad
P_{\rm throttling}=\sum_j\Delta p_jQ_j,\qquad
P_{\rm bypass}=\Delta p_b Q_b,
$$

p [Pa], Q [m³/s], P [W]. 각 실린더 포트 유입 방향 양수; 손실 분기는 고압→저압을 양수로 정의. 유량을 펌프 토출에서 측정하여 총 공급 에너지에 포함시켰다면 반환/스로틀/릴리프 에너지를 그 총 공급 에너지 위에 재가산하지 않는다. 손실 분해는 전체 에너지를 어떻게 사용했는지 보여주는 별도 원장이다. 구동계 에너지 변환 구분 근거: Bosch Rexroth 기술 기고문, Sytronix, https://airlinemedia.airlinehyd.com/Literature/Manufacturer_Catalogs/Bosch%20Rexroth/Jomar_Tech_Article.pdf ; ISO 4409 https://www.iso.org/standard/68410.html .

| 설비 구성 | 접근/복귀 | 유지/유휴 | 쿠션/감압 | 모델 선택 |
|---|---|---|---|---|
| 상시 회전 고정 용적+밸브 제어 | 저부하인데도 순환/스로틀 손실 가능 | 무부하 및 릴리프/누설 유량을 별도 | 탱크 또는 손실 경로 | 빈 사이클 P0(s), ΔpQ 및 누설 |
| 가변 용적 압력 제어 | 요구 유량에 따라 용적 변화 | 용적 감소해도 축손실 남음 | 회로 사양에 따름 | 최대용적/제로용적 소비곡선 분리 |
| 속도 제어 서보유압 | 실제 회전수 변화, 별도 가감속 | 저속/정지 제어 모드별 전력 | 모터-펌프 역구동 시 회생 가능 | 양방향 전력 및 저장 상태 |
| 플라이휠/서보기계식 | 기구학과 위치별 가용 하중 | 플라이휠 재충전/드라이브 소비 | 설계별 저장·회생 | 별도 기계식 모델 |

근거: Bosch Rexroth A4VSO RE 92050 pp. 13–17 https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf ; Bosch Rexroth 2024 딥드로잉 보도자료 https://www.boschrexroth.com/en/de/company/press/servo-hydraulic-drive-solution-26752.html ; WorldAutoSteel https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ .

그리드 계측 경계의 정의:

$$
E_+=\int\max(P_{\rm grid},0)dt,\qquad
E_-=\int\max(-P_{\rm grid},0)dt,\qquad E_{\rm net}=E_+-E_-.
$$

P가 kW, t가 s이면 결과를 3600으로 나누어 kWh로 변환한다. 공통 DC 버스에서 내부 회수한 전력은 외부 송전과 다르다. 내부 회생량을 먼저 그리드 소비에서 차감한 뒤 이미 부호를 반영한 전원 계측값에서 다시 차감하면 안 된다. 실제 전력 역송 허용 및 전기요금 계약은 설비/공장별로 따로 설정한다. 근거: Bosch Rexroth, Manuela Kessler, 2024-09-11, PI 027/24, 위 보도자료.

기계식 장비의 저장 모델(제안):

$$
E_{\rm fly}=\tfrac12 J_{\rm fly}\omega^2,\qquad
\Delta E_{\rm fly}=\int(P_{\rm drive}-P_{\rm slide}-P_{\rm loss})dt.
$$

J_fly [kg·m²], ω [rad/s], E [J], P [W]. 프레스 시작과 종료에서 저장에너지 상태가 다르면 동일 전력/스트로크로 직접 비교하지 않는다. 산업 근거: WorldAutoSteel Press Requirements 위 URL.

### 2.5 이산시간에서 쓸 저비용 실행 형식

제안: 장비 내부 계산은 PLC 이벤트에 맞춰 구간 분할하고, 상위 이산 사건 모델에 적산 에너지를 전달한다. 계산 구간 i에서:

$$
\Delta W_i=\tfrac12(F_i+F_{i+1})(x_{i+1}-x_i),
\quad
\Delta E_i=\tfrac12(P_i+P_{i+1})(t_{i+1}-t_i).
$$

F [N], x [m], P [W], t [s], 적산 J. 측정 또는 모델 샘플 간격이 일정하지 않을 때 실제 Δt를 사용한다. 압력 유지에서는 dx=0이어도 전력 적산은 계속한다. 구간 반환에서 dx가 음수라고 전체 소비를 음수로 만들지 않는다. 내부 적산과 구간 완료 이벤트가 상위 틱에 겹칠 때 같은 에너지를 두 번 지급하지 않는다. Ford 현장 사례는 전력의 수치적분으로 모터 에너지를 구한다(식 1–2). https://doi.org/10.1016/j.heliyon.2024.e29432 . 위 사다리꼴 구현 및 구간 분할은 본 보고서 제안이다.

권고할 저장 상태: cycle_id, recipe_id, phase, physical_time, x, v, pA, pB, n, Vg, oil_temperature, accumulator/DC_bus/flywheel 상태(해당 장치만), E_import, E_export, W_ram, model_version, calibration_version, validity_flag. 상위 공장 시뮬레이터가 물리 하위 단계의 피크를 해상하지 못해도 구간별 적산과 최대값을 보존한다. 복원 후 같은 입력에 같은 결과가 나오는지는 코드 검증이며, 현실 정확도 검증은 별개다.

## 3. (c) 실무 숫자, 성능곡선과 적용영역

### 3.1 산업용 펌프의 공표 효율: 상수가 아닌 지도

Parker Hannifin, Hydraulic Pump and Power Systems Division, P1/PD Series, catalog HY28-2665-01/P1/EN, 인쇄 p.30의 PD 018 및 PD 028 Overall Efficiency 곡선(공개 유통사 보관본, 카탈로그 정확한 발행연도는 not found). https://hydraulicsonline.com/wp-content/uploads/2019/07/Parker-P1-PD.pdf . 조건은 ISO VG32, 입구유온 50 °C, 최대 용적. 다음은 공개 문서의 그래프 추출 설명에서 읽은 **대략적 범위**이며 원본 숫자표 또는 시험성적서가 아니다. 페이지 이미지 재확인은 캐시 오류로 실패하여 채택 전 직접 그래프를 재확인해야 한다.

| 기종 및 운전 조건 | 공개 그래프의 축효율 규모 | 적용 제한 |
|---|---|---|
| PD 018, 1800 rpm, 약 35–280 bar | 대략 85–91% | 최대 용적, 해당 유온/유종 |
| PD 018, 1000 rpm, 약 35–280 bar | 대략 79–88% | 저속에서 고압 손실 차이; 그래프 판독 불확도 |
| PD 028, 1500–1800 rpm, 약 35–280 bar | 대략 83–91% | 다른 용적형도 계수 공유 금지 |

위 범위의 분모는 펌프 축 입력 동력이다. 드라이브, 배관, 실린더, 성형 부품, 냉각의 효율은 포함하지 않는다. 정밀 계수, 반복 시험 횟수, 교정 불확도 및 부분용적·온도 지도 전체: not found. 초기 스크리닝에만 사용하고 제작 모델의 검증 계수로 고정하지 않는다.

### 3.2 Bosch Rexroth A4VSO: 운전 한계는 모델 검증 한계보다 넓을 수 있다

Bosch Rexroth AG, RE 92050/2023-06-15, Axial piston variable pump A4VSO series 1x and 30, pp. 8–16. 제조사 문서의 공개 대리점 사본: https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf .

| 항목 | 카탈로그 조건부 숫자 | 엔진 의미 |
|---|---|---|
| 포트 플레이트 13/25 | 공칭 350 bar, 최대 400 bar | 공칭과 단기 최대는 별개 |
| 포트 플레이트 36 및 허용 제어기 | 공칭 380 bar, 최대 420 bar | 정확한 옵션 코드 필요 |
| 단기 최대압력 조건 | 단일 1 s, 합계 300 h, 약 100만 회 최대 사이클 조건 | 누적 과압 상태를 기록; 일반 연속 정격으로 사용 금지 |
| 고압측 최소 절대압력 | 15 bar (속도/스위블각 및 예외 조건 있음) | 0압력 근사에 대한 하드웨어 조건 확인 |
| 흡입 조건, 차지펌프 없는 형식 | 최소 0.8 bar absolute; 속도/용적 의존 | 흡입압을 별도 상태로 관리 |
| 광유 성능표 기준 | 최적 동점도 16–36 mm²/s 및 흡입 절대압 1 bar 조건 | 유온/오일 등급 변경 시 표의 효력 확인 |
| 성능곡선 | ISO VG46, 50 °C, size 40–1000별 유량·최대 및 영 용적 구동동력 | p–n–Vg의 부분 지도, 다른 조건 무단 외삽 금지 |

최대 허용 압력 변화율 16000 bar/s도 같은 데이터시트 p.8에 명시되어 있다. 실제 프레스 안전압력 및 빠른 압력 상승 제한은 회로 및 기계 전체의 승인값을 별도로 적용한다. 카탈로그 곡선은 모델 정확도 ±x%를 보장하는 검증 영역이 아니다. 각 기종의 실제 효율 수치표, 동적 시험의 불확도 및 램 전체 전력 추적 자료는 not found.

특히 p.13–16의 q_v, P_qv,max, P_qv,null 세 곡선은 다음 설계에 유용하다. 동일 압력과 속도에서 최대 용적 및 거의 영 용적의 축동력 차이를 이용한 제한적 보간(제안):

$$
\alpha=V_g/V_{g,\max},\qquad
\widehat P_{\rm shaft}=(1-\alpha)P_{\rm null}(p,n)+\alpha P_{\rm max}(p,n),
\quad 0\le\alpha\le1 .
$$

P는 kW, α 무차원. 이 보간이 실제 부분 용적 손실을 선형으로 설명한다는 독립 실측 검증: not found. 중간 용적의 데이터가 존재하면 선형 가정을 그 지도/손실식으로 교체한다. 카탈로그 원문에 없는 구현형이다. 저부하 영 용적 구간을 효율 나눗셈으로 계산하지 않는 구조적 이유만 채택한다.

### 3.3 실제 프레스 적용 사례: 설비 정격, 회생 절감, 생산량 지표

| 출처 (저자·연도·발표처) | 공개된 수치/조건 | 해석 및 제한 |
|---|---|---|
| WorldAutoSteel, AHSS Guidelines, Press Requirements (웹 산업 지침, 발행일 정확히 not found), Fig.5–6 | 예시 600-ton 기계식 프레스; BDC 위 약 3 inch에서 250 tons 가용 하중; 24→12 SPM에서 가용 에너지 25%로 감소하는 예시 | 가용 하중 및 에너지 곡선 필수. 실제 우리 설비의 곡선 아님. https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ |
| Bosch Rexroth, Kessler, 2024, PI 027/24 | 상부 램/쿠션 공통 드라이브를 사용하는 서보유압 딥드로잉, 밸브 제어 유압 대비 최대 30% 절감 공표 | 베이스라인 사이클·원시 전력·신뢰구간 not found. 최대 절감 주장은 범용 평균이 아님. https://www.boschrexroth.com/en/de/company/press/servo-hydraulic-drive-solution-26752.html |
| Ivan Peinado-Asensi, Nicolás Montés, Eduardo García, 2024, Heliyon 10(9), e29432, Ford Almussafes | 800–2500 ton급 생산 설비 설명; 평균적인 프레스 운동 중 약 90 Wh/stroke 사례 및 연 약 100만 사이클 규모 | 모터 및 생산 상태 경계 확인. 해당 프레스 집단의 규모 예시이고 모든 기종의 EPS 평균으로 전용 불가. https://doi.org/10.1016/j.heliyon.2024.e29432 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11058704/ |
| Qiao, Quan, Yan, Hao, Yang, Ge, Wang, 2026, Energy 140017 | 50-ton 전기-유압 하이브리드 시제품, 고효율 펌프 제어 비교 대상 대비 총 에너지 30% 감소 보고 | 실제 판재 금형 조건 및 독립 생산 데이터 not found; 접근/반환에 전동을 쓰는 별도 구조가 필요함을 보여주는 설계 사례. https://doi.org/10.1016/j.energy.2026.140017 |

벤더의 절감률 정의를 반드시 비교 기준에 연결한다.

$$
S_E=\frac{E_{\rm base}-E_{\rm new}}{E_{\rm base}}\cdot100\% .
$$

두 E는 동일 설비 경계, 같은 생산품/품질·완료 수량 조건에서 측정한 에너지. 이 정의는 비교 계산법이며 출처의 조건을 확인하지 못한 숫자를 정규화한 결과는 아니다. Bosch의 30% 최대 절감과 Ford의 EPS 90 Wh를 조합하여 63 Wh를 현실 예측으로 제시하면 안 된다. 부하 및 기계 경계가 다르다. 실제 공장별 공통 절감 계수: not found.

### 3.4 실무가 알려주는 축약 모델 파손 조건

WorldAutoSteel 산업 가이드의 기계식 가용 에너지 예제처럼, 낮은 생산속도가 항상 전기 효율을 개선한다고 가정하면 가용 에너지 제약을 놓칠 수 있다. 또한 특정 소재에서 전단 충격과 가공경화 및 금형 변형에 따른 하중 변화를 고려해야 한다. 근거: https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ .

| 조건 | 단순 모델이 놓치는 것 | 처리(제안) |
|---|---|---|
| 고압/고속/흡입압 저하, 유종 변경 | 펌프 성능·허용 영역 변화 | 해당 펌프 지도의 유효 범위 검사; 안전 한계 초과 거부 |
| 극저속·유지·영 용적 | 작은 출력으로 효율 분모 불안정, 무부하 소비 | 실측 절대 손실 또는 P_null |
| 접촉 충격/감압/축압기 | 압력 과도 및 저장량 변화 | 별도 상태 모델; 짧은 과도 구간 데이터 필요 |
| 기계식 램, 저속 운전 | 위치별 정격 하중 감소, 가용 플라이휠 에너지 변화 | 가용 하중·가용 에너지·가용 동력 3중 제약 |
| 소재 강종·두께·윤활 및 금형 변경 | 하중 형상 및 재료 상태 변화 | 기존 응답표 범위 밖이면 새 금형 시험 |
| 회생형 쿠션 | 반환 전력이 단순 열손실이 아닐 수 있음 | 내부 버스/그리드 수출 분리 |
| 로봇·보조장치 포함 여부 변경 | EPS의 분자 자체가 바뀜 | 원장 경계 고정 및 병렬 합산 |

근거: Rexroth 데이터시트 https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf ; AHSS 산업 지침 https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ ; Rexroth 2024 회생 장치 https://www.boschrexroth.com/en/de/company/press/servo-hydraulic-drive-solution-26752.html ; IEC 드라이브 표준 https://webstore.iec.ch/en/publication/62107 . 각 항목의 일반적인 모델 오류 한계(예: 압력 x bar 이상에서 상대오차 y%): not found.

## 4. (d) 공개 동기 계측 자료: 무엇이 실제 열리는가

이번 관점에서는 논문 그래프의 존재, 저장소 메타데이터, 원시파일 접근성, 채널 완전성, 교정 불확도를 각각 분리 판정한다.

| 자료 | 실제 공개 위치 및 채널 | 불확도와 결손 / 판정 |
|---|---|---|
| Peinado-Asensi, Montés, García (2024), Heliyon 10(9), Ford Valencia, https://doi.org/10.1016/j.heliyon.2024.e29432 | 논문 본문의 공정변수 표: 코너 tonnage, 쿠션 압력/위치, 카운터밸런스·과부하 압력, 주모터 속도/동력/전류, 슬라이드 위치 및 SPM. Fig.2–3의 전력과 구간 설명; 식 1–2. 공개 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC11058704/ | 출판사 데이터 가용성 문구는 저자 요청 및 Ford 허가 필요: https://www.sciencedirect.com/science/article/pii/S240584402405463X . 원시 동기 CSV 및 채널별 계측 오차 not found. 산업 계측 예시이지 열린 검증 세트 아님 |
| Peinado-Asensi 등 연구진의 I3oT press shop 후속 사례 (2025), International Journal of Production Research, pp.4523–4539, https://doi.org/10.1080/00207543.2025.2453107 | Ford Valencia 원 데이터 및 파생 자료를 사용한 PLC Criterion-360 기반 사례 | 데이터 가용성: 파생자료 저자 요청. 실제 원시 스트로크 파일 및 불확도 not found |
| Carrillo Gonzalez, Camilo; Díaz-Dorado, Eloy (2026), Zenodo v1, https://doi.org/10.5281/zenodo.18369327 | 저장소 https://zenodo.org/records/18369327 의 Description: 4,907개 4분 전기 기록, .mat(t, 선간 RMS 전압, 4개 계통 단상 전류), XLS의 제품 시작정보, 23개 제품 종류, Fluke 1760 | 중요: 실제 Zenodo 화면이 Restricted라고 명시. 대학 포털의 Open access 편집자/CC 표시가 파일 접근 허용을 의미하지 않음. 실제 파일 내 유효전력 채널/압력/변위와 불확도 not found. 메타데이터만 공개 |
| Helwig, Pignanelli, Schütze (2015 데이터 인용, 2018 기탁), UCI Machine Learning Repository, https://doi.org/10.24432/C5CW21 | https://archive.ics.uci.edu/dataset/447/condition%2Bmonitoring%2Bof%2Bhydraulic%2Bsystems 의 Dataset Files 및 Download. 2,205개 60 s 유압 시험 사이클. PS1–PS6 압력 bar/100 Hz, EPS1 모터 동력 W/100 Hz, FS1–FS2 유량 L/min/10 Hz, 온도 1 Hz. 파일 목록 PS1.txt, EPS1.txt 등; 행=사이클, 열=시점; profile.txt 상태 라벨 | CC BY 4.0 공개 파일 목록과 다운로드 링크 확인. 실제 파일 내용/교정 불확도/물리 채널 시간 지연 not found. 램 변위와 실제 판재 없음. 펌프/전기 부분 모델 및 적산 테스트만 가능 |
| Hercík, Svoboda (2023), Data 8(4), 72, https://doi.org/10.3390/data8040072 | 기존 일반 보고서 후보의 일부 공개 하루 PLC 데이터 링크: https://drive.google.com/drive/folders/1D7IIgGiojowqyr2a4Aqt3KmV3e9BPRt3 . 논문 §4.1 동기화/전처리 설명 | 이번에도 파일 직접 검사·독립 유효전력·압력/변위/전력의 완전 동기 및 각 센서 불확도 not found. 기존 후보를 승격하지 않음 |
| Nagel, Schmiele, Ayaz, Hinz, Krimm, Behrens (2026), LUIS, Multi-stage transfer press setup dataset, https://doi.org/10.25835/r9yt5ut7 | https://data.uni-hannover.de/en/dataset/press-set 의 Processed Measurements as HDF5 Files 및 Dataset Format Description.md. 스테이지별 힘·변위와 형상 점군 | 유압 압력 및 전기 유효전력 동기 채널 not found. 성형 일과 형상 검증만 후보 |

**요청한 완전 공개 데이터 판정: not found.** 이번 검색에서는 동일한 실제 판재 성형 스트로크에 대응하는 램 변위·유압 압력·독립적으로 측정한 유효전력, 원시 표/파일, 채널 동기와 계측 불확도를 모두 확인한 데이터는 없었다. UCI는 파일 다운로드 경로 확인에 그쳤고 파일의 수치 자체는 분석하지 않았다. 서로 다른 실험에서 얻은 힘/압력과 전력 기록을 하나의 동기 실험인 것처럼 합성하지 않는다.

### 4.1 전압·전류만 있는 데이터의 검수

2026 Zenodo 등록본의 원본 파일은 제한 상태이고 기술된 열이 RMS 전압 및 전류이다. 이들만으로 불평형·비정현파 구동의 순간 유효전력을 확정할 수 없다. 필요한 물리 정의:

$$
P_{\rm active}(t)=\left\langle\sum_{\ell}u_\ell(t)i_\ell(t)\right\rangle_{\rm meter},\qquad
E_{\rm obs}=\int P_{\rm active}(t)dt .
$$

u [V], i [A]는 적절히 동기화된 전압 및 전류 파형, ℓ은 전기 계통의 적합한 측정소자, 평균은 전력계 시간창. 결선·상수·역률·센서 측정범위를 기록한다. Fluke 1760의 공통 클록 및 전압센서 사양은 참고 근거일 뿐 실제 .mat의 유효전력 정확도를 보증하지 않는다. https://www.fluke.com/en-us/product/electrical-testing/power-quality/1760-basic ; https://zenodo.org/records/18369327 ; https://webstore.iec.ch/en/publication/30065 .

현장에서는 데이터가 PLC에 있다는 사실을 에너지 계측 가능성으로 활용할 수 있지만 검증용 기준계로 승인하려면 독립 계측과 대조가 필요하다. Ford 논문은 새 센서 추가를 피하려는 산업화 방향을 제안한다. https://doi.org/10.1016/j.heliyon.2024.e29432 . 비용이 낮은 모니터링과 물리 검증용 정답지는 목적을 분리해야 한다는 것이 우리 적용 결론이다.

## 5. (e) 현장형 held-out 검증 및 FAT/SAT 계약

다음은 이 보고서가 제안하는 두 독립 검증 계약이다. 실제 실험을 시행하지 않았으며 예측/관측 수치 및 합격 결과는 not found. FAT(공장 인수시험)/SAT(설치 현장 인수시험) 용어는 편의상 사용하고 특정 프레스 계약서의 필수 조항이라고 주장하지 않는다.

### 5.1 M113-P-V01: 공개 유압 부분 회로 검증(실제 판재 검증과 구별)

출처: Helwig, Pignanelli, Schütze, UCI Condition monitoring of hydraulic systems, https://doi.org/10.24432/C5CW21 ; 원본 목록 https://archive.ics.uci.edu/dataset/447/condition%2Bmonitoring%2Bof%2Bhydraulic%2Bsystems .

| 항목 | 사전 등록 내용 |
|---|---|
| 목표 | 펌프/유압 회로 모터 입력 전력 적산 및 운전 조건별 절대 손실 모델. 성형 일/부품 형상 검증 아님 |
| 자료 식별 | 원시 zip 및 추출 파일 해시를 기록. 행 번호를 1-based cycle_id로 지정. 실제 파일 해시 not found |
| 교정 | profile.txt에서 안정상태 및 정상 구성(냉각 100, 밸브 100, 펌프 누설 0, 축압기 130 bar, stable flag 0) 필터. 시간순/행 순서 확인 후 연속 블록 분리, 앞 60% 교정, 다음 20% 모델 선택, 뒤 20% 보류(제안 비율) |
| 입력 | PS1–PS6(t), FS1–FS2(t), 온도 TS1–TS4(t), 초기 상태 및 라벨. 회로도에서 모터가 공급하는 해당 압력차와 유량의 위치를 먼저 확정. 단위와 시간축을 명시하고 EPS1은 보류 입력에서 제외 |
| 대표 보류 | 정상 구성 보류 블록 중 첫 번째 완전한 사이클을 결과 확인 전에 결정. 실제 행 번호 not found |
| 예측 | 독립 회로 위치 확인 후 펌프 ΔpQ + 손실(P0와 운전점 함수)으로 P_hat(t) [W] 및 60 s 에너지 [kJ/cycle] |
| 정답 | 같은 행의 EPS1 모터 동력 수열로 E_obs 계산. 그리드 전력인지 축출력인지 문서/회로 계측 확인 전에는 전기에너지 검증 판정 보류 |
| 보조 스트레스 테스트 | 보류에서 누설/밸브 상태 변화를 따로 평가. 정상 범위 밖 데이터는 정상 정확도 집계에 섞지 않음 |
| 결손 처리 | 변위는 존재하지 않으므로 W_ram 검증 불가. 시간 동기/불확도와 전력 계측 경계 not found → 정식 PASS 금지 |

샘플 적산 예측을 위한 정의: P(t)가 W, 시간 간격 Δt가 s라면 E[kJ]=ΣPΔt/1000(구간 경계와 센서 시간창에 맞춰 수치적분). 압력 100 Hz, 유량 10 Hz 및 온도 1 Hz는 저장소에 명시된 서로 다른 계측 간격이다. 유량 채널의 선형 또는 ZOH 재표본화는 사전 고정하며, 높은 시간 해상도에 대응하는 새 측정정보를 만들어냈다고 보고하지 않는다. 원시파일은 아직 계산하지 않았다.

### 5.2 M113-P-V02: 실제 프레스의 블라인드 에너지 인수시험

실험 설계 제안. 실측 기반 하중과 기계 에너지 계측을 분리하는 ISO 14955-4의 범위, 모터 손실 시험 IEC 60034-2-1, 산업 MSA의 원칙을 차용한다. https://www.iso.org/standard/68764.html ; https://webstore.iec.ch/en/publication/67756 ; https://www.aiag.org/training-and-resources/manuals .

| 단계 | 입력 및 독립 관측 | 목적 |
|---|---|---|
| 0. 설치 검수 | 압력계 기준압/포트, 직접 힘 센서 및 변위 기준점, 전력계 결선, 외부 동기 펄스, 교정성적서 | 데이터에 물리 의미 부여 |
| 1. 빈 사이클 | 고정 금형 구성에서 접근, 복귀, 유휴 레시피별 실제 x(t), p(t), n(t), Q(t), 유온; P_grid(t)는 교정 정답 | 장치별 P0(s), 반환/보조전력 분리 |
| 2. 표준 부하 시험 | 미리 지정한 재현 하중 경로(안전 승인된 부하 장치), 같은 물리 채널, 독립 힘·전력 | 펌프/드라이브 지도 및 손실 교정; 정적/동적 차이 확인 |
| 3. 제품 교정 | 승인된 재료 로트 A, 금형 D, 초기 두께 실측, 안전 승인 레시피 R0 및 R1의 입력 역사, 성형 후 치수 및 품질 | 금형별 힘 응답과 에너지 모델을 고정 |
| 4. 대표 보류 | 다른 생산 로트 B, 동일 금형 D 및 사전 승인한 미사용 R2(교정 범위 내 다른 접근 속도/유지시간/복귀 속도 조합)에서 첫 완전 스트로크와 해당 생산 블록 전체 | 레시피 변경 시 예측력. 전력, 직접 힘, 최종 형상 정답은 평가자만 보유 |
| 5. 전이 별도 시험 | 온도나 금형, 구동 경로 등을 바꾼 사례 | 기존 모델 외삽과 새 모델을 구분 |

입력 계약(조건부 에너지 예측): t[s], phase, 실제 램 변위 x(t)[m], p_A(t),p_B(t),p_supply(t),p_return(t)[Pa], Q_p(t)[m³/s] 또는 n/Vg(t) 및 독립 효율 지도, 초기 온도/축압기/버스 상태, 금형 ID, 재질 및 h0, 홀더력 설정. 이때 압력과 램 위치는 관측 입력이고 이를 예측했다고 보고하지 않는다.

완전 순방향 레시피 예측에서는 같은 사례에서 입력을 PLC 명령 이력, 소재/금형/초기 상태 및 독립 계수로 제한하고 실제 압력·변위·하중도 보류 관측으로 돌린다. 두 테스트 ID를 분리한다.

예측 관측량: W_ram [kJ/stroke], E_import, E_export, E_net [kWh/stroke], E_phase [kJ], P_peak [kW], 필요 시 x(t) [mm], p(t) [bar], 두께 [mm] 및 형상 [mm]. 예측한 부품 품질은 자체 시험 계약을 요구한다. 독립 관측: 로드셀×변위 적산, 주전원 유효전력 적산, 별도 성형 후 계측. 실제 R2 명령 수열, 센서 파일 및 허용 생산 속도: not found(대상 프레스 미지정). 사전 등록 후 실험을 실시하는 계획이며 현실 결과를 발명하지 않는다.

### 5.3 결과 확인 전 허용오차 선택

오차 정의(제안):

$$
e_i=\widehat E_i-E_{{\rm obs},i},\quad
{\rm MAE}=\frac1N\sum_{i=1}^N|e_i|,\quad
{\rm Bias}=\frac1N\sum_{i=1}^N e_i,\quad
{\rm RMSE}=\sqrt{\frac1N\sum_{i=1}^N e_i^2}.
$$

E [kJ/stroke] 또는 [kWh/stroke] 중 하나를 고정, N은 보류 완전 스트로크 수. 상대오차는 E_obs≠0일 때만 100 e_i/E_obs [%]. P_peak 오차의 단위는 kW. 원시 전력 파형 RMSE를 보고할 경우 실제 시간 간격에 대한 가중을 사용한다.

허용값은 모델을 사용할 비용·전력·품질 판단의 허용 오차로부터 정한다. 예: 비용 허용오차 B [원/양품], 전력 단가 c [원/kWh], 스트로크당 고정 양품 수 g [양품/stroke]면

$$
\tau_E=B\,g/c \quad[kWh/stroke].
$$

가상의 B=2원/양품, g=1, c=200원/kWh이면 τ_E=0.010 kWh/stroke=36 kJ/stroke. 예산 선택 방법의 설명일 뿐 실제 한국 공장 요금이나 현장 정확도 요구가 아니다. 피크전력 제한과 기계 안전은 별도 계약이고 평균 에너지가 맞았다는 이유로 초과를 허용하지 않는다. 실제 프로젝트 승인 허용값: not found.

불확도 원칙: JCGM 100:2008 GUM, https://doi.org/10.59161/JCGM100-2008E ; AIAG MSA-4, https://www.aiag.org/training-and-resources/manuals . 센서 벤더 정확도와 전체 계측 불확도를 구분한다. 일차 전파의 예:

$$
u_c^2(E)\simeq \nabla g_E^\mathsf{T}\Sigma_z\nabla g_E,\quad U=k u_c(E).
$$

g_E는 계측량에서 에너지를 얻는 함수, Σ_z는 입력 공분산, U는 확대불확도, k는 포함인자. 센서 스케일, 상 결선, 유량/압력 위치, 변위 영점, 시간 오프셋, 필터 및 구간 경계의 상관을 고려한다. 문헌에 제시된 제품 기본 정확도를 곧바로 U로 쓰지 않는다. 실제 채널별 U 및 공분산은 not found.

사전 판정 계약 제안:

- 평가용 E_obs를 보기 전에 대상 레시피/보류 블록/샘플 제외 규칙, 코드·입력·계수 해시, 시간 동기 방식, 적산법, τ_E 및 피크/품질 기준을 봉인.
- |e_i|+U_val,i ≤ τ_E 이면 보수적 통과. |e_i|−U_val,i > τ_E 이면 실패. 그 밖은 불확정. U_val은 측정과 수치 및 입력/계수 불확도를 중복 없이 합성한 검증 불확도.
- 집단 MAE/Bias와 실패율도 개별 계약에 사전 정의. 같은 연속 스트로크의 잔차를 모두 독립 실험이라고 가정하지 않는다.
- 실패한 모델을 개선하되 이전 보류 데이터는 새 보류로 재사용하지 않는다. 교정 자료로 전환하고 새로운 생산 블록을 봉인한다.
- 기종의 안전 운전 제약을 벗어난 요청, 측정 채널 결손, 센서 불확도가 허용값보다 큰 경우에는 정식 합격이 아니라 out_of_domain 또는 indeterminate로 남긴다.

위 수용 규칙은 본 연구의 보수적 설계이지 ISO/IEC/AIAG가 제시한 프레스 공통 수치가 아니다. 사용자 승인 전에는 제안 상태다.

## 6. 현장과 학술 방법 사이에서 우리 엔진을 어떻게 바꿀 것인가

**현장 제약 1: 설비 용량과 제품 요구량은 별도다.** WorldAutoSteel의 산업 지침은 위치 및 생산속도에 따라 기계식 프레스 가용 힘/에너지가 달라지는 예를 제시한다. 예를 들어 산업 가이드의 HSLA→DP 하중 배율 사례에서는 두께 0.7 mm, 인장강도 433→522 MPa 및 기존 하중 791 kN을 사용한다. 단순 비례로 F2=791×522/433≈954 kN, 보고된 실측 규모 934이다. 가이드 본문의 일부 하중 단위가 MPa로 기재되어 있어 문맥에 따라 kN으로 해석한 것이며 원 참조 시험의 단위 독립 확인은 not found. 상대 오차 약 +2.1%는 이 가이드 숫자로 계산한 비교이지 엄밀한 독립 검증 결과가 아니다. 금형 전체 에너지와 전력은 더더욱 검증되지 않았다. https://ahssinsights.org/forming/press-requirements/press-requirements-ph/

**현장 제약 2: 전용 센서를 늘리기 어렵다.** Ford I3oT 사례의 기존 PLC 활용을 따른다면 우리는 모델을 두 단계로 분리해야 한다. (i) 생산 모니터링은 PLC 또는 대리 신호로 저비용 추정, (ii) 모델 승인에는 추적 가능한 독립 기준 계측. Ford 자료가 제한된다는 점은 해당 사례의 저비용 장점을 부정하는 것이 아니라 외부 재현 검증을 제한한다. https://doi.org/10.1016/j.heliyon.2024.e29432 ; https://www.sciencedirect.com/science/article/pii/S240584402405463X

**현장 제약 3: 숫자를 레버로 연결할 때 실제 장비 옵션을 알아야 한다.** Bosch의 서보유압 상부 램과 회생 쿠션은 구동 아키텍처가 다른 사례다. 기존 밸브 제어 기계의 효율 상수를 30% 개선했다고 처리하는 대신 실제 회생 경로가 존재하는 기종만 허용한다. https://www.boschrexroth.com/en/de/company/press/servo-hydraulic-drive-solution-26752.html

권고 등록 스키마:

| 객체 | 필수 메타데이터(제안) |
|---|---|
| PressAsset | drive_kind, cylinder geometry, pump model/options, drive model, force-vs-position limit, energy-vs-rate limit, pressure/flow/power limits |
| DieMaterialRecipe | die_id, lot/material, measured_h0, lubrication, blankholder, commanded_x/v, hold, return, reference load curve, quality response |
| Calibration | coefficient, numerator/denominator, units, measurement method, device ID, operating window, source URL, date, uncertainty, provenance |
| StrokeTrace | cycle_id, physical timestamps, state, command/measured flags, sensor IDs, W_ram, E_import, E_export, E_phase, part_id |
| Verdict | scope, expected observable, input vs target channels, sealed tolerance, holdout ID, status, version, failure reason |

상태 구분: definition_verified(단위/부호 검증), catalog_seeded(벤더 자료 기반 초기값), calibrated(우리 설비 교정), validated_within_domain(보류 인수시험 합격), out_of_domain, indeterminate. 단순 성형 일 적산 모듈과 부품 상태 모델의 검증 상태를 별도 필드로 둔다.

## 7. 출처와 확인 한계

이번 조사에서 기존 일반 보고서 외에 주요 신규 근거를 확보했다. 특히 Rexroth RE 92050의 구체적인 장치 한계와 P_null/P_max 곡선, Parker PD의 기종·유온·속도별 효율 대표값, IEC 가변속 드라이브 및 전력 모니터링 표준, ASTM 강판 규격, AHSS 산업 지침, Ford의 실제 PLC 운용, 2026 Zenodo의 제한 상태, UCI의 공개 부분 검증 데이터이다.

검색은 hydraulic press energy per stroke, servo-hydraulic deep drawing, AHSS press capacity, ISO/IEC/ASTM press metering, Parker/Rexroth pump performance, pressure sensor/power analyzer accuracy, industrial stamping synchronized raw data, Zenodo/UCI dataset을 조합했다. 제조사 기술자료·공식 표준 소개·산업 가이드·출판사·공개 저장소를 우선했다. 일부 PDF는 본문 추출은 확인했으나 스크린샷은 캐시 오류(특히 Rexroth와 Parker)로 실패했다. 따라서 그래프 판독값은 대략적 후보로만 사용한다. 일부 논문 전체 본문은 접근 제한/브라우저 오류로 출판사 초록과 검색에 노출된 원문 구간을 사용했다. PDF 페이지별 그래프 픽셀 확인, 유료 표준 전문, 제한된 공장 원시 데이터, 공개 UCI 파일의 실제 계산은 수행하지 못했다. 실제 판재 프레스의 독립 계측 불확도, 완전 공개 동기 원시 신호와 held-out 통과 결과: not found. 제안된 적분기, 손실 보간, 상태 스키마 및 사전 인수 계약은 구현 방향이며 실험으로 입증된 보편 규칙이 아니다.

## 8. 최종 권고 매핑 — 이 관점이 우리 사례에서 바꾸는 것

| 적용 결정 | 근거 수준 | 출처 URL |
|---|---|---|
| M113-P01. 성형 일, 설비 EPS, 셀 SEC_good의 분자/분모 분리 | ISO 에너지 평가 및 실공장 계측 | https://www.iso.org/standard/68764.html ; https://doi.org/10.3390/en16196972 |
| M113-P02. 초기 두께는 소재 규격과 실제 로트 계측을 따로 저장 | ASTM/ISO 소재·계측 기준 | https://store.astm.org/a0568_a0568m-25a.html ; https://www.iso.org/standard/77951.html |
| M113-P03. 램 실제 위치, 힘 직접/간접 구분, 센서 및 교정 데이터 계약 | 산업 계측 방법, MSA | https://www.kistler.com/GB/en/force-displacement-measurement/C00000111 ; https://www.aiag.org/training-and-resources/manuals |
| M113-P04. 위치·속도별 하중/가용 에너지/동력의 제약 검사 | 산업 가이드 | https://ahssinsights.org/forming/press-requirements/press-requirements-ph/ |
| M113-P05. 펌프 효율은 기종·압력·회전수·용적·유온별 지도, 낮은 부하는 절대 손실 | 벤더 카탈로그 | https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf ; https://hydraulicsonline.com/wp-content/uploads/2019/07/Parker-P1-PD.pdf |
| M113-P06. 카탈로그 단기 최대압력 및 운전 조건과 검증영역 분리 | 기종별 제조사 사양 | https://www.tdshidrolik.com.tr/assets/datasheets/re92050_2023-06-15.pdf |
| M113-P07. 펌프 축동력과 전동 구동 손실을 구별하고 IEC 손실 지도 활용 | ISO/IEC 표준 범위 | https://www.iso.org/standard/68410.html ; https://webstore.iec.ch/en/publication/67756 ; https://webstore.iec.ch/en/publication/62107 |
| M113-P08. 밸브형과 회생형 쿠션은 별도 경로, 그리드 순/수입/수출 적산 | 벤더 실제 구동 솔루션 | https://www.boschrexroth.com/en/de/company/press/servo-hydraulic-drive-solution-26752.html |
| M113-P09. PLC 모니터링과 독립 인수계측 분리; FS/reading/range 구분 | Ford 실공장 및 계측기 사양 | https://doi.org/10.1016/j.heliyon.2024.e29432 ; https://catalog.hydac.com/item/pressure-transducers/hda-47xx-general-pressure-transducers/907281 ; https://tmi.yokogawa.com/us/solutions/products/power-analyzers/wt5000/ |
| M113-P10. 원시파일 접근 및 채널 완전성 검증 전 공개 데이터 승격 금지 | 접근 제한 저장소, 출판사 가용성 | https://zenodo.org/records/18369327 ; https://www.sciencedirect.com/science/article/pii/S240584402405463X |
| M113-P11. 유압 시험대 데이터는 부분 회로 검증으로만 등록 | 실제 공개 저장소 메타데이터/파일 목록 | https://doi.org/10.24432/C5CW21 ; https://archive.ics.uci.edu/dataset/447/condition%2Bmonitoring%2Bof%2Bhydraulic%2Bsystems |
| M113-P12. 실제 판재의 힘/변위 및 형상 정답지와 전기에너지 정답지 구분 | 공개 실험 자료 | https://doi.org/10.25835/r9yt5ut7 ; https://doi.org/10.18419/DARUS-5589 |
| M113-P13. 빈 사이클/표준 부하 교정 이후 새 레시피 및 로트에서 사전 오차 계약 | ISO 계측 범위, MSA, GUM 기반 제안 | https://www.iso.org/standard/68764.html ; https://www.aiag.org/training-and-resources/manuals ; https://doi.org/10.59161/JCGM100-2008E |
| M113-P14. 공통 에너지 정보 인터페이스에 경계·단위·장비·상태/시간을 포함 | OPC Foundation 정보 모델 | https://reference.opcfoundation.org/specs/OPC-40001-4 |

최종 판정: 장비별 성능곡선과 구간별 원장 모델을 구현 후보로 채택하되, 실제 독립 실험 정확도 승인은 보류한다. 공개 완전 동기 자료가 확보되지 않은 상황에서는 현장 인수시험이 가장 중요한 다음 증거다.
