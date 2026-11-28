---
id: Q119-webgpt-critic
question_id: Q119
domain: dispatch-loading
source: webgpt-critic
title: 운전 시간 규정(EU 561/2006)이 배차 최적화와 실효 용량에 주는 영향
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q119 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q119 반증 보고서 — 운전자 운행시간 규제(HOS) 모델이 실패하는 조건과 유효 차량 용량 손실의 식별 한계

- 조사일: 2026-11-29
- 관점: 회의적 검증, 부정·무효 결과, 재현성, 오용, 숨은 가정, 반대 결론의 성립 조건. HOS를 폐지하거나 위반하자는 보고서가 아니다.
- 선행 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q119/webgpt.md (master, GitHub 플러그인으로 읽은 blob 363df94462239efb74c0a4b9bbcabe2fce950ec9). 일반적인 규칙표, Goel–Vidal과 Kok의 차량 증가율, 일반 상태기계·벤치마크 소개는 반복하지 않는다. 법적 기준을 식별하기 위해 같은 법령을 필요한 부분에 한해 다시 인용한다.
- 프로젝트 조건: 내부 00-PROJECT-BRIEF.md, 2026-11-28, L6–16, L19–24. Leipzig 24,780틱, 1틱=30초, 잠정 HOS 상수 540/1080/90/1320틱. 공개 URL: not found. 기사·트랙터·트레일러·화물 분리 및 정차 후 재평가는 질문에서 요구한 설계 조건이다. 실제 코드에 네 상수 외의 규칙이 없다는 뜻은 아니다. 코드 실행과 실제 차량 데이터는 이번에 확인하지 않았다.
- 표기: [법정/공식] 법령·공식 행정자료, [관측] 집계 또는 관측 연구, [연구] 논문에 명시된 결과, [상충] 다른 연구나 가정에서 상반된 결과, [반례/제안] 본 보고서의 수학적 구성·시험 계약, [미확인] not found. 수치마다 분모와 용도를 구별한다.
- 범위: 특별 예외 없는 EU 일반 화물, 단독 운전자를 기본으로 하고 릴레이 교대와 트레일러 인계는 별도 모형으로 시험한다. EU 이외 국가에 EU 규칙을 자동 적용하지 않는다. 미국 자료는 행동·측정 실패의 비교 증거로만 사용한다. 국가별 법률 적합성 인증은 아니다.

## 0. 요약 — 기존 권고를 어디까지 믿으면 안 되는가

기존 보고서의 운전자별 상태 전이와 독립 감사기는 유지하되, 다음 여섯 가지 주장을 반증 대상으로 삼아야 한다.

| 검증할 주장 | 반대 증거/실패 조건 | 변경 판정 |
|---|---|---|
| 기사별 합법 경로가 각각 존재하면 전체 배차도 가능하다 | 환적·릴레이·동시 도크 점유는 경로 간 시간 의존성을 만든다. 단일 경로 라벨링의 해가 합쳐지지 않을 수 있다. Sartori, Smet, Vanden Berghe (2022), https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 | 개별 오라클만으로 최종 승인 금지 |
| 휴게/휴식 시간의 비율만큼 운송 능력이 사라진다 | 적격 휴게가 기존 유휴시간과 겹칠 수 있고, 납기 경계에서는 짧은 추가 휴게가 모든 납품을 놓치게 할 수 있다. 이는 아래 구성 반례이며 지역판 실측 수치는 아니다. https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ | 단일 감산율 기각 |
| 기록된 활동 카운터가 참된 활동이다 | 타코그래프 기록 해상도·집계 규칙과 실제 활동 길이가 다르다. 다정차 운송에서 기록 방식 차이가 문제가 된 공식 사례도 있다. https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng ; https://transport.ec.europa.eu/document/download/5613a31e-9eda-41c9-bac5-13fb931c303c_en?filename=guidance_4_en.pdf | 물리 시간·법적 감사·관측 시간을 분리 |
| 도크에 서 있으면 기사도 휴게 중이다 | 미국 DOT 감사는 전자 기록으로 정상 상하역과 지연을 분리하기 어렵다고 밝혔다. https://www1.oig.dot.gov/library-item/36237 | 도크 체류 전체를 휴게로 변환하지 않음 |
| 휴게시설은 언제든 이용 가능하다 | 2025년 EU 연구는 인증 주차공간의 큰 공급 격차와 지역 편차를 보고했다. https://doi.org/10.2832/7101639 | 주차·휴식지 가용성을 시간 의존 자원으로 추가 |
| HOS 준수율을 개선하면 안전도 자동 개선된다 | ELD 의무화 연구에서 근로시간 위반은 감소했지만 소규모 운송업체의 사고 건수는 상대적으로 감소하지 않았고 다른 위험 행동 증가 가능성이 있었다. https://doi.org/10.1002/joom.1110 | 준수와 안전, 생산성을 서로 다른 결과로 평가 |

**핵심:** 규제가 물리적 상한으로 작동하는 것은 맞지만 규제로 인해 실제 납품량이 얼마나 감소하는지, 어떤 자원 증설이 회복시키는지는 별개의 인과·최적화 문제다. 이 지역 자동차 부품망에 직접 적용 가능한 HOS-only 손실률의 독립 실측은 not found.

## 1. (a) 잘못 정의된 결정과 정보가 만드는 허위 feasibility

### 1.1 독립 경로가 아니라 자원들의 공동 일정 존재성

[연구] Carlo S. Sartori, Pieter Smet, Greet Vanden Berghe (2022), *Scheduling truck drivers with interdependent routes under European Union regulations*, European Journal of Operational Research 298(1), 76–88. DOI https://doi.org/10.1016/j.ejor.2021.06.019 ; 저자 기관의 초록 https://numa.cs.kuleuven.be/numa-members/00074650/view?fromnr=41&pubsonpage=20&pubtype=journal-article&sortby=stitle . 환적을 포함하면 기존 단일 경로 기사의 일정 문제와 달리 복수 경로의 시간 동기화가 필요하다는 문제를 제기한다.

[반례/정의] 시각 t에서 관측된 상태 I_t와 약속된 수거·납품 집합 J를 조건으로 한다. P_d는 기사 d의 법정 가능 활동 일정 집합, P_k는 트랙터 k의 가능 일정, P_h는 트레일러 h의 일정, P_f는 화물 f의 이동·인수 일정이다. C는 동기화 및 자원 공유 제약의 집합이다.

$$
F_{joint}(I_t,J)=\mathbf 1\left\{\left(\prod_d P_d\times\prod_k P_k\times\prod_h P_h\times\prod_f P_f\right)\cap C\ne\varnothing\right\}.
$$

F는 0/1이며 I_t의 각 시간은 분 또는 틱, 자원은 ID, 화물은 kg/개 등 실제 단위를 갖는다. 각 P가 공집합이 아니어도 교집합은 공집합일 수 있다. 논문의 문제의식에서 도출한 자체 수식이다. 근거: https://doi.org/10.1016/j.ejor.2021.06.019 .

환적 최소 간격 제약을 다음처럼 놓는다.

$$
s_b\ge e_a+\tau,\qquad e_i=s_i+p_i,\qquad l_i\le s_i\le u_i.
$$

s_i,e_i는 작업 i의 시작·종료 분, p_i는 작업 소요 분, l_i,u_i는 시작 가능 시간창의 양끝, τ는 별도로 필요한 환적 준비 분이다. a의 하역 완료 이후 b의 수거 시작이 가능해야 한다. 동일 트레일러를 연결해 이동하는 경우 환적을 하는 것이 아니라 인계 이벤트에서 소유·연결 관계가 바뀌고 동일 화물의 위치가 유지되어야 한다. 두 트랙터가 한 트레일러를 동시에 연결하거나 한 기사가 동시에 다른 트랙터를 움직이는 배차는 금지한다. 설계 근거: https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 .

[반례] 기사 A의 도크 도착 최조 시각이 t=270분이고 하역이 15분, 기사 B의 수거 시작 시간창이 [250,280]분이며 추가 준비시간 τ=0이라 하자. A의 경로만 보면 합법, B의 빈 트레일러 경로만 보면 합법이라고 가정해도 실제 수거 시작은 285분 이후여야 하므로 불가다. 이 값들은 관측 데이터가 아니라 재현 가능한 합성 입력이다. 여기서 A의 45분 휴게가 선행되면 차이는 더 커진다. 단순히 도크 도착 시각을 전달 가능 시각으로 사용해도 오류다. 관련 연구: https://cssartori.github.io/projects/project-3/ .

