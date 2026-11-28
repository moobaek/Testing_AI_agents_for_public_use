---
id: Q119-webgpt-practice
question_id: Q119
domain: dispatch-loading
source: webgpt-practice
title: 운전 시간 규정(EU 561/2006)이 배차 최적화와 실효 용량에 주는 영향
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q119 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 운전자 운행시간 규제(HOS): 현장의 배차, 기록, 감사 및 유효 수송능력

- 조사일: 2026-11-29.
- 비교 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q119/webgpt.md (master에서 GitHub 플러그인으로 읽음). 기존 문서의 TDSP/VRTDSP 알고리즘, Goel–Vidal 및 Kok 벤치마크, OR-Tools, 일반 법령 표는 반복 조사하지 않았다. 법령은 벤더 기능의 한계를 판정하는 데 필요한 범위에서만 재사용했다.
- 시각: 현장 운송관리자, 배차 담당자, 타코그래프 공급자, 운송기업 감사 담당자. 법정 규제, 국가별 이행, 기록 기술 명세, 상용 API 계약, 공식 통계, 실제 도입 사례를 중심으로 조사했다. 여기서 제시하는 설계 및 계산 예는 논문에서 측정된 수치가 아니다.
- 등급: **[법정]** 구속력 있는 규정, **[지침]** 집행기관 설명(법령과 동일한 효력이라고 가정하지 않음), **[벤더]** 제품 공개 문서에 명시된 기능 및 한계, **[관측]** 공공통계/업계 자료의 관측값, **[사례]** 공급업체가 공개한 고객 사례(독립 인과 검증 아님), **[계산/제안]** 본 보고서가 정의한 지표·시험, **[미확인]** not found.
- 가정: EU-LEIPZIG의 일반 국내 화물 운송, 운전자 1인으로 운행하는 차량, 일반적인 사업자 고용 기사, 중량상 규제 적용 대상, 면제 없음. 규칙 버전과 적용 국가를 분리한다. 복수 승무·국제운송 특례·단체협약·주말 운행금지 등은 별도 판으로 확장한다.
- 내부 근거: 00-PROJECT-BRIEF.md(2026-11-28, L6–16, L19–24; 내부 자료 공개 URL: not found). 한 틱 30초, Leipzig 판 24,780틱=206.5시간, 기존 규칙 요약 540/1,080/90/1,320틱. 내부 브리프는 잠정적이며 현행 소스의 구현과 테스트 결과는 이번 조사에서 직접 확인하지 않았다.
- 조사 한계: PTV, HERE, VDO, SDES, Eurostat, DVSA, 유럽위원회 공개 HTML을 검색·열람했다. 독일 §21a, EU 집행보고서, 일부 벤더 고객사 페이지는 직접 열기에서 시간 초과/cache miss가 있었으나 공식 검색 색인의 본문이 확인되어 그 범위로 인용한다. 2016/799의 2023-08-21 통합본 직접 열기는 로봇 확인에 막혀, 확인한 2016 통합본의 분 단위 기록 규칙을 버전 표기와 함께 제시한다. 최신 통합본과 기기 세대별 세부 조항 직접 대조는 not found. 상용 API 요청, 타코그래프 파서 실행, 외부 XLSX 다운로드·통계 재계산, TAKT 판 실행은 하지 않았다. 수치 사례는 출처 보고값 또는 수작업으로 계산한 기대값이다.

## 0. 실무 시각의 결론

**HOS는 차량 속도의 감산율이 아니라 운전자 배치 가능 시간, 실제 활동 기록, 정차에서 휴게를 수행할 수 있는 권리와 장소의 결합 문제다.** 현장에서는 경로 계산, 현재 기사 잔여시간 확인, 실적 기록 감사, 예외 발생 후 재배차를 구분해야 한다.

기존 문헌 조사에 추가하는 핵심 발견은 다음과 같다.

| 발견 | 근거와 적용 |
|---|---|
| 상용 배차 최적화에도 규제 누락이 있다 | [벤더] PTV Route Optimization API는 주간 휴식 규칙을 최적화에 고려하지 않는다고 명시하고, 기사별 규칙 설정값 동일 조건을 명시한다. https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules |
| 일반적인 휴게 기능이 법정 하드 제약인 것은 아니다 | [벤더] HERE Tour Planning의 시간창 기반 breaks 기능은 soft constraint이며 작업 미배정 증가를 피하려 휴게를 생략할 수 있다고 명시한다. 별도의 restTimes 기능은 구분해야 한다. https://docs.here.com/tour-planning/docs/breaks ; https://docs.here.com/tour-planning/docs/rest-times |
| 운행 이력과 예측의 해상도도 다르다 | [벤더] VDO는 시동·기사카드 삽입 조건에서 30초 갱신을 안내한다. [법정 기술명세] 타코그래프 활동 기록은 1분 단위 변환 규칙이 있다. 30초 실시간 갱신이 30초 법정 활동 원장이라는 뜻은 아니다. https://www.fleet.vdo.com/products/tachograph-live-services/ ; https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng |
| 실제 운전시간 비율은 지역·장거리에 따라 다르다 | [관측] 프랑스 SDES 2023년 타코그래프 조사: 서비스시간 중 운전 60%/74%(지역/장거리), 다른 작업 39%/25%. 나머지 모두를 법정 휴게 손실로 해석하면 안 된다. https://www.statistiques.developpement-durable.gouv.fr/la-duree-hebdomadaire-de-service-des-conducteurs-de-poids-lourds-du-transport-routier-de-1 |
| 휴게 장소는 무제한이 아니다 | [관측/추정] EU DG MOVE 2025년 조사에서 인증 안전·보안 주차 공간 부족 추정 390,057면, 2040년 전망 483,000면. 이는 인증 공급과 필요의 격차이며 Leipzig의 실제 만차 확률은 아니다. https://transport.ec.europa.eu/news-events/news/more-safe-and-secure-parking-professional-drivers-needed-eu-study-reveals-2025-04-11_en |
| 실제 손실률은 아직 식별되지 않았다 | [미확인] 동일 자동차 부품 지역수송 수요·기사 배치·도크 시간을 고정하고 HOS만 변경한 공개 실측 쌍대자료: not found. 따라서 고정 용량 감산율을 채택할 근거가 없다. |

**채택 방향:** 타코그래프 호환 활동 원장 + 기사별 잔여시간 서비스 + 경로 후보 생성기 + 법정 독립 감사기. 정차에서의 수거·납품·인수인계 후 실제 적재와 기사 잔여시간을 다시 읽는다. HOS 완전성은 외부 벤더의 이름이 아니라 자체 검증 범위에 따라 표시한다.

## 1. (a) 현장의 의사결정: 배차 담당자가 무엇을 알고 무엇을 결정하는가

### 1.1 실제 제품이 보여주는 정보

| 실무 제품/기관 (발행 시점) | 공개 문서에서 확인한 내용 | TAKT에 필요한 입력 |
|---|---|---|
| VDO Fleet, Tachograph Live Services (발행연도 not found, 2026-11-29 열람) | 기사별 남은 일일·주간 운전 및 휴식, 마지막 위치·활동, 운전 연장·휴식 단축 정보. 점화 및 카드 삽입 시 30초 갱신. https://www.fleet.vdo.com/products/tachograph-live-services/ | 현재 기사 식별, 잔여량, 갱신시각, 카드 여부, 연장/단축 사용상태 |
| PTV Logistics, Routing API Drivers' Working Hours (연도 not found, 열람일 동일) | 이전 투입에서 이미 쓴 운전·근로시간을 Work Logbook으로 입력. https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours | 이전 운행 실적을 새 투어에 이월 |
| HERE Technologies, Tour Planning Dynamic Replanning (연도 not found, 열람일 동일) | 실행 중 완료 작업 제외, 현재 위치·시각·잔여 적재를 반영한 새 문제 요청. 재계획 호출은 운영자 책임. https://docs.here.com/tour-planning/docs/dynamic-replanning | 재계획 trigger, 완료/미완료 작업, 현재 적재와 기사 상태 |
| 독일 Arbeitszeitgesetz §21a (연방법, 현행 공개 조문) | 시간기록의 사용자 책임, 타 사업주 근로시간의 서면 확인, 근로·휴식·대기 구분. https://www.gesetze-im-internet.de/arbzg/__21a.html | 차량 움직임 외의 작업 이력, 타 사업주 근로, 이력 출처 |
| European Commission DG MOVE, Tachograph Q&A (Mobility Package I, 페이지 발행연도 not found) | 2024-12-31부터 도로변 검사에서 당일 및 직전 56일 기록 요구에 관한 설명. https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/tachographs/questions-and-answers-tachograph-provisions-mobility-package-1_en | 판 시작 이전의 이력과 누락 상태; 감사 가능한 원장 |

[제안] 배차시각 t에 볼 수 있는 상태는 시뮬레이터가 보유한 참값 S*(t)와 구별되는 관측 스냅샷 O(t)로 한다.

$$
O_d(t) = (id_d, loc_d, activity_d, t_{event}, t_{received}, R_d, flags_d, historyCoverage_d)
$$

