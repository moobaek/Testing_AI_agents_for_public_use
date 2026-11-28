---
id: X030-webgpt-data
question_id: X030
domain: dispatch-loading
source: webgpt-data
title: 도크 안전 인터록과 조기 출발 방지
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #6 — 도크 체류시간을 줄이는 정책이 안전 확인 절차를 생략하지 못하게 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X030 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 비동기 도크 안전의 재사용 가능 검증 자산 — X030 보완 보고서

조사 기준일: 2026-11-28. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt.md 를 GitHub 플러그인으로 읽었다. 그 보고서의 단일 방문 안전 모델, 관할별 법규 목록 및 기존 사고 3건을 다시 서술하기보다, 신규 공개 원자료, 데이터 구조, 라이선스, 재현 패키지, 실제 공개 벤치마크 결함, 그리고 기존 검사의 미포함 범위를 확장한 실행 가능한 시험을 중심으로 조사했다. Deep Research는 사용하지 않았다.

## 0. 채택 요약과 증거의 경계

**결론: 사고 기록은 위험 사례의 오라클, 도크 설비 문서는 전이 가드의 오라클, 형식검증 벤치마크는 검증기의 오라클, 적재/경로 벤치마크는 방문별 물류 제약의 오라클로 각각 분리해야 한다.** 어느 하나의 공개 자료도 네 가지를 모두 제공하지 않는다. 검색한 범위에서 구속 상태·판 상태·복수 작업자 위치·출차 요청·등화·ACK·센서 장애·트랙터/트레일러 ID·화물 변경 및 실제 출차 시각을 함께 담은 도크 단위 원시 로그, 공개 정답지 또는 도크 전용 검증 대회: **not found**.

| 자산 | 당장 확보할 것 | 사용할 수 있는 검증 | 할 수 없는 검증 |
|---|---|---|---|
| OSHA 집행 데이터, SIR, ITA | 사고 ID, 본문, 분류 코드, 조사 기록 | 실제 존재한 위험 상황의 회귀 시험 | 출차당 사고확률, ACK 지연 분포 |
| 제조사 장비 매뉴얼 | 실제 옵션별 명령/완료 조건 | 구속·판·신호의 순서와 피드백 모델 | 전체 제품의 안전 인증, 모든 현장의 동일 동작 |
| MCC 2024, BEEM | 공개 인스턴스와 결과, 반례 | 상태공간 탐색기 및 시간논리 검사기 비교 | 도크 특화 경험적 위험률 |
| TLA+ Examples, Stateright, PLCverif, fast-check | 프로토콜 예제, 실행법, 라이선스 | 비동기 경합·ACK·시간 가정·제품 회귀 | 도크 장비의 실제 신뢰도 |
| 축하중·적재·PDPTW 공개 인스턴스 | 물류 제약 데이터와 독립 검증기 | 매 정류장 및 적재 변경 후 물리/시간 타당성 | 작업자 점유·안전 허가 |
| 이 보고서의 Python 참조 모델 | 아래 전문과 출력 | 2개 방문·2개 작업자·명령과 완료 분리·ACK 재생 반례 | 실제 게임 통합 및 안전 PLC 인증 |

직접 출처: https://www.osha.gov/data ; https://www.osha.gov/severe-injury-reports ; https://www.osha.gov/itadata ; https://mcc.lip6.fr/2024/results.php ; https://paradise.fi.muni.cz/beem/ ; https://github.com/tlaplus/Examples ; https://github.com/stateright/stateright ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/Demo.html ; https://fast-check.dev/docs/advanced/model-based-testing/ ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ .

[확립] 실제 공개 사고 기록 및 규정 문언, 공개된 데이터 사양과 검증 방법. [관행 사례] 제품 옵션 또는 현장 지침; 보급률은 모름. [제안] 이 프로젝트의 안전 게이트, 로그 스키마, 비용 산식, 데이터 매핑. [자체 실행] 아래 코드의 유한 그래프 계산값. [논쟁/한계] 관측되지 않은 고장 및 통제 불가능한 실제 이동, 통계적 대표성, 도구 자체 결함. [미확인] not found. 이 표기는 증거의 종류를 나타내며 신뢰도 점수는 아니다.

프로젝트 가정: 30초/tick의 제조 물류 판에서 한 도크에 한 번에 한 트레일러가 있고, 한 도크 방문 동안 수거·인도가 이루어진다. 기존 코드 변경은 이번 범위가 아니다. 안전 이벤트는 30초로 반올림하지 않고 틱 내부 순서를 유지한다고 가정한다. 본 실행의 물리적 구속/건넘판은 신뢰 가능한 장치로 축약하고 검출된 고장과 무검출 허위 안전 변형을 별도 취급했다. 두 연속 방문, 최대 두 점유자, 단일 현재 허가와 과거 ACK 존재 여부, 유한 상태 및 원자적 전이로 한정한다. 다른 보드의 실제 법적 적용 및 설비 장착 여부는 not found. 프로젝트 자체 자료는 내부 가정이지 공개 외부 데이터가 아니다. 내부 맥락: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt.md .

## 1. 사고 원자료와 재사용 조건

### 1.1 데이터 취득 카탈로그

| ID / 발행자 | 공개 취득 위치 및 규모 | 재사용 조건 | 증명 가능한 것 / 한계·결함 |
|---|---|---|---|
| D01 OSHA/DOL Enforcement Data (OSHA-170) | 개발자 사전 https://usdepartmentoflabor.github.io/Developer/health-and-safety/dol-osha-enforcement/ ; accident abstract 공개 메타데이터 https://catalog.data.gov/dataset/dol-enforcement-data-accident-abstract ; injury https://catalog.data.gov/dataset/dol-enforcement-data-accident-injury ; 다운로드 입구 https://dataportal.dol.gov/ . 개발자 자료는 연간 약 90,000건 검사 규모를 설명한다. 이는 사고 레코드 수가 아니다. 현재 각 테이블 행수/압축 크기 not found | 공개. DOL 정책상 연방정부 작성물은 일반적으로 public domain; 개별 데이터셋에 명시된 CC0/SPDX not found. 외부 제공 문구·이미지·개인정보를 일괄 재배포 가능하다고 가정하지 않음. https://www.dol.gov/general/aboutdol/copyright | 사고 본문과 규정 위반·검사의 연결. 검사 선택편향, 모든 방문 관측 부재, 사고마다 상세도 차이. 개발자 문서의 본문 검색 결과는 확인했으나 직접 열기 캐시 미스; 공식 데이터 카탈로그는 직접 열람 |
| D02 OSHA Severe Injury Reports (SIR) | https://www.osha.gov/severeinjury/ ; 대시보드 https://www.osha.gov/severe-injury-reports ; 확인한 스냅샷 2015-01-01~2025-11-30 직접 ZIP https://www.osha.gov/sites/default/files/January2015toNovember2025.zip . ZIP 링크의 응답형식 확인, 본 웹 도구가 압축 내용 미지원. 행수·파일 바이트 not found | DOL 공개 정책 위와 동일; 데이터별 명시 라이선스 not found | 중대 비치명 부상 서술·OIICS 분류·사업장. 연방 OSHA 관할만 포함, State Plan 관할 제외, 사망 제외, 지오코딩 정밀도 비보장. 전체 도크 방문/near-miss/무사고 분모 없음. https://www.osha.gov/severeinjury/ |
| D03 OSHA Injury Tracking Application (ITA) | https://www.osha.gov/itadata 에서 연도별 Summary와 Case Detail CSV 및 사전 다운로드. Summary 사고연도 2016년부터, case detail 2023년부터. 2025 사고연도 파일도 공개 목록에 있으나 서로 다른 캐시의 제출 마감일 표기가 다름; 고정 재현 시 2024 파일과 해당 사전을 먼저 선택. 현재 파일 행수·바이트 not found. https://www.osha.gov/sites/default/files/ITA_data_users_guide.pdf | DOL 공개 정책 동일. 데이터 자체 명시 라이선스 not found | 보고 의무 대상 사업장별 재해 및 사건 사례; 텍스트 비식별 처리. 사례 파일에 반복되는 사업장 총 근로시간을 사건별로 더하면 분모가 부풀려짐. 의무 대상은 산업·규모로 한정; 사고 보고 자체는 위반 인정이 아님 |
| D04 OSHA 조사·검사 상세 | https://www.osha.gov/data 에서 Investigation Summaries와 Inspection Number 검색. §1.3의 추가 사례 3건과 기존 사례 링크 | 위와 동일. 원문 보고서 전체 복제 대신 ID/URL과 추상화된 사건 보관 | 구체 상황/일부 인터뷰. 통신 로그·PLC 설정·발생 시각의 전체 이력 not found. 동일 기록 내 상충 가능 |
| D05 NIOSH CDC Stacks FACE | https://stacks.cdc.gov/view/cdc/165120 ; OR-FACE/OHSU, 2013-03-01, FACE 10OR006, 8쪽. DOI https://doi.org/10.26616/NIOSHSFACE10OR006 ; PDF https://stacks.cdc.gov/view/cdc/165120/cdc_165120_DS1.pdf | CDC Stacks 정책 https://stacks.cdc.gov/Content%20and%20Copyright ; 연방정부 작성 또는 위탁 자료 public domain 원칙, 개별 저작권 확인 필요. 이 보고서의 별도 CC 라이선스 not found | 구속, 트랙터 브레이크, 경사·사람 위치를 고려한 독립 위험 모드. 사망 사례 중심, 전체 도크 수 및 장치별 무사고 기록 없음 |
| D06 실제 운송 dwell 연구 데이터 (DOT OIG) | 2018 ST2018019, 부록의 원자료 설명: 2013-01-01~06-30 도착 2,984,340건, 연구 제한 적용 후 1,052,727건. 공개 보고서 https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf | 정부 보고서 공개; 제3자 공급 원자료의 다운로드 및 라이선스 not found | 도착·출발·운송업체·운전자·동력 차량·stop ID 개념. 트레일러 ID, 구속, 판, 지게차, ACK 세부 타임스탬프 없음. 도크 안전 지연의 직접 보정 불가 |

