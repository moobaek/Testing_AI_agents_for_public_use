---
id: X015-webgpt-data
question_id: X015
domain: dispatch-loading
source: webgpt-data
title: 의사결정 손실 중심 예측 교정
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #15 — 도착시각 예측 오차를 줄이는 것과 실제 더 좋은 배차를 고르는 것이 같은 목표인지 따로 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X015 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X015 — 결정 지향 지도학습의 재현 자료와 제조 물류 검증용 벤치마크

조사일: 2026-11-28 KST. 대상: TAKT 지역 제조 물류, 운송 시간/배송 가치 예측을 이용한 배차. 방법: 일반 채팅에서 웹 검색, 원 논문·공식 데이터 페이지·저자 저장소 확인, 작은 독립 실행. Deep Research 미사용.

## 0. 결론과 조사 범위

**결정에 유리한 예측기가 반드시 더 정확한 예측기는 아니다. 이를 검증할 공개 코드와 합성 최단경로 자료는 충분하다. 실제 운송 배차를 다룬 별도 재현 패키지도 있다. 하지만 TAKT의 29대 차량 판, 작지·BOM·동시 도착·도크·장부까지 같은 조건으로 제공하는 공개 데이터는 not found. 따라서 공개 벤치마크 성공은 적용 승인 조건이 아니라 그 이전의 시험 조건이다.**

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md (master, 확인한 blob SHA 6709bb1e470957af023b0fe92b9519497e84dcba)를 읽었다. 이 보고서는 그 보고서가 이미 다룬 원 SPO, SPOT, PyEPO, JAIR 종합 벤치마크, Warcraft의 이론·비교표를 재작성하지 않는다. 대신 다음 세 종류의 새로운 증거를 교차 검증할 수 있는 자료로 정리한다.

| 검증 층 | 우선 확보 대상 | 가능한 판정 | 불가능한 판정 |
|---|---|---|---|
| A. 손실·oracle | Solver-Free-DFL, 원 논문 격자 재현, Julia DFL 벤치마크 | 목적계수 예측오차와 regret의 분리, 계산량, 제약 변화의 민감도 | 공장 실제 비용 |
| B. 결정·시간 | ORTEC 2022 대회와 Baty 저자 코드, DIMACS 9, DT-CARGO, Amazon | 동적 공개 정보 경계, 방향성 거리/시간, 여행시간·정차 시간, 운송 경로 | 모든 대안의 실제 공장 생산 가치 |
| C. 실행 가능성 | Li–Lim, Drexl PDPTWT, Çalık 화물 고정, Chao TTRP, Goel 운전자 일정 | 정차마다 용량·선행·시간창, 연결/분리, 축중 및 일정 위반의 분리 시험 | 특정 지역 실제 트랙터·트레일러의 법정 허용치 및 통합 실측 |
| D. 제품 채택 | TAKT 봉인판, 동결한 외생 수요와 후보별 반사실 라벨 | 같은 29대, 동일 장부·법규·계산예산에서 실제 개선 여부 | 이 자료가 없으면 채택 판단 불가 |

A의 대표 출처 https://proceedings.neurips.cc/paper_files/paper/2025/hash/e7dd11514cc84c83622e4f5766f9eafa-Abstract-Conference.html ; B https://doi.org/10.1287/trsc.2023.0107 ; https://www.diag.uniroma1.it/challenge9/download.shtml ; https://doi.org/10.1016/j.dib.2023.109246 ; https://doi.org/10.1287/trsc.2022.1173 ; C https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.1007/s10100-020-00690-w ; https://doi.org/10.17632/4zhjc3sj8d.1 ; https://doi.org/10.1016/S0305-0548(00)00056-3 ; https://www.telematique.eu/research/downloads/ ; D https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

증거 표시: [정리] 수학적 결과 또는 정의, [공개] 배포자 명시 정보, [실험] 원 연구의 특정 조건, [제안] 우리 시험을 위한 판단·가정, [직접실행] 이번 채팅에서 실제 계산, [미확인] not found. 데이터 공개, 재사용 허가, 재현 성공, 제품 적용의 네 단계를 구분한다. 원시 파일을 전부 다운로드하여 실행한 것은 아니다. 자료별로 명시된 라이선스와 실제 내용의 확인 범위를 구분한다.

프로젝트 전제는 내부 브리프(잠정치), https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md 및 위 체크리스트를 따른다. Leipzig 24,780틱, 1틱 30초, 29대, 현행 복귀 레버와 비용·서비스 판정 계약 유지. 공장별 품목 재고는 단일 수량이므로 화물 이동 ID와 입고 후 생산 소비의 실제 로트 계보를 혼동하지 않는다. 2026-11-28 체크리스트에 원시 장부는 SSD, 배차 후보 전체와 도착 예정은 계측 3단계로 남았다고 적혀 있다. 이것이 29대 훈련·시험의 현재 장애물이다.

## 1. DFL 재현 코드: 새로운 우선 후보

### 1.1 Solver-Free-DFL: 계산 예산을 포함한 새로운 비교 자료

Senne Berden, Ali Mahmutoğulları, Dimos Tsouros, Tias Guns (2025), Solver-Free Decision-Focused Learning for Linear Optimization Problems, NeurIPS 38. 출판 페이지 https://proceedings.neurips.cc/paper_files/paper/2025/hash/e7dd11514cc84c83622e4f5766f9eafa-Abstract-Conference.html ; 본문 https://proceedings.neurips.cc/paper_files/paper/2025/file/e7dd11514cc84c83622e4f5766f9eafa-Paper-Conference.pdf ; 저자 코드 https://github.com/ML-KULeuven/Solver-Free-DFL/ .

[공개] MIT 코드. 데이터 생성기·모델·loss·실험 구성 JSON·regret 및 시간 결과 출력·그림 스크립트가 포함된다. Python 3.13, torch 2.8.0, pyepo 1.0.2, gurobipy 12.0.3, cvxpy 1.7.3의 저자 환경이 명시된다. Gurobi는 별도 라이선스 조건이므로 코드 MIT만으로 상업 실행 권리가 생기지 않는다. 환경 및 취득 절차: 같은 저장소 README, https://github.com/ML-KULeuven/Solver-Free-DFL/tree/main/experiments/configs ; Gurobi 라이선스 https://www.gurobi.com/licensing/ .

~~~bash
git clone https://github.com/ML-KULeuven/Solver-Free-DFL.git
cd Solver-Free-DFL
git rev-parse HEAD
python -m pip install -r requirements.txt
cd experiments
# configs 아래 실제 shortest_path JSON을 선택하고 원본을 보존
python main_experiment.py --config configs/first_experiment/config_random_lp.json
~~~

마지막 명령은 README의 작동 예시인 random_lp 실행이며 shortest_path 실행 시 해당 JSON 경로로 교체해야 한다. 해당 shortest_path JSON의 정확한 파일 경로와 num_data 및 seed 목록의 개별 값: 이번 웹의 하위 경로 접근 실패로 not found. clone 후 확인한다. 출력 config.json, results.json의 train/val/test regret 및 wall-clock, plots를 저장한다. 저장소 전체 압축 용량, 사전에 계산된 실제 데이터 배열 해시 및 원 저자 실행의 개별 결과 파일: not found.

[실험] 본문 §5, Appendix D–E: 선형 회귀, 독립 validation에서 튜닝, 5개 train/validation/test 반복 분할, Adam, validation 개선이 연속 3회 1% 미만 또는 학습시간 600초 초과 시 종료(검증시간 제외). 가장 좋은 validation 시점 선택. LAVA는 인접 꼭짓점 전처리 비용도 학습시간에 포함한다. i7-1165G7, RAM 16GB. 최단경로 5×5 격자, 40개 변수, 25개 제약, 오른쪽·위 방향, 비선형 생성식 deg=8, noise half-width=0. 출처 위 NeurIPS PDF §5.1, §5.3, Appendix D. 생성식의 행렬 차원/전치 표기는 실제 코드와 대조하여 기록할 것; 기존 SPO 논문과 다른 스케일의 생성식을 무심코 혼합하지 않는다.

정확한 표의 강점은 그림 눈대중이 아니라 **Appendix E Table 2–3의 수치**라는 점이다.

| 훈련 손실 | 최단경로 test 정규화 regret (평균 ± 표준오차) | 저자 표 학습시간 s (평균 ± 표준오차) |
|---|---:|---:|
| MSE | 0.144 ± 0.023 | 0.0 ± 0.0 |
| SPO+ | 0.052 ± 0.007 | 18.6 ± 1.3 |
| PFYL | 0.055 ± 0.010 | 30.4 ± 4.6 |
| NCE | 0.151 ± 0.016 | 0.6 ± 0.3 |
| CaVE | 0.080 ± 0.014 | 3.4 ± 1.1 |
| LAVA | 0.060 ± 0.012 | 13.0 ± 1.0 |

출처 https://proceedings.neurips.cc/paper_files/paper/2025/file/e7dd11514cc84c83622e4f5766f9eafa-Paper-Conference.pdf (Appendix E, PDF index 16). MSE 시간 0.0은 저자 표의 표시 정밀도 그대로이지 실제 연산이 없다는 뜻이 아니다. 여기서 MSE는 훈련법의 이름이며 그 방법의 test MSE 수치를 뜻하지 않는다. 모든 방법의 test MAE/MSE 표: not found. 따라서 이 표만으로 예측오차 악화와 regret 개선의 동시 성립을 주장하지 않는다(§5의 직접 실행은 둘을 함께 측정).

[중요한 분모 차이] 이 논문 식 (5)에 기재된 정규화 regret:

$$
R_{\rm B}=\frac{\sum_{i=1}^{N} [c_i^\top z^*(\hat c_i)-c_i^\top z^*(c_i)]}{\sum_{i=1}^{N}c_i^\top z^*(\hat c_i)} .
$$

분모는 실제 선택의 비용 합이다. 기존 SPO 보고서의 정답 비용 합 분모와 다르다. 둘 다 양의 총비용인 경우 동일한 원시 행 집합에서 $R_{\rm opt}=R_{\rm B}/(1-R_{\rm B})$로 환산할 수 있다. 단, 이미 평균한 여러 반복의 값에 비선형 환산을 적용하면 정확한 반복별 평균과 달라진다. 따라서 원시 결과가 없는 위 표는 그대로 둔다. 원문 식(5) 및 코드가 일치하는지 clone 후 독립 계산할 것을 권고한다. 비용 벡터가 음수가 될 수 있는 TAKT 가치 시험은 절대 regret [비용/결정] 사용.

