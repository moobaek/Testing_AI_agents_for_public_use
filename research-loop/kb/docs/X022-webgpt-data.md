---
id: X022-webgpt-data
question_id: X022
domain: simulation-evaluation
source: webgpt-data
title: 동일 틱 사건 순서의 편향
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #22 — 30초 틱에서 같은 시각의 하역과 생산 착수 순서가 배차 성능 차이로 잘못 계측되는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X022 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X022 연구 보고서 — 동시 사건의 순서 편향을 재현할 공개 증거와 시험 자산

조사일: 2026-11-28 (KST). 대상: TAKT 자동차 인바운드 물류 DES의 30초 틱에서 트럭 해제, 하역, 재고 소비, 배차의 동시 사건. Deep Research 미사용.

## 0. 결론과 기존 조사와의 차이

**현재 공개 자료로는 순서에 의한 가짜 개선 가능성을 독립적으로 시험할 수 있지만, TAKT에서 실제로 어느 정도 발생하는지는 확인할 수 없다.** 동시 사건이 교환 가능하지 않으면 결정론적인 처리 순서만으로 결과가 달라질 수 있다는 일반론은 기존 보고서에 있다. 이번 보고서는 그 내용을 재서술하는 대신 실제로 취득할 코드, 데이터, 실험 결과의 재현 패키지, 라이선스와 적용 경계를 제시한다.

비교 기준: GitHub의 기존 보고서 research-loop/results/X022/webgpt.md (master, 읽은 blob SHA 20fadb3da24edf7cd533b099726ece5f075aaf56, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md )를 읽었다. 기존 보고서가 사용한 ROSS 2021, ROOT-Sim 2023, Carboni 2019, MOOSE 2007, DEVS, 일반 통계 출처는 앵커로만 유지하고 아래 신규 자료를 우선한다.

핵심 신규 성과:

- **SIGSIM-PADS 2025의 실제 재현 패키지**: 논문 ACM 페이지에 artifact functional 및 results reproduced 배지가 있고, 고정 DOI로 배포되는 C++/Python 실험 코드에 실행 순서 차이와 독립 사건 검출 실험이 포함된다. https://doi.org/10.1145/3726301.3728416 ; https://zenodo.org/records/15232662
- **WSC 2025 후속 패키지**: ROSS와 비교할 3D torus 모형 소스 및 CSV 생성 도구까지 있다. 2021 Event-Ties 원본 코드의 대체 자료가 아니라 별개의 비교 실험이다. https://zenodo.org/records/17808288 ; https://github.com/ejensODU/DDA-PDES_Simulator_Framework
- **실제 결함의 증거**: ROOT-Sim PR #95는 개선된 tie-break 재정렬의 버그 수정을 명시하며, SimPy #122는 동일 timestamp의 등록순 설명과 실제 priority의 차이를 지적한다. https://github.com/ROOT-Sim/core/pull/95 ; https://gitlab.com/team-simpy/simpy/-/issues/122
- **공개 배차 경진대회**: EURO Meets NeurIPS 2022의 controller/environment, 정적 250개 인스턴스와 동적 요청 샘플러는 정보 공개 경계 및 입력 고정 비교의 참조가 된다. 데이터는 비상업 조건이 있어 코드와 구분한다. https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart
- **원시 업무 로그와 통계 재현 패키지**: BPI Challenge 2019 및 SimOpt 2023의 동결 아카이브를 각각 기록상 동시성 분석과 짝 비교 분석의 별도 자산으로 제안한다. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://zenodo.org/records/7468744

자료를 검색하고 원 출판 페이지, 공식 배포 페이지, 일부 원본 소스와 라이선스, 변경 기록을 열어 확인했다. 외부 패키지 전체를 다운로드하여 실행하거나 TAKT 코드를 수정하지 않았다. 실측과 제안을 혼동하지 않는다.

## 1. 증거의 적용 범위와 계약

[내부 입력, 잠정] 프로젝트 brief 00-PROJECT-BRIEF.md: Leipzig 판은 24,780틱, 틱당 30초, 물리 horizon 743,400초(산술: 약 8.604일). 부품 소모는 전 BOM의 확보가 필요한 배치 단위다. 트럭 투어 묶음과 보충 순위가 정책이며, 수요 및 라인 상태가 정지 비용을 결정한다. 작지 지각 비용은 종료 시 한 번 부과되고 미종료 작지는 기존 규칙대로 0이다. 프로젝트 공개 URL: not found. 기존 연구의 정의와 계약은 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md 에서 확인.

[분류] A = 원본 재현 패키지 및 논문; B = 실제 구현 및 테스트/결함 기록; C = 공개 도메인 입력·대회·로그(구조적 유사성만); D = 프로젝트가 생성해야 할 합성 벤치마크; U = not found. [확립]은 명시된 가정에서 성립하는 수학적 결과, [보고]는 특정 문헌의 측정, [관행]은 도구의 구현, [미정]은 물리 의미와 배포 분포에 의존하는 문제다.

| 검증 질문 | 필요한 증거 | 이번 조사에서 확인한 수준 |
|---|---|---|
| 순서만 바꾸어도 결과가 변하는가 | 같은 초기 상태, 다른 허용 순서, 결과/trace | A/B: ROSS 논문, DDA 실험, Ciw 소스 |
| 인과와 무관한 순서 교체를 식별할 수 있는가 | 의존성 그래프, out-of-order 오라클 | A: SIGSIM-PADS 2025; B: Ptolemy DE |
| 결정론과 무편향을 동시에 구현할 수 있는가 | 별도 순서 RNG와 영지연 인과 테스트 | B: ROSS v8; 실제 분포 가정은 미정 |
| 배차 정책이 같은 정보를 보고 결정하는가 | 정책/환경 인터페이스, 입력 시드 및 observation | C: EURO Meets NeurIPS |
| 30초에서 물리적으로 가능했던 생산이 차단되는가 | 초 단위 실제 하역 완료·재고 가용·배치 시작 로그 | U: not found |
| 효과가 배포 모집단에서 강건한가 | 독립 seed block, 층 비중, paired ledger, 확인 표본 | C: SimOpt 실험 인프라; TAKT의 실제 결과 U |

가장 중요한 제한: **동일 timestamp로 관측된 데이터와 실제 물리적 동시 사건은 동일하지 않다.** 실제 시스템의 관측 분해능이 부족하면 같은 기록 순서 중 어느 것이 맞는지 알 수 없으며, 무작위 순서는 불확실성 시험 분포이지 관측된 물리 분포가 아니다. 참조: https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html ; https://ptolemy.berkeley.edu/ptolemyII/ptII11.0/ptII11.0.1/doc/codeDoc/ptolemy/domains/de/kernel/DEDirector.html

## 2. 공개 원본 재현 패키지 — 가장 높은 우선순위

### 2.1 A1: SIGSIM-PADS 2025, Out of Order and Causally Correct

Erik John Jensen, James Leathrum Jr., Christopher Lynch, Katherine Smith, Ross Gore (2025), *Out of Order and Causally Correct: Ready-Event Discovery through Data-Dependence Analysis*, Proceedings of the 39th ACM SIGSIM Conference on Principles of Advanced Discrete Simulation, pp. 88–98. 출판: https://doi.org/10.1145/3726301.3728416 ; 대학 공개 기록: https://digitalcommons.odu.edu/ece_fac_pubs/560/ . ACM 출판 페이지에는 Artifacts Available, Artifacts Evaluated & Functional, Results Reproduced 배지가 표시된다. 논문 라이선스 CC BY-SA 4.0와 소프트웨어 라이선스를 혼동하지 말 것.

