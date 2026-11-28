---
id: E102-webgpt-data
question_id: E102
domain: simulation-evaluation
source: webgpt-data
title: 같은 기준 시드를 공유한 효과 예측에서 평가 누출 막기
origin: platform_all/factory_automation_mvp_web/claude/math-third-batch-review-20261128.md — 다른 팔도 같은 기준 시드를 써서 새 시드 성능 미상
---
# E102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# E102 재사용 가능 증거 보고서 — 공유 기준판 대비 대리모형을 검증할 공개 자산과 실행 가능한 시험

조사일: 2026-11-29 (KST). 시각: 공개 데이터·벤치마크·오픈소스·재현 패키지·경진대회.

## 0. 요약 및 증거 판정

**결론: 외부 자료 하나로 TAKT의 공유 기준판 대리모형을 승인할 수 없다. 대신 (1) 고장·시드 격리, (2) 원시 팔별 실행 결과에서 대비 재구성, (3) 신규 정책 구성요소 및 조합 격리, (4) 보정 및 불확실성, (5) 의사결정 성능을 서로 다른 공개 자산으로 시험하고, 마지막으로 동일한 계약을 만족하는 자체 공개형 벤치마크를 생성해야 한다.**

| 근거 종류 | 가장 직접적인 자산 | 이 질문에 대한 판정 |
|---|---|---|
| 실제 공개 시드 격리 데이터 | Rieth et al. TEP, Harvard Dataverse https://doi.org/10.7910/DVN/6C3JR1 | 확립: train/test 난수 상태 비중복을 명시한 고장 시계열 데이터가 존재한다. 정책 변경의 대응된 효과 데이터는 아님 |
| 원시 실행별 성능과 표준 split | ASlib https://github.com/coseal/aslib_data | 확립: 인스턴스·알고리즘·반복·실행상태를 보존하는 공개 형식. CRN 여부 및 완전 신규 팔 분할은 별도 검사 필요 |
| 미관측 조합 검증 | GEARS 및 Norman 데이터 https://www.nature.com/articles/s41587-023-01905-6 | 확립: 실험에 등장하지 않은 조합 및 구성요소 홀드아웃을 구분하는 평가가 존재. 기준 대조군까지 독립이라는 뜻은 아님 |
| 실측 정책 효과 비교 | Open Bandit Dataset https://research.zozo.com/data.html | 확립: 실제 서로 다른 정책의 로그가 있음. 같은 시드로 모든 정책의 미래를 관측하는 구조는 아님 |
| 재현 패키지로 기준 모형 검증 | Ahlmann-Eltze et al. 2025 https://doi.org/10.5281/zenodo.16092690 | 조건부·논쟁적 성능: 복잡한 모형의 우위는 별도 강한 단순 기준 모형을 이기기 전에는 인정하지 않음 |
| 직접 동일한 외부 산업 벤치마크 | 신규 기준 실행·난수 계보·시나리오·기준 정책과 후보 정책 조합이 모두 독립인 대응 비용 대비 표준 공개 데이터 | **not found**. 아래 생성 예제는 신규 시험 설계이지 발견한 기존 국제 표준이 아님 |

기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E102/webgpt.md 를 GitHub 플러그인으로 읽었다. 특히 총론의 SimOpt (s,S) 재고 예제, rliable, HPOBench, Park–Marcotte 쌍 입력 논의는 반복하지 않고, 공개 원시 실행·실측 대조군·조합 홀드아웃과 제조 고장 벤치마크를 추가했다. 공분산 식과 지표 정의는 자산을 실제 이용할 수 있게 하는 최소 계약으로만 다시 제시한다.

검색 경로: 일반 웹 검색으로 algorithm selection benchmark instance repetitions, unseen multigene perturbations control, off-policy evaluation logged policies, Tennessee Eastman repeated fault seeds, machine shop simulation, benchmark reproducibility packages를 조사했다. 공식 저장소·데이터 배포 페이지·학술지 및 저자 기관 기록을 대조했다. Harvard/DTU의 직접 페이지 열람은 각각 로봇 확인/403으로 제한됐으나 검색 색인에 노출된 공식 데이터 레코드와 DTU 기관 기록을 확인했다. 일부 출판사 원문 열람도 제한되어 확인 가능한 초록·공식 기록만 이용했다. 외부 GB 단위 자료 다운로드 및 재학습은 수행하지 않았다. 패키지별 의존성 전체의 보안·법률 감사 및 알려진 모든 버그의 전수 확인은 **not found**. 공개 라이선스와 실제 다운로드 가능 여부, 데이터 재배포 권리는 구분한다. Deep Research는 사용하지 않았다.

프로젝트 가정: 내부 브리프의 물류·AMS·공통 물리 사례 중 공유 기준판 및 고장 조치 후보를 포함하는 평가 설계를 대상으로 한다. 내부 실제 원시 실행 자료와 배포 빈도는 공개 URL 및 본 연구에서 확보된 데이터가 **not found**. 아래 수치 중 외부 출처가 없는 것은 명시적으로 새 재현 코드에서 얻은 값, 산술 결과, 또는 사전 정의한 실험 설정이다. 산업 합격 기준으로 전용하지 않는다.

## 1. (a) 공개 자산을 연결하기 위한 관측 계약

비용 최소화 사례에서 기준 정책 b, 후보 정책 a, 시나리오 s, 외생 난수 실현 r, 결정시점 t, 평가 길이 H에 대해

$$
D_{s,r,t}(b,a)=Y_{s,r,t,H}(b)-Y_{s,r,t,H}(a).
$$

Y는 동일 장부의 비용/실행, D는 같은 단위의 절감액이다. D>0이 개선이다. 아래 예제에서는 비용/틱으로 나눈다. 처리량이나 정시율처럼 클수록 좋은 지표는 반대 방향을 정의하며, 정시율 차이는 퍼센트포인트로 명시한다.

$$
m(x,b,a)=E[D\mid X_t=x,b,a],\qquad
p_\delta(x,b,a)=P(D>\delta\mid X_t=x,b,a).
$$

m은 새 난수에 대한 기대 절감액, p는 실제 실행에서 최소 절감량 δ를 넘을 확률(무차원), δ는 D와 같은 단위다. 개별 실행 D를 맞히는 것과 기대값의 부호를 맞히는 것은 다른 시험이다. 설계 근거: 다중 팔의 정책 가치 평가 Saito et al. (2021), NeurIPS Datasets and Benchmarks https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; 공통 난수 비교 Glasserman & Yao (1992), Management Science https://doi.org/10.1287/mnsc.38.6.884 (총론에서 이미 검토한 기본 참조).

| 계약 필드 | TAKT 의미 | 공개 자산에서 유사하게 얻을 수 있는 필드 및 URL |
|---|---|---|
| 원시 실행 관측 단위 | run_id, scenario, rng lineage, arm, Y, 상태, H, 단위 | ASlib instance_id, repetition, algorithm, 성능, runstatus https://github.com/coseal/aslib-spec/blob/master/format.md |
| 독립 표집 단위 | 공유 checkpoint root와 난수 경로에 연결된 원시 실행 묶음 | TEP simulationRun과 파일 train/test 구분 https://doi.org/10.7910/DVN/6C3JR1 |
| 대비 레이블 | baseline_run_id, candidate_run_id, D | GEARS의 처리군과 미처리 대조군 간 변화량에 대응하는 구조 https://www.nature.com/articles/s41587-023-01905-6 |
| 예측 입력 | 실제 t까지 관측한 상태, 설정값과 외생 예보, 공개 정책 구성 | OBD context, action, propensity; 클릭 결과는 사후 정보 https://research.zozo.com/data.html |
| 모집단 | 판/고장/강도/부하 및 정책 조합별 배포 분포 | TEP operating mode, fault magnitude https://doi.org/10.11583/DTU.13385936.v1 |
| 불확실성 | 독립 블록 수, 그룹 구조, 보정 split, 후보별 위험 | clubSandwich의 군집 분산·대비 검정 도구 https://cran.r-project.org/web/packages/clubSandwich/refman/clubSandwich.html |

