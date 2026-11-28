---
id: Q112-webgpt-practice
question_id: Q112
domain: logistics
source: webgpt-practice
title: 지각 비용이 있는 확률적 차량 대수 결정과 한계 이득이 꺾이는 곳
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q112 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q112 연구 보고서 — 자동차 인바운드 물류의 차량 대수 결정: 현장 실무 · 표준 · 벤더

조사 기준일: 2026-11-29 (KST). 대상: TAKT의 유한 기간 이산 사건 시뮬레이션에서 트럭 대수 및 운송 용량의 경제성과 공급 연속성을 판단하는 문제.

## 0. 요약 및 기존 연구와의 차이

같은 저장소 master의 기존 일반 조사 원문을 GitHub 플러그인으로 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md (blob SHA b9939e6a2687981ec95d43a8a1d4116c9f9a632e). 기존 보고서는 한계분석의 수학적 조건, Kneedle, 확률계획, 공통 난수, 순위선택, 공개 VRP 벤치마크, 지각 원장 보정 및 실험 계획을 다룬다. 이를 재조사하지 않고 이번에는 실제 자산·운송 계약, 자동차 공급망 평가 기준, 운송비 산정, 도크 운영 및 상용 도구의 구현과 실무 증거에 집중했다.

**핵심 결론:** 트럭 대수를 단독으로 최적화하는 것보다, 먼저 공급 계약상 요구되는 용량과 물리적 용량을 구분하고, 각 대수에서 **운송 원가, 납품 정확도, 생산 손실, 긴급 운송, 대기 및 예비 용량**을 함께 평가한다. 차량 추가가 경제적으로 이득인지 확인하는 한계분석을 기본으로 하고, 무릎점은 병목을 찾아야 할 영역을 표시하는 진단으로 한정한다. 평상시 자체 확보 대수와 피크 대응용 예비·외주 용량을 별도로 선택한다. 이는 다음 공식 문서 및 기업 사례를 TAKT에 맞춰 결합한 제안이지 어느 단일 표준의 의무 산식은 아니다.

| 증거 수준 | 이번 관점의 발견 | 근거 URL |
|---|---|---|
| 공식 자동차 업계 권고 | AIAG/Odette MMOG/LE는 공급망 능력과 용량 계획을 평가하며, LK03은 납품 정확도와 생산 차질을 구분한다. | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management |
| 공식 자산관리 기준 및 지침 | ISO 55001:2024는 자산의 성능·위험·비용을 관리하는 체계를, 미국 GSA는 임무에 적합한 최소·경제적 차량 구성과 핵심 임무용 차량의 별도 정당화를 제시한다. | https://www.iso.org/standard/83054.html ; https://www.energy.gov/cmei/femp/federal-fleet-requirements-resource-center-general-services-administration-vehicle |
| 실제 원가 방법 | CNR은 거리·운전자 서비스 시간·차량 배정 일수를 나눠 운송 원가를 산정한다. | https://www.cnr.fr/espace-standard/3?page=2 ; https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf |
| 벤더·현장 사례 | 자동차 부품사와 OEM에서 발주·운송 통합, 선행 출하, 도크 배정 개선을 통해 운송비 또는 대기시간이 감소했다는 보고가 있다. | https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl ; https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf |
| 확인되지 않은 주장 | OEM 공통 최적 가동률, 표준 무릎 검출 알고리즘·민감도, 자동차 인바운드의 보편 예비율, 실제 대상 OEM의 최적 차량 수·정지비·지각 단가, 동일 시드에 대한 완전 원자료: **not found**. | 아래 §3–7의 확인 범위 참조 |

연구 결과를 구분하는 표기: **[표준/공식 지침]**, **[공개 조사]**, **[공급자 자체 보고]**, **[TAKT 제안/유도]**, **[not found]**. ISO/VDI/AIAG 등 유료 본문은 구매하지 않았다. 공개 소개, 확인할 수 있는 전문, 공식 기술 문서 및 공개 사례에서 확인 가능한 범위만 인용한다. 표준 인증 적합성에 대한 법률적·심사상의 결론은 내리지 않는다.

내부 전제: 사용자 설명 및 프로젝트 00-PROJECT-BRIEF.md(2026-11-28, 잠정 요약)에 따르면 Leipzig의 기준은 29대, 비교 사례는 40대, 실행 종료는 24,780틱, 1틱은 30초다. 29→40대의 평균 차량 시간 가치는 2.16 내부 비용단위/(대·틱)로 보고되었으나 순절감 방향은 불확실하다. 정지비 약 54%, 지각비 약 32%, 빈 복귀 정책을 바꾼 사례에서는 도크 대기 약 1.7배 증가가 기록되어 있다. 외부 URL 및 원시 반복 데이터: not found. 이러한 내부 관찰은 아래의 현장 모형을 시험할 이유이지 외부 검증된 수치가 아니다.

## 1. (a) 실무적 결정의 정의: 자산 수, 가용 용량, 운송 계약을 구분한다

### 1.1 실무에서 세는 차량의 종류

미국 GSA의 Vehicle Allocation Methodology(VAM)는 연방기관의 차량 수 및 종류를 임무 수요에 맞추고, 사용량이 낮더라도 임무상 필수인 차량을 따로 정당화한다. 사용 기준은 주행거리 외에 사용시간과 운행 횟수 등으로 설정할 수 있다. 정부 차량 관리의 지침이며 자동차 부품 운송 전용 표준은 아니다. 미국 에너지부 FEMP의 공식 설명과 GSA 고객 지침: https://www.energy.gov/cmei/femp/federal-fleet-requirements-resource-center-general-services-administration-vehicle ; https://www.gsa.gov/policy-regulations/policy/motor-vehicle-management-policy/motor-vehicle-policy-customer-guide .

SAP APO TP/VS의 차량 자원 문서는 운송계획에서 차량 적재 용량과 가용성을 별도의 자원 속성으로 표현하고 교대 일정으로 가용시간을 나타낸다. SAP APO 7.0의 문서이며 최신 SAP TM의 동일 기능을 보장하지 않는다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/c024732a-c275-4f8b-8870-f38d59baa62e.html

따라서 TAKT에서는 다음 자원 정의를 채택할 것을 제안한다.

| 결정 변수 | 단위 | 결정 시점 | 실제 의미 |
|---|---|---|---|
| $n$ | 트랙터 또는 일체형 트럭 대수 | 계약/실행 전 | 기본 확보 차량; 모든 차량이 항상 운행하는 것은 아님 |
| $m$ | 운전자 명수 | 실행 전/근무편성 | 운전 가능 자격·교대·휴식 별도 |
| $z$ | 트레일러·스왑바디 개수 | 실행 전 | 분리 가능 장비를 모형화하는 경우에만 |
| $r$ | 계약 예비 차량 또는 피크 슬롯 수 | 계약 전 | 필요 시 호출하되 보장된 리드타임과 비용 존재 |
| $e_t$ | 긴급 외주 차량/슬롯 | 시점 $t$의 운영 결정 | 실제 이용 비용 및 호출 가능 여부 |
| $a_t$ | 즉시 합법 배차 가능한 차량 대수 | 실시간 관측 | 유휴·가용이며 운전자, 적재 규격, 출발 위치 조건 충족 |
| $u_t$ | 실제 투입 차량 대수 | 실시간 관측 | 배차되어 이동·적하·대기 등 업무 상태 |
| $d_{g,t}$ | 거점 $g$의 이용 가능한 도크 수 | 근무표/실시간 | 차량 수와 다른 병목 자원 |

차량 수와 하루 차량 방문 건수, 운송 계약 횟수, 개별 트레일러 수를 혼동하지 않는다. 특히 트레일러 대기와 트랙터 대기를 분리하면 차량의 동일 대수 비교에 전제된 동질성이 성립하는지 확인할 수 있다. 비교 대상은 차량만 늘린 경우, 운전자만 증원한 경우, 도크 예약 개선, 경로 개선, 예비차 호출을 구분한다. [TAKT 제안] 위 표의 자원 분리는 VAM 및 SAP 차량 자원 개념을 본 시스템에 매핑한 것이다. 위 두 URL이 근거이며 대상 OEM의 자산 계약 원문은 not found.

### 1.2 정보 가용성의 계약

| 입력 종류 | 결정 시점에 사용 가능한 정보 | 사후 평가에만 쓸 정보 |
|---|---|---|
| 생산 및 발주 | 확정 call-off, BOM, 생산계획, 변경 이력, 수요 예측 | 미공개 미래 주문 및 고장 실현값 |
| 운송 | 거리표, 차종, 적재 규격, 계약 가용 대수, 운전자 교대, 운송비 | 실제 주행시간, 실제 결근·고장, 당시 미인지 교통상황 |
| 도크 | 개장 일정, 예약, 현재 큐, 현재 입고 상태 | 실제 완료시각, 장래의 미공개 도크 장애 |
| 비용·서비스 | 운송계약, 납품 시점, 시간창, 정지 손실 규칙 | 실제 생산 손실, 비용 청구서, 납품 이행 결과 |

AIAG/Odette LK03은 마지막 유효 발주 정보, ASN(사전 출하 통지) 및 계약상 지정된 출하/도착 시점으로 납품 정확도를 평가한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf (§2.1). 4flow의 자동차 LTL 사례에서는 ERP call-off 자료로 실제 실행 전에 출하를 합치는 방식이 설명된다. https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl .

[TAKT 제안] 사전 확보량 $n,r,m,z$는 사전 정보로만 선택하고, 운영 중 $e_t$ 및 배차는 해당 틱까지의 관측 정보 $\mathcal I_t$에 기반하게 한다. 평가용 시드에 들어 있는 미래 사건을 배차기에 넘기지 않는다. 공급량·차량 수·도크 예약 정책의 동시 변경은 별도의 실험 팔로 정의한다.

### 1.3 실효 운송 능력의 1차 계산

현장 데이터가 확보되면 순회/배송군 $j$의 기간 중 필요 운행 횟수 $N_j$, 평균 실제 점유시간 $h_j$ [h/운행], 차량 1대당 가용 배정시간 $A$ [h/(대·기간)]을 추정한다.

$$
W=\sum_j N_j h_j,\qquad n_{\rm workload}=\left\lceil W/A\right\rceil .
$$

$h_j$는 출발 준비, 적재, 주행, 공차 이동, 도크·게이트 대기와 하역 등 차량 점유시간을 포함한다. 운전자와 트랙터가 분리되면 각각의 시간 장부를 사용한다. 동시에 사용할 수 없는 운전자 시간, 도크 시간창, 부품별 상보성, 납기 시점, 이동 경로 때문에 이 계산은 실현 가능한 대수의 보증이 아니다. 특히 $h_j$가 $n$에 따라 바뀌면 고정 평균을 사용한 값은 하한으로도 일반적으로 보장되지 않는다. [TAKT 제안] 후보 대수의 규모를 확인하는 용도로만 사용한다. 시간 자료의 현장 측정 선례: Mahindra & Mahindra, AnyLogic Conference 2025, https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf ; 일본 3개 부처 가이드라인 https://www.meti.go.jp/press/2023/06/20230602005/20230602005-1.pdf .

## 2. (b) 표준·지침은 무엇을 정하고 무엇을 정하지 않는가

### 2.1 표준 및 실무 가이드의 적용 범위

| 기관/문서·발행연도 | 직접 확인한 범위 | 차량 규모 결정에 주는 의미 | URL |
|---|---|---|---|
| AIAG/Odette Global MMOG/LE v6 (2023년판 계열, 발행자 공동 평가 도구) | 공급망 능력 평가, 용량 계획, 위기관리, 하위 공급자 평가 전개. 라이선스 제공. | 차량을 늘리기 전에 공급자·운송사·고객의 용량 계획과 비상 계획이 연결되는지 검토. | https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now ; https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| AIAG/Odette LK03 v2.01, 2020-05 | 납품 정확도, ASN, 생산 차질 등 KPI 권고. 공개 PDF. | 생산 작지 OTIF 외에 발주/부품/시간 구간별 납품 KPI와 차질 원장 필요. | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| IATF 16949:2016, SI 3, §6.1.2.3 (2022 공개 개정집) | 공급 중단, 인력·인프라 등 위험에 대비한 계획 및 효과 시험, 변경 기록·정기 검토. | 예비차의 경제적 가치와 위기 시 공급 연속성은 별도의 판정 축. | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; 현행 SI 안내 https://www.iatfglobaloversight.org/iatf-169492016/iatf-169492016-sis/ |
| ISO 55001:2024, ISO/TC 251 | 공개 소개와 2024판 변경 설명에서 생애주기, 가치·위험·비용 관련 관리 목적과 의사결정 강조. | 차량 구매, 임차, 계속 보유, 처분의 경제적 범위를 명시. | https://www.iso.org/standard/83054.html ; https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html |
| VDI 3633 Blatt 1, 2014-12 | 물류·물류 흐름·생산 시스템 시뮬레이션의 준비, 실행 및 평가 기본 원칙(공개 초록). | 검증된 목적과 모델의 적용 범위부터 정의. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals |
| VDI 3633 Blatt 13, 2023-02 초안 | 입력 데이터·모델·실험·결과에 대한 V&V의 공개 초록. | 단순 실행 성공과 실제 규모 결정에 사용할 수 있는 타당성을 구분. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
| VDI 3633 Blatt 2, 2026-02 초안 | 발주자/수행자의 요구, 역할, 성공 판정의 명시. | 판정 계약 및 입력·출력 요구 문서화를 강화. | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-2-simulation-of-systems-in-materials-handling-logistics-and-production-requirements-documentation |
| GSA VAM / FEMP | 임무별 사용 기준과 필수 차량의 정당화 및 주기적 규모 검토. | 낮은 이용률이 곧 불필요한 차량이라는 결론을 금지. | https://www.energy.gov/cmei/femp/federal-fleet-requirements-resource-center-general-services-administration-vehicle ; https://www.gsa.gov/policy-regulations/policy/motor-vehicle-management-policy/motor-vehicle-policy-customer-guide |

VDI Blatt 2와 13은 조회한 발행자 페이지에서 초안으로 명시되어 있으므로 발행 확정 표준으로 인용하지 않았다. 최신 전문의 확정 상태 및 상세 합격 기준은 not found. IATF SI 3은 확인한 2022 공개 개정집의 해당 내용이며 현재 심사에는 최신 공식 SI/고객별 요구사항 대조가 필요하다. MMOG/LE v6 전체 감사 문항 및 OEM별 합격 목표는 not found.

ISO, IEC, SEMI, VDA, VDI, ASTM, SAE 중 이 문제에 직접 적용되어 차량의 경제적 최적 대수를 구하는 보편 산식, 특정 knee 검출기, 차량 가동률 80%/85%/90% 등의 공통 하한·상한, 예비차 비율을 정하는 표준: **not found**. 물류 시뮬레이션과 자동차 SCM에 실제로 관련된 공식 문서만 위 표에 포함하였다. 미발견을 그러한 문서가 존재하지 않는다는 증명으로 해석하지 않는다.

### 2.2 자동차 납품 정확도와 내부 작지 정시율은 다르다

[공식 권고] AIAG/Odette LK03 §2.1.3–2.1.7은 합의된 거래 시점(공급자 출하 또는 고객 도착)과 수량, 납품 시간 구간을 사용한다. 구간 시작의 미납·초과납품 여부도 고려하고, 당기 수요와 실제 납품이 모두 없는 구간은 측정 대상에서 제외한다. VMI에서는 합의한 재고 상·하한을 점검하는 방식으로 변형할 수 있다. §2.4는 생산 차질과 라인 정지를 따로 분류한다. 원문과 페이지 11 이미지 확인: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf .

[TAKT 제안: LK03 정의의 구현용 기호화] $p$는 부품 및 거래 상대 조합, $b$는 합의된 시간 구간, $Q^*_{pb}$는 유효 요구 수량, $Q_{pb}$는 합의 시점에서 실제 납품한 수량, $B_{pb}^{\rm in}$은 기초 누적 미납·초과납품의 부호 있는 잔고, $T_{pb}$는 납품시각 조건 충족 여부, $E$는 평가 대상 $(p,b)$ 집합으로 둔다.

$$
I_{pb}=1\{Q_{pb}=Q^*_{pb},\ T_{pb}=1,\ B_{pb}^{\rm in}=0\},\qquad
DA=\frac{\sum_{(p,b)\in E}I_{pb}}{|E|}.
$$

이 식은 내부에서 재현할 수 있게 단순화한 구현용 지표다. 실제 LK03의 계약 예외, 수정·분쟁 및 발주 방식별 상세 사례는 원문과 별도 대조한다. $E$가 공집합이면 NA. 시드별로 외생 발주 집합을 고정하고, 결품으로 생산 작지 자체가 사라지더라도 납품 평가의 분모를 줄이지 않는다. 납품 구간이 실행 종료를 걸쳐 있으면 완료 구간만 집계하고 별도 미평가 목록을 남기는 것이 본 연구 제안이다.

기존 프로젝트 작지 정시율은 $O=\sum_{i\in D}1\{c_i\le d_i\}/|D|$로 유지한다. $D$는 기간 중 납기가 도래하는 외생 평가 작지, $c_i$는 수량 전부가 완료된 시각, $d_i$는 납기다. 이 정의와 LK03의 납품 정확도는 분자·분모·측정점이 모두 다를 수 있다. 기존 OTIF를 바꾸어 과거 기준판과의 비교를 깨지 않고, DA를 추가 보조 KPI로 채택한다. 사용자 내부 정의 및 위 LK03 근거에 따른 제안.

### 2.3 생산 손실과 경제적 보상 장부는 별도

LK03의 생산 차질 분류와 IATF 비상계획은 생산에 대한 영향을 측정하고 관리할 근거를 제공하지만 모든 공장에 공통적인 시간당 화폐 손실 단가를 주지는 않는다. 확인한 공개 문서에서 시간당 자동차 라인 정지 비용, SKU별 납품 지각료, 긴급 운송 시 계약 배상 비율: not found. 출처: https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf .

[TAKT 제안] 정지 시간, 회복 생산 가능 수량, 실제 유실 수량, 초과근무 복구비, 고객 배상액을 분리하고 합산 규칙을 계약화한다. 같은 정지의 손실을 생산 마진 손실·지각 페널티·정지시간 단가에 중복 반영하는 경우를 감사한다. 서로 다른 경제 손실이면 합산할 수 있으나 인과가 같다는 이유만으로 자동 합산하지 않는다. 종료 미완료 작지 지각비는 기존 일반 보고서의 발생주의 보정식을 적용한 보조 원장을 필수로 만든다. 근거: 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md 및 위 LK03 분류. 외부 OEM의 실제 정지비 데이터가 없으므로 우리 내부 단가를 외부 사실로 승인하지 않는다.

