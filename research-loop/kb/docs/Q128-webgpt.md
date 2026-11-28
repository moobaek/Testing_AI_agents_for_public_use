---
id: Q128-webgpt
question_id: Q128
domain: logistics
source: webgpt
title: 특송(프리미엄 프레이트) 승인 — 언제 쓰고 누가 내고 정지 비용의 몇 배까지인가
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q128 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q128 연구보고서 — 자동차 인바운드 물류의 긴급 운송 승인(AETC/PFA)과 정지 위험 기반 의사결정

조사일: 2026-11-28. 조사 범위: 자동차 공급업체 지침, ERP 업무 문서, 자동차 인바운드 운송·도크 최적화, 복수 조달 재고 정책, 공개 시뮬레이션 코드. Deep Research는 사용하지 않았다. 아래에서 **[문서]**는 실제 문서의 규정(해당 기업 및 계약에 한정), **[연구]**는 논문에서 확인되는 결과(가정에 한정), **[제안]**은 TAKT 구현 및 검증용 설계, **not found**는 조사 범위에서 공개 근거를 확인하지 못했다는 뜻이다. 모델의 적합성을 실험으로 입증했다고 주장하지 않는다.

## 0. 요약 및 판정

**결론: 긴급 운송은 단순히 속도가 빠른 트럭이나 정지 비용에 일정 배수를 곱한 벌금이 아니다. 정상 운송으로 생산 필요 시각을 지킬 수 없을 위험이 발생할 때, 별도 운송계약·승인·원인 귀속·정산 절차로 실행하는 예외적 물류 조치로 표현하는 편이 타당하다.**

- [문서] DTNA는 정상 수송시간이 출하에서 공장 필요 시점까지의 가용시간보다 길면 긴급 육상/항공 수송을 사용하는 경우가 있다고 설명하며, 자재 담당자의 승인번호를 요구한다. 공급업체 자체 지연이면 추가 긴급 수송비를 공급업체에 환청구한다. 출처: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-06-02.EN.pdf (2025년 6월 Rev.3, §8.7, p.63).
- [문서] Infor는 AETC 승인, PFA 수량·필요 시각·추정/실제 비용·책임 당사자·운송업자·사유를 기록한다. 비용 귀속과 승인 여부는 별개이다. 출처: https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html 및 https://docs.infor.com/se/2026.10/en-us/se/secuhelp/qho1576147258179.html .
- [문서] 공장별 정지 차감 단가를 공개한 사례는 있으나, 긴급 수송비는 서비스 실비 또는 추가 비용으로 처리한다. 정지 비용의 고정 몇 배까지 승인한다는 업계 공통 규칙: **not found**. 출처: https://www.navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January%202025_rev1.7.pdf 및 https://www.roechling.com/fileadmin/downloads/Roechling_Automotive/Purchasing/RA_Global_Supplier_Logistics_Manual_DE_EN.pdf .
- [연구] FCA 적용 연구는 운송수단 변경과 도크 배정·공장 내 자재 운반을 공동 최적화한다. 복수 조달 연구는 정상·긴급의 서로 다른 리드타임과 비용에 대한 재고 정책을 제공한다. 다만 우리 다단계 BOM/공유 차량/유한 종료 장부에 직접 최적임을 보장하지 않는다. 출처: https://doi.org/10.1504/EJIE.2022.121895 및 https://doi.org/10.1287/opre.1080.0552 .
- [제안] 첫 구현은 가용 재고와 예상 도착으로 후보를 생성하고, 승인·운송 가능성 검사 후 정상 운송 유지 대비 예상 정지·지각·기타 비용 절감이 실제 증분 수송비보다 클 때 승인하는 방식이다. 긴급 수송의 내부 비용 배분으로 총비용을 가짜로 절감시키지 말고, 종료 시 미완료 작지의 이미 발생한 지각 비용을 먼저 교정한 독립 장부에서 검증한다.

## 1. (a) 운영 정의와 결정 시점의 정보

### 1.1 용어와 적용 경계

| 용어 | 운영 정의 / TAKT에서의 구별 | 출처 |
|---|---|---|
| Premium freight / expedite / special transport | 계약상 정규 서비스와 다른 특별 운송. 생산 필요 시점에 맞추기 위해 운송 서비스, 모드 또는 경로를 바꾸는 경우를 포함. 정규 계약 자체가 급행인 운송은 자동으로 premium이 되는 것은 아님. | HARMAN 2024 p.16 https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf ; DTNA 2025 §8.7 https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-06-02.EN.pdf |
| AETC (Authorized Excess Transportation Cost) | 계약상 정상 운임을 초과하는 비용에 대한 승인번호와 관련 사유·부담 주체. 공급업체가 요청하고 고객이 승인/거절하는 흐름 가능. | https://docs.infor.com/ln/2026.10/en-us/lnolh/crossautug/whom000772.html ; https://docs.infor.com/se/2026.10/en-us/se/secuhelp/qho1576147258179.html |
| PFA (Premium Freight Authorization) | 고객이 특정 부품·수량·납품처·필요시각에 대해 생성하는 긴급 운송 승인 기록. AETC를 포함할 수 있고 실제 비용을 정산한다. | https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html |
| ASN (Advance Ship Notice) | PFA에 대한 출하 통지. 출하와 실제 입고·라인 사용 가능 시점은 구별해야 함. | https://docs.infor.com/se/2026.10/en-us/se/sesuhelp/gct1576148284170.html |
| Line stop | [프로젝트 정의] 수요가 있고 라인이 생산 시작 가능 상태이나 필수 자재 부족으로 배치가 시작되지 못하는 틱. 실제 OEM 회계 비용 및 계약상 손해배상과 동일하다고 가정하지 않는다. | 사용자 제공 정의 및 00-PROJECT-BRIEF.md (내부 자료, 공개 URL 없음) |

PFA는 고객 주도 승인, AETC 요청은 공급업체 주도 비용 승인으로 분리해서 표현할 수 있다. 그러나 둘을 각각 새로운 운송으로 생성하면 한 사건을 이중 계상한다. Magna International(2014) SupplyWEB 교육자료 pp.1–4에는 고객 PFA에 대해 shipper를 만들고, 공급업체가 AETC를 요청하는 경우 승인 및 번호 부여 전 shipper 게시가 제한되는 예가 있다. 출처: https://supplyweb.magna.com/documentation/files/01_english/3.2%20SupplyWeb%20-%20Supplier%20Training%20-%20Shipping%20Premium%20Freight%20and%20AETC.pdf .

### 1.2 정보 집합

[제안] 의사결정 틱 t에서 관측 가능한 정보의 집합을 \(\mathcal F_t\)라 하고, 정책 \(a_t=\pi(\mathcal F_t)\)로 정의한다. 이후 실제 운송시간, 미래 고장, 아직 통보되지 않은 수요, 다음 난수 등은 포함하지 않는다. 물류 시계는 30초/틱이며 Leipzig는 내부 brief의 24,780틱(약 8.6일)을 기본으로 한다. 다른 판은 각 봉인된 설정을 따른다.

| 정보 | 단위/기록 | 근거 또는 설계 이유 |
|---|---|---|
| 필요 부품·수량·시설·도크·수요 ID, 납기 | 품목 ID, 수량, tick | Infor PFA 필드 https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html |
| 현 재고, 예약, 예상 입고, 계획 소비/BOM | 품목별 개수, tick, 배치당 소요량 | [제안] dual-index 재고 정보 확장 https://simopt.readthedocs.io/en/development/models/dualsourcing.html |
| 출발지 실제 가용량·준비 시각·출하 상태 | 개수, tick, 차량/운송 ID | [제안] 이미 운송 중인 물량과 출발 전 물량 구별; FCA §5.1 https://iris.cnr.it/retrieve/44d937fa-6615-4c8e-9048-5b5f8c9e9e5c/EJIE%20Postprint.pdf |
| 운송모드별 견적, 용량, 집하·도착 ETA, 도크 대기/하역·내부 이동 | 비용 단위, kg/부피/개수, tick | [제안] FCA 도크·운송 통합 및 Infor 견적 https://doi.org/10.1504/EJIE.2022.121895 ; https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html |
| 요청자·승인자·담당자, 사유, 책임, 기준 계약과 예산 | ID, 코드, 비용 | https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaeditauth.html |
| 가용 차량·운전자 시간·도크·승인 지연·대체 운송 수단 | 상태와 tick | [제안] 프로젝트의 기존 운행 제약을 유지; 외부 모드에도 해당 판의 합법성/운송가능성 검사 |