[실험/한계] NCE는 이 격자에서 MSE보다 regret이 높다. LAVA는 random LP에서 좋은 계산 시간 절감을 보이지만 최단경로의 퇴화(degeneracy) 때문에 인접 꼭짓점 전처리가 어렵다. 저자는 §5와 결론에서 network flow류에 불리할 수 있음을 명시한다. 이를 모든 MILP나 동적 배차에 일반화할 수 없다. 특히 29대 자원 결합 다면체의 모든 인접 꼭짓점 계산 시간: not found. 즉 LAVA를 기본 채택하지 말고 SPO+를 먼저 시험하고 예산 문제가 나타날 때 비교한다. 출처 동일 논문 §5.3, Figure 3, 결론 및 체크리스트.

LAVA의 핵심 수학은 최소화의 선형 목적에서 참 최적 꼭짓점 $w_c$가 모든 인접 꼭짓점 $v$보다 예측 목적값이 작거나 같다면 전체 다면체에서도 최적이라는 것이다. $\hat c^\top(v-w_c)\ge0$ 조건을 학습하도록 한다. 인접점 수·basis 열거 비용을 계측할 수 있지만, 임의의 불연속 실행 시뮬레이터에 이 조건을 그대로 적용할 수는 없다. [정리/설계] 출처 같은 논문 §4. 제안: 후보집합이 작으면 아래 §5의 정확 열거 oracle로 먼저 검증한다.

### 1.2 Julia DecisionFocusedLearningBenchmarks.jl

배포자 JuliaDecisionFocusedLearning 조직, https://github.com/JuliaDecisionFocusedLearning/DecisionFocusedLearningBenchmarks.jl . [공개] MIT, 정적·확률적·동적 문제의 generator, 예측 모델, combinatorial oracle 제공을 목표로 한다. README에 개발 중 API 변경 가능성 경고가 있다. 사용자에게 주어진 기존 조사에는 없던 독립 구현 후보이다.

~~~julia
using Pkg
Pkg.add("DecisionFocusedLearningBenchmarks")
using DecisionFocusedLearningBenchmarks
bench = ArgmaxBenchmark()
dataset = generate_dataset(bench, 100)
model = generate_statistical_model(bench)
maximizer = generate_maximizer(bench)
~~~

이 100은 README 예시 요청량이고 배포된 고정 benchmark 총량은 아니다. 정확한 모든 benchmark별 데이터 크기, 고정 seed split, 29대 운송 지원, 검증된 독립 논문 수치, 디스크 크기: not found. 관련 패키지 InferOpt.jl, DecisionFocusedLearningAlgorithms.jl는 같은 README에서 연결된다. 알고리즘 비교 인터페이스를 검토할 가치가 있지만 이번에는 설치·실행하지 않았다. TAKT의 TypeScript 런타임 의존성으로 바로 편입하기보다 별도 offline 연구 harness로만 검토한다. 출처 위 README.

### 1.3 기존 조사 자료에 대한 재사용 지침(중복 최소화)

| 기존 출처 | 재사용 역할 | 반드시 추가할 재현 체크 |
|---|---|---|
| Elmachtoub & Grigas, 2022, Management Science 68(1):9–26, https://pubsonline.informs.org/doi/10.1287/mnsc.2020.3922 | 기준 수학 및 합성 최단경로 | loss 부호, 실제 optimizer가 동일한지, 생성행렬 고정, 동률 |
| Elmachtoub, Liang & McNellis, 2020, ICML PMLR 119:2858–2867, https://proceedings.mlr.press/v119/elmachtoub20a.html ; https://github.com/rtm2130/SPOTree | 같은 깊이 CART 대 SPOT | 라이브러리·legacy solver 환경, leaf별 결정 일치 |
| Tang & Khalil, 2024, Mathematical Programming Computation, https://doi.org/10.1007/s12532-024-00255-x ; https://github.com/khalil-research/PyEPO/tree/MPC | 원 논문 버전의 학습 API | main과 MPC branch 구분, oracle 계산 시간 및 데이터 배열 저장 |
| Mandi et al., 2024, JAIR 81:1623–1701, https://doi.org/10.1613/jair.1.15320 ; https://github.com/PredOpt/predopt-benchmarks ; https://doi.org/10.48804/KT2P3Z | 이미 존재하는 공통 데이터 복제 파일 | 기존 split manifest와 라이선스 확인, 수치 비교에서 regret 분모 통일 |

기존 보고서 §5에 코드 MIT, PyEPO MPC, JAIR 데이터 CC BY 4.0, Warcraft 원 자료 링크 실패 등이 정리돼 있으므로 그대로 참조한다. 이번에 독립적으로 전체 데이터 라이선스와 바이너리 파일을 재다운로드한 것은 아니다. Warcraft는 게임 지형 이미지의 경로 학습으로 실제 도로·화물 검증이 아니다. 원 논문 두 개의 출판 페이지는 이번에도 다시 열어 제목·저자와 범위를 확인했다. 원 논문 정확한 raw seed 파일이 없을 경우 동일 분포 독립 재현이지 동일 데이터 재현이라 표기하지 않는다. 출처 기존 보고서 URL 및 위 출판·코드 URL.

## 2. 실제 동적 배차에 가장 가까운 공개 재현 자료

### 2.1 EURO Meets NeurIPS 2022 Vehicle Routing Competition / ORTEC

공식 주최 자료: Wouter Kool, Laurens Bliek, Danilo Numeroso, Robbert Reijnen, Reza Refaei Afshar, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Eduardo Uchoa, Thibaut Vidal, Joaquim Gromicho (2022), NeurIPS 2022 workshop competition. https://euro-neurips-vrp-2022.challenges.ortec.com/ ; 규칙 https://euro-neurips-vrp-2022.challenges.ortec.com/assets/pdf/euro-neurips-vrp-2022-rules-2-aug.pdf ; 코드와 자료 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 인스턴스 https://github.com/ortec/euro-neurips-vrp-2022-quickstart/tree/main/instances .

[공개] 정적 VRPTW와 주문이 시점별로 나타나는 동적 VRPTW를 평가. 실제 도로 시간 행렬은 초 단위, 방향별 값이 같다고 가정하지 않으며 유클리드 거리도 아니다. 요청에는 자원 수요·시간창, 차량에는 용량이 있다. controller.py와 environment.py, baseline HGS, results, final_results.ipynb가 공개되어 있다. 예선과 결선의 감춰진 인스턴스를 분리하고 결선 때 솔버를 바꾸지 않도록 한 방식은 TAKT test seed 동결에 유용하다. 출처 규칙 §§2–3 및 저장소 README.

| 속성 | 확인 사항 |
|---|---|
| 입수 | git clone 위 저장소, instances 폴더, 공식 결과·규칙 참조 |
| 라이선스 | 코드 MIT; instances CC BY-NC 4.0, 상업 목적 재사용은 별도 허가 검토. https://creativecommons.org/licenses/by-nc/4.0/ |
| 규모 | 예제 파일명 ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt 존재, 실제 파일의 고객·차량 수는 파싱으로 확인할 것; 배포 전체 파일 수/바이트 not found(하위 디렉터리 전체 manifest 미확보) |
| 시험 | 시간창, 용량, 공개 시점, 보류/출차, controller의 시간 초과/불능 처리, directional time |
| 미지원 | 트랙터·트레일러 별개 물리, 축중·적재배치, 29대 고정 제조공장 BOM·생산가치·현행 장부 |

출처 https://github.com/ortec/euro-neurips-vrp-2022-quickstart 및 위 규칙. README의 예제 실행:

~~~bash
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
cd euro-neurips-vrp-2022-quickstart
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

5초는 README smoke test의 예산이다. TAKT 운영시간이나 논문 실험 예산으로 설정하지 않는다. Ubuntu 환경 의존과 commercial solver 라이선스를 README에서 별도 안내한다. 대회의 목적은 총 운전시간을 줄이는 것이지 TAKT 비용을 줄이는 것이 아니다.

[실험] 공식 결과 표에서 Kleopatra가 정적 157,200.61(2위), 동적 348,831.56(1위), OptiML이 정적 157,188.7(1위), 동적 359,270.1(3위, README 반올림). 이 숫자는 대회 집계 objective이지 하나의 투어 운송시간도 regret도 아니다. 정적/동적 순위 평균으로 전체 순위가 결정된다. 출처 https://euro-neurips-vrp-2022.challenges.ortec.com/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 비교할 때 모든 요청의 서비스·시간제한·실패 패널티까지 같아야 한다.

### 2.2 Baty et al.: RL이 아닌 구조화 지도학습의 동적 배차 재현

Léo Baty, Kai Jungel, Patrick S. Klein, Axel Parmentier, Maximilian Schiffer (2024), Transportation Science 58(4), 708–725, https://doi.org/10.1287/trsc.2023.0107 ; 저자 공개 v1 (2023-04-03) https://arxiv.org/pdf/2304.00789 ; 코드 https://github.com/tumBAIS/euro-meets-neurips-2022 .

[공개] 코드 MIT, 원 대회 인스턴스는 CC BY-NC 4.0 조건을 상속하므로 코드의 MIT로 덮지 않는다. 저장소 experiments에는 anticipative target, features에는 특징 생성, instances에는 정적 문제, training/evaluation에는 학습·검증·시험, pchgs에는 prize-collecting HGS 코드가 있다. 결과 zip도 저자 안내에 있다. Slurm을 전제로 한 재현 스크립트, C++20, CMake ≥3.14, requirements.txt. 정확한 전체 압축 바이트, 모델 weight 파일의 별도 재배포 조건, 모든 seed 번호 및 원 데이터 해시: not found. 출처 위 저장소 README.

~~~bash
git clone --recurse-submodules https://github.com/tumBAIS/euro-meets-neurips-2022.git
cd euro-meets-neurips-2022
python -m pip install -r requirements.txt
# pchgs에서 README의 cmake release build 수행
# training/src/config.py, evaluation/src/config.py와 원본 차이 보관
cd training
bash master_experiments.sh
cd ../evaluation
bash master_validation.sh
# validation 최적 iteration을 evaluation/src/read_in_learning_iteration.txt에 기록
bash master_test.sh
# 결과 zip을 풀고 src/visualization.py로 논문 그림 검증
~~~

이는 저자 README에서 확인한 절차를 간략히 재현한 것이며 이번에 Slurm·솔버 빌드·대회 전체를 실행하지 않았다. 원 알고리즘은 훈련용으로 미래를 모두 아는 해를 만들고 공개 시점의 특징만 이용하여 구조화 지도학습한다. 모델 출력은 출차 대상을 정하는 최적화 목적에 사용되는 추정값이다. 환경이 episode/reward API를 쓰더라도 이 학습은 RL 필수가 아니다. **원 SPO+와 동일한 비용 벡터 회귀가 아니므로 SPO+ 대 MSE 비교의 직접 증거로 대체하지 않는다.** 출처 논문 §§3–5 및 저자 코드.

