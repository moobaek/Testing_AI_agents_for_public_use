---
id: F02-webgpt-practice
question_id: F02
domain: factory-sim
source: webgpt-practice
title: 「해소」를 어떻게 재나 — 물리로 꺼져도 해소로 안 잡히는 문제
origin: AMS 정조준 시험(v941) — 물리로 꺼진 6건 중 5건이 '모든 시드에서 손해 없음' 조건에 걸림
---
# F02 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F02 — 고장 해결을 어떻게 정의하고 채점할 것인가
## 시각: 현장 실무 · 표준 · 벤더

- 조사 기준일: 2026-11-29
- 대상: TAKT 반도체 제조 시뮬레이터와 AMS 분석·추천 파이프라인
- 조사 범위: ISO, IEC, SEMI, VDI, EN, SAE, ASTM, API 등 표준·권고문서, 제조·정비 소프트웨어 벤더 문서, 산업 로드맵·사례, 실제 공개 벤치마크
- 선행 문서: [research-loop/results/F02/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F02/webgpt.md)를 먼저 읽었다. 그 문서에서 상세히 다룬 PHM Society 2013, AIOpsLab, FDA/ICH 비열등성, 일반적인 CVaR·정확검정·계층모형 논의는 반복하지 않고, 이번 문서는 표준·벤더·현장 운영의 증거와 그 한계를 보충한다.

## 0. 결론 요약

**현장 표준과 벤더 관행에서 확인되는 것은 단일한 “fault resolved” 점수가 아니라, 설비 상태·정비 작업·생산성과 품질·정비비·위험을 나누어 기록한 뒤 의사결정에서 결합하는 구조다.** SEMI E10/E79/E116/E35, ISO 14224, EN 15341, VDI 2885/2886/2889/2893는 서로 다른 데이터·성과 계층을 다룬다. 이들 중 어느 것도 “조치가 고장을 제거했고 모든 랜덤 시드에서 경제적 손실이 0 이하일 때만 해결”이라는 보편 규칙을 제시하지 않는다. 출처: SEMI E10 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization; SEMI E79 https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity; SEMI E116 https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking; SEMI E35 https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment; ISO 14224 https://www.iso.org/standard/64076.html; EN 15341 https://www.dinmedia.de/en/standard/din-en-15341/348447223.

핵심 권고는 다음과 같다.

1. **물리적 복구(physical resolution)**는 설비·공정이 정상 허용범위로 돌아오고, 사전에 정한 안정화·재발 관찰 구간을 통과했는지로 판정한다.
2. **조치 귀속성(action attribution)**은 같은 이벤트·같은 외생 난수 조건에서 현재 운영정책과 비교해 조치가 복구를 앞당겼거나 재발을 줄였는지로 판정한다. 자연종료는 조치 성공으로 세지 않는다.
3. **경제적 수용성(economic acceptability)**은 모든 시드의 무손실 여부가 아니라, 현행 정책 대비 짝지은 비용 차이와 사전 정의한 비열등성 마진으로 판정한다. 안전·법규·품질 한계는 별도 hard constraint로 유지한다.
4. **방치 위험(cost of inaction)**은 고장 발생 가능성뿐 아니라 결과의 심각도, 시간, 장기 효과를 포함해 추정한다. 즉시 비용이 발생하는 조치라도 기대손실과 꼬리위험을 충분히 줄이면 합리적일 수 있다.
5. **기존 승인 정비와 단기 자연종료**는 별도 상태로 분류한다. 이미 승인된 작업은 baseline에 포함하고, 이벤트가 조치 실행 전에 끝났다면 natural-end / no-action-opportunity로 기록한다.
6. **종합 성공률 하나만 보고하지 않는다.** 추천 정확도, 실행 가능성, 실제 실행, 물리적 복구, 경제적 비열등성, 위험조정 가치의 각 분모와 결과를 함께 공개한다.

이번 조사에서 **not found**인 것은 산업 공통의 action-resolution 수식, 모든 시드 무손실 규칙, 보편적인 경제 비열등성 마진, 제조 정비에 적용할 CVaR 신뢰수준, 자연종료 이벤트의 표준 판정 규칙, 그리고 실제 정비조치를 실행한 뒤 동일 난수의 무조치 대조군과 경제효과까지 비교하는 공개 반도체 업계 벤치마크다.

## 1. 표준·가이드라인: 무엇을 표준화하고 무엇은 표준화하지 않는가

### 1.1 관련 표준 지도

| 표준·가이드라인 | 공식 범위와 현장 용도 | TAKT에서 가져올 것 | 확인된 한계 |
|---|---|---|---|
| ISO 17359:2018 | 기계 상태감시 프로그램의 일반 지침 | 상태감시 계획, 데이터 수집, 프로그램 운영 | 조치 성공·경제성 점수는 정의하지 않음 |
| ISO 13379-1:2025 | 기계 시스템 상태감시 데이터의 해석·진단 지침 | 센서 정보에서 진단 결론으로 가는 데이터 해석 체계 | 진단 이후의 물리적 복구는 별도 |
| ISO 13381-1:2025 | 기계 시스템의 예후(prognostics) 일반 지침 | 열화·잔여수명·예후 정보와 요구 데이터 | 실제 정비 실행 효과의 채점은 별도 |
| ISO 14224:2016 | 석유·가스·석유화학 설비의 신뢰성·정비 데이터 수집·교환 | 설비, 고장 원인·결과, 정비 조치·자원·정비 결과·정지시간의 데이터 구조 | 직접 비용 데이터와 분석 적용 방법은 범위에서 제외 |
| ISO 55000:2024 / ISO 55001:2024 | 자산관리 원칙 및 자산관리 시스템 요구사항 | 가치·위험·비용·수명주기·의사결정 기준을 함께 고려 | 개별 fault의 resolution 수식이나 seed별 마진은 제공하지 않음 |
| IEC 60812:2018 | FMEA/FMECA 분석 절차 | 고장모드·영향·중요도·조치 우선순위 분석 | 보편적인 단일 RPN 임계값이나 실행 후 효과 점수는 제공하지 않음 |
| IEC 60300-3-10:2025 | 신뢰성 관리의 유지보수성·정비 프로그램 지침 | 정비성, 지원, 수명주기 고려 | fault별 action success benchmark는 아님 |
| IEC 60300-3-11:2009 | 신뢰성 중심 정비(RCM) 적용 지침 | 고장 결과에 맞는 정비정책 선택 | 모든 확률 시나리오 무손실 조건은 없음 |
| IEC 60300-3-14:2024 | 지원성·정비지원 관련 지침 | 정비 지원, 성능·비용·위험의 균형 | 시뮬레이션 조치의 점수식은 없음 |
| SEMI E10-0422 | 반도체 제조장비의 신뢰성·가용성·유지보수성 및 이용률 측정 | 설비 상태시간, UDT, MTBF/MTTR 계열 지표 | 비용·수율을 포함한 조치의 순가치 점수는 아님 |
| SEMI E79-0422 | 반도체 장비 생산성 측정 | OEE 및 장비 생산성 손실 분해 | 원인별 추천 조치의 인과효과 점수는 아님 |
| SEMI E116-0726 | 장비 성능 추적 및 상태 데이터 자동 수집 | 상태·상태 사유·시간의 자동 계측 | 계측만으로 위험이 줄거나 고장이 해결되는 것은 아님 |
| SEMI E35-1022 | 반도체 제조장비의 Cost of Ownership(COO) 계산 가이드 | 장비 소유·운영비, 생산량·수율 관련 비용 고려 | 특정 정비 조치의 반사실적 효과를 직접 검증하지 않음 |
| EN 15341:2019+A1:2022 | 정비 KPI의 정의·선정·비교 | 정비 효과성, 제조 효과성, 품질 효과성 및 경제·기술·조직 KPI | TAKT에 그대로 적용할 단일 resolution margin은 없음 |
| VDI 2885:2025 | 정비 계획을 위한 표준화 데이터 및 수명주기 비용 고려 | 정비 작업·자원·비용 데이터의 일관성 | fault resolution score는 없음 |
| VDI 2886:2025 | 정비 벤치마킹 | 비교 기준·환경 조건·개선 추적 | fault 원인별 인과효과의 공통 통계모형은 없음 |
| VDI 2889:2025 | 진단 프로세스와 방법 | 진단에서 조치 도출, 조치 후 지속성 확인의 프로세스 | 공통 경제성 판정식은 없음 |
| VDI 2893:2019 | 정비 KPI 선정·구성 | 정비 목표와 지표의 일관성 | 모든 시드 무손실 조건은 없음 |
| SAE JA1011_202411 | 신뢰성 중심 정비(RCM) 프로세스 평가 기준 | 고장 결과와 정비정책의 논리적 적합성 | 자동 추천기나 실제 action execution의 벤치마크 점수는 아님 |
| ASTM E2500-25 | 제약·바이오 제조 시스템·설비의 위험기반 검증 | 변경·설비의 검증을 위험에 비례해 수행하는 접근 | 반도체 장비 정비의 직접 표준은 아니며 action-resolution 점수도 아님 |
| API RP 580 / RP 581, 4판 | 압력용기·배관·탱크 등 고정 압력설비의 위험기반 검사(RBI) | 고장확률과 고장결과를 결합해 우선순위를 정하는 접근 | 반도체 웨이퍼 공정 장비에 그대로 적용할 범용 고장모형은 아님 |

공식 출처:
- ISO 17359:2018 — https://www.iso.org/standard/71194.html
- ISO 13379-1:2025 — https://www.iso.org/standard/81212.html
- ISO 13381-1:2025 — https://www.iso.org/standard/81213.html
- ISO 14224:2016 — https://www.iso.org/standard/64076.html
- ISO 55000:2024 — https://www.iso.org/standard/83053.html
- ISO 55001:2024 — https://www.iso.org/standard/83054.html
- IEC 60812:2018 — https://webstore.iec.ch/en/publication/26359
- IEC 60300-3-10:2025 — https://webstore.iec.ch/en/publication/69047
- IEC 60300-3-11:2009 — https://webstore.iec.ch/en/publication/1297
- IEC 60300-3-14:2024 — https://webstore.iec.ch/en/publication/69048
- SEMI E10 — https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization
- SEMI E79 — https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity
- SEMI E116 — https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
- SEMI E35 — https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment
- EN 15341:2019+A1:2022 — https://www.dinmedia.de/en/standard/din-en-15341/348447223
- VDI 2885 — https://www.vdi.de/richtlinien/details/vdi-2885-standardised-data-for-maintenance-planning
- VDI 2886 — https://www.vdi.de/richtlinien/details/vdi-2886-benchmarking-applied-to-maintenance
- VDI 2889 — https://www.vdi.de/richtlinien/details/vdi-2889-diagnosis-process-and-methods
- VDI 2893 — https://www.vdi.de/richtlinien/details/vdi-2893-selection-and-formation-of-indicators-for-maintenance
- SAE JA1011-2024 — https://webstore.ansi.org/standards/sae/saeja10112024
- ASTM E2500-25 — https://www.astm.org/e2500-25.html
- API 2025 Publications Catalog, RP 580/RP 581 — https://www.api.org/-/media/Files/Publications/2025-Catalog/2025_Pubs%20Catalog.pdf

