---
id: X009-webgpt-critic
question_id: X009
domain: dispatch-loading
source: webgpt-critic
title: 응급 대응용 마지막 차량 보호
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #9 — 모든 차를 즉시 쓰는 정책보다 일부 가용성을 미래 긴급 보충에 남기는 편이 나은 조건이 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X009 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X009 반증 연구 보고서 — 마지막 트럭의 의도적 유휴는 언제 실패하는가

- 조사일: 2026-11-28.
- 대상: TAKT 지역 제조 물류, EU-LEIPZIG 29대 우선. 연구 질문은 임박한 고결과 원자재 부족에 대비해 마지막 호출 가능 조합을 예약하는 정책의 정당성이다.
- 비교 기준: 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md (master, 읽은 blob eee54574b3baa0a63ec6901118c3f5233b68b73d). 그 보고서는 EMS의 cutoff, 대비도, 조건부 예약, A/P/R 실험 설계를 이미 설명했다. 이 글은 그 개념을 다시 소개하는 대신 성공 주장을 깨는 증거, 잘못된 전이, 검증 실패 조건을 분석한다.
- 방법: 일반 웹 검색으로 시드 3개를 재확인하고, 별도로 응급도 분류 검증, 실제 응급 지연과 결과의 관계, 혼잡 조건의 상대 성능, 도착률 모형 오류, 하역 시간, 공개 기록의 분모, 적재 제약 원문 및 공식 데이터 설명을 검색했다. Deep Research 미사용. 직접 접근이 거부된 페이지는 검색에서 제공된 출판사/저자 원문 발췌와 초록으로 한정하고 표시한다.
- 표기: **[확립]** 정의·수학적 명제 또는 해당 데이터에서 관측된 사실. **[조건부]** 특정 연구의 모형·시나리오 결과. **[관행]** 특정 시스템 운영 방식. **[제안/반례]** 본 글이 유도한 시험 설계 또는 가상 숫자. **[미검증]** 인과·외적 타당성이 확보되지 않은 주장. **not found**는 이번 조사에서 해당 근거를 확인하지 못했다는 뜻이다.
- 판정: **실험 레버로만 유지, 기본값 OFF.** EMS 문헌은 비작업보존 행동의 가능성은 보여주지만 29대 제조망에서 마지막 차량을 보류해야 한다는 보편 법칙은 주지 않는다. 직접 비교한 29대 실제 결과: not found.

## 1. 반증의 핵심 — 예약이라는 행동을 좋은 결과와 혼동하지 않는다

다음 네 개의 명제가 모두 성립해야 한다. (i) 보류하지 않았으면 실제로 중요한 미래 요청에 적합한 조합이 없어진다. (ii) 그 요청이 나타날 확률을 현재 관측만으로 유의미하게 추정할 수 있다. (iii) 보류한 조합을 써서 피해 이전에 필요한 양을 사용 가능하게 공급할 수 있다. (iv) 현재 및 후속 일반 투어의 희생이 회피한 피해보다 작으며, 상류와 조립 각각의 보호 계약도 충족된다. 하나라도 실패하면 예약할 논거가 무너진다. [제안] 이는 문헌의 성능 보장을 인용한 것이 아니라 인과적 필요조건을 분해한 것이다. 참고: Yoon & Albert (2018), Health Care Management Science 21, 517–533, https://doi.org/10.1007/s10729-017-9409-3 ; DuBois & Albert (2022), Journal of the Operational Research Society 73, 2536–2550, https://doi.org/10.1080/01605682.2021.1999181 .

### 1.1 증거의 위계

| 주장 | 증거 | 판정 | URL |
|---|---|---|---|
| EMS에서 저우선 환자가 기다려도 서버를 비워 두는 정책이 가능하다 | Iannoni, Chiyoshi & Morabito (2015), Transportation Research Part E 75, 49–66; cutoff hypercube. DuBois & Albert (2022), JORS; 악화/이탈/두 종류 구급차를 포함한 MDP | 조건부 긍정. 실제 공장 비용 절감은 입증하지 않음 | https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1080/01605682.2021.1999181 |
| 응급 대응시간을 개선하면 실제 피해도 개선된다 | 응급 시간과 사망의 관계에서 무효/이질적 결과가 존재 | 일반 명제 기각. 피해 종류별 검증 필요 | https://pubmed.ncbi.nlm.nih.gov/37788140/ ; https://pubmed.ncbi.nlm.nih.gov/40996067/ |
| 복잡한 배차 규칙이 단순 규칙을 항상 이긴다 | 같은 공개 저자판에서 차량 수·평가지표에 따라 순위 역전, §4 | 일반 명제 기각 | https://arxiv.org/html/2409.09158 |
| 긴급도 등급을 신뢰해도 된다 | 스웨덴 비교 연구에서 분류 오차 및 새 프로토콜의 민감도 악화, §2 | 조건부, 오분류 시험 필수 | https://doi.org/10.1186/s13049-017-0464-z ; https://doi.org/10.1186/s13049-021-00987-y |
| 실시간 배치 모형의 응답시간 성능이 실제 현장 성과로 재현된다 | Becker 등(2023), BMJ Open의 범위 문헌고찰에서 환자 결과 증거 공백 | 미검증. 직접 독립 재현 실패를 찾았다는 뜻은 아님 | https://doi.org/10.1136/bmjopen-2023-073394 |
| Leipzig 29대에서 예약이 우선순위만 적용한 정책보다 우월하다 | 동일 수요/법규/장부의 실제 세 팔 원시 결과 | not found | 기존 연구의 미측정표: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X009/webgpt.md |

## 2. 긴급도 분류가 틀리면 예약은 정교한 낭비가 된다

### 2.1 새 분류 체계의 실패: 응급도 오류의 실증

Klara Torlén, Lisa Kurland, Maaret Castrén, Knut Olanders, Katarina Bohm (2017), Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine 25:122, *A comparison of two emergency medical dispatch protocols with respect to accuracy*. 스웨덴의 실제 호출에 기초한 표준화된 모의 호출을 53명의 전화 접수자가 교차 설계로 평가했다. 1,293건 분석 포함, 우선순위 미기록 15건 제외 후 우선순위 비교 n=1,278. 전문가 합의가 참조 기준이며 실제 환자 생존을 기준으로 한 연구는 아니다. 새 프로토콜이 최상위 긴급도 탐지에서 오히려 저조했다. 원문 초록·Methods·Results·Table 1–4: https://link.springer.com/article/10.1186/s13049-017-0464-z .

| 측정값 | 기존 Medical Index | 새 RETTS-A | 해석 |
|---|---:|---:|---|
| 전체 분류 일치, 원문 초록 | 349건(54.0%) | 309건(48.0%) | 원문 Results는 기존군을 55.0%로 기재; 제외 후 분모와 초록 표현 차이 주의 |
| 최상위 긴급도 민감도 | 82.6% [76.6,87.3] | 54.0% [44.3,63.4] | 실제 최상위 사건의 탐지율 |
| 과대 분류 | 37.9% [34.2,41.7] | 28.6% [25.2,32.2] | 전체 분류 비교의 오차 |
| 과소 분류 | 6.3% [4.7,8.5] | 23.4% [20.3,26.9] | 새 규칙이 놓치는 피해 |
| 새 규칙의 상위 두 등급을 병합한 대안 | — | 민감도 78.9%; 전체 정확도 66% | 등급 정의를 바꾸면 숫자도 달라짐 |

위 표의 단위는 %, 대괄호는 95% CI이며 과대/과소 분류는 참조 등급보다 높거나 낮게 배정된 비율이다. 새 프로토콜에 대한 숙련도 차이 및 등급 수 차이가 있으므로 새 방법의 영구적 열등성을 증명한 것은 아니다. 오히려 공장 분류기를 개선했다고 주장할 때 서로 다른 클래스 정의와 훈련 시간을 통제해야 한다는 반례다. 출처: https://doi.org/10.1186/s13049-017-0464-z .

현장 관측의 교차 확인: Torlén Wennlund, Kurland, Olanders, Castrén & Bohm (2022), 같은 저널 30:1. 등록자료 25,025건 중 우선순위 대응 정보가 있는 23,503건으로 비교. 전화 접수자 단독의 우선순위 일치 50.7%, 간호사 지원군 41.5%; 최상위 민감도 각각 54.6%, 29.6%; 과소 분류 각각 22.9%, 32.0%. 지원군은 무작위 할당이 아니므로 더 어려운 사건에 지원을 요청했을 가능성 등 선택 편향이 남는다. 의료 지원 자체가 해롭다는 해석은 금지한다. 현장 도착 인력의 첫 평가가 참조 표준이지 독립된 절대적 진실은 아니다. 출처: https://pubmed.ncbi.nlm.nih.gov/35012595/ ; https://link.springer.com/article/10.1186/s13049-021-00987-y .

Bohm & Kurland (2018), *The accuracy of medical dispatch – a systematic review*, Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine 26:94. 18개 일차 연구에서 분류 정확성 근거의 전체 수준은 매우 낮음~낮음으로 평가되었고 연구 간 이질성 때문에 메타분석을 하지 못했다. 해당 분야의 분류가 완벽하다는 가정을 지지하지 않는다. 출처: https://pubmed.ncbi.nlm.nih.gov/30413213/ ; https://doi.org/10.1186/s13049-018-0528-8 .

### 2.2 TAKT에서 '실제 피해'와 '현재 예측 등급'을 분리해야 하는 이유

[제안] 사건 j는 공장 p, 배치 b, 필수 품목 집합 K_b, 수량, 외생 수요 ID로 정의한다. 공개 시각 a_j, 관측 정보 집합 F_t(시각 t까지 공개된 데이터), 실제 참조 피해 시작 h_j^ref, 피해 예측 하한/상한 [h_j^-,h_j^+], 해당 배치를 실제로 시작할 수 있게 하는 입고 예상시각 u_j(r)를 기록한다. 단위는 틱, 1틱=30초. h_j^ref는 공통 참조 정책/고정 체크포인트에서 해당 부족을 제거하지 않았을 때의 피해 시작이며 평가자가 사후 계산한다. 정책에는 제공하지 않는다. 정책별 실제 피해 시작 h_j^π도 따로 기록한다. 출처(프로젝트 배치·틱·장부): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

