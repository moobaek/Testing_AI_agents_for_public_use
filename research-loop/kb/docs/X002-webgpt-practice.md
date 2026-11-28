---
id: X002-webgpt-practice
question_id: X002
domain: logistics
source: webgpt-practice
title: 초그래프 매칭의 안정성 한계
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #2 — 부족 품목이 균등해졌는데도 생산 기아가 남는 현상이 매칭 구조 자체의 제약인지 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X002 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X002 심화 보고서 — 다섯 보완 부품의 균형을 현장에서 어떻게 관리하는가

조사일: 2026-11-28 KST. 관점: 현장 실무, 자동차 공급망 지침, ERP/MES/WMS/APS/TMS 벤더 문서, OEM 및 물류 운영 사례. Deep Research 미사용.

## 0. 결론 및 범위

**권고: 하이퍼그래프 안정성 정리는 불가능성 검사에 사용하고, 실제 배차에는 납기·BOM별 확정 부족·예약·운송 중 수량·상류 공급 능력을 결합한다. 공급 생산을 제어하는 Kanban은 배차만 바꾸는 정책과 별도의 실험 팔로 취급한다.**

기존 일반 조사 원문을 GitHub master에서 읽었다. 원문은 독립 도착의 안정 영역, VQML, candy 반례, 29대 추상 차량의 순환/부족 순위/배송 상한 스윕을 상세히 다룬다. 이를 다시 쓰는 대신 현장 시스템이 실제로 제어하는 변수와 경계, 표준 지표 및 새로운 공급 연동 실험을 중심으로 보완한다.

- 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md
- 내부 브리프: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md
- 기존 실판 계측: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md
- 내부 장부 분석: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md

핵심 결과:

1. Toyota의 소비 연동 보충, SAP의 Kanban 제어 사이클, Odette의 VMI는 재고를 단순히 소비하는 정책이 아니라 **유입량 및 유입시점을 조정하는 운영 계약**이다. 외생 독립 유입을 가정하는 정리와 다른 모형이다. 근거: https://www.toyotasystems.com/en/product-service/special/kanban/ ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/d25fbd534f22b44ce10000000a174cb4.html ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf
2. SAP와 Microsoft 문서는 BOM 전체 및 필요시점의 자재 가용성과 생산자원 제약을 함께 점검하고, 작지 순서 및 예약에 따른 자원 경쟁을 취급한다. 따라서 모든 품목의 개수가 같은 것보다 **해당 시각에 실행할 작지의 완성 가능한 수량**이 중요하다. 근거: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html ; https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operation-scheduling-options
3. BMW Spartanburg 현장 인터뷰에는 JIS 재고를 공장뿐 아니라 트럭·공급사에서 함께 추적하고, 특정 공유 부품을 공장 간 재배분했을 때 생산/재고 영향을 시뮬레이션하는 사례가 있다. 이는 조립 재고만 감소한 것을 안정화로 판단하지 말라는 강한 실무 근거다. 다만 확률 안정성에 관한 수학적 증명은 아니다. https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032
4. 본 조사에서 별도 합성 29대 모형 405회(3 공급 시나리오 × 3 용량 × 3 정책 × 15 시드)를 실행했다. 공급을 그대로 두고 배송만 상한으로 제어하면 재고가 상류로 이동한다. 공급 생산까지 제한하는 대안에서는 전체 재고가 감소하지만, 일부 조건에서 정시율과 정지/지각 지표가 악화한다. 자세한 표와 실행 코드는 §7.
5. 실제 29대 TAKT 엔진에서 새 팔 실행 및 고정 총장부로 승패 판정: **not found / 미실행**. 기존 일반 보고서가 엔진과 원시 자료를 찾지 못했다고 명시했으며 이번에는 그 결과를 출발점으로 사용했다. 합성 운송 주기, 재고 목표, 생산 기회는 실제 OEM 보정값이 아니다. 실제 판에 공급 중단 레버가 허용되어 있는지도 not found.

### 증거 구분

- [표준] 공개된 국제 표준의 범위/정의 또는 산업 협회의 운영 지침. 수학적 안정성의 인증과 구분.
- [제품] 벤더가 문서화한 기능·설정·예시. 해당 기능의 존재에 대한 근거이며 모든 고객의 운영 실적이라는 뜻은 아님.
- [사례] OEM 발표, 서비스 설명, 담당자 인터뷰. 발표 시점·현장 범위가 제한되며 인과 효과나 안정성의 독립 검증은 아님.
- [이론] 검증한 논문 또는 공개 프리프린트. 별도 일반 보고서에 있는 상세 증명은 참조.
- [직접 도출/실험] 명시한 가정으로 계산 또는 실행한 값. 외부 산업 실적이 아님.
- [제안] 프로젝트에 적용할 계측, 판정, 구현. 표준이 해당 알고리즘을 의무화한다는 의미가 아님.
- [미확인] not found는 공개 검색 및 이번 접근 범위에서 확인하지 못한 상태.

## 1. 실무 표준의 역할과 공개 접근 수준

| 발행 주체·연도·문서 | 공개 확인 내용 | 우리 문제와의 관계 및 제한 | 출처 URL |
|---|---|---|---|
| AIAG/Odette, 2023, Global MMOG/LE v6.0 Introduction and Instructions | 공급망 프로세스 자기평가·개선, 용량계획·위기관리·하위 공급사까지 범위 확대 | 조립 단독보다 전 공급망을 평가해야 한다. 수학적 안정화 알고리즘/임계값은 not found. 유료 카탈로그 전 조항은 미확인 | https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now |
| AIAG/Odette, 2020, LK03 v2.01, Key Performance Indicators for Automotive SCM | 배송 정확도, ASN, VMI, 계약에 따른 측정점. §2.1 및 Appendix A 확인 | 시간·수량·이전 미달/초과를 별도 평가; 우리 작지 정시율과 분리 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| VDA, 2019, VDA 4901 v1.0, Grundbegriffe zum Datenaustausch in der Lieferkette | 일반 배송, VMI, JIT/JIS, 운송 주체 및 cross-dock에 관한 EDI 절차 지도 | 누가 유입을 통제하는지 식별; 규격은 운영 당사자의 계약을 대체하지 않음 | https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf |
| VDA, 2023, VDA 4985 v3.1; 2022, VDA 4986 v3.0 | JIT 지시 및 JIS call-off 전자 교환 | 품목별 납기/순서 제약의 근거. 실제 ERP의 개별 메시지 데이터는 not found | https://www.vda.de/en/news/publications/publication/vda-4985---data-transfer-of-jit-delivery-instructions-v3.1-2023-04 ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 |
| Volkswagen Group, 2025, VDA 4984 VW 적용 EDI 안내 | VW 1.9/2025-01, Porsche 2.0/2025-04 적용 문서 등재 | DELFOR의 실제 OEM별 적용 버전이 다름. 공급사마다 문서 버전과 계약 확인 필요 | https://www.vwgroup-supply.com/one-kbp-pub/en/kbp_public/information/communication_1/elelctronic_data_interchange__edi__neu/basicpage_for_general_pages__html_30.html |
| Odette/JAIF, JM01·JM02·JM03·JM05, 버전 2025, 2026-02 공개 | DELFOR, DELJIT, DESADV, RECADV 지침 | 예측, 확정 지시, 출하, 수령을 서로 다른 이벤트로 분리 | https://www.odette.org/resources/digital-messaging ; https://www.odette.org/process/delivery |
| ISO, 2014, ISO 22400-1·2, MOM KPI | 제조 KPI 용어, 구성, 공식·단위·시간 구조, IEC 62264 참조 | 물류 전체 비용의 최적화 또는 하이퍼그래프 안정 조건을 지정하지 않음. 22400-2 차기 판은 공식 페이지상 개발/승인 단계 | https://www.iso.org/standard/56847.html ; https://www.iso.org/standard/54497.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/75/87563.html |
| IATF, 2016 표준 관련 MMOG/LE v6 설명, 2023 | 품질경영과 공급망 평가의 상호보완성 | 품질 사용가능 여부와 배송 위험을 구분. IATF 인증 여부나 5종 안정성은 이 조사에서 판정하지 않음 | https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| VDI, 2014, VDI 3633 Blatt 1; 2020, Blatt 12 | 물류/자재흐름/생산 시뮬레이션 준비 및 평가, 시뮬레이션과 최적화 결합 | 현장 의사결정용 별도 검증 권고의 근거. 유료 본문 전 조항은 not found | https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-1-simulation-of-systems-in-materials-handling-logistics-and-production-fundamentals?trk=article-ssr-frontend-pulse_little-text-block ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-12-simulation-of-systems-in-materials-handling-logistics-and-production-simulation-and-optimisation |
| ASCM, SCOR Digital Standard, RL.1.1, 공개 페이지 연도 미표기 | 완벽 주문 이행은 시간, 완전성, 상태 및 문서 등의 조건을 포함 | TAKT의 정시 종료 비율을 SCOR 완벽 주문 이행과 동일시하지 않음 | https://scor.ascm.org/performance/reliability/RL.1.1?trk=public_post_comment-text |