## 3. 현장의 한계 원가 계산: 거리·시간·차량 일수를 분리

### 3.1 CNR의 trinôme 방식

프랑스 도로운송 경제 관측기관 Comité national routier(CNR)의 공개 원가 표는 유상 운송의 운행 비용을 세 가지 항으로 계산한다. (CNR, Enquête longue distance 2025, 2026-06 발행, p.29 및 Annexe 2). https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf ; 지역 운송 공개 계산표 https://www.cnr.fr/espace-standard/3?page=2 .

$$
C_{\rm trip}=CK\cdot D+CC\cdot H_{\rm service}+CJ\cdot J_{\rm vehicle}+C_{\rm other}
$$

| 기호 | 단위 | 원가 대응 |
|---|---|---|
| $CK$ | EUR/km | 모든 귀속 주행 거리의 단가(공차 포함). 통행료 포함/미포함 정의 고정 |
| $D$ | km | 적재 거리+접근 공차+복귀 공차 |
| $CC$ | EUR/h | 운전자 업무 시간의 단가 |
| $H_{\rm service}$ | h | 운전 및 기타 업무 시간을 포함한 서비스 시간 |
| $CJ$ | EUR/운영일 | 차량 보유·구조 비용의 운영일 배분 |
| $J_{\rm vehicle}$ | 일 | 해당 운송에 배정된 차량 일수 |
| $C_{\rm other}$ | EUR | 기존 단가에 없는 기타 비용 |

CNR의 원가 산식은 가격 견적·평균 운영 원가를 계산하는 방식이다. 그것을 그대로 신규 차량을 구매할 때의 증분 현금흐름으로 간주하면 안 된다. 간접비가 단기적으로 증가하지 않거나 계약이 월/연 단위 고정이면 $CJ$의 일부는 한계비용이 아니다. 반대로 예비차 계약료는 실제 운행 횟수가 0이어도 발생할 수 있다. 아래 경제 산식은 이러한 차이를 반영하는 자체 제안이다.

### 3.2 공개 비용 수치와 이전 조건

| 운송 조건 | 주행 단가 | 시간 단가 | 일 단가 | 연간 원가 | 자료 |
|---|---:|---:|---:|---:|---|
| 프랑스 지역 디젤 연결차량, 2024-12 조건(실제로 열어 본 시점의 표) | 0.571 EUR/km | 23.60 EUR/h | 214.89 EUR/일 | 153,932 EUR | https://www.cnr.fr/espace-standard/3?page=2 |
| 프랑스 장거리 디젤 연결차량, 2025-12 조건 | 0.572 EUR/km(통행료 포함), 0.474 EUR/km(제외) | 28.23 EUR/h | 216.07 EUR/일 | 170,802 EUR | CNR 2025 조사, p.29 https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf |
| 독일 40t 국제 장거리, 2021 조건 | 1.24 EUR/km(완전원가) | 별도 시간단가는 여기서 not found | not found | not found | CNR, 2023-06 공개 https://www.cnr.fr/en/german-road-freight-transport-sector-2021 |
| 체코 국제 장거리, 2019 조건 | 0.85 EUR/km(간접비 제외) | 운전자 13.36 EUR/h | not found | 122,400 EUR(간접비 제외) | CNR 공개 국가표 https://www.cnr.fr/en/detail-pays/34?page=0 |

CNR의 지역 운송 정의는 운전자가 매일 거주지에 복귀 가능한 형태의 운송이며 최대 44t 연결차량의 조건이다. 프랑스 지역 기준은 URL의 동적 갱신 때문에 검색 발췌에는 2025-12 값도 표시되었으나 이 표에서는 열어 확인한 2024-12 판만 사용했다. 체코 2023 조건의 더 최신 보고서(2026-06 공개)는 목록에서 발견했지만 그 수치를 확인하지 못했다: not found. 목록 https://www.cnr.fr/en/publications . 독일·체코의 장거리 단가를 Leipzig/Mladá Boleslav의 단거리 순회 운송 원가로 직접 대입하지 않는다. $CK$와 전체 EUR/km의 합산은 이중계산이다.

프랑스 장거리 2025 표의 운영 조건: 연간 106,080 km, 223.5 운영일, 평균 주행속도 66.1 km/h, 적재 주행 거리 비율 85.4%, 적재 상태에서의 적재율 88.0%, 적재+하역 1쌍의 대기시간 3.09 h, 트랙터당 세미트레일러 1.46대, 평균 소비 29.6 L/100 km. 이는 조사에서 보고한 특정 차량군 평균이며 각 변수의 독립적인 분포나 특정 OEM 노선의 값은 아니다. 출처: CNR 2025 조사 p.29, 위 PDF. 각 수치의 TAKT 보정 허용오차와 표준편차: not found.

### 3.3 실제 원가 예시와 30초 틱 단위 변환

CNR의 같은 보고서 Annexe 2, 예제 1a는 300 km 수송, 귀속 공차 50 km, 운전 4.7 h, 상하차 3 h, 서비스 7.7 h, 차량 배정 0.77일, 실제 통행료 12 EUR인 사례를 든다.

$$
350(0.474)+7.7(28.23)+0.77(216.07)+12
=561.6429\ {\rm EUR}.
$$

반올림하면 561.64 EUR(원문 값), 약 1.605 EUR/전체 km. 해당 조사 평균 완전원가 1.6101 EUR/km와 비교된다. 이 값은 CNR의 설명용 사례 계산이지 TAKT 운송 실측이나 자동차 업체의 계약 견적이 아니다. 출처: https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf (Annexe 2).

[TAKT 제안] 틱 30초이면 120틱/h이다. 프랑스 장거리 사례의 운전자 시간단가를 산술적으로 환산하면 $28.23/120=0.23525$ EUR/유급 서비스 틱이다. 모든 달력 틱에 자동 부과해서는 안 된다. 시간·거리·일 비용의 세 분모를 통일하고 다음과 같이 화폐→내부 CU 환산 계수를 별도로 설정해야 한다.

$$
C_{\rm truck,s}(n)=\rho\{F_H(n)+CK\,D_s(n)+CC\,h_s(n)+A_s(n)\}
$$

$\rho$ [CU/EUR]는 승인된 환산 계수, $F_H$ [EUR/실행]는 차량 계약·보유비 등 기간 귀속 고정비, $D_s$ [km] 전체 차량 주행거리, $h_s$ [h] 유급 운전자 시간, $A_s$ [EUR] 나머지 비용이다. $F_H$에 배정 일수 원가를 포함시킬 때 $CJ$ 항은 재부과하지 않는다. 월 급여를 이미 고정비에 넣었다면 $CC$는 중복 인건비를 제외하거나 초과근무의 증분단가로 사용한다. 연간 배정 일수와 달력 일수의 분모를 혼합하지 않는다. 우리 $\rho$, 실제 급여, 노선별 계약 원가: **not found**. 위 외부 자료는 경제성 민감도 시험과 장부 누락 검사용이지 즉시 채택 값이 아니다.

### 3.4 실제 견적의 한계비용과 짝차이

차량 1대를 사전 확보할 때 추가 월 임차료, 보험·운전자 계약, 해지 가능일, 가동 시 거리·시간 비용 및 예비차의 서비스 계약을 확인한다. 상용 경로 최적화의 고정비는 흔히 *사용한* 차량의 고정비로 표현되므로 *확보한* 차량의 고정비와 차이가 있을 수 있다. Google Route Optimization API의 공식 정의: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel .

[TAKT 제안] $L_s(n)$은 정지비 및 보정 지각비, $K_s(n)$은 차량·외주·재고 등 그 밖의 비용, $C_s(n)=L_s(n)+K_s(n)$, 모두 CU/실행으로 정의한다. 시드별 추가 한 대의 순절감은

$$
G_s(n)=\underbrace{L_s(n)-L_s(n+1)}_{B_s(n)}
-\underbrace{[K_s(n+1)-K_s(n)]}_{M_s(n)} .
$$

$\overline G=R^{-1}\sum_sG_s$. 이는 정의에 의한 항등식이며 기존 일반 보고서에서 이미 다룬다. 이번 관점의 차이는 $M_s$의 계약 원가와 변동 원가를 서로 분리하고, 외주 절감과 도크·재고 비용을 포함시킨다는 것이다. 필요하면 차량 계약에 대한 손익분기 가격을 보고한다. $K_s(n)=fn+V_s(n)$이고 $f$가 1대당 계약 비용(CU/실행)이면

$$
f_{\rm break}(n)=\overline{L_s(n)-L_s(n+1)}-\overline{V_s(n+1)-V_s(n)} .
$$

계약 견적의 추가 비용 $f$가 이보다 작을 때 평균 비용 기준으로 추가가 유리하다(서비스·법규 제약 별도). 이미 보유한 유휴 차량을 단기 투입할 때는 회피 가능한 비용만 적용하고, 장기 구매는 추가 투자와 처분/잔존가치를 포함하는 다른 의사결정으로 기록한다. 원가 분류 근거: CNR 위 자료 및 ISO 55001 https://www.iso.org/standard/83054.html . 짝추정의 일반 근거는 기존 원문으로 넘긴다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md .

