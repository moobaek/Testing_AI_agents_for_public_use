---
id: D102-webgpt
question_id: D102
domain: development-management
source: webgpt
title: 시험 통과와 채택 결정이 분리된 기록의 감사
origin: platform_all/factory_automation_mvp_web/tools/claude-dev/v321-decisions/DECISIONS.md — 화면 확인·독립 검토·채택 근거가 다른 과거 판정
---
# D102 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D102 연구 보고서 — 과거 개발 기록으로 복원한 채택 판정의 감사

조사 기준일: 2026-11-28. 범위: 요구사항·변경·검증·검토·배포 산출물을 연결하는 에이전트 보조 개발 프로젝트의 지식 기반. 연구 방식: 일반 웹 검색, 공개 표준·원 논문·데이터 저장소·실제 의사결정 기록 대조. 딥리서치 미사용.

## 0. 결론 및 증거 수준

**채택 기록의 복원과 현재 재사용 가능성의 판정은 서로 다른 문제다.** 채택 여부는 특정 권한자가 특정 변경을 특정 범위에서 승인한 역사적 사실이다. 테스트 결과는 특정 코드·시험·환경 조합에 대한 측정이고, 병합은 저장소 상태의 변경이며, 릴리스는 특정 버전의 공개 행위다. 이들을 하나의 adopted 플래그로 합치면 당시 의사결정과 현재 유효성을 혼동한다. 이 구별은 Python 공식 PEP 절차에서 문서의 병합, Accepted, Final 및 릴리스가 서로 다른 단계인 것으로 직접 확인할 수 있다. https://peps.python.org/pep-0001/

이 보고서는 세 층으로 구분한다.

- **확립된 근거:** 권한 있는 결정 기록, 변경 식별자, 양방향 추적성, 버전별 검증, 출처 및 산출물 무결성의 필요성. 근거: NASA SWE-052, SWE-191, W3C PROV-O, NIST SSDF, SLSA. https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting ; https://www.w3.org/TR/prov-o/ ; https://csrc.nist.gov/pubs/sp/800/218/final ; https://slsa.dev/spec/v1.2/build-provenance
- **일반 관행 및 구현 선택:** PR 승인·병합, CI 통과, 배포 태그, ADR 상태, 독립 검토, 변경 영향 분석을 각기 별도 증거로 저장한다. 플랫폼에서 제공하는 기능과 조직에서 실제로 강제했던 규칙은 구분한다. https://docs.github.com/en/rest/pulls/reviews ; https://docs.github.com/en/rest/releases/releases ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- **논쟁적 또는 검증되지 않은 주장:** 테스트 통과만으로 채택을 추론할 수 있다는 주장, 병합을 제품 채택과 동치로 놓는 주장, 모든 프로젝트에 통하는 채택 신뢰도 가중치, 모든 프로젝트에 통하는 자동 판정의 오류율. 직접적인 일반화 근거: not found. 역사적 PR 기록 오류와 빌드 상태의 이질성은 오히려 이러한 등치를 경계하게 한다. https://doi.org/10.1145/2568225.2568260 ; https://doi.org/10.1145/2597073.2597074 ; https://rebels.cs.uwaterloo.ca/confpaper/2018/09/02/noise-and-heterogeneity-in-historical-build-data.html

**권고:** 기존 adopted 값을 삭제하거나 새 판정으로 덮어쓰지 말고 원본 주장, 역사적 결정, 실행 상태, 릴리스 상태, 근거 최신성, 재판정 결과를 별도로 보존한다. 자동화는 사실의 인용·연결·결측 감지부터 시작하고, 충족 여부가 모호한 경우 unknown으로 보낸다. 이 권고는 여러 출처의 종합 설계안이며 기존 제품에서 검증된 알고리즘이라는 뜻은 아니다.

### 조사 가정 및 한계

1. 여기서 채택은 프로젝트 규칙상 권한 있는 주체의 승인이지, 사용자가 제품을 실제로 사용했다는 의미의 사용자 채택률이 아니다. 사용자 도입·사용량까지 측정하려면 별도의 설치/운영 텔레메트리가 필요하다. 이번 자료에서 그것은 not found.
2. 관찰 단위는 프로젝트 안의 제안 또는 변경에 대한 버전별·범위별 결정이다. 한 PR이 여러 요구사항을 변경하거나 한 요구사항이 여러 PR에 걸치는 경우 각각 관계를 저장한다. 내부 프로젝트의 실제 권한 정책과 과거 기록의 완전성은 확인하지 않았으므로 이 보고서에서 임의로 결정하지 않는다.
3. 테스트·릴리스·승인 기록은 공개된 당시 자료를 기준으로 판단한다. 결정 시점에 비공개로 존재했으나 현재 찾을 수 없는 증거는 없는 사실로 간주하지 않는다.
4. 이 조사는 체계적 문헌고찰의 완전 검색을 주장하지 않는 서술형 조사다. PR 채택/병합 연구, 빌드 상태 오류, ADR, 재검증 선택, 공급망 출처, 판정 일치도, 에이전트 개발 데이터, Python 공식 결정 기록을 교차 탐색했다. 원문 HTML과 접근 가능한 PDF의 텍스트를 읽었으며, 일부 DOI 출판사 원문은 접근 제한, 일부 PDF 페이지 이미지 조회는 실패했다. 그러한 자료는 확인한 초록·공개 저자본·공식 기록의 범위 안에서만 인용한다. 개별 CI 로그, 전체 릴리스 바이너리의 해시, 인간 두 명의 별도 감사 판정은 이번에 확보하지 못했다. not found.
5. 공개 자료의 실제 사례에 대한 간단한 결정 복원 비교는 수행 가능한 기록에 근거한 계산 예시다. 독립적인 인간 감사 실험이나 내부 제품의 성능 측정이 아니다.

## 1. (a) 운영 정의, 관찰 단위, 결정 시점의 정보 집합

### 1.1 결정 사건과 대상 상태를 분리한다

기호와 상태는 본 연구의 제안이다. 참고한 근거는 PEP 1의 결정/구현 절차와 W3C PROV-O의 Entity, Activity, Agent 및 시간/파생 관계다. https://peps.python.org/pep-0001/ ; https://www.w3.org/TR/prov-o/

관찰 단위 $i=(p,r,v,s,k)$:

| 기호 | 의미 | 단위·식별자 |
|---|---|---|
| $p$ | 프로젝트 | 저장소 또는 프로젝트 ID |
| $r$ | 요구사항·제안·변경 ID | ADR/이슈/실험/변경 ID |
| $v$ | 판정 대상의 불변 버전 | Git commit/tree SHA, 요구 버전, 콘텐츠 digest |
| $s$ | 채택 범위 | 예: 실험만, 특정 환경, main, 특정 릴리스, 기본 설정 |
| $k$ | 결정 사건 번호 | 사건 ID; 철회/재승인 시 별도 행 |
| $t_i$ | 결정 유효시각 | UTC timestamp; 모르면 날짜 및 정밀도 기록 |
| $a_i$ | 권한 주체 | 사람/위원회/위임자 ID, 당시 정책 참조 |
| $h_i$ | 적용 정책 버전 | 정책 문서 해시 또는 버전 |

다음의 다차원 상태를 권고한다.

| 축 | 값 예시 | 판단 대상 |
|---|---|---|
| D: decision | adopted / rejected / deferred / unknown | 권한 있는 역사적 결정 |
| M: merge | merged / not_merged / unknown | 지정한 대상 브랜치에 통합됐는가 |
| T: test | pass / fail / incomplete / unknown | 정확한 버전·요건·환경에서 검사했는가 |
| R: release | released / prerelease / not_released / unknown | 지정한 제품 범위에 공개됐는가 |
| I: independence | met / not_met / unknown | 해당 당시 정책의 독립 검토를 충족하는가 |
| V: validity | valid / stale / failed / unknown | 현재 기준으로 근거를 다시 사용할 수 있는가 |
| P: provenance | verified / inconsistent / unknown | 증거·결정·산출물의 정체성 연결을 검증했는가 |

여기서 D의 adopted에는 범위가 제한된 조건부 승인도 포함하되 조건 자체를 필드로 저장한다. deferred는 명시적 보류이고 unknown은 결정 여부 또는 방향을 확인하지 못한 상태다. rejected와 unknown을 합치지 않는다. 릴리스 전 채택은 가능하며, 시험용 채택이 운영 채택은 아니다. PEP 703의 단계적 채택 및 철회 가능 조건은 구체적인 사례다. https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075

역사적 결정의 정의:

$$
D_i(t)=
\begin{cases}
A & \text{권한 있는 승인 사건이 }t\text{까지 효력을 갖고 있음}\\
R & \text{권한 있는 거절·철회 사건이 }t\text{까지 효력을 갖고 있음}\\
D & \text{명시적 보류 사건이 유효함}\\
U & \text{권한·시각·범위·결정 증거가 불충분함}
\end{cases}
$$

$A,R,D,U$는 무차원 범주형 값이다. 동일 범위의 사건을 시간순으로 적용하되 충돌한 권한이나 모순된 사건은 자동으로 정렬하여 덮지 않고 검토 대상으로 보낸다. 철회 후에도 과거의 A 사건은 그대로 남는다. 예를 들어 PEP 563의 동작은 Python 3.7에 미래 import로 들어갔지만 기본 동작이 되지 않았고 뒤에 다른 PEP로 대체됐다. 당시 승인과 현재 정책이 다를 수 있다는 실제 사례다. https://peps.python.org/pep-0563/

### 1.2 결정 시점의 정보 집합 (as-of reconstruction)

근거 $e$마다 대상 버전, 출처, 관측된 사건시각 $t_{event}$, 당시 접근 가능 시각 $t_{avail}$, 감사 시스템 수집시각 $t_{ingest}$, 해시 및 시각 정밀도를 저장한다. W3C PROV-O는 생성/무효화 시각과 엔터티·활동·행위자 관계를 표현할 수 있다. https://www.w3.org/TR/prov-o/

$$
\mathcal E_i(t_i)=\{e: t_{event}(e)\le t_i,\ t_{avail}(e)\le t_i,\ e\text{가 대상 }i\text{와 연결됨}\}.
$$