SEMI/ASTM/SAE/IEC에서 본 문제(자동차 인바운드 5종 보완 부품의 확률적 매칭 양의 재귀, 수치 안정영역, 보편적 최적 버퍼)를 직접 규정하는 공개 조항: **not found**. ISO·IEC의 제조정보 계층을 언급한다고 해서 안정성 알고리즘을 규정하는 것은 아니다. 해당 표준들의 존재 자체를 부정하는 결론은 아니다.

열람 한계: MMOG/LE와 LK03 공개 PDF 추출 본문 및 화면 확인, VDA 4901 본문 확인(스크린샷 실패), 일부 SAP Help는 검색 색인 본문은 확인했으나 직접 열기에서 텍스트 0줄, Toyota/BMW/Hyundai 일부 공식 페이지 직접 열기 실패 또는 동적 본문 누락(색인에 노출된 내용만 사용). VDI 유료 본문과 VDA 개별 ZIP 내부 전 조항은 읽지 않았다. 출처 날짜가 없는 페이지에 임의 연도를 부여하지 않는다.

## 2. 현장의 하이퍼그래프: 확정 지시와 물리 흐름을 분리한다

### 2.1 클래스 및 에지 정의

[제안] 클래스 $i=(site,SKU,variant,usage\_status)$: 물리적 상호 대체가 가능하고 같은 장소/가용성 조건에서 사용할 수 있는 단위. JIS 서열이 서로 호환되지 않는다면 추가 조건 또는 별도 클래스가 필요하다. BOM 에지 $e$는 실제 승인된 완제품/중간재 배치 종류로, $A_{ie}$는 부품 i의 배치 e당 필요량(개/배치)이다. 현재 TAKT는 재고가 공장·품목별 수량이며 입고 후 개별 로트를 식별하지 않는다는 내부 브리프에 따라, 예약 추적은 가상 수량 배분으로만 구현한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://www.odette.org/process/ordering ; https://learning.sap.com/courses/production-integration-with-sap-s-4hana-ewm/staging-products-for-advanced-production-integration

| 계측 대상 | 단위와 정의 | 실무 대응 |
|---|---|---|
| $g_i(t)$ | 틱별 실제 공급 생산 완료 또는 외부 입고, 부품 | 공급사 실제 출고가능 재고 |
| $u_i(t)$ | 틱별 상차/발송, 부품 | DESADV/ASN 및 실제 상차 이벤트 |
| $v_i(t)$ | 틱별 검수 후 사용 가능 입고, 부품 | RECADV/입고/PSA staging. ASN과 동일 이벤트 아님 |
| $S_i,L_i,X_i$ | 공급사·운송 중·사용가능 재고, 부품 | 현물 상태. 품질 보류/야드/라인사이드 등은 필요 시 세분화 |
| $r_{iw}$ | 작지 w에 배정된 사용가능 수량, 부품 | SAP commitment, EWM single-order staging의 추상화 |
| $N_i(T),M_e(T)$ | 기간 T의 사용가능 입고 누계(부품), 배치 착수 누계(배치) | 실측 material flow |
| $d_{iw}(\tau)$ | 작지 필요시각 $\tau$까지 요구되는 구성품 수량, 부품 | 확정 호출, BOM 전개 및 요구일 |
| $\lambda_i,\mu_e$ | 평균 유입률(부품/틱), 배치율(배치/틱) | 관측치 $\hat\lambda_i=N_i(T)/T$는 정책의 결과일 수 있음 |

표의 대응은 설계 매핑이다. 근거: https://www.odette.org/process/delivery ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2d95c3180a974e0aad07556ee4d28e94/df7c0353a3442418e10000000a4450e5.html ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html .

### 2.2 EDI 메시지는 물리적 입고가 아니다

[표준] Odette의 ordering/delivery 문서에서 생산부품의 장기 구매계약과 실제 배송 호출을 구분하며, 예측 지시와 확정 지시를 별도로 보내거나 함께 표현할 수 있다. VDA 4901은 고객·공급사·운송사 및 직접 운송/합배송/다단계 cross-dock를 구분한다. 근거: https://www.odette.org/process/ordering ; https://www.odette.org/resources/digital-messaging ; https://www.vda.de/dam/jcr%3A1803f0ea-5d37-475a-91a3-04cb9451badc/VDA%204901%20DE%20-%20Datenaustausch%20in%20der%20Automobilindustrie%20-%20V1.0%20-%202019-12.pdf

[제안] 다음 구분을 적용한다.

| 이벤트 | 실물 보존식에 반영하는가 | 정책이 제어할 수 있는 것 |
|---|---|---|
| forecast/DELFOR | 아니오 | 이미 알려진 예측을 읽을 수 있으나 미래 실제 난수는 금지 |
| firm call-off/DELJIT, JIS 순서 | 아니오 | 기존 허용된 우선순위, 예약 및 배송 약속 |
| source ready | 공급 생산이면 $+g_i$ | 공급 생산 제어 권한이 있는 별도 팔에서만 |
| dispatch/ASN | 실제 상차에서 $-S_i,+L_i$ | 합법 후보 투어와 수량 |
| receipt/stage/useable | 실제 사용 가능 시 $-L_i,+X_i$ (검수/야드 중간 재고 별도 가능) | 도크·창고 작업 가능성에 따름 |
| consume | $-Am$ | 원래 수요·라인·BOM·품질 제약 내에서만 |

제어권의 범위가 실무적으로 가장 중요한 차이다. 공급사 생산, OEM 외부 주문, 차량 이동은 별도 레버이고 모든 결정을 배차기가 할 수 있다고 가정하면 안 된다.

### 2.3 보존식과 판정

[직접 도출] 손실·공정 변환이 없는 동일 부품 경계에서:

$$
X(T)-X(0)=N(T)-AM(T), \qquad
\frac{X(T)-X(0)}{T}=\hat\lambda-A\hat\mu .
$$

장기 재고 변화율이 0이라면 $A\mu=\lambda$가 필요하다. 단, 5종을 하나씩 쓰는 단일 BOM $A=\mathbf1_5$에서 $X_i-X_j$의 변화는 $N_i-N_j$로만 결정된다. 모든 부품이 같은 평균률이라도 독립 도착의 차이 분산이 계속 커질 수 있다. 관측 기간의 잔차를 정리의 조건과 혼동하지 않는다.

공급–운송–조립 전체 경계:

$$
S(t+1)=S(t)+g(t)-u(t), \quad
L(t+1)=L(t)+u(t)-v(t), \quad
X(t+1)=X(t)+v(t)-Am(t).
$$

$$
Z(t)=S(t)+L(t)+X(t),\qquad
Z(t+1)-Z(t)=g(t)-Am(t).
$$

배송만 바꾸는 팔은 $g$를 바꾸지 않는다. 동일 완료량이라면 전체 기말 재고는 동일해야 한다(동일 초기재고, 폐기/유실 없음). 품목 변환, 불량, 반송이 실제 존재하면 명시적인 물질수지 항을 더한다. 결품 때문에 생산하지 못한 제품은 별도 미완료 수요로 기록하며, 부품 단위 재고와 무차별 합산하지 않는다. 근거: 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md ; 이론적 배경 https://arxiv.org/abs/2607.18935 ; https://ideas.repec.org/a/spr/queues/v91y2019i1d10.1007_s11134-018-9593-y.html .

## 3. 벤더가 실제로 제공하는 레버: ATP·예약·유한 생산능력·Kanban

### 3.1 SAP: 전체 작지의 자재 확인과 순서에 따른 예약

