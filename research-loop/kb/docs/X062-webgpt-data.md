---
id: X062-webgpt-data
question_id: X062
domain: development-management
source: webgpt-data
title: 독립 재빌드와 산출물 출처 검증
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #39 — 검토한 소스와 실제 실행한 산출물이 동일한 계보를 갖는지 독립적으로 검증해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X062 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X062 — 배포 시뮬레이터의 검토 소스·빌드 입력 동일성: 재사용 가능한 공개 검증 자료 조사

조사일: 2026-11-29 (한국 시간). 범위: 공개 데이터셋, 실제 배포본 재빌드 기록, 벤치마크 입력, 공개 검증기와 시험 벡터, 연구 재현 패키지, 재실행 가능한 소형 시험. Deep Research 미사용.

## 0. 요약: 기존 총론에서 이번 시각으로 추가하는 것

기존 총론을 GitHub 플러그인으로 열람했다. 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt.md ; 읽은 blob SHA: 053a4a16ed72c1fc632510dc95debe0ce3ad85f7. 총론은 SLSA, in-toto, 원본 지문 비교, 증거 그래프, Nix 및 여러 언어의 연구 결과, 자체 shell fixture까지 설명한다. 그 내용을 재서술하기보다 원자료의 획득 가능성, 재사용 조건, 실측 라벨의 의미, 실패 표본 및 검증기의 음성 대조를 추가한다.

**결론 [제안]: 공개 검증 자료를 한 종류의 벤치마크로 합치지 말고, (A) 실제 배포본 대비 재빌드 데이터, (B) 같은 입력에 대한 환경 교란 데이터, (C) 서명·신원·정책 검증 벡터, (D) 우리 제품 전용 고정 입력과 배포본 대응 시험의 네 축으로 나누어 회귀시험 자산으로 등록한다.** Debian의 두 서비스가 서로 다른 목적을 명시하고, ICSE 2025 연구 역시 레지스트리 배포본 비교를 의도적으로 제외한 것이 결정적인 근거다. 출처: https://reproduce.debian.net/trixie.html ; https://tests.reproducible-builds.org/debian/reproducible.html ; https://giacomobenedetti.github.io/files/icse25.pdf ; https://github.com/sigstore/sigstore-conformance .

실행 가능성 측면에서 우선순위는 다음과 같다.

| 우선순위 | 자료 | 무엇을 얻는가 | 왜 필요한가 | 원문 |
|---|---|---|---|---|
| P0 | Sigstore conformance + SLSA verifier fixture | 양성·음성 검증 벡터, 기대 판정 | 서명이 있다는 이유로 임의 입력·신원을 승인하는 오류 방지 | https://github.com/sigstore/sigstore-conformance ; https://github.com/slsa-framework/verifier |
| P0 | OSS Rebuild benchmark 및 attestation 조회 | ecosystem/package/version/artifact 단위 실행 목록, 실제 재빌드 기록 | TS/JS·Python 의존성의 실제 외부 배포본을 대상으로 한 시험 | https://docs.oss-rebuild.dev/development/ ; https://github.com/google/oss-rebuild |
| P1 | Debian published binary rebuild 및 역사 API | .buildinfo, snapshot 의존성, GOOD/BAD/FAIL/UNKNOWN, 로그 | 재빌드의 분모와 불일치 원인 추적 | https://reproduce.debian.net/ ; https://github.com/kpcyrd/rebuilderd |
| P1 | NPM 2020 연구 데이터와 Nix 2025 metadata | 레지스트리 원본·재빌드본·diff, 역사적 대규모 build metadata | 실패 분류와 증거 회수 시험 | https://zenodo.org/records/3698357 ; https://zenodo.org/records/14736078 |
| P2 | Debian notes, ICSE 2025 replication, Nix diffoscopes, Maven Central rebuild | 교란 원인 분류, 패키징 도구 비교, 실제 레시피 | 개선 전후의 재검증과 진단 데이터 확충 | https://salsa.debian.org/reproducible-builds/reproducible-notes ; https://osf.io/vmnsh/?view_only=c8e26e10cbf145839bfa6820de76792d ; https://zenodo.org/records/14728623 ; https://github.com/jvm-repo-rebuild/reproducible-central |

표의 P0~P2는 프로젝트 적용 제안이지 외부에서 측정된 순위가 아니다. 공개 열람은 재배포 허가와 다르다. 라이선스는 코드·문서·시험 데이터·제3자 패키지를 별도로 확인한다. Zenodo 메타데이터는 CC0로 재사용 가능하다는 공식 안내가 있으나, 개별 첨부 파일의 권리는 해당 기록의 Rights와 원 저작물에 따른다. 출처: https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record .

### 0.1 판정 표기 및 가정

- [확립] 규격의 요구 또는 논문·원자료가 직접 보여 주는 사실. 연구 수치는 그 표본에만 해당한다.
- [관행] 공개 운영 프로젝트에서 쓰는 재빌드·감사 방법. 전체 산업의 보편적 관행이라는 뜻은 아니다.
- [논쟁/한계] 정의 차이, 선택 편향, 신뢰 경계, 정규화, 자료의 현재성을 고려해야 한다.
- [제안] 이 연구의 시험 계약 및 자료 수집 우선순위. 공식 SLSA 요구와 구별한다.
- [실측] 이번 채팅에서 실제 실행한 실험으로서, 다른 기관의 독립 반복은 아니다.
- not found: 자료를 찾지 못했거나 열람·검증할 수 없었던 것. 0, 정상, 실패로 임의 대체하지 않는다.

실제 제품의 승인 소스 SHA, 배포 artifact, 공식 build recipe, 운영 환경, 신뢰 루트는 제공되지 않았다. 보고서를 저장하는 저장소가 실제 TAKT 제품 저장소라는 가정은 하지 않는다. 제6절은 npm을 사용하는 합성된 작은 패키지에서 직접 실행한 재현시험이고, 공개 프로젝트의 대규모 데이터 아카이브 전체를 다운로드하거나 모든 공개 시험을 실행하지는 않았다. 외부 수치와 자체 관측의 출처를 구별한다.

## 1. 어떤 원자료가 어떤 명제를 검증하는가

[확립] Reproducible Builds 정의는 같은 소스·환경·명령으로 지정된 산출물의 원본 바이트 동일성을 확인하는 것이다. 반면 SLSA v1.2 FAQ는 재현 가능성과 독립 빌더에 의한 확인을 구분하고, 독립성이 실제로 성립할 때 후자를 공급망 보호의 한 구현으로 인정한다. SLSA가 독립 재빌드를 일률적으로 요구하지는 않는다. 시드 세 URL을 열어 확인하였다: https://reproducible-builds.org/docs/definition/ ; https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq .

| 라벨 | 비교하는 두 대상 | 관측 가능 명제 | 관측 불가능 명제 | 근거 |
|---|---|---|---|---|
| A: published-vs-rebuilt | 유통 중인 정확한 버전의 원본 vs 해당 원본을 대상으로 재빌드한 결과 | 원본과 재빌드 결과의 일치 | upstream 소스 자체 안전성, 시험 통과 | https://reproduce.debian.net/trixie.html |
| B: build-vs-build | 같은 선언 입력의 첫 빌드 vs 교란한 환경의 두 번째 빌드 | 선택된 환경 교란에 대한 재현성 | 레지스트리 원본과 일치하는지 | https://giacomobenedetti.github.io/files/icse25.pdf |
| C: claim-vs-policy | 서명된 주장·원본 artifact·신원 vs 허용 정책·기대 입력 | 검증기가 위반/변조를 거절하는지 | 빌더 내부에서 숨긴 입력이 없었는지 | https://slsa.dev/spec/v1.2/verifying-artifacts ; https://github.com/sigstore/sigstore-conformance |
| D: reviewed-vs-deployed | 승인 소스·실제 빌드 재료와 배포 후 관측한 바이트 | 우리 제품의 승인–빌드–배포 증거 사슬 | 물리 모델과 업무 요구의 정확성 자체 | https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq |

[제안] 데이터 계약에서 label_scope를 필수로 지정하고 A/B/C/D 간 점수 합산을 금지한다. 공개 package archive에서 시작한 재패키징 성공은 Git 저장소에서 생성된 transpilation 결과나 실제 서비스의 container digest를 인증하지 않는다. 실제 서비스는 D를 통과해야 하며, A/B/C는 검증 방법을 점검하는 자료다.

## 2. 공개 데이터셋과 실제 운영 재빌드 레지스트리

### 2.1 D01 — Debian 실제 배포본 재빌드 및 빌드 입력 복구

[관행] Debian의 reproduce.debian.net 서비스는 archive에서 제공된 이진 패키지를 대상 원본으로 삼고 원래 buildd의 .buildinfo를 이용해 다시 빌드한다. rebuilderd → debrebuild → debootsnap → mmdebstrap → sbuild의 흐름을 명시하며, 정확한 빌드 의존성의 버전을 snapshot으로 되찾는 것이 목적이다. 이에 비해 tests.reproducible-builds.org는 환경 변화에 따른 비결정성을 찾는 역할을 한다. 전자를 D01-A, 후자를 D01-B로 별도 등록해야 한다. 출처: https://reproduce.debian.net/trixie.html ; https://tests.reproducible-builds.org/debian/reproducible.html .

| 자원/획득 | 규모/라이선스 | 실제 검증 용도 | 한계/결함 |
|---|---|---|---|
| https://reproduce.debian.net/ 및 https://reproduce.debian.net/trixie.html | suite/architecture별 실시간 결과; 조회 시점의 완전한 전체 스냅숏 수 및 데이터 라이선스: not found | 배포본 재빌드 성공/불일치/실패/미확인 | 원본 buildinfo 부재, 의존성 재료 회수 불가, queue, 공통 인프라에 대한 신뢰 가정 |
| https://buildinfos.debian.net/ | 원본 .buildinfo 파일; 고정 건수 및 전체 DB 라이선스: not found | 빌드 환경과 원래 산출물 기록을 보존·복구 | 모든 외부 환경의 무결성 또는 원래 Git 검토 리비전을 보증하지 않음 |
| https://snapshot.debian.org/ ; https://metasnap.debian.net/ | 역사적 패키지 버전; 이번 대상별 다운로드 총량: not found; 각 패키지 라이선스 개별 | 실제 선언된 의존성 버전으로 재빌드 | 자료·버전 누락 및 아키텍처 제약 |
| https://tests.reproducible-builds.org/debian/reproducible.html | 시간·suite·architecture별 교란시험 및 기록; 데이터 일괄 라이선스/전체 수: not found | 시간 경과에 따른 재현성 회귀 | 배포본을 기준으로 삼는 서비스와 다름 |
| https://github.com/kpcyrd/rebuilderd | GPL-3.0-or-later; daemon 및 1개 이상의 worker, 코드 크기 not found | 스케줄링, 상태/차이 수집 및 자체 독립 rebuilder | 배포판별 backend 필요, 일부 Docker 환경의 권한·호환성 제약 |

