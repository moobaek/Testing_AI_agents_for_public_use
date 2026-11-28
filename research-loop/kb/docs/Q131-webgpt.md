---
id: Q131-webgpt
question_id: Q131
domain: logistics
source: webgpt
title: MMOG/LE 의 용량 계획 · 위기 관리 문항과 보고된 효과의 근거 수준
origin: 무백 2026-11-28 17:24 "필요한 연구면 그록으로 도움받으면서 웹지피티 이용해서 쌓아" — 그록 탐색(scout/20261128-grok-inbound-practice.md)에서 뽑음
---
# Q131 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q131. MMOG/LE V6 용량 계획·위기관리 기준과 긴급운송비·재고 절감 근거: TAKT 자동차 인바운드 물류에 대한 검증 설계

조사일: 2026-11-28. 대상: AIAG/Odette Global Materials Management Operations Guideline/Logistics Evaluation (MMOG/LE) V6.0, 2023년 3월판과 관련 공개 자료. Deep Research를 사용하지 않고 일반 웹 검색, 공식 문서 열람, 학술 문헌 및 공개 데이터 검색으로 조사했다.

## 0. 결론과 근거의 등급

**채택 권고: MMOG/LE를 배차 알고리즘이 아니라, 공급망의 정보·용량·위기 대응 절차에 대한 설계 계약으로 채택한다. 절감률 85% 또는 60%를 비용 계수나 성공 판정 기준으로 채택하지 않는다.**

| 질문 | 판정 | 근거 |
|---|---|---|
| 무엇을 요구하는가? | 확립된 규범: 수요 대비 자원 확인, 위험 통보, 비상 계획과 검증, 정상화 및 교훈 반영. 특히 3.2.2.1/2는 F3, 2.5의 다섯 기준은 F2이다. | AIAG/Odette, 2023, V5/V6 공식 대조표 pp. 4–6: https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| 85% 긴급운송비 감소가 사실인가? | AIAG가 공표한 성과 수치라는 점은 확립. Gates의 개별 전후 사례는 비슷한 규모의 감소를 뒷받침한다. 그러나 대표 평균·인과효과·V6 특정 항목의 효과인지는 확인되지 않는다. | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline ; https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0 |
| 재고 60% 절감은 가능한가? | 일부 ERP/EDI와 프로세스 개선 사례에서 보고됐다. 물리적 수량, 재고 금액, 보유비, 원자재 재고는 별개 지표이다. | https://www.qad.com/case-studies/automotive-glass-manufacturer ; https://www.aiag.org/collaboration-hub/spotlights---successes/s-s-full-story/lists/success-detail/global-mmog-le-work-group |
| 독립 학술 근거는? | 납품 성과와의 연관성 및 도입자의 긍정적 인식은 관찰 연구·인터뷰로 뒷받침된다. 두 절감률의 인과적 추정치는 not found. | Graeml et al., 2011, Brazilian Business Review, https://doi.org/10.15728/bbr.2011.8.3.1 ; Peinado & Graeml, 2012, REAd, https://doi.org/10.1590/S1413-23112012000300002 |
| TAKT 적용 | 용량 부족을 조기 탐지하고 정규 공급망·비상 운송을 구별하며, 공장 전체 BOM 결합 제약하에서 대응 비용을 검증한다. | Odette LG11 https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; Avci & Selim, 2018, Omega, https://doi.org/10.1016/j.omega.2017.08.016 |

이하 **[규범]**은 표준/고객 문서의 요구, **[관찰]**은 보고된 자료 또는 연구 결과, **[방법]**은 수학적 정의나 공개 방법, **[제안]**은 TAKT용 설계, **[미확인]**은 not found를 뜻한다. 표준 제정기관이 어떤 성과를 보고했다는 사실과 그 성과가 표준 때문에 생겼다는 주장은 별개로 취급한다.

### 조사 범위 및 접근 한계

공식 V6 소개·지침, V5/V6 대조표, 2009년 AIAG 도입효과 발표자료, Odette LG11 및 LK03, IATF 공식 해석, Ford 고객 요구사항, QAD 사례, 자동차 공급망 위험·재고 연구, 공개 데이터 및 코드 순으로 검색했다. 검색어는 MMOG/LE capacity planning, crisis management, premium freight, inventory, empirical study, supplier self-assessment, automotive disruption, capacity assessment, inventory replenishment 등을 조합했다. V6 대조표의 원문 텍스트와 주요 조항을 확인했다. 일부 PDF는 페이지 이미지 조회가 실패하여 추출 텍스트로 확인했고, Ford CSR 및 LK03의 일부 페이지 이미지는 확인했다. 학술 원문 중 일부는 403/캐시 실패 등으로 초록·검색에 노출된 원문 또는 저자의 공개 학회판까지만 확인했다. 전체 유료 카탈로그를 구매하거나 실제 고객사 평가 원장에 접근하지 않았다. 따라서 정식 심사 결과, 원자료 재분석 및 전수 문헌고찰을 대신하지 않는다. 검색에서 발견되지 않은 항목은 not found로 명시한다.

## 1. (a) 의사결정의 운영 정의와 정보 경계

### 1.1 표준의 목적·버전·범위

[규범] MMOG/LE는 2004년부터 사용된 자동차 공급망 관리 프로세스의 자체평가·개선 체계이다. V6는 2023년 개정에서 용량, 위기, 하위 공급사 연계 등 공급망 회복력에 초점을 추가했다. Full/Basic 프로파일은 적용 범위가 다르며 자체평가와 고객 검증을 구별해야 한다. 이 도구가 특정 MILP, 재고 정책 또는 배차 휴리스틱을 의무화한다는 근거는 not found.

출처: AIAG/Odette, *Introduction and Instructions Version 6.0*, 2023.03, §§1–5, https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; Odette, V6 발표, https://www.odette.org/news/story/mmog-le-version-6-is-here-act-now ; https://www.odette.org/mmog

### 1.2 TAKT에서 무엇을 결정할 것인가

[제안] 세 층으로 구분한다. (i) 전략 층: 계약 용량, 생산·운송 설비, 인력과 보관 공간 및 비상 공급 계약. (ii) 전술 층: 시변 수요에 대해 앞으로 필요한 생산/출하량, 트럭 및 도크 부하, 품목별 목표 버퍼와 예약. (iii) 운영 층: 현재 시점에 출발할 투어·화물, 부족 통보, 대체 경로·긴급운송 발동 및 정상화. 8.6일의 판은 (ii)의 단기 부분과 (iii)의 실험에 적합하지만 수개월/수년의 용량 투자나 PPAP 효과를 검증하기에는 부족하다.

| 결정 객체 | 결정 시점의 가시 정보 | 실제로 결정하는 값 | 금지 정보 |
|---|---|---|---|
| 수요·용량 점검 | 받은 발주/출하 일정 버전, 예측, BOM, 공정시간, 교대, 정비, 도크 예약, 트럭·운전자 상태 | 부족 예상 품목·구간·자원, 필요 여유량 | 앞으로 발생할 실수요 및 고장 시간 |
| 보충·배차 | 현재 가용 재고, 수송 중 수량과 ETA, 기존 약속, 합법 운행 가능 시간 | 출발/대기, 적재량, 경로, 우선순위 | 미래 도착·교통의 실제값, 미래 난수 |
| 위기 대응 | 시각이 기록된 알림, 관측한 중단, 고객/공급자 통보, 추정 회복 범위, 승인된 대체 자원 | 경보, 보류, 재배정, 긴급 운송 요청 | 실제 복구일을 미리 아는 오라클 |
| 정상화 | 공급 재개·운송망·인력·재고 확인, 파트너 승인, 미결 작지 | 정상 계획 복귀, 밀린 주문 회복 | 미래가 안정적이라고 사후 판정한 정보 |

근거 방향: MMOG/LE 3.2, 2.5; Odette LG11; Ford에서의 위험노출 분석 연구 Simchi-Levi et al. (2015). https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; https://doi.org/10.1287/inte.2015.0804

[제안] 상태에는 event_time(실제 발생), observed_at(수신·관측), valid_from/to(유효기간), source_id, revision, confidence, owner를 둔다. 시각 t에 observed_at ≤ t인 자료만 정책에 제공한다. 평가기는 전체 사건을 볼 수 있으나 정책은 볼 수 없도록 분리한다. 외생 수요 테이프와 계획 공개 테이프도 별도 저장한다. 장기 예측이 현재 엔진에 없으면 이를 자동 생성해 진짜 OEM 예측으로 부르지 않고 합성 시나리오로 표시한다.

### 1.3 실제 기준 3.2: Capacity Planning

[규범] 공식 V5/V6 대조표의 V6 열을 기준으로 요약한다. 아래 표의 설명은 원문 번역 복제가 아니라 적용 목적의 요약이며, 조항별 증적 열은 본 보고서의 제안이다.