[제품] SAP S/4HANA, 2025 FPS01(2026-02), How to Check the Component Availability: 여러 작지를 선택하면 표시 순서에 따라 구성품을 확인하고, 경쟁하는 부품은 앞쪽 작지에 먼저 확정한다. 기존 commitment를 지운 후 재확인할 수 있다. SAP 공식 교육에는 작지 생성과 release에서 검사 범위를 달리하는 예(계획 입고 포함 vs 사용가능 재고만 포함)가 있다. 따라서 ETA가 있다는 사실과 물리 착수 가능은 다르다.
https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html
https://learning.sap.com/courses/configuring-sap-s-4hana-cloud-public-edition-manufacturing-execution/configuring-material-availability-checks-for-production-orders_f4e899c7-b3f6-4748-928c-3579439b52dc

[제품] SAP Collective Availability Check: Results에는 작지 확정 비율(확정 작지량/작지량), 전체 확정 날짜, missing-parts status가 별도 출력된다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/e402b753128eb44ce10000000a174cb4.html

[제품] SAP EWM의 단일 작지 staging은 해당 작지에 재고를 귀속시키고, cross-order staging은 여러 요청의 자재를 합쳐 공급할 수 있다. 둘은 재고 유연성 대 예약 보호의 선택지다. https://learning.sap.com/courses/production-integration-with-sap-s-4hana-ewm/staging-products-for-advanced-production-integration

[제안] 가용성 계층:

$$
P_i(t,\tau)=X_i(t)+V_i^{firm}(t,\tau)-R_i^{other}(t,\tau).
$$

여기서 $V_i^{firm}$는 t까지 확인한 정보로 $\tau$ 이전 사용가능할 것으로 확정된 입고량, $R_i^{other}$는 다른 작지에 귀속된 양이다. 현재 틱 실행에 미래 입고를 더하지 않는다. 음수이면 shortage로 기록. 단일 작지의 확정 배치량(정수 배치):

$$
K_w(t,\tau)=\min\left(B_w,\min_{i:a_{iw}>0}\left\lfloor
\frac{[P_i(t,\tau)]^+}{a_{iw}}
\right\rfloor\right).
$$

$B_w$는 아직 착수하지 않은 요구 배치수, $a_{iw}$는 부품/배치. 여러 작지의 $K_w$를 독립 합산하면 공유 재고 중복이다. 공통 물량을 제약하는 정수 배정을 사용한다.

$$
0\le k_w\le B_w,\quad k_w\in\mathbb Z,\quad \sum_w a_{iw}k_w\le P_i^{pool},\quad
\max \sum_w h_w k_w .
$$

$h_w$는 고정 장부에서 유도한 비교용 우선순위 또는 납기/위험 점수로, 새로운 장부 비용을 추가하지 않는다. 계획된 k를 실제 착수로 바꾸기 전 반드시 물리 재고 및 라인 상태를 검사한다. 위 공식은 제품 알고리즘 공개 구현이 아니라 제품 기능의 프로젝트용 수학적 번역이다.

### 3.2 Oracle / Dynamics 365: 계획 제약과 실행 제약은 다르다

[제품] Microsoft Dynamics 365 Supply Chain Management의 Operations scheduling options는 유한 자재와 유한 자원 제약을 함께 사용하여 필요 수량과 생산 능력이 같은 시점에 확보되도록 일정계획할 수 있다. https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/operation-scheduling-options

[제품] Oracle Fusion Cloud SCM 26b에서는 constrained supply planning에 리드타임 제약과 공급사 capacity를 사용한다. 문서에서 일부 공급사 capacity는 soft constraint로 처리되어 필요한 경우 초과 계획이 가능하다. 대체 부품/대체 공급원/선행 생산도 제안한다. 이는 실행 시 능력 초과나 미승인 대체를 허용해야 한다는 뜻이 아니다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-how-you-plan-considering-material-constraints.html

Oracle 25c FIFO pegging은 기존 예약을 우선 존중하며 공급과 수요를 날짜별로 연결한다. 25d constrained safety stock 문서는 지정 수량 또는 days of cover를 사용하고 자원·자재가 부족하면 충족 시점을 늦출 수 있다고 설명한다. https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fausp/how-fifo-pegging-is-used-in-supply-chain-planning.html ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/overview-of-using-safety-stock-in-a-constrained-supply-plan.html

[제안] Oracle식 용량 초과나 대체 공급 제안은 infeasible 또는 별도 대안으로 표시한다. TAKT의 실제 법·차량·재고·도크 한도를 절대로 soft penalty로 바꾸지 않는다. 원래 허용된 법적 운전 조건과 기존 판정 계약을 보존한다. 이 비교에서 공급 생산과 조립 순서를 바꿀 권한이 없다면 운송 후보 점수만 변경한다.

### 3.3 Kanban: 필요한 유입만 만들도록 하는 별도 권한

[사례/제품] Toyota 공식 Virtual Plant Tour는 후공정 소비에 따라 전공정에서 가져오고, Kanban으로 공급사와 필요 수량 및 시점을 조정하는 방식으로 설명한다. Toyota Systems FY2024의 시스템 사례는 품목·위치·시간·수량을 지시하는 디지털 Kanban을 소개한다. https://global.toyota/en/company/plant-tours/production-system/ ; https://www.toyotasystems.com/en/product-service/special/kanban/

[제품] SAP Kanban Calculation은 카드 수와 컨테이너당 수량, 보충시간 및 수요를 계산하는 제어 사이클을 지원한다. sub-day scheduling의 단순식은 다음과 같다.

$$
n_i=\left\lceil \frac{\ell_i d_i}{q_i}\right\rceil ,
$$

$\ell_i$ 보충 리드타임[h], $d_i$ 평균 시간당 요구량[개/h], $q_i$ 카드/컨테이너당 수량[개], $n_i$ 카드/컨테이너 수. 실제 설정에는 수요 변동 안전계수, 공급원 대기 및 휴무일 완충, pull interval 반영이 가능하다. 단순식은 이 요소들을 모두 포함하지 않는다.

SAP 문서 예: 리드타임 4시간일 때 5개 카드(50부품), pull interval 4시간을 반영하면 10개 카드가 필요하다. 즉 10부품/컨테이너의 예에서 같은 평균 수요라도 배송 기회 시간의 이산성이 재고 목표를 배로 만들 수 있다. 이 값은 SAP 설명용 예시이지 BMW 혹은 TAKT의 권장값이 아니다. 출처:
https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/fc5ebd534f22b44ce10000000a174cb4.html
https://help.sap.com/docs/SAP_ERP/e4d7eb053c62465885b669e169116aa6/ff5ebd534f22b44ce10000000a174cb4.html

[직접 도출/제안] 고정 총 재고 목표 $H_i$를 사용하는 단순 소비 연동 생산 허가를 가정하면

$$
g_i^\pi(t)=\bar g_i(t)\mathbf1[Z_i(t)<H_i],
$$

$\bar g_i$는 가능한 생산 기회(합성 모형에서는 최대 1개/틱). 한 기회마다 1개만 생산하고 초기 $Z_i(0)\le H_i$, 내부 이동만 있는 조건에서 $Z_i(t)\le H_i$가 경로별로 유지된다. 그러나 미완료 수요 $B_w$까지 유계라는 뜻이 아니며, 부족 부품의 생산기회가 실제 수요보다 낮으면 수요 적체가 증가한다. 이는 논문의 독립 외생 유입이 아니라 **생산 허가의 피드백으로 도착률을 바꾸는 다른 시스템**이다. 생산할 의무가 이미 확정된 외부 작지를 취소하면 안 된다. 본 식은 실제 Kanban의 완전한 구현이 아닌 검증용 폐루프 추상화다.

## 4. 현장의 수치 및 적용 가능한 범위