| 항목 | 확인 결과 |
|---|---|
| 취득 | Zenodo 버전 v4, https://zenodo.org/records/15232662 ; DOI https://doi.org/10.5281/zenodo.15232662 ; GitHub https://github.com/ejensODU/SIGSIM-PADS25_DDA-PDES_artifact |
| 파일 | SIGSIM-PADS25_DDA-PDES_artifact-master.zip, 124.4 kB, MD5 aea21ee239dc8bccc8de59ffd4119711 (배포 페이지 표기) |
| 라이선스 | AGPL-3.0-or-later (Zenodo 권리 필드); 소스 직접 통합·배포 전 별도 검토 |
| 실행 | 압축 해제 후 README에 따라 Docker/Compose로 실행. C++ 시뮬레이터 + Python 분석 스크립트. 공식 설명 기준 12코어 Snapdragon X Elite 약 5.5시간, RAM 약 6GB, trace 보존 시 디스크 200GB 초과; 기본 trace 삭제 |
| 모델 | 1D ring, 2D mesh, 3D mesh, 3D torus, tandem-queue 실험 |
| 재생성 대상 | Fig.6 ready-event 집합 크기, Fig.7 실행순서 차이, Table 2 tandem queue, Table 5 ready-set 크기, Table 6 실행순서 차이 |

위 표의 패키지 메타데이터 및 실행 조건: https://zenodo.org/records/15232662 . 이전 공개 아카이브 https://zenodo.org/records/15232155 는 549.2 kB로 v4와 다른 크기다. 버전을 섞지 않는다. 오래된 아카이브와의 정확한 변경 목록: not found.

[보고] 논문/기관 초록에 따르면, 모형과 지연 분포 조건에 따라 평균 ready-event 집합 크기가 약 1.5~110개였다. https://digitalcommons.odu.edu/ece_fac_pubs/560/ . 이것은 사건별 인과 독립성의 검사 대상 규모를 보여 주는 것이며, TAKT의 동시 충돌률이나 reorder 가능한 사건 비율은 아니다.

[적용] 첫 번째 실행은 논문에 제시된 tandem queue와 실행순서 차이 표 재현. 두 번째는 의존성 판단에서 직접 read/write뿐 아니라 제3 사건을 생성하는 간접 의존성을 검사하도록 TAKT 계측 스키마를 비교한다. 두 자료의 상태 변수를 1:1로 동일시하지 않는다. [한계] 패키지는 인과적으로 독립적인 사건의 out-of-order 실행에 관한 것이다. 공유 재고를 두고 경쟁하는 실제 선택 사건의 적절한 우선권, 실제 트럭 해제 시점, 정책 A/B의 물류 비용은 검증하지 않는다. 공개 artifact의 정확한 테스트별 행 수·완료 wall time 재측정: not found (미실행). 알려진 기능상 버그: not found. 기본 trace 삭제는 재현에 필요한 상세 원시 추적을 잃을 수 있는 설정상의 주의점이다.

### 2.2 A2: WSC 2025, DDA-PDES — ROSS 비교와 CSV 자동화

Erik J. Jensen, James F. Leathrum Jr., Christopher J. Lynch, Katherine Smith, Ross Gore (2025), *DDA-PDES: A Data-Dependence Analysis Parallel Discrete-Event Simulation Framework for Event-Level Parallelization of General-Purpose DES Models*, WSC 2025, pp. 2075–2086. https://ieeexplore.ieee.org/abstract/document/11338887 ; 공개 학회 프로그램 https://informs-sim.org/wsc25papers/at_a_glance.html .

| 항목 | 확인 결과 |
|---|---|
| 취득 | https://zenodo.org/records/17808288 ; https://doi.org/10.5281/zenodo.17808288 ; https://github.com/ejensODU/DDA-PDES_Simulator_Framework |
| 파일 | Jensen_WSC25.zip 304.3 kB, MD5 895929f0a1c53bc86357e6e40f809310 (v1 배포 페이지) |
| 라이선스 | Zenodo CC BY 4.0, GitHub LICENSE 파일은 CC0 1.0 Universal. 서로 다른 배포 객체의 표기이므로 출처·버전별 조건을 기록하고 ZIP 내부 조건 확인 전 일괄 통합 금지. https://github.com/ejensODU/DDA-PDES_Simulator_Framework/blob/HEAD/LICENSE |
| 소스 | PDDA_simulator_WSC25/와 3D_torus_ROSS/. ROSS 자체는 별도 설치 필요 |
| 실행 | 첫 디렉터리에서 make, python3 WSC_auto_testing_PDDA.py. ROSS 쪽 build/에서 cmake .., cmake --build ., python3 ../WSC_auto_testing_ROSS.py |
| 결과 | WSC_network_simulation_results_4096.csv, torus3d_ROSS_results.csv. README에서 hop_radius 4→1 조절도 설명 |
| 알려진 제약 | 실행 비교는 특정 네트워크·하드웨어·모델링 방식이다. 공개 자료로 TAKT 처리 속도나 순서 효과를 예측할 수 없음. 별도 결함 목록 및 직접 재실행 결과: not found |

출처: https://zenodo.org/records/17808288 ; https://github.com/ejensODU/DDA-PDES_Simulator_Framework . GitHub LICENSE 원문은 플러그인으로 읽었다(blob SHA 0e259d42c996742e9e3cba14c677129b2c1b6311).

[보고] 논문 초록의 최고 speedup 8.82배, parallel efficiency 0.91은 해당 실험 범위의 최댓값들이다. ROSS 공간 분해 모형의 routing efficacy 손실 문제도 저자들이 보고했다. https://ieeexplore.ieee.org/abstract/document/11338887 . 두 최고값이 동일 실행인지는 이번 확인에서 not found. 이 수치를 TAKT에 적용하거나 tie-break 자체의 성능 비용으로 해석하지 않는다.

[도출] 프로젝트에서 성능 수치를 적재할 때 다음처럼 단위를 통일한다.

$$S_p=W_1/W_p,\qquad E_p=S_p/p,\qquad O=100(W_{variant}-W_{base})/W_{base}.$$

W는 동일 물리 horizon, 동일 모델·계측 범위의 wall seconds, p는 worker 수, S와 E는 무차원, O는 %. 취소/rollback된 이벤트 포함 처리량과 확정된 이벤트 처리량은 따로 계산한다. 두 구현의 결과가 동일한 의미인지 확인하지 않고 빠른 쪽을 승자로 삼지 않는다. 이 측정 규약은 제안이며 관련 공개 CSV 도구는 위 패키지다.

## 3. 지정 seed 3편과 엔진/벤치마크 코드의 취득 가능성

기존 보고서가 상세 수치 및 알고리즘을 이미 제시하므로 여기서는 재사용 자산과 실제 확인된 결함 중심으로만 보완한다.

| 지정 논문 | 확인 및 재사용 경계 |
|---|---|
| Neil McGlohon, Christopher D. Carothers, 2021, WSC, *Toward Unbiased Deterministic Total Orderings of Parallel Simulations with Simultaneous Events* | IEEE 원문 서지 https://ieeexplore.ieee.org/abstract/document/9715459 ; 공개 원문 https://informs-sim.org/wsc21papers/005.pdf ; 기술보고서 https://arxiv.org/abs/2105.00069 . ROSS v8 구현은 얻을 수 있으나 논문의 Event-Ties/Stress 전용 원본, 원시 1,000회 자료와 정확한 커밋/입력 조합은 not found. |
| Andrea Piccione, Alessandro Pellegrini, 2023, IEEE/ACM DS-RT, *Practical Tie Breaking for Parallel/Distributed Simulations* | IEEE https://ieeexplore.ieee.org/abstract/document/10305602 (이번 직접 열기 cache miss), 저자 서지 https://www.alessandropellegrini.it/publications/Pic23c.html , 원문 링크 https://www.alessandropellegrini.it/publications/Pic23c.pdf . payload 비교의 순차/병렬 일관성 및 큐 관리 성능 비용을 저자 초록에서 확인. E-TIES 원본 및 논문별 raw benchmark package not found. |
| John M. Carboni, 2019, AFIT 석사논문, *The Effect of Modeling Simultaneous Events on Simulation Results* | https://scholar.afit.edu/etd/2249/ ; AFIT-ENG-MS-19-M-014, AD1074721. 기관 초록은 PythonPDEVS를 사용한 명시적 동시 사건 선택이 결과에 중요하다고 보고. 원본 모델/seed/table 재현 패키지·라이선스 not found; 기존 보고서의 PDF 접근 실패를 해소하지 못함. |

