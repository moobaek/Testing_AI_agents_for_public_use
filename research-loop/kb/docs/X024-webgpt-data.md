---
id: X024-webgpt-data
question_id: X024
domain: dispatch-loading
source: webgpt-data
title: 동시 배차의 군집 쏠림 억제
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #24 — 개별 점수의 문제가 아니라 여러 차량이 같은 부족 신호에 동시에 반응하는 구조가 쏠림을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X024 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X024 연구 보고서 — 동시 배차의 쏠림을 검증할 재사용 가능한 증거와 시험 자산

조사일: 2026-11-28. 관점: 공개 데이터, 벤치마크, 오픈소스, 재현 패키지 및 경진대회. 일반 채팅에서 웹 검색, 공개 논문·데이터 설명·저장소 소스 확인, 독립 최소 모형 직접 실행을 수행했다. Deep Research는 사용하지 않았다.

## 0. 결론과 범위

**같은 점수의 정확성과 여러 배차 결정의 합성 정확성은 별개다. 그러나 TAKT에 실제 문제가 존재하는지는 공개 큐 연구만으로 판정할 수 없다.** 이번 관점에서는 이 가설을 검증할 수 있는 공개 자산을 세 종류로 분리한다. (i) 의도와 확정 사이의 경합을 재현하는 알고리즘 코드 및 합성 큐, (ii) 실제 부하의 군집성과 시간 구조를 재생하는 공개 클라우드 기록, (iii) 배차 방식이 달라져도 모든 정차점에서 운송의 물리·시간 타당성을 지켜야 한다는 것을 검증하는 물류 데이터. 세 종류를 동일한 실증 자료처럼 취급하지 않는다.

기존 일반 조사 파일을 GitHub 플러그인으로 읽었다. 경로 및 판본: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md (읽은 blob SHA 1d111e1874d7497f4c8abc2de9a7ee9821edd3cc). 기존 보고서는 TWF, LSQ, 지연 큐 이론, 원자성, LSQ C++ 코드, Google/Alibaba 자료, Li–Lim, A/B/C 실험 및 진동 지표를 이미 다뤘다. 그 내용을 다시 개관하기보다 **Sparrow 원본 시뮬레이터, PReQuaL·JIQ·C3의 추가 재현 단서, Ciw, Azure 호출 추적, DeathStarBench, 축중·3차원 적재 인스턴스, 트레일러·환적 인스턴스, EURO meets NeurIPS 동적 VRP 검증 환경**으로 보완한다.

[내부 조건] EU-LEIPZIG 24,780틱, 1틱=30초, 약 8.6일, BOM 모든 부품 충족 조건, 재고 수량 중심 표현, 기존 정지·지각·차량·보유 비용, 기존 정시율과 동일 시드 짝 비교를 유지한다. 제공된 프로젝트 브리프는 잠정 내부 보고다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md . 실제 배차 구현의 원자성, 예약 조회 순서, 실제 축중 검사와 트랙터 스왑 지원 여부는 이번에 확인하지 않았다: **not found**.

판정의 용어:
- [확립] 명시된 논문 모형의 정리 또는 원저자가 보고한 실험 결과. 외부 환경에서 자동으로 성립한다는 뜻이 아니다.
- [관행] 공개 구현에 실제로 존재하는 코드·문서의 행위.
- [가설] TAKT의 메커니즘에 대한 반증 가능한 명제.
- [제안] 이번 보고서의 자체 계산, 입력 변환, 시험 및 판정 계약. 외부 측정치가 아니다.
- [not found] 이번 검색에서 찾지 못했거나 파일 내부까지 확인하지 못한 자료. 없다는 존재론적 결론이 아니다.

재사용 가능성은 별도 표시한다. R1=코드·입력 공개 및 사용 조건 확인; R2=데이터 또는 코드의 일부만 확인; R3=논문 실험 조건만 공개 확인. R1도 독립적인 원 논문 재현 완료라는 의미는 아니다. 데이터의 라이선스와 논문의 공개 열람 여부, 소프트웨어의 라이선스는 분리한다.

## 1. 시드 논문 검증과 재사용 빈칸

| 시드 | 원저자·연도·발표처 및 원문 URL | 재현 관점에서 확인된 내용 | 빠진 자료 |
|---|---|---|---|
| S1 | Guy Goren, Shay Vargaftik, Yoram Moses. Distributed Dispatching in the Parallel Server Model. IEEE/ACM Transactions on Networking, 2023(온라인 2022). https://ieeexplore.ieee.org/abstract/document/9953976 ; https://doi.org/10.1109/TNET.2022.3220931 ; https://arxiv.org/abs/2008.00793 ; 선행 DISC 2020 https://doi.org/10.4230/LIPIcs.DISC.2020.14 | Tidal Water Filling(TWF)의 다중 배차자 동시 의사결정 모형. 정확한 공통 정보가 독립적으로 사용될 때 집중될 수 있어 서로의 신규 부하를 고려하는 확률 배분을 시험 | 원저자 실행 가능 전체 코드, 명시된 코드 라이선스, 실험별 원시 CSV 및 반복 신뢰구간: not found |
| S2 | Shay Vargaftik, Isaac Keslassy, Ariel Orda. LSQ: Load Balancing in Large-Scale Heterogeneous Systems With Multiple Dispatchers. IEEE/ACM Transactions on Networking 28(3), 2020. https://ieeexplore.ieee.org/abstract/document/9051660 ; https://doi.org/10.1109/TNET.2020.2980061 ; https://arxiv.org/abs/2003.02368 | 국소 추정 오차가 기댓값에서 유계이고 정리의 나머지 조건을 만족할 때 강한 안정성; 합성 실험 소스 MIT: https://github.com/LocalShortestQueue/LocalShortestQueue ; https://github.com/LocalShortestQueue/LocalShortestQueue/blob/master/LICENSE | 실제 운영 다중 배차 trace와 모든 그래프의 원자료: not found. 이 보고서에서 원 코드 빌드하지 않음 |
| S3 | David Lipshutz. Open Problem—Load Balancing Using Delayed Information. Stochastic Systems 9(3), 305–306, 2019. https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045 ; https://doi.org/10.1287/stsy.2019.0045 | 메시지 전달 지연과 실제 경로 이동 지연을 구분. 지연 정보 JSQ의 진동이 연구 문제임을 확인 | 범용 안정 지연 경계, 엔진에 그대로 쓸 실험 데이터·코드·라이선스: not found |

접근 제한: IEEE 시드 직접 페이지의 전체 본문 열람은 오류가 있었고 공개 저자판 및 서지 메타데이터로 확인했다. S3도 공개 서지·본문 단서를 이용했다. 시드 자료의 모든 실험을 재현했다고 주장하지 않는다. 기존 보고서의 상세 이론을 우선 참고하고, 이번에는 무엇을 재사용할 수 있는지를 검증한다.

## 2. 직접 가져올 수 있는 다중 배차·큐 알고리즘 자산

### 2.1 Sparrow — 배치 표본, 늦은 결합, 취소를 비교하는 실행 소스 (R1)

Kay Ousterhout, Patrick Wendell, Matei Zaharia, Ion Stoica, 2013, Sparrow: Distributed, Low Latency Scheduling, ACM SOSP. 논문 https://sigops.org/s/conferences/sosp/2013/papers/p69-ousterhout.pdf ; https://doi.org/10.1145/2517349.2522716 . 공개 코드 https://github.com/radlab/sparrow .

[확립: 저자 실험] 여러 작업을 구성하는 병렬 태스크에 대해 단순 표본 추출이 모두의 시작을 보장하지 못하고, 표본을 보낸 뒤 실제 자원이 비는 순간 작업을 결합하는 late binding을 비교한다. 저자는 110대 머신 실험에서 TPC-H 성능이 이상적인 스케줄러의 12% 이내라는 결과와, 특정 실험에서 배치 표본만 적용한 것 대비 late binding이 중위 작업 응답시간을 최대 45% 개선한 결과를 보고했다. 이 수치는 저자 설정에 한정한다. 원문 위 URL; PDF 화면 조회는 실패했으나 공개 본문 텍스트를 읽었다.

[관행: 소스 직접 확인] GitHub의 소스 및 디렉터리를 확인했다. 저장소는 보관(archived) 상태이며 Apache License 2.0이다. 해당 파일 상단에도 라이선스가 명시된다. https://github.com/radlab/sparrow ; https://www.apache.org/licenses/LICENSE-2.0 ; https://api.github.com/repos/radlab/sparrow/contents/simulation .

| 파일/환경 | 직접 확인한 크기/설정 | 재사용 목적 및 제한 |
|---|---|---|
| https://github.com/radlab/sparrow/blob/master/simulation/run_simulation.py | 2,756 bytes, blob 468843811506408b6e970f78241373ea3754e205; NUM_JOBS=10,000; EXP_JOBS; 부하 0.1, 0.3, 0.5, 0.7, 0.8, 0.9, 0.95 | centralized/random/per-task/batch/cancellation/multiget 비교의 진입점 |
| https://github.com/radlab/sparrow/blob/master/simulation/simulation_multi.py | 11,233 bytes, blob bd29ba8d2c16783dab508b2b8e95b8e8aafe3de9; TOTAL_WORKERS=10,000; SLOTS_PER_WORKER=4; TASKS_PER_JOB=100; MEDIAN_TASK_DURATION=100; NETWORK_DELAY=0.5; PROBE_RATIO=2 | 모델 시간 단위의 상수; 이 값을 TAKT의 초나 틱으로 직접 변환하지 않는다 |
| https://github.com/radlab/sparrow/blob/master/simulation/simulation_batch.py | 10,193 bytes | batch sampling과 per-task 비교 |
| https://github.com/radlab/sparrow/blob/master/simulation/simulation_cancellation.py | 16,010 bytes | 중복 probe와 취소의 회귀 시험 출발점 |
| https://github.com/radlab/sparrow/blob/master/simulation/simulation_centralized.py | 6,773 bytes | 중앙 방식 참조 |
| https://github.com/radlab/sparrow/blob/master/simulation/test_simulation_cancellation.py ; https://github.com/radlab/sparrow/blob/master/simulation/test_simulation_multi.py | 2,330 및 3,001 bytes | 기존 회귀 시험 사례; 테스트 전체 실행 여부: not found |