| 현장/발행 주체·시점 | 확인한 공개 숫자 | TAKT 30초 틱 환산·해석 | 근거 |
|---|---|---|---|
| BMW Leipzig, Norbert Reithofer, 공장 개소 기자회견, 2005-05-13 | 현장 Supply Center에서 좌석/콕핏 등 맞춤 모듈 조립 후 서열에 맞춰 라인에 전달 | 상류 부품→모듈→조립이라는 계층적 BOM과 물류 경계의 실제 근거. 당시 설계 설명이지 오늘 29대 운영치 아님 | https://www.press.bmwgroup.com/usa/article/detail/T0017458EN_US/statement-by-dr-norbert-reithofer-opening-of-the-bmw-plant-leipzig-press-conference?language=en_US |
| BMW Regensburg, BMW Group 보도자료, 2024-10-29 | 57초당 차량 1대, 50대 tugger train 및 140대 STR, 약 10,000회/일 공장 내부 운송 | 57초=1.9틱. 우리 트럭과 공장 내 로봇은 별도 자원. 모든 내부운송을 30초 한 틱에 합치는 근거가 아님 | https://www.press.bmwgroup.com/belux/article/attachment/T0446014FR/623985 ; https://newsroom.bmwgroup.com/global/intelligently-connected-factory-bmw-group-plant-regensburg-drives-digitalisation-and-automation-of-logistics-with-cloud-based-traffic-control-system |
| Škoda Auto, Mladá Boleslav 공식 발표, 2018-11-13 | 자동 소형부품 창고 71,000 SLC 용량, 입고·출고 각각 최대 580 SLC/h | SLC는 상자이지 부품 또는 트럭이 아님. 도크/창고 처리량을 fleet 용량과 분리. JIS 순서 유지 | https://www.skoda-storyboard.com/en/press-releases/skoda-auto-opens-automatic-small-parts-warehouse-at-main-plant-in-mlada-boleslav/ |
| Toyota Systems, FY2024, 공식 사례 | 전 세계 연간 약 1천만 대 생산을 지원하는 Kanban 시스템(시스템 운영 규모에 대한 회사 발표) | Mikawa 특정 공장의 카드 수, 품목별 수요·리드타임 분포는 not found | https://www.toyotasystems.com/en/product-service/special/kanban/ |
| Hyundai Glovis, Parts Logistics, 공식 서비스 설명(연도 미표기) | 소량 빈번 배송, 통합물류센터, JIT/JIS 공급 서비스 | 아산 공장 전용 실제 배송주기, 차량 대수 및 목표 재고는 not found | https://www.glovis.net/en/home/business/logistical/parts-logistics |
| BMW Spartanburg, Automotive Logistics, 2023, Julia Fuchs 등 BMW 실무자 인터뷰 | JIS 공급사 약 30mi(50km) 이내 예에서 공장 보유 약 3h; call-off 3–8h, 운송 중 1–2h분, 전체 서열 부품 커버리지 평균 약 18h 기대; 10일 BOM을 매일 갱신 | 각각 360틱, 360–960틱, 120–240틱, 2,160틱, 28,800틱. 공장 내부 3h를 전체망 3h로 쓰면 안 됨. 적용 범위가 다른 평균/설명값으로 합산해 보정하지 않음 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 |
| BMW Spartanburg, BMW Group 공장 공식 페이지(연도 미표기) | 600개 초과 공급사, 약 1,300 truckloads/day, 약 700만 부품/day | truckload는 고유 차량 수가 아니고 해상/항공 공급도 존재; 29대 모델에 직접 환산 금지 | https://www.bmwgroup.jobs/content/grpw/websites/bmwgroup-werke_com/spartanburg/en.html |

Regensburg 사례는 공식 보도자료 검색 본문을 확인했으나 기사 직접 열기는 실패했다. Spartanburg 수치 중 커버리지·call-off에 대한 근거는 OEM 담당자 인터뷰를 실은 산업 전문 매체이며 표준값이나 현재 수치라고 볼 수 없다. 이 사례는 2023 기사이며 저자 이름은 이번 읽기에서 확정하지 못했다(not found). OEM 사례와 별개로 실판 29대의 정확한 용량·노선·품목별 도착 분포, 실제 안전재고 목표 및 업체별 계약 벌금은 **not found**.

[직접 도출] 실무형 coverage (시간 단위)가 균형과 더 관련 있다. 일정한 요구량 $r_i$[부품/h]일 때 $C_i=X_i/r_i$[h], 모든 입력이 필요한 한 BOM이면 $C_{\rm kit}=\min_i C_i$가 단순 병목 커버리지이다. $r_i=0$이면 N/A. 가변 수요일 때는 확정 요구 누계 $\sum_{t<\tau}d_i(t)$가 사용가능한 가용량을 넘는 최초 시각을 별도로 구한다. 이 식은 현장 사례에 등장하는 coverage 개념의 프로젝트용 정의이며 실제 BMW 소프트웨어의 내부 계산식은 not found. SKU별 원시 수량 동일화 대신 BOM 소요/시간 단위에서 비교한다.

## 5. 공급 KPI와 기존 장부를 분리

### 5.1 Odette/AIAG의 배송 정확도

[표준] LK03 v2.01 (2020) §2.1 및 Appendix A는 확정 배송량·시간이 있는 계약에서 품번별로 측정기간과 기존 미달/초과 상태를 함께 고려한다. 시간 기준은 계약상 측정점에 의존한다. 정확한 시간대와 수량이 맞아야 하고 이전 미달량을 단순히 메웠다고 현재 기간을 정상으로 판정하지 않는다. 물량 할당과 배송이 모두 없는 기간은 측정에서 제외한다. Appendix A의 집계식을 재표기하면:

$$
DA(\%)=100\frac{\sum_{(i,b)\in\mathcal E}{\bf1}[\text{품번 i의 구간 b 배송 정확}]}{|\mathcal E|},
$$

$\mathcal E$는 측정 대상 품번-구간 조합. 일·교대·시간 등 계약 구간을 사용한다. VMI에서 공급사가 min/max 목표를 관리하는 경우는 약속 수량/시간 대신 지정 시점의 재고 범위 준수로 측정한다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[제안] 보조 진단식 $VMI=100\sum_{(i,b)\in E}{\bf1}[min_{ib}\le X_{ib}\le max_{ib}]/|E|$. 원문 §2.1.7을 우리 계측의 명시적 비율로 표현한 것이며, 표준의 모든 예외 규칙을 구현했다고 주장하지 않는다.

### 5.2 TAKT 판정 장부는 그대로

$$
J=\sum_{p,t}c^{idle}_p{\bf1}[\text{기존 엔진의 자재 부족 정지 조건}]
+\sum_{w:c_w<T}r^{late}_w q_w(c_w-d_w)^+
+J_{\rm wage}+J_{\rm fuel}+J_{\rm depreciation}+J_{\rm holding}+\cdots .
$$

$c_w,d_w$는 종료/납기 틱, $q_w$ 주문량, $r^{late}$ 단가[비용/(제품·틱)], $c^{idle}$ 정지 단가[비용/(공장·틱)]. 원본 비용항과 시작·종료 경계는 엔진 계약 그대로 유지한다. $\mathrm{OTIF}=\#\{w: d_w\in[0,T),c_w\le d_w\}/\#\{w:d_w\in[0,T)\}$. 열려 있는 작지는 분자에서 제외된다. 본 OTIF는 작지 단위 정시 종료 지표이며 LK03 DA와 분모가 다르다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

보조 진단은 장부에 합산하지 않는다.

| 보조 진단 | 정의 | 무엇을 검증하는가 |
|---|---|---|
| 전체 부품 재고 면적 | $\sum_{t<T}\sum_i Z_i(t)$ [부품·틱] | 부족/잉여의 위치 이동 여부 |
| 위치별 면적 | $\sum_t S_i,\sum_tL_i,\sum_tX_i$ | 어느 경계에 쌓이는지 |
| 미완료 수요 | due-in-horizon 열린 작지 수와 잔량 | 재고만 낮추는 가짜 성공 |
| 마감시 지각 노출 | $\sum_{w:\mathrm{open}(T),d_w<T}q_w(T-d_w)$ [제품·틱] | 기존 종료 과금의 누락 진단. 비용 자체 아님 |
| 최초 부족/복합 부족 | 작지별 미충족 구성품 집합의 변경 시점·체류시간 | 부족 품목 교대 현상 |
| 물질수지 잔차 | $Z(T)-Z(0)-\sum_tg(t)+AM(T)$ | 실제 계측의 정확성 |
| 배송 정확도/서열 오류 | 별도 계약의 시간·수량·순서 | 운송 성과와 작지 성과 분리 |

내부 브리프의 29대 머무름 결과는 OTIF +3.06%p [2.07,4.11], 총비용 +3.27% [−2.31,+8.82], 빈 복귀 24.56%에서 거의 0으로 감소했으나 도크 대기 약 1.7배였다는 잠정 내부 측정이다. 유휴 차량 0인 틱의 비중 약 90%라는 맥락도 함께 본다. 이 숫자는 신규 밸런싱의 실적이 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

