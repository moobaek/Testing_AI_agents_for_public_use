---
id: F01-webgpt-data
question_id: F01
domain: factory-sim
source: webgpt-data
title: 설비 겨냥 — 진짜 문제 설비를 상위 몇 위 안에 넣기 · 후보를 빨리 거르기
origin: AMS 깔때기 근본 원인(11-10) — 위치 14/71 · 후보 평가 1개에 79초
---
# F01 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공개 증거로 만드는 AMS 설비 위치 추정·레버 평가 검증 체계

조사 기준일: 2026-11-29. 기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md (master에서 읽은 blob SHA 88598b4a90ee9015a673bee94910f55fab4b3519)을 확인했다. 이 보고서는 그 이론 조사를 반복하기보다 실제 입수 가능한 자료, 재현 가능한 비교 실험, 라이선스 및 벤치마크의 결함을 중심으로 작성한다.

**증거의 구분:** [확립]은 원 논문·데이터 카드·공식 코드 문서에서 확인한 사실 또는 명시한 가정하의 수학적 정의, [관행]은 재현 가능한 비교 방법으로 권하는 실무 설계, [제안]은 TAKT 자체에서 시험할 미검증 설계, [제한]은 전이 불가능하거나 가정에 의존하는 주장이다. **not found**는 이번 검색에서 확인하지 못한 자료를 뜻하며 존재하지 않는다는 단정이 아니다. 공개 데이터의 라이선스와 소스 코드의 라이선스는 별개다. 다운로드 페이지와 원문·README를 조사했지만, 파일 전체를 내려받거나 코드를 실행하여 결과를 독립 재현하지는 않았다. 따라서 아래 외부 수치는 저자 보고값이다. 내부 수치는 사용자 제공 문제와 01-FACTORY-SIM-BRIEF.md(2026-11-28 내부 메모)의 잠정 측정값이며 공개 검증 자료가 아니다.

## 1. 결론: 세 가지 다른 검증을 분리하라

기존 AMS의 문제를 하나의 정확도 향상으로 뭉뚱그리면, 검출 성공률이나 분류 성능이 높아도 설비 조준·레버 실행 실패를 숨기게 된다. 이번 자료 조사에서 가장 가치 있는 신규 자산은 **causRCA**이다. CNC 실제 정상 데이터, 하드웨어 인더루프 고장 주입, 전문가 그래프, 원인 변수 정답과 공개 평가 코드를 함께 제공한다. 저자 실험에서는 전체 변수 후보의 단순 편차 BARO가 MAP@3 0.09인 반면, 전문가 그래프·알람을 사용하는 CausTR는 0.77이다. 그러나 이는 CNC 변수 원인 MAP이지 TAKT 설비 Hit@3가 아니다. https://doi.org/10.1016/j.procir.2025.09.010 ; https://github.com/causalgraph/causRCA

두 번째 자산은 RCAEval이다. 다수 고장 사례에서 순위 알고리즘을 같은 입력으로 비교할 수 있고, 오히려 단순 통계 편차가 강한 조건도 보여준다. 이는 복잡한 인과 발견을 무조건 채택하지 말아야 한다는 대조 증거다. https://arxiv.org/html/2412.17015 ; https://github.com/phamquiluan/RCAEval

세 번째는 SimOpt, HPOBench, YAHPO Gym, BoTorch 및 Optuna이다. 각각 확률적 시뮬레이션 최적화의 재현, 다중충실도 자원 배분, 저렴한 목적함수, 비용 인식 후보 탐색 및 조기 탈락 구현을 검증한다. 반면 **반도체 12단계 전체를 대상으로 고장 위치, 복구 레버, 비용, 무조치 대비 효과, 120초 벽시계 실행시간을 함께 제공하는 공개 벤치마크는 not found**다. 그러므로 최종 유효성은 TAKT 자체의 봉인된 고장 사건과 동일 상태 분기 실험에서 확인해야 한다. https://doi.org/10.1287/ijoc.2023.1273 ; https://arxiv.org/abs/2109.06716 ; https://proceedings.mlr.press/v188/pfisterer22a.html ; https://botorch.org/docs/tutorials/cost_aware_bayesian_optimization ; https://github.com/optuna/optuna

| 검증 층 | 가져올 자산 | 통과 의미 | 통과로 주장할 수 없는 것 |
|---|---|---|---|
| A: 원인 위치 순위 | causRCA, RCAEval, PyRCA | 라벨을 가린 순위 엔진이 작동하고 전파·그래프 조건에 따른 성능 차이를 재현 | TAKT 설비 정확도 보장 |
| B: 제조 신호·시차 | TEP 확장판, SECOM, CIPCaD-Bench, Bosch, PHM | 상태·결측·시차·경로·고장 모드 처리를 시험 | 조치 후 물리적 복구 |
| C: 예산·선택 | SimOpt, HPOBench, YAHPO, Optuna, BoTorch | 동일 자원에서 선택 오차와 비용 비교 | 79초 TAKT 실행의 실제 단축률 |
| D: 순차 진단 | NASA ADAPT/DXC, POMDP 예제 | 검사와 행동의 비용·관측·사후 믿음 갱신을 시험 | 실제 반도체 유지보수 비용·안전성 |
| E: TAKT 자체 | 비공개 주입 정답, 상태 스냅샷, 무조치 및 레버 분기 | 장비 조준, 실현 가능성, 물리 개선, 경제 판정, 마감 준수 | 공개 논문 결과로 대체 불가 |

위 분류는 [제안]이며 근거 URL은 이하 각 자산 항목에 명시한다.

## 2. 제조·공정 공개 데이터 입수 목록

### 2.1. 최우선: causRCA — 실제 제조와 주입 원인·인과 그래프를 연결한 자료

**데이터:** Carl Willy Mehling, Sven Pieper, Tobias Lüke (2025), causRCA: Real-World Dataset for Causal Discovery and Root Cause Analysis in Machinery, Zenodo v1.0.0.
https://doi.org/10.5281/zenodo.15876410 ; https://zenodo.org/records/15876410

**논문:** Carl Willy Mehling, Sven Pieper, Tobias Lüke, Julius Döbelt, Steffen Ihlenfeldt (2026), Enabling Joint Benchmarking of Automated Root Cause Analysis and Causal Discovery in Manufacturing Using the causRCA Dataset, *Procedia CIRP* 139, 114–120 (13th CIRP Global Web Conference).
https://doi.org/10.1016/j.procir.2025.09.010
공개 원문: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/8388679a-7fc2-4042-b6dc-133b78b4d59a/content

[확립] Zenodo의 ZIP은 3.6 MB이고 공개 기록의 MD5는 5d57a40184697a4c2bf9eef7c385ebb5이다. 데이터와 코드 각각 Apache-2.0으로 명시된다. 실제 수직 선반의 정상 운전 기록 170개, 원래 기계 제어기를 실시간 시뮬레이션에 연결한 고장 기록 100개, 19개 시나리오, 10개 진단 종류 및 14개 조작 원인 변수를 제공한다. 전체 전문가 그래프는 92개 변수 노드, 104개 간선이다. 냉각제·유압·프로브 하위 계통을 제공하므로 정답 후보 범위를 좁히기 전과 후를 비교할 수 있다. https://zenodo.org/records/15876410 ; https://github.com/causalgraph/causRCA/blob/main/data/README_DATASET.md ; https://doi.org/10.1016/j.procir.2025.09.010

| 계통 | 전문가 하위 그래프 노드/간선 | 고장 기록 | 시나리오 |
|---|---:|---:|---:|
| 냉각제 | 15/10 | 25 | 4 |
| 유압 | 17/18 | 41 | 9 |
| 프로브 | 11/15 | 34 | 6 |
| 합계(기록과 시나리오) | 전체 그래프와 별개 | 100 | 19 |

출처: 저자 논문 데이터 설명 및 표, https://doi.org/10.1016/j.procir.2025.09.010 . 하위 그래프의 합을 전체 92개 변수로 간주하면 안 된다.

**입수/재현 방법:** https://github.com/causalgraph/causRCA 를 clone하고 Zenodo ZIP을 문서대로 data 디렉터리에 푼다. real_op, dig_twin/exp_coolant, exp_hydraulics, exp_probe, expert_graph를 확인한다. environment.yml 및 requirements 파일을 버전 고정하고, 저자가 제공한 다음 진입점을 사용한다.

    python eval/cd/cd_eval.py
    python eval/rca/rca_eval.py
    python eval/rca/causal_rca_unsupervised_eval.py
    python eval/rca/causal_rca_f1_vars_eval.py

정확한 인자와 필요한 파일 경로는 저장소 README와 평가 코드에 따른다. https://github.com/causalgraph/causRCA

**저자 보고 결과 — 논문 표 6:** 아래는 비지도 원인 변수 순위 MAP@3이며, Hit@3가 아니다.

| 방법 | 전체 변수 후보 평균 | 계통 하위 후보 평균 |
|---|---:|---:|
| TimeRank | 0.24 | 0.60 |
| BARO(통계 편차) | 0.09 | 0.75 |
| CausTR(전문가 그래프) | 0.77 | 0.78 |
| RandWalk(전문가 그래프) | 0.00 | 0.20 |
| PageRank(전문가 그래프) | 0.04 | 0.75 |

출처: Mehling 등 (2026), 표 6, https://doi.org/10.1016/j.procir.2025.09.010 ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/8388679a-7fc2-4042-b6dc-133b78b4d59a/content

이 표에서 얻는 검증 가설은 두 개다. 첫째, 넓은 후보 공간에서 그래프와 알람 정보가 편차만 보는 방식보다 유리한 조건이 있다. 둘째, 이미 정확한 계통을 선택했다면 편차 순위도 크게 좋아질 수 있다. 단, 정답으로 계통을 미리 선택한 성능은 진단 시스템의 독립적인 end-to-end 성능이 아니다. 실제 AMS가 계통을 선택하는 비용과 실패를 포함해야 한다. CausTR는 활성 알람의 조상 후보를 추적하고 알람 이전 변화 시각을 이용한다. 가장 먼저 변한 신호를 언제나 근본 원인으로 선택하는 방법과 동일하지 않다. 출처 동일.

**그래프 발견 정확도와 원인 순위의 관계 — 논문 표 7:** 각 값은 냉각제/유압/프로브 순서의 MAP@3, 괄호는 저자 그래프 F1이다.

