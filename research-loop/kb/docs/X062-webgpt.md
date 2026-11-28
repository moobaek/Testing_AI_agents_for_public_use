---
id: X062-webgpt
question_id: X062
domain: development-management
source: webgpt
title: 독립 재빌드와 산출물 출처 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #39 — 검토한 소스와 실제 실행한 산출물이 동일한 계보를 갖는지 독립적으로 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X062 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X062 연구 보고서 — 검토된 소스와 빌드 입력으로부터 배포된 시뮬레이터 산출물의 동일성을 증명하는 방법

조사일: 2026-11-28. 대상: 에이전트 보조 개발 기록, 요구사항·시험·검토 결정·배포 산출물의 연결, 변경 후 선택적 재검증. 조사 방법: 일반 웹 검색, 규격 원문·공식 도구 문서·연구자 공개 논문 및 학회 발표 페이지 열람, 별도의 소형 검증용 빌드 실행. Deep Research 미사용.

## 0. 결론 및 조사 범위

**채택 권고: 검토 소스 지문 + 완전한 빌드 입력 지문 + 실제 산출물 지문 + 신뢰된 빌더의 서명 출처 증명 + 독립 재빌드 증거 + 실제 배포 지문을 하나의 배포 승인 계약으로 묶는다.** 개발 기록에 Git 커밋 링크, CI 성공 표시, 릴리스 이름만 남기는 것으로는 부족하다. SLSA의 검증은 산출물을 출처 증명과 연결하고 사전에 정한 기대값과 대조하는 방식이며, Reproducible Builds는 동일한 선언 입력으로 동일한 바이트열을 다시 만드는 것을 요구한다. 두 검증은 보완적이다. 근거: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq

이 보고서에서 판정할 명제는 다음과 같다.

> 실제로 실행 중인 산출물 A가 승인된 소스 S와 승인된 빌드 입력 I를 사용해, 승인된 빌드 절차 R 및 신뢰된 빌더 B로 만들어진 산출물과 동일한가?

이 명제는 시뮬레이터가 물리적으로 정확한지, 정책이 더 좋은지, AMS의 원인 진단이 맞는지, 에이전트의 판단이 정당한지와 다르다. 그러한 기능·과학적 타당성의 검증 결과는 별도 시험 증거로 연결해야 한다. **동일한 잘못된 프로그램도 재현 가능하다.** SLSA FAQ가 명시하는 공급망 보호 범위와 in-toto가 다루는 단계별 무결성에서 도출한 프로젝트 적용 원칙이다. 근거: https://slsa.dev/spec/v1.2/faq ; https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias

### 0.1 가정과 증거 표기

- [확립] 공개 규격의 정의, 수학적으로 직접 도출되는 관계, 또는 해당 논문에서 실제로 관측한 결과. 논문 관측값은 해당 표본·조건에만 귀속한다.
- [관행] 공개 프로젝트나 공식 도구가 권장·지원하는 방식. 모든 조직의 의무 또는 보급률이라는 뜻이 아니다.
- [논쟁/한계] 신뢰 가정, 측정 정의, 실용성, 다른 생태계로의 외삽에 따라 판정이 달라지는 주장.
- [제안] X062에 적용할 설계·판정 계약·지표. SLSA가 요구하는 문구와 혼동하지 않는다.
- [실측] 이번 채팅의 별도 테스트 환경에서 직접 실행한 소형 시험. 해당 결과와 재현 절차의 공개 기록은 이 파일 자체이다.
- not found: 공개 조사에서 확인하지 못했거나, 프로젝트 실데이터·실제 배포 접근이 없어 확인할 수 없는 항목. 0 또는 실패로 대치하지 않는다.

제품의 실제 배포 대상 리비전, 공식 빌드 명령, 배포 플랫폼, 공개 아티팩트 및 서명 키 정책을 지정받지 않았다. 따라서 특정 TAKT 배포물이 검토 소스와 일치한다고 주장하지 않는다. `7에서는 고정 리비전을 가진 별도 합성 빌드의 8개 실행과 음성 대조를 실측한다. 사용자 지정 저장소는 보고서의 저장 목적지이며, 실제 시뮬레이터 소스 및 릴리스와 동일하다고 가정하지 않았다. 운영 제품 빌드에는 별도의 `6 절차가 필요하다.

## 1. 배포 전에 관찰하고 고정할 증거

### 1.1 증거의 경계: 무엇을 산출물이라고 부를 것인가?

[확립] Reproducible Builds의 정의에는 소스뿐 아니라 빌드 환경과 명령, 재현 대상 산출물의 명시가 포함된다. 산출물은 실행 파일·배포 패키지·파일시스템 이미지 등 주요 출력이며 로그는 보통 다른 종류의 출력으로 취급한다. 검증은 비트 단위 비교(보통 암호학적 해시)이다. 출처: https://reproducible-builds.org/docs/definition/

[제안] 시뮬레이터 릴리스의 단위를 먼저 닫는다. 예를 들어 TS/JS 번들, 웹 정적 파일, 서버 바이너리, 물류 판 데이터와 비용계수, 공정 모델 및 CAD 자산, 공통 물리 엔진의 FMU, 네이티브 라이브러리, 초기 스키마·마이그레이션 중 실제로 배포되는 것을 산출물 집합에 넣는다. 빌드 시 포함하는 설정·모델은 빌드 입력이기도 하며, 런타임에 별도 로딩되는 설정·모델·FMU는 배포/실행 입력으로 따로 지문을 고정한다. 소스 코드가 같아도 런타임 모델이나 계수가 달라졌다면 기존 물리 검증의 유효성은 자동 승계하지 않는다. 파일 경계 정의의 근거: https://reproducible-builds.org/docs/definition/ ; https://reproducible-builds.org/docs/recording/ ; https://slsa.dev/spec/v1.2/build-provenance

### 1.2 최소 증거 묶음

아래는 [제안] 배포 승인 전에 검증자가 직접 읽고 기계적으로 대조할 필드이다. SLSA/in-toto 규격을 뼈대로 사용하되, 실제 읽은 재료와 리뷰/시험 기록은 프로젝트가 추가한다.

| 증거 | 필수 기록 및 검증 | 원자료 URL |
|---|---|---|
| 요구/검토 소스 | canonical repository URI, Git object format, commit ID, tree ID, 승인된 소스 묶음 SHA-256, submodule·LFS 실제 내용 및 생성소스의 출처. PR/ADR/승인 기록은 정확한 리비전에 결합 | https://slsa.dev/spec/v1.2/source-requirements ; https://git-scm.com/docs/git-archive |
| 빌드 절차 | buildType, workflow/recipe 및 재사용 workflow의 불변 리비전, 스크립트 해시, 명령·옵션·target OS/arch/ABI, 빌드 환경 변수 계약 | https://slsa.dev/spec/v1.2/build-provenance |
| 의존성 | 직접·전이 의존성의 URI/버전/내용 해시, 실제 해석된 잠금 파일, toolchain·base image·FMU·CAD/데이터의 내용 해시, 패키지 미러/스냅숏 | https://slsa.dev/spec/v1.2/build-provenance ; https://reproducible-builds.org/docs/recording/ |
| 빌더 신원 | builder.id, 인증된 signer와 발급자, 실행 모드, workflow 신원, 빌더 버전, invocationId, 시작·종료 시각 | https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/build-requirements |
| 산출물 | 파일명/논리적 식별자, 정확한 바이트 수, 해시 알고리즘·digest, OCI이면 manifest/index와 실제 target manifest를 구별. 서명 전/후 경계 명확화 | https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md ; https://github.com/opencontainers/image-spec/blob/main/descriptor.md |
| 출처 증명(attestation) | 서명된 envelope, statement, predicate, 서명·인증서·검증에 필요한 신뢰 루트 및 해당 시 투명성 로그 증거. 원문을 보존하고 자체 digest 기록 | https://github.com/in-toto/attestation/blob/main/spec/v1/envelope.md ; https://slsa.dev/spec/v1.2/verifying-artifacts |
| 검토·시험 | 요구 ID/버전, ADR/검토자/결정, 시험 코드·입력·결과의 해시, 실행 산출물 digest 또는 해당 입력 지문, 시험 환경, 판정 계약과 원본 근거 | https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias ; https://www.w3.org/TR/prov-dm/ |
| 독립 재빌드 | 서로 다른 빌더/관리 도메인에서 원래 배포 후보와 대조한 각 출력 digest, 빌드 로그·환경, mismatch diff, 실패·미시도도 기록 | https://slsa.dev/spec/v1.2/faq ; https://reproducible-builds.org/tools/ |
| 승인·배포 | 검사 정책 digest, 검증자 신원, 승인 시각, 후보 digest, 대상 환경, 배포 후 실제 실행/설치 산출물 digest 및 런타임 자산 manifest | https://slsa.dev/spec/v1.2/verification_summary ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://github.com/opencontainers/image-spec/blob/main/descriptor.md |

[관행] npm 프로젝트에서는 npm ci가 lockfile과 package.json이 어긋날 때 오류를 내며 설치 시 lockfile을 고쳐 맞추지 않는 방식이 유용하다. 다만 npm ci 실행 사실만으로 실제 레지스트리 바이트, 네이티브 컴파일러, 설치 스크립트의 외부 다운로드까지 증명되지는 않는다. 프로젝트에서는 별도 내용 주소·오프라인 입력 검증을 권고한다. 출처: https://docs.npmjs.com/cli/v11/commands/npm-ci/ ; https://reproducible-builds.org/docs/recording/

[제안] 식별자로 브랜치나 태그만 보관하지 않는다. 승인된 commit ID와 내용 해시를 모두 보관하고, 빌더가 실제 checkout한 트리와 추가 재료를 다시 계측한다. Git commit 서명 검사는 commit 객체의 서명을 검증하는 기능으로, 최종 배포 바이트에 대한 증거는 별도로 필요하다. 출처: https://git-scm.com/docs/git-verify-commit ; https://slsa.dev/spec/v1.2/verifying-artifacts

