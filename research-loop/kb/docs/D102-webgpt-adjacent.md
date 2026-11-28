---
id: D102-webgpt-adjacent
question_id: D102
domain: development-management
source: webgpt-adjacent
title: 시험 통과와 채택 결정이 분리된 기록의 감사
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 화면 확인·독립 검토·채택 근거가 다른 과거 판정
---
# D102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D102 — 역사적 채택 판정의 감사: 이웃 분야와 2021–2026년의 진전

조사 기준일: 2026-11-29. 조사 방법: 일반 채팅에서 공개 규정·기관 문서·학술 원문·원 연구의 공개 초록 및 사례 기록을 직접 검색하고 대조했다. Deep Research는 사용하지 않았다.

## 0. 요약: 무엇이 일반 조사에 추가되는가

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D102/webgpt.md (master에서 읽은 blob SHA 4fe4099323db1e538ef8ffe2c50528305434ecd4)를 먼저 확인했다. 그 보고서의 PEP·PR·ADR·SLSA·CI·회귀시험 사례와 기본 판정 원장 설계는 되풀이하지 않는다. 이번 보고서는 규제 의사결정, 재무 감사, 의료 연구의 근거 평가, 표본 통계, 머신러닝의 평가 보정, 운영연구의 비용 제약 아래 검증이라는 관점에 한정한다.

핵심 발견은 **채택의 역사적 사실을 복원하는 작업과 그 사실이 오늘날 어떤 범위의 사용을 정당화하는지 평가하는 작업에는 서로 다른 감사 방법이 필요하다**는 것이다. 일반 보고서의 분리를 전제로, 이번에는 다음 다섯 가지를 추가한다.

1. 의약품 평가처럼 승인 대상 범위와 위험 완화 조건까지 결정의 일부로 복원한다. 좋은 시험 결과를 근거로 승인을 대체할 수 없다. 실제 EMA의 Leqembi, Kisunla, Qalsody 사례가 이 구별의 반례를 제공한다. https://www.ema.europa.eu/en/news/leqembi-recommended-treatment-early-alzheimers-disease ; https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-approval-marketing-authorisation-kisunla-donanemab-outcome-re-examination_en.pdf ; https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody
2. 항공·공정안전·AI 의료기기의 변경관리처럼 기존 증거를 재사용해도 되는 조건을 미리 정의하고 그 경계를 넘을 때 재검증한다. https://www.law.cornell.edu/cfr/text/14/21.101 ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence
3. 재무 감사의 표본 설계와 최신 ML의 위험 제어를 결합한다. 검증 비용 때문에 전수를 볼 수 없어도 무작위 확인 표본, 허용 오차, 검정 위험을 분리하면 감사의 신뢰도를 추정할 수 있다. https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 ; https://arxiv.org/abs/2110.01052
4. Cochrane RoB 2처럼 세부 질문·답변 근거·예외 사유를 표준화하고 인간 두 명의 일치도를 실제로 측정한다. 일치도 향상의 실증 연구도 있으나 소프트웨어 감사에 동일한 수치가 나온다는 근거는 없다. https://doi.org/10.1016/j.jclinepi.2021.09.021
5. 모델이 많은 기록을 일괄 판정하더라도 그것을 gold로 취급하지 않는다. 능동 평가(active testing) 및 prediction-powered inference(PPI)로 소량의 독립적으로 확인된 gold를 활용하여 모집단 추정치를 보정할 수 있다. https://proceedings.mlr.press/v139/kossen21a.html ; https://doi.org/10.1126/science.adi6000

**증거 수준 표기:** [확립]은 공식 규정·지침의 명시 내용, 명시한 가정하에서 성립하는 수학 또는 출처에 의해 직접 관측된 사실이다. [관행]은 해당 기관·연구가 실제 사용한 절차이며 전체 산업의 보편 관행을 뜻하지 않는다. [제안]은 D102에 대한 이식 설계다. [논쟁/미검증]은 목표·가정·표본이 달라 아직 직접 일반화할 수 없는 주장이다. 법적 의무를 우리 개발 프로젝트에 적용하라는 뜻은 아니다.

### 가정 및 조사 한계

- 채택은 사용자 이용률이 아니라 권한 있는 개발 의사결정이다. 요구사항, 코드, 실행 시험, 리뷰, 산출물, 릴리스 사이의 연결은 일부 존재하되 완전성은 아직 확인하지 않았다고 가정한다. 우리 시스템의 실측 FAR, 독립 평가자별 라벨, 복원 비용은 not found.
- 분석 단위는 변경 한 건 전체가 아니라 특정 대상 버전·사용 범위·결정 단계·시점의 사건이다. 내부 정책의 권한과 실제 허용 위험은 확인되지 않았으므로 임의로 확정하지 않는다.
- 이웃 산업의 사례는 해당 산업 결정의 실제 정답 또는 근거 감사의 정답을 제공한다. D102의 직접적인 알고리즘 성능 증거와는 다르다.
- 본 조사는 서술적 조사이며 모든 2021–2026 문헌을 포괄하는 체계적 고찰이 아니다. 일부 출판사와 EMA 페이지의 재열람은 403/429 또는 CAPTCHA로 제한되었다. 공개 초록/검색에서 제공된 공식 원문 텍스트 또는 실제 열린 원문 범위에서만 기술했다. EMA의 Kisunla 재심사 Q&A와 NASA 표준 일부는 페이지 이미지까지 확인했으며 Leqembi·Kisunla 최초 거절 Q&A는 텍스트 확인, 이미지 조회는 실패했다. 임상 원시자료, 비공개 표결 기록 및 실제 두 사람의 독립 감사는 not found.
- 아래 비교용 사례는 공개 기록을 읽은 후 선정한 목적 표집이다. 보류군은 규칙을 적용하는 설명용 분리이며 이미 조사한 사례이므로 엄격한 맹검 사전등록 외부 검증이 아니다.

## 1. (a) 이웃 산업에서 무엇을 판정하는가

### 1.1 의약품 허가: 긍정적인 시험과 승인 결정은 별개다

[확립] 유럽 의약품의 중앙집중 절차에서 CHMP(Committee for Medicinal Products for Human Use)의 과학적 의견과 유럽위원회(EC)의 시판 허가는 단계가 다르다. EMA EPAR 공개 페이지에도 각각의 날짜를 분리하여 기재한다. 재심사 절차 및 적용 범위는 중앙집중 허가 절차 공식 안내에 있다. https://www.ema.europa.eu/en/human-regulatory-overview/marketing-authorisation/pre-authorisation-guidance ; https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi

[제안] 이 구조를 D102의 연구 판정, 실제 제품 통합, 운영 공개에 대응시키면 다음과 같다. 대응은 개념적인 비유이지 규제 절차를 그대로 구현하자는 의미가 아니다.

| 이웃 분야의 관측 대상 | D102에 대응하는 단위 | 동일시하면 안 되는 것 |
|---|---|---|
| 임상시험의 특정 결과(대상 집단, 시점, endpoint, 분석법) | 요구사항별 판정 계약의 특정 시험 결과 | 전체 변경 채택 |
| CHMP의 날짜별 긍정/부정 의견 | 지정 권한자의 채택/거절 사건 | 실제 출시 또는 모든 범위의 승인 |
| EC의 특정 범위 시판 허가 | 제품별 출시 승인 | 사용자 설치, 사용 실적 |
| 허가조건, 위험 완화, 재심사 | 단계적 채택, 유효 조건, 추가 검증 | 기존 채택의 무조건적 승격 |
| 시판 후 변동 및 안전성 검토 | 후속 영향 분석과 재검증 | 과거 의견을 현재 상태로 덮어쓰기 |

출처: https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi ; https://www.ema.europa.eu/en/medicines/human/EPAR/kisunla ; https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody

관찰 사건을 다음처럼 구성한다(이 보고서의 제안).

$$
i=(d,v,s,\phi,k,t_i)
$$

$d$는 제품/요구/결정 ID, $v$는 변경 버전 또는 불변 콘텐츠 식별자, $s$는 승인된 사용 범위(집합), $\phi$는 의사결정 단계(연구, 실험, 통합, 제품 출시 등), $k$는 사건 번호, $t_i$는 결정시각(UTC 또는 원문 날짜 정밀도)이다. EMA 사례에서는 제품 ID, 당시 신청 적응증, 초기 의견/재심사, 날짜를 사용한다. 내부의 버전 식별자는 공개 EPAR에서 알 수 없으면 not found로 기록한다.

이때 두 개의 목표를 분리한다.

$$
Y_i^{H}=\text{당시 권한자가 실제로 내린 결정}
$$