### 3.1 B1: ROSS v8.0.0 / PHOLD, 과거 모델, 체크포인트

- 취득: https://github.com/ROSS-org/ROSS/releases/tag/v8.0.0 ; https://github.com/ROSS-org/ROSS/tree/v8.0.0/models/phold ; 고정 태그 clone: git clone --branch v8.0.0 https://github.com/ROSS-org/ROSS.git . C/CMake/MPI 의존성; 프로젝트 README의 모델 빌드 및 실행 방식 https://github.com/ROSS-org/ROSS . 정확한 태그 ZIP 바이트와 전체 테스트 수 not found.
- 라이선스: BSD-3-Clause, 태그의 LICENSE.txt 원문 https://github.com/ROSS-org/ROSS/blob/v8.0.0/LICENSE.txt (blob f8f5b628f723e0f564bc947cd8ac4dabb79fecf6 확인).
- 순서 메커니즘: 2022-07-11 공식 릴리스에서 model RNG와 core RNG를 구분하고 timestamp→user priority→난수 tie key sequence의 비교 규칙 및 영지연 인과를 지원한다고 명시한다. https://ross-org.github.io/announcement/release-8.0.0.html . 순서 seed만 바꾸되 모델 seed를 고정하는 실험을 위한 직접 참조 구현이다.
- PHOLD는 일반 처리량 음성 대조군이다. 동일 tick 정수 시간 사슬/트리를 별도로 생성해야 한다. 2021 논문의 전용 Event-Ties 코드 및 원본 결과는 찾지 못했다. https://arxiv.org/abs/2105.00069 .
- 별도 ROSS-Models 저장소 https://github.com/ROSS-org/ROSS-Models 는 2019-04-02 archive 상태이며 phold-delta, qhold, rng, suspend-test 등을 포함한다. README에 유지 대상 일부만 명시, 나머지 현재 버전 호환 보장 없음. 해당 모델들의 일괄 라이선스와 빌드 가능성 not found. 2021 실험 원본을 찾았다고 주장하지 않는다.
- RIO https://github.com/ROSS-org/RIO 는 2019년 archive 상태인 checkpoint-restart API. incremental fault-tolerance checkpoint용이 아니라고 README에 명시. https://github.com/ROSS-org/pholdio 에서 PHOLD-IO/큰 상태의 dpholdio 제공, io-store=1 저장, 0 복원. 파일 크기, 라이선스 세부, 현재 ROSS 호환 실행 결과 not found. TAKT checkpoint 정확 복원 테스트 구조만 참고한다.

[보고] 2021년 논문의 정수 시간 Event-Ties와 영지연 stress는 tie가 많은 모형에서 기존 처리 방식의 비정상적인 병렬 진행 비용을 보여 주며, tie가 적은 PHOLD에는 추가 overhead가 있었다. https://informs-sim.org/wsc21papers/005.pdf . 기존 보고서의 수치를 반복해 근거를 늘리는 대신 새로운 WSC 2025 CSV 실행 자료로 대조한다. 정확한 TAKT wall time 및 코드 결함 not found.

### 3.2 B2: ROOT-Sim — 버그까지 포함한 회귀 테스트 근거

구형 https://github.com/HPDCS/ROOT-Sim 는 2022-06-25 archive, GPL-3.0 표기. 후속 https://github.com/ROOT-Sim/core 는 C11/MPI/CMake, ctest를 제공하는 core이고 라이선스 표기는 GPL-3.0(https://github.com/ROOT-Sim). https://github.com/ROOT-Sim/models 의 디렉터리 목록과 README를 플러그인으로 직접 확인했다. phold, queueing_network, traffic, logic_circuit 등이 있으며 phold의 fan-out/핫스폿, queueing_network의 Little 법칙 검산, logic_circuit의 inertial/transport delay 등이 설명되어 있다. https://github.com/ROOT-Sim/models/blob/master/README.md . 별도 models 전체 라이선스 및 바이트, 2023 E-TIES 원본 not found; core의 라이선스를 models 전체에 자동 상속하지 않는다.

**신규 결함 증거:** https://github.com/ROOT-Sim/core/pull/95 (2023-07-14 merge) 제목/본문에 tiebreaking bugfix가 있고 결정론 유지에 쓰였던 불필요한 메시지 쓰기를 정리했다고 기록한다. https://github.com/ROOT-Sim/core/releases 에도 해당 수정이 명시된다. 수정 전후 정확한 실패 입력·실험 수·논문 버전의 동일성은 not found. 공개 PR의 존재 자체가 TAKT의 결함을 입증하지 않으나, 엔진 버전·comparator 버전·회귀 witness를 같이 보관해야 함을 직접 보여 주는 사례다.

2023 연구의 모델 없는 payload 비교는 결정론적 비교기로 활용할 수 있으나, payload byte order나 ID가 물리적 우선순위라는 검증은 아니다. https://www.alessandropellegrini.it/publications/Pic23c.html . GPL 소스를 그대로 이식할지 여부는 프로젝트 라이선스 검토 없이는 결정하지 않는다. 독립적으로 입출력 오라클을 구축하는 것이 이번 제안이다.

### 3.3 B3: PythonPDEVS, xDEVS — confluence의 참조 구현

| 자산 | 취득·라이선스·규모 | 검증 가능/불가, 결함 및 제한 |
|---|---|---|
| PythonPDEVS | https://github.com/capocchi/PythonPDEVS ; Apache-2.0 표기, src에서 python setup.py install --user. 공식 2.4.1 예제 https://msdl.uantwerpen.be/documentation/PythonPDEVS/examples.html ; generator→simple queue, trace 예제. 전체 파일 수/byte not found | queue의 internal transition 뒤 external transition인 confluent 예를 재현. 단 예제는 처리 중 새 입력이 오면 이전 메시지를 버리는 단순 모델이라 TAKT 재고의 보존 오라클로 직접 사용 금지. minimal kernel은 일부 기능이 비활성화됨(README). Carboni 실험 버전 일치 및 정확한 실패 케이스 not found |
| xDEVS.py | https://github.com/iscar-ucm/xdevs.py ; pip install . ; https://github.com/iscar-ucm/xdevs.py/tree/main/xdevs/examples/devstone ; LICENSE.txt는 GPL v3 원문 확인(blob f288702d2fa16d3cdf0035b15a9fcbc552cd88e7), https://github.com/iscar-ucm/xdevs.py/blob/main/LICENSE.txt ; byte not found | DEVS 전이 및 DEVStone 대조, 언어별 결과 비교. 모체 xDEVS 저장소 LGPL-3.0 표기와 개별 Python 라이선스를 혼동 금지(https://github.com/iscar-ucm/xdevs). 버전별 결함 목록 not found |
| xDEVS.cpp | https://github.com/iscar-ucm/xdevs.cpp ; src/xdevs/examples/DevStone에서 make 및 ./devstone -w 100 -d 100 -b HO ; 개별 license text/byte not found | README의 공개 예시 HO width=100, depth=100, internal/external/event_ext 각각 490051, total wall seconds 0.739276, memory 11752 KiB. 예시의 하드웨어·실행 반복 불명이라 일반 성능 기준 금지. 동시 전파의 이벤트 수 확인에 사용, 물류 결과의 오라클은 아님 |
| DEVStone 논문·성능 표 | José L. Risco-Martín, S. Mittal, K. Henares, R. Cardenas, P. Arroba, 2022 온라인, Software: Practice and Experience, https://doi.org/10.1002/spe.3168 ; Appendix G 공개 검색 결과에서 LI/HI/HO width/depth 100~1200, step 50, sequential 비교를 확인. PDF/부속 원시 CSV 라이선스 및 직접 다운로드 not found | 생성기와 전이 수의 구조적 검산용. 23×23=529 조합/토폴로지라는 것은 범위의 산술 도출이며 실제 완주 수가 아님. 출판 페이지 재열기 403이어서 상세 표의 수치 인용 보류. 물류 정책 우월성/충돌 오라클 아님 |
| pyjevsim | https://github.com/eventsim/pyjevsim ; https://pyjevsim.readthedocs.io/en/latest/benchmark.html ; benchmark/에서 DEVStone 및 Python 엔진 adapter. byte/license 확인 not found | README가 replication seed를 부여하지만 동일 seed의 bit-for-bit 재현 미보장이라고 명시. 이는 해당 프로젝트 자체 제한이며 다른 엔진 일반화 금지. baseline seed hash 검사 필요 |

