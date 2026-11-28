---
id: F04-webgpt-practice
question_id: F04
domain: factory-sim
source: webgpt-practice
title: 짧게 끝나는 사건(사람 · 사고 · 차량 오염) — 무엇으로 줄이고 어떻게 재나
origin: AMS 정조준 시험 — 사람 4 · 사고 3 · 차량 2 건은 지금 레버로 활성 시간이 안 줄어듦
---
# F04 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F04 · 현장 실무 · 표준 · 벤더
## 반도체 팹의 짧은 오염 사건: 현장 통제, 계측, 웨이퍼 노출 및 개입 평가

## 1. 조사 범위와 결론

### 1.1 조사 범위

기존의 \`research-loop/results/F04/webgpt.md\` 일반 조사본을 먼저 읽었다. 이 문서는 기존의 학술적 입자 확산·인체 발진 연구를 반복하지 않고, 현장 실무 관점에서 다음 자료를 우선한다.

- ISO 14644, IEST RP, VDI 2083, SEMI, ASTM, JIS, VDA의 운영·시험·계측 표준
- 반도체 업계 단체의 팹 운영 설명과 산업 로드맵
- FOUP·미니환경·OHT·청정실 장비·가운 벤더의 기술자료와 시험성적
- 현장형 지표인 PWP(Particles Per Wafer Pass), monitor wafer, witness plate, equipment suitability
- 공개된 수치가 없는 경우의 명시적 공백

대상 사건은 다음과 같다.

1. 사람이 청정실을 통과하거나 작업 동작을 하는 짧은 사건
2. 액체 유출·파손·사고 등으로 오염원이 생기는 사건
3. 바닥 카트, 컨베이어, 로봇, AMHS/OHT 차량이 지나가는 사건

질문에 주어진 시뮬레이터의 12단계 반도체 공정에서, 이 사건들은 장비 고장처럼 유지보수로 사건 자체의 지속시간을 줄이는 문제와 다르다. 사건은 몇 틱 만에 자연 종료될 수 있다. 그렇더라도 오염원이 웨이퍼에 전달되는 양, 웨이퍼가 오염 플룸에 노출되는 시간, 표면에 침착되는 입자 수는 제어할 수 있다.

### 1.2 핵심 결론

**실제 팹의 목표는 사람·카트·사고가 지나간 시간을 줄이는 것만이 아니라, 그 사건이 발생시킨 오염이 노출된 웨이퍼에 도달하고 침착되는 것을 줄이는 것이다.**

따라서 시뮬레이터에서 다음 세 가지를 별도 상태로 관리해야 한다.

- **발생원(Source):** 사람·가운·바퀴·레일·마찰부·액체 유출에서 시간에 따라 얼마나 많은 오염이 나오는가
- **전달경로(Transport):** 국소 공기 흐름, 구역 압력, 문·에어록, FOUP, 미니환경을 거쳐 웨이퍼 위치에 얼마나 전달되는가
- **제품 노출(Product exposure):** 웨이퍼가 실제로 노출된 시간과 위치, 표면 침착량, 후속 검사에서 검출된 입자 및 결함 수

표준·벤더 자료가 뒷받침하는 현장 접근은 다음과 같다.

1. ISO 14644-5:2025의 운영관리 프로그램(OCP), IEST RP-CC041의 중단·복구 계획, IEST RP-CC018.6의 청소·제염·복구 절차를 운영 체계의 기본으로 둔다.  
   출처: [ISO 14644-5:2025](https://www.iso.org/standard/88599.html), [IEST-RP-CC041](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC041), [IEST-RP-CC018.6](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018)

2. 사람과 가운은 사람의 활동 강도와 가운의 상태를 함께 관리한다. 반도체 청정실의 2024년 직접 측정 연구는 0.5 µm 이상 입자의 발생량이 활동에 따라 크게 달라짐을 보여준다.  
   출처: Endo, Sasaki & Fukumori (2024), *Earozoru Kenkyu*, 39(4), 270–276, [DOI 10.11203/jar.39.270](https://doi.org/10.11203/jar.39.270)

3. 카트·로봇·운반장치의 입자 발생량은 일반적인 “차량 1대당 발생량”을 가정하지 말고, JIS B 9926의 움직이는 기구 발진 시험 원칙과 ISO 14644-14:2026의 장비 적합성 평가를 이용해 실제 속도·하중·동작 조건에서 측정한다. 공개된 AMHS/OHT 차량별 particles/pass 계수는 찾지 못했다.  
   출처: [JIS B 9926:1991 미리보기](https://www.normsplash.com/Samples/JIS/135926792/JIS-B-9926-1991-en.pdf), [ISO 14644-14:2026](https://www.iso.org/standard/91615.html)

4. 공기 중 농도가 기준으로 돌아오는 시간만으로 웨이퍼 오염을 판정하지 않는다. ISO 14644-17:2021은 취약 표면의 입자 침착률(PDR)을 별도로 측정하고, 그 피크를 작업 활동과 연결하도록 한다.  
   출처: [ISO 14644-17:2021](https://www.iso.org/standard/70606.html)

5. 개입 점수는 사건 지속시간보다 사건률, 입자 크기별 노출 적분, 표면 침착, PWP, 예상 수율 손실을 우선한다. PWP는 입자 추가량이지 수율 그 자체가 아니다.  
   출처: [SEMI Compilation of Terms 2024](https://www.semi.org/sites/semi.org/files/2024-07/CompilationTerms0624.pdf), [IRDS 2024 Yield Enhancement](https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf)

---

## 2. 현장에서 사용하는 표준과 가이드

### 2.1 ISO 14644 계열

| 표준 | 현장 적용 | 이 조사에서 중요한 점 |
|---|---|---|
| ISO 14644-1:2015 | 공기 중 입자 농도에 따른 청정도 분류 | 청정실 등급은 공기 중 입자 농도 분류이지, 특정 웨이퍼의 표면 침착량이나 수율 보증이 아니다. [ISO](https://www.iso.org/standard/53394.html) |
| ISO 14644-2:2015 | 공기 중 입자 농도와 관련된 성능 모니터링 | 위험과 공정 특성에 따라 모니터링 계획을 수립한다. 한 지점의 평균 농도만으로 국소 사건을 놓치지 않도록 위치·시간·상태를 정해야 한다. [ISO](https://www.iso.org/standard/53393.html) |
| ISO 14644-3:2019 | 청정실 시험 방법 | 회복시험(recovery test)을 제공하지만, 단방향 기류(UDAF)에 일반적인 혼합실 회복시험을 그대로 적용하지 말아야 한다. [ISO](https://www.iso.org/standard/14644-3) |
| ISO 14644-4:2022 | 설계·시공·시운전 | 공기 교환 횟수만을 목표로 삼기보다 오염원 강도, 목표 농도, 환기 효율을 연결한다. [ISO](https://www.iso.org/standard/72379.html) |
| ISO 14644-5:2025 | 운영관리 프로그램(OCP) | 인원, 자재, 장비, 청소, 유지보수, 운영 중단과 재가동을 운영관리 체계 안에 둔다. [ISO](https://www.iso.org/standard/88599.html) |
| ISO 14644-7:2004 | 격리·분리 장치(separative devices) | 미니환경 등 분리 장치의 설계·운영 맥락을 제공한다. [ISO](https://www.iso.org/standard/14644-7) |
| ISO 14644-8:2022 | 공기 중 화학 오염도(ACC) | 액체 유출이 입자뿐 아니라 휘발성·반휘발성 화학 오염을 발생시키는 경우 입자 계수와 별도로 평가한다. [ISO](https://www.iso.org/standard/14644-8) |
| ISO 14644-10:2022 | 표면 화학 오염도 | 바닥·장비·웨이퍼 주변 표면의 화학 잔류물을 입자 수와 별도 측정한다. [ISO](https://www.iso.org/standard/14644-10) |
| ISO 14644-13:2026 | 입자·화학 오염의 정의된 수준까지 표면 세정 | 사고 후 표면을 다시 사용할 수 있는지 검증하는 데 관련된다. [ISO](https://www.iso.org/standard/91614.html) |
| ISO 14644-14:2026 | 공기 중 입자 농도 기준 장비 사용 적합성 | 장비·로봇·운반·취급 장비를 청정실에 투입하기 전 적합성을 평가하는 기준이다. JIS B 9926 및 VDI 2083-9.1 같은 장비 발진·적합성 자료와 연결된다. [ISO](https://www.iso.org/standard/91615.html) |
| ISO 14644-15:2026 | 공기 중 화학 농도 기준 장비·자재 적합성 | 장비나 자재에서 나오는 화학 오염을 입자와 구분해 평가한다. [ISO](https://www.iso.org/standard/91616.html) |
| ISO 14644-17:2021 | 입자 침착률(PDR) 적용 | 취약 표면의 침착 위험을 측정하고, 허용 가능한 침착률을 위험평가로 정한다. [ISO](https://www.iso.org/standard/70606.html) |
| ISO 14644-18:2023 | 소모품 적합성 평가 | 와이퍼·장갑·포장재 등 소모품을 청정실 사용에 적합한지 평가하는 맥락이다. [ISO](https://www.iso.org/standard/82079.html) |

중요한 구분:

- ISO 14644-1의 공기 청정도 등급은 공기 중 입자 농도에 대한 분류다. 웨이퍼 표면의 입자 침착률이나 전기적 결함률을 직접 분류하지 않는다.
- ISO 14644-17은 표면 침착률을 다루지만, 표준 자체가 청정실을 PDR 등급으로 분류하지는 않는다.
- ISO 14644-14는 장비의 청정실 적합성 평가다. 모든 장비의 입자 총발생량을 particles/pass로 자동 산출하는 수율 모델은 아니다.
- ISO 14644-5:2025는 운영관리 체계의 표준이며, 사람의 이동속도나 사고 대응시간을 모든 팹에 공통으로 적용할 단일 숫자로 정하지 않는다.

### 2.2 IEST 권고실무

| 문서 | 현장 적용 |
|---|---|
| IEST-RP-CC003.5, Garment System Considerations (2023) | 가운 시스템 선택, 시험, 세탁·유지관리, 수명관리. 가운을 단순한 의복이 아니라 관리 대상 오염원으로 취급한다. [IEST](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003) |
| IEST-RP-CC018.6, Cleanroom Cleaning and Sanitization (2026) | 청소·제염 절차, 청소 도구·장비, 오염 사건 이후의 청소와 복구 계획. [IEST](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018) |
| IEST-RP-CC041, Planning for Recovery from Disruption (2022) | 계획·비계획 중단 후 청정실을 복구하기 위한 계획, 역할, 절차, 훈련. [IEST](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC041) |
| IEST-RP-CC053.1, Considerations for Robotics and Automation (2024) | 로봇·자동화 장비의 청정실 적용. 다만 운반 시스템과 엘리베이터 시스템은 범위에서 제외되므로 AMHS 전체를 이 문서만으로 평가하면 안 된다. [IEST](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC053) |

IEST RP는 현장 권고실무이지 모든 국가에서 자동으로 법적 강제력을 갖는 규정은 아니다. 실제 팹에서는 사내 오염관리 절차, 구매 사양, 장비 승인 기준, 고객 감사 기준과 함께 사용한다.

### 2.3 VDI 2083, SEMI, ASTM, JIS, VDA

| 표준·가이드 | 적용 및 주의점 |
|---|---|
| VDI 2083 Blatt 15:2026-09, Personnel at the Clean Workplace | 작업자와 청정 작업장의 관계를 다루는 최신 독일 청정실 가이드다. [VDI](https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-15-cleanroom-technology-personnel-at-the-clean-workplace) |
| VDI 2083 Blatt 16.2:2021, Mini-environments | 미니환경과 분리 장치의 청정실 적용을 다룬다. [VDI](https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-16-2-cleanroom-technology-mini-environments) |
| VDI 2083 Blatt 9.1 | 장비의 청정실 적합성과 요구 청정도에 대한 호환성 평가. [VDI](https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-9-1-cleanroom-technology-compatibility-with-required-cleanliness-and-surface-cleanliness) |
| VDI 2083 Blatt 9.2 | 청정실 소모품의 적합성. [VDI](https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-9-2-cleanroom-technology-consumables-in-the-cleanroom) |
| SEMI E78-0222 | 반도체 장비에서 정전기 방전(ESD)과 정전기 흡인(ESA)을 평가·관리하는 가이드. 정전기는 입자 발생과 별개로 입자 부착을 촉진할 수 있다. [SEMI](https://store-us.semi.org/products/e07800-semi-e78-guide-to-assess-and-control-electrostatic-discharge-esd-and-electrostatic-attraction-esa-for-equipment) |
| SEMI E129-0912 | 반도체 제조시설 전체의 정전기 전하 평가·관리 가이드. [SEMI](https://store-us.semi.org/products/e12900-semi-e129-guide-to-assess-and-control-electrostatic-charge-in-a-semiconductor-manufacturing-facility) |
| SEMI E146-0311 | 미니환경에서 발생하는 입자 오염을 웨이퍼 표면에서 판정하는 시험 방법. SEMI 목록에서 비활성(inactive) 상태로 표시되지만, 여전히 사용 가능한 문서로 표기된다. 현행 의무 표준으로 오인하지 말고 시험 프로토콜 참고자료로 사용한다. [SEMI](https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments) |
| SEMI S2-0724 | 반도체 제조장비의 환경·보건·안전 가이드. 화학물질·배기·장비 위험을 다루지만, 공장 바닥의 모든 유출 사고에 대한 단일 대응시간을 정하는 문서는 아니다. [SEMI](https://store-us.semi.org/products/s00200-semi-s2-environmental-health-and-safety-guideline-for-semiconductor-manufacturing-equipment) |
| SEMI S12-0211E | 제조장비 제염(decontamination) 가이드. 장비 정비·해체·이전 등 장비 제염에 관련되며, 시설 전체의 모든 유출 대응 절차를 대체하지 않는다. [SEMI](https://store-us.semi.org/products/s01200-semi-s12-environmental-health-and-safety-guideline-for-manufacturing-equipment-decontamination) |
| ASTM F50-21 | 공기 중 입자의 연속 크기분포·개수 측정. 약 0.01–5.0 µm 범위의 단일입자 계수기를 사용한 근실시간 계측을 다룬다. [ASTM](https://store.astm.org/f0050-21.html) |
| ASTM E2088-06(2021) | witness surface를 선택·준비·노출·분석해 입자 침착을 측정하는 실무. [ASTM](https://store.astm.org/e2088-06r21.html) |
| ASTM F51/F51M-20 | 가운 원단 안팎의 분리 가능한 5 µm 이상 입자를 측정한다. 0.1–0.5 µm의 공기 중 발진을 직접 측정하는 방법은 아니다. [ASTM](https://store.astm.org/f0051_f0051m-20.html) |
| JIS B 9926:1991 | 움직이는 기구의 먼지 발생 시험. 생산 장비, 측정 장비, 로봇, 운반장치 등 움직이는 메커니즘을 대상으로 한다. [표준 미리보기](https://www.normsplash.com/Samples/JIS/135926792/JIS-B-9926-1991-en.pdf) |
| VDA 19.1:2026 | 자동차 기능부품의 기술적 청정도, 즉 부품 표면에 남은 입자 오염을 추출·분석하는 방법. 카트의 분리 가능한 바퀴·부품을 검사하는 보조법으로 참고할 수 있지만, 공기 중 발진률 시험을 대체하지 않는다. [VDA QMC](https://www.vda-qmc.de/en/quality-management/vda-volume-19-1-technical-cleanliness/) |

**현장 해석:** ISO/IEST는 운영·시험·관리 체계를 제공하고, SEMI는 반도체 장비·미니환경·정전기·PWP 같은 구체적 인터페이스를 보완한다. JIS B 9926은 움직이는 메커니즘 자체의 발진량을 측정하는 데 특히 직접적이다. VDA 19.1은 표면에 남은 오염을 분석하는 보조 방법이다.

---

## 3. 사람·가운·이동 동작의 입자 발생량

### 3.1 반도체 청정실 작업자 직접 측정

Endo, Sasaki & Fukumori (2024), 「Study on Human Particle Generation and Motion Analysis during Operation in Clean Room」, *Earozoru Kenkyu*, 39(4), 270–276, DOI 10.11203/jar.39.270은 반도체 제조 청정실 작업을 대상으로 작업자의 움직임과 입자 발생을 함께 측정했다. 저자들은 광학 모션캡처로 동작 강도를 계측하고, 신체 유래 입자와 호흡 유래 입자를 구분해 평가했다. [원문 PDF](https://www.jstage.jst.go.jp/article/jar/39/4/39_390408/_pdf/-char/ja)

시험 조건과 해석:

- 피험자: 8명
- 청정 환경: 논문에 기재된 Class 1000 청정 부스
- 측정 입자: 0.5 µm 이상
- 신체 유래 입자와 호흡 유래 입자를 분리
- 정지, 팔 상하 운동, 제자리걸음 등 동작 조건을 바꿔 측정
- 개인별 차이가 크므로 범위는 평균적인 작업자 한 명의 고정 발생률이 아니다.

논문 Table 3의 총 입자 발생량을 작업 조건별로 정리하면 다음과 같다.

| 활동 | 동작 조건 | 총 발생량 범위 |
|---|---|---:|
| 정지 | 휴식 상태 | 383–5,842 particles/min |
| 팔 움직임 | 45° 상하, 30회/min | 2,232–41,036 particles/min |
| 팔 움직임 | 45° 상하, 40회/min | 4,676–21,287 particles/min |
| 팔 움직임 | 90° 상하, 30회/min | 6,848–49,062 particles/min |
| 팔 움직임 | 90° 상하, 40회/min | 9,017–70,879 particles/min |
| 제자리걸음 | 15 cm 높이, 30회/min | 1,768–50,308 particles/min |
| 제자리걸음 | 15 cm 높이, 60회/min | 4,575–114,691 particles/min |
| 제자리걸음 | 15 cm 높이, 90회/min | 5,332–257,830 particles/min |

해석:

- 같은 작업자라도 동작이 커지고 빨라질수록 발생량이 커질 수 있다.
- 개인별 편차가 커서 “사람 1명 = 일정한 particles/min”으로 고정하면 현장 차이를 놓친다.
- 이 연구의 계측 범위는 0.5 µm 이상이다. 이 숫자를 0.1 µm 미만의 나노입자 발생률로 외삽해서는 안 된다.
- 이 수치는 특정 실험 조건의 발생률이며, 웨이퍼에 실제 침착된 수가 아니다. 웨이퍼 노출량을 계산하려면 전달·침착 모델이 추가로 필요하다.

시뮬레이터 적용 시 최소한 다음 상태를 구분한다.

- 작업자 수
- 동작 유형(정지, 보행, 팔 동작, 굽힘, 물건 취급)
- 동작 강도(예: 회/분 또는 속도·가속도)
- 가운 종류와 상태
- 신체/호흡/가운 유래 발생원
- 웨이퍼가 열려 있는지, FOUP 안에 있는지, 공정 챔버 안에 있는지

### 3.2 가운 형태와 세탁 수명

Meng, Shiue, Wang, Liu, Jia & Leggett (2024), “Particle and bacterial colony emissions from garments and humans in pharmaceutical cleanrooms”, *Journal of Building Engineering*, Volume 97, 15 November 2024는 제약 청정실에서 통합형(integrated) 가운과 분리형(split) 가운, 움직임, 세탁 횟수를 바꿔 body-box로 입자·미생물 발생량을 측정했다. [논문](https://www.sciencedirect.com/science/article/pii/S2352710224023970)

보고된 결과:

- 분리형 가운의 0.5 µm 입자 발생률은 통합형보다 약 2.0–3.5배 높았다.
- 5.0 µm 입자 발생률은 약 7.0–22.7배 높았다.
- 100회 세탁한 분리형 가운을 착용하고 무릎 굽힘을 할 때 최대 발생률은 0.5 µm에서 654,603 P/min, 5.0 µm에서 27,185 P/min이었다.
- 이 연구에서 가운 자체의 기여는 사람 전체 발생량의 최대 3.89%였으며, 주요 발생 요인은 작업자 움직임이었다.

주의:

- 제약 청정실 연구이므로 반도체 팹의 가운·세탁·작업 조건에 그대로 대입하면 안 된다.
- 그러나 가운 형태, 활동, 세탁 수명을 함께 관리해야 한다는 근거로는 유용하다.
- 위 2.0–3.5배 및 7.0–22.7배는 이 연구의 특정 실험에서 나온 결과이지 모든 가운에 적용되는 보편 계수는 아니다.

### 3.3 가운을 실제로 어떻게 시험하는가

현장에서는 가운 원단 자체와 사람이 가운을 입고 움직일 때의 발진을 구분한다.

| 시험 | 무엇을 측정하는가 | 한계 |
|---|---|---|
| Helmke drum 계열 시험 | 가운을 회전·마찰시켜 원단에서 떨어지는 입자 | 실제 사람의 움직임·호흡·작업 동작을 완전히 재현하지 않는다. |
| Body-box 시험 | 가운을 착용한 사람의 전체 발생량 | 사람별 차이, 동작, 시험실 체적과 환기 조건을 기록해야 한다. |
| ASTM F51/F51M-20 | 가운 원단에 붙어 있거나 원단에서 떨어질 수 있는 5 µm 이상 입자 | 0.1–0.5 µm 공기 중 발진 평가에는 충분하지 않다. |
| ASTM F50-21 | 공기 중 입자의 연속 크기·개수 계측 | 샘플 위치, 시간, 프로브, 입자 굴절률·형상과 계측기 교정에 따라 결과가 달라진다. |

[IEST-RP-CC003.5](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003), [ASTM F51/F51M-20](https://store.astm.org/f0051_f0051m-20.html), [ASTM F50-21](https://store.astm.org/f0050-21.html)

IEST-RP-CC003.5는 가운 시스템 선택과 관리의 실무 기준이다. 다만 공개된 요약 자료만으로 현재 판의 모든 가운 등급별 정량 허용값을 확인하지 못했다. 따라서 **현행 IEST-RP-CC003.5의 정확한 수치별 가운 합격 한계는 공개 자료에서 not found**로 둔다. 과거 판의 Helmke 분류표를 현재 판의 의무 한계로 간주하지 않는다.

### 3.4 현장 레버: 가운·동작·출입

권고되는 관리 항목은 다음과 같다.

1. 가운의 재질·구조·세탁·멸균·수명·수선 이력을 관리한다.
2. 가운 교체 기준을 세탁 횟수만으로 결정하지 않고, 정기적인 입자 시험과 손상 검사에 연결한다.
3. 후드·장갑·부츠·소매·발목의 연결부와 노출 부위를 확인한다.
4. 착의·탈의 절차를 표준화하고, 청정 구역 안에서 불필요한 옷 조정·몸 긁기·빠른 동작을 줄인다.
5. 작업 동작의 강도를 줄이는 것이 가능한 경우, 작업 위치·도구 배치·작업 순서를 바꾼다.
6. 사람의 출입 경로와 자재·제품 이동 경로를 분리하거나 교차를 최소화한다.
7. 청정도가 높은 공정 구역의 접근 권한을 제한하고, 작업·정비·사고 대응 인원을 구분한다.

이러한 항목은 ISO 14644-5:2025, VDI 2083 Blatt 15:2026, IEST-RP-CC003.5의 운영·인원·가운 관리 맥락과 일치한다. [ISO 14644-5](https://www.iso.org/standard/88599.html), [VDI 2083 Blatt 15](https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-15-cleanroom-technology-personnel-at-the-clean-workplace), [IEST CC003.5](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003)

**이동속도 제한의 정량값:** 공개된 ISO·IEST·VDI 자료에서 모든 반도체 팹에 적용할 단일 최대 보행속도(m/s)는 찾지 못했다. 따라서 시뮬레이터에 “0.5 m/s 이하” 같은 보편 제한을 임의로 넣지 않는다. Endo et al.의 동작 강도(회/분)처럼 측정된 활동 단위로 초기 발생률을 설정하고, 실제 팹의 동작·가운·기류 조건으로 보정한다.

---

## 4. 카트·로봇·AMHS/OHT의 입자 발생과 현장 시험

### 4.1 장비 적합성 평가와 움직이는 기구 발진 시험

ISO 14644-14:2026은 공기 중 입자 농도를 기준으로 장비가 청정실에 적합한지 평가한다. 이 표준의 장비 범위에는 제조 장비뿐 아니라 취급·운반 장비가 관련된다. 장비 적합성 평가와 별도로, 움직이는 메커니즘에서 입자가 얼마나 발생하는지를 측정하는 시험 방법이 필요하다. [ISO 14644-14:2026](https://www.iso.org/standard/91615.html)

JIS B 9926:1991은 움직이는 기구의 발진 시험을 다루며, 생산장비·측정장비·로봇·운반장치가 적용 대상에 포함된다. 시험은 움직이는 메커니즘을 실제 사용에 가까운 조건으로 작동시키고, 배경 입자와 작동 중 입자를 비교하는 방식이다. [JIS B 9926:1991 미리보기](https://www.normsplash.com/Samples/JIS/135926792/JIS-B-9926-1991-en.pdf)

시뮬레이터용 발생률 환산식은 다음처럼 둘 수 있다.

\[
G_d = (C_{\mathrm{on},d}-C_{\mathrm{bg},d})Q
\]

기호와 단위:

- \(G_d\): 크기 구간 \(d\)의 입자 발생률, particles/min
- \(C_{\mathrm{on},d}\): 장비 작동 중 크기 구간 \(d\)의 측정 농도, particles/m³
- \(C_{\mathrm{bg},d}\): 장비 정지 또는 배경 상태의 농도, particles/m³
- \(Q\): 시험 챔버의 대표 배기·포집 유량, m³/min

이 식은 배경 농도 대비 초과 농도에 시험 유량을 곱해 발생률로 환산하는 물질수지식이다. 실제 JIS 시험의 챔버 구성·시료 위치·유량 정의와 계측 절차를 먼저 확인해야 하며, 입자계수기의 샘플링 유량을 챔버 전체 유량과 혼동하면 안 된다.

운반장치 시험에서 기록해야 할 조건:

- 무부하·정격하중·최대하중
- 이동속도와 가속도
- 직진·회전·정지·출발·제동
- 바퀴·레일·베어링·벨트·케이블 체인·브레이크
- 새 장비와 마모·에이징 후 장비
- 바닥 재질과 청소 상태
- 샘플링 위치(바퀴·레일 주변, 장비 하류, 웨이퍼 높이)
- 입자 크기별 농도와 발생률

### 4.2 공개된 장비 시험 수치

Montech의 청정실 컨베이어 시험 자료는 Fraunhofer IPA의 청정실 적합성 시험을 근거로 한다.

- TB30R/TB40R 컨베이어는 15 m/min 및 30 m/min 조건에서 ISO Class 5 적합성으로 제시됐다.
- 이전 모델은 15 m/min에서 Class 5, 30 m/min에서 Class 6으로 제시됐다.
- 이 수치는 특정 컨베이어 모델과 시험 조건의 청정실 등급 결과다. particles/min 또는 particles/pass로 환산할 수 있는 공개 원자료는 아니다.

출처: [Montech TB30R/TB40R 청정실 컨베이어 시험자료](https://montech.com/app/uploads/sites/3/2026/04/Cleanroom_conveyor_-TB30R_TB40R_K-100015_0426_US-EN.pdf)

**현장 해석:** 속도가 높아지면 반드시 특정 비율만큼 발진이 증가한다고 가정할 수 없다. 장비 구조·마찰부·윤활·바퀴·레일·에이징 상태에 따라 결과가 다르므로 속도별 장비 적합성 시험이 필요하다.

### 4.3 AMHS/OHT에서 사용하는 설계 레버

반도체 팹의 FOUP 운송은 바닥을 이동하는 일반 카트와 구별해야 한다. 300 mm 팹에서는 웨이퍼를 FOUP에 넣고, 자동 반송 시스템과 로봇·미니환경을 이용해 공정 장비 사이를 이동시키는 방식이 사용된다. Semiconductor Industry Association의 업계 자료는 300 mm 팹의 FOUP·로봇·자동 반송·미니환경 사용을 설명한다. [SIA 업계 자료](https://www.semiconductors.org/)

Daifuku의 반도체용 OHT/AMHS 자료에서는 다음 설계 방향을 제시한다.

- 천장 레일 기반 FOUP 반송
- 마찰 분진을 줄이는 구동·전력 공급 구조
- 저발진 바퀴와 재료 선택
- 운송 중 FOUP의 보호와 자동화

출처: [Daifuku Semiconductor Cleanroom Material Handling](https://www.daifuku.com/solution/industry/semiconductor/)

이러한 벤더 자료는 실제 설계 레버가 존재한다는 증거이지만, 특정 OHT 차량의 입자 발생률이나 웨이퍼당 particles/pass를 공개하지 않는다. **Daifuku OHT의 차량 1대당 정량 발진률은 공개 자료에서 not found**다.

IEST-RP-CC053.1은 로봇·자동화 장비를 다루지만 운반 시스템과 엘리베이터 시스템을 범위에서 제외한다. 따라서 OHT/AMHS는 IEST 로봇 권고실무만으로 끝내지 말고 ISO 14644-14, JIS B 9926, SEMI E146의 미니환경·웨이퍼 오염 시험과 연결해야 한다. [IEST-RP-CC053.1](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC053)

### 4.4 운반장치의 표면 오염

카트의 바퀴·프레임·트레이·운반 부품 표면에 입자가 남는 문제는 공기 중 발진과 다른 계측 문제다.

VDA 19.1:2026은 자동차 기능부품의 기술적 청정도를 추출·분석하는 방법을 제공한다. 이 접근은 카트에서 분리 가능한 부품의 표면 오염을 분석하는 보조 방법으로 참고할 수 있다. 그러나 추출된 입자 수를 곧바로 공기 중 particles/min으로 바꾸면 안 된다. [VDA 19.1](https://www.vda-qmc.de/en/quality-management/vda-volume-19-1-technical-cleanliness/)

### 4.5 운반장치에 대한 결론

- 공개된 팹 전체의 OHT·AGV·카트별 입자 발생 계수는 not found.
- JIS B 9926은 실제 움직임을 재현해 발생률을 시험하는 방법으로 가장 직접적이다.
- ISO 14644-14는 청정실에 장비를 투입할 수 있는지 평가하는 기준이다.
- 컨베이어의 ISO Class 5 시험 결과는 장비 적합성의 예이지, 특정 차량의 particles/pass 데이터가 아니다.
- 시뮬레이터에서는 운반장치 종류별 고정 숫자보다 속도·하중·가속도·회전·마모·바닥 상태를 입력으로 하는 발생률 함수를 사용한다.

---

## 5. 현장의 주요 개입 레버와 측정 가능한 효과

### 5.1 가운과 작업자 동작

| 레버 | 실제 운영 | 측정 지표 | 공개된 효과 크기 |
|---|---|---|---|
| 가운 형태 | 통합형·분리형 구조, 후드·장갑·부츠 결합 | Helmke, body-box, 공기 중 크기별 입자 | 제약 청정실 연구에서 분리형 가운은 통합형보다 0.5 µm 2.0–3.5배, 5.0 µm 7.0–22.7배 높았음. 반도체 팹에 그대로 적용 불가. [Meng et al. 2024](https://www.sciencedirect.com/science/article/pii/S2352710224023970) |
| 세탁·수명 | 세탁·멸균·수선·보관 이력 관리 | 세탁 횟수, 가운 시험 결과, 손상률 | 100회 세탁된 분리형 가운의 특정 동작에서 최대 654,603 P/min(0.5 µm) 사례가 보고됨. [Meng et al. 2024](https://www.sciencedirect.com/science/article/pii/S2352710224023970) |
| 동작 강도 | 빠른 보행·큰 동작·불필요한 작업 감소 | 동작 유형·회/분·공기 중 입자 | 반도체 청정실 연구에서 15 cm 제자리걸음 90회/min 조건의 총 발생량이 5,332–257,830 P/min. [Endo et al. 2024](https://doi.org/10.11203/jar.39.270) |
| 출입·착의 | 출입구·에어록·착의 절차, 접근 권한 | 출입 횟수, 체류시간, 작업자 위치 | 공통적인 정량 감소율은 not found. ISO 14644-5와 VDI 2083 Blatt 15가 운영관리 근거. |

실무적 결론은 “가운만 바꾸면 된다”가 아니다. 가운 설계·수명·작업자 동작을 함께 관리해야 한다. 사람의 발생량이 가운 자체보다 활동에 더 크게 좌우된 사례도 보고됐다. 다만 그 비율은 제약 청정실 연구 결과이므로 반도체 팹의 고정 계수로 사용하지 않는다.

### 5.2 교통 동선과 제한구역

현장에서는 다음을 운영 절차와 레이아웃으로 관리한다.

- 사람의 출입 경로와 자재·제품 이동 경로를 가능한 한 분리
- 고청정 구역과 일반 통로 사이의 출입 통제
- 정비·청소·사고 대응 인원의 임시 접근권한
- 웨이퍼가 열려 있는 공정 구역 근처의 불필요한 이동 제한
- FOUP를 닫은 상태로 자동 반송하고, 장비 인터페이스에서만 웨이퍼를 노출
- 운반장치의 회전·정지·대기 위치를 웨이퍼 노출 위치와 분리

ISO 14644-5:2025는 운영관리 프로그램의 일부로 인원·자재·장비·청소·유지보수·운영 상태를 관리하도록 한다. SIA의 300 mm 팹 설명은 FOUP·로봇·자동 반송이 수작업 이동을 줄이는 운영 방식임을 보여준다. [ISO 14644-5](https://www.iso.org/standard/88599.html), [SIA](https://www.semiconductors.org/)

**동선 분리의 공개된 보편 감소율:** 특정 팹의 실제 동선 재설계 전후로 입자 침착 또는 PWP가 몇 % 감소했는지 공개된 수치는 not found. 따라서 시뮬레이터에서는 “동선 분리 = 30% 감소” 같은 상수를 임의로 넣지 않는다. 동선별 이벤트 빈도와 웨이퍼 노출 위치를 별도 모델링한다.

### 5.3 공기 흐름과 환기

ISO 14644-4:2022는 공기 교환 횟수(ACH)를 독립된 보편 목표로 두기보다, 오염원 강도와 목표 농도, 환기 효율을 연결하는 설계 접근을 제공한다.

비단방향 기류(non-UDAF)의 단순 설계 관계를 다음처럼 표현할 수 있다.

\[
Q = \frac{S}{C \varepsilon}
\]

- \(Q\): 필요한 공급 공기량, m³/s
- \(S\): 오염원 발생률, 입자 수/s 또는 해당 오염물질의 질량/s
- \(C\): 허용 가능한 농도 또는 배경 대비 농도, particles/m³
- \(\varepsilon\): 환기 효율(ventilation effectiveness), 무차원

이 식은 “공기량을 늘리면 무조건 해결”이 아니라 오염원과 목표 농도, 실제 제거 효율을 연결한다. ISO 14644-4:2022의 비단방향 기류 예제는 특정 조건에서 18.4 h⁻¹을 산출하지만, 이는 모든 ISO 등급이나 반도체 팹의 일반 설계값이 아니다. [ISO 14644-4:2022](https://www.iso.org/standard/72379.html)

SIA의 업계 자료는 300 mm 팹의 환기·재순환 규모를 설명하며, 특정 전형적 사례에서 실내 공기 체적을 약 7분마다 교체하고, ULPA 필터를 통한 재순환은 약 0.64분마다 한 번 이뤄지는 것으로 기술한다.

환산하면:

- 7분마다 전체 공기 체적 교체: 약 \(60/7=8.6\) h⁻¹
- 0.64분마다 ULPA 재순환: 약 \(60/0.64=93.75\) 회/h

이 두 수치는 같은 의미의 ACH가 아니다. 외기·신선 공기 교체와 필터를 통한 재순환 회전은 구분해야 한다. 이 자료는 특정 300 mm 팹 운영 설명이며, 2026년 모든 팹의 설계 기준이 아니다. [SIA 업계 자료](https://www.semiconductors.org/)

다른 산업의 실측 사례도 ACH의 보편화를 경계하게 한다. Behrens, Schaefer, Keck & Runkel (2021/2022), “Effects of different air change rates on cleanroom ‘in operation’ status”, *Drug Development and Industrial Pharmacy*, 47(10), 1643–1655, DOI 10.1080/03639045.2022.2043352는 제약 ISO 8/Class C 청정실에서 4개 ACH 조건을 비교했고, 그 실험 조건에서는 20 h⁻¹이 필수적이지 않고 10 h⁻¹로 요구 공기 품질을 충족할 수 있다고 보고했다. 이 결과는 제약 청정실 실험이므로 반도체 UDAF 구역에 그대로 옮길 수 없다. [논문](https://doi.org/10.1080/03639045.2022.2043352)

**현장 권고:** 시뮬레이터의 환기 레버는 단순 ACH 값 하나가 아니라, 구역별 공급량·재순환량·환기 효율·기류 방향·국소 배기·오염원 위치로 분리한다.

### 5.4 미니환경과 FOUP

미니환경과 FOUP는 사람·카트 사건이 발생하더라도 웨이퍼가 외부 청정실 공기에 직접 노출되는 것을 줄이는 제품 보호 레버다.

- ISO 14644-7은 격리·분리 장치의 적용 맥락을 제공한다.
- VDI 2083 Blatt 16.2는 미니환경을 다룬다.
- SEMI E146은 미니환경에서 입자 오염이 웨이퍼 표면에 추가되는지 평가하는 시험 방법을 제공한다.
- FOUP는 운송·저장 중 웨이퍼를 주변 환경으로부터 격리하는 장치다. 완전한 오염 무관 공간이라고 가정해서는 안 된다. 밀봉, 재료, outgassing, purge, load-port 인터페이스가 중요하다.

출처: [ISO 14644-7](https://www.iso.org/standard/14644-7), [VDI 2083 Blatt 16.2](https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-16-2-cleanroom-technology-mini-environments), [SEMI E146](https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments), [IRDS 2024](https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf)

Entegris의 FOUP door-off purge 실험은 미니환경의 하향 기류 때문에 FOUP 개방부로 주변 공기가 유입될 수 있고, 일반적인 고속 purge는 오히려 내부 와류를 강화할 수 있음을 보여준다. diffuser를 사용한 plug-flow purge는 FOUP 각 슬롯의 습도를 균일하게 낮추는 데 효과적이었다. 시험 조건은 미니환경 풍속 0.4 m/s, 압력 2.5 Pa였고, diffuser를 적용한 FOUP에서 모든 웨이퍼 슬롯의 상대습도를 10% 미만으로 유지했다고 보고했다. 이는 습도·산소 등 AMC/수분 제어 결과이지, 입자 수가 10% 감소했다는 결과가 아니다. [Entegris, Wang (2014), “Advanced FOUP Purge Using Diffusers for FOUP Door-Off Application”](https://www.entegris.com/content/dam/web/resources/zero-defects-newsletter/newsletter-zd-7650-0614-eu.pdf)

IRDS 2024는 FOUP, 웨이퍼 주변의 critical surface, inert environment, 밀봉, 낮은 outgassing, 흡착이 적은 재료 선택을 중요한 오염관리 요소로 다룬다. 동시에 inert purge는 정전기를 유발할 수 있으므로 정전기 관리와 함께 설계해야 한다고 지적한다. [IRDS 2024 Yield Enhancement, pp. 4–5](https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf)

**FOUP/미니환경의 정량 입자 감소율:** 공개된 벤더 자료에서 습도·산소·AMC 제어 결과는 찾을 수 있지만, 사람 통과·카트 통과 사건에 대해 웨이퍼의 0.1–0.5 µm 입자 수를 몇 % 줄이는지 일반화할 수 있는 공개 수치는 not found. 시뮬레이터는 FOUP를 “오염 전달 확률·노출시간을 낮추는 장벽”으로 모델링하고, 입자별 차단율은 별도 계측으로 보정해야 한다.

### 5.5 정전기 제어

정전기는 입자 발생과 구별해야 한다.

- 발생원에서 입자가 만들어지는 현상
- 이미 만들어진 입자가 웨이퍼·FOUP·장비 표면에 붙는 현상

은 서로 다른 물리 과정이다. SEMI E78과 E129는 장비 및 시설 차원의 정전기 전하와 ESD/ESA를 평가·관리하는 가이드다. [SEMI E78](https://store-us.semi.org/products/e07800-semi-e78-guide-to-assess-and-control-electrostatic-discharge-esd-and-electrostatic-attraction-esa-for-equipment), [SEMI E129](https://store-us.semi.org/products/e12900-semi-e129-guide-to-assess-and-control-electrostatic-charge-in-a-semiconductor-manufacturing-facility)

SIMCO의 벤더 사례에서는 반도체 제조 현장 4개 공정 장비에 in-tool ionization을 적용하고, monitor wafer의 PWP를 비교했다.

- 공정·장비별 PWP 개선 범위: 약 40–92%
- 입자 검출 임계: 공정별로 약 100–160 nm
- 해당 사례의 ionizer 사양 예: 이온 밸런스 100 V/in 미만, decay time 15 s 미만, voltage swing 150 V 미만

출처: [SIMCO, “In-Tool Ionization for Particle Reduction in Semiconductor Manufacturing”](https://www.simco-ion.com/Portals/0/WhitePapers/In-Tool%20Ionization%20for%20Particle%20Reduction%20in%20Semiconductor%20Manufacturing.pdf)

주의:

- 이는 단일 벤더의 고객 사례이지 독립적인 다수 팹의 재현 연구가 아니다.
- 40–92%는 장비·공정별 PWP 결과이지 모든 사람·카트 사건에 대한 보편적인 입자 감소율이 아니다.
- 정전기 레버는 발생 사건의 시간을 줄이지 않더라도 웨이퍼 표면에 입자가 부착되는 확률을 줄일 수 있는 후보 레버다.

### 5.6 유출·사고의 격리와 복구

액체 유출은 단순한 공기 중 입자 사건과 동일하지 않다. 최소한 다음을 구분한다.

1. 액체 자체의 비말·에어로졸
2. 액체가 증발하며 남기는 화학 잔류물
3. 바닥·장비·신발·카트로 전이되는 표면 오염
4. 세정·건조 과정에서 재비산되는 입자
5. 휘발성·반휘발성 화학물질의 공기 중 농도

관련 기준:

- ISO 14644-5:2025: 운영관리 프로그램과 청소·복구 체계
- ISO 14644-8:2022: 공기 중 화학 오염도
- ISO 14644-10:2022: 표면 화학 오염도
- ISO 14644-13:2026: 표면을 정의된 입자·화학 청정 수준까지 세정
- ISO 14644-15:2026: 장비·자재의 공기 중 화학 오염 적합성
- IEST-RP-CC041: 중단 후 복구 계획
- IEST-RP-CC018.6: 청소·제염과 복구 계획 예시
- SEMI S2/S12: 장비의 EHS 및 장비 제염

출처: [ISO 14644-5](https://www.iso.org/standard/88599.html), [ISO 14644-8](https://www.iso.org/standard/14644-8), [ISO 14644-10](https://www.iso.org/standard/14644-10), [ISO 14644-13](https://www.iso.org/standard/91614.html), [ISO 14644-15](https://www.iso.org/standard/91616.html), [IEST CC041](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC041), [IEST CC018.6](https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018), [SEMI S2](https://store-us.semi.org/products/s00200-semi-s2-environmental-health-and-safety-guideline-for-semiconductor-manufacturing-equipment), [SEMI S12](https://store-us.semi.org/products/s01200-semi-s12-environmental-health-and-safety-guideline-for-manufacturing-equipment-decontamination)

권장 운영 순서는 다음과 같다.

1. 사건 감지 및 물질·구역 식별
2. 해당 구역의 사람·카트 이동 중지 또는 우회
3. 웨이퍼 보호: FOUP 폐쇄, 개방 웨이퍼 이동·격리, 영향 받은 lot 보류
4. 현장 EHS/ERT 절차에 따라 물질별 격리·회수·제염
5. 공기 중 입자·화학 농도 및 표면 잔류물 측정
6. 청소 후 재검증
7. 기준 충족과 승인 후 구역·장비 재가동

**유출 대응시간의 보편 수치:** ISO·IEST·SEMI의 공개 요약 자료에서 모든 반도체 팹에 공통 적용되는 “유출 후 몇 분 이내 격리·제거”라는 단일 시간 기준은 not found. 실제 시간은 화학물질, 양, 구역, 배기, 인원 노출 위험, ERT 절차에 따라 달라진다. 시뮬레이터는 이를 임의의 고정 분 단위로 만들지 말고, 감지·격리·봉쇄·세정·검증 시간을 별도 상태로 모델링한다.

---

## 6. 회복시간 모델과 웨이퍼 노출량

### 6.1 ISO 14644-3 회복시험의 의미

ISO 14644-3:2019의 회복시험은 청정실에서 입자 농도가 기준 수준으로 감소하는 속도나 시간을 평가하는 시험이다. 현장에서는 특정 입자 농도에서 시작해 농도가 일정 비율로 감소하는 데 걸리는 시간을 기록할 수 있다. 다만 이 시험은 단방향 기류(UDAF) 구역에서 일반적인 혼합실의 회복시간처럼 해석하지 않는 것이 중요하다. 단방향 기류는 공기가 한 방향으로 오염원을 밀어내므로 공간 전체가 균일하게 혼합된다는 가정이 맞지 않는다. [ISO 14644-3:2019](https://www.iso.org/standard/14644-3)

### 6.2 비단방향 기류의 1구역 지수 감쇠 모델

잘 혼합된 하나의 구역을 가정하고, 사건이 끝난 뒤 오염원이 더 이상 공급되지 않는다고 하면 크기 구간 \(d\)의 초과 입자 농도를 다음처럼 근사할 수 있다.

\[
C_d(t)-C_{\mathrm{bg},d}
=
\left(C_d(t_e)-C_{\mathrm{bg},d}\right)e^{-k_d(t-t_e)}
\]

- \(C_d(t)\): 시간 \(t\)에서 크기 구간 \(d\)의 공기 중 농도, particles/m³
- \(C_{\mathrm{bg},d}\): 배경 농도, particles/m³
- \(t_e\): 사건 종료 시각, s
- \(k_d\): 크기 구간 \(d\)의 유효 제거율, s⁻¹

단순한 환기 모델에서:

\[
k_d \approx \frac{\varepsilon Q}{V}+k_{\mathrm{dep},d}+k_{\mathrm{other},d}
\]

- \(Q\): 공급·배기 공기량, m³/s
- \(V\): 구역 체적, m³
- \(\varepsilon\): 환기 효율, 무차원
- \(k_{\mathrm{dep},d}\): 표면 침착에 의한 제거율, s⁻¹
- \(k_{\mathrm{other},d}\): 기타 제거 과정, s⁻¹

이 모델은 잘 혼합된 비단방향 기류 구역의 단순 근사다. \(\varepsilon=1\), 표면 침착과 기타 제거를 무시할 때만 \(k\)가 \(Q/V\), 즉 ACH와 직접 같아진다. 실제 청정실에서 ACH만으로 회복시간을 결정하지 않는다.

100:1 농도 감소에 걸리는 시간은 배경 농도를 무시할 수 있는 단순 조건에서:

\[
t_{100}=\frac{\ln 100}{k_d}=\frac{4.605}{k_d}
\]

10:1 감소시간은:

\[
t_{10}=\frac{\ln 10}{k_d}=\frac{2.303}{k_d}
\]

여기서 \(t\)는 초 또는 분으로 계산하며 \(k\)의 시간 단위와 일치시켜야 한다.

### 6.3 짧은 사건의 발생 중·발생 후 해석

사건이 \(0\)부터 \(\tau\)까지 일정한 입자 발생률 \(S_d\)를 가진다고 가정하면, 초과 농도는 다음과 같이 근사할 수 있다.

사건 진행 중:

\[
\Delta C_d(t)=
\frac{S_d}{Vk_d}
\left(1-e^{-k_dt}\right),\quad 0\le t\le\tau
\]

사건 종료 후:

\[
\Delta C_d(t)=
\frac{S_d}{Vk_d}
\left(1-e^{-k_d\tau}\right)e^{-k_d(t-\tau)},
\quad t>\tau
\]

- \(S_d\): 크기 구간 \(d\)의 입자 발생률, particles/s
- \(V\): 구역 체적, m³
- \(k_d\): 유효 제거율, s⁻¹
- \(\tau\): 사건 지속시간, s
- \(\Delta C_d\): 배경 농도 대비 초과 농도, particles/m³

이 식은 이벤트가 짧아 시뮬레이션 시간 간격보다 짧더라도, 이벤트 발생량을 시간 적분으로 보존할 수 있게 한다. 시간 간격이 사건보다 길면 단순히 사건을 한 틱의 평균값으로 바꾸지 말고, 사건 구간의 발생량과 웨이퍼 노출량을 해석적으로 적분한다.

### 6.4 단방향 기류에서는 공간 모델이 필요하다

전면 공정의 단방향 기류 구역에 1구역 혼합 모델을 적용하면 국소 플룸과 웨이퍼의 상대 위치를 놓칠 수 있다. 단방향 기류에서는 다음과 같은 이류-확산 모델이 더 적절하다.

\[
\frac{\partial C_d}{\partial t}
+
\mathbf{u}\cdot\nabla C_d
=
D_d\nabla^2 C_d
+
\frac{S_d(\mathbf{x},t)}{V_{\mathrm{cell}}}
-
k_{\mathrm{dep},d}C_d
\]

- \(\mathbf{u}\): 국소 공기 속도 벡터, m/s
- \(D_d\): 유효 확산계수, m²/s
- \(S_d(\mathbf{x},t)\): 공간·시간에 따른 입자 발생원
- \(V_{\mathrm{cell}}\): 계산 셀 체적, m³
- \(k_{\mathrm{dep},d}\): 표면 침착·제거 계수, s⁻¹

실제 시뮬레이터에서 매 사건마다 전체 CFD를 실행할 필요는 없다. 구역별 기류 방향, 웨이퍼 높이의 전달계수, 장비 주변의 국소 플룸을 미리 계측해 저차원 전달 모델로 축약할 수 있다. 다만 UDAF 구역의 전역 “회복시간” 하나를 모든 웨이퍼 위치에 적용하면 안 된다.

### 6.5 ISO 14644-17의 입자 침착률(PDR)

ISO 14644-17:2021은 취약 표면의 입자 침착률을 다음과 같이 정의한다.

\[
R_D=
\frac{C_{s,f,D}-C_{s,i,D}}{t_f-t_i}
\]

- \(R_D\): 크기 \(D\) 이상 입자의 침착률, particles/(m²·h)
- \(C_{s,f,D}\): 노출 종료 시 표면 입자 농도, particles/m²
- \(C_{s,i,D}\): 노출 시작 시 표면 입자 농도, particles/m²
- \(t_f-t_i\): 표면 노출시간, h

취약 표면에 침착되는 입자 수의 추정은:

\[
N_D=R_D\,t\,a
\]

- \(N_D\): 크기 \(D\) 이상 침착 입자 수, particles
- \(t\): 노출시간, h
- \(a\): 공기 중 오염에 노출된 표면적, m²

ISO 14644-17은 witness plate를 취약 표면 가까이에 두고 침착을 측정하는 방법을 다룬다. PDR 피크를 작업 활동과 연관시켜 오염원을 찾고 작업 절차를 바꾸는 데 사용할 수 있다. 표준은 PDR로 청정실을 분류하지는 않는다. [ISO 14644-17:2021](https://www.iso.org/standard/70606.html)

특히 ISO 14644-17은 다음을 설명한다.

- 5 µm보다 작은 입자는 환기 시스템으로 제거되는 비중이 크다.
- 10 µm보다 큰 입자는 50% 이상이 표면 침착으로 공기에서 제거될 수 있다.
- 40 µm보다 큰 입자는 90% 이상이 표면에 침착될 수 있다.
- 큰 입자의 침착은 중력뿐 아니라 난류와 정전기 흡인에도 영향을 받는다.
- 표면에 쌓인 입자는 보행과 청소 동작으로 재비산될 수 있다.

따라서 공기 중 농도가 회복됐다고 웨이퍼 표면의 오염이 사라졌다고 볼 수 없다. [ISO 14644-17:2021](https://www.iso.org/standard/70606.html)

### 6.6 공기 노출 적분과 웨이퍼 표면 노출량

공기 중 농도 적분은 사건의 오염 노출을 비교하는 데 쓸 수 있다.

\[
AUC_d =
\int_{t_0}^{t_1}
\max\left(0,C_d(t)-C_{\mathrm{bg},d}\right)\,dt
\]

- \(AUC_d\): 크기 구간 \(d\)의 초과 농도 적분, particles·s/m³
- \(C_d(t)\): 공기 중 농도, particles/m³
- \(C_{\mathrm{bg},d}\): 배경 농도, particles/m³

그러나 AUC는 공기 노출량의 대리 지표이지 실제 웨이퍼 침착량과 같지 않다. 웨이퍼가 이동하는 위치와 표면 침착 속도를 반영하려면:

\[
N_{w,d}
=
A_{\mathrm{exp}}
\int_{t_{\mathrm{in}}}^{t_{\mathrm{out}}}
v_{\mathrm{dep},d}(\mathbf{x}_w(t),t)
C_d(\mathbf{x}_w(t),t)\,dt
\]

- \(N_{w,d}\): 웨이퍼에 침착되는 예상 입자 수, particles/wafer
- \(A_{\mathrm{exp}}\): 노출 표면적, m²
- \(v_{\mathrm{dep},d}\): 크기 구간 \(d\)의 유효 침착속도, m/s
- \(\mathbf{x}_w(t)\): 시간에 따른 웨이퍼 위치
- \(C_d(\mathbf{x}_w(t),t)\): 웨이퍼 위치에서의 입자 농도, particles/m³

\(v_{\mathrm{dep},d}\)는 입자 크기, 기류, 표면 방향, 정전기, 표면 특성에 따라 달라진다. 독립 측정이 없다면 witness plate의 PDR 또는 실제 monitor wafer로 보정해야 한다.

### 6.7 회복시간이 단독 지표로 부적절한 이유

1. 사람이나 차량은 몇 초·몇 틱 만에 지나가며 사건 자체가 자연 종료될 수 있다. 개입이 사건 지속시간을 줄이지 않아도 발생률·발생량·전달률은 줄일 수 있다.
2. 공기 중 입자 농도가 기준으로 돌아와도 웨이퍼 표면에 침착된 입자는 남는다.
3. 단방향 기류에서는 전역 회복시간이 국소 웨이퍼 노출을 대변하지 않는다.
4. 입자가 바닥·표면에 침착된 후 보행·청소로 재비산될 수 있다.
5. 환기량을 늘리면 공기 농도 회복은 빨라질 수 있지만, 사건 중 웨이퍼가 받은 입자량이나 이미 침착된 입자 수를 되돌리지는 못한다.

따라서 회복시간은 시설을 다시 운영 상태로 전환할 수 있는지 확인하는 보조 지표로 사용하고, 개입 성공의 1차 지표는 웨이퍼 노출량과 PWP로 둔다.

---

## 7. 미니환경·운송·웨이퍼 계측: PWP와 SEMI E146

### 7.1 PWP의 의미

PWP(Particles Per Wafer Pass)는 장비 또는 운송 단계 한 번을 통과한 웨이퍼에 추가된 입자 수를 나타내는 현장형 지표다. PWP는 웨이퍼에 추가된 입자 수이지, 그 입자가 모두 전기적 결함을 일으켰다는 뜻은 아니다.

가장 단순한 monitor wafer 측정은 다음과 같다.

\[
PWP_d =
\max\left(0,N_{\mathrm{post},d}-N_{\mathrm{pre},d}\right)
\]

- \(N_{\mathrm{pre},d}\): 장비·운송 단계 전 크기 구간 \(d\)의 웨이퍼 입자 수
- \(N_{\mathrm{post},d}\): 단계 후 동일 웨이퍼의 입자 수
- \(PWP_d\): 해당 단계에서 추가된 입자 수, particles/wafer pass

측정에는 같은 웨이퍼를 전후 스캔하거나, 동등한 조건의 monitor wafer를 짝지어 사용한다. 스캐너 반복성, 웨이퍼 취급 중 손실·추가 입자, 계측 임계값을 기록해야 한다.

SEMI의 2024 Compilation of Terms는 PWP를 장비를 통과하는 웨이퍼에 추가되는 평균 입자 수의 의미로 사용한다. [SEMI Compilation of Terms 2024](https://www.semi.org/sites/semi.org/files/2024-07/CompilationTerms0624.pdf)

### 7.2 SEMI E146의 미니환경 시험 개념

SEMI E146-0311은 미니환경의 저장·운송·환경 조건에서 웨이퍼 표면의 입자 오염이 얼마나 추가되는지 평가하는 시험 방법이다. 이 문서는 현재 SEMI 목록에서 inactive로 표시되지만, 시험 방법 참고자료로 사용 가능하다고 안내된다. 따라서 현행 의무 표준으로 취급하지 않고, 미니환경의 웨이퍼 오염을 직접 측정하는 프로토콜로 참고한다. [SEMI E146-0311](https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments)

시험 설계에서 중요한 점:

- 웨이퍼 초기 입자 수를 측정한다.
- FOUP 또는 미니환경에 웨이퍼를 넣고 저장·운송·취급 조건을 재현한다.
- 시험 후 웨이퍼를 다시 스캔한다.
- 크기별 추가 입자 수를 비교한다.
- 이동·정지·대기·문 개방·load-port 동작을 별도 조건으로 기록한다.

이 시험 개념은 사람·카트 사건을 “청정실 공기 중 입자 수”만으로 평가하지 않고, 웨이퍼가 실제 운송·저장·취급 과정에서 추가 입자를 얻었는지로 확인하는 데 적합하다.

### 7.3 공기 중 계측과 표면 계측의 결합

| 계측 | 무엇을 보여주는가 | 적합한 표준·방법 |
|---|---|---|
| 공기 중 크기별 입자 농도 | 사건 중 플룸과 배경 농도 변화 | ISO 14644-2, ASTM F50-21 |
| 장비 움직임 중 발진 | 로봇·카트·운반장치의 발생원 강도 | JIS B 9926, ISO 14644-14 |
| 웨이퍼 표면 추가 입자 | 특정 장비·운송·미니환경 통과 후 입자 증가 | SEMI E146 개념, monitor wafer, PWP |
| witness plate 침착 | 특정 위치의 표면 침착률 | ISO 14644-17, ASTM E2088-06(2021) |
| 가운 표면 입자 | 가운 원단의 분리 가능한 입자 | ASTM F51/F51M-20 |
| 표면 화학 잔류물 | 유출·화학 사고 후 잔류물 | ISO 14644-10, ISO 14644-13 |

출처: [ISO 14644-2](https://www.iso.org/standard/53393.html), [ASTM F50](https://store.astm.org/f0050-21.html), [JIS B 9926](https://www.normsplash.com/Samples/JIS/135926792/JIS-B-9926-1991-en.pdf), [ISO 14644-17](https://www.iso.org/standard/70606.html), [ASTM E2088](https://store.astm.org/e2088-06r21.html), [ASTM F51](https://store.astm.org/f0051_f0051m-20.html)

---

## 8. 희귀·단시간 사건의 개입 평가 지표

### 8.1 사건률

구역별 사건 발생률:

\[
\lambda_e = \frac{N_e}{T_{\mathrm{zone}}}
\]

- \(\lambda_e\): 사건률, events/zone-hour
- \(N_e\): 관측 사건 수
- \(T_{\mathrm{zone}}\): 구역의 관측 시간, h

웨이퍼 통과 기준 사건률:

\[
r_e = \frac{N_e}{N_{\mathrm{wafer-pass}}}
\]

- \(r_e\): wafer pass당 사건 발생률
- \(N_{\mathrm{wafer-pass}}\): 해당 구역·공정의 웨이퍼 통과 횟수

사람·차량 사건은 시간 기준과 웨이퍼 통과 기준을 함께 보관한다. 같은 사건률이라도 웨이퍼 생산량과 웨이퍼 노출 위치가 다르면 위험이 달라진다.

**외부 팹의 사람 통과·카트 통과·유출 사건의 보편 발생률:** 공개된 비교 가능한 데이터는 not found. 시뮬레이터에서는 사건률을 외부 업계 평균이라고 주장하지 말고, 자체 이벤트 로그와 시나리오 설계값으로 보정한다.

### 8.2 사건별 공기 노출 적분

\[
AUC_d =
\int_{t_0}^{t_1}
\max(0,C_d(t)-C_{\mathrm{bg},d})\,dt
\]

이 지표는 사건 하나가 만든 크기별 공기 중 초과 농도의 시간 적분이다. 사건 지속시간이 짧아도 농도 피크가 크면 값이 커질 수 있다.

### 8.3 웨이퍼 노출량

\[
D_{w,d} =
A_{\mathrm{exp}}
\int_{t_{\mathrm{in}}}^{t_{\mathrm{out}}}
v_{\mathrm{dep},d}C_d(\mathbf{x}_w(t),t)\,dt
\]

이 값은 웨이퍼의 위치·노출시간·침착속도를 고려한 예상 침착량이다. AUC와 달리 웨이퍼가 실제로 오염 플룸을 통과했는지를 반영한다.

### 8.4 표면 침착률(PDR)

\[
PDR_d =
\frac{\Delta N_{\mathrm{surface},d}}{A_s\Delta t}
\]

- 단위: particles/(m²·h)
- \(A_s\): witness plate 면적, m²
- \(\Delta t\): 노출시간, h

PDR은 특정 표면 위치의 침착 위험을 측정한다. ISO 14644-17은 특히 5 µm 초과의 macroparticle 침착을 다루며, PDR 피크와 작업 활동을 연관시킬 수 있다. [ISO 14644-17](https://www.iso.org/standard/70606.html)

### 8.5 PWP

\[
PWP_d =
\max(0,N_{\mathrm{post},d}-N_{\mathrm{pre},d})
\]

PWP는 장비·운송·미니환경 단계가 웨이퍼에 추가한 입자 수를 직접 비교한다. PWP는 공기 중 입자 계수나 시설 회복시간보다 웨이퍼 보호 성능에 가깝다.

### 8.6 예방과 완화의 분리

개입 효과를 두 가지로 나눈다.

**예방 효과:** 사건이 발생할 가능성을 줄인다.

\[
E_{\mathrm{prevent}} =
1-\frac{\lambda_{\mathrm{intervention}}}
{\lambda_{\mathrm{baseline}}}
\]

예: 출입 제한, 동선 변경, 자동 운반, 저발진 바퀴, 작업 절차 변경.

**완화 효과:** 사건이 발생했다는 조건에서 웨이퍼가 받는 노출량을 줄인다.

\[
E_{\mathrm{mitigate},d} =
1-
\frac{
\mathbb{E}[D_{w,d}\mid\mathrm{event,intervention}]
}{
\mathbb{E}[D_{w,d}\mid\mathrm{event,baseline}]
}
\]

예: FOUP 폐쇄, 미니환경 분리, 국소 기류, 이온화, 웨이퍼 격리·우회, 사고 구역 봉쇄.

사건이 자연 종료되는 사람·카트 사건에서 지속시간이 바뀌지 않아도 완화 효과가 있을 수 있다.

### 8.7 예상 오염 손실

시뮬레이터에서 개입을 평가할 때는 사건률과 사건당 웨이퍼 노출을 결합한다.

\[
R_{\mathrm{exposure}} =
\lambda_e
\sum_d
w_d\,\mathbb{E}[D_{w,d}\mid e]
\]

- \(R_{\mathrm{exposure}}\): 단위 시간당 가중 노출 위험
- \(\lambda_e\): 사건률
- \(D_{w,d}\): 크기별 웨이퍼 노출량
- \(w_d\): 크기·공정별 위험 가중치

\(w_d\)는 ISO 청정도 등급에서 자동으로 가져오는 값이 아니다. 공정별 critical particle size, 결함 맵, 전기적 검사 결과로 보정한다.

경제성까지 평가한다면:

\[
J =
C_{\mathrm{action}}
+
C_{\mathrm{energy}}
+
C_{\mathrm{production\ interruption}}
+
C_{\mathrm{expected\ yield\ loss}}
\]

개입은 노출량을 줄이는 것뿐 아니라 에너지·정비·생산중단 비용을 포함해 비교한다.

### 8.8 희귀 사건의 통계 처리

- 같은 시드의 baseline과 intervention을 짝지어 비교한다.
- 사건 수가 적을 때 평균만 비교하지 않고 사건별 분포와 신뢰구간을 기록한다.
- 사건이 자연 종료되는 경우 “사건 지속시간 감소”와 “사건당 노출량 감소”를 별도 기록한다.
- 사건률은 zone-hour와 wafer-pass 두 분모를 함께 사용한다.
- 입자 수가 공간적으로 뭉치는 경우 Poisson 가정만 사용하지 않는다. 실제 웨이퍼 맵의 과산포를 확인하고 음이항·일반화 Poisson 등 대안을 검토한다.

Yuan, Bae & Kuo (2020), “Statistical Models of Overdispersed Spatial Defects for Predicting the Yield of Integrated Circuits”, *IEEE Transactions on Reliability*, 69(2), 510–521은 실제 웨이퍼 결함 맵 자료에서 전통적인 Poisson 모델이 과산포를 무시할 수 있음을 보이고, generalized Poisson 및 음이항 계열 모델을 비교했다. [DOI 10.1109/TR.2019.2943925](https://doi.org/10.1109/TR.2019.2943925)

---

## 9. 입자 노출에서 수율까지: 결함 밀도와 kill ratio

### 9.1 PWP는 수율 손실이 아니다

PWP는 장비·운송 단계에서 웨이퍼에 추가된 입자 수다. 그 입자가 모두 killer defect가 되는 것은 아니다.

IRDS 2024 Yield Enhancement는 수율과 결함의 상관관계가 중요하며, 공기 중 입자 오염(APC)이 환경·인원·장비에서 발생할 수 있다고 설명한다. 또한 웨이퍼 주변 공기, 장비 환경, FOUP를 포함한 critical surface의 오염을 관리 대상으로 둔다. [IRDS 2024 Yield Enhancement](https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf)

따라서 다음을 구분한다.

- 입자 수: 공기 중 또는 웨이퍼 표면에 측정된 입자 수
- 결함 수: 공정 후 검사에서 결함으로 분류된 수
- killer defect: 특정 제품·공정·레이어에서 전기적·기능적 손실을 일으키는 결함
- 수율 손실: 최종 정상 die 수의 감소

### 9.2 입자 크기별 유효 결함 모델

크기 구간 \(d\)별로 다음을 정의한다.

- \(PWP_d\): 공정·운송 한 번에 웨이퍼에 추가된 입자 수
- \(A_w\): 웨이퍼 표면적, m²
- \(D_{p,d}=PWP_d/A_w\): 웨이퍼 면적당 입자 밀도, particles/m²
- \(A_{\mathrm{crit},d}\): 해당 크기 입자가 die에 떨어졌을 때 잠재적으로 치명적인 임계 면적, m²/die
- \(K_d\): 해당 임계 면적 안에 떨어진 입자가 실제 killer defect가 될 조건부 확률, 무차원

기대 killer defect 수의 단순 근사:

\[
\lambda_{\mathrm{die}} =
\sum_d D_{p,d} A_{\mathrm{crit},d}K_d
\]

독립적이고 공간적으로 무작위인 결함을 가정하는 Poisson 수율 근사:

\[
Y_{\mathrm{die}} = e^{-\lambda_{\mathrm{die}}}
\]

이 식은 개념 모델이다. 임계 면적 \(A_{\mathrm{crit},d}\)에 이미 kill probability가 포함되어 있으면 \(K_d\)를 다시 곱하지 않는다. 웨이퍼 표면에서 입자 분포가 균일하지 않거나 결함이 군집하면 Poisson 모델은 부정확할 수 있다. Yuan, Bae & Kuo (2020)의 실제 웨이퍼 맵 분석은 과산포 결함에 음이항·일반화 Poisson 모델이 필요할 수 있음을 보여준다. [IEEE Transactions on Reliability, 2020](https://doi.org/10.1109/TR.2019.2943925)

### 9.3 critical particle size와 kill ratio

ISO 14644-17은 critical particle size를 제품·공정 품질에 부정적 영향을 주는 가장 작은 입자 크기로 정의한다. 즉, 공정과 제품에 따라 달라지는 값이다. [ISO 14644-17](https://www.iso.org/standard/70606.html)

IRDS 2024는 논리 소자의 killer particle 크기를 가장 중요한 임계 치수의 절반을 기준으로 정의하는 접근을 설명한다. 동시에 advanced device에서는 killer particle 크기가 측정 장비의 검출 능력보다 훨씬 작아질 수 있다고 지적한다. 이 절반 규칙은 기술 로드맵의 설계 지침이지, 모든 공정·입자 형상·레이어에 적용되는 보편 임계값은 아니다. [IRDS 2024, pp. 4–5](https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf)

**크기별 보편 kill ratio 표:** 공개된 반도체 업계 표준에서 “0.1 µm 입자는 몇 %, 0.2 µm 입자는 몇 %가 killer defect”라고 모든 공정에 적용할 수 있는 표는 not found.

실제 \(K_d\)는 다음 자료를 연결해 추정해야 한다.

1. monitor wafer의 크기별 PWP
2. 웨이퍼 검사에서 얻은 위치별·크기별 결함 맵
3. 후속 공정 후 결함의 생존·증폭·제거 여부
4. 전기적 검사·sort 결과
5. 제품·레이어·공정별 critical area

### 9.4 metrology의 한계

IRDS 2024는 advanced device에서 killer particle 크기가 최첨단 계측 장비의 검출 능력보다 작을 수 있다고 설명한다. 따라서 측정 가능한 큰 입자만 감시하면 실제 killer size를 놓칠 수 있다. IRDS는 UPW와 액체 화학물질에서의 proactive particle control을 예로 들며, 측정 가능한 상류 위치와 power-law 관계를 이용하는 예방적 관리 접근을 설명한다. 이 UPW의 수치와 필터 한계를 공기 중 입자에 그대로 적용해서는 안 된다. [IRDS 2024](https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf)

시뮬레이터에서는 ISO 청정도 분류의 입자 크기만으로 kill ratio를 정하지 않는다. 공기 중 계측 가능 크기와 실제 killer size가 다를 수 있음을 반영하고, 크기별 위험 가중치를 공정별 실측 결함·전기적 검사 데이터로 업데이트한다.

---

## 10. 학술 모델과 현장 실무 사이의 차이

| 주제 | 학술·모델링에서 흔한 접근 | 현장 실무 | 시뮬레이터에 대한 의미 |
|---|---|---|---|
| 인체 발진 | 평균 작업자 발진률 또는 활동별 발생률 | 가운 시험, body-box, 작업자 동작·출입관리 | 개인·동작·가운 상태를 분리한다. |
| 차량 발진 | 바퀴·기구의 발생률을 상수로 가정 | JIS B 9926, ISO 14644-14, 장비 적합성 시험 | 차량 종류만으로 수치를 고정하지 말고 속도·하중·마모별 시험값을 사용한다. |
| 공기 흐름 | 잘 혼합된 단일 구역의 지수 감쇠 | 국소 기류·미니환경·FOUP·ULPA·UDAF | UDAF 구역은 웨이퍼 위치별 전달 모델을 둔다. |
| 청정도 | ISO 등급·공기 중 농도 | 공기 계수기, witness plate, monitor wafer, PWP | 공기 농도와 웨이퍼 표면 침착을 함께 기록한다. |
| 복구 | 기준 농도까지의 회복시간 | 중단 대응, 청소·제염, 재검증 | 회복시간과 웨이퍼 노출량을 별도 점수화한다. |
| 수율 | Poisson·음이항·critical area | inline defect map, PWP, 전기적 sort, 수율 상관 | PWP를 수율로 간주하지 않고 공정별 kill probability를 추정한다. |
| 개입 | 사건 지속시간이나 농도 피크 감소 | 출입·동선·가운·FOUP·이온화·청소 | 예방과 사건 조건부 완화를 분리한다. |

주요 간극:

1. 표준은 시험·운영 절차를 제공하지만, 모든 팹에 통용되는 보행속도·OHT 입자 발생률·유출 대응시간을 정하지 않는다.
2. 벤더 자료는 실무적인 시험 결과를 제공하지만, 단일 고객 사례의 개선율을 모든 장비·팹에 일반화하면 안 된다.
3. 학술 모델은 발생률·경계조건을 알아야 하지만, 실제 팹의 상세 발생원 데이터와 웨이퍼 결함 상관 자료는 공개되지 않는 경우가 많다.
4. 공기 중 입자 계수와 웨이퍼 표면 침착은 서로 다른 물리량이다.
5. PWP와 수율은 서로 다른 지표다. PWP가 줄었다고 전기적 수율이 같은 비율로 증가한다고 가정할 수 없다.

---

## 11. 이 시뮬레이터에 권장하는 모델과 레버

### 11.1 사건 데이터 구조

사람·유출·차량 사건을 하나의 “오염 이벤트”로만 저장하지 말고, 다음 필드를 둔다.

| 필드 | 의미 |
|---|---|
| event_type | person / spill / cart / AMHS / robot |
| zone_id | 사건이 발생한 구역 |
| t_start, t_end | 사건 시작·종료 |
| source_rate[d] | 크기 구간별 입자 발생률, particles/s |
| chemical_source | 화학물질 발생률 또는 농도 발생원 |
| activity | 정지·보행·굽힘·운반·회전·제동 등 |
| speed, acceleration, load | 이동장치의 실제 동작 조건 |
| garment_state | 가운 종류·수명·세탁·손상 상태 |
| route | 이동 경로와 웨이퍼 위치의 상대 관계 |
| wafer_exposure_state | 웨이퍼 노출·FOUP 내부·챔버 내부 |
| local_airflow | 기류 방향·속도·환기 효율 |
| barrier_state | FOUP, mini-environment, load-port, door 상태 |
| electrostatic_state | 웨이퍼·장비의 전하 상태 |
| surface_deposition | witness plate/PDR 또는 추정 침착량 |
| pwp | 공정·운송 통과 후 웨이퍼에 추가된 입자 수 |
| recovery_state | 공기 농도·표면 잔류물·재가동 승인 상태 |

### 11.2 사건별 권장 레버

| 사건 | 실제로 조절할 레버 | 직접 효과로 점수화할 항목 |
|---|---|---|
| 사람 통과 | 출입 제한, 동선 변경, 가운 형태·수명, 작업 강도, 착의 절차 | 사건률, source_rate, AUC, PDR, PWP |
| 카트 통과 | 저발진 바퀴·레일, 속도·가속도, 회전·제동, 하중, 정비·청소, 경로 분리 | JIS B 9926 발진률, 웨이퍼 노출량, PWP |
| OHT/AMHS | 비접촉 구동, 저발진 재료, 차량·레일 유지보수, FOUP 폐쇄, 경로·대기 위치 | 차량별 발진률, FOUP 전후 PWP, 웨이퍼 노출량 |
| 로봇·컨베이어 | ISO 14644-14 적합성, 실제 속도·하중·에이징 조건 시험 | 장비 class 적합성, 크기별 source_rate |
| 유출·사고 | 구역 격리, 통행 차단, FOUP 폐쇄·웨이퍼 격리, EHS 제염, 표면·공기 재검증 | time_to_detect, time_to_isolate, chemical exposure, PDR, reopen approval |
| 정전기 | 접지·이온화·전하 관리 | wafer surface PWP, 크기별 부착량 |

### 11.3 AMS 개입 평가의 변경

현재 AMS가 사람·사고·차량 사건을 “레버로 단축할 수 없는 사건”으로 판단하는 경우, 그 결과를 곧바로 “개입 불가능”으로 분류하지 않는다.

사건 자체를 짧게 만들 수 없어도 다음은 조절할 수 있다.

- 사건 발생 전: 발생률을 줄이는 예방
- 사건 발생 중: 발생원 강도와 웨이퍼 노출을 줄이는 완화
- 사건 직후: 오염된 웨이퍼 격리, 표면 세정, 재가동 검증

따라서 AMS의 개입 후보는 다음 세 범주로 나눈다.

1. **Prevention:** 사건률 감소
2. **Mitigation:** 사건이 발생했을 때 웨이퍼 노출량·PWP 감소
3. **Recovery:** 시설·장비를 다시 운영 가능한 상태로 복구

### 11.4 시뮬레이터의 최종 점수

권장 1차 점수는 사건 지속시간이 아니라 예상 웨이퍼 오염 위험이다.

\[
J_{\mathrm{contamination}} =
\lambda_e
\sum_d
w_d
\mathbb{E}[N_{w,d}K_d]
+
C_{\mathrm{action}}
+
C_{\mathrm{energy}}
+
C_{\mathrm{production\ interruption}}
\]

- \(\lambda_e\): 사건률
- \(N_{w,d}\): 사건당 웨이퍼 침착 입자 수
- \(K_d\): 크기별 killer probability
- \(w_d\): 제품·공정별 가중치
- \(C_{\mathrm{action}}\): 조치 비용
- \(C_{\mathrm{energy}}\): 에너지 비용
- \(C_{\mathrm{production\ interruption}}\): 생산 중단 비용

\(K_d\)와 \(w_d\)가 아직 측정되지 않았다면 숫자를 추정하지 말고, PWP·PDR·웨이퍼 결함 맵과 전기적 검사 결과를 모으는 실험 계획을 우선한다.

### 11.5 구현 우선순위

1. **공기 중 농도와 웨이퍼 노출 상태를 분리한다.** 웨이퍼가 FOUP 안에 있는 시간과 열린 상태로 공정·운송되는 시간을 기록한다.
2. **사건별 입자 크기 구간을 둔다.** 최소한 0.1–0.2, 0.2–0.3, 0.3–0.5, 0.5–1, 1–5, 5 µm 이상으로 나눌 수 있다. 단, 계측기 검출 범위와 실제 측정 가능 여부를 함께 기록한다.
3. **사람 발생률은 Endo et al.의 실측 범위를 초기 근거로 쓰되, 작업자·가운·활동별로 보정한다.**
4. **차량 발생률은 JIS B 9926 시험 원칙으로 구한다.** 공개된 AMHS 차량별 계수가 없으므로 임의 숫자를 넣지 않는다.
5. **미니환경·FOUP는 PWP 기반으로 검증한다.** 공기 중 농도 감소율을 웨이퍼 오염 감소율로 간주하지 않는다.
6. **유출은 입자와 화학 오염을 별도 모델링한다.** 격리·제염·표면 검증 전에는 자동으로 구역을 정상 상태로 되돌리지 않는다.
7. **회복시간은 보조 지표로 남긴다.** 최종 성공은 사건률, AUC, PDR, PWP, 예상 killer defect 감소로 판정한다.

---

## 12. 무엇이 확립됐고, 무엇이 공통 관행이며, 무엇이 아직 불확실한가

### 확립된 표준·정의

- ISO 14644-1은 공기 중 입자 농도에 따른 청정도 분류를 제공한다.
- ISO 14644-2는 공기 중 입자 농도와 관련된 모니터링 계획을 제공한다.
- ISO 14644-3은 회복시험을 포함한 시험 방법을 제공한다.
- ISO 14644-5:2025는 운영관리 프로그램을 제공한다.
- ISO 14644-17은 취약 표면의 입자 침착률(PDR)을 측정·해석하는 방법을 제공한다.
- ASTM E2088은 witness surface로 침착을 측정하는 방법을 제공한다.
- ASTM F50은 공기 중 입자의 연속 크기·개수 계측을 다룬다.
- JIS B 9926은 움직이는 메커니즘의 발진 시험을 다룬다.
- SEMI E146은 미니환경의 입자 오염을 웨이퍼 표면에서 평가하는 시험 방법을 제공한다.

### 현장 공통 관행으로 확인되는 것

- 작업자 가운·동작·출입을 운영 절차로 관리한다.
- 장비·로봇·컨베이어는 청정실 적합성 시험을 거친다.
- 웨이퍼는 FOUP와 미니환경으로 보호하고, 자동 반송을 활용한다.
- 공기 중 입자 계수뿐 아니라 monitor wafer·PWP·witness plate를 사용한다.
- 정전기 관리는 입자 발생과 별개로 입자 부착을 줄이는 수단이다.
- 사고 후에는 청소·제염·재검증 절차를 거친다.

### 논쟁 중이거나 일반화할 수 없는 것

- 모든 팹에 적용되는 보행속도 제한: not found.
- 사람·카트·OHT 차량의 보편 particles/min 또는 particles/pass: not found.
- FOUP가 사람·카트 사건의 입자를 몇 % 줄이는지에 대한 보편 수치: not found.
- 유출 사고의 보편 대응시간(분): not found.
- 모든 공정에 적용되는 입자 크기별 kill ratio: not found.
- 공기 중 농도 회복시간만으로 웨이퍼 오염이 사라졌다고 판정하는 것: 부적절.
- 특정 벤더의 PWP 개선율을 다른 장비·팹에 그대로 적용하는 것: 근거 부족.

---

## 13. 주요 참고문헌·표준·벤더 자료

### 표준·권고실무

1. ISO 14644-1:2015, *Classification of air cleanliness by particle concentration*.  
   https://www.iso.org/standard/53394.html

2. ISO 14644-2:2015, *Monitoring to provide evidence of cleanroom performance related to air cleanliness by particle concentration*.  
   https://www.iso.org/standard/53393.html

3. ISO 14644-3:2019, *Test methods*.  
   https://www.iso.org/standard/14644-3

4. ISO 14644-4:2022, *Design, construction and start-up*.  
   https://www.iso.org/standard/72379.html

5. ISO 14644-5:2025, *Operations*.  
   https://www.iso.org/standard/88599.html

6. ISO 14644-7:2004, *Separative devices*.  
   https://www.iso.org/standard/14644-7

7. ISO 14644-8:2022, *Assessment of air cleanliness by chemical concentration*.  
   https://www.iso.org/standard/14644-8

8. ISO 14644-10:2022, *Assessment of surface cleanliness for chemical contamination*.  
   https://www.iso.org/standard/14644-10

9. ISO 14644-13:2026, *Cleaning of surfaces to achieve defined levels of cleanliness in terms of particle and chemical classifications*.  
   https://www.iso.org/standard/91614.html

10. ISO 14644-14:2026, *Assessment of suitability for use of equipment by airborne particle concentration*.  
    https://www.iso.org/standard/91615.html

11. ISO 14644-15:2026, *Assessment of suitability for use of equipment and materials by airborne chemical concentration*.  
    https://www.iso.org/standard/91616.html

12. ISO 14644-17:2021, *Particle deposition rate applications*.  
    https://www.iso.org/standard/70606.html

13. ISO 14644-18:2023, *Assessment of suitability of consumables*.  
    https://www.iso.org/standard/82079.html

14. IEST-RP-CC003.5, *Garment System Considerations*.  
    https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003

15. IEST-RP-CC018.6, *Cleanroom Cleaning and Sanitization*.  
    https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018

16. IEST-RP-CC041, *Planning for Recovery from Disruption*.  
    https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC041

17. IEST-RP-CC053.1, *Considerations for Robotics and Automation*.  
    https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC053

18. VDI 2083 Blatt 15:2026-09, *Personnel at the Clean Workplace*.  
    https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-15-cleanroom-technology-personnel-at-the-clean-workplace

19. VDI 2083 Blatt 16.2:2021, *Mini-environments*.  
    https://www.vdi.de/en/home/vdi-standards/details/vdi-2083-blatt-16-2-cleanroom-technology-mini-environments

20. SEMI E78-0222, *Guide to Assess and Control Electrostatic Discharge (ESD) and Electrostatic Attraction (ESA) for Equipment*.  
    https://store-us.semi.org/products/e07800-semi-e78-guide-to-assess-and-control-electrostatic-discharge-esd-and-electrostatic-attraction-esa-for-equipment

21. SEMI E129-0912, *Guide to Assess and Control Electrostatic Charge in a Semiconductor Manufacturing Facility*.  
    https://store-us.semi.org/products/e12900-semi-e129-guide-to-assess-and-control-electrostatic-charge-in-a-semiconductor-manufacturing-facility

22. SEMI E146-0311, *Test Method for the Determination of Particulate Contamination from Minienvironments*.  
    https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments

23. SEMI S2-0724, *Environmental, Health, and Safety Guideline for Semiconductor Manufacturing Equipment*.  
    https://store-us.semi.org/products/s00200-semi-s2-environmental-health-and-safety-guideline-for-semiconductor-manufacturing-equipment

24. SEMI S12-0211E, *Environmental, Health, and Safety Guideline for Manufacturing Equipment Decontamination*.  
    https://store-us.semi.org/products/s01200-semi-s12-environmental-health-and-safety-guideline-for-manufacturing-equipment-decontamination

25. ASTM F50-21, *Standard Practice for Continuous Sizing and Counting of Airborne Particles in Dust-Controlled Areas and Clean Rooms*.  
    https://store.astm.org/f0050-21.html

26. ASTM E2088-06(2021), *Standard Practice for Selecting, Preparing, Exposing, and Analyzing Witness Surfaces for Measuring Particle Deposition in Cleanrooms*.  
    https://store.astm.org/e2088-06r21.html

27. ASTM F51/F51M-20, *Standard Test Method for Sizing and Counting Particulate Contaminant In and On Clean Room Garments*.  
    https://store.astm.org/f0051_f0051m-20.html

28. JIS B 9926:1991, *Test Methods for Dust Generation from Moving Mechanisms*.  
    https://www.normsplash.com/Samples/JIS/135926792/JIS-B-9926-1991-en.pdf

29. VDA 19.1:2026, *Inspection of Technical Cleanliness — Particulate Contamination of Functionally Relevant Automotive Components*.  
    https://www.vda-qmc.de/en/quality-management/vda-volume-19-1-technical-cleanliness/

### 논문·산업 보고서

30. Endo, S., Sasaki, M. & Fukumori, K. (2024). “Study on Human Particle Generation and Motion Analysis during Operation in Clean Room.” *Earozoru Kenkyu*, 39(4), 270–276. DOI: 10.11203/jar.39.270.  
    https://doi.org/10.11203/jar.39.270

31. Meng, H., Shiue, A., Wang, C., Liu, J., Jia, L. & Leggett, G. (2024). “Particle and bacterial colony emissions from garments and humans in pharmaceutical cleanrooms.” *Journal of Building Engineering*, Volume 97, 15 November 2024.  
    https://www.sciencedirect.com/science/article/pii/S2352710224023970

32. Behrens, D., Schaefer, J., Keck, C. M. & Runkel, F. E. (2021/2022). “Effects of different air change rates on cleanroom ‘in operation’ status.” *Drug Development and Industrial Pharmacy*, 47(10), 1643–1655. DOI: 10.1080/03639045.2022.2043352.  
    https://doi.org/10.1080/03639045.2022.2043352

33. Yuan, T., Bae, S. J. & Kuo, Y. (2020). “Statistical Models of Overdispersed Spatial Defects for Predicting the Yield of Integrated Circuits.” *IEEE Transactions on Reliability*, 69(2), 510–521. DOI: 10.1109/TR.2019.2943925.  
    https://doi.org/10.1109/TR.2019.2943925

34. IEEE IRDS Yield Enhancement Working Group (2024). *International Roadmap for Devices and Systems: 2024 Edition — Yield Enhancement*.  
    https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf

35. Semiconductor Industry Association (SIA), 300 mm semiconductor fab and cleanroom operations industry material.  
    https://www.semiconductors.org/

### 벤더·장비 자료

36. Entegris, Wang, H. (2014). “Advanced FOUP Purge Using Diffusers for FOUP Door-Off Application.” *Zero Defects*, June 2014.  
    https://www.entegris.com/content/dam/web/resources/zero-defects-newsletter/newsletter-zd-7650-0614-eu.pdf

37. Montech, TB30R/TB40R cleanroom conveyor qualification material, 2026.  
    https://montech.com/app/uploads/sites/3/2026/04/Cleanroom_conveyor_-TB30R_TB40R_K-100015_0426_US-EN.pdf

38. Daifuku, semiconductor cleanroom material handling and OHT solution.  
    https://www.daifuku.com/solution/industry/semiconductor/

39. SIMCO, “In-Tool Ionization for Particle Reduction in Semiconductor Manufacturing.”  
    https://www.simco-ion.com/Portals/0/WhitePapers/In-Tool%20Ionization%20for%20Particle%20Reduction%20in%20Semiconductor%20Manufacturing.pdf

---

## 14. 이 시각이 우리 사례를 어떻게 바꾸는가

| 우리 사례에 대한 권고 | 근거 자료 |
|---|---|
| 사람·사고·차량 사건을 “시간을 줄여야 하는 고장”으로만 취급하지 말고, 사건률·발생원·전달·웨이퍼 노출을 분리한다. | ISO 14644-5:2025 — https://www.iso.org/standard/88599.html |
| 작업자 발진은 활동 강도와 개인차를 반영한다. 0.5 µm 이상 입자의 실측 범위를 초기 기준으로 쓰되 팹 조건으로 보정한다. | Endo et al. (2024) — https://doi.org/10.11203/jar.39.270 |
| 가운은 형태·세탁 수명·손상·착의 절차를 관리하고, 가운 자체 시험과 착용자 전체 발진 시험을 구분한다. | IEST-RP-CC003.5 — https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003 |
| 카트·로봇·AMHS의 발생률은 임의의 상수가 아니라 속도·하중·가속도·마모 조건의 시험 결과로 설정한다. | JIS B 9926 — https://www.normsplash.com/Samples/JIS/135926792/JIS-B-9926-1991-en.pdf |
| AMHS/OHT는 FOUP와 미니환경의 웨이퍼 보호 효과를 별도 계측한다. 공기 중 농도만으로 판단하지 않는다. | SEMI E146 — https://store-us.semi.org/products/e14600-semi-e146-test-method-for-the-determination-of-particulate-contamination-from-minienvironments |
| FOUP purge는 수분·산소·AMC 제어와 입자 제거를 구분한다. purge 유량을 입자 감소율로 그대로 환산하지 않는다. | Entegris (2014) — https://www.entegris.com/content/dam/web/resources/zero-defects-newsletter/newsletter-zd-7650-0614-eu.pdf |
| 공기 회복시간은 보조 지표로 두고, 웨이퍼 주변 witness plate와 PDR·PWP를 함께 기록한다. | ISO 14644-17 — https://www.iso.org/standard/70606.html |
| 유출은 입자·화학 오염을 분리하고, 격리·제염·표면 검증 후 재가동한다. 보편 대응시간을 임의로 정하지 않는다. | IEST-RP-CC041 — https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC041 |
| 정전기 레버는 사건 지속시간이 아니라 웨이퍼에 부착되는 입자 수를 줄이는 후보로 평가한다. | SIMCO in-tool ionization 사례 — https://www.simco-ion.com/Portals/0/WhitePapers/In-Tool%20Ionization%20for%20Particle%20Reduction%20in%20Semiconductor%20Manufacturing.pdf |
| 최종 개입 성공은 사건 지속시간 단축이 아니라 사건률·노출 적분·PDR·PWP·수율 손실의 감소로 판정한다. | IRDS 2024 Yield Enhancement — https://irds.ieee.org/images/files/pdf/2024/2024IRDS_YE.pdf |
