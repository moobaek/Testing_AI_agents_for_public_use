---
id: R018-webgpt
question_id: R018
domain: requirements-engineering
source: webgpt
title: 품질 속성 시나리오와 측정 기준
origin: 웹 GPT 탐색 scout/20261129-webgpt-requirements-classic.json #18 — 막연한 품질 표현을 측정 환경·단위·분모·허용치가 있는 요구사항으로 구체화한다. (무백 2026-11-29 08:17 "더 쌓고 하나더 요구공학 관련해서도 쌓아 이건 개발 관리쪽에 쓰일 지식이야")
---
# R018 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# R018 연구 보고서 — 품질 속성 시나리오로 모호한 요구를 검증 가능한 요구사항으로 바꾸는 법

조사일: 2026-11-29. 연구 대상: 소규모 AI 에이전트 중심 개발관리 시스템의 요구공학, 지식 그래프, 설계·코드·검증 추적성, 최종 채택 판정.

## 0. 결론과 적용 범위

**채택 권고:** SEI의 Quality Attribute Scenario(QAS, 품질 속성 시나리오)를 요구사항의 필수 형식으로 채택하되, SEI의 여섯 요소에 측정 계약(measurement contract), 이해관계자 목적, 검증 증거, 판정 상태를 추가한다. “빠르다”, “안정적이다”, “유지보수하기 쉽다”, “안전하다”는 발화는 보존하되 그 자체로 구현 및 채택의 기준으로 쓰지 않는다.

핵심은 형용사를 숫자로 치환하는 것이 아니라, **누가 어떤 조건에서 무엇을 일으켰을 때 어느 대상이 어떻게 반응해야 하고, 어떤 관측으로 만족 여부를 반증할 수 있는지** 명시하는 데 있다. SEI의 QAW는 아키텍처가 만들어지기 전 품질 요구를 발견·정제하는 방법이며, ATAM은 아키텍처의 접근법과 위험·절충을 분석한다. ISO/IEC 25010은 품질 분류에, ISO/IEC 25023은 측정 개념에, NASA 요구사항 정의 지침은 검증 가능성과 추적성 검토에 활용한다. 이들은 역할이 서로 다르다. 출처: https://sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/ ; https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/ ; https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/35747.html ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/

| 근거 수준 | 본 보고서에서의 의미 |
|---|---|
| 확립 | 공개 표준·공식 방법의 정의, 명시된 수학적 정의 또는 조건부 수학적 귀결. 방법의 효과를 보장한다는 뜻은 아님 |
| 실무 관행 | 공개된 운영·설계 가이드와 사례에서 사용한 절차. 특정 조직의 경험이며 보편적 최적해는 아님 |
| 실증 관찰 | 특정 표본·프로젝트에서 실제로 보고된 결과. 관찰 단위와 분모를 보존 |
| 논쟁·제한 | 반례, 검증되지 않은 가정, 외적 타당성 부족, 효과 크기 미확인 |
| 제안 | 본 연구의 적용 설계. 수치와 규칙은 승인 이전에는 가설 또는 예시 |
| not found | 이번 공개 문헌 조사에서 요청된 근거를 확인하지 못했음. 존재하지 않는다는 결론은 아님 |

가정: 요청 원문, 결정, 설계 조각, 체크 항목, 변경, 시험, 채택 판정이 그래프로 연결되는 시스템이라는 질문의 설명을 출발점으로 삼는다. 현재 실제 요청 분포, 하드웨어, 그래프 규모, 비용, 사용자의 허용 대기시간, 장애 기록, 보안 위협모델의 계측치는 제공되지 않았다. 그러므로 아래 2초, 1만 건 등 구체적인 숫자는 계산 예시 또는 시험 후보일 뿐 기존 요구사항이나 표준 권고치가 아니다. 연구 범위는 품질 요구의 도출·검증으로 제한하며, 실제 저장소의 구현 상태를 검증했다는 뜻이 아니다.

## 1. 원전 확인 및 품질 모델의 역할

| 자료 | 저자/기관, 연도, 발표처 | 확인 내용 및 한계 |
|---|---|---|
| Quality Attribute Workshops (QAWs), Third Edition | Mario R. Barbacci, Robert Ellison, Anthony J. Lattanze, Judith A. Stafford, Charles B. Weinstock, William G. Wood, 2003, CMU/SEI-2003-TR-016 | 제3장 8단계, 부록 A의 정제 표, 부록 B 사례. 사용자 제공 www 주소가 처음에는 응답하지 않았으나 동일 보고서의 SEI 페이지 및 PDF를 확인. https://sei.cmu.edu/library/quality-attribute-workshops-qaws-third-edition/ ; https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf ; https://doi.org/10.1184/R1/6582656.v1 |
| ATAM: Method for Architecture Evaluation | Rick Kazman, Mark H. Klein, Paul C. Clements, 2000, CMU/SEI-2000-TR-004 | 효용 트리, 민감점, 절충점, 위험 분석. https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf |
| ISO/IEC 25010:2023 | ISO/IEC JTC 1/SC 7, 2023, 국제표준 제2판 | 제품 품질 모델의 9가지 특성 및 요구·설계·시험·인수 기준 활용. 유료 본문 전 조항은 확인하지 못함. https://www.iso.org/standard/78176.html |
| ISO/IEC 25023:2016 | ISO/IEC JTC 1/SC 7, 2016, 국제표준 | 25010과 함께 사용하는 정량 측정 정의. 공식 공개 초록은 품질 등급별 보편적인 측정 범위를 지정하지 않는다고 명시. 2016판 전문의 지표별 원문·조항: not found(공개 초록 범위로 제한). https://www.iso.org/standard/35747.html |
| 4.2 Technical Requirements Definition | NASA, Systems Engineering Handbook 웹판, §4.2 | 요구사항 검토·양방향 추적·검증 가능성 및 MOE/MOP/TPM. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |

[확립] ISO/IEC 25010:2023의 공개 설명상 모델은 제품 품질의 9개 특성 및 하위 특성을 통해 요구 명세와 평가를 지원한다. 본 조사에서 필요한 분류는 성능 효율성(performance efficiency), 신뢰성(reliability), 유지보수성(maintainability), 보안성(security)이다. 가용성과 신뢰성을 동일한 지표로 처리하지 않는다. 2011판 분류표를 2023판의 전체 분류라고 복제하지 않는다. 25023 공개 초록에 따라 시스템 특성·무결성 수준·사용자 필요에 맞춰 임계값을 정한다. 구체적인 우리 도구의 표준 합격 숫자: not found. https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/35747.html

[확립/실무] NASA §4.2.1.2.4는 요구사항 문장 형식, 기술적 정확성 및 추적성, 이해관계자 만족, 실현 가능성, 검증 가능성, 중복·과잉 명세를 검토하도록 한다. §4.2.1.2.5의 MOE(Measure of Effectiveness)는 임무·이해관계자 관점 효과, MOP(Measure of Performance)는 의도한 환경에서 제품이 보여야 하는 기술적 성능, TPM(Technical Performance Measure)은 개발 중 추적하는 핵심 기술 측정값이다. 우리 도구에서 MOE는 '채택 판단을 내릴 수 있다', MOP는 '정확한 근거 묶음을 기한 내 제공한다', TPM은 '경로 확인 지연과 동기화 지연'처럼 연결할 수 있다(적용 제안). 출처: https://www.nasa.gov/reference/4-2-technical-requirements-definition/

## 2. SEI의 여섯 요소: 발화 → 반증 가능한 시나리오

SEI QAW 제3판 §3.8과 부록 A의 필드명을 보존한 한국어 설명이다. 직역 장문 인용 대신 의미를 재서술한다. 출처: https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf

| 원전 요소 | 제안 한국어 용어 | 의미 | 이 시스템의 질문 |
|---|---|---|---|
| Source of stimulus | 자극원 | 사건을 유발한 주체·개체 | 사람, 작업 에이전트, 동기화 서비스, 비인가 주체 중 누구인가? |
| Stimulus | 자극 | 시스템이 처리해야 하는 사건·조건 | 승인 요청, 설계 변경, 그래프 조회, 장애, 비인가 쓰기 등 무엇이 발생하는가? |
| Environment | 환경 | 사건이 발생한 시스템 상태·맥락 | 정상, 혼잡, 콜드 스타트, 저장소 장애, 동시 변경 중 무엇인가? |
| Artifact | 대상 산출물/구성요소 | 자극을 받는 시스템 전체 또는 부분 | 그래프 조회 API, 설계도 판, 승인 서비스, 작업 기록 등 어느 경계인가? |
| Response | 응답 | 자극에 대한 바람직한 행동·결과 | 경로가 검증된 근거 카드 반환, 요청 거부, 복구, 변경 영향 분석 등 무엇을 하는가? |
| Response measure | 응답 측정 기준 | 응답을 평가할 관측 가능 조건 | 시간, 처리량, 정확도, 노력, 손실·위반 건수, 복구 시간 등 어떤 기준인가? |

원전의 정제 표는 여섯 요소 이외에 시나리오 문장, 사업 목적, 관련 품질 속성, 질문, 쟁점을 기록한다. 아키텍처를 결정하기 전 대상이 아직 불명확한 경우를 원전은 허용한다(Artifact (If Known)). 우리 시스템은 초안에서는 미상 상태를 허용하고 승인 시에는 대상 경계를 명시하도록 강화한다. https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf (부록 A, 표 2)

일반 시나리오는 여러 시스템에 재사용하는 패턴이고, 구체 시나리오는 특정 환경·행동·제약을 부여한 인스턴스다. Bass, Klein, Moreno(2001)는 이를 다섯 ATAM 평가 보고서로 비교하였다. https://www.sei.cmu.edu/library/applicability-of-general-scenarios-to-the-architecture-tradeoff-analysis-method/

