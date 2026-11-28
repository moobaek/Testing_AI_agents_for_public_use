---
id: X004-webgpt-practice
question_id: X004
domain: dispatch-loading
source: webgpt-practice
title: 트럭 가용시간의 파편화 비용
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #4 — 가용 트럭이 적다는 진단과 별개로 남은 운행시간·위치·적재능력이 잘게 쪼개져 실제 투어를 만들지 못하는 문제를 찾아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X004 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X004 연구보고서 — 현장 실무·표준·벤더 관점의 운송 가능창 파편화

조사 기준일: 2026-11-28. 조사 방식: 일반 채팅에서 직접 공개 웹 검색, 기관·OEM·벤더 문서 및 지정 GPU 원문 검토. Deep Research 미사용.

## 0. 결론 및 기존 조사와의 차이

**조건부 채택: 파편화 기울기는 배차 동점 해소 후보로 가치가 있다. 그러나 현장에서는 적재율보다 먼저 실행 가능한 운송 일정, 차량 조합, 정차별 안전성을 증명해야 한다.**

기존 일반 조사 원문을 GitHub master에서 읽었다. 원문의 blob SHA는 d79c813c6e306774ecaa759bb774de9424c439bb이다. 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md

일반 조사에서 다룬 PDPTW, 3차원 적재 연구, 동적 VRP, 자원 동기화와 공통난수의 학술 검토를 다시 늘어놓지 않는다. 이번 보고서는 실제 공급업체가 따르는 적재·운행 지침, 제품별 수치, 상용 TMS/경로 API의 계약, 현장 사례, 계측 데이터 규격 및 검증 절차를 중심으로 작성한다. GPU 원문과 trace는 과제의 필수 확인 항목이라 제한적으로 재검토한다.

- **확립(법규·표준·공식 지침의 적용 범위 내):** 부분 하역 후의 적재 안전성과 축하중은 총중량만으로 보장되지 않는다. 실제 OEM 지침에는 공차 축하중, 킹핀/제5륜 하중, 적재 분포 및 부분 적재의 고정 조건이 있다. 출처: 영국 DVSA, 2023, 적재 기본 지침 https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; Mercedes-Benz AG, 2023, Load Securing 9.5 §§5.2–5.6 https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf
- **공개된 벤더 구현 관행:** SAP는 운송·상하역·결합/분리·자원 캘린더를 구분하며, PTV는 차량 시작/종료 위치 및 운전자 시간 제약을, Google은 정차별 적재 변화 및 시간창을 모델링한다. 이는 제품 문서로 확인된 기능이며 전체 시장의 채택률이나 성능 우월성은 아니다. 출처: https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-interactively_f95c171e-e105-4ec0-90b7-cfce1959ffc8 ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/vehicles-and-drivers ; https://developers.google.com/maps/documentation/route-optimization/load-demands-limits
- **연구 제안:** 이런 제약을 통과하는 잔여 운송창에 대해서만 F를 계산하고, 원래 배차 점수의 동점에서 잔여 기회를 보존하는 후보를 선택한다.
- **not found:** 자동차 인바운드 TMS가 Alibaba FGD와 동일한 수식을 실제 생산 배차에 적용하여 고정 차량 수에서 독립 검증한 사례, 보편적 F 임계치, OEM별 적절한 F 가중치 및 현장 개선율. 벤더가 자사 최적화 기능을 제공한다는 사실과 FGD가 검증되었다는 사실은 전혀 다르다.

판정: **계측 및 제약 검증기·합성 시험 채택 후보, FGD 배차 정책은 검증 전 보류.**

## 1. 조사 경계, 근거 등급 및 적용 대상

### 1.1 우리 판의 동결 조건

사용자 제공 문제와 내부 00-PROJECT-BRIEF.md(2026-11-28)를 입력으로 사용한다. 내부 요약은 공개 산업 통계가 아니며 독립 검증하지 않았다. 내부 문서 공개 URL: not found. Leipzig 판 24,780틱, 1틱=30초. 견인차·트레일러·화물·정차·운전자를 분리할 수 있는 모델을 제안하되, 실제 코드의 객체 스키마와 현재 지원하는 결합·분리 기능은 이번에 확인하지 않았다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Mikawa, Asan, Spartanburg의 이름은 모형화 대상이지 본 보고서가 실제 운행 데이터를 확보했다는 의미가 아니다.

현행 법규 및 엔진 구현, 차량·기사·트레일러 수, 외부 수요, 초기 상태, 운송 점수, 후보 생성 규칙, 장부를 변경하지 않는 것이 1차 비교의 전제다. 실제 현장 규정과 판 구현이 다를 경우 별도 적합성 감사 항목으로 기록하며, F 실험과 동시에 수정하지 않는다. 실제 법규 적합성 감사 결과: not found.

근거의 표시 방식: [법규] 관할·적용 범위가 있는 법적 요건, [표준/지침] 해당 발행기관의 정의 및 권고, [OEM] 계약·운송 지침의 적용 대상, [벤더] 공개 제품 기능/예제, [현장 사례] 발행자가 공개한 운영 설명, [공식 통계] 조사 모집단의 집계, [제안/합성] 이번 보고서의 설계 또는 계산, [not found] 이번 검색으로 확인하지 못한 근거. 벤더 문서는 표준이나 규제기관의 인증이 아니다.

### 1.2 이번 시각의 자료 목록

| 자료 및 발행자·연도·발행처 | 확인 범위 / 이용 한계 | URL |
|---|---|---|
| 유럽의회·이사회, 2014, Directive 2014/47/EU, OJ L127, Annex III | 도로변 검사와 화물 고정 원칙 및 관련 표준 목록 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014L0047 |
| European Commission DG MOVE, 2014, European best practices guidelines | 화물 고정 실무 지침, DOI 10.2832/80373; 출판 메타데이터와 목적 확인 | https://op.europa.eu/en/publication-detail/-/publication/30c7c1dc-f26e-44af-bd4c-2434b43edd7e/language-en |
| DVSA, 2023, GOV.UK, Securing loads on HGVs and goods vehicles §§1–2 | 부분 하역 시 하중 배분 재검토, 책임 및 작업 계획 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics |
| Mercedes-Benz AG, 2023-04, Load Securing 9.5 | OEM의 실제 적재 조건 §§4–7, 특히 Fig.26 하중 분포도 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| Schmitz Cargobull, 연도 not found, S.CS PAPER 제품 문서 | 차체 치수·팔레트 수 및 적재 인증 예 | https://www.cargobull.com/en/use/paper-and-steel-rolls/s-cs-paper |
| European Commission, 운전·휴식 규정 안내, 페이지 연도 not found; Regulation (EC) No 561/2006 | EU 기본 운행·휴식 조건, 예외 존재 | https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block |
| FMCSA, 2022-03-28 갱신, HOS 요약 | 미국 화물차 운전자 시간 및 예외 비교 | https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| SAP, 문서별 연도 not found, SAP Learning/Help Portal | 적재 계획, 운송 일정, trailer 및 incompatibilities | https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/a4c0b954fad241e6b1335aa80c917cba/4027c9535f267414e10000000a174cb4.html |
| PTV Logistics, 연도 not found, Route Optimisation API V1 | 가용 시간, 위치, 운전·근로·여정 시간 및 제약 | https://developer.myptv.com/en/documentation/route-optimization-api ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules |
| Google Maps Platform, 연도 not found, Route Optimization API | 공개 API 입력/출력·부하 예제 | https://developers.google.com/maps/documentation/route-optimization/parameter-list ; https://developers.google.com/maps/documentation/route-optimization/load-demands-limits |
| Odette/AIAG, 2020-05, LK03 v2.01 및 MMOG/LE 소개 | 수량·시점의 납품 정확도와 이탈 기록; 프로세스 평가 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.odette.org/mmog |
| VDA, 2023-07-18, 4994 GTL v2.0 | 자동차 운송 라벨 권고의 발행 페이지(압축파일 내부 미열람) | https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- |
| GS1, 2022-06, EPCIS Standard 2.0 | 물류 객체·자산 가시성 이벤트 표준 | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis- |
| Eurostat, 2026-09-10, Statistics Explained, 2025 운행특성 | 집계 공차 거리, 국내/국제 분모 | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=2755167207567350 |
| Hellmann Worldwide Logistics, 연도 not found, 자동차 Tier 1 사례 | 혼합 운송·포장·허브 운영 자체보고 | https://www.hellmann.com/tr/node/4351 |
| NLR, 연도 not found, Fleet DNA | 미국 상용차 운행 데이터 요약 및 접근 경로 | https://www.nlr.gov/transportation/fleettest-fleet-dna |
| Weng 등, 2023, USENIX ATC, pp.995–1008 | 지정 논문 실험 조건과 수치 재확인 | https://www.usenix.org/system/files/atc23-weng.pdf |
| Alibaba 및 HKUST ADSL, 2023, 공개 저장소 | 입력 CSV·실험 스케줄러와 실행법 | https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator |

접근 한계: Weng PDF와 LK03 주요 그림은 페이지 이미지로도 확인했다. Mercedes-Benz, Eurostat 및 EU 지침은 검색/공개 PDF 추출 본문을 확인했으나 페이지 이미지 요청이 캐시 오류로 실패했다. SAP 일부 일정·트레일러 문서 및 Hellmann 사례는 공식 검색 색인 본문을 사용했으며 재열기 캐시 오류가 있었다. VDA ZIP, EN/ISO/VDI 표준의 유료 본문, 실제 TMS 계약 설정 및 인증서는 열람하지 않았다. 문서의 연도 미표기 항목은 추정하지 않았다.

## 2. 법규와 OEM 요구를 정차별 실행가능성 검사로 번역

### 2.1 운전자 운행 가능 시간은 하나의 자원량이 아니다

[법규/공식 안내] EU와 미국의 일반 화물 운전자 규정은 아래처럼 서로 다르다. 적용 대상, 면제, 분할 휴식, 국가 예외 등은 실제 법령 및 판별 설정을 따라야 한다. 이 표는 기본 프로필의 비교이지 전 관할의 완전한 법적 규칙 엔진이 아니다.

| 상태 또는 한도 | EU 일반 규칙 | 미국 property-carrying 일반 규칙 | 근거 |
|---|---|---|---|
| 하루 운전 | 9시간(주 2회 10시간 허용) | 연속 10시간 off-duty 후 11시간 | https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| 연속/누적 운전과 중단 | 4.5시간 후 45분, 15+30분으로 분할 가능 | 누적 8시간 운전 후 30분 비운전 중단; 조건에 따라 on-duty not driving 가능 | https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |
| 일일 휴식/기한 | 통상 11시간, 규정 조건에서 9시간 또는 3+9시간 | 근무 시작 후 14시간 운전창, 원칙상 off-duty로 연장되지 않음 | 위 두 공식 안내 URL과 동일: https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block |
| 장기 누계 | 주간 56시간 운전, 2주 90시간 운전 | 7/8일 60/70시간 on-duty, 34시간 재시작 조건 | https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations |

[제안] 30초 틱 환산은 h시간당 120틱. 판의 기본 EU 4.5h/9h/45min/11h는 각각 540/1080/90/1320틱이다. EU 장기 누계를 추가 검증할 경우 56h=6720틱, 90h=10800틱. 미국 11h=1320틱, 14h=1680틱, 30min=60틱, 8h=960틱, 10h=1200틱이다. 환산값은 위 공식 규칙과 내부 틱 정의의 산술 결과이며 기존 엔진 변경 지시가 아니다. 일본·한국 판의 현행 구현과 실제 관할 예외의 완전한 대응표: not found. 해당 판의 법규를 EU 또는 미국 기본값으로 덮어쓰지 않는다.

PTV V1 운전자 시간 문서는 운전, 작업, 여정 전체 시간을 별개로 다루고, 규칙을 넘기지 않으면 무제한으로 처리할 수 있음을 명시한다. 현재 문서의 한계는 운전자별 규칙 값을 서로 다르게 지정할 수 없다는 점이다. 출처: https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules . 따라서 벤더의 성공 응답을 독립적인 법적 승인으로 간주하지 않고, 우리 엔진에서 유효한 규칙 프로필과 전이 상태를 함께 보존한다.

운전자 d의 상태를

$$
h_d=(C_d,D_d,W_d,B_d,O_d,R_d,E_d)
$$

로 정의한다. C: 적격 중단 이후 운전량, D: 일일 운전량, W: 주간 운전량, B: 2주 운전량, O: 작업 누계/기타 기한(관할별), R: 휴식·분할 휴식 상태, E: 연장/감축 사용 이력. 시간은 틱, 횟수는 정수. 각 활동 e의 시간 길이 \ell_e[틱]와 종류에 따른 상태 전이 h'_d=T_reg(h_d,e,\ell_e)로 검사한다. 단순 기본 EU 프로필에서 적격 휴식 전 다음 운전의 필요조건은

$$
\tau\le \min(540-C_d,1080-D_d)
$$

이다. 장기 누계·일일 휴식 기한·기타 제약은 별도 검사한다. 수식은 내부 기본 프로필에 대한 필요조건이다. 하역/대기 중 실제로 휴식 인정 요건을 충족하는 경우에만 전이한다. 쉬는 중인 견인차가 주차되어 있다고 해서 그 기사로 운행 가능한 것은 아니다. 기사 ID 변경 시 h_d를 견인차에 복제하지 않는다.

### 2.2 적재 가능량과 적재 안전성을 분리

[법규] Directive 2014/47/EU Annex III의 화물 고정 기준은 전방 0.8g, 측방 및 후방 0.5g 상당의 관성력을 견디고 전도를 방지하는 것이다. 허용 총중량 내에서도 최소·최대 축하중을 고려해야 한다. 출처: https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014L0047

[제안] 질량 M[kg], 중력가속도 g[m/s²], 방향별 계수 c_\alpha[-], 유효 고정 저항 R_\alpha[N]에 대해 기본 검사 목표:

$$
R_\alpha\ge c_\alpha M g,\quad c_{\mathrm{forward}}=0.8,\quad
c_{\mathrm{side}}=c_{\mathrm{rear}}=0.5.
$$

전도, 지지면, 마찰, 고정구의 강도, 적용 방향과 안전계수는 별도로 검증해야 한다. 이 부등식 하나로 EN 12195 인증을 대신할 수 없다. 실무에서는 적재물을 고정할 차체·고정구와 실제 배치가 필요한 이유가 된다. 규정이 열거하는 표준의 적용 경계:

| 표준/지침 | 적용 대상(Annex III 열거 기준) | 게임에서의 사용과 한계 | 원문 URL |
|---|---|---|---|
| EN 12195-1 | 고정력 산정 | 향후 고정력 모델 또는 증명된 룰셋의 근거 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014L0047 |
| EN 12195-2/3/4 | 섬유 래싱, 체인, 와이어 로프 | 고정구 유형별 호환 및 인증값 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014L0047 |
| EN 12640 / EN 12642 | 고정점 / 차체 강도 | 차량/트레일러의 인증 속성을 화물과 구분 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014L0047 |
| ISO 1161 / ISO 1496 | ISO 컨테이너 관련 표준 | 컨테이너와 일반 팔레트 적재함을 구별 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014L0047 |
| VDI 2700 / OEM MBL 9.5 | 도로 화물 고정 및 OEM 운송 요구 | OEM 지정 장비·화물 고정 룰의 별도 프로필 | https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; https://www.cargobull.com/en/use/paper-and-steel-rolls/s-cs-paper |
| VDA 4994 v2.0 / EPCIS 2.0 | 운송 라벨 권고 / 가시성 데이터 | 화물 식별 및 상태전이 추적, 물리 검증과 분리 | https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- ; https://ref.gs1.org/standards/epcis/2.0.0/ |

EN/ISO/VDI/SAE/ASTM/IEC/SEMI에서 운송 FGD 수식 자체를 규정한 표준: not found. 개별 유료 표준 조항·모든 판에 맞는 인증 제원: not found. 관련성이 확인된 표준의 이름과 범위만 법령 또는 OEM 문서에서 인용했다.

[OEM] Mercedes-Benz Load Securing 9.5(2023-04)는 부분 적재, 틈이 있는 적재, 혼합화물, 하중 분포도, 고정 장비, 차체 검사 절을 각각 제공한다. §5.5의 Fig.26은 공차 및 차축/제5륜 하중을 바탕으로 무게중심 위치와 허용 적재 하중을 검토한다. §5.2의 부분 적재에서 특정 형태의 공차 틈 허용 예는 최대 30 mm이고, §6.3의 미끄럼 방지 매트 예는 최소 두께 6 mm 및 미끄럼 마찰계수 \mu\ge0.6이다. §4의 완전 적재 시 연속 적재 길이당 질량 2,000 kg/m을 넘는 경우 하중 분포도를 고려하도록 하는 조건도 있다. 이는 MBL 9.5의 적용 화물/장비에 대한 수치이며 일반 트럭의 모든 화물에 일괄 적용할 숫자가 아니다. 출처: Mercedes-Benz AG, 2023, Load Securing 9.5 §§4, 5.2, 5.5, 6.3, https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf

[벤더] Schmitz Cargobull S.CS PAPER 제품 문서의 내부 길이는 13.62 m, 내부 높이는 조건부 최대 3,050 mm, 팔레트 위치는 Euro 34개 또는 ISO 26개이다. 제품 페이지는 EN 12642 Code XL, VDI 2700 및 M-B Directive 9.5를 별도로 설명한다. 출처: https://www.cargobull.com/en/use/paper-and-steel-rolls/s-cs-paper . 이 수치를 합성 테스트의 특정 장비 프로필로는 쓸 수 있지만, Leipzig 판의 실제 트레일러 종류·공차·허용 축하중 또는 실적재량이라고 주장할 수 없다. 실제 보드 차량 제원: not found.

[지침] DVSA는 부분 집하·하역 후 차량 축하중과 고정 상태가 변하고, 총중량이 줄면서 개별 축이 과부하되는 diminishing load effect가 발생할 수 있음을 지적한다. 출처: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics . 또한 복수 납품 정차를 포함하여 운송 전 과정의 안전 책임과 적재 계획 기록을 제시한다. 출처: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/1-responsibility-for-load-security

### 2.3 견인차·트레일러·화물의 하중 기여를 분리하는 계산