### 1.2 ISO 14224가 주는 데이터 모델과 그 한계

ISO 14224:2016은 장비 데이터, 고장 데이터, 정비 데이터를 분리한다. 고장 데이터에는 failure cause와 failure consequence가, 정비 데이터에는 maintenance action, resources used, maintenance consequence, downtime이 포함된다. 이 표준은 설비의 신뢰성·가용성·정비·안전·환경 성과를 위한 공통 데이터 언어를 제공한다. 다만 직접 비용 데이터와 RM 데이터 분석·적용 방법은 적용 범위에서 제외한다고 명시한다. 따라서 TAKT는 ISO 14224식 사건·정비 데이터 구조를 참고하되, 경제 원장은 SEMI E35와 EN 15341 및 자체 비용 장부로 별도 구현해야 한다. 출처: ISO 14224:2016 공식 초록 및 범위 https://www.iso.org/standard/64076.html.

중요한 설계 결과는 “고장 이벤트가 해결되었다”는 하나의 필드만 저장하지 말라는 것이다. 적어도 다음을 분리해야 한다.

- Failure event: 발생 시각, 고장모드, 원인, 결과, 설비 경계
- Maintenance action: 조치 종류, 수행 시각, 투입 자원, 작업시간
- Maintenance consequence: 정지시간, 재가동 결과, 추가 작업, 재발
- Production consequence: 생산손실, 수율, 불량·재작업, 공정 지연
- Cost consequence: 노동·부품·에너지·폐기·비계획 정지·품질 비용

ISO 14224는 석유·가스·석유화학 설비를 위한 표준이므로 반도체 장비에 taxonomy를 그대로 복사하기보다는 사건·정비 데이터의 분리 원칙을 재사용하는 것이 적절하다. 출처: https://www.iso.org/standard/64076.html.

### 1.3 ISO 55001:2024의 predictive action과 자산관리 의사결정

ISO 55001:2024는 자산관리 의사결정에서 가치, 위험, 기회, 비용, 기간과 장기 효과를 고려하도록 한다. 2024판에는 predictive action 조항이 포함되어 있으며, 자산 상태와 성능·위험·비용을 연결해 최적 개입 시점을 판단하는 관점을 제공한다. 이 관점은 “조치 직후 비용이 증가했는가”만으로 조치를 거절하지 말고, 개입하지 않았을 때의 장기 위험과 비용을 함께 비교해야 한다는 TAKT의 설계 방향을 뒷받침한다. 출처: ISO 55001:2024 https://www.iso.org/standard/83054.html; ISO TC 251의 2024판 소개 https://committee.iso.org/home/tc251.

다만 ISO 55001은 경영시스템 요구사항이지, 개별 시뮬레이션 이벤트에 적용할 숫자 마진을 제공하는 통계 표준은 아니다. 경제적 비열등성 마진 0.5%와 같은 보편 수치는 **not found**다. 마진은 자산관리 목표, 허용 가능한 비용 변동, 생산·품질·안전의 hard constraint를 고려해 사업자가 사전에 결정해야 한다.

### 1.4 IEC 60812, IEC 60300, SAE RCM의 실무적 역할

IEC 60812:2018은 FMEA/FMECA를 수행하고 결과를 기록하는 절차를 다룬다. FMEA에서 severity, occurrence, detection을 이용한 RPN이 흔히 사용되지만, 조직마다 척도·등급·우선순위 기준이 달라질 수 있다. IEC 60812는 RPN뿐 아니라 criticality matrix 등 대안을 다룬다. 따라서 RPN이 높다는 사실은 조사·조치 우선순위의 근거이지, 특정 action이 실제로 고장을 제거했다는 사후 증거가 아니다. 출처: IEC 60812:2018 https://webstore.iec.ch/en/publication/26359.

IEC 60300-3-11의 RCM 접근과 SAE JA1011은 고장 결과를 고려해 정비정책을 선택하는 데 목적이 있다. 예방정비, 상태기반 정비, 고장탐지, run-to-failure 등 서로 다른 정책을 고장 결과와 실행 가능성에 따라 선택한다. 이 구조는 “모든 fault에 반드시 물리적 repair lever가 있어야 한다”는 전제를 부정한다. 어떤 고장은 모니터링·운전 제한·계획정비가 더 적절하고, 어떤 고장은 위험이 낮아 run-to-failure가 허용될 수 있다. 출처: IEC 60300-3-11 https://webstore.iec.ch/en/publication/1297; SAE JA1011-2024 https://webstore.ansi.org/standards/sae/saeja10112024.

SAE JA1011 전문은 유료다. 공개된 설명만으로 각 RCM 질문의 전체 규범 문구를 재현할 수는 없으므로 세부 판정문은 **not found in public text**로 남긴다.

## 2. 반도체 제조 현장에서 실제로 측정하는 것

### 2.1 SEMI E10: 설비 상태와 RAM

SEMI E10은 반도체 제조장비의 reliability, availability, maintainability 및 utilization을 공통 정의로 측정하기 위한 표준이다. 장비의 시간을 상호 배타적인 상태로 분류하고, 상태별 시간과 고장·정비 이벤트를 통해 MTBF, MCBF, MWBF, MTTR, 가용성 및 이용률 계열 지표를 산출한다. SEMI의 공개 자료는 E10이 여섯 개 장비 상태를 구분한다고 설명한다. 정확한 상태명과 세부 계산·분모는 현행 E10 전문을 기준으로 구현해야 하며, 공개 초록만으로 전체 조항을 대체할 수는 없다. 출처: SEMI E10-0422 https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization.

현장에서 널리 쓰는 기본 계산 구조는 다음과 같다. 단, 아래는 일반적인 KPI 표현이며, SEMI E10의 모든 하위 지표에 동일한 분모를 적용하라는 뜻은 아니다.

\[
MTBF=\frac{\text{관측된 가동시간}}{\text{고장 횟수}}
\]

\[
MTTR=\frac{\text{수리시간 합계}}{\text{수리 작업 횟수}}
\]

\[
A=\frac{\text{가동시간}}{\text{가동시간}+\text{비가동시간}}
\]

- MTBF는 고장 간 평균 가동시간을 나타낸다.
- MTTR은 수리 작업에 걸린 평균시간을 나타낸다.
- Availability는 가동·비가동 정의에 의존한다. 계획정지, 외부 원인, 공정 대기 등을 포함하는지에 따라 수치가 달라진다.

TAKT에서는 MTTR 하나만으로 조치 반응속도를 표현하면 안 된다. 적어도 다음을 별도 측정해야 한다.

\[
T_{\mathrm{response}}=t_{\mathrm{action\ start}}-t_{\mathrm{recommendation}}
\]

\[
T_{\mathrm{repair}}=t_{\mathrm{repair\ end}}-t_{\mathrm{repair\ start}}
\]

\[
T_{\mathrm{restore}}=t_{\mathrm{stable\ normal}}-t_{\mathrm{fault\ onset}}
\]

첫 번째는 추천 후 실행까지의 대기, 두 번째는 실제 수리시간, 세 번째는 고장 발생부터 안정적 정상상태까지의 전체 복구시간이다. 이 셋을 분리해야 79초짜리 what-if 계산이 실제 이벤트가 끝나기 전에 조치를 내릴 수 있는지 평가할 수 있다. E10이 MTTR·가용성·상태시간을 분리하는 이유와 맞닿아 있다. 출처: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization.

### 2.2 SEMI E116: 계측은 자동화하되, 원시 데이터를 무조건 전부 저장하지 않는다

SEMI E116은 장비 성능 추적을 위한 데이터 수집·보고 체계를 다룬다. 공개 설명은 장비 상태와 상태 사유, 상태 지속시간 등을 자동으로 추적하고, 장비 성능을 비교 가능한 방식으로 기록하는 목적을 제시한다. E116-0726은 2026년 7월 판본으로 공개되어 있다. 출처: https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking.

SEMI가 공개한 *Manufacturing Roadmap for Heterogeneous Integration and Electronics Packaging*의 Smart Manufacturing 장은 실제 반도체 후공정의 계측량과 실시간 대응을 보여준다. 와이어 본딩 공정의 본딩 작업은 대략 10~20 ms 단위이며, 일부 센서 수집은 약 16 kHz로 이루어진다. 원시 시계열을 그대로 저장하면 와이어 본더 한 대에서 하루 250 GB를 넘는 데이터가 예상될 수 있어, 장비 내부에서 중요 신호를 실시간 분석하고 핵심 속성만 기록하는 접근이 설명된다. 이상이 검출되면 장비를 정지시켜 후속 제품의 수율 손실을 막는 사례도 제시한다. 출처: Benson Chan, John Foley, Mark da Silva, 2024, SEMI/UCLA CHIPS, *Manufacturing Roadmap for Heterogeneous Integration and Electronics Packaging*, Chapter 10, Smart Manufacturing Technology, PDF https://www.semi.org/sites/semi.org/files/2024-02/MRHIEP-Final-report-for-publication.pdf.

이 사례는 두 가지를 의미한다.

1. **센서 이벤트는 30초 tick보다 훨씬 짧을 수 있다.** 사람·사고·차량 등 수 tick 안에 끝나는 이벤트를 30초 상태 샘플만으로 기록하면 발생·종료·조치의 시간순서를 놓칠 수 있다.
2. **실시간 대응은 수리만이 아니다.** 장비 정지·제품 격리·공정 우회는 고장을 제거하지 않더라도 추가 수율 손실을 막는 유효한 containment action이다. 이를 fault resolved와 동일시하지 말고 mitigated/contained로 따로 기록해야 한다.

### 2.3 SEMI E79와 EN 15341: 생산성·품질을 함께 측정

SEMI E79는 장비 생산성과 OEE를 정의·측정하는 표준이다. E10이 장비 상태·RAM을 다룬다면 E79는 생산성 관점의 손실을 분해한다. 출처: https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity.