다음은 기존 E0/E1/E2/E3/U의 반증용 감사 규칙이다.

| 등급 | 시점 t의 판정 | 오판을 잡는 시험 |
|---|---|---|
| E0 | 실제 자재 부족으로 요구 배치가 정지 중 | 단순 라인 바쁨, 설비 정지, 수요 없음과 분리 |
| E1 | 피해 하한과 가장 이른 사용가능 입고의 차가 작고, 피해 크기도 고위험 기준 이상 | 상류의 간접 피해, BOM 동시성, 확정되지 않은 ETA, 과소 분류 검사 |
| E2 | 양의 여유가 있으나 보류 시 소진될 위험 | 보류 누적에 따른 승격; 고정 등급 금지 |
| E3 | 보류 종료 이후에도 안전하다는 관측 근거 존재 | 실제로는 E1인 위음성, 저위험→고위험 내생 생성 |
| U | 자료 부족 또는 대응 자체 불가 | U를 E3 또는 성공으로 강제 변환 금지; 불가 원인 남김 |

식(정의 및 제안):

$$
s_j^-(t)=h_j^-(t)-\min_{r\in\mathcal R_j^{\mathrm{feas}}(t)}u_j(r).
$$

s^- [틱]는 보수적 여유. u는 절대 틱. 빈 후보 집합은 별도 infeasible 상태로 다루고 음의 무한대 값을 단순 분류 점수에 합치지 않는다. h^-가 보정되지 않았으면 '안전한 저위험'이라고 증명할 수 없다. 실제 고위험 여부 Y_j=1은 사전 고정 참조 피해/중대성 기준, 예측 등급 Z_j=1은 관측만으로 내린 분류다. TP, FP, FN, TN은 고정 참조 사건 집합에서 계산한다.

$$
\mathrm{Sensitivity}=\frac{TP}{TP+FN},\quad
\mathrm{PPV}=\frac{TP}{TP+FP},\quad
\mathrm{FPR}=\frac{FP}{FP+TN}.
$$

분모 0은 NA. 1−PPV는 경보 중 오경보 비율, FPR은 실제 비긴급 중 오경보 비율로 서로 다르다. 논문의 다등급 과대·과소 분류와 이진 FPR을 같다고 놓지 않는다. 비용가중 오류의 별도 진단은 FN 사건의 실제 회피 가능 피해와 FP로 인한 보류 기회손실의 합으로 정의한다. 동시에 동일 사건을 여러 틱에 반복 경보하여 표본을 늘리지 말고 사건/예약 에피소드 단위로 집계한다. 근거(분류 실패): https://doi.org/10.1186/s13049-017-0464-z ; https://doi.org/10.1186/s13049-021-00987-y . 제조 분류기의 실제 민감도, PPV, 고위험 경계의 현장 적합값: not found.

## 3. 대응시간 개선과 최종 결과 개선은 다르다 — EMS 실증의 음성 결과

이 절은 마지막 차량 보류를 실제 시행하여 실패했다는 논문 목록이 아니다. 시간 기반 대리지표의 일반적 인과 해석을 깨는 연구다. 이를 제조 원자재에 이전할 때는 그 한계를 반대로 이용한다.

| 연구(저자·연도·학술지) | 연구 결과 및 분모 | 무엇을 반증하는가 / 한계 | URL |
|---|---|---|---|
| Alexander A. M. Mills 등 (2024, 온라인 2023), European Journal of Emergency Medicine 31(1), 59–67 | Copenhagen, 2014–2018, 182,895명에 266,265회 구급차 배차. 다변량 보정 후 응답시간과 30일 사망 연관 OR 1.00 [0.99,1.00]. 병원 밖 심정지의 하위군은 예외로 보고 | 모든 호출의 응답시간 1단위 개선을 동일한 피해 회피로 바꿀 수 없다. 관측 연구, 잔여 교란과 하위군 차이 존재 | https://pubmed.ncbi.nlm.nih.gov/37788140/ ; https://doi.org/10.1097/MEJ.0000000000001094 |
| Andreas Asheim, Lars E. Næss 등 (2025), Epidemiology 36(6), 830–840 | Central Norway 약 24만 응급 사건. 후보 구급차 혼잡 가능성의 사분위 간 차이가 2.9분 [2.8,3.0] 응답 지연과 연관됐으나 이에 대응하는 7일 사망위험 차이는 뚜렷하지 않았음. 병원 이용/비용 관련 영향은 별개 | 전체 사망에서 큰 영향의 증거를 찾지 못함. 특정 시간 민감 환자의 손실은 배제하지 못하며 관측적 도구변수 접근의 잔여 교란 가능 | https://pubmed.ncbi.nlm.nih.gov/40996067/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12459146/ ; https://doi.org/10.1097/EDE.0000000000001894 |
| Lars Eide Næss 등 (2024), PLOS ONE 19:e0296308 | 2013–2022, 구급차 대응을 받은 급성 사건 216,787건. 후보차 혼잡 추정확률 전체 26.7%; 10%p 혼잡 증가당 지연 0.60분 [0.58,0.62], 농촌 0.81분 [0.78,0.84], 도시 0.30분 [0.28,0.32] | 가용성의 효과가 장소에 따라 달라진다. 혼잡확률이 낮은 농촌도 대체차 부재의 지연은 클 수 있음. 예약 개입 효과는 아님 | https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0296308 |
| Julia Becker, Lisa Kurland, Erik Höglund, Karin Hugelius (2023), BMJ Open 13:e073394 | 21개 연구의 범위 고찰. 응답시간 중심이며 환자 결과를 보고한 연구가 없다고 정리; 전향적 실제 평가가 드묾 | 위치 최적화 결과를 임상 성과 및 연쇄 효과 입증으로 과장하면 안 됨. 재배치 리뷰이고 마지막 차량 보류의 체계적 리뷰는 아님 | https://bmjopen.bmj.com/content/13/12/e073394 ; https://doi.org/10.1136/bmjopen-2023-073394 |

OR는 odds ratio(오즈비), 사망 odds의 비이며 위험 차이(percentage points)와 다르다. 위 연구의 CI를 그대로 제조 비용의 신뢰구간으로 사용하는 것은 금지한다. 시간 민감 환자나 공장의 효과가 없다는 결론도 금지한다. [제안] 제조에서는 응답시각(발차/도착/사용가능 입고), 실제 배치 착수, 정지 피해, 작지 완료를 구분하고 각각 검증한다. 실제 생산 중단이 일부 경우에만 운송에 민감하다는 가설은 다음 식으로 시험한다.

$$
J_{\rm stop}^{\pi}=\sum_{p}\sum_{t=0}^{T-1} c_p(t) B_p^\pi(t),\qquad
B_p^\pi(t)=1\{\text{현행 장부 규칙의 재료 부족 정지}\}.
$$

c_p [장부 비용 단위/틱], T=24,780틱, B 무차원. 실제 비용 원장의 정지 정의를 그대로 사용한다. 배송시각이 1틱 앞당겨져도 다른 BOM 품목, 도크, 설비 또는 수요 제약이 해소되지 않으면 B가 동일할 수 있다. 정책의 대비도 점수가 높아도 J_stop이 감소하지 않는 반례가 된다. 출처(내부 장부와 BOM): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 4. 개선 정책도 반대로 작동하는 정량 사례 — 시드 재검토 및 새 문헌

### 4.1 시드 3개는 같은 종류의 개입이 아니다

| 시드 원문(검증한 서지) | 실제 개입 | 비판적 해석 |
|---|---|---|
| Jagtenberg, Bhulai & van der Mei (2017, 온라인 2016), Health Care Management Science 20(4), 517–531. https://pubmed.ncbi.nlm.nih.gov/27206518/ ; https://doi.org/10.1007/s10729-016-9368-0 ; https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf | 현재 요청에 보낼 차량을 달리 선택 | 일반 조사에 기록된 Utrecht 사례의 지각 도착 상대 18% 감소와 평균 390→535초 악화는 단일 목표 최적화의 부작용. 마지막 차 대기와는 다른 행동. 이번 PubMed 직접 열기는 CAPTCHA; 논문 서지/초록은 검색으로 확인. 세부 수치는 기존 조사에서 읽은 저자 PDF 결과의 인용이며 이번에 해당 PDF 표의 독립 재검산은 하지 않음 |
| Carvalho, Captivo & Marques (2020), European Journal of Operational Research 283(3), 1064–1080. https://www.sciencedirect.com/science/article/pii/S0377221719309683 ; https://doi.org/10.1016/j.ejor.2019.11.056 | 배차와 재배치 통합, 리스본 운영자료. 출판사에서 평균 초과시간 2.3분/구급차 감소 보고 | 배차만 변경한 결과가 아니며 평균 총 응답시간이나 피해 비용 감소와 같지 않다. 동시 사건이 늘면 MIP 대신 빠른 휴리스틱을 권고한다. 상세 분모/CI/혼잡 하위군 표 not found. 직접 열기 403, 출판사 검색 노출 초록·서론으로 확인 |
| Guigues, Kleywegt & Nascimento (2026), Computers & Operations Research 191, 107459. https://www.sciencedirect.com/science/article/pii/S0305054826000778 ; https://doi.org/10.1016/j.cor.2026.107459 ; https://arxiv.org/html/2409.09158 | 배차/기지 재할당, 미래 확률 시나리오의 rollout | 아래 저자판 표의 반례가 존재. 논문은 기지로 이동 중인 구급차가 호출 가능하다고 명시(§1); 현행 TAKT 빈 복귀의 재배차 가능 여부와 다르다. 최종 출판본 전체 표 not found, 공개 저자판 수치만 사용 |