DEVStone 원 서지: Ezequiel Glinsky & Gabriel A. Wainer (2005), DS-RT, https://doi.org/10.1109/DISTRA.2005.18 . 위 표의 구현 자료를 얻어 reference runner로 사용할 수 있지만, DEVStone 이벤트 카운트가 맞는 것만으로 동시 재고·배차 정확성을 인정할 수는 없다.

### 3.4 B4: Ciw — 난수 순서 선택의 실제 코드와 한계

Geraint I. Palmer, Vincent A. Knight, Paul R. Harper, Asyl L. Hawa (2019; online 2018), *Ciw: An open-source discrete event simulation library*, Journal of Simulation 13(1), 68–82. https://doi.org/10.1080/17477778.2018.1473909 .

- 취득: pip install ciw 또는 https://github.com/CiwPython/Ciw ; MIT. 크기: 전체 설치 바이트/테스트 수 not found. 공식 문서 https://ciw.readthedocs.io/en/latest/ .
- 실제 source ciw/simulation.py의 find_next_active_node를 플러그인으로 열었다(blob 0786602a6240c3e49d79f54af2f0e8acad701850, https://github.com/CiwPython/Ciw/blob/master/ciw/simulation.py ). 가장 작은 next_event_date의 node 목록을 수집하고 후보가 여러 개면 random_choice를 호출한다.
- 공식 mechanism 문서 https://ciw.readthedocs.io/en/latest/Background/mechanisms.html 은 예약 B 사건, 후속 C 사건 처리와 동시 후보의 균일 선택을 설명한다. 따라서 예약 집합에서의 국소 tie 선택을 검사할 수 있다. 하나의 node 내부 모든 사건의 순서가 이 함수로 무작위화된다고 단정하지 않는다.
- https://ciw.readthedocs.io/en/latest/Guides/Simulation/seed.html 은 ciw.seed를 객체 생성 전에 설정하도록 명시한다. 이 API만으로 외생 난수와 tie 난수의 독립적인 분리가 증명되지 않는다. **동일 seed와 서로 다른 tie sequence를 시험할 때는 외생 입력을 미리 기록하여 고정하거나 별도 스트림이 실제 사용되는지 소스를 확인해야 한다.**
- 공식 source에서 get_all_records의 include_incomplete 기본값이 False인 것도 확인했다. 종료 시 미완료 개체가 분석에서 빠질 수 있는 중요한 관측 정의다. TAKT의 지각 원장 수정과는 구별하고 진단 보고에만 활용한다. 별도 tie 난수 관련 확인된 버그 not found.

### 3.5 B5: Ptolemy II와 SimPy — 시간 단계 및 문서-코드 불일치

Ptolemy II 공개 DE Director API: https://ptolemy.berkeley.edu/ptolemyII/ptII11.0/ptII11.0.1/doc/codeDoc/ptolemy/domains/de/kernel/DEDirector.html . timestamp와 microstep의 tag, 그 위에서 actor dependency로 정해지는 depth에 따라 동시 사건을 실행한다. 취득: https://github.com/icyphy/ptII ; BSD 라이선스 안내 https://github.com/icyphy/ptII/blob/master/CONTRIBUTING.md ; README는 shallow clone 약 800 MB, JDK 11~21 테스트 및 JDK 25 빌드 실패 주의를 설명한다. 이는 저장소 안내값으로 이 조사에서 실제 용량·빌드를 재측정하지 않았다. QueueAndServer 등 DE 예제 목록 https://ptolemy.berkeley.edu/ptolemyII/ptII11.0/ptII11.0.1/ptolemy/configs/doc/demos.htm . DE 규칙과 microstep 설계의 독립 참조이며 트럭·재고 의미를 결정하지 않는다. 직접 동시 사건 benchmark test fixture의 고정 커밋 및 예상 trace: not found.

SimPy 문서 https://simpy.readthedocs.io/en/latest/topical_guides/time_and_scheduling.html 과 별개로 공개 이슈 https://gitlab.com/team-simpy/simpy/-/issues/122 에서 initialization이 timeout보다 우선하는 priority가 문서의 등록순 설명에서 빠졌다는 사용자의 문제 제기를 확인했다. 이는 사용자 보고이며 최신 버전에서 수정되었는지 이번 조사에서는 not found. 취득: https://gitlab.com/team-simpy/simpy ; 특정 release의 라이선스 원문 및 ZIP byte는 not found. 이슈를 바탕으로 TAKT에서도 priority와 insertion order를 따로 로그에 남기는 regression case를 만든다. 실제 engine comparator와 문서 불일치 검출에 적합하지만 현장 인과 의미 검증에는 불충분하다.

## 4. 공개 도메인 데이터 및 경진대회 — 물류/시간/평가의 보조 증거

### 4.1 C1: EURO Meets NeurIPS 2022 Vehicle Routing Competition

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, *The EURO Meets NeurIPS 2022 Vehicle Routing Competition*, NeurIPS 2022 Competitions Track, PMLR 220, pp.35–49 (학회 2022, PDF 출판 2023). https://proceedings.mlr.press/v220/kool23a.html ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf . 원문 pp.37–38을 열어 표기와 조건을 확인했다.

| 항목 | 원문/저장소 확인 |
|---|---|
| 데이터 규모 | 공개 정적 250 instances, 미국 식료품 배달 자료 익명화, 고객 200~900명/인스턴스 |
| 동적 입력 | 1시간 epoch, 5~9 epochs, 매 epoch 정적 데이터에서 요청 100개를 샘플링 후 시간창 infeasible 제외 |
| 분리 평가 | 예선 공개 리더보드, 상위 10팀을 새로운 hidden 100 instances로 결선 평가. 전체 결선 원시 hidden 입력 공개 재취득 가능성 not found |
| 입력 | 초 단위 비대칭 도로 주행 시간 행렬, 수요, 용량, 서비스시간, hard time window |
| 목적 | 총 주행시간 최소화, 차량 수 무제한, 각 경로 depot 출발/복귀, 서비스/대기 및 차량 수 자체는 목적에 미포함 |
| 코드 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; controller.py, environment.py, solver.py, instances/, results/, baselines/ |
| 라이선스 | 코드 MIT, instances/ CC BY-NC 4.0: https://raw.githubusercontent.com/ortec/euro-neurips-vrp-2022-quickstart/main/LICENSE . 상업적 이용 가능 여부 별도 검토 필수 |
| 취득/실행 | git clone 후 README의 install.sh, Python/C++ 환경 구성, python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --instance_seed 1 --epoch_tlim 5 -- ./run.sh (seed=1은 본 보고서 예시). --static으로 정적 팔; 전체 byte not found |

규모와 대회 조건의 출처: https://proceedings.mlr.press/v220/kool23a/kool23a.pdf §2–3. 실행 방법, 규약 및 라이선스: https://github.com/ortec/euro-neurips-vrp-2022-quickstart . 공식 대회 결과: https://ortec.github.io/euro-neurips-vrp-2022/ . 대회 종료 후 재현 실험에 사용한다.

[확립/정의] 이 대회 목적함수는 경로 집합 R에 대해

$$C_{VRP}=\sum_{r\in R}\sum_{(i,j)\in r}D_{ij},\quad \sum_{i\in r}q_i\le Q,\quad e_i\le a_i\le l_i.$$

D는 초 단위 주행시간, q 및 Q는 데이터의 수량·용량 단위, a는 서비스 시작시각 [s], e/l은 허용 창 [s]. 원문 §2 기반. 이 값은 TAKT의 총비용이 아니다. 비용으로 전환하거나 fleet cap, 복귀 강제 여부를 바꾸지 않는다. ORTEC 모형은 차량 무제한이므로 실제 TAKT의 트럭 부족·하역/재고 기아·운전 휴식·생산 BOM·지각 장부·30초 동시 사건과 다른 문제다. 대회의 정적 고객 자료가 실제 자동차 물류의 시간 분포라는 주장도 금지한다.

[적용] 이 대회의 controller는 환경이 제공한 observation과 solver action을 분리한다. README는 reset()/step()을 통해 제공된 정보만 solver가 이용하도록 명시한다. 같은 epoch에 관측 가능한 정보가 정책별로 다른지 검사하는 표준형을 제공한다. TAKT에 어댑터를 적용할 때 observation에는 실제로 유효한 재고/차량과 예약만 포함, step에는 원자 commit과 불가능 사유를 포함하도록 새로 정의한다. 공개 요청의 seed를 고정한 동일 입력 실험 구조만 빌리고 최종 물류 장부는 보존한다.

[알려진 제한] 원 논문 설계의 무제한 차량/시간창/요청 재표집은 실제 고정 차량 물류망의 병목을 보존하지 않는다. 원시 GPS/하역 완료/재고 가용 시간자료는 not found. 특정 tie 버그 및 숨은 데이터 접근 사례는 이번 탐색에서 not found. 경쟁 참가 소스 예시 https://github.com/N-Wouda/Euro-NeurIPS-2022 는 동적 배차에서 future request 시나리오를 활용하는 별도 정책이며, 코드 및 데이터의 개별 이용 조건을 점검하지 않아 본 프로젝트에 복사하지 않는다.

### 4.2 C2: BPI Challenge 2019 — 실제 업무 로그, 물리적 로그가 아님

Boudewijn van Dongen (2019), *BPI Challenge 2019*, 4TU.ResearchData v1, https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; 주최측 https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ .

| 항목 | 확인 |
|---|---|
| 다운로드 | DOI의 Files에서 BPI_Challenge_2019.xes 다운로드 |
| 크기 | 728,558,522 bytes, MD5 4eb909242351193a61e1c15b9c3cc814 (4TU 데이터 페이지) |
| 라이선스 | CC BY 4.0 |
| 구조 | 76,349 구매 문서, 251,734 line-item cases, 1,595,923 events, 42 활동, 627 사용자(607 human, 20 batch) |
| 범위 | 2018 구매 처리 업무, 네덜란드 소재 도료·코팅 다국적 기업의 일부 자회사, IEEE XES |
| 알려진 품질 제한 | 사용자 필드 empty/NONE 가능, 금액 변환 및 작은 rounding error, 구매 항목별 다수 입고 기록/청구서; batch 사용자가 처리하는 차단 해제. 출처 동일 |
| 적합 | 문서/품목 단위 그룹, 업무 규칙에 의한 순서와 단순 기록 순서 구별, 동시 timestamp 분석 도구 및 메타데이터 검증 |
| 부적합 | 자동차 트럭 해제, 실제 하역, 물리적 재고 가용 및 배치 시작의 ground truth. 업무 시스템의 입고 기록을 물리 입고 시각으로 간주 금지 |

출처(수치, 라이선스 및 알려진 품질 제약): https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 . 예컨대 3-way matching에도 GR 후 invoice가 필요한 유형과 invoice가 먼저 기록될 수 있는 유형이 있어 조건부 선행 관계를 설정할 수 있다. 다만 동일 구매문서에 여러 품목이 있다는 구조적 연관성을 무시한 독립 표본 해석을 피한다.

[제안] XES 이벤트 로그의 timestamp t_e가 원본 분해능 및 timezone 확인을 통과한 경우에만 다음 계산을 한다. g는 업무 case 혹은 실제 공유 자원 그룹, B는 정해진 시간창, $k=\lfloor(t_e-t_0)/\Delta\rfloor$, $n_{gk}$는 g의 k번째 bin의 이벤트 개수다.

$$f_{tie}(\Delta)=\frac{\sum_{g,k}n_{gk}\mathbf{1}(n_{gk}\ge2)}{\sum_{g,k}n_{gk}}.$$

$$f_{pair}(\Delta)=\frac{\sum_{g,k}\binom{n_{gk}}2}{\sum_g\binom{n_g}2},\qquad n_g=\sum_k n_{gk}.$$

첫 비율은 동일 bin에 적어도 하나의 동료 사건이 있는 이벤트의 비중, 둘째는 같은 그룹 내 모든 비순서쌍 중 동일 bin 쌍의 비중. 단위는 무차원; 분모 0이면 NA. 사건별 missing, 원시 timestamp 동일 비율, precision별 빈도를 별도 보고한다. BPI에서 1/5/15/30초로 재양자화한 실측 값: not found(미실행). 측정 시각이 실제 업무 발생 시각이라는 증거도 not found. 타임스탬프 처리 파이프라인 자체를 시험하는 데이터이며 물류 배포 가중치로 사용하지 않는다.

### 4.3 실제 자동차 자료 검색 결과

BMW Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg에서 동일한 차량 ID·도크·하역 완료·재고 사용 승인·배치 시작·배차 observation을 초 이하/초 수준으로 연결한 공개 로그 또는 공개 paired policies 원장: **not found**. 30초 틱에서 artificial starvation 발생 비율, 물류 비용 손익, 실제 인과 순서 및 부품별 가용 시간 분포에 대한 직접 benchmark도 **not found**. 이는 검색에서 얻지 못했다는 뜻이지 존재하지 않는다는 증명이 아니다. 물류 경쟁/ERP 로그를 대체 ground truth로 사용할 수 없다.

## 5. C3: SimOpt — 공유 기준판과 독립 샘플을 재현하는 통계 실험 자산

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), *SimOpt: A Testbed for Simulation-Optimization Experiments*, INFORMS Journal on Computing 35(2):495–508, https://doi.org/10.1287/ijoc.2023.1273 ; software DOI https://doi.org/10.1287/ijoc.2023.1273.cd .