$$
Y_i^{C}(t,s')=\text{현재 }t\text{에 요청된 범위 }s'\text{에서 근거를 재사용할 자격}
$$

$Y^H$는 A(채택)/R(거절)/D(보류)/U(복원 불명), $Y^C$는 valid/stale/failed/unknown 범주이며 단위는 결정 사건 또는 사건-사용 범위 쌍이다. 권한 있는 채택이 있었어도 검증이 불충분하거나 현재 범위가 다르면 $Y^C$는 valid가 아니다. 정확한 정책 없이 임의로 $Y^H$를 판정하지 않는다.

범위의 포함 관계를 점검한다.

$$
G_s(i,s')=\mathbf1\{s'\subseteq s_i\ \land\ \text{모든 승인 조건이 충족됨}\}.
$$

범위 또는 조건이 미확정일 때는 0 대신 U로 반환한다. 예를 들어 ApoE4 두 사본 보유자를 포함한 전체 집단에 대한 거절과 해당 보유자를 제외한 집단에 대한 승인 의견은 같은 범위가 아니다. 좁은 범위 A가 넓은 범위 R을 역사적으로 지우지 않는다. https://www.ema.europa.eu/en/news/leqembi-recommended-treatment-early-alzheimers-disease

### 1.2 당시 알았던 것과 지금 확인할 수 있는 것을 구분한다

[확립] EMA 중앙집중 절차의 공개 안내(2026-07-13 갱신 표시)는 최초 의견에 대한 재심사에서 제기된 논점과 최초 의견 때 위원회에 가용했던 과학 데이터로 요청 범위를 제한한다. 이는 사후 시점의 데이터를 앞선 결정에 섞지 않기 위한 중요한 유추다. 실제 개별 결정의 당시 규정 버전은 별도로 확인해야 한다. https://www.ema.europa.eu/en/human-regulatory-overview/marketing-authorisation/pre-authorisation-guidance

[제안] 근거에는 적어도 다음 세 시간을 둔다.

- $t_e$: 사건 또는 시험 완료 시점
- $a_e$: 해당 결정자에게 근거가 가용했던 시점
- $p_e$: 공개/수집 가능 시점(별도로 실제 시스템 수집시각도 보존)

모든 시각은 동일 시간대의 초 또는 날짜 정밀도다. 결정 당시 정보 집합은 $\mathcal F_i=\{e:t_e\le t_i,\ a_e\le t_i,\ e\text{가 해당 버전·범위에 적합}\}$이다. 나중에 공개된 평가보고서가 과거 결정의 사실을 입증하는 경우에는 역사적 사실의 증빙 자료로 사용하되 당시 결정자의 입력을 추정하는 데이터와 분리한다. 공개일만으로 위원회의 당시 가용일을 확정하지 않는다. 정확한 가용일 not found이면 U로 둔다.

예: Leqembi의 의견 채택일 2024-11-14, EC 허가일 2025-04-15, 공개 평가보고서 최초 공개일 2025-05-05는 서로 다르다. 2025년 자료가 2024년 의견을 입증할 수는 있지만 2025년 허가를 2024년 판단 근거로 넣으면 시간 누출이다. https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi

## 2. (b) 이웃 분야의 방법 — 판정, 재검증, 결측, 비용

### 2.1 의료 연구의 구조화된 근거 질문(RoB 2)

[관행] Higgins, Savović, Page, Elbers, Sterne, Cochrane Handbook v6.5 (2024), chapter 8 (장 자체는 2019년 갱신)은 무작위시험의 개별 결과에 대해 분야별 signalling question을 사용하고, 정보 부족을 별도 응답으로 처리하며, 알고리즘의 제안 판정을 연구자가 사유를 적고 변경할 수 있게 한다. https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08

[제안] 우리 사례에서 필요한 질문은 임상시험의 다섯 영역과 동일하지 않다. 다음은 새로운 개발 증거 평가 양식이다. 각 질문에 yes/no/probably yes/probably no/no information/not applicable을 사용하고 원문 위치, 버전, 당시 정책, 판정자 사유를 연결한다. 'probably'는 자동 승격에 필요한 확증과 분리한다.

| 영역 | 판단을 돕는 구체 질문 | 불충분할 때 |
|---|---|---|
| 대상 동일성 | 요구/변경/시험/산출물이 같은 버전과 범위를 가리키는가? | 버전 재연결 또는 U |
| 시험 품질 | 필수 계약을 실제로 시험했는가? 실패, 제외, 종료 조건, seed 선정이 숨겨졌는가? | 시험 근거 inconclusive |
| 결정 권한 | 정확한 버전과 조건에 대한 권한자 원문이 있는가? | 역사적 채택 U |
| 독립성 | 생산자/검토자의 역할·이해관계·공통 증거·사용 모델이 구별되는가? | 독립성 미입증 |
| 릴리스 범위 | 실제 공개 산출물과 테스트 대상이 같은가? 제한 사항은 무엇인가? | 출시 여부/현재 자격 U |
| 선택적 보고 | 성공 사례만 수집했는가? 미실행/삭제 로그가 분모에서 빠졌는가? | 결측 감사 및 모집단 복원 |
| 현재 유효성 | 변경된 가정, 경계 조건, 의존성, 판정 계약이 이전 시험의 적용 영역을 벗어났는가? | 재검증 필요 |

참고: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08 ; https://www.ema.europa.eu/en/about-us/how-we-work/handling-competing-interests ; https://standards.nasa.gov/node/263

시험의 성공과 해당 결과의 편향 위험을 분리하는 것이 핵심이다. 판정 계약의 단순화 예를 수식으로 쓰면 다음과 같다.

$$
m_{ij}=d_j(\hat\theta_{ij}-\theta_{0j})-\eta_j,
\qquad T_{ij}=\mathbf1\{\mathrm{LCB}_{1-\alpha_j}(m_{ij})\ge0\}.
$$

$j$는 사전 등록된 시험/지표, $\hat\theta_{ij}$는 추정값, $\theta_{0j}$는 기준값, $d_j\in\{-1,+1\}$은 좋아지는 방향, $\eta_j$는 요구 개선량(비열등성에서는 음의 허용 차이도 가능), LCB는 일측 하한, $\alpha_j$는 오차수준(무차원)이다. $m_{ij}$의 단위는 해당 지표와 동일(예: 원/시뮬레이션, 정시율 %p, 초, g)하다. 결정론적 시험은 불필요한 통계추론 대신 정확한 계약을 적용한다. 복수 검정을 할 때 공동 판정 계약을 사전 등록한다. 이것은 실제 프로젝트의 검사 정의 제안이지 모든 규제 시험의 공식 수식이 아니다. 근거: 위험 및 복수 검정의 일반적 방법 https://arxiv.org/abs/2110.01052 ; 적용 영역과 사전 승인 기준 https://standards.nasa.gov/node/263

통과 비율을 계산할 때 분모는 성공한 실행 수가 아니라 사전 지정한 유효 검증 의무 집합이다. 실패/미실행/waiver를 따로 집계한다. 논문의 통계적 유의성은 이 표의 시험 신호일 뿐 채택 자체를 결정하지 않는다.

### 2.2 독립 검토는 사람 수가 아니라 이해관계와 증거 생성 계통을 감사한다

[확립] EMA Policy 0044의 2025-05-01 발효 개정은 이해관계 종류, 경과 시간, 참여 역할에 따라 과학위원회 구성원과 전문가의 참여를 제한한다. 공식 설명에 과거 특정 고용·자문·연구자 활동에 대한 통일된 3년 냉각 기간이 제시된다. 2024년 12월 채택되었으며 과거 판단에 이 규칙을 소급 적용해서는 안 된다. https://www.ema.europa.eu/en/about-us/how-we-work/handling-competing-interests

[제안] 감사자는 reviewer_id 외에 당시 역할, 작성 관여, 이해관계 선언, 판단을 만든 실행/모델/공통 입력 계통, 접근할 수 있었던 근거, 예외 승인자를 보존한다. 두 에이전트가 같은 모델·프롬프트·요약에서 같은 오류를 반복할 수 있는 경우, 이를 독립 확인 두 건으로 세지 않는 방향으로 설계한다. 사람의 독립성 규칙을 모델에 그대로 적용한 법적 표준은 not found.

상관된 복수 판단의 위험을 보기 위한 단순 모델:

$$
\mathrm{Var}(\bar Z)=\frac{\sigma^2}{m}[1+(m-1)\rho],
\qquad m_{\mathrm{eff}}=\frac{m}{1+(m-1)\rho}.
$$

$Z$는 동일 사건에 대한 수치 신호 또는 오류 지시자, $m$은 검토 수(개), $\rho$는 서로 다른 검토쌍의 동일 상관계수, $\sigma^2$는 동일 분산, $m_{\mathrm{eff}}$는 같은 분산의 독립 관측에 상당하는 개수이다. 이 식은 교환가능한 동일 분산·공통 상관을 가정하여 합의 분산을 전개한 수학적 예이며 실제 에이전트 오류 상관의 추정값이 아니다. 예를 들어 $m=4,\rho=0.5$이면 유효 관측수는 1.6개다(가상 계산). 실제 $\rho$와 표준 독립성 점수: not found. 따라서 독립성 정책을 상관 점수로 대체하지 말고 서로 다른 소스의 실제 확인을 우선한다.

Cochrane의 Minozzi 외(2022) 연구에서 독립 판정과 지침 조정을 따로 사용한 사례, EMA의 이해관계 정책이 이러한 설계의 근거다. https://doi.org/10.1016/j.jclinepi.2021.09.021 ; https://www.ema.europa.eu/en/about-us/how-we-work/handling-competing-interests

### 2.3 변경의 크기가 아니라 기존 인증 가정의 유지 여부를 본다

[확립] 미국 항공의 changed product rule(14 CFR 21.101(a),(b))은 변경 및 영향을 받는 영역에 대한 요구 충족을 다루며, 기존 인증 가정이 유효하지 않으면 변경을 중대하다고 간주하는 조건을 둔다. 영향이 없는 영역에 대한 이전 규정 사용은 규정상 조건과 FAA 판단에 따른다. 이는 소프트웨어에서 파일 몇 개를 변경했느냐가 아니라 인증 가정의 깨짐을 보는 선례다. https://www.law.cornell.edu/cfr/text/14/21.101

[확립] OSHA의 고위험 화학공정 29 CFR 1910.119(l),(i)는 적용 대상 공정의 변경 관리 및 가동 전 검토에서 기술적 변경 근거, 안전 영향, 절차, 변경 기간, 승인과 필요한 교육·문서 갱신을 다룬다. 동일품 교체의 예외가 있지만 임의 변경을 동일품이라고 부르면 안 된다. https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119

[확립] NASA-STD-7009B(2024-03-05), Standard for Models and Simulations, M&S 13/14/16/18/26/43은 모델의 한계, 허용 사용 범위, V&V 영역, 수락 기준을 기록하고 범위 밖 사용을 다루는 요구를 제시한다. 이 표준은 기관 페이지에서 NASA mandatory standard로 분류되지 않으며 적용 프로그램의 채택 범위를 확인해야 한다. https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf

[제안] 단순 그래프 영향 폐쇄에서 한 단계 더 나아가 각 근거의 검증 영역(domain of validity)을 명시한다.

$$
\mathcal D_e=\{(x,c,v): g_{e1}(x,c,v)\le0,\ldots,g_{eJ_e}(x,c,v)\le0\},
$$

$$
Reuse(e;x',c',v')=\mathbf1\{(x',c',v')\in\mathcal D_e\ \land\ A_e'\equiv A_e\ \land\ G_{\mathrm{dep}}=1\}.
$$

$x$는 입력 변수 벡터(각 물리 단위를 따로 기록), $c$는 경계/설정/환경, $v$는 모델·도구·요구 버전, $g_{ej}$는 검증 범위 조건, $A_e$는 증거의 전제조건 집합, $A'_e$는 변경 뒤 전제, $G_{\mathrm{dep}}$는 의존관계의 유지 또는 무영향이 증명됐는지에 대한 게이트이다. 집합의 경계를 알 수 없으면 U이며 자동 재사용 불가. 변경 영향이 없다는 주장도 증명 대상이다. 이 수식은 NASA의 영역·전제 개념과 항공의 changed-product 원리를 옮긴 설계이지 해당 규정의 원 수식이 아니다.

예시(가상): 직선 배관의 일정 총유량 압손 검증은 동일 형상·유체·유량 범위에서만 재사용한다. 새 3D 형상과 다중 엘보 상호작용의 도입은 시험 성공률이 높더라도 그 근거의 영역 밖일 수 있다. 물류의 비용 장부 정의가 바뀌는 경우에는 변경 파일 수와 무관하게 비용 기반 결론의 재평가가 필요할 수 있다. 실제 우리 모델의 해당 경계와 오류율은 not found.

### 2.4 2023–2026: 의료 AI의 사전 변경관리계획(PCCP)

[확립] FDA의 AI-enabled device software functions PCCP 최종 지침은 2024년 12월 발표 이후 2025년 8월판에서 예정 변경, 개발·검증·구현 방법, 영향 평가를 다룬다. 승인된 PCCP의 범위 내 변경은 각각의 추가 마케팅 제출 없이도 시행할 수 있는 체계를 목표로 한다. 구체 규제 적용은 제품과 제출 유형에 따라 다르며 지침 자체는 일반 소프트웨어에 대한 법률이 아니다. https://content.govdelivery.com/accounts/USFDA/bulletins/3c4fe04?reqfrom=share ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence

FDA가 공개한 PCCP 원칙은 변경의 경계, 위험 기반 검증, 성능 기준을 충족하지 못하는 변경의 중지 또는 되돌림, 데이터 특성화와 전후 영향을 강조한다. https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/predetermined-change-control-plans-machine-learning-enabled-medical-devices-guiding-principles ; https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/predetermined-change-control-plans

[제안] 기존 adopted 근거마다 변경계약을 미리 등록한다.

| 계획 항목 | 예시(설계안) |
|---|---|
| 허용 변경 | 표시 문구 또는 비기능적 구성 변경 등, 적용 범위별 명시 |
| 금지/확대 검토 | 모델 방정식, 비용 판정 계약, 목표, seed 선정, 데이터 버전의 의미 변화 |
| 필수 시험 | 변경 종류 및 위험별 검사와 수락 기준, 대상 범위 |
| 누적 변경 영향 | 직전 채택 버전뿐 아니라 기준 승인 이후 모든 관련 변경의 누적 차이 |
| 예외/복귀 | fail/unknown 발생 시 배포 보류, 되돌림 또는 새 명시 결정 |
| 재검증 제외 | 무엇을 왜 제외했는지, 무영향 근거, 승인자 |
| 감사 흔적 | 기준 버전·변경버전·정책버전·실행·독립 검토·실제 공개 식별자 |

한 번의 작은 변경이 허용되더라도 여러 변경의 조합이 동일한 영역에 있다는 보장은 없다. 정책 $\mathcal M$은 변경 집합의 조합과 적용 순서를 포함하고, $\Delta_{0:t}$는 마지막 정식 검증 기준 이후 누적 변경이다. 다음 자동 재사용 조건을 제안한다.

$$
G_{\mathrm{change}}=\mathbf1\{\Delta_{0:t}\in\mathcal M,\ G_{\mathrm{change\ tests}}=1,\ G_{\mathrm{cumulative\ impact}}=1\}.
$$

어떤 필수 조건이 관측 불명일 때 U. 이 게이트가 1이어도 이는 이전 근거의 현재 사용 자격에 대한 조건이지 누락된 역사적 승인 사건을 만들어내지 않는다. 실제 변경별 안전한 허용 범위와 재시험 비용 절감량: not found. FDA PCCP에서 소프트웨어 전반의 무제한 재검증 생략을 정당화할 수 없다.

### 2.5 재무감사: 증거의 생산·수령·변환 과정도 시험하라

[확립] PCAOB는 AS 1105(감사 증거)와 AS 2301의 전자 정보 기술 보조 분석 관련 개정을 2024-06-12 채택했고, SEC가 2024-08-20 승인했다. 2025-12-15 이후 시작하는 회계연도 감사에 적용된다. 2025-09-18의 정책 설명은 AS 1105.10A에서 외부 전자정보의 출처, 기업의 수령·유지·처리 절차를 이해하고 정보 자체 또는 관련 통제를 시험해야 한다고 설명한다. https://pcaobus.org/oversight/standards/standard-setting-research-rulemaking-related-activities/amendments-related-to-certain-aspects-of-designing-and-performing-audit-procedures-that-involve-technology-assisted-data-analysis ; https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-posts-board-policy-statement-on-evaluating-the-reliability-of-external-electronic-information-provided-by-the-company

[제안] 지식 그래프의 링크가 존재하는가를 넘어서 그 링크 생성 통제도 시험한다. 예컨대 원 CI 기록에서 에이전트가 요약한 시험 상태로, 요약에서 adopted 주장으로, 그 주장으로부터 화면 상태로 이어지는 변환 단계 각각을 점검한다. 변환 계통이 동일하면 소스가 여러 개처럼 보여도 독립 증거가 아니다.

- 원본과 파생 결과의 일치율 $C_{\rm src}=m_{\rm verified}/m_{\rm sampled}$: 무작위로 선택한 파생 주장 중 원본에 의해 확인된 건수/검사 건수.
- 누락 전환률 $E_{\rm miss}=m_{\rm silent}/m_{\rm missing}$: 실제 결측으로 확인된 시험/리뷰/배포 근거 중 시스템이 U로 나타내지 않고 참으로 승격한 건수/실제 결측 건수.
- 변환 통제 실패율 $E_{\rm proc}=n_{\rm invalid}/n_{\rm audited}$: 시험한 수집·파싱·요약·링크 통제 실행 중 사전 계약을 위반한 실행수/검사 실행수.

분모가 0이면 NA, 단위는 건과 비율(0–1). 서로 다른 관찰 단위는 합치지 않는다. 이 지표의 정의는 연구자 제안이고 산업 보고 수치가 아니다. 원본을 직접 검사하지 않고 다른 LLM 요약으로 검증한 것은 별도 수준으로 둔다. 근거 https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-posts-board-policy-statement-on-evaluating-the-reliability-of-external-electronic-information-provided-by-the-company

### 2.6 표본 감사: 허용 오차와 샘플링 위험

[확립] PCAOB AS 2315는 감사 표본 설계에 허용 일탈률, 기대 일탈률, 위험을 고려하도록 설명한다. .41의 예에서 허용률 5%, 60개 표본에서 일탈 0인 경우와 2개 이상인 경우가 감사 판단에 다르게 작용한다. 5%와 60은 설명 예시이지 다른 산업에 강제할 규칙이 아니다. 조사일 현재 2026-12-15 발효 예정 개정판과 현행판을 구분한다. https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 ; https://pcaobus.org/oversight/standards/auditing-standards/details/as-2315--audit-sampling-%28effective-on-12-15-2026%29

[확립: 가정하의 수학] 후보 판정 규칙이 내놓은 A를 대표하는 독립 동일분포 표본에서 오류가 $x=0$건이면, 오류확률 $p$에서 관측될 확률은 $(1-p)^n$이다. 단측 정확 이항 상한은

$$
U_{1-\delta}=1-\delta^{1/n},
\qquad n_{\min}=\left\lceil\frac{\log\delta}{\log(1-\tau)}\right\rceil.
$$

$n$은 독립적으로 gold를 확인한 A 예측 건수, $\delta$는 상한 오차확률, $\tau$는 목표 허용 거짓 채택률, $p$와 $U$는 무차원 확률이다. 0건 오류라는 특별한 경우의 수학적 유도이며 일반 $x>0$에서는 정확 이항 상한을 사용한다. 복수 위험기준은 후술 LTT 방식으로 별도 보정한다. AS 2315의 예시와 위험통제 검정의 근거 https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 ; https://arxiv.org/abs/2110.01052

| 목표 상한 $\tau$ | 단측 신뢰도 | 관측 오류 | 필요한 최소 독립 A 감사 건수(계산) |
|---:|---:|---:|---:|
| 5% | 95% | 0 | 59 |
| 1% | 95% | 0 | 299 |
| 5%, 규칙 10개 동시 검정 Bonferroni 예 | 가족 전체 95% | 각 규칙 0 | 규칙별 104 |

59는 5% 기준을 추천하는 경험값이 아니다. 이항 독립성 가정 아래 산출한 계획용 수치다. 같은 요구의 여러 수정본·동일 원문 요약이 서로 종속이면 위 수를 그대로 독립 표본수라고 부를 수 없다. 프로젝트/시기/요구군 단위 표집 및 군집 불확실성 평가가 필요하다. 유한 모집단에서 비복원 단순무작위 표집을 했다면 오류 $K$개 중 하나도 뽑히지 않을 확률을 $\binom{N-K}{n}/\binom{N}{n}$로 직접 사용한다. $N$은 전체 A 주장 개수다.

### 2.7 통계·경제학: 선택된 기록의 관측 편향

[확립] Lakkaraju, Kleinberg, Leskovec, Ludwig, Mullainathan(2017), ACM KDD, The Selective Labels Problem은 인간 결정 때문에 후속 결과의 관측 여부가 달라지는 문제를 정식화했다. 예컨대 어떤 조치를 한 대상에서만 그 조치 이후 결과가 관측된다. https://doi.org/10.1145/3097983.3098066 ; https://www.cs.cornell.edu/home/kleinber/kdd17-selective.pdf

우리 사례에서 거절된 변경은 릴리스 후의 성능을 관측할 수 없다. 또한 실패가 더 자주 지워지거나 adopted 상태의 근거만 더 성실하게 기록했다면, 쉽게 찾은 자료만 평가하는 것은 편향될 수 있다. 이는 선택적 라벨 문제에 대응하는 가정이지 우리 저장소에 그러한 삭제가 실제 있었다는 주장은 아니다.

$M_i=1$이면 gold가 복원 가능한 사례, $Z_i=1$이면 실제 거짓 채택 사건(예측 A인 사건 중), $X_i$는 시기·프로젝트·에이전트·위험도·로그 보존 상태 등의 관측 특징이다. 완전 사례 평균은 $\mathbb E[Z\mid M=1]$이며 우리가 원하는 것은 $\mathbb E[Z]$이다.

관측 가능한 특징으로 조건부 결측이 설명되고 $0<\pi(X_i)=P(M_i=1\mid X_i)$이며 $Z\perp M\mid X$라고 가정하면 가중 평균을 고려할 수 있다.

$$
\hat p_{\rm IPW}=
\frac{\sum_{i=1}^{N}M_i Z_i/\hat\pi(X_i)}
{\sum_{i=1}^{N}M_i/\hat\pi(X_i)}.
$$

$N$은 고정된 A 예측 모집단 크기, $\pi$는 복원 확률, $M,Z$는 지시자. 결과는 비율. 이 정규화 추정량은 알려진 확률을 사용한 Horvitz–Thompson 총량 추정과 구분하며 유한표본 정확 불편을 주장하지 않는다. 근거: Horvitz, Thompson(1952), JASA, https://doi.org/10.1080/01621459.1952.10483446 ; 선택적 라벨의 근본 문제 https://doi.org/10.1145/3097983.3098066

중요한 제한: 실제 거짓 채택일수록 기록이 사라지는 MNAR 또는 복원 확률이 0인 영역에서는 IPW만으로 식별하지 못한다. 실제 $\pi$ 추정값, MAR 가정 성립, 결측 오류 상관은 not found. 그 경우 확인된 오류 $f$, gold 불명 A $u$, 전체 A $N_A$로 최소·최대 범위 $[f/N_A,(f+u)/N_A]$를 남겨야 한다(논리적 경계). 예를 들어 A 100건, 확인 오류 2건, 불명 20건이라면 2–22%로만 식별된다. 이는 가상 예이지 실측이 아니다. 역사적 명시 결정의 복원과 시행하지 않았던 변경의 반사실 성능 추정도 서로 다른 과제다.

### 2.8 2021–2025 ML 평가 진전: active testing, PPI, 위험 제어

#### (1) 능동 평가와 감사 예산

Kossen, Farquhar, Gal, Rainforth(2021), ICML, PMLR 139:5753–5763, Active Testing: Sample-Efficient Model Evaluation. [확립] 테스트 데이터의 라벨 비용이 큰 상황에서 평가에 유용한 관측을 선택하고 선택 편향을 보정하는 방법을 제안하고 이미지 분류 등의 사례로 실증했다. https://proceedings.mlr.press/v139/kossen21a.html

[제안] D102에서는 기존 A 라벨을 전수 열람하지 못한다면 두 대상을 분리한다. 첫째, 높은 위험·불확실성·의존 중앙성을 가진 사건을 우선 감사해 결함을 빨리 찾는다. 둘째, 오류율 추정을 위해 확률적 모집단 표본을 따로 뽑는다. 예를 들어 이미 A로 표시된 $N_A$개의 고정 목록 중 $S$를 무복원 확률표집하여 독립 adjudication으로 확인한다.

$$
\hat p_{\rm HT}=\frac1{N_A}\sum_{i\in S}\frac{Z_i}{\pi_i}
$$

$\pi_i>0$는 알려진 설계 포함확률(한 번의 선택 점수 아님), $Z_i$는 거짓 채택 지시자, $N_A$는 A 목록 건수. 고정된 유한 모집단에서 정확한 포함확률과 관측 가능한 gold를 가정하면 기댓값은 실제 FAR이다. https://doi.org/10.1080/01621459.1952.10483446 . 능동 선별이 모든 사례에 양의 포함확률을 주지 않거나 선택된 gold가 실제로 복원 불가하면 보정에 실패한다. Kossen 외 연구의 실험 표본은 D102와 달라 동일 효율 개선률: not found.

#### (2) 예측 기반 추론은 자동 라벨링이 아니라 모집단 추정 보정이다

Angelopoulos, Bates, Fannjiang, Jordan, Zrnic(2023), Science 382:669–674, Prediction-Powered Inference. [확립] 모델의 예측과 제한된 gold를 결합하여 평균·분위수 등의 통계 추론을 보정하는 방법이다. 원 논문의 평균 예를 D102의 오류 지시자에 맞추면 다음과 같다. https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/abs/2301.09633

$$
\hat p_{\rm PP}=
\frac{1}{N}\sum_{i=1}^{N} f(\tilde X_i)
+\frac1n\sum_{j=1}^{n}(Z_j-f(X_j)).
$$

$N$은 gold 미확인인 A 사례 표본 수, $n$은 gold 확인 A 사례 표본 수, $f$는 고정된 오류 예측기(0–1), $Z_j$는 감사로 확인한 0/1 오류 지시자. 결과는 FAR 추정치. 단순 원 논문 예에서는 두 데이터가 공통 분포의 독립 동일분포 표본이고 모델은 평가 표본과 독립이다. 독립 표본의 분산 예는 $s_f^2/N+s_{Z-f}^2/n$이며 각 $s^2$는 해당 항의 표본 분산이다. 실제 적용 시 원 논문의 신뢰구간 절차 및 군집/표본 설계에 맞는 변형을 사용한다.

PPI는 통계 추정의 도구다. 예측기가 좋아서 정밀도가 향상되는 경우에도 개별 $Y^H$가 권한자에 의해 채택됐다는 증명이 되지 않는다. 특정 임계값이나 보정량을 우리 자료에 쓸 실측 데이터: not found.

#### (3) 자동 판정 규칙의 허용 위험을 먼저 검정한다

Bates, Angelopoulos, Lei, Malik, Jordan(2021), JACM 68(6), Distribution-free, Risk-controlling Prediction Sets는 holdout으로 예측 집합을 보정해 기대 손실을 제어하는 틀을 제안했다. https://www.gsb.stanford.edu/faculty-research/publications/distribution-free-risk-controlling-prediction-sets

Angelopoulos, Bates, Fisch, Lei, Schuster(2024), ICLR, Conformal Risk Control은 단조 손실의 기대값 제어로 확장했다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html

Angelopoulos, Bates, Candès, Jordan, Lei(2021 사전공개; 2025 정식 출판), Annals of Applied Statistics 19(2):1641–1662, Learn then Test(LTT)는 위험 통제를 다중 가설 검정으로 재구성한다. https://doi.org/10.1214/24-AOAS1998 ; https://arxiv.org/abs/2110.01052

[제안] 단일 결정에 대한 보편적 confidence score는 사용하지 않는다. 후보 정책 $\lambda$는 어떤 증거에서 A/R/U를 출력할지 정하는 고정 규칙으로 정의한다. 독립 calibration 표본에서 채택 조건부 위험을 검정한다.

$$
r(\lambda)=P(Y\ne A\mid \hat Y_\lambda=A),
\qquad H_\lambda:r(\lambda)\ge \tau.
$$

gold는 명확한 A/비A로 판정된 대상이고, unknown은 아래 5절처럼 보수적 경계와 별도 coverage로 보고한다. $\tau$는 사전 승인된 허용 위험. 표본의 A 출력 수 $n_\lambda$, 확인된 오류 수 $x_\lambda$, 후보가 고정되어 있고 조건부 표본이 독립 동일분포라면 단측 검정 p-value는

$$
p_\lambda=\sum_{j=0}^{x_\lambda}\binom{n_\lambda}{j}
\tau^j(1-\tau)^{n_\lambda-j}.
$$

$n_\lambda=0$이면 승인 가능한 정책으로 간주하지 않는다. 사전에 $K$개 후보를 만들었으면 Bonferroni 예에서 $p_\lambda\le\delta/K$인 후보만 위험계약을 만족한다고 통과시킨다. 함께 Recall과 Coverage 기준을 둔다. $\delta$는 하나라도 위험한 후보를 통과시킬 가족 오류 확률 상한. 여러 제약 검정도 함께 고려해야 한다. 이것은 LTT를 참고한 단순 이항 구현 제안이며 원 논문의 모든 정리를 적용한 것이 아니다.

중요: CRC의 단조 손실 가정은 조건부 FAR에 자동으로 성립하지 않는다. 임계값을 높이면 A 수와 오류 수가 함께 감소하더라도 비율은 증가할 수 있다. 또한 기대 위험 제어와 신뢰수준을 갖는 고확률 위험 제어는 동일하지 않다. 2024–2025 논문의 성능을 D102에 복사하거나 exchangeability 없는 시간 이동·모델 교체에 보증을 붙이는 것은 미검증이다. 외부 gold를 통한 이동 감시, 새 정책 보정 없이는 유효성을 주장하지 않는다.

### 2.9 운영연구 관점: 어떤 근거부터 새로 검사할 것인가

[제안] 무조건 전부 재검증하거나 위험점수 상위 고정 개수만 검증하는 대신, 변경된 의무와 검증 비용을 선택 문제로 모델링한다. 이 수식은 항공의 영향영역, PCCP의 사전 수락 기준, 감사의 위험별 표집을 합성한 설계안이다. https://www.law.cornell.edu/cfr/text/14/21.101 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315

$$
\min_{z\in\{0,1\}^{J}} \sum_{j=1}^{J}c_jz_j
$$

$$
\text{s.t.}\quad \sum_j a_{ij}z_j\ge1 \quad(i\in H),
\quad \sum_{i\notin H} w_iq_i u_i\le B_R,
\quad u_i\ge1-\sum_j a_{ij}z_j,\quad u_i\in\{0,1\}.
$$

$i$는 기존 근거의 재검증 의무, $j$는 실행 가능한 확인 작업, $z_j$는 선택 여부, $c_j$는 시간(초 또는 인시) 또는 비용(원)으로 통일한다. $a_{ij}=1$은 작업이 의무를 충분하게 확인한다는 사전 검증된 관계, $H$는 필수 위험 의무 집합, $u_i$는 미확인 여부, $w_i$는 실패의 비용(원), $q_i$는 실패확률(무차원), $B_R$은 허용 잔여 기대비용(원)이다. $q_i$가 근거 없이 임의 추정된 경우 해당 의무를 필수 영역으로 승격하거나 범위 보수화한다. 합계 위험은 개별 기대 손실의 합이라는 가정이며 동시에 발생하는 비가산 손실을 무시할 수 없다. 복수 작업이 함께 필요하면 단일 작업의 $a_{ij}$로 충분하다고 표시하지 말고 의무를 세분화 또는 AND 제약을 둔다.

실제 $a_{ij},w_i,q_i,B_R$ 및 목적별 최적 비용: not found. 검사 목록의 최적화가 실제 오류를 찾아냈다는 뜻은 아니므로 선택된 작업의 결과는 다시 판정 게이트에 넣는다.

가상 예: 의무 1·2를 확인하는 공동 작업 80초, 의무 3을 확인하는 작업 30초, 모두를 다시 확인하는 작업 150초라면 완전하고 동등한 커버리지가 증명된 경우 110초 선택이 가능하다. 40초 절약이라는 계산은 실제 비용 절약 측정치가 아니다. 실패 사례 및 무영향 영역을 확률적으로 감사하고 전체 재검증 대조군에서 놓친 의무를 계측해야 한다.

## 3. (c) 2021–2026 수치 및 이전 조건

### 3.1 수치와 분모

| 원 출처(저자/연도/venue) | 보고 수치·관측 단위 | D102에 이전 가능한 것 / 불가능한 것 |
|---|---|---|
| Silvia Minozzi, Kerry Dwan, Francesca Borrelli, Graziella Filippini (2022; online 2021), Journal of Clinical Epidemiology 141:99–105. https://doi.org/10.1016/j.jclinepi.2021.09.021 ; https://pubmed.ncbi.nlm.nih.gov/34537386/ | 4명이 독립 평가; 16 RCT에서 7개 outcome에 관한 80개 결과. 초기 보정에서 전체 Fleiss κ=-0.15, 질환·중재별 지침 도입 후 처음 5개 연구 κ=0.11, 나머지 11개 κ=0.42. 평균 검사시간 168.5→41분/연구; 보정과 지침 작성 약 40시간. | 질문·현장별 지침·보정·재측정의 구조. 소규모 특정 질환 연구이고 전후 표본과 숙련 효과가 달라 이 차이를 순수 인과 효과로 단정 못함. 우리 κ 개선량, 감사시간 직접 이전 불가. |
| PCAOB AS 2315 .41. https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 | 허용 일탈률 5%/모집단, 60건 표본, 0건 또는 2건 이상 일탈의 판단 예. | 분모 및 샘플링 위험 분리. 규정 예시이지 실측 D102 오류율이나 필수 문턱이 아님. |
| van Dyck 외(2023), NEJM 388:9–21, CLARITY AD. https://doi.org/10.1056/NEJMoa2212948 ; https://pubmed.ncbi.nlm.nih.gov/36449413/ | 무작위 등록 1,795명(898/897). 18개월 CDR-SB(0–18점) 평균 변화 1.21 대 1.66; 차이 -0.45점, 95% CI [-0.67,-0.23], p<0.001. 주 평가 표에 평가된 환자 수 859/875. | 유의한 효과와 규제 의견의 분리. 임상 척도·분모·효과 크기를 소프트웨어 비용/오류율로 변환 금지. |
| EMA Leqembi 재심사(2024). https://www.ema.europa.eu/en/news/leqembi-recommended-treatment-early-alzheimers-disease | 1,795명 중 1,521명(ApoE4 0/1 copy) 제한 분석. 18개월 CDR-SB 1.22 대 1.75점. | 승인 범위와 위험 완화가 결과의 일부. 전체 집단에 승인 전파 금지. |
| Miller 외(2022), NEJM 387:1099–1110, VALOR. https://doi.org/10.1056/NEJMoa2204705 ; https://pubmed.ncbi.nlm.nih.gov/36129998/ | 빠른 진행 60명(치료39/대조21)의 28주 ALSFRS-R 0–48점 변화 차이 +1.2점, 95% CI [-3.2,5.5], p=0.97; 일차 임상 지표의 유의 개선 없음. | 긍정 의견이 특정 시험 PASS를 뜻하지 않는 반대 방향 반례. 예외 승인과 조건을 명시. |
| Sims 외(2023), JAMA 330(6):512–527, TRAILBLAZER-ALZ 2. https://doi.org/10.1001/jama.2023.13239 ; https://jamanetwork.com/journals/jama/fullarticle/2807533 | 1,736명(860/876) 무작위화. 76주 iADRS(0–144점) 전체 집단 차이 +2.92점 [1.51,4.33], p<0.001. 저/중 tau 집단 차이 +3.25점 [1.88,4.62]. 24개 gated outcome 중 23개 유의. | 효과 및 부작용과 판정 범위를 모두 기록. 23/24를 독립 개발 시험 통과률이나 승인율로 취급하지 않는다. |
| EMA Kisunla 초기/재심사 Q&A(2025), EMA/239081/2025. https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-approval-marketing-authorisation-kisunla-donanemab-outcome-re-examination_en.pdf | 초기 ARIA 발생 36.8%(치료 환자) 대 14.9%(위약 환자); 재심사 문서의 유전자 0/1 copy군 33.0% 대 2 copy군 55.9%, 심각한 ARIA 1.4% 대 2.8%. 각 유전자 집단이 분모; Q&A에 정확한 분모 인원은 not found. | 단일 평균 성능 뒤의 하위집단 위험 및 승인 범위. ARIA 전체와 ARIA-E만의 수치를 혼합하지 않음. 실제 변경 위험 계수로 이전 불가. |
| EMA 공식 EPAR (2024–2026). https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody ; https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi ; https://www.ema.europa.eu/en/medicines/human/EPAR/kisunla | 최종 긍정 의견부터 EC 허가까지 각각 97, 152, 62일(날짜 차이 계산), 목적 표집 세 제품의 범위 62–152일. | 판정일과 공개/허가일이 다른 실사례. 개발 릴리스 lead time의 추정치 아님. |
| EMA Policy 0044 개정 2025. https://www.ema.europa.eu/en/about-us/how-we-work/handling-competing-interests | 일부 과거 고용/자문 등 3년 냉각 규칙. 정책 단위는 역할·관계 및 경과 기간. | 독립성을 시점과 역할의 함수로 기록. 우리 리뷰어에게 동일 3년 기준 적용 근거 not found. |

Minozzi 외 연구의 평균 평가시간 변화는 원문 수치에서 계산하면 약 75.7% 감소다. 다만 초기 40시간의 준비, 다른 연구의 복잡도와 학습효과를 고려하지 않은 단순 차이이므로 감사 자동화의 ROI를 이 값으로 정하면 안 된다. 우리의 비교에서는 지침 준비비도 포함한다.

$$
C_{\rm total}=C_{\rm rubric}+n\,c_{\rm independent}+C_{\rm adjudication}+C_{\rm maintenance}.
$$

모든 항을 인시 또는 원으로 통일한다. $n$은 감사 건수, $c_{\rm independent}$는 건당 독립 검토 비용(예: 두 명 합계), 나머지는 규칙 작성, 불일치 조정, 정책 갱신 비용. 이 식은 비용 측정 제안이다. 실측 $C$ 값: not found.

### 3.2 연도별 의미 있는 진전과 적용 판정

| 시기 | 근거 | 무엇이 바뀌었는가 / 이전 수준 |
|---|---|---|
| 2021 | Kossen 외 ICML active testing; Bates 외 JACM 위험 제어 예측 집합. https://proceedings.mlr.press/v139/kossen21a.html ; https://www.gsb.stanford.edu/faculty-research/publications/distribution-free-risk-controlling-prediction-sets | 평가 라벨 비용 및 위험 제약을 설계에 포함. 직접 모델 도입보다는 무작위 감사·보정 실험부터. |
| 2022 | Minozzi 외 J Clin Epidemiol; Miller 외 NEJM. https://doi.org/10.1016/j.jclinepi.2021.09.021 ; https://doi.org/10.1056/NEJMoa2204705 | 구조화된 판정 지침에도 인간 일치도가 낮을 수 있음; 1차 시험 실패에도 별도 결정 가능. |
| 2023 | Angelopoulos 외 Science PPI. https://doi.org/10.1126/science.adi6000 | 대량 저비용 예측과 소량 gold의 조합; 개별 사실 승격이 아닌 통계 추정에 이전. |
| 2024 | NASA-STD-7009B, FDA PCCP 최초 최종지침, ICLR CRC, PCAOB 전자 증거 개정. https://standards.nasa.gov/node/263 ; https://content.govdelivery.com/accounts/USFDA/bulletins/3c4fe04?reqfrom=share ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://pcaobus.org/oversight/standards/standard-setting-research-rulemaking-related-activities/amendments-related-to-certain-aspects-of-designing-and-performing-audit-procedures-that-involve-technology-assisted-data-analysis | 검증 영역, 사전 변경 계획, 위험 보정 및 원본 수집 통제를 함께 감사. |
| 2025 | FDA 8월 PCCP 최종지침, EMA 독립성 개정, LTT 정식 출판, PCAOB .10A 정책. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; https://www.ema.europa.eu/en/about-us/how-we-work/handling-competing-interests ; https://doi.org/10.1214/24-AOAS1998 ; https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-posts-board-policy-statement-on-evaluating-the-reliability-of-external-electronic-information-provided-by-the-company | 자동 판정의 복수 후보 위험 통제, 증거 출처 처리 검증, 역할 기반 이해관계 평가. |
| 2026 | EMA 중앙집중 절차 안내 7월 갱신, Leqembi EPAR 8월 갱신 및 2026년 변동 기록, PCAOB의 12월 발효 예정 개정. https://www.ema.europa.eu/en/human-regulatory-overview/marketing-authorisation/pre-authorisation-guidance ; https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi ; https://pcaobus.org/oversight/standards/auditing-standards/details/as-2315--audit-sampling-%28effective-on-12-15-2026%29 | 현재 문서가 변경되므로 사건별 정책·원본 시점을 고정. 발효 예정 표준은 현재 적용 중이라고 표기하지 않음. |

이웃 산업의 정량 근거가 우리 역사적 채택 라벨 FAR, 최적 검토자 수, 복원 가능한 원장 비율, 선택 재검증의 누락률, 보편적 합격 가중치로 바로 이전된다는 근거: not found.

## 4. (d) 공개 검증 자료: 권한자가 판정한 사건과 근거

### 4.1 자료원 및 접근성

| 자료 | 획득 가능한 데이터 | 접근 조건과 한계 |
|---|---|---|
| EMA CHMP 회의 결과, 최초 거절 Q&A, 재심사 Q&A, EPAR 및 평가보고서 | 제품·의견·결정일, 승인 범위, 임상근거 요약, 조건, 후속 EC 허가일, 자료 문서 번호 | 공개 HTML/PDF; EMA 저작권 공지에 출처 인정 조건의 복제·배포 허용이 있으나 제3자 권리 자료는 예외. https://www.ema.europa.eu/en/about-us/about-website/legal-notice ; 개별 참여자의 독립 판단, 비공개 보고서·내부 데이터, 정확한 입력 버전 digest not found. |
| 공개 임상시험 연구 논문 | 원 결과, endpoint, 분석 시점, 표본, 신뢰구간·p값 | JAMA 공개 열람, NEJM/PubMed 초록 또는 공개 원문 범위; 논문별 재사용 권리 확인, 원문 전체 복제 금지. https://jamanetwork.com/journals/jama/fullarticle/2807533 ; https://doi.org/10.1056/NEJMoa2212948 ; https://pubmed.ncbi.nlm.nih.gov/36129998/ ; 개별 원시 환자 데이터 접근은 이번 조사 not found. |
| Cochrane RoB2 및 Minozzi 외 | 세부 판정 질문·도구, 실제 4명 독립 평가 연구의 집계 κ와 시간 | 공개 안내 https://methods.cochrane.org/bias/resources/rob-2-revised-cochrane-risk-bias-tool-randomized-trials ; 논문 공개 초록 https://pubmed.ncbi.nlm.nih.gov/34537386/ ; 이번 열람에서 각 평가자의 80개 결과 라벨·개별 판정일·첨부 원시 증거를 모두 포함하는 공개 파일 not found. |
| NASA 표준, FDA 지침 및 PCAOB 표본 표준 | 판정 계약과 재검증 영역, 변경 계획, 표본 설계 | 공개 문서 https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 ; 공개된 규칙이지 각 사례를 판정한 독립 gold 행 데이터는 아님. |
| ML 위험 제어·표본 평가 논문 | 알고리즘 및 공개 연구의 실험 설정 | https://proceedings.mlr.press/v139/kossen21a.html ; https://arxiv.org/abs/2301.09633 ; https://arxiv.org/abs/2110.01052 ; 코드 및 데이터 라이선스는 자료별 확인; 역사적 채택 결정 gold가 아님. |

EMA 공식 의견의 adjudication은 권한 있는 실제 결정이다. 다만 아래의 gold는 위원회의 의견 결과에 관한 것이며 의약품의 의학적 정답, 개별 심사위원 판단 또는 소프트웨어 제품 감사의 gold가 아니다. 모든 필요조건(시험 원본·산출물 해시·당시 권한과 독립성·개별 리뷰 라벨·결정 날짜)을 하나로 묶은 개발 채택 감사 공개 데이터셋은 이번 이웃 분야 조사에서 not found.

### 4.2 실제 공개 의견 사건 5건(3제품, 시간 순)

선택 규칙: 시험 결과와 결정의 불일치를 드러내는 사례, 초기 의견과 제한 범위 재심사 의견의 시간적 차이를 포함하는 사례를 목적 표집했다. 관찰 단위는 환자/제품 수가 아니라 CHMP의 신청 범위별 의견 사건이다. gold A는 긍정 의견, R은 부정 의견으로 한정한다. EC 시판 허가는 별도 축. 최초 세 사건을 설명·규칙 개발군, 이후 Kisunla 두 사건을 하나의 제품군으로 보류하여 적용한다. 조사자가 이미 공개 사실을 읽었으므로 이 holdout은 교육용 역사 재현이지 예측성능의 맹검 검증이 아니다.

| 사건 ID / 제품과 신청 범위 | CHMP 의견일 / gold | 결정 기록 및 지원 근거 | 이후 공개 상태 |
|---|---|---|---|
| Q1, EMEA/H/C/005493 Qalsody, SOD1 변이 성인 ALS | 2024-02-22 A | 공식 긍정 의견 목록 https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-19-22-february-2024 ; VALOR 일차 임상 지표 미달 https://doi.org/10.1056/NEJMoa2204705 ; EPAR의 예외적 상황 허가 및 조건 https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody | EC 2024-05-29; 예외 상황 허가(일반 승인과 조건 구별) |
| L1, EMEA/H/C/005966 Leqembi, 최초 넓은 대상 | 2024-07-25 R | EMA/337466/2024(공개 7/26) https://ema.europa.eu/en/documents/smop-initial/questions-answers-refusal-marketing-authorisation-leqembi-lecanemab_en.pdf ; 회의 결과 https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-22-25-july-2024 ; CLARITY AD https://doi.org/10.1056/NEJMoa2212948 | 당시 긍정 의견 아님. 이후 제한 범위 허가와 합치지 않음. |
| L2, Leqembi, ApoE4 0/1 copy 제한 및 위험 완화 | 2024-11-14 A | 재심사 공지 https://www.ema.europa.eu/en/news/leqembi-recommended-treatment-early-alzheimers-disease ; EPAR의 날짜·조건·평가 자료 https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi | EC 2025-04-15; EPAR 평가보고서 최초 공개 2025-05-05; 2026 변동 기록 별도. |
| K1, EMEA/H/C/006024 Kisunla, 최초 넓은 대상(보류군) | 2025-03-27 R | EMA/98483/2025 Corr.1(공개 3/28) https://www.ema.europa.eu/en/documents/smop-initial/questions-answers-refusal-marketing-authorisation-kisunla-donanemab_en.pdf ; 회의 기록 https://www.ema.europa.eu/en/news/meeting-highlights-committee-medicinal-products-human-use-chmp-24-27-march-2025 ; 2023 시험 원문 https://doi.org/10.1001/jama.2023.13239 | 후속 재심사 별도. 4/10 업데이트가 최초 결정일인 것은 아님. |
| K2, Kisunla, ApoE4 0/1 copy 제한 및 변경된 초기 용량·위험 완화(보류군) | 2025-07-24 A | EMA/239081/2025(공개 7/25), 두 결정일 및 범위·변경된 용량과 위험 완화 근거 https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-approval-marketing-authorisation-kisunla-donanemab-outcome-re-examination_en.pdf ; EPAR https://www.ema.europa.eu/en/medicines/human/EPAR/kisunla | EC 2025-09-24; 추가 모니터링 및 제한 범위. |

Kisunla는 단순히 동일 문서의 결론만 바뀐 것이 아니다. 재심사 Q&A에 대상군 제한, 새로운 용량 계획 및 위험 완화가 적혀 있다. 원 시험은 두 사건에 걸친 공통 근거이며 서로 독립인 두 시험이 아니다. Qalsody도 실제 예외 상황 승인 조건을 별도 기록한다. https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-approval-marketing-authorisation-kisunla-donanemab-outcome-re-examination_en.pdf ; https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody

추가 반례: Aduhelm은 EMA 2021년 12월 부정 의견 뒤 재심사 도중 2022년 신청 철회가 공개됐다. 서로 충돌하는 두 주요 연구 결과 및 안전성 우려가 설명되어 있다. 철회는 부정 의견과 별도 사건이다. 이번 비교는 최초 시험의 결정 당시 정확한 버전과 공개일을 동일 규칙으로 확인하지 않았으므로 제외했다. https://www.ema.europa.eu/en/medicines/human/EPAR/aduhelm

### 4.3 데이터 구축 절차

- EMA EPAR 제품별 페이지에서 제품 ID, 의견일, 허가일, 적응증, 문서 번호를 수집한다. 이전 부정 의견은 최초 Q&A/회의 기록에서 별도 추출한다.
- 시험 논문에 대해 출판일, 시험 ID, 사전 지정 일차 지표, 대상 집단, 결과, 효과 단위, 안전성 결과를 수집한다. 해당 연구가 결정에 제출되었다는 관계는 기관의 평가 문서에서 확인한다. 동일 연구를 재사용한 사건을 군집으로 묶는다.
- 웹 문서의 현재 내용을 읽었다는 사실과 당시 공개본의 해시 확인을 구분한다. 이번 원본 바이트 digest, 전체 평가 문서의 버전별 아카이브, 독립적 개별 위원 표결: not found.
- 접근 조건을 기록하고 환자 단위 원시 데이터는 확보하지 않은 상태로 둔다. 원문·요약·판정은 서로 다른 필드에 넣는다.

이웃 분야의 데이터는 원문이 사라져도 권한자 결정을 간접 예측할 수 있는지를 완전히 검증하지 않는다. 다음 비교에서 직접 복원과 잘못된 대리변수 사용을 구별한다.

## 5. (e) 재현 비교: FAR와 독립 판정 일치도

### 5.1 비교할 세 규칙

기존 일반 보고서의 지표 정의를 이어 사용하되 PEP가 아닌 실제 EMA의 단계적 결정에 적용한다.

- B-T(시험 대리변수): 해당 제품의 공개 주요 임상시험 일차 효능 지표가 사전 통계 기준을 충족하면 A, 미달이면 R, 알 수 없으면 U. 같은 시험의 성공을 모든 결정 범위로 전파하는 잘못된 단순 규칙이다. Leqembi/Kisunla의 경우 2023년 공개 원 시험의 결과를 초기·재심사 사건에 동일 적용한다. 출처 https://doi.org/10.1056/NEJMoa2212948 ; https://doi.org/10.1001/jama.2023.13239 ; Qalsody https://doi.org/10.1056/NEJMoa2204705
- B-L(현재 릴리스 대리변수): 지금 제품이 시판 허가되었다면 과거 모든 사건을 A로 표시. 이것은 의도적으로 시간 누출과 범위 혼동을 포함한 음성 대조 규칙이다. https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody ; https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi ; https://www.ema.europa.eu/en/medicines/human/EPAR/kisunla
- P-S(범위·단계가 일치한 사건 복원): 정확한 날짜·신청 범위·결정 단계에서 권한자의 의견이 확인되면 A 또는 R로 복원하고 아니면 U. 시험, 허가일, 독립성, 현재 자격은 따로 기록한다. 4.2의 공식 사건 출처로 복원한다. 이는 직접 결정 원문의 확인이므로 gold와 같은 사건을 이용하며 예측 정확도의 독립 검증이 아니다.

강한 실무 기준 B-Strong은 기존 시스템이 사용 중인 규칙 또는 별도 감사자가 동일 시점 문서로 내린 독립 판정으로 설정해야 한다. 기존 시스템 실제 규칙과 독립 평가 결과는 not found. 이 비교는 P-S가 B-Strong보다 뛰어남을 입증하지 못한다.

### 5.2 지표 정의

gold A/R가 확인된 사건에서 $TP=\#(Y=A,\hat Y=A)$, $FP=\#(Y=R,\hat Y=A)$, $TN=\#(Y=R,\hat Y=R)$, $FN_R=\#(Y=A,\hat Y=R)$, $U_A,U_R$는 각 gold에서 U 출력한 건수다. $N=TP+FP+TN+FN_R+U_A+U_R$은 결정 사건 수다.

$$
FAR=\frac{FP}{TP+FP},\qquad FPR=\frac{FP}{FP+TN+U_R},
$$

$$
Recall_A=\frac{TP}{TP+FN_R+U_A},
\qquad Coverage=\frac{N-U_A-U_R}{N}.
$$

비율은 0–1 또는 백분율, 분모 0이면 NA. FAR는 A라고 주장한 것 중 틀린 비율이고 FPR는 실제 R 중 잘못 A인 비율이다. 골드 U는 R로 변환하지 않는다. 골드 미확정 A 예측의 범위는 2.7의 경계를 보고한다. 분모와 선택된 집단에 대한 감사 일반 원칙의 참고 https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 ; https://arxiv.org/abs/2110.01052

### 5.3 관측 사건의 계산 결과

| ID | split | gold | B-T(주 시험) | B-L(현재 허가) | P-S(해당 의견 원문) |
|---|---|---|---|---|---|
| Q1 | dev | A | R | A | A |
| L1 | dev | R | A | A | R |
| L2 | dev | A | A | A | A |
| K1 | hold | R | A | A | R |
| K2 | hold | A | A | A | A |

행별 근거는 4.2에 전체 URL로 명시했다. 아래 수치는 해당 fixture의 분류 계산이며 원문에 발표된 정확도 수치가 아니다. 계산 산술을 이 채팅의 JavaScript 도구로 실행 확인했다.

| split | 방법 | TP / FP / TN / FN_R / U | FAR | FPR | Recall_A | Coverage |
|---|---|---|---:|---:|---:|---:|
| dev 3 | B-T | 1/1/0/1/0 | 1/2=50% | 1/1=100% | 1/2=50% | 100% |
| dev 3 | B-L | 2/1/0/0/0 | 1/3=33.3% | 100% | 100% | 100% |
| dev 3 | P-S | 2/0/1/0/0 | 0/2=0% | 0% | 100% | 100% |
| hold 2 | B-T | 1/1/0/0/0 | 1/2=50% | 1/1=100% | 1/1=100% | 100% |
| hold 2 | B-L | 1/1/0/0/0 | 1/2=50% | 100% | 100% | 100% |
| hold 2 | P-S | 1/0/1/0/0 | 0/1=0% | 0% | 100% | 100% |
| all 5 | B-T | 2/2/0/1/0 | 2/4=50% | 2/2=100% | 2/3=66.7% | 100% |
| all 5 | B-L | 3/2/0/0/0 | 2/5=40% | 100% | 100% | 100% |
| all 5 | P-S | 3/0/2/0/0 | 0/3=0% | 0% | 100% | 100% |
| all 5 | P-S, K1 결정 근거 모의 가림 | 3/0/1/0/1 | 0/3=0% | 0% | 100% | 4/5=80% |

모의 가림은 실제 자료 삭제가 아니다. K1을 입증할 수 있는 모든 권한자 의견 원문을 가렸다고 가정한 출력의 단위 테스트다. 이미 조사한 현재 EPAR이나 K2의 재심사 문서에서 K1의 과거 결과를 읽어 버리면 해당 가림 실험은 무효다.

이 결과가 보여주는 것은 약한 대리변수 규칙이 실제 공개 사건에서 오판할 수 있다는 사실이다. 목적 표집이며 서로 공유하는 연구 자료가 있어 독립 사건 5개도 아니다. P-S의 0/3에서 독립 이항이라고 가정하더라도 95% 단측 상한은 약 63.2%이다(1−0.05^(1/3) 계산). 그 가정도 이 표본에서는 성립한다고 입증하지 못했으므로 모집단 신뢰구간으로 발표하지 않는다. 위의 0%는 실제 시스템 FAR 0%가 아니다.

### 5.4 판정자 일치도 — 최근의 실제 실증과 검증 계약

Cochrane 연구의 독립 판정이 제공하는 가장 중요한 수치는 3.1에 기록한 실제 4인 Fleiss κ=-0.15, 0.11, 0.42이다. 표준적인 도구가 있어도 해석 지침이 부족하면 전문가끼리 합의하지 않을 수 있다는 실측 사례다. https://doi.org/10.1016/j.jclinepi.2021.09.021

Fleiss(1971), Psychological Bulletin 76:378–382, 다수 판정자 명목척도 일치도 정의 https://doi.org/10.1037/h0031619 :

$$
P_i=\frac{\sum_{c=1}^{C}n_{ic}(n_{ic}-1)}{m(m-1)},\
\bar P=\frac1N\sum_iP_i,\
p_c=\frac{\sum_i n_{ic}}{Nm},\
\kappa_F=\frac{\bar P-\sum_cp_c^2}{1-\sum_cp_c^2}.
$$

$N$은 독립적으로 판정할 사건 개수, $m$은 각 사건의 고정 판정자 수(2 이상), $C$는 명목 범주의 수, $n_{ic}$는 사건 $i$에 범주 $c$를 준 판정자 수, $\bar P$는 실제 판정자쌍의 평균 일치율, $p_c$는 전체 판정 중 범주 비율이다. 동일 수의 완전 평가를 가정한다. 결측 판정은 의도적 U와 누락을 구별하여 별도 처리한다. 분모가 0이면 κ 미정의.

두 평가자가 고정된 경우 Cohen(1960), Educational and Psychological Measurement, https://doi.org/10.1177/001316446002000104 의 $\kappa=(p_o-p_e)/(1-p_e)$를 사용할 수 있다. $p_o$는 N건 중 완전히 일치한 비율, $p_e=\sum_cp_{1c}p_{2c}$는 각 평가자의 주변 범주비율 곱의 합이다. 범주 불균형에 민감하므로 원시 일치율 및 범주별 일치표도 반드시 함께 제출한다. 최근 Gwet AC1과 Cohen κ의 비교 논문은 AC1을 단순 대체재로 볼 수 없음을 지적한다. https://pubmed.ncbi.nlm.nih.gov/37234937/

**모의 판정자 단위 테스트**(실제 인간의 결과 아님): 위 사건 순서에서 Rater 1=(A,R,A,R,A), Rater 2=(A,R,A,U,A)일 때 $p_o=4/5=0.8$, $p_e=(3\times3+2\times1)/25=0.44$, Cohen κ=9/14≈0.643. 이것은 U를 별도 범주로 처리하는 계산을 테스트하는 fixture이다. 실제 공개 사건 5건에 대한 두 사람의 독립 판정표 및 실측 κ: not found. 같은 조사자가 서로 다른 문서를 읽거나 두 규칙을 적용한 것을 독립 인간 감사자로 세지 않는다.

[제안] 실제 D102에서는 (i) 권한 결정의 직접 원문 복원, (ii) 결정 원문을 가린 간접 추론, (iii) 현재 재검증 자격의 판단을 별도 평가한다. 서로의 판정을 보지 않는 두 독립 평가자, 제3의 불일치 조정자, 원래 판정 보존, 버전 고정 질문표, 합의 전 통계와 합의 뒤 gold를 사용한다. 공개 EMA의 위원회 결정과 우리 독립 감사자 일치도는 다른 층이다.

### 5.5 재현 코드(Python 3 표준 라이브러리)

아래 fixture는 실제 공개 의견과 논문을 읽어 추출한 비교 입력이다. 코드 자체는 웹을 자동 조회하거나 독립 리뷰를 실행하지 않는다. 위 결과는 동일 데이터를 JavaScript로 산술 검산한 것이며 아래 Python의 별도 실행 기록은 없다.

~~~python
from collections import Counter
from datetime import date
from fractions import Fraction
from math import ceil, log

# id, split, opinion date, gold, test proxy, current authorization proxy,
# event-specific direct recovery, gold source, trial source
rows = [
    ("Q1", "dev", "2024-02-22", "A","R","A","A",
     "https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody",
     "https://doi.org/10.1056/NEJMoa2204705"),
    ("L1", "dev", "2024-07-25", "R","A","A","R",
     "https://ema.europa.eu/en/documents/smop-initial/questions-answers-refusal-marketing-authorisation-leqembi-lecanemab_en.pdf",
     "https://doi.org/10.1056/NEJMoa2212948"),
    ("L2", "dev", "2024-11-14", "A","A","A","A",
     "https://www.ema.europa.eu/en/news/leqembi-recommended-treatment-early-alzheimers-disease",
     "https://doi.org/10.1056/NEJMoa2212948"),
    ("K1", "hold", "2025-03-27", "R","A","A","R",
     "https://www.ema.europa.eu/en/documents/smop-initial/questions-answers-refusal-marketing-authorisation-kisunla-donanemab_en.pdf",
     "https://doi.org/10.1001/jama.2023.13239"),
    ("K2", "hold", "2025-07-24", "A","A","A","A",
     "https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-approval-marketing-authorisation-kisunla-donanemab-outcome-re-examination_en.pdf",
     "https://doi.org/10.1001/jama.2023.13239"),
]

def frac(a,b):
    return Fraction(a,b) if b else None

def metrics(g,p):
    assert len(g)==len(p) and set(g)<=set("AR") and set(p)<=set("ARU")
    c=Counter(zip(g,p))
    tp,fp,tn,fn,ua,ur=(c["A","A"],c["R","A"],c["R","R"],
                      c["A","R"],c["A","U"],c["R","U"])
    return dict(TP=tp,FP=fp,TN=tn,FN_R=fn,U_A=ua,U_R=ur,
                FAR=frac(fp,tp+fp),FPR=frac(fp,fp+tn+ur),
                Recall_A=frac(tp,tp+fn+ua),
                Coverage=frac(len(g)-ua-ur,len(g)))

def kappa(a,b):
    assert len(a)==len(b)
    n=len(a)
    if not n:
        return None,None,None
    po=frac(sum(x==y for x,y in zip(a,b)),n)
    ca,cb=Counter(a),Counter(b)
    pe=frac(sum(ca[x]*cb[x] for x in ca.keys()|cb.keys()),n*n)
    return po,pe,(po-pe)/(1-pe) if pe!=1 else None

def min_n_zero_error(tau,delta):
    return ceil(log(delta)/log(1-tau))

for split in ("dev","hold","all"):
    r=[x for x in rows if split=="all" or x[1]==split]
    for j,name in ((4,"B-T"),(5,"B-L"),(6,"P-S")):
        print(split,name,metrics([x[3] for x in r],[x[j] for x in r]))

g=[x[3] for x in rows]
mask=[x[6] if x[0]!="K1" else "U" for x in rows]
assert metrics(g,[x[4] for x in rows])["FAR"]==Fraction(1,2)
assert metrics(g,[x[5] for x in rows])["FAR"]==Fraction(2,5)
assert metrics(g,[x[6] for x in rows])["FAR"]==0
assert metrics(g,mask)["Coverage"]==Fraction(4,5)
assert kappa(g,mask)==(Fraction(4,5),Fraction(11,25),Fraction(9,14))
assert min_n_zero_error(.05,.05)==59
assert min_n_zero_error(.01,.05)==299
assert min_n_zero_error(.05,.005)==104
for a,b in [("2024-02-22","2024-05-29"),
            ("2024-11-14","2025-04-15"),
            ("2025-07-24","2025-09-24")]:
    print("days",(date.fromisoformat(b)-date.fromisoformat(a)).days)
~~~

예상 핵심 결과: B-T FAR 1/2, B-L 2/5, P-S 0/3(비율 0), 모의 K1 가림 coverage 4/5, 모의 κ 9/14, 독립 무오류 표본수 59/299/104 및 의견→허가 97/152/62일. 위의 산술값은 같은 입력을 JavaScript로 계산 확인하였다.

### 5.6 우리 프로젝트에서 반증 가능한 실제 비교

[제안] 아래 단계는 본 조사의 공개 반례를 실제 연구로 발전시키기 위한 사전 등록 후보 절차다. 채택 기준의 위험 수준은 프로젝트 권한자가 결정해야 한다.

| 단계 | 실험 설계 | 통과/실패를 볼 항목 |
|---|---|---|
| 1. 모집단 봉인 | 모든 기존 A 주장뿐 아니라 R/D/U, 시험 미완료, 릴리스 지연, 실패 프로젝트를 포함한 전체 사건 목록; 변경/요구군으로 묶음 | 누락된 사건과 버전, 금지된 후속 데이터 누출 |
| 2. 감사자 보정 | 초기 독립 표본에서 기존 방법과 signalling question 지침을 별도 사용하고 κ·시간 비교 | 단순 합의 회의로 κ를 인위적으로 1로 만들지 않음; 실제 독립 결과 기록 |
| 3. 위험 표본과 추정 표본 분리 | 고위험 건은 전수 확인하고 나머지 모집단은 층화 확률 표집; 포함확률 기록 | 위험표본의 오류율을 전체 FAR로 발표하지 않음 |
| 4. 강한 비교 기준 | 현재 실제 복원 규칙 B-Strong과 범위/권한/시점 게이트 P-S, 필요시 LTT 보정 정책을 같은 사건으로 비교 | FAR, FPR, Recall_A, Coverage, 원시 일치율, κ 및 비용 |
| 5. 보류 | 시간 뒤쪽 사건과 다른 제품/프로젝트/에이전트군을 사전 고정; 동일 원문·요구군을 개발/보류에 분할 금지 | 새 범위에서 재현되는지, 결측·권한 충돌·이전 버전 근거의 거짓 채택 |
| 6. 재검증 누락 | 변경 영향 기반 선택군과 전체 또는 독립 참조 검증군을 같은 변경에서 비교 | 필수 실패 탐지 누락, 근거 재사용 오류, 재검증 소요 시간 |
| 7. 반복 갱신 | 변경 정책·시험·릴리스 의미나 모델이 바뀌면 새 검증 계약과 감사 표본으로 갱신 | 과거 성능을 현재 버전에 자동 전파하지 않음 |

출처: https://doi.org/10.1016/j.jclinepi.2021.09.021 ; https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 ; https://proceedings.mlr.press/v139/kossen21a.html ; https://arxiv.org/abs/2110.01052 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence

반증 조건:

1. 충분한 독립 보류 표본에서 P-S의 FAR 상한이 사전 허용 위험을 넘거나 B-Strong보다 낮지 않고 비용/coverage의 이점도 입증되지 않으면 개선 주장을 폐기한다. 위험 허용값의 범용 표준 not found.
2. FAR가 감소했어도 대부분 U로 도피하여 사전 합의한 Recall_A와 Coverage를 위반하면 통과시키지 않는다.
3. 보류군의 정책 버전·권한·scope가 불명인데 A가 만들어지거나 출시 후 성과로 역사적 결정을 역산했다면 해당 규칙은 실패다. 직접 원문이 없으면 별도 후보이지 확정 라벨이 아니다.
4. 독립 평가자의 일치도가 향상되지 않거나 지침 변경 비용을 포함했을 때 이점이 사라지면 RoB2 차용 설계를 수정한다. 독립 검토 자체의 품질은 κ 하나가 아니라 gold 및 증거 재현성으로 확인한다.
5. 선택 재검증이 미검사 영역의 필수 회귀를 놓치거나 누적 변경이 검증 영역을 벗어나는데도 재사용을 허용한다면 해당 변경계약을 무효화하고 범위를 확대한다.
6. IPW/PPI/LTT의 가정(양의 포함확률, 신뢰할 만한 gold, 독립 또는 정당화한 교환가능성)이 위반되거나 위험 제어 실패가 반복되면 통계 보증을 철회한다. 모형 보정이 개별 권한 있는 의사결정의 증거가 되는 것은 아니다.

실제 채택 라벨의 독립 실험, 강한 기준의 오류율, 보류군 신뢰구간, 선택 검증 누락률, 에이전트 간 오류 상관의 실측: not found.

## 6. 기존 일반 조사에서 달라지는 설계·실행 순서

이 절은 구현 결정이 아니라 연구자가 제안하는 다음 실험이다.

| 순서 | 새로 추가할 기능/작업 | 완료 기준 |
|---|---|---|
| 1 | 승인 조건·적용 범위·단계의 일치 검사 | 좁은 범위 A를 넓은 범위로 복사하지 못하도록 음성 테스트 |
| 2 | 근거의 검증 영역 및 사전 변경관리계획 | 새로운 형상·비용계약·환경 또는 누적 변경에서 재검증 필요를 판단 |
| 3 | 도구별 증거 변환 통제 감사 | 원본에서 요약·링크·UI 라벨까지 추적 재현; 성공뿐 아니라 결측·실패 보존 |
| 4 | Cochrane식 질문표와 역할·이해관계 기록 | 실제 독립 감사자 평가, 불일치의 이유 및 지침 수정 이력 |
| 5 | 위험 우선 확인과 확률 추정 표본 분리 | 모집단과 샘플링 확률을 기록한 FAR 추정, 결측 경계 |
| 6 | 후보 위험제어와 보정 | 독립 gold가 충분한 경우에 한해 PPI 또는 LTT 시험; 위험과 coverage 동시 보고 |
| 7 | 재검증 비용 최적화 | 기존 판정 계약을 충족하는 작업 선택; 전체 검증 대조 결과에서 누락 계측 |

개별 근거가 최신이라는 것은 단순 날짜가 아니라 새로운 사용 조건에서 재사용 가능하다는 뜻이다. 사전 정의된 변경계약과 검증 영역을 통과한 뒤, 위험 기반 표본감사로 그 재사용 판단의 오류율을 검증한다. 그럼에도 역사적 채택의 복원과 현재 재사용 자격은 별개로 유지한다. 이 결론은 FDA PCCP, NASA-STD-7009B, PCAOB 감사 표본의 결합 제안이다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; https://standards.nasa.gov/node/263 ; https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315

## 7. 남은 증거와 한계(명시적인 not found)

- 이웃 산업 중 실제 에이전트 개발의 adopted 복원 정확도, 과거 의사결정일·증거·릴리스·독립 심사·결측을 동시에 포함한 공개 대규모 gold: not found.
- EMA 사례의 실제 독립 심사위원별 라벨/시간 및 전체 제출 데이터, 대상 버전 digest, 시판 이후 실제 사용자 채택량: not found.
- Minozzi 연구의 독립 평가자별 원 라벨과 판정 날짜·모든 지원 자료의 공개 다운로드: not found. 발표된 집계는 사용했다.
- 실제 우리 프로젝트의 최적 검증 허용 영역, 위험 허용값, 결측 확률, 재검증 작업 비용 및 상관, reviewer independence의 정량화: not found.
- 본 소표본의 외부 맹검 반복 평가 및 두 인간 평가자의 실측 κ: not found. 모의 κ를 실측으로 제시하지 않았다.
- 소프트웨어 채택 감사에서 LTT/PPI/active testing의 직접적인 2021–2026 비교 성능과 검증 비용 절감량: not found. 해당 방법의 원 논문 및 가정은 확인했으나 다른 과제를 그대로 일반화하지 않는다.
- 일부 원문 페이지·PDF 이미지 재열람 제한, 원시 데이터 미확보 및 사례 목적 표집 때문에 통계적 모집단 일반화가 불가능하다. 약한 기준의 실제 반례 및 산술 검산과 검증 가능한 새로운 실험 설계까지만 수행했다.

## 8. 이 관점으로 달라지는 것 → 출처(최종 권고 매핑)

| ID | D102에 적용할 변경 | 직접 뒷받침하는 출처 URL |
|---|---|---|
| A01 | 시험 성공이 아니라 정확한 단계·범위·조건의 권한 있는 채택을 복원 | https://www.ema.europa.eu/en/news/leqembi-recommended-treatment-early-alzheimers-disease ; https://www.ema.europa.eu/en/medicines/human/EPAR/qalsody ; https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-approval-marketing-authorisation-kisunla-donanemab-outcome-re-examination_en.pdf |
| A02 | 의견일·공개일·시판/릴리스일을 분리하고 과거 정보집합을 봉인 | https://www.ema.europa.eu/en/human-regulatory-overview/marketing-authorisation/pre-authorisation-guidance ; https://www.ema.europa.eu/en/medicines/human/EPAR/leqembi |
| A03 | 근거별 검증 영역·전제와 사용 한계를 저장; 영역 밖이면 현재 재사용 금지 또는 경고·재검증 | https://standards.nasa.gov/node/263 ; https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf ; https://www.law.cornell.edu/cfr/text/14/21.101 |
| A04 | 허용 변경·누적 영향·필수 시험·중단/복귀를 사전 변경계약으로 등록 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; https://www.fda.gov/medical-devices/artificial-intelligence-enabled-medical-devices/predetermined-change-control-plans-machine-learning-enabled-medical-devices-guiding-principles ; https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.119 |
| A05 | 근거 수집·변환·요약 자체의 통제를 감사 | https://pcaobus.org/news-events/news-releases/news-release-detail/pcaob-posts-board-policy-statement-on-evaluating-the-reliability-of-external-electronic-information-provided-by-the-company ; https://pcaobus.org/oversight/standards/standard-setting-research-rulemaking-related-activities/amendments-related-to-certain-aspects-of-designing-and-performing-audit-procedures-that-involve-technology-assisted-data-analysis |
| A06 | 질문별 근거·불명·예외 사유와 역할별 이해관계 기록, 실제 독립 평가자 일치도 | https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08 ; https://doi.org/10.1016/j.jclinepi.2021.09.021 ; https://www.ema.europa.eu/en/about-us/how-we-work/handling-competing-interests ; https://doi.org/10.1037/h0031619 |
| A07 | 위험 우선 확인과 확률 모집단 표본 분리, 허용 FAR의 표본 설계 | https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 ; https://proceedings.mlr.press/v139/kossen21a.html ; https://doi.org/10.1080/01621459.1952.10483446 |
| A08 | 결측·선택 편향이 있으면 식별 가정·경계 제시, 무근거 보정 금지 | https://doi.org/10.1145/3097983.3098066 ; https://doi.org/10.1080/01621459.1952.10483446 |
| A09 | 충분한 독립 gold 이후 PPI로 모집단 추정 보정; 개별 채택 확정에는 사용 금지 | https://doi.org/10.1126/science.adi6000 ; https://arxiv.org/abs/2301.09633 |
| A10 | 자동 판정 정책의 조건부 FAR 및 coverage를 보류 자료에서 검정; 복수 후보 위험 제어 | https://arxiv.org/abs/2110.01052 ; https://doi.org/10.1214/24-AOAS1998 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| A11 | 공개 반례 fixture에서 첫 의견과 재심사 분리, 실제 제품군 단위 보류 및 독립 감사 실험 | https://ema.europa.eu/en/documents/smop-initial/questions-answers-refusal-marketing-authorisation-leqembi-lecanemab_en.pdf ; https://www.ema.europa.eu/en/news/leqembi-recommended-treatment-early-alzheimers-disease ; https://www.ema.europa.eu/en/documents/smop-initial/questions-answers-refusal-marketing-authorisation-kisunla-donanemab_en.pdf ; https://www.ema.europa.eu/en/documents/medicine-qa/questions-answers-approval-marketing-authorisation-kisunla-donanemab-outcome-re-examination_en.pdf |
| A12 | 재검증 비용 최적화는 검증된 영향 관계·위험 의무·전체 대조 검증의 조건에서만 적용 | https://www.law.cornell.edu/cfr/text/14/21.101 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence ; https://pcaobus.org/oversight/standards/auditing-standards/details/AS2315 |
