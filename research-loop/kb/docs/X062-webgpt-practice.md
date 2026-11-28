---
id: X062-webgpt-practice
question_id: X062
domain: development-management
source: webgpt-practice
title: 독립 재빌드와 산출물 출처 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #39 — 검토한 소스와 실제 실행한 산출물이 동일한 계보를 갖는지 독립적으로 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X062 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X062 실무 조사 보고서 — 검토한 소스가 실제 배포물로 이어졌음을 어떻게 증명하는가

조사일: 2026-11-29 (한국 시간). 대상: TAKT 계열 시뮬레이터 및 에이전트 보조 개발 기록. 조사 범위: 형상관리·출시·공급망 무결성 규격, 공식 벤더 구현, 공개 배포판 및 제품의 운영 기록, 실무형 검증 실험. Deep Research 미사용.

## 0. 요약: 형상 기준선과 배포 관문을 연결하라

일반 조사본을 GitHub master에서 먼저 읽었다. 읽은 파일의 blob SHA는 053a4a16ed72c1fc632510dc95debe0ce3ad85f7이다. 기존 보고서는 해시 수학, SLSA v1.2, 논문별 재현율, W3C PROV, in-toto, reprotest/diffoscope, BusyBox 기반 격리 실험을 이미 상세히 다룬다. 본 보고서는 그 일반론과 논문 수치의 반복을 최소화하고, 새 근거인 ISO/IEC·VDA·NIST, Docker BuildKit의 구체적인 필드, Sigstore와 Google Cloud의 배포 관문, Debian 실제 배포 패키지 재빌드 현황, Go·F-Droid·Bitcoin Core의 운영 사례, npm/PyPI 배포 증명을 중심으로 구성한다. 기존 조사본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md

**핵심 권고 [제안]: 개발 기록의 "검토 완료"와 "배포 완료" 사이에 별도의 불변 출시 기준선(release baseline) 및 출시 승인 관문(release gate)을 둔다.** 승인 기준선에 실제 소스/의존성/도구/모델 지문을 넣고, 빌더의 신원을 인증한 provenance와 산출물 digest를 대조한다. 독립 재빌더의 바이트 비교 결과와 기능 검증을 각각 증거로 저장한다. 승인된 바이트만 설치 또는 실행하고, 배포 후 실제 실행 대상도 확인한다. 재빌드에 성공했다는 주장만으로 출시 승인을 부여하지 않는다. 근거: VDA QMC, Automotive SPICE 4.0 SPL.2/SUP.8, https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; SLSA, https://slsa.dev/spec/v1.2/verifying-artifacts ; Google Cloud, https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en

현장의 핵심 질문은 다음 세 가지다.

| 관문 | 확인 대상 | 아니면 |
|---|---|---|
| 형상 감사 | 무엇이 승인되었고 실제 빌드에 들어갔는가 | 승인 기준선과 입력 불일치·누락이면 차단 |
| 제품 출시 | 누가 어떤 실행에서 어떤 바이트를 생성했고 어떤 시험을 통과했는가 | 신원·서명·시험·재빌드 중 미충족이면 차단 |
| 배포/유지 | 해당 바이트가 실제 대상에 설치되었고 이후에도 정책상 유효한가 | 미관측이면 배포 검증 미완료; 변경·정책 폐기 시 재평가 |

이 표는 프로젝트 제안이며, 형상 감사와 출시 승인의 근거는 위 VDA/ISO 및 배포 관문의 근거는 위 SLSA/Google Cloud 문서이다.

### 0.1 판정의 구분과 가정

- [확립] 공개 규격의 정의·명시된 요건, 또는 수학적 관계. 규격의 적용 대상과 효력을 구별한다.
- [관행/공개 사례] 공식 제품 문서에 구현되어 있거나 특정 프로젝트가 실제 운영하는 방식. 시장 전체의 보급률로 해석하지 않는다.
- [한계/논쟁] 서로 다른 신뢰 모델이나 측정 분모 때문에 일반화할 수 없는 것. 논쟁이 반드시 학계의 대립을 의미하지는 않는다.
- [제안] 이 조사에서 만든 자체 규칙과 수식. 업계 표준이 강제한 수치가 아니다.
- [실측] 이번 채팅의 별도 합성 Node.js 빌드 실험. 일반 조사본의 BusyBox 결과와 합산하지 않는다.
- not found: 공개 원문을 확보하지 못했거나 제품 정보가 제공되지 않아 판정할 수 없음. 0, 합격, 불합격 중 어느 값으로도 자동 치환하지 않는다.

실제 배포물의 파일 목록·공식 출시 리비전·CI 파이프라인·빌더 관리 주체·레지스트리·배포 환경과 키 정책은 지정되지 않았다. 사용자 지정 저장소는 연구 보고서 저장 위치이며, 그 자체를 운영 제품 릴리스 소스로 간주하지 않는다. 실제 물류 판, AMS, 공통 물리 엔진 제품 배포물의 일치 증명은 not found. 기존 일반 조사와 마찬가지로 별도 fixture로 실험하되, 이번에는 Node.js 번들의 내용 지문, 외부 비용계수 패키지, DSSE 방식의 PAE 서명 및 소비자 비교 검사를 사용한다. 생산 배포를 실행하거나 기존 소스를 수정하지 않는다.

## 1. 현장 표준: 단순 Git 이력을 형상관리 및 제품 출시 증거로 승격

### 1.1 규격별 근거 및 적용 범위

| 발행자·연도·문서/venue | 공개 원문에서 확인한 사항 | TAKT 적용 제안과 제한 | 출처 URL |
|---|---|---|---|
| ISO/TC 176, 2017, ISO 10007:2017 Quality management — Guidelines for configuration management (3판) | 제품·서비스의 전 생애 형상관리 지침; 식별, 계획, 변경 통제, 상태 기록, 형상 감사의 관리 과정 | 기준선과 상태 기록을 개발 기록에 추가. SHA-256·SLSA 레벨·재빌드 개수를 이 문서가 규정한다고 볼 수 없음 | https://www.iso.org/standard/10007 ; https://committee.iso.org/sites/tc176/home/projects/published/iso-10007-2017.html |
| VDA Working Group 13, 2023-11-29, Automotive SPICE PRM/PAM v4.0, VDA QMC, SPL.2 (pp. 31–33), SUP.8 (pp. 81–83) | 형상 항목 통제, 기준선의 완전성 및 일관성, 복구 가능성, 관리된 항목으로 제품을 빌드하고 전달 전 출시 승인 | 시뮬레이터의 소스·모델·외부 계수·테스트 결과·출시 승인까지 형상 항목화. 자동차 개발 프로세스 평가 모델을 참고하는 것이지 차량 제품 적합성 인증을 선언하는 것이 아님 | https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf |
| IEC TC 65, 2018, IEC 62443-4-1:2018, 국제표준, 1판 | 산업 자동화·제어 제품 개발/유지관리자의 보안 생애주기 범위에 검증·유효성 확인과 패치 관리가 포함 | 실제 제어 제품에 편입할 때 보안 변경 이력 및 검증 책임의 근거. 일반 게임/해석 도구에 직접 적용 의무라고 단정하지 않음 | https://webstore.iec.ch/en/publication/33615 |
| Murugiah Souppaya, Karen Scarfone, Donna Dodson, 2022, NIST SP 800-218 v1.1 (SSDF), NIST Special Publication | 출시 무결성 정보, 출시 자료 보호 및 구성요소 provenance, 보안 요구·설계 결정 추적을 다루는 보안 개발 관행 | 공급망 증거를 보존·제공하는 체크리스트. 조직의 위험별 통제 정책으로 구현 | https://csrc.nist.gov/pubs/sp/800/218/final ; https://csrc.nist.gov/Projects/SSDF |
| Harold Booth, Michael Ogata, Karen Kent, Murugiah Souppaya, Donna Dodson, 2025, NIST SP 800-218 Rev.1 IPD | SSDF 1.2 초기 공개 초안. 확인된 공식 발행 목록에서는 v1.1 final과 별개 | 초안을 확정 규범으로 인용하지 않음 | https://csrc.nist.gov/pubs/sp/800/218/r1/ipd ; https://csrc.nist.gov/Projects/ssdf/publications |
| OpenSSF SLSA Community, v1.2 approved, 공개 공급망 명세 | Build/Source 보증을 기술적으로 표현하며 산출물 provenance를 기대값과 대조 | 형상관리·출시 관문의 자동 검증 수단. ISO·IEC·VDA 적합성의 자동 대체 수단이 아님 | https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts |

[확립] VDA 원문 PDF의 SPL.2.BP4/BP5 및 SUP.8.BP5/BP7/BP8이 특히 직접 관련된다. pp. 32, 82는 PDF 페이지 이미지도 확인하였다. (a) 릴리스는 통제된 항목으로 구축, (b) 전달 전 승인, (c) 외부 전달에 필요한 기준선, (d) 기준선 일관성, (e) 백업·복구 점검이라는 연결이 명시적이다. 위 원문을 바탕으로 아래 표를 프로젝트 작업 산출물에 대응시켰다. 출처: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf

| Automotive SPICE 근거 | 프로젝트 출시 판에서 실제 요구할 증거 [제안] |
|---|---|
| SUP.8.BP1–2 | 형상 항목 선정 기준 및 항목별 ID, 버전, 역할, 저장 위치, 접근 권한, 상태 |
| SUP.8.BP3–4 | 브랜치/변경 병합 통제 및 직접 수정 감시, 에이전트 변경의 승인된 revision 식별 |
| SUP.8.BP5–7 | 승인 기준선의 내용 주소 manifest, 필요한 항목의 완전성과 서로 모순되지 않는 승인/시험 상태 |
| SUP.8.BP8 | 실제 삭제된 원문·빌드 입력·산출물을 보존소에서 회수하여 digest 및 판정 재실행 |
| SPL.2.BP1–3 | 릴리스 범위, 시험/출시 합격 기준, 릴리스 고유 ID |
| SPL.2.BP4–5 | 승인 manifest로 빌드, provenance 검증, 재빌드 검사, 승인된 digest의 배포 |
| SPL.2.BP6–8 | 릴리스 노트, 지원 범위, 실제 전달한 산출물과 전달 증거 |