[실험] 원 v1 §6.1–6.4: 기본 훈련 15 instance, epoch별 샘플 50 요청, anticipative HGS 3,600초. 시험 25 dynamic instances × 각 20 instance seeds, epoch별 샘플 100 요청, 기본 ML-CO 90초/epoch. 훈련 모델 은닉층 4개 각 10뉴런. 차량 수에 제한을 두지 않고, 대회의 운전시간 목적을 쓴다. 즉 우리 29대 고정 비교보다 제약이 약하다.

원 논문의 비교용 상대차를 다음과 같이 해석한다.

$$
G_i=100\frac{J_i^{\rm online}-J_i^{\rm anticipative}}{J_i^{\rm anticipative}}\quad[\%].
$$

$J$는 해당 인스턴스의 총 이동시간 목적값(초), 분모 양수. Anticipative 해는 HGS heuristic의 offline 참조이므로 엄밀한 전역 최적값과 다르고 음의 gap도 가능하다. 원 논문 보고의 평균화 단위를 그대로 사용하며 본 연구에서 모든 원시 500회 값을 재집계한 것은 아니다. 출처 https://arxiv.org/pdf/2304.00789 §6.2–6.3.

| 비교법 | 보고된 offline 기준 대비 평균 gap | 결정 예산 s/epoch |
|---|---:|---:|
| greedy | 20.99% | 90 (특별히 언급되지 않으면) |
| random | 36.29% | 90 |
| lazy | 74.05% | 90 |
| rolling horizon | 7.12% | 600 |
| Monte Carlo | 6.97% | 5,400 |
| ML-CO | 5.15% | 90 |

출처 같은 논문 §6.2–6.3. 계산 예산이 서로 다르므로 이 표는 동일 compute budget의 MSE vs SPO 검정이 아니다. 논문의 lazy 설명 문장에 greedy와 동일한 서술이 있는 문제도 있으므로 실제 평가시에는 코드의 구현을 우선 대조해야 한다.

**전이 실패·튜닝 반례가 담긴 자료**: 같은 시험 샘플 크기 100 요청/epoch에서, 훈련 샘플 크기를 변경한 Table 5의 수치는 다음과 같다.

| 훈련 요청 샘플 크기/epoch | 10 | 25 | 50 | 75 | 100 |
|---|---:|---:|---:|---:|---:|
| test gap | 8.71% | 6.31% | 5.15% | 7.41% | 13.08% |

원 저자는 가장 작은 표본에 잘 맞춘 모델이 큰 문제에 일반화하지 못하거나 큰 훈련 문제에서 구조를 충분히 추출하지 못하는 tradeoff로 해석한다. 또한 Table 7에서 offline target objective의 평균이 20.49×10,000인 best-seed target이 test gap 6.18%, 900초 target의 평균 20.70×10,000에서 4.79%였다. 더 좋은 hindsight 해를 모방한다고 배포 성능이 자동 개선되지 않는다. 이는 관측된 결과와 저자 해석을 구분한 것이며, 예측 MAE/MSE의 동시 값과 정확한 causal 효과는 not found. 모든 수치 출처 https://arxiv.org/pdf/2304.00789 §6.4 Tables 5,7. 이 논문 v1의 PDF screenshot은 캐시 오류가 났으나 추출된 표 텍스트와 저자 공개 페이지를 확인했다. 정식 2024 버전과 수치가 같은지는 별도 검증 필요.

우리에게 새로운 것은 **미래를 입력에 주지 않고 offline label 생성에만 쓰는 시간 경계**와 **train/test instance seed 및 알고리즘 seed의 구분**을 실제 대회 방식으로 시험할 수 있다는 점이다. 제품에는 RL을 도입할 이유가 없다. 고정 차량·법적·도크 제약은 TAKT에서 별도 검증한다.

## 3. 시간·도로·정차 데이터: 실제로 관측된 것과 관측되지 않은 것

### 3.1 DIMACS 9th shortest paths — 공개 최단경로 oracle의 도로 그래프

Camil Demetrescu, Andrew V. Goldberg, David S. Johnson (편집), The Shortest Path Problem: Ninth DIMACS Implementation Challenge, AMS/DIMACS, https://doi.org/10.1090/DIMACS/074 ; 다운로드 https://www.diag.uniroma1.it/challenge9/download.shtml .

[공개] challenge package v1.1 372KB(생성기, 솔버, 보고 스크립트); 별도로 12개 미국 도로 그래프의 거리/이동시간/좌표 gzip. 별도 표시하지 않은 자료는 public domain이라고 다운로드 페이지가 명시한다. 기여 자료 PTV Europe은 별도 라이선스 동의 조건이므로 동일하게 취급하지 않는다.

| 그래프 | 노드 | 방향 간선 | 이동시간 그래프 gzip |
|---|---:|---:|---:|
| NY | 264,346 | 733,846 | 3.6 MB |
| BAY | 321,270 | 800,172 | 4.0 MB |
| COL | 435,666 | 1,057,066 | 5.6 MB |
| USA | 23,947,347 | 58,333,344 | 342 MB |

출처 위 공식 download 표. 거리와 시간 그래프의 노드 대응, 방향·중복 간선, 도달 불능 쌍을 검사한다. 간선 weight의 변환 단위는 공식 파일 형식/README의 실제 기록을 확인 후 매핑하며, 초/틱이라고 임의 간주하지 않는다. 측정 날짜별 속도 벡터, 관측 시점, train/test labels: not found. **이 자료는 static graph oracle의 규모·정확도용이지 ETA 학습 원시 자료가 아니다.** 주최자가 고속도로·교량이 끊긴 곳 등 다수 오류를 공식 명시한다. 실제 도로 경로 또는 법적 주행 가능성 검증에는 그대로 사용하지 않는다. 출처 같은 페이지 known issues.

[제안] 규모별 정확 최단경로 기준을 준비하고 동일 OD와 가중치로 두 솔버를 대조한다. SPO+의 $2\hat c-c$는 음수가 될 수 있다. DAG에서는 위상순 DP/열거가 가능하지만 임의 도로 그래프에서는 음수 순환이나 disconnected 문제가 있으므로 음수가 가능한 계수를 일반 Dijkstra에 넣지 말고, 고정 유한 후보 경로의 one-hot 최적화 또는 적절한 수리 oracle을 사용한다. 실제 도로의 거리와 합성 가중치를 혼합하여 만든 표본은 합성 파생자료로 표시한다. 원 손실 출처 https://arxiv.org/abs/1710.08005 ; 도로 원본 https://www.diag.uniroma1.it/challenge9/download.shtml .

### 3.2 DT-CARGO — 독일 대형 트럭의 시간·운행 실측

Georg Balke, Lennart Adenaw (2023), Data in Brief 48:109246, https://doi.org/10.1016/j.dib.2023.109246 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 원 데이터 https://zenodo.org/records/7599687 ; 후속 버전 https://zenodo.org/records/16411298 ; 설명 및 시각화 코드 https://github.com/TUMFTM/dt-cargo .

[공개] 독일 4개 운송 사업자, N3 트럭 54대, 약 126만 km, 기록기 10Hz. 논문은 수집기간 7개월, Zenodo 설명은 12개월이라고 표기하여 불일치한다. 한쪽을 임의 선택하지 않고 버전별 timestamp를 검증한다. v1 zip 5.7GB, 2025-07-25 버전 zip 9.7GB, 두 버전 혼합 금지. 원 데이터 v1 표시 MD5 6d04f09dd018e802b85f04e1b324959b, 후속 bc8899b026b2e2e427abbd635c4b173f. 출처 위 Zenodo 및 논문. 코드 저장소 README에 데이터베이스 ODbL 1.0 / 개별 contents DbCL 1.0을 명시한다. 논문은 CC BY 4.0; 이것과 데이터 라이선스는 다르다. https://opendatacommons.org/licenses/odbl/1-0/ ; https://opendatacommons.org/licenses/dbcl/1-0/ . 시각화 코드만 별도 MIT인지: not found; 저장소의 LICENSE 조건 검토 필요.

[공개] fleet.csv에 vehicle_id, fleet_test_id, 트레일러 없는 차량의 정격 중량과 결합 정격 중량(total_mass_with_trailer, kg), axle_class. tracks.csv에 track_id, vehicle_id, tour_id, start/stop time, 거리 m, 평균/최고 속도 m/s, 신호손실 구간, 도착 위치 유형 등이 있다. GPS 좌표는 개인정보 보호를 위해 제거되어 있다. 상세 필드 및 설명 출처 https://github.com/TUMFTM/dt-cargo ; 논문 위 PMC. 정격 중량은 실제 적재중량이 아니고 trailer_id와 stop-by-stop freight 상태를 대신할 수 없다. 동일 OD의 모든 후보 경로, 화물 중량 위치, 축하중 실측, 실제 공장 장부, 정답 도크 시작·종료: not found.

[제안] 공개 자료의 시간 라벨은 다음과 같이 제한한다.

$$
T_r^{obs}=t_r^{stop}-t_r^{start}\ [s],\quad
d_r\ [m],\quad \bar v_r=d_r/T_r^{obs}\ [m/s],\quad
g_r=t_{r+1}^{start}-t_r^{stop}\ [s].
$$

정의상 $g_r$는 같은 차량의 연속 기록 사이 공백이지 하역 또는 휴게로 확정된 시간이 아니다. GPS 신호 손실/중간 기록 누락을 이용해 완전 관측 표본과 불완전 표본을 나눈다. $T_r^{obs}/30$의 틱 변환은 기록된 시간에 대한 변환일 뿐 TAKT의 도착/서비스 rounding 규칙을 바꾸지 않는다. 출발 전 알려진 차량 class와 시각만 특성으로, 완료 후 계산된 avg_speed, max_speed, distance(실제 주행 거리), 도착 의미 분류, 신호 손실 비율을 해당 여행 예측의 입력으로 쓰지 않는다. 운송 계획 거리가 별도 사전 데이터로 확보되는 경우만 허용. 이 자료는 운송시간 분포·차량 가용성 proxy의 점검으로 적절하며 선택하지 않은 후보의 duration/value regret을 직접 만들 수 없다.

[제안 split] fleet_test_id 단위 leave-one-fleet-out 또는 차량별 그룹 분리 및 시간 순 split을 각각 시험하되, 원본의 고정 supervised train/test split은 not found. 차량 54대가 54개의 독립 기업을 의미하지 않는다. 4개 기업이라는 표본 구조 및 지역 편향을 기록한다. 이 데이터만으로 EU-LEIPZIG의 제조 부품 운행시간 검증 완료라고 하지 않는다.