### 4.2 2026 시드의 저자판에서 찾은 순위 역전

Guigues 등, 위 논문의 공개 저자판 §8.1 Tables 3, 5. CA/BM/GHP1/NM 등 표의 정책 기호를 그대로 보존한다. 아래는 호출 응답시간의 평균, 0.9 분위수, 최댓값(모두 초)이다. CA는 저자 비교 기준이며 예약/비예약 팔이 아니다. 최댓값은 해당 모의표본에서의 관측 최대이고 모집단의 상한이 아니다.

| 차량 수 | 실행 방식 | 정책 | 평균 | Q0.9 | 최대 | 비판적 관찰 |
|---:|---|---|---:|---:|---:|---|
| 10 | 기본, Table 3 | CA | 2143 | 4289 | 8581 | 기준 |
| 10 | 기본 | BM | 1761 | 3369 | 5918 | 이 설정에서는 CA보다 좋음 |
| 30 | 기본 | CA | 343 | 698 | 2784 | 기준 |
| 30 | 기본 | BM | 333 | 620 | 2154 | 개선 폭 축소 |
| 30 | 기본 | Andersson & Värbrand 규칙 | 398 | 593 | 2183 | 90% 분위수는 개선하나 평균은 악화 |
| 30 | 기본 | Jagtenberg 규칙 | 593 | 838 | 3191 | 세 지표 모두 CA보다 악화 |
| 30 | rolling horizon, Table 5 | CA | 282 | 549 | 5145 | 같은 rolling 조건의 기준 |
| 30 | rolling horizon | BM | 299 | 567 | 7265 | 세 지표 악화 |
| 30 | rolling horizon | NM | 300 | 567 | 6612 | 세 지표 악화 |
| 30 | rolling horizon | GHP1 | 305 | 583 | 6016 | 세 지표 악화 |

출처(직접 연 저자 HTML 표 3·5): https://arxiv.org/html/2409.09158 . 주의: 저자판의 구급차 수 30을 트럭 29와 동일 혼잡 수준이라고 주장하지 않는다. 10과 30의 비교도 외부 수요와 같은 모델 조건의 민감도에 불과하다. 통계적 유의성, 동일 표의 최종 출판본 값: not found. 표 6·7의 인위적으로 구역별 수요가 이동하는 실험에서 저자는 CBR(closest base rule)과 BBR(best base rule)의 성능이 유사하다고 설명한다. 예컨대 Table 7, 20대 NM의 allocation cost Q0.9는 CBR 1719초, BBR 1953초로 BBR이 더 높다. 이는 순수 응답시간이 아니라 저자 정의 배정 비용의 0.9 분위수다. 비용에는 응급 유형·차량 적합성 등을 반영한 벌점이 있고 실제 제조 장부 화폐가 아니다. 출처: https://arxiv.org/html/2409.09158 .

[제안] 우리도 평균, 꼬리, 고위험 적시 응답률 각각에 대해 기준보다 악화된 칸을 숨기지 않고 모든 burst 강도와 지역에서 보고한다. 지리적 최적화와 보류를 같이 바꾸는 ablation은 예약 순효과의 증거로 인정하지 않는다.

### 4.3 다른 연구의 불편한 결과 — 혼잡 시간대의 개선 부재와 정보 한계

Verena Schmid (2012), European Journal of Operational Research 219(3), 611–621, *Solving the dynamic ambulance relocation and dispatching problem using approximate dynamic programming*. 실제 데이터 비교 Table 1에서 평균 응답시간 current 4.35분, random 5.04분, ADP 4.04분. 그러나 Fig.7 설명에서 peak hours에는 ADP와 현재 정책의 성능이 비슷하고 비혼잡 시간대 개선이 주로 관찰됐다. 전체 평균 성과로 피크 burst의 우월성을 주장하면 안 된다. 구체 peak별 추정량/CI not found. 출처(공개 원문 검색 발췌): https://pmc.ncbi.nlm.nih.gov/articles/PMC4268654/ ; https://doi.org/10.1016/j.ejor.2011.10.043 .

V. Bélanger, Y. Kergosien, A. Ruiz, P. Soriano (2016), Computers & Industrial Engineering 94, 216–229, *An empirical comparison of relocation strategies in real-time ambulance fleet management*. 네 전략을 공통 DES와 50개 난수 실현으로 비교하여 동적 전략의 서비스 개선과 상당한 재배치 비용을 함께 보고했다. 이 비용은 의도적 유휴의 가격 자체는 아니며, 시스템을 대비시키는 작업에 다른 비용이 있다는 반증이다. 비용의 정확한 수치/최적 이전횟수 not found. 출처: https://doi.org/10.1016/j.cie.2016.01.023 ; https://www.sciencedirect.com/science/article/pii/S036083521630016X .

C. J. Jagtenberg, P. L. van den Berg, R. D. van der Mei (2017), European Journal of Operational Research 258(2), 715–725, *Benchmarking online dispatch algorithms for Emergency Medical Services*. 미래 모든 사건을 아는 offline optimum을 실제 온라인 정책의 하한으로 사용한다. 논문의 지각 도착률 목적에 대해 online/offline 최악 경쟁비가 무한할 수 있음을 구성했다. 네덜란드 실험의 지각률은 closest idle 약 3.5%, DMEXCLP 약 2.6%, offline 약 1.5%라는 예시도 제시한다. 논문의 요약 성능비 약 2.7/1.9는 반올림된 이 세 값의 단순 나눗셈으로 복원하지 않는다. 이는 데이터의 집계 방식과 원문의 요약 비율을 분리하기 위해서다. 출처: https://www.sciencedirect.com/science/article/pii/S0377221716307007 ; https://doi.org/10.1016/j.ejor.2016.08.061 ; https://research.tudelft.nl/en/publications/benchmarking-online-dispatch-algorithms-for-emergency-medical-ser/ .

[확립/수학적 해석] 위 경쟁비 결과는 해당 EMS 모형과 지각률 목적의 최악조건 결과이지 모든 온라인 트럭 정책의 평균 성과에 관한 정리는 아니다. [제안] TAKT에서는 실제 미래 이벤트를 아는 O(oracle) 팔을 원한다면 '도달 불가능 정보 상한'으로 따로 두고 실제 배차 레버 또는 훈련 기준으로 채택하지 않는다. 예약이 무조건 정당하다는 온라인 경쟁보장: not found.

### 4.4 표준이 되는 정책인가?

Yoon & Albert의 cutoff에서 저우선 호출은 대기하거나 손실될 수 있고, 상대 중요도가 cutoff 결정에 들어간다. DuBois & Albert는 환자의 대기 중 악화, 이탈, 두 차량 유형이 있는 특수 혼잡 모형을 다룬다. 공장 납품을 손실·이탈로 삭제하거나 외부 백업 용량을 무료로 쓰는 순간 동일 29대 고정 수요 비교가 아니다. 위 연구들은 직접적인 예약 후보의 근거이지 이런 변경의 정당화가 아니다. 출처: https://pubmed.ncbi.nlm.nih.gov/28721549/ ; https://doi.org/10.1080/01605682.2021.1999181 .

[관행] 리스본 연구에 기술된 당시 운영은 가까운 가용차 배차와 원기지 복귀였다. 같은 연구가 복귀 정책을 같이 최적화한 사실은 현행 표준과 연구 제안을 구별해야 함을 보여준다. 출처: https://www.sciencedirect.com/science/article/pii/S0377221719309683 . 일반 조사에서 이미 확인한 현장 SOP도 별개로 남긴다. https://www.secamb.nhs.uk/wp-content/uploads/2024/09/Dispatch-Standard-Operating-Procedures.pdf . 제조망 마지막 차 무조건 비축을 요구하는 표준, 독립 현장 재현 실패 논문(같은 EMS cutoff를 그대로 복제), 운영 중 무작위 대조시험의 음성 결과: not found. 문헌 부재를 성공 증거 또는 실패 증거로 세지 않는다.

## 5. 미래 호출 확률의 착시: 도착 건수 예측과 유용한 예약 예측을 구분

Matteson, McLean, Woodard & Henderson (2011), Annals of Applied Statistics 5(2B), 1379–1406, *Forecasting emergency medical service call arrival rates*, Toronto 2007–2008 배차된 응급 호출을 이용해 정수형 시계열과 잠재요인 구조를 평가했다. 단순 소수 관측 평균의 변동성, 저빈도 시간대 Gaussian 근사의 부정확성, 시간 내 잔차 의존을 지적했다. 또한 Setzler, Saydam & Park (2009), Computers & Operations Research 36, 1843–1851의 ANN 비교에 대해 공간을 잘게 나눴을 때 3시간 이하 단위에서 단순 binning보다 MSFE가 개선되지 않은 결과를 설명한다. Setzler 논문의 출판사 초록과 Matteson의 공개 원문을 확인했으며 해당 MSFE 상세표 직접 재검산은 not found. 출처: https://arxiv.org/abs/1107.4919 ; https://doi.org/10.1214/10-AOAS442 ; https://doi.org/10.1016/j.cor.2008.05.010 .

[제안] 제조의 외부 주문·수요열과 내부 긴급 운송 요청열은 동일한 점 과정이 아니다. 동일 외생 수요에서도 배송 정책이 재고를 바꿔 결품 경보를 새로 만들거나 없앤다. 외생 demand ID를 고정하되 내생 경보 수를 강제로 고정하면 정책의 부작용을 지워 버린다. 신호의 공개 시각을 고정하고 외부 수요 생성과 내부 재고 기반 요청 생성의 코드를 분리한다. 내부 생산 및 평가 장부의 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 5.1 포아송 가정의 반례(자체 유도)

h틱 동안 적합한 응급 호출의 발생 건수를 N_h, 평균을 m이라 하자. 조건부 Poisson을 가정하면

