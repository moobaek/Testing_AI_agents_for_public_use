---
id: X027-webgpt-data
question_id: X027
domain: logistics
source: webgpt-data
title: 장부 재고와 실물 재고의 불일치
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #3 — 실물 재고와 화면에 보이는 재고를 분리하면 데이터 오류가 실제 결품으로 이어지는 과정을 검증할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X027 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X027 연구 보고서 — 실물 보존형 재고 불일치를 검증할 수 있는 공개 데이터와 실행 가능한 벤치마크

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이터. 딥리서치 도구를 사용하지 않고 일반 웹 검색으로 논문, 데이터 저장소, 표준 및 프로젝트의 공식 문서를 확인했다.

## 0. 이번 시각의 결론 및 기존 조사와의 차이

기존 X027 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X027/webgpt.md)를 GitHub 플러그인으로 읽었다(조회한 파일의 blob SHA: 4ebf01e803a1b86e5bda0c15ca012e951e2e5d91). 기존 조사에서 이미 다룬 실사·보충 이론, EPCIS 개념 설명, 소매 연구의 일반적 시사점과 6틱 반례는 반복하지 않는다. 여기에서는 어떤 파일을 얻어 무엇을 재현하고 어떤 판정을 내릴 수 있는지에 집중한다.

**결론: 공개 자료만으로 자동차 공장의 기록 오류 발생률과 최적 실사율을 보정하기는 어렵지만, 실물 보존·관측 오류·정책 성능을 서로 독립적으로 검증하는 공개 시험 체계는 구성할 수 있다.** 우선순위는 다음과 같다.

1. GS1 EPCIS 공식 artefacts와 OpenEPCIS의 정상·비정상 fixture로 사건 계약을 시험한다. https://ref.gs1.org/standards/epcis/artefacts ; https://github.com/openepcis/openepcis-test-resources
2. BPI Challenge 2019의 실제 구매·입고 ERP 로그를 활용해 업무 거래와 부분 입고의 복잡성을 시험한다. 이는 실제 물류 업무 기록이지 실물 정답 원장이 아니다. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1
3. 공개된 IRI 행동 실험 재현 자료로 불확실성하의 주문 의사결정 실험을 재현하고, 직접 합성한 관측 오류로 베이지안 상태 추정의 정답 시험을 한다. https://doi.org/10.34894/HHXMBM
4. Stockpyl, Renault 산업 IRP 벤치마크, DIMACS IRP 대회로 정상 재고 및 운송 제약을 독립 시험한다. https://github.com/LarrySnyder/stockpyl ; https://zenodo.org/records/8177237 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing
5. 봉인한 TAKT 물리 trace에서만 생성한 오류 채널로 기록 계층을 교란하고, 고정 trace 재생 및 폐루프 재실행을 별도 판정한다. 합성 오류율은 실제 OEM 발생률로 해석하지 않는다.

### 0.1 증거 등급과 접근 범위

| 등급 | 의미 | 확보한 예 |
|---|---|---|
| A | 규범 표준·공식 검증기·공개 문제 정의 | GS1 artefacts, DIMACS checker |
| B | 실제 자료이나 필요한 진실 레이블 일부만 존재 | BPI 2019 ERP, FreshRetailNet-50K |
| C | 특정 논문의 재현 데이터·코드 | IRI/SU 주문 행동실험 |
| D | 합성 데이터·시뮬레이터·벤치마크 | Berti OCEL, CMU inventory-data, Stockpyl, InventoryBench |
| E | 공개 결과표·논문은 있으나 원시 데이터는 찾지 못함 | 실제 소매 실사 연구, 자동차 WIP 실사 |
| F | TAKT 자체에서 새로 만들어야 하는 보존형 정답 fixture | 사건 오류 주입과 정책 판정용 trace |

A가 B보다 현장 대표성이 높다는 뜻은 아니다. 증거의 기능을 분류하는 등급이다. 공개 페이지와 파일 목록, 문서, 논문 및 일부 코드 설명을 확인했으나 대용량 압축 파일의 전체 바이트를 내려받아 실행하거나 독립 검증하지 않았다. 일부 저장소의 데이터 라이선스는 표시를 확인하지 못했다. 그런 경우 not found로 적는다. 공개 열람 가능성과 재배포·수정 허용은 서로 다르다. 아래 숫자는 명시된 원 출처의 표본·데이터 규모이며, 합성 예제와 프로젝트 내부 수치를 따로 표시한다.

TAKT 조건은 사용자 제공 문맥과 내부 00-PROJECT-BRIEF.md에 근거한다. Leipzig 기준 24,780틱, 30초/틱, 약 8.6일. 공장별·품목별 재고는 집계 수량이고 입고 후 개별 로트 ID는 유지하지 않는다. 외부 공개 URL은 없으며 OEM 실측치가 아니다. 본 조사에서 실제 TAKT 판을 실행하거나 정책 변경을 채택한 것은 아니다.

## 1. 바로 확보할 수 있는 핵심 자료 목록

| ID | 자료와 유형 | 규모(제공처 기준) | 확보 방법·라이선스 | TAKT에서 검증할 것 / 검증 못 할 것 |
|---|---|---|---|---|
| D01 | IRI vs supply uncertainty 행동실험 재현 자료 | 분석 표본 연구1 119명, 연구2 88명; XLSX, Stata 데이터·코드 등 | DataverseNL, CC0 1.0; https://doi.org/10.34894/HHXMBM | 불확실성 조건별 주문 행동의 재현 / 현장 메시지 오류율 불가 |
| D02 | BPI Challenge 2019 실제 ERP 이벤트 | 1,595,923 events, 251,734 PO-item cases, 42 활동 | XES, CC BY 4.0; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 | 구매·부분 입고·이행 과정 / 독립된 실물 재고와 기록 오류 진실 레이블 없음 |
| D03 | Renault 장거리 다품목 IRP | 71 instances, 평균 15 depot, 약 600 customer, 약 30 commodity, 21일 | 입력 83.2 MB, 해 13.8 MB; 데이터 라이선스 not found, 코드 MIT; https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://github.com/LouisBouvier/InventoryRoutingLNS.jl | 산업 규모 운송·보충·적재 / 관측 오류와 TAKT 생산 정지 비용은 별도 |
| D04 | DIMACS 12th Challenge IRP | 소형 800, 대형 240, 공식 판정기 | 주최자 웹에서 인스턴스·checker 다운로드; 라이선스 및 파일 바이트 not found; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing | 정확한 경로·재고·차량 제약, 정상 재고 비교 / 부분 관측 불가 |
| D05 | Berti 합성 inventory OCEL | v2 전체 5.8 MB, DB·CSV·XML·Python | Zenodo 개별 파일 다운로드, 라이선스 not found; https://doi.org/10.5281/zenodo.15535073 | 객체 연결·이벤트 재생 / 실제 실사·물리-장부 이중 정답 아님 |
| D06 | CMU inventory-data 합성 정답/오염 데이터 | 8점포, 60상품, 12공급사, 2년 설정 | README, clean/dirty/drift CSV와 생성기; 라이선스·실제 행 수 not found; https://github.com/mlip-cmu/data-quality/tree/main/inventory-data | 진실-관측 차이와 오류 파이프라인 / 실제 손실도 포함, 그대로는 보존형이 아님 |
| D07 | FreshRetailNet-50K 실수요·품절 관측 | 50,000 시계열, 898점포, 18도시, 약 90일 | 데이터 CC BY 4.0, baseline 코드 별도; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K | 품절 관측과 수요 검열 / 실사·장부 오류·원시 실물 수량 없음 |
| D08 | Stockpyl | 내장 교재 예제 및 다단계 시뮬레이터; 전체 예제 수 not found | pip install stockpyl, MIT; https://github.com/LarrySnyder/stockpyl | 정상 다단계 보충 기준값 / 트럭·기록오류 직접 재현 불가 |
| D09 | InventoryBench | 1,320 tasks = 720 synthetic + 600 real-demand | 코드 MIT, 원천 수요 파일 라이선스 별도 확인 필요; https://github.com/TianyiPeng/InventoryBench | 보충 정책 평가 분리 및 불확실 리드타임 / 실물-장부 불일치 전용 아님 |
| D10 | GS1 EPCIS/CBV artefacts | JSON Schema, XSD, SHACL, context, OpenAPI 등; 고정 데이터셋 크기 not found | https://ref.gs1.org/standards/epcis/artefacts ; artefact별 권리 조건 확인 필요 | 사건 형식·어휘 / 수량 보존과 통신 완전성 자동 검증 아님 |
| D11 | OpenEPCIS CE 및 테스트 도구 | API 서버, 가변 건수 generator, 정상/비정상 fixture; 전체 fixture 수 not found | Apache-2.0 코드, container·GitHub; https://github.com/openepcis/epcis-repository-ce ; https://github.com/openepcis/epcis-testdata-generator ; https://github.com/openepcis/openepcis-test-resources | 캡처·조회·입력 검증·재현 / 오류율 보정 및 실제 물리 사실 증명 불가 |
| D12 | fast-check | TypeScript/JavaScript property 및 model-based test; 데이터셋 없음 | MIT, npm; https://github.com/dubzzz/fast-check ; https://fast-check.dev/docs/advanced/model-based-testing/ | 순서·누락·중복·축소 반례 / 모든 가능한 trace의 형식 증명은 아님 |

각 자료의 알려진 한계 및 실제 관측된 결함은 다음 절에서 구체화한다. 결함이 확인되지 않은 경우 무결함이 아니라 not found라고 기재한다.

## 2. 가장 직접적인 IRI 재현 자료와 실제 실사 데이터의 공백

### 2.1 D01 — IRI와 공급 불확실성의 주문 행동: 공개 재현 패키지

Nienke Hofstra, Eirini Spiliotopoulou, Sander de Leeuw, Ordering decisions under supply uncertainty and inventory record inaccuracy, Decision Sciences 55(3), 303–318 (2024 권호, 2022 온라인). https://doi.org/10.1111/deci.12564 ; https://onlinelibrary.wiley.com/doi/10.1111/deci.12564