| 입력 그래프 | MAP@3 | 그래프 F1 |
|---|---|---|
| 전문가 | 1.00 / 0.74 / 0.58 | 정답 참조 |
| PC/FCI | 0.87 / 0.48 / 0.37 | 0.29 / 0.40 / 0.40 |
| PCMCI | 0.56 / 0.37 / 0.21 | 0.26 / 0.16 / 0.29 |
| FGES | 0.55 / 0.37 / 0.19 | 0.13 / 0.27 / 0.25 |

출처: 같은 논문 표 7, https://doi.org/10.1016/j.procir.2025.09.010 . 표 5의 지도 진단(진단 종류 MAP@2: baseline 전체/하위 0.82/0.82, logistic regression 0.93/0.98, CausReg 0.98/0.98)은 다른 과제이므로 표 6·7과 동일 척도로 비교하지 않는다.

**결함과 검증 한계:** 저자가 명시하듯 OPC UA의 시간은 CNC가 변경을 발행한 시각이지 항상 물리적 변경 발생시각은 아니다. 변수 간 정확한 선후관계가 보장되지 않는다. 또 실제 정상 기록과 주입 고장 기록의 생성 환경이 다르며, 전문가 그래프는 완전한 물리적 인과 진실의 독립적 측정이 아니다. 한 기계의 원인 변수와 12단계 설비의 원인 장비가 동일한 단위도 아니다. 복수 독립 공장에서 설비 Hit@k를 측정한 결과 및 해당 공개 데이터를 이용한 실제 유지보수 조치 비용·효과는 not found. https://github.com/causalgraph/causRCA/blob/main/data/README_DATASET.md

[제안] AMS의 첫 외부 회귀시험으로 전 후보를 입력하는 방식, 실제로 예측한 계통 제한 방식, 정답 계통 제한(진단 oracle, 상한 확인 전용)을 분리한다. 입력 그래프를 무그래프/공정 물리 그래프/학습 그래프/일부 간선 삭제·추가 그래프로 변경한다. 고장 시각 이전의 정상 구간으로만 모델을 적합한다. 알람 이후 데이터가 의사결정 시점에 아직 없다면 사용하지 않는다. MAP와 Hit를 각각 기록하며 저자의 평가 규약을 먼저 그대로 재현한다.

### 2.2. Tennessee Eastman Process(TEP) — 상태별·시드별 통제 시험

원 모델: J. J. Downs, E. F. Vogel (1993), A plant-wide industrial process control problem, *Computers & Chemical Engineering* 17(3), 245–255. https://doi.org/10.1016/0098-1354(93)80018-I

| 자산 | 규모 및 라이선스 | 입수 주소 |
|---|---|---|
| Reinartz–Kulahci–Ravn 확장판 | DTU 공개 기록 132.96 GB, CC0; 28개 고장, 6개 운전 모드, 반복 시드 500개, 100시간/3분 샘플 조건과 모드 변경 포함 | https://doi.org/10.11583/DTU.13385936.v1 |
| Rieth–Amsel–Tran–Cook 판(2017) | 4개 RData 파일; 20개 고장 조건과 정상, 학습/시험 길이 500/960 샘플 등으로 배포된 판. 원 저장소 접근 제한 때문에 이번 조사에서 직접 확인한 정확한 압축 크기와 라이선스는 not found | https://doi.org/10.7910/DVN/6C3JR1 |

첫 번째는 Christopher Clarc Reinartz, Murat Kulahci, Ole Ravn (2021), DTU Data의 데이터 출판 기록을 인용했다. 이 판의 규모 수치는 원 저장 기록 기준이다. 두 번째는 Cory A. Rieth, Ben D. Amsel, Randy Tran, Maia B. Cook (2017), Harvard Dataverse, Additional Tennessee Eastman Process Simulation Data for Anomaly Detection이다. 접근이 제한된 메타데이터의 세부 형식은 보조 문서 https://huggingface.co/spaces/jkitchin/tennessee-eastman-process/blame/main/docs/rieth2017_dataset.md 및 https://www.indatlas.com/datasets/additional-tennessee-eastman-process-simulation-data-for-anomaly-detection/ 를 참고했다. 권한·파일 일치 여부를 실제 입수 시 확인할 때까지 두 번째는 보류한다.

[확립] 원 모델은 화학 플랜트의 변수와 공정 교란 조건을 정의한다. 공개 판의 고장 번호는 원인 설비 ID가 아니다. TEP에서 고장 분류 정확도를 TAKT 설비 Hit@k로 읽는 것은 잘못이다. 직접 주입 변수 목록이 일의적으로 주어진 고장만 별도의 변수 수준 원인 정답으로 매핑할 수 있다. 공정 자체 교란과 외란이 여러 장비에 연결된 경우에는 정답 후보 집합 또는 미평가로 표시해야 한다. https://doi.org/10.1016/0098-1354(93)80018-I ; https://doi.org/10.11583/DTU.13385936.v1

[제한] 원 TEP 및 위 확장판에 대한 통일된 설비 ID 기반 Hit@1/3/5의 공개 기준값은 not found. 별도의 fault isolation 논문의 변수 정답 규약과 동일한지 확인하지 못한 수치는 옮기지 않는다. 고장 주입 정답은 평가기에만 전달하고, 동일 반복 시드의 시간 창이 학습과 테스트에 동시에 들어가지 않도록 한다. 132.96 GB를 한꺼번에 읽지 않고, 먼저 파일 목록과 라이선스를 보존한 뒤 모드·고장·시드에 층화한 소규모 부분집합을 봉인하는 것이 [제안]이다.

### 2.3. SECOM — 반도체 실제 데이터이지만 위치 정답이 없는 음성 대조군

Michael McCann, Adrian Johnston (2008), SECOM, UCI Machine Learning Repository, https://doi.org/10.24432/C54305 ; https://archive.ics.uci.edu/dataset/179/secom .

[확립] 1,567개 생산 관측, 591개 특징, 불합격 104개, 타임스탬프와 합격/불합격 라벨, 결측값을 포함한다. UCI 데이터 카드의 라이선스는 CC BY 4.0이다. 사이트 제공 다운로드는 약 1.9 MB이며 원본 특징 파일은 약 5.1 MB, 라벨 파일은 약 39.7 KB로 표시된다. 위 UCI 원본에서 데이터를 얻고 변수 수·결측 분포·라벨 개수를 로드 후 다시 검사한다. 출처 동일.

[제한] 측정 특징의 익명성, 불균형, 결측 때문에 전처리·대표 센서·검출 기준의 시험에는 적합하지만 설비 이름, 웨이퍼별 전체 공정 경로, 실제 원인 설비, 유지보수 전후 쌍이 없다. SECOM 기반 설비 top-k 및 레버 효과 검증은 not found. 따라서 UCI의 yield classification 성능을 원인 위치 성능과 합산하지 않는다. [제안] AMS가 상태 정규화, 결측 허용, PCA 및 특징 처리에 실패하는지 별도 점수로 보고하며 설비 순위 지표를 억지로 만들지 않는다.

### 2.4. 다단계 연속 공정·생산라인 데이터와 인과 그래프

| 자산·저자/연도/발표처 | 공개 입수·규모·라이선스 | 가능한 검증 / 불가능한 검증 및 결함 |
|---|---|---|
| CIPCaD-Bench, G. Menegozzo, D. Dall'Alba, P. Fiorini, 2022 IEEE CASE 2124–2131 | https://github.com/giovanniMen/CPCaD-Bench ; https://doi.org/10.1109/CASE49997.2022.9926420 ; https://arxiv.org/abs/2208.01529 ; TEP와 실제 식품 공정의 2종 데이터·그래프. 전체 바이트/행 수 및 명시적인 저장소 라이선스 not found | 전문가 그래프 대비 발견된 간선, 시차·조건부 의존성 시험. 간선 F1은 원인 설비 Hit@k가 아니다. 실제 공정 정답 그래프도 전문가 표현에 의존. 권한 미확정 파일은 제품에 포함하지 않는다. |
| Bosch Production Line Performance, Bosch/Kaggle 2016 대회 | https://www.kaggle.com/c/bosch-production-line-performance/data ; https://www.kaggle.com/competitions/bosch-production-line-performance/rules ; Fraunhofer 카탈로그 https://www.bigdata-ai.fraunhofer.de/s/datasets/index.html 의 1,183,747개 부품, 약 14.3 GB 표기. Kaggle 로그인·대회 조건 확인. 재배포 가능 OSS 라이선스 not found | 부품 ID, 라인/스테이션 익명 특징, 날짜 특징, 희소한 경로의 특징 처리·결측·최종 불량 분류(MCC). 근본 원인 장비와 수리 효과 라벨 not found. 불량을 예측하는 스테이션이 원인 장비라는 가정 금지. |
| Multi-Stage Continuous-Flow Manufacturing Process, Liveline Technologies 2019 공개 데이터로 소개됨 | https://www.indatlas.com/datasets/multi-stage-continuous-flow-manufacturing-process/ ; https://github.com/jonathanwvd/awesome-industrial-datasets/blob/master/markdown/multi-stage_continuous-flow_manufacturing_process.md ; 이번 검색에서 제공자 원문/라이선스/정확한 파일 크기 not found | 2차 카탈로그상 3개 병렬 기계가 결합되고 이후 2개 직렬 기계로 흐르며 전후 15개 측정 위치를 갖는 단일 수시간 기록. 입수 후보일 뿐, 독립적인 고장 주입 정답과 설비 순위 결과는 not found. 직접 검증 전 채택하지 않는다. |

Bosch의 대회 지표 MCC는 이진 분류에서 다음과 같다. TP/TN/FP/FN은 각각 참양성/참음성/거짓양성/거짓음성 개수이다.

$$
\mathrm{MCC}=\frac{TP\,TN-FP\,FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}.
$$

분모가 0일 때의 처리는 평가 코드 규칙을 따른다. 이는 불균형 분류의 지표이며 위치 순위가 아니다. 대회 개요 https://www.kaggle.com/c/bosch-production-line-performance .

### 2.5. 반도체 고장·소모품: PHM 2018 ion mill 대회

PHM Society, 2018 Data Challenge; organizers Jack Bonatakis, Abbas Chokor, Nicholas Propes. 공식 자료:
https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2018-b/phm-data-challenge-6/
및 데이터 입구 https://data.phmsociety.org/

