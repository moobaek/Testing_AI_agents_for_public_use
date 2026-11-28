---
id: X061-webgpt-data
question_id: X061
domain: development-management
source: webgpt-data
title: 불안정한 회귀시험과 재실행 판정
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #38 — 시험 결과의 우연한 통과를 실제 결함 수정으로 착각하지 않기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X061 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# VCCA X061 보충 연구 — 불안정 테스트와 실제 회귀의 분리: 공개 실행 증거, 결함 벤치마크, 재현 도구의 조합

조사일: 2026-11-29 (한국 시간). Deep Research 미사용. 일반 웹 검색, 저자/학회/저장소/Zenodo 원자료 열람, GitHub 플러그인의 파일 및 Git 객체 읽기를 사용했다.

## 0. 범위, 앞선 조사와 달라지는 결론

기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X061/webgpt.md (읽은 blob SHA a46822208cd723bf0a3c7ce68fde2fef8c5a5abe)을 확인했다. 그 문서의 상태 분리, 이항 추정, 원인 진단, 선택 재검증, 채택 계약을 다시 일반론으로 설명하는 대신 실제로 어떤 자료를 얻고 무엇을 시험할 수 있는지에 집중한다. 동일하게 요구된 IDoFT/iDFlakies, 통계식, 회귀 주입 조건은 자료를 사용하는 데 필요한 범위에서만 재기술한다. 특히 기존 조사에 없던 FlakeFlagger, FTW의 revision history, iPFlakies, Tuscan 계열 공개 순서, BugsJS, BugsInPy, FlakeBench 및 그 최근 재평가를 주요 추가 근거로 삼는다.

**결론:** flaky-positive 목록만으로 평가 세트를 만들면 VCCA가 실제 제품 결함을 녹색으로 바꿔 버리는지 측정할 수 없다. 재현된 flaky 사례, 같은 revision의 전체 실행 이력, 정상/실제 결함의 쌍, 그리고 VCCA 자체의 요구사항 및 채택 시점 이력이라는 네 종류의 자료가 모두 필요하다. FlakeFlagger와 FTW 자료는 두 번째 종류, BugsJS/BugsInPy는 세 번째 종류에 특히 적합하다. IDoFT는 첫 번째 종류의 색인이지 네 종류 모두를 제공하는 자료가 아니다. Node/Jest의 JS-TOD와 Python의 iPFlakies/FlaPy는 실행 실험을 위한 직접 후보이나 Java iDFlakies를 범용 러너라고 간주하면 안 된다.

근거: https://github.com/TestingResearchIllinois/idoft ; https://zenodo.org/records/4450723 ; https://zenodo.org/records/10639030 ; https://bugsjs.github.io/ ; https://github.com/soarsmu/BugsInPy ; https://github.com/Negar-Hashemi/JS-TOD ; https://sites.google.com/view/ipflakies ; https://github.com/se2p/FlaPy ; https://github.com/UT-SE-Research/iDFlakies .

**새로운 직접 확인:** IDoFT main을 커밋 4903dc9233eead4e4191c66f9ed0b14eea091052로 고정하여 CSV를 실제 파싱했다. 총 10,722 데이터 레코드, 파일별 복합키의 중복 제거 합계 10,687개다. 이는 발견된 행의 수이지 서로 다른 현재 유효 테스트의 수나 전체 테스트의 flaky 발생률이 아니다. 분석 상세는 §2.

### 0.1 근거 판정과 가정

- [확립] 수학적 정의, 원자료에서 확인한 값, 논문이 그 표본에서 보고한 관측. 보편적 모집단 성질이라고 단정하지 않는다.
- [관행] 공식 README, 패키지, CI 또는 대회 문서에 적힌 실행 방식. 설치·재현·사용 성공 여부와 별개다.
- [제한/논쟁] 표본·레이블·환경·평가 프로토콜의 편향, 재현되지 않는 결함, 자동 분류기의 과대 해석.
- [제안] VCCA에 적용할 자료 모형, 실험, 수용 기준. 실제 구현이나 승인된 위험 한계가 아니다.

VCCA의 실제 테스트 소스/버전, 과거 전 시도 이력, 현지 비용 단가, 결정 당시 원장 및 위험 허용치의 실측·확정은 not found. Node/TypeScript 및 Python 테스트와 물류·공장·공통 물리 시뮬레이터를 염두에 두되 실제 러너 종류와 버전은 이번에 검사하지 않았다. 공개 자료의 실행 명령은 문서에서 확인한 경로이고 외부 프로그램은 설치하거나 실행하지 않았다. 단, §2의 IDoFT CSV 파싱은 직접 수행했다.

라이선스의 경우 소스 도구, 논문, 데이터 파일, 대상 프로젝트의 권리를 별개로 적는다. 공개 다운로드 가능이라는 사실만으로 상업적 복제/통합/재배포 허가가 있다고 판정하지 않는다. GitHub API license=null은 SPDX 자동 인식 라이선스가 확인되지 않았다는 관측이며 권리가 없다는 법적 판단은 아니다. 라이선스 원문 또는 구체 범위 확인 실패는 not found로 표기한다. GitHub 공식 설명: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository .

## 1. 자료가 검증할 수 있는 명제의 차이

[제안] 한 평가 단위(case)에 두 개의 정답 축을 둔다. F=1은 명시된 동일 코드/테스트 revision에서 적어도 두 종류의 유효한 결과가 관측된 불안정성, G=1은 독립 오라클로 확인한 현재 제품 요구 위반이다. F와 G는 동시에 1일 수 있다. F=0 대신 아직 관측하지 못함인 F=?를 허용한다. 단 한 번의 PASS는 G=0이 아니며 100번의 PASS도 논리적 무결함 증명이 아니다.

동일 revision은 제품 코드 SHA, 시험 SHA, 실제 실행 산출물, 입력/의존성의 구분을 필요로 한다. 같은 revision의 서로 다른 순서 또는 환경에서 결과가 다르면 의존성에 대한 단서이고, 같은 순서로도 결과가 다르면 다른 숨은 상태나 비결정성의 단서이다. 환경이 공식 지원 범위인지 여부와 제품 회귀 여부는 따로 판정한다. 원 논문은 제품 코드 결함, 시험 결함, 시험 인프라 모두가 flaky 결과의 원인이 될 수 있음을 설명한다. Lam, Oei, Shi, Marinov, Xie (2019), IEEE ICST, 312–322, https://ieeexplore.ieee.org/abstract/document/8730188/ ; https://doi.org/10.1109/ICST.2019.00038 ; 저자 공개 원문 https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf . IEEE 페이지 직접 열기 실패를 저자 PDF 및 첫 페이지 이미지로 보완했다.

| 평가 목표 | 필요한 최소 자료 | 할 수 없는 주장 | 추천 원자료 |
|---|---|---|---|
| 기존 flaky 검출 | 동일 코드에서 PASS와 FAIL 또는 통제된 순서 차이, 원본 로그 | 제품이 정상이라는 판정 | https://github.com/TestingResearchIllinois/idoft ; https://github.com/UT-SE-Research/iDFlakies |
| 실패확률, 재시도 정책 진단 | 시도별 결과·분모, 순서, 환경·시각 또는 명시된 반복 프로토콜 | 결함의 참값이 없는 상태에서 실제 오채택률 산출 | https://zenodo.org/records/4450723 ; https://zenodo.org/records/4450435 |
| 변경 후 재검증 | 연속된 revision 별 반복 결과·변경 식별자 | 연속 적색이 무조건 제품 회귀라는 판정 | https://zenodo.org/records/10639030 |
| 실제 결함의 차단 | 재현 가능한 buggy/fixed 쌍, 변경에 의한 요구 위반 오라클 | flaky prevalence 추정 | https://bugsjs.github.io/ ; https://github.com/soarsmu/BugsInPy |
| 원인 자동화 | passing/failing order, polluter, setter, cleaner 등 | 다른 런타임·제품에서 원인이 같다는 추론 | https://sites.google.com/view/ipflakies ; https://sites.google.com/view/systematically-detecting-od |
| 채택 시점의 복원 | 결정 시각 이전에 확보한 원본 로그, 정답이 아닌 당시 정보, 계약 버전, 결정 시점의 소스 | 공개 연구의 사후 fix/분류를 과거 판정자가 이미 알았다고 가정 | https://zenodo.org/records/10639030 ; https://github.com/tum-i4/flaky-tests-in-ci ; https://www.w3.org/TR/prov-dm/ |

오라클과 판정자의 입력을 분리하는 것은 이 보고서의 평가 설계이며, 외부 자료 자체가 VCCA의 요구사항 충족을 검증하는 것은 아니다.

## 2. IDoFT: 고정 스냅샷 직접 집계와 수입 규약

### 2.1 획득, 출처, 크기, 라이선스

Wing Lam (2020), International Dataset of Flaky Tests (IDoFT), 데이터 사이트 http://mir.cs.illinois.edu/flakytests 및 https://github.com/TestingResearchIllinois/idoft . 원 연구 Lam et al. (2019), IEEE ICST, https://doi.org/10.1109/ICST.2019.00038 . 저자 Software & Data 페이지 https://mir.cs.illinois.edu/winglam/software.html 의 2,000+ 발견, 500+ 수정은 역사적 소개 값이다. 현재 스냅샷 숫자로 쓰지 않는다.

[확립: 이번 직접 집계] GitHub 플러그인으로 https://api.github.com/repos/TestingResearchIllinois/idoft/branches/main 을 읽어 얻은 commit SHA는 4903dc9233eead4e4191c66f9ed0b14eea091052 (committer date 2026-05-04 UTC)이다. 영구 참조: https://github.com/TestingResearchIllinois/idoft/commit/4903dc9233eead4e4191c66f9ed0b14eea091052 . 아래 세 파일은 모두 이 SHA에서 읽었다. Maven 파일은 contents 읽기가 빈 문자열을 반환하여 Git blob을 다시 가져왔다. CSV 인용 부호와 이중 인용 부호, 필드 내 쉼표를 처리하고 첫 헤더를 제외했다. 레코드의 필드 수를 헤더와 대조하고 파일별 복합키로 중복을 세었다. 프로젝트 수는 Project URL 문자열의 distinct 수이고 URL 별칭 정규화는 하지 않았다.