## 4. 현장의 무릎점: 차량 부족과 다음 병목의 분리

### 4.1 무릎 검출 알고리즘의 실제 채택 여부

검토한 MMOG/LE, LK03, ISO 55001 공개 범위, VDI 3633 공개 초록, SAP, Google Route Optimization, AnyLogic, FlexSim 문서에서 자동차 인바운드 고정 차량 대수를 Kneedle 또는 특정 곡률 기반 무릎 알고리즘으로 결정하도록 규정한 직접 증거: **not found**. 학술 알고리즘 및 그 변형은 기존 일반 보고서에 상세히 정리되어 있다. 이번 관점은 이것을 대체하지 않는다.

현장 근거는 오히려 병목 자원별 측정과 운영 변경의 가치에 있다. Mahindra의 도크 예약 사례는 도크별 이용률 불균형을, 4flow 사례는 소량 발주가 적재율을 떨어뜨리는 문제를 다룬다. 출처: https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf ; https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl .

### 4.2 추가 계측 정의

[TAKT 제안] $t_{\rm in}$, $t_{\rm dock,in}$, $t_{\rm dock,out}$, $t_{\rm out}$은 게이트 입장, 도크 진입, 도크 이탈, 시설 출차 틱. 도크 서비스가 실제 시작·종료한 시각은 별도 이벤트로 남긴다.

$$
TAT=(t_{\rm out}-t_{\rm in})/120\quad[{\rm h}],
$$

$$
W_{\rm site}=TAT-H_{\rm service,site}-H_{\rm rest,site}\quad[{\rm h}].
$$

$W_{\rm site}$는 시설 내 비서비스·비휴식 시간을 모두 포함하는 내부 대기 지표다. 시설 내 이동을 서비스 또는 별도 상태로 분류하고 도크 대기, 게이트 대기, 사전 도착 대기를 나눈다. 일본의 2023 지침의 화주 귀책 대기시간은 이보다 좁은 정의일 수 있으므로 동일 KPI라고 부르지 않는다. https://www.meti.go.jp/press/2023/06/20230602005/20230602005-1.pdf .

$$
U_{\rm dock,g}=\frac{\text{도크 }g\text{의 점유시간 합}}{\text{도크 }g\text{의 개장시간 합}},\qquad
P_{\rm empty}=\frac{D_{\rm empty}}{D_{\rm loaded}+D_{\rm empty}} .
$$

$U$와 $P$는 무차원 비율. 도크별 평균 외에 시간창별 p50/p90/p95 및 최대 큐 길이를 저장한다(분위수는 본 연구 제안, 공식 공통 임계값 아님). $P_{\rm empty}$는 거리 기준이며 공차 주행시간 비율과 별개다. Eurostat 도로 화물 통계의 차량-km 분모 참고: https://ec.europa.eu/eurostat/web/transport/information-data/road-transport .

실행별 차량·틱 상태를 운행(적재/공차), 상하차, 도크·게이트 대기, 가용 유휴, 법정 휴식, 정비, 운전자 미배정으로 상호배타 분류한다. 재고 결품 중에도 가용 유휴차가 많은 경우 배차/공급자 문제를, 도크 대기가 급증하면 도크 예약 또는 처리능력을 의심한다. 진단 후보이지 관측만으로 원인을 확정하는 것이 아니다.

| 관찰되는 곡선(가설) | 현장 확인할 원인 | 다음 실험 |
|---|---|---|
| 차량 추가로 정지비가 급감하며 배차 대기가 줄어듦 | 차량/운전자 부족 | 차량 1대와 운전자 교대만의 효과 비교 |
| 정지비 개선 둔화와 도크 큐 증가 | 도크 병목 전이 | 같은 대수에서 예약 평준화 또는 도크 용량 대조 |
| 공차 거리 비율이 높고 이용시간은 높음 | 복귀·노선 통합 비효율 | 빈 복귀 제거 및 순회 재구성 대조 |
| 가용 유휴차 존재, 동시에 결품 지속 | 부품 상보성, 잘못된 배차 우선순위, 공급자 미출하 | 동일 대수·다른 배차 정책 및 공급 상태 원인별 분석 |
| 정상 시 저이용 예비차가 장애 시 손실 방지 | 정상 이용률만으로 평가하면 위험 누락 | 비상 공급 시험과 예비차 호출 계약 비교 |

위 표는 관측 후 반사실 실험으로 확인할 가설이며 현장 보편 인과법칙은 아니다. 근거: Mahindra 사례(상기 URL), IATF 비상계획 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf , VAM https://www.energy.gov/cmei/femp/federal-fleet-requirements-resource-center-general-services-administration-vehicle .

[TAKT 제안] 실무적인 포화 후보는 $B(n)$ 및 그 신뢰구간, 도크 대기와 부족 손실 변화, 계약 손익분기 가격을 같이 표시한다. 기존 일반 조사의 knee를 계산해도 경제적 최적 대수와 혼동하지 않는다. 임계 개선폭 $\delta_L$ [CU/실행]과 측정 가능한 최소 서비스 개선폭을 사전 고정한 경우, 다음 한 대의 이득이 그 이하인지 짝비교한다. 추정치가 불확실하면 보류하며, 인접 대수 한 구간만 포화라고 전체 범위를 잘라내지 않는다. 특정 $\delta_L$ 및 보편 이용률 기준: not found.

## 5. 확률적 차량 규모: 기본차 + 유연한 피크 대응

### 5.1 비상 공급 체계의 공식 근거

IATF의 비상 계획 SI 3은 공급 중단·인력 부족·인프라 장애 등의 위험과 계획 효과의 정기 시험을 명시한다. 공개 FAQ 29에는 대체 공급/계약 서비스/안전 재고와 같은 대안을 위험에 맞게 검토하는 설명이 있다. 출처: IATF 16949:2016 SI 공개 개정집(2022) https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; FAQ 공개 개정집(2022) https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-FAQs_May-2022.pdf . 이것은 일정 비율의 예비 차량을 규정한 것이 아니다.

GSA VAM의 핵심 임무 차량 예외와 ISO 55001의 위험 관리는 평균 사용량만으로 예비 용량을 없애는 판단을 피할 근거가 된다. https://www.gsa.gov/policy-regulations/policy/motor-vehicle-management-policy/motor-vehicle-policy-customer-guide ; https://www.iso.org/standard/83054.html .

### 5.2 계약 가능한 모델의 구현

[TAKT 제안: 현장 계약형 2단계 모형] 기본 확보 차량 $n$, 별도 계약 예비 슬롯 $r$에 대해 $F_H(n)$ 및 $R_H(r)$ [CU/실행]을 실행 전에 부담한다. $e_t$는 시점 $t$의 예비 호출 수, $o_t$는 그 밖의 spot/긴급 운송, $k^e_t,k^o_t$는 해당 호출의 증분비용 [CU/호출]이다.

$$
J(n,r,\pi)=F_H(n)+R_H(r)+
E_{\xi}\left[L_{\rm stop}+L_{\rm late,accrued}
+V_{\rm truck}+I_{\rm inv}
+\sum_t(k^e_t e_t+k^o_t o_t)\right].
$$

$\pi$는 실시간 배차/호출 규칙. 외주 운송비가 정액에 포함되면 중복 가산하지 않는다. 예비 슬롯은 계약된 최대 동시 사용 수로 정의하며, 각 호출의 도착 지연 $\ell_e$ [틱], 점유 기간 $\tau_e$ [틱] 및 동시 사용수 제약을 둔다. $0\le e_t$이고 시각 $t$에서 활성 상태인 예비차 총수 $\le r$. 외주 요청과 실제 확보는 다를 수 있다. 운전자, 도크, 규격, 예약 시간창을 검사하며 고객 차질을 서비스 제약으로 별도 관리한다.

간단한 외주 계약의 손익분기 모델: 각 시나리오의 필요 차량 수 $N_s$가 외부에서 동일하게 주어진다는 강한 가정하에

$$
J_{\rm short}(n)=fn+\frac{p}{R}\sum_{s=1}^{R}(N_s-n)_+ .
$$

$f$는 1대 기간 확보 비용, $p$는 부족 1대에 해당하는 기간 대체비용(단위 일치), $N_s$는 시나리오별 필요 대수. 추가 1대 순절감은 $p\widehat P(N_s>n)-f$. $0<f<p$이고 부족량에 선형 대체비용이 붙는 경우 $P(N>n)\le f/p$가 되는 첫 정수 대수가 경제 후보이다. 자체 유도한 특수 사례이며 실제 현장은 트럭 도착시각·적재·도크와 차질 비용의 비선형성이 있으므로 $N_s$가 외생·고정이라는 조건이 틀리면 적용하지 않는다. 기존 일반 보고서의 필요 대수 분위수와 확률계획이 일반 방법이며, 이번에는 견적 가능한 예비 계약의 특수 해석으로만 추가했다. 실제 OEM별 $f,p,r,\ell_e$ 및 외주 수락 확률: **not found**. 근거는 위 IATF, ISO, VAM 및 기존 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md 이다.

### 5.3 서비스 수준과 검증