## 6. 이론과 실무 간 간극: 무엇을 적용하고 무엇을 금지할 것인가

세 seed URL을 다시 확인했다. 일반 조사에 있는 증명을 반복하지 않고 실제 적용 경계만 남긴다.

| 논문, 저자·연도·venue | 검증한 핵심 | 실무 경계 | 원문 URL |
|---|---|---|---|
| Youssef Rahme, Pascal Moyal (2021), Advances in Applied Probability 53(4), 951–980, A stochastic matching model on hypergraphs | 구조와 확률적 안정성 | 단일 조립 BOM은 복수 호환 매칭망이 아니다 | https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/stochastic-matching-model-on-hypergraphs/4224343660486E48DE9489C729134439 ; https://arxiv.org/abs/1907.12711 |
| Mohammadreza Nazari, Alexander L. Stolyar (2019), Queueing Systems 91, 143–170, Reward maximization in general dynamic matching systems | 부호 있는 가상 큐의 장기 보상과 물리 큐 제어 | 예약 가능성의 모델이지 실물 음수 재고나 확정되지 않은 생산 허용 아님 | https://ideas.repec.org/a/spr/queues/v91y2019i1d10.1007_s11134-018-9593-y.html ; https://doi.org/10.1007/s11134-018-9593-y |
| Fabien Mathieu (2026), arXiv 2607.18935v2, Online Stochastic Matchings: Stability on Hypergraphs | 독립 Poisson 외생 도착 및 논문 정책 조건하 $\lambda\in\operatorname{int}\operatorname{cone}(A)$ iff 안정화 가능; VQML | 생산·운송 제어 및 유한 능력, 수요, 납기 조건은 별도 모형. 동료심사 완료 및 최신 v3 전문 직접 확인은 not found | https://arxiv.org/abs/2607.18935 ; https://arxiv.org/pdf/2607.18935 |

[이론] 접속행렬을 $A\in\mathbb Z_+^{n\times m}$로 둘 때 cone 내부는 전체 $\mathbb R^n$의 내부이며, 양의 흐름과 full row rank로 검사 가능하다. 단일 5종 BOM에서 rank=1이므로 독립 외생 도착 전제하 양의 재귀 안정영역은 없다. 그러나 동시 공급/소비 연동 공급에서는 전제가 깨진다. 즉 이 결과는 실제 JIT가 실패한다는 증거가 아니라 공급 동기화가 중요할 수 있다는 진단이다. VQML 가상 큐의 간략식:

$$
q(t+1)=q(t)+a(t)-As(t),\quad
s(t)\in\arg\max_{s\ge0,\ s\in\mathbb Z^m,\ \|s\|_1\le2}q(t)^\top As.
$$

$s$는 논문 도착 epoch에서의 가상 활성 결정이고 이후 실물 도착을 예약에 할당하여 완성된 매칭만 수행한다. 논문 v2의 2회 budget은 29대 차량의 용량이 아니다. 실무 예약은 $r_{iw}\ge0,\ \sum_w r_{iw}\le X_i$ 등 물리량 제약을 지켜야 한다. 근거: https://arxiv.org/pdf/2607.18935 ; https://learning.sap.com/courses/production-integration-with-sap-s-4hana-ewm/staging-products-for-advanced-production-integration

[이론/수치] Mathieu v2 Proposition 4.2의 7클래스 candy에서 $\lambda^\alpha=(1,1,3\alpha,\alpha,3\alpha,1,1)$, $0<\alpha<1$ 안정화 가능이나 $\alpha<2/21$에서는 모든 즉시 매칭 정책 불안정. 클래스4의 성장률 하한 $\alpha-21\alpha^2/2$로 $\alpha=.05$에서 .02375/시간단위. 논문 Figure 2에서 ML의 경험적 경계 약 .45, 조건별 $10^7$ 도착이며 증명된 경계는 아니다. https://arxiv.org/pdf/2607.18935

실무에서는 이 구조를 찾기 전에 승인된 대안 BOM 및 공유 부품 경쟁 여부를 확인해야 한다. 즉시 매칭 반례는 5종 단일 BOM에 강제 대기를 넣으라는 뜻이 아니다. 기존 일반 보고서의 candy 행렬과 5클래스 반례를 회귀시험으로 재사용한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md

[직접 구성] 별도의 현장형 예약 최소 사례: 공용 부품 A, 기타 B,C,D,E. 합법 BOM 1=(1,1,1,1,0), BOM 2=(1,0,0,0,1). t=0에 A,B,C,D 각각 1, E=0. 작지1 이미 공개, 납기 10; 작지2 역시 공개, 납기 1. t=1 E 도착, t=3 A 도착. 생산시간 0, 한 틱 1배치, 다른 수요 없음이라는 합성 가정. 즉시 작지1을 소비하면 작지2는 t=3 종료(2틱 지각). t=1까지 A를 보전하면 작지2 t=1, 작지1 t=3 완료(두 작지 정시). 단, 원래 규칙이 강제 착수라면 후자는 허용되지 않으며, t=0의 유휴/정지 과금 및 운영 계약을 검토해야 한다. 고정 장부 전체 우월성은 단가 및 기존 정지 조건 없이는 not found. SAP의 commitment 및 순서 제어를 시험하기 위한 단순 반례이지 실제 OEM 데이터가 아니다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html

[제안] 24,780틱은 206.5시간, 약 8.60일. 정상상태의 양의 재귀나 장기 보상 최대화는 납기 inside-horizon, 마감 미완료, 초기 버퍼·일시 정체가 지배하는 이 기간의 비용 승패를 보장하지 않는다. 추가 2T/4T 비교는 성장 방향 진단 전용이며 원래 장부 평가 기간 변경이 아니다. VDI 3633의 시뮬레이션/최적화 분리 및 결합 개요 참고: https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-12-simulation-of-systems-in-materials-handling-logistics-and-production-simulation-and-optimisation

## 7. 독립 합성 수치 검증: 29대, 배송 상한과 공급 생산 허가의 분리

### 7.1 가설과 실험 설계

기존 보고서가 수행한 외생 5종 스윕 및 29대 배송 상한 실험에 **공급 생산 제어 대안**을 추가하여 다른 현장 관점의 반증을 실시했다. 아래 숫자는 이 조사에서 실제 실행한 Python 3/NumPy/Numba 모형의 계산값이다. 실제 OEM 데이터를 추정한 것이 아니다.

- T=24,780틱, seed=1500–1514, 15짝. 5종 단일 BOM, 각 조립 초기 재고 8개, 상류/운송중 0. 외부 주문 Bernoulli .02/틱, 작지당 1키트, 납기 공개+120틱, 한 틱 최대 1키트 즉시 완료, FIFO. 외부 수요와 생산기회 tape를 동일 seed에서 공유.
- 생산기회 벡터 p: equal=(.02,.02,.02,.02,.02), surplus=(.025씩), scarce=(.025,.025,.025,.025,.015). 공급 시나리오 간 차이는 별도 명시된 민감도이며 정책 간 외부 주문/기회는 동일.
- 29개 추상 차량, R=240/290/360틱마다 차량당 1부품 배송 기회(위상 분산), lead time 120틱. 최대 배송률 $29/R$=0.12083, 0.10, 0.08056 부품/틱. 수요 충족에 필요한 평균 배송률은 장기적으로 .10(5×.02). 실제 차량 적재·운전·휴식·도크·노선의 대체 모형이며 법 준수를 주장하지 않음.
- P0(배송 균형): 가능한 상류 재고가 있는 품목 중 조립+확정 운송 중 수량이 가장 적은 부품을 운송. 고정 외생 생산.
- P1(배송 상한): P0와 같되 조립+운송 중 12 미만만 보충. 생산은 P0와 완전히 동일.
- P2(생산 허가 대안): P1에 전체 공급+운송+조립 재고가 품목별 20개 미만일 때만 주어진 생산기회를 사용하도록 추가. 공급 생산량을 의도적으로 제어하는 **별도 대안**이다. 기존 확정 공급 의무를 미이행한 것으로 간주해야 하는 상황에서는 금지. 생산 기회를 쓰지 않은 횟수를 숨기지 않고 기록한다. 이는 실제 Kanban 카드/용기 규정의 복제본이 아니다.
- 정책당 15회, 총 405회. 도착→생산→수요→조립→배송 출발 순서로 모델링. 장부는 정지 틱, 완료시 지각 주문-틱만 직접 계측한다. 차량 운행 원가 및 각 지역 재고 단가가 주어지지 않았으므로 합성 전체 장부는 not found.