모든 위 행의 근거: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf . 표의 SHA-256/자동 검증/개발 기록 구현은 조사자의 제안이며 원문의 직접 요구와 구별한다.

### 1.2 지식베이스는 "기록을 복구할 수 있음"까지 증명해야 한다

[확립] SSDF PS.3은 출시 자료의 장기 보존을 대상으로 한다. NIST의 v1.1 변경 요약에서 PS.3.2는 릴리스 구성요소 provenance, PW.1.2는 보안 요구 및 설계 결정 추적을 명시한다. v1.1의 PS.2/PS.3은 공급받은 바이트의 무결성을 확인할 자료와 과거 출시의 조사 가능한 근거를 확보하는 데 대응한다. NIST 원문 PDF 직접 열기는 timeout이었으므로 공식 발행 페이지와 프로젝트 요약을 근거로 사용하고 세부 요구사항 원문 전체 열람은 not found. 보조 벤더 매핑은 표준 자체가 아니다. 출처: https://csrc.nist.gov/Projects/SSDF ; https://csrc.nist.gov/pubs/sp/800/218/final ; https://scribe-security.github.io/docs/configuration/initiatives/ssdf/

[제안] 예전 보고서에 URL이 살아 있거나, 해시 문자열이 있다는 것만으로 recovery 완료라 하지 않는다. 릴리스 판마다 다음의 봉인된 감사 패키지를 남긴다.

| 항목 | 반드시 재검사할 내용 | 근거 |
|---|---|---|
| 검토 의사결정 | 승인자가 검토한 commit/tree 및 요구사항, 테스트, ADR 원문 바이트와 승인 사유 | VDA SPL.2 및 SUP.8, https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf |
| 빌드 기준선 | 실제 사용한 소스 archive, 외부 의존 파일, 빌드 명령·도구·target, 환경 계약 | Debian buildinfo, https://manpages.debian.org/testing/dpkg-dev/deb-buildinfo.5.en.html ; SLSA, https://slsa.dev/spec/v1.2/build-provenance |
| 출시 증명 | 서명한 provenance 원문, 실제 digest, 신뢰한 공개키/issuer, 검증 정책과 결과 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://docs.sigstore.dev/quickstart/quickstart-cosign/ |
| 실제 전달 및 실행 | 후보 바이트와 전달/설치 바이트, 배포 위치·대상·플랫폼 및 관측 결과 | https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en ; VDA SPL.2, https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf |
| 복구 시험 | 삭제·이동·도구 교체 상황에서 승인 근거의 원본을 회수해 digest를 확인하고 판정을 다시 실행 | VDA SUP.8.BP8, https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://csrc.nist.gov/Projects/SSDF |

[한계] SEMI·VDI·ASTM·SAE 또는 IEC 62443의 세부 유료 조항 중 이 일반 소프트웨어 시뮬레이터의 SLSA provenance schema, 독립 재빌더의 수, 재현율의 합격 수치까지 직접 규정하는 공개 근거는 not found. ISO/IEC 원문의 유료 전문도 미확보이므로 적합성·인증을 단언하지 않는다. 표준 적용 범위는 제품의 의도된 사용 및 계약에 따라 별도 확정한다.

## 2. 벤더 실무: 배포 전에 실제로 읽을 수 있는 필드와 놓치는 필드

### 2.1 Docker BuildKit: provenance가 보인다고 완전하다고 볼 수 없다

Docker Inc., Docker Docs, Provenance attestations 및 SLSA definitions (지속 갱신 공식 매뉴얼, 2026-11-29 열람).

[관행] BuildKit에서는 다음과 같이 출처 증명의 상세도와 스키마를 지정할 수 있다. 문서상 기본은 min, v0.2이며 v1을 명시적으로 선택할 수 있다. max에는 Dockerfile/LLB와 빌드 단계 매핑 등 더 상세한 정보가 들어가지만 build args 값이 노출될 수 있다. 비밀 값은 build arg가 아닌 secret mount 등으로 전달한다. 출처: https://docs.docker.com/build/metadata/attestations/slsa-provenance ; https://docs.docker.com/build/metadata/attestations/slsa-definitions/

~~~bash
# 개념 예시. 실제 운영 빌드/레지스트리에는 미실행.
docker buildx build --provenance=mode=max,version=v1 \
  --sbom=true --tag "$IMAGE:$VERSION" --push .
docker buildx imagetools inspect "$IMAGE@$DIGEST" \
  --format '{{ json .Provenance.SLSA }}'
~~~

이 명령에서 tag는 조회/편의 이름이고, 검증의 기준은 실제 manifest digest로 지정한다. 이미지 재현성 자체를 검사하는 명령은 아니다. 플랫폼, Buildx 버전, 출력 구조를 실제 설치 환경에서 확인할 필요가 있다. 근거: https://docs.docker.com/build/metadata/attestations/slsa-provenance ; https://docs.cloud.google.com/binary-authorization/docs/deploying-containers

| 읽을 필드 | 공급자 설명 [확립/관행] | 프로젝트 관문 [제안] |
|---|---|---|
| subject[].digest.sha256 | 대상 산출물에 연결 | 실제 이미지 manifest와 비교. image index/플랫폼 manifest 및 attestation manifest를 혼동하지 않음 |
| buildDefinition.buildType | 빌드 정의 타입 | 승인한 BuildKit buildType/버전 허용 목록 |
| buildDefinition.externalParameters.configSource / request | 소스 및 호출 인자 | 실제 revision, target, 빌드 인자 기대값 확인 |
| buildDefinition.resolvedDependencies | 관측한 외부 자료 | base image·Git·원격 tar 및 별도 입력 manifest를 모두 검사 |
| runDetails.builder.id | 빌더 식별 주장 | 서명자 신원, 실제 호스팅 플랫폼 신뢰 정책과 결합 |
| runDetails.metadata.buildkit_completeness | BuildKit 범위에서의 완전성 표시 | request=false/누락이면 필요한 별도 실측 자료 없이는 승인 금지 |
| runDetails.metadata.buildkit_hermetic | BuildKit의 네트워크 관련 조건 표시 | 실제 다운로드 입력과 cache/host mount를 따로 검사 |
| runDetails.metadata.buildkit_reproducible | 재현 가능하다고 의도했음을 표시, 사용자 파라미터로 설정 가능 | true를 재빌드 성공 증거로 사용 금지 |

표의 공개 필드 출처: https://docs.docker.com/build/metadata/attestations/slsa-definitions/ ; https://slsa.dev/spec/v1.2/build-provenance . subject 검증: https://slsa.dev/spec/v1.2/verifying-artifacts . OCI 경계: https://github.com/opencontainers/image-spec/blob/main/descriptor.md

특히 [확립] Docker의 reproducible 표시는 사용자가 reproducible=true로 지정할 수 있다. 따라서 기록 하나에서 "reproducible=true"라는 문장이 발견되어도 실제 재빌드한 두 산출물의 digest를 보지 않은 한 재현성이 검증된 것으로 평가하면 안 된다. local untracked source와 min mode는 일부 자료의 완전성 한계가 있다. Docker 문서의 필드 의미가 명확히 보여주는 반례이다. 출처: https://docs.docker.com/build/metadata/attestations/slsa-definitions/

[관행] 빌드 캐시 역시 증거의 신선도를 왜곡할 수 있다. Docker는 RUN 명령 캐시가 시간 경과만으로 자동 무효화되지 않으며, secret의 실제 값 변경이 캐시 무효화를 유발하지 않는다고 설명한다. 독립 재빌드용 새 워커에는 공유 writable 캐시를 연결하지 않고, 설치 패키지 및 base image의 버전/내용을 고정하며, 인증 비밀은 원문에 기록하지 않되 승인된 비밀 버전 식별자와 다운로드 자료 digest를 별도로 보존할 것을 권한다. provenance가 secret 값을 숨기는 것은 적절하지만, 입력 변경을 보지 않아도 된다는 의미는 아니다. 출처: https://docs.docker.com/build/cache/invalidation/ ; https://docs.docker.com/build/metadata/attestations/slsa-provenance ; https://slsa.dev/spec/v1.2/build-requirements

### 2.2 실제 소비자 검증: 서명과 기대 신원을 묶고 배포 자체를 막는다

[관행] Sigstore Cosign은 키 기반 검증 외에 OIDC 발급자와 인증서 신원 기준 검증을 제공한다. GitHub Actions workflow에 대한 신원 표현에는 workflow 경로 및 ref가 포함될 수 있으며, 이를 허용한 저장소·workflow와 대조할 수 있다. Cosign 문서에는 claim 검사를 끄는 옵션도 존재하므로 배포 관문에서는 그런 설정을 허용하지 않는 것이 중요하다. 출처: Sigstore, 공식 verification 매뉴얼, https://docs.sigstore.dev/cosign/verifying/verify/ ; https://docs.sigstore.dev/quickstart/verification-cheat-sheet/

~~~bash
# 예시: 실제 이미지/issuer/identity 및 버전을 확정한 뒤 사용.
cosign verify "$IMAGE@$DIGEST" \
  --certificate-identity "$APPROVED_WORKFLOW_IDENTITY" \
  --certificate-oidc-issuer "$APPROVED_ISSUER"
# 이어서 verify-attestation 및 승인 provenance의 subject/parameters/inputs를 검증.
# verify 성공만으로 review/QA/전체 의존성 승인 여부를 참으로 하지 않는다.
~~~

[관행] Sigstore Kubernetes policy-controller는 이미지의 서명·attestation과 CUE/Rego 정책을 검사하는 배포 admission 구현이다. 맞는 정책들 간에는 AND, 각 정책에 허용된 authority 간에는 OR 관계를 적용한다. namespace opt-in 설정 및 정책 미일치 시 동작도 감사해야 한다. 출처: https://docs.sigstore.dev/policy-controller/overview/