- $t$의 단위는 UTC timestamp; 날짜만 알려진 경우 일 단위로 보관하고 동시간대의 사건 순서를 추측하지 않는다.
- $t_{ingest}>t_i$여도 원본에 의해 당시 가용성이 입증되면 역사적 감사에 사용할 수 있다.
- 나중의 성공적 출시, 후속 테스트, 현재 GitHub 승인 표시를 과거의 판단 근거로 사용하지 않는다.
- 비공개 회의의 실제 결정 시각을 알 수 없고 공개 공지일만 있는 경우 공지 시각을 관측 시각으로 적고 실제 유효시각은 unknown으로 둔다.
- 역사적 상태를 다시 만들기 위해 mutable URL만 저장하는 것이 아니라 commit SHA, 원본 바이트 digest, 위치(행·앵커), 아카이브 경로, 당시 정책 버전을 기록한다.

예: PEP 649는 2023년 5월 승인 당시 3.13 대상으로 발표됐지만 실제 Python 3.14 공개 릴리스에서 제공됐다. 향후 결과를 당시 정보로 사용하는 문제를 드러낸다. https://discuss.python.org/t/pep-649-deferred-evaluation-of-annotations-tentatively-accepted/21331/43 ; https://www.python.org/downloads/release/python-3140/

### 1.3 직접 복원과 간접 추론의 구분

감사 문제에는 서로 다른 두 과제가 존재한다.

- 직접 복원: 결정자의 원문 승인·거절을 찾아 그 주체·시각·범위와 대상 버전을 검증한다. 이것은 결정 예측이 아니라 문서화된 사건을 복구하는 작업이다.
- 간접 추론: 원문이 없거나 손상됐을 때 PR/시험/릴리스 등 간접 증거로 결정의 후보를 찾는다. 최종적인 권한 있는 결정 증거가 없으면 추론 결과는 별도의 candidate로 보관하고 D는 U로 유지한다.

간접 증거만으로 명시적 역사적 승인을 확정할 수 있는 보편적으로 검증된 정량 모델: not found. 특히 병합 자체의 관측도 부정확할 수 있다(Gousios 외, ICSE 2014; Kalliamvakou 외, MSR 2014). https://doi.org/10.1145/2568225.2568260 ; https://doi.org/10.1145/2597073.2597074

## 2. (b) 증거 감사 방법·표준·수식

### 2.1 요구사항과 시험의 양방향 추적

**확립된 기준의 예:** NASA Software Engineering Handbook SWE-052는 소프트웨어 종류/적용 범위에 따라 요구사항, 설계, 구현, 시험 절차, 관련 위험 및 불일치의 양방향 추적을 요구한다. SWE-191은 변경 이후 회귀시험 및 안전 관련 영향을 다루는 기준이다. 이는 NASA 적용 범위의 기준으로, 일반 상용 프로젝트에 법적으로 일률 적용된다고 주장하지 않는다. https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting

NIST SSDF v1.1, Souppaya, Scarfone, Dodson (2022), NIST SP 800-218은 조직의 안전한 개발 실천으로 검증 기준, 코드 검토·분석, 실행 코드 시험, 릴리스 무결성 및 보관을 다룬다. 보안 개발 지침이며 모든 기능 정확성을 보증하는 인증 규격은 아니다. https://csrc.nist.gov/pubs/sp/800/218/final ; https://doi.org/10.6028/NIST.SP.800-218

권고 그래프(간선 명칭은 설계 제안):

~~~text
Requirement@version -> Change@commit -> TestCase@version
                                      -> TestRun@attempt -> TestResult
                    -> Review@revision -> Decision@time
Change@commit -> Build@run -> Artifact@digest -> Release@version
Decision -> evidence -> Requirement / TestResult / Review / Artifact
Evidence -> generatedBy -> Activity -> associatedWith -> Agent
~~~

필요한 출처·권한·시간·파생 정보를 PROV-O의 개념과 맞춰 저장한다. https://www.w3.org/TR/prov-o/

$$
C_{trace,i}=\frac{|L_i^{verified}|}{|L_i^{required}|}.
$$

$L_i^{required}$는 해당 정책에 의해 요구되는 연결 집합, $L_i^{verified}$는 정확한 대상과 버전까지 확인된 연결 집합이다. 단위는 링크 개수, 결과는 0~1 또는 %다. 분모가 0이면 해당 지표는 적용 없음(NA)이지 100%가 아니다. 분모는 판정 뒤에 성공한 링크만 남기도록 수정하지 않는다. 이 지표는 본 연구의 정의이며 산업 실측 표준값이 아니다. 관계의 존재만으로 해당 시험이 충분하다고 볼 수 없으므로 강한 정책에는 원문 검사도 필요하다.

### 2.2 테스트 성공률 및 미실행·무효 구분

요구 시험 단위를 $q=(test\_id, test\_version, config, platform, seed, target\_version)$로 정의한다. 반복 시드가 요구되는 시뮬레이터에서는 시험 이름 하나가 아니라 요구된 시드별 검증 단위를 분모에 둔다.

$Q_i$를 사전 등록된 필수 시험 단위 집합으로, $P_i,F_i,E_i,S_i,U_i$를 각각 valid pass, valid fail, 오류, skip/waiver, 미관측/유효성 불명 단위 개수로 정의한다. 각 시험 단위에 최종적으로 한 범주를 적용한다. 모든 실행 시도 기록은 별도로 보존한다.

$$
N_i=|Q_i|=P_i+F_i+E_i+S_i+U_i
$$
$$
C_{test,i}=\frac{P_i+F_i}{N_i},\qquad
p_{executed,i}=\frac{P_i}{P_i+F_i},\qquad
p_{strict,i}=\frac{P_i}{N_i}.
$$

분모는 각각 필수 시험 개수, 유효한 결론을 낸 시험 개수, 전체 필수 시험 개수다. 모든 수는 시험 단위 개수이며 비율은 무차원이다. 0 분모는 NA/not found. 예외 승인된 skip은 PASS로 조작하지 말고 사유와 승인자를 별도 보존한다. 정책이 예외를 허용하면 PASS와 다른 waiver 경로를 적용한다. 다음 식은 강한 재검증 게이트의 제안이다.

$$
G_T=
\begin{cases}
0 & F_i>0\\
1 & P_i=N_i,\ N_i>0,\ \text{버전·환경·로그 검증 완료}\\
U & \text{그 밖의 경우}
\end{cases}
$$

복수 시도 중 마지막 성공만 취하지 않고 실행 시간과 종료 상태를 저장한다. 선택적 재실행이나 실패 허용 여부가 있으면 원 결과를 보존하고 어떤 규칙을 적용했는지 기록한다.

**실증 근거:** Gallaba, Macho, Pinzger, McIntosh (2018), *Noise and Heterogeneity in Historical Build Data*, ASE, pp.87–97. Travis CI 공개 프로젝트 1,276개, 약 370만 build job을 분석했다. 통과 빌드의 12%가 실패를 의도적으로 무시하도록 구성됐고, 프로젝트 평균 약 9% 빌드가 오해를 일으킬 수 있는 상태로 보고됐다. 실패 빌드 중 최소 44%에는 통과 job이 있었다. 서로 다른 분모이며, build-level 성공이 모든 시험의 성공이라는 가정을 반박한다. 채택 오류율이 12%라는 뜻은 아니다. https://rebels.cs.uwaterloo.ca/confpaper/2018/09/02/noise-and-heterogeneity-in-historical-build-data.html

GitHub의 보호 브랜치에서 required status check에 허용되는 결과와 제품의 실제 시험 성공 기준도 같지 않다. 플랫폼 문서상 성공 외에 skipped/neutral 상태가 허용되는 경우가 있다. 당시 어떤 검사 이름과 정책이 필수였는지 별도로 확인해야 한다. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches

### 2.3 릴리스 및 산출물 검증

GitHub Releases API는 태그, draft, prerelease, 공개 날짜 및 자산 정보를 제공한다. PR 병합과 릴리스 게시를 구분할 수 있는 관측 지점이다. https://docs.github.com/en/rest/releases/releases

SLSA v1.2의 build provenance는 산출물 subject digest, 빌더, 입력과 빌드 실행 관련 메타데이터의 출처를 표현한다. provenance의 존재는 소프트웨어가 요구사항을 만족하거나 결함이 없다는 증거가 아니다. https://slsa.dev/spec/v1.2/build-provenance

권고하는 증명 연결:

$$
G_R=G_{pub}\land G_{scope}\land G_{digest}\land G_{source}.
$$

각 $G$는 1, 0, U의 세 값이다. $G_{pub}$는 지정 범위 릴리스의 공개 여부, $G_{scope}$는 대상 기능·릴리스 범위 적합 여부, $G_{digest}$는 다운받거나 저장한 실제 바이트의 digest와 명시된 값 일치, $G_{source}$는 빌드 출처가 대상 commit 또는 검증된 통합 변경을 포함하는가이다. 한 항목이 불명이고 나머지가 참이면 전체는 U이다. 확인된 불일치가 하나라도 있으면 0. SHA-256 등 알고리즘 종류도 기록한다. Git commit ID와 산출물 digest를 같은 값이라고 가정하지 않는다.

릴리스 지연은 서로 다른 시간의 측정이다.

$$
\Delta_{merge}=t_{merge}-t_{submit},\quad
\Delta_{delivery}=t_{release}-t_{merge},\quad
\Delta_{lead}=\Delta_{merge}+\Delta_{delivery}.
$$

단위는 일(day) 또는 초; 사건시각은 동일한 기준으로 정규화한다. 릴리스가 관찰 종료까지 나오지 않으면 완료 지연의 0으로 처리하지 말고 미관측/우측 검열로 표시한다. 기간 내 완료된 사례만의 평균과 전체 제안의 채택률을 혼용하지 않는다.

Bernardo, da Costa, Kulesza (2018), *Studying the Impact of Adopting Continuous Integration on the Delivery Time of Pull Requests*, MSR, 162,653 PR, 87 GitHub 프로젝트, 5 언어 분석. 프로젝트의 51.3%에서 CI 도입 이후 PR 전달 시간이 더 짧았다. 모든 프로젝트에서 동일 효과를 보이지 않았다. 비교의 대상은 PR 전달 시간이지 승인 감사 정확도가 아니다. https://2018.msrconf.org/details/msr-2018-papers/30/Studying-the-Impact-of-Adopting-Continuous-Integration-on-the-Delivery-Time-of-Pull-R

### 2.4 독립 검토와 최종 수정본의 일치

**확립된 기준의 예:** NASA-STD-8739.8B의 IV&V는 적용 범위에서 기술적·관리적·재정적 독립성을 구분한다. 단순히 다른 사용자 이름을 가진 검토자 하나를 세는 것은 이 독립성 전체를 입증하지 않는다. https://swehb.nasa.gov/spaces/SITE/pages/119242809/NASA-STD-8739.8B