위 bytes는 이번 GitHub 디렉터리 메타데이터 기준이며 논문 데이터셋 크기가 아니다. 전체 체크아웃 크기: not found.

획득: git clone https://github.com/radlab/sparrow.git 후 simulation 디렉터리 확인. 원본의 Python 2식 Queue import와 print 문법이 실제 소스에 남아 있어 현대 Python 환경에서 무수정 동작을 전제할 수 없다. 격리 환경으로 원 실행을 보존하고 별도 이식 버전의 출력을 비교할 것. 의존성 고정, 원 난수 시드 전체 및 원 그림을 생성한 데이터: not found. 이번에는 코드만 확인했고 전체 실행은 하지 않았다.

[제안] Sparrow의 probe를 후보 적재 가능성 질의, late binding을 최종 예약 재검증, cancellation을 실패한 후보 예약 해제에 대응시킨다. 단, 트럭은 서버 요청처럼 즉시 취소·이동하지 못하므로 취소는 실제 출발 전과 확정 이후를 구분해야 한다. 이 코드는 다중 작업 분배를 테스트할 수 있으나 부품 kit, 실제 이동, 트레일러, 축중, 운전자 휴식 및 기존 비용을 검증하지 않는다. 개별 배차자 ID가 원 시뮬레이터의 모든 실험에서 독립 추적되는지는 not found. 필요한 ID와 사건 순서는 새 어댑터에서 기록한다.

### 2.2 JIQ — 공평한 요청 배분을 전제하는 기준의 반례 (R3)

Mark van der Boor, Sem C. Borst, Johan S. H. van Leeuwaarden, 2017, Load Balancing in Large-Scale Systems with Multiple Dispatchers, IEEE INFOCOM. https://research.tue.nl/en/publications/load-balancing-in-large-scale-systems-with-multiple-dispatchers/ ; https://doi.org/10.1109/INFOCOM.2017.8057012 .

[확립: 논문 모형] Join-Idle-Queue에서 idle server가 배차자에 토큰을 배포하는 방식은 배차자별 유입이 균등하다는 조건과 관련이 있다. 다중 배차자의 유입이 불균등하면 전체 부하에 여유가 있어도 차단 또는 대기 성능이 악화될 수 있다. 저자는 토큰을 배차자별 유입에 비례해 배포하거나 배차자 사이에 토큰을 교환하는 개선을 분석한다. 유효 조건은 논문이 정의하는 대규모 서버 극한 및 시스템 모형이다.

획득: DOI 또는 대학 공개 연구기록에서 논문을 찾고 공개된 모형으로 독립 generator를 작성한다. 공식 실행 저장소, raw traces, 코드 라이선스, 데이터 크기: **not found**. 논문 접근 가능 여부를 코드 재사용 권리로 확대 해석하지 않는다. [제안] TAKT에서 공장 A 담당 배차자와 B 담당 배차자의 유입률이 다른 조건을 합성 큐에 추가한다. 동일 차량 가용 토큰이 지역별로 고립되면 나타나는 대기 현상과 동일 임계 품목에 겹치는 예약은 다른 메커니즘이므로 구분한다.

### 2.3 PReQuaL 및 C3 — 관측된 부하보다 진행 중 작업을 함께 보는 추가 근거 (R3/R2)

- Anthony Wydrowski, Jon Kleinberg, Stephen M. Rumble, Mark Archer 등 원문 저자 표기 참조, 2024, Load Is Not What You Should Balance: Introducing PReQuaL, USENIX NSDI. https://www.usenix.org/conference/nsdi24/presentation/wydrowski ; https://research.google/pubs/load-is-not-what-you-should-balance-introducing-prequal/ . [확립: 해당 서비스 실험] 비동기 probe를 재사용하면서 추정 지연 및 진행 중 요청을 이용하는 방식으로 성능을 보고한다. 실제 운영 환경의 결과이지만 서버 측 측정값을 물류 시간이나 적재량으로 그대로 환산할 수 없다. 원 운영 trace, 공식 독립 실행 코드, 정확한 파일 크기 및 라이선스: not found. 공개 논문·발표로 획득. 원문 수치 전체의 재검산은 하지 않았다.
- Lalith Suresh, Marco Canini, Stefan Schmid, Anja Feldmann, 2015, C3: Cutting Tail Latency in Cloud Data Stores via Adaptive Replica Selection, USENIX NSDI. https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/suresh ; 저자 공개판 https://schmiste.github.io/c3-nsdi15.pdf . Cassandra 및 클라우드 실험에서 적응형 replica 선택을 평가한다. 관련 구현 사례: Elasticsearch adaptive replica selection 공식 문서 https://www.elastic.co/docs/reference/elasticsearch/rest-apis/search-shard-routing 및 개발자 설명 https://www.elastic.co/de/blog/improving-response-latency-in-elasticsearch-with-adaptive-replica-selection . [관행] 응답 시간·서비스 시간·검색 큐를 함께 고려한다. C3 논문 실험과 Elasticsearch 구현의 구성요소가 동일한 전체 재현 패키지인 것은 아니다. C3 원본 실행 패키지, raw traces, 해당 패키지 라이선스 및 bytes: not found. Elasticsearch 전체 배포물의 라이선스와 C3 논문/구현의 라이선스를 혼동하지 말 것; 사용할 특정 버전의 파일별 라이선스 재확인 필요.

이 자료들은 오래된 평균값만 보는 정책을 피하고 진행 중 예약 또는 요청을 별도로 세는 설계의 근거가 된다. 다만 저자들이 TAKT의 kit 가치를 검증했다거나 물류의 도크 충돌에 대한 안정성 경계를 얻었다는 주장은 **not found**.

### 2.4 Ciw — 기존 FIFO·큐 측정을 검산할 독립 라이브러리 (R1)

G. I. Palmer, V. A. Knight, P. R. Harper, A. L. Hawa, 2019, Ciw: An open-source discrete event simulation library, Journal of Simulation 13(1), 68–82. https://doi.org/10.1080/17477778.2018.1473909 . https://github.com/CiwPython/Ciw ; 문서 https://ciw.readthedocs.io/en/latest/Guides/Routing/join_shortest_queue.html ; https://ciw.readthedocs.io/en/latest/Reference/routers.html .

획득: pip install ciw 또는 공개 저장소 체크아웃; MIT 라이선스(저장소 명시). 버전 고정 후 Python, Ciw 및 RNG 버전 manifest를 남긴다. 문서 예시는 3개 노드, seed 0, 시간 80, 지수분포 도착 및 서비스율 10, 25, 6, 8을 사용한다(노드별 설정은 원 예시 확인). 전체 설치 bytes 및 원 논문 전체 실험 입력 다운로드: not found. 이번에는 문서만 확인했다.

[관행] 문서상 JoinShortestQueue는 대기 중인 수를, LoadBalancing은 서비스 중인 수도 포함하는 수를 이용하는 별도 라우터다. 동점 처리 설정도 확인할 필요가 있다. 이 차이는 TAKT에서 예정 입고와 실제 실물 재고를 혼용하지 않도록 하는 좋은 검산 사례다. 기본 순차 라우터가 의도적으로 오래된 공통 스냅샷을 구현한다는 증거는 not found. B/C는 별도 라우터 또는 외부 재생기로 작성한다. 설치한 버전의 알려진 버그 목록 전체는 이번에 검증하지 않았다.

[제안] 먼저 단일 M/M/1 기준으로 입력률 λ [job/시간], 서비스율 μ [job/시간], ρ=λ/μ<1일 때의 정상상태 검산을 한다. 기하 정상분포 p_n=(1−ρ)ρ^n을 합하면 평균 시스템 내 작업 수 L=ρ/(1−ρ), Little 관계 L=λW에서 평균 체류시간 W=1/(μ−λ)이다. 이는 무한 FIFO, 독립 지수 도착·서비스, 정상상태라는 정의로부터 얻는 기준값이지 Ciw에서 측정한 수치가 아니다. 유한 런 및 다중 목적지에서는 초기 과도와 종료 잔여를 별도 표시한다. 참고 구현·정의: 위 Ciw 문서/논문.

### 2.5 자산 선택과 코드 재현 우선순위

| 우선 | 자산 | 증거의 역할 | 사용 전 검증 |
|---|---|---|---|
| P0 | Sparrow (Apache-2.0) | 중앙·배치·취소를 비교하는 소형 외부 오라클 | 보관 코드 빌드 및 Python 버전, 단위와 seed 일치. https://github.com/radlab/sparrow |
| P0 | Ciw (MIT) | 서비스·대기·동점 의미론, 기본 큐 검산 | 버전 고정, in-service 포함 여부. https://github.com/CiwPython/Ciw |
| P1 | 기존 LSQ (MIT) | 다중 배차의 합성 참조 | 기존 보고서의 코드를 활용, 이번 별도 재현 미수행. https://github.com/LocalShortestQueue/LocalShortestQueue |
| P2 | TWF/JIQ/PReQuaL/C3 | 조정 설계 및 반례의 원천 | 구현·원자료 라이선스 not found인 곳은 독립 구현과 실험조건 기록. https://arxiv.org/abs/2008.00793 ; https://doi.org/10.1109/INFOCOM.2017.8057012 ; https://www.usenix.org/conference/nsdi24/presentation/wydrowski ; https://www.usenix.org/conference/nsdi15/technical-sessions/presentation/suresh |

## 3. 공개 실부하 추적과 재생 가능한 부하 발생기

클라우드 호출이나 서버 작업은 물류 실물 요청이 아니다. 이번 보고서에서는 공개 trace의 원래 의미를 유지한 별도 큐 실험과, 명시적 변환으로 물류 스트레스 입력을 만드는 대안 실험을 구별한다. 기본 E0/A/B/C 물류 비교에서 기존 외생 수요를 바꾸지 않는다.

### 3.1 Azure Functions invocation trace 2021 (R1: 문서와 데이터 링크)

Yanqi Zhang, Íñigo Goiri, Gohar Irfan Chaudhry, Rodrigo Fonseca, Sameh Elnikety, Christina Delimitrou, Ricardo Bianchini, Faster and Cheaper Serverless Computing on Harvested Resources, ACM SOSP 2021. 논문 https://www.microsoft.com/en-us/research/publication/faster-and-cheaper-serverless-computing-on-harvested-resources/ ; 데이터 명세 https://github.com/Azure/AzurePublicDataset/blob/master/AzureFunctionsInvocationTrace2021.md .