라인 필요 시각은 작지 완성 납기와 다르다. 후보의 ETA는 공장 정문 도착이 아니라 생산 투입 가능한 시각까지 계산한다. 부품 하나가 충분해도 다른 필수 BOM이 부족하면 조립을 시작하지 못한다. 두 명제는 프로젝트 배치 정의 및 FCA의 도크에서 라인까지 이동시간을 별도로 취급한 연구에 근거한다(https://doi.org/10.1504/EJIE.2022.121895 ).

## 2. 실제 승인·비용 부담 규정 비교

아래 규정은 각각의 기업·문서 범위 안에서 확정적이다. 모든 OEM이 같은 계약조건을 사용한다는 뜻은 아니다.

| 기업 / 문서 | 승인 또는 결정 규칙 | 비용 부담/정산 규칙 | 원문 URL |
|---|---|---|---|
| Daimler Truck North America, 2025, Rev.3 §8.7 | 정상 운송으로 공장 필요 시각에 맞추기 곤란할 때 긴급 육상/항공 운송. 자재 계획 담당자의 승인번호, 지정 운송업자 사용. | DTNA 계정으로 먼저 수송비를 지급하고, 공급업체 자체 문제로 출하가 늦어졌다면 추가 긴급비를 환청구. | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-06-02.EN.pdf |
| Navistar, Supplier Guidelines v1.7, 2025, §3 및 §9 | 출하 전 공장 계획 담당자 승인, EPFC 번호를 운송서류에 기재. | 귀책 당사자 부담; 정지 차감 및 긴급 서비스 실비 항목 별도. | https://www.navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January%202025_rev1.7.pdf |
| AAM, Supplier Requirements Manual, 2026-05-01 개정, p.33 | 정상 경로 밖의 premium 비용은 SCM 사전 승인 및 AETC 번호 필요. | 공급업체 품질·납품성과로 생긴 추가 운임을 PRR에 누적해 공급업체에 청구. | https://www.aam.com/docs/default-source/suppliers-portal-documents/supplier-requirements-manual/supplier-requirements-manual_4-28-26-updated.pdf |
| HARMAN Automotive, 2024-06-01, pp.16–17 | 계약 서비스/모드/경로 변경은 공장 자재 담당자와 공급업체가 사전 합의, 서면 또는 BDP 4PL에 기록. | 공급업체 귀책 시 긴급 운송비 부담 및 HARMAN 계정 사용 시 관련비 환급; 공급업체가 주문을 준수했는데 HARMAN이 요청하면 지정 계정 또는 HARMAN 담당자가 변경 예약·내부 승인. | https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| Magna International, SupplyWEB 교육, 2014, pp.1–4 | 고객 PFA에서 출하 생성, AETC 요청 시 승인·번호 전 게시 불가. | 승인 상세의 customer/supplier responsibility 필드로 구분. | https://supplyweb.magna.com/documentation/files/01_english/3.2%20SupplyWeb%20-%20Supplier%20Training%20-%20Shipping%20Premium%20Freight%20and%20AETC.pdf |
| Röchling Automotive, Supplier Logistics Manual Rev.02 (2024-12-09), §1 및 부록 F | 사전 서면 합의되지 않은 물류 요구사항 일탈에 대해 클레임 제기 가능. | 정지 시간 단가, 특송 및 고객 관련 비용 실송장 등 분리. | https://www.roechling.com/fileadmin/downloads/Roechling_Automotive/Purchasing/RA_Global_Supplier_Logistics_Manual_DE_EN.pdf |
| Ford, IATF CSR, SCCAF 프로그램용, 2026-11-09 시행, §8.4.2.4 | 하위 공급업체에도 정시 납품 100% 요구, 지연·위험 통보; 지각 관련 premium 비용을 모니터링하고 최소화하도록 권고. | 구체적 AETC 승인 금액·정지 대비 배수 및 비용 청구표: 해당 조항에서 not found. | https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf |

공통적으로 확인되는 것은 사전 승인, 필요 수량/시간의 확인, 귀책에 따른 부담 또는 고객 주도 예외 처리, 사후 기록이다. 이러한 공통성은 표의 사례로부터의 귀납이며 업계 단일 법규는 아니다. 긴급 운송을 자주 사용하면 공급업체 성과 평가 대상이 될 수 있음도 Navistar §6.5–6.7 및 Ford의 해당 CSR에 나타난다. 따라서 금전 효과와 긴급 발생 빈도를 별도 KPI로 관찰하는 것을 권한다.

### 2.1 승인자·요청자·지급자·최종 부담자는 다른 역할이다

[제안] 운송 사건 e의 정상비 \(C_N(e)\), 실제 긴급 운송비 \(C_E(e)\), 미취소 정상편 비용과 취소비 \(C_{\rm rem}(e)\)를 동일한 비용 범위로 정렬한다. 비교용 실제 증분비는

$$
\Delta C_{\rm freight}(e)=C_E(e)+C_{\rm rem}(e)-C_N(e).
$$

여기서 \(C_N\)은 정상 유지 시 추가로 들 비용, \(C_E\)는 긴급 선택 시 직접 추가로 들 비용(같은 시점 이후의 견적 또는 실제), \(C_{\rm rem}\)은 긴급 선택에도 남는 정상 운송비/취소비 등이다. 이미 발생한 공통 매몰비용은 두 대안에서 동일하게 처리한다. 모두 비용 단위/사건. 단순히 정상편을 완전히 대체할 수 있을 때만 \(C_E-C_N\)으로 축약할 수 있다. 계약상 AETC 금액은 계약의 정상 기준으로 별도 계산하며, 위 반사실적 증분비와 같다고 강제하지 않는다.

최종 귀속 비율 \(\alpha_{e,k}\) (당사자 k 부담 비율, 무차원, 합 1)를 두고 환청구 대상 추가비 \(P_e\)가 확정되면:

$$
C^{\rm alloc}_{e,k}=\alpha_{e,k}P_e,\qquad
\sum_k C^{\rm alloc}_{e,k}=P_e.
$$

공급망 전체 경제 장부에는 운송 자원비/외부 지출을 한 번만 반영한다. 내부 OEM–공급업체 환청구는 한쪽 지급(+), 다른 쪽 회수(-)이므로 전체 합계에서는 상쇄한다. OEM 관점의 비용 장부와 공급망 전체 장부를 섞지 않는다. 예컨대 DTNA가 최초 지급 후 공급업체에 추가비를 청구해도 긴급 운송의 자원 소모는 사라지지 않는다. DTNA 규정은 https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-06-02.EN.pdf ; 책임 필드는 https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html ; 운송업자 책임도 설정 가능한 LN 문서는 https://docs.infor.com/ln/2026.10/en-us/lnolh/crossautug/whom000772.html . 비율·분개식은 위 문서를 참고한 TAKT 제안이지 각사의 명시 수식이 아니다.

원인 미확정 사건은 pending으로 남겨야 한다. 예측 당시 귀책 불명과 사후 귀책을 분리한다. 공급업체·운송업자·고객 공동 귀책 분할 비율, 면책·불가항력, 승인권자별 금액 한도, 주말 승인 SLA: **not found** (프로젝트에 적용할 공개 공통 수치). 계약 템플릿으로 설정하며 미확인 값을 OEM 실측으로 주장하지 않는다.

## 3. (b) 의사결정 방법 및 수식

### 3.1 위험 탐지 — 시간 여유(slack)와 최소 필요 수량

[제안] p=수요 공장, i=부품, \(t\)=현재 틱, \(u\)=미래 틱, \(I_{pi}(t)\)=사용 가능한 현 재고[개], \(A^N_{pi}(t,u)\)=현재 정보를 기반으로 예상한 정상 누적 입고[개], \(D_{pi}(t,u)\)=동일 구간의 계획 누적 BOM 소비[개]. 현재 재고가 예약량을 이미 차감했으면 같은 예약을 소비에서 다시 빼지 않는다.

$$
\widehat I^N_{pi}(u)=I_{pi}(t)+\widehat A^N_{pi}(t,u)-\widehat D_{pi}(t,u),
\quad
\tau_{pi}=\inf\{u\ge t:\widehat I^N_{pi}(u)<0\}.
$$

소비는 필요한 배치 전체가 실행되는 계획 경로를 기준으로 하며, 정지 때문에 실소비가 0이 되었다는 이유로 부족 위험을 숨기지 않는다. 부족 없음이면 \(\tau_{pi}=+\infty\). 예상 라인 사용 가능 ETA \(E^m_{pi}\) (tick)에는 승인·집하·준비·이동·환적·도크대기·하역·라인 운반을 포함한다. 병렬 단계는 임계경로로 계산하고 단순합으로 이중 계상하지 않는다.

$$
s^m_{pi}=\tau_{pi}-E^m_{pi}.
$$

\(s^N<0\)이면 정상편이 부족 이전에 도착하지 않을 위험 후보, \(s^E\ge0\)이면 급행이 완전 예방할 가능성이 있는 후보이다. \(s^E<0\)이어도 정지를 단축할 수 있으면 배제하지 않는다. 단일 결정론적 ETA 조건은 DTNA의 가용시간 비교 규칙을 시뮬레이터에 옮긴 근사이며, 그 회사의 내부 최적화 수식은 **not found**. 참고: https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-06-02.EN.pdf .

한 번의 긴급 입고로 \(E^E\)부터 다음 정상 회복 시각 \(r\)까지 부족을 잇는 단일품목 근사:

$$
q_{\rm bridge}=\max_{E^E\le u<r}[-\widehat I^N_{pi}(u)]_+,\quad [x]_+=\max(x,0).
$$

이는 긴급 입고를 계획 외 추가입고로 보거나 기존 정상편에서 전환할 물량을 그 정상 ETA에서 차감한 경로에 한해 사용한다. \(r\) 이전에 급행 도착 전 이미 발생한 결품은 예방 불가이며, 후속 정상편 회복 여부는 재계산한다. 실제 q는 포장단위, 출발지 재고, 적재 용량, 품질 승인에 의해 제한된다. 여러 부품/상류 가공이 얽힌 경우 q를 개별 최적으로 확정하지 않고 배치 재개 가능성을 공동 시뮬레이션한다.

### 3.2 표준적 재고 방법: dual-index policy(DIP)

[연구] Senthil Veeraraghavan, Alan Scheller-Wolf (2008), *Now or Later: A Simple Policy for Effective Dual Sourcing in Capacitated Systems*, Operations Research 56(4), 850–864. https://doi.org/10.1287/opre.1080.0552 . 단일 단계·주기적 검토·고정 리드타임·미충족 수요 이월의 무한기간 모형이다. 논문 초록은 대다수 실험에서 최적 대비 1–2% 이내, 단일 조달 대비 최대 50% 개선을 보고한다. 전체 자동차 공급망의 성능이나 비용 절감률이 아니다.

DIP의 일반 구조(공개 SimOpt 문서의 주문순서로 재표현):

$$
IP_t^E=I_t-B_t+\sum_{o\in\mathcal O_t:\,ETA_o\le t+L_E}q_o,
\qquad
q_t^E=[S_E-IP_t^E]_+,
$$

$$
IP_t^N=I_t-B_t+\sum_{o\in\mathcal O_t}q_o+q_t^E,
\qquad
q_t^N=[S_N-IP_t^N]_+.
$$

\(I_t\) 현물재고, \(B_t\) 이월수요, \(\mathcal O_t\) 미입고 주문집합(현재 신규 주문 제외), \(q_o\) 주문량, \(L_E<L_N\) 긴급/정상 리드타임[기간], \(S_E,S_N\) 각각 주문목표 재고 위치[개]. 시점 t의 도착 처리는 먼저 끝내고 \(\mathcal O_t\)에서는 그 도착분을 제거한다. 비용은 정상·긴급의 단위 조달비 \(c_N,c_E\) [비용/개], 재고 \(h\), 미충족 \(b\) [비용/개/기간]로 정의할 수 있다:

$$
\min_{S_N,S_E} \mathbb E[\overline{c_N q_t^N+c_E q_t^E+h[I_{t+1}-B_{t+1}]_++b[B_{t+1}-I_{t+1}]_+}].
$$

윗줄은 장기 기간평균 목적의 간단한 표기이며 프로젝트 장부와는 다르다. 공개 구현 문서: https://simopt.readthedocs.io/en/development/models/dualsourcing.html .

**전이 한계:** TAKT의 긴급편은 신규 구매가 아니라 기발주 자재의 운송 방식 변경일 수 있다. DIP를 그대로 구현하면 이중 발주·재고 생성이 된다. 또한 공장별 BOM 동시성, 외부운송 고정비, 승인 지연, 도크 용량, 공유 차량, 상류 공장 생산시간 및 유한기간 지각비가 원 논문과 다르다. DIP는 단일품목 비교 정책·후보 수량의 참조이며 전역 최적성 주장은 금지한다.

### 3.3 자동차 산업 직접 사례: 운송과 도크의 공동 최적화

[연구] Mohammadtaghi Falsafi, Davide Masera, Julien Mascolo, Rosanna Fornasiero (2022), *A decision-support model for dock and transport management after inbound logistics disruptions in the automotive sector*, European Journal of Industrial Engineering 16(3), 268–293. 출판사 https://www.inderscience.com/info/inarticle.php?artid=121895 ; DOI https://doi.org/10.1504/EJIE.2022.121895 ; CNR 공개 저자 후인쇄본 https://iris.cnr.it/retrieve/44d937fa-6615-4c8e-9048-5b5f8c9e9e5c/EJIE%20Postprint.pdf .

§4에서 컨테이너 i의 도크 준비 필요시점 \(dt_i\)를 조립 필요시각 \(adt_i\), 도크–라인 거리 \(dc_i\), 운반 속도 \(v\), 시간 여유 \(sm_i\)로 계산한다(식 1–2의 재표기).

$$
dt_i=adt_i-\frac{dc_i}{v}-sm_i,\qquad
bt_{i,s}=adt_i-\frac{dc_i}{v_s}-sm_i .
$$

시간 단위는 일치시켜야 한다(예: 시간, 거리 km, 속도 km/h). \(v_s\)는 대체 공장 내 운반수단의 속도, \(bt_{i,s}\)는 그 수단을 이용한 준비시각이다. 출판된 목적함수(식 3)의 구성요소를 TAKT 표기로 축약하면

$$
\min\left(C_{\rm dock}+C_{\rm buffer}
+c_{\rm wait}\sum_j(U_j-E_j)
+\sum_{j,m}\Delta c_{jm}x_{jm}\right).
$$

\(U_j\)=하역 시작시각, \(E_j\)=예상 도착시각, \(c_{\rm wait}\)=대기 비용/시간, \(x_{jm}\)=지연 화물 j의 대안 운송모드 m 선택(0/1), \(\Delta c_{jm}\)=해당 모드 추가비용, \(C_{\rm dock},C_{\rm buffer}\)=도크 변경과 빠른 내부 운반비. 모든 항은 비용 단위이다. 예를 들어 제약은 \(\sum_m x_{jm}=1\), \(E_j=\sum_m ETA_{jm}x_{jm}\), \(U_j\ge E_j\), 도크 중복 하역 금지, 컨테이너의 조립 필요시각 충족이다. 이 연구는 필요 시각을 만족하도록 최적화하는 형태이지 정지 단가의 고정 배수로 특송을 승인하는 모델이 아니다. 모든 컨테이너를 함께 모드 변경하는 가정, 일부 고정 도크/시간, 일정 하역시간 및 자원 가용 가정이 있으며 분할 수송·확률적 도착은 후속 연구로 제시된다. 출처: 같은 후인쇄본 §4, §8.

[연구] Reinhard Baller, Pirmin Fontaine, Stefan Minner, Zhen Lai (2022), *Optimizing automotive inbound logistics: A mixed-integer linear programming approach*, Transportation Research Part E 163, 102734. https://doi.org/10.1016/j.tre.2022.102734 ; 저자 소속 대학 기록 https://portal.fis.tum.de/en/publications/optimizing-automotive-inbound-logistics-a-mixed-integer-linear-pr/ . 독일 자동차 공장 570개 공급업체·3,927 SKU 사례에서 기존 대비 총비용 33.86%, CO2 74.66% 절감을 보고한다. 가변 주문량과 courier/express 추가 모드의 경제적 중요성을 확인했으나, 해당 절감률 전체를 긴급 운송 효과로 귀속할 수 없다. 정상 계획 최적화에 가까우며 이번 연구는 공개 초록을 확인했으나 출판사 전체 본문은 접근 제한으로 확인하지 못했다.

### 3.4 TAKT 권장: 반사실적 증분 총비용 기반 승인

[제안] 계약 승인과 운송 가능성은 전제이고, 경제성 판정은 다음과 같다. \(a=0\)은 현재 활성 정책을 그대로 유지하는 기준, \(a\in\mathcal A_t\)는 도크 재배정, 내부 차량 재배치, 전용 급행차, 일부 물량 우선 수송 또는 운송모드 전환 등의 실행 가능 조합이다. \(H\)는 공통 평가 종료시각, \(\omega\)는 미래 불확실성 표본. 각 대안에 동일한 관측 상태, 가정된 외생 미래 분포, 이후 공통 정책을 사용한다.

$$
G_t(a)=\mathbb E[C_{\rm base}(0;t,H,\omega)-C_{\rm base}(a;t,H,\omega)\mid\mathcal F_t],
$$

$$
N_t(a)=G_t(a)-\mathbb E[\Delta C_{\rm expedite}(a)\mid\mathcal F_t].
$$

여기서 \(C_{\rm base}\)는 정지·지각·일반 차량 운행·재고·도크/내부 취급 등 공통 장부 항목, \(\Delta C_{\rm expedite}\)는 그 장부에 아직 포함되지 않은 외부 긴급 계약비/증분비이다. 일반 차량비가 반사실적 장부에서 이미 절약되었으면 그 비용을 \(\Delta C_{\rm expedite}\)에서 다시 빼지 않는다. 2.1절의 전체 운송 증분 방식과 이 분해 방식 중 하나를 사용한다.

$$
a^*=\arg\max_{a\in\mathcal A_t\cup\{0\}}N_t(a),\qquad N_t(0)=0 .
$$

승인은 \(a^*\ne0\), \(N_t(a^*)>0\), 권한/예산/용량/법규/품질 조건 충족일 때로 제안한다. 엄격한 납기 계약은 기대비용이 양수라도 서비스 조건을 별도 강제할 수 있다. 이때 강제 승인 예외를 구분해 기록한다. \(N_t\)가 양수라도 견적 오차/예측 불확실성이 크면 추가 승인/보류 규칙을 선택적으로 적용할 수 있으며 고정 안전계수는 공개 근거 not found.

최적화를 제한시간에 실행하기 위해 처음에는 slack과 q_bridge로 후보를 생성하고, 짧은 배치/BOM 예측으로 선별하되 가장 유망한 실행가능 후보와 기준의 동일 상태 분기를 평가한다. 상류 delivery의 가치는 하류 조립까지 전달되어야 한다. 중복 물량·공유 도크의 상호작용이 크면 단건 점수를 합산하지 말고 조합 자체를 검증한다. 부분 재실행의 전역 결과 일치가 확인되지 않으면 전체 재실행을 판정에 사용한다. 이는 프로젝트 설계 제안이며 성능 보장은 없다. 방법 근거: https://doi.org/10.1504/EJIE.2022.121895 ; https://doi.org/10.1287/opre.1080.0552 .

## 4. (c) 비용 배수·수치 범위와 전이 조건

### 4.1 비교의 분모를 명확히 할 것

[제안] 다음 세 값은 서로 다른 측정량이다.

$$
M_{\rm mode}=\frac{C_E}{C_N},\qquad
R_{\rm stop}=\frac{\Delta C_{\rm freight}}{c_{\rm stop}\,d_{\rm avoid}},
\qquad
d_{\rm BE}=\frac{\Delta C_{\rm freight}}{c_{\rm stop}}.
$$

\(C_E,C_N\)=동일 물량·서비스 범위의 운송 비용[비용/건], \(c_{\rm stop}\)=회피 가능한 정지 비용[비용/틱], \(d_{\rm avoid}\)=예상 회피 정지 틱, \(d_{\rm BE}\)=손익분기 정지 틱. 앞 두 값은 무차원이다. \(C_N=0\)이면 첫 배수는 정의되지 않으며, \(d_{\rm avoid}=0\)이면 정지 단독 기준의 \(R_{\rm stop}\)은 정의하지 않는다. 다중 공장인 경우 분모를 \(\sum_p c_p\mathbb E[d_{{\rm avoid},p}]\)로 바꾸되 동일한 손실을 여러 공장에 반복 귀속하지 않도록 원래 장부를 검토한다.

정지 단일항·정확한 견적·다른 영향 없음이라는 단순 가정이면 \(R_{\rm stop}<1\)이 경제적 승인이다. 1은 경제적 손익분기에서 유도된 값이지 OEM이 발표한 승인 배수가 아니다. 위험이 확률 p로 발생하고 발생 시 d틱의 정지를 완전히 회피하며 그 외 차이가 없으면 승인 조건 \(p c_{\rm stop}d>\Delta C_{\rm freight}\). 따라서 \(p^*=\Delta C_{\rm freight}/(c_{\rm stop}d)\); \(p^*>1\)이면 이 단순 모델에서 경제적 승인 불가. 지각 절감/도크 혼잡/재고/일반 운송 변화가 있으면 식 3.4로 돌아간다.

### 4.2 공개 수치: 계약 단가와 운임의 차이

| 출처 및 측정 대상 | 공개 수치 | 30초 틱 환산 / 적용 제약 | 출처 URL |
|---|---:|---|---|
| Navistar Truck & Engine Supplier Guidelines v1.7 (2025) §9.1 p.38; 특정 라인의 납품 실패 관련 계약상 정지 차감 | Springfield 등 USD 1,000/min; Escobedo 등 USD 325/min | USD 500/tick 및 USD 162.5/tick. 긴급 운송은 별도 서비스 비용 항목, 일반 chargeback 처리비 USD 100. 공장 차감액이지 실제 손실원가가 아님. | https://www.navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January%202025_rev1.7.pdf |
| Röchling Automotive Rev.02 (2024), F.2 클레임표 | 생산정지 EUR 300/h; 특송비 송장 기준; 물류 클레임 EUR 150/건 | EUR 2.5/tick. 정지 단가와 특송 송장을 분리하는 예. 상위 OEM 총손실로 전이 불가. | https://www.roechling.com/fileadmin/downloads/Roechling_Automotive/Purchasing/RA_Global_Supplier_Logistics_Manual_DE_EN.pdf |
| World Bank (2009), *Air Freight: A Market Study with Implications for Landlocked Countries* | 항공 운임이 도로의 4–5배, 해상의 12–16배, 당시 USD 1.50–4.50/kg | 국제 화물의 일반적 역사적 비교. 자동차 긴급차, 현재 시장, 짧은 국내 운송 또는 정지비 대비 배수 아님. | https://www.worldbank.org/en/topic/transport/publication/air-freight-study |
| Magna 교육자료 (2014), pp.1,3 | PFA 예상비 300 CAD/200개, 별도 AETC 예시의 추가 항공 비용 $230 (해당 필드 통화코드 미표시) | 교육 화면 예시. 실측 통계·운임 분포가 아니고 두 사례를 합쳐 비율 계산하면 안 됨. | https://supplyweb.magna.com/documentation/files/01_english/3.2%20SupplyWeb%20-%20Supplier%20Training%20-%20Shipping%20Premium%20Freight%20and%20AETC.pdf |
| FCA 연구 §5 Tables 3–5 (2022) | 현장 자료의 평균 표준 도크 포화도 81%, 고정 트럭 55%, 트럭당 평균 컨테이너 33; 사례의 표준 도크 3개·예비 1개·하역 1시간 | 운송속도만 올려도 도크 혼잡이 남을 수 있음을 보여주는 특정 사례 입력. 1시간=120틱. 운임/정지비 비율은 not found. | https://iris.cnr.it/retrieve/44d937fa-6615-4c8e-9048-5b5f8c9e9e5c/EJIE%20Postprint.pdf |
| SimOpt dual sourcing 문서의 모델 기본값 | 정상 100, 급행 110 [비용/개], holding 5, backlog penalty 495 [비용/개/기간] | 합성 벤치마크의 \(M=1.1\), 추가비 10/개. 비용 495는 정지 단가가 아니다. 코드와 문서 일치 확인 후 사용. | https://simopt.readthedocs.io/en/development/models/dualsourcing.html |

### 4.3 무엇이 알려져 있지 않은가

| 필요한 수치 | 판정 |
|---|---|
| BMW Leipzig/Regensburg/Spartanburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan의 부품별 AETC 승인 한도, 실제 급행 청구비·정지 손실 쌍 | not found |
| 자동차 업계 공통의 긴급 운송비 : 회피된 정지 비용 비율(평균, 분포, 최대 허용 배수) | not found |
| 노선별 정상/긴급 육상 운임 배수, 급행 차량 접근성·예약 실패율, 승인시간 분포 | not found |
| 공장별 실질 경제적 정지 손실(유휴 인건비, 손실 기여이익, 초과근무 회복 포함 여부)과 계약 차감액의 보정 관계 | not found |
| AETC/PFA 실제 사건의 공급업체 귀책·고객 귀책·운송업자 귀책별 비중, 공동 귀책 배분비 | not found |
| 위 5개 권역의 PFA 레코드와 실제 회피 정지 시간·반사실적 정지 시간까지 연결된 공개 데이터 | not found |

공개 수치의 전이는 계약/지역/모드/운송거리/서비스 수준/품목 밀도·중량/기간/회계 범위가 맞을 때만 고려한다. 역사적 항공 배수나 타사 정지 차감 단가를 Leipzig의 가상 비용에 직접 꽂지 않는다. 동일한 실측 화폐 단위의 \(c_{\rm stop}\)와 \(\Delta C_{\rm freight}\)가 없어 절대 EUR/USD 비용 환산은 보류한다.

[제안] 금액 자료를 확보하기 전에는 물리적 긴급 수송의 비용을 기준 정지 단가로 정규화하여 가설 민감도 시험을 한다. 예를 들어 \(d_{\rm BE}\in\{0,10,60,240,1440\}\)틱(0,5,30,120,720분)과 정상/급행 리드타임 차이 등을 독립적으로 스윕한다. 이 숫자들은 연구용 임의 격자이지 관측된 산업 범위가 아니다. \(d_{\rm BE}\)를 설정할 기준 공장·기준 정지 단가를 사전에 봉인하고 다른 공장에 동일 물리 운송비를 사용한다. 그렇지 않으면 목적지의 정지 단가에 맞추어 실제 급행 운임을 자동 변경하는 비현실적 결합이 발생한다. 실제 보정 시 견적과 최종 운임, 취소비, 대기비, 고정/거리/중량 요금 및 SLA를 따로 수집한다.

## 5. 시뮬레이션 모델 및 장부 설계

### 5.1 상태 전이·시간·수량

[제안] normal 유지 / 긴급 후보 → REQUESTED → APPROVED 또는 REJECTED → BOOKED → PICKED_UP → IN_TRANSIT → DOCK_QUEUE → RECEIVED → AVAILABLE_TO_LINE → CLOSED. 취소 및 정산 수정은 별도 이벤트. 이는 Infor의 실제 PFA Open–Published–Closed 흐름과 AETC Waiting Approval–Accepted–Rejected를 참고하되 물류 실행 상태를 확장한 것이다. 근거: https://docs.infor.com/se/2026.10/en-us/se/sesuhelp/gct1576148284170.html ; https://docs.infor.com/se/2026.10/en-us/se/sesuhelp/shipreplytoaetcrequest.html ; https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaeditauth.html .

필수 기록: expedite_id, pfa_id, aetc_id, shipment_id, parent_requirement_id, from/to/dock, item_id, quantity, request_tick, need_tick, approved_tick, pickup_tick, gate_arrival_tick, available_tick, reason, responsibility_at_decision, responsibility_final, payer, authorizer, carrier, mode, estimated_normal_cost, estimated_expedite_cost, committed_cost, actual_cost, cancel_cost, forecast_normal_ETA, forecast_expedite_ETA, predicted_avoided_stop_ticks, predicted_avoided_tardiness, counterfactual_eval_id, policy_version, seed.

- 외부 긴급 차량은 별도의 공급/용량 자원으로 만들고 견적·예약 실패·집하/이동/도크 시간과 비용을 갖게 한다. 기본 차량을 순간이동시키거나 운전 제한을 없애지 않는다.
- 기존 운송을 분할할 때 정상편에서 전환한 수량을 차감하고, 출발지에서 실재고를 예약·출하 차감한다. 이미 운송 중인 화물을 바꾸려면 인계 지점·시간·취소 조건이 있어야 한다.
- 프로젝트는 입고 후 로트 ID가 없으므로 shipment_id는 운송 및 승인 장부에, 재고는 품목·공장 수량으로 유지한다. 재고 입고 후 특정 로트가 특정 작지를 살렸다는 확정 인과 대신 짝 반사실적 비교와 수량 배분 기록을 이용한다.
- 재요청 중복 방지: 동일 requirement의 미해결 수량에서 이미 승인·예약·운송 중인 긴급분을 차감한다. 거절·취소 시 예약 해제. 서로 다른 요구에 공통 화물이 사용될 수 있으므로 수량 합계가 출하 수량을 넘지 않도록 한다.
- 실제 비용은 계약상 의무가 발생할 때 accrual/commitment로 기록하고 송장 도착 시 차액만 조정한다. 종료 후 도착한다는 이유만으로 예약된 급행 비용이 0이 되면 안 된다.

기존 프로젝트의 물리적 제약(차량·도크·BOM·운행 규칙)을 유지한다. 업계 문서의 승인 필드 및 FCA의 통합 모형을 근거로 한 설계: https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html ; https://doi.org/10.1504/EJIE.2022.121895 .

### 5.2 종료 편향을 먼저 수정해야 하는 이유

프로젝트 제공 장부에 따르면 종료일까지 미완료인 작지는 지각 비용을 0으로 기록한다. 긴급편이 이미 늦은 주문을 종료시키면 오히려 장부상 지각비가 증가하는 역전이 가능하다. 이것은 산업 문헌의 일반 명제가 아니라 사용자 제공 장부 정의에서 나오는 수학적 결과다.

정지 지시자 \(z_{p,t}=1\)은 공장 p가 그 틱에 수요가 있고 생산 가능 상태이나 자재 부족 때문에 시작 불가, 그 외 0으로 둔다. 정지 비용:

$$
C_{\rm stop}(H)=\sum_{p}\sum_{t=0}^{H-1} c_{p,t}z_{p,t}.
$$

\(c_{p,t}\)는 비용/틱. 정지 원인이 여러 부품이라도 한 공장/라인의 같은 틱을 중복 비용 처리하지 않는다. 실제 구현의 idle 정의가 다르면 원 장부를 변경하기 전에 계측으로 확인한다.

작지 j의 종료 틱 \(C_j\) (미완료면 \(+\infty\)), 납기 \(d_j\), 수량 \(Q_j\), 지각 단가 \(r_j\) [비용/(개·틱)], release \(l_j\). 기존 지각비:

$$
C_{\rm late}^{old}(H)=\sum_{j:l_j\le H}r_jQ_j[C_j-d_j]_+\mathbf1_{C_j\le H}.
$$

위 식의 미완료 항은 0으로 직접 정의한다(무한대 곱셈을 계산하지 않는다). 동일 작지 전체 수량 기반 요율을 보존한 발생주의 교정:

$$
C_{\rm late}^{acc}(H)=\sum_{j:l_j\le H}r_jQ_j[\min(C_j,H)-d_j]_+.
$$

release가 due보다 늦을 수 있는 입력은 그 의미를 별도로 검증한다. 주문 종료 시 과거 지각 전액을 다시 계상하지 말고, 매 틱 누적 또는 종료 때 미완료 발생분 추가 방식 중 하나를 쓴다. 완료된 주문 비용은 기존과 같다. 교정식은 H 이후 미래 지각을 예측하지 않으며 아직 미완료 주문을 완료로 간주하지 않는다. 부분 완료량에 비용을 매기는 다른 계약이면 단위별 미충족 수량을 적분하는 별도 장부로 정의하고 기존 whole-order 계약과 섞지 않는다.

정시율의 프로젝트 정의:

$$
OTIF(H)=\frac{\sum_{j\in J_H}\mathbf1(C_j\le d_j)}{|J_H|},\qquad J_H=\{j:0\le d_j\le H\}.
$$

작지 집합은 양 정책에서 동일한 외생 수요·납기로 고정. 분모 0이면 NA. 종료 미완료 중 이미 납기 지난 주문은 정시 분자에 들어갈 수 없다. 시작·종료 경계에 동일 이벤트 규칙을 적용한다. 표준 업계 OTIF 정의를 일반화한 것이 아니라 프로젝트 지표 그대로다.

교정 후에도 종료 직전의 비용 전가가 가능하므로 마지막 미완료 수량, outstanding premium commitments, 말단 재고/진행 운송, 봉인된 동일 추가 관측기간(새 주문 추가 여부 명시)을 별도 보고한다. 추가 관측기간에는 원래 due 집합을 바꾸지 않는다. 정지·지각 항목이 같은 손실의 중복 평가인지 경제 원가 정의도 점검한다. 외부 차감 수익을 실제 정지 비용 절감으로 오인하지 않는다.

### 5.3 계측 KPI (제안 정의)

| KPI | 분자/분모, 단위 |
|---|---|
| 긴급 발생률 | 승인 후 실제 출발한 unique expedite_id 수 / 전체 출발 shipment_id 수; 분모 0이면 NA |
| 공급업체 귀책 발생률 | 최종 공급업체 귀책 확정 긴급편 수 / 전체 출발편 수; pending 별도 |
| 긴급 물량률 | 긴급으로 도착한 개수 / 전체 도착 개수 (동일 SKU 또는 단위의 집합에서만 합산) |
| 긴급 비용률 | 공급망 전체 긴급 증분비 / 동일 기간 전체 운송 경제비; 계약 차감 회수 제외 |
| 승인 전환율 | 승인된 요청 수 / 결정된 요청 수; 대기 중 분리 |
| 승인시간·운송시간 | approved_tick-request_tick; available_tick-pickup_tick; 미완료는 검열 표시, quantile은 완료건만일 경우 분모를 명시 |
| 순편익 | 짝 비교에서 기준의 교정 총비용 − 긴급 정책의 교정 총비용 |
| 정지 회피량 | 기준 정지 라인-틱 − 긴급 정책 정지 라인-틱 (음수 가능) |
| 작지 종료·미완료 | OTIF, 동일 due 집합의 종료 수/열린 수, 열린 수량 및 이미 지각한 단위·틱 |

공급업체 성과에 긴급 운송을 포함하는 사례: https://docs.infor.com/se/2026.10/en-us/se/secuhelp/suppperfoverview.html 및 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2026/11/Ford-IATF-CSR_Nov-2026-SCCAF.pdf . 위 분모와 수식은 TAKT 자체 계측 규약이며 기업별 공식 KPI 식을 인용한 것이 아니다.

## 6. (d) 공개 데이터·코드·벤치마크 및 이용 조건

| 자료 | 확인 내용 | 접근/라이선스 및 활용 한계 |
|---|---|---|
| SimOpt Dual Sourcing System https://simopt.readthedocs.io/en/development/models/dualsourcing.html ; 개발 저장소 https://github.com/simopt-admin/simopt ; LICENSE https://github.com/simopt-admin/simopt/blob/master/LICENSE | 정상·긴급 2개 채널과 재고/미충족/주문비, 2개 주문수준 최적화. 공개 설명의 최적해 및 최적 목적값은 unknown. | MIT: 저작권·라이선스 고지 포함 조건으로 사용·변경·배포 가능. 단일품목 합성 모형이다. 소스 파일 직접 열기는 실패하여 구현과 문서의 기본값 일치 및 API는 검증하지 못함. 문서 lead_reg 항목이 110.00으로 표시되는 등 기본값은 코드 확인 후 사용. |
| David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), *SimOpt: A Testbed for Simulation-Optimization Experiments*, INFORMS Journal on Computing 35(2), 495–508. https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 | 논문 관련 소프트웨어/데이터 스냅샷과 CRN, bootstrap, 난수 스트림을 사용하는 실험 환경. | 논문과 연계된 MIT 저장소. 자동차 긴급 실측 자료는 아님. 스냅샷으로 모형/난수 재현 테스트 참고. |
| Falsafi et al. (2022) FCA 사례 https://doi.org/10.1504/EJIE.2022.121895 ; https://iris.cnr.it/handle/20.500.14243/396837 | 공개 저자 후인쇄본의 일정·교란·대안 선택 표(§5, Tables 3–6). | CNR 기록은 후인쇄본 open access/Creative Commons로 표시(정확한 CC 유형 not found), 출판본은 제한. 표를 참조해 소규모 재현 가능하나 전체 원자료와 실행코드·모든 운임계수 공개 다운로드 not found. |
| Baller et al. (2022) https://doi.org/10.1016/j.tre.2022.102734 ; https://portal.fis.tum.de/en/publications/optimizing-automotive-inbound-logistics-a-mixed-integer-linear-pr/ | 독일 공장 대규모 정상 인바운드 최적화 사례, 논문 초록·서지 공개. | 전체 SKU/노선 운임 데이터, 원 코드 및 데이터 라이선스 not found. 출판사 본문 접근 제한. |
| Magna 2014, Navistar 2025, Röchling 2024 | 교육 승인 샘플 및 계약상 비용표. | 공개 열람 자료이지 오픈 데이터 라이선스나 기업별 실적 데이터셋은 아님. 원문: https://supplyweb.magna.com/documentation/files/01_english/3.2%20SupplyWeb%20-%20Supplier%20Training%20-%20Shipping%20Premium%20Freight%20and%20AETC.pdf ; https://www.navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January%202025_rev1.7.pdf ; https://www.roechling.com/fileadmin/downloads/Roechling_Automotive/Purchasing/RA_Global_Supplier_Logistics_Manual_DE_EN.pdf |