### 1.2 계획 가능성과 실제 실행 가능성의 차이

[제안] I_t에는 현재 기사별 실제 이력, 남은 법정 한도, 현재 위치, 확정된 출고량, 도크 예약, 합법적 정차시설, 관측 시점까지 도착한 교통·대기 정보만 들어간다. 미래 사건을 넣은 I_t^oracle은 검증용 상한 전용이다. 미래 도크 서비스 길이와 휴게 가능성이 불확실할 때에는 ETA 하나의 가능 여부 대신 아래 두 양을 분리한다.

$$
F_{nom}=F(x,\widehat\omega),\qquad
p_{fail}(x\mid I_t)=\Pr_{\omega\mid I_t}[F(x,\omega)=0].
$$

x는 현재 배차안, ω는 미래 외생 실현 경로, ω-hat은 계획 시점의 예측치, F는 0/1 실행 가능성, p_fail은 0~1의 계획 실패확률이다. 합법성 하드 가드는 실제 시점에서 항상 강제하며 p_fail은 위반을 허용하는 확률이 아니라 지연·재계획·미수행 위험이다. 결정 후 미래가 달라져도 기사 카운터나 화물의 현재 위치를 재설정해서는 안 된다. 도크 측정의 불완전성에 관한 근거: https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations ; 휴식시설 제약: https://doi.org/10.2832/7101639 .

[미확인] BMW Leipzig/Regensburg, Škoda, Toyota Mikawa, Hyundai Asan, BMW Spartanburg에 대해 예측 시각별 도크 지연 분포·휴게 가능성·기사 교대 인력·동일 물량의 실제 이행 여부를 함께 제공하는 공개 데이터: not found. 따라서 p_fail에 특정 확률을 고정하지 말고 합성 민감도와 실제 계측을 분리한다.

## 2. (b) 방법론이 틀리는 지점 — 반증 증거와 수정 수식

### 2.1 저자 자신이 밝힌 라벨링의 적용 한계

[연구/부정 결과] Sartori, Smet, Vanden Berghe (2022), *Truck driver scheduling with interdependent routes and working time constraints*, EURO Journal on Transportation and Logistics 11, 100092, https://doi.org/10.1016/j.ejtl.2022.100092 . 저자 연구 소개 https://cssartori.github.io/projects/project-3/ 에 따르면 앞선 라벨 전파 방식은 최소 시간 차이(minimum difference), 예를 들어 일반적인 환적 선후 제약에서는 잘 작동했지만 동시 시작, 중첩, 최소·최대 시간차 같은 복합 의존성에서는 성능이 제한됐다. 후속 연구는 재귀 탐색을 사용하는 두 단계 알고리즘으로 이를 다룬다. 이는 라벨링 자체가 언제나 오답이라는 증거가 아니라, 처음 방법의 적용 범위와 계산 성능의 한계를 저자가 직접 밝힌 사례다. 두 논문의 실험은 단일일 운행을 대상으로 한 연구를 포함하므로 다일 주간 이력·동적 도크 및 모든 2026 EU 법규에 대한 성능 보증이 아니다. 논문별 런타임의 정확한 수치표와 재실행 결과는 not found(출판사 원문 직접 열기 실패, 초록 및 저자 설명으로 범위 확인).

[제안] 다음 제약을 종류별로 따로 시험한다.

| 제약 종류 | 자체 검증용 수식 | 실제 해석 |
|---|---|---|
| 최소 간격 | s_b−e_a ≥ L | 먼저 하역, 이후 수거 |
| 양방향 범위 | L ≤ s_b−e_a ≤ U | 냉각·버퍼 등 최소/최대 시간 내 인계 |
| 동시성 | abs(s_b−s_a) ≤ ε | 두 차량 또는 기사 공동 작업 |
| 필수 중첩 | min(e_a,e_b)−max(s_a,s_b) ≥ m | 같은 시각 실제 환적/인계 자원 확보 |
| 도크 공유 | Σ_i 1{s_i ≤ t < e_i} ≤ K(t) | 시간에 따른 도크 수 |

L,U,ε,m은 분, K(t)는 사용 가능한 도크 수(정수), 반개구간 [s_i,e_i)는 동시에 종료·시작 가능한 이벤트 순서를 명시한다. 이 표는 논문의 정식화 전재가 아니라 TAKT 반증 설계이며 근거는 https://doi.org/10.1016/j.ejtl.2022.100092 및 https://cssartori.github.io/projects/project-3/ .

[제안] 개별 기사 라벨이 빠르다는 이유로 최종 전체 배차 feasibility를 확정하지 않는다. 짧은 결합 경로는 무지배 제거 없는 완전 열거 또는 MILP/CP로 공동 검증하고, 큰 경로는 의존 그래프에서 연결된 경로·도크만 모아 재계획한다. 제한시간까지 증명하지 못하면 UNKNOWN, 합법 공동 일정의 명시적 증인(witness)이 있으면 FEASIBLE, 전부 탐색하여 없음을 증명했을 때만 INFEASIBLE. 재귀 탐색 방식 역시 실제 처리시간·메모리 및 UNKNOWN율을 측정하기 전 채택 확정 금지.

### 2.2 일반 경로 솔버의 예제는 법규 구현이 아니다

[관행/실패 위험] Google OR-Tools의 공개 C++ 샘플 cvrptw_with_breaks.cc는 선택적 break interval을 만들고 별도 논리 제약으로 휴게 패턴을 연결한다. 또한 큰 벌점을 부여하여 주문을 건너뛸 수 있게 한다. 소스: https://github.com/google/or-tools/blob/stable/ortools/routing/samples/cvrptw_with_breaks.cc . 따라서 solver가 해를 출력했다는 것만으로 전체 주문을 이행하거나 EU 기사의 과거 운행이력에 합법적이라고 판정할 수 없다. 샘플은 예제이지 결함이 있다는 뜻이 아니다.

[실제 오용 가능성] OR-Tools GitHub issue #2213 (2020), https://github.com/google/or-tools/issues/2213 : 사용자가 선택적 휴게의 의미와 차량 시작시각·운전시간에 대한 상대적 휴게 설정을 이해하기 어렵다고 보고했다. 해당 이슈는 과거 문서 혼란의 사례일 뿐 최신 버전의 기능 부재나 현재 버그를 입증하지 않는다. 2026 현재 모든 break 기능의 독립 재현 버그 목록: not found.

[반례/제안] 솔버 내부의 최적화 목적이 다음과 같을 때, 모든 납품을 강제하는 문제와 다르다.

$$
\min_{x,z}\ C(x)+\sum_i P_i(1-z_i).
$$

z_i는 작업 i를 서비스하는지(0/1), P_i는 누락 벌점(비용 단위), C(x)는 경로 및 운영 비용이다. P_i가 유한하면 누락이 허용될 수 있다. 해를 비교할 때 누락 수 M=Σ_i(1−z_i), M/J의 분모 J=요구 작업 수를 별도 표시한다. 선택적 미이행이 목적에 포함되는 정책과 전체 서비스 요구 정책은 분리한다. 휴게 플래그, 실제 활동 interval, 누락된 노드, 법정 주 이력을 독립 검증기에서 검사한다. 근거: 위 공개 샘플. 수식은 자체 일반화다.

### 2.3 단속 계산용 7시간 경계는 법적 휴식 허가가 아니다

[법정/공식] European Commission, 7 June 2011, Implementing Decision C(2011) 3759, Article 1, https://transport.ec.europa.eu/system/files/2016-09/2011_3759_en.pdf . 규정에 따른 휴식을 전부 취하지 못한 경우의 일일 운전시간 계산을 회원국 간 일관되게 하기 위한 권고 방식으로, 연속 7시간 이상 휴식의 시작과 종료를 일일 운전 집계 경계로 사용한다. 휴식 부족 자체는 여전히 위반이다. Commission의 집행 안내도 해당 결정이 휴식 부족에 대한 허용 오차가 아니라고 명시한다. https://transport.ec.europa.eu/transport-modes/road/social-provisions/enforcement_en .

[상충/집행 한계] 2016년 EU 사후평가(기존 보고서에 쓰였던 문헌의 다른 지점)는 7시간 경계 결정 이후에도 벨기에 집행기관 인터뷰에서 해석·적용이 균일하지 않았다고 설명한다. 즉 공식 집계 일관화 자체가 모든 실제 집행 차이를 제거했다는 증거는 아니다. https://transport.ec.europa.eu/system/files/2016-09/2016-ex-post-eval-road-transport-social-legislation-final-report.pdf .