**다른 범위의 표준 예:** SLSA v1.2 source requirements의 Source L4는 신뢰된 두 사람의 검토 요구(작성/업로드 주체와 다른 검토자 등)를 정의하고 예외를 구체화한다. 이것은 소스 무결성 관련 요구이며 NASA의 IV&V 또는 실제 제품 기능 검증과 동일하지 않다. https://slsa.dev/spec/v1.2/source-requirements

GitHub의 PR review에는 submitted_at, commit_id, review state 등이 있다. 브랜치 보호는 새 커밋에 따라 이전 승인을 무효화하는 등의 설정을 제공한다. 현재 리뷰 상태가 아니라 해당 revision의 리뷰와 당시 적용된 규칙을 확인한다. https://docs.github.com/en/rest/pulls/reviews ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches

설계 제안: $H_i$를 해당 변경의 필수 승인자 집합이 아닌 실제 독립 조건을 충족하는 검토자 집합으로 둔다.

$$
H_i=\{a: a\ne author_i,\ authorized(a,h_i),\ independent(a,i,h_i),\ approved(a,v_i,t\le t_i)\}
$$
$$
G_I=\mathbf1[|H_i|\ge m_i].
$$

$|H_i|$는 사람 또는 정책에서 명시적으로 인정한 독립 주체의 개수, $m_i$는 해당 정책이 요구하는 최소 개수다. 동일 검토자의 중복 리뷰를 한 명으로 센다. 필수 정보가 불명이라서 인원 요건 충족 여부를 결정할 수 없으면 $G_I=U$로 확장한다. 정책의 권한자와 코드 작성자, 에이전트 운용자, 모델 및 프롬프트·실행 계통을 구분한다. 같은 에이전트가 스스로 생성한 코드와 스스로 낸 검토 결과를 독립 인간 승인 두 개로 세지 않는다. 복수 모델/복수 실행을 독립 인간 리뷰와 동치로 인정할 근거 및 필요한 최소 모델 개수: not found.

Zhang, Yu, Gousios, Rastogi (2023), *Pull Request Decisions Explained: An Empirical Overview*, IEEE Transactions on Software Engineering 49(2), 849–871. 11,230 저장소의 3,347,937 PR, 95 특징을 이용한 대규모 분석에서 제출자와 통합자의 동일인 여부가 중요한 관계를 보였다. 이는 병합 결정과의 통계적 연관성이지 독립 검토의 인과적 품질 개선량이나 거짓 채택률을 제공하는 것은 아니다. https://doi.org/10.1109/TSE.2022.3165056 ; https://research.tudelft.nl/en/publications/pull-request-decisions-explained-an-empirical-overview/

### 2.5 변경 영향과 증거의 현재 유효성

Rothermel, Harrold (1998), *Empirical Studies of a Safe Regression Test Selection Technique*, IEEE Transactions on Software Engineering. 안전한 회귀시험 선택은 해당 기법의 조건하에서 변경에 의해 결함을 드러낼 수 있는 기존 시험을 누락하지 않는 특성과 관련된다. 비용 절감은 프로그램·시험군·변경에 따라 달라지며 새 결함을 발견할 시험이 원래 존재하지 않을 때의 안전 보증까지 의미하지 않는다. https://digitalcommons.unl.edu/csearticles/11/

다음은 요구사항·코드·검증·환경에 적용하는 보수적 영향 판정의 설계안이다. 그래프 $G=(N,L)$의 간선은 의존하는 노드에서 선행 의존성으로 향한다. $Dep(e)$를 증거 $e$가 의존하는 선행 노드의 전이 폐쇄, $\Delta$를 새 버전에서 내용·의미·정책이 변경된 노드 집합으로 정의한다.

$$
Stale(e)=\mathbf1[Dep(e)\cap\Delta\ne\varnothing].
$$

의존관계 불완전, 외부 패키지·환경 정보 불명, 정책 변경의 영향 범위 미확인에서는 0 대신 U를 부여한다. 선택 재검증 집합은 다음과 같다.

$$
S(\Delta)=\{q\in Q: Dep(q)\cap\Delta\ne\varnothing\ \lor\ Dep(q)\text{가 불명}\}\cup Q_{mandatory}.
$$

$Q$는 시험 단위 집합, $Q_{mandatory}$는 적용 정책상 항상 요구되는 시험. 선택률 $|S|/|Q|$와 전체 대비 실제 검사 시간은 다른 지표다. $S$의 단위는 시험 수이며 비율 0~1이다. 기법에 필요한 안전 가정이 확인되지 않으면 더 넓게 또는 전체를 다시 실행한다. NASA 회귀시험 기준과 선택 회귀시험의 연구를 참고한 제안이다. https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting ; https://digitalcommons.unl.edu/csearticles/11/

근거 연령을 기록할 수 있다.

$$
Age_e(t)=\frac{t-t_{verified}(e)}{86400}
$$

시간 단위가 초일 때 결과는 일(day)이다. 연령은 정렬·정책 관리의 참고값이지 기술 유효성 자체가 아니다. 최근 실행 시험도 다른 commit이면 현재 변경을 증명하지 못할 수 있고, 오래된 결정 원문도 당시 역사적 사실을 증명할 수 있다. 공통 최적 만료 일수: not found.

**중요:** G의 의존 그래프 전체가 정확하다는 것을 증명하지 못했다면 변경 없음 판정의 근거도 기록한다. 누락된 간선 때문에 stale을 valid로 잘못 판정하는 사례를 별도 장애 유형으로 삼는다.

### 2.6 결측 증거와 세 값의 논리

공개 서비스의 보존 정책 자체가 결측의 이유가 될 수 있다. GitHub Actions 조직 보존 기간 문서에서 로그와 artifacts의 기본 90일, 공개 저장소 1–90일, 비공개 저장소 1–400일 범위를 확인할 수 있다. 이는 플랫폼 정책 범위이며 모든 실제 과거 실행 기록의 보유 기간이라는 뜻은 아니다. https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization

결측 원인 코드(제안): never_recorded, expired, inaccessible, wrong_revision, incomplete, conflicting, unverifiable, not_required, not_yet_observable. not_required와 unknown을 같은 것으로 취급하지 않는다. 출처가 나중에 회복될 때에는 판정을 소급 수정하는 대신 재감사 사건을 추가한다.

여러 게이트의 결합:

$$
G_1\land\cdots\land G_m=
\begin{cases}
0&\exists j:G_j=0\\
1&\forall j:G_j=1\\
U&\text{그 밖}
\end{cases}
$$

$G_j$는 사전 정의된 필수 조건의 참/거짓/불명, $m$은 조건 개수. 공통 적용 예시는 다음과 같다.

$$
V_i(t)=G_{policy}\land G_{trace}\land G_T\land G_I\land G_{fresh}\land G_{prov}\land G_R^{(required)}.
$$

릴리스가 필수인 재사용 범위에서만 $G_R$을 포함한다. 이 식은 **현재 재사용 자격**의 설계안이며 역사적 D를 다시 쓰지 않는다. 이미 권한자가 승인한 D=A에 T=U가 나와도 D를 R로 바꾸는 것이 아니라 V=U를 만든다. 반대로 D=R인데 시험이 성공했다고 A로 바꾸지 않는다.

결측을 제외하거나 강제로 음성 처리하면 오해를 부를 수 있어 미확정 결과의 처리와 분모를 공개해야 한다. 진단 정확도 연구 분야의 유사 참고는 Bossuyt 외의 STARD 2015와 Cohen 외 (2016), *STARD 2015 guidelines for reporting diagnostic accuracy studies: explanation and elaboration*, BMJ Open, https://doi.org/10.1136/bmjopen-2016-012799 이다. 이 지침은 소프트웨어 채택 감사에 대한 직접 표준이 아니므로 결측·미확정 보고 방식만 차용한다.

### 2.7 통계적 예측은 별도 옵션

병합이나 채택 후보를 정렬하는 용도로 로지스틱 형태를 검토할 수 있다.

$$
\log\frac{\pi_i}{1-\pi_i}=\alpha+u_{p(i)}+\boldsymbol\beta^\top\mathbf x_i.
$$

$\pi_i$는 명시된 목표 사건의 확률(무차원), $\alpha$는 절편, $u_{p(i)}$는 프로젝트별 효과, $\mathbf x_i$는 해당 시각에 관측된 특징, $\beta$는 그 특징의 회귀계수다. 프로젝트 간 차이를 고려하는 분석의 관련 선례는 Zhang 외 TSE (2023)이다. https://doi.org/10.1109/TSE.2022.3165056

그러나 모델의 목표가 merged라면 $\pi_i$는 merged의 추정치이지 adopted일 확률이 아니다. 채택을 목표로 하려면 별도 권한 결정 gold가 필요하다. 현재 이 문제에 직접 적용 가능한 독립 검증된 $\beta$ 값, 계수 신뢰구간, 보편적인 테스트·릴리스·리뷰 가중치: not found. 따라서 첫 구현은 점수 합산으로 D를 확정하지 않는다.

## 3. (c) 공개 실증 수치와 이전 가능성

아래 수치는 서로 다른 모집단, 관측 단위 및 사건에 대한 결과이다. 합쳐서 단일 거짓 채택률을 만들 수 없다.