[확립] 반도체 이온 밀링 장비에서 냉각 유체 관련 이상(낮은 압력, 높은 압력, 누설)에 대한 예측 과제이다. 장비별 기록과 S1–S24로 명시한 열, 다섯 시험 예측 파일의 제출 형식을 설명한다. 실패 시점과 예측 시간 차이로 점수를 계산한다. 이는 이상 발생을 미리 알려 주는 예지보전 시험으로 이용할 수 있다. 원 공개 압축 파일의 실제 다운로드 완료, 전체 행 수/바이트, 코드 및 데이터의 재배포 라이선스는 not found. 공식 대회 문서를 따라 입수 경로 및 권리를 확인한 뒤 사용한다.

[제한] 장비 shutdown 시간과 고장의 실제 물리적 개시시간은 동일하지 않을 수 있으며 정비 후 비용·회복 길이 정답은 not found. 사용자는 plasma etch를 포함한 12단계를 갖지만 ion milling을 그대로 해당 플라즈마 물리 모델 검증 자료로 대체할 수 없다. [제안] 소비재 교체 가능 시점, 승인된 정비가 이미 존재하는 상태에서의 no-op 선택, 실패 모드별 남은 유효 조치 여부를 내부 사건 라벨과 분리해 점검한다.

## 3. 공개 순위 벤치마크와 실제 보고된 성능

### 3.1. RCAEval — 여러 의존성 시스템에서 비교하되 제조와 혼동하지 않는다

Luan Pham, H. Zhang, Ha, Salim, X. Zhang 등 (2025), RCAEval: A Benchmark for Root Cause Analysis of Microservice Systems, *Proceedings of the ACM Web Conference Companion 2025*. https://doi.org/10.1145/3701716.3715290 ; 공개 논문 https://arxiv.org/html/2412.17015 ; 코드 https://github.com/phamquiluan/RCAEval .

데이터: https://zenodo.org/records/14590730 ; Parquet 배포 https://huggingface.co/datasets/phamquiluan/RCAEval ; 코드 릴리스 https://github.com/phamquiluan/RCAEval/releases ; 보존 코드 v1.0.0 https://zenodo.org/records/15117188 .

[확립] 세 마이크로서비스 시스템에 걸친 735개 고장 사례, 11개 고장 종류의 평가 자료를 제공한다. 프로젝트 배포 문서의 원시 데이터는 약 38 GB, 변환된 Parquet는 약 3.4 GB로 기재된다. Zenodo의 별도 코드 아카이브는 약 3.4 MB다. 코드와 저자 배포 데이터의 MIT 표기와 각 포함 알고리즘의 개별 라이선스를 구분해야 한다. CIRCA의 BSD-3-Clause, BARO/RCD의 MIT, MicroCause의 Apache-2.0 등을 확인할 수 있지만 CausalRCA와 RUN의 독립 소스 라이선스는 not found. 저장소 전체 MIT를 이들 외부 저작물의 자동 허가로 해석하지 않는다. https://github.com/phamquiluan/RCAEval ; https://huggingface.co/datasets/phamquiluan/RCAEval ; https://zenodo.org/records/15117188

[확립] 저자 표 6의 RE2 Train Ticket 부분(서비스 수준, metric-only / multi-source, 여섯 고장 종류의 집계)에서 보고된 값은 다음과 같다. 전체 735 사례 통합값도 아니고 센서 수준 또는 설비 수준 값도 아니다.

| 순위 방법 | 입력 | AC@1 | AC@3 | Avg@5 |
|---|---|---:|---:|---:|
| BARO | metric | 0.67 | 0.82 | 0.80 |
| CausalRCA | metric | 0.22 | 0.47 | 0.43 |
| CIRCA | metric | 0.32 | 0.47 | 0.46 |
| RCD | metric | 0.09 | 0.13 | 0.13 |
| TraceRCA | trace | 0.66 | 0.79 | 0.77 |
| BARO | multi | 0.69 | 0.82 | 0.81 |
| RCD | multi | 0.10 | 0.64 | 0.54 |

출처: Pham 등, 표 6 RE2 Train Ticket, https://arxiv.org/html/2412.17015 . 동일 표에서 BARO metric의 CPU 고장 AC@1/3은 0.47/0.80, 디스크 고장은 1.00/1.00, 지연 고장은 0.47/0.67로 보고된다. 같은 방법도 고장 종류별 차이가 크다.

**대조 해석:** causRCA의 전체 변수 BARO MAP@3 0.09와 RCAEval의 BARO 서비스 AC@3 0.82는 서로 다른 단위·후보 수·지표·도메인이다. 어느 것이 우수하다는 교차 점수표로 사용하지 말고, 동일 입력에서 단순 편차가 약해지는 조건과 강해지는 조건의 대비로 사용한다. https://doi.org/10.1016/j.procir.2025.09.010 ; https://arxiv.org/html/2412.17015

**알려진 재현 결함:** 프로젝트 README/변경 기록의 2026년 9월 수정 안내에 따르면 라이브러리 버전 호환(예: scikit-network 0.32 이상, NetworkX 3 이상)과 관련된 실행 문제 및 조용히 입력 열 순서로 순위를 반환하는 fallback, RE1-OB의 일부(50 사례) 중복 time 열 등의 문제가 수정되었다. 논문 시점 버전과 수정된 버전을 구분하고, 실행 실패를 정상 점수로 세지 않아야 한다. 최신 코드를 재실행한 동일 표의 성능값은 이번 조사에서 not found. 출처: https://github.com/phamquiluan/RCAEval ; https://github.com/phamquiluan/RCAEval/releases

[제안] 입수 순서는 작은 Parquet 부분집합, 저자 버전 고정, 원 논문 평가 스크립트 확인, 수정판과의 차이 검증이다. 원인 서비스가 디렉터리 이름에 들어 있는 구조와 주입시각 메타데이터가 있다는 점에 유의한다. 랭커에는 무작위 사건 ID와 시간 제한된 신호만 넘기고 평가기는 별도 파일로 정답을 읽는다. 열 순서를 무작위로 섞는 시험을 반드시 추가한다. 랭커 오류율, 빈 순위 비율, fallback 비율을 성능과 함께 제출한다.

### 3.2. PyRCA — 알려진 그래프와 추정 그래프의 차이를 시험할 코드

Liu 등 (2023), PyRCA: A Library for Root Cause Analysis, arXiv preprint, https://arxiv.org/abs/2306.11417 . 공식 저장소 https://github.com/salesforce/PyRCA ; BSD-3-Clause 표기, https://github.com/salesforce/PyRCA/blob/main/README.md .

입수: clone 또는 공식 설치 문서에 따르고 다음 노트북에서 모의 데이터 생성 및 분석을 재현한다.
https://github.com/salesforce/PyRCA/blob/main/examples/DataGeneration.ipynb
https://github.com/salesforce/PyRCA/blob/main/examples/Root%20Cause%20Analysis.ipynb

[확립] 공개 논문의 합성 시험에는 RCD 및 여러 그래프·통계 기반 순위 방법을 비교하는 결과가 있다. 보고된 예시 Recall@1/3/5는 Local RCD 0.44/0.70/0.70, RCD 0.28/0.29/0.30, hypothesis testing(정답 그래프) 1.00/1.00/1.00, hypothesis testing(PC 추정 그래프) 0.95/1.00/1.00, ADJ-PC 0.77/0.92/0.92다. 저자 벤치마크의 합성 그래프·라벨·정규화 규약에서 나온 값이며 실제 장비 복구율은 아니다. https://arxiv.org/abs/2306.11417

[제한] 설치 의존성의 scikit-learn >=0.24,<1.2 등 기존 버전 요구가 명시되므로 환경을 분리해 고정한다. 전체 데이터 바이트, 독립적인 외부 제조 설비 검증 top-k, 경제성 검증은 not found. 출처: https://github.com/salesforce/PyRCA/blob/main/setup.py . [제안] 물리 그래프 사용/미사용, 정답 그래프/일부 간선 삭제·방향 오류, 다중 고장, 센서 결측에 대한 민감도 회귀시험을 만드는 코드 참고 대상으로 사용한다.

### 3.3. 지표 계약 — 외부 표와 내부 표의 단위를 명시

[제안] 사건 $e$에서 정답 설비 집합 $G_e$, 중복 없는 순위 리스트 $R_e$, 평가 가능한 사건 수 $N$, 후보 설비 수 $m_e$로 정한다. 사건 단위 Hit 및 정답 회수율은 다음과 같다.

$$
\mathrm{Hit@k}=\frac1N\sum_{e=1}^N\mathbf1\{G_e\cap R_e[1:k]\ne\varnothing\},
\qquad
\mathrm{Recall@k}=\frac1N\sum_e\frac{|G_e\cap R_e[1:k]|}{|G_e|}.
$$

RCAEval의 AC는 정답을 맞힌 수를 $\min(k,|G_e|)$로 나눈 뒤 사건 평균을 내는 방식이며 Avg@k는 AC@1부터 AC@k까지 평균한다. 단일 정답에서는 AC@k와 Hit@k가 일치한다. 출처: https://arxiv.org/html/2412.17015 .

AMS 자체 MAP@k의 명시적 정의 예는 다음과 같다(외부 논문이 다른 분모를 택하면 원본 규약을 별도로 기록).

$$
P_e(j)=\frac{|G_e\cap R_e[1:j]|}{j},
\quad
AP_e@k=\frac{\sum_{j=1}^k P_e(j)\mathbf1\{R_e[j]\in G_e\}}{\min(k,|G_e|)},
\quad MAP@k=\frac1N\sum_e AP_e@k.
$$

후보 수가 $k$ 미만이면 리스트를 실제 길이까지만 평가하고, 미반환 정답은 0으로 취급한다. MRR은 첫 정답 순위 $r_e$의 역수 평균(순위 없음 0)이다. 정답 없는 사건은 별도 no-fault/no-feasible-action 탐지 지표에 포함하고 위 분모에서 임의로 제외하지 말고 제외 이유와 수를 기록한다. 무작위 순위의 단일 정답 Hit 기대값은 $\min(k,m_e)/m_e$이며, 여러 정답이라면

$$
1-\frac{\binom{m_e-|G_e|}{\min(k,m_e)}}{\binom{m_e}{\min(k,m_e)}}.
$$