[관행] Google Cloud Binary Authorization은 빌드·QA 등 수행 활동을 이미지 digest에 연결한 attestation으로 표시하고 배포 시 attestor를 이용해 확인한다. 평가/강제 모드에는 attestation 요구 및 차단/감사 로그 방식이 있다. 이 서비스의 공식 배포 문서는 이미지 digest를 사용할 것을 지시한다. 단, 제품 문서에 명시된 검사 대상 및 예외를 확인해야 하며, 모든 런타임 모델 파일을 이 기능이 자동 검증하는 것은 아니다. 출처: https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en ; https://docs.cloud.google.com/binary-authorization/docs/key-concepts ; https://docs.cloud.google.com/binary-authorization/docs/deploying-containers

[제안] 일반적인 추상 설계보다 다음의 역할 분리가 실제 구현에 가깝다.

| 역할 | 증명하는 내용 | 분리할 권한 |
|---|---|---|
| 소스 검토자 | 승인 revision 및 기준선 | 릴리스 서명키 및 배포 권한과 분리 |
| 신뢰 빌드 서비스 | 해당 입력에서 생성한 artifact와 provenance | 에이전트가 provenance 본문·서명 비밀을 임의 변경하지 못함 |
| 독립 재빌더 | 원래 후보와의 바이트 비교 및 차이 로그 | 원래 빌더의 결과·캐시를 그대로 재사용하지 않음 |
| QA/물리 검증 | 해당 artifact/input에서 요구된 시뮬레이션 시험 통과 | 미실행 시험에 대한 수동 통과 금지 |
| 배포 승인기 | 사전 정책으로 위 증거를 조합하고 실제 대상 digest 승인 | 개발 에이전트에 정책 변경/우회 권한을 주지 않음 |
| 운영 관측기 | 설치/실행 digest와 런타임 manifest | 출시 승인 시점과 다른 관측값을 따로 저장 |

근거: https://docs.cloud.google.com/binary-authorization/docs/key-concepts ; https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/faq . 역할 분리 정도와 승인자 수는 자체 위험 정책이다.

### 2.3 npm/PyPI: 의존성 자체의 서명·출처도 별도로 읽는다

| 벤더/프로젝트, 공식 문서 | 확인 가능한 것 [관행] | 적용 한계 |
|---|---|---|
| npm Docs, Generating provenance statements | provenance attestation과 publish attestation 구별; npm audit signatures로 검증 가능. 공개 소스와 지원 CI 조건을 확인 | provenance가 악성 코드 부재 또는 strict 재현을 보증하지 않음. private repository 제한 주의 |
| PyPI, Digital attestations, PEP 740 구현 | wheel/sdist 개별 배포 파일의 digest 및 workflow 신원 연결; SLSA Provenance 및 PyPI Publish 유형 | 프로젝트 이름/버전만 같다고 전체 wheel이 같은 것이 아님. 실제 선택된 플랫폼 파일과 hash를 기록 |
| Debian dpkg, deb-buildinfo(5) | 원래 빌드 환경을 기록하는 공개 형식. Installed-Build-Depends, Checksums-Sha256, Environment, Build-Architecture 등 | 전체 사용자 정의 빌드의 의존성 폐쇄성을 자동 보장하지 않음 |

출처(행 순서): https://docs.npmjs.com/generating-provenance-statements/ ; https://docs.npmjs.com/trusted-publishers/ ; https://docs.pypi.org/attestations/ ; https://manpages.debian.org/testing/dpkg-dev/deb-buildinfo.5.en.html

[관행/숫자] npm 문서의 설명용 CLI 출력 예는 감사 패키지 1,267개, 검증된 registry signature 1,267개, 검증된 attestation 74개, 처리 시간 6초이다. 74/1267 = 약 5.84%이고 서명 수와 attestation 수의 분모는 예시 감사 패키지 개수이다. **실제 npm 전체 조사나 실측 보급률이 아니다.** PyPI 문서에는 허용된 두 predicate 유형 각각 하나씩, 업로드 파일당 최대 두 attestations가 지원된다고 설명한다. 숫자는 플랫폼의 문서화된 사례/제한이며 제품 출시 목표치가 아니다. 출처: https://docs.npmjs.com/generating-provenance-statements/ ; https://docs.pypi.org/attestations/

[제안] TAKT의 TS/npm 및 Python 모델 패키지에 대해 lockfile, 실제 tarball/wheel hash, provenance 유무 및 검증 상태를 각각 저장한다. 특정 의존성에 provenance가 없는 것은 unknown/not found로 기록한다. 모든 의존성에 특정 SLSA 레벨을 강제하는 것은 별도 공급망 위험 정책이며 Build Track 레벨에서 자동으로 상속되는 속성이 아니다. 근거: https://slsa.dev/spec/v1.2/faq ; https://docs.npmjs.com/generating-provenance-statements/ ; https://docs.pypi.org/attestations/

## 3. 공개 운영의 재빌드 사례와 실패 분포: 실제 배포 바이트를 기준으로 측정

### 3.1 Debian — 배포판의 원래 패키지 재현과 환경 교란 시험을 구별

Holger Levsen 및 Debian Reproducible Builds 기여자, reproduce.debian.net(2024–2026 운영 공개 페이지); dpkg 개발팀, deb-buildinfo(5) 매뉴얼; Gioele Barabucci(2024), Debian Bug Tracking System #1089197.

[공개 사례] reproduce.debian.net은 배포 아카이브에 있는 실제 바이너리를 원래 buildd가 작성한 .buildinfo로 재빌드한다. rebuilderd가 debrebuild를 호출하고, debootsnap·mmdebstrap·sbuild 등을 사용해 원래 버전의 빌드 재료를 회수한다. 이 서비스는 배포된 바이너리와의 대조가 목적이며, 의도적으로 환경을 바꾸어 원인을 찾는 테스트 서비스와 구분한다. 소스: https://reproduce.debian.net/trixie.html ; https://manpages.debian.org/testing/dpkg-dev/deb-buildinfo.5.en.html

[공개 수치] 검색 인덱스가 2026-11-29에 제공한 trixie arch:all main+non-free-firmware 공개 상태의 관측값은 다음과 같다. 해당 상태 페이지를 직접 open한 요청은 cache miss였고 요약 페이지는 오래된 동적 로딩 화면이므로, 아래는 검색 스냅숏으로 확인된 수치이며 실시간 값이라고 보증하지 않는다.

| 상태 | 바이너리 패키지 개수 |
|---|---:|
| good | 22,168 |
| bad | 2,023 |
| fail | 1 |
| unknown | 0 |
| 합계 | 24,192 |

스냅숏 표시 reproduced 91.63%, build progress 100.00%. 자체 계산 22,168/24,192 × 100 = 91.63%. 여기서 재현율은 arch:all 표본 내 바이너리 패키지의 재현 성공 비율이며, Debian 전 배포판/전 아키텍처 수치가 아니다. 출처: https://reproduce.debian.net/all/trixie.html ; https://reproduce.debian.net/trixie.html

[공개 수치, 직접 열람한 별도 과거 스냅숏] 실패 상세 페이지는 캐시된 2026-04-15 03:42:05 갱신본을 열어 확인했다. 최신 검색 결과에 2026-11-28 12:42:29 갱신본도 반환됐으나, 시점이 섞이지 않도록 아래는 직접 열린 4월 자료만 사용한다.

| 상세 분류 | 영향을 받은 bad 바이너리 패키지 | 전체 해당 분류표 대비 비율 | 관련 bad 소스 패키지 |
|---|---:|---:|---:|
| dh-buildinfo 관련 재현 실패 | 994 | 43.07% | 988 |
| dh-r 관련 재현 실패 | 519 | 22.49% | 519 |
| 기타 재현 실패 | 653 | 28.29% | 454 |
| size limit (not fatal) | 84 | 3.64% | 1 |
| metasnap 패키지 부재 | 9 | 0.39% | 7 |
| debootsnap 실패 | 16 | 0.69% | 3 |
| dpkg-buildpackage 실패: dh-r | 16 | 0.69% | 16 |
| 기타 dpkg-buildpackage 실패 | 15 | 0.65% | 9 |
| old dpkg | 1 | 0.04% | 1 |
| fakeroot in LD path | 1 | 0.04% | 1 |
| 전체(사이트 표시) | 2,308 | 100% (반올림) | 1,999 |

출처: https://reproduce.debian.net/all/stats/trixie/ (2026-04-15 캐시). 단위는 실패 이유에 연결된 패키지 개수이며, 전체 제품 빌드 시도 개수나 원인 발생 확률이 아니다. 소스 패키지 행별 합계는 중복 등의 이유로 전체 unique 소스 집계로 사용하지 않는다. 11월 요약 상태의 bad 2,023과 4월 원인표의 2,308을 결합해 비율을 계산하지 않는다. 사이트의 상세 분류표 자체와 상태 페이지는 조회 시각·대상 정의가 다를 수 있다.

실제 이슈 #1089197에서는 R 패키지의 Recommends/Suggests 메타데이터가 재빌드 과정에서 빠지는 차이가 보고되었다. 원문은 2025-08-12 버전에서 수정되었다고 기록한다. 하나의 공통 도구 문제가 다수 패키지로 전파될 수 있다는 현장 사례이며, 최신 릴리스/모든 버전에서 문제가 없어졌다는 뜻은 아니다. #1068809는 상세 페이지 열람 실패로 개별 기술 원인 not found. 출처: https://bugs.debian.org/1089197 ; https://reproduce.debian.net/all/stats/trixie/

[제안] VCCA형 개발 기록에서 bad가 많이 발견되었을 때, 제품 수만 세지 말고 공통 도구/공통 의존성 root cause를 따로 집계한다. 재료를 회수하지 못한 실패와 바이트 비교 불일치를 분리한다. 원래 배포물을 대조하는 독립 재빌드 큐와 환경 교란 테스트 큐는 서로 다른 상태판으로 운영한다. 근거: 위 Debian 공개 운영/오류 통계.

### 3.2 Go·F-Droid·Bitcoin Core: 출시 운영에 내장된 검증