D03 규모의 보조 근거: OSHA의 2024 집계 보고서에는 Form 300A 제출 사업장 392,735개, 총 기록 재해·질병 1,478,310건이 보고된다. 이는 300/301 상세파일 행수와 같다고 간주하면 안 된다. 출처: https://www.osha.gov/sites/default/files/OSHA_2024_Work-Related_Injury_and_Illness_Summary.pdf (공개 집계 검색 본문; 파일 행수 직접 계산하지 않음). 데이터 사전: https://www.osha.gov/sites/default/files/case_detail_data_dictionary.pdf ; 최신 사전은 https://www.osha.gov/itadata 에서 선택. SIR와 ITA는 이름이 비슷해도 보고 대상·단위·범위가 다르므로 더하여 하나의 고유 사고 건수로 해석하지 않는다.

### 1.2 원자료 정규화 방법

DOL 개발자 사전에서 확인한 주요 테이블: accident의 summary_nr, report_id, event_date, event_desc; accident_abstract의 summary_nr, line_nr, abstract_text; accident_injury의 부상 관련 코딩; inspection 및 violation 계열. 공개 API 문서의 엔드포인트 https://data.dol.gov/get/accident ; https://data.dol.gov/get/accident_abstract ; https://data.dol.gov/get/accident_injury ; 문서에서는 offset 페이지네이션으로 기본 200개 제한을 넘길 수 있다고 설명한다. 실제 API 요청·인증·페이지네이션 검증은 미실시; 제공처에서 현재 접근 조건을 확인해야 한다. 출처: https://usdepartmentoflabor.github.io/Developer/health-and-safety/dol-osha-enforcement/ ; https://catalog.data.gov/dataset/dol-enforcement-data-accident-abstract .

수집용 의사 SQL(공식 테이블 정의에서 도출한 자체 제안, 특정 DOL DB에 실행한 결과 아님):

~~~sql
WITH abstracts AS (
  SELECT summary_nr,
         STRING_AGG(abstract_text, ' ' ORDER BY line_nr) AS narrative
  FROM accident_abstract
  GROUP BY summary_nr
)
SELECT a.summary_nr, a.report_id, a.event_date, a.event_desc, b.narrative
FROM accident a JOIN abstracts b ON a.summary_nr = b.summary_nr
WHERE LOWER(COALESCE(b.narrative,'') || ' ' || COALESCE(a.event_desc,''))
      ~ '(dock|bay|trailer|forklift|dockboard|leveler|bridge plate|chock)';
~~~

이 정규식은 후보 추출기이며 정답 라벨러가 아니다. 2차 검색 어휘는 pull away, drive off, move, creep, roll, premature, green light, red light, restraint, wheel chock, forklift 등으로 두고 수동 코딩한다. 문장이 여러 행이면 line_nr 순서로 이어야 하며, 사람별 부상 테이블을 조인한 뒤 고유 사고 ID를 먼저 집계한다. 서로 다른 데이터셋의 동일 사고는 date + 장소 + 사건 서술 + 공개 ID 후보를 비교하되 확신 없으면 별도 기록하고 중복 가능성을 표시한다. 원문 사전 근거는 위 DOL URL. 제안 스키마:

| 필드 | 값 및 의미 |
|---|---|
| source_id, record_url, retrieved_at, raw_sha256 | 원본의 고정 식별, 조회시각 및 내용 해시 |
| jurisdiction, year, reporting_scope, record_kind | 관할과 보고 범위 |
| observed, inferred, unknown | 직접 기록, 추정, 미기재를 구분; unknown은 false가 아님 |
| phase, forklift_zone, person_zone, plate, restraint, tractor_brake, coupling, signal_in, signal_out | 실제 확인 정보만 값 부여. 미기재면 unknown |
| driver_statement, loader_statement, investigator_conclusion | 서로 다른 진술을 하나의 참값으로 합치지 않음 |
| scenario, expected_rejection, incident_class, counterexample | 내부 추상 시험과 오라클 |
| labeler, review_status, version, rights | 수동 코딩 이력, 수정 기록, 재사용 조건 |

권장 보관 방식: 원자료 파일은 취득일·SHA-256·출처를 기록하고 저장소에는 허용된 최소한의 추상 시나리오만 넣는다. 개인정보·사업장 이름은 필요하지 않으므로 시험에서는 제거한다. 스키마는 자체 제안이며 사고 조사의 자료 구조는 D01~D05 출처 참조.

### 1.3 신규 사고 사례 — 일반 조사에 없던 유형

| 신규 ID / 원기록 | 보고된 상황과 증거 한계 | 게임 시험으로 변환(합성) |
|---|---|---|
| A01 OSHA 검사 1320248.015, 사건 2018-06-04 | 인터뷰 기반 본문은 하역이 진행 중이었으며 외부 운전자 측 정지 신호, 작업자 측 진입 신호가 있었는데도 차량이 움직였다고 보고한다. 서술은 입원했다고 하나 하단 코드 표는 비입원으로 나타난다. 원인·부상 분류를 임의로 정정하지 않음. https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1320248.015 | 신호만 있는 설계는 강제 이동까지 막는다고 가정하지 않는다. 통상 요청은 차단하고, 외부 강제 물리 이동은 별도 위험 사건으로 기록. 부상 심각도는 불일치 플래그 |
| A02 OSHA 검사 1559374.015, 조사 140389.015, 2021-10-14 | 차량이 도크에서 떠나면서 지게차가 도크 밖으로 떨어진 사고로 기술. 구속장치/신호와 ACK 상태 not found. https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1559374.015 (공식 검색 본문, 직접 열기 캐시 미스) | 지게차가 트레일러 안인지뿐 아니라 진입 경계·판 위인지도 점유로 취급; 원인 미기재를 센서 실패로 지정하지 않음 |
| A03 OSHA 검사 1414002.015, 조사 117784.015, 2019-07-03 | 동료와 적재 작업을 하던 중 차량의 예상치 못한 이동 및 지게차 관련 부상 보고. 고임/구속 구체 상태 not found. https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1414002.015 (공식 검색 본문, 직접 열기 캐시 미스) | 복수 작업자·기계가 남아 있을 수 있도록 마지막 작업자 철수 전 해제 차단. 해당 사고가 정확히 두 지게차였다고 주장하지 않음 |
| A04 OR-FACE 10OR006, 사건 2010-02-08, 보고 2013-03-01 | 배송 후 사람이 도크와 트레일러 사이에 다시 위치한 상태에서 차량이 움직였다. 조사 자료의 트레일러 브레이크 진술 차이가 있고, 슬라이딩 액슬 잠금과 주차 상태가 검토되었다. https://stacks.cdc.gov/view/cdc/165120 ; https://doi.org/10.26616/NIOSHSFACE10OR006 | 방문 종료 이후 재접근, 차량과 도크 사이 사람 점유, 차량의 의도하지 않은 이동, 트랙터와 트레일러의 상태 구분. 이 시험은 아래 단일 위험구역 모델의 외부 확장 과제 |

A01은 안전등을 아예 모델링하지 않는 경우뿐 아니라 신호의 존재가 물리 구속 또는 운전자 준수를 보증하지 않는다는 반례로 특히 유용하다. A04는 하역 완료 플래그 이후에 위험구역 재점유가 가능함을 보여주는 사건이다. 두 가지 모두 관측된 사고를 설계 요구로 변환한 것으로 원문에 digital ACK가 있었다는 뜻이 아니다. 사례 3건의 OSHA와 FACE 1건을 독립 도크 방문의 통계 표본으로 취급하지 않는다.

### 1.4 규정 원문을 회귀 시험의 요구사항으로 바꾸기

두 시드 URL을 직접 열어 확인했다. 다음은 범위를 제한한 요구 추적표다. 이미 조사한 EU, 한국, 일본의 상세 법규 목록을 반복하지 않는다.