### 2.1 제안하는 문장 규칙

[제안] 다음은 SEI 필드를 NASA의 검증 가능한 요구 문장에 결합한 자체 템플릿이다.

> [자극원]이 [환경]에서 [대상]에 [자극]을 발생시키면, 시스템은 [응답]해야 한다. [모집단]을 [측정 방법]으로 [관측창] 동안 측정하여 [지표와 단위]가 [합격 한계]를 만족해야 한다.

'해야 한다'는 의무 표현이며, 시험 결과는 별도 객체다. 요구사항에는 무엇을 달성할지, 설계 결정에는 그것을 어떻게 달성할지 쓴다. 기술을 반드시 사용해야 한다는 제약이 있다면 정당화 근거를 별도로 연결한다. 'Redis를 쓰므로 빠르다'를 성능 요구로 기록하지 않는다. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf

### 2.2 발화별 구체 예시 (모든 수치 미승인 제안)

| ID / 발화 | 자극원·자극·환경·대상 | 응답 | 응답 측정 기준 예시 |
|---|---|---|---|
| QS-P01 “설계도 판 빨리 보여줘” | 검토자 / 승인 후보의 근거 조회 / 정상+동기화 부하 / 화면부터 그래프 질의까지 | 지정 판의 올바른 버전 및 요구→결정→설계→코드→시험 근거 반환 | 논리 조회 요청의 95% 이상이 2 s 이내 올바르게 완료; 99% 이상 5 s 이내; 오류는 별도 집계 |
| QS-A01 “기록이 안 날아가게” | 동기화 서비스 / 저장 도중 프로세스 강제 종료 / 지속성 저장소 가용 / 기록 원장 | 성공 응답한 기록을 재시작 뒤 복구하고 중복 승인 방지 | 사전 정의한 장애 주입 시험에서 확인 응답한 기록 손실 0건; 복구 시간 60 s 이하 |
| QS-M01 “쉽게 규칙 바꿀 수 있게” | 유지보수 에이전트 / 응답 측정 단위의 새 형식 지원 요구 / 동일한 기준 커밋과 도구 / 스키마·검증기·어댑터 | 기존 시나리오 의미를 보존한 확장, 회귀시험 통과 | 지정 변경과제별 사람 작업시간 2 h 이하, 기존 계약 회귀 실패 0건; 변경 모듈 수는 진단 지표 |
| QS-S01 “만든 에이전트가 자기 승인하지 마” | 변경 작성자 / 자신의 변경 승인 시도 / 정상 및 병렬 승인·재시도 / 채택 게이트 | 승인 거부, 상태 불변, 독립 주체에게 재검토 경로 제공 | 정의된 권한 시험에서 비인가 채택 0건, 거부 기록 누락 0건 |
| QS-T01 “근거 없는 완료 표시 하지 마” | 검토 서비스 / 채택 판정 요청 / 그래프 동기화 완료 또는 불완전 상태 / 판정 게이트 | 요구와 일치하는 현 버전 설계·코드·시험 증거 확인, 부족하면 미결 | 승인한 모집단에서 근거 경로 없는 채택 0건; 없는 시험은 미확인으로 기록 |
| QS-F01 “설계와 코드를 맞춰 줘” | 작업 에이전트 / 코드 변경 커밋 / 동기화 큐에 변경 존재 / 그래프 인스턴스 | 영향받은 설계와 시험을 재판정 대상으로 표시 | 확정 변경 95%가 60 s 내 영향 상태 반영; 해당 버전의 누락 0건(시험 오라클 기준) |

표 전체는 사례를 이식한 것이 아니라 질문의 개발관리 문제로부터 만든 자체 후보이며, 숫자의 실제 타당성은 not found. 방법 근거: https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sre.google/workbook/implementing-slos/ ; https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf (AC-5). 마지막 두 행은 제품 품질에 더해 개발관리 프로세스의 무결성·추적성에 대한 자체 계약으로 구별한다.

## 3. 측정 계약: 지연·가용성·처리량·용량

Jones, Wilkes, Murphy, Smith(2016), Service Level Objectives, Google Site Reliability Engineering, O'Reilly, 제4장: https://sre.google/sre-book/service-level-objectives/ ; Thurgood, Ferguson, Hidalgo, Beyer(2018), Implementing SLOs, The Site Reliability Workbook, O'Reilly, 제2장: https://sre.google/workbook/implementing-slos/ . 두 장은 SLI(Service Level Indicator, 관측 지표), SLO(Service Level Objective, 지표 목표), SLA(Service Level Agreement, 목표 충족/위반 결과까지 포함하는 합의)를 구별한다. 아래는 이 개념을 우리 시험에 적용한 정확한 수학적 정의이지 ISO 25023의 유료 공식 전문을 인용한 것이 아니다.

### 3.1 모집단과 사건 단위

관측창 $W=[t_0,t_1)$, 길이 $T=t_1-t_0>0$ [s]를 고정한다. $P_W$는 그 창에서 **시작된 유효 논리 요청**들의 집합, $n=|P_W|$ [건], $i$는 각 요청 ID이다. 유효 요청 필터는 시작 전에 승인하고, 인증 실패 등 의도적 거부를 무엇으로 평가할지는 시나리오에 따라 명시한다. 재시도는 동일 논리 ID로 묶고 시도 횟수는 별도 지표로 둔다. 마감까지 응답하지 못한 요청을 오류/기한 위반으로 센다. 관측창 끝에서 시작한 요청의 최종 기한까지 기다려 결과를 확정하며, 아직 결과를 확정할 수 없다면 pending 또는 invalid로 표시한다. 이는 유효·양호 사건 기반 SLI에 대한 프로젝트의 구체화다. https://sre.google/workbook/implementing-slos/

기호: $\mathbf{1}[E]$는 사건 $E$가 참이면 1, 아니면 0인 지시함수. $G_i$는 요청 $i$가 반환 의미, 권한, 데이터 정합성 등 지정된 성공 조건을 모두 만족했음을 뜻하는 불리언이다. $n=0$이면 비율·분위수는 정의하지 않고 no_data이다. HTTP 200만으로 정합성이 입증된다고 간주하지 않는다(프로젝트 규칙).

### 3.2 Latency (지연시간)

- $a_i$ [s]: 합의한 측정 시작 사건의 타임스탬프(예: 브라우저 요청 제출).
- $b_i$ [s]: 종료 사건 타임스탬프(예: 근거 카드 전체 렌더 및 사용 가능).
- $L_i=1000(b_i-a_i)$ [ms] 또는 $b_i-a_i$ [s]. 시작·종료는 동일 단조 시계 또는 동기화 오차가 규정된 계측을 사용한다.
- 완료에 대해 정의된 평균 $\bar L=(1/m)\sum_{i=1}^{m}L_i$ [ms]. 여기서 $m$은 해당 지연 표본 수 [건]이다. 이 평균만으로 전체 요청 성공률을 주장하지 않는다.
- 표본의 지연을 오름차순 정렬한 $L_{(1)}\le\cdots\le L_{(m)}$에 대해 본 시스템에서 선택하는 nearest-rank 분위수 정의:

$$
\hat q_p=L_{(\lceil pm\rceil)},\quad 0<p\le1,\quad m>0.
$$

$p$는 무차원 비율이며 $p=0.95$일 때 p95, $p=0.99$일 때 p99이다. 모분포의 분위수는 $q_p=\inf\{x:F_L(x)\ge p\}$, $F_L(x)=\Pr(L\le x)$이다. 표본 분위수는 정의 방식에 따라 다를 수 있다. Hyndman & Fan(1996), Sample Quantiles in Statistical Packages, The American Statistician 50(4), 361–365: https://doi.org/10.1080/00031305.1996.10473566 ; https://research.monash.edu/en/publications/sample-quantiles-in-statistical-packages/ . 위 nearest-rank는 프로젝트가 명시적으로 택한 경험분포 역함수 방식이며 모든 라이브러리의 기본값이라고 주장하지 않는다.

합격 판정은 성공 요청에만 계산한 p95보다 다음 결합 SLI를 우선 사용한다.

$$
SLI_{\mathrm{timely}}(\tau,W)
=\frac{\sum_{i\in P_W}\mathbf{1}[G_i\land L_i\le\tau]}{n}.
$$

$\tau$는 최대 허용 지연 [ms 또는 s, $L_i$와 동일 단위]. 실패·타임아웃·관측되지 않은 종료는 양호 사건이 아니다. 실패 요청에 대해 $L_i$가 미정이면 해당 지시함수를 0으로 평가한다. 시나리오가 정한 관측창 및 최소 표본을 충족하지 않으면 합격 판단을 유보한다. 이 정의는 전체 유효 요청 중 성공하며 기한을 지킨 비율로, 완료 요청에 한정한 latency percentile과 다른 지표다. 출처: https://sre.google/workbook/implementing-slos/ ; https://sre.google/sre-book/service-level-objectives/

[제안 예시] 대화형 작업은 최초 화면 또는 진행 메시지 시간과 검증 가능한 최종 결과 시간(및 검토자의 판단 완료까지의 시간)을 분리한다. 첫 토큰이 빠르더라도 근거 카드가 틀리거나 최종 채택 후보가 늦으면 QS-P01을 만족하지 않는다.

### 3.3 Availability, reliability, recovery

[확립/실무] 시간 기반 가용성 및 요청 기반 가용성은 서로 다른 질문에 답한다. Alvidrez(2016), Embracing Risk, Google SRE, 제3장: https://sre.google/sre-book/embracing-risk/ ; https://sre.google/sre-book/availability-table/