이는 균등한 무복원 추출의 조합론적 기준선이다. 후보군이 좁아져 얻는 개선과 순위의 개선을 구별할 수 있다. 실제 적응형 후보군 $P_e$에 대해 후보 포함률, 평균/분위수 후보 수, 포함된 사건에 한한 재순위 성능, 전체 사건의 실패를 모두 기록한다. 보고용 Hit@1,3,5는 고정하더라도 실제 추천 수는 하드코딩하지 않는다.

| 벤치마크 | 공개된 정답 | 실제 비교 가능한 위치 지표 |
|---|---|---|
| TEP | 고장/교란 시나리오 | 일관된 설비 Hit@k: not found |
| SECOM | 최종 합불 | 설비 Hit@k: not found |
| Bosch | 부품 최종 합불 | 설비 Hit@k: not found |
| CIPCaD-Bench | 전문가 그래프 | 설비 Hit@k: not found; 간선 평가 가능 |
| causRCA | 원인 변수/진단 종류 | MAP@3 등, 3.1과 합산 금지 |
| RCAEval | 서비스 및 세분 원인 | AC@1/3/5 등 |
| PyRCA | 생성 그래프와 모의 원인 | 저자 Recall@k |
| TAKT | 내부 주입 설비 및 효과 | 고정된 설비 Hit@k 계약을 자체 생성 |

각 출처는 2~3절의 원본 데이터 및 논문 URL을 따른다.

## 4. 전파·시차 보정 랭커를 재현하는 최소 공개 구성

### 4.1. Stream-of-variation(SoV) 및 다단계 모니터링

기존 이론 조사의 기본 근거 Ding, Ceglarek, Shi (2002), *Journal of Manufacturing Science and Engineering* 124(2), 313–322, https://doi.org/10.1115/1.1445155 . 원 논문의 완전한 다단계 고장 데이터·동일 실행 코드·설비 Hit@k 제공 재현 패키지는 이번 검색에서 not found. 대신 공개 제조 그래프 causRCA/CIPCaD와 다음 최소 생성 모델을 함께 쓴다.

[제안] 공정 단계 $j$, 물리 단위가 정의된 잠재 품질 상태 $x_j$, 단계에서 새로 유입되는 교란 $u_j$, 전파 행렬 $A_j$, 교란 입력 행렬 $B_j$, 측정 행렬 $C_j$, 잡음 $w_j,v_j$:

$$
x_j=A_jx_{j-1}+B_ju_j+w_j,\quad y_j=C_jx_j+v_j.
$$

단계 $i$에 주입한 단위 교란이 단계 $j$에 미치는 정적 선형 서명은 $j\ge i$일 때

$$
D_{ji}=C_j A_j A_{j-1}\cdots A_{i+1} B_i
$$

이다($j=i$이면 $C_iB_i$). 단위가 서로 다르면 측정 오차 공분산으로 whitening한다. 동적 서명 $D_i(\tau)$는 물류·물리 지연을 포함하도록 별도로 만든다. 이를 이용한 시험 랭커는

$$
S_i=\|W r\|^2-\min_f\|W(r-D_if)\|^2,\qquad W^\top W=\Sigma^{-1}
$$

처럼 해당 설비 교란을 복원했을 때 전체 잔차가 줄어드는 정도로 구성할 수 있다. $r$은 상태·레시피 조건부 기준 대비 잔차 벡터, $\Sigma$는 정상 잔차 공분산, $f$는 추정 교란 크기다. 이 수식은 제안한 비교 구현이지 TAKT의 기존 수식이나 공개 정확도 결과가 아니다.

예를 들어 단계 1에서 단위 교란이 생기고 단계 2의 전달 이득이 3이면, 잡음 없는 측정 1과 3에서 절대편차 순위는 단계 2를 선택한다. 그러나 단계 2의 혁신량 $e_2=y_2-3y_1$은 0이다. 이 간단한 단위 시험은 큰 downstream 편차가 원인임을 보장하지 않는다는 대수적 반례다. 동일 서명을 가진 두 설비는 센서만으로 식별 불가능하므로 공동 후보나 추가 검사를 허용한다.

[제안] 생성 데이터로 12단계, 선형/비선형 증폭, 마찰·센서 오차, 운전 상태 전환, 숨은 공통 원인, 되먹임, 시차 뒤집힘, 센서 누락, 다중 고장을 독립 실험 인자로 한다. 각 사건에 정답 설비와 정답 전파 경로를 저장하되 입력에서는 차단한다. 무잡음 단일 고장부터 회귀시험을 만들고 실제 causRCA 및 CIPCaD 자료로 순위 방향을 확인한다. 이 두 공개 자료의 입수와 한계는 https://github.com/causalgraph/causRCA 및 https://github.com/giovanniMen/CPCaD-Bench 를 따른다.

### 4.2. Contribution plot과 reconstruction-based contribution(RBC)

Alcala, Qin (2009), Reconstruction-based contribution for process monitoring, *Automatica* 45(7), 1593–1600, https://doi.org/10.1016/j.automatica.2009.02.027 . 원 논문의 공식 전체 재현 코드와 데이터 세트는 not found. 따라서 아래 수학적 계약을 직접 구현해 같은 데이터·정규화·후보 목록으로 비교한다.

정상 학습으로 얻은 PCA 적재 행렬 $P$, 고유값 대각행렬 $\Lambda$, 표준화 신호 $z$에서 $T^2=z^\top P\Lambda^{-1}P^\top z$, $\mathrm{SPE}=z^\top(I-PP^\top)z$이다. $M$은 두 지표에 해당하는 양의 준정부호 행렬이다.

$$
J(z)=z^\top Mz,\qquad CP_i=z_i(Mz)_i.
$$

이 signed contribution 정의에서는 $\sum_i CP_i=J$이다. 절댓값 등 다른 CP 변형을 사용하면 별도 방법명으로 둔다. 설비 $i$에 해당하는 변수 블록의 선택 행렬 $D_i$로 재구성하면

$$
\mathrm{RBC}_i=J(z)-\min_f J(z-D_if)
=(D_i^\top Mz)^\top (D_i^\top MD_i)^+ (D_i^\top Mz).
$$

$+$는 Moore–Penrose 의사역행렬이다. 단일 방향에서 분모 $d_i^\top Md_i$가 양수일 때 $(d_i^\top Mz)^2/(d_i^\top Md_i)$로 단순화된다. 영공간 방향은 복원 효과가 0이며 이를 별도 기록한다. 단일 센서 고장 보장 조건을 물리 설비 블록에 확대 해석하지 않는다. 블록 크기에 따라 개선량이 커질 수 있으므로 정상 블록별 분포나 크기를 고려한 점수 보정도 비교한다. 원 논문의 RBC 근거와 위 블록 선형대수 확장은 구별한다.

[제안] 공통 시험군은 raw z, robust z(MAD 기반; MAD=0은 별도 처리), CP, RBC, stage innovation, 전파 서명 복원이다. SECOM에서는 검출·변수 처리까지만, causRCA에서는 원인 변수 순위, TAKT에서는 설비 순위를 측정한다. https://archive.ics.uci.edu/dataset/179/secom ; https://doi.org/10.5281/zenodo.15876410

### 4.3. Granger·Transfer Entropy·PCMCI 도구

| 도구 | 입수/라이선스/출판 | 가능한 시험과 한계 |
|---|---|---|
| Tigramite | https://github.com/jakobrunge/tigramite ; GPLv3+ 표기, 전체 설치 크기 not found. Runge 등, 2019 *Science Advances* 5, eaau4996, https://doi.org/10.1126/sciadv.aau4996 | PCMCI 및 관련 조건부 독립 검정, lag 발견, 생성 시계열/알려진 그래프 비교. 숨은 공통 원인, 잘못된 샘플 간격, 비정상성·발행 시각 오차 문제를 그대로 해결하지 않음. |
| JIDT | https://github.com/jlizier/jidt ; GPLv3+ 표기, Java 및 예제. Lizier, 2014 *Frontiers in Robotics and AI*, https://doi.org/10.3389/frobt.2014.00011 ; 설치 전체 크기 not found | Gaussian 및 비모수 정보량 계산기, TE/조건부 TE. 추정기·표본 수·임베딩·지연에 민감, 물리적 개입 효과의 정답 아님. |
| causRCA 평가 코드 | https://github.com/causalgraph/causRCA ; Apache-2.0, 데이터 3.6 MB 별도 | 전문가 그래프와 여러 발견 그래프 비교, 그래프 F1/원인 MAP의 분리. 발행 시각 및 CNC 단일 기계 제한. |

Granger 예측 의존성의 분산 비와 TE의 조건부 상호정보량을 사용한다. $X_{t-1}^{(l)}$과 $Y_{t-1}^{(k)}$는 각각 길이 $l,k$의 과거 벡터, $Z^-$는 공통 원인 또는 다른 변수들의 과거다.

$$
GC_{X\to Y|Z}=\log\frac{\mathrm{Var}(\epsilon_{\rm restricted})}{\mathrm{Var}(\epsilon_{\rm full})},
\quad
TE_{X\to Y|Z}=I(Y_t;X_{t-1}^{(l)}\mid Y_{t-1}^{(k)},Z^-).
$$

Granger (1969), *Econometrica* 37(3), 424–438, https://doi.org/10.2307/1912791 ; Schreiber (2000), *Physical Review Letters* 85, 461–464, https://doi.org/10.1103/PhysRevLett.85.461 ; JIDT 구현·문서는 위 URL. 두 수량은 통계 의존성이고, 정보량 로그 밑이 자연로그면 nats, 2면 bits다. 실제 개입과 일치한다는 주장은 가정과 독립적 시험을 요구한다.

[제안] TAKT에서 센서의 sampling interval과 물리적 lot 도착 시간을 구별한다. 물리 그래프에는 물질 경로 외에도 공용 유틸리티와 명시적 제어 피드백을 넣는다. 과거 지연 최대값을 설비 간 수송/체류 시간과 샘플 간격으로 정의하고, 탐색 범위 변경 시 별도 시험으로 기록한다. causRCA의 타임스탬프 한계 때문에 발생 시각·수집 시각을 별도 저장하는 실험을 추가한다. 인과 발견은 오프라인에서 적합하고 온라인에서는 정해진 그래프·시차 특징을 계산하는 방식을 먼저 시험한다. 재배포 제품에서 GPL 코드의 결합 조건을 검토하고, 외부 회귀시험 및 제품 자체 구현과 분리한다.