| 연구 / 저자·연도·학술지 | 보고된 수치와 분모 | 조건 및 해석 | 원 출처 URL |
|---|---|---|---|
| Gousios, Pinzger, van Deursen (2014), ICSE, *An Exploratory Study of the Pull-Based Software Development Model* | GitHub 291 프로젝트 연구. 수작업 분석 350건의 미병합으로 분류된 PR에서 적어도 약 19%는 실제 병합; 약 15%에서 종료 이유를 확인하기 어려웠음 | 이 수치는 미병합으로 보인 표본에 대한 분율. 병합 검출 누락이며 전체 PR의 false adoption rate가 아님. 당시 GitHub 기록과 휴리스틱에 종속 | https://gousios.org/pub/exploration-pullreqs.pdf ; https://doi.org/10.1145/2568225.2568260 |
| Kalliamvakou 외 (2014), MSR, *The Promises and Perils of Mining GitHub* | 무작위 표본 434 프로젝트: PR의 약 37% GitHub상 병합, 추가 약 42% 휴리스틱상 병합. PR 활동 중심 297 프로젝트: 65%+19%. 약 1,000 프로젝트 표본: 58%+24% | 퍼센트의 분모는 각 표본 내 PR이며 프로젝트 수가 아님. 추가 검출량 약 19–42%p. 휴리스틱 참값을 독립 판정으로 전부 보증하지 않음. 반올림으로 합계 차이 가능 | https://gousios.org/pub/promises-perils-github.pdf ; https://doi.org/10.1145/2597073.2597074 |
| Gallaba, Macho, Pinzger, McIntosh (2018), ASE | 1,276 OSS 프로젝트, 370만 job 규모. 통과 빌드의 12% 실패 무시, 프로젝트 평균 약 9% 오해 가능 빌드, 실패 빌드 중 최소 44% 일부 job 통과 | Travis CI 및 당시 빌드 설정의 연구. job·build·프로젝트 분모 구분. 다른 CI 제품 또는 오늘날 프로젝트로 자동 이전 금지 | https://rebels.cs.uwaterloo.ca/confpaper/2018/09/02/noise-and-heterogeneity-in-historical-build-data.html |
| Bernardo, da Costa, Kulesza (2018), MSR | 162,653 PR, 87 프로젝트, 5 언어; 프로젝트 중 51.3% 전달 시간 단축 | CI 도입과 전달 시간 비교. 모든 프로젝트에서 개선된 것이 아니며 결정 정확도와 무관 | https://2018.msrconf.org/details/msr-2018-papers/30/Studying-the-Impact-of-Adopting-Continuous-Integration-on-the-Delivery-Time-of-Pull-R |
| Zhang, Yu, Gousios, Rastogi (2023), IEEE TSE | 3,347,937 PR, 11,230 저장소, 95 특징 | PR 결정의 설명적 관계. 동일인 제출/통합 특징 등. 독립 검토가 거짓 채택을 몇 % 줄이는지는 not found | https://doi.org/10.1109/TSE.2022.3165056 ; https://zenodo.org/records/4837135 |
| Buchgeher, Schöberl, Geist, Dorninger, Haindl, Weinreich (2023), IEEE Access 11, 63725–63740, *Architecture Decision Records in Open-Source Projects: An Exploratory Study* | 921 공개 저장소, ADR 사용 저장소 중 대략 절반이 1–5개 ADR | ADR 보급·수량이며 판단의 정확도 또는 작성자 독립성의 측정은 아님 | https://doi.org/10.1109/ACCESS.2023.3287654 ; https://github.com/software-competence-center-hagenberg/ADR-Study-Dataset |
| Santana Junior 외 (2026), ICSA, *Architecture Decision Records: Adoption, Impact, and Developer Engagement in Open Source* | 921 저장소, ADR 5,800건 중 3,674건(약 63%)이 Accepted 또는 동등 상태로 처음 기록 | 상태 분포; 근거 없이 승인했다는 비율이 아님. 확인한 것은 공식 학회 초록/서지 범위 | https://conf.researchr.org/details/icsa-2026/icsa-2026-papers/34/Architecture-Decision-Records-Adoption-Impact-and-Developer-Engagement-in-Open-Sou ; https://doi.org/10.1109/ICSA66085.2026.00040 |
| Li, Zhang, Hassan (2026), MSR Mining Challenge, AIDev | 논문 버전 932,791 agentic PR, 116,211 저장소, 72,189 개발자; 상세 하위집합 33,596 PR, 2,807 저장소 | 에이전트 추정 기준·수집 시각·하위집합 선정에 종속. 권한자의 채택/거절을 독립 판정한 자료는 아님 | https://arxiv.org/abs/2602.09185 ; https://2026.msrconf.org/track/msr-2026-Mining-Challenge ; https://huggingface.co/datasets/hao-li/AIDev |
| OpenAI (2024), SWE-bench Verified; OpenAI (2026), 후속 기술 보고 | 기존 1,699 문제에서 인간 검토를 거친 500 문제. 후속 검토의 선택된 138개 난제(500 중 27.6%)에서 59.4%가 명세/시험의 중대한 문제를 보임 | 선택된 난제 하위집단에 대한 값이지 전체 500개/실제 개발 프로젝트에 적용할 비율이 아님. 시험 품질 검증의 참고이며 채택 라벨 데이터는 아님 | https://openai.com/index/introducing-swe-bench-verified/ ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ |

### 3.1 PR 병합 기록 오류의 의미

Gousios 외와 Kalliamvakou 외는 GitHub의 recorded merged 상태에만 의존하지 않고 실제 대상 브랜치의 commit 관계, commit 메시지, 토론 등으로 간접 병합 여부를 보완했다. 데이터와 방법은 https://github.com/gousiosg/pullreqs 에서 공개한다. 해시 동일성, cherry-pick/patch 동등성, 수동 통합과 메시지 추정의 신뢰도를 분리해야 한다. 단순 메시지나 PR 번호 언급은 확정된 포함 관계와 동치가 아니다. 코드 통합이 있었다고 조직적 채택에 충분하다고도 볼 수 없다. https://gousios.org/pub/exploration-pullreqs.pdf ; https://gousios.org/pub/promises-perils-github.pdf

세 표본의 19–42%p는 기록 병합에서 추가로 탐지된 비율 범위다. 오늘날 제품·에이전트 환경에서 직접 같은 값을 사용할 근거: not found.

### 3.2 직접 이전 가능한 것과 그렇지 않은 것

| 항목 | 이전 가능성 |
|---|---|
| 식별자·버전·시간·출처 추적과 증거 분리 | 원칙으로 이전 권고. 정책과 실제 시스템의 연결은 구현 필요 |
| 회귀시험 영향 분석 | 의존 그래프의 완전성과 선택 기법의 안전 조건을 확인한 뒤 이전 |
| 12%, 9%, 44% 빌드 관련 수치 | 역사적 Travis CI 표본의 위험 사례. 우리 CI 보정 계수로 이전하지 않음 |
| 19–42%p 추가 병합 추정 | 역사적 PR 기록 오류에 대한 경고. 현재 API/merge 방식/브랜치 정책에 맞춰 다시 계측 |
| 63% ADR Accepted 초기 상태 | 기술 결정 기록 작성 관행. 채택의 정확도 또는 감사 신뢰도로 변환 불가 |
| 시험 통과·독립성·릴리스 조합에 따른 false adoption rate | 직접적인 공개 검증값 not found |
| 적정 독립 감사자 수, 신뢰도 가중치, κ 기준 또는 근거 만료 기간의 범용 최적값 | not found. 조직별 위험/정책으로 설정 후 실험 필요 |

이전 판정의 근거는 각 항목의 원 논문/표준을 위 표와 2절에서 확인할 수 있다. 과거 데이터는 표본·판정 규칙·수집 기간을 고정한 비교의 참고이며 현재 제품의 성능 수치가 아니다.

## 4. (d) 공개 검증 자료와 판정된 실사례

### 4.1 자료원별 적합성

| 자료 | 관측 가능 내용 | 접근·재사용 조건 | 주요 한계 |
|---|---|---|---|
| Python PEP 공식 문서 및 Steering Council 공지 | 제안 ID, 저자, 권한 있는 채택/거절, 날짜, 변경 기록, 조건, 구현/릴리스 연결 후보 | 공개 웹, PEP 1의 저작권 절은 CC0/public domain 규칙을 설명; 각 PEP 조건 확인. CPython 코드는 LICENSE 적용. https://peps.python.org/pep-0001/ ; https://peps.python.org/api/ ; https://github.com/python/cpython/blob/v3.14.0/LICENSE | 과거 시점의 정확한 버전은 Git 이력으로 재구성해야 함; 일부 비공개 의논·시험 로그·승인자의 완전한 독립성 자료 not found |
| Gousios 외 PR 분석 자료 | 병합 방식, 종료 시각, PR 메타데이터와 휴리스틱, 원 논문의 수작업 분류 350건 | 공개 연구 코드, 저장소 BSD-2-Clause 표시. 실제 외부 원천 데이터 조건 별도. https://github.com/gousiosg/pullreqs | 조사 시 열람한 저장소에서 350건 각각의 수작업 gold, 복수 판정자 원 라벨 및 결정 링크를 모두 갖춘 파일 not found |
| Zhang 외 Zenodo 데이터 | PR 결정 설명용 CSV/SQL, 공개된 특징 | 공개 다운로드, 기록 https://zenodo.org/records/4837135 ; 이번에 명확한 데이터 라이선스 표시 not found. 이용 전 원 프로젝트 조건 확인 | 약 1.9GB CSV/2GB SQL 규모의 배포 자료; 수작업 결정 감사 gold 아님 |
| ADR-Study-Dataset | 공개 ADR 저장소 및 메타데이터 | https://github.com/software-competence-center-hagenberg/ADR-Study-Dataset ; 실제 ADR 내용 및 프로젝트별 라이선스 따로 확인 | 메타데이터 중심, 원 ADR 내용 전체나 독립 판정·시험·릴리스 근거 일체가 아님 |
| AIDev | 에이전트 PR, PR 메타데이터 및 상세 하위집합 | https://huggingface.co/datasets/hao-li/AIDev ; https://doi.org/10.5281/zenodo.16899501 ; 데이터 설명의 원 저장소 라이선스 존중 조건 | 봇 계정/작성자/표식 등에 의한 에이전트 식별, 일부 대규모 diff 누락 가능, 조직 채택 라벨·독립 감사 gold not found. v5 데이터 카드(2026-03-31) 규모는 7,685,281 PR, 961,168 저장소, 393,349 개발자, 6 에이전트로 논문판과 다름. 버전을 섞지 않음 |
| SWE-bench Verified | 역사적 해결 이슈, 패치, 기존 시험/실패→성공 시험, 인간의 문제 적합성 검토 | https://openai.com/index/introducing-swe-bench-verified/ ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ ; 연결된 공개 데이터·프로젝트별 라이선스 | 원 문제를 해결한 패치의 검증에 적합. 승인자의 독립성, 릴리스 및 거절 사례를 갖춘 채택 gold는 아님. 후속 보고의 테스트/명세 결함과 오염 경고 고려 |

모든 필요조건(독립적으로 adjudicated된 A/R/U, 당시 결정일, 시험 실행 원본, 정확한 변경 버전, 독립 검토, 릴리스 digest, 미발견 근거의 처리)을 동시에 만족하는 공개 데이터셋: **not found**. 가장 가까운 자료의 서로 다른 장점을 활용할 수 있지만 동일 과제의 완전 검증으로 대체하지 않는다.