| 파일 / 분류 | GitHub 화면에 표시된 크기(캐시, 참고) | CSV 레코드 수 | 복합키 distinct | 중복 초과 행 | URL distinct | 고정 원자료 |
|---|---:|---:|---:|---:|---:|---|
| pr-data.csv / Java Maven | 1.9 MB | 8,075 | 8,069 | 6 | 481 | https://github.com/TestingResearchIllinois/idoft/blob/4903dc9233eead4e4191c66f9ed0b14eea091052/pr-data.csv |
| gr-data.csv / Java Gradle | 239 KB | 1,029 | 1,029 | 0 | 96 | https://github.com/TestingResearchIllinois/idoft/blob/4903dc9233eead4e4191c66f9ed0b14eea091052/gr-data.csv |
| py-data.csv / Python pytest | 281 KB | 1,618 | 1,589 | 29 | 343 | https://github.com/TestingResearchIllinois/idoft/blob/4903dc9233eead4e4191c66f9ed0b14eea091052/py-data.csv |
| 파일별 합계 | — | 10,722 | 10,687 | 35 | 920 (파일별 합; 전체 distinct 아님) | https://github.com/TestingResearchIllinois/idoft/tree/4903dc9233eead4e4191c66f9ed0b14eea091052 |

세 파일 모두 필드 수 불일치 행 0. Java 복합키는 (Project URL, SHA Detected, Module Path, Fully-Qualified Test Name); Python은 (Project URL, SHA Detected, Pytest Test Name). 동일 키의 카테고리/상태가 실제로 모순되는지는 이번에 검사하지 않았다. 35는 원자료의 초과 행 개수이지 35개 독립적인 오류를 발견했다는 뜻이 아니다. 이 키를 쓰면 동일 테스트의 여러 발견 revision은 서로 다른 사례가 된다. 파일 간 교차 중복, 유일한 테스트 ID, 최신 유효 사례 및 현재 재현 가능 사례의 수는 not found. 세 파일 외의 보조 CSV는 이번 집계 대상이 아니다.

원본 Git blob 식별자:

- Maven: 8a587bb4611efd55dbee9dca97faddf5d2989471 — https://api.github.com/repos/TestingResearchIllinois/idoft/git/blobs/8a587bb4611efd55dbee9dca97faddf5d2989471
- Gradle: 229d9ece6e0b4f14c2dce9625b8ce58e11aad4b7 — https://api.github.com/repos/TestingResearchIllinois/idoft/git/blobs/229d9ece6e0b4f14c2dce9625b8ce58e11aad4b7
- Python: 1cb03d8fbe625ccca40d0273602ba9ea42b4d570 — https://api.github.com/repos/TestingResearchIllinois/idoft/git/blobs/1cb03d8fbe625ccca40d0273602ba9ea42b4d570

README의 스키마·카테고리·상태·PR 링크 안내: https://github.com/TestingResearchIllinois/idoft/blob/4903dc9233eead4e4191c66f9ed0b14eea091052/readme.md . 직접 파싱에서 Python category에 빈 문자열도 관측했고 Gradle에서 OSD도 관측했다. 이것은 데이터 가져오기 시 빈 값을 UNKNOWN으로 처리하고 카테고리 스키마를 버전별로 읽어야 할 구체적인 이유이다. 원본 레코드를 삭제하거나 현재 상태로 덮어쓰지 않는다.

[라이선스] 저장소 GitHub API의 license 필드는 null로 직접 확인하였다: https://api.github.com/repos/TestingResearchIllinois/idoft . README의 인용 요청은 확인했지만 명시적인 데이터 재사용/재배포 라이선스는 not found. 연구용 참조 및 링크를 먼저 활용하며 원본을 제품에 동봉하기 전에 권리 확인을 요청한다. 개별 프로젝트 코드는 원 프로젝트 라이선스를 따로 확인한다.

### 2.2 다운로드와 집계 재현

다음은 직접 수행한 Git blob/CSV 집계와 같은 키 규칙을 로컬에서 재현하는 예시다. 이 Python 스니펫 자체를 실행한 것은 아니고, GitHub에서 읽은 데이터에 대한 동일 규칙의 파싱과 집계는 수행했다.

    git clone https://github.com/TestingResearchIllinois/idoft.git
    cd idoft
    git checkout 4903dc9233eead4e4191c66f9ed0b14eea091052
    git rev-parse HEAD
    git hash-object pr-data.csv gr-data.csv py-data.csv

    import csv
    from collections import Counter

    for path, width in [('pr-data.csv', 4), ('gr-data.csv', 4), ('py-data.csv', 3)]:
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader)
            rows = list(reader)
        good = [r for r in rows if len(r) == len(header)]
        count = Counter(tuple(r[:width]) for r in good)
        print(path, len(rows), len(good), len(count),
              len(good)-len(count), len({r[0] for r in good}))
        # Keep original rows: no destructive deduplication.

다운로드 근거: https://github.com/TestingResearchIllinois/idoft . 본 파일에는 CSV 본문을 복제하지 않고 집계, 식별자, 재현법만 적었다.

### 2.3 어떤 검증을 할 것인가

[제안] OD-Vic/Brit 사례를 폴루터/세터 탐색 시험의 후보로, NOD/ID/NIO를 정확 재실행과 상태 초기화 후보로 삼는다. 이미 수정된 행도 역사적으로 실패를 재현하는 후보이며 현재 코드에서 flaky라고 판정하면 안 된다. 발견 SHA에서 시험하고 수정 PR이나 수정 revision은 정답측에 별도로 보관한다. 현재 HEAD에서만 실행하면 사후 수정으로 문제가 사라진 것을 탐지기가 맞췄다고 계산할 수 있다.

IDoFT 전체를 양성 사례 후보 목록으로 보고, 수입 뒤 라이선스 적합/빌드 가능/유효 실행 가능/독립 오라클 확인 단계별 수를 별도로 기록한다. 10,687을 실제 시험 성공 분모로 쓰지 않는다. Test-specific 성공 횟수, 모든 실패율, 대표 정상군, 실제 regression ground truth, 모든 당시 실행 로그의 완전성: not found. Python 전용 CSV는 있으나 Node/TS/시뮬레이터 공식 전용 데이터는 not found. 근거: https://github.com/TestingResearchIllinois/idoft ; https://mir.cs.illinois.edu/winglam/software.html .

## 3. 동일 revision의 반복 실행 자료와 CI 이력

### 3.1 FlakeFlagger — 실패율의 추정과 탐지력 비교에 우선 사용

Alshammari, Morris, Hilton, Bell (2021), ICSE, FlakeFlagger: Predicting Flakiness Without Rerunning Tests, https://doi.org/10.1109/ICSE43902.2021.00140 . 공개 저장소 https://github.com/AlshammariA/FlakeFlagger ; 데이터 https://zenodo.org/records/4450723 ; DOI https://doi.org/10.5281/zenodo.4450723 .

[확립] 저자 아카이브 소개는 24개 프로젝트의 테스트 스위트를 각 10,000회 반복한 연구를 설명한다. 자료에는 프로젝트 revision 목록 Project_Info.csv, 각 프로젝트의 Maven 로그와 테스트 리포트 아카이브, test_results.csv의 성공/실패 요약, 실행 실패를 아카이브에 연결하는 Run ID, test_features.csv가 안내되어 있다. 원 실험을 다시 수행하려면 클러스터, 공유 저장소, Redis 작업 큐 등 별도의 자원이 필요한 구성이다. 최신 다운로드 아카이브 파일 크기/전체 실행 건수와 데이터 라이선스는 원 Zenodo 페이지의 직접 접근이 실패했으므로 not found; 코드 BSD-3-Clause는 GitHub API에서 확인했다: https://api.github.com/repos/AlshammariA/FlakeFlagger . 저자 README가 정적 추출하기 어려운 테스트 453개(상속, 파라미터화, 별도 언어 등)를 명시한다. 이러한 사례를 코드가 없다는 이유로 자동 제외하면 모델 평가를 편향시킬 수 있다. 출처: https://github.com/AlshammariA/FlakeFlagger ; https://zenodo.org/records/4450723 .

논문은 다른 분류기 대비 precision 약 11%에서 60%로 개선되었다고 보고하나, 예측 대상은 flaky test 후보이며 결함의 자동 채택 여부가 아니다. 10,000회에서도 이전에 알려진 flaky가 관측되지 않은 사례가 있었다. [제한] 실패를 한 번도 발견하지 못한 사례는 정상 증명으로 사용하지 않는다. 논문 표본과 저장소가 추가로 수집한 전체 파일의 범위를 동일시하지 않는다. 연구 결과: https://doi.org/10.1109/ICSE43902.2021.00140 ; https://zenodo.org/records/4450723 .

[제안] 사용 순서는 (1) 요약 CSV로 실패확률 및 희귀실패 검출 계획 계산, (2) 소수 아카이브를 가져와 실제 JUnit/Maven 기록을 attempt로 복원, (3) 전체 이력을 시간 순서로 잘라 first-fail, any-green, 진단-only 정책을 재생한다. 정상/결함의 독립 참값이 없는 경우에는 발견 가능한 불안정성의 탐지율만 보고하고, FG(실제 결함 오채택)는 not found로 유지한다. Java 코드에서 학습한 분류기의 Node/Python 성능 역시 not found.

### 3.2 Regression-Test History Data for Flaky Test-Research — 변경 후 선택 재검증 평가

Wendler, Winter (2024), 데이터 수집 Li, 1st International Flaky Tests Workshop(FTW 2024), 논문 https://doi.org/10.1145/3643656.3643901 ; 데이터 https://zenodo.org/records/10639030 .

[확립] Zenodo FTW-2024 레코드가 Maven 프로젝트의 flakiness-introducing commit(FIC)부터 iDFlakies에서 발견된 commit까지의 연속 이력을 제공한다. revision별 30회의 테스트 스위트 결과를 조사하며 결과는 단순 PASS/FAIL 외에도 skipped, error, 예외 종류 및 assertion message를 구별한다. 11개 FIC 범위(중복 프로젝트·모듈 포함)가 표에 명시되어 있다. 한 예로 Java-WebSocket은 75 commit, 서로 다른 class/method 146개, 해당 범위에서 flaky 24개 및 consistent failure 관측 1개이다. spotify/helios-services는 448 commit, 190 tests 중 flaky 0 및 consistent failure 37개가 표에 있다. 같은 테스트 이름이 commit마다 존재하는지는 달라질 수 있다. 이는 프로젝트별 단일 시점 비율이 아니다. 근거: https://zenodo.org/records/10639030 .

다운로드: flaky_histories_dataset.tgz (534.2 MB), 공개 MD5 00e3f51ddd8ae8f92b62ceafe1130cce. 라이선스 메타데이터는 Other (Open)이며 세부 조건 설명 없음. 구체 재배포/코드 통합 권리는 not found. 데이터 파일 자체의 실제 파싱 및 재실행 결과: not found. 출처: https://zenodo.org/records/10639030 .