필요한 실측 데이터의 최소 스키마: anonymized shipment/requirement ID, lane, mode, quantity, weight, planned & actual pickup/arrival/available, quote time and price, regular contractual price, actual freight and chargeback, approval time/status, cause, inventory snapshots, BOM demand, actual shortage/line stop intervals and recovery production. 정상편과 급행편이 같은 상황에서 각각 어떻게 되었을지는 관측만으로 동시에 알 수 없으므로 대조 정책과 시뮬레이션이 필요하다. 위에 제시한 실제 정책별 원시 데이터셋은 **not found**. 따라서 공개 모델은 코드 정합성·구조 검증에, 사내 데이터는 계수 보정 및 외부 타당성 검증에 구별 사용한다.

## 7. (e) 재현 가능한 TAKT 검증 계획

이 절의 실험 설정, seed 및 기준은 사용자에게서 승인된 실험 결과가 아니라 **사전등록 후보안**이다. 기존 판정 계약이 이미 확정되어 있으면 아래 임의 숫자 대신 그 계약을 우선하고 결과를 보기 전에 확정한다.

### 7.1 손계산 가능한 단위 실험

합성 공장 한 곳, 초기 부족이 tick 100에 발생, 정상 자재 사용가능시각 160, 급행 사용가능시각 120, 정지비 10 CU/tick, 해당 구간에 모든 다른 BOM·라인 자원 충분, 적재·도크·승인 시간은 위 ETA에 포함. 필요한 단일 배치 물량을 보낸다고 가정. 다른 장부는 동일, 급행 증분비만 200 CU.

