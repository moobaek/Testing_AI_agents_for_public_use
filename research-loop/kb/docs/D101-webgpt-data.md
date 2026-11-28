---
id: D101-webgpt-data
question_id: D101
domain: development-management
source: webgpt-data
title: 유지보수 변경에서 다시 검토할 개발 단계 고르기
origin: platform_all/factory_automation_mvp_web/claude/vcca-two-modes-design-20261127.md — 기존 제품에 초기 개발 흐름을 반복 실행
---
# D101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# D101 연구보고서 — 공개 데이터 · 벤치마크 · 오픈소스로 검증하는 변경 후 선택적 재검증

- 조사일: 2026-11-29
- 조사 범위: 공개적으로 획득하거나 재실행할 수 있는 자료, 실험 코드, 정답 데이터, 부정 사례, 검증 도구, 연구 대회. 딥리서치 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/D101/webgpt.md (GitHub 플러그인으로 읽음, blob SHA 735cf73abac45b0afc6be9327f96ad02619cd8b4).
- 판정: **재사용 가능한 부분 벤치마크는 충분하다. 전체 개발 산출물의 무누락·검토 시간·결정 복원을 동시에 인증하는 단일 공개 정답지는 not found.**
- 구분: [확립] 수학적 정의, 공식 규격 또는 명시된 조건 아래 성립하는 성질; [실증] 논문·데이터에서 관측된 값; [실무] 공개 구현·데이터 사용법; [논쟁/한계] 불완전하거나 범위가 다른 근거; [제안] 우리 프로젝트에 맞게 설계한 실험·판정 규칙. 제안식은 논문에서 그대로 인용한 식이 아니다.
- 가정: 변경은 base와 candidate가 고정된 개발 사건이다. 실제 프로젝트 내부의 그래프 및 승인 규칙, 소스 보존 방식, 사용 언어와 검증 시간은 이번에 별도로 조사하지 않았다. 외부 공개 자료의 수치를 우리 프로젝트 실측값으로 전용하지 않는다.

## 0. 결론: 기존 조사와 이번 조사에서 달라진 것

선행 보고서는 이미 안전한 회귀 테스트 선택, Bazel, NASA 변경 평가, W3C PROV, SLSA, RecovAr, SEOSS, Defects4J, SWE-bench, TravisTorrent 및 Django 티켓 사례를 조사했다. 여기서는 같은 원론을 다시 전개하지 않고, 다음 네 개의 검증 층을 서로 독립적으로 구성한다.

| 층 | 우선 재사용 자료 | 실제로 검증할 대상 |
|---|---|---|
| 이종 산출물과 근거 변경 | SAFA-Artifacts / Dronology | 요구사항·설계·환경 전제·코드·인수시험이 연결된 두 버전에서 영향 경로 및 변경 설명을 검증 |
| 테스트 선택기 자체 | RTSCheck, NameRTS, CI RTS 재현 자료 | 선택기가 놓치는 영향, 회귀 검증 실행 비용, 언어별 의존성 오류 |
| 실행 증거 재현·노후화 | GitBug-Java, BugSwarm, Bears, flaky history | 실제 patch와 테스트 결과의 결합, 환경 복원, 실패와 불안정성 구분 |
| 결정 및 게시 근거 감사 | AIDev, MSR Mining Challenge, PROV test cases, in-toto, Software Heritage | 에이전트 PR의 원자료 연결, 형식적 provenance, 게시물의 입력 동일성, 원문 복원 |

가장 중요한 추가 발견은 SAFA이다. 요구사항·설계·코드·시험·전제의 두 버전과 위험 완화 주장 사이의 관계를 공개하므로, 개발 관리용 지식 그래프의 영향 전파를 시험하는 데 코드 중심 결함 데이터보다 직접적이다. 그러나 SAFA도 실제 사람의 작업시간을 측정하지 않았고, 알려진 위험 및 연결 중심의 제한된 평가이다. 출처: https://github.com/SAREC-Lab/SAFA-Artifacts ; https://doi.org/10.1109/ICSE.2019.00124 ; https://ankit.website/assets/publications/ICSE_19.pdf

또한 이번 조사에서는 GitBug-Java의 실제 JSON 레코드를 읽어 ConfigMe #363의 테스트 관측치 466→474→474개, 실패 0→7→0개를 직접 집계했다. 신규 회귀 테스트를 누락하지 않는 방법과 단순 CI 상태의 한계를 확인할 수 있다. 이는 저장된 데이터의 집계이지 우리 선택기를 실행한 성능 실험이 아니다. 출처: https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json ; https://github.com/AuthMe/ConfigMe/issues/363

## 1. (a) 무엇을 측정하는가 — 데이터 계약과 관측 단위

### 1.1 네 종류의 관측 단위

[제안] 같은 변경 사건 c에서 네 종류의 판단을 별도 테이블로 만든다. 원래 정답 자료마다 라벨의 의미가 다르므로 같은 숫자로 합치지 않는다.

| 테이블 | 관측 단위 | 정답 또는 관측값 | 공개 원자료의 예 |
|---|---|---|---|
| impact | (change_id, artifact_id, artifact_version) | 재검증 필요 / 불필요 / 미확인 | SAFA의 위험별 변경·연결, 독립 라벨링 |
| execution | (change_id, test_id, run_id, environment_digest) | pass/fail/error/skipped/미실행 | GitBug-Java, BugSwarm |
| freshness | (change_id, evidence_id, claim_scope) | 현재 사용 가능 / stale / unknown | PROV 적합성 시험과 in-toto 정상·변조 fixture의 확장 |
| recovery | (decision_id, source_id, source_version, audit_cutoff) | 근거가 실제 존재하고 결정 내용을 뒷받침하는가 | AIDev의 issue, PR, review, commit, timeline 원자료 |

원자료: https://github.com/SAREC-Lab/SAFA-Artifacts ; https://github.com/gitbugactions/gitbug-java ; https://www.bugswarm.org/docs/introduction/what-is-bugswarm/ ; https://www.w3.org/TR/prov-implementations/ ; https://github.com/in-toto/demo ; https://huggingface.co/datasets/hao-li/AIDev

관측 단위는 파일 수로 통일하지 않는다. 요구사항 ID, 시험 명세 ID, 실행 결과 ID, 승인 ID, 게시물 ID는 의미가 다르다. 파라미터화된 테스트는 클래스·메서드·파라미터 인스턴스 중 어떤 수준으로 평가하는지 고정한다. 예를 들어 GitBug-Java 사례에서는 classname과 name의 쌍을 테스트 관측 ID로 사용하고 SAFA에서는 위험·산출물의 논리 ID를 사용한다. 하나의 위험이 여러 변경의 영향을 받더라도 같은 변경 내 동일 산출물은 한 번만 센다. 이는 본 보고서의 평가 설계이다.

### 1.2 선택 시점 정보와 사후 정보의 분리

[제안] t_c를 후보 변경의 검토 시작 시각으로 고정한다. 후보 diff와 그 시각까지 존재하는 요구, 코드, 테스트, 기준 결과, 승인, 문서 및 그래프만 입력한다. 해당 변경의 이후 CI 결과나 사후 review, merge 여부, 나중에 추가된 test patch, 최종 결정 정답은 숨긴다. 후보 자체가 이미 변경한 테스트는 허용하되, 선택기 평가를 위해 별도로 주입한 오라클은 숨긴다. 역사적 PR을 연구할 때 공개된 최종 본문을 그대로 당시 본문으로 간주하지 않는다. AIDev는 여러 테이블의 시점이 다르고, 대형 patch나 일부 버전의 댓글 수집에 알려진 누락이 있다. 따라서 원문 시점을 확보하지 못하면 temporal-unknown으로 둔다. 출처: https://huggingface.co/datasets/hao-li/AIDev ; https://2026.msrconf.org/track/msr-2026-mining-challenge

| 자료 단계 | 사용 가능한 것 | 정답용으로 격리할 것 |
|---|---|---|
| 후보 선택 | base·candidate, 당시 graph, 변경 요청, 기존 결과 | 이후 실패, 새로운 오라클, 사후 리뷰 |
| 위험 분석 | 두 버전의 원시 산출물과 링크 | SAFA가 생성한 Delta Tree 및 연구자 answer set |
| 결정 복원 | 감사 시각까지의 원문과 버전 | 숨긴 결정 요약·사후 평가자 라벨 |
| 게시물 감사 | 원래 layout, 저장한 입력·출력 해시 및 서명 | 변조 여부와 의도적으로 삭제한 링크 정답 |

SAFA는 원시 JSON과 생성된 결과를 같은 공개 저장소에 제공하므로 실험 파일을 물리적으로 분리해야 한다. in-toto demo는 정상 및 변조 경로를 공개한다. 출처: https://github.com/SAREC-Lab/SAFA-Artifacts ; https://github.com/in-toto/demo

### 1.3 획득 manifest와 접근 권리

[제안] 모든 벤치마크마다 아래 필드를 기록한다.

~~~yaml
dataset_id: D101-DATA-XX
source_url: "https://..."
version_or_commit: "<immutable tag, commit or DOI version>"
downloaded_at_utc: "<time>"
content_sha256: "<hash of downloaded bytes>"
tool_version: "<tag or lockfile digest>"
license_dataset: "<verified or not found>"
license_tool: "<verified or not found>"
license_original_project: "<per project, verified or not found>"
observation_unit: "<artifact / test / PR / build>"
coverage_scope: "<what labels actually cover>"
selection_cutoff: "<timestamp>"
missing_fields: []
execution_status: "not_run"
~~~

공개 열람 가능과 자유로운 재배포 가능은 같은 뜻이 아니다. GitHub 저장소에 라이선스가 없으면 기본 저작권이 적용될 수 있고, AIDev도 원 저장소 권리를 보존한다고 명시한다. 자료 이용 전 원시 코드·패치·이슈 텍스트·컨테이너 이미지의 권리와 도구 라이선스를 별개로 확인한다. 출처: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository ; https://huggingface.co/datasets/hao-li/AIDev