EN 15341:2019+A1:2022는 정비 KPI를 경제·기술·조직 측면에서 다룬다. 공개된 표준 미리보기의 PHA6는 Total Equipment Effectiveness(TEE)를 다음과 같이 나타낸다.

\[
TEE=R_1\times R_2\times R_3
\]

- \(R_1\): maintenance effectiveness
- \(R_2\): manufacturing effectiveness
- \(R_3\): quality effectiveness

즉 장비가 정비 때문에 잃은 시간만 보는 것이 아니라 제조 원인에 의한 손실과 품질 손실까지 연쇄적으로 반영한다. TAKT의 resolved를 단순한 fault flag 제거로만 계산하면 이 생산·품질 효과를 잃는다. 출처: EN 15341:2019+A1:2022 공개 미리보기 https://cdn.standards.iteh.ai/samples/75894/5af07f3ca35b40b48c8339b89ac30725/SIST-EN-15341-2019-A1-2022.pdf; DIN 표준 목록 https://www.dinmedia.de/en/standard/din-en-15341/348447223.

EN 15341은 정비 KPI를 비교할 때 제품 구성, 설비 나이, 가동률, 자산 중요도, 노동·부품 비용 등 비교 조건을 고려하도록 한다. 따라서 fault type이 다른 이벤트를 무조건 동일 가중치로 합산하면 제조 현장의 KPI 비교 원칙과 어긋날 수 있다. 출처: https://cdn.standards.iteh.ai/samples/75894/5af07f3ca35b40b48c8339b89ac30725/SIST-EN-15341-2019-A1-2022.pdf.

### 2.4 SEMI E35: 정비비만 줄이는 것이 아니라 단위 생산비용을 본다

SEMI E35는 반도체 제조장비의 Cost of Ownership(COO) 지표 계산 가이드다. 제조장비의 비용을 비교할 때 장비 구입·운영·유지보수 등 비용 요소뿐 아니라 생산량·수율 관련 효과가 중요하다는 점을 다룬다. 공개 문서 설명은 COO 입력값에 대해 가능한 경우 2차 추정값보다 직접 측정한 입력값을 사용하도록 권고한다. 출처: SEMI E35-1022 https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment.

TAKT 비용 장부에는 최소한 다음이 분리되어야 한다.

- 정비 노동·부품·공구·외주 비용
- 정비를 위한 계획·비계획 비가동 비용
- 생산량 감소 및 병목 손실
- 폐기·재작업·품질·수율 손실
- 에너지·소모품·공정 자원 비용
- containment/격리로 인한 후속 비용

현재 총비용 장부에 이미 포함된 항목은 중복 계산하지 않는다. 예를 들어 라인 정지 비용이 이미 기회비용을 포함한다면 동일한 생산손실을 별도 생산손실 항목으로 또 더하면 안 된다. 이 중복 방지는 SEMI E35의 COO 계측 원칙을 TAKT의 장부에 적용한 설계 제안이다. 출처: https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment.

### 2.5 VDI 2885/2886/2889/2893: 계획·벤치마킹·진단·KPI를 분리

- VDI 2885는 정비 계획을 위한 표준화 데이터와 수명주기 비용 정보를 다룬다. 정비 계획과 비용 비교를 위해 데이터 형식을 맞추는 데 참고할 수 있다. https://www.vdi.de/richtlinien/details/vdi-2885-standardised-data-for-maintenance-planning
- VDI 2886은 정비 벤치마킹을 다룬다. 설비·사업장 간 성과 비교는 비교 가능한 기준과 환경 조건을 정하고 지속적인 개선 활동에 연결하는 구조다. https://www.vdi.de/richtlinien/details/vdi-2886-benchmarking-applied-to-maintenance
- VDI 2889는 진단 프로세스와 방법을 다룬다. 공개 목차는 진단 결과에서 조치를 도출하고, 조치의 지속성을 모니터링하며, 목표가 달성됐는지 확인하는 흐름을 보여준다. https://www.vdi.de/richtlinien/details/vdi-2889-diagnosis-process-and-methods
- VDI 2893은 정비 KPI를 선정·구성하는 지침이다. 지표를 정비 목표와 연결해 관리·분석에 사용하는 관점을 제공한다. https://www.vdi.de/richtlinien/details/vdi-2893-selection-and-formation-of-indicators-for-maintenance

TAKT에서는 이 구분을 그대로 반영해 진단 결과, 추천 조치, 실행 이력, 복구 검증, KPI/경제 결과를 별도 레코드로 저장하는 편이 낫다.

### 2.6 반도체 현장 자동계측 사례: OEE 수치보다 데이터 품질이 먼저다

Tai-Yue Wang과 Hsiao-Chun Pan은 반도체 조립 공정의 wire bonder에서 자동 데이터 수집(ADC)을 MES와 연결한 사례를 발표했다.

- Wang, Tai-Yue & Pan, Hsiao-Chun (2011), “Improving the OEE and UPH data quality by Automated Data Collection for the semiconductor assembly industry”, *Expert Systems with Applications*, 38(5), 5764–5773.
- 자동 데이터 수집을 통해 수동 기록에서 분류되지 않던 OEE 손실 약 6%를 드러내고, 적용 후 미분류 OEE 손실을 거의 0으로 낮췄다고 보고한다.
- UPH 측정도 작업자의 스톱워치 방식 대신 생산 lot 완료 시점의 자동 데이터로 전환했다.

출처: DOI https://doi.org/10.1016/j.eswa.2010.10.056; 저자 소속기관 기록 https://researchoutput.ncku.edu.tw/en/publications/improving-the-oee-and-uph-data-quality-by-automated-data-collecti/.

이 사례는 현장 KPI의 신뢰도가 계산식보다 계측·분류 품질에 크게 좌우될 수 있음을 보여준다. TAKT는 이벤트 발생·조치 시작·조치 완료·정상 복귀·재발 시각을 별도 계측해야 한다. 단일 tick 단위 상태 변화만 저장하면 조치와 자연종료의 순서를 구분할 수 없다.

## 3. 벤더 문서와 실제 현장 워크플로

### 3.1 IBM Maximo: 알림과 작업지시서와 완료를 구분

IBM Maximo의 Condition Monitoring 및 Asset Management 문서는 계측점, 측정값, 알림, Work Order, Job Plan, 예방정비 기록, 작업 이력을 서로 다른 객체로 다룬다. 측정값이 허용 범위를 벗어나면 알림이 발생할 수 있고, 설정에 따라 작업지시서를 생성할 수 있다. 그러나 알림 생성은 정비 실행 완료나 고장 제거를 의미하지 않는다. 실제 작업지시서에는 작업 범위, 계획, 자원과 수행 이력이 연결된다. 출처: IBM Maximo 제품 문서 https://www.ibm.com/products/maximo; IBM Maximo Manage 문서 https://www.ibm.com/docs/en/masv-and-l/maximo-manage/cd?topic=applications-condition-monitoring-application.

TAKT에 적용할 수 있는 상태 흐름은 다음과 같다.

\[
Fault \rightarrow Alert \rightarrow Recommendation \rightarrow WorkOrder
\rightarrow Execution \rightarrow Verification
\]

Recommendation과 Execution을 같은 상태로 취급하지 않는다. 추천만 생성하고 작업이 수행되지 않았다면 action success가 아니다. 작업지시서가 생성됐지만 정상 복귀가 검증되지 않았다면 resolution도 아니다.

### 3.2 SAP APM: 추천과 기존 계획정비를 연결

SAP Asset Performance Management는 위험·중요도·FMEA/RCM 분석과 연결된 유지보수 권고를 생성하고, 권고를 Open 상태로 관리한 뒤 정비 계획이나 ERP 작업지시서와 연결하는 흐름을 제공한다. 권고를 게시했다고 자동으로 설비가 복구되는 것은 아니며, 실제 구현·정비 일정·작업 계획이 필요하다. 출처: SAP APM https://www.sap.com/products/scm/asset-performance-management.html; SAP Help, recommendation 기반 maintenance plan 생성 https://help.sap.com/docs/SAP_APM/8c95dca44fda4d56a17f6494f421758d/774b95617f574e8cb22489df363b3b3d.html.

이 구조는 TAKT의 소모품 fault와 기존 승인 작업을 다룰 때 중요하다. 이미 승인된 교체 작업이 있다면 AMS가 동일한 교체를 새로 추천하는 것은 새로운 물리적 효과가 아니다. AMS가 할 수 있는 일은 작업을 앞당기거나, 임시 조치를 추가하거나, 기존 계획의 범위를 바꾸는 것일 수 있다. 이때 평가는 기존 작업계획 대비 추가효과만 측정해야 한다.

### 3.3 Siemens Senseye: 벤더가 공개하는 성과지표

Siemens Senseye Predictive Maintenance의 자동차 제조업체 사례는 10,000대 이상의 장비, 100종의 설비 유형, 500명 이상의 동시 사용자를 원격 모니터링하고, 고장을 최대 6개월 전에 경고하며, 투자 회수 기간이 3개월 미만이었다고 발표했다. 이는 Siemens가 공개한 고객 사례 수치이며 독립적인 무작위 대조시험 결과는 아니다. 출처: Siemens Senseye automotive customer stories https://www.siemens.com/global/en/products/automation/topic-areas/senseye-predictive-maintenance/customer-stories.html.

BlueScope 사례에서 Siemens는 3년 동안 약 2,000시간의 비계획 다운타임을 줄이고 53건의 완전한 공정 중단을 예방했다고 공개했다. 이 역시 공급업체와 고객이 발표한 사례 성과이지, 동일 seed의 무조치 대조군을 둔 통제 실험은 아니다. 출처: Siemens BlueScope customer story https://www.siemens.com/global/en/company/stories/industry/blue-scope-senseye-predictive-maintenance.html.

이 사례에서 확인되는 현장 KPI는 fault flag 제거율 하나가 아니다.

- 비계획 다운타임
- 예방된 공정 중단
- OEE 및 생산성
- 예방정비 작업량
- 투자 회수 기간

### 3.4 Augury: alert response와 회피 비용을 함께 보고

Augury의 공개 고객 사례는 alert response rate와 downtime/cost avoidance를 함께 보고한다.