| V6 조항 | 가중치 | 핵심 요구 요약 | TAKT에서 남길 증적 |
|---|---|---|---|
| 3.2.1.1 | F2 | 미래 사업 시나리오와 자원 수요를 고려한 전략 계획 | 수요 시나리오/계약량/장기 자원표 |
| 3.2.2.1 | F3 | 생산·서비스 수요 예측과 출하 일정 수신 시 자원 검토, 제한 사항 고객 통보 | 일정 버전, 자원 부족표, 알림 기록 |
| 3.2.2.2 | F3 | 제품 생애주기 SCM 용량 관리 참여 및 고객 요구 정기 검토 | 계약량·보관·운송·용기·담당자 기록 |
| 3.2.3.1–2 | F1 각각 | PPAP 소요를 일정에 반영하고 SCM 참여 | 승인·시험생산용 수요 구분 |
| 3.2.4.1 | F2 | 변경/단종 공급 유지 및 사전 전달 | 품목 버전별 소진·전환표 |
| 3.2.5.1–3 | F2, F1, F1 | 서비스 부품 전환 시 계약·계획 인자 재검토 | 납기, 최소주문량, 포장/운송 조건 |

출처: AIAG/Odette, *Compare V5 / V6*, 2023.03, pp. 5–6 (3.2). https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf

핵심은 평균 생산량을 한 번 계산해 끝나는 것이 아니다. 고객의 단기 출하 일정과 중·장기 예상량을 시간별 용량과 비교하고, 문제가 고객 생산에 영향을 미치기 전에 전달할 수 있어야 한다. 실제 고객의 시간 버킷·예측 형식·통보 SLA는 고객 합의에 따라 달라지므로, 모든 업체에 적용되는 고정 1시간/1일/13주 규칙은 not found. 예시 메시지로 V6 3.2.2.1은 830/DELFOR와 862/866/DELJIT 계열을 들고 있다. 출처: 같은 공식 대조표 p. 5, https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf

### 1.4 실제 기준 2.5: Crisis Management

[규범] V6에 신설된 2.5는 위기 진입과 종료를 모두 다룬다. 일반 위험 및 비상계획의 F3 요구는 1.7에 별도로 있어, 2.5가 모두 F2라는 사실을 위기 대비가 중요하지 않다는 의미로 해석하면 안 된다.

| 조항 | 가중치 | 핵심 요구 요약 | 제안 증적 |
|---|---|---|---|
| 2.5.1.1 | F2 | 위기 시 동원할 책임·기능·자원이 정의된 사업연속성계획(BCP) | playbook 버전, 대체자원, 승인 주체 |
| 2.5.1.2 | F2 | 고객 운영 피해에 신속히 통보·대응 | 탐지/발신/수신/조치 타임스탬프 |
| 2.5.1.3 | F2 | 공급자에게 영향과 잠재 문제 전달 | 공급망 메시지 로그 |
| 2.5.2.1 | F2 | 복귀 가능 여부 확인 및 공급망 파트너와 재가동 동기화 | 재개 조건과 승인 |
| 2.5.2.2 | F2 | 사건 후 교훈을 검토하고 재발 방지 | 사후 검토, 조치와 재시험 결과 |

[규범] 연관 조항: 1.7.2.1–2(F3)는 비상 계획의 기록·검증·교육, 1.7.2.3(F2)은 IT 복구 허용시간, 6.9.1.1–2(F3)는 하위 공급사 위험평가와 비상계획, 1.3.2.6(F2)은 표준 물류비와 비효율에서 발생한 추가비용 계측을 다룬다. 출처: AIAG/Odette V5/V6 대조표 pp. 1–3, 5, 12, https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf

[규범, 별개 표준] IATF 16949 6.1.2.3 SI 3은 중단 대비, 고객 영향 통보, 필요 시 시뮬레이션을 포함한 주기적 유효성 시험, 최소 연 1회 다기능팀 검토, 교육, 비정상 정지 후 재시작 시 제품 사양 확인 등을 규정한다. 이는 MMOG/LE 자체 조항의 번호나 가중치와 혼동하지 않는다. IATF, 2022년 5월 공개 *Sanctioned Interpretations*, pp. 4–5, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf

### 1.5 평가 점수의 의미

[규범] V6 공식 지침에서 F1/F2/F3는 각각 1/2/3점이며 Full A는 모든 F3 충족, F2 미충족 9개 미만, 총점 95% 이상이라는 조건을 둔다. Full C는 F3 미충족 존재, F2 미충족 16개 이상 또는 총점 85% 미만 조건 중 하나에 해당한다. Basic은 ZA/ZB/ZC 분류를 사용하며 Full과 등가가 아니다. 가중 점수의 산식 개념은 취득 점수 / 적용 가능한 최대 점수 × 100 이며, N/A 적용·승인과 분류 예외는 공식 도구의 규칙대로 처리한다. 이 가중치는 경제적 손실함수의 계수나 F3 실패 확률이 아니다. 출처: AIAG/Odette, 2023, Introduction §§4–5, https://www.odette.org/mmognp/mmog_introduction_v6.pdf

[제안] TAKT의 Q131 평가에는 실제 MMOG 인증 등급을 출력하지 않는다. 위 조항을 traceable requirement로 관리하고, 실험 성공과 문서상 프로세스 충족을 별도 칸에 기록한다. 실제 고객의 승인·교육·감사 이력 없이 Level A를 표방하지 않는다.

## 2. (b) 표준 방법, 수식 및 정의

### 2.1 Odette LG11 생산능력 평가 도구: 직접 사용할 수 있는 공식

[방법] Odette의 2014년 6월 LG11 *Production Capacity Assessment Tool Guidelines*는 설비별 계획 용량과 실측 용량을 구별하고, 생산 과정에서 사이클·정지·양품·불량 등을 측정해 고객 수요와 비교한다. §4 용어집의 생산능력 공식은 다음과 같다.

$$
C_{r,p,w} = H_{r,w}\frac{3600}{\tau_{r,p}}\eta_{r,p,w}\lambda_{r,p,w}
$$

| 변수 | 단위 | 의미 |
|---|---|---|
| C | 양품 개/주 | 자원 r에서 품목 또는 품목군 p에 제공할 수 있는 용량 |
| H | h/주 | 가동 가능 개방시간(표준 또는 표준+추가 운영) |
| τ | s/개 | 순간 사이클 시간을 사이클당 생산수량으로 나눈 값 |
| η | 0–1 | 전체 효율(계획 정지·운영상 손실 등을 고려) |
| λ | 0–1 | 해당 품목에 할당된 가동시간 또는 운반구 비율 |

LG11의 효율 정의(백분율은 계산 전 소수화):

$$
\eta = \eta_{\rm op}\frac{H-H_{\rm plannedstop}}{H},
\qquad
\eta_{\rm op}=(1-u)(1-o)(1-r_{\rm rework}-s)(1-s_{\rm downstream})
$$

u는 비계획 정지율, o는 기타 손실율, r_rework는 라인 내 재작업율, s는 폐기율, s_downstream은 후속 공정 폐기 반영율이다. 각 손실율의 관측 분모를 LG11 용어집과 동일하게 유지한다. 이 식은 일반 OEE의 모든 산업 정의와 동일한 것으로 간주하지 않는다. 특히 계획 정지와 손실을 두 번 차감하지 않는다. H=0이면 용량 0으로 처리하며 효율 자체는 정의 불가이다.

공식 출처: Odette, 2014, LG11 §§2–4, 특히 pp. 14–16 용어집, https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf

LG11 예제: H=120 h/주, τ=50 s/개, η=0.707, λ=0.20이면 약 1,222 양품/주(자료 표의 내부 반올림 결과 1,221)로 고객 1,400개/주보다 부족하다. 예제에서 λ를 24%로 높이되 공유 자원의 총 할당을 확인해야 한다. 이는 LG11의 예시 입력이지 자동차 산업의 평균 효율/버퍼율이 아니다. 출처: LG11 pp. 11–13, https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf

[방법, 특정 OEM] Ford의 2025-02-06 발효 IATF 고객별 요구사항 §7.1.3.1은 CAR(Capacity Analysis Report)로 APPC/MPPC를 산정하도록 하고 공유 장비의 부하를 함께 검토한다. APPC ≥ APW(5일 운영), MPPC ≥ MPW(6일 운영)라는 비교가 명시된다. APW/MPW는 주간 수요 요구, APPC/MPPC는 공급자의 약정 용량으로 단위는 개/주이다. 이는 Ford 예시일 뿐 BMW, Škoda, Toyota, Hyundai의 동일 규칙이라는 근거는 not found. 출처: Ford Motor Company, 2025, *Customer-Specific Requirements for IATF 16949:2016*, pp. 6,14, https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/02/Ford-IATF-CSR_January-2025-FINAL.pdf

### 2.2 생산 외 자원까지 포함한 용량 여유 계산

[제안] LG11을 30초 틱의 가변 시간창으로 확장한다. 단일 평균 공장 용량만 비교하면 도크·트럭·운전자·보관공간·상류의 제약을 놓친다. 수요와 가용용량은 같은 시간 버킷, 단위, 품목 조합으로 맞춘다.