새 실험의 유의미한 대조는 P1−P0(배송만의 영향) 및 P2−P1(생산 허가의 추가 영향)이다. P2−P0도 짝 차이를 출력했다. 기존 보고서와 수치 차이는 초기재고·난수·주기·정책 차이 때문에 직접 성능 비교할 수 없다.

### 7.2 결과 1: 서비스와 축약 비용 원량

표는 각 조건 15개 시드 평균, OTIF는 seed별 비율의 평균 [%], 완료/미완료는 작지 수, 정지는 틱, 지각은 종료시 집계한 주문-틱(각 주문량 1). 미완료에는 납기가 아직 오지 않은 주문도 포함한다. 별도 마감 시 지각 노출량은 이번 코드가 출력하지 않았으므로 not found.

| 공급 | R | 팔 | 완료 | 미완료 | OTIF | 정지 | 지각 |
|---|---:|---|---:|---:|---:|---:|---:|
| equal |240|P0|473.9|29.7|35.2|16534.4|246864.3|
| equal |240|P1|473.9|29.7|35.2|16567.5|246965.3|
| equal |240|P2|464.7|39.0|27.5|18369.6|316610.3|
| equal |290|P0|473.6|30.1|35.1|16577.7|248907.4|
| equal |290|P1|471.6|32.1|31.7|17328.9|277118.4|
| equal |290|P2|464.3|39.3|27.0|18484.9|323199.6|
| equal |360|P0|404.5|99.2|8.3|22599.1|817757.1|
| equal |360|P1|404.4|99.3|8.2|22599.9|819402.7|
| equal |360|P2|404.4|99.3|8.2|22599.9|819402.7|
| surplus |240|P0|503.7|0.0|98.1|658.7|3663.5|
| surplus |240|P1|503.6|0.1|96.5|1399.0|4631.4|
| surplus |240|P2|503.1|0.5|94.5|2081.5|6159.3|
| surplus |290|P0|493.1|10.6|66.0|9271.3|95856.0|
| surplus |290|P1|486.6|17.1|48.0|13758.9|145483.9|
| surplus |290|P2|486.6|17.1|48.0|13761.3|145483.9|
| surplus |360|P0|404.7|98.9|8.7|22528.9|813709.0|
| surplus |360|P1|404.6|99.1|8.6|22529.8|815631.7|
| surplus |360|P2|404.6|99.1|8.6|22529.8|815631.7|
| scarce |240|P0|375.7|128.0|8.1|22569.5|1015709.5|
| scarce |240|P1|375.7|128.0|8.1|22569.5|1015714.5|
| scarce |240|P2|375.7|128.0|8.1|22569.5|1015714.5|
| scarce |290|P0|375.7|128.0|8.1|22572.7|1016082.4|
| scarce |290|P1|375.7|128.0|8.1|22575.1|1016177.7|
| scarce |290|P2|375.7|128.0|8.1|22575.1|1016177.7|
| scarce |360|P0|373.4|130.3|6.1|23048.3|1042288.9|
| scarce |360|P1|372.7|130.9|6.1|23049.0|1045409.9|
| scarce |360|P2|372.7|131.0|6.1|23049.1|1045172.3|

### 7.3 결과 2: 위치 이동과 생산 허가

상류·조립·운송 중은 틱 평균 부품 수, 기말 합은 세 위치의 총부품 수, 생산 생략은 사용하지 않은 생산기회(각 1개), trips는 실제 배송 시작 회수. 아래 반올림 때문에 각 행 산술합에 소수점 차이가 있을 수 있다.

| 공급 | R | 팔 | 상류 평균 | 조립 평균 | 운송 평균 | 기말 합 | 생산 생략 | trips |
|---|---:|---|---:|---:|---:|---:|---:|---:|
|equal|240|P0|2.2|82.7|11.9|144.1|0|2472.4|
|equal|240|P1|54.0|31.5|11.5|144.1|0|2373.7|
|equal|240|P2|12.7|30.0|11.2|56.1|134.3|2324.1|
|equal|290|P0|26.7|58.9|11.8|145.7|0|2434.1|
|equal|290|P1|73.0|19.6|11.3|155.7|0|2348.9|
|equal|290|P2|21.7|22.1|11.2|57.6|134.5|2316.2|
|equal|360|P0|243.8|3.5|9.6|491.4|0|1994.1|
|equal|360|P1|244.3|3.5|9.6|491.7|0|1993.7|
|equal|360|P2|69.8|3.5|9.6|87.7|404.0|1993.7|
|surplus|240|P0|69.2|263.6|14.4|616.4|0|2979.5|
|surplus|240|P1|300.5|35.0|12.2|616.7|0|2525.2|
|surplus|240|P2|30.7|35.0|12.2|76.1|542.9|2521.9|
|surplus|290|P0|316.1|43.2|12.0|669.4|0|2475.1|
|surplus|290|P1|359.1|13.5|11.6|701.7|0|2410.5|
|surplus|290|P2|59.6|13.5|11.6|89.5|612.2|2410.5|
|surplus|360|P0|555.8|3.4|9.6|1111.1|0|1995.2|
|surplus|360|P1|556.4|3.4|9.6|1111.7|0|1994.6|
|surplus|360|P2|79.1|3.4|9.6|94.6|1017.1|1994.6|
|scarce|240|P0|10.4|492.7|13.7|1010.9|0|2841.8|
|scarce|240|P1|470.0|37.8|9.1|1010.9|0|1886.9|
|scarce|240|P2|27.8|37.7|9.1|76.4|934.5|1886.9|
|scarce|290|P0|191.8|313.2|12.0|1010.9|0|2474.1|
|scarce|290|P1|472.8|35.0|9.1|1010.9|0|1883.6|
|scarce|290|P2|30.6|35.0|9.1|76.3|934.6|1883.6|
|scarce|360|P0|430.8|84.1|9.6|1022.3|0|1994.9|
|scarce|360|P1|494.7|22.2|9.0|1025.6|0|1855.1|
|scarce|360|P2|45.9|22.3|9.0|78.4|947.5|1855.1|

### 7.4 짝 비교 및 판정

사후 탐색 비교 15짝, Student t 95% 평균 차이 구간의 반폭을 ±로 표기(다중비교 보정 없음). 단위는 위 표와 같고 OTIF 차이는 %p.

| 시나리오 | 대조 | OTIF | 정지 | 지각 | 기말 총재고 | 생산 생략 | trips |
|---|---|---:|---:|---:|---:|---:|---:|
|equal 290|P1−P0|−3.4±2.7|751.1±645.4|28211.0±19145.5|10.0±9.8|0±0|−85.3±20.3|
|equal 290|P2−P0|−8.1±5.0|1907.1±1321.9|74292.2±26496.3|−88.1±21.2|134.5±24.9|−117.9±30.6|
|surplus 240|P1−P0|−1.5±1.4|740.3±410.6|967.9±1059.9|0.3±0.7|0±0|−454.3±61.4|
|surplus 240|P2−P0|−3.6±2.7|1422.8±857.9|2495.8±2090.1|−540.3±54.2|542.9±55.2|−457.5±61.9|
|scarce 240|P1−P0|0±0|0±0|4.9±10.6|0±0|0±0|−954.9±54.5|
|scarce 240|P2−P0|0±0|0±0|4.9±10.6|−934.5±52.9|934.5±52.9|−954.9±54.5|

해석:

- scarce 240 P0→P1에서 조립 평균 492.7→37.8, 상류 10.4→470.0, 기말 합 1010.9 동일, 미완료 128.0 동일. 배송만으로 부족 원인을 없애지 못하고 위치를 옮겼다.
- scarce 240 P2는 기말 합 76.4로 실제 전체 재고가 낮아지지만 부품5 생산 능력 .015가 주문 .02에 못 미쳐 수요가 계속 막힌다. 934.5 생산 기회 생략은 공급 제어 대안의 효과이지 배송의 효과가 아니다.
- surplus 240 P2는 재고를 낮췄으나 OTIF 98.1→94.5%, 정지와 지각이 증가. equal 290도 유사. 고정 장부의 양의 정지·지각 단가에서는 해당 축약 비용 차이가 양수지만 운송/보관 절감액을 모르므로 전체 비용 승패는 not found.
- R=360이면 장기 배송 상한 .08056/5=.01611 키트/틱이 수요 .02에 못 미치므로 초기 버퍼를 소비한 뒤 모든 수요 서비스는 불가능하다. 기말 재고 감소와 수요 안정은 독립적으로 검사해야 한다.
- P2의 전체 재고 상한 100은 생성 규칙에서 보장된 것이고 양의 재귀의 실증은 아니다. 1T의 결과를 정상상태로 확대하지 않는다.
- 현재 실판은 29대에 고정되어 있고 기존 법·계약이 있으므로, 위 추상 차량의 R 변경을 실판에서 임의 구현하면 안 된다. 실판에서 생산 제어 권한이 확인되지 않으면 P2를 후보에서 제외한다.

수치의 1차 출처는 아래 재현 코드. 공급 연동 가설의 현장 근거는 Toyota Systems Kanban 및 SAP Kanban 문서(§3.3)이며 실험 결과에 관한 외부 인용값은 없다.

### 7.5 재현 코드

Python 3, NumPy 2.3.5, Numba 0.65.1에서 실행. 아래 코드는 사용한 계산을 그대로 포함한다. 별도 저장소 파일을 추가하지 않는다.

~~~python
import numpy as np
from numba import njit
T=24780
@njit
def run(u,d,R,policy,T):
    S=np.zeros(5,np.int64); I=np.full(5,8,np.int64); F=np.zeros(5,np.int64)
    inb=np.zeros((T+120,5),np.int64); due=np.zeros(T,np.int64)
    n=0; m=0; late=0; idle=0; ot=0; den=0; suppressed=0; trips=0
    area=np.zeros(3); stock0=40; produced=0
    slot=0
    for t in range(T):
        for i in range(5):
            I[i]+=inb[t,i]; F[i]-=inb[t,i]
            if u[t,i]:
                if policy==2 and S[i]+I[i]+F[i]>=20: suppressed+=1
                else: S[i]+=1; produced+=1
        if d[t]:
            due[n]=t+120; n+=1
            if t+120<T: den+=1
        if n>m:
            if I.min()>0:
                I-=1
                if due[m]<T and t<=due[m]: ot+=1
                late+=max(0,t-due[m]); m+=1
            else: idle+=1
        for j in range(29):
            if t%R!=(j*R)//29: continue
            k=-1; best=10000000
            for a in range(5):
                i=(slot+a)%5; pos=I[i]+F[i]
                if S[i]>0 and pos<best and (policy==0 or pos<12): k=i;best=pos
            slot+=1
            if k>=0:
                S[k]-=1; F[k]+=1; inb[t+120,k]+=1; trips+=1
        area[0]+=S.sum();area[1]+=I.sum();area[2]+=F.sum()
    assert S.sum()+I.sum()+F.sum()==stock0+produced-5*m
    return np.array([m,n-m,100*ot/den,idle,late,area[0]/T,area[1]/T,
                     area[2]/T,S.sum()+I.sum()+F.sum(),suppressed,trips])
for name,p in [('equal',[.02]*5),('surplus',[.025]*5),
               ('scarce',[.025]*4+[.015])]:
    for R in [240,290,360]:
        v=[]
        for s in range(1500,1515):
            rng=np.random.default_rng(s)
            u=rng.random((T,5))<p; d=rng.random(T)<.02
            v.append([run(u,d,R,k,T) for k in range(3)])
        a=np.array(v)
        for k,mu in enumerate(a.mean(0)):
            print(name,R,k,','.join(f'{x:.1f}' for x in mu))
        if (name,R) in [('equal',290),('surplus',240),('scarce',240)]:
            for k in [1,2]:
                b=a[:,k,:]-a[:,0,:]
                mean=b.mean(0); ci=2.1447867*b.std(0,ddof=1)/np.sqrt(15)
                print('paired',name,R,k,','.join(
                    f'{mean[i]:.1f}±{ci[i]:.1f}' for i in [2,3,4,8,9,10]))
~~~

제한: 생산시간 0, 확정 ETA, 차량당 한 부품, 독립 Bernoulli 기회, 품질·포장·물량·도크 제약 없음. 물질수지 assert는 총량 기말 보존만 확인하며 실판의 틱별 품목별 audit를 대신하지 않는다. 동일 시드의 P2는 생산 *기회*가 같지만 실제 생산은 달라지는 대안이다. 추가 공급 능력·생산 중단 권한은 실제 레버가 확인될 때만 사용할 수 있다. 15시드는 사후 탐색이고 실제 기존 판정 계약을 대신하지 않는다.

## 8. 실제 29대 판에 적용할 최소 변경 및 실행 계약

### 8.1 두 단계 구현

1단계(계측 전용, 동작 변경 금지): 실제 작지 BOM, release/due, source ready, dispatch, ETA, receipt, quality/useable, reservation, consume, close, 상류·운송·야드·조립 재고, 차량·도크 가용성 이벤트를 저장. 기존 판 재생 결과 hash, 비용, OTIF가 동일한지 확인한다. 이벤트 필드의 근거: VDA/AIAG/Odette 문서 §1, SAP §3, BMW 사례 §4.

2단계(합법 후보 우선순위): 확정 부족 및 여러 작지의 완성 가능한 수량, 납기, upstream 후속 효과를 계산한다. 실제 가능한 운송 후보 b에서 적재량 벡터 $v_b$, 실제 차량 점유시간 $\tau_b$를 읽는다. $\sum_b z_b\tau_b\le29$는 평균 완화식($z_b$: 투어/틱, $\tau_b$: 트럭-틱/투어)일 뿐이다. 매 후보는 엔진의 실제 적재·운행/휴식·도크·품목준비·노선·순서 제약 검사 통과가 필수. Google OR-Tools의 차량 경로 문서에도 weight/volume, 시간창, 적재/하역 자원 제약이 별도 문제로 정의된다. https://developers.google.com/optimization/routing ; https://developers.google.com/optimization/routing/cvrp ; https://developers.google.com/optimization/routing/vrptw

EU 법 제약의 공개 근거는 Regulation (EC) 561/2006 통합본이다. 프로젝트의 기존 540틱 연속 운전, 1,080틱 일일 운전, 90틱 휴게, 1,320틱 일일 휴식 및 다른 감사 조건을 유지하되 이 네 값만으로 전체 법규 준수를 판정하지 않는다. https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

운송 후보를 계산하는 TMS/OR-Tools 모듈은 가능 후보를 제시할 뿐, 운송 거리 최소화가 우리 고정 장부와 같지 않다. 최종 효과는 기존 do/hold 재시뮬레이션 또는 기존 판정 계약으로 검증한다.

### 8.2 실판 사전등록

| 팔 | 바꿀 내용 | 보존/감사 |
|---|---|---|
| B0 | 현재 29대 기준판 정책 | 외부 주문, 공급 생산 규칙, 시드, 초기 상태, 법·도크·노선·장부 |
| B0-log | 계측만 | 기준판과 행동·결과 동일 |
| B1 | 합법 투어에 BOM/작지별 결품량·커버리지 순위 | 기존 가용 후보 안에서만, 상류 재고 포함 |
| B2 | ETA 반영 예약/확정 부족량 | 실제 예약 권한과 release 조건 확인; 원래 조립 순서는 유지 |
| B3 | B1에 배송 상한 | 외생 공급 고정, 상류·미완료 적체 별도 |
| B4 (별도 대안) | 실제 공급 생산 허가가 확인되면 pull/Kanban | 외부 고객 수요 불변, 생산 의무 변경과 생략량 공개 |
| B5 (별도 민감도) | 관측 공급률과 한 부품 ±10% 시나리오, 실제 가능한 배송 능력의 여유/경계/부족 | 원본 시나리오와 섞지 말고 동일 조건 내 policy pairing; 불가능 조합은 infeasible |
| B6 (진단) | T/2T/4T 또는 반복 정상 근무 달력 | 원래 채점은 T, 연장 수요·공급 규칙 명시 |

±10%, T/2T/4T는 제안한 테스트 수준이지 산업 표준 수치가 아니다. 29대 실제 운행 주기를 임의 단축하거나 도크 능력을 공짜로 늘려서는 안 된다. 최소 검증은 실제 물질수지 잔차 0, 후보의 법/물리적 유효성, fixed ledger 및 원래 OTIF/새 막힘 계약이다. 정확한 원래 판정 마진 수치와 실행 명령은 not found.