$$
m=\sum_{\ell=1}^{h}\lambda_\ell\Delta t,\qquad
q_P=1-e^{-m}.
$$

λ [건/분], Δt=0.5분/틱, m [기대 건수], q 무차원. 이는 독립 증가량과 조건부 강도 모형이 타당할 때만 적용한다. 실제로 같은 공급망 고장/수요 급증 때문에 호출이 함께 나타날 수 있다.

자체 반례: 한 창에서 항상 한 건이 발생하는 과정 A와, 확률 0.9로 0건·0.1로 10건인 과정 B 모두 E[N_h]=1이다. 그러나 적어도 한 건 발생확률은 A=1, B=0.1, Poisson 평균 1의 q=1−exp(−1)≈0.632이다. 한 대의 예약차로 한 창에 단 한 건만 대응할 수 있다고 가정하면 B에서 10건이 올 때 9건은 예약차만으로 즉시 대응할 수 없다. 동일 평균 도착률이 동일 예약 가치라는 주장은 거짓이다. 이는 가상 수학 예제이며 실측 도착률이 아니다. 시간대/지역별 실제 TAKT 호출의 군집성·상관·분포: not found. 참고 예측 연구 https://doi.org/10.1214/10-AOAS442 .

### 5.2 사전 공개 신호를 어떻게 감사하는가

| 허용 후보 | 사용 가능 조건 | 반드시 포함할 음성 대조 |
|---|---|---|
| 공개 작지, 확정 생산계획, BOM | 공개 시각 ≤ t, 계획 버전 고정 | 이후 취소/변경과 미공개 작지 숨김 |
| 현재 재고, 출하 가능량, ASN/ETA | 수량 예약과 실제 사용가능 시각 구별 | 예정 도착 지연, 공급처 재고 없음 |
| 현재 트랙터·트레일러·운전자 위치/법규 | 알려진 상태 및 추정 복귀 분포 | 예기치 않은 도크 대기, 휴게 전환 |
| 과거 burst, 품목별 소진 속도 | 훈련 시드만으로 추정 | 시간순 holdout, 지역/품목별 오보, 무예측 단순 기준 |
| 미공개 실제 고장, 이벤트 큐, 미래 난수 | 사용 금지 | oracle 전용 분리, 입력 차단 테스트 |

확률 자체를 검증한다. y_i=1은 사전 정한 창 안에 실제 적합 고위험 사건이 발생했다는 사건 수준 라벨, q_i는 경보 시점 예측 확률이다.

$$
BS=\frac1n\sum_{i=1}^{n}(q_i-y_i)^2,\qquad
\mathrm{BSS}=1-\frac{BS_{\rm model}}{BS_{\rm simple}}.
$$

BS 무차원(0이 이상적), n은 사전 봉인된 평가 창 수, BSS>0이면 단순 기준 대비 제곱 확률 오차 감소. BS_simple=0이면 BSS NA. 단순 기준은 같은 시간대/구역의 훈련 빈도 또는 알려진 소진량 기반 규칙. 낮은 BS가 예약의 경제성을 보장하지 않으므로 q의 교정과 아래 §7의 유용확률을 별개로 본다. 겹치는 창과 동일 시드 사건은 독립 표본으로 계산하지 않는다. 이 시험식은 제안/정의이며 제조에서의 검증값 not found.

## 6. 물리 제약·하역 병목 — 공간상 가까운 차가 실제로 할 수 없는 일

### 6.1 하역 완료와 차량 해방 시각을 분리

Madeline Feldmeier, Karen Patricia Reyes, Crystal Chen 등 (2024), JAMA Network Open 7(12):e2451022, California 2021–2023년 상반기 자료의 34개 EMS 기관, 5,913,399회 offload를 분석. APOT-1은 병원별 offload 시간 90번째 분위수를 포함하는 보고 지표이다. APOT-1 가중평균 42.8분, 병원별 월별 APOT-1의 중앙값 28.9분; 16/34 기관의 가중평균이 30분 기준 초과. **42.8분을 모든 환자 개인 offload 소요시간의 산술평균으로 해석하면 안 된다.** 원문 Methods/Table 1 확인. 출처: https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2828075 ; https://doi.org/10.1001/jamanetworkopen.2024.51022 .

[제안] 트럭의 유사 병목은 적재 대기, 도크 대기, 하차, 검수, 차고 복귀, 휴게, 트레일러 교환. 구급차의 하역 분 수치를 복사할 이유는 없지만 위치와 서비스 완료를 혼동하지 말아야 하는 근거다. 출처(현행 내부 복귀 실험): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

다음 세 시각을 분리한다.

$$
t_j^{\rm usable}=t^{\rm dispatch}+t^{\rm toPickup}+t^{\rm queue/load}
+t^{\rm toDelivery}+t^{\rm queue/unload}+t^{\rm acceptance},
\quad t_v^{\rm callable}\ge t_v^{\rm release}.
$$

모든 소요시간 항 [틱], t^dispatch와 t^usable은 절대 틱. 마지막 부등식의 release는 기존 화물·작업·복귀·휴게·차량 결합을 포함한 실제 해방 시각, callable은 새 투어가 가능한 시각이다. 입고와 차량 해방은 다른 사건이며 하차 도중 부분 사용이 현행 엔진에 있다면 기존 의미를 유지한다.

### 6.2 지리 커버리지를 가용 조합 및 재료 커버리지로 오용하는 사례

지리적 지표 G_j=1{어떤 가용 트랙터가 시간창 내 목적지 도달 가능}. 실제 가능한 원자재 보호 M_j=1{적합 운전자+트랙터+트레일러+수량+각 stop의 선행/적재/법규/도크/사용가능 입고+모든 필요한 BOM이 피해 전에 충족}. M_j는 이 정의의 모든 조건을 충족한 경우에만 1이다. 공급처 방문을 포함한 M의 시간창과 G의 목적지 시간창을 일관되게 정의하면 M≤G라는 필요조건을 사용할 수 있다. G와 M을 다른 기한으로 정의했으면 부등식 자체도 보장되지 않는다.

$$
\mathrm{FalseCoverage}=\frac{\sum_{j}w_j\,1\{G_j=1,M_j=0\}}{\sum_j w_j\,1\{G_j=1\}},
$$

w_j는 사전 고정 사건 가중치(예: 1, 또는 피해액 단위), 분자와 분모 동일 단위, 비율 무차원. 분모 0이면 NA. 이는 지리상 커버된 사건 가운데 실물로는 보호 불가능한 비율이다. 요청별 가능 후보를 따로 계산해도 두 긴급 사건이 같은 트랙터/트레일러를 공유하면 동시 보호를 주장할 수 없다. 최대 동시 자원 매칭 또는 작은 스케줄 검증을 추가한다.

새 직접 적재 문헌: Corinna Krebs & Jan Fabian Ehmke (2020 기관 working paper; 2021 출판 EURO Journal on Transportation and Logistics 10, 100043), *Axle Weights in combined Vehicle Routing and Container Loading Problems*. 트레일러 유무와 적재 위치에 따른 정역학 축하중을 모형화하고 물품 배치 후마다 검사해야 적재 실행 가능성이 보장됨을 지적한다. 이는 EMS의 차량 개수/거리 모델로 해결할 수 없는 제약이다. 출처: https://journals.ub.ovgu.de/index.php/FEMM-WPS/article/view/1954 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; 추가 독립 VRP 연구 https://doi.org/10.1007/s13676-014-0064-2 .

### 6.3 정역학·방문 후 재검증의 반례(시험용 자체 유도)

단순 두 지점 지지 트레일러, 지지점 거리 L [m], 트레일러 자체 무게 W_0 [N]의 무게중심 x_0 [m], 각각의 화물 무게 W_i [N] 및 앞 지지점 기준 위치 x_i [m]라고 하자. 정적 수직 평형:

$$
R_{\rm rear}=\frac{W_0x_0+\sum_i W_ix_i}{L},\qquad
R_{\rm front}=W_0+\sum_i W_i-R_{\rm rear}.
$$

R [N]. 실제 세미트레일러에서는 앞쪽 반력이 연결부를 통해 트랙터에 전달되므로 트랙터의 자체 중량·축간 거리로 축 반력을 추가 계산하고 현행 허용한계를 검사한다. 이 단순식은 동적 제동, 측방 하중, 개별 축군 분배, 실제 차체 유연성을 대신하지 않는다. 출처(정역학 기반 트럭 모델) https://doi.org/10.1016/j.ejtl.2021.100043 .

가상 방문 케이스: L=6m, 트레일러 자체 W_0=20kN, x_0=3m. 총 적재 가능 화물 40kN, rear 반력 시험 한계 30kN. 방문 전 화물 A=20kN(x=1m), B=10kN(x=5m). 후방 반력 (60+20+50)/6=21.67kN. 첫 stop에서 A 하차: rear=(60+50)/6=18.33kN. 다음 stop에서 C=20kN을 x=5m에 추가하면 cargo 30kN으로 총중량 제한 40kN 이내이나 rear=(60+50+100)/6=35kN으로 한계 초과. C를 x=2m에 배치할 수 있다면 rear=25kN. 공간/접근성 등도 충족될 때에만 이 대안이 물리적으로 가능하다. kN=1,000N, 수치는 전부 fixture의 임의 가정이며 도로 실제 법적 중량 값이 아니다.

| 감사 객체 | 반드시 기록할 변화 | 예약 정책에 대한 반증 |
|---|---|---|
| tractor_id | 결합부 하중, 위치, 현재 투어/복귀, 운전자 연결 | 트랙터가 놀아도 호환 트레일러가 없으면 예약 가치 없음 |
| trailer_id | 적재 위치·축하중·하역 접근성·수거/배달 선행, 연결 상태 | 도중 하차 후 새 수거 가능/불가가 바뀜 |
| load_id | 수량, 출처, 예약량, 예정/실제 준비, 사용가능 입고 | 공급처 미생산이면 가까운 차량도 무효 |
| stop_id | 방문 순서, 시간창, 도크·서비스, 잔여 합법 운전 | stop마다 Feasible 재계산; 한 stop의 실패는 남은 계획 무효화 가능 |