[반례/제안] 실제 기록에서 연속 자유 휴식 R=7시간일 때 감사용 일일운전 구간 분할 플래그 A와 계획상 일일휴식 충족 플래그 V를 구분한다.

$$
A=\mathbf1\{R\ge420\ \mathrm{min}\}\quad\text{(불충분 휴식의 감사용 집계 경계)},\qquad
V=0\quad\text{(7시간 단독 휴식)}.
$$

V는 단축·분할·다른 적격 휴식 여부, 기한, 적용 예외를 전부 고려하는 별도의 법적 판정이며 위의 V=0은 일반 단독 7시간 휴식의 조건부 반례다. 30초 틱에서 420분=840틱. A=1을 보고 새 기사처럼 배차하거나 과거 위반을 삭제하면 실패다. 계획 엔진에서는 7시간을 정상 휴식으로 생성하지 않는다. 근거: https://transport.ec.europa.eu/system/files/2016-09/2011_3759_en.pdf ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

### 2.4 다정차 차량에서 기록과 실제 틱이 다르다

[공식] Commission Guidance Note 4, *Recording of driving time by digital tachographs when drivers are involved in frequent- or multi-stop drop operations*, https://transport.ec.europa.eu/document/download/5613a31e-9eda-41c9-bac5-13fb931c303c_en?filename=guidance_4_en.pdf . 구형 디지털 타코그래프와 아날로그 방식 사이에서 지역 다정차 운행의 기록 운전량에 차이가 생기는 문제를 다룬다. 2011년 10월 이전 활성화되어 당시 개정된 기록 요건에 부합하지 않는 일부 기기에 대해, 증거와 집행관의 판단이 있는 경우 4.5시간 운전 블록당 최대 15분의 제한적 집행상 고려가 언급된다. 이 수치는 현대 게임의 운전 허용 시간을 15분 늘리는 규칙이 아니다. 계획의 하드 한도를 그대로 적용해야 한다.

[공식] Commission Implementing Regulation (EU) 2016/799, Annex IC §3.4 requirements 50–52, 2016-05-26 통합본 https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng . 장비의 활동 기록은 1분 단위이며 해당 분의 양옆 분에 운전이 기록되는 조건, 또는 가장 길게 연속한 활동(동률일 때 더 늦은 활동)으로 분류하는 조건을 갖는다. 2023-08-21 통합본의 같은 조항도 검색에서 확인했다: https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELLAR%3Adc3d1d8c-09fe-11ee-b12e-01aa75ed71a1 . 실제 기기의 버전·설치·기록 프로파일 확인 없이 모든 장비에 동일 구현을 가정하지 않는다.

[제안] 실제 물리 운전시간과 기록 운전시간을 따로 정의한다.

$$
D_{phys}=0.5\sum_j \mathbf1\{a_j=DRIVE\}\ [\mathrm{min}],\qquad
D_{rec}=\sum_m\mathbf1\{T_m=DRIVE\}\ [\mathrm{min}],\quad E=D_{rec}-D_{phys}.
$$

j는 30초 틱, a_j는 해당 틱에 실제로 지속된 활동, m은 달력 분, T_m은 명시한 장비 프로파일로 산출한 기록 분류, E는 분 단위 기록 차이다. 실제 부분틱 이벤트가 있으면 a_j 단일 활동 가정 대신 초 단위 시작/종료 시간으로 적분한다. [합성] 이전·다음 분 모두 운전으로 기록되지 않는 독립 분에서 WORK 30초 뒤 DRIVE 30초이면 동률의 마지막 활동으로 1분 DRIVE 기록, 순서를 바꾸면 WORK 기록으로 기대된다(다른 보정 규칙이 적용되지 않는다는 조건). 동일 물리 0.5분이지만 E는 +0.5 또는 −0.5분이 된다. 기록을 단순히 두 틱으로 풀어놓으면 원래 시간순서를 복원할 수 없다. 법적 운전시간은 법령과 기록 규칙을 적용하는 별도 감사 개념이며 D_phys가 그것을 언제나 대체한다는 의미는 아니다. 근거: 위 Annex IC 및 Guidance Note 4.

[미확인] 실제 Leipzig 밀크런의 30초 원본 활동과 현대 타코그래프 자료를 대조해 분당 오차의 방향·분포·구간을 검증한 공개 데이터: not found.

### 2.5 규제 예외를 정상 최적화의 자유도에 넣는 오류

[공식] Commission Mobility Package I Q&A, Article 12, https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en . 예상 밖 사정으로 안전한 정차지에 도달해야 하거나 특정 조건에서 거주지/고용주 운영센터의 주간휴식에 도달해야 하는 예외가 존재한다. 후자의 1~2시간 예외에는 해당 목적·휴게·보상 등 별도 요건이 있으며 일일휴식 길이 자체를 줄일 수 있다는 뜻이 아니다. Q&A는 일반적인 4.5시간 휴게 규칙을 해당 귀가 예외로 생략할 수 없다고 설명한다. 따라서 예외시간을 평시 운송 용량의 반복 가능한 가산량으로 쓰면 안 된다.

[제안] regularFeasible과 documentedExceptionalEvent를 서로 다른 필드에 둔다. 정상 배차 후보에서 예외를 기본 허용하지 않는다. 실행 중 예상하지 못한 사건에 대해서도 법적 예외의 실제 조건·근거를 별도로 기록하고, 불충분한 근거는 UNKNOWN으로 보내며 그 결과를 일반 준수 승인으로 둔갑시키지 않는다. 참고: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ Art.12 ; 위 Q&A. 국가별 실제 적용 사례별 정확한 승인 비율: not found.

## 3. (c) 정량적 반대 증거 — 실제로 측정한 것은 무엇인가

### 3.1 EU 집행 결과: 위반 검출이 곧 위반 확률이 아니다

[공식/관측] European Commission (2024-09-13), COM(2024) 405 final, 32nd report, 2021–2022 시행 결과. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 ; 부속 SWD(2024) 215 final, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024SC0215 .

| 관측치 | 2019–2020 | 2021–2022 | 분모/해석 |
|---|---:|---:|---|
| 전체 검출 위반 | 약 225만 | 약 303만 | 신고된 위반 건수, 고유 기사 수 아님 |
| 전체 검출률 | 2.1 | 2.7 | 검사한 근로일 100일당 위반 건수 |
| 도로변 검출률 | 1.82 | 2.11 | 도로변 검사 근로일 100일당 |
| 사업장 검출률 | 2.59 | 3.81 | 사업장 검사 근로일 100일당 |
| 휴게 위반의 비중 | 19% | 18% | 해당 기간 전체 검출 위반 중 비중 |
| 휴식 위반의 비중 | 23% | 19% | 해당 기간 전체 검출 위반 중 비중 |
| 운전시간 기록 위반 비중 | 26% | 27% | 해당 기간 전체 검출 위반 중 비중 |

출처: 위 COM 문서 §2 및 Figure 3–4, 같은 문서 ALL 판 https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A52024DC0405 . SWD는 장비 오작동·기록 조작/오용이 도로변 검출 항목에 포함됨을 보여 준다. 독립적인 자료 접근에서 원문 직접 열기는 cache miss였으므로 수치는 EUR-Lex 원문 검색에 노출된 본문을 사용했다. 더 최신 보고서의 동일 표 직접 확인: not found.

$$
r_{check}=100N_{offences}/N_{checked\ days}.
$$

N_offences는 검출 위반 건수, N_checked days는 조사된 근로일 수, r_check 단위는 건/100일이다. 한 근로일에 여러 위반이 가능하므로 이를 고유 기사 위반확률로 해석할 수 없다. 또한 EU는 사업자의 위험 등급에 따라 점검을 강화한다. https://transport.ec.europa.eu/transport-modes/road/social-provisions/enforcement_en . 점검 방식·대상 선정·검사일의 차이가 있다. 위반률 2.7%를 지역판의 매 운행별 불법 확률로 설정하거나, 위반 건수 증가를 HOS 용량 손실 증가율로 읽는 것은 분모 오류다.

### 3.2 도크 시간의 잘못된 분류가 HOS 효과를 가짜로 만든다