표는 제안하는 매핑이다. 서로 유사하다고 동일한 생성 메커니즘이라는 의미는 아니다. t에서 기준판의 미래 전체 비용 Y(b)를 모르면 특징으로 사용 금지; 먼저 기준판을 실행하는 실제 배포 절차에서만 Y(b)를 입력할 수 있으며 그 실행비용을 평가해야 한다. 실제 고장 주입기의 숨은 유형·미래 난수는 감사용 키 또는 실험 층화에만 사용하고, 운영자가 관측하지 못하면 예측 특징에서는 제외한다.

## 2. (d) 우선순위별 공개 데이터·벤치마크 상세

### D01. ASlib — 원시 실행/팔 성능 행렬과 경진대회

Bischl, Bernd; Kerschke, Pascal; Kotthoff, Lars; Lindauer, Marius; Malitsky, Yuri; Fréchette, Alexandre; Hoos, Holger; Hutter, Frank; Leyton-Brown, Kevin; Tierney, Kevin; Vanschoren, Joaquin (2016), Artificial Intelligence 237, 41–58, DOI https://doi.org/10.1016/j.artint.2016.04.003 .

- 입수: 공식 허브 https://www.coseal.net/aslib/ → release 또는 https://github.com/coseal/aslib_data 를 clone. 데이터 저장소는 GPLv3라고 명시한다. 원천 인스턴스 및 추가 외부 데이터의 별도 이용조건은 파일별 확인 필요.
- 형식 원문: https://github.com/coseal/aslib-spec/blob/master/format.md . algorithm_runs.arff는 한 인스턴스에 한 알고리즘을 한 번 실행한 결과와 runstatus를 기록하고, feature_values.arff는 인스턴스 특징, cv.arff는 인스턴스 교차검증 배정을 기록한다. 반복 알고리즘 실행 수는 알고리즘마다 다를 수 있고, CV repetition은 실행 repetition과 관계없다고 명시한다.
- 규모 예: 2026 CP 연구가 이용한 ASlib의 16개 시나리오는 알고리즘 2–31개, 인스턴스 296–4,642개, 특징 22–155개 범위였다. 이는 해당 연구의 선택 부분집합으로 전체 ASlib 규모가 아니다. 원문 표 2 https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.38/LIPIcs.CP.2026.38.html . 전체 저장소 고정 릴리스의 파일 수·압축 GB: **not found**.
- 경진대회 OASC 2017: Lindauer, van Rijn & Kotthoff (2017), PMLR 79, 1–7, https://proceedings.mlr.press/v79/lindauer17a.html . 4개 팀이 참여했다. 공식 허브는 2015와 2017 대회 및 동일 CV 결과 제출 방식을 기록한다. 대회 전용 데이터의 별도 라이선스/고정 외부 테스트 데이터 크기는 **not found**; ASlib 자료의 표시 라이선스를 별도로 적용한다.
- 재사용 가치: 인스턴스 i의 알고리즘별 비용/실행시간 R(i,a)에서 임의 기준 알고리즘 b를 고정해 D(i,b,a)=R(i,b)−R(i,a)를 다수 생성할 수 있다. 동일 R(i,b)를 재사용하므로 의도적으로 상관된 대비 표를 만든다. 시험 시 i의 모든 행을 묶고, 후보/기준 알고리즘 전체를 홀드아웃하는 사용자 정의 split을 추가한다. 결정 당시 인스턴스 특징만 사용한다.
- 한계 및 결함 위험: repetition 번호가 같은 두 알고리즘을 같은 난수로 실행했다는 보증은 명세에서 **not found**. 다른 반복 수, timeout, 실패 결과가 있는 만큼 완전한 대응쌍만 사용하거나 사전 정의한 검열 처리 방식을 써야 한다. 실제 timeout은 성공한 짧은 runtime으로 치환하지 않는다. 팔이 문자열 이름뿐이면 신규 알고리즘 예측에 사용할 의미 있는 특징을 제공하지 못한다. 알고리즘은 제조 정책이 아니며 실제 공장 비용·안전 검증에는 부적합하다.
- 그대로 제공되는 완전 신규 기준·후보 팔·시나리오·시드 동시 split: **not found**. 기존 cv.arff만으로 팔 미관측 성능을 주장하면 안 된다. 명세와 데이터의 실제 구조가 본 제안의 근거이며 추가 split은 본 보고서의 설계다.

추천 절차: 고정 릴리스 한 개에서 실행상태가 유효하고 충분한 반복을 가진 인스턴스 및 알고리즘을 고른 후 고유 원시 실행을 저장하고 대비를 계산한다. 기준 알고리즘을 바꾸어도 원시 실행 ID는 바뀌지 않도록 한다. 유효 반복이 하나뿐인 자료는 인스턴스 수준 검증만 가능하고 시드별 공분산 검증에서는 제외한다.

### D02. Tennessee Eastman (TEP) — 시드 격리 및 고장 과대표집

Rieth, Cory A.; Amsel, Ben D.; Tran, Randy; Cook, Maia B. (2017), Harvard Dataverse V1, Applied Human Factors and Ergonomics 2017 관련 데이터. https://doi.org/10.7910/DVN/6C3JR1 .

| 항목 | 공식 기록 |
|---|---|
| 입수·권리 | 4개 RData 파일, 전체 ZIP 1.3 GB, 공개 도메인 헌정 및 면책·이용 약관. R의 load로 열 수 있음. https://doi.org/10.7910/DVN/6C3JR1 |
| 크기 및 단위 | faultNumber 0(정상), 1–20(고장); simulationRun 1–500; 55열 중 52개 공정변수, 3개 인덱스 열. 3분 간격. 훈련 500 시점/25시간, 시험 960 시점/48시간. 동일 URL |
| 분할 | 실제 난수 seed는 train/test 간 비중복이라고 명시. 고장 발생 시점도 훈련 1시간, 시험 8시간으로 다름. 동일 URL |
| 분모 | 각 fault/partition의 500개 run은 샘플링된 실행 수; 시계열 행 수와 구별. 파일 간 동일 simulationRun 숫자만으로 독립 또는 대응쌍이라고 추정하지 않음. 동일 URL |

위 기록을 이용하면 행 단위 랜덤 분할과 파일의 정식 train/test 분할에서 고장 분류·탐지의 차이를 측정할 수 있다. 예를 들어 정상 구간의 점수·고장 발생 전 정보로 향후 고장 또는 경보까지의 시간을 예측하고, 동일 실행의 시간 창을 여러 fold에 넣는 오류를 탐지한다. 고장 종류별 성능 및 배포 가중 재집계 구현을 시험할 수 있다.

**검증 불가:** 이 데이터의 정상 run과 고장 run의 차이는 정책 개입 효과가 아니다. 정상/고장 run이 CRN 대응인지 실제 난수 계보를 확인하지 못했으므로 동일 숫자를 짝으로 간주하지 않는다. 신규 유지보수 정책 조합·경제 장부·수리 레버별 잠재 결과는 **not found**. 원래 시드 정수값 및 난수 경로 해시: **not found**. 현실 고장 분포와 데이터의 균형 고장 설계는 다르므로 faultNumber 빈도를 배포 확률로 간주하지 않는다.

### D03. 확장 TEP — 운전 상태·고장 강도·설정점 이동

Reinartz, Christopher C.; Kulahci, Murat; Ravn, Ole (2021), Computers & Chemical Engineering 149, 107281, https://doi.org/10.1016/j.compchemeng.2021.107281 ; DTU 공개 데이터 DOI https://doi.org/10.11583/DTU.13385936.v1 ; 기관 기록 https://orbit.dtu.dk/en/publications/an-extended-tennessee-eastman-simulation-dataset-for-fault-detect/ .