| 케이스 | 정상 정지 틱 | 급행 정지 틱 | 회피 정지비 | 증분비 | 기대 결과 |
|---|---:|---:|---:|---:|---|
| A 기본 | 60 | 20 | 400 CU | 200 CU | 승인, 순절감 200 CU |
| B 운임만 400 | 60 | 20 | 400 | 400 | 동률이면 유지 |
| C 운임만 500 | 60 | 20 | 400 | 500 | 거절 |
| D 도크 때문에 급행도 tick 160에 사용가능 | 60 | 60 | 0 | 200 | 거절 |
| E 다른 필수 BOM도 tick 160에 도착 | 60 | 60 | 0 | 200 | 단건 급행 거절; 공동 운송은 별도 평가 |
| F 승인/공급재고/차량 용량 불가 | 60 | 실행 불가 | NA | NA | 거절 또는 정상 대안 |
| G 비용만 공급업체로 이전, 물리 동일 | 60 | 20 | 400 | 200 | 공급망 전체 순절감은 A와 동일 |

CU는 비용 단위. 이 표는 식의 산술 검산이고 실제 현장 수치가 아니다. 정상·급행 도착 전후 같은 틱 처리 순서를 사용한다. 별도 경계 테스트: 0비용, 음의 증분비(정상편 취소 절약), 예약 후 취소, 중복 AETC, 부분 선적, ETA 초과, 여러 수요가 한 물량을 공유, 종료 뒤 송장 확정, 종료 직전 미완료 지각. 지각 교정 예: \(H=100,d=80,Q=2,r=3\)일 때 미완료는 기존 0, 교정 120 CU; tick 90 완료 시 60 CU. 동일한 생산/수요 상태에서 더 이른 종료가 지각비 때문에 불리해져서는 안 된다.