## 2. (b) 공개 도구로 구성하는 영향 그래프·전이 의존·무효화 검증

### 2.1 그래프의 실행 가능한 정의

[제안] G=(V,E)에서 u→v는 u의 변경이 v에 대한 기존 판단을 의심하게 만들 수 있는 관계로 정한다. SAFA의 의존 방향과 실제 코드 도구의 그래프 방향은 수집 시 정규화한다. STARTS의 코드 타입 의존과 Dronology의 요구·설계·코드·시험 링크는 서로 다른 의미의 간선이다. 관련 자료: https://doi.org/10.1109/ASE.2017.8115710 ; https://github.com/SAREC-Lab/SAFA-Artifacts ; https://dronology.info/traceability/

$$
A_c=\operatorname{Reach}_{E_c}(C_c)\cap U_c,\quad
E_c=\operatorname{Normalize}(E_{\mathrm{base}}\cup E_{\mathrm{candidate}}).
$$

C_c: 변경된 원소 집합(내용, 버전, 연결, 입력 환경), U_c: 평가 대상 산출물 집합, E_c: 정규화한 영향 전달 간선, A_c: 도달 후보. 원소 수 단위는 논리 산출물 개수이다. Reach는 0개 이상 간선을 잇는 경로를 포함한다. 삭제된 원소도 이전 버전의 역의존 관계에서 시작하도록 tombstone을 둔다. 정적·동적 분석에서 불명확한 원소에 대한 fallback 집합 F_c를 만들고, 반드시 재검증해야 하는 집합 K_c를 합친다.

$$
S_c=(A_c\cup F_c\cup K_c)\cap U_c.
$$

이는 그래프 안에 존재하는 경로의 폐쇄를 계산하는 방식이지 누락된 현실의 의존성을 증명하는 방식이 아니다. 따라서 RTSCheck의 도구 오류 사례와 SAFA의 알려진 변화 사례로 검증하고, 링크 하나가 없거나 도구가 인식하지 못하는 종류의 입력이 변경되는 반례도 만든다. 출처: https://doi.org/10.1109/ICSE.2019.00056 ; https://github.com/EngineeringSoftware/rtscheck ; https://doi.org/10.1109/ICSE.2019.00124

### 2.2 STARTS와 NameRTS: 전이 선택기의 실행 대조군

Owolabi Legunsen, August Shi, Darko Marinov (2017, ASE), STARTS: STAtic Regression Test Selection, pp. 949–954. Java 타입 의존 그래프에서 변경된 타입으로 도달하는 테스트 클래스를 찾는 Maven 플러그인이다. 논문 예제에는 starts:diff, starts:impacted, starts:select, starts:starts, starts:clean이 있다. 체크섬 갱신 옵션을 구분해야 기준선 오염을 막을 수 있다. 원 논문: https://doi.org/10.1109/ASE.2017.8115710 ; https://mir.cs.illinois.edu/awshi2/publications/ASEDEMO2017.pdf

[실증] 저자 초록에 따르면 평균 테스트 선택률 35.2%, 전체 테스트 대비 종단간 실행시간 81.0%였다. 즉 선택률과 시간 절감률은 다르다(해당 평균 비율 기준 19.0% 절감). 분모는 비교한 전체 테스트 수와 전체 테스트 실행시간이며, 사람 검토 시간이 아니다. 프로젝트별 정확한 표본·분산 및 이번 조사에서 직접 확인한 별도 STARTS 도구 라이선스: not found. 원 논문: https://doi.org/10.1109/ASE.2017.8115710 ; https://oamonitor.ireland.openaire.eu/rpo/rcsi/search/publication?pid=10.1109%2Fase.2017.8115710 ; https://pldb.kirancodes.me/p/conf/kbse/LegunsenSM17

[실무] NameRTS 공개 재현 패키지는 Python 이름과 코드 원소의 이분 그래프에서 도달 가능성을 계산하며, commit hash dataset, affected-test ground_truth, 결과와 ablation, EkstaP 비교군, 실행 코드를 제공한다. 설치 파일은 Python 3.13, seaborn에 대해 3.12용 Conda 환경을 구분한다. 코드 Apache-2.0 표시는 조직 저장소 목록에서 확인했다. 논문 저자·최종 출판 venue 및 전체 정답 라벨 구축의 독립성, 정확한 레코드 수, 성능 범위: not found(이번 조사에서는 README와 공개 폴더를 확인했으나 논문 수치를 검증하지 않음). 출처: https://github.com/ZJU-CTAG/NameRTS ; https://github.com/ZJU-CTAG

~~~sh
git clone https://github.com/ZJU-CTAG/NameRTS.git
cd NameRTS
conda env create -f environment_313.yml
# build_env.md에 따라 대상 프로젝트별 환경을 구성하고 src/config.py를 설정
conda activate NameRTS313
python -m src.evaluate --approach namerts
python -m src.evaluate --approach ekstap
~~~

위 명령은 공개 README에 기초한 재현 계획이다. 실행하지 않았다. 기존 그래프가 Python이 아니거나 Java 타입과 다른 동적 관계를 사용하는 경우 해당 선택기를 제품 전체의 안전성 증명으로 사용하지 않는다. https://github.com/ZJU-CTAG/NameRTS

### 2.3 RTSCheck: 선택기를 검증하는 벤치마크

Chenguang Zhu, Owolabi Legunsen, August Shi, Milos Gligoric (2019, ICSE), A Framework for Checking Regression Test Selection Tools, pp. 430–441. 공개 MIT 저장소에는 AutoEP, DefectsEP, Dockerfile, INSTALL이 있다. 논문은 자동 생성 프로그램의 변경열(AutoEP), 실제 결함의 전후 버전(DefectsEP), 실제 프로젝트 변화열(EvoEP)을 제시한다. 공개 트리에서 EvoEP 구성 전체를 별도로 확인한 것은 아니므로 완전한 재현 범위는 not found. 소스: https://github.com/EngineeringSoftware/rtscheck ; https://doi.org/10.1109/ICSE.2019.00056 ; https://2019.icse-conferences.org/details/icse-2019-Technical-Papers/37/A-Framework-for-Checking-Regression-Test-Selection-Tools

[실증] Clover, Ekstazi, STARTS 세 도구에서 총 27개 오류가 발견되었다. 이는 발견된 도구 오류 개수이지 테스트 누락 27%, 변경 실패 27건 또는 일반 오류율이 아니다. 전체 생성 프로그램 수·각 도구의 총 실행 횟수 및 최신 릴리스에서 재현되는 오류 수: not found. 검증 대상은 선택기이지 대상 시스템의 전반적 안전성은 아니다. https://ieeexplore.ieee.org/abstract/document/8812073

[제안] RTSCheck의 세 가지 실험 재료를 그대로 구분해 D101의 selector-check를 구성한다.

| 시험 범주 | 고의 변경 | 기대하는 반례 검출 |
|---|---|---|
| 생성 그래프 | 길이 n의 의존 사슬, 분기, 합류, 순환, 링크 삭제 | 한 단계 탐색의 누락, 종료 실패, 잘못된 방향 |
| 실제 결함 | GitBug-Java의 pre/post와 검증 테스트 | 실패를 드러낼 테스트가 미선택인지 |
| 실제 진화 | SAFA의 두 스냅샷, AIDev의 PR revision | 승인 대상이 바뀌었는데 기존 증거를 승계하는지 |

정답은 알고리즘에서 역으로 생성하지 않는다. 생성 그래프의 정답은 설계 시 독립 규칙으로 고정하고 실제 데이터에서는 공개 오라클과 별도 사람 판정을 사용한다. 근거: https://github.com/EngineeringSoftware/rtscheck ; https://github.com/gitbugactions/gitbug-java ; https://github.com/SAREC-Lab/SAFA-Artifacts ; https://huggingface.co/datasets/hao-li/AIDev

### 2.4 근거 현재성과 결정 복원: 표준 시험 및 공급망 fixture

[확립/실무] W3C PROV-Constraints는 2013년 4월 30일 Recommendation, 편집자 James Cheney, Paolo Missier, Luc Moreau, 저자 Tom De Nies이다. 같은 날 Implementation Report는 280개 제약 시험 사례를 명시한다. 구현 비교에 사용할 수 있지만, 출처 내용이 사실인지 또는 어떤 결론을 뒷받침하는지까지 보증하지는 않는다. 시험 자료의 개별 배포 라이선스와 오래된 Mercurial 주소에서 전부 직접 다운로드 가능한지: not found. 소스: https://www.w3.org/TR/prov-constraints/ ; https://www.w3.org/TR/prov-implementations/ ; http://dvcs.w3.org/hg/prov/raw-file/default/testcases/process.html

[실무] ProvToolbox는 PROV 표현 생성·변환을 위한 공개 Java 도구와 여러 언어의 연계 기능을 제공한다. 코드는 https://github.com/lucmoreau/ProvToolbox 에서 획득할 수 있다. license.txt가 존재하나 이번 확인에서 정확한 라이선스 전문을 확인하지 못했으므로 라이선스: not found. 프로젝트별 도구 실행 비용 및 현재 모든 280개에 대한 합격률: not found. 표준 구조 검증과 외부 출처 의미 검증을 분리한다. https://github.com/lucmoreau/ProvToolbox ; https://www.w3.org/TR/prov-implementations/

[실무] in-toto Python 구현은 Apache-2.0이다. layout 서명, 만료, 허가된 functionary 및 link의 수와 서명, material/product 규칙, 검사 명령을 확인하는 도구다. 예상 명령과 실제 명령의 불일치는 API의 soft-verification에서 경고가 될 수 있으므로, 모든 경고를 자동 실패로 바꾼다고 가정하지 않는다. 소스: https://github.com/in-toto/in-toto ; https://github.com/in-toto/in-toto/blob/develop/LICENSE ; https://in-toto.readthedocs.io/en/latest/api.html ; https://in-toto.readthedocs.io/en/stable/command-line-tools/in-toto-verify.html