| 고객 사례 | 공개된 성과 | 주의점 |
|---|---|---|
| Canfor Whitecourt | 비용 회피 230만 달러, 다운타임 120시간 감소, alert response rate 97% | 벤더/고객 사례 수치이며 독립 대조군 결과는 아님 |
| Nestlé Purina King William | 비용 회피 33만 달러 이상, 다운타임 190시간 회피, alert response rate 99% | 비용 회피의 전체 산식과 seed별 반사실적 데이터는 공개 자료에서 확인되지 않음 |
| Fiberon Meridian | 긴급 수리비 25만 달러 이상 회피, 다운타임 38시간 예방 | 실제 정비 수행·계획정비 시간과 연결된 사례 |

출처:
- Canfor https://www.augury.com/case-studies/hours-saved-shift-after-shift/
- Nestlé Purina https://www.augury.com/case-studies/four-lines-doing-the-work-of-six-nestle-purina-king-william/
- Fiberon https://www.augury.com/case-studies/lean-team-big-impact-fiberon-meridian/

이 사례의 실무적 교훈은 경보를 받았는지뿐 아니라 경보를 실제로 처리했는지, 처리 후 다운타임과 비용이 얼마나 회피됐는지를 보고한다는 점이다. 반면 비용 회피의 반사실적 기준, 이미 예정된 예방정비의 효과를 어떻게 제외했는지, 무조치 대조군의 난수·운전조건을 어떻게 맞췄는지는 공개 자료에서 **not found**다.

## 4. 실제 벤치마크: 예측 점수와 실행 결과 검증

선행 일반 조사에서 PHM Society 2013과 AIOpsLab을 이미 상세히 검토했으므로 여기서는 반복하지 않는다. 추가로 확인한 두 사례는 평가 대상의 차이를 보여준다.

### 4.1 IEEE PHM 2012: RUL 예측의 비대칭 점수

IEEE PHM 2012 Prognostic Challenge는 PRONOSTIA 베어링 플랫폼의 테스트 베어링 11개에 대한 RUL(Remaining Useful Life)을 예측하도록 했다. 실제 잔여수명을 \(R_i\), 예측값을 \(\hat R_i\)라고 할 때 백분율 오차는 다음과 같다.

\[
E_i=100\frac{R_i-\hat R_i}{R_i}
\]

개별 점수는 다음과 같다.

\[
A_i=
\begin{cases}
\exp[-\ln(0.5)(E_i/5)], & E_i\leq0 \quad \text{(late prediction)}\\
\exp[+\ln(0.5)(E_i/20)], & E_i>0 \quad \text{(early prediction)}
\end{cases}
\]

최종 점수는 11개 베어링의 평균이다.

\[
Score=\frac{1}{11}\sum_{i=1}^{11}A_i
\]

이 점수는 잔여수명을 늦게 예측하는 오류를 더 강하게 벌한다. 예를 들어 실제보다 5% 늦게 예측하면 개별 점수는 0.5가 되고, 실제보다 20% 일찍 예측해도 0.5가 된다. 이는 조기 정비 비용과 지연 정비의 고장 위험을 비대칭적으로 보는 예다. 그러나 **실제 정비 조치를 실행해 fault가 제거됐는지는 채점하지 않는다.** 출처: Nectoux et al. (2012), “PRONOSTIA: An Experimental Platform for Bearings Accelerated Degradation Tests”, IEEE PHM 2012 challenge platform paper, https://publiweb.femto-st.fr/tntnet/entries/1528/documents/author/data; challenge scoring document https://raw.githubusercontent.com/Lucky-Loek/ieee-phm-2012-data-challenge-dataset/master/IEEEPHM2012-Challenge-Details.pdf.

### 4.2 CloudOpsBench: 실제 상태 변경 뒤 verifier가 검사하는 실행형 벤치마크

CloudOpsBench는 AWS 환경에서 에이전트가 실제 인프라를 변경하고, 독립 grader가 최종 상태를 검사하는 공개 cloud operations benchmark다. 문서의 기본 채점 계약은 다음과 같다.

1. 각 trial은 새 격리 환경에서 시작한다.
2. setup 스크립트가 알려진 초기 상태를 만든다.
3. 에이전트가 실제 작업을 실행한다.
4. grader는 요구된 최종 인프라 상태를 확인한다.
5. 필수 검사가 모두 통과하면 reward 1, 하나라도 실패하면 reward 0이다.
6. 에이전트 timeout은 실패다.
7. 인프라 초기화 오류와 verifier 오류는 에이전트 실패와 구분한다.
8. 반복 실행 결과는 trial별 성공과 전체 성공률로 보고하며 best-of-N 성공을 사용하지 않는다.

출처:
- README https://github.com/CloudOpsBench/CloudOpsBench/blob/main/README.md
- Evaluation contract https://github.com/CloudOpsBench/CloudOpsBench/blob/main/docs/evaluation.md
- Seeded task lifecycle https://github.com/CloudOpsBench/CloudOpsBench/blob/main/docs/seeded-tasks.md

이 방식의 장점은 에이전트가 “수정했다”고 설명하는 것과 실제 시스템이 정상 상태가 된 것을 구분한다는 점이다. TAKT의 physical resolution verifier에 참고할 수 있다.

한계도 분명하다.

- cloud infrastructure task의 최종 상태 검증이며 제조설비의 물리적 고장 제거를 검증하지 않는다.
- 비용, 불필요한 자원 변경, 실제 생산손실, 품질·수율 영향은 현재 primary reward에 포함되지 않는다.
- 저장소의 공개 문서에는 산업 정비용 paired-seed economic benchmark나 독립적인 유지보수 성과 leaderboard가 없다.

따라서 CloudOpsBench의 이진 grader는 물리적 복구 검증 구조로 참고하되, 그 0/1 점수를 TAKT의 경제적 성공 점수로 그대로 가져오면 안 된다.

### 4.3 유지보수 조치 실행을 경제적 반사실까지 평가하는 공개 벤치마크

이번 조사에서 다음 조건을 모두 충족하는 공개 표준 벤치마크는 **not found**다.

- 고장 이벤트를 실제로 주입한다.
- 모델이 진단·조치 후보를 선택한다.
- 조치를 실제로 실행한다.
- 동일한 외생 난수 조건의 현행 정책/무조치 대조군을 실행한다.
- fault clearance, clearance time, recurrence를 확인한다.
- 정비비·다운타임·품질·수율·생산손실을 함께 비교한다.
- 경제적 비열등성 마진 또는 tail-risk 제한을 사전 정의한다.

PHM RUL challenge는 예측을 채점하고, CloudOpsBench는 시스템 상태 변경을 채점한다. 현장 벤더 사례는 다운타임·비용 회피를 보고하지만 통제된 paired-seed action benchmark는 아니다. 이 차이가 TAKT가 자체 평가 계약을 정의해야 하는 이유다.

## 5. 물리적 복구와 경제적 성공은 다른 축이다

### 5.1 물리적 복구(physical resolution)

TAKT에서 물리적 복구는 다음 조건으로 정의하는 것이 적절하다.

- 조치가 실제 실행됐다.
- fault가 사전 정의한 정상 운전 허용범위 안으로 돌아왔다.
- 정상 상태가 안정화 구간 \(W_{\mathrm{stable}}\) 동안 유지됐다.
- 재발 관찰 구간 \(W_{\mathrm{recurrence}}\) 동안 동일 fault가 재발하지 않았거나, 재발률·재발시간을 별도 보고했다.

\[
P_{e,s}(a)=
\mathbf{1}
\left[
\begin{array}{l}
\text{action executed before event expiry}\\
\land\ \text{fault state returns to acceptable range}\\
\land\ \text{stable for }W_{\mathrm{stable}}
\end{array}
\right]
\]

여기서 \(e\)는 fault event, \(s\)는 random seed, \(a\)는 추천 조치다. \(W_{\mathrm{stable}}\)과 \(W_{\mathrm{recurrence}}\)의 길이는 fault type과 공정 물리의 시간상수에 맞춰 사전 정의해야 한다. 30초 tick을 모든 공정에 일률적으로 적용할 근거는 없다.

정지·격리·우회 같은 containment는 생산손실을 줄일 수 있지만 fault 원인을 제거하지 않을 수 있다. 따라서 mitigated/contained와 physically resolved를 분리한다. 예방 조치로 아직 발생하지 않은 fault를 막은 경우는 failure prevented/risk mitigated이지, 이미 발생한 fault의 resolved가 아니다.

### 5.2 조치 귀속성(action attribution)

물리적 복구가 action 때문에 일어났는지 확인해야 한다. 같은 event·같은 seed의 baseline \(b\)와 action \(a\)를 비교한다.

\[
\Delta T_{e,s}=T_{\mathrm{clear},b,e,s}
-T_{\mathrm{clear},a,e,s}
\]

- \(\Delta T>0\): action이 baseline보다 fault clearance를 앞당겼다.
- \(\Delta T=0\): action이 clearance time을 개선하지 않았다.
- \(\Delta T<0\): action이 baseline보다 느리게 복구했다.

baseline에서 관측 종료시점 \(H\)까지 fault가 clear되지 않았다면 \(T_{\mathrm{clear},b}=H\)로 두고 우측 검열(right-censoring)을 표시한다. 관측 종료 후에도 실제로 영원히 clear되지 않는다고 가정하면 안 된다.

action-attributable physical resolution은 action arm에서 정상 복귀한 사실만으로 인정하지 않는다. baseline이 같은 시점 또는 더 일찍 자연 복구했다면 action의 추가효과가 없을 수 있다. action arm이 baseline보다 안정적 복구를 앞당기거나 재발을 줄였는지를 본다. 이 counterfactual 설계는 TAKT의 평가 제안이며 특정 ISO/SEMI 표준의 공식 수식은 아니다.

### 5.3 경제적 결과(economic outcome)

각 seed에서 현행 정책과 action 정책의 총비용을 비교한다.

\[
B_{e,s}=C_{b,e,s}-C_{a,e,s}
\]

- \(B>0\): action이 비용을 절감했다.
- \(B=0\): 비용 차이가 없다.
- \(B<0\): action이 추가 비용을 만들었다.

\(C\)에는 현재 TAKT의 비용 장부를 유지하되, action으로 새로 발생하는 정비 노동·부품·공구·에너지·폐기·재작업·품질·수율·다운타임 비용을 빠짐없이 반영한다. 이미 라인 정지 비용에 포함된 기회비용은 중복 합산하지 않는다. SEMI E35는 반도체 장비 COO를 계산할 때 생산량과 수율·비용 입력을 함께 고려하도록 하는 근거다. 출처: https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment.

### 5.4 “모든 시드에서 경제적 손실 없음”은 별도의 worst-case 조건이다

현재 규칙은 사실상 다음 조건이다.

\[
\min_s B_{e,s}\geq0
\]