### 1.3 지식 그래프와 선택 재검증

[제안] 그래프는 변경 가능한 ID와 불변 증거 ID를 분리한다. 예시 관계:

```text
Requirement@version -> reviewed_by -> ReviewDecision@digest
ReviewDecision@digest -> approves -> SourceRevision@commit
SourceRevision@commit -> included_in -> BuildInputManifest@sha256
BuildRecipe@sha256 -> used_by -> BuildInvocation@id
Dependency@sha256 -> used_by -> BuildInvocation@id
BuildInputManifest@sha256 -> used_by -> BuildInvocation@id
BuildInvocation@id -> generates -> Artifact@sha256
Attestation@sha256 -> attests -> Artifact@sha256
TestResult@sha256 -> tested -> Artifact@sha256
RebuildResult@sha256 -> compares -> Artifact@sha256
Verification@sha256 -> authorizes -> Deployment@id
Deployment@id -> observed_digest -> Artifact@sha256
```

그래프의 기록 주체, 사용된 엔터티 및 활동을 구별하는 근거는 W3C PROV-DM(편집자 Luc Moreau, Paolo Missier, 2013, W3C Recommendation)이다. 서명된 단계별 입력·출력을 연결하는 실제 공급망 프레임워크의 근거는 Santiago Torres-Arias, Hammad Afzali, Trishank Karthik Kuppusamy, Reza Curtmola, Justin Cappos(2019), 28th USENIX Security Symposium, pp. 1393–1410, in-toto: Providing farm-to-table guarantees for bits and bytes이다. 두 문헌 모두 위 프로젝트 전용 관계명을 강제하지는 않는다. URL: https://www.w3.org/TR/prov-dm/ ; https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias

[제안] 변경 영향 추적: 변경된 불변 지문 집합 Δ에서 의존 관계의 역방향 탐색으로 영향받은 시험·검토·빌드·릴리스 증거 집합을 계산한다. 영향을 찾지 못했다고 곧바로 영향 없음으로 처리하지 않는다. 의존성이 누락되거나 동적 호출/외부 입력을 추적하지 못한 경우 unknown으로 두고 보수적으로 재검증한다. 정책이나 검증자의 신뢰 루트가 변경된 경우에도 이전 판정을 다시 계산한다. 이 설계는 W3C PROV의 파생·사용 관계와 SLSA의 기대값 비교에서 도출했다. 출처: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/verifying-artifacts

## 2. 지배식과 기계 판정 계약

### 2.1 소스·입력·산출물의 암호학적 지문

[확립] NIST FIPS PUB 180-4, Secure Hash Standard(2015, NIST)에서 메시지 digest 생성에 사용하는 SHA 계열을 규정한다. SHA-256의 출력은 256 bit = 32 byte이며 16진 표기 시 64자리이다. 서로 다른 바이트열의 digest 불일치는 그 바이트열이 다르다는 증거다. 반대로 동일한 digest는 충돌 저항성 가정 하의 강력한 동일성 증거이지 논리적으로 무조건적인 일대일 대응은 아니다. 출처: https://csrc.nist.gov/pubs/fips/180-4/upd1/final ; https://reproducible-builds.org/docs/definition/

프로젝트에서 정할 수학적 모델:

$$
h_S=H(S),\qquad h_D=H(C(D)),\qquad
h_I=H(C(M_I)),\qquad h_A=H(A)
$$

$$
A_i=F(S,I,R,B_i,E_i)
$$

- H: SHA-256, 입력은 바이트열, 출력 256 bit. digest 문자열은 단위 없는 식별값.
- S: 검토 소스의 규약이 고정된 바이트 묶음. Git commit ID와 별도이며, archive/manifest 규약을 명시.
- D: 실제 해석·사용된 의존성 집합. 항목은 (URI, version, algorithm, digest, role)로 표현.
- M_I: 선언 입력 manifest. source digest, D, recipe/workflow digest, toolchain/image digest, 빌드 인수, target, 정책이 규정한 환경 입력을 포함.
- C: 고정 직렬화 함수. JSON에 대해서는 RFC 8785 JCS 등을 선택할 수 있다. 공백·키 순서·수 표현 규칙을 합의하고, 의미가 있는 배열의 순서는 보존한다. 출처: https://www.rfc-editor.org/rfc/rfc8785
- R: 빌드 명령 및 빌드 절차.
- B_i: i번째 빌더 신원 및 신뢰 경계.
- E_i: 계약상 출력에 영향을 주지 않아야 하는 가변 환경(임시 경로, 실행 시각, 호스트명 등); target이나 toolchain처럼 결과가 달라질 수 있는 항목은 I로 이동한다.
- A_i: 산출물의 원래 바이트열, byte. 다수 파일이면 아래의 규약을 사용한다.

[제안] 다수 파일의 경우 각 파일 내용 digest뿐 아니라 배포에 의미 있는 경로·파일 종류·권한·심볼릭 링크 대상·바이트 수를 목록에 넣고, 경로 정렬 등 명확한 규약의 manifest를 해시한다. 배포 압축파일 자체도 해시하여 내용 manifest와 둘 다 보존한다. OCI 이미지라면 실제로 검증할 descriptor와 플랫폼별 digest를 명시한다. 근거: https://reproducible-builds.org/docs/archives/ ; https://github.com/opencontainers/image-spec/blob/main/descriptor.md

### 2.2 엄격한 동일성 vs. 정규화 후 동등성

$$
Q_{\rm bytes}(A_1,A_2)=\mathbf 1[H(A_1)=H(A_2)]
$$

$$
Q_{\rm norm}(A_1,A_2)=\mathbf 1[H(N(A_1))=H(N(A_2))]
$$

N: 명시적·버전 고정된 정규화 함수. 𝟙[condition]은 참이면 1, 아니면 0인 단위 없는 지표이다.

[확립] 엄격 재현성의 비교 대상은 지정된 산출물 원본이다. [논쟁/한계] 정규화 후 같은 값이 나온다고 원본의 차이가 없었던 것은 아니다. OSS Rebuild는 형식 불안정성을 정규화하고 비교하는 방법도 사용한다. 이는 유용하지만 정규화 허용 범위가 안전하다는 별도 가정이 필요하다. 출처: https://reproducible-builds.org/docs/definition/ ; https://blog.google/security/introducing-oss-rebuild-open-source/?hl=en ; https://docs.oss-rebuild.dev/

[제안] 원본 불일치가 설명되지 않으면 배포 거절. OS 코드 서명·타임스탬프처럼 의도적으로 가변인 후처리는 사전에 범위를 정의하고, 서명 전 페이로드 원본을 비교하고 후처리된 실제 배포 파일의 digest와 서명을 추가로 검증한다. diffoscope의 차이 제거를 무조건 허용하지 않는다. 코드, 모델 파라미터, DLL/FMU, 권한, 실행 경로에 영향을 주는 차이는 정규화로 숨기지 않는다. 근거: https://reproducible-builds.org/docs/definition/ ; https://diffoscope.org/

### 2.3 SLSA 검증 술어

[확립] SLSA v1.2 Build: Verifying artifacts는 서명, artifact subject digest, predicateType, 신뢰된 builder와 레벨, canonical repository, buildType, externalParameters 등의 기대값을 비교하도록 규정/권고한다. 알려지지 않은 외부 파라미터는 원칙적으로 거절하도록 권고하며, 의존성 재귀 검증은 추가 선택지이다. 출처: https://slsa.dev/spec/v1.2/verifying-artifacts

다음은 이를 강화한 [제안] 프로젝트 술어이다. P는 서명된 provenance statement, K는 사전에 승인된 신뢰 루트, Π는 버전 고정 배포 정책, X는 검토된 기대값, A는 검증할 실제 바이트이다.

$$
\begin{aligned}
V_{\rm prov}(A,P;K,\Pi,X)={}&
\operatorname{SigOK}(P,K)\\
&\land \operatorname{SchemaOK}(P)\\
&\land \operatorname{SubjectOK}(H(A),P)\\
&\land \operatorname{BuilderOK}(P,K,\Pi)\\
&\land \operatorname{SourceOK}(P,X)\\
&\land \operatorname{RecipeOK}(P,X)\\
&\land \operatorname{ParamsOK}(P,X)\\
&\land \operatorname{InputsOK}(P,X)\\
&\land \operatorname{ReviewOK}(X,\Pi)
\end{aligned}
$$

| 술어 | true 조건(모두 불리언, unknown은 통과 아님) | 근거 URL |
|---|---|---|
| SigOK | envelope의 서명·인증서/issuer를 승인 신뢰 루트로 검증, 필요한 로그 및 시점 정책 확인 | https://github.com/in-toto/attestation/blob/main/spec/v1/envelope.md ; https://slsa.dev/spec/v1.2/verifying-artifacts |
| SchemaOK | in-toto statement 및 승인 predicateType과 buildType 스키마 검증 | https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md ; https://slsa.dev/spec/v1.2/build-provenance |
| SubjectOK | 현재 파일에서 직접 계산한 digest가 해당 subject의 알고리즘·digest와 일치 | https://slsa.dev/spec/v1.2/verifying-artifacts |
| BuilderOK | 실제 인증 signer와 builder.id 조합이 사전 allowlist에 존재하고 평가된 레벨이 정책 이상 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/build-requirements |
| SourceOK | canonical URI, 실제 해석된 commit과 승인 소스 지문이 일치 | https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/source-requirements |
| RecipeOK | buildType, workflow/recipe 내용 지문 및 target 일치 | https://slsa.dev/spec/v1.2/verifying-artifacts |
| ParamsOK | 알려진 입력만 허용, 값은 승인 값/범위 안에 있음 | https://slsa.dev/spec/v1.2/verifying-artifacts |
| InputsOK | 승인된 전체 입력 manifest와 실제 측정 manifest digest 일치, 허용되지 않은 입력 접근 및 불명확 재료 없음 | https://slsa.dev/spec/v1.2/build-provenance ; https://reproducible-builds.org/docs/recording/ |
| ReviewOK | 해당 source/input에 유효한 검토·시험 기록, 판정 계약, 권한이 있음 | https://slsa.dev/spec/v1.2/source-requirements ; https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias |

특히:

$$
\operatorname{InputsOK}=\mathbf 1[
H(C(M_{\rm actual}))=h_{I,\rm approved}]
\land \operatorname{ClosureOK}
$$

ClosureOK는 승인된 빌드 입력 범위에 대해 누락된 실측 의존성이 없고 미승인 네트워크·호스트 파일·공유 캐시 등의 접근이 정책상 방지 또는 검증되었다는 별도 증거이다. 단순 SBOM/lockfile 제출로 true를 대입하지 않는다. SLSA의 resolvedDependencies 완전성은 best effort이므로 이 술어는 X062에서 추가한 정책이다. 근거: https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/build-provenance

### 2.4 배포 승인과 실행 지문

$$
V_{\rm rebuild}=\bigwedge_{j=1}^{k}
  \mathbf 1[H(A_j)=H(A_{\rm candidate})]
  \land \operatorname{Independent}(B_0,\ldots,B_k)
$$

k: 원본 후보를 제외한 독립 재빌더 수(개수). [제안] 중요 릴리스에는 최소 1개의 독립 재빌더를 두어 원본과 합쳐 두 빌더를 사용한다. 공통 관리자·캐시·빌더 파이프라인·의존성 공급원의 상관된 위험을 별도 기록한다. 이는 SLSA 의무 레벨이 아니라 자체 위험 정책이다. 근거: https://slsa.dev/spec/v1.2/faq

$$
V_{\rm release}= V_{\rm prov}\land V_{\rm rebuild}
\land \operatorname{TestsCurrent}
\land \operatorname{NoUnexplainedMismatch}
$$

$$
V_{\rm deployed}=V_{\rm release}\land
\mathbf 1[H(A_{\rm deployed})=H(A_{\rm candidate})]
\land \operatorname{RuntimeInputsOK}
$$

[제안] 승인 시 계산한 digest로 배포 대상을 지정하고, 배포 시스템이 받은 바이트 및 실제 실행 대상으로 해석한 플랫폼 manifest/digest를 다시 확인한다. 검증 이후 태그를 다시 읽어 다른 산출물을 설치하는 경합을 방지한다. 실제 배포 레코드에는 deployment ID, 환경, 관측 지문, 실행 설정 지문을 보존한다. 근거: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://github.com/opencontainers/image-spec/blob/main/descriptor.md

### 2.5 재현율과 감사 지표 — 분모 분리

[제안] 다음은 프로젝트 지표의 정의이지 SLSA 표준 점수나 논문에서 공통으로 쓰는 공식이라는 뜻이 아니다. 재빌드 성공과 동일 바이트 성공을 별도 측정한다는 근거: Julien Malka, Stefano Zacchiroli, Théo Zimmermann(2025), MSR 2025, https://2025.msrconf.org/details/msr-2025-technical-papers/32/Does-Functional-Package-Management-Enable-Reproducible-Builds-at-Scale-Yes- ; https://arxiv.org/html/2501.15919v1

고정된 평가 대상 집합 U에 대해 N=|U| (릴리스×target×빌더 짝, 개수), n_m=엄격 일치, n_d=양쪽 빌드 성공 후 불일치, n_f=빌드 실패, n_u=증거 없음·미시도. 사전 등록한 평가 단위마다 한 상태만 배정한다.

$$
N=n_m+n_d+n_f+n_u
$$

$$
R_{\rm attempted}=100\frac{n_m+n_d+n_f}{N},\quad
R_{\rm buildable}=100\frac{n_m+n_d}{N},\quad
R_{\rm exact}=100\frac{n_m}{N}
$$

$$
R_{\rm exact|successful}=100\frac{n_m}{n_m+n_d},\quad
R_{\rm unknown}=100\frac{n_u}{N}
$$

$$
R_{\rm prov}=100\frac{|\{a:V_{\rm prov}(a)=1\}|}{N_A},\qquad
R_{\rm deploy}=100\frac{|\{d:V_{\rm deployed}(d)=1\}|}{N_{\rm deployments}}
$$

- 모든 R의 단위는 %. N_A는 평가 대상 산출물 수, N_deployments는 감사 대상 배포 건수. 빈 분모는 not found/NA, 0%나 100%가 아니다.
- 한 릴리스가 여러 파일이면 파일별 일치율과 전체 릴리스의 AND 판정 비율을 분리한다.
- 예시(가상): N=10, n_m=7, n_d=1, n_f=1, n_u=1 → 전체 엄격 재현율 70%, 빌드 가능률 80%, 성공한 비교 안에서 87.5%. 분모를 숨기면 같은 사실이 다르게 보인다.
- 의존성 커버리지는 독립적으로 열거 가능한 요구 입력 집합 D_req를 분모로 하고, 실제 관측해 digest까지 검증된 D_obs를 분자로 한다. C_D=100×|D_req∩D_obs|/|D_req|. D_req 자체가 불명확하면 커버리지 not found; 알려진 항목만으로 100%를 선언하지 않는다.
- 음성 대조 검출률 C_mut=100×(올바르게 거절한 사전등록 변경 사례 수)/(모든 사전등록 거절 기대 사례 수). 통과 대조의 오거절률도 같은 방식으로 별도 집계. 보안 효과 추정치가 아니라 테스트 케이스의 검출률이다.
- 선택 재검증에서 증거 e의 freshness F_e=1은 보존된 근거 객체를 읽을 수 있고 해시가 맞고, 모든 필수 입력 지문 및 검토·검증 정책이 현재 기대값과 일치할 때이다. C_fresh=100×ΣF_e/N_e. N_e는 현재 배포 승인에 필요한 전체 증거 수. 결손은 분모에 남기되 unknown 수를 함께 보고한다.
- 결정 복구율 C_recover=100×(보존 근거 및 정책으로 같은 판정을 재계산할 수 있는 결정 수)/(감사 대상으로 고정한 결정 수). 사람의 동기 추정이나 LLM의 비결정적 문장 일치는 요구하지 않고, 승인/거절 및 근거의 복구를 요구한다.

이 지표의 데이터 모델 근거: https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/verification_summary ; https://reproducible-builds.org/docs/definition/

## 3. 공개 실증 연구: 무엇이 실제 재빌드를 깨뜨리는가?

### 3.1 연구 결과 및 해석

| 논문(저자·연도·venue) | 관측 및 분모 | X062에 적용할 때 주의점 | 원문 URL |
|---|---|---|---|
| Rahul Bajaj, Eduardo Fernandes, Bram Adams, Ahmed E. Hassan, 2024 (온라인 2023), Empirical Software Engineering 29(1), article 11, Unreproducible builds: Time to fix, causes, and correlation with external ecosystem factors | Arch 11,528 및 Debian 597,066 패키지에 대한 빌드 연구; 원인 taxonomy 16개. 경로가 영향을 준 패키지 5,008, 랜덤성 837, 시간 628. | 이슈 빈도와 영향을 받은 패키지 수가 다름; 중복 가능. Linux 관측을 TAKT 확률로 사용하지 않음. | https://doi.org/10.1007/s10664-023-10399-4 ; https://mcislab.github.io/publications/2024/emse_rahul.pdf |
| Julien Malka, Stefano Zacchiroli, Théo Zimmermann, 2025, MSR 2025, Does Functional Package Management Enable Reproducible Builds at Scale? Yes. | 2017–2023 nixpkgs 스냅숏에서 709,816 패키지 재빌드 연구; 시점별 비트 재현율 69–91%, 재빌드 가능률 99% 초과. diffoscope가 있는 86,317개 중 12,831개(14.8%)에 날짜 차이 휴리스틱이 해당. | 기능적 패키지 관리 및 해당 시점/표본에 조건부. 휴리스틱은 완전한 원인 귀속이 아님. | https://arxiv.org/html/2501.15919v1 ; https://2025.msrconf.org/details/msr-2025-technical-papers/32/Does-Functional-Package-Management-Enable-Reproducible-Builds-at-Scale-Yes- |
| Giacomo Benedetti, Oreofe Solarin, Courtney Miller, Greg Tystahl, William Enck, Christian Kästner, Alexandros Kapravelos, Alessio Merlo, Luca Verderame, 2025, IEEE/ACM ICSE, pp. 1052–1063, An Empirical Study on Reproducible Packaging in Open-Source Ecosystems | 6개 생태계별 4,000 패키지 표본 연구. 논문 `IV의 패키징 비교에서 npm·Cargo 100%, Maven 2.1%, PyPI 12.2%, RubyGems 0%였고 설정/도구 수정 후 각각 Maven 92.6%, PyPI 98%, RubyGems 97.1%에 도달. | 패키징 단계·고정 조건의 재실행 결과이지 임의 공개 npm 패키지의 원래 빌드 출처가 모두 검증되었다는 뜻이 아님. | https://doi.org/10.1109/ICSE55347.2025.00136 ; https://giacomobenedetti.github.io/files/icse25.pdf |
| Santiago Torres-Arias, Hammad Afzali, Trishank Karthik Kuppusamy, Reza Curtmola, Justin Cappos, 2019, USENIX Security 19, pp. 1393–1410, in-toto: Providing farm-to-table guarantees for bits and bytes | 저자들은 30개 공급망 침해 사례를 대상으로 프레임워크의 효과를 분석·시연. | 사례 연구의 보호 분석을 임의 조직에서의 공격 방지 확률로 해석하지 않음. | https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias |

ICSE 연구의 여섯 번째 생태계 Go에 대해 위 다섯 생태계와 동일한 패키징 조건·분모로 표시할 수 있는 단일 비교 숫자는 이 보고서에서는 not found(별도 취급, 원문 방법론 확인 필요). 논문마다 패키지, 빌드, 릴리스, 비교 대상의 정의가 다르므로 연구 결과를 합산한 통합 재현율은 not found.

[확립: 해당 연구 관측] Bajaj et al. 원문 `5.2 Table 8에서 중요한 항목을 추출하였다. 아래 두 열은 서로 다른 단위이며 합산하거나 전체 패키지 비율로 전환하지 않는다. 출처: https://mcislab.github.io/publications/2024/emse_rahul.pdf