## 5. 순위 결합의 공개 구현과 소규모 벤치마크 통제

| 자산 | 입수·라이선스·규모 | 용도와 한계 |
|---|---|---|
| Reciprocal Rank Fusion | Cormack, Clarke, Büttcher (2009), SIGIR, https://doi.org/10.1145/1571941.1572114 ; 원 공식 재현 패키지 규모/라이선스 not found | 짧은 수식 자체 구현. 입력 랭커가 같은 센서의 중복 신호이면 독립 증거가 늘어났다고 볼 수 없다. |
| RobustRankAggreg | Kolde, Laur, Adler, Vilo (2012), *Bioinformatics* 28(4), https://doi.org/10.1093/bioinformatics/btr709 ; https://CRAN.R-project.org/package=RobustRankAggreg ; https://github.com/cran/RobustRankAggreg/blob/master/DESCRIPTION ; GPL-2 표기, 크기 not found | 순위 일관성의 통계적 평가. 랭커 독립성 가정 위반 시 유의확률 과신 금지. |
| XGBoost learning-to-rank | Chen, Guestrin (2016), KDD, https://arxiv.org/abs/1603.02754 ; Apache-2.0 https://github.com/dmlc/xgboost/blob/master/LICENSE ; https://xgboost.readthedocs.io/en/stable/tutorials/learning_to_rank.html ; 설치 크기 not found | qid별 그룹 순위 학습; 사건 안에서 후보 비교 가능. 학습 자료가 62개 순간뿐인 상황에서 복잡한 트리가 과적합할 수 있어 후순위. |

RRF 비교 구현은

$$
s_i=\sum_{r=1}^M \frac{w_r}{c+\operatorname{rank}_r(i)}
$$

이다. 최초 비교는 동일 가중치, $c=60$(원 논문 값), 결측 순위 처리 고정으로 한다. 가중 RRF는 별도의 팔이다. 값에 대한 사후 최적화는 평가 집합에서 하지 않는다. 원 논문 https://doi.org/10.1145/1571941.1572114 .

[제안] 이후 데이터가 충분하다면 사건 안의 정답/오답 설비 쌍 $(i^+,i^-)$에 대해 단순 선형 점수 $s$의 정규화 pairwise loss

$$
\mathcal L(w)=\sum_{e}\sum_{(i^+,i^-)}\log(1+\exp[-(s_{i^+}-s_{i^-})])+\lambda\|w\|_2^2
$$

를 먼저 시험한다. 후보가 많은 사건이 학습을 지배하지 않도록 사건별 쌍 수를 통제한다. 위 식은 구현 선택이며 XGBoost의 전체 LambdaMART 목적함수와 동일하다고 주장하지 않는다. 그룹별 ranking에 대한 구현 근거 https://xgboost.readthedocs.io/en/stable/tutorials/learning_to_rank.html .

**실험 절차:**

1. 동일 사건의 모든 시드·센서 창을 한 그룹으로 묶는다. 다른 사건이라도 동일 주입 스크립트/설비/고장 가족이 단순 복제인 경우 상위 그룹으로 묶는다. 그룹을 재사용하는 임의 행 분할은 금지한다.
2. 내부 outer holdout은 고장 가족 또는 설비/판 그룹 단위로 구성한다. inner 그룹만 사용해 PCA, 지연, RRF 가중치, 후보 종료 조건, 보정 확률 및 surrogate를 적합한다. 공개 데이터와 내부 데이터를 합산해 하나의 정확도 숫자로 표시하지 않는다.
3. 고정 편차, 각 단일 랭커, RRF, 규제 선형 랭커, 충분한 독립 그룹 확보 후 LTR을 동일 사건·후보·시간 컷으로 비교한다. ranker 하나씩 제거한 ablation을 포함한다.
4. 현재 켜진 AMS를 봉인된 기준으로 두고 짝지어진 사건별 Hit 차이를 보고한다. 그룹 bootstrap 또는 그룹 수준 순열을 적용하며 독립 사건 수를 명시한다. 표본이 작아 구간이 넓어도 감추지 않는다.
5. 고정 보고용 k와 실제 적응형 후보 풀을 분리한다. 후보 추가 가치가 소진되거나 평가 예산이 부족한 순간에 확장 종료한다. 점수 자체를 확률로 읽지 않고 독립 그룹에서 보정하고 검증한다.

중첩 검증 근거: Varma, Simon (2006), *BMC Bioinformatics* 7:91, https://doi.org/10.1186/1471-2105-7-91 ; Cawley, Talbot (2010), *JMLR* 11, 2079–2107, https://jmlr.org/papers/v11/cawley10a.html . 위 실험 설계의 세부 그룹·종료 규칙은 TAKT 제안이다. 외부 공개 제조 데이터에서 RRF/LambdaMART를 해당 12단계 설비 후보군에 적용한 비교 수치, 그룹 수를 통제한 개선 보장: not found.

## 6. 비싼 레버 시뮬레이션 전의 저가 평가 — 재현 가능한 도구

### 6.1. 공개 자원 표

| 이름 / 논문 | 입수·라이선스·크기 | 검증 가능한 것 | 한계·결함 |
|---|---|---|---|
| HPOBench, Eggensperger, Müller, Mallik, Feurer, Sass, Klein, Awad, Lindauer, Hutter (2021), NeurIPS Datasets and Benchmarks | https://arxiv.org/abs/2109.06716 ; https://github.com/automl/HPOBench ; Apache-2.0 코드, 12개 벤치마크 가족, 100개 초과 multi-fidelity 문제. 컨테이너 총 바이트 not found. | 동일 비용-충실도 함수에서 할당·조기 종료·최적화 regret 비교. | 컨테이너/의존성 버전과 일부 인스턴스 메타데이터·이미지 접근 문제가 README에 안내된다. 문제별 라이선스 확인. 시뮬레이터 물리 효과의 측정 아님. |
| YAHPO Gym, Pfisterer, Schneider, Moosbauer, Binder, Bischl (2022), AutoML, PMLR 188 | https://proceedings.mlr.press/v188/pfisterer22a.html ; https://github.com/slds-lmu/yahpo_gym ; 별도 데이터 https://github.com/slds-lmu/yahpo_data (Apache-2.0 데이터, https://github.com/slds-lmu/yahpo_data/blob/main/LICENSE). 14개 시나리오, 700개 초과 문제, ONNX surrogate. 코드 저장소의 명확한 라이선스는 이번 검색에서 not found. | 비용이 싼 함수에서 대규모 탐색 정책 비교, 불연속/다목적 설정. | surrogate 자체의 오차와 성능 순위 왜곡 가능. 저자가 표시한 일부 실험적 기능 검토 필요. 원 레버 물리·경제 효과 미포함. 전체 바이트 not found. |
| SimOpt, David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), *INFORMS Journal on Computing* 35(2), 495–508 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt ; MIT 코드 https://github.com/simopt-admin/simopt/blob/master/LICENSE ; 논문 재현 https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 ; Python 패키지 simoptlib. 전체 문제 수/크기 not found. | 확률적 시뮬레이션 문제·솔버, CRN, 독립 macroreplication, bootstrap, 유한 예산 성능 곡선. | 기본 문제와 TAKT는 상이함. 현 버전 내장 OCBA 구현의 확인은 not found. 직접 어댑터 또는 별도 구현 필요. |
| BoTorch, Balandat, Karrer, Jiang, Daulton, Letham, Wilson, Bakshy (2020), NeurIPS | https://arxiv.org/abs/1910.06403 ; https://github.com/meta-pytorch/botorch ; MIT https://github.com/meta-pytorch/botorch/blob/main/LICENSE ; 크기 not found | GP 기반 대리모델·비용 고려 acquisition·다중 충실도. 공식 예제 https://botorch.org/docs/tutorials/cost_aware_bayesian_optimization ; https://botorch.org/docs/next/tutorials/multi_fidelity_bo | 예제 augmented Hartmann 함수와 모의 비용은 제조 데이터 아님. 매번 GP 적합 및 acquisition 최적화의 벽시계 비용을 포함해야 함. |
| Optuna, Akiba, Sano, Yanase, Ohta, Koyama (2019), KDD | https://doi.org/10.1145/3292500.3330701 ; https://github.com/optuna/optuna (MIT), 예제 https://github.com/optuna/optuna/blob/master/tutorial/10_key_features/003_efficient_optimization_algorithms.py ; 설치 크기 not found | 중간 결과 보고, pruning, successive halving/Hyperband 구현, 작업 이력. | 단계별 관측 가능해야 한다. 일반 pruning 기능의 단일 목적 제약 등 버전별 API 확인. 실제 취소 시 시뮬레이터 부작용·상태 격리 시험 필요. |
| HpBandSter/BOHB, Falkner, Klein, Hutter (2018), ICML | https://proceedings.mlr.press/v80/falkner18a.html ; https://github.com/automl/HpBandSter (BSD-3-Clause); 규모 not found | Bayesian 모델과 Hyperband 스케줄 조합을 비교할 재현 코드. | 유지보수 상태가 오래되었다는 README 안내를 고려; 신규 제품 의존보다 보존 버전 외부 비교용. |
| irace, López-Ibáñez, Dubois-Lacoste, Pérez Cáceres, Stützle, Birattari (2016), *Operations Research Perspectives* 3 | https://doi.org/10.1016/j.orp.2016.09.002 ; https://cran.r-project.org/web/packages/irace/index.html ; GPL (>=2), 크기 not found | 반복 인스턴스 기반 racing, 오프라인 정책·파라미터 설정. | 한 번 79초인 불가분 호출을 단축하지 않는다. 온라인 실시간 보장·경제 판정과 별개. |

위 URL은 설치와 출판 근거다. 실제 다운로드, 저장소 커밋 pin, 전체 실행 검증, GPU/CPU 환경 측정은 이번 문헌 조사에서 수행하지 않았다.

### 6.2. 보고된 절약의 정확한 의미