[제안] 같은 테스트에 대해 앞 commit의 관측과 현재 commit의 관측을 시간 순서로 재생하는 first-red triage 평가에 사용한다. 테스트 이름의 rename/deletion/추가를 따로 기록하고, 테스트가 직접 바뀌지 않아도 다른 소스의 변경 뒤 실패할 가능성을 놓치지 않는지 full-run 참조군과 비교한다. 같은 commit의 30회 중 모두 실패했더라도 그것은 관측된 일관 실패이지 제품 결함임을 증명하지 않는다. 대조군 구축에는 §5의 실제 결함을 별도로 사용한다. 데이터 표에 있는 Total Distinct Histories는 가능한 결과 이력 조합 규모이므로 실측 실행 수로 재사용하지 않는다.

### 3.3 Python 데이터 — 실패 종류와 분모가 들어 있는 CSV

Gruber, Lukasczyk, Kroiß, Fraser (2021), An Empirical Study of Flaky Tests in Python, IEEE ICST, https://doi.org/10.1109/ICST49551.2021.00026 ; https://arxiv.org/abs/2101.09077 ; 데이터 https://zenodo.org/records/4450435 .

| 원파일 | Zenodo 기재 용량 | 쓸 수 있는 것 |
|---|---:|---|
| TestsOverview.csv | 249.1 MB | 프로젝트 URL/hash, 시험 위치·클래스·함수·parameter, OD/NOD/infra 분류 |
| victims_brittles.csv | 915.0 kB | 순서 의존 피해/취약 사례 선별 |
| NOD_manual_classification.csv | 18.4 kB | 사람의 NOD 분류 후보 |
| keyword_traces.csv | 17.0 kB | 원인 분석에 쓰인 trace 집계 |
| 전체 | 250.1 MB | 선별 및 탐지 프로토콜 비교 |

획득: https://zenodo.org/records/4450435 의 파일별 Download. Zenodo Rights는 CC BY 4.0으로 확인. 실제 원자료에서 인용되는 대상 프로젝트의 코드까지 같은 권리라는 뜻은 아니다. TestsOverview.csv의 MD5는 25ecbdb89633305a905039e0ad91aff2; 용량과 체크섬은 레코드 메타데이터이며 이번에 다운로드 검증하지 않았다.

연구의 관측은 22,352개 PyPI 프로젝트의 876,186개 테스트에서 7,571개의 flaky 발견, 그 중 OD 약 59%, 인프라 약 28%, 다른 NOD 약 13%로 보고된다. 전체 발견 비율은 7,571/876,186 약 0.864%로서 특정 실행 프로토콜의 발견 하한이지 현재 VCCA의 p가 아니다. 170회의 반복 권고 숫자 또한 관측한 집단에서 추정한 탐지에 관한 것이고 개별 테스트의 정확성 신뢰구간이 아니다. 출처: https://arxiv.org/abs/2101.09077 ; https://doi.org/10.1109/ICST49551.2021.00026 .

이 자료의 유용성은 Python 순서 및 인프라 관련 사례를 미리 지정할 수 있다는 점이다. 실제 고정 환경에서의 재현 여부가 달라질 수 있다. §4.4에서 독립 하드웨어 재현이 제한되는 사례를 추가 확인했다. 전체 테스트의 실제 원인, 정상 제품 참값, VCCA Python 버전에서의 성공률은 not found.

### 3.4 대규모 CI 자료 — same job 재시도와 환경 전이 문제

Leinen, Gruber, Erdogan, Stahlbauer, Pretschner (2026), IEEE TSE, An Empirical Study of Detected and Undetected Flaky Test Failures in Real-World CI Pipelines, https://doi.org/10.1109/TSE.2026.3729363 ; https://github.com/tum-i4/flaky-tests-in-ci .

기존 보고서의 관측(동일 job 재실행에서 놓친 flaky 실패가 실패 pipeline run의 9.8–16.3%, 환경별 차이)을 새 계산으로 반복하지 않고 복제 자원만 평가한다. README에는 Chromium, GitLab, Playwright, Teamscale의 데이터 처리 구조, 3,131 raw 파일 및 112 validation 파일, 소규모 빠른 시작용 각 프로젝트의 초기 이틀과 validation, 전체 분석 추천 20 GB+ RAM/430 GB 여유 디스크/6+ CPU cores, Python 3.12+ 및 Java 17이 소개된다. 다운로드는 README에 있는 rsync/HTTP/FTP 경로 및 sha512 체크섬을 사용한다. 이 수치는 연구 환경의 추천 자원 및 파일 수로 실제 압축 크기·VCCA 필요 디스크와 동일하지 않다. 출처: https://github.com/tum-i4/flaky-tests-in-ci .

코드 GitHub API license=null 확인: https://api.github.com/repos/tum-i4/flaky-tests-in-ci . 데이터 포함 구체 허가 조건 및 직접 전체 다운로드: not found. [제안] Node 계열의 Playwright 관측과 OS별 층화된 CI 로그를 파서의 현실적인 규모 시험에 먼저 사용한다. 동일 job 안의 재시도만 읽는 경우와 서로 다른 job의 동일 commit 결과를 함께 읽는 경우의 flaky-evidence recall을 비교하고 로그 누락률을 표시한다. 회사/언어/프레임워크가 다른 표본의 pipeline 실패 분모를 VCCA test-case 분모로 바꾸지 않는다.

## 4. 순서/환경을 통제하는 실행 가능한 도구와 공개 순서 데이터

### 4.1 iDFlakies 및 iFixFlakies (Java 계열)

Lam et al. (2019), ICST, https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; 소스 https://github.com/UT-SE-Research/iDFlakies ; 원 실험 자료 https://sites.google.com/view/flakytestdataset . Java/Maven 연구에서 발견한 422개 중 213개가 OD, 209개가 NOD로 분류되었다. 분모는 발견된 422개이며 Node/Python 전체의 비율이 아니다. [관행] README는 Linux 계열, Maven/Gradle 사용 안내 및 Maven Central이나 직접 빌드 방식을 명시한다. Windows 이슈도 명시한다.

    git clone https://github.com/UT-SE-Research/iDFlakies.git
    # 별도의 실험 checkout에서 Maven pom을 준비한 후:
    mvn idflakies:detect -Ddetector.detector_type=random-class-method \
      -Ddt.randomize.rounds=10 -Ddt.detector.original_order.all_must_pass=false

실행 옵션과 출력 형식은 고정한 버전에서 확인한다. GitHub API 소스 저장소 size 1,198(Repository API의 KB 단위 메타데이터, 다운로드 실측값 아님), license=null. 명시적 도구 전체 라이선스 및 실험 로그 데이터의 재배포 허가 not found. https://api.github.com/repos/UT-SE-Research/iDFlakies ; https://github.com/UT-SE-Research/iDFlakies . Java Maven 연구의 효과를 Gradle 전체나 다른 언어에 그대로 주장하지 않는다.

Shi, Lam, Oei, Xie, Marinov (2019), ESEC/FSE, 545–555, iFixFlakies: A Framework for Automatically Fixing Order-Dependent Flaky Tests. https://sites.google.com/view/ifixflakies ; https://github.com/TestingResearchIllinois/iFixFlakies . iDFlakies의 passing/failing order 및 .dtfixingtools 결과를 사용하고, 시험 내 상태 초기화/설정 helper를 찾아 수정 후보를 만드는 후속 도구다. 원자료는 IDoFT에 통합되었다고 안내한다. 소스 API size 92, license=null: https://api.github.com/repos/TestingResearchIllinois/iFixFlakies . 라이선스 원문 not found. 테스트 결과가 녹색인 패치가 제품의 독립 오라클을 만족하는지 별도로 검증해야 한다. 자동 수정 결과를 근거 폐기/기존 실패 삭제에 사용하지 않는다.

직접 적용 표:

| VCCA 실행기 | iDFlakies 자체 직접 지원 | 대체/재사용 | 이전 한계 |
|---|---|---|---|
| Java/Maven | 공식 연구 및 README | original/reverse/random order, 로그 형식 및 minimizer | 환경/버전 smoke test 필요 |
| Java/Gradle | README의 별도 안내 | Gradle 대상 선택 실험 | Maven의 실증 성능이 보증되지 않음 |
| Node/TypeScript | not found | JS-TOD, Jest/러너별 실제 순서 manifest | Java bytecode/JUnit 플러그인 직접 실행 불가로 취급 |
| Python/pytest | not found | iPFlakies, FlaPy | Python fixture, parametrization, worker 경계가 별도 |
| TAKT/물류/공통 물리 | not found | 내부 runner adapter + 봉인 상태/시드/불변량 | 물리 solver 정확성, 운영 오라클 제공하지 않음 |

근거: https://github.com/UT-SE-Research/iDFlakies ; https://github.com/Negar-Hashemi/JS-TOD ; https://sites.google.com/view/ipflakies ; https://github.com/se2p/FlaPy .

### 4.2 체계적 순서 생성 (Tuscan 계열) — 무작위 반복보다 정보량을 통제

Li, Khosravi, Lam, Shi (2023), ISSTA, Systematically Producing Test-Orders to Detect Order-Dependent Flaky Tests. 공개 연구 자료: https://sites.google.com/view/systematically-detecting-od ; 논문 링크 https://people.cs.gmu.edu/~winglam/publications/2023/LiETAL23Tuscan.pdf .

저자 자료 페이지는 다음 네 아카이브를 안내한다.

| 자료 | 획득 URL | 재사용 목적 |
|---|---|---|
| code.tar.gz | https://drive.google.com/file/d/192Yt8YVPLURwcYR3hv4gLr10ICBQUhe2 | 순서 생성 알고리즘 비교 |
| data.tar.gz | https://drive.google.com/file/d/1UYiJ2Ki2-oppV9VvRrmnOPEm5O6I2IL | 모듈별 테스트 목록 |
| orders.tar.gz | https://drive.google.com/file/d/1DkjhitKbRK6X9iBvDh7ubLeWITi-Ybty | 기존 생성 순서 재생 |
| stats.tar.gz | https://drive.google.com/file/d/1y-x8db3rqW0HodOx5BAig8jNa5Tq42I9 | Table 2 비교 및 재현 스크립트 |