### 4.2 직접 권한 판정이 있는 공개 소표본

공식 Python Steering Council이 실제 제안을 채택·거절한 기록을 gold의 대리 기준으로 사용한다. PEP 1의 권한 및 절차는 공식 문서에 나온다. https://peps.python.org/pep-0001/ . 위원회의 실제 결정은 합의/검토를 거친 공식 adjudication에 해당하지만 본 연구의 두 명 독립 감사자 판정 gold는 아니다.

표본 선정: A와 R을 모두 포함하도록 목적 표집했다. 앞 네 건을 규칙 설명에, 나중 두 건을 시간 순서의 보류 사례(held-out demonstration)에 사용한다. 같은 조사에서 전체 출처를 읽었으므로 엄격한 사전등록·맹검 외부 검증으로 주장하지 않는다.

| ID / 제안 | 기록된 결정 일자 / gold | 해당 결정 근거 | 지원 산출물·조건 및 한계 |
|---|---|---|---|
| PEP 649, Larry Hastings, Deferred Evaluation of Annotations | 2023-05-08, A. 공식 PEP Resolution 표기. 공지 페이지 표시 5월 9일 00:22; 정확한 UTC 차이 확인 not found | https://peps.python.org/pep-0649/ ; https://discuss.python.org/t/pep-649-deferred-evaluation-of-annotations-tentatively-accepted/21331/43 | 당시 3.13 대상 승인 공지. 공식 Python 3.14 공개 2025-10-07. https://www.python.org/downloads/release/python-3140/ ; 결정 시 CI 원본 not found |
| PEP 703, Sam Gross, Making the Global Interpreter Lock Optional in CPython | 2023-10-24, A(조건부·단계적) | https://peps.python.org/pep-0703/ ; https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075 | 성과에 따른 단계화/철회 가능성; 3.13 실험적 free-threading, 2024-10-07 공개. https://www.python.org/downloads/release/python-3130/ ; https://docs.python.org/3.13/whatsnew/3.13.html ; 당시 필수 시험 전체의 검증 가능한 로그 not found |
| PEP 712, Joshua Cannon, Adding a Converter Parameter to dataclasses.field | 2024-06-06, R(공개 거절 공지일) | https://peps.python.org/pep-0712/ ; https://discuss.python.org/t/pep-712-adding-a-converter-parameter-to-dataclasses-field/26126?page=5 | PEP에 참조 구현 내용이 존재하나 거절. 비공개 의결일과 결정 당시 시험 기록 not found |
| PEP 736, Joshua Bambrick, Chris Angelico, Shorthand Syntax for Keyword Arguments at Invocation | 2025-03-13, R | https://peps.python.org/pep-0736/ ; https://discuss.python.org/t/pep-736-shorthand-syntax-for-keyword-arguments-at-invocation/43432/222 | 구현 제안과 논의가 있어도 언어 복잡도 등 이유로 거절. 결정 대상 revision의 전체 시험 로그 not found |
| PEP 769, Facundo Batista, Add a Default Keyword Argument to attrgetter and itemgetter | 2025-03-14, R (보류 검증 사례 H1) | https://peps.python.org/pep-0769/ ; https://discuss.python.org/t/pep-769-add-a-default-keyword-argument-to-attrgetter-and-itemgetter/76419?page=2 | 필요성/동기의 부족이 거절 근거. 나중의 추가 조사 결과는 결정 시점 증거에서 제외. 당시 시험 로그 not found |
| PEP 750, Jim Baker, Guido van Rossum, Paul Everitt, Koudai Aono, Lysandros Nikolaou, Dave Peck, Template Strings | 2025-04-10, A (보류 검증 사례 H2) | https://peps.python.org/pep-0750/ ; https://discuss.python.org/t/pep750-template-strings-new-updates/71594/130 | 위원회가 요청한 변경과 문서 PR 연결 https://github.com/python/peps/pull/4351 ; 3.14 2025-10-07 공개 https://www.python.org/downloads/release/python-3140/ ; 당시 전체 테스트 원본 not found |

이 표의 릴리스 일자는 나중의 별도 상태 증거다. 2023년 판정을 복원할 때 2025년 릴리스를 근거로 사용하지 않았다. R은 해당 공식 제안의 거절이지 모든 포크/실험에서 구현이 부재함을 의미하지 않는다. 위원회 원문의 날짜를 UTC로 정확히 표준화할 자료가 부족한 행은 날짜 단위만 사용한다. 전체 샘플에 대해 실제 릴리스 자산의 digest 대조와 당시 조직적 독립성 확인: not found.

PEP 텍스트는 각 문서의 저작권 조건에 따라 사용하며 원문 전체를 복제할 필요 없이 URL·결정 요약·날짜를 수집한다. 공개 포럼 게시글은 PEP 코드/문서 라이선스와 자동으로 같지 않다. 포럼 이용 조건은 https://discuss.python.org/tos 참고. CPython 코드 이용 조건은 https://github.com/python/cpython/blob/v3.14.0/LICENSE .

### 4.3 에이전트 프로젝트로 확장하는 자료 설계

PEP 소표본은 권한자의 결정 복원에 유용하지만 에이전트 코드 채택 감사의 전체 모집단을 대변하지 않는다. AIDev는 에이전트 변화의 공개 프레임을 제공하므로 아래의 제안대로 두 연구를 결합하되 gold 생성이 별도 필요하다. https://huggingface.co/datasets/hao-li/AIDev ; https://arxiv.org/abs/2602.09185

1. 공개 에이전트 PR 및 실제 자체 변경 기록을 시간·프로젝트·에이전트·변경 위험도·관측된 결과에 따라 층화한다. 누락 또는 실패 사례도 의도적으로 포함한다.
2. 당시 정책, 변경 버전, 공식 결정자 원문, 릴리스와 로그의 불변 식별자를 수집한다.
3. 두 감사자가 서로 결과를 보지 않고 동일 시점의 자료로 판정한다. 실제 의사결정의 기록과 추론 결과를 구분한다.
4. 독립 제3자가 불일치를 해결하며 원래 두 판정도 보존한다. 결과를 기준으로 검토 규칙을 수정한 뒤 같은 자료를 다시 외부 성능으로 평가하지 않는다.
5. 접근 조건 및 결측 사유를 공개한다. 공개할 수 없는 소스는 비공개 원본에 대한 검증 가능한 참조만 두며, 비공개 데이터에 대해 외부 재현이 완료됐다고 주장하지 않는다.

독립 감사가 실제 수행된 에이전트 채택 판정 데이터, 검토 비용/건, 판정일자별 오류율: not found.

## 5. (e) 재현 가능한 비교 — FAR, 판정 일치도, 보류 사례

### 5.1 비교 대상과 성능 정의

Gold $Y_i\in\{A,R,D,U\}$는 권한자 기록 또는 사전 정의한 독립 판정 절차에서 나온 값이다. 예측 $\hat Y_i$는 복원 도구 또는 감사자의 결과다. 직접 복원과 간접 추론을 별도 평가한다. 본 소표본에는 gold A/R만 있다.

거짓 채택률은 용어 혼동을 막기 위해 두 분모를 모두 보고한다.

$$
TP=\sum_i\mathbf1[Y_i=A,\hat Y_i=A],\quad
FP=\sum_i\mathbf1[Y_i=R,\hat Y_i=A].
$$
$$
TN=\sum_i\mathbf1[Y_i=R,\hat Y_i=R],\quad
FN_R=\sum_i\mathbf1[Y_i=A,\hat Y_i=R].
$$

$U_A=\sum_i\mathbf1[Y_i=A,\hat Y_i=U]$, $U_R=\sum_i\mathbf1[Y_i=R,\hat Y_i=U]$로 abstention을 구분한다. 모든 수는 결정 사건 개수이다.

$$
FAR_{adopt}=\frac{FP}{TP+FP},\quad
FPR=\frac{FP}{|\{i:Y_i=R\}|},\quad
Recall_A=\frac{TP}{|\{i:Y_i=A\}|}.
$$
$$
Coverage=\frac{|\{i:\hat Y_i\ne U\}|}{N}.
$$

여기서 FAR은 채택이라고 내놓은 판정 중 실제 R 비율, FPR은 실제 거절 사례 중 채택으로 잘못 판정한 비율이다. gold D가 있으면 D를 별도 집계하고 '지정 시점에 채택이 아님' 이진 과제에서만 사전에 R과 D의 합집합으로 분모를 정의한다. U는 R이 아니다. Recall 분모에는 gold A에 대해 abstain한 사례도 포함한다. 모든 비율은 0~1 또는 %이고 분모 0이면 NA/not found. 이 정의는 본 연구의 과제에 맞춘 분류 측정 정의다. 진단 연구의 미확정 결과 및 분모 보고 참고: https://doi.org/10.1136/bmjopen-2016-012799

Gold 자체가 결측이면 알려진 음성·양성과 분리한다. $n_{\hat A}$는 전체 채택 예측 수, $u_{\hat A}$는 그중 gold 미확정 수, $f_{\hat A}$는 확인된 잘못된 채택 수라 하면 극단 가정 경계:

$$
FAR_{min}=\frac{f_{\hat A}}{n_{\hat A}},\qquad
FAR_{max}=\frac{f_{\hat A}+u_{\hat A}}{n_{\hat A}}.
$$

이는 미확정 값이 전부 맞음/전부 틀림이라는 두 극단에서 얻은 산술적 경계이다. 무작위 결측을 가정하지 않는다. gold D는 정의한 과제에 따라 별도로 집계한다. 미확정 사례 제외로 FAR을 인위적으로 낮출 수 없도록 경계와 관측률을 같이 보고한다.

### 5.2 기준 방법과 제안 방법

| 방법 | 판정 규칙 | 의미 |
|---|---|---|
| B0 약한 기준 | 공개된 제안·문서 존재 또는 등록을 채택으로 간주 | 문서 존재를 adoption으로 사용하는 오류를 드러내는 대조군. 실제 내부 제품의 규칙이라고 주장하지 않음 |
| B1 강한 기준 | 현재 메타데이터 Accepted/Final → A, Rejected → R, 나머지 → U | 명시적 상태를 사용하지만 시간·권한·버전·출처를 보지 않는 단순 상태 추출. PEP 1의 실제 상태 개념 참고 https://peps.python.org/pep-0001/ |
| P1 권한·시각·범위 복원 | 해당 시점의 공식 결정자 원문이 A/R/D를 명시하며 대상·범위·권한 일치하면 그대로 복원, 없으면 U | 본 보고서의 역사적 D 복원 규칙 |
| P2 현재 자격 감사 | P1과 2절의 필수 시험/독립성/릴리스/최신성/출처 게이트 조합 | 역사적 D와 별도 V 값으로 산출 |

