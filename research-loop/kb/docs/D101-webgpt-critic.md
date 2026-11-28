---
id: D101-webgpt-critic
question_id: D101
domain: development-management
source: webgpt-critic
title: 유지보수 변경에서 다시 검토할 개발 단계 고르기
origin: platform_all/factory_automation_mvp_web/claude/vcca-two-modes-design-20261127.md — 기존 제품에 초기 개발 흐름을 반복 실행
---
# D101 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D101 비판 연구보고서 — 선택적 재검증을 믿으면 안 되는 조건과 실패 검출 계약

- 조사일: 2026-11-29 (KST).
- 관점: 반대 증거, 무효 결과, 재현 실패, 잘못된 지표, 숨은 가정, 반대 결론의 성립 조건에 한정.
- 비교 대상: 같은 저장소 master의 research-loop/results/D101/webgpt.md를 GitHub 연결을 통해 읽음. 확인한 blob SHA: 735cf73abac45b0afc6be9327f96ad02619cd8b4. 기존 조사의 NASA, PROV, Bazel, Ekstazi, RecovAr, Django 중심 일반론을 반복하지 않고 추가 문헌 및 다른 실제 사례를 우선 선정했다.
- 조사 방식: 일반 웹 검색, 공개 논문 원문·저자본·공식 자료 열람, GitHub issue/PR/CI 메타데이터 확인, 로컬 Ninja 최소 사례 직접 재현. Deep Research 미사용.
- 판정: **선택적 재검증을 전수 검증의 안전한 대체물로 승격할 증거는 부족하다. 영향 후보 추천에는 조건부 사용 가능하나, 검증 생략 허가는 별도 반증 시험을 통과해야 한다.**
- 표기: [확립]은 정의·수학적 귀결 또는 규격의 명시 범위, [실증]은 특정 연구의 관측, [실무]는 공개 도구의 동작·문서, [논쟁]은 기준·해석에 민감한 판단, [제안]은 D101용 검증 계약, [직접 재현]은 이번 채팅에서 실제 실행한 관측이다. not found는 본 조사 범위에서 찾지 못했다는 뜻이지 존재하지 않는다는 증명이 아니다.

## 0. 반대 측 결론

선택적 재검증의 문제는 전이 폐쇄 알고리즘의 속도가 아니다. 가장 위험한 실패는 **그래프가 모르는 의존성, 실행 도중 바뀌는 의존성, 오래된 테스트 오라클, 그리고 그럴듯하게 복원된 결정 이유를 현재의 확실한 증거로 승인하는 것**이다.

독립 연구에서 정적 회귀 테스트 선택은 리플렉션에 의해 실제로 선택해야 할 테스트를 놓쳤고, 다른 비교에서는 테스트 개수의 큰 감소에도 전체 실행 시간이 늘어난 리비전이 있었다. 또 테스트 결과가 불안정하거나 과거 실행 환경을 재현하지 못하면 전수 테스트조차 완전한 정답지가 되지 않는다. 각각의 실증 범위는 아래에서 제한한다.
출처: https://doi.org/10.1145/2950290.2950361 ; https://par.nsf.gov/servlets/purl/10352312 ; https://doi.org/10.1145/3428270 ; https://web.cs.ucdavis.edu/~rubio/includes/icse23.pdf

이번 조사에서는 공개 Ninja 결함을 기반으로 실제 출력이 오래된 상태로 남는 경우를 직접 확인했다. 실행 종료 코드가 성공이고 누락 의존성 검사도 문제를 찾지 못했지만 결과값은 잘못되었다. 이 현상은 그래프 기반 검증에서 단순히 green 상태와 명시 링크의 존재를 증거로 취급하면 안 되는 구체적인 반례다(6절).
원 사례: https://github.com/ninja-build/ninja/issues/2641 ; 수정: https://github.com/ninja-build/ninja/pull/2749

[제안] 다음 주장들을 서로 다른 가설로 관리한다.

| 주장 | 반증 조건 | 판단 |
|---|---|---|
| 영향 그래프가 실제 영향을 충분히 포착한다 | 독립 확인된 의존 경로가 그래프에 없고 선택도 하지 않음 | 일반적 보장 미확립 |
| 전이 폐쇄로 안전하게 생략 가능하다 | 간선 동적 추가, 부정 의존, 환경 변화에서 누락 | 조건부일 뿐 |
| 재검증 대상 감소가 검토시간 절감이다 | 분석·근거 확인·재작업 비용이 절감 시간을 초과 | 실험 전에는 미확립 |
| 원문 링크 또는 digest가 일치하면 근거가 현재도 유효하다 | 범위·판정 기준·실행 입력 누락 또는 더 이상 적합하지 않은 원문 | 잘못된 충분조건 |
| LLM이 당시 의사결정을 복원한다 | 동시대 원문 없이 타당한 새 설명을 생성 | 역사 복원과 새 추론 분리 |

## 1. (a) 조작적 정의: 선택, 생략, 증거 승계는 각각 다른 결정이다

### 1.1 관측 단위와 시간 경계

[제안] 변경 c는 이전 기준선 b0와 후보 기준선 b1의 불변 쌍이다. 관측 단위는 (c, a, q)이며 a는 논리 산출물 ID, q는 검증할 주장/계약이다. 동일 문서가 서로 다른 주장을 담으면 별도 단위로 센다. 동일 단위를 여러 경로로 도달해도 한 번만 센다. 사람이 하는 검토시간의 단위는 변경 c다. 변경 종류는 기능, 요구사항, 오라클, 설정, 의존 패키지, 데이터, 문서, 외부 출처, 배포 계약으로 사전 분류한다.

| 기호 | 의미 | 단위 |
|---|---|---|
| U_c | 변경 직전 등록된 적격 주장-산출물 쌍 및 후보의 신규 쌍 | 쌍의 집합 |
| I_c* | 독립 감사로 재검증 필요가 확인된 쌍 | U_c의 부분집합 |
| S_c | 실제 선택되어 검토/실행 대상으로 들어간 쌍 | 집합 |
| B_c | 보류/차단된 쌍(현재 적합으로 승인하지 않음) | 집합 |
| K_c | 중요 안전·계약 등 필수 재검증 쌍 | 집합 |
| Q_c | 현재 증거로 승인한 쌍 | 집합 |
| t_c | 후보 선택을 고정한 시점 | UTC timestamp |
| t_a | 감사 시점 | UTC timestamp |
| H_c | 실제 사람 작업시간 합 | 사람·분/변경 |
| W_c | 선택 개시부터 승인/보류까지 경과시간 | 분/변경 |

S_c와 B_c가 겹칠 수 있으나 B_c를 완료된 재검증으로 세지 않는다. 동일 산출물을 확인하고 결과가 예전과 같아도 재검증이 필요했다면 I*에 속할 수 있다. 변경된 파일 목록만을 정답으로 쓰지 않는다. 변경되지 않았지만 영향을 받은 산출물이 핵심 양성이다. 반대로 수정된 파일 전부가 해당 요구와 인과적으로 연결되었다고 간주하지 않는다. 여러 작업이 하나의 커밋으로 섞인다는 실증 근거는 Herzig 등의 연구(3절)다.
출처: https://www.microsoft.com/en-us/research/publication/the-impact-of-tangled-code-changes-on-defect-prediction-models/

선택 시점 t_c에 사용 가능한 정보는 고정된 diff, 당시 요구·테스트·결정 버전, 기존 관측 의존성, 후보의 정적 분석과 알려진 환경/데이터 manifest뿐이다. 새로운 후보 실행을 이용해 추가 간선을 찾는 방법은 허용하되 그 비용을 기록하고 별도 실험 팔로 둔다. 사후 CI 결과, 나중에 추가된 회귀 테스트, 수정 PR, 리뷰 결론, 미래의 이슈 수정 텍스트는 정답 생성에만 사용한다. 공개 자료 편집 이력을 복원하지 못하면 해당 필드의 시간 적격성은 unknown이다.

### 1.2 관측된 실패와 위험한 승인

[제안] 기본 보고 지표에 다음을 추가한다.

$$
FN_c=|I_c^*\setminus S_c|,\quad
Unsafe_c=|I_c^*\cap Q_c\setminus S_c|,\quad
Deferred_c=|I_c^*\cap B_c|.
$$

FN은 실제로 선택하지 않은 영향 쌍 수, Unsafe는 그중 현재 적합으로 승인해버린 쌍 수, Deferred는 필요한데 보류된 쌍 수(단위 모두 개/변경). 단순한 전수 보류는 Unsafe=0을 만들 수 있지만 완료된 작업이 아니므로 Deferred와 W를 함께 측정한다. 승인 이후 실행된 검증이 실패해도 이미 내보낸 게시물의 위험 노출은 사라지지 않는다.

정답이 충분히 확정되지 않았을 때는 확인된 양성 L_c, 확인된 음성 N_c, 미판정 X_c를 구분하며 세 집합은 U_c를 분할한다. 확인된 양성과 미판정이 실제 양성의 가능한 범위를 이룬다고 가정하면:

$$
|L_c\setminus S_c|\le FN_c^{true}\le |(L_c\cup X_c)\setminus S_c|.
$$

단위는 개/변경. 하한과 상한은 주어진 분할에 대한 집합의 직접 계산이지 확률적 신뢰구간이 아니다. 미판정 건을 무조건 음성으로 집계하면 안전성을 과대평가한다. 정답 판정자가 두 명이면 독립 라벨을 먼저 기록하고 불일치 수/전체 평가 쌍 수를 공개한다. 합의 뒤에도 모르는 것은 X로 남긴다.

### 1.3 표준 준수와 기술적으로 올바른 결정의 혼동

[확립/실무] in-toto Specification v1.0.0(2023)의 범위는 공급망 단계와 행위자 및 산출물 무결성 검증이다. 해당 규격은 부적절한 공급망 절차 자체를 판단·차단하는 것이 목표가 아니고, 유효기간 안의 이전 layout 재사용에 대한 보호도 내재하지 않는다고 명시한다. 그러므로 정상 서명은 최신 승인이나 제품의 의미적 적합성을 충분히 증명하지 않는다.
출처: https://github.com/in-toto/specification/blob/master/in-toto-spec.md

[제안] 다음 네 검사를 분리한다. (i) 원문 동일성, (ii) 원문이 주장에 실제로 해당하는지, (iii) 현재 기준선에 적용 가능한지, (iv) 실제 판정 권한과 절차의 유효성. 하나라도 미확인이면 current 승인에 사용할 수 없다. 해시가 일치하는 과거 보고서도 새로운 판정 계약을 자동 충족하지 않는다.

## 2. (b) 방법이 실패하는 이유: 그래프의 폐쇄성, 숨은 입력, 증거의 의미

### 2.1 전이 폐쇄는 참된 의존성에 대한 보장이 아니다

[확립: 수학적 조건] 간선을 입력→의존 산출물 방향으로 두자. G_true=(V,E_true)는 정의한 검증 계약에 대한 참 의존 그래프, G_obs=(V,E_obs)는 결정 당시 도구가 관측한 그래프, C는 변경 시드 집합이다.

$$
R_G(C)=\{v\in V:\exists u\in C,\ u\leadsto_G v\},
\quad S=R_{G_{obs}}(C)\cap U.
$$

여기서 경로 길이 0도 허용한다. 참 영향이 I* ⊆ R_Gtrue(C)이고 E_true ⊆ E_obs이며 시드와 U가 완전하면 I* ⊆ S가 성립한다. 증명은 E_true의 모든 경로가 E_obs에도 남는다는 단순 집합 포함 관계다. 반대로 E_true ⊄ E_obs라면 다른 우회 경로가 없는 단 하나의 간선 누락만으로 그 이후 모든 진짜 영향 쌍이 누락될 수 있다. 이는 외부 성능 수치가 아닌 조건부 수학적 결과다.

[제안] 그래프 정확도가 높더라도 영향 정확도를 대신할 수 없다.

$$
Recall_{edge}=\frac{|E_{obs}\cap E_{true}|}{|E_{true}|},\qquad
Recall_{impact}=\frac{|I^*\cap S|}{|I^*|}.
$$

둘 다 무차원 비율이며 분모 0은 NA. 예를 들어 (가상 반례) 변경 시드 s에서 허브 h로 이어지는 필수 간선 1개와 h에서 100개의 필수 산출물로 이어지는 간선 100개가 있다. 여기에 무관한 간선 899개를 추가한다. 필수 첫 간선만 관측에서 누락되면 전체 간선 recall=999/1000=99.9%지만 h와 하위 산출물 100개를 전부 놓친다. 변경된 시드 자체는 재검증 집합 U에서 제외한 설정이면 영향 recall=0/101. 이는 평균 링크 정확도가 안전성을 보장하지 못한다는 구성적 반례다.

[실증] Bezemer, McIntosh, Adams, German, Hassan(2017, Empirical Software Engineering 22, 3117–3148)은 GLib, OpenLDAP, Linux, Qt의 Make 기반 빌드에서 선언과 실제 빌드의 파일·프로세스 관측을 비교하여 120만 건 넘는 미명시 의존 관계를 분석하고 6가지 원인 유형을 식별했다. 이 관계 수는 독립 결함 수나 stale release 수가 아니다. 문서와 사람 판단에 대한 동일 분모의 비율: not found.
출처: https://rebels.cs.uwaterloo.ca/journalpaper/2017/03/07/an-empirical-study-of-unspecified-dependencies-in-make-based-build-systems.html

[실증] Legunsen, Hariri, Shi, Lu, Zhang, Marinov(2016, FSE, pp. 583–594)는 Java 22개 프로젝트 985 리비전에서 정적 클래스/메서드 단위 RTS를 비교했다. commons-math의 2773215→c246b37 변경에서 리플렉션 경로를 정적으로 놓쳐 동적 Ekstazi가 선택한 테스트 9개를 두 정적 방법이 누락했다. 또 compile-testing에서 라이브러리 제외를 적용한 메서드 분석은 비교법의 테스트 2개를 놓쳤다. 동적 실행도 관측하지 않은 경로나 모든 환경에 대한 완전성을 뜻하지 않는다.
출처: https://mir.cs.uiuc.edu/~marinov/publications/LegunsenETAL16StaticRTS.pdf ; https://doi.org/10.1145/2950290.2950361

[제안] 링크의 confidence는 우선순위에만 이용하고 미확인 링크로 인한 생략 허가에는 이용하지 않는다. 필수 경로에서 unknown이면 상위 영역 전수로 승격한다. 특히 에이전트가 새 플러그인, 프롬프트, 데이터셋, 동적 검색·코드 생성, 공통 판정 규칙을 도입할 때는 기존 실행에서 읽었던 파일만으로 폐쇄하지 않는다.

### 2.2 고정 그래프가 아니라 변경 중 학습되는 그래프

[직접 반례의 원형] Ninja #2641의 depfile/dyndep 사례에서 입력은 읽는 순서에 따라 그 시점에 아직 생성 규칙의 산출물로 알려지지 않을 수 있었다. PR #2749는 모든 입력을 방문한 후 각각의 준비 상태를 확인하도록 바꾸었으며 두 회귀 테스트를 추가했다.
출처: https://github.com/ninja-build/ninja/issues/2641 ; https://github.com/ninja-build/ninja/pull/2749/files

[제안] 후보를 발견하는 활동이 그래프 자체를 바꾸는 경우, 선택과 승인 사이에 그래프 고정점을 다시 확인한다.

$$
G^{(k+1)}=G^{(k)}\cup\Delta E^{(k)}\cup\Delta V^{(k)},
\qquad
S^{(k+1)}=R_{G^{(k+1)}}(C^{(k+1)})\cap U.
$$

식은 정점/간선 추가를 뜻하는 약식이다. k는 발견 라운드(무차원 정수), ΔE/ΔV는 새 관측 관계/정점, C는 변경이 확인된 정점 집합이다. 삭제는 이전 간선을 감사용 tombstone과 함께 별도 유지하고 현재 판정의 영향 집합 계산에 필요한 이전 경로를 포함한다. 반복 종료 시 더 이상 발견하지 못했다는 사실은 실제 세계의 모든 의존성이 발견되었다는 증거가 아니다. 동적 생성 결과가 입력을 다시 추가하거나 무한히 바뀔 수 있으면 한도 초과 상태는 unknown/fallback이다.

다음은 의존 관계가 아예 파일 간선으로 나타나지 않을 수 있는 D101용 반증 시험 예시다(제안).

| 숨은 가정 | 고장 주입 | 단순 폐쇄의 실패 |
|---|---|---|
| 존재하는 파일만 의존성이다 | 없던 설정 파일을 새로 만들어 기본값 선택이 바뀜 | 부정 의존(파일 없음) 미기록 |
| 기존 실행에서 읽은 경로가 전부다 | 새 플러그인이나 코드 분기 활성화 | 새 입력·새 테스트 미포함 |
| 동적 의존성은 첫 방문에서 완전하다 | 생성된 간선이 늦게 드러나는 빌드 | downstream 상태를 너무 일찍 current 처리 |
| 상위 산출물의 값이 같으면 의미도 같다 | 허용오차·검증 대상 계약만 변경 | 출력 해시는 같아도 적합성 달라짐 |
| 환경은 동일하다 | 컴파일러·solver·모델·패키지·seed 집합 변경 | 실행 기록 승계 오류 |

실무의 구체적인 위험 근거: ccache 공식 매뉴얼은 특정 헤더를 manifest에서 제외하면 해당 헤더 변화에도 이전 캐시 결과를 얻을 수 있다고 경고하며, 일부 설정에서는 시스템 헤더 변경을 무시한다고 설명한다.
출처: https://github.com/ccache/ccache/blob/master/doc/manual.adoc

### 2.3 테스트 독립성 위반과 오라클의 변질

[실증] Lam, Winter, Wei, Xie, Marinov, Bell(2020, PACMPL 4, OOPSLA, Article 202)은 55개 Java 프로젝트에서 처음 추가된 버전에서도 실행 가능한 flaky test 245개를 추적했다. 184/245(약 75%)는 추가 당시부터 flaky였고, 신규·직접 수정 테스트를 검사하는 정책의 포착 비율은 약 85%였다. 나머지 약 15%는 그 밖의 변화로 flaky 상태가 되었다. 이 값은 전체 테스트의 불안정 비율이나 임의 프로젝트의 누락 확률이 아니다.
출처: https://www-cs.stanford.edu/~anjiang/papers/LamETAL20LongitudinalFlakyTests.pdf ; https://doi.org/10.1145/3428270

[실증/기술보고서] Lam, Zhang, Ernst(2015, University of Washington technical report UW-CSE-15-03-01)는 테스트 간 독립성 위반이 선택·우선순위·병렬 실행에 주는 영향을 조사했다. 개별 테스트의 코드 의존성뿐 아니라 다른 테스트가 남긴 상태나 실행 순서도 검증 입력으로 취급해야 한다는 근거다.
출처: https://homes.cs.washington.edu/~mernst/pubs/deptest-impact-tr150301-abstract.html

[제안] 일정한 코드에서도 테스트 통과가 확률적일 수 있다. 실패확률 p가 동일하고 실행이 독립이라는 제한적 가정 아래 n회 연속 pass 확률은 (1-p)^n 이다. p=0.01, n=10이면 약 90.44%로, 연속 10회 pass가 드문 실패를 제외하지 못한다(가상 산술 예시). p는 실패/실행 확률(무차원), n은 실행 횟수. 실제 독립성·분포를 검증하지 않은 반복에 이 식을 보장으로 사용하지 않는다. 동일 seed로 결정론을 검증하는 시험과 서로 다른 seed/순서로 안정성을 검증하는 시험을 분리한다.

별도로 테스트가 확인하는 주장이 요구사항과 동등하다는 가정도 필요하다. 실패가 없어도 빠진 경계조건 또는 바뀐 요구사항의 시험은 만들어지지 않았을 수 있다. 이 프로젝트에서 테스트 오라클 누락률 및 독립적인 요구사항 위반률: not found.

### 2.4 원문이 살아 있어도 원래 결정을 복원하지 못할 수 있다

[확립: 식별 불가능성] 동일한 관측 기록 O로 이어질 수 있는 상이한 원래 결정 이유 d1,d2가 존재한다면, O만 보는 추정 함수 f(O)는 두 상황을 모두 정확히 구별할 수 없다. 수학적으로 관측 사상 g가 비단사(g(d1)=g(d2), d1≠d2)이면 역함수가 유일하지 않다. 추론 모델을 바꾸어도 누락된 사실 자체는 자동으로 관측되지 않는다.

[실증] Zhou, Li, Liang, Zhang, Shahin, Li, Yang(2026, ACM Transactions on Software Engineering and Methodology 35(8), Article 225; 2025 preprint)은 100개 아키텍처 문제에서 다섯 LLM과 세 프롬프트 전략을 평가했다. 전문가 기록의 주장과의 일치 precision 0.267–0.278, recall 0.627–0.715, F1 0.351–0.389였다. 전문가가 언급하지 않은 내용 가운데 유용한 새 논거도 상당했고, 전략별 분류에서 전체 생성 논거 중 불확실 4.12–4.87%, 오도 가능 1.59–3.24%가 보고되었다. 이는 새로운 의사결정 조언과 과거 실제 이유의 복원이 다르다는 사례다. 전문가 기록이 불완전할 수 있으므로 낮은 일치 precision을 곧바로 거짓 정보 비율로 해석할 수 없다. 저자들은 웹 검색 에이전트의 원 데이터와 미러 콘텐츠에 의한 누출 가능성도 제한점으로 기술했다.
출처: https://arxiv.org/abs/2504.20781 ; https://doi.org/10.1145/3785010

[제안] 결정 d의 필수 원자적 주장 A_d(선택, 대안, 당시 제약, 이유, 승인, 반대 의견, 결과)를 정의하고 각 주장에 대해 동시대 출처와 정확한 구간이 실제로 지지하는지 판정한다.

$$
P_{historic}=\frac{\#\text{당시 근거에 의해 지지되는 복원 주장}}{\#\text{역사적 사실로 확정 출력한 주장}},
\qquad
R_{historic}=\frac{\#\text{정확히 복원된 필수 주장}}{\#\text{독립적으로 확인된 필수 주장}}.
$$

분모는 중복 제거한 원자 주장 수, 결과는 비율, 분모가 0이면 NA. 원 기록이 없는 경우 복원 가능한 범위 자체가 not found다. 모델이 새로운 합리적 이유를 만들면 inferred/proposed로 기록하고 역사적 사실 분자에 넣지 않는다. 원문과 충돌하는 주장 수, 출처 부재 확정 주장 수, abstain 수를 각각 함께 기록한다. 원문 복원·근거 적격성·현재 채택 여부가 다른 상태여야 한다.

## 3. (c) 정량적 반대 증거 및 잘못된 전이

### 3.1 관측값의 분모와 이전 가능성

| 연구(저자, 연도, 발표처) | 부정 또는 제한적 결과 | 분모/조건과 오용 금지 | 출처 URL |
|---|---|---|---|
| Legunsen et al., 2016, FSE | 정적 두 방법에서 리플렉션으로 9개 테스트 누락; 라이브러리 제외 메서드 방식에서 2개 누락 | Java의 특정 변경과 동적 비교법 기준; 전 개발 산출물 오류율 아님 | https://doi.org/10.1145/2950290.2950361 ; https://mir.cs.uiuc.edu/~marinov/publications/LegunsenETAL16StaticRTS.pdf |
| Shin, Ghosh, Vijayasarathy, 2022, Journal of Systems and Software 186, 111174 | 도구별 평균 테스트 수 감소 86.14–98.13%, 평균 종단간 시간 감소 40.49%이나 일부 리비전은 전수보다 느림; 평균 결함 검출력 8.75% 낮다고 보고 | Java OSS 5개 프로젝트, 4개 도구, 전체 테스트 실행 시간과 돌연변이 검출 기준. 실제 결함 8.75% 누락으로 해석 금지 | https://doi.org/10.1016/j.jss.2021.111174 ; https://par.nsf.gov/servlets/purl/10352312 |
| Bezemer et al., 2017, Empirical Software Engineering | 120만 건 넘는 미명시 의존 분석, 원인 6종 | Make 기반 4개 OSS의 관계 인스턴스; 위험한 승인 비율이 아님 | https://rebels.cs.uwaterloo.ca/journalpaper/2017/03/07/an-empirical-study-of-unspecified-dependencies-in-make-based-build-systems.html |
| Lam et al., 2020, OOPSLA | 신규 테스트만 조사 시 flaky 25% 미포착, 신규·수정 모두 조사해도 약 15% 미포착 | 실행 가능한 발견 flaky test 245개; 전체 테스트 분모 아님 | https://doi.org/10.1145/3428270 |
| Herzig 등, 2015, Empirical Software Engineering, The impact of tangled code changes on defect prediction models | 뒤섞인 버그 수정 7–20%; 평균 최소 16.6% 파일이 잘못 버그 보고서에 연결 | 5개 Java OSS, 저자의 untangling 추정; 결함 유무 이진 분류 모델에서는 뚜렷한 영향이 나타나지 않았음 | https://www.microsoft.com/en-us/research/publication/the-impact-of-tangled-code-changes-on-defect-prediction-models/ |
| Wang, Zou, Wan, Li, Deng, Li, 2024, Journal of King Saud University Computer and Information Sciences 36, 102118 | 6개 방법에 대한 13개 Java 데이터셋 비교에서 자료별 성능 차이, TRAIL 원 방법 재현 제약으로 특징 결합 실험 | 요구사항-코드 링크 복원; 모든 원 방법을 동일하게 재현한 것이 아니며, 변경별 영향 감사가 아님 | https://link.springer.com/article/10.1016/j.jksuci.2024.102118 |
| Xiao, Baltes, Hata, Treude, Kula, Ishio, Matsumoto, 2023, Empirical Software Engineering 28(4) | 변경 가능한 링크 중 14%가 시간이 지나 접근 불능 | GitHub 23,110 저장소에서 수집한 커밋 메시지 링크 18,201,165개 연구의 하위 집합 비율; 모든 근거의 연간 만료율 아님 | https://doi.org/10.1007/s10664-023-10325-8 ; https://ink.library.smu.edu.sg/sis_research/8781/ |
| Zhu, Rubio-González, 2023, ICSE | 1,795개 BugSwarm 산출물 13개월 추적: 62.6% 적어도 한 번 재현 깨짐, 15.3% 여러 차례 깨짐 | 해당 연구의 역사적 결함 산출물; 실험 외부 의존 제거 시 재현성 95% 이상이라는 조건부 결과도 보고 | https://web.cs.ucdavis.edu/~rubio/includes/icse23.pdf |
| Zhou et al., 2026, ACM TOSEM | 전문가 이유와 일치 F1 0.351–0.389, 잠재적 오도 논거 1.59–3.24% | 100개 공개 아키텍처 문제, 5 LLM, 3 전략. 새로운 논거의 유용성과 당시 근거 일치는 다름 | https://doi.org/10.1145/3785010 ; https://arxiv.org/abs/2504.20781 |

주의: 이 표의 값들을 평균 내거나 범위의 최솟값·최댓값을 뽑아 D101 예상 누락률로 사용하는 것은 부적절하다. 분석 단위·분모·대상이 다르다.

### 3.2 서로 다른 선택 도구의 불일치를 정답 누락으로 오인

[실증/논쟁] Shin et al.(2022)의 safety violation 원 정의는 비교 선택 집합 T1,T2에 대해 |T1−T2|/|T1∪T2|이다. precision violation은 분자의 방향만 반대다. 논문 결과에서 STARTS의 Ekstazi 기준 평균 safety violation 0.87%가 보고되었지만, 두 선택 집합이 합치한다고 둘 다 옳다는 뜻은 아니다. 논문이 인정한 중요한 내부 타당성 위협은 변경 파일의 수정되지 않은 메서드까지 변이시킨 것이어서 메서드 수준 HyRTS의 돌연변이 점수가 불리해졌다는 점이다. 동일 파일에 있는 무관한 메서드의 결함을 넣어 검증한다면 파일 수준 선택이 유리할 수밖에 없다.
출처: https://par.nsf.gov/servlets/purl/10352312 (4.1, 5.3, 6, 7절)

[제안] 비교 도구 불일치 지표와 독립 oracle 기반 FN을 별도 칸에 기록한다. 예를 들어 두 도구 모두 실제 양성 x를 선택하지 않으면 불일치=0일 수 있어도 FN≥1이다. 변이 시험에서는 실제 변경 메서드 내부, 변경하지 않았지만 영향을 받는 메서드, 관계없는 메서드의 대조군을 분리하고 독립 전문가가 요구사항상 검출되어야 하는 결함인지 확인한다. 동등 변이 제거 규칙과 분모를 공개한다.

### 3.3 경제성의 반대 결론이 성립하는 조건

[제안] 선택법의 전체 사람 작업시간을 다음처럼 원장화한다.

$$
H_{sel}=H_{extract}+H_{maintain}+H_{triage}+H_{verify}+H_{rework}+H_{audit},
\qquad
H_{all}=H_{verify,all}+H_{audit,all}.
$$

각 항은 실제 사람·분/변경이며 도구 대기시간은 W에 별도 기록한다. 공통 비용은 양쪽에서 같은 방식으로 포함한다. graph maintenance는 측정기간 실제 작업시간을 변경 수로 배분하되 배분 규칙을 사전 고정한다. 다수의 에이전트 연산은 사람·분이 아니라 별도의 CPU·분/GPU·분/호출 비용으로 기록한다.

$$
\Delta H=H_{sel}-H_{all}.
$$

ΔH≥0이면 작업량 감소에 따른 사람 시간 우월성은 없다는 정의상 결과다. 단순 선형 예시에서 전체 N개, 선택 n개, 평균 검토시간 h(사람·분/개), 추가 오버헤드 g(사람·분/변경)라면 선택이 더 빠를 조건은 g < (N−n)h. 가상 예: N=10,n=4,h=2,g=15이면 전수=20분, 선택=23분이다. 이 숫자는 프로젝트의 관측값이 아니다. 반대로 비싼 전수 검증, 안정된 의존성, 작은 선택 집합, 낮은 유지비에서는 선택법이 유리할 수 있다.

[실증] Shin 등의 도구 비교에서 전체 시간 감소가 항상 성립하지 않았다는 사실은 기계 시간에서도 오버헤드가 중요하다는 직접 증거다. 이를 사람 검토 시간의 절감률로 전환하는 계수는 not found.
출처: https://doi.org/10.1016/j.jss.2021.111174

## 4. 증거 현재성과 재현성이 무너지는 실제 사례

### 4.1 재현 가능한 컨테이너도 시간이 지나 깨진다

[실증] Zhu & Rubio-González(2023, ICSE)는 여러 Java 결함 데이터셋의 재현성 기준과 환경 문제를 비교하고 BugSwarm의 장기간 파손을 관측했다. 같은 출처·컨테이너 식별자라도 외부 패키지, 서비스, 자원에 의존하면 당시 결과를 다시 얻지 못할 수 있음을 보여준다. 복구/격리 개선도 보고했으나 그것은 보존 계약을 갖춘 별도 조건에서의 결과다.
출처: https://web.cs.ucdavis.edu/~rubio/includes/icse23.pdf ; 공개 재현 자료 https://github.com/ucd-plse/on-the-reproducibility

[제안] 증거 현재성을 이진 최신/오래됨으로 제한하지 않는다.

$$
Eligible(e,c)=Integrity(e)\land Scope(e,c)\land Inputs(e,c)\land Rule(e,c)\land Authority(e,c).
$$

모든 항은 true/false/unknown의 삼값으로 판정한다. true만 eligible이다. Integrity는 원문 동일성·보존 확인, Scope는 대상 주장 범위, Inputs는 실행 의존성의 동등성, Rule은 판정 계약의 적용 가능성, Authority는 승인 권한과 상태. 실제 실행을 다시 해볼 수 있는지 Replayable은 별도 필드다. 과거 원 결과가 확실히 보존되어 있어도 Replayable=false일 수 있으며, 새 실행이 가능하다고 과거 승인 이유가 자동 복원되지 않는다. 의존성 누락을 증명하지 못한 manifest 일치는 Inputs=true의 충분조건이 아니다.

### 4.2 수치의 이름이 만드는 착시: BugSwarm의 99%

[실무] 공식 통계 페이지에서 본 조사 시점에 3,835 reproducible, 528 flaky, 22 unreproducible이라는 분류와 99%라는 제목 수치가 표시되었다. 공식 정의는 일부 반복만 성공한 flaky도 재현성 분자에 포함한다. 이 페이지는 갱신되는 통계이며 정확한 집계일은 not found.
출처: https://www.bugswarm.org/statistics/

같은 표시 숫자에서 직접 계산하면:

$$
r_{any}=\frac{3835+528}{3835+528+22}=\frac{4363}{4385}\approx99.50\%,
$$
$$
r_{strict}=\frac{3835}{4385}\approx87.46\%.
$$

반복 실행 모두 재현된 것과 한 번이라도 재현된 것을 구분하면 같은 데이터에서 다른 의미의 비율이 나온다. 위 계산은 표시 건수로 계산한 것이며 통계 페이지의 반올림·갱신 방식은 확인하지 못했다. 분모는 산출물 쌍 수, 성공 조건은 원 CI 결과와 실패 테스트 정보의 일치이다. 우리 시스템이 “한 번 실행하면 성공”만 기록하면 재현성을 유리하게 보이도록 정의할 위험이 있다. 일치 기준과 반복 횟수 및 재실행 실패 이력을 함께 공개한다.

### 4.3 기록된 링크의 노후화

Xiao 등의 링크 연구는 단순 URL을 저장했다고 장기적인 접근성이 확보되지 않는다는 경험적 근거를 제공한다(3절). 접근 가능하더라도 해당 페이지가 같은 주장과 같은 버전을 제공하는지는 별개 검사다. 과거 결정을 복원하는 원문은 원문 URL, 검색 시각, 가능한 경우 커밋 SHA와 위치, 원문 digest, 사용 허가 및 보존 방법을 갖도록 제안한다. 외부 출처 전체의 보편적 보존기간 또는 TTL 수치는 not found.
출처: https://doi.org/10.1007/s10664-023-10325-8

## 5. (d) 공개 검증 자료 — 정답지로 잘못 쓰지 않기

| 자료 | 실제 제공 범위와 활용 | 반대 증거·접근 조건 |
|---|---|---|
| BugSwarm, ICSE 2019 원 논문 및 공식 데이터 | Java/Python CI fail-pass 쌍, diff, 빌드 로그와 컨테이너를 이용한 과거 실패 재생 | 자동 수집된 fail-pass가 인과적인 기능 수정이라고 할 수 없음. Docker 이미지는 공개 제공되나 개별 OSS 저작권·라이선스 적용, 모든 데이터의 단일 재배포 허가 not found. https://doi.org/10.1109/ICSE.2019.00048 ; https://www.bugswarm.org/dataset/ ; https://www.bugswarm.org/docs/introduction/what-is-bugswarm/ |
| Durieux & Abreu, 2019, arXiv 1905.09375, Critical Review of BugSwarm for Fault Localization and Program Repair | 기존 3,091 쌍을 별도 목적 적합성 기준으로 재평가; 저자 저장소에 patch, 로그, manifest, 메타데이터 | 그 기준에서 112/3,091(3.6%)만 자동 수리/결함 위치 찾기에 적합하다고 판단. 이는 모든 BugSwarm 용도에 부적합하다는 결론이 아니라 과업 의존적 필터. 공개 읽기 가능, 산출물별 원 라이선스 점검; 추가 정식 출판처 not found. https://arxiv.org/abs/1905.09375 ; https://github.com/TQRG/BugSwarm |
| Zhu & Rubio-González 2023 재현 패키지 | 재현 실패, 수리 및 격리 전후 평가를 위한 공개 자료 | 공개 저장소 접근 가능, 개별 데이터의 라이선스는 이용 전 확인; 이번 조사에서 모든 이미지 직접 내려받기·실행은 미수행. https://github.com/ucd-plse/on-the-reproducibility ; https://web.cs.ucdavis.edu/~rubio/includes/icse23.pdf |
| Wang et al. 2024 RCTLR_SOTA | Java 요구사항-코드 추적 링크 데이터셋과 비교 코드 | 정답 링크와 알고리즘 평가에 사용 가능하나 변경별 검토시간·CI·결정 기록 통합은 not found. 공개 저장소; 데이터셋별 원 허가 확인, 통합 재배포 조건 not found. https://github.com/ZZYG0g0g0/RCTLR_SOTA ; https://link.springer.com/article/10.1016/j.jksuci.2024.102118 |
| AIDev, Hao Li, Haoxiang Zhang, Ahmed E. Hassan, 2025 arXiv 2507.15003 및 데이터 카드 | 에이전트 PR과 관련 파일/리뷰/상호작용을 분석할 후보 집합. 2026-03-31 cutoff라고 표시된 v5 공지와 이전 태그 제공 | 카드의 CC-BY-4.0 표시에도 원 저장소 파일·patch 등은 각각 원 라이선스를 유지한다고 명시. PR 결과만으로 영향 정답·실제 사람 시간·결정 이유·독립 테스트 결과 전체를 보장하지 않는다. https://huggingface.co/datasets/hao-li/AIDev ; https://arxiv.org/abs/2507.15003 |
| Zhou et al. 2026 DR 연구 데이터 | 공개 논의에서 정리한 아키텍처 이유와 생성 결과 비교 | 출처 자체가 불완전, 생성 이유의 유용성과 당시 기록 일치 분리 필요. 재현 패키지는 논문 Data Availability 참조; 데이터별 재배포 허가 not found. https://arxiv.org/abs/2504.20781 ; https://doi.org/10.1145/3785010 |
| Ninja #2641/PR #2749 | 공개 요구(결함 보고), 코드 수정, 두 회귀 테스트, CI 상태, 실제 로컬 재현 가능한 최소 사례 | 정식 요구 명세/전체 역사적 영향 정답/사람 활동시간은 not found. 해당 버전 저장소 COPYING Apache-2.0. https://github.com/ninja-build/ninja/issues/2641 ; https://github.com/ninja-build/ninja/pull/2749 ; https://github.com/ninja-build/ninja/blob/36c1fd98332935b08b7e7e57b9ac8ac66055c7b5/COPYING |

[결론] 완전한 공개 종단간 데이터셋, 즉 에이전트 변경별 모든 요구-테스트-근거-승인-게시물의 실제 영향 집합과 사전 시점 정보, 실제 사람·분을 포함하는 자료는 not found. 공개 이슈가 요구의 대리물일 수는 있으나 완전한 계약 명세는 아니다. 자료를 결합해 독립 라벨을 만들고, 데이터셋의 불확실성 자체도 결과에 표시해야 한다.

## 6. (e) 실제 실패 사례 및 재현 비교

### 6.1 독립 보류 사례: Ninja 동적 의존성 결함

기존 D101 일반 보고서는 Django 사례를 사용했으므로 이번에는 다른 프로젝트/언어/고장 유형을 택했다. Ninja 이슈 #2641은 2025-07-24 공개되었고, PR #2749는 2026-03-24 병합되었다. GitHub 연결을 이용해 실제 PR 본문, diff 및 workflow 메타데이터를 확인했다.

| 항목 | 확인 내용 |
|---|---|
| 공개 요구/결함 | depfile이 가리키는 dyndep 산출물이 변경되었는데 하위 copy가 즉시 재생성되지 않음 |
| base | 5ff92d8a51b7af43aa53df0ad733c2c3e0120d4f |
| candidate head | 36c1fd98332935b08b7e7e57b9ac8ac66055c7b5 |
| merge commit | a37b2ce615eb8e9710e9298b3c05f6b41fc71272 |
| 수정 요지 | DependencyScan::RecomputeNodeDirty에서 입력 전체를 먼저 방문하고 그 뒤 준비 상태를 평가 |
| 추가 테스트 | GraphTest.DyndepOutputIsDependentInput, GraphTest.DyndepOutputIsDependentInputFromDepfile |
| 관측된 CI 상태 | 연결 도구가 head의 PR workflow 4개(Windows/Linux/ci-linux-musl/macOS) success를 반환. 개별 테스트 실행 로그·결과는 이번 조사에서 확인하지 못함 |
| 실제 결정 이유 | PR 본문에 동적 간선 발견 때문에 준비 상태 판단 순서를 바꾼다는 기술적 이유가 기록됨. 상세 승인 계약 및 대안 검토·검토시간: not found |

출처: https://github.com/ninja-build/ninja/issues/2641 ; https://github.com/ninja-build/ninja/pull/2749 ; https://github.com/ninja-build/ninja/pull/2749/files ; https://github.com/ninja-build/ninja/commit/36c1fd98332935b08b7e7e57b9ac8ac66055c7b5 ; https://github.com/ninja-build/ninja/commit/a37b2ce615eb8e9710e9298b3c05f6b41fc71272 ; workflow run URLs https://github.com/ninja-build/ninja/actions/runs/23409561703 ; https://github.com/ninja-build/ninja/actions/runs/23409561669 ; https://github.com/ninja-build/ninja/actions/runs/23409561677 ; https://github.com/ninja-build/ninja/actions/runs/23409561662

보류 사례라는 말은 향후 본격 평가에서 이 유형으로 선택 규칙을 조정하지 않고 독립 검증하도록 예약한다는 뜻이다. 이번 연구자가 이미 결과를 확인했으므로 본문에 공개한 뒤 같은 사례를 튜닝과 최종 평가에 동시에 쓰면 독립성이 사라진다. 최종 등록 시 이 사례는 공개 challenge로 두고 추가 미열람 사례를 별도 holdout으로 봉인할 것을 권한다.

### 6.2 이번 채팅에서 실행한 소규모 직접 반례

[직접 재현] 로컬 컨테이너의 Ninja 1.12.1에서 원 issue의 명령을 조금 바꾸어 단순 timestamp 변화뿐 아니라 실제 바이트 불일치를 확인했다. 다음은 동일 재현 명령이다. 원 공개 사례는 위 issue URL이며 A/B 내용으로 바꾼 것은 이 보고서의 변형 실험이다.

~~~sh
set -eu
D=$(mktemp -d)
cd "$D"
cat > build.ninja <<'EOF'
rule dyndep
  command = printf 'ninja_dyndep_version = 1\nbuild stamp | other: dyndep\n' > $out
rule build_with_dyndep
  command = touch $out && printf A > other
  dyndep = $out.dd
rule depends_on_dyndep
  command = printf '%s: other\n' $out > $out.d && cp other $out
  depfile = $out.d
build stamp.dd: dyndep
build stamp: build_with_dyndep || stamp.dd
build copy: depends_on_dyndep || stamp
EOF
ninja --version
ninja -v
printf 'initial other=%s copy=%s\n' "$(cat other)" "$(cat copy)"
sed -i 's/printf A/printf B/' build.ninja
ninja -v
printf 'incremental other=%s copy=%s\n' "$(cat other)" "$(cat copy)"
ninja -t missingdeps
ninja -v
printf 'next other=%s copy=%s\n' "$(cat other)" "$(cat copy)"
ninja -t clean
ninja -v
printf 'clean other=%s copy=%s\n' "$(cat other)" "$(cat copy)"
cd /
rm -rf "$D"
~~~

실제 관측:

| 실행 | other 내용 | copy 내용 | 실행된 빌드 작업 수 | 결과 |
|---|---|---|---:|---|
| 초기 | A | A | 3 | 일치 |
| 명령 A→B 변경 후 첫 증분 실행 | B | A | 1 | **stale copy** |
| missingdeps 검사 | B | A | 해당 없음 | Processed 3 nodes. No missing dependencies on generated files found. |
| 동일 후보에서 두 번째 증분 실행 | B | B | 1 | 일치 복구 |
| ninja -t clean 이후 clean 실행 | B | B | 3 | 일치 |

출처: 위 재현 코드의 직접 관측; 원 사례 https://github.com/ninja-build/ninja/issues/2641 ; 도구의 missingdeps 기능 및 범위 https://github.com/ninja-build/ninja/blob/master/doc/manual.asciidoc

이 관측에서 실제 영향 대상 출력을 U={other,copy}로 한정하면 I*={other,copy}다. stamp 등 메타 산출물은 이 최소 측정의 분모에서 제외했다. 첫 증분 선택은 other만 다시 생성했으므로 FN=1, recall=1/2, 전수(clean) 비교는 FN=0, recall=2/2다. 다른 두 실행의 작업 수가 동일한 시간 단가라고 가정할 수 없으므로 작업 수를 사람·분으로 환산하지 않았다. 실제 사람 검토시간: not found. 이 시험에서 명령 실패는 없었으며 명시적인 결과 내용 비교가 오류를 드러냈다.

이는 Ninja 1.12.1의 이 사례에 대한 한 번의 직접 재현이다. 모든 최신 Ninja 버전 또는 D101 그래프에서 같은 결함이 발생한다는 주장이 아니다. #2749 수정 head를 직접 컴파일하여 같은 변형 실험을 수행하지는 않았다. 공식 PR의 CI success는 확인했지만 로컬 수정판 재현 결과는 not found. 두 번째 빌드를 무조건 실행하는 것이 모든 그래프 오류의 일반적인 해결책이라는 증거도 not found.

### 6.3 원 변경의 재현을 위한 별도 실행 계약

[제안: 미실행] 다음 절차로 Ninja 원 PR의 테스트 전용 패치를 분리해 base와 head를 비교한다. repo는 공개 Apache-2.0. 빌드 및 테스트 명령은 각 checkout의 문서와 CMake 설정에 따라 고정한다. 최초 검증에서 네트워크 의존·컴파일러 버전·환경 manifest를 수집하고 이후 같은 환경을 사용한다.

~~~sh
git clone https://github.com/ninja-build/ninja.git ninja-d101
cd ninja-d101
BASE=5ff92d8a51b7af43aa53df0ad733c2c3e0120d4f
HEAD=36c1fd98332935b08b7e7e57b9ac8ac66055c7b5
git diff --name-only "$BASE" "$HEAD"
git diff "$BASE" "$HEAD" -- src/graph_test.cc > /tmp/d101-ninja-test.patch
git worktree add --detach ../ninja-base "$BASE"
git worktree add --detach ../ninja-head "$HEAD"
# base에서는 테스트 패치만 적용(oracle 전용, 선택 입력에는 노출 금지)
git -C ../ninja-base apply /tmp/d101-ninja-test.patch
# 각 worktree의 CMake/test 지침을 확인한 뒤 별도 build dir로 빌드,
# 두 회귀 테스트와 전체 테스트를 실행하고 결과/환경/소요시간을 기록한다.
~~~

출처: https://github.com/ninja-build/ninja/pull/2749/files ; https://github.com/ninja-build/ninja ; https://github.com/ninja-build/ninja/blob/36c1fd98332935b08b7e7e57b9ac8ac66055c7b5/README.md

이 절차의 완전한 실행 및 정확한 빌드 명령 검증은 이번 채팅에서 수행하지 않았다. 기대는 base에서 새 테스트가 문제를 드러내고 head에서 통과하는 것이나 실제 관측 전에는 pass/fail로 단정하지 않는다. 테스트 전용 패치가 적용되지 않거나 환경 복원이 실패하면 재현 실패 사유로 따로 기록한다.

### 6.4 전수 검증도 정답이 아니라 하나의 비교군으로

[제안] 변경별 같은 후보/입력/예산 아래 다음 팔을 비교한다.

| 팔 | 정책 | 검증하려는 반대 가설 |
|---|---|---|
| B0 | 전수 재검증 + 독립 결과/계약 확인 | 검증 대상 선택의 상한 비용, 자동으로 정답은 아님 |
| B1 | 현행 개발 방식, 수동 영향 확인 | 새 도구가 현재 실무보다 실질적으로 낫지 않을 수 있음 |
| P0 | 관측 그래프의 단순 전이 폐쇄, 미확인 자동 생략 | 실패 기준을 명확히 하기 위한 위험 대조군, 운영 배포 금지 |
| P1 | 관측 그래프 + 동적 갱신 + 범위/근거 검사 + unknown fallback | 비용을 추가해도 안전·효율이 개선되는가 |
| P2 | P1에서 생략 정책만 제외하고 순서 추천으로 제한 | 실제 절감이 생략 없이도 달성되는가 |

전수 실행 후 실패 여부만을 gold로 사용하지 않는다. 별도 독립 평가자가 변경 전 요구 및 후보 동작, 전체 테스트, 추가 확인 시험, diff와 리뷰·배포 자료를 대조한다. 사후 새 테스트는 오직 정답 생성에만 쓴다. 요구사항 변경이나 문서 근거가 바뀌었지만 테스트가 통과하는 경우도 실제 영향 양성에 포함한다. 전수 수행이 불가능한 경우 X(미판정) 범위를 기록한다.

- 개발/튜닝: 공개 RCTLR 데이터, 검증된 BugSwarm 하위 집합과 과거 내부 변경을 시간 순서로 구성.
- 공개 반례: Ninja #2641 유형을 통과해야 한다. 본 보고서에서 이미 본 사례를 새로운 최종 시험으로 부르지 않는다.
- 봉인 holdout: 훈련에 포함하지 않은 저장소 하나 이상 및 내부의 후속 변경을 사전 기간/샘플링 규칙으로 고정. 새 요구/데이터, 동적 링크, 순수 문서·판정 계약 변경, 공통 환경 변경, flaky case를 포함한다. 선택 결과 공개 전 독립 oracle을 봉인한다.
- 신규 변경에서 선택하지 않은 것의 전수 검증을 shadow mode로 시행한다. 모든 실패, 실행 불가, missing source, unknown을 남긴다. 효과 크기가 좋아 보이는 성공 사례만 고르지 않는다.

### 6.5 그래프 누락에 대한 실행 가능한 최소 반증

[제안: 독립적으로 재현 가능한 합성 테스트, 실제 운영 시간 아님] 다음 코드는 정답을 고정하고 숨은 간선 하나로 인해 폐쇄가 실패하는 경우와 fallback을 비교한다.

~~~python
from collections import defaultdict
U = {"req", "code", "test", "evidence", "decision", "release", "unrelated"}
C = {"code"}
gold = {"code", "test", "evidence", "decision", "release"}
true_edges = [("req", "code"), ("code", "test"),
              ("test", "evidence"), ("evidence", "decision"),
              ("decision", "release")]
observed = [e for e in true_edges if e != ("test", "evidence")]
def reach(edges):
    adj = defaultdict(set)
    for u,v in edges:
        adj[u].add(v)
    seen = set(C)
    todo = list(C)
    while todo:
        for v in adj[todo.pop()]:
            if v not in seen:
                seen.add(v); todo.append(v)
    return seen
def score(s):
    return len(s), len(gold-s), len(s-gold)
for name,s in [("B0", U), ("P0", reach(observed)),
               ("ideal", reach(true_edges)), ("fallback", U)]:
    print(name, score(s))
~~~

기대 계산(집합 정의에서 직접 도출):

| 팔 | 선택 | FN | 불필요 선택 |
|---|---:|---:|---:|
| B0 | 7 | 0 | 2 |
| P0 | 2 | 3 | 0 |
| ideal (실제 간선 모두 알려진 가상 조건) | 5 | 0 | 0 |
| fallback (불확실성 발견 조건) | 7 | 0 | 2 |

fallback이 필요한 것은 관측 그래프가 누락됐음을 알아낼 수 있을 때만 자동으로 성립한다. 불확실성을 검출하지 못하면 P1도 P0처럼 실패할 수 있다. 따라서 이 예시가 제안 도구의 안전성을 입증하지 않는다.

### 6.6 시간과 누락의 검정 및 반증 계약

[제안] 사전 등록한 N개의 변경에서 다음 지표를 별도로 집계한다.

$$
\bar{FN}=\frac{\sum_c FN_c}{N},\quad
FNR_{micro}=\frac{\sum_c FN_c}{\sum_c |I_c^*|},\quad
p_{miss}=\frac{\#\{c:FN_c>0\}}{N}.
$$

각각 개/변경, 영향 쌍당 누락 비율, 적어도 하나의 누락이 발생한 변경 비율이다. 양성 0개인 변경도 첫째·셋째 지표의 분모에 남긴다. FNR 분모 0이면 NA. 미판정 범위가 크면 1.2절 하한/상한과 함께 보고한다.

$$
\Delta FN_c=FN_{P1,c}-FN_{B1,c},\quad
\Delta H_c=H_{P1,c}-H_{B1,c},\quad
\Delta W_c=W_{P1,c}-W_{B1,c}.
$$

동일 변경의 짝 차이 단위는 개/변경, 사람·분/변경, 경과 분/변경. 팀의 반복 처리에 의한 학습 효과를 방지하기 위해 검토자와 방법 순서를 교차 배치하고 독립 평가자를 사용한다. 사람이 실제 읽고 수정·승인·감사한 작업 시간을 타이머로 기록한다. PR open~merge는 대기·교대·리뷰 요청을 섞은 경과시간이므로 사람 작업시간으로 쓰지 않는다. 에이전트 비용과 분리한다.

통계는 변경 군집(동일 기능/저장소/시간 블록)을 재표집 단위로 한 짝 bootstrap 구간을 제안한다. 같은 PR에서 여러 산출물을 독립 표본으로 세어 신뢰구간을 지나치게 좁히지 않는다. 필수 누락은 평균으로 희석하지 않고 건별 공개한다. 효율 가설의 판단은 사전 정한 실무적으로 의미 있는 절감 한계 δ_H>0을 사용하되 값은 소유자가 결정해야 한다. 검증 이전 임의 절감 목표는 확정하지 않았다.

| 시험 결과 | 기각 또는 보류할 주장 |
|---|---|
| 봉인 평가에서 독립 확인된 필수 영향 쌍을 현재 적합으로 잘못 통과시킴 | 안전한 자동 생략 주장 즉시 기각 |
| 동적 간선 추가/부정 의존/환경 변화에 대한 하나의 재현된 누락 | 해당 적용 영역의 무누락 주장 기각; 원인 개선 뒤 별도 보류 자료로 재시험 |
| 선택하지 않은 출력의 clean 비교가 다름 | 증거 승계 또는 영향 그래프 폐쇄성 주장 기각 |
| unknown이 늘면서 unsafe만 감소 | 효율 우월성/완료율 향상 미입증 |
| ΔH의 구간이 0을 포함하거나 δ_H 절감 조건을 충족하지 못함 | 시간 우월성 미입증, 순서 추천이나 전수 검증 고려 |
| P2가 P1과 비슷한 시간에 누락을 줄임 | 생략 기능의 필요성 미입증 |
| 새로운 추론이 역사적 사실로 저장되거나 원문 구간과 충돌 | 결정 복원 자동 승인 기각 |
| 독립 oracle 불완전, 재현 환경 불가, 로그 소실 | unknown/not found; 성공 처리 금지 |

비용을 감당할 수 없는 위험이라면 전수와 독립 검증의 병행이 우선이다. 단, 전수도 테스트 오라클의 완전성을 의미하지 않으며, 적격 테스트를 새로 보충할 필요가 있다. 출처의 보존과 실제 기능 검증을 구분한 위 계약은 D101 제안이며 인증 기준으로 주장하지 않는다.

## 7. 남은 미발견 증거와 제한

- 에이전트 보조 프로젝트에서 요구-코드-테스트-리뷰-게시물 전체를 망라한 독립 gold와 변경당 사람 검토시간을 함께 제공하는 공개 벤치마크: not found.
- D101 실제 그래프 누락률, 안전한 생략률, 최적 confidence/TTL/전이 깊이, 비용 절감률: not found.
- 해당 사례에서 이전 결정의 모든 대안·반대 의견과 정확한 실제 검토시간: not found.
- 전체 개발 산출물에 대한 선택적 재검증의 무조건적 무누락 증명: not found. 조건부 집합 포함 증명은 본문에 명시했다.
- 소프트웨어의 자동 평가 전체가 실패한다는 증거는 없다. 본 연구는 위험을 숨기는 지표, 부분 관측 및 일반화 실패에 한정한다. 반대로 충분히 선언·검증된 입력, 변경과 독립인 조건, 적격한 테스트, 적은 오버헤드에서는 선택이 유리할 수 있다.
- 실제로 수행한 실행은 Ninja 1.12.1 최소 반례 한 건이다. 공개 데이터셋 전체, 수정 head, D101 제품 및 사람 검토 실험은 미실행. 현행 그래프 스키마/선택 정책은 가정했다.
- 검색한 주요 원문 중 Shin·Legunsen PDF는 텍스트와 해당 절을 읽었으나 페이지 이미지 요청은 실패했다. Lam(OOPSLA)·Zhu(ICSE)는 원문 및 첫 페이지 이미지를 확인했다. Zhou의 출판사 직접 열람은 403이었으나 출판사 검색 공개 텍스트와 arXiv 본문을 확인했다. BugSwarm 통계는 변동 페이지다. 공개 PR의 실제 패치와 workflow 상태는 GitHub 연결에서 확인했으나 개별 테스트 로그는 읽지 않았다. 미확인 부분은 실측으로 채우지 않았다.

## 8. 최종 권고 — 이 반대 시각이 우리 사례에서 바꾸는 것

| 권고 ID | 기존 채택 방향에 추가할 변경 사항 | 반대 증거 및 원문 URL |
|---|---|---|
| CR01 | 그래프 폐쇄는 영향 후보 생성으로만 사용. 관측 범위가 검증되기 전 자동 생략 금지 | 정적 RTS 리플렉션 누락 https://doi.org/10.1145/2950290.2950361 ; 미명시 빌드 의존성 https://rebels.cs.uwaterloo.ca/journalpaper/2017/03/07/an-empirical-study-of-unspecified-dependencies-in-make-based-build-systems.html |
| CR02 | 선택 완료 뒤 동적 간선 재검사, 부정 의존/생성 입력 처리, 주기적 clean 비교 | 실제 동적 의존성 결함 https://github.com/ninja-build/ninja/issues/2641 ; 수정 및 회귀 테스트 https://github.com/ninja-build/ninja/pull/2749 ; 캐시 제외 위험 https://github.com/ccache/ccache/blob/master/doc/manual.adoc |
| CR03 | 단순 테스트 수 절감 대신 누락·오버헤드·사람 시간·경과시간으로 판정; 도구 간 불일치를 독립 정답으로 사용하지 않음 | https://doi.org/10.1016/j.jss.2021.111174 ; https://par.nsf.gov/servlets/purl/10352312 |
| CR04 | 테스트 순서/seed/환경 및 flaky 검증을 포함, 테스트 오라클·요구 변경 별도 검사 | https://doi.org/10.1145/3428270 ; https://homes.cs.washington.edu/~mernst/pubs/deptest-impact-tr150301-abstract.html |
| CR05 | 원문·환경·절차·권한·범위 검사를 분리하고 실행 자료 격리 및 재현성 감사 | https://github.com/in-toto/specification/blob/master/in-toto-spec.md ; https://web.cs.ucdavis.edu/~rubio/includes/icse23.pdf ; https://doi.org/10.1007/s10664-023-10325-8 |
| CR06 | 결정 이유에서 당시 출처 기반 사실과 LLM의 새 논거 분리, 근거 없으면 abstain | https://arxiv.org/abs/2504.20781 ; https://doi.org/10.1145/3785010 |
| CR07 | 커밋 동시 변경/CI fail-pass/PR merge를 영향 정답으로 쓰지 않고 독립 라벨 구축 | https://www.microsoft.com/en-us/research/publication/the-impact-of-tangled-code-changes-on-defect-prediction-models/ ; https://arxiv.org/abs/1905.09375 ; https://huggingface.co/datasets/hao-li/AIDev |
| CR08 | 전체 미판정·flaky·재현 불가를 별도 집계하고 분모 고정, 자료 접근 조건 검증 | https://www.bugswarm.org/statistics/ ; https://github.com/ucd-plse/on-the-reproducibility ; https://link.springer.com/article/10.1016/j.jksuci.2024.102118 |
| CR09 | 기존 운영·전수·전이 폐쇄·fallback·순서 추천을 짝 비교하고 공개 Ninja 반례 외 추가 봉인 변경에서 반증 | https://github.com/ninja-build/ninja/issues/2641 ; https://github.com/ninja-build/ninja/pull/2749 ; https://doi.org/10.1016/j.jss.2021.111174 |