### 3.3 Amazon Last Mile Routing Research Challenge — route/stop/package 스키마 자료

Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022), Transportation Science, https://doi.org/10.1287/trsc.2022.1173 ; 공식 다운로드 https://registry.opendata.aws/amazon-last-mile-challenges/ ; 데이터 구조 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md .

[공개] 2018년 미국 5개 대도시의 과거 배송 route 9,184개; 원 고정 train 6,112, evaluation 3,072. 익명 route/package IDs와 좌표 변형 적용. 2022 논문 Table 2에서 train route당 평균 stop 148.0, package 238.5, time-window package 18.6, 전체 route time 8.1 h, transit 3.6 h, service 4.5 h. 라이선스 CC BY-NC 4.0; 상용 TAKT 엔진으로 데이터 복제·학습·파생 배포 전 용도 허가 여부 확인. 코드 repository의 별도 라이선스 정확한 버전: not found. 전체 bucket byte 수: not found. 출처 위 DOI 및 AWS Registry.

~~~bash
aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/
# 공식 train과 evaluation 폴더를 분리하여 다운로드 (필요 공간 확인)
aws s3 cp --recursive --no-sign-request s3://amazon-last-mile-challenges/almrrc2021_data_training/ ./amazon/train/
aws s3 cp --recursive --no-sign-request s3://amazon-last-mile-challenges/almrrc2021_data_evaluation/ ./amazon/eval/
~~~

공식 registry의 bucket/폴더 명을 사용한 취득 예시이며 실제 전송은 이번에 미실행. 데이터와 문서는 별개로 관리. train route에서만 validation 분리하고 evaluation은 고정.

[검증 가능] route/stop/package 분리, 계획 서비스시간(초), 시간창, package의 3차원 크기(cm), OD별 transit time matrix를 활용한 정차 순서·예상 시간 입력 검증. [검증 불가] 실제 중량/축중·트랙터와 트레일러 연결·제조 공장 납기 가치. 원 데이터 논문의 초반에는 역사적으로 실현된 transit matrix라고 소개되지만 Table 1의 필드 정의는 estimated transit time이다. 따라서 전체 OD pair가 실제 해당 시점에 모두 주행되어 관측된 실현값이라고 가정할 수 없다. 기록된 driver 순서 및 package 최종 delivery status, route quality label은 결과 변수이지 새로운 배차 시점의 특성이 아니다. 원 대회의 목적은 경험 있는 운전자의 정차 순서와 유사한 순서를 만드는 것이다. 물리적/경제적 최적 비용 regret의 정답이라는 뜻이 아니다. 출처 위 논문 §§1–2, Table 1 및 데이터 구조.

[제안] 현재 TAKT의 1회 운송(tractor-trailer-load-trip)과 Amazon route를 동일시하지 않고 데이터 adapter의 route_id/stop_id/package_id 관계만 재사용한다. 실제 비용벡터를 아는 완전정보 SPO 평가와 추정 transit 행렬 기반 반합성 문제를 구별한다. 실제 생산비용 before/after 쌍: not found. Amazon 자료에 공장 BOM 및 공급 중단을 합성으로 추가하면 그 부분은 명시적으로 합성 benchmark이지 실측 확장이 아니다.

### 3.4 DCRNN traffic time-series — 시간 변동성 스트레스용 보조 자료

Yaguang Li, Rose Yu, Cyrus Shahabi, Yan Liu (2018), Diffusion Convolutional Recurrent Neural Network: Data-Driven Traffic Forecasting, ICLR. https://arxiv.org/abs/1707.01926 ; https://github.com/liyaguang/DCRNN . 저자 README의 HDF5 교통 데이터 취득·graph generation 및 train/val/test 생성기를 확인했다. 별도 CSV 재배포 Semin Kwak, Zenodo https://zenodo.org/records/5146275 (표시 v5): METR-LA.csv 72.8 MB, PEMS-BAY.csv 85.7 MB, adj_mx_bay.pkl 1.7 MB, 전체 표시 404.6 MB(모델 등 포함), 원본보다 최신 버전 있음 표시.

데이터 라이선스의 명시적인 전체 적용 범위는 조회한 페이지에서 not found. DCRNN 코드 라이선스와 원천 센서 데이터 권리를 구별하며, 원 Caltrans 제공 정책 https://pems.dot.ca.gov/ 와 원 출처를 확인해야 한다. 재배포자의 권한이 자동으로 확보되는 것은 아니다. 공식 Python 전처리의 fixed chronological split 경계·정확한 행 수를 이번에 실행하지 않았다. METR-LA/PEMS-BAY의 원 연구 그래프는 센서 기반이며 임의 도로의 완전한 junction-edge graph가 아니다. 센서 속도 시계열은 경로 변화 스트레스 설계에 쓸 수 있으나 개별 대형 트럭의 실현 여행시간·다른 경로의 정답은 아니다.

[제안] 구간 길이 $L_e$ [km]와 양의 센서 속도 $v_{e,t}$ [km/h]의 대응이 독립적으로 입증된 경우에만 순간 근사 $\tau_e(t)=3600L_e/v_{e,t}$ [s] 사용. 결측/0 속도, 구간 통과 중 속도 변화, 센서와 실제 도로 방향 mapping을 별도 처리한다. 원 speed forecast 오차를 곧바로 경로 regret으로 읽지 않는다. train/test 시간창 경계를 넘는 feature 또는 label 창을 제거하여 미래정보가 섞이지 않게 한다. 이 식은 단위에서 도출한 근사이며 DCRNN이 해당 트럭 경로 정확도를 보장하는 공식이 아니다. 출처 위 DCRNN과 Zenodo.

## 4. 적재·정차·트랙터/트레일러를 별도로 검증할 공개 자료

이 층은 X015가 요구한 feasible trip의 물리 경계를 보존하기 위한 것이다. DFL 자체의 우위를 입증하는 자료가 아니라, 두 손실로 훈련한 모델이 동일한 실행 가능 후보집합을 사용했는지 검사하는 자료이다.

### 4.1 Li & Lim PDPTW — 운송 요청의 동일 차량·선행·시간창

Haibing Li, Andrew Lim (2001), ICTAI, 160–167, https://doi.org/10.1109/ICTAI.2001.974461 ; 확장판 (2003), International Journal on Artificial Intelligence Tools 12(2):173–186, https://doi.org/10.1142/S0218213003001186 . 공식 데이터·BKS https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ .

[공개] zip별 약 100(56), 200(60), 400(60), 600(60), 800(60), 1000(58) tasks 크기, 총 354 instance(합산). 각 task location은 pickup 또는 delivery이고 서로 짝을 갖는다. 정확히 100개 주문이 아니라 약 100개 정차 task(대략 50쌍)이다. SINTEF의 목적은 먼저 차량 수 최소, 다음 총 거리 최소의 lexicographic objective; 이동 시간은 Euclidean distance와 같은 수치, double precision, 표에 총 거리 두 자리 반올림. 라이선스 명시 및 원 seed·고정 train/test: not found. 공개 다운로드 권리와 재배포 허가를 구별한다.

[공식 결함] 1000-task 클래스 LRC2_10_8, LRC2_10_9가 최초 전달본에 빠졌다고 SINTEF가 직접 명시. 정수 거리 또는 거리 단일 목적의 BKS와 비교하면 의미가 달라진다. 동일한 차량 수를 고정하는 TAKT는 원 objective와 직접 비교하지 않고 feasibility test만 사용한다. 출처 위 SINTEF.

시험: 특정 freight_id가 상차보다 먼저 하차하면 실패, 한 차량에서만 수행해야 하는 원 문제의 짝이 분리되면 실패, 각 정차 후 용량 갱신, 실제 서비스 시작이 window를 벗어나면 실패. 선형 용량·시간창은 지원하지만 축중·화물 부피 기하·트레일러 연결은 없다. 법적 제한 숫자 제공: not found. 이를 위해 §4.2–4.4를 별도로 붙인다.

### 4.2 Drexl PDPTWT — 분리 가능한 트레일러와 빠른 후보 검사

Michael Drexl (2021, online 2020-06-20), Central European Journal of Operations Research 29:1115–1162, On the one-to-one pickup-and-delivery problem with time windows and trailers. https://doi.org/10.1007/s10100-020-00690-w ; 본문 https://link.springer.com/article/10.1007/s10100-020-00690-w ; 공개 PDF https://d-nb.info/1216084408/34 .

[실험/재현 사양] Li–Lim의 100, 200, 400, 600, 800, 1000 task location 클래스에서 파생; lorry-trailer 조합 및 단독 lorry; 일부 장소는 단독 차량만 접근 가능, 주차/환적 위치에서 트레일러 분리·재결합. §5.1의 파생 규칙에서 트레일러 용량은 lorry 용량의 150%, 단독 lorry 고정비 1000, LTC 고정비 0, 차량 수 무제한; 같은 거리 기반 시간/비용을 연결과 분리 상태에 사용. 이는 학술 시험에서 트레일러 사용을 유도하는 인공 설정이며 실차의 경제·시간 계수가 아니다. 시간창을 넓히는 규칙과 서비스 시간도 논문에 있다. 정확한 별도 instance ZIP, 공개 C++ 코드 저장소, 데이터 라이선스, 총 byte: not found. 논문 파생 규칙과 Li–Lim 원본으로 재구축하되 랜덤 선택과 tie-break를 문서화하여 원 저자 파일 동일성은 주장하지 않는다. 출처 논문 §5.1, §5.2.

[실험] 저자는 정차 삽입 가능성의 선형 탐색 대 상수시간(전처리 포함 amortized) 테스트를 ALNS에 적용, 100/200/400 클래스 각각 10,000 ALNS iterations에서 비교, 더 큰 클래스는 선형 시험이 오래 걸려 상수시간만 사용. 보고 속도 향상 9–142배, 평균 38배(논문 Table 2). 대상은 시간창과 용량이며 물리 3D 축중, 안전 규칙 전체의 실행시간이 아니다. 빠른 후보 검사라는 목표에 직접 연결되나 실제 TAKT에서 동일 배율 예상 금지. [알려진 함정] 논문이 지적하듯 원 PDPTW의 용량이 너무 크거나 시간창이 너무 제한적이면 trailer 사용이 전혀 필요 없는 사례가 된다. 따라서 trailer를 켜고 끈 시험은 trailer 사용이 결과에 영향을 주는 양성대조 사례를 포함해야 한다. 출처 위 논문 §5.1–5.2. 논문의 기사 공개 권리와 파생 benchmark 데이터의 재배포 권리는 구분.

### 4.3 Chao TTRP — 차량과 트레일러 분리 용량 및 접근 제한