[TAKT 제안] 특정 기간의 계약상 서비스 충족을 $S_s=1\{O_s\ge O_{\min},DA_s\ge DA_{\min},\ \text{법규·안전 조건 충족}\}$로 정의한다. 비상 시나리오에서는 복구 시간, 신규 blocked 작지, 생산 손실 등의 별도 조건을 추가한다. $\hat p=R^{-1}\sum_sS_s$는 독립 시드의 계약 충족률이며 전체 작지의 OTIF와 다른 분모다. $p_{\min}$의 하한은 판정 계약에서 정하고, 기존 보고서의 이항 신뢰구간으로 검증한다. $O_{\min},DA_{\min},p_{\min}$, 허용 정지 시간과 예비율: not found. 업계 공통 숫자를 임의로 채우지 않는다. 출처: LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; IATF SI 3 위 URL; 통계 계산은 기존 일반 보고서 참조.

## 6. (c) 현장의 수치와 산업 사례 — 무엇을 전이할 수 있는가

### 6.1 산업 집계와 정부 지침

| 기관·연도·문서 | 공개된 실제 값/권고 | 전이 조건과 금지사항 | URL |
|---|---|---|---|
| Eurostat, Statistics Explained, 2026-09(2025 관측) | EU 전체 화물차 vehicle-km 중 공차 21.8%. | 거리 분모만 일치시켜 외부 비교. 자동차 부품 전용·순회별 공차율은 not found. | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1832606267778350 |
| Eurostat, 2024 관측(2025/2026 공개자료) | EU 전체 21.6%, 국내 운송 25.8%, 국제 12.6% 공차 차량-km. | 국가·수송 형태 차이를 반영. TAKT의 빈 복귀 시간 24.56%와 직접 비교 금지. | https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1340050819735328 |
| 일본 경제산업성·농림수산성·국토교통성, 2023-06 지침 | 화주 관련 대기와 상하차 등 합계 2시간 이내, 달성 시 1시간 이내 추가 단축 노력 목표. | 30초 틱에서 240틱/120틱. 현장 개선 목표이지 세계 공통 법정 도크 대기 또는 확률분포 아님. | https://www.meti.go.jp/press/2023/06/20230602005/20230602005-1.pdf |
| 일본 METI, 2026-07-10 공개(2025년도 조사) | 1운행 평균 구속시간 10h 13min, 대기·하역 등 2h 2min. 직전 조사 대비 대기·하역 등 1h 16min 감소. | 일본 조사 집계, Mikawa 특정 자동차 운송 노선 표본 아님. 검색 발췌만 확인, 상세 모집단/분포는 not found. | https://www.meti.go.jp/policy/economy/distribution/bukkoho-survey.html |
| American Transportation Research Institute(ATRI), 2024-09-10 발표, 2023년 조사 | 고객 시설 2h 초과 detention: 보고된 정차의 39.3%; 연간 운전자당 117–209h(업종별). | 미국 전체 해당 운송 업종의 보고값. Spartanburg 자동차 도크나 모든 방문의 분포 아님. 2h 이하 대기와 동일시 금지. | https://truckingresearch.org/2024/09/new-research-documents-substantial-financial-and-safety-impacts-from-truck-driver-detention/ |
| CNR, 2025 장거리 조사(2026-06 발행) | 적재+하역 한 쌍 관련 대기 3.09h, 적재 주행 85.4%, 적재 주행 중 적재율 88.0%. | 프랑스 장거리 운송 평균. 적재율 분모와 차량 가용시간 분모를 혼용하지 않음. | https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf |

2023 일본 지침의 1h·2h 기준을 현장 개선 시나리오에 쓰는 것은 근거가 있지만, 대기/하역의 합계인지 대기만인지 분리하지 않고 트럭 정지시간으로 넣으면 잘못이다. 자동차 업체 실제 대기시간 분포를 아직 구하지 못했으므로 집계 수치를 평균으로 고정하여 분포를 만들어내지 않는다.

### 6.2 자동차 OEM 및 공급사 사례

| 사례, 발표자/연도/발행처 | 현장 조치 및 보고 수치 | TAKT에서 시험할 것 / 한계 | URL |
|---|---|---|---|
| Toyota Motor Corporation, FY2024 2분기 IR 발표 자료(2023), Examples of Logistics Efforts | 기사 자료의 도식에서 복잡한 경로/낮은 적재율을 밀크런 경로 단순화와 공동 운송으로 개선. | 동일 대수에서 노선 통합·적재율 개선. Mikawa 최적 대수·효과량·시드별 데이터 not found. | https://global.toyota/pages/global_toyota/ir/financial-results/2024_2q_presentation2_en.pdf |
| Škoda Auto, Škoda Mobil 06/2025 | Mladá Boleslav의 새 통합 물류센터 125,000 m²; 중앙 차량 적재 최대 50대 동시 처리 및 반환용 포장 물류 통합. 연 75,000대 처리라는 포장 팀 수치도 별도 제시. | 게이트/시설 처리 능력과 보유 차량 대수 구별. 완성차·반환 포장 처리 시설 수치를 부품 인바운드 도크 전체의 보정값으로 사용하지 않음. 검색 발췌 확인. | https://www.skodamobil.cz/en/06-2025-en/diversity-mesic-hrdosti |
| BMW Group, 2026-07-24 기업 공식 뉴스 | Leipzig/Regensburg 부품 운반에 전기 트럭을 활용하고 긴 경로 기술도 시험. | 차량 유형·충전·노선이 다른 경우 동질적 디젤 대수 모형의 적용 범위를 분리. 최적 대수 및 경제 효과 not found. | https://www.bmwgroup.com/en/news/general/2026/new-electric-trucks.html |
| Magna / 4flow, 기업 성공사례(게시연도 not found) | 제조 수요 변동에 맞춘 iTMS, 공급자·운송사 순차 통합, 운송비·배송 건수·도로 차량 감소 보고. | 단계적 도입과 배차 수요 연결 시험. 대수 감소량 및 실험 원시값 not found. | https://www.4flow.com/success-stories/magna |
| 4flow TORO / 익명 자동차 OEM, 벤더 사례(연도 not found) | 약 3,000 pickup 지점, 700개 이상 공급자, 주 5회 출하 조건에서 ERP 발주 조기 통합. 운송비 약 17% 이상 감소, 평균 배송 물량 74% 증가 보고. | 적재/발주 통합을 고정 대수에서 시험. 비용 절감은 총 생산비가 아니라 운송비. 통합으로 생기는 선행재고 비용·납품 품질을 함께 검토. 원자료/독립 감사 not found. | https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl |
| Mahindra & Mahindra, AnyLogic Conference 2025, 공개 발표 슬라이드(개별 발표자명 not found) | 한 달 VTS 자료로 도크 편중을 분석하고 트럭 일정 평준화. 자재 가용성 약 10% 개선, 평균 대기 약 30% 감소, 도크 이용률 간 표준편차 약 20% 감소를 발표. | 현장 시각 기록(입장·도크·출차), 도크 대기 분포 및 자재 가용성 시험. 상대/절대 정의, 표본 분산, 고정 차량 수, 인과 식별, 공개 전체 원자료 not found. | https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf |

Mahindra 발표의 한 달 모델 출력 도표에서 일부 도크의 높은/낮은 이용률이 따로 확인된다. 예컨대 3번 0.82, 15번 0.65, 16번 0.04라는 수치는 슬라이드에 나타난 모델 결과이며 권장 이용률이 아니다. 도크 단위 시각 원장과 부하 편차를 함께 내는 방식은 직접 재현할 가치가 있다. 출처: 같은 Mahindra 발표의 Output 및 Results 절. 도표 이미지 조회는 실패했으므로 텍스트와 추출된 표를 사용했다.

4flow의 사례 및 Mahindra 발표는 기업/벤더 자체 보고이다. 사전-사후 수치가 있다고 해서 통제된 동일 시드 대수 증분 실험은 아니다. 서로 다른 운송 형태·분모의 10%, 17%, 30%, 74%를 하나의 기대 절감 범위로 묶으면 안 된다. 실제 BMW Spartanburg/Hyundai Asan을 포함한 5개 모형 참조 지역 전체의 비교 가능한 트럭별 계약 단가, 차량 규모 반응 곡선, 긴급 운송 빈도, 정지·지각 손실 및 독립 검증 데이터는 **not found**.

### 6.3 별도 산업의 포화 진단 사례(전이 제한)

AnyLogic의 Amazon truck yard 사례는 140개 이상 일정 시나리오 검토 및 약 95% 도크 이용률을 해당 시설의 위험 영역으로 보고한다. 이는 전자상거래 물류센터의 사례로 자동차 부품 도크의 표준은 아니다. 차량 또는 도크의 정수 자원에 대한 민감도 시험의 참고로만 사용한다. https://www.anylogic.com/resources/case-studies/simulation-for-transportation-network-optimization-via-truck-yard-revision/ .

AnyLogic의 국제 트럭 제조사 운송 사례는 70대 트럭을 16대 트랙터, 13개 스왑바디, 80개 트레일러로 대체할 수 있다는 모델 결과를 보고한다. 단순 차량 감소가 아니라 기술 및 장비 구성 자체의 변화이며, 공개 검색 발췌는 9배 원가 감소와 한 교대 내 납품을 함께 보고하지만 원문 열기에서 403이 발생했다. 실제 현장 도입 결과 및 원자료는 not found. 따라서 이 수치를 TAKT의 절감 목표로 사용하지 않는다. https://www.anylogic.com/resources/case-studies/transportation-optimization-with-anylogic-software-for-international-truck-manufacturer/ .

