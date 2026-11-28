---
id: F02-webgpt-data
question_id: F02
domain: factory-sim
source: webgpt-data
title: 「해소」를 어떻게 재나 — 물리로 꺼져도 해소로 안 잡히는 문제
origin: AMS 정조준 시험(v941) — 물리로 꺼진 6건 중 5건이 '모든 시드에서 손해 없음' 조건에 걸림
---
# F02 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 고장 해결의 재현 가능한 채점: 공개 데이터·벤치마크·오픈소스로 구성하는 TAKT/AMS 검증판

조사일: 2026-11-29. 범위: 공개 데이터, 실행 환경, 시나리오 생성기, 평가기, 재현 패키지 및 통계 라이브러리. 기존 일반 조사 원문(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F02/webgpt.md)을 GitHub 플러그인으로 읽었다. 그 문서에 있는 일반 이론·PHM 2013/2025·AIOpsLab의 설명을 다시 길게 서술하지 않고, 새로 확보할 수 있는 자산, 평가 계약, 검증 가능 범위를 우선한다. PHM 2013은 데이터 취득 및 음성 사례의 비교 기준으로만 짧게 재사용한다. 아래의 수치·라이선스는 명시한 공개 페이지/버전 기준이며, 실제 패키지 설치 및 전체 데이터 다운로드·실험 실행은 하지 않았다. 공개 코드라는 사실만으로 해당 코드에 포함된 모든 제3자 데이터의 재배포 권리가 확인되었다고 해석하지 않는다.

## 1. 결론: 데이터 하나가 아니라 서로 보완하는 검증판이 필요하다

공개 자산을 세 부류로 나누어야 한다. (1) 센서와 정답 라벨을 가진 정적 데이터, (2) 조치를 실행해 상태 변화를 검증하는 대화형 환경, (3) 대안 정책을 실행해 비용·위험·생산 성과를 비교하는 환경이다. TAKT에서는 여기에 네 번째 층인 자체 시드별 인과 비교 원장과 통계 평가기를 추가할 것을 권한다.