I-Ming Chao (2002), Computers & Operations Research 29(1):33–51, https://doi.org/10.1016/S0305-0548(00)00056-3 . 원 연구의 21개 변환 VRP 인스턴스. 저자 후속 연구자 제공 데이터 페이지 https://juangvillegas.com/download/ ; Vincent Yu의 명세와 21 instance 다운로드 https://www.vincentyu.info/data . 첫 행 truck capacity, trailer capacity, customer count, 이후 customer ID, x/y, demand, truck-customer flag. 실제 ZIP 파일 합계 바이트·현 라이선스·원시 seed: not found.

[검증 가능] 단독 truck 접근 고객과 trailer 동반 가능 고객 구분, 양쪽 용량·별도 객체 상태, 탈부착 순서, 불필요한 trailer 사용 감소. [검증 불가] 세미트레일러 tractor의 kingpin 하중·축중, pickup-delivery 시간창과 실제 도크 서비스, 결합 차량별 시간 데이터, 공장 가치. 특히 lorry 자체 적재 공간이 있는 TTRP를 공차 tractor가 freight를 운반하는 모델로 바꾸면 안 된다. 우리 tractor/trailer ontology에 adapter를 두고 대응 여부가 없는 상태는 not mapped로 처리한다. 출처 위 논문 및 배포자 데이터 페이지.

### 4.4 Çalık et al. — CC BY 4.0 정차별 축중·화물 고정 benchmark

Hatice Çalık, Marc Juwet, Hande Yaman, Greet Vanden Berghe (2023), European Journal of Operational Research 307(1):157–176, Cargo securing under multi-drop and axle weight constraints. https://doi.org/10.1016/j.ejor.2022.08.031 ; https://www.sciencedirect.com/science/article/abs/pii/S0377221722006749 . 2022-07-05 공개 데이터 v1, https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; DOI https://doi.org/10.17632/4zhjc3sj8d.1 .

[공개] CC BY 4.0. Download All 또는 개별 파일. 1행 customer/group 수, pallet 수; 각 후속 행 item ID, group ID, 긴 변·짧은 변(cm), kg. 파일 ID에 개수와 중량·치수 category가 담겨 있다. 원 예시 NII-P7C3M은 3개 고객, 7개 팔레트. 배포 페이지의 전체 파일 수 및 총 bytes는 이번 조회에서 not found. 저자 MIP/solver source, 원시 배치 좌표와 모든 정차별 ground truth 축중 파일: not found. 이 데이터를 실제 법적 검사기 정답 표로 취급하기 전 모델 입력과 배치해를 재생성해야 한다.

[실험] 논문은 직사각형 화물의 회전, 서로 다른 치수·중량, 고정 노력 및 multi-drop 축중 조건을 고려하는 2D packing 계열이다. 지정 순서마다 잔존 화물이 달라지는 상태로 독립 test를 만들 수 있다. 하지만 3D stacking, 실제 트랙터 전후축 및 세미트레일러의 articulation, suspension dynamics, 임의 도로 브레이킹, 실제 배송 시간 데이터까지 검증하지 않는다. 출처 논문 초록/데이터 설명. 2D 모델에 세미트레일러 차축력을 그대로 적용하지 않는 이유다.

같은 계열 추가 문헌: I. Gimenez-Palacios, M.T. Alonso, R. Alvarez-Valdes, F. Parreño (2023), Computers & Industrial Engineering 175:108844, Multi-container loading problems with multidrop and split delivery conditions, https://doi.org/10.1016/j.cie.2022.108844 ; https://www.sciencedirect.com/science/article/pii/S0360835222008324 . 연구는 여러 정차 후 축중·안정성 조건을 만족하는 최소 차량 수, split delivery, 고정 팔레트 위치를 고려하고 새로운 instance를 구성한다. 이 모델의 원 인스턴스 파일·정답해·라이선스 직접 다운로드는 이번 검색에서 not found. 논문 자체가 실제 경로 최적화를 포함하지 않는다고 서술한다. Çalık 데이터 우선, 이 논문은 분할 배송 양성/음성 사례 설계의 근거로 쓴다.

### 4.5 Goel VRTDSP — 운전자 일정에 대한 별도 테스트

Asvin Goel (2009), Vehicle Routing and Scheduling with Drivers’ Working Hours, Transportation Science 43(1):17–26, https://doi.org/10.1287/trsc.1070.0226 ; 저자 데이터 다운로드 https://www.telematique.eu/research/downloads/ 의 VRTDSP_Instances.zip.

[공개] Solomon에서 파생한 용량·시간창·운전자 근무시간 검사 문제. 저자 명세에서 시간은 분, 운전시간은 Euclidean distance의 소수부 절삭, 거리는 운전시간/12로 환산. 실제 총 instance 수 및 바이트, 데이터 라이선스, 개별 정답 스케줄 파일: not found. 현 지역별 법규 및 실제 차종, 30초 단위의 제도 변화까지 모두 포괄한다는 근거: not found. 2009년 논문의 규정을 현재 운영판에 그대로 삽입하지 않는다. 출처 위 저자 다운로드 및 논문.

[제안] 기존 법적 validator를 손대지 않고 분/틱 변환과 휴식 중간 상태의 단위시험을 별도 추가한다. 법적 수치 출처는 본 보고서가 아니라 프로젝트 기존 규약으로 고정한다. 이 자료와 ORTEC의 시간창은 서로 다른 validator 목적이므로 한 시험을 통과했다고 다른 시험을 면제하지 않는다.

### 4.6 물리 검증 스키마와 oracle — 기존 판의 제약을 변경하지 않는 테스트

[제안, 수학적 테스트 정의] 차량 $r$, 트레일러 $b$, 화물 $l$, 정차 $k$, 연결 상태 $h_{rbk}\in\{0,1\}$, 차량별 적재공간(단독 lorry가 실제 화물을 싣는 경우에만) 및 트레일러별 공간 $u$를 독립 ID로 기록한다.

$$
q_{luk}^{after}=q_{luk}^{before}+P_{luk}-D_{luk}+X^{in}_{luk}-X^{out}_{luk}.
$$

$q,P,D,X$는 동일 단위(개, pallet 등)의 비음수 수량. $X$는 원 규칙에서 허용된 환적만을 뜻한다. 다른 화물 ID에 대한 무단 대체 불가. 운송 중 화물별 총량 보존과 pickup 선행, 분리 중 트레일러의 위치/가용성, 다음 정차의 실제 접근 조건을 검사한다.

$$
M_{uk}=\sum_l m_l q_{luk},\qquad V_{uk}=\sum_l v_l q_{luk},\qquad
M_{uk}\le M_u^{max},\quad V_{uk}\le V_u^{max}.
$$

$m_l$ [kg/단위], $v_l$ [m³/단위]. 실제 3D packing은 부피 합만으로 판정하지 않는다. 간단한 두 지지점 회귀시험에서 공차 지지점 질량등가 하중 $A_0,B_0$ [kg], 휠베이스 $L$ [m], 화물 위치 $x_l$ [m]를 동일 원점에서 측정하면 정적 모멘트 평형에서

$$
A_k=A_0+\sum_l m_lq_{lk}(L-x_l)/L,\quad
B_k=B_0+\sum_l m_lq_{lk}x_l/L .
$$

이는 2지지점 강체의 수학적 unit test(힘 N이 필요하면 $g$ 곱함)일 뿐 실제 복합 차량의 다축 정적 모델이나 동하중이 아니다. 예를 들어 검증용 인공 $L=4$ m, $A_0=B_0=1000$ kg, 4,000kg 화물 중심 $x=2$ m이면 양쪽 3,000kg; 중심이 $x=3$ m이면 2,000/4,000kg. 동일 총질량인데 축별 하중이 달라진다. 한 정차에서 앞쪽 또는 뒤쪽 화물을 빼면 잔존 중심과 지지점 하중을 다시 계산한다. 예시 수치는 본 보고서 산술이며 법적 허용치가 아니다. 실제 tractor/kingpin/trailer bogie의 지지 관계는 원 TAKT 물리 validator에서 읽고 별도 정확 정답과 대조한다. 근거로 쓰는 packing·축중 문제의 조건 https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.1016/j.cie.2022.108844 .

$$
s_{k+1}=\max(e_{k+1},\,s_k+\sigma_k+\tau_{k,k+1}+a_k),\quad
s_{k+1}\le l_{k+1}.
$$

$s$ 서비스 시작, $[e,l]$ 시간창, $\sigma$ 서비스, $\tau$ 운행, $a$ 실제로 포함해야 하는 추가 휴게/연결 등의 소요(서로 중복되지 않는 같은 tick 또는 초 단위). 운전자 타이머는 별도 state로 갱신. 예측 ETA는 계획값이고 실제 stop execution의 검사에는 실현시간 사용. 시간창 경계와 tick rounding은 기존 판의 규칙 그대로. 근거 Li–Lim, Drexl, Goel 및 ORTEC 공개 규약.

공동 자원과 선행조건:

$$
S_t=\{w\in\{0,1\}^{K}:Aw\le b,\ \text{all stop-level validators pass}\}.
$$

$w_j$ 후보 선택, $A_{rj},A_{bj},A_{lj},A_{g\tau j}$ 각각 tractor/trailer/freight/dock 시간창의 자원 요구량, $b$ 동 시점 가용량. 동일 트레일러를 서로 다른 tractor에 중복 예약하는 조합을 불능으로 처리한다. 동일 도크 예약 구간 용량, freight quantity, 운전자 겹침도 함께 검사한다. 이 식은 우리용 결합 표현이다. public 자료의 개별 검사 사례를 함께 가져와 동일 $S_t$에서 loss 비교에 이용한다. 출처 https://doi.org/10.1007/s10100-020-00690-w ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; 프로젝트 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/dispatch-loading.md .

| 고정 검사 세트(제안) | 인공 결함 주입 | 독립 기준 |
|---|---|---|
| PICKUP | 배송 순서를 픽업 앞으로 변경 | Li–Lim 요청 짝 및 시간창 |
| LOAD | 하역 후 잔존 팔레트의 질량·좌표 변화 | Çalık 파일, 독립 정적 모멘트 계산 |
| COUPLE | 분리된 trailer를 두 차량이 동시에 예약 | Drexl/TTRP 연결·접근 상태 |
| REST | 기존 타이머 경계를 초과하는 정차 삽입 | Goel 분 단위 예와 TAKT 기존 법규 |
| DOCK | 두 후보가 동일 capacity=1 도크를 점유 | 프로젝트 자원 제약(공개 실측 not found) |

합격 기준은 양성대조 feasible인 경우 통과, 의도적으로 한 조건만 위반한 음성대조에서 해당 위반 reason이 나오는 것이다. 공개 자료 자체에 우리 결함을 삽입하는 것은 파생 합성 시험이며 데이터 원본을 수정하지 않는다.

