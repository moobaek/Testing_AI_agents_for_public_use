---
id: Q128-webgpt-data
question_id: Q128
domain: logistics
source: webgpt-data
title: 특송(프리미엄 프레이트) 승인 — 언제 쓰고 누가 내고 정지 비용의 몇 배까지인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q128 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q128 연구보고서 — 프리미엄 운송 승인(PFA/AETC)의 공개 데이터·벤치마크·오픈소스 근거

- 조사 기준일: 2026-11-29
- 관점: 재사용 가능한 공개 데이터, 벤치마크 인스턴스, 오픈소스 코드·도구, 재현 패키지, 경진대회
- 적용 대상: 자동차 부품 인바운드 물류의 이산사건 시뮬레이터. 30초/tick, 약 8.6일/판, 공급사·부품공장·조립공장·트럭, 정지비용·작지 지각비용·차량비·재고보유비, 동일 시드 짝비교.
- 선행 조사: [Q128 일반 조사 보고서](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q128/webgpt.md)를 먼저 읽었다. 그 문서에서 다룬 OEM 사례·상용 시스템 사례·일반 의사결정론은 반복하지 않는다. 이 문서는 공개적으로 다시 받을 수 있는 데이터·인스턴스·코드가 실제로 무엇을 검증할 수 있는지에 집중한다.

## 0. 결론 요약