가장 직접적인 제조라인 대조군은 미국 NIST의 SimPROCESD이다. 조건 감시의 정확도뿐 아니라 그 감시에 의해 작동하는 유지보수 정책의 제조 KPI를 비교할 수 있다(https://www.nist.gov/services-resources/software/simprocesd). 실제 실행 후 고장 제거와 서비스 정상화를 독립적으로 검사하는 방식은 SREGym(https://arxiv.org/html/2605.07161v1)에서, 예방정비와 실패위험 간 정책 가치 비교는 IMP-MARL(https://papers.nips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html)에서, 정비 요청·자원 대기·작업완료·발생비용 원장은 WOMBAT(https://nlrwindsystems.github.io/WOMBAT/)에서 가져올 수 있다. 이 네 가지가 각각 AMS의 다른 병목을 검사한다.

**not found:** 반도체 전·후공정 12단계에 대해 센서, 실제 고장 원인, 수행 레버, 동일 시드의 미조치 대조군, 기존 승인 정비, 정상 복귀 시간, 재발, 품질 및 경제 장부가 모두 공개된 단일 데이터셋 또는 산업 표준 채점기는 이번 조사에서 찾지 못했다. 반도체 공정 데이터와 타 산업의 실행형 벤치마크를 결합해야 한다. 공개 벤치마크 결과를 TAKT의 실제 공장 성능으로 전이하거나 검증하지 않은 비율을 정답으로 채택해서는 안 된다.

### 자료 선정표

| 자산 | 공개 범위 / 규모 | 실행 조치 평가 | 경제·위험 | 취득 / 라이선스 |
|---|---|---|---|---|
| NIST SimPROCESD | Python 0.3.0, 예제 포함; 정비 최적화 예제 병렬 기계 5대 | 가능: 사용자 지정 손상·정비·품질 모델 | 생산 이익·품질 등 사용자 정의 KPI | https://github.com/usnistgov/simprocesd ; public domain(NIST 고지) |
| SREGym | 90개 문제, Kubernetes 실제 실행 환경 | 문제별 상태 오라클, 진단/복구 각각 채점 | 시간·토큰; 공장 경제 장부 없음 | https://github.com/SREGym/SREGym ; MIT |
| IMP-MARL | 최대 100 에이전트, Zenodo 506.2 MB | 검사·수리·무조치 정책 실행 | 검사·수리·시스템 실패 위험·공동 정비 비용 | https://github.com/moratodpg/imp_marl Apache-2.0 ; https://zenodo.org/records/8032339 CC BY 4.0 |
| WOMBAT | 풍력단지 O&M DES, 기본 시나리오 제공; 고정 총 인스턴스 수 not found | 고장·수리·정기정비·자원 배정 | 가용성·비용·생산 지표 | https://github.com/NLRWindSystems/WOMBAT ; Apache-2.0 |
| Cho 등 maintenanceBenchmarks | 7개 문제, 26~1,000개 부품 | RUL 기반 일정 결정, 실제 물리 복구 아님 | 위험제약·정비비용 | https://github.com/raxlab/maintenanceBenchmarks ; MIT |
| SMT2020 / PySCFabSim | 공개 fab 모델 / FIFO·CR 재현 스크립트; 원본 압축파일 용량 not found | 스케줄 정책, 공장 운영 영향 | 공장 생산 지표; AMS 조치별 정답 없음 | https://p2schedgen.fernuni-hagen.de/downloads/simulation ; 데이터 라이선스 not found. https://github.com/prosysscience/PySCFabSim-release MIT |
| DTU Extended TEP / pyTEP | 132.96 GB, 28 고장 × 6 운전 모드 × 500 시드 조합 명시; 대화형 API 별도 | 정적 데이터는 불가, API는 사용자 조치 실험 가능 | TAKT 경제 모델 없음 | https://doi.org/10.11583/DTU.13385936.v1 CC0 ; https://doi.org/10.1016/j.softx.2022.101053 BSD-3-Clause(코드), MATLAB 필요 |
| SECOM | 1,567개 생산 사례, UCI 메타데이터 591 특성 | 불가(수율 라벨) | 불가 | https://doi.org/10.24432/C54305 ; CC BY 4.0 |
| Open Repair Alliance | 2025-10 공개판 305,649 EEE 수리 기록; 이후 공개판 별도 | 실제 수리 결과 보고, 대조군 없음 | 비경제적 수리의 사유 분류, 비용 실측 장부 없음 | https://openrepair.org/open-data/downloads/ ; CC BY-SA 4.0 |
| PHM 2013 | 4종 데이터; 정비 조치 ID 및 nuisance | 불가(추천 정답 ID) | 불필요한 추천 벌점, 실제 경제 장부 없음 | https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/ ; 명시적 재배포 라이선스 not found |

표의 크기는 파일 용량, 실행 문제 수, 센서 행 수, 구성 부품 수가 서로 다르므로 합산하지 않는다. 각 자산의 실제 검증 범위와 근거는 이하에 명시한다.

## 2. 최우선 자산 A: 제조라인에서 감시·정비·품질·이익을 함께 평가하는 NIST SimPROCESD

**문헌:** Mehdi Dadfarnia, Serghei Drozdov, Michael Sharp, Jeffrey Herrmann, “A Simulation-Based Approach to Assess Condition Monitoring-Enabled Maintenance in Manufacturing”, 2023 7th IEEE International Conference on System Reliability and Safety (ICSRS), DOI https://doi.org/10.1109/ICSRS59833.2023.10381326 . NIST 서지 페이지 게시일은 2024-01-08이며 학회 개최 연도는 2023이다. https://www.nist.gov/publications/simulation-based-approach-assess-condition-monitoring-enabled-maintenance-manufacturing

### 2.1 취득과 실행 예제

NIST 소프트웨어 설명은 유한 버퍼를 가진 비동기 생산라인의 DES와 설비 열화·정비 모델을 지원한다고 명시한다. Python 3.7 이상(문서 0.3.0 기준), PyPI 또는 저장소를 통해 얻을 수 있다. 저장소는 NIST public-domain 고지를 제공하며, 정확한 적용 범위는 LICENSE.md를 확인할 것. 패키지 바이트 크기 및 논문의 모든 실험 원본 로그가 별도 아카이브로 제공되는지는 not found. https://www.nist.gov/services-resources/software/simprocesd ; https://github.com/usnistgov/simprocesd ; https://github.com/usnistgov/simprocesd/blob/master/LICENSE.md

    git clone https://github.com/usnistgov/simprocesd.git
    cd simprocesd
    python -m pip install "simprocesd[examples]==0.3.0"
    python examples/ConditionBasedMaintenance.py
    python examples/MaintenanceOptimization.py

위는 문서의 예제 경로에 따른 재현 명령 초안이다. 실제 실행 성공을 확인한 것은 아니다. 소스 체크아웃과 설치 버전이 일치하는 커밋을 먼저 고정한다.

| 공개 예제 | 재사용할 검증 대상 | 근거 |
|---|---|---|
| SingleMachineWithFaults.py | 확률 고장과 유지보수 요청, 수리시간 | https://usnistgov.github.io/simprocesd/examples.html |
| ConditionBasedMaintenance.py | 누적 손상, 센서 점검, 임계값 초과 시 정비 요청 | https://usnistgov.github.io/simprocesd/examples.html |
| MaintenanceOptimization.py | 병렬 기계 5대의 손상/품질과 정비 임계값의 반복 비교, 병렬 실행 | https://usnistgov.github.io/simprocesd/examples.html |
| DataExploration.py | 손상, 생산량, 버퍼, 누적 비용·생산가치, 고장 시에만 정비하는 대조군 | https://usnistgov.github.io/simprocesd/examples.html |
| PaperMillCmsEvaluation.py | 감시 유무, 오경보·미탐 비율, 수입과 지출 비교(실험적 예제) | https://usnistgov.github.io/simprocesd/examples.html |
| SaveSimulationToFile.py | 현재 시뮬레이션 객체 및 기록 저장/복원 | https://usnistgov.github.io/simprocesd/examples.html |

### 2.2 채점의 의미와 한계

확립된 공개 구현: 감시 알고리즘의 검출 정확도와 생산라인 KPI를 비교하는 실험을 지원한다. 고정된 하나의 국제 공통 resolution 점수는 아니다. NIST 논문은 제조 구성 및 정책에 따라 조건감시 효과가 달라지는 점을 다루므로, 똑같은 검출률이라도 생산 결과가 다른 경우를 검증하는데 적합하다. https://www.nist.gov/publications/simulation-based-approach-assess-condition-monitoring-enabled-maintenance-manufacturing

TAKT용 재현 목표(본 보고서 제안): 예제의 정비 임계값을 정책 변수 θ로 두고, 아래와 같이 동일한 생산 조건에서 비용 및 수량의 차이를 확인한다.

$$
G_s(\theta)=C_s(\theta_0)-C_s(\theta),\qquad
\overline{G}=\frac1n\sum_{s=1}^n G_s.
$$

$C$는 일관된 기간의 순비용(비용 단위), $\theta_0$는 현재 정책, $s$는 독립 시드, $n$은 시드 수이다. 양수이면 개선. 별도 측정하는 KPI는 양품 수, 불량 수, 가동시간, 손상 수준, 정비비, 버퍼와 정비 자원이다. 원 프로젝트의 공식 점수라고 주장하는 것이 아니라 SimPROCESD가 제공하는 계측을 이용하는 TAKT 어댑터이다.

한계: NIST 문서가 초기 개발 단계 및 호환성을 깨는 변경 가능성을 고지한다(https://usnistgov.github.io/simprocesd/about.html). 감시·정비 모델은 설정한 모형에 의존하며 실제 DUV·플라즈마·소모품 물성의 검증 데이터가 아니다. 독립된 실장 장비에서의 수리 성공률이나 TAKT의 79초 시간 제약에 대한 성능 검증은 not found. 동일한 random.seed 호출만으로 분기 후 외생 난수열이 같은지도 별도 검사해야 한다(이것은 본 보고서의 재현성 요구이다).

## 3. 최우선 자산 B: 실행된 복구를 상태 오라클로 검증하는 SREGym

**문헌:** Jackson Clark, Yiming Su, Saad Mohammad Rafid Pial, Lily Gniedziejko, Tianyin Xu (2026), “SREGym: A Live Training Ground for AI SRE Agents with High-Fidelity Failure Drills”, ACM Conference on AI and Agentic Systems (CAIS '26), pp.1253–1258, https://doi.org/10.1145/3786335.3813208 . 확장 연구는 Clark, Su, Pial, Tian, Gniedziejko, Jacobsen, Chen, Xu (2026), arXiv:2605.07161v1(2026-05-08 공개), https://arxiv.org/html/2605.07161v1 ; 저자 연구실은 NeurIPS 2026 Evaluations and Datasets Track 채택, 정식 proceedings 출간 예정으로 표시한다(https://msrg.github.io/publications/sregym-a-live-benchmark-for-ai-sre-agents-with-high-fidelity-failure-scenarios/). 여기서는 확인 가능한 preprint의 버전을 기준으로 한다.

취득: https://github.com/SREGym/SREGym (MIT). 문제 목록과 실행 안내, 문제별 오라클 및 평가 파이프라인을 제공한다. 논문/README의 공개 문제 수 90개. Kind/Minikube 같은 Kubernetes 환경에서 실행할 수 있다. 전체 실행 아카이브 바이트 크기는 not found. 실행 시간은 TAKT의 실행비용과 단위가 달라 그대로 비교할 수 없다. https://github.com/SREGym/SREGym/blob/main/README.md ; https://doi.org/10.1145/3786335.3813208

### 3.1 정확한 성공 기준

논문 §2.5, §3 및 Appendix I에서 확인되는 평가 구조: 문제별 diagnosis oracle은 근본원인 기술이 맞는지 판단하고, mitigation oracle은 주입 대상 고장이 사라졌는지와 시스템 정상 상태 회복 여부를 검사한다. 정상 상태의 관측에는 요청 성공률과 시스템 내부 상태를 모두 활용한다. 문제별 오라클이므로 모든 문제에 동일한 고정 지표값이 적용되는 것은 아니다. 진단은 LLM 평가기를 사용하므로 변동 가능성이 있다. https://arxiv.org/html/2605.07161v1

이를 지표로 표기하면, 실행 $i$에서 $d_i$는 진단 오라클의 0/1 결과, $m_i$는 복구 오라클의 0/1 결과, $N$은 실행 수:

$$
S_{\rm diag}=\frac{\sum_i d_i}{N},\quad
S_{\rm mitig}=\frac{\sum_i m_i}{N},\quad
S_{\rm E2E}=\frac{\sum_i d_i m_i}{N}.
$$

이는 논문 설명을 수식화한 것이다. E2E는 같은 실행에서 두 조건이 모두 성공해야 한다. 3회 반복을 사용한 논문 실험의 개별 문제 도표는 $k/3$을 보여 주며, TTD 및 TTM은 1,800초 시간제한을 초과한 실행에 상한값을 넣어 실패 사례를 평균에서 없애지 않는다(논문 Table 3, Appendix I). 비용 전 시드 비손실 조건은 이 기준에 포함되어 있지 않다. https://arxiv.org/html/2605.07161v1

특히 이 벤치마크에는 metastable failure(지속되는 장애), 동시 다발 장애 및 순간적 방해 신호가 포함되어 있다. 일시 회복 후 재악화를 구분하기 위해 상태를 지속 관찰하는 문제의 예가 있다. 그러나 논문의 모든 문제에 통일된 재발관찰 기간이 있다는 근거는 not found. https://arxiv.org/html/2605.07161v1

### 3.2 TAKT에서 가져올 것

- 문제마다 숨겨진 실제 원인과 정상 상태 조건을 정의하는 오라클을 작성한다. 추천 모델이 오라클의 정답이나 주입 종료 시점을 볼 수 없도록 분리한다.
- 경보가 꺼졌다는 사실만으로는 해결이 아니다. 실제 손상/환경 상태와 생산·품질 회복을 확인한다. 예컨대 DUV 장비 센서 값을 정상으로 덮어도 실제 노광 결과가 복구되지 않았으면 실패이다(가상 테스트 제안).
- 추천 설비·원인·레버 정답 및 실행 성공, 실제 벽시계 시간 제한을 서로 다른 열에 저장한다. 틀린 진단이 우연히 정상화시켰을 때 복구 지표와 진단 지표가 달라질 수 있다.
- 자연종료·기존 정비와 구별하기 위해 SREGym의 상태 오라클에 TAKT의 paired counterfactual을 추가한다. SREGym 자체가 동일 시드의 미조치 경제 원장을 제공한다는 근거는 not found.

저자들이 밝힌 한계는 진단 LLM 심사 변동, 제한된 잡음 모형, 최대 애플리케이션 40개 마이크로서비스 규모, Kubernetes 중심 도메인 등이다. 실제 반도체 장비의 물리적 복구 정확도와 비교할 수 없다. https://arxiv.org/html/2605.07161v1#A8

### 3.3 인접 자산: ITBench의 범위 차이

Saurabh Jha 외(2025), “ITBench: Evaluating AI Agents across Diverse Real-World IT Automation Tasks”, ICML 2025, PMLR 267, pp.27134–27197, https://proceedings.mlr.press/v267/jha25a.html . 논문은 총 102개 SRE/CISO/FinOps 시나리오를 제시한다. 현재 공개 저장소 설명의 배포 가능한 시나리오/메커니즘 수와 논문 전체 수를 같다고 취급하지 않는다. 코드는 https://github.com/itbench-hub/ITBench (Apache-2.0; 저장소 라이선스 확인). 공개 시나리오 배포 및 관측 설명: https://github.com/itbench-hub/ITBench/blob/main/documentation/getting-started/scenarios.md .

SRE 복구와 FinOps 비용 최적화가 하나의 벤치마크 틀에 존재하지만 서로 다른 태스크이다. SREGym CAIS 논문은 경보 중심 평가에서 경보만 억제하는 불완전 복구의 위험을 지적한다(https://doi.org/10.1145/3786335.3813208). 이는 SREGym 저자들의 주장으로서 모든 ITBench 시나리오에서 그런 결함이 실증됐다는 뜻은 아니다. ITBench의 모든 공개 SRE 시나리오별 정확한 복구 predicate 및 원시 시드별 경제 장부는 not found. 단순 경보 해제에 점수를 주지 않는 TAKT 자체 음성 테스트를 두는 근거로만 사용한다.

## 4. 최우선 자산 C: 위험을 가격으로 반영하는 IMP-MARL 재현 패키지

**문헌:** Pascal Leroy, Pablo G. Morato, Jonathan Pisane, Athanasios Kolios, Damien Ernst (2023), “IMP-MARL: a Suite of Environments for Large-scale Infrastructure Management Planning via MARL”, NeurIPS 36 Datasets and Benchmarks Track, https://papers.nips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html ; https://openreview.net/forum?id=q3FJk2Nvkk .

코드는 https://github.com/moratodpg/imp_marl (Apache-2.0), 결과 아카이브는 https://zenodo.org/records/8032339 (2023-06-13 v1, CC BY 4.0). 코드와 데이터의 라이선스를 구분한다. Zenodo에는 세 종류의 환경, 비교 알고리즘의 설정 및 실행 로그, 가중치, 전문가 휴리스틱 결과를 공개한다.

| 재현 자료 | 규모/내용 | 검증 용도 |
|---|---|---|
| best_agent_networks.zip | 418.7 MB | 학습된 정책을 다시 평가 |
| MARL_logs.zip | 87.3 MB | 설정, 실행, 보상 및 로그 |
| heur_logs.zip | 226.8 kB | 전문가 휴리스틱, 최선 휴리스틱의 10,000 policy realisations 결과 |
| readme.txt | 1.8 kB | 자료 구조 |
| 전체 | 506.2 MB | 원 결과 검토, 재현(실행 여부는 별도) |

모든 수치와 파일명은 데이터 레코드 https://zenodo.org/records/8032339 기준이다. 구조물 k-out-of-n 사례는 3, 5, 10, 50, 100개 부품 구성이 있고 상관/비상관 열화 환경과 공동정비 비용의 유무를 비교할 수 있다. 해상풍력 구조물의 별도 환경도 있다. 원 논문은 최대 100 에이전트의 실험을 명시한다.

### 4.1 정확한 목적함수와 '무조치'의 의미

논문 §3은 각 기기의 검사/수리/무조치 선택이 열화의 상태분포에 영향을 주고, 시스템 실패확률에 실패 결과의 비용을 곱한 위험을 고려한다. 논문의 음의 보상 최대화를 양의 비용 최소화로 동등하게 표기하면 다음과 같다(부호 전환 및 기호 재명명, 원형 출처 https://openreview.net/forum?id=q3FJk2Nvkk).

$$
J(\pi)=E_{\pi}\!\left[\sum_{t=0}^{T-1}\gamma^t\left(c_F p_{F,sys,t}+\sum_{j=1}^{n}(c_{I,j,t}+c_{R,j,t})+c_{camp,t}\right)\right].
$$

$t$는 시간 단계, $T$는 에피소드 기간, $n$은 부품 수, $\gamma$는 할인계수, $\pi$는 정책, $p_{F,sys,t}$는 시스템 실패확률, $c_F$는 실패의 결과 비용, $c_{I,j,t},c_{R,j,t}$는 해당 시점 부품 검사 및 수리 비용(조치가 없으면 해당 항 0), $c_{camp,t}$는 공동 작업의 비용이다. 비용과 보상의 단위는 각 인스턴스 설정에 의존한다. 실제 조치가 매 시드에 무손실이어야 점수를 얻는 방식이 아니라 정책의 기간 합산 기대 보상을 비교한다. 수리의 물리 성공률만으로 순위를 매기지 않는다.

TAKT가 할 수 있는 검증(제안): 잠재적 품질 손실·라인 정지 위험, 공동정비 자원 경쟁 및 다수 고장을 단순화해 재현하고, 무조치 정책과 추천 정책을 같은 외생 위험 시나리오로 비교한다. 여러 개의 유지보수 작업을 한 번에 수행할 때 공통 정지 비용이 발생하는 모형도 독립 검증한다.

한계: IMP-MARL은 토목/해상풍력의 피로 열화 모델이다. 검사 후 센서 진단의 정확도를 AMS에 대입하거나 반도체 소모품 수명 분포의 계수를 가져오는 것은 검증 범위를 벗어난다. 논문은 큰 환경에서 협력 및 확장 문제를 남긴다고 명시한다(https://papers.nips.cc/paper_files/paper/2023/hash/a7a7c0c92f195cce85f99768621ac6c0-Abstract-Datasets_and_Benchmarks.html). 실제 개별 조치마다 짝지어진 공장 경제 손익과 독립적인 수리 후 재발 실측 자료는 not found. 공개 로그에 있는 최적 정책을 검증판의 독립 시험 데이터로 재사용하면 학습·평가 분리가 깨질 수 있으므로 새 시드와 환경을 별도 유지해야 한다.

## 5. 자산 D: 작업 지시와 실제 정비 완료의 시간·비용 원장 — WOMBAT

**문헌:** Rob Hammond, Aubryn Cooperman (2022), “Windfarm Operations and Maintenance cost-Benefit Analysis Tool (WOMBAT)”, NREL Technical Report, DOI https://doi.org/10.2172/1894867 ; https://www.osti.gov/biblio/1894867 . 공개 코드 https://github.com/NLRWindSystems/WOMBAT , 문서 https://nlrwindsystems.github.io/WOMBAT/ . Apache-2.0. SimPy 기반 DES이며 사례 규모는 구성에 따라 정해지므로 고정 문제 수/파일 용량 not found. 제공된 기본 구성과 예제는 문서의 Default Data Demonstration 및 Examples Reference를 이용한다.

문서에 기술된 동작: 고장이 발생하면 해당 부품의 운전 능력이 떨어지고 수리 요청이 정비 관리자로 전달된다. 정비 작업에 필요한 장비를 배정하고 이동 및 대기·정지 비용을 기록하며, 설명된 고장 사례의 수리가 완료되면 정상 상태로 리셋한다. 날짜 기반 유지보수 일정도 지원하는 버전이 있다. https://nlrwindsystems.github.io/WOMBAT/ . 특정 기기의 수리 후 'good-as-new' 복귀는 모형 가정이지 실제 열화의 독립 측정 결과가 아니다. 문서에 변경이 계속되고 이전 형식과 호환되지 않는 변경사항이 공지되어 있다.

### 5.1 TAKT에서 검증할 원장

WOMBAT의 고장·정비·자원 이벤트 구조를 본뜬 **제안**:

| 이벤트/상태 | 원장 필드 | 조치 성공에 대한 의미 |
|---|---|---|
| 고장 발생 | fault_id, equipment_id, t_fault, severity | 복구 시간의 출발점 |
| 정비 요청 | order_id, requested_at, approved_at, target_fault_id | 기존 주문과 신규 추천을 구분 |
| 정비 자원 대기 | assigned_at, start_at, queue_duration | 승인=실행 아님 |
| 정비 실행/완료 | completed_at, repair_cost, part_cost, labour_cost | 완료=물리 정상화 아님 |
| 상태 검사 | t_clear, state_check, recurrence, exposure | 복구와 재발의 독립 증거 |
| 운영 결과 | downtime, good_units, scrap, energy, total_cost | 경제적 가치 계산 |

권장 대조 실험: (a) 기존 승인 작업이 동일한 시점에 종료되는 경우, (b) AMS가 작업을 앞당겨 정지 시간은 줄지만 인력 비용은 증가하는 경우, (c) 중복 작업으로 비용만 발생하는 경우, (d) 자원 부족으로 실행 불가한 경우. WOMBAT의 공개 데이터가 이 네 조건의 반도체 정답을 제공하는 것은 아니며 TAKT 전용 테스트를 만들어야 한다. WOMBAT의 문서화된 작업 및 자원 상태 기계가 설계 근거이다(https://nlrwindsystems.github.io/WOMBAT/).

## 6. 자산 E: 소모품 정비의 확률제약과 공개 최적화 인스턴스

Anthony D. Cho, Rodrigo A. Carrasco, Gonzalo A. Ruz (2022), “Improving Prescriptive Maintenance by Incorporating Post-Prognostic Information Through Chance Constraints”, IEEE Access 10, 55924–55932, https://doi.org/10.1109/ACCESS.2022.3177537 . 논문 공개 설명과 코드: https://www.raxlab.science/publication/cho-2022-prmain-ieeeaccess/ ; https://github.com/raxlab/maintenanceBenchmarks .

취득: 저장소 v1.0(2022-01); MIT 라이선스 표기. datasets.xls(기기 ID, 부품 종류, 위치, MTTR 시간 및 RUL), scenarioGenerator.py(RUL 정규분포 시나리오 생성), 위치 그림 제공. 전체 크기 not found. 인스턴스 크기는 다음과 같다.

| 부품 수 | 기기 수 | 부품 종류 수 |
|---:|---:|---:|
| 26 | 4 | 8 |
| 50 | 6 | 17 |
| 100 | 8 | 20 |
| 150 | 9 | 20 |
| 200 | 10 | 20 |
| 500 | 20 | 20 |
| 1,000 | 20 | 20 |

출처: https://github.com/raxlab/maintenanceBenchmarks . 이 자료는 위험 허용에 따른 정비 일정 변경과 규모별 계산을 검증할 수 있지만, 실측 센서와 수리 후 상태가 포함된 대조 실험은 아니다. 공개 인스턴스 및 생성기가 논문에 나온 모든 최적화 및 예측 코드를 포함한다는 증거는 not found. 정규 RUL 생성 모형은 TAKT 소모품의 양수 수명·우측 꼬리·Weibull 가정과 자동으로 일치하지 않는다. 생성기에 음수 RUL 보정 등이 구현되어 있는지는 실행/코드 감사하지 않았으므로 not found.

논문이 확립하는 비교 방향은 총 정비 비용과 실패확률 간 균형이다. TAKT용 확률제약을 다음과 같이 제안한다(원 논문의 제약식 그대로가 아니라 이식):

$$
\min_{\pi} E[C(\pi)]\quad\text{s.t.}\quad
P(N_{\mathrm{fail}}(\pi)>k)\le \epsilon.
$$

$N_{\mathrm{fail}}$은 기간 내 실패 건수, $k$는 허용 실패 건수, $\epsilon$은 초과확률 한도이다. $k,\epsilon$은 물리·품질 위험 수준을 기준으로 사전 승인할 값이며, TAKT에 맞는 값은 not found. 모든 경제 손실 시드를 금지하는 것과 달리, 이 구조는 정말로 제한해야 하는 실패 위험과 평균 비용을 분리한다. 근거: https://doi.org/10.1109/ACCESS.2022.3177537 .

## 7. 자산 F: 반도체 fab 운영·센서 모니터링용 외부 검증

### 7.1 SMT2020 및 PySCFabSim

Denny Kopp, Michael Hassoun, Adar Kalir, Lars Mönch (2020), “SMT2020—A Semiconductor Manufacturing Testbed”, IEEE Transactions on Semiconductor Manufacturing 33(4), 522–531, https://doi.org/10.1109/TSM.2020.3001933 . 저자 측 서지 https://cris.ariel.ac.il/en/publications/smt2020-a-semiconductor-manufacturing-testbed-3/ . 다운로드: University of Hagen의 Simulation Models 페이지 https://p2schedgen.fernuni-hagen.de/downloads/simulation 에 SMT2020뿐 아니라 MIMAC 및 Backend Model도 등록되어 있다. 데이터셋의 구체적 재배포 라이선스, 현재 압축파일 크기, 파일별 행 수는 확인한 다운로드 목록에서 not found.

공개 구현 https://github.com/prosysscience/PySCFabSim-release (MIT). README에는 requirements 설치 후 reproduce_dispatcher_experiments.sh로 FIFO 및 CR 정책을 재현하는 방법이 명시되어 있다. SMT2020 데이터는 별도로 제공받는다. AMHS 확장 SMAT2022는 Kwanwoo Lee, Siyong Song, Daesoon Chang, Sangchul Park의 공개 저장소 https://github.com/kwoo-lee/SMAT2022 에 HVLM, LVHM 및 각각의 확장형 HVLM_E, LVHM_E, 4개 XLSX 모델이 있으며, 원본 fab 모델에 물류 속성을 추가한다. SMAT2022 별도 재배포 라이선스와 바이트 크기는 not found.

TAKT에서는 물류 지연과 장비 정지의 생산 영향이 분리되도록 정책 대조군을 구성하는 데 유용하다. 예컨대 수리 장비가 정상화된 이후에도 병목 때문에 수율·생산량이 늘지 않는 경우, 정비 전후 장부와 설비 상태를 별도 저장한다. 하지만 공개 fab 시나리오에서 AMS의 센서 원인/레버 정답, 사람·사고·차량 이벤트의 직접 치료 효과와 안정 복구 판정은 not found. 기존 모델을 독립 fab 운영 대조용으로 제한하며, 공정 물리 측정의 기준으로 삼지 않는다.

### 7.2 DTU Extended Tennessee Eastman + pyTEP: 운전 상태·시드·일시적 증상

Christopher Clarc Reinartz, Murat Kulahci, Ole Ravn (2021), “An extended Tennessee Eastman simulation dataset for fault-detection and decision support systems”, Computers & Chemical Engineering 149, 107281, https://doi.org/10.1016/j.compchemeng.2021.107281 . 자료: https://doi.org/10.11583/DTU.13385936.v1 ; https://data.dtu.dk/articles/dataset/Tennessee_Eastman_Reference_Data_for_Fault-Detection_and_Decision_Support_Systems/13385936 ; 공공 카탈로그 라이선스 확인 https://datasetcatalog.nlm.nih.gov/dataset?q=0002856618 .

DTU 레코드의 전체 다운로드 크기는 132.96 GB, CC0. 28 고장·6 운전 모드·고장별 500 시드 반복, 각 시뮬레이션 100시간, 샘플링 3분; 별도로 세트포인트 변경과 모드 전이 포함. 기본 고장×모드×시드 조합을 단순 곱하면 84,000개이며 다른 강도·정상·전이 데이터를 합친 정확한 총 시뮬레이션 수는 not found. 논문은 PCA 통계량을 사용한 공정감시와 ARL 평가를 제시한다(https://orbit.dtu.dk/en/publications/an-extended-tennessee-eastman-simulation-dataset-for-fault-detect/).

검증 대상: AMS의 운전상태 분리, 샘플링/패턴 창, PCA 대표 센서, 고장 검출 지연, 정상 모드 전이에 대한 불필요한 추천. 예를 들어 다음과 같이 ARL을 구현할 수 있다(일반 ARL 정의를 본 데이터의 검출 평가에 적용):

$$
\widehat{ARL}=\frac1n\sum_{i=1}^{n}L_i
$$

$L_i$는 평가 시작점(정상 또는 고장 주입점에 따라 구분)부터 첫 경보까지의 샘플 수. 미검출의 우측 검열은 상한 대입값과 별도 미검출 비율을 함께 공개하며, 주입 전 경보는 별도 오경보로 처리한다. 실제 제어 조치 후 위험·경제 가치의 증거로 정적 TEP를 사용할 수 없다.

대화형 확장: Christopher Reinartz, Thomas T. Enevoldsen (2022), “pyTEP: A Python package for interactive simulations of the Tennessee Eastman process”, SoftwareX 18, 101053, https://doi.org/10.1016/j.softx.2022.101053 . 보존 코드 https://github.com/ElsevierSoftwareX/SOFTX-D-21-00069 ; 문서 https://pytep.readthedocs.io/en/latest/ . 논문의 코드 메타데이터 v0.1.0, BSD-3-Clause, Python 3.7, MATLAB/Simulink R2019a–R2020b 테스트. Python API로 조건 변경 및 결과 저장을 할 수 있으나 라이선스 활성화된 MATLAB이 필요하다. 즉 코드가 개방되어도 실행환경이 완전 무료라는 의미는 아니다. 고정 벤치마크 사례 수나 설치 용량 not found.

TAKT용으로는 같은 주입 상태에서 세트포인트를 변경하는 조치와 현재 정책을 비교하는 소규모 대조군을 추가할 수 있다. 표준 제공된 실행 조치-경제 평가 계약은 not found. 화학 연속 공정과 반도체 이산 공정 사이의 모델 불일치는 명확하다.

### 7.3 UCI SECOM: 실제 fab 센서는 있지만 수리 결과가 없다

Michael McCann, Adrian Johnston (2008), SECOM, UCI Machine Learning Repository, https://doi.org/10.24432/C54305 ; 다운로드 메타데이터 https://archive.ics.uci.edu/dataset/44/secom . UCI 레코드 1,567 사례, 특성 메타데이터 591(센서 열과 별도 라벨·타임스탬프 열을 데이터 로더에서 구분 확인할 것), 결측치, pass/fail 결과. 라이선스 CC BY 4.0. UCI 레코드 기준 104개 실패 사례. 직접 파일 접근은 이번 조사에서 오류가 발생해 원시 열 개수 및 결측 패턴을 독립 재계산하지 않았다.

정적 분류에 적용할 점수(제안, 표준적인 정의):

$$
BER=\frac12\left(\frac{FN}{TP+FN}+\frac{FP}{TN+FP}\right),\qquad
Recall=\frac{TP}{TP+FN}.
$$

$TP,FN$은 실제 불량 중 검출/미검출, $TN,FP$는 실제 양품 중 정상/잘못된 경보의 건수이다. 양품/불량 비율의 불균형 때문에 전체 정확도만으로 평가하지 않는다. 분모가 0인 분할은 not applicable로 표시한다. 데이터 출처 https://doi.org/10.24432/C54305 .

SECOM으로 AMS 센서 선택·불량 예측의 비교 실험은 가능하다. 그러나 설비 단위 정답 원인, 수행된 maintenance, fault clear/recurrence 및 경제 대조군은 not found. 따라서 SECOM 점수가 오르면 AMS의 조치 성공률이 상승했다는 주장은 성립하지 않는다. 라벨을 미리 보거나 동일 시간 인접 자료를 임의 분할해 누출하는 위험을 막도록 그룹/시간 분할을 별도 설정한다(본 보고서의 검증 규칙).

## 8. 자산 G: '고칠 수 있음'과 '실제로 고침'을 구별하는 실제 수리 자료

Open Repair Alliance, Open Repair Data Standard(ORDS) 및 공개 수리 데이터. https://openrepair.org/open-data/downloads/ ; https://standard.openrepair.org/standard.html ; https://openrepair.org/open-data/open-standard/ . 공개 다운로드 페이지에서 확인한 2025-10(2025-07까지) 판에는 전기·전자제품(EEE) 수리 시도 305,649행이 있으며 CC BY-SA 4.0이다. 검색 색인은 2026-10 업데이트 판에 EEE 416,282행 및 non-EEE 203,591행을 표시하나(동일 다운로드 페이지), 직접 연 페이지는 2025 판이었다. 따라서 재현 대상으로는 직접 확인한 2025 판의 숫자만 고정하고 실제 다운로드 파일 날짜·행 수를 다시 대조할 것. 다운로드에 이메일 입력 폼이 표시되어 있으며 이번 조사에서 제출하지 않았다.

| ORDS repair_status | 정의의 요지 | TAKT로 이식할 의미 |
|---|---|---|
| 1 Fixed | 수리자/소유자가 계속 사용할 수 있다고 만족 | 수리 완료 후 상태 확인 |
| 2 Repairable | 아직 해결 안 됐지만 추가 단계/전문 도움을 식별 | 조치 가능, 아직 미복구 |
| 3 End of life | 수리의 경제성 또는 현실성이 없다고 판단 | 부품/도구/비용 제약에 의한 불가 |
| 0 Unknown | 결과 미확인 | 데이터 부족, 실패와 구분 |

원 코드값·정의 및 repair barrier(부품 불가/과도한 가격, 도구·정보 부족 등)의 출처 https://standard.openrepair.org/standard.html . 이는 산업 장비 정비 효과의 측정 표준이 아니라 소비재 공동체 수리 기록 규약이다. 수리 상태는 당사자 판단이며 동일 장비 장기 추적, 재발 및 무조치 대조군, 수리비의 완전 실측 원장은 not found. 문제 설명은 자유텍스트로 되어 있어 분석이 어렵다는 점도 표준이 명시한다. 분류 스키마와 누락/조치불가 상태를 테스트하는 데만 이용한다. 공개 실측 기록이라는 이유로 TAKT 장비 수리 확률을 보정하지 않는다. CC BY-SA 데이터 재배포 시 동일조건·출처 표시를 준수하고, 상용 코드와 데이터의 배포를 구분한다.

### 8.1 PHM 2013: 기존 보고서에서 다룬 챌린지의 재사용 한계

PHM Society 2013 Maintenance Action Recommendation Data Challenge의 주최 페이지는 네 종류의 데이터, 훈련 case→problem ID(2.25 kB), nuisance(80.43 kB), 훈련/시험 event & parameter CSV를 설명한다. https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2013/phm-data-challenge/ . 2013-04-18 주최 공지 https://phmsociety.org/phm-data-challenge/ 는 확인된 문제의 추천 및 nuisance에 대해 추천하지 않는 것을 평가한다. 세부 물리 데이터 설명은 독점 정보 사유로 제한되며, 현재 원시 다운로드 URL 동작 및 데이터 재배포 라이선스는 not found(페이지 직접 열기 시간초과, 검색 색인에서 명세 확인).

정답은 problem ID 또는 none으로, 적중과 불필요한 추천을 구분한다. 이미 일반 F02 보고서에서 해당 공식과 PHM 2025의 예측 점수를 다뤘으므로 여기서는 반복하지 않는다. 이 챌린지에서 취할 재사용 핵심은 아무 레버도 권하지 않아야 하는 음성 사례를 분모에 남기는 것; 실제 수리가 실행되거나 경제 장부가 측정된 것은 아니다. 자연종료 및 기존 승인 정비가 있는 이벤트를 정확히 '증분조치 불필요'로 분류하는 테스트는 TAKT가 따로 구축해야 한다.

## 9. 채점 코드 자산: 시드별 원시 데이터가 있어야 실행할 수 있다

### 9.1 라이브러리 목록

| 도구/취득 | 라이선스 / 크기 | 직접 쓸 기능과 한계 |
|---|---|---|
| SciPy, pip install scipy; https://github.com/scipy/scipy/blob/main/LICENSE.txt | BSD-3-Clause; 바이너리 크기 플랫폼별, not found | 정확 이항검정, 쌍을 유지한 bootstrap. 클러스터 의존성 및 매우 작은 표본은 자동 해결하지 않음. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html |
| PyMC, pip install pymc; https://github.com/pymc-devs/pymc | Apache-2.0(라이브러리), 예제 노트북 MIT; 용량 not found | 계층적 이항 모델·부분 풀링, 사전분포 민감도. 사례 https://www.pymc.io/projects/examples/en/latest/case_studies/hierarchical_partial_pooling.html |
| CVXPY, pip install cvxpy; https://github.com/cvxpy/cvxpy | Apache-2.0; 크기 not found | 샘플 CVaR 계산 및 볼록 제약 최적화. 임의의 TAKT DES 목적함수까지 볼록해지는 것은 아님. https://www.cvxpy.org/api_reference/cvxpy.atoms.other_atoms.html |

이들은 검증용 소프트웨어이지 공장 데이터셋이 아니다. 공개 문서에서 기능을 확인했으며 본 조사에서 설치/실행하지 않았다. 버전 lock, 코드와 의존성 라이선스는 실제 반입 시 확인한다.

### 9.2 소표본의 정확 검정: 짝을 보존하고 원시 집계를 남긴다

각 event $e$, seed $s$에 대해 기준 정책 $b$ 및 추천 정책 $a$의 물리적 복구 여부를 $Y^b_{es},Y^a_{es}\in\{0,1\}$로 두자. 두 값이 모두 1인 경우에는 추천이 더 빨리 복구했는지 별도 시간을 비교한다. 이항 차이에 대한 discordant pairs:

$$
n_{01}=\#\{Y^b=0,Y^a=1\},\quad n_{10}=\#\{Y^b=1,Y^a=0\}.
$$

독립인 짝의 교환가능성(귀무가설에서 두 discordance 방향 확률이 같다)이 성립할 때, $X\sim Binomial(n_{01}+n_{10},1/2)$, 단측 개선 검정의 정확 p값은 $P(X\ge n_{01})$. 전 시드가 좋았다는 조건과 다른 질문을 검정한다. SciPy의 binomtest API https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html 를 이용한다.

    from scipy.stats import binomtest
    n = n01 + n10
    p = binomtest(n01, n, p=0.5, alternative="greater").pvalue if n else None

$n=0$은 개선에 대한 discordance 정보가 없음이지 복구 우월성의 입증이 아니다. 같은 pinned moment 또는 공장판/공통 시드의 여러 고장을 독립 짝으로 부풀리지 않는다. 이벤트가 중첩되어 비용을 공유하면 비용 효과는 판 단위 평가에서 먼저 집계한다.

경제차 $g_s=C^b_s-C^a_s$에 대해서는 평균과 산포, 시드별 값 자체를 보존한다. 가정상 독립이며 쌍 차이가 정규분포라면 단측 하한 $L=\bar g-t_{1-\alpha,n-1}s_g/\sqrt n$ (단위는 비용)으로 비열등성 $L>-M$을 판정한다. 부호검정은 중앙/부호 성향에 관한 검정으로 평균 비열등성의 검정이 아님을 명시한다. SciPy paired bootstrap을 보조적으로 쓸 수 있지만 표본 3~5개에서는 극단 꼬리와 신뢰구간의 안정성을 기대하지 않고 원자료·민감도·판정유보를 함께 표시한다. 공식 API는 paired=True일 때 동일 인덱스를 뽑을 수 있고 BCa 등 여러 구간을 지원한다. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html . 비열등성 마진의 사전 정당화는 기존 F02의 규제 지침 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials 을 통계적 원리로만 참고한다. 공장 마진 값은 not found.

### 9.3 부분 풀링과 작은 표본의 실패를 분리

PyMC 공식 예제는 베타-이항 부분 풀링으로 작은 그룹의 추정치를 전체 집단의 정보로 보완한다. Vladislavs Dovgalecs 등, PyMC examples, 노트북(최초 2016년, 이후 갱신), https://www.pymc.io/projects/examples/en/latest/case_studies/hierarchical_partial_pooling.html . 원 연구 Efron & Morris(1975), Journal of the American Statistical Association 70, 311–319는 예제의 출처이다.

우리 실험에서는 단순 비교 가능한 이벤트 군에 한해 다음 모델을 제안한다. $z_{es}$는 해당 시드에서 추천의 귀속 가능한 복구 여부, $p_{es}$는 그 확률, $c[e]$는 고장 유형, $m[e]$는 pinned moment, $s$는 같은 판에 걸쳐 공유되는 시드 그룹이다.

$$
z_{es}\sim Bernoulli(p_{es}),\quad
logit(p_{es})=\mu+u_{c[e]}+v_e+w_{m[e]}+q_s.
$$

각 랜덤효과는 정규 계층 사전분포(스케일은 추정·감도 확인). 경제차는 별도의 연속값 계층모형을 사용하고 이상치에 민감한 정규모형과 Student-t 모형을 비교한다. 이벤트가 시드에 중첩되는지, 시드가 여러 이벤트에 공통인지 확인해 실제 의존 구조에 맞춘다. 위 모델은 데이터량에 비해 효과 수가 너무 많으면 식별이 어려울 수 있으므로 모든 항을 기계적으로 적합하지 않는다. 공장별 시드 원장과 오라클 결과가 있어야 한다. 고장 유형별로 효과를 분리하고 분모 가중 전체율 $ \sum_c(N_c/N)\hat p_c $와 유형별 평균을 함께 표시한다. 관측된 고장 유형에서 구조상 레버가 없는 경우를 정비 가능한 기기와 억지로 풀링하지 않는다.

표본 크기의 한계(이항 모형에서 수식으로 도출): 손실이 날 확률이 $1-p$이고 시드가 독립이면 전 시드 비손실 통과 확률은 $p^n$이다. 실제 $p$가 일정해도 $n$ 증가에 따라 통과율이 감소한다. 또한 5/5 성공으로도 단측 95% exact 하한은 $0.05^{1/5}\approx0.549$에 불과하다. 따라서 작은 표본의 100%와 모든 미래 조건의 성공 보장은 다르다. SciPy exact interval을 통해 재현 가능: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html . 이 수치는 사용자 사례의 실제 모집단 확률 추정이 아니라 독립 이항 모형의 계산 예시이다.

## 10. TAKT에 추가할 고장 해결 판정 계약(공개 자산에서 추출한 설계 제안)

### 10.1 동일한 상태에서 세 팔로 분기

각 고장 ID에 대해 $t_0$에서 동일 상태 스냅샷을 복원한다.

- B(현행 정책): 기존 승인 정비 작업과 모든 현행 제어 포함.
- A(AMS 추천): B에 AMS가 120초 예산 내에서 실제 선택한 증분 조치만 적용.
- N(방치): 해당 고장을 위한 대응을 하지 않는 참고 팔. 기존 승인 작업을 취소하는 등의 가상 방치 정책은 운영 성능 평가가 아니라 잠재 위험 분석에서만 사용한다.
- O(선택적 오라클 팔): 참 설비의 정비 등 유효성 상한을 조사하는 별도 실험. 추천 알고리즘 성공으로 세지 않는다.

A–B를 주 비교로, N–B를 기존 정비의 가치, N–A를 총 잠재위험 감소의 보조 비교로 쓴다. 근거 구조: 상태 오라클 https://arxiv.org/html/2605.07161v1 ; 유지보수 요청·자원 및 예정 정비 https://nlrwindsystems.github.io/WOMBAT/ ; 유지보수와 무조치 정책 https://github.com/moratodpg/imp_marl ; 현행 감시 유무 https://usnistgov.github.io/simprocesd/examples.html .

난수 재현 규칙(제안): 외생 주입/환경/생산 수요, 고장 수명 및 수리 품질의 난수 스트림을 이름과 개체 ID/발생 차수로 분리하고, 분기 때문에 random call 횟수가 바뀌어도 외생 스트림을 맞춘다. 조치에 의해 실제 상태가 달라지는 내생 사건까지 강제로 동일하게 만들지는 않는다. 시드만 같다고 동일 외생 경로라고 가정하지 않고 trace/hash로 확인한다. 모델 버전, 입력판, 오라클 버전, 시드 목록, horizon, 마진, 재현 명령을 잠근다. 고장 제거 오라클에는 주입 ID 및 실제 내부 상태를 제공하되 추천 모듈에는 미래 정답을 주지 않는다.

### 10.2 물리적 복구, 인과 귀속 및 지속성

$F_{es}^x(t)$를 고장 인스턴스의 실제 활성 상태(0/1), $Q^x(t)$를 장비·제품 정상 조건의 predicate, $x\in\{A,B\}$, $H$를 조치결정 이후 관찰 길이, $W$를 안정화 기간, $W_r$를 재발 관찰기간(모두 일관된 시뮬레이션 시간 단위)으로 둔다. 복구 완료는 $W$ 전체가 관측되어야 인정한다.

$$
T^x=\inf\{t\ge t_0:F^x(u)=0,\ Q^x(u)=1\ \forall u\in[t,t+W]\}.
$$

$T^x$가 미관측이면 검열로 기록한다. 복구 성공 $Y^x=1$은 $T^x+W\le t_0+H$이고 정상 상태 확인을 마친 경우, 아니면 0(관찰 누락은 별도 unknown). 재발 $R^x=1$은 $T^x+W$ 이후 $W_r$ 구간에서 같은 근본원인의 고장 또는 정상조건 위반이 나타난 경우이다. 관찰창 부족은 0이 아닌 censored로 표시한다. 지속성 조건을 정의한 설계의 근거 https://arxiv.org/html/2605.07161v1 .

재발을 포함한 총 고장 노출 시간을 별도로 계산한다.

$$
D^x=\int_{t_0}^{t_0+H}F^x(t)\,dt,\quad \Delta D=D^B-D^A .
$$

이산 엔진에서는 합 $\Delta t\sum_t F^x(t)$로 계산. $D$ 단위는 시간 또는 tick, $\Delta t$는 시뮬레이션의 시간 간격(이번 공장판의 값 not found, 물류판의 30초를 그대로 사용하지 않음). 생산·품질 영향 면적 $Z^x=\int z^x(t)dt$도 별도 기록할 수 있으며 $z$는 사전 정의한 정상 기준 대비 손실률이다. 단위가 다른 $D,Z$를 임의 합산하지 않는다.

시드별 action-attributable stable recovery의 제안 정의: A에서 실제 복구 및 재발 검사를 통과하고, B보다 유의미하게 노출이 감소하거나 B에서 관찰 기간 안에 복구하지 못하거나 B 대비 재발을 예방했으며, 중요한 다른 상태를 악화시키지 않는 경우. 최소 의미 차이 $\delta_D$ 및 품질 조건은 사전에 고정한다. 재발을 막았다는 결론 역시 양 팔 모두 충분한 후속 관찰이 있어야 한다. B와 A가 같은 시각에 자연종료 또는 기존 정비로 복구했다면 A의 복구 원인은 증명되지 않았다. 짧은 사건이 자연적으로 종료되더라도 사고 피해/품질 영향만 줄인 조치는 'mitigated'로 별도 인정하고, 물리적 고장 제거 점수는 부여하지 않는다. 이는 SREGym의 문제별 오라클을 인과 비교로 보강하는 TAKT 설계 선택이다.

### 10.3 방치 위험이 반영되는 경제 평가

기간 $H$의 순 비용을 다음과 같이 정의한다.

$$
C^x_{es}=C_{\rm repair}^x+C_{\rm labor}^x+C_{\rm parts}^x+
C_{\rm downtime}^x+C_{\rm scrap}^x+C_{\rm energy}^x+C_{\rm other}^x+
V_{\rm terminal}^x .
$$

모든 항은 동일 화폐 또는 일관된 시뮬레이션 비용 단위로 환산한다. 생산량 차이는 이중 계산되지 않는 순기여이익 차이로 포함한다. 이미 기간 내 실현된 고장 손실과 기간말 잠재손실을 중복 가산하지 않는다. $V_{\rm terminal}$은 관찰 종료 후 남은 위험의 기대 비용(가정 및 민감도 별도)이며, 입증된 모델이 없으면 not found로 두고 짧은 기간과 장기 연장판을 병기한다.

예: 단일 후속 실패에 대한 단순 모델 $V_{\rm terminal}^x=p^x_{future}c_F$, $p^x_{future}$는 명시된 후속 기간의 실패 확률, $c_F$는 사건당 비용. 일반 모델에서는 이후 정책과 상태를 조건부로 고려해야 하며, IMP-MARL의 단계별 실패 위험 항은 이와 같은 평가 설계의 참고이다(https://openreview.net/forum?id=q3FJk2Nvkk). TAKT의 실패확률과 단가의 검증된 공개값은 not found.

짝 차이 $g_{es}=C^B_{es}-C^A_{es}$는 양수가 추천의 가치이다. 방치 대비 회피위험 $E[C^N-C^A]$와 기존 정책 대비 증분 가치 $E[g]$를 모두 표시하되 해결 채점에는 후자를 사용한다.

공개 CVXPY의 샘플 CVaR 정의와 동등한 구현:

$$
\widehat{CVaR}_{\beta}(L)=\min_\eta\left(\eta+\frac{1}{n(1-\beta)}\sum_s\max(L_s-\eta,0)\right)
$$

$L_s$는 손실(비용, 큰 값이 나쁨), $\beta$는 신뢰 수준, $\eta$는 보조 비용 변수. 동일 가중 시드에서 가장 큰 $(1-\beta)n$개 손실에 해당하는 평균으로 계산하며 경계가 정수가 아니면 분수 가중한다. 정확한 API https://www.cvxpy.org/api_reference/cvxpy.atoms.other_atoms.html .

$$
\Delta J=(\overline C^B-\overline C^A)+
\lambda[\widehat{CVaR}_\beta(C^B)-\widehat{CVaR}_\beta(C^A)].
$$

$\lambda\ge0$는 무차원 위험회피 가중치. 비용의 CVaR 차이와 차액의 CVaR은 서로 다른 위험 질문이므로 $\widehat{CVaR}_\beta(-g)$도 필요 시 추가 표시하되 동일 지표로 바꾸어 읽지 않는다. 작은 시드 수에서 $\beta=0.95$ 같은 꼬리 수준은 사실상 최댓값 하나로 결정될 수 있으므로 추론 가능한 근거 없이 강제하지 않는다. 위험모형에 신뢰할 수 있는 충분한 시드가 없으면 스트레스 테스트 최악값을 별도 기술하고 CVaR 판정을 유보한다. $\lambda,\beta,M$ 및 각 위험 예산의 TAKT 정답은 not found.

### 10.4 최종 상태 라벨과 집계: 기존 0/81의 의미를 보존

한 개의 점수 대신 **세 종류의 성공률**을 원자료에서 재계산한다.

$$
S_{\rm physical}=\frac{\#\{\text{귀속된 안정 복구 사건}\}}{N_{\rm all}},\quad
S_{\rm resolved}=\frac{\#\{\text{귀속된 안정 복구 + 경제 허용 + 안전}\}}{N_{\rm all}},
$$

$$
S_{\rm decision}=\frac{\#\{\text{적절한 실행 또는 적절한 보류 사건}\}}{N_{\rm all}}.
$$

$N_{\rm all}=81$인 현재 계약의 사건 분모를 고정하고, 명시적 하위 분모 $N_{\rm actionable}$도 별도 게시한다. '적절한 보류'는 기존 정책으로 충분하거나 조치가 불필요하다는 오라클/대조군 증거가 있고 안전·경제 판단이 맞는 경우이다. 레버가 없다는 사실만으로 자동 정답 보류가 되지 않는다. 각 event의 물리 성공 확률은 모든 예정 시드 중 성공한 시드 비율과 불확실성으로 평가한다. 원래의 모든 시드 동시 성공 조건을 물리·경제 전부에 자동 이식하지 않는다. 사건 단위 합격에 필요한 최소 귀속 성공확률 $p_*$, 시간 개선 최소값 $\delta_D$, 정상판정/재발 창, 비용 마진 $M$, 안전제약은 고장 유형별 물리 요구와 업무 목적에 따라 시험 전에 고정한다. 구체적 값은 not found.

추천의 합격 여부는 경제 비열등성의 사전 정한 하한 기준과 필수 품질·안전 제약을 함께 만족하는지로 결정한다. 평균 이득은 설명 열이며 불확실성을 무시하고 자동 합격시키지 않는다. 위험가중 목표를 공식 채점에 사용할지는 별도 계약으로 정한다.

| 상태 | 판정(제안) | 분모 처리 |
|---|---|---|
| resolved | 귀속 안정 복구, 재발/부작용 제약, 경제 비열등성 통과 | 전체 분모의 성공 |
| physical-only / econ-unacceptable | 안정 복구 근거는 충분, 경제 허용 범위 밖이라는 근거 또는 위험제약 위반 | 물리 성공만 |
| physical-only / econ-inconclusive | 복구는 입증, 경제 판단에 자료 부족 | 물리 성공만, 종합 유보 |
| mitigated | 손상·영향 시간 단축 또는 피해 감소, 아직 제거하지 못함 | 별도 완화 성과 |
| natural-recovery | B/A 모두 자연종료하고 유의미한 증분 효과 없음 | 복구 성공 아님, 적절한 보류 가능 |
| baseline-covered | 기존 승인 작업이 회복을 설명하고 새 조치 효과 없음 | 기존 정책의 성과, 적절한 보류 가능 |
| no-feasible-lever | 현재 허용 레버로 실행 불가 | 능력 한계로 별도 집계 |
| timeout / no-recommendation | 실제 시간제한 내 추천 없음 | 정책 실패 또는 유보 원인 기록 |
| failed / harmful | 상태 개선 없음 또는 필수 안전조건 위반 | 실패 |
| inconclusive / censored | 추론 또는 추적 자료 부족 | 삭제하지 않고 유보 |

이 표의 원칙에 대한 자산 근거: SREGym의 문제별 복구와 제한시간(https://arxiv.org/html/2605.07161v1), ORDS의 실제 완료/가능/불가/미확인(https://standard.openrepair.org/standard.html), PHM의 nuisance 억제(https://phmsociety.org/phm-data-challenge/), IMP-MARL의 위험 비용(https://openreview.net/forum?id=q3FJk2Nvkk), WOMBAT의 정비 요청/완료 상태(https://nlrwindsystems.github.io/WOMBAT/). 이들은 TAKT의 라벨 규칙을 그대로 제공하지 않으며 조합은 본 보고서의 제안이다.

기존 사용자 제공 잠정 결과는 62 pinned moments, 81 scorable events, 검출 59/65 → 설비 14/71(복수 허용 42/71) → 원인 8/71 → 레버 7/71 → 종합 0/81. 별도 표적 시험에서 6건 물리 복구 중 5건은 모든 시드 경제 비손실 조건에서 탈락, 그 중 3건의 평균 이득이 양수. 직접 정비 오라클 5/5, 상위 용의 설비 정답 16/92, 79초/후보·120초 결정 예산. 이것은 프로젝트 제공 숫자이지 공개 실험 결과가 아니다. 내부 개별 시드·사건 식별자, 각 표의 표본 중첩, 회복·재발 창과 경제 원장이 not found이므로 새 규칙으로 81건을 재채점할 수 없다. 6건의 물리 복구를 81건의 추천 성공에 그대로 더하거나 세 양의 평균 사례를 resolved로 확정하면 안 된다. 오라클 사례와 실제 추천 사례도 분리한다. 현재 0/81은 기존 엄격 계약의 결과로 유지하고 신규 계약 결과를 병기한다.

## 11. 재현 패키지의 최소 계약 및 판정기 테스트

이 절은 공개 자료에서 얻은 평가 구조를 직접 실행할 수 있게 만드는 **TAKT용 설계안**이며, 기존 저장소 코드 변경을 요구하거나 실행 결과를 주장하는 것이 아니다.

### 11.1 원시 데이터 스키마

| 테이블 | 키/핵심 열 | 비고 |
|---|---|---|
| events | scenario_id, moment_id, event_id, true_equipment, cause_type, start_tick, planned_order_id, eligibility_at_decision | 고장 주입 명세, 오라클만 정답 사용 |
| runs | event_id, seed_group, arm, snapshot_hash, exogenous_stream_hash, horizon, sim_version, oracle_version | B/A/N/O; 짝 검증 |
| decisions | event_id, arm, proposed_equipment, cause, action, decision_wall_ms, executable, abstain_reason | 120초 예산과 구분 |
| trajectories | run_id, simulation_time, fault_active, healthy_predicates, damage, sensor, quality | 실제 시계와 벽시계 분리 |
| maintenance | run_id, order_id, requested_at, approved_at, start_at, completed_at, result, cost | 예정 주문 및 중복 감지 |
| ledger | run_id, cost_component, amount, unit, booked_at, terminal_flag | 동일 기간·가격 기준 |
| outcomes | run_id, clear_time, censored, recurrence, restricted_duration, total_cost, safety_flags | 상태 오라클 출력 |
| verdicts | event_id, paired_n, effect, interval, physical_status, economic_status, decision_status, final_status, contract_version | 원장으로 다시 계산 가능 |

참고한 재현 아키텍처: https://zenodo.org/records/8032339 (config/run/info 로그), https://usnistgov.github.io/simprocesd/examples.html (스냅샷/반복), https://arxiv.org/html/2605.07161v1 (문제별 오라클), https://standard.openrepair.org/standard.html (상태 구분). 실제 구현에서는 공통 사건이 발생한 복수 평가에서 같은 전체판 비용을 사건마다 합산하는 오류를 방지한다.

### 11.2 단위 테스트용 합성 인스턴스(실측값이 아님)

| fixture | B / A | 의도한 판정 |
|---|---|---|
| T1 | B 계속 고장, A 수리 후 안정, 품질 안전 | physical pass; 경제는 별도 |
| T2 | B/A 모두 3 tick에 자연종료, A에서 불필요한 작업 | natural-recovery + 잘못된 실행 |
| T3 | B/A 모두 승인된 기존 주문에 의해 같은 시각에 복구 | baseline-covered, 추가조치 무공 |
| T4 | A가 기존 작업을 앞당겨 복구시간 단축, A 비용 증가 | physical pass, 경제 마진/장기 위험으로 재판정 |
| T5 | A의 경보만 꺼지고 고장 내부 상태는 활성 | physical fail |
| T6 | A의 센서는 회복 후 같은 고장이 재발 | 안정화/재발 판정 실패 또는 검열 |
| T7 | A의 경제차 [10, 10, -1] 비용 단위 | 전 시드 무손실 실패, 평균 19/3 양수; NI는 자료에 따라 유보 |
| T8 | A가 예산 초과 또는 실행 권한/자원 없음 | timeout 또는 no-feasible-lever |
| T9 | A/B 같은 외생 난수 스트림의 확인 실패 | 평가 무효/재현 오류, 성공 실패 분모와 사유 공개 |
| T10 | 고장 상태는 유지되지만 A가 제품 피해를 줄임 | mitigated, 해결은 아님 |
| T11 | 단기 순비용은 증가하나 후속 대형 손실 감소 | 장기 기대비용과 꼬리위험 검토 |
| T12 | 관찰 종료 전 복구했지만 재발 창이 미완료 | censored, 재발 0으로 기록 금지 |

각 테스트의 수치는 판정기 단위 테스트를 위한 인공 입력이다. 외부 출처가 제공한 실험값이 아니다. 설계 근거는 SREGym 오라클, ORDS 결과 라벨, IMP-MARL 위험 모델, SimPROCESD 예제, WOMBAT 작업 상태, SciPy 통계 함수(각 URL은 앞 절). 합성 fixture의 재현은 채점기 논리의 검증이지 물리 모델의 외부 검증이 아니다.

### 11.3 실행 우선순위 및 한계

P0: 위 합성 판정기 테스트, 81개 이벤트의 원래 계약/새 계약을 동일 원장으로 비교, 각 고장 유형 및 레버 불가 사유의 집계. P1: SimPROCESD 예제와 IMP-MARL 공개 휴리스틱 로그로 비용·확률·반복 구조 검증. P2: SREGym의 상태 오라클 패턴을 자체 테스트에 반영하고 DTU 데이터 일부의 운전 상태·PCA·오경보 검증. P3: SMT2020/PySCFabSim로 생산 운영에 대한 간접 검증, WOMBAT 작업 스케줄 모형 및 Cho 인스턴스로 정비 계획 대조. P0~P3는 조사자의 제안 우선순위이지 공개 프로젝트의 개발 일정이나 성능 순위가 아니다.

확인된 것과 확인되지 않은 것을 구분한다. **확립된 공개 사실:** 실행 가능한 오라클 기반 SRE 벤치마크와 제조라인 정비 DES, 위험 비용을 포함하는 정책 환경, 재현 가능한 정적 센서 자료가 존재한다. **통상적 구현 선택:** 기대 경제가치·물리적 정상화·오경보를 각기 따로 기록하고, 통계 라이브러리와 저장된 원시 데이터로 반복 채점한다. **TAKT의 미검증 설계 선택:** 물리적 성공확률 문턱, 비열등성 마진, 관찰 기간, 유형별 비용과 위험계수, 합격 결합 규칙. 모든 값을 운영 요구에서 승인받아야 한다. 공개 자료의 실제 설치/다운로드와 제3자 라이선스 전체 감사, 실행 검증, TAKT 시드별 원장 접근은 수행하지 않았으며 일부 사이트 직접 열기 오류가 있었다. 그 경우 확인한 색인/메타데이터 범위만 사용하고 불명 값은 not found로 명시했다.

## 12. 이 시각에서 TAKT에 바뀌는 것 — 최종 권고표

| 우리 사례에 적용할 변경 | 뒷받침하는 공개 자산/원문 URL |
|---|---|
| '고쳤음'을 독립 상태 오라클로 실행 후 검증하고 진단/E2E와 분리 | Clark 외 2026 SREGym CAIS https://doi.org/10.1145/3786335.3813208 ; https://arxiv.org/html/2605.07161v1 |
| 설비 상태·품질·생산 KPI·경제 원장을 각각 측정, 현재 정책과 반복 비교 | Dadfarnia 외 ICSRS 2023 https://doi.org/10.1109/ICSRS59833.2023.10381326 ; https://usnistgov.github.io/simprocesd/examples.html |
| 방치 위험과 유지보수의 직접비용을 같이 평가하고 정책별 위험·기대값을 비교 | Leroy 외 NeurIPS 2023 https://openreview.net/forum?id=q3FJk2Nvkk ; https://zenodo.org/records/8032339 ; Cho 외 IEEE Access 2022 https://doi.org/10.1109/ACCESS.2022.3177537 |
| 예정 작업을 기준팔에 포함, 주문 승인·수행·완료·정상화를 분리 | Hammond & Cooperman 2022 https://doi.org/10.2172/1894867 ; https://nlrwindsystems.github.io/WOMBAT/ |
| 전 시드 경제 무손실을 일반적 성공 정의로 쓰지 않고 사전 마진과 정확검정·쌍별 효과/위험을 기록 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binomtest.html ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html ; https://www.cvxpy.org/api_reference/cvxpy.atoms.other_atoms.html ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/non-inferiority-clinical-trials |
| 작은 원인별 표본을 구조에 맞게 부분 풀링하되 관찰 부족은 유보 | https://www.pymc.io/projects/examples/en/latest/case_studies/hierarchical_partial_pooling.html |
| 자연종료/레버 불가/기존 정비/적절한 보류를 별도 라벨로 유지, 81건 분모를 삭제하지 않음 | https://standard.openrepair.org/standard.html ; https://phmsociety.org/phm-data-challenge/ ; https://arxiv.org/html/2605.07161v1 |
| 반도체 및 운전모드의 외부 데이터로 진단과 운영만 검증하고 조치 인과 성공의 증거로 과대 해석하지 않음 | https://doi.org/10.24432/C54305 ; https://doi.org/10.11583/DTU.13385936.v1 ; https://doi.org/10.1109/TSM.2020.3001933 ; https://github.com/prosysscience/PySCFabSim-release |