### 8.3 반증 계약

| 관측 | 판정 |
|---|---|
| 불균형 외생 공급과 단일 BOM을 가정했는데, 검증된 전 경계에서 예상하는 차이 누적이 없거나 보존식이 틀림 | 독립 외생 매칭 모형의 현장 적용을 기각하거나 계측 오류부터 수정. 공급 생산 차단, 동기화, 별도 소비처 여부 확인. 정리 자체의 반박이 아님 |
| 조립 X 감소, 상류 S 또는 운송 L 증가, 완료 및 총 Z 변화 없음 | 재고 위치 이동만 인정. 전체 안정화는 기각 |
| 총 Z 감소하지만 미완료/지각 노출 증가 | 재고 제어만 인정. 수요 서비스 안정화 주장 기각 |
| 최적 정책이 미래 난수, 음수 실물 재고, 승인되지 않은 대체 BOM, 30번째 트럭, 불법 운전, 공급 의무 취소를 요구 | 실행 불가능. 실판 정책 기각 또는 명시된 별도 대안 |
| 기존 총장부 악화, OTIF/법/새 막힘 계약 미충족 | 배차 정책 채택 실패. 불확실하면 보류. 이론 안정성 자체는 별도 |
| T에서 양호하나 2T/4T에서 성장 확인 | 유한기간 성과만 인정, 장기 안정성 보장 금지 |

실판 검증은 새 코드를 실행하지 못했으므로 미완료. 내부 보고서의 기존 정책 결과를 신규 실험 성과로 바꾸지 않았다.

## 9. 공개 코드와 자료의 현실적 재현 방법

| 자료 | 재현 용도 | URL 및 확인 수준 |
|---|---|---|
| Mathieu v2, 2026, arXiv, §4–5 | candy·안정성 및 VQML 증명 | https://arxiv.org/pdf/2607.18935 (추출 원문 확인; 화면 캡처 실패) |
| Rahme–Moyal, 2021, AAP | 기존 불안정 구조 및 완전 3균일 모델 | https://arxiv.org/abs/1907.12711 ; https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/stochastic-matching-model-on-hypergraphs/4224343660486E48DE9489C729134439 |
| 기존 연구보고서가 찾은 공개 stochastic_matching | HyperPaddle 및 minimal hypergraph 회귀 | https://github.com/balouf/stochastic_matching ; https://balouf.github.io/stochastic_matching/companion/hypergraph_candy.html ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md (이번 조사에서는 설치·재실행 안 함) |
| Google OR-Tools 문서, 공개 예제 | 용량/시간창 운송 후보 최소 예제 및 feasible/infeasible 체크 | https://developers.google.com/optimization/routing/cvrp ; https://developers.google.com/optimization/routing/vrptw |
| SAP Kanban 예 및 ERP/WMS 문서 | 재고 목표·예약·가용성 최소 회귀 인스턴스 생성 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/fc5ebd534f22b44ce10000000a174cb4.html ; https://learning.sap.com/courses/production-integration-with-sap-s-4hana-ewm/staging-products-for-advanced-production-integration |
| VDA/AIAG/Odette 규격 | call-off/ASN/수령 이벤트 생성 및 delivery accuracy fixture | https://www.odette.org/resources/digital-messaging ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| 본문 §7.5 | 29대 추상 차량, 생산 연동 팔의 완전 재현 | 이 파일 안의 직접 실행 코드 |
| BMW/Škoda/Toyota/Hyundai 실측 BOM·도착테이프·실제 29대 경로를 포함한 공개 오픈 인스턴스 | 실판 정량 검증 | not found |
| SAP/Oracle/Microsoft 내부 ATP/APS 소스 및 OEM 파라미터 | 벤더 알고리즘 완전 재현 | not found |

[제안] 오픈 인스턴스가 없으면 합법 BOM 열을 CSV로 만들고 주문 공개·납기·수량, 실제 source ready, 트럭/도크 일정, call-off 및 사용가능 입고 이벤트를 별도 tape에 저장한다. 5종 단일 BOM, 공유부품 예약 최소 반례(§6), 공급 능력 부족 및 delivery capacity 부족, 동시 묶음 도착(독립 도착의 대조), 공급 생산 제어 대안(§7)을 각각 독립 fixture로 둔다. OR-Tools 예제의 시간창/적재 제약을 추가할 때도 기존 엔진의 실제 법·수요·장부 판정은 계속 유지한다.

## 10. 확인하지 못한 것과 실무-이론 간극

| 요청 | 상태 |
|---|---|
| 산업 표준이 요구하는 보편적인 5종 재고 안정성 공식, VQML 적용 임계값 | not found |
| 실제 OEM별 최적 카드 수, 부족률·도착분포·상관행렬, 물류 계약 단가 | not found |
| VQML을 자동차 인바운드 배차에 사용해 전체망 양의 재귀를 검증한 공개 현장 사례 | not found |
| 29대 실판의 원시 이벤트·신규 정책 실행·전체 ledger paired 결과 | not found / 미실행 |
| 합성 전체 장부의 트럭 임금·연료·감가·각 위치별 보관 비용 | not found |
| 2026 최신 Mathieu 개정 전문 및 이후 저널 게재 | not found, 이번 직접 열람 v2 |
| SEMI/ASTM/SAE/IEC에서 이 문제에 직접 맞는 안정성 조항 | not found |

본 보고서가 판단한 것은 실제 시스템의 권한 및 계측 구조, 공개 운영 수치, 합성 실험 결과이다. 29대 실제 물류 네트워크의 성능은 검증하지 않았다. 임의 설정은 §7에 전부 표시했고 실제 원가를 추정하지 않았다. 현장의 안정화는 공급자가 호출에 맞춰 생산하는 폐루프, 예약으로 공유 부품을 보호하는 제어, 배송 가능량을 지키는 용량 계획의 결합일 수 있다. 어떤 결합이 TAKT에 실제로 존재하는지는 코드와 로그에서 증명해야 한다. 이론상 보장, 벤더 기능 존재, OEM 인터뷰, 합성 실행을 서로 대체하지 않는다.

## 11. 우리 사례에 이 관점이 바꾸는 것 → 근거

| 변경 권고 | 출처 URL |
|---|---|
| 실제 입고, ASN, 확정 호출, 예측 및 서열을 별도 이벤트로 계측 | https://www.odette.org/resources/digital-messaging ; https://www.vda.de/en/news/publications/publication/vda-4986-jis-delivery-instructions---v3.0-2022-03 |
| 부족 품목의 수량보다 작지별 확정 키트 및 공유자원 예약을 우선 확인 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/34de0103497c4b80a7c7fbf6952ff971/28a1b1ef9dd6455ea4e86d45208fdc80.html ; https://learning.sap.com/courses/production-integration-with-sap-s-4hana-ewm/staging-products-for-advanced-production-integration |
| 조립+상류+운송 중 재고 및 미완료 수요를 함께 판정 | https://www.automotivelogistics.media/inbound-logistics/material-mission-impossible-digital-control-of-bmws-inbound-logistics/191032 ; https://www.odette.org/mmognp/mmog_introduction_v6.pdf |
| 배송 상한과 공급 생산 Kanban을 다른 실험 팔로 분리 | https://www.toyotasystems.com/en/product-service/special/kanban/ ; https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/49d0972a760b4646918ce9fddb034d64/fc5ebd534f22b44ce10000000a174cb4.html ; 본 보고서 §7 |
| delivery accuracy/VMI/coverage는 보조 계측, 기존 고정 장부 및 작지 OTIF 유지 | https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 29대 물리·법 제약을 hard constraint로 유지하고 미래/대체 공급은 실제 권한 확인 | https://developers.google.com/optimization/routing ; https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/overview-of-how-you-plan-considering-material-constraints.html ; https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R0561-20241231 |
| Aμ=λ 및 VQML은 구조 진단으로 쓰고 실판 paired 장부 개선 전까지 채택 보류 | https://arxiv.org/abs/2607.18935 ; https://www.vdi.de/en/home/vdi-standards/details/vdi-3633-blatt-12-simulation-of-systems-in-materials-handling-logistics-and-production-simulation-and-optimisation ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X002/webgpt.md |