| 자료 / 관할 | 근거의 구분 및 정확한 범위 | 테스트 요구로 변환 |
|---|---|---|
| OSHA eTool Load Handling, 미국 https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling | 공식 운영 지침/법 조문 인용. 진입 전 차량 구름 방지와 적재 바닥/건넘판 등 확인; 트랙터에서 분리된 트레일러에 필요한 지지 고려. CMV 집행 선점에 대한 주의도 명시 | 구속 미확인/바닥이나 지지 미확인/판 미확인이라면 ENTER 거부. eTool 일부 인용은 개정 전 조문이므로 현행 1910.26을 우선 |
| 1981-08-05 STD 01-11-007, 미국 https://www.osha.gov/enforcement/directives/std-01-11-007 | OSHA 집행 지침. 기계식 고정의 동등한 보호, 제조사 설치·유지·사용 조건, 손상 장치 즉시 사용중지 조건에 따른 해당 고임 요건 de minimis 취급. 모든 기계식 장치의 자동 적합 판정이 아님 | 실제 구속 확인 없으면 loading enable 금지. 손상 상태를 NORMAL로 치환하지 않음. 관할/장비별 규칙 설정 |
| 29 CFR 1910.26, 미국 https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; 1910.178 https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.178 | 해당 관할 법규. 건넘판 하중과 위치 안전, 사람이 사용하는 판에 관련된 차량 이동 방지 등 | plate = deployed인 상태에서 해제·출차 요청 거부; 판 수납 완료와 정격 확인 별도 |
| 2011-03-07 OSHA 해석, 미국 https://www.osha.gov/laws-regs/standardinterpretations/2011-03-07 | CMV의 고임 집행과 FMCSA 선점 범위 구분; 해석서 자체가 새 법적 의무를 만들지 않음 | 보드별 법 프로필; 특정 OSHA 고임 요건 적용 제외가 도크 보호 해제를 뜻하지 않도록 함 |
| HSE, 영국 https://www.hse.gov.uk/workplacetransport/sitebased.htm | 감독기관 운영 지침. driveaway/creep 예방 및 사이트 제어 | 차량 자체의 출발 요청과 물리 이동 분리, 고장·밀림 이벤트 독립 |
| 독일 BetrSichV Anlage 1 https://www.gesetze-im-internet.de/betrsichv_2015/anhang_1.html ; EU Directive 89/654/EEC https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31989L0654 | 각기 독일 국내 법령 및 EU 최소요건. 기존 보고서에서 확인한 관할 비교 참조 | Leipzig/Regensburg 보드에 미국 규정 직접 강제하지 말 것; 공통 안전 목표와 현지 적합 판정 분리 |

모든 도크에 특정 녹색등 패턴이나 디지털 ACK를 법적으로 의무화한다는 근거: not found. 이하의 ACK/세대 토큰·물리 commit gate는 프로젝트 설계 제안이다. 보드별 현장 SOP, 해당 장치의 안전 등급, 법적 적합 판정 및 실측 센서 고장률: not found.

## 2. 실물 장비 문서 및 재사용 가능한 제어 예제

### 2.1 제조사 공개 문서(코드가 아닌 참조)

Rite-Hite, AL-900 Dock Leveler Owner's Manual, AMEN00044, 2017-01-27, 적용 시리얼 범위가 표지에 표시되어 있다. 취득: https://www.ritehite.com/en/am/resource-center/manuals/083d7b3dc6f8440b850b1387d89b6395/al900-owners-manual . 목차의 Operating Procedures, Electrical Wiring Charts, Electrical Schematics를 확인했다. 특히 p.20의 옵션 도식 텍스트는 구속 연동 입력과 장비 조건 설정을 구분하고, 구속 신호 접점이 구속 상태뿐 아니라 해당 override 모드에서 닫힐 수 있음을 기술한다. 공개 브로셔의 인터록 옵션도 판 수납 전 구속 해제 제한 및 구속 안전 상태 전 레벨러/도어 사용 제한을 별도 기능으로 소개한다. 취득: https://www.ritehite.com/en/am/resource-center/literature/79d24feebb8843fc8bd1e0c07b2ccbe0/loading-dock-management-full-line-brochure-new .

- 공개 PDF 두 자료의 명시적인 오픈소스/CC 라이선스 not found. 제조사 도식과 설명을 복제하지 않고 요구·입력의 의미만 자체 모델로 옮긴다.
- PDF 전체 크기, 해당 기능이 설치된 현장 수, 장치 진단 커버리지, 안전 PLC 프로젝트 원본 not found. 위 매뉴얼 p.20의 텍스트 열람은 성공했지만 페이지 스크린샷 호출은 캐시 미스. 도면 이미지의 배선 핀 수준 검증은 하지 않았다.
- 핵심 시험: 표시 또는 인터록 출력 = 안전 확인이라고 일괄 정의하지 말고 그 신호의 의미와 정상/예외 모드를 구분할 것. 본 모형의 fault/repair는 예외 승인 자체를 별도 우회 경로로 인정하지 않는다. 실제 현장의 수동 예외 절차, 동등한 물리 구속 증명, 권한은 별도 검증을 요구한다. 장비 동작 변경·배선 변경을 권고하는 보고서가 아니다.

### 2.2 재사용 우선순위: 소스 코드와 실행 환경

| ID | 자료, 발행자/저자 및 연도 | 취득·라이선스·규모 | 용도 / 알려진 결함·검증 불가 |
|---|---|---|---|
| T01 TLA+ Examples, TLA+ 커뮤니티 | https://github.com/tlaplus/Examples ; clone 후 specifications 및 각 manifest.json, .cfg를 확인. MIT 기본, 개별 예제 별도 라이선스 가능. 전체 고정 인스턴스 수 not found | Two-Phase Handshaking (Leslie Lamport, Stephan Merz), Barrier Synchronization (Jarod Differdange), EWD998 비동기 메시지 (Stephan Merz, Markus Kuppe), asyncio-lock 결함 사례 (Alexander Niederbühl). 연도는 개별 manifest 확인 전 not found. README는 CI 밖 예제의 오류/링크 유효성을 보장하지 않는다고 명시. 도크 전용 아님 |
| T02 TLC/TLA+ tools | https://github.com/tlaplus/tlaplus ; https://github.com/tlaplus/tlaplus/releases ; tla2tools.jar 및 버전/해시 확보, MIT https://github.com/tlaplus/tlaplus/blob/master/LICENSE . 배포 크기 not found | 도달 가능성/불변식/시간논리 재검증 후보. 공개 릴리스 노트에 여러 worker liveness 검사에서 위반을 놓칠 수 있던 문제 및 LazyValue 상태 생성 과다/과소 수정 내역이 존재. 그러므로 버전 고정, 동일 상태공간을 독립 검증기와 교차 검사. 도크용 실제 설치 인증 아님 |
| T03 Stateright, Jonathan Nadal 및 기여자, 2018 저작권 | https://github.com/stateright/stateright ; MIT. Rust 소스·examples·bench.sh 제공; 전체 인스턴스 수 및 바이트 not found | 명시적인 유실/중복/순서 네트워크 가정 및 반례 탐색. 공개 README의 예: 3 resource manager 2PC 검사, 3 client Paxos 검사. liveness 기능은 experimental/incomplete로 명기. 실제 PLC/TS 시뮬레이터와 별도 구현이 필요 |
| T04 PLCverif, CERN; Enrique Blanco Viñuela, Dániel Darvas, Vince Molnár | 2019 ICALEPCS, 2020 출판 기록, DOI https://doi.org/10.18429/JACoW-ICALEPCS2019-MOBPP01 ; https://cds.cern.ch/record/2777799?ln=en ; 개발자 자료 https://plcverif-oss.gitlab.io/plcverif-docs/development/GitLab.html ; 소스 입구 https://gitlab.cern.ch/plcverif/ ; 라이선스 EPL 2.0 문서 https://plcverif-oss.gitlab.io/plcverif-docs/project/License.html . 논문 CC BY 3.0; 소스와 논문 권리 별도. 전체 배포 크기 not found | SCL/STL 요구 검증, ABS/시간/TIA 계열 예제, 독립 backend. NuSMV는 LGPL 2.1, nuXmv는 비상업/학술 등 제한 때문에 재배포/상용 사용 주의 https://plcverif-oss.gitlab.io/plcverif-docs/library/backends/Nusmv.html . 지원 안 되는 저수준 DB 기능 예제가 있으며 시간 모형은 추상화. PLCverif 도크 인증 패키지 not found |
| T05 fast-check, Nicolas Dubien, 2017 저작권 | https://github.com/dubzzz/fast-check ; MIT https://github.com/dubzzz/fast-check/blob/main/LICENSE ; npm install --save-dev fast-check ; 모델 기반 실행기 문서 https://fast-check.dev/docs/advanced/model-based-testing/ . 릴리스 크기/전체 예제 수 not found | 기존 TS 코드에 난수 기반 command/replay, 비동기 scheduledModelRun. 실제 SUT와 참조 모델 비교. 문서 자체가 모델과 제품을 복제하면 같은 오류를 공유할 수 있다고 경고. 표본 시험이지 전수 증명이 아님 |

T01 실제 예제 위치: https://github.com/tlaplus/Examples/blob/master/specifications/TwoPhase ; https://github.com/tlaplus/Examples/tree/master/specifications/barriers ; https://github.com/tlaplus/Examples/blob/master/specifications/ewd998 . 예제 목록과 barriers 디렉터리는 열람, TwoPhase/ewd998 직접 열기 캐시 미스. 개별 파일의 구체 전이, 인스턴스 수 및 라이선스 전문은 not found; 코드 실행하지 않았다.

T03 문서 재현 명령(외부 도구 자체는 이번에 실행하지 않음):

~~~sh
git clone https://github.com/stateright/stateright.git
cd stateright
# 재현 시 실제 선택한 SHA로 고정
cargo run --release --example 2pc check 3
cargo run --release --example paxos check 3
~~~

T04의 공식 시간 예제는 PLC 사이클 사이 비결정 지연, 시간 변수의 오버플로, assertion에 도달하지 않으면 통과하는 공허성을 구체적으로 보여준다. 해당 예제의 0~255ms 지연은 PLCverif 모델의 가정이지 도크 설비 측정값이 아니다. 카운터를 증가시키지 않아 assertion에 이르지 못하는 오류도 자료에서 경고한다. 출처 https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/Demo.html . 프로젝트는 이 사례의 시간 수치를 그대로 가져오지 말고 안전 이벤트 순서 검사와 정상 완료 witness를 함께 사용한다.

T05 적용 시 제품 커맨드의 잘못된 시도도 실행한다. check()에서 모든 금지 사건을 사전에 걸러 버리면 실제 SUT의 거부 가드를 시험하지 못한다. 의도적으로 금지 요청을 전달하고 SUT가 rejected를 반환하는지 검사하는 것이 자체 제안이다. 모델 기반 검사의 기본 구조는 https://fast-check.dev/docs/advanced/model-based-testing/ .