| 항목 | 확인 결과 |
|---|---|
| 동결 자산 | https://github.com/INFORMSJoC/2022.0011/tree/v2022.0011 ; https://zenodo.org/records/7468744 |
| 크기 | INFORMSJoC/2022.0011-v2022.0011.zip 30.4 MB, MD5 8db9ae6bd93a72ca736bc7f3ece3bf45 |
| 라이선스 | 원 저장소 MIT; Zenodo는 Other (Open)로만 표시. 실제 배포 코드 라이선스 파일을 우선 확인 |
| 구성 | experiments/, results/, scripts/, simopt/, data_farming_experiments/ 등 논문 코드/데이터 snapshot |
| 현재 개발 | https://github.com/simopt-admin/simopt ; https://simopt.readthedocs.io/en/latest/ . 고정 버전 재현과 현재 API를 혼용하지 않음 |
| 실행 예 | snapshot README에서 ProblemSolver("RNDSRCH","CNTNEWS-1")에 n_macroreps=10; n_postreps=200 예시; 데이터/분석 도구와 의존성 안내. 실제 필요한 반복 수라는 뜻 아님 |
| 검증 범위 | streams/substreams/subsubstreams, CRN, solver macroreplication과 독립 postreplication, bootstrap 및 data farming |
| 한계/결함 | 엔진의 same-tick correctness 시험 패키지는 아님; 현행 버전과 논문 snapshot API 변경 가능. 직접 실행 결과 및 본 질문에 해당하는 특정 소프트웨어 버그 not found |

출처: https://github.com/INFORMSJoC/2022.0011 ; https://zenodo.org/records/7468744 ; https://pubsonline.informs.org/doi/10.1287/ijoc.2023.1273 . 프로젝트에서는 통계 보고와 seed manifest 설계의 참조로만 사용한다. SimOpt의 solver macroreplication이 TAKT의 독립적인 물류 실행 시드와 자동으로 같다는 뜻은 아니다.