- id_d: 기사 ID; loc_d: 알려진 위치; activity_d: 마지막 활동.
- t_event: 활동이 실제 발생한 시각, t_received: 관측 데이터 수신시각(분 또는 틱).
- R_d: 잔여 연속운전, 일일운전, 주간·두 주 운전, 근로, 일일휴식 시작·종료 기한 등. 각 시간은 분 또는 틱으로 통일.
- flags_d: 연장·단축 권한, 보상채무, 카드 삽입·통신·누락·수동입력 여부.
- historyCoverage_d: 이력의 시작·끝 시각, 데이터 누락·불확실 여부.
- 정보 신선도 a_d(t)=t-t_event (분). a_d가 크면 이전 상태를 그대로 재사용하지 않고, 마지막 기록 이후 발생한 활동을 확인하거나 가능한 잔여량의 보수 하한을 이용한다. 신선도 최대 허용값의 산업 공통 표준: not found. VDO 30초는 해당 제품의 조건부 갱신값일 뿐 보편적 규격이나 모든 순간의 완전성 보장이 아니다. 위 제품 자료 URL 근거: https://www.fleet.vdo.com/products/tachograph-live-services/ ; https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours .

[제안] 배차기는 (기사 d, 트랙터 k, 트레일러 h, 화물 집합 G, 정차 순서 R, 활동 계획 A)를 묶어서 제안한다. 기사 변경은 운전 카운터의 이동이 아니라 기사와 차량 연결관계 변경이다. 트레일러 교환 시에는 화물 집합 G가 실제 트레일러에 남으며 트랙터와 함께 자동 이동하지 않는다. 이 자원 분리 모형 자체는 내부 설계이며 해당 벤더들이 모두 이를 같은 데이터 모델로 구현한다는 근거는 not found.

$$
F = F_{load}\land F_{pickup-delivery}\land F_{window}\land F_{driver}\land F_{equipment}\land F_{rest-site}
$$

각 F는 순서대로 물리 적재, 수거→납품 선후관계, 시간창, 기사 적법성, 장비 호환/가동, 휴게장소 사용 가능성 조건이다. 한 조건이 참이라는 사실로 다른 조건을 대체할 수 없다. HERE 사례는 현재 적재와 완료 작업을 재입력하는 인터페이스 근거다. https://docs.here.com/tour-planning/docs/dynamic-replanning ; https://docs.here.com/tour-planning/docs/breaks . 구체 축하중·고정·형상 적합 기준은 이번 HOS 조사 범위 외: not found.

### 1.2 도크에서 알아야 할 사실

[법정] 독일 §21a(3)은 일부 사전 고지된 대기 가능 시간을 근로시간에서 제외하되, 해당 조항의 대기 시간이 휴식 또는 (1·2호의 경우) 휴게와 같지 않음을 명시한다. §21a(4)는 주 48시간, 4개월 또는 16주 평균 48시간 이하일 때 주 60시간까지의 확장을 명시하고, §21a(7)은 사용자 근로기록 2년 이상 보존을 요구한다. 이 밖의 단체협약에 따른 허용 범위는 §21a(6)을 보라. https://www.gesetze-im-internet.de/arbzg/__21a.html . EU 기본 근로 규정: https://eur-lex.europa.eu/eli/dir/2002/0015/oj .

[제안] 도크 이벤트에 다음 사실을 따로 저장한다.

| 차량 측 상태 | 기사 측 가능한 활동 | 휴게 인정 판단 |
|---|---|---|
| 트레일러 하역·적재 중 | 기사가 직접 작업, 화물 감시 | WORK, 휴게 리셋 불가 |
| 도크 대기, 끝나는 시각이 불확정이고 업무 대기 의무 있음 | WORK 후보, 사실 확인 | 단순 대기만으로 휴게 인정 금지 |
| 사전 알려진 대기 가능 시간, 연락 시 업무 재개 | AVAILABILITY 후보 | 독일 §21a(3) 해당 대기는 휴게·휴식과 구분 |
| 하역이 다른 인력에게 맡겨졌으며 기사가 방해 없이 자유롭게 쉴 수 있음 | 실제 적격 BREAK 후보 | 자유시간·연속성·길이 확인 시에만 인정 |
| 트레일러는 야드에 있고 트랙터 및 기사 교대 | 인계 WORK와 각 기사 활동 별도 | 휴게 중인 기사와 운전 기사를 동일 ID로 만들지 않음 |

법적 근거: https://www.gesetze-im-internet.de/arbzg/__21a.html ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.4,7. 분류 표는 이 법령을 내부 이벤트에 매핑한 제안이다. 현장에서 동일 45분을 항상 휴게로 승인하는 관행의 타당성은 not found.

### 1.3 현장 운영 프로세스

[제안] 다음을 별개 기능과 책임으로 구성한다.

1. 기사·차량·트레일러의 현재 상태 수집(수신 시각 포함).
2. 경로 및 ETA 계산, 기사 잔여시간을 고려한 일정 생성.
3. 선택된 계획의 법정 적합성 독립 승인; 미배정 또는 위반 경고를 무시하지 않음.
4. 실행 중 도크 완료, 교통 지연, 휴게 장소 만차, 카드 통신 끊김, 차량 고장, 인계 발생 시 실제 원장 업데이트.
5. 남은 정차의 재배차: 완료 정차 및 실제 화물 위치를 동결하고 변경 가능한 계획만 재최적화.
6. 실적 타코그래프와 운송 장부의 독립 감사, 위반의 증거와 코드 출력.

제품 기능의 근거: https://docs.here.com/tour-planning/docs/dynamic-replanning ; https://www.fleet.vdo.com/products/tachograph-live-services/ ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules . 각 단계별 모듈 분리는 TAKT 제안이다.

## 2. (b) 표준·지침·벤더에서 사용하는 방식

### 2.1 어떤 규칙이 어느 계층에 속하는가

| 문서/기관, 연도·발행처 | 적용 범위와 실무상 역할 | URL |
|---|---|---|
| European Parliament/Council, Regulation (EC) 561/2006 (2006; 2024-12-31 통합본, EUR-Lex) | 법정 운전·휴게·일일/주간휴식 및 예외 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| European Parliament/Council, Directive 2002/15/EC (2002, EUR-Lex) | 이동근로자 근로시간·휴게·야간근로 | https://eur-lex.europa.eu/eli/dir/2002/0015/oj |
| European Commission, Implementing Regulation (EU) 2016/799 (2016, EUR-Lex, Annex IC §3.4, §§46–53) | 기기 활동 기록·분 해상도·자동 활동 변경의 기술적 명세 | https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng |
| European Commission, Delegated Regulation (EU) 2022/1012 (2022, OJ L 170, Annex I–II) | 안전·보안 주차장 서비스와 보안 등급 및 인증, 인증기관 ISO 17021 계열 요구 | https://eur-lex.europa.eu/eli/reg_del/2022/1012/oj/eng |
| 독일 연방법 Arbeitszeitgesetz §21a (1994 법률의 현행 조문) | Leipzig 운송의 고용기사 근로시간 및 기록 처리에서 별도 확인할 국내법 | https://www.gesetze-im-internet.de/arbzg/__21a.html |
| UK DVSA (2016 최초 발행, 2026-07-01 업데이트), Drivers' hours and tachographs: goods vehicles | 법정 경계를 실제 예시로 읽는 집행기관 지침. 영국 assimilated/AETR 규칙이므로 EU 본토 법령의 대체 근거가 아님 | https://www.gov.uk/guidance/drivers-hours-goods-vehicles/1-assimilated-and-aetr-rules-on-drivers-hours |
| European Commission DG MOVE, Tachograph Q&A (Mobility Package I) | 기록 제시와 카드 기술에 관한 설명, 법원만이 법을 권위 있게 해석할 수 있다는 고지 포함 | https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/tachographs/questions-and-answers-tachograph-provisions-mobility-package-1_en |

ISO/IEC/SEMI/VDA/VDI/ASTM/SAE 가운데 EU 561/2006 전체의 배차 최적화 및 정량 용량 손실을 규정하는 별도 공개 기술 표준: not found. 따라서 이 항목은 법령과 규정 기반 기술명세를 우선한다. ISO 17021은 위 주차장 인증기관에 관련되며 기사 시간 산식 자체의 표준이 아니다. 해당 ISO 원문을 구매·열람하지 않았으므로 구체 요구사항은 EU 2022/1012 Annex II에 직접 인용된 범위로만 판단한다.

### 2.2 30초 시뮬레이션과 타코그래프 1분 기록을 분리해야 하는 이유

[법정 기술명세, 확인한 버전 2016-05-26] 2016/799 Annex IC §3.4 요구사항 46–53은 운전자/동승자 활동의 수동 선택, 차량 움직임에 따른 자동 운전 선택, 정차 시 자동 WORK 선택, 정차 직후 120초 안에 발생한 특정 활동 전환의 소급 처리, 활동 기록의 1분 해상도를 정의한다. 특히 요구사항 51–52는 앞뒤 분이 모두 운전이면 해당 분도 운전으로 보고, 그렇지 않으면 그 분에서 가장 길게 연속된 활동을 선택하며 동률에서는 더 늦은 활동을 선택한다. https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng . 최신 2023-08-21 통합본 링크: https://eur-lex.europa.eu/eli/reg_impl/2016/799/2023-08-21/eng (직접 본문 확인 실패; 동일 요구사항 재확인 전 세대 공통 인증 주장 금지).

[제안] 시뮬레이터 원장 E*는 반개구간 [s,e)의 실제 물리 활동을 30초 틱으로 기록하고, 별도의 기록 재현기 E^T가 기술명세에 따라 분으로 압축하도록 한다. 각 분 m에 해당하는 실제 연속 활동 구간들의 집합을 J_m, 길이를 L_{mj}(초), 종료 순서를 j로 놓는다.

$$
j^*_m=\operatorname{argmax}_{j\in J_m}(L_{mj},j)
$$