이는 관측된 모든 seed에서 손실이 없기를 요구하는 worst-observed-case constraint다. 모든 seed가 운영상 반드시 무손실이어야 하는 특정 안전·법규 상황에는 별도 hard constraint로 쓸 수 있다. 그러나 일반적인 확률적 경제성의 추정 기준으로 사용하면 seed 수와 우연한 tail draw에 민감하다.

경제적 수용성은 사전 정의한 비열등성 마진 \(M_{\mathrm{econ}}\)으로 평가한다. paired benefit의 평균 \(\bar B\), 표준편차 \(s_B\), 짝의 수 \(n\)을 이용한 단측 하한은 다음과 같이 표현할 수 있다.

\[
LCB_{1-\alpha}(\mu_B)
=
\bar B-t_{1-\alpha,n-1}\frac{s_B}{\sqrt n}
\]

비열등성 판정은

\[
LCB_{1-\alpha}(\mu_B)>-M_{\mathrm{econ}}
\]

이다. 경제적 우월성(superiority)은 더 강하게

\[
LCB_{1-\alpha}(\mu_B)>0
\]

을 요구한다.

\(M_{\mathrm{econ}}\)은 허용 가능한 최대 평균 경제 열화이며, **표준에서 정한 보편적인 숫자는 not found**다. 절대 금액, baseline 비용 대비 상대 비율, 생산량당 비용 중 어떤 단위를 사용할지 사전에 고정한다. 예를 들어 내부 정책으로 절대 마진과 상대 마진을 함께 사용한다면

\[
M_{\mathrm{econ}}=
\max(M_{\mathrm{absolute}},M_{\mathrm{relative}}\times C_{\mathrm{baseline}})
\]

처럼 정의할 수 있다. 이 수식은 TAKT용 제안이지 ISO·SEMI가 정한 수치가 아니다.

안전·환경·법규·제품 품질의 허용한계는 경제적 이득으로 상쇄하지 않는다. 이들은 별도 hard constraints로 둔다. ISO 55001의 가치·위험·장기효과 고려와 SEMI의 장비 성능·품질 계측은 경제성 및 운영 제약을 함께 보아야 한다는 근거다. 출처: ISO 55001:2024 https://www.iso.org/standard/83054.html; SEMI E10/E79/E35 공식 페이지는 1절 참조.

## 6. 방치했을 때의 잠재 손실: expected cost of inaction과 tail risk

### 6.1 기대 방치손실

조치를 하지 않을 때 fault가 악화되거나 다른 고장으로 이어질 확률과 결과를 계산한다. 일반적인 시간의존 고장 위험 표현은 다음과 같다.

\[
E[C_{\mathrm{inaction}}(H)]
=
\sum_j\int_0^H
S(t)\,h_j(t)\,E[L_j(t)\mid \text{failure at }t]\,dt
\]

- \(H\): 평가 horizon
- \(j\): failure mode 또는 고장 결과 유형
- \(S(t)\): 시점 \(t\)까지 관련 고장이 발생하지 않을 생존확률
- \(h_j(t)\): 원인 \(j\)의 cause-specific hazard
- \(L_j(t)\): 그 시점에 고장이 발생했을 때의 비용·품질·안전 결과

현재 fault가 이미 활성화된 상태라면 단순한 새 고장 발생확률 대신 현재 상태·열화 정도를 조건으로 한 escalation 또는 recurrence risk를 계산한다. discrete tick 모델에서는 다음과 같이 계산할 수 있다.

\[
E[C_{\mathrm{inaction}}(H)]
=
\sum_{t=1}^{H}\sum_j
P(T=t,J=j\mid \mathcal H_{t-1})L_{j,t}
\]

여기서 \(\mathcal H_{t-1}\)은 시점 \(t-1\)까지의 관측 이력이다.

ISO 55001:2024는 예측 개입에서 자산 상태·성능·위험·비용과 장기 효과를 함께 고려하는 방향을 제공한다. API RP 581은 압력용기·배관·탱크 등 고정 압력설비의 RBI에서 Probability of Failure(POF)와 Consequence of Failure(COF)를 결합한다. API 문서는 검사 자체가 손상 상태의 불확실성을 줄이지만, 검사만으로 위험이 감소하는 것은 아니라고 설명한다. 즉 **감지·관측과 위험을 실제로 낮추는 조치를 구분**해야 한다. 출처: ISO 55001:2024 https://www.iso.org/standard/83054.html; API 2025 Publications Catalog, RP 580/581 https://www.api.org/-/media/Files/Publications/2025-Catalog/2025_Pubs%20Catalog.pdf.

API RP 581의 POF×COF는 압력 경계의 누출·파열 위험을 위한 방법이므로 반도체 장비의 모든 fault에 그대로 적용하면 안 된다. TAKT에서는 개념만 가져와 공정·품질·생산·안전 결과에 맞는 확률과 결과를 별도로 정의한다.

### 6.2 위험조정 순가치

평균 비용만 비교하면 드물지만 큰 손실이 발생하는 조치를 잘못 선택할 수 있다. action 정책 \(a\)와 baseline \(b\)의 위험조정 비용을 다음과 같이 정의할 수 있다.

\[
J_x=E[C_x]+\lambda\,CVaR_\alpha(C_x)
\]

\[
RAV(a)=J_b-J_a
\]

- \(x\in\{a,b\}\): action 또는 baseline
- \(C_x\): 비용 손실 random variable
- \(CVaR_\alpha\): 상위 \(1-\alpha\) 손실 구간의 평균 손실
- \(\lambda\): tail-risk에 부여하는 가중치

CVaR는 다음 최적화 표현으로 계산할 수 있다.

\[
CVaR_\alpha(L)=
\min_{\eta}
\left[
\eta+\frac{1}{1-\alpha}E[(L-\eta)^+]
\right]
\]

Rockafellar, R. Tyrrell & Uryasev, Stanislav (2000), “Optimization of Conditional Value-at-Risk”, *The Journal of Risk*, 2(3), 21–41, DOI https://doi.org/10.21314/JOR.2000.038.

CVaR는 ISO/SEMI의 의무 정비 KPI가 아니다. 이번 조사에서 제조 정비 표준이 요구하는 보편적인 \(\alpha\) 또는 \(\lambda\)는 **not found**다. 따라서 평균 경제가치, tail loss, hard safety constraints를 나누어 보고하고, 위험회피 계수는 사업자의 위험 선호와 사건 결과에 따라 사전에 등록한다.

### 6.3 finite horizon의 한계

TAKT의 run은 약 8.6일의 유한 horizon이다. 평가 기간 안에 고장이 재발하지 않았다는 사실은 그 이후 위험이 0이라는 뜻이 아니다. 특히 열화·소모품 수명·누적 피로처럼 장기 hazard가 중요한 fault는 관측 horizon 이후의 손실이 장부에서 빠질 수 있다. ISO 13381-1:2025의 prognostics 범위와 ISO 55001의 장기 자산관리 의사결정 관점에 따라, terminal risk 또는 horizon 이후 잔여 위험을 별도 추정해야 한다. 출처: ISO 13381-1:2025 https://www.iso.org/standard/81213.html; ISO 55001:2024 https://www.iso.org/standard/83054.html.

## 7. paired-seed 통계와 소수 fault type의 추론

### 7.1 같은 seed를 쓰는 것의 의미와 주의점

같은 seed로 baseline과 action을 실행하는 것은 common random numbers(CRN)를 사용한 paired simulation design이다. 차이는

\[
D_s=C_{b,s}-C_{a,s}
\]

로 계산한다. 짝지은 비용의 차이 분산은

\[
Var(D)=Var(C_b)+Var(C_a)-2Cov(C_b,C_a)
\]

다. 두 실행이 같은 외생 변동에 양의 상관으로 반응하면 차이의 분산이 줄어든다. 그러나 CRN은 항상 분산을 줄이는 보장이 아니다. 상관이 음수면 오히려 분산이 증가할 수 있으며, discrete-event 모델에서는 이벤트 순서와 난수 사용 순서가 어긋날 수 있다.

Glasserman, Paul & Yao, David D. (1992), “Some Guidelines and Guarantees for Common Random Numbers”, *Management Science*, 38(6), 884–908. DOI https://doi.org/10.1287/mnsc.38.6.884; 저자 공개 PDF https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf.

따라서 동일한 seed 번호만 부여했다고 모든 확률 사건이 정확히 짝지어졌다고 가정하면 안 된다. action이 난수 호출 횟수나 이벤트 순서를 바꾸면 이후 난수 흐름이 달라질 수 있다. TAKT에서는 난수를 전역 순차 호출만으로 생성하기보다 (seed, subsystem, entity_id, event_type, tick)처럼 외생 요인별로 분리한 counter-based/keyed random stream을 사용해 baseline과 action에서 같은 외생 충격을 공유하도록 하는 것이 좋다. 이는 Glasserman & Yao의 CRN 조건을 TAKT에 적용한 구현 권고다.

### 7.2 연속 비용: paired t와 신뢰구간

NIST/SEMATECH Engineering Statistics Handbook은 두 프로세스의 전후 비교에서 같은 대상의 측정값을 짝지어 차이를 분석하는 paired observations를 설명한다. 이 핸드북은 SEMATECH의 요청으로 개정된 제조·공학 통계 자료다. 출처: NIST/SEMATECH Engineering Statistics Handbook https://www.nist.gov/programs-projects/nistsematech-engineering-statistics-handbook; paired observations https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm.

\[
\bar D=\frac{1}{n}\sum_{s=1}^{n}D_s
\]

\[
s_D=
\sqrt{\frac{1}{n-1}\sum_{s=1}^{n}(D_s-\bar D)^2}
\]

\[
CI_{1-\alpha}=
\bar D\pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}
\]

비열등성은 양측 구간만 보는 대신 사전에 정한 방향의 단측 하한을 사용한다. 비용차의 분포가 심하게 비대칭이거나 이상치가 있으면 median/quantile, paired bootstrap, permutation 등을 함께 보고한다. 다만 bootstrap resampling 단위는 단순히 seed가 아니라 독립 이벤트 구조를 반영해야 한다.

### 7.3 Binary physical resolution: exact test

action 성공/실패가 binary인 경우 baseline과 action의 짝지은 결과를 2×2 표로 만든다. 두 실행이 다른 discordant pair만 사용해 exact McNemar test를 계산할 수 있다. discordant pair가 \(b\)개, \(c\)개이면 귀무가설 아래 작은 방향의 discordant count는

\[
X\sim Binomial(b+c,0.5)
\]