## 7. (d) 벤더 기능·공개 구현·데이터와 접근 조건

### 7.1 실제 벤더 최적화의 목적 함수

Google Maps Platform Route Optimization API의 REST ShipmentModel 문서는 차량별 fixedCost, costPerHour, costPerTraveledHour, costPerKilometer, 용량과 시간창, 휴식 제약, 미수행 배송 패널티 및 maxActiveVehicles를 정의한다. 출처: https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://developers.google.com/maps/documentation/route-optimization/concepts/costs .

[문서 정의를 기호화한 모델] 전역 기간 비용 등을 사용하지 않는 경우

$$
J_{\rm routing}=\sum_v(f_v y_v+a_v h_v+b_v h_v^{\rm drive}+c_v d_v)
+\sum_j p_j(1-z_j).
$$

$y_v$는 차량 사용 여부, $z_j$는 배송 수행 여부; $f_v$는 사용 차량당 비용, $h_v$는 총 경로 시간[h], $h_v^{\rm drive}$는 주행 시간[h], $d_v$는 거리[km], $a_v,b_v,c_v,p_j$는 각각 CU/h, CU/h, CU/km, CU/미수행 배송의 입력값이다. 비용은 같은 단위로 공급하고 의무 배송은 건너뛰지 못하도록 해야 한다.

실무상 중요한 차이: 위 $f_v$는 사용한 차량에 대응하는 비용이며, 보유/장기 계약 차량 $n$의 사전 확보비 $F_H(n)$을 자동 계산하는 것은 아니다. 미수행 배송의 1회 penalty 역시 TAKT의 완료 지연 수량×시간, 생산의 다단계 결품 비용과 동일하지 않다. 따라서 정적 경로 최적화는 한 시점의 알려진 수요에 대한 독립 비교기로 적합하지만, TAKT의 미래 생산·소비·외주를 모두 포함한 장부의 대체물은 아니다. maxActiveVehicles는 활성 차량 상한 설정으로 사용하고, 운전자 근무·휴식, 다차량 공통 도크 등은 별도 확인한다. 근거 위 REST 문서.

### 7.2 확률적 시뮬레이션 벤더의 시험 기능

| 제품 | 공개 확인 기능 | 제한 및 활용 | URL |
|---|---|---|---|
| AnyLogic Parameter Variation | 변수 범위의 반복 실행, 고정 반복 또는 최소/최대·정밀도를 사용하는 변동 반복 | 차량 정수 범위 전수 실행과 시나리오 탐색. 자동 정밀도 도달만으로 여러 대수 비교의 가족 단위 오류 제어나 독립 최종 검증을 보장하지 않음. | https://anylogic.help/anylogic/experiments/parameter-variation.html |
| AnyLogic Optimization / OptQuest | 확률적 목표에서 반복 평균으로 평가하고 반복 예산을 설정. | 후보 탐색 기능과 통계적 채택 판단을 분리. 제품 문서 일부는 403, 공개 검색 발췌 확인. | https://anylogic.help/anylogic/experiments/optimization.html |
| FlexSim Experimenter, 19.2 문서 | 모든 시나리오에서 같은 반복 난수 스트림 세트를 재사용하는 방식 설명. 예시 5개 시나리오×30 반복. | 이는 CRN 실무 구현의 명시적 사례이지 30회가 충분하다는 기준은 아니다. 레거시 링크 직접 열기는 안내 페이지로 전환되어 검색에 노출된 문서 본문으로 확인. | https://docs.flexsim.com/en/19.2/GettingData/AdvancedDataGathering/KeyConceptsExperiments/KeyConceptsExperiments.html |
| SAP S/4HANA 2023 TM VSR | 차량 자원 고정비 설정의 명칭 및 다중 자원/장비 유형 처리 변경. | 벤더 버전별 고정비 의미를 확인해야 함. 오래된 예제를 최신 구현에 그대로 적용하지 않음. | https://help.sap.com/docs/PRODUCTS/f5d3e1005efd4e86acf9a65abf428082/85467b75f0274076a7a45a6aad786ca2.html?locale=en-US&version=2023.000 |

정확히 동일한 숫자의 seed를 넣었다고 내생적 사건 순서가 달라져도 외생 주문이 같아진다는 보장은 없으므로 TAKT는 외생 사건 목록과 해시를 별도 기록한다. 기존 보고서의 CRN 검증을 유지한다. 상용 제품의 실제 내부 알고리즘, 자동차 고객별 최적화 설정 및 반복 수: not found. 벤더가 제시한 일반 confidence UI는 수학적인 순위선택 보증이나 외부 타당성 검증을 대신하지 않는다.

### 7.3 공개 데이터와 구현 후보

| 자료 | 접근·사용 조건 | 어떤 시험에 사용 가능한가 |
|---|---|---|
| CNR 국가별 원가 및 운송 형태별 계산표 | 웹/PDF 공개 열람, XLS/CSV·원가 시뮬레이터 등의 링크 제공. API 및 개별 자료 재배포 조건은 별도 확인, 자유 재배포 라이선스 not found. https://www.cnr.fr/en/publications ; https://www.cnr.fr/espace-standard/3?page=2 | CK, CC, CJ의 비용 구조·공차 포함·운송 형태별 민감도; 실제 OEM 계약서 대체 불가 |
| Eurostat road_go_ta_dc, road_go_ta_tott | 공개 Data Browser 및 DOI. EU 데이터는 출처 표시 등 재사용 조건 준수, 예외·수정 표시 확인. https://ec.europa.eu/eurostat/databrowser/view/ROAD_GO_TA_DC/default/table?category=road.road_go.road_go_tot&lang=en ; https://ec.europa.eu/eurostat/databrowser/view/road_go_ta_tott__custom_17914745/default/table ; https://ec.europa.eu/eurostat/help/copyright-notice | 공차 vehicle-km, 국가별 운송 형태, 거리 구간 검증. 도크 대기·작지 자료 없음 |
| 미국 BTS/Census 2021 VIUS | Public Use File 및 방법론 공개. 2022 조사에서 2021 운행 특성을 질문; 약 150,000대 표본, 약 68,000 완료 응답. 자료별 재배포 조건은 확인 필요. https://www.bts.gov/vius ; https://www.bts.gov/newsroom/vius-summary-statistics-report | Spartanburg 판과 관련된 미국 차급·연간 마일리지·운용 특성 집계 비교. 특정 OEM의 배송·납기 쌍은 없음 |
| AIAG/Odette LK03 | 공식 PDF 공개 열람 및 다운로드 경로(저작권 표기). 자유 재배포 라이선스 not found. https://www.odette.org/resources/key-performance-indicators-for-automotive-supply-chain-management ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf | 부품별 납품 KPI 및 예외 처리의 테스트 명세 |
| Google OR-Tools | 오픈소스 Apache-2.0. https://github.com/google/or-tools/blob/stable/LICENSE ; https://developers.google.com/optimization/routing ; https://developers.google.com/optimization/routing/vrptw | 알려진 수요·시간창·적재량을 고정한 정적 경로 독립 비교. 생산과 도크를 가진 확률 장부는 별도 구현 |
| Google Route Optimization API | 상용 API, 프로젝트 과금 활성화 및 인증 필요, shipment 단위 SKU 과금. https://developers.google.com/maps/documentation/route-optimization/usage-and-billing | 오프라인 OR-Tools와 동일한 알려진 발주 스냅샷의 경로·비용 비교(선택적). 데이터 외부 전송 허가 및 예산 없으면 사용하지 않음 |
| AnyLogic / FlexSim / SAP / 4flow | 공개 설명 문서 및 사례. 상용 라이선스 조건·자동차 고객 모델 원본·시드 데이터의 공개 접근 not found. 위 §6–7의 제품 URL 참조. | 인터페이스·계측·시나리오 계획의 참고, 코드/데이터를 복제하거나 동일 결과라고 인증하지 않음 |

기존 조사에서 사용한 Solomon/MOPTA/SimOpt/PyVRP/kneed는 반복하지 않았다. 이번 신규 구현 후보 OR-Tools는 일정 스냅샷에 대한 비교기이고 실제로 설치·실행하지 않았다. 외부 자료를 다운로드·정규화·해시하여 공개 데이터 묶음을 만들지도 않았다. 대상 자동차 인바운드의 동일 시드·차량별 전체 실험 데이터와 실물 장비/계약을 함께 제공하는 공개 벤치마크: not found.

## 8. (e) TAKT 재현 시험 — 현장식 용량 정당화와 반증

이 절은 위 공식 지침·실무 사례에 근거한 자체 시험 설계다. VDI 3633 Blatt 1 및 13 초안의 적용 타당성 검토, VAM의 임무 기준, CNR의 비용 분모, LK03의 평가 단위, IATF의 비상 시험 및 FlexSim/AnyLogic의 반복 설정을 조합한다. 인용 URL: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation ; https://www.energy.gov/cmei/femp/federal-fleet-requirements-resource-center-general-services-administration-vehicle ; https://www.cnr.fr/espace-standard/3?page=2 ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://anylogic.help/anylogic/experiments/parameter-variation.html .