B0, B1은 비교를 위해 정의한 기준이다. 테스트 통과를 채택으로 간주하는 추가 기준 B2도 실제 연구에서 포함해야 하지만 여섯 PEP의 결정 시점 시험 원본을 확보하지 못했으므로 이번 B2 수치: not found.

### 5.3 공식 기록으로부터 계산한 소표본 결과

| ID | 분할 | Gold | B0 | B1 | P1 | P2 현재 검증 자격 |
|---|---|---|---|---|---|---|
| 649 | 설명/개발 | A | A | A | A | U |
| 703 | 설명/개발 | A | A | A | A | U |
| 712 | 설명/개발 | R | A | R | R | 해당 채택 범위에서는 미승인 |
| 736 | 설명/개발 | R | A | R | R | 해당 채택 범위에서는 미승인 |
| 769 | 보류 H1 | R | A | R | R | 해당 채택 범위에서는 미승인 |
| 750 | 보류 H2 | A | A | A | A | U |

근거 URL은 4.2 각 행의 공식 문서·위원회 결정을 참조한다. 다시 읽을 수 있도록 아래 재현 코드에 개별 URL도 포함했다. P2의 U는 실제 불량을 의미하지 않고 이 감사에서 요구한 상세 증거가 미확보라는 뜻이다.

| 분할 | 방법 | TP | FP | TN | FN_R | U | FAR | FPR | Recall A | Coverage |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 앞 4건 | B0 | 2 | 2 | 0 | 0 | 0 | 2/4=50% | 2/2=100% | 2/2=100% | 4/4 |
| 앞 4건 | B1/P1 각각 | 2 | 0 | 2 | 0 | 0 | 0/2=0% | 0/2=0% | 2/2=100% | 4/4 |
| 보류 2건 | B0 | 1 | 1 | 0 | 0 | 0 | 1/2=50% | 1/1=100% | 1/1=100% | 2/2 |
| 보류 2건 | B1/P1 각각 | 1 | 0 | 1 | 0 | 0 | 0/1=0% | 0/1=0% | 1/1=100% | 2/2 |
| 전체 6건 | B0 | 3 | 3 | 0 | 0 | 0 | 3/6=50% | 3/3=100% | 3/3=100% | 6/6 |
| 전체 6건 | B1/P1 각각 | 3 | 0 | 3 | 0 | 0 | 0/3=0% | 0/3=0% | 3/3=100% | 6/6 |

이는 직접 판정 원문을 근거로 복원한 계산이며 같은 공식 기록이 gold와 P1 입력이므로 독립적인 예측 검증이 아니다. 특히 강한 기준 B1과 P1의 FAR가 동일하다. 이 결과에서 P1의 정량 우월성을 주장할 수 없다. P1이 추가하는 가치는 당시 권한·시각·범위·원문 근거를 보존하는 감사 가능성이다. 자료 수가 작은 목적 표본이어서 50% 또는 0%를 내부 프로젝트의 모집단 오류율로 사용하면 안 된다.

**보류 사례의 실패 조건:** H1(Pep 769)의 실제 결론은 R이다. 제안 등록이나 구현 가능성만을 근거로 A라고 판정한다면 P1 실패다. H2(PEP 750)의 실제 결론은 2025-04-10 A이고, 2025-10-07의 릴리스를 봐야만 A라고 판정하는 것은 시간 정의 위반이다. https://discuss.python.org/t/pep-769-add-a-default-keyword-argument-to-attrgetter-and-itemgetter/76419?page=2 ; https://discuss.python.org/t/pep750-template-strings-new-updates/71594/130 ; https://www.python.org/downloads/release/python-3140/

**결측 공격 예시:** H1의 공식 결정 원문과 현 상태 헤더를 모두 가린다. 이 경우 P1의 H1 출력은 U이고 나머지 5건은 유지된다. Coverage는 5/6, 확인된 FAR은 0/3, gold R에 대한 U는 1건이다. 이 결측을 숨겨 정확도를 100%라고 발표하지 않는다. 이 조작은 실제 로그가 손실됐다고 관측한 결과가 아니라 규칙을 테스트하기 위한 인위적 masking fixture이다.

**별도 반례:** PEP 563 같은 이후 대체/철회 사례에서 현재 status만 읽는 B1은 과거 승인 사실을 제대로 나타내지 못할 가능성이 있다. 이 보고서는 해당 사례의 독립 시간별 전체 이력을 별도 채점하지 않았으므로 B1의 실제 오류 건수는 not found. https://peps.python.org/pep-0563/

### 5.4 독립 감사자 일치도

Cohen (1960), *A Coefficient of Agreement for Nominal Scales*, Educational and Psychological Measurement 20, 37–46. 두 판정자의 명목 범주 일치도 지표의 근거이다. https://doi.org/10.1177/001316446002000104

두 독립 판정자 $j=1,2$가 동일한 $n$건을 각자 판정하고, 클래스 $c$는 A/R/D/U 중 적용 범위로 정의한다. 실제로 응답하지 못한 rating은 U라는 감사 결론과 구분한다. $n_{cd}$는 평가자 1이 $c$, 평가자 2가 $d$로 판정한 건수다.

$$
p_o=\frac{\sum_c n_{cc}}{n},\quad
p_e=\sum_c\frac{n_{c\cdot}}{n}\frac{n_{\cdot c}}{n},\quad
\kappa=\frac{p_o-p_e}{1-p_e}.
$$

$n,n_{cd}$의 단위는 결정 건수; $p_o,p_e,\kappa$는 무차원이다. $p_e=1$이면 κ 계산 불능, NA. 원래의 판정표와 원시 일치율을 같이 남긴다. 동일 범주가 대부분인 표본은 우연 일치 보정의 영향이 크므로 단일 κ만으로 방법의 적합성을 결론짓지 않는다. 정성적 코딩의 적용 논의: McDonald, Schoenebeck, Forte (2019), *Reliability and Inter-rater Reliability in Qualitative Research: Norms and Guidelines for CSCW and HCI Practice*, PACM HCI. https://doi.org/10.1145/3359174

본 조사에서 동일한 여섯 기록을 실제 독립 인간 감사자 두 명이 각각 판정한 자료: **not found**. P1과 B0의 일치도를 inter-reviewer agreement라고 이름 붙이지 않는다.

공식 계산의 테스트 벡터(인공 자료이며 실측 아님):

| 인공 평가자 | 649 | 703 | 712 | 736 | 769 | 750 |
|---|---|---|---|---|---|---|
| Rater 1 | A | A | R | R | R | A |
| Rater 2 | A | A | R | R | U | A |

$p_o=5/6$, $p_e=(3\cdot3+3\cdot2+0\cdot1)/36=15/36$, $\kappa=5/7\approx0.7143$. 이 계산은 평가자 일치도 구현 검사용 fixture이고 실제 인간 간 일치율이 아니다. 제안 방법에서 U까지 포함한 판정표를 반드시 보고한다.

실제 실험은 B0/B1/P1을 동일한 사례에 적용하고, 각 방법의 근거 패킷을 서로 독립된 감사자가 블라인드로 평가하게 해야 한다. 방법 간 오염을 줄이려면 사례 순서·방법 순서를 무작위 또는 균형화하고, 두 평가자 기록이 제출되기 전 제3자 조정을 하지 않는다. 합의 gold 생성과 원시 독립 판정을 분리한다. 독립 판정자 비용, 평가 시간, κ의 실측값: not found.

### 5.5 불확실성과 비교 단위

Brown, Cai, DasGupta (2001), *Interval Estimation for a Binomial Proportion*, Statistical Science 16(2), 101–133, https://doi.org/10.1214/ss/1009213286 . 이항 비율 구간의 대표적 연구. 독립 동일분포 관측이라는 가정이 합당한 경우 Wilson 구간:

$$
\frac{\hat p+\frac{z^2}{2n}\ \pm\
z\sqrt{\frac{\hat p(1-\hat p)}{n}+\frac{z^2}{4n^2}}}
{1+\frac{z^2}{n}}.
$$

$\hat p=x/n$, $x$는 오류 수, $n$은 해당 비율의 분모 건수, $z$는 표준정규 임계값(95% 양측이면 약 1.96). 구간은 비율 단위. 계산 예로 0/3의 Wilson 95% 구간은 약 0–56.2%, 3/6은 약 18.8–81.2%다. 이 표본은 목적 표집이고 동일 Python 프로젝트로 묶여 있기 때문에 모집단에 대한 유효한 신뢰구간으로 사용하지 않는다. 계산 예일 뿐이다. 같은 프로젝트·요구사항·변경이 여러 행으로 반복되면 독립성 가정이 깨질 수 있으므로 실제 설계에서는 프로젝트/변경군 단위의 재표집이나 독립 표본 프레임을 사용한다.

쌍체 이진 성공 비교에서 McNemar (1947), *Note on the Sampling Error of the Difference Between Correlated Proportions or Percentages*, Psychometrika, https://doi.org/10.1007/BF02295996 . 동일 사례에서 기준만 오답인 건수 $b$, 제안만 오답인 건수 $c$를 세면 귀무가설하에서 불일치 $b+c$에 대해 1/2 확률의 이항 비교를 한다.

$$
p_{exact}=\min\left(1,\;2\sum_{j=0}^{\min(b,c)}\binom{b+c}{j}2^{-(b+c)}\right).
$$

각 변수의 단위는 결정 수, $p$는 무차원. B0와 P1의 전체 여섯 공식 기록에서 잘못된 분류 $b=3,c=0$이라 계산 예의 양측 $p=0.25$다. FAR은 방법별 채택 예측 분모가 달라질 수 있으므로 McNemar 결과를 FAR 차이 검정이라고 부르면 안 된다. 실제 FAR 비교에는 쌍체 프로젝트/변경군의 재표집에서 두 방법의 FAR 차이를 다시 계산하고 coverage 및 Recall을 동시 보고한다. 이번 여섯 건에서는 inferential claim을 하지 않는다.

### 5.6 재현 코드 (외부 패키지 없이 Python)