| 발행자·연도·venue | 운영 방법 | 적용할 실무 | 출처 URL |
|---|---|---|---|
| Russ Cox, 2023-08-28, The Go Blog, Perfectly Reproducible, Verified Go Toolchains | Go 1.21부터 툴체인 배포물 재현을 위해 호스트 C 도구·경로 등 불필요한 입력을 제거. gorebuild 공개 검증 보고서는 일일 실행, 예시 병렬 빌드 옵션 -p=4 | 빌더가 플랫폼별로 다를 수 있어도 고정 target의 출력이 같은지 검사하고 원래 공개 배포물과 비교. -p=4는 예시 병렬도이지 보안 임계값이 아님 | https://go.dev/blog/rebuild ; https://go.dev/rebuild |
| F-Droid 프로젝트, 연도 미표기, Reproducible Builds 공식 가이드 | upstream APK의 서명을 재빌드 APK에 복사해 검증; 적절히 일치하는 경우에만 해당 upstream APK를 게시하는 운영 방식 | 코드 서명 전 payload와 서명 후 출시 바이트를 나누어 비교. 사용자의 실제 다운로드 artifact 검증까지 포함 | https://f-droid.org/docs/Reproducible_Builds/ |
| Bitcoin Core 개발자/빌더 공동체, 연도 미표기, guix.sigs 및 release-process 공식 저장소 문서 | noncodesigned.SHA256SUMS와 all.SHA256SUMS 및 분리된 PGP 서명으로 두 단계의 산출물 검증; 별도 빌더가 자신의 결과와 다른 서명을 검증 | 재빌더가 설치본에 대조하는 원본 checksum 및 승인 공개키를 저장. Windows/macOS 코드 서명 추가 이전과 이후에 각각 digest 보존 | https://github.com/bitcoin-core/guix.sigs/blob/main/README.md ; https://github.com/bitcoin/bitcoin/blob/master/contrib/guix/README.md ; https://github.com/bitcoin/bitcoin/blob/master/doc/release-process.md |
| Yocto Project 기여자, 연도 미표기, Reproducible Builds 프로젝트 위키 | 임베디드/시스템 이미지에서 시간·호스트·경로 차이를 제거하려는 목표와 제약을 설명 | 장비용 이미지처럼 배포 환경 자체가 복잡하면 toolchain/호스트/target을 형상 항목으로 관리 | https://wiki.yoctoproject.org/wiki/Reproducible_Builds |

[한계] Go 1.21에 관한 주장은 Go 개발팀의 특정 toolchain 배포물에 대한 기술 보고이며, 모든 Go 프로그램/CGO 의존성에 자동 적용되지 않는다. Yocto 프로젝트 전 제품의 최신 strict 재현율, F-Droid 모든 앱의 현재 재현율, Bitcoin 모든 빌더의 독립 관리 도메인 수/성공률, 사기업의 내부 릴리스 재빌드 비용에 대한 일관된 공개 분모는 not found. 운영 문서가 제공하는 절차와 도구를 활용하되 사례를 무리하게 통합하지 않는다. 출처: 위 표 원문.

### 3.3 벤더들이 실제 보고한 불일치의 유형

| 실제 원인/관측 | 현장의 조치 | 근거 URL |
|---|---|---|
| Go의 호스트 C 컴파일러/동적 링크 환경 등 불필요한 영향 | 빌드 자체에서 비본질적 입력을 제거; 검증 도구가 배포물과 비교 | https://go.dev/blog/rebuild |
| Android apksigner 빌드 도구 35.0.0-rc1 이후 호환성 문제, 34 사용 workaround 및 baseline profile 비결정성 기록 | 빌드·서명 도구를 고정; 문제 버전을 교체하면 새 기준선/재검증 | https://f-droid.org/docs/Reproducible_Builds/ |
| Debian .buildinfo 수집/재료 회수/빌드 도구 문제 및 메타데이터 누락 | 빌드 입력 버전 회수, 실패 분류 및 개별 diffoscope 보고서 | https://reproduce.debian.net/all/stats/trixie/ ; https://bugs.debian.org/1089197 |
| Docker 빌드 args 정보 누락, local context의 불완전성, RUN cache 및 secret 변경의 영향 | v1/max와 추가 실제 입력 검사, cache 정책 검증 | https://docs.docker.com/build/metadata/attestations/slsa-definitions/ ; https://docs.docker.com/build/cache/invalidation/ |
| 서명 후 바이너리 차이 | 서명 전·후 제품의 바이트 경계를 사전 정의하고 별도 digest로 검증 | https://github.com/bitcoin-core/guix.sigs/blob/main/README.md ; https://f-droid.org/docs/Reproducible_Builds/ |

위는 기술 사례이지 랜덤 표본으로 얻은 원인 발생률이 아니다. 평균 수정 시간, 전체 제조 시뮬레이터의 빌드 실패율 또는 허용되는 SHA-256 mismatch 수에 관한 산업 공통 숫자는 not found.

## 4. SLSA 요구와 현실의 간극: provenance를 신뢰할 조건

[확립] Reproducible Builds 정의는 지정된 소스·환경·빌드 절차를 바탕으로 임의의 주체가 같은 지정 산출물 바이트를 만드는 성질이다. SLSA FAQ는 그러한 성질과 서로 독립된 빌드 플랫폼이 실제로 확인한 verified reproducible을 구분한다. 후자는 빌드 위변조에 대한 보완 방식이지 소스·의존성·배포의 모든 위협 해결책이 아니다. 두 플랫폼이 같은 취약한 파이프라인이나 공급원을 사용하면 독립성 가정이 무너질 수 있다. 시드 URL 3개 모두 직접 열람했다. 출처: https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/build-provenance

| SLSA v1.2 Build 단계 [확립] | 핵심 범위 | 실무 증거 [제안] |
|---|---|---|
| L0 | 보증 요건 없음 | 현재 실제 레벨 미평가라면 unknown |
| L1 | provenance가 존재하는 일관된 빌드 및 배포 | artifact digest와 build recipe/실행 기록 |
| L2 | 호스팅 플랫폼과 인증 가능한 provenance | 신뢰할 signer와 builder 조합, 서명 검증 결과 |
| L3 | tenant 위조에 강한 provenance 및 격리된 빌드 | 제어 평면의 생성/검증, 비밀 보호, 매 실행 격리 및 교차 오염 방지 증거 |

출처: https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/build-track-basics ; https://slsa.dev/spec/v1.2/assessing-build-platforms . 현행 Build Track에 L4를 추가하지 않는다. Source Track의 리뷰 통제는 별도이므로 Build L3가 소스 검토를 자동 입증하지 않는다. 출처: https://slsa.dev/spec/v1.2/source-requirements

[중요한 규격 해석] L3에서도 provenance 필드에 대한 허용 예외가 존재하며, resolvedDependencies의 완전성은 best effort이다. L3에서는 사용자 정의 build steps에서 서명 비밀에 접근할 수 없어야 하고, 신뢰된 제어 평면이 원칙적으로 내용을 생성 또는 검증한다. schema 형식 검사 통과 또는 빌더 자신이 선언한 level만으로 플랫폼 보증을 판정하지 않는다. 출처: https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/assessing-build-platforms

### 4.1 실제 기록에 필요한 최소 provenance 경로

[확립] SLSA v1.2 Build Provenance의 predicateType URI는 https://slsa.dev/provenance/v1 이다. 이 값과 명세 문서의 URL을 혼동하지 않는다. 공급자는 buildType으로 실제 빌드 정의의 의미를 특정하고 builder.id로 신뢰 경계를 나타낸다. in-toto statement의 subject digest는 산출물 바이트와 대조한다. 출처: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md

| 스키마 경로 | 본 프로젝트에서 제출/검증해야 하는 실제 증거 |
|---|---|
| _type, predicateType | in-toto Statement v1 및 SLSA Provenance v1 |
| subject[].name, subject[].digest | 명시된 배포 artifact의 실제 SHA-256 |
| predicate.buildDefinition.buildType | 승인된 recipe/workflow 정의 및 version |
| predicate.buildDefinition.externalParameters | 승인 repo, commit, target, build mode와 기대값 |
| predicate.buildDefinition.internalParameters | 빌더가 관측한 설정(비밀 원문 제외) |
| predicate.buildDefinition.resolvedDependencies | 실제 checkout·도구·dependency·model manifest URI와 digest |
| predicate.runDetails.builder.id | 신원 정책과 결합한 빌드 플랫폼 식별 |
| predicate.runDetails.metadata | invocationId, 실제 실행 시각 및 감사 기록 |
| predicate.runDetails.byproducts | 실행 로그와 부수 자료의 참조/해시 |

스키마 원문: https://slsa.dev/spec/v1.2/build-provenance . 이 표의 프로젝트 기대값은 추가 정책이다. 실제 파일은 서명된 statement/envelope와 분리된 검증 결과까지 보존한다. 신뢰 루트의 수명/회수/폐기 정책은 별도이다. 출처: https://github.com/in-toto/attestation/blob/main/spec/v1/envelope.md ; https://docs.sigstore.dev/quickstart/quickstart-cosign/

### 4.2 현장에서 적용할 검증식

아래 수식은 SLSA와 ISO/VDA 출시 관문을 기계적으로 연결하기 위해 만든 [제안]이며 업계 공통 수식으로 공인된 것이 아니다.

$$
h_s=H(S),\quad h_m=H(C(M)),\quad h_a=H(A)
$$

- H: SHA-256. 출력 256 bit, 즉 32 byte; 16진수 문자열 64자리. 입력 S,A는 원본 바이트, byte. M은 형상 기준선 및 실제 빌드 입력 manifest, C는 고정 직렬화.
- S: 승인 리비전에서 추출한 소스 묶음. Git commit ID는 별도 보존한다.
- M: source digest, 실제 dependency byte digest, recipe/toolchain digest, target 및 실제 의미 있는 입력. 버전 변경만으로 결과가 동일해도 manifest digest를 새로 계산한다.
- A: 검증할 실제 배포 바이트. 멀티 파일은 종류/경로/권한 및 해시를 정의한 manifest로 경계를 정하고 원래 배포 archive도 별도 해시한다.
- 서로 다른 digest는 바이트가 다름을 증명한다. 같은 digest는 안전한 충돌 저항성 가정하에서 일치 증거이다. 근거: NIST FIPS 180-4, https://csrc.nist.gov/pubs/fips/180-4/upd1/final ; https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/build-provenance