획득: https://github.com/Azure/AzurePublicDataset/raw/master/data/AzureFunctionsInvocationTraceForTwoWeeksJan2021.rar . 명세 revision 1, 2021-11-30. 데이터는 CC-BY Attribution License로 공개됨. 라이선스 https://github.com/Azure/AzurePublicDataset/blob/master/LICENSE . 2021-01-31부터 2주간의 호출 기록. 원시 바이너리 크기 및 정확한 전체 행 수: not found (GitHub 텍스트 도구로 바이너리 열람 불가, 다운로드·압축 해제하지 않았음).

[관행: 명세 직접 확인, blob 9d488471260ced285b60f50e7613964481154ef0]

| 필드 | 원 뜻 | 사용상의 주의 |
|---|---|---|
| app | 암호화된 application ID | 실제 조직·공장 ID 아님 |
| func | 암호화된 function ID | app 안에서만 유일; 복합키 필요 |
| end_timestamp | 호출 종료 타임스탬프, 상세 명세 초 | 실제 생산 기록의 타임스탬프가 수정되었음 |
| duration | 호출 길이, 상세 명세 초 | 큐에 머문 시간과 순수 처리 시간을 분리할 정보 없음 |

상세 명세 URL 위 참조. 단위 유의: 저장소 루트 README의 설명과 상세 명세의 단위 표기가 일치하지 않는 부분이 있다. https://github.com/Azure/AzurePublicDataset/blob/master/README.md . 상세 명세와 샘플 및 실제 파일의 연속성·값 범위를 교차 검증하고, 변환 전 단위 판정을 manifest에 기록할 것. 타임스탬프 변경이 원래 동시성·순서에 미친 정확한 변환과 보존 성질: not found. 따라서 운영 실제 incast 빈도를 직접 추정할 자료로 쓰지 않는다.

[제안] 상세 명세 초 단위를 확인한 뒤 s_i=end_i−duration_i, t_i=floor((s_i−s_0)/30) [TAKT 틱]로 변환한다. 여러 앱의 호출을 실제 배차자로 간주하지 않고, 원 workload group 및 별도의 synthetic_dispatcher_id를 유지한다. 같은 s_i bin에 들어온 요청에 동일 그룹 ID를 주되 실제 병렬 의사결정은 B/C generator가 만든다. 호출 종료 시간과 물류 인도 ETA의 동일성은 가정하지 않는다. 전체 입력을 검증한 후 24,780틱 윈도를 자르며 앞쪽 warm-up, cut-off 및 종료 미처리를 표시한다.

### 3.2 Azure Functions trace 2019 (R1: 분 단위 부하)

Mohammad Shahrad 등, Serverless in the Wild: Characterizing and Optimizing the Serverless Workload at a Large Cloud Provider, USENIX ATC 2020. 논문 https://www.usenix.org/conference/atc20/presentation/shahrad ; 데이터 https://github.com/Azure/AzurePublicDataset/blob/master/AzureFunctionsDataset2019.md ; 배포 https://github.com/Azure/AzurePublicDataset/releases/download/dataset-functions-2019/azurefunctions_dataset2019_azurefunctions-dataset2019.tar.xz ; 분석 예제 https://github.com/Azure/AzurePublicDataset/blob/master/analysis/AzureFunctionsDataset2019-Trace_Analysis.md .

공개 CC-BY, 14일에 해당하는 일별 호출 파일과 1,440개 분별 count 열의 자료가 있다. 표본에 포함된 애플리케이션의 실제 모집단 비율 및 전체 행·bytes는 not found. 데이터 설명은 application 단위 표본임을 밝힌다. 분 이내의 개별 호출 순서나 실제 배차자·worker·예약 공표 로그는 없다.

[제안] 한 분의 count a_g(m)를 30초 틱 두 개로 보존하며 분할한다. 균일 분배는 a_1=floor(a/2), a_2=a−a_1; 극단 burst는 a_1=a, a_2=0; 무작위 분할은 a_1~Binomial(a,0.5), a_2=a−a_1. 모두 합이 a인 자체 생성 방식이며 실제 sub-minute trace가 아니다. 세 방식에서 결과가 달라진다면 30초 동시성에 대한 외부 자료의 식별력 부족을 표시한다. 같은 분 count에서 양쪽 tick의 미관측 burst가 다른 것은 데이터 오류가 아니라 시간 해상도의 한계다.

### 3.3 DeathStarBench — 여러 서비스 및 요청 generator로 부하 재생 (R1)

Yu Gan 등, An Open-Source Benchmark Suite for Microservices and Their Hardware-Software Implications for Cloud & Edge Systems, ACM ASPLOS 2019. 프로젝트 https://github.com/delimitrou/DeathStarBench ; 논문 안내 및 실행법은 저장소 README 참조. 공개 저장소 GNU GPL v2 계열(정확한 재배포 조건은 선택한 버전의 LICENSE 확인). https://github.com/delimitrou/DeathStarBench/blob/master/LICENSE . 공개 구현 중 socialNetwork, mediaMicroservices, hotelReservation이 명시되어 있다. README의 계획/개발 중 서비스와 실행 가능한 서비스를 혼동하지 말 것. 각 버전의 체크아웃 크기, 이미지 다운로드 크기 및 고정 버전의 완전한 운영 trace: not found.

획득: git clone --recurse-submodules https://github.com/delimitrou/DeathStarBench.git ; 서비스별 컨테이너 실행법 및 Lua 부하 스크립트는 https://github.com/delimitrou/DeathStarBench/blob/master/socialNetwork/README.md ; 요청 발생기 https://github.com/delimitrou/DeathStarBench/blob/master/wrk2/README.md . Docker 및 해당 서비스의 의존성을 고정한다. 실제 배차자, 트럭, 공급지가 아닌 서비스와 RPC의 실행이다.

[관행/결함] wrk2 문서는 계획된 요청률에 맞춘 지연 시간 측정과 coordinated omission 문제를 설명하고, 보정용 초기 구간 때문에 짧은 실행(대략 10–20초보다 짧은 구간)은 신뢰하기 어렵다고 주의를 준다. 생성기 자체의 포화와 대상 시스템 포화를 구분할 것. 해당 문서 URL 위 참조. [제안] 열린 입력 발생기(예정 발생시각에 요청이 들어오는 방식)를 유지하면 B가 느려져도 외부 발생 수요를 줄이지 않는다. 폐쇄형 발생기(앞 요청이 끝난 뒤 다음 요청)로 B를 시험하면 부하가 달라질 수 있어 공정한 메커니즘 비교가 아니다. TAKT에서는 예정된 외생 수요 테이블로 같은 효과를 얻을 수 있다.

생성기가 실제 다중 배차자 로그를 제공하는가: not found. 각 생성기의 client_id, 예정 발생시각, 실제 전송시각, 서버 수신시각, commit 시각을 별도 계측해야 한다. 원 코드 전체 실행 및 측정은 이번에 하지 않았다.

### 3.4 trace의 비교 가능성 및 결측

| 자료 | 크기/시기 | 라이선스/획득 | 검증 가능 | 검증 불가능 |
|---|---|---|---|---|
| Azure 2021 | 2주(2021-01-31 시작), rows/bytes not found | CC-BY, RAR 링크: https://github.com/Azure/AzurePublicDataset/blob/master/AzureFunctionsInvocationTrace2021.md | 호출 시각 분포 및 그룹별 burst의 스트레스 | 원 시각 정확성, 상태 읽기·commit·실물 |
| Azure 2019 | 14일, 분 단위 | CC-BY, TAR.XZ: https://github.com/Azure/AzurePublicDataset/blob/master/AzureFunctionsDataset2019.md | 일중 변동 및 부하 규모 | 30초 동시성·worker별 예약 |
| DeathStarBench | 공개 서비스 구현; 이미지·trace 크기 not found | GNU GPL, 버전별 확인: https://github.com/delimitrou/DeathStarBench | 요청 생성기·지연 분포·병렬 호출 | 자동차 공장 외생 수요, 품목 및 물리 제약 |
| Google 2019/Alibaba | 기존 일반 보고서 참조 | https://github.com/google/cluster-data/blob/master/ClusterData2019.md ; https://github.com/alibaba/clusterdata | 추가 부하 재생용, 중복 조사하지 않음 | TAKT의 실제 결정 로그 |
| 정확한 다중 물류 배차 원시 기록 | not found | not found | 해당 자료가 있어야 E0의 상태 가시성 실증 가능 | 공개 클라우드 trace만으로 대체 불가 |

[제안] 고정 기간 W의 그룹 g의 건수 a_g(b) [건/bin], 전체 A(b)=Σ_g a_g(b), 평균 μ_A=Σ_b A(b)/W, 표본 분산 s_A²=Σ_b(A(b)−μ_A)²/(W−1), 분산/평균 지수 F=s_A²/μ_A(건수의 수치로 계산), 피크 비율 max A/μ_A를 보고한다(μ_A=0 또는 W<2이면 NA). 실제 trace의 이러한 통계를 이번에 계산하지 않았다. 추후 입력 변환에 대해 건수 보존, 시간 bin, 누락·제외율과 변환 코드 hash를 기록하면 검증할 수 있다. 부하 재생 출처는 위 공개 데이터 명세이고 식은 자체 분석 정의다.

## 4. 물류에서 정차점별 물리·시간 타당성을 별도로 확인하는 자료

큐를 균형화하는 코드가 적재 가능한 차량을 보장하지 않는다. 외생 교통과 차량의 legal feasibility를 동일하게 유지하면서, A/B/C가 각각 내놓은 운송 계획을 독립적으로 검사하는 입력이 필요하다. 아래 자료는 쏠림의 직접적인 현장 실증이 아니라 회귀 시험의 타당성 오라클이다.

### 4.1 축중과 하역 후 하중이 바뀌는 인스턴스 (R1: 공개 자료 및 라이선스)

Corinna Krebs, Jan Fabian Ehmke, 2021, Axle weights in combined vehicle routing and container loading problems, EURO Journal on Transportation and Logistics 10, 100043. https://doi.org/10.1016/j.ejtl.2021.100043 . 데이터 DOI https://doi.org/10.24352/UB.OVGU-2021-023 ; 상세 메타데이터 https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full .