| 원인 | 분류 이슈 발생 건수 | 영향을 받은 패키지 수 |
|---|---:|---:|
| 빌드 경로 | 77 | 5,008 |
| 랜덤성 | 57 | 837 |
| 빌드 타임스탬프 | 155 | 628 |
| 파일시스템 순서 | 24 | 189 |
| 사용자 정보 | 11 | 122 |
| 아키텍처 정보 | 10 | 102 |
| 아카이브 메타데이터 | 14 | 66 |
| 파일 권한 | 3 | 60 |
| 패키지 의존성 | 2 | 2 |

[논쟁/한계] 무엇이 가장 큰 원인인가는 측정 기준과 생태계에 따라 다르다. Reproducible Builds 시간 문서는 시간 누출을 주요 문제로 지목한다. Bajaj et al.에서는 시간의 분류 빈도가 높지만 경로 영향 범위가 더 컸다. Nix 연구에서는 날짜 탐지 휴리스틱이 일부 불일치에서 작동했으며 pip 갱신에 의한 바이트 컴파일 동작 변화도 분석했다. 따라서 시간 고정 하나로 충분하다는 일반화는 거절한다. 출처: https://reproducible-builds.org/docs/timestamps/ ; https://mcislab.github.io/publications/2024/emse_rahul.pdf ; https://arxiv.org/html/2501.15919v1

### 3.2 재빌드 불일치 분류와 대응

| 원인 후보 | 실제로 달라질 수 있는 것 | 제안 진단 및 교정 | 출처 |
|---|---|---|---|
| wall clock, mtime, timezone | 빌드 시각, 압축 메타데이터, 생성문서, 시간 문자열 | SOURCE_DATE_EPOCH 고정, 도구가 소비하는지 확인, 두 mtime/시각·TZ로 재시험 | https://reproducible-builds.org/docs/timestamps/ ; https://reproducible-builds.org/docs/source-date-epoch/ |
| 빌드 경로 | debug info, source map, 절대 파일 경로 | 서로 다른 절대 디렉터리; 경로 prefix map 또는 상대경로; 숨은 환경 의존을 추적 | https://reproducible-builds.org/docs/build-path/ |
| 의존성·도구 버전 | 같은 소스에서 다른 코드 생성·패키징, native ABI | lockfile과 해석된 파일 digest, compiler 및 base image 고정; 변경 입력의 음성 대조 | https://reproducible-builds.org/docs/recording/ ; https://arxiv.org/html/2501.15919v1 |
| 정렬/파일시스템 | 생성 순서, archive 순서, 객체 링크 순서 | 입력 및 출력의 안정 정렬, 삽입 순서 변화 시험 | https://reproducible-builds.org/docs/stable-inputs/ ; https://reproducible-builds.org/docs/archives/ |
| uid/gid/umask/권한 | 패키지 헤더, 실행 권한 | metadata의 의미를 분류하고 선언된 소유자/권한 규약을 적용 | https://reproducible-builds.org/docs/archives/ |
| 랜덤성, 메모리, 머신 정보 | 생성 ID, 초기화되지 않은 값, hostname·architecture | 빌드와 런타임 seed 구분, 의도한 랜덤성만 고정, target별 분리 시험 | https://mcislab.github.io/publications/2024/emse_rahul.pdf ; https://wiki.debian.org/ReproducibleBuilds/Howto |
| 빌드 실패/재료 소실 | 다운로드 실패, toolchain 소실, 빌드 명령 실패 | 실패와 원본 불일치를 별도 집계, 내용 주소 보존, 격리 환경에서 다시 실행 | https://reproducible-builds.org/docs/recording/ ; https://arxiv.org/html/2501.15919v1 |

[확립] SOURCE_DATE_EPOCH는 Unix epoch 기준 초 단위의 표준 환경 변수이며, 도구가 이를 사용하도록 해야 효과가 있다. 예를 들어 소스 수정 시각의 안정된 값을 사용하되 provenance의 실제 빌드 시작/종료 시각은 별도로 정직하게 기록한다. 출처: https://reproducible-builds.org/docs/source-date-epoch/ ; https://slsa.dev/spec/v1.2/build-provenance

## 4. SLSA v1.2 보증 수준과 출처 증명 구조

### 4.1 SLSA의 요구 사항: Build Track vs. Source Track

[확립] SLSA v1.2 Build Track은 다음과 같이 레벨별 요구를 둔다. 이전 초안의 L4를 현행 Build Track 규범 레벨로 혼합하지 않는다. 출처: https://slsa.dev/spec/v1.2/build-track-basics ; https://slsa.dev/spec/v1.2/build-requirements

| Build 레벨 | 주요 요구 요약 | 보증 경계 |
|---|---|---|
| L0 | 요건 없음 | 공급망 보증 없음 |
| L1 | 산출물의 cryptographic digest와 빌드 경위를 담은 provenance 존재, 일관된 빌드·배포 | 기록/실수 발견. 완전성 제한과 서명 부재 가능 |
| L2 | 호스팅된 빌드 플랫폼과 인증 가능한 출처 증명 | 빌드 후 위변조 및 부정확한 출처 방어 강화. 플랫폼 신뢰 필요 |
| L3 | 빌드 단계 간 강한 격리, 사용자가 provenance를 위조하기 어렵게 하는 제어 평면 및 서명 비밀 보호 | 빌드 중 위변조의 일부 방어. 빌더 자체의 침해까지 무조건 제거하지 않음 |

[확립] L3의 핵심 세부 요구에는 매 실행 새 환경, 빌드 간 간섭·오염된 공유 캐시 방지, 사용자 빌드 단계의 서명 비밀 접근 금지, 외부 파라미터 열거가 포함된다. 단, L3가 빌드 자체에 완전한 hermeticity를 의무화하거나 전이 의존성을 모두 기록하도록 보장하는 것은 아니다. resolvedDependencies는 best effort이다. 근거: https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/build-provenance

[확립] v1.2 Source Track은 Build Track과 분리되어 소스 리비전이 만들어진 과정을 다룬다. Source L1은 version controlled, L2 history/provenance, L3 continuous technical controls, L4 two-party review이다. 따라서 Build L3와 Source L4는 다른 명제이며 Build L3만으로 사람의 리뷰 완료를 선언하면 안 된다. 출처: https://slsa.dev/spec/v1.2/source-requirements ; https://slsa.dev/spec/v1.2/tracks

[확립] SLSA Build 레벨은 단일 빌드의 신뢰도를 나타내며 의존성에 자동 전이되지 않는다. 독립 재빌드를 적절히 설계하면 SLSA 요구를 충족하는 구현 방식이 될 수 있지만 SLSA가 모든 릴리스에 독립 재빌드를 직접 강제하지는 않는다. 출처: https://slsa.dev/spec/v1.2/faq

[논쟁/한계] 동일 산출물을 만드는 두 플랫폼이 같은 취약한 빌더 소프트웨어나 같은 변조된 입력을 사용하면 독립성 가정이 깨진다. 신뢰된 빌더는 정확한 출처를 주장해도 악의적 소스·의존성 자체의 안전까지 증명하지 않는다. 따라서 재현성, 출처 진위, 소스 승인 및 기능 타당성은 별도 축이다. 출처: https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/verifying-artifacts

### 4.2 in-toto statement와 SLSA provenance 스키마

[확립] SLSA v1.2 Build Provenance의 predicateType 값은 https://slsa.dev/provenance/v1 이며 문서 URL인 https://slsa.dev/spec/v1.2/build-provenance 을 넣는 것이 아니다. in-toto statement의 subject에 비교 대상 digest를 넣는다. 출처: https://slsa.dev/spec/v1.2/build-provenance ; https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md

| JSON 경로 | 역할 | 비고 |
|---|---|---|
| _type | statement 유형 | https://in-toto.io/Statement/v1 |
| subject[].name, subject[].digest | 산출물과 내용 digest | verifier가 받은 바이트 직접 계산 |
| predicateType | 술어 타입 URI | https://slsa.dev/provenance/v1 |
| predicate.buildDefinition.buildType | 빌드 템플릿의 타입 | 타입별 입력 의미를 고정 |
| predicate.buildDefinition.externalParameters | 호출자가 지정한 상위 입력 | 허용값/알 수 없는 필드 확인 |
| predicate.buildDefinition.internalParameters | 플랫폼 내부 파라미터 | 신뢰 경계 고려 |
| predicate.buildDefinition.resolvedDependencies[] | 실제 해석된 소스 및 의존성 URI/digest | 완전성 별도 정책 |
| predicate.runDetails.builder.id | 신뢰할 빌드 플랫폼 식별 | 단순 runner 호스트명 아님 |
| predicate.runDetails.builder.version, builderDependencies | 빌더 버전/의존성 | 해당하는 경우 |
| predicate.runDetails.metadata | invocationId, startedOn, finishedOn | 실행 감사 |
| predicate.runDetails.byproducts[] | 로그 등 유용한 부수 결과 | 주요 산출물 subject와 구분 |

모든 경로의 규격 원문: https://slsa.dev/spec/v1.2/build-provenance ; https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md

다음 예는 개념용 템플릿이며 실제 증명서가 아니다. placeholder는 실제 digest/URI로 대체하고 실제 buildType 정의와 스키마를 맞춰야 한다.