| 연구 | 저자 보고 절약 | 우리에게 전이 가능한 사실과 불가능한 수치 |
|---|---|---|
| Kevin Jamieson, Ameet Talwalkar (2016), AISTATS, PMLR 51, 240–248, https://proceedings.mlr.press/v51/jamieson16.html | 균등 자원 배분보다 비슷한 시험 정확도에 대략 한 자릿수 배를 넘어서는 규모의 시간 단축(원 논문 실험의 order of magnitude) | 작은 자원으로 비교 가능한 중간 점수가 필요. TAKT 절약률 not found. |
| Lisha Li, Kevin Jamieson, Giulia DeSalvo, Afshin Rostamizadeh, Ameet Talwalkar (2018), *JMLR* 18(185), https://jmlr.org/papers/v18/16-558.html | 일부 학습 과제에서 한 자릿수 배를 넘어 한 자릿수~수십 배의 개선, 논문 초록은 여러 과제에서 10배 초과 가능성을 보고. 기존 F01이 인용한 실험별 약 6~70배는 문맥 의존 수치. | 계산 자원을 점진적으로 부여할 수 있는 학습 과제. 79초짜리 시뮬레이터 전이 금지. |
| Chun-Hung Chen, Jianwu Lin, Enver Yücesan, Stephen E. Chick (2000), *Discrete Event Dynamic Systems* 10, 251–270, https://doi.org/10.1023/A:1008349927281 | 기존 F01에서 확인한 저자 사례: 10개 설계/PCS 99%에서 약 75% 시뮬레이션 비용 감소, 210개 buffer allocation 예제 약 23배. 원문 https://citeseerx.ist.psu.edu/document?doi=89d5670c7fc763402f65cb6f8aac77486785cccd&repid=rep1&type=pdf | 확률적 반복 배분의 비용 절감 사례. 단일 고정 길이 실행의 벽시계 단축 보장 아님. |
| Wu, Toscano-Palmerin, Frazier, Wilson (2020), UAI 2019 proceedings PMLR 115, https://proceedings.mlr.press/v115/wu20a.html | trace-aware multi-fidelity BO의 계산 효율 비교. TAKT와 같은 조건의 절대 초/배수 not found. | 중간 충실도와 실제 비용을 동시에 모형화하는 아이디어. |

여기서 앞의 고전 연구들은 기존 일반 조사에서 다루었으므로 수치의 문맥만 연결했다. 이번에 추가한 HPOBench/YAHPO/SimOpt 공개 시험을 사용하여 우리 예산 정책을 자체 재현할 수 있다는 것이 핵심이다. 원 논문과 구현 문서의 링크를 함께 유지하고, 공개 과제의 실행 시간을 실제 TAKT 초로 환산하지 않는다.

### 6.3. 레버 효과 대리모델의 학습 정답

[제안] 의사결정 상태 $s$, 실행 가능한 레버 $a$, 무조치 $a_0$, 공통 시드 $\xi$, 고충실도 $H$에서

$$
Y_{s,a,\xi}^{H}=L_H(s,a_0,\xi)-L_H(s,a,\xi),\qquad
Z_{s,a,\xi}^{H}=\mathbf1\{\text{물리적 고장이 실제로 해소됨}\}.
$$

$L$은 내부 판정 계약에서 정한 원가 단위의 손실이며 에너지·정비·생산 비용을 이미 포함한다면 acquisition에서 다시 빼지 않는다. $Z$는 신호가 정상화된 것만이 아니라 해당 물리 고장의 해소를 평가기로 확인한 라벨이다. 자연 종료 고장은 같은 시점의 무조치 분기를 통해 감소 시간을 확인한다. 모델 입력에 주입 정답 또는 미래 시계열은 없다. 저충실도 $\ell$에서는 $Y^\ell,Z^\ell$을 따로 저장하고, 시간 $c(s,a,\ell)$은 실제 벽시계 초로 기록한다.

예시 다중충실도 보정식은

$$
Y^{H}(s,a)=\rho Y^{\ell}(s,a)+\delta(s,a)+\epsilon
$$

이며 $\rho,\delta$는 짝지어진 학습 샘플에서 적합한다. $\delta$는 체계적 fidelity 차이, $\epsilon$은 잔차다. Kennedy, O'Hagan (2000), *Biometrika* 87(1), 1–13, https://doi.org/10.1093/biomet/87.1.1 ; 실제 비용 고려 구현 https://botorch.org/docs/tutorials/cost_aware_bayesian_optimization .

비용 인식 EI의 간단한 형태:

$$
EI(a)=E[(Y(a)-Y_{\rm best})_+],\quad A(a)=EI(a)/\widehat c(a)^\alpha,\quad \alpha\ge0.
$$

이는 하나의 acquisition 예이며, 실행 안전성이나 경제적 계약은 별도의 하드 제약이다. 분류 모델의 $\hat P(Z=1)$과 회귀 $\hat Y$를 별도 보정하고, 물리·경제 동시 만족 확률은 실제 짝라벨에서 추정한다. 두 확률을 독립으로 가정해 단순 곱하지 않는다.

**surrogate 채택의 검증:** 고충실도 정답으로 비교한 Spearman 순위 상관, pairwise ordering accuracy, best-action pool recall, 경제 제약 위반 후보를 통과시킨 비율, 예측 구간 coverage, 실제 regret를 그룹별로 제출한다. 저충실도의 평균오차가 작은 것만으로 최고의 후보를 남긴다는 보장은 없다. 비용과 충실도를 고정하지 않고 horizon/seed/detail을 늘릴 때 후보 순위가 뒤집히는 사건을 조사한다. 최종 승인 근거로 사용할 수 있는 fidelity 단계는 내부 판정 계약으로 정한다. 공개 벤치마크에 TAKT 레버 효과 쌍이 없으므로 예측 성능 수치는 not found.

### 6.4. Successive halving, racing, OCBA의 재현 계약

Successive halving에서 시작 후보 수 $n_0$, 리소스 $r_0$, 탈락 배율 $\eta>1$이면

$$
n_j=\lceil n_0/\eta^j\rceil,\qquad r_j=r_0\eta^j.
$$

$ r_j$가 누적 자원이고 상태 재개가 정확할 경우 총 추가 비용은 $\sum_j n_j[c(r_j)-c(r_{j-1})]$ ($r_{-1}=0$)이다. 재실행할 때는 $\sum_j n_j c(r_j)$에 가까워진다. 가용 후보·최대 자원에 따라 마지막 round에서 절단한다. 이 차이는 TAKT snapshot 재개 여부를 시험해야 한다는 점을 직접 보여 준다. 원 알고리즘 https://proceedings.mlr.press/v51/jamieson16.html ; https://jmlr.org/papers/v18/16-558.html . Racing은 동일 인스턴스에서 관측된 차이를 누적하며 후보를 제거한다. 구현 출처 https://cran.r-project.org/web/packages/irace/index.html .

확률적 반복에서 최대화 목표, 현재 최선 $b$, 평균 추정 $\hat\mu_i$, 표준편차 $\hat\sigma_i$, 차이 $\delta_{bi}=\hat\mu_b-\hat\mu_i>0$일 때 고전 OCBA의 근사 할당:

$$
\frac{N_i}{N_j}=\frac{(\hat\sigma_i/\delta_{bi})^2}{(\hat\sigma_j/\delta_{bj})^2},
\quad i,j\ne b;\qquad
N_b=\hat\sigma_b\sqrt{\sum_{i\ne b}N_i^2/\hat\sigma_i^2}.
$$

Chen 등 (2000), https://doi.org/10.1023/A:1008349927281 . 독립 표본·같은 단위 비용 등 고전 가정의 식이다. 동일 시드 CRN을 쓰면 $\operatorname{Var}(Y_i-Y_b)=\sigma_i^2+\sigma_b^2-2\operatorname{Cov}(Y_i,Y_b)$가 되므로 독립 OCBA 식을 최적이라 주장하지 않는다. 비용이 다르거나 $\delta=0$ 또는 분산 추정 불가일 때 초기 균등 최소 반복 및 별도 비용 제약을 적용한다. SimOpt의 CRN 스트림·매크로 반복 구현은 이러한 비교의 실험 바탕이다. https://doi.org/10.1287/ijoc.2023.1273 ; https://simopt.readthedocs.io/en/latest/

[제안] 공개 HPOBench/YAHPO에서 우선 uniform, random, halving, racing, 비용 인식 탐색을 같은 인스턴스·동일 비용 한도에 비교한다. SimOpt로 stochastic objective와 CRN/독립 반복을 분리해 OCBA, 균등 배분, paired racing의 PCS와 regret를 확인한다. 그 뒤 TAKT에 연결하되 실제 고충실도 호출 시간과 재개 비용이 독립적 목표임을 기록한다. 비교 지표:

$$
PCS=\frac1E\sum_e\mathbf1\{\hat a_e\in A_e^*\},\quad
\mathrm{Regret}_e=Y_H(s_e,a_e^*)-Y_H(s_e,\hat a_e),
$$

여기서 $A_e^*$는 오프라인의 공통 시드·계약에 따라 판정된 최고 허용 후보 집합이다. 정확한 최적 후보를 전수 평가하지 못하면 best-known이라고 라벨링하고 PCS를 확정하지 않는다. 동점 허용폭을 사전에 등록한다. 후보 모두 실패하면 no-op과 비교한다. 원래 AMS가 단일 평가만 하는 기준과 같은 시간 제한·동일 입력을 사용한다.

## 7. 검사와 수리를 섞는 순차 진단의 공개 실험 재료