- 데이터 제공량 132.96 GB, CC0; 28종 공정 고장, 6개 운전 모드, 각 고장 500회 난수 변경, 100시간/실행, 3분 간격. 설정점 변경 및 모드 전환 실행도 제공한다(출처 DTU 데이터 DOI).
- 단순히 28×6×500=84,000이라는 계산은 기본 고장×운전 모드×반복 조합 수이며, 강도·정상·전환 추가 자료를 포함한 정확한 전체 실행 수가 아니다. 원시 파일 전체 행 수는 **not found**.
- 활용: 모드 홀드아웃, 특정 고장 강도 홀드아웃, 운영상태 전이, 동일 운영 상태 안에서 난수 분리. 내부 AMS에서 상태별 데이터가 부족하거나 희귀 원인이 과대표집될 때 유용한 스트레스 자료다.
- 한계: 저자 기관 초록에서 초기 기준 모델은 통계적 공정 감시의 average run length 평가를 포함한다. 이는 탐지 지연 또는 경보 기준이지 비용 절감 부호 검증이 아니다. 설정점 변화 기록이 있더라도 모든 동일 기준 상태에 신규 후보 팔이 대응된 정책 대비표라는 근거는 **not found**. 데이터는 시뮬레이션이며 실공장 효과 크기가 아니다. 원시 난수 매핑, 코드 라이선스(데이터 CC0와 별도), 사전 정의된 신규 정책 완전 분리 split은 **not found**.

추천: 먼저 정상·고장 일부 모드만 내려받아 run-level split 감사를 수행하고, 이후 강도 및 모드 전이 시험을 추가한다. 전체 133 GB에 가까운 수집을 먼저 할 필요는 없다는 것은 본 보고서의 운영 권고다.

### D04. GEARS / Norman — 신규 조합과 구성요소 분할

Roohani, Yusuf; Huang, Kexin; Leskovec, Jure (2023 온라인 / 2024 권호), Nature Biotechnology 42, 927–935, https://doi.org/10.1038/s41587-023-01905-6 .

원시 데이터 Norman et al. (2019), Science, https://pubmed.ncbi.nlm.nih.gov/31395745/ ; GEO https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE133344 . 코드 https://github.com/snap-stanford/GEARS (MIT), 저자 재현 저장소 https://github.com/yhr91/GEARS_misc (별도 라이선스 확인 **not found**). GEO 공개 원시 tar 10.1 Gb, 필터 행렬 1.1 Gb, barcode·세포 식별 CSV/TSV 별도(공식 페이지 표기 그대로). GEO 자료의 독립적 SPDX 라이선스: **not found**. 코드 MIT를 원시 유전자 자료 전체의 라이선스로 확대하지 않는다.

GEARS의 원 논문 Fig. 2와 Extended Data Fig. 3에서는 131개 두 유전자 개입 조합을 이용하고 각 조합의 구성 유전자에 대한 학습 노출 여부를 구분한다. 다음 표의 TAKT 대응은 유추이며 유전학의 수치가 제조 물리의 증거라는 뜻은 아니다.

| GEARS 분할 | 의미 | TAKT의 대응 시험 |
|---|---|---|
| 0/2 unseen | 두 단일 개입을 관측했지만 조합은 신규 | 개별 레버를 본 상태에서 신규 복합 정책 |
| 1/2 unseen | 두 구성요소 중 한 개를 단독 개입으로 미관측 | 신규 레버 + 기존 레버 |
| 2/2 unseen | 두 구성요소 모두 단독 개입으로 미관측 | 둘 모두 새로운 레버 |
| 기준 대조군 격리 | 논문이 위 세 범주와 동시에 미처리 대조군 전체를 독립시켰다는 보증 | **not found**. TAKT는 별도 기준판 ID와 난수 계보 검사 필요 |

원문은 held-out 단일 개입의 상위 20개 차등발현 유전자 MSE에서 기존 비교법 대비 30–50% 개선을 보고하고, 다섯 분할 모델을 이용한 결과를 제시한다. 이는 선택된 유전자와 해당 평가 데이터에 한정된 상대 MSE 개선이지 정책 부호 정확도 또는 제조 비용 절감률이 아니다. 출처 Fig. 2 및 본문 https://www.nature.com/articles/s41587-023-01905-6 . 원 논문의 방향 지표는 상위 20개 유전자 중 참 변화와 반대 방향을 예측한 비율이다. 제조에서는 사전 고정한 지표의 전체 대비를 분모로 삼아야 한다.

입수 및 실행: 공식 README의 PyG 설치 후 pip install cell-gears, PertData('./data'), load(data_name='norman'), prepare_split(split='simulation', seed=1) 경로를 사용한다. 분할에 사용한 seed는 데이터 split의 seed이며 원시 생물학 반복의 독립성 증거가 아니다. 코드 README에는 v0.1.0의 학습 breakpoint 오류 및 no-test split 수정이 기재돼 있다. 또한 여러 cell type 간 학습/전이는 설계 대상이 아니고, 단일 유전자 개입만 학습하면 조합 예측이 신뢰하기 어렵다고 명시한다. https://github.com/snap-stanford/GEARS .

TAKT 적용: 레버 조합 canonical hash만으로는 충분하지 않다. 구성요소별 노출도 별도로 기록해야 한다. 표준 split 재현 여부를 확인하고, known components/new combination과 new components를 분리 보고한다. 기준판 독립성 검증까지 완성하는 외부 GEO 고정 split: **not found**.

### D05. GEARS 계열 독립 비교 재현 패키지 — 단순 모형의 필수성

Ahlmann-Eltze, Constantin; Huber, Wolfgang; Anders, Simon (2025), Nature Methods 22, 1657–1661, https://doi.org/10.1038/s41592-025-02772-6 .

- 연구는 다섯 foundation model 및 두 다른 딥러닝 모형을 단일/이중 개입 예측의 단순 기준 모형과 비교했고, 해당 연구의 과제에서는 복잡한 모형이 그 기준 모형들을 넘지 못했다고 보고한다. 원문 https://www.nature.com/articles/s41592-025-02772-6 . 이것을 모든 GEARS 사용 조건에서 실패했다는 일반 명제로 확대하지 않는다.
- 코드 https://github.com/const-ae/linear_perturbation_prediction-Paper ; 보존 스냅샷 Zenodo v5 https://zenodo.org/records/16092690 (DOI https://doi.org/10.5281/zenodo.16092690). 코드 ZIP 25.9 MB, 전체 결과 파일 7.6 GB, 이중 개입 예측 RDS 1.6 GB, 단일 개입 예측 RDS 5.9 GB. 파일별 MD5가 제공된다.
- 입수: Zenodo에서 코드 ZIP, parameter RDS, 필요한 predictions RDS만 받고 publication 브랜치·패키지 버전을 고정한다. Zenodo의 Rights 항목에 구체적인 라이선스 이름이 이번 열람 결과에서 노출되지 않았다: **not found**. 재배포 또는 사내 통합 전 원본 파일별 라이선스 확인. 논문의 open access와 소프트웨어·중간 결과의 라이선스는 다르다.
- 검증 가능: 저장된 예측값에서 새로운 성능표를 재산출하고, 단순 평균·가산 효과·선형 응답 모형을 강한 기준으로 설정하는 재현성 절차를 도입한다. 원본 자료의 구성요소 미관측 조건을 비교한다.
- 검증 불가: 기준판 재사용 시드 그룹의 독립성, TAKT 절감량의 통계적 허용 오차, 실제 공장 효과는 **not found**. 외부 연구 간 결과 차이는 데이터 전처리·지표·분할·기준 모형이 다를 수 있으므로 직접 성능 순위로 합치지 않는다.

### D06. Open Bandit Dataset / Pipeline — 실제 정책 로그에서의 가치 검증

Saito, Yuta; Aihara, Shunsuke; Matsutani, Megumi; Narita, Yusuke (2021), NeurIPS Datasets and Benchmarks, https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; 저자 preprint https://arxiv.org/abs/2008.07146 .