[제안] 모델에 이미 있는 제약으로 세 팔 모두를 평가하고, 축하중이 현행 엔진에 없다면 위 계산은 독립 검산용 fixture로만 둔다. 새로운 물리 제약을 R에만 강제하거나 P에만 완화하지 않는다. EU 법규 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 기존 판 규칙: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 실제 TAKT 트랙터별 축 데이터/트레일러 호환 행렬: not found.

## 7. 대비도 손실 지표의 반증 가능 형태와 유한 해제 조건

### 7.1 발생 확률보다 '한 대를 남기는 것이 결과를 바꾸는 확률'이 중요하다

[제안/유도] 같은 현재 상태 s와 정보 F_t에서 D=즉시 저위험 feasible 투어 실행, R=마지막 적합 조합의 유한 보류로 둔다. h는 최대 보류 틱, ω는 관측에 조건부로 샘플링한 미래 시나리오. 동일 ω에 대해 미래 피해 비용(기존 장부의 정지+지각, 별도 비용항 중복 없음)과 기타 비용을 비교한다.

$$
L(s,a)=\mathbb E_{\omega\mid\mathcal F_t}\left[J_{\rm future}^{a}(s,\omega)\right],\quad
\Delta_{\rm prep}(s,D,R)=L(s,D)-L(s,R).
$$

L 및 Δ_prep [장부 비용 단위]. 계산창 끝에서 남는 의무를 누락하면 보류가 유리해질 수 있으므로 같은 미래 창, 같은 초기 상태 및 동일 후속 정책을 적용한다. 이 식의 J_future는 모든 미래 피해 포함일 수 있으므로 아래 조건부 비용을 추가해서 이중 계산하지 않는다. 대리지표를 쓰면 full ledger Δ와 별도 명칭을 사용한다.

E*를 '보류 창 동안 고위험 요청이 들어와서, D였으면 늦거나 불가했으나, R로 실제 보호할 수 있는 사건'으로 정의한다. 발생 자체의 확률 q와 유용한 예약 확률 p*=P(E*|F_t)는 다르며 p*≤q이다. 하나의 사건에서의 효익 B [비용]과 보류의 기타 손실 C_1, 사건이 없거나 보호가 불가능한 경우의 손실 C_0 [비용]을 각각 조건부 기대값으로 정의한다. 서로 배타적인 사건 분해에 의해

$$
\mathbb E[J_R-J_D]=p^*(C_1-B)+(1-p^*)C_0.
$$

B는 E*에서 회피된 피해, C_1/C_0은 그 외 장부 변화이며 여기서는 비음수라고 가정한다. B>C_1이고 C_0>0이면 보류의 기대 이득 조건은

$$
p^*>\frac{C_0}{B-C_1+C_0}.
$$

B≤C_1이면 C_0≥0 아래 보류는 비용을 개선하지 못한다. B=0 또는 p*=0이면 (양의 C_0를 가진) 보류는 손실이다. E*는 두 정책의 반사실을 요구하므로 실현 시점 이전에는 관측 불가; 조건부 모형으로 추정해야 한다. 사건이 겹치거나 여러 자원이 경쟁하면 단일 p*와 B는 충분하지 않아 전체 시나리오 차를 사용한다. 참고: cutoff의 비용 상충 https://doi.org/10.1007/s10729-017-9409-3 ; 미래 불확실성 rollout https://arxiv.org/html/2409.09158 .

### 7.2 보수적 규칙 — 예측 모형 불확실성까지 포함

p*∈[p_-,p_+], B∈[B_-,B_+], C_i∈[C_{i,-},C_{i,+}]를 훈련 및 holdout에서 보정한 불확실 범위라 가정한다. 결합 관계를 알지 못하는 사각형 불확실성 집합에서 보류의 충분조건:

$$
\max_{p\in\{p_-,p_+\}}\left[p(C_{1,+}-B_-)+(1-p)C_{0,+}\right]<-\epsilon.
$$

ε [장부 비용]는 사전 고정 보수 여유. 이 부등식은 선형 p의 끝점에서 최대가 된다는 자체 유도이며 비용구간이 참값을 포함하고 다른 가정이 맞는 경우의 충분조건이다. 분포가 틀리면 운영 보장이 아니다. 반대로 C_i의 하한과 B 상한으로 계산한 최선의 경우에도 Δ≥0이면 예약의 경제 논거는 소멸한다. 그 사이 영역은 미확실이므로 기본 P(우선순위만)로 돌린다. 이 구간과 ε의 실제 보정값 not found.

### 7.3 finite hold를 무한 hold로 만드는 버그

각 에피소드 e 시작 t_e와 최대 보류 h_max를 최초 지정한다. 새 낮은 등급 신호나 예측 버전이 나와도 시작 시각을 재설정하지 않는다. 현재 투어 i의 최종 안전 발차시각을 d_i^safe로 두고

$$
t_{\rm expiry}=\min(t_e+h_{\max},\min_{i\ {\rm held}}d_i^{safe},T).
$$

모든 값 [틱]. 예약 유지에는 실제 가용 적합 조합, 현재 실행 가능 저위험 투어, 양의 보수적 미래 이득, 저위험 누적 대기 안전선이 모두 필요하다. h_max=0이면 P와 정확히 동일해야 한다. 다음 중 하나라도 발생하면 즉시 해제/재경쟁: 고위험 실제 공개, 대체 조합 해방, 확률/피해 감소, 현행 저위험 승격, 안전기한 도달, 예약차 불가, 시뮬레이션 종료. 고위험이 공개되면 해당 후보를 먼저 평가하되 적합하지 않으면 억지 배차하지 않는다. 이미 대기하는 동일 작지의 보류 누적시간을 차량 교체와 관계없이 관리한다. 반복적으로 t_e를 갱신하여 E3가 굶는 starvation, 이미 있는 E1 대신 미래 E1만 보호하는 역우선순위, 가짜 휴게 충족을 단위 테스트한다. 참고: https://doi.org/10.1080/01605682.2021.1999181 ; https://doi.org/10.1057/palgrave.jors.2602174 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 수치 h_max는 실험에서 봉인할 변수이고 보편 표준값 not found.

### 7.4 포화 상황에서 반대 결론이 성립하는 충분조건

외생적으로 고위험 요청이 전혀 없고, 즉시 실행 가능한 작업을 늦추면 양의 추가 피해가 발생하며 그 지연의 상쇄 이득이 없는 표본경로에서, 보류는 즉시 실행보다 엄격히 나쁘다(위 식 p*=0, C_0>0). 또한 수요가 많더라도 적합 차량이 짧은 시간 내 이미 해방되어 D와 R의 모든 긴급 요청 처리시각이 동일하다면 B=0이므로 예약의 이득은 없다. 반대로 고위험 요청은 많아도 공급처가 미생산이거나 도크가 닫혀 두 정책 모두 피해를 피하지 못한다면 역시 B=0이다. 이 조건은 정의에 의한 반례이며 응급수요가 많다는 사실만으로 예약을 정당화할 수 없음을 보인다.

[제안] 회피 가능한 피해가 큰 경우도 무조건 승인하지 않는다. 다음 §9처럼 상류의 보호와 조립의 보호가 별개의 하드 조건이라면, 전체 비용이 좋아져도 어느 한쪽을 희생하는 정책은 채택 실패일 수 있다. 이 계약은 프로젝트 기존 경제성·법규·새 막힘 조건을 확장하는 제안이지 승인된 수치 계약은 아니다. 기존 계약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 8. 공개 자료를 반증에 쓰는 방법 — 호출열과 실제 차량 상태는 다른 데이터

일반 조사에 있는 JEMSS, Rio 코드, NYC EMS 자료는 재소개하지 않고, 추가 공개 자료 및 기존 자료의 재현 결손을 중심으로 정리한다.

| 공개 자료/모델 | 확인한 내용 | 잘못된 사용 / 독립 검증 시험 | URL |
|---|---|---|---|
| San Francisco Fire Department and Emergency Medical Services Dispatched Calls for Service, DataSF 공식 CAD | call_number, incident_number, unit_id, received/dispatch/response/on_scene/transport/hospital/available_dttm 등의 공개 메타데이터. 한 행은 호출 자체가 아니라 unit response, 동일 호출에 여러 행 가능 | call_number 등으로 호출 도착열과 차량 응답열 분리; 화재/복수 자원 혼합, 미배차 호출과 원 기지/휴게 등 결손 검사. 한 행당 한 호출로 도착률을 과대 추정하지 않음. 원시 다운로드/실행 not found | https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3 |
| Seattle Real Time Fire 911 Calls, Seattle 공식 | 호출 시각, 유형, 위치, incident_number 공개. 공개 도메인 표기, 메타데이터상 한 행은 호출 | 지역별 시간적 burst의 예제에는 유용. 모든 차량의 가용·복귀·임무완료 기록을 복원할 수 있다고 간주 금지. EMS 전용 분리·원시 파일 점검 not found | https://data.seattle.gov/Public-Safety/Seattle-Real-Time-Fire-911-Calls/kzjm-xkqj ; https://web.seattle.gov/sfd/realtime911/ |
| EMSTrack/EMS-Simulator 및 Demos | 공개 저장소 README에서 사용자 정의 배차 모의실험 패키지와 예제 안내, 문서 진행 중 명시 | 후보 외부 검산기. cutoff 지원·seed 동작·실제 EMS 자료와의 검증은 not found. 커밋/라이선스/실행까지 확인된 것으로 주장하지 않음 | https://github.com/EMSTrack/EMS-Simulator ; https://github.com/EMSTrack/EMS-Simulator-Demos |
| Næss 등(2024) 노르웨이 연구 | 실제 데이터에서 차량 혼잡 후보를 추정하였으나 원문 Data Availability는 위치·시간과 개인 정보 결합 위험 때문에 공개할 수 없음을 명시 | 논문의 숫자를 확인할 수 있어도 제3자가 같은 원시 호출열로 독립 재실행 가능한 것은 아님. 공개 원시 자료 not found | https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0296308 |
| JEMSS, Ridler, Mason & Raith (2022), EJOR 298(3), 1101–1113 | 기존 조사에서 확보한 외부 시뮬레이터 | known-answer 소형 cutoff, 동일 입력/다른 배차 테스트. 실제 도시 복제 또는 공식 정책 재현 보장 없음; 이번에 코드 실행 not found | https://doi.org/10.1016/j.ejor.2021.07.038 ; https://github.com/uoa-ems-research/JEMSS.jl |
| Guigues 등 Rio 공개 코드 | 저자 공개 데이터/모델, 기본과 rolling 비교 | 원문 결과표의 순위 역전을 같은 버전으로 독립 재실행; oracle 및 차량 해방 정의 비교. 실제 재실행 not found | https://github.com/vguigues/Heuristics_Dynamic_Ambulance_Management ; https://arxiv.org/html/2409.09158 |