$$
W_{r,b}(t)=\sum_p a_{r,p}q_{p,b}(t)+S_{r,b}(t),
\quad
G_{r,b}(t)=A_{r,b}(t)-W_{r,b}(t),
\quad
U_{r,b}(t)=W_{r,b}(t)/A_{r,b}(t)
$$

b는 계획 시간 버킷, q는 t에서 알고 있는 예정 생산/운송량(개 또는 적재단위), a는 단위당 필요한 자원 시간(s/단위), S는 준비·전환 등에 필요한 시간(s), A는 가용 자원 시간(s), W는 부하(s), G는 여유(s), U는 부하비(무차원)이다. 공유 자원에는 여러 품목 부하를 합산한다. A=0, W>0은 불가능; A=W=0은 비적용. 차량 부하는 단순 거리나 적재량뿐 아니라 이동·적하·대기·휴식과 법규의 경로별 실제 실행 가능성을 평가한다. 병렬 도크와 차량의 시간합계는 필요조건이며 개별 일정의 충분조건은 아니다.

[제안] 생산의 개방시간 H를 이미 정지/효율까지 반영한 A와 중복하지 않는다. 시간 버킷별 자원은 계획 가능 시간과 관측 불확실성을 분리하고 각 판에 기존 운전자 제약을 동일 적용한다. G<0이면 용량 부족 플래그를 생성하며 G≥0이어도 순서, BOM, 운송 리드타임 때문에 실현 불가능할 수 있다.

근거: LG11 공유 부하·용량 계산 https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; Ford CAR https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/02/Ford-IATF-CSR_January-2025-FINAL.pdf ; Odette DCP 안내 https://www.odette.org/resources/planning-and-performance

### 2.3 BOM, 공급 계획, 부족시점 예측

[제안] p 공장, i 부품, k 배치, τ 미래 틱에 대해 현재 정보로 재고를 전개한다. \hat R은 예정 입고, \hat D는 계획 소비, I는 현재 가용 재고이다.

$$
\widehat I_{p,i}(\tau\mid t)=I_{p,i}(t)+\sum_{u=t}^{\tau-1}(\widehat R_{p,i}(u\mid t)-\widehat D_{p,i}(u\mid t))
$$

$$
\widehat D_{p,i}(u\mid t)=\sum_k b_{i,k} x_{p,k}(u\mid t)
$$

b_{i,k}는 배치당 품목 i 사용량(개/배치), x는 계획 배치 수(배치/틱). 실제 소비는 재고와 실행 가능한 공정에 의해 제한하며, 예측 음수는 부족이지 실제 물리 재고가 아니다. 현 시뮬레이터에서는 입고 후 lot 추적이 없으므로 품목별 총량 단위로 계산하고 물리 로트 추적을 검증했다는 주장은 하지 않는다(프로젝트 제공 brief 00-PROJECT-BRIEF.md, 내부 잠정 측정).

$$
\tau_{p,k}^{\rm short}(t)=\min\{\tau\ge t:\exists i,\ \widehat I_{p,i}(\tau\mid t)< b_{i,k}\}
$$

단, 실제로 시작 예정인 배치에 대해 평가하고 계획기간 중 부족이 없으면 +∞. 동시에 필요한 모든 부품의 재고가 충족되어야 하므로 한 부품의 운송량 증대가 곧 완제품 생산량 증대인 것은 아니다. 수송 중 재고는 실제 도착 전 가용으로 보지 않는다. 주문·수송 일정은 revision별로 관리한다.

[방법] Avci & Selim은 합류형 공급망에서 수요 예측 조정, 안전재고, 공급자 유연성을 최적화하여 보유비 및 인·아웃바운드 긴급운송 비율을 다목적으로 다뤘다. 자동차 공급망 적용 사례를 제시하나 이 논문은 MMOG/LE 자체의 효과 실험이 아니다. Mualla Gonca Avci, Hasan Selim (2018), *Omega* 80, 153–165, https://doi.org/10.1016/j.omega.2017.08.016 ; 공개 초록/절 발췌 https://www.sciencedirect.com/science/article/pii/S0305048316303474 (전체 본문 열람 시 403). 상세 사례의 원자료·운송 계수와 검증된 절감률: not found.

[방법] Odette LG09 *Collaborative Forecasting* (2013.10)은 FAI와 WTS를 다룬다. 본 조사에서 해당 지표 원문의 정확한 산식 전체는 not found. TAKT에서는 임의의 지표를 FAI/WTS라 명명하지 않고 다음의 공개 정의를 사용한다.

$$
{\rm WAPE}_h=\frac{\sum_{p,i,t}|D_{p,i,t+h}-\widehat D_{p,i,t+h\mid t}|}{\sum_{p,i,t}D_{p,i,t+h}}
$$

분모는 실제 소비 또는 실제 고객 수요 중 사전에 정한 하나의 수량, h는 예측 리드타임(틱), D는 실수요(개/버킷)이다. 분모 0이면 NA. WAPE는 본 실험에서 택한 오차 정의이며 MMOG 지정 산식은 아니다. 출처(예측 평가의 필요성): https://www.odette.org/resources/collaborative-forecasting

### 2.4 위기: Time to Recover (TTR), Time to Survive (TTS), 영향도

[방법] David Simchi-Levi, William Schmidt, Yehua Wei, Peter Yun Zhang, Keith Combs, Yao Ge, Oleg Gusikhin, Michael Sanders, Don Zhang (2015), *Interfaces* 45(5), 375–390, “Identifying Risks and Mitigating Disruptions in the Automotive Supply Chain”는 Ford와의 연구에서 중단 영향에 근거해 위험 대응 자원을 우선 배치하는 모델을 제시했다. 사건 지속시간이 알려지지 않은 상황도 다룬다. 해당 접근의 적용 사례는 MMOG 도입의 통계적 효과와는 별개이다. https://doi.org/10.1287/inte.2015.0804 ; 저자 공개본 등록 https://dspace.mit.edu/entities/publication/d44ef29a-78b6-4ec5-a537-d6e4c4f3f55a ; 저자의 TTR/TTS 설명 https://www.conference-board.org/research/human-capital-briefs/blg-00-1-3746

[제안] TTR_j는 자원 j 중단부터 기능 회복까지 걸리는 시간(틱), TTS_j는 j의 공급 없이 대체수단까지 고려해 고객 생산 요구를 충족할 수 있는 시간(틱). 정확한 원논문의 최적화 수식 재현이 아니라 TAKT에서 관측 가능한 경보량으로 다음을 정의한다.

$$
{\rm TTS}_j(t)=\inf\{h\ge0:\exists\ \text{필요 생산이 공급부족으로 불가능한 시점 }t+h\}
$$

기준은 j가 계속 중단된 조건의 사전 정의된 합법 대체 정책이다. 비교창까지 중단이 없으면 우측 절단(right-censored) 상태로 표시하고 ∞ 또는 관측창의 하한을 함께 보고한다. 회복시간 추정값 \widehat{\rm TTR}_j(t)와 TTS의 차이를 부족 위험으로 본다.

$$
M_j(t)=\widehat{\rm TTS}_j(t)-\widehat{\rm TTR}_j(t)
$$

M_j<0이면 공급 회복 전 부족 가능성이 있다는 경보. 단순 확정 예측 대신 동일한 관측정보로 가능한 회복 시나리오 s의 집합을 구성한다. 확률 자료가 있으면 P_s(M<0)를 추정하고, 자료가 없으면 확률을 만들어내지 않고 시나리오 범위로 보고한다.

$$
{\rm Impact}_{j,s} = C_{\rm red}(\pi;\,j\text{ disrupted},s)-C_{\rm red}(\pi;\,\text{nominal},s)
$$

C_red는 정지비+보정 지각비, π는 동일 정책. 해당 값은 원 논문의 REI 정의 자체가 아닌 TAKT의 비용 영향 지표이다. 중단이 특정 작업의 생산을 우연히 지연시켜 비용이 줄어드는 경우도 숨기지 않는다. 자원별 최대 영향/분위수로 우선순위를 만들되 실제 발생확률로 해석하지 않는다.

### 2.5 위기관리의 운영 상태기계와 행동 선택

[제안] NORMAL → ALERT → CRISIS → RECOVERY → NORMAL. 다음은 상태 전이 계약이며 MMOG가 지정한 알고리즘은 아니다.

| 상태 | 진입/종료 조건 | 가능 행동 |
|---|---|---|
| NORMAL | 계획된 자원·재고·약속으로 실행 가능 | 정상 보충과 투어 |
| ALERT | 용량 음수 또는 예측 부족/복구여유 음수 | 위험 알림, 일반 투어 재조정, 대체 견적 요청 |
| CRISIS | 승인된 비상조건 충족 또는 고객 영향 관측 | 가용 대체 공급, 비상운송, 승인된 긴급 배차 |
| RECOVERY | 중단 자원 재개 관측 | 밀린 물량 처리, 일반 일정과 동기화, 재발 경계 |
| NORMAL 복귀 | 안정 계획·공급·운송·인력과 파트너 승인 확인 | 비상조치 종료, 사후평가 기록 |