| 자산 / 출처 | 규모·라이선스·입수 | 검증 가능 / 결함 |
|---|---|---|
| NASA ADAPT Dataset, Scott Poll/NASA 공개 기록(2010) | https://data.nasa.gov/dataset/adapt-dataset ; 약 128 센서, 2 Hz, 전형적인 약 5분 기록, 실제/소프트웨어 주입, 실험 로그. 파일 총량 및 데이터 라이선스 명시 not found. 공식 링크를 통해 데이터와 로그를 확보. | 알려진 고장 주입에 대한 전기 계통 진단·관측 시점·진단 그래프. 반도체 설비 수리비와 대안별 물리 복구 정답 없음. 오래된 접근 링크는 확인 필요. |
| DXC09, First International Diagnosis Competition, NASA/PHM(2009) | https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 ; 12개 알고리즘, 3개 track. 프레임워크 https://data.nasa.gov/dataset/dxc09-framework (LGPL 안내; 파일 총량 not found) | 공통 주입 조건에서 진단의 정확도·시점·프레임워크 연계 비교. 진단 대회 점수가 최적 수리 정책의 증거는 아니다. |
| DXC10 industrial track(2010) | https://data.nasa.gov/dataset/dxc10-industrial-track-competition-data ; 3개 아카이브, DP1 개정판 포함. 바이트/데이터 라이선스 not found. | 이전 경쟁 결과와 데이터 판의 차이, 독립 시험 및 오류 처리. 실제 레버 비용·수리 후 쌍 not found. |
| NASA 진단 평가 프레임워크 | https://data.nasa.gov/dataset/a-framework-for-systematic-benchmarking-of-monitoring-and-diagnostic-systems ; 13개 평가 지표 및 고장 카탈로그 설명. 전체 크기/라이선스 not found. | 평가 단위와 알람·진단 시각 정의에 참고. 수리 계획 최적화 전용 아님. |
| POMDP examples: Tiger, bulkhead 등 | https://pomdp.org/examples/ ; Cassandra, Kaelbling, Littman (1994) AAAI 등 고전 예제. Tiger의 숨은 두 상태·관측/행동 및 보상 모델, 비파괴 검사 계열 예제. 파일 개수/전체 크기/개별 라이선스 not found. | 검사 가치와 행동 정책의 정확한 소규모 수치 검증. 실제 장비 수리 확률·안전성 및 비용을 공급하지 않음. |

[제한] 무료 열람/다운로드 가능성을 법적 재배포 허가로 해석하지 않는다. NASA 목록에서 링크된 파일의 현재 다운로드 성공 여부는 not found. 실제 순차 테스트와 수리를 모두 기록하고 비용·행동 성공 여부까지 제공하는 공개 반도체 벤치마크는 not found.

### 7.1. 재현할 수리·검사 결정식

Heckerman, Breese, Rommelse (1995), Decision-Theoretic Troubleshooting, *Communications of the ACM* 38(3), 49–57, https://doi.org/10.1145/203330.203341 ; Breese, Heckerman (1996), *UAI*, https://www.microsoft.com/en-us/research/wp-content/uploads/1996/03/Decision-Theoretic-Troubleshooting-A-Framework-for-Repair-and-Experiment.pdf . 원 고전 논문의 공식 완전 재현 패키지는 not found. 공개 POMDP 모델을 단위 시험으로 삼고 내부 비용으로 별도 인스턴스를 만든다.

[제안] 숨은 고장 상태 $x$, 현재 belief $b(x)$, 검사·수리·대기 행동 $a$, 행동 후 전이 $T(x'|x,a)$, 관측 $O(o|x',a)$에서

$$
b'(x')=\frac{O(o|x',a)\sum_x T(x'|x,a)b(x)}
{\sum_{\tilde x}O(o|\tilde x,a)\sum_x T(\tilde x|x,a)b(x)}.
$$

남은 시간 $t$와 비용 $c(a,b)$가 있고 행동 시간 $d(a)$가 양수이면 유한 예산 결정값을

$$
V(b,t)=\min_{a:d(a)\le t}
\left[c(a,b)+\sum_o P(o|b,a)V(b^{a,o},t-d(a))\right]
$$

로 정의한다. 정지 시 미복구 손실을 포함한 terminal value, 안전/경제 하드 제약, 아무것도 하지 않기 및 자연 종료 전이를 명시한다. 이는 제안 모델이고 원 논문의 단순한 단일 고장 비용식과 동일하다는 주장이 아니다. 검사 VOI의 1-step 형태:

$$
VOI(q)=\min_a E[L(a,X)\mid b]-
\left(c_q+E_{o\mid b,q}\min_a E[L(a,X)\mid b^{q,o}]\right).
$$

양수일 때만 추가 검사 자체가 기대 손실을 줄인다. 후보 평가 시각과 물리 행동 비용은 다른 단위이므로 초를 원가로 환산하거나 다목적 제약으로 분리한다.

**수치 단위 시험(가상 값, 실측 아님):** 고장이 A 또는 B에 하나만 있고 $P(A)=0.6$, $P(B)=0.4$, 수리 1회 비용이 각각 2, 올바른 수리는 즉시 확인되며 틀린 수리의 추가 부작용이 없다고 가정한다. A부터 시도하고 실패 시 B를 수리하면 기대 비용은 $2+0.4\times2=2.8$이다. 완전 검사의 비용이 $c_q$일 때 검사 후 수리 기대 비용은 $c_q+2$이다. 따라서 $c_q<0.8$이면 검사, $c_q>0.8$이면 직접 수리가 이 모델에서 유리하다. 비용·실패 손실·관측이 달라지면 답도 달라진다. 이는 공개 POMDP/Heckerman 모델의 로직을 구현하는 최소 시험이며 제조 측정 결과가 아니다.

[제안] TAKT 내에서는 수리가 싸고 안전하며 사후 확인이 신뢰할 수 있을 때만 시험 수리 정책을 고려한다. 실제 생산 장비의 물리적 수리는 비용·안전·품질 제약과 승인 절차를 거쳐야 한다. 잘못된 수리가 새로운 고장을 만들거나 여러 고장이 동시에 있으면 믿음 전이와 비용에 반영한다. 현재 16/92는 한 사건의 고장 사후확률이 아니며 5/5 성공도 모르는 설비에 동일 확률로 적용할 수 없다.

## 8. TAKT 자체의 공개형 재현 패키지 설계

이 절의 데이터 구조·예산 수치·실험 팔은 [제안]이다. 외부 논문 결과로 주장하지 않는다. 내부 잠정 수치는 사용자 제공 문장과 01-FACTORY-SIM-BRIEF.md를 기준으로 한다.

### 8.1. 현재 수치가 보여주는 정확한 기준

| 지표 | 내부 잠정 수치 | 비율 및 주의 |
|---|---:|---|
| 검출 | 59/65 | 90.8% |
| 설비 정답 | 14/71 | 19.7% |
| 복수 답 허용 설비 정답 | 42/71 | 59.2%; 허용 k 및 규약 not found, Hit@3로 명명하지 않음 |
| 원인 정답 | 8/71 | 11.3% |
| 레버 연결 | 7/71 | 9.9% |
| 실제 해소 판정 | 0/81 | 0%; 물리와 경제 판정 분리 필요 |
| 별도 순위 집계의 1위 정답 | 16/92 | 17.4% |
| 선택 후보가 참 설비를 목표로 함 | 10/62 | 16.1% |
| 직접 정비의 물리 해소 | 5/5 | 선택된 소수 시험; 전체 성공률 보장 아님 |

62개 pinned 순간 및 81개 평가 가능 사건이라는 서로 다른 집계가 있으며, 65/71/92의 분모 차이 때문에 표를 하나의 조건부 확률로 곱하지 않는다. 20 사건 60 물리평가의 내부 표에서는 설비 6건 중 6건 후보, 5건 물리 해소, 1건 경제 통과; 소모품 5건 중 1건 후보, 0건 해소; 사람 4건 중 4건 후보, 1건 해소, 경제 0; 사고 3건과 차량 2건 모두 경제/물리 해소 0이다. 이미 승인된 정비 때문에 소모품 4/5에는 남은 레버가 없었다. 5/6 물리 해소가 경제 조항을 통과하지 못했다. 따라서 순위만 개선해도 마지막 판정이 자동 개선된다는 주장은 불가능하다.

### 8.2. 사건 단위 데이터 스키마

| 파일/테이블(제안) | 주요 열 | 공개 벤치마크에 대응 |
|---|---|---|
| episodes | opaque_event_id, board, seed_group, operating_state, decision_time, train_test_group | causRCA 시나리오/기록, RCAEval 고장 사례 |
| signals | event_id, sensor_id, equipment_id, lot_id, measured_at, received_at, value, unit, missing_flag | causRCA 시각 한계, TEP, Bosch |
| topology | from_id, to_id, edge_type, lag_min, lag_max, version, provenance | CIPCaD/causRCA graph |
| ground_truth (평가 전용) | event_id, injected_equipment, variable, fault_family, onset, end, evaluable_reason | causRCA 원인 변수, RCAEval 정답 서비스 |
| rank_predictions | event_id, ranker, candidate_id, score, rank, available_at, failure_flag | RCAEval 순위/실패 검증 |
| actions | state_id, action_id, target_equipment, feasibility, reason, cost_definition, prior_approved | 순차 진단 모델 |
| evaluations | state_id, action_id, seed, fidelity, paired_baseline_id, physical_clear, economic_pass, loss, wall_s, cpu_s, timeout, checkpoint_hash | SimOpt, HPOBench, YAHPO |
| decisions | event_id, tested_actions, chosen_action, policy_version, deadline, no_op_reason | NASA DXC 평가 시각과 내부 정책 |

참조: https://github.com/causalgraph/causRCA ; https://github.com/phamquiluan/RCAEval ; https://github.com/giovanniMen/CPCaD-Bench ; https://github.com/simopt-admin/simopt ; https://github.com/automl/HPOBench ; https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 .

재현 매니페스트에 원본 URL, DOI, 데이터 버전, 파일 SHA256, license 및 NOTICE, 다운로드 시간, 라이브러리 잠금 파일, 입력 스냅샷, 판정 코드 해시, 시간 자원 단위, 운영체제와 하드웨어, 시드 정책을 기록한다. 외부 원시 데이터를 무단으로 저장소에 추가하지 않고 다운로드 및 변환 스크립트와 접근 지침을 제공한다. 봉인된 평가 입력에는 정답 디렉터리/파일명, 주입 스케줄·미래 시각을 전달하지 않는다. 기술적 비교는 모델 추론 실패/시간초과까지 포함한다.

### 8.3. 120초 예산의 실제 산술

현재 79초는 잠정 대표 소요시간이지 p99/최댓값이 아니다. 시리얼로 두 번은 $2\times79=158$초이고, 현재 한도는 120초다. 다음 식은 내부 수치로부터의 산술이다.

$$
N_{\rm full}\le\left\lfloor\frac{120-h}{79}\right\rfloor,\qquad
t_{\rm per\ full}\le\frac{120-h}{n}.
$$

$h$는 검출·순위·대리모델·스냅샷·결과 반영·안전 여유를 포함한 비평가 초다. 무오버헤드 두 후보는 60초 이하(79초 대비 24.1% 단축), 세 후보는 40초 이하(49.4% 단축), $h=10$초 예시에서는 각각 55초/36.67초 이하가 필요하다.