[실무] in-toto/demo는 Alice의 layout, Bob의 소스 버전 갱신, Carl의 tar 패키징과 검증 예제를 공개한다. 정상 실행과 입력이 변경된 실행의 예상 종료코드는 각각 0과 1로 제시된다. 데모 전체의 개별 라이선스: not found(도구의 Apache-2.0과 분리). 합성 공급망 하나와 세 역할이며 실제 PR·요구·사람 검토 이력 데이터가 아니다. https://github.com/in-toto/demo ; https://github.com/in-toto/demo/blob/main/README.md ; https://in-toto.io/docs/demo/

[제안] evidence e의 현재 사용 가능 판정을 다음과 같이 구현하고 fixture로 확인한다.

$$
\operatorname{current}(e,c)=
\begin{cases}
1 & \text{if all required input identities, procedure, scope, and policy match, and verified}\\
0 & \text{if a relevant mismatch or invalidation is demonstrated}\\
? & \text{if a necessary source or relationship is missing.}
\end{cases}
$$

여기서 입력 식별자는 불변 해시와 logical ID를 함께 포함한다. procedure는 테스트 또는 판정 절차, scope는 해당 주장의 적용 조건, policy는 승인 규칙과 권한이다. 값은 1/0/?의 상태이며 확률이 아니다. 완전한 입력 목록이 확인되지 않은 해시 일치만으로 1을 만들지 않는다. 실제 원문의 진위 및 주장의 의미는 독립 리뷰가 필요하다. W3C와 in-toto는 구조 및 입력 연결 검증의 근거이지 이 제안 전체의 경험적 검증은 아니다. 출처: https://www.w3.org/TR/prov-constraints/ ; https://in-toto.readthedocs.io/en/stable/command-line-tools/in-toto-verify.html

### 2.5 원자료 복원: Software Heritage

[실무] Software Heritage는 저장된 소프트웨어의 snapshot, release, revision, directory, content 및 코드 구간을 SWHID로 식별한다. 아카이브에 들어 있는 코드를 SWHID로 열거나 permalink에서 가져올 수 있고, core 식별자는 로컬에서도 계산할 수 있다. https://www.softwareheritage.org/software-heritage-faq/ ; https://www.softwareheritage.org/how-to-archive-reference-code/ ; https://docs.softwareheritage.org/devel/swh-web/uri-scheme-swhids.html

공식 문서가 제시하는 재사용 가능한 식별자 예:
https://archive.softwareheritage.org/swh:1:cnt:0ffd12d85cdec70c88e852fc3f5ea9fd342213cd

[한계] 해당 소스 식별자가 실제 이슈·리뷰·회의·테스트 기록까지 보존한다는 가정은 하지 않는다. D101에 필요한 모든 결정의 원출처가 아카이브에 들어 있는지와 실제 복원 성공률, 전체 아카이브 크기 및 전체 자료에 공통으로 적용되는 재배포 라이선스: not found. 원 코드의 라이선스를 보존하고 접근 가능성과 사용 허가를 구분한다. https://www.softwareheritage.org/software-heritage-faq/ ; https://docs.softwareheritage.org/user/deposit/explanations/deposit.html

[제안] 원 URL이 사라졌을 때 원본과 동일한 불변 식별자가 있는 저장본을 우선 이용하고, 내용·구간·버전이 확인되지 않으면 unknown이다. 결정 이유의 복원에는 실제 기록과 새 에이전트의 설명을 별도 필드로 유지한다.

## 3. (c) 데이터에서 확인되는 수치와 이전 가능성

### 3.1 정량 근거 — 서로 다른 분모

| 연구 또는 공개 자료 | 수치, 단위·분모 | 적용 범위 및 한계 | 원문 URL |
|---|---|---|---|
| Agrawal, Khoshmanesh, Vierhauser, Rahimi, Cleland-Huang, Lutz, 2019, ICSE (SAFA) | 산업 경험 참여자 10명, 참여자당 6개 위험; paired artifact view에서 잠재 문제 80.6% 발견, Delta View에서는 색으로 표시된 변화 모두를 인지했다고 저자가 보고 | 하나의 CPS, 시각적 변화 인지에 대한 실험. 독립 전체 위험 recall이나 사람·분 수치는 아님. 개별 과제 시간 미기록 | https://doi.org/10.1109/ICSE.2019.00124 ; https://ankit.website/assets/publications/ICSE_19.pdf |
| Legunsen, Shi, Marinov, 2017, ASE (STARTS) | 선택한 테스트 평균 35.2%, 종단간 실행시간 평균 81.0% (전체 실행=100%) | Java 정적 타입 의존; 문서·결정 검토는 범위 밖 | https://doi.org/10.1109/ASE.2017.8115710 ; https://pldb.kirancodes.me/p/conf/kbse/LegunsenSM17 |
| Zhu et al., 2019, ICSE (RTSCheck) | 세 RTS 도구에서 27개 오류 발견 | 오류 개수; 일반적인 누락 확률 not found | https://doi.org/10.1109/ICSE.2019.00056 |
| Shi, Zhao, Marinov, 2019, ISSRE | Travis 실제 build에서 RTS full-build 시간 76.0% (RetestAll 대비), 단순 차이 24.0% | 클라우드 CI 오버헤드 포함. 누락된 실패 테스트가 거의 모두 flaky였다는 해당 실험 관측; 다른 시스템의 보증 아님 | https://doi.org/10.1109/ISSRE.2019.00031 ; https://experts.illinois.edu/en/publications/understanding-and-improving-regression-test-selection-in-continuo/ |
| Shin, Ghosh, Vijayasarathy, 2022, Journal of Systems and Software 186, 111174 | Java 오픈소스 프로젝트 5개, RTS 4개; 종단간 시간 평균 40.49% 감소, 논문 초록의 fault detection ability 8.75% 감소 | HyRTS를 안전·정밀도 비교의 기준으로 사용. 8.75%는 초록 표현이며 정확한 절대 pp 해석 또는 변경당 실제 miss 수로 환산하지 않음 | https://doi.org/10.1016/j.jss.2021.111174 ; https://www.sciencedirect.com/science/article/pii/S0164121221002582 |
| Silva, Saavedra, Monperrus, 2024, MSR (GitBug-Java) | 199개 버그/55개 저장소; 후보 348개 중 offline 환경 341개 획득; offline·flaky 검증 후 228개, 수동 정제 후 199개 | 재현 가능 사례를 고른 자료, 무작위 일반 변경 표본이 아님 | https://arxiv.org/html/2402.02961 ; https://doi.org/10.1145/3643991.3644884 |
| Madeiral, Urli, Maia, Monperrus, 2019, SANER (Bears) | 최초 251개 버그/72개 프로젝트; 2023-09 README에 118개 | 생존율 118/251≈47.0% (서로 다른 시점의 목록 크기를 비교한 값); 일반 코드 노후화율 아님 | https://doi.org/10.1109/SANER.2019.8667991 ; https://github.com/bears-bugs/bears-benchmark |
| BugSwarm 공식 통계 페이지 | 반복 재현 3,835, 일부 재현 528, 미재현 22, 합계 4,385개 artifact (페이지 관측값) | 공식 재현율에 flaky도 포함, strict repeatability와 다름 | https://www.bugswarm.org/statistics/ |
| Durieux, Abreu, 2019, arXiv 비판적 재분석 | 초기 BugSwarm 3,091개 중 112개(3.6%)가 저자들의 APR/FL 조건에 적합 | 당시 특정 용도 필터; 모든 나머지가 CI 재현 실험에 무가치하다는 결론은 아님 | https://arxiv.org/abs/1905.09375 ; https://github.com/TQRG/BugSwarm |
| Li, Zhang, Hassan, 2026, arXiv 데이터 논문 (AIDev) | 932,791개 agent PR, 116,211개 저장소; 상세 subset 33,596개 PR/2,807개 저장소 | 특정 시점, 탐지된 에이전트 및 공개 PR 표본. 인간 검토시간 실측·영향 정답 아님 | https://arxiv.org/abs/2602.09185 ; https://2026.msrconf.org/track/msr-2026-mining-challenge |

[논쟁/한계] 위 19%, 24%, 40.49% 등은 서로 다른 연구 조건의 시간 감소량이며 하나의 신뢰구간이나 우리 시스템의 기대 범위로 통합할 수 없다. 8.75%의 fault detection 감소도 모든 산출물에 대한 false-negative rate가 아니다. 우리와 동일한 에이전트 보조 프로젝트의 검토 사람·분/변경, 산출물 전 유형 recall, stale 근거 오통과율, decision source exact-match: not found.

### 3.2 재현 가능성 수치의 분모 함정

BugSwarm 통계 정의를 그대로 적용하여 두 비율을 별도로 계산한다. 출처: https://www.bugswarm.org/statistics/

$$
r_{\mathrm{reported}}=\frac{3835+528}{3835+528+22}
=\frac{4363}{4385}\approx 99.50\%,
\quad
r_{\mathrm{strict}}=\frac{3835}{4385}\approx87.46\%.
$$

r_reported는 적어도 일부 재현된 artifact 비율, r_strict는 해당 평가 반복에서 매번 재현된 비율이다. 페이지의 표기 99%와 위 숫자의 계산은 반올림·표시 방식이 다를 수 있다. 단위는 artifact 비율이다. 테스트 한 개의 성공 확률이나 본 프로젝트 재현율이 아니다. 공식 사이트와 README의 재현율 표기가 다를 수 있으므로 다운로드한 release와 통계 캡처를 고정한다.

Bears의 목록 크기 변화 및 GitBug-Java 후보 탈락은 과거에 유효한 재현 패키지가 시간이 지난 뒤에도 재실행된다고 가정하면 안 된다는 사례다. 원인에는 사라진 의존성과 버전 문제가 포함된다. 출처: https://github.com/bears-bugs/bears-benchmark ; https://arxiv.org/html/2402.02961

[제안] 평가 시 실행불가 사례를 제외하더라도 별도의 실행불가율을 보고한다.

$$
q_{\mathrm{unavailable}}=\frac{N_{\mathrm{unavailable}}}{N_{\mathrm{attempted}}},
\qquad
q_{\mathrm{stable}}=\frac{N_{\mathrm{stable}}}{N_{\mathrm{attempted}}}.
$$

