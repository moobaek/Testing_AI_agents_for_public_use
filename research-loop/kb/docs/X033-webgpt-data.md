---
id: X033-webgpt-data
question_id: X033
domain: simulation-evaluation
source: webgpt-data
title: 다수 정책 비교의 승자 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #10 — 여러 후보 중 우연히 좋아 보인 하나를 채택하는 오류를 줄이기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X033 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X033 보완 연구보고서 — 후보 선택의 과장 방지를 검증하는 재사용 가능 증거

조사일: 2026-11-28. 관점: 공개 데이터, 벤치마크 인스턴스, 오픈소스 구현, 재현 패키지 및 대회. Deep Research 미사용.

## 0. 결론: 논문을 읽는 것과 절차가 검증되는 것은 다르다

기존 일반 조사 X033의 문서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X033/webgpt.md (읽은 blob SHA 0f228eeb06ed7a8416a3568738e79949ecf8431d)를 GitHub 연결로 읽었다. 그 문서에 이미 있는 KN/Rinott/MCB의 유도, GSP/KN 논문의 실험표, 기본 합성 고정표본 실험을 다시 전재하지 않는다. 이번에는 실제로 가져올 수 있는 자산과 그 검증 가능성, 저장소의 구체적인 코드·파일·라이선스, 그리고 다른 선택 예산에서의 새 합성 반례를 보충한다.

가장 중요한 발견은 Huang, Jiang, Zhong의 **PyPRS 논문 부속 아카이브**가 별도로 존재한다는 것이다. 2026-01-28 온라인 발행된 INFORMS Journal on Computing 논문, MIT 라이선스 아카이브, GSP/KT/FBKT/PASS 및 균등 배분 비교, 57,624개 제조 흐름라인 대안과 시뮬레이션 함수, 결과 ZIP을 공개한다. 따라서 구형 PRS의 라이선스 불확실성을 피해 비교 실험을 설계할 수 있다. 다만 아카이브가 보고한 PCS는 문서상 δ 이내 선택(PGS)이다. 그 수치를 유일한 참 1위를 맞힐 확률이라고 해석하면 안 된다. 출처: https://pubsonline.informs.org/doi/10.1287/ijoc.2024.1045 ; https://github.com/INFORMSJoC/2024.1045 ; https://github.com/INFORMSJoC/2024.1045/blob/main/docs/A%20Demo%20Application.md .

[권고] 우리 연구 라이브러리의 증거 체계는 다음 네 수준으로 분리한다.

| 수준 | 가져올 증거 | 합격해도 주장할 수 없는 것 |
|---|---|---|
| A: 수학적 단위시험 | 참 평균과 공분산이 알려진 합성 팔, 이항 오류율 감사 | 실물 공장 타당도 |
| B: 절차 벤치마크 | PyPRS 제조 라인, Top-m Selection 코드 및 결과 | 우리 엔진에서 동일 PCS·예산 달성 |
| C: 데이터·실행 계약 | SimOpt 후평가, EURO-NeurIPS의 가려진 평가, AI4I 라벨 구조 | 실제 배포 빈도·인과적 정비 이득 |
| D: 제품 검증 | 실제 TAKT에서 고정 후보 및 새 세계 블록을 사용한 실험 | 관측하지 않은 모집단으로의 무제한 일반화 |

A/B/C는 아래 공개 자산으로 설계할 수 있다. D의 실제 배포 가중치·엔진 반복 실측은 not found. 공개 자료가 우리 제품을 인증하는 대신, 우리가 제품의 통계 계약을 검증할 수 있게 해야 한다.

### 조사·판정 범위

- [확립]: 식과 명시된 가정 아래의 정의·정리. [문서 확인]: 논문/공식 소프트웨어의 기술이나 저자 측 공개 실험 수치. [코드 확인]: 이번에 읽은 소스에서 확인한 구현 특징. [자체 실험]: 본 채팅에서 실제 실행한 재현 코드와 수치. [권고]: 채택 전 프로젝트 결정이 필요한 설계. [조건부/논쟁]: 검증한 가정 밖으로의 전이 또는 통계 보장에 대한 논쟁.
- not found는 확인 범위 내에서 해당 자료가 확보되지 않았다는 뜻이다. 공개 코드가 존재하더라도 실제 빌드·실행·정리의 충족 여부를 확인하지 않았다면 별개로 명시한다. 파일 크기는 GitHub API tree에서 확인한 blob의 바이트 수, 또는 원 사이트의 표시 단위이다. tree SHA는 파일 트리의 식별자이지 commit SHA가 아니다. 공개 데이터와 소프트웨어 라이선스가 다를 수 있다.
- 프로젝트 전제: 첨부 00-PROJECT-BRIEF.md의 비용/정시율 계약과 01-FACTORY-SIM-BRIEF.md의 정비 고장 유형 및 후보 평가 시간이 잠정 내부 기록임을 인정한다(공개 URL: not found). 물류는 유한 지평·완료 시 지각료 기록의 말단 효과가 있고, AMS는 약 79초/후보, 120초 예산이라는 내부 전제 아래 오프라인 선택 절차 평가가 중요하다. 실제 엔진의 코드를 이번에 실행하거나 사용자 데이터를 외부에 올리지 않았다. 조사에 제시한 k=32, δ=.4 등은 승인된 프로젝트 기준이 아니라 시험 예시이다.

## 1. 지정 논문의 검증과 공개 자산 탐색 방향

| 논문 | 확인 범위 및 재사용 가능성 | URL |
|---|---|---|
| Frank J. Matejcik, Barry L. Nelson (1995), Operations Research 43(4), 633–640, Two-Stage Multiple Comparisons with the Best for Computer Simulation | 출판사 초록: 각 시스템과 나머지 중 최선 간 차이에 대해 2단계 구간, 사전 정밀도. 공식 실행 파일·데이터·코드 라이선스 not found | https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 |
| Barry L. Nelson, Frank J. Matejcik (1995), Management Science 41(12), 1935–1945, Using Common Random Numbers for Indifference-Zone Selection and Multiple Comparisons in Simulation | 출판사 검색 결과의 초록/서지 확인: CRN 기반 Bonferroni 및 특별한 의존구조에 정확한 방법. 후자는 구조 밖에서 오류가 다소 커질 수 있음. 직접 DOI 페이지 열기는 실패했고 공식 데이터·코드 not found | https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://pubsonline.informs.org/toc/mnsc/41/12 |

기존 문서에서 원 논문의 상세 실험표 확보 실패를 명시했으므로 여기서는 새로 확보한 재현 패키지의 수치를 사용한다. 1995년 원 논문을 복제했다고 하지 않는다. 특히 원 논문에 있는 CRN과 공분산 가정의 검증은 별도 진행해야 한다.

## 2. 공개 R&S 구현체의 인벤토리와 입수·허용 범위

### 2.1 핵심 자산 목록

| ID | 자산 및 입수 방법 | 라이선스 / 규모 | 검증할 수 있는 것 / 못하는 것 |
|---|---|---|---|
| D01 | PyPRS 1.0 논문 고정 아카이브 clone: https://github.com/INFORMSJoC/2024.1045 ; 개발판 https://github.com/simulation-optimization/PyPRS ; 배포 https://pypi.org/project/PyPRS/ | MIT, 57,624개 흐름라인 후보, 후보 파일 1,119,618 B. 결과 ZIP 5개(§3) | 구현·표본 수·경주·시드·PGS. 자동차 인바운드/정비의 실제 PCS는 못함 |
| D02 | PRS 구형 Java/Python Spark 패키지: https://github.com/simulation-optimization/PRS | 라이선스 not found(GitHub metadata null, root tree에 LICENSE 없음). 30 blobs, 매뉴얼 4,509,067 B. 공개 열람과 복제 허가는 다름 | Spark 기반 GSP/KT/FBKT 비교 참고; 허가 없는 내부 제품 재배포 금지 권고 |
| D03 | RS_after_Search MATLAB 스크립트: https://github.com/daveckman/RS_after_Search ; 저자 페이지 https://eckman.engr.tamu.edu/research-2/ | 26 blobs, 저장소 API size 103 KB, 라이선스 not found | 탐색 자료 재사용으로 절차 보장 붕괴 시험. 실제 고객 고장·물류 데이터는 없음 |
| D04 | Top-m Selection 저널 아카이브: https://github.com/INFORMSJoC/2021.0333 ; 개발 원본 https://github.com/gongbozhang-pku/Top-m-Selection | 저널 MIT, 개발판 BSD-3-Clause로 서로 구분. 저널 tree 29 blobs, 합계 11,443,902 B. .mat 결과 10개 | 상위 m개 후보를 남기는 예산 배분·OCBA·비정규 비교; unique-winner 보장과 다름 |
| D05 | SimOpt 논문 고정판 https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 | MIT, 518 blobs, v1.0.0 wheel 155,696 B. 코드 기준 7 solver, 19 problem, 16 model | 두 수준 반복, 독립 후평가, 난수·데이터 농장 실험 구조. 해당 고정판에 KN 기본 solver 없음 |
| D06 | SciPy: https://github.com/scipy/scipy ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html | BSD, 이번 자체 실험 사용 SciPy 1.17.0; 패키지 전체 크기 not found(플랫폼별) | 정규 paired t, 정확 이항 오류율, 블록 재표집; 독립 그룹 Dunnett는 CRN 그대로 적용 불가 |
| D07 | R multcomp: https://cran.r-project.org/web/packages/multcomp/ | GPL-2, 확인 버전 1.4-32(2026-08-21), 압축 크기 not found | 일반 모형 선형 대비 동시 추론, 공분산 구조 명시 필요. 독립성 붕괴와 적응적 선택을 자동 해결하지 않음 |