### 8.1 기준판 및 사전 등록

기존 일반 보고서의 29대 Leipzig 기준판, 24–40대 정수 후보, 파일럿 15 시드를 그대로 비교용으로 활용하되 실제 가용 범위와 정책 설정 확인 후 동결한다. 24–40 및 15는 사용자 승인된 최적 범위나 반복 수가 아니다. 최초 단계에서는 차량 규격, 기사 배정, 도크, 초기 재고, 정책, 시간창 및 외생 시나리오를 동일하게 두고 차량만 변경한다. $H=24780$, tick_seconds=30은 프로젝트 잠정값이다. 근거는 내부 브리프와 기존 원문(위 GitHub URL). 비용 장부는 기존·보정 두 버전을 동시에 출력하고 원장 차이를 먼저 검증한다.

고정 파일(예시) manifest에는 board_id, board_hash, code_sha, policy_version, baseline_fleet, candidate_range, seed_manifest, demand_hash, tariff_version, driver_roster_version, dock_calendar_version, evaluation_cohort_hash, contract_thresholds, heldout_board를 기록한다. 원자료가 없으면 해당 값은 미설정으로 표시하고 실험 시작을 막는다.

판정 계약은 비용 허용 증가율, 최소 실익 $\delta_C$ [CU/실행], 정시율 및 납품 정확도 허용 하락폭, 최대 생산 손실/정지 및 허용 실패확률, 법규/blocked 작지, 비상 복구 기준으로 구성한다. 사용자 승인 수치는 not found. 일본 1/2h 기준은 일본 판의 개선 민감도 팔에만 선택적으로 적용하며 우리 SLA의 자동 합격선으로 쓰지 않는다.

### 8.2 실행 팔 — 차량 수, 도크, 배차, 계약을 분리

| 팔 | 변동시킬 항목 | 비교 방법 / 의미 |
|---|---|---|
| A | 기준 29대와 동일 정책 | 기존 기준의 재현, 비용/서비스 계약 |
| B | 정수 24–40대 전수, 그 밖의 조건 고정 | 순수 차량 규모 효과와 $G(n)$, knee 및 병목 |
| C | 선정된 $n$ 및 기준 $n_0$에서 도크 예약 평준화만 | Mahindra와 일본 지침 기반의 별도 병목 개선 후보 |
| D | 동일한 $n$에서 사전 공개 발주만으로 순회·적재 통합 또는 빈 복귀 정책 변경 | Toyota/4flow와 관련된 운송 효율 효과; 초기 차량 규격 고정 |
| E | 기본차 $n$, 실제 계약 가능한 예비 슬롯 $r$ 및 호출 규칙 | 정상/장애 시 자체 확보 대수와 긴급 외주의 대체 효과 |
| F | B×C 또는 B×D의 제한된 교차 팔(후속) | 차량 규모와 운영 개선 사이의 상호작용 확인 |
| H | 독립 검증 판·시드 | 규모 숫자가 아닌 선정 절차 자체의 전이 검증 |

C/D/E의 파라미터는 실제 기능 및 계약 확인 후 사전 등록하며, 미구현인 경우 미실행/차후 과제로 표시한다. 운송 일정을 선행시키는 D에서는 재고·창고 한도를 검사한다. 실험 순서를 정한 것은 본 조사자의 설계 선택이다.

짝지은 상호작용 지표의 예:

$$
I_s=[C_s(n+1,\pi_1)-C_s(n,\pi_1)]-
[C_s(n+1,\pi_0)-C_s(n,\pi_0)] .
$$

$\pi_0$는 기준, $\pi_1$은 도크 또는 배차 변경. $I_s$ [CU/실행]의 기대가 0과 다르면 운영 정책이 추가 차량의 순효과를 바꾼다는 실험 증거가 될 수 있다. 결과가 미확인인 경우 단정하지 않는다.

### 8.3 현장 계측 원장 — 최소 데이터 계약

| 이벤트/파일 | 필수 필드 및 단위 |
|---|---|
| 발주·ASN·납품 | 발주 ID, 부품·고객 ID, 유효 버전과 공개 시각, 목표 수량, 실제 수량, 목표 시간창, 출하/도착 시점, 미납·초과 수량, 제외 사유 |
| 차량/운전자 | 트랙터·기사·트레일러 ID, 교대, 합법 운전 가능 시각, 정비 상태, 배차/출발/복귀, 적재량(질량/부피/팔레트 분리), 공차 km 및 적재 km |
| 도크 | 시설/도크 ID, 예약 시간창, gate IN, dock IN, service start/end, dock OUT, gate OUT, 대기 원인, 개장·폐쇄 시간 |
| 차질 | 공장 ID, 부족 부품, 원인 이벤트, 생산차질 시작/끝, 정지 틱, 미완성·회복 가능·유실 수량 |
| 원가 | 계약·급여·단가 버전, 확보 고정비, 차량 주행 km, 유급 시간 h, 배정 일수, 연료, 외주·통행료, 추가 재고 비용, 보정 지각 및 생산 손실 |
| 예비/긴급 운송 | 호출시각, 계약 용량, 수락 여부, 약정/실제 도착, 종료, 비용 |
| 실행 원장 | 판/팔/시드, 외생 해시, H, 전체 원가 항목, DA 및 OTIF 각각의 분자·분모, 병목 지표, 법규 위반, blocked ID |

측정 항목의 근거: LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; Mahindra의 시각 원장 https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf ; CNR 원가표 https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf . 필드명 및 스키마는 자체 제안이며 실제 코드에서 해당 값이 확보되는지 아직 확인하지 않았다.

### 8.4 필수 합성 검증

| 시험 | 합성 입력 → 기대 출력 |
|---|---|
| 계약 확보비 | 1대 추가했으나 한 번도 사용하지 않는 경우: 보유 계약비는 증가, 주행·사용별 비용은 0. 사용 차량 고정비와 별도로 기록. |
| 운송 견적 | §3.3의 CNR 공개 예시 값 → 561.64 EUR. 원가 항의 단위와 통행료 중복 없는지 확인. |
| TAT | 게이트 IN 0틱, OUT 240틱, 현장 서비스 120틱, 휴식 30틱 → TAT 2h, 내부 대기 0.75h. |
| DA | 합성 3개 평가 구간 중 2개가 정확하고 나머지에 기초 미납이 존재 → 2/3. 주문도 납품도 없는 별도 구간은 분모 제외. |
| 긴급 운송 | 예비차 호출은 약정 도착 전에는 배차 불가. 호출 거절·도크 폐쇄 시 비용/서비스에 실패를 반영. |
| 원장 보정 | 기존 일반 보고서의 미완료 작지 예제를 유지. 완료 증가만으로 원가가 불리해지는 왜곡 여부 대조. |
| 공차 거리 | 80km 적재 + 20km 공차 → 20% 공차 차량-km. 주행속도가 다르면 공차 시간 비율은 별도. |
| 해시 | 동일 시드의 차량 대수가 바뀌어도 외생 발주·납기 및 공통 장애 해시 일치; 차량이 추가되어 생기는 내생 이벤트까지 동일하게 강제하지 않음. |

CNR 사례 수치를 제외한 숫자는 합성 단위테스트 입력이다. 표준 요구값 또는 관측치가 아니다. 출처는 §8.3 및 기존 일반 원문.

### 8.5 통계 및 현장식 판단표

1. 파일럿에서 A/B의 각 $n$·$s$를 평가한다. 기존 분석의 모든 인접 짝차이 및 SAA 비용 곡선을 계산한다. $\overline G$와 짝 표준오차 $s_G/\sqrt{R}$ [CU/실행]을 기록한다.
2. 후보마다 CNR식 비용분류 또는 실제 견적에서의 손익분기 계약료 $f_{\rm break}$를 계산하고, 기존 비용·정지·지각·재고·외주 항목을 분리하여 재합산한다. 비용 절감과 고객 KPI 개선을 각각 표기한다.
3. knee 후보, 경제 최소 후보, SLA 최소 대수, 기준 대수, 운영 개선 후보를 파일럿으로만 확정한다. 허용 오차와 필요 반복 수는 파일럿 분산을 사용해 사전 계획하고 독립 시드를 실행한다. 모든 파일럿으로 선택하고 같은 데이터에서 합격을 선언하지 않는다.
4. 정상 시나리오 외에 수요 증가, 도크 폐쇄, 기사/차량 부족, 특정 상류 출하 중단의 별도 시나리오를 정의한다. 실제 확률·지속시간이 not found이면 합성 스트레스라고 명시하고 정상 발생 빈도로 혼합하지 않는다.
5. 각 후보의 계약 충족률, 평균 비용과 꼬리 생산 손실, DA·OTIF, 도크 대기 p95, 공차 비율, 정시 가용 예비차 비율을 함께 표시한다. 어떤 후보가 최저비용이어도 법규와 공급 계약 조건을 위반하면 탈락이다.

짝 신뢰구간·다중비교는 이미 기존 보고서에서 상세 규정하였으므로 그대로 따르되 상용 도구의 자동 반복 정지에 의존하지 않는다. 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md ; https://anylogic.help/anylogic/experiments/parameter-variation.html .

### 8.6 독립 사례와 반증 조건