- 공식 입수 https://research.zozo.com/data.html ; 코드와 작은 표본 https://github.com/st-tech/zr-obp ; https://github.com/st-tech/zr-obp/blob/master/obd/README.md . 전체 약 2,600만 impression 행. 3 campaign × 2 behavior policy별 작은 표본 각 10,000행, 합계 60,000행(산술). 실제 무작위 추천 정책 및 Bernoulli Thompson Sampling의 A/B 로그다. 코드 Apache-2.0. 전체 데이터의 독립적인 라이선스 텍스트 및 상업 재배포 조건은 이번 열람에서 **not found**; 공식 배포 페이지의 연구 이용 안내 및 다운로드 약관을 확인한 후 사용.
- 원시 단위: 하나의 추천 노출 행, context, item/position, propensity, click(0/1), 시간. 정책별 클릭률을 실제 관측했지만 동일 사람/동일 상황에 두 정책의 잠재 클릭이 동시에 관측된 것은 아니다. 사용자 ID와 독립 표집의 전체 계보는 **not found**.
- 검증 가능한 것: 사후 outcome을 입력하지 않는 정책 가치 예측, logging policy와 다른 평가 정책의 성능 비교, overlap 조건 및 불안정한 가중치의 진단.
- 알려진 문서 불일치: 공식 배포 페이지와 GitHub obd README의 일부 item 범위/필드 이름 표기가 다르다. 실제 CSV 스키마와 릴리스 해시를 기준으로 삼을 것. 이는 공식 페이지 https://research.zozo.com/data.html 와 코드 설명 https://github.com/st-tech/zr-obp/blob/master/obd/README.md 를 비교한 관찰이다.
- 검증 불가: 같은 난수 스트림에 대한 모든 팔의 짝지은 전체 궤적, 공유 기준판 공분산, 복합 레버 cold-start 검증은 **not found**. 한 번의 추천 클릭과 공장 유한 구간 누적 비용은 서로 다른 추정 대상이다.

예를 들어 이 자료에서 관측 로그의 정책 가치 추정기는

$$
\widehat V_{\rm IPW}(\pi)=\frac1n\sum_{i=1}^{n}
\frac{\pi(A_i\mid X_i)}{\mu(A_i\mid X_i)}R_i .
$$

n은 로그 행 수(독립 사용자 수와 동일하지 않음), X는 추천 시점 정보, A는 추천 행동, R은 클릭 지시자, μ는 로깅 행동 확률, π는 평가 정책 행동 확률이다. 단위는 기대 클릭/노출, 비율은 무차원. π가 양수인 행동에 대해 μ>0 및 올바른 확률, 목표 문맥 분포 등 조건이 필요하다. 이 식은 OPE의 기본 형태로 Saito et al. 및 공개 구현의 문제 설정과 대응한다. 실험에서 이미 모든 팔의 원시 Y를 실행한 TAKT에는 IPW를 자동 적용하지 않는다. 희귀 원인에 대한 모집단 재가중과 정책행동 propensity 보정도 별도 문제이다.

### D07. SimPy Machine Shop / OR-Gym — 신규 대응 원시 실행 생성기

SimPy 개발자 Ontje Lünsdorf, Stefan Scherfke 등, MIT 라이선스, https://simpy.readthedocs.io/en/stable/about/license.html ; 배포 https://pypi.org/project/simpy/ ; 공개 예제 https://simpy.readthedocs.io/en/latest/examples/machine_shop.html .

예제는 10대 기계, 평균 가공시간 10분, 가공시간 표준편차 2분, 평균 고장 간격 300분, 수리 30분, 단일 수리자, 4주 연속 운전, random seed 42를 사용한다(모두 문서 예제 설정). 수리 중단과 우선순위 자원 할당이 명시되어 있다. 이 예제는 한 가지 코드·설정·출력 예이며 관측 산업 데이터가 아니다. 배포 크기 및 여러 정책·시드의 사전 생성 데이터: **not found**.

예제의 전역 순차 난수 호출은 팔별 사건 순서가 달라질 때 대응 난수를 같은 물리 사건에 배정한다는 보증이 없다. 동일 seed만 넣는 것으로 공유 난수의 의미가 같다고 가정하지 말고, 고정 외생 이벤트 또는 의미별 RNG substream을 만들어 사용한다. 이 결함 위험은 예제 코드에서 난수 호출이 사건 프로세스 내부에 있는 점을 보고 추론한 것이며, SimPy 자체의 소프트웨어 결함이라는 뜻은 아니다.

추가 생성기: Hubbs et al. (2020), OR-Gym 프로젝트 https://github.com/hubbs5/or-gym (MIT), 논문 https://arxiv.org/abs/2008.06319 . 공개 Gym 인터페이스의 OR 문제 환경과 재고 정책 비교 노트북, pip install or-gym 또는 clone 설치. README는 예제 RL에서 Ray 1.0.0을 요구한다. 현재 환경과의 호환성·전체 코드 크기·엄격 신규 기준판/정책 조합의 레이블 파일: **not found**. 원본 난수 스트림의 동기화와 종료 비용 정의를 검토하고, 환경 version 및 wrapper 버전을 고정한 뒤 대응 데이터를 직접 생성하는 데만 사용한다.

## 3. (b) 공개 도구를 실제 split·공분산 검증에 쓰는 방법

| 도구/공개 참조 | 입수·라이선스·규모 | 시험 가능/한계 |
|---|---|---|
| scikit-learn GroupKFold | https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html ; 코드 https://github.com/scikit-learn/scikit-learn ; BSD-3-Clause, 설치 pip install scikit-learn. 코드/설치 바이트는 **not found** | 하나의 groups 변수의 비중복 보장. seed·scenario·arm 각각의 동시 비중복을 자동 보장하지 않음. 교집합 assert 필요 |
| statsmodels GLS | https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.GLS.html ; https://github.com/statsmodels/statsmodels ; BSD-3-Clause, pip install statsmodels. 코드 크기 **not found** | sigma를 제공해 선형 GLS를 계산. sigma 추정 및 신규 arm 외삽 타당성은 별도 문제. 특이한 공분산/설계행렬 확인 |
| clubSandwich | James E. Pustejovsky 등, CRAN 0.7.0, GPL-3, install.packages("clubSandwich"). https://cran.r-project.org/web/packages/clubSandwich/refman/clubSandwich.html ; https://github.com/jepusto/clubSandwich ; 크기 **not found** | CR2 계열 등 군집 강건 회귀 분산·작은 표본 보정·대비 검정. 훈련 계수의 신뢰구간이 신규 실행의 예측구간은 아님 |
| 공개 보정 방법의 참조 | Lee, Barber & Willett, hierarchical conformal prediction, arXiv 2023/2025 https://arxiv.org/abs/2306.06342 ; 별도 코드 패키지·라이선스·크기 **not found** | 그룹 교환가능성 아래의 방법론. 신규 판/팔 조합으로 분포가 바뀐 경우 명목 보장 자동 전이 금지 |

위 공개 도구를 직접 모두 설치·실행하지는 않았다. 아래 재현은 NumPy로 GLS와 그룹 보정의 핵심 연산을 독립 구현한다. 알려진 개별 소프트웨어 버그의 전수 목록은 **not found**. 적용 한계를 소프트웨어 버그와 구분한다.

### 3.1 다중 축 split 구현

원시 실행 계보를 그래프로 만들고 baseline/candidate 원시 실행, 복제 상태, RNG family, 공통 checkpoint를 연결한 후 독립 그룹을 구한다. 각 fold에서 해당 그룹 전체가 한 편에 있도록 배정한다. 엄격 시험은 추가로 시나리오 ID 및 양쪽 팔 전체 조합의 교집합이 비어 있는지 검사한다. 원시 동일 데이터가 다른 hash 이름으로 들어오지 않도록 원본 해시를 함께 쓴다. 기준 정책과 후보 정책은 역할이 바뀌어도 동일 canonical arm ID로 계산한다.

| 시험 | 무엇이 신규인가 | 공개 자산 |
|---|---|---|
| S0 행 무작위 | 대비 행만 신규; 원천 노출 가능 | ASlib 원시 성능에서 대비 생성. 의도적으로 잘못된 negative control |
| S1 seed/block | 새로운 독립 난수 및 기준판 원시 실행; 팔/판 재사용 허용 | Rieth TEP 공식 분할 https://doi.org/10.7910/DVN/6C3JR1 |
| S2 scenario | 신규 판·운전 모드·고장 강도, 시드도 신규 | DTU TEP https://doi.org/10.11583/DTU.13385936.v1 |
| S3 arm-combo | 신규 전체 팔 조합, 구성요소 노출은 별도 기록 | GEARS https://www.nature.com/articles/s41587-023-01905-6 |
| S4 joint | baseline run, seed family, scenario, baseline/candidate 전체 조합 모두 신규 | 기존 완성형 산업 데이터 **not found**; 아래 자체 생성 예제 |