앞뒤 분 운전 규칙이 해당하면 기록 활동은 DRIVE, 그렇지 않으면 j*_m의 활동이다. 동률 규칙은 단순 반올림과 다르다. 요구사항 49의 소급 처리는 별도 전처리, 앞뒤 분 규칙은 독립 검증된 처리 순서가 필요하다. 이는 위 규격의 개념적 표현이며 완전한 타코그래프 인증 알고리즘이 아니다. source: https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng .

$$
D^*=\sum_i (e_i-s_i)\,1(a_i=DRIVE),\qquad D^T=60\sum_m1(a^T_m=DRIVE)
$$

D*, D^T는 같은 관찰기간의 실제 및 기록상 운전 초. 30초 틱이면 실제 활동 δ틱의 초는 30δ, 기록 1분은 2틱이다. D^T-D*를 해상도 차이 지표(초)로 저장하며 0을 강제하지 않는다. 기록원장과 물리원장을 서로 덮어쓰지 않는다. 실제 운행의 법적 판정에는 적용 규격과 집행 지침을 사용하되, 시뮬레이션 안전 가드는 실제 활동에서도 위반하지 않게 설계한다.

[제안] 예를 들어 앞뒤 분 규칙에 해당하지 않는 한 분이 00–30초 WORK, 30–60초 DRIVE이면 기록은 DRIVE 60초, 실제 운전은 30초가 된다. 반대 순서라면 기록 결과가 WORK가 될 수 있다. 이 값은 실측치가 아니라 2016/799 요구사항 52의 결정론적 테스트 입력이다. 한 분의 시간경계를 고려해 앞뒤 분이 모두 DRIVE가 아닌 이력을 명시해야 한다. 현행 기기의 직접 로그로 수치 검증: not found.

### 2.3 PTV: 업무 원장과 휴게/휴식의 제한된 계획 모델

[벤더] PTV Logistics는 Routing, Sequence Optimization, Route Optimization을 각각 문서화한다. Routing에서 기사의 기존 운전량을 Work Logbook으로 전달하고 일정 생성 중 휴게·휴식을 고려한다. Route Optimization은 규칙 및 사전 프리셋, 다일 일정의 휴식 위치, 위반 이벤트를 노출한다. 제품 내부 최적화 기법·완전성 증명은 not found. https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours ; https://developer.myptv.com/en/documentation/sequence-optimization-api/concepts/drivers-working-hours ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules .

다음 수치는 PTV가 공개한 기본 단일일/다일 예시의 초 단위 값이며 TAKT로 환산했다.

| PTV 개념 필드 | 입력(초) | TAKT 틱 | 의미 |
|---|---:|---:|---|
| maximumDrivingTimeBetweenBreaks | 16,200 | 540 | 연속 누적운전 상한 |
| breakTime | 2,700 | 90 | 기본 휴게 |
| maximumDrivingTime 또는 maximumDrivingTimeBetweenDailyRests | 32,400 | 1,080 | 일반 일일 운전 상한 |
| dailyRestTime | 39,600 | 1,320 | 일반 일일휴식 |
| maximumTravelTime 또는 maximumTravelTimeBetweenDailyRests | 46,800 | 1,560 | 정규 휴식 전 최대 활동 경과시간의 단순 프로필 |

출처: https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules . 30초 환산은 자체 계산. 위 값은 법 전체가 아니라 해당 프리셋의 계약이다.

$$
R_c=16200-D_{sinceBreak},\quad R_d=32400-D_{sinceDailyRest}
$$

D_sinceBreak, D_sinceDailyRest는 기존 운전 누적량(초); R_c, R_d는 각각 단순 프로필에서 남은 운전 초. 예를 들어 공개 Work Logbook 예시의 누적값 14,400초와 27,000초를 넣으면 남은 연속운전 1,800초(30분, 60틱), 남은 일일운전 5,400초(90분, 180틱)이다. 실제 잔여 시간은 다른 법정 조건에 의해 더 줄 수 있다. source: https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours .

다음은 제품 계약상 특히 중요하다.

- [벤더] 기사 프리셋 미입력 시 운행시간 무제한이다. 사전 원장 일부 필드를 생략하면 나머지 값으로 가정하는 경우가 있다.
- [벤더] 경로 최적화 API에서 기사별 규칙 입력값은 현재 동일해야 한다고 설명한다.
- [벤더] dailyRestPosition을 BETWEEN_TRIPS 또는 ANYWHERE로 선택할 수 있다. 전자라도 일정이 불가능하면 투어 내부에 휴식을 배치하고 REST_POSITION 위반을 표시하는 경우가 명시되어 있다.
- [벤더] 주간 EU/US 휴식 규칙을 최적화에서 고려하지 않는다고 명시한다. 전체 허용 운전·이동시간을 외부에서 지정할 수 있으나 이것만으로 주간·두 주·보상 규칙의 완전한 이행을 보장하지 않는다.