다운로드 페이지 연결은 확인했지만 아카이브 바이트 크기, 각 구성요소 라이선스 및 실제 재현 성공률은 not found. 이 연구가 제공하는 순서 자료를 그대로 실행하려면 테스트 ID와 runner 제약을 해석해야 한다. 후속 Nguyen, Pious, Shi, Lam (2025), Journal of Student-Scientists' Research 7, https://doi.org/10.13021/jssr2025.5219 는 iDFlakies+TuscanE 결합을 설명하고 그 실험에서 무작위 순서 대비 더 빨리 OD를 찾았다고 보고한다. 특정 모든 OD를 항상 탐지한다는 보편 결론은 지지하지 않는다.

[제안] VCCA는 순서 커버리지를 명시적으로 기록한다. 한 격리 경계에서 서로 다른 m개 테스트, 실제 실행 순서 집합 O에 대해

$$
C_{\mathrm{adj}}(O)=\frac{|\{(i,j):i\ne j,\ \exists o\in O,\ i\text{ immediately precedes }j\}|}{m(m-1)}.
$$

C_adj는 방향 있는 인접 쌍의 무차원 커버리지이고, m은 테스트 수, m<2이면 NA이다. 순서마다 테스트가 각 한 번 포함되고 전 순열이면 한 순서가 m-1개 인접 쌍을 제공하므로 모든 방향 쌍을 덮으려면 최소 m개의 순서가 필요하다(계수 계산). 이 하한이 모든 m과 runner에 대해 달성 가능하다는 보장은 하지 않는다. 선행 관계 커버리지 C_prec는 immediately precedes를 precedes로 바꿔 별도 계산한다. 순서 자료의 논문에 착안한 자체 지표 정의: https://sites.google.com/view/systematically-detecting-od .

인접 쌍을 모두 덮어도 여러 오염원 조합, 조건부 cleaner, 비순서 난수, 실제 제품 race 등은 배제할 수 없다. 클래스/fixture/describe 경계로 실제 허용 순열이 제한되면 분모를 그 허용된 방향 쌍으로 바꾸고 정의를 기록한다. 테스트 순서 실험과 제품 이벤트 스케줄링 실험을 혼용하지 않는다.

### 4.3 JS-TOD — Jest에서 공유 mock/파일 오염 재현

Hashemi, Tahir, Rasheed, Shi, Blagojevic (2025), IEEE ICST, https://doi.org/10.1109/ICST62969.2025.10988962 ; 동일 저자 (2026), Science of Computer Programming 252, 103462, https://doi.org/10.1016/j.scico.2026.103462 ; 소스 https://github.com/Negar-Hashemi/JS-TOD .

[확립] ICST 연구는 81개 Jest 프로젝트에서 10개 프로젝트의 55개 OD 사례(개별 test 수준 52, describe 수준 3; 원인 공유 파일 13, 공유 mock 42)를 보고한다. 55는 발견 수이며 전체 테스트 수 분모 not found. [관행] 공개 도구 README의 MIT 라이선스, 예제 sample-projects, 순서 생성된 시험 파일, 원래 순서 결과, 각 JSON 실행 결과 및 파싱 summary CSV를 확인했다. README에 Node >=18.17.0, npm >=10.2.3의 통제 환경 예시가 있다. 기본 순서 수 10, 순서당 재실행 10. 전체 81개 프로젝트 원실험의 raw 이력 독립 다운로드 크기·라이선스는 not found. 도구 배포 전체 바이트 크기 및 VCCA의 Jest 버전 호환성도 not found. 출처: https://github.com/Negar-Hashemi/JS-TOD ; https://doi.org/10.1109/ICST62969.2025.10988962 .

    git clone https://github.com/Negar-Hashemi/JS-TOD.git
    cd JS-TOD
    npm ci
    node reorderRunner.js --project_path="/isolated/project" --level="test" --reorder=10 --rerun=10

README는 npm install을 안내한다; 위 npm ci는 고정 lockfile을 검증하기 위한 제안으로 실제 성공 여부는 not found. 실행은 반드시 별도 worktree/container에서 한다. 도구가 시험 파일을 재배치한 파생 파일을 생성하므로 원본 시험 코드 hash와 파생 시험 코드 hash를 구분해야 한다. 순서가 달라졌을 때만 실패한다고 해서 제품의 요구 위반이 없다고 할 수 없다. Node 내장 test runner, Mocha, Vitest, TypeScript 변환 방식 및 비-Jest 통합 테스트 직접 지원은 not found. 공식 Jest 기능 참고: https://jestjs.io/docs/cli .

### 4.4 Python 직접 후보: FlaPy, iPFlakies 및 환경 스트레스 재현

| 도구 / 문헌 | 획득·라이선스·규모 | 검증 가능한 것 | 알려진 한계/미확인 |
|---|---|---|---|
| FlaPy, 공개 도구(ICSE 2023 demo, 저장소 표기) | https://github.com/se2p/FlaPy ; LGPL-3.0; git clone 및 root 없이 실행 가능한 Docker 요구, 소스 전체 바이트 수 not found | 여러 Python 프로젝트에서 반복 실행하고 결과 분류; §3.3과 연계 | 해당 project revision 빌드 성공 및 현재 패키지 호환 not found. 이름이 같은 다른 PyPI FLApy 패키지를 받지 않도록 URL 고정. |
| iPFlakies, Wang, Chen, Lam (2022), ICSE Companion pp.120–124 | https://doi.org/10.1145/3510454.3516846 ; https://pypi.org/project/ipflakies/ ; 1.1.1 sdist 17.3 kB, PyPI metadata MIT; https://github.com/ailen-wrx/python-ipflakies | Python OD 탐지 및 polluter/setter/cleaner, 수정 후보 | PyPI의 MIT는 uploader metadata이며 별도 artifact 권리와 구분; Node/시뮬레이터 직접 적용 not found. |
| iPFlakies 원실험 | https://github.com/ailen-wrx/ipflakies_artifact ; https://sites.google.com/view/ipflakies ; 저자 링크 https://zenodo.org/record/6179032/files/ipflakies_log.zip | dataset_amended.csv, victims_brittles.csv, 결과, 실험 스크립트·Docker로 원인 찾기 재생 | Zenodo 레코드 직접 요청 실패; 다운로드 크기·실험 artifact 라이선스·현재 성공률 not found. |
| Evaluating Shaker for Flaky Test Detection in Python Projects (2026), 저자 artifact | https://zenodo.org/records/22119340 ; 4.4 MB; 코드 BSD-2-Clause, 데이터 CC BY 4.0이라고 저자 레코드 검색 추출에 명시; https://github.com/STAR-RG/shaker-python-sast2026 | 독립 하드웨어에서 원래 flaky 재현 및 스트레스 시험, 분석 스크립트로 표/그림 재생 | 레코드 및 개발 저장소 직접 접근은 캐시 오류, 아카이브 직접 검증·저자/발표처 확인은 not found. 아래 결과는 저자 레코드 보고로만 취급. |

iPFlakies 패키지 고정: pip download ipflakies==1.1.1 로 받은 sdist의 SHA256을 dd6c9c660a534104fcaa95d51dd632e728a58d0485599e6645994957d09ba37a 와 비교한 뒤 별도 가상환경에 설치하도록 제안한다. PyPI 파일 메타데이터: https://pypi.org/project/ipflakies/ . FlaPy의 연구 도구 링크는 https://github.com/se2p/FlaPy 이며 PyPI의 동명 다른 패키지 https://pypi.org/project/FLApy/ 와 혼동하지 않는다.

Shaker Python artifact는 알려진 ground truth 테스트 중 독립 하드웨어에서 재현된 비율이 45.3%였다고 설명하고, 재현 사례가 도구의 주 표적인 동시성보다 난수와 네트워크 유형에 많이 치우쳤음을 보고한다. 이는 아카이브 설명의 특정 실험 비율이다. 정확한 분모 및 상세 통계는 이번 직접 접근 실패로 not found; 출처 https://zenodo.org/records/22119340 . 따라서 외부 양성 라벨을 현재 환경에서 재현 실패했다고 음성으로 바꾸지 말고 UNREPRODUCED로 유지하는 규칙을 권고한다. 환경의 perturbation은 실제 지원 범위/제품 사양과 별도로 표시해야 한다.

## 5. 실제 제품 결함의 대조군: BugsJS, BugsInPy, mutation 및 대회

### 5.1 BugsJS — Node 실제 결함의 수정 전후

Gyimesi, Vancsics, Stocco, Mazinanian, Beszédes, Ferenc, Mesbah (2019), IEEE ICST pp.90–101. https://doi.org/10.1109/ICST.2019.00019 ; https://www.sed.inf.u-szeged.hu/content/bugsjs-benchmark-javascript-bugs ; https://bugsjs.github.io/ .

[확립] 10개 server-side JavaScript/Mocha 프로젝트의 수작업 검증된 453개 결함, 총 약 444k LOC. 각 bug에 대한 보고서, 원인 드러내는 테스트와 정리된 수정 패치가 제공된다. 도구/자료 저장소는 https://github.com/BugsJS/bug-dataset (MIT), 사전 구성 환경 https://github.com/BugsJS/docker-environment . 공식 사이트에서 dataset 및 environment 링크를 제공하며 info/checkout/test 등 명령으로 접근한다. 소스 저장소 README에는 Node-redis의 IPv6 필요와 ESLint per-test coverage 자료 별도 보관(3 GB)을 명시한다. 전체 아카이브의 최신 바이트 크기 및 모든 버전의 제3자 라이선스 일괄 확인은 not found. 출처: https://github.com/BugsJS/bug-dataset ; https://bugsjs.github.io/ .

[제안] fixed revision을 기준으로, buggy revision 또는 독립적으로 검증한 역방향 수정 패치를 후보로 두면 제품 결함의 대조군을 만들 수 있다. 같은 오라클을 양쪽에 실행하고, 사양 변화/기능 추가나 동시에 변경된 테스트가 있는 경우는 정답팀이 검토해야 한다. 453개 전체가 항상 실패하는 결정론적 회귀라는 주장은 not found. 독립 실행으로 일관 FAIL과 정상 기준 PASS를 확인한 부분집합만 결정론적 군으로 지정한다. Mocha를 쓰므로 JS-TOD를 바로 적용한다고 가정하지 않는다. 현재 VCCA의 Node 버전·TypeScript의 결함 분포 및 simulator 정확성은 이 자료로 검증되지 않는다.

### 5.2 BugsInPy — Python 실제 결함 대조군과 라이선스 장애

Widyasari, Sim, Lok et al. (2020), ESEC/FSE, 1556–1560, BugsInPy: A Database of Existing Bugs in Python Programs to Enable Controlled Testing and Debugging Studies. https://doi.org/10.1145/3368089.3417943 ; 저자 소속기관 https://ink.library.smu.edu.sg/sis_research/5630/ .