$$
V_{prov}=Sg\land Id\land Sc\land Su\land Src\land Rcp\land Mat\land Cl
$$

| 불리언(단위 없음) | true의 의미 | false/unknown 예시 |
|---|---|---|
| Sg | 서명 및 신뢰 루트, 필요한 인증서/로그 검증 | 위조·자료 부재·미승인 키 |
| Id | signer와 builder.id 조합이 사전 평가한 플랫폼/권한에 해당 | 같은 repo이나 다른 미승인 workflow |
| Sc | statement/predicate 및 buildType의 의미 해석 성공 | 스키마 불일치/unknown type |
| Su | 실제 A의 H(A)와 subject digest 일치 | 태그만 같거나 파일 교체 |
| Src | 실제 canonical repo 및 revision/소스 지문이 승인값 | checkout 이후 수정 |
| Rcp | 실제 recipe/target/빌드 인수와 승인 기준선 일치 | build arg 누락 |
| Mat | 실제 M의 지문이 승인 M과 일치 | 출력 동일하나 외부 모델/버전이 바뀜 |
| Cl | 승인된 입력 범위의 관측·폐쇄성 검사가 충분 | 미승인 호스트 파일/네트워크/캐시 영향 미확인 |

모든 술어는 사전 정책에 의해 실제 증거로 판정한다. SLSA 요구와 자체 강화 항목을 혼동하지 않는다. 특히 Mat/Cl은 자체 강화이며 SLSA의 best effort를 완전성 보증으로 해석하지 않는다. 출처: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/build-requirements ; https://docs.docker.com/build/metadata/attestations/slsa-definitions/

$$
V_{release}=V_{prov}\land Review\land QA\land Rebuild\land NoMismatch
$$

$$
Rebuild=Independent(B_0,B_1)\land \mathbf{1}[H(A_0)=H(A_1)]
$$

$$
V_{running}=V_{release}\land \mathbf{1}[H(A_{running})=h_{a,approved}]\land RuntimeInputsOK
$$

Review: 그 소스/입력 기준선의 승인 유효성; QA: 출시 계약에 의해 선택한 시험 결과; NoMismatch: 설명되지 않은 지정 artifact의 원본 불일치가 없음. B0/B1은 원래 빌더와 재빌더, A0/A1은 원래 배포 후보와 재빌드 바이트, A_running은 실제 설치/실행 대상으로 관측한 바이트. RuntimeInputsOK: 동적 FMU, 계수, 판 데이터, 설정의 별도 일치 검증. 중요 출시에는 최소 원래 빌더 1개와 독립 재빌더 1개를 제안한다. 두 빌더의 수는 SLSA 의무나 통계적 보증 확률이 아니다. 배포 전에는 V_running을 통과로 표시할 수 없다. 근거: https://slsa.dev/spec/v1.2/faq ; https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en ; VDA SPL.2 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf

[한계] 바이트가 동일하면 해당 프로그램의 물리 결과가 타당하거나 요구사항이 적절하다는 결론은 나오지 않는다. 빌드·출시 승인과 기능/물리 모델 유효성은 각각 다른 검사로 관리한다. 근거: SLSA의 위협 범위 https://slsa.dev/spec/v1.2/faq ; VDA의 별도 release 기준 https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf

## 5. 관측 지표: 감사 판에서 분모를 드러내는 방식

운영 대상을 정할 때 release × target × artifact 집합의 불변 튜플을 1개 시험 단위로 정의한다. 기존 일반 조사에서의 지표를 실무 큐와 연결해 보완한다.

| 지표 [제안] | 수식과 분모 | 운영 규칙 |
|---|---|---|
| 전체 엄격 재현율 | R_all = 100 × G/N (%) | N: 계획한 재현 대상 수; G: 원래 배포 바이트와 일치한 대상 수 |
| 비교 가능 조건부 재현율 | R_cmp = 100 × G/(G+B) (%) | B: 빌드 성공 후 바이트 불일치 수. 실패/미시도는 별도 공개 |
| 처리 범위 | R_attempt = 100 × (G+B+F)/N (%) | F: 빌드 실행 또는 재료 회수 시도 후 실패. U: 미시도/미확인; N=G+B+F+U |
| 배포 증거 검증률 | R_gate = 100 × V/N_dep (%) | N_dep: 기간 중 검증 대상 배포 건; V: 요구된 모든 술어가 true이고 실행 digest가 실제 관측된 건 |
| 의사결정 복구율 | R_recover = 100 × K_ok/K (%) | K: 사전 선택된 출시/검토 결정 수; K_ok: 모든 필요 원본 회수·해시 일치 및 당시 정책으로 판정 재계산 성공 건 |
| 변경 탐지율 | R_detect = 100 × D_reject/D_inject (%) | D_inject: 사전 정의한 미승인 변경 시험 수; D_reject: 기대한 대로 차단된 수 |
| 오차단율 | R_false = 100 × P_block/P_valid (%) | P_valid: 정당한 정상 대조 건수; P_block: 잘못 차단된 건수 |

각 수와 분모는 건수(개), 비율 단위는 %. 분모 0이면 not applicable/NA로 표시하며 100% 또는 0%를 임의로 넣지 않는다. release 후보가 여러 플랫폼이면 동일 artifact 집합을 하나의 단위로 정의하거나 플랫폼별로 분리하고 동일 분모 규칙 유지. 하나의 불일치도 설명되지 않으면 해당 출시 후보는 차단한다. 전체 재현율이 높다고 특정 후보를 예외 통과시키지 않는다. 공개 관측의 근거: Debian 상태별 집계 https://reproduce.debian.net/all/trixie.html ; 형상 복구 및 출시 관문 VDA https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; strict 비교 정의 https://reproducible-builds.org/docs/definition/ ; 배포 차단 정책 https://docs.cloud.google.com/binary-authorization/docs/key-concepts

[제안] 비용은 CPU-minutes(실행 시간 × 실제 할당 CPU 수), runner wall-clock seconds, network bytes, 보존 bytes, 사람이 원인을 조사한 minutes로 각각 기록한다. 시간/비용을 허용하기 어려운 독립 재빌드는 야간에 사전 수행하거나 중요 release를 우선하되 재빌드 미실시를 true로 바꾸지 않는다. 공개 제조 시뮬레이터의 산업 공통 허용 지연, 예산, 필요한 표본 수는 not found. 근거: 독립 재빌드 비용과 적용 한계 https://slsa.dev/spec/v1.2/faq ; 운영 일일 검증 예 https://go.dev/rebuild

## 6. 직접 실행한 실무형 Node.js fixture: 고정 revision + 두 격리 환경 + 교란 및 서명

### 6.1 설계·범위

[실측] 별도 임시 Git 저장소를 만들고 두 개의 작은 JS 소스 파일을 고정했다. Node.js v22.16.0의 바이너리와 ldd에서 확인된 라이브러리를 복사한 별도 root filesystem들을 만들고, Linux unshare -Urn 및 chroot로 각 빌드를 실행했다. Node.js bundle 생성 및 실행은 실제로 수행했다. 빌드 A/B 및 각 교란 케이스는 새 디렉터리와 별도 복사된 런타임을 사용한다. 이는 파일시스템/네트워크 네임스페이스 차원의 격리이지 두 독립 조직의 신뢰 경계나 별개 OS 커널의 보증은 아니다. 실제 npm 외부 패키지는 다운로드하지 않고 version과 rate를 가진 합성 외부 dependency JSON을 사용한다. 빌드 호스트의 신뢰와 측정된 입력 manifest의 완전성은 이 fixture에만 한정한다. 첫 실행은 PATH에서 chroot를 찾지 못해 실패(환경 준비 오류)하여 /usr/sbin/chroot로 고정한 뒤 실행한 아래 8회를 기록했다. 첫 오류는 계획된 바이트 비교 케이스가 실행되기 전 발생한 준비 실패이며 숨기지 않는다.

소스(실제 fixture revision): 2f293df8ce76762b58b32d70fb35c839e6b92dc7
소스 git archive SHA-256: b2d797130f8553875c544603cd88e0a027724dc0897d1f5e347cc02aca26ffbd
Node.js 바이너리 SHA-256: 8142d37c6f2f372ef040419e7a111a6baf17df89f8078d02447d6c639ae20c1d

구체적인 공개 재현 근거: 이번 보고서 자체의 소스/재현 스크립트와 관측 기록, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-practice.md ; 방법의 외부 근거: https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq ; https://docs.docker.com/build/metadata/attestations/slsa-definitions/

### 6.2 실험 결과

A와 B는 같은 소스·의존성·빌드 mode에서 경로와 checkout mtime을 달리했다. T1/T2는 mtime 누출, P1/P2는 경로 누출의 음성 대조. D는 의존성 version/rate 변경, U는 version만 변경해서 출력 바이트가 같게 구성한 음성 대조. SOURCE_DATE_EPOCH는 모든 케이스 1767225600 s로 고정한다. mtime1 = 1767225600 s, mtime2 = 1790000000 s(Unix epoch 초); p1=/work/a, p2=/longer/other/b. 운영 wall-clock을 변경한 것이 아니라 소스 파일 mtime을 변경했다.

| 케이스 | mode | 경로 | mtime | dependency version/rate | artifact byte | 실행 stdout (합성 cost) |
|---|---|---|---:|---|---:|---:|
| A | clean | p1 | mtime1 | 1.0.0 / 2 | 75 | 6 |
| B | clean | p2 | mtime2 | 1.0.0 / 2 | 75 | 6 |
| T1 | mtime | p1 | mtime1 | 1.0.0 / 2 | 98 | 6 |
| T2 | mtime | p1 | mtime2 | 1.0.0 / 2 | 98 | 6 |
| P1 | path | p1 | mtime1 | 1.0.0 / 2 | 93 | 6 |
| P2 | path | p2 | mtime1 | 1.0.0 / 2 | 101 | 6 |
| D | clean | p1 | mtime1 | 2.0.0 / 3 | 75 | 9 |
| U | clean | p1 | mtime1 | 1.0.1 / 2 | 75 | 6 |