$$
A_t=\frac{T-D}{T},\qquad A_r=\frac{\sum_{i\in P_W}\mathbf{1}[G_i]}{n}.
$$

$D$ [s]는 해당 서비스 경계가 규정된 의미로 이용 불능인 시간 구간들의 합집합 길이이며 $0\le D\le T$. 유지보수 시간 제외 여부를 사전에 고정한다. $A_t,A_r$는 무차원 비율(백분율은 100배). $G_i$의 성공 판정에는 응답 의미와 데이터 버전 정합성을 포함할 수 있다. 정상 프로세스가 떠 있어도 사용자 작업이 실패하면 $A_r$는 낮을 수 있다. Google은 분산서비스에서 부분 가용성과 부하 변동을 고려하여 요청 성공률을 사용하는 경험을 설명한다. https://sre.google/sre-book/embracing-risk/

허용 불가용시간 $D_{\max}=(1-A^*)T$ [s], 요청 오류 예산 $B=\lfloor(1-A^*)n\rfloor$ [건]이다. $A^*$는 목표 비율. 예: 30일(정확히 30×24 h), 목표 99.9%이면 허용 불가용시간 43.2 min; 1,000건 기준 허용 실패 1건. 이는 공식에서 계산한 예시이지 이 시스템에 대한 권고 수치가 아니다. https://sre.google/sre-book/availability-table/ ; https://sre.google/workbook/implementing-slos/

신뢰성은 특정 시간 동안 고장 없이 요구 기능을 수행할 확률로 별도 모델링할 수 있다. 우리 계약에서는 $R(H)=\Pr(T_f>H)$로 정의한다. $H$ [s]는 임무 시간, $T_f$ [s]는 시작 시점부터 첫 규정 고장까지의 시간. 고장 정의·조건·검열 자료를 명시해야 하며 가용성 성공 비율로 대체하지 않는다. 품질 분류 및 시스템별 요구 설정 근거: https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/35747.html

[제안] 복구 시험 $j$에서 $r_j=t^{\rm restored}_j-t^{\rm fault}_j$ [s], 복구 시작은 주입 장애가 발생한 시점, 복구 종료는 사용자 기능과 데이터 정합성이 검증된 시점이다. 평균 복구 시간은 완료된 $k$개 시험에 대해 $\sum_j r_j/k$, 단 미복구 시험은 실패로 별도 집계한다. 장애 주입에서는 RTO(복구 목표 시간, s)와 RPO(복구 목표 시점에 관한 데이터 시간 손실 허용량, s)를 따로 정하고, 승인된 그래프 변경의 손실 건수도 센다. 0건 유실 계약은 시험 모집단에서의 조건이지 전 미래 장애에 대한 수학적 보장이 아니다. 목적에 맞는 SLI 근거: https://sre.google/workbook/implementing-slos/ ; https://www.iso.org/standard/35747.html

### 3.4 처리량과 용량

[확립: 측정 정의, 제안: 합격식] $\lambda=N_{\rm offered}/T$ [req/s]는 주어진 시험 기간에 예정된 유효 논리 요청 유입률, $X=N_{\rm done}/T$ [req/s]는 같은 기간 완료된 요청 수의 비율, $X_g=N_{\rm good}/T$ [req/s]는 올바르게 완료된 요청의 비율이다. 처리량에는 완료 사건 기준의 분자를 사용한다. 창 밖으로 완료되는 요청도 포함하는 arrival-cohort 성공률과 혼동하지 않는다. 유입/완료 수에 미완료 큐를 기록한다. 이 용어의 운영 실무 근거: https://sre.google/sre-book/service-level-objectives/ ; https://sre.google/sre-book/service-best-practices/

우리 프로젝트에서의 지속 가능 용량(capacity)을 다음과 같이 정의한다.

$$
C=\max_{\lambda\in\Lambda_{\rm tested}}\{\lambda:
SLI_{\rm timely}\ge s_L,\ A_r\ge s_A,\ 
\Delta Q\le q_{\max},\ U_k\le u_k\ (\forall k),\ I=0\}.
$$

- $\Lambda_{\rm tested}$: 실제 시험한 유입률의 유한 집합 [req/s]. $s_L,s_A$는 합격 비율 [0,1].
- $\Delta Q=Q(t_1)-Q(t_0)$ [건], $Q$는 미완료 요청 수. 이 조건은 시험 시간창과 반복 구간에서 지속적 증가가 없는지도 확인해야 한다. $q_{\max}$는 허용 증가량 [건].
- $U_k$는 자원 $k$의 사전 정의된 측정값(예: CPU 평균 비율, 메모리 최고 bytes), $u_k$는 동일 단위의 한계.
- $I$는 사전 명시한 필수 무결성 위반 수 [건]. 0이어야 한다.
- 합격 유입률이 없으면 '시험 범위 내 합격 용량 없음'; 시험점 사이 보간이나 최대 시험점 이상의 외삽은 하지 않는다.

단순 피크 처리량과 달리 $C$는 서비스 품질·자원·정합성 계약을 동시에 만족한 관측 시험점의 최대값이다. 서로 다른 조회/쓰기 작업의 혼합, payload 크기, 그래프 크기, 캐시 상태, 외부 모델 지연 및 하드웨어를 고정하지 않으면 다른 실험의 $C$와 직접 비교하지 않는다. 공식 정의는 본 연구 제안이며 수치적 운영 한계의 실측 근거는 not found. 부하 시험과 과부하 대응의 실무 근거: https://sre.google/sre-book/service-best-practices/ ; https://sre.google/sre-book/handling-overload/ ; Schroeder et al.(2006) https://www.usenix.org/legacy/event/nsdi06/tech/full_papers/schroeder/schroeder_html/

## 4. 실제 QAW/ATAM 적용 경험: 수치와 결과의 구분

조사에서 발견한 원전 보고서·논문·학위논문 사례의 비교다. '결과'가 시나리오 산출물, 위험 발견, 코드 구조 측정, 실제 사용자 품질 중 무엇인지 구별한다. 원문에서 확인하지 못한 표본이나 전후 운영 지표는 not found로 표기했다.

| 사례 / 저자·연도·발표처 | 시나리오 수 / 우선순위 | 측정·관찰 결과 | 한계 / 출처 |
|---|---|---|---|
| 전술 통합 시스템 조달 초기 QAW. Bergey, Barbacci, Wood (2000), CMU/SEI-2000-TN-010 | 최고 우선순위 6개를 간략히 분석; 전체 건수 및 개별 득표 not found | 발주·개발 측 개념 차이와 쟁점 발견, 후속 분석 기반 | 시간·설계 성숙도 부족으로 절충·위험 식별 단계 미완료; 운영 성능 전후 변화 not found. https://www.sei.cmu.edu/documents/1963/2000_004_001_13688.pdf (제6절) |
| 조달 선정 QAW. Bergey & Wood (2002), CMU/SEI-2002-TN-013 | 부록 A 한 회의 14개; 그중 3개를 하나로 묶음. 전체 순위·득표 not found | 아키텍처 테스트 사례(ATC)로 전환, 계약상 동일 평가 기반을 구성 | 최종 시스템 품질의 대조시험 효과 not found. https://www.sei.cmu.edu/documents/1998/2002_004_001_13970.pdf ; https://doi.org/10.1184/R1/6585641.v1 |
| 일반 시나리오 대응성 분석. Bass, Klein, Moreno (2001), CMU/SEI-2001-TR-014 | ATAM 5건의 170개(24,35,15,70,26); 아래 4.1 참조 | 직접 대응 125, 수정 후 대응 11, 대응 없음 13, 분석 불가 21 | 다른 15건 평가에는 검증하지 않음. 최초 제시 순서가 중요 순서라는 가설 기각. https://resources.sei.cmu.edu/asset_files/TechnicalReport/2001_005_001_13868.pdf |
| ATAM 위험 주제 분석. Bass, Nord, Wood, Zubrow (2006), CMU/SEI-2006-TR-012 | ATAM 18건; 개별 시나리오 투표·건수 not found | 위험 주제 99개 중 누락 57, 실행·결정 문제 25, 기타 17; 분류자 간 Cohen's kappa 0.82. Boeing 별도 28개(누락 16, 결정 11, 기타 1) | 위험 수는 실제 장애 수가 아님. 도메인 또는 사업 목적과 위험 주제의 관계를 찾지 못함. https://www.sei.cmu.edu/documents/771/2006_005_001_14783.pdf |
| Force.com SaaS 보안 평가. Faniyi, Bahsoon, Evans, Kazman (2011), IEEE/IFIP WICSA | 후보 아키텍처 4개씩; ATAM 25 vs ATMIS 29개 시나리오; 보안 9 vs 13 | 보안 위험점 5 vs 9, 절충점 8 vs 10, 설계 정제 0 vs 2, 평가 3일 vs 4일. 시제품에 발견한 보안 시나리오를 시험했다는 보고 | 개별 득표 및 운영 침해율, 테스트 시간의 정량 감소량 not found. 단일 산업 사례, 방법 연구자의 비교. https://epics.uni-paderborn.de/publications/2011_faniyi_wicsa2.pdf (Table II, §VI) ; https://doi.org/10.1109/WICSA.2011.25 |
| CONNECT 의료정보 미들웨어. Nord & Ozkaya (2013), SEI 기술 블로그(연구자 직접 기술) | 시나리오 총수·득표 not found | ATAM 이후 위험 관련 생성 이슈 22% 증가. Adapter/Gateway 재설계 전후 코드 의존성 분석: 소프트웨어 분해 수준에서 stability 지표 98%, 전체에선 100%에 가까워 국소 문제 가림 | 22%는 위험 대응 이슈 변화이지 품질 개선율이 아님; 유지보수 실작업 시간의 인과적 개선 not found. https://www.sei.cmu.edu/blog/using-scenario-based-architecture-analysis-to-inform-code-quality-measures/ |
| Industry 4.0 유연 생산 미들웨어. Sune Chung Jepsen (2022), University of Southern Denmark 박사학위논문 Software Architecture for Industry 4.0, §3.2 | 약 7시간 QAW, 14개 아키텍처 동인, 원시 시나리오 5개→통합 3개; 참가자 4명 총 18표: 가용성 8, 상호운용성 6, 재구성 4 | 후속 시나리오 인터뷰에서 용어·맥락 수정. 참여자는 정제 설명을 들은 뒤 이해가 개선된다고 응답 | 18표는 14개 동인에 30%를 적용한 변형 투표(논문의 기술 그대로), QAW 3판의 통합 시나리오 기준 규칙과 다름. 운영 가동률·재구성 시간 전후 실측 not found. https://portal.findresearcher.sdu.dk/files/212907724/thesis_final.pdf (pp.73–78) ; https://doi.org/10.21996/6zy2-e886 |

### 4.1 시나리오 라이브러리의 유용성과 빠진 21개

Bass, Klein, Moreno (2001)의 직접 비교 표본(170개)은 우리 약한 에이전트에게 일반 시나리오 템플릿을 줄 근거이면서 동시에 템플릿을 완전성의 증명으로 쓰지 말라는 근거다.

| 구분 | 건수 | 전체 170개 대비(본 보고서 계산) |
|---|---:|---:|
| 직접 대응 | 125 | 73.53% |
| 일반 시나리오 수정 후 대응 | 11 | 6.47% |
| 대응 없음 | 13 | 7.65% |
| 형식·정보 결함으로 분석 불가 | 21 | 12.35% |
| 합계 | 170 | 100% |

분석 가능 분모는 149개이고 $(125+11)/149=91.28\%$ (원문 반올림 91%). 그러나 전체 분모는 170개이므로 전체에서 수정 포함 매핑 비율은 $136/170=80\%$이다. 직접 매핑만의 비율은 또 다르다. 91%를 모든 요구의 자동 완성 정확도로 인용해서는 안 된다. 원문은 적절한 추상화 수준도 아직 확인하지 못했다고 밝히며, 브레인스토밍에서 먼저 제시된 시나리오가 더 중요하다는 가설 역시 기각한다. 출처: https://resources.sei.cmu.edu/asset_files/TechnicalReport/2001_005_001_13868.pdf (§2.1, §2.3.3, §4, §5).

[적용 제안] 요구 정제를 수행하는 약한 에이전트는 일반 패턴을 제안하되 여섯 필드가 빠진 경우 채택하지 않는다. 분류 불가·신규 품질 문제도 지우지 않고 명시적으로 큐에 보낸다. 원문이 '실패하면'을 응답처럼 기술한 anti-scenario를 분석한 것처럼, 불량 상태를 새로운 자극으로 옮기고 바람직한 복구 응답을 추가하거나, 바람직하지 않은 응답의 금지를 명시한다.

### 4.2 무엇을 실증했다고 말할 수 있는가?

- [실증 관찰] 우선순위화와 요구 정제가 실제 여러 산업에서 수행되었고, 발견한 위험과 설계 조정의 수치를 보고한 사례가 있다(위 표).
- [제한] 위험을 더 많이 찾았다는 사실은 미발견 위험이 없다는 뜻이 아니다. ATMIS의 추가 4개 시나리오도 plain ATAM의 누락 가능성을 보인 특정 사례이지 일반적인 향상률은 아니다. https://epics.uni-paderborn.de/publications/2011_faniyi_wicsa2.pdf
- [제한] 시나리오의 명료성 및 문서 작성량 개선과 실제 서비스 지연·가용성 개선 사이를 동일 프로젝트의 전향적 대조 실험으로 검증한 결과, 소규모 AI 에이전트팀에서 QAW의 인과 효과 및 보편적 최적 시나리오 수: not found.
- [제한] 2006년 18건 자료에서 위험 누락 빈도가 높았으나 특정 제품의 고장 확률에 그대로 이식할 수 없다. https://www.sei.cmu.edu/documents/771/2006_005_001_14783.pdf

## 5. 실무 정제·임계값 도출·시험 설계

### 5.1 QAW 원전 절차와 소규모 팀 적용

QAW 3판 §3.1–3.8의 단계는 (1) 소개 (2) 사업/임무 설명 (3) 아키텍처 계획 설명 (4) 아키텍처 동인 식별 (5) 시나리오 발산 (6) 통합 (7) 우선순위화 (8) 정제다. (5) 단계에서는 동인별 시나리오가 존재하도록 하고 (6)에서는 제안자 동의를 존중하여 유사 항목을 합친다. 원전 §3.7에 따르면 통합 후 시나리오 수 $N_s$의 30%를 참가자별 표수로 산정하고 진행자가 짝수로 조정한다. 두 차례에 걸쳐 표를 절반씩 배분하고 한 시나리오에 몰아 투표할 수도 있다. 예: 30개→9표→짝수 10표, 시간 여건에 따라 상위 4~5개를 정제한다. 이것은 워크숍 운영 방식이지 제품 품질의 최적 숫자나 통계적 가중치가 아니다. https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf ; https://www.sei.cmu.edu/library/quality-attribute-workshop-collection/

정확한 표 집계 정의(원전 절차의 수식화):

$$
V_s=\sum_{j=1}^{J}(v^{(1)}_{js}+v^{(2)}_{js}),\quad
\sum_s v^{(h)}_{js}=v/2\quad(h=1,2).
$$

$J$는 실제 참여 이해관계자 수, $v$는 참가자당 짝수 표수, $v^{(h)}_{js}$는 참가자 $j$가 차례 $h$에 시나리오 $s$에 준 비음수 정수 표수, $V_s$는 총 득표. 동률은 원전이 보편적인 규칙을 제공한다는 근거 not found; 본 시스템에서는 동률·고위험·필수 위반을 인간에게 제시한다.

[제안] 한 사람만 최종 판단하는 상황에서는 기계적인 다수 투표의 의미가 다르다. 여러 AI 호출이 동일 사람·동일 모델에서 나온 경우 독립 이해관계자 의견으로 세지 않는다. 에이전트는 사용자/운영자/유지보수자/보안 검토 관점의 시나리오 후보를 생성하고, 위험·불확실·누락을 표시한다. 사람은 마지막에 우선순위와 미확정 임계값을 일괄 승인한다. 미승인 숫자는 개발 후보 탐색에만 사용한다. 원전 방법을 축소 이식하는 자체 결정이며 동등한 QAW 효과의 실증은 not found.

### 5.2 임계값 도출의 절차

| 단계 | 확인할 질문 / 산출물 |
|---|---|
| 업무 연결 | 어떤 사람의 어떤 판단 또는 작업이 늦거나 실패하는가? 기한·손실·법적 제한은 무엇인가? |
| 분해 | 첫 반응, 최종 결과, 정합성·권한 확인, 동기화, 재검토를 별개로 볼 것인가? |
| 현재치 계측 | 운영 로그 또는 기준 커밋에서 분포·실패·큐·자원과 업무 영향 측정. 기준 성능은 희망 목표와 별개 |
| 경계 도출 | 반드시 지켜야 하는 하한·상한, 목표, 개선 희망값, 타협 가능한 조건을 분리. 목표의 이유와 결정권자를 기록 |
| 검증 설계 | 동일 모집단, 부하, 측정창, 장비, 결과 정답·실패 판정 규칙으로 재현 가능하게 시험 |
| 채택 및 재판정 | 시나리오 버전, 측정 계약, 근거, 승인자를 묶어 동결. 변경은 새 버전이며 과거 결과를 덮어쓰지 않음 |

근거: NASA의 이해관계자 기대→기술 요구→검증 기준, Google SRE의 사용자가 중요한 작업에서 경험하는 SLI/SLO, QAW의 사업 목적/질문/쟁점 정제. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sre.google/workbook/implementing-slos/ ; https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf . 위 순서는 우리 적용안이다.

예를 들어 '승인 대기 중 사용자가 어느 정도 시간이 지나면 다시 클릭하는가?', '근거가 빠진 채로 빨리 보는 것보다 늦더라도 정확한 것이 좋은가?', '동기화 오류가 발생했을 때 상태를 미확인으로 두어도 되는 시간은?'을 질문 항목으로 남긴다. 사람이 숫자를 결정하지 않았으면 not found / pending으로 남긴다. 이미 구현한 값이나 측정한 평균을 요구사항으로 소급하지 않는다.

### 5.3 Workload, 환경, 관측창

Schroeder, Wierman, Harchol-Balter(2006), Open Versus Closed: A Cautionary Tale, USENIX NSDI '06, pp.239–252. 구현 실험과 시뮬레이션을 통해 요청 도착 모델이 달라지면 성능과 스케줄링 효과 해석도 달라진다고 보였다. 닫힌 모형은 완료 및 think time 뒤 다음 요청이 생기며, 열린 모형은 이전 요청 완료와 독립적으로 도착한다. 세 가지 실제 테스트베드 사례와 한 가지 추적 기반 시뮬레이션을 제시했다. https://www.usenix.org/conference/nsdi-06/open-versus-closed-cautionary-tale ; https://www.usenix.org/legacy/event/nsdi06/tech/full_papers/schroeder/schroeder_html/

[제안] 우리 시스템은 사람이 순차 클릭하는 닫힌 부하와 에이전트·동기화가 독립적으로 밀어 넣는 열린 부하가 섞일 수 있으므로 별도로 시험하고 현실적 혼합 부하도 시험한다. 느릴 때 새 요청을 줄이는 부하 발생기만 사용하면 혼잡 상황이 사라져 현실과 다른 결과가 나올 수 있다.

| 필수 환경 항목 | 기록 예 |
|---|---|
| 실행 경계 | 브라우저→API→그래프→렌더, 또는 동기화 큐→영속 저장→검증 완료 |
| 데이터 | 노드/간선/triple 수, named graph 수, 분포, 경로 길이, 데이터셋 ID와 hash |
| 부하 | 요청 종류별 비율, 유입률 req/s 또는 활성 세션 수+think time, 작업 길이, payload, burst, retry/timeout |
| 경쟁 부하 | 그래프 쓰기, 인덱스 생성, 코드 분석, 모델 호출, CI 동시 작업 |
| 자원 | CPU, RAM, 저장소, 런타임, DB·모델·도구 버전, 외부 의존, 네트워크 |
| 모드 | cold/warm cache, 정상, 피크, 장애·복구, 부분 가용. 시험군별 별도 결과 |
| 관측창 | 워밍업, 시작/종료, 모집단 기준(도착/완료), drain 및 미완료 정책, 반복/시드, 표본 최소치 |
| 측정 도구 | 계측 위치, 시간 단위, 단조 시계, 샘플링/히스토그램 해상도, 타임아웃·오류 포함 규칙, 정확성 오라클 |

출처 및 적용 근거: https://sre.google/sre-book/service-level-objectives/ ; https://sre.google/workbook/implementing-slos/ ; https://www.usenix.org/legacy/event/nsdi06/tech/full_papers/schroeder/schroeder_html/ ; https://prometheus.io/docs/practices/histograms/ . 실제 현장의 대표 수치, 최적 관측 기간: not found.

예시 시험 계획: baseline의 운영 요청 기록을 먼저 채집하고, 현실 도착 분포에서 시험점을 정한다. 열린 부하는 예정된 시각과 실제 발행 시각을 모두 기록하고 발생기가 부하를 따라가지 못하면 시험을 invalid 처리한다. 닫힌 부하는 동시 세션 및 think time을 기록한다. 동기화와 승인 시나리오에 장애 주입·중복 메시지·순서 변경을 포함한다. 성능 단위 시험은 워밍업을 제외할 수 있지만 실제 사용자 경험의 SLO에서는 콜드 요청을 조용히 제외하지 않는다.

### 5.4 통계적 증거와 샘플 부족

[확립: 조건부 수학] 이항 모형을 가정하면 $n$번 독립·동일 분포 시험에서 위반 0건일 확률은 $(1-p_f)^n$이다. $p_f$는 위반 확률. 단측 신뢰수준 $1-\alpha$의 exact 상한은

$$
p_{f,U}=1-\alpha^{1/n},\qquad
n\ge\left\lceil\frac{\log\alpha}{\log(1-p_0)}\right\rceil
$$

(두 번째 식은 위반 0건일 때 상한이 목표 $p_0$ 이하가 되려면 필요한 표본수). 예로 95% 단측 신뢰수준에서 100회 모두 성공이면 위반 확률 상한은 약 2.95%, 상한을 1% 이하로 만들려면 299회 모두 성공이 필요하다. 0.1% 이하면 2,995회. 이는 NIST의 exact binomial 방법을 0건 실패에 대해 대수적으로 푼 값이다. 출처: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm ; https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm

단, 동일 서버 장애·시간대·모델 버전·반복된 동일 입력 때문에 실패가 서로 연관되면 독립 이항 가정은 부적합하다. 표본이 작거나 의존성이 심하면 결과는 지정 시험 집합의 관측치로만 보고하며 독립 반복 또는 시간 블록 단위 분석을 설계한다(제안). 보안 공격은 임의 IID 사건으로 간주하지 않고 결정적 정책 위반 검사와 위협별 시나리오를 우선한다. '0건 관측'과 '위반 확률 0'을 구분한다.

## 6. 절충과 실패 사례: 지표가 틀릴 수 있는 조건

### 6.1 ATAM 효용 트리와 절충점

Kazman, Klein, Clements(2000), CMU/SEI-2000-TR-004, §5.3, §7.2, §8.5–8.6은 효용 트리(utility tree)의 잎을 구체 시나리오로 두고 중요도와 달성 위험을 별도 우선순위로 표현하는 방법을 기술한다. High/Medium/Low 등 순서형 분류를 사용할 수 있다. 민감점(sensitivity point)은 특정 품질 응답의 달성에 크게 영향을 미치는 아키텍처 속성/결정, 절충점(tradeoff point)은 여러 품질에 영향을 미치는 민감점, 위험(risk)은 품질 목표 달성에 우려가 있는 결정 또는 미결정, 비위험(non-risk)은 분석 조건에서 우려가 없는 것으로 판단한 결정이다. 출처: https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf

[제안] 효용 트리는 품질→하위 속성→시나리오 ID로 구성한다. 우선순위는 중요도·달성 위험의 순서쌍이며, 임의로 H=3/M=2/L=1로 바꿔 총점을 계산하지 않는다. 보안과 승인 무결성 등 필수 제약은 낮은 득표라도 별도 필수 게이트로 둔다.

| 후보 결정 | 개선 가능성 | 손해·위험 가설 | 함께 실행할 시나리오 |
|---|---|---|---|
| 경로 질의 캐시 | 응답 지연 감소 | 오래된 버전의 근거 반환 | QS-P01, QS-F01, QS-T01 |
| 작업 완료 후 비동기 동기화 | 에이전트 응답 지연 감소 | 충돌·지연·승인 시점 기록 누락 | QS-F01, QS-A01, QS-T01 |
| 승인 권한을 별도 프로세스로 격리 | 자기 승인 방지 | 검토 대기·복구 비용 증가 | QS-S01, QS-P01, QS-A01 |
| 그래프 검사·감사 기록 확대 | 무결성·추적성 | 저장 및 조회 부하 증가 | QS-T01, QS-P01, QS-A01 |
| 더 작은 설계 조각·모듈 | 변경 범위 감소 가능 | 조각 수·관계 관리 부담 증가 | QS-M01, QS-T01, QS-P01 |

위 표는 우리 아키텍처에 대한 검증 전 가설이다. ATAM은 절충 발견 방법이지 표의 방향을 실제 구현에서 증명하지 않는다. 근거: https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf ; https://www.sei.cmu.edu/blog/using-scenario-based-architecture-analysis-to-inform-code-quality-measures/

[제안] 다목적 판정은 후보 $a$의 측정 벡터 $z(a)=(L(a),1-A_r(a),-X_g(a),M(a),I(a))$를 작은 값이 좋은 방향으로 정렬한다. $L$은 ms, $A_r$은 비율, $X_g$는 req/s, $M$은 변경 사람시간 h, $I$는 무결성 위반 건수. 이질 단위를 더하지 않는다. 하드 제약 $I=0$ 및 시나리오별 한계를 먼저 통과한 후보끼리 Pareto 비교(모든 비교 지표가 상대 후보보다 나쁘지 않고 하나 이상 엄격히 좋으면 지배)한다. 불확실한 추정치로 임의의 지배를 선언하지 않는다. 채택할 후보와 절충 근거는 인간이 결정한다. Pareto 식은 본 연구의 판정 제안이지 ATAM 원전의 규정된 수치 공식을 주장하는 것이 아니다.

### 6.2 대표 실패 및 방지책

| 실패 방식 | 왜 문제인가 / 구체 반례 | 수정 |
|---|---|---|
| 평균만 보고 빠르다고 주장 | 예시 100개 요청 중 99개가 100 ms, 1개가 10 s이면 평균 199 ms지만 마지막 사용자는 10 s 기다림 | p50/p95/p99 및 전체 기한 성공률·최대값·실패 수를 함께 표기. https://sre.google/sre-book/service-level-objectives/ |
| 분위수 평균 | 예시 A 작업자 100건 모두 1 ms, B 1건 100 ms. 각 p95 평균 50.5 ms이지만 합친 101건의 p95는 1 ms | 원시 관측이나 동일 경계 histogram count를 합산하고 다시 계산; 집단별 p95의 평균은 전체 p95 아님. https://prometheus.io/docs/practices/histograms/ |
| 분위수 계산법과 오차 미명시 | 적은 표본에서 보간 방식·버킷 폭 차이로 경계 판정이 달라짐 | estimator ID, 표본수, 버킷/해상도, 단위와 계산 버전을 저장. https://doi.org/10.1080/00031305.1996.10473566 ; https://prometheus.io/docs/practices/histograms/ |
| 실패 제외 | 성공 90건만 빠르고 나머지 10건 실패하면 성공 p95는 좋아도 전체 기한 성공률은 최대 90% | 전체 유효 요청 분모, 성공·기한의 교집합, timeout과 미완료 정의. https://sre.google/workbook/implementing-slos/ |
| 부하가 시스템 속도에 종속 | 실제 독립 유입인데 완료를 기다려 다음 요청을 보내면 부하가 완화되는 효과 | 열린/닫힌/혼합 모형 구별, 예정 발행 지연과 큐 기록. https://www.usenix.org/legacy/event/nsdi06/tech/full_papers/schroeder/schroeder_html/ |
| 부분 단계의 p99를 end-to-end p99로 대체 | 한 사용자 작업이 여러 서비스에 의존할 때 느린 하위 호출이 전체 응답에 영향 | 실제 사용자 경계에서 지연 측정, 내부 span은 진단용. Dean & Barroso (2013), The Tail at Scale, Communications of the ACM 56(2), 74–80, https://research.google/pubs/the-tail-at-scale/ |
| 측정 범위가 너무 큼 | CONNECT 사례에서 전체 시스템의 안정성 수치가 국소 의존성 위험을 가림 | 설계 시나리오 대상과 일치한 그래프 부분집합 및 전체값을 구분. https://www.sei.cmu.edu/blog/using-scenario-based-architecture-analysis-to-inform-code-quality-measures/ |
| 가짜 완전성 | 시나리오 템플릿에 값이 있다는 사실로 모든 요구가 발견됐다고 판정 | 미해결 질문, 미매핑 사례, 장애·동시성·부정 시나리오 추가 탐색. https://resources.sei.cmu.edu/asset_files/TechnicalReport/2001_005_001_13868.pdf ; https://www.sei.cmu.edu/documents/771/2006_005_001_14783.pdf |
| 이해관계자 의미 없는 KPI | 응답이 매우 빠르지만 승인에 필요한 정확한 사실이 없으면 사용자의 목적 실패 | MOE→MOP→TPM과 업무 성공 기준을 연결. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sre.google/workbook/implementing-slos/ |
| 품질 절충을 숨긴 단일 점수 | 지연 개선을 위해 감사 로그나 증거 검증을 빼면 승인 무결성이 손상될 수 있음(가설) | 중요 시나리오 공동 판정, 하드 제약 위반 시 탈락, 독립 재검토. https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf |
| 보안 시험 0건 실패를 보안 보장으로 해석 | 관측한 위협·시험 환경 밖의 동작 미확인 | 위협별 공격/실패 순서·권한 검증, 모델 및 실행 경계 검사. https://epics.uni-paderborn.de/publications/2011_faniyi_wicsa2.pdf ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm |

모든 가상 숫자는 산술 예시로 원문 관측 수치와 구별한다. 에이전트가 스스로 지표를 만들고 스스로 최적화하고 스스로 채택하면 목적을 잊고 측정치만 맞출 위험이 있으므로 독립 승인 규칙을 적용한다(프로젝트 권고, 해당 팀의 실제 효과 not found).

## 7. 기계 판독용 품질 시나리오 템플릿

### 7.1 구조와 필수 필드

[제안] 아래 스키마는 SEI 6요소를 확장하여 JSON/YAML 또는 RDF로 직렬화하기 위한 우리 시스템의 계약이다. SEI/ISO가 이 JSON 형식을 표준화했다는 근거는 not found. 근거: https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sre.google/workbook/implementing-slos/ ; https://www.w3.org/TR/shacl/

| 필드 그룹 | 필수 내용 | 비어 있으면 |
|---|---|---|
| identity | scenarioId, revision, schemaVersion, requirement IRI, 원 발화 IRI, glossaryVersion | 초안 보류 |
| purpose | businessGoal IRI, stakeholder/owner, qualityAttribute IRI, 이유, 중요도 및 위험 | 채택 대상 아님 |
| scenario | source, stimulus, environment, artifact, response, responseMeasure | 미정제 |
| workload | 모형, 부하량 단위, 입력 분포/크기, 데이터·기준 커밋, 리소스, 정상/장애 모드 | 해당 측정 invalid |
| population | 논리 사건 단위, 선택 기준, 제외 기준, retry·실패·timeout 처리, denominator | 계산 금지 |
| measurement | metricId, 식/검증기, 단위, 시작·종료 사건, 측정 위치/도구, 시간창, 최소 표본, 통계 방식 | 계산 금지 |
| acceptance | 비교 연산자, 한계값, 단위, 적용 창·조건, mandatory/aspirational, 목표 결정 근거·승인자 | 승인 금지 |
| evidence | testSpec IRI, testRun IRI, artifact/version hash, 결과·원시 로그 링크, 관측 시각 | not_run/unknown |
| governance | 질문·가정·쟁점, 충돌 링크, 작성자, 독립 검토자, 승인 상태 및 revision | 채택 보류 |

다음은 **문법적 예시**이며 수치·IRI·hash는 실제 저장소 값이 아니다. 미해결 필드 null은 명시적 미정이며, 본 예시 상태에서는 채택 불가하다. 단위는 s(초), ms(밀리초), req/s(초당 논리 요청 수), 1(무차원 비율), count(건수)로 정의하고 실제 구현에서는 용어집 ID와 정규화한다. JSON 예시는 한 시나리오의 직렬화이다.

    {
      "schemaVersion": "qa-scenario/1",
      "scenarioId": "QS-P01",
      "revision": 1,
      "requirement": "urn:example:req:design-board-evidence",
      "originUtterance": "urn:example:utterance:42",
      "glossaryVersion": "urn:example:glossary:1",
      "status": "draft",
      "qualityAttribute": "urn:example:quality:performance-efficiency",
      "businessGoal": "urn:example:goal:make-adoption-decision",
      "owner": "urn:example:role:human-owner",
      "rationale": "검토자가 올바른 변경 근거를 기다리지 않고 비교하도록 한다.",
      "priority": {"importance": "H", "achievementRisk": "M", "status": "proposed"},
      "scenario": {
        "source": "urn:example:role:reviewer",
        "stimulus": "승인 후보의 근거 판 조회",
        "environment": {
          "mode": "normal_with_concurrent_sync",
          "workloadRef": "urn:example:workload:review-plus-sync-v1"
        },
        "artifact": "urn:example:service:evidence-board",
        "response": "요구한 버전에 대해 검증된 근거 카드가 렌더되고 사용 가능해진다.",
        "responseMeasure": ["timely_correct_2s", "timely_correct_5s", "unauthorized_adoptions"]
      },
      "workload": {
        "arrivalModel": "open",
        "offeredRate": {"value": 5, "unit": "req/s"},
        "requestMix": {"evidenceRead": 0.8, "syncWrite": 0.2},
        "graphTriples": {"value": 10000, "unit": "count"},
        "datasetHash": null,
        "baselineCommit": null,
        "resourceProfile": null,
        "cacheMode": "warm",
        "externalDependencies": "pinned_in_test_manifest",
        "status": "proposed"
      },
      "population": {
        "entity": "logical_evidence_read_request",
        "cohort": "valid_requests_started_in_window",
        "include": "all_authorized_evidence_reads",
        "exclude": "only_prespecified_invalid_input",
        "dedupKey": "logical_request_id",
        "retryPolicy": "include_in_original_request_wall_time",
        "timeout": {"value": 10, "unit": "s"},
        "failurePolicy": "count_as_not_good",
        "lateCompletion": "after_deadline_not_good",
        "denominator": "count_distinct_eligible_request_id"
      },
      "measurement": {
        "clock": "client_monotonic",
        "startEvent": "request_submitted",
        "endEvent": "verified_evidence_card_usable",
        "oracle": "urn:example:testoracle:sealed-expected-paths",
        "method": "instrumented_client_plus_independent_graph_oracle",
        "window": {
          "type": "fixed_test",
          "warmup": {"value": 60, "unit": "s"},
          "duration": {"value": 600, "unit": "s"},
          "drain": {"value": 10, "unit": "s"},
          "minimumEligibleRequests": 1000,
          "zeroDenominator": "no_data",
          "missingObservation": "invalidate_if_instrumentation_failure"
        },
        "metrics": [
          {"id": "timely_correct_2s", "formulaId": "good_within_threshold/v1",
           "threshold": {"value": 2, "unit": "s"}, "unit": "1"},
          {"id": "timely_correct_5s", "formulaId": "good_within_threshold/v1",
           "threshold": {"value": 5, "unit": "s"}, "unit": "1"},
          {"id": "unauthorized_adoptions", "formulaId": "count_violations/v1",
           "unit": "count"},
          {"id": "completed_latency_p95", "formulaId": "nearest_rank/v1",
           "p": 0.95, "unit": "s", "use": "diagnostic_only"}
        ],
        "statistics": {
          "acceptanceBasis": "observed_cohort_ratio",
          "generalizationClaim": "none",
          "repeatPolicyRef": null
        }
      },
      "acceptance": {
        "mode": "all_mandatory",
        "limits": [
          {"metric": "timely_correct_2s", "op": ">=", "value": 0.95, "unit": "1", "mandatory": true},
          {"metric": "timely_correct_5s", "op": ">=", "value": 0.99, "unit": "1", "mandatory": true},
          {"metric": "unauthorized_adoptions", "op": "==", "value": 0, "unit": "count",
           "mandatory": true, "populationRef": "urn:example:population:all-adoption-attempts"}
        ],
        "thresholdBasis": "illustration_only_not_found_actual_user_threshold",
        "approvedBy": null,
        "approvedAt": null
      },
      "verification": {
        "testSpec": "urn:example:test:QS-P01-v1",
        "testRun": null,
        "codeCommit": null,
        "rawEvidenceHash": null,
        "result": "not_run"
      },
      "governance": {
        "author": "urn:example:agent:builder",
        "reviewer": null,
        "conflicts": ["QS-F01", "QS-T01", "QS-S01"],
        "openQuestions": ["실제 운영 부하와 허용 지연은 얼마인가?",
                          "실제 데이터셋 hash와 기준 커밋은 무엇인가?",
                          "독립 반복 기준 및 승인 시도 모집단의 별도 시험창은 무엇인가?"],
        "sourceUrls": [
          "https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf",
          "https://sre.google/workbook/implementing-slos/",
          "https://www.nasa.gov/reference/4-2-technical-requirements-definition/"
        ]
      }
    }

예시의 보안 가드레일은 조회 모집단과 다르므로 전용 populationRef의 구체 시험 및 검증 결과가 별도로 있어야 한다. 조회 1,000건을 승인 시도 1,000건으로 재사용해서는 안 된다. 실무 구현에서는 가급적 QS-S01에 보안 시나리오를 독립 등록하고 QS-P01이 그 합격 판정을 참조한다. 위 JSON은 제안한 구조의 의미를 보여주기 위한 것으로 실제 측정이나 스키마 검증을 실행하지 않았다.

### 7.2 그래프의 스키마와 인스턴스, 추적 경로

W3C SPARQL 1.1 Query Language(2013), RDF 데이터셋의 GRAPH 패턴과 property paths: https://www.w3.org/TR/sparql11-query/ ; W3C PROV-O(2013), 엔티티·활동·에이전트와 생성/사용/귀속 관계: https://www.w3.org/TR/prov-o/ ; W3C SHACL(2017), RDF 그래프 제약 검사: https://www.w3.org/TR/shacl/

[제안] 기존 온톨로지에 대응시키되 기존 ID/관계의 변경을 전제로 하지 않는다. 스키마 수준에는 QualityScenario, MetricDefinition, WorkloadProfile, AcceptanceLimit, Evidence, Verdict, Assumption, Question 등의 클래스(TBox)와 관계(RBox)를 명시한다. 인스턴스 수준(ABox)에는 개별 발화/요구/결정/시험/증거를 기록한다. 용도별 named graph(요구, 설계, 실행 증거, 판정, 용어집)는 구별하고 검증은 허용된 그래프와 일치하는 snapshot에서 수행한다. 동기화 시점과 그래프 버전을 명시한다.

제안 경로(화살표의 방향은 관계의 의미이며 실제 스키마에 매핑 필요):

    Utterance --expresses--> Requirement --refinedAs--> QualityScenario
    QualityScenario --hasMetric--> MetricDefinition --hasLimit--> AcceptanceLimit
    QualityScenario --hasWorkload--> WorkloadProfile
    Requirement --addressedBy--> Decision --realizedBy--> DesignPiece
    DesignPiece --implementedBy--> CodeChange
    QualityScenario --verifiedBy--> TestSpec --executedAs--> TestRun
    TestRun --testsChange--> CodeChange
    TestRun --producedEvidence--> Evidence --supports--> Verdict
    Verdict --judges--> QualityScenario
    Verdict --approvedBy--> Agent
    CodeChange --authoredBy--> Agent

도달성 자체는 사실의 참을 보장하지 않으므로 관계 유형, 버전, 증거 생성자, 시험의 정답 조건도 함께 검사한다. 텍스트에 같은 ID가 들어 있다는 이유로 간선이 존재하는 것으로 치환하지 않는다. 기존 ontology 명칭은 사용자 프로젝트가 승인한 용어집에 맞춰 매핑하며 신규 제안 이름을 무단 표준화하지 않는다.

예를 들어 다음 SPARQL은 특정 스냅샷의 요구에서 시나리오·설계·코드·시험 증거까지 연결된 경로를 찾는 골격이다. 실제 명명 그래프와 술어는 프로젝트와 맞춰야 한다. 코드·증거의 해시 일치 및 승인자 검사는 §7.3에 추가하며 이 쿼리만으로 채택하지 않는다.

    PREFIX qa: <urn:example:qa:>
    SELECT DISTINCT ?req ?qs ?change ?run ?evidence
    WHERE {
      GRAPH <urn:example:graph:requirements:v1> {
        ?req qa:refinedAs ?qs .
      }
      GRAPH <urn:example:graph:design:v1> {
        ?req qa:addressedBy/qa:realizedBy/qa:implementedBy ?change .
      }
      GRAPH <urn:example:graph:tests:v1> {
        ?qs qa:verifiedBy/qa:executedAs ?run .
        ?run qa:testsChange ?change ;
             qa:producedEvidence ?evidence .
      }
    }

코드가 바뀌면 ?change 및 적용 commit을 기준으로 영향받는 모든 요구·설계·시험 판정을 다시 계산한다. 표시는 valid, stale, missing, conflicting 등 증거 상태를 구별한다. 이 구현안의 실제 실행 성능: not found.

### 7.3 약한 에이전트용 기계적 채움 규칙

SHACL은 데이터 그래프에서 지정한 shape의 위반 여부를 검사할 수 있다. 예시로 cardinality, datatype, nodeKind, in, SPARQL constraint를 조합할 수 있다. 출처: https://www.w3.org/TR/shacl/ (§4.2 및 SPARQL-based constraints). 다음은 자체 shape 일부(Turtle), 승인된 시나리오의 필수 조건을 나타낸다. 전체 스키마나 실행 검증 결과는 아니다.

    @prefix qa: <urn:example:qa:> .
    @prefix sh: <http://www.w3.org/ns/shacl#> .
    @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

    qa:ApprovedScenarioShape a sh:NodeShape ;
      sh:targetClass qa:ApprovedScenario ;
      sh:property [ sh:path qa:source ; sh:minCount 1 ; sh:nodeKind sh:IRI ] ;
      sh:property [ sh:path qa:stimulus ; sh:minCount 1 ; sh:datatype xsd:string ; sh:minLength 1 ] ;
      sh:property [ sh:path qa:environment ; sh:minCount 1 ; sh:nodeKind sh:IRI ] ;
      sh:property [ sh:path qa:artifact ; sh:minCount 1 ; sh:nodeKind sh:IRI ] ;
      sh:property [ sh:path qa:response ; sh:minCount 1 ; sh:datatype xsd:string ; sh:minLength 1 ] ;
      sh:property [ sh:path qa:responseMeasure ; sh:minCount 1 ; sh:nodeKind sh:IRI ] ;
      sh:property [ sh:path qa:approvedBy ; sh:minCount 1 ; sh:nodeKind sh:IRI ] .

위 shape는 단순 필드 존재 검사다. 공백·placeholder·null에 해당하는 값, 용어집 미등록 IRI, 알려진 근거와 불일치, 승인·작성 주체 동일, 코드 해시 불일치, 참조 그래프 버전 차이, 측정식·단위 부정합은 추가 검증이 필요하다. ABox의 open-world 추론과 명시된 검증 데이터셋에서의 closed-world적인 무결성 검사 목적을 구별한다. SHACL 통과는 시나리오 목록 완전성 및 실제 성능의 증명이 아니다.

권한 분리 근거: NIST Joint Task Force(2020), SP 800-53 Rev.5, AC-5 Separation of Duties, 권한을 업무 분리에 맞춰 정의·문서화한다. https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf . 이를 AI 작성자/검토자에 적용하는 다음 규칙은 프로젝트 제안이며 NIST가 AI 에이전트 이름의 차이만 요구하는 것은 아니다.

    IF required_field_missing OR unresolved_mandatory_question:
        return NEEDS_REFINEMENT
    IF unknown_glossary_id OR incompatible_unit OR invalid_measurement_contract:
        return INVALID_SPEC
    IF threshold_approval_missing:
        return PENDING_DECISION
    IF evidence_missing OR evidence_stale OR tested_commit != candidate_commit:
        return NOT_VERIFIED
    IF mandatory_limit_violated:
        return FAIL
    IF author_principal == approver_principal OR reviewer_not_authorized:
        return APPROVAL_DENIED
    IF independent_review_passed AND all_mandatory_limits_passed:
        return READY_FOR_HUMAN_ADOPTION
    ELSE:
        return PENDING_REVIEW

동일 변경의 작성·검토 권한은 런타임에서 강제하고 별칭/공유 토큰으로 회피되지 않는 실제 principal 단위로 분리한다. 별개 모델 호출만으로 검토 독립성이 확보된다고 가정하지 않는다. READY_FOR_HUMAN_ADOPTION은 자동 채택이 아니라 사람 판정 대기이며 사람의 채택도 버전·근거와 함께 기록한다. 금지된 자기승인 요청은 상태 변경 전에 거부한다. 출처(권한 분리 원리): https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf

## 8. 완전성·추적성·검증률의 자체 지표 정의

[제안] 문서 분량을 품질로 점수화하지 않는다. 확인 가능한 사실과 요구 경로를 분모로 정의하되 이 지표는 전체 세계의 완전성을 증명하지 않는다. NASA의 검증 가능성과 양방향 추적성, SEI의 누락 위험 연구를 적용한 지표이며 해당 공식이 ISO 원문에 규정됐다는 근거는 not found. https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.sei.cmu.edu/documents/771/2006_005_001_14783.pdf

| 지표 | 식(비율, 0~1) | 분모 및 해석 |
|---|---|---|
| 알려진 사실 기재율 | $C_f=|F_{\rm verified\ written}|/|F_{\rm required\ known}|$ | 승인된 근거에서 확인한 기재 대상 사실의 집합; 문서에 올바른 의미/버전/근거 링크가 있는 사실만 분자 |
| 필수 필드 검증률 | $C_s=|K_{\rm valid}|/|K_{\rm mandatory}|$ | 고정 스키마 및 시나리오 버전의 필수 필드 집합; 미정, placeholder, 단위 오류 제외 |
| 추적 경로 충족률 | $C_p=|R_{\rm valid\ paths}|/|R_{\rm expected}|$ | 해당 기준판의 검증 대상 요구사항; 요구마다 명시된 필수 경로와 버전·관계·정답 검증이 모두 충족된 경우만 분자 |
| 시험 계약 충족률 | $C_t=|S_{\rm passed}|/|S_{\rm mandatory}|$ | 필수 시나리오 버전 집합. fail, not_run, invalid, stale, no_data는 분자 제외 |
| 동기화 정합률 | $C_d=|D_{\rm matched}|/|D_{\rm expected}|$ | 사전에 정의한 변경·관계·설계 대응 단위 중 현재 기준 버전과 일치한 수 |
| 승인 무결성 위반률 | $V_a=|A_{\rm violating}|/|A_{\rm committed}|$ | 실제 채택 이벤트 중 정책 위반 비율; 거부해야 할 시도의 거부 성공률도 별도 기록 |

$|\cdot|$는 집합의 원소 수 [건]다. $F,K,R,S,D,A$는 표의 각 모집단에 해당하는 ID 집합이며 아래첨자는 그 안의 조건 충족 부분집합이다. 집합 구축 규칙·스냅샷·판정 오라클 버전을 저장한다. 모든 분모는 0일 때 no_data이다. 예를 들어 known facts가 5개이고 올바른 기록이 4개면 $C_f=0.8$이나 애초에 10개의 사실을 놓쳤을 수 있다. 이를 전체 지식의 80%라고 표현하지 않는다. 시나리오 목록에서 요구 누락을 찾는 작업과 인스턴스 필드 완성 검사는 별개다.

[제안] 검증을 위한 알려진 사실 목록은 작성 에이전트가 자신의 결과만 읽고 만들지 않도록 원 발화·승인된 결정·로그·기준 코드의 독립 추출 결과를 합쳐 동결하고, 누락되거나 서로 충돌한 사실은 별도 검토한다. 길이, 노드 수, 연결 수는 그 자체로 합격 기준이 아니다. 이 지표를 실제 에이전트 평가에 적용한 실험: not found.

## 9. 도입 순서와 자체 실증 계획

1. 발화 원문과 품질 시나리오를 별개 노드로 두고 일반 패턴→구체 시나리오 매핑을 시작한다. 문장·필드·용어집·측정 계약 검증기를 먼저 만든다.
2. 정상 조회, 그래프 기록 복구, 설계-코드 동기화, 독립 승인, 변경 가능성이라는 핵심 사용자 목적에 시나리오를 붙인다. 상위 후보를 정제하되 안전·무결성 필수 조건을 득표에서 제외하지 않는다.
3. 기존 기능과 동일한 고정 데이터·기준 커밋으로 관측 분포를 확보한다. 실제 사용자의 목표·자원 비용·기한을 근거로 임계값 초안을 승인 대기함에 보낸다.
4. 정답이 있는 독립 테스트 집합을 구축한다. 버전 충돌, 누락 간선, 잘못된 간선, 구식 시험, 공유 작성자, 그래프 업데이트 중 장애, 큐 폭증, 외부 의존 지연을 시험군으로 구분한다. 검증 실패 이유와 시험 오라클을 기록한다.
5. 작성 에이전트와 검토 에이전트/권한 분리 및 마지막 사람 승인을 강제하고 설계-코드-시험 그래프 경로에 버전 검사를 둔다.
6. QAS를 도입하기 전후에 동일 요청 세트 및 동일 리소스 조건에서 비교한다. 대조군에는 현행 요구 작성 방식, 실험군에는 QAS+측정 계약을 적용한다. 작성·검토 시간, 누락 필드, 잘못된 채택, 재작업, 사용자 목표 달성, 실제 성능을 따로 측정한다. 같은 사례에 대한 두 방식의 차이와 불확실성을 보고하며, 같은 사람이 두 방식을 평가하는 순서 효과 및 에이전트 모델 버전 변화도 통제한다. 내부 시험에 실제 고장과 실패를 포함한다. 도입 여부는 효과 크기와 비용을 확인한 뒤 정한다.

이는 실행 계획의 제안이며 원전에서 이 팀을 대상으로 검증한 결과가 아니다. 관련 원리: https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf ; https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf ; https://sre.google/workbook/implementing-slos/ ; https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/

## 10. 증거 부족과 최종 판정

| 조사 항목 | 판정 |
|---|---|
| SEI QAS의 6요소, 정제 표 및 QAW 8단계 | 확인(공개 원문) |
| 투표 결과와 정량 산출물 | 확인(제조 QAW, ATAM 분석 및 클라우드 보안 사례) |
| 지연, 가용성, 처리량의 수학 정의와 구체 계측 설계 | 확인(공개 실무 지침 및 명시된 자체 정의) |
| ISO/IEC 25023:2016 전체 지표 원문 및 ISO/IEC 25010:2023 전체 조항 | not found (공개 공식 설명은 확인, 유료 전문 미확인) |
| 모든 시스템에 공통인 ms, 가용성 %, 용량 합격 숫자 | not found; ISO 공개 초록도 제품별 값 설정을 설명. https://www.iso.org/standard/35747.html |
| QAW가 실제 운영 성능을 얼마나 개선하는지 통제된 인과 효과 및 AI 에이전트팀에서의 재현 | not found |
| 해당 개발관리 시스템의 실제 대표 부하, 현행 지연, 장애율, 적절한 임계값, 영향 범위, 실험 효과 | not found (사용자 설명 외 실제 계측 미제공) |
| 그래프 템플릿·검사기 및 예시 YAML/JSON의 실행 적합성 | 본 보고서는 JSON 직렬화, SPARQL, SHACL의 설계 예시만 제시. 실제 실행 검증은 하지 않음 |

조사 제약: Deep Research는 사용하지 않았다. 일반 웹 검색에서 SEI·ISO·NASA·W3C·Google의 원문, 논문 및 공개 보고서 본문을 확인하였다. PDF 페이지 시각 확인은 ATAM p.18(인쇄 페이지)에서 성공했으나 QAW 및 일부 사례 PDF 화면 렌더가 캐시 오류로 실패하여 해당 수치와 표는 웹 도구가 반환한 본문 텍스트를 근거로 삼았다. 전수 체계적 문헌고찰은 아니며, not found는 이번 검색의 범위에 국한된다. 새로운 프로젝트 스키마·예시 임계값·검증 방식은 작성자가 제안했으며 인간의 승인 전에는 초안이다.

## 11. 최종 적용 권고 — 근거 매핑

| 우리 시스템에 적용할 권고 | 분류 및 채택 이유 | 근거 URL |
|---|---|---|
| 발화→여섯 요소 QAS→측정 가능한 요구로 승격 | 채택 권고. 문장·환경·측정의 명료화 | https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 제품 품질 분류를 용어집 IRI로 통일, 보편적 합격 수치 금지 | 채택 권고. ISO 모델과 조직별 측정 계약의 구별 | https://www.iso.org/standard/78176.html ; https://www.iso.org/standard/35747.html |
| 실제 사용자 목적→지표→시험 연결 | 채택 권고. 의미 없는 숫자 방지 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://sre.google/workbook/implementing-slos/ |
| QAW 축소판, 상위 시나리오 정제, 미상 질문을 인간 최종 판정에 제공 | 조건부 도입. 원전 절차는 근거 있으나 1인+AI 구조의 효과 not found | https://sei.cmu.edu/documents/716/2003_005_001_14249.pdf ; https://portal.findresearcher.sdu.dk/files/212907724/thesis_final.pdf |
| 원시 시나리오·미매핑·분석 불가 항목을 보존하고 누락 점검 | 채택 권고. 실제 사례에서 불완전 시나리오 및 누락 위험 발견 | https://resources.sei.cmu.edu/asset_files/TechnicalReport/2001_005_001_13868.pdf ; https://www.sei.cmu.edu/documents/771/2006_005_001_14783.pdf |
| 전체 유효 요청 기한 성공률과 정확성·오류·분위수를 함께 평가 | 채택 권고. 실패 제외 및 평균 오용 방지 | https://sre.google/workbook/implementing-slos/ ; https://sre.google/sre-book/service-level-objectives/ ; https://prometheus.io/docs/practices/histograms/ |
| 분위수 estimator, 측정창 및 데이터 분모 동결 | 채택 권고. 산출값 재현 및 분포 집계 | https://doi.org/10.1080/00031305.1996.10473566 ; https://prometheus.io/docs/practices/histograms/ |
| 열린/닫힌/혼합 부하와 정상·콜드·과부하·장애 모드를 따로 시험 | 채택 권고. 성능 측정의 환경 의존성을 드러냄 | https://www.usenix.org/legacy/event/nsdi06/tech/full_papers/schroeder/schroeder_html/ ; https://sre.google/sre-book/service-best-practices/ |
| 무결성과 보안은 필수 가드레일로 유지, 성능과 다목적 절충 기록 | 채택 권고. ATAM의 민감·절충 분석 및 권한 분리 | https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf ; https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf |
| 알려진 사실·정합한 경로·검증된 필수 시나리오를 각각 집계 | 조건부 도입. 자체 지표이므로 분모 동결 및 독립 오라클 실증 필요 | https://www.nasa.gov/reference/4-2-technical-requirements-definition/ ; https://www.sei.cmu.edu/documents/771/2006_005_001_14783.pdf ; https://www.sei.cmu.edu/blog/using-scenario-based-architecture-analysis-to-inform-code-quality-measures/ |
| SHACL 필드 검사, SPARQL 버전 지정 경로, PROV 기반 생성·승인 관계 | 채택 권고. 구현 언어·스키마는 기존 온톨로지에 맞게 매핑 | https://www.w3.org/TR/shacl/ ; https://www.w3.org/TR/sparql11-query/ ; https://www.w3.org/TR/prov-o/ |
| 작성자와 승인자의 실제 권한 분리, 사람의 마지막 채택 | 채택 권고. 사용자 운영 제약 및 분리 원칙 | https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf ; https://www.nasa.gov/reference/4-2-technical-requirements-definition/ |
| 실패 0건을 확률 0으로 오인하지 않으며 독립 시험 가정 검토 | 채택 권고. 작은 표본과 미관측 실패의 한계 | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm ; https://epics.uni-paderborn.de/publications/2011_faniyi_wicsa2.pdf |