같은 자원이 ALERT↔CRISIS를 반복하면 원인별 incident_id로 묶고 연속 전이와 중복 비용을 막는다. 즉시 통보를 지향하되 시뮬레이션 통보 지연의 실측 SLA는 not found. 최초 관측 이후 첫 실행 가능한 틱에 통보 이벤트를 생성하는 것을 기본 제안으로 두고 지연은 민감도 시험한다. 위기상태 자체가 공장 정지를 뜻하지 않으며, 자원/공급자별 상태를 분리한다.

행동 후보 a에 대한 의사결정:

$$
a^*=\arg\min_{a\in\mathcal A(t)}
\left[\Delta C_{\rm regular}(a)+\Delta C_{\rm premium}(a)+
E_t\{\Delta C_{\rm idle}+\Delta C_{\rm tard}+\Delta C_{\rm hold}\}\right]
$$

기대는 t에 알려진 조건부 시나리오에서 계산한다. 제약은 수요·BOM·재고·적재·도크·운전자·자원·대체 공급 승인이다. 행동 없음(hold)도 후보에 포함한다. 확률이 없는 경우 동일한 제한된 시나리오에서 최대 손실과 비용을 별도로 비교한다. 이미 발생한 매몰비용은 행동 차분에 넣지 않으며, 모든 비용을 동일 화폐/게임 비용단위로 맞춘다. 근거 방향: MMOG/LE 2.5, 1.7; LG10 *Supply Chain Risk Management* 2014; Ford 위험모델. https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; https://www.odette.org/resources/supply-chain-risk-management ; https://doi.org/10.1287/inte.2015.0804

## 3. KPI와 장부: 무엇을 85% 줄였다는 것인가

### 3.1 Premium freight를 실제로 계측할 수 있는 정의

[규범] MMOG/LE V6 1.3.2.6은 일반 비용과 예외적인 비효율 비용을 식별·측정하도록 한다. 그러나 85% 주장과 동일한 통화·집계기간·정상운임 공제 여부에 대한 공개 통일 원장 정의는 not found. AIAG/Odette LK03(2020, v2.01)은 고객-공급사 간 납품 시간/수량, ASN, 공급망 이탈을 다루고 내부 재고·비용 및 운송사 지표는 범위 밖이다. https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

[제안] premium freight는 긴급 배송 때문에 통상 계획보다 추가된 운송 서비스 및 그 비용으로 계측한다. 일반 자가 트럭의 연료비나 이미 계획된 정규 배송 전체를 premium이라고 하지 않는다. 동일 품목·수량·경로·시간대의 정상 운임 기준이 필요하다. 다음 두 지표를 함께 기록한다.

$$
PF_{\rm gross}=\sum_{m\in\mathcal E}c_m^{\rm actual},\qquad
PF_{\rm incr}=\sum_{m\in\mathcal E}\max(0,c_m^{\rm actual}-c_m^{\rm standard})
$$

m은 shipment_id로 식별한 긴급운송 건(부품 수량을 여러 주문에 배분하더라도 한 건 한 번), E는 사전 분류된 긴급건 집합, c_actual 및 c_standard는 해당 화물 운송 총액과 동등 정상운송 기준액(비용단위/건). 대체한 정규운송은 실제 실행 여부를 별도 표시한다. 회계에서 취소비·추가 동원비·특송 할증이 있으면 원장 구성 항목을 따로 기록한다. PF_incr가 단순 추정값이면 기준 가격의 출처와 유효일을 저장한다. 통상운송비를 이미 총액으로 계산한 경우 긴급운송 총액을 또 더하지 않는다. 실제 원장에 포함되는지 여부와 관계없이 두 KPI를 표에 같이 제시한다.

$$
r_{PF,n}=\frac{|\mathcal E|}{|\mathcal M|},\qquad
r_{PF,q}=\frac{\sum_{m\in\mathcal E}q_m}{\sum_{m\in\mathcal M}q_m},\qquad
r_{PF,c}=\frac{PF_{\rm incr}}{C_{\rm all\,freight}}
$$

M은 같은 범위·기간의 전체 출하 집합; q_m은 물리적으로 비교 가능한 단위(예: 표준 적재단위, 품목별 개수). r_PF,n은 건수 비율, r_PF,q는 수량 비율, r_PF,c는 실제 총운송비 대비 추가비율. 분모 0이면 NA. 인바운드/아웃바운드를 구별한다. 소유 트럭 재배정만 가능하고 추가 요율·비상 자원이 구현되지 않았다면 PF는 관측 불가(not found 또는 NA), 긴급 플래그 건수 및 기회비용만 보고하고 비용 0이라고 결론내리지 않는다. 방법의 근거: Avci & Selim (2018) https://doi.org/10.1016/j.omega.2017.08.016 ; MMOG 비용계측 조항 https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf

### 3.2 재고는 평균 수량, 가치 및 보유비를 분리

[제안] T는 관측기간의 틱수, Δ=30 s/tick, I_{p,i}(t)는 틱 경계의 가용 재고(개), v_i는 고정 평가단가(비용단위/개), h_i는 보유비율(비용단위/개/틱). 시작/종료 시점의 재고 대신 시간가중 평균을 주 KPI로 사용한다.

$$
\bar I_{p,i}=\frac1T\sum_{t=0}^{T-1}I_{p,i}(t),\quad
\bar V=\frac1T\sum_{t=0}^{T-1}\sum_{p,i}v_i I_{p,i}(t),\quad
C_{\rm hold}=\sum_{t,p,i}h_i I_{p,i}(t)
$$

I의 시점은 틱마다 동일(예: 모든 이벤트 처리 후 다음 틱 직전), 가변 간격이면 Δt로 가중한다. h가 연간 비율 r_i에서 온다면 고정 365일 기준의 예시는 h_i=v_i r_i Δ/(365×86400). 실제 비용 계약이 다르면 계약을 우선한다. 수송 중 물량, 원재료·WIP·완제품 및 부품 단종 폐기 금액을 별도 계정으로 유지한다. 총 네트워크 재고를 함께 집계하여 공급사로 비용을 떠넘긴 감소를 막는다. 재고를 서로 다른 품목의 개수로 단순 합산해 비교하지 않는다. 근거 방향: Avci & Selim (2018), https://doi.org/10.1016/j.omega.2017.08.016 ; 재고 시뮬레이션 공개 구현 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

감소율의 통일 정의:

$$
R_X=100\frac{X_0-X_1}{X_0}\ \%,\quad X_0>0.
$$

X_0, X_1은 동일 경계·기간·단위의 기준과 개선 값. 기준이 0인 경우 감소율은 NA, 절대 차이만 보고한다. 이 공식은 이후 사례 숫자에 대한 직접 계산이며 MMOG의 보장치가 아니다.

### 3.3 TAKT 정시율과 지각비 절단 문제

[제안: 사용자 제공 장부에서 도출] 현재 T=24,780틱인 Leipzig 판(약 8.6일, 30초/틱)을 기준으로 작지 j의 수량 q_j, 납기 d_j, 완결 틱 c_j, 지각 단가 w_j(비용단위/개/틱)를 사용한다. d_j≤T인 기존 코호트를 양 정책에서 고정한다. 시작 이전 작지가 있으면 공통 초기 상태에서 별도 태그를 둔다.

$$
C_{\rm late,old}(T)=\sum_{j:c_j\le T}w_jq_j(c_j-d_j)_+
$$

미완결 작지에서 c_j=∞로 정의하면 기존 비용은 0이다. 이는 주어진 원장의 정의이며 외부 사례의 문제가 아니다. 개선 정책이 더 많은 지각 주문을 완결하면 오히려 비용이 증가하는 인센티브 역전이 가능하다. 비교용 보정은 다음과 같다.

$$
C_{\rm late,accrued}(T)=\sum_j w_jq_j(\min(c_j,T)-d_j)_+
$$

여기서 코호트는 해당 창에 관측/릴리스된 작지로 고정하며 납기 전 시작 시점의 기존 누적 지각액은 차감한다. 완결 작지는 동일하게 계산, 미완결은 종료 시점까지 이미 쌓인 지각비를 반영한다. 부분 완료의 경우 현재 계약이 작지 전체 수량을 닫힐 때까지 사용하는지, 잔여수량으로 계산하는지 구분한다. 제안 보정은 기존 계약의 작지 전체 수량 기준을 유지한 하한이며, 종료 이후의 지각이나 미래 배송비를 완전히 반영하지 않는다. 별도의 공통 후속 drain 기간과 고정 말기 재고/미결량 조건으로 민감도를 점검한다. 정지비는 공장 p가 수요와 빈 라인을 갖고도 재료 부족으로 시작하지 못한 틱을 z_{p,t}=1로 표시하여 기존 정의대로 계산한다.

$$
C_{\rm stop}=\sum_{t=0}^{T-1}\sum_p \ell_p z_{p,t},
\quad
{\rm OTIF}_{work}=100\frac{\sum_{j\in\mathcal J_T}1[c_j\le d_j]}{|\mathcal J_T|}.
$$