다음 fixture는 4.2의 실제 공개 기록을 사람이 읽고 A/R로 정리한 결정 추출값으로, 웹 자동 크롤러나 LLM의 독립 예측 결과가 아니다. 표의 산술을 재현하고 결측/일치도 계산 구현을 검사하는 코드다. 독립 감사자 실험을 수행한 코드라고 주장하지 않는다. Python 3 표준 라이브러리만 사용한다.

~~~python
from collections import Counter
from fractions import Fraction
from math import comb, sqrt

# id, split, recorded public date (day precision),
# gold, current header-derived B1, explicit decision-derived P1, source
rows = [
    (649, "dev", "2023-05-08", "A", "A", "A",
     "https://discuss.python.org/t/pep-649-deferred-evaluation-of-annotations-tentatively-accepted/21331/43"),
    (703, "dev", "2023-10-24", "A", "A", "A",
     "https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075"),
    (712, "dev", "2024-06-06", "R", "R", "R",
     "https://discuss.python.org/t/pep-712-adding-a-converter-parameter-to-dataclasses-field/26126?page=5"),
    (736, "dev", "2025-03-13", "R", "R", "R",
     "https://discuss.python.org/t/pep-736-shorthand-syntax-for-keyword-arguments-at-invocation/43432/222"),
    (769, "hold", "2025-03-14", "R", "R", "R",
     "https://discuss.python.org/t/pep-769-add-a-default-keyword-argument-to-attrgetter-and-itemgetter/76419?page=2"),
    (750, "hold", "2025-04-10", "A", "A", "A",
     "https://discuss.python.org/t/pep750-template-strings-new-updates/71594/130"),
]

def ratio(a, b):
    return Fraction(a, b) if b else None

def metrics(gold, pred):
    assert len(gold) == len(pred)
    assert set(gold) <= {"A", "R"}  # fixture only: D/U gold need separate handling
    assert set(pred) <= {"A", "R", "U"}
    n = len(gold)
    c = Counter(zip(gold, pred))
    tp, fp = c["A", "A"], c["R", "A"]
    tn, fn = c["R", "R"], c["A", "R"]
    ua, ur = c["A", "U"], c["R", "U"]
    return dict(TP=tp, FP=fp, TN=tn, FN_R=fn, U_A=ua, U_R=ur,
                FAR=ratio(fp, tp + fp),
                FPR=ratio(fp, fp + tn + ur),
                Recall=ratio(tp, tp + fn + ua),
                Coverage=ratio(n-ua-ur, n))

def kappa(r1, r2):
    assert len(r1) == len(r2)
    n = len(r1)
    if n == 0:
        return None, None, None
    cats = set(r1) | set(r2)
    a, b = Counter(r1), Counter(r2)
    po = Fraction(sum(x == y for x,y in zip(r1,r2)), n)
    pe = Fraction(sum(a[c]*b[c] for c in cats), n*n)
    return po, pe, ((po-pe)/(1-pe) if pe != 1 else None)

def wilson(x, n, z=1.96):
    if not n:
        return None
    p = x/n
    den = 1+z*z/n
    center = (p+z*z/(2*n))/den
    half = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    return max(0.0, center-half), min(1.0, center+half)

def mcnemar_exact(g, b0, p1):
    b = sum(y != x and y == z for y,x,z in zip(g,b0,p1))
    c = sum(y == x and y != z for y,x,z in zip(g,b0,p1))
    n = b+c
    return b, c, min(1.0, 2*sum(comb(n,j)/2**n for j in range(min(b,c)+1)))

for split in ("dev", "hold", "all"):
    rr = [r for r in rows if split == "all" or r[1] == split]
    g = [r[3] for r in rr]
    for method, pred in [
        ("B0", ["A"]*len(rr)),
        ("B1", [r[4] for r in rr]),
        ("P1", [r[5] for r in rr]),
    ]:
        print(split, method, metrics(g, pred))

g = [r[3] for r in rows]
p1 = [r[5] for r in rows]
masked = ["U" if r[0] == 769 else r[5] for r in rows]
print("masked", metrics(g, masked))
print("McNemar example", mcnemar_exact(g, ["A"]*len(g), p1))
print("Wilson examples", wilson(0, 3), wilson(3, 6))
print("synthetic reviewers", kappa(
    ["A","A","R","R","R","A"],
    ["A","A","R","R","U","A"]))
assert metrics(g, p1)["FAR"] == 0
assert metrics(g, ["A"]*len(g))["FAR"] == Fraction(1,2)
assert metrics(g, masked)["Coverage"] == Fraction(5,6)
assert kappa(["A","A","R","R","R","A"],
             ["A","A","R","R","U","A"])[2] == Fraction(5,7)
~~~

예상 출력 핵심: all B0 FAR=1/2, B1 및 P1 FAR=0; hold B0 FAR=1/2, B1 및 P1 FAR=0; masked Coverage=5/6; McNemar (3,0,0.25); synthetic κ=5/7. 산술은 이 보고서의 표와 일치한다. 이 코드의 실제 독립 실행 로그는 첨부하지 않았다.

### 5.7 실제 시스템의 검증 계약과 반증 기준

아래 수치가 있다면 모두 **연구 제안으로서 사전 등록할 후보 기준**이지 발표 논문에서 입증한 최적값이 아니다. 프로젝트의 위험 허용도를 확인하기 전 채택 기준을 확정하지 않는다.

- H1(주장): P1은 기준(B1 및 실제 기존 시스템)보다 잘못된 채택을 줄이며 필요한 recall/coverage를 유지한다. 같은 사건을 짝으로 비교한다. B0만 이기면 불충분하다.
- H2: 결정 시점 이후의 근거를 제거해도 정확한 역사적 채택을 복원하거나 U로 전환한다. 당시 자료가 아닌 현재 헤더나 나중 릴리스에 의존해 A를 만드는 것이 발견되면 실패.
- H3: 적용 범위가 다른 릴리스, 이전 commit의 시험, 작성자 자신의 승인, 삭제·만료된 로그를 잘못된 참 근거로 연결하지 않는다. 잘못된 digest·권한·시간을 넣어 통과하면 해당 게이트 실패.
- H4: 변경에 따라 현재 유효성 V는 영향 범위만 재검증하되 선택에서 제외한 시험의 실제 회귀를 놓치지 않는다. 전체 재실행을 독립 대조군으로 두고 선택 결과에서 누락된 결함을 확인한다. 안전한 시험 선택의 조건 근거 https://digitalcommons.unl.edu/csearticles/11/
- H5: 두 독립 감사자의 일치도를 측정한다. 예시 판정 계약 후보: coverage 90% 이상, Recall의 기준 대비 하락 5%p 이내, κ 0.8 이상, FAR 상한 5% 이하. 이 숫자는 검증된 업계 표준이 아니며 합의 전 조정할 임시 제안이다. 보편적 적정 수치: not found.

표본은 기준 시각 이전의 규칙 개발용과 이후의 보류 검증용, 추가 다른 프로젝트 보류용으로 나눈다. 같은 요구/PR의 버전이 양쪽에 들어가지 않도록 묶어 분할한다. gold 작성자는 시스템 예측을 보지 않고, 감사자는 필요 시 직접 결정 원문을 본 직접 복원 과제와 결정/현재 상태를 가린 간접 추론 과제를 별도로 수행한다. 간접 추론에서 공식 결정의 근거가 없으면 U가 올바른 감사 결과일 수 있다. 가린 gold를 복원 결과의 입력으로 쓰지 않는다.

FAR이 낮아도 A를 거의 출력하지 않거나, gold가 불명인 사례를 다 제외하거나, 독립 검토를 만족하지 않은 결과를 자동으로 승격하는 방법은 실패로 본다. 시간 절감은 정확도·coverage·일치도 조건을 충족한 뒤 별도의 초/결정 단위로 측정한다.

제안의 반증: 충분한 보류 표본에서 P1의 FAR이 강한 기준보다 낮지 않거나, 개선이 coverage/recall 하락으로만 얻어졌거나, 독립 판정이 재현되지 않거나, 영향 없는 것으로 분류한 변경에서 필수 시험 회귀가 반복적으로 발견된다면 규칙을 수정 또는 폐기한다. 현재 6건 직접 복원 비교에서는 강한 기준보다 FAR 개선을 입증하지 못했다. 독립된 보류 실험 결과와 실제 내부 프로젝트의 기준률: not found.

## 6. 지식 기반 구현 제안

### 6.1 최소 증거 레코드와 감사 원장

아래는 프로젝트에 도입할 것을 제안하는 스키마 예시이며 표준 그대로의 데이터 정의가 아니다. 근거 모델은 W3C PROV-O, SLSA provenance, NASA 양방향 추적성과 GitHub API이다. https://www.w3.org/TR/prov-o/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability ; https://docs.github.com/en/rest/pulls/reviews

~~~yaml
decision_event:
  decision_id: "<immutable event id>"
  subject_id: "<requirement / change / experiment>"
  subject_revision: "<commit or content digest>"
  scope: "<experiment | main | release/version | production>"
  recorded_label: "<original historical claim>"
  recovered_label: "<A | R | D | U>"
  effective_at: null
  announced_at: null
  collected_at: null
  time_precision: "<timestamp | day | unknown>"
  authority:
    actor_id: null
    role_at_time: null
    policy_digest: null
    verified: unknown
  conditions: []
  evidence_ids: []
  conflicts: []
  supersedes_decision: null

evidence:
  evidence_id: "<immutable identifier>"
  evidence_type: "<test | review | release | decision | provenance>"
  uri: null
  source_revision: null
  locator: null
  content_digest: null
  digest_algorithm: null
  occurred_at: null
  available_at: null
  retrieved_at: null
  subject_revision: null
  required_scope: null
  dependency_ids: []
  verification_status: unknown
  missing_reason: null
  generated_by: null

audit_event:
  audit_id: "<new event id>"
  decision_id: null
  as_of: null
  policy_version: null
  historical_label: unknown
  current_validity: unknown
  trace_status: unknown
  test_status: unknown
  review_independence: unknown
  release_status: unknown
  provenance_status: unknown
  reviewer_ids: []
  disagreement_ids: []
  revalidation_required: []
  rationale: null
~~~

실제 자료가 없는 필드는 unknown/null로 남긴다. 존재하지 않는 commit SHA, 가상의 검토자, 추정한 날짜를 채우지 않는다. 정확한 기록을 복원한 경우에도 원래의 주장 및 당시 판단과 새 감사 결과를 별도로 저장한다.

### 6.2 적용 순서와 상태 전이