### 7.2 팔(arm)과 보류 판

| 팔 | 정책 | 목적 |
|---|---|---|
| P0 | 현재 봉인된 활성 배차 정책 + 긴급 기능 비활성(기존 긴급 기능이 있다면 활성 상태 그대로를 별도 기준으로 유지) | 기준판 |
| P1 | slack<0이고 물리적으로 시간을 줄이는 실행가능 급행 후보 중 최소 필요 수량/최저 견적, 기존 승인 제약 만족 | 시간여유 기반 단순 비교; 공통 비용 장부 사용 |
| P2 | P1 후보에 비용 반사실적 평가·다른 BOM 및 도크까지 포함, \(N_t>0\) 시 승인 | 제안 정책 |
| P3 | 제한된 소규모 상태에서 모든 후보 조합을 동일 미래 표본으로 평가하는 예산 무제한에 가까운 oracle (실제 미래 정보 금지) | 후보 누락/근사 오차 진단용; 운영 성능 비교 기준 아님 |

P0–P2에는 동일 수요, 초기재고, 차량, 도크, 운송 옵션 물리 제약, 비용·승인 계약, 시뮬레이션 종료 및 수요 집합을 사용한다. P1/P2의 급행 비용은 동일 견적 생성기/운송 자원 모형에서 나오도록 한다. 조정용 Leipzig의 예시 seed 10001–10030; 봉인 평가 seed 20001–20030. 완전히 보류할 판은 BMW Spartanburg(동일하게 seed 20001–20030, Leipzig로 보정한 정책 계수 유지). 나머지 Regensburg, Škoda, Mikawa, Asan은 추가 외부 판 검증이며 결과를 본 뒤 재튜닝하지 않는다. 이는 판 분할 및 30쌍의 실행계획 제안이지 통계적 충분성을 보장하는 표본크기 근거가 아니다. 실제 판 파일·현행 정책 ID/커밋·정확한 시드 존재는 미확인. 원래 사용 중인 실험 seed 및 보류 판 계약이 있으면 먼저 확인하여 충돌 없이 봉인한다.