ℓ_p는 비용단위/공장/틱, J_T는 판 내부 납기 작지 집합; 열린 작지는 실패이며 분모가 0이면 NA. 이 지표는 사용자 내부 정의의 작업 지시 정시율이지 LK03의 수량·시간 납품 정확도와 동일하지 않다. 외부 비교를 위해 shipment 납기·실입고 수량·고객 허용오차를 별도 계측한다. LK03 §2, Appendix A는 과소/과다/일정 충족의 비교 및 계약에 따른 허용범위를 다룬다. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

최종 장부 제안:

$$
C_{\rm total}^{*}=C_{\rm stop}+C_{\rm late,accrued}+C_{\rm truck/regular}+C_{\rm hold}+C_{\rm premium,not\,yet\,booked}+C_{\rm other}
$$

운송비 항목 간 중복을 검증한다. 이미 C_truck에 포함된 인건비·연료·감가상각은 추가 비용으로 중복 인식하지 않는다. 비상 대응 고정 비용/계약비가 있으면 C_other에서 명시한다. 구 장부와 보정 장부를 같이 내되 판정 계약은 데이터 공개 전에 정한다. 내부 전제: 사용자 설명 및 프로젝트 brief(00-PROJECT-BRIEF.md, 2026-11-28, 잠정). 위 수식은 수학적 장부 보정 제안이지 외부 MMOG 규정이 아니다.

## 4. (c) 보고 수치와 근거 강도

### 4.1 숫자의 출처를 역추적

[관찰] AIAG 공식 페이지의 홍보 수치와 2009년 발표자료, QAD 사례를 분리한다. 숫자가 유사해도 같은 사례나 작성자의 반복 인용일 수 있어 독립 표본으로 합산하지 않는다.

| 보고자/자료 | 보고 수치 | 조건·해석 | 출처 |
|---|---|---|---|
| AIAG MMOG/LE 공식 소개, 날짜 미표기 | 재고 최대 60%, 긴급운송비 85%, 폐기/진부화 재료 80% 감소 | 표본·전후 기간·분산·대조군 not found | https://www.aiag.org/expertise-areas/supply-chain-management/materials-management/%28mmog-le%29-global-materials-management-operations-guideline |
| AIAG Work Group, Terry Onica(QAD·공동저자) 발언 | 재고 15–60%, 긴급운송비 85%, 진부화 재료 80% | 도입업체 사례에 대한 진술; 독립 집계자료 아님 | https://www.aiag.org/collaboration-hub/spotlights---successes/s-s-full-story/lists/success-detail/global-mmog-le-work-group |
| AIAG, 2009.07 발표자료, Gates London Operations, 슬라이드 44–45(0부터 센 PDF p.44) | 2002년 긴급운송비 $180,000 → 발표자료에서 “last year” $25,000 미만; 2001년 이후 재고가치 약 50% 감소, 매출 20% 증가 | 인/아웃바운드 합산. 여러 해에 걸친 변화. 2009 발표의 last year는 통상 2008을 뜻하나 최종 회계연도 명시는 not found. | https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0 |
| AIAG, 2009.07, Wixom 소재 차체/구조부품 업체 | 재고 26% 감소, 재고/매출 3.8%→2.8%, 구축기간 4개월 | Ford Q1 유지 관련 복합 개선, 원장 not found | https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0 |
| AIAG, 2009.07, Fuzhou 알루미늄 주물 업체 | 재고 50%, Ford 납품점수 91→100 | QAD Enterprise Applications 동반 | https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0 |
| QAD, 미국 자동차 유리 제조사 고객 사례, 날짜 미표기 | 원자재 재고 60%, 애프터마켓 재고 금액 정확도 99.98% | ERP/EDI/수요·공급자 일정 개선과 평가 컨설팅이 동시에 수행됨. 표본 1개, 기간·대조군 not found | https://www.qad.com/case-studies/automotive-glass-manufacturer |

Gates 사례의 공개 수치로 직접 산출하면

$$
R_{\rm Gates,PF}>100(1-25000/180000)=86.11\%.
$$

이는 공개 금액의 엄격한 하한에 해당한다(“미만”으로 보고). 85% 홍보값과 비슷한 규모라는 뜻이지 그 홍보 수치가 정확히 이 사례로부터 나온 것이라는 증명은 아니다. 85% 집계의 원 표본·산식·출판 이력 연결: not found. 출처: AIAG 2009 자료, 같은 URL https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0

다른 발표에서 QAD는 재고 15–60%를 고객 경험으로 보고했고, 데이터시트는 재고 보유비 감소와 재고 자체 감소를 구분하지 않으면 혼동하기 쉬운 표기를 사용한다. 작성자·사업상 이해관계와 자료의 중첩을 고려한다. Terry Onica (2019), QAD 블로그, https://www.qad.com/blog/2019/05/whats-new-with-mmogle-version-5 ; QAD 데이터시트 https://www.qad.com/data-sheets/mmogle . 재고 금액, 재고량, 재고 보유비는 상호 대체할 수 없고, 폐기 절감도 본 판의 일반 재고비와 별개이다.

### 4.2 OEM/학술 근거: 성과 개선 가능성은 있으나 인과추정은 약함

| 연구·자료 | 설계 및 결과 | 증거 판정 | 출처 |
|---|---|---|---|
| AIAG 2009, Renault Revoz/Ford/Chrysler/Volvo 관찰 발표 | Revoz 신규 Twingo 프로젝트에서 MMOG 적용 신규 공급사 서비스율 91%, 기존 공급사 80%(2007.07). Volvo 남미 검증 A 96.7%, C 85.8%의 날짜·수량 준수율. | 실제 관찰 결과지만 업체 구성·선정·기간 차이로 인과효과 아님; PF/재고가 아닌 납품 지표 | https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0 |
| Graeml, Peinado, Kurrle, Schaicoski (2011), *Brazilian Business Review* 8(3), 1–19 | 28개 공급업체 설문, OEM 인바운드 실무자 2명 인터뷰 및 내부 납품 성과 문서 | 자기보고 외 객관적 납품 자료까지 확보하여 단순 홍보보다 강함. 무작위 대조 없음 | https://doi.org/10.15728/bbr.2011.8.3.1 ; https://ideas.repec.org/a/bbz/fcpbbr/v8y2011i3p01-19.html |
| Graeml, Peinado, Schaicoski, Kurrle (2008), XXXII EnANPAD, 저자 공개 학회판 | Fig. 1: 2006.04–09 미도입 76.2%, A 90.9%; 2007.03–08 미도입 85.5%, A 91.4%, C 87.3% | 시계열 연관성; 미도입도 개선. 2011 논문과 유사 연구 흐름이므로 독립 재현으로 계산하지 않음 | https://pessoal.dainf.ct.utfpr.edu.br/graeml/ParticipacaoEventos/ENANPAD/Enanpad2008/avaliacaoLogistica/Enanpad2008_DesempenhoLogistico.pdf |
| Peinado & Graeml (2012), *REAd. Revista Eletrônica de Administração* 18(3), 607–630 | 도입·교육 경험자의 32개 Likert 문항 설문. 대체로 약한 동의~동의 수준의 긍정적 인식; 저자 스스로 자발 응답 표본의 추론 제약 지적 | 인식 조사. 객관적 비용 원장 및 대표성 부족; 보편적 큰 절감률에 대한 근거 아님 | https://doi.org/10.1590/S1413-23112012000300002 ; https://www.scielo.br/j/read/a/7V68cJk5yy4pL7ZHRgR4nKz/?lang=pt |
| Butler, Williams, Yan (2015), *Journal of Transportation Management* 25(2), 57–68 | 시스템 비교와 OEM·Tier 1/2 인터뷰, 전반적 유용성 평가 | 질적 지지. 비용 절감의 대조실험·원장 공개 not found | https://digitalcommons.wayne.edu/jotm/vol25/iss2/6/ ; https://doi.org/10.22237/jotm/1420070700 |
| Avci & Selim (2018), *Omega* 80, 153–165 | 다목적 재고 보충과 긴급운송 최적화, 유럽 자동차 공급망 사례 | 메커니즘과 최적화 모델에 대한 근거; MMOG/LE 정책 효과는 직접 검증하지 않음 | https://doi.org/10.1016/j.omega.2017.08.016 |

독립 연구에서 납품 성과 개선은 정성·상관·일부 객관 기록의 방향이 합치한다. 그러나 85%와 60%가 어떠한 반사실적 대조군을 기준으로 하는지 불분명하다. 설문 응답 편향, 도입 성공사례 선별, ERP/EDI/인력·수요 변화 동시 발생, 기저 성과가 낮아 개선 여지가 컸던 사업장, 회계 범위 변화, 중장기 기간 효과를 배제하지 못한다. 이상의 편향은 이 자료 구조에 대한 본 조사자의 방법론적 평가이지 편향 크기의 실측 결과가 아니다.