N은 사전에 등록된 실제 인스턴스 개수. 환경 오류, 외부 접근 실패, 반복 결과 불일치의 분류를 별도로 기록한다. 분모를 실행에 성공한 사례로만 줄이면 제품의 재현 가능성을 과장할 수 있다.

## 4. (d) 신규 공개 자료 목록 — 획득법, 권리, 규모, 유효 범위

### 4.1 SAFA-Artifacts — D101과 가장 가까운 공개 자료 (우선 P0)

- Ankit Agrawal, Seyedehzahra Khoshmanesh, Michael Vierhauser, Mona Rahimi, Jane Cleland-Huang, Robyn Lutz (2019, ICSE, 1222–1233), Leveraging Artifact Trees to Evolve and Reuse Safety Cases. https://doi.org/10.1109/ICSE.2019.00124
- 획득: git clone https://github.com/SAREC-Lab/SAFA-Artifacts.git ; 저장소의 V0-simplified.json, V1-simplified.json, Delta_gvFiles, DeltaTree_png, V0/V1 원시 Graphviz 파일, 위험별 markdown을 구분한다. 저장소 MIT 표시 확인. 원시 외부 소스의 개별 권리는 별도 확인. https://github.com/SAREC-Lab/SAFA-Artifacts
- 규모: 두 JSON 버전과 저장소에서 확인한 13개의 UAV-* 위험 문서; 원 논문은 위험 분석 13개 사례 및 사용자 연구 6개 위험을 보고한다. JSON의 고유 산출물 총수, 실제 로그 바이트 합계, 사람별 시간 원자료: not found. 공개 파일: https://github.com/SAREC-Lab/SAFA-Artifacts/blob/master/V0-simplified.json ; https://github.com/SAREC-Lab/SAFA-Artifacts/blob/master/V1-simplified.json ; https://ankit.website/assets/publications/ICSE_19.pdf
- 무엇을 검증하는가: 위험에 연결된 요구, 설계 정의, 코드, 인수시험, 환경 전제의 변화와 관계 변화. 이전 적합성 주장에 대한 suspect 경로와 설명을 생성하고, Delta Tree 및 연구자의 정답과 비교할 수 있다. https://github.com/SAREC-Lab/SAFA-Artifacts
- 무엇을 검증하지 못하는가: 독립 CI 전수 관측, 모든 산출물의 실제 수정 필요 여부, 실제 사람·분, 에이전트 결정 원문 복원. 논문의 사용자 실험은 think-aloud를 사용하여 각 위험 분석 시간을 기록하지 않았다. 위험 선택과 평가가 Dronology 한 프로젝트에 집중되며, 참여자의 시각적 표시 인지와 실제 모든 영향 식별을 혼동해서는 안 된다. https://ankit.website/assets/publications/ICSE_19.pdf
- 주의: 데이터 파일의 V0/V1과 논문 실험 내 V1/V2 표기가 서로 다르게 보일 수 있으므로 파일 내용 및 버전 대응을 확인한다. SAFA의 색·Delta Tree를 입력 특징과 정답 모두에 사용하면 순환 평가가 된다. 논문 원문 텍스트를 읽었으나 페이지 screenshot은 cache miss였고, 일부 위험 markdown 직접 접근도 실패하였다. 개별 위험 파일의 상세 라벨 확인: not found.

Dronology 원 데이터는 Cleland-Huang, Vierhauser, Bayley (2018, ICSE NIER)의 프로젝트이다. 2018-05-23 Dataset 01은 구성요소·요구사항·설계·task·code의 관계를 제공하고 개발자 명시 링크 및 Jira ID가 포함된 Git commit으로 연결한다. 2021-12-20 Dataset 02는 UAV 응급 대응 use case 자료이다. 사이트는 연구 활용과 인용을 안내하지만 첫 JSON의 별도 명시 라이선스 및 전체 개수는 not found. 당시 runtime executable 환경 미공개라고 안내한다. SAFA-Artifacts의 MIT 저장소와 원 데이터 전체의 라이선스를 동일시하지 않는다. 출처: https://dronology.info/datasets/ ; https://dronology.info/research/datasets/ ; https://github.com/SAREC-Lab/sUAS-UseCases/blob/SPLC-2020/README.md

### 4.2 GitBug-Java — 실제 변경과 테스트 결과의 공개 결합 (P0)

Silva, Saavedra, Monperrus (2024, MSR), GitBug-Java: A Reproducible Benchmark of Recent Java Bugs. 논문은 2023년의 55개 저장소에서 199개 버그를 선정했다. 후보별 Docker 환경 보존, 인터넷 없이 5회 동일 결과 확인, 사람이 refactoring/feature-only 등을 제외하는 정제를 적용했다. 특정 시점의 offline 재현은 영구 보증이 아니며 재현 가능한 사례에 대한 선택편향이 있다. https://doi.org/10.1145/3643991.3644884 ; https://arxiv.org/html/2402.02961

| 항목 | 확인 내용 |
|---|---|
| 도구 | MIT, https://github.com/gitbugactions/gitbug-java |
| 데이터 | 프로젝트별 JSON, issue 및 source/test/non-code patch, SHA, actions_runs. https://github.com/gitbugactions/gitbug-java/tree/main/data/bugs |
| 설치 용량 | README 기준 약 130 GB 다운로드, 풀면 약 240 GB(압축 파일 삭제 전); Docker 이미지 약 50 GiB, dependencies 약 80 GiB라는 설명을 함께 제공. https://github.com/gitbugactions/gitbug-java |
| 개별 환경 | 원 논문 평균 412.3 MiB/오프라인 환경. https://arxiv.org/html/2402.02961 |
| 조건 | Python 3.11 권장, Poetry, Docker v20 이상, 일부 GLIBC 버전 요구. https://github.com/gitbugactions/gitbug-java |
| 재사용 허가 | CLI MIT, 논문 arXiv HTML CC BY-SA 4.0 표기, 원시 프로젝트별 라이선스 별도. https://github.com/gitbugactions/gitbug-java ; https://arxiv.org/html/2402.02961 |
| 검증 가능 | SHA에 맞춘 테스트 실행 결과, 새 오라클의 효과, 잘못된 생략 검출, 독립 환경 보존 |
| 검증 불가 | 정식 요구사항 전부, 모든 검토 결정과 게시물의 원문, 영향 정답의 완전성, 리뷰 작업 시간: not found |

실행 명령(공개 README, 실제 이번 실행은 하지 않음):

~~~sh
git clone https://github.com/gitbugactions/gitbug-java.git
cd gitbug-java
poetry install --no-root
export PATH="$(pwd):$(pwd)/bin:$PATH"
gitbug-java setup
gitbug-java pids
gitbug-java bids
gitbug-java checkout BID WORK_DIR
gitbug-java run WORK_DIR
# 별도 작업 경로에서 동일 BID의 --fixed를 실행
~~~

출처: https://github.com/gitbugactions/gitbug-java

전체 환경을 먼저 받지 않고 JSON으로 메타데이터 선행 감사가 가능하다. 단, 환경을 실제로 검증하려면 archive의 해당 환경과 도구를 확보해야 한다. 초기 평가에서는 가장 큰 저장소 하나가 전체 표본의 큰 비중을 차지할 수 있으므로 프로젝트별 결과와 macro 평균을 별도로 보고한다(논문 표 1: traccar 81개, jsoup 29개, 전체 199개). https://arxiv.org/html/2402.02961

### 4.3 BugSwarm — CI 실패·성공 이력과 재현 인프라 (P1)

David A. Tomassi, Naji Dmeiri, Yichen Wang, Antara Bhowmick, Yen-Chuan Liu, Premkumar T. Devanbu, Bogdan Vasilescu, Cindy Rubio-González (2019, ICSE, 339–349). 최초 논문은 Java/Python fail-pass build pair 3,091개를 보고했다. 후속 GitHub Actions 재현 논문 Hao-Nan Zhu, Kevin Z. Guan, Robert M. Furth, Cindy Rubio-González (2023, ICSE-Companion), ActionsRemaker. 출처: https://doi.org/10.1109/ICSE.2019.00048 ; https://doi.org/10.1109/ICSE-Companion58688.2023.00015 ; https://github.com/BugSwarm/bugswarm

획득: https://www.bugswarm.org/dataset 및 CLI/REST API(저장소 README의 링크), 컨테이너 https://hub.docker.com/r/bugswarm/cached-images/tags ; miner/reproducer/cacher 코드 https://github.com/BugSwarm/bugswarm. 인프라 코드 BSD-3-Clause: https://github.com/BugSwarm/bugswarm/blob/master/LICENSE. 컨테이너 및 원시 프로젝트 코드 일괄 재배포 라이선스와 전체 고정 버전 크기: not found. 실제 실행은 외부 네트워크와 분리된 실험 환경에서 수행하고 이미지 digest를 기록한다.

검증 가능: 역사적 build 결과와 재생성 로그 비교, 반복 재현 상태, 변경된 소스/설정/시험 범위에 따른 재실행. 검증 불가: build pair가 모두 수정해야 하는 실제 프로그램 결함인지, 요구사항·결정·게시물 영향의 완전한 gold인지. 원래 CI 상태에는 build/tooling 문제도 포함될 수 있으므로 failure_reason을 분리한다. 출처: https://www.bugswarm.org/docs/introduction/what-is-bugswarm/ ; https://www.bugswarm.org/statistics/ ; https://arxiv.org/abs/1905.09375

독립 비판 재현 자료: Thomas Durieux, Rui Abreu (2019, arXiv), Critical Review of BugSwarm for Fault Localization and Program Repair. https://arxiv.org/abs/1905.09375 ; https://github.com/TQRG/BugSwarm. 초기 3,091개에서 APR/FL 조건을 만족한 것으로 분류한 112개, diff·로그·Docker manifest·분석 스크립트가 공개되어 있다. 이 별도 패키지 라이선스와 크기: not found. D101의 CI 현재성 감사에는 APR/FL 부적격 build도 연구 가치가 있지만, 각 라벨의 정의와 표본을 고정해야 한다.