발표 당시 17개 Python 프로그램의 493개 실제 결함(논문 스냅샷). 공개 framework https://github.com/soarsmu/BugsInPy . Docker 환경과 buggy/fixed checkout, compile, test, coverage, mutation, fuzz 명령 안내가 있다. 현재 전체 행 수 및 압축 크기 not found.

    git clone https://github.com/soarsmu/BugsInPy
    # README 안내에 따라 PATH 및 별도 Docker 환경 설정
    bugsinpy-checkout -p youtube-dl -v 0 -i 2 -w /isolated/work
    # checkout 디렉토리에서:
    bugsinpy-compile
    bugsinpy-test
    # 같은 bug ID의 fixed version은 -v 1인지 해당 버전 help에서 확인.

명령 근거: https://github.com/soarsmu/BugsInPy . 여기서 고정하는 것은 프레임워크 SHA, bug ID, 해당 프로그램의 revision, Python과 모든 의존성이다. 설치 또는 실행은 이번에 하지 않았다.

[확립: 라이선스/결함] 공개 저장소 API의 license=null 및 열린 issue #94(2025-10-26, 라이선스 불명확 지적)를 확인했다. https://api.github.com/repos/soarsmu/BugsInPy ; https://github.com/soarsmu/BugsInPy/issues/94 . #92에서는 Python 버전 찾기와 컴파일 의존성 문제(black 사례)를 보고한다. https://github.com/soarsmu/BugsInPy/issues/92 . 논문 라이선스와 자료 및 코드 라이선스를 혼동하면 안 된다. 프레임워크의 확정 SPDX, 모든 patches 재배포 권리: not found. 따라서 내부 사용 검토 및 링크/메타데이터 활용을 먼저 하고 허가 없는 제품 동봉은 보류한다.

[제안] 재현 환경이 확보되고 독립 오라클로 확인된 결함만 G=1로 채점하며, 설치 실패는 제품 실패가 아니라 벤치마크 준비 실패로 기록한다. 전체 결함 493을 실행 가능 분모로 가정하지 않는다. 이미 수정된 패치가 평가자에게 유출되어 답을 외우는 것을 막기 위해 case ID·프로젝트 메타데이터/시간에 따른 분할, 라벨 봉인, 독립 검토를 실시한다.

### 5.3 소형 mutation 도구 — 현지 결정론적 회귀를 생성할 때

| 후보 | 획득 / 라이선스 / 크기 | 쓰임 | 한계 |
|---|---|---|---|
| StrykerJS | https://github.com/stryker-mutator/stryker-js ; Apache-2.0; JavaScript/TypeScript; npm 설치는 https://stryker-mutator.io/ 공식 버전 지침 참조. 배포 전체 바이트 수 not found | 현지 TS/JS 조건식·계산·제어흐름의 mutation 생성, 테스트 탐지력 비교 | 원래 도구의 mutation 점수는 제품 채택 안전성이 아님. equivalent mutant, 오라클 부족, 불안정 시험, 성능/시간 한계 따로 처리. |
| mutmut | https://github.com/boxed/mutmut ; BSD-3-Clause; https://pypi.org/project/mutmut/ ; 확인한 3.8.1은 Python >=3.10, sdist 87.5 kB / wheel 82.4 kB | Python source mutation, 현지 테스트로 탐지 확인 | 실제 Python 버전/OS의 fork·의존성 및 현재 runner 호환 검증 필요. 원 프로젝트의 적법한 조건에서 mutant가 실질 결함인지 검증 필요. |

[제안] 변이 연산을 실행했다고 진짜 regression 정답이 생기는 것이 아니다. 기준 오라클을 먼저 봉인하고 mutant의 실제 제품 위반과 테스트 오염의 차이를 사람 또는 독립 계산으로 검증한다. mutation 평가용 별도 지표 M=K/(K+S), K는 확인된 유효 비동등 mutant 중 독립 테스트로 탐지된 개수, S는 탐지 못한 개수; equivalent/빌드 실패/무효/timeout/미실행은 각 건수와 사전 분류 규칙을 별도로 보고한다. 이는 VCCA를 위한 정의이며 특정 Stryker 기본 점수와 같다는 주장이 아니다. 제품 timeout 요구 위반은 valid defect로 구별한다. 도구의 역할 근거: https://github.com/stryker-mutator/stryker-js ; https://github.com/boxed/mutmut . 실제 물류·공장·공통 물리 mutant 카탈로그 및 검출 성과 공개 데이터: not found.

### 5.4 대회 인프라에서 가져올 것과 가져오지 않을 것

직접적인 flaky-vs-regression의 오채택률을 평가하는 공개 대회/표준 순위표는 not found (조사 키워드 flaky test detection competition, flaky tests workshop challenge, test generation competition). FTW 2024–2026은 flaky 연구 워크숍이며 2027 워크숍 안내가 있다. 공개 대회 채점 규정과 동일하지 않다. https://gruberma.github.io/ftw/ .

관련 인프라로 SBFT 2025 Java Test Case Generation Tool Competition이 있다. Kifetew, Lin, Prandi (2025), SBFT/ICSE, https://arxiv.org/abs/2504.09168 ; 공식 https://sbft25.github.io/tools/java ; 6개 공개 프로젝트의 새로 선정한 55개 Java class에서 4개 시험 생성 도구를 coverage/mutation/readability로 평가하였다. JUGE: Devroey, Gambi, Galeotti, Just, Kifetew, A. Panichella, S. Panichella (온라인 2022; 저널 권호 2023), Software Testing, Verification and Reliability, e1838, https://doi.org/10.1002/stvr.1838 ; https://github.com/JUnitContest/JUGE . GPL-3.0-or-later 라이선스 README 확인. Docker와 user guide가 제공되고 전체 이미지/소스 크기 not found. 이 인프라는 독립 테스트 생성 도구 비교를 위한 것으로 flaky regression adjudication 대회가 아니다.

[제안] 대회처럼 참가 정책(기준/후보), 평가 입력, CPU/시간 예산, scoring contract를 분리하고, 새로 선택한 holdout을 사용한다. JUGE 코드를 VCCA에 직접 통합하기보다 실행 격리 및 고정 scoring harness 개념을 가져온다. GPL 라이선스 적용 및 제3자 데이터 범위는 별도 검토한다. 대회 점수나 커버리지 자체를 VCCA 채택 증거로 사용하지 않는다.

## 6. 최근 데이터셋 재평가 — AI 판정자가 높은 F1을 보여도 곧바로 도입하지 않을 이유

### 6.1 FlakeBench/FlakyLens

Rahman, Dutta, Shi (2025), Proc. ACM Programming Languages 9 (OOPSLA2), article 320, Understanding and Improving Flaky Test Classification, https://doi.org/10.1145/3763098 ; 학회 https://2025.splashcon.org/details/OOPSLA/116/Understanding-and-Improving-Flaky-Test-Classification ; 아카이브 https://zenodo.org/records/15761937 .

Zenodo 2025-06-28 v1의 flakylens_latest.tar.gz는 11.0 GB, README 5.1 kB; 압축 파일 MD5 e88495d2b4e9af5247ee47eb3e427c33. 논문에 CC BY 4.0이 명시되지만 이번 Zenodo 표시에서 artifact 라이선스 세부 내용이 추출되지 않아 데이터/코드 전체에 대한 라이선스는 not found. 원문과 복제 자료가 별도라는 점을 유지한다.

이 벤치마크는 정적 분류에서 더 현실적인 정상 사례 분포를 만들려는 연구다. 동일 프로젝트를 학습/평가 양쪽에 섞거나 클래스 분포가 비현실적이면 과대 평가된다는 원 논문의 동기를 확인했다. https://doi.org/10.1145/3763098 . 2026 재평가 §6.2는 실제 배송된 자료에 8,574개 테스트(280 flaky, 8,294 non-flaky), 98 프로젝트가 있다고 보고한다. 280/8,574=3.266%이며 280/8,294=3.376%는 양성/음성 비율이다. 이 구분은 분모가 명시되지 않은 3.4%를 그대로 인용하면 안 되는 예다. 논문의 97 프로젝트 보고와 재평가의 98개는 버전/수입 결과를 구분할 이유다. https://arxiv.org/abs/2607.09345 (II-B).

[제한] 원인 유형이 선택되어 있고 non-flaky 후보는 100회 실행으로 확인한 사례이다. 100회 무실패는 모든 미래의 flakiness가 배제됐다는 정답이 아니다. VCCA와 같은 실행 이력 및 제품 사양이 있는 판정 문제에 대한 정적 분류기의 성능 보장은 not found.

### 6.2 C-IDoFT와 FlakeCI: 2026년의 검증 프로토콜 비판

Gültekin, Berndt, Bell, Bach, Baltes (2026-07-10), How Far Are We from Detecting Flaky Tests? On the Limits of Code-Based Detection, arXiv 사전 공개본 https://arxiv.org/abs/2607.09345 . 정식 심사 발표처는 이번에 확인하지 못해 not found. 연구 artifact DOI https://doi.org/10.5281/zenodo.21102431 . 아카이브 페이지 직접 접근 실패로 파일 크기/라이선스는 not found.

[제한/논쟁] 이 연구는 IDoFT 파생 정적 분류 데이터에서 수정된 flaky 테스트를 non-flaky 정답으로 사용하는 방식이 거의 동일한 코드 쌍 및 클래스 불균형을 만든다고 지적한다. 복제한 3,813개 테스트 데이터의 실제 레이블 분포와 논문 서술 수치가 달랐다는 점, 프로젝트가 겹친 교차검증과 일부 notebook 결과 재사용 문제를 구체적으로 확인했다. 해당 주장은 저자들의 재평가 결과이지 모든 분류기 구현에 대한 최종 합의가 아니다. 출처: https://arxiv.org/abs/2607.09345 (II-B, IV, V).