Held-out 사례는 Toyota-area Mikawa 판을 우선 제안한다. 이유는 Leipzig와 운송 환경을 바꾸어 일본의 도크 대기·상하차 개선 목표 및 밀크런 운영 관점을 별도로 시험할 수 있기 때문이다. 실제 이전 학습에 사용되지 않은 판인지 확인하지 못했으므로 이미 사용되었다면 미사용 판(예: Mladá Boleslav)을 시드 평가 전에 지정한다. 이 판 선택은 본 연구자의 가정이며 실제 미사용 사실이 아니다. 현지 기준 대수와 단가는 not found. Leipzig 숫자 29/40을 그대로 옮기는 것이 아니라 동일 선정·검증 절차를 적용한다. Toyota 및 일본 지침은 방향성 근거일 뿐 실물 검증 데이터가 아니다. https://global.toyota/pages/global_toyota/ir/financial-results/2024_2q_presentation2_en.pdf ; https://www.meti.go.jp/press/2023/06/20230602005/20230602005-1.pdf .

| 방법/가설 | 기각 또는 보류 기준 |
|---|---|
| 원가 모델 정합 | 확보·사용 비용 혼동, 일/시간/거리 비용 중복, 미완료 지각비 누락 또는 재합산 실패 시 경제 결과 무효. |
| 서비스 지표 | 내부 OTIF가 좋아도 DA 또는 비상 공급 연속성이 판정 계약 위반이면 채택 불가. 분모나 계약 예외를 사후 변경하면 재시험. |
| 한계 멈춤 | 음의 순절감 뒤에 다시 의미 있는 양의 순절감 또는 누락 대수의 더 좋은 실행가능 해가 발견되면 조기 중단 규칙 기각. |
| 무릎점 | knee가 범위·독립 시드에 따라 흔들리거나 경제 계약을 위반하면 규모 결정 규칙으로 기각(진단 표시만 유지). |
| 도크·배차 가설 | 교차 팔에서 효과 방향이 예상과 반대거나 충분한 실익을 입증하지 못하면 해당 개선의 이득 가설 기각 또는 불확실 보류. 도크·배차 변경의 이익을 차량 추가 이익으로 계상하면 무효. |
| 예비차 계약 | 실제 호출 가능시간에 맞지 않거나, 장애 시 필요 공급 연속성을 보장 못 하거나, 정상·장애 비용을 함께 계산했을 때 기준 대비 계약 실패이면 기각. |
| held-out | 봉인된 독립 시드에서 기준 대비 비용·서비스 계약 불충족 또는 충분히 저렴한 실행가능 대수 대비 사전 허용 후회 초과이면 전이 가설 기각. |
| 실물 전이 | 실제 입력 데이터·운송 계약·도크 시각 기록과 동떨어져 모델의 예측오차가 사전 정한 허용범위를 넘으면 현장 적용 보류. |

판정은 측정 오차/통계 불확실성을 구분한다. 표본이 작아 신뢰구간이 넓은 것은 효과가 없다는 증명이 아니다. 물리적 실패, 장부 오류, 통계적으로 기각, 증거 부족을 따로 기록한다. 원자료·시뮬레이터 실행 도구 없이 이번 조사에서 시험을 실제 수행하지 않았으며, 실제 최적 차량 대수·계약료·절감 효과는 not found.

## 9. 실무와 학술 방법의 차이, 도입 순서 및 연구 한계

| 일반 학술 방법 | 현장에서 확인한 차이 | 우리 적용 |
|---|---|---|
| 기대비용의 정수 최적화 | 자산 보유비와 실제 투입비가 다르고 조달 계약이 계단형일 수 있음. | 회피 가능한 증분 견적·운송 장부 분리. |
| 곡률 기반 knee | 검토한 표준에 특정 검출 알고리즘 채택 근거 없음. 현장 사례는 도크·배차·적재 문제를 따로 분석. | knee는 추가 계측과 후보 탐색 표시. |
| 서비스 확률 제약 | 공급망 권고는 계약상 납품 구간과 수량·비상계획을 중요하게 다룸. | 작지 OTIF 외 DA와 공급 연속성을 검증. |
| 단일 차량 수 변수 | 실제 가용성에는 운전자, 도크, 트레일러, 예비/외주, 공급시간창이 개입. | 기준 모형은 고정 정책, 다음 교차 실험에서 자원별 효과 분리. |
| CRN·통계적 순위선택 | 상용 시뮬레이터에서 반복 및 같은 스트림 기능을 확인했지만 실제 기업이 어떤 검정으로 채택하는지는 not found. | 외생 해시와 독립 검증은 직접 구현. |
| 공개 벤치마크 | 공개 기관 통계는 시장 평균이며 OEM의 작지·계약·실패 원자료는 제한적. | 외부 자료는 단위 검증과 적용범위 점검, 별도 현장 원자료 교정 필요. |

표의 근거: §2–7의 ISO, AIAG/Odette, IATF, CNR, GSA, SAP, Google, FlexSim, AnyLogic 및 OEM 사례 URL. 학술 방법의 일반 설명과 이론은 비교 대상 기존 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md 에서 다루었다.

도입 순서는 (i) 비용 원장·DA 평가 계약 확정 (ii) 자산 확보 및 사용 비용, 도크/운전자 시간 계측 (iii) 동일 정책의 대수 전수 탐색 및 손익분기 견적 (iv) 운영 개선 팔·비상 용량 팔 비교 (v) 새로운 시드와 미사용 판에서 판정 (vi) 현장 실측과 재교정이다.

조사 방법 및 한계: Deep Research를 사용하지 않고 일반 웹 검색과 원문 열기를 사용했다. Odette LK03 및 일본 2023 지침의 PDF 페이지 이미지를 확인했다. CNR, IATF, Toyota, Mahindra, Eurostat 등 일부 PDF는 텍스트를 열었으나 페이지 이미지 요청에서 cache miss가 발생했다. 일부 상용 문서(AnyLogic Optimization 등), GSA 최신 안내, Škoda 및 METI 조사 페이지는 직접 열기 제한이 있어 공개 검색 발췌를 명시적으로 사용했다. 유료 표준 전문, 기업 계약 원문, 실제 차량별 자료, 원시 시드별 실험을 확보하지 못했다. 따라서 수치 범위의 특정 판 전이 및 표준 적합 인증은 하지 않는다. 24–40대, 15개 파일럿, Mikawa held-out 선정, 합성 스트레스와 추가 필드는 사전 검증용 자체 선택이며 사용자 승인이나 실측이 아니다. 기존 원문을 수정하지 않았고 이 보고서는 코드 변경 지시의 후보 근거로만 제공한다.

## 10. 우리 사례에 대한 최종 권고 → 뒷받침하는 출처

| 현장 실무 관점이 바꾸는 것 | 근거 URL |
|---|---|
| 확보 차량, 실제 사용 차량, 운전자, 트레일러, 예비 슬롯 및 도크를 분리하여 자원별 용량 정당화 | https://www.energy.gov/cmei/femp/federal-fleet-requirements-resource-center-general-services-administration-vehicle ; https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/d8a0d82aa9c041028502c8c175143205/c024732a-c275-4f8b-8870-f38d59baa62e.html |
| 기존 작지 OTIF에 계약상 납품 정확도와 생산 차질을 추가 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now |
| 1대 증분비용을 거리·유급 시간·확보/배정 일수 및 외주비로 분해하고 계약 손익분기 가격 표시 | https://www.cnr.fr/espace-standard/3?page=2 ; https://www.cnr.fr/download/file/publications/CNR%20-%20Enqu%C3%AAte%20longue%20distance%20-%202025.pdf ; https://www.iso.org/standard/83054.html |
| 무릎점을 대수 결정의 표준으로 간주하지 않고 도크·배차 병목 진단에 활용 | https://www.anylogic.com/upload/pdf/alc-2025/Mahindra%20and%20Mahindra%20-%20Optimization%20of%20Inbound%20Truck%20Turnaround%20Time%20at%20Mahindra%20and%20Mahindra%20Plants.pdf ; https://www.meti.go.jp/press/2023/06/20230602005/20230602005-1.pdf |
| 차량 추가 외에 밀크런·발주 통합·도크 일정 개선을 같은 대수에서 분리 시험 | https://global.toyota/pages/global_toyota/ir/financial-results/2024_2q_presentation2_en.pdf ; https://www.4flow.com/supply-chain-software/integrated-material-and-transportation-planning-software/case-study-ltl |
| 평균 이용률과 별도로 비상 공급용 기본차·예비·긴급 외주 조합 평가 | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; https://www.gsa.gov/policy-regulations/policy/motor-vehicle-management-policy/motor-vehicle-policy-customer-guide |
| 공차는 시간과 차량-km를 분리하고 실제 운송 형태와 맞춰 외부 수치 대조 | https://ec.europa.eu/eurostat/web/transport/information-data/road-transport ; https://ec.europa.eu/eurostat/statistics-explained/SEPDF/cache/11732.pdf?v=1832606267778350 |
| 정적 경로 비교기와 유한 기간 생산·재고 모형을 구분; 독립 시드 및 held-out 판에서 검증 | https://developers.google.com/optimization/routing ; https://developers.google.com/maps/documentation/route-optimization/reference/rest/v1/ShipmentModel ; https://anylogic.help/anylogic/experiments/parameter-variation.html ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-13-simulation-of-systems-in-materials-handling-logistics-and-production-verification-and-validation |