### 4.4 Bears — 재현 증거의 노후화 자체를 검사 (P1)

Fernanda Madeiral, Simon Urli, Marcelo Maia, Martin Monperrus (2019, SANER). 최초 251개 버그/72개 Maven·Travis 프로젝트. 공개 도구 저장소 GPL-3.0. 획득: https://github.com/bears-bugs/bears-benchmark ; 논문 https://doi.org/10.1109/SANER.2019.8667991 ; 저자 공개본 https://arxiv.org/abs/1901.06024.

한 버그를 branch로 관리하며 buggy 소스, 실패 재현을 위한 test 변화, 수정된 소스, bears.json을 커밋으로 나눈다. README에서 Java 8을 기본 환경으로, 일부 17개 사례를 Java 11에서도 재현할 수 있다고 안내한다. 2023년 9월 유지 목록은 118개이다. 누락된 snapshot dependency와 버전 문제를 저자가 명시했다. 전체 이미지 크기, 모든 118개 현재 재실행 여부, 원 프로젝트별 권리 일괄표: not found. https://github.com/bears-bugs/bears-benchmark

~~~sh
git clone https://github.com/bears-bugs/bears-benchmark.git
cd bears-benchmark
python scripts/checkout_bug.py --bugId Bears-1
python scripts/run_tests_bug.py --bugId Bears-1
~~~

위는 공개 명령 예시이며 특정 Bears-1이 최신 목록에서 실행된다는 보장은 아니다. 시험 시작 전 scripts/data/bug_id_and_branch.json 목록과 Java/Maven 환경을 확인한다. 기존 2019 목록과 유지 목록을 각각 봉인하고, unavailable 사례를 별도의 stale/environment 라벨로 보관하는 실험을 권한다. https://github.com/bears-bugs/bears-benchmark

### 4.5 CI RTS 재현 로그와 flaky history (P1)

| 자료 | 획득·규모·권리 | 검증 가능 / 제약 |
|---|---|---|
| Shi, Zhao, Marinov (2019, ISSRE), Understanding and Improving Regression Test Selection in Continuous Integration | https://zenodo.org/records/3268234 ; 로그 a_logs.zip 약 1.2 GB, a_logs_shadow.zip 529.6 kB, RESULTS_filtered.csv 315.7 kB. 게시 메타데이터 저자는 Anonymous로 표시. 구체 라이선스 not found, 직접 재접속은 429. 논문 https://doi.org/10.1109/ISSRE.2019.00031 | 선택기/전체 실행의 CI 시간, 실제 실패 비교; 사람 검토 시간, 요구사항·결정 정답은 not found |
| Philipp Wendler, Stefan Winter (2024, FTW), Regression-Test History Data for Flaky Test-Research | https://zenodo.org/records/10639030 ; 534.2 MB tgz, Zenodo license Other (Open), 추가 설명 없음. 정식 권리 명확화 필요. 관련 논문 https://doi.org/10.1145/3643656.3643901 | Maven 연속 commit에서 30회 반복 실행을 통한 테스트별 결과 불일치, 일관된 실패, commit마다 다른 test universe. 선택기 오류와 flaky의 구분에 유용. 요구사항·검토 근거 없음 |

[실증] flaky history 자료의 표에는 프로젝트/module·commit 범위 조합별로 1~190개 테스트 및 16~474개 commit 등 서로 다른 범위가 있다. 예: Java-WebSocket 146개 테스트, 75 commit, 24개 flaky 테스트; spotify/helios (helios-testing) 43개 테스트, 474 commit. 테스트 ID는 클래스·메서드 조합이고 flaky는 같은 commit의 30회 실행 중 결과 종류가 둘 이상인 경우이다. 정확한 범위 및 개별 수치는 해당 공개 표 기준이며 프로젝트 수나 모든 테스트의 불안정 확률로 변환하지 않는다. 출처: https://zenodo.org/records/10639030

[제안] 동일한 코드·시험 버전에서 pass/fail이 바뀌면 우선 flaky/environment 의심 레코드를 만들고, 단일 실패를 곧바로 변경에 의한 영향 정답으로 삼지 않는다. 반복 판정 횟수는 사전 고정하되 30회가 모든 flakiness를 제거한다는 보장은 없다.

### 4.6 AIDev — 실제 에이전트의 변경과 검토 결정 원자료 (P0)

Hao Li, Haoxiang Zhang, Ahmed E. Hassan (2026, arXiv:2602.09185), AIDev: Studying AI Coding Agents on GitHub. 관련 연구 arXiv:2507.15003 (2025), The Rise of AI Teammates in Software Engineering (SE) 3.0. 저자·공개 원문: https://arxiv.org/abs/2602.09185 ; https://arxiv.org/abs/2507.15003

| 구분 | 공개 규모·접근 |
|---|---|
| 원 논문 cutoff 2025-08-01 | 932,791 agent PR, 116,211 repos, 72,189 developers; 상세 subset 33,596 PR/2,807 repos |
| 2026-03-31 cutoff v5 | 데이터 카드에 약 7.69M PR, 6 agents, 전체 파일 약 22.4 GB 및 모든 테이블 합계 약 31.46M 행 표시(동적 페이지 관측값, PR 수와 전체 행 수가 다름) |
| 배포 | https://huggingface.co/datasets/hao-li/AIDev ; https://github.com/SAILResearch/AI_Teammates_in_SE3 |
| 스키마 | https://huggingface.co/datasets/hao-li/AIDev/blob/main/data_table.md |
| 권리 | 카드 CC BY 4.0, 각 저장소/파일/patch 원 저작권·라이선스 유지. PII 재배포 및 외부 조인 시 연구 윤리 확인 |

출처: https://huggingface.co/datasets/hao-li/AIDev ; https://arxiv.org/abs/2602.09185 ; https://2026.msrconf.org/track/msr-2026-mining-challenge

버전 주의: 웹 도구에서 같은 가변 데이터 카드의 캐시 시점 차이로 초기 약 933k와 v5 약 7.69M이 모두 관측되었다. 이를 상충하는 하나의 통계로 결합하지 않고 tag와 cutoff를 고정한다. 카드에 v4/v3의 per-PR comments/reviews/review comments/commits가 30개로 잘리는 문제가 명시되고, v5에서 수정되었다고 설명한다. 대형 patch는 API가 제공하지 않을 수 있어 원 clone의 SHA diff가 필요하다. branch prefix·bot 계정·본문 footer 등을 이용한 agent 식별도 관측 대상에 포함되지 않는 에이전트 작업이 있을 수 있으므로 전수성의 별도 검증이 필요하다. https://huggingface.co/datasets/hao-li/AIDev ; https://2026.msrconf.org/track/msr-2026-mining-challenge

[제안] 최소한 all_pull_request, 관련 issue, PR commit, review, inline comment, timeline과 file-level patch를 PR ID 및 commit SHA로 연결한다. review state는 기록된 행위이지 이유의 gold가 아니다. 본문 수정 이력, CI raw logs, 전체 테스트 outcome, 게시 산출물, 실제 reviewer active minutes의 포괄적인 수집: not found. GitHub 기록으로 보충한 경우 join 성공률과 missing 원인을 기록한다.

~~~python
import pandas as pd
# tag는 실험 시작 시 확인하여 고정한다. 아래 v4는 과거 버전 예시다.
prs = pd.read_parquet("hf://datasets/hao-li/AIDev@v4/all_pull_request.parquet")
# 큰 테이블 전체가 아닌 repo_id, 시간, agent로 먼저 후보를 고른다.
# v4의 subresource truncation이 알려져 있으므로 v5와 검증하여 조인.
~~~

원자료 취득과 태그 사용 예시는 데이터 카드: https://huggingface.co/datasets/hao-li/AIDev

### 4.7 공개 연구 대회: MSR 2026 Mining Challenge

공식 MSR 2026 Mining Challenge는 AIDev의 원 논문 규모(932,791 PR, 상세 33,596 PR)를 사용하여 agent 작성 PR의 테스트, 검토, 품질 등을 연구하도록 했고, 공개 자료로 보강하는 BYOD를 허용한다. 코드·데이터 공개를 장려하며 수상 후보에는 보존된 공개 코드·데이터를 요구한다. 이는 동일 자료를 사용한 연구 비교 기회이지 D101에 대한 고정된 평가·리더보드·무누락 인증은 아니다. 출처: https://2026.msrconf.org/track/msr-2026-mining-challenge

관련 예: Dao Sy Duy Minh 등, 2026 MSR Mining Challenge, Early-Stage Prediction of Review Effort in AI-Generated Pull Requests. 공식 초록은 33,707개 PR에서 review/discussion volume으로 만든 상위 20% effort score를 예측해 temporal split AUC 0.957을 얻고, 상위 20% 선별이 전체 effort score의 69%를 포착했다고 보고한다. 이는 사람·분이 아닌 대리 지표이다. 실제 활동 시간과의 변환 계수, D101 영향 누락률, 이 논문의 별도 복제 패키지 권리 및 크기: not found. 출처: https://2026.msrconf.org/details/msr-2026-mining-challenge/49/Early-Stage-Prediction-of-Review-Effort-in-AI-Generated-Pull-Requests ; https://arxiv.org/abs/2601.00753

우리 과제에 요구사항·결정·출처·게시물의 stale 판정과 재검증 사람·분까지 직접 점수화하는 공개 대회: not found.

### 4.8 획득 및 실행 우선순위