```json
{
  "_type": "https://in-toto.io/Statement/v1",
  "subject": [
    {"name": "simulator.tar", "digest": {"sha256": "<artifact-sha256>"}}
  ],
  "predicateType": "https://slsa.dev/provenance/v1",
  "predicate": {
    "buildDefinition": {
      "buildType": "https://example.invalid/buildtypes/simulator/v1",
      "externalParameters": {
        "repository": "<approved-repository-uri>",
        "revision": "<approved-commit>",
        "target": "linux-amd64"
      },
      "internalParameters": {},
      "resolvedDependencies": [
        {
          "uri": "<canonical-source-uri>",
          "digest": {"gitCommit": "<resolved-commit>"}
        },
        {
          "uri": "<content-addressed-input-manifest-uri>",
          "digest": {"sha256": "<input-manifest-sha256>"}
        },
        {
          "uri": "<pinned-toolchain-uri>",
          "digest": {"sha256": "<toolchain-sha256>"}
        }
      ]
    },
    "runDetails": {
      "builder": {"id": "https://example.invalid/builders/release"},
      "metadata": {"invocationId": "<immutable-run-id>"},
      "byproducts": [
        {"uri": "<log-uri>", "digest": {"sha256": "<log-sha256>"}}
      ]
    }
  }
}
```

[제안] 이 statement를 DSSE 등 규격에 맞는 서명 envelope에 담고 signer 신원을 검증한다. 승인 입력 manifest를 실제 제어 평면에서 관측·검증해 연결하며, 에이전트가 스스로 JSON을 작성하고 제출했다는 이유만으로 trusted provenance라 부르지 않는다. in-toto의 별도 단계별 link/정책 또는 프로젝트 attestation으로 테스트·검토를 연결하고 verification summary attestation은 검증 결과 저장에 활용한다. 출처: https://github.com/in-toto/attestation/blob/main/spec/v1/envelope.md ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/verification_summary ; https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias

## 5. 공개 도구와 자료 — 재사용 우선

| 도구/자료 | 실제 기능 및 적용 방안 | 한계 | 원문 URL |
|---|---|---|---|
| Reproducible Builds 문서 | 재현의 정의, 빌드 환경·시간·경로·archive 관리, 체크섬 | 각 제품의 실제 재현을 자동 보장하지 않음 | https://reproducible-builds.org/docs/definition/ ; https://reproducible-builds.org/docs/recording/ ; https://reproducible-builds.org/tools/ |
| reprotest | 동일 소스 재빌드와 환경 변화, 출력 비교. 빌드 환경 변화 테스트에 이용 | 운영 빌더의 독립성·리뷰를 대신하지 않음 | https://salsa.debian.org/reproducible-builds/reprotest ; https://man.archlinux.org/man/extra/reprotest/reprotest.1.en |
| diffoscope | 여러 아카이브·바이너리의 구조를 풀어 차이를 진단 | 차이의 설명/보안적 허용 여부는 별도 정책 | https://diffoscope.org/ |
| rebuilderd | 배포 패키지 저장소를 감시하고 지원 backend로 재빌드, 비교 결과를 기록 | 특정 배포판 backend 기반; TAKT를 그대로 실행하는 범용 빌더 아님 | https://github.com/kpcyrd/rebuilderd ; https://wiki.archlinux.org/title/rebuilderd |
| Debian/Arch 공개 재현 활동 | 배포판에서 재빌드 상태와 원인 조사·운영 절차 확인 | 상태, 환경 및 package granularity 차이; 특정 제품의 보증 아님 | https://wiki.debian.org/ReproducibleBuilds ; https://wiki.archlinux.org/title/Reproducible_Builds |
| Apache Maven reproducible build guide | outputTimestamp 설정·artifact:compare, 다른 setup의 필요성 | 같은 머신의 두 빌드만으로 제3자 재현성을 충분히 보이지 못함 | https://maven.apache.org/guides/mini/guide-reproducible-builds.html |
| OSS Rebuild (Google) | npm/PyPI/Crates.io 패키지 upstream과 재빌드 비교, attestation 공개 | 전체 패키지를 다 덮지는 않음. 정규화 비교와 strict byte equality 구분 | https://docs.oss-rebuild.dev/ ; https://github.com/google/oss-rebuild ; https://blog.google/security/introducing-oss-rebuild-open-source/?hl=en |
| GitHub artifact attestations | GitHub Actions 산출물의 출처 증명 생성 및 gh CLI 검증 | 검증 옵션 및 실제 workflow·runner·보증 수준 평가 필요; 서명만으로 본 계약 충족 아님 | https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations ; https://cli.github.com/manual/gh_attestation_verify |
| in-toto 및 SLSA | 공급망 단계·산출물 연결, 서명된 provenance 및 검증 기대값 | 누락 입력/신뢰 정책/실제 배포 검증은 추가 구현 필요 | https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts |

[제안] 지금 바로 필요한 조합은 hash + 고정 recipe + 격리 빌드 + diffoscope/reprotest + 신뢰된 CI attestation + 소비자 측 검증이다. 배포판용 rebuilderd를 무조건 직접 이식하지 말고, 자체 릴리스 큐 및 독립 워커의 개념을 재사용한다. 대외 npm·PyPI 의존성은 공개 rebuild attestation이 있다면 추가 검증하고 없으면 not found로 기록한다. 근거: https://reproducible-builds.org/tools/ ; https://docs.oss-rebuild.dev/ ; https://slsa.dev/spec/v1.2/verifying-artifacts

GitHub 기반 예시(템플릿, 실제 repo 정책에 맞춰 변수 교체; 미실행):

```bash
# 생산 플랫폼에서 고정 파일을 빌드하고 sha256을 계산.
sha256sum simulator.tar
# 서명과 source digest 및 signer workflow를 검증하는 소비자 예시.
gh attestation verify simulator.tar \
  --repo OWNER/REPO \
  --source-digest "$APPROVED_COMMIT" \
  --signer-workflow OWNER/REPO/.github/workflows/release.yml \
  --deny-self-hosted-runners \
  --format json
```

해당 CLI 옵션 근거: https://cli.github.com/manual/gh_attestation_verify . 위 호출의 통과에 더해 JSON에서 실제 buildType/파라미터·재료를 독립적으로 승인 manifest와 비교해야 한다. 플랫폼이 자체 호스팅일 때는 deny 옵션을 임의로 빼기보다 빌더 신뢰 모델을 정하고 검증 정책에 반영해야 한다. 출처: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/faq

## 6. 실제 시뮬레이터 배포 적용 실험 설계(사전등록 계약)

### 6.1 실험 준비

[제안] 다음 절차는 제품 저장소에서 실행할 프로토콜이다. 실제 제품 빌드/배포 권한과 공식 리비전·명령은 제공되지 않아 이번 보고서에서는 미실행이다.

1. 승인된 정확한 commit과 submodule/LFS/외부 재료를 내용 주소로 freeze. 소스 지문, 실제 dependency bytes, build recipe, toolchain, target, 설정 및 출력 파일 목록을 고정한다. 빌드가 외부에서 데이터를 몰래 가져오지 못하게 입력을 미리 준비하고 네트워크를 통제한다.
2. Production A와 재빌더 B를 분리한다. 같은 target/의존성/소스/명령으로 각각 새 작업 공간에서 실행한다. 가능하면 별도 관리자·자격 증명·실행 플랫폼, 공유 writable cache 없음. signing key는 빌드 작업과 분리한다.
3. 환경 변화에 대해서는 허용된 차이와 변경된 선언 입력을 구분한다. SOURCE_DATE_EPOCH 및 버전은 고정하면서 wall clock/mtime/경로 등 nuisance를 교란한다. 의존성 버전을 바꾸는 경우에는 동일 입력 재현 시험이 아니라 입력 변경 음성 대조이다.
4. 원본 아티팩트를 sha256으로 비교, 불일치 시 diffoscope 보고서 저장. 실패한 빌드, 재료 소실, 도구 오류, 원본 mismatch를 분류한다. 테스트와 검토 결과의 digest가 정확한 소스/산출물/환경에 연결됐는지 확인한다.
5. 배포 전 signed statement와 배포 계약 기대값을 검사한다. 동일 digest로 배포하고 배포 후 실제 실행 대상과 설정을 다시 계측한다.

근거: https://reproducible-builds.org/docs/recording/ ; https://reproducible-builds.org/docs/source-date-epoch/ ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/faq ; https://diffoscope.org/

### 6.2 변경 탐지 시험표 및 합격 기준

다음은 실험 전 결정해야 하는 [제안] 기대값이다. 허용된 변경은 계약에 등록된 E, 승인 입력 변경은 I, 산출물 위변조는 A, 증명 변경은 P의 변화로 구분한다.

| 시험 ID | 하나씩 바꿀 변수 | 예상 결과/합격 조건 |
|---|---|---|
| X062-P0 | 동일 source, dependency, recipe 및 target; 두 격리 환경 | artifact 원본 digest 일치, 양쪽 provenance 적합 |
| X062-P1 | 빌드 시각·source mtime/TZ를 서로 다르게, 승인된 SOURCE_DATE_EPOCH는 고정 | 정상화된 빌드의 원본 동일; 다르면 원인 진단 후 수정/재시험 |
| X062-P2 | 절대 경로·username·tmpdir | 경로가 계약상 비본질적일 때 동일 |
| X062-P3 | 파일 입력 순서·umask·병렬도/locale | 선언 불변 범위에서 동일 |
| X062-N1 | dependency version/bytes 하나 변경, 이전 승인 manifest 유지 | 입력 검사 거절. 출력이 같아도 거절 |
| X062-N2 | 동일 이름/버전인 dependency의 바이트만 변경 | 내용 digest 검사 거절 |
| X062-N3 | source commit 또는 실제 source file 변경 | source/input 검사 거절 |
| X062-N4 | recipe·workflow·builder id 또는 외부 파라미터 변경 | 기대값/신원 검사 거절 |
| X062-N5 | 배포 후보 파일 1 byte 수정 또는 다른 artifact로 교체 | subject/배포 digest 검사 거절 |
| X062-N6 | 서명된 provenance 본문/subject를 편집하거나 미승인 키로 서명 | 서명/신원 검사 거절 |
| X062-N7 | 알려지지 않은 외부 파라미터/추적되지 않은 다운로드 또는 stale test 삽입 | closed-world 입력 정책 또는 시험 freshness 검사 거절 |
| X062-N8 | 두 rebuild는 서로 같지만 배포 후보와 다름 | original-reference 비교 거절 |
| X062-N9 | 의존성·source·승인 기록을 찾을 수 없음 | unknown으로 표시, 출시 차단 |
| X062-N10 | 배포 tag가 승인 후 변경되거나 런타임 모델 지문만 변경 | 실제 배포/실행 입력 검사 거절 |