[제안] 실제 MBL 하중 분포도의 축/제5륜 구분을 단순 정역학 회귀 시험으로 번역한다. 세미트레일러를 킹핀 K와 트레일러 축군 A의 두 지점에 지지된 강체로 이상화한다. 킹핀 기준 거리 x_i[m]에 있는 화물 질량 m_i[kg], 킹핀–축군 거리 L_h[m]. 공차 상태 트레일러의 킹핀/축군 반력 질량 환산을 K^0,A^0[kg]라 두면

$$
K=K^0+\sum_i m_i(1-x_i/L_h),\qquad
A=A^0+\sum_i m_i x_i/L_h.
$$

견인차 전축에서 후축까지 L_v[m], 제5륜 수직 하중 작용점의 거리 x_k[m], 트레일러 미결합 견인차의 공차 반력 환산 f^0,r^0[kg]에 대해

$$
f=f^0+K(1-x_k/L_v),\qquad
r=r^0+K x_k/L_v.
$$

반력 힘은 각 값에 g를 곱한 N이다. 이 정역학 단순화는 연속 하중 분포의 무게중심을 써도 된다. 각 축·축군·킹핀·총조합 질량·차체 바닥 한도 및 최소 조향축 하중을 독립 검사한다. 실제 다축 현가 장치, 제동, 경사, 주행 동역학, 인증 곡선은 이 식의 범위 밖이다. 근거가 되는 실무 자료: MBL 9.5 §5.5, https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; DVSA, https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics . 식 자체는 본 보고서에서 도출한 이상화다.

합성 회귀 시험 AX-1(실차 인증 제원이 아님): L_h=8 m, K^0=2000 kg, A^0=4000 kg. 화물 X=2000 kg, x=-1 m; 화물 Y=8000 kg, x=9 m. 초기 K=3250 kg, A=12750 kg. X 하역 후 K=1000 kg, A=13000 kg. 축군 상한을 합성값 12800 kg으로 놓으면 총중량은 2000 kg 감소하지만 축군 한도 위반이 발생한다. 초기 견인차/기타 조건은 적합하다고 가정한다. 정답은 X만 먼저 하역하고 출발하는 계획 거부다. 화물 재배치를 허용하는 별도 정책에서는 실제 재배치 및 재고정 시간과 새 하중 검사를 포함해야 한다. 공차와 적재 개별 기여를 저장하면 왜 거부됐는지 설명할 수 있다.

### 2.4 정차마다 검사할 물리적 계약

정차 j에서 하역 집합 U_j, 집하 집합 P_j, 기존 적재 집합 L_j^-라 두고

$$
U_j\subseteq L_j^-,\qquad L_j^+=(L_j^-\setminus U_j)\cup P_j,\quad
Q_{hj}^{r}=\sum_{i\in L_j^+}q_i^r\le C_h^r.
$$

r=질량(kg), 체적(m³), 슬롯(개), q_i^r는 화물 요구량, C_h^r는 해당 트레일러 허용량. 다음 출발 전 (a) 화물 ID와 수량 보존, (b) 총·축하중, (c) 바닥 위치·배치·하역 순서, (d) 잔존 화물의 고정, (e) 호환 도크/차체/장비, (f) 운전 시간 및 확정 일정 재검사. 운전자가 동일 화물과 함께 이동 중인지, 트레일러를 떼면 화물이 어디에 남는지도 별도 체크한다. 근거: MBL 9.5 위 문서, DVSA 두 지침, SAP 적재 계획 https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning . 구체 필드·검사 순서는 제안이다.

안전 검증 자료가 없으면 unknown을 기록한다. 알려진 불합격과 자료 미확인은 구별한다. 운영 결정을 새롭게 허가하는 근거로 unknown을 사용하지 않는다. 기존 판의 단순화된 물리 모델이 true라고 하더라도 실차 적합성 판정은 별도다.

## 3. 실제 TMS/라우팅 API에서 가져올 실행 가능창 계약

### 3.1 제품 비교: 학술식 하나로 끝나지 않는 이유

| 벤더 | 공개 기능·문서 | 우리 판에 이식할 계약 | 한계/근거 URL |
|---|---|---|---|
| SAP TM | Freight unit과 vehicle/trailer/container 자원에 대한 적재 계획. 최대 축하중, 중량을 고려하는 근사 계획 | 적재 계획 ID, 화물 목록, 차종 제원, 정차 후 검사 결과 분리 | 안전 인증의 대체 아님. https://learning.sap.com/courses/planning-and-execution-in-sap-s-4hana-transportation-management/load-planning |
| SAP TM 일정 | 운송·상하역·준비·마무리·결합·분리, 자원 휴무, 예약과 취급 용량 | 활동 종류별 예약과 지속시간을 저장 | 검색 색인 확인, 상세 솔버 내부 구현 not found. https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-interactively_f95c171e-e105-4ec0-90b7-cfce1959ffc8 |
| SAP SCM trailer | 적합한 트레일러를 결합/분리하며 해당 활동을 일정화. 호환성 제약을 사용 | trailer_id, tractor_id, 위치·결합 상태·활동시간 | 구 SCM 문서의 기능/제한을 모든 최신 버전에 일반화하지 않음. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/a4c0b954fad241e6b1335aa80c917cba/4027c9535f267414e10000000a174cb4.html |
| SAP incompatibilities | 화물/자원/도크/운전자 부적합 조건 | 측면 하역 전용 차와 후면 전용 도크, 장비 규격, 기사 자격 등을 명시 | 공개 제품 문서, 실제 공장 설정 not found. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/8ba9663c23fe4930b93e6e594069a754.html?locale=en-US&version=LATEST |
| PTV Route Optimisation V1 | 시작/종료 위치, 개별 차량 운송 제약, 출발 구간, 운전자 가용 구간 | 창마다 도달 가능한 출발/종료 상태 보존 | 문서상 운전자 가용 구간 최대 30개. 실제 필요 구간 수는 not found. https://developer.myptv.com/en/documentation/route-optimization-api/concepts/vehicles-and-drivers |
| PTV Routing API | 차량 제원, 도로 제한, 통행료, 교통, 휴식 포함 이동 시간 | 이동시간과 순운전시간, 통행 가능 여부 분리 | 실제 호출/정확도 시험은 미수행. https://developer.myptv.com/en/documentation/routing-api |
| Google Route Optimization | Shipment pickup/delivery, loadLimits, allowedVehicleIndices, costPerHour, costPerKilometer, unloadingPolicy | 후보 경로의 누적 적재와 서비스 시작 시간 검증 | mixed pickup/delivery에서 softMaxLoad 제한. 실제 축/3D 검증은 별도. https://developers.google.com/maps/documentation/route-optimization/parameter-list ; https://developers.google.com/maps/documentation/route-optimization/concepts/load-demands-limits |

제품의 기본 목적함수와 실제 시장에서의 FGD 사용률: not found. 공개 API 스키마는 실제 운영에서 사용하는 입력 형태의 근거이며 내부 알고리즘의 특정 구현이나 최적성을 증명하지 않는다.

### 3.2 시간창: 비어 있는 시간과 새 운송을 끼울 수 있는 시간

[제안] 결정 t에서 h(분석 길이, 틱)를 고정하고 T=min(t+h, H_run)으로 둔다. 후보 창 w에는 다음 상태를 기록한다.

| 분류 | 창의 필드 및 단위 |
|---|---|
| 견인차/동력차 | v ID, 현재 도로·위치 x, earliest available, next committed stop, 종료 위치/시간 |
| 운전자 | d ID, 위 h_d, 가용 구간, 법규 프로필 버전 |
| 트레일러 | h ID, 위치·연결 상태, 잔여 질량/체적/슬롯, 무게중심·축 반력, 고정구/차체, 다음 예약 |
| 화물 | request_id, pickup/delivery, release, 각 시간창, 질량/부피/포장/방향, 불가분 단위 |
| 정차 | 도크 위치 및 시간창, 취급 시간, 하역 방향, 예약·가능 장비, 준비/마무리·결합/분리 |
| 검사 | 시작/종료, 계획/실제 구분, hard/soft 플래그, 검증기 버전, 거부 이유 및 unknown |

창은 단순히 현재 노는 차량만이 아니라, 확정 운송 사이의 공백을 포함한다. 이미 주행 중인 경로의 남는 적재공간에 추가 화물을 싣는 것은 별도 insertion 모드로 계측한다. 동일 견인차의 같은 시각을 idle 모드와 insertion 모드에서 두 번 합산하지 않는다. 운전자·트레일러·도크가 공유되면 서로 다른 차량창이 같은 자원을 요구할 수 있다. 트레일러만 있고 동력차가 없으면 시간 가용성은 곧 운송능력이 아니다.

Google의 시간창 문서는 shipment의 시간창이 방문의 **시작**에 적용되고 방문 서비스는 차량·전체 허용 시간 안에서 그 이후까지 이어질 수 있다고 명시한다. 이는 제품 계약에 따라 완료창과 시작창이 다를 수 있음을 보여주는 실제 예이다. 출처: https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows . 우리 판에서는 도크 마감 조건을 확인한 뒤 타입을 저장한다. 소프트 작지 납기를 임의로 하드 도크 마감으로 바꾸지 않는다.