획득: DOI에서 파일을 직접 내려받는다. 데이터 라이선스 CC BY 4.0. 저장소에 표시된 두 파일은 Semi-Truck_Trailer_2021.zip 241.33 KB, Gendreau_et_al_2006.zip 65.26 KB. 자료의 설명에 30/60/90/120 고객, 200/400 아이템, 10/100 종류의 조건이 있다. 전체 독립 인스턴스 개수, 데이터 파일별 열 정의와 원 해의 전량 재검산: not found. 아카이브 내부는 이번에 내려받아 실행하지 않았다.

[확립: 논문 모형] 초기 적재 시와 각 고객 정차 후의 축중을 확인해야 한다. 전체 중량이 줄어드는 하역이 특정 축의 반력을 반드시 감소시키지는 않는다. 트레일러의 하중이 트랙터 측에 전달되므로 단순한 총 적재량 검사만으로는 충분하지 않다. 논문 URL 위 참조. 기존 Gendreau et al. 인스턴스에 축중 데이터가 추가된 것이며, 실제 자동차 제조업 운송의 경로·부하 trace가 아님을 명시한다. 코드 라이선스와 저자 전체 실행 해법: not found. 데이터 라이선스는 논문의 이용조건과 구분한다.

### 4.2 3차원 적재·순서·시간창 인스턴스 (R1)

Corinna Krebs, Jan Fabian Ehmke, Helmut Koch, 2021, Advanced loading constraints for 3D vehicle routing problems, OR Spectrum 43, 835–875. https://doi.org/10.1007/s00291-021-00645-w . 데이터 https://doi.org/10.24352/UB.OVGU-2020-139 ; 상세 메타데이터 https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full .

획득: DOI에서 Overview.zip(저장소 표시 1.51 MB) 및 설명을 받는다. 데이터 CC BY-SA 4.0; 논문의 오픈액세스 라이선스와 구분한다. 메타데이터의 조건: 고객 20/60/100, 아이템 200/400, 종류 3/10/100. 논문은 자체 합성 실험 인스턴스 600개를 보고한다. 600개가 그대로 ZIP에 들어 있다는 검증은 하지 않았다. 파일 해시, 정확한 행·전체 코드: not found. 추가 소스 후보 https://github.com/CorinnaKrebs/Instances ; 저장소 전체 라이선스를 별도로 확인하지 못했으므로 DOI 자료를 우선 사용한다.

[확립: 해당 제약] 3D 배치, 시간창, 취약성/하중 지지, 적재와 하역 순서를 고려하는 운송 문제의 회귀 시험에 적합하다. 이미 실어 둔 화물을 재배치 없이 하역할 수 있는지 및 각 정차점 이후 적재 제약을 검사하는 어댑터를 만드는 데 유용하다. 중간 pickup과 임의의 트랙터 교환, 실시간 공유 재고, 다중 배차 경쟁을 검증하는 자료는 아니다. 어떤 제약이 각각의 인스턴스에 활성인지 해당 manifest로 구분할 것.

### 4.3 트럭·트레일러 분리와 집하배송: Drexl (R2/R3)

Michael Drexl, 2021, pickup-and-delivery problem with time windows and trailers 관련 원 연구, Central European Journal of Operations Research 29, 1115–1162. 원문 및 §5.1 https://link.springer.com/article/10.1007/s10100-020-00690-w ; 관련 4OR 2021 논문 https://doi.org/10.1007/s10288-020-00452-z . 원본 집하배송 시간창 인스턴스 Li–Lim https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ .

원 논문의 모델은 고정된 lorry–trailer 관계와 가능한 분리/재결합 지점, 쌍을 이루는 pickup/delivery를 포함한다. 공개 인스턴스를 만드는 변환은 일반 VRPTW가 아닌 PDPTW에서 출발한다. 원문의 합성 조건은 task stops 100/200/400/600/800/1000 규모의 원자료와 0/4/8 trailer 분리·환적 위치를 이용한 변형을 포함하며, 시간창 확대와 트레일러 용량, 비용 가정을 추가한다. 원자료의 task stops는 요청 수가 아니므로 pickup-delivery 쌍으로 환산할 때 동일한 두 정차점인지 파서 검증이 필요하다. 각 변형의 정확한 독립 파일 수, 공식 원저자 generator/ZIP의 라이선스 및 다운로드 bytes: not found. 공개 논문에 나온 변환을 독립적으로 구현하고 원 데이터의 재배포 권리를 확인해야 한다.

[알려진 문제: 저자 모형] 원 시간창이 촘촘하면 트레일러를 사용하는 경로의 효과를 충분히 드러내지 못할 수 있어 저자들은 시간창을 변경하는 합성 변형을 제시한다. 따라서 자체 생성기가 시간창을 잘못 처리하여 트레일러를 전혀 쓰지 않는 경우는 성공한 시험이라고 볼 수 없다. 출처 §5.1 위 원문. 트랙터를 임의 교환하는 시스템에 대한 직접 검증은 not found; 고정 조합 가정을 지켜서 사용한다.

### 4.4 VeRoLog Swap Body VRP Challenge — 운반장치와 화물분리 검증 (R2)

VeRoLog 2014 Swap Body Vehicle Routing Problem 경진대회, Clautiaux 등 주최 측 자료. 문제 정의 https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; 대회 사이트 https://benchmark.gent.cs.kuleuven.be/sbvrp/ ; 결과 예 https://benchmark.gent.cs.kuleuven.be/sbvrp/en/results/instance_group/1 .

공식 사이트에서 문제 및 인스턴스, 해 파일과 검증 관련 자원을 제공한다. 다운로드 안내에는 초기/추가 자료에 38Mb, 53Mb, 0.3Mb, 해 파일 70Kb, 350Kb 등의 크기 표기가 있다(사이트 표기를 그대로 인용한 것이며 MB와 Mb로 재해석하지 않음; 실제 파일 bytes, 개별 레코드 수 not found). 정확한 데이터·검증기 코드 라이선스는 not found. 공개 다운로드가 가능하더라도 재배포·상업적 사용 권리는 확인 전 주장하지 않는다.

[제안] 위치별 swap-body의 보유 여부, 이동 자원과 적재 자원 분리, 작업 순서를 검증한다. 제공 형식에서 허용된 결합/분리/교환 동작만 매핑한다. 임의 트랙터-트레일러 교환·공장 재고를 이 문제에서 검증한 것으로 확대하지 않는다. 공식 검사기 소스 자체의 이번 실행: not found. 발표 연도와 대회는 사이트 기준이며 별도 논문의 정확한 서지 및 모든 저자: not found.

### 4.5 환적이 있는 pickup/delivery 인스턴스 (R1)

Lyu 및 Yu, 2022, pickup and delivery with transshipment 관련 Mendeley Data, version 4. https://data.mendeley.com/datasets/w925jygjct/4 ; https://doi.org/10.17632/w925jygjct.4 . 데이터 명세는 random PDP-T 및 기존 PDPTW 기반의 환적 변형을 포함한다. 관련 자료 Sampaio 등 https://data.mendeley.com/datasets/pywzcgyzrv/2 .

획득: Mendeley Data Download All 및 디렉터리별 파일. CC BY 4.0(데이터 명세). Examples/PDPT/PDPT-vehicle/PDPTWT/Results 형태의 목록을 확인했으나 전체 인스턴스 수 및 bytes, 개별 정답 파일 완전성: not found. 데이터 발표처는 Mendeley Data이며 대응 학술지 논문의 정확한 서지: not found. 공식 원 코드의 실행은 하지 않았다.

[제안] 환적 시 화물 ID와 자원 보유자가 바뀌어도 목적지 인도는 아직 발생하지 않는다는 시험, 여러 운송 구간 연결의 선후 관계를 확인한다. 환적의 동시 가용성, 실제 축중·3D 배치·운전자 법규를 포함하는지 별도 확인한다. 실제 집하배송 및 목적지 재고의 일관성을 물류 벤치마크로 시험하되 다중 dispatcher의 실증 자료로 분류하지 않는다.

### 4.6 EURO meets NeurIPS 2022 — 동적 요청 공개·커밋 검증의 비교 환경 (R1)

Wouter Kool, Laurens Bliek, Daniele Numeroso, Junhao Zhang, Harmen Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho, The EURO Meets NeurIPS 2022 Vehicle Routing Competition, NeurIPS 2022 Competition Track, PMLR 220, 35–49. 행사 2022, PMLR PDF 표기 2023(서지 페이지 연도 표기가 다르므로 둘을 구분). https://proceedings.mlr.press/v220/kool23a.html ; https://proceedings.mlr.press/v220/kool23a/kool23a.pdf . PDF 일부 페이지 화면 및 본문 확인.

획득: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; static instances 및 final/qualification/test 자료, 최종 결과와 분석 notebook을 제공한다. 코드 MIT; instances는 별도 CC BY-NC 4.0으로 배포됨. https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/LICENSE ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/instances/LICENSE . 상업적 TAKT 제품이나 내장 게임 배포에 바로 사용하지 말고 별도 허락을 얻는다.

저자 논문은 익명화된 미국 식료품 배송을 기반으로 하는 공개 static 인스턴스 250개, 고객 수 대략 200–900, 동적 환경에서 5–9개의 1시간 epoch와 최대 100개 요청 샘플링을 설명한다. 숨겨져 있던 평가 자료 100개 및 결과도 공개하는 재현 목적의 환경이다. 데이터 전체 압축 bytes 및 실제 대회 서버 전체 로그: not found. 이번에는 코드·디렉터리 메타데이터·논문을 확인했고 전체 인스턴스를 내려받지는 않았다.

[관행: 환경 소스 직접 확인] https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py (blob 2d790b61c6491b126b0dcdb9c8b55a190a5672a2), https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/tools.py .
- MAX_REQUESTS_PER_EPOCH=100, MARGIN_DISPATCH=3600, EPOCH_DURATION=3600 (초); 기본 seed=1, numpy default_rng.
- epoch 내 복수 해 제출 가능, 마지막 승인된 해를 다음 epoch 진입 시 확정하는 구조. dispatch된 요청을 boolean 상태로 보존하고 이미 배차된 ID의 중복을 검사한다.
- 동일 epoch 안에서 후보 수정과 확정이 구분된다. 이 동작을 TAKT의 INTENDED와 COMMITTED 비교용 독립 오라클 패턴으로 사용한다. 기본 환경은 다중 dispatcher 공유 재고 시뮬레이터가 아니다.

