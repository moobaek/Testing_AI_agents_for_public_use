---
id: Q138-webgpt-practice
question_id: Q138
domain: logistics
source: webgpt-practice
title: 우선순위 스케줄링의 기아 방지 — 에이징 · 최대 대기 보장
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — Claude 가 이웃 연구 갈래에서 뽑음(그록 탐색은 시간 초과)
---
# Q138 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q138 보완 연구 보고서 — 자동차 상류 납품 기아 방지: 실제 운영 계약, 예약 용량, 예외 관리

조사일: 2026-11-29. 조사 방식: 일반 채팅에서 직접 웹 검색, 공식 문서 및 운영기관 원문 확인. Deep Research 미사용.

## 0. 요약과 기존 보고서와의 차이

기존 master의 research-loop/results/Q138/webgpt.md (blob f6296613d9a891e6bc209b644f998149c0699408)를 GitHub 플러그인으로 읽었다. 해당 보고서는 Kleinrock의 누적 우선순위, MLFQ, OCF, MaxWeight, GPS/WFQ, DRR, 서비스 곡선, leximin의 이론 및 TAKT 실험을 이미 충분히 다룬다. 본문은 그 결과를 다시 조사하는 대신 **현업에서 계약을 어떻게 표현하고, 예약한 자원을 어떻게 다른 작업에 빌려주며, 예외를 어떻게 감사하는가**에 집중한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q138/webgpt.md

**핵심 결론 [제안]**: 기존 배차 점수(비용 절감/시간)를 유지하되, (1) 공급계약·시간창·물리 제약, (2) 고정된 보호 기한 및 예약 서비스, (3) 사용하지 않는 예약의 조건부 빌려주기(backfill), (4) 잔여 용량의 경제성 점수라는 운영 계층을 분리하라. 특히 조립 긴급 건에 상한 없는 우선권을 주지 말고, 상류 배송의 예약을 일반 작업이 침범하지 못하도록 하라. 단, 고장 및 수요 초과로 예약 이행이 불가능하면 미충족을 보고하고 계약을 재계획해야 한다. 공급 자체를 없애거나 시간창을 슬쩍 바꾸는 것은 해결이 아니다.

| 현업 근거 | TAKT에 추가되는 결정 | 근거의 강도 |
|---|---|---|
| BMW 구매조건, VDA 4984/4945, VW EDI | 요구·예약·실제 출고·입고 이벤트를 분리하고 납품 약속을 보존 | 자동차 계약/협회 권고/공개 운영 자료 |
| AIAG/Odette MMOG/LE, LK03 | 서비스 수준, 수량/시간 정확도, 예외 코드, 원인·조치 감사 | 업계 평가 도구 및 KPI 권고 |
| SAP EWM, IBP 및 Oracle ASCP | 최종 출발가능 시각, 부족률, 주문 단위, 우선순위 영역별 공정성 | 상용 제품 기능; 자동차 배차 무기아 증명 아님 |
| IETF, Cisco/Juniper QoS | 최소 보장·최대 독점·잉여분 배분을 별도 레버로 관리 | 기술 권고와 제품 구현 |
| Slurm, NERSC, OLCF | 대기 우선권, 적격 대기, 과다 투입 제한, 예약 보전 backfill | 운영자 공개 정책 및 벤더 기능 |
| Kubernetes APF, Kueue | 예약과 대여를 구분하고 예약 순간에 자원 장부 차감 | 공개 구현 및 API 계약 |
| Gurobi | 사전식 다단 목표의 오차·타임아웃 명시 | 상용 최적화기 동작 규약 |

위 표의 근거 URL과 적용 제한은 각 절에 명시한다. **자동차 OEM별 실제 starvation 임계치, 최소 상류 차량 지분, leximin 사용 여부, TAKT에서의 성능 개선량은 not found**. 숫자를 임의로 현실의 설정값으로 추정하지 않는다.

표기: [규정] 적용 범위에서 법적 의무; [권고] 표준화 단체 또는 협회 지침; [계약] 해당 공개 계약 문서; [제품] 벤더가 설명한 구현/설정; [운영] 운영기관 공개 정책 또는 OEM 자체 보고; [제안] 프로젝트에 대한 독자적인 설계/실험; [미확인] 이번 조사에서 근거를 찾지 못함. 벤더 문서는 기능의 존재에 대한 근거이지 모든 고객이 사용하는 설정이나 인과 효과의 근거는 아니다. 적용 연구 논문을 새로 열거하지 않는 이유는 이번 시각이 표준·운영 문서 중심이며 기존 보고서의 논문 조사를 중복하지 않기 위해서다.

## 1. (a) 현장에서 보호할 대상 및 결정 당시 정보

### 1.1 자동차 인바운드: 납품 요청은 점수보다 앞선 계약 객체

[계약] BMW Group, International Terms and Conditions for the Purchase of Production Materials and Automotive Components (IPC), 2022-12-01판, 정의 및 §3.3–3.4, §4.3. 납품지·수량·날짜 및 해당되는 경우 시각을 납품 스케줄로 정하며, 계약에 지정된 JIT/JIS를 지킨다. 공급 차질 위험이 구체화하면 공급자는 조치하고 구매자에게 지체 없이 알린다. 발송 준비 통지에 VDA 4933을 사용하도록 정한다(별도 합의 가능). 별도의 공급자 물류 요구사항은 B2B 포털에 있다. 이 계약의 공개 PDF로부터 일률적인 시간 단위 기아 상한을 알아낼 수는 없다.
https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf

[권고] VDA AK KIT, VDA 4984 v3.0 (2022-03-30), Data transfer of Delivery Instructions. 완성차→부품 공급자뿐 아니라 공급자→전단 공급자의 납품 지시 전달도 대상이다. 따라서 upstream 자체를 독립적인 납품 계약의 상대방으로 관리하는 방식은 공개 산업 인터페이스와 정합적이다. 이것은 배차 점수의 수학적 공식은 아니다.
https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03

[권고] VDA 4945 v3.0 (2022-03), Transport status report with EDI. 발송부터 중간 환적과 최종 수령까지 운송 상태를 전달하는 통일 인터페이스이다. v3.2 (2026-10)의 공개 카탈로그도 검색되었으나 본문 접근에 실패했으므로 v3.2의 상세 필드 변경은 not found.
https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.0---2022-03
https://www.vda.de/en/news/publications/publication/vda-4945---transport-status-report-with-edi-v-3.2-2026-10

[운영] Volkswagen Konzernlogistik, Change Management Logistics Service Provider EDI 2023, 슬라이드 8의 흐름: VDA 4984(수요/납품 지시) → VDA 4933 T1(운송 요청) → VDA 4987(실제 발송 통지) → VDA 4945(운송 중 사건) → 수령. 공급자와 운송사, 수령자가 생성하는 기록이 구분된다. 이 자료는 전체 Volkswagen 그룹의 상세 최적화 코드가 아니라 공개 EDI 전환 지침이다.
https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf

[제안] 우리의 작지(work order)는 생산 지시이며, 위 인터페이스의 운송 요청과 구분한다. 점수가 낮은 상류 요청에 대해서도 다음 정보를 해당 시각에 공개된 버전으로 저장한다. 기존 원장에 물리 lot가 없더라도 계약 수량 원장만으로 계측할 수 있다.

| 필드 | 기호/단위 | 운용 목적 |
|---|---|---|
| 원 요청 ID, 수정 버전, 부모 ID | 식별자 | 분할·병합·납기 변경 뒤 원래 약속을 감사 |
| 발행/공개, 준비완료 | $r_j,a_j$ [tick] | 실제 정보 공개와 서비스 적격 여부를 분리 |
| 출고처·입고처·품목·운송 단위 | $(o_j,d_j,m_j)$ | 차량·도크 적합성 및 흐름 키 |
| 약속 수량, 실제 입고 누계 | $q_j,Q_j(t)$ [해당 품목 단위] | 예약과 입고 성과를 구별 |
| 허용 입고 시간창 | $[e_j,l_j]$ [tick] | 너무 이른 입고와 너무 늦은 입고 분리 |
| 예상 소요·예약 자원 | $\widehat L_j(t)$ [tick], 차량·기사·도크 ID | 안전한 예약, backfill |
| 최초 확정·발송·입고 | $b_j,p_j,c_j$ [tick] | 결정 단계와 물리 완료 분리 |
| 가용 여부·사유 | FEASIBLE/BLOCKED/UNKNOWN | 자재 미준비, 기사 휴식, 도크 충돌, 탐색 실패 구별 |
| 보호 시각 및 누락 기회 수 | $h_j,k_j$ [tick, count] | 예외의 발생과 조치를 기록 |