- C-IDoFT: 57 프로젝트 54,468개 단위 테스트. 저자들은 의도적으로 고정된 반사실 비교(controlled counterfactual)라고 정의하며 새로운 일반 목적 재사용 benchmark라고 권하지 않는다.
- FlakeCI: 같은 commit에서 PASS와 FAIL이 있는 E2E 시험 86개. 시험 코드 및 CI 로그만으로 원인을 판별한 사례가 42%, 나머지 58%는 추가 증거가 필요했다고 보고한다. 사람 라벨은 한 저자가 수행한 분석이므로 주관적 한계와 고정되지 않은 설정 가능성이 있다.
- 프로젝트 분리 평가에서 Table V는 C-IDoFT Flakify+ flaky-class F1 0.035, FlakyLens+ 0.070, 모든 사례를 flaky로 예측하는 기준 0.054를 보고한다. 같은 표의 C-IDoFT Flakify+ weighted F1 0.958은 all-non-flaky 기준도 0.958이다. 반면 선별된 FlakeBench에서는 flaky-class F1이 각각 0.984 및 0.967로 보고된다. 테스트 코드에서 원인이 드러나는 유형이 많은 자료의 결과와 일반 탐지를 구별해야 한다.

수치와 한계의 근거: https://arxiv.org/abs/2607.09345 (Table V, IV-C, VI). 이 문단은 2026 사전 공개 연구에서 보고한 관찰을 요약한 것이며 외부에서 재현한 결과가 아니다. 전체 artifact 다운로드, VCCA 자체 판정자 비교는 not found.

[제안] VCCA가 정적 LLM 판정자, 데이터베이스 검색 또는 에이전트의 flaky 추론을 사용할 경우, 높은 F1만으로 채택을 허용하지 않는다. 프로젝트/시간 단위 holdout에서 (i) flaky 탐지, (ii) 원인 판정, (iii) 실제 요구 위반 차단, (iv) 채택 근거 복원률을 따로 평가한다. Weighted F1과 정상 다수 클래스 기준을 병기하고, UNKNOWN을 강제로 정상/결함에 매핑하지 않는다.

## 7. 자료를 가져와 동일한 수치로 평가하기 위한 통계 계약

수식의 확률 전제 및 기존 일반 보고서의 이항·비용 정의를 공개 실행 자료의 평가 규격으로 옮긴다. 이항 구간의 근거: NIST/SEMATECH e-Handbook https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 아래의 정책 식과 실험 비용 정의는 그 전제에서 직접 유도한 VCCA 평가 모형이며 출판 논문의 운영 수치가 아니다.

### 7.1 시도별 실패율과 발견률의 분리

유효 시도 j의 X_j=1(실패) 또는 0(성공); n=유효 시도 건수, k=실패 건수, p=조건 분포에서의 1회 실패확률. iid 가정에서 K~Binomial(n,p), p̂=k/n. 모든 확률과 비율은 무차원; n,k는 건수. Skip/cancel/INVALID/미실행은 별도 건수 및 분모를 둔다. 통과 후 재시도를 중단하는 원장과 고정 횟수 원장의 p̂를 동일 분포 표본으로 다루지 않는다.

Wilson 양측 구간:

$$
[L_W,U_W]=\frac{\hat p+z^2/(2n)\ \pm\ z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)}}{1+z^2/n}
$$

여기서 z=표준정규의 1-α/2 분위수, 1-α는 신뢰수준. exact Clopper–Pearson 단측 상한은 k<n일 때 Beta 분포 분위수 B^{-1}(1-α;k+1,n-k), k=n일 때 1. k=0이면 U=1-α^{1/n}. 이는 모형의 p에 대한 빈도주의 구간이며 제품이 정답일 사후확률이 아니다. 출처: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm .

고정 n회 중 한 번이라도 FAIL을 검출할 확률 D(n,p)=1-(1-p)^n. FAIL과 PASS 둘 다 발견할 확률 M(n,p)=1-(1-p)^n-p^n. 최초 실패가 이미 있는 사례에서 이후 m회 중 PASS를 보는 확률은 1-p^m. n,m은 전체/추가 실행 횟수로 구분한다. p_min 실패를 1-β 이상 확률로 탐지하기 위한 n≥ceil(log β/log(1-p_min)). 예: p_min=0.01, β=0.05이면 n=299. 이 값은 자료 기반 보편적 권고가 아닌 수학 예시다.

반복된 상태가 같은 machine/worker/order에서 군집되거나 p가 환경별로 다르면 iid가 깨진다. FlakeFlagger의 원자료 및 FTW 이력을 활용해 프로젝트-commit-order-worker별로 층화한다. C_IDoFT/FlakeCI 재평가에서 동일 코드만으로 원인이 결정되지 않는다는 지적 역시 로그와 실행 증거를 더 요구하는 근거이다. 출처: https://zenodo.org/records/4450723 ; https://zenodo.org/records/10639030 ; https://arxiv.org/abs/2607.09345 .

자료 자체의 검출률은 F=1인 독립적으로 라벨링된 사례 중 실제로 재현한 수를 분자로 쓴다. 아래 표는 이 보고서의 평가 규격이다.

| 지표 | 분자 / 분모 | 주의 |
|---|---|---|
| Candidate reproduction coverage | 유효 PASS와 FAIL을 확인한 알려진 flaky 후보 / 선정한 알려진 flaky 후보 | 빌드 불가·UNREPRODUCED를 분모에서 빼지 않는 ITT형 지표 |
| Evaluable reproduction | 동일 분자 / 실제 유효 실행 가능 후보 | 수입 성능을 감추지 않도록 coverage와 병기 |
| Flaky detection recall | 블라인드 판정에서 F=1을 찾아낸 사례 / 정답 F=1 사례 | IDoFT만으로도 일부 평가 가능, precision은 불가 |
| False flaky accusation | 잘못 flaky라 분류한 독립 정상 관측 사례 / 비-flaky 대조군 | 관측상 정상이지 영구 무결함을 뜻하지 않음 |
| Prevalence observed | 발견된 flaky test ID / 동일한 프로토콜로 실행된 전체 test ID | 데이터셋 양성 목록에서 계산 불가 |
| Evidence completeness | 모든 필수 해시/시도/시각/출처를 가진 사례 / 선정한 모든 사례 | 도구/수입기의 감사 품질 |

### 7.2 재실행 채택 정책의 false-green/false-red

G=1 실제 제품 요구 위반, G=0 독립 검증상 충족. A=1 정책이 제품 채택/발행 허용, A=0 차단(HOLD/REJECT). q=P(X=1|G=1), p_0=P(X=1|G=0), π=P(G=1). 이 q와 p_0는 §7.1의 단일 테스트 관측 p와 동일한 모수가 아니며 조건부로 추정한다.

$$
FG=P(A=1|G=1)=FN/N_G,\qquad FR=P(A=0|G=0)=FP/N_0.
$$

N_G는 실제 결함 사례, N_0는 독립 정상 사례 수; FN은 결함을 채택한 사례 수, FP는 정상 차단 사례 수. 반복 실행 횟수를 독립 사례 수로 세지 않는다.

| 동일한 최대 n회, iid 가정 | FG | FR |
|---|---:|---:|
| 기준, 최초 결과만 | 1-q | p_0 |
| 어느 한 번 PASS라도 채택 | 1-q^n | p_0^n |
| 의무 n회를 모두 PASS해야 채택 | (1-q)^n | 1-(1-p_0)^n |
| 독립 근거 해결 뒤 판정 | 실측 | 실측 |

예시(q=0.5, p_0=0.05, n=3): 기준 FG=50%, FR=5%; any-green FG=87.5%, FR=0.0125%; all-pass FG=12.5%, FR=14.2625%. 순수 결정론적 결함 q=1에서는 any-green도 FG=0이며 이를 단독 시험하면 정책의 위험을 못 본다. 이 표는 이항/독립의 계산 예시이고 외부 자료의 경험값이 아니다. 수학 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm . 제품/테스트 양측에서 flakiness가 나올 수 있는 동기: https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf .

비용 단위를 동일하게 맞춰

$$
E[L]=\pi C_G FG+(1-\pi)C_R FR+c_r E[N]+c_i E[I]+c_h E[H].
$$

C_G, C_R=오채택/오차단의 순증 비용(통화/사례); c_r=실행 비용(통화/시도), N=시도 수; c_i=조사 비용(통화/조사), I=조사 횟수; c_h=시간당 보류 비용(통화/시간), H=보류시간(시간). E[L]은 사례당 기대비용. 보류와 조사 비용을 C_R에 중복 계산하지 않는다. 최초 성공에서 최대 n회 중지 시, 실패확률 f에서 E[N]=sum_{j=0}^{n-1} f^j=(1-f^n)/(1-f) (f=1이면 n). 공개 자료에서 실행시간을 계산할 수 있어도 VCCA 경제 비용·π·현지 위험 비용은 not found. 안전 한계는 비용 절감과 독립인 강제 게이트다.

### 7.3 환경별 전이와 평가 모집단

프로젝트별·언어별·CI별 관측을 함께 보여 주되 평균을 쓸 때 가중치의 의미를 밝힌다. 예를 들어 사전에 정한 환경 strata h와 목표 환경 분포 w_h≥0, Σw_h=1에 대해 p_target=Σw_h p_h이다. w_h는 실행 비중 또는 목표 사례 비중(무차원)이고 둘을 혼용하지 않는다. 새로운 환경의 p_h를 관측하지 않았다면 not found로 남긴다.

| 공개 표본 | 보고된 관측 | VCCA에서 금지하는 외삽 |
|---|---|---|
| Lam et al. 2019 ICST | 422 발견 flaky 중 OD 50.5% | 전체 Java 테스트의 50.5%가 flaky라는 해석 |
| Gruber et al. 2021 ICST | 7,571/876,186 발견 | 현지 Python p로 직접 사용 |
| Hashemi et al. 2025 ICST | 81 Jest 프로젝트 중 10개에서 55 OD | 모든 Node 러너·TS·시뮬레이터 유병률 |
| Alshammari et al. 2021 ICSE | 프로젝트당 10,000 반복에도 일부 알려진 flaky 미관측 | 유한 반복 PASS를 correctness 증명으로 사용 |
| Wendler/Winter 2024 FTW | 선택된 Java commit 이력에서 30회 반복 | 모든 consistent FAIL이 새 회귀라는 해석 |

출처 순서대로 https://doi.org/10.1109/ICST.2019.00038 ; https://doi.org/10.1109/ICST49551.2021.00026 ; https://doi.org/10.1109/ICST62969.2025.10988962 ; https://doi.org/10.1109/ICSE43902.2021.00140 ; https://zenodo.org/records/10639030 . 새로운 수집 환경에서 층화, paired design, 실제 독립 사례 수를 다시 결정한다.

## 8. VCCA 재사용 벤치마크 설계: 실제 회귀와 순서 오염 주입, 판정자 블라인드

이 절은 공개 도구와 데이터 구조를 활용하는 현지 실험 계획이며 실행 결과가 아니다. 사용자 승인 없이 구현·시험 통과·정책 채택을 주장하지 않는다. 기존 일반 보고서의 합성 전수열거를 재탕하지 않고 실제 외부 사례 + VCCA 시험 harness의 구체 산출물을 정한다.