경로에서 도착 a_j, 시작 b_j, 종료 z_j [틱], 이동 \tau_{j-1,j}[틱], 별도 활동 시간 e_j[틱], 서비스 시간 \sigma_j[틱], 정차 허용 시작창 [l_j,u_j]라 하면

$$
a_j=z_{j-1}+\tau_{j-1,j}+e_j,\quad
b_j\ge\max(a_j,l_j),\quad b_j\le u_j,\quad z_j=b_j+\sigma_j.
$$

완료창이라면 z_j\le u_j로 검사. e_j와 \sigma_j의 활동 중복 금지. 도크 용량 k_b(t)[개]에 대해 동일 시각 예약 수 \sum_i 1[t\in I_{ib}]\le k_b(t). 또한 견인차·운전자·트레일러 각각에 대해 배타적으로 겹치는 예약은 최대 1개. 트레일러 없는 견인차가 일반 화물을 운송 가능한 것으로 처리하지 않는다(자체 적재함 있는 차량은 별도 종류). 위 수식과 필드의 구체 설계는 제안이며 실무 근거는 SAP/Google/PTV 문서이다.

### 3.3 공개 벤더 예제에서 바로 사용할 검증 사례

Google의 Load demands and limits 공개 예제에서 차량 한도는 100 kg, 세 화물은 50, 10, 80 kg이다. 동시에 세 건을 적재하면 140 kg이므로 불가. 문서의 응답에서는 50→10을 싣고 모두 내린 다음 80을 싣고 내린다. 구간별 적재량 0, 50, 60, 10, 0, 80, 0 kg이며 최대 80 kg이다. 응답 메트릭은 수행 shipment 3, 이동 1407초, 취급 1200초, 전체 2607초, 거리 4812 m이다. 이는 벤더 문서의 예제 응답이지 자동차 공장 실적이 아니다. 출처: Google Maps Platform, 연도 not found, https://developers.google.com/maps/documentation/route-optimization/load-demands-limits

우리 엔진 회귀 시험 GP-1: 예제 요청량과 순서를 그대로 사용하여 모든 중간 정차의 부하를 대조하고, 50을 내리기 전에 80을 추가 집하하면 130 kg 이상이 되어 거부되는지 확인한다. 차량 크기 단위 테스트로 사용하되 실제 kg 한도를 대형 차량 제원으로 바꾸지 않는다. 벤더의 초 단위 시각을 틱으로 옮길 때는 기존 반올림 규칙을 동결하고 원래 초 값도 기록한다. 경로 선택·거리·시간까지 동일하게 재현했다는 주장은 하지 않는다.

PTV의 공개 work-logbook 예제는 이미 운전한 시간이 반영된 경로와 서비스 시간 중 적격 휴식이 가능한 경로를 각각 설명한다. 이를 바탕으로 GP-2: 동일 차량·동일 위치·같은 도크 대기 45분이라도 EU 판에서 휴식으로 인정되는 대기와 실제 하역 작업 대기를 분리해 다음 4.5시간 운전 가능성을 확인한다. 세부 법적 적용은 기존 판 규칙에 따름. 출처: https://developer.myptv.com/en/documentation/routing-api/code-samples/routing/drivers-working-hours ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en?trk=article-ssr-frontend-pulse_little-text-block

## 4. 현장에서 쓰는 수치와 F가 추가하는 정보

### 4.1 운송 KPI는 동일 분모끼리 비교해야 한다

[공식 통계] Eurostat의 2025년 운행 특성 자료(2026년 8월 추출, 2026-09-10 발행, Fig.7)는 EU 공차 차량-km 비율 21.8%, 국내 운송 26.0%, 국제 운송 12.9%를 보고한다. 출처: https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=2755167207567350 . 이는 주행거리의 집계이지 공차 운행시간, 도크 대기, 트레일러 적재율, F의 분모가 아니다. 일반 화물운송 모집단을 특정 자동차 밀크런의 목표값으로 사용하지 않는다.

[내부 자료] 프로젝트의 15짝 실험 요약은 빈 복귀 정책을 제거했을 때 빈 복귀 트럭시간 24.56%→거의 0%, 도크 대기 약 1.7배, 정시율 +3.06%p, 총비용 +3.27% 및 그 구간에 0 포함을 제시한다(00-PROJECT-BRIEF.md, 2026-11-28, 공개 URL: not found). 내부 잠정 결과이며 FGD 효과가 아니다. 공차 거리와 빈 복귀 시간은 구별해야 한다는 직접적인 동기이다.

[표준/지침] Odette/AIAG LK03 v2.01(2020), Fig.2–3은 실제 납품 수량과 요청 시점의 정확도, ASN 및 취급·식별 이탈, 선택적인 생산 차질 평가를 구분한다. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf . MMOG/LE는 공급망 역량의 평가와 지속 개선을 위한 도구이며 개별 배차 알고리즘의 승인 규정은 아니다. 출처: https://www.odette.org/mmog . 그러므로 공급물류 서비스와 생산 작지 OTIF를 분리해 기록한다.

다음 식은 현장 분모를 차용한 프로젝트 계측 제안이다.

$$
r_{\mathrm{empty,km}}=\frac{\sum_l d_l\,1[M_l=0]}{\sum_l d_l},\qquad
u_{\mathrm{mass,km}}=\frac{\sum_l M_l d_l}{\sum_l C_l^{mass}d_l}.
$$

l=주행 구간, d_l[km], M_l[kg] 실제 화물 질량, C_l^{mass}[kg] 해당 조합의 명시한 기준 허용 적재량. 부피·슬롯 이용률은 별도 분모로 산출. 주차·정비·휴식은 거리 분모에 들어가지 않는다. 적재 한도가 배치에 따라 달라지므로 C_l의 정의(명목 정격/법적 조합 상한)를 사전에 고정하며 동적으로 가능한 적재량과 혼동하지 않는다.

$$
u_{\mathrm{busy}}=\frac{\sum_v\sum_{t\in J}1[\mathrm{occupied}_v(t)]}{N_v|J|},
\qquad
r_{\mathrm{drive}}=\frac{\sum_v\sum_{t\in J}1[\mathrm{driving}_v(t)]}{N_v|J|}.
$$

J=관측 틱 집합, N_v=고정 동력차 수. 정비 제외 가용시간 분모로 계산하는 별도 지표도 가능하지만 이름을 구별한다. occupied에는 어떤 활동을 포함하는지 판별한다. 트레일러와 기사에 대해서도 별도 자산시간 분모를 사용한다. 분모 0은 NA.

물류 납품 정확도 진단: 요구 이벤트 집합 D_del, 계약 수량 q_i, 계약 허용시간창 E_i, 적시에 실제로 인수한 양 Q_i라 하면 제안 지표

$$
R_{\mathrm{delivery}}=\frac{\sum_{i\in D_{del}}1[Q_i\ge q_i\ \land\ \mathrm{receipt\ satisfies}\ E_i]}{|D_{del}|}.
$$

계약이 조기 납품이나 초과 수량을 허용하지 않을 경우 정확한 계약 검사를 적용한다. 분모는 작지 수가 아니라 납품 요청 수이다. 이 식은 LK03의 수량·시점 구분을 반영한 우리 진단 정의이지 LK03의 특정 공급사 계약 점수식을 그대로 재현한 것이 아니다.

### 4.2 공개 현장 사례

| 발행자/연도/사례 | 공개 내용 | F에 대한 적용과 한계 |
|---|---|---|
| Hellmann Worldwide Logistics, 연도 not found, 자동차 Tier 1 업체의 중국 생산 공급망 사례 | 전 세계 100개 초과 공급업체에서 중국 4개 공장으로 공급, 밀크런/직송 혼합, 포장 개선, 유럽·미국 각 허브 운영을 설명 | 운송 빈틈이 있어도 포장·허브·운송 방식이 다르면 이용할 수 없음. 다만 고정 fleet FGD 효과, 통제된 비용 수치, 사건 원시 로그 not found. https://www.hellmann.com/tr/node/4351 |
| Odette/AIAG, 2020, LK03 | 납품 정확도와 공급망 이탈을 분리 | 처리된 트럭 건수만 올려서는 생산 차질 개선을 증명하지 못함. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Mercedes-Benz AG, 2023, MBL 9.5 | 부분 적재 및 하중 분포에 대한 상세 운송 조건 | 잔여 kg가 실제 적재 가능한 kg와 다른지 시험하는 현실적 조건. https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |

Hellmann 사례는 사업자가 기술한 구조적 개선이며 독립 비교 실험이 아니다. 실제 BMW/Škoda/Toyota/Hyundai 해당 지역의 통합 운송창·정차별 하중 실측과 배차 후보 로그, 현장 FGD 도입 효과, 차종별 적정 F 임계치: not found. 공개 제품 기능으로 그 수치를 만들어내지 않는다.

## 5. 실무 제약을 반영한 수요 가중 파편화

### 5.1 정의: 파편화와 수요 부재의 분리