D01–D05의 tree 및 파일 크기를 이번 GitHub API 읽기에서 확인한 출처 URL(데이터 재수집용):
https://api.github.com/repos/INFORMSJoC/2024.1045/git/trees/main?recursive=1
https://api.github.com/repos/simulation-optimization/PRS/git/trees/main?recursive=1
https://api.github.com/repos/daveckman/RS_after_Search/git/trees/master?recursive=1
https://api.github.com/repos/daveckman/RS_after_Search
https://api.github.com/repos/INFORMSJoC/2021.0333/git/trees/main?recursive=1
https://api.github.com/repos/INFORMSJoC/2022.0011/git/trees/main?recursive=1
https://github.com/INFORMSJoC/2022.0011/blob/main/simopt/directory.py
https://projects.scipy.org/scipylib/faq.html
https://cran.r-project.org/web/packages/multcomp/

[권고] 도입 우선순위는 D01의 고정 아카이브 → D06의 감사 기준 → D03의 탐색 재사용 반례(독자 재구현) → D04의 경쟁 배분 → D05의 실험 원장이다. D02는 이전 구현과 결과 비교용으로만 보존한다. 소프트웨어 설치가 허용된 별도 환경에서 아카이브를 고정하고 의존성 버전·해시·컴파일러·실행 로그를 기록한다. 공개 ZIP을 검토 없이 실행하거나 저자 README의 성능 숫자를 직접 제품 문서에 복사하지 않는다.

### 2.2 PyPRS에서 제공하는 네 가지 절차의 실제 인터페이스

Huang, Jiang, Zhong (2026), PyPRS: A Python Software Package for Parallel Ranking and Selection Procedures, INFORMS Journal on Computing, 온라인 2026-01-28, https://doi.org/10.1287/ijoc.2024.1045 . 아카이브 DOI https://doi.org/10.1287/ijoc.2024.1045.cd . README 및 소스: https://github.com/INFORMSJoC/2024.1045 .

| 절차 | 입력 계약 | 산출물 및 채택 제한 | 코드 |
|---|---|---|---|
| GSP | Stage 0/1 크기 n0,n1, Stage 2 반복 상한·평균 배분, α1+α2, δ | 고정 신뢰도 방식의 비교 후보. 단계 예산을 임의 중단하면 원래 보장 별도 검토 | https://github.com/INFORMSJoC/2024.1045/blob/main/src/Procedures/GSP.py |
| KT | δ, α, 그룹 크기 g, n0 | 그룹 내 탈락 및 최종 절차. 작은 family에서도 CRN 사용 조건·실행 비용 확인 | https://github.com/INFORMSJoC/2024.1045/blob/main/src/Procedures/KT.py |
| FBKT | 총 표본 예산 N, 초기 n0, 배분 φ | 고정 예산; 임의 설정의 95% PCS를 보장한다고 해석하지 않음 | https://github.com/INFORMSJoC/2024.1045/blob/main/src/Procedures/FBKT.py |
| PASS | n0, 증가량 Δ, 경계 상수 c, 종료 표본 크기, worker elimination | 여러 생존자 가능; good 집합의 false elimination과 unique best selection을 별개로 보고 | https://github.com/INFORMSJoC/2024.1045/blob/main/src/Procedures/PASS.py |
| 균등 배분 | N, reference seed, repeat, processors | k floor(N/k) 평가로 최고 평균 반환. 사용자 정의 예시이며 비교 대조군 | https://github.com/INFORMSJoC/2024.1045/blob/main/scripts/Equal%20Allocation.py |

입력값 출처 https://github.com/INFORMSJoC/2024.1045/blob/main/docs/Input%20Parameters.md . GSP: Ni, Ciocan, Henderson, Hunter (2017), Operations Research 65(3), 821–836, https://doi.org/10.1287/opre.2016.1577 . KT: Zhong, Hong (2022), Operations Research 70(1), 432–453, https://doi.org/10.1287/opre.2020.2065 . FBKT: Hong, Jiang, Zhong (2022), INFORMS Journal on Computing 34(6), 2930–2949, https://doi.org/10.1287/ijoc.2022.1221 . PASS: Pei, Nelson, Hunter, 온라인 2022, Operations Research 72(1), 336–354, https://doi.org/10.1287/opre.2022.2343 . PASS 논문은 대규모 후보에서 PCS 대신 기대 거짓 탈락률을 제어하는 대안을 제시한다. 이 목적은 작은 후보 가족에서 사용자가 요구한 false selection과 교환 가능한 것이 아니다.

[코드 확인] 이번에 GitHub로 직접 읽은 파일에서 다음을 확인했다.

- SampleGenerate의 run_simulation은 외부 함수에 후보 파라미터와 3성분 seed를 전달하고 관측 평균·횟수를 갱신하며 마지막 seed 성분을 1 증가시킨다. https://github.com/INFORMSJoC/2024.1045/blob/main/src/SampleGen/SampleGenerate.py
- GSP 및 KT, FBKT 소스에는 독립 스트림과 CRN 분기 seed 할당이 있다. 예를 들어 GSP의 비-CRN 분기는 첫 성분에 (replication−1)×k+후보 ID를 더하고, CRN 분기는 동일 macroreplication의 팔에 동일 시작 seed를 설정한다. 각 라운드의 seed offset도 검증 필요. 코드 URL은 위 표. **동일 seed를 주입하는 기능이 있다고 해서 각 절차의 증명과 같은 공분산 구조 또는 모든 CRN 옵션에서 원 보장이 성립한다고 단정하지 않는다.** 설정·절차·시뮬레이터 사건 매핑별 테스트가 필요하다.
- Equal Allocation은 N/k의 내림을 사용한다. N<k이면 관측이 0인 채 결과를 낼 수 있는 입력 경로가 함수 자체에서 막혀 있는지 확인되지 않았다(호출 상위 검증 여부 not found). workers가 빈 그룹인 경우, 중도 실패·NaN·tie·seed 범위도 방어시험을 추가한다. 위 코드는 무조건적인 production-ready 판정 대상이 아니다.
- 공식 출력은 SummaryResults.txt에 macro별 승자, 총 샘플, 계산시간, wall time, utilization을 저장한다. 상세 파일은 생존자 수 및 스테이지별 진행을 보존한다. 출력 설명은 10회 이상의 macroreplication에서 요약 95% CI를 계산한다고 기술한다. https://github.com/INFORMSJoC/2024.1045/blob/main/docs/Output.md . 우리에게 추가로 필요한 항목은 참 평균 provenance, 세계 블록 ID와 baseline cache ID, 선택 시점에 접근 가능한 정보, holdout manifest, 원시 paired 대비, 통계 오류 사건, 결측과 실패 처리이다. 이 계약을 내장하고 있다는 근거는 not found.

입수 순서(예시, 이번에는 실행하지 않음):

~~~sh
git clone https://github.com/INFORMSJoC/2024.1045.git pyprs-archive
cd pyprs-archive
git rev-parse HEAD
git rev-parse HEAD^{tree}
# 이 조사에서 읽은 tree: 889982f820c73fba31780613fb5deb956d77ae74
python -m venv .venv
# 운영체제별 venv 활성화 후
python -m pip install .
python -m pip freeze
# 공식 docs/How to Use PyPRS.md 와 GUI entry point를 확인한 뒤
PyPRS-GUI
~~~

pyproject.toml에 PyPRS 1.0.0, Python >=3.8, ray==2.44.1, mrg32k3a_numba==1.0.0 및 numpy/scipy/matplotlib가 기재되어 있고, PyPI 설명은 Python 3.10을 권장한다. 모든 OS에서 동일 작동 보장, dependency 완전 lock, 우리 macOS/WSL/폐쇄망 설치 성공: not found. https://github.com/INFORMSJoC/2024.1045/blob/main/pyproject.toml ; https://pypi.org/project/PyPRS/ ; https://github.com/INFORMSJoC/2024.1045/blob/main/docs/How%20to%20Use%20PyPRS.md .

구형 PRS의 README는 Java 1.8/Python 3.10/Spark 3.4.0/Windows·Debian 계열을 명시한다. 소스 공개는 권리 허가가 아니다. winutils.exe의 별도 공급망 검증 및 라이선스 not found. https://github.com/simulation-optimization/PRS ; https://api.github.com/repos/simulation-optimization/PRS . 신규 프로젝트 비교에 PyPRS 저널 스냅샷을 먼저 쓰는 이유다.

## 3. 가장 직접적인 공개 제조 벤치마크: TPMax_57624

### 3.1 인스턴스와 참값의 정의

세 직렬 스테이션에 지수 분포 처리시간, 첫 스테이션의 무한 작업 공급 및 이후 버퍼 제한이 있는 예제다. 각 서비스율 s_j>0(작업/시간), 버퍼 b_2,b_3>0(작업 수)을 양의 정수로 둔다. 합 제약은 s_1+s_2+s_3=L_1, b_2+b_3=L_2. 후보 수는 조합론에 따라