1. 원본 채택 주장 목록을 봉인한다. 요구 ID, 버전, 원문 위치, 수집일, 당시 정책의 불명 여부를 기록한다.
2. 직접 결정 원문을 우선 찾는다. 명확한 권한·범위·시간을 확보하면 D를 복원하고, 아니면 U로 둔다.
3. 병합·시험·릴리스·검토·산출물 연결을 각각 보강한다. 과거와 현재 버전을 나눠 그래프를 연결한다.
4. 현재 요구사항의 변경 집합과 영향 폐쇄를 비교한다. 근거 신선도/재사용 자격을 별도로 판정한다.
5. 결측·충돌·권한 불명·stale 대상에 대한 재검증 작업을 만들고 완료 후 새 감사 사건을 남긴다.
6. 날짜별 recovered A/R/D/U, 원본 대비 불일치, 채택 예측의 FAR, recall, coverage, 독립 판정 κ, 근거 복원률과 시간 비용을 집계한다.

이 순서는 종합 설계 제안이다. 내부 TAKT/AMS/물류/공통 물리 엔진의 실제 과거 채택 판정을 이번 조사에서 변경하지 않았다. 코드·결정·시험·릴리스 기록의 기존 정합도 실측: not found.

### 6.3 구현 시 반드시 피할 오해

| 오해 | 수정 |
|---|---|
| 테스트 PASS → adopted | 결정 원문과 권한 확인; 시험은 독립 축 |
| main merged → released | 대상 릴리스와 산출물 digest 확인 |
| released → 모든 범위에서 운영 승인 | 실험/단계적/기본값/운영 범위를 분리 |
| 다른 봇 이름 → 독립 검토 | 역할·권한·작성자 관계와 검토 실행 계통 기록 |
| 근거 링크가 없으므로 rejected | unknown 및 결측 사유 |
| 오래된 채택 기록 → 역사적 거절 | 현재 V stale/unknown과 역사적 D 유지 |
| 상태 필드가 Accepted → 근거 충분 | 원문·시간·정확한 버전 연결 확인 |
| 회귀시험 일부 통과 → 안전한 재검증 | 선택 조건과 의존 완전성 검증 및 전체 시험 대조 |

근거: https://peps.python.org/pep-0001/ ; https://docs.github.com/en/rest/releases/releases ; https://slsa.dev/spec/v1.2/source-requirements ; https://www.w3.org/TR/prov-o/ ; https://digitalcommons.unl.edu/csearticles/11/ ; https://rebels.cs.uwaterloo.ca/confpaper/2018/09/02/noise-and-heterogeneity-in-historical-build-data.html

## 7. 조사 자료의 확인 범위 및 미해결 사항

확인한 주요 학술 자료: Gousios, Pinzger, van Deursen (ICSE 2014) 및 Kalliamvakou 외 (MSR 2014) 공개 저자 PDF 텍스트; Gallaba 외 (ASE 2018) 저자 기관 페이지; Bernardo 외 (MSR 2018) 공식 학회 페이지; Zhang 외 (TSE 2023) 기관 서지·초록 및 Zenodo 자료; Buchgeher 외 (IEEE Access 2023) DOI·데이터 저장소; Santana Junior 외 (ICSA 2026) 학회 초록; Li, Zhang, Hassan (MSR 2026) 공개 논문/데이터 카드; 회귀시험·판정 일치도 및 이항 구간의 공개 서지/원문 제공 페이지. 일부 출판사 전체 텍스트가 차단됐고 일부 PDF 페이지 이미지 조회가 실패했으므로 보지 못한 부분은 확인했다고 주장하지 않는다.

- 정확히 D102와 같은 역사적 adopted 라벨 감사의 대규모 공개 FAR 벤치마크: not found.
- 날짜별 당시 원문·테스트 로그·릴리스 자산 해시·정책·독립 검토·수작업 판정 전체가 결합된 에이전트 개발 gold: not found.
- 본 소표본의 두 명 독립 감사자 판정 및 실제 κ: not found.
- 원본 PR 메타데이터 보정 연구의 수작업 350건 전체 행별 판정·리뷰어별 원 기록: not found.
- 모든 프로젝트에 적용할 테스트·리뷰·릴리스 가중치 및 현재 유효성 만료 일수: not found.
- 이 프로젝트의 실제 기존 채택 복원 오류율, 비교에 필요한 원장·감사자·기준 계약: not found.
- 현재 공개 PEP의 소스 파일 내용·버전별 실행 시험과 릴리스 digest 전체를 실물 대조한 결과: not found.

보고서의 실제 공개 사례 비교는 결정 기록과 계산에 한정된다. 검증 코드의 실행 로그와 독립적 맹검 재현성 실험을 생성하지 않았다. 사전 결정 규칙, 보류 분할, 게이트, 임시 수치의 선택은 연구자가 제안했으며 프로젝트 권한자의 확정 정책은 아니다.

## 8. 최종 권고–출처 매핑

| ID | 권고 | 증거 수준 / 적용 조건 | 뒷받침하는 출처 URL(전문) |
|---|---|---|---|
| R01 | adopted 원 주장과 권한자 결정 D, 병합, 시험, 릴리스, 현재 유효성을 분리 | 공식 절차에 기반한 설계 | https://peps.python.org/pep-0001/ ; https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075 ; https://docs.github.com/en/rest/releases/releases |
| R02 | 결정 당시 권한·시각·범위·불변 버전을 저장 | 출처 표준 및 실제 의사결정 사례 | https://www.w3.org/TR/prov-o/ ; https://peps.python.org/pep-0649/ ; https://discuss.python.org/t/pep-649-deferred-evaluation-of-annotations-tentatively-accepted/21331/43 |
| R03 | 요구사항↔변경↔시험↔결정↔배포의 양방향 추적, 누락 감지 | NASA 적용 기준과 NIST 지침 참고 | https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability ; https://csrc.nist.gov/pubs/sp/800/218/final |
| R04 | CI의 build/job/test 상태를 분리하고 실패 허용·skip·미실행을 PASS로 보지 않음 | 역사적 대규모 빌드 실증 및 플랫폼 규칙 | https://rebels.cs.uwaterloo.ca/confpaper/2018/09/02/noise-and-heterogeneity-in-historical-build-data.html ; https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches |
| R05 | 릴리스 자산 digest 및 빌드 출처를 검증; 병합과 배포 구분 | SLSA와 릴리스 API, 전달 시간 연구 | https://slsa.dev/spec/v1.2/build-provenance ; https://docs.github.com/en/rest/releases/releases ; https://2018.msrconf.org/details/msr-2018-papers/30/Studying-the-Impact-of-Adopting-Continuous-Integration-on-the-Delivery-Time-of-Pull-R |
| R06 | 검토자 독립성, 당시 권한, 최종 revision 승인을 별도 확인 | NASA IV&V, SLSA 소스 요구, GitHub 리뷰 데이터; 각 범위 다름 | https://swehb.nasa.gov/spaces/SITE/pages/119242809/NASA-STD-8739.8B ; https://slsa.dev/spec/v1.2/source-requirements ; https://docs.github.com/en/rest/pulls/reviews ; https://doi.org/10.1109/TSE.2022.3165056 |
| R07 | 직접 기록이 없으면 병합 후보로만 추론; 메시지만으로 채택 확정 금지 | GitHub 역사적 기록 오류 실증 | https://gousios.org/pub/exploration-pullreqs.pdf ; https://doi.org/10.1145/2568225.2568260 ; https://gousios.org/pub/promises-perils-github.pdf ; https://doi.org/10.1145/2597073.2597074 |
| R08 | 영향 그래프에 따른 선택 재검증과 전체 시험 대조; 의존 불명은 보수적으로 처리 | 조건부로 안전한 회귀시험 선택 연구 및 NASA 지침 | https://digitalcommons.unl.edu/csearticles/11/ ; https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695526/SWE-191%2B-%2BSoftware%2BRegression%2BTesting |
| R09 | 결측 사유 보존, unknown과 rejected 구분, FAR 결측 경계 보고 | 플랫폼 보존 정책 및 미확정 보고 원칙 차용 | https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization ; https://doi.org/10.1136/bmjopen-2016-012799 |
| R10 | 실제 권한자 결정의 날짜별 공개 복원 fixture 구축 | Python 공식 adjudication; 독립 인간 감사 gold는 별도 | https://peps.python.org/pep-0649/ ; https://peps.python.org/pep-0703/ ; https://peps.python.org/pep-0712/ ; https://peps.python.org/pep-0736/ ; https://peps.python.org/pep-0769/ ; https://peps.python.org/pep-0750/ |
| R11 | ADR 메타데이터와 에이전트 PR 모집단 활용 후 직접 gold 작성 | 관련 공개 데이터; 완전한 채택 감사 데이터는 not found | https://github.com/software-competence-center-hagenberg/ADR-Study-Dataset ; https://doi.org/10.1109/ACCESS.2023.3287654 ; https://doi.org/10.1109/ICSA66085.2026.00040 ; https://zenodo.org/records/4837135 ; https://arxiv.org/abs/2602.09185 ; https://huggingface.co/datasets/hao-li/AIDev |
| R12 | 시험 자체의 타당성과 역사적 판정 정확도를 독립 검증 | 인간 검토 시험 벤치마크 및 후속 문제 보고 | https://openai.com/index/introducing-swe-bench-verified/ ; https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ |
| R13 | FAR·FPR·recall·coverage·원시 일치율·κ를 동시에 보고 | 분류 산술 및 독립 평가자 일치도 방법, 판정 과제에 맞춘 제안 | https://doi.org/10.1177/001316446002000104 ; https://doi.org/10.1145/3359174 ; https://doi.org/10.1136/bmjopen-2016-012799 |
| R14 | 보류 표본·쌍체 비교·결측 공격·시간 누출 방지, 불확실성 제시 | 이항 구간·짝비교 방법과 직접 결정 사례; 임계값은 사전등록 필요 | https://doi.org/10.1214/ss/1009213286 ; https://doi.org/10.1007/BF02295996 ; https://discuss.python.org/t/pep-769-add-a-default-keyword-argument-to-attrgetter-and-itemgetter/76419?page=2 ; https://discuss.python.org/t/pep750-template-strings-new-updates/71594/130 |
| R15 | 기존 기록을 불변 원장으로 보존하고 새로운 감사·철회·재승인 사건을 추가 | 출처·무효화 관계 및 대체된 역사적 결정 사례 | https://www.w3.org/TR/prov-o/ ; https://peps.python.org/pep-0563/ ; https://peps.python.org/pep-0001/ |