교란 케이스는 정상 운영(불필요한 급행 탐지), 단일 상류 지연, 두 BOM 동시 부족, 교통/운송 지연, 도크 혼잡, 급행 예약 실패, 고객 수요변경, 종료 직전 미완료를 포함한다. 교란 크기/시각/대상 품목은 현실 추정이라고 하지 않고 봉인된 테스트 fixture로 두며 정책이 미래 교란을 보지 못하게 한다. 수송비 민감도는 §4.3의 합성 격자와 실제 견적 데이터가 있으면 별도로 검증한다.

### 7.3 공통 난수와 판정식

Paul Glasserman, David D. Yao (1992), *Some Guidelines and Guarantees for Common Random Numbers*, Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 . CRN은 양의 공분산이 있을 때 차이의 분산을 줄인다. 같은 정수 seed만 재사용한다고 이벤트 경로가 달라진 두 팔의 대응 난수까지 같은 것은 아니며, 일반적인 분산 감소 보장은 조건부다. 원 논문을 참고한 프로젝트 실행 규칙:

$$
\operatorname{Var}(X-Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)-2\operatorname{Cov}(X,Y).
$$

수요, 공급고장, 도로 교란, 처리시간 등 외생 난수를 별도 스트림 또는 고정 event-key로 생성. 새 긴급 수송의 고유 난수는 독립 스트림. 조정용·판정용 seed 및 정책 내 예측 샘플을 분리한다. 각 짝 s의 교정 총비용 및 OTIF 차이를 기록한다.