## 5. 이번 조사에서 직접 실행한 독립 5×5 격자 재현

**실행 상태 [직접실행]**: NumPy로 정확히 70개의 단조 경로(8 step 중 두 방향 각 4개)를 열거하는 작은 실험을 실제 실행했다. 기존 일반 보고서의 두 길 CART/SPOT 산술 재현과 다르다. 논문과 동일한 원 데이터나 논문 수치 복제라고 주장하지 않는다. 29대 운송판은 아니다.

### 5.1 정의와 구현의 수학적 검사

[정리] $x_i$는 결정 시 관측된 특성 벡터, $c_i\in\mathbb R^d$ 실제 비용 계수, $\hat c_i=f_\theta(x_i)$, $w^*(c)\in\arg\min_{w\in S} c^\top w$, $z^*(c)=\min_{w\in S}c^\top w$. 학습/평가의 실제 선택 regret:

$$
r_i=c_i^\top[w^*(\hat c_i)-w^*(c_i)]\ge0.
$$

$w$는 경로 또는 조합 선택 0/1, $c$의 단위는 동일 비용, 여기서는 합성 무차원. 예측기의 보통 손실은 $MSE=\sum_{ij}(\hat c_{ij}-c_{ij})^2/(Nd)$, $MAE=\sum_{ij}|\hat c_{ij}-c_{ij}|/(Nd)$. $N$ 평가 관측, $d=40$ 간선. 시험 regret은 $\bar r=\sum_i r_i/N$ 및 $R_{\rm opt}=\sum_i r_i/\sum_i z^*(c_i)$ (양의 합성 비용)로 정의한다.

고정 oracle의 SPO+ 유도는 $\hat c^\top(w^*(\hat c)-w^*(c))\le0$에서 출발한다. 양변에 두 배를 사용해

$$
c^\top(w^*(\hat c)-w^*(c))
\le (c-2\hat c)^\top(w^*(\hat c)-w^*(c))
\le -z^*(2\hat c-c)+2\hat c^\top w^*(c)-z^*(c).
$$

마지막 식이 SPO+이며 $\hat c$에 대한 부분기울기 $2[w^*(c)-w^*(2\hat c-c)]$. 참 최적해를 캐시하고 학습 중 변형계수 최적화를 수행한다. 비선형 예측 신경망에는 chain rule 사용 가능하지만 비선형 물리 objective 자체가 선형 SPO+가 되는 것은 아니다. 동률을 포함한 원래 worst-optimal SPO 정의와 oracle 버전은 기존 일반 보고서 참조. 원 출처 Adam N. Elmachtoub, Paul Grigas (2022), Management Science, https://doi.org/10.1287/mnsc.2020.3922 ; 공개 본문 https://arxiv.org/abs/1710.08005 .

SPOT의 재현 시험은 고정 leaf $L$의 공통 결정 $w_L$에 대해 $\sum_{i\in L}c_i^\top w_L=\left(\sum_{i\in L}c_i\right)^\top w_L$임을 이용한다. 따라서 평균 비용 $\bar c_L$의 최적해를 사용하고, candidate split을 MSE가 아닌 각 leaf의 SPO 합으로 선택하는 것을 독립 oracle로 확인한다. 분할 수, 깊이, min leaf, tie-break는 CART와 동결. 출처 Elmachtoub, Liang, McNellis (2020), ICML, https://proceedings.mlr.press/v119/elmachtoub20a.html . 이번 실행에서는 SPOT를 다시 훈련하지 않았다.

### 5.2 재현 설정(본 보고서가 결정한 값, 사전등록된 실제 제품 값 아님)

- $5\times5$ DAG, 40 간선, 70 후보 경로, 동일 열거 solver 및 tie-break.
- 공통 생성계수 $B$는 Bernoulli(0.5) 5×40 행렬, RNG seed 615. $x\sim N(0,I_5)$, $c_j=(1+(x^\top B_j/\sqrt5+3)^{deg})/3.5^{deg}$. noise=0. deg=1은 정확히 선형, deg=8은 선형 예측 모델의 misspecification. 생성 구조는 SPO 논문 및 PyEPO 계열을 참고한 본 보고서 독립 선택이다. https://arxiv.org/abs/1710.08005 ; https://github.com/khalil-research/PyEPO .
- 각 반복 i=0,1,2에서 train seed 1000+i (600행), val 2000+i (200행), test 3000+i (2000행). 서로 다른 난수 스트림, 같은 B. 두 방법 모두 동일 affine 예측기와 MSE 최소제곱 초기값. Adam 학습률 0.01, 최대 300 업데이트 또는 2초 cap, validation regret로 동일 selection(10 업데이트마다 검사). 실제 모든 팔 300 업데이트 완료. 동일 초기화·호출 budget 상한이지 동일하게 소비한 wall-clock을 뜻하지 않는다. 각 arm의 추가 oracle 연산 비용은 별도 보고.
- MSE gradient는 구현에서 간선별 상수 $d$가 생략되어 있다(벡터의 제곱오차 합/표본 수, 최소해는 동일). 이번 MSE 초기화는 이미 최소제곱 해다. DFL은 해당 회귀 초기값을 추가 최적화한 효과의 비교이고 독립 무작위 초기화부터의 end-to-end 비교는 아니다. 정확한 같은 wall time의 전체 튜닝비 비교, 다중 초기화 및 confidence interval은 후속.

### 5.3 실제 관측 수치

| deg | test seed | 방법 | MSE | MAE | regret/최적비용 합 % | 절대 regret/결정 | 학습 loop s |
|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | 3000 | MSE | 0 | 0 | 0 | 0 | 0.015 |
| 1 | 3000 | SPO+ | 0 | 0 | 0 | 0 | 0.053 |
| 1 | 3001 | MSE | 0 | 0 | 0 | 0 | 0.014 |
| 1 | 3001 | SPO+ | 0 | 0 | 0 | 0 | 0.051 |
| 1 | 3002 | MSE | 0 | 0 | 0 | 0 | 0.014 |
| 1 | 3002 | SPO+ | 0 | 0 | 0 | 0 | 0.052 |
| 8 | 3000 | MSE | 2.6251002 | 0.7785768 | 17.14687 | 0.4253112 | 0.014 |
| 8 | 3000 | SPO+ | 5.0275844 | 1.5055358 | 4.11384 | 0.1020398 | 0.052 |
| 8 | 3001 | MSE | 3.2727573 | 0.7319827 | 15.31764 | 0.3958466 | 0.014 |
| 8 | 3001 | SPO+ | 3.5625401 | 0.9217276 | 5.16928 | 0.1335874 | 0.051 |
| 8 | 3002 | MSE | 2.5677555 | 0.7620102 | 19.41638 | 0.5073290 | 0.013 |
| 8 | 3002 | SPO+ | 4.0705359 | 1.3149110 | 5.25465 | 0.1372984 | 0.051 |

출처: 본 보고서에 포함한 아래 독립 실행 코드 및 이 파일 자체의 실행기록 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt-data.md . 손실의 출처 https://doi.org/10.1287/mnsc.2020.3922 . 시간은 현재 실행기의 실제 측정으로 다른 하드웨어의 wall-clock을 보증하지 않는다. 공통 true solution cache와 초기 MSE fit, 최종 test 평가 시간은 표의 학습 loop에 포함되지 않는다. 고정 solver이므로 두 방법의 추론 후보집합과 최적화 연산은 동일하다.

deg=8 세 경우 모두 예측 MSE 및 MAE 악화와 regret 감소가 동시에 나타났다. 반면 deg=1의 표시 정밀도에서 모두 0이므로 DFL의 우위가 없다. 이 작은 실험은 효과의 가능성과 구현 경계의 양성/음성대조이지 모집단 우위의 신뢰구간이 아니다. 특히 이 데이터에는 지각·정지·공동 자원·법정 위반이 없으므로 TAKT에서 이 정도 개선된다는 주장을 금한다. 3개의 시드만 선택한 이유는 작은 독립 smoke test이며, 샘플 수를 효과가 유의해질 때까지 늘린 것이 아니다.

### 5.4 전체 재현 코드 (이번 채팅 실행과 동일한 설정)

~~~python
import numpy as np
import itertools
import time

# Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P = []
edges = ([((i,j),(i+1,j)) for i in range(4) for j in range(5)]
       + [((i,j),(i,j+1)) for i in range(5) for j in range(4)])
idx = {e:k for k,e in enumerate(edges)}
for rr in itertools.combinations(range(8),4):
    v = np.zeros(40)
    a = (0,0)
    for k in range(8):
        b = (a[0]+(k in rr),a[1]+(k not in rr))
        v[idx[a,b]] = 1
        a = b
    P.append(v)
P = np.array(P)
B = np.random.default_rng(615).binomial(1,.5,(5,40))

def data(seed,n,deg):
    X = np.random.default_rng(seed).normal(size=(n,5))
    c = (1+(X@B/np.sqrt(5)+3)**deg)/3.5**deg
    return np.c_[X,np.ones(n)],c

for deg in (1,8):
    for i in range(3):
        X,C = data(1000+i,600,deg)
        V,Cv = data(2000+i,200,deg)
        T,Ct = data(3000+i,2000,deg)
        W0 = np.linalg.lstsq(X,C,rcond=None)[0]
        Wtrue = P[np.argmin(C@P.T,axis=1)]

        def eval_(X,C,W):
            H = X@W
            A = C@P.T
            R = A[np.arange(len(C)),np.argmin(H@P.T,axis=1)]-A.min(1)
            return (np.mean((H-C)**2),np.mean(abs(H-C)),
                    R.sum()/A.min(1).sum(),np.mean(R))

        for method in ('MSE','SPO+'):
            W = W0.copy()
            m = np.zeros_like(W)
            v = m.copy()
            best = W.copy()
            score = eval_(V,Cv,W)[2]
            start = time.perf_counter()
            steps = 0
            for t in range(1,301):
                H = X@W
                if method == 'MSE':
                    G = 2*X.T@(H-C)/len(X)
                else:
                    G = 2*X.T@(Wtrue-P[np.argmin((2*H-C)@P.T,axis=1)])/len(X)
                m = .9*m+.1*G
                v = .999*v+.001*G*G
                W -= .01*(m/(1-.9**t))/(np.sqrt(v/(1-.999**t))+1e-8)
                steps = t
                if t%10 == 0:
                    ss = eval_(V,Cv,W)[2]
                    if ss < score-1e-12:
                        best = W.copy()
                        score = ss
                if time.perf_counter()-start > 2:
                    break
            print(deg,i,method,steps,round(time.perf_counter()-start,3),
                  *(round(x,7) for x in eval_(T,Ct,best)))
~~~