## 6. 공개 자산을 묶어 만드는 TAKT의 실행 가능한 합성 시험 명세

아래는 연구자가 새로 설계한 시험 데이터와 오라클이며 공개 논문 측정치가 아니다. 기존 일반 보고서의 M1~M12를 단순 복제하기보다 외부 도구들과 서로 비교할 수 있는 수량·timestamp·인과 간선·허용 순서의 작은 재현 레코드를 정의한다. 원리는 Ptolemy tag/depth, PythonPDEVS confluence, DDA ready event, ROSS separate RNG에 기반한다: https://ptolemy.berkeley.edu/ptolemyII/ptII11.0/ptII11.0.1/doc/codeDoc/ptolemy/domains/de/kernel/DEDirector.html ; https://msdl.uantwerpen.be/documentation/PythonPDEVS/examples.html ; https://doi.org/10.1145/3726301.3728416 ; https://ross-org.github.io/announcement/release-8.0.0.html .

### 6.1 수학적 명세와 재현 가능한 순서 선택

물리 시각 t [s], 틱 크기 Δ [s/tick], tag (k,m)에서 k=QΔ(t), m은 무차원 microstep. 실제 engine rounding Q는 not found; fixture는 floor로 명시. 같은 k라는 사실만으로 인과관계나 물리적 동시성을 강제하지 않는다.

사건 집합 E, 의존 DAG G=(E,A), 사건 상태 전이 F_e(S), 선행 e≺f는 실제 선행·생성·계약이 강제하는 간선의 추이 폐쇄다. e∥f는 양방향 선행이 없음. 서로 다른 두 사건이 같은 상태에서 모두 실행 가능할 때

$$K_{ef}(S)=\mathbf{1}\{F_f(F_e(S))\ne F_e(F_f(S))\}.$$