표의 설계 근거: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/build-provenance ; https://reproducible-builds.org/docs/definition/ ; https://reproducible-builds.org/docs/build-path/ ; https://reproducible-builds.org/docs/timestamps/ ; https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias

[제안] 승인 대상 산출물의 엄격 일치와 필수 음성 대조의 거절은 각각 전건 통과를 요구한다. 이는 통계적 보안 보증 100%가 아니라 release gate의 논리적 AND이다. known mismatch는 원인과 안전성이 검토되었더라도 strict 일치로 계산하지 않는다. 예외 승인 정책이 있다면 normalized/exception 상태를 명확하게 분리하며 unexplained mismatch는 예외 대상이 아니다.

## 7. 직접 실행한 소형 실험 — 같은 고정 Git 리비전, 두 격리 환경 및 교란

### 7.1 실험 경계 및 환경

[실측] 이번 채팅에서 Python 드라이버로 새 Git 저장소를 만들고 2개 소스 파일을 고정 리비전으로 커밋했다. 실행은 Linux x86_64, kernel 6.18.57, Git 2.47.3, BusyBox 1.37.0, OpenSSL 3.5.5 환경이었다. 실측 명령은 uname, git --version, busybox, openssl version 및 아래 드라이버이다. 각각 새로운 chroot 파일시스템과 user/network namespace(unshare -Urn)를 사용해 환경 변수를 초기화하여 빌드했다. host는 공유하며 kernel, host 관리자, 복사된 toolchain은 동일하다. 그러므로 운영상 완전히 독립인 두 관리 도메인도 아니고 SLSA L3 인증도 아니다. 다만 서로 다른 빌드 경로와 개별 파일시스템, 네트워크 namespace를 실제 사용하여 재현 비교의 동작을 검증했다.

- 고정 Git revision: cff75c6eb3d0f01f17f894fc7b9aa01b6a2b6fd7
- Git archive SHA-256: 0178f9250e763ccab8e4f816d9fcd727666329b449694c9944a1bb2311b124be
- 실제 산출물: 작은 산술 기능을 가진 shell script simulator.sh. 프로그램 실행 입력 3을 주고 외부 dependency의 scale을 곱한다.
- 의존성 데이터 v1: version=1 LF scale=2 LF. v2는 scale=3 또는 scale=2로 두 경우를 만들었다.
- 정상 빌드는 경로/mtime/가상 clock을 출력에 기록하지 않는다. 고의적 누출 모드에서 이들을 출력 주석에 넣어 불일치를 확인한다. 실제 system wall-clock을 바꾸지는 않았으며 파일 mtime과 명시적으로 전달한 테스트 clock을 변경했다.
- 실제 SOURCE_DATE_EPOCH는 1767225600으로 고정했지만 이 테스트의 정상 빌드 스크립트는 시간 정보를 애초에 읽지 않는다. SOURCE_DATE_EPOCH를 소비하는 실제 툴체인 효과는 이 실험에서 not found.
- SHA-256 입력 manifest는 source revision/archive, script digest, dependency content digest, BusyBox 및 복사된 동적 라이브러리 digest, target, mode, source_date_epoch를 포함했다. 임시 경로와 clock은 의도된 환경 변화로 제외하였다.

자체 실측값의 외부 공개 독립 출처: not found. 실험의 원자료와 재현 코드 공개 위치(본 보고서): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md . 실험 설계의 공개 근거: https://reproducible-builds.org/docs/definition/ ; https://reproducible-builds.org/docs/timestamps/ ; https://reproducible-builds.org/docs/build-path/ ; https://slsa.dev/spec/v1.2/faq

### 7.2 실험 결과 — 원본 SHA-256

아래 숫자는 직접 실행 출력으로 외부 논문 수치가 아니다. mtime은 Unix epoch 초; clock은 테스트용 문자열이다. T1/T2 및 P1/P2는 각 쌍 안에서 동일 입력 manifest를 유지한 상태로 환경만 바꾸었다. D/U는 의존성 자체의 변경이다.

| 실행 | 모드, 경로 | mtime, clock | dependency version/scale | 실행 결과(입력 3) |
|---|---|---|---|---:|
| A | clean, /build/a | 1767225600, 2026-01-01T00:00:00Z | 1/2 | 6 |
| B | clean, /other/b | 1790000000, 2026-09-21T00:00:00Z | 1/2 | 6 |
| T1 | time, /build/a | 1767225600, 2026-01-01T00:00:00Z | 1/2 | 6 |
| T2 | time, /build/a | 1790000000, 2026-09-21T00:00:00Z | 1/2 | 6 |
| P1 | path, /build/a | 1767225600, 2026-01-01T00:00:00Z | 1/2 | 6 |
| P2 | path, /other/b | 1767225600, 2026-01-01T00:00:00Z | 1/2 | 6 |
| D | clean, /build/a | 1767225600, 2026-01-01T00:00:00Z | 2/3 | 9 |
| U | clean, /build/a | 1767225600, 2026-01-01T00:00:00Z | 2/2 | 6 |

| 실행 | 실제 입력 manifest SHA-256 | 산출물 SHA-256 |
|---|---|---|
| A | 5f667e5f375fba4a408165861ec79d4b0ec327ca8ccb448e4b9b327aa4e21452 | cd00852161cda5578ce07b2732bdef99b02ccc4ab6de53d89af9d8da63470110 |
| B | 5f667e5f375fba4a408165861ec79d4b0ec327ca8ccb448e4b9b327aa4e21452 | cd00852161cda5578ce07b2732bdef99b02ccc4ab6de53d89af9d8da63470110 |
| T1 | 8864bad3411a7a1dd9285c32a0a4824565b1fac8b0b7a5302e500f298afbd380 | 83ae43e805554c0000772702c3b346714e6bfe0d435e29516dd222be5363c3aa |
| T2 | 8864bad3411a7a1dd9285c32a0a4824565b1fac8b0b7a5302e500f298afbd380 | a8e636d95bf3d496a15d872ded18d110cfec257b30f156ce138921b3e4fe0c27 |
| P1 | 1e3e58f4fcc5eb3548b9693ab6f91b1f962e83654fc487a70edec603654d0312 | 034052fa48d9cb0527489b22dd99080335950364d0b949098cefe9af4b9db9fe |
| P2 | 1e3e58f4fcc5eb3548b9693ab6f91b1f962e83654fc487a70edec603654d0312 | 69fae58e1f8bcf08dafd487b535ec06006972baae0829309006ad835fe357523 |
| D | a26220353c9448449274ac6a65d040188dc247433246b4f4e3aa43514646dd9c | 6089f97780e524e2dc7b1f8ad8db4f5dfeb994b3e9628b323e5ff2163c0b5e49 |
| U | 370510617464ff4d2513a639aca820675e8391b1876d5baea52e7d07adf85dc3 | cd00852161cda5578ce07b2732bdef99b02ccc4ab6de53d89af9d8da63470110 |

| 의존성 바이트 내용 | SHA-256 |
|---|---|
| version=1, scale=2 | 174656730cf6087e85192115e6bc1c80e4f46cbb6b03c4c282412e38d25b5812 |
| version=2, scale=3 | 55bd0254b5b43b7f57022f46bd72b9f502c006dbea2a1e48ecee0d7b094aa12a |
| version=2, scale=2 | d636bd9fea2a0f88775ce6aee56864a4b9e4cbb4f2bc62d8249430d9120af896 |

결과:
- A/B: 정상 모드의 동일 선언 입력 쌍에서 1/1 엄격 일치. 두 환경의 경로와 시간 교란을 견뎠다. 일반 재현율 추정은 불가능.
- T1/T2: 입력 지문 동일, 출력 불일치. P1/P2도 입력 지문 동일, 출력 불일치. 고의 누출 모드 두 쌍 모두 strict 비교로 차이를 검출했다.
- D: 의존성 바이트 및 입력 지문이 변경되어 산출물과 실행 결과 모두 변경됨.
- U: dependency version 바이트가 바뀌었고 입력 지문은 변경되었지만 산출물 바이트는 A와 동일. **산출물 digest만 검사하면 승인 입력이 변경된 것을 탐지하지 못한다는 구체적 반례**이다.
- 세 동일 입력 쌍을 (정상 1개 및 의도적으로 비재현인 두 대조 포함) 단순 합산하면 성공한 비교에서 1/3 일치이지만 제품의 재현율로 보고해서는 안 된다.