$$
D_s=C^{P2}_s-C^{P0}_s,\qquad
R_s=\frac{D_s}{C^{P0}_s}\quad(C^{P0}_s>0),\qquad
O_s=OTIF^{P2}_s-OTIF^{P0}_s.
$$

비용 절약은 \(D_s<0\), 정시율 향상은 \(O_s>0\). 상대 비용은 짝별 평균 비율과 합계 비용 비율을 서로 구별한다. 각 metric의 표본평균 \(\bar D=n^{-1}\sum_sD_s\), 표본표준편차 \(s_D=\sqrt{\sum_s(D_s-\bar D)^2/(n-1)}\). 독립 짝 및 근사 정규성이 적절하면 평균 차이 95% 양측 t 구간

$$
\bar D\pm t_{0.975,n-1}\frac{s_D}{\sqrt n}.
$$

짝 단위 bootstrap 구간도 병기하고, 단건 운송이나 틱을 독립 표본으로 재표집하지 않는다. t 구간은 보장된 정확도가 아닌 가정하의 추정이다. SimOpt 실험 및 bootstrap 참고: Eckman, Henderson, Shashaani (2023), INFORMS Journal on Computing 35(2), 495–508, https://doi.org/10.1287/ijoc.2023.1273 .

### 7.4 채택·반증 기준