위 정보의 직접 근거: https://reproduce.debian.net/ ; https://reproduce.debian.net/trixie.html ; https://github.com/kpcyrd/rebuilderd ; https://wiki.debian.org/ReproducibleBuilds/About .

획득 절차: 운영 홈페이지가 안내하는 architecture API 형식은 https://r.d.n/$arch/api/v1/packages/binary?seen_only=true&release=$release 이고, DB 백업은 https://r.d.n/$arch/stats/db-backup/ 이다. 예를 들어 $arch를 amd64, $release를 trixie로 바꾼 스냅숏을 취득하고 수집 시각·요청 URL·HTTP 상태·응답 원본 SHA-256을 보존할 수 있다(예시 API 실제 응답 본문/현재 스키마의 일괄 다운로드는 미실행). 상태는 GOOD/BAD/FAIL/UNKNOWN을 구별하며 unknown이 오래된 정보나 대기 상태일 수 있다는 upstream 설명을 따른다. 원문: https://reproduce.debian.net/ ; https://github.com/kpcyrd/rebuilderd .

역사 자료 사례: https://tests.reproducible-builds.org/debian/history/arm64/popularity-contest.html 는 날짜, 버전, suite, 아키텍처, 상태, 수행시간 및 두 node ID를 공개한다. 조회된 2026-09-15 21:05 행은 version 1.79, unstable, arm64, reproducible, 1m 27s, codethink04-arm64/codethink03-arm64이다. 이 수치는 해당 행만의 관측값이며 Debian 전수 성능이나 독립 관리기관의 수가 아니다. 이 이름의 popularity-contest는 Debian 패키지 이름이지 재현 빌드 경진대회가 아니다. 출처: 위 역사 URL.

[제안] 실제 제품별로 buildinfo.json, artifact.sha256, material-lock.json, original/rebuild artifact URI, attempt status, worker/admin domain, 원본 로그/diff를 저장한다. 원래 소스 archive와 검토 Git tree가 같다는 상위 연결을 추가한다. Debian처럼 두 번의 build history가 있어도 source review까지 입증한 것은 아니다.

### 2.2 D02 — 재현 실패 분류의 실제 레이블: Debian reproducible-notes 및 Arch notes

[관행] Debian notes는 packages.yml과 issues.yml의 두 주요 데이터 파일로 구성된다. package 항목은 버전, 이슈 태그, 버그 ID, 자유서술을 담으며, issues.yml은 공통 원인과 설명을 담는다. 해결되면 sid의 package 항목을 제거하도록 문서화되어 있어 현재 파일은 누적 전수 역사 DB가 아니다. Arch는 별도 repository와 machine-readable JSON을 제공한다. 출처: https://salsa.debian.org/reproducible-builds/reproducible-notes ; https://salsa.debian.org/reproducible-builds/reproducible-notes/-/tree/master .

- 획득: git clone https://salsa.debian.org/reproducible-builds/reproducible-notes.git ; 두 YAML 파일을 특정 commit에서 읽고 bug URL을 따라 원 증거를 저장. Arch: https://gitlab.archlinux.org/archlinux/reproducible-archlinux-notes 및 https://reproducible-notes.archlinux.org/packages.json .
- 크기: 핵심 YAML 2개; 현재 package/issue 건수와 바이트 수는 not found(이번에 원본 전체를 가져오지 않았다).
- 라이선스: 저장소 및 dataset 재배포 조건의 명시적 라이선스는 이번 공개 열람에서 not found. 공개 접근과 무제한 재배포를 혼동하지 않는다.
- 검증 가능: 불일치 원인 라벨 분류, bug-to-fix 연결, 분류기 학습 후보. 예를 들어 timestamps_from_cpp_macros는 C 전처리기에서 시간 정보를 포함하는 문제를 설명한다.
- 검증 불가/결함: 태그 부재는 문제 없음이 아니다. 버전은 최초 관찰 버전일 수 있고, 해결 후 삭제된 데이터와 현재 데이터의 분포가 다르다. deterministic 또는 pathonly 등 세부 필드의 의미는 해당 revision README 기준으로 처리한다. 버그 보고자가 부여한 라벨을 자동으로 참값으로 확정하지 않는다.

직접 출처: https://salsa.debian.org/reproducible-builds/reproducible-notes ; https://salsa.debian.org/reproducible-builds/reproducible-notes/-/tree/master ; https://reproducible-builds.org/contribute/debian/ .

[제안] 우리 실패 기록을 시간/경로/순서/권한/locale/도구 버전/의존성/자료 소실/미확인으로 코딩하고, 다중 태그 및 확신도·수정 커밋을 남긴다. 태그 원문과 해시가 남아 있어야 에이전트가 이전 분류를 복구할 수 있다. 미분류 레코드는 분모에서 숨기지 않는다.

### 2.3 D03 — npm 실제 레지스트리 배포본 비교 연구의 원자료

[확립: 표본 관측] Pronnoy Goswami, Saksham Gupta, Zhiyuan Li, Na Meng, Danfeng (Daphne) Yao, 2020, IEEE International Conference on Software Maintenance and Evolution(ICSME), pp. 677–681, Investigating The Reproducibility of NPM Packages. 연구기관 페이지에 226개 인기 패키지의 3,390개 버전 중 2,087개가 재현 가능했다고 명시되어 있다. 저자들은 당시 GitHub 소스로 빌드하고 npm registry 배포본과 비교했으며, package.json의 유연한 버전 지정과 빌드 도구 버전별 동작 차이를 원인으로 보고했다. URL: https://sanghani.cs.vt.edu/research/publications/2020/investigating-the-reproducibility-of-npm-packages.html .

재사용 데이터: https://zenodo.org/records/3698357 (DOI https://doi.org/10.5281/zenodo.3698357). 레코드의 creator가 Anonymous로 표시되어 있다는 점을 명시한다. 제목·내용과 연구 주제가 일치하는 공개 자료로 분류하되, 익명 데이터와 최종 논문의 모든 행이 1:1 일치하는지 별도 확인해야 한다.

| 공개 파일 | 레코드 표시 크기 | 레코드 표시 MD5 | 활용 |
|---|---:|---|---|
| build-artifacts-fse-2020.zip | 1.1 GB | d36523357a37395d360ce43359455d15 | 배포본/재빌드본/diffoscope 비교 |
| finalSats.xlsx | 57.2 kB | 4393ad3a3e93d358068f555566124a98 | 먼저 분모 및 라벨 열 조사 |
| packages_vs_nonReproducibleVersions.xlsx | 14.4 kB | 8a0a4cfdb2aed4150cdd1665c7ac88cb | 패키지별 비재현 버전 |
| source-code-dataset-collection.zip | 369.6 kB | cf2ab0136be420e4ffd2e492d9897890 | 데이터 수집 절차 조사 |
| weeklyDownloads_NonReproduciblePackages.xlsx | 11.7 kB | f2e3513897aa9b758c26656cb6fcb62c | 표본 선택 및 인기도 분석 |

출처: https://zenodo.org/records/3698357 . 레코드 표시 파일 크기이며 비압축 데이터 크기가 아니다. 원자료의 Rights 라이선스는 열람 결과에서 확인되지 않아 not found. Zenodo 다운로드 체크섬은 전송 검사용으로만 사용하고 새로 SHA-256을 계산한다(프로젝트 권고; https://csrc.nist.gov/pubs/fips/180-4/upd1/final ).

표본의 저자 판정 비율 2,087/3,390 = 61.56% (직접 산술). 1,303개는 해당 연구의 재현 성공으로 분류되지 않았다. 이 비율은 연구가 정의한 비교 방법의 성공률이지 본 보고서의 원본 SHA-256 일치율을 새로 산출한 값이 아니다. 특정 226개 인기 패키지의 당시 버전들에 한정된다. 실제 자료의 row-level 중복, strict hash 여부, 결측 상태 분해, 공개 아카이브와 최종 논문의 일치 검증은 not found(파일 미다운로드). 출처: https://sanghani.cs.vt.edu/research/publications/2020/investigating-the-reproducibility-of-npm-packages.html ; https://zenodo.org/records/3698357 .

[제안] TAKT의 npm/TS 빌드에 가장 가까운 실패 데이터셋이므로 우선 작은 표 파일을 불러와 버전 선택 방법과 실패 종류를 확인한 다음, 원본/재빌드 쌍의 층화 표본을 뽑는다. dependency drift가 실제 산출물에 영향을 주지 않아도 변경으로 기록하도록 테스트한다.

### 2.4 D04 — Nix 대규모 재빌드 실험의 공개 재현 패키지

총론에서 연구 결과는 이미 인용했다. 이번 추가 조사 대상은 데이터 파일과 재사용 범위이다.

[확립: 표본 관측] Julien Malka, Stefano Zacchiroli, Théo Zimmermann, 2025, Mining Software Repositories (MSR 2025), Does Functional Package Management Enable Reproducible Builds at Scale? Yes. 2017–2023년의 역사적 nixpkgs 표본에서 709,816개 패키지를 재빌드하여, 기간별 바이트 재현율 69–91%, 재빌드 가능률 99% 이상, 비재현 원인 중 약 15%가 내장된 빌드 날짜임을 보고했다. 원문에는 약 99.8%의 재빌드 가능률 및 99.68–99.95% 범위가 설명된다. 출처: https://2025.msrconf.org/details/msr-2025-technical-papers/32/Does-Functional-Package-Management-Enable-Reproducible-Builds-at-Scale-Yes- ; https://arxiv.org/html/2501.15919v1 .

| 직접 획득처 | 파일명 | 표시 크기 | 레코드 MD5 | 활용 |
|---|---|---:|---|---|
| https://zenodo.org/records/14736078 | metadata_only.tar.zst | 151.9 MB | 5b8e5fe3c7b06f1883f9aaeab9d6c690 | 시점, 성공/실패·결측 상태, build metadata 분석 |
| https://zenodo.org/records/14736078 | archive.tar.zst | 4.8 GB | de045e2ba8006f3bfcb29be4cc8db44f | 로그 포함 archive |
| https://zenodo.org/records/14728623 | diffoscopes.tar.xz | 46.0 GB | 179b74d72b2f5205f2cb6eb77bfc5bbb | 실제 불일치 사례 및 원인 분류 |

두 DOI: https://doi.org/10.5281/zenodo.14736078 ; https://doi.org/10.5281/zenodo.14728623 . 두 기록의 저자는 Julien Malka로 표시된다. 전체 실험 코드는 논문의 Data availability statement에 Software Heritage에 보존했다고 명시되어 있으나, 이번 HTML 원문에서 정확한 SWHID를 확인하지 못했다: not found. 자료별 명시 라이선스 역시 Rights 및 API 접근 실패로 not found. 공개 다운로드 레코드가 존재한다는 사실만 확인했고 자료는 내려받지 않았다. 출처: https://arxiv.org/html/2501.15919v1 ; https://zenodo.org/records/14736078 ; https://zenodo.org/records/14728623 .