\[
k=\binom{L_1-1}{2}(L_2-1)
=\binom{49}{2}\times49=57,624\quad (L_1=L_2=50).
\]

관측값은 2,000 작업을 준비 구간으로 두고 이후 50개 완료까지의 시간으로 처리량을 측정한다. 코드의 인덱스는 0부터 시작하므로

\[
Y(x,\xi)=\frac{50}{E_{2049,3}-E_{1999,3}},\qquad \mu(x)=E_\xi[Y(x,\xi)].
\]

E는 세 번째 스테이션 완료 시간(시간 단위), ξ는 서비스 난수, Y는 작업/시간. 코드가 실제 측정하는 유한 표본의 기대 비율과 엄밀한 정상상태 처리량이 같다는 검증은 not found. 참 최적의 독립 고정밀 계산 및 그 표준오차 역시 이번에 확인한 공개 문서에서는 not found. 후보 참값 불확실성이 δ 이내 여부의 정답 판정에 영향을 줄 수 있으므로 별도 감사할 사항이다.

출처: https://github.com/INFORMSJoC/2024.1045/blob/main/docs/A%20Demo%20Application.md ; https://github.com/INFORMSJoC/2024.1045/blob/main/scripts/TPMax_57624_simulation_function.py ; https://github.com/INFORMSJoC/2024.1045/blob/main/scripts/Generate%20Alternatives%20Information%20File.py .

[권고] 57,624개를 첫 실행부터 전부 돌리지 않는다. 위 생성기를 L1=6,L2=4로 수정하면 30개 후보, L1=7,L2=5이면 60개 후보(자체 조합 계산)로 줄일 수 있다. 단, 원 논문의 고정밀 참값이나 최선 성과를 축소판의 참값으로 쓰지 않는다. 모든 후보를 독립 장기 평가해 격차와 참값 불확실성을 만들고, 순위 동률 및 거의 동률 셀을 찾은 뒤 별도 seed로 알고리즘을 비교한다. 물류의 부품 동시성, 트럭·도크 경합, 작지 마감, 비용 장부, 고장 상태는 이 예제에 없으므로 실제 물류 타당화가 아니라 선택기와 호출 계약의 준실물 시험이다.

### 3.2 공개된 결과 크기와 수치: 기존 조사에 없던 재현 증거

공식 데모 문서와 API tree에서 읽은 값. 문서의 PCS는 허용 오차 이내의 참 평균을 성공으로 판정한다고 직접 설명한다. 아래 PGS 열은 원문의 PCS 라벨을 정의에 맞게 고쳐 적었다. PASS는 복수 생존자 평균이므로 해당 값 not found.

| 절차 | 저자 보고 δ-good 비율 [표시 95% CI] | 평균 총 관측(모든 후보의 simulation sample 합) | wall-clock 초 | ZIP 바이트 |
|---|---:|---:|---:|---:|
| GSP | 1.00 [1.00,1.00] | 12,318,493.35 | 178.73 | 444,534 |
| KT | 1.00 [1.00,1.00] | 6,170,721.28 | 89.65 | 286,587 |
| FBKT | 1.00 [1.00,1.00] | 4,704,528.00 | 57.75 | 299,107 |
| PASS | not found; 생존자 평균 15.55 | 4,257,076.63 | 209.19 | 98,973,280 |
| 균등 배분 | 0.76 [0.68,0.84] | 5,070,912.00 | 80.12 | 4,968 |

문서상 실험 환경: Xeon Gold 6248R 24코어 두 개, RAM 128 GB, Windows 10 Pro. 실제 사용 worker 수, δ 수치, macro 반복 수, 참 최적값의 산출 provenance는 읽은 텍스트와 API tree에서 not found. GUI 스크린샷/ZIP 안의 내용에서 확인될 수 있으나 이번 조사에서는 ZIP 파일 크기 및 링크까지만 검증했다. 원시 ZIP 압축 해제·재현 실행은 하지 않았다. 수치 출처 https://github.com/INFORMSJoC/2024.1045/blob/main/docs/A%20Demo%20Application.md ; https://api.github.com/repos/INFORMSJoC/2024.1045/git/trees/main?recursive=1 .

다운로드 가능한 결과 경로:
- https://github.com/INFORMSJoC/2024.1045/blob/main/results/GSP%20Results.zip
- https://github.com/INFORMSJoC/2024.1045/blob/main/results/KT%20Results.zip
- https://github.com/INFORMSJoC/2024.1045/blob/main/results/FBKT%20Results.zip
- https://github.com/INFORMSJoC/2024.1045/blob/main/results/PASS%20Results.zip
- https://github.com/INFORMSJoC/2024.1045/blob/main/results/Equal%20Allocation%20Results.zip

[문서 결함 확인, 판정 유보] 같은 GSP 표에는 총 시뮬레이션 시간 평균 6,395.47초와 95% CI [6,799.03, 7,071.92]가 병기되어 있다. 대칭 평균 신뢰구간의 중심과 양립하지 않는다. 어느 수치가 맞는지는 not found; 위 표에서는 이 항목을 제외했다. 또한 데모가 1.00 [1.00,1.00]으로 표시한 PGS 구간을 유한 반복에서의 정확 이항 구간으로 해석해서는 안 된다. 유한한 M회 모두 성공했다면 양측 95% Clopper-Pearson 하한은 (0.025)^(1/M)<1이다. 원 문서의 구간 방식 및 반복 수 not found. 이는 원 저자 결과를 무효화하는 주장이 아니라 인용할 지표와 정밀도를 다시 확인해야 하는 이유다. 출처: 위 데모 URL; C. J. Clopper, E. S. Pearson (1934), Biometrika 26(4):404–413의 구현 설명 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html .

계산량은 시스템별 실제 평가의 시간을 별개로 측정한다. 벤치마크의 수백만 관측·수십 초를 내부 AMS의 약 79초 평가로 직접 이전할 수 없다. 동일 후보 수·평균 차·분산·분포·CRN·하드웨어·예산 조건에서만 비교한다. 특히 FBKT의 이론은 큰 k에 대한 예산 성장률 결과이지 이 데모 하나에서 임의 배포 문제의 PGS=1을 보장하는 것이 아니다. https://pubsonline.informs.org/doi/10.1287/ijoc.2022.1221 .

## 4. 선택 편향을 재현하는 공개 패키지와 상위 후보 선택

### 4.1 RS_after_Search: 후보 family 자체가 선택 데이터에 의해 바뀌는 경우

David J. Eckman, Shane G. Henderson (2018), Reusing Search Data in Ranking and Selection: What Could Possibly Go Wrong?, ACM Transactions on Modeling and Computer Simulation 28(3), Article 18. 저자 논문 목록 https://eckman.engr.tamu.edu/research-2/ ; 공개 스크립트 https://github.com/daveckman/RS_after_Search ; 독립 RCR 보고서 서지 https://doi.org/10.1145/3185337 . RCR의 기관 초록은 탐색 자료의 조건부 의존성과 보장 손상 재현을 연구 대상으로 확인한다. RCR 자체의 수치표와 실행 로그는 not found.

아카이브 tree SHA 804e5dc3076667a829487e4ffdf0230346db9f2d. MATLAB Scripts/README.txt, makePlots.m, AdvSearch.m, AdvSearchRinott.m, RealSearch.m, RealSearchLog.m, h 상수 계산 스크립트와 텍스트 상수 목록 및 Figures를 확인했다. 원 논문의 그림을 그릴 수 있는 자료 구조이다. 입수: git clone https://github.com/daveckman/RS_after_Search.git 후 Scripts 폴더의 README 및 MATLAB 환경 확인. 출처: https://api.github.com/repos/daveckman/RS_after_Search/git/trees/master?recursive=1 ; https://github.com/daveckman/RS_after_Search/blob/master/Scripts/README.txt .

[코드 확인] AdvSearchRinott.m의 탐색은 현재 진짜 최선과 관측 최선이 일치하면 진짜 평균이 δ 높은 새 팔을 추가하고, 일치하지 않으면 δ 낮은 새 팔을 추가한다. 초기 n0개 정규 표본, 공통 분산, Rinott 상수 h를 사용하여 N=max(n0,ceil(h²S²/δ²))까지 추가 관측한다. 이 시험은 진실을 알고 있는 적대적 생성기이다. 현실 정책이 미래의 참 평균을 알고 있다는 주장과 다르다. 소스 https://github.com/daveckman/RS_after_Search/blob/master/Scripts/AdvSearchRinott.m .

이 생성 규칙은 단순한 32팔 고정 벤치마크로 잡지 못하는 결함을 겨냥한다. 예를 들어 AMS에서 과거 센서·비용 성과를 보고 다음 레버의 후보 family를 생성하는 상황을 탐색과 선택의 독립 여부로 나눠 시험한다. 무작위 후보 목록과 관측 성과에 따른 후보 목록을 분리한다. 원 코드는 MATLAB이고 라이선스 명시 not found; 따라서 코드 자체를 제품에 복사하지 않고 논문의 공개 아이디어에 따라 독립 재구현한다. 이번에 이 MATLAB 패키지를 실행한 실제 PCS 수치, 재현 seed, 의존성 버전: not found.

### 4.2 Top-m Selection: 후보를 하나로 줄이기 전 생존 집합