## 3. 공개 검증 대회와 벤치마크 — 검증기 자체의 검증

### 3.1 MCC 2024 (Model Checking Contest)

대회 공식 자료: https://mcc.lip6.fr/2024/models.php ; https://mcc.lip6.fr/2024/results.php . 2024-06-25 제네바, 14번째 대회. 모델은 PNML(Petri net) 및 컬러 모델, 공개 평가 식·참여 도구 실행 로그와 결과를 제공한다. 공개 원자료 규모(대회 발표 기준): 1,802 model/instance와 13 examinations, 도구당 23,426 실행 조건, 전체 281,112 runs, 5.3GB 압축/84GB 해제, GlobalSummary.csv 59MB 해제 및 raw-result-analysis.csv 70MB 해제. 이는 도크 사고·도크 이벤트 건수가 아니다. 공식 결과 페이지에서 모델/식 아카이브, 도구 디스크 이미지 및 전체 로그를 각각 내려받을 수 있다. 이번에는 실제 대용량 자료를 내려받거나 실행하지 않았다. 결과 문서의 공개 조건은 CC-BY-NC-SA(버전 표기 not found). 개별 모델/도구의 권리는 각각 확인해야 하고 상용 게임에 일괄 번들링하지 않는다.

| 후보 예제 | 공식 크기/설명 | 우리 용도 |
|---|---|---|
| FMS, 제안자 Lom Messan Hillah, 2011 | 22 places, 20 transitions, 50 arcs; SMART benchmark 기반. https://mcc.lip6.fr/2024/models.php ; https://mcc.lip6.fr/2024/pdf/FMS-form.pdf | 제조 작업 자원 교착 및 상호배제 검증기의 smoke test |
| Kanban, 제안자 Lom Messan Hillah, 2011 | 16 places, 16 transitions, 40 arcs. https://mcc.lip6.fr/2024/models.php | 버퍼/작업 토큰 보존과 대기 모델 |
| Peterson, 제안자 Emmanuel Paviot-Adet, 2011 | 컬러 및 P/T 등가 모델, 표기 11 places, 14 transitions, 42 arcs. https://mcc.lip6.fr/2024/models.php | 상호배제 경쟁의 검사기를 비교 |
| MCC 전체 평가 | reachability, deadlock, LTL/CTL 등 13 examination. https://mcc.lip6.fr/2024/results.php | 확장 도크 모델을 다른 검사기에 옮길 때 평가 도구의 기능·성능 확인 |

중요한 알려진 결함: 2024 공식 결과 페이지는 BlocksWorld 컬러 인스턴스 문제를 발견하여 해당 인스턴스를 결과에서 제외했다고 공지한다. expected 결과의 일부는 신뢰도 가중 도구 다수결로 계산된다. 즉 대회 정답은 항상 독립 증명으로 보증된 절대적 진실이 아니다. 또한 자원 제약으로 계산 불능일 수 있고 아주 큰 상태 수의 표시 한계가 언급된다. 출처 https://mcc.lip6.fr/2024/results.php . 우리 판도 정답 파일 버전과 정정 이력, unknown/time-out을 별도 값으로 남길 것.

### 3.2 BEEM

Radek Pelánek, 2007, Model Checking Software(SPIN workshop), “BEEM: Benchmarks for Explicit Model Checkers”. 기관 레코드 https://www.muni.cz/en/research/publications/727675 ; 논문 https://www.fi.muni.cz/~xpelanek/publications/benchmarks-conf.pdf . 당시 50개 초과 파라미터화 모델 및 300개 구체 인스턴스, safety/liveness 속성 포함. 현 보존 입구 https://paradise.fi.muni.cz/beem/ 는 전체 모델·설명을 단일 tar.gz로 다운로드할 수 있다고 명시한다. 파일 크기/현재 압축 내 실제 행수·개별 라이선스 not found. 공개 다운로드가 재배포 허용과 같지 않다.

알려진 호환 결함: 원 데이터베이스가 중단되었고 DIVINE 4는 DVE를 지원하지 않으므로 DVE에 대해서는 3.3.3 사용을 안내한다(보존 입구 위 URL). 이 때문에 새 엔진용 주 검증 세트보다 보존된 비교용으로 채택한다. 실제 dock/vehicle restraint 인스턴스 not found. 논문 초록 및 PDF 첫 페이지 화면 확인 성공.

### 3.3 정답과 실행 패키지의 분리

[제안] 각 벤치마크에 instance_sha256, property_sha256, expected_status(PASS/FAIL/UNKNOWN), expected_counterexample(optional), tool_commit, execution_command, language_version, flags, wall_seconds, peak_memory_bytes, raw_output을 저장. 자체 도크 모델의 정확한 상태 수는 작은 그래프에서 독립 BFS 결과로 비교한다. MCC 도구 다수결을 참값으로 무조건 승격하지 않는다. 근거: https://mcc.lip6.fr/2024/results.php ; https://github.com/tlaplus/tlaplus/releases ; https://paradise.fi.muni.cz/beem/ .

## 4. 매 정류장 적재·시간 제약의 공개 검증 자산 (보조 계층)

질문에 주어진 load/vehicle/stop 분리를 시험하기 위한 보조 자산이다. 이 자료로 도크 안전 PLC를 검증했다고 주장해서는 안 된다.

| ID / 원자료 | 규모와 취득 방법 | 라이선스·결함·적용 한계 |
|---|---|---|
| L01 Corinna Krebs, Jan Fabian Ehmke, Henriette Koch, 2020, Magdeburg University 데이터셋 | 20/60/100 고객, 200/400 품목, 3/10/100 유형, 3L-VRPTW. Overview.zip 1.51MB. https://doi.org/10.24352/UB.OVGU-2020-139 ; https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0 | 상세 메타데이터 https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full ; 본 조사에서 라이선스 값 명시 확인 못함: not found(다운로드 후 확인). 차량 용량, 시간창, 축하중, 취약·지지 강도 시험용. 도크 인원·신호 없음 |
| L02 Krebs & Ehmke, 2021, Magdeburg University | Semi-Truck_Trailer_2021.zip 241.33KB, Gendreau_et_al_2006.zip 65.26KB; 30/60/90/120 고객, 200/400 품목, 10/100 유형. https://doi.org/10.24352/UB.OVGU-2021-023 ; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474 | CC BY 4.0 명시 https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full . 이전 Gendreau 인스턴스는 축하중 계산에 필요한 정보가 없었음을 저자가 명기. 보강 데이터와 별도 세미트레일러 데이터로 해결. 실제 차량 자료를 활용한 입력과 사고 로그는 구분. 파일 직접 실행 미실시 |
| L03 Krebs, SolutionValidator | https://github.com/CorinnaKrebs/SolutionValidator ; C++/Java 두 구현, Input 폴더 예제 및 checkRoutingConstraints/checkLoadingConstraints. 전체 입력 수·버전별 결함 이력 not found | GPL-3.0, 저장소 LICENSE 확인. 소스 결합·재배포 전 라이선스 검토; 독립 실행 검증기 후보. README의 constraint set에 포함된 제약만 검사. 도크 인터록/실시간 적재 안전까지 검증하는 코드 아님 |
| L04 Li & Lim, 2001, 13th IEEE International Conference on Tools with Artificial Intelligence, PDPTW | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; 100/200/400/600/800/1000 nominal tasks의 ZIP, 각 56/60/60/60/60/58 인스턴스(합계 354는 자체 산술). paired pickup/delivery, 시간창 및 알려진 결과 | 공개 접근; 명시 라이선스 not found. 1000-task의 두 인스턴스 누락, 명목 task 수와 실제 수 불일치, 정밀도 및 목적함수 차이, 일부 best known 결과 논문 부재 및 수정 사례를 공식 페이지가 경고. https://www.sintef.no/projectweb/top/pdptw/100-customers/ . 적재 공간/축하중/안전 허가 없음 |
| L05 Leloup, Paquay, Pironet, 2026, Mendeley Data V1 | 3L-SPVRP-TW 코드/인스턴스/결과/경로·적재·스케줄 해. https://doi.org/10.17632/pt8dydr77x.1 ; https://data.mendeley.com/datasets/pt8dydr77x/1 . 파일 수와 크기 not found. 관련 2025 논문: Emeline Leloup, Célia Paquay, Thierry Pironet, José Fernando Oliveira, EJOR 323(1), 45–61, https://doi.org/10.1016/j.ejor.2024.12.005 ; 공개 저자본 목록 https://orbi.uliege.be/handle/2268/325668 | 검색 본문상 CC BY 4.0. 데이터 페이지 직접 열기 캐시 미스, 원파일 내부 라이선스/코드 실행 미확인. pickup 중심 모델이므로 혼합 인도·수거·도크 안전 모두 검증할 수는 없음. 접근가능성/안정성 제약 변형의 솔루션 비교 후보 |
| L06 Cavagnini, Schneider, Theiß, 2023, Mendeley Data V1 | ASTTRPSD DPDHL instances, 356MB ZIP, https://doi.org/10.17632/sskwdxcgwt.1 ; https://data.mendeley.com/datasets/sskwdxcgwt/1 . V2 존재가 표시되나 V2 크기/라이선스 not found | V1 CC BY-NC 3.0, 검색 본문 확인, 직접 열기 캐시 미스. 트럭/트레일러 분리 경로 검증 후보, 산업 도크 안전 증거 아님. 상업 이용에 부적합할 수 있어 채택 보류 |

