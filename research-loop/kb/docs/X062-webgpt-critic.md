---
id: X062-webgpt-critic
question_id: X062
domain: development-management
source: webgpt-critic
title: 독립 재빌드와 산출물 출처 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #39 — 검토한 소스와 실제 실행한 산출물이 동일한 계보를 갖는지 독립적으로 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X062 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X062 비판적 연구 보고서 — 같은 해시, 정상 서명, 재현 성공에도 배포 동일성 주장이 무너지는 조건

조사일: 2026-11-29 (한국 시간). 조사 범위: 에이전트 보조 개발 기록과 시뮬레이터의 소스–빌드–배포 연결에 대한 반증, 실패·무효 결과, 재현성의 시간적 붕괴, 검증자와 증명 발급자의 신뢰 경계. 일반 채팅과 직접 웹 검색 사용. Deep Research 미사용.

## 0. 결론: 재현 가능하다는 주장 자체를 시험해야 한다

기존 일반 조사 원문을 GitHub 플러그인으로 master에서 읽었다(확인한 Git blob SHA: 053a4a16ed72c1fc632510dc95debe0ce3ad85f7). 기존 보고서의 공급망 구조, SLSA 스키마, Bajaj 등의 원인 분류, Nix와 패키징 연구, 정상/교란 소형 빌드 검증은 이미 충분히 다루어졌으므로 이곳에서는 반복하지 않는다. 비교 기준: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md

**비판적 결론:** 개발 기록이 주장하는 입력, 실제로 빌더가 사용한 입력, 독립적으로 회수 가능한 승인 입력, 배포된 바이트는 서로 다른 관측 대상이다. 서명된 문서의 입력 지문이 승인 지문과 같아도 서명 주체가 사실을 잘못 기록하거나 공통 원인에 오염되면 검증은 실패할 수 있다. 또한 한때 재현 가능했던 제품도 나중에 재료를 잃으면 다시 판단할 수 없다. 이 두 종류의 실패를 별도 지표로 계측하지 않는 시스템은 안전성과 장기 감사 가능성을 과대평가한다. 규격상 한계: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/threats ; 장기 실증: https://doi.org/10.1145/3820002.3828593

이 보고서의 추가 제안은 다음과 같다. (a) 승인 입력과 provenance 주장만 비교하지 말고 독립적으로 관측된 사용 입력과 비교한다. (b) 재현율과 시간 경과 후 증거 회수율을 분리한다. (c) 두 빌더가 일치하는지보다 독립성 및 원래 승인 후보와의 일치를 확인한다. (d) verifier 정책 변경, 과거 승인 재생, 파일 누락을 음성 대조로 삼는다. (e) 릴리스의 동일성, 현재의 승인 유효성, 과거 시험 재실행 가능성, 물리 모델의 타당성을 각각 독립적인 명제로 관리한다. 이 제안의 도출 근거는 각 절에 명시한다.

### 0.1 가정과 증거의 등급

- [확립-규격]: 공개 표준/공식 문서가 실제로 명시한 보증 및 한계.
- [확립-관측]: 해당 연구의 표본 및 조건에서 관측한 결과 또는 조사 기관이 공개한 사건 사실. 다른 생태계나 TAKT의 실패 확률로 일반화하지 않는다.
- [관행]: 공개 도구/배포판에서 실제로 권장하거나 수행하는 방식. 의무·보급률을 의미하지 않는다.
- [논쟁/한계]: 다른 신뢰 가정·범위·분모에서는 결론이 바뀔 수 있는 주장.
- [제안]: 본 보고서가 도출한 검증 술어, 운영 계약, 판정 규칙. SLSA 자체의 추가 의무가 아니다.
- [실측]: 이번 채팅의 합성 fixture에서 직접 실행한 결과. 결과는 본 파일과 재현 코드로 공개한다.
- not found: 지정 자료나 공개 원문에서 확인할 수 없었던 사실 또는 아직 실행하지 않은 제품 실험. 실패율 0이나 통과로 대체하지 않는다.

가정: 지정 저장소는 연구 결과의 저장 위치다. 운영 배포 대상의 정확한 리비전, 빌드 명령, 실제 배포 산출물, 릴리스 정책, 신뢰 루트 및 독립 빌더 자격 증명이 제시되지 않았다. 따라서 TAKT 실제 릴리스에 대한 통과/실패 여부는 not found. 별도 소형 리비전의 파일시스템/네트워크 격리 빌드만 실행한다. 또한 동일 호스트의 두 chroot를 두 독립 관리 조직이라고 부르지 않는다. 이 선택은 조사자의 결정이며 실제 제품의 두 독립 빌드 검증을 대체하지 않는다.

## 1. 실증적 반대 증거: 한 번 성공한 빌드가 미래의 성공을 보장하지 않는다

### 1.1 가장 직접적인 반증 — 이미 재현 가능했던 Android 앱의 재현 실패