Gongbo Zhang, Yijie Peng, Jianghua Zhang, Enlu Zhou (2023), Asymptotically Optimal Sampling Policy for Selecting Top-m Alternatives, INFORMS Journal on Computing 35(6):1261–1285. 논문 https://doi.org/10.1287/ijoc.2021.0333 ; 코드 DOI https://doi.org/10.1287/ijoc.2021.0333.cd ; 저널 고정판 https://github.com/INFORMSJoC/2021.0333 . 저널 고정판 라이선스 MIT. 개발판은 별도 BSD-3-Clause https://github.com/gongbozhang-pku/Top-m-Selection .

저널 tree dfd61b641f5f0430c1c34f49b8223bd686d3cec7에서 .mat 결과 10개를 확인했다. Exp1~4 EOC/IPCS 및 evacuation EOC/PCS 파일이다. 예: Exp4EOC.mat 7,038,893 B, Exp4IPCS.mat 2,267,590 B, evacuationPCS.mat 230 B. 전체 결과를 실제 MATLAB로 분석한 수치 not found. 압축/바이너리 파일을 읽지 못했으므로 평균 PCS 그래프의 값을 추정하지 않았다. 아카이브 README는 고정 난수 seed가 없어 재현 결과에 차이가 날 수 있다고 명시하며 실험용 코드의 효율/일반성 한계도 경고한다. https://github.com/INFORMSJoC/2021.0333 ; https://api.github.com/repos/INFORMSJoC/2021.0333/git/trees/main?recursive=1 .

[코드 확인] 개발판의 App/Non-normal/Queueing/truevalue.m은 두 단계 큐에 10가지 배분(11:20,20:11)을 두고 각각 1,000,000회 관측하여 평균과 분산을 추정한다. 총 10,000,000개의 관측(코드 곱셈). 이 추정치는 정확한 해가 아니라 독립 표준오차가 있는 proxy truth이며, 후보 간 간격이 작은 경우 참 순위를 틀릴 수 있다. 이 규모를 실제 고비용 시뮬레이션에서 재사용해야 한다는 결론은 아니다. 출처 https://github.com/gongbozhang-pku/Top-m-Selection/blob/main/App/Non-normal/Queueing/truevalue.m ; https://github.com/gongbozhang-pku/Top-m-Selection .

상위 m개를 고른 집합 \(\widehat T_m\), 진짜 상위 m 집합 \(T_m\)에서 동률 처리가 고정된 경우 집합 성공률 \(P(\widehat T_m=T_m)\), recall \(E[|\widehat T_m\cap T_m|/m]\)를 구별한다. 이는 본 보고서의 집합 평가 정의이다. m>1에서 recall이 높은 것과 완전히 동일한 집합을 뽑는 것, 이후 단일 승자의 PGS는 세 지표가 다르다. 근거 논문의 상위 집합 목적과 asymptotic allocation: https://pubsonline.informs.org/doi/abs/10.1287/ijoc.2021.0333 . 점근 최적성이 고정 소규모 표본·공유 기준·희귀 충격에서 95% 보장이라는 주장은 not found.

## 5. 후평가 구조·통계 도구·응용 공개 데이터

### 5.1 SimOpt: solver 실행과 해의 진짜 성과 평가를 분리

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), SimOpt: A Testbed for Simulation-Optimization Experiments, INFORMS Journal on Computing 35(2), 495–508. https://doi.org/10.1287/ijoc.2023.1273 . 저널 아카이브는 https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 . 개발판과 동결판을 섞지 않는다.

공개 고정판 README가 제시한 실제 예제는 Random Search를 CNTNEWS-1에 macro 10회 실행한 뒤 각 권고 해에 postrep 200회 및 init/opt normalization을 하는 것이다. 원문의 수치를 설계 예로만 사용한다. 아래와 같이 API를 통해 탐색 예산과 후평가를 구분할 수 있다.

~~~python
# 동결판 README의 API 사용 예시를 본 보고서에서 축약
from simopt import experiment_base
e = experiment_base.ProblemSolver("RNDSRCH", "CNTNEWS-1")
e.run(n_macroreps=10)
e.post_replicate(n_postreps=200)
experiment_base.post_normalize([e], n_postreps_init_opt=200)
e.log_experiment_results()
~~~

입수: 아카이브에 있는 v1.0.0 wheel 또는 소스, 의존성을 맞춰 설치한다. data_farming_experiments 폴더에 CSV와 factor 설계 TXT, results/raw_data와 plots 등 저장구조가 있다. tree SHA 38a2fc9053934bf1e23d601cc07fe507532db15e. 위 10/200은 공식 예시이며 적절한 검정력 보장값이 아니다. 19개 problem 중 DUALSOURCING-1, SSCONT-1, MM1-1, NETWORK-1 등을 낮은 비용의 가교 시험으로 추천한다. KN/GSP/KT를 이 고정판 자체의 built-in solver로 지칭하지 않는다. 출처: https://github.com/INFORMSJoC/2022.0011 ; https://github.com/INFORMSJoC/2022.0011/blob/main/simopt/directory.py ; https://api.github.com/repos/INFORMSJoC/2022.0011/git/trees/main?recursive=1 .

또 다른 논문 Diagnostic Tools for Evaluating and Comparing Simulation-Optimization Algorithms, Eckman, Henderson, Shashaani (2023), INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2022.1261 는 2수준 simulation·bootstrap에 대한 근거를 제공하고 저자 자료 주소 https://doi.org/10.5281/zenodo.7329235 를 제시한다. 이번 별도 저장소 경로 읽기는 404; 해당 추가 자료의 크기·라이선스·실행 성공 not found. 위 동결판 SimOpt로 확인 가능한 범위와 구별한다.

### 5.2 검증 가능한 통계 코드: 다중비교의 잘못된 재사용을 방지

| 도구/공식 | 사용할 시험 | 쓰면 안 되는 상황 및 소스 |
|---|---|---|
| scipy.stats.dunnett | 독립 정규, 동분산 그룹의 공통 control 다중 비교 및 CI 대조시험 | 공통 시드가 팔 사이를 연결한 paired 구조에 그대로 적용하지 말 것. 독립성 가정이 공식 문서에 명시. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html |
| scipy.stats.bootstrap(paired=True) | 동일 인덱스로 baseline과 후보 배열을 재표집해 세계 단위 짝 보존 | 이벤트/틱을 독립 재표집하거나 후보별로 다른 인덱스 추출 금지. 희귀 대손실이 표본에 아예 없을 때 복원된다는 보장 없음. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html |
| scipy.stats.binomtest 및 proportion_ci(method="exact") | macro별 거짓 선택/거짓 승인 이항 분모와 정확 구간 | 독립 macro가 아닐 때 일반 이항 구간은 부적절. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html |
| R multcomp | block 고정효과 또는 적절한 공분산 모형에 대해 사전 선언된 대비의 동시 추론 독립 대조 구현 | arbitrary adaptive stopping, cluster 오명세에 대한 자동 보장 아님. https://cran.r-project.org/web/packages/multcomp/ |

Dunnett 원 논문 Charles W. Dunnett (1955), JASA 50(272), 1096–1121, https://doi.org/10.1080/01621459.1955.10501294 . SciPy 라이선스 출처 https://projects.scipy.org/scipylib/faq.html . 이 두 언어 구현을 독립 체크 경로로 써도 동일한 모형 가정으로 틀릴 수 있음을 유의한다.

### 5.3 실제 도메인에 가깝지만 통계 검증과 역할이 다른 데이터·대회

| ID | 공개 자료, 입수 방법 | 라이선스 / 크기 | 재사용 가능 / 불가능 |
|---|---|---|---|
| D08 | EURO Meets NeurIPS 2022 Vehicle Routing Competition. quickstart clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 공식 https://euro-neurips-vrp-2022.challenges.ortec.com/ | 코드 MIT, instances CC BY-NC 4.0. tree에서 루트 instances의 .txt 250개 확인. 전체 3,553 blobs, 237,793,535 B(전체 tree 파일의 크기 합, 데이터 단독 크기 아님) | 공개 baseline/online 요청/숨겨진 평가 계약. 우리 부품 조립·실물 공장의 배차 비용 및 R&S PCS는 못함 |
| D09 | AI4I 2020 Predictive Maintenance Dataset, UCI 다운로드 또는 fetch_ucirepo(id=601), https://archive.ics.uci.edu/dataset/601/ai4i ; https://doi.org/10.24432/C5HS5C | CC BY 4.0. 10,000행, 14열(6 입력 feature, ID·라벨 별도), CSV 509.8 KB, 합성 데이터 | 고장 라벨 분리·과표집·분모·데이터 무결성 검사. 유지보수 정책의 반사실 결과, 비용·고장 소실 시점·실제 배포 빈도는 없음 |

D08 대회는 Kool, Bliek, Numeroso, Reijnen, Refaei Afshar, Zhang, Catshoek, Tierney, Uchoa, Vidal, Gromicho (2022), EURO Meets NeurIPS 2022 Vehicle Routing Competition, NeurIPS 워크숍 대회 공식 규칙/사이트 https://ortec.github.io/euro-neurips-vrp-2022/ . 예선 공개 순위표는 일부 숨겨진 인스턴스에서 계산되고, 상위 10개가 추가 숨겨진 시험 세트에서 결승 평가된다. 공개 순위표를 여러 번 보고 튜닝했다는 사실과 최종 확증을 분리한 사례다. 이 결승 인스턴스의 현재 배포 위치/총 수 및 독립 시드 수는 not found. 이미 공개된 250개를 지금 새 홀드아웃이라 부르면 안 된다.