재사용할 때 검증할 것: Nix 역사 원래 cache/Hydra 출력과 재빌드 결과를 비교하는 연구이며, 과거 빌더와 재빌더의 Nix 버전은 같지 않을 수 있다. 역사적 cache 가용성이 핵심 전제다. 결과에 포함된 빌드 실패와 비교 불능을 분리한다. 실제 데이터에서 패키지 이름, 버전, architecture, derivation, 원본 결과와 비교 가능 여부를 검증하기 전에는 표본의 전수 회수율을 주장하지 않는다. 논문은 날짜 내장에 대한 heuristic을 이용했으므로 약 15%를 모든 빌드 실패 원인의 정확한 원인별 분포로 해석하지 않는다. 출처: https://arxiv.org/html/2501.15919v1 .

[제안] metadata 151.9 MB부터 가져오고 전체 로그·diffoscopes는 필요한 실패 사례에 한해 선별 수집한다. 모델/도구 버전의 고정 및 과거 cache/원래 artifact 보존이 제품 감사에서 얼마나 중요한지를 보여주는 운영적 참조 자료다.

### 2.5 D05 — ICSE 2025 6개 생태계 패키징 연구의 교란 시험

[확립: 연구 범위] Giacomo Benedetti, Oreofe Solarin, Courtney Miller, Greg Tystahl, William Enck, Christian Kästner, Alexandros Kapravelos, Alessio Merlo, Luca Verderame, 2025, IEEE/ACM 47th International Conference on Software Engineering (ICSE), An Empirical Study on Reproducible Packaging in Open-Source Ecosystems. DOI https://doi.org/10.1109/ICSE55347.2025.00136 ; 공식 학회 https://conf.researchr.org/details/icse-2025/icse-2025-research-track/104/An-Empirical-Study-on-Reproducible-Packaging-in-Open-Source-Ecosystems ; 저자 PDF https://giacomobenedetti.github.io/files/icse25.pdf .

논문에 명시된 연구 재현 패키지: https://osf.io/vmnsh/?view_only=c8e26e10cbf145839bfa6820de76792d . PDF 본문·참고문헌 [18]에서 URL과 source code, data, variation catalog, patched tools 존재를 확인했다. 학회는 Artifact-Available 표식을 제공한다. OSF 자체 페이지는 이번 도구로 열지 못했다. 다운로드 성공, 현재 공개 접근 권한, 정확한 총 파일 용량, 개별 데이터·패치 라이선스: not found.

논문은 npm, Maven, PyPI, Go, RubyGems, Cargo의 생태계별 4,000개 표본을 설명한다. 연구 방법에서 목표 표본을 채우기 위해 빌드 불가 항목을 생태계당 약 800개 버리고 대체했다고 명시한다. 고정 toolchain/의존성 환경에서 같은 소스로 reprotest를 사용하고, 패키징 교란 각각을 시험한다. Go는 배포 패키지 빌드에 직접 해당하지 않는 등 언어별 의미가 다르다. **원래 registry의 배포 artifact와의 비교는 저자들이 의도적으로 제외했다.** 출처: https://giacomobenedetti.github.io/files/icse25.pdf (연구 방법, RQ1–RQ4).

따라서 D03의 61.56%와 D05의 패키징 재현율을 추세로 잇거나 서로 모순이라고 단정할 수 없다. D03은 유통 원본과의 대응을 묻고, D05는 비교 가능한 환경에서 패키징 변동을 묻는다. D05에서 빌드가 안 된 항목의 대체는 조건부 재현성의 분석에는 적합하나 모든 공개 버전의 재현 가능률을 추정할 때 선택 편향을 일으킬 수 있다. 연구의 variation catalog와 toolchain patch를 우리 B축에 활용하되, A축의 대조군을 별도로 유지한다. 근거: https://sanghani.cs.vt.edu/research/publications/2020/investigating-the-reproducibility-of-npm-packages.html ; https://giacomobenedetti.github.io/files/icse25.pdf .

### 2.6 D06 — Reproducible Central: Maven/Gradle 실제 배포 릴리스 레시피

[관행] JVM Reproducible Central은 Maven Central에 발행된 릴리스의 재빌드 레시피와 결과를 공개한다. 획득: https://github.com/jvm-repo-rebuild/reproducible-central ; 상세 https://github.com/jvm-repo-rebuild/reproducible-central/tree/master/content ; 원시 결과 README https://raw.githubusercontent.com/jvm-repo-rebuild/reproducible-central/master/content/README.md . 저장소에 rebuild.sh, build_diffoscope.sh, build_stabilize.sh, content, m2가 있는 것을 확인했다.

- 크기: 레시피 및 릴리스 수는 지속 갱신되며, 이번 원본 상세 목록 접근이 실패하여 특정 commit 기준 정확한 수 not found. 집계 미러 수치를 현재의 정확한 값으로 인용하지 않는다.
- 라이선스: 최상위 페이지에서 명시적 LICENSE를 찾지 못했다. 코드 및 레시피의 재배포 조건 not found. Maven 원본별 라이선스 별도.
- 검증 가능: 제품/버전별 빌드 레시피, 일부/전체 원본 artifact 재현, toolchain 선택, 결과와 로그를 활용한 JVM 도구 체인 회귀.
- 검증 불가/결함: 유지보수자가 선택한 프로젝트 집합은 Maven Central 전수 무작위 표본이 아님. 서명 파일과 빌드 산출물의 비교 범위는 레시피별 확인이 필요. 선택된 프로젝트나 완전한 목록의 실패·미시도 분모는 원본 목록을 스냅숏으로 동결한 뒤 계산해야 한다.
- 프로젝트 적용: JVM 기반 빌드 보조 도구나 Java 산출물의 검증 사례로 활용하고, FMI/네이티브 모델은 별도 시험으로 둔다.

원문: https://github.com/jvm-repo-rebuild/reproducible-central ; https://maven.apache.org/guides/mini/guide-reproducible-builds.html .

### 2.7 D07 — F-Droid: 서명된 배포 파일의 독립 확인 사례

[관행] Android APK의 재빌드 검증에서 F-Droid는 upstream 서명을 복사하여 재빌드 APK를 검증하는 방법을 문서화한다. v1 서명과 v2/v3 서명은 보호하는 APK 범위가 다르며, 후자의 경우 원본과 재빌드 사이에 서명 이외의 바이트 동일성이 요구된다. upstream 서명 배포 경로에서는 검증 불일치 시 해당 버전을 게시하지 않는다. 출처: https://f-droid.org/en/docs/Reproducible_Builds/ .

획득: 앱 페이지의 Reproducibility Status, https://gitlab.com/fdroid/fdroiddata 의 build recipe, https://gitlab.com/fdroid/fdroidserver 의 검증 코드, https://f-droid.org/en/docs/Verification_Server/ . 전체 공개 status 다운로드 건수/아카이브 크기, 코드 및 data의 정확한 라이선스 전문은 이번 열람에서 not found(각 repository LICENSE와 각 앱 라이선스를 확인한 뒤 재배포할 것).

보고된 결함: NDK 플랫폼 차이, timestamp/path/order 영향, 문서에 기록된 특정 apksigner 버전의 signature-copy 문제 및 baseline profile의 비결정성이 있다. 이 결함은 Android 도구체인의 사례이며 TAKT가 APK를 사용한다는 뜻이 아니다. 해당 문제의 최신 해결 여부는 not found. 출처: https://f-droid.org/docs/Reproducible_Builds/ .

[제안] Windows/macOS 서명·타임스탬프처럼 서명 후 배포파일이 달라지는 빌드에도 원본 페이로드 검증과 최종 서명 검증을 구분하는 실험군을 둔다. 서명 전 페이로드의 equality 및 서명 후 실제 배포본의 digest를 각각 보존한다. F-Droid의 특정 APK 규칙을 다른 포맷에 그대로 적용하지 않는다.

## 3. 재사용 가능한 오픈소스 검증 도구 및 벤치마크

### 3.1 T01 — OSS Rebuild: 실제 유통 패키지를 대상으로 한 실행 가능한 벤치마크

[관행] Google OSS Rebuild는 공개 package metadata와 artifact를 이용해 rebuild 정의를 만들고 원래 배포 artifact와 비교하여 성공한 것에 대해 attestations를 배포한다. 공개 README는 npm, PyPI, Crates.io를 명시하며, 인기 패키지 중심의 제한된 범위라는 점을 명시한다. 2025-07-21 Matthew Suozzo의 프로젝트 발표는 수천 개 패키지에 SLSA Build L3 관련 provenance를 제공한다고 설명한다. 이는 발표 시점의 제공자 주장이고, 현재 전수 검증된 건수나 각 dependency 자체의 L3를 의미하지 않는다. 출처: https://github.com/google/oss-rebuild ; https://blog.google/security/introducing-oss-rebuild-open-source/?hl=en .