를 따른다. exact McNemar는 큰 표본의 카이제곱 근사 대신 이 이항분포를 사용한다. 구현 문서: statsmodels McNemar exact option https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html.

다만 같은 fault event에 여러 seed를 실행한 결과를 모두 독립 pair로 취급하면 안 된다. 이벤트별로 반복된 seed는 같은 event 특성을 공유한다. 이벤트 단위로 집계하거나 event-level random effect/cluster bootstrap을 사용한다.

### 7.4 소수 이벤트: 원인별로 독립 추정하거나 전부 합치지 않는다

현재 targeted test의 원인별 이벤트 수는 equipment 6, consumable 5, people 4, incident 3, vehicle 2다. 이 정도의 event 수에서는 원인별 성공률의 불확실성이 크다. seed 수를 늘리면 해당 pinned event의 확률적 결과는 더 잘 추정할 수 있지만, 그 원인 유형 전체의 일반화 가능성이 같은 비율로 늘어나는 것은 아니다.

따라서 다음 세 층위를 분리한다.

- Seed-level uncertainty: 동일 이벤트의 난수 변동
- Event-level heterogeneity: 같은 원인 유형 내 서로 다른 fault event의 차이
- Cause-level heterogeneity: equipment, consumable, people 등 원인 유형 사이의 차이

부분 풀링(partial pooling)을 위한 연속 비용 모형의 예는 다음과 같다.

\[
D_{c,e,s}=\mu+\alpha_c+u_{c,e}+\epsilon_{c,e,s}
\]

\[
\alpha_c\sim N(0,\tau^2),\quad
u_{c,e}\sim N(0,\sigma_e^2),\quad
\epsilon_{c,e,s}\sim N(0,\sigma_s^2)
\]

- \(\mu\): 전체 평균 action benefit
- \(\alpha_c\): cause-level 편차
- \(u_{c,e}\): 같은 cause 안의 event 편차
- \(\epsilon_{c,e,s}\): seed-level 변동

Binary resolution에는 logistic mixed model을 사용할 수 있다.

\[
logit\{P(P_{c,e,s}=1)\}
=\beta_0+\beta_a A+\alpha_c+u_{c,e}
\]

여기서 \(A\)는 action arm 여부다. R의 lme4는 grouping factor별 random intercept·slope를 지원하고, statsmodels MixedLM은 그룹별 독립 random effect를 갖는 mixed linear model을 지원한다. 출처: lme4 lmer https://lme4.github.io/lme4/reference/lmer.html; glmer https://lme4.github.io/lme4/reference/glmer.html; statsmodels MixedLM https://www.statsmodels.org/stable/mixed_linear.html.

이 모형은 원인 유형별 표본이 적을 때 전체 분포 정보를 공유하되 각 원인 차이를 유지한다. 그러나 2~6개 event만으로 복잡한 random slope를 안정적으로 추정할 수 있다고 가정하면 안 된다. 수렴·분산성분·prior 민감도·posterior predictive check를 보고, 추론이 불안정하면 inconclusive로 남긴다.

### 7.5 원인 유형을 어떻게 합산할 것인가

전체 action score는 원인 유형별 동일 가중치로 평균하지 않는다. 목표 모집단에서의 원인 유형 빈도나 사업자가 사전에 정한 중요도 가중치 \(\pi_c\)를 사용한다.

\[
B_{\mathrm{overall}}=\sum_c \pi_c B_c,\qquad
\sum_c\pi_c=1
\]

- 운영상 실제 발생 비중을 대표하려면 관측 또는 사전 정의한 fault prevalence를 사용한다.
- 안전·품질 중요도가 큰 fault를 더 강조하려면 별도의 criticality weight를 사용하되, 경제 가중치와 혼동하지 않는다.
- fault type마다 action 가능성·정비시간·생산 결과가 다르므로 원인별 표와 전체 weighted aggregate를 함께 공개한다.

VDI 2886의 maintenance benchmarking과 EN 15341의 비교조건 고려 원칙은 설비·운전·제품 구성의 차이를 무시한 단순 비교가 부적절하다는 현장 근거다. 출처: VDI 2886 https://www.vdi.de/richtlinien/details/vdi-2886-benchmarking-applied-to-maintenance; EN 15341 https://cdn.standards.iteh.ai/samples/75894/5af07f3ca35b40b48c8339b89ac30725/SIST-EN-15341-2019-A1-2022.pdf.

## 8. 자연종료 이벤트와 이미 승인된 정비 작업

### 8.1 자연종료 이벤트는 action success가 아니다

사람 이동, 일시적 사고, 차량 이벤트처럼 몇 tick 안에 저절로 끝나는 fault는 action이 실행되기 전에 사라질 수 있다. 이때 action arm에서 fault가 없어졌다는 사실만으로 action이 해결했다고 채점하면 안 된다.

시점 정의:

- \(t_0\): fault 발생
- \(t_d\): AMS 결정·추천 시점
- \(t_x\): action 실행 시작
- \(t_n\): baseline에서 자연종료한 시점
- \(t_c\): action arm에서 안정적으로 clear된 시점

실행 가능 시간은

\[
W_{\mathrm{actionable}}
=t_n-t_d-T_{\mathrm{evaluation}}-T_{\mathrm{approval}}
\]

로 볼 수 있다. \(W_{\mathrm{actionable}}\le0\)이면 조치가 이벤트 종료 전에 실행될 수 없으므로 expired before execution으로 분류한다.

현재 AMS는 what-if 평가 한 번에 약 79초가 걸리고, 평가 예산은 약 2분이다. 반면 사람·사고·차량 이벤트는 수 tick 안에 끝나는 경우가 있다. 이 이벤트는 action 실행 전에 이미 종료될 수 있으므로 action failure와 no feasible action window를 구분해야 한다.

경쟁위험(competing risks) 관점에서는 최초 종료 사건의 원인을 action-induced clearance, natural end, scheduled maintenance, unrelated reset 등으로 구분한다.

\[
T=\min(T_{\mathrm{action}},T_{\mathrm{natural}},
T_{\mathrm{scheduled}},T_{\mathrm{other}})
\]

그리고 최초 종료 원인 \(J\)를 기록한다. 자연종료가 먼저 일어나면 action-attributable resolution이 아니다. 자연종료가 action보다 먼저 일어나는 규칙을 정의한 반도체·정비 공통 표준은 **not found**다. 이 분류는 TAKT-specific 평가 규칙이다.

### 8.2 기존 승인 정비 주문은 baseline에 포함한다

baseline은 “아무것도 하지 않음”이 아니라 현재 켜져 있는 운영정책과 이미 승인된 정비 주문을 포함해야 한다. IBM Maximo와 SAP APM 모두 작업지시서·예방정비 계획·작업 상태를 별도 객체로 관리한다. 출처: IBM Maximo https://www.ibm.com/products/maximo; SAP APM https://www.sap.com/products/scm/asset-performance-management.html.

EN 15341은 work order를 정비 작업의 범위·활동·자원·계획·비용을 관리하는 핵심 단위로 다룬다. 출처: EN 15341 공개 미리보기 https://cdn.standards.iteh.ai/samples/75894/5af07f3ca35b40b48c8339b89ac30725/SIST-EN-15341-2019-A1-2022.pdf.

TAKT에서는 다음 상태를 구분한다.

| 상태 | 의미 | 평가 처리 |
|---|---|---|
| baseline-covered | 이미 승인된 작업이 동일 fault를 해결할 예정 | AMS의 추가 resolution으로 세지 않음 |
| duplicate recommendation | 기존 작업과 같은 조치를 중복 추천 | 중복 추천 또는 작업계획 품질 문제 |
| expedited order | 기존 정비를 더 빨리 수행하도록 변경 | baseline 일정 대비 시간·비용의 증분 효과 평가 |
| scope augmentation | 기존 작업에 추가 작업·검사·부품을 더함 | 추가 범위의 물리·경제 효과 평가 |
| no feasible lever | 현재 상태에서 추가 조치가 없음 | action failure가 아니라 action coverage/feasibility 결과 |
| completed planned maintenance | 계획된 작업이 실제 수행되어 fault가 clear됨 | planned recovery로 기록, AMS 귀속과 분리 |

소모품 fault 5건 중 4건에 이미 승인된 정비 주문이 있었다면, 이 4건을 AMS가 새로 교체 조치를 제안해 해결할 수 있는 독립적인 action opportunity로 세지 않는 것이 타당하다. 기존 주문이 실행되는 baseline과 비교해 AMS가 작업을 앞당기거나 추가 조치를 했을 때의 증분 효과만 평가한다.

## 9. TAKT용 권장 평가 규칙

### 9.1 최소 평가 계층

각 이벤트·seed·action 조합에서 다음을 별도 저장한다.

1. Detection: fault를 검출했는가?
2. Localization: 올바른 설비를 식별했는가?
3. Cause: 올바른 원인을 식별했는가?
4. Lever feasibility: 실제 실행 가능한 조치가 있었는가?
5. Recommendation: 올바른 조치를 추천했는가?
6. Execution: 조치가 실제 실행됐는가?
7. Physical resolution: 안정적 정상 복귀가 일어났는가?
8. Attribution: baseline보다 조치가 복구를 앞당기거나 재발을 줄였는가?
9. Economic acceptability: 경제적 비열등성을 통과했는가?
10. Risk-adjusted value: 방치 위험과 tail loss까지 포함한 순가치가 양수인가?

### 9.2 추천 결과 상태

| 결과 상태 | 정의 | 상위 action success 분자에 포함? |
|---|---|---|
| resolved-and-economically-acceptable | action-attributable physical resolution + economic non-inferiority + hard constraints 통과 | 예 |
| physical-only | 물리적 복구는 확인했으나 경제적 수용성이 실패 또는 미확정 | 아니오, 물리 지표에는 포함 |
| risk-mitigated | fault 자체는 남아 있으나 기대손실·심각도·재발 위험이 감소 | 별도 예방/완화 지표 |
| contained | 장비 정지·격리·우회로 추가 손실을 막았지만 fault는 남아 있음 | 별도 containment 지표 |
| natural-recovery | baseline에서도 이벤트가 자연 종료 | action resolution에는 미포함 |
| baseline-covered | 기존 승인 작업이 해결 | AMS 추가 성과에는 미포함 |
| no-feasible-lever | 현재 실행 가능한 조치가 없음 | 추천 실패와 분리 |
| expired-before-execution | action 평가·승인·실행 전에 이벤트가 종료 | no-action-opportunity |
| failed-action | action을 실행했으나 정상 복귀하지 않거나 악화 | 실패 |
| inconclusive | 표본·seed·관측 horizon이 부족해 판정 불가 | 실패로 단정하지 않고 별도 보고 |