코드 및 데이터 LICENSE를 각각 직접 확인했다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/LICENSE ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/instances/LICENSE ; tree 확인 https://api.github.com/repos/ortec/euro-neurips-vrp-2022-quickstart/git/trees/main?recursive=1 (tree SHA 77a1a24e6b30baf3aab8931c020302c3975ca77e). 데이터가 CC BY-NC이므로 상업적 용도/제품 배포 전 별도 허가 검토. 라이선스 원문 https://creativecommons.org/licenses/by-nc/4.0/ . 이 자료를 사내 제품에 자동 편입하지 않는다.

[코드 확인] environment.py는 기본 seed=1, 기본 epoch 제한 120초, 한 epoch 3600초, epoch당 최대 신규 요청 100개를 사용하며 seed를 명시하지 않은 반복 reset은 같은 기본 seed를 쓰므로 경고한다. README에서 hindsight oracle을 미래 요청을 미리 보는 비유효 전략으로 분류한다. 실제 온라인 solver는 현재 epoch 정보를 사용한다. 검증에 특히 유용한 두 가지: 같은 seed=1의 반복 실행을 독립 사례로 세는 결함을 탐지하고, 미래를 읽는 정책을 배포 가능 승자로 등록하는 결함을 막는다. 출처 https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

예시 실행(원 README의 실행 형태, 이번 미실행):
~~~sh
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
cd euro-neurips-vrp-2022-quickstart
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --instance_seed 1 --epoch_tlim 5 -- ./run.sh
~~~
5초는 개발 예시 제한이며 대회 결승/우리 시스템의 실제 예산이 아니다. 동적 라우팅 요청 세계별 baseline 대비를 만든 뒤 인스턴스 ID와 요청 seed를 분리하여 저장한다. 라우팅 자체의 개선율을 공장의 총비용 개선율로 이전할 근거 not found.

D09의 소개 논문은 S. Matzka (2020), Explainable Artificial Intelligence for Predictive Maintenance Applications, International Conference on Artificial Intelligence for Industries, UCI 자료 https://archive.ics.uci.edu/dataset/601/ai4i . 온도(K), 회전수(rpm), 토크(N·m), 공구 마모(min), 품질 유형과 5개 실패 유형 라벨을 포함한다. UCI 원 설명이 온도 등의 랜덤워크 생성 규칙을 기술하므로 모든 행을 독립 공장/고장 사건으로 취급하지 않는다. 생성기의 입력 분포는 실제 TAKT 배포 분포와 다르다. 이 원본은 이번에 다운로드하여 CSV 행별 검산하지 않았다. 라벨 OR 관계의 실제 불일치 수, 중복, 정확한 배포 고장 빈도: not found(공식 설명만 확인). 따라서 ingest 시 다음 체크를 수행한다.

\[
m_{\rm inconsistent}=\sum_{r=1}^{N}\mathbf1[F_r\ne \max_{j=1,\dots,5}F_{rj}],
\]
여기서 \(F_r\)는 전체 실패 이진 라벨, \(F_{rj}\)는 유형 라벨, N=10,000행. 원본 라벨을 몰래 수정하지 말고 불일치 원장과 수정 버전을 분리한다. 정비 레버 효과·수리 결과가 없는 정적/시계열 데이터에서 정비 정책의 기대 개선을 반사실적으로 추정할 근거는 not found. D09는 희귀 고장 층화, 라벨 누출, 불균형 보고의 테스트 입력이지 R&S의 참 성과 데이터셋이 아니다.

## 6. 공개 자산을 우리 통계 계약에 연결하는 최소 수식

기존 문서의 이론을 반복하기보다는 검증기의 입력/출력 정의만 명시한다. 확립된 통계 용어의 근거: https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 ; https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; Eckman & Henderson (2021), ACM TOMACS 31(2), Article 7, https://doi.org/10.1145/3432754 .

### 6.1 배포 모집단과 독립 단위

비용을 최소화할 때 양의 개선 \(D_{isb}=C_{0sb}-C_{isb}\). i는 후보(1..k), 0 기준판, s는 판×부하×고장 층, b는 독립 외생 세계 블록, C는 비용 단위/실행. 사전에 정한 배포 비중 \(w_s\ge0,\sum_s w_s=1\). 독립 층별 표본에서

\[
\widehat\Delta_i=\sum_s w_s\bar D_{is},\quad
\widehat{\operatorname{Var}}(\widehat\Delta_i)=\sum_s w_s^2 S_{is}^2/n_s.
\]

\(n_s\)는 시드 블록 수, S²는 해당 층 대비의 표본분산(비용 단위²). 층 간 세계가 연결되면 공분산항을 포함하거나 세계 벡터 전체를 분석한다. 정시율은 due-in-horizon 작지 전체를 분모로 둔 비율 차(0–1 또는 %p), 고장 해결은 사전 정의된 scorable 사건 전부를 분모로 사용한다. 사용자 제공 프로젝트 정의이며 공개 URL not found. 수식은 선형 기대값/독립 표본평균 분산의 항등식. CRN 근거 위 1995년 논문 및 https://doi.org/10.1287/opre.50.6.1073.358 .

공유 baseline의 paired 차분 공분산은
\[
\operatorname{Cov}(D_i,D_j)=\sigma_{00}-\sigma_{0j}-\sigma_{i0}+\sigma_{ij}.
\]
같은 독립 블록에서 추정해야 한다. 후보 간 차 D_i-D_j=C_j-C_i이므로 공통 기준이 상쇄되어도 각 후보의 baseline 대비 검정은 상관되어 있다. 틱·주문·동일 snapshot의 분기는 독립 블록으로 세지 않는다.

[권고] 가중치 출처·버전, scenario_id, world_id, seed_block_id, baseline_hash, candidate_hash, execution_id를 저장한다. \(w_s\) 미확인 시 균등 스트레스 시험 결과와 층별 효과만 공개하고 배포 전체 개선은 not found로 둔다. 1% 고장을 50% 주입하는 식의 의도적 과표집은 좋은 스트레스 시험이지만 50%를 배포 가중치로 사용할 수 없다.

### 6.2 선택 목표 및 동시 구간의 실행 검사

\[
\mu_*=\max_i\Delta_i,\quad I=A(\mathcal F_{\rm sel}),\quad
PCS=P(\Delta_I=\mu_*),\quad PGS_\delta=P(\mu_*-\Delta_I\le\delta).
\]
δ는 실질적으로 허용되는 비용 단위/실행 또는 %p 차, \(\mathcal F_{\rm sel}\)은 선택자가 열람한 정보. 고정 IZ 방식의 PCS 선언은 유일 최선과 차순위 격차가 적어도 δ인 preference zone 조건을 명시한다. 모든 팔이 동일할 경우 PCS/PGS는 참 동률을 인정하면 1이며 오류율 측정 대상은 거짓 우월성/거짓 채택이다. ε 이내 충분히 좋은 해와 유일 참 최선은 다르다. PASS에서 관심 있는 good 집합 G의 탈락 비율은 \(E[|G\setminus Q|/|G|]\), Q는 살아남은 집합, G 비어 있는 사례는 별도 처리. 이것도 선택 오류와 다른 목적이다. 근거 https://doi.org/10.1145/3432754 ; https://doi.org/10.1287/opre.2022.2343 .

사전 고정 가족 k와 독립 정규 paired 블록 n에서 Bonferroni 양측 동시구간의 간단한 독립 기준 구현:

\[
\bar D_i\ \pm\ t_{1-\alpha/(2k),n-1}\frac{S_i}{\sqrt n}.
\]

t는 Student t 분위수, α는 가족 오류 예산, S는 paired 표준편차. 유효한 주변 구간들의 합집합 상한으로 상관을 임의 허용하나, paired 블록 자체가 독립이라는 조건은 그대로 필요하다. 모든 후보 쌍을 보고하는 가족이면 비교 수를 \(k(k-1)/2\)로, baseline 대비까지 포함하면 \(k(k+1)/2\)로 다시 지정한다. 이 쌍 구간으로 각 후보와 나머지 중 최선의 차 범위를 보수적으로 만들 수 있다(동일 simultaneous event에서 각 대비의 min). 이를 KN이나 Matejcik–Nelson의 원 구현이라고 부르지 않는다. 출처 https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm ; https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 . 순차 중간 결과를 보고 중단하면 고정 n 구간의 nominal 보장이 자동 적용되지 않으므로, fixed design 검증과 sequential procedure 검증을 분리한다.

선택 낙관량은
\[
B_{\rm sel}=E[\widehat\Delta_I^{S}-\Delta_I],\qquad
B_H=E[\widehat\Delta_I^{H}-\Delta_I]=0
\]
(후자: H 독립, I 선택 정보에만 가측, 고정 승자의 holdout 표본평균이 불편일 때). 비용 최소화 기준이 아니라 개선 최대화 부호이다. 최종 채택된 것만 골라 보고한 조건부 편향은 독립 H라도 다시 생길 수 있으므로 모든 H 실패와 보류를 원장에 남긴다. Optimizer's curse: Smith & Winkler (2006), Management Science 52(3):311–322, https://doi.org/10.1287/mnsc.1050.0451 ; 탐색 재사용 반례 코드 https://github.com/daveckman/RS_after_Search .