획득·라이선스: Apache-2.0 코드(https://github.com/google/oss-rebuild/blob/main/LICENSE). 데이터셋 자체 및 제3자 package payload에는 별도 조건 적용. 개발 벤치마크의 공식 설명: https://docs.oss-rebuild.dev/development/ . 저장소의 tools/benchmark/data/에는 예컨대 pypi_top_250_pure.json, debian_top_500.json이 있다고 문서화되어 있다. 이름은 각 top-250/top-500 목표 집합을 시사하지만 정확한 artifact target count는 JSON의 Count 및 artifact 목록을 직접 확인할 때까지 not found. 전체 benchmark 파일의 실제 최신 목록과 건수는 열람 실패로 not found.

공식 문서에서 가져온 명령의 구조를 참고한 재현 방법(실행 전 저장소 commit/Go dependency/이미지 고정):

```sh
git clone https://github.com/google/oss-rebuild.git
cd oss-rebuild
git checkout --detach <PINNED_COMMIT>
go run ./tools/ctl --help
go run ./tools/ctl run-bench attest --local --max-concurrency 1 <BENCHMARK_JSON>
# 실제 전략에 따라 공식 문서가 명시한 bootstrap bucket/version 필요
```

공개 CLI 조회 예시:

```sh
oss-rebuild get pypi absl-py 2.0.0 --output=payload
oss-rebuild get pypi absl-py 2.0.0 --output=dockerfile
```

출처: https://docs.oss-rebuild.dev/development/ ; https://github.com/google/oss-rebuild . 공식 local runner는 목표마다 별도 Docker container를 실행하고 attempt metadata, errors, build logs 및 artifacts를 local asset store(/tmp/oss-rebuild)에 기록한다. 이 runner를 이번 채팅에서 실행하지 않았으므로 로컬 실행 결과 not found. bootstrap 도구, 외부 registry 및 시간에 맞는 의존성 복구가 필요할 수 있다.

[논쟁/한계] OSS Rebuild는 archive 형식이나 기타 비결정성에 대한 안정화/정규화를 사용하는 접근도 설명한다. 성공 provenance가 반드시 모든 원래 바이트의 strict equality를 의미한다고 전제하지 않는다. 결과에서 비교 알고리즘, normalization 버전, upstream digest, rebuilt digest를 분리해 읽는다. 검토된 repository commit과 레시피의 대응도 프로젝트가 별도 검증한다. 출처: https://blog.google/security/introducing-oss-rebuild-open-source/?hl=en ; https://docs.oss-rebuild.dev/ .

[제안] 공개 benchmark의 Target을 우리 제품에서는 (repository, approved_commit, artifact_id, target_arch, recipe_digest)로 확장한다. 실패도 기록하는 attempt 원장을 도입하며, 성과를 올리기 위해 실패 항목을 교체하지 않는다.

### 3.2 T02 — Sigstore conformance: 암호 검증기의 실제 음성 벡터

[관행] Sigstore의 공개 conformance suite는 client 전체 흐름을 시험하고 Fulcio의 잘못된 인증서, Rekor의 잘못된 inclusion proof, 인증서 타임스탬프 문제 등에 대한 거절 여부를 시험한다. mock service 및 staging/production을 사용하고 verification만 실행할 수 있다. Apache-2.0. 원문: https://github.com/sigstore/sigstore-conformance .

공개 결과: https://sigstore.github.io/sigstore-conformance/ . 열람된 표의 고정 스냅숏은 2026-07-21T03:10+00:00Z이고 최신임을 보장하지 않는다.

| 해당 표에서 읽은 client revision | Pass | Fail | Skip | Xfail | Pass 비율(표 표시) |
|---|---:|---:|---:|---:|---:|
| cosign d6857f2 | 140 | 0 | 0 | 0 | 100% |
| sigstore-go 96894f5 | 140 | 0 | 0 | 0 | 100% |
| sigstore-java 2d4a77a | 133 | 0 | 0 | 7 | 95% |

직접 URL: https://sigstore.github.io/sigstore-conformance/ . 이 표에서 140개를 해당 스냅숏의 시험 크기로 확인했다. 다른 버전의 suite 시험 개수, fixtures의 총 용량, 이번 날짜 최신 결과는 not found. 표에는 user-managed key 등 기능 차이도 기록된다. xfail은 실패를 사전에 예상한 것이지 성공이 아니다. 보안 수준의 세계 순위가 아니고 시험 구현의 범위와 실행 시점을 표시하는 기록이다.

실행 예시(문서의 verification-only 흐름을 이용):

```sh
git clone https://github.com/sigstore/sigstore-conformance.git
cd sigstore-conformance
git checkout --detach <PINNED_COMMIT>
make dev
. env/bin/activate
pytest --collect-only -q --entrypoint=<CLIENT_ADAPTER> --skip-signing
pytest -v --entrypoint=<CLIENT_ADAPTER> --skip-signing
```

획득 경로: 저장소 test/assets/bundle-verify/README 및 시험 자산; 공개 GitHub Actions 결과도 표에서 연결된다. 공식 CLI adapter protocol을 따르며 승인된 테스트 환경만 이용한다. suite 실행 자체는 미실행. 원문: https://github.com/sigstore/sigstore-conformance .

검증 가능: 서명·인증 경로·로그 증명 등의 검증기 회귀, 허용 기능을 선언하고 실패를 감사하는 방식. 검증 불가: 우리 review/recipe/실제 dependency 목록이 완전한지, 서명된 주장 자체가 진실인지, 숨은 입력에 대한 관찰 및 독립 rebuild. 따라서 이 자료를 정책 기대값 및 배포 파일 subject test와 함께 사용한다.

### 3.3 T03 — SLSA 검증기 fixture, 공식 예제 및 실습 자료

[관행] 이름이 유사한 두 검증기 저장소를 혼동하지 않는다.

| 자원/획득 | 라이선스·규모 | 무엇을 검증 | 결함·제약 |
|---|---|---|---|
| https://github.com/slsa-framework/slsa-verifier | LICENSE 포함, Apache-2.0 계열(정확한 채택 revision에서 재확인); fixture 건수/용량 not found | 기존 GitHub generator/GCB provenance 및 source URI/tag 등의 확인, 과거 예제의 회귀 | README에서 적극적으로 유지관리되지 않는다고 명시; 새로운 배포 정책의 단독 검증기로 바로 채택하지 않음 |
| https://github.com/slsa-framework/verifier | 코드/시험 fixture는 pkg/slsa/testdata, 정확한 건수 not found. 대응 구현 https://github.com/carabiner-labs/slsa-verifier 에 Apache-2.0 표시; 공식 저장소 해당 LICENSE 직접 접근 실패, 채택 revision 확인 필요 | build/source/VSA, 서명 및 per-control 검증 | 기본값으로 서명을 요구하지 않는 경우 존재; 신원과 builder.id의 바인딩을 명시하지 않으면 주장된 builder가 입증되지 않을 수 있음 |
| https://github.com/slsa-framework/example-package | Apache-2.0, 작은 hello binary 예제 1개; 실제 산출물 크기 not found | 동일 예제의 여러 builder 경로, provenance 확인 | 예제 README의 명명 레벨은 그 버전의 데모 설명이며 최신 v1.2의 제품 평가가 아님 |
| https://github.com/slsa-framework/oss-na24-slsa-workshop | Apache-2.0, 문서의 hands-on activity 5개; 전체 크기 not found | 생성·검증·publish/deployment policy, Kyverno, 모델 무결성의 수동 실습 | 워크숍은 공식 정량 벤치마크나 경쟁 순위가 아님 |
| https://github.com/slsa-framework/source-tool | Apache-2.0, proof-of-concept; fixture 수 not found | Source Track용 요구사항 mapping 및 시험 정책 참고 | 개발 중이며 Build Track 또는 실제 artifact 증명을 대체하지 않음 |
| https://github.com/slsa-framework/actions | Apache-2.0, README의 action 목록; 검증 벡터 수 not found | artifact/source/VSA 검증 조합의 공개 구현 예 | 자체 정책 추가 및 revision별 평가 필요 |

근거는 각 repository README와 LICENSE 안내, 특히 https://github.com/slsa-framework/slsa-verifier ; https://github.com/slsa-framework/verifier ; https://github.com/carabiner-labs/slsa-verifier ; https://github.com/slsa-framework/example-package ; https://github.com/slsa-framework/oss-na24-slsa-workshop ; https://github.com/slsa-framework/source-tool ; https://github.com/slsa-framework/actions .

중요한 실제 결함/주의점: 새 verifier README는 일반적인 입력 검토가 가능하도록 기본값이 관대할 수 있다고 밝힌다. 서명 강제 옵션 없이 통과하는 unsigned statement를 조직 배포 승인으로 승격하지 않는다. 신뢰된 signer와 builder.id의 binding이 없는 claim도 별도 실패 처리한다. 검증 도구가 검증 불가능(exit 2 등)을 반환하면 fail-closed 정책상 배포 금지, 그러나 통계상의 보안 위반 확정과 구별한다. 문서에 따르면 해당 구현의 exit 0은 pass, 1은 검증 실패, 2는 검증을 수행할 수 없음을 의미한다. 이 동작은 pin한 구현에서 다시 시험할 것. 출처: https://github.com/slsa-framework/verifier .

예시 절차: 기존 verifier의 공개 예제는 https://github.com/slsa-framework/slsa-verifier README에서 slsa-test-linux-amd64와 provenance의 검증 명령을 설명한다. 예시 원본 release 링크 https://github.com/slsa-framework/slsa-test/releases/tag/v1.0.3 는 이번 열람에서 cache miss여서 다운로드와 실제 검증 결과는 not found. 새 구현은 README의 go build ./... 및 go test -race ./... 를 실행하고, --require-signatures 및 사전 정책의 signer/issuer와 builder binding을 사용한다. 실제 대상 artifact digest와 approved input manifest에 대한 검사는 반드시 외부 배포 정책에서도 수행한다.

### 3.4 T04 — reprotest, diffoscope, rebuilderd: 검증 실행과 차이 진단을 구별

| 도구 | 획득 및 라이선스 | 규모 | 검증/진단 가능 | 알려진 제약 |
|---|---|---|---|---|
| reprotest | https://salsa.debian.org/reproducible-builds/reprotest ; GPL-3.0-or-later: https://packages.fedoraproject.org/pkgs/reprotest/reprotest/ | 지원 variation의 정확한 revision별 개수 not found | 두 번의 빌드와 환경 변동, 차이 탐색 | null backend는 강한 격리가 아님, 일부 variation은 권한/가상환경 필요. 두 실행이 같다고 모든 조건의 동일성을 입증하지 않음 |
| diffoscope | https://diffoscope.org/ ; GPL-3.0-or-later: https://packages.fedoraproject.org/pkgs/diffoscope/diffoscope/ | 지원 포맷/검사기 수 not found | 파일·archive·binary를 재귀 해석하여 구조적 차이를 찾음 | 설치된 보조 도구와 포맷에 따라 분석 깊이가 달라짐; 무결성 승인기가 아니라 진단기 |
| rebuilderd | https://github.com/kpcyrd/rebuilderd ; GPL-3.0-or-later | worker 수는 운영별 가변 | 배포본 대비 재빌드 결과, diff 및 상태 수집 | backend별 호환성, 신뢰한 worker가 실제로 독립인지 별도 판단 |
| Nix lila | https://github.com/nix-community/lila ; EUPL-1.2 | post-build-hook, 집계 server, utilities 3부분; public instance의 현재 레코드 수 not found | 서로 다른 trusted builder의 Nix build hash attestation 수집·비교 | 중앙 집계기와 기여자 신뢰, 제출 누락에 대한 증명이 제한됨. Nix derivation과 일반 npm artifact 모델이 다름 |

lila public instance: https://reproducibility.nixos.social/ ; upstream 문서가 trustix를 보다 강한 투명성 목표의 별도 프로젝트로 소개한다. 이번에 해당 instance의 데이터를 다운로드·실행하지 않았고 정확한 공개 집계 수치는 not found. 출처: https://github.com/nix-community/lila .

[제안] GPL/EUPL 도구는 일단 외부 실행기로 호출해 분석 결과와 버전만 수집하고 제품 내 코드를 복제·배포하는 경우의 의무는 별도 검토한다. Apache-2.0 소스도 NOTICE와 종속 코드의 조건을 확인한다. 실제 시험 결과·코드·제3자 패키지의 권리 조건은 서로 다르다.

### 3.5 공개 규격·문서·대회 자료

| 자료 | 획득 | 라이선스/규모 | 검증할 수 있는 것 | 한계 |
|---|---|---|---|---|
| Reproducible Builds documentation | https://reproducible-builds.org/docs/definition/ ; https://reproducible-builds.org/docs/getting-started/ ; https://reproducible-builds.org/docs/ | 사이트 내용 CC BY-SA 4.0, style MIT; 문서 집합 페이지 수 not found | 재현 계약, 교란 요인, 원본 비교 의미 | 자체 제품 시험이 아님 |
| SLSA v1.2 schema 및 요구 | https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/verifying-artifacts | Community Specification License 1.0 채택 후 기여 부분, 기존 일부 Apache-2.0; 코드 기본 Apache-2.0. https://github.com/slsa-framework/governance/blob/main/4._License.md | 필드 및 기대값 검증, 수준별 보증 요구 | schema 통과는 암호 검증 및 사실성 증명이 아님 |
| Sigstore 공개 일일 conformance report | https://sigstore.github.io/sigstore-conformance/ | suite 코드 Apache-2.0; 위 스냅숏 140 시험 | client 시험 결과 비교 | 정량 경진대회/전체 공격 모델이 아님 |
| 고정 입력의 재빌드와 실제 운영 provenance 변경 탐지를 함께 평가하는 공개 경진대회 및 독립 순위표 | not found | not found | not found | 해당 조합을 만족하는 경쟁 자료를 이번 조사에서 확인하지 못함 |

공개 경진대회 검색은 reproducible build challenge, competition, conformance benchmark, package rebuild contest 등의 질의를 사용했다. 재현 빌드 package 이름인 popularity-contest는 대회가 아니며, GitHub 워크숍·학회 Artifact-Available 표식도 성능 순위나 대회로 간주하지 않는다. 현재 공개 데이터로 내부 회귀시험을 만들고 자체 점수표를 유지하는 편이 목적에 맞는다.

## 4. 외부 자료를 함께 사용하기 위한 수식과 측정 계약

### 4.1 비교 단위와 암호학적 지문

[확립] SHA-256은 256 bit의 digest를 생성한다. 같은 바이트는 같은 지문을 내며, 지문이 다르면 원본 바이트가 다르다. 같은 지문을 원본 동일성의 증거로 사용할 때 충돌 저항성을 가정한다. 출처: https://csrc.nist.gov/pubs/fips/180-4/upd1/final ; https://reproducible-builds.org/docs/definition/ .

[제안] 벤치마크 한 행 i는 (scope, ecosystem, repository URI, commit, target, version, recipe digest, input manifest digest, artifact URI, original digest, rebuild digest, attempt_id, builder_id)로 식별한다. version만 같고 target/arch가 다르면 동일 행이 아니다.

$$
h_S=H(S),\quad h_I=H(C(M)),\quad h_0=H(A_0),\quad h_j=H(A_j)
$$

H는 SHA-256, S는 규약이 고정된 소스 bytes, M은 recipe·toolchain·실제 의존성과 build args를 포함하는 입력 manifest, C는 버전 고정 canonical serialization, A_0는 승인할 정확한 원본 배포 후보, A_j는 j번째 재빌드 결과이다. 입력 byte, digest 256 bit, 해시 비교 결과는 무차원. JSON 직렬화의 한 후보는 RFC 8785(https://www.rfc-editor.org/rfc/rfc8785)이며, 실제 파일 목록은 경로/권한/심볼릭 링크를 포함해 규약화한다.

$$
Q_{strict,j}=\mathbf{1}[h_j=h_0],\qquad
Q_{normalized,j}=\mathbf{1}[H(N(A_j))=H(N(A_0))]
$$

N은 정규화 규칙으로 버전과 무시한 필드를 보존한다. 1[조건]은 참 1, 거짓 0. 정규화 값이 같아도 strict 불일치를 성공으로 바꾸지 않는다. 외부 비교기가 원래 archive가 아닌 normalized object를 비교하면 별도 scope를 부여한다. 근거: https://reproducible-builds.org/docs/definition/ ; https://blog.google/security/introducing-oss-rebuild-open-source/?hl=en .

### 4.2 출처 증명에서 실제로 읽어야 하는 필드

[확립] SLSA v1.2 Build provenance의 predicateType 값은 https://slsa.dev/provenance/v1 이다. 페이지 URL의 v1.2와 혼동하지 않는다. buildDefinition의 buildType, externalParameters, internalParameters, resolvedDependencies와 runDetails.builder.id, metadata 등을 사용하며, in-toto statement의 subject로 artifact를 식별한다. 규격은 빌더의 신뢰 경계를 포함하여 builder.id를 설명한다. 출처: https://slsa.dev/spec/v1.2/build-provenance .

| 공개 fixture 또는 제품 기록에서 수집할 값 | 대조할 기대값 | 없거나 변경된 경우 |
|---|---|---|
| subject.digest.sha256 및 실제 파일 | 배포 후보 원본 SHA-256 | 불일치 거절 |
| predicateType/buildType | 허용한 schema 및 recipe type | 알 수 없는 유형 거절 |
| repository URI·resolved source commit, 추가 source archive digest | 정확한 검토 Git commit과 승인 소스 bytes | 변경 시 기존 리뷰의 적용성 재판정 |
| externalParameters 및 workflow/recipe digest | 승인된 인수·허용 범위·워크플로우 | 미지의 입력 또는 미승인 값 거절 |
| resolvedDependencies + 독립적으로 얻은 실제 dependency manifest | 승인된 이름/버전/내용 SHA-256의 집합 | 누락은 unknown으로 배포 금지, 변경은 재승인 |
| signer/issuer/trust root + builder.id | 허용된 신원 및 빌더 바인딩 | 서명 없음, 위조, 무관한 신원 거절 |
| rebuild result + target/platform | 후보와 동일 입력·target·원본 digest | unexplained mismatch 거절 |
| 실제 배포 digest 및 실행 모델 manifest | 배포 승인 artifact 및 runtime inputs | 다른 artifact/모델은 배포 승인 무효 |

근거: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://slsa.dev/spec/v1.2/build-requirements ; https://github.com/slsa-framework/verifier . 이 표에서 실제 입력의 완전한 폐쇄와 운영 배포 후 대조는 프로젝트의 강화 조건이다.

검증 정책 Π, 승인 입력 X, signed provenance P 및 배포 후보 A에 대해 다음 술어를 사용한다.

$$
V(A,P,X,\Pi)=SigOK\land SubjectOK\land TypeOK\land
BuilderBound\land SourceOK\land ParamsOK\land InputsOK\land
ReviewCurrent\land RebuildOK
$$

각 항목은 boolean이며 미검증은 true가 아니다. SigOK: 신뢰 루트에서 실제로 서명 검증. SubjectOK: 현재 바이트에서 직접 계산한 digest와 P의 subject 일치. TypeOK: 규격과 허용 recipe. BuilderBound: signer와 builder.id의 승인된 binding. SourceOK: canonical URI/commit/content 지문. ParamsOK: 승인 파라미터/recipe/target. InputsOK: 실제 입력이 승인 manifest와 같고 정책이 요구한 입력 관측이 완전함. ReviewCurrent: 해당 입력의 review와 테스트가 유효함. RebuildOK: 독립 재빌드가 원래 후보와 strict 일치하고 설명되지 않은 차이가 없음.

$$
InputsOK=\mathbf{1}[H(C(M_{actual}))=H(C(M_{approved}))]\land ClosureOK
$$

ClosureOK: 승인되지 않은 재료가 없다는 정책 증거. 전체 dependency를 공급자가 임의로 쓴 manifest에서만 확인하는 것을 허용하지 않고, 가능한 한 오프라인/허용된 store와 접근 계측을 이용한다. 위 식은 프로젝트의 fail-closed 강화 정책이다. SLSA의 해당 필드에 complete dependency closure가 기계적으로 보장된다는 뜻은 아니다. 원문: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/verifying-artifacts .

### 4.3 분모가 다른 재현율을 분리한다

한 스냅숏에서 등록한 artifact target 수를 N, 실제 비교까지 완료한 수를 C, 엄격 일치 수를 G, 비교 가능한 불일치 수를 M, 시도했으나 빌드 실패/원본 회수 실패 등으로 비교 불가 수를 F, 미시도/대기 수를 U라고 정한다. N=G+M+F+U, C=G+M. 단위는 target 건수. 중복 재시도는 attempt 별도 테이블에 둔다. 상태 unknown에 원인이 있으면 추가 분류한다.

$$
R_{strict,all}=G/N,\quad R_{strict,compared}=G/C,\quad
R_{coverage}=C/N,\quad R_{attempt}=(G+M+F)/N
$$

$$
R_{mismatch}=M/C,\qquad R_{unresolved}=(F+U)/N
$$

N=0 또는 C=0인 해당 지표는 not found/undefined로 기록한다. 모든 비율은 무차원, % 표기는 100을 곱한다. 항상 numerator/denominator를 함께 표시한다. 표본 선택과 실행 실패를 감추지 않는다. 수식은 본 보고서의 계약으로서 Debian의 별도 상태와 ICSE의 표본 대체 방법을 고려해 설계했다. 출처: https://github.com/kpcyrd/rebuilderd ; https://reproduce.debian.net/ ; https://giacomobenedetti.github.io/files/icse25.pdf ; https://reproducible-builds.org/docs/definition/ .

다중 artifact 릴리스에 대해 모든 필수 target이 일치해야 릴리스 성공이다. release r의 필수 집합 J_r와 비교 완료·일치 indicator g_{rj}를 두면:

$$
R_{release}=\frac{1}{L}\sum_{r=1}^{L}\prod_{j\in J_r}g_{rj}
$$

L은 동결된 릴리스 수(개), 필수 target 목록이 없거나 미확인이면 해당 릴리스는 성공 아님으로 두고 unknown 분해를 함께 남긴다. 릴리스별 artifact 수로 가중한 전체 artifact 성공률과는 다른 통계다. Maven release 일부 성공/전체 성공 구별에서 가져온 적용 규칙: https://github.com/jvm-repo-rebuild/reproducible-central .

추가 audit 지표 [제안]:

$$
R_{evidence}=\frac{N_{recoverable}}{N_{required}},\quad
R_{decision}=\frac{N_{recomputed\ decision\ matches}}{N_{audited\ decisions}}
$$

$$
TPR_{reject}=\frac{N_{correctly\ rejected\ negative}}{N_{negative}},\quad
FAR=\frac{N_{accepted\ negative}}{N_{negative}},\quad
FRR=\frac{N_{rejected\ positive}}{N_{positive}}
$$

N_required는 정책상 필수 evidence record 수(건), recoverable은 원본 회수·지문 일치·버전 식별이 모두 되는 건수. N_audited decisions는 감사 대상 결정 수, 분자는 같은 정책 버전으로 원본 근거에서 다시 계산하여 기록된 판정과 일치한 수이다. N_negative/N_positive는 각각 사전에 기대 거절/통과로 라벨링한 시험 건수. 검증 수행 불가를 별도 I로 보고하면 TPR+FAR+I/N_negative=1 (각 건에 정확히 하나의 상태를 부여한 경우). 공개 conformance report처럼 skip/xfail을 숨기지 않으며 미실행은 보안 위반 확인이나 합격으로 세지 않는다. 분모와 시험 라벨 정의의 근거: https://sigstore.github.io/sigstore-conformance/ ; https://github.com/sigstore/sigstore-conformance ; https://slsa.dev/spec/v1.2/verifying-artifacts .

### 4.4 SLSA 보증과 재현성의 독립성

[확립] Build L1은 산출물을 digest로 식별하는 provenance의 존재, L2는 provenance의 인증 가능성, L3는 빌드 과정에서 provenance 위변조를 막는 보증 및 강화된 빌드 격리를 요구한다. 자세한 세부 요구는 규격의 표를 적용한다. dependency의 Build level을 전이적으로 보장하지 않고, 검증된 독립 재빌드는 한 가지 구현 옵션이지 강제 조건이 아니다. 출처: https://slsa.dev/spec/v1.2/build-requirements ; https://slsa.dev/spec/v1.2/faq .

| 동일 입력 재빌드 | 신뢰된 provenance | 해석 |
|---|---|---|
| 일치 | 검증됨 | 두 증거가 서로 보완; source/의존성/실제 배포 및 기능 시험은 여전히 별도 |
| 일치 | 미검증 | 재현성 관측은 있으나 승인 provenance 주장 검증은 실패/미확인 |
| 불일치 | 검증됨 | 서명은 유효할 수 있으나 프로젝트의 strict 재현 계약은 실패 |
| 불일치/미실행 | 미검증 | 배포 승인 불가 |

[논쟁/한계] 두 독립 재빌더가 같은 오염된 toolchain·dependency 또는 같은 취약 pipeline을 쓰면 상관된 위험이 남는다. Nix lila와 rebuilderd가 복수 빌더의 결과를 수집하는 것만으로 독립 관리·신뢰가 입증되지는 않는다. 규격과 공개 구현의 명시된 신뢰 모델에서 도출한 해석이다. 출처: https://slsa.dev/spec/v1.2/faq ; https://github.com/nix-community/lila ; https://github.com/kpcyrd/rebuilderd .

## 5. 공개 관측 실패를 우리 회귀시험으로 바꾸기

아래 표에서 보고된 원인과 프로젝트에 넣을 주입 변형을 구별한다. 원자료의 조건을 넘어선 발생률은 추정하지 않는다.

| 실패 원인(원자료) | 시험 변형 [제안] | 기대 결과 | 직접 근거 |
|---|---|---|---|
| embedded build date, Nix 연구의 비재현 원인 중 약 15% | 고정 source에서 checkout mtime·wall clock·TZ 각각 변화; 시간 문자열 포함 fixture | 동일 입력이면 원본 일치해야 하며 누출 차이는 거절 | https://arxiv.org/html/2501.15919v1 ; https://reproducible-builds.org/docs/timestamps/ |
| package.json의 유연한 dependency 및 도구 버전 drift | lock/실제 dependency bytes 바꾸고 같은 source에서 빌드; 출력이 같은 변형도 넣음 | 승인 input digest 변화를 반드시 검출 | https://sanghani.cs.vt.edu/research/publications/2020/investigating-the-reproducibility-of-npm-packages.html ; https://zenodo.org/records/3698357 |
| 시간/경로/locale/권한/파일 순서 등 toolchain 유래 문제 | 각 요인 한 번씩, 합성 교란 별도; raw diff와 구조 diff 저장 | 일치 또는 원인 규명 후 승인된 새 recipe에서 재시험 | https://giacomobenedetti.github.io/files/icse25.pdf ; https://salsa.debian.org/reproducible-builds/reproducible-notes |
| APK signature 관련 형식 차이 | 서명 이전 payload 대조, 승인된 서명 방식으로 검증, 이후 실제 배포 bytes 지문 기록 | 사전 정의한 비교 범위 외의 변화 거절 | https://f-droid.org/en/docs/Reproducible_Builds/ |
| 실제 공개 원본/재료를 복구할 수 없음 | 과거 blob, buildinfo, dependency mirror 일부 비가용 | unknown/실패로 분류하고 검증 성공으로 세지 않음 | https://reproduce.debian.net/trixie.html ; https://arxiv.org/html/2501.15919v1 |
| 서명 및 inclusion proof 오류 | 잘못된 signer/root/issuer, 서명 뒤 claim 변경, 잘못된 proof, 다른 파일로 바꾸기 | 음성 벡터 거절 | https://github.com/sigstore/sigstore-conformance ; https://slsa.dev/spec/v1.2/verifying-artifacts |
| schema만 통과하는 unsigned 또는 unbound builder claim | schema valid/unsigned와 valid signature/wrong builder를 각각 테스트 | 둘 다 배포 승인은 거절 | https://github.com/slsa-framework/verifier |
| 재패키징과 실제 Git 소스 빌드의 차이 | registry archive 입력 vs reviewed Git commit+build recipe 입력 | 서로 다른 scope로 기록, 승인된 원본 비교 없이는 D를 통과하지 않음 | https://giacomobenedetti.github.io/files/icse25.pdf ; https://reproducible-builds.org/docs/definition/ |

시험 자료를 오염시키지 않기 위해 공개 원본은 read-only blob으로 보존하고, 변형을 새 fixture ID로 생성한다. 변형의 parent digest와 변형 스크립트 digest를 남긴다. 음성 테스트 실패율을 실제 전체 공급망 침해 발생률로 해석하지 않는다.

## 6. 이번 채팅의 직접 재현시험: npm 패키징을 사용하는 고정 revision

### 6.1 실험 범위와 조건

[실측] 기존 총론의 BusyBox shell 출력 시험과 별개로 실제 npm pack 도구를 실행했다. 제품 소스 대신 작은 Node.js package fixture를 작성했다. Git revision을 고정한 후 매 실행마다 source archive를 풀고 복사한 파일시스템에서 Linux unshare -Urn (user/network namespace)와 chroot를 사용했다. Node.js v22.16.0, npm 10.9.2, Python 3.13.5 호스트 드라이버. npm package recipe는 node build.js 및 npm pack --ignore-scripts --offline이다. npm pack 공식 문서: https://docs.npmjs.com/cli/v10/commands/npm-pack/ ; npm 코드 라이선스: Artistic License 2.0, dependencies 각각 별도 (https://github.com/npm/cli/blob/latest/LICENSE ; https://docs.npmjs.com/policies/npm-license/).

두 환경을 별도 root filesystem 복사본으로 만들었고 각 실행은 새 namespace를 이용했으나 같은 host/kernel/Node/npm 배포본을 사용한다. 별도 관리자나 별도 하드웨어에서 독립적으로 검증한 실험은 아니다. OS 격리 전체 또는 악성 code에 대한 강한 sandbox 보증도 아니다. 제3자 npm 패키지를 내려받거나 네트워크 실행하지 않았다. 의존성 버전 변화는 별도 JSON에 담은 모의 dependency(실제 빌드 코드가 읽는 scale과 version)를 대상으로 했다. 합성 fixture와 npm pack 절차를 시험하기 위해 이 조건을 선택했다.

측정한 불변 입력:

| 항목 | 관측값 |
|---|---|
| Git revision (SHA-1 object format) | c18953c589b0185959924f8d952d9147fc2a3f75 |
| source archive SHA-256 | 7b64eb9dbc5abea0c8fcad74a9981b3659246a55a8690ca92c3f9cb7e5b61c33 |
| runtime manifest SHA-256 | a42af578d9321dfe3bdab5713d2ae960fd0cc0d538e21b07ef94f3cabf564a56 |
| runtime 파일/심볼릭 링크 기록 수 | 2,388 |
| 고정 path 1 | /work/a |
| 가변 path 2 | /different/b |
| mtime 1 / mtime 2 | 1767225600 / 1790000000 (Unix seconds) |
| 정상 dependency | {"scale":2,"version":"1.0.0"} |
| 변경 dependency U | {"scale":2,"version":"2.0.0"} |
| 변경 dependency D | {"scale":3,"version":"2.0.0"} |

runtime manifest는 base의 파일 내용과 symlink target 문자열을 경로별로 정렬한 JSON의 지문이다. 파일 권한·커널 등까지 완전 계측한 production manifest가 아니다. wall-clock 자체를 바꾸지는 않았고, 소스 파일 mtime을 교란했다. 원래 파일시스템 구성에서 /dev/null은 로컬 빈 일반파일로 사용했으며 실제 장치 동작을 보증하지 않는다. 첫 준비 실행에서 외부 chroot 명령의 PATH가 제한되어 실패했고 절대 경로를 지정하여 수정한 뒤 아래 8건을 실행했다. 이 준비 실패는 패키지 자체 빌드 실패가 아니다.

실측 출처: 이번 채팅 직접 실행 및 이 파일에 보존한 드라이버/측정값, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-data.md .

### 6.2 결과 (원본 .tgz SHA-256)

| ID | mode / 조건 | 바이트 | artifact SHA-256 |
|---|---|---:|---|
| A | clean, path1, time1, dep1 | 233 | 497ada51ecc998f6f54be511885a201f7a11b69d03df8995bd60ef963a572820 |
| B | clean, path2, time2, dep1 | 233 | 497ada51ecc998f6f54be511885a201f7a11b69d03df8995bd60ef963a572820 |
| T1 | time 누출, path1, time1, dep1 | 243 | 346df0d7285d18b96f74ccd5145ea9d3eb488812774fe41671e8a31cd7b67779 |
| T2 | time 누출, path1, time2, dep1 | 240 | 5ce206f1b3ccaa34f1307fee7c27122c40d278a4b2225bf8e0d901e02593d3f2 |
| P1 | path 누출, path1, time1, dep1 | 242 | 70ec7162f8f4b99f1c0715386733e64ec281d6aa0e3fde022c76f3b2b150cbc5 |
| P2 | path 누출, path2, time1, dep1 | 245 | f7257e9823cdd07e2c50debe407852dc0f20212561748efbc349643882beed06 |
| U | clean, path1, time1, 버전 2 scale 동일 | 233 | 497ada51ecc998f6f54be511885a201f7a11b69d03df8995bd60ef963a572820 |
| D | clean, path1, time1, 버전 2 scale 변경 | 233 | 770d956e9246c77648a8712dfb60ec8b448ad4e277663b8b6f6a26b9cd6b3dc9 |

| ID | 실제 선언 input SHA-256 |
|---|---|
| A/B | a1e7dac454c74df017fce7cfa394b35b8efa607d3e925f0ae8070682bb833058 |
| T1/T2 | 558b6b8b55f2df056cbb0ff5e56d25fff894576d42a3a35f68240dc0f1e05a55 |
| P1/P2 | 4e31feade58735910eb3ff86886255226aa3565db7deafb7f78b8962e5dac22c |
| U | 3676556bb283c2e8e1c2a659d41bb0ed8a9eda320f452512cffcfed4825b1c14 |
| D | 5282a147fbd49cc1c7547bb88a66cfcd32b36abce6ebb8ca35de50185a09f66d |

| Dependency 내용 | SHA-256 |
|---|---|
| dep1 | a56e3278d22cc5ec73ad058fea6e80381f56391c14f48bc3bb8ec4641a398593 |
| U | cc215bee9a1ebb8c2c5a964d13f7ab07f37f21746b4148d29fe96740d9425767 |
| D | 516492e1923ed4f1bbbace98ffc766a337f87ddf5fbb26f4fba54769af2e9460 |

archive 내부 file content SHA-256도 별도로 측정했다.

| ID | package/index.js SHA-256 |
|---|---|
| A/B/U | 48ea66207166f82cf62262b1d3b68af347ceba6d2600aec502efa7e21a0766df |
| T1 | 25fa9c5d02d32b9b629e73b6dbcf94f2346862b0f5f427439e67f8e71d77bfbd |
| T2 | 1cddf901da502a613149d618796a6f081262fdd91a1f3807374ddc000b85d539 |
| P1 | 681501f3797d8b81c6939dcaa997f16a8c35ff25f24a42c2fc620e9c361851d9 |
| P2 | a8dbe223e7459cf8143c6139bfc4c2c606c05d9cd44e2f6fb8ffb878b98123a9 |
| D | cdae35b55443178b7e8067730b7c9b4018a1602e50f647cf8a6e053799ca8362 |

모든 패키지의 package/package.json digest: c6dc32096ee56e9fcb9756155f3fd1d50e44ac35561ec10e605e87b8cb4ce29e .

해석: 8건 모두 패키징 성공. 정상 동일 입력 쌍 A/B는 1/1 일치. 동일 mode의 T1/T2, P1/P2에서 시간/경로 누출은 원본 digest와 index.js digest 차이로 확인되었다. 이 경우 npm pack 자체에서 archive metadata를 안정화해도 패키징 이전 생성 코드에 누출된 값까지 지워주지는 않는다는 실측 반례다. U는 실제 JSON version 및 입력 digest가 바뀌었지만 A와 .tgz 원본까지 동일했다. D는 입력과 출력 모두 바뀌었다. 전체 3개 비교 쌍 중 1/3 일치라는 수치는 의도적으로 불량을 심은 시험 설계의 결과이지 제품 또는 npm 생태계 재현율이 아니다. 출처: 위 실측 원자료 및 이 파일의 재현 코드.

### 6.3 측정값으로 검증 계약을 판정

아래 표는 위 실측 지문에 equality predicate를 적용해 계산한 판정이다. 새로운 서명 검증을 실제 실행한 결과가 아니다. 정상 A 및 각각의 시험군에서 먼저 선언된 T1/P1을 기준으로 삼는 두 가지 목적을 분리했다.

| 비교 (기준→후보) | 동일 선언 입력 | 원본 동일 | 입력·원본 AND | 기대 판정 |
|---|---|---|---|---|
| A→B | 참 | 참 | 참 | 정상 |
| T1→T2 | 참 | 거짓 | 거짓 | 원인 규명 전 거절 |
| P1→P2 | 참 | 거짓 | 거짓 | 원인 규명 전 거절 |
| A→U | 거짓 | 참 | 거짓 | 기존 입력 승인으로 출시 거절 |
| A→D | 거짓 | 거짓 | 거짓 | 거절 |

실제 관측된 지문과 위 비교에서 계산하면 양성 대조 1/1 정상, 음성 대조 4/4 거절. 산출물만 비교한 가상의 약한 정책은 A→U를 승인해 음성 대조 1/4를 놓친다. 이 표는 서명된 주장에 기록된 입력이 실제로 관측된 입력과 같다는 전제 아래 input/subject 검사만을 나타낸다. 전체 SLSA 검증, 실제 배포, 신뢰된 제어 평면의 attestations에 대한 이번 독립 실측: not found. 공개 서명 음성 벡터는 제3.2절을 이용하여 이어서 검증한다. 출처: 이번 실측 및 https://slsa.dev/spec/v1.2/verifying-artifacts .

### 6.4 재현 드라이버 (독립 실행을 위한 완전한 소형 fixture)

아래 코드는 이번 성공 실행에서 사용한 드라이버의 내용이다. Linux에서 Git, Node.js, npm, Python3, tar, ldd, unshare, chroot가 필요하다. 호스트에 권한을 요구하므로 운영 서버 대신 전용 테스트 환경에서 사용한다. 사용자 namespace가 허용되지 않은 환경에서는 오류가 날 수 있으며, 네트워크 격리는 -Urn을 이용한다. 동일한 runtime digest를 재현하려면 원래 Node/npm 및 시스템 라이브러리 바이트까지 고정해야 한다. 이 코드는 제품을 수정하거나 registry에 publish하지 않는다. runtime manifest는 고정 fixture용 직렬화이며 범용 JCS 구현이 아니다.

```python
import os, subprocess as sp, pathlib as P, tempfile, hashlib, json, shutil, tarfile, io
root=P.Path(tempfile.mkdtemp(prefix='x062-npm-')); repo=root/'repo';repo.mkdir()
def run(a,**kw):
    p=sp.run(a,stdout=sp.PIPE,stderr=sp.PIPE,**kw)
    if p.returncode:
        raise RuntimeError((a,p.returncode,p.stdout.decode(errors='replace'),p.stderr.decode(errors='replace')))
    return p.stdout
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(p):return sha(p.read_bytes())
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()

(repo/'package.json').write_text('{"name":"x062-fixture","version":"1.0.0","files":["index.js"],"main":"index.js","license":"MIT"}\n')
(repo/'build.js').write_text('''const fs = require('node:fs');
const d=JSON.parse(fs.readFileSync('/input/dep.json'));
const mode=process.env.MODE;
let s=`module.exports = x => x * ${d.scale};\\n`;
if(mode==='time') s+=`// ${fs.statSync(__filename).mtimeMs}\\n`;
if(mode==='path') s+=`// ${__dirname}\\n`;
fs.writeFileSync(__dirname+'/index.js',s);
''')
gitenv=dict(os.environ,GIT_AUTHOR_NAME='X062 data fixture',
    GIT_AUTHOR_EMAIL='fixture@example.invalid',
    GIT_COMMITTER_NAME='X062 data fixture',
    GIT_COMMITTER_EMAIL='fixture@example.invalid',
    GIT_AUTHOR_DATE='2026-01-01T00:00:00Z',
    GIT_COMMITTER_DATE='2026-01-01T00:00:00Z')
run(['git','init','-q','--object-format=sha1',str(repo)])
run(['git','-C',str(repo),'add','.'])
run(['git','-C',str(repo),'commit','-qm','fixture'],env=gitenv)
rev=run(['git','-C',str(repo),'rev-parse','HEAD']).decode().strip()
src=run(['git','-C',str(repo),'archive','--format=tar',rev]);sd=sha(src)
node=P.Path(shutil.which('node')).resolve()
npm=P.Path(shutil.which('npm')).resolve().parent.parent
base=root/'base';base.mkdir()
def copy(p,d):
    d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d)
copy(node,base/'bin/node')
shutil.copytree(npm,base/'npm',symlinks=True)
for line in run(['ldd',str(node)]).decode().splitlines():
    for tok in line.split():
        if tok.startswith('/') and P.Path(tok).is_file():
            copy(P.Path(tok),base/tok.lstrip('/'));break
(base/'dev').mkdir(); (base/'tmp').mkdir(); (base/'home').mkdir()
(base/'dev/null').touch()
rt={str(p.relative_to(base)):('link:'+os.readlink(p) if p.is_symlink() else digest(p))
    for p in sorted(base.rglob('*')) if p.is_file() or p.is_symlink()}
rh=sha(canon(rt))
rows={}
def build(name,path,mtime,dep,mode):
    fs=root/name;shutil.copytree(base,fs,symlinks=True)
    s=fs/path.lstrip('/');s.mkdir(parents=True)
    run(['tar','-xf','-','-C',str(s)],input=src)
    for p in s.iterdir():os.utime(p,(mtime,mtime))
    (fs/'input').mkdir();(fs/'input/dep.json').write_bytes(canon(dep))
    (fs/'out').mkdir()
    env={'PATH':'/bin','HOME':'/home','TMPDIR':'/tmp','LC_ALL':'C','TZ':'UTC',
         'MODE':mode,'npm_config_cache':'/tmp/npm-cache',
         'npm_config_update_notifier':'false','npm_config_audit':'false',
         'npm_config_fund':'false'}
    cmd=['/usr/bin/unshare','-Urn','/usr/sbin/chroot',str(fs),'/bin/node']
    run(cmd+[path+'/build.js'],env=env)
    run(cmd+['/npm/bin/npm-cli.js','pack',path,'--pack-destination','/out',
             '--ignore-scripts','--offline','--json'],env=env)
    art=fs/'out/x062-fixture-1.0.0.tgz';raw=art.read_bytes()
    m={'revision':rev,'source_archive_sha256':sd,'runtime_manifest_sha256':rh,
       'dependency_sha256':digest(fs/'input/dep.json'),'mode':mode,
       'recipe':'node build.js; npm pack --ignore-scripts --offline',
       'target':'linux/x86_64-node22'}
    with tarfile.open(fileobj=io.BytesIO(raw)) as tf:
        members={f.name:sha(tf.extractfile(f).read()) for f in tf.getmembers() if f.isfile()}
    rows[name]={'input':sha(canon(m)),'dep':m['dependency_sha256'],
                'artifact':sha(raw),'bytes':len(raw),'members':members,
                'mtime':mtime,'path':path,'mode':mode,'dep_value':dep}
    shutil.rmtree(fs)
    return rows[name]
a='/work/a';b='/different/b';t1=1767225600;t2=1790000000
d1={'version':'1.0.0','scale':2}
d2={'version':'2.0.0','scale':2}
d3={'version':'2.0.0','scale':3}
for case in [('A',a,t1,d1,'clean'),('B',b,t2,d1,'clean'),
             ('T1',a,t1,d1,'time'),('T2',a,t2,d1,'time'),
             ('P1',a,t1,d1,'path'),('P2',b,t1,d1,'path'),
             ('U',a,t1,d2,'clean'),('D',a,t1,d3,'clean')]:
    build(*case)
print(json.dumps({'revision':rev,'source_archive':sd,'runtime_hash':rh,
                  'runtime_items':len(rt),
                  'node':run([str(node),'--version']).decode().strip(),
                  'npm':run([str(node),str(npm/'bin/npm-cli.js'),'--version']).decode().strip(),
                  'rows':rows},indent=2))
```

위 코드는 실행 결과의 지문을 출력하고 임시 build filesystem을 지운다. 실제 제품 감사에서는 삭제하기 전에 source archive, 실제 manifest 원문, package artifact 및 build log를 write-once artifact store에 복사하여 보존할 필요가 있다. 이번 원래 .tgz 파일은 실행 드라이버가 지웠으므로 해당 바이트의 외부 다운로드는 not found. 전체 runtime의 상세 manifest 역시 지문과 항목 수만 저장했으며 원문이 외부에 공개된 것은 아니다. 재현할 때의 일치 여부는 실행자가 확인한다. 출처: 직접 실행 및 이 파일의 코드.

## 7. 우리 제품의 공개 증거 기반 재검증 설계

### 7.1 작은 회귀시험 라이브러리부터

[제안] 총론의 배포 승인 그래프에 실제 외부 자료 등록부를 추가한다. 데이터 수집은 원래 논문이나 프로젝트가 정한 라이선스에 따라 수행하며, 라이선스가 not found인 raw corpus는 일단 URL·checksum·접근 상태·허가 확인 기록만 남긴다. 소형 metadata를 먼저 검사한 후 실제 원본을 불러온다. 외부 fixture 실행은 전용 격리 환경에서만 한다.

```text
EvidenceSource@retrieved-digest
  -> snapshot -> dataset_manifest@sha256
  -> includes -> case@immutable_id
case -> original_artifact@digest
case -> source@revision
case -> expected_label@policy_version
case -> build_attempt@invocation_id
build_attempt -> observed_materials@digest
build_attempt -> generated_artifact@digest
case -> public_log_or_diff@digest
case -> verification_result@digest
verification_result -> uses_policy@digest
release_review -> references -> verification_result@digest
deployment -> observed_artifact@digest
```

원본 외부 artifact와 내부 synthetic mutation은 서로 다른 node이다. 같은 파일 이름이나 URL이 다른 내용을 반환하면 새 evidence version으로 저장하고 과거의 판정을 바꾸지 않는다. 현재 적용되는 정책을 새로 실행해 stale/unknown/invalid/mismatch를 구분한다. 근거: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://github.com/kpcyrd/rebuilderd ; https://docs.oss-rebuild.dev/development/ .

### 7.2 제품 대상 최소 사전등록 시험

| ID | 한 번에 바꾸는 것 | 양성/음성 및 기대 | 보존할 결과 |
|---|---|---|---|
| X01 | 동일 approved commit, 실제 모든 고정 입력, 두 신규 격리 환경 | 양성: 두 strict digest가 원래 후보와 동일 | 원래 후보, A/B digest, 실제 빌더 신원, 환경/로그 |
| X02 | wall-clock, source mtime, timezone 각각 교란 | 승인 recipe에서 원본 동일; 알려진 누출 fixture는 거절 | variation 값 및 시간 단위, 원본 diff |
| X03 | absolute path, locale, umask, 파일 순서 | 승인 recipe에서 동일; 누출 fixture 거절 | 환경 차이 및 diffoscope |
| X04 | 실제 dependency 버전/바이트를 의도적으로 교체 | 출력이 동일한 경우도 이전 승인으로는 거절 | old/new material digests, output digests |
| X05 | actual workflow 또는 build flags 변경 | 승인 input/recipe 변경 검출 | workflow SHA, policy result |
| X06 | 원래 provenance의 signed subject와 다른 배포 파일 | 음성: digest 불일치 거절 | 원본 signed envelope 및 변경 파일 |
| X07 | 미승인 signer/issuer, 유효 서명 뒤 payload 변조, 잘못된 inclusion proof | 음성: 모두 거절 | conformance fixture ID, 검증기 버전·출력 |
| X08 | schema valid unsigned/unbound builder, 기대값이 없는 dependency | 음성: fail-closed, unknown은 별도 | per-control roster |
| X09 | 원본 소스/로그/정책/외부 입력 기록 일부를 회수할 수 없게 함 | 음성: not recoverable, 기존 승인 자동 갱신 금지 | 근거 회수율, 누락 기록 |
| X10 | 배포 후 runtime model/CAD/FMU/board data 교체 | 기존 테스트 근거 stale, 실제 배포 지문 mismatch | runtime manifest 및 영향 시험 목록 |

출처: https://docs.oss-rebuild.dev/development/ ; https://salsa.debian.org/reproducible-builds/reprotest ; https://github.com/sigstore/sigstore-conformance ; https://github.com/slsa-framework/verifier ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://reproducible-builds.org/docs/definition/ .

중요한 것은 X04에서 단순 artifact digest check가 통과하더라도 input verifier가 실패해야 한다는 점이다. 제6절의 U가 이를 직접 보여 준다. X07–X08을 통과하지 못한 출처 증명 검증기는 출시 보증으로 인정하지 않는다. X02/X03의 설명되지 않은 차이를 단순 정규화나 같은 실행 결과로 숨기지 않는다.

### 7.3 적용 범위 및 selective revalidation

[제안] 물류 판에서 TS/JS 실행 bundle, 레시피, 판 데이터, 비용 ledger 계수, 시드 파일의 지문을 각각 관리한다. 공장·AMS에서 분석 코드, 피처/모델 입력과 시험 결과를 별도로 고정한다. 공통 물리 엔진에서 CAD·STEP, FMU, 외부 solver 버전·모델 계수와 실행 artifact를 제품 경계에 포함한다. 이는 프로젝트의 시스템 범위를 반영한 적용 제안이며, 현재 제품이 이 파일 구조를 이미 갖췄다는 관측은 아니다.

증거 재사용을 허용하는 변경 범위는 공개 자료가 아닌 제품의 실제 dependency closure를 기준으로 삼는다. 공개 벤치마크 시험 자체의 버전이나 policy/trust root가 바뀌었을 때도 기존 검증 결과에 대한 재판정이 필요하다. 기존 build가 동일하다고 시뮬레이터의 물리적 수치 정확성이 검증되는 것은 아니다. 증거 그래프의 경계 근거: https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/faq ; https://reproducible-builds.org/docs/definition/ .

예를 들어 이전 release에 대한 변화 Δ가 실제 입력 manifest의 특정 dependency digest 및 그 dependency를 소비하는 제품과 시험으로 전파되면, 해당 제품의 재빌드와 관련 시험을 다시 수행한다. 전파 관계의 누락/동적 입력이 발견되면 범위를 확대한다. 이전 승인에 붙은 digest가 그대로인 항목도 runtime input, 검사 정책 또는 신뢰 루트가 변경되면 그대로 승계할 수 없다.

## 8. 조사 한계와 미확인 항목

- 시드 문서 세 개와 SLSA 요구·검증 문서, 공개 연구기관 페이지, 공개 연구 데이터 레코드, 공식 도구 README를 일반 웹 검색으로 확인하였다. 기존 총론을 읽고 중복되는 연구 결과는 데이터 획득·검증 범위 중심으로 다뤘다.
- Nix 및 npm Zenodo의 개별 파일 라이선스는 Rights/API 응답을 확인할 수 없어 not found. Zenodo의 기록 열람 결과 일부는 검색 캐시였고 직접 재열람에서 429가 발생했다. 공개 데이터를 자유롭게 재배포할 수 있다고 가정하지 않았다.
- ICSE 2025 저자 PDF에서 OSF URL과 실험 방법을 확인했으나 OSF에 직접 접근할 수 없었다. screenshot 요청도 cache miss였다. 수치는 텍스트 원문 또는 공식 학회 메타데이터를 근거로만 사용했다. OSF 데이터의 용량과 라이선스는 not found.
- Reproducible Central의 현재 정확한 릴리스 수, Debian/Arch의 최신 전체 건수 및 raw data 라이선스, OSS Rebuild 전체 benchmark Count, SLSA verifier fixture 전체 개수, 공개 대회는 not found. 동적 dashboard의 오래된 스냅숏·공식 README 설명을 최신 완전 수치로 바꾸지 않았다.
- 모든 공개 데이터 아카이브, OSS Rebuild, Sigstore conformance suite, SLSA verifier의 실제 local end-to-end 실행은 미수행(not found). 이번 직접 실행은 npm pack fixture 8회에 한정된다. 같은 호스트와 toolchain을 사용했으며 완전히 독립된 신뢰 도메인을 입증하지 않는다.
- 제품 실제 approved revision, 실제 signed provenance, 실제 artifact bytes, deployment digest, 검토와 시험 기록, 독립 운영 환경의 빌드 결과: not found. 따라서 X062의 검증 방법 및 외부 자료 재사용 계획은 제안할 수 있지만 현재 운영 제품의 배포 일치 증명은 할 수 없다.
- 실제 artifact 및 runtime manifest의 원본 외부 보존은 소형 시험에서 하지 않았다. 재실행 코드, 원본·입력 digest, 파일별 digest와 관측 조건을 이 파일에 남겼다. 별도 artifact store를 쓰는 것이 다음 제품 검증에서의 필수 변경 사항이다.

## 9. 최종 권고 — 이번 시각이 우리 사례에 추가로 바꾸는 것

| 권고 ID | 우리 사례에서 바꿀 것 | 직접 근거 URL |
|---|---|---|
| X062-D01 | 재빌드 자료를 실제 유통 원본 대조와 같은 입력 교란시험으로 분리하고 각각 분모를 등록 | https://reproduce.debian.net/trixie.html ; https://giacomobenedetti.github.io/files/icse25.pdf |
| X062-D02 | buildinfo·snapshot·원본 artifact·actual material manifest를 함께 보존, 회수 실패를 unknown으로 처리 | https://reproduce.debian.net/ ; https://buildinfos.debian.net/ ; https://snapshot.debian.org/ ; https://zenodo.org/records/14736078 |
| X062-D03 | npm 레지스트리 원본/재빌드본과 역사 diff 데이터에서 회귀 표본을 채집 | https://zenodo.org/records/3698357 ; https://sanghani.cs.vt.edu/research/publications/2020/investigating-the-reproducibility-of-npm-packages.html |
| X062-D04 | 실패 원인 taxonomy에 버전·bug·원문·fix 및 미분류를 보존 | https://salsa.debian.org/reproducible-builds/reproducible-notes ; https://zenodo.org/records/14728623 |
| X062-D05 | OSS Rebuild Target과 attempt metadata 양식을 빌려 버전·artifact·target별 결과 및 시도 실패를 관리 | https://docs.oss-rebuild.dev/development/ ; https://github.com/google/oss-rebuild |
| X062-D06 | 공개 conformance 벡터와 프로젝트 정책 변형으로 unsigned/wrong builder/wrong subject/invalid proof를 필수 거절 시험에 포함 | https://github.com/sigstore/sigstore-conformance ; https://sigstore.github.io/sigstore-conformance/ ; https://github.com/slsa-framework/verifier |
| X062-D07 | 같은 revision을 두 격리 환경에서 빌드하되 시간·경로·dependency 교란 및 실제 artifact 원본 비교 실시; 버전만 바뀐 동일 출력도 거절 | https://salsa.debian.org/reproducible-builds/reprotest ; https://docs.npmjs.com/cli/v10/commands/npm-pack/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X062/webgpt-data.md |
| X062-D08 | 서명 전/후 artifact와 strict/normalized 차이를 별도 지문으로 보존 | https://f-droid.org/en/docs/Reproducible_Builds/ ; https://reproducible-builds.org/docs/definition/ ; https://diffoscope.org/ |
| X062-D09 | 독립 신뢰 도메인과 SLSA 요구를 별도 검증하며 rebuild success를 공급망 안전 전체로 해석하지 않음 | https://slsa.dev/spec/v1.2/faq ; https://slsa.dev/spec/v1.2/build-requirements ; https://github.com/nix-community/lila |
| X062-D10 | 정책/검증기/fixture digest를 고정하고 과거 의사결정 회수 및 재판정 지표를 별도 등록 | https://slsa.dev/spec/v1.2/build-provenance ; https://slsa.dev/spec/v1.2/verifying-artifacts ; https://github.com/slsa-framework/source-tool |
