---
id: D102-webgpt-critic
question_id: D102
domain: development-management
source: webgpt-critic
title: 시험 통과와 채택 결정이 분리된 기록의 감사
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 화면 확인·독립 검토·채택 근거가 다른 과거 판정
---
# D102 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D102 반증 보고서 — 과거 개발 기록으로 복원한 채택 판정은 어디에서 실패하는가

조사 기준일: 2026-11-29. 관점: 회의론자, 반대 증거, 부정적·영 효과, 재현 실패, 숨은 가정과 반대 결론의 성립 조건. 딥리서치 미사용. 기존 일반 조사 원문을 GitHub master에서 읽고(읽은 blob SHA: 4fe4099323db1e538ef8ffe2c50528305434ecd4), PEP 중심 사례와 일반 출처·추적성 표준의 반복을 피했다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D102/webgpt.md

## 0. 핵심 반증 및 연구 판정

**채택 판정 복원 알고리즘의 가장 위험한 실패는 거짓을 그럴듯한 증거의 합의로 강화하는 것이다.** 이 문장은 본 조사에서 검증하려는 가설이다. 근거가 여러 개 있다는 사실과 독립된 사실이 여러 개 있다는 것은 다르다. 하나의 잘못된 이슈 유형에서 파생된 커밋 링크, 시험 이름, 보고서, 에이전트 요약은 동일한 오류를 공유할 수 있다. 과거 기록을 이용한 결함 라벨링의 반복 연구는 이 위험의 직접적인 유사 사례다. Herzig, Just, Zeller(2013, ICSE), Herbold, A. Trautsch, F. Trautsch, Ledel(2022, Empirical Software Engineering): https://doi.org/10.1109/ICSE.2013.6606585 ; https://doi.org/10.1007/s10664-021-10092-4

핵심 결론은 다음과 같다.

- **확립된 부정적 실증:** 저장소 라벨의 분류 오류가 재현됐으며, 그 라벨과 커밋을 조합한 SZZ도 오류를 크게 줄이지 못했다. 코드 커버리지와 결함 검출력의 관계는 시험 개수를 통제하면 약해졌다. 선택적 회귀시험은 전체 시험보다 결함 검출력이 낮았던 비교가 있다. 보안 리뷰에는 이미 지적하고도 해결되지 않은 문제가 남았다. 출처: https://doi.org/10.1007/s10664-021-10092-4 ; https://doi.org/10.1145/2568225.2568271 ; https://doi.org/10.1016/j.jss.2021.111174 ; https://doi.org/10.1007/s10664-024-10496-y
- **실제 결정의 반례:** Rust RFC #3394는 병합 제안이 거절 방향으로 바뀌었고, #3035는 닫혔지만 보류다. #3348과 #3389는 RFC 문서의 병합 이후 별도 날짜에 기능이 정식 출시됐다. https://github.com/rust-lang/rfcs/pull/3394 ; https://github.com/rust-lang/rfcs/pull/3035 ; https://blog.rust-lang.org/2024/03/21/Rust-1.77.0/ ; https://blog.rust-lang.org/2023/11/16/Rust-1.74.0/
- **영 결과 및 반대 방향:** 엄격한 규칙이 단순한 병합 상태 기준보다 거짓 채택을 줄인다는 주장은 이번 공개 소표본에서 성립하지 않았다(둘 다 0/3, 보류 비교에서는 0/1). 엄격한 원문 요구는 오히려 확인 가능한 범위를 줄인다. 이는 아래 실제 사례의 직접 계산이며 일반화된 오탐률이 아니다.
- **논쟁적·미검증:** 어떤 모델·가중치·리뷰어 수가 에이전트 개발 프로젝트의 채택 판정 정확도를 보증하는가? 직접적인 공개 검증: not found. 독립성, 결측과 당시 정보의 완전성이 확인되지 않으면 자동 승격의 정당성은 입증되지 않는다.

**권고:** 기존 상태 표시의 정확도가 나쁘다고 먼저 가정하지 않는다. 강한 기준과 비교하여 오류가 실제로 감소했는지 측정하고, 실패를 보고하는 체계를 먼저 갖춘다. 역사적 채택·당시 결정의 복원 가능성·현재 제품의 검증 상태는 서로 다른 평가 대상이다. 채택 라벨 변경 권한은 이번 조사에 부여되지 않았다.

### 범위 및 가정

채택은 제품 사용자 수가 아니라 승인 권한이 있는 프로젝트 주체의 범위 한정 결정으로 정의한다. 기존 프로젝트의 개별 채택 기록 전체, 권한 규칙, 과거 비공개 기록은 이번 조사의 입력이 아니므로 내부 실제 오탐률은 not found. 공개 자료에 있는 사례와 원문을 이용한 반례 조사이며 완전한 체계적 문헌고찰이 아니다. 논문 전문 HTML, 공식 학회/저자 페이지, 저자 공개 PDF, GitHub 공개 PR의 REST 메타데이터·댓글·타임라인을 확인했다. 출판사 전문 차단 또는 데이터 다운로드 제한이 있는 경우 확인 가능한 초록/메타데이터에 한정했다. 아래 사례는 본 조사자가 선택한 도전용 표본이며 무작위 표본도 사전 등록된 외부 맹검도 아니다.

## 1. (a) 반증 가능한 운영 정의 — 무엇이 틀렸다고 판단하는가

### 1.1 관찰 단위와 두 종류의 거짓 채택

관찰 단위는 하나의 판정 사건 $i=(p,r,v,s,t,h)$로 놓는다. $p$는 프로젝트, $r$은 제안/요구/변경 ID, $v$는 대상 콘텐츠 버전(불변 commit SHA 또는 digest), $s$는 승인 범위(실험/설계/통합/정식 제품 등), $t$는 감사 기준시각(UTC), $h$는 당시 정책 버전이다. 분모의 단위는 판정 사건 수이며, 파일·커밋·댓글 수가 아니다. 이 스키마는 연구 제안이다. 실제 범위가 분리되는 사례로 Rust RFC 절차는 문서 채택 이후 구현과 실제 최종 출시를 별도 단계로 둔다. https://github.com/rust-lang/rfcs

세 변수를 분리한다.

- $D_i^*(t)$: 당시 실제 결정의 참조값. A(채택), R(거절/철회), D(명시적 보류), U(복원 불가/미결)로 구분한다. U는 거절이 아니다. 원본 의사결정 기록이 없으면 참값 자체가 불명일 수 있다.
- $\hat D_i(t)$: 자동 감사가 반환한 역사적 판정. 같은 네 범주를 쓰되 원본 라벨과 독립 필드에 둔다.
- $V_i(v',t')$: 후속 버전 $v'$가 현재 명세/환경/위험 계약을 충족하는지에 대한 검증 상태. true, false, unknown으로 구분한다. 역사적 결정이 A여도 현재 V가 false일 수 있다.

따라서 역사적 거짓 채택과 현행 재사용의 잘못된 승인에는 서로 다른 오류를 둔다.

$$
F_i^{hist}=1[\hat D_i=A \land D_i^*\in\{R,D\}],
\qquad F_i^{reuse}=1[\hat V_i=true \land V_i^*=false].
$$

$1[\cdot]$는 조건이 참이면 1, 아니면 0인 지시 함수다. $D_i^*=U$인 경우 역사적 거짓 채택의 분자나 확정 음성 분모에 자동으로 넣지 않는다. V의 참조는 전수 실행/독립 재시험 등으로 해당 결함이 확인된 범위에 한정한다. 두 오류 모두 무차원 이진 값이다. 위 식은 본 조사 정의이며 표준의 규정식은 아니다.

반례: Apache Log4j 2.15.0은 취약점에 대응한 릴리스였지만 일부 비기본 설정에서 수정이 불완전했음을 프로젝트가 2021-12-14 공지했다. 당시 실제 배포를 부정할 이유는 없지만 그 배포만으로 현재 해당 문제에 대한 수정 완료를 보증할 수 없다. 이것은 코드 승인 날짜나 CI 통과율을 입증하는 자료는 아니다. Apache 재단 당시 공지 https://news.apache.org/foundation/entry/apache-log4j-cves ; 현행 기술 권고 https://logging.apache.org/security.html ; NVD 기록 https://nvd.nist.gov/vuln/detail/cve-2021-45046

### 1.2 결정 시점의 정보 누출

사건 발생시각 $t_e$, 당시 가용시각 $t_a$, 현재 수집시각 $t_c$를 분리한다. 승인 주체의 결정 근거를 평가할 입력의 정보 집합은

$$
\mathcal I(t)=\{e:t_e\le t,\ t_a\le t,\ version(e)\sim v,\ scope(e)\sim s\}.
$$

$\sim$는 검증된 동일성 또는 범위 포함 관계를 뜻하며 문자열 유사도가 아니다. 시각은 UTC, 날짜밖에 없으면 일 단위의 구간으로 취급한다. 사후 수정된 문서의 현재 바이트가 과거에 동일했다는 증거가 없으면 당시 내용은 U다.

특히 타임라인의 현재 라벨과 수정 가능한 봇 댓글 체크박스를 당시의 표로 그대로 이용해서는 안 된다. 아래 Rust #3394의 최초 disposition-merge 라벨은 2023-03-21, disposition-close 라벨은 2023-05-25에 부착됐고 현재의 완료 라벨은 닫힌 뒤인 2023-06-05에 추가됐다. 서로 다른 시각의 상태를 한 행으로 합치면 불가능한 과거 정보 집합이 생긴다. https://api.github.com/repos/rust-lang/rfcs/issues/3394/timeline ; https://github.com/rust-lang/rfcs/pull/3394#issuecomment-1478176158 ; https://github.com/rust-lang/rfcs/pull/3394#issuecomment-1563466446

**구별할 과제:** 당시 승인 사건의 원문을 찾아 현재 복원하는 과제에서는 그 사건 자체가 입력이어도 된다. 그러나 승인 전 예측 또는 직접 원문이 없는 기록의 간접 판정 성능을 주장할 때에는 최종 결정·최종 병합·나중에 수정한 라벨을 모두 입력에서 차단해야 한다. 두 평가를 섞는 것은 목표값 누출이다. 과거 라벨을 사용한 결함 예측에서도 평가에 사용한 라벨의 오류가 결과를 바꾸는 문제가 보고됐다. https://doi.org/10.1007/s10664-021-10092-4

### 1.3 식별 불가능성: 근거가 없는 두 세계

사전 승인 후 기록이 유실된 세계와 승인 자체가 없었던 세계가, 감사자가 접근하는 로그/문서에서 동일하게 보일 수 있다. 같은 관측값에 서로 다른 역사적 참값을 대응시키는 반례이므로, 추가 가정 또는 새로운 증거 없이 어떤 결정론적 함수도 둘을 모두 맞힐 수 없다(논리적 도출). 결측 무시의 정당성은 Rubin(1976, Biometrika 63(3), 581–592)의 조건부 결과에서도 결측 메커니즘에 대한 가정에 달려 있다. https://doi.org/10.1093/biomet/63.3.581

반대로 권한자가 불변·시각이 명시된 결정 원장을 유지하고 상태 필드가 정확히 그 원장에서 계산된다면, 라벨 자체를 읽는 기준은 이미 충분할 수 있다. 별도의 확률 예측이나 복잡한 추적 그래프가 더 정확하다는 주장은 별도 실험 없이는 성립하지 않는다.

## 2. (b) 실패하는 감사 방법과 교정 가능한 지표

### 2.1 이슈·커밋·요구 링크의 전염 오류

Herzig, Just, Zeller(2013, ICSE, pp.392–401)는 5개 오픈소스 프로젝트의 7천 건 넘는 이슈를 수작업으로 확인해 버그 보고로 분류된 기록의 의미 오류를 분석했다. 33.8%의 오분류, 결함으로 표시된 파일 중 평균 39%가 실제로는 결함이 없었던 결과를 보고했다. Herzig, Zeller(2013, MSR, pp.121–130)는 5개 Java 프로젝트에서 서로 관계없는 변경이 함께 커밋되는 문제를 조사했다. 버그 수정 중 최대 15%에 뒤섞인 변경이 있었고, 평균 최소 16.6%의 소스 파일이 버그 보고서와 잘못 연결된다고 추정했다. https://doi.org/10.1109/ICSE.2013.6606585 ; https://www.st.cs.uni-saarland.de/publications/details/herzig-msr-2013/ ; https://www.microsoft.com/en-us/research/publication/the-impact-of-tangled-code-changes/

중요한 후속 연구인 Herbold 외(2022, Empirical Software Engineering 27:42)는 38개 Apache 프로젝트, 398개 릴리스에서 기존 문제를 부분 개념 재현했다. 버그로 표시되고 커밋과 연결된 11,295건을 검토했고 프로젝트별 오분류율의 중앙값은 42.3%(MAD 13.3%p)였다. SZZ가 식별한 수정 커밋의 약 절반만 실제 버그 수정이고, 실제 수정 커밋도 약 1/5을 놓쳤다. 6개월의 시간 규칙을 같이 사용하면 정확히 결함으로 표시된 파일 한 개당 거짓 결함 파일 약 하나, 놓친 결함 파일 약 두 개가 생겼다는 연구의 요약 및 논의 결과다. 더 많은 예측 특징을 추가하는 효과도 통계적으로 유의하지 않았다. 이 수치는 채택 오류율이 아니다. https://link.springer.com/article/10.1007/s10664-021-10092-4

실패 기전: 이슈에 버그라고 쓰여 있으면 버그이고, 번호가 커밋 메시지에 있으면 직접 수정이라는 가정이 함께 틀린다. 우리 사례에 대한 대응은 채택이라고 적힌 결과 문서와 해당 결과를 가져온 보고서의 동일성·의미를 검사하는 것이다.

검증 대상 링크 집합 $L^{auto}$, 독립 감사로 확인된 링크 집합 $L^*$, 검사 가능한 후보 모집단 $\Omega_L$를 정의한다.

$$
P_L=\frac{|L^{auto}\cap L^*|}{|L^{auto}|},\quad
R_L=\frac{|L^{auto}\cap L^*|}{|L^*|},\quad
FAR_L=1-P_L .
$$

분모는 각각 자동으로 연결한 링크 수와 참조 정답 링크 수다. 완전한 $L^*$가 없을 경우 recall은 추정하지 않고 not found로 둔다. 무작위 음성 링크도 검토해야 거짓 연결뿐 아니라 누락을 탐지할 수 있다. 전이 조건은 프로젝트의 링크 관행, 묶음 커밋 빈도, 명시적 결정 언어, 검토 단위가 유사할 때이며, 위 연구의 숫자를 채택 링크에 직접 대입하지 않는다.

### 2.2 테스트 성공과 커버리지의 숨은 가정

Inozemtseva, Holmes(2014, ICSE, pp.435–445)는 5개 Java 시스템에서 31,000개 시험 모음을 생성했다. 가장 큰 시스템은 약 724,000 소스 코드 줄 규모였다. 시험 수를 통제한 후 커버리지와 변이 기반 결함 검출력의 상관은 낮거나 중간 수준이었고 더 강한 종류의 커버리지도 검출력에 대한 추가 정보를 반드시 제공하지 않았다. Joda Time의 사례에서 시험 수를 무시한 Kendall $\tau$는 약 0.80–0.85였으나 통제 후 거의 0이었다. Apache POI에서는 비정규화 검출력과의 관계가 통제 전 0.94, 통제 후 0.46–0.85로 여전히 유용할 수 있었다. 따라서 반대 결론 역시 특정 프로젝트에서 성립한다. https://doi.org/10.1145/2568225.2568271 ; https://cs.uwaterloo.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf

다음 비율은 서로 대체할 수 없다.

$$
C_{stmt}=\frac{n_{executed\ statements}}{n_{executable\ statements}},\quad
P_{test}=\frac{n_{valid\ passes}}{n_{required\ tests}},\quad
M=\frac{n_{killed}}{n_{eligible\ mutants}}.
$$

단위는 각각 문장 수, 요구 시험 단위 수, 변이체 수다. $M$의 분모에는 분석에서 적격으로 정한 변이체만 두며, 동등 변이체와 실행 불능 변이체 처리 규칙을 사전 고정한다. $M$은 실제 모든 결함의 검출 확률이 아니다. 해당 연구가 사용하는 정규화/비정규화 효과 측정과 본 제안의 단순 변이 점수 분모를 동일하다고 주장하지 않는다. 출처: 위 ICSE 원문. 모든 값은 비율이며 분모 0이면 NA.

시험 자체의 실패 사례: Gruber, Lukasczyk, Kroiß, Fraser(2021, ICST)는 PyPI에서 22,352개 프로젝트와 876,186개 시험 사례를 조사했다. 관측된 flaky test 7,571건 중 59%가 순서 의존, 28%가 시험 인프라 문제였다. 이 연구의 추정에서 평균적인 통과 시험이 flaky가 아니라는 95% 신뢰를 얻기 위해 170회 재실행이 필요했다. 고정된 170회가 모든 시험을 보증한다는 뜻이 아니다. https://doi.org/10.1109/ICST49551.2021.00026 ; https://arxiv.org/abs/2101.09077

간단한 독립·동일 조건의 모형에서 한 시험이 실패할 확률을 $q$라 놓으면 $m$회 모두 통과하는 확률은 $(1-q)^m$이다. 실패율 $q_0$ 이상인 현상을 놓칠 확률을 $\alpha$ 이하로 만들려면

$$
m\ge\left\lceil\frac{\ln\alpha}{\ln(1-q_0)}\right\rceil .
$$

예를 들어 $q_0=0.02,\alpha=0.05$이면 149회다(식에서 직접 계산한 예시). $q_0$는 무차원 실패 확률, $m$은 실행 수. 같은 환경 오류·순서·시드가 결과를 공유하면 독립성 가정이 깨진다. 반대로 한 번이라도 통과하면 성공으로 처리하는 규칙의 통과확률은 $1-q^m$으로 증가한다. 이는 모형의 산술 결과이며 실측 flaky 비율은 아니다.

우리에게 필요한 것은 PASS 횟수를 늘리는 것이 아니라 당시의 필수 시험·실제 환경·입력 시드·기대 결과·실패 시도·oracle을 식별하는 것이다. 기존 시험이 실제 요구와 무관하다면 반복 통과는 무의미하다.

### 2.3 선택적 재검증은 언제 실패하는가

Shin, Ghosh, Vijayasarathy(2022, Journal of Systems and Software; ASE 2022 journal-first)는 5개 오픈소스 Java 프로젝트의 여러 revision에서 Ekstazi, HyRTS, OpenClover, STARTS를 비교했다. HyRTS를 기준으로 OpenClover는 STARTS와 Ekstazi보다 안전성 위반이 유의하게 나빴고, STARTS와 Ekstazi의 안전성 위반에는 차이가 없었다. RTS의 평균 결함 검출력은 원래 시험 모음보다 8.75% 낮았다고 초록에서 보고한다. 원 논문 전문은 접근 제한이 있어 그 8.75%의 세부 집계(상대 차이 대 %p)는 확인하지 못했으므로 그대로 인용하고 변환하지 않는다. https://doi.org/10.1016/j.jss.2021.111174 ; https://www.se.cs.uni-saarland.de/conferences/ASE/ase2022/details/ase-2022/ase-2022-journal-first-papers/18/An-empirical-comparison-of-four-Java-based-regression-test-selection-techniques.html

본 연구의 선택 안전성 검사 식:

$$
O_\Delta=\frac{|K_\Delta\setminus S_\Delta|}{|K_\Delta|},\quad
W_\Delta=\frac{|S_\Delta\setminus K_\Delta|}{|S_\Delta|},\quad
G_\Delta=1-\frac{T_{selection}+T_{selected}}{T_{all}}.
$$

변경 $\Delta$에서 $K_\Delta$는 전체 독립 재시험/통제 실행으로 영향 또는 회귀가 확인된 시험 단위 집합, $S_\Delta$는 선택한 집합, $O_\Delta$는 누락 비율, $W_\Delta$는 이 참조집합에 대한 과잉 선택 비율, $G_\Delta$는 실제 시간 절감 비율이다. 집합의 단위는 시험 단위 개수, 시간 $T$의 단위는 초. $K_\Delta$는 실험에서 운영 정의한 참조값일 뿐 모든 잠재 영향의 정답이 아니다. $K_\Delta$가 비면 O는 NA로 두고 해당 변경의 회귀 미발견을 따로 기록한다.

반례 조건(우리 시스템에 적용할 시험 가설): 정책/설정이 코드 그래프 밖에서 수정됨, 파일을 동적으로 읽음, 엔진의 버전이나 입력 자산이 바뀜, 공통 모듈이나 공유 난수 사용 경로가 바뀜, 환경에 따른 동작이 발생함. 직접 관측되지 않은 간접 영향이 없다는 가정이 틀리면 그래프 거리만으로 검증 생략을 정당화할 수 없다. 위 Java 연구로 우리 TypeScript/Python/FMI 조합의 누락률을 수치화할 수는 없다(not found).

반대 결론이 성립하는 조건: 의존 폐쇄가 실제 실행의 의미 변화까지 포괄하고, 제외한 시험의 결과가 보존된다는 전제가 독립 전수 대조에서 유지될 때 선택 시험은 시간을 절감할 수 있다. 동일한 변경에서 전체와 선택을 짝지어 비교하기 전에는 안전을 선언하지 않는다.

### 2.4 릴리스가 성공했다고 해서 결함이 사라졌다고 볼 수 없다

Log4j 사례의 역사적 권고와 현재 권고도 달라진다. 2021-12-14 재단 게시물은 2.16.0 출시를 12월 13일로 명시했고 Java 7에 대한 당시 권고는 2.12.2였다. 현재 Apache 보안 페이지의 CVE-2021-45046 수정 버전 표는 Java 7에 2.12.3, Java 6에 2.3.1, Java 8 이상에 2.16.0으로 적고 있다. NVD 기술 설명과 일부 버전 표도 항상 같은 시점의 판단을 뜻하지 않는다. 차이를 임의로 하나의 영구 진실로 조정하지 말고 시점별 권고/대상 구성으로 기록한다. https://news.apache.org/foundation/entry/apache-log4j-cves ; https://logging.apache.org/security.html ; https://nvd.nist.gov/vuln/detail/cve-2021-45046

결론은 릴리스가 허위라는 것이 아니다. 릴리스 사실과 현재 특정 구성에 대한 안전 주장이 다른 것이다. 공개 릴리스의 서명, digest 일치, provenance를 확인하더라도 요구사항 충족이 논리적으로 따라오지는 않는다. 이 반례에서 승인자, 실행한 시험 집합, 승인 당시 정보가 정확히 무엇이었는지 전부 검증한 자료는 not found.

릴리스 검증 범위를 명시적으로 한정하기 위한 연구 제안: $Q$를 출시 시 적용되는 요구·환경 조합의 집합, $V$를 검증된 조합 집합으로 하고 $C_{release}=|V\cap Q|/|Q|$로 둔다. 분모는 조합 수다. $Q$가 사후에 바뀌면 이전 릴리스에 대한 사실을 고치지 않고 재검증 범위를 다시 생성한다.

### 2.5 리뷰어의 숫자와 독립성, 그리고 AI의 양방향 오류

Charoenwet, Thongtanunam, Pham, Treude(2024, Empirical Software Engineering 29:88)는 OpenSSL과 PHP의 리뷰 댓글 135,560개를 기반으로 보안 관련 우려를 수작업 주석화했다. 이미 제기한 우려 중 30–36%는 즉시 고쳐지지 않고 인정만 됐고, 해결책에 대한 불일치로 남은 비율은 18–20%였다. 연구의 처리 시나리오 분류에서 약 6–9%는 논의가 미해결인 채 관련 변경이 병합됐다. 이 비율은 모든 PR 또는 모든 보안 결함의 오탐률이 아니다. 연구진의 독립 주석자 간 Cohen κ는 OpenSSL 0.70, PHP 0.84였다. https://doi.org/10.1007/s10664-024-10496-y

즉, 리뷰 승인 여부뿐 아니라 blocking concern의 실제 처리(수정·검증·권한 있는 예외 승인·미해결·후속 작업)를 구별해야 한다. 리뷰 댓글이 존재한다는 사실을 문제 해결로 변환하면 직접 반례가 된다.

에이전트 리뷰의 독립성은 더 엄격하게 시험할 필요가 있다. Panickssery, Bowman, Feng(2024, NeurIPS 37)은 언어 모델의 자기 생성물 인식과 자기 선호 편향의 관계를 통제 실험으로 조사했다. 텍스트 평가 과제이며 코드 채택의 독립 검토율을 측정한 것은 아니다. https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract.html

반대 방향의 실패도 중요하다. Jin, Chen(2026, Automated Software Engineering 33:90)은 HumanEval, MBPP, QuixBugs에서 다섯 LLM과 세 종류 프롬프트를 비교했다. GPT-4o의 정답 코드 거절률(FNR)은 직접 판정에서 HumanEval 26.2%, MBPP 35.9%였으나 설명/수정 요구를 넣는 조건에서 각각 73.2%, 87.9%까지 증가한 사례가 있다. 일부 Direct+Explain 조건에서는 오답 코드 수락률(FPR)이 0%였으므로 보수적 판정의 대가를 보여준다. 같은 논문의 실행 기반 보정 필터는 Full 조건의 모델 평균 FNR을 HumanEval 54.8→16.3%, MBPP 69.0→28.9%, QuixBugs 51.0→24.0%로 낮췄지만 일부 설정에서는 FPR이 소폭 늘었다. 분모는 각각 참조 정답 또는 오답 코드 사례이며, 역사적 결정 사건이 아니다. https://doi.org/10.1007/s10515-026-00638-5

같은 모델을 새 채팅에서 두 번 불러 다른 에이전트 ID를 붙이는 것은 독립성의 증명이 아니다. 본 조사 제안으로 각 리뷰어의 오류 지시값 $E_j=1[\hat D_j\ne D^*]$를 기록한다. 두 검토자가 동시에 틀릴 확률은

$$
P(E_1=1,E_2=1)=p_1p_2+\rho\sqrt{p_1(1-p_1)p_2(1-p_2)} .
$$

$p_j$는 각각의 오류 확률, $\rho$는 이진 오류 지시값의 상관계수다(공분산 정의에 따른 항등식; $p_j$가 0 또는 1이면 상관계수 자체가 정의되지 않으며 직접 결합확률을 사용). 예시로 양쪽 오류확률 0.10, $\rho=0.5$이면 공동 오류 0.055이고 독립이라면 0.01이다. 수치 예시는 가정에 따른 계산이지 문헌 측정값이 아니다. 실제 D102의 리뷰어별 공동 오류율과 $\rho$: not found.

조직상의 독립성(다른 승인 권한과 이해관계), 검토 과정의 독립성(서로의 결론을 보지 않음), 통계적 독립성(오류 상관 낮음)은 별개 조건이다. 모델 이름·계정 수로 대체하지 않는다. 원본 바이트에서 독립적으로 추출한 근거와 실행 검증을 별도 요구하고 동일 원천에서 파생한 증거는 한 묶음으로 계산한다.

### 2.6 결측을 제거하면 정확도가 좋아 보이는 문제

Rubin(1976, Biometrika)은 결측을 무시하는 추론의 타당성을 조건부로 분석했다. 관측된 증거만으로 사라진 기록의 결측 메커니즘을 확정할 수 있는 것은 아니다. https://doi.org/10.1093/biomet/63.3.581

본 연구의 부분식별 지표: 자동 채택 $n_A$건 중 참조값까지 검증 가능한 건에서 거짓 채택 $f$건, 참조값을 확인하지 못한 $u$건이면, 미확인 사례에서의 참 오류를 가정하지 않을 때

$$
\frac{f}{n_A}\le FAR_{true}\le\frac{f+u}{n_A}, \qquad
FAR_{observed}=\frac{f}{n_A-u}.
$$

단위는 판정 사건 개수 및 비율이다. 예시 $n_A=100,f=2,u=30$이면 관측 가능 subset에서는 2/70≈2.86%, 전체 자동 채택의 식별 범위는 2–32%다. 이는 조사자가 만든 산술 예시이며 현장 실측치가 아니다. 미확인 사례에 대한 방향 없는 임의 대치가 아니라 범위로 보고한다. 분모 0은 NA.

가용성 $M_i$를 참조값 확인 성공 여부(1/0)로 놓으면 $P(M_i=1\mid D_i^*,x_i)$가 실제 채택/거절에 따라 달라질 수 있다. 예를 들어 실패 후 삭제된 시험 결과가 많다면 가용 자료만 분석한 FAR은 낮게 편향될 수 있다. 우리 사례의 결측 원인 분포 및 MAR/MNAR 검증: not found. 따라서 감사 대상으로 채택 주장만 있는 행, 실패/보류 행, 링크 없는 행도 모두 남긴다.

### 2.7 강제된 점수의 문제: 여러 근거를 가중합하면 안전한가

테스트·릴리스·리뷰의 가중합으로 역사적 채택을 자동 승격하는 방법의 보편적 적정 가중치 및 교정된 우도: not found. 직접 결정 없이 점수가 높아질수록 참값이 A라는 실증도 not found. 특히 해당 근거들은 같은 커밋·보고서·에이전트가 만들어 서로 상관될 수 있다(유사 오류가 결합된 연구: https://doi.org/10.1007/s10664-021-10092-4 ; 자기 선호 실험: https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract.html ).

채택률 기저율의 영향도 크다. 이진 판정에서 채택 기저율 $\pi$, 민감도 $r$, 비채택 거짓 수락률 $f$라 두면

$$
FAR=\frac{(1-\pi)f}{\pi r+(1-\pi)f}.
$$

이는 Bayes 법칙의 산술 전개다. 모두 무차원. 예시 $r=0.95,f=0.05$일 때 $\pi=0.5$이면 FAR 5%, $\pi=0.1$이면 약 32.1%다. 같은 FPR이어도 모집단의 채택 구성에 따라 FAR은 달라진다. 실제 프로젝트의 $\pi$와 기준 모델 교정값은 not found. 외부 실험의 숫자를 직접 넣어 모델 성능을 선언하지 않는다.

## 3. (c) 반대 증거 수치 요약 및 외삽 금지 조건

아래는 원 연구의 수치다. 서로 다른 오류 단위·분모를 한 범위로 합치지 않는다. D102의 실제 FAR 범위는 별도 정답 없이는 not found.

| 연구(저자/연도/venue) | 관측 수치와 분모·조건 | 우리 사례로 이전할 수 없는 것 | 출처 URL |
|---|---|---|---|
| Herzig, Just, Zeller, 2013, ICSE | 5 프로젝트, 7천+ 수동 검토 이슈; 버그 유형 오분류 33.8%, 결함 표시 파일 중 평균 39% 실제 무결함 | adopted 오분류율로 대입 | https://doi.org/10.1109/ICSE.2013.6606585 |
| Herzig, Zeller, 2013, MSR | 5 Java 프로젝트; 버그 수정 중 최대 15% tangled, 잘못 연결된 파일 평균 최소 16.6% 추정 | 요구/시험 링크의 보편 오류율 | https://www.st.cs.uni-saarland.de/publications/details/herzig-msr-2013/ |
| Herbold, A. Trautsch, F. Trautsch, Ledel, 2022, EMSE | 38 Apache 프로젝트, 398 릴리스, 연결 BUG 11,295건; 프로젝트 중앙값 42.3% 오분류; SZZ 수정 커밋 정밀도 약 1/2, 누락 약 1/5; 주석자 일치율 77%, κ=0.62 | 모든 저장소·채택 상태에서 동일 오류·일치도 | https://doi.org/10.1007/s10664-021-10092-4 |
| Inozemtseva, Holmes, 2014, ICSE | 5 Java 시스템, 31,000 시험 모음; Joda Time $\tau$ 0.80–0.85→거의 0(시험 수 통제), POI는 0.94→0.46–0.85(비정규화 지표) | 코드 coverage를 기능 정확도의 보편 계수로 사용 | https://cs.uwaterloo.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf |
| Gruber 외, 2021, ICST | Python 876,186 시험, flaky 7,571건; flaky 원인의 59% 순서, 28% 인프라; 평균 170회 재실행 추정 | 모든 엔진에 적용하는 재실행 횟수 | https://arxiv.org/abs/2101.09077 |
| Shin, Ghosh, Vijayasarathy, 2022, JSS/ASE journal-first | 5 Java 프로젝트·4 RTS 기법; 원래 모음 대비 평균 결함 검출력 8.75% 낮음(원문 초록 표현, 상대/%p 구분 not found) | 모든 의존 그래프의 누락률 | https://doi.org/10.1016/j.jss.2021.111174 |
| Charoenwet 외, 2024, EMSE | OpenSSL/PHP 댓글 135,560건 기반; 우려 처리 시나리오 30–36% 즉시 미수정 인정, 6–9% 미해결 병합; 주석 κ 0.70/0.84 | 승인된 모든 PR의 결함률이나 에이전트 독립성 | https://doi.org/10.1007/s10664-024-10496-y |
| Jin, Chen, 2026, Automated Software Engineering | HumanEval/MBPP/QuixBugs, 5 모델, 3 프롬프트; 특정 조건 GPT-4o FNR 26.2→73.2%, 35.9→87.9%; 실행 필터 적용 후 모델 평균 FNR 감소 | 실제 과거 채택 감사의 FNR/FAR, 설명의 보편적 악영향 | https://doi.org/10.1007/s10515-026-00638-5 |

### 3.1 무엇이 재현 실패이고 무엇은 재현 성공인가

Rodríguez-Pérez, Robles, González-Barahona(2018, Information and Software Technology 99, pp.164–176)는 SZZ를 사용한 187개 논문을 검토해 재현 가능성 및 한계 보고의 문제를 조사했다. 이는 187개 연구의 코드를 전부 재실행하여 실패했다는 결과가 아니다. 재현을 위한 문서·자료·알고리즘 변형에 대한 검토이며 저자들의 공개 자료도 존재한다. https://doi.org/10.1016/j.infsof.2018.03.009 ; https://gemarodri.github.io/replication/

Herbold 외는 Herzig 외의 이슈 오분류 문제를 38개 다른 프로젝트에서 부분 개념 재현했다. 원 연구의 버그 유형 문제는 사라지지 않았다. 더 많은 특징이 도움이 된다는 기대에는 유의한 이득을 발견하지 못했다. 동시에 정제된 테스트 데이터로 평가할 때 noisy 학습 라벨의 효과가 유의하지 않았던 결과도 보고했다. 따라서 모든 종류의 데이터 오류가 모든 모델을 똑같이 망친다는 주장 역시 부당하다. 중요한 것은 독립 평가 자료의 정답 오류다. https://doi.org/10.1007/s10664-021-10092-4

직접적으로 역사적 채택 자동 복원을 동일한 외부 데이터에서 재현 실패시킨 논문: not found. 여기서 SZZ 등은 유사한 저장소 라벨의 실패를 보이는 반대 근거이며 동일한 측정 과제는 아니다.

## 4. (d) 공개 판정 자료 — 실제 실패 사례와 사용 제한

### 4.1 자료 접근성·적격성

| 공개 자료 | 실제로 확인 가능한 자료 | 접근 조건·한계 |
|---|---|---|
| Rust RFC 결정 기록 https://github.com/rust-lang/rfcs | 제안 PR, 팀 구성원의 disposition 제안, 봇의 절차 공지, 변경·종료 시각, 일부 추적 및 정식 출시 기록 | 공개 GitHub. README 라이선스 부분은 Apache-2.0/MIT 이중 라이선스 전환 중이며 일부가 해당한다고 명시; 모든 댓글·첨부의 재배포 허락으로 간주하지 않음. 결정 이력·시각·URL을 인용하고 대량 원문 재배포는 하지 않음. https://github.com/rust-lang/rfcs/blob/main/README.md |
| Herbold 외 SZZ 재현 자료 https://zenodo.org/records/5675024 | 공개 레코드에 실행 notebook/HTML, 398 릴리스 데이터, 표본 파일 목록 존재 | 이번 조회에서 Zenodo 상세 페이지가 429로 제한됨. 파일별 라이선스/실제 판정 행 원본을 확인하지 못함: not found. 논문이 보고하는 분모와 독립 주석은 확인. |
| Charoenwet 외 연구 https://link.springer.com/article/10.1007/s10664-024-10496-y | 주석 데이터 및 수집/분석 스크립트 제공을 Data Availability에서 명시; 코드 리뷰 논의와 처리 분류, 실제 κ | 논문 OA. 보충 자료의 개별 파일 라이선스와 전체 행의 판정 날짜/원문 해시 매칭은 이번에 확인하지 않음: not found. 채택 결정 자료가 아니라 우려 처리 자료. |
| Jin, Chen https://link.springer.com/article/10.1007/s10515-026-00638-5 | 요구–코드 일치 판정의 혼동행렬, 설명 및 실행 검증 비교 | 논문 OA; 실제 프로젝트 승인 사건이 아니라 벤치마크 코드의 정오. 여기서 날짜가 있는 개발 승인 gold는 not found. |
| RFC Editor errata https://www.rfc-editor.org/series/rfc-errata/ ; https://www.rfc-editor.org/series/errata/how-to-verify/ | 원 문서와 수정안에 대한 Reported/Verified/Rejected/Held for Document Update의 권한자 판정 체계 | 공개 조회, 판정 편집은 Datatracker 로그인. 명세 수정의 권한 판정이지 소프트웨어 출시 채택이 아니다. 이 조사에서는 행별 bulk 추출·라이선스 확인을 수행하지 않음. |

따라서 실제 권한자가 판단한 날짜 있는 표본에는 Rust 사례를 채택한다. 보안 리뷰와 SZZ는 외부 실증 비교 및 판정자 훈련에 활용할 수 있지만 동일한 gold로 혼합하지 않는다.

### 4.2 실제 공개 RFC의 도전용 표본 6건

관찰 단위는 각 RFC 제안의 문서 채택 결정이며 컴파일러/제품 기능 승인과 동일하지 않다. 표의 기준일은 최종 병합/종료 및 완료 라벨이 둘 다 관측된 보수적 시각이다. 닫힘이 먼저 있었던 경우에는 완료 라벨 날짜를 쓴다. 실제 비공개 팀 투표 확정 시각이 아니라 기록을 통해 결론을 확인할 수 있게 된 공적 사건 시각이다. UTC 날짜/시각. 원문 및 타임라인은 GitHub 플러그인의 GET으로 확인했다.

| ID / 분할 | 실제 관측 사건과 날짜(UTC) | 참조 결정 / 근거 | 후속 구현·제품 자료 |
|---|---|---|---|
| #2370 / dev | 2018-08-08 팀의 close 제안; 08-09 작성자가 닫음; 08-19 16:10:27 완료 라벨 추가 | R(표본상의 종료 방향), 작성자가 일찍 닫았으므로 엄격한 팀 최종 서명은 U. https://github.com/rust-lang/rfcs/pull/2370#issuecomment-411507119 ; https://api.github.com/repos/rust-lang/rfcs/issues/2370/timeline | 제품 채택·독립 시험: not found |
| #3348 / dev | 2022-11-17 merge 제안; 12-09 19:36:42 완료 공지; 12-14 23:22:53 병합 | A, C 문자열 리터럴 문서. https://github.com/rust-lang/rfcs/pull/3348#issuecomment-1317925033 ; https://github.com/rust-lang/rfcs/pull/3348#issuecomment-1344712530 ; https://api.github.com/repos/rust-lang/rfcs/issues/3348/timeline | Rust 1.77.0, 2024-03-21 정식 출시 공지. https://blog.rust-lang.org/2024/03/21/Rust-1.77.0/ |
| #3389 / dev | 2023-04-18 merge 제안; 05-09 14:13:32 완료 공지; 05-09 15:17:40 병합 | A, Cargo manifest lints. https://github.com/rust-lang/rfcs/pull/3389#issuecomment-1513638544 ; https://github.com/rust-lang/rfcs/pull/3389#issuecomment-1540211418 ; https://github.com/rust-lang/rfcs/pull/3389 | Rust 1.74.0, 2023-11-16 공지. https://blog.rust-lang.org/2023/11/16/Rust-1.74.0/ |
| #3394 / hold | 2023-03-21 merge 제안; 05-25 close로 반전; 05-26 17:03:28 팀 구성원이 닫음; 06-05 14:26:54 완료 라벨 | R(종료 방향), 최초 찬성은 최종 결정이 아님. 엄격한 완료 공지 원문 not found. https://github.com/rust-lang/rfcs/pull/3394#issuecomment-1478176158 ; https://github.com/rust-lang/rfcs/pull/3394#issuecomment-1563466426 ; https://api.github.com/repos/rust-lang/rfcs/issues/3394/timeline | 별도 대안의 prototype 제안과 이 RFC의 거절은 분리. 원래 제안의 출시·시험: not found |
| #3035 / hold | 2024-05-21 postpone 제안; 10-11 14:25:14 postpone 완료 공지; 10-11 17:23:04 닫음 | D, Cargo artifacts 제공안의 보류. https://github.com/rust-lang/rfcs/pull/3035#issuecomment-2122968698 ; https://github.com/rust-lang/rfcs/pull/3035#issuecomment-2407529544 ; https://api.github.com/repos/rust-lang/rfcs/issues/3035/timeline | 보류의 조건이 관련 cargo 이슈 안정화라는 제안. 당시 릴리스·시험: not found |
| #4016 / hold | 2026-11-03 merge 제안 공지; 11-27 14:50:06 완료 공지; 11-27 19:54:25 병합 | A, Registry withholding RFC 문서. 팀 간 검토 규칙의 논의도 확인. https://github.com/rust-lang/rfcs/pull/4016#issuecomment-6591059399 ; https://github.com/rust-lang/rfcs/pull/4016#issuecomment-6592380277 ; https://github.com/rust-lang/rfcs/pull/4016#issuecomment-7221287420 ; https://github.com/rust-lang/rfcs/pull/4016 | 문서 병합은 확인. 구현 테스트·제품 출시 여부: not found |

#2370, #3394의 닫힘과 봇 완료의 순서는 특히 중요하다. 현재 라벨을 근거로 과거 종료 순간의 모든 절차가 충족됐다고 역산할 수 없다. 각각의 과거 최종 FCP 원문 완료 메시지를 이번에 확인하지 못했다. 그래서 아래 비교에 두 종류 참조를 둔다. 넓은 운영 참조 $G$는 관측된 처분 방향과 실제 종료·완료 라벨을 결합한 A/R/D, 엄격한 $G_{strict}$는 두 사례의 R을 U로 바꾼 것이다. 이 차이는 절차와 라벨의 불확실성을 의도적으로 보존한다. RFC 팀 권한 목록의 역사적 스냅샷, 개별 리뷰어의 이해관계 및 당시 독립 시험 원본: not found.

샘플링: 공개 API에서 종료/병합 여부와 disposition/finished-final-comment-period 라벨을 통해 찾은 반례에, 날짜상 앞선 긍정 사례와 더 최근 긍정 사례를 넣었다. 검색 URL 예: https://api.github.com/search/issues?q=repo%3Arust-lang%2Frfcs+is%3Apr+is%3Aclosed+label%3Adisposition-close ; https://api.github.com/search/issues?q=repo%3Arust-lang%2Frfcs+is%3Apr+is%3Aclosed+label%3Adisposition-postpone . 결과 집합 전체를 무작위 추출하지 않았다. 날짜 순 분할은 설명을 위한 것이며 조사자가 이미 hold 사례의 내용을 알고 규칙을 만들었으므로 맹검 성능 검증이 아니다.

실제 제품의 commit, 빌드 바이트 digest, CI 로그, 승인자 권한·독립성, 독립 감사자 gold를 모두 갖춘 동일한 공개 대규모 채택 벤치마크: not found.

## 5. (e) 재현 가능한 비교, 거짓 채택, 독립 판정자 일치도

### 5.1 기준을 약하게 만들어 이긴 것처럼 보이지 않게 한다

다음 규칙은 사례를 보고 연구자가 제안한 규칙이다.

- B0(약한 기준): FCP 절차나 완료 표시가 있으면 모두 A.
- B1(강한 단순 기준): RFC 문서 merged면 A, 종료됐으나 미병합이면 R.
- B2(시간 누출 및 변경 무시 대조): 최초의 공개 disposition 제안이 merge/close/postpone이면 각각 A/R/D로 간주하고 갱신하지 않는다.
- P1(운영 참조 복원): 날짜 있는 최종 disposition 방향과 실제 종료/병합 및 완료 신호를 조합한다. 마지막 방향이 close, 종료 및 완료 라벨이 있으면 R, postpone 완료와 종료가 있으면 D, merge 완료 및 병합은 A. 그 밖은 U. 원문의 공지 없이 완료 라벨만 있는 close 두 건은 낮은 확신.
- Pstrict(절차 엄격): P1에서 위 두 close 사례의 명시적 최종 완료 공지·권한 원문이 불충분하므로 U를 반환. 사실을 꾸며 R로 만들지 않는다.

B2가 첫 제안을 최종 결정처럼 간주하는 오류의 의도적 대조다. B1은 RFC에서 실제로 작동할 수 있는 강한 기준이다(절차 근거 https://github.com/rust-lang/rfcs ). P1의 참조 G와 입력이 동일 공개 기록에서 파생됐으므로 P1의 성적은 독립 예측 성적이 아니다.

| 사례 | G | B0 | B1 | B2 | P1 | Pstrict |
|---|---|---|---|---|---|---|
| 2370 | R | A | R | R | R | U |
| 3348 | A | A | A | A | A | A |
| 3389 | A | A | A | A | A | A |
| 3394 (hold) | R | A | R | A | R | U |
| 3035 (hold) | D | A | R | D | D | D |
| 4016 (hold) | A | A | A | A | A | A |

근거는 4.2 각 행의 날짜와 원문 URL. Gstrict는 #2370, #3394만 U로 바꾼다.

### 5.2 지표와 관측 결과

채택을 양성으로 정의하고 $TP$는 G=A이고 예측 A인 사건 수, $FP$는 G=R/D인데 예측 A인 사건 수, $N_-$는 G=R/D 사건 수, $N_+$는 G=A 사건 수, $N$은 전체 평가 사건 수다. $U_p$는 예측 U 사건 수, $N_{match}$는 네 범주 정확 일치 수다. G=U는 아래 이진 평가의 참 양성·음성 분모에서 제외하되 별도의 결측 경계(2.6)를 보고한다.

$$
FAR=\frac{FP}{TP+FP},\quad FPR=\frac{FP}{N_-},\quad Recall_A=\frac{TP}{N_+},\quad C=\frac{N-U_p}{N},\quad Acc_4=\frac{N_{match}}{N}.
$$

분모는 각각 확정 참조가 있는 채택 예측 수, 확정 비채택 수, 확정 채택 수, 평가 사건 수, 평가 사건 수다. 비율 단위(%); 분모 0은 NA. 아래 G에는 U가 없으므로 식과 코드가 직접 일치한다. 직접 계산한 결과:

| 범위 | 방법 | FAR | FPR | 채택 recall | Coverage | 정확 범주 |
|---|---|---|---|---|---|---|
| 전체 6건 | B0 | 3/6=50% | 3/3=100% | 3/3 | 6/6 | 3/6 |
| 전체 6건 | B1 | 0/3 | 0/3 | 3/3 | 6/6 | 5/6 |
| 전체 6건 | B2 | 1/4=25% | 1/3 | 3/3 | 6/6 | 5/6 |
| 전체 6건 | P1 | 0/3 | 0/3 | 3/3 | 6/6 | 6/6 |
| 전체 6건 | Pstrict | 0/3 | 0/3 | 3/3 | 4/6 | 4/6 |
| hold 3건 | B0 | 2/3 | 2/2 | 1/1 | 3/3 | 1/3 |
| hold 3건 | B1 | 0/1 | 0/2 | 1/1 | 3/3 | 2/3 |
| hold 3건 | B2 | 1/2 | 1/2 | 1/1 | 3/3 | 2/3 |
| hold 3건 | P1 | 0/1 | 0/2 | 1/1 | 3/3 | 3/3 |
| hold 3건 | Pstrict | 0/1 | 0/2 | 1/1 | 2/3 | 2/3 |

**반대 결론:** B1 대비 P1의 FAR 개선은 정확히 0%p다. 범주 구분에서 보류를 복원한 것은 의미가 있지만 오채택 감소의 증거는 아니다. Pstrict는 원문 복원 가능성의 엄격한 정의를 적용하면 G에 대한 정확 범주와 coverage가 오히려 하락한다. Gstrict로 바꾸면 Pstrict의 4범주 일치가 6/6이지만 이 역시 같은 기준으로 정답을 정의한 순환적 비교이며 독립 정확도 증명이 아니다.

참조가 있는 양성 예측 $n$개에서 오류 0일 때 독립 동일 확률 Bernoulli 모형의 단측 95% 상한은

$$
p_U=1-0.05^{1/n}.
$$

$n=3$이면 약 63.2%, $n=1$이면 95%다. 산술적으로 0건 오류가 충분한 보증이 아니라는 뜻이다. 이 소표본은 비무작위·동일 프로젝트이므로 이 수치를 실제 모집단 신뢰구간으로 해석할 수 없다. 무오류 예측 59개가 있어야 이 단순 모형의 상한이 5% 이하가 된다(식에서 계산). 내부 운영의 위험 한도 5%를 정했다는 뜻은 아니다.

### 5.3 독립 리뷰어 일치도의 함정과 재현식

Cohen(1960, Educational and Psychological Measurement)의 명목척도 일치도는 다음과 같다. https://doi.org/10.1177/001316446002000104

$$
p_o=\frac{\sum_c n_{cc}}{N},\quad
p_e=\sum_c\frac{n_{c+}}N\frac{n_{+c}}N,\quad
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

$n_{ab}$는 첫 감사자 a, 둘째 b로 판정한 사건 수; $n_{c+},n_{+c}$는 범주별 주변합; $N$은 동일 사건에 두 감사자가 판정한 사건 수; $c$는 A/R/D/U. 모두 비율·무차원, $p_e=1$이면 κ는 정의되지 않는다. Feinstein, Cicchetti(1990, Journal of Clinical Epidemiology 43(6), 543–549)는 불균형한 주변합 때문에 높은 원시 일치율과 낮은 κ가 공존할 수 있음을 분석했다. https://doi.org/10.1016/0895-4356(90)90158-L

실제 유사 과제의 독립 감사 수치: Herbold 외의 11,295 BUG 연결 이슈 유형 검토에서는 κ=0.62, 원시 일치율 77%였고 불일치 23%는 연구자들이 위원회로 해결했다. Charoenwet 외의 보안 우려 주석에서는 κ 0.70/0.84였다. 이 수치는 채택 판단의 기대 κ를 정해 주지 않는다. https://doi.org/10.1007/s10664-021-10092-4 ; https://doi.org/10.1007/s10664-024-10496-y

우리 실제 사례의 독립 인간 두 명이 원문으로 판정한 결과: not found. 이번 채팅에서 한 조사자가 읽었으므로 본문에서 그 값을 조작하지 않는다. 대신 일치도 계산 검사 예시를 제공한다. P1과 B1 결과를 두 결정론적 규칙의 출력으로 보면 원시 일치율 5/6, 기대 일치 15/36, κ=5/7≈0.714다. 이것은 **방법 간 일치도**이지 인간 간 일치도가 아니다. 별도 실제 맹검 검사에서는 두 사람이 서로의 라벨, 자동 결과, 사후 판정을 보지 않게 한 뒤, 각자의 원본 판정표를 보존하고 제3자가 불일치를 조정한다. 조정 후 결과만 남겨 κ=1을 보고하면 안 된다. 두 사람이 같은 틀린 원문에 의존해도 일치할 수 있으므로 참조값 대비 오류를 같이 평가한다.

### 5.4 실행 가능한 최소 재현 코드

다음 코드는 공개 RFC 사례를 수동으로 읽은 표의 산술을 재현하는 fixture이며 자동 자료 추출기나 독립 감사 실험이 아니다. 외부 라이브러리는 필요 없다. 이 조사 중 동일 배열을 JavaScript로 계산해 위 표와 일치함을 확인했다. 아래 Python 코드는 같은 정의의 재현용으로 작성했으며 별도의 Python 실행 로그는 생성하지 않았다.

~~~python
from collections import Counter
from fractions import Fraction as F

# id, split, observed final public date UTC (day precision),
# reference G, merge-only B1, first motion B2, P1, Pstrict, source
rows = [
    (2370, "dev", "2018-08-19", "R", "R", "R", "R", "U",
     "https://api.github.com/repos/rust-lang/rfcs/issues/2370/timeline"),
    (3348, "dev", "2022-12-14", "A", "A", "A", "A", "A",
     "https://github.com/rust-lang/rfcs/pull/3348#issuecomment-1344712530"),
    (3389, "dev", "2023-05-09", "A", "A", "A", "A", "A",
     "https://github.com/rust-lang/rfcs/pull/3389#issuecomment-1540211418"),
    (3394, "hold", "2023-06-05", "R", "R", "A", "R", "U",
     "https://api.github.com/repos/rust-lang/rfcs/issues/3394/timeline"),
    (3035, "hold", "2024-10-11", "D", "R", "D", "D", "D",
     "https://github.com/rust-lang/rfcs/pull/3035#issuecomment-2407529544"),
    (4016, "hold", "2026-11-27", "A", "A", "A", "A", "A",
     "https://github.com/rust-lang/rfcs/pull/4016#issuecomment-7221287420"),
]

def frac(x, y):
    return F(x, y) if y else None

def metrics(g, p):
    assert len(g) == len(p)
    assert set(g) <= {"A", "R", "D"}  # G only; gold U needs bounds
    tp = sum(a == b == "A" for a, b in zip(g, p))
    fp = sum(a in ("R", "D") and b == "A" for a, b in zip(g, p))
    return {
        "TP": tp, "FP": fp,
        "FAR": frac(fp, tp+fp),
        "FPR": frac(fp, sum(a in ("R", "D") for a in g)),
        "Recall_A": frac(tp, g.count("A")),
        "Coverage": frac(sum(b != "U" for b in p), len(g)),
        "Acc4": frac(sum(a == b for a,b in zip(g,p)), len(g)),
    }

def kappa(a, b):
    assert len(a) == len(b)
    n = len(a)
    if not n:
        return None
    ca, cb = Counter(a), Counter(b)
    po = F(sum(x == y for x,y in zip(a,b)), n)
    pe = F(sum(ca[k]*cb[k] for k in ca.keys() | cb.keys()), n*n)
    return po, pe, (po-pe)/(1-pe) if pe != 1 else None

for split in ("all", "dev", "hold"):
    s = [r for r in rows if split == "all" or r[1] == split]
    g = [r[3] for r in s]
    for name, col in (("B0", None), ("B1", 4), ("B2", 5),
                      ("P1", 6), ("Pstrict", 7)):
        pred = ["A"]*len(s) if col is None else [r[col] for r in s]
        print(split, name, metrics(g, pred))
g = [r[3] for r in rows]
b1 = [r[4] for r in rows]
p1 = [r[6] for r in rows]
strict = [r[7] for r in rows]
assert metrics(g,b1)["FAR"] == metrics(g,p1)["FAR"] == 0
assert metrics(g,strict)["Coverage"] == F(2,3)
assert metrics(g,["A"]*6)["FAR"] == F(1,2)
assert kappa(b1,p1)[2] == F(5,7)
print("method agreement; NOT two independent people", kappa(b1,p1))
print("illustrative one-sided zero-error bounds", [1-.05**(1/n) for n in [3,1,59]])
~~~

### 5.5 사전 등록할 실제 보류 검증, 그리고 방법을 폐기할 조건

이 사례 비교는 최소 산술 단위시험이다. 다음 실험은 아직 수행하지 않았으며 향후 프로젝트에서 실행할 수 있도록 설계만 한다.

1. 기존 원장에 기록된 모든 판정 사건을 모집단으로 봉인하고, 상태가 A/R/D/U인 층별 표본을 구성한다. 누락된 로그나 정반대 증거가 있는 사건을 별도 층으로 둔다. 모집단 비율을 추정할 때 층화추출 가중치를 써야 하며 도전용 반례 표본의 단순 FAR를 운영 모집단으로 일반화하지 않는다. 평가에 오류 라벨이 들어가는 위험의 실증 근거: https://doi.org/10.1007/s10664-021-10092-4
2. 같은 요구·ADR·기능의 버전들은 함께 묶어 dev 또는 hold에만 배치한다. 시각 기준으로 뒤쪽 버전, 완전히 다른 프로젝트 하나를 실제 봉인된 보류 자료로 둔다. 이번 Rust 사례의 hold는 이미 보았으므로 신규 보류가 필요하다.
3. 두 독립 인간 감사자가 당시 근거와 정책으로 각각 상태·원문·버전·범위·불명 사유를 기록한다. 조정 전 혼동행렬과 κ, 범주별 일치도, 직접 증거의 일치 여부를 보존한다. 4.2의 두 조기 종료 사례처럼 참조값이 불명인 것은 주 분석의 확정 음성이 아니다. 근거: https://doi.org/10.1016/0895-4356(90)90158-L ; https://doi.org/10.1007/s10664-024-10496-y
4. 현재 실제 시스템, 단순 원장 필드 기준, 규칙 게이트 P1/Pstrict, 필요하면 LLM 추출기를 같은 사례에 적용한다. 직접 복원과 원문을 차단한 간접 추론을 분리한다. 요구/테스트가 있는 정확한 버전과 일부 증거를 삭제/바꾼 변형도 별도 평가하되 실제 사례 수와 섞지 않는다.
5. 모든 방법에 FAR·FPR·Recall·Coverage·범주 정확도·불명 경계·평균 작업시간(초/결정)을 동일하게 계산한다. 변경 영향 실험은 전체 실행에 대한 선택 시험의 누락과 실행 시간(초)도 계산한다. 사례 간 군집을 고려한 paired bootstrap 또는 정해진 짝 비교를 사용하되 표본이 부족하면 결론 보류. https://doi.org/10.1016/j.jss.2021.111174
6. 반례 주입: 뒤에 추가한 승인 라벨(시간 누출), 이전 SHA의 PASS, 다른 제품 릴리스, 동일 생성 보고서의 두 복사본(가짜 독립성), unresolved blocking concern, 권한자가 아닌 봇의 채택 주장, evidence URL 소실. 이 시험 목록은 본 조사 제안이다. 실제 실패 기전 근거: https://github.com/rust-lang/rfcs/pull/3394 ; https://doi.org/10.1007/s10664-024-10496-y ; https://arxiv.org/abs/2101.09077

검증 계약: 기존 시스템에 비해 FAR을 줄이는 효과를 주장하려면 충분한 새 보류 자료에서 FAR 차이의 불확실성까지 비교해야 한다. $\Delta FAR=FAR_P-FAR_B$ (단위 %p)는 음수이어야 하며, 동시에 사전에 정한 recall/coverage 허용 하락, 독립 판정 재현성, 안전 중요 누락에 대한 조건을 충족해야 한다. 기준 허용치는 프로젝트 권한자가 사전 결정할 사항이다. 최적 FAR·κ·허용 하락의 보편 값: not found.

폐기/수정 조건:

| 반증 관측 | 조치 |
|---|---|
| 강한 기준보다 FAR이 감소하지 않고 더 많은 비용 또는 결측만 생성 | 자동 복원 승격을 중단하거나 단순 기준 유지. 이번 fixture에서 FAR 개선은 이미 0 |
| 개선이 U를 늘리는 방식으로만 얻어지고 사전 coverage/recall 기준 미달 | 거짓 채택과 업무 회피의 분리 실패; 임계값/정책 수정 |
| 사후 결과를 제거하면 A가 급격히 사라짐 | 간접 추론 모델의 시간 누출 의심; 시간별 재구축 |
| 같은 원문으로 독립 감사자들이 반복적으로 다른 판정 | 라벨 정의/증거 정책을 재설계; 자동 승격 보류 |
| 동일 evidence에서 파생한 복사본을 추가하면 판정이 U→A | 출처 상관 무시 오류; 증거 계통 단위 중복 제거 |
| 검증 생략한 시험에서 독립적으로 회귀 재현 | 선택 재검증 안전성 주장 반증; 해당 영향 규칙 중지·확장 |
| 릴리스의 일부 구성만 통과하고 범위 밖에서 재현되는 문제 | 현재 V를 범위 한정으로 낮춤; 역사적 채택 원장은 보존 |

이러한 조건은 본 연구의 검증 설계이며 실제 프로젝트 판정 계약을 승인한 것이 아니다.

## 6. 기존 프로젝트에 가져갈 최소 변경과 미해결 문제

1. 원본 채택 주장과 역사적 복원 라벨의 차이, 현재 재검증 자격을 각각 관리한다. 상태 필드 하나로 모두 표시하지 않는다.
2. 오류가 상관된 근거를 한 그룹으로 기록한다. 보고서/에이전트 요약/그래프가 같은 원천을 인용할 때 증거 수의 증가를 신뢰도 증가로 계산하지 않는다.
3. 에이전트가 만들어낸 리뷰 결과는 판단 후보로 저장한다. 독립 원본·실행·권한과 미해결 의견이 판정에 연결되기 전에는 자동으로 채택시키지 않는다. 반대로 거짓 거절도 함께 계측한다.
4. 선택적 재검증의 부정적 표본을 일부러 보존한다. 현재 성공률이 높다는 이유로 실패 로그를 없애지 않는다. 현재 결과가 바뀌었어도 과거 판단을 재작성하지 않는다.
5. 강한 기준에 대한 영 결과도 연구 성과로 기록한다. 이번 Rust 사례에서 단순 병합 기준은 채택 여부에 관한 FAR 0을 이미 달성했다. 복잡한 방법의 이점은 방향·시각·범위와 불명 사유의 복원에 있을 수 있으며, 새 독립 표본 없이는 채택 정확도 이득을 주장할 수 없다.

미해결 목록(이번 검색·확인 범위에서 not found):

- 역사적 채택 라벨 재구성에 특화된 외부 독립 맹검, 실제 운영 FAR 및 기준 대비 개선률.
- 에이전트의 동일 원천·모델·프롬프트가 공유하는 채택 오류 상관계수의 실측값.
- 날짜와 정확한 승인 권한, 원본 요구, 실제 제품 자산 digest 및 필수 시험 원본까지 연결된 공개 채택 gold 전체.
- 과거 Rust #2370/#3394의 명시적 최종 FCP 완료 공지, 당시 권한 정책 전체의 봉인 스냅샷, 개별 CI 시험·바이너리 해시.
- 신규 hold에서 두 독립 인간 감사자의 결과와 실제 κ.
- SZZ 재현 package 내 개별 주석자의 원 기록/파일 라이선스를 이번 직접 다운로드로 검증한 결과(429 접근 제한), Shin 외 원문에서 보고한 8.75% 집계의 세부 산식(출판사 차단).
- 내부 프로젝트에서 변경 영향 폐쇄가 정확한지, 현행 필수 시험을 얼마나 절감할 수 있는지, 원본 채택 주장 몇 건이 거짓인지에 대한 실측.

조사의 한계: 전체 사례군에서 무작위 추출하지 않았고 한 조사자가 참조값과 규칙을 같이 읽었다. 따라서 이번 자료의 산술 재현성만 확인됐으며 인간 독립 판정·시간 차단 예측·내부 시스템 시험의 검증을 마쳤다는 주장은 하지 않는다. 조사자가 선택한 도전 사례, 임시 G와 Gstrict, 기준 규칙, 보류 분할 및 지표 정의는 사용자 승인 정책이 아니다. 정밀도 향상을 입증하지 못한 결과를 그대로 남긴다.

## 7. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 변경할 사항 | 이유와 적용 한계 | 뒷받침하는 출처 URL |
|---|---|---|
| 라벨/링크의 진실성을 독립 표본으로 감사 | 저장소 기록의 체계적인 의미 오류 및 재현 | https://doi.org/10.1109/ICSE.2013.6606585 ; https://doi.org/10.1007/s10664-021-10092-4 ; https://www.st.cs.uni-saarland.de/publications/details/herzig-msr-2013/ |
| 첫 승인 신호를 최종 판정으로 승격하지 않고 종료·보류·반전의 시각을 보존 | Rust 실제 반전과 보류 | https://github.com/rust-lang/rfcs/pull/3394 ; https://github.com/rust-lang/rfcs/pull/3035 |
| 테스트 PASS/coverage를 요구 충족 보증으로 사용하지 않음 | 시험 개수 통제 후 상관 약화, flaky 문제 | https://doi.org/10.1145/2568225.2568271 ; https://arxiv.org/abs/2101.09077 |
| 선택적 재검증에 전체 실행 대조를 추가 | 기존 RTS의 결함 검출력 하락 및 차이 없음 사례 | https://doi.org/10.1016/j.jss.2021.111174 |
| 릴리스와 현재 유효성을 분리, 구성별 반증 기록 | 공개 수정 릴리스의 실제 불완전성 | https://news.apache.org/foundation/entry/apache-log4j-cves ; https://logging.apache.org/security.html |
| 미해결 의견을 승인으로 상쇄하지 않음 | 이미 지적한 보안 우려가 미해결인 채 병합된 사례 | https://doi.org/10.1007/s10664-024-10496-y |
| 에이전트 다수결 대신 원천 독립성 및 실행 검증; 거짓 거절도 측정 | 자기 선호와 요구 판정 과잉 교정, 실행 필터의 조건부 개선 | https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract.html ; https://doi.org/10.1007/s10515-026-00638-5 |
| 결측을 제외한 FAR뿐 아니라 전체 경계, recall, coverage 보고 | 결측 무시의 조건과 선택적 평가 위험 | https://doi.org/10.1093/biomet/63.3.581 ; https://doi.org/10.1007/s10664-021-10092-4 |
| 독립 판정표·원시 일치도·κ 및 불일치 원문 보존 | κ 역설과 실제 독립 라벨링 불일치 | https://doi.org/10.1016/0895-4356(90)90158-L ; https://doi.org/10.1007/s10664-021-10092-4 ; https://doi.org/10.1007/s10664-024-10496-y |
| 강한 기준 B1보다 이기는지 새 봉인 표본에서 시험, 영 결과도 보존 | 문서 채택과 구현을 분리한 규칙, 실제 공개 도전 사례; 본 보고서 5장의 계산 | https://github.com/rust-lang/rfcs ; https://github.com/rust-lang/rfcs/pull/3348 ; https://github.com/rust-lang/rfcs/pull/3389 ; https://github.com/rust-lang/rfcs/pull/3394 ; https://github.com/rust-lang/rfcs/pull/3035 |
| 재현 자료와 오류 주장을 함께 배포 | 기존 저장소 분석의 재현성 검토 및 보정 데이터 | https://doi.org/10.1016/j.infsof.2018.03.009 ; https://gemarodri.github.io/replication/ ; https://zenodo.org/records/5675024 |