1. **PFA/AETC 실측 공개 데이터는 찾지 못했다.** 공개 데이터 중 PFA 승인 시각, AETC 번호, 긴급운송 사유, 정규 운송 대비 추가 운임, 실제 도착, 실제 라인정지 회피량, 비용 부담 주체를 한 건 단위로 함께 제공하는 데이터셋은 not found. [Infor PFA 문서](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/premiumfreightoverview.html)는 업무 필드와 승인·정산 흐름을 설명하지만, 공개 다운로드 가능한 실적 원장은 제공하지 않는다.
2. **라인정지 비용 대비 보편적인 PFA 승인 배수도 not found.** AETC는 계약 운송 조건을 초과하는 운송비를 승인·식별하는 번호/절차로 설명된다. 이는 “정지비용의 1.5배이면 승인” 같은 공통 수치 규칙이 아니다. [Infor AETC 요청·응답 문서](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/qho1576147258179.html), [AETC 응답 문서](https://docs.infor.com/se/2026.10/en-us/se/sesuhelp/shipreplytoaetcrequest.html)
3. 공개 데이터는 **PFA 자체가 아니라 구성요소**를 검증한다.
   - 미국 CFS PUMS·FAF: 지역 간 화물 흐름, 품목·중량·운송수단 분포.
   - Eurostat ERFT: 유럽 도로운송의 차량·여정·화물 통계.
   - 일본 2021 전국화물순유동조사: 품목·운송수단별 물류시간과 운송단가.
   - 한국 KTDB: 전국 화물 O/D와 화물차 통행의 지역 기준선.
   - NREL Fleet DNA: 트럭 운행·정차·에너지 사용의 실측 분포.
   - DIMACS IRP·ROADEF/EURO 2016: 재고-경로-차량·운전자 제약의 공개 벤치마크.
   - Solomon·Homberger-Gehring·Li-Lim: 시간창·픽업/배송 경로 알고리즘의 회귀시험.
4. 오픈소스 도구는 경로·시간창·차량용량·교통시간·이산사건을 구현할 수 있지만, **PFA/AETC 승인 워크플로와 OEM의 비용부담 규칙을 그대로 제공하는 오픈소스 구현은 not found.**
5. 이 프로젝트에 권장하는 검증 구조는 “공개 데이터로 물류 입력분포와 경로/재고 최적화 코드를 검증 → 내부 PFA 원장 또는 명시적으로 합성한 PFA 이벤트를 추가 → no-PFA 기준정책과 짝시드 비교 → ROADEF Set X와 미사용 보드/공장을 홀드아웃”이다. 공개 벤치마크만으로 PFA 비용배수를 추정했다고 주장해서는 안 된다.

### 증거 등급

- **문서화됨:** 제품 문서·정부 통계·벤치마크 설명서에 명시된 필드, 범위, 제약.
- **공개 관행:** 연구에서 반복 사용되는 벤치마크 또는 solver의 공개 평가 절차.
- **이 보고서의 제안:** TAKT 시뮬레이터에서 재현 가능하도록 만든 실험 설계·수식.
- **not found:** 조사한 공개 자료에서 확인할 수 없었던 항목. 빈칸을 업계 관행으로 추정해 채우지 않는다.

## 1. PFA/AETC를 공개 데이터와 연결할 때 지켜야 할 경계

### 1.1 승인 대상과 데이터 필드

Infor의 Premium Freight 문서와 AETC 문서는 PFA 기록, AETC 요청/응답, ASN 및 실제 비용 관리가 연결되는 업무 흐름을 설명한다. 이 문서가 보여주는 것은 **거래·승인·비용 귀속을 기록하는 업무 객체**이지, 라인정지 확률을 계산해 자동 승인하는 공통 알고리즘은 아니다. [Premium Freight Overview](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/premiumfreightoverview.html), [PFA 상세/편집 문서](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaeditauth.html), [AETC 요청 문서](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/qho1576147258179.html)

| 시점 | 업무상 기록할 수 있는 정보 | 시뮬레이터에서의 용도 | 공개 근거의 한계 |
|---|---|---|---|
| PFA 요청/승인 전 | 공급사, 출발·도착 시설, 부품, 수량, 필요일/필요시각, 기존 소요 충족 여부 또는 pull signal, 운송사, 사유, 책임 주체, 예상 비용 | 승인 시점의 정보집합 \(\mathcal F_t\) 구성 | 공개 PFA 실적 행은 not found |
| 승인 시점 | 요청/승인 시각, 승인자, AETC 번호, 승인/거절 상태, 책임 주체 | 승인 지연과 승인 가능성 모델 | 승인 SLA의 공개 수치 범위는 not found |
| 운송 실행 | ASN, 출발·도착·입고 이벤트, 실제 운송사, 실제 운송비 | 예측 ETA와 실제 ETA의 오차, 비용 정산 | 공개 자동차 PFA 행 단위 자료는 not found |
| 수령·종료 후 | 실제 비용, 수령 여부, 종료/정산 상태 | 사후 평가 전용 라벨 | 실제 비용은 승인 시점에 알 수 없는 사후 정보 |

PFA 양식의 예상 비용/실제 비용 필드와 AETC 번호를 동일한 금액으로 간주하면 안 된다. AETC의 핵심 의미는 계약 운송조건을 초과하는 비용의 승인·식별이다. 반면 PFA 화면의 비용 필드는 해당 수량의 운송에 대한 예상/실제 비용으로 기술되며, 문서만으로는 그 금액이 항상 “정규 운임을 뺀 순수 추가분”인지 “전체 운임”인지 확정되지 않는다. 따라서 데이터 모델에서는 다음 세 금액을 분리한다. [PFA 상세 문서](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html), [AETC 관련 Infor LN 문서](https://docs.infor.com/ln/2026.10/en-us/lnolh/crossautug/whom000772.html)

- \(C_{\mathrm{contract}}\): 계약/정규 운송을 했을 때의 기준 운임.
- \(C_{\mathrm{actual}}\): 실제 청구된 전체 운송비.
- \(\Delta C_{\mathrm{premium}}=C_{\mathrm{actual}}-C_{\mathrm{contract}}\): 추가 운임. 실제 청구액과 기준 운임의 범위가 같을 때만 계산한다.

### 1.2 비용배수와 비용 부담

정지비용 대비 비교할 수 있는 무차원 비율은 다음처럼 **시뮬레이터 평가용으로 정의**할 수 있다.

\[
\rho_{\mathrm{PFA}}
=
\frac{\Delta C_{\mathrm{premium}}}
{c_{\mathrm{stop}}\cdot \mathbb E[\Delta T_{\mathrm{stop}}]
+\mathbb E[\Delta C_{\mathrm{late}}]
+\mathbb E[\Delta C_{\mathrm{other}}]}
\]

- \(\Delta C_{\mathrm{premium}}\): 정규 운송 대비 추가 운임, 비용 단위.
- \(c_{\mathrm{stop}}\): 라인이 부품 부족으로 정지한 1 tick의 비용, 비용 단위/tick.
- \(\Delta T_{\mathrm{stop}}\): PFA로 줄어드는 정지 tick 수, tick.
- \(\Delta C_{\mathrm{late}}\): PFA로 줄어드는 작업지시 지각비용, 비용 단위.
- \(\Delta C_{\mathrm{other}}\): 재고·차량·취소·도크 등 나머지 비용의 차이, 비용 단위.

정지비용만 고려하는 단순 비교는 분모에서 다른 항을 제외한 특수한 경우다. \(\rho_{\mathrm{PFA}}<1\)은 그 정의 아래에서 기대 회피비용이 추가 운임보다 크다는 뜻일 뿐, Infor나 OEM이 공표한 승인 규칙은 아니다. 실제 승인은 트럭·도크·운전자 근무시간·부품 적합성·납기 가능성 같은 제약을 통과해야 한다.

**문서로 확인되는 비용 부담은 책임 주체 필드의 기록**이다. Supplier Exchange의 PFA/AETC 문서는 고객/공급사 책임을 기록하고, Infor LN 자동차 관련 문서는 AETC 책임을 별도로 다룬다. 이를 모든 OEM의 보편적인 법적 부담 규칙으로 일반화할 수 없다. 또한 “누가 원인을 만들었는가”와 “누가 청구서를 부담하는가”는 다른 필드로 보존하는 편이 안전하다. [PFA 상세 문서](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html), [AETC 책임 관련 Infor LN 문서](https://docs.infor.com/ln/2026.10/en-us/lnolh/crossautug/whom000772.html)

| 질문 | 공개 근거에서 확인된 것 | 확인되지 않은 것 |
|---|---|---|
| 언제 AETC가 필요한가? | 계약 운송조건을 초과하는 운송비를 요청·승인하는 절차 | 라인정지 예상비용의 몇 배부터 신청하는지 |
| 어떤 사유를 남기는가? | 사유/책임 코드와 PFA/AETC 식별자를 기록하는 업무 흐름 | OEM 공통 사유 코드의 전체 표준 및 모든 코드의 의미 |
| 누가 부담하는가? | 책임 주체 필드로 고객/공급사 등 귀속을 기록 | 업계 전체에 통용되는 일률적 payer 규칙 |
| 비용은 얼마인가? | PFA에 예상/실제 비용, AETC에 계약 초과 운송비 승인 개념 | 라인정지 비용 대비 배수의 공개 실측 분포 |
| 자동 승인 기준은? | not found | 보편적 자동 승인 알고리즘, 승인 SLA, 고정 비용배수 |

## 2. 재사용 가능한 공공 물류 데이터

### 2.1 미국 — 2022 Commodity Flow Survey Public Use Microdata (CFS PUMS)

**얻는 방법과 크기.** U.S. Census Bureau의 2022 CFS 공개 다운로드 페이지에서 PUMS와 사용자 가이드를 받을 수 있다. PUMS는 약 3,757만 건의 shipment 레코드, 약 680 MB로 공표되어 있다. 2022 PUMS 가이드는 공개 파일의 변수와 표본 가중치 사용법을 설명한다. [CFS historical datasets](https://www.census.gov/data/datasets/2022/econ/cfs/historical-datasets.html), [2022 CFS PUMS User Guide](https://www2.census.gov/programs-surveys/cfs/datasets/2022/cfs_2022_pums_users_guide.pdf)

**포함 정보.** 출발/도착 주 및 대도시권, 산업, SCTG 화물분류, 운송수단, 화물가치, 중량, 대권거리(great-circle distance), 온도관리, 수출, 위험물 여부, 표본 가중치 등을 포함한다. 가중치를 적용한 추정치로 전국 화물 흐름의 규모·품목·수단·거리 분포를 계산할 수 있다. [CFS PUMS User Guide](https://www2.census.gov/programs-surveys/cfs/datasets/2022/cfs_2022_pums_users_guide.pdf)

**라이선스/접근.** Census 공개용 마이크로데이터로 다운로드할 수 있다. 해당 다운로드 페이지에서 별도의 SPDX/Creative Commons 라이선스 표기는 찾지 못했다. “public use”와 “CC BY”는 같은 뜻이 아니므로, 재배포·상업적 재사용 시 Census 이용조건을 다시 확인한다. [CFS datasets](https://www.census.gov/data/datasets/2022/econ/cfs/historical-datasets.html)

**검증할 수 있는 것.**
- 미국 보드(Spartanburg 등)의 화물 흐름에 대한 품목·운송수단·중량·거리의 거친 사전분포.
- 제조업 출하의 화물가치/중량 관계와 표본가중치를 반영한 지역별 물동량.
- 화물 중량과 대권거리로 운송량/톤-마일의 기초 근사치를 만드는 것.

**검증할 수 없는 것.**
- 실제 도로경로 거리, 30초 단위 ETA, 출발·도착 타임스탬프.
- 정규 운임과 긴급 운임의 차이, PFA 승인 여부, AETC, 책임 주체.
- 개별 OEM 공장·공급사·부품 단위의 납기 또는 라인정지.
- PUMS의 SHIPMT_VALUE는 화물 자체의 가치이지 운송비가 아니다.

**결함/주의.** PUMS는 18개 변수의 표본자료이므로 가중치를 무시한 행 개수 집계를 하면 안 된다. 2022 공개파일에는 분기 정보가 빠져 있고, 출하일/시각·실제 운송시간이 없으며 도로 거리 대신 대권거리만 제공된다. 공개 shipment ID는 무작위 식별자이지 기업의 실제 shipment ID가 아니다. 일부 세부값은 공개·비밀보호를 위해 범주화/억제·노이즈 처리될 수 있다. 개별 기업·공장을 식별할 수 있는 plant ID가 없으므로 자동차 공장에 직접 매칭할 수 없다. [2022 CFS PUMS User Guide](https://www2.census.gov/programs-surveys/cfs/datasets/2022/cfs_2022_pums_users_guide.pdf)

재현 가능한 집계식은 다음과 같다.

\[
\widehat{W}_{\mathrm{tons}}
=\sum_{i\in S} w_i\frac{\mathrm{SHIPMT\_WGHT}_i}{2000}
\]

\[
\widehat{V}
=\sum_{i\in S}w_i\mathrm{SHIPMT\_VALUE}_i,\qquad
\bar d_{\mathrm{GC}}
=\frac{\sum_{i\in S}w_i\mathrm{SHIPMT\_DIST\_GC}_i}
{\sum_{i\in S}w_i}
\]

여기서 \(S\)는 분석할 표본 레코드 집합, \(w_i\)는 표본 가중치, SHIPMT_WGHT는 파운드, 2000은 파운드/미국 short ton, SHIPMT_VALUE는 화물가치, SHIPMT_DIST_GC는 마일 단위 대권거리다. 이 식은 물동량·화물가치·대권거리의 추정식이지 운송비나 PFA 비용을 추정하는 식이 아니다. [CFS PUMS User Guide](https://www2.census.gov/programs-surveys/cfs/datasets/2022/cfs_2022_pums_users_guide.pdf)

### 2.2 미국 — Freight Analysis Framework 6 (FAF6)와 FAF5.7.1

**FAF6.** BTS의 최신 FAF6는 2022 기준연도 자료다. 42개 화물군에 대해 지역 간 O/D 흐름을 중량과 가치로 제공한다. 지역 CSV는 약 20 MB, 주 단위 CSV는 약 7 MB, Access 파일은 약 34 MB로 안내된다. [BTS FAF6](https://www.bts.gov/faf)

**FAF5.7.1.** 연도별 흐름과 ton-miles가 필요한 경우 이전 버전 FAF5.7.1은 2018–2023 추정치를 최종값으로, 2024를 잠정값으로 제공한다. FAF5와 FAF6는 기준연도·구역체계·방법이 다르므로 같은 시계열로 무비판적으로 이어 붙이지 않는다. [BTS FAF5.7.1](https://www.bts.gov/faf/faf5)

**라이선스/접근.** BTS 페이지에서 공개 다운로드를 제공하지만, 별도의 데이터셋 라이선스 표기는 not found. 연방정부 공개자료라는 이유만으로 제3자 원천자료까지 포함한 모든 재배포 권리가 자동으로 생긴다고 가정하지 않는다. [BTS FAF6](https://www.bts.gov/faf), [BTS FAF FAQ](https://www.bts.gov/faf)

**검증할 수 있는 것.** 미국 지역 간 품목별 화물량·가치, 도로·철도·항공·수상 등 운송수단별 거시 흐름의 크기. FAF5.7.1은 ton-miles 기반의 연간 물동량 추세를 보조한다.

**검증할 수 없는 것.** 공장-공급사 간 실제 개별 차로, 차량 출발시각, 운송시간, 정규/긴급 운임, PFA/AETC, 정지비용.

**결함/주의.** FAF는 추정·집계된 지역 O/D 자료이지 개별 선적 원장이 아니다. FAF6는 2022 기준연도이므로 8.6일 시뮬레이션의 일별 변동을 직접 재현하지 못한다. BTS도 지역·로컬 수준의 세부 물류 흐름에는 지역자료 보완이 필요하다고 안내한다. [BTS FAF FAQ](https://www.bts.gov/faf)

### 2.3 유럽 — Eurostat European Road Freight Transport Survey (ERFT) Scientific Use Files

**얻는 방법.** Eurostat ERFT 마이크로데이터는 공개 일반 다운로드가 아니라 Scientific Use File(SUF)로 제공된다. 연구기관 인정과 프로젝트 신청·승인 절차가 필요하며, 2026년 데이터 가용성 표에는 2011–2024년 자료가 기재되어 있다. 독일·체코 등 유럽 보드에 대한 차량·여정·화물 통계를 검토할 수 있다. [ERFT microdata page](https://ec.europa.eu/eurostat/web/microdata/collections-research/european-road-freight-transport-survey), [ERFT data availability](https://ec.europa.eu/eurostat/web/microdata/collections-research/european-road-freight-transport-survey)

**크기.** 사용자 안내서는 수백만 레코드 규모의 데이터를 다루며 Excel 행 한계에 걸릴 수 있다고 경고한다. 연도/국가별 정확한 파일 바이트 크기는 not found. [ERFT Microdata User Guide](https://ec.europa.eu/eurostat/documents/203647/1002119/ERFT+user+guide/9b34cd14-6bf7-c68f-be66-45a6e4c5e195)

**포함 정보.** 안내서의 구조는 A1 차량 특성, A2 여정, A3 운송 화물로 구분된다. 차량의 적재/공차 주행거리, 차량 적재능력, 여정의 출발·도착 지역, 실제 거리, tonne-km, 화물 중량·분류 등을 분석할 수 있다. 국가별·연도별 변수 제공 범위는 달라질 수 있으므로 신청 후 받은 연도별 데이터 사전을 확인해야 한다. [ERFT Microdata User Guide](https://ec.europa.eu/eurostat/documents/203647/1002119/ERFT+user+guide/9b34cd14-6bf7-c68f-be66-45a6e4c5e195)

**라이선스/접근.** SUF는 과학적 연구 목적의 제한된 접근이다. 연구기관 인정과 프로젝트 승인이 필요하고, 자료는 무료로 제공되지만 프로젝트 종료 시 원자료·파생 마이크로데이터의 폐기 등 이용조건이 적용된다. 일반 상업 제품의 무제한 데이터셋으로 취급하면 안 된다. [Eurostat microdata access](https://ec.europa.eu/eurostat/web/microdata/access)

**검증할 수 있는 것.** 유럽 도로화물 운송의 차량/적재/공차 거리, 여정 거리, 화물중량, 지역 간 이동 분포를 보정하는 것. 정규 운송의 차량·여정 분포를 BMW Leipzig/Regensburg 및 Mladá Boleslav 보드의 거시적 기준선으로 사용할 수 있다.

**검증할 수 없는 것.** PFA/AETC, 계약 운임·긴급 운임, OEM 공장 식별, 개별 공급사 납기, 30초 단위 도착시각. 공개된 익명화 변수 목록에서 실제 비용 필드와 시각 단위 도착/출발 타임스탬프는 확인하지 못했다.

**결함/주의.** 익명화 과정에서 NUTS3 지역이 NUTS2로 낮춰지고, 희귀 O/D는 억제되거나 대체값으로 처리될 수 있다. 차량 ID는 익명화되며 국가·연도별 변수 차이가 있다. 따라서 소수 공장 간 lane을 직접 식별하는 데이터로 쓰지 않는다. [ERFT Microdata User Guide](https://ec.europa.eu/eurostat/documents/203647/1002119/ERFT+user+guide/9b34cd14-6bf7-c68f-be66-45a6e4c5e195)

### 2.4 일본 — 2021 全国貨物純流動調査(物流センサス)

**얻는 방법과 범위.** 국토교통성은 5년 주기로 전국화물순유동조사를 실시한다. 2021년 조사에는 연간 수송경향 조사와 3일간 유동조사가 포함된다. 3일간 조사는 2021년 10월 중순(화–목)에 실시되었으며, 광업·제조업·도매업·창고업의 사업소 단위로 출하를 조사했다. 약 65,000개 사업소에 조사협조를 요청했다. [MLIT 조사 개요](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000197.html), [MLIT 2021 조사/이용상 주의](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000197.html)

**포함 정보.** 3일간 조사표는 출하 건별 품목, 화물 중량, 수하인 업종, 도착지, 이용 운송수단/경로, 출하시각, 소요시간, 운송비용을 질문한다. MLIT의 이용상 주의는 운송비용을 운송사업자에게 지불한 금액으로 설명하며, 자가용 운송은 별도 취급한다. 물류시간에는 적재·하역·환적 등이 포함되고, 응답자가 실제 소요시간을 모르는 경우 예정/추정 시간을 포함할 수 있다. e-Stat의 2021년 집계표에는 품목·대표 운송수단별 물류시간 및 운송단가 표가 제공된다. 도로 운송의 상업용 트럭·자가용 트럭 구분은 기준선으로 활용할 수 있지만, 상업용 트럭 운임을 PFA 프리미엄으로 볼 수 없다. [MLIT 조사 개요/이용상 주의](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000197.html), [MLIT 조사 이용상 주의](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000240.html), [e-Stat 2021 물류센서스 표](https://www.e-stat.go.jp/stat-search/files?page=1&toukei=00600490)

**크기/라이선스.** 공개 e-Stat 집계표를 내려받을 수 있다. 2021년 전체 원시 마이크로데이터의 공개 여부, 전체 파일 크기, 일괄 다운로드 바이트 크기는 not found. MLIT는 조사 결과의 자유로운 이용을 안내하지만, 개별 표의 명시적 SPDX/CC 라이선스 코드는 찾지 못했다. [MLIT 조사 개요](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000197.html), [e-Stat](https://www.e-stat.go.jp/stat-search/files?page=1&toukei=00600490)

**검증할 수 있는 것.** Mikawa 보드의 일본 국내 화물 품목·수단·중량·지역 흐름, 운송수단별 물류시간과 운송단가의 집계 기준선. 2021 3일간 조사표에 실제 운송비용과 출하시각/소요시간 질문이 있다는 점은 다른 국가의 공개 화물자료보다 유용하다.

**검증할 수 없는 것.** 공개 집계표만으로 개별 shipment의 PFA 승인, 정규 운임과 긴급 운임의 차이, 실제 도착 이벤트, AETC, 라인정지 회피를 식별할 수 없다. 상업용 트럭/자가용 트럭의 단가 차이를 긴급운송 프리미엄으로 간주해서도 안 된다.

**결함/주의.** 3일간 조사는 10월 중순 화·수·목의 특정 시점 관측이지 연중 모든 날짜의 시계열이 아니다. 조사 자체가 표본조사이며 모수 추정에 확장계수를 쓴다. 2021 조사표는 출하 건별로 자세하지만 공개 재사용 데이터는 집계표이므로 원시 이벤트 리플레이와는 다르다. 조사 대상은 광업·제조업·도매업·창고업이며 소매·개인 출하는 범위 밖이다. [MLIT 조사 개요](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000197.html)

### 2.5 한국 — 국가교통DB(KTDB) 화물 O/D 및 전국 화물통행실태조사

**얻는 방법.** KTDB는 화물 O/D 및 화물통행 관련 자료를 자료신청 절차로 제공한다. 신청 후 승인/만족도 절차를 거쳐 다운로드하는 구조이며, KTDB 안내는 자료를 무료로 제공한다고 설명한다. [KTDB 자료신청/제공 안내](https://www.ktdb.go.kr/www/contents.do?key=202)

**범위.** 2022년 전국 화물통행실태조사는 17개 시·도와 약 250개 시·군·구를 대상으로 한 5년 주기 조사로 안내된다. 2022년 조사 기간은 5월부터 12월까지였으며, 명절·기상 등 비정상 기간은 조사/분석에서 제외하는 기준이 있다. 화물 O/D, 화물자동차 통행, 물류시설·위험물 등 조사결과는 Asan 보드의 국내 지역 물동량 기준선으로 검토할 수 있다. [KTDB 2022 화물통행실태조사 자료](https://www.ktdb.go.kr/www/contents.do?key=41), [KTDB 화물 O/D 안내](https://www.ktdb.go.kr/www/contents.do?key=41)

**크기/라이선스.** 개별 원자료 파일의 행 수·파일 크기는 not found. KTDB 자료는 무료 제공으로 안내되지만, 모든 개별 파일에 적용되는 단일 CC 라이선스는 not found. KTDB가 저작권을 모두 보유한 자료는 출처표시 후 이용할 수 있다는 저작권 안내가 있으므로, 제3자 권리 포함 여부를 파일별로 확인한다. [KTDB 저작권 안내](https://www.ktdb.go.kr/www/contents.do?key=154)

**검증할 수 있는 것.** 한국의 화물 O/D, 지역별 화물차 통행량 및 화물 분포의 거시적 기준선. Asan 보드의 공급사-공장 차로를 지역 단위로 초기화하는 데 활용할 수 있다.

**검증할 수 없는 것.** 특정 자동차 공급사/공장 간 실측 납기, 개별 운송비, PFA/AETC, 긴급운송 승인시각. 공개 자료만으로 공장 단위 실제 운송 레코드를 얻었다고 가정하면 안 된다.

**결함/주의.** 5년 주기 조사이므로 단기 변동을 직접 나타내지 않는다. 비정상 기간 제외와 지역 집계 때문에 파업·명절·폭설 같은 극단 상황을 그대로 보정하지 못할 수 있다. 2022 조사와 O/D 추정자료의 기준연도·확장계수·세부 품목분류를 혼합하기 전에 메타데이터를 맞춰야 한다.

### 2.6 미국 — NREL Fleet DNA / NLR Data Catalog

**얻는 방법과 크기.** NREL Fleet DNA는 중·대형 차량의 운행 데이터를 직무(vocation)별로 수집·요약한 공개 데이터 자원이다. Fleet DNA 페이지는 tractor 분류에 70대, 1,150 vehicle-days를 표시한다. 데이터 사전과 composite data 다운로드가 제공된다. 개별 파일의 현재 바이트 크기는 not found. [NREL Fleet DNA](https://www.nrel.gov/transportation/fleettest-fleet-dna.html), [NLR Fleet DNA Data Catalog](https://data.nlr.gov/submissions/42), [Fleet DNA Data Dictionary](https://www.nrel.gov/docs/fy14osti/62572.pdf)

**라이선스.** NLR Data Catalog의 데이터 라이선스는 별도의 NLR Data License다. 무료 사용·복제가 가능하지만 라이선스 고지와 출처표시를 보존해야 하며, 보증·지원이 없고 NLR/DOE의 제품 보증 또는 후원을 암시할 수 없다. Creative Commons로 표기된 일반 CC BY와 동일하다고 가정하지 않는다. [NLR Data License](https://data.nlr.gov/node/42/license)

**검증할 수 있는 것.** 트럭의 운행/정차/속도/연료·에너지 사용과 vocation별 duty-cycle을 이용해 차량비·연료비의 입력분포를 보정하는 것. tractor 하위집합은 장거리 트랙터의 기준선 후보가 될 수 있다. [Fleet DNA](https://www.nrel.gov/transportation/fleettest-fleet-dna.html), [Fleet DNA Data Dictionary](https://www.nrel.gov/docs/fy14osti/62572.pdf)

**검증할 수 없는 것.** 자동차 부품 선적, 공급사-공장 O/D, PFA 승인, 긴급운송 추가 운임, 라인정지 회피. 운행 데이터는 운송 서비스/선적의 경제적 가치를 직접 표시하지 않는다.

**결함/주의.** 차량 수와 vehicle-days는 모집단 전체를 대표한다고 보장되지 않는다. vocation별 표본 수가 다르고, composite 데이터는 익명화·집계된 데이터다. 특정 트럭의 실제 운송사·고객·공장·운송계약과 연결할 수 없다. 70대/1,150일은 tractor 하위집합의 표본 크기이지 모든 미국 트럭의 통계량이 아니다. [NREL Fleet DNA](https://www.nrel.gov/transportation/fleettest-fleet-dna.html)

### 2.7 도로망 — OpenStreetMap (OSM)

**얻는 방법과 라이선스.** OSM은 지역 추출 또는 planet 데이터로 내려받을 수 있고 데이터베이스 라이선스는 ODbL 1.0이다. 공개 지도나 파생 데이터베이스를 배포할 때 attribution과 share-alike 의무를 검토해야 한다. 지역 추출 파일 크기는 지역·날짜에 따라 달라져 단일 크기는 not found. [OpenStreetMap Copyright and License](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

**검증할 수 있는 것.** 도로 연결성, 노드/엣지, 거리, 도로 유형, 일부 접근제한 태그의 기초 네트워크.

**검증할 수 없는 것.** 실측 교통시간, 실제 트럭 운행속도, 계약 운임, 모든 국가의 높이·중량·위험물 제한의 완전성. OSM 도로망에 표준 승용차 ETA를 적용해 자동차 부품 트럭의 운송시간이라고 주장하면 안 된다.

## 3. 재사용 가능한 공개 벤치마크와 경진대회

### 3.1 DIMACS 12th Implementation Challenge — Inventory Routing Problem (IRP)

**얻는 방법.** DIMACS 12th Implementation Challenge의 Vehicle Routing 페이지에서 IRP 인스턴스, 규칙, 결과표를 받을 수 있다. 별도의 비공식 Python verifier인 sbeyer/dimacs-irp-verifier도 공개되어 있다. [DIMACS VRP Challenge — IRP](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing), [IRP Instance Description PDF](https://dimacs.rutgers.edu/files/6515/9949/2125/IRP-instances-description.pdf), [IRP Rules PDF](https://dimacs.rutgers.edu/files/5516/3754/7001/IRP-Rules.pdf), [Unofficial verifier](https://github.com/sbeyer/dimacs-irp-verifier)

**크기/구성.** 소규모 인스턴스 800개, 대규모 인스턴스 240개가 제공된다. 소규모는 대략 5–50 고객, 기간 3 또는 6개; 대규모는 50/100/200 고객 규모, 6기간 인스턴스를 포함한다. 저재고비용(low-cost) 시나리오의 보유비용은 고비용(high-cost) 시나리오의 0.1배다. 이는 재고보유비 민감도 실험값이지 PFA 운임배수가 아니다. 두 개의 소규모 인스턴스는 infeasible로 확인되었다. 자료는 공개 다운로드지만 전체 압축파일의 바이트 크기는 not found. [DIMACS IRP Instance Description](https://dimacs.rutgers.edu/files/6515/9949/2125/IRP-instances-description.pdf), [DIMACS IRP page](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing)

**라이선스.** DIMACS 인스턴스 파일에 적용되는 명시적 SPDX/CC 라이선스는 not found. 별도 verifier 저장소는 CC0로 표시되어 있으나, verifier 코드의 라이선스가 DIMACS 인스턴스 데이터의 라이선스를 대신하지 않는다. [Verifier LICENSE](https://github.com/sbeyer/dimacs-irp-verifier/blob/main/LICENSE)

**모형/수식.** 기본 목적은 차량 이동비용과 재고 보유비용의 합을 줄이는 재고-경로 문제다. 벤치마크를 재현할 때 쓸 수 있는 개략식은 다음과 같다.

\[
C_{\mathrm{IRP}}
=
\sum_{t=1}^{T}\sum_{(i,j)\in A}c_{ij}x_{ijt}
+
\sum_{t=1}^{T}\sum_{i\in C}h_i I_{it}
\]

- \(T\): 계획기간 수.
- \(A\): 노드 간 가능한 호(arc) 집합.
- \(x_{ijt}\): 기간 \(t\)에 호 \(i\to j\)를 운행하면 1.
- \(c_{ij}\): 거리 기반 운행비용. 이 데이터 계열은 Euclidean distance를 사용한다.
- \(C\): 고객 집합.
- \(h_i\): 고객 \(i\)의 단위 재고·기간 보유비용.
- \(I_{it}\): 기간 말 고객 재고.

물리적으로 일관된 재고 균형은

\[
I_{it}=I_{i,t-1}+q^{\mathrm{del}}_{it}-d_{it}
\]

이다. \(q^{\mathrm{del}}_{it}\)는 해당 기간의 납품량, \(d_{it}\)는 소비량이다. 공식 규칙 문서의 설명·기호·식에는 \(q\)와 \(r\)의 역할이 서로 일치하지 않는 표기 문제가 있다. 따라서 규칙 PDF의 한 줄을 그대로 복사하기보다 인스턴스 파일과 verifier의 계산을 대조하고, 위 물리적 수지식으로 구현을 검증해야 한다. [DIMACS IRP Rules PDF](https://dimacs.rutgers.edu/files/5516/3754/7001/IRP-Rules.pdf), [Unofficial verifier](https://github.com/sbeyer/dimacs-irp-verifier)

**검증할 수 있는 것.** 공급사/고객 재고와 차량 경로를 동시에 고려하는 재고-경로 최적화, 차량용량·계획기간·재고수지 구현, solver의 feasibility 및 objective regression.

**검증할 수 없는 것.** PFA 승인, 긴급운송 추가 운임, 라인정지 비용, 작업지시 지각비용, 실시간 교통, 차량별 EU 운전·휴식 규정. 이 문제는 정지비용을 매 tick 부과하는 자동차 조립 라인 모델이 아니다.

**결함/주의.**
- 소규모 세트에서 2개 infeasible 인스턴스가 보고되었다.
- 알려진 최선값(BKS)이 소규모 800개 전체에 대해 모두 제공되는 것이 아니다. 공개 결과표는 일부 6기간·큰 인스턴스의 BKS를 제공하지 않는다.
- 모든 고객의 생산/소비가 기간별 상수로 주어지고 거리 기반 Euclidean 설정을 사용한다. 실제 도로망·혼잡·시간창·공급사 지연을 검증하지 못한다.
- 공식 설명서의 재고수지 기호가 입력 변수 설명과 일치하지 않는 문제가 있어 verifier를 기준으로 확인해야 한다. [DIMACS IRP page](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing), [IRP Rules PDF](https://dimacs.rutgers.edu/files/5516/3754/7001/IRP-Rules.pdf)

**경진대회 재현성.** DIMACS 결과 페이지는 IRP 트랙 제출팀과 점수를 공개한다. 공통 인스턴스·공통 규칙·공통 검증기가 있으므로 solver 회귀시험에 유용하지만, 참가팀의 모든 최종 solver 소스코드가 공개된 것은 아니다. [DIMACS IRP Results](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/results)

### 3.2 ROADEF/EURO Challenge 2016 — Air Liquide Inventory Routing

**얻는 방법.** ROADEF/EURO 2016 공식 사이트에서 문제 설명, Set A, Set B, 원래 숨겨졌던 Set X, solution checker를 내려받을 수 있다. 공식 인스턴스 목록은 Set A 버전 2.1, Set B 버전 2.5, checker 버전 2.2를 표시한다. [ROADEF 2016 Instances](https://roadef.org/challenge/2016/en/instances.php), [ROADEF 2016 Subject](https://roadef.org/challenge/2016/en/sujet.php), [Model Description v2.2 PDF](https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf)

**크기/구성.** 문제는 산업용 액체산소를 고객 탱크에 공급하는 실제 재고경로 문제다. 버전 2 설명에는 약 1–8대 수준의 운전자/트레일러, 50–300 고객, 1주에서 1개월 규모의 계획기간이 기술되어 있다. 한 제품의 탱크 재고, 소비 예측, 고객 시간창, 운전자 근무 가능시간, 트레일러 용량·호환성, 운전시간 제한과 layover가 결합된다. 정확한 압축 파일 크기는 not found. [Model Description v2.2 PDF](https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf)

**라이선스.** 인스턴스·checker 파일에 대한 명시적 공개 라이선스는 not found. 경진대회 자료가 내려받을 수 있다는 사실과 자유로운 재배포 권리는 별개다. [ROADEF 2016 Instances](https://roadef.org/challenge/2016/en/instances.php)

**목적함수와 비용 구조.** 이 벤치마크는 물류비용을 납품 제품량으로 나눈 Logistic Ratio를 사용한다.

\[
LR=\frac{C_{\mathrm{distribution}}}{Q_{\mathrm{delivered}}}
\]

\[
C_{\mathrm{distribution}}
=
\sum_{d} c^{\mathrm{time}}_d\,W_d
+
\sum_{v} c^{\mathrm{distance}}_v\,D_v
+
\sum_{\ell} c^{\mathrm{layover}}_{\ell}
\]

- \(c^{\mathrm{time}}_d\): 운전자 \(d\)의 근무시간 단가, 통화단위/분.
- \(W_d\): 운전자 \(d\)의 비용 산정 대상 근무시간, 분.
- \(c^{\mathrm{distance}}_v\): 트레일러/차량 \(v\)의 거리 단가, 통화단위/km.
- \(D_v\): 차량 주행거리, km.
- \(c^{\mathrm{layover}}_{\ell}\): layover 비용.
- \(Q_{\mathrm{delivered}}\): 납품 총량, 해당 인스턴스의 제품 수량 단위.

따라서 \(LR\)은 제품 단위당 물류비이지, 정지비용 대비 PFA 배수가 아니다. 운전자 시간비, 차량 거리비, layover 비용의 분리된 구조는 차량 원가모형 검증에 유용하다. [Model Description v2.2 PDF](https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf), [He et al. 2020, Transportation Science](https://doi.org/10.1287/trsc.2019.0954)

**검증할 수 있는 것.** 재고를 고려한 다기간 납품, 고객 시간창, 차량/트레일러 용량, 운전자 시간, 운전 지속시간, layover, 거리·시간 비용을 함께 평가할 수 있다. Set X를 개발에 쓰지 않은 홀드아웃으로 남길 수 있다.

**검증할 수 없는 것.** 자동차 부품 다품목 BOM, 라인정지 비용, 작업지시 지각비용, PFA 승인/거절, AETC, 정규 운송과 긴급 운송의 병렬 선택. 이 문제는 액체산소 단일 제품의 산업 사례다.

**결함/주의.**
- 고객·제품·차량의 실제 구조가 자동차 부품 공급망과 다르다.
- 운송시간 행렬은 문제 인스턴스에 주어진 고정 입력이다. 동적 혼잡·사고·실시간 도로상황을 직접 재현하지 않는다.
- driver time/layover 규칙은 이 challenge의 단순화된 제약이다. EU 운전·휴식 규정 전체와 동등하다고 가정하지 않는다.
- 모델 설명서의 버전과 Set A/B/X 버전이 다르므로 원본 인스턴스·checker·모델 설명서의 버전을 함께 고정한다.
- Set X는 대회 당시 숨겨진 평가세트였지만 현재 공개되어 있다. 현재 연구에서는 Set X를 별도 보관해 홀드아웃으로 사용할 수 있다. [ROADEF 2016 Instances](https://roadef.org/challenge/2016/en/instances.php), [Model Description v2.2 PDF](https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf)

**관련 논문.** Yun He, Zhipeng Lü, Zhuo Wang, Yanmin Qi, Una Benlic (2020), “A Matheuristic with Fixed-Sequence Reoptimization for a Real-Life Inventory Routing Problem,” *Transportation Science*, 54(2), 355–374, DOI: https://doi.org/10.1287/trsc.2019.0954. 이 논문은 실제 산업 IRP의 방법 근거이지 PFA 비용배수 연구는 아니다.

### 3.3 Solomon VRPTW와 Homberger-Gehring 대규모 VRPTW

**얻는 방법.** Solomon 및 Homberger-Gehring 인스턴스와 best-known solutions는 PyVRP/Instances 저장소와 VRP 벤치마크 저장소에서 받을 수 있다. [PyVRP Instances](https://github.com/PyVRP/Instances), [SINTEF VRPTW benchmark](https://www.sintef.no/projectweb/top/vrptw/)

**크기/구성.**
- Solomon: 56개 인스턴스, 인스턴스당 고객 100개. C(군집), R(무작위), RC(혼합)와 짧은/긴 계획기간 계열로 구분된다.
- Homberger-Gehring: 대규모 시간창 문제로 100–1,000 고객 규모를 포함한다. PyVRP의 공개 벤치마크는 1,000 고객 인스턴스를 사용한다. [VROOM benchmark](https://github.com/VROOM-Project/vroom/wiki/Benchmarks), [PyVRP benchmarking](https://pyvrp.org/stable/dev/benchmarking.html)

**라이선스.** PyVRP/Instances 저장소는 MIT 라이선스다. 다만 그 저장소에 포함된 각 제3자 benchmark 파일의 원저작권·원본 라이선스가 모두 별도로 확인된 것은 아니다. 저장소의 MIT 고지만 보고 원본 데이터 출처·저작권 고지를 삭제하지 않는다. [PyVRP Instances LICENSE](https://github.com/PyVRP/Instances/blob/main/LICENSE), [SINTEF VRPTW benchmark](https://www.sintef.no/projectweb/top/vrptw/)

**논문/정의.**
- M. M. Solomon (1987), “Algorithms for the Vehicle Routing and Scheduling Problems with Time Window Constraints,” *Operations Research*, 35(2), 254–265. DOI: https://doi.org/10.1287/opre.35.2.254.
- J. Homberger and H. Gehring (1999), “Two Evolutionary Metaheuristics for the Vehicle Routing Problem with Time Windows,” *INFORMS Journal on Computing*, 11(3), 297–318. DOI: https://doi.org/10.1287/ijoc.11.3.297.
- 이 계열의 표준 목적은 차량 수를 우선 최소화한 뒤 총 이동거리를 줄이는 사전식(lexicographic) 목적이다. 시간창·서비스시간·고객수요를 검증하지만 생산·재고·라인정지는 포함하지 않는다. [SINTEF VRPTW benchmark](https://www.sintef.no/projectweb/top/vrptw/)

**검증할 수 있는 것.** 시간창 처리, 서비스시간, 고객 수요, 차량 용량, 경로 품질, 알고리즘 회귀시험, 100–1,000 고객의 계산 규모.

**검증할 수 없는 것.** PFA 승인, 부품 다중 동시 필요조건, BOM 결품에 따른 라인정지, 재고·작업지시 지각비용, 계약 운임/긴급 운임.

**결함/주의.** Solomon/Homberger 계열은 Euclidean 거리/시간을 주로 사용하며 실제 도로 네트워크가 아니다. BKS는 차량 수 우선·거리 후순위의 사전식 목적을 전제로 하는 경우가 많다. 거리만 최적화한 해를 원래 BKS와 비교하면 목적함수가 달라진다. SINTEF는 정밀도·반올림 방식이 다른 알고리즘의 비교가 직접적이지 않을 수 있음을 경고한다. [SINTEF VRPTW benchmark](https://www.sintef.no/projectweb/top/vrptw/)

### 3.4 Li & Lim PDPTW — 픽업/배송 쌍과 시간창

**얻는 방법과 크기.** Li & Lim의 PDPTW 인스턴스는 SINTEF와 PyVRP/Instances에서 받을 수 있다. 100개 task 위치(대략 50개 픽업-배송 쌍)로 된 56개 인스턴스가 널리 사용된다. SINTEF에는 200, 400, 600, 800 task 및 1,000 task 규모의 변형도 있으며, 1,000 task 세트에는 원본에서 찾지 못한 두 인스턴스가 있어 58개만 제공된다. [SINTEF PDPTW benchmark](https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/), [PyVRP Instances](https://github.com/PyVRP/Instances)

**논문.** J. Li and A. Lim (2003), “A Metaheuristic for the Pickup and Delivery Problem with Time Windows,” *International Journal of Artificial Intelligence Tools*, 12(2), 173–186. DOI: https://doi.org/10.1142/S021821300300116X.

**라이선스.** SINTEF 원본 페이지의 별도 데이터 라이선스는 not found. PyVRP/Instances 저장소에는 MIT LICENSE가 있지만, 원본 데이터의 출처·저작권 표기를 유지한다. [PyVRP Instances LICENSE](https://github.com/PyVRP/Instances/blob/main/LICENSE), [SINTEF PDPTW benchmark](https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/)

**검증할 수 있는 것.** 공급사 픽업과 공장 배송의 쌍 관계, 픽업 전 배송 금지, 시간창, 용량, 다중 경유를 포함하는 경로 계산.

**검증할 수 없는 것.** 공급사 생산·조립 소비·재고·라인정지, 긴급운임, AETC/PFA 승인. 픽업-배송 쌍을 모델링한다고 해서 자동차 부품 공급망의 다중 BOM 동시성까지 검증되는 것은 아니다.

**결함/주의.** 원래 best-known 비교는 차량 수 우선·거리 후순위의 사전식 목적을 쓰는 경우가 있다. PyVRP의 현재 PDPTW 벤치마크는 총거리 목적을 사용한다고 명시하므로 원래 BKS와 직접 비교하지 않는다. 누락된 두 1,000 task 인스턴스와 목적함수 차이를 실험 메타데이터에 남긴다. [PyVRP benchmarking](https://pyvrp.org/stable/dev/benchmarking.html), [SINTEF PDPTW benchmark](https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/)

### 3.5 MIPLIB 2017 — 일반 MIP solver 벤치마크와 drayage 인스턴스

**얻는 방법과 크기.** MIPLIB 2017은 1,065개 문제의 collection과 240개 문제의 benchmark set을 제공한다. 다운로드 안내에는 benchmark set 약 317.3 MB, 전체 collection 약 3.5 GB가 기재되어 있다. MPS 형식의 혼합정수계획 문제와 최적해/검증 자료를 제공한다. [MIPLIB 2017 downloads](https://miplib.zib.de/download.html), [MIPLIB benchmark set](https://miplib.zib.de/set_benchmark.html)

**운송 관련 인스턴스.** benchmark set에는 drayage 이름의 인스턴스가 포함된다. 예를 들어 drayage-25-23 및 drayage-100-23은 각각 11,090 변수, 4,630 제약식, 41,550 nonzero로 표시된다. 이들은 MIP solver의 대형 이진/정수 모델 처리능력을 확인하는 데 쓸 수 있다. [MIPLIB benchmark set](https://miplib.zib.de/set_benchmark.html)

**라이선스.** MIPLIB 2017 논문은 신규 제출 인스턴스의 기본 라이선스로 CC BY-SA 4.0을 설명하지만, 제출자가 개별 인스턴스별로 다른 라이선스를 지정할 수 있다고 설명한다. drayage 계열은 이전 MIPLIB 세트에서 가져온 것으로 보이며, 개별 파일의 정확한 라이선스는 not found. 따라서 drayage 파일을 재배포하기 전에 개별 메타데이터를 확인한다. [MIPLIB 2017 paper](https://doi.org/10.1007/s12532-020-00194-3), [MIPLIB downloads](https://miplib.zib.de/download.html)

**논문.** Ambros Gleixner, Gregor Hendel, Gerald Gamrath et al. (2021), “MIPLIB 2017: Data-Driven Compilation of the 6th Mixed-Integer Programming Library,” *Mathematical Programming Computation*, 13, 443–490. DOI: https://doi.org/10.1007/s12532-020-00194-3.

**검증할 수 있는 것.** PFA 후보 선택을 MIP로 구현했을 때의 solver 안정성, 이진 승인변수, 차량·도크·운전자 제약을 포함한 최적화 모형의 계산 회귀.

**검증할 수 없는 것.** 특정 자동차 물류 운영의 실측 정확도, PFA 비용배수, 실제 ETA, 라인정지 비용. MIPLIB 논문도 일반 벤치마크 점수만으로 특정 응용의 solver를 선택하는 것은 적절하지 않다고 설명한다. [MIPLIB 2017 paper](https://doi.org/10.1007/s12532-020-00194-3)

## 4. 오픈소스 코드·도구와 재현 패키지

### 4.1 PyVRP

- **얻는 방법:** pip 설치 또는 GitHub 소스. 공개 benchmark 인스턴스와 best-known solutions는 PyVRP/Instances, benchmark 실행 도구는 PyVRP/Bench에서 받을 수 있다. [PyVRP](https://github.com/PyVRP/PyVRP), [Instances](https://github.com/PyVRP/Instances), [Bench](https://github.com/PyVRP/Bench)
- **라이선스:** PyVRP와 Instances는 MIT다. PyVRP/Bench 저장소에서는 별도 LICENSE 파일을 확인하지 못했으므로 Bench 코드의 재배포 라이선스는 not found로 둔다. 공식 benchmark 절차는 문서에서 확인할 수 있다. [PyVRP LICENSE](https://github.com/PyVRP/PyVRP/blob/main/LICENSE), [Instances LICENSE](https://github.com/PyVRP/Instances/blob/main/LICENSE), [Bench repository](https://github.com/PyVRP/Bench), [PyVRP Benchmarking](https://pyvrp.org/stable/dev/benchmarking.html)
- **지원:** 픽업/배송, 서로 다른 차량 용량·비용·교대시간·운행 프로파일, 시간창, 서비스시간, release time, 다중 depot, reload, 선택 고객(prize)을 지원한다. [PyVRP 0.14.0 docs](https://pyvrp.org/stable/)
- **중요한 제한:** EU/US 운전시간 규정의 자동 break planning은 Enterprise 기능으로 표기되어 있다. 오픈소스 버전만으로 프로젝트의 540분 운전/90분 휴식/일일 운전·휴식 규칙이 자동 검증된다고 가정하지 않는다. [PyVRP 0.14.0 docs](https://pyvrp.org/stable/)
- **재현성:** PyVRP 공식 benchmark 절차는 CPU PassMark에 따른 시간 제한 보정, 단일 코어 실행, 서로 다른 10개 seed, 인스턴스별 평균 목적값과 best-known gap을 사용한다. rounding function도 인스턴스군별로 지정한다. [PyVRP Benchmarking](https://pyvrp.org/stable/dev/benchmarking.html)
- **논문:** Niels A. Wouda, Leon Lan, Wouter Kool (2024), “PyVRP: a high-performance VRP solver package,” *INFORMS Journal on Computing*, 36(4), 943–955. DOI: https://doi.org/10.1287/ijoc.2023.0055.
- **TAKT 적용:** PFA 후보의 정규/긴급 운송 경로를 비교하는 경로 최적화 기준선으로 적합하다. 다만 PFA 승인 상태·비용부담·라인정지 회계는 별도 구현해야 한다.

### 4.2 VROOM 및 vroom-scripts

- **얻는 방법:** VROOM 엔진과 vroom-scripts 저장소. 스크립트에는 Solomon, CVRP, MDVRP, VRPTW, PDPTW 등 문헌 벤치마크를 한 명령으로 재현하는 절차가 있다. [VROOM](https://github.com/VROOM-Project/vroom), [vroom-scripts](https://github.com/VROOM-Project/vroom-scripts)
- **라이선스:** VROOM 및 vroom-scripts는 BSD 2-Clause 계열 고지를 포함한다. [VROOM LICENSE](https://github.com/VROOM-Project/vroom/blob/master/LICENSE), [vroom-scripts LICENSE](https://github.com/VROOM-Project/vroom-scripts/blob/master/LICENSE)
- **지원/재현성:** 시간창·용량·픽업배송 등 경로 문제를 풀며, vroom-scripts에는 데이터 포맷 변환, OSM/OSRM/ORS 행렬 추가, 결과 지표 수집, 문헌 벤치마크 스크립트가 포함된다. [vroom-scripts README](https://github.com/VROOM-Project/vroom-scripts/blob/master/README.md)
- **보고된 수치의 조건:** VROOM wiki의 benchmark는 v1.12.0, Intel Xeon E5-1620 3.50GHz, 4코어/8스레드 조건을 명시한다. Solomon 56개×100 jobs, Li & Lim 56개, CVRPLIB 189개(15–1,000 jobs) 결과가 공개되어 있다. 이는 현재 최신 빌드의 성능 보장이 아니라 당시 버전·하드웨어에서의 재현 기록이다. [VROOM Benchmarks](https://github.com/VROOM-Project/vroom/wiki/Benchmarks)
- **주의:** Li & Lim 결과는 차량 수 우선의 원래 best-known과 총 이동시간 목적의 VROOM 결과가 달라 일부 인스턴스를 비교에서 제외한다. 목적함수 차이를 무시한 gap 비교는 잘못이다. [VROOM Benchmarks](https://github.com/VROOM-Project/vroom/wiki/Benchmarks)
- **TAKT 적용:** PyVRP와 독립된 두 번째 경로 솔버로 사용해 결과의 solver 의존성을 확인한다. PFA 업무흐름은 제공하지 않는다.

### 4.3 Google OR-Tools

- **얻는 방법/라이선스:** GitHub와 공식 문서에서 사용 가능. 라이선스는 Apache-2.0. [OR-Tools GitHub](https://github.com/google/or-tools), [LICENSE](https://github.com/google/or-tools/blob/stable/LICENSE)
- **기능:** 차량 용량, 시간창, 경로 비용, 방문하지 않은 고객에 대한 penalty를 모델링할 수 있다. [CVRP guide](https://developers.google.com/optimization/routing/cvrp), [VRPTW guide](https://developers.google.com/optimization/routing/vrptw), [Penalties guide](https://developers.google.com/optimization/routing/penalties)
- **TAKT 적용:** “납품하지 못했을 때의 penalty”와 “긴급 차량/긴급 경로의 추가 비용”을 별도 변수로 둔 비교 모형의 구현 기준선이 될 수 있다. OR-Tools의 dropped-visit penalty는 PFA 승인을 뜻하지 않는다. PFA의 사유·책임·승인 시각·실제 비용 정산은 별도 상태기계로 구현해야 한다.

### 4.4 SimPy

- **얻는 방법/라이선스:** Python 패키지와 문서, MIT 라이선스. [SimPy documentation](https://simpy.readthedocs.io/en/latest/), [SimPy LICENSE](https://github.com/simpx/simpy/blob/master/LICENSE.rst)
- **기능:** 차량·고객·작업자 프로세스, 큐, 도크·설비 등 공유자원의 용량 경쟁을 이벤트 기반으로 모델링한다. 수동 이벤트 stepping도 가능하다. [SimPy overview](https://simpy.readthedocs.io/en/latest/)
- **TAKT 적용:** 현재 엔진을 교체하기보다는 PFA 승인 지연·도크 대기·트럭 도착을 분리한 작은 교차검증 harness에 쓸 수 있다.
- **주의:** 고정 step이고 프로세스 간 상호작용/공유자원 경쟁이 없는 문제에는 SimPy가 과할 수 있다고 공식 문서가 명시한다. 현재 TAKT는 트럭·도크·재고·라인이 상호작용하므로 독립 harness의 선택지이지 필수 교체안은 아니다. [SimPy overview](https://simpy.readthedocs.io/en/latest/)

### 4.5 Eclipse SUMO

- **얻는 방법/라이선스:** SUMO 1.28.0은 2026-10-08 릴리스로 안내되어 있다. 기본 배포는 EPL-2.0, GPL v2-or-later는 보조 라이선스 옵션이며, 일부 extra 빌드 기능은 GPL 코드를 포함한다. 표준 Windows 설치파일은 166.2 MB, extra는 253.7 MB로 안내된다. [SUMO Downloads](https://sumo.dlr.de/docs/Downloads.php), [SUMO Documentation](https://sumo.dlr.de/docs/index.html)
- **기능:** 미시적 교통 시뮬레이션, truck/trailer vehicle class, 차종별 도로 접근/속도 제한, TraCI를 통한 실시간 경로 재탐색 및 시간가변 edge travel time을 지원한다. [Vehicle classes](https://sumo.dlr.de/docs/Definition_of_Vehicles%2C_Vehicle_Types%2C_and_Routes.html), [Routing](https://sumo.dlr.de/docs/Simulation/Routing.html), [Truck vehicle type defaults](https://sumo.dlr.de/docs/Vehicle_Type_Parameter_Defaults.html)
- **TAKT 적용:** 정규 운송과 긴급 운송의 도로 이동시간 차이를 도로망·혼잡·트럭 속도제한으로 생성하는 외부 교통 계층으로 쓸 수 있다.
- **주의:** SUMO 기본 truck 예시에는 길이 7.1 m, 질량 4,500 kg, 최고속도 130 km/h 같은 일반 기본값이 있다. 40톤급 세미트레일러나 국가별 법정 제한의 보정값으로 그대로 사용하면 안 된다. 차량 질량·길이·속도·배출계수·차종별 접근권한을 TAKT의 차량 데이터로 교체해야 한다. [Truck vehicle type defaults](https://sumo.dlr.de/docs/Vehicle_Type_Parameter_Defaults.html)
- **인용 논문:** Pablo Alvarez Lopez, Michael Behrisch, Laura Bieker-Walz, Jakob Erdmann, Yun-Pang Flötteröd, Robert Hilbrich, Leonhard Lücken, Johannes Rummel, Peter Wagner, Evamarie Wießner (2018), “Microscopic Traffic Simulation using SUMO,” *IEEE Intelligent Transportation Systems Conference (ITSC)*. [SUMO citation guidance](https://sumo.dlr.de/docs/index.html)

### 4.6 공개 구현 여부 정리

| 구성요소 | 재사용 가능한 공개 구현 | PFA/AETC 기능 자체 |
|---|---|---|
| VRP/VRPTW/PDPTW solver | PyVRP, VROOM, OR-Tools | not found |
| 재고-경로 benchmark checker | DIMACS IRP unofficial verifier (CC0) | not found |
| 도로/교통 시뮬레이션 | OSM + SUMO | not found |
| 이벤트/큐/공유자원 | SimPy | not found |
| OEM PFA 승인상태·AETC 번호·책임/정산을 갖춘 공개 end-to-end 구현 | not found | not found |

## 5. 공개 수치의 전이 가능성: 무엇을 숫자로 옮기면 안 되는가

| 공개된 수치/범위 | 원래 의미 | TAKT로 옮길 수 있는 것 | 옮기면 안 되는 것 |
|---|---|---|---|
| CFS PUMS 약 3,757만 shipment, 약 680 MB | 2022 미국 화물 표본 공개파일의 규모 | 미국 화물 O/D·품목·중량·운송수단의 거시 분포 | PFA 발생률, 긴급운임 배수 |
| FAF6 42 화물군, 2022 기준, 20 MB 지역 CSV | 미국 지역 O/D 중량·가치 집계 | 지역 물동량 prior | 일별/틱별 운송시간·운임 |
| Eurostat ERFT 2011–2024 SUF | 국가별 도로화물 차량/여정/화물 마이크로데이터 | 유럽 트럭의 거리·적재·화물 분포 | 공장별 PFA·긴급운임 |
| MLIT 2021 3일 조사 | 2021-10-19~21 출하 건별 조사와 집계표 | 일본 품목·운송수단별 물류시간/운송단가 | 긴급 운송 단가 프리미엄 |
| NREL tractor 70대/1,150 vehicle-days | 공개된 트랙터 운행 프로파일 표본 | 차량 운행·정차·에너지 분포 | 자동차 부품 운송의 운임/승인 |
| DIMACS IRP low/high holding cost | 인벤토리 보유비용 시나리오의 민감도 설정 | 재고비용 민감도 테스트 | PFA 프리미엄이 line-stop cost의 10배/0.1배라는 해석 |
| ROADEF Logistic Ratio | 분배비용을 총 납품량으로 나눈 비용/제품단위 | 운전자 시간비·차량 거리비·layover의 회계구조 | line-stop cost 대비 승인배수 |
| Solomon/Homberger/Li-Lim | 거리·차량수·시간창 중심 VRP/PDPTW | 경로 solver의 feasibility/quality | PFA 경제성 또는 자동차 조립라인 정지 회피 |

**보고된 PFA 비용배수의 수치 범위: not found.** 위 데이터셋의 거리·중량·운송단가·차량 연료비를 조합해도 PFA 프리미엄을 직접 식별할 수 없다. 정규 운송단가와 긴급운송단가가 동일 품목·동일 차로·동일 시점에 짝지어져 있지 않기 때문이다. 일본의 운송단가 표나 ROADEF의 driver/trailer cost를 “긴급 운송 배수”로 해석하지 않는다.

## 6. TAKT를 위한 재현 가능한 검증 프로토콜

### 6.1 목적과 검증 단계

목표는 공개 데이터로 PFA 비용배수를 추정하는 것이 아니다. 공개 자료로 구성요소가 제대로 구현되었는지 확인하고, 내부 시뮬레이터의 이벤트 기록 또는 명시적인 합성 PFA 요청을 추가해 승인 정책을 검증한다.

| 단계 | 공개 재사용 자료 | 검증 항목 | 통과 조건 |
|---|---|---|---|
| 1. 화물 입력 분포 | CFS PUMS, FAF6, Eurostat ERFT, MLIT 2021, KTDB | O/D, 품목, 중량, 운송수단의 단위/가중치/지역집계 | 원자료의 단위·확장계수·구역 매핑을 재현 |
| 2. 차량 운영 분포 | NREL Fleet DNA | 속도, 정차, 연료/에너지, duty-cycle | 단위와 표본범위를 고정하고 통계량을 재현 |
| 3. 경로 solver | Solomon, Homberger-Gehring, Li-Lim | 시간창·용량·픽업배송·경로 목적 | 공식 checker/BKS와 같은 목적함수로 비교 |
| 4. 재고-경로 solver | DIMACS IRP | 재고수지, 차량용량, 기간별 배송 | verifier와 objective/feasibility 일치 |
| 5. 산업형 운전자/재고 | ROADEF Set A/B | 시간창·운전자시간·layover·거리/시간비 | 공식 checker 통과 |
| 6. PFA 의사결정 | 내부 이벤트 원장 또는 합성 PFA 추가 | 승인 시점 정보만 사용, 증분 운임, 회피 정지·지각 | no-PFA 기준보다 홀드아웃 총비용 개선 및 하드 제약 준수 |

### 6.2 기준선과 비교 정책

같은 시드·같은 초기 상태·같은 수요·같은 장애를 사용한다.

- **B0 — No-PFA 기준선:** 모든 요청은 정규 운송/기존 dispatch만 사용한다. 승인·긴급 운송을 허용하지 않는다.
- **B1 — 단순 위험 기준선:** 정규 ETA가 재고 고갈/필요시각을 넘는 요청만 후보로 표시한다. 이 기준선은 비용배수를 주장하지 않는 비교용 규칙이다.
- **P1 — 비용효과 정책:** 승인 시점에 알려진 정보만 사용해 정규 운송과 긴급 운송의 예상 총비용 차이를 비교한다. PFA 증분 운임과 기대 회피비용을 분리한다.
- **Oracle — 사후 상한선:** 실제 미래 운송결과를 아는 사후 최적 선택이다. 운영정책으로 제시하지 않고, 정책이 도달할 수 없는 상한선/누출 탐지용으로만 쓴다.

P1의 승인시각 \(t\)에서 입력할 수 있는 정보는 다음으로 제한한다.

- 현재 재고, 이미 확정된 입고, 생산/조립 계획, 작업지시 수량·필요시각.
- 정규 운송의 현재 ETA 예측, 긴급 운송의 quote/ETA 예측, 요청 수량과 운송 가능 용량.
- 운송사·사유·책임 주체·승인 지연 예상.
- 라인/도크/차량/운전자/법정 휴식 제약.
- 이 시점에 실제로 알 수 있는 정보의 스냅샷과 모델 버전.

실제 도착시각, 실제 청구 운임, 사후에 확정된 라인정지 회피량, 미래 고장/지연 결과를 승인 입력으로 사용하면 데이터 누출이다. 실제 비용은 평가 라벨로만 보관한다.

### 6.3 PFA 이벤트 원장 스키마

공개 데이터는 PFA 이벤트를 제공하지 않으므로 내부 원장 또는 합성 데이터를 별도로 만든다. 최소 필드는 다음과 같다.

| 필드 | 의미 | 시점 |
|---|---|---|
| pfa_id, aetc_id | 승인 요청 및 AETC 식별자 | 요청/승인 |
| order_id, supplier_id, plant_id, dock_id, part_id | 관련 작지·공급사·공장·도크·부품 | 요청 |
| request_tick, approval_tick, need_tick | 요청·승인·필요 시점 | 요청/승인 |
| quantity, normal_eta_forecast, premium_eta_forecast | 수량·정규 ETA 예측·긴급 ETA 예측 | 승인 |
| contract_cost, premium_quote, estimated_total_cost | 기준 운임·추가 운임 견적·전체 예상 운송비 | 승인 |
| actual_freight_cost, actual_arrival_tick, receipt_tick | 실제 운임·도착·수령 시점 | 사후 |
| reason_code, responsible_party, payer | 사유·책임 주체·실제 부담 주체 | 요청/정산 |
| carrier_id, vehicle_id, mode | 운송사·차량·운송수단 | 요청/실행 |
| baseline_stop_ticks, realized_stop_ticks | 기준선/실현 정지 tick | 사후 평가 |
| policy_version, random_seed, board_id | 정책·시드·판 | 실험 메타데이터 |

PFA 화면의 비용 필드가 전체 운송비인지 증분 운임인지 문서만으로 확정되지 않는 경우, contract_cost·premium_quote·actual_freight_cost·premium_delta를 별도 저장한다. 책임 주체와 payer도 분리한다.

### 6.4 홀드아웃

두 겹의 홀드아웃을 사용한다.

1. **공개 벤치마크 홀드아웃:** ROADEF/EURO 2016 Set X를 튜닝에 사용하지 않고 마지막에만 실행한다. Set X는 대회 당시 숨겨진 세트였으며 현재 공개되어 있다. 경로/재고/운전자 시간 제약을 보지 않은 데이터로 확인한다. [ROADEF 2016 Instances](https://roadef.org/challenge/2016/en/instances.php)
2. **TAKT 운영 홀드아웃:** 보드 하나 또는 공장-공급사 차로 하나를 정책 튜닝에서 완전히 제외한다. 예를 들어 Asan 보드를 홀드아웃으로 두고 나머지 보드에서 파라미터를 정한 뒤, Asan에서 같은 절차를 한 번만 실행한다. 홀드아웃 보드의 결과를 보고 임계값을 다시 조정하면 홀드아웃이 아니다.

DIMACS IRP는 재고-경로의 독립 회귀시험에, Solomon/Homberger/Li-Lim은 시간창/경로 회귀시험에 사용한다. 이 데이터셋들을 PFA 정책의 라벨 데이터로 잘못 취급하지 않는다.

### 6.5 평가 지표와 기각 조건

각 시드 \(s\)에 대해

\[
\Delta C_s=C_s(P1)-C_s(B0)
\]

\[
\Delta OTIF_s=OTIF_s(P1)-OTIF_s(B0)
\]

를 계산한다. 비용은 전체 비용, 정지비용, 지각비용, 추가 운임, 차량비, 재고비용을 분리해 보고한다. 평균만 제시하지 않고 짝 차이의 평균·중앙값·신뢰구간과 seed별 분포를 함께 공개한다.

**정책을 기각하거나 “검증 실패”로 판정할 결과**
1. 홀드아웃에서 P1의 paired total cost 개선이 재현되지 않거나, 사전 등록한 상대비용 상한을 넘는다.
2. OTIF가 판정 계약의 허용 마진보다 나빠지거나, 새 법규 위반·새 blocked work order가 발생한다.
3. 승인시점에 알 수 없던 실제 도착/실제 비용/미래 라인정지 결과를 입력으로 써야만 성능이 나온다.
4. PFA가 정지비용을 줄였다고 보고하지만 비용이 공급사·운송사로 이전된 것뿐이고, 전체 공급망 비용은 줄지 않는다.
5. PFA 견적과 실제 비용의 차이가 체계적으로 커서 비용효과 순위가 바뀐다.
6. DIMACS/ROADEF 공식 checker 또는 VRPTW/PDPTW의 동일 목적함수 회귀시험을 통과하지 못한다.
7. 한 보드에서만 개선되고 홀드아웃 보드/차로에서 부호가 반전된다.
8. 정책의 효과가 PFA 횟수 증가나 더 많은 트럭 투입으로만 나타나고, 법규·도크·운전자·차량 용량을 지키지 못한다.

### 6.6 합성 PFA 민감도 실험의 해석

실측 PFA 배수가 없으므로 민감도 분석에 쓰는 비율은 **합성 스트레스 입력**이라고 명시한다. 예를 들어

\[
r=\frac{\Delta C_{\mathrm{premium}}}
{c_{\mathrm{stop}}\cdot \mathbb E[\Delta T_{\mathrm{stop}}]}
\]

를 0.5, 0.8, 1.0, 1.2, 2.0 등의 격자로 바꿔 break-even 근처의 정책 민감도를 확인할 수 있다. 이 값들은 공개 산업 실측 범위가 아니라, 경계조건을 찾기 위한 설계점이다. 결과를 “자동차 업계 PFA 배수”라고 보고하지 않는다. 실제 내부 PFA 청구서와 기준 계약운임이 확보되면 해당 분포로 합성 격자를 다시 보정한다.

## 7. 최종 권고: 우리 사례에 실제로 가져올 것

| TAKT에 대한 권고 | 근거/지원 자료 |
|---|---|
| PFA/AETC는 비용배수보다 먼저 요청·승인·실행·정산 상태와 비용 부담자를 기록하는 이벤트 객체로 구현 | [Infor Premium Freight](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/premiumfreightoverview.html), [PFA 상세](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html) |
| 공개 PFA 데이터가 없으므로 정지비용 대비 배수는 not found로 유지하고 내부 원장으로만 추정 | [Infor AETC 요청](https://docs.infor.com/se/2026.10/en-us/se/secuhelp/qho1576147258179.html), [CFS PUMS](https://www.census.gov/data/datasets/2022/econ/cfs/historical-datasets.html), [MLIT 2021 조사](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000197.html) |
| 미국 보드의 품목·중량·O/D prior는 CFS PUMS와 FAF6로 초기화하되, 실제 ETA/운임으로 오인하지 않음 | [CFS PUMS User Guide](https://www2.census.gov/programs-surveys/cfs/datasets/2022/cfs_2022_pums_users_guide.pdf), [FAF6](https://www.bts.gov/faf) |
| 유럽 보드의 차량·여정·적재/공차 거리 분포는 ERFT SUF로 검증하되, 연구 접근조건과 익명화 수준을 지킴 | [Eurostat ERFT](https://ec.europa.eu/eurostat/web/microdata/collections-research/european-road-freight-transport-survey), [ERFT User Guide](https://ec.europa.eu/eurostat/documents/203647/1002119/ERFT+user+guide/9b34cd14-6bf7-c68f-be66-45a6e4c5e195) |
| Mikawa 보드의 일본 화물시간/운송단가 기준선은 MLIT 2021 집계표로 보정하되, 상업용 트럭 단가를 PFA 프리미엄으로 간주하지 않음 | [MLIT 조사 개요](https://www.mlit.go.jp/statistics/details/t-other-2_tk_000197.html), [e-Stat 2021 tables](https://www.e-stat.go.jp/stat-search/files?page=1&toukei=00600490) |
| Asan 보드의 국내 O/D 기준선은 KTDB 신청자료로 보완하고, 개별 공장 수준의 실측이라고 주장하지 않음 | [KTDB 자료신청](https://www.ktdb.go.kr/www/contents.do?key=202), [KTDB 저작권 안내](https://www.ktdb.go.kr/www/contents.do?key=154) |
| 차량 연료·정차·운행분포는 NREL Fleet DNA를 보조 자료로 쓰되, vocation 표본 크기와 NLR Data License를 보존 | [Fleet DNA](https://www.nrel.gov/transportation/fleettest-fleet-dna.html), [NLR Data License](https://data.nlr.gov/node/42/license) |
| 재고-경로 수학 구현은 DIMACS IRP로, 운전자·layover·산업형 재고는 ROADEF Set A/B/X로 검증 | [DIMACS IRP](https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing), [ROADEF 2016](https://roadef.org/challenge/2016/en/instances.php) |
| 시간창·픽업배송 solver 회귀는 Solomon/Homberger/Li-Lim으로 검증하고 목적함수/반올림/단위 차이를 고정 | [PyVRP Benchmarks](https://pyvrp.org/stable/dev/benchmarking.html), [SINTEF VRPTW](https://www.sintef.no/projectweb/top/vrptw/), [SINTEF PDPTW](https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/) |
| 오픈소스 경로 solver는 PyVRP와 VROOM을 독립 비교하고, PFA 상태기계와 비용귀속은 자체 구현 | [PyVRP](https://github.com/PyVRP/PyVRP), [VROOM](https://github.com/VROOM-Project/vroom), [OR-Tools](https://github.com/google/or-tools) |
| 도로 혼잡/트럭 속도제한이 PFA ETA에 중요할 때만 OSM+SUMO를 별도 교통계층으로 도입 | [OSM ODbL](https://www.openstreetmap.org/copyright), [SUMO Routing](https://sumo.dlr.de/docs/Simulation/Routing.html) |
| 최종 PFA 정책의 홀드아웃은 ROADEF Set X와 미사용 TAKT 보드/차로로 구성 | [ROADEF 2016 Instances](https://roadef.org/challenge/2016/en/instances.php) |

**최종 판단:** 공개 자료만으로는 PFA/AETC의 실제 승인 임계값이나 정지비용 대비 배수를 추정할 수 없다. 공개자료는 화물량·운송시간·차량운영·재고경로·시간창 solver를 각각 검증하는 데 사용하고, PFA 정책의 경제성은 내부 승인/청구 원장과 TAKT의 paired-seed 반사실 실행으로 검증해야 한다.