[제안] 기존 일반 조사와 연결하여 FGD의 수요 가중 비가용 잔여량이라는 관점만 사용한다. 한 결정에서 현재까지 공개된 미처리 요청들을 고유 request_id로 모은 D^*(t)를 고정한다. 동점 후보가 공통으로 수행하는 현재 요청은 모든 후보의 평가 probe에서 동일하게 제외한다. 실제 후보 투어에서 얻은 stop sequence를 이용해 검증하되, 한 요청의 여러 후보 순서가 수요로 중복 집계되지 않도록 한다. 가중치 p_m=w_m/\sum_n w_n, w_m\ge0. 1차 실험은 요청 1건당 동일 가중, 이후 별도 실험에서 수량·납품 중요도·관측 빈도 가중을 검토. 알려진 수요가 없으면 F=NA이며 기존 동점 규칙을 따른다.

시간 평가 단위는 견인차·틱을 사용한다. 각각의 견인차에서 확정 점유와 사용 불가 달력 구간을 제외한 창을 겹치지 않게 W(s)로 나눈다. 창 w 길이 u_w[틱]의 총합은 U(s). 창의 시작 상태와 다음 확정 일정이 부착되어야 한다. 시간창이 이미 점유된 경로의 삽입 여유분은 별도 계측으로 둔다. 총량 U는 단순 잔여 차량시간의 양이며 법적·물리적 제약까지 충족한 수송량이 아니다.

$$
U(s)=\sum_{w\in W(s)}u_w.
$$

실행가능성 오라클 I_{wm}(s)는 요청 m이 창 w에서 전체 수거→배송과 다음 확정 일정 복귀까지 수행 가능하면 1, 모두 불가하면 0, 탐색/데이터 부족이면 ?이다. 위치·이동·기사 상태·차체·각 정차 하중·화물 ID·도크 및 공유 자원 예약을 검사한다. I=1의 증명 경로(활동 열과 각 정차 상태), I=0의 거부 사유를 저장한다. 후보 투어 집합이 제한되었으면 0은 그 집합에 대한 불가이지 물리적으로 모든 경로가 불가하다는 증명이 아니다.

$$
F(s;D^*)=\sum_{m\in D^*}p_m\sum_{w\in W(s)}u_w[1-I_{wm}(s)],
\quad A(s)=U(s)-F(s),\quad \phi(s)=F(s)/U(s).
$$

F,A,U의 단위는 견인차·틱, \phi는 무차원(×100하면 %). U=0이면 \phi=NA. F는 임의의 한 요청 유형에 쓸 수 없는 창 길이의 기대값, A는 한 요청을 수용 가능한 창 길이의 기대값이다. A는 실제 확보되는 적재량이나 여러 요청의 동시 처리 건수가 아니다. 창에서 일부만 사용할 수 있어도 이 간이 F는 전체 창을 적합으로 표시하는 한계가 있다. 별도 대안은 적합한 완결 투어가 차지할 수 있는 틱들의 합집합 길이 c_{wm}\le u_w를 구해 I_{wm} 대신 c_{wm}/u_w를 사용한다. 같은 틱이 여러 경로에 속해도 한 번만 센다. 요청별 기회 합집합 역시 동시 서비스량은 아니다.

현재 알려진 모든 요청에 대하여 완전히 불가한 자유시간과 확률적으로 일부 요청에 부적합한 창을 구별한다.

$$
F_0(s)=\sum_w u_w\,1[\forall m:I_{wm}=0].
$$

D^* 비어 있지 않고 unknown이 없는 경우에만 정의한다. F_0=0이라도 F가 클 수 있다. 반대로 수요가 없는 상황을 파편화 100%로 낙인찍지 않는다. 고정 휴식, 정비, 확정 점유는 W에서 제외하고 원래 활동 코드로 계측한다. 긴 법정 휴식 자체를 제거할 수 있는 낭비라고 부르지 않는다.

Unknown 처리: ?를 1로 치환한 F_lo와 0으로 치환한 F_hi를 산출하여 F_lo\le F\le F_hi. 구간이 겹치는 두 동점 후보는 기존 동점 해소로 복귀한다. 계산 실패를 무조건 0으로 처리하면 탐색 예산이 작은 후보가 부당하게 불리해진다.

근거: 수요 분포 및 이산 잔여 변화량의 원리 Weng et al. (2023) https://www.usenix.org/system/files/atc23-weng.pdf ; 실무 제약의 근거 Google https://developers.google.com/maps/documentation/route-optimization/route-plan ; PTV https://developer.myptv.com/en/documentation/route-optimization-api/concepts/vehicles-and-drivers ; DVSA https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics . 위 트럭 F는 새로운 제안이며 산업 표준 또는 검증된 물류 지표가 아니다.

### 5.2 기울기의 산정과 기존 점수 비교

동일 결정 시간·h·D^*·난수 상태에서 후보 a의 확정 예약만 가상 적용한 상태 s_a를 생성한다. 시간을 실제로 전진시키지 않고, 후보 적용 후 변경되는 자산 예약과 도달 상태를 예측한다.

$$
\Delta F_a=F(s_a;D^*)-F(s;D^*),\quad
\Delta A_a=A(s_a)-A(s)=\Delta U_a-\Delta F_a.
$$

S_0를 기존 점수(클수록 우선이라고 가정)라 두고, 1차 적용:

$$
\mathcal T=\{a:\mathrm{feasible}(a),\,S_0(a)=S_{\max},\,\mathrm{same\ current\ service}\}.
$$

$$
a^*=\arg\min_{a\in\mathcal T}\Delta F_a.
$$

단, 같은 점수·같은 현재 서비스의 후보끼리 비교하고 ΔU가 크게 다르면 ΔA도 함께 검사한다. F 감소는 나쁜 조각을 단순히 소비하여 U를 줄이는 것만으로도 나타날 수 있기 때문이다. 핵심 실험 B는 동점에서 ΔF를 비교하되 ΔA가 더 나빠지는 후보는 기존 선택 대비 추가 이득으로 해석하지 않는다. 더 엄격한 동일 ΔU 제한 및 ΔA 우선 정책은 별도 팔로 등록한다. 기존 점수의 수치적 동점 정의를 그대로 사용한다. 동점이 없으면 변경하지 않는다.

| 비교 점수(동일 후보 집합) | 산식과 단위 | 놓치는 것 |
|---|---|---|
| 거리 | 추가 이동 \Delta d_a [km] 최소 | 다음 후보의 호환 차량·기사·도크 상태 |
| 점유시간 | 추가 동력차 점유 \Delta B_a [견인차·틱] 최소 | 같은 점유 길이의 위치/연속성 차이 |
| 순수 packing | 후보 수행 중 구간별 잔여 슬롯 비율 또는 잔여 질량 비율의 거리 가중 평균 최소; 둘은 각각 별도 [-] | 법적 연속 시간, 다음 위치, 연결 가능성 |
| 기존 점수 | S_0 원형 그대로 | 동점의 미래 운송 기회 |
| FGD | \Delta F 최소 [견인차·틱] | 전체 수요의 공동 경쟁, 예측 오류, U 변화에 따른 착시 |
| 커버리지 | \sum_m p_m 1[\exists w:I_{wm}=1] 최대 [-] | 동일 적합 요청에 대한 여유 창의 중복/집중 정도 |

거리 및 시간 목적의 실무 사례는 Google의 costPerKilometer, costPerHour, costPerTraveledHour 구분 https://developers.google.com/maps/documentation/route-optimization/parameter-list 에서 확인된다. 그 값을 우리 장부 비용률로 복사하지 않는다. 위 비교식은 연구 제안이며 금액 단위인 기존 비용에 F를 직접 합하지 않는다.

공유 자원 중복을 보정하는 오프라인 독립 오라클: 요청 m의 가능한 투어 집합 P_m, 각 투어 p의 선택 x_p∈{0,1}, 자원 r 및 틱 k 점유 표시 b_{prk}, 잔여 자원 수 c_{rk}를 둔다.

$$
V(s)=\max\sum_m w_m\sum_{p\in P_m} x_p,\quad
\sum_{p\in P_m}x_p\le1,\quad
\sum_p b_{prk}x_p\le c_{rk}.
$$

r은 견인차·기사·트레일러·도크이며, 동시에 선택 가능한 복수 운송이 있다면 전체 적재/재고/선후 상태 전이도 다시 검증한다. w_m=1이면 완료 가능한 요청 수, V의 단위는 가중 요청 수. 작은 사례에서 독립 전수 열거·상태 재생으로 확인하며 실제 미래 난수를 사용하지 않는다. F와 V는 다른 측정량이다.

### 5.3 어느 자산이 병목인지 현장형 원인 진단

같은 I=0이라도 원인을 TIME_CONTIGUITY, LOCATION, DRIVER_HOS, TRACTOR_UNAVAILABLE, TRAILER_MISMATCH, PAYLOAD, AXLE_LOAD, UNLOAD_ACCESS, SECURING, DOCK, PRECEDENCE, INVENTORY, UNKNOWN으로 나눈다. 첫 실패 원인만 기록하면 검사 순서에 따라 결과가 달라진다. 독립 검사가 가능하면 다중 사유를 보존하고, 한 제약을 풀었을 때 가능해지는지 shadow 분석으로 표시한다. 예를 들어 F-F^{relax_trailer}는 트레일러 제약 완화 시 감소하는 조건부 파편화량이지 실차 트레일러의 인과적 비용이 아니다. 두 제약을 함께 완화할 때 상호작용하므로 원인별 수치를 합계 F로 단순 합산하지 않는다. 완화 결과는 진단용으로만 계산하고 배차에서 사용하지 않는다. 실제 법정·물리 제약은 그대로 유지한다.