[제안] SF에 대해 baseline nearest feasible idle, fixed priority without cutoff, finite cutoff=1의 세 정책을 같은 호출·서비스 추출/합성 스트림에서 먼저 검산한다. unit_id별 busy interval은 dispatch→available(양쪽 모두 있고 순서가 정상인 기록만)로 추정할 수 있지만 빈 기록은 가용으로 취급하지 않는다. received_dt와 on_scene의 차이는 호출 접수→현장 응답, available_dt와 hospital_dt의 차이는 병원 도착→다시 가용인 구간이다. 실제 환자 인계 시각이 없으면 후자를 순수 offload로 칭하지 않는다. 미배차/취소 사건, 정확한 전 차량 roster, 운전자 근무, 원시 call severity 확정, counterfactual travel matrix의 검증: not found. 원시 기록 없는 필드는 합성 모형이라고 표시한다.

데이터 사용에서 특히 주의할 점: 공개 CAD의 시간·위치 정밀도가 높아도 개인 환자 정보를 결합해 재식별할 이유가 없다. 집계 구역/시간 및 검산 필요한 비식별 ID만 사용한다. 직접 독립 재현하지 않은 공개 모형의 실패율/재현 성공률: not found. 공개 자료의 존재와 재현성을 서로 대체하지 않는다. 위 공식 데이터 정의 및 Næss 데이터 제한이 근거다.

## 9. 29대 짝비교 — 전체 장부가 좋아 보여도 상류가 망가지는 새 반례

### 9.1 세 팔 및 동등성

| 팔 | 정확한 차이 | 반증에서의 역할 |
|---|---|---|
| A | 기존 배차 그대로, 의도적 마지막 차량 보류 없음 | 현행 운영 비교 |
| P | A와 동일 29대/자원/법규/경로/정보, E0/E1 등 현재 공개된 고위험의 우선순위만 추가. feasible 일반 투어가 남고 차가 있으면 보류하지 않음 | 예약의 순효과 대조 |
| R | P와 같은 우선순위·동점 규칙에 §7 유한 last-vehicle guard만 추가 | R−P가 예약 순효과 |

보류는 물리적으로 불가능하거나 현재 작업이 없는 유휴와 다르다. A, P 모두 기존 법규/불가/작업 부재 때문에 유휴일 수 있다. R−A만 보고 개선하면 P 자체의 효과를 예약으로 잘못 귀속할 수 있다. 30대/40대 증차, 빈 복귀 제거, 새로운 창고 안전재고, route preemption, 저위험 수요 삭제, 비상 외주차 도입은 독립 대안으로 식별하고 기본 비교에는 섞지 않는다. 프로젝트 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 9.2 손으로 검산 가능한 29대 반례 — 실제 결과 아님

다음은 새로운 가상 단위시험이다. 29대 중 28대는 틱 0~30 동안 모두 다른 동일 작업에 점유; 나머지 한 조합은 두 요청에 적합, 각 stop feasibility 및 현행 법규를 만족한다고 가정한다. 저위험으로 **오분류된** 상류 L은 t=0 공개; 사용가능 입고까지 8틱, 차량 해방까지 12틱. L의 실제 상류 배치 요구 시각 12, 작지 납기 17, 분류기가 예측한 피해시각 16(오류). 고위험 조립 E가 나타나는 표본경로에서는 t=4 공개; 사용가능 입고까지 4틱, 차량 해방까지 8틱. E의 실제 요구 10, 작지 납기 11. 저위험 배치와 고위험 배치는 서로 다른 공장이고 운송 완료 후 재료가 충분하며, 요구 시각 이후 단위 배치를 착수, 공정 소요 1틱, 수량 1이라고 가정한다. 28대의 다른 작업은 세 팔에서 동일하고 비용 차에 영향을 주지 않는 국소 시험이다. 두 미래 경로의 t=0 관측은 동일; R은 위험확률만 보고 t=0~6의 잘못된 보류를 선택(정상적인 보수적 guard라면 이 위험을 검출해야 함). 각 시드의 외생 요청은 세 팔에 동일하며 미래 공개 전에는 E의 실제 발생을 모른다.

시험용 단가: 상류 정지 1, 조립 정지 4 [G/틱], 작지 지각 단가 1 [G/(틱·개)], G는 가상 장부 단위. 실제 프로젝트 단가가 아니다. 생산 시작 S=max(요구시각, 사용가능 입고), 완료 C=S+1. 비용식은 프로젝트의 정지/닫힌 작지 지각 형식과 동일하게 두되 단가와 작업은 합성이다. full ledger의 다른 항은 K_A,K_P,K_R로 별도 남긴다. 여기서 새 장부로 대체하거나 총비용을 측정했다고 주장하지 않는다.

| 같은 외생 미래 | 팔 | L 발차/입고/완료 | E 발차/입고/완료 | 상류 정지 틱 | 조립 정지 틱 | 지각비 G | 축약 장부 G | 의도적 유휴 truck-tick |
|---|---|---|---|---:|---:|---:|---:|---:|
| E가 t=4 공개 | A | 0/8/13 | 12/16/17 | 0 | 6 | 6 | 30 | 0 |
| E가 t=4 공개 | P | 0/8/13 | 12/16/17 | 0 | 6 | 6 | 30 | 0 |
| E가 t=4 공개 | R | 12/20/21 | 4/8/11 | 8 | 0 | 4 | 12 | 4 |
| E 없음 | A | 0/8/13 | NA | 0 | 0 | 0 | 0 | 0 |
| E 없음 | P | 0/8/13 | NA | 0 | 0 | 0 | 0 | 0 |
| E 없음 | R | 6/14/15 | NA | 2 | 0 | 0 | 2 | 6 |

계산: E 있음에서 P의 E 정지 6×4=24G, E 완료17−납기11=6G, 합 30G. R의 L 정지 8×1=8G, L 완료21−납기17=4G, 합 12G. R의 E는 요구10 이전 입고8, 배치 완료11. E 없는 R의 L은 요구12 이후 입고14, 2틱 정지하나 납기17 이전 완료15로 지각비 0이다. A=P는 첫 결정을 할 때 L만 공개되어 있으므로 이 특정 fixture에서만 성립한다.

| 두 가상 짝의 대조 | R−P | 해석 |
|---|---:|---|
| E 있음: 사용가능 응답시간(입고−공개) | 4−12=−8틱 | 고위험 응답 개선 |
| E 있음: 축약 비용 | 12−30=−18G | 긴급 회피 손실이 일반 손실을 상쇄 |
| E 없음: 축약 비용 | 2−0=+2G | 순손실 |
| 2짝 평균 축약 비용 차(동일 가중) | −8G | 기대효과의 실측 추정 아님 |
| 2짝 상류 정지 틱 차 평균 | +5틱 | 두 미래 모두 상류 악화 |
| 2짝 조립 정지 틱 차 평균 | −3틱 | 조립만 보면 좋아짐 |
| 2짝 예약 유휴 합 | 10 truck-tick=5 truck-min | 2경로 총 10틱, 한 경로 평균 5틱 |

E가 나타날 가상 확률 p라면 축약 기대차 =2−20p G. p>0.1에서 축약 장부만 개선. 그럼에도 상류 정지 기대차 8p+2(1−p)=2+6p>0. 총비용 차는 축약 차+ΔK이며 K는 운송/재고/기타 원가. 실제 K 및 총비용은 not found. 이 예에서 정시율 전체는 E 발생 경로에서 A/P가 L만 정시, R은 E만 정시이므로 둘 다 1/2; E 없는 경로는 모두 1/1. 따라서 긴급 정시율의 개선이 전체 OTIF 개선도 보장하지 않는다. **상류 무악화가 하드 계약이라면 p가 1이어도 R은 채택 실패**다. 실제 29대 판의 기대 비용과 혼동하면 안 된다.

개선된 guard의 음성 대조: 실제 L의 피해 시각12, 입고 lead8을 알고 보수적으로 계산하면 안전 발차 기한은 4. 미래 경로의 E가 없는 경우 t=4 해제 시 L 입고12로 정지 0. E가 t=4 공개되는 경우에는 동일 틱의 이벤트 순서 및 L의 실제 안전 한도 때문에 양쪽을 재경쟁시켜야 한다. E의 보호와 상류 무악화를 동시에 충족할 조합이 없다면 예약만으로 해결 불가능. 가상 예측 오차 제거 후에도 R의 자동 승리를 선언하지 않는다. 이 사례는 guard의 분류 오류와 선택 우선순위를 동시에 검증할 수 있다.

### 9.3 마지막 차량의 예약이 필요 없는 반례를 추가한다