새 시나리오에서 기존 정책을 시험하는 S2와 새로운 조합에서 기존 판을 시험하는 S3은 다르므로 둘 다 측정한다. 완전 연결 그래프가 돼 기존 자료를 제대로 분할할 수 없다면 일부 교차 edge를 버리고 제외 수를 기록하거나 처음부터 독립 실행을 새로 생성한다. 비중복 composite key (seed,scenario,arm)만 검사하면 개별 seed 또는 arm의 반복 노출을 놓칠 수 있다. GroupKFold 문서 및 GEARS 분할 방식이 구현 근거이다.

### 3.2 공분산을 보존하는 원시 실행 계약

블록 g의 원시 비용 벡터를 Y_g, 대비 행렬 L_g를 기준 +1, 후보 −1로 정의하면

$$
D_g=L_gY_g,\qquad \Sigma_{D,g}=L_g\Sigma_{Y,g}L_g^\top .
$$

특히 같은 기준 Y_0를 공유하는 후보 j,k의 대비는

$$
\operatorname{Cov}(D_j,D_k)=\operatorname{Var}(Y_0)
-\operatorname{Cov}(Y_0,Y_k)-\operatorname{Cov}(Y_j,Y_0)
+\operatorname{Cov}(Y_j,Y_k).
$$

분산 단위는 비용²/실행²(아래 예제는 비용²/틱²). 독립 동분산 원시 비용이면 대비끼리 상관 0.5가 된다는 것은 항등식의 특수 사례일 뿐이며 CRN에서 항상 0.5라는 뜻은 아니다. 표준 참조: Glasserman & Yao (1992), Management Science 38(6), https://doi.org/10.1287/mnsc.38.6.884 ; 공통 대조군 Dunnett (1955), JASA https://doi.org/10.1080/01621459.1955.10501294 (둘 다 총론에서 검토한 기본 문헌). 저장과 검증 방법의 공개 형식 참조: ASlib 명세 https://github.com/coseal/aslib-spec/blob/master/format.md .

이 보고서의 GLS 비교는 다음과 같이 고정한다.

$$
\widehat\beta_{\rm GLS}
=(\sum_g X_g^\top W X_g)^{-1}\sum_gX_g^\top W D_g,\quad
W=[0.8\widehat\Sigma+0.2\operatorname{diag}(\widehat\Sigma)]^{-1}.
$$

X_g는 무차원으로 정규화된 정책 차이 특징 행렬, β는 비용/틱, Σ는 훈련 블록 OLS 잔차 공분산이다. 0.8/0.2는 본 시험의 수축 설정이지 문헌 권장 보편값이 아니다. OLS는 W=I. 신규 시나리오에서 Σ가 같은지 검증은 별도이며, 이 GLS는 훈련 대비 행의 효율적인 가중을 시도할 뿐 불확실성 전체를 보장하지 않는다. 구현 참조 https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.GLS.html .

평균 손실 개선의 CI는 고정 모형 M1, M0의 동일 시험 블록에서 계산한 손실 차이를 다시 표집한다. 시험 시나리오가 고정인 경우 각 시나리오 내부 독립 블록을 복원추출하고 시나리오 가중을 유지한다. 교차 분류된 데이터에서 한 가지 그룹 변수만 사용하는 것은 충분하지 않을 수 있다. 방법 참조 MacKinnon, Nielsen & Webb (2023), Journal of Econometrics 232(2), 272–299, https://doi.org/10.1016/j.jeconom.2022.04.001 ; clubSandwich https://cran.r-project.org/web/packages/clubSandwich/refman/clubSandwich.html . 작은 수의 독립 시나리오를 다수 행 또는 bootstrap 반복으로 늘릴 수는 없다.

## 4. (c) 공개 증거의 수치와 전이 가능한 범위

| 공개 근거 | 보고 수치·분모 | 이전 가능한 것 | 이전 금지 |
|---|---|---|---|
| Rieth TEP | 500 난수 상태/종류/파일; 500 및 960 샘플/실행, 3분 간격 | 원시 실행과 행을 구분하는 설계 | 실제 산업 고장률 및 대리모형 정확도 | 
| Reinartz TEP | 28 fault, 6 mode, 500 반복, 100 h/실행, 132.96 GB | 운전 상태·고장 강도별 독립 평가 형식 | TAKT의 비용 절감, 개별 유지보수 효과 |
| ASlib CP 2026 사용 subset | 16 시나리오, 2–31 알고리즘, 296–4,642 인스턴스 | 여러 후보 팔 성능 행렬과 instance split 감사 | CRN 공분산, 동일 산업 시드 |
| GEARS 원 논문 | 131 두 유전자 개입, 단일 개입 상위 20 차등발현 유전자 MSE 30–50% 상대 개선, 5 split | 신규 조합 층화와 방향 오차의 개념 | 해당 30–50%를 제조 비용 개선률로 해석 |
| Ahlmann-Eltze et al. | 5 foundation + 2 기타 DL 모델, 공개 결과 7.6 GB | 단순 모델을 강한 기준선에 포함하고 실제 예측 저장 | 모든 딥러닝 모델의 산업 성능 단정 |
| OBD | 약 26M 노출 행, 2 정책 × 3 캠페인, 작은 표본 10k/셀 | 관측된 정책 로그의 별도 성능과 시점 계약 | 26M 독립 사용자, 공유 시드 대응 비용 |

각 행의 원문 URL 순서: https://doi.org/10.7910/DVN/6C3JR1 ; https://doi.org/10.11583/DTU.13385936.v1 ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.38/LIPIcs.CP.2026.38.html ; https://www.nature.com/articles/s41587-023-01905-6 ; https://www.nature.com/articles/s41592-025-02772-6 및 https://zenodo.org/records/16092690 ; https://research.zozo.com/data.html 및 https://github.com/st-tech/zr-obp/blob/master/obd/README.md .

공유 기준판 대비 surrogate의 제조 산업 보편적 sign accuracy 합격선, 비용 MAE 허용 범위, 최소 독립 시드 수 및 상관계수의 실측 범위: **not found**. 공개 자산의 결과 수치가 전이되는 조건은 동일 측정 단위·배포 분포·시간 구간·팔 노출 정도·정보 경계·평가 지표가 일치하거나 독립 시험으로 그 차이를 보정한 경우에 한정된다. 이 문장은 본 보고서의 평가 계약 권고이다.

희귀 고장 층 h의 운영 가중치 π_h가 있으면

$$
\widehat L_{\rm deploy}=\sum_h\pi_h\frac1{G_h}\sum_{g=1}^{G_h}
\frac1{m_g}\sum_{j=1}^{m_g}\ell(D_{gj},\widehat D_{gj}),\qquad \sum_h\pi_h=1 .
$$

G_h는 해당 층 독립 블록 수, m_g는 블록 내 후보 수, ℓ은 손실(절대오차라면 비용/틱), π는 운영 층 발생 비율이다. 이는 블록 내부 후보 균등 및 층 내 블록 균등을 가정한 제안 추정식이며 실제 배포 후보 선택 확률이 다르면 해당 분포를 명시한다. 균형 과대표집 결과를 그대로 운영 성능으로 보고하지 않는다. π_h가 없거나 어떤 운영층 자료가 없으면 deploy metric은 **not found**, 대신 층별 결과와 균등층 stress 결과를 기록한다. covariate shift의 표준 참조 Sugiyama, Krauledat & Müller (2007), JMLR 8, https://www.jmlr.org/papers/v8/sugiyama07a.html (총론 참조); 공개 층화 자료 근거 DTU TEP https://doi.org/10.11583/DTU.13385936.v1 .

## 5. (d,e) 신규 공개형 재현 벤치마크: 고장·예방수리·수리인력