## 6. Alibaba GPU 결과: 수치는 확인하되 현장 효능의 증거로 쓰지 않음

Qizhen Weng, Lingyun Yang, Yinghao Yu, Wei Wang, Xiaochuan Tang, Guodong Yang, Liping Zhang (2023), Beware of Fragmentation: Scheduling GPU-Sharing Workloads with Fragmentation Gradient Descent, USENIX ATC, pp.995–1008. 공식 발표 https://www.usenix.org/conference/atc23/presentation/weng ; 원문 https://www.usenix.org/system/files/atc23-weng.pdf .

| 원문 위치 | 결과 | 실무 해석 제한 |
|---|---|---|
| §6.1–6.2, Fig.9 | 약 6,200 GPU 클러스터, 8천여 작업, 미할당 GPU 33–49% 상대 감소(150–290개 추가 배정) | 생산 trace 기반 에뮬레이션; 실제 트럭 효과 아님. https://www.usenix.org/system/files/atc23-weng.pdf |
| §6.2 | 배정률 20%에서 점유 노드 55–70% 감소, 누적 요청 90%에서 파편화율 24–44% 감소 | 노드 집중이 차량의 지리적 분산과 같은 효과라고 볼 수 없음. https://www.usenix.org/system/files/atc23-weng.pdf |
| §6.3–6.5 | 공유 전용 변형에서 미할당 GPU 125–290개 감소, 다중 GPU 요구량 비중 50% 조건에서 미할당 26–45% 감소, 유형 제약 요구량 33% 조건에서 파편화 GPU 32–40% 감소 | 합성 변형의 민감도 비교; OEM 차종 비율 보정값 아님. https://www.usenix.org/system/files/atc23-weng.pdf |
| §6.1 | 복원추출로 부하 증가, 각 실험 10회 반복, 누적 요구량이 총 용량의 100%에 도달했을 때 미할당량 비율 | 하루·다일 운행, 납기, 돌아오는 자원, 업무종료 및 생산 차질을 같은 방식으로 검증한 것이 아님. https://www.usenix.org/system/files/atc23-weng.pdf |

분모: 미할당 GPU 상대 감소율 (B_unalloc-FGD_unalloc)/B_unalloc. 전체 GPU 대비 점유율의 %p 증가와 구별한다. 파편화율은 논문상의 잔여 GPU 분모를 가진다. Fig.9 및 Fig.11–13의 원문 이미지를 확인했다. 실차 운송이 33–49% 개선된다는 주장은 not found.

실무 이식에서 깨지는 가정:

| GPU 배치 관점 | 현장 반례 | 판의 처리 |
|---|---|---|
| 노드별 고정 자원 | 견인차가 이동하고 트레일러는 다른 위치에 대기할 수 있음 | 위치/연결/기존 예약 상태 전이 |
| 작업의 분할 가능 자원 요구 | 불가분 팔레트, 차량, 기사 | 분할 정책 그대로, 자산 중복 예약 금지 |
| 배정 이후 잔여량의 단순 감소 | 하역·휴식·트레일러 교환 후 잔여량 복구 | 정차마다 재검증; 동일 분석 종료 |
| 자원 종류 일치 | 차체가 맞아도 도크 방향이나 고정 규칙이 부적합 | 호환성의 다중 조합 |
| 새 작업 배정 성공 | 납품 완료 뒤에도 조립에 다른 부품이 부족할 수 있음 | 기존 생산 OTIF와 정지비용 별도 |
| 전체 요청을 늘려 포화시키는 시험 | 지역 밀크런에는 도크 예약, 납기, 복귀/기사 기한 | 실험 외부 수요 동결 및 독립 검증 |

GPU 근거: 위 원 논문. 현장 반례의 근거: SAP https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/a4c0b954fad241e6b1335aa80c917cba/4027c9535f267414e10000000a174cb4.html ; MBL 9.5 https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; PTV https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules . 마지막 행은 본 보고서의 설계 판단이다.

## 7. 공개 trace와 트럭 대응 데이터 계약

### 7.1 GPU trace 및 실행 아티팩트

Alibaba clusterdata GPU v2023 README에는 생산 노드 1,523개 목록과 작업 8,152개 목록이 있다. 노드의 cpu_milli, memory_mib, gpu, model 및 작업의 num_gpu, gpu_milli, gpu_spec, qos, pod_phase, creation/deletion/scheduled_time 필드를 제공한다. G1~G3는 내부 GPU 모델의 비공개 코드이다. CSV에서 YAML을 만드는 prepare_input.sh도 안내한다. 출처: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md

HKUST ADSL Kubernetes Scheduler Simulator는 FGD, Best-fit, Dot-product, GPU Packing, GPU Clustering, Random-fit 정책, Go 빌드 및 Docker 이미지, 실험 실행/분석 안내를 제공한다. 기존 연구에 대한 artifact는 https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; 실험 README https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md . 실행 절차는 README에 따라 데이터 준비, go mod vendor 및 make, 실험 스크립트 생성/실행, 결과 분석으로 구성된다. 본 조사에서 다운로드·빌드·실행하여 결과를 재현하지 않았다. 해당 독립 실험 결과: not found.

### 7.2 현장 공개 데이터와 부족한 부분

NLR Fleet DNA는 미국의 상용차 duty-cycle 데이터 및 요약을 제공한다. tractor 분류에는 탈착식 트레일러 차량 등이 포함되며 70개 tractor의 1,150일 운행 자료를 제시한다. 사이트는 차량별 일일 duty-cycle 요약 접근도 안내한다. 출처: https://www.nlr.gov/transportation/fleettest-fleet-dna . 이는 운행/정차 패턴을 검토할 출발점이지만 공개 설명만으로 화물 ID, 도크 예약, 요청 후보 목록, 실제 트레일러 연결 상태와 운전자 휴식의 통합 원시 데이터가 제공된다고 확인할 수 없다.

Eurostat는 모집단 집계, Google의 공개 예제는 소형 정차 순서 및 부하 검증, Mercedes-Benz는 물리적 적재 규칙, Fleet DNA는 운행 주기 참고자료로 서로 다른 역할을 한다. 이들 데이터를 동일 실제 운송의 연결된 관측치인 것처럼 합치지 않는다. 해당 OEM 지역에서 GPS+운전자 HOS+견인차/트레일러 결합+화물 치수/질량+정차 창+배차 후보가 일치하는 공개 trace: not found.

### 7.3 제안: truck-window trace의 최소 스키마

GS1 EPCIS 2.0(2022)은 객체 및 자산에 대한 가시성 이벤트의 기업 간 공유를 위한 표준이다. 시간·장소·객체·업무 맥락을 보존하는 구조가 적합하다. 출처: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://support.gs1.org/support/solutions/articles/43000755325-what-is-electronic-product-code-information-services-epcis- . VDA 4994 v2.0은 자동차 운송 라벨 권고이다. 출처: https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- . 아래는 두 표준에 착안한 게임용 계약이지 EPCIS 적합성 인증 또는 GTL 전체 규격 구현이 아니다.

| 제안 파일 | 기본키와 필드 | 단위/검증 |
|---|---|---|
| manifest.json | board, engine_commit, seed, tick_seconds, jurisdiction_profile, policy_hash, ledger_hash, external_demand_hash, horizon, data provenance | 시간 원점 및 타임존, 시뮬레이터 버전 |
| tractors.csv | tractor_id, initial_location, tare_axle_mass, axle geometry, coupling_type, rated_mass, availability | kg, m, 틱 |
| trailers.csv | trailer_id, location, attached_tractor_id, interior dimensions, empty kingpin/axle mass, payload, slots, equipment, availability | kg, m, m³, 개, 틱 |
| drivers.csv | driver_id, tractor assignment, HOS counters, last qualified breaks, work/rest calendar, profile | 틱/횟수 |
| cargo_requests.csv | request_id, freight_unit_ids, release, pickup/delivery locations and windows, quantity, kg, m³, dimensions, handling/stack/security type | 실제 수요와 예상 probe 구분 |
| stops.csv | stop_id, location, dock_id, start/end window semantics, handling duration, dock capacities, access direction | 틱, 개 |
| events.jsonl | event_id, tick, planned/actual, activity_type, before/after IDs, payload changes, axle and HOS states, secure_check | 동일 틱 내 순서 명시 |
| windows.jsonl | decision_id, tractor_id, window_id, start/end, anchors, driver/trailer/dock references, U, F_lo/F_hi, reasons | 견인차·틱 |
| candidates.jsonl | decision_id, candidate_id, request_id set, proposed activities, feasibility, S_0, Δdistance, Δbusy, ΔF, ΔA, chosen, fallback reason | km, 틱, 원점수 |
| outcomes.csv | request receipt, closed_work_order, due, quantity, ledger components, open overdue, legal violations | 기존 비용단위·틱·수량 |