실행 값은 cost(3, rate)=3×rate, 실제 TAKT 비용과 무관한 무차원 합성 숫자이다. 실제 측정 SHA-256:

| 케이스 | 실제 입력 manifest digest | 실제 artifact digest |
|---|---|---|
| A | 53984be659407aa08ca085002df7872c2d0f8d2423ab5b5f5fb0f854b9e584a7 | a6476722521caa9f1dee20cc68b9cd887df417cffc06b69a36a9fdead102c71e |
| B | 53984be659407aa08ca085002df7872c2d0f8d2423ab5b5f5fb0f854b9e584a7 | a6476722521caa9f1dee20cc68b9cd887df417cffc06b69a36a9fdead102c71e |
| T1 | b4d598d750cdb4d536cf9a84a598361bd97fef88464d9ba47241159f1b76985d | d0d8fac005528781a702a24667e99448ee2e5364a04d0d114488b17b4fe8f455 |
| T2 | b4d598d750cdb4d536cf9a84a598361bd97fef88464d9ba47241159f1b76985d | 67560729b7e6d58c7e4e77d70e27f831cf4b3e5ce4ab691e79da236fa9575527 |
| P1 | 1553c3f088254866ffb1d567b69b1ec2d7744b8c26d3333a8fc543592d4950e3 | 184489573f07afe9def4d8a179347cedde5fe3835e7e1371aa4329004a0043e2 |
| P2 | 1553c3f088254866ffb1d567b69b1ec2d7744b8c26d3333a8fc543592d4950e3 | 1c421b737dc14d2a977ed5754806d6b2d3bbfa7548831112ed92625ca8d34914 |
| D | 31480d161fab02df593922349d07fafead10a55ea69c3d731f983148c16d5dfd | 401d51f2465c4fe543290911a367f97f8fcf4872a5e2f52a70a76406e7f16d11 |
| U | e20904fef4cbf0f0754c683c6660d575bc600e0bc8b60739fa4ff4eaf848d38a | a6476722521caa9f1dee20cc68b9cd887df417cffc06b69a36a9fdead102c71e |

dependency 자체의 digest:
- 1.0.0, rate=2: f0b5df986b8a4f5da42269a897f65219f42c9727c2b95b25a8a72517a172af2c
- 2.0.0, rate=3: b280ff3aa3f1ce434c35421cd80dfc7b110fe06047d123da0fb3f24fef21defe
- 1.0.1, rate=2: 9ee9dd90529f0f86252ae81ae56b45a8cb7c930fee6cb92246fcc2bd3bc8c172

정상 재현 대상은 A/B 1쌍, 일치 1/1. 고의 환경 누출 쌍 T/P는 각각 다른 바이트, 검출 2/2. U에서 digest(A)=digest(U)지만 입력 지문은 다르다. 따라서 strict digest 비교 하나로는 미승인 입력 사용을 발견할 수 없다. T/P의 stdout이 6으로 같더라도 바이트는 다르므로, 기능 결과 일치만으로 재현 증명을 부여하지 않는다. 합성 대조를 포함한 3쌍 1/3을 제품 재현율로 보고하는 것은 부적절하다. 실측 출처: 본 보고서, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-practice.md

### 6.3 로컬 서명 검증 및 공격 음성 대조

[실측] 별도 OpenSSL Ed25519 임시 키로 in-toto/SLSA 형태의 예시 statement에 DSSE pre-authentication encoding(PAE)을 적용해 서명하고, 고정 공개키로 서명 검증했다. 이는 PAE를 실제 검증한 교육용 서명이며 정식 DSSE envelope 배포/신뢰된 플랫폼/인증서/투명성 로그를 구현한 것은 아니다. 해당 fixture의 signer와 builder id 문자열은 자체 설정이므로 SLSA Build L2/L3 달성 주장 금지. PAE/envelope 외부 근거: https://github.com/in-toto/attestation/blob/main/spec/v1/envelope.md ; https://slsa.dev/spec/v1.2/build-provenance

| 검증 대상 | 서명 | 입력 (실측=claim=승인) | artifact (실측=claim=승인) | builder 문자열 | AND 결과 |
|---|---|---|---|---|---|
| A | true | true | true | true | true |
| B | true | true | true | true | true |
| D | true | false | false | true | false |
| U | true | false | true | true | false |
| A artifact에 주석 추가 | true | true | false | true | false |
| D 지문을 기존 서명 claim에 편집 | false | false | false | true | false |

기대 통과 대조 2/2 통과, 음성 대조 4/4 거절. T/P는 별도 비교 관문에서 거절. 이 검사에서 D/U의 manifest는 빌드 폴더의 실제 파일을 외부에서 읽어 작성했다. 신뢰된 생산 제어 평면에서 완전한 의존성 기록을 생성하는 문제는 별도로 검증해야 한다. 가짜 provenance가 유효한 키로 서명되어도 제어 평면 자체가 침해되면 위 자체 실험만으로 탐지할 수 없다. 실측 출처: 본 보고서, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-practice.md ; 검증 경계 근거: https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/faq

### 6.4 재현 스크립트 (실제 성공 실행을 재생할 수 있는 코드)

Linux x86_64 환경의 Python, Git, Node.js, tar, ldd, OpenSSL, unshare, chroot가 필요하다. 사용자/네트워크 namespace와 chroot 허용 필요. 운영 host가 아닌 시험 환경에서 실행. 모든 작업은 임시 디렉터리에만 수행된다. Node와 라이브러리 버전이 다른 경우 입력 digest가 달라질 수 있다. canon은 이 단순 JSON fixture의 직렬화 규약이며 일반적인 RFC 8785 구현이 아니다. 다음은 성공 실행 드라이버(불필요한 import 일부 생략)이다.

~~~python
import os, pathlib as P, tempfile, subprocess as S, shutil, json, hashlib, re
root=P.Path(tempfile.mkdtemp(prefix='x062-node-')); repo=root/'repo'; repo.mkdir()
def run(a,**kw): return S.check_output(a,**kw)
def H(b): return hashlib.sha256(b).hexdigest()
def digest(p): return H(p.read_bytes())
def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
(repo/'sim.mjs').write_text('export const cost = (ticks, rate) => ticks * rate;\n')
(repo/'build.mjs').write_text('''import fs from 'node:fs';
const d=JSON.parse(fs.readFileSync('/inputs/rate.json','utf8'));
let text=fs.readFileSync('sim.mjs','utf8')+`console.log(cost(3,${d.rate}));\\n`;
if(process.env.MODE==='mtime') text+=`// mtime=${fs.statSync('sim.mjs').mtimeMs}\\n`;
if(process.env.MODE==='path') text+=`// source=${process.cwd()}\\n`;
fs.writeFileSync('/out/simulator.mjs',text);
''')
env=dict(os.environ,GIT_AUTHOR_NAME='X062 practice',GIT_AUTHOR_EMAIL='fixture@example.invalid',
    GIT_COMMITTER_NAME='X062 practice',GIT_COMMITTER_EMAIL='fixture@example.invalid',
    GIT_AUTHOR_DATE='2026-01-01T00:00:00Z',GIT_COMMITTER_DATE='2026-01-01T00:00:00Z')
run(['git','init','-q','--object-format=sha1',str(repo)])
run(['git','-C',str(repo),'add','.'])
run(['git','-C',str(repo),'commit','-qm','fixture'],env=env)
rev=run(['git','-C',str(repo),'rev-parse','HEAD']).decode().strip()
archive=run(['git','-C',str(repo),'archive',rev]); source=H(archive)
node=P.Path(shutil.which('node')).resolve()
libs=sorted(set(re.findall(r'(/[^\s]+\.so(?:\.[0-9]+)*)',run(['ldd',str(node)]).decode())))
runtime={'/bin/node':digest(node), **{p:digest(P.Path(p)) for p in libs}}
base=root/'base'; (base/'bin').mkdir(parents=True); shutil.copy2(node,base/'bin/node')
for p in libs:
    dest=base/p.lstrip('/'); dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,dest)
rows={}; manifests={}; artifacts={}
def build(name,path,t,dep,mode):
    fs=root/name; shutil.copytree(base,fs,copy_function=shutil.copy2)
    src=fs/path.lstrip('/'); src.mkdir(parents=True)
    run(['tar','-xf','-','-C',str(src)],input=archive)
    for p in src.iterdir(): os.utime(p,(t,t))
    (fs/'inputs').mkdir(); (fs/'out').mkdir()
    (fs/'inputs/rate.json').write_bytes(canon(dep))
    args=['unshare','-Urn','/usr/sbin/chroot',str(fs),'/bin/node','--input-type=module','-e',
          f"process.chdir({json.dumps(path)}); await import({json.dumps(path+'/build.mjs')});"]
    run(args,env={'MODE':mode,'TZ':'UTC','LC_ALL':'C','SOURCE_DATE_EPOCH':'1767225600'})
    a=fs/'out/simulator.mjs'
    m={'revision':rev,'sourceArchive':source,
       'actualSource':{p.name:digest(p) for p in sorted(src.iterdir())},
       'runtime':runtime,'dependency':digest(fs/'inputs/rate.json'),
       'mode':mode,'target':'node22-linux-x64','epoch':1767225600}
    output=run(['unshare','-Urn','/usr/sbin/chroot',str(fs),'/bin/node','/out/simulator.mjs'],env={}).decode().strip()
    rows[name]={'input':H(canon(m)),'artifact':digest(a),'dependency':m['dependency'],
        'size':a.stat().st_size,'output':output,'path':path,'mtime':t,'mode':mode}
    manifests[name]=m; artifacts[name]=a
v1={'version':'1.0.0','rate':2}; v2={'version':'2.0.0','rate':3}; v3={'version':'1.0.1','rate':2}
p1='/work/a'; p2='/longer/other/b'; t1=1767225600; t2=1790000000
for row in [('A',p1,t1,v1,'clean'),('B',p2,t2,v1,'clean'),
    ('T1',p1,t1,v1,'mtime'),('T2',p1,t2,v1,'mtime'),
    ('P1',p1,t1,v1,'path'),('P2',p2,t1,v1,'path'),
    ('D',p1,t1,v2,'clean'),('U',p1,t1,v3,'clean')]:
    build(*row)