| ID | 동일 짝의 음성 또는 상충 조건 | 기각/검산 기대 |
|---|---|---|
| F1 | 28대 busy, 실제 긴급 요청 없음, 일반 공급 기한이 촉박 | 예약 유휴 발생, 피해 양수. 기본 P 우세 |
| F2 | E가 보류 종료 후 도착하고 차는 L 때문에 이미 다시 바쁨 | 예약이 긴급을 전혀 구하지 못함 |
| F3 | E 전에 다른 적합 조합이 돌아옴 | P도 동일 적시 E 배송 가능, 보류 불필요 |
| F4 | 도크 대기/공급처 미생산/호환 트레일러 없음 | G 개선, M 및 실제 입고 개선 없음 |
| F5 | 두 E가 동시에 오고 한 트레일러를 공유 | 요청별 대비도 합산이 실제 보호량을 과대계산하지 않아야 함 |
| F6 | L의 상류 지연이 downstream E를 새로 생성 | 외생 수요 동일, 내생 긴급 수 증가를 실패로 기록 |
| F7 | 방문 후 축하중/하역 접근성 또는 휴게 상태가 달라짐 | 잘못 예약한 차가 새 긴급 투어를 할 수 없음; §6 fixture |
| F8 | h_max=0 또는 E 신호 확률 0이고 안전하지 않음 | P와 R 상태 및 장부 해시 일치 |
| F9 | 판 끝에서 R의 늦은 작지가 미완료 | 닫힘 장부 착시 진단; 새 장부로 기존 판정을 덮지 않음 |
| F10 | 예측기가 완벽하다고 잘못 가정/미래 큐 참조 | oracle 차단 후 성능 유지 여부. 누출 시 연구 무효 |

모두 자체 제안한 시험 케이스이며 논문 실측이 아니다. 참고: 응급도 오류 https://doi.org/10.1186/s13049-017-0464-z ; 차량·상태 https://arxiv.org/html/2409.09158 ; 적재 https://doi.org/10.1016/j.ejtl.2021.100043 ; 내부 장부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 10. 실제 판의 반증 계약 — 숫자를 좋게 만드는 분석 실수를 차단

### 10.1 외생 burst를 먼저 봉인한다

현재 판의 외생 주문, 공개 시각, 수량, 납기, 외부 고장/교통 등 생성 규칙, 초기 재고 및 트럭/트레일러/운전자 상태, 기존 복귀 정책, 법규 및 기존 비용 단가를 고정한다. 동일 시드라고 내부 난수 호출 순서까지 동일하다고 가정하지 않는다. 외생 이벤트 스트림을 event ID로 매칭하고 hash를 비교하며 정책 내부 rollout은 별도 난수 스트림에서 실행한다. 같은 seed의 A/P/R 전체 판(24,780틱)을 각각 실행한다. 외부 수요열은 유지하지만 내생 부족 요청은 정책대로 생성한다. 원래 burst를 데이터에서 정의할 때 정책 결과인 idle 수나 R의 경보 수를 기준으로 뽑지 말고 외생 수요 창의 수량/시간, 초기 상태에서 정해진 조건으로 사전 계층화한다. 비교의 기본 단위는 짝(동일 시드의 정책차), 외생 입력이 다른 경우 비교 무효. 출처(내부 비교 방법): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md .

[제안] 별도 stress suite로 고위험 burst 없음/낮음/높음, 동시성, 특정 공급처 병목, 신호 정확도, 차량 적합성 등을 교차한다. 기존 수요를 바꾸는 인위적 시험은 main comparison이 아니라 '대안 외생 시나리오'로 명시하고 그 시나리오 안에서는 세 팔에 동일 입력을 사용한다. 실측할 burst 발생 분포/시드 수/최소 실질 효과 크기: not found.

### 10.2 예약 유휴와 실제 응급 대응의 분모

$$
I_{\rm hold}=\sum_{t=0}^{T-1}\sum_{v=1}^{29}1\{v\text{가 호출 가능, feasible 저위험 후보 존재, guard만으로 대기}\},
\quad
\rho=\frac{I_{\rm hold}}{29T}.
$$

I_hold [truck-tick]; ρ는 전체 29×24,780=718,620 truck-tick 대비 비율. 총 예약시간의 최대는 정책에 따라 다르지만 29대 전체 분모는 고정. 복귀, 법적 휴게, 도크/재료 대기, 작업 자체 없음은 제외한다. 하나의 물리 트랙터를 다수 후보 조합으로 중복 계수하지 않는다. 예약 episodes의 E* 성공, false alarm, 다른 차 해방, 물리 불가, 상류 승격, 기한 만료, 판 종료 각각을 분해한다.

고정 참조 고위험 코호트 E_ref(정책별 생성 경보가 아닌 사전에 정의한 외생 수요·배치·참조 피해 사건)에서 j의 공개 a_j, 평가 기한 d_j를 기록한다. 각 팔의 실제 사용가능 입고 U_j^π는 충족한 양만 대상으로 하며 미충족이면 ∞. 공통 평가 가능한 d_j≤T의 사건에 대해

$$
f_E^\pi=\frac{\sum_{j\in E_{\rm ref},d_j\le T}1\{U_j^\pi>d_j\}}
{\#\{j\in E_{\rm ref}:d_j\le T\}}.
$$

미완료/부족량 미충족도 지각으로 포함, 분모 0이면 NA. 이미 재고로 충분해져 운송 없이 보호된 고정 코호트 사건은 재료 보호 측정에서 충족으로 계수하고, 응급 운송 도착 응답시간에서는 '운송 불필요'라는 별도 상태로 분리한다. 정책별 달라지는 긴급 경보 수와 해당 피해는 따로 기록하여 내생 사고 감소/증가를 놓치지 않는다. 응답시간 W_j=U_j−a_j는 실제 배송이 요구되는 공통 사건에서 측정한다. 비교를 위해 사전 고정 τ [틱]까지 관측 가능한 공통 사건 집합 E_τ={j:a_j+τ≤T}에서 제한 평균

$$
\overline W^\pi_\tau=\frac1{|E_\tau|}\sum_{j\in E_\tau}\min(W_j^\pi,\tau).
$$

미완료는 τ를 기여. 완료만 골라 계산한 평균, p90/p95, 미완료 건수는 별도 표기한다. τ는 실제 확인 전 봉인하며 마지막 순간 발생한 요청을 제외하는 조건을 모든 팔에 동일 적용한다. 출처(시간 목표 상충) https://pubmed.ncbi.nlm.nih.gov/27206518/ ; (실제 피해와 지연의 분리) https://pubmed.ncbi.nlm.nih.gov/40996067/ . 위 식은 제조 비교용 자체 정의다.

예약의 회피 피해와 유휴당 효익은 국소 분기와 full-run 검산을 분리한다. ε_E를 R에서 보호되고 P에서는 피해 이전 충족 실패한 고정 사건 수라고 하면 η=ε_E/(I_hold/120) [사건/truck-hour], I_hold=0이면 NA. 동일 예약차가 나중에 고위험 배송을 했다는 것만으로 ε_E=1이라 세지 않는다. 여러 에피소드가 같은 사건을 구하면 중복 제거한다. 한편 단순히 미사용 예약 비율이 높다고 보험형 정책을 자동 기각하는 것도 잘못이다. 사전 설정한 예산, 실질 보호 이득, 장부 비용 및 기타 계약을 함께 판단한다.

### 10.3 기존 장부의 종단 착시 및 지표 사냥

공식 장부를 보존:

$$
J^\pi=J_{\rm stop}^\pi+
\sum_{i:C_i^\pi\le T} r_i q_i [C_i^\pi-d_i]_+
+J_{\rm truck}^\pi+J_{\rm inv}^\pi+J_{\rm other}^\pi .
$$

C_i 작지 완료 틱, d_i 납기 틱, q_i 수량 [개 등], r_i [G/(틱·단위)], [x]_+=max(x,0). 실제 판의 장부가 닫힘 시 한 번 부과한다는 내부 요약을 따른다. 미완료 작지를 제거하거나 지각비를 새로 부과하는 변경은 하지 않는다. 추가 진단(공식 J와 별개):

$$
O^\pi(T)=\sum_{i:\,\mathrm{open\ at}\ T} r_i q_i [T-d_i]_+,\qquad
N_{\rm open,due}^\pi=\#\{i:d_i\le T,C_i^\pi>T\}.
$$

O [G]는 현재까지 쌓인 지각 노출의 지표이며 미래 완료 지각비 예측치 또는 새 공식 장부가 아니다. 수량 q_i는 공식 장부와 동일 정의. 닫힘 여부를 누락하면 미완료 주문의 지각이 0으로 보일 수 있다는 내부 의심을 검증한다. 고정 납기 코호트 D={i:d_i가 판 내}의 OTIF=Σ_{i∈D}1{C_i≤d_i}/|D|. 장부 항별, 상류/조립별 및 미완료/막힘을 함께 보고한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

가상 지표 반례: 3개 동일 사건의 기한을 각각 응답시간 10틱이라 가정. P 응답 [10,11,11], R [1,1,100]. P 지각률 2/3, 평균 32/3=10.67틱; R 지각률 1/3, 평균 102/3=34틱. 지각률 개선과 평균 악화가 동시에 성립하며 늦은 정도의 불평등도 커진다. 이는 Jagtenberg 등의 실증이 보여준 지표 상충을 설명하기 위한 자체 수학 예시이며 EMS 원문 수치가 아니다. https://doi.org/10.1007/s10729-016-9368-0 .

### 10.4 내부 자료가 이미 경고하는 병목

기존 프로젝트 요약의 29대 복귀 제거 시험은 예약 시험이 아니다. 동일 15짝의 잠정 결과에서 빈 복귀 시간 비율 24.56%→약 0, idle truck 0대인 틱 비율 90.35%→90.16%, 도크 대기 약 1.7배. 정시율 +3.06%p [2.07,4.11], 총비용 +3.27% [−2.31,8.82]. 여유 시간이 다른 병목으로 흡수될 가능성을 보여주는 내부 경고이며 비용 방향은 미상이다. 따라서 마지막 차량을 일부러 남긴다고 사용 가능한 원자재 도착이 개선된다는 보장은 없다. 수치를 새 A/P/R 결과에 재사용하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 10.5 짝 통계와 실패/보류를 구별

Y가 작은 것이 좋은 지표(비용, 정지, 지각률)라면 d_s=Y_R(s)−Y_P(s), n은 독립 시드 짝 수. 평균차의 추정:

$$
\bar d=\frac1n\sum_s d_s,\qquad
CI_{95\%}=\bar d\pm t_{0.975,n-1}
\sqrt{\frac{\sum_s(d_s-\bar d)^2}{n(n-1)}}.
$$

단위는 Y와 동일, n≥2 필요. 짝 차 분포의 정규 근사를 점검하고, skew/희소 사건은 시드 단위 재표집 또는 사전 지정 견고한 분석을 병기한다. 효과 방향만으로 판단하지 않고 실질 최소 효과 δ와 비열등 한계 m을 시험 전 고정한다. δ/m은 승인된 내부 계약 수치가 아니며 not found. 예시 판단: 고위험 지각률에서 upper CI<−δ이면 의미 있는 개선 지지; lower CI>−δ이면 그 규모의 개선을 배제할 증거; 둘 다 아니면 불확실. 비용/상류/조립에는 upper CI≤m을 요구할 수 있으며 m=0의 엄격 기준은 별도 명시한다. 안전 위반은 통계적으로 평균화하여 면제하지 않는다. 기존 판정 계약이 더 엄격하면 기존 계약 우선. 짝 실험 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 기각 또는 보류 사유 | 확인할 비교 | 결론 |
|---|---|---|
| 예약의 순효과 없음 | R−P, 공통 코호트 E_ref의 적시 보호/제한 평균/미완료 | 개선 없음이 충분히 정밀하게 확인되면 반증; CI가 넓으면 보류 |
| 유휴 낭비 | I_hold, η, false alarm, P보다 회피하지 못한 피해, 추가 비용 | 사전 유휴 예산 및 최소 보호 효과 실패 시 기각 |
| 기존 공식 비용 악화 | J_R−J_P, J_R−J_A 및 비용 상한 | 기존 계약 실패면 기각; O 진단이 공식 J를 대체하지 않음 |
| 상류 보호 악화 | 상류 정지비·정지시간·막힘·입고 부족 | 조립이 개선돼도 승인하지 않음(보호 계약 제안) |
| 조립 보호 악화 | 조립 정지, 전체 BOM 충족, 작지 완료·정시 | 목적 실패 |
| 심각도/평균/꼬리 교환 | f_E, 제한 평균, 늦은 정도, 일반 최대대기 | 사전 기준과 상충표 전체로 판정 |
| 물리/법규 위반 | stop별 트랙터·트레일러·화물·운전자, 재고보존·시간창 | 하드 실패 |
| 평가 부정 | 미래 정보, 외생 입력 hash, 비용·복귀·대수·판 길이 차이 | 비교 무효; 재시험 |
| 표본 부족/고위험 0건 | n, 참조 분모, 신뢰구간 | not found/불확실, 성공으로 세지 않음 |

## 11. 실제 결과의 공란 및 실행 순서

| 29대 full-run 항목 | A | P | R | R−P/CI |
|---|---|---|---|---|
| 외생 burst와 seed hash 일치 | not found | not found | not found | not found |
| 고정 고위험 코호트 적시율 및 분모 | not found | not found | not found | not found |
| 응급 입고 제한평균 및 p90/p95 | not found | not found | not found | not found |
| 실제 보호 가능 M/FalseCoverage | not found | not found | not found | not found |
| 예약 유휴 truck-tick | 0(guard 정의상) | 0(guard 정의상) | not found | not found |
| 상류 정지 및 새 막힘 | not found | not found | not found | not found |
| 조립 정지 및 새 막힘 | not found | not found | not found | not found |
| 공식 총비용·항목별 비용·open late 진단 | not found | not found | not found | not found |
| OTIF/완료/미완료 | not found | not found | not found | not found |
| stop별 물리/법규 위반 | not found | not found | not found | not found |

실행팀에 넘기는 순서: 1) 외생 자료 봉인/계측 on-off 동일성 검산, 2) F1~F10 및 §9.2 손계산 fixture 재현, 3) P를 A와 독립 비교, 4) 훈련 seed에서 신호 확률·보류기한 보정, 5) 별도 고정 확인 seed에서 A/P/R 29대 전체 판, 6) 기존 계약 및 상류·조립 각각의 보호와 비용/응답을 검사한다. 실제 엔진을 이번 보고서에서 실행하지 않았으므로 표를 채우지 않는다.