### 6.3 오류율 감사(매크로 반복을 독립 단위로)

참 평균을 알고 있는 셀에서 완전한 선택+확증 절차를 M번 실행한다. 오류 사건을 분리한다.
\[
E^{CS}_r=\mathbf1[\Delta_{I_r}<\mu_*],\quad
E^{GS}_r=\mathbf1[\mu_*-\Delta_{I_r}>\delta],\quad
E^{FA}_r=\mathbf1[A_r=1,\Delta_{I_r}\le m],
\]
여기서 A는 채택 여부, m은 최소 개선 계약(비용 단위/실행). 유일 최선 IZ 밖/경계에서 CS 오류를 평가, 전체 범위에는 GS 오류 평가. FA는 모든 macro를 분모로 하는 무조건 거짓 채택률. 승인된 것 중 오류 비율(분모 승인 수)과 다르다. \( \hat p=x/M,\ x=\sum E_r\). 여러 셀 J개를 공동 판정할 때 각 셀의 양측 정확 이항 구간 꼬리 \(a/(2J)\)를 사용한다.

\[
L=F^{-1}_{\mathrm{Beta}(x,M-x+1)}(a/(2J)),\quad
U=F^{-1}_{\mathrm{Beta}(x+1,M-x)}(1-a/(2J)).
\]
x=0이면 L=0, x=M이면 U=1. 선언 cap p0에 대해 L>p0이면 해당 보장 주장 기각, U≤p0이면 해당 셀 통과, 그 외 불확정. 이항 구간 근거 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html ; Bonferroni 근거 https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm . 이것은 본 보고서의 감사 판정 계약 제안이며 유한 suite로 임의 분포 전체의 보장을 증명하는 정리는 아니다.

## 7. 신규 합성 벤치마크 실제 실행: 균등 배분 vs 단계별 탈락

기존 일반 조사에서 32팔 고정 표본과 holdout을 이미 비교했다. 여기서는 공개 PyPRS의 equal allocation 및 fixed-budget tournament에 영감을 받아 **같은 후보 평가 예산을 갖는 두 배분법**을 독립적으로 구현하고 비교했다. 아래 SH는 본 보고서의 successive-halving형 휴리스틱이며 PyPRS FBKT/KT 소스를 실행하거나 재현한 것이 아니다. 실제 TAKT도 실행하지 않았다. 환경 NumPy 2.3.5, SciPy 1.17.0, Python. 구현과 데이터 생성법을 모두 공개한다. 수치 출처는 아래 재현 코드 실행(자체 실험), 도구의 CI 정의 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html ; 비교 자산 https://github.com/INFORMSJoC/2024.1045/blob/main/scripts/Equal%20Allocation.py ; https://doi.org/10.1287/ijoc.2022.1221 .

### 7.1 봉인 계약과 모형

- k=32 후보와 기준판. 정규 모형에서 표준정규 공통 충격 Z와 독립 잔차 ε를 둔다. Y0=√ρ Z+√(1−ρ)ε0, Yi=μi+√ρ Z+√(1−ρ)εi. 개선량 D=Yi−Y0=μi+√(1−ρ)(εi−ε0). 공통 충격은 상쇄되어 코드에서 직접 D 생성. ρ=0 또는 .7은 원래 Yi,Yj의 상관이며 대비끼리의 상관은 기본 정규 동분산 셀에서 0.5이다. D의 분산은 2(1−ρ), 비용 단위².
- 합성 평균 equal(모두 0), near(팔 1만 .08), gap(팔 1만 .4 또는 .48), rare(모두 참 평균 0이되 팔 1에 추가 충격 .5−100B, B~Bernoulli(.005)). 희귀 셀 충격 기대는 .5−100×.005=0. 유한 모멘트가 있는 비대칭 극단 충격이며 멱법칙·무한 분산의 수학적 heavy tail 자체는 아니다. 실제 중단 비용에서의 꼬리 조건을 별개 검증.
- δ=.4, IZ preference zone은 gap≥δ, PGS success는 regret≤δ(경계 포함). gap=.4에서는 나머지 모두 δ-good이므로 PGS=1이어도 PCS가 낮을 수 있다.
- M=5,000 독립 macro 반복/셀, 6개 모형 × 2개 배분 = 12 셀. 선택/확증 seed root를 분리 spawn하고 셀별 root 330500+2j+z를 사용한다. 동일 조건의 EA와 SH는 서로 독립 macro이므로 두 방법 차의 paired CI라고 부르지 않는다.
- EA: 후보당 30 관측, 총 960 후보-세계 평가, baseline 30회. SH: 32→16→8→4→2→1의 순서로 생존자에게 매 라운드 새 블록 6,12,24,48,96개를 각각 할당, 누적 평균 상위 절반 생존. 총 후보 관측 960, baseline 186회. 동일 후보 평가 예산이지만 baseline 캐시 포함 총 평가 EA=990, SH=1,146. 선택된 팔의 표본 수 EA 30, SH 186.
- 잠정 승자와 기준판을 H=120개 미사용 블록으로 확증. 기준 포함 추가 240회, 총 EA=1,230, SH=1,386 평가/매크로. 실제 물류/AMS 예산이 아니라 합성 숫자. 비용/실행시간이 후보별로 다르면 동일 B라도 wall time이 같지 않다. 참고 PyPRS의 별도 total sample/wall time 보고: https://github.com/INFORMSJoC/2024.1045/blob/main/docs/Output.md .
- H 일측 하한 \(\bar D_H-t_{.975,119}S_H/\sqrt{120}\)이 m=0보다 큰 경우 채택. 운영 α_H=.025, 감사 cap=.05(통계 검정과 감사 여유 분리), 양측 95% CI coverage도 기록. 정확 PCS 오류는 unique best gap≥.4인 6개 셀에서 감사. 거짓 승인 12셀과 CS 오류 6셀, 총 J=18, family audit a=.05. 표본 수를 결과를 보고 변경하지 않았다. 예산이 확정되었다는 뜻은 사용자 실제 계약이 아니라 이 시험의 규칙이 고정되어 있다는 뜻이다.

### 7.2 결과(실제 실행)

M=5,000 공통 분모. count를 보존해 비율을 다시 계산할 수 있게 했다. bias는 비용 단위/실행이며 항상 채택된 경우만 골라 계산한 것이 아니라 모든 macro 평균이다.

| 셀 (gap,ρ) | 방법 | PCS 성공 수 | δ-good 성공 수 | 채택 수 | 거짓 채택 수 | H 95% CI coverage 수 | 선택 bias | H bias |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| equal(0,0) | EA | 5000 | 5000 | 122 | 122 | 4758 | .3796 | .0024 |
| equal(0,0) | SH | 5000 | 5000 | 155 | 155 | 4741 | .1065 | .0040 |
| near(.08,.7) | EA | 669 | 5000 | 232 | 114 | 4747 | .2015 | .0000 |
| near(.08,.7) | SH | 1240 | 5000 | 344 | 90 | 4761 | .0520 | .0012 |
| gap(.4,0) | EA | 2753 | 5000 | 2441 | 57 | 4750 | .2498 | .0009 |
| gap(.4,0) | SH | 3755 | 5000 | 3285 | 31 | 4773 | .0332 | -.0023 |
| gap(.4,.7) | EA | 4787 | 5000 | 4793 | 6 | 4761 | .0185 | -.0004 |
| gap(.4,.7) | SH | 4776 | 5000 | 4784 | 8 | 4770 | .0036 | -.0011 |
| gap(.48,.7) | EA | 4964 | 4964 | 4967 | 3 | 4771 | .0048 | .0004 |
| gap(.48,.7) | SH | 4901 | 4901 | 4904 | 3 | 4740 | .0017 | .0009 |
| rare(0,.7) | EA | 5000 | 5000 | 2358 | 2358 | 2620 | .4562 | .0061 |
| rare(0,.7) | SH | 5000 | 5000 | 1188 | 1188 | 3738 | .2235 | .0041 |

자체 계산: near 정확 PCS 13.38%, 24.80%이나 모든 팔이 허용 δ 이내여서 PGS=100%. gap(.4,0)의 정확 PCS는 EA 55.06%, SH 75.10%; 같은 gap에 원 출력 CRN ρ=.7이면 각각 95.74%, 95.52%. 이 시험에서는 SH가 모든 모형에서 우월하지 않다. .48,.7에서는 EA가 오히려 99.28% vs 98.02%이다. 기준판 평가비까지 포함하면 선택 예산도 SH가 더 크므로 동일 총 비용 우위라고 말하지 않는다.

희귀 셀의 참 평균은 0. H 평균 bias는 거의 0이지만 거짓 채택 EA 47.16%, SH 23.76%이다. 독립 holdout은 선택 추정 편향을 분리하지만 heavy skew에서 t 구간 자체가 유효하다는 보장은 아니다. 팔 1을 선택했을 때 H 120회 모두에서 충격이 관측되지 않을 확률은 \(.995^{120}\approx .548\) (자체 계산). 이때 모형은 거의 항상 이득을 주는 것처럼 보인다. 이 값은 실제 고장율이 아니다. 고장 발생을 강제로 층화해서 손실의 조건부 평균과 배포 빈도를 별도로 추정하거나, 유계 지원/모멘트 가정에 맞는 강건 추론을 검토한다. 실제 배포 빈도 및 물리적 최대 손실 not found.