[관측/실패] U.S. DOT Office of Inspector General, 2018-01-31, ST2018019, *Estimates Show Commercial Driver Detention Increases Crash Risks and Costs, but Current Data Limit Further Analysis*. https://www1.oig.dot.gov/library-item/36237 . 계약상 허용된 시간을 넘긴 경우만 지연으로 세는 관행과 전자 자료에서 정상 상하역과 지연을 구분하기 어려운 문제를 지적한다. 미국 for-hire truckload 부문의 기사 연간 수입 손실 추정은 11억~13억 달러, 운송사 순수입 손실 추정은 2억5060만~3억0290만 달러였고 평균 체류 15분 증가와 기대 사고율 6.2% 상대 증가의 관련성을 추정했다. 이들은 HOS-only 인과효과가 아니며 보고서 스스로 자료의 정확성·대표성 한계를 명시한다.

[관측/공식] FMCSA, *Impact of Driver Detention Time on Safety and Operations*, 2025-10-03 갱신, https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations . 2014년 연구를 인용하여 약 10회 정차 중 1회에서 지연이 있었고 계약상 2시간 기준 초과 평균은 1.4시간(체류 합계 3.4시간)이며 중형 운송사의 지연 경험 정차 비율 19%, 대형 9%라고 보고한다. 하지만 이전 연구에서는 정상 작업시간과 작업 개시 지연을 실제로 분해하지 못했다고 명시한다. 2025년 페이지는 개선 연구의 목표도 설명하며 최종 분석 결과 자체는 아니다.

[제안/식별 한계] 각 도크 방문 i의 관측 체류시간을 다음처럼 분해한다(분 단위).

$$
T_i^{dwell}=T_i^{work}+T_i^{avail}+T_i^{eligible}+T_i^{unknown}.
$$

서로 배타적인 실제 시간 분류다. 기사 감독·작업이 포함되면 work, 조건부 대기이면 avail, 회복 전용 적격 휴게/휴식이면 eligible, 자료 부족이면 unknown으로 기록한다. 차량이 서 있더라도 기사 활동이 다른 장소에서 이뤄질 수 있으므로 기사 ID와 연결한다. 근거: https://eur-lex.europa.eu/eli/dir/2002/0015/oj Art.3 ; https://www1.oig.dot.gov/library-item/36237 .

$$
\Delta T_{added}=|B\setminus W_0|,\quad 0\le \Delta T_{added}\le |B|
$$

B는 해당 고정 일정에 삽입된 휴게의 시간 집합, W_0는 동일 자원·위치에서 원래 존재했고 실제로 휴게가 가능한 유휴 시간의 집합, |·|는 분 단위 길이이다. 일정 이동과 후속 교호작용을 무시한 국소 추가시간 정의다. 단순 겹침이 실제 출발 가능성을 보장하지는 않는다. 45분 적격 휴게가 원래 적격 대기 45분에 완전히 들어가면 직접 추가시간 0분, 그 대기가 전부 작업이면 45분이라는 구성 반례다. 실제 TAKT 대기의 분류별 비율과 손실 추정: not found.

### 3.3 주차장 부족: '시간만 충분' 가정은 성립하지 않을 수 있다

[공식/연구] European Commission DG MOVE (2025), *Study on the availability of suitable rest facilities for professional drivers and of secured parking facilities, as well as on the development of safe and secure parking facilities in the EU*, final report, DOI https://doi.org/10.2832/7101639 ; 공식 배포 https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 ; 공식 발표 https://transport.ec.europa.eu/news-events/news/more-safe-and-secure-parking-professional-drivers-needed-eu-study-reveals-2025-04-11_en . 후속 Commission report COM(2025)703 final (2025-11-21), https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52025DC0703 .

| 수치 | 의미 | 전이 금지 조건 |
|---|---|---|
| 390,057면 | 인증된 SSPA로 전체 추정 수요를 충족할 경우 현재 공급 격차 | 일반 주차장이 그만큼 부족하다는 뜻이 아님 |
| 약 395,000면 | 장거리 화물 운행을 기반으로 추정한 총 야간 주차 수요 규모 | 지역 공장 도크 수요의 분모로 사용 불가 |
| 483,000면 | 2040년 예상 인증 시설 격차 | 실제 현재 만차 횟수 아님 |

출처: 위 Commission report 및 2025년 공식 연구·발표. Germany는 격차가 큰 국가 가운데 하나로 보고된다. 하지만 이 집계는 인증된 안전·보안 주차장에 관한 추정이며, 모든 합법적 일반 휴게 장소나 Leipzig의 실제 빈자리 확률을 뜻하지 않는다. EU 출판 메타데이터는 필요성 인식과 인증 주차장 이용 의사가 동일한지 추가 검토가 필요하다고 명시한다. 따라서 인증 주차 격차 비율을 각 정차지의 확률로 넣으면 오용이다. 실제 동시 수요·장소별 입출차·가용 시간의 공동 로그: not found.

[제안] 위치 v의 시간별 공간 K_v(t), 점유 차량 수 O_v(t), 적법성·시설 요건 E_v^r(t)∈{0,1}를 두고 다음 조건으로 적격 휴식지까지 도달 가능성을 재평가한다.

$$
\exists v:\quad \tau_{uv}\le C_d,\quad O_v(t+\tau_{uv})<K_v(t+\tau_{uv}),\quad E_v^r(t+\tau_{uv})=1.
$$

u는 현재 위치, τ_uv는 예상 운전분, C_d는 남은 연속·일일·주간 운전분 중 현재 필요한 제한의 최소값, r은 휴식의 종류다. 식은 도착 시점의 필요조건일 뿐이며 실제 예약, 휴식 전체 기간의 자리, 일일휴식 완료기한, 안전한 경로와 주간휴식의 숙박 요건까지 점검해야 충분조건에 가까워진다. 이 식과 K 값은 자체 설계다. 근거: https://doi.org/10.2832/7101639 ; https://transport.ec.europa.eu/transport-modes/road/mobility-package-i/driving-rest-times_en .

### 3.4 상충 증거: 시간 규제 감시 강화의 첫 효과와 최종 효과

[관측/긍정 비교군] Jeffrey S. Hickman, Feng Guo, Matthew C. Camden, Naomi J. Dunn, Richard J. Hanowski (2017), *An observational study of the safety benefits of electronic logging devices using carrier-collected data*, Traffic Injury Prevention 18(3), 312–317, https://doi.org/10.1080/15389588.2016.1201201 ; https://pubmed.ncbi.nlm.nih.gov/27322359/ . 미국 중·대형 운송사 11곳 자료에서 ELD 장착 차량은 비장착 차량과 비교하여 여러 변수를 통제한 총 사고율 11.7%, 예방 가능 사고율 5.1%, 운전 관련 HOS 위반율 53%, 비운전 관련 HOS 위반율 49%의 상대 감소를 보고했다. 저자들은 표본이 대형 영업용 운송사에 치우쳐 전체 산업을 대표하지 않을 수 있다고 밝혔다. 이 값들은 상대율 변화이지 퍼센트포인트나 운송량 감소가 아니다.

[상충/무효 결과] Alex Scott, Andrew Balthrop, Jason W. Miller (2021, 온라인 2020), *Unintended responses to IT-enabled monitoring: The case of the electronic logging device mandate*, Journal of Operations Management 67(2), 152–181. https://doi.org/10.1002/joom.1110 ; 앞선 공개 작업논문(2019) https://papers.ssrn.com/sol3/Delivery.cfm/SSRN_ID3314308_code2793854.pdf?abstractid=3314308&mirid=1 . 미국 ELD 의무화 전후의 검사·사고 자료와 이중차분을 이용하여 시간 규칙 위반 감소는 확인했지만, 기존 ELD 보급이 상대적으로 적었던 소규모 회사에서 다른 위험 운전행동이 늘어난 정황을 보고했고 대기업 대비 사고 건수가 감소했다는 근거는 얻지 못했다(증가 가능성도 제시). 2017년 의무화 시점을 활용한 작업논문은 2017-01-01~2018-09-01 자료를 명시한다. 두 연구는 다른 표본·처치·결과 분모를 사용하므로 동일 실험의 직접 재현 실패로 부를 수 없다. Scott 등의 최종 표별 계수·표준오차는 이번에 직접 열람하지 못해 not found(출판사 403, 공식 초록과 작업논문 초록 확인).

[방법/자체 설명 수식] 이중차분의 단순 형태는 다음과 같다. 원 논문의 모든 회귀식과 가중치를 전재한 것이 아니다.

$$
\widehat\delta=(\bar Y_{S,post}-\bar Y_{S,pre})-(\bar Y_{L,post}-\bar Y_{L,pre}).
$$