claim={'_type':'https://in-toto.io/Statement/v1',
       'subject':[{'name':'simulator.mjs','digest':{'sha256':rows['A']['artifact']}}],
       'predicateType':'https://slsa.dev/provenance/v1',
       'predicate':{'buildDefinition':{'buildType':'urn:x062:node-fixture',
         'externalParameters':{'mode':'clean'},
         'resolvedDependencies':[{'uri':'urn:x062:input-manifest',
         'digest':{'sha256':rows['A']['input']}}]},
         'runDetails':{'builder':{'id':'urn:x062:local-fixture'}}}}
key=root/'key.pem'; pub=root/'pub.pem'; msg=root/'pae'; sig=root/'sig'
run(['openssl','genpkey','-algorithm','ED25519','-out',str(key)])
run(['openssl','pkey','-in',str(key),'-pubout','-out',str(pub)])
def pae(obj):
    payload=canon(obj); typ=b'application/vnd.in-toto+json'
    return b'DSSEv1 '+str(len(typ)).encode()+b' '+typ+b' '+str(len(payload)).encode()+b' '+payload
msg.write_bytes(pae(claim))
run(['openssl','pkeyutl','-sign','-rawin','-inkey',str(key),'-in',str(msg),'-out',str(sig)])
def verify(n,obj,a=None):
    msg.write_bytes(pae(obj))
    ok=S.run(['openssl','pkeyutl','-verify','-rawin','-pubin','-inkey',str(pub),
              '-in',str(msg),'-sigfile',str(sig)],stdout=S.DEVNULL,stderr=S.DEVNULL).returncode==0
    mat=obj['predicate']['buildDefinition']['resolvedDependencies'][0]['digest']['sha256']
    sub=obj['subject'][0]['digest']['sha256']
    actual=rows[n]['input']; h=digest(a or artifacts[n])
    result=[ok,mat==actual==rows['A']['input'],sub==h==rows['A']['artifact'],
            obj['predicate']['runDetails']['builder']['id']=='urn:x062:local-fixture']
    return result+[all(result)]
tam=root/'tampered'; tam.write_bytes(artifacts['A'].read_bytes()+b'// tampered\n')
forged=json.loads(json.dumps(claim))
forged['predicate']['buildDefinition']['resolvedDependencies'][0]['digest']['sha256']=rows['D']['input']
forged['subject'][0]['digest']['sha256']=rows['D']['artifact']
checks={n:verify(n,claim) for n in ['A','B','D','U']}
checks.update(tampered=verify('A',claim,tam),edited=verify('D',forged))
print(json.dumps({'revision':rev,'sourceArchive':source,'runtime':runtime,'rows':rows,'checks':checks},indent=2))
~~~

실제 실행에 사용된 공유 라이브러리 지문:

| 경로 | SHA-256 |
|---|---|
| /lib/x86_64-linux-gnu/libc.so.6 | fa430b8f298f817a266046af84a77533185ad6fc4406c7d3787b5a0a0c207826 |
| /lib/x86_64-linux-gnu/libdl.so.2 | 295fa521a03cd2faa99974f378c9e23dd622021ec7d32bcad4f8ea61aec8a872 |
| /lib/x86_64-linux-gnu/libgcc_s.so.1 | 30c61ab012a4241bed033725a09b61f5fdd3bb7df95ee852d0b096520524c7af |
| /lib/x86_64-linux-gnu/libm.so.6 | 6d567d53e895273ca14a1f9dc164fc6c8d39aed2f60aa46a733c2784228915f3 |
| /lib/x86_64-linux-gnu/libpthread.so.0 | 85e21f7dba0394411d00959176fd18b470e575b0b05f1f4f41e5636802ce0500 |
| /lib/x86_64-linux-gnu/libstdc++.so.6 | 972bb2a18b71140dab0240f8a1f68ab3fb1d56bcd4c4f824a91b70888faf5a00 |
| /lib64/ld-linux-x86-64.so.2 | 438c546d8e8cc48496bf3a95f753051afd9db66a629a74e31a9ded71586b56e0 |

코드 및 실측 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-practice.md . 이 기록은 외부 독립 빌더가 발행한 attestation이 아니다. 원래 ephemeral 개인키는 공개하지 않는다. 실제 서명 키를 재사용하지 않는 새 실행에서 결과 지문을 재검증한다.

## 7. 실무 적용 설계: 선택 재검증과 배포 관문을 한 판에 연결

### 7.1 관리할 형상 항목의 예시

[제안] 시뮬레이터 배포가 단순 npm 정적 사이트, 서버, OCI 이미지, 공통 물리 엔진 FMU 중 어느 방식인지 미지정이므로 다음 후보를 형상 항목으로 분류한다. 실제 출시 경계에 없는 항목은 제외할 근거를 기록한다. VDA SPL.2는 기능에 영향을 주는 파라미터 파일을 릴리스 범위에 고려할 수 있다고 설명하고, SLSA는 빌드 입력의 기록을 다룬다. 출처: https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://slsa.dev/spec/v1.2/build-provenance

| 항목 | 변경 후 기본 재검증 [제안] |
|---|---|
| 물류 dispatch 코드, 비용 장부, seed/RNG 처리 | 새 빌드와 provenance; 영향받은 판·시드·비용/정시율 시험의 판정 계약 |
| 물류 판 데이터, 비용계수, 외부 설정 | 빌드 포함이면 입력 기준선 및 재빌드, 동적 로딩이면 runtime manifest 교체; 영향을 받는 시뮬레이션 회귀 |
| AMS 상태 식별/원인 진단/레버 추천 및 분석 설정 | 분석 pipeline 및 해당 장비·원인·해결 시험, 결과 artifact에 대한 테스트 attestation |
| 공통 물리 엔진, 외부 FMU/Modelica 모델, CAD adapter, 물성 데이터 | ABI/모델·geometry·solver 버전 및 실제 물리 기준선 변화 검사, 선택된 재현/정확도 시험 |
| 프런트엔드, 패키징, 빌드 toolchain | 반드시 배포 artifact 및 provenance 갱신; 기능 회귀 범위는 영향 근거에 따라 결정 |
| 승인 정책·서명자 trust root·검증 도구 | 이전 출시라도 새로운 정책으로 재검증; 과거 판정 원문 유지, 현재 적용 여부 분리 |
| 입력 추적이 없는 변경 | 영향 없음으로 가정하지 않고 범위 확대, unknown 표시 |

위 표는 프로젝트 적용 제안이며 실제 소스 구조나 현재 구현의 확인 결과가 아니다. 근거: VDA 형상 통제, https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; SLSA 검증 기대값, https://slsa.dev/spec/v1.2/verifying-artifacts ; 실제 배포 관문 https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en

### 7.2 운영 규칙: build once, verify before promote, observe after deploy

[제안] 출시 후보를 만든 후 staging에서 시험하고, 승인된 동일 digest를 production으로 승격한다. 환경별 재빌드가 불가피하면 각 artifact는 별도 후보로 취급하고 독자 provenance와 검증 증거를 부여한다. OCI 태그를 운영 식별자로 사용하는 것은 허용해도 권한 부여의 기준은 digest로 한다. 배포 후 실제 runtime digest 및 별도 로딩 모델을 관측한다. 동일 승인 digest의 rollout/rollback도 환경·시각과 함께 기록한다. 벤더 구현 근거: https://docs.cloud.google.com/binary-authorization/docs/overview ; https://docs.cloud.google.com/binary-authorization/docs/deploying-containers ; https://docs.cloud.google.com/deploy/docs/securing/binary-authorization?hl=en

배포 관문을 통과시키는 제안된 상태:

| 상태 | 판정 |
|---|---|
| candidate | 후보 artifact와 형상 기준선 생성, 미검증 |
| blocked | 미승인 입력, 서명/신원/subject 실패, 미설명 mismatch, 정책 실패 |
| verified_predeploy | 모든 사전 검사 성공; 실제 배포는 아직 관측하지 않음 |
| verified_running | 실제 설치/실행 digest와 runtime manifest까지 확인 |
| stale | 원본은 보존되나 요구·입력·정책 변화로 현재 검증 재수행 필요 |
| unknown | 필요한 원본 미회수, 미실행 또는 결과 미관측 |

이 상태명은 자체 설계이다. VDA의 상태 기록과 출시 관문, Google Cloud의 차단 및 감사 로그, SLSA 검증 절차를 대응시킨 것이다. https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://docs.cloud.google.com/binary-authorization/docs/key-concepts ; https://slsa.dev/spec/v1.2/verifying-artifacts

### 7.3 실제 제품을 대상으로 할 다음 사전등록 실험

이번 fixture를 통과시켰다는 이유로 제품 시험을 생략하지 않는다. 원래 배포 후보를 봉인한 후 동일 입력의 격리 빌더 두 개를 선택하고 원본과 비교한다. 아래는 제품에서 실행할 필수 대조이며 본 연구에서는 미실행.

| ID | 교란 | 기대값 및 합격 조건 |
|---|---|---|
| P0 | 고정 commit/recipe/의존성, 격리 A/B | 동일 지정 산출물 byte digest, 승인 M 일치 |
| P1 | checkout mtime, 실행 시각/TZ 변경 | 계약상 비본질적 시간 변경에도 byte 일치; 아니면 mismatch 원인 보존 및 차단 |
| P2 | 절대 경로·사용자 이름·순서 변경 | 동일 byte, 아니면 원인 분석 후 새 후보 |
| P3 | dependency 버전 및 실제 byte 변경 | provenance/입력 관문이 거절. 출력 digest가 같아도 동일 기준선으로 승격 금지 |
| P4 | lockfile/recipe 같게 두고 외부 파일 변경 | 실제 재료 관측·폐쇄성 검증이 미승인 입력 탐지; 불능이면 신뢰 주장 거절 |
| P5 | 원래 artifact 1 byte 변경 | 서명/provenance가 정상이더라도 subject 검사 거절 |
| P6 | 다른 CI workflow 또는 builder.id | 인증서 신원/issuer 및 허용 플랫폼 검사 거절 |
| P7 | JSON claim 수정 또는 과거 attestation 재사용 | 서명·승인 commit/입력 검사 거절 |
| P8 | 승인 후보 대신 동일 tag의 다른 image | 실제 digest로 검증하여 배포 거절 |
| P9 | 런타임 model/계수만 변경 | runtime manifest와 영향 시험의 신선도 검사; 출시 artifact와 독립 판정 |
| P10 | 기존 증거 하나 삭제, 보존소에서 복구 | 원본 회수·digest·당시 정책 판정까지 성공해야 복구 완료 |