근거: https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules . PTV Routing API에서 서비스시간을 실제 휴게에 활용하는 선택은 useServiceTimeForRecreation으로 제공된다. 출처: https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours . 법적으로 운전자가 업무에서 해방되었는지 따로 확인하지 않고 이를 무조건 켜면 안 된다(독일 §21a 근거: https://www.gesetze-im-internet.de/arbzg/__21a.html ).

[제안] TAKT는 이 계약을 모방하되 더 엄격하게 한다. 누락 필드는 기본 0을 쓰지 않고 unknown으로 처리한다. PTV에 맡길 수 있는 부분은 후보 ETA·휴게 배치·거리 계산이며, 일일 예외 사용권·주간 보상·장소·국가법 및 실제 휴게 활동의 최종 승인은 별도 감사기로 한다.

### 2.4 HERE: 일정에 놓는 break와 누적 자원을 제한하는 restTimes의 차이

[벤더] HERE Tour Planning의 breaks는 특정 시간창과 길이를 입력하는 기능이다. maxDrivingTime은 서비스·대기 등을 제외한 주행시간 제한이며 shiftTime과 구별한다. 별도의 restTimes 문서는 누적 근로 또는 운전 등에 대한 반복 휴게 모델을 보여 준다. https://docs.here.com/tour-planning/docs/breaks ; https://docs.here.com/tour-planning/docs/max-driving-time ; https://docs.here.com/tour-planning/docs/rest-times .

[벤더] breaks 문서의 결과 예시 한 투어: duration 17,918초, driving 6,897초, serving 4,980초, waiting 4,241초, break 1,800초(합계 17,918초). 해당 예시는 EU 법정 45분의 실측이 아니라 문서의 30분 휴게 샘플이다. https://docs.here.com/tour-planning/docs/breaks .

$$
u_{drive}=6897/17918\approx38.49\%,\quad
u_{break}=1800/17918\approx10.05\%
$$

분모는 이 샘플 투어의 경과초, 분자는 각각 운전·휴게초. 위 비율은 고객 사례의 HOS 손실률이 아니라 API 응답의 계측 검산이다. 휴게가 soft constraint라는 설명은 이 breaks 기능에 한정한다. restTimes에 대해서 같은 생략 동작이 적용된다는 근거는 not found. restTimes의 모든 현대 EU 주간·보상·근로·국가 프로필의 완전성 역시 not found.

[벤더] HERE Route Matching에는 restTimes 파라미터를 사용해 실제 경로의 운전·정지 시간을 평가하는 별도 기능이 있다. 4개 값 형태는 운전시간 기준이며 기타 업무가 포함되지 않는다고 문서화한다. https://docs.here.com/routing/docs/driver-rest-time . 11시간의 초 표기에서 문서 내 숫자 39,600과 36,600의 불일치가 보인다. 법령의 11시간=39,600초를 기준으로 삼고 해당 문서 표기 오류 가능성은 실제 API 동작 확인 전 미확정으로 남긴다.

[제안] 공통 벤더 어댑터의 출력 계약:

| 출력 | 단위/값 | 판정 |
|---|---|---|
| proposedActivities | 시작/종료 틱 및 위치별 DRIVE/WORK/AVAILABILITY/BREAK/REST | 후보일 뿐 |
| unassignedJobs | 작업 ID 목록 | 서비스 목표와 별도 평가 |
| vendorViolations | 벤더 경고 코드 | 하나라도 있으면 자동 승인 금지 |
| coverage | 지원 규칙, 미지원 규칙, profileVersion | 누락이면 완전 준수 아님 |
| independentVerdict | PASS / FAIL / UNKNOWN | PASS만 실행 가능 |
| evidence | 기사 ID, 차량 ID, 규칙 조항, 전후 상태, 실패 지점 | 감사용 |

근거 및 한계: https://docs.here.com/tour-planning/docs/breaks ; https://docs.here.com/tour-planning/docs/dynamic-replanning ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules . 이 표는 인터페이스 제안이다.

### 2.5 안전한 휴게 위치를 운영 자원으로 취급

[법정 표준] Delegated Regulation (EU) 2022/1012 Annex I–II는 안전·보안 주차장의 최소 서비스 및 네 보안 등급(Bronze/Silver/Gold/Platinum), 독립 인증 및 감사 절차를 정한다. https://eur-lex.europa.eu/eli/reg_del/2022/1012/oj/eng . 이 기준을 모든 법정 휴게의 유일한 인정 조건으로 확대 해석하면 안 된다. 별도로 561/2006 Art.8의 일일/주간휴식 장소 조건을 확인한다. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

[제안] 주차장 p에 대해 시간 t의 수용대수 K_p, 점유대수 n_p(t), 예약대수 b_p(t)(중복 제외), 차량/화물/기사 활동에 맞는 적합성 Z_p(d,k,h,G,A), 해당 위치까지 예상 운전시간 τ_{ip} (분)를 설정한다.

$$
n_p(t)+b_p(t)<K_p,\qquad Z_p=1,\qquad \tau_{ip}\le R_c/60
$$

여기서 R_c는 초 단위 연속운전 잔여량. 다른 일일/주간·근로 및 도착 기한 제약도 함께 적용한다. 주차 면수가 적더라도 모든 기사에게 임의로 감속을 주지 않고, 주차장 점유·도달 가능성을 별도 사건으로 다룬다. 도착 후 만차라면 적법한 대안 경로의 존재 여부를 다시 확인한다. 실제 위치별 수용량·점유확률·예약 데이터: Leipzig용 검증자료 not found. 근거: https://transport.ec.europa.eu/news-events/news/more-safe-and-secure-parking-professional-drivers-needed-eu-study-reveals-2025-04-11_en ; https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 .

## 3. (c) 현장 수치: 무엇이 관측됐고 무엇을 용량손실로 보면 안 되는가

### 3.1 가장 유용한 신규 자료: 프랑스 SDES 타코그래프 조사

[관측] Serge Lambrey (2024), 프랑스 SDES, *La durée hebdomadaire de service des conducteurs de poids lourds du transport routier de marchandises baisse de 12 minutes en 2023*. 공식 정부 통계; 타코그래프 판독 후 Insee 임금근로자 기반 보정. 조사 대상은 프랑스(마요트 제외) 도로 화물운송 기업 49.41A/49.41B의 중량차량 고용 운전자. 주간 수치는 5일 이상 근무한 주, 일일 지표는 모든 근무일을 포함한다. 지역/장거리 구분은 단순 km 경계가 아니라 월 6회 이상 집 밖에서 의무적인 일일휴식을 하는지 여부에 기초한다. https://www.statistiques.developpement-durable.gouv.fr/la-duree-hebdomadaire-de-service-des-conducteurs-de-poids-lourds-du-transport-routier-de-1 .

| 2023 지표 | 지역(courte distance) | 장거리(grands routiers) |
|---|---:|---:|
| 주간 서비스시간 | 44 h 01 min | 47 h 47 min |
| 주간 운전 | 26 h 27 min | 35 h 23 min |
| 기타 작업 | 17 h 10 min | 11 h 49 min |
| 대기(위 3개 수치로 계산한 잔차, 원자료 반올림 가능) | 약 24 min | 약 35 min |
| 서비스 중 운전 비율(공표) | 60% | 74% |
| 서비스 중 기타 작업(공표) | 39% | 25% |
| 평균 일일 활동 폭(휴게 포함) | 9 h 51 min | 11 h 06 min |
| 평균 일일 주행 | 301 km | 449 km |
| 연간 거리/운전시간의 평균속도 | 57.0 km/h | 66.9 km/h |
| 월 근무일 | 16.9일 | 17.5일 |
| 평균 주간 서비스시간 48h 이상 기사 비율 | 24.7% | 51.3% |

표의 공표값 및 정의는 SDES 원문: https://www.statistiques.developpement-durable.gouv.fr/la-duree-hebdomadaire-de-service-des-conducteurs-de-poids-lourds-du-transport-routier-de-1 . 대기 잔차는 각각 2,641−1,587−1,030=24분, 2,867−2,123−709=35분의 자체 계산이며 개별 관측 대기를 복원한 것은 아니다.

다른 연도 비교: 2020년 지역 43:35 서비스, 26:26 운전, 16:40 기타 작업, 0:29 대기; 장거리 48:07, 35:24, 12:11, 0:32. 2022년부터는 조사 모집단 일부를 제외했으므로 연도 변화 전체를 HOS 효과로 해석하지 않는다. 자료: SDES (2022), *Données sociales du transport routier de marchandises*, §4.1, https://www.statistiques.developpement-durable.gouv.fr/edition-numerique/donnees-sociales-transport-routier-marchandises/9-41-le-temps-de-service ; 2023년 조사 범위 설명은 위 2024 SDES 기사.

[계산/제안] 관측 서비스 비율의 정의:

$$
S=D+W+A,\qquad u_{service}=D/S
$$

D=운전, W=기타 업무, A=SDES 정의의 대기 시간, 모두 분. 2023년 지역의 u_service=1587/2641≈60.09%, 장거리=2123/2867≈74.05%. 39% 기타 작업은 HOS로 인해 사라진 수송능력이라는 뜻이 아니다. 서비스시간의 분모에는 모든 휴식·휴게가 포함되는 것이 아니며 일일 활동 폭은 별도 지표이다. 프랑스 정의를 독일의 법정 근로시간과 그대로 동일시하지 않는다. 원문: https://www.statistiques.developpement-durable.gouv.fr/la-duree-hebdomadaire-de-service-des-conducteurs-de-poids-lourds-du-transport-routier-de-1 ; 독일 대기 분류: https://www.gesetze-im-internet.de/arbzg/__21a.html .

[제안] 이 통계를 적용하는 방법:

- 지역판의 기사 시간 예산에서 기타 업무/운전 비중이 거의 0인 결과가 반복되면 모델링 누락 가능성을 점검한다. 단, 동일 모집단이라고 증명하지 않은 한 60%를 합격 강제값으로 사용하지 않는다.
- 공장 밀크런 도크에서 별도 하역 인력 여부가 다르면 기타 업무 비율 역시 달라질 수 있으므로 원시 이벤트를 따로 측정한다.
- 2024/2025 동일 조사 결과 수치 및 독일/체코 자동차 부품 물류에 특화된 동일 분모 자료: not found. 2023 자료를 최신이라고 단정하지 않는다.

### 3.2 도크 지연·주차 제약과 현실의 규제 이행

| 자료 | 보고 수치 | 전이 조건 및 한계 |
|---|---|---|
| European Commission DG MOVE (2025), *Study on the availability of suitable rest facilities for professional drivers...*, Publications Office, DOI 10.2832/7101639 | EU 안전·보안 주차 공간 부족 추정 390,057면, 2040년 전망 483,000면 | 인증시설 수요 추정이며 미인증 일반 주차장의 실제 점유율 및 지역판 만차 확률과 다름. https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 ; https://transport.ec.europa.eu/news-events/news/more-safe-and-secure-parking-professional-drivers-needed-eu-study-reveals-2025-04-11_en |
| European Commission (2024), COM(2024)405 final, 32nd implementation report, 2021–22 관측 | 검사 100 근무일당 적발 2.7건; 도로변 2.11, 사업장 3.81 | 검사 기반이며 무작위 전체 운전자의 위반 확률이나 감산율 아님. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 |
| Alex Leslie, Dan Murray (2024), American Transportation Research Institute, *Costs and Consequences of Truck Driver Detention: A Comprehensive Analysis* | 미국 2023년 조사에서 2시간 초과 detention 보고 정차 비율 39.3%, 부문별 기사 연간 117–209시간 | 미국의 고객시설 체류 조사, EU 법령 효과가 아님. 도크 지연을 HOS와 별도로 계측하는 참고. https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ ; https://trid.trb.org/View/2427471 |

[관측] EC 2024 보고서에서 적발 구성의 휴게 18%, 휴식 19%, 운전 14%, 운전기록 27%, 기록기기 12%, 기타 업무 기록 부족 10%가 보고됐다. 분모는 유형이 집계된 적발 위반이며 운행 수·운전자의 비율이 아니다. 위반 위험 기반 검사와 관측 차이가 있는 점, 근로시간 이행에 대한 비교 가능한 정량자료가 부족하다는 점도 보고서가 지적한다. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 . 2023–24 기간의 차기 보고서 원문 확인: not found. 따라서 실제 모델은 운전/휴게 가드뿐 아니라 누락 기록과 자료 불일치를 검출해야 한다. 적발 비율을 시뮬레이터의 목표 위반율로 사용하지 않는다.

### 3.3 벤더 고객 사례: 수치의 질을 구별할 것

| 사례/발행처 (연도) | 공개 내용 | 용량손실 근거인가? |
|---|---|---|
| ASCO / Webfleet, 고객 사례(공개연도 not found, 열람일 2026-11-29) | 원격 타코그래프 다운로드를 트럭 102대에 적용하고 남은 운전시간으로 선제 휴게 안내. 전체 전개 383대(밴·트럭·트레일러 포함). https://www.webfleet.com/en_ie/webfleet/resources/story/asco/ | 아니오. HOS만의 효과, 기사 수, 이전/이후 물량·휴게·휴식 시계열 not found |
| Flynn RoadFreight / Frotcom, 고객 사례(도입 2023년, 페이지 발행연도 not found) | 기사 잔여 운전시간의 가시성과 원격 기사카드·차량기록 다운로드, 운용 시스템 연계 수요. https://www.frotcom.com/kc/road-transportation/flynn-roadfreight-improves-customer-service | 아니오. 공개 본문에서 HOS ON/OFF의 수송능력 비교 not found |
| VDO Fleet Live Services / VDO (공개연도 not found) | 남은 운전시간을 배차에 활용하는 기능 설명 및 갱신 조건. https://www.fleet.vdo.com/products/tachograph-live-services/ | 제품 명세. 실제 배차 개선의 독립 검증 not found |

이 사례들은 현재 잔여시간을 보고 배차한다는 실제 기능과 운영 요구를 뒷받침한다. 비용·연비·가동률 개선 홍보가 있다 하더라도 HOS 단독의 반사실적 효과로 해석하지 않는다. 구체적인 도입 ROI, 추가 필요 트랙터·기사·트레일러 수의 독립 쌍대 결과: not found.

### 3.4 유효 용량에 대한 현장용 계산: 겹치는 휴게와 한계에 걸린 활동

[계산/제안] 특정 고정 투어에 대해 휴게 및 휴식 활동과 다른 이유로 발생하는 유휴시간을 분리한다.

$$
B_{extra}=\left|\mathcal B\setminus \mathcal I_{eligible}\right|,\qquad
L_{direct}=B_{extra}+R_{extra}
$$

- 집합 B는 실제 계획/실적의 법정 휴게 시간구간 합집합, I_eligible은 HOS가 없어도 생기는 대기 중 기사에게 적격 휴게가 가능한 시간구간.
- |·|는 분 단위 구간 길이. R_extra는 운전자 휴식이 없었을 때 동일 근무·장비·수요 계획에서 추가로 움직일 수 있었던 시간과 겹치는 일일/주간휴식의 길이. 모든 11시간을 무조건 추가 손실로 차감하지 않는다.
- 동일 시간 중복 가산 금지. 기사 교대가 있으면 R_extra는 해당 기사 기준과 차량 기준이 다르다.
- B_extra와 R_extra는 고정 일정에서의 직접 시간 차이를 위한 정의이지, 시간창 실패와 공장 정지의 전체 효과가 아니다.

제품 근거: PTV의 서비스시간 휴게 활용 선택, https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours ; 독일 적격 휴게 분류 근거: https://www.gesetze-im-internet.de/arbzg/__21a.html .

[계산] 고정 투어의 HOS 없는 시간이 T0분, 적격 휴게 때문에 늘어난 시간이 ΔT분이라면 동일 화물량과 반복 가능 조건에서 회전율 감소는

$$
\rho_{cycle}=1-\frac{1/(T_0+\Delta T)}{1/T_0}
=\frac{\Delta T}{T_0+\Delta T}
$$

T0와 ΔT는 분, 분모는 HOS 반영 회전시간. 필요한 동등 자원 증가율은 ΔT/T0로 다른 지표다. 일정이 잘려 마지막 투어가 끝나지 않거나 시간창이 닫히면 이 연속 근사는 성립하지 않는다.

| 가정 사례 | T0, ΔT | 단순 회전율 감소 | 해석 |
|---|---:|---:|---|
| 짧은 투어, 누적·일일·근로 한도 충분 | 240분, 0분 | 0% | 휴게 추가 사건이 없는 가정 |
| 긴 투어에 45분 휴게가 도크 자유시간과 완전히 겹침 | 435분, 0분 | 0% | 활동 적격성 확인 필요 |
| 동일 투어, 기존 대기가 일부(15분) 적격이고 별도 30분으로 분할 요건 충족 | 435분, 30분 | 약 6.45% | 법정 분할 순서 등 다른 가드 만족 가정 |
| 동일 투어, 도크 대기가 적격하지 않아 별도 45분 | 435분, 45분 | 9.375% | 차량과 기사 고정, 반복 가능할 때 |
| 동일 투어 + 휴게장소 도달·정차 지연 15분 추가 | 435분, 60분 | 약 12.12% | 가상의 장소 지연; 실측 분포 아님 |

표의 45분·15+30분 근거는 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.7 및 휴게 중첩 예시 https://developer.myptv.com/en/documentation/routing-api/code-samples/routing/drivers-working-hours . 모든 T0·추가 지연과 계산된 범위는 본 보고서 합성 민감도이다. 0–12.12%를 산업 평균이라고 쓰지 않는다.

[계산] 두 법정 주의 90시간 제한과 독일 근로 제한은 장기 운전 상한의 별개 축이다. 예컨대 완전한 두 주를 선택하고 동일한 운전자 1명·트랙터 1대가 하루 24시간 가동 가능하다는 가상의 비교에서는 운전 상한/달력시간 =90/(14×24)=26.79%. 주 5일×8시간 근무의 가상 비교에서는 80시간 근로 예산으로 이미 운전 상한보다 먼저 제한될 수 있어 단순 73.21% 감산율 적용은 잘못이다. 법정 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.6 ; https://www.gesetze-im-internet.de/arbzg/__21a.html . 이는 상한과 반사실적 분모 차이를 보인 예시이며 실측 용량은 not found.

### 3.5 기사·트랙터·트레일러·화물별 병목을 구분하는 장부

[제안] 운행 구간별로 실제 활동 벡터를 보존한다. A_d(t)는 기사 d의 활동, M_k(t)는 트랙터 k의 물리 운행 여부(0/1), C_{kh}(t)는 트랙터-트레일러 연결 여부, Q_h(t)는 트레일러의 화물량(kg 또는 팔레트 수), X_f(t)는 화물 f의 상태다. 하나의 기사 휴게와 트랙터 유휴를 같은 사건으로 합산하지 않는다.

$$
U_k=\frac{\int_0^H M_k(t)dt}{H},\qquad
U_h^{loaded}=\frac{\int_0^H1(Q_h(t)>0)dt}{H},\qquad
U_d^{drive}=\frac{\int_0^H1(A_d(t)=DRIVE)dt}{H}
$$

H는 동일 평가기간(틱 또는 분); 모든 U는 0–1 무차원. 기사 가동률은 추가로 예정 근무시간 분모의 지표를 보고한다. 트레일러 적재 체류는 운행 여부와 무관하고, 화물 운송 성과와 같지 않다.

$$
Q_{del}=\sum_{f\in \mathcal D_H}q_f,\quad
P_k=Q_{del}/(N_k H),\quad
P_d=Q_{del}/(N_d H),\quad
P_h=Q_{del}/(N_h H)
$$

D_H=H까지 완료된 중복 제거 납품 집합, q_f=개·kg·팔레트 중 한 단위의 납품량. N_k,N_d,N_h는 고정 등록 트랙터·기사·트레일러 수. P의 단위는 해당 물량/자원·시간. 서로 다른 단위의 물량 합산 금지. 동일 납품을 분할 수거했다고 중복 계상하지 않는다. Eurostat의 관측량 예시는 운송톤, 톤-km, 차량-km, 운행 건수다. https://ec.europa.eu/eurostat/web/transport/information-data/road-transport . 내부 자원별 생산성 정의는 자체 제안.

$$
L_Q=1-\frac{Q_{HOS}}{Q_{noHOS}},\quad
I_k=\frac{N_{k,HOS}^{min}-N_{k,noHOS}^{min}}{N_{k,noHOS}^{min}}
$$

L_Q는 동일 자원·수요·근무표·시드에서의 완료 물량 변화율, I_k는 동일 서비스 목표(예: 정시율과 미완료 주문 한도)를 만족하는 최소 트랙터 수 증가율. noHOS는 물리·근무표·도크 등 다른 조건을 유지하면서 HOS 효과만 확인하는 비운영 비교 팔이다. Q_noHOS=0인 짝의 비율은 not defined로 따로 기록. 실제 수요 부족으로 양쪽이 모두 완료되면 L_Q=0이지만 예비능력이 같은 것은 아니다. 기사·트레일러도 동일 방식으로 각 최소 수를 탐색하고, 공동 최적 조합에서는 한 자원을 늘려 다른 자원이 줄 수 있어 자원별 최소를 독립적으로 더하지 않는다. 위 비교의 프로젝트 실측: not found.

[관측/자료] Eurostat의 거리 구간별 도로화물 통계 road_go_ta_dc, 1999–2025 (2026-07-30 갱신 표기)는 단거리 구성과 차량-km/톤-km 검산에 활용할 수 있다. https://ec.europa.eu/eurostat/databrowser/view/ROAD_GO_TA_DC/default/table?category=road.road_go.road_go_tot&lang=en . 공차 비율의 권장 분모는 전체 차량-km, 트럭 유휴시간과는 구분한다. 구체 2025 국가별 공차 수치를 이번 보고서에서 다시 계산하지 않았다. HOS 자체 손실의 근거로 사용하지 않는다.

## 4. (d) 공개 자료, 벤치마크 및 코드: 실무 검증에 바로 가져올 수 있는 것

| 자료 및 원문 URL | 무엇이 공개되는가 | 접근·사용 조건/제약 | 검증에 쓸 부분 |
|---|---|---|---|
| SDES (Serge Lambrey, 2024), https://www.statistiques.developpement-durable.gouv.fr/la-duree-hebdomadaire-de-service-des-conducteurs-de-poids-lourds-du-transport-routier-de-1 | 2002–2023 연간 서비스시간 XLSX와 2023 그림·표 XLSX 다운로드 링크 | 공개 통계. 개별 기사 원시 기록 및 해당 XLSX의 구체 재배포 조건 not found; 원문 링크 유지 | 지역/장거리별 운전·기타 업무 구성, 분모 맞춤 검산 |
| Eurostat (2026 공개표), https://ec.europa.eu/eurostat/databrowser/view/ROAD_GO_TA_DC/default/table?category=road.road_go.road_go_tot&lang=en ; https://ec.europa.eu/eurostat/databrowser/view/road_go_ta_dctg%24defaultview/default/table?lang=en | 거리·운송유형·품목별 t, tkm, 차량-km 등 | 일반 공개 자료는 출처 표기와 예외 조건 아래 재사용 허용. https://ec.europa.eu/eurostat/help/copyright-notice | 판의 거리·품목 혼합에 대한 외부 비교 |
| Eurostat, European road freight transport survey microdata, https://ec.europa.eu/eurostat/web/microdata/collections-research/european-road-freight-transport-survey | 차량·운행·화물 운송 작업의 익명화 미시자료, 2011년 기준연도부터 | scientific use files 전용, 신청 및 적격 연구기관 절차. 공개 무제한 다운로드/원시 HOS 활동 자료 아님 | 접근 승인 후 수거/납품·거리 분포 검토 |
| PTV Routing 예제, https://developer.myptv.com/en/documentation/routing-api/code-samples/routing/drivers-working-hours ; https://developer.myptv.com/en/documentation/routing-api/quick-start-routing-api | 기존 운전 이력, 서비스 중 휴게, 복합 운송 중 휴게 예제 | 문서 공개; API key 필요, 실행 한도·계약 확인. 최적화 엔진 오픈소스 라이선스 not found | 사전 이력 이월, 휴게 중첩 테스트 |
| HERE Tour Planning, https://docs.here.com/tour-planning/docs/breaks ; https://docs.here.com/tour-planning/docs/dynamic-replanning ; https://docs.here.com/tour-planning/docs/rest-times | 요청·응답 JSON 예제, 실행 중 재계획, restTimes 예시 | 이전 응답은 demo에서 자격증명 없이 보기 가능, 신규 계산은 API key 필요. https://docs.here.com/tour-planning/docs/demo-tool ; https://docs.here.com/tour-planning/docs/quick-start . 데이터 및 API 결과 재배포 조건 별도 | 출력 시간 합계 및 정차 이후 잔여 작업 재계획 |
| traconiq/tachoparser, https://github.com/traconiq/tachoparser | Go 기반 DDD 파일(기사카드·vehicle unit, 1세대/2세대 및 v2) 디코딩, 서명 확인 기능 및 JSON 출력 도구 | 저장소 LICENSE.md를 GitHub 플러그인으로 확인: GNU AGPL v3, https://github.com/traconiq/tachoparser/blob/main/LICENSE.md . 수정·결합·네트워크 제공 시 의무 검토. test/data 존재와 별개로 개별 파일의 실측성·재배포 동의는 not found | 기록 해석과 합성 이벤트의 상호 검증; 법정 배차 최적화기/완전 준수 판정기는 아님 |
| UK DVSA 공개 지침(2026 업데이트), https://www.gov.uk/guidance/drivers-hours-goods-vehicles/1-assimilated-and-aetr-rules-on-drivers-hours | 법정 운전/휴게/휴식 설명 및 예시 | 공개 열람, 영국 적용 규칙과 EU 적용 차이 확인; 예시의 최신 EU 등가성 검토 | 독립 경계시험의 후보 |
| EC DG MOVE 주차장 연구, DOI 10.2832/7101639, https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 | 주차장 공급/수요 연구, 연구 요약 및 공식 부록 안내 | 공개 보고서. 구체적인 장소별 실시간 점유자료와 API 조건 not found | 휴게시설이 무한하지 않다는 외부 근거 및 지도 후보 |

[제안] 파서 연계는 별도 오프라인 검증 도구부터 한다. README가 설명하는 실행 형태(원본 README URL: https://github.com/traconiq/tachoparser/blob/main/README.md ):

    dddparser -card < authorized-driver.ddd > driver.json
    dddparser -vu < authorized-vehicle.ddd > vehicle.json

파일명은 가상의 입력 예시. 서명 검증에 필요한 공식 공개키, 코드 커밋 해시, 파서 버전, 대상 기기 세대, 데이터 허락을 함께 기록한다. DDD가 디코딩된다는 것은 운전자 근로 분류 또는 법률 검증이 정확하다는 보장이 아니다. 파서 자체 및 샘플은 이번 작업에서 실행하지 않았다.

[제안] 최소 자료 계약은 sourceURL, retrievalDate, version/hash, jurisdiction, license, unit, samplingResolution, temporalCoverage, knownGaps, pseudonymization, redistributionAllowed를 저장한다. 실제 기사카드 DDD는 개인 운행 이력을 포함하므로 승인된 데이터만 내부 검증에 사용하고 공개 GitHub에는 원시 기록을 올리지 않는다. 개인정보 포함 자료의 공개 이용 허락 및 상업 벤치마크로 배포 가능한 익명 DDD와 대응 정답 일정: not found.

## 5. (e) TAKT 재현 시험 — 벤더의 장점은 이용하고 법적 누락은 검출

이 절의 시간·화물 수량·시드·판정 임계값은 본 조사에서 설계한 합성 fixture 및 실험 계약이며 산업 실측값이 아니다. 근거는 법령의 경계조건, 제품의 입력·출력 계약, 내부 판의 30초 해상도이다. 기존 보고서의 일반 경계시험 T01–T16을 복제하지 않고, **도크 휴게 중첩·기록 해상도·데이터 신선도·벤더 결과 승인**에 초점을 둔다.

### 5.1 검증용 고정 경로 P1: 실제 활동에 따른 휴게 중첩

단위: 분. 모든 시간은 2를 곱하여 30초 틱으로 실행. 시작 08:00, 시각 0. 기사 d1은 정상 일일/주간휴식을 이미 완료하고 초기 모든 운전·근로 카운터와 보상채무 0, 근무 가능. 야간근로 없음, 주간 한도 여유 충분, 마지막 일일휴식 종료 08:00, 이후 정상 휴식 가능. 차량 1대, 트레일러 1대, 팔레트 용량 6, 초기에 4팔레트 적재. 형상·질량·축하중 및 화물 호환은 사전에 적합함을 fixture에서 가정한다. 도로 구간 내 휴게 가능한 별도 정차 없음. B에는 적법한 휴게 위치가 있고 필요하면 45분 더 체류할 수 있다. 모든 도크와 주행시간은 고정, 중간 환적 없음.

| 이벤트 | 기준 시각(분) | 적재 전→후(팔레트) | 기사 활동/조건 |
|---|---:|---:|---|
| H→A | 0–120 | 4→4 | DRIVE 120 |
| A 납품 2 | 120–150 | 4→2 | WORK 30 |
| A→B | 150–270 | 2→2 | DRIVE 120 |
| B 사전 예정 도크 대기 | 270–315 | 2→2 | 아래 팔에서 활동 분류 변경 |
| B 수거 4 | 315–330 (추가 휴게가 없을 때) | 2→6 | WORK 15, 하역 인력과 상관없이 기사 업무 수행으로 정의 |
| B→C | 330–390 | 6→6 | DRIVE 60 |
| C 납품 4 | 390–405 | 6→2 | WORK 15 |
| C→H | 405–450 | 2→2 | DRIVE 45 |

H에 도착하면 투어 종료(남은 화물 2는 계속 트레일러에 남음). 평가기간 495분, C 완료기한 420분, 다른 정차 시간창 충분. 본 P1의 기준 T0=450분으로 3.4절의 435분 예시와 다른 독립 fixture이다.

B 도착 시 누적운전 c=240분(480틱); B 이후 C까지 60분 운전이므로 휴게 없이 주행하면 300>270분이 된다. 적격 휴게로 리셋해야 한다. Article 7 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . B 수거 15분을 실제 근로로 분리했으며 B 대기와 C 운전 사이에 업무가 끼어 있어도 그 전에 완료된 45분 적격 휴게는 인정된다.

| 실험 팔 | B의 45분 활동 | 기대 C 완료 / 복귀 | 기대 판정 |
|---|---|---|---|
| P1-A | HOS off; 동일 대기 45분, 비교용 WORK | 405 / 450 | 기준 시간, 법정 운영용 아님 |
| P1-B | HOS on; 다른 업무 없음, 기사가 자유롭게 쉴 수 있는 BREAK 45분 | 405 / 450 | 합법, C 정시, 추가 휴게 0 |
| P1-C | HOS on; 기사에게 사전 고지된 §21a(3) 1·2호 AVAILABILITY 45분 | 450 / 495 | 그 후 적격 BREAK 45분 필요, C 30분 지각 |
| P1-D | HOS on; 불확정 대기 중 직접 감독 WORK 45분 | 450 / 495 | 추가 BREAK 45분 필요, C 30분 지각 |
| P1-E | P1-D인데 벤더가 대기를 전부 BREAK로 분류한 결과를 강제 입력 | 벤더 예측 405 / 450일 수 있음 | 독립 감사기 FAIL, 실제 출발 승인 금지 |

추가 휴게 팔은 B 대기 후 315–360에 BREAK, B 수거 360–375, C 운전 375–435, C 업무 435–450, 복귀 450–495. 정상 근로 가드 검산: P1-D는 휴게 전 120+30+120+45=315분 근로, 휴게 후 15+60+15+45=135분 근로, 총 근로 450분이며 45분 휴게가 들어가므로 일반 EU 근로 휴게 요건을 충족한다고 가정한다. 나머지 일일·주간·두 주·정규휴식 조건은 위 초기상태로 통제한다. P1-A는 실제 법적 적합성 판정 대상에서는 위반으로 기록한다. 근거: https://www.gesetze-im-internet.de/arbzg/__21a.html ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj ; https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours .

정시 납품 C를 완료했는가의 지표는 P1-B 1/1, P1-C/D 0/1이고 최종 배송된 C의 물량은 세 팔 모두 4팔레트다. 동일 회전의 연속 근사 손실은 45/(450+45)=9.09%, 그러나 실제 H 내 납품량 감소 0%와 정시율 감소 100%p가 동시에 발생한다. 이는 합성 사례의 계산이며 산업 값이 아니다. 고정 감산율로 공장 정지·정시율 변화를 대체하면 안 되는 이유를 직접 확인하는 시험이다.

### 5.2 독립 보류(held-out): 관측 상태, 주간 누락, 기록 단위

개발자는 P1을 이용해 인터페이스를 맞춘 뒤 다음 입력과 기대값을 별도 파일에 고정하고 변경 없이 확인한다. 아래는 기대값만 작성한 것이고 실제 수행하지 않았다.

| ID | 입력 및 조건(시간 분, 특별 표기 제외) | 기대 결과 / 반증 기준 |
|---|---|---|
| PH1: 수신 지연 | B에서 수신한 기사 상태가 c=240이지만 수신 이후 실제 25분 추가 주행(별도 합법 구간)이 있었음. 다음 무정차 구간 10분, 대안 휴게 가능. 이벤트 원장으로 c=265 확인 | 관측값을 확인하지 않고 출발하면 275분 위반. 최신 이력 반영 시 거부 또는 사전 휴게. 최신 상태 확인 불가능이면 UNKNOWN/보수적 거부. VDO의 갱신 조건 근거: https://www.fleet.vdo.com/products/tachograph-live-services/ |
| PH2: 다일 프리셋 한계 | 운전 및 근로 한도에 여유가 있으나 마지막 주간휴식 종료 후 143시간, 다음 적법한 주간휴식 장소까지 90분 소요, 다른 장소/기사 없음 | 6×24h 시작 기한 위반이므로 독립 검사 FAIL. PTV 다일 프리셋을 적용한 벤더 결과가 feasible여도 승인 금지. https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| PH3: 기록 압축 | 앞뒤 분이 모두 DRIVE인 조건이 아닌 한 분, 30초 WORK 이후 30초 DRIVE; 다음 케이스에서는 순서 반전. 원시 활동은 각각 1틱 | 실제 운전 30초는 두 케이스 동일; 2016/799 확인 버전 요구사항 52에 따른 기록 활동은 각각 DRIVE 60초, WORK 60초. 두 원장 값 혼동하면 실패. https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng |
| PH4: 일반 break 생략 | HERE breaks 샘플의 휴게를 제거한 후보 응답을 로컬 fixture로 주입, 실제 누적운전 270분 직후 추가 1틱 운전 | 벤더의 soft 제약 응답으로 취급하고 법정 FAIL. 실제 HERE 호출 결과로 주장하지 않음. https://docs.here.com/tour-planning/docs/breaks ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| PH5: 휴게소 포화 | c=260분, 10분 거리 P의 모든 면수 점유, P 이후 다음 정차 5분 추가, 대체 가능 장소 없음(안전한 정차도 없음). 출발 전 이 정보 관측 | c≤270과 장소 가용성을 동시 만족하는 계획 없음. 출발을 승인하면 실패. https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| PH6: 기사 인계와 화물 보존 | B에서 d1 휴게 필요, d2 충분한 이력 보유, 트랙터 k1 및 적재 트레일러 h1(6팔레트)은 동일. 인계 15분 WORK 후 d2 운전. d1은 인계 뒤 자유시간 확보 | d2 카운터 사용, d1의 이력과 휴식 지속 확인. 동일 트레일러에 6팔레트 유지. 트랙터만 교체하고 같은 d1이면 리셋 금지. 제품의 기사 가시성 근거 https://www.fleet.vdo.com/products/tachograph-live-services/ ; 재계획 근거 https://docs.here.com/tour-planning/docs/dynamic-replanning |
| PH7: 판 밖 이력 | 월요일 00:00 판 시작, 직전 주 55h 운전, 현재 주 34h 누적 후 다음 정차에 90분 필요. 다른 한도 여유 | 두 주 총 89h에 1.5h 더하는 경로 거부. 1h까지 가능. 초기 이력이 없으면 0으로 가정하지 않는다. https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/tachographs/questions-and-answers-tachograph-provisions-mobility-package-1_en ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |

PH2는 현재 구현의 주간 규제 검증이며 143h 직전에 정규 휴식을 배치할 다른 길이 존재하는지 fixture에서 배제한다. PH7의 34h는 판 시작 후 해당 주에서 적법하게 누적된 상태를 스냅샷으로 별도 주입한다. PH6에서는 기사 교대와 트레일러 교환을 서로 다른 사건으로 시험하며 법정 휴게 중에 인계 업무가 발생하면 휴게 시작이 그만큼 늦어지는 것을 검증한다.

### 5.3 외부 제품 예제로 계약 검증

[벤더] PTV 공개 샘플은 이미 2시간 운전한 기사의 약 7.5시간 추가 경로에 휴게와 일일휴식이 필요하다고 설명하고, 다른 예제는 이미 1시간 운전 후 약 4시간 경로에서 서비스시간을 휴게로 사용할 때 도착이 빨라질 수 있음을 보여준다. 샘플 자체가 현재시각을 기준으로 계산되고 각 서비스시간을 1시간으로 고정한다고 안내한다. https://developer.myptv.com/en/documentation/routing-api/code-samples/routing/drivers-working-hours . 그대로 재실행하면 지도/교통/시각 버전 차이로 결과가 달라질 수 있다.

[제안] 비교 절차: 가능한 경우 절대 출발시각·거리 행렬·교통 가정·서비스시간·프리셋·원장 값을 고정하고 요청 및 응답을 해시와 함께 저장한다. 같은 지도/교통 버전을 사용할 수 없다면 정확한 ETA 일치를 요구하지 말고 (i) 사전 운전 이월, (ii) 휴게 종류 및 길이, (iii) 활동 시간 합계, (iv) 위반 응답 처리만 검증한다. API 사용권과 실행 자격증명 미확보로 실행 결과: not found. 공개 문서: https://developer.myptv.com/en/documentation/routing-api/quick-start-routing-api ; https://docs.here.com/tour-planning/docs/quick-start .

HERE breaks 샘플의 수치 17,918=6,897+4,980+4,241+1,800초를 로컬 파서 단위시험 정답으로 쓴다. 문서 JSON 구조 변경 시 버전별 fixture를 보존한다. 새 API 결과를 생성하지 않고 공개 예시만 계산했으며, 이 합계가 맞더라도 법령 전체를 검증한 것은 아니다. https://docs.here.com/tour-planning/docs/breaks .

### 5.4 실제 판 실험: 무엇을 바꿨을 때 용량이 감소했는지 식별

[제안] 기존 24,780틱 Leipzig 판에서 시작하고, 다른 지역판 한 개(예: Skoda)를 보류판으로 선택하되 국가별 규칙을 바꿔서 비교할 때에는 물류 구성 효과와 규칙 효과를 따로 분리한다. 기사 수와 근무표를 최초 확정한다. 판이 약 8.6일이므로 주 경계 및 판 시작 전 이력, 판 종료 후 보상채무·다음 적법 휴식의 가능 여부를 검증한다. 내부 브리프 공개 URL: not found; 법정 기록 범위 참고 https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/tachographs/questions-and-answers-tachograph-provisions-mobility-package-1_en .

| 팔 | 설정 | 식별하는 효과 |
|---|---|---|
| A | HOS off, 원래 교대/근무표·물리적 작업·수요 그대로 | 반사실적 수송능력. 실운영 불가 |
| B | 현행 TAKT HOS, 원래 교대/근무표 그대로 | 현재 구현이 주는 효과 |
| C | 신규 규칙/독립 감사기, 활동 분류/기존 근무표 유지 | 규칙·기록의 추가 효과 |
| D | C + 사실 확인된 도크 적격 휴게 중첩 허용 | 휴게 중첩이 회복하는 시간과 성과 |
| E | D + 기사 교대/트랙터·트레일러 분리, 인계 시간과 비용 추가 | 자원 분리가 회복하는 용량 |
| F | E + 관측 지연·도크 지연·주차 용량 및 만차, 독립 감사 유지 | 운영 불확실성 효과 |

팔 D의 허용은 가상의 휴게 중첩이 아니라 실제 작업분류 및 자유시간 조건을 만족하는 경우다. 팔 E의 추가 기사 수가 다르면 N_d와 임금을 반드시 별도 표기한다. F의 지연 분포는 현장 원자료가 없으면 명시적 민감도 입력이며 산업 분포로 주장 금지. 근거: https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours ; https://www.gesetze-im-internet.de/arbzg/__21a.html ; https://docs.here.com/tour-planning/docs/dynamic-replanning ; https://www.fleet.vdo.com/products/tachograph-live-services/ ; https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 .

제안하는 실험 순서: 소수 결정론적 사건 → 15개 탐색 시드 쌍 → 봉인된 30개 보류 시드 쌍. 이 시드 수는 통계 표준이 아니고 내부 프로젝트의 쌍대 실험을 확장한 선택이다. 외생 수요·교통·도크·고장 난수는 독립 스트림/키로 통제한다. 미래 사건 실현값을 배차기에 노출하지 않는다. 비용은 기존 승인 계약을 유지하고, 미완료 작지·만기 경과 시간을 함께 기록한다. 내부 장부의 종료 시 미완료 지각비용 누락 가능성(브리프 L22)은 별도 보고 사항이며 이 조사에서 수정하지 않는다.

$$
\Delta_s=Q_{C,s}-Q_{A,s},\quad
\overline\Delta=\frac1n\sum_s\Delta_s,\quad
\text{paired SE}=\frac{SD(\Delta_s)}{\sqrt n}
$$

s는 시드, n은 시드 쌍 수, SD는 쌍별 차이의 표본 표준편차. 물량·정시율·법적 위반·자원 이용시간 모두 같은 방식으로 쌍을 이룬다. 수요가 부족한 경우 가상 수요 증가 실험을 별도 두어 포화 시 용량을 측정하고 기존 수요판의 효과와 분리한다. 실제 데이터 및 시험 결과: not found.

### 5.5 판정, 계측 스키마, 반증 조건

필수 로그 (제안): eventId, driverId, tractorId, trailerId, freightIds, stopId, actualStartTick, actualEndTick, receivedTick, activity, legalBreakEligible, knownWaitDuration, ruleVersion, countryProfile, countersBefore, countersAfter, recordMinute, independentVerdict, violationCode, predictedArrival, actualArrival, pickupQty, deliveryQty, loadBefore, loadAfter, restSiteId, capacityAtDecision. 별도로 HOS로 인한 추가 지연, 겹친 적격 휴게, 기사 교대 및 실제 트레일러 결합 상태를 계측한다. 정보 구조 근거는 https://www.fleet.vdo.com/products/tachograph-live-services/ ; https://docs.here.com/tour-planning/docs/dynamic-replanning ; https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules .

| 반증/실패 | 사전 계약 |
|---|---|
| 법적 건전성 | 일반 운행 승인 대상에서 P1-E 또는 PH1/2/4/5/7의 위반을 한 건이라도 PASS하면 기각 |
| 지나치게 보수적인 판정 | 완전한 입력의 P1-B나 PH6에서 적법한 고정 계획을 불가능하다고 판정하면 해당 구현의 완전성 주장 기각. 제한 탐색이면 UNKNOWN 비율로 별도 보고 |
| 관측 처리 | stale 데이터나 누락 원장을 0으로 간주해 배차 승인을 하면 기각 |
| 활동 분류 | 독일 §21a 해당 AVAILABILITY를 자동 BREAK로 인정하거나 작업 감시를 휴게로 처리하면 기각 |
| 기록 해상도 | PH3의 실제/기록 원장 구분 누락 또는 해당 버전 명세 불일치 시 기각 |
| 자원 보존 | 기사 교대가 이전 기사 상태를 지우거나 트레일러 없는 화물이 이동하면 기각 |
| 용량 측정 | 시간 중복 가산, 기준·신규 팔의 다른 수요/교통 실현값, 자원 분모 누락 시 수치 무효 |
| 경제성 | 법정 위반 0 외의 비용·정시율 합격 마진은 기존 승인된 판정 계약을 따른다. 새 마진을 임의 설정하지 않는다. |
| 단일 감산 계수 | 개발판의 회전율만 맞춘 상수가 도크 휴게 중첩 여부가 다른 보류판의 정시율·수송량을 동시에 재현하지 못하면 폐기. 허용오차 수치는 프로젝트 소유자 승인 전 not found |

이 합격 기준은 산업 표준의 통계 판정 기준이 아니라 안전 가드와 검증 설계 제안이다. 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://www.gesetze-im-internet.de/arbzg/__21a.html ; https://docs.here.com/tour-planning/docs/breaks ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules .

## 6. 실무와 학계의 차이 — 판정

| 쟁점 | 실무 증거 | 이번 판정 |
|---|---|---|
| 경로를 생성하면 실행 가능성이 보장되는가 | HERE 일반 휴게 soft, PTV 주간 휴식 미지원 및 위반 이벤트. https://docs.here.com/tour-planning/docs/breaks ; https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules | [확정된 제품 계약] 아니다. 학술 문제에서 하드 제약을 명시하는 것과 제품 구현 범위는 다르다. 완전 법률 준수율의 독립 벤치마크 not found |
| 사전 이력 없이 새 투어를 계획해도 되는가 | PTV Work Logbook 및 VDO 기사 잔여시간, 집행기관 과거 기록 요구. https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours ; https://www.fleet.vdo.com/products/tachograph-live-services/ ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/tachographs/questions-and-answers-tachograph-provisions-mobility-package-1_en | [법정/벤더] 사전 이력을 반영해야 함. 센서·통신 장애 시 불확실성 명시 |
| 정차시간은 전부 운전 손실인가 | SDES 관측 지역 서비스 중 운전 60%, 기타 작업 39%. https://www.statistiques.developpement-durable.gouv.fr/la-duree-hebdomadaire-de-service-des-conducteurs-de-poids-lourds-du-transport-routier-de-1 | [관측] 업무 비중이 큼. 원인이 HOS라는 인과 주장은 근거 없음 |
| 도크 대기를 휴게로 넣으면 좋은가 | PTV 선택 옵션, 독일 §21a 대기의 법적 구분. https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours ; https://www.gesetze-im-internet.de/arbzg/__21a.html | [조건부] 실제 적격인 경우만. 비용 최소화를 위해 임의 분류하는 방법은 불가 |
| 주차공간이 항상 존재하는가 | EU 2025 주차 부족 연구. https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 | [관측/추정] 공간은 독립 제약. 지역별 실시간 점유 확률 not found |
| 기사/트럭의 실제 생산성 손실이 얼마인가 | 제품 사례와 행정통계는 기능/관측량/적발만 제공. https://www.webfleet.com/en_ie/webfleet/resources/story/asco/ ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 | [미확인] 자동차 인바운드 HOS 단독 반사실적 손실률 not found. 학계의 벤치마크 증분을 그대로 이식하지 않는다. |

정리하면, 가장 확실한 실무 변경은 **기사의 법정 시간 원장과 차량·화물 운용 원장을 분리하고, 벤더의 ETA/일정 결과를 독립적으로 승인하며, 정차에서 휴게와 기존 대기의 겹침을 사실에 맞게 계측하는 것**이다. 용량은 회전율과 완료/정시 물량 및 자원별 최소 필요 수로 따로 보고한다. 이번 조사는 실제 독일·체코 자동차 공장 데이터와 상용 API 실행 권한 없이 공개 근거를 검토했으며, 구체 손실률의 이전 가능성·최신 타코그래프 통합본 전체 대조·국가별 단체협약·실측 도크 및 휴게시설 자료는 미확인이다.

## 7. 최종 권고 — 우리 경우에 달라지는 것과 출처

| ID | 이 시각이 TAKT에서 바꾸는 것 | 직접 근거 URL / 판정 |
|---|---|---|
| Q119-P01 | 기사별 Work Logbook 및 잔여시간 서비스, 수신시각·누락 상태 저장 | https://developer.myptv.com/en/documentation/routing-api/concepts/drivers-working-hours ; https://www.fleet.vdo.com/products/tachograph-live-services/ — 채택 권고 |
| Q119-P02 | 30초 물리 이벤트와 1분 타코그래프 재현 원장을 분리 | https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng — 확인 버전 시험 채택; 최신 통합본 재검증 |
| Q119-P03 | 독일 근로·availability·휴게의 구분 및 도크 적격성 입력 | https://www.gesetze-im-internet.de/arbzg/__21a.html — P1 필수, 국가 프로필 별도 |
| Q119-P04 | 벤더 위반/미배정과 독립 법정 감사 통과를 구분, 주간/두 주 검사 누락 금지 | https://developer.myptv.com/en/documentation/route-optimization-api/concepts/drivers-working-hours-break-and-rest-rules ; https://docs.here.com/tour-planning/docs/breaks ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ — PH2/4/7 필수 |
| Q119-P05 | 정차/지연/인계 뒤 현재 위치·시각·화물·기사 상태로 재계획 | https://docs.here.com/tour-planning/docs/dynamic-replanning ; https://www.fleet.vdo.com/products/tachograph-live-services/ — PH1/6 필수 |
| Q119-P06 | 휴게장소 수용량, 적합 등급, 도달가능성 분리 | https://eur-lex.europa.eu/eli/reg_del/2022/1012/oj/eng ; https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 — PH5 필수; 지역 데이터 not found |
| Q119-P07 | 지역 기사 서비스 중 운전·기타 업무의 외부 관측값과 비교하되 고정 감산율 금지 | https://www.statistiques.developpement-durable.gouv.fr/la-duree-hebdomadaire-de-service-des-conducteurs-de-poids-lourds-du-transport-routier-de-1 ; https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ — 지역판 직접 실측 not found |
| Q119-P08 | 운행거리·톤-km·운행수와 기사/차량/트레일러 생산성 분모 명시 | https://ec.europa.eu/eurostat/web/transport/information-data/road-transport ; https://ec.europa.eu/eurostat/web/microdata/collections-research/european-road-freight-transport-survey — 공개 집계 사용, 미시자료 승인 필요 |
| Q119-P09 | DDD 파서는 기록 변환 검증용으로만 검토, AGPL 검토 및 개인정보 파일 미공개 | https://github.com/traconiq/tachoparser ; https://github.com/traconiq/tachoparser/blob/main/LICENSE.md — 실행 및 독립 법적 정답 자료 not found |
| Q119-P10 | 판 밖의 이력·기사/차량 연결과 실제 활동 누락 감사, 위반율을 실측 목표로 사용하지 않음 | https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/tachographs/questions-and-answers-tachograph-provisions-mobility-package-1_en ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 — 감사 우선 |
| Q119-P11 | P1 중첩/정시성 시험, 독립 보류 PH1–7, 쌍대 판 실험으로 실제 유효 용량을 식별 | https://developer.myptv.com/en/documentation/routing-api/code-samples/routing/drivers-working-hours ; https://docs.here.com/tour-planning/docs/rest-times ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ — 설계 제안; 실제 결과 not found |