총론이 사용한 재고 예제를 복제하지 않고 고장 수리 문제로 바꿨다. SimPy Machine Shop 공개 예제의 기계·고장·제한 수리자라는 구조에서 착안한 **새로운 이산틱 합성 모델**이다(출처 https://simpy.readthedocs.io/en/latest/examples/machine_shop.html). SimPy 패키지는 실행 환경에 설치되어 있지 않고 외부 패키지 다운로드 네트워크가 막혀 있어 아래 NumPy 독립 모델을 실행했다. SimPy 예제와 동일한 공정, 파라미터, 결과라고 주장하지 않는다.

### 5.1 생성 규칙·단위·정보 계약

- 기계 6대, 240틱, 모두 초기 정상/사용 연령 0. 틱은 합성 모델의 한 시간 단위이며 실제 30초 또는 분에 대응하지 않는다.
- p: 신규 정상 기계의 틱별 고장 확률(무차원). 연령 k틱에서 고장 확률 min(0.8,p(1+k/32)). d: 한 번 수리에 걸리는 틱 수.
- 정책 팔 a=(c,h). c는 동시 수리 슬롯 수(대), h는 예방 수리를 신청할 정상 가동 연령(틱).
- 외생 난수 U[t,i]는 각 틱·기계의 독립 uniform draw. 동일 블록의 모든 팔에서 같은 배열을 재사용한다. 상태 변화로 고장 사건 자체는 팔마다 달라질 수 있다.
- 각 틱 정상 기계의 고장 또는 예방수리 요청을 생성, 대기 기계를 번호순으로 빈 슬롯에 넣고 수리 완료 후 연령 초기화. 실제 정비 안전 및 우선순위 최적화의 검증 모델이 아니다.
- 비용 Y=(1/240)Σ_t [8 N_down(t)+2.8c+5 N_start(t)]. N_down은 대기+수리 중 기계 수, N_start는 그 틱에 시작한 수리 건수. 8 비용/(기계·틱), 2.8 비용/(슬롯·틱), 5 비용/건, Y 비용/틱. 기계 정지 손실과 수리자 비용만 포함한다. 물류 지각/OTIF/설비 품질 장부는 포함하지 않는다.
- t=0에서 p,d를 알고 정책 팔을 선택한다고 가정. 실제 AMS에서 p,d가 미지라면 추정 오차가 추가되므로 이 시험은 정보를 더 유리하게 제공한다. 미래 U와 실제 Y는 특징으로 사용하지 않는다.
- 본 절의 숫자는 본 보고서에서 정한 시뮬레이션 사양이며 외부 공장 실측이 아니다. 자체 구현 코드는 아래에 전부 제시하며 별도 의존성은 NumPy 2.3.5 (https://numpy.org/), Python 3.13.5. 본 저장소의 새 보고서 자체에 독립 라이선스는 **not found**; 사용자 저장소 정책을 적용하고 외부 예제 코드를 복사하지 않았다.

### 5.2 명시적 split manifest

팔은 (동시수리 슬롯, 예방 연령)이다. 훈련/보정/시험의 시나리오 쌍 및 팔 전체 조합을 모두 상호 비중복으로 둔다. 구성요소 c 또는 h의 일부 값은 재사용되므로 이것은 완전 신규 조합 시험이지 완전 신규 모든 구성요소의 시험은 아니다.

| 분할 | 시나리오 (p,d) | 시드 구간 | 기준 팔 | 후보 팔 | 독립 블록 / 대비 행 / 원시 실행 |
|---|---|---|---|---|---|
| train | (.010,4),(.022,4),(.034,6) | 0–89 | (1,32),(2,48) 번갈아 | (1,16),(2,24),(3,32),(3,56) | 90 / 360 / 450 |
| calibration | (.016,4),(.028,6) | 1000–1049 | (2,40) | (1,24),(2,56),(3,16) | 50 / 150 / 200 |
| test | (.019,5),(.031,7) | 2000–2079 | (1,40) | (2,16),(2,32),(3,48) | 80 / 240 / 320 |

총 220 블록, 750 대비 행, 970 원시 실행. 각 기준 실행은 해당 블록에서만 저장하고 대비 3~4개에 재사용한다. 독립적인 시나리오 수준의 표본 수는 3/2/2개에 불과하다. 표의 숫자는 코드 설정 및 곱셈 결과. 실제 생성 방식은 기존 공개 표준 split에서 가져온 것이 아니라 본 보고서에 완전하게 명시한 새 benchmark이다. seed ID 범위의 비중복을 assert로 검사했지만 난수 생성기의 모든 통계적 성질을 검증한 것은 아니다.

### 5.3 비교 모델·지표·보정

M0: train 전체 대비 평균(동시에 train 다수부호가 음수), M1: 정규화 정책 특징의 차이에 대한 OLS, M2: 동일 특징의 feasible GLS. 현행 TAKT 점수에 대한 공개 원시 데이터와 출력은 **not found**이므로 본 시험의 실용 기준은 M0/M1이다. 모델·feature·수축계수는 작은 교육용 예제의 고정 설정이다.

관측 집합이 동일한 시험 대비 N=240에 대해 다음 식을 사용한다. D=0을 비개선으로 처리한다.

$$
SA=N^{-1}\sum_i I[(D_i>0)=(\widehat D_i>0)],\qquad
MAE=N^{-1}\sum_i|D_i-\widehat D_i|,
$$
$$
RMSE=\sqrt{N^{-1}\sum_i(D_i-\widehat D_i)^2},\qquad
Bias=N^{-1}\sum_i(\widehat D_i-D_i).
$$

SA는 무차원/%, MAE·RMSE·Bias는 비용/틱. 행 수와 독립 블록 수를 함께 기록한다. 실제 운영 δ>0은 운영 주체가 결정하며 본 코드는 δ=0.

보정 그룹 g의 최대 잔차 Q_g=max_j|D_gj−Dhat_gj|, G_cal=50, α=0.10으로 두고 q는 순위 ceil((G_cal+1)(1−α))=46번째 Q_g이다. 예측구간 [Dhat−q,Dhat+q]를 시험에 적용하고 행별 포함률 및 모든 후보가 동시에 포함된 그룹별 포함률을 각각 계산한다. 폭 2q, 단위 비용/틱. 그룹 간 교환가능성이 있으면 관련 conformal 논의가 가능하지만 의도적으로 신규 시나리오/정책으로 이동했으므로 분포무관 90% 보장을 주장하지 않는다. 참조 https://arxiv.org/abs/2306.06342 .

부호확률은 별도의 간단한 진단값으로 calibration 잔차 e_l을 이용해 p_i=(1+Σ_l I[Dhat_i+e_l>0])/(N_cal+2), N_cal=150으로 계산한다. 행을 재표집하는 통계적 보장과 다르며, 다른 정책·시나리오 잔차 분포가 동일하다는 가정을 검증하지 않았다. Brier=N^{-1}Σ_i(p_i−I[D_i>0])², 무차원(작을수록 좋음). 확률 점수의 표준 참조 Gneiting & Raftery (2007), JASA 102(477), https://doi.org/10.1198/016214506000001437 .

### 5.4 완전 재현 코드 (실행 확인)

아래 코드 그대로 Python + NumPy에서 실행하면 표의 값을 얻는다. 처음 설계에서는 훈련 시나리오의 p와 d가 완전히 선형 종속되어 GLS 정규행렬이 특이했다. 그 구성은 실행 실패로 남겼으며, 최종 훈련 시나리오의 가운데 d를 5에서 4로 변경한 후 실행했다. 따라서 본 실험은 엄격한 사전등록 연구가 아니며 모델 선정 후 외부 재확인 필요하다. 이 수정은 합성 설계의 결함을 발견한 결과이고 실데이터에 맞춘 보정이 아니다.

~~~python
import numpy as np
from math import ceil
# (scenario (hazard, repair ticks), seed start, n per scenario, base arms, candidate arms)
S=[([(0.010,4),(0.022,4),(0.034,6)],0,30,[(1,32),(2,48)],[(1,16),(2,24),(3,32),(3,56)]),
   ([(0.016,4),(0.028,6)],1000,25,[(2,40)],[(1,24),(2,56),(3,16)]),
   ([(0.019,5),(0.031,7)],2000,40,[(1,40)],[(2,16),(2,32),(3,48)])]
T,M=240,6
for k in range(3):
 for j in range(k):
  sc,o,n,b,a=S[k]; sj,oj,nj,bj,aj=S[j]
  assert not(set(sc)&set(sj) or set(range(o,o+len(sc)*n))&set(range(oj,oj+len(sj)*nj)) or set(b+a)&set(bj+aj))
def sim(p,d,arm,u):
 c,h=arm; age=np.zeros(M,int); rem=np.zeros(M,int); waiting=np.zeros(M,bool); cost=0.
 for t in range(T):
  up=(rem==0)&~waiting
  waiting |= up & ((u[t]<np.minimum(.8,p*(1+age/32)))|(age>=h))
  ids=np.flatnonzero(waiting)[:max(0,c-np.count_nonzero(rem))]
  rem[ids]=d; waiting[ids]=False
  down=(rem>0)|waiting
  cost+=8*down.sum()+2.8*c+5*len(ids)
  age[~down]+=1; rem[rem>0]-=1
  age[down & (rem==0)&~waiting]=0
 return cost/T
def phi(a,p,d):
 c,h=a; x=c-2; z=(h-36)/20; v=(p-.022)/.012; w=d-5
 return np.array([x,z,x*x,z*z,x*z,x*v,z*v,x*w,z*w])
def build(spec):
 sc,o,n,bs,arms=spec; X=[]; D=[]; meta=[]
 for i,(p,d) in enumerate(sc):
  for k in range(n):
   seed=o+i*n+k; u=np.random.default_rng(seed).random((T,M)); b=bs[k%len(bs)]; yb=sim(p,d,b,u)
   ya=np.array([sim(p,d,a,u) for a in arms])
   X.append([phi(b,p,d)-phi(a,p,d) for a in arms])
   D.append(yb-ya); meta.append((p,d,seed,b,arms,yb,ya))
 return np.array(X),np.array(D),meta
(X,Y,_),(C,V,_),(H,Z,meta)=map(build,S)
beta=np.linalg.lstsq(X.reshape(-1,X.shape[-1]),Y.ravel(),rcond=None)[0]
res=Y-X@beta; cov=np.cov(res,rowvar=False)
W=np.linalg.inv(.8*cov+.2*np.diag(np.diag(cov)))
gls=np.linalg.solve(sum(x.T@W@x for x in X),sum(x.T@W@y for x,y in zip(X,Y)))
models={'mean':(np.full_like(V,Y.mean()),np.full_like(Z,Y.mean())),
        'OLS':(C@beta,H@beta),'GLS':(C@gls,H@gls)}
print('numpy',np.__version__, 'shapes',X.shape,C.shape,H.shape,
      'positive',np.sum(Z>0),'mean',Y.mean(),'cor',np.corrcoef(res,rowvar=False))
for k,(pc,pt) in models.items():
 r=V-pc
 q=np.sort(np.max(abs(r),axis=1))[ceil((len(V)+1)*.9)-1]
 e=Z-pt; hit=abs(e)<=q
 prob=(1+(pt[:,:,None]+r.ravel()>0).sum(axis=2))/(r.size+2)
 print(k,'sign',np.sum((pt>0)==(Z>0)),'mae',abs(e).mean(),
       'rmse',np.sqrt((e**2).mean()),'bias',(pt-Z).mean(),'q',q,
       'row',hit.sum(),'group',hit.all(1).sum(),'brier',np.mean((prob-(Z>0))**2),
       'case',pt[0],prob[0])
print('case',meta[0],Z[0]); print('majority sign training',np.mean(Y>0))
rng=np.random.default_rng(9000)
idx=np.concatenate([rng.integers(0,40,(9999,40)),rng.integers(40,80,(9999,40))],axis=1)
for k in ['mean','OLS']:
 a=models[k][1]; b=models['GLS'][1]
 for name,v in [('sign',((b>0)==(Z>0)).astype(float)-((a>0)==(Z>0))),
                ('mae',abs(b-Z)-abs(a-Z))]:
  print('GLS minus',k,name,v.mean(),
        np.quantile(v.mean(axis=1)[idx].mean(axis=1),[.025,.975]))
~~~

### 5.5 실제 계산 결과

훈련 행 중 개선 비율 16.94% (61/360), 훈련 평균 −3.38134 비용/틱. 시험 개선 129/240(53.75%), 비개선 111/240. 훈련 OLS 잔차의 후보 위치별 상관계수는 약 0.510–0.942(90 블록, 4 후보 위치). 이는 훈련의 공통 공분산 근사이고 실제 다른 기준판/시나리오와 상관이 일정하다는 증거가 아니다.

| 모델 | 시험 sign accuracy (240행/80블록) | MAE | RMSE | Bias | q |
|---|---:|---:|---:|---:|---:|
| M0 train mean | 111/240 = 46.25% | 4.9230 | 5.9887 | −4.2507 | 8.6020 |
| M1 OLS | 181/240 = 75.42% | 8.6594 | 9.8307 | +6.9127 | 32.0981 |
| M2 GLS | 181/240 = 75.42% | 8.5640 | 9.6040 | +6.4988 | 32.2492 |

MAE/RMSE/Bias/q 단위 비용/틱. 부호가 개선됐으나 기대 절감액을 과대평가하여 크기 오차는 악화되었다.

| 모델 | 90% 명목 구간 행 포함률 | 그룹 전체 포함률 | 구간 폭 비용/틱 | Brier |
|---|---:|---:|---:|---:|
| M0 | 196/240 = 81.67% | 56/80 = 70.00% | 17.2040 | 0.29775 |
| M1 | 240/240 = 100% | 80/80 = 100% | 64.1962 | 0.33375 |
| M2 | 240/240 = 100% | 80/80 = 100% | 64.4985 | 0.33171 |

M1/M2의 100%는 구간이 매우 넓어져 얻은 수치로 보정이 더 좋거나 의사결정에 더 유용하다는 뜻이 아니다. Brier가 M0보다 악화돼 확률 예측 개선도 인정하기 어렵다. 캘리브레이션과 시험 간 정책·시나리오 분포가 바뀌었고 잔차 스케일이 이동했다. 최종 실행 표의 모든 수치는 위 코드의 실측 또는 산술 값이며 외부 데이터 측정치가 아니다.

paired bootstrap: 동일 80 시험 블록의 모델 차이를 두 고정 시험 시나리오 각각 40 블록에서 복원추출, 9,999회, seed 9000. 시나리오 동일 가중 및 후보 동일 가중. 고정 모델 비교의 percentile 구간이다.

| 대비 | 점 추정 | 95% bootstrap 구간 | 판정 |
|---|---:|---:|---|
| GLS−mean SA (pp) | +29.17 | [+20.83,+38.33] | 이 두 고정 시나리오에서 부호 개선 |
| GLS−mean MAE (비용/틱) | +3.6410 | [+3.1909,+4.0668] | 오히려 악화 |
| GLS−OLS SA (pp) | 0 | [0,0] | 이 시험의 부호 결과 동일. 다른 모집단의 동일성 보장 아님 |
| GLS−OLS MAE (비용/틱) | −0.09546 | [−0.11889,−0.07645] | 작은 개선. 단순 mean보다 여전히 악화 |

이 구간은 신규 판의 모집단, 훈련 데이터 재표집, 모델 선택이나 합성 파라미터 불확실성을 포함하지 않는다. 9,999회는 bootstrap 계산 수가 아니라면 안 되는 독립 실험수로 세지 않는다. 방법 참조 https://doi.org/10.1016/j.jeconom.2022.04.001 .

### 5.6 held-out 사례 및 반증 조건

실제 시험 p=.019, d=5, seed=2000, 신규 기준 정책 (1,40), 기준 원시 비용 15.04167/틱. 모든 정책 조합·시나리오 쌍·시드가 train/cal에 없음. 한 기준 실행으로 다음 세 대비를 만든다.

| 후보 | 실제 Y(a) | 실제 D | M0 Dhat | M1 Dhat | M2 Dhat | M2 개선확률 진단 |
|---|---:|---:|---:|---:|---:|---:|
| (2,16) | 20.16667 | −5.12500 | −3.38134 | −7.43762 | −7.72889 | .66447 |
| (2,32) | 14.82083 | +0.22083 | −3.38134 | +12.02240 | +11.94981 | .99342 |
| (3,48) | 16.48333 | −1.44167 | −3.38134 | +11.84266 | +11.79418 | .99342 |

비용 단위/틱. M2는 세 번째 후보가 절감한다고 강하게 예측했지만 실제 비용은 증가했다. 첫 후보는 기대부호와 경험적 보정 확률이 서로 충돌한다. M2 세 번째 후보의 구간은 약 [−20.4551,+44.0434]이므로 실제값을 포함하지만 0을 포함해 확증적 승인 근거가 되지 않는다. 이 표는 위 코드의 실제 출력이다.

사전 승인 계약(아래는 제안이며 운영자가 지정하지 않은 수치 합격선을 문헌에서 찾았다는 뜻이 아님):

1. train/cal/test의 금지된 원시 실행, 기준판, 공유 RNG lineage, 시나리오 및 정책 조합 겹침이 하나라도 발견되면 strict 시험 무효.
2. 부호 정확도뿐 아니라 ΔMAE, Bias, Brier 및 비용 증가를 개선으로 추천하는 비율을 계산하고 허용한도 미충족이면 surrogate 승격 보류.
3. 그룹 포함률이 목표 미달하거나 구간 폭이 실용 절감 한도보다 넓으면 보정 실패로 기록. 신규 판·정책에서 독립 보정 수집 또는 abstain.
4. 좋은 평균 성능에도 안전 필수 희귀층의 위험이 허용 수준을 넘거나 독립 블록이 부족하면 해당 층은 채택하지 않는다.
5. 상위 추천 정책의 독립 full simulation에서 실제 비용·정시율·안전·품질 판정 계약을 위반하면 부호 정확도가 높더라도 추천기의 유용성 주장을 기각한다.

**이번 합성 시험의 판정: 부호 screening의 일부 근거는 있으나 비용 크기·확률 보정·정책 승격에 대해서는 실패/보류.** M2가 M0 대비 MAE를 악화시켰고, OLS 대비 부호 이득이 없으며, held-out 손실 후보를 개선으로 표시했다. 이는 공분산 항등식의 반증이 아니라 이러한 특징과 GLS·잔차보정 설계가 신규 그룹에서 모든 목적을 충족한다는 주장에 대한 반례다. 전이 성능 및 허용 기준에 대한 외부 산업 수치 **not found**.

## 6. 재현 벤치마크의 배포·감사 패키지 제안

다음은 향후 실제 파일 구조 제안이며 이번 커밋에서 생성하거나 변경하는 파일은 보고서 하나뿐이다. ASlib 명세의 원시 실행·인스턴스 split 및 공개 재현 자료의 저장 방식을 참조했다: https://github.com/coseal/aslib-spec/blob/master/format.md ; https://zenodo.org/records/16092690 .

| 제안 파일 | 포함 내용 |
|---|---|
| scenarios.csv | canonical scenario ID, board, fault, severity, state, generator/version, deployment weight 또는 not found |
| arms.csv | 역할 무관 canonical arm hash, lever 구성요소, 값, 비용/안전 제약 |
| blocks.csv | RNG family, seed/stream/substream, checkpoint root, initial state hash |
| runs.parquet | 유일 run_id, arm_id, block_id, 비용 단위, H, 원시 장부·상태·실패 사유, simulator/ledger hash |
| contrasts.parquet | baseline_run_id, candidate_run_id, 방향·D, 결정 시각, t까지의 특징 해시. 원시 Y와 별개 |
| split.json | train/cal/test의 scenario, rng family, baseline/candidate arm 집합, 제외된 edge 수, 모든 교집합 검사와 해시 |
| predictions.parquet | model hash, 대비 ID, Dhat, p, L/U, 예측 시점, abstain, 추천 순위 |
| report.json | 모집단·가중치, independent block 수, arm/contrast/raw run 수, SA/MAE/RMSE/Bias/Brier, row/group coverage, 폭, CI, 층별 결과 |
| LICENSE 및 provenance | 데이터와 코드 각각의 이용조건, 원문 URL, DOI, 릴리스/commit hash, 수집일, checksum, 재현 환경 |

출처 라이선스가 불명확한 자산을 그대로 사내 저장소에 재배포하지 않고 링크·해시·가공 스크립트만 기록하는 방식부터 사용한다. 위 자체 생성 예제처럼 작은 테스트 자료를 먼저 만들고, 원래 TAKT에서 동일 시험을 별도로 구축한다. 신규 기준판과 팔 조합 시험을 반복 사용할 경우 최종 시험에 적응하지 않도록 이후 별도의 신규 시험 세트를 생성·봉인한다. 경쟁 대회의 공개 점수판과 독립 최종 평가를 구별한다.

## 7. 최종 권고표 — 이 시각이 우리 사례를 어떻게 바꾸는가

| 변경 사항 | 직접 이용할 근거 URL | 검증 지위 및 한계 |
|---|---|---|
| 원시 실행과 대비를 별도 저장하고 runstatus/반복/단위를 기록 | https://doi.org/10.1016/j.artint.2016.04.003 ; https://github.com/coseal/aslib-spec/blob/master/format.md ; https://github.com/coseal/aslib_data | ASlib 원시 구조 재사용; CRN 계보는 자체 추가 |
| 시드·checkpoint 계보 단위로 split하고 시간 창을 함께 격리 | https://doi.org/10.7910/DVN/6C3JR1 ; https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html | 실제 seed 비중복 고장 데이터 존재; 다중축 검사는 자체 구현 |
| 신규 판/운전모드/강도 시험 및 희귀 원인별 성능을 별도 기록 | https://doi.org/10.11583/DTU.13385936.v1 ; https://doi.org/10.1016/j.compchemeng.2021.107281 | 반복 시뮬레이션 참조 자료, 배포 고장률은 not found |
| 신규 정책 조합을 구성요소 노출 0/1/2 등으로 세분화 | https://doi.org/10.1038/s41587-023-01905-6 ; https://github.com/snap-stanford/GEARS ; https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE133344 | 조합 split은 재사용 가능, 독립 기준판은 별도 봉인 |
| 평균·가산·선형 모형을 필수 기준으로 두고 예측 원본을 보존 | https://doi.org/10.1038/s41592-025-02772-6 ; https://doi.org/10.5281/zenodo.16092690 | 공개 재현 패키지가 비교의 필요성을 보여줌; 예측 우위 보편화 금지 |
| 실제 관측 가능 정보와 정책가치 비교를 구분 | https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; https://research.zozo.com/data.html ; https://github.com/st-tech/zr-obp | 실제 정책 로그 예제, 대응 원시 시뮬레이션과 다름 |
| 공분산 추정·소표본 그룹 추론과 신규 실행 예측구간을 분리 | https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.GLS.html ; https://cran.r-project.org/web/packages/clubSandwich/refman/clubSandwich.html ; https://arxiv.org/abs/2306.06342 | 실행 가능한 공개 도구; 분포 이동 시 보장 not found |
| 자체 엄격 joint benchmark를 만들어 불변 split·결과·실패 조건을 기록 | https://simpy.readthedocs.io/en/latest/examples/machine_shop.html ; https://simpy.readthedocs.io/en/stable/about/license.html ; https://github.com/hubbs5/or-gym ; 본 보고서 §5의 실행 코드 | 고장 수리 합성 예제 실행 완료; 동일 산업 완성형 공개 benchmark not found |
| 공통 점수판과 고정 독립 시험, 실제 정책 적용 판단 분리 | https://proceedings.mlr.press/v79/lindauer17a.html ; https://www.coseal.net/aslib/ ; https://doi.org/10.1198/016214506000001437 | 경진대회 형식과 점수 정의 참조. 우리 실제 full simulation 승격 기준은 운영자 결정 |