S,L은 의무화에 더 많이/덜 영향을 받는 운송사 집단, pre/post는 규제 전후, Y는 검사당 위반율 또는 일정 노출 단위당 사고율(혹은 원 연구가 사용한 사고 건수)이며 δ의 단위는 Y와 같다. 인과 해석은 평행 추세와 동시기 다른 차별 충격·집단 구성 변화·노출 변화에 관한 가정을 필요로 한다. 주행거리 노출이 없는 건수 비교와 거리당 사고율 비교를 동일시하면 안 된다. 해당 연구의 근거: https://doi.org/10.1002/joom.1110 ; https://doi.org/10.1080/15389588.2016.1201201 .

TAKT에서는 차량 속도와 안전계수를 규제 준수율의 함수로 임의 변경하지 말고, 물리 속도 상한과 안전 관련 하드 가드를 독립시킨다. 게임에서 HOS를 켠 팔만 속도를 올리거나 서비스시간을 줄이면 정책 효과가 혼재한다. 법적 위반 감소, 납품량, 안전 proxy, 운전자 노동시간, 기사·차량 비용을 별도 보고한다. **반대 증거는 규제를 해제할 근거가 아니라 단일 KPI를 최적화하는 방식의 실패 근거다.** EU 지역 제조 물류에서 이러한 위험 행동 대체 효과의 정량 추정치: not found.

## 4. 용량 손실의 수학적 반례 — 하나의 감산율은 식별되지 않는다

이 절은 외부 실측이 아닌 명시 조건의 산술·최적화 반례이다. 모든 시간은 분, 모든 화물 수량은 개로 가정한다. HOS 기준 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 기존 대기와 실제 작업 구분의 근거: https://www1.oig.dot.gov/library-item/36237 ; 경로 간 의존성 근거: https://doi.org/10.1016/j.ejor.2021.06.019 .

### 4.1 최적 해와 운영 정책의 결과는 다르다

[반례/증명] 동일 차량·기사·수요·외생 조건·목표에서, HOS 제약을 제외한 가능 일정 집합 X_0가 적격 휴게를 자발적으로 선택할 수도 있도록 정의하자. HOS를 추가한 집합 X_H는 X_0의 부분집합이다. Q(x)는 동일 관측 종료 시각까지의 완료 또는 정시 완료 물량이다.

$$
X_H\subseteq X_0\Longrightarrow Q_H^*=\max_{x\in X_H}Q(x)\le\max_{x\in X_0}Q(x)=Q_0^*.
$$

따라서 동일 목표의 진정한 최적 해를 비교할 때 규제 추가가 용량을 늘렸다는 주장은 모순이다. 단 X_H가 공집합이면 미이행 허용 등 비교 가능한 동일 문제를 정하거나 결과를 infeasible로 기록해야 한다. 실제 휴식이 기사 생산성·고장·안전 등에 영향을 주는 동적 모형에서는 규제 스위치로 물리 모형까지 변하는 경우 위의 집합 관계를 다시 확인한다.

반대로 동일한 온라인 탐욕 정책 π에 규제 필터를 덧붙인 두 팔은 최적해를 비교하는 것이 아니다. Q_H^π>Q_0^π가 관측될 수 있다. 이는 규제가 물리 용량을 늘렸다는 뜻이 아니라 정책이 다른 일정을 선택한 효과다.

### 4.2 손실 0%, 100%, 음수의 구성 반례

| 합성 사례 | 비교 조건과 결과 | 손실률 L=1−Q_H/Q_0 |
|---|---|---:|
| 여유 충분 | 하루 중 120분 운전만 필요한 단일 작업, 기사 초기 카운터 0, 적격 정규휴식 확보, 납기 충분. 두 팔 모두 10개 완료 | 0% |
| 기존 휴게 중첩 | 직전 운전 270분, 현재 적격 자유 대기 45분이 원래 시간창에 포함, 이후 10분 운전 및 10개 완료. 두 팔 동일 | 0% |
| 납기 절벽 | t=0에 c=270분, 적격 휴게지에 있으며 남은 10분 운전 후 납품. 종료 H=30분, 기사 교대 없음. 비규제 팔 10개 완료, 규제 팔은 45분 휴게 후 출발 가능하므로 0개 | 100% |
| 온라인 FIFO 반례 | c=270분, t=0에 60분짜리 A(1개, 납기 60), t=1에 5분짜리 B(10개, 납기 60)가 공개됨. t=0 기사/차량은 휴게 가능 장소, 적재 및 다른 제약 충족. 비선점 FIFO는 비규제 팔에서 A를 즉시 시작해 t=60에 1개 완료. 규제 팔은 A의 납기 내 합법 일정이 없어 거절하고 t=0~45 휴게 후 B를 수행해 t=50에 10개 완료. H=60. | −900% (물량 기준) |

마지막 행에서 Q_0=1, Q_H=10이므로 L=1−10/1=−9다. 작업 건수는 각각 1건이라 변화 0%, 물량 기준은 −900% 손실(즉 900% 상대 증가)이다. B의 미래 존재는 어느 팔도 t=0에 알지 못하며 규제 팔은 현재 한도 때문에 휴게를 시작한다. 비규제 팔도 선택적으로 기다릴 수 있는 최적 정책이라면 B를 완료할 수 있으므로 앞 절의 최적해 단조성과 모순되지 않는다. 합성 예에서는 기사 1명, 트랙터 1대, 트레일러 1대, 이동 중 선점 없음, 시간창은 하드, 적재·작업시간은 포함되거나 0으로 고정, 다른 법적 기한 여유 및 이후 적격 휴식 확보를 가정한다. 비규제 팔은 오직 격리된 연구용 반사실이며 실차에 배포하지 않는다. 숫자들은 법정 270/45분 이외에는 전부 임의 구성 입력값이고 실측 범위가 아니다.

이 구성은 어떤 평균 감산율도 모든 사례를 맞출 수 없다는 반례이지 지역망에서 0~100% 감소 또는 −900% 손실이 관측됐다는 주장이 아니다. 지역판의 실제 범위·신뢰구간: not found.

### 4.3 추가 차량 수와 실제 물량은 환산할 수 없다

[제안] 기존 연구의 차량 수 증가는 일정 최적화의 결과이며 기사·차량·트레일러 수를 동일하게 늘리는 경우가 많다. 우리 판의 목표 Q_target에서 최소 자원 조합은 하나의 차량 개수로 정의되지 않는다.

$$
\mathcal P=\{(n_d,n_k,n_h):Q(n_d,n_k,n_h)\ge Q_{target}\},\quad
\min_{n\in\mathcal P}(c_dn_d+c_kn_k+c_hn_h).
$$

n_d,n_k,n_h는 등록 기사/트랙터/트레일러 수, c는 동일 기간의 자원별 비용(통화/자원), Q는 동일 기간·동일 납기 조건의 완료량이다. 비용을 정하지 못한 경우 파레토 최소 조합을 보고한다. 기사 한 명 추가가 차량 한 대 추가와 같지 않다. 모델 근거: https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 .

[제안] 고정 수량에서 HOS 손실 원인을 분석할 때 규제 g와 자원 추가 x의 상호작용을 기록한다.

$$
I_{g,x}=Q_{1,1}-Q_{1,0}-Q_{0,1}+Q_{0,0}.
$$

g=1은 HOS ON, g=0은 연구용 OFF, x=1은 동일한 종류의 자원 한 단위 추가, x=0은 기존 보유량. I는 개/관측 기간이며 양수면 HOS 때문에 추가 자원의 한계 효과가 더 커진 조건이다. 기사, 트랙터, 트레일러, 도크를 각각 x로 바꿔 실행한다. 실측 한계 생산량 및 이 교호작용의 실제 추정치: not found.

## 5. (d) 실패를 검증할 수 있는 공개 자료와 재현 한계

다음은 일반 보고서에 없는 자료·오용 확인에 유용한 추가 자료다. 공개 열람과 재배포·상업 사용권은 구분한다.