[확립-관측] Denise Nanni, Julien Malka, Stefano Zacchiroli, Théo Zimmermann, Gabriele D’Angelo (2026), Understanding Build Reproducibility in the F-Droid Ecosystem, ACM Conference on Reproducibility and Replicability (ACM REP '26), DOI 10.1145/3820002.3828593. 저자 공개 논문 §4.1, §6.1–6.3 및 §9 확인. 기존 X062에는 없는 연구이다.

| 관측 항목 | 값과 분모 |
|---|---|
| 전체 수집 버전 | 80,139개 |
| 과거 비트 재현에 성공한 재빌드 대상 | 18,904개 버전(2018-09~2026-02) |
| 현재 재빌드 성공 | 15,831/18,904 = 83.7% |
| 재빌드 실패 | 3,073/18,904 ≈ 16.3%, 앞 수치의 차로 계산 |
| 재빌드 성공 조건부 비트 재현 | 약 94% |
| 재빌드 실패 원인 중 의존성 미회수 | 약 76% |
| 재빌드 실패 원인 중 소스 회수 불가 | 약 10% |
| 환경 전환 경계에서 Debian 버전을 명시해 재시도 | 20/34가 재빌드 성공 |

표 전체 출처: https://arxiv.org/pdf/2607.01890 ; https://doi.org/10.1145/3820002.3828593

[해석] 83.7% × 약 94% ≈ 78.7%가 과거 재현 가능 표본 전체에 대한 현재 비트 일치의 근사치이다. 원문의 조건부 비율이 반올림되어 있으므로 정확한 성공 건수로 역산하지 않는다. 실패의 대다수는 비결정론보다 입력 가용성에서 발생했다. 특히 이 연구는 역사적으로 실패한 버전과 재현 기록이 없는 버전을 재빌드 표본에서 제외했다. 전체 F-Droid 앱의 재현율도, 일반 소프트웨어의 재현 확률도 아니다. 연구의 빌드 성공은 원본 재현 확인 실패와 구별되고, 연구자들은 예전 환경에 맞추는 휴리스틱과 일부 수동 조정도 수행했다. 출처: 위 논문 §4, §6, §8 (https://arxiv.org/pdf/2607.01890).

[무효 결과] 이 연구의 현재 diffoscope 실패 로그에서는 과거에 나타났던 바이트코드 내 타임스탬프 차이가 나타나지 않았다. 이는 과거에 성공했던 선별 표본에서의 관측이며 시간 관련 문제가 모든 Android 앱에서 해결되었다는 뜻은 아니다. 반면 의존성 버전 차이 및 내장 버전 문자열은 실제 불일치 원인으로 관측되었다. 출처: 위 논문 §6.3 (https://arxiv.org/pdf/2607.01890).

[제안] VCCA/개발 기록에 한 번 붙인 verified 표지를 영구적 인증으로 취급하지 않는다. 당시 원본 일치에 성공한 사건 자체는 보존한다. 하지만 현재 입력 회수 가능 여부와 정책 유효성을 별도로 확인한다. 소스, lockfile, 설치된 실제 의존성, toolchain, 외부 모델, 빌드 레시피, 시험 로그의 원문을 회수 가능한 저장소에 보존하고 정기적으로 회수·재빌드한다. 외부 URL와 해시만 남기면 해당 URL에서 바이트를 회수할 수 없을 때 검증 불가하다. 근거: https://reproducible-builds.org/docs/volatile-inputs/ ; https://doi.org/10.1145/3820002.3828593

### 1.2 실제 재현 연구가 과거 연구를 완전히 복제하지 못한 사례

[확립-관측] Michel Maes-Bermejo, Micael Gallego, Francisco Gortázar, Gregorio Robles, Jesus M. Gonzalez-Barahona (2022), Revisiting the building of past snapshots — a replication and reproduction study, Empirical Software Engineering 27, article 65. 2020년 시점에 과거 Java 빌드 연구를 재현하고 다른 프로젝트로 확장했다. 원문 §4–7 확인.

| 관측 | 값·분모 및 주의점 |
|---|---|
| 원래 연구의 완전한 커밋 집합 회수 | 79/100 저장소, 139,389/174,505 커밋(79.9%)만 재현 연구 표본으로 확보 |
| 예전 성공 빌드 중 현재도 성공 | 14,480개, 예전 성공 집합의 63.68% |
| 예전에는 실패했으나 이번에는 성공 | 184개(논문 보고 수치) |
| 별도 표본 확장 | 80개 Java 프로젝트, 300,873개 커밋 |
| 연구 자체의 회수 결손 | 원래 실행 스크립트와 상세 실행 로그를 재현 패키지에서 발견하지 못함 |

출처: https://link.springer.com/article/10.1007/s10664-022-10117-6 ; https://doi.org/10.1007/s10664-022-10117-6

[해석] 이는 빌드 가능성(compilability)의 재현 연구이지 배포 원본 바이트 일치를 측정한 연구가 아니다. 또한 원래 실행 방법과 새 실행 방법이 완전히 같지 않아 일부 불일치의 귀속이 불가능했다. 실패했던 빌드가 나중에 성공하는 역방향도 실제 있었다. '과거 실패'와 '현재 실패'를 같은 사실로 취급하면 안 된다. 이 연구의 성공률 차이를 전부 시간의 인과 효과로 부르는 것은 과도하다. 출처: https://link.springer.com/article/10.1007/s10664-022-10117-6

[확립-관측] 같은 저자들의 후속 논문 Testing the past: can we still run tests in past snapshots for Java projects? (2024), Empirical Software Engineering 29, article 127은 86개 Java 프로젝트를 대상으로 시도했으며 이후 테스트를 하나도 실행할 수 없는 프로젝트를 제외하고 66개를 분석한다. 논문 초록의 프로젝트 평균은 테스트를 빌드할 수 있는 스냅숏 중 모든 테스트가 통과한 비율 52.53%이다. 시험 개별 통과 비율과 전체 시험 통과 스냅숏 비율은 다른 지표이다. 대상이 Maven 기반 Java이고 주로 단위시험이므로 공장 시뮬레이터 시스템 시험으로 외삽하지 않는다. 출처: https://link.springer.com/article/10.1007/s10664-024-10530-z ; https://doi.org/10.1007/s10664-024-10530-z

[제안] 보고서/시험 결과의 해시와 Git URL이 남아 있어도 의사결정의 완전한 재현에는 실행 가능한 테스트, 테스트 데이터, 실패 로그, 판정 계약이 필요하다. 복구 감사에서 '원문을 읽을 수 있음', '당시 판단을 다시 계산할 수 있음', '실제 테스트를 다시 실행할 수 있음'을 독립적으로 기록한다. 근거: 위 두 재현 연구.

### 1.3 공개 원본 산출물을 재현할 때의 선택 편향 — Maven

[확립-관측, 프리프린트] Mehdi Keshani, Amirhossein Rahmati, Mohammad Hossein Aref, Abbas Heydarnoori (2026), AROMA+: A Study of Factors Affecting Reproducible Builds in the Maven Ecosystem, arXiv:2608.27125. FSE 2024 AROMA의 확장 원고이며 저자가 심사 중이라고 표시한 자료이므로 확정 저널 논문으로 취급하지 않는다. 원문 §4.3, 결과 및 Future Directions 확인.

- 조사 대상 약 479,000개 중 자동 재현 시도에 필요한 조건을 확보할 수 있었던 것은 약 154,000개(32%).
- 실제 시도한 600개 중 전체 산출물이 재현된 것은 72개(12%). 부분 재현도 별도 측정했다.
- release profile 활성화의 100개 실험에서 32개는 일치 파일 집합 개선, 68개는 변화 없음. 개선한 32개 중 27개의 추가 일치 파일은 sources.jar뿐이었다. profile 활성화가 무조건 바이너리 재현을 개선하는 것은 아니다.
- 저자들은 원본 저장소에는 있으나 재빌드에서 생성되지 않은 파일을 비교 도구가 놓치는 문제가 있다고 지적하고 missing을 별도 상태로 제안한다.

모든 수치 및 방법 출처: https://arxiv.org/abs/2608.27125 (원고 본문). 32%와 12%는 다른 분모이므로 무조건 합산하지 않는다. 두 값을 곱한 약 3.84%는 표본이 조건을 만족하는 전체 후보를 대표한다는 가정을 둔 자동 완전 재현의 외삽 예시일 뿐 관측된 전체 Maven 재현율이 아니다. 실제 전체 모집단 완전 재현율은 not found.

[제안] 비교 도구는 생성한 파일만 비교하지 말고 승인 릴리스의 전체 예상 출력 목록을 먼저 봉인해야 한다. 특히 선택 기능에 필요한 FMU, 모델 계수 데이터, 정적 UI 파일, 특정 플랫폼 바이너리, 테스트 근거 파일이 누락되었는데 나머지만 같다고 출시를 승인해서는 안 된다. 근거: https://arxiv.org/abs/2608.27125 ; https://reproducible-builds.org/docs/definition/

## 2. 알려진 침해 사건: 검토 링크·해시·서명의 신뢰 가정이 깨지는 위치

아래 사건은 실제 공급망 침해를 확인하는 반례이지, 당시 해당 제품이 SLSA v1.2 Build L3에 적합했다는 주장이 아니다. 사건의 개별 공격자가 어떤 정책을 어떻게 우회할지에 관한 실행 절차는 다루지 않고 방어 설계에 필요한 신뢰 경계만 분석한다.

| 사건 / 1차 조사자 | 확인된 사실 | 일반적인 잘못된 결론과 우리 사례의 변화 | 원문 URL |
|---|---|---|---|
| SolarWinds Orion, 2020; CrowdStrike Intelligence Team, 2021-01-11 / Stephen Eckels, Jay Smith, William Ballenthin, Mandiant, 2020-12-24 | 빌드 환경에서 비승인 코드가 컴파일 과정에 포함되었다. Mandiant는 디지털 서명된 Orion 플러그인의 변조된 버전을 분석했다. | 공식 제품 서명과 릴리스 명칭이 안전한 소스 유래의 충분조건은 아니다. 빌드 중 실제 소스와 원본 산출물을 독립 재현/관측해야 한다. | https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/ ; https://cloud.google.com/blog/topics/threat-intelligence/sunburst-additional-technical-details |
| Codecov Bash Uploader, 2021; Codecov 공식 사후 분석 | 공개 빌드/배포 환경에서 노출된 자격 증명으로 배포 스크립트가 변경됐다. GitHub 공개 체크섬과 실제 내려받은 파일의 체크섬 차이를 확인한 고객 신고가 탐지의 계기였다. | 코드 저장소와 실제 다운로드 경로가 다르면 소스 승인만으로 무결성 보장 불가. 반대로 독립 기준 체크섬 비교는 효과적인 방어가 될 수 있다. | https://about.codecov.io/apr-2021-post-mortem/ ; https://about.codecov.io/security-update/ |
| xz/liblzma 5.6.0 및 5.6.1, 2024; Andres Freund, oss-security, 2024-03-29 | Git 소스와 배포 tarball의 내용 차이가 공급망 침해의 핵심 일부였음이 발견되었다. | '동일 버전 이름'으로 release tarball을 검토 Git tree와 동일시하지 않는다. 생성 파일의 출처와 실제 배포 소스 묶음을 검증해야 한다. | https://www.openwall.com/lists/oss-security/2024/03/29/4 |
| tj-actions/changed-files, 2025; GitHub Advisory Database CVE-2025-30066 | 여러 버전 태그가 비승인 커밋으로 바뀌어 CI 비밀 정보 노출 위험이 발생했다. | 릴리스 태그 고정은 커밋/바이트 고정이 아니다. 자체 빌드 recipe가 같아도 workflow의 외부 action과 전이 입력을 검증해야 한다. | https://github.com/advisories/GHSA-mrrh-fwg8-r2c3 ; https://digital.nhs.uk/cyber-alerts/2025/cc-4632 |

[관행] GitHub 공식 문서는 action 의존성을 lockfile 또는 전체 commit SHA로 고정하는 방식을 안내한다. SHA 고정만 하면 보안 수정 자동 반영이 없다는 역효과도 명시한다. 따라서 고정은 변경 금지가 아니라 승인된 변경·재검증 절차의 시작점이다. 출처: https://docs.github.com/en/actions/reference/security/secure-use ; https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions

[논쟁/한계] 위 사례에서 독립 재빌드가 모든 공격을 실제로 막았을 것이라는 실증적 반사실 결과는 not found. 예컨대 둘 다 동일한 오염된 tarball이나 dependency를 사용하면 원본과 일치할 수 있다. 보호 효과는 적어도 하나의 빌더가 올바른 승인 재료와 신뢰된 실행 기반을 사용한다는 조건에 달려 있다. SLSA FAQ와 threat model: https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/threats

## 3. SLSA 및 암호학적 검증의 반례: 무엇을 실제로 검증하는가

시드 문서 세 개를 직접 열어 확인했다. 문서 정의는 https://reproducible-builds.org/docs/definition/ ; provenance는 https://slsa.dev/spec/v1.2/build-provenance ; FAQ는 https://slsa.dev/spec/v1.2/faq 이다. 여기서 한계만 추린다.

### 3.1 규격 요구와 자체 주장 사이의 경계

| 필드·보증 | 취약한 해석 | 규격상 또는 계약상 필요한 검증 |
|---|---|---|
| subject[].digest | JSON에 해시가 있으니 실제 파일을 검증한 것 | 실제 검증 대상 바이트로부터 같은 알고리즘의 digest 직접 계산 |
| buildDefinition.externalParameters | 승인 필드 일부만 비교하면 충분 | Build L3에서는 외부 통제 파라미터 완전성 요구. 인식 못하거나 기대와 다른 외부 필드는 거절을 권고 |
| buildDefinition.resolvedDependencies | dependency 배열이 존재하므로 전체 재료가 포함됨 | Build L3까지 완전성은 best effort. 실제 사용 재료가 누락된 경우 별도 계측/차단 필요 |
| buildDefinition.internalParameters | 필드가 있으니 모두 독립 검증됨 | 규격은 빌드 플랫폼 신뢰를 전제로 이 값들의 별도 검증이 일반적으로 불필요하다고 설명. 감사 정책에서는 신뢰 경계를 다시 확인 |
| runDetails.builder.id | 식별자 문자열 또는 runner 이름 자체가 인증 | signer와 builder ID 결합을 사전 신뢰 정책과 비교. builder ID는 빌드 및 증명에 관여하는 신뢰 주체의 경계를 나타냄 |
| predicateType | JSON 모양만 맞으면 provenance 의미도 성립 | 정확한 https://slsa.dev/provenance/v1 및 해당 buildType의 의미·기대값 검증 |
| SLSA Build L1/L2/L3 | 높은 숫자가 코드의 무해성, 의존성 전체, 과학적 정확성까지 증명 | 빌드 신뢰도 범위의 요건. L1 기록, L2 인증된 호스팅 빌드의 증명, L3 격리·증명 위조 방지 강화. 다른 source/dependency/usage 보증은 별도 |
| 증명 서명 | 정상 서명이면 현재도 해당 릴리스 승인 | 정책과 신뢰 루트, 배포 시점 및 폐기 상태에 따라 검증하고 실제 배포와 결합 |

표 근거(규격 원문): https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/threats

[확립-규격] SLSA가 명시하는 availability/verification 위협에는 provenance를 내려받지 못하게 하는 상황과 verifier의 기대값 변조가 포함된다. 전자는 현행 SLSA 자체가 해결하지 않는 것으로 표시되며, 후자에 대해 승인된 변경 절차(예: 두 당사자 검토)가 제시된다. 즉 승인 기준을 생성자 자신의 가변 데이터에 맡겨 두면 verifier를 정상적으로 실행해도 비공식 결과를 통과시킬 수 있다. 출처: https://slsa.dev/spec/v1.2/threats#availability-threats ; https://slsa.dev/spec/v1.2/threats#verification-threats

[관행] GitHub artifact attestations 공식 문서도 생성만으로 보안 효과가 생기지 않으며 검증과 소비자 정책이 필요하다고 경고한다. 출처: https://github.com/github/docs/blob/main/content/actions/concepts/security/artifact-attestations.md

### 3.2 최소 반례 식

[제안/수학적 도출] 해시 함수 H(예: SHA-256), 승인 입력 바이트 묶음 I*, 실제 빌드에서 사용한 입력 I_i, 증명서가 주장하는 입력 I_hat_i, 산출물 A_i, 승인 후보 A*를 정의한다. H의 출력은 256비트의 단위 없는 식별값이다. I는 소스 트리, 의존성, 명령, 도구 및 정책상 선언된 재료를 직렬화한 바이트열이다. A는 배포 파일의 원래 바이트열이며 단위는 byte. 해시가 다르면 바이트가 다르고, 해시 일치는 충돌 저항성 가정하의 동일성 증거이다. 근거: https://csrc.nist.gov/pubs/fips/180-4/upd1/final ; https://reproducible-builds.org/docs/definition/

두 빌드의 일치:

$$
R_{12}=\mathbf 1[H(A_1)=H(A_2)].
$$

승인 기준 일치:

$$
R_{*}=\prod_{i=1}^{2}\mathbf 1[H(A_i)=H(A^*)].
$$

입력 주장 일치와 실제 입력 일치:

$$
C_i=\mathbf 1[H(\hat I_i)=H(I^*)],\qquad
M_i=\mathbf 1[H(I_i)=H(I^*)].
$$

모든 지표는 단위 없는 0 또는 1이며 1은 비교한 관계만 참이라는 의미이다. 다음 반례는 해시 충돌을 전혀 요구하지 않는다.

$$
I_1=I_2=I'\ne I^*,\quad
\hat I_1=\hat I_2=I^*,\quad
A_1=A_2=F(I'),\quad
F(I')\ne A^*.
$$

이 경우 R12=1, C1=C2=1, M1=M2=0, R*=0. 정당한 서명 키가 사용되더라도 이 논리 관계가 달라지지 않는다. 또한 빌드 함수 F가 단사 함수일 필요는 없다. 따라서 다음 반례도 가능하다.

$$
I'\ne I^*,\qquad F(I')=F(I^*)=A^*.
$$

이 경우 원본 바이트 비교와 두 빌더 비교가 동시에 통과하더라도 실제 입력 승인 위반은 남는다. 버전 문자열만 바뀌었으나 생성 결과가 변하지 않는 입력을 예로 들 수 있다. 두 반례는 일반 조사와 이번 §6에서 각각 실제 합성 데이터로 확인한다. 모델 도출 근거: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq

검증자 정책도 변할 수 있다. P는 증명, K는 사전 등록된 신뢰 루트, E*는 독립 승인 기대값 집합, Π는 판정 정책, t는 감사/배포 시점이다.

$$
\begin{aligned}
V_{\rm weak}&=\operatorname{SigOK}(P,K)
 \land \operatorname{SubjectOK}(P,A) \land C\\
V_{\rm gate}(t)&=V_{\rm weak}\land
 \operatorname{BuilderAllowed}(P,K,\Pi)
 \land\operatorname{RecipeAndSourceOK}(P,E^*)\\
 &\quad\land \operatorname{ActualInputsOK}(I,I^*)
 \land\operatorname{ClosureOK}
 \land\operatorname{OutputSetOK}
 \land R_*\\
 &\quad\land\operatorname{Independent}
 \land\operatorname{CurrentApproval}(E^*,\Pi,t)
 \land\operatorname{DeployDigestOK}(A,A_{\rm deployed}).
\end{aligned}
$$

각 술어는 불리언 또는 unknown으로 평가하고 unknown은 AND 승인에서 true로 치환하지 않는다. V_gate는 프로젝트 제안이며 SLSA의 필수 공식이 아니다. 배포 전 마지막 DeployDigestOK는 아직 관측하지 못하므로 provisional 상태로 유지하고 배포 후 검증한다. ActualInputsOK에는 독립된 관측 또는 입력 접근 차단 근거가 필요하다. 모든 입력을 실제로 완전하게 관측했다는 보편적 증명은 not found. ClosureOK는 선언된 관측 경계에서만 판단하며, 그 밖의 위험은 남는다. 원문 근거: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/threats

### 3.3 두 독립 빌더라는 말의 숨은 가정

[확립-규격] SLSA FAQ는 동일한 취약 파이프라인 소프트웨어를 사용하면 재현 빌더의 독립성 가정이 무너질 수 있다고 직접 설명한다. 재현을 의무화하지 않는 이유에는 비공개 소스에 대한 접근 비용과 일부 빌드의 기술적 어려움도 포함된다. 출처: https://slsa.dev/spec/v1.2/faq

[확립-관측/연구] Ken Thompson (1984), Reflections on Trusting Trust, Communications of the ACM 27(8), 761–763은 컴파일러 자체가 오염된 경우 소스 검사만으로 실행 코드의 대응을 증명할 수 없다는 고전적 반례를 제시했다. David A. Wheeler (2005), Countering Trusting Trust through Diverse Double-Compiling, ACSAC; Wheeler (2009), Fully Countering Trusting Trust through Diverse Double-Compiling, George Mason University 박사학위논문은 독립적인 신뢰 컴파일러로 컴파일러를 재생성하는 DDC를 정식화하고 실험했다. 출처: https://doi.org/10.1145/358198.358210 ; https://dwheeler.com/trusting-trust/

DDC의 요점을 단순화하면, 비교할 자기 호스팅 컴파일러 소스 C_s, 원래 실행 컴파일러 C_b, 별도 신뢰 컴파일러 T가 주어졌을 때

$$
C_1=\operatorname{compile}(T,C_s),\quad
C_2=\operatorname{compile}(C_1,C_s),\quad
H(C_2)=H(C_b)
$$

를 검사한다. 실제 정리에는 컴파일러의 의미·부트스트랩 단계·환경에 대한 전제들이 필요하다. 이는 일반 앱을 서로 다른 컴파일러로 컴파일하면 무조건 동일 바이트가 된다는 뜻이 아니며, 컴파일러의 소스–바이너리 대응에 대한 조건부 증거이지 소스 자체가 안전하다는 증명이 아니다. 근거: https://dwheeler.com/trusting-trust/

[제안] 독립성의 중요성을 수치로 설명하는 단순 가상 모형을 둔다. p_c는 두 빌더가 함께 오염되는 공통 원인 사건 확률, p_1,p_2는 공통 원인이 없을 때 각 빌더의 오염 확률, q는 양쪽이 별도로 오염됐을 때 동일한 잘못된 결과를 낼 조건부 확률이다(모두 0~1, 단위 없음). 공통 오염이면 항상 같은 잘못된 결과가 나오는 가상 모델에서

$$
P(\text{both same wrong})=p_c+(1-p_c)p_1p_2q.
$$

이는 독립 조건부 오염을 가정한 설명용 식이지 공격 확률을 실제 추정한 식이 아니다. p_c>0이면 빌더 수를 늘려도 해당 공통 원인 위험이 사라지지 않는다. 실제 TAKT의 p_c,p_1,p_2,q 수치 및 상관관계는 not found. 따라서 '두 컨테이너라서 안전 확률이 제곱으로 작아진다'고 홍보하지 않는다. 신뢰 모델 근거: https://slsa.dev/spec/v1.2/faq ; https://dwheeler.com/trusting-trust/

## 4. 지표와 실패 판정의 역설 — 분모와 누락 파일

### 4.1 재현성과 재검증 가능성의 분리

[제안] 사전 고정한 감사 대상 릴리스 집합 U(t0)에 대해 감사 시각 t에서 아래 수를 센다. 모든 N은 릴리스 또는 artifact-target 쌍의 개수이며, 모집단 단위는 시작 전에 고정한다.

- N0: 대상 전체 수, 과거에는 성공했으나 지금 자료가 사라진 항목도 포함.
- Nr: 승인 소스, 모든 필수 입력 및 원본 산출물을 회수하고 digest를 확인한 수.
- Nb: 회수한 자료로 실제 빌드를 완료한 수.
- Nv: 원본 전체 출력 집합과 엄격한 바이트 일치가 확인된 수.
- Nu: 미시도·미회수 등 현재 판정 불가 수(원인을 추가로 분리).
- Ndec: 당시 정책과 검토/시험 원자료로 당시 판정을 회복한 수.

$$
r_{\rm recover}(t)=N_r/N_0,\quad
r_{\rm build|recover}(t)=N_b/N_r,\quad
r_{\rm match|build}(t)=N_v/N_b
$$

$$
r_{\rm verified}(t)=N_v/N_0
=r_{\rm recover}(t)r_{\rm build|recover}(t)r_{\rm match|build}(t),
\qquad r_{\rm decision}(t)=N_{\rm dec}/N_0 .
$$

분모 0이면 not found 또는 NA로 기록하고 100%라고 쓰지 않는다. 위 곱셈 등식은 세 집합이 완전히 중첩되고 동일 모집단을 측정했을 때만 성립한다. 모든 비율은 단위 없음, 백분율은 ×100. 원본이 없는 경우 빌드는 가능하더라도 strict verified는 성립하지 않는다. 설계 근거: https://arxiv.org/pdf/2607.01890 ; https://link.springer.com/article/10.1007/s10664-022-10117-6 ; https://link.springer.com/article/10.1007/s10664-024-10530-z

실패·미회수 원인이 겹치면 최초 실패 단계 또는 명시적으로 중복 허용한 원인표를 쓰고 합계를 혼동하지 않는다. 장기간의 회수 곡선에는 같은 고정 코호트를 사용한다. 새 릴리스만 계속 추가되는 전체 시스템의 성공률이 상승하더라도 고정한 역사적 코호트의 회수율은 내려갈 수 있다. 이 차이는 F-Droid 연구의 over time과 in time 구분에서 직접 배울 수 있다(https://doi.org/10.1145/3820002.3828593).

### 4.2 출력 집합 오류

[제안] O*를 승인된 원본 산출물의 이름·플랫폼·역할 집합, O_i를 재빌드 산출물 집합으로 두고, 경로 p에 해당하는 원래 바이트의 해시를 h*(p), h_i(p)로 정의한다.

$$
n_{\rm missing}=|O^*\setminus O_i|,\quad
n_{\rm extra}=|O_i\setminus O^*|,\quad
n_{\rm diff}=\sum_{p\in O^*\cap O_i}\mathbf 1[h_i(p)\ne h^*(p)].
$$

$$
Q_{\rm complete}=\mathbf 1[n_{\rm missing}=n_{\rm extra}=n_{\rm diff}=0].
$$

개수 단위는 파일 또는 사전 정의한 descriptor. 부수 로그를 비교 대상 밖으로 둘 경우 사전에 정한 역할 규칙으로 명시한다. 교집합에 대한 일치 비율만 계산하면 필수 파일 누락이 은폐된다. 공집합의 모든 원소가 같다는 식의 공허한 참도 배포 승인에 쓰면 안 된다(승인 출력 집합은 실제로 존재하고 비어 있지 않음을 별도 검사). 근거: https://arxiv.org/abs/2608.27125 ; https://reproducible-builds.org/docs/definition/

### 4.3 정규화 비교가 실패를 가릴 수 있다

[확립-관측] Aman Sharma, Benoit Baudry, Martin Monperrus (2025 arXiv 공개, FSE 2026 Journal-First 발표), Causes and Canonicalization of Unreproducible Builds in Java. 학회 원문 초록에서 Java bytecode를 포함한 비재현 산출물 936개 중 jNorm이 275개(29.38%)를 정규화했으며 Chains-Rebuild는 12,803개 중 3,405개(26.60%)에 성공했다고 보고한다. 논문은 OSS-Rebuild의 정규화 성과도 9.41%로 보고하지만 이 보고서에서는 그 분모의 독립 검증은 not found로 둔다. 출처: https://arxiv.org/abs/2504.21679 ; https://conf.researchr.org/details/fse-2026/fse-2026-journal-first/10/Causes-and-Canonicalization-of-Unreproducible-Builds-in-Java ; https://ieeexplore.ieee.org/document/11223991

[논쟁/한계] 정규화가 불일치 원인을 진단하는 데 유용하다는 실증은 정규화된 일치가 원본 바이트 일치와 동급이라는 근거가 아니다. 특히 정규화 함수 N이 어떤 바이트를 제거하면 N(a)=N(b)인 원본 a≠b가 존재할 수 있다.

$$
Q_N=\mathbf 1[H(N(A))=H(N(A^*))],\qquad
Q_{\rm strict}=\mathbf 1[H(A)=H(A^*)].
$$

일반적으로 Q_N=1은 Q_strict=1을 함의하지 않는다. 정규화가 위험한 변경을 모두 보존한다는 TAKT 전용 정리·실험은 not found. 따라서 원본 불일치 상태를 유지하고, 변경을 설명한 뒤 제한된 동등성으로만 별도 승인한다. 이 또한 설명할 수 없는 원본 불일치를 승인하자는 권고가 아니다. 근거: https://reproducible-builds.org/docs/definition/ ; https://arxiv.org/abs/2504.21679

### 4.4 검증자의 음성 대조 실패율

[제안] 사전에 허용된 양성 사례 집합 P, 반드시 차단할 음성 사례 집합 N을 정한다.

$$
\operatorname{FAR}=\frac{\#\{x\in N:V(x)=\mathrm{accept}\}}{|N|},\quad
\operatorname{FRR}=\frac{\#\{x\in P:V(x)\ne\mathrm{accept}\}}{|P|}.
$$

FAR는 거짓 승인율, FRR은 정상 사례 거절/보류율이다. unknown은 음성 대조에서 승인되지 않은 것으로 세되 unknown 개수를 별도 표시한다. 위 식은 보안 시험 세트의 단위 없는 관측 비율이다. 공격 모집단의 확률과는 다르다. 필수 음성 대조에서 FAR=0을 요구하는 것은 설계 계약이며 보편적인 안전성 보증이 아니다. 공통 원인·누락 증거·정책 변조 사례를 테스트하지 않으면 FAR가 부당하게 낮아질 수 있다. 출처 및 설계 도출: https://slsa.dev/spec/v1.2/threats ; https://slsa.dev/spec/v1.2/verifying-artifacts

## 5. 표준 도구와 독립 재빌드의 실제 한계, 그리고 반대 결론이 성립하는 경우

| 공개 문서·도구 | 관행/강점 | 실패 조건과 추가 검증 |
|---|---|---|
| Reproducible Builds - Volatile inputs | 외부 재료를 없애거나 체크섬 및 백업으로 보존, Debian snapshot 활용 | 체크섬만으로 소실된 재료를 복구할 수 없음. 실제 회수 훈련 필요. https://reproducible-builds.org/docs/volatile-inputs/ |
| F-Droid Verification Server 및 APK 검증 | 독립 재빌드 결과와 upstream 서명을 검증, APK 서명 복사 방식 사용. 동일성을 확인하지 못하면 해당 upstream APK를 게시하지 않는 경로가 있음 | APK 서명 규격에 특화. 이후 빌드 가능성은 별도이며 실제 2026 연구에서 회귀. https://f-droid.org/docs/Reproducible_Builds/ ; https://doi.org/10.1145/3820002.3828593 |
| AROMA+ | 공개 Maven 릴리스에서 원래 입력 및 환경을 자동 회수·추론하는 연구 도구 | 자동 추론 실패·출력 누락·표본 선택 존재. 추론한 레시피는 당시 관측된 provenance가 아니다. https://arxiv.org/abs/2608.27125 |
| reprotest / diffoscope / rebuilderd | 환경 변화 시험 / 구조적 차이 분석 / 배포 패키지 재빌드 | 두 컨테이너를 생성해도 공통 관리자·공유된 입력 오염을 제거하지 않음. 재빌드가 원본을 비교했는지 및 모든 출력이 있는지 확인. https://salsa.debian.org/reproducible-builds/reprotest ; https://diffoscope.org/ ; https://github.com/kpcyrd/rebuilderd ; https://slsa.dev/spec/v1.2/faq |
| SLSA 및 GitHub attestation | 출처 주장과 서명된 산출물의 연결 | 빌더 자체의 사실성 및 소비자 정책 의존, 재료 목록 완전성 미보장. https://slsa.dev/spec/v1.2/build-provenance ; https://github.com/github/docs/blob/main/content/actions/concepts/security/artifact-attestations.md |
| TUF(The Update Framework) | 배포 계층의 만료, 롤백, freeze, 서로 다른 시점 메타데이터 혼합 위협을 별도로 처리 | 빌드 provenance 또는 기능 타당성의 대체물이 아님. https://theupdateframework.github.io/specification/latest/ |

[확립-규격] TUF Specification v1.0.36(열람본, 2026-08-05, 편집 Justin Cappos, Trishank Karthik Kuppusamy, Joshua Lock, Marina Moore, Lukas Pühringer)은 업데이트 시스템에서 오래된 정상 메타데이터의 재제공과 서로 맞지 않는 메타데이터의 조합을 별개 공격 유형으로 취급한다. 따라서 과거에 정상 서명한 산출물의 서명이 지금도 수학적으로 검증된다고 최신 릴리스 승인인 것은 아니다. 출처: https://theupdateframework.github.io/specification/latest/

[논쟁/한계] 반대 결론도 다음 조건에서 성립한다. (1) 출처가 충분히 신뢰되고 대상이 재현을 기술적으로 지원하지 않는 비공개 상용 toolchain일 때 완전 비트 재현을 모든 릴리스의 의무로 두는 것은 비용 대비 합리적이지 않을 수 있다. SLSA 자체는 독립 재빌드를 필수로 하지 않는다. (2) 별도 코드 서명 타임스탬프나 패키지 서명이 의도적으로 변하는 경우 서명 전후 비교 경계를 명확히 설정하고 실제 최종 배포 파일의 서명/해시를 검증하는 것이 무조건 전체 원본 불일치로 제품을 영구 중단하는 것보다 유용할 수 있다. 다만 이를 strict 전체 원본 일치라고 부르지 않는다. (3) 의존성이 사라질 수 있지만 저장한 원본 산출물의 해시를 검증하는 과거 무결성 명제는 여전히 유효할 수 있다. 당시의 진위, 현재 재실행 가능성, 현재 승인 여부를 분리하는 이유이다. 근거: https://slsa.dev/spec/v1.2/faq ; https://reproducible-builds.org/docs/definition/ ; https://f-droid.org/docs/Reproducible_Builds/ ; https://doi.org/10.1145/3820002.3828593

위 조건에서 자체 정책은 예외 승인과 범위 제한을 명시한다. 설명되지 않은 산출물 불일치 및 허용되지 않은 입력 변경은 여전히 거절한다. 예외의 최적 빈도·비용 임계값·필요 독립 빌더 수에 대한 TAKT 계측은 not found.

## 6. 직접 실행한 반증 실험 — 두 격리 환경이 동시에 거짓 통과하는 경우

### 6.1 실험 범위 및 사전 설정

[실측] Linux x86_64, Git 2.47.3, OpenSSL 3.5.5, BusyBox 및 그 동적 라이브러리를 사용해 임시 Git 저장소에 하나의 고정 리비전을 만들었다. 실제 제품 저장소를 빌드하거나 변경하지 않았다. 각 실행마다 별도의 파일시스템 트리를 만들고 unshare -Urn과 chroot, 초기화된 환경(env -i)을 사용했다. 네트워크 namespace와 파일시스템 격리를 사용했지만 동일 호스트·커널·도구·관리 주체이므로 진정한 독립 빌드 서비스 검증은 아니다. 의존성은 version과 scale을 가진 작은 텍스트 파일, 산출물은 scale 값을 포함한 작은 파일이다. 시간 교란은 소스 mtime(Unix epoch 초), 경로 교란은 chroot 내부의 절대 소스 경로이고 실제 wall clock을 변경하지 않았다.

실험 리비전 및 소스:
- Git SHA-1 commit: 2fb62c23d0a075d4338fdedd85fc075e73af5534
- git archive --format=tar SHA-256: 99c55b5e2eacb9b011de599016f75e6335a01c0963cb5507777ef449065a3441
- dependency v1 내용: version=1 및 scale=2, 각각 LF 끝. v2는 version=2 및 scale=3, v2same은 version=2 및 scale=2.
- 1767225600과 1790000000(초)의 두 mtime, /src/a 및 /different/b의 두 경로. SOURCE_DATE_EPOCH=1767225600 고정.
- 두 빌드의 명령·target·mode·의존성 등은 승인 manifest에서 정의한다. 시간과 경로는 비본질적 환경 교란으로 선언하고, mode=time 및 mode=path는 의도적으로 이를 출력에 누출하는 별도 시험이다.

본 절 결과 출처: 이번 채팅에서 실행한 fixture, 본 파일의 §6.4 코드 및 기록(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-critic.md). 설계 근거: https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/build-provenance

### 6.2 관측 결과 — 원본 기준과 공통 오염 대조

| 실행 | 입력/mode | mtime / 경로 | 종료 코드 | 결과 내용(LF 생략 표기) |
|---|---|---|---:|---|
| A | v1 / clean | 첫 시각 / 첫 경로 | 0 | scale=2 |
| B | v1 / clean | 둘째 시각 / 둘째 경로 | 0 | scale=2 |
| T1 | v1 / time | 첫 시각 / 첫 경로 | 0 | scale=2;1767225600 |
| T2 | v1 / time | 둘째 시각 / 첫 경로 | 0 | scale=2;1790000000 |
| P1 | v1 / path | 첫 시각 / 첫 경로 | 0 | scale=2;/src/a |
| P2 | v1 / path | 첫 시각 / 둘째 경로 | 0 | scale=2;/different/b |
| C | v2 / clean | 첫 시각 / 첫 경로 | 0 | scale=3 |
| D | v2 / clean | 둘째 시각 / 둘째 경로 | 0 | scale=3 |
| U | v2same / clean | 둘째 시각 / 둘째 경로 | 0 | scale=2 |
| M | 의존성 없음 / clean | 첫 시각 / 첫 경로 | 1 | 산출물 없음 |

아래는 실제 측정 SHA-256 전체(16진수). manifest는 실제 입력을 별도 외부 드라이버가 확인한 결과이며 완전한 일반 입력 계측기로 과장하지 않는다.

| 실행 | 실제 입력 manifest SHA-256 | 산출물 SHA-256 |
|---|---|---|
| A/B | 70632dcd997a9bf529f7171b6e5571310440286afbfc64f228aa285d5cda2255 | 8ecea5285082d26dbfb1a233b88fa294bf96702aacf3da8aa566a38cd508f809 |
| T1 | 68672308e2038769a9a6d59494c67759d121bf72ba55968ef9d08b2666937b27 | 696e447a0ec87665a2db7d2e1d4b5af5cd2c61eb2aa8b4152e928dafcacb8b18 |
| T2 | 68672308e2038769a9a6d59494c67759d121bf72ba55968ef9d08b2666937b27 | 2cc2a35fc8f106fccc1dec06c9ea7d0dc0afae03f1134ad32be9ebc0fdcb56d5 |
| P1 | ddcbb8ca2cb2b3837991f99cfaa8db491f62f2c24710fad35b9d391e4c0ee51e | cef274be0a46b2abc17eb12bbc5ee124f8c8c0eb808c5667eaa3c54d621219cd |
| P2 | ddcbb8ca2cb2b3837991f99cfaa8db491f62f2c24710fad35b9d391e4c0ee51e | 2f8e33cb299c97ffab4b06d8c5a0ac0dc414a9fdf9aadc3c6b9825546af7fee1 |
| C/D | 915a75150b1b54bcf43ea0e44af0d002c1c608eb05b52616c20c2a160378033c | f4106bfa77cf1a63ee7abe97ede32c72ced75dea0647bb2bdd13eb27f1002e37 |
| U | a2e2f008edd5caea6cf9cda38cca43a51e4f8ed0b1a75579b97b4d5bfad4e78d | 8ecea5285082d26dbfb1a233b88fa294bf96702aacf3da8aa566a38cd508f809 |
| M | 21c77e4091b2c258133e08678707dff537b72a0cfb1cbcde02726cacfa1a0f33 | not found (빌드 실패) |

| 의존성 | SHA-256 |
|---|---|
| v1 | 174656730cf6087e85192115e6bc1c80e4f46cbb6b03c4c282412e38d25b5812 |
| v2 | 55bd0254b5b43b7f57022f46bd72b9f502c006dbea2a1e48ecee0d7b094aa12a |
| v2same | d636bd9fea2a0f88775ce6aee56864a4b9e4cbb4f2bc62d8249430d9120af896 |

해석:

- A/B: 정상 동일 입력, 시간과 경로가 달라도 동일 결과. 표본 1쌍일 뿐이다.
- T1/T2 및 P1/P2: 각 쌍의 선언 입력 지문은 동일하나 산출물 차이 검출. 고정 SOURCE_DATE_EPOCH만 설정해도 이를 무시하는 도구의 시간 누출은 막지 못한다.
- C/D: 둘은 서로 완전 일치하나 승인 A와 불일치. 두 빌더가 공유한 변경 dependency를 사용하면 재현 성공이라는 사실은 여전히 참이지만 승인 입력의 재현이라는 주장에는 거짓이다.
- U: 실제 dependency 지문은 다르나 A와 산출물 지문 동일. 원본 digest 검사는 입력 변경을 탐지하지 못한다.
- M: 원본 소스는 회수했으나 의존성이 없어서 재빌드 자체가 실패. 원본 불일치와 별도 상태로 유지한다.

출처: 위 §6.1의 직접 실행 및 본 파일 §6.4.

### 6.3 정상 서명을 가진 거짓 주장 — 실제 서명 검증

[실측] 임시 Ed25519 키를 chroot 외부에 생성했다. 각 사례에서 builder 문자열, 입력 주장, 실제 해당 산출물 digest, 릴리스 epoch를 담은 JSON에 그 키로 정상 서명하고 같은 공개키로 openssl pkeyutl -verify를 실행했다. 이는 잘못된 주장도 정상 서명될 수 있음을 보이는 로컬 fixture이지 SLSA/DSSE 증명 또는 운영 서명 키 침해 실험이 아니다. epoch는 예제의 단조 릴리스 승인 번호이고 물리 시간 단위는 없다. 현재 승인 번호를 2로 설정했다. C/D/U는 실제 입력이 바뀌었는데 승인 A의 입력 지문을 주장하는 의도적 음성 대조이다.

| 대조 | 서명 | subject | 주장 입력=A | 실제 입력=A | 원본=A | 현재 epoch | 약한 판정 | 강화 판정 |
|---|---|---|---|---|---|---|---|---|
| A 정상 | 참 | 참 | 참 | 참 | 참 | 참 | 통과 | 통과 |
| B 정상 | 참 | 참 | 참 | 참 | 참 | 참 | 통과 | 통과 |
| C 거짓 입력, v2 | 참 | 참 | 참 | 거짓 | 거짓 | 참 | 통과 | 거절 |
| D 거짓 입력, v2 | 참 | 참 | 참 | 거짓 | 거짓 | 참 | 통과 | 거절 |
| U 거짓 입력, v2same | 참 | 참 | 참 | 거짓 | 참 | 참 | 통과 | 거절 |
| rollback (A, epoch=1) | 참 | 참 | 참 | 참 | 참 | 거짓 | 통과 | 거절 |
| honest_changed (C, 실제 v2 주장) | 참 | 참 | 거짓 | 거짓 | 거짓 | 참 | 거절 | 거절 |

약한 판정은 표의 첫 3개 검사 AND, 강화 판정은 표의 6개 검사 AND이다. 이 표에서는 독립성/closure 및 운영 배포 검사를 하지 않았으므로 §3의 전체 V_gate가 통과했다고 쓰지 않는다.

- 정상 2건: 약한/강화 판정 모두 2/2 통과, fixture FRR=0/2.
- 음성 5건: 약한 판정 FAR=4/5=80%, 강화 판정 FAR=0/5=0%. 표본은 조사자가 의도적으로 만든 고정 대조군으로 실제 제품 공격 확률 추정 불가.
- C/D의 상호 digest 일치와 U의 기준 digest 일치까지 추가해도 모든 음성 사례를 거절할 수 없고, 승인 정책의 현재성 및 실제 입력 관측이 필요하다.
- 강한 verifier도 실제 입력 manifest를 거짓으로 제공받거나 기대값 정책을 통째로 수정당하면 잘못 통과할 수 있다. 이 추가 사례는 이 fixture에서 실제 계측하지 않았다(not found). §3과 §7의 운영 실험에 반영한다.

출처: 본 파일 §6.4 직접 실행; 해석의 규격 근거 https://slsa.dev/spec/v1.2/threats ; https://slsa.dev/spec/v1.2/build-provenance ; https://theupdateframework.github.io/specification/latest/

### 6.4 재현 코드 (실행한 Python 드라이버)

다음 코드는 이 조사에서 직접 실행했다. Linux의 root 또는 적절한 namespace/chroot 권한, Git, tar, BusyBox, OpenSSL, 해당 경로의 공유 라이브러리가 필요하다. 운영 환경이 아니라 별도 테스트 환경에서 실행한다. 모든 작업은 임시 디렉터리에서 하고 종료 시 정리한다. 다른 도구/라이브러리/아카이브 버전에서는 입력 manifest digest가 변할 수 있다. canon은 이 제한된 fixture용 직렬화이지 범용 JSON 정규화 표준 구현이 아니다. 실제 키는 매번 임시 생성한다.

~~~python
import hashlib, json, os, pathlib as p, shutil, subprocess as s, tempfile
with tempfile.TemporaryDirectory(prefix='x062critic-') as tmp:
 root=p.Path(tmp); repo=root/'repo'; repo.mkdir()
 def run(a,**k): return s.run(a,check=True,stdout=s.PIPE,stderr=s.PIPE,**k).stdout
 def H(x): return hashlib.sha256(x).hexdigest()
 def hashfile(f): return H(f.read_bytes())
 def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
 (repo/'build.sh').write_text('''#!/bin/sh
set -eu
scale=$(sed -n 's/^scale=//p' /input/dep)
printf 'scale=%s\\n' "$scale" > /out/artifact
case "$MODE" in
  clean) ;;
  time) stat -c %Y "$1/build.sh" >> /out/artifact ;;
  path) printf '%s\\n' "$1" >> /out/artifact ;;
  *) exit 2 ;;
esac
''')
 env=dict(os.environ,GIT_AUTHOR_NAME='Fixture',GIT_COMMITTER_NAME='Fixture',
 GIT_AUTHOR_EMAIL='fixture@example.invalid',GIT_COMMITTER_EMAIL='fixture@example.invalid',
 GIT_AUTHOR_DATE='2026-01-01T00:00:00Z',GIT_COMMITTER_DATE='2026-01-01T00:00:00Z')
 run(['git','init','-q','--object-format=sha1',str(repo)])
 run(['git','-C',str(repo),'add','.'])
 run(['git','-C',str(repo),'commit','-qm','fixture'],env=env)
 rev=run(['git','-C',str(repo),'rev-parse','HEAD']).decode().strip()
 source=run(['git','-C',str(repo),'archive','--format=tar',rev]); sd=H(source)
 libs=['/lib/x86_64-linux-gnu/libresolv.so.2','/lib/x86_64-linux-gnu/libc.so.6','/lib64/ld-linux-x86-64.so.2']
 runtime={x:hashfile(p.Path(x)) for x in ['/usr/bin/busybox']+libs}
 rows={}; deps={'v1':b'version=1\nscale=2\n','v2':b'version=2\nscale=3\n','v2same':b'version=2\nscale=2\n'}
 def build(name,path,mtime,dep,mode='clean'):
  fs=root/name; fs.mkdir()
  for a in ['/usr/bin/busybox']+libs:
   b=fs/('bin/busybox' if a.endswith('busybox') else a.lstrip('/'))
   b.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(a,b); b.chmod(0o755)
  for x in ['sh','sed','stat']: (fs/'bin'/x).symlink_to('busybox')
  src=fs/path.lstrip('/'); src.mkdir(parents=True)
  run(['tar','-xf','-','-C',str(src)],input=source)
  os.utime(src/'build.sh',(mtime,mtime)); (fs/'input').mkdir(); (fs/'out').mkdir()
  if dep is not None: (fs/'input/dep').write_bytes(deps[dep])
  cmd=['unshare','-Urn','chroot',str(fs),'/bin/busybox','env','-i',
       'PATH=/bin','TZ=UTC','LC_ALL=C','SOURCE_DATE_EPOCH=1767225600',
       'MODE='+mode,'/bin/sh',path+'/build.sh',path]
  proc=s.run(cmd,stdout=s.PIPE,stderr=s.PIPE); artifact=fs/'out/artifact'
  manifest={'rev':rev,'source':sd,'recipe':hashfile(src/'build.sh'),
    'dependency':hashfile(fs/'input/dep') if dep else None,'runtime':runtime,
    'target':'linux/x86_64','mode':mode,'epoch':1767225600}
  rows[name]={'dep':dep,'mode':mode,'path':path,'mtime':mtime,'input':H(canon(manifest)),
    'artifact':hashfile(artifact) if proc.returncode==0 else None,'exit':proc.returncode,
    'bytes':artifact.read_text() if artifact.exists() else None}
  return rows[name]
 a='/src/a'; b='/different/b'; t1=1767225600; t2=1790000000
 A=build('A',a,t1,'v1'); B=build('B',b,t2,'v1')
 build('T1',a,t1,'v1','time'); build('T2',a,t2,'v1','time')
 build('P1',a,t1,'v1','path'); build('P2',b,t1,'v1','path')
 C=build('C',a,t1,'v2'); D=build('D',b,t2,'v2')
 U=build('U',b,t2,'v2same'); build('M',a,t1,None)
 key=root/'key.pem'; pub=root/'pub.pem'; payload=root/'payload'; sig=root/'sig'
 run(['openssl','genpkey','-algorithm','ED25519','-out',str(key)])
 run(['openssl','pkey','-in',str(key),'-pubout','-out',str(pub)])
 def check(x,claim_input,epoch=2):
  claim={'builder':'fixture','input':claim_input,'artifact':x['artifact'],'release_epoch':epoch}
  payload.write_bytes(canon(claim))
  run(['openssl','pkeyutl','-sign','-rawin','-inkey',str(key),'-in',str(payload),'-out',str(sig)])
  ok=s.run(['openssl','pkeyutl','-verify','-rawin','-pubin','-inkey',str(pub),
            '-in',str(payload),'-sigfile',str(sig)],stdout=s.DEVNULL,stderr=s.DEVNULL).returncode==0
  return {'sig':ok,'subject':claim['artifact']==x['artifact'],'claimed_input':claim_input==A['input'],
          'measured_input':x['input']==A['input'],'original':x['artifact']==A['artifact'],'fresh':epoch==2}
 checks={n:check(rows[n],A['input']) for n in ['A','B','C','D','U']}
 checks['rollback']=check(A,A['input'],1); checks['honest_changed']=check(C,C['input'])
 print(json.dumps({'rev':rev,'source':sd,'runtime':runtime,'dep_hashes':{k:H(v) for k,v in deps.items()},
                   'rows':rows,'checks':checks},indent=2))
~~~

실제 도구 바이트 SHA-256:

| 파일 | SHA-256 |
|---|---|
| /usr/bin/busybox | eb7c19bbe1311b43608fc0ae032abc87bd3122fe895a5dec54261d0d1feff19f |
| /lib/x86_64-linux-gnu/libresolv.so.2 | d41dd4adacf5a35df426461dd8a92d7bdd5ba29bb61a1c3531bec0ada386f8dd |
| /lib/x86_64-linux-gnu/libc.so.6 | fa430b8f298f817a266046af84a77533185ad6fc4406c7d3787b5a0a0c207826 |
| /lib64/ld-linux-x86-64.so.2 | 438c546d8e8cc48496bf3a95f753051afd9db66a629a74e31a9ded71586b56e0 |

출처: 이 파일 자체의 합성 실험(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-critic.md). 독립 제3자 반복 결과 not found.

## 7. 실제 개발 기록에서 추가로 강제할 실패 주입과 선택 재검증 계약

### 7.1 배포 직전 증거를 검사하는 순서

[제안] 일반 조사에서 제안한 정상적인 provenance 필드 및 빌드 해시를 그대로 사용하되, 다음 실패 지점을 중심으로 별도의 gate를 추가한다.

| 단계 | 보일 수 있어야 하는 것 | 실패 모드 및 승인 조건 |
|---|---|---|
| 승인 원자료 | source commit, Git tree 및 실제 입력 archive digest, reviewer 결정 원문 및 기대값 정책 digest | 에이전트가 요약만 생성했거나 source 링크가 다른 revision을 가리키면 unknown/거절 |
| 빌드 입력 | 실제 해석된 dependency와 도구/recipe digest, 승인 manifest, 접근 정책 및 누락 관측 범위 | 증명자가 자기 주장만 제출했으면 별도 입력 관측 증거 요구 |
| 빌더 | signer/issuer, builder ID, 제어 평면 및 권한 경계, 별도 재빌더가 공유하는 구성요소 | 같은 호스트나 동일 서비스의 별도 job을 진정 독립이라고 표시하지 않음 |
| 산출물 | 승인 예상 출력 집합, candidate 바이트 digest, 각 독립 재빌드 digest, mismatch 원문 | 두 rebuild의 상호 일치뿐 아니라 원본 후보 및 전체 출력 일치 검사 |
| 검증 정책 | 정책·verifier 버전 및 신뢰 루트, 입력 기대값에 대한 별도 승인 | producer/agent가 허용값을 스스로 변경하면 gate 거절 |
| 배포 | 승인 candidate digest, 현재 허용 릴리스 및 실제 배포/런타임 읽기 결과 | 태그 변경·과거 릴리스 재생·설정/모델 교체를 검출 |

설계 근거: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/threats ; https://theupdateframework.github.io/specification/latest/ ; https://arxiv.org/abs/2608.27125

### 7.2 기존 일반 조사보다 확대할 실패 주입 매트릭스

아래는 운영 제품에서 아직 실행하지 않은 사전 등록 제안이다(실제 결과 not found). 변경할 리비전과 기대값을 빌드 전에 봉인하고, 결과를 보고 기준을 수정하지 않는다. 정상 조건(동일 source/dependency/recipe, 시간/경로 교란)과 의도적으로 승인 입력이 달라진 음성 조건을 같은 재현율 분모에 합치지 않는다.

| ID | 조건 | 관측할 결과 및 거절 기준 | 근거 URL |
|---|---|---|---|
| C01 | 두 격리 환경, 같은 pinned commit/target/inputs. clock, mtime, path를 각각 바꿈 | 정상 원본 전체 일치. 어느 하나 unexplained mismatch이면 거절 | https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq |
| C02 | 두 빌더가 동시에 변경된 dependency version/bytes 사용. 기존 승인 manifest 유지 | 상호 일치만 통과하고 승인 입력 및 원본 비교는 거절해야 함 | https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/build-provenance |
| C03 | version만 바뀐 dependency 또는 미사용 모델 입력, 출력은 그대로 | 원본 digest가 일치해도 승인 입력 변경 검사 거절 | https://slsa.dev/spec/v1.2/build-provenance ; 본 파일 §6 |
| C04 | 소스 묶음과 Git tree가 다른 경우, 빌드가 생성하는 추가 입력의 출처 불명 | source archive 검증 또는 입력 closure 거절 | https://www.openwall.com/lists/oss-security/2024/03/29/4 |
| C05 | 동일 예상 출력 중 FMU/모델 파일/플랫폼 파일 하나가 생성되지 않음 | 출력 missing, 비교 가능한 나머지가 같아도 거절 | https://arxiv.org/abs/2608.27125 |
| C06 | 환경 내 시간/경로 변경이 일부 코드/계수 차이를 동반 | 구조적 diff와 원본 digest 차이를 남기고 설명 불가하면 거절 | https://reproducible-builds.org/docs/definition/ ; https://diffoscope.org/ |
| C07 | 이전 승인 아티팩트 및 정상 서명 기록을 현재 릴리스 대신 제시 | 과거 기록 자체의 서명은 유효할 수 있으나 현재 승인/배포 정책은 거절 | https://theupdateframework.github.io/specification/latest/ |
| C08 | 승인 manifest·정책 기대값을 에이전트 또는 producer가 단독 변경한 뒤 검증 | 독립 승인 경계에서 거절, 정책 변경 사유·전후 digest 감사 | https://slsa.dev/spec/v1.2/threats#verification-threats |
| C09 | dependency 원문 및 원본 결과 파일을 테스트 보관소에서 의도적으로 하나씩 제거 | historical_verified는 보존하되 현재 recoverability/decision recovery는 unknown/실패; 신규 출시 거절 | https://reproducible-builds.org/docs/volatile-inputs/ ; https://doi.org/10.1145/3820002.3828593 |
| C10 | 태그는 그대로, 외부 workflow action의 실제 commit 변경 | workflow 및 전이 의존성 검사 거절 | https://github.com/advisories/GHSA-mrrh-fwg8-r2c3 ; https://docs.github.com/en/actions/reference/security/secure-use |
| C11 | 빌드 결과는 동일하나 테스트 데이터·판정 기준·실행 환경을 변경 | source/artifact 동일성 통과와 별개로 과거 시험 현재성 stale | https://link.springer.com/article/10.1007/s10664-024-10530-z |
| C12 | 정상 서명을 새로 발급했으나 승인 입력 주장을 실제와 다르게 제공 | claim만 비교하면 통과할 수 있으므로 독립 입력 관측 및 원본 검사로 거절 | https://slsa.dev/spec/v1.2/build-provenance ; 본 파일 §6 |
| C13 | 재빌더 두 개의 공유 캐시·동일 파이프라인·관리 자격 증명 사용을 확인 | 독립성 술어 unknown/false; 독립 재빌드 보증 부여 금지 | https://slsa.dev/spec/v1.2/faq |

### 7.3 개발 지식 그래프의 선택 재검증: 증거 부재를 영향 없음으로 해석하지 않는다

[제안] 이미 배포된 제품을 매 수정마다 무조건 전량 빌드/재검증해야 한다는 결론도 피한다. 단, 영향 분석의 신뢰 경계에 조건을 둔다. G는 불변 버전의 근거 엔터티, build/use/review/test/deploy 관계로 구성된 그래프이고 Δ는 변경된 source, dependency, recipe, policy, test fixture 등의 지문 집합이다. R_G(Δ)는 그래프의 영향을 받는 증거 노드 집합이다.

$$
\operatorname{Revalidate}(e,\Delta)=
\mathbf 1[e\in R_G(\Delta)]\ \lor\
\mathbf 1[\operatorname{Closure}(e,G)=\mathrm{unknown}]
\ \lor\ \mathbf 1[\neg\operatorname{CurrentPolicy}(e)].
$$

지표는 불리언이며 Closure는 해당 노드의 관련 의존관계가 충분히 관측되었는지 평가하는 제안 술어이다. 이는 실제로 빠진 의존성을 모두 찾을 수 있다는 정리가 아니다. 관계 누락이 의심되면 더 넓은 재검증으로 전환한다. 검사 정책이나 신뢰 루트만 바뀌면 소스가 같아도 해당 승인 판정을 다시 계산한다. 의존성의 내용이 같고 검토된 변경 범위가 해당 근거에 닿지 않으며 closure가 입증된 경우에는 과거 시험 증거를 조건부 재사용할 수 있다. 도출 근거: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/threats ; https://link.springer.com/article/10.1007/s10664-024-10530-z

판정 상태(제안):

| 상태 축 | 가능한 값 | 서로 대체 불가한 이유 |
|---|---|---|
| historical integrity | verified_at_t0 / invalid / unknown | 과거의 검증 사실은 현재 재빌드 실패로 자동 삭제하지 않음 |
| recovery | recoverable / missing / untested | 링크 존재와 실제 바이트 회수는 다름 |
| current provenance | verified / rejected / unknown | 증명과 실제 입력 및 정책을 지금 검증 |
| current reproduction | strict_match / explained_difference / unexplained_mismatch / build_failed / not_attempted | 재빌드 실패와 불일치가 다른 실패 |
| current test validity | current / stale / unknown | 산출물 동일성 및 과학·기능 시험은 다른 명제 |
| deployment | not_observed / matches / mismatch | 배포 전에 실제 실행 상태가 확인됐다고 표시하지 않음 |
| decision recovery | recovered / contradictory / missing / untested | 당시 원자료 및 정책으로 결론을 재계산할 수 있는지 |

근거: https://doi.org/10.1145/3820002.3828593 ; https://link.springer.com/article/10.1007/s10664-022-10117-6 ; https://link.springer.com/article/10.1007/s10664-024-10530-z ; https://slsa.dev/spec/v1.2/verifying-artifacts

## 8. 남은 불확실성 및 조사 한계

| 질문 | 판정 |
|---|---|
| TAKT 실제 배포 산출물과 승인 source/inputs 일치 여부 | not found — 공식 리비전/빌드 명령/배포 증거 미제공 |
| 두 독립 관리 도메인의 실제 제품 재빌드 | not found — 이번 실행은 동일 호스트의 파일시스템 및 네트워크 namespace 격리 |
| 실제 SLSA verifier에서 공급망 변조/폐기/정책 변경을 모두 시험한 결과 | not found — 로컬 Ed25519 서명 fixture 및 검증 계약만 실측 |
| 운영 제품의 시간·경로·dependency 불일치율, 정규화의 false acceptance, 재검증 비용 | not found — fixture의 비율을 제품 확률로 사용하지 않음 |
| 실제 공격률 또는 재현 빌더 상관계수, 비용 대비 최적 독립 빌더 수 | not found — 설명용 모형만 제시 |
| 서명된 출처 증명을 검증하는 실제 조직 전체에 대한 무작위 대조 보안효과 연구 | not found — 규격, 사건 연구, 재빌드 관측을 인과 추정으로 혼동하지 않음 |
| 비트 재현에 성공한 시뮬레이터가 물리적으로 정확하다는 증거 | not found — 이 명제를 시험하지 않음 |
| F-Droid 원문 그림의 페이지 시각 검증 | PDF 텍스트 원문 및 본문 수치 확인, 스크린샷 요청은 캐시 오류로 실패. 그림에서만 얻을 수 있는 수치는 인용하지 않음 |
| AROMA+ 확장 논문의 최종 심사 결과, canonicalization 비교에서 OSS-Rebuild 9.41%의 독립 분모 검증 | not found — 전자는 공개 원고 상태, 후자는 학회 초록의 수치만 확인 |

연구 범위 선택: 기존 조사 원문과 겹치지 않도록 F-Droid 시간적 회귀, 과거 빌드/시험 재현 연구, AROMA+ 선택 편향, Java canonicalization의 한계, 실제 공급망 사건, DDC, TUF, verifier 기대값 변조를 중점적으로 추가하였다. F-Droid 논문의 HTML 열기는 실패했으나 PDF 원문 텍스트를 확보해 확인했다. xz 원문은 최초 도메인 열기에서 timeout이 있었으나 www 주소로 원문을 열었다. 이번 보고서의 신규 실험은 원래 일반 조사에서 했던 테스트를 그대로 재현한 것이 아니라, 유효한 서명으로 거짓 입력을 주장하는 경우와 두 격리 빌드의 공통 오염, 과거 승인 재생, 의존성 소실 대조를 더했다. 사용자가 실제 운영 빌드에 대한 리비전·명령을 지정하지 않았으므로 별도 작은 fixture를 선택했다. 제품 자체의 독립 재빌드는 미완료이다.

## 9. 최종 대응표 — 반대 증거가 우리 사례의 설계를 어떻게 바꾸는가

| 변경할 권고 | 지지하는 원문 URL |
|---|---|
| X062-C-R01. 과거 verified와 현재 recoverable을 별개 상태로 관리하고 실제 바이트를 백업·회수 시험 | https://doi.org/10.1145/3820002.3828593 ; https://reproducible-builds.org/docs/volatile-inputs/ |
| X062-C-R02. 검토·시험의 복구는 링크가 아닌 소스/시험 입력/실행 스크립트/로그/당시 정책 원문으로 확인 | https://link.springer.com/article/10.1007/s10664-022-10117-6 ; https://link.springer.com/article/10.1007/s10664-024-10530-z |
| X062-C-R03. 재현율의 분모를 고정하고 빌드 실패, 미회수, 미시도, 원본 불일치, 조건부 성공을 별도 보고 | https://arxiv.org/pdf/2607.01890 ; https://arxiv.org/abs/2608.27125 |
| X062-C-R04. 모든 출력 목록을 기준 원본과 비교하고 누락 파일을 거절. 정규화 일치와 원본 일치를 혼동하지 않음 | https://arxiv.org/abs/2608.27125 ; https://arxiv.org/abs/2504.21679 ; https://reproducible-builds.org/docs/definition/ |
| X062-C-R05. 정상 서명·source hash 주장 외에 실제 사용 입력을 독립 관측; 서명된 거짓 주장 음성 대조 | https://slsa.dev/spec/v1.2/build-provenance ; https://www.crowdstrike.com/en-us/blog/sunspot-malware-technical-analysis/ ; https://cloud.google.com/blog/topics/threat-intelligence/sunburst-additional-technical-details |
| X062-C-R06. 배포 tarball 및 외부 다운로드/CI action을 실제 바이트 또는 commit으로 고정하고 원문 차이를 검사 | https://www.openwall.com/lists/oss-security/2024/03/29/4 ; https://about.codecov.io/apr-2021-post-mortem/ ; https://github.com/advisories/GHSA-mrrh-fwg8-r2c3 |
| X062-C-R07. 두 빌드의 상호 일치가 아니라 승인 원본 일치와 공통 원인 독립성을 추가 검증; DDC는 필요한 경우 컴파일러에 별도 적용 | https://slsa.dev/spec/v1.2/faq ; https://doi.org/10.1145/358198.358210 ; https://dwheeler.com/trusting-trust/ |
| X062-C-R08. verifier 기대값과 신뢰 루트 변경을 별도 승인; 오래된 유효 서명을 현재 배포 승인으로 재생할 수 없게 함 | https://slsa.dev/spec/v1.2/threats ; https://theupdateframework.github.io/specification/latest/ |
| X062-C-R09. 빌드 동일성, 기능/물리 시험 현재성, 의사결정 재현성을 분리하고 추적 누락 시 선택 재검증 범위를 넓힘 | https://slsa.dev/spec/v1.2/build-provenance ; https://link.springer.com/article/10.1007/s10664-024-10530-z ; https://www.w3.org/TR/prov-dm/ |
| X062-C-R10. §7.2 음성 대조 전건 차단 및 정상 대조 통과. 실제 제품의 재현성 보증은 운영 검증까지 보류 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/threats ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-critic.md |