| 예시 예산(가정, 측정값 아님) | 초 합계 | 해석 |
|---|---:|---|
| 현재 full 1개, 별도 오버헤드 제외 | 79 | 명목 41초 잔여 |
| 10초 overhead + 후보 8개 × 저가 2초 + full 1개 ×79초 | 105 | 저가 평가 8개, full 1개, 15초 여유 |
| 위 105초 + 생존 후보 4개 × 추가 저가 3초 | 117 | 저가 다단계 12회, full 1개, 3초 여유라 꼬리 시간에 취약 |
| 10초 overhead + full 2개 ×55초 | 120 | 시간 변동 여유 0; 실제 합격 판정은 더 엄격해야 함 |
| 10초 overhead + 독립 worker 두 개가 각 79초 동시 수행 | 명목 89 | 병렬 경합·상태 복제·메모리·취소 시간 미측정. 총 계산 작업은 158 worker-second 수준 |

후보 수 8·4는 산술 예시일 뿐 고정 top-N 설계가 아니다. baseline 분기를 새로 실행해야 한다면 그 소요까지 포함한다. [제안] 먼저 로그에서 각 fidelity/동시 실행 수의 p50/p95/p99 및 deadline miss를 측정하고 안전 여유를 봉인한다. 최대 시간은 큐·모델 로드·추론·복원·취소까지 포함한다. 운영 중 남은 시간 내 완료 예측이 안 되는 작업은 시작하지 않는다. 평균 79초만으로 hard deadline 준수를 주장하지 않는다. 다중충실도 및 실행 분기 실측 절약은 not found.

### 8.4. 운영 절차(구체적인 실험 팔)

**팔 A0:** 지금 켜진 AMS와 동일 설정. 현재 분석 상태와 단계 순서를 바꾸지 않는다.

**팔 A1:** 상태·대표 센서 단계 유지, raw z / CP / RBC / innovation / lag score를 각각 출력하고 RRF로 장비 후보 순위 결합. 기존 fishbone·확률 나무의 입력으로 연결할 수 있는지 기록한다. 순위 개선만을 검증하고 레버 평가 방식은 기준과 같게 둔다.

**팔 A2:** A1에 공정 경로와 물리 지연 그래프 및 관측 시각 분리 추가. 전체 후보 vs 예측 계통 후보 vs oracle 계통 결과를 별도 계산. 공개 causRCA 그래프 ablation을 먼저 돌린다.

**팔 B1:** 레버 feasibility filter 추가. 이미 승인된 조치, 조절 불가, 불안전, 자연 종료를 빠르게 판정한다. 후보 없음 상태 및 무조치 분기를 허용한다.

**팔 B2:** 실행 가능 후보에 대해 surrogate로 물리 해소 확률과 경제 점수를 추정하고, top set 내 best-action recall과 regret를 측정한다. 저가 후보 수는 남은 자원·불확실성·후보 점수에 따라 정한다.

**팔 B3:** 저충실도 평가를 중간에 정확히 재개할 수 있다는 검증 후에만 halving/racing 도입. CRN 기반 추가 반복이 가능할 때 OCBA를 별도 비교 팔로 둔다. 병렬 full은 동일 상태 복원과 랜덤 스트림·자원 격리를 별도 시험한다.

**팔 C:** 순차 검사/유효 수리/대기 정책. 매번 믿음 및 실행 가능 후보를 갱신하며, 현재까지 결과가 경제 및 안전 조건을 위배하면 강행하지 않는다. 독립적으로 검증된 저비용 수리만 대상으로 한다.

모든 팔은 same-event paired replay, decision-time cutoff, 모델 적합 제외 그룹, 이전 상태 exact restore, 판정 계약 고정으로 비교한다. 공통 엔진이 중간 상태 복원을 지원한다는 내부 사례가 있더라도 현재 79초 AMS 부하 전체에서의 이득은 아직 측정하지 않았으므로 not found. 기존 AMS의 operating-state별 모델 및 정보 구간 설정을 이용하되, 평가 기준과 실제 선택 정책을 바꾸는 팔은 분리한다.

### 8.5. 승인 판정과 공개 리더보드의 한계

[제안] 개선안의 판정은 다음 지표를 각각 비교한다.

- 전체 평가 사건의 검출률/오탐률과 설비 Hit@1/3/5, adaptive pool recall 및 풀 크기.
- 원인 포함률과 실행 가능한 레버 후보 포함률. 전체 사건과 해당 조건부 분모를 모두 기록한다.
- 무조치 대비 물리 해소, 해소까지 걸린 시간, 자연 종료 대비 실제 단축량.
- 동일 시드 경제 계약 통과율(평균 손실 개선뿐 아니라 기존 seed별 조건 포함), 안전/품질 제약 위반 수.
- 평가한 저가 후보 수, full 후보 수, p95/p99 및 마감 초과율, 실제 CPU/worker-second, 선택 regret, fallback/timeout/no-action.
- 독립 사건 그룹 수, 짝차이 추정치 및 불확실성. 신뢰구간이 개선/악화 모두 포함하면 미확정으로 남긴다.

내부 기존 판정은 seed별 경제 무손실 조항이므로 이를 완화하는 실험을 한다면 순위/예산 개선과 다른 판정 계약 버전으로 보고해야 한다. 수치 목표와 허용 margin은 사용자가 아직 정한 바 없으므로 절대 임계값을 임의로 합격 조건으로 고정하지 않는다. 비교 기법의 공개 근거: https://arxiv.org/html/2412.17015 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://jmlr.org/papers/v11/cawley10a.html .

## 9. 도입 우선순위와 미확인 사항

[제안] 1차로 3.6 MB 규모의 causRCA를 별도 시험 작업공간에서 실행하고 BARO/CausTR 및 그래프 ablation 결과를 보존한다. 2차로 RCAEval의 작은 부분집합과 PyRCA로 순위 엔진을 검증한다. 3차로 TEP 모드·시드 분할과 SECOM 결측 처리 회귀시험을 연결한다. 4차로 SimOpt/HPOBench의 offline 예산 정책 시험을 만든다. 5차로 실제 TAKT 상태 스냅샷과 레버 쌍의 offline archive를 만들어 새로운 선택 정책을 평가한다. 생산 배포용 코드는 Apache-2.0/MIT/BSD와 별도 GPL/미확인 자산을 구분해 검토하며 데이터·모델·코드마다 권한을 확인한다. 출처는 각각 위 공식 저장소와 데이터 카드.

이번 조사에서 not found인 중요 항목은 다음과 같다. 원형 SoV/RBC 논문의 완전 공개 재현 패키지 및 표준 설비 top-k, TEP/SECOM/Bosch의 공통 설비 위치 정답, 실제 12단계 반도체 라인의 전파 시차+원인 설비+실제 수리 전후+원가를 결합한 공개 자료, 공장 79초 시뮬레이션 호출의 실측 가속·두 worker 병렬 효율, PHM/NASA/Liveline 일부 다운로드 및 재배포 조건, 몇몇 저장소 전체 설치 크기, 외부 점수를 TAKT의 성공률로 옮기는 보정 계수. 숫자를 추정하지 않았다. 데이터/코드의 독립 실행 결과도 아직 없다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| TAKT/AMS에 대한 권고 | 지원 출처(원문 URL) |
|---|---|
| causRCA를 최우선 외부 회귀시험으로 채택하고 전체 후보와 계통 제한을 분리; 편차 baseline 유지 | https://doi.org/10.5281/zenodo.15876410 ; https://doi.org/10.1016/j.procir.2025.09.010 ; https://github.com/causalgraph/causRCA |
| 발생/수집 시각, lot 경로, 공용 원인, 제어 피드백을 분리하고 그래프 불완전성 및 RBC/SoV를 비교 | https://github.com/causalgraph/causRCA/blob/main/data/README_DATASET.md ; https://doi.org/10.1115/1.1445155 ; https://doi.org/10.1016/j.automatica.2009.02.027 ; https://github.com/jakobrunge/tigramite |
| 분류 성능을 원인 순위로 대체하지 말고, TEP·SECOM·Bosch는 상태·결측·경로 시험으로 사용 | https://doi.org/10.11583/DTU.13385936.v1 ; https://archive.ics.uci.edu/dataset/179/secom ; https://www.kaggle.com/c/bosch-production-line-performance |
| 공개 RCAEval에서 단순 편차와 인과 랭커를 비교하고 열 순서 fallback 및 버전 결함 검증 | https://arxiv.org/html/2412.17015 ; https://github.com/phamquiluan/RCAEval ; https://arxiv.org/abs/2306.11417 |
| 적은 사건 수에서는 고정 rank fusion 및 grouped holdout을 우선하고 지도 랭커는 후순위 | https://doi.org/10.1145/1571941.1572114 ; https://jmlr.org/papers/v11/cawley10a.html ; https://xgboost.readthedocs.io/en/stable/tutorials/learning_to_rank.html |
| 비용·효과 대리모델, halving 및 다중충실도 스케줄을 공개 문제로 먼저 검증하고 120초 실제 마감으로 별도 계측 | https://arxiv.org/abs/2109.06716 ; https://proceedings.mlr.press/v188/pfisterer22a.html ; https://botorch.org/docs/tutorials/cost_aware_bayesian_optimization ; https://github.com/optuna/optuna |
| 시드 반복과 CRN, PCS/regret를 재현하고 OCBA를 원자적 호출 단축과 혼동하지 않음 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.1023/A:1008349927281 |
| 검사·정비·대기를 섞는 비용 기반 정책을 모의 문제에서 검증한 뒤 내부 유효 레버에만 적용 | https://data.nasa.gov/dataset/adapt-dataset ; https://data.nasa.gov/dataset/first-international-diagnosis-competition-dxc09 ; https://pomdp.org/examples/ ; https://doi.org/10.1145/203330.203341 |
| 최종 채택은 공개 성능 숫자가 아닌 TAKT의 봉인 사건, 무조치 대비 물리/경제 효과, 마감 준수에 대한 paired 검증으로 결정 | 내부 01-FACTORY-SIM-BRIEF.md 및 기존 F01 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F01/webgpt.md ; 비교 실험 근거 https://doi.org/10.1287/ijoc.2023.1273 |