실제 운행을 재생하려면 planned와 actual을 덮어쓰지 않고 구분한다. 결합/분리·집하·하역을 상태 변화 이벤트로 저장하고, 트레일러 위치와 물리 화물 ID는 연결 해제 후에도 보존한다. 공장 재고가 품목별 수량으로만 관리되는 현재 내부 설명을 존중한다. 수량 귀속을 물리 lot 추적이라고 부르지 않는다. 익명화한 합성 데이터와 실제 관측 데이터를 분리하고, 공개 권한 및 비식별화가 확보된 경우에만 실제 trace를 배포한다. 표준의 정확한 매핑·OEM 데이터 사용권: not found.

## 8. 동일 용량 통제 사례와 기대 정답

아래 값은 모두 연구 설계를 위한 합성값이다(벤더·법규 제약을 반영하되 공장 실측 범위 아님). 각 쌍에서 fleet, 총 자유시간, 명목 적재량, 수요를 동일하게 놓는다. F 계산의 p는 별도 표기가 없으면 해당 probe 한 건에 1을 부여한다.

| 시험 | 비교할 상태 A / B | 같은 총량 | 기대 정답 |
|---|---|---|---|
| W01 연속성 | 한 차량에 연속 120분 / 60+60분이 확정 일정에 의해 분리; 90분 불가분 투어 | 120분, 같은 차량·적재량 | A F=0, B F=120분, B 투어 불가 |
| W02 위치 | 같은 90분의 빈 창, 집하까지 10분 / 40분, 집하·배송·기존 일정 복귀에 추가 65분 | 90분 | A 75분 가능, B 105분 불가; F 0/90 |
| W03 기사 | 같은 90분, 잔여 적법 운전 90분 / 30분, 60분 운전 투어 및 휴식 넣을 여유 없음 | 90분, 차량 동일 | A 가능, B 불가; F 0/90 |
| W04 배차 조합 | 같은 동력차와 트레일러 수·각 캘린더, A는 두 자산이 같은 도크, B는 도달 불가능한 서로 다른 도크 | 동력차 90분 및 트레일러 90분씩 | A만 투어 가능. 자산별 시간을 더하면 구별 불가 |
| W05 정차 호환 | 같은 10t 잔여 허용 질량, 차체·도크 방향 호환 / 불일치 | 동일 kg, 동일 시간 | A만 집하/하역 가능 |
| W06 부분 하역 | AX-1: X 먼저 하역 / 안전한 대안 순서(Y 먼저 하역) | 동일 초기 총량·차량 | X 먼저 축군 초과; Y 먼저는 해당 축군 상한 통과. 다른 안전 조건 독립 확인 |
| W07 연속 적재 | GP-1의 적합 순서 / 50kg를 내리기 전 80kg 추가 | 총 140kg 수요, 동일 한도 100kg | 정차별 최대 80kg / 최소 130kg 위반 |
| W08 도크 경쟁 | 두 운송이 각각 단독 가능하나 동일 시각 동일 도크를 요구 / 별개 도크 | 동일 차량·시간·적재 | 개별 I 동일, 공동 V는 다름 |
| W09 수요 분포 | 특수차 전용 요청과 일반 요청의 가중치를 바꿈 | 동일 자산 상태 | F가 달라짐. 수요 정의 동결 없이는 비교 무효 |
| W10 빈 수요 | D^*=∅ | 동일 fleet | F=NA, 동점 정책 원형 유지 |
| W11 unknown | 적재 제원 부재 / 알려진 실제 불합격 | 동일 잔여 수치 | ?와 0 구분; 정책 적용 범위/불확실성 표시 |
| W12 기존 투어 삽입 | 이미 점유된 주행에 호환 화물 추가 가능 / 불가능 | 동일 idle U=0 | idle F는 NA 또는 0, insertion 진단만 차이를 발견. F 단일 지표의 한계 |

시간 단위는 위 표의 표시상 분이며 게임 틱 값은 ×2. W06–07의 출처·실무 동기는 각각 DVSA/MBL 및 Google 공개 예제, https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; https://developers.google.com/maps/documentation/route-optimization/load-demands-limits . W01–05, W08–12는 SAP/PTV/Google의 자원·시간·호환 조건에 착안한 단위 시험이다. 산업 통계가 아니라 계산으로 얻은 기대 판정이다.

동점 해소 수치 시험 W13: A와 B에 동일 60분(120틱) 자유창, 동일 총 적재 한도, 동일 위치, 둘 다 현재 운송 X 가능. 잔여 수요 Y는 A의 호환 트레일러만 가능하고 60분 필요. 현재 X의 수행 시간·거리·점수가 같다. D^*={Y}.

| 상태 | U(분) | F(분) | A=U-F(분) | ΔF(분) | Y |
|---|---:|---:|---:|---:|---|
| 전 | 120 | 60 | 60 | — | 가능 |
| X→A | 60 | 60 | 0 | 0 | 불가 |
| X→B | 60 | 0 | 60 | -60 | 가능 |

따라서 B를 선택하는 기울기 방향은 정답이다. Y까지 실현되며 독립 도크·화물 조건이 충족되면 총 서비스는 1건에서 2건으로 달라진다. 합성 정답일 뿐 실험판 실측 결과는 아니다. 같은 U에서 비교하면 ΔF 감소와 ΔA 증가가 대응한다. W08은 I만으로는 공동 기회를 다루지 못한다는 반례이므로 별도로 V를 확인한다.

## 9. 비교 실험: 현장 KPI에 맞춘 사전 등록 및 반증

### 9.1 팔 구성과 동결

| 팔 | 정책 변경 | 검증 목적 |
|---|---|---|
| A0 | 기존 배차 점수 S_0, 기존 후보 및 기존 동점 해소 | 봉인 기준 |
| A1 | A0 + 로그만, 실행 선택 동일 | 계측의 무영향(이벤트·장부 일치) |
| B1 | 동일 점수/후보/검증, 정확한 동점·동일 현재 서비스에서 ΔF 최소, unknown 구간 겹침 시 기존 선택 | 유일한 주요 비교 |
| B2 | B1에서 추가로 동일 ΔU 조건 또는 ΔA 보존 조건 | F가 시간을 소비하여 낮아지는 착시를 제어하는 명시적 대안 |
| C1/C2/C3 | 같은 동점 집합, 각각 거리/점유시간/순수 packing 기준 | 산업 지표 비교 |
| C4 | 단순 수요 커버리지 최대 | 가중 잔여량 F가 추가 가치를 주는지 |
| O1 | 소규모 독립 전수 열거로 V 산출 | 예측 검증; 운영 팔 아님 |

B1과 A0는 동일한 법규, 외부 수요(발생·수량·기한), 초기 자산과 재고, 후보 생성, 점수 계산, 확정 정책, 종료 시각, 기존 장부를 사용한다. 운전자를 추가하거나 트레일러를 새로 교환할 권한을 주지 않는다. 도크 대기 같은 내생 반응은 정책 결과로 달라질 수 있게 둔다. 외부 난수 입력은 원천별·이벤트 ID별로 고정하여 단순히 같은 seed 정수만 믿지 않는다. 각 seed의 외부 수요 해시, 실제 위반, 후보 수, 동점 노출 수, 선택이 바뀐 수, 처리시간 및 fallback을 보고한다. 정책 선택이 달라지지 않으면 무노출이지 효과가 없다는 충분한 검증이 아니다.

사전 등록 제안(표준값 아님): W01–W13 단위 테스트 전수, Leipzig pilot 15짝(내부 프로젝트의 기존 비교 규모를 참고하되 충분한 표본이라고 가정하지 않음), 판정 최소 개선폭·분산에 따라 봉인 홀드아웃 표본 크기 결정. 나머지 지역 판은 법규·차종별 일반화 확인. h·p·후보 탐색량을 pilot에서 고정하며 홀드아웃에서 튜닝 금지. 실제 n과 판정 마진은 프로젝트 판정 계약으로 정한다. 실제 효과·시간 예산: not found.

### 9.2 기존 장부 및 별도 현장 계측

내부 제공 정의를 그대로 유지한다. 공장 p의 기존 정지 플래그 I_p(t), 비용률 c_p[비용단위/틱], 닫힌 작지 i의 완료시각 C_i, 납기 d_i[틱], 수량 q_i, 지각률 r_i[비용단위/(수량·틱)]:

$$
C_{stop}=\sum_{p,t<H_{run}} c_p I_p(t),\quad
C_{late}=\sum_{i:\mathrm{closed\ in\ run}}r_i q_i\max(0,C_i-d_i).
$$

$$
C_{total}=C_{stop}+C_{late}+C_{wage}+C_{fuel}+C_{depr}+C_{holding}+C_{other}.
$$

$$
OTIF_{\mathrm{game}}=\frac{\sum_{i\in D_{due}}1[\mathrm{closed}_i\land C_i\le d_i]}{|D_{due}|}.
$$

D_due=판에서 납기가 도래하는 작지 집합, 경계 포함 여부는 엔진 원형, 분모 0이면 NA. 실제 납품 정확도 R_delivery와 다른 지표다. F는 비용단위가 아니므로 장부에 가산하지 않는다. 유한 판에서 닫히지 않은 작지의 지각 비용이 현재 장부상 0일 수 있다는 내부 위험도 그대로 두되, 종료시 미완료 건수와 수량·틱 기반 open overdue를 함께 기록한다.