[알려진 평가 문제] 논문은 일부 인스턴스의 HGS baseline 대비 난이도가 충분하지 않았던 점과 CodaLab 순위 산정 문제를 설명하고 수정 결과를 제시한다. 원 논문의 §2–5 및 결과 논의를 확인할 것. 이 때문에 대회 순위만 보고 타당성 오라클로 선택하지 말고 원 해 및 validator 결과를 별도로 보존한다. 목적함수는 총 주행시간 기반으로 기존 TAKT 정지·지각·재고 비용과 동일하지 않다. 차량 수·출발 및 경로 가정 또한 기존 엔진을 대체하지 않는다. 동적 공개 및 확정 계약만 재사용한다.

### 4.7 stop-by-stop 검산을 위한 독립 자체 fixture

[제안: 자체 유도] 각 화물 i의 단위 개수 l_i(s), 집하량 p_i(s), 하역량 d_i(s) [개]에 대해

$$l_i(s)=l_i(s-1)+p_i(s)-d_i(s),\quad l_i(s)\ge0.$$
$$\sum_i m_i l_i(s)\le M_{cap},\quad \sum_i v_i l_i(s)\le V_{cap}.$$

m_i [kg/개], v_i [m³/개], M_cap [kg], V_cap [m³]. 집하가 먼저 실행된 화물만 하역 가능. 다중 stop마다 부피·총중량만 아니라 실제 적재 배치, 지지, 축중 및 호환성을 검사한다. 물리 모형과 자료 근거: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1007/s00291-021-00645-w .

트레일러를 지지점 A(예: kingpin)와 B(예: 축군의 단순 등가점)로 지지하는 정적 2점 모형에서는 지지 간 거리 L [m]에 대해

$$R_B=\frac{M_0x_0+\sum_i m_i l_i(s)x_i}{L},\quad R_A=M_0+\sum_i m_i l_i(s)-R_B.$$

R은 kg-등가 반력, 실제 힘은 gR [N]; M_0은 tare 질량, x_0과 x_i는 A에서 측정한 종방향 무게중심 거리 [m]. 트레일러 A의 반력을 트랙터 hitch에 전달하고 트랙터 자체 tare와 hitch 위치로 트랙터 축군 반력을 따로 계산한다. 실제 축 배열, 현가장치, 동하중 및 측면 중심은 이 2점 단순 모형 밖이다. 실제 법적 한계나 모델별 공차를 이 자체 fixture의 숫자로 바꾸지 않는다.

반례(자체 계산, 산업 측정값 아님): L=4 m, M_0=1,000 kg, x_0=2 m, 앞 화물 600 kg at x=0, 뒤 오버행 화물 800 kg at x=5. 초기 R_A=900 kg, R_B=1,500 kg, 합 2,400 kg. 뒤 화물을 내리면 R_A=1,100 kg, R_B=500 kg, 합 1,600 kg. 가상의 A 한계 1,000 kg, B 한계 1,600 kg이라면 초기 pass, 하역 후 fail이다. 즉 총량 검사만으로는 false pass. 이 수치는 단순 정역학으로 직접 계산했고 법규 값이 아니다. 구조적 근거: 위 Krebs/Ehmke 논문 및 데이터 DOI. 본 보고서 계산 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt-data.md .

시간 제약은 기존 엔진의 기준에 맞춰 도착 a_s, 서비스 시작 b_s, 서비스시간 u_s, 주행시간 τ_s [tick]에 대해 b_s≥max(a_s,e_s), a_(s+1)≥b_s+u_s+τ_s, b_s≤l_s(또는 완료 기준 b_s+u_s≤l_s)로 확인한다. 실제 대기·휴식·도크·법적 운행시간은 기존 엔진 적용. 외부 Li–Lim과 동적 검증 환경의 의미론은 각각 https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py 참조. 원 데이터의 초를 틱으로 바꿀 때 안전한 보수 반올림을 명시하고, feasible 해가 변환으로 infeasible이 되면 그 원인을 별도 기록한다.

### 4.8 물리 자산의 커버리지 표

| 자산 | 정차점별 재검증 | 화물·운반장치 분리 | 동적 배차/공유 재고 | 라이선스와 출처 |
|---|---|---|---|---|
| OVGU axle 2021 | 축중/하역 | 트레일러 반력 및 트랙터 측 반력 | 아니오 | CC BY 4.0 https://doi.org/10.24352/UB.OVGU-2021-023 |
| OVGU 3D 2020 | 배치/지지/시간창 | 화물 단위 | 아니오 | CC BY-SA 4.0 https://doi.org/10.24352/UB.OVGU-2020-139 |
| Drexl PDPTW-trailer | 집하배송·분리/재결합 | 고정 트럭-트레일러 관계 | 아니오 | generator/데이터 라이선스 not found https://link.springer.com/article/10.1007/s10100-020-00690-w |
| Swap Body | 허용 operation과 경로 | body와 운반자원 분리 | 공유 품목 재고 없음 | 라이선스 not found https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ |
| Mendeley 환적 | 운송구간 연결 | 화물 이동 및 환적 | 공유 재고 아님 | CC BY 4.0 https://doi.org/10.17632/w925jygjct.4 |
| EURO/NeurIPS | 시간창·용량 및 요청 확정 | 단일 차량 모델 중심 | 동적 요청, 다중 재고 아님 | 코드 MIT/데이터 CC BY-NC https://github.com/ortec/euro-neurips-vrp-2022-quickstart |

하나의 공개 자료로 모든 항목이 충족되는 경우는 **not found**. 직접 결합한 복합 fixture를 원본 자료라고 주장하지 않는다.

## 5. 독립 실행 가능한 최소 모형 — 동일 점수에서 가시성만 조작

### 5.1 측정 계약과 이론의 제한

기존 일반 보고서의 수식을 반복하기보다 비교 프로그램이 가져야 할 최소 입력을 정한다. [제안] decision m의 물리 시각 t_e, 읽은 관측 시각 t_r, 확정 시각 t_c, 다른 배차자에게 공개된 시각 t_b를 기록한다. A_m=t_e−t_r [tick], commit age=t_c−t_r [tick], publish delay=t_b−t_c [tick], rev_delta=actual_rev−snapshot_rev [정수]이다. 같은 틱에는 event_seq가 필요하다. A_m=0인데도 다른 의도가 아직 보이지 않을 수 있다. 이 개념적 근거는 https://arxiv.org/abs/2008.00793 ; https://doi.org/10.1287/stsy.2019.0045 이며 실제 필드 확인: not found.

같은 후보 집합을 대상으로 읽기에서 평가·예약·공표까지 다른 결정의 변경을 볼 수 없는 결정을 동시 그룹 G로 정의한다. CANDIDATE, INTENDED, COMMITTED/RESERVED, PICKED_UP, RECEIVED, CANCELLED를 구분하며, 의도는 실물 재고도 확정 입고예정도 아니다. 공개 환경의 승인 후 확정 및 요청 중복 방지 구현 예 https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py ; probe 및 late binding/취소의 참고 https://github.com/radlab/sparrow/blob/master/simulation/simulation_cancellation.py .

[제안] 품목 j와 미래 시한 h [tick]의 예측 잔량을 Z_j(h)=I_j+R_j^c(h)+P_j(h)+G_j(h)−D_j(h)로 둔다. 모두 동일 품목 수량 단위, I 실재고, R^c 확정 미입고, P 현 회차 공동 잠정, G 기타 확정 입고, D 누적 수요·출고(중복 없음). 후보 r의 인도량 q_rj와 완료 ETA η_rj가 있으면