재현 자료: Spiliotopoulou, Hofstra, de Leeuw (2025-12-15), DataverseNL, Replication data for ordering decisions under supply uncertainty and inventory record inaccuracy. https://doi.org/10.34894/HHXMBM ; 기관 레코드 https://research.tilburguniversity.edu/en/datasets/replication-data-for-ordering-decisions-under-supply-uncertainty-/ ; 보존 메타데이터 https://b2find.eudat.eu/dataset/59fb1a8c-9a9a-590b-a87e-191a0189973d

- 접근: DOI 데이터 페이지에서 README, 원시 XLSX, 연구별 Stata .dta 및 .do를 확보하는 방식. 기관/EUDAT 메타데이터에서 파일 목록과 CC0 1.0을 확인했다. 직접 Dataverse API 및 파일 전체 재실행은 이번 접근에서 완료하지 못했다. 정확한 전체 바이트 및 각 행 수: not found.
- 표본: 연구1의 분석 대상은 IRI 고마진 28명, 저마진 30명, SU 고마진 30명, 저마진 31명으로 총 119명(제외 2명). 연구2는 네 조건 각 22명, 총 88명. 현장 SKU 감사 표본이 아니라 통제된 행동실험 참가자 표본이다. 출처: https://doi.org/10.1111/deci.12564
- 연구2의 불확실성 변수 설정은 균등분포 [-0.2,0.2], 비용 비율은 고·저마진 조건에 따라 (c-s)/(p-s)=0.25 또는 0.75이다. c는 주문 단위 비용, p는 판매가격, s는 잔존가치로 모두 통화/단위이다. 이는 실험 설계값이지 실사 오차 분포의 추정치가 아니다. 출처: https://doi.org/10.1111/deci.12564
- 논문의 분석은 저마진 상황에서 IRI와 SU의 주문 행동이 다르게 나타날 수 있고, 참가자가 과거 실현값에 반응함을 보여준다. 물리 입고량 자체가 불확실한 SU와, 이미 존재하는 실물에 대한 기록이 불확실한 IRI는 의사결정상 구분해야 한다. 출처: https://doi.org/10.1111/deci.12564
- 재현 권고: .do 파일의 환경과 패키지 버전을 고정하고 표본 제외→조건별 주문량→회귀·집계표를 순서대로 재생한다. 수치 일치 전에는 해당 논문의 실험 결과를 자체 재현했다고 표시하지 않는다. Stata 실행 환경 및 패키지 의존성의 완전성, 공개된 데이터의 오류·결측 상세는 not found.

**우리의 이론적 비교용 축약식(유도):** 단일 기간, 주문량 q, 실물 가용량 X, 수요 D, 공급 입고 A, 부족비용 p_u, 초과비용 h_o라면

$$
L(q)=p_u\,\mathbb E[(D-X-A-q)^+\mid\mathcal F_t]+
h_o\,\mathbb E[(X+A+q-D)^+\mid\mathcal F_t].
$$

여기서 q,X,A,D는 동일 품목의 개수, p_u,h_o는 개당 비용이다. 즉시 주문 가능하고 선형 초과·부족 비용, 고정 주문비 없음이라는 특수조건의 비교식이지 실제 트럭 배차 최적식이 아니다. IRI와 SU에서는 각각 X와 A의 불확실성만 바꾼 동일 문제를 만들고, 두 변수를 혼동하는 정책을 대조 팔로 둔다. 이 비교의 개념적 근거는 위 Hofstra 등 및 DeHoratius 등의 부분관측 재고 모형이다. https://doi.org/10.1111/deci.12564 ; https://doi.org/10.1287/msom.1070.0203

### 2.2 실제 재고 불일치 연구: 발표된 수치와 공개 원시 자료를 분리

| 논문·자료 | 공개적으로 보고한 분모·수치 | 원시 자료/라이선스/파일 크기 | 우리에게 허용되는 해석 |
|---|---|---|---|
| Nicole DeHoratius, Ananth Raman (2008), Inventory Record Inaccuracy: An Empirical Analysis, Management Science 54(4), 627–641. https://ideas.repec.org/a/inm/ormnsc/v54y2008i4p627-641.html ; https://doi.org/10.1287/mnsc.1070.0789 | 한 소매업체 37매장, 약 37만 재고 레코드 중 65% 불일치 | 실사-장부 원행 공개 다운로드·라이선스·파일 크기 not found | 스냅샷 불일치 비율이지 65% 입고 오류가 아님 |
| Nicole DeHoratius, Adam J. Mersereau, Linus Schrage (2008), Retail Inventory Management When Records Are Inaccurate, M&SOM 10(2), 257–277. https://pubsonline.informs.org/doi/10.1287/msom.1070.0203 | 소매 판매 관측과 불완전 기록에 대한 belief 기반 정책 | 실사 원자료 및 실행 가능한 전체 재현 패키지 not found | 정보 구조의 참조, 실물 손실 모형의 계수는 이전 불가 |
| Bill C. Hardgrave, John A. Aloysius, Sandeep Goyal (2013), RFID-Enabled Visibility and Retail Inventory Record Inaccuracy: Experiments in the Field, POM 22(4). https://doi.org/10.1111/poms.12010 | 13점포 23주, 매일 실사한 실험; IRI 약 26% 상대 감소; 추가 62점포 실험 | 매일의 원행·파일 라이선스·크기 not found | 효과 비율이지 RFID 정확도·실사 성공률·자동차 메시지 오류율 아님 |
| Yacine Rekik, Rogelio Oliva, Christoph H. Glock, Aris A. Syntetos (2026), Journal of Business Logistics 47(3), e70079. https://doi.org/10.1111/jbl.70079 ; https://arxiv.org/abs/2506.05357 | 11점포, 약 24,000 SKU, 약 150,000 감사 레코드, 약 2,200만 판매·재고이동; 감사 효과 연구 | 책정한 실사·장부·이동 원자료 공개 다운로드와 재사용 라이선스 not found; 논문/사전공개본과 데이터 공개는 다름 | 규모와 변수 설계의 참고, 판매효과를 OTIF 효과로 이전 불가 |
| Faris Al Barrak, Youssef Al Meriouth, Meriem Zniber El Mouhabbis (2017), Work In Process stock integrity in the automotive industry, Production & Manufacturing Research 5(1), 2–14. https://doi.org/10.1080/21693277.2017.1322543 | 자동차 와이어링 하네스 제조 사례, 연 4회 전수 실사 정책 | 수령·실사 원행 다운로드, 라이선스, 크기 not found | 공장 맥락이 가깝지만 해당 기업 사례일 뿐 OEM 평균 실사율 아님 |
| Christoph H. Glock, Aris A. Syntetos, Yacine Rekik (2025 온라인), On the measurement of inventory record inaccuracies, International Review of Retail, Distribution and Consumer Research. https://doi.org/10.1080/09593969.2025.2608729 ; https://orca.cardiff.ac.uk/id/eprint/183464/ | 소매 실무자 조사; 연간 전수, 고가품 월간, 주간·월간 순환실사 및 일간·주간 gap scan 등 다양한 사례 | 참여자의 공개 동의 부재에 따른 지원 데이터 비공개; 원자료 파일 크기 not found | 감사 방법과 분모의 이질성 확인, 특정 빈도를 보편 기준으로 채택 불가 |
| U.S. GAO (2002), Executive Guide: Best Practices in Achieving Consistent, Accurate Physical Counts of Inventory and Related Property. https://www.gao.gov/products/gao-02-447g ; https://www.gao.gov/assets/gao-02-447g.pdf | 선도 기업 7개, 12사업장 사례, 일부 목표 정확도 95–98% | 지침 PDF 공개; 연구 원행 데이터 not found | 95–98%는 목표, 측정 실적이나 자동차 오류 발생 확률이 아님 |

이 표의 기존 연구들은 일반 보고서의 반복을 최소화하기 위해 데이터 공개성·분모·전이 금지 조건만 기록했다. 공개 원시 자동차 부품 재고 감사 데이터(독립 실사 수량, 동일 컷오프의 장부 수량, 실제 입고 사건, 기록시각, 정책 가용시각을 모두 포함): **not found**. Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg의 개별 공장별 오류율·감사율·비용·지연분포: **not found**. 실사 연구의 저자·기관 저장소, 학술 데이터 저장소, EPCIS 예시 및 ERP 로그를 찾았지만 동일한 의미의 데이터는 확인되지 않았다. 이는 전 세계에 그런 자료가 없다는 단정이 아니다.

### 2.3 측정 정의와 실제 현장 자료가 필요한 이유

감사 대상이 무작위로 선택되는지, 위험 기반으로 선택되는지에 따라 감사 표본 오류율은 달라질 수 있다. 위 측정 연구가 지적하는 지표 정의 차이를 반영하여 다음을 **TAKT 계측 정의**로 제안한다. https://doi.org/10.1080/09593969.2025.2608729

실사 k의 컷오프에 맞춘 실물 관측 Y_k와 장부 B_k, 감사 건수 n:

$$
IRI_{\rm exact}=\frac{\sum_{k=1}^n \mathbf1(B_k\ne Y_k)}{n},
\quad
Bias=\frac{\sum_{k=1}^n(B_k-Y_k)}{n}.
$$

$$
IRA_\epsilon=\frac{\sum_k\mathbf1(|B_k-Y_k|\le\epsilon)}n,\quad
MAE=\frac{\sum_k|B_k-Y_k|}{n}.
$$

IRI·IRA는 비율, Bias·MAE는 품목 단위의 개수; 여러 다른 품목을 단순 합산한 개수 지표는 별도 의미를 부여해야 한다. 실사 자체에 오차가 있다면 Y가 진실 X라고 주장하지 않는다. 표본 포함확률 a_k를 알고 설계가 타당할 때 감사 표본을 모집단으로 외삽할 가중 비율 후보는 다음과 같다.

$$
\widehat{IRI}_{w}=
\frac{\sum_k a_k^{-1}\mathbf1(B_k\ne Y_k)}
{\sum_k a_k^{-1}}.
$$

a_k=0인 품목에는 이 방법을 적용할 수 없다. 가중식은 여기서 제안하는 설계 기반 비율 추정량이며 실제 자료의 오차나 신뢰구간은 not found.