[재사용 조건] 위 코드는 본 조사에서 작성한 짧은 독립 실험 코드이며 추가 외부 solver/데이터 다운로드 없이 NumPy만 사용한다. 외부 논문의 코드 자체를 복사한 것이 아니다. 별도 프로젝트 라이선스는 사용자의 저장소 정책을 따른다. 난수 생성기와 선형대수 구현 버전에 따른 소수점 차이 또는 느린 환경의 2초 cap 차이를 허용하되, 재현 결과가 다르면 개별 배열·path ID·validation curve를 대조한다.

## 6. TAKT에 적용할 때 공개 데이터가 요구하는 추가 증거

### 6.1 데이터 계약과 누출 검사

[제안] 실제 후보 데이터는 다음 묶음을 하나의 decision snapshot으로 저장해야 한다. Baty의 공개시점 기준, Amazon의 route/stop/package 층, DT-CARGO의 vehicle/track/tour 층, Li–Lim의 짝, Çalık의 kg/cm 및 group ID를 참고한 스키마이다. 근거 각각 https://arxiv.org/pdf/2304.00789 ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md ; https://github.com/TUMFTM/dt-cargo ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.17632/4zhjc3sj8d.1 .

| 테이블 | 키 및 필수 필드 | 시점·용도 |
|---|---|---|
| decision | board, seed, decision_id, tick, snapshot_hash, engine_commit | 그룹 분할 |
| feature | decision_id, entity_id, key, value, unit, observed_tick, published_tick | 결정 당시 읽을 수 있는 것만 |
| action | decision_id, action_id, tractor_id, trailer_id, driver_id, planned stop sequence, freight IDs, dock window, feasibility, reject reason | 고정 공동 후보, hold 포함 |
| stop_state | action_id, k, stop_id, arrival/start/end tick, pre/post load, coupling state, axle/geometry/time/driver checks | 계획 상태와 실현 라벨 분리 |
| outcome | decision_id, action_id, scenario_id, duration, ledger_delta, censored, realized feasibility, completion tick | 학습·평가 라벨 전용 |
| oracle | candidate_set_hash, scenario_id, best_feasible action ID, optimality status, lower/upper bound | 훈련의 참 최적/평가용 |
| run | seed, arm, demand_hash, ledger_hash, model_hash, budget, wall time, original cost/OTIF, overdue open counts, violations | 닫힌 루프 최종 채점 |

$x_t=\phi(\mathcal F_t)$, $\mathcal F_t$는 결정 시 공개된 정보 집합. 아직 발표되지 않은 수요, 실제 미래 도크 점유, 최종 배송 성공, 실현 ETA, 미래 생산 중단/장부, oracle action, RNG state/seed ID를 predictor input에서 제외한다. 시드 ID는 분할 키 및 재현 키만으로 사용. 계획의 미래 시각은 그 계획이 이미 공표된 경우 허용하나 사후 측정값과 분리. feature의 공개/관측 시각, preprocessing fit 범위를 자동 검사한다. 이 규칙은 제안이며 현재 계측이 완성됐다는 의미는 아니다.

시간과 가치 라벨:

$$
T_{ia}=t_{\rm next\,available}-t_{\rm dispatch}\ [tick],\qquad
V_{ia}(\omega)=J^{stop+late}_H(s_i,a_{\rm hold};\omega,\pi_0)
             -J^{stop+late}_H(s_i,a;\omega,\pi_0).
$$

$V$는 비용 단위, $\omega$ 같은 외생 시나리오, $\pi_0$ 같은 후속 정책, $H$ 고정 창. 전체 비용을 label로 쓰면 $c_{ia}=J^{full}_H(a)-J^{full}_H(hold)$이고 운송비 이중 가산 금지. 축약 가치만 쓰면 $c_{ia}=K_{ia}-V_{ia}$, $K$ 운송 고유비용. 선택 안 한 후보 label은 실행 데이터에서 자동 생기지 않는다. 프로젝트 checkpoint/branch와 동일 외생 난수로 생성한다. 현재 체크리스트의 계측 계획 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 미래 label의 권리와 시점을 지키는 비교 방식의 참고 https://doi.org/10.1287/trsc.2023.0107 .

### 6.2 비선형 가치·공동 자원

[정리/제안] SPO+는 고정된 $S_t$의 선형 목적계수에 맞는다. 공동 도크·트랙터·트레일러·운전자 제약은 앞의 $Aw\le b$로 공유된다. 그러나 동시 구성품 도착에 의해 assembly가 비선형으로 시작하는 경우 각각의 배송 가치 단순합은 실제 joint value와 다르다. 두 동시 배송 $a,b$에 대해 상호작용을 검사:

$$
I_{ab}=J(a,b)-J(a,0)-J(0,b)+J(0,0)\quad[\text{비용}].
$$

0이 아니면 가산 근사로 정확한 label을 만들 수 없다. 작은 공동 후보 집합에 대해 $w=e_a$, $c_a=J(a)-J(hold)$로 one-hot oracle를 만들면 목적이 계수에 선형이면서 각 action 내부의 비선형 시뮬레이션 결과를 담을 수 있다. 후보수가 폭증하면 solver를 변경하는 별도 팔을 선언하거나 제한 후보셋 regret을 명시한다. 배차 선택 이후의 안전 validator는 양 팔에서 같다. 운송시간 예측 자체가 feasibility 제약의 입력일 때 SPO+의 고정 $S$ 가정은 깨지므로 시간 head를 물리적으로 검증·보정한 별도 예측으로 유지하고 value/rank head만 먼저 DFL로 비교하는 팔을 우선한다. 불확실한 제약까지 포함한 기존 일반 조사 참고 https://papers.nips.cc/paper_files/paper/2025/hash/ef158a0d4f5364741a571b8d1d44fb1b-Abstract-Conference.html ; 원 SPO https://doi.org/10.1287/mnsc.2020.3922 ; 프로젝트의 do/hold 가치 및 재고 자료 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 6.3 공개 벤치마크부터 29대까지 동결 순서

[제안] 기존 일반 보고서의 실제 29대 실험 설계(훈련/validation/test 예시 시드 범위)를 변경하지 않고 다음 **자료 검수 단계만 앞에 추가**한다.

| 단계 | 입력을 고정 | 측정하고 실패 시 중단 |
|---|---|---|
| G0 manifest | 원 source URL, revision/DOI, license, 파일 SHA256, schema/unit, 생성 seed, split | 원본·파생 구분, 누락 파일 및 라이선스 검수 |
| G1 loss unit test | 원 SPO & 직접 5×5 열거, MSE vs SPO+ | 동일 solver, 동률, gradient, regret 분모, negative-cost oracle |
| G2 independent compute | Solver-Free-DFL 고정 JSON과 동일 분할 | published Table 2–3 대조, precompute 포함 시간 |
| G3 dynamic controller | ORTEC, fixed hidden-style test 및 Baty code | 미래 label 누출, timeout, 용량/시간창, 동일 budget |
| G4 feasibility | Li–Lim/Drexl/Çalık/TTRP/Goel과 양성·음성대조 | 매 stop 이후 검증, 차량/트레일러/화물 상태 분리 |
| G5 real-time proxy | DT-CARGO/DCRNN/Amazon(권리 허용 시) | 단위/검열/관측 여부/시간변화 보정; 생산 regret 판단 금지 |
| G6 TAKT frozen snapshots | 동일 후보집합, train/val 시드에서만 분기 label 생성 | MSE/MAE 및 regret, oracle gap, 타깃 누락 검사 |
| G7 TAKT unseen 29-truck | 봉인 엔진, 현행 레버·수요·법·장부, test seed 및 실행예산 | 실제 paired 전체 비용·정시율·법적/물리 위반·차단·미완료 |

G0–G5 중 이번 실제 실행은 G1의 소형 독립 실험 일부뿐이다. 다른 공개 자료는 원본 설명/논문/저장소까지 확인했으나 전체 fetch·install·test가 끝난 것은 아니다. G6–G7는 NOT RUN. 출처 G2 https://github.com/ML-KULeuven/Solver-Free-DFL ; G3 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/tumBAIS/euro-meets-neurips-2022 ; G4 §4 출처; G5 §3 출처; G6–G7 프로젝트 체크리스트 URL.

### 6.4 실제 훈련 및 시험에 필요한 최소 결과물

기존 연구안에서 제안했던 seed 범위를 예시로 유지: train 10000–10099, validation 20000–20029, test 30000–30069. 추가 transfer는 40000–40029. 이는 이 보고서가 새로 검증한 필요 표본 수가 아니며 실제 확정 seed manifest와 충돌 점검 후 사용한다. 샘플의 행별 random split 금지. 실제 데이터/엔진 접근 전에는 29대 결과를 생성하지 않는다. 기존 연구안 URL https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md .

비교 팔: P1 MAE, P2 MSE, D1 SPO+ (같은 특성·타깃·모델군·용량), P3 CART vs D2 SPOT (동일 트리 깊이·leaf·후보), 현행 baseline과 보류/oracle은 별도 역할. 훈련 label budget, 탐색 횟수, hardware 및 시간 상한, inference optimizer·K·timeout·tie-break·fallback 고정. DFL의 label·precompute·training 시간과 oracle 호출 수, MSE 측의 동일 항목을 모두 남긴다. 해당 운영판의 정확한 시간 상한: not found; 기존 계약에서 읽는다. 원 논문과 ORTEC의 90초 또는 5초를 임의 도입하지 않는다.

학습·평가의 공통 snapshot 절대 regret:

$$
R_{si}^{(m)}=J(s_i,a_m,\omega_s)-\min_{a\in A(s_i)}J(s_i,a,\omega_s)
\quad[\text{비용/결정}].
$$

후속 정책·평가창·외생 시나리오 고정, 정확 해가 없으면 limited candidate regret와 lower/upper bound를 보고. 기대값 oracle $\min_a E[J]$과 ex-post $\mathbb E[\min_a J]$를 구분한다. 시험 경로를 모두 아는 평가 oracle는 inference 입력 금지. $r_s^{(m)}=\frac1{n_s}\sum_{i=1}^{n_s}R_{si}^{(m)}$; seed 동일가중 평균 사용. $n_s$는 고정 평가 snapshot 개수, 양 모델 동일. 닫힌 루프에서 각 모델이 방문하는 서로 다른 상태의 regret은 공통 snapshot 비교와 별도로 표시.

기존 ledger 그대로:

$$
C_{\rm stop}=\sum_{p,t<H}\alpha_p I_{pt},\quad
C_{\rm late}=\sum_{o:F_o\le H}\beta_oQ_o\max(0,F_o-D_o),
$$

$$
C_{\rm full}=C_{\rm stop}+C_{\rm late}+C_{\rm wages}+C_{\rm fuel}+C_{\rm depreciation}+C_{\rm inventory}+C_{\rm other}.
$$