[제안] 최소 채택 조건: Leipzig 봉인 seed 및 완전 보류 Spartanburg에서 교정 총비용 차이의 95% 구간 상한이 0보다 작고, OTIF 차이의 95% 구간 하한이 0 이상이며, 새 합법성 위반·물량 보존 위반·새 차단 작지 없음을 확인. 이것은 엄격한 비용우위+서비스 비열화 후보 계약이며 기존 프로젝트의 승인된 허용마진이 있을 때는 그 값을 사전에 적용한다. P2가 P1 대비 추가 계산시간을 정당화하는지도 별도 비교한다. 다중 판에서 통계적 확증을 주장하려면 비교 계획/다중성 처리를 사전 선언하고 다른 판은 탐색 결과로 분리할 수 있다.

| 반증/불채택 조건 | 판정 |
|---|---|
| A–G 단위 실험 중 기대 결과 불일치, 재고 음수/중복 운송/도크 또는 운행 위반, 비용 회계 불변식 실패 | 구현 반증, 비용 성과와 무관하게 기각 |
| 보류 판에서 비용 차이 95% 하한이 0 초과 | 제안 정책의 비용 절감 가설 반증 |
| 보류 판에서 OTIF 차이 95% 상한이 허용 열화마진보다 낮음 | 서비스 가설 반증 |
| 비용 구간이 0을 포함하거나 OTIF 개선/비열화 입증 부족 | 미결/미채택, 반증과 구별 |
| 기존 closure-only 비용에서만 개선, 교정 장부 및 종료 이후 관측에서 반대 | 종료 편향 의심, 채택 보류 |
| 급행이 다른 BOM·도크에 막혀 정지 절감 예측을 반복적으로 초과 추정하거나 외부 긴급 용량을 무한으로 놓아야만 개선 | 모델 가정/후보 점수 반증; 물리/예측 모형 개선 후 재시험 |

요구 산출물: frozen manifest(코드 SHA, 판/비용표 hash, 난수 스키마 및 시드, 수요·교란 fixture, 정책/승인 버전, 비용 범위, 종료 규약, 마진), seed별 CSV, 모든 승인·거절 사건 로그, 비용 항목별 reconciliation, OTIF 분자/분모·열린 작지, 차량/도크 용량 및 법규 보고, 분기 예측 vs 실제 결과, CI 및 held-out 판정. 현재 이 보고서 작성 시 실험을 실행하지 않았다.

## 8. 확립된 사실과 불확실성, 출처 접근의 한계

- 확립: 해당 회사 문서에 실제 승인 절차와 귀책 비용 분담이 존재하며, 운송비와 정지 차감액을 별도 항목으로 두는 사례가 있다. 회사별 명문 규정의 근거는 §2, §4의 URL이다.
- 확립(가정 내): dual-index와 도크·모드 통합 MILP에 학술적 사례가 있다. 프로젝트 전역 최적성이나 정지 절감 성과는 아직 증명되지 않았다.
- 관행/귀납: 시간 여유와 생산 중단 위험을 보고 긴급 수송을 검토하고, 근본 원인·승인번호·실제 운임을 추적하는 패턴. 특정 회사 계약 간 공통점일 뿐 전 세계 OEM 공통 의무가 아니다.
- 미확인: 고정 배수, 실측 운임–회피 정지비 쌍, 다섯 권역 실제 OEM 내부 비용, 현장 PFA 승인 확률과 시간. 숫자를 추측으로 보충하지 않았다.
- 조사 접근 한계: 사용자가 지정한 https://docs.infor.com/se/2026.10/en-us/se/secuhelp/premiumfreightoverview.html 은 직접 열기 실패(cache miss). 동일 제품/버전의 공식 공급자 업무흐름 및 상세·수정·AETC 요청 문서 검색 색인에서 내용을 확인하고 열기를 시도했으나 해당 HTML 직접 열기도 실패한 경우가 있다. 독립적으로 Magna 공식 교육 PDF와 DTNA/AAM/HARMAN/Navistar/Röchling/Ford 공식 PDF의 관련 텍스트를 열어 검토했다. PDF 페이지 이미지 스크린샷은 시도했으나 서버 cache miss로 실패해 텍스트 추출본을 사용했다. FCA 후인쇄본의 관련 절/표 텍스트를 검토했으며, 원 논문 수식을 TAKT 표기로 축약한 부분은 명시했다. Baller 및 Veeraraghavan–Scheller-Wolf는 확인 가능한 공식 초록 중심이며 본문 모든 세부를 감사했다고 주장하지 않는다. World Bank는 공식 웹 요약을 사용했다. SimOpt는 문서·저장소·라이선스 확인 수준으로 코드 실행 검증은 하지 않았다. Navistar 표지/개정 기록 날짜 표기에 차이가 있어 v1.7(2025)로 식별했다.
- 조사 과정에서 제안한 판 분할, seed, 민감도 격자, 승인 조건, 기록 스키마, 종료 보정·채택 계약은 설계 선택이다. 프로젝트 실제 계약·설정으로 확정한 것이 아니다.

## 9. 최종 권고 → 지원 출처

| TAKT 적용 권고 | 지원하는 원문 URL |
|---|---|
| 필요 시각/정상 ETA 기반 후보 탐지, 별도 사전 승인번호 및 수량·사유·책임 기록 | https://docmaster.supplier.daimlertruck.com/DMPublic/en/doc/ALD06000039.2025-06-02.EN.pdf ; https://docs.infor.com/se/2026.10/en-us/se/secuhelp/pfaviewauthdetail.html |
| 최초 지급자와 귀책 부담자 분리, 추가비 청구·정산, 내부 이전 비용의 중복 방지 | https://www.aam.com/docs/default-source/suppliers-portal-documents/supplier-requirements-manual/supplier-requirements-manual_4-28-26-updated.pdf ; https://www.harman.com/Documents/SupplierLogisticsManualforHARMANAutomotive-June2024.pdf |
| 정지비와 운송비의 고정 배수 금지; 계약 단가/실제 경제비 구별, 증분 손익분기 비교 | https://www.navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January%202025_rev1.7.pdf ; https://www.roechling.com/fileadmin/downloads/Roechling_Automotive/Purchasing/RA_Global_Supplier_Logistics_Manual_DE_EN.pdf |
| 운송수단·도크·내부 운반·상류/하류 BOM의 공동 평가 | https://doi.org/10.1504/EJIE.2022.121895 ; https://doi.org/10.1016/j.tre.2022.102734 |
| 정상/긴급 재고 위치는 비교 정책 또는 후보 생성용으로 활용, 원 가정의 전역 최적성 주장 금지 | https://doi.org/10.1287/opre.1080.0552 ; https://simopt.readthedocs.io/en/development/models/dualsourcing.html |
| 발생주의 미완료 지각 교정과 긴급 계약비 누적, 원장 병기 | 사용자 제공 프로젝트 장부 정의(내부 자료, 공개 URL 없음); 정산 기록 참고 https://docs.infor.com/se/2026.10/en-us/se/sesuhelp/gct1576148284170.html |
| 공통 난수 짝 비교, 동결 seed, 별도 보류 판, 반증 계약 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 |