### 9.3 최종 추천 성공 점수

TAKT의 주 지표는 단일 물리적 flag가 아니라 **actionable recommendation success**로 정의하는 것이 좋다.

이벤트 \(e\)에 대해:

\[
S_e=
I(\text{recommendation correct})
\times I(\text{action feasible and executed})
\times I(\text{action-attributable physical resolution})
\times I(\text{economic non-inferiority})
\times I(\text{hard constraints passed})
\]

단, 경제적 비열등성은 개별 seed 하나씩 통과하는 조건이 아니라 사전 정의한 seed 집합과 event-level 추론으로 판정한다. \(S_e\)는 상위 종합 판정용이고, 각 인자에 대한 별도 KPI도 반드시 공개한다.

권장 KPI:

| KPI | 계산 | 무엇을 알려주는가 |
|---|---|---|
| Action coverage | 실행 가능한 action이 있는 이벤트 / scorable events | 시스템이 실제로 개입할 수 있는 범위 |
| Recommendation accuracy | 올바른 설비·원인·레버 추천 / 해당 판단의 분모 | 진단·추천 품질 |
| Execution rate | 실행된 추천 / 실행 가능한 추천 | 운영·실행 연결성 |
| Physical resolution rate | action-attributable stable clears / 실행된 action | 실제 복구 능력 |
| Median / P90 time-to-clear | 결정 시점부터 안정적 정상 복귀까지 | 복구 속도 |
| Recurrence rate | 복구 후 관찰 구간 내 재발 / 물리 복구 건수 | 복구 지속성 |
| Economic NI rate | 비열등성 통과 action / 평가 가능한 action | 경제적 수용성 |
| Mean net benefit | 평균 paired \(B_{e,s}\) | 평균 경제 가치 |
| CVaR change | \(CVaR(C_a)-CVaR(C_b)\) | tail loss의 증감 |
| Baseline-covered rate | 이미 승인된 작업으로 해결될 이벤트 / scorable events | 추가 추천의 필요성 |
| Non-actionable rate | 자연종료·실행창 만료·레버 없음 / scorable events | 현재 action 공간의 한계 |

### 9.4 현재 TAKT 결과의 재해석

현재 제공된 수치만으로 다시 분류하면 다음과 같다.

- equipment fault는 실제 고장 설비를 직접 정비하면 5/5 물리적으로 clear됐다. 이는 해당 action family의 물리적 효능이 있다는 근거다. 하지만 top-ranked suspect가 true equipment인 경우가 16/92에 불과하므로, 이 단계의 병목은 물리적 정비 능력보다 설비 localization과 후보 선택에 있다. direct true-equipment maintenance는 oracle/upper-bound 실험으로 분리해야 하며 AMS 추천 성공으로 계산하면 안 된다.
- 물리적으로 clear된 6건 중 5건이 모든 seed 무손실 규칙을 통과하지 못했고, 그중 3건은 평균 경제효과가 양수였다. 이 3건은 physical-only / mean-positive / economic-NI-inconclusive로 분류하는 것이 적절하다. paired 비용차의 분산과 신뢰구간이 없으므로 경제적 성공이라고 확정할 수도, 실패라고 확정할 수도 없다.
- consumable fault 5건 중 4건은 정비 주문이 이미 승인되어 있었다. 이 사례들은 baseline-covered로 우선 분류하고, AMS가 일정을 앞당기거나 추가 작업을 넣었을 때의 증분 가치만 계산한다.
- people·incident·vehicle 이벤트는 수 tick 안에 자연종료하고 현재 레버로 duration을 단축하지 못하는 경우가 많다. natural-recovery, expired-before-execution, no-feasible-lever를 분리한다.
- 한 번의 what-if 평가에 약 79초가 걸리고 예산이 2분이라면, action 평가가 끝나기 전에 짧은 이벤트가 종료될 수 있다. 이 경우 action efficacy가 아니라 action feasibility/latency의 문제다.

따라서 현재의 0/81 resolved는 최종 경제적 성공 기준을 통과한 이벤트가 없다는 뜻일 수 있지만, 진단·물리적 복구·실행 가능성·위험 완화가 모두 0이라는 뜻은 아니다. 평가 funnel을 단계별로 분해해야 병목을 찾을 수 있다.

### 9.5 최소 이벤트 로그

ISO 14224와 SEMI E116의 데이터 분리 원칙을 적용해 다음 필드를 저장한다.

- event_id, fault_type, cause, true_equipment_id, recommended_equipment_id
- onset_tick, decision_tick, evaluation_complete_tick, approval_tick, action_start_tick, action_end_tick
- baseline_action, approved_work_order_id, work_order_status, planned_execution_tick
- action_id, lever_id, lever_before, lever_after, feasibility, execution_status
- fault_state_before, fault_state_after, clearance_tick, stable_window, recurrence_count
- downtime_ticks, production_loss, scrap/rework, yield impact, energy, labor, parts, maintenance cost
- baseline_cost_by_seed, action_cost_by_seed, paired_benefit_by_seed
- risk_before, risk_after, probability model version, consequence model version
- seed_id, keyed random stream mapping, scenario version, evaluator version

## 10. 확립된 사실·현장 관행·논쟁 및 not found

### 10.1 확립된 사실

- ISO 14224는 설비·고장·정비 데이터를 분리하고 고장 원인·결과, 정비 조치·자원·정비 결과·정지시간을 수집하도록 한다. 직접 비용 데이터는 적용 범위에서 제외한다. https://www.iso.org/standard/64076.html
- SEMI E10/E79/E116/E35는 반도체 장비의 상태·RAM, 생산성, 성능 추적, COO를 서로 다른 표준으로 다룬다. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity; https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking; https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment
- EN 15341은 정비 효과성·제조 효과성·품질 효과성을 KPI로 연결한다. https://cdn.standards.iteh.ai/samples/75894/5af07f3ca35b40b48c8339b89ac30725/SIST-EN-15341-2019-A1-2022.pdf
- 실제 벤더 워크플로는 alert, recommendation, work order, execution, verification을 구분한다. https://www.ibm.com/products/maximo; https://www.sap.com/products/scm/asset-performance-management.html
- 공개 반도체 제조 로드맵은 실시간 모니터링·자동 복구·장비 정지·후속 수율 손실 방지를 함께 다룬다. https://www.semi.org/sites/semi.org/files/2024-02/MRHIEP-Final-report-for-publication.pdf

### 10.2 현장 관행으로 확인되지만 보편 표준은 아닌 것

- alert response rate, 비계획 다운타임, 비용 회피, 투자 회수 기간은 벤더 고객 사례에서 실제 성과지표로 보고된다. 다만 독립 대조군·seed-paired 실험이 아닌 공급업체 사례 수치일 수 있다. https://www.siemens.com/global/en/company/stories/industry/blue-scope-senseye-predictive-maintenance.html; https://www.augury.com/case-studies/hours-saved-shift-after-shift/
- 기존 승인 작업과 새 추천을 분리하고, work order 단위로 실행·자원·완료를 추적하는 구조는 IBM Maximo·SAP APM 문서에서 확인된다. https://www.ibm.com/products/maximo; https://www.sap.com/products/scm/asset-performance-management.html
- 유지보수 벤치마킹은 설비·제품·운전 조건의 차이를 고려해야 한다. VDI 2886 및 EN 15341이 비교 기준과 KPI 구성을 다룬다. https://www.vdi.de/richtlinien/details/vdi-2886-benchmarking-applied-to-maintenance; https://www.dinmedia.de/en/standard/din-en-15341/348447223

### 10.3 논쟁·주의 사항

- 동일 seed는 자동으로 완벽한 paired experiment를 보장하지 않는다. CRN은 양의 상관과 이벤트 동기화 조건에서 분산을 줄이지만, 음의 상관이나 이벤트 순서 변화에서는 효과가 사라지거나 역전될 수 있다. Glasserman & Yao (1992), *Management Science*. https://doi.org/10.1287/mnsc.38.6.884
- 모든 seed 무손실은 기대 경제가치가 아니라 관측 최악값을 제한하는 정책이다. 위험 감내가 매우 낮은 안전 제약과 일반 경제 비용을 같은 규칙으로 다루지 말아야 한다.
- 벤더가 발표한 비용 회피·다운타임 개선은 유용한 현장 지표이지만, 공개 자료만으로 반사실적 기준과 인과효과를 검증할 수 없는 경우가 많다.
- CVaR는 유용한 tail-risk 방법이지만 ISO/SEMI 정비 표준의 필수 KPI는 아니다. 제조 정비에서 보편적으로 요구되는 \(\alpha\), \(\lambda\)는 not found.

### 10.4 요청 항목별 not found

| 요청 항목 | 조사 결과 |
|---|---|
| fault resolution의 산업 공통 단일 정의 | not found |
| 모든 랜덤 시드에서 경제적 손실이 없어야 한다는 표준 규칙 | not found |
| 제조·반도체 정비에 공통으로 적용할 경제적 비열등성 마진 | not found |
| 제조 정비의 CVaR 신뢰수준 \(\alpha\)와 위험회피 계수 \(\lambda\) | not found |
| 자연종료 이벤트를 action resolution과 구분하는 ISO/SEMI/VDI 공통 규칙 | not found |
| 기존 승인 작업을 baseline으로 처리하는 보편적 benchmark score | not found |
| 실제 정비조치를 실행하고 동일 seed 무조치 arm과 비교하는 공개 반도체 action benchmark | not found |
| ASTM 표준 중 반도체 설비의 action-attributable resolution score를 직접 정의하는 문서 | not found |
| 원인 유형별 소표본에 대한 표준 hierarchical pooling 수식 | not found |
| Siemens/Augury 고객 사례의 원시 paired-seed 데이터 및 전체 반사실적 비용 산식 | 공개 자료에서 not found |

## 11. 최종 권고: 이번 관점이 TAKT에 바꾸는 것