$H$ 종료 tick, $I$ 기존 엔진의 정지 표시(0/1), $\alpha$ 비용/tick, $Q_o$ 작지 수량, $\beta_o$ 비용/(tick·수량), $D_o,F_o$ due/completion tick. 기타 항목과 boundary semantics는 엔진 구현에 따름. 기존 정시율 $OTIF=|\{o:D_o\in[0,H],\,o\text{ closed},F_o\le D_o\}|/|\{o:D_o\in[0,H]\}|$, 분모 0은 NA. 미완료 작지의 지각 비용 누락 가설은 separately $A_H=\sum_{o\text{ open},D_o\le H}\beta_oQ_o(H-D_o)$ [비용 단위] 및 overdue 수량으로 기록하되 원 $C_{\rm full}$에 합산하지 않는다. 출처 프로젝트 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/common/logistics-sim.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

paired 차 $d_s^C=C_{s,D}-C_{s,P}$, $d_s^R=r_{s,D}-r_{s,P}$, $d_s^O=OTIF_{s,D}-OTIF_{s,P}$를 seed 단위로 보고한다. $100d_s^O$ [%p]. 동일 test seeds의 집단 mean과 사전 고정 신뢰구간; 같은 seed라도 정책이 RNG 소비 순서를 바꾸어 외생 수요가 달라지지 않는지 확인. 원 계약 서비스 margin·비용 bound·추가 법적 위반 금지·차단 작지 금지 유지. 실제 판정 계약 숫자: 이번에 not found. 연구의 추가 가설은 regret과 원 장부를 함께 개선하고 서비스 제약 충족. 하나라도 실패하면 DFL 우위 채택을 하지 않는다. CI가 0 포함이면 우위 입증 실패/보류이지 열세 확정은 아님. 기각하거나 보류된 결과도 라이브러리에 남긴다.

| 실제 29대 검증 항목 | MAE/MSE | SPO+ | SPOT | 상태 |
|---|---|---|---|---|
| 원 train/validation/test 후보별 라벨 및 시드 해시 | not found | not found | not found | 미확보 |
| 실제 test duration MAE·MSE / value MAE·MSE | not found | not found | not found | NOT RUN |
| 동일 후보 regret | not found | not found | not found | NOT RUN |
| 원 고정 비용 장부 및 항별 차 | not found | not found | not found | NOT RUN |
| OTIF 및 미완료·차단 작지 | not found | not found | not found | NOT RUN |
| 모든 물리·법적 제약, 계산예산 | not found | not found | not found | NOT RUN |

이 표는 프로젝트 체크리스트의 원시 자료 SSD, 후보 계측 3단계 상태와 기존 조사에서 실행기를 찾지 못한 점에 근거한 미실행 보고다. 이번 작은 격자 실행과 논문 수치는 이 표에 옮기지 않는다. 해당 저장소에서는 연구 파일 하나만 커밋하고 코드·수요·장부·레버 등 다른 파일을 건드리지 않는다.

## 7. 재현 라이브러리 등록 정책과 결함 요약

[제안] 데이터와 프로그램을 별도 artifact ID로 관리한다. dataset_id/version, upstream URL, source author/year/venue, retrieved_at, license_text_url, allowed_use, sha256, bytes, counts, units, schema, missingness, fixed split hash, generator hash/seed, known defects, scope, result path, validation status를 기록. 코드 commit 및 dependency lock(상업 solver 포함), machine/runtime, training/search cap, evaluation oracle version, observed metric definitions를 별도 원장에 붙인다. 원본은 읽기 전용, 파생자료는 derivation manifest와 자체 SHA를 보존한다. 공개 데이터 라이선스별 권한을 혼동하지 않는다.

| ID | 자료 | 권리/확인 상태 | 주요 제한 또는 알려진 결함 | 우선순위 |
|---|---|---|---|---|
| D01 | Solver-Free-DFL | MIT 코드, 외부 solver 별도 | shortest-path 퇴화로 LAVA 전처리 비용, 정확한 seed JSON 미열람 | 높음 |
| D02 | ORTEC quickstart | MIT 코드, CC BY-NC 데이터 | 차량·생산비 제약 차이, 전체 파일 수 미확인 | 높음(연구용) |
| D03 | Baty ML-CO | MIT 코드, 원 ORTEC 데이터 권리 | Slurm/C++20, heuristic hindsight, 서로 다른 compute | 높음(연구용) |
| D04 | DIMACS 9 | public domain(예외 별도) | 도로/교량 결손 공식 인정, static 비용 | 높음 |
| D05 | DT-CARGO | ODbL/DbCL 데이터 | 위치 제거, 수집기간 7/12개월 표기 불일치, 정격≠실적재 | 높음(시간 보정) |
| D06 | Amazon route/stop/package | CC BY-NC | 좌표 변형, transit 행렬 추정값, 실제 비용 정답 아님 | 보조(연구용) |
| D07 | Li–Lim | 공개 다운로드, 라이선스 not found | 1000-task 2개 누락, 목적/반올림 차이 | 높음(회귀 시험) |
| D08 | Drexl PDPTWT | 논문 open access, 데이터/코드 not found | 무제한 fleet 및 인공 비용, lorry와 tractor 다름 | 높음(생성 규칙) |
| D09 | Çalık packing | CC BY 4.0 | 실제 복합차량 축중 정답 미확보, 2D | 높음 |
| D10 | Chao TTRP | 공개 재배포 페이지, 라이선스 not found | 시간창/축중/실제 tractor와 다른 범위 | 보조 |
| D11 | Goel VRTDSP | 공개 저자 zip, 라이선스 not found | 2009 연구 규정, 단위·법규 갱신 구분 | 보조 |
| D12 | DCRNN / CSV | 원 데이터 재사용 조건 not found | 센서 graph, 결측·시계열 split, 실제 트럭 OD 아님 | 보조 |
| D13 | Julia DFL Benchmarks | MIT 코드 | 개발 중 API, fixed dataset manifest not found | 탐색 |

각 행 원 출처: D01 https://github.com/ML-KULeuven/Solver-Free-DFL ; D02 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; D03 https://github.com/tumBAIS/euro-meets-neurips-2022 ; D04 https://www.diag.uniroma1.it/challenge9/download.shtml ; D05 https://github.com/TUMFTM/dt-cargo ; https://zenodo.org/records/7599687 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; D06 https://registry.opendata.aws/amazon-last-mile-challenges/ ; D07 https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; D08 https://doi.org/10.1007/s10100-020-00690-w ; D09 https://doi.org/10.17632/4zhjc3sj8d.1 ; D10 https://www.vincentyu.info/data ; D11 https://www.telematique.eu/research/downloads/ ; D12 https://github.com/liyaguang/DCRNN ; https://zenodo.org/records/5146275 ; D13 https://github.com/JuliaDecisionFocusedLearning/DecisionFocusedLearningBenchmarks.jl .

[미확인] 이번 검색에서 모든 지역판(BMW Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg)의 제조사별 배송 시간·실제 3D 적재·동시 BOM·트랙터/트레일러/도크·후보별 실행 반사실·생산비용을 연결한 통합 공개 데이터와 정확한 상용 이용 라이선스: not found. 공개 자료로 채울 수 없는 부분은 simulator 자체의 별도 계측과 검증된 실제 기록이 필요하다. 기업명·지역명과 비슷한 공개 일반 물류 데이터가 해당 공장 기록이라는 근거가 없다.

제한과 결정 공개: 기존 보고서를 읽어 중복을 최소화했다. 몇몇 PDF의 screenshot 접근은 Cache miss였고 본문 텍스트 및 정식 출판 페이지로 확인했으며, 수치표는 눈대중 그림 추정 대신 직접 표 텍스트를 사용했다. 원 데이터의 압축 파일을 모두 다운로드하거나 저자 훈련을 실행하지 않았다. 전체 raw split/라이선스/byte 정보가 없는 부분은 not found로 표시했다. 이번에 직접 실행한 것은 §5의 합성 격자뿐이다. 실험 생성행렬·seed·표본·초기화·시간 상한 및 벤치마크 우선순위는 본 보고서의 재현용 설계 선택이며 기존 사용자 확정 규약이 아니다. 실제 29대 훈련 및 적용 성과는 not found / NOT RUN. 이 문헌의 수치를 실제 제조 물류 개선율로 옮기지 않는다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고와 근거 매핑

| 변경하는 것(제품 정책이 아니라 연구·검증 순서) | 근거 URL |
|---|---|
| 손실 구현부터 학습비·regret을 함께 확인, normalized regret 분모와 solver version 고정 | https://doi.org/10.1287/mnsc.2020.3922 ; https://github.com/ML-KULeuven/Solver-Free-DFL ; https://proceedings.neurips.cc/paper_files/paper/2025/file/e7dd11514cc84c83622e4f5766f9eafa-Paper-Conference.pdf |
| 5×5 양성·음성대조를 추가, 정확한 같은 optimizer로 MSE 악화/결정 개선 동시 측정 | https://arxiv.org/abs/1710.08005 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt-data.md |
| 미래는 label에만 사용하고 공개 시점 controller 및 unseen dynamic instance에서 시험, RL 도입 불필요 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1287/trsc.2023.0107 ; https://github.com/tumBAIS/euro-meets-neurips-2022 |
| 실도로 graph 오류·시간 예측의 측정 범위를 구별, 독일 트럭 실측으로 시간 분포만 점검 | https://www.diag.uniroma1.it/challenge9/download.shtml ; https://doi.org/10.1016/j.dib.2023.109246 ; https://github.com/TUMFTM/dt-cargo |
| route/stop/freight ID를 분리하고 데이터 라이선스(특히 NC)를 별도 관리 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md |
| 매 정차 선행·시간창·축중·잔존 화물 재검증을 학습과 독립된 회귀 시험으로 선행 | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://doi.org/10.17632/4zhjc3sj8d.1 ; https://doi.org/10.1016/j.cie.2022.108844 |
| 분리 트레일러의 이점을 따로 시험, 빠른 삽입 검사 검증, lorry와 tractor 차이 보존 | https://doi.org/10.1007/s10100-020-00690-w ; https://doi.org/10.1016/S0305-0548(00)00056-3 ; https://www.vincentyu.info/data |
| 기존 운전자 법규를 변경하지 않고 일정 validator 회귀 시험만 추가 | https://www.telematique.eu/research/downloads/ ; https://doi.org/10.1287/trsc.1070.0226 |
| 29대 시드·후보·장부·서비스·예산을 잠근 뒤만 우위 판단, regret/원 장부/서비스 중 하나라도 실패하면 미채택 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X015/webgpt.md ; https://doi.org/10.1287/mnsc.2020.3922 |