### 7.3 오류율 승인 감사

정확 CS error는 gap≥δ인 경우만 감사한다. equal/rare는 모두 동률, near는 IZ 내부라 해당 claim을 시험하지 않는다. 동시 95% CP 구간을 퍼센트로 표시.

| 셀 | 방법 | 거짓 승인률 x/M [동시 CI %] | 거짓 승인 판정 | 정확 선택 실패율 x/M [동시 CI %] | 5% PCS 오류 cap에 대한 판정 |
|---|---|---|---|---|---|
| equal 0 | EA | 122/5000 [1.837,3.165] | 셀 통과 | 해당 없음 | 해당 없음 |
| equal 0 | SH | 155/5000 [2.416,3.904] | 셀 통과 | 해당 없음 | 해당 없음 |
| near .7 | EA | 114/5000 [1.699,2.984] | 셀 통과 | 해당 없음 | 해당 없음 |
| near .7 | SH | 90/5000 [1.288,2.436] | 셀 통과 | 해당 없음 | 해당 없음 |
| gap .4,0 | EA | 57/5000 [.742,1.665] | 셀 통과 | 2247/5000 [42.833,47.060] | 기각 |
| gap .4,0 | SH | 31/5000 [.339,1.030] | 셀 통과 | 1245/5000 [23.093,26.770] | 기각 |
| gap .4,.7 | EA | 6/5000 [.024,.351] | 셀 통과 | 213/5000 [3.454,5.183] | 불확정 |
| gap .4,.7 | SH | 8/5000 [.042,.412] | 셀 통과 | 224/5000 [3.653,5.424] | 불확정 |
| gap .48,.7 | EA | 3/5000 [.004,.253] | 셀 통과 | 36/5000 [.414,1.155] | 셀 통과 |
| gap .48,.7 | SH | 3/5000 [.004,.253] | 셀 통과 | 99/5000 [1.441,2.643] | 셀 통과 |
| rare .7 | EA | 2358/5000 [45.043,49.284] | 기각 | 해당 없음 | 해당 없음 |
| rare .7 | SH | 1188/5000 [21.984,25.603] | 기각 | 해당 없음 | 해당 없음 |

두 방법은 정규 셀 일부에서 우수해도 전체 suite에 95% PCS 또는 거짓 승인률≤5%라는 선언을 붙일 수 없다. 특히 SH/EA가 실제로 95% 보장 알고리즘이라고 가정하지 않았다. 위 표는 그러한 선언을 붙이려 할 때의 기각 시험이다. gap=.48,.7은 CS와 GS 실패가 동일하며 gap=.4는 모두 δ-good이다. 18개 감사 가족의 구간은 CP+Bonferroni로 계산, 다른 coverage 요약은 기술 지표로서 이 가족에 포함하지 않았다.

### 7.4 잠정 승자와 untouched holdout 예시

아래는 위 macro 첫 사례들의 실제 H 결과이며, 대표 사례를 고르는 독립 검정이 아니다. 성과 보고는 모든 macro가 포함된 §7.2 표로 판단한다. ID 1-based, 효과 비용 단위/실행, H 하한 97.5% 일측.

| 모형·방법 | 선택 ID | 선택 평균 | H 평균 | H 하한 | 실제 평균 | 판정 |
|---|---:|---:|---:|---:|---:|---:|
| equal, EA | 29 | .3917 | .0768 | -.1714 | 0 | 보류 |
| near, SH | 1 | .0781 | .0559 | -.0769 | .08 | 보류 |
| gap .4,0, EA | 1 | .4605 | .6643 | .4036 | .4 | 채택 |
| gap .48,.7, SH | 1 | .4382 | .4500 | .3060 | .48 | 채택 |
| rare, SH | 1 | .4712 | .4955 | .3599 | 0 | 거짓 채택 |

최종 H에서 rare SH의 거짓 채택이 발생했으므로 해당 절차를 일반적인 오류율 5% 인증으로 승격하지 않는다. 홀드아웃을 다시 열어 다른 후보를 고르는 것이 아니라 분포 조건과 확증 통계량을 수정한 후 새로운 감사 seed로 검증한다.

### 7.5 완전 재현 코드(이 채팅에서 실행)

아래 코드는 계산량이 작은 합성 자료로 원문 수치를 재현한다. 라이선스가 불명확한 외부 코드를 복사하지 않은 자체 작성 시험 코드이다. 선택 seed 및 확증 seed의 분리, 후보 수·예산, 배치 크기, 동률 처리, 감사 family를 모두 포함한다. 환경: numpy==2.3.5 scipy==1.17.0. 동시구간은 아래 코드의 beta 분위수로 산출했으며 입력 모델을 수정하면 새 suite ID를 사용한다. 외부 공식 참조 https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html .

~~~python
import numpy as np
import scipy
from scipy.stats import t, beta

R,k,nh = 5000,32,120
delta,cap,ah = .4,.05,.025
cases = [('equal',0.,0.),('near',.08,.7),
         ('gap',.4,0.),('gap',.4,.7),
         ('gap',.48,.7),('rare',0.,.7)]

def run(case,gap,rho,method,root):
    a,h = [np.random.default_rng(s)
           for s in np.random.SeedSequence(root).spawn(2)]
    mu = np.zeros(k); mu[0] = gap
    counts = np.zeros(5,dtype=int)
    bias = np.zeros(2)
    example = None
    for start in range(0,R,100):
        r = min(100,R-start)
        ids = np.tile(np.arange(k),(r,1))
        sums = np.zeros_like(ids,dtype=float)
        n = 0
        schedule = [30] if method=='EA' else [6,12,24,48,96]
        for m in schedule:
            d = (mu[ids][:,None,:] + np.sqrt(1-rho) *
                 (a.normal(size=(r,m,ids.shape[1])) -
                  a.normal(size=(r,m,1))))
            if case=='rare':
                d += (ids==0)[:,None,:]*(
                    .5-100*(a.random((r,m,1))<.005))
            sums += d.sum(axis=1)
            n += m
            keep = 1 if method=='EA' else ids.shape[1]//2
            order = np.argsort(-sums,axis=1,kind='stable')[:,:keep]
            ids = np.take_along_axis(ids,order,axis=1)
            sums = np.take_along_axis(sums,order,axis=1)
        w = ids[:,0]
        sel = sums[:,0]/n
        truth = mu[w]
        # Untouched H: only fixed winner and baseline; simulate their contrast.
        hd = truth[:,None]+np.sqrt(2*(1-rho))*h.normal(size=(r,nh))
        if case=='rare':
            hd += (w==0)[:,None]*(
                .5-100*(h.random((r,nh))<.005))
        est = hd.mean(axis=1)
        se = hd.std(axis=1,ddof=1)/np.sqrt(nh)
        lo = est-t.ppf(1-ah,nh-1)*se
        approve = lo>0
        counts += [
            np.count_nonzero(truth==mu.max()),
            np.count_nonzero(mu.max()-truth<=delta),
            np.count_nonzero(approve),
            np.count_nonzero(approve & (truth<=0)),
            np.count_nonzero(
                (est-t.ppf(.975,nh-1)*se<=truth) &
                (truth<=est+t.ppf(.975,nh-1)*se))]
        bias += [np.sum(sel-truth),np.sum(est-truth)]
        if example is None:
            example = (int(w[0])+1,float(sel[0]),float(est[0]),
                       float(lo[0]),float(truth[0]))
    return counts,bias/R,example

J=18
tail=.05/(2*J)

def ci(x):
    return (beta.ppf(tail,x,R-x+1) if x else 0,
            beta.ppf(1-tail,x+1,R-x) if x<R else 1)

def audit(x):
    l,u=ci(x)
    verdict='reject' if l>cap else (
        'pass_cell' if u<=cap else 'inconclusive')
    return (int(x),round(l*100,3),round(u*100,3),verdict)

print(np.__version__,scipy.__version__)
for j,(case,gap,rho) in enumerate(cases):
    for z,method in enumerate(('EA','SH')):
        c,b,e=run(case,gap,rho,method,330500+2*j+z)
        print(case,gap,rho,method,c.tolist(),np.round(b,4).tolist(),
              'FA',audit(c[3]),
              'FS',audit(R-c[0]) if case=='gap' else '-',
              'ex',np.round(e,4).tolist())
~~~

주의: SH는 각 생존자의 누적 평균을 쓰므로 final sample mean의 통상 고정 n 구간을 선택 자료에 적용하지 않았다. 이 실험의 기본 normal 셀은 원 출력이 equicorrelation이고 독립 block이며, 불균등 분산·음의 상관·분포 간 이동·고장 다층 가중치·실행 실패·선택 후 family 증가·실물 제조 사건 순서를 모두 검증한 것이 아니다. 다음 감사 suite에 포함한다. PyPRS, MATLAB 및 SimOpt의 실제 실행 재현 결과는 not found.

## 8. 우리 연구 라이브러리에 편입할 증거 패키지 규격

[권고] 단일 문서보다 다음 구조를 향후 동일 시험 식별자에서 함께 보존한다. 이번에는 요청 범위에 따라 이 Markdown 한 파일만 작성하고 저장소의 다른 파일은 수정하지 않는다.