| 추천 | 우리 사례에서 바꿀 내용 | 근거 출처 |
|---|---|---|
| physical resolution과 economic success 분리 | 물리적 복구 5/6은 physical KPI로 기록하고, 경제적 실패 여부는 별도 비열등성·위험 판정으로 분류 | SEMI E10/E79, EN 15341: https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization; https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity; https://cdn.standards.iteh.ai/samples/75894/5af07f3ca35b40b48c8339b89ac30725/SIST-EN-15341-2019-A1-2022.pdf |
| action execution을 별도 검증 | 추천·작업지시·실행·복구 검증을 별도 상태로 저장 | IBM Maximo: https://www.ibm.com/products/maximo; CloudOpsBench evaluation: https://github.com/CloudOpsBench/CloudOpsBench/blob/main/docs/evaluation.md |
| 모든 seed 무손실 대신 사전 정의한 경제 NI margin | 세 seed의 단일 손실 여부로 결론 내리지 말고 paired benefit CI와 사전 마진 사용; safety/quality는 hard constraint | ISO 55001:2024: https://www.iso.org/standard/83054.html; NIST paired observations: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
| 방치 위험을 action cost와 함께 계산 | 기대 방치손실과 tail-risk를 함께 비교하고, 모니터링만으로 위험이 줄었다고 보지 않음 | API RP 580/581: https://www.api.org/-/media/Files/Publications/2025-Catalog/2025_Pubs%20Catalog.pdf; Rockafellar & Uryasev: https://doi.org/10.21314/JOR.2000.038 |
| CRN의 난수 대응을 검증 | 동일 seed 외에 외생 난수 stream을 keyed 방식으로 유지하고 paired difference의 실제 공분산 확인 | Glasserman & Yao (1992): https://doi.org/10.1287/mnsc.38.6.884 |
| event와 seed의 중첩 구조를 통계모형에 반영 | 원인별 event 수가 적을 때 event random effect와 partial pooling을 사용하되 원인별 결과도 함께 공개 | lme4: https://lme4.github.io/lme4/reference/lmer.html; statsmodels: https://www.statsmodels.org/stable/mixed_linear.html |
| 짧은 자연종료 이벤트는 action opportunity로 분리 | 이벤트가 79초 평가·승인·실행 전에 끝나면 expired-before-execution, natural-recovery로 기록 | SEMI E116: https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking; SEMI MRHIEP 2024: https://www.semi.org/sites/semi.org/files/2024-02/MRHIEP-Final-report-for-publication.pdf |
| 승인된 정비 주문을 baseline에 포함 | consumable fault의 기존 승인 작업은 baseline-covered로 기록하고, 일정 앞당김·범위 변경의 증분 효과만 채점 | ISO 14224: https://www.iso.org/standard/64076.html; SAP APM: https://www.sap.com/products/scm/asset-performance-management.html |
| 벤치마크 funnel을 유지 | diagnosis, feasibility, execution, physical resolution, economic NI, risk-adjusted value를 각자 다른 분모로 보고 | PHM 2012: https://publiweb.femto-st.fr/tntnet/entries/1528/documents/author/data; CloudOpsBench: https://github.com/CloudOpsBench/CloudOpsBench |

**최종 판단:** TAKT의 resolved는 우선 **조치로 인해 고장 상태가 안정적으로 정상 복귀했는가**를 나타내는 물리적 결과로 정의한다. 추천의 전체 성공은 여기에 **현행 정책 대비 경제적 비열등성, 위험조정 가치, 안전·품질 제약 통과**를 추가한 별도 판정으로 만든다. 이 구조라면 물리적으로 성공했지만 경제성이 아직 불확실한 3건, 이미 계획정비로 처리될 4건, 자연종료로 조치 기회가 없었던 사람·사고·차량 이벤트를 모두 0으로 뭉개지 않고, 실제 개선 병목을 정확히 드러낼 수 있다.

## 12. 참고문헌·공식 자료 URL

### 국제 표준·산업 표준

1. ISO 17359:2018, *Condition monitoring and diagnostics of machines — General guidelines*. https://www.iso.org/standard/71194.html
2. ISO 13379-1:2025, *Condition monitoring and diagnostics of machine systems — Data interpretation and diagnostics techniques*. https://www.iso.org/standard/81212.html
3. ISO 13381-1:2025, *Condition monitoring and diagnostics of machine systems — Prognostics*. https://www.iso.org/standard/81213.html
4. ISO 14224:2016, *Petroleum, petrochemical and natural gas industries — Collection and exchange of reliability and maintenance data for equipment*. https://www.iso.org/standard/64076.html
5. ISO 55000:2024, *Asset management — Vocabulary, overview and principles*. https://www.iso.org/standard/83053.html
6. ISO 55001:2024, *Asset management — Asset management system — Requirements*. https://www.iso.org/standard/83054.html
7. IEC 60812:2018, *Failure modes and effects analysis (FMEA and FMECA)*. https://webstore.iec.ch/en/publication/26359
8. IEC 60300-3-10:2025, *Dependability management — Maintainability and maintenance*. https://webstore.iec.ch/en/publication/69047
9. IEC 60300-3-11:2009, *Dependability management — Application guide — Reliability centred maintenance*. https://webstore.iec.ch/en/publication/1297
10. IEC 60300-3-14:2024, *Dependability management — Supportability and support*. https://webstore.iec.ch/en/publication/69048
11. SEMI E10-0422, *Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization*. https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization
12. SEMI E79-0422, *Specification for Definition and Measurement of Equipment Productivity*. https://store-us.semi.org/products/e07900-semi-e79-specification-for-definition-and-measurement-of-equipment-productivity
13. SEMI E116-0726, *Specification for Equipment Performance Tracking*. https://store-us.semi.org/products/e11600-semi-e116-specification-for-equipment-performance-tracking
14. SEMI E35-1022, *Guide to Calculate Cost of Ownership (COO) Metrics for Semiconductor Manufacturing Equipment*. https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment
15. EN 15341:2019+A1:2022, *Maintenance — Maintenance Key Performance Indicators*. https://www.dinmedia.de/en/standard/din-en-15341/348447223
16. VDI 2885, *Standardised data for maintenance planning*. https://www.vdi.de/richtlinien/details/vdi-2885-standardised-data-for-maintenance-planning
17. VDI 2886, *Benchmarking applied to maintenance*. https://www.vdi.de/richtlinien/details/vdi-2886-benchmarking-applied-to-maintenance
18. VDI 2889, *Diagnosis process and methods*. https://www.vdi.de/richtlinien/details/vdi-2889-diagnosis-process-and-methods
19. VDI 2893, *Selection and formation of indicators for maintenance*. https://www.vdi.de/richtlinien/details/vdi-2893-selection-and-formation-of-indicators-for-maintenance
20. SAE JA1011-2024, *Evaluation Criteria for Reliability-Centered Maintenance (RCM) Processes*. https://webstore.ansi.org/standards/sae/saeja10112024
21. ASTM E2500-25, *Standard Guide for Specification, Design, and Verification of Pharmaceutical and Biopharmaceutical Manufacturing Systems and Equipment*. https://www.astm.org/e2500-25.html
22. API RP 580 / RP 581, *Risk-Based Inspection / Risk-Based Inspection Methodology*, API 2025 Publications Catalog. https://www.api.org/-/media/Files/Publications/2025-Catalog/2025_Pubs%20Catalog.pdf

### 산업 보고서·사례·벤더 문서

23. Benson Chan, John Foley, Mark da Silva (2024), SEMI/UCLA CHIPS, *Manufacturing Roadmap for Heterogeneous Integration and Electronics Packaging*, Chapter 10, Smart Manufacturing Technology. https://www.semi.org/sites/semi.org/files/2024-02/MRHIEP-Final-report-for-publication.pdf
24. IBM Maximo Application Suite product and documentation. https://www.ibm.com/products/maximo
25. SAP Asset Performance Management. https://www.sap.com/products/scm/asset-performance-management.html
26. SAP Help, *Creating a Maintenance Plan for Recommendation*. https://help.sap.com/docs/SAP_APM/8c95dca44fda4d56a17f6494f421758d/774b95617f574e8cb22489df363b3b3d.html
27. Siemens Senseye Predictive Maintenance customer stories. https://www.siemens.com/global/en/products/automation/topic-areas/senseye-predictive-maintenance/customer-stories.html
28. Siemens / BlueScope customer story. https://www.siemens.com/global/en/company/stories/industry/blue-scope-senseye-predictive-maintenance.html
29. Augury / Canfor customer story. https://www.augury.com/case-studies/hours-saved-shift-after-shift/
30. Augury / Nestlé Purina customer story. https://www.augury.com/case-studies/four-lines-doing-the-work-of-six-nestle-purina-king-william/
31. Augury / Fiberon customer story. https://www.augury.com/case-studies/lean-team-big-impact-fiberon-meridian/
32. CloudOpsBench source repository. https://github.com/CloudOpsBench/CloudOpsBench
33. CloudOpsBench evaluation contract. https://github.com/CloudOpsBench/CloudOpsBench/blob/main/docs/evaluation.md
34. CloudOpsBench seeded task lifecycle. https://github.com/CloudOpsBench/CloudOpsBench/blob/main/docs/seeded-tasks.md

### 논문·통계·벤치마크

35. Wang, Tai-Yue & Pan, Hsiao-Chun (2011), “Improving the OEE and UPH data quality by Automated Data Collection for the semiconductor assembly industry”, *Expert Systems with Applications*, 38(5), 5764–5773. https://doi.org/10.1016/j.eswa.2010.10.056
36. Nectoux, P., Gouriveau, R., Medjaher, K., Ramasso, E., Morello, B., Zerhouni, N. & Varnier, C. (2012), “PRONOSTIA: An Experimental Platform for Bearings Accelerated Degradation Tests”, IEEE PHM 2012. https://publiweb.femto-st.fr/tntnet/entries/1528/documents/author/data
37. Glasserman, Paul & Yao, David D. (1992), “Some Guidelines and Guarantees for Common Random Numbers”, *Management Science*, 38(6), 884–908. https://doi.org/10.1287/mnsc.38.6.884
38. Rockafellar, R. Tyrrell & Uryasev, Stanislav (2000), “Optimization of Conditional Value-at-Risk”, *The Journal of Risk*, 2(3), 21–41. https://doi.org/10.21314/JOR.2000.038
39. NIST/SEMATECH, *Engineering Statistics Handbook*, “Analysis of paired observations”. https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm
40. NIST/SEMATECH, *Engineering Statistics Handbook*, “Exact Binomial Confidence Limits”. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm
41. statsmodels, *McNemar exact test documentation*. https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html
42. lme4, *Fit Linear Mixed-Effects Models*. https://lme4.github.io/lme4/reference/lmer.html
43. lme4, *Fitting Generalized Linear Mixed-Effects Models*. https://lme4.github.io/lme4/reference/glmer.html
44. statsmodels, *Linear Mixed Effects Models*. https://www.statsmodels.org/stable/mixed_linear.html