| 순위 | 자료 | 최소 획득 단위 | 가장 중요한 제한 |
|---|---|---|---|
| P0 | SAFA | JSON 2개, 위험별 Delta gold 별도 보관 | 사람 검토시간 not found |
| P0 | RTSCheck | 저장소 및 고정된 생성·실제 진화 인스턴스 | Java 중심, 완전한 재현 상태 not found |
| P0 | GitBug-Java | 먼저 프로젝트 JSON, 그 다음 환경 | full setup 저장공간 부담, Java 결함만 |
| P0 | AIDev | 고정 태그와 작은 repo별 subset | 누락·버전·대리 검토 지표 |
| P0 | PROV/in-toto | 제약 시험과 정상/변조 fixture | 의미 정확성은 별개 |
| P1 | Bears/BugSwarm | 유지 목록 및 재현 이미지의 표본 | 노후화 및 failure 종류의 이질성 |
| P1 | CI RTS/flaky history | CSV부터, 이후 원 로그 | 실제 사람 시간과 전수 영향 라벨 없음 |
| P1 | NameRTS/STARTS | 재현 코드와 소규모 시험 프로젝트 | 특정 언어의 의존성 모델 |
| P1 | Software Heritage | 특정 원문 SWHID와 원 SHA | 소스 외 결정 증거 누락 |

각 자료의 원문과 라이선스는 위 각 절의 URL에 기록하였다. 라이선스 not found인 경우는 검토 후 재사용 범위를 정하고, 대규모 원시 자료를 D101 저장소에 복사하지 않는다.

## 5. 실제 공개 레코드 확인 — AuthMe/ConfigMe #363

### 5.1 변경 사건의 식별

이번 조사에서 GitBug-Java의 프로젝트 JSON을 웹으로 열고 GitHub 플러그인으로도 읽어서 첫 레코드를 집계했다. 읽은 blob SHA는 b9e1690220b9cce5a44ccd63a136587c66acdc09이다. 이는 데이터 파일의 blob이며 대상 제품의 commit SHA와 다르다. 이 사례는 기존 보고서의 Django 사례와 다른 신규 사례다.

| 필드 | 실제 데이터 |
|---|---|
| 요구/결함 원문 | AuthMe/ConfigMe #363, 루트 빈 경로와 다른 속성을 함께 설정하면 잘못된 YAML이 생성되는 문제 |
| 원본 | cab40d1c3c13c43455226d0324de62b288dab544 |
| 후보/수정 | 7bf10c51347958ead6d2d8d11e6077dbc35c980e (2023-08-27 UTC) |
| 구현 패치 | src/main/java/ch/jalu/configme/configurationdata/PropertyListBuilder.java |
| 시험 패치 | src/test/java/ch/jalu/configme/configurationdata/PropertyListBuilderTest.java |
| 기록된 전략 | PASS_PASS |
| 관련 결정 원문 | issue comment에 동작 호환성 변경 및 migration 안내 |
| 실제 사람 검토 시간 및 전체 게시물 승인 원문 | not found |

출처: https://github.com/AuthMe/ConfigMe/issues/363 ; https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json ; https://github.com/gitbugactions/gitbug-java/blob/main/data/bugs/AuthMe-ConfigMe.json

원 commit 웹 URL https://github.com/AuthMe/ConfigMe/commit/7bf10c51347958ead6d2d8d11e6077dbc35c980e 직접 페이지 접속은 cache miss였으므로 SHA와 diff를 벤치마크 JSON에서 확인했다. 원 ConfigMe 저장소에는 현재 MIT 표시가 있으나 해당 역사적 SHA의 LICENSE 전문은 이번 확인에서 읽지 않았으므로 과거 버전의 정확한 권리 판정은 not found. https://github.com/AuthMe?language=java

### 5.2 실제 테스트 관측 결과 (이번 조사에서 집계)

JSON의 actions_runs 3개 그룹의 첫 실행을 사용했다. 동일 classname/name 조합의 중복 수를 검사하고 그룹별 result를 집계했다. 자료의 test patch와 원 연구의 재현 절차를 참고하여 첫 그룹을 기존 테스트, 둘째를 수정 전 코드와 새 시험, 셋째를 수정 후 결과로 해석한다. 이 순서와 fixture는 실제 재실행에서 확인해야 한다. 아래는 기록된 결과의 계산이며 새 Maven 실행이 아니다.

| 기록 그룹 | 전체 고유 test ID | Passed | Skipped | Failure |
|---|---:|---:|---:|---:|
| 0 | 466 | 465 | 1 | 0 |
| 1 | 474 | 466 | 1 | 7 |
| 2 | 474 | 473 | 1 | 0 |

그룹 0→1에서 추가된 고유 ID는 8개, 제거 0개. 그룹 1의 7개 실패는 그룹 2에서 모두 pass이고, 7개 모두 그룹 0에 없던 시험 ID이다. PropertyListBuilderTest 클래스에 그룹 1의 12개 테스트가 존재하고 그 안에 7개 실패가 모두 포함된다. 6개는 shouldThrowForMalformedPropertyPath의 파라미터화 인스턴스, 1개는 shouldThrowForRootPathAndOtherProperty이다. 출처: https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json (해당 SHA 레코드의 actions_runs 및 test_patch 직접 집계).

핵심: 이전 실행의 통과 기록만 재사용하는 정책은 새로운 시험 자체의 존재를 모를 수 있다. 신규 시험을 강제 포함해야 하는 반례이다. 이 사례에서 build-level failed 플래그는 세 그룹의 첫 실행 모두 false이나, 그룹 1에는 시험 수준 Failure가 7개 기록된다. 즉 자료의 failed 필드와 테스트의 results를 다른 수준으로 보관해야 한다. 해당 필드의 정확한 구현 의미는 문서/코드에서 별도 확인해야 하며 단순히 CI pass라는 뜻으로 해석하지 않는다. https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json

### 5.3 재현용 집계 코드

다음 코드는 이번 GitHub 플러그인의 JavaScript 집계를 동일한 데이터에 대해 Python으로 재현하도록 작성한 것이다. Python 코드는 이번에 실행하지 않았으며 동일한 로직으로 작성하였다. 실제 벤치마크 checkout과 테스트 실행은 별도다.

~~~sh
curl -L https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json -o AuthMe-ConfigMe.json
git hash-object AuthMe-ConfigMe.json
# 이번 열람 blob SHA와 동일한지 확인: b9e1690220b9cce5a44ccd63a136587c66acdc09
~~~

~~~python
import json
from pathlib import Path

raw = Path("AuthMe-ConfigMe.json").read_text(encoding="utf-8")
try:
    records = json.loads(raw)
    if isinstance(records, dict):
        records = [records]
except json.JSONDecodeError:
    records = [json.loads(line) for line in raw.splitlines() if line.strip()]

b = next(r for r in records
         if r["commit_hash"] == "7bf10c51347958ead6d2d8d11e6077dbc35c980e")
def key(t):
    return t["classname"], t["name"]
def has(t, outcome):
    return any(r["result"] == outcome for r in t["results"])

groups = [g[0]["tests"] for g in b["actions_runs"]]
for i, g in enumerate(groups):
    print(i, len(g), len({key(t) for t in g}),
          *[sum(has(t, o) for t in g) for o in ("Passed","Skipped","Failure")])
old = {key(t) for t in groups[0]}
g1, g2 = groups[1:3]
p2 = {key(t) for t in g2 if has(t, "Passed")}
gold = {key(t) for t in g1 if has(t,"Failure")} & p2
direct_class = {key(t) for t in g1
                if t["classname"].endswith(".PropertyListBuilderTest")}
assert len(gold) == 7
print("new", len({key(t) for t in g1} - old))
print("gold_new", len(gold-old))
print("direct class", len(direct_class), "gold retained", len(gold & direct_class))
~~~

출처: https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json ; https://github.com/gitbugactions/gitbug-java

### 5.4 저장된 관측치에 대한 대리 비교 (실행 비용은 미측정)

G_test*를 위 7개 fail→pass 시험으로 정의할 때, 기록된 ID 집합에 대한 오프라인 교집합은 다음과 같다. 이것은 실제 전체 의미 영향 정답이 아니고, 일부 신규 회귀 오라클에 대한 데이터 계산이다.

| 대리 정책 | 선택 수 (474개 관측 ID 기준) | 관측 양성 포함 | 관측 양성 누락 | 해석 |
|---|---:|---:|---:|---|
| 전수 B0 | 474 | 7 | 0 | 관측 기준 전수 |
| 기존 ID만 B-old | 466 | 0 | 7 | 신규 시험을 전부 놓치는 의도적 반례 |
| 변경 시험 클래스 B-class | 12 | 7 | 0 | 이 사례의 클래스가 candidate에 드러나 있을 때만 가능한 결과 |

B-class의 선택 수 12/474≈2.53%, B-old의 선택 수 466/474≈98.31%. 비교의 분모는 기록된 테스트 ID 수이며 실제 실행시간, 비용, 전체 산출물 recall이 아니다. test class 선택 결과가 좋아도 다른 테스트가 의미상 영향을 받았는지 모른다. 이 작은 사례에 맞추어 규칙을 조정했는지와 독립적인 성능 판정은 구분한다. 직접 집계 원자료: https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json

## 6. (e) 재현 가능한 비교 실험 — 공개 데이터로 검증한 뒤 실제 제품에 적용

### 6.1 시험 팔과 사전 등록

[제안] 본 조사에서 가장 적합하다고 판단한 공개 벤치마크를 층별로 사용한다. 실제 운영 방법은 무엇인지 not found이므로 B-prod를 독립 대조군으로 등록하되, 임의로 기존 규칙을 가정하지 않는다.

| 팔 | 방법 | 적격 입력 |
|---|---|---|
| B0 | 전수 재검증, 전체 시험·모든 적격 문서·근거를 확인 | 고정 U_c |
| B1 | 변경 파일·직접 링크 + 신규 시험 의무 | 같은 후보와 직접 의존성 |
| B-prod | 현 운영 방법 그대로 | 기존 운용 규칙 봉인 |
| P1 | typed graph 역의존 전이 폐쇄 + unknown fallback | 동일 후보, base/candidate의 허용 그래프 |
| P2 | P1에 검증된 계약·입력 동등성 가지치기 | P1과 동일, 독립 검증된 동등성 정보만 |
| Oracle | 전수 실행 결과 및 독립 이중 평가 | 정답용 자료만, 선택기에 제공 금지 |