출처: 직접 실행, 본 파일의 `7.4 재현 코드; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md . 공개 독립 반복 실험 결과는 not found.

### 7.3 서명 및 음성 대조

[실측] 빌드 chroot 외부에 임시 Ed25519 키를 생성하고, builder 문자열·정상 input digest·정상 artifact digest를 가진 로컬 JSON을 서명하였다. 동일 공개키와 승인 manifest를 별도로 보존해 openssl pkeyutl -verify로 검증했다. 이 자체 서명은 학습용이며 in-toto DSSE envelope, 실제 조직 신원·SLSA provenance, 독립 검증자에 대한 증명이 아니다.

| 대조 | 서명 검증 | 입력 검사 | 산출물 검사 | builder 문자열 | AND 판정 |
|---|---|---|---|---|---|
| A 정상 | 참 | 참 | 참 | 참 | 통과 |
| B 정상 재빌드 | 참 | 참 | 참 | 참 | 통과 |
| D, 변경 dependency | 참 | 거짓 | 거짓 | 참 | 거절 |
| U, 출력에 영향 없는 dependency 변경 | 참 | 거짓 | 참 | 참 | 거절 |
| 기존 A에 주석 바이트 추가 | 참 | 참 | 거짓 | 참 | 거절 |
| 변경 입력·출력에 맞춰 서명된 JSON만 편집, 서명은 기존 것 | 거짓 | 거짓 | 참 | 참 | 거절 |

통과 대조 2/2 통과, 위 음성 대조 4/4 올바르게 거절. T/P 쌍은 별도의 비교 시험이다. 승인과 일치하는 입력을 독립적으로 측정한 경우에 한정한다. 악의적 빌더가 의존성 사용을 숨기는 상황, 독립 키 탈취, 실제 SLSA verifier, 실제 제품 배포를 이 실험으로 입증하지 않았다.

출처: 직접 실행, 본 파일 `7.4; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md . 서명·subject·신뢰 검증 설계 근거: https://slsa.dev/spec/v1.2/verifying-artifacts

### 7.4 재현 코드(채팅 실행 드라이버)

다음은 실제 시험과 같은 입력과 검사를 재생하는 코드이다. Linux에서 Git, Python, tar, BusyBox(여기서 사용한 배포판 경로), chroot, unshare, OpenSSL을 필요로 한다. root 또는 해당 namespace/chroot 권한이 필요하므로 운영 서버가 아닌 전용 테스트 환경에서 실행한다. 패키지를 변경하거나 원래 프로젝트를 수정하지 않고 임시 디렉터리에서만 실행한다. 다른 BusyBox/라이브러리/git 버전에서는 입력 manifest 또는 소스 archive 지문이 달라질 수 있으므로 관측한 버전을 함께 기록한다.

```python
import os, subprocess as sp, pathlib as P, tempfile, hashlib, json, shutil
root=P.Path(tempfile.mkdtemp(prefix='x062-'))
repo=root/'repo'; repo.mkdir()

def run(args,**kw):
    return sp.run(args,check=True,stdout=sp.PIPE,stderr=sp.PIPE,**kw).stdout
def sha(b): return hashlib.sha256(b).hexdigest()
def digest(p): return sha(p.read_bytes())
def canon(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()

(repo/'build.sh').write_text('''#!/bin/sh
set -eu
b=/bin/busybox
src=$1
out=$2
scale=$($b sed -n 's/^scale=//p' "$DEP_FILE")
$b sed "s/@SCALE@/$scale/g" "$src/simulator.in" > "$out"
case "$MODE" in
  clean) ;;
  time) printf '# checkout_mtime=%s; clock=%s\\n' "$($b stat -c %Y "$src/simulator.in")" "$BUILD_CLOCK" >> "$out" ;;
  path) printf '# source_dir=%s\\n' "$src" >> "$out" ;;
  *) exit 2 ;;
esac
''')
(repo/'simulator.in').write_text('#!/bin/sh\n# tiny fixture, not production simulator\nprintf "%s\\n" "$(( $1 * @SCALE@ ))"\n')
gitenv=dict(os.environ,GIT_AUTHOR_NAME='X062 fixture',
    GIT_AUTHOR_EMAIL='fixture@example.invalid',
    GIT_COMMITTER_NAME='X062 fixture',
    GIT_COMMITTER_EMAIL='fixture@example.invalid',
    GIT_AUTHOR_DATE='2026-01-01T00:00:00Z',
    GIT_COMMITTER_DATE='2026-01-01T00:00:00Z')
run(['git','init','-q','--object-format=sha1',str(repo)])
run(['git','-C',str(repo),'add','.'])
run(['git','-C',str(repo),'commit','-qm','fixture'],env=gitenv)
rev=run(['git','-C',str(repo),'rev-parse','HEAD']).decode().strip()
source=run(['git','-C',str(repo),'archive','--format=tar',rev])
sd=sha(source)
libs=['/lib/x86_64-linux-gnu/libresolv.so.2',
      '/lib/x86_64-linux-gnu/libc.so.6','/lib64/ld-linux-x86-64.so.2']
runtime={'/bin/busybox':digest(P.Path('/usr/bin/busybox')),
         **{p:digest(P.Path(p)) for p in libs}}
rows={}

def build(name,path,mtime,clock,dep,mode):
    fs=root/name; fs.mkdir(); (fs/'bin').mkdir()
    shutil.copyfile('/usr/bin/busybox',fs/'bin/busybox')
    (fs/'bin/busybox').chmod(0o755); (fs/'bin/sh').symlink_to('busybox')
    for l in libs:
        d=fs/l.lstrip('/'); d.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(l,d); d.chmod(0o755)
    src=fs/path.lstrip('/'); src.mkdir(parents=True)
    run(['tar','-xf','-','-C',str(src)],input=source)
    for p in src.iterdir(): os.utime(p,(mtime,mtime))
    (fs/'dep').write_text(dep); (fs/'out').mkdir()
    cmd=['unshare','-Urn','chroot',str(fs),'/bin/busybox','env','-i',
         'PATH=/bin','TZ=UTC','LC_ALL=C','SOURCE_DATE_EPOCH=1767225600',
         'DEP_FILE=/dep',f'MODE={mode}',f'BUILD_CLOCK={clock}',
         '/bin/sh',path+'/build.sh',path,'/out/simulator.sh']
    run(cmd)
    artifact=fs/'out/simulator.sh'
    result=run(['unshare','-Urn','chroot',str(fs),'/bin/sh',
                '/out/simulator.sh','3']).decode().strip()
    manifest={'source_revision':rev,'source_archive_sha256':sd,
        'build_script_sha256':digest(src/'build.sh'),
        'dependency_sha256':digest(fs/'dep'),'runtime_sha256':runtime,
        'target':'linux/x86_64-shell','mode':mode,'source_date_epoch':1767225600}
    rows[name]={'path':path,'mtime':mtime,'clock':clock,'mode':mode,
        'dep':dep.strip().replace('\n',';'),'input_sha256':sha(canon(manifest)),
        'dep_sha256':manifest['dependency_sha256'],'artifact_sha256':digest(artifact),
        'runtime_3':result,'artifact':str(artifact)}
    return manifest,artifact

a='/build/a'; b='/other/b'; t1=1767225600; t2=1790000000
c1='2026-01-01T00:00:00Z'; c2='2026-09-21T00:00:00Z'
d1='version=1\nscale=2\n'; d2='version=2\nscale=3\n'; d3='version=2\nscale=2\n'
A,artifact=build('A',a,t1,c1,d1,'clean')
B,ba=build('B',b,t2,c2,d1,'clean')
build('T1',a,t1,c1,d1,'time')
build('T2',a,t2,c2,d1,'time')
build('P1',a,t1,c1,d1,'path')
build('P2',b,t1,c1,d1,'path')
D,da=build('D',a,t1,c1,d2,'clean')
U,ua=build('U',a,t1,c1,d3,'clean')

# 실험용 로컬 서명. 실제 SLSA/DSSE 서명은 아님.
key=root/'key.pem'; pub=root/'pub.pem'; payload=root/'payload.json'; sig=root/'sig.bin'
run(['openssl','genpkey','-algorithm','ED25519','-out',str(key)])
run(['openssl','pkey','-in',str(key),'-pubout','-out',str(pub)])
claim={'builder':'urn:x062:local-fixture','input_sha256':sha(canon(A)),
       'artifact_sha256':digest(artifact)}
payload.write_bytes(canon(claim))
run(['openssl','pkeyutl','-sign','-rawin','-inkey',str(key),
     '-in',str(payload),'-out',str(sig)])

def check(man,art,claimed):
    temp=root/'verify.json'; temp.write_bytes(canon(claimed))
    verified=sp.run(['openssl','pkeyutl','-verify','-rawin','-pubin',
        '-inkey',str(pub),'-in',str(temp),'-sigfile',str(sig)],
        stdout=sp.DEVNULL,stderr=sp.DEVNULL).returncode==0
    return {'signature':verified,
        'input':sha(canon(man))==claimed['input_sha256']==sha(canon(A)),
        'artifact':digest(art)==claimed['artifact_sha256'],
        'builder':claimed['builder']=='urn:x062:local-fixture'}

changed=root/'tampered'; changed.write_bytes(artifact.read_bytes()+b'# changed\n')
forged=dict(claim,input_sha256=sha(canon(D)),artifact_sha256=digest(da))
checks={'baseline':check(A,artifact,claim),'B':check(B,ba,claim),
        'changed_dep_D':check(D,da,claim),'unused_dep_U':check(U,ua,claim),
        'tampered_artifact':check(A,changed,claim),'edited_claim':check(D,da,forged)}
print(json.dumps({'revision':rev,'source_archive_sha256':sd,'runtime':runtime,
                  'cases':rows,'checks':checks},indent=2))
```

직접 측정한 runtime content digests:

| 파일 | SHA-256 |
|---|---|
| /bin/busybox | eb7c19bbe1311b43608fc0ae032abc87bd3122fe895a5dec54261d0d1feff19f |
| /lib/x86_64-linux-gnu/libresolv.so.2 | d41dd4adacf5a35df426461dd8a92d7bdd5ba29bb61a1c3531bec0ada386f8dd |
| /lib/x86_64-linux-gnu/libc.so.6 | fa430b8f298f817a266046af84a77533185ad6fc4406c7d3787b5a0a0c207826 |
| /lib64/ld-linux-x86-64.so.2 | 438c546d8e8cc48496bf3a95f753051afd9db66a629a74e31a9ded71586b56e0 |