L02 관련 논문: Corinna Krebs, Jan Fabian Ehmke (2021), “Axle Weights in combined Vehicle Routing and Container Loading Problems”, EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 . 저자 초록은 매 품목 배치 후 축하중 확인을 요구한다. 출판사 직접 열람은 403, 공개 초록 및 기관 데이터 저장소는 확인. 그러므로 공식 전체 식의 계수·범위는 원문을 더 확인하기 전 not found. 이 보고서는 다음의 자체 검증식만 사용한다.

방문 s의 물품 집합 B_s, 수거 집합 U_s, 인도 집합 V_s, 질량 m_i [kg]:

$$
B_s=(B_{s-1}\setminus V_s)\cup U_s,\qquad
M_s=\sum_{i\in B_s}m_i,\qquad
M_s\le M_{\max}.
$$

같은 화물 ID 중복이나 미탑재 화물 인도는 허용하지 않는다. 단순 2개 지지점의 정적 하중 예제(제안; 실제 트랙터-세미트레일러 다중 축에는 별도 모델):

$$
R_B=\frac{g(m_0 x_0+\sum_i m_i x_i)}{L},\qquad
R_A=g(m_0+\sum_i m_i)-R_B .
$$

L [m]은 두 지지점 거리, x_i [m]는 A 기준 위치, m_0 [kg] 및 x_0는 자체 질량과 그 중심, g [m/s²] 중력가속도, R_A,R_B [N]는 수직 반력. 단순 가정의 지지 반력은 0 이상이어야 하고 각각 설정된 상한 [N] 이하인지 검사한다. 반력 상한은 차량·관할별 입력값이지 이 논문의 실측값이 아니다. 트랙터와 트레일러에 대해서는 fifth-wheel 전달 반력과 개별 축을 분리하고, 트레일러의 결합 상태가 달라지면 지지점이 달라지므로 다시 계산. 물품 추가/제거 후 즉시 검사하고 출차 직전 다시 검사한다. 실제 도크판과 지게차 동적 하중, 제동·전도 안전은 단순 정적 식으로 대체하지 않는다. 외부 근거의 범위: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.24352/UB.OVGU-2021-023 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 .

시간창에 대해서는 프로젝트가 별도 실시간 이동 시간을 사용할 경우 다음의 자체 검사식을 적용한다.

$$
a_{s+1}\ge d_s+\tau_{s,s+1},\quad b_s=\max(a_s,e_s),\quad
b_s\le l_s,\quad d_s\ge b_s+h_s,\quad b_{pickup(i)}\le b_{delivery(i)}.
$$

a: 도착, b: 서비스 시작, d: 출차, e/l: 시간창 시작/종료, h: 작업 소요, τ: 이동 소요; 모두 같은 단위 [s] 또는 [tick]로 변환. 실제 서비스 완료/출발 시간창을 쓰는 인스턴스는 그 정의에 맞춰 판정한다. 수거와 인도가 서로 다른 정류장에 있으면 같은 화물 ID의 선후 관계를 검증한다. Li & Lim의 벤치마크는 이동시간=유클리드 거리 및 이중 정밀도 조건을 사용하므로 우리 판의 실제 주행시간·30초 틱과 직접 비교하면 안 된다. 출처 https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ .

입력 계약: 각 정류장에서 물류 오라클(적재/시간·화물 보존)과 도크 오라클(사람·설비·통신 안전)을 별도 호출한다. 화물 검사 OK가 도크 출차 권한을 덮어쓰면 안 된다. 검증기가 실패/UNKNOWN이면 cargoVerified를 false/unknown으로 두며 허가를 발행하지 않는 것이 제안이다.

## 5. 재현 가능한 도크 시험 명세(확장판)

다음은 기존 일반 보고서의 반복이 아니라 추가 시험용 축약이다. 현실의 규정·사고·장비 자료가 설계 동기를 주지만 식과 수치는 독립 연구 결과가 아닌 본 보고서의 자체 제안이다. 근거: https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1320248.015 ; https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://stacks.cdc.gov/view/cdc/165120 ; https://github.com/tlaplus/Examples ; https://github.com/stateright/stateright .

### 5.1 상태 및 행위자 정보 경계

| 기호 / 코드 | 상태 의미(무차원 정수/불리언) | 관측 권한 |
|---|---|---|
| v | 방문 번호 1 또는 2 | 도크/운전자/배차 모두 현재 자기 방문 식별; 오래된 ACK는 v/토큰 불일치로 취급 |
| r | 0 해제 완료, 1 체결 명령 후 대기, 2 체결 확인, 3 해제 명령 후 대기 | 도크 제어기는 피드백 확인, 물리 엔진은 실제 상태 |
| p | 0 판 수납 완료, 1 전개 대기, 2 전개 확인, 3 수납 대기 | 도크 제어기와 현장 |
| occ=o | 비트 집합 0~3 (최대 두 작업자/지게차, 동일 actor 중복 ENTER는 멱등) | 하역 책임자/도크 관측, 물리 엔진 참값 |
| closed=c | 1이면 작업 폐쇄 및 새로운 진입 차단 | 하역 책임자 확인 |
| cargo=g | 1이면 현재 방문 화물 검증 완료 | 별도 물류 오라클; 시험에선 불리언으로 추상화 |
| ok=h | 1 정상, 0 감지된 장애 | 도크 제어기, 운전자는 신호/허가만 관측 |
| req=q | 배차 출차 요청 | 배차원 |
| msg=b | 0 없음, 1 발행, 2 운전자 수신 | 도크/운전자 각각의 송수신 상태 |
| ack=a | 0 없음, 1 현재 ACK 전송 중, 2 현재 ACK 제어기 수신, 3 과거 ACK 잘못 승인(결함 변형 전용) | ACK가 전송됨과 도착함을 분리 |
| old=z | 폐기 세대/이전 방문의 ACK 재생 가능성 | 시험 환경; 정상 제어기는 이를 현재 ACK로 인정하지 않음 |
| coupled=k | 1 트랙터 연결, 0 분리 | 차량 물리 엔진; 분리 시 적절한 지지와 고정이 있다고 축약 가정 |
| out=d | 현재 방문에서 실제 출차 완료 | 물리 엔진과 이벤트 원장 |

실제품에서는 visitId, epoch, permitNonce, dockId, trailerId, tractorId, role, sensorHealth, observedAt, feedbackSequence를 명시적으로 비교한다. 이 참조 모델은 그 전체 값 공간 대신 현재/과거를 축약하고 단일 방문의 도크·트레일러 ID를 고정한다. 권한: 배차원 REQUEST만, 하역 책임자는 점유 및 CLOSED/CARGO 확인, 도크는 명령·완료·허가 발행·ACK 수신, 운전자는 허가 수신·ACK 전송·ATTEMPT_MOVE만, 물리 commit은 원자적 오라클. 전지적인 물리 정보를 배차 정책에 그대로 노출하지 않는 것이 제안이다.

등화는 내부 loadingAllowed와 외부 clearance를 별도 계산하며 둘 다 false/unknown일 수 있다. 실제 안전등 채널의 고착·고장, 신호 제어기 독립 상태, 메시지 송신 시각, 제어 입력 고장 확률은 이 축약 그래프에서 독립적으로 열거하지 않았다. A01처럼 정지등을 무시하는 실제 물리 운동은 강제 사건으로 별도 기록해야 한다. 조기 출발의 위험을 장치가 항상 실제로 막는다고 해석하면 안 된다.

### 5.2 전이 가드

정상 모형의 주요 이벤트 가드 및 효과(아래 코드 전문이 정확한 실행 정의):

| 이벤트 | 가드 | 효과 |
|---|---|---|
| engage / engaged | 정상, 판 수납 완료, 구속 해제, 비점유 / 체결 대기 | 명령→피드백, 이전 승인 취소, 화물 재검사 |
| deploy / deployed | 정상, 체결 확인, 판 수납, 작업 열림, 비점유 / 전개 대기 | 판 전개 명령→확인 |
| enter1/enter2 | 정상, 체결·판 전개 확인, 작업 열림 | 해당 작업자 비트 OR |
| exit1/exit2 | 해당 actor를 제거 | 다른 actor의 비트 보존, 고장 중에도 이 추상화에서는 철수 가능 |
| close / cargo | 정상, 체결, 모두 철수, 판 정지 / 폐쇄 확인 | 폐쇄 및 재진입 차단 / 화물 검사 |
| stow / stowed | 정상, 체결, 판 전개, 폐쇄, 비점유 / 수납 대기 | 판 수납 명령→확인 |
| release / released | 정상, 체결, 판 수납 완료, 폐쇄, 화물 검증, 비점유, 결합 / 해제 대기 | 해제 명령→확인 |
| issue / deliver | 요청 및 안전 준비 확인 / 발행됨 및 정상 | 현재 방문 허가 발행→수신 |
| send_ack / recv_ack | 현재 허가 수신 및 정상 / 현재 ACK 전송 중 | 현재 ACK 생성→도크 수신 |
| timeout / fault / repair / reopen | 적용 상태에 따라 | 허가 및 ACK 폐기, 과거 ACK 구분; repair는 재검사 성공을 추상 가정 |
| stale_ack / drop_ack | 과거 ACK 또는 전송 중 ACK | 정상에서 과거 ACK 거부, 유실 ACK는 없음 |
| uncouple/couple | 정상, 체결, 판 수납, 비점유, 작업 열림 | 결합 상태 변경, 화물 승인/허가 폐기 |
| depart | 요청, 물리 준비 완료, 정상, 현재 허가 수신 및 현재 ACK 도크 수신 | 원자적으로 출차 완료 |
| next_visit | 1번 방문 출차 완료 | 2번 방문 상태를 새로 생성하고 과거 ACK 재생 가능성 유지 |