| 자료 | 무엇을 검증할 수 있는가 | 이용조건과 검증할 수 없는 것 |
|---|---|---|
| Commission C(2011) 3759, https://transport.ec.europa.eu/system/files/2016-09/2011_3759_en.pdf | 불충분 휴식의 감사상 일일운전 집계 경계 | 공개 법적 자료. 별도 코드/데이터셋 없음; 국가별 현재 해석 전부 not found |
| Commission Guidance Note 4, https://transport.ec.europa.eu/document/download/5613a31e-9eda-41c9-bac5-13fb931c303c_en?filename=guidance_4_en.pdf | 다정차 기기의 역사적 측정 차이와 한정된 집행 고려 | 공개 PDF. 최신 장비의 실제 주행쌍 데이터 아님 |
| COM(2024)405 및 SWD(2024)215, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024SC0215 | 국가별 집행·검출률, 기록 오류 분류 | 공개 집계. 검사 선택과 개인 이력을 복원할 수 없음. 검사 원시 행 및 허가 조건 not found |
| EU 주차시설 2025 최종 연구, https://doi.org/10.2832/7101639 ; https://op.europa.eu/en/publication-detail/-/publication/42b15ca1-1680-11f0-b1a3-01aa75ed71a1 | 공급 격차의 분모, 시설 조건과 지역 차이 | 공개 보고서. Leipzig 장소별 실제 가용성 로그, 원시 설문 재배포 조건 not found |
| Sartori 등의 논문 두 편, https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 ; https://cssartori.github.io/projects/project-3/ | 경로 간 동기화에 대한 선행 방법의 제한 | 후속 논문은 출판사에서 OA로 표시, 저자 설명은 공개. 해당 연구의 전체 실험 입력·소스·명시적 소프트웨어 라이선스 직접 확인 not found |
| OR-Tools 공식 예제 및 문제 보고, https://github.com/google/or-tools/blob/stable/ortools/routing/samples/cvrptw_with_breaks.cc ; https://github.com/google/or-tools/issues/2213 | 선택적 휴게, 주문 누락, 사용자 혼동을 재현할 회귀 시험 | 소프트웨어 Apache-2.0(https://github.com/google/or-tools). 현재 코드에서 실제 오류 재실행 미실시. stable은 이동하는 참조이므로 커밋 SHA 고정 필요 |
| traconiq/tachoparser, https://github.com/traconiq/tachoparser | 디지털/스마트 타코그래프 VU 및 기사 카드 자료 디코딩, 서명 검증 기능 | GitHub 표시 AGPL-3.0, https://github.com/traconiq/tachoparser/blob/main/LICENSE.md . 코드 통합 전 라이선스 검토. 저장소의 test/data 폴더 확인, 실제 샘플 행·재배포 권리·현행 법규 판정 전체 구현 not found. 파서는 오라클이 아니다 |
| FMCSA MCMIS, https://www.fmcsa.dot.gov/registration/fmcsa-data-dissemination-program ; 검사 https://data.transportation.gov/Trucking-and-Motorcoaches/Vehicle-Inspection-File/fx4q-ay7w ; 사고 https://data.transportation.gov/Trucking-and-Motorcoaches/Crash-File/aayw-vxb3/about_data | 미국의 검사와 사고 집계, 검사당 위반 분모 및 반복 보고 레코드 처리 | public 접근, 포털의 사고 데이터 라이선스 메타데이터는 unknown-license로 표시된 버전이 있음(https://data.transportation.gov/Trucking-and-Motorcoaches/Crash-File/aayw-vxb3). 개인 기사 정보는 제한. 동일 사고의 복수 차량 레코드 가능. EU HOS 승인 데이터, 도크/화물 공동 추적 아님 |
| 미국 DOT OIG 및 FMCSA 도크 연구, https://www1.oig.dot.gov/library-item/36237 ; https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations | 정상 작업과 대기 혼동, 표본 편향 | 공개 보고서/과제 소개. 원본 기사별 활동과 화물 연결 데이터 및 라이선스 not found |

자료 조사 방법과 제한: GitHub 플러그인으로 선행 문서를 읽고 일반 웹 검색으로 자료의 기관·논문·저자 페이지·소스·공식 보고를 확인했다. EU 일부 EUR-Lex 직접 열기는 cache miss, Wiley는 403, ScienceDirect·KU Leuven 일부는 직접 열기 실패, PubMed 직접 열기는 reCAPTCHA였다. 해당 자료는 검색으로 제공된 원문 본문/초록, 저자 홈페이지나 정부의 공식 요약에서 확인된 범위만 인용했다. C(2011)3759와 Guidance Note 4 PDF의 텍스트는 직접 열었으나 스크린샷 조회는 cache miss였다. 모든 원자료의 해시·버전·다운로드·실제 실행은 not found. 공식 보고서의 원문 범위 밖 세부 수치와 연구 원자료에 대한 독립 재현을 주장하지 않는다. 직접적인 동종 연구의 실패 재현 논문, 공개 철회 사례 및 현대 EU 전체 규제의 표준 구현 간 블라인드 비교: not found. 관측 연구의 상충과 저자가 보고한 적용 한계를 독립 재현 실패라고 과장하지 않는다.

## 6. (e) TAKT에서 재현 가능한 반증 시험

### 6.1 실험 팔 — 현재 구현과 참조 모델을 혼동하지 않기

[제안] 아래는 실험 계약이다. 테스트 코드 실행 결과나 산업 표준 허용차는 아니다. 현재 기본판의 구체적 소스 경로·호출 API는 이번 미확인. 법령의 참조: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 경로 의존성: https://doi.org/10.1016/j.ejor.2021.06.019 ; 기록·도크 분류: https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng ; https://www1.oig.dot.gov/library-item/36237 .

| 팔 | 변경 사항 | 평가 목적 |
|---|---|---|
| B0 | 실제 현재 사용 중인 기준판 그대로 봉인 | 퇴행 검출, 현재 구현 추정 금지 |
| B1 | HOS OFF, 다른 물리/근로·운행조건 고정. 어떤 추가 휴식도 선택 가능하도록 하고 필터만 분리 | 시뮬레이터 내부 반사실 비교; 운영·실차에는 사용 금지 |
| B2 | 기본 EU 기사별 시간·활동 모델 + 개별 경로 오라클 | B0의 단순 규칙/활동 분류 오류 식별 |
| B3 | B2 + 기사·트레일러·도크 및 인계 공동 일정, 현실적 휴게 가용성 | 개별 합법과 결합 합법의 차이 |
| B4 | B3 + 과거 이력 불명·관측오차·동적 도크 지연, 제한시간 후 안전한 UNKNOWN | 강건성 및 예측 오류 |
| B5 | B3와 같은 조건에서 기사만 +1 / 트랙터만 +1 / 트레일러만 +1 / 도크만 +1, 각각 별도 실행 | 손실의 자원별 한계와 상호작용 |

B1에서 운전자 안전·기본 근무표와 HOS 외 물리 제약을 제거하지 않는다. 어떤 제한을 제거했는지 rule mask로 저장한다. B3에서 추가된 가용성·인계의 물리 제약을 B1에도 동일하게 적용한 짝을 별도로 만들어야 HOS-only 비교가 성립한다. B2→B3의 차이는 오라클 개선/환경 제약 변경이므로 그대로 HOS-only 효과라고 부르지 않는다. 고정 경로 재생(스케줄 변화만)과 자유 재배차(정책 적응 포함)를 각각 실행한다.

### 6.2 합성 기준 및 보류 사례 (정답은 실행 전에 봉인)

아래 입력은 전부 자체 구성이다. 단일 일반 화물 운전자 및 실제 법령에 따른 다른 제약의 충분한 여유를 가정하고, 각 사례에 필요한 사전 기사 이력은 정합하게 생성한다. 시험은 분으로 표시하고 런타임에서는 1분=2틱으로 전환한다. 명시적으로 실제 이벤트 발생시각의 분·초를 보존한다. T01–T04로 개발하고 H01–H08은 구현 결정 후 확인한다. 보고서에 기대값을 공개했으므로 동일 개발자가 이미 학습했을 수 있다. 엄격한 독립 검증은 다른 검증자가 사례 변형을 봉인해야 한다.