주의: 드라이버의 canon은 단순한 정수/문자열/dict만 사용하는 이 fixture의 고정 직렬화이며 완전한 RFC 8785 구현이 아니다. 원래 실행에서 사용한 바이트와 동일한 source 템플릿 및 digest 산출 절차를 보존했다. 원래 ephemeral 개인키를 공개하지 않으며 재실행마다 새로운 키를 사용한다. 코드 출처: 본 보고서 자체 실험(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md). 독립적인 외부 검증은 not found.

## 8. 프로젝트 도입 단계와 감사 판정

[제안] 실무 적용 시 다음 세 단계로 나눈다.

- 1단계: 이미 존재하는 릴리스와 시험의 digest 및 source/recipe/입력 지문을 연결. 서명이 없는 역사 자료는 unverified, 소실 자료는 unknown으로 유지한다. 신규 릴리스는 실제 파일 digest 및 provenance 기대값 검사를 배포 전에 강제한다.
- 2단계: 빌더를 신뢰 경계와 함께 평가하고 잠긴 의존성/이미지/recipe를 확보한다. 신뢰된 제어 평면 서명과 별도 재빌더, 시간·경로·의존성 음성 대조를 CI에 도입한다. 실제 제품 릴리스의 엄격 재현율을 처음부터 계측한다.
- 3단계: 배포 후 실제 실행 지문까지 감사하고, changed inputs에서 영향받은 제품·시험·검토를 자동으로 stale 처리한다. 검증 정책 digest가 바뀌면 승인 재계산. 의사결정 복구 실패의 원인(원문 소실, 자료 해시 불일치, 정책 버전 소실, 의존성 누락 등)도 분류한다.

출처: https://slsa.dev/spec/v1.2/build-track-basics ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/verification_summary ; https://reproducible-builds.org/docs/definition/ ; https://www.w3.org/TR/prov-dm/

상태 체계 [제안]:

| 상태 | 조건 | 조치 |
|---|---|---|
| verified | 모든 필수 술어 참, 실제 배포 digest 확인 | 해당 계약 범위 안에서 승인 |
| predeploy_verified | 배포 전 계약 통과, 실제 배포 관측 전 | 실제 deployed 검증으로 승격 전까지 구분 |
| stale | 입력/정책/테스트 버전 변경으로 과거 근거의 현재 적용 불가 | 해당 영향 범위 재검증 |
| mismatch | 동일 선언 입력에서 원본 차이, 또는 후보/배포 digest 불일치 | 출시 거절, 원인 분석 |
| invalid | 서명·신뢰 루트·기대값 검증 실패 | 출시 거절 |
| unknown | 입력·증명서·시험 등 자료 결손 또는 미실행 | 사실 추정 금지, 출시 차단 |

이 상태명은 표준이 아니라 자체 설계이다. 규격상의 증거 비교, verification summary와 연결한다. 근거: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/verification_summary

## 9. 확립/관행/논쟁 정리 및 남은 근거 공백

| 분류 | 판정 및 한계 | 출처 |
|---|---|---|
| 확립 | 동일 선언 소스·환경·명령에서 원본 바이트 동일성이 재현 빌드의 핵심 정의 | https://reproducible-builds.org/docs/definition/ |
| 확립 | SLSA provenance 검증에는 signer, subject, builder 및 기대값 비교가 필요 | https://slsa.dev/spec/v1.2/verifying-artifacts |
| 확립 | SLSA Build L3의 입력 의존성 완전성은 best effort; 독립 재빌드는 가능한 보증 구현 방법이지 의무가 아님 | https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/faq |
| 관행 | 시간 고정, 경로 정상화, 안정 정렬, lockfile·도구 버전·환경 기록, diffoscope 분석 | https://reproducible-builds.org/docs/source-date-epoch/ ; https://reproducible-builds.org/docs/build-path/ ; https://reproducible-builds.org/docs/stable-inputs/ ; https://reproducible-builds.org/docs/recording/ |
| 논쟁/한계 | 정규화 후 동등성은 strict byte equality와 동일한 보증이 아님; 필요한 독립성 수준·비용도 시스템별 상이 | https://blog.google/security/introducing-oss-rebuild-open-source/?hl=en ; https://slsa.dev/spec/v1.2/faq |
| not found | 해당 시뮬레이터의 실제 승인 revision, 실제 deployment digest 및 signed provenance, 현재 Build/Source 레벨, 운영 독립 재빌드 결과 | 프로젝트 원자료 미제공; 외부 출처 not found |
| not found | TAKT·AMS·공통 물리 엔진 각각의 실제 재현율·실패 원인 분포, 재빌드 비용, 실제 입력 추적 완전성, 과거 배포물에 대한 정량 신뢰도 | 실측 자료 미제공; 외부 출처 not found |
| not found | 두 개의 별도 관리 도메인에서 실제 시뮬레이터를 재빌드한 증거, 실제 운영 환경에서 전체 `6 음성 대조를 실행한 증거 | 이번 `7은 소형 fixture만 실측 |

조사 한계: 시드 3개 URL은 실제 열어 확인했다. Bajaj의 DOI 직접 열기와 두 공개 PDF의 페이지 screenshot 요청은 도구 캐시 오류로 실패했으나, 연구자 공개 PDF의 텍스트 원문 및 논문/학회 메타데이터 페이지에서 인용 수치를 확인했다. 그래프 이미지의 육안 검증은 not found. 공개 자료를 조직 전체의 보안 보증 수준이나 시뮬레이션 품질로 일반화하지 않았다. 공식 소스/아티팩트가 지정되지 않아 소형 fixture를 선택한 것은 조사자의 결정이다. 실제 운영 릴리스의 동일성 증명은 미완료이다.

## 10. 최종 권고–근거 URL 대응표

| 권고 ID | 권고 및 출시 합격 조건 | 직접 근거 원문 URL |
|---|---|---|
| X062-R01 | source commit과 실제 소스 묶음 SHA-256을 둘 다 고정, 검토 결정은 정확한 revision에 결합 | https://slsa.dev/spec/v1.2/source-requirements ; https://git-scm.com/docs/git-archive ; https://reproducible-builds.org/docs/definition/ |
| X062-R02 | dependency·recipe·toolchain·외부 모델 포함 실제 빌드 입력 manifest를 고정. 해석된 입력을 독립적으로 관측하며 미확인 재료를 통과시키지 않음 | https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/build-requirements ; https://reproducible-builds.org/docs/recording/ ; https://www.rfc-editor.org/rfc/rfc8785 |
| X062-R03 | 실제 산출물 및 배포 digest 비교, 파일 집합/OCI descriptor 구별 | https://csrc.nist.gov/pubs/fips/180-4/upd1/final ; https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md ; https://github.com/opencontainers/image-spec/blob/main/descriptor.md |
| X062-R04 | 신뢰된 builder/signer로 signed provenance, 빌드 제어 평면과 서명 비밀 분리 | https://slsa.dev/spec/v1.2/build-requirements ; https://github.com/in-toto/attestation/blob/main/spec/v1/envelope.md ; https://slsa.dev/spec/v1.2/build-provenance |
| X062-R05 | 서명뿐 아니라 subject, source, buildType, externalParameters, 실제 입력 및 신원 정책을 배포 전 검증 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://cli.github.com/manual/gh_attestation_verify |
| X062-R06 | 고정 입력을 독립된 새 환경에서 재빌드하여 두 빌드와 실제 원래 배포 후보의 원본 digest 비교 | https://slsa.dev/spec/v1.2/faq ; https://reproducible-builds.org/docs/definition/ ; https://github.com/kpcyrd/rebuilderd |
| X062-R07 | 시간·경로·파일순서·권한 교란 실험, 실패 시 diffoscope; unexplained mismatch 거절 | https://salsa.debian.org/reproducible-builds/reprotest ; https://diffoscope.org/ ; https://reproducible-builds.org/docs/timestamps/ ; https://reproducible-builds.org/docs/build-path/ ; https://mcislab.github.io/publications/2024/emse_rahul.pdf |
| X062-R08 | 의존성 버전/바이트 변경, 출력 동일 사례, 출처 본문 변조, 실제 파일 교체를 필수 음성 대조로 설정 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/build-provenance ; https://arxiv.org/html/2501.15919v1 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md |
| X062-R09 | 실패·미시도를 분모에서 제거하지 않는 재현율, 별도 성공 조건부 재현율 및 증거 회수율 보고 | https://2025.msrconf.org/details/msr-2025-technical-papers/32/Does-Functional-Package-Management-Enable-Reproducible-Builds-at-Scale-Yes- ; https://giacomobenedetti.github.io/files/icse25.pdf ; https://reproducible-builds.org/docs/definition/ |
| X062-R10 | Source와 Build 보증, 기능/물리 검증, strict 재현과 normalized 비교를 별도 판정 | https://slsa.dev/spec/v1.2/source-requirements ; https://slsa.dev/spec/v1.2/faq ; https://reproducible-builds.org/docs/definition/ ; https://docs.oss-rebuild.dev/ |
| X062-R11 | 요구–리뷰–소스–빌드–시험–배포 그래프의 모든 근거를 불변 버전/digest로 연결하고 영향 범위만 재검증, 추적 불완전 시 보수적으로 확대 | https://www.w3.org/TR/prov-dm/ ; https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias ; https://slsa.dev/spec/v1.2/verification_summary |
| X062-R12 | 원래 배포 후보의 승인 digest와 실제 실행 digest/런타임 모델 지문 일치 확인, 감사 시 같은 계약으로 판정 재계산 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/verification_summary ; https://github.com/opencontainers/image-spec/blob/main/descriptor.md |