사전등록 분모는 정상/교란 케이스 수, 플랫폼/산출물 목록, 배포 후보 원본을 고정한 후 계산한다. P4가 실제로 변경을 탐지하지 못했다면 단순히 동일 산출물이 나왔어도 provenance 주장을 기각한다. 설명 안 된 mismatch는 운영 승격 금지; 원인 수정 시 새 기준선·후보로 처음부터 검증. 허용한 서명 후처리도 명시된 원본/서명 후 경계를 각각 대조한다. 근거: https://slsa.dev/spec/v1.2/verifying-artifacts ; https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq ; https://docs.docker.com/build/metadata/attestations/slsa-definitions/ ; https://github.com/bitcoin-core/guix.sigs/blob/main/README.md ; https://docs.cloud.google.com/binary-authorization/docs/deploying-containers ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf

### 7.4 공개 도구의 역할과 대체 여부

| 도구/공개 자료 | 가져올 실무 | 제약/확인 사항 |
|---|---|---|
| Debian .buildinfo + reproduce.debian.net | 실제 원래 배포물 기준 재빌드, 소실 재료·실패·불일치 별도 기록 | Debian 생태계 전용 |
| Go gorebuild | 원본 배포물 다운로드와 재빌드 비교를 주기적으로 수행 | Go toolchain 전용 |
| Bitcoin Core guix-verify/guix.sigs | 별도 빌더 결과 및 서명 전후 체크섬 저장 | Guix/대상 플랫폼 및 키 신뢰 검증 필요 |
| F-Droid 검증 빌드 | embedded signature가 있는 제품의 재현 가능 payload 검사 | APK-specific |
| Docker Buildx | provenance 생성, 필드의 completeness 및 값 해석 | 실제 런타임/모든 dependency를 자동 증명하지 않음 |
| Sigstore Cosign + policy-controller | signer identity와 claim 검증 및 admission | non-container는 별도 gate 필요; 정책/namespace 범위 확인 |
| Google Cloud Binary Authorization | 배포 digest에 대한 단계별 attestation 및 차단 | Google Cloud 지원 환경 의존 |
| reprotest/diffoscope (기존 조사본) | 환경 교란 및 바이트 불일치 원인 분석 | 독립 서명과 배포 승인 대체 아님 |

출처: https://manpages.debian.org/testing/dpkg-dev/deb-buildinfo.5.en.html ; https://reproduce.debian.net/trixie.html ; https://go.dev/rebuild ; https://github.com/bitcoin/bitcoin/blob/master/contrib/guix/README.md ; https://github.com/bitcoin-core/guix.sigs/blob/main/README.md ; https://f-droid.org/docs/Reproducible_Builds/ ; https://docs.docker.com/build/metadata/attestations/slsa-provenance ; https://docs.sigstore.dev/policy-controller/overview/ ; https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en ; https://salsa.debian.org/reproducible-builds/reprotest ; https://diffoscope.org/

## 8. 현장과 일반/학술 조사 사이의 간극 및 남은 한계

| 분류 | 결론 | 근거 |
|---|---|---|
| 확립 | 형상관리와 release approval은 기록의 완전성·일관성·실제 전달을 따로 다룰 이유가 있음 | VDA SPL.2/SUP.8, https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf |
| 확립 | 원본 바이트 재현성과 신뢰된 provenance는 별도 속성; 두 독립 플랫폼은 신뢰 강화 방법 중 하나 | https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq |
| 관행 | 빌드 증명서를 서명하고 배포 승인기에서 이미지 digest 기준으로 검사 | https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en ; https://docs.sigstore.dev/policy-controller/overview/ |
| 관행 | 실제 배포물을 대조하는 재빌드 큐와 교란 큐 구별 | https://reproduce.debian.net/trixie.html |
| 관행 | 코드 서명과 빌드 payload를 구별한 다중 체크섬·검증 | https://github.com/bitcoin-core/guix.sigs/blob/main/README.md ; https://f-droid.org/docs/Reproducible_Builds/ |
| 논쟁/한계 | 빌더 신뢰, 의존성 폐쇄성, normalized 비교 허용, 독립 관리 주체와 비용은 환경별 차이. SLSA label 또는 Docker reproducible 표지만으로 증명 아님 | https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/build-requirements ; https://docs.docker.com/build/metadata/attestations/slsa-definitions/ |
| 실측/제약 | 본 Node fixture에서 정상 1쌍 일치, 의도 누출 2쌍 검출, 서명/입력/산출물 음성 대조 4/4 거절. 같은 관리 호스트·소형 외부 JSON이며 실제 제품 아님 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-practice.md |
| not found | 실제 TAKT 배포 리비전·바이트·CI attestation·빌더 SLSA 평가·전체 빌드 재료, 기존 ADR의 실제 복구율, 독립 관리 도메인 재빌드 결과 | 실제 제품 증거 미지정 |
| not found | 자동차/반도체 산업 전반의 공인 재현율 임계값, 독립 재빌드 비용 및 보급률, 상용 벤더의 내부 실제 false accept/false reject 분포 | 공개 조사에서 동일 정의 및 분모의 직접 자료 미확보 |
| not found | ISO/IEC 유료 전문, NIST SSDF PDF 전문(timeout), Debian #1068809 상세 이슈(cache miss), Debian 최신 상태 상세 페이지 직접 open(cache miss) | 공개 요약/검색 스냅숏·별도 직접 열람한 캐시만 사용; 각 절에 제한을 명시 |

학술 일반 조사에 이미 있는 Linux 패키지 연구와 Nix/패키징 논문의 재현율은 본문에 반복하지 않았다. 논문은 원인과 재현 가능성의 통계적 해석에 유용하고, 실무 표준/벤더 문서는 실제 출시 권한·보존·변경 통제·검사 설정을 구현하는 데 유용하다. 전체 생태계의 평균 재현율이 높아도 미승인 artifact 한 개의 배포를 승인하는 근거가 되지 않는다. 본 보고서에서는 실제 제품을 대신할 공개 자료 및 Node fixture를 선택했으며, 독립 생산 플랫폼 검증, 실제 배포 게이트 적용 및 전체 제조 제품 검증은 수행하지 않았다. 기존 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md ; 본 운영 근거: https://docs.cloud.google.com/binary-authorization/docs/key-concepts ; https://reproduce.debian.net/trixie.html

## 9. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고와 근거 URL 대응표

| 권고 | 기존 개발 기록에 추가/변경할 것 | 직접 근거 URL |
|---|---|---|
| P-R01 형상 기준선 | 요구·검토·소스·빌드 재료·모델/계수·시험을 불변 출시 기준선에 포함하고 완전성 감사 | https://www.iso.org/standard/10007 ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf |
| P-R02 출시 관문 | 승인 이전에는 release/배포를 차단; 원래 산출물 digest와 서명·builder·입력·리뷰·QA의 AND 검사 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://docs.cloud.google.com/binary-authorization/docs/attestations?hl=en |
| P-R03 벤더 필드 검증 | min/max, schema version, completeness, 실제 인수·dependency 검사; reproducible=true만으로 승인 금지 | https://docs.docker.com/build/metadata/attestations/slsa-provenance ; https://docs.docker.com/build/metadata/attestations/slsa-definitions/ |
| P-R04 신뢰 경계 | signer/issuer/workflow/builder allowlist, 빌드 사용자와 서명 권한 분리, 평가 근거 보존 | https://docs.sigstore.dev/quickstart/verification-cheat-sheet/ ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/assessing-build-platforms |
| P-R05 실제 재빌드 | 원래 후보와 독립 빌더의 strict byte 비교, 원인 교란 큐와 구별, 실패/미실행도 분모에 포함 | https://reproduce.debian.net/trixie.html ; https://go.dev/rebuild ; https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/faq |
| P-R06 서명 전후 | payload 및 실제 게시/설치 파일의 체크섬 분리. 미설명 원본 mismatch 거절 | https://github.com/bitcoin-core/guix.sigs/blob/main/README.md ; https://f-droid.org/docs/Reproducible_Builds/ |
| P-R07 실제 dependency | npm/PyPI 다운로드 파일 digest, 공급자 provenance 및 신원 별도 확인; lockfile만으로 통과 금지 | https://docs.npmjs.com/generating-provenance-statements/ ; https://docs.pypi.org/attestations/ ; https://manpages.debian.org/testing/dpkg-dev/deb-buildinfo.5.en.html |
| P-R08 복구·신선도 | 출시 근거를 회수해 당시 판정을 재계산, 변경 시 stale 및 현재 판정 재계산. 원인·누락을 별도 집계 | https://csrc.nist.gov/Projects/SSDF ; https://vda-qmc.de/wp-content/uploads/2023/12/Automotive-SPICE-PAM-v40.pdf ; https://reproduce.debian.net/all/stats/trixie/ |
| P-R09 실행 지문 | tag보다 digest를 권한 기준으로 사용, 배포 후 runtime artifact 및 동적 모델 확인 | https://docs.cloud.google.com/binary-authorization/docs/deploying-containers ; https://docs.cloud.google.com/binary-authorization/docs/key-concepts ; https://docs.sigstore.dev/policy-controller/overview/ |
| P-R10 음성 대조 | 시간·경로·버전·출력 동일 의존 변경·artifact 교체·서명 claim 위조·정책 우회 검출. 미검출 provenance 주장 거절 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://docs.docker.com/build/cache/invalidation/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-practice.md |