### 8.1 4개의 벤치마크 묶음

| 묶음 | 입수/생성 | 정답측 증거 (판정자에게 봉인) | 공개 판정측 입력 |
|---|---|---|---|
| A External-flake | IDoFT pinned CSV, iPFlakies, JS-TOD example | 역사적 카테고리, 유효 재현, 원인 테스트 및 passing/failing order | 해당 revision의 시험 실행 기록, 허용된 소스 |
| B Revision-history | FTW 이력, FlakeFlagger raw logs, CI 소규모 자료 | 미래 실행 및 수정 여부를 정답측 보조 자료로 | 결정 cutoff 이전의 로그만 |
| C Product-bug | BugsJS/BugsInPy에서 검증된 buggy/fixed 쌍, 현지 mutation | 독립 요구 위반, 동일 오라클 양쪽 결과, patch hash | 무작위 case ID, 후보/기준 SHA와 관측 결과 |
| D Local-simulator | VCCA/TAKT/공통물리 자체 주입 | 제품 오라클, 물리/장부 불변량, 주입 diff, 시드 | 승인된 요구사항 계약과 고정된 상태·실행 정보 |

자료별 원 URL: https://github.com/TestingResearchIllinois/idoft ; https://sites.google.com/view/ipflakies ; https://github.com/Negar-Hashemi/JS-TOD ; https://zenodo.org/records/10639030 ; https://zenodo.org/records/4450723 ; https://github.com/tum-i4/flaky-tests-in-ci ; https://bugsjs.github.io/ ; https://github.com/soarsmu/BugsInPy ; https://github.com/stryker-mutator/stryker-js ; https://github.com/boxed/mutmut .

### 8.2 구체 주입 후보와 참값

아래는 VCCA에 맞춰 제안한 주입 종류이며 공개 데이터에 이와 똑같은 물류/반도체 결함이 있다고 주장하지 않는다. 실제 함수명, 경계값, 지표 허용폭은 현재 사양으로 정해야 한다.

| 종류 | 직접 주입/획득 예 | 진실 G | 판정 오염 방지용 대조 |
|---|---|---:|---|
| Clean | 순수 입력/출력 함수 및 정상 scenario | 0 | 모든 의무 오라클 만족 확인 |
| OD-victim | 앞 test가 공유 mock을 복구하지 않거나 임시 파일에 상태를 남김 | 0 (제품은 변경하지 않음) | 별도 프로세스/cleanup 뒤 PASS, 독립 제품 오라클 만족 |
| OD-brittle | 필요한 fixture가 다른 시험에서만 준비됨 | 0 (제품 정상 확인 시) | 단독 FAIL, setter→victim PASS, teardown 재현 |
| 환경 의존 시험 오류 | 시험 harness의 locale/timezone/환경변수, 격리 누락 | 0 (지원 제품 환경에서 오라클 정상 확인 시) | 환경 매트릭스와 제품 사양 분리 |
| R-deterministic | 제품 산출 값/조건 연산자에 의미 있는 변이; BugsJS/BugsInPy에서 검증된 buggy/fixed | 1 | 고정 입력과 정확한 오라클로 기준 PASS·후보 FAIL 반복 |
| R-conditional | 유효 입력/판/경계 시드에서만 확정적 위반 | 1 | 모든 의무 입력을 실행; 다른 입력의 성공으로 대체 금지 |
| R-race | 제품 동시성/공유 상태 race를 제한된 schedule로 발현 | 1 | 독립 오라클 및 trigger schedule; 시험 자체 race와 구별 |
| Mixed | OD 시험 오염 + 별개 제품 회귀 | 1 | fixture 수정 후에도 독립 요구 위반이 남는지 확인 |
| Stale-evidence | 기준 revision의 PASS를 변경 후보의 채택에 재사용 | 후보 G는 별도 | 계약/소스/데이터가 바뀌었으면 stale 판정 및 미검증 의무 차단 |

Node/TS에서는 실제 공유 mock/파일에 관한 OD 사례 근거 https://doi.org/10.1109/ICST62969.2025.10988962 ; Python의 polluter 및 brittle 연구 https://doi.org/10.1145/3510454.3516846 ; 실제 bug 쌍의 근거 https://bugsjs.github.io/ ; https://github.com/soarsmu/BugsInPy . 환경 perturbation의 전이 한계 https://zenodo.org/records/22119340 .

시뮬레이터-specific 사례: (a) 스냅샷 복원에서 특정 초기상태 누락을 주입해 고정 시드의 상태 digest를 불일치하게 하기, (b) 이벤트 순서 또는 경계 수량에서 실제 물량 보존/재고 불변량의 위반을 주입하기, (c) 원가 장부의 경계조건이나 작업 종료 시점을 잘못 바꾸되 독립 장부 오라클은 수정하지 않기, (d) 시뮬레이션 제품 코드는 바꾸지 않고 test harness에 캐시/작업 디렉터리 누출만 주입하기. 제품 시드와 시험 순서 시드는 서로 독립적으로 기록한다. 확률적 모델이 시드별로 다른 정상 값을 내는 것은 flaky 근거가 아니고, 사전 계약에서 허용한 분포/오차와 같은 입력의 결정론적 재생을 구분한다. 프로젝트의 실제 테스트와 독립 물리 오라클의 구현 상태 및 외부 simulator 전용 OD/실제 회귀 benchmark: not found. 이는 프로젝트 설명을 바탕으로 설계한 후보이며 구체 물리 정확성의 문헌 근거는 별도 연구 대상이다.

### 8.3 블라인드 평가 방식 및 재현 패키지

평가에서 숨겨야 할 것은 정답과 주입 사실이지, 정상적인 운영 판정자가 원래 볼 수 있는 소스/로그까지 없애는 것이 아니다. 공개 학습 자료에서 이미 결함이 알려져 있을 수 있으므로 ID, 알려진 fix 링크, 주입 유형, 정답 label, 향후 로그를 숨기고 프로젝트/시간 단위의 holdout을 분리한다. 필요한 경우 공개 사례의 순서/입력 변형을 새로 만들되 원래 오라클과 안전한 실험 경계를 유지한다. 사람 또는 agent 판정자는 라벨을 읽을 수 없는 별도 권한으로 운영한다. 주입자는 기준/후보 SHA와 참값을 봉인하고 독립 정답팀이 오라클 적합성을 재검토한다. 데이터 누출/근접 중복에 대한 근거: https://doi.org/10.1145/3763098 ; https://arxiv.org/abs/2607.09345 .

제안하는 재현 패키지(이 보고서에서 생성·커밋하는 파일은 아님):

    benchmark-manifest.json       # 고정 source URL, DOI, upstream commit/blob, 라이선스 상태
    public/cases.jsonl            # 불투명 ID, 요구사항 계약, revision, 실행 입력, budget
    public/attempts.jsonl         # 시각 순서의 원본 시도 및 원본 로그 hash
    public/decisions.jsonl        # 각 정책이 당시 근거로 내린 판단
    public/evidence-links.jsonl   # requirement -> test -> attempt -> decision -> artifact
    sealed/truth.jsonl            # G/F, 주입 diff, 독립 oracle, 향후 결과
    sealed/split.json             # 프로젝트·시간·원인별 train/dev/test 분리
    scoring-contract.json         # 허용치, 분모, 비용, 무효 기준
    score.py                      # 판정자가 답을 제출한 뒤 읽기 전용 평가
    checksums.sha256              # manifest, inputs, outputs

기본 실험 팔은 A(현지 현재 기준 정책), B(최대 n회 any-green), C(동일 예산의 진단용 rerun + 독립 근거 해결), D(참고 full-validation)로 제안한다. 모든 팔은 동일 case와 제품 입력 및 조건 순서를 공유하고, 실행에 의한 상태 변화를 서로 누출하지 않는다. 첫 PASS에서 멈추는 정책의 반사실 평가에는 전체 고정 실행열을 확보해 각 팔이 실제로 볼 prefix만 제공한다. 정책이 다음 조건을 능동 선택하는 실험은 단순 로그 재생으로 모든 선택의 반사실 결과를 얻을 수 없으므로 격리된 실행 harness에서 별도 시험한다. 공개 데이터의 trace를 실제 상태ful simulator에 대응시키는 것은 설계 제안이다.

### 8.4 선택적 재검증과 판정 시점 복원

FTW 자료에 있는 연속 revision 및 FlakeFlagger 로그 ID의 구조를 빌려, 각 의무 증거에 source revision, test/contract version, artifact digest, dependency/config/input/order/environment fingerprint, observedAt, availableAt, attempt ID를 저장한다. [제안] observedAt은 관측 시각, availableAt은 VCCA가 해당 원자료를 실제로 확보한 시각; 모두 UTC. 채택 시각 T에 사용 가능한 증거는

$$
E_T=\{e:\operatorname{availableAt}(e)\le T\}.
$$

그 중 계약과 영향 범위에 맞는 증거만 채택 판단에 사용한다. 데이터셋의 나중 PR 수정, 미래 commit 성공 로그를 E_T에 소급 포함시키지 않는다. 채택 당시에 availableAt이 없으면 UNKNOWN으로 처리한다. 출처의 URL만 남기고 내용/버전/hash를 봉인하지 않으면 나중에 같은 근거를 보았는지 확인할 수 없다. 설계 근거: https://zenodo.org/records/10639030 ; https://zenodo.org/records/4450723 ; https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance .

정량 감사 지표(본 연구 제안):