~~~text
benchmark/
  manifest.json       # immutable source URL, license, tree/commit SHA
  population.json     # strata, deployment weights, provenance
  candidates.json     # candidate hash, baseline, allowed information
  seed_manifest.json  # exploratory / selection / holdout / outer audit
  truth.csv           # analytic or independently estimated reference + CI
  observations.csv    # experiment, macro, phase, stratum, world, arm, metric
  selection.csv       # survivor, cumulative samples, time, stop reason
  holdout.csv         # locked winner, paired baseline, contrast, verdict
  audit.csv           # exact-CS / GS / FA counts and denominators, CP bounds
  environment.lock    # version, CPU, RNG, dependency digests
  license-notices/
~~~

권장 테스트 순서(구체적 설계 제안):

| 단계 | 시험 자산 | 합격 조건 예시 및 실패 시 처리 |
|---|---|---|
| 0. manifest | D01/D04/D05 source snapshot·LICENSE | SHA 및 라이선스 일치, 설치 환경 재현; 라이선스 불명 코드는 제품 코드에 가져오지 않음 |
| 1. 참값 단위 | §7 equal/near/gap/rare, 추가 이분산 및 비동질 상관 | 모든 오류율의 선언 cap과 동시구간 기록; 실패 셀의 보장 취소 |
| 2. 탐색 누출 | D03 적대적 family 및 D08 oracle | 탐색 관측 재사용·미래 정보 접근 시 실험 상태 invalidated |
| 3. 실제 R&S 구현 | D01 GSP/KT/FBKT/PASS 및 EA | seed 재현, 총 후보 평가/기준 평가 모두 기록, 단계별 stop과 survivor, PCS/PGS 구분; PASS 생존자만으로 승자 인증 금지 |
| 4. 제조 모형 | D01 축소 TPMax / D05 inventory/network | 독립 reference truth 추정과 오차 표시, 새 시드 비교; 비용 ledger와 OTIF 검증 아님 |
| 5. 도메인 스트레스 | D08 routing(비상업 허가 조건), D09 fault labels | instance와 seed 구분, 원시 라벨 일관성 및 over-sampling weight 검산, 실제 발생률 미확인 표시 |
| 6. 제품 적용 | TAKT 동결 빌드와 판정 계약 | baseline 버전/말단 지각료/법규/OTIF 분모 점검; H를 한 번만 열고 fail 또는 보류 후 같은 H에서 차순위 선택 금지 |

프로젝트의 배포 population을 사전에 잠그고 독립 세계 블록을 세며, macro마다 다음 지표를 모두 보존한다: 후보 family 수 k, 실제 참/추정 regret, exact PCS, PGS, 거짓 채택·참 개선 검정력, 보류율, 후보/기준 실행 횟수, 예산 초과, 월드시드 수 및 H coverage. 공개 코드와 기준 구현을 비교할 때 사용한 모든 후보와 실패 결과를 남긴다. 참고: https://github.com/INFORMSJoC/2024.1045/blob/main/docs/Output.md ; https://github.com/INFORMSJoC/2022.0011 ; https://github.com/daveckman/RS_after_Search .

온라인 정비는 내부 시간 제한상 수십 후보 전부의 직접 검증이 불가능할 수 있다. 오프라인에서 후보 생성·순위·필터·예산 제한까지 포함한 완전한 정책을 팔로 삼고, 새 고장 세계에서 AMS end-to-end 성과를 비교한다. 고장 진실이 포함된 oracle은 별도 상한/진단 비교군으로 표시하고, 실제 센서 정보만 사용하는 정책과 섞지 않는다. 물류 정책은 실제 지각료 장부·시드·정시율 계약을 동결하며, 기준판 캐시를 여러 후보에 공유해도 독립 세계 수가 늘어나지 않는다. 이 두 적용안은 내부 brief와 D08 controller 및 D05 후평가에서 얻은 설계 제안이지 공개 데이터가 입증한 TAKT 성능이 아니다.

## 9. 미확인·결함·전이 한계의 등록

| 미확인 또는 결함 | 상태 | 조치 |
|---|---|---|
| 1995년 지정 두 논문의 공식 executable/data, 수치표 | not found | DOI와 초록의 기여만 인용 |
| PyPRS 결과 ZIP의 raw macro count 및 정확 참 최적 평균의 표준오차 | not found | ZIP 입수 후 재계산, 성공 100%를 확정 보장으로 쓰지 않음 |
| PyPRS 데모 PCS 라벨이 δ-good 정의 | 문서 확인 | 내부 스키마에서는 PGS로 기록 |
| GSP total simulation time 평균/CI 불일치 | 문서 확인 | 인용 제외 및 raw 결과 재검산 |
| PRS/RS_after_Search 코드의 라이선스 | not found | 복사·재배포하지 말고 허용된 대체 아카이브 또는 독자 구현 |
| Top-m 저널 패키지 고정 random seed | 저자 README상 없음 | 새 실행에 root seed와 환경 lock을 붙임 |
| ORTEC 결승 원본 테스트 세트·seed 목록 | not found | 공개 인스턴스는 탐색용, 새 숨겨진 평가 자체 구축 |
| ORTEC 데이터 상업적 사용권 | CC BY-NC 확인 | 상업적 사용 전 별도 라이선스 필요 |
| AI4I 원본 라벨 불일치 실측, 실제 고장 발생 빈도 | not found | ingest 체크 후 분모/라벨 정정 기록, 실제 배포 가중치와 분리 |
| 실제 TAKT 배포 population, 비용/고장 분산 및 tail, 알고리즘별 PCS·평가 예산 | not found | 새 실제 시드와 실제 장부에서 감사 |
| 실제 공개 패키지의 완전한 설치/재현 | not found | 본 채팅에서는 소스·문서·tree 검사 및 §7 자체실험만 완료 |

조사 한계: 기존 문서를 읽어 중복 이론을 피했고, 출판사 초록, 논문 아카이브 README, GitHub 원소스와 tree, UCI/대회 공식 문서를 확인했다. 외부 ZIP과 .mat 바이너리 실행·압축 해제, PDF 상세 표 판독 및 전수 이슈 추적은 하지 않았다. 이 보고서에서 결함이라고 판정한 것은 직접 확인한 문서 불일치·통계 지표 이름 문제와 자체 합성 모형의 오류율 실패이다. 나머지는 알려진 제약/잠재적 방어시험 항목이지 확인된 코드 결함이라고 단정하지 않는다. 소프트웨어 성능, 라이선스와 파일 크기 정보는 조사 시 읽은 스냅샷에 대한 기록이며 미래의 개발판과 동일하다는 뜻은 아니다.

## 10. 최종 표 — 공개 데이터·벤치마크 관점이 우리 사례를 바꾸는 점

| 우선 | 우리 사례에서 바꿀 것 | 근거 URL(전문) |
|---|---|---|
| 1 | 라이선스 확인된 PyPRS 저널 스냅샷을 R&S 비교 기준으로 채택; 실제 CRN 동작과 가정 독립 시험 | https://doi.org/10.1287/ijoc.2024.1045 ; https://github.com/INFORMSJoC/2024.1045 ; https://github.com/INFORMSJoC/2024.1045/blob/main/LICENSE |
| 2 | PCS/PGS/PASS false elimination을 데이터 스키마에서 분리; 참값 provenance와 분모 보존 | https://github.com/INFORMSJoC/2024.1045/blob/main/docs/A%20Demo%20Application.md ; https://doi.org/10.1145/3432754 ; https://doi.org/10.1287/opre.2022.2343 |
| 3 | 탐색 후보 추가 및 seed 재사용의 조건부 의존성을 실제 반례로 감사 | https://github.com/daveckman/RS_after_Search ; https://doi.org/10.1145/3185337 |
| 4 | 상위 후보 축소를 별도 경쟁 배분 시험으로 운영; 진짜 최선 보장과 구별 | https://doi.org/10.1287/ijoc.2021.0333 ; https://github.com/INFORMSJoC/2021.0333 |
| 5 | 후보 평가 수와 기준판 평가 수, wall time, 후평가 비용을 각각 기록 | https://github.com/INFORMSJoC/2024.1045/blob/main/docs/Output.md ; https://github.com/INFORMSJoC/2022.0011 |
| 6 | 공유 기준의 paired 블록 공분산을 유지, 독립 그룹 Dunnett의 오사용 방지; 동시 구간 구현 대조 | https://pubsonline.informs.org/doi/10.1287/mnsc.41.12.1935 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.dunnett.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; https://cran.r-project.org/web/packages/multcomp/ |
| 7 | 후보 family·정보·budget 봉인과 untouched H; oracle을 운영 후보와 분리 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/INFORMSJoC/2022.0011 |
| 8 | 고장 라벨·과표집·배포 가중치를 분리하고 실제 빈도 미확인 시 not found | https://archive.ics.uci.edu/dataset/601/ai4i ; https://doi.org/10.24432/C5HS5C |
| 9 | 동일·근접·희귀 손실 셀의 선택/거짓 승인율 감사에서 실패하면 해당 보장 기각, 새 audit seed로 재검증 | 본 보고서 §7 자체 실행 코드 및 결과; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats._result_classes.BinomTestResult.proportion_ci.html ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| 10 | 최종 채택은 실제 배포 모집단의 paired H, 원장 및 제약 판정으로만 확증; 공개 벤치마크 성과를 TAKT 개선으로 전이 금지 | https://pubsonline.informs.org/doi/10.1287/opre.43.4.633 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2024.1045 |