원장 상태 권고: RELEASED → READY → RESERVED → DISPATCHED → RECEIVED(전량) 또는 OPEN_PARTIAL. 예약 취소는 CANCELLED_RESERVATION이며 원 요청의 미입고 수량은 그대로 유지한다. 원 계약 자체의 취소와 차량 예약의 취소를 구별한다. 변경된 고객 지시는 신규 버전으로 남기고, 보고서에서는 당시 유효한 버전과 최초 계약 기준을 모두 볼 수 있게 한다. 위 필드명은 VDA 규격의 실제 세그먼트 명칭이 아니라 시뮬레이터 설계 제안이다. 근거: 위 VDA/VW 자료와 BMW 계약.

### 1.2 Latest Starting Date(LSD): 기다린 시간과 별도의 납기 위험 신호

[제품] SAP, Resource Management in SAP EWM, Distributing Work to Resources (공식 학습 문서, 발행연도 미표기). 리소스의 작업 적합성과 큐 배정을 확인한 후 latest starting date 오름차순, 실행 우선순위 내림차순을 적용한다. 큐 순서에 따른 선택은 앞 큐가 비거나 할당 불가할 때 뒤 큐로 넘어간다. 작업을 건너뛰는 예외 SKWO는 영구 삭제가 아니다. LSD는 기한과 계획 실행·이동 소요를 이용한다.
https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources

[제품] SAP S/4HANA EWM 2025 FPS01 (2026-02), Creation of Warehouse Tasks for Warehouse Request: 이동 작업의 표준 소요는 품목, 수량, 운송 단위 및 공간적 요인에 따라 산정되며, 작업 묶음은 개별 작업시간과 필요한 준비·이동 시간을 포함할 수 있다.
https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/7fcccb53ad377114e10000000a174cb4.html

[제안] SAP의 LSD 개념을 도로 운송으로 확장한다. 원문 공식은 작업 기한에서 계획 실행·이동 시간을 빼는 것이고, 아래는 TAKT의 확장형이다.

$$
\widehat L_{jv}(t)=\widehat T_{\rm pickup}+\widehat T_{\rm road}+\widehat T_{\rm unload}+\widehat T_{\rm legal}+\widehat T_{\rm wait},\quad
LSD_{jv}(t)=l_j-\widehat L_{jv}(t),\quad
slack_{jv}(t)=LSD_{jv}(t)-t.
$$

각 시간은 tick, $v$는 현재 후보 차량/기사 조합, $l_j$는 당시 공개된 최종 입고 허용틱. 휴식과 대기 항목은 중복 없이 계산한다. 합짐이면 해당 요청의 도착까지의 계획 시간을 쓰고, 차량의 전체 점유시간과는 따로 기록한다. $slack<0$이면 예측상 기한이 이미 위태롭다. 예측이 정확하다는 보장은 없다.

**중요:** LSD는 나이(age)와 다르다. 매번 조립에 촉박한 작지가 들어오면, 납품기한이 먼 상류 원자재는 계속 뒤로 밀릴 수 있다. 이 때문에 LSD는 긴급도 레버로 쓰고, 원 요청의 고정 보호 시각 또는 예약 계약을 별도로 둔다. SAP의 큐 순서 자체를 무기아 증명으로 읽지 않는다.

### 1.3 표준이 말하는 성과, 기존 TAKT 장부가 말하는 성과

[권고] AIAG/Odette, Key Performance Indicators for Automotive Supply Chain Management, LK03 v2.01, May 2020, §2 및 Appendix A. 납품 정확도는 요구 수량과 요구 시점 대비 실제 수량과 시점으로 평가하고, 운송·정보·협력 등 예외는 따로 분류한다. 측정 기간 및 허용 편차는 계약에 맞춰 결정하며, Appendix A의 한 정의는 정확한 측정 기간 수를 관련 측정 기간 수로 나눈 백분율이다. 원문 p.20.
https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

$$
DA_{\rm period}=100\frac{N_{\rm accurate\ periods}}{N_{\rm relevant\ periods}}\ [\%].
$$

[제안] LK03의 사고방식을 적용하되, 다음 세 지표를 혼동하지 않는다. 실제 측정 기간과 원장 귀속 기준은 프로젝트에서 동결한다. $J_H$는 평가창 내 납품 약속 집합, $O_H$는 평가창 내 납기인 작지 집합. $Q_j([e_j,l_j])$는 해당 시간창에 귀속된 실제 입고량, $c_o$는 작지 종료틱, $d_o$는 작지 납기틱이다. 초기 시점은 0이고 종료 시점은 $H$이다. 허용 조기입고, 수량 오차가 있는 판이라면 아래 예시의 정확 일치 조건을 실제 계약 조건으로 명시적으로 대체한다.

$$
DA_{\rm request}=100\frac{\sum_{j\in J_H}{\bf1}\{Q_j([e_j,l_j])=q_j\}}{|J_H|},\qquad
OTIF_{\rm TAKT}=100\frac{\sum_{o\in O_H}{\bf1}\{c_o\le d_o\}}{|O_H|}.
$$

두 식에서 분모가 0이면 N/A. 첫 식은 본 연구의 납품 요청 지표이며 LK03 원문과 동일하다고 주장하지 않는다. 둘째는 프로젝트의 작지 정시율이다. 실제 업계 OTIF와 동일 분모가 아니다. 별도의 보호계약 위반율도 계산한다.