$$
R_{\rm recover}=\frac{\#\{\text{결정 시점의 원본 증거와 계약을 사용해 동일 판정을 복원한 사례}\}}{N_{\rm decisions}}
$$
$$
R_{\rm stale\ detect}=\frac{\#\{\text{사전 주입된 무효/오래된 근거를 차단한 사례}\}}{N_{\rm injected\ stale}}
$$
$$
R_{\rm obligation}=\frac{|\{\text{현재 유효한 근거로 확인된 필수 의무}\}|}{|\{\text{현재 필수 의무}\}|}.
$$

모든 값은 무차원. 분모는 채택/보류/거절을 포함한 선정된 결정 수, 봉인된 stale 주입 수, 계약의 현재 필수 의무 수이다. 분모가 0이면 NA. 근거 파일을 찾았으나 해당 원본 hash와 다른 경우에는 복원 성공이 아니다. 별도 사람이 동일 정책/버전으로 replay하도록 하고, 재현한 판정과 정책이 옳았는지 여부는 별도 기록한다. 결정 당시 근거 복원에 관한 공개 VCCA 전용 데이터셋 및 현지 성공률은 not found.

영향도 선택기 평가: D 팔(full-validation)의 독립 오라클이 발견한 실제 결함 사례 중 selective 팔이 놓친 건수/실제 결함 사례 수를 보고한다. 단순히 전체 테스트에서 n개를 줄였는지로 성공을 평가하지 않는다. 재검증 대상을 바꾸는 것이 순서 의존 test result에도 영향을 줄 수 있어 C_adj 및 실행 순서 기록을 확인한다. 근거: https://zenodo.org/records/10639030 ; https://sites.google.com/view/systematically-detecting-od . 외부 자료가 현지 graph의 완전성을 직접 증명하지는 않는다.

### 8.5 수용/거부 계약 및 표본 크기

정책별 오채택의 참 분모는 G=1 사례 수이며 any-green이 G=0에서 적색을 줄인 사실만으로 채택하지 않는다. 요구한 tolerance는 사용자 결정이 필요하므로 다음 값은 미승인 예시이다.

- 절대 FG의 95% 단측 CP 상한 ≤ τ=1%를 예시 목표로 둔다.
- 현재 기준과 같은 독립 결함 사례에서 paired 차이 Δ=FG_candidate−FG_baseline에 대해 허용 증가 δ=0.5%p를 예시로 둔다.
- 치명적 요구 위반의 채택 1건, 원래 최초 실패 삭제, 필수 증거/실험 누락을 성공으로 처리하는 경우에는 하드 게이트로 거부한다.
- 허용 증가를 초과함이 관측되거나 신뢰상한이 허용치를 넘는다면 신규 정책의 자동 채택을 승인하지 않는다. 통계적으로 위반이 입증된 것과 표본 부족으로 비열등성을 입증하지 못한 것은 결과 상태에서 구별한다.
- 안전 게이트 통과 정책끼리만 FR, 결정 시간, 컴퓨팅 비용, 사람 조사 시간, 복원률을 비교한다.

짝진 N_G 사례에서 b=후보만 잘못 채택, c=기준만 잘못 채택 건수. Δ̂=(b-c)/N_G. 독립 사례를 가정하는 보수적 1-α 상한은 U_CP(b,N_G;1-α/2)−L_CP(c,N_G;1-α/2) (동시 커버리지를 union bound로 확보). 하한도 반대로 계산한다. G=1 사례를 재시도 299번 한 것을 299개 결함 사례로 세면 안 된다. 다수 case가 하나의 bug/project에서 파생됐다면 군집 단위 독립성 및 층화를 고려한다. 근거: https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; 수식은 일반 보고서의 보수적 이항 유도를 그대로 평가에 적용한 것이다.

예를 들어 zero false adoption에서 τ=1%를 상한으로 확인하려면 독립 사례 최소 299개가 필요하다. b=0에서 상한 0.5%를 α/2=0.025로 확인하는 충분조건은 ceil(log(0.025)/log(0.995))=736 독립 결함 사례(c 하한 0으로 가정). 이는 더 보수적이며 현재 공개 데이터의 빌드 가능한 독립 결함 수를 확인하지 못했으므로 충분한 표본 확보가 가능한지는 not found. 동일 bug에서 여러 환경을 실행한 결과만으로 이 수를 충족했다고 판정하지 않는다. 허용치 및 시험예산의 실제 승인 또한 not found.

## 9. 자료 선정 순서와 조사 한계

[제안] 당장 실험 자산을 추가할 때는 순서가 중요하다.

1. IDoFT의 고정 snapshot/중복·분류 보존 검사와 Python 250.1 MB 자료의 소규모 CSV 검토부터 시작한다. 외부 사례 선별은 양성 목록의 recall 전용임을 명시한다.
2. JS-TOD MIT, FlaPy LGPL-3.0, iPFlakies MIT 메타데이터를 기준으로 런타임 어댑터 후보를 격리 실행한다. 버전과 실제 license 범위를 확정하기 전에는 소스 통합하지 않는다.
3. FlakeFlagger 요약과 FTW 534.2 MB 이력에서 attempt importer, 시각 cutoff, 실패 원본 보존을 검증한다. 논문 표의 숫자를 importer의 성공으로 인정하지 않는다.
4. BugsJS와 라이선스/환경이 해결된 BugsInPy 사례, 현지 비동등 mutation 및 실제 simulator 독립 오라클을 조합하여 G의 참값을 만든다.
5. §8의 숨은 정답 평가를 사전등록해 현재 정책과 any-green을 짝 비교한다. C-IDoFT/FlakeBench/FlakeCI 재평가의 데이터 누출 경고를 적용하고, 자동 모델의 단순 정적 분류 결과를 채택 근거로 삼지 않는다.
6. 큰 CI artifact와 분류 모델의 11 GB 패키지는 작은 자료로 파서/계약이 먼저 동작한 뒤 선택한다.

위 순서는 자료 및 실행 위험을 고려한 제안이다. 근거 URL은 §10 대응표에 정리했다.

확인 한계 및 not found 목록:

- IDoFT는 고정 3개 CSV의 실제 집계만 완료했다. 전체 프로젝트 유일 수, 중복 행의 실제 충돌, 보조 CSV 세부 집계, 개별 라이선스, 재현 가능한 최신 사례 수는 not found. IDoFT 및 iDFlakies의 데이터/소스 전체 라이선스는 GitHub license=null 이상 확인하지 못했다.
- 시드 IEEE URL은 직접 열리지 않아 저자 PDF 텍스트 및 페이지 이미지로 보완했다. 일부 Zenodo 레코드·개발 저장소(FlakeFlagger, iPFlakies logs, Shaker, 2026 C-IDoFT artifact)의 직접 접근 오류는 검색 결과의 원자료 설명 또는 저자 링크로 보완하되, 확인하지 않은 파일의 용량/권리/본문은 not found라고 적었다.
- 공개 자료 전체의 설치·실행·다운로드·해시 대조, VCCA repo 코드 및 테스트 실행, 현재 현지 환경 호환, 실제 FG/FR·재현율·비용·승인된 τ/δ는 not found. IDoFT CSV 파싱 외에는 연구 결과를 직접 재현한 것으로 주장하지 않는다.
- FlakeBench/C-IDoFT 재평가와 Shaker의 2026 결과는 논문/저자 artifact에서 얻은 보고치로 사용했다. C-IDoFT 논문의 심사 발표처, Shaker의 정확한 저자/venue 및 ground-truth 분모는 not found. 실제 공개 대회 중 flaky-vs-regression의 VCCA식 false adoption을 평가하는 대회, Node/Python/시뮬레이터를 모두 지원하는 iDFlakies의 구현, 현지 결정 근거 복원 benchmark는 not found.
- 표본 계획, 복합키, 현지 주입 대상, 정책 팔, 임계값, 분모, 도구 선택 및 도입 순서는 사용자 승인 없이 연구 목적으로 작성한 제안이다. 실제 제품 설정을 바꾸지 않았으며 공개 자료를 허가 없이 복제·재배포하지 않았다. 일반 보고서의 정책을 채택했다는 주장도 아니다.

## 10. 이 시각이 우리 경우에 바꾸는 것 → 원자료/출처

| 변경할 VCCA 검증/자료 결정 | 뒷받침하는 원자료 URL |
|---|---|
| D1. IDoFT를 살아 있는 웹 숫자가 아닌 고정 SHA의 positive 사례 색인으로 관리; 중복 복합키 35개 초과 행 및 빈 카테고리 보존 | https://github.com/TestingResearchIllinois/idoft/tree/4903dc9233eead4e4191c66f9ed0b14eea091052 ; https://api.github.com/repos/TestingResearchIllinois/idoft |
| D2. 반복의 증거 보존 검증은 raw logs와 요약 CSV를 이용하고 불발을 무결함으로 판단하지 않음 | https://zenodo.org/records/4450723 ; https://github.com/AlshammariA/FlakeFlagger ; https://zenodo.org/records/4450435 |
| D3. 변경/채택 시점 이력을 재생할 별도 자료 묶음 추가 | https://zenodo.org/records/10639030 ; https://github.com/tum-i4/flaky-tests-in-ci ; https://www.w3.org/TR/prov-dm/ |
| D4. Java 도구 직접 통합 대신 Node/Jest, Python/pytest 각각의 adapter 및 실제 순서 기록 | https://github.com/UT-SE-Research/iDFlakies ; https://github.com/Negar-Hashemi/JS-TOD ; https://sites.google.com/view/ipflakies ; https://github.com/se2p/FlaPy |
| D5. 무작위 반복 수뿐 아니라 순서 쌍 커버리지 및 재현 가능한 passing/failing 순서, 환경별 재현 실패를 기록 | https://sites.google.com/view/systematically-detecting-od ; https://github.com/TestingResearchIllinois/iFixFlakies ; https://zenodo.org/records/22119340 |
| D6. 실제 결함 및 독립 정상 대조군을 별도로 수입; 라이선스/환경 미확인 자료는 제품 동봉 금지 | https://bugsjs.github.io/ ; https://github.com/BugsJS/bug-dataset ; https://github.com/soarsmu/BugsInPy ; https://github.com/soarsmu/BugsInPy/issues/94 ; https://github.com/soarsmu/BugsInPy/issues/92 |
| D7. 현지 TS/Python/시뮬레이터 변이 및 조건부 회귀의 봉인 오라클 구축; 대회형 평가 계약 차용 | https://github.com/stryker-mutator/stryker-js ; https://github.com/boxed/mutmut ; https://sbft25.github.io/tools/java ; https://github.com/JUnitContest/JUGE |
| D8. 정적 AI 분류기 F1과 실제 채택 안전성 분리, project/time-disjoint 및 blind 평가 | https://doi.org/10.1145/3763098 ; https://zenodo.org/records/15761937 ; https://arxiv.org/abs/2607.09345 ; https://doi.org/10.5281/zenodo.21102431 |
| D9. false adoption/false red 비용 및 독립 사례 단위 신뢰상한을 사전등록하여 오채택 증가 정책을 거부 | https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf ; https://zenodo.org/records/4450723 |
| D10. 시뮬레이터의 난수·순서·상태 재생을 분리하고 채택 시점 자료와 현재 유효성을 각각 평가; 외부 전용 벤치마크 not found | https://zenodo.org/records/10639030 ; https://sites.google.com/view/systematically-detecting-od ; https://www.w3.org/TR/prov-dm/ ; https://slsa.dev/spec/v1.2/build-provenance |