[미확인] 아래는 공개 조사에서 not found:
- 85% 또는 60%의 산출 모수, 평균/중앙값 여부, 표준오차·신뢰구간, 미도입 대조군과 탈락 사례.
- V6의 3.2 또는 2.5만 바꾸었을 때의 고립된 절감률.
- Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg의 동일 정의별 전후 PF 원장, 비상운임표, 안전재고 설정값, 조항별 감사 이력.
- 여러 OEM·Tier별 공통 효과량의 독립 메타분석 또는 무작위/준실험에서 검증된 경제 효과.
- 이 85%를 8.6일 판의 배차 비용 절감 목표로 환산하는 보정계수.

### 4.3 전이 가능 조건과 수치 사용법

[제안] 보고된 15–60%와 85%를 분포의 최소·최대, 확률 또는 모델 prior로 쓰지 않는다. 이 범위는 선정된 사례의 기술적 보고값이다. 비교 시 필요한 조건은 (1) 동일 물류 경계(수송 중·상류 포함 여부), (2) 정상 대비 긴급 비용 정의와 가격 시점, (3) 동일 서비스 수준 및 제품/수요 믹스, (4) 이전 성과와 기술 성숙도, (5) 전체 공급자 연결과 데이터 적시성, (6) 대체 공급자/차량/도크의 실제 가능성과 비용, (7) 충분한 관측기간이다. 이 조건을 만족해도 외부 수치 재현은 보장되지 않는다.

예를 들어 재고를 줄이면서 위기 대응 시간을 늘리면 라인 정지가 악화될 수 있다. 반대로 긴급운송 감소가 단순히 주문을 늦게 닫거나 아예 보내지 않아서 생겼다면 개선이 아니다. 본 판의 내부 장부와 BOM 결합 제약으로부터 도출한 가설이다. 관련 방법론 근거: https://doi.org/10.1016/j.omega.2017.08.016 ; https://doi.org/10.1287/inte.2015.0804

## 5. (d) 공개 데이터·표준·구현

| 자원/저자/연도 | 공개 내용 | 접근 조건 | 용도·제한 |
|---|---|---|---|
| AIAG/Odette V6 소개·V5/V6 대조표 (2023) | 평가 구조, 변경 조항·가중치 | 공개 열람, 저작권 유지. 정식 평가 MMOG.np는 사이트 수 기반 구매 라이선스 | 조항 매핑; 카탈로그 원문을 프로젝트에 복제하지 않음. https://www.odette.org/mmognp/mmog_introduction_v6.pdf ; https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; https://www.odette.org/mmog ; https://www.odette.org/mmognp/mmog_faqs_ordering.pdf |
| Odette LG11 (2014) / LG10 (2014) / LG09 (2013) | 생산능력 평가·리스크·협력 예측 | 자원 카탈로그 무료 다운로드는 로그인/등록 안내; LG11 PDF 직접 공개 확인. 재배포 권한 별도 확인 | 생산용량 계산의 독립 참조; 전 항목 원장 벤치마크 아님. https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; https://www.odette.org/resources/supply-chain-risk-management ; https://www.odette.org/resources/collaborative-forecasting ; https://www.odette.org/resources/process |
| AIAG/Odette LK03 v2.01 (2020) | 납품 정확도, 이탈 및 공급자 점수표 정의 | 공개 PDF; 저작권 보호 및 무단 복제 금지 표시 | TAKT OTIF와 외부 납품 지표 분리. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |
| Andre Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data V1, DOI 10.17632/pr3sdy5vp3.1 | 자동차 공급망: OEM 1, Tier 1 4, Tier 2 2, 네트워크 12노드·11간선, 28,049개 제품 구조, BOM·초기/최대재고·용량·14일 수요 | CC BY 4.0, xlsb 다운로드 안내; 이번에는 데이터 설명까지만 확인, 파일 실측 미실행 | 실제 TAKT 판과 별개의 외부 용량/BOM 시험 사례. 긴급운송 비용/위기 이벤트 원장 존재는 not found. https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| Simchi-Levi et al. (2015), Ford 연구 저자본 | 위험모델, 사례·TTR 관련 개념 | MIT 등록 메타데이터에 CC BY-NC-SA 4.0 표시(저자본); 상업적 코드 라이선스 아님 | 회복 정책 구조. Ford 전체 데이터 공개: not found. https://dspace.mit.edu/entities/publication/d44ef29a-78b6-4ec5-a537-d6e4c4f3f55a |
| Lawrence V. Snyder, Stockpyl (2023 인용 정보) | Python 재고·다단계 공급망, BOM, 수요, 공급중단, 비용 | MIT; 문서·코드 공개 | 축약 네트워크의 재고 및 비용 교차검증. 실제 차량/도크/법규는 자체 추가. https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/ ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| Google OR-Tools | 경로·제약 최적화 도구 | Apache-2.0 | 소형 결정창의 최적화 대조군, 운영모델 자체는 TAKT에서 구성. https://github.com/google/or-tools ; https://github.com/google/or-tools/blob/stable/LICENSE |

[미확인] MMOG/LE V6 전체 감사 질문·스코어링 및 위기관리·긴급운송 원장까지 구현한 공인 오픈소스 패키지: not found. 공개 PF 감소 원자료의 shipment별 정상·긴급 비용, 원인, 타임스탬프 및 재고 전후자료: not found. Mendeley 네트워크 데이터는 MMOG 도입효과 관측자료가 아니다. 저장소 코드와 라이선스는 실제 도입 시 특정 커밋에 고정하고 해당 배포판의 조건을 다시 확인한다.

## 6. (e) TAKT에 대한 재현 실험

### 6.1 실험 가설, 기준팔과 비교팔

[제안] 기준판은 현재 켜진 배차 규칙(투어 번들/보충 순위) 및 실제 적용 설정을 동결한다. 프로젝트의 내부 brief가 언급하는 29대 차량은 한 실험의 값이므로 모든 판에 29대를 강제하지 않는다. 한 시드·판·시나리오 안에서 모든 팔은 동일 초기 재고, 생산/운송 자원, 수요, 교대, 운전 법규, 외생 중단 테이프와 비용율을 갖는다. 다음 2×2 설계로 메커니즘을 분리한다.

| 팔 | 용량/부족 예측 | 위기 대응 | 목적 |
|---|---|---|---|
| A00 기준 | 현행 그대로 | 현행 그대로 | 현행 정책 성과 |
| A10 | 유효 용량/예상 부족과 알림, 정규 재배차 | 현행 | 용량 조기 탐지의 효과 |
| A01 | 현행 | 동일 관측에 기반한 BCP, TTR/TTS, 정상화 조건 | 위기 대응 효과 |
| A11 | A10 | A01 | 통합 효과와 상호작용 |

A10/A01은 기준팔의 다른 경로를 변경하지 않는다. 경보만 발생하고 배차는 바뀌지 않는 instrument-only 팔도 회귀 검증용으로 별도 실행한다. 동일 예산 아래 예약 가능한 비상 차량과 대체 공급을 모든 팔에 물리적으로 제공한다. 기준 정책의 행동 집합에 현재 비상운송이 없다면 비교는 알고리즘 효과가 아닌 기능 도입+자원 선택 효과로 명시한다. 대체 자원의 확보 비용/가용시간을 포함하고, 비상 차량을 무료로 제공하지 않는다. 가격 not found이면 실제 효과가 아니라 사전 등록된 합성 비용 시나리오 시험으로만 해석한다.

별도 실험 A11-B: 정책 동결 후 안전재고 후보(현재 수준 대비 0, -10%, -20%, +10% 등의 사전 등록 탐색 예시) 변경. 이 숫자는 실험 입력이며 업계 통계가 아니다. 초기 재고 감소만으로 성과가 왜곡되지 않게 초기 상태와 기말 재고, 공통 준비 구간, 정상 수요 처리 후 회복 상태를 비교한다. 기본 2×2 실험의 동일 초기 상태 원칙을 이 재고 개입 실험과 구분한다.

출처 방향: MMOG 공식 조항 https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; LG11 https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; 재고/PF 다목적 모델 https://doi.org/10.1016/j.omega.2017.08.016 ; 위기 대체 행동 https://doi.org/10.1287/inte.2015.0804

### 6.2 시나리오, held-out, 관측 경계

[제안] Leipzig/Regensburg를 개발·교정 판으로 선택한다. Mikawa를 완전 홀드아웃으로 고정하여 판 레이아웃·수요·수송 계약·예측 오차의 변경에 대한 일반화 시험으로 쓴다. Škoda, Asan, Spartanburg는 추가 외부형 판으로 각자 보고한다. 이 선택은 본 보고서에서 명시적으로 정한 실험 설계이며 실제 지역의 우열이나 운영 방식을 검증했다는 뜻이 아니다. 홀드아웃 판의 상세 파라미터 또는 난수 결과를 보고 알고리즘을 조정하지 않는다. 실제 구현을 확인하지 않았으므로 판의 정확한 코드 ID는 Leipzig 외 not found; 레지스트리에서 확정한다.