$$P'_j(h)=P_j(h)+q_{rj}\mathbf1\{\eta_{rj}\le t+h\},\qquad B'_j(h)=[-Z'_j(h)]_+.$$

P를 R^c로 승격할 때 중복 추가하지 않는다. 실제 수취 때만 I를 증가시킨다. 시한별 다른 부품은 물리 단위가 다르므로 합하지 않는다. BOM에서 한 kit당 b_j>0개 필요한 경우 동시 kit 가능 상한 K(h)=min_j floor(max(Z_j(h),0)/b_j) [kit]는 단순 예측 상한이다. 실제 생산 용량·시간·다른 작업지시를 생략했으므로 엔진의 기존 kit score 대신 사용하지 않는다. 여러 r의 합이 각 r 개별 점수 합과 같다는 가정은 성립하지 않을 수 있다. 내부 BOM 조건 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

큐 검산에서 부하는 반대 부호로 추가된다. 동일 서버 n개의 관측 대기열 q_j [job], batch 크기 B [job], 새 잠정 배정 x_j [job]에 대해 이상화된 균등화 문제

$$\min_{x_j\ge0}\frac12\sum_j(q_j+x_j)^2,\quad \sum_j x_j=B.$$

KKT에서 양의 x_j를 가진 서버는 q_j+x_j=θ, 나머지는 q_j≥θ이다. 따라서 x_j=(θ−q_j)_+, θ는 Σ_j(θ−q_j)_+=B를 만족한다. 정수 job과 동일 비용 단위에서는 한 건씩 가장 낮은 q_j+x_j를 골라 갱신하면 각 증가의 한계비용 q_j+x_j+1/2가 최소인 순서로 배정된다. 자체 유도이며 TWF 논문의 확률적 다중 dispatcher 버전과 완전히 같지 않다. 근거 모델 https://arxiv.org/abs/2008.00793 .

이질 서버는 단순 q 대신 예상 업무량 w_j [서비스시간]이나 능력 대비 압력을 써야 할 수 있다. [가설] 실제 물류에서 전체 목적지에 대한 물량 분산은 BOM, 정차점, 차량 호환성, 법규를 무시하므로 이 최적성은 보장되지 않는다. 새 정책을 채택하기 전 기존 V(r;X)를 그대로 호출하고 P만 추가하는 C를 먼저 시험한다.

[제안] P2C 별도 팔 D: feasible 후보 그룹 n≥2에서 균등 무복원 2개를 뽑아 기존 V가 높은 후보를 선택한다. 엄격한 순위의 전역 1위가 표본에 들어갈 확률은 2/n (자체 조합 계산). 모든 트럭의 feasible 그룹이 동일한 한 곳이라면 두 표본으로도 집중을 해결할 수 없다. 여러 후보가 같은 목적지 그룹이면 표본 단위도 분명히 한다. Sparrow의 batch probing/late binding 근거: https://sigops.org/s/conferences/sosp/2013/papers/p69-ousterhout.pdf . 후보 축소는 상태 가시성만 조작한 A/B/C와 다른 대안 정책이다.

[확립/제한] LSQ의 강한 안정성은 논문 모형에서 추정 오차의 유계성 등 특정 조건하에 장기 기대 큐가 유계라는 뜻이며, 모든 지연과 동일한 p95 지연 또는 비용을 보장하지 않는다. https://arxiv.org/abs/2003.02368 . 정의의 예로 limsup_(T→∞) (1/T) Σ_(t<T) E[Σ_j Q_j(t)]<∞ [job]을 검사 대상으로 이해한다. 유한 240슬롯 또는 24,780틱 실행은 이 무한 기간 성질의 증명이 아니다. S3의 이동 지연이 있는 모형과 다른 본 코드의 고정 서비스도 구분한다. TCP incast에서의 fan-in과 버퍼 포화는 네트워크 층 현상이며 여기서는 동시 압력의 유추만 사용한다. 기존 원 출처: Vijay Vasudevan 등, ACM SIGCOMM 2009, https://www.pdl.cmu.edu/ftp/Storage/sigcomm147-vasudevan_abs.shtml . 네트워크의 패킷 손실 결과를 화물의 유실이나 OTIF로 환산할 수 없다.

### 5.2 직접 실행한 합성 큐 (이번 보고서의 새 재현 패키지)

[제안/실행] Python 표준 라이브러리만으로 FIFO 큐 4개, 슬롯당 서버별 처리 용량 2건, 초기 빈 큐, 240슬롯, 외생 도착 [9,9,3,3] 반복을 구성했다. 1,440건, 평균 6건/slot, 전체 용량 8건/slot, offered load=0.75. 이는 외부 trace나 자동차 수치가 아니라 내가 의도적으로 만든 양성 대조 fixture다. 같은 tick의 점수 V=-Q와 tie-break(최소 인덱스)를 고정한다. 배치 전에 실제 Q(t) 기록; 먼저 모두 배정하고 이후 서비스. A 최신 원자 순차, B t−d의 공통 스냅샷을 모든 후보가 동일하게 사용, C 동일 관측에 현재 배치의 신규 잠정 부하를 공동 반영. 음수 시각은 초기 스냅샷으로 clamp한다. 모든 서버로 배정 가능하므로 물리 reject는 없다. 난수 없음.

실행 가능한 전체 코드를 아래에 보존한다. 외부 패키지가 필요하지 않다. 이 소형 코드를 이번 조사에서 직접 실행하여 표의 값을 얻었다. 자체 소스 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt-data.md . 이 코드는 기존 엔진에 적용하지 않았고 Sparrow/Ciw/LSQ 원 코드를 실행한 것도 아니다.

~~~python
from collections import deque
from statistics import mean
from math import ceil

N = 4
H = 240
A = [(9, 9, 3, 3)[t % 4] for t in range(H)]

def run(mode, d):
    q = [deque() for _ in range(N)]
    history, shares, hhi, pc, costs, wait = [], [], [], [], [], []
    dispatched = 0
    reg = 0
    for t, b in enumerate(A):
        actual = [len(x) for x in q]
        history.append(actual[:])
        view = history[max(0, t-d)][:]
        n = [0] * N
        for i in range(b):
            v = (actual if mode == 'A' else
                 [view[j] + (n[j] if mode == 'C' else 0)
                  for j in range(N)])
            j = min(range(N), key=lambda j: (v[j], j))
            reg += actual[j] - min(actual)
            actual[j] += 1
            n[j] += 1
            q[j].append(t)
        dispatched += b
        shares.append([x/b for x in n])
        hhi.append(sum((x/b)**2 for x in n))
        pc.append(sum(x*(x-1) for x in n)/(b*(b-1)))
        for x in q:
            for _ in range(min(2, len(x))):
                wait.append(t+1-x.popleft())
        costs.append(sum(map(len, q)))
    tv = mean(sum(abs(a-b) for a,b in zip(x,y))/2
              for x,y in zip(shares, shares[1:]))
    return [
        round(mean(hhi), 4), round(mean(pc), 4), round(tv, 4),
        round(mean(costs), 4), sum(map(len, q)), len(wait),
        sorted(wait)[ceil(.95*len(wait))-1],
        round(reg/dispatched, 4)
    ]

for d in [0, 1, 2, 4, 8]:
    for mode in ['A', 'B', 'C'] if d == 0 else ['B', 'C']:
        print(d, mode, run(mode, d))
~~~

정의: batch 내 서버별 배정 n_j, b=Σ_j n_j, u_j=n_j/b. HHI=Σ_j u_j², PC=Σ_j n_j(n_j−1)/(b(b−1)), b>1. 이는 임의 두 요청이 같은 서버에 들어갈 확률, HHI와 PC 모두 무차원. TV=(1/(H−1))Σ_(t=1)^(H−1) (1/2)Σ_j |u_j(t)−u_j(t−1)|, 무차원. 표에서는 모든 슬롯 b>1. Q̄는 서비스 종료 뒤의 Σ_j Q_j(t)의 시간평균 [job], 잔여는 종료 직전 미완료 [job]. 완료건 지연 p95는 정렬한 t_complete−t_arrival [slot]의 nearest-rank 95% 값; 미완료 제외이므로 반드시 잔여 및 완료 수를 함께 표시한다. 평균 regret는 배정 직전의 실제 Q_chosen−min_j Q_j [job]의 요청당 평균(분모 1440). 이 regret는 실제로 추가 대기열을 얼마나 선택했는지 나타내는 기계적 오라클이며, 비용 장부나 진정한 미래의 한계 비용이 아니다.

| d [slot] | 방식 | HHI | PC | TV | 평균 Q̄ [job] | 종료 잔여 [job] | 완료 [job] | 완료 p95 [slot] | regret [job/건] |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | A | 0.2963 | 0.0833 | 0.2501 | 0.7500 | 0 | 1440 | 2 | 0.0000 |
| 0 | B | 1.0000 | 1.0000 | 1.0000 | 8.4958 | 5 | 1435 | 5 | 2.8389 |
| 0 | C | 0.2963 | 0.0833 | 0.2501 | 0.7500 | 0 | 1440 | 2 | 0.0000 |
| 1 | B | 1.0000 | 1.0000 | 0.4979 | 16.4167 | 14 | 1426 | 8 | 5.3958 |
| 1 | C | 0.2963 | 0.0833 | 0.1660 | 0.7500 | 0 | 1440 | 2 | 0.1250 |
| 2 | B | 1.0000 | 1.0000 | 0.3305 | 18.7583 | 15 | 1425 | 8 | 6.0208 |
| 2 | C | 0.3301 | 0.1318 | 0.2362 | 1.4917 | 0 | 1440 | 2 | 0.5771 |
| 4 | B | 1.0000 | 1.0000 | 0.1967 | 30.1917 | 27 | 1413 | 11 | 10.3208 |
| 4 | C | 0.2963 | 0.0833 | 0.2464 | 0.7542 | 0 | 1440 | 2 | 0.0049 |
| 8 | B | 1.0000 | 1.0000 | 0.1088 | 52.9750 | 54 | 1386 | 18 | 18.3313 |
| 8 | C | 0.2963 | 0.0833 | 0.2427 | 0.7583 | 0 | 1440 | 2 | 0.0097 |

표의 모든 수치는 위 프로그램 직접 실행 결과, 출처 URL https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt-data.md . 단일 결정론적 fixture이므로 신뢰구간 없음.

해석:
- d=0에서도 B는 동시 의도에 의해 같은 서버로 집중한다. A=C는 구현과 결과가 일치한다. 정확한 snapshot 하나만으로 충분하지 않은 경우의 양성 대조다.
- C에서 PC, 평균 큐와 regret가 B보다 감소한다. 그러나 C(d=2)는 A와 같지 않다. 남아 있는 오래된 관측은 공동 배치만으로 완전히 제거되지 않는다.
- **TV만 낮은 것이 개선은 아니다.** d=4,8에서 B의 TV가 C보다 오히려 낮다. 오랫동안 한 서버에 집중하다 드물게 전환하면 TV가 낮아지기 때문이다. d=8 B에서는 평균 잔여 큐가 가장 큰데 TV는 B 중 가장 낮다. 단일 진동 지표로 결론 내리지 말아야 한다.
- offered load 0.75에서도 일시 과부하와 집중이 발생한다. 이 유한 런이 불안정성을 수학적으로 입증하지는 않는다.
- 고정 tie-break는 쏠림을 악화하는 시험 설계다. 독립 random tie-break, 배치 1, 비균등 적격 집합, 상이한 서비스 능력, 일정 수요, 고정 전환 수요를 후속 음성/양성 대조로 추가한다. 본 표의 도착 수요 자체가 4슬롯 주기이므로 내생적 지속 진동이라고 단정할 수 없다.

### 5.3 확장 가능한 재현 계약 및 음성 대조

[제안] 재현 패키지에 각 fixture를 아래 세트로 분리한다.

| ID | 고정 입력 / 조작 | 기대되는 오라클 |
|---|---|---|
| Q-01 | 위 4서버, d=0 | A=C, B의 regret/PC 증가. 이 보고서에서 실행 |
| Q-02 | 동일, d=1/2/4/8 | P 공유로 줄이는 부분과 지연 때문에 남는 부분 분리. 실행 |
| Q-03 | 배치 크기 1, d=0 | A=B=C; 차이가 있으면 코드 자체 문제. 미실행 |
| Q-04 | feasible 후보가 한 곳 | 모든 배차 집중은 불가피; regret는 해당 적격 집합 내 계산. 미실행 |
| Q-05 | 동일한 외생 수요, 미리 고정한 독립 tie RNG | 결정적 동점에서만 나타난 결과인지 반증. 미실행 |
| Q-06 | 일정 입력 및 장시간, 그 뒤 동일한 양의 burst | 외생 4슬롯 주기 제거; 진폭과 회복시간 검사. 미실행 |
| Q-07 | 한 배차자가 예약을 publish 전 재검증/rollback | 의도 중복과 실제 commit 중복 분리. 미실행 |
| L-01 | 앞·뒤 화물 자체 fixture | 출발 pass, 하역 후 축중 fail. 위 계산으로 검증 |
| L-02 | Li–Lim/Drexl/환적/OVGU의 소형 부분집합 | 모든 stop 이후 화물 수지 및 독립 validator 일치. 미실행 |
| L-03 | EURO/NeurIPS의 동적 epoch, 동일 ID 중복 제출 | accepted intent와 final dispatch 구분. 미실행 |

Q 관련 구현·모형 출처 https://github.com/radlab/sparrow ; https://github.com/CiwPython/Ciw ; https://arxiv.org/abs/2008.00793 . L 관련 데이터 출처 https://doi.org/10.24352/UB.OVGU-2021-023 ; https://link.springer.com/article/10.1007/s10100-020-00690-w ; https://doi.org/10.17632/w925jygjct.4 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart . L-01과 Q-01/02는 본 보고서의 자체 fixture이며 라이선스 있는 원자료에서 복제한 데이터가 아니다.

## 6. 실제 물류 엔진에 연결할 재현 패키지의 계약

### 6.1 원본, 변환 및 판정 오라클의 저장 설계

[제안] 아래는 새 코드 변경 요청이 아니라 연구 라이브러리의 자산 규격이다. 이번 커밋에서 구현 파일을 추가하지 않는다. 데이터마다 source_id, 원 URL/DOI, 버전/tag/commit, 취득일, 다운로드 bytes 및 SHA256, 별도 code_license/data_license, 이용 제한, 원 단위/타임존, 변환 코드 hash, expected_pass/expected_fail과 적용 제약을 적는다. not found 항목은 null 및 사유로 보존한다. 원본 재배포가 제한되는 자료는 URL과 수동 취득 절차만 남긴다.

| 산출물(제안) | 내용 | 수용 조건 |
|---|---|---|
| manifest | 위 provenance 및 라이선스 | 다운로드 전 권리 확인, hash 불일치 중단 |
| raw | 원본 그대로, 읽기 전용 | 원본 변환 금지 |
| normalized | 단위·시간변환 후 ID 연결 자료 | 원 count·질량·시간창 보존 규칙 명시 |
| fixture | 생성기 seed, 의도적으로 넣은 위반 조건 | 외부 측정과 합성 구분 |
| expected | 독립 검사기 결과와 기준값 | 수기 1건 검산, 원 정답 검증, 허용오차 사전 명시 |
| replay | 외생 입력/결정 trace, 상태 hash | 동일 스냅샷에서 재현 가능한 비교 |
| result | 사건별 로그와 seed 단위 KPI, 누락률 | 미완료·reject·censor 포함 |

공개 도구의 실제 예와 연결되는 근거: Ciw의 문서 및 공개 코드 https://github.com/CiwPython/Ciw ; Sparrow 시뮬레이션 코드 https://github.com/radlab/sparrow/tree/master/simulation ; 공개 동적 환경 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; OVGU 자료의 명시적 라이선스 https://doi.org/10.24352/UB.OVGU-2021-023 .

필수 사건 로그 최소 스키마는 다음과 같다. 기존 보고서 전체 스키마를 복제하지 않고 fixture 교환에 필요한 필드만 좁힌 것이다.

| 사건 | 최소 ID·값 | 검증 |
|---|---|---|
| DemandReleased | demand_id, tick, item_id, qty, due_tick, seed | 정책 팔 간 hash 동일 |
| SnapshotRead | read_rev, source_tick, decision_id, dispatcher_id, truck_id | age 및 같은 스냅샷 그룹 |
| Intent | candidate_id, score_hash, read_rev, shipment_id, dest/item/qty/ETA, feasible_set_hash | 동일 후보 조건 및 intent 집중 |
| CommitAttempt/Result | expected_rev, actual_rev, reservation_id, rollback, publish_tick, reason | 실제 commit, 실패, 재평가 여부 |
| StopAfter | shipment_ids, tractor_id, trailer_id, stop_id, load_hash, axle/check status, legal status | 모든 정차 후 타당성 |
| Received/Cancelled | qty, tick, ETA, shipment/reservation ID | 예측과 실물 분리; no duplicate |
| OrderClose | order_id, due_tick, close_tick, cost ledger delta | 기존 비용 정의 유지 |

모든 수량에 단위, 모든 시각에 clock 유형을 붙인다. 동일 틱에서 commit 전후를 구분하는 event_seq와 전 상태의 hash를 기록한다. 독립 source의 직접 관찰로 오인하지 않도록 synthetic_dispatcher_id를 별도 유지한다.

### 6.2 동일 점수의 A/B/C 시험

실제 엔진은 먼저 E0 계측만 한다. 동일 시드 및 같은 외부 수요에서 계측 on/off 행위 hash가 같아야 한다. 소스의 실제 배차 함수나 현재 예약 모델을 조사하지 않았으므로 E0의 발생 여부는 **not found**.

| 팔 | 동일하게 유지 | 차이 |
|---|---|---|
| E0 | 기존 정책 | 로깅만 |
| A | 후보 생성, 동일 점수 V, 기존 장부/법규/수요, hard feasibility | 최신 상태 읽기→평가→자원 원자 예약→다음 결정 |
| B_d | A와 동일, 동일 외생 입력 및 commit hard guard | 공통 읽기 상태 X(t−d), 같은 batch 신규 예약의 점수 반영 없음 |
| C_d | B_d와 같은 물리 관측 및 후보 생성 | 이전 공동 잠정 P를 반영하여 같은 V를 재계산; 실제 예약은 원자적으로 검증 |
| A_d | A와 동일한 순차 경계 | 물리 정보만 d만큼 지연, 직전 예약은 읽음(추가 대조) |
| D | 후보 점수 및 물리 제약 | P2C 표본 제한(별도 정책); 원래 A/B/C 메커니즘의 직접 인과 비교와 혼합하지 않음 |

A/B/C에 공통으로 물리 예약과 실행 시 hard guard를 둔다. B는 가시성을 의도적으로 늦추는 것이지 불법 운행이나 같은 실제 화물의 중복 적재를 허용하는 팔이 아니다. B에서 hard guard가 후보의 점수를 다시 평가한다면 최종 commit이 사실상 A로 변할 수 있으므로 사전 intent와 실제 commit을 반드시 별도 기록한다. C에 새로운 페널티를 넣으면 C' 별도 팔이다. 물리 검증 오라클의 근거: https://doi.org/10.24352/UB.OVGU-2021-023 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 동시 배차 관련 근거 https://arxiv.org/abs/2008.00793 .

[제안: 기존 일반 보고서의 격자를 재사용] d=0,1,2,4,8,16틱(0,0.5,1,2,4,8분), batch size=1,2,4,8 또는 실제 동시에 활성인 수, publish lag 별도. 핵심 비교는 d=0,2,8의 A/B/C와 E0, 그리고 실제 체크포인트의 동결 상태 재생이다. 모두 설계값이며 산업에서 확인된 임계치가 아니다. 먼저 단위·체크포인트 시험, 다음 실판. 동일 seed라도 난수 호출 순서가 달라질 수 있어 외생 난수는 엔티티/사건별 stream 또는 미리 고정한 trace로 검증한다. 기존 엔진 stream 상태: not found. 원 격자: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md .

### 6.3 중복 목적지 압력과 진동의 측정

[제안] C 집합에서 이미 확정된 다른 인도예정을 반영하고 목표 시한까지 실제 부족량 B_j^0 [개], 신규 확정 인도량 q_j [개], 초과 E_j=[q_j−B_j^0]_+ [개], 초과비율 e_j=E_j/q_j(분모 q_j>0)를 기록한다. 서로 다른 품목 단위를 그대로 합하지 않는다. 장래 수요가 있어 정당한 초과인지와, 누락 예약으로 선택이 실제 바뀌었는지를 구분한다. 누락 예약량 U_mj는 당시 평가에서 보이지 않았고 해당 시한 이전 실제로 확정된 다른 인도의 합 [개]이며, 로그로 사후 재구성한다. 다른 취소 의도는 별도 지표. 동일 snapshot에서 먼저 선택된 후보의 P를 반영한 score 차이와 최상위 선택 변경을 측정한다. 키트 상호보완에 따라 점수가 오를 수도 있으므로 단순히 모든 점수의 감소를 요구하지 않는다.

집중도는 §5.2 HHI/PC를 intent, commit, 실제 인도에 각각 계산한다. 여러 stop을 가지는 투어는 하나의 주목적지 또는 stop별 사건 중 사전 고정한 기준을 사용한다. 도크 pressure는 bin b에서 확정 예약 서비스 구간의 겹친 길이 L_gb [dock-tick]를 용량 c_g |b| [dock-tick]로 나눈다. c_g=0일 때 NA/폐쇄 별도. 실제 도착 대기 W=service_start−arrival [tick]의 평균 및 p95/p99와 종료 미완료를 함께 보고한다. 같은 dock으로 갈 수 있는 후보가 하나뿐인 경우는 unavoidable concentration으로 분리한다. 기존 메트릭의 정의 기반 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md ; incast 모형 https://arxiv.org/abs/2003.02368 .

진동은 TV와 함께 두 임계 그룹의 배정 비율 차 z_b=u_A(b)−u_B(b), 진폭 sqrt(mean((z_b−mean z)^2)), 인접 유효 bin의 부호 반전률, ACF 및 주기도를 기록한다. ACF(ℓ)=Σ_(b≥ℓ)(z_b−z̄)(z_(b−ℓ)−z̄)/Σ_b(z_b−z̄)^2 (연속 등간격 bin, 분모 0이면 NA). TV 감소는 주기 전환이 느려졌거나 한 곳에 고착되었을 가능성도 있어 평균 부족과 회복시간을 동시에 확인한다. 활성 분모가 없는 bin을 삭제하여 시간축을 압축하지 않는다. 외생 주기와 같은 주파수이면 고정 수요 대조에서 확인한다. 실측 진동 및 안정 지연의 경계: not found. 이 측정 권고의 구체적 반례가 §5.2 자체 결과다. 관련 원 지연 연구 https://doi.org/10.1287/stsy.2019.0045 .

### 6.4 경제·법규 보존과 채택/반증

[내부 규격] 현재 장부 J=J_idle+J_late+J_truck+J_inventory+J_other를 그대로 사용한다. 현행 지각비용은 닫힌 작업지시 o에 대해 J_late=Σ_o r_o q_o[C_o−d_o]_+, r_o [비용/(수량·tick)], q_o [수량], C_o 완료 및 d_o 납기 [tick]. 정지비용은 현행 부족 정지 조건의 매 tick 비용, truck/inventory 및 기타 현행 항목을 모두 유지한다. OTIF=납기가 런 내인 작지 중 납기 내 닫힌 작지 수/납기가 런 내인 작지 수, 분모 0이면 NA. 미완료 작지의 누적 지각은 보조 진단으로 별도 출력하고 비용 원장에 새로 합하지 않는다. 기존 브리프 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[제안] 각 seed의 효과 Δ_i=100(J_new−J_ref)/J_ref [%], J_ref>0; OTIF 차이는 %p, 메커니즘 지표는 절대차 및 분모가 있는 경우 상대차. n개의 독립 seed 쌍에 대해 mean Δ, s_Δ, t 구간 mean Δ ± t_(n−1,0.975)s_Δ/sqrt(n) (일반 짝 차이에 대한 정의; 심한 비정규에서 근사). 독립 seed를 분석 단위로 하고 사건 수를 표본수로 부풀리지 않는다. 기존 정량 판정 계약의 비용 경계 및 OTIF margin 수치: not found; 임의 대체하지 않는다. 새로운 법규 위반, 새 blocked work order가 생기면 기존 계약에 따라 평가한다. 사용자 요청에 명시된 보존 규칙 및 기존 비교법 출처: 위 브리프 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md .

| 반증 또는 판정 조건 | 조치 |
|---|---|
| E0에서 선행 예약이 매번 최신 score에 반영되며 점수 평가·예약이 원자적 | 이 동일 스냅샷 누락 메커니즘을 기각. 분산 배차 레버 추가 불필요 |
| E0에는 비가시 동시 그룹이 있지만 U=0 또는 같은 score 재계산으로 선택 차이가 없고 중복 압력도 없음 | 현행 원인으로 지지되지 않음 |
| B만 집중하고 E0/A/C는 실제 차이 없음 | 합성 양성 대조는 통과했지만 제품 결함은 미입증 |
| E0/B의 intent 중복이 실제 commit에서 제거됨 | 실제 목적지 압력 원인으로 기각; 재시도 비용은 별개 |
| 같은 d에서 C가 B보다 중복 목적지 압력·regret·관련 진동을 줄이지 못함 | 제안된 조정 효과 기각 또는 검정력 부족; 비용이 좋아도 별도 원인 검토 |
| C가 집중을 줄이나 필수 부품 부족·OTIF·비용·법규가 악화 | 경제적 채택 실패; 물류의 집중을 강제로 분산하지 않음 |
| C에서 일부 진동 지표만 악화 | 외생 주기·고착·실제 큐와 함께 평가, 단일 TV로 채택/기각 금지 |

위 반증 계약은 자체 제안이며 실제 TAKT 실행 결과가 아니다. 공통 스냅샷 양성대조 및 지연의 개념적 원문 https://arxiv.org/abs/2008.00793 ; https://arxiv.org/abs/2003.02368 ; https://doi.org/10.1287/stsy.2019.0045 ; 자체 실행 §5.2.

## 7. 재사용 자산의 결함·한계 및 미확인 목록

| 요청한 근거 | 확인 결과 및 처리 |
|---|---|
| TAKT와 같은 BOM/품목 재고/트랙터/트레일러/도크/운전자 법규를 포함하는 다중 배차자의 실제 원시 trace | not found. Azure/클라우드 로그는 부하 입력만 제공한다 |
| 읽은 snapshot, intended, commit, reservation publish가 모두 찍힌 공개 자동차 물류 trace | not found |
| TWF 및 Lipshutz 실험의 원본 코드, seed별 raw CSV, 데이터·코드 라이선스 | not found |
| LSQ 원 코드의 독립 실행 및 그래프 전량 재현 | 미수행. 기존 조사에서 공개 MIT 코드 확인 |
| Sparrow 원 코드 현대 환경 실행 가능성 | Python 2 스타일/보관 상태 확인; 이식 및 독립 빌드 미수행 |
| PReQuaL·C3의 실제 운영 데이터와 원 논문 실험 재현 패키지 | not found; 공개 논문·구현 문서가 근거 |
| JIQ 논문의 공식 generator 및 파일 라이선스 | not found |
| Azure의 실제 바이너리 bytes 및 전체 행 수 | not found; 직접 다운로드 미수행. 2021 시간 수정과 단위 설명의 주의사항 확인 |
| DeathStarBench 원 전체 운영 로그/실행 환경 크기 | not found; 외부 부하 발생기 및 실행 소스 확인 |
| OVGU 자료의 파일 내부 전량 검사 및 모든 reference solution의 검산 | 미수행; 공개 메타데이터 및 논문, 라이선스는 확인 |
| Drexl·Swap Body 데이터와 코드의 정확한 재배포 라이선스 | not found; 상업적 활용 전 권리 확인 |
| 환적 데이터의 전체 행 및 다운로드 bytes | not found |
| EURO/NeurIPS의 공개 데이터 상업적 사용 | CC BY-NC로 제한; 별도 허락 not found |
| 실제 EU-LEIPZIG의 snapshot 나이 분포, 동시 batch 분포, 중복 압력, 진동, A/B/C 비용 및 정시율 | not found. 이번 독립 큐 직접 계산과 분리 |
| 물류의 최적 조정 지연·water-filling 가중치·P2C 후보 수 | not found. 원 제약과 실제 계측으로 추정해야 함 |

내가 명시적 승인 없이 정한 사항: 공개 자산을 R1–R3로 분류, Python 표준 라이브러리의 결정론적 4서버 양성 대조, 240슬롯과 배치 [9,9,3,3], 정적 축중의 가상 숫자, trace 변환 규칙 및 패키지 manifest를 제안했다. 이들은 프로젝트 규격이 아니다. 코드/파일 라이선스는 확인한 특정 자료·문서 기준이고 전문 법률 검토를 대신하지 않는다. 실제 다운로드나 외부 실행이 없는 경우를 명시했으며, 본 보고서에서 새로 실행한 것은 소형 합성 큐뿐이다. 외부 PDF 화면 조회 일부는 실패하여 열람 가능한 공개 텍스트/메타데이터로 보완했다. 기존 프로젝트의 실제 코드를 변경하거나 판을 돌리지 않았다. 문헌의 확인된 결과와 우리의 채택 판단을 동일시하지 않는다.

## 8. 최종 권고 — 이 관점이 우리 경우에 바꾸는 것 ↔ 근거 URL

| 우선 | 우리 경우에 바꾸는 것 | 출처 URL |
|---|---|---|
| P0 | 이론 재조사보다 E0 계측으로 실제 snapshot 공유·예약 가시성부터 반증; 동시 intent와 commit 분리 | https://arxiv.org/abs/2008.00793 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/environment.py |
| P0 | 동일 점수 A/B/C의 독립 소형 fixture를 회귀 기준으로 보존; d=0에서도 B를 양성대조하고 A=C 확인 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt-data.md ; https://github.com/radlab/sparrow/tree/master/simulation |
| P0 | stop 이후의 반력·적재 feasibility를 별도 oracle로 검사; 총량 감소를 안전성으로 간주하지 않음 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.24352/UB.OVGU-2020-139 |
| P1 | 트레일러/운반자원/화물 ID와 인도 완료의 차이를 분리하는 fixture 확보 | https://link.springer.com/article/10.1007/s10100-020-00690-w ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; https://doi.org/10.17632/w925jygjct.4 |
| P1 | 대기열 기본 검산은 Ciw, batch/probe/cancellation은 Sparrow, 이질 다중 배차는 기존 LSQ로 비교 | https://github.com/CiwPython/Ciw ; https://github.com/radlab/sparrow ; https://github.com/LocalShortestQueue/LocalShortestQueue |
| P1 | TV 한 지표가 아닌 누락량·PC·실제 큐·잔여·진폭을 함께 평가; 이번 자체 결과에서 긴 지연의 B가 낮은 TV에도 나쁨 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt-data.md ; https://doi.org/10.1287/stsy.2019.0045 |
| P2 | 비균등 배차자 유입, late binding, 진행 중 예약을 독립 대안으로 평가(실제 필요성이 있을 때만) | https://doi.org/10.1109/INFOCOM.2017.8057012 ; https://sigops.org/s/conferences/sosp/2013/papers/p69-ousterhout.pdf ; https://www.usenix.org/conference/nsdi24/presentation/wydrowski |
| P2 | Azure 및 DeathStarBench는 외생 부하 stress generator로만 사용; 원래 판의 수요는 비교에서 고정 | https://github.com/Azure/AzurePublicDataset/blob/master/AzureFunctionsInvocationTrace2021.md ; https://github.com/Azure/AzurePublicDataset/blob/master/AzureFunctionsDataset2019.md ; https://github.com/delimitrou/DeathStarBench/blob/master/wrk2/README.md |
| P2 | 데이터/코드 라이선스, 해시, 단위, 정답 출처를 manifest로 관리; 비상업/동일조건변경허락 자료의 제품 내 사용 분리 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/instances/LICENSE ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://github.com/Azure/AzurePublicDataset/blob/master/LICENSE |
| P0 | 비용·정시율·법규·외부 수요 및 기존 판정 계약을 보존하고, 실제 원자 배차가 이미 문제를 막으면 가설 기각 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md |

최종 판정: 공개 자산은 이 현상을 시험할 수 있는 충분한 단위 회귀 사례를 제공하지만, 우리 판에서 문제 발생을 직접 입증하는 자료는 not found다. 원자적 배차의 실제 가시성 확인이 최우선이고, 같은 점수의 조정이 실제 중복 압력·서비스·경제 결과를 개선하지 못하면 조정 정책을 채택하지 않는다. 물류에서 실제 실행되는 모든 정차점과 각 운반 자원의 타당성은 독립적으로 보장해야 한다.