S에는 재고 수량만 아니라 예약, event queue, 장부, 정책 관측, 법규 카운터, 실패 이유, RNG 상태/semantic draw identity를 포함한다. 실행가능성 자체가 달라지면 별도 witness로 포함한다. 물리 인과 위반 순서는 제외하고 공유 자원 경쟁은 별도 conflict로 남긴다. 데이터 의존 분석은 미래에 생성하는 간접 사건도 고려한다(https://doi.org/10.1145/3726301.3728416).

결정론 팔: 준비 집합 R에서 사전 계약된 priority, stable ID로 위상정렬한다. 무작위 팔: independent tie key (engine RNG)와 외생 입력 tape를 분리한다. 정책의 자체 선택 RNG도 별도다. 공통 사건 ID만 A/B 간 동일 tie key를 쓰고, seed가 같다는 이유로 정책별로 달라진 RNG draw consumption을 같은 외생 사건이라고 간주하지 않는다.

균일 ready-set 선택과 모든 선형 확장의 균일 분포는 다르다. 아래 3사건 DAG에서 a≺c, b는 독립:
 
- 가능한 순서 abc, acb, bac 세 가지.
- 매 단계 ready 집합에서 균일 선택: 각각 1/4, 1/4, 1/2.
- 전체 linear extension을 균일하게 표집하면 각각 1/3.

[확립/직접 산술 도출] 작은 DAG에서 이 예제를 exact oracle로 쓸 수 있다. 전체 균일이 필요하면 남은 DAG의 선형 확장 수 L를 이용하여

$$L(G)=\sum_{e\in R(G)}L(G-e),\quad L(\emptyset)=1,\quad P(e\mid G)=L(G-e)/L(G).$$

곱을 전개하면 각 확장 확률은 1/L(G)이다. 큰 DAG에서 비용이 커지므로 제한된 ready-set 무작위 표본의 결과에는 실제 표집 분포를 명시한다. 이는 본 보고서 유도이며 ROSS의 난수 우선권을 균일 전체 확장으로 간주하지 않는다. ROSS 근거: https://ieeexplore.ieee.org/abstract/document/9715459 .

### 6.2 Fixture 데이터와 예상값

모든 데이터는 아래 지정값에서 생성한다. 가격, 시간, 수량은 예시 단위이며 프로젝트 정책의 단가가 아니다. 공통 틱 k=10, Δ=30, 시작 물리 경계 300초. 지정된 사건의 추가 물리 순서가 없는 경우에만 교환한다. horizon은 두 틱 이상 두고, 고정 행동이 불가능해져도 실행을 강제하지 않는다.

| ID | 입력(작은 합성 사례) | 오라클·출력 | 비교 자산 |
|---|---|---|---|
| T01 | a≺c, b∥a,c, 세 사건 | 확장 3개 및 위 확률; 인과 위반 0 | ROSS / 자체 전수 oracle |
| T02 | 공장 A X=0, 공장 B Y=0; 각 1개 독립 입고; 별도 예약·원장 | 두 순서에서 전체 상태·미래 이벤트·장부 동일 | DDA 독립 사건 |
| T03 | 동일 경계 X=0, U: X 1개 사용 승인, C: X 1개 요구, 라인 가용 | 현장 의미가 같은 phase라면 U/C의 단순 삽입순으로 승인 여부가 갈려서는 안 됨. 실제 의사결정이 입고 전이면 정상 대기. 두 해석을 각각 기대값 명시 | PythonPDEVS confluent queue / Ptolemy |
| T04 | 대기 트럭 2대, 도크 1개, 현재 점유 종료와 두 요청 | 선행 예약이 있으면 예약자, 없으면 선언한 중재. 동시 예약 성공 수 ≤1 | Ciw Type I blocking 및 세 단계 |
| T05 | 트럭 1대, 현재 비가용; 동일 경계 합법적 해제와 배차 decision | 관측 phase 이후 가용 후보 hash가 일치해야 함; 불가능 action이면 reject, 이중 배차 0 | ORTEC controller 패턴 |
| T06 | 원인 e가 영지연 자식 f 및 손자 g 생성; 독립 b | e≺f≺g, b의 위치만 변동; 단순 정적 shuffle이 인과를 깨면 실패 | ROSS v8 / Ptolemy microstep |
| T07 | 수량 X=1, 두 배치 각 X 1개 요구 | 최대 1개만 승인; 부분 소비·음수 재고 0, genuine competition과 artificial starvation을 분리 | Ciw / 자체 atomic oracle |
| T08 | 물리 완료 301초, decision 315초, 소비 시점 316초(모두 30초 bin); 별도 대안에서 완료 317초 | 원시 물리 시간이 존재하므로 301→315→316 또는 315→316→317을 강제, 30초 floor 정렬이 어기면 실패; finer resolution에서 비교 | DE tag / 원시 시간 관측 |
| T09 | 동일 시간 horizon 내에서 경계의 due/close, 시간 단가, 미종료 주문 | 기존 원장 규칙의 30초 경계 결과와 일치; 미완료 작지에 새 지각 비용 금지 | 자체 기존 장부 oracle |
| T10 | e당 자식 3개, 깊이 5, root depth=0 | 1+3+9+27+81+243=364 사건/트리(산술), 모든 causal edge 준수. 이 축소 fixture는 논문 원본 Event-Ties-Stress가 아님 | ROSS / DDA |

T03에서 $I=0$이고 실제 물리 경계에 입고 사용 가능하다는 가정 아래, U를 먼저 commit하면 X=1, 이후 C 성공하여 I=0; 반대 단순 검사 순서에서 C가 실패하고 U로 I=1이 된다. C를 다음 30초 경계에서만 재시도하며 기준 장부가 그 틱의 기아를 부과한다는 추가 가정에서 정지 차이는 $c$ [비용단위/30초/라인]. 실제 TAKT의 비용은 not found. T08에서 정밀 시간은 이 fixture가 인위적으로 지정한 것으로, 기존 30초 기록에서 복원한 것이 아니다.

### 6.3 원자적 phase와 비교 팔

동일 tag에서 먼저 immutable snapshot으로 준비 사건의 precondition과 자원 요청을 수집한다. 공장 p·품목 i별 재고 I [개], 도착/승인으로 유효해진 수량 $A$ [개], 승인된 원자 소비 $x_j$ [개, 해당 BOM 품목 소모량]에 대해

$$I'_{pi}=I_{pi}+A_{pi}-\sum_{j\in J_{approved}}x_{jpi}\ge0.$$

승인 집합은 각 BOM 및 가용 재고·라인·트럭·도크·법규 제약을 함께 만족해야 하며, $I'$의 음수 보정으로 불가능한 소비를 숨기지 않는다. 관측 가능한 입고 승인과 해제가 먼저인지 아닌지는 명세로 고정한다. Ptolemy tag 및 DEVS confluence는 실행 구조 참조일 뿐 이 phase의 업무 의미를 자동 결정하지 않는다.

비교 팔의 목적:
- L0 기존 comparator/ledger, L1 안정 ID 위상정렬, L2 별도 tie seed, L3 atomic phase. L3가 정보 또는 가용성 의미를 변경한다면 **명시적 대안**으로 분류.
- 각 팔의 첫 반증은 동일 체크포인트에서 causal DAG의 비교불가능 인접 사건만 교환. 외생 사건 및 payload, 정책 결정, 예약 상태를 고정. 불가능한 행동은 reject 및 최초 precondition 차이를 남긴다. 이후 전체 정책을 다시 호출하는 것은 별도 실험.
- 외생 seed/tape와 결정 시각을 고정한 전체 A/B 재실행에서 30초 및 제안된 15/5/1초를 교차한다. 기존 시간표가 틱만 제공하면 경계 정렬 팔과 숨은 sub-tick offset 스트레스 팔을 분리한다. 1초 진실 모형은 not found.
- 동일 물리 horizon 743,400초에서 틱 수 24,780/49,560/148,680/743,400은 내부 입력에서의 산술 결과. 정책 호출 cadence·운전/휴식 기준을 초로 보존. **엄격한 주 비교**에서는 정지 비용 평가와 작지 지각의 반올림·종료 경계를 기존 30초 원장 그대로 적용. 더 세밀한 물리 적분은 별도 원장 대안. 외생 수요, 초기 재고, 적재, 법규, 비용 정의를 유지하고 불가능한 행동을 강제하지 않는다.

## 7. 성과 차이와 불확실성 — 공개 실험 자산에서 가져올 기록 방식

아래 정의는 사용자 조건과 기존 보고서의 계약을 보존하며, SimOpt의 실험/후속 평가 분리와 경진대회의 개발/숨은 확인 표본 분리를 참고해 도출한 것이다. https://doi.org/10.1287/ijoc.2023.1273 ; https://proceedings.mlr.press/v220/kool23a.html .

기준 A, 후보 B의 동일 독립 외생 seed s, 층 h(판/부하/희귀 고장 등), tie replicate r, 해상도 Δ에 대해

$$D_{hsr\Delta}=C_A-C_B,\qquad O_{hsr\Delta}=100(OTIF_B-OTIF_A).$$

C는 기존 전체 원장 [비용단위], OTIF는 horizon 내 due인 작지 중 due까지 완료된 작지 수/해당 작지 수, O는 percentage points. 분모 0은 NA로 남긴다. 기존 지각 ledger는 close마다 $r_j q_j\max(0,k_{close,j}-k_{due,j})$이며 $r_j$는 [비용단위/개/30초], q는 [개], k는 30초 틱. close하지 않은 작지에 비용을 추가하지 않는다. 지각 backlog는 진단용 별도 기록.

같은 s의 허용 순서 표본에서 $D_{min},D_{max}$, $R=D_{max}-D_{min}$ [비용단위], $p_-=\#\{r:D<0\}/m_{hs}$를 저장한다. 표본 극값은 전체 극값이 아니고, $p_-$는 선언한 순서 분포의 조건부 추정이지 현실 빈도가 아니다. $D_{min}<0<D_{max}$이면 관찰 범위에서 순서 불변 우위 주장은 반증된다. 평균 우위는 그 사실만으로 반드시 반증되는 것은 아니며 평균/하방 위험을 다시 판단한다.

인공 기아는 실제로 입고 사용·해제가 유효해야 한다는 명세 및 합법적인 snapshot에서만 확정한다. $B^{art}=\sum_{p,k}30\,\mathbf{1}(\text{only-order starvation at }p,k)$ [line-seconds]. 한 라인·틱에서 여러 원인을 중복 합산하지 않는다. 아직 물리 명세가 불명확하면 artificial이라고 확정하지 않고 order-sensitive block으로 기록한다. 신규 blocked 작지, 법규 위반은 기존 판정 계약 그대로 집합 차이로 기록한다.

### 7.1 모집단, 공유 baseline 및 희귀 원인

독립 단위는 사전 정의된 외생 시드 block(같은 seed를 여러 판에서 공유한다면 그 전체 block). tie seed 반복, 해상도, 같은 판의 수천 사건, 공유 baseline 팔을 독립 관측으로 계산하지 않는다. 시험용 공개 데이터의 고객 수, event 수, 논문의 LP 수는 모두 TAKT 배포 표본 크기와 다르다.

각 h에서 독립 외생 반복 수 n_h, 각 s 내 tie 반복 수 m_hs라 하면

$$Z_{hs}=m_{hs}^{-1}\sum_r D_{hsr},\quad \bar Z_h=n_h^{-1}\sum_s Z_{hs},\quad \hat\theta=\sum_h w_h\bar Z_h.$$

w_h는 배포 층의 사전 가중치, 합 1. 과대표집한 희귀 고장 비중을 w로 사용하지 않는다. 가중치 not found이면 층별 조건부 결과 및 명시적인 동일 판 가중 benchmark estimand만 보고한다. 반복 횟수가 다른 경우에도 seed별 평균을 동일 단위로 취급한다. 독립 층이면 $\widehat{Var}(\hat\theta)=\sum_h w_h^2 s_h^2/n_h$, $s_h^2$는 Z의 표본분산 [비용단위²]. 동일 seed를 여러 층에 공통 사용하면 그 block의 전체 벡터를 통째로 resample하고 공분산을 보존한다. 표준 CI는 독립 seed 차이 분포에 대한 paired t CI 또는 독립 block bootstrap; 작은 표본과 비대칭은 명시한다. 근거: 기존 보고서의 통계 출처 https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm ; https://online.stat.psu.edu/stat506/Lesson06 ; 공개 bootstrap/CRN 구현 https://doi.org/10.1287/ijoc.2023.1273 .

같은 A를 B1/B2에 재사용할 때 두 차이의 공분산은 일반적으로 0이 아니다(공분산 선형성). 따라서 동일 baseline_id 및 seed block별 벡터 전체를 보관한다. 선택 과정에서 본 seed는 탐색용, 새로운 확인 seed는 독립 확인용. 여러 후보 중 최우수 선택을 같은 표본의 CI만으로 정당화하지 않는다. 실제 n, 분산, 층 비중, 판정 마진은 not found.

### 7.2 등록해야 할 실행 매니페스트와 공개 가능한 결과

| 파일 형식(제안) | 필드 |
|---|---|
| artifact_manifest.json | source URL, author/year/venue, tag/DOI, sha256/MD5, code/data license, size_bytes, dependency lock, machine, build command, run command, observed vs reported result |
| events.jsonl | board, seed_block, tie_seed, tick, physical_ts_if_observed, microstep, stable_id, parent_ids, read/write keys, legal preconditions, snapshot hash, order key, before/after hash |
| decisions.jsonl | policy, decision_id, observer phase, eligible set, observation hash, action hash, commit verdict, reject reason |
| counterexample.json | checkpoint hash, exogenous tape hash, same action hash, admissible permutation pair, first divergence, physical contract, ledger diff, blocked ID, regression expected result |
| runs.csv | h, s, r, Δ, arm, baseline_id, ledger_version, legal_version, horizon_s, decision cadence, raw costs by component, OTIF numerator/denominator, new blocks/legal violations, elapsed wall s, peak memory |
| inference.csv | target population, strata w, independent cluster n, tie reps, estimand, estimate, CI/level, denominator, multiple comparison plan, scope, sign flip witness, verdict |

공개 자산 라이선스와 실제 프로젝트 데이터 공개 권리는 별개다. 원시 사내 트럭 식별자·공장 계약·비용을 외부로 게시하지 않는다. 공개 가능한 합성 fixture와 입력 해시, 검증 규약 및 집계만 별도 배포하고 공개 원본 데이터를 재배포할 때 해당 조건을 확인한다.

## 8. 우선 재사용 순서 및 검증 완료 조건

[제안] 우선순위는 엔진 교체가 아니라 저비용 재현과 반증이다.

| 순서 | 실행 목표 | 완료 오라클 |
|---|---|---|
| 1 | v4 SIGSIM-PADS artifact를 고정, tandem queue 및 ready-event 결과 확인 | 논문 Table 2 및 순서 비교 재생성, 환경/시간/실패 기록; 저자의 배지와 자체 성공 여부를 분리 |
| 2 | ROSS v8/ROOT-Sim 비교 및 PythonPDEVS, Ciw, Ptolemy의 작은 사례 | causal edge 위반 0; T01 확률 정확 검산, T02 교환성, T03~T07 물리 의미별 기대값. 버그를 버전별 회귀 witness로 보관 |
| 3 | ORTEC controller와 SimOpt 패턴의 독립 runner | 동일 입력 tape·observation contract, 개발/확인 split, baseline 공유와 nested seeds를 명시 |
| 4 | TAKT 기존 기준판 무변경 계측, 비교불가능 사건만 순서 교환 | 계측 on/off 원장 일치, 고정 행동의 최초 차이 재현, 신규 불가능 행동을 강제하지 않음 |
| 5 | 기존/무작위/atomic 및 30/15/5/1초 짝 실험 | 기존 계약 기준 신규 blocked/위법 0, 부호 및 CI 검증, 원래 판정 마진 적용. 강건성 실패시 정책 개선 승격 보류 |
| 6 | BPI 로그를 이용한 timestamp 파이프라인의 보조 시험 | 데이터의 precision/missing/분모 공개; 실제 물류 tie 분포의 추정에는 사용하지 않음 |

실행 비용은 WSC 2025와 PADS 2025의 재현 시간이나 병렬 speedup을 그대로 TAKT에 적용하지 말고 각 모델, 순서 알고리즘, 로그, finer resolution별 wall time을 측정한다. 외부 벤치마크의 합격은 엔진 부품 수준의 확인이고 실제 업무의 타당성 검증은 별도다.

## 9. 확인되지 않은 것 및 한계

| 요구 | 상태 |
|---|---|
| 2021 ROSS Event-Ties 및 Stress 실험 원본 코드와 raw CSV | not found. PHOLD, ROSS v8, DDA torus 별도 코드 및 논문 알고리즘만 확인 |
| 2023 ROOT-Sim E-TIES 원본·raw 그래프, PR #95의 재현 가능한 최소 입력 | not found. PR 본문과 merge 시각만 확인 |
| Carboni 2019 원본 PythonPDEVS 모델·수치 데이터 | not found |
| MOOSE 2007 현재 실행 가능한 공개 소스/패키지 | not found. 연구실 프로젝트 설명 https://net.cs.uni-bonn.de/wg/cs/projects/simultaneous-events/ 및 논문 https://doi.org/10.4108/nstools.2007.2019 만 기존 근거 |
| 30초 자동차 인바운드 물류의 실제 세밀 로그, 인공 기아 발생률과 부호 반전 | not found |
| 자동차 물류 순서 처리 전용 공개 경진대회 | not found. ORTEC 대회는 동적 VRPTW로 목적과 제약이 다름 |
| 각 package의 완전한 defect 목록 및 공개 데이터의 직접 측정 | not found. 확인한 특정 이슈/제약만 기록. 설치/재실행/통계 분석 자체 미수행 |
| 모든 소스의 정확한 ZIP 크기·라이선스 | 표에 not found로 명시. WSC 2025 DDA의 GitHub CC0/Zenodo CC BY 차이는 자동 통합하지 않음 |
| 실제 현장 순서 분포, 독립 배포 층 비중, 표본 크기 및 정책 판정 계약 수치 | not found |

검색 범위: 지정 논문 및 저자/기관 기록, GitHub/공식 릴리스와 소스, Zenodo, ACM/IEEE/WSC/PMLR, 공개 경진대회, 4TU.ResearchData. 검색어는 discrete-event simulation simultaneous events benchmark, ROOT-Sim E-TIES, ROSS Event-Ties, ready-event discovery artifact, DEVS confluence, Ptolemy DE microstep, simulation optimization testbed, dynamic VRP competition, logistics event log 등을 사용했다. 체계적 전수 검색이 아니다. 외부 실험은 실제로 실행하지 않았고 프로젝트의 정책 효과 판정도 수행하지 않았다. 제안한 fixture, stage/순서 분포, 15/5/1초 해상도와 artifact 우선순위는 연구자의 선택이지 사용자의 확정 설계가 아니다.

## 10. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL (최종 표)

| 권고 | 이 관점에서 바뀌는 것 | 출처 URL |
|---|---|---|
| R1 | 논문 서술 대신 독립 실행순서/의존성 검출의 동결 artifact를 먼저 채택 | https://doi.org/10.1145/3726301.3728416 ; https://zenodo.org/records/15232662 |
| R2 | 실제 ROSS 비교 모델과 CSV runner를 성능/정확성의 별도 재현 자산으로 등록 | https://zenodo.org/records/17808288 ; https://github.com/ejensODU/DDA-PDES_Simulator_Framework |
| R3 | 별도 순서 RNG, 영지연 causal tie 및 기준 PHOLD를 코드 수준 검사 | https://github.com/ROSS-org/ROSS/releases/tag/v8.0.0 ; https://ross-org.github.io/announcement/release-8.0.0.html |
| R4 | comparator version과 bug witness를 증거 카드에 포함, 문서만 믿지 않음 | https://github.com/ROOT-Sim/core/pull/95 ; https://gitlab.com/team-simpy/simpy/-/issues/122 |
| R5 | DEVS confluent·tag/microstep·큐 경쟁을 cross-engine fixture로 삼음 | https://msdl.uantwerpen.be/documentation/PythonPDEVS/examples.html ; https://github.com/iscar-ucm/xdevs.py ; https://ptolemy.berkeley.edu/ptolemyII/ptII11.0/ptII11.0.1/doc/codeDoc/ptolemy/domains/de/kernel/DEDirector.html ; https://github.com/CiwPython/Ciw/blob/master/ciw/simulation.py |
| R6 | 실제 결정 snapshot/controller를 policy와 분리, 고정 action 재생과 전체 재실행 구분 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1145/3726301.3728416 |
| R7 | 공개 물류 입력을 활용하되 NC 라이선스와 무제한 차량·다른 목적함수를 분리 | https://proceedings.mlr.press/v220/kool23a/kool23a.pdf ; https://raw.githubusercontent.com/ortec/euro-neurips-vrp-2022-quickstart/main/LICENSE |
| R8 | 실제 ERP timestamp 품질을 별도 데이터에서 시험하고 물리 기아율 추정에 오용 금지 | https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| R9 | seed block/공유 baseline/확인 표본 및 분석 코드를 동결, 희귀 원인 층 비중과 CI 분리 | https://zenodo.org/records/7468744 ; https://doi.org/10.1287/ijoc.2023.1273 ; https://online.stat.psu.edu/stat506/Lesson06 |
| R10 | 기존 원장·법규·수요·판정 cadence를 보존하며 허용 순서만 바꾸고 finer resolution에서 반증; 임의 순서의 부호 반전/신규 차단은 승격 보류 | https://ieeexplore.ieee.org/abstract/document/9715459 ; https://doi.org/10.4108/nstools.2007.2019 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X022/webgpt.md |