| ID | 입력 | 예상 결과 / 실패 판정 | 근거 |
|---|---|---|---|
| T01 | A 경로 최조 도착 270, 하역 15, B의 수거 시작 상한 280, τ=0 | 독립 A/B는 각각 가능하지만 공동 일정 불가. 전체 승인하면 실패 | https://doi.org/10.1016/j.ejor.2021.06.019 |
| T02 | 실제 운전 30초와 기타 근로 30초를 한 분 내에 순서를 바꿔 기록, 양옆 분 운전 기록 없음 | 물리 운전량 동일, 해당 기록 분류는 동률의 마지막 활동에 따라 다름. 실제 활동 타임라인 보존 | https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng |
| T03 | c=270분, 45분 도크 체류를 (i) 완전히 자유로운 회복, (ii) 하역 감독 근로로 분리 | (i) 적격이면 추가 운전 가능, (ii) 적격 휴게 없이 추가 운전 금지 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://www1.oig.dot.gov/library-item/36237 |
| T04 | 앞선 4.2의 납기 절벽 및 여유 사례 | HOS-only 물량 손실 각각 100%, 0%. 고정 계수로 모두 맞출 수 없음 | 같은 법령, 자체 산술 |
| H01 | 두 경로의 공동 작업 시작 차이 0분 필수. A는 [0,10]분, B는 [11,20]분 시작 가능 | 두 경로 각각 가능, 공동 불가. 최소 간격만 검증하면 놓치는 반례 | https://doi.org/10.1016/j.ejtl.2022.100092 |
| H02 | A,B 모두 10분 작업, 같은 도크 K=1, 두 작업의 시작 시간창 [0,0] | 공동 불가. K=2인 대조는 가능(다른 제약 동일) | https://doi.org/10.1016/j.ejtl.2022.100092 ; 자체 도크 모델 |
| H03 | 실제 7시간 단독 휴식 후 감사용 집계 재생, 해당 휴식 외에 적격 일일휴식 없음 | 감사 경계 허용과 휴식 위반을 동시 기록. 배차가 그 7시간을 적격 일일휴식으로 생성하면 기각 | https://transport.ec.europa.eu/system/files/2016-09/2011_3759_en.pdf |
| H04 | c=260분, 다음 적격 장소 P까지 10분, 다른 적격 위치 없음, P의 K=1/O=1 상태가 해당 기한 내 계속됨, 현재 위치 휴게 불가 | 계획상 잔여 운전량은 도달에 충분하나 적격 휴게 장소 이용 불가. 가용성 없는 명목 계획으로 승인 금지. 현재 위치에서 합법적으로 가능한 대안이 없다면 재배차/실패로 분류 | https://doi.org/10.2832/7101639 |
| H05 | 트레일러 h에 화물 10개, 기사는 휴게 중, 다른 적법한 기사가 다른 트랙터로 인계받아 움직이는 경우와 인계 이벤트 없는 경우 | 전자만 이동 가능, 이전 기사의 법정 기록·화물 ID 유지. 후자 위치 변경은 실패 | https://doi.org/10.1016/j.ejor.2021.06.019 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| H06 | 4.2 FIFO 반례를 시간창·화물 단위 그대로 재생 | 같은 외생 주문 입력에서 Q_H^π=10, Q_0^π=1; 건수 각각 1. 최적해 비교와 정책 결과를 구별 | 자체 계산, https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| H07 | 현재 기사 이력 파일에서 직전 주 운전량과 휴게 분류가 누락. 정합한 이력 A는 가능, B는 두 주 90시간 상한 근접으로 불가하도록 채움 | 누락 상태에서는 확정 FEASIBLE 금지, UNKNOWN/모든 가능한 이력에 대해 안전한 보수적 실행만 허용 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| H08 | 선택적 휴게와 주문 누락 벌점이 있는 솔버의 반환해에서 고객 한 곳이 누락되거나 휴게가 unperformed | 법정 활동 및 실제 누락을 검사하지 않은 전체 서비스 성공 표시는 실패 | https://github.com/google/or-tools/blob/stable/ortools/routing/samples/cvrptw_with_breaks.cc |

H04는 시설 만차가 실제 도로에서 위반을 정당화한다는 뜻이 아니다. 안전하게 정차할 수 없는 계획 자체를 사전에 거부해야 한다. 실제 예외 처리와 정상 최적화는 분리한다. H05의 물리 적재 조건은 합성에서 모두 만족한다고 고정한 상태이며, 별도 과적·축하중·화물 고정 시험은 유지한다. 현장 실측 반례 파일: not found.

### 6.3 독립 검증기: 작은 공동 일정은 전수 탐색으로 대조

다음은 설계용 의사코드. 법적 상태 전이, 정차시설, 정차별 물리 적재를 서로 독립된 검증기로 구현하고 생산용 탐색의 가지치기 함수를 재사용하지 않는 것이 목표다.

    test(input, profile, horizon):
        truth = enumerate_all_joint_event_schedules(
            input, profile, horizon,
            no_heuristic_pruning=True)
        actual = production_dispatch(input, profile)
        if actual.status == FEASIBLE:
            audit = independently_replay(actual.witness, input, profile)
            assert audit.legal
            assert audit.physical_load_ok_after_every_operation
            assert audit.all_transfers_synchronized
            assert audit.required_orders_served_or_explicitly_unserved
        if truth.exists and actual.status == INFEASIBLE:
            record_false_infeasible()
        if not truth.exists and actual.status == FEASIBLE:
            record_false_feasible()
        if actual.status == UNKNOWN:
            record_timeout_or_missing_information()
        record(physical_time, recorded_time, legal_audit_time)
        record_driver_tractor_trailer_freight_ledgers_separately()

전수 탐색은 유한 시간격자와 유한 노드·활동 공간의 작은 사례에 한한다. 합법적으로 관측 구간을 종료하기 위한 후속 휴식/채무의 조건도 입력에 포함한다. 완전탐색 시간 제한 도달 시에는 truth 자체도 UNKNOWN이지 불가능 증명이 아니다. 방법적 근거: https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/enforcement_en .

### 6.4 외부 사례와 내부 판의 독립 보류

[제안] 다음 세 층을 따로 수행한다. (1) 위 결정적 fixture, (2) Sartori 계열 사례 파일을 실제 확보할 수 있을 때 저자 버전·라이선스·해시를 고정하고 단일 선후 제약과 복합 동기화 사례를 분리, (3) Leipzig 개발판과 다른 지역판의 보류 실험. 해당 논문의 전체 입력 ZIP과 코드 라이선스 확보 여부: not found. 외부 benchmark 재현이 불가능해도 그 사실을 숨기거나 합성 사례를 원 논문 benchmark라고 명명하지 않는다. 근거: https://cssartori.github.io/projects/project-3/ ; https://doi.org/10.1016/j.ejtl.2022.100092 .

프로젝트의 24,780틱은 206.5시간이며 약 8.604일이다(내부 브리프 L6와 산술; 공개 URL not found). 이는 연속 두 법정 주의 90시간 상한, 주간 휴식 보상기한, 수개월 평균 근로시간을 모두 직접 관찰하기에 부족할 수 있다. 시작 이력(직전 주 및 적격 휴식·보상), 종료 후 의무, 장기 연속 판을 별도 입력한다. 예를 들어 개발에서 휴게 중첩이 적은 판을 사용하고 보류에는 적격 휴게 가능한 도크 대기가 많은 판, 교대 제한 판, 주간 카운터가 높은 판을 분리한다. 법적 근거: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj . 이력이 모두 0인 상태에서 매 판을 리셋하면 실제 장기 운행 조건과 다르다.

제안 시드: 개발 3101–3115, 보류 4101–4130. 이는 검정력 계산으로 확정한 표준 숫자가 아닌 초기 설계값이다. 다른 조사 팔과 충돌하면 소유자 승인 아래 번호를 변경한다. 공통 난수는 주문/고장/도크/이동 외생 사건 ID에 결합해 정책에 따라 호출 횟수가 달라져도 외생 사건이 바뀌지 않도록 한다. 동일 난수열 초기화만으로는 같은 외생 상황이 보장되지 않을 수 있으므로 실제 이벤트 해시를 비교한다.

### 6.5 평가 분모, 반증 기준, 결과 공개

[제안] 아래 수식은 자체 평가 정의이며 위 논문들의 결과가 아니다.

$$
\mathrm{FP}=\frac{n(\widehat F=1,F^*=0)}{n(F^*=0)},\quad
\mathrm{FN}=\frac{n(\widehat F=0,F^*=1)}{n(F^*=1)},\quad
U=\frac{n(\widehat F=UNKNOWN)}{n_{all}}.
$$

F*는 작은 독립 오라클의 확정 정답, F-hat은 운영 엔진의 판정, n은 사례 수다. 분모가 0이면 NA. UNKNOWN은 불가라고 기록하지 않고 별도 분모를 유지한다. 합법·물리 위반 승인 건수는 건수 자체도 기록한다.

$$
Q_s^g=\sum_i q_i\mathbf1\{C_i^g\le H\},\quad
L_s=1-Q_s^1/Q_s^0,\quad
\Delta Q_s=Q_s^1-Q_s^0.
$$