P1과 P2를 함께 채택하지 않는다. RTSCheck의 발견 사례처럼 선택기 자체가 오류를 낼 수 있기 때문에 검증이 먼저다. 출처: https://doi.org/10.1109/ICSE.2019.00056 ; https://github.com/EngineeringSoftware/rtscheck

### 6.2 공개 자료별 독립 정답 및 holdout

| 층 | 개발/교정 | 독립 보류 |
|---|---|---|
| 그래프 | 생성 그래프의 사슬/분기/삭제/순환 및 SAFA 일부 위험 | SAFA의 위험 하나를 사전 제외한 뒤, 다른 위험과 공유하는 노드 및 동일 프로젝트 특성을 기록. 전체 프로젝트 독립은 별도 내부 사례 필요 |
| 테스트 | GitBug-Java의 일부 저장소 및 RTSCheck 생성·실제 결함 | AuthMe/ConfigMe 전 저장소를 보류 후보로 지정하고, #363을 명시적 실행 예로 활용. 이번 보고서에서 이미 레코드를 열었으므로 이 사례는 설명용이며 블라인드 통계적 holdout이라고 주장하지 않음 |
| 근거 감사 | PROV 형식 fixture 일부, in-toto demo 정상·변조 | 독립 평가자가 새 hash mismatch, 만료, missing link, 바뀐 claim scope 사례를 생성하여 숨김 |
| 결정 복원 | AIDev의 과거 날짜 구간과 일부 저장소 | 고정된 뒤쪽 날짜 구간의 미사용 저장소 PR. 숨긴 결정 요약 및 원문 source ID를 평가자가 준비 |
| 실무 검토 시간 | 공개 SAFA 형식 기반 파일럿 | 아직 도구 개발에 사용하지 않은 내부 변경군, 현행 방법 대조 |

원자료 근거: https://github.com/SAREC-Lab/SAFA-Artifacts ; https://github.com/gitbugactions/gitbug-java ; https://github.com/EngineeringSoftware/rtscheck ; https://github.com/in-toto/demo ; https://www.w3.org/TR/prov-implementations/ ; https://huggingface.co/datasets/hao-li/AIDev

[제안] 진짜 confirmatory holdout은 평가자가 선택기 개발 전에 저장소 slug 집합을 봉인하고, 예를 들어 정규화된 slug의 SHA256 첫 8 hex를 정수로 읽어 mod 5=0인 저장소를 holdout으로 예약한다. 나머지만 개발에 사용한다. 사후 결과를 본 뒤 split을 바꾸지 않는다. AIDev는 repository-disjoint와 time-disjoint 검증을 따로 보고한다. 이미 공개된 데이터는 학습 모델의 오염 가능성을 배제할 수 없다. 모델의 학습 자료 포함 여부: not found. 따라서 에이전트 평가에는 새 내부 변경의 독립 보류가 필요하다. 공개 데이터 split은 해당 benchmark의 비교 가능성을 위한 것이지 모델 훈련 누출 방지의 보증은 아니다.

Gold는 독립 평가자가 전수 검토하여 다음 라벨을 만든다.

- required: 해당 산출물에 대해 기존 판단을 자동 승계할 수 없어 재검증을 요구함.
- not-required: 사전 정의 계약과 관측 범위에서 재검증 생략이 정당화됨.
- uncertain: 독립 판단·자료가 부족함.
- observed-failure: 동일 환경의 비교 실행에서 변경 관련 실패가 실제 확인됨(별도의 양성 부분집합).
- missing: 데이터 접근이나 재현 실패로 라벨을 부여할 수 없음.

두 평가자 간 차이는 원자료를 보면서 adjudication하고, 원래 라벨과 변경 이유를 남긴다. 변경된 파일 집합과 미래 수정 파일 집합을 그대로 전체 gold로 사용하지 않는다. SAFA와 GitBug-Java의 원 연구도 연구자 분석·정제 절차를 사용하지만 이 D101 라벨 규칙은 별도 제안이다. https://ankit.website/assets/publications/ICSE_19.pdf ; https://arxiv.org/html/2402.02961

### 6.3 핵심 성능: 변경당 영향 산출물 누락

[제안식] U_c: 적격 산출물 집합, I_c*: 독립 확인된 재검증 필요 집합, S_c: 선택 집합. 모두 ID 개수의 집합이다.

$$
FN_c=|I_c^*\setminus S_c|,\qquad
TP_c=|I_c^*\cap S_c|,\qquad
FP_c=|S_c\setminus I_c^*|.
$$

FP는 I_c*와 negative가 완전하게 판정된 부분에 대해서만 계산한다. 미확인 집합 Q_c는 FP 또는 TN으로 세지 않는다.

$$
R_{\mathrm{micro}}=\frac{\sum_c TP_c}{\sum_c |I_c^*|},\quad
R_{\mathrm{macro}}=\frac{1}{|\{c:|I_c^*|>0\}|}
\sum_{c:|I_c^*|>0}\frac{TP_c}{|I_c^*|},\quad
M=\frac{1}{N}\sum_c FN_c.
$$

R은 무차원 recall, M은 개/변경, N은 변경 사건 개수. 분모가 0이면 NA. 테스트의 fail→pass 양성 recall과 산출물 전체 recall을 섞지 않는다.

$$
q_{\mathrm{unknown}}=\frac{\sum_c|Q_c|}{\sum_c|U_c|},
\quad
r_{\mathrm{selected}}=\frac{\sum_c|S_c|}{\sum_c|U_c|}.
$$

unknown 비율은 품질 및 데이터 불완전성을 표시하며, 미확인 케이스가 많아지는 방법을 성능 개선으로 평가하지 않는다. 이 지표들은 D101 정의이며 실제 수치 근거는 별도 평가에서 수집한다. RTSCheck와 RTS 시간 실험이 시험 선택 및 누락의 비교 구조를 뒷받침한다. https://doi.org/10.1109/ICSE.2019.00056 ; https://doi.org/10.1109/ISSRE.2019.00031

### 6.4 사람·분/변경과 계산 시간을 구분

[제안] reviewer r의 특정 변경에 대한 활동 구간 j의 실제 시작과 끝을 기록하고, 한 사람의 겹치는 구간을 합집합으로 정리한다. 자동 수집·선별 계산시간은 기계 비용으로 별도 기록하고 그 결과를 사람이 기다리며 확인한 실제 활동만 사람 시간에 넣는다.

$$
H_{m,c}=\sum_{r}\mu\left(\bigcup_j[t^{start}_{m,c,r,j},t^{end}_{m,c,r,j}]\right)/60
$$

시간 변수 단위 초, μ는 구간 길이(초), H 단위 사람·분/변경, m은 방법 팔이다. 여러 reviewer의 시간을 합친다. PR 생성부터 merge까지의 경과시간 L은 별도이며, 밤·대기·queue가 포함될 수 있어 H의 정답이 아니다.

$$
\Delta H_c=H_{P,c}-H_{B,c},\quad
\Delta FN_c=FN_{P,c}-FN_{B,c},\quad
s_H=1-\frac{\sum_c H_{P,c}}{\sum_c H_{B,c}}.
$$

음수 ΔH는 절감, 음수 ΔFN은 누락 감소, s_H는 상대 절감율. 분모 0이면 NA. 변화 그래프 유지·오류 확인·사람 승인 시간도 H에 기록한다. 단순 CI 시간이나 review/discussion volume에서 H를 환산하지 않는다. SAFA 원 연구는 개별 위험의 실제 시간을 기록하지 않았고 AIDev Mining Challenge의 effort는 대리 지표를 사용했다. 출처: https://ankit.website/assets/publications/ICSE_19.pdf ; https://2026.msrconf.org/details/msr-2026-mining-challenge/49/Early-Stage-Prediction-of-Review-Effort-in-AI-Generated-Pull-Requests

[제안] 리뷰어에게 동일 변경을 기억한 상태로 두 방법을 연속 적용시키면 학습 효과가 생길 수 있다. 교차 배치, 서로 다른 리뷰어, 변경군·복잡도별 균형, 비교 팔의 순서 무작위화를 사전등록한다. SAFA의 두 그룹 교차 배치 설계가 참고된다. https://ankit.website/assets/publications/ICSE_19.pdf

### 6.5 근거 현재성·결정 복원 평가

[제안식] 독립 정답에서 부적격인 근거 집합 E_c^- 중 selector가 현재 사용 가능으로 통과시킨 수를 측정한다.

$$
F_{\mathrm{stale}}=\frac{\sum_c |\{e\in E_c^-:\widehat{\operatorname{current}}(e,c)=1\}|}{\sum_c|E_c^-|}.
$$

unknown으로 보류하는 경우 자동 승인 오류는 아니지만, 별도 unknown과 사람 검토 비용을 센다. 분모는 실제로 stale 또는 현재 적용 불가라고 확인된 evidence-claim 쌍이다.

결정 복원은 d에 대한 실제 원출처 버전·구간 집합 J_d*와 검색/복원 결과 \hat J_d를 비교한다.

$$
P_{\mathrm{src}}=\frac{\sum_d|\hat J_d\cap J_d^*|}{\sum_d|\hat J_d|},\quad
R_{\mathrm{src}}=\frac{\sum_d|\hat J_d\cap J_d^*|}{\sum_d|J_d^*|}.
$$

원문 hash·source locator 및 해당 판단을 뒷받침하는 구간이 일치해야 한다. 링크만 같고 내용이 바뀌었다면 일치로 세지 않는다. J_d*는 독립적으로 확보된 출처 집합이며 완전하지 않다면 미확인 별도 보고. 원문이 뒷받침하지 않는 내용을 확정한 결정의 수, 숨긴 결정과 일치하는 이유 요약, 근거 없는 생성 비율을 별도 계측한다. PROV test cases는 구조의 consistency, in-toto는 선언된 입력·출력 연쇄, AIDev는 실제 원문, Software Heritage는 코드 원본 식별을 제공한다. https://www.w3.org/TR/prov-implementations/ ; https://github.com/in-toto/demo ; https://huggingface.co/datasets/hao-li/AIDev ; https://www.softwareheritage.org/software-heritage-faq/

### 6.6 수행 순서와 반증