$$
L_{open}=\sum_{i:\neg\mathrm{closed}_i}q_i\max(0,H_{run}-d_i).
$$

이 값은 보조 진단이며 현재 비용으로 환산하지 않는다. 실제 판의 장부 공개 URL: not found. 납품 수량·시간과 생산 차질을 구별하는 실무 근거: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

### 9.3 두 단계 판정

(1) 예측 검증: 동일 U·차량 수·명목 적재량 상태 쌍에서 보이지 않은 홀드아웃 요청들의 독립 오라클 V 또는 완결 가능 여부를 정답으로 둔다. F 계산에 사용한 I를 그대로 정답으로 쓰지 않는다. 기존 이용률/거리/packing으로 만든 예측과 F 추가 모델을 비교한다. pair 단위 순위 적중률 = 올바른 순서 예측 상태쌍 수 / 비교 가능한 상태쌍 수. V 동률, unknown 및 미노출 비중을 별도로 보고한다. 스냅샷의 F가 낮다고 실제 미래 수요를 더 처리한다는 주장을 하려면 해당 데이터가 필요하다.

(2) 정책 검증: 같은 외부 입력의 seed pair별 실제 납품 정확도, 납품량, 작지 OTIF, 총비용 및 정지/지각 비용, 종료 미완료 및 차단 작지, 법적/물리 위반, 계산 부담을 비교한다.

짝별 차이 D_i=Y_{Bi}-Y_{Ai}; 비용 상대차이는 (C_{Bi}-C_{Ai})/C_{Ai}, C_{Ai}>0. OTIF의 차이는 %p. n=독립 seed pair 수. 평균과 t 구간의 제안 계산:

$$
\bar D=n^{-1}\sum_i D_i,\quad
s_D=\sqrt{\sum_i(D_i-\bar D)^2/(n-1)},\quad
CI_{95\%}=\bar D\pm t_{n-1,0.975}s_D/\sqrt{n}.
$$

독립 짝·평균 추론 조건을 확인하고, 비정규·작은 표본이면 짝 자체를 재표본화하는 bootstrap 또는 사전 정의한 대안을 사용한다. 이벤트 수를 독립 표본 수로 잘못 세지 않는다. 다중 지표의 우선순위, 실질 최소 개선폭 및 비용 비열등 마진은 사전 계약으로 고정한다. 이 통계 절차는 연구 설계안이며 벤더가 F의 효과를 인증한 방법이 아니다.

### 9.4 명시적 반증 조건

| 가설 | 반증 또는 보류 | 처리 |
|---|---|---|
| F가 이용률과 다른 정보 제공 | 독립 동일 용량 사례/홀드아웃에서 단순 지표보다 추가 예측력 없음 또는 방향 역전이 반복됨 | F 정책 기각, 원인별 창 계측만 검토 |
| ΔF가 미래 창 보존 | 같은 현재 서비스·같은 U의 후보에서 ΔF 방향과 V·실제 가능 운송의 변화가 불일치 | F 정의/공유 자원 중복을 재검토 |
| 창을 보존하면 서비스 향상 | 충분한 동점 노출과 F 개선이 있어도 고정 fleet에서 실현 서비스가 악화되거나 정밀한 구간이 실질 최소 개선보다 낮음 | FGD 적용 가설 기각 |
| 현장 안전·경제 계약 만족 | 새 법규/적재/예약 위반, 차단 작지 증가, 사전 계약 비용·OTIF 조건 미달 | 정책 채택 금지 |
| 계산 가능 | 탐색시간 또는 unknown 때문에 결과 판정이 불가 | 계측 유지, 성능 개선 후 재시험 |
| 무노출 | 동점 없음, probe 부재, 데이터 불충분 | 효과 없음으로 단정하지 않고 적용 범위 부족으로 표시 |

F가 감소했다는 사실만으로 성공 판정을 내려서는 안 된다. 반증 가능한 예측 지표이며, 실행가능성·실현 서비스·비용 계약이 모두 맞아야 정책 채택이 가능하다.

## 10. 실무와 학술 사이의 간극, 실행 우선순위

현장 문서는 차량 종류/하중/고정 장비/정차 시간/자원 캘린더/납품 정확도 등의 입력·출력 계약을 구체화하지만, 미래 수요에 대한 잔여 기회 값을 통일된 단위로 제시하지 않는다. 확인한 벤더 문서에는 FGD 수식 자체가 명시되어 있지 않다. 반대로 GPU 연구의 수식은 잔여 자원 적합성에 대한 정량적 관점을 제공하지만 트럭의 실제 운행·휴식·하역·생산 차질을 다룬 검증은 아니다. 이 비교는 이번에 확인한 문서 범위에 한정한다. 모든 상용 TMS가 미래 기회를 전혀 고려하지 않는다는 주장: not found.

실행 우선순위 제안:

1. 기존 엔진의 정차별 검증 기록을 확인. AX-1/GP-1, 차체/도크 불일치, 기사 상태 및 탈착 트레일러 원인 시험을 우선한다.
2. 후보를 실행할 때의 정차별 before/after 자산·화물 원장을 계측한다. 계측만 한 팔이 기준판과 같은 장부를 갖는지 확인한다.
3. W01–W13에서 F와 U, ΔA, V 및 unknown의 기대 판정을 검증한다. 자유창 모드와 이미 운행 중인 투어 삽입 모드를 구분한다.
4. 기존 점수의 정확한 동점에만 적용한다. 제한 시간 초과 및 미확인 상황에는 기존 선택으로 복귀.
5. 동일 fleet/동일 외부 수요/동일 법규/동일 장부의 짝 실험으로 실현 납품과 생산 성과를 검증한다.

이번 조사에서는 기존 보고서 읽기, 웹 근거 확인, 설계/합성 기대값 산출만 수행했다. 게임의 코드 검사·수정, GPU 아티팩트 빌드, 벤더 API 호출, 실제 보드 실험, 법률 적합성 인증, OEM 계약 데이터 확인은 하지 않았다. 해당 결과 not found. 제안한 p=동일 요청 가중, 시간창의 견인차·틱 분모, 15짝 pilot, 원인 코드, 별도 B2 팔은 운영자가 명시한 확정값이 아니라 검토용 설계 결정이다.

## 11. 이 시각이 우리 사례에 바꾸는 것 — 최종 권고와 출처

| 현장 관점의 권고 / 우리 판의 변경 후보 | 근거 URL |
|---|---|
| R1. 정차별 총·축하중·잔존 적재 고정 검사를 F의 선행 조건으로 둔다. | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32014L0047 ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf |
| R2. 견인차·트레일러·기사·도크의 독립 위치/예약 및 결합 활동을 보존한다. 실제 장비 제원은 모델별로 분리한다. | https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/a4c0b954fad241e6b1335aa80c917cba/4027c9535f267414e10000000a174cb4.html ; https://learning.sap.com/courses/business-processes-in-sap-s-4hana-transportation-management/planning-interactively_f95c171e-e105-4ec0-90b7-cfce1959ffc8 ; https://www.cargobull.com/en/use/paper-and-steel-rolls/s-cs-paper |
| R3. 운전/작업/여정 시간과 휴식 상태, 시작/완료 시간창을 구별한다. 판 법규 변경은 별도 감사다. | https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules ; https://www.fmcsa.dot.gov/regulations/hours-service/summary-hours-service-regulations ; https://developers.google.com/maps/documentation/route-optimization/concepts/time-windows |
| R4. 거리·점유시간·packing과 다른 F를 견인차·틱으로 계측하고 ΔU/ΔA 및 공동 서비스 V로 착시를 검증한다. | https://www.usenix.org/system/files/atc23-weng.pdf ; https://developers.google.com/maps/documentation/route-optimization/parameter-list ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/vehicles-and-drivers |
| R5. 공차 km와 시간 가동률, 납품 정확도 및 작지 OTIF를 분리하며 현행 장부에 F를 더하지 않는다. | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=2755167207567350 ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 내부 장부 정의 공개 URL: not found |
| R6. GS1식 이벤트 추적과 VDA 운송 라벨을 참고해 자산/화물/정차 상태·후보의 재생 가능한 trace를 저장한다. | https://ref.gs1.org/standards/epcis/2.0.0/ ; https://www.vda.de/en/news/publications/publication/vda-4994---global-transport-label-v2.0-2023-07--replaces-vda-4902- ; https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator |
| R7. 공개 Google 사례, OEM 하중 지침, Fleet DNA를 각각 다른 검증 역할에 이용한다. 통합 OEM 원시 자료를 확보했다는 주장은 금지한다. | https://developers.google.com/maps/documentation/route-optimization/load-demands-limits ; https://docmaster.supplier.mercedes-benz.com/DMPublic/de/doc/WTL0000237.2023-04.EN.pdf ; https://www.nlr.gov/transportation/fleettest-fleet-dna |
| R8. 기존 점수 동점에서만 짝 실험. 고정 fleet/수요/법규/장부 및 실제 서비스 개선 실패 시 기각. GPU 개선율 외삽 금지. | https://www.usenix.org/conference/atc23/presentation/weng ; https://www.odette.org/mmog ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; 직접 물류 FGD 현장 효과: not found |