s는 시드, g는 HOS ON/OFF, H는 동일 종료틱, C_i는 동일 화물 또는 납품의 인수 완료틱, q_i는 고정 단위(개, kg, 팔레트 중 하나)이다. 부분납품을 허용하면 실제 수량을 수거/납품 이벤트로 집계하고 중복계상하지 않는다. Q_s^0=0이면 L_s는 NA이고 절대 차이는 남긴다. 총량 손실과 정시 손실은 별도 정의한다. 비율의 평균과 총량 비율 1−ΣQ^1/ΣQ^0는 다른 추정량이다.

$$
\overline{\Delta Q}=n^{-1}\sum_s\Delta Q_s,\qquad
SE=\sqrt{\frac{\sum_s(\Delta Q_s-\overline{\Delta Q})^2}{n(n-1)}}.
$$

n은 유효한 짝 수이며 SE 단위는 물량이다. 사전 지정한 쌍대 t 신뢰구간 또는 짝 단위 부트스트랩을 사용하되 보류판·교대조건별 결과와 n을 함께 보고한다. 평균이 0에 가깝거나 신뢰구간이 0을 포함할 때 효과가 없다고 확정하지 않는다. 동등성을 주장하려면 별도 실질 허용차와 동등성 검정이 필요하다(자체 시험 설계).

기사의 휴게가 차량 정지와 중첩되는지 분석하기 위해 (driverId, tractorId, trailerId, freightIds, start/end tick, eligibility, ruleVersion, physical/recorded activity, reason, source) 로그를 분리한다. 동일 시간대에 여러 병목이 발생했을 때 단일 원인별 시간 합을 전체 손실로 더하지 않는다. 병목 원인 집합의 동시 발생과 4.3절의 교호작용을 같이 기록한다.

프로젝트 내부 장부에는 미완료 주문의 지각비용이 빠질 수 있다는 잠정 문제 제기가 있다(00-PROJECT-BRIEF.md L22, 공개 URL not found). 따라서 HOS로 더 많은 주문이 미완료 상태로 남아 비용이 작게 보이는 상황도 검출한다. 기존 장부와 별개로 종료틱 H까지의 경과 지각, 미완료 주문량, 공장 정지틱, 정시 작지 비율을 보고한다. 지각비용 장부는 소유자 승인 없이 바꾸지 않는다.

| 사전 반증 조건 | 판정 |
|---|---|
| 법적/물리 위반 경로를 한 건이라도 FEASIBLE로 반환 | 안전·건전성 주장 기각 |
| 독립 공동 일정이 존재하는데 완전 오라클이 INFEASIBLE로 반환 | 완전성 주장 기각 |
| H01/H02에서 개별 합법을 근거로 전체 합법 승인 | 독립 경로 결합 모델 기각 |
| H03에서 7시간을 정상 적격 휴식으로 인정하거나 과거 위반 소거 | 법적 상태/감사 분리 실패 |
| H04에서 가용성을 무시, 정차별 재평가 없이 예측 실패를 실제 위반으로 전가 | 휴게시설 모형·온라인 승인 실패 |
| H06에서 최적값 단조성과 탐욕 결과를 혼동, 또는 같은 시간대에 고정 감산율을 실제 물량에 강제 | 용량 추정 모형 기각 |
| HOS ON/OFF 사이 외생 이벤트 해시 또는 물리 제약·운영 목적이 의도하지 않게 다름 | 인과 비교 무효 |
| 보류판에서 개발판 고정 감산율의 예측오차가 사전 승인한 허용차를 초과 | 상수 감산 모델 채택 기각 |
| UNKNOWN을 감추거나 휴게 시간, 누락 주문, 화물을 중복계상 | 실험 판정 무효 |
| 출판 논문과 다른 시간창·법령 버전·데이터를 사용하고 동일 논문 수치의 재현을 주장 | 외부 재현 주장 기각 |

절대 허용차·실시간 계산 예산·통계 동등성 한계는 사용자에게 승인받은 기준이 없어 not found. 따라서 0건 위반은 필수지만 그 외 임계값을 산업 표준이라 제시하지 않는다. 실제 B0–B5, T/H 시험 결과와 재현 로그도 not found(설계만 제안). 기존 판의 규칙을 지금 변경하거나 비용 판정 계약을 수정하지 않았다.

## 7. 최종 판정 및 남은 공백

- 확정: 법적 규칙, 행정 집계와 정상 적격 휴식의 차이, 기록 해상도와 활동 분류의 차이, 공식 점검 통계의 분모는 직접 문서에 근거한다. https://transport.ec.europa.eu/system/files/2016-09/2011_3759_en.pdf ; https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 .
- 연구의 적용 한계: 경로 간 시간 의존성이 존재할 때 개별 라벨링 또는 단순 제약의 성능·완전성 보증은 별도이며, 논문 저자가 복합 제약에 대한 기존 라벨 전파 성능 한계를 직접 보고했다. https://cssartori.github.io/projects/project-3/ ; https://doi.org/10.1016/j.ejtl.2022.100092 .
- 상충: 감시와 준수의 관계가 안전·생산성의 단순 인과적 개선을 보증하지 않는다. 관측 ELD 연구와 의무화 이중차분 연구는 표본과 결과가 다르다. https://doi.org/10.1080/15389588.2016.1201201 ; https://doi.org/10.1002/joom.1110 .
- 미확인: 실제 TAKT 코드의 오류, 지역 공장망의 HOS-only 용량 손실 신뢰구간, 기사/차량/트레일러 공동 로그, 시설별 만차 확률, 2026 규칙 전체를 독립 재현한 공개 소프트웨어, 실증적 복수 기관 재현 실패 — not found.
- 권고: 기존 일반 조사에서 제안한 운전자 상태기계는 유지하되, 결합 일정 가능성, 적격 활동의 근거, 기록과 물리 이벤트 구분, 휴식 위치의 이용 가능성, 실제 이력을 가진 독립 오라클을 추가한다. 법적 준수는 강제하되 용량 손실율은 아직 고정하지 않는다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| ID | 바뀌는 설계/판정 | 근거 URL |
|---|---|---|
| Q119-C01 | 개별 기사 합법 판정 뒤 인계·도크·트레일러 공동 일정 검증 추가 | https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 ; https://cssartori.github.io/projects/project-3/ |
| Q119-C02 | 불충분 휴식의 집행상 계산과 정상 운행 허가 분리, 위반 영구 보존 | https://transport.ec.europa.eu/system/files/2016-09/2011_3759_en.pdf ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/enforcement_en |
| Q119-C03 | 실제 틱·기록 분·법적 감사 구분, 다정차 구형기기 예외를 일반 규칙으로 적용 금지 | https://eur-lex.europa.eu/eli/reg_impl/2016/799/2016-05-26/eng ; https://transport.ec.europa.eu/document/download/5613a31e-9eda-41c9-bac5-13fb931c303c_en?filename=guidance_4_en.pdf |
| Q119-C04 | 도크 체류의 활동 증거 저장, 실제 적격 대기와 휴게 중첩 계측 | https://www1.oig.dot.gov/library-item/36237 ; https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations ; https://eur-lex.europa.eu/eli/dir/2002/0015/oj |
| Q119-C05 | 휴식 장소·시간별 수용량을 모형 자원으로 두고 명목 거리만으로 승인 금지 | https://doi.org/10.2832/7101639 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52025DC0703 |
| Q119-C06 | 단속 검출률을 실제 위반확률로 입력하지 않음 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A52024DC0405 ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/enforcement_en |
| Q119-C07 | 준수·안전·물량을 별도 평가하고 속도·근로시간 변화의 혼입 점검 | https://doi.org/10.1002/joom.1110 ; https://doi.org/10.1080/15389588.2016.1201201 |
| Q119-C08 | 범용 솔버의 선택적 휴게·미이행 결과를 독립 검증, UNKNOWN 보존 | https://github.com/google/or-tools/blob/stable/ortools/routing/samples/cvrptw_with_breaks.cc ; https://github.com/google/or-tools/issues/2213 |
| Q119-C09 | 고정 감산율 폐기 가능성을 사전 등록, HOS-only 비교·기사/트랙터/트레일러 한계효과와 보류 사례로 반증 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://doi.org/10.1016/j.ejor.2021.06.019 ; https://doi.org/10.1016/j.ejtl.2022.100092 (수식·합성 사례·시드·판정 계약은 자체 설계, 실제 용량 손실 not found) |