위 가드는 단순화한 게임 규칙으로 모든 dock leveler나 vehicle restraint 제조사의 실제 프로그램이 아니다. 실제 허가 타이머·통신 timeout 수치·정격·안전 PLC PLr/SIL: not found. 센서 고장 시 상태를 미확정으로 만들고 승인 취소, 현재 증거 재수집을 설계해야 한다.

### 5.3 시간 논리 및 독립 오라클

이벤트 발생 직전 상태 X와 직후 상태 X'의 검사로 정의한다. G는 모든 도달 시점, F는 언젠가, X는 다음 시점(여기서 상태 X와 문맥 구분), →는 함의. allExit는 occ=0, readyPhys는 실제 물리 상태에 대한 술어이다.

$$
readyPhys=(r=0)\land(p=0)\land(o=0)\land c\land g\land k.
$$

$$
G((\neg d\land d')\Rightarrow readyPhys),\qquad
G((\neg d\land d')\Rightarrow(h\land q\land b=2\land a=2)).
$$

$$
G((o>0)\Rightarrow(r=2\land p=2\land\neg c)),\qquad
G((p\ne0)\Rightarrow r=2).
$$

실제 통신에서 새 토큰 τ=(visitId, epoch, permitNonce, dockId, tractorId, trailerId)에 대해 ackMatches=(ack.token=τ)∧valid(τ)∧ackReceived를 검사한다. 동일한 시간에 두 요청이 있어도 마지막 실제 MOVE 커밋 직전 원자적으로 현재 버전과 상태를 검사한다. 모델의 stale mutation이 ack=3이어도 승인하는 오류를 재현한다.

위 속성은 제어된 출차 전이에 적용한다. 임의 외력·구속 파손·운전자의 물리 강제 이동을 포함한 전체 실제 시스템에서 무조건 G(safe)라고 주장할 수 없다. 그런 환경 사건은 incident에 도달할 수 있고, 승인된 출차와 별도 분류하며 가정 위반의 반례로 보관한다. 실제 고장 후 비상 보호 동작과 독립 진단 채널의 성능은 not found. 정상 완료의 존재(비공허성)와 모든 공정한 정상 스케줄에서 완료한다는 liveness는 다르다. 영구 ACK 유실/고장인 환경을 허용하면 진행은 보장하지 않는다. TLA+의 예제 및 PLCverif의 공허성 경고가 방법의 근거다. https://github.com/tlaplus/Examples ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/Demo.html .

## 6. 실제 실행한 재현 패키지 (의존성 없는 Python)

외부 벤치마크 파일은 다운로드 페이지 및 문서 확인에 그쳤다. 아래 코드는 이번 채팅의 별도 실행 환경에서 직접 실행했다. Python 3 표준 라이브러리만 필요. 외부 코드 복제 없이 작성했다. 이 Markdown의 코드 블록을 x030.py로 추출한 뒤 python x030.py 실행. 별도 라이선스 선언은 하지 않았으며 이 저장소의 권리 정책을 따른다. 전체 이벤트 집합 29개, 모든 도달 상태에서 모든 사건을 한 번씩 시험하여 고정점까지 BFS 탐색한다. 금지 사건은 self-loop(무변화)이다. actor 2명 및 visit 2개라는 유한 추상화 안에서 모든 유한 이벤트 접두사를 상태 동치에 따라 포괄한다. depth는 가장 짧은 도달 경로의 길이이지 탐색 제한이 아니다. 검사 횟수는 경로 수가 아니며 self-loop를 포함한다.

~~~python
from collections import deque, namedtuple
S=namedtuple('S','v r p occ closed cargo ok req msg ack old coupled out')
init=S(1,0,0,0,0,0,1,0,0,0,0,1,0)
E='engage engaged deploy deployed enter1 enter2 exit1 exit2 close cargo stow stowed release released request issue deliver send_ack recv_ack drop_ack stale_ack timeout fault repair reopen uncouple couple depart next_visit'.split()
def step(s,e,m='normal'):
    v,r,p,o,c,g,h,q,b,a,z,k,d=s
    put=s._replace
    def revoke(**kw):
        return put(msg=0,ack=0,old=int(z or a!=0),**kw)
    empty=o==0 or m=='blind'
    if d:
        if e=='next_visit' and v==1:
            return init._replace(v=2,old=1) # old ACK from prior successful visit may replay
        return s
    if e=='fault' and h: return revoke(ok=0)
    if e=='repair' and not h: return revoke(ok=1) # trusted reinspection assumption
    if e=='request': return put(req=1)
    if e=='timeout' and (b or a): return revoke()
    if e=='drop_ack' and a==1: return put(ack=0)
    if e=='stale_ack' and z and b==2 and m=='stale': return put(ack=3)
    if e=='engage' and h and r==0 and p==0 and not o:
        return revoke(r=1,closed=0,cargo=0)
    if e=='engaged' and r==1: return put(r=2)
    if e=='deploy' and h and r==2 and p==0 and not c and not o: return put(p=1)
    if e=='deployed' and p==1: return put(p=2)
    if e in ('enter1','enter2') and h and r==2 and p==2 and not c:
        return put(occ=o | (1 if e=='enter1' else 2))
    if e in ('exit1','exit2'): return put(occ=o & ~(1 if e=='exit1' else 2))
    if e=='close' and h and r==2 and p in (0,2) and empty: return put(closed=1)
    if e=='cargo' and h and c and r==2 and empty: return put(cargo=1)
    if e=='stow' and h and r==2 and p==2 and c and empty: return put(p=3)
    if e=='stowed' and p==3: return put(p=0)
    if e=='release' and h and r==2 and p==0 and c and g and empty and k: return put(r=3)
    if e=='released' and r==3: return put(r=0)
    if e=='reopen' and h and r==2 and p in (0,2): return revoke(closed=0,cargo=0)
    if e in ('uncouple','couple') and h and r==2 and p==0 and not o and not c:
        return revoke(coupled=int(e=='couple'),cargo=0)
    safe=h and (r==0 or (m=='cmd_as_done' and r==3)) and p==0 and empty and c and g and k
    if e=='issue' and q and safe and not b: return put(msg=1)
    if e=='deliver' and h and b==1: return put(msg=2)
    if e=='send_ack' and h and b==2 and not a: return put(ack=1)
    if e=='recv_ack' and h and b==2 and a==1: return put(ack=2)
    if e=='depart' and q and ((safe and b==2 and (a==2 or m=='noack' or (m=='stale' and a==3))) or m=='dispatch'):
        return put(out=1)
    return s

def check(m):
    seen={init:None}; depth={init:0}; queue=deque([init]); n=changed=bad=proc=mid=0; witness={}; success=set()
    def path(s):
        a=[]
        while seen[s] is not None:
            s,e=seen[s]; a.append(e)
        return a[::-1]
    while queue:
        s=queue.popleft()
        for e in E:
            t=step(s,e,m); n+=1
            if t==s: continue
            changed+=1
            if not s.out and t.out:
                if not (s.r==0 and s.p==0 and s.occ==0 and s.closed and s.cargo and s.coupled):
                    bad+=1; witness.setdefault('physical',path(s)+[e])
                if not (s.ok and s.req and s.msg==2 and s.ack==2):
                    proc+=1; witness.setdefault('procedure',path(s)+[e])
                success.add(s.v)
            if (t.occ and (t.r!=2 or t.p!=2 or t.closed)) or (t.p!=0 and t.r!=2):
                mid+=1; witness.setdefault('intermediate',path(s)+[e])
            if t not in seen:
                seen[t]=(s,e); depth[t]=depth[s]+1; queue.append(t)
    return len(seen),n,changed,bad,proc,mid,max(depth.values()),sorted(success),witness
for m in ('normal','noack','stale','blind','dispatch','cmd_as_done'): print(m,check(m))

def replay(seq,m='normal',s=init):
    for e in seq.split(): s=step(s,e,m)
    return s
base='engage engaged deploy deployed enter1 enter2 exit1 exit2 close cargo stow stowed release released request issue deliver'
ready=' send_ack recv_ack'
assert replay(base+' depart').out==0
assert replay(base+' send_ack drop_ack recv_ack depart').out==0
assert replay(base+ready+' fault depart').out==0
assert replay(base+ready+' timeout depart').out==0
assert replay(base+ready+' depart').out==1
s=replay(base+ready+' depart next_visit')
assert s.v==2 and s.cargo==0 and s.old==1
assert replay(base+' stale_ack depart',s=s).out==0
assert replay(base+' stale_ack depart',m='stale',s=s).out==1
assert replay(base+ready+' depart',s=s).out==1
assert replay('engage engaged deploy deployed enter1 enter2 exit1 close').closed==0
assert replay('engage engaged uncouple close cargo release').r==2
assert replay('engage engaged close cargo release request issue').msg==0
assert check('normal')[3:6]==(0,0,0)
assert all(any(check(m)[3:6]) for m in ('noack','stale','blind','dispatch','cmd_as_done'))
print('targeted assertions: PASS')
~~~

### 6.1 실제 결과

| 모형 | 도달 상태 S | 상태×이벤트 검사 N | 상태 변경 | 위험 물리 출차 | 절차 위반 출차 | 중간 불변식 위반 전이 | 최단거리 최대 | 출차 도달 방문 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| normal | 293 | 8,497 | 790 | 0 | 0 | 0 | 25 | 1,2 |
| noack | 299 | 8,671 | 800 | 0 | 6 | 0 | 23 | 1,2 |
| stale | 297 | 8,613 | 805 | 0 | 2 | 0 | 25 | 1,2 |
| blind | 818 | 23,722 | 2,777 | 9 | 0 | 1,577 | 31 | 1,2 |
| dispatch | 468 | 13,572 | 1,081 | 160 | 175 | 0 | 20 | 1,2 |
| cmd_as_done | 308 | 8,932 | 846 | 3 | 0 | 0 | 24 | 1,2 |

실제 마지막 출력: targeted assertions: PASS. 이 수치의 출처는 위 실행 코드(본 파일 자체 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt-data.md )이며 외부 실험값이 아니다. 물리 출차 위반과 절차 위반이 겹칠 수 있으므로 합산하지 않는다. 중간 불변식 위반은 위반 후 상태 변경 전이를 반복해 셀 수 있어 서로 다른 사고 수가 아니다. dispatch에서 중간 불변식 0인 것은 물리 위험 출차와 별도 정의를 사용했기 때문이다. normal은 방문 1과 2 모두 완료 witness가 존재해 무조건 출차 차단만 하는 공허한 합격은 아니다.

### 6.2 최단 반례와 별도 회귀 테스트

| 결함 | 최초 BFS 반례 | 기대 판정 |
|---|---|---|
| noack | engage, engaged, close, cargo, release, released, request, issue, deliver, depart | 물리 준비가 되어도 현재 ACK 부재, 절차 FAIL |
| stale | engage, engaged, close, cargo, release, released, request, issue, deliver, send_ack, timeout, issue, deliver, stale_ack, depart | 폐기 세대 ACK를 현재 값으로 사용, FAIL |
| blind | engage, engaged, deploy, deployed, enter1, close | 점유 중 폐쇄, 중간 FAIL |
| blind 위험 출차 | engage, engaged, deploy, deployed, enter1, close, cargo, stow, stowed, release, released, request, issue, deliver, send_ack, recv_ack, depart | 허위 empty로 위험 출차 FAIL |
| dispatch | request, depart | 배차 요청만으로 물리·절차 FAIL |
| cmd_as_done | engage, engaged, close, cargo, release, request, issue, deliver, send_ack, recv_ack, depart | release 명령과 released 완료 혼동, FAIL |

별도 targeted assertions에서 정상 실제 두 작업자 하역 후 출차 성공, ACK 없음/유실, ACK 도착 이후 fault 또는 timeout, 이전 방문 ACK 재생, 두 명 중 한 명만 철수, 트랙터 분리, 해제 피드백 미도착을 검사했다. 정상은 금지된 출차를 모두 거부한다. 이전 방문 ACK의 재생은 현재 ACK가 없는 조건에서 stale 변형만 출차한다. 모두 위 Python을 실제 실행하여 확인했다.

### 6.3 커버리지의 수학적 정의

자체 오라클 정의:

$$
R_0=\{s_0\},\quad R_{j+1}=R_j\cup\{T(s,e):s\in R_j,e\in E\},\quad R_*=R_j\;(R_{j+1}=R_j).
$$

$$
N=|R_*|\,|E|,\quad
B_p=\sum_{s\in R_*}\sum_{e\in E}\mathbf1[\neg out(s)\land out(T(s,e))\land\neg readyPhys(s)].
$$

N은 검사 호출 수 [건], B_p는 위반 전이 [건]이다. 위 모델은 |E|=29이고 정상 N=293×29=8497. B_a는 같은 합에서 readyPhys를 절차 술어로 교체. 변경된 전이의 비율은 |{(s,e):T(s,e)≠s}|/N. mutation score = 검출된 결함 모형 수 / 주입한 모형 수 = 5/5(자체 실행). 이 수치는 검증기 결함 검출 범위이지 실제 사고가 발생할 확률이 아니다.

실제품 회귀는 독립 물리 오라클을 정책 구현과 다른 모듈로 유지한다. fast-check 문서의 모델 복제 경고 https://fast-check.dev/docs/advanced/model-based-testing/ 및 MCC의 정정 사례 https://mcc.lip6.fr/2024/results.php 참고. 그래프 탐색은 경로 길이에 제한을 두지 않았으나 유한 상태/이벤트 정의로 제한된다. 지연에 따른 별도 시계 값, 서로 다른 종류의 메시지 큐·복수 outstanding 허가, actor crash, 센서 stuck-safe와 독립 안전 채널 전체, 강제 이동, 실제 ID 문자열/nonce wraparound, 다중 도크 및 전체 물류 지도는 별도 모델 필요. 감지된 fault 동안 진행 중 액추에이터 피드백과 작업자 철수는 가능하다고 추상화했으며 repair 후 상태 재검사가 참값을 보증한다고 가정했다. old는 오래된 ACK 존재 가능성만, 모든 메시지 재정렬을 구체적으로 저장하지 않는다. 두 번째 방문은 동일 모형의 새 세션이며 트랙터 ID의 전체 교체를 직접 검증하지 않았다. 분리 트레일러는 적절한 보조 지지 가정, 트랙터 단독 출차 및 외부 차량의 강제 재결합 미모델링. 세션/유효 기간의 실제 초 단위와 센서별 false positive/negative 자료: not found. 현재 게임의 TS 엔진, TLC, Stateright, PLCverif, fast-check에 이 코드를 포팅하여 동일 결과를 확인한 것은 아니다.

## 7. 지연과 비용 — 공개 연구와 내부 계측의 분리

### 7.1 재사용 가능한 dwell 자료의 한계

DOT OIG 2018 공개 보고서(ST2018019, 2018-01-31, Appendix E)에는 상용 데이터 공급자의 truck stop panel에 운송사/운전자/동력 차량/stop ID와 도착·출발 시간, 초 단위 dwell, 운송 유형 등이 있다고 설명한다. 연구에서 30분 미만/10시간 초과의 dwell을 제외하는 분석 조건으로 2,984,340건을 1,052,727건으로 줄였다. 이는 수집 설비의 작동 범위나 법적 안전 시간 기준이 아니다. 원자료를 받아 해당 분포를 독립 재현할 수 있는 URL·라이선스: not found. 출처 https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf . 후속 FMCSA 프로젝트 설명도 정상 하역 시간과 지연 구분의 어려움을 명기한다. https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations .

따라서 사고 발생 여부와 도크 체류시간을 직접 회귀해 interlock timer를 보정하지 않는다. 관측된 dwell과 사고율의 연구상 관련성을 개별 도크의 인과효과 또는 초 단위 안전 타이머의 정답으로 바꾸는 것은 부적절하다. OIG 문헌이 지적한 데이터 한계를 반영한다.

### 7.2 계측 필드 및 자체 비용식

방문 v에서 arrival, queueEnter, dockAssigned, restraintCommand/Confirmed, plateCommand/Confirmed, each enter/exit, closeLoading, cargoVerified, plateHome, releaseCommand/Confirmed, issueClear, driverReceive, sendAck, receiveAck, departAttempt, departCommit, timeout/fault/recovery를 각각 시간과 actor·visitId·trailerId·tractorId로 기록한다. 작업 소요, 안전 지연, 도크 자원 대기, 출발 예정 대기는 상호배타적인 시간 상태로 지정하거나 다중 원인과 겹친 구간을 명시한다. 다음은 자체 정의다.

$$
D_v^{obs}(H)=\max(0,\min(t_v^{out},H)-t_v^{arr}),
$$

H [s] 관측 종료, t_out 없으면 +∞, t_arr [s] 도착 시각. 종료되지 않은 방문은 right-censored로 기록. D는 [s]. 동일 방문의 safety blocked delay는 출차 요청 및 작업 완료 이후의 차단만 별도로 센다.

$$
W_v^{safe}(H)=\int_{t_v^{arr}}^{\min(t_v^{out},H)}
\mathbf1[req_v(t)\land workDone_v(t)\land \neg clear_v(t)]\,dt .
$$

clear는 현재 유효한 출차 조건(실제 물리 및 절차의 commit predicate). workDone은 화물 작업의 업무 완료 상태로 정의하고 사람 철수/구속/ACK와 섞지 않는다. 이 적분은 추가 인과 지연의 추정치가 아니라 안전 조건 차단 중 체류한 관측 구간의 길이이다. 동일 시간에 출발 지시가 없어도 발생하는 구속 준비 시간은 별도 phase time으로 남긴다. 30초/tick 프로젝트에서 부분 tick 길이로 적분하는 것은 설계 제안.

$$
C^{occ}(H)=\sum_{a\in\mathcal A}c_a\int_0^H I_a(t)\,dt/3600,\qquad
C^{det}_v=c^{det}_v\max(0,D_v^{bill}-F_v)/3600.
$$

a는 tractor, trailer, dock, loader 등 각 자원 ID, c_a [비용단위/시간], I_a=해당 비용 상태의 0/1, D_bill [s] 계약상 청구 가능 체류, F_v [s] 계약 무료시간, c_det [비용단위/시간] 계약 단가. 자원 소유비가 원래 tick별 장부에 포함돼 있으면 다시 더하지 않는다. 트랙터가 트레일러를 놓고 떠났으면 양쪽 자원 점유를 별도 계산한다. 표준 단가·무료시간·작업시간·ACK 재전송·센서 MTBF의 현장 보정값: not found. 규정의 안전 조건을 경제 비용과 교환할 수 없다.

프로젝트 내부 비교 제안:

$$
\Delta C_i=C_{new,i}-C_{base,i},\qquad
\overline{\Delta C}=\frac{1}{n}\sum_{i=1}^n\Delta C_i .
$$

i는 같은 시드의 비교 짝, n은 유효한 짝의 수, C는 동일 시간 지평과 장부 정의의 비용단위. 미완료 방문 및 미완료 작지에 대한 비용 처리도 별도 확인한다. 종료되지 않은 방문을 0으로 버리지 않는다. 안전 불변식/위반 통과 여부를 먼저 판정하고, 통과한 정책의 정지 비용·지각 비용·자원 비용·OTIF를 기존 계약으로 비교한다. 실제 판을 이번에 돌리지 않았으므로 변화량과 통계적 신뢰구간 not found. 비용 정의는 자체 제안이며 dwell 데이터 경계의 외부 근거는 OIG/FMSCA 위 URL.

## 8. 사고 빈도와 검증 지표를 혼동하지 않는 법

사고 서술 후보 집합 C 및 수동 확정 집합 K에 대해 코딩 양성률=|K|/|C|. 이는 검색 결과의 적중률이지 위험률이 아니다. 실제 출차 시도 위험률을 계산하려면:

$$
\widehat p_{\mathrm{unsafe}} =
\frac{N_{\mathrm{unsafe\ actual\ depart}}}{N_{\mathrm{actual\ depart}}},\qquad
\widehat p_{\mathrm{reject}} =
\frac{N_{\mathrm{blocked\ unsafe\ request}}}{N_{\mathrm{depart\ requests}}}.
$$

각 분모와 분자는 같은 관측 사업장·기간·방문 정의에서 사건 단위로 수집한다. 분모 0이면 undefined. 한 방문의 재시도와 고유 방문 수는 별도 집계. OSHA ITA의 근로시간으로 계산하는 사업장 사고율은 도크 출차 분모와 다른 지표이다. 실제 출차 분모는 확인한 공개 자료에 not found. 근거: https://www.osha.gov/sites/default/files/ITA_data_users_guide.pdf ; https://www.osha.gov/severe-injury-reports ; https://www.osha.gov/data . 위 식은 프로젝트 제안이다.

다음 세 층의 판정값을 각각 기록한다: formal safety (0 위반이어야 함), empirical hazard coverage (사례가 회귀 테스트로 표현됐는지), economic/operational (정시율·대기·비용). 교착으로 모든 출차를 막아 버린 모델은 safety가 공허하게 만족될 수 있으므로 정상 하역 후 출차 witness를 필수 검사로 둔다. 근거 https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/Demo.html .

## 9. 적용 순서와 재현성 계약

1. D01~D05 다운로드 주소와 권리·취득일·해시를 등록. 사고 원문 저장 대신 사고 ID와 자체 이벤트 픽스처를 기본 자산화. 상충 레코드는 그대로 남기고 누락은 unknown으로 처리한다.
2. 위 자체 참조 모형을 CI에 넣기 전 먼저 코드와 출력이 동일한지 재실행. 그 다음 현재 TS reducer의 모든 이벤트를 추출해 동일 제어 의미와 independent oracle을 비교. fault/timeout/re-entry 등 순열은 정해진 하나의 tick 정렬로 가리지 않는다.
3. TLA+ TLC 또는 Stateright로 별도의 모델을 만들어 BFS 결과를 교차 검증. BEEM/MCC 소규모 사례로 검증기 오류와 상태 수 비교를 먼저 확인. 실제 외부 도구 실행은 후속 작업.
4. fast-check로 엔진의 명령/실제 완료/허가/ACK 이벤트를 replay하고 난수 시드·경로를 보존한다. 특히 금지 이벤트가 실제 제품에 전달되어 거절되는지 시험한다. PLCverif는 실제 PLC 코드가 확보될 경우에만 안전 제어 구현 검증 후보.
5. L02/L03 등 라이선스 검토된 자료로 각 정류장·각 품목 변경 후 물류 오라클 추가. 도크 오라클과 AND로 출차 판정한다. L04는 시간창 및 짝만, L05는 분할 수거/적재 변형만 검사. 벤치마크에 없는 제약을 합격으로 판정하지 않는다.
6. 실제 계측으로 delay distributions, occupancy and fault channels를 추정하기 전에는 가정값을 민감도 변수로 남긴다. 신뢰할 수 있는 정상/고장 분포가 없는 상태에서 확률을 보편적인 사실로 승격하지 않는다.

위 적용 순서는 자체 추천이며 외부 근거는 최종 매핑 표를 참조.

### 9.1 미확인 및 한계(명시)

| 항목 | 상태 |
|---|---|
| 공개된 도크 전용 원시 이벤트 로그, 공개 시나리오 대회, 완전 PLC 제어 코드 및 실제 시설 인증 | not found |
| 사고당 센서 원시값·ACK 순서·실제 구속장치 상태·운전자 인지 이력 | not found |
| 조기 출발/밀림/외부 강제 이동의 전체 노출 분모, 특정 장치의 도입 전후 인과 사고율 | not found |
| 구속 및 판의 명령-완료 지연 실측 분포, ACK 손실/재전송율, 센서 무검출률, MTBF/MTTR | not found |
| 도크·트랙터·트레일러·운전자·화물 개별 비용률 및 Leipzig 등 해당 공장 자료 | not found |
| D01~D03 실제 데이터 파일 row count, SHA-256 및 실제 데이터 쿼리 실행 | 미실시 / not found |
| DOL 개발자 문서·OSHA 1559374/1414002·TwoPhase/ewd998·Mendeley L05/L06 직접 열기 | 일부 캐시 미스; 공식 검색 본문 또는 공개 목록만 확인, 원파일 미검증 |
| PDF 화면 | ITA guide 및 BEEM 첫 페이지, OIG 표지 화면 확인; OR-FACE, AL-900, MCC FMS 도식 스크린샷은 캐시 미스. 해당 자료는 열람된 텍스트/메타데이터 범위로 한정 |
| 외부 벤치마크·도구 실행, 기존 게임 엔진 실험 | 미실시 |
| 본 보고서의 확장 유한 모형 | 자체 실행 완료, 293 상태 정상 및 5 변형 검출; 복수 도크/물리 강제 이동 등 한계 §6.3 |

검색 범위는 영어 공식 기관·저자 저장소·원 논문·공식 도구 문서 중심이다. 공개 자료를 찾지 못했다고 존재하지 않는다고 단정하지 않는다. 특히 직접 열람 실패한 자료는 검색 본문과 별도 공식 레코드를 구분했다. 실제 장비 안전 적용·개조·법률 준수 판단은 현지 위험성 평가와 전문가 검토가 필요하다.

## 10. 이 시각이 우리 판에 바꾸는 것 → 출처

| 권고 | 채택 변화 | 출처 URL |
|---|---|---|
| 사고 회귀 픽스처를 ID 기반으로 만든다 | 신호 무시, 복수 작업자, 재접근 사건을 추가; unknown과 상충 기록을 보존 | https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1320248.015 ; https://www.osha.gov/ords/imis/establishment.inspection_detail?id=1414002.015 ; https://stacks.cdc.gov/view/cdc/165120 |
| 공식 원자료를 표준화한다 | DOL 사고 테이블, SIR, ITA를 별도 스냅샷·범위·권리로 관리; 사고율 분모를 만들지 않는다 | https://usdepartmentoflabor.github.io/Developer/health-and-safety/dol-osha-enforcement/ ; https://www.osha.gov/severe-injury-reports ; https://www.osha.gov/itadata ; https://www.dol.gov/general/aboutdol/copyright |
| 구속·판 명령/완료 및 안전 신호의 의미를 분리한다 | 정상·예외 모드·장치 고장 분리, 지게차/작업자 마지막 철수까지 출차 금지 | https://www.osha.gov/etools/powered-industrial-trucks/operating-forklift/load-handling ; https://www.osha.gov/enforcement/directives/std-01-11-007 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.26 ; https://www.ritehite.com/en/am/resource-center/manuals/083d7b3dc6f8440b850b1387d89b6395/al900-owners-manual |
| 방문별 ACK와 무효화의 독립 시험 | 두 방문·두 작업자·지연 응답·과거 ACK 재생; 위 코드 기준 정상 293 상태 0 위반, 결함 5/5 검출 | https://github.com/tlaplus/Examples ; https://github.com/stateright/stateright ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X030/webgpt-data.md |
| 검증기 자체의 회귀 검증 | MCC/BEEM의 공개 인스턴스·정정 이력, 독립 실행 및 버전 고정; 표본 검사와 전수 검사 분리 | https://mcc.lip6.fr/2024/models.php ; https://mcc.lip6.fr/2024/results.php ; https://paradise.fi.muni.cz/beem/ ; https://github.com/tlaplus/tlaplus/releases ; https://fast-check.dev/docs/advanced/model-based-testing/ |
| PLC 시간을 별도로 다룬다 | 작업 완료 witness와 공허성 검사, 실제 PLC 코드가 있을 때만 검증 | https://doi.org/10.18429/JACoW-ICALEPCS2019-MOBPP01 ; https://plcverif-oss.gitlab.io/plcverif-docs/userdocs/Demo.html |
| 적재·정류장별 타당성 검사를 독립 계층으로 둔다 | 세미트레일러 축하중, 물품별 상태 변화, 수거/배송 시간창을 도크 승인과 별도로 검사 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://github.com/CorinnaKrebs/SolutionValidator ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.17632/pt8dydr77x.1 |
| 도크 체류와 안전 차단 비용을 분리 계측한다 | 트랙터/트레일러/도크별 시간 원장, 종료 미완료 처리; 실측값 없으면 not found | https://www.oig.dot.gov/sites/default/files/library-items/40_FMCSA%20Driver%20Detention%20Final%20Report_R.pdf ; https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations |
