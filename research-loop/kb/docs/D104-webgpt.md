---
id: D104-webgpt
question_id: D104
domain: development-management
source: webgpt
title: 호출 경로가 누락된 개발 도구의 사용률 추정
origin: platform_all/factory_automation_mvp_web/claude/vcca-root-diagnosis-discovery-apply-2-20261110.md — 직접 파일을 읽는 경로가 중계 기록에 집계되지 않음
---
# D104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D104 연구 보고서 — 부분적으로 관측되는 접근 채널에서 도구 사용량을 추정하고 퇴역 여부를 판정하는 방법

조사일: 2026-11-28. 범위: 개발자·코딩 에이전트·자동화가 사용하는 도구, 스크립트, MCP 기능, 문서/지식 접근 및 검증 작업. 직접 웹 검색을 통해 통계 원전, 개발 현장 연구, 공식 계측 문서 및 공개 데이터 자료를 교차 조사하였다. 논문의 원문을 확인할 수 있는 경우 해당 원문을 열어 읽었으며, 일부 유료 논문은 출판사 초록 및 공식 연구기관의 서지와 공개 사본까지 확인하였다. 모든 수식 중 별도 출처가 없는 수치·정책은 본 보고서의 정의, 가정 또는 계산 결과로 구분한다. 프로젝트 내부 도구별 로그와 노출 원장은 제공되지 않았으므로 실제 도구를 퇴역시키거나 실제 관측확률을 추정한 결과는 아니다.

## 0. 결론 및 근거 수준

**권고: 로그 건수 기반 퇴역 정책을 사용하지 말고, 작업 노출 원장 + 채널별 검출 확률 + 불확실성 상한 + 필수 의존성 보호 + 독립 표본 검증으로 구성된 정책을 채택하라.** 직접 관측이 0이라는 이유만으로 실제 사용량이 0이라고 판정해서는 안 된다. 표본의 포함 확률을 아는 경우 가중 추정은 통계적으로 정립된 방법이다. 포함 확률을 모르는 채널이나 전혀 계측되지 않는 접근이 존재하면 일반적으로 점추정은 식별되지 않으므로 구간과 보류 판정이 필요하다. 이 결론은 Horvitz & Thompson(1952, JASA), Rubin(1976, Biometrika), Horowitz & Manski(2000, JASA)의 원리에 근거한 본 연구의 설계 권고이다. https://doi.org/10.1080/01621459.1952.10483446 ; https://doi.org/10.1093/biomet/63.3.581 ; https://doi.org/10.1080/01621459.2000.10473902

| 근거 구분 | 내용 | 판단 |
|---|---|---|
| 확립된 결과 | 알려진 양의 포함 확률에 대한 역확률 가중, 결측 기제별 식별 조건, 미검출과 부재의 구분 | 수학적 적용 조건을 만족할 때 채택. https://online.stat.psu.edu/stat506/Lesson03 ; https://academic.oup.com/biomet/article-abstract/63/3/581/270932 ; https://www.usgs.gov/publications/estimating-site-occupancy-rates-when-detection-probabilities-are-less-one |
| 실무 구현 사례 | 분산 추적 표본화, 저장소 트래픽의 관측 범위, 패키지 사용의 접근시간 기반 대리 지표 | 실제 제품은 부분 관측을 사용한다. 다만 사용량 또는 퇴역의 정확도 보증은 아니다. https://opentelemetry.io/docs/concepts/sampling/ ; https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository ; https://popcon.debian.org/FAQ |
| 조건부·논쟁적 | 두 로그 채널을 독립으로 가정하는 포획-재포획, 시간 감쇠 점수의 임계값, 과거 사용률에서 미래 필요성을 추정, 벤치마크에서 현업으로 이전 | 별도 검증 전에는 참고치만 허용. https://doi.org/10.1093/oxfordjournals.aje.a117558 ; https://pubmed.ncbi.nlm.nih.gov/7888444/ ; https://arxiv.org/abs/2507.09089 |
| 직접적인 근거 부족 | 에이전트 프로젝트의 모든 채널에서 독립 관측으로 추정한 범용 검출률, 퇴역 적정 사용률, 오판률 | not found. 본 보고서의 합성 실험은 원리 검증이지 해당 효과의 외부 실증이 아니다. |

핵심적으로, 도구의 **사용 빈도**, **도구의 필요성**, **증거의 최신성**, **결정의 재구성 가능성**은 서로 다른 관측·판정 항목으로 유지해야 한다. 사용률 추정으로 나머지 세 가지를 대체하지 않는 것이 이 보고서의 제안이다.

## 1. (a) 운영 정의 — 무엇을 추정하고 어떤 시점에 판정하는가

### 1.1 대상과 관측 단위

한 도구를 식별하는 키를 tool_id + version + capability로 정의한다. 예를 들어 브라우저와 CLI가 같은 지식 검색 기능을 호출한다면 물리 채널은 다르나 동일한 논리 기능의 접근일 수 있다. 반대로 CLI의 read와 write는 다른 기능으로 분리한다. 작업 단위는 요구사항, 변경 요청, 결함 수정, 승인, 검증, 배포 등 독립적으로 부여된 workflow_id이다. 상위 작업이 여러 에이전트 세션을 열어도 작업 단위 분모에 중복 산입하지 않는다. 도구를 선택할 수 없었던 작업은 노출되지 않았다고 표시하되 사유는 남긴다.

이 단위는 D104를 위한 명시적 설계 선택이다. 선행 연구에서 Mylyn은 개발자의 작업별 상호작용 이력을 기반으로 문맥을 구성했고, Ko 등의 현장 연구는 클릭 수가 아니라 목표 지향 활동을 기록하였다. 작업 단위와 저수준 이벤트 단위를 분리하는 근거이다. Mik Kersten, Gail C. Murphy, 2006, ACM SIGSOFT FSE, Using Task Context to Improve Programmer Productivity, https://eclipse.dev/mylyn/publications/2006-11-mylar-fse.pdf ; Ko, DeLine, Venolia, 2007, ICSE, https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf

| 기호 | 의미 | 단위/분모 |
|---|---|---|
| $t_0$ | 퇴역 검토 결정 시각 | UTC timestamp |
| $W=[t_0-L,t_0)$ | 관측 창; $L$은 사전 지정 길이 | 일 |
| $i$ | 관측 단위 | 작업 1건 |
| $j$ | 도구/기능/버전 | 고유 ID |
| $g$ | 사전 정의한 작업 유형·환경·에이전트 종류·버전 등의 층 | 범주 |
| $E_{ij}$ | 작업 $i$에서 도구 $j$를 사용할 자격과 기회가 있었으면 1 | 이진 |
| $N_j=\sum_i E_{ij}$ | 노출된 고유 작업 수 | 작업 건 |
| $X_{ij}$ | 작업 중 실제로 기능을 한 번 이상 수행했다면 1 | 이진 |
| $C_{ij}$ | 해당 작업의 중복 제거된 실제 기능 호출 횟수 | 호출 건 |
| $R_{ijc}$ | 채널 $c$에서 실제 사용을 나타내는 증거가 포착되면 1 | 이진 |
| $O_{ij}$ | 적어도 한 채널에서 검증된 사용이 관측되면 1 | 이진 |
| $p_{ij}$ | 실제 사용했을 때 적어도 하나의 채널에 의해 포착될 확률 | 0~1, 무차원 |
| $H_j$ | 도구가 노출되어 있었던 작업시간의 합 | 시간 |
| $D_j$ | 퇴역 후보/유지/보류 결정 | 범주 |

기본 추정량은 작업당 실제 사용 비율이다.

$$
\theta_j=\frac{\sum_i E_{ij} X_{ij}}{N_j},\qquad
\lambda_j=\frac{\sum_i E_{ij} C_{ij}}{N_j},\qquad
\lambda_{H,j}=\frac{\sum_i E_{ij} C_{ij}}{H_j}.
$$

$\theta_j$는 노출 작업 중 한 번 이상 사용한 비율(0~1), $\lambda_j$는 호출/노출 작업, $\lambda_{H,j}$는 호출/노출 시간이다. 각 분모는 별도 기록하며 노출이 0이면 비율은 undefined/not found이지 0%가 아니다. 호출이 매우 많은 재시도 작업 하나 때문에 전체 채택률이 증가하지 않도록 $\theta_j$를 우선한다. 이 세 식은 본 연구의 운영 정의이며 가중치 적용의 통계적 원전은 https://doi.org/10.1080/01621459.1952.10483446 이다.

단순 노출은 작업 시작 시점의 접근 가능성을 의미한다. 사전 정한 업무 유형상 해당 기능을 사용할 합리적 기회가 있음을 뜻하는 적격 노출과 모든 프로젝트 작업을 분모로 한 전체 사용 비율을 병기한다. 적격 작업을 사후에 실제 사용 여부로 정하지 않는다. 기본 활성화/권한/설치 상태와 실제 접근, 결과 성공, 작업에 실제로 도움을 준 여부를 별도 열에 기록한다. 허용되었다는 사실과 사용했다는 사실은 같지 않다. METR의 무작위 배정 연구는 AI 허용 여부와 영상에서 확인된 사용을 별도로 취급했다. https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf

### 1.2 채널·시간 경계와 정보집합

| 채널 | 사용할 수 있는 관측 예시 | 무엇을 누락하거나 과대계수하는가 |
|---|---|---|
| 에이전트 | tool invocation ID, function name, 호출 결과, trace ID | shell 또는 다른 에이전트가 우회 실행하는 경우, 대화 요약으로 삭제된 호출 |
| 서버/API/MCP | 도구 수행 시작·성공/실패·전달 결과 | 클라이언트 캐시, 로컬 모드, 서버가 아닌 내장 기능 |
| 로컬 CLI/IDE | 명령 실행·파일 접근·테스트·편집기 이벤트 | IDE 외부의 브라우저·동료·오프라인 문서; 단순 창 포커스는 실제 호출과 다름 |
| Git/CI/리뷰 | commit SHA, 작업 실행 ID, 테스트 결과, 리뷰 결정 | 읽기·탐색·실패한 실험·로컬 시험; 커밋이 도구 이용을 의미하지 않음 |
| 파일/문서 접근 | 문서 ID·버전·읽기 완료·검색 결과 | 다운로드 후 오프라인 읽기, 요약 캐시, 접근 시간의 변경/미갱신 |
| 독립 감사 | 동의하에 녹화한 화면, 관찰자 작업 기록, 격리 환경의 별도 OS/프록시 계측 | 화면에 나타나지 않는 하위 프로세스, 비공개 접근, 관찰 반응 |

위 표의 위험은 D104의 위협모형이다. 실제 IDE 로그의 사례, GitHub 트래픽의 제한, 파일 접근시간의 제한, 분산 추적의 샘플링은 각 구현에서 관측 경계가 달라짐을 보여준다. https://abb-iss.github.io/DeveloperInteractionLogs/ ; https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository ; https://popcon.debian.org/README ; https://opentelemetry.io/docs/concepts/sampling/

결정 시점의 정보집합 $\mathcal I_{t_0}$에는 cutoff 이전에 도착한 로그, 관측 창의 도구 버전 및 설치·권한 상태, 작업 노출 원장, 수집기 heartbeat, 누락 및 보존 정책, 감사 표본, 요구/시험/산출물/승인 간 의존관계, 이미 존재하는 정책 버전만 포함한다. event_time과 ingested_at을 분리하고 늦게 도착한 이벤트는 다음 판정의 수정 근거로 남긴다. 미래 PR/테스트 결과로 과거 결정의 입력을 몰래 보완해서는 안 된다. 사후 정보는 별도 검증으로 사용한다. 이는 W3C PROV의 생성/사용/무효화 시각 개념을 활용한 제안이다. https://www.w3.org/TR/prov-o/

### 1.3 세 가지 독립 판정

- 사용량: 위 $\theta_j$와 신뢰·식별 구간, 채널별 검출률.
- 필수성: 회귀 테스트, 보안, 릴리스, 롤백, 과거 승인 재구성에 해당 버전이 필요한가. 선택적으로 제거했을 때의 반사실적 성능 $\Delta$를 별도 평가한다. 사용이 드물어도 필수일 수 있다. Debian은 접근시간상 오래된 패키지도 다른 패키지의 의존 대상이라 제거할 수 없음을 명시한다. https://popcon.debian.org/README
- 증거 유효성·재현성: 요구사항/검증/리뷰/배포 증거가 결정 당시와 현재의 소스 버전에서 각각 재구성되는가. 저빈도와 최신성의 혼동을 금지한다. https://www.w3.org/TR/prov-o/

## 2. (b) 결측 로그를 보정하는 방법과 수식

### 2.1 관측 과정의 식별 가능성

먼저 확실한 양성 관측만 사용하고 거짓 양성은 무시할 수 있다고 가정한다. 단일 채널의 경우 $O_i=X_iR_i$이고 $P(R_i=1\mid X_i=1,E_i=1,g)=p_g$라 하면 다음 관계가 성립한다.

$$
P(O=1\mid E=1,g)=\theta_g p_g.
$$

증명: $O=1$이려면 사용 및 검출이 동시에 일어나야 하므로 조건부 확률의 곱이다. 관측 비율 0.02는 실제 사용률 0.02, 검출률 1일 수도 있고 실제 사용률 0.20, 검출률 0.10일 수도 있다(가상 수치). $p$에 대한 독립 근거가 없으면 로그만으로 구별할 수 없다. 관측을 분리한 유사 모델의 근거: MacKenzie, Nichols, Lachman, Droege, Royle & Langtimm, 2002, Ecology 83(8), 2248–2255. https://www.usgs.gov/publications/estimating-site-occupancy-rates-when-detection-probabilities-are-less-one

거짓 양성률 $f_g=P(O=1\mid X=0,E=1,g)$까지 존재하면 $r_g=f_g+(p_g-f_g)\theta_g$이다. $p_g>f_g$이고 둘 다 독립 감사에서 추정된 경우에만 $\hat\theta_g=(r_g-f_g)/(p_g-f_g)$로 보정할 수 있다. 추정치가 [0,1]을 벗어나는 경우 임의로 잘라서 정당화하지 말고 계측과 추정 오차를 검토하거나 제약 우도 모델을 사용한다. 페이지 열기, 자동 프리페치, 화면 포커스를 사용으로 인정하는 대리 지표는 이런 검증 대상이다. 위 식은 조건부 확률에 따른 직접 유도이다.

### 2.2 알려진 표본 포함 확률: Horvitz–Thompson(HT)

Horvitz, D. G. & Thompson, D. J. (1952), A Generalization of Sampling Without Replacement from a Finite Universe, Journal of the American Statistical Association 47(260), 663–685. 원전 https://doi.org/10.1080/01621459.1952.10483446 ; 공개 사본 https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf ; 공식 대학 강의 https://online.stat.psu.edu/stat506/Lesson03

실제 사용한 각 작업이 포함될 확률 $p_i>0$를 알고, 분모 $N$을 전수로 알고, 중복·거짓 양성이 제거된 경우:

$$
\widehat M_{\mathrm{HT}}=\sum_{i:O_i=1}\frac{1}{p_i},
\qquad
\hat\theta_{\mathrm{HT}}=\frac{\widehat M_{\mathrm{HT}}}{N}.
$$

$M=\sum X_i$는 사용 작업 수, $p_i$는 해당 작업의 양성 증거 포함 확률이다. 고정된 모집단에 대해 $E[O_i\mid X_i=1]=p_i$이므로 $E[\widehat M_{\mathrm{HT}}]=M$. 독립 Bernoulli 포착일 때 추정 분산은

$$
\widehat{\operatorname{Var}}(\widehat M_{\mathrm{HT}})
=\sum_{i:O_i=1}\frac{1-p_i}{p_i^2},
\quad
\widehat{\operatorname{Var}}(\hat\theta_{\mathrm{HT}})
=\widehat{\operatorname{Var}}(\widehat M_{\mathrm{HT}})/N^2.
$$

이는 원전의 포함 확률 분산 공식에서 독립 포착으로 특수화한 결과다. 동일 세션이나 수집기 장애로 여러 작업이 함께 빠지면 독립식은 사용할 수 없다. 쌍별 포함 확률 $\pi_{ik}=P(i,k\text{ 모두 포함})$를 사용하거나 프로젝트·사용자·작업 단위의 군집 설계와 재표집으로 불확실성을 산출해야 한다. 희귀 사건·0건은 정규근사 분산이 0으로 오인될 수 있으므로 §2.6의 상한을 우선한다. https://online.stat.psu.edu/stat506/Lesson03 ; https://doi.org/10.1001/jama.1983.03330370053031

채널에서 모든 이벤트가 아니라 작업 전체를 표본화했다면 포함된 작업 전체의 실제 호출 횟수 $C_i$를 $C_i/p_i$로 가중한다. 호출 단위로 표본화한 경우 호출 총량을 호출별 포함확률로 보정할 수 있지만 작업 사용률에는 그대로 적용할 수 없다. 호출 $k$가 독립 확률 $s$로 보존되고 작업의 실제 호출 건수가 $m_i$라면 작업 수준의 포착률은 $p_i=1-(1-s)^{m_i}$이다. $m_i$ 자체를 모르므로 일반적으로 $p_i=s$로 놓으면 안 된다. 작업 단위 head sampling과 일관된 trace-ID 표본화가 우선인 이유이다. https://opentelemetry.io/docs/concepts/sampling/ ; https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/

분모도 표본으로만 알 수 있다면 동일한 작업 표본에 대한 Hájek형 비율 $\sum S_i E_i X_i/\pi_i \,/\, \sum S_i E_i/\pi_i$를 대안으로 검토한다($S_i$: 작업 선택 지시자, $\pi_i$: 양·음성 작업 포함 확률). 이는 일반적으로 유한표본에서 정확한 불편 추정량이 아니며 분모 추정 오차를 고려해야 한다. 실제 노출 원장을 먼저 만드는 것이 더 단순하다. 역확률 표본 추정 참고 https://online.stat.psu.edu/stat506/Lesson03

### 2.3 결측 기제: MCAR, MAR, MNAR와 채널 보존 규칙

Rubin, Donald B. (1976), Inference and Missing Data, Biometrika 63(3), 581–592, https://doi.org/10.1093/biomet/63.3.581. 아래는 이를 프로젝트 작업 표본에 대응시킨 정의이다. $S_i$는 작업 상태가 완전 관측되었는지 여부이며 $Z_i$는 작업 등록 시점에서 아는 층/환경/권한/작업 종류다.

| 기제 | 작업 수준 예시 | 수식/대응 |
|---|---|---|
| MCAR | 무작위로 일부 작업의 독립 감사 기록을 뽑음 | $P(S=1\mid X,Z)=P(S=1)$; 설계가 맞다면 단순 무작위 추정 가능 |
| MAR | 기록 확률이 이미 아는 운영체제·에이전트·날짜에 따라 다름 | $P(S=1\mid X,Z)=P(S=1\mid Z)$; 층별 보정/가중 |
| MNAR | 실패한 호출만 보존, 성공 기록만 남김, 특정 도구 사용자만 로그 기능을 끔 | 미관측 $X$ 또는 숨은 변수에 결측이 의존; 감도 분석 및 독립 계측 필요 |
| 구조적 미관측 | 로컬·오프라인·캐시 경로 전혀 계측되지 않음 | 해당 경로 $\pi=0$; 가중치로 복원 불가 |
| 저장기간 절단/검열 | 오래된 로그가 삭제됨, cutoff 뒤에 결과가 도착함 | 해당 기간 가시성 마스크 및 censoring 상태 명시 |

MCAR/MAR 여부는 로그 테이블만 보고 일반적으로 확정할 수 없으므로 감사 및 시스템 설계 근거를 보존한다. 조건부 무시 가능성에 관한 원전 https://academic.oup.com/biomet/article-abstract/63/3/581/270932 ; 미식별 및 구간에 관한 원전 https://doi.org/10.1080/01621459.2000.10473902

층별로 $n_g$개 노출 작업, $x_g$개 확실한 관측 양성, 검출률 $p_g$라 하면 $\hat\theta=\sum_g (n_g/N)x_g/(n_gp_g)$로 결합한다. $p_g$가 추정된 값이면 그 불확실성과 작업량 변화를 함께 반영한다. 다른 기간이나 저장소로 이전할 때에는 표준화 $\hat\theta_{\mathrm{target}}=\sum_g w^{\mathrm{target}}_g\hat\theta_g$를 사용하되 $w_g^{\mathrm{target}}=N_g^{\mathrm{target}}/\sum_h N_h^{\mathrm{target}}$이며 양의 지원이 없는 새 층은 보류한다. 이는 HT/층화 원리를 이용한 제안이다. https://online.stat.psu.edu/stat506/Lesson03

표본화 파이프라인의 단계별 유지 확률은 단순히 각 단계 비율을 곱하는 것이 아니라 조건부 확률의 연쇄로 계산한다. 예를 들어
$$
p=P(\mathrm{instrumented}\mid X=1)\,
P(\mathrm{sampled}\mid X=1,\mathrm{instrumented})\,
P(\mathrm{exported}\mid X=1,\mathrm{instrumented},\mathrm{sampled})\,
P(\mathrm{retained\ by\ cutoff}\mid X=1,\mathrm{exported},\mathrm{sampled},\mathrm{instrumented}).
$$
수집기 정상 시간, 샘플러 정책, 큐 드롭, 저장 보존기간은 각각 다른 원인이다. 단계별 조건을 보존한다. OpenTelemetry의 head sampling은 전체 추적 내용을 보기 전 선택하고 tail sampling은 결과의 특성에 따라 선택할 수 있다. 따라서 tail sampling 비율 하나를 모든 도구에 적용해서는 안 된다. https://opentelemetry.io/docs/concepts/sampling/ ; https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/tailsamplingprocessor/documentation.md

### 2.4 두 개 이상 접근 채널: 포획-재포획 및 반복 검출

채널 A/B에서 같은 사용 작업을 포착할 수 있고 ID를 연결할 수 있다면 A-only $a$, B-only $b$, 양쪽 $m$, 관측되지 않은 셀 $u$로 이원표를 만들 수 있다. $n_A=a+m$, $n_B=b+m$은 각 채널에 포착된 고유 사용 작업 건수이다. 독립·동질·닫힌 모집단·정확한 매칭을 가정하면 고전 추정량 $\hat M=n_A n_B/m$ ($m>0$)이다. 소표본 보정 후보는 $\hat M_C=(n_A+1)(n_B+1)/(m+1)-1$이다. $\hat M$ 단위는 사용 작업 수이다. IWGDMF, 1995, American Journal of Epidemiology 142(10), 1047–1058, https://doi.org/10.1093/oxfordjournals.aje.a117558

그러나 에이전트 클라이언트와 서버가 동일 trace ID 및 공통 수집기를 사용한다면 오류나 정책이 공통이므로 독립 가정이 쉽게 깨진다. H. Brenner (1995), Use and limitations of the capture-recapture method in disease monitoring with two dependent sources, Epidemiology 6(1), 42–48, https://pubmed.ncbi.nlm.nih.gov/7888444/ . 두 채널의 의존성 오즈비 $\omega=mu/(ab)$를 감도 파라미터로 두면 ($a,b,m>0$) $u=\omega ab/m$ 및 $M=a+b+m+u$이다. 이는 이원표 오즈비 정의를 변형한 식이다. 관측된 세 셀이 같아도 미관측 셀은 $\omega$에 따라 달라진다. 예시(가상): $a=12,b=8,m=10$이면 $\omega=0.5,1,2$에서 미관측 추정은 각각 4.8, 9.6, 19.2건이다(기대 셀 크기이므로 비정수). 이를 실제 노출 분모 $N$이 허용하는 범위로 제한한다. $m=0$이거나 매칭이 불확실하면 point estimate를 퇴역 판정에 사용하지 않는다.

채널별 사용 작업의 조건부 포착 확률 $p_c$에 대해, 채널 독립이면 $p_\cup=1-\prod_c(1-p_c)$, 독립을 모르면 적어도 $\max_c p_c\le p_\cup\le\min(1,\sum_c p_c)$라는 합집합 확률의 경계를 사용할 수 있다. 이 경계는 주어진 주변확률에 대한 수학적 결과이며 실측 $p_c$를 대체하지 않는다. 상호 배타적 채널(예: 동일 작업에서 웹 또는 CLI 한 가지 선택)은 동일 이벤트에 대한 독립 포획이 아니므로 채널 선택 확률을 먼저 모델링해야 한다.

반복 검출 방법도 참고할 수 있다. $X_i\sim\mathrm{Bernoulli}(\theta)$가 고정된 기간 동안의 잠재 상태이고 동일 작업을 $K$개의 반복 센서가 본다면, 검출 이력 $d_{ik}$에 대해 하나라도 포착된 이력의 우도는 $\theta\prod_k p_{ik}^{d_{ik}}(1-p_{ik})^{1-d_{ik}}$; 전부 0인 이력은 $(1-\theta)+\theta\prod_k(1-p_{ik})$이다. $K$는 반복 측정 수, $p_{ik}$는 해당 반복의 검출 확률이다. MacKenzie et al. (2002), Ecology, https://www.usgs.gov/publications/estimating-site-occupancy-rates-when-detection-probabilities-are-less-one . 동일 작업의 사용 상태가 반복마다 새로 변하는 경우 이 모형의 닫힘 가정이 성립하지 않으므로 실제 이벤트 모형이나 층화 감사로 전환한다. 생태 연구의 계수를 개발 로그에 이식하지 않는다.

### 2.5 독립 감사와 부분 식별

무작위로 뽑은 작업에 대해 서버 로그를 보지 않은 두 명의 판독자(또는 감사 시스템)가 독립 화면/OS/작업 기록으로 사용 여부 $X$를 라벨한다. 로그와 조인하여 $TP$=감사 양성·로그 양성, $FN$=감사 양성·로그 음성, $FP$=감사 음성·로그 양성, $TN$=감사 음성·로그 음성으로 정의한다.

$$
\hat p=\frac{TP}{TP+FN},\quad
\hat f=\frac{FP}{FP+TN},\quad
\mathrm{precision}=\frac{TP}{TP+FP}.
$$

분모가 각각 감사 양성 작업, 감사 음성 작업, 로그 양성 작업임에 유의한다. 분모가 0이면 not found. 감사 표본 자체가 비균등이면 감사 작업의 포함 확률을 이용하여 셀을 가중한다. 양성·음성 모두 선택할 수 있는 노출 원장 없이는 위의 $f$와 전체 사용률을 검증하지 못한다. 불일치 판독은 합의 기록과 unresolved 상태를 남기고 별도 민감도 분석한다. 관찰 기법의 실제 개발 분야 사례: https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf ; https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf

아예 계측되지 않는 채널의 경우 부분 식별이 우선이다. $N$개 노출 작업 중 확실한 사용 $y$, 확실한 미사용 $z$, 알 수 없는 $v=N-y-z$라 하면
$$
\frac{y}{N}\le \theta\le \frac{y+v}{N}.
$$
확실한 미사용은 로그가 비어 있다는 뜻이 아니라 감사 등으로 모든 정의된 관련 채널에서 미사용을 확인했다는 뜻이다. $p\in[p_L,p_U]$가 근거 있는 구간이고 거짓 양성이 없을 때 모집단 관측 확률 $r$에 대해서는 $\theta\in[r/p_U,\min(1,r/p_L)]$ ($p_L>0$). $p_L=0$이면 상한은 1로 둔다. 표본 관측률 $\hat r$을 사용하는 실제 판정에서는 $r$의 표본 불확실성까지 반영한다. 이 식들은 식별 경계의 직접 유도이다. 참고: Horowitz & Manski (2000), Nonparametric Analysis of Randomized Experiments with Missing Covariate and Outcome Data, JASA 95(449), 77–84, https://doi.org/10.1080/01621459.2000.10473902

### 2.6 0건의 통계적 의미, 임계값과 퇴역 손실

동질적인 사용확률 $\theta$, 독립 노출 작업 $N$, 알려진 검출률 $p$, 거짓 양성 없음이라는 모형에서 $Y\sim\mathrm{Binomial}(N,p\theta)$. 관측 0건의 확률은 $(1-p\theta)^N$이다. 일방 $1-\alpha$ 상한은
$$
U_0=\min\left(1,\frac{1-\alpha^{1/N}}{p}\right).
$$
완전 관측($p=1$), $\alpha=.05$이고 $N$이 충분히 크면 약 $3/N$이다. 0분자 해석의 고전 연구: Hanley, James A. & Lippman-Hand, Abby (1983), If Nothing Goes Wrong, Is Everything All Right? Interpreting Zero Numerators, JAMA 249(13), 1743–1745, https://doi.org/10.1001/jama.1983.03330370053031 . 본 보고서의 $p$ 보정식은 이항분포에서 직접 유도한 확장이다. $p$가 불확실하면 근거 있는 보수적 하한을 쓰며, 그 하한 자체도 추정값이면 전체 오류확률을 함께 관리한다. 예를 들어 $\alpha=.05$, 사용률 5% 미만을 입증하고자 할 때 0건이라는 조건에서 필요한 노출 수는 $N>\ln(.05)/\ln(1-.05p)$이다. $p=1,0.5,0.1$ 각각 최소 59, 119, 598작업(본 식의 계산값, 실제 데이터 아님). 의존된 작업에는 적용할 수 없다.

퇴역 판정은 과거 사용률 추정과 별도로 미래의 손실을 포함한다. $C_M$=기간당 유지 비용(원/기간), $F$=퇴역 후 예상 노출 작업 수(작업/기간), $c_F$=필요한 작업에서 해당 도구를 사용할 수 없어 생기는 추가 손실(원/작업), $P_B$=의존성 파손·규제·감사 실패의 확률, $C_B$=그 손실(원), $C_R$=복구 및 대체 비용(원)으로 제안한다. 단순화한 정책은
$$
L(\mathrm{retain})=C_M,\quad
L(\mathrm{retire})=F\theta^{\mathrm{future}}c_F+P_B C_B+C_R.
$$
중복 손실은 제거한다. 모든 비용이 같은 기간에 대해 정의되고 필수성 예외가 없을 때만 비교한다. 미래 사용률을 과거와 같다고 놓는 것은 검증할 가정이다. 임계 사용률은 나머지 항이 일정하고 $F c_F>0$일 때 $\tau=(C_M-P_B C_B-C_R)/(F c_F)$이며 범위 밖이면 경제적 결정이 이미 한쪽으로 기운 것이다. 프로젝트의 실제 비용·임계값은 not found. 이 식은 D104 정책의 제안이지 문헌에서 검증한 최적 퇴역 정책은 아니다.

안전장치: 명시적 필수 의존성이나 역사적 승인 재구성 의무가 있으면 사용량과 관계없이 유지하거나 읽기 전용 보존한다. 그렇지 않은 기능은 (i) 상한이 $\tau$ 미만이며 감사가 유효하면 퇴역 후보, (ii) 하한이 $\tau$ 이상이면 유지, (iii) 그 외는 보류·추가 계측. 후보는 비활성화/경고/복구 가능한 상태를 거쳐 승인한다. 근거: 의존성 보존 사례 https://popcon.debian.org/README ; 부분 식별 https://doi.org/10.1080/01621459.2000.10473902 ; 이력 모델 https://www.w3.org/TR/prov-o/

### 2.7 보존/선택 임계값 편향의 별도 처리

로그를 일정 기간 후 삭제하거나 오류만 수집하거나 상위 N개 도구만 저장하는 설계와, 사용량이 임계값을 넘는지 판정하는 설계는 별개이다. 전자는 관측선택이고 후자는 정책결정이다. 예를 들어 과거 로그에서 상위 도구만 남기면 숨겨진 저빈도 도구의 노출 및 사용 기록이 절단된다. 원본 선택확률이 0이었던 그룹은 후처리 가중으로 복원할 수 없다. 우선 독립적인 확률표본 스트림을 전체 기능에 유지하고 중요 오류를 전수 수집하는 별도 스트림을 두되 중복제거 및 실제 포함확률을 적용한다. https://opentelemetry.io/docs/concepts/sampling/ ; https://doi.org/10.1093/biomet/63.3.581

시간 감쇠 점수를 사용하면 점수 $s_j(t_0)=\sum_{k:t_k<t_0}w_k\exp[-(t_0-t_k)/h]$로 둘 수 있다($w_k$: 이벤트 가중치, $h$: 감쇠 시간, $t_k$: UTC 시각; 시간 단위 동일). 반감기는 $h\ln 2$이다. 점수는 최근의 관심도이지 사용확률 자체가 아니다. Mylyn은 사용 빈도와 최근성에 기반한 관심도 모델을 실제 개발 작업의 문맥에 적용한 선례이나 위의 지수식은 본 보고서의 예시이며 해당 논문의 특정 공식을 인용한 것이 아니다. https://eclipse.dev/mylyn/publications/2006-11-mylar-fse.pdf . D104에 적합한 감쇠 반감기, 무사용 일수, 안전한 최소 사용 임계값의 독립적인 검증 범위: not found.

## 3. (c) 공개 연구에서 보고된 숫자, 분모, 이전 조건

다음은 발표 당시의 관측/표본 수치이며 프로젝트 도구 사용률이나 검출률로 직접 대입하지 않는다. 현장 연구는 인간·환경·시기의 제한이 있고 기술 문서의 보존일은 관측 경계이지 검출 민감도가 아니다.

| 원전 및 근거 유형 | 수치와 단위/분모 | 해당 조건과 이전 제한 | 원문 URL |
|---|---|---|---|
| Ko, DeLine, Venolia (2007), ICSE, Information Needs in Collocated Software Development Teams | 개발자 17명, 약 90분/세션, 총 25시간 관찰; 21가지 정보 요구 유형 | Microsoft 현장 관찰, 관찰자가 목표/질문을 기록; 에이전트/무인 작업 수치 아님 | https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf |
| Damevski, Shepherd, Schneider, Pollock, Mining Sequences of Developer Interactions in Visual Studio for Usage Smells, IEEE TSE, 데이터 사이트의 2016 표기(온라인 출판 기준) | 32,811 개발시간, 196명, 개인별 7–3,129시간, 400종 초과 IDE 메시지 | Blaze Visual Studio; 실제 사용량 차이와 수집 기간 차이를 분리해야 함. 모든 OS/웹/에이전트에 일반화 불가 | https://abb-iss.github.io/DeveloperInteractionLogs/ |
| Becker, Rush, Barnes, Rein (2025), METR/arXiv 사전공개 연구 | 16명, 246 완료 작업(허용 136/금지 110), 작업당 평균 2시간. 영상 라벨링 128개/143시간 중 필터 후 74개/84시간(허용 44/금지 30); 라벨 해상도 약 10초 | 익숙한 성숙 OSS, 2025년 2–6월 모델. 허용과 실제 사용, 영상·자가보고의 차이가 검증 대상. 짧은 영상 우선 라벨링/일부 리뷰 녹화 생략으로 선택 편향 가능 | https://arxiv.org/abs/2507.09089 ; https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf |
| METR 위 연구의 관측 예 | 허용된 유효 라벨 영상 44개 중 AI 미사용 비중 16.4%로 보고(논문 C.3.2의 값 그대로; 정수 분자에 정확히 대응하는 가중/반올림 세부 not found); 금지 라벨 영상 54개 중 위반 관측 3건, 약 6%; 별도 시간 효과 추정 +19% | 사용률과 허용률 구분; 시간 효과는 당시 설정에 한정. 최근 능력/다른 작업으로의 이전은 논쟁적이며 발표 기관도 이후 결과가 이전 시기를 대변하지 않는다고 설명 | https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf ; https://metr.substack.com/p/2025-07-10-early-2025-ai-experienced-os-dev-study |
| Sigelman et al. (2010), Google Technical Report dapper-2010-1, §4.3 | 초기 production trace 표본 평균 1/1,024 후보 trace(약 0.0977%) | 대량 요청 서비스; 저트래픽에선 중요 이벤트를 놓칠 수 있어 적응적 표본화 논의. 작업 단위 사용률로 이전 금지 | https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/ ; https://s3.amazonaws.com/systemsandpapers/papers/dapper.pdf |
| OpenTelemetry 공식 sampling 문서 | 일관된 head sampling 예시 5%의 trace; 이는 예시 설정값 | 같은 trace ID 기준, 실제 전달 실패는 별도; 모든 툴의 관측률 5%가 아님 | https://opentelemetry.io/docs/concepts/sampling/ |
| GitHub 공식 트래픽/감사 로그 | 트래픽 14일, Enterprise 감사 180일, Git 이벤트 7일, 기본 표시 3개월; full clones이며 fetch는 제외 | 제품·권한·설정에 따라 범위 제한. 기간보다 오래된 0건은 사용 없음으로 해석 불가 | https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository ; https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/security-and-compliance/audit-log-for-an-enterprise |
| Debian Popularity Contest 공식 FAQ | 주별 제출, 12시간 단위 시간 절삭, 최근 30일 이내 프로그램 사용에 따른 vote | 자발적 참여 기계의 설치/접근시간 기반 지표; 간접 의존성·atime 부정확성. 개발 프로젝트의 30일 자동 퇴역 기준 아님 | https://popcon.debian.org/ ; https://popcon.debian.org/FAQ ; https://popcon.debian.org/README |
| MacKenzie et al. (2002), Ecology | 시뮬레이션에서 검출률 >0.3에서 대체로 불편; 32개 습지, 추정 점유율 0.49(관측보다 44% 증가), 다른 종 0.85(관측 0.83) | 반복 검출·닫힘·모형 조건의 생태 사례. 개발 도구의 검출률 보장 아님 | https://www.usgs.gov/publications/estimating-site-occupancy-rates-when-detection-probabilities-are-less-one |
| Yang, Jimenez, Wettig, Lieret, Yao, Narasimhan, Press (2024), NeurIPS 37, SWE-agent | 당시 pass@1: SWE-bench 12.5%, HumanEvalFix 87.7%; 분모는 각 벤치마크 문제, 호출 건수 아님 | 특정 모델/인터페이스/벤치마크 결과; 코드 에이전트의 도구 행동을 시험할 수 있으나 현업 사용률 또는 필요성으로 이전하지 않음 | https://papers.nips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html |

실제로 이 프로젝트에 설치된 MCP/CLI/웹/CI 도구별 $p_g$, $f_g$, 로그 유실률 범위, 적정 퇴역 임계값, 퇴역 후 생산성 손실·대체율에 대한 독립 공개 수치: **not found**. 따라서 다른 산업·다른 도구의 수치에서 채택 임계값을 만들지 않는다. 특히 Dapper의 1/1024는 고빈도 추적의 운영 설정이고 MacKenzie의 0.3은 특정 시뮬레이션 조건의 결과일 뿐이다.

## 4. (d) 공개 검증 자료 — 독립 관측과 접근 추적의 대응 여부

공개 자료의 평가 기준: (1) 독립적인 실제 작업/사용 라벨, (2) 동일 작업의 원래 접근 기록, (3) 작업 시작/종료와 노출 분모, (4) 샘플 선택 또는 결측 규칙, (5) 접근 조건·라이선스, (6) 별도 홀드아웃 가능성. 아래 자료는 각 일부를 충족한다. 완전한 다중 채널 기준 자료를 확인한 것으로 과장하지 않는다.

| 자료/저자 | 공개 내용과 이용 조건 | 독립 검증 적합성 및 한계 |
|---|---|---|
| ABB DeveloperInteractionLogs / Blaze | 공개 사이트에 Find in File, Call Hierarchy 두 예시 영상과 대응 로그 및 포맷; 대량 CSV는 공개 GitHub 저장소. 명시된 일반 재배포 라이선스는 조사에서 not found; 인용 조건과 권리 확인 후 원자료 재배포. https://abb-iss.github.io/DeveloperInteractionLogs/ ; https://github.com/abb-iss/DeveloperInteractionLogs/tree/master | 가장 직접적인 소규모 대응 사례. 동작 영상과 IDE 이벤트는 비교 가능한 별도 기록. 대량 로그 전체에 영상·독립 사용 라벨이 있는지는 not found. 공개 CSV의 파일명 해시는 제공되지 않는다고 문서화. 이 보고서에서는 사이트의 설명과 로그 행을 대조했으며 영상을 직접 프레임 단위 재판독하지 못했다. |
| Ko et al. (2007), ICSE | 실제 작업에 대한 관찰 방법, 논문 내 예시/통계. 공개 PDF, IEEE 권리 고지. https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf | 독립 목표 지향 관찰의 설계에 적합. 같은 참가자의 원시 접근 로그 및 전체 관찰 전사 공개 데이터는 not found. |
| METR (2025) | 공개 논문, 익명화 작업별 CSV 및 회귀 코드; CSV 스키마에 dev_id, issue_id, ai_treatment, 예상/실제 구현 시간 등이 있음. 논문은 독립 화면 라벨링 방법을 설명한다. https://github.com/METR/Measuring-Early-2025-AI-on-Exp-OSS-Devs ; https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf | 현장 검증 설계 우수. 공개 저장소의 파일 목록에서 원시 화면·개별 10초 라벨·도구 호출 이벤트의 paired export 및 명시적 데이터 재배포 라이선스는 not found. CSV로 회귀는 재현 가능하지만 도구 검출률은 재현 불가. |
| Debian Popcon | 패키지별 익명 집계; 설치(inst), 최근 사용(vote), old, recent, no-files 등 다운로드. https://popcon.debian.org/ ; https://popcon.debian.org/FAQ ; https://popcon.debian.org/README | 실제 소프트웨어 사용의 분모와 대리 측정 사례. 동일 기계의 독립 사용 라벨, 전체 설치 모집단의 참여 확률, 개인별 사건 원장, 데이터 재배포 라이선스 확인은 not found. |
| Leinonen & Hellas (2022), IDE Action Log Dataset from a CS1 MOOC, Zenodo | 오픈 데이터, CC BY 4.0, 키스트로크/IDE 이벤트, 과제 마감과 상대 시각 및 수강 통과 여부. https://doi.org/10.5281/zenodo.6903967 ; https://research.aalto.fi/en/datasets/ide-action-log-dataset-from-a-cs1-mooc/ | 누락 마스킹/분모 연습에 유용. 교육용 IDE/과제; 실제 업무의 독립 영상이나 다른 채널은 not found. 수강 통과가 특정 도구 사용의 참값은 아니다. |
| SWE-agent / SWE-bench 계열 | 공개 논문 및 코드, 에이전트 인터페이스와 벤치마크 실행. https://github.com/SWE-agent/SWE-agent ; https://arxiv.org/abs/2405.15793 | 선택된 벤치마크에서 테스트 결과와 실행 기록을 대조하는 후보. 독립 OS 감시를 새로 병행하면 도구 사용 기준 자료 구축 가능. 기본 기록만으로 우회·누락 호출을 참값으로 보증할 수 없음; 해당 paired 독립 접근 감시 자료·데이터별 재배포 조건은 not found. |
| NVIDIA Open-SWE-Traces 초기 공개 README | 207,489개 궤적을 기술한 고정 README 스냅샷. 대화·tool 호출과 결과·resolved, 허용 라이선스 기반 이슈 데이터. 데이터 카드의 라이선스 CC BY 4.0 표기는 버전별 확인 필요. https://huggingface.co/datasets/nvidia/Open-SWE-Traces/blob/81ad5141cac45fccfc5af0528fea819c6989fc05/README.md | 누락 주입에 좋은 에이전트 표본 후보. 생성 궤적이 독립 인간 업무 관찰은 아니며 성공한 trace만 고르는 정책은 별도 편향. 프로젝트의 채널 검출률을 검증하는 독립 라벨 not found. 대량 데이터 파일을 본 조사에서 다운로드/처리하지 않았다. |

보충: 본 검색에서는 화면·대화·입력 이벤트·파일 스냅샷을 함께 제공한다고 설명하는 DigitalCoach 자료도 확인했다(Chen 등, 2026, 데이터 카드의 EMNLP 표기; 72 세션, 28.1시간, 39,609 입력 이벤트, 5개 소프트웨어). 다만 대상은 CAD·생산성/창작용 도구 학습으로 개발 프로젝트와 다르고, 원문 열기 시 캐시 오류로 전체 접근·라이선스를 확인하지 못했다. 참고 후보일 뿐 실험 데이터로 사용하지 않았다. https://huggingface.co/datasets/berkeley-hci/digital-coach/blob/main/README.md

**요구 조건을 모두 충족하는 공개 독립 ground-truth + 실제 확률표본 접근 traces + 노출 분모 + 다중 접근 채널 + 퇴역 결과의 일체형 자료: not found.** ABB의 두 대응 사례는 영상 기반 실측 검증을 위한 직접적 출발점이고 METR은 작업 수준 독립 감사 설계의 근거이다. 외부 공개 데이터에서 파일/영상 원본을 재배포할 수 있는 권리를 본 보고서에서 확정한 것은 아니며, 내부 감사 자료도 최소 데이터 및 동의 원칙을 전제로 수집한다.

## 5. (e) 재현 가능한 누락 민감도 실험

### 5.1 실험 A — 고정 모집단에 대한 정확한 확률 비교(실행함)

목적은 현실에서 추정률이 얼마나 정확한지 주장하는 것이 아니라, 실제 사용을 아는 고정된 작업 집합에 누락을 가했을 때 정책이 얼마나 자주 잘못 퇴역시키는지 확인하는 것이다. 독립 Bernoulli 포착 모형은 HT 및 검출확률 모형의 특수 사례이다. https://doi.org/10.1080/01621459.1952.10483446 ; https://www.usgs.gov/publications/estimating-site-occupancy-rates-when-detection-probabilities-are-less-one

본 연구가 선택한 합성 조건(문헌 권고치 아님): $N=100$ 노출 작업, 실제 사용 작업 수 $M\in\{2,8,20\}$; 실제 유지 필요성의 단순 참값은 $M\ge 5$, 즉 사용률 5% 이상. 필수성·대체 비용은 모두 같고 예외 없음이라고 가정한다. 실제 검출 확률 $q\in\{.8,.5,.25\}$. 모델이 입력받은 검출 확률 $p=q$인 조건부터 비교한다. 모든 방법은 같은 마스킹에서 비교된다.

실제 관측 양성 수 $Y\sim\mathrm{Binomial}(M,q)$이며 이는 전체 100개 작업을 무작위로 뽑는 모형이 아니라 **고정된 $M$개의 양성 작업의 누락** 모형이다. §2.6의 초모집단 이항모형과 다르므로 다른 정확한 상한을 사용한다.

- B0(raw): $Y<5$이면 퇴역, 아니면 유지. 누락을 미사용으로 간주하는 기준선.
- B1(HT 점추정): $Y/p<5$이면 퇴역, 아니면 유지.
- B2(정확 상한): $U_M(y,p)=\max\{m\in\{y,\ldots,N\}:P_{Z\sim Bin(m,p)}(Z\le y)\ge .05\}$. $U_M<5$인 경우만 퇴역, $y\ge5$이면 유지, 나머지는 추가 감사(보류)이며 실제 집행은 유지한다.

B2는 고정된 실제 양성 개수에 대한 일방 검정의 역산으로 본 연구에서 구성했다. 참 $M\ge5$일 때 올바른 독립 검출 모형과 확정 $p$ 하에서 잘못 퇴역하는 사건은 $U_M<M$의 부분집합이며 확률은 5% 이하이다(이산 분포로 보수적일 수 있다). B2의 $p=0$ 또는 not found는 자동 보류. 다중 기능 동시 판정이라면 개별 5%가 전체 5%가 아니므로 가족별 오류 관리 또는 정책에 별도 다중 비교 예산을 적용한다.

아래 수치는 Python 표준 라이브러리로 가능한 $Y$의 확률을 모두 합산하여 계산했다. 시뮬레이션 표본 오차가 없는 이항분포 열거이며 반올림은 소수 넷째 자리까지. 분모는 각각 동일 조건에서 가능한 전체 누락 실현의 확률 합(100%)이다. B2 보류 = $Y<5$이지만 $U_M\ge5$. $M=2$에서 퇴역 비율은 적절한 퇴역 비율, $M\ge5$에서는 잘못된 퇴역 비율이다. 입력 및 결과는 본 보고서의 합성 계산이며 외부 논문 수치를 복제한 것이 아니다.

| 참 사용 수 M/100 | p=q 검출률 | B0 퇴역 % | B1 퇴역 % | B2 퇴역 % | B2 보류 % |
|---:|---:|---:|---:|---:|---:|
| 2 | .8 | 100.0000 | 100.0000 | 36.0000 | 64.0000 |
| 2 | .5 | 100.0000 | 100.0000 | 25.0000 | 75.0000 |
| 2 | .25 | 100.0000 | 93.7500 | 0.0000 | 100.0000 |
| 8 | .8 | 5.6282 | 1.0406 | 0.0084 | 5.6197 |
| 8 | .5 | 63.6719 | 14.4531 | 0.3906 | 63.2812 |
| 8 | .25 | 97.2702 | 36.7081 | 0.0000 | 97.2702 |
| 20 | .8 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 20 | .5 | 0.5909 | 0.0201 | 0.0001 | 0.5908 |
| 20 | .25 | 41.4842 | 2.4313 | 0.0000 | 41.4842 |

결과: 검출률 .5이고 실제 사용 8건이면 raw 정책은 약 63.67%를 잘못 퇴역시킨다. HT 점추정은 약 14.45%로 줄이나 제거하지 못한다. 정확 상한은 약 0.39%로 더 보수적이다. 반대로 실제 저사용 2건에서 B2는 25%만 퇴역하고 75%를 추가 감사로 보내므로 유지비 절감 능력과 안전 사이의 교환이 발생한다. $p=.25$에서 관측 0건이어도 정확 상한은 10건이므로 5건 임계값 아래로 결론 내릴 수 없다. 이 수치들은 이 절의 코드로 재현되며 실제 프로젝트 성공률이 아니다.

### 5.2 실험 B — 홀드아웃 누락 기제(실행함)

A에서 사용한 p=q 조건의 규칙을 동결하고, 실제 검출이 더 나쁜 환경을 홀드아웃으로 설정한다. $N=100,M=8,q=.1$; B1/B2가 잘못된 보정치 $p=.5$를 신뢰하는 경우와 감사로 $p=.1$을 얻은 경우 비교. 마지막에는 완전 비가시 채널($q=0$)을 제시한다. 이 또한 합성 사례이며 실제 운영 데이터의 홀드아웃이라고 주장하지 않는다.

| 실제 q | 모델 p | B0 잘못 퇴역 % | B1 잘못 퇴역 % | B2 잘못 퇴역 % | B2 보류 % |
|---:|---:|---:|---:|---:|---:|
| .1 | .5 | 99.9568 | 96.1908 | 43.0467 | 56.9101 |
| .1 | .1 | 99.9568 | 43.0467 | 0.0000 | 99.9568 |
| 0 | .5 | 100.0000 | 100.0000 | 100.0000 | 0.0000 |
| 0 | 0/미확인 | 100.0000 | 계산 불가 | 0.0000(자동 보류) | 100.0000 |

즉 독립 감사에서 얻은 검출률의 이전 가능성이 무너지면 정교한 보정도 무효화된다. $p=.5$라는 잘못된 자신감으로 퇴역한 43.05%는 본 연구가 제안한 보수적 방법의 **명시적 반례**이다. 구조적 미관측은 HT로 해결하지 못한다. 부분 식별 및 보류가 필요한 이유다. 근거: https://doi.org/10.1093/biomet/63.3.581 ; https://doi.org/10.1080/01621459.2000.10473902

### 5.3 재현 코드

다음은 실행한 열거 로직에 p=0 예외를 명시한 표준 라이브러리 코드이다. 외부 데이터, 난수, 의존 패키지가 필요 없다. 동일 입력에서 표를 재생성한다.

```python
from math import comb
from itertools import product

N, K, alpha = 100, 5, 0.05

def pmf(y, m, p):
    return comb(m, y) * p**y * (1-p)**(m-y)

def cdf(y, m, p):
    return sum(pmf(k, m, p) for k in range(min(y, m)+1))

def upper(y, p):
    if not p:
        return N
    return max(m for m in range(y, N+1)
               if cdf(y, m, p) >= alpha)

def rates(m, q, p):
    raw = ht = conservative = review = 0.0
    for y in range(m+1):
        w = pmf(y, m, q)
        raw += w * (y < K)
        if p:
            ht += w * (y/p < K)
        u = upper(y, p)
        retire = bool(p) and u < K
        defer = y < K and not retire
        conservative += w * retire
        review += w * defer
    return (round(100*raw, 4),
            round(100*ht, 4) if p else None,
            round(100*conservative, 4),
            round(100*review, 4))

for m, p in product([2, 8, 20], [.8, .5, .25]):
    print("A", m, p, rates(m, p, p))
for q, p in [(.1, .5), (.1, .1), (0, .5), (0, 0)]:
    print("B", 8, q, p, rates(8, q, p))
```

실험 A/B가 검증한 것은 특정 모형의 정책 오류율이다. 실제 프로젝트 자료, 군집 누락, 거짓 양성 또는 소스 결정 재구성에 대한 실증은 아직 아니다.

### 5.4 실험 C — 공개 ABB 자료에서의 소규모 외부 사례 대조

ABB의 공개 설명에 따르면 Example #1은 파일 내부 검색, Example #2는 Call Hierarchy 기능을 사용한다. 사이트의 텍스트 설명과 전체 공개 예시 로그를 이용하여 도구 실행 명령과 View 이벤트를 구분하였다. 관측 단위는 각각 하나의 시연 작업이다. 접근 URL: https://abb-iss.github.io/DeveloperInteractionLogs/ (Samples of data 절). 실제 영상 파일은 이 조사에서 재생하여 독립 판독하지 못했으므로 아래 참값은 **공개 제공자의 작업 설명에 따른 라벨**이며 완전 독립 관찰 정답이라고 주장하지 않는다.

| 분리 | 공개 사례 | 원본 이벤트 수 | 직접 명령 행 | 기능 전용 View 행 | 다른 행 | 참값(제공자 설명) |
|---|---|---:|---:|---:|---:|---|
| 기준/매핑 개발 | Find in File | 13 | 1 (Edit.Find) | 6 (Find and Replace) | 6 | 사용 |
| 홀드아웃 | Call Hierarchy | 8 | 1 (ViewCallHierarchy 명령) | 3 (Call Hierarchy View) | 4 | 사용 |

직접 명령이 하나라도 있으면 사용이라고 하는 B0과, 명령 또는 전용 View의 존재를 사용 후보로 인정하고 부재 시 독립 감사 전에는 미확인으로 두는 B2형 안전 정책(이름 매핑은 공개 명령 명세에 따라 고정)을 비교했다. 이 절의 임계값은 실제 사용 1작업이라는 시연 단위에 맞춘 별도 규칙이며 §5.1의 5/100과 혼용하지 않는다.

| 누락 시나리오 | Find in File (기준) B0 / 안전 정책 | Call Hierarchy (홀드아웃) B0 / 안전 정책 |
|---|---|---|
| 원본 로그 | 유지 / 유지 | 유지 / 유지 |
| 직접 명령 1행 누락 | 퇴역 / 유지 후보(전용 View 6행) | 퇴역 / 유지 후보(전용 View 3행) |
| 전용 View 모두 누락 | 유지 / 유지 | 유지 / 유지 |
| 명령·전용 View 모두 누락 | 퇴역 / 보류 | 퇴역 / 보류 |

이 계산은 공개된 행에 결정론적 필터를 적용한 대조로 재현할 수 있다. 샘플 설명에서 하나의 명령이 여러 창/파일 전환을 발생시키므로 View 건수를 호출 횟수로 세지 않는 것이 중요하다. 두 사례는 참양성만 있는 작은 예시이므로 거짓 양성률, 실제 검출률, 통계적 우월성 및 자연적으로 발생한 누락 분포의 추정은 not found. 전용 창을 열어놓기만 한 작업, 자동 시작, 잘못된 매핑의 음성 표본을 반드시 추가해야 한다. View의 존재만으로 확정된 도구 사용이라고 정의를 변경해서는 안 된다.

### 5.5 실제 프로젝트에서의 등록된 검증 계획

다음은 이후 수행할 실험 프로토콜로서 아직 실행하지 않은 작업이다.

1. 의도된 모집단과 관측 창, 도구/기능/버전 사전, 임계값과 비용표, 필수 의존성, 감사 대상의 선택확률, 정상·결측·구조적 미관측의 분류 기준을 커밋 SHA로 동결한다.
2. 작업 목록에서 로그 보유 여부와 무관한 층화 확률표본을 뽑는다. CLI, IDE, 브라우저, MCP, CI, 캐시/직접 읽기/하위 프로세스 경로를 포함한다. 해당 환경에서 가능한 별도 영상·OS/프록시 기록·작업일지로 독립 라벨을 부여한다. 화면과 서버 로그를 단순 중복 복제한 것을 독립 감사라고 부르지 않는다. 실제 연구 설계의 참고: https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf ; https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf
3. 훈련과 홀드아웃은 이벤트 행으로 섞지 말고 프로젝트/에이전트 버전/사용자/시간 창 단위로 분리한다. 홀드아웃 한 개 이상의 전혀 다른 접근 경로·보존 정책을 지정한다. 같은 작업에서 여러 번 추출한 기록을 독립 사례로 세지 않는다.
4. 독립 정답을 동결한 후 원본 trace를 (a) 독립 이벤트/작업 누락, (b) 채널 전체 정지, (c) 짧은 보존기간, (d) 오류/성공/상위 빈도 기반 선택, (e) 상관된 세션·버전 누락, (f) 중복·거짓 양성으로 변형한다. 모든 방식은 동일 마스크에서 평가한다. 임의로 진짜 데이터를 덮어쓰지 않는다.
5. 사전 정의한 무작위 샘플링/부트스트랩의 시드와 이벤트 ID를 고정하고, 동일 시드 쌍별 비교 및 프로젝트/작업 군집 수준 불확실성을 보고한다. 감사 자체의 결측 및 불일치도 별도로 표시한다.
6. 미래 홀드아웃 기간에서 실제 사용뿐 아니라 도구를 대체 또는 안전하게 비활성화한 결과(완료율, 실패, 승인 근거 재구성, 복구 비용)를 평가한다. 단순 미사용 작업도 필수 경로를 포함할 수 있으므로 위험 도구의 강제 폐기는 실시하지 않고 격리·재생·shadow 평가를 먼저 사용한다.

다음 평가지표는 D104의 정의이다. $\mathcal T_+$는 독립적으로 유지가 필요하다고 라벨된 도구/버전, $\mathcal T_-$는 퇴역 가능하다고 라벨된 도구/버전, $d_j$는 알고리즘 판정, $\mathcal T=\mathcal T_+\cup\mathcal T_-$.

$$
\mathrm{FalseRetireRate}=\frac{\#\{j\in\mathcal T_+:d_j=\mathrm{retire}\}}{|\mathcal T_+|},
\quad
\mathrm{CorrectRetireRate}=\frac{\#\{j\in\mathcal T_-:d_j=\mathrm{retire}\}}{|\mathcal T_-|},
$$
$$
\mathrm{DeferRate}=\frac{\#\{j\in\mathcal T:d_j=\mathrm{defer}\}}{|\mathcal T|},\qquad
\mathrm{FlipRate}(s)=\frac{1}{|\mathcal T|}\sum_{j\in\mathcal T}
\mathbf1[d_{j,s}\ne d_{j,\mathrm{complete}}].
$$
$$
\mathrm{MAE}_\theta=\frac{1}{|\mathcal T|}\sum_{j\in\mathcal T}
|\hat\theta_j-\theta^{\mathrm{audit}}_j|,
\quad
\mathrm{Coverage}=\frac{\#\{j:\theta^{\mathrm{audit}}_j\in[L_j,U_j]\}}{|\mathcal T|}.
$$

FlipRate의 기준은 원본 완전 기록에서 동일 알고리즘의 판정이며 실제 필요성의 정답과는 다르다. coverage의 참값은 감사된 고정 모집단 기준이어야 하며 감사 표본 추정 자체에 오차가 있을 때는 이를 반영한다. 모든 비율은 도구/버전 개수 분모, MAE는 사용률의 절대 차이(0~1), $s$는 마스킹 시나리오. 분모 0이면 not found. 희귀 필수 도구의 오류를 일반 평균으로 숨기지 않는다.

**반증 및 중단 기준(설계 제안):** (i) 홀드아웃의 참값에 대해 구간의 명목 coverage가 군집/검정 오차를 고려해도 허용 수준 아래이면 해당 검출 모형을 기각; (ii) B2가 계측 검증을 통과했다고 판정한 집단에서 사전 합의한 false-retire 한도를 초과하면 퇴역 집행 금지; (iii) 필수 검증·승인·보안·롤백 경로의 단 한 건의 파손이 있으면 사용량과 무관하게 해당 퇴역 정책을 중단; (iv) 보류가 거의 전부라 실제 저사용 도구를 구분하지 못하면 안전하지만 실용성이 없으므로 더 나은 계측 없이 제품 채택하지 않음; (v) 완전 표본에서 맞던 정책이 새로운 버전/직접 접근의 미관측에 의해 크게 뒤집히면 검출률 이전을 기각한다. 숫자 5%는 실험의 예시 오류예산이며 운영 허용 수준의 근거는 not found. 별도 사전 계약으로 확정한다.

## 6. 프로젝트 지식 기반 및 선택적 재검증에의 적용

### 6.1 노출 원장과 증거 스키마

아래는 D104를 위한 설계 제안이다. 프로젝트의 실제 스키마가 이와 같다는 주장이 아니다. W3C PROV-O (Lebo, Sahoo, McGuinness 편집, 2013 W3C Recommendation)는 entity/activity/agent, used, wasGeneratedBy, wasDerivedFrom, invalidatedAtTime 등을 정의한다. https://www.w3.org/TR/prov-o/

| 테이블/객체 | 필수 필드 | 의미 |
|---|---|---|
| workflow_exposure | workflow_id, repo_sha, actor_kind, task_type, tool_id, version, eligible, started_at, ended_at, availability_reason | 로그가 없더라도 분모를 구성하는 작업 원장 |
| access_event | event_id, logical_call_id, workflow_id, tool_id/version, channel, event_time, ingested_at, attempt, outcome, source_hash, trace_id | 논리 호출의 중복 제거, 성공/실패 분리 |
| observation_policy | channel, valid_from/to, sampling_unit, inclusion_probability, policy_hash, retention_until, collector_health, drops, capture_state | 검출확률과 저장 실패의 근거; unknown/zero 구분 |
| audit_sample | workflow_id, inclusion_probability, blinded_ground_truth, reviewer_id, evidence_hash, label_status, disagreement, adjudication | 독립 참값과 대표성 근거 |
| decision_record | decision_id, cutoff, window, source_snapshot_sha, model_version, code_hash, p_interval, denominator, estimate, interval, threshold, rationale, decision, dependencies, reviewer | 결정 당시 상태를 재구성하는 기록 |
| evidence_link | requirement_id, change_sha, test_id/version, test_run_id, review_id/version, artifact_digest, dependency_type, generated_at, invalidated_at, revalidated_at | 변경의 영향 경로와 증거 갱신 |

판정의 입력은 원본의 위치만이 아니라 원본의 버전·해시·보존 조건·추출 코드와 입력 시각이어야 한다. 외부 로그가 삭제되어도 정책상 필요한 최소 재현 표본과 집계·검증 해시를 합법적 보존 기간 안에 남기고, 접근권한/민감 정보 때문에 원본을 보존할 수 없다면 재현성의 제약을 결정에 기록한다. 해시 자체가 원본을 복구해주는 것은 아니다. 이는 PROV의 provenance 표현을 채택한 프로젝트 정책 제안이다. https://www.w3.org/TR/prov-o/

### 6.2 변경 시 선택적 재검증

변경 집합 $\Delta$에서 요구·기능·시험·증거·리뷰·산출물 의존관계를 따라 영향을 받는 증거 집합 $A(\Delta)$를 계산한다. 필요 검증 집합을 $T_\Delta$로 두고, 현재 소스 해시 및 조건에 대해 다시 유효하다고 확인한 증거만 pass로 센다. 동적 로그에서 접근이 안 보였다는 이유로 의존관계를 제거하지 않는다.

정적/동적 의존성 분석 기반 안전한 회귀 시험 선택의 선례: Rothermel, Gregg & Harrold, Mary Jean (1997), A Safe, Efficient Regression Test Selection Technique, ACM Transactions on Software Engineering and Methodology 6(2), 173–210. 원문 검색 결과/공개 사본 https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf . 이 연구의 안전성은 논문이 명시한 분석 조건과 원래 시험 집합에 한정한다. 모든 동적 에이전트 의존성이나 의미적 요구사항까지 자동으로 보장한다고 해석하지 않는다. 그래프 경로 누락, 플러그인 동적 실행, 버전 추적 불능이면 영향 범위를 넓히거나 전체 재검증을 선택한다.

D104에서 정의하는 증거 상태와 지표는 다음과 같다.

$$
\mathrm{Freshness}=
\frac{\#\{\text{필요 증거 중 현재 버전/조건에 유효}\}}{\#\{\text{필요 증거}\}},
$$
$$
\mathrm{DecisionRecoveryRate}=
\frac{\#\{\text{원본 cutoff 스냅샷에서 입력·정책·결정이 일치}\}}{\#\{\text{독립 감사 대상 결정}\}},
$$
$$
\mathrm{ImpactRecall}=\frac{|T_\Delta\cap T_{\mathrm{oracle}}|}{|T_{\mathrm{oracle}}|}.
$$

$T_{\mathrm{oracle}}$은 홀드아웃 변경에서 전수 시험/독립 영향 분석으로 확인한 필요한 검증의 집합이며 $T_\Delta$는 선택된 시험 집합이다. 분모 0 또는 원본 없음은 not found. Freshness는 전체 요구 증거의 수(누락된 필요 증거도 분모), DecisionRecoveryRate는 감사된 과거 결정 수, ImpactRecall은 독립 정답 시험 수이다. 사용률 $ \theta$와 독립적으로 보고한다. 일치란 단순 최종 라벨 일치뿐 아니라 원본 증거를 읽을 수 있고 동일 정책·분모·포함확률·변경 이력을 재구성함을 뜻한다. 비결정적 모델이 포함되면 당시 산출물/버전/시드와 허용 오차 기준을 별도 저장한다.

본 연구의 지표는 제안이며 문헌상 같은 명칭의 통일된 표준값을 주장하지 않는다. 근거: provenance 모델 https://www.w3.org/TR/prov-o/ ; 선택적 시험의 조건부 안전성 https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf

### 6.3 권고 상태 흐름과 도입 순서

ACTIVE → RETIRE_CANDIDATE → DISABLED_REVERSIBLE → RETIRED_WITH_ARCHIVE의 순서로 두고 어느 단계에서든 예외·의존성·감사 실패를 확인하면 RETAIN/REVIEW 또는 복구한다. 미관측은 UNKNOWN으로 기록한다. 과거 결과의 재구성이 필요한 도구는 실행을 제한하더라도 버전/소스/실행 환경/결정 근거를 별도 보존한다. 제안의 배경은 접근시간에 기반한 패키지의 low-use 판정에도 의존성 보호가 필요하다는 사례와, 버전/시간/출처를 명시하는 PROV이다. https://popcon.debian.org/README ; https://www.w3.org/TR/prov-o/

도입 우선순위: ① 작업 노출 원장과 채널 맵, ② 적은 양의 독립 확률 감사, ③ 채널별 검출·오탐·누락 추정, ④ HT/부분 식별/보류 정책 shadow 운용, ⑤ 로그 마스킹과 홀드아웃 검증, ⑥ 영향도·재구성·비용 통과 후 가역 퇴역. 모든 숫자와 임계값은 승인 전 정책 버전에 고정한다. **자동 퇴역을 실서비스에 즉시 활성화할 근거는 not found.**

## 7. 조사 한계와 미해결 항목

| 항목 | 결과 |
|---|---|
| 알려진 표본 확률의 사용 추정, 부분 식별, 반복 검출의 통계 근거 | 확보; 적용 가정 명시 |
| 실무 로그 보존/샘플링 제약 사례 | 공식 문서와 기술 보고서 확보 |
| 영상 및 IDE 로그 대응 공개 소규모 자료 | ABB 2개 공개 사례 발견; 동작 설명과 로그 행 대조, 영상 직접 재판독 not found |
| 독립 다중 채널의 전체 작업별 ground truth와 자연 누락 traces 공개 데이터 | not found |
| 실제 프로젝트 도구별 검출률/거짓 양성률/노출 원장 | not found |
| 범용 퇴역 임계값과 임계 기간 | not found |
| 실제 퇴역 후 효과와 비용의 인과 검증 | not found |
| 실제 프로젝트 및 독립 공개 대규모 데이터에서의 외부 검증 | not found; 합성 열거와 공개 예시의 결정론적 마스킹만 수행 |
| 일부 원전의 유료/오류 제한 | Rubin·포획-재포획·Hanley·Horowitz/Manski는 확인 가능한 초록과 공개 자료에 의존. METR/Ko/HT는 PDF 원문 열람 및 페이지 확인, Dapper는 공개 사본 텍스트 열람(페이지 이미지 요청 실패). Mylyn/회귀시험 논문은 공개 검색 본문과 서지 확인 범위로 제한. DigitalCoach 접근 조건 확인 실패. |

문헌 검색은 일반 웹 검색이며 체계적 문헌고찰의 모든 DB 검색·중복 제거·PRISMA 절차를 수행한 것은 아니다. 검색어는 developer activity ground truth IDE logs, screen recording paired access traces, tool telemetry sampling, missing data Horvitz Thompson Rubin Manski, capture recapture dependence, software feature retirement package atime, SWE-agent trajectories, GitHub audit retention, METR screen recordings, provenance/ regression test selection 등으로 확장했다. 공개 자료의 원시 영상/전체 데이터 파일을 내려받아 개인정보·라이선스까지 감사한 것은 아니다. 따라서 위의 not found는 이번 조사에서 검증 가능한 자료를 찾지 못했다는 의미이지 자료가 절대 존재하지 않는다는 주장으로 쓰지 않는다.

## 8. 최종 권고-출처 URL 매핑표

| 권고 ID | 구체적 권고 | 지지 근거/수준 | 출처 URL |
|---|---|---|---|
| R01 | 도구 ID·버전·기능 기준, 고유 작업 노출 원장 및 사용률/호출률 분리 | 작업 문맥 선례 + 운영 정의 | https://eclipse.dev/mylyn/publications/2006-11-mylar-fse.pdf ; https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf |
| R02 | 노출 분모를 별도 기록하고 미설치·권한 부족·계측 중단·비관측을 구분 | 표본 추정의 전제, 제품 관측 경계 | https://online.stat.psu.edu/stat506/Lesson03 ; https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository |
| R03 | 전체 기능에 양의 포함확률을 가진 작업 표본을 보존하고 가중치 적용 | HT 원전, 일관된 확률표본 구현 | https://doi.org/10.1080/01621459.1952.10483446 ; https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/ |
| R04 | tail 정책, 보존 기간, 오류 큐, drop, 접근 경로를 별도 기록 | 관측 편향 원리 및 운영 사례 | https://doi.org/10.1093/biomet/63.3.581 ; https://opentelemetry.io/docs/concepts/sampling/ ; https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/tailsamplingprocessor/documentation.md ; https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/security-and-compliance/audit-log-for-an-enterprise |
| R05 | 층별 독립 감사로 p와 f를 추정; 양성/음성 표본 모두 확보 | 실제 개발 관찰의 설계 선례, 검출확률 원리 | https://www.microsoft.com/en-us/research/wp-content/uploads/2007/05/icse07_ko.pdf ; https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf ; https://www.usgs.gov/publications/estimating-site-occupancy-rates-when-detection-probabilities-are-less-one |
| R06 | 포획-재포획은 매칭/닫힘/동질·독립을 확인하고 의존성 민감도 제공 | 방법론 원전 및 한계 연구 | https://doi.org/10.1093/oxfordjournals.aje.a117558 ; https://pubmed.ncbi.nlm.nih.gov/7888444/ |
| R07 | 포함확률 0/미확인 층은 부분 식별 및 보류 | 미식별 원전 | https://doi.org/10.1080/01621459.2000.10473902 ; https://doi.org/10.1093/biomet/63.3.581 |
| R08 | 0건에도 정확한 상한과 분모를 표시하며 점추정으로 자동 퇴역하지 않음 | 0분자 연구; D104의 확률 유도 및 실험 A/B | https://doi.org/10.1001/jama.1983.03330370053031 ; https://doi.org/10.1080/01621459.1952.10483446 |
| R09 | 접근시간/최근성/조회수는 대리 지표; 설치·의존성·실제 사용을 구별 | 실제 패키지 관리 및 작업 관심도 사례 | https://popcon.debian.org/FAQ ; https://popcon.debian.org/README ; https://eclipse.dev/mylyn/publications/2006-11-mylar-fse.pdf |
| R10 | 공개 ABB 사례로 파서/마스킹 smoke test, 더 큰 에이전트 자료는 외부 검증 후보 | 공개 대응 샘플; 대규모 독립 참값의 한계 | https://abb-iss.github.io/DeveloperInteractionLogs/ ; https://github.com/abb-iss/DeveloperInteractionLogs/tree/master ; https://arxiv.org/abs/2405.15793 ; https://huggingface.co/datasets/nvidia/Open-SWE-Traces/blob/81ad5141cac45fccfc5af0528fea819c6989fc05/README.md |
| R11 | 완전 기록 기준선과 동일 마스크의 paired 평가, 새 버전/채널 홀드아웃 | 실험 설계 제안; 외부 현장 연구의 관측 방법과 모형 한계 | https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf ; https://doi.org/10.1093/biomet/63.3.581 |
| R12 | 중요/희귀 경로에 충분한 표본을 유지; 대량 시스템 샘플율 복제 금지 | Dapper의 저트래픽 예외 | https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/ ; https://s3.amazonaws.com/systemsandpapers/papers/dapper.pdf |
| R13 | 소스 해시·결정 cutoff·근거 버전·정책을 함께 보존; 재구성률 별도 측정 | W3C 권고 및 D104 운영 정의 | https://www.w3.org/TR/prov-o/ |
| R14 | 변경 영향 의존성 기반 선택 재검증; 계측 부재를 의존성 부재로 해석하지 않음 | 조건부 안전 회귀 시험 선택 연구와 패키지 의존성 선례 | https://www.cs.purdue.edu/homes/xyzhang/spring07/Papers/p173-rothermel.pdf ; https://popcon.debian.org/README |
| R15 | 임계값과 손실 계약을 별도 승인하고 가역적 퇴역/필수 경로 보존 | 위험 기반 설계 제안; 공개 원전은 부분 식별 및 의존성 보호를 지지하나 최적 임계값·효과는 not found | https://doi.org/10.1080/01621459.2000.10473902 ; https://popcon.debian.org/README ; https://www.w3.org/TR/prov-o/ |