실물 receipt N_R개를 독립된 정답 trace로 대조하고 receipt e에 연결된 메시지 개수를 N_e, 첫 메시지의 가용 지연을 D_e로 정의한다.

$$
p_{\rm miss}=\frac{\#\{e:N_e=0\}}{N_R},\quad
p_{\rm dup}=\frac{\#\{e:N_e>1\}}{N_R},
$$

$$
p_{\rm late}(d)=
\frac{\#\{e:N_e>0,\ D_e>d\}}{\#\{e:N_e>0\}}.
$$

D_e는 틱 또는 초이고 d는 임계값이다. 동일 사건을 몇 번 초과 수신했는지와 실제 중복 반영 횟수도 따로 보고한다. 관측 종료 이후 늦게 나타날 수 있는 미결 사건은 곧바로 누락으로 분류하지 않고 추적창과 우측 검열을 명시한다. 감사 작업량은 감사 건수/공장·일, 감사한 고유 품목-장소 수/전체 대상 수, 작업자 시간/감사 건으로 각각 정의한다. 이러한 분모는 본 프로젝트 제안이다. EPCIS의 시간·사건 의미론은 https://ref.gs1.org/standards/epcis/2.0.0/ 참조.

재고 기록의 스냅샷 불일치 65%를 p_miss=0.65로 대입할 수 없다. 실사 주기, 상쇄, 거래량, 시차가 모두 결과에 영향을 주기 때문이다. 예컨대 수량 5의 기록 누락과 다음 수량 5의 중복이 합쳐져 장부 차이가 0이 될 수 있지만 두 개의 잘못된 거래가 존재한다. 이 예는 수지의 직접 유도이며 현장 측정값이 아니다.

## 3. 실제 구매·입고 이벤트: D02 BPI Challenge 2019

### 3.1 출처, 규모 및 획득

Boudewijn F. van Dongen (2019), BPI Challenge 2019, 4TU.ResearchData, version 1. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; 파일 상세 https://data.4tu.nl/articles/_/12715853/1 ; ICPM 공식 대회 안내 https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/

실제 기업의 2018년 구매 주문 처리 로그. 네덜란드 소재 페인트·코팅 분야 다국적 기업의 약 60개 자회사 업무를 다룬다. 제공처 기준 76,349 purchase documents, 251,734 purchase item cases, 1,595,923 events, 42 activity types, 627 users(607명 인간 사용자와 20 batch 사용자). XES 파일 BPI_Challenge_2019.xes, 728,558,522 bytes, 제공처 MD5 4eb909242351193a61e1c15b9c3cc814. 대회 페이지는 약 694 MB 및 압축 약 17 MB로 안내한다. 라이선스 CC BY 4.0. 실제 파일을 받으면 원본 DOI·버전 및 SHA-256을 추가로 기록한다. 수치와 파일 정보 출처는 위 DOI 및 4TU 페이지이다.

### 3.2 바로 쓸 수 있는 검사와 사용할 수 없는 검사

| 사건 구조 | 실제 업무에서 유의할 점(공식 대회 자료) | TAKT 테스트 활용 |
|---|---|---|
| purchase order item | 사건 case의 식별 단위; 한 주문에 여러 행 | 업무행 키 및 shipment/receipt 관계 정규화 |
| Record Goods Receipt | 같은 주문행에 여러 receipt가 정상적으로 기록될 수 있음 | (order, SKU, quantity)가 같다고 무조건 중복 처리하지 않는 회귀시험 |
| invoice/receipt 순서 | 주문 유형에 따라 invoice가 receipt보다 먼저 기록될 수 있음 | 단순 시간역전 규칙의 과탐 검증 |
| 2-way match | goods receipt가 요구되지 않는 경우 존재 | receipt 누락 탐지의 모집단을 올바르게 선택 |
| consignment | 거래 시점과 정산 과정이 다른 유형 | 관측 의미를 계약 유형에 따라 분리 |
| resource | 일부 이벤트에 사용자 정보가 없을 수 있음 | 결측 필드 처리 및 batch별 지연 분석의 한계 |
| monetary value | 금액은 익명화 과정의 선형 변환과 반올림 영향을 받음 | 실제 부품 수량·가격·차량 비용으로 간주하지 않음 |

표 출처: https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1

대회의 의미는 실제 ERP 업무에서 반복 입고, 부분 이행, 정산 시차가 정당할 수 있음을 대규모 자료로 확인할 수 있다는 데 있다. XES time:timestamp 하나를 물리 사건의 발생시각과 저장 기록시각 두 개로 분해할 수는 없다. 독립 도크 실물 원장, 실제 수량 정답, 물리 부족에 따른 정지 틱, 부품 단위의 실제 메시지 누락·중복 레이블은 not found. 따라서 ERP 로그에서 '기록되지 않은 입고'를 정확하게 세거나 물리 수량 보존을 입증하는 용도로는 사용할 수 없다.

### 3.3 권장 재현 절차

원본 XES를 읽기 전용으로 보관하고 purchase item case와 이벤트 순서를 정규화한다. 원본 case 수, 사건 수, activity 수부터 제공처 수치와 비교한다. 거래 유형별로 정상적인 receipt multiplicity와 receipt/invoice 순서를 분석한다. 데이터의 자체 불완전성을 확인하되 동일 행의 여러 정상 receipt는 양성(오류) 레이블이 아님을 유지한다.

TAKT 전용 주입기는 별도의 복제 데이터에서만 동작한다. 예컨대 정상 receipt 후보의 동일 event ID 복제, 새로운 ID 복제, timestamp 가용 지연, 메시지 탈락을 주입한다. 생성기의 정답 매니페스트와 원래 ERP 레코드는 정책에 비공개로 두고 검증기만 사용한다. 주입 후 탐지 recall과 precision을 구한다.

$$
Recall=\frac{TP}{TP+FN},\qquad Precision=\frac{TP}{TP+FP}.
$$

TP는 주입한 오류를 올바르게 찾아낸 수, FN은 놓친 주입 오류 수, FP는 정상 후보를 오류로 분류한 수이다. 분모 0은 NA. 이 지표는 주입 오류의 탐지 성능만 평가한다. 원본에 존재할 수 있는 미확인 오류를 모두 정상이라고 단정하지 않는다. 실물 부족이나 IRI 전체를 검증했다고 표시하지 않는다. 이는 본 보고서의 재현 제안이며 출처의 대회에서 이 실험을 이미 했다는 뜻이 아니다.

## 4. 산업 물류 및 보충 최적화 벤치마크

### 4.1 D03 — Renault 산업 IRP: 가장 가까운 공개 운송 문제

Louis Bouvier, Guillaume Dalle, Axel Parmentier, Thibaut Vidal, Large-scale inventory routing with industrial constraints, Transportation Science 58(1), 131–151 (2024 권호, 2023 온라인). https://doi.org/10.1287/trsc.2022.0342

| 항목 | 확인한 정보 |
|---|---|
| 입력 | https://zenodo.org/records/8177237 ; instances.tar.gz 83.2 MB; MD5 5a557a2edd50bb308bf955f754b22503 |
| 해 | https://zenodo.org/records/8177271 ; solutions.tar.gz 13.8 MB; MD5 3c8c66e0a567c818b6f60443d0e9087f |
| 코드 | https://github.com/LouisBouvier/InventoryRoutingLNS.jl ; Julia, MIT |
| 규모 | 71 industrial instances; 평균 15 depots, 약 600 customers, 약 30 commodities, 21일 지평 |
| 실행 진입점 | 저장소 README의 include("test/run_example.jl") 소형 예제, 이어서 전 인스턴스 실행 |
| 데이터 권리 | Zenodo 공개 기록에서 두 archive의 명시적 데이터 라이선스를 확인하지 못함: not found. 코드 MIT와 같다고 가정하지 않음. |
| 알려진 한계 | 공개 해는 비교할 수 있는 알고리즘 해이지 모든 인스턴스의 증명된 전역 최적해가 아님. 실제 현장 물리 상태·장부 상태·실사 로그·별도 가용시각은 not found. |

출처: https://doi.org/10.1287/trsc.2022.0342 ; 위 두 Zenodo 레코드 및 코드 저장소 README.

다품목, 여러 출발지, 여러 날에 걸친 경로, 적재 문제를 포함하므로 소매 단일 품목 newsvendor보다 TAKT의 운송 하위 문제에 가깝다. Renault 자료의 시간 구조와 목적함수는 TAKT 30초 틱, 생산 batch와 정지 원장, 작업지시 종료 지각비용과 동일하지 않다. 따라서 21일 원문 문제의 해를 먼저 재현하고, 이후 8.6일 파생 문제는 별도 버전으로 이름을 붙인다. 원본 해와 직접 비용 비교를 하지 않는다.

검증은 세 층으로 제한한다. (a) 원본 문제의 데이터 parser와 단위, (b) 원본 해의 차량·운송·재고 가능성 및 목적함수 재계산, (c) 그 위에 덧붙인 기록 오류 모듈의 효과. (c)는 원본 문제의 발표 결과가 아니다. 데이터 파일의 실제 다운로드·압축 해제·Julia 실행은 하지 않았으므로 runtime, 메모리 요구량 및 코드의 현재 실행 결함은 not found.

### 4.2 D04 — DIMACS 12th Implementation Challenge의 공식 IRP 판정기

주최 기관 공식 페이지: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; 공식 결과: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/results

소형 800 instances, 대형 240 instances. 소형 문제 3/6기간, 대형 6기간. 단일 공급원과 단일 품목, 수요·공급과 재고 비용, 차량 용량, 경로 출발·복귀, 각 기간의 고객 방문 제약 및 품절 금지 등 규칙을 가진다. 주최자는 Stephan Beyer의 Python feasibility checker 및 인스턴스 압축 자료를 제공한다. 파일 크기와 별도 재사용 라이선스: not found. 주최자 페이지의 문제 설명·규칙을 출처로 사용하며 이번 조사에서 checker 실행은 하지 않았다.

특히 주최자가 직접 명시한 알려진 문제:

- Sabs5n5_5_L6, Sabs5n5_5_H6 두 인스턴스는 infeasible로 알려져 있다. 이를 해결하지 못했다는 이유로 알고리즘의 결함이라 판정하면 안 된다.
- 제공 BKS 표가 소형 전체 800개가 아니라 600개, 대형 전체를 포함하는 등 자료 범위 차이가 있다. BKS 미기재를 비용 0으로 읽지 않는다.
- 관련 연구/인스턴스 해석에서 차량 용량 반올림 차이가 나타날 수 있다. 정수 변환과 원본 실수 비교 기준을 명확하게 고정한다.

출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

이 자료의 중요한 가치는 대회 순위 그 자체보다 **독립 checker와 알려진 불가능 인스턴스**이다. TAKT에서도 정책이 반환한 값이 낮다는 것만 보지 말고 독립 평가기가 수량·적재·시간·물리 부족을 재계산해야 한다. D04를 정상 관측 하위 문제로 제한하고 다품목 BOM·운전자 휴식·생산 정지·관측 지연 등 추가 제약은 TAKT 파생 판에서 별도 검증한다.

### 4.3 추가 후보와 경쟁의 범위

Skålnes, Ben Ahmed, Hvattum, Stålhane (2024), European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 : 270 instances, 고객 10–200 및 최대 12기간의 현실성 높은 IRP 벤치마크, 시간별 수요·비용 특성의 변화를 포함. 본 조사에서 직접 다운로드 URL과 파일 크기·라이선스를 확정하지 못함: not found. 따라서 D03/D04에 앞서 도입 대상으로 지정하지 않는다.

Celik, Archetti, Sural (2021), warehouse replenishment routing 관련 데이터, University of Bath repository, https://doi.org/10.15125/BATH-00976 ; https://researchdata.bath.ac.uk/976/ : SRRP-instances.zip 약 13 MB, CC BY 4.0, 두 인스턴스 집합의 텍스트/데이터 파일. 창고 내부 replenishment routing 문제이지 자동차 도로 운송과 기록 불일치 문제가 아니다. 위치·경로 제약 검증에 한정할 수 있다. 실행 가능한 해 검증기 및 알려진 데이터 오류: not found.

공개 IRI 전용 자동차 보충·배차 경쟁으로서 실물 진실과 오염 관측을 동시에 제공하고 동일 물리 부족·정지 비용을 채점하는 대회는 **not found**. BPI는 프로세스 분석, DIMACS는 경로·재고 최적화, InventoryBench는 주문 정책 평가다. 목적이 다른 대회의 순위를 TAKT 정책의 순위로 해석하지 않는다.

## 5. 합성 이벤트·실제 품절 자료·실행 라이브러리

### 5.1 D05 — inventory OCEL 재현용 이벤트 생성

Alessandro Berti (2025-05-28), inventory simulation data, Zenodo version 2. https://zenodo.org/records/15535073 ; https://doi.org/10.5281/zenodo.15535073

다운로드 목록은 총 5.8 MB, SQLite DB 약 249.9 kB, CSV 149.7 kB, 초기 XML 840.7 kB, 추가 가공 CSV 512.1 kB 및 XML 약 4 MB, Python 스크립트 01–05를 제공한다. 01_generate_simulation.py 약 23.7 kB, 후속 변환·가공·내보내기 스크립트가 있다. 공급자, 고객, 자재, plant, PO item, SO item 등의 객체와 goods receipt/issue, 재고 전후 값이 표현된다. 제공처에서 내려받는 버전은 v2로 고정할 것을 제안한다. 메타데이터 렌더링에서 데이터 및 코드에 적용되는 라이선스는 확정하지 못함: not found. 실제 바이트 및 실행은 검증하지 않았다. 출처: 위 Zenodo 레코드.

장점은 case 중심 ERP 로그의 동일 거래 중복 연결 문제를 객체 중심(object-centric) 모델로 시험하는 데 있다. 물품이 여러 객체와 관계를 갖는다고 물리 입고가 여러 번 발생하는 것은 아니다. 동일 이벤트를 객체별로 펼쳐 수량을 합계하면 배수 계상이 가능하므로 ID 기준 합산 단위를 명시한다. 이는 본 연구의 검사 가설이다.

주의: stock before/after는 생성 모델이 산출한 값이고 독립 현장 실사가 아니다. 후처리에서 산출되는 EOQ, safety stock, reorder point 또는 stock label 등의 필드가 미래 정보를 사용하지 않는지 검토한 뒤 정책 입력으로 사용한다. 미래 정보 누출의 실제 결함이 확인된 것은 아니며, 사전검사 사항이다. 물리-장부 분리 원장 및 오류 주입용 정확한 truth mapping은 별도로 작성해야 한다.

관련 OCEL 공개 물류 시뮬레이션 예제: https://www.ocel-standard.org/event-logs/simulations/logistics/ 에서 35,761 events, 14,013 objects, 14 event types, 7 object types의 공개 로그와 시뮬레이션 모델을 소개한다. 컨테이너 작업·트럭·터미널 보관·출발 지연 관계를 다루므로 물류 사건 연결 시험의 보조 후보이다. 파일 바이트, 명시 라이선스 및 실물-장부 실사 레이블은 not found.

### 5.2 D06 — CMU 합성 inventory-data: 이중 원장의 가장 가까운 소형 후보

기존 보고서에 이름만 포함된 후보를 실제 적용 관점에서 확장한다. https://github.com/mlip-cmu/data-quality ; https://github.com/mlip-cmu/data-quality/blob/main/inventory-data/README.md

README 설명상 8점포, 60상품, 12공급사, 2년의 합성 시나리오로 clean/dirty/drift CSV 및 생성 코드가 있다. uv 기반 Python 3.13 설정과 Parquet 생성 경로를 설명한다. deliveries에 received_at/entered_at, stock_counts에 수작업 실사, stock_audit에 독립 재실사(2% 설정), inventory에 시스템 수량, truth에 합성 진실을 둔다. 주간 실사 조정, shrinkage 및 spoilage도 모델링한다. 이는 생성기의 설계값이지 실측 빈도가 아니다. 정확한 제공 행 수, 전체 파일 바이트, 코드/데이터 라이선스는 not found. 출처는 위 README와 프로젝트 저장소.

이 자료는 D02에 없는 두 시각과 감사·진실 관계를 제공하는 합성 후보이므로 적합성이 높다. 그러나 진실에 물리 분실·부패가 포함되는 것이 보존형 X027과 충돌한다. 따라서 원본을 그대로 사용하여 보존 시험을 통과해야 한다고 요구하면 모델을 잘못 시험하는 것이다.

권장 절차는 (1) 원본 그대로 생성하여 README 재현 여부 검사, (2) 실제 손실 항이 모두 0인 부분집합을 만들거나 생성기의 물리 손실 경로를 명시적으로 비활성화, (3) 원본과 파생 자료의 해시·설정·라이선스 분리, (4) 파생 trace에서 물리 수지 잔차 0 검사, (5) 기록 오류만 주입한 truth/observations 두 원장으로 별도 시험. 파생 자료 생성 및 실행은 이번 조사에서 하지 않았다. 원본 프로젝트 결함 여부는 not found.

### 5.3 D07 — FreshRetailNet-50K: 품절 시 관측되는 수요의 검열

Yangyang Wang, Jiawei Gu, Li Long, Xin Li, Li Shen, Zhouyu Fu, Xiangjun Zhou, Xu Jiang (2025), FreshRetailNet-50K, 공개 사전논문 arXiv:2505.16319. https://arxiv.org/abs/2505.16319 ; 데이터 https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K ; baseline https://github.com/Dingdong-Inc/frn-50k-baseline

실제 신선식품 소매의 품절 정보를 포함한 50,000 store-product 시계열, 898점포, 18도시, 약 90일 범위. 데이터 카드의 train/evaluation 규모는 약 450만/35만 행이며 공개 파일 단위의 정확한 행 수는 버전 고정 후 확인할 필요가 있다. 품목 수는 논문과 데이터 카드의 집계 기준·수치가 일치하는지 재검사한다. 약 20% 품절 관측이라는 소개값은 자료가 표본화된 모집단의 값으로만 취급한다. 데이터 CC BY 4.0, baseline 코드 Apache-2.0, Python 3.8 환경 및 requirements 설치 안내. 압축 파일의 정확한 바이트는 not found. 출처는 위 데이터 카드·논문·저장소.

hours_stock_status, hours_sale, stock_hour6_22_cnt 등 시계열의 품절·판매 관련 변수를 활용해 수요 검열을 분리한 예측을 시험할 수 있다. 공개 판매량은 정규화된 값이며 실제 부품 개수로 바꾸는 계수는 임의 추정하지 않는다. 시간 해상도 또한 TAKT의 30초와 다르다. 미관측 실제 잃어버린 수요, 독립 실사수량, 시스템 재고와 실물 재고의 쌍, 입고 메시지 오류율은 not found.

검사 목표는 '실물 부족으로 처리량이 낮아진 관측을 낮은 수요로 오인하는가'이다. TAKT에서는 작업지시의 요구량을 알고 있을 수 있으므로 해당 소매 문제의 잠재수요 모형을 그대로 적용할 필요는 없다. 이 자료로 품절 분류기를 검증했다고 하더라도 재고 기록 오류 판정기를 검증했다고 주장하지 않는다. 실제 baseline 실행 및 파일 결함 검증은 not found.

### 5.4 D08 — Stockpyl: 정상 보충·다단계 BOM 수지의 실행 기준

Lawrence V. Snyder (2023), Stockpyl, INFORMS TutORials in Operations Research, pp. 156–197. https://doi.org/10.1287/educ.2023.0256 ; https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; 시뮬레이션 문서 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; 내장 예제 https://stockpyl.readthedocs.io/en/latest/_modules/stockpyl/instances.html

MIT Python 패키지. pip install stockpyl로 설치하고 교재 내장 instance, 정책·다단계 재고·BOM·공급 중단·기간별 비용과 결과 출력 기능을 이용한다. load_instance("example_6_5") 등의 내장 문제는 정상 관측 하위 문제의 작은 재현 후보이다. 모든 내장 문제 수, 설치본 전체 바이트, 현 버전 코드 결함은 not found.

주의할 핵심은 기간 내 사건 순서 및 inventory position의 정의다. TAKT의 tick에서 receipt와 dispatch, batch 시작의 순서를 다르게 둔 채 결과 숫자만 비교하면 불일치 원인을 알 수 없다. Stockpyl에는 X027의 보존형 기록오류·운전자·도크 제약·작지 종료 비용을 그대로 재현하는 기능이 확인되지 않았다. 외부 정상 해와 비교하는 독립 하위 모델로만 사용한다. 재고 수지와 정책의 무오류 등가 시험이 통과한 뒤 observation wrapper를 TAKT에 붙인다.

### 5.5 D09 — InventoryBench: 보충 에이전트와 독립 평가기의 분리

Jackie Baek, Yaopeng Fu, Will Ma, Tianyi Peng (2026), InventoryBench, arXiv:2602.12631. https://arxiv.org/abs/2602.12631 ; https://github.com/TianyiPeng/InventoryBench ; https://tianyipeng.github.io/InventoryBench/ ; 설정 https://github.com/TianyiPeng/InventoryBench/blob/main/documentation/benchmark.md ; 평가기 https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md

공개 문제 1,320개(합성 720, 실제 수요 기반 600). 후자는 H&M의 200개 상품 수요 시계열에 리드타임 조건을 적용한 것이다. 합성 50기간 및 실제 수요 기반 48기간, 제한된 과거 학습 관측 등 벤치마크의 분할을 제공한다. 코드 MIT, H&M 원천 및 파생 수요 파일의 별도 라이선스 확인 필요(not found). 다운로드 방법: 저장소 clone, uv sync, train.csv/test.csv 사용; scripts/run_or.py 등 비LLM 기준 실행 방법이 안내되어 있고 LLM 실행에는 별도 API 설정이 필요하다. 정확한 저장소 크기는 not found. 출처는 위 논문 및 README.

벤치마크의 정규화 보상 개념(평가기 설명에 근거)은 완전 미래정보를 가진 비교 보상 R_pf에 대해

$$
S=\max(0,R_{\rm agent}/R_{\rm pf})
$$

형태이다. R_pf>0인 경우의 해석이며 실제 평가기의 0분모 처리·예외 규칙은 고정 버전 코드를 확인해야 한다. 비용 최소화이고 물리 부족이 중요하며 미완료 지각비용이 존재하는 TAKT에 이 정규화 지표를 그대로 적용하지 않는다. 특히 음수 보상 clipping은 서로 다른 실패를 같은 점수로 표현할 수 있고, 손실 수요에 대한 손실이 수익에만 반영되는 문제는 생산 정지 비용과 다르다.

리드타임 불확실성, 주문 자체가 도착하지 않는 설정은 실물은 도착했으나 receipt가 사라지는 X027의 missing message와 구분한다. test.csv의 실제 lead_time이나 미래 수요를 정책이 읽지 못하도록 평가 권한을 분리한다. 문서·예제의 리드타임 설정 차이는 버전 및 실제 config에서 대조할 사항이다. 오류로 확정하지 않는다. 이 자료는 평가 분할 및 기준 정책 비교를 검증하는 데 적합하지만 기록 불일치 연구의 현장 오류율 보정에는 적합하지 않다.

## 6. EPCIS와 OpenEPCIS: 실제 사건 계약을 실행 가능한 시험으로 바꾸기

### 6.1 D10 — GS1 공식 배포 파일

GS1, EPCIS Standard 2.0, 2022년 6월 ratified. https://ref.gs1.org/standards/epcis/2.0.0/ ; CBV https://ref.gs1.org/standards/cbv/ ; 다운로드 https://ref.gs1.org/standards/epcis/artefacts ; 예제 https://ref.gs1.org/docs/epcis/examples

공식 artefacts 페이지는 조사시 EPCIS 2.0.1/CBV 2.0.0 자료를 표시했다. 2.0.0 규범 원문과 최신 artefacts를 섞지 않고 정확한 버전·파일 URL·hash를 기록해야 한다. JSON Schema, XML XSD, JSON-LD context, SHACL, REST OpenAPI와 기타 조회 관련 스키마가 제공된다. 고정된 실사 데이터셋의 건수는 존재하지 않는다. 표준 본문에는 GS1 저작권이 있고 공식 스키마별 권리 조건은 확인이 필요하다. 공개 GitHub 개발 저장소의 OpenAPI 선언에 Apache-2.0 표시가 있는 반면 XSD에는 저작권 문구가 존재한다. 두 파일만으로 전 artefacts의 재배포 라이선스를 판단하지 않는다. https://github.com/gs1/EPCIS/blob/master/REST%20Bindings/openapi.json ; https://github.com/gs1/EPCIS/blob/master/XSD/EPCglobal-epcis-2_0.xsd . 각 normative artefact의 개별 라이선스: not found. 개발 저장소 master를 규범 버전으로 간주하지 않는다.

| 필드 또는 예제 | 테스트해야 하는 의미 |
|---|---|
| eventTime, eventTimeZoneOffset | 물리 발생이라고 캡처 주체가 주장한 시각 및 현지 시간대; 시뮬레이터의 독립 truth tick과 검증 비교 |
| recordTime | 저장소 기록 시각; 발생시각과 동일하다고 가정하지 않음 |
| availableAt (TAKT 확장) | 정책에 관측이 실제로 가용해진 시점; 저장소 recordTime과 별도로 관리 |
| eventID | 표준에서는 선택적; 내부 정상 receipt 프로파일에서는 식별자로 요구할지 결정 |
| quantityList.epcClass, quantity, uom | 집계 품목·수량·단위; 개별 실물 lot 추적 없는 현 재고에 적합 |
| bizStep receiving, shipping, cycle_counting | 업무 의미를 분리; 수령 관측/실사는 무조건 실물 수량 증가가 아님 |
| action ADD, OBSERVE, DELETE | 이벤트 의미이지 게임의 +q/-q 명령으로 직접 매핑하지 않음 |
| bizTransactionList, readPoint, bizLocation, sourceList, destinationList | 수령 거래의 업무적 식별·위치·이동 관계 |
| errorDeclaration, correctiveEventIDs | 정정 사실과 원래 주장 보존; 오류 선언이 원 eventID를 공유할 수 있어 단순 ID 중복 제거의 예외 |

표 출처: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/standards/cbv/

형식 검증 통과는 이벤트가 실제로 발생했다는 사실 또는 실물 보존을 증명하지 않는다. 스키마상 정상인 서로 다른 ID의 두 사건이 동일 물리 receipt를 중복 주장할 수도 있다. 반대로 같은 PO item의 여러 합법적인 부분 receipt는 서로 다른 물리 사실이다. 업무 거래 대조와 물리 진실의 비교가 별도로 필요하다.

### 6.2 D11 — OpenEPCIS 공개 코드, 데이터 생성기 및 fixture

| 저장소 | 다운로드·라이선스·규모 | 실행 및 사용 | 알려진 제한 |
|---|---|---|---|
| Community Edition | https://github.com/openepcis/epcis-repository-ce ; Apache-2.0; 정확한 코드 바이트 not found | https://openepcis.io/docs/platform-overview/community-edition/ 에서 0.9.4 배포 안내; container ghcr.io/openepcis/openepcis-quarkus-rest-api-ce:0.9.4 | 캡처/조회와 기술적 적합성 시험; 독립적인 완전 준수 결과와 성능 수치 not found. 연구/상용판 권리는 별도. |
| Testdata generator | https://github.com/openepcis/epcis-testdata-generator ; Apache-2.0; 생성 건수 설정, 고정 데이터셋 아님 | ghcr.io/openepcis/testdata-generator:0.9.4; POST /api/generateTestData; 예제 eventCount=5, 10 instance IDs, 5 class IDs | 시각/식별자가 가변이고 recordTime CURRENT_TIME 설정 사용 가능; 물리 수량 보존이나 올바른 업무적 선후관계는 보장되지 않음 |
| Test resources | https://github.com/openepcis/openepcis-test-resources ; Apache-2.0; 전체 fixture 수·바이트 not found | 정상/비정상 XML·JSON 예제, Maven 등 테스트 자원 | README에 ResourceFinder.searchResource가 invalid 폴더를 제외한다는 동작이 설명됨. 정상 fixture 수집기로 비정상 테스트까지 했다고 착각하지 말 것. |

출처는 각 프로젝트 README 및 위 공식 문서. 버전은 문서에서 조사 시 확인한 값이다. 이미지 pull, API 실행, Maven 시험은 수행하지 않았다. 알려진 런타임 장애 및 테스트 통과율: not found. 실제 도입 시 image digest를 고정하고 서버 응답·검증기 출력까지 시험 산출물로 보존한다.

권장 케이스:

| 코드 | 입력 | 기대 결과 |
|---|---|---|
| E01 | 공식 receiving 예제 | 구문·단위·어휘 검사 통과, 업무 의미 검증은 별도 |
| E02 | 의도적으로 손상한 required field | schema rejection 또는 명시적 오류 |
| E03 | 같은 정상 eventID 재전송 | 원본 메시지는 보존, 집계 원장 반영은 1회 |
| E04 | 서로 다른 eventID의 중복 주장 | 업무 증거가 충분하면 중복 대조, 불충분하면 예외 큐; 자동 물리 삭제 금지 |
| E05 | 부분 receipt 두 건 | 합법적인 부분 입고를 중복으로 삭제하지 않음 |
| E06 | 늦게 수신한 예전 eventTime | 발생시각-기록시각-가용시각을 독립 유지 |
| E07 | 동일 eventID를 공유하는 errorDeclaration | 일반 중복과 달리 정정 이벤트 처리 |
| E08 | cycle count와 과거 receipt의 뒤늦은 도착 | 컷오프 전 수량이 실사에 포함됐다는 증거가 있을 때만 재계상 방지 |
| E09 | 정상 JSON인데 실물 진실과 맞지 않는 수량 | schema 통과 가능, 별도 진실 대조에서 실패 |

테스트 목록은 본 보고서 설계이다. 근거: GS1 EPCIS https://ref.gs1.org/standards/epcis/2.0.0/ ; BPI의 합법적 반복 receipt 사례 https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; fixture 자원 https://github.com/openepcis/openepcis-test-resources

## 7. TAKT에서 외부 자료를 결합하기 위한 최소 수학적 계약

일반 보고서의 수식과 일치하는 경계를 유지하되, 각 수식이 어떤 공개 검증 자료와 연결되는지를 지정한다. 아래는 논문 수식의 전재가 아니라 본 프로젝트의 구현 계약으로 유도한 수식이다.

### 7.1 물리 진실, 장부, 관측의 서로 다른 저장소

장소 n, 품목 i, 운송 링크 e, 틱 t. X는 실물, U는 이동 중 실물, B는 장부, A는 실제 하역, L은 실제 적재, P/C는 정상 생산 산출/소비, G/W는 외부 입출고. 수량은 개수, 변화량은 해당 틱의 개수이다.

$$
X_{ni,t+1}=X_{ni,t}+\sum_e A_{eni,t}-\sum_e L_{nei,t}
+P_{ni,t}-C_{ni,t}+G_{ni,t}-W_{ni,t}.
$$

$$
U_{ei,t+1}=U_{ei,t}+\sum_n L_{nei,t}-\sum_n A_{eni,t}.
$$

$$
r_{i,t}=\Delta\left(\sum_nX_{ni,t}+\sum_eU_{ei,t}\right)
-\sum_n(P_{ni,t}-C_{ni,t}+G_{ni,t}-W_{ni,t})=0.
$$

정수 수량이고 외부 입력 및 변환 항이 완전히 계측되면 잔차 0을 하드 조건으로 둔다. 다른 품목 개수를 무조건 합산하여 질량 보존이라고 주장하지 않는다. BOM 생산은 품목별 변환량으로 기록한다. 물리 재고 및 이동 중 재고는 음수 불허.

장부는 message m의 부호 수량 δ_m와 조정 J에 의해 별도로 전이한다.

$$
B_{ni,t+1}=B_{ni,t}+\sum_{m:k_m=t}\delta_m+J_{ni,t}.
$$

audit은 X에 쓰지 않는다. r_i,t의 모든 항은 truth evaluator에서 계산한다. D08은 무오류 재고 전이, D03/D04는 정상 운송 제약, D05/D06은 오류 채널 구성의 참고 자료, D10/D11은 사건 레코드 의미를 검증한다. 출처: https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://zenodo.org/records/8177237 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://ref.gs1.org/standards/epcis/2.0.0/

### 7.2 정책이 출발 전에 실제로 사용할 수 있는 정보

$$
\mathcal F_t=\sigma\big(B_0,\{m:a_m\le t\},
\{Y_k:a_k\le t\},\text{known orders, departures and observations through }t\big).
$$

a는 정책 가용시각(틱), Y는 실사 결과, u_t=μ(F_t)는 배차·보충·실사 행동이다. 이벤트의 실제 물리 발생시각 τ, 캡처가 주장하는 eventTime, 저장소 recordTime r, 정책 가용시각 a는 구분한다. 정책은 truthEventId, 미래 실사 결과, 오류 주입 manifest, 미래 입고 실현값을 읽지 않는다. D02의 ERP timestamp를 그대로 τ와 r의 정답 쌍으로 사용하는 것은 금지한다.

실사 측정값이 도착하는 시점과 실사 기준 컷오프는 다를 수 있다. 이전 입고가 이미 실사 범위에 포함됐으면 뒤늦은 receipt 메시지를 물리에 다시 더하지 않으며 장부에도 이중 계상하지 않는다. 단, 실제 업무자료로 그 포함 여부를 확인할 수 없으면 잠재 상태로 남겨야 한다. 근거: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://www.gao.gov/products/gao-02-447g ; https://github.com/mlip-cmu/data-quality/blob/main/inventory-data/README.md

### 7.3 잠재 상태 및 Bayesian count update의 독립 정답 시험

z는 실물 위치별 재고, 이동 중 실물, 미확인 거래 큐 등 보존형 잠재 상태이다. b_t(z)=P(Z_t=z|F_t), T(z'|z,u) 전이확률, O(y|z',u) 관측 우도:

$$
\bar b_{t+1}(z')=\sum_z T(z'|z,u_t)b_t(z),
$$

$$
b_{t+1}(z')=
\frac{O(y_{t+1}|z',u_t)\bar b_{t+1}(z')}
{\sum_vO(y_{t+1}|v,u_t)\bar b_{t+1}(v)}.
$$

동일 시점의 단일 실사 Y=y라면

$$
b^+(x)=\frac{g(y|x)b^-(x)}{\sum_v g(y|v)b^-(v)}.
$$

정확한 실사는 g(y|x)=1[y=x]로 특별 취급한다. 분모가 0이면 모델과 관측이 모순되는 예외이며 임의로 장부를 실물에 맞춰 정답이라고 주장하지 않는다. 지연 관측은 큐 또는 과거 상태를 조건화하는 방식으로 처리하고, 이미 발생한 물리 사건을 재실행하는 것과 구분한다.

작은 계산 정답 fixture(이번 보고서의 독자적 합성 설정, 실측 아님): X=0 또는 6, 사전확률 각각 1/4, 3/4. Y=0 관측의 우도는 각각 0.9, 0.05. 그러면

$$
P(X=0|Y=0)=\frac{0.9/4}{0.9/4+0.05(3/4)}=\frac67.
$$

D=4개, A=q=0으로 고정된 즉시 수요의 예상 부족 개수는 갱신 전 1, 갱신 후 24/7개이다. 이 정답을 수치 테스트에 사용한다. 우도와 사전확률은 테스트를 위해 선택한 것이며 실제 자동차 실사 오차 범위는 not found. D01 재현 실험은 IRI와 SU의 행동 차이를 검증하는 별도의 문제다. 이 베이즈 계산을 그 논문에서 직접 측정한 결과라고 주장하지 않는다. 모형의 개념적 근거: https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1111/deci.12564

### 7.4 보충 정책의 목표는 장부 증가가 아니라 물리 부족 감소

q의 실제 도착시각과 보호기간 D/A를 고려한다. 단일 품목의 축약 기대 부족은 E[(D-X-A-q)^+|F_t]이다. q가 보호기간 이후 도착한다면 해당 보호기간의 q=0으로 계산한다.

조립은 여러 품목이 동시에 있어야 하므로 단일 품목 비용을 단순히 합산하지 않는다. G_{nt}=수요 존재 및 라인 가용 조건, a_{ni,t}=필요 BOM 수량이면

$$
P_{\rm stop}(n,t|u)=P\left(G_{nt}=1,\ \exists i:X_{ni,t}^{\rm available}(u)<a_{ni,t}\mid\mathcal F_{t_0}\right).
$$

결정 시각 t_0 이후 예상 정지 비용

$$
\mathbb E[C_{\rm stop}|u]=\sum_{n,t}c_{n,t}P_{\rm stop}(n,t|u)
$$

이며 c는 공장·틱당 비용이다. 실제 평가기는 TAKT 기존의 정지 과금 정의를 그대로 사용하고 위 식은 물리 원인별 병행 계측으로 맞춘다. 결합 위험 계산에서는 같은 트럭의 여러 부품 입고가 상관될 수 있으므로 독립 주변확률의 곱으로 계산한 값과 정확한 결합 정답 fixture를 대조한다.

배차 후보 u와 hold의 가치 차이는 예상 실제 정지·지각·운송·재고비용 차이를 계산하는 방식으로 정의한다.

$$
V(u)=\mathbb E[C^{\rm phys}(hold)-C^{\rm phys}(u)\mid\mathcal F_{t_0}].
$$

이를 실제 물리 비용의 truth 평가 결과와 분리해 정책의 예측값으로 기록한다. 이 정의는 기존 프로젝트의 비용 원장을 이용한 제안이며 Renault/DIMACS 목적함수를 옮긴 것이 아니다. 근거: https://doi.org/10.1287/msom.1070.0203 ; https://doi.org/10.1287/trsc.2022.0342 ; https://github.com/LarrySnyder/stockpyl

## 8. 봉인 trace 오류 주입과 외부 자료 기반의 회귀 벤치마크

### 8.1 두 실험을 반드시 분리

| 시험 | 고정하는 것 | 바뀌는 것 | 판정 가능 범위 |
|---|---|---|---|
| Replay | 물리 truth 사건 전체, 시간·수량·작지·BOM·물리 비용 | 메시지 전달·중복·누락·장부 계산·추정값 | 형식·멱등·수지·관측 추정의 정확성 |
| Closed-loop | 초기 truth, 외생 수요 및 장애 규칙, 이미 확정된 외생 입고, 난수 키와 오류 정책 | 배차·내생 입고·실사·실물 생산·비용 | 정책의 실제 부족·정시율·경제성 |

고정 trace에서 실제 부족이 나빠진다면 기록 오류 모듈이 물리 원장을 침범했거나 평가기가 장부를 사용했을 가능성이 있으므로 실패다. 반대로 폐루프에서는 서로 다른 정책이 다른 실제 입고를 유발할 수 있다. 같은 물리 사건을 억지로 강제하여 정책의 실제 부족 차이를 평가할 수 없다. 이 분리는 본 보고서의 검증 설계이며, 공개 대회에서 정책 분리와 checker가 제공되는 점을 참고한다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md

### 8.2 봉인 자료의 산출물 계약

다음은 제안 파일 이름이다. 이번 연구에서 해당 파일을 생성하지 않았다.

| 파일 | 내용·권한 |
|---|---|
| manifest.json | 판·엔진·정책 버전, 30초 틱, horizon, 시드, RNG 스트림, 데이터 URL·버전·라이선스·해시, 같은 틱 사건 순서 |
| exogenous.jsonl | 외생 수요, 확정 입고, 외생 운송 조건; 평가기에 고정 |
| truth.jsonl | 물리 사건 ID, 실제 발생틱, SKU, qty, UOM, from/to, 물리 소비·생산; 정책 접근 금지 |
| observations.jsonl | 업무 receipt ID, 메시지 ID, eventTick, recordTick, availableTick, 수량, 업무단계; 정책 가용시각 이후만 접근 |
| fault-manifest.jsonl | 독립 truth ID와 메시지의 대응, 주입 유형, 지연량, 중복 순번, drop 표시; 정책 접근 금지 |
| audits.jsonl | count ID, scope, countTick, availableTick, 측정 수량, method, 비용; 실제 관측값만 정책에 제공 |
| expected.json | 소형 fixture의 정확한 정답, 독립 수지 및 정지/coverage 판정 기준 |
| metrics.json | run별 물리·장부·belief·비용 지표, 분자·분모·미결 사건 |
| reproduce.md | 실행환경, 정확한 명령, 외부 원본 재배포 제한, 알려진 실패, holdout 기준 |

하나의 base truth SHA-256이 동일한 복제 자료에 observation fault만 바뀌는지 검증한다. 동일 시드 짝이라도 정책이 사건 순서를 바꾸면 난수 소비 순서가 달라질 수 있으므로 외생 이벤트의 안정된 키와 분리된 random stream을 사용한다. 신규 내생 사건에는 규칙을 동일하게 적용하되 일대일 대응이 없는 것을 같은 사건으로 가정하지 않는다. 이 설계는 BPI 버전 고정과 D01의 재현 자료 분리, OpenEPCIS fixture, InventoryBench evaluator 구조를 TAKT에 적용한 것이다. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://doi.org/10.34894/HHXMBM ; https://github.com/openepcis/openepcis-test-resources ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md

### 8.3 새로운 정답 fixture A: 고정 trace의 지연·중복·누락 및 실사 컷오프

다음 표는 **손계산 합성 fixture**이며 기존 일반 보고서의 6틱 폐루프 반례와 별개다. 실제 TAKT 또는 외부 패키지에서 실행했다고 주장하지 않는다.

초기 공장 X=B=0, 이미 출하되어 운송 중인 실물 9개. 세 번 receipt가 발생하며 물리 소비는 없다. r1의 4개는 t=1 실물 도착, t=4 메시지 가용; r2의 3개는 t=2 실물 도착, t=2에 동일 메시지 두 번; r3의 2개는 t=3 실물 도착하나 메시지 없음. 모두 기존 운송 중 실물의 이전이다.

| 틱 | 실제 receipt | 가용 message 수량 | X | U | 단순 누적 B | 동일 ID 멱등 B |
|---:|---:|---|---:|---:|---:|---:|
| 0 | 0 | 없음 | 0 | 9 | 0 | 0 |
| 1 | 4 | 없음 | 4 | 5 | 0 | 0 |
| 2 | 3 | +3,+3 | 7 | 2 | 6 | 3 |
| 3 | 2 | 없음 | 9 | 0 | 6 | 3 |
| 4 | 0 | +4 | 9 | 0 | 10 | 7 |

매 틱 X+U=9. 단순 장부 오차는 마지막 +1, 멱등 장부 오차는 -2. t=3 실사에서 9개를 정확히 측정하여 그 컷오프의 장부를 9로 재기준화하고, r1이 실사 범위에 포함됨이 독립 대조로 확인된다면 t=4의 r1은 추가 수량 반영을 하지 않아야 한다. 정확한 재기준화 후 B=9; X와 U는 전혀 바뀌지 않는다. 누락·중복·지연이 상쇄되어 보이는 경우가 있으므로 최종 B-X 하나로 오류 탐지기를 채점하지 않는다. 표의 기대값은 본 보고서가 계산한 정답이며 데이터 출처로 오해하지 않도록 fixture에 synthetic=true 표시를 한다. 사건 의미론 참고: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://github.com/openepcis/openepcis-test-resources

### 8.4 새로운 정답 fixture B: 보고 coverage 상승과 실제 부족 악화의 탈락

두 부품 A,Z를 각 1개 필요로 하는 조립 batch, t=0,1,2에 매번 새로운 배치 기회 1개, 이 소형 시험에서는 미충족 batch를 이월하지 않는다. Z 초기 실물·장부 3개. A는 조립 초기 0, 이미 운송 중 1, 공급원 1(총 2개). t=0의 확정 receipt A 1개가 정상적으로 물리 도착하나 관측 채널은 같은 receipt를 두 번 보낸다. 배차 가능 창은 t=0 한 번뿐이며 공급원에 실물 1개가 있을 때 1개를 보내면 t=1 도착한다. 배치 전 장부 A가 2개 미만이면 보충하는 동일 규칙을 사용한다. 실물 소비는 정확하게 장부에 반영되며 batch는 실물 A,Z가 충분할 때만 실행한다.

기준 팔은 정상 메시지 멱등 처리, 후보 팔은 중복을 그대로 반영하고 커버리지를 장부로만 보고한다. 다른 조건은 동일하다.

| 틱 | 기준: 배차·배치 전 X_A/B_A | 후보: 배차·배치 전 X_A/B_A | 기준/후보 출발 | 기준/후보 실제 배치 |
|---:|---|---|---|---|
| 0 | 1/1 | 1/2 | 1/0 | 1/1 |
| 1 | 1/1 | 0/1 | 0/0 | 1/0 |
| 2 | 0/0 | 0/1 | 0/0 | 0/0 |

Z는 기준에서 2개, 후보에서 1개 소비된다. 어느 틱에도 Z 부족은 발생하지 않으므로 병목은 A이다. A는 기준에서 2개 소비, 후보에서 1개 소비하고 공급원에 1개 남아 총 2개 보존. Z도 3개=잔량+소비량을 만족한다.

| 지표 | 기준 | 후보 | 후보-기준 |
|---|---:|---:|---:|
| 보고 배치 coverage | 2/3 | 3/3 | +1/3 |
| 물리 배치 coverage | 2/3 | 1/3 | -1/3 |
| 실제 자재 부족 배치 기회 | 1 | 2 | +1 |
| 실물 A 보존 잔차 | 0 | 0 | 0 |

**판정: 후보 탈락.** 물리 보존 자체는 통과했지만 유령 재고로 필요한 운송을 생략한 결과 실제 배치 부족이 증가했다. 배차비가 줄었다고 해도 이번 물리 안전 조건은 만족하지 않는다. 이 예는 폐루프의 결정론적 손계산 테스트이며 외부 연구의 결과나 실제 TAKT 성능 수치가 아니다. 실제 조립 작지의 미완료 지각비용까지 재현하지 않는 소형 fixture라는 제한이 있다.

### 8.5 D12 — fast-check로 한 개의 반례를 여러 순서로 확장

TypeScript/JavaScript 공개 도구 fast-check, MIT, npm install fast-check --save-dev. https://github.com/dubzzz/fast-check ; https://fast-check.dev/docs/advanced/model-based-testing/

model-based testing의 command와 독립된 축약 모델로 실제 엔진 상태를 비교하고, 실패 시 seed/path와 축소 반례를 보존할 수 있다. 정적 데이터셋 크기 없음; 실행 버전의 버그 목록 및 본 프로젝트 환경에서의 성능 not found. 모든 가능한 입력을 검사하는 형식 증명은 아니다.

다음 불변식을 property로 선언한다(본 보고서의 시험 설계).

- 동일 truth에 대해 임의의 메시지 순서, 중복, 지연, 누락은 X·U·물리 생산을 변경하지 않는다(replay 전용).
- 같은 정상 eventID의 반복은 멱등이며 동일 receipt의 분할 정상 업무행은 제거하지 않는다.
- errorDeclaration은 일반 반복과 구분한다.
- 감사의 결과가 미래에 가용하다면 현재 배차에서 사용할 수 없다.
- 파생 belief의 확률 합은 1, 음수 확률 없음; 수지 조건과 충돌하는 상태의 확률은 0.
- 고정 trace의 종료 이후 수신될 메시지는 unresolved로 남으며 무조건 누락 표시하지 않는다.
- 폐루프에서는 실제 부족 지표의 악화를 report coverage 개선으로 상쇄하지 않는다.

예제 A/B를 우선 결정론적 테스트에 등록하고 생성기를 통해 날짜 경계, 최대 tick, 수량 0, 여러 SKU, 동시 arrival과 count, 합법적 부분 receipt, 중복 ID/새 ID, 오류 선언을 확장한다. random 테스트에서 0건 실패가 발생했다고 실제 공장의 오류가 없다고 주장하지 않는다. 생성기·checker를 함께 같은 오답 로직으로 만들지 않도록 독립적으로 유지한다.

## 9. 실제 판의 평가 계약과 다운로드 자료의 배치

### 9.1 물리 지표와 보고 지표

고정된 배치 기회 K에 대해, b_{ki}는 기회 k에 필요한 BOM 수량, X^a/B^a는 같은 가용 정의(예약 제외 등)를 적용한 실물/장부 수량:

$$
Coverage_{\rm phys}=\frac1{|K|}\sum_{k\in K}
\mathbf1\{\forall i:X^a_{ki}\ge b_{ki}\},
$$

$$
Coverage_{\rm book}=\frac1{|K|}\sum_{k\in K}
\mathbf1\{\forall i:B^a_{ki}\ge b_{ki}\}.
$$

공통 외생 작업 수요를 기준으로 한 K와 각 팔의 내생 라인 가용 기회를 구분하고 분자·분모를 각각 보고한다. 실제 공장 정지 틱은 기존 ledger에서 재계산하며 부족 품목 수만큼 동일 정지 비용을 중복 청구하지 않는다. belief가 예상한 부족확률 p_k와 진실 부족 레이블 o_k에 대해

$$
Brier=\frac1{|K|}\sum_k(p_k-o_k)^2.
$$

이 확률 예측 오차의 정의와 coverage는 본 프로젝트의 판정 지표 제안이다. 실물 shortage, 부족 배치, 실제 정지 틱, 미완료 주문, 예측 신뢰도, 정정 작업량을 별개로 표시한다. BPI는 업무 처리의 보조 검증, FreshRetailNet은 관측된 품절의 별도 문제, 본 지표의 실물 레이블은 오직 TAKT truth에서 생성한다. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K

### 9.2 유한 지평과 지각비용의 평가 누출 방지

사용자 제공 정의에 따르면 T까지 완료된 작업지시 j의 지각비용은 c_j Q_j (C_j-d_j)^+이다(c_j 비용/개·틱, Q_j 개수, d_j 납기틱, C_j 완료틱). 정시율:

$$
OTIF_T=
\frac{\sum_{j:d_j\in[0,T]}\mathbf1(C_j\le d_j)}
{\#\{j:d_j\in[0,T]\}},
$$

미완료 C_j=∞, 분모 0은 NA. 이는 프로젝트 정의이며 외부 물류 표준 OTIF 정의 전체와 같다고 가정하지 않는다.

미완료 주문의 기존 지각 원장이 0이라는 점은 기록 오류 정책 비교의 교란이 될 수 있다. 따라서 기존 원장 자체는 무단 변경하지 않고 별도로 다음 하한 진단을 제안한다.

$$
C_{\rm late,accrued}(T)=\sum_j c_jQ_j\,[\min(C_j,T)-d_j]^+.
$$

이 식은 기존 주문 전체 수량으로 종료 시 과금하는 정의를 시간 T까지만 누적한 병행 지표이며, 미래 완료까지의 최종 비용을 예측한 값은 아니다. 부분완료 수량별 과금이 실제 계약이라면 별도 정의가 필요하다. 수량 보존·실제 부족 gate를 먼저 적용하고 종료 지각비용과 OTIF를 같이 보아 관측 오류 때문에 미완료 주문이 많아졌는데 총비용은 감소하는 역전을 진단한다. InventoryBench의 보상 정규화와는 목적함수가 다름을 확인한다. https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md

### 9.3 짝 비교와 탈락

시드 s별 실제 정지 틱 차이 Δ_s=StopTicks_candidate-StopTicks_baseline. n은 독립 시드 짝 수. 평균과 paired interval:

$$
\bar\Delta=\frac1n\sum_s\Delta_s,\quad
s_\Delta^2=\frac1{n-1}\sum_s(\Delta_s-\bar\Delta)^2,
\quad
CI=\bar\Delta\pm t_{0.975,n-1}s_\Delta/\sqrt n.
$$

이는 paired differences가 독립이고 t 구간 사용 조건이 적절할 때의 평균 차이 구간이다. 출처: NIST/SEMATECH e-Handbook of Statistical Methods, https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 동일 run의 틱, SKU, 사건을 독립 시드처럼 세지 않는다.

권장 계약(미승인 제안): (1) 수지 잔차, 음수 실물, 미래정보 접근, 법적 제약을 위반하면 즉시 탈락. (2) 결정론적 예제에서 보고 coverage 개선과 물리 부족 악화가 동시에 나타나면 탈락. (3) 시드 짝의 실제 부족 악화가 사전 정의된 판정 기준에서 확인되면 탈락; 통계적 불확실성으로 비악화를 입증하지 못하면 보류. (4) 기존 총비용·OTIF·신규 blocked work order·법적 조건과 실사 비용을 평가. (5) 오류 강도·주입 키·실험 지평·마진·주요 지표를 사전 고정. 구체적 승인 마진과 실제 필요 표본수는 not found. 후보의 평균 보고 coverage가 더 높다는 사실은 어떤 물리 안전 조건도 대체하지 못한다.

### 9.4 어떤 자료를 어느 단계에 쓰는가

| 단계 | 다운로드 및 실행 대상 | 성공 조건 | 실패 시 의미 |
|---|---|---|---|
| R0 | D10, D11 공식 스키마·예제 및 fixture | 예상 정상/비정상 결과, 버전 hash와 업무 의미 별도 | 형식·정정 또는 fixture 계약 결함 |
| R1 | D02 BPI 2019 | 원본 사건·case 수 재현, 합법적 복수 receipt 처리 | ERP parser/업무 대조 결함 |
| R2 | D05, D06 | 합성 생성 재현 및 보존형 파생 자료의 잔차 0 | 생성 모델 또는 물리/정보 분리 결함 |
| R3 | D01, D08 | 논문 행동실험 결과 재현, 정상 보충 하위 문제의 별도 정답 | 재현 환경 또는 정책/재고 전이 결함; 둘을 구분 |
| R4 | D03, D04 | 독립 checker 통과 및 기존 공개 해의 목적함수 대조 | 경로·재고·제약 오류; known infeasible/반올림 확인 |
| R5 | D07, D09 | 예측/평가 분리, 실제 관측된 품절과 잠재수요·미래정보 구분 | 검열·학습/평가 분리 오류 |
| R6 | D12 및 TAKT 예제 A/B | 물리 수지·멱등·cutoff·역전 탈락의 독립 property 통과 | 실제 정책 평가 전 구현 실패 |
| R7 | TAKT 봉인판과 현장 감사 표본 | 폐루프 짝 비교와 사전등록 물리·경제 조건 충족 | 정책 탈락/보류; 현장 원자료 부족 시 calibration 미완료 |

외부 원본 데이터가 커도 저장소에는 바로 복제하지 않는다. DOI, 원본 파일명, 라이선스, hash, 재현 명령을 먼저 기록하고 데이터 재배포가 허용되는 경우에만 복사한다. 라이선스 not found인 archive와 코드는 공개된 사실만으로 자유 재배포하지 않는다. 전 단계에서 실행 검증을 완료한 것은 아니며 이번 조사에서는 목록·문서·접근 경로를 확보한 상태이다.

## 10. 증거의 강도, 남은 한계 및 보정에 필요한 자료

**확립된 것:** 공식 표준으로 사건 필드와 형식을 확인할 수 있으며, 실제 ERP 로그에 정당한 반복 입고가 있고, 실제 소매 실사 연구에서 IRI가 존재한다. 공개 재현 패키지와 산업 IRP 인스턴스·독립 checker를 얻을 수 있다. https://ref.gs1.org/standards/epcis/2.0.0/ ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; https://doi.org/10.1287/mnsc.1070.0789 ; https://doi.org/10.34894/HHXMBM ; https://zenodo.org/records/8177237 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

**조건부:** 소매 행동실험의 주문 성향 및 공개 IRP에서 특정 정책이 좋았다는 결과는 해당 정보 구조·비용·기간·표본에 대한 것이다. TAKT의 배치 정지 및 자동차 인바운드 기록 오류에서 그대로 최적이라는 근거가 아니다. https://doi.org/10.1111/deci.12564 ; https://doi.org/10.1287/trsc.2022.0342

**일반 관행 및 제안:** 독립 checker, 원본 hash 및 버전 고정, 정답/오염 데이터 분리, fixture, 별도 holdout 평가. 이 구조는 공개 재현 자료의 활용 방식이며 특정 오류율을 업계 표준으로 채택하지 않는다. https://github.com/openepcis/openepcis-test-resources ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md ; https://fast-check.dev/docs/advanced/model-based-testing/

**not found:** 지정 OEM의 독립 실물·장부·수령·메시지 시각·실사 원행, 현장 메시지 누락/중복/지연의 분포, 정확 실사 오차율 및 인력 비용, 자동차 공장별 실사 주기, 결합 오류 상관, TAKT에서 검증된 Bayesian 우도, 실제 보충 정책별 비용·OTIF·정지 효과. 일부 공개 archive의 명시적 라이선스 및 바이트와 실제 실행 결함도 확인하지 못했다.

현장 자료를 확보할 때에는 감사 컷오프 시각, 독립 물리 수령 확인, message available time, 실제 수량과 원장 반영량, 정상 부분 receipt ID, audit 선택확률, 실사 반복 측정, 작업시간을 포함한 표본을 구축해야 한다. 위험 기반 실사와 무작위 표본을 분리한다. 데이터가 없으면 스트레스 시험의 0%, 1% 등 설정을 현장 추정치라고 표시하지 말고, 검증된 정책과 보정된 현실 모형을 별도의 상태로 관리한다. 참고: https://doi.org/10.1080/09593969.2025.2608729 ; https://www.gao.gov/products/gao-02-447g ; https://ref.gs1.org/standards/epcis/2.0.0/

이번 보고서의 직접 산출은 공개 증거의 목록, 적용 한계, 독립 수학 계약 및 손계산 시험 정답이다. 실제 자료 다운로드 후 전체 파일 무결성 검증, 논문 재현, 라이브러리 설치·실행, TAKT 실제 판 재실행은 수행하지 않았다. 공개 자료의 실제 도입 및 법적 재사용 가능 여부, 시험 마진과 정책 변경은 별도로 검토해야 한다.

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 지원 출처

| 우리 사례에서 달라지는 결정 | 지원 출처 URL |
|---|---|
| 실물·장부·사건 발생·기록·정책 가용시각을 분리하고 정상/비정상 및 정정 fixture를 먼저 통과 | https://ref.gs1.org/standards/epcis/artefacts ; https://github.com/openepcis/openepcis-test-resources |
| ERP 실자료로 부분 입고와 중복 후보의 업무 대조를 시험하되 실제 누락율로 환산하지 않음 | https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| IRI 행동실험의 재현 자료와 자체 Bayesian 합성 정답을 분리; 물리 공급 불확실성과 기록 오류를 구분 | https://doi.org/10.34894/HHXMBM ; https://doi.org/10.1111/deci.12564 ; https://doi.org/10.1287/msom.1070.0203 |
| 정상 다단계 보충과 산업 운송의 독립 기준 문제·checker를 갖춘 뒤 기록 오류를 추가 | https://github.com/LarrySnyder/stockpyl ; https://zenodo.org/records/8177237 ; https://zenodo.org/records/8177271 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 공개 합성 자료를 보존형으로 변환하되 손실 모형·미래정보 누출 여부를 검사 | https://doi.org/10.5281/zenodo.15535073 ; https://github.com/mlip-cmu/data-quality/blob/main/inventory-data/README.md |
| 소매 실사의 65%와 각종 감사율을 receipt 오류 확률로 사용하지 않으며 OEM 원자료가 없으면 not found 유지 | https://doi.org/10.1287/mnsc.1070.0789 ; https://doi.org/10.1080/09593969.2025.2608729 ; https://doi.org/10.1080/21693277.2017.1322543 |
| 봉인 trace와 폐루프 평가를 분리하고 재현 seed·축소 반례·물리 부족 gate를 저장; 보고 coverage 개선과 실제 부족 악화의 동시 발생은 탈락 | 본 보고서 §8.3–8.5의 합성 정답 및 §9의 프로젝트 판정 제안; https://fast-check.dev/docs/advanced/model-based-testing/ ; https://github.com/TianyiPeng/InventoryBench/blob/main/eval/README.md ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