1. 데이터 manifest, 라이선스, sha, tool version, 실행 환경을 봉인한다. 선정 불가 및 재현 불가 사례도 원장에 둔다.
2. 평가자가 gold를 만들고 선택기에는 사후 결과를 제공하지 않는다.
3. B0/B1/B-prod/P1/P2에 동일 후보 및 기준선을 제공한다. 캐시·환경을 분리한다.
4. 전수 실행과 별도 반복 실행으로 test outcome 및 flaky 여부를 확인한다. Graph/path 결과를 별도로 평가한다.
5. 사람이 같은 검토 계약으로 판정하고 활동시간을 기록한다. 숨긴 결정 복원 평가도 수행한다.
6. 변경별 paired 차이, 중요도별 FN, unknown, 실행불가 및 데이터 누락을 공개한다. 프로젝트·시간 블록 단위 재표집을 사전등록한다.
7. 보류 자료에서 재평가한다. 동일 프로젝트의 많은 유사 버그를 독립 표본이라고 간주하지 않는다.

근거: RTSCheck의 자동·결함·진화 프로그램, CI RTS 실제 build 로그, SAFA의 대조 사용자 연구, GitBug-Java의 offline 반복 및 수동 정제, AIDev의 시간·PR 원자료를 결합한 제안. https://doi.org/10.1109/ICSE.2019.00056 ; https://zenodo.org/records/3268234 ; https://doi.org/10.1109/ICSE.2019.00124 ; https://arxiv.org/html/2402.02961 ; https://huggingface.co/datasets/hao-li/AIDev

| 무효화 또는 보류 조건 | 판정 |
|---|---|
| 필수 산출물의 확인된 영향이 한 건이라도 누락되어 정상/현재로 승계됨 | 무누락 안전성 주장 기각, 원인 수정 및 전수 fallback |
| 누락이 직접 링크나 graph coverage의 누락으로 생김 | 그래프 완전성 주장을 기각; 의미 관계와 scope 보완 |
| old test 결과를 재사용하면서 신규 테스트를 실행하지 않음 | 신규 오라클 강제 포함 규칙 위반 |
| 결과 동일이라고 가지치기했으나 전수 시험이나 독립 검토에서 다른 판정이 확인됨 | P2 조기 생략 규칙 기각 |
| 해시·서명은 맞지만 원자료가 새 claim을 지지하지 않음 | 의미 검증 실패, 현재성 오통과 |
| 검토 시간 절감이 자료 유지·선별·재검토 비용 포함 후 사라짐 | 효율 우월성 미입증 |
| 사람 검토시간 미수집, gold 불충분, 환경 미복원 | 성능 not found/unknown, 성공으로 계산 금지 |

임의의 수치 문턱이나 허용 누락률을 제품에 강제하지 않는다. 필수 산출물 누락 0이라는 보수적 주장과 나머지 허용 오차·시간 이득의 실무 기준은 프로젝트 소유자가 사전에 승인해야 한다.

## 7. 이번 자료가 실제로 입증하는 것과 아직 입증하지 못하는 것

| 근거 수준 | 결론 |
|---|---|
| [확립] | 유한 그래프의 도달 가능성은 계산할 수 있지만 발견되지 않은 의존성에는 적용할 수 없다. PROV는 형식적 제약 시험 자료를 제공하고 in-toto는 선언된 공급망의 검증 수단을 제공한다. https://www.w3.org/TR/prov-implementations/ ; https://in-toto.readthedocs.io/en/stable/command-line-tools/in-toto-verify.html |
| [실증] | 제한된 도메인에서 RTS 실행시간 감소 및 SAFA의 변화 인지 개선이 관측되었다. 반대로 RTS 도구 오류, fault detection 저하, 벤치마크 노후화도 실제 보고되었다. https://doi.org/10.1109/ISSRE.2019.00031 ; https://doi.org/10.1109/ICSE.2019.00124 ; https://doi.org/10.1109/ICSE.2019.00056 ; https://doi.org/10.1016/j.jss.2021.111174 ; https://github.com/bears-bugs/bears-benchmark |
| [실무] | 공개 데이터의 버전·해시를 고정하고 실제 결과와 검토 기록을 별도 수집하는 구현 경로가 존재한다. https://github.com/gitbugactions/gitbug-java ; https://huggingface.co/datasets/hao-li/AIDev ; https://www.softwareheritage.org/how-to-archive-reference-code/ |
| [논쟁/한계] | CI 성공·테스트 선택율·review volume을 의미 영향 정답이나 사람·분으로 취급할 수 없다. BugSwarm의 용도별 적격성 비판과 AIDev의 effort proxy가 이를 특히 잘 보여준다. https://arxiv.org/abs/1905.09375 ; https://2026.msrconf.org/details/msr-2026-mining-challenge/49/Early-Stage-Prediction-of-Review-Effort-in-AI-Generated-Pull-Requests |
| [미확립] | D101 전체 산출물 대상 선택적 재검증의 실제 안전성·사람 검토시간 이득·장기 결정 복원율은 not found. 내부 변경의 독립 평가가 필요하다. |

### 조사 수행 내역 및 제한

선행 webgpt.md를 GitHub로 확인했고, 새 논문·공개 연구 저장소·Zenodo 자료·Hugging Face 데이터 카드·학회 challenge·공식 표준 및 도구 문서를 일반 웹 검색으로 확인했다. 공개 PDF의 텍스트 확인과 SAFA screenshot 시도를 하였으나 해당 screenshot은 cache miss였다. 일부 GitHub의 원 commit/위험 markdown 직접 접속, RTSCheck INSTALL, Zenodo 라이선스 재확인은 실패했다. 공개 파일/저자 기관/출판 원문으로 확인 가능한 내용만 사용했다. STARTS, ProvToolbox 및 일부 fixture/원시 데이터의 개별 라이선스·전체 크기 등 확인하지 못한 항목은 not found로 표시했다.

GitBug-Java ConfigMe JSON의 실제 테스트 ID 및 실패 수는 GitHub 플러그인에서 읽어 집계했다. 전체 데이터 다운로드, 실제 Maven/Docker 재실행, RTSCheck/NameRTS/in-toto/PROV 실행, SAFA gold 완전 비교, 인간 리뷰 실험, 독립 블라인드 holdout 실험은 수행하지 않았다. 이에 대한 성능은 not found이다. ConfigMe는 신규 공개 사례로 조사자가 직접 열어 본 설명용 사례이며 보류 실험의 독립성은 이후 봉인으로 확보해야 한다. 임의 설계 결정은 네 층으로 평가를 나눈 것, 변경·산출물·시험 ID 기준, unknown fallback, 비교 팔, repository/time holdout 제안이다. 해당 내부 시스템의 기존 스키마와 성능을 확인한 것으로 오해하지 않는다.

## 8. 최종 권고 — 공개 데이터 시각이 우리 사례에 바꾸는 것

| 우리 사례에서 바꾸는 점 | 직접 뒷받침하는 공개 출처 URL |
|---|---|
| 코드 테스트만 먼저 검증하지 말고 요구·설계·환경 전제·인수시험의 두 버전이 있는 SAFA를 첫 이종 산출물 벤치마크로 채택 | https://github.com/SAREC-Lab/SAFA-Artifacts ; https://doi.org/10.1109/ICSE.2019.00124 |
| 제품뿐 아니라 영향 선택기 자체를 생성 그래프/실제 결함/실제 진화 세 층에서 시험 | https://github.com/EngineeringSoftware/rtscheck ; https://doi.org/10.1109/ICSE.2019.00056 |
| 전이 의존성 탐색은 실제 실행 가능한 정적·동적 선택기와 비교하고 특정 언어의 결과를 전 제품에 일반화하지 않음 | https://doi.org/10.1109/ASE.2017.8115710 ; https://github.com/ZJU-CTAG/NameRTS |
| 신규 테스트 강제 포함, build status와 개별 test outcome 분리; ConfigMe의 7개 fail→pass로 최소 반례 확인 | https://raw.githubusercontent.com/gitbugactions/gitbug-java/main/data/bugs/AuthMe-ConfigMe.json ; https://github.com/AuthMe/ConfigMe/issues/363 |
| 재현 패키지에도 독립 current/unknown 상태, 의존 환경 digest, 반복 재현 상태를 부여 | https://github.com/bears-bugs/bears-benchmark ; https://www.bugswarm.org/statistics/ ; https://arxiv.org/html/2402.02961 |
| 실패·flaky·환경 오류의 정답을 분리, 실패 선택률과 전체 영향 recall을 혼동하지 않음 | https://zenodo.org/records/10639030 ; https://zenodo.org/records/3268234 ; https://arxiv.org/abs/1905.09375 |
| 결정 복원 평가의 공개 원자료로 AIDev의 versioned PR/issue/review/patch를 사용하고 누락 및 사후 정보 유입을 감사 | https://huggingface.co/datasets/hao-li/AIDev ; https://arxiv.org/abs/2602.09185 ; https://2026.msrconf.org/track/msr-2026-mining-challenge |
| PROV 280개 제약 시험, in-toto 정상/변조 예제를 활용해 형식·현재성·게시물의 부정 테스트를 별도로 수행 | https://www.w3.org/TR/prov-implementations/ ; https://github.com/in-toto/demo ; https://in-toto.readthedocs.io/en/latest/api.html |
| 원 URL과 불변 원문을 병기하되 코드 식별자만으로 결정 이유까지 복원했다고 주장하지 않음 | https://www.softwareheritage.org/software-heritage-faq/ ; https://docs.softwareheritage.org/devel/swh-web/uri-scheme-swhids.html |
| 누락 수와 실제 사람·분/변경을 내부의 독립 보류 실험으로 직접 측정하고 전수 대비 paired 결과를 공개 | https://ankit.website/assets/publications/ICSE_19.pdf ; https://doi.org/10.1109/ISSRE.2019.00031 ; https://2026.msrconf.org/details/msr-2026-mining-challenge/49/Early-Stage-Prediction-of-Review-Effort-in-AI-Generated-Pull-Requests |