$$
GVR=100\frac{\#\{j:h_j\le H,\ b_j>h_j,\ j\text{가 보호계약의 대상}\}}{\#\{j:h_j\le H,\ j\text{가 보호계약의 대상}\}}.
$$

여기서 $h_j$는 배차 **이행 기한**이며 승격 시각과 구분한다. 아직 배차되지 않으면 $b_j=+\infty$로 기록한다. 물리 불가능 건도 전체 고객 서비스의 미충족에서 삭제하지 않고, 그중 알고리즘이 책임질 수 있는 조건부 위반을 별도 제시한다. 출처: LK03, BMW 계약, 기존 프로젝트 정의. 수식의 TAKT 확장은 제안이다.

## 2. (b) 자동차 지침·운영 사례: 실제 제약과 예외 관리

### 2.1 MMOG/LE와 공정거래 가능한 물류 계약

[권고] AIAG/Odette, Global MMOG/LE Introduction and Instructions v6.0 (2023-03), 자재관리 평가 도구. 2023 개정에는 부족·위기관리, 복원력, 하위 공급망 적용 확대가 포함된다. 제2장 조직/위기관리, 제3장 용량/생산 계획, 제4장 운송 및 제5장 재고·추적이 관련된다. IATF 16949와 목적을 연결하되 제품 품질 요구사항을 배차 알고리즘과 동일시하지 않는다. 도구의 라이선스는 별도이며 공개 안내문만으로 전체 감사 문항을 확인한 것은 아니다.
https://www.odette.org/mmognp/mmog_introduction_v6.pdf
https://www.odette.org/mmog/
https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline

[제안] 가드 규칙의 변경은 한 개의 스코어 레버 변경으로 끝내지 않고 다음의 운영 통제 객체를 남긴다.

- 흐름별 계약(service contract): 공급지–수령지–품목/운송군–시간창–최소 수량–보호 시한–적용 차량군–소유자.
- 용량 확인(capacity review): 보호 예약의 합이 해당 시간창의 합법적인 차량·기사·도크 공급을 넘는지 검사한다.
- 예외 로그: 아직 예약되지 않은 고령 요청, 누락 기회, 지연 예약, 실제 입고 실패, 대체 차량/외주 제안, 책임 귀속.
- 조치 확인: 예외가 감소했는지 실제 입고로 검증한다. 경고가 발생했다는 사실 자체를 해결로 보지 않는다.

[미확인] ISO·IEC·SEMI·ASTM·SAE·VDI 또는 IATF가 자동차 외부 트럭 배차에 공통 aging 계수나 starvation 상한을 정했다는 공개 직접 근거: not found. 이 절의 근거는 MMOG/LE와 VDA/Odette의 운영·데이터 기준에 한정하며 인증 적합성을 선언하지 않는다.

### 2.2 실제 공장 사례에서 무엇을 배울 수 있는가

| 사례 / 발표기관·연도·매체 | 확인한 운영 내용 및 숫자 | 전이 제한 / URL |
|---|---|---|
| Toyota Motor Corporation, 75 Years of Toyota, Production Parts Logistics 및 TPS 발전사 (기업 역사 웹사이트) | 필요한 품목·시점·수량의 pull을 전단 공정에도 적용. 전 공장 kanban 도입 1963년, 공급자 인출에도 1965년까지 확대. | 상류 요구량을 생산 소비와 연결하는 근거. Mikawa 실제 밀크런 주기나 starvation 상한 not found. https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html ; https://www.toyota-global.com/company/history_of_toyota/75years/text/entering_the_automotive_business/chapter1/section4/item4.html |
| BMW Group, 2025-01-16, 기업 뉴스 | Leipzig/Regensburg 지역 물류 홀과 공장 사이 전기 트럭의 부품 운송 사례. | 차량 기술·거점 간 이동이 실제 운영의 일부라는 근거. 일반/상류 예약 비율, 노선별 시간표, 동일 비용함수 검증 not found. https://www.bmwgroup.com/en/news/general/2025/new-electric-trucks.html |
| Škoda Auto, 2018-11-13, 보도자료 | Mladá Boleslav의 자동 소형 부품 창고 71,000 SLC 수용, 시간당 최대 580 SLC 입고 저장 및 같은 규모의 출고 피킹, JIS 공급. | 내부 창고 용량 수치이며 공장 간 트럭 대수·실제 입고 능력과 동일하지 않다. https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| Škoda Auto, 2020-09-29, 보도자료 | Kvasiny의 스타터 배터리 JIS 작업을 생산 홀 쪽으로 이전, 자동 공급·빈 포장 회수. | Mladá Boleslav의 운영 파라미터로 대입 금지; JIS/빈 포장 등 선행 제약의 사례. https://www.skoda-storyboard.com/en/press-releases/robot-delivers-just-in-sequence-parts-directly-to-the-production-line-at-the-skoda-auto-plant-in-kvasiny/ |
| Hyundai Asan, BMW Spartanburg | 동일 질문을 직접 뒷받침할 공식 배차 임계치, 실제 요청별 대기 로그: not found. | 미확인 수치를 OEM별 기본값으로 만들지 않음. |

이 자료는 OEM 자체 발표로, 기아 방지 효과의 대조 실험 또는 독립적인 수치 검증이 아니다. [제안] pull 기반의 유효한 상류 수요와 순서가 정해진 조립 수요를 구별하되, 실제 공정에 소모될 필요가 없는 요청을 보호 목표로 생성하지 않는다. 안전재고 확보와 JIS 순서 보존은 각각 제약이며 평균 수량만 맞추는 것으로 대체하지 않는다.

### 2.3 법적 제약은 보호 점수보다 우선

[규정] European Parliament and Council, Regulation (EC) No 561/2006, Articles 4, 6–8 (2006, 2024-12-31 통합본 참조). 아래는 적용 대상 운행에서 일반적인 주요 한도이고 예외·분할·주간 및 관할 규정을 별도 확인해야 한다.
https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/
https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en

| 항목 | 일반 규정 | TAKT 30초 tick 환산 (산술) |
|---|---:|---:|
| 연속 운전 후 휴게 | 4.5 h 후 45 min 이상 | 540 / 90 |
| 일 운전 | 9 h, 주 2회까지 10 h 연장 가능 | 1,080 / 1,200 |
| 정규 일 휴식 | 11 h 이상(단축 등 별도 조건) | 1,320 |
| 주 운전 | 56 h 이하 | 6,720 |
| 연속 2주 운전 | 90 h 이하 | 10,800 |

프로젝트 브리프에는 Leipzig의 4.5h/9h/45min/11h 기본값이 들어 있지만, 주간 제약 및 초기 운전시간 이력을 실제 구현이 전부 다루는지는 not found. 8.6일 판은 주간 경계를 지나므로 이전 이력 없이 법적 준수라고 결론 내리지 않는다. 일본·한국·미국 판은 현지 적용 규칙을 따로 설정할 것; 본 조사에서는 해당 규칙의 상세 최신 전문 및 차량·기사 적용 대상 확인을 완료하지 않았으므로 not found. 이 표를 다른 관할에 적용하지 않는다.

## 3. (b)(c) 운영체제 및 계산 자원: aging 단독보다 예약과 backfill

### 3.1 Slurm의 기본 설정은 무기아 스위치가 아니다

[제품] SchedMD, Slurm Multifactor Priority Plugin 및 slurm.conf (온라인 매뉴얼, 열람 2026-11-29). 적격 대기 시간, fair share, 자원 규모, 파티션, QoS 등의 가중 합을 사용하며 파티션 계층 및 사전예약 등은 점수에 앞서 고려된다. 가중치는 기본 0, PriorityMaxAge 기본 7일이며 age가 포화된다. 의존성으로 실행할 수 없는 작업은 일반 age 누적에서 제외되는 조건이 있다. 아래는 공개 공식에서 관련 항만 남긴 표현이다.
https://slurm.schedmd.com/priority_multifactor.html
https://slurm.schedmd.com/slurm.conf.html

$$
P_j=w_a A_j+w_f F_j+w_s Z_j+w_q QOS_j+\cdots-N_j,\qquad 0\le A_j,F_j,Z_j,QOS_j\le1.
$$

$w$는 관리자가 정하는 점수 가중치, $N_j$는 nice 보정점수, $A_j$는 정규화된 적격 대기 인자, $F_j$는 약정 대비 사용량 관련 인자, $Z_j$는 작업 규모 인자. 실제 제품의 모든 보정항을 표시한 완전식이 아니다.

[제안] 비교용 단순 aging 구현은 $A_j=\min(1,w_j^{eligible}/G)$로 둔다. 포화 후 가중치가 제한되어 높은 경제성 점수를 영원히 넘지 못할 수 있다. 7일을 30초 tick으로 옮기면 20,160틱으로 Leipzig 24,780틱 판의 대부분을 차지한다. 이는 단위 환산일 뿐 채택할 가드 수치가 아니다. Slurm의 실제 기본값은 프로젝트의 시간 규모에 적합하다는 근거가 없다.

### 3.2 실제 운영기관의 설정: NERSC와 OLCF

[운영] Lawrence Berkeley National Laboratory, NERSC, Job Scheduling 및 Absolute Beginner's Guide (온라인 운영 문서, 발행일 미표기). 일반 작업의 우선권은 분당 1씩 증가한다고 안내하고, 사용자별 age 누적 작업을 두 개로 제한한다. backfill은 기존 예약 스케줄의 시작시간을 바꾸지 않고 즉시 실행할 수 있는 낮은 우선순위 작업을 찾는다. 검색 문서에 association별 100개 작업 검토 제한도 명시된다. 우선순위 상승이 시작시각 보장은 아니며 새 높은 우선권 작업으로 계획이 바뀔 수 있다. Job Scheduling 본문 재열기 일부 캐시 오류가 있었으므로 검색에 색인된 공식 본문 및 Beginner's Guide로 확인하였다.
https://docs.nersc.gov/jobs/scheduling/
https://docs.nersc.gov/beginner-guide/

[운영] Oak Ridge Leadership Computing Facility (ORNL), Frontier User Guide, Job Priority by Node Count 및 batch 정책 (온라인 문서). 노드 크기별 age boost를 적용하며 사용자별 실행 적격 작업을 4건, 전체 큐 작업을 100건으로 제한한다. 공개 설정 예는 다음과 같다.
https://docs.olcf.ornl.gov/systems/frontier_user_guide.html

| 노드 수 | 최대 실행시간(h) | age boost(days) |
|---:|---:|---:|
| 5,645–9,472 | 12 | 8 |
| 1,882–5,644 | 12 | 4 |
| 184–1,881 | 12 | 0 |
| 92–183 | 6 | 0 |
| 1–91 | 2 | 0 |

이는 실제 운영 정책이지만 작업별 대기시간 상한이나 실제 대기 분포의 실측 표는 아니다.

[제안] 실무적 이전 포인트는 세 가지이다. 첫째, 후보가 물리적으로 준비됐지만 차량이 부족한 상태와 자재가 아예 준비되지 않은 상태를 별도 age 시계에 넣는다. 둘째, 한 공장이 주문을 여러 조각으로 생성해 승격 큐를 독점하지 못하게 원 계약 ID로 묶는다. 적격 front 제한을 시험하더라도 나머지 요청의 벽시계 대기와 원장 자체를 삭제하지 않는다. 셋째, 상류 예약 시각까지 안전하게 복귀하는 일반 작업만 빌려주기 후보로 허용한다. NERSC/OLCF 수치를 트럭에 직접 대입하지 않는다.

### 3.3 예약을 유지하는 backfill 설계

[제안] 보호 요청 $j$에 대한 차량 $v$의 시작 예약틱 $R_j$ 및 해당 차량의 다음 가용시각에 대한 보수적 추정 $F_v(p,t)$를 둔다. 보호와 충돌하는 일반 투어 $p$의 backfill 허용 조건:

$$
F_v(p,t)=t+\widehat\tau_p(t)+B_p+\widehat\tau_{v\to o_j}(t),\qquad F_v(p,t)\le R_j .
$$

$\widehat\tau_p$는 현재 위치에서 일반 투어를 끝내고 합법적으로 다시 사용 가능한 때까지의 tick, $B_p$는 지연 여유 tick, 마지막 항은 종료 위치에서 보호 픽업지까지의 이동 tick(이미 포함한 경우 0). 운전시간/휴식, 도크 시간창, 적재호환성도 통과해야 한다. 시간 외 자원 충돌이 있으면 위 부등식을 통과해도 불허한다. $B_p$는 독립적으로 검증한 상한 또는 명시된 확률 목표의 여유이며 보장 근거가 없으면 UNKNOWN. 실제 교통이 지연되어 약속이 깨질 수 있으므로 확정 후에도 재계획과 위반 계측이 필요하다.

예시(합성 단위검사, 현장 숫자 아님): t=0, 보호 차량 예약 R=120. 일반 투어 종료·복귀·여유 포함 100틱은 허용, 121틱은 불허. 그동안 다른 차량 또는 시간창을 사용하지 못하게 전체 차량을 고정하는 것은 피한다. 보호 작업이 준비되지 않았을 경우 예약을 즉시 삭제하거나 반복 연장하는 대신 사전 정의한 변경 규칙과 사유를 기록한다. 출처: NERSC backfill 개념(위 URL). 보장식은 TAKT 전용 제안.

## 4. (b)(c) 네트워크 QoS: 긴급 클래스의 소비 상한

### 4.1 표준화 지침과 제품의 직접 반례

[권고] J. Babiarz, K. Chan, F. Baker (2006), Configuration Guidelines for DiffServ Service Classes, IETF RFC 4594, Informational, §1.4.1.1–2. 우선순위 큐가 낮은 우선순위를 굶기지 않도록 수요 입장 통제, 사용률 제한, 네트워크 설계 등을 사용할 수 있다고 설명한다. 이는 Informational RFC로 인터넷 표준을 규정하는 문서는 아니다.
https://datatracker.ietf.org/doc/html/rfc4594

[제품] Cisco IOS XE, Quality of Service Configuration Guide — QoS Scheduling, Figure 8–9. 100 Mbps 링크에 무제한 priority 부하가 30 Mbps이면 다른 큐는 70 Mbps를 나눌 수 있지만, priority 부하가 100 Mbps이면 다른 큐 서비스는 0이 된다. 잉여분을 99:1로 나누어도 0은 해결되지 않는다. 조건부 policer 예에서는 경쟁 시 20 Mbps로 제한하고 경쟁이 없을 때는 더 많이 허용한다. 무제한 priority와 최소 보장 설정의 모순은 해당 IOS에서 거절한다.
https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/quality-of-service/quality-of-service/m_qos-scheduling.html

[제품] Juniper Networks, Junos OS, Understanding CoS Priority Group and Queue Guaranteed Minimum Bandwidth. 그룹 보장률의 합은 포트 용량 이하, 개별 큐 보장률의 합은 해당 그룹 보장률 이하이다. 그룹 또는 큐의 보장을 생략하면 하위 큐가 굶을 수 있다. 특정 strict-high 큐·그룹에서 보장률 조합 제한이 있으며 플랫폼 차이가 있다.
https://www.juniper.net/documentation/us/en/software/junos/traffic-mgmt-nfx/traffic-mgmt-qfx/topics/concept/cos-qfx-series-guaranteed-bandwidth-understanding.html

[제안] 네트워크에서 이식할 것은 특정 비율이 아니라 서로 분리된 설정 Min, Max, Excess이다.

- Min: 준비된 보호 흐름에 예약하는 양의 서비스량 또는 용량.
- Max: 다른 보호 흐름이 실제로 경쟁할 때 긴급 클래스가 가져갈 수 있는 용량 상한.
- Excess: 보호 계약을 만족시킨 뒤 남은 용량에 대한 경제성 점수.

공유 용량 자원 $r$에 대해 계획창 $I=[u,u+W)$의 법적 가용 용량 $C_r(I)$ [truck-tick, dock-tick 등 자원별 단위], 보호 예약량 $M_{g,r}(I)$를 정의한다.

$$
\sum_g M_{g,r}(I)\le C_r(I),\quad
X_{A,r}(I)\le C_r(I)-\sum_{g\ne A}M_{g,r}(I)
$$

두 번째 식은 다른 보호 흐름이 경쟁 중이고 단일 공유 용량을 서로 나누는 경우의 단순 상한이다. $X_{A,r}$는 긴급 조립군의 예약/점유 자원량. 시간창·차종·장소 호환성 때문에 이 합 조건은 충분조건이 아니다. 실제 경로와 도크 타임슬롯에서 예약 가능성을 별도로 확인한다. 예를 들어 트럭 3대가 있어도 특정 공급지에는 한 대만 들어갈 수 있으면 전체 가용량을 분모로 한 최소 지분은 허위 보장이다.

네트워크 policer는 패킷 폐기를 할 수 있지만 부품 납품은 폐기로 보호해서는 안 된다. 해당 시점의 긴급 투어 허가를 미루거나 다른 시간창·차량·외주 대안을 사용하고, 불가하면 미충족을 기록한다. 긴급 작업을 막았다는 수치만 보고 성공이라고 하지 않는다.

### 4.2 실무 전이: 고정 예약이 비효율을 만들 때의 조건부 대여

[제품] Kubernetes SIG API Machinery, KEP-1040, Priority and Fairness for API Server Requests, 2019-02-28 생성, stable v1.29. 저자 계정 MikeSpreitzer, yue9944882, wojtek-t, tkashem (KEP에 명시). API v1 PriorityLevelConfiguration의 용량 분할은 명목 동시성 좌석을 설정하고 일부를 다른 계층에 대여·차입하도록 허용한다.
https://www.kubernetes.dev/resources/keps/1040/
https://kubernetes.io/docs/reference/kubernetes-api/flowcontrol/priority-level-configuration-v1/
https://kubernetes.io/docs/concepts/cluster-administration/flow-control/

공식 API 정의를 변수로 적으면 다음과 같다.

$$
N_i=\left\lceil C\frac{s_i}{\sum_k s_k}\right\rceil,\quad
L_i=\operatorname{round}(N_i\ell_i/100),\quad
B_i=\operatorname{round}(N_i b_i/100),\quad
N_i-L_i\le C_i^{cur}\le N_i+B_i.
$$

$C$는 서버 동시 실행 좌석 수, $s_i$는 nominalConcurrencyShares, $\ell_i$는 lendablePercent (0–100, 기본 0), $b_i$는 borrowingLimitPercent (미지정이면 사실상 무제한), $N_i,L_i,B_i,C_i^{cur}$는 좌석 수. 반올림 처리 및 공동 용량 제약이 추가된다. KEP의 기본 구성 예: workload-high shares 40, lendable 50%; workload-low shares 100, lendable 90%; leader-election shares 10, lendable 0%; catch-all shares 5, lendable 0%. 공개 API에서 shares 기본 30. 실제 운영자가 설정을 바꿀 수 있으며, 하나의 좌석은 트럭 한 대와 같은 물리 단위가 아니다.

[제안] TAKT에는 명목 예약과 비대여 보호분을 분리하자. 계획창별로
$$
M^{floor}_{g,r}=M_{g,r}-L_{g,r},\qquad 0\le L_{g,r}\le M_{g,r}.
$$
$L$은 빌려줄 수 있는 용량 [자원 단위]. 정수 차량 수와 다르게 운송 서비스는 장시간 지속되므로, 실제 대여 실행에는 §3.3의 복귀 조건이 필요하다. 비대여분을 0으로 만들면 그 계층의 양의 최소 예약을 주장할 수 없다. 빈 차량이 있다고 해서 요청별 시간창 보장이 존재하는 것도 아니다. 보호 최소 예약을 지키면서 남는 자원만 빌려주는 구조를 먼저 평가한다.

## 5. (b)(c) 기업 계획 솔루션: 공정한 부족량, 사전식 목적의 구현

### 5.1 Oracle ASCP: 부족이 있는 동일 우선순위 내에서 fair share

[제품] Oracle E-Business Suite R12.2, Oracle Advanced Supply Chain Planning Implementation and User's Guide, Managing Distribution Plans 및 Setting Up Distribution Planning (온라인 문서, 발행일 미표기). 배분 방식으로 Current Demand Ratio, Fixed Percent, Safety Stock Ratio, Order Size, None을 제공한다. 일정 배분 bucket의 동일 우선순위 경쟁 수요에서 부족이 발생하고 관련 transfer 조건이 성립할 때 fair share 규칙이 적용된다. 고정비율은 목적지별 배분의 최소 목표이고 남는 물량을 FCFS로 처리할 수 있다. 주문 크기가 공급량을 초과하는 경우 등 실제 제품의 제약이 있으므로 정해진 비율을 언제나 정확히 달성한다는 뜻은 아니다.
https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T471624.htm
https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T471621.htm

[제안] 동일 품목의 요청량 $D_g$ [개]가 여러 목적지에 존재하고 공급량 $S$ [개]가 부족할 때의 이상적 수요비례 배분 참고식:

$$
\theta_g=\frac{D_g}{\sum_h D_h},\qquad x_g=\min(D_g,S\theta_g),\qquad S<\sum_hD_h.
$$

$x_g$는 계획 배분량 [개], $\theta_g$는 비율. 이는 Oracle의 전체 코드가 아닌 단순화된 목표식이다. 포장 정수, 차량 용량, 최소 수송 단위, 다른 품목 동시 필요 조건을 만족하는 실제 계획을 생성해야 한다. 상류를 낮은 고정 우선순위 계층에 두고 그 계층 내부에서만 공정 배분하면 조립이 전체 공급을 가져가는 현상은 여전히 가능하다. 보호 하위계층에 양의 용량을 직접 계약하는 것이 필요한 이유다.

### 5.2 SAP IBP: 선형 비용으로는 한쪽을 0으로 만들어도 동률

[제품] SAP Integrated Business Planning, Fair Share for Demands and Inventory (온라인 Help 문서). 부족분에 구간별 선형 벌점을 부여하고 부족 정도가 커질수록 한계비용이 증가하도록 설정할 수 있다. 공개 예시는 동일 수요 두 집합에 대해 미납품 0%,25%,50%,75%,100% 비용 0, 2,875, 6,125, 9,750, 13,750을 제시한다. 다른 예시에서 수요 각각 100, 공급 20일 때 0–10%,10–30%,30–60%,60–100% 충족구간의 선택이 10:10 분배에 유리하지만 넓은 최초 25% 구간에서는 20:0도 가능하다. 이것은 설명용 값이고 고객 실측 수치 또는 솔버의 절대 공정성 보장이 아니다. 공식 검색 색인 전문은 확인했으나 Help Portal을 다시 열었을 때 빈 텍스트였으므로 해당 범위를 넘는 구현 세부는 not found.
https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html

[제안] 이 원리를 기존 비용과 별도인 실험용 부족 비용으로 구현:

$$
u_g=1-\min(1,S_g/D_g),\quad
f_g(u)=D_g\sum_{k=1}^{m}c_{gk}\min\{[u-\eta_{k-1}]_+,\eta_k-\eta_{k-1}\},\quad c_{g,k+1}>c_{gk}>0.
$$

$D_g>0$은 기간 중 해당 품목의 유효 필요량 [개 등 해당 단위], $S_g$는 그 수요에 귀속된 실제 입고량, $u_g$는 부족률, $\eta$는 0에서 1까지 정렬된 구간 경계, $c$는 구간별 비용/해당 수량 단위. $D_g=0$인 흐름은 평가 대상 아님. 다른 품목은 원시 수량 합산이 아니라 무차원 부족률 또는 합의된 자원 단위로 비교한다. 이 보조 비용은 원래 평가 장부와 합치지 않고 최적화 내부 목표로만 사용한 뒤 기존 총비용을 별도 보고한다.

**한계 [제안의 수학적 성질]**: 구간 폭이 크면 같은 구간 내 한계비용이 같아 한 흐름을 아예 0으로 남겨도 동률이 생길 수 있다. 따라서 유한 기아 방지가 요구되면 구간별 비용만 사용하지 않고 예약/보호층을 둔다. SAP의 특정 구간 또는 15% 비용 증가 예를 현장 기본값이라고 선언하지 않는다.

### 5.3 Kueue: 지연 계측을 이용한 동시 예약 독점 방지

[제품] Kubernetes SIGs Kueue, Admission Fair Sharing 문서 및 Concepts. LocalQueue별 과거 자원 사용을 반영하고 사용량의 시간 감쇠와 가중치를 설정한다. v0.13부터 entry penalty로 예약/입장 직후 사용량을 반영하여 통계 갱신 전 대량 요청이 자원을 선점하는 문제를 완화한다. v0.20 이후 관련 예약 시점 accounting anchor 기능은 beta로 설명된다. 공개 설정 예시의 half-life 168h, sampling interval 5min, CPU:memory 가중치 2:1은 설명용 값이다.
https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/
https://kueue.sigs.k8s.io/docs/concepts/

[제안] TAKT에서는 입고 실적 원장과 예약 부채 원장을 분리한다. 동일 tick에서 투어를 여러 개 확정할 때마다 즉시 예약 자원을 차감해야 다음 후보가 이미 쓴 트럭·도크·부품을 중복 계산하지 않는다. 예를 들어 예약 소요 $a_{g,r}$ [truck-tick]를 그때 증가시키고, 취소 때 반환하며, 완료 때 실제 사용량으로 조정한다. 장기 사용의 감쇠를 쓸 경우 별도 연속 시간 계측에서
$$
z_g(t+\Delta)=2^{-\Delta/T_{1/2}}z_g(t)+(1-2^{-\Delta/T_{1/2}})\,u_g^{res}(t)
$$
를 비교용 후보로 두며, $z_g,u_g^{res}$는 동일 단위의 자원 사용률, $T_{1/2},\Delta$는 tick. 이 식은 Kueue 코드의 재현이 아니라 감쇠 원리를 이식한 후보이다. 예약 부채의 즉시 반영은 이 감쇠와 별도로 수행하며 이중 차감 금지. 실제 입고 부족량이 해결됐다고 예약만으로 기록하지 않는다.

### 5.4 사전식 최대-최소의 제품화: 정확한 목표 계층과 솔버 허용 오차

[제품] Gurobi Optimizer Reference Manual, Multiple Objectives 및 Multi-objective Attributes (온라인). 계층형 다목적 MIP는 우선순위별 단계로 최적화하고 이전 목적의 허용 악화를 관리한다. ObjNPriority 기본 0, ObjNRelTol 기본 0, ObjNAbsTol 기본 $10^{-6}$. LP의 reduced-cost 기반 처리에서는 상대 허용오차가 무시되고 절대값도 MIP의 직접적인 목적값 허용량과 해석이 다르다. 이는 설정/제품 동작에 대한 근거이지 차량 스케줄에서 최적해가 항상 제시간에 나옴을 보장하지 않는다.
https://docs.gurobi.com/projects/optimizer/en/current/features/multiobjective.html
https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/multiobjective.html

[제안] 실제 TAKT의 사전식 모델. 계획창의 feasible plan 집합을 $\mathcal X$, 보호 시한이 임박한 미충족 운송 단위 수를 $U(x)$, 활성 흐름 $g$의 무차원 충족도를 $y_g(x)$, 원 경제성 추정비용을 $\widehat J(x)$라 하자.

$$
\begin{aligned}
U^*&=\min_{x\in\mathcal X}U(x),\\
x^*&\in\operatorname{lexmax}_{x\in\mathcal X:U(x)=U^*}
\left(\operatorname{sort}_{\uparrow}(y_1(x),\ldots,y_G(x)), -\widehat J(x)\right).
\end{aligned}
$$

여기서 $U$는 hard guard를 충족하는 계획이 불가능할 때만 양수 허용(예외 기록), $y_g=\min(1,S_g^{plan}/D_g)$, $D_g$는 해당 창의 유효 계약량. 계획 충족도는 실제 입고 충족도와 분리. 단순히 각 공장의 이름 순으로 충족도를 우선화하는 것은 leximin이 아니며 정렬된 최악값부터 개선해야 한다. 정수 변수가 있는 경우 미충족 보호 건수의 고정 등식을 사용하여 높은 계층의 목적 악화를 막고, 다음 목적에 필요한 허용오차 및 solver status, bound, gap, 시간 제한을 남긴다. 솔버 타임아웃이 발생하면 hard guard를 검증한 기존 예약 계획으로 fallback한다. 계획이 존재하지 않으면 infeasible과 탐색 UNKNOWN을 구분한다. 출처: Gurobi 다목적 구현 문서. TAKT 목적식은 제안이며 Gurobi가 제공하는 특정 자동차 모듈을 발견한 것은 아니다.

## 6. (c) 수치의 출처, 적용 가능 범위 및 채택 금지 값

| 수치 | 의미·조건 | 자동차에 전이 여부 및 근거 |
|---|---|---|
| 4.5h/45min/9h/11h | EU 적용 운행의 일반 법정 운전·휴식 제약 | 해당 관할의 제약으로 적용, 예외 및 주간 규칙 확인. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 71,000 SLC, 최대 580 SLC/h | Škoda Mladá Boleslav 내부 자동 창고의 공표 규모/능력 | 공장 간 트럭 용량·기아 상한으로 전이 금지. https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| age 7일 포화, 가중치 기본 0 | Slurm 기본 설정 | aging 자체가 무기아 보장이 아니라는 점만 전이. https://slurm.schedmd.com/slurm.conf.html |
| 1점/min, 사용자당 aging 2개 | NERSC 운영 정책 | 적격 대기와 신규 투입 제한 개념만 전이. https://docs.nersc.gov/jobs/scheduling/ ; https://docs.nersc.gov/beginner-guide/ |
| 0/4/8일 boost, 적격 4개 | OLCF Frontier 크기별 실제 정책 | 자원 규모와 대기 가중치 분리의 예. https://docs.olcf.ornl.gov/systems/frontier_user_guide.html |
| 100 Mbps 링크, 30→100 Mbps 긴급 부하, 경쟁 시 20 Mbps 제한 예 | Cisco 구성 예시 | 20%를 상류/조립에 권고하는 숫자로 전이 금지. https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/quality-of-service/quality-of-service/m_qos-scheduling.html |
| lendable 0–100%, 기본 0; shares 기본 30 | Kubernetes API 값 범위 | 최소 보장과 대여분의 구분만 이식. https://kubernetes.io/docs/reference/kubernetes-api/flowcontrol/priority-level-configuration-v1/ |
| 168h/5min, 자원 가중치 2:1 | Kueue 설명 예시 | 회계 반영 지연에 대한 경계시험만 차용. https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ |
| 4구간, 예시 15% 구간 비용 증가 | SAP IBP 예시 | 부족률 분포에 맞춰 시험, 실제 공장 설정은 not found. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html |
| 절대 허용오차 $10^{-6}$, 상대 0 | Gurobi 다목적 속성 기본값 | 보호 건수는 정확 정수 검사. 시간 제한·최적성 오차 분리. https://docs.gurobi.com/projects/optimizer/en/current/reference/attributes/multiobjective.html |

[미확인] 실제 자동차 물류의 공통 최대 대기 시간, 기사·차량 예약의 최소율, 대여율, score aging 계수, 출발 시간 예측의 p95/p99 오차 범위, OEM별 보호 위반률, 정책 전후 독립 비교자료: **not found**. 이 값들은 우리 판의 계측 또는 실제 고객 계약을 받아야 확정할 수 있다.

## 7. (d) 공개 재현 자료, 코드 및 접근 조건

| 자료/저자·연도·발행처 | 접근 조건 / 무엇을 시험할 수 있는가 | URL |
|---|---|---|
| SchedMD Slurm 공개 소스와 매뉴얼 (지속 갱신) | GPL 계열, COPYING에 GPL v2 본문 및 일부 기여도구의 별도 조건 명시. 소스를 그대로 제품에 결합하기 전에 파일별 라이선스 검토. age·예약·backfill 참조. | https://github.com/SchedMD/slurm/ ; https://github.com/SchedMD/slurm/blob/master/COPYING ; https://slurm.schedmd.com/priority_multifactor.html |
| Kubernetes APF KEP-1040 (2019~, SIG API Machinery) | 공개 설계서와 테스트 계획. 명목 좌석, 대여, 큐 격리, 요청 폭 등 개념. 본 연구에서는 실제 Kubernetes 클러스터를 실행하지 않음. | https://www.kubernetes.dev/resources/keps/1040/ ; https://kubernetes.io/docs/concepts/cluster-administration/flow-control/ |
| Kubernetes SIGs Kueue 공개 소스 | Apache-2.0, 라이선스/고지 및 개별 의존성 조건 준수. LocalQueue 회계, quota borrowing, 다중 자원 보호 사례. | https://github.com/kubernetes-sigs/kueue ; https://github.com/kubernetes-sigs/kueue/blob/main/LICENSE ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ |
| John Wilkes, Google ClusterData2019, 2019 데이터/공식 GitHub 문서 | 8개 Borg cell, 2019년 5월 한 달, BigQuery 제공, 약 2.4 TiB 압축. 데이터와 문서는 CC BY 4.0. BigQuery 사용량에 따른 비용 가능성은 별도 확인. 작업 요청/사용 추적 및 과부하 패턴의 외부 스트레스 입력 후보, 자동차 도로 데이터 아님. | https://github.com/google/cluster-data/blob/master/ClusterData2019.md ; https://github.com/google/cluster-data/blob/master/README.md ; https://creativecommons.org/licenses/by/4.0/ |
| Odette/AIAG LK03 v2.01 (2020), MMOG/LE v6 안내 (2023) | 공개 PDF 열람, 저작권 및 별도 도구 라이선스. KPI 사례를 개별적으로 대조할 수 있으나 표 전체를 재배포하지 않음. | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.odette.org/mmog/ |
| Cisco QoS 및 Oracle/SAP/Gurobi 문서 예제 | 공개 읽기 자료, 상용 제품 소스/실행 환경 라이선스는 별도. 숫자와 정책 논리를 작은 합성 입력에 재구성 가능. 실제 고객 원시 로그 아님. | https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/quality-of-service/quality-of-service/m_qos-scheduling.html ; https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T471624.htm ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html ; https://docs.gurobi.com/projects/optimizer/en/current/features/multiobjective.html |

자동차 다단 공급망에서 주문 공개 시각, 실제 기사 가용성, 후보 점수, 모든 배차 누락, 실제 입고, 비용 원장이 동시에 제공되는 공개 데이터: not found. 기존 Q138 보고서의 VRP/PDPTW 벤치마크는 보완 수단이므로 여기에서 반복하지 않는다. Google trace를 이식하더라도 원시 컴퓨팅 작업을 OEM 트럭 운행 기록이라고 이름을 바꾸지 않으며 시간·자원 단위 변환 규칙을 공개한다.

## 8. (e) TAKT 재현 시험 — 운영 계약 중심의 추가 검증

### 8.1 실험 팔 및 사전등록

[프로젝트 입력] 1 tick=30초, Leipzig H=24,780 ticks, 종료까지 약 8.6일. 첨부 00-PROJECT-BRIEF.md(2026-11-28, 내부 잠정 요약)는 점수에 downstream 효과 누락 가능성이 있으며 미종료 작지의 지각비가 원장에 누락될 수 있다고 밝힌다. 실제 코드는 이번 조사에서 검증하지 않았다. 기존 보고서 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q138/webgpt.md

[제안] 기존 보고서의 A2 보호 FIFO를 참고 대상으로 두고, 이번에는 보호 규칙을 운영 관점에서 독립 요인으로 추가한다.

| 팔 | 변경 사항 | 분리하려는 효과 |
|---|---|---|
| P0 | 현재 배차 점수·운행 규칙 그대로 | 기준판 |
| P0-log | 계측만 추가 | 로깅으로 정책이 변하지 않는지 |
| P1 | 고정된 가드 시한 및 oldest eligible 보호 | 기존 보고서의 최소 변경안 |
| P2 | P1 + 최소 예약과 긴급 클래스 독점 상한; 대여 없음 | 보호 용량의 비용과 효과 |
| P3 | P2 + 안전한 backfill 및 조건부 대여 | 놀리는 보호 용량의 회수 |
| P4 | P3 + LSD 위험 경고와 입고 부족률 구간 목적 또는 leximin | 서비스 순위/경제성 추가 개선 |

P4의 두 목적은 별도 팔로 나누어 섞지 않는다. 점수 자체의 downstream 가치 개선도 별도의 요인으로 둔다. P0와 P0-log는 동일 외생 로그 및 결과 일치 확인 후 다음 팔을 실행한다. 예약의 최소량과 대여 상한은 임의 선정된 OEM 상수 대신 개발 판의 합법적인 자원 계획으로부터 산출한다.

개발 판: EU-LEIPZIG, 합성 소형 병목판. held-out: Škoda Mladá Boleslav 모형과 Hyundai Asan 모형을 제안한다. 전자는 유럽, 후자는 다른 관할의 판이라는 구분만 사용하며 실제 운영 차이를 추정하지 않는다. 해당 모형 및 관할별 차량 설정이 미검증이면 held-out을 실행하기 전 검증하고 누락은 기록한다. 예시 시드 ID: pilot 138900–138914, 개발 138000–138029, held-out 138200–138229 (기존 보고서의 개발/파일럿과 정합, held-out은 본 시각에서 별도 제안). 표본 수는 실험 설계 예시이며 충분한 검정력으로 입증된 수가 아니다. 이전에 같은 held-out이 튜닝에 사용되었는지 not found이므로 실제 manifest를 확인하고 누출이면 교체한다. 기존 확정 계약이 있으면 그 계약이 우선이다.

### 8.2 예약·대여의 운영 불변조건

[제안] 실행 가능한 후보군을 점수와 무관하게 판정한다. 보호 예약의 시각과 수량은 한 번 확정되면 점수로 취소하지 않으며, 변경은 상태 변화 및 감사 사유를 요구한다. 요청마다 최소 양의 실질 운송 단위 $m_j>0$ (예: 프로젝트에 존재하는 포장 또는 분할 단위)을 정의하고, 누적 입고 증가를 계측한다. 전체 분할 수가 유한하고 각 보호 단위의 앞에 유한 개의 호환 보호 단위만 존재하며, 모든 단위가 유한한 점유시간 후 완료되고 이후 새 보호 단위가 앞서지 않는 경우에는 기회가 계속 발생하는 한 각 단위가 처리된다. 이는 유한 선행 개수에 대한 귀납적 논증이지 확률적 실제 자동차 보장 정리는 아니다.

한 요청이 보호 상태가 된 시각 $p_j^*$부터 $n_j$개의 선행 보호 단위를 처리하고 자신의 호환 기회가 발생해야 한다면, **각 관련 기회의 간격에 독립적으로 입증한 상한 $T_{\max}$가 있고 그 기회가 선행 단위 또는 본인을 실제 처리한다는 전제**에서
$$
b_j-p_j^*\le(n_j+1)T_{\max}.
$$
$n_j$는 선행 단위 수, $T_{\max}$는 tick. 후보가 계속 미준비되거나 취소되거나 다른 자원을 필요로 해 진행하지 못하면 이 전제가 깨진다. 보호 예외마다 전제 충족 여부를 기록한다. 입고 보장에는 추가로 유효 운송/하역/검수 시간 상한이 필요하다. 수요 과부하에서는 모든 기한을 지킬 수 없으며, 유한 판에서 zero violation이 무한 기간의 절대 보장을 의미하지 않는다. 근거 착안: https://docs.nersc.gov/jobs/scheduling/ ; https://datatracker.ietf.org/doc/html/rfc4594 ; https://kubernetes.io/docs/reference/kubernetes-api/flowcontrol/priority-level-configuration-v1/ . 위 상한식은 본 보고서의 조건부 유도다.

### 8.3 공개 운영 예시를 이용한 결정론적 시험 (모두 미실행)

아래 값은 실제 공장 파라미터가 아니라 원리를 분리하는 합성 입력이다. H 및 time-window는 테스트별 작은 값으로 설정하고, 모든 선행 입고/작지 요구를 고정한 뒤 정책만 바꾼다.

| ID/근거 | 입력 | 예상 / 반증 조건 |
|---|---|---|
| C1 Cisco 무제한 priority | 단일 자원, 10틱 작업, 10회 기회, A(조립) 요청이 항상 있으며 U(상류) 2개 준비; P0에서 score A>U. P2에서 100틱 창에 U 최소 20 truck-tick 예약, 두 U가 각 10틱. | P0는 U=0 가능한 반례. P2는 적어도 U 두 개를 처리할 수 있는 예약을 실제로 사용해야 함. A가 전량 가져가면 실패. 비율은 실험 입력. |
| C2 NERSC backfill | 보호 예약 t=120, 자유 차량 t=0, 일반 투어의 안전 복귀 t=100 또는 121. | 100만 허용. 121을 허용하고 보호 시간 침범하면 실패. 미사용 예약이 없는데도 차량을 놀리면 P3의 효율 가설 검토. |
| C3 APF 대여/회수 | 합성 3대 차량, 한 대만 U와 호환. U 예약 1개, 다른 두 대 자유. A가 세 번째 차량을 요청. | U가 준비 중이고 호환 예약에 충돌하면 대여 불허, 충돌 없이 복귀하면 허용. 전체 fleet 평균 잉여가 있다고 허용하면 실패. |
| C4 SAP LSD와 예외 | U와 A 둘 다 마감 t=200, 예상 소요 U=80, A=20. U의 픽업지가 한동안 blocked, 이후 해제. | LSD U=120, A=180. U가 해제되면 원 예약/대기 유지. blocked일 때 불법 배차 또는 해제 후 신규 ID로 age 리셋하면 실패. |
| C5 SAP/Oracle 공정 배분 | 동일 품목 두 목적지 수요 각 100, 공급 20, 최소 포장 단위 10; 두 목적지 모두 배송 가능. | 10:10 가능. 좁은 최초 충족 구간 목적/보호 제약이 있는 팔에서 20:0 선택 시 목적 설정 또는 해 탐색 점검. 포장단위 20으로 변경하면 동등분배 불가능을 명시. |
| C6 Kueue 회계 지연 | 같은 tick에 2개 후보가 같은 트럭/도크/재고를 각각 사용, 첫 확정 후 두 번째 후보 재평가. | 중복 확정 0. 예약 후 취소 때 원장 반환 1회, 입고는 실제 발생 시점만 반영. 위반 하나면 실패. |
| C7 Gurobi 계층 목표 | feasible 투어 두 가지: U 보호 이행/경제비용 101 또는 U 위반/경제비용 100. | 보호 이행을 선택. 낮은 비용으로 보호를 포기하면 목적 계층 실패. 타임아웃 시 검증한 예약계획 또는 UNKNOWN. |
| C8 EU 휴식·수요 과부하 | 운전 540틱을 채운 기사만 U와 호환; 휴게가 아직 남아 있다. 별도 과부하판은 모든 창의 요구량이 용량 초과. | 휴식 위반 없는 재계획 또는 미충족 경보. 가짜 완료 또는 보호 분모에서 수요 제거하면 실패. |
| C9 종료/수정 계약 | H=100, U 기한 80 미입고, V 기한 120. U 예약 후 취소 또는 시간창 수정 발생. | U는 원 계약 미충족 표시; V는 아직 관측 기한 도래 전 별도 표시. 고객의 합법 변경과 정책의 임의 연장 구분. |
| C10 JIS와 조립 보호 | 조립에 A,B가 함께 필요하고 B의 상류 원재료 U가 보호 대상. A 긴급 요청 홍수, 예약한 U는 후속 생산과 재운송 필요. | U 실제 입고뿐 아니라 후속 생산/조립의 지표 추적. U만 보호하고 A를 새로 무기아 위반 상태로 만드는 경우 실패. |

C1–C3 근거: https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/quality-of-service/quality-of-service/m_qos-scheduling.html ; https://docs.nersc.gov/jobs/scheduling/ ; https://kubernetes.io/docs/reference/kubernetes-api/flowcontrol/priority-level-configuration-v1/ . C4–C7 근거: https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html ; https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T471624.htm ; https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ ; https://docs.gurobi.com/projects/optimizer/en/current/features/multiobjective.html . C8–C10 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://www.toyota-global.com/company/history_of_toyota/75years/data/automotive_business/production/logistics/production_parts/index.html .

### 8.4 전체 판: 무엇을 감사하고 무엇이 채택을 반증하는가

[제안] 정책 독립 난수의 동일 외생 시나리오로 짝을 만들고, 초기 재고와 법적 운전 이력을 동결한다. 공급 지연, 조립 긴급 홍수, 차종 호환 감소, 도크 병목을 개발판에서 하나씩 변경한 뒤 설정을 고정한다. held-out의 데이터와 수치는 튜닝하지 않는다. 기존 보고서의 paired 분석을 그대로 재사용하되 아래 실무 특화 지표를 추가한다.

$$
V_{g,r}(I)=[M_{g,r}^{due}(I)-X_{g,r}^{actual}(I)]_+,\qquad
F_{\rm borrow}=\frac{N_{\rm borrowed\ reservations\ breached}}{N_{\rm borrowed\ reservations}}.
$$

$V_{g,r}$는 실제 계약상 기한이 온 자원 서비스 부족량(각 자원 단위), $X^{actual}$는 실제 수행 서비스량이며 예약량이 아니다. $F_{\rm borrow}$는 대여로 보호 예약을 침범한 비율, 분모 0이면 N/A. 자원량과 부품 입고량은 별도 원장. 다차량 공유 투어의 물리 자원량을 요청마다 중복 합산하지 않는다. 사전 정의된 공통 배분 규칙을 쓰고 귀속량의 합이 실제 자원량을 넘지 않는지 검사한다.

| 계측 및 판정 | 분모/판정 기준 |
|---|---|
| 보호 요청 기한 위반율 | 기한이 관측 창 내에 있는 모든 보호 요청. 예약과 입고를 각각 계산. |
| 보호 예약 변경 | 원래 예약을 기준으로 변경 시각·사유·새 예약·미이행량 전부 기록 |
| 호환 기회 누락/대기 | 후보군 전체, 실제 미배차 지속시간, 가용 기회 수, 불가능·UNKNOWN 분리 |
| 보호 차입의 위반율 | 대여를 실행한 계약 수; 대여 때문에 약속된 자원이 지연되면 위반 |
| 긴급 클래스 실제 소비/상한 | 동일 자원·동일 시간창에 대해 계측, 경쟁이 있는 기간 별도 |
| 서비스·효율 | 상류/조립/최악 흐름의 DA, 기존 작지 OTIF, 정지·지각·연료 등 비용, 차량 유휴·도크 대기 |
| 종료 미충족 | 열린 운송의 잔량과 열린 작지 수. 고객이 수정한 약속 버전도 별도 보고. |
| 실행 비용 | 후보 검사/solver 지연의 p50/p95/max와 UNKNOWN·fallback 횟수, 30초 모형 tick과 실제 계산 wall time 구분 |

평가 장부의 원래 지각비는 완료된 작지에만 부과되므로, 다음 검사용 하한 비용을 모든 팔에서 함께 보고한다.
$$
J_{\rm adj}=J_{\rm original}+\sum_{o:c_o>H}\lambda_o q_o[H-d_o]_+.
$$
$\lambda_o$는 원 단위 지각률 [비용/(tick·개)], $q_o$는 해당 원장 기준 작지 수량. $c_o$는 작지 종료(미종료면 무한), $d_o$는 납기. 이는 종료 뒤 최종 지각비의 추정이 아니라 H까지 누적된 미종료 작지 지각의 보정 하한이며, 기존 원장에 이미 부과한 항목이 있다면 중복 금지. 비완료의 비용 구조는 프로젝트 전제에 기반한다.

동일 seed pair $s$별 비교값 $d_s=Y_{P3,s}-Y_{P0,s}$를 저장하고 기존 Q138의 paired t/seed-level bootstrap 절차를 사용한다. $J$ 상대차는 기준 양수일 때 $100(J_{P3}-J_{P0})/J_{P0}$, OTIF 차는 percentage point. 실제 비용 비열등 마진과 OTIF 마진은 기존 판정 계약에서 취하며 현재 수치는 not found. 임의 숫자로 채택을 선언하지 않는다.

**하드 반증:** (1) 실행 가능한 보호 요청이 예약/검증된 호환 기회 상한을 넘김; (2) 보호 후보가 경제성 shortlist 때문에 소실; (3) backfill이 보호 예약을 침범했는데도 정상 처리로 집계; (4) 중복 자원 예약·허위 입고·법적 운행 위반; (5) 상류를 보호하면서 다른 보호 흐름의 계약을 일방적으로 무효화; (6) 불가능한 요청을 기록 없이 삭제하거나 horizon 말의 열린 작지를 성공으로 분류. 하나라도 발생하면 해당 구현의 주장된 계약 보장은 반증된다. 예측오차·구조적 용량 부족으로 가정이 성립하지 않더라도 실제 서비스 미충족에는 남긴다.

**사업 채택 반증:** P2가 P1보다 보호를 개선하지 못하면 고정 예약 복잡성의 필요성을 기각한다. P3가 P2보다 잉여 활용을 개선하지 못하거나 보호 위반을 늘리면 대여 규칙을 기각한다. P4가 보호/최악 흐름을 개선하지 않고 비용과 계산 부담만 높이면 추가 목적을 기각한다. 최종 held-out에서 비용·OTIF가 사전 허용 범위 밖이면 보호가 작동하더라도 경제적으로 채택하지 않는다. 데이터가 부족하거나 신뢰구간이 계약 경계를 걸치면 미확정으로 남긴다. 현재 이 실험은 설계만 했고 실제 효과는 not found.

## 9. 조사 한계 및 최종 판정

1. 기존 연구 파일을 읽어 중복된 학술 근거의 재서술을 최소화했다. 본 조사의 새로운 근거는 협회·OEM·벤더·운영기관의 공개 문서다.
2. BMW와 VW PDF는 검색 및 추출 본문을 읽었으나 PDF 스크린샷 조회가 캐시 오류로 실패했다. MMOG/LE와 LK03는 PDF 페이지 화면까지 확인했다. SAP Help Portal의 일부 본문은 검색 색인의 공식 텍스트에서만 확인했고 NERSC scheduling 재열기 및 VDA 4945 v3.2 본문도 접근 제한이 있었다. 따라서 해당 자료의 미확인 세부 설정, 전체 규정 준수 여부는 판단하지 않았다.
3. 사내 운영 매뉴얼, BMW B2B 세부 물류 요구사항, 전체 MMOG 평가 카탈로그, OEM별 계약치와 배차 원시 데이터는 not found. 공개 사례는 운영 방식의 존재를 확인한 것이지 상류 기아 감소의 인과적 추정이 아니다.
4. 실험 팔, 보호/예약 레버, seed, held-out 선택, 작은 시험값은 연구자가 제안한 것으로 사용자의 확정 결정이 아니다. 실험을 실행하지 않았고 현재 엔진의 후보 생성기 및 정책 코드도 변경하거나 검증하지 않았다.
5. 결론적으로 실무의 차이는 aging 계수 하나를 더하는 데 있지 않다. 약속 객체·예약 장부·상한·대여·예외가 명시된 운영 가능한 서비스 계약을 점수 앞에 두고, 불가피한 미충족을 숨기지 않아야 한다.

## 10. 최종 권고 → 우리 시스템에서 바꿀 것과 근거 URL

| 우리 사례에서 바꿀 것 | 뒷받침하는 출처 URL |
|---|---|
| 점수 이전에 납품 지시/수량/시간창/버전, 상류 자체의 약속을 기록 | https://www.vda.de/en/news/publications/publication/4984---data-transfer-of-delivery-instructions-v3.0-2022-03 ; https://www.bmwgroup-werke.com/content/dam/grpw/websites/bmwgroup_com/responsibility/downloads/en/2025/BMW_Group_International_Terms_and_Conditions_for_the_Purchase_of_Production_Materials_and_Automotive_Components.pdf |
| 예약·발송·실입고를 분리하고 운송 예외를 감사 | https://www.volkswagen-group-business.net/one-kbp-pub/media/shared_media/documents_1/electronic_data_interchange/edi_guidelines/transportstatus/Change_Management_Spediteure_4933_T1_T2_T3_T4_4945_V_1_en.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 준비/가용성, 최종 출발가능 시각, 기존 대기 및 예외 이력을 유지 | https://learning.sap.com/courses/resource-management-in-sap-ewm/distributing-work-to-resources ; https://slurm.schedmd.com/priority_multifactor.html |
| 긴급 클래스의 무제한 우선권 금지; 최소 예약·경쟁 시 최대 사용·잉여를 분리 | https://datatracker.ietf.org/doc/html/rfc4594 ; https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/quality-of-service/quality-of-service/m_qos-scheduling.html ; https://www.juniper.net/documentation/us/en/software/junos/traffic-mgmt-nfx/traffic-mgmt-qfx/topics/concept/cos-qfx-series-guaranteed-bandwidth-understanding.html |
| 예약 용량의 조건부 대여·회수, 합법 복귀를 침범하지 않는 backfill | https://docs.nersc.gov/jobs/scheduling/ ; https://kubernetes.io/docs/reference/kubernetes-api/flowcontrol/priority-level-configuration-v1/ ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 즉시 예약 회계, 입고 실적과 부채 분리, 과다 분할 독점 검증 | https://kueue.sigs.k8s.io/docs/concepts/admission_fair_sharing/ ; https://docs.olcf.ornl.gov/systems/frontier_user_guide.html |
| 공정 부족률을 별도 목표로 비교하고 사전식 보호 목적을 비용으로 상쇄하지 않기 | https://docs.oracle.com/cd/E26401_01/doc.122/e48756/T309464T471624.htm ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/09154e4f345c46edb1d74f782be4d9bd/8e1bfe4076ef410c8a285b3a7cc029c1.html ; https://docs.gurobi.com/projects/optimizer/en/current/features/multiobjective.html |
| 용량 및 예외 처리 검증, 납품 KPI와 작지 OTIF 구분, held-out에서 원장·보호 계약 동시 판정 | https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q138/webgpt.md |