| 시나리오 | 합성 주입(실험 설계값) | 예상 검증 |
|---|---|---|
| S0 정상 | 기존 수요/가용시간 | 경보의 오탐, 정상 운영에서 비용 악화 여부 |
| S1 수요 압력 | 특정 알려진 예측 버킷에 10%, 25% 상승; 실제 변경은 별도 테이프 | 수요-용량 갭 조기 통보, 선제 보충 |
| S2 도크 저하 | 하나의 도크 또는 처리능력 50% 감소, 4h(480틱) | 수송 수 증가가 도크 병목으로 전가되는지 |
| S3 도로·공급 중단 | 공급 간선 또는 공급노드 2h(240틱), 8h(960틱), 24h(2,880틱) 중단 | TTS/TTR 경보와 합법 대체 |
| S4 정보 단절 | 입고/ETA/예측 갱신 30분(60틱), 2h(240틱) 지연 | 관측 정보만으로 판단; 오라클 방지 |
| S5 홀드아웃 복합 | Mikawa에서 25% 수요 압력+8h 공급중단+30분 갱신 지연, 개발 중 결과 비공개 | 결합 리스크·전이 실패 검증 |

위의 비율과 기간은 실제 발생빈도 또는 보편적 MMOG 임계값이 아니다. 초기 후보를 개발 전에 고정한 합성 스트레스다. 원래 트럭 한계·도로 네트워크에서 실제 실행 가능한 자원만 선택한다. 예를 들어 도크가 단일 개체뿐이면 처리 시간 두 배 등 등가 모델을 사전 선택하고 변경 기록을 남긴다. 특정 공장/품목 선정은 사건 전 정보의 부하 순위 또는 별도 시드에 의한 명시적 추첨으로 정하고 팔에 공통 적용한다. 사건 발생 시각은 기간 중 충분한 회복창이 존재하도록 미리 추출(예: T/4~T/2)하고, 마지막 구간 발생의 민감도를 따로 보고한다. 실제 고객 위험 분포는 not found.

### 6.3 실험 설정의 사전 등록과 실행 프로토콜

[제안] 최소 필드:

    experiment_id: Q131-capacity-crisis
    horizon_ticks: 24780  # Leipzig 기준
    tick_seconds: 30
    development_board: EU-LEIPZIG
    held_out_board: Mikawa  # 코드 ID 확인 후 기록
    policies: [A00, A10, A01, A11]
    scenario_set: [S0, S1, S2, S3, S4, S5]
    pilot_seed_ids: 1001..1015
    confirmatory_seed_ids: 2001..2030
    heldout_seed_ids: 3001..3030
    baseline_commit: RECORD_BEFORE_EXECUTION
    data_manifest_hash: RECORD_BEFORE_EXECUTION
    cost_contract_hash: RECORD_BEFORE_EXECUTION
    decision_policy_hash: RECORD_BEFORE_EXECUTION

시드 수 15/30은 권고 설계값이지 통계적으로 보장된 표본 수가 아니다. 개발/검정/홀드아웃 집합을 분리한다. 15쌍 파일럿에서 차분 표준편차 s_D를 추정하고, 비용 차분의 검출하고 싶은 최소 효과 δ 및 유의수준 α, 검정력 1−β를 사전 확정한다. 정상 근사에 의한 표본수의 출발점은

$$
n\approx \left[\frac{(z_{1-\alpha/2}+z_{1-\beta})s_D}{\delta}\right]^2.
$$

z는 표준정규 분위수, s_D·δ는 동일 단위의 비용 차 또는 정규화된 차. 파일럿과 확인 시험을 섞지 않으며 n이 30보다 크면 확인 전 샘플 계획을 수정·동결한다. 유의한 결과가 나올 때까지 반복하는 선택을 금지한다. 개발판에서는 6h, 24h, 48h 예측창 및 재계산 주기 30/60분 등의 후보를 평가하되 홀드아웃 전 하나의 정책을 고정한다. 이 시간창은 가정이지 MMOG 고정 요구가 아니다. 실행 중 이벤트 발생 시 재계산 및 긴급 통보가 가능하도록 한다.

[방법] 공통 난수(CRN)의 비교 이점은 차분의 분산을 줄이는 데 있으며 독립 시드 쌍이 필요하다. Samuel M. T. Ehrlichman & Shane G. Henderson (2008), *Winter Simulation Conference*, “Comparing Two Systems: Beyond Common Random Numbers,” https://informs-sim.org/wsc08papers/027.pdf .

[제안] 동일 정수 시드를 단일 PRNG에 입력하는 것만으로 정책별 RNG 호출 순서가 달라질 수 있다. 수요·고장·교통·정비 등 외생 변수는 (scenario, seed, component, event_id)별 고정 테이프로 공유한다. 내생 혼잡과 배차 결과는 공유하지 않는다. 정책의 자체 난수는 별도 스트림. 시드쌍의 외생 테이프 해시가 다르면 실패로 기록한다. 각 팔의 run_id와 시작/종료 상태 해시, 버전, 결정시간, 중단 원인을 기록한다. 원래 엔진의 합법 운행 규칙을 유지하고 모든 정책의 지연 계산비용도 비교한다.

    for board, scenario, seed in preregistered_pairs:
        tape = make_exogenous_tape(board, scenario, seed)
        initial_state = frozen_initial_state(board, seed)
        for policy in frozen_policies:
            engine.restore(initial_state)
            policy.reset()
            for t in ticks:
                engine.apply_visible_events(tape, t)
                info = snapshot_as_of(t)
                decision = policy.choose(info)
                assert feasible_and_legal(decision, info)
                engine.execute(decision)
                logger.record(t, info, decision, engine.ledger)
            export_metrics_with_terminal_accrual()

위 의사코드는 TAKT 소스 API를 확인해 작성한 것이 아니라 구현 계약을 표현한 것이다. 실제 엔진의 이벤트 순서, 배치 처리와 리스토어 API에 맞추어 조정한다.

### 6.4 관측 파일과 평가 계약

[제안] 다음 최소 이벤트 스키마를 사용한다.

| 파일/레코드 | 필수 컬럼 |
|---|---|
| demand_revision | board, seed, order_id, item_id, qty, due_tick, observed_at, revision |
| capacity_snapshot | resource_id, bucket, available_seconds, load_seconds, capacity_gap, source_revision |
| inventory | tick, node_id, item_id, on_hand, in_transit, allocated, unit_value |
| decision | tick, state, info_hash, candidate_ids, chosen_action, expected_cost_delta, feasibility, reason |
| crisis | incident_id, occurrence, detection, notify_customer, notify_supplier, activation, recover, ack, close, TTS_est, TTR_est |
| shipment | shipment_id, order_refs, quantity, origin, dest, depart, arrival, regular_cost, actual_cost, premium_flag, reason |
| work_order | order_id, release_tick, due_tick, complete_tick nullable, qty, unit_late_rate, final_status |
| run_summary | C_idle, C_late_old, C_late_accrued, C_hold, C_transport, PF_gross, PF_incr, total, OTIF, open_qty, violations, compute_time |

각 행의 단위·시간 경계와 비용 중복 검사 규칙은 스키마 버전으로 동결한다. 임의로 공장마다 서로 다른 요율을 바꾸지 않는다. 실제 PF 계약 가격이 없으면 regular_cost/actual_cost는 합성 값 또는 NA로 구분해 기록한다. 평가기가 본 실제 회복시각은 의사결정 파일에는 숨긴다.

정량 판정은 페어별로 한다. 비용 C_{s,0}와 C_{s,1}이 양수이고 동일 지표라면

$$
d_s=\frac{C_{s,1}-C_{s,0}}{C_{s,0}},\quad
\overline d=\frac1n\sum_s d_s,\quad
s_d^2=\frac1{n-1}\sum_s(d_s-\bar d)^2
$$

$$
CI_{95\%}=\bar d\pm t_{0.975,n-1}\frac{s_d}{\sqrt n}.
$$

시드쌍은 독립, 한 쌍의 두 팔은 공통 난수로 묶인다. t 구간은 차분 분포의 근사에 의존하므로 심한 치우침·0분모에는 절대차와 시드쌍 단위 bootstrap 등 강건 분석을 보조한다. 여러 판을 하나로 섞지 않고 판/스트레스별 추정량 및 전체 집계 규칙을 사전 지정한다. 정시율 차이는 %가 아니라 percentage points, ΔOTIF_s=OTIF_1−OTIF_0로 보고한다. 하나의 쌍에서 모든 작지의 독립성을 가정하지 않는다. 근거: Ehrlichman & Henderson, 2008, WSC, https://informs-sim.org/wsc08papers/027.pdf .

상호작용은 같은 시드의 절대 비용에 대해

$$
I_s=C_{11,s}-C_{10,s}-C_{01,s}+C_{00,s}.
$$

I_s<0이면 해당 비용에서 두 기능의 결합이 단순 합보다 유리한 방향. 결과의 불확실성까지 제시한다. 확인 실험의 1차 비교 A11 vs A00를 미리 정하고 나머지를 진단/탐색 또는 다중비교 조정 대상으로 둔다.