## 12. 조사 한계 및 독립 결정

- 기존 보고서의 직접 서버 예약 긍정 근거는 중복을 최소화하고 그 가정만 검토했다. 새 근거는 Torlén 등, Torlén Wennlund 등, Bohm/Kurland, Mills 등, Asheim 등, Næss 등, Becker 등, Schmid, Bélanger 등, Jagtenberg 등의 별도 offline benchmark, Matteson 등, Feldmeier 등, Krebs/Ehmke, SF/Seattle CAD이다. 2026 시드의 저자판을 재개방하여 다른 조건의 역전 행을 읽었다.
- 공개 저자 HTML, Springer 원문, JAMA 원문, 기관 working paper 서지/초록, 공식 데이터 메타데이터를 확인했다. 일부 PubMed/PMC 직접 열기 CAPTCHA, ScienceDirect 403, 일부 DOI/데이터 페이지 cache miss가 발생했다. 검색에 노출된 원문/초록으로만 확인한 것은 해당 절에 표시했다. Jagtenberg 18%/390→535초 수치는 기존 조사의 PDF 읽기 결과에 의존하며 이번 독립 표 재검산은 하지 않았다. Carvalho 전체 표와 최종 2026 출판본의 수치 비교, 직접 cutoff 연구의 조건별 실패 빈도 및 상세표: not found.
- 특정 EMS cutoff의 운영 현장 독립 반복시험이나 엄밀한 복제 실패, 고위험 원자재용 마지막 트럭 예약의 제조 현장 효과, 29대 paired burst 원시 실행: not found. 직접 반증 연구가 아니라 분류·지연·대리지표·시뮬레이션 전이의 제한을 보여주는 논문은 그렇게 표시했다.
- 새 fixture의 확률, 시각, 단가, 차량 상태, 비용 항목의 국소 가정, robust threshold 및 R/P/A 안전 판정은 이 글의 독립 시험 설계이다. 승인된 생산 정책·법적 한계·실제 실험 결과가 아니다. 외부 모델/데이터를 내려받아 코드를 실행하지 않았고 실제 TAKT 구현, 장부, 법규, 다른 저장소 파일을 변경하지 않았다.
- 결론: 예약을 정당화하는 것은 EMS라는 유추가 아니라 실제 관측 가능한 긴급 수요에 대한 R−P의 보호효과와 기존 전체 장부 및 상류/조립 보호의 동시 통과다. 현 시점에서는 레버 기본 OFF, 실패를 잘 드러내는 계측과 시험 먼저.

## 13. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 권고 | 근거 URL |
|---|---|
| 긴급 등급 자체의 민감도·PPV 및 과소/과대 분류를 별도로 시험; U와 실제 피해 참조 분리 | https://doi.org/10.1186/s13049-017-0464-z ; https://doi.org/10.1186/s13049-021-00987-y ; https://doi.org/10.1186/s13049-018-0528-8 |
| 빠른 응답을 실제 정지 회피로 직접 검증, 평균·꼬리·상류/조립 분리 | https://pubmed.ncbi.nlm.nih.gov/37788140/ ; https://doi.org/10.1097/EDE.0000000000001894 ; https://doi.org/10.1136/bmjopen-2023-073394 |
| 복잡한 대비도/rollout과 단순 우선순위의 순위 역전 및 혼잡 하위군 보고 | https://arxiv.org/html/2409.09158 ; https://doi.org/10.1016/j.ejor.2011.10.043 ; https://doi.org/10.1016/j.cie.2016.01.023 |
| 미래 호출 평균 대신 유용 예약확률·교정·false alarm 및 oracle 차단 | https://doi.org/10.1214/10-AOAS442 ; https://doi.org/10.1016/j.cor.2008.05.010 ; https://doi.org/10.1016/j.ejor.2016.08.061 |
| 지리 대비도와 실제 자원·재료 커버리지 분리, 방문 후 축하중 및 서비스 재검증 | https://doi.org/10.1001/jamanetworkopen.2024.51022 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 저위험 손실/이탈을 숨기지 않는 finite guard, 불확실하면 해제 | https://doi.org/10.1007/s10729-017-9409-3 ; https://doi.org/10.1080/01605682.2021.1999181 ; https://arxiv.org/html/2409.09158 |
| 공개 CAD의 call/response 단위, 실제 가용성 및 공개 한계 확인 | https://data.sf.gov/Public-Safety/Fire-Department-and-Emergency-Medical-Services-Dis/nuek-vuh3 ; https://data.seattle.gov/Public-Safety/Seattle-Real-Time-Fire-911-Calls/kzjm-xkqj ; https://doi.org/10.1371/journal.pone.0296308 |
| 같은 29대 A/P/R, 외생 수요/법규/장부/복귀 봉인, 국소 반례와 전체 판 모두 검증 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| 긴급 이득 부재·유휴 낭비·비용 및 어느 한 공장 계층 보호 악화가 확인되면 불채택; 불확실하면 보류 | https://pubmed.ncbi.nlm.nih.gov/27206518/ ; https://doi.org/10.1007/s10729-017-9409-3 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md |