### 6.5 채택·기각·보류

[제안] 프로젝트 기존 판정 계약의 수치가 제공되지 않았으므로 아래는 새로운 제안값이며 MMOG 공식 수치가 아니다. 이미 승인된 상대비용 상한·OTIF 여유가 있다면 확인 시험 시작 전 그 값을 우선 적용한다.

| 판정 조건 | 권고 계약 |
|---|---|
| 1차 경제 성과 | A11 vs A00 보정 총비용 상대차의 95% CI 상한 < 0 (개선 주장). 비용 비열등만 주장할 경우 사전 합의 상한 ε_C를 사용하고 개선과 혼동하지 않는다. |
| 서비스 보호 | ΔOTIF의 95% CI 하한 ≥ -ε_O. 임시 제안 ε_O=0 pp(보수적); 사용자 승인 전 규정으로 확정하지 않음. |
| 물리/법규 | 새 운전규정 위반, 음수 물리재고, 불가능 경로, 새로 영구 차단된 작지 없음. 중복 계상이나 정보 누출 0건. |
| 미완결/말기 | 미결량·미완결 납기 작지, 기말 재고 및 drain 비용이 사전 정한 허용 범위를 벗어나지 않음. |
| PF와 재고 주장 | 각 지표의 CI 및 절대차, 정상·긴급 비용 정의 함께 보고. 두 지표 동시 감소를 주장하려면 둘 모두 사전 정한 감소 조건 충족. PF 미구현/분모 0이면 그 효과 판정 불가. |
| 홀드아웃 | Mikawa의 동결 정책에서도 사전 계약 충족. 추가 판별 결과는 별도 표시. |

기각 사례: (i) 홀드아웃에서 비용 차의 CI 하한도 0보다 높아 비용 악화가 확인됨, (ii) OTIF의 CI 상한이 허용 하한보다 낮아 서비스 손상 확인, (iii) 감소한 PF가 미발송으로 치환되거나 재고 감소가 생산 정지 증가/공급자 재고 증가로 상쇄, (iv) 경보·위기 진입이 이미 발생한 정지를 뒤늦게 표시할 뿐 대체 행동의 여유를 제공하지 못함, (v) 불법/불가능한 대응 또는 미래 정보 사용. (i)/(ii)는 해당 효과 가설의 기각, (iii)–(v)는 성과 주장 또는 실행 가능성의 실패이다. CI가 0을 가로지르면 단순히 성공 또는 실패라고 단정하지 않고 불충분/보류로 둔다. 사전 고정한 테스트 범위에서만 판단한다. 불확실한 결과를 보고 홀드아웃에서 재튜닝하지 않는다.

### 6.6 작은 수치 단위시험: 재현 가능한 실패 탐지

[제안] 아래 수치는 합성 테스트용이다.

1. **공유 용량:** 자원 A 가용 3,600초, 품목 P 60개×40초, Q 40개×40초. W=4,000초, G=−400초, U=1.111... . 각 품목 단독으로는 가용량 이내라도 공동계획은 불가능해야 한다.
2. **BOM 결합:** 배치에 X 2개, Y 1개 필요. 현재 X=4, Y=0. X 10개를 추가해도 Y가 오기 전 배치 시작 가능 수는 0이다. Y 1개 입고 후에는 다른 자원 조건이 충족될 때 1배치 가능.
3. **TTS/TTR:** 합성 TTS=120틱, 예상 TTR=240틱이면 M=−120틱. 긴급 대체 경로가 60틱에 1배치분 물량을 공급할 수 있는지 확인한다. 미래 실제 회복 틱은 정책 입력에서 제거하고 알림 지연을 검사한다.
4. **PF 원장:** 정상 기준 100, 긴급 실제 운임 160 비용단위이면 PF_gross=160, PF_incr=60. 긴급 실제 운송비를 이미 C_transport=160으로 기록했다면 60을 다시 더하지 않는다. 동일 배송의 두 작지 배분에도 비용 한 번만 기록.
5. **말기 지각:** T=100, 납기 80, q=10, w=2. 정책 A가 90에 닫으면 구/신 지각비 모두 200. 정책 B가 T까지 미완결이면 구 0, 보정 400. 두 팔 모두 해당 작지 정시율은 0%. 보정은 이미 경과한 지각을 나타내며 T 이후 비용은 여전히 미확정이다.
6. **정상화:** 운송망 복구 메시지가 왔지만 공급자가 아직 재개를 확인하지 않았으면 RECOVERY에서 NORMAL로 복귀하지 않는다. 승인 이후 남은 작지를 확인하고 교훈 레코드를 생성한다.
7. **미래누출:** 현재 t=100에서 observed_at=120인 일정 변경은 정책 후보 생성과 점수에 영향을 미치지 않아야 한다. 결과가 바뀌면 시험 실패.

이 테스트는 실제 공급사 데이터를 재현한 것이 아니다. 기초 산술·물리·시간 경계 오류를 검출하는 계약 테스트다. 대응 기능은 공식 MMOG 3.2·2.5, LG11 및 LK03 원문과 설계상 연결한다. https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf

## 7. 구현 순서 및 한계

[제안] 1단계: 원장 정합성 계측(정상/PF, 재고 시간평균, 종료 미결 지각). 2단계: 계획 스냅샷 및 LG11식 생산능력, 차량/도크 부하·BOM 전개. 3단계: 경보/통보, 비상계획과 재개 상태기계. 4단계: 기준-개선 짝 비교와 소규모 독립 재고 모델의 대조. 5단계: 홀드아웃 일반화 결과를 본 후 사용자 판정 계약에 따라 승격. 문서 요구를 만족하는 기능과 비용 최적화 효과를 따로 승격한다. 이 보고서에서는 실제 시뮬레이션 실행, 소스 코드 감사, 원장 단가 확인 또는 라이선스 구매를 하지 않았다. 따라서 본 연구는 구현 후보·검증 설계이지 성과 달성 보고가 아니다.

중요한 제약: 8.6일은 단종·장기계약·PPAP·연례 감사의 효과를 평가하기에는 짧다. 예측 버전·파트너 메시지·실제 premium 요율이 없는 경우 합성 조건이라는 표시가 필요하다. 정책이 재고를 미래 시점으로 미루는 착시를 막기 위해 종료량과 이후 회복비를 확인한다. 현장별 긴급운임·발생률·재고 비용 등의 값은 not found. 공식 V6 전문 라이선스와 실제 고객별 세부 요구를 얻기 전에는 감사 적합 판정을 내리지 않는다.

## 8. 추천 사항 → 근거 URL (최종 대응표)

| TAKT 추천 | 직접 지원하는 출처 |
|---|---|
| 3.2.2.1–2 기반 수요 대비 자원 점검 및 위험 통보를 설계 계약에 추가 | AIAG/Odette V6 대조표 https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf |
| 생산능력은 LG11식 H×3600/τ×η×λ, 공유 부하와 정상/추가 운영을 별도 측정 | Odette LG11 https://www.odette.org/uploads/resources/document/LG11_Production_Capacity_Assessment-Tool.pdf ; Ford CSR https://www.iatfglobaloversight.org/wp/wp-content/uploads/2025/02/Ford-IATF-CSR_January-2025-FINAL.pdf |
| BCP, 관측 기반 경보, 파트너 통보, 회복 확인과 사후 교훈 | MMOG V6 2.5/1.7 https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; IATF SI3 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; Simchi-Levi et al. 2015 https://doi.org/10.1287/inte.2015.0804 |
| 긴급운송 총액/추가액·건수와 시간가중 재고, 정시율을 별도 계측 | MMOG 1.3.2.6 https://www.odette.org/mmognp/mmog_compare_v5_v6.pdf ; LK03 https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf ; Avci & Selim 2018 https://doi.org/10.1016/j.omega.2017.08.016 |
| 85%·60%는 사례의 비교용 참고값으로만 유지 | AIAG 2009 https://www.aiag.org/docs/default-source/supply-chain/mmog-benefits-14.pdf?sfvrsn=0 ; QAD 사례 https://www.qad.com/case-studies/automotive-glass-manufacturer ; Graeml et al. 2011 https://doi.org/10.15728/bbr.2011.8.3.1 ; Peinado & Graeml 2012 https://doi.org/10.1590/S1413-23112012000300002 |
| 다단계 BOM 데이터와 독립 재고/경로 솔버를 대조용으로 사용 | Moetz et al. 2020 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; Stockpyl https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; OR-Tools https://github.com/google/or-tools |
| 공통 난수 짝 비교, 보정 장부와 고정 홀드아웃에서 실패 조건까지 사전 등록 | Ehrlichman & Henderson 2008 https://informs-sim.org/wsc08papers/027.pdf ; IATF SI3 비상계획 시험 https://www.iatfglobaloversight.org/wp/wp-content/uploads/2022/05/IATF-16949-SIs-May-2022.pdf ; 장부 보정은 사용자 제공 정의에서 도출 |
