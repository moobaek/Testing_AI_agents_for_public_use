---
id: X001-webgpt-data
question_id: X001
domain: dispatch-loading
source: webgpt-data
title: 다단계 코플로 배차
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #1 — 다음 키트 하나가 아니라 선행 생산과 후속 배송 전체의 완료 장벽을 배차 우선순위로 삼을 가치가 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X001 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X001 연구 보고서 — 의존 코플로를 검증하는 재사용 가능한 증거와 재현 패키지

조사일: 2026-11-28 (KST). 일반 채팅 웹 검색, 저자/기관/출판사 자료 열람, GitHub 파일·LICENSE·데이터 원문 조회, 독립 축소 모형 Python 실행. Deep Research 미사용.

## 0. 판정: 이론보다 먼저 검증 사다리를 구축한다

**검증 자산은 확보 가능, 실판 정책 채택은 보류.** 일반 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md (읽은 blob SHA 0ef8f9462dcffbcc588fb842fac2557d913c4abc)를 먼저 읽었다. 그 보고서의 이론·문헌 요약을 다시 늘어놓지 않고, 해당 보고서가 확인하지 못한 원 데이터, 라이선스, 실행 방법, 검증기, 공개 경쟁 문제 및 재현성 한계를 보충한다.

이번 조사에서 달라진 핵심은 Parrot의 인용 [27]을 따라가 **Tiresias의 실제 공개 60-job CSV를 찾고 직접 검산했다**는 점이다. 또한 Sincronia의 생성기/온라인·오프라인 시뮬레이터/실제 구현, WfCommons의 DAG 데이터, Alibaba의 실작업 DAG, Magdeburg 대학의 축하중 데이터, Renault 적재 대회와 VeRoLog의 교환 적재함 대회를 별개의 검증 자산으로 연결할 수 있다. 그러나 이들을 합쳐도 실제 자동차 제조 물류 로그가 되는 것은 아니다.

| 증거 등급 | 이번에 확보한 결과 | 의미 |
|---|---|---|
| E1 문서 확인 | 논문, 공식 README, 라이선스·배포 페이지 | 자산의 주장·사용법 확인 |
| E2 원자료 검사 | Facebook 526행과 Tiresias 60행 파일 직접 파싱; 코드의 CLI 인자 검사 | 데이터 형식·일부 결함 확인 |
| E3 독립 축소 실행 | 5입력·2단계·비선점 투어 모형 15개 실행, 축반력 사례 2개 계산 | 테스트 오라클 및 반례 확보 |
| E4 외부 프로그램 실행 | not found — 외부 시뮬레이터·솔버·대회 checker 실행 미수행 | 논문 수치의 독립 재현 미완료 |
| E5 TAKT 실판 | not found — Leipzig 29대 신규 DAG 대조군 실행 자료 미확보 | 효과의 방향이나 도입 계약 충족 단정 금지 |

위 등급은 이번 보고서가 정의한 증거 분류이며 표준 인증 등급이 아니다. [확립]은 명시된 정의·수학적 결과, [보고]는 저자 실험, [실무]는 도구 또는 프로젝트의 운영 규칙, [내부]는 프로젝트 자료, [제안]은 여기서 결정한 가정·모형, [미확인]은 not found를 뜻한다. 공개 다운로드 가능성과 오픈소스 사용 허가는 별개의 항목이다. 명시 라이선스를 발견하지 못한 자료의 재배포·제품 통합은 보류한다.

## 1. 실제로 다운로드할 수 있는 코플로 자산

### 1.1 신규 핵심: Parrot 입력의 출처를 역추적

Li, W.; Chen, S.; Li, K.; Qi, H.; Xu, R.; Zhang, S. (2022), Efficient Online Scheduling for Coflow-aware Machine Learning Clusters, IEEE Transactions on Cloud Computing 10(4), 2564–2579. DOI https://doi.org/10.1109/TCC.2020.3040312 ; 저자 원문 https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; 사용자가 제시한 기관 기록 https://repository.hkust.edu.hk/ir/Record/1783.1-109354 .

[확인] 저자 원문 §6.1의 [27]은 Philly trace 논문 자체가 아니라 Gu et al.의 Tiresias 논문이다. 논문 [27]: Juncheng Gu, Mosharaf Chowdhury, Kang G. Shin, Yibo Zhu, Myeongjae Jeon, Junjie Qian, Hongqiang Liu, Chuanxiong Guo (2019), Tiresias: A GPU Cluster Manager for Distributed Deep Learning, USENIX NSDI, 485–500, https://www.usenix.org/conference/nsdi19/presentation/gu .

Tiresias 저장소에서 다음 파일을 GitHub 연결로 직접 조회했다.

| 자산 | 취득 경로 및 크기 | 사용 허가 및 결함 |
|---|---|---|
| 60_job.csv | https://github.com/SymbioticLab/Tiresias/blob/master/simulator/60_job.csv ; 원문 다운로드 https://raw.githubusercontent.com/SymbioticLab/Tiresias/master/simulator/60_job.csv ; 1,871 bytes, 헤더 포함 61행, blob 009d89eedebcdf244d7861acc61e970013bd138d | 저장소 LICENSE Apache-2.0 확인: https://github.com/SymbioticLab/Tiresias/blob/master/LICENSE . 원자료 제3자 권리에 관한 별도 데이터 라이선스 not found; 동일 CSV가 Parrot의 정확한 내부 복사본인지 hash 대조 not found. |
| Tiresias Python simulator | https://github.com/SymbioticLab/Tiresias ; 실행 안내 https://github.com/SymbioticLab/Tiresias/blob/master/simulator/README.md ; run_sim.py 85,480 bytes, cluster.py 58,310 bytes, 60_job.csv 등 확인 | Apache-2.0, 소스 파일 기준. GPU cluster scheduler이지 Parrot 코플로 스케줄러가 아니다. 현대 Python 실행·의존성 호환·정확한 논문 재실행 not found. |
| Philly trace (보조) | https://github.com/msr-fiddle/philly-traces ; trace-data.tar.gz, 0.98 GB 압축, 6.6 GB 풀림, 5개 파일, 117,325개 작업(2017-08-07~12-22 제출), notebook 포함 | CC BY 4.0: https://github.com/msr-fiddle/philly-traces/blob/master/LICENSE ; 비식별된 부분집합이고 제공자가 현 상태 그대로 배포. 60-job CSV의 대체재가 아니다. |

[직접 측정] 60_job.csv의 열은 job_id, num_gpu, submit_time, iterations, model_name, duration, interval이다. 앞의 6개 정보는 Parrot 논문의 workload 설명과 맞는다. 파일의 실제 범위: GPU 요청 1–8, 제출 값 0–1779, 반복 횟수 109–4861, duration 값 121–1800, 모델명 10종. 시각·기간 열의 단위는 본 보고서가 재추정하지 않고 원 시뮬레이터 README 및 파서와 함께 유지해야 한다. 60행 모두를 파싱해 얻은 원시 열 값이며 실제 트럭 시간 범위가 아니다. 출처: https://github.com/SymbioticLab/Tiresias/blob/master/simulator/60_job.csv ; https://github.com/SymbioticLab/Tiresias/blob/master/simulator/README.md .

[보고] Parrot는 이 60개 작업의 GPU 요청을 2배로 키우고, worker와 parameter server 수를 동일하게 만들며, 서버 배치를 무작위 선택한다. 반복당 시간이 긴 작업의 코플로 크기를 크게 만드는 비례 모형에서 최대 길이를 1000 MB로 두고 개별 플로 크기를 난수로 생성했다. 100개 작업의 추가 시험은 60개 작업에서 복원추출하고 도착 간격 평균을 100–1000 ms로 바꾸는 Poisson 도착 모형이다. 특히 계산 단계의 지연을 무시하고 선행 코플로 완료 직후 다음 것을 시작할 수 있다고 가정한다. 출처: Li et al. 원문 §6.1, https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf .

**재현성 판정:** seed 자료 이전의 일반 보고서는 Parrot 정확한 trace를 not found로 뒀다. 이번에는 60-job 입력 후보와 schema를 확인했으나, 60-job CSV는 실제 측정된 플로 매트릭스가 아니다. Parrot의 생성된 flow matrix, 배치 seed, 스케줄러 소스와 출력 로그 및 그 라이선스: not found. 따라서 '공개 입력 발견, 통신 workload 정확 재현 미완'으로 상태를 올리는 것이 맞다. 상류 생산시간을 0으로 두는 가정은 TAKT 실판에서 받아들이지 않는다.

Philly의 원 논문: Myeongjae Jeon, Shivaram Venkataraman, Amar Phanishayee, Junjie Qian, Wencong Xiao, Fan Yang (2019), Analysis of Large-Scale Multi-Tenant GPU Clusters for DNN Training Workloads, USENIX ATC, 947–960, https://www.usenix.org/conference/atc19/presentation/jeon . 반복 작업의 공개율·자원 요청 편차를 참고할 수 있으나 코플로의 실제 전송 단위 및 BOM·정차·차량은 제공하지 않는다.

### 1.2 기존 Facebook 자산에 대한 파일 단위 감사

Chowdhury, M.; Zhong, Y.; Stoica, I. (2014), Efficient Coflow Scheduling with Varys, ACM SIGCOMM, https://doi.org/10.1145/2619239.2626315 ; Chowdhury, M.; Stoica, I. (2015), Efficient Coflow Scheduling Without Prior Knowledge, ACM SIGCOMM, https://doi.org/10.1145/2785956.2787480 .

[확인] https://github.com/coflow/coflow-benchmark 의 FB2010-1Hr-150-0.txt를 직접 읽었다. README에 따르면 2010년경 3,000대 서버/150랙 Facebook MapReduce workload를 랙 단위로 합친 단일 단계 trace다. 직접 검사 결과는 다음과 같다.

| 검사 | 결과 |
|---|---:|
| Git blob SHA | 94a2bf6a7df5590487f9ef2f4c604bee62fa6b3c |
| 파일 ASCII bytes | 137,746 |
| 헤더 포트 / 코플로 | 150 / 526 |
| 실제 데이터 행 / 고유 ID | 526 / 526 |
| 검사한 source/destination 포트 범위·reducer 토큰수·수량 수치 형식 오류 | 0 |
| arrival 열 최소 / 최대 | 0 / 3,629,235 ms |
| arrival 역순 횟수 | 0 |
| reducer별 shuffle MB를 합산한 coflow 최소 / 최대 | 1 / 8,501,205 MB |
| min(mapper 수, reducer 수) 최소 / 최대 | 1 / 145 |

표 출처: 원 파일 https://github.com/coflow/coflow-benchmark/blob/master/FB2010-1Hr-150-0.txt ; 원 README https://github.com/coflow/coflow-benchmark/blob/master/README.md . 위 숫자는 이번 파서 검사 결과다. README의 '한 시간'은 근사 표현이며 마지막 arrival은 3600초보다 약간 크다. 이를 임의 절단하거나 ms를 초로 오독하지 않는다. 총 MB는 reducer별 총량을 더한 값이며 mapper마다 중복 합산한 값이 아니다. 랙 ID가 같은 경우 전체 흐름의 상세 분포를 정확히 복원할 수 없다.

[권리] 루트 파일 목록에는 데이터와 README 두 파일만 발견되었다. 명시적인 라이선스/데이터 사용허가 not found. 같은 조직의 Varys 소스 Apache-2.0을 이 데이터에 자동 적용하지 않는다. 다운로드 후 내부 연구 목적의 이용 조건을 확인하며, 게임 저장소에 원 데이터를 복제하기 전에 권리 검토한다. 직접 취득 URL: https://raw.githubusercontent.com/coflow/coflow-benchmark/master/FB2010-1Hr-150-0.txt .

[제안] 파서 검증 기준: 헤더와 행 수 일치, ID 중복 금지, 0≤port<P, 숫자 유한/양수, 도착시각 단위 명시, reducer 총량 합계 보존. 원 trace에 각 coflow의 부모 또는 job ID가 없으므로 DAG 연결을 추가하면 그것은 새 합성 인스턴스다. DAG의 실제 구조는 다음 절의 별도 공개 자료로 검증한다.

### 1.3 비학습 구현과 라이선스 감사

| 자산 (획득 URL) | 라이선스·규모·재현 입구 | 검증 가능 / 불가능 및 결함 |
|---|---|---|
| CoflowSim https://github.com/coflow/coflowsim | Java/Maven 프로젝트; pom.xml, CustomTraceProducer, CoflowBenchmarkTraceProducer. README에 FIFO, SCF, NCF, LCF, SEBF, DARK, FAIR, PFP 명시. 소스 전체 용량 not found. 루트 LICENSE 없음, 별도 허가 not found. | 네트워크 수준 후보 순서·크기 비공개 대조; 실제 트럭·도크·DAG 없음. README closed beta; 빌드 미확인. https://github.com/coflow/coflowsim/blob/master/README.md |
| Varys https://github.com/coflow/varys | Apache-2.0 LICENSE 본문 직접 확인: https://github.com/coflow/varys/blob/master/LICENSE-2.0.txt ; Scala 2.10.4, ./sbt/sbt package, ./sbt/sbt publish-local; 전체 byte not found. | 크기를 아는 병목 기반 순위; 구 Scala/sbt 및 실제 네트워크 코드, 차량의 비선점 보장 아님. https://github.com/coflow/varys/blob/master/README.md |
| Aalo https://github.com/coflow/aalo | Apache-2.0 LICENSE 본문 직접 확인: https://github.com/coflow/aalo/blob/master/LICENSE-2.0.txt ; Scala 2.10; ./sbt/sbt package; 전체 byte not found. | 사전 크기 모르는 서비스 기반 정책 비교. README에 Varys 이름이 남아 있으므로 실제 scheduler 클래스를 점검해야 함. https://github.com/coflow/aalo/blob/master/README.md |
| Tiresias https://github.com/SymbioticLab/Tiresias | Apache-2.0 소스, 60-job trace 및 GPU-time 분포 CSV; cluster spec 및 Python 실행 안내. | GPU×실행시간을 고려하는 2D-LAS 비교 참고. GPU 중단·재개와 차량의 비선점을 동일시하지 않음. https://www.usenix.org/conference/nsdi19/presentation/gu |
| CoflowSimulator (Q.-T. Luu) https://github.com/luuquangtrung/CoflowSimulator | MIT 표시, MATLAB 및 Python 디렉터리; DCoflow_v1/v2/MH, CS-MHA, CDS-LPA, Varys, Sincronia 나열. 배포판/파일 크기 not found. | deadline 대조와 수학 검산 가능성. README의 generator/commands/demos가 TBU, CDS-LPA가 중복 기재. 실제 동작과 의존성 미확인. https://github.com/luuquangtrung/CoflowSimulator |

라이선스 본문을 확인한 코드는 Varys/Aalo/Tiresias/Sincronia 계열이다. CoflowSimulator는 공개 페이지의 MIT 표기 확인이며 라이선스 전문·모듈별 제3자 코드 권리 미감사. 모든 외부 프로그램의 현행 환경 빌드·실행은 not found. 코드 라벨과 논문 명칭이 같다고 같은 파라미터·알고리즘인 것으로 판단하지 않는다.

## 2. 새 재현 패키지: Sincronia와 deadline 대조

### 2.1 Sincronia: 순위와 실제 자원 배분을 분리한 검증 도구

Saksham Agarwal, Shijin Rajakrishnan, Akshay Narayan, Rachit Agarwal, David Shmoys, Amin Vahdat (2018), Sincronia: Near-Optimal Network Design for Coflows, ACM SIGCOMM, 16–29, https://doi.org/10.1145/3230543.3230569 ; 저자 PDF https://www.cs.cornell.edu/~ragarwal/pubs/sincronia.pdf .

[확립/조건부] 적절한 coflow ordering 아래 평균 CCT의 4-근사 결과는 선점 가능한 work-conserving 전송률 배분과 순서 보존, 해당 네트워크 모형에 의존한다. [보고] 16서버 실험 및 시뮬레이션에서 최대 약 8배 개선을 보고하지만 최대값과 평균값은 다르다. 이를 트럭의 보장이나 예측치로 옮길 수 없다. 원문 및 알고리즘 조건: https://www.cs.cornell.edu/~ragarwal/pubs/sincronia.pdf .

| 패키지 | 크기·실행 입구 | 라이선스·위험 |
|---|---|---|
| workload-generator https://github.com/sincronia-coflow/workload-generator | trace_producer.py 9,578 bytes, distribution_producer.py 7,552 bytes, coflow-benchmark-trace.txt 137,738 bytes (GitHub contents 조회); Python/NumPy/SciPy/Matplotlib. | LICENSE Apache-2.0 직접 확인 https://github.com/sincronia-coflow/workload-generator/blob/master/LICENSE ; 포함된 Facebook trace의 별도 권리는 not found. |
| simulator https://github.com/sincronia-coflow/simulator | offlinesim/onlinesim 디렉터리; C++ Makefile 및 Gurobi ≥7.0.2; online: make all, ./onlinesim input output epochs; README 예시 2,000 coflows, load 0.9, epochs 8. 전체 크기 not found. | LICENSE Apache-2.0 직접 확인 https://github.com/sincronia-coflow/simulator/blob/master/LICENSE ; Gurobi는 별도 라이선스/실행 의존성이므로 제품에 무조건 무료라고 보지 않음. README online 명령 뒤 예시가 offlinesim으로 기재된 문서 오류. https://github.com/sincronia-coflow/simulator/blob/master/onlinesim/README.md |
| implementation https://github.com/sincronia-coflow/implementation | C++ scheduler/client/app 소스, sincronia.capnp 1,483 bytes; TCP/RPC/DiffServ 기반. 전체 용량 not found. | LICENSE Apache-2.0 직접 확인 https://github.com/sincronia-coflow/implementation/blob/master/LICENSE ; 네트워크 시험 환경과 권한 필요, 트럭 엔진에 불필요. https://github.com/sincronia-coflow/implementation/blob/master/README.md |

[직접 소스 검산] 생성기는 README에서 폭·편향·경쟁·도착량을 매개변수화한다. 그러나 실제 trace_producer.py는 argv[1]=N, argv[2]=ALPHA (또는 FB-UP), argv[3]=LOAD_FACTOR 순이다. README의 예시 2000 0.9 20 0.5 U U 는 두 번째·세 번째 인자가 뒤바뀌어 있다. 소스대로라면 2000 20 0.9 0.5 U U 이다. 명령을 실제 실행한 것은 아니다. np.random.choice/zipf/exponential 사용이 있으며 직접 확인한 소스에서 명시 seed 호출은 발견되지 않았다. 재현 시 환경 고정 및 별도 seed 인자를 갖춘 어댑터가 필요하다. 출처: https://github.com/sincronia-coflow/workload-generator/blob/master/trace_producer.py (blob 44a3f6ff327b336ee84029f287a5300c62d6f8ba); https://github.com/sincronia-coflow/workload-generator/blob/master/README.md .

실행 후보 명령(README/소스 기반, 이 보고서에서 미실행):

~~~sh
git clone https://github.com/sincronia-coflow/workload-generator.git
cd workload-generator
# 실제 argv 순서에 맞춘 명령
python trace_producer.py 2000 20 0.9 0.5 U U
python trace_producer.py 2000 FB-UP 0.9
~~~

원문 README는 Python ≥2.7.14, NumPy ≥1.14.1, SciPy ≥1.0.0, Matplotlib ≥2.1.2 환경을 언급한다. 현재 버전에서의 정상 동작은 not found. 실행 파일 생성, out log 및 실제 wall-clock 시간 개선 수치의 독립 재현도 not found.

[제안] 우리의 생성기에서는 N=작지 수, 폭=필요 품목/배송 수, skew=최장/최단 점유시간 비율, 부하 L=요청 truck-tick/(fleet × horizon)으로 별도 정의한다. 네트워크 MB를 kg, 포트 수를 트럭 대수로 그대로 치환하지 않는다. 같은 난수 시드로 얻은 인스턴스 파일을 모든 정책에 공통 공급하고, 출력 스케줄은 검사기가 다시 판정한다. 이 방식은 순위 함수와 투어 배차기를 따로 검증하므로 Varys/Aalo처럼 네트워크 전체를 이식할 필요가 없다.

### 2.2 Deadline 지표는 completion-time과 구분

Quang-Trung Luu, Olivier Brun, Rachid El-Azouzi, Francesco De Pellegrini, Balakrishna J. Prabhu, Cédric Richier (2022), DCoflow: Deadline-Aware Scheduling Algorithm for Coflows in Datacenter Networks, IFIP Networking 2022, https://dl.ifip.org/index.html/db/conf/networking/networking2022/1570791278.pdf ; https://arxiv.org/abs/2205.01229 ; 코드 후보 https://github.com/luuquangtrung/CoflowSimulator .

[보고] DCoflow는 납기 충족 코플로의 수를 늘리기 위해 admission control과 스케줄링을 결합한다. 정확한 동일 seed·설정의 수치 및 런타임 재현은 not found. admission에서 작업 자체를 거부하거나 분모에서 제거하는 것은 현재 고정 외생 수요·OTIF 정의와 충돌한다. 정책 순위만 참고하고 rejected 작업은 원 요구 목록에 그대로 남긴다. 문헌의 deadline 목적과 현 판 평가 목적은 분리한다.

[제안] deadline success = (# 납기 안에 모든 필수 흐름이 완료된 작업)/(# 평가 cohort 전체)이며 분모는 모든 팔에서 동일하다. 허용되지 않는 작업 취소를 동작에 포함하지 않는다. 미완료 또는 부분 완료는 실패다. POCO selective completion (Luo, Fan, Xing, Yu, 2023, IEEE/ACM ToN 31(1), 178–191, https://doi.org/10.1109/TNET.2022.3187821 ; https://shouxi.name/publications/ton22-poco.pdf )의 원 적용은 일부 입력 손실 허용 작업이다. 완성 5종 강제는 고정하며 POCO식 누락 허용을 물류 대조군으로 사용하지 않는다. 공식 POCO benchmark bundle 및 코드 라이선스: not found.

## 3. 의존 DAG 자체를 재현하는 독립 데이터

공개 coflow trace만 쓰면 단일 단계 모형에 치우친다. 아래 데이터는 dependency structure의 외부 오라클로 쓰되 자동차 현장과의 물리적 보정에는 쓰지 않는다.

| 공개 자산 | 취득·크기·라이선스 | 검증 가능 / 불가능 / 결함 |
|---|---|---|
| Alibaba cluster-trace-v2018 | https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/trace_2018.md ; 안내에 따라 다운로드 신청, SHA256 제공; 전체 압축 약 49G, batch_task.tar.gz 125M, batch_instance.tar.gz 20G, 약 4,000기·8일. 공식 README 연구 이용 권장, 구체적 재배포/SPDX 라이선스 not found. | job-task-instance DAG, 병렬 인스턴스 모두 완료 후 후속 착수. 시간 경계의 0값·정규화 필드 -1/101·비-DAG 이름을 처리해야 한다. 실제 shipment/트럭·수량·네트워크 matrix 없음. |
| WfInstances | https://wfcommons.org/instances ; https://github.com/wfcommons/WfInstances ; https://doi.org/10.5281/zenodo.12510982 ; 공식 페이지 318개 workflow instance (조회시점 동적 집계), 개별 JSON, 전체 byte not found; LGPL-3.0 저장소 명시. | 실제 task graph, input/output file, task runtime 및 I/O. 팬인/팬아웃·AND barrier·공정/배송 중첩 검증 가능. 측정 실행 이력 전체를 온라인 정책에 공개하면 정보 누출; 차량 이동·재고·법규 없음. |
| WfCommons / WfGen / WfChef / WfBench | https://github.com/wfcommons/wfcommons ; https://docs.wfcommons.org/en/stable/ ; Python package, 생성 가능한 task 수 조절; 코드 전체 byte not found; LGPL-3.0 표시 https://github.com/wfcommons . | 재사용 가능한 DAG recipe, synthetic scale, 실행 benchmark 생성, JSON 검증. 실제 자동차 공정시간/공급망을 생성한다고 주장하지 않음. 원 코드 및 버전별 결함 실행 검증 not found. |
| WfFormat | https://github.com/wfcommons/WfFormat ; JSON schema, LGPL-3.0 표시; schema 크기 not found. | DAG 문서 교환, 타입 및 필수 열 확인에 참고. 부품별 예약량, 차량 결합상태, 정차별 축하중은 별도 확장 필요. |

WfCommons 논문: Taina Coleman, Henri Casanova, Loic Pottier, Manav Kaushik, Ewa Deelman, Rafael Ferreira da Silva (2022), WfCommons: A Framework for Enabling Scientific Workflow Research and Development, Future Generation Computer Systems 128, 16–27, https://doi.org/10.1016/j.future.2021.09.043 . WfInstances 저장소는 workflow 한 실행당 JSON과 실제 측정 task runtime/CPU/memory/I/O를 제공한다고 명시한다. 파일별 라이선스 및 외부 application의 권리는 별도 확인한다. 출처: https://github.com/wfcommons/WfInstances .

Alibaba DAG 원 분석: Huangshi Tian, Yunchuan Zheng, Wei Wang (2019), Characterizing and Synthesizing Task Dependencies of Data-Parallel Jobs in Alibaba Cloud, ACM SoCC, https://doi.org/10.1145/3357223.3362710 ; 공개 저자 PDF https://cse.hkust.edu.hk/~weiwa/papers/tian-socc19.pdf . 데이터 자체는 https://github.com/alibaba/clusterdata . DAG의 숫자 식별자는 task_name에서 추출하며 접두 M/R은 선후행 종류를 결정하지 않는다. 원 데이터 설명에는 작업의 모든 인스턴스가 종료되어야 종속 task 착수 가능하다는 규칙이 있다. 이것은 5개 필수 재료의 AND를 검증하는 데 유용하지만, 생산·운송 수량을 따로 다루는 물류 의미는 새 스키마가 필요하다.

[제안] 외부 DAG에서 보존할 통계:

$$
n_j=|V_j|,\quad e_j=|E_j|,\quad
\bar f_j=|E_j|/|V_j|,\quad
d_j^{DAG}=\max_{\pi\in paths(G_j)}|\pi|.
$$

n_j는 노드 수, e_j는 간선 수, 평균 진입차수 f_bar는 노드당 부모 수, d는 경로상의 노드 수(무차원). 별도로 fan-in≥5 노드의 수/전체 노드 수, 최대 fan-out, 시작/종단 노드 수, 병렬 ready 노드 수를 계산한다. 정차·truck-tick·품목 수량을 별도 열로 유지한다. WfInstances는 학습과 평가를 서로 다른 application/instance로 구분하고 Alibaba는 같은 반복 job 템플릿의 누출을 피하기 위해 job family 단위 split을 권고한다. 이는 보고서의 설계 제안이며 실제 318개 및 Alibaba 전체 데이터를 다운로드·파싱한 결과는 not found.

## 4. 자동차 물류의 실제 가능성 검증 자산

DAG 순위에 효과가 있어도 화물·트랙터·트레일러·정차의 제약을 위반하면 그 스케줄은 사용할 수 없다. 일반 보고서는 관련 논문을 언급했지만 이번에는 내려받을 수 있는 인스턴스와 채점기 자체를 우선 확보한다.

### 4.1 정차별 하중·형상 검증

| 자산 / 저자·연도 | 취득·규모·라이선스 | 검증 범위 / 한계 |
|---|---|---|
| Krebs & Ehmke (2021), Instances for the Axle Weight Constraint in Combined Vehicle Routing and 3D Loading Problems, Magdeburg 대학 데이터 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full ; Semi-Truck_Trailer_2021.zip 241.33 KB, Gendreau_et_al_2006.zip 65.26 KB; CC BY 4.0 기관 메타데이터. 고객 30/60/90/120, 물품 200/400, 유형 10/100. | 실제 차량 자료를 추가한 축하중 벤치마크, 트랙터·트레일러 정적 반력 검산에 적합. 3L-CVRP이지 임의 pickup-delivery/도크/운전시간/생산 DAG 자료가 아님. 원 ZIP 내 전 필드·독립 정답 packing plan 검사 not found. |
| Krebs, Ehmke, Koch (2020), Instances for combined 3D Loading and Vehicle Routing Problems, Magdeburg 대학 데이터 | https://doi.org/10.24352/UB.OVGU-2020-139 ; https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full ; Overview.zip 1.51 MB, 고객 20/60/100, 물품 200/400, 유형 3/10/100; CC BY-SA 4.0. | 3L-VRPTW, 시간창·적재량·축하중·fragility·load-bearing 포함. 모든 정차의 pickup 재적재나 실제 트레일러 교체, 원 DAG는 not found. 파생 배포 시 SA 조항 유의. |
| CorinnaKrebs/Instances | https://github.com/CorinnaKrebs/Instances ; Gendreau, Ceschia, Pollaris 등의 관련 세트 목록; 전체 byte/별도 repo 라이선스 not found. | 2D/3D 모델을 구분, 비적층 설정은 물품 높이를 차량 높이로 맞추는 가공을 포함. 기관 데이터의 명시 라이선스를 우선. 원 논문의 자료 조건을 각 세트별로 확인한다. |

연결 논문: Corinna Krebs, Jan Fabian Ehmke (2021), Axle Weights in combined Vehicle Routing and Container Loading Problems, EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 ; 대학 공개 작업보고서 https://journals.ub.ovgu.de/index.php/FEMM-WPS/article/view/1954 . 연구는 단순한 총중량 제한이 충분하지 않고 적재 배치를 변경한 뒤 축반력을 다시 검사해야 함을 보여주는 모델을 제공한다. 원래 Gendreau 2006 자료에 축하중 정보가 없어서 추가했다는 것이 신규 데이터의 중요한 차이다(위 데이터 메타데이터).

Dirk Männel, Andreas Bortfeldt (2016), European Journal of Operational Research 254(3), 840–858, https://doi.org/10.1016/j.ejor.2016.04.016 ; (2018), EJOR 264(1), 119–137, https://doi.org/10.1016/j.ejor.2017.05.034 ; 공개 저자/기관 기록 https://journals.ub.ovgu.de/FEMM-WPS/de/article/view/152 및 https://journals.ub.ovgu.de/index.php/FEMM-WPS/article/view/150 . 3L-PDP의 54 benchmark 인스턴스 시험, 중간 하차 후 남은 박스 배치의 일관성(reloading ban)이라는 직접 관련 근거를 확인했다. 실제 54개 원 인스턴스의 독립 ZIP/라이선스/해 파일 공개 배포 경로는 not found. 논문 PDF를 공개 데이터라고 오인하지 않는다.

### 4.2 Pickup/Delivery 시간창과 교환 적재함

| 데이터 / 연구 | 취득·규모·권리 | 무엇을 시험하는가 / 함정 |
|---|---|---|
| Li & Lim PDPTW, SINTEF TOP | https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; 100/200/400/600/800/1000 task 세트가 각각 56/60/60/60/60/58개 = 총 354개(공식 안내 합산). ZIP 직접 다운로드. 라이선스 명시 not found. | sibling pickup/delivery, 시간창, 서비스·용량·거리; 1000-task 원본 LRC2_10_8/9 누락을 공식 문서가 명시. 거리/시간 double precision, 표시값 2자리 반올림, 차량 수 우선 후 거리인 계층 목적. 정수 거리 또는 거리만 목적의 기록과 직접 비교 불가. 차량 축하중 및 DAG 없음. |
| One-to-one PDPTWT with trailers (Drexl, 2020 online) | https://doi.org/10.1007/s10100-020-00690-w ; 논문 본문에 Li & Lim 변형 생성법, 별도 원 인스턴스 archive·라이선스·byte not found. | 트레일러 접근 불가 위치, 분리 및 환적 시간 시험. 타이트한 시간창/큰 단독 차 용량 때문에 trailer가 아예 필요 없는 benchmark가 생길 수 있음을 지적. 반드시 실제 결합/분리 행동이 필요한 case를 포함. |
| VeRoLog Solver Challenge 2014 Swap-Body VRP | https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ ; Challenge ZIP 38Mb, 새 형식 53Mb, compact 0.3Mb, 결과 ZIP 70Kb/350Kb(페이지 표기). https://verolog.euro-online.org/verolog-solver-challenge/ ; 데이터/솔버 SPDX 라이선스 not found. | PTV 협력 대회, 적재함 분리·주차·교환과 경로, 장비 구성을 검증. 다운로드 가능한 해와 best-known table 존재. 고정된 운행 조건에서만 비교, 동적 생산·5입력 DAG 아님. https://benchmark.gent.cs.kuleuven.be/sbvrp/en/results/instance_group/1 |
| E-TTRPTW (Ahmad Bassaleh, 2026, Zenodo 데이터) | https://zenodo.org/records/20623639 ; ZIP 135.3 kB, md5 933e962c50fa793f73bd89a105959bf2; 위치 타입·용량·비용·충전 및 일정한 속도. 권리 표기 Copyright AhmadBassaleh, 명시 재사용 라이선스 not found. | truck vs complete vehicle, 트레일러 접근/충전/시간창 분리. 전기차가 아닌 현 판에 충전 제약을 추가하지 않는다. 선행 생산 및 정차별 3D packing 아님. |

Li & Lim 계열 원 연구 참고: Haibing Li, Andrew Lim, Hongping Lim (2002), Solving the pickup and delivery problem, PACIS, https://aisel.aisnet.org/pacis2002/91/ . SINTEF에 집계된 자료의 목적은 공개 사이트에 명시된 계층형 목적 기준이다. 개별 논문의 DOI와 서로 다른 연도 표기(원 benchmark 및 후속 논문)는 데이터 버전 고정 시 따로 기록한다.

차량·트레일러의 분리된 식별 및 환적 모델의 관련 참고문헌: Michael Drexl (2014), Branch-and-cut algorithms for the vehicle routing problem with trailers and transshipments, Networks 63(1), 119–133, https://doi.org/10.1002/net.21526 . 해당 논문의 정확한 공개 artifact 및 실행시간 재현 not found. VeRoLog의 공식 2014 발표: https://www.euro-online.org/websites/verolog/verolog-solver-challenge-2014/ . 대회에서 솔버 실행 파일을 평가했다고 해서 모든 참가 코드가 오픈소스인 것은 아니다.

### 4.3 자동차 산업 대회: Renault ROADEF/EURO 2022

Alain Nguyen, Mohamed-Amine Khatouf, Christian Serrano (2022), Challenge EURO/ROADEF 2022 Truck loading, 문제정의 v1.6 (2022-08-29), https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf . 대회 공식 데이터 https://roadef.org/challenge/2022/en/instances.php ; 공식 저장소 https://github.com/renault-iaa/challenge-roadef-2022 .

[확인] 계획 트럭과 추가 호출 트럭, 시간창이 있는 적재 물품, stackability, 형상 및 질량, 조기 납품 재고비를 가진 자동차 인바운드 적재 문제다. 원 문제 문서의 큰 인스턴스 상한은 7주/260,000개 item/5,000 planned trucks이며 시간창은 1–5일로 기술된다. 이는 대회 데이터 규모 설명이지 TAKT 운행시간 범위가 아니다. 자료는 정해진 트럭 출발/도착을 활용하는 적재 중심 문제이며 임의 경로 재배차·상류 생산 DAG·실시간 잔량 관측과 같지 않다.

| 배포 파일 | 크기(공식 repo contents에서 직접 조회한 bytes) |
|---|---:|
| datasetA.zip | 18,869,008 |
| dataset_B.zip | 24,722,946 |
| dataset_C_1/2/3.zip | 11,908,986 / 17,441,991 / 20,452,295 |
| dataset_X_1/2/3/4/5.zip | 17,478,431 / 16,682,085 / 13,760,621 / 17,796,564 / 13,805,100 |
| checker.zip | 10,502,430 |
| visualizer.zip | 231,735 |

출처: https://github.com/renault-iaa/challenge-roadef-2022 ; https://api.github.com/repos/renault-iaa/challenge-roadef-2022/contents . A/B/C/X 파일군 및 checker/visualizer를 공식 배포 페이지가 직접 연결한다. 루트 LICENSE 및 데이터 재배포 명시 허가: not found. 다운로드해 검사 목적으로 쓰는 경우에도 대회 Rules와 별도 권리를 확인할 것. 데이터 파일 내 실측/합성 비율·차종별 실차 계측 원장: not found.

[실무] checker는 Java 필요, Windows checker.bat/Linux checker.sh. instances.csv로 인스턴스 및 보고서 경로를 지정한다. visualizer는 Windows 전용이며 toy instance와 해가 배포 archive에 들어 있다. 실제 checker 실행 및 출력 검산은 not found. 출처: https://github.com/renault-iaa/challenge-roadef-2022/blob/master/README.md ; https://roadef.org/challenge/2022/en/instances.php . 대회 B세트 qualification 결과표는 인스턴스별 최고 목적값 및 팀을 공개한다: https://roadef.org/challenge/2022/en/qualifresult.php . 최고 기록은 certified optimum이라고 자동 해석하지 않는다.

[제안] Renault checker는 적재 가능성 판정의 외부 회귀시험으로만 쓴다. 대회의 truck cost + early inventory 목적을 TAKT의 정지/지각/차량/재고 장부로 바꾸면 전혀 다른 benchmark가 되므로 원 checker 점수와 새 TAKT 비용을 나란히 두되 합산하지 않는다. Renault에서 허용하는 추가 트럭 호출도 29대 고정 팔에서는 금지한다.

## 5. 재사용 증거에 맞춘 수식·독립 검사기 계약

이 절은 일반 보고서 수식의 반복 대신 데이터 어댑터와 시험 오라클에 필요한 최소 규약을 정한다. 수식은 본 보고서의 정의/직접 유도이며 표준 물류 모형의 채택 선언이 아니다.

### 5.1 스키마와 관측 제한

시각 t에 정책의 정보 집합 F_t = 공개된 작지(r_j≤t), 관측 재고, 기존 예약, 확정한 투어의 관측 ETA/수량, 현재 생산·자원·법규 상태로 제한한다. 외부 workflow의 전체 실행 기록은 검사기만 읽으며 정책에는 미래 완료·실제 난수를 숨긴다. 프로젝트의 재고가 단일 (공장,품목) 수량이라는 제약을 보존한다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

각 작업 j, 배치 b, 입력 i=1..5에 대해 a_jbi = 필요 수량[개/품목 단위], x_jbi(t)=배분된 실가용량[동일 단위], z_jbi=이미 확정한 입고량을 둔다. 미확정 투어/생산 결과를 x 또는 z에 포함하지 않는다.

$$
g_{jbi}(t)=\max(0,a_{jbi}-x_{jbi}(t)),\quad
T_{jbi}=\inf\{s:x_{jbi}(s)\ge a_{jbi}\}.
$$

예측에서 committed z가 도착했을 때에만 x가 증가한다. 재고 중복 배분을 금지한다. 각 물량의 배정 합≤실제 가용량, 취소·재고 소비 시 재검사한다. 5입력 코플로는 5개 물량 요구의 집합이지 정확히 5대 트럭이 아니다. 배치 단위의 물질 준비 시각 C_mat=max_i T_jbi는 모든 입력이 배분되어 유지된 경우이며, 실제 착수 S는 공개 시각 및 설비 가능 시각도 고려한다. C_job은 물질 도착이 아닌 생산 종료. DAG의 v→u는 S_u≥C_v (starts-after)로 검증한다. 출처(원 추상화): https://doi.org/10.1145/2390231.2390237 ; https://doi.org/10.1109/TNET.2021.3116133 .

각 이벤트 레코드는 다음 필드를 포함하는 것을 제안한다: seed, arm, tick, decision_id, available_at, order_id, batch_id, part_id, qty, reservation_id, node_id, predecessor_ids, status, tractor_id, trailer_id, driver_id, tour_id, stop_idx, event_type, estimated_arrival, observed_arrival, load_before, load_after, feasible, rejection_reason. 입력의 출처/관측시각을 포함하여 미래 누출을 감사한다. 수량 배분 ID는 실제 로트 ID가 아니다.

### 5.2 목적식, 지표, 비선점 순위 오라클

$$
C_c=\max_{f\in c}C_f,\quad
JCT_j=C_j-r_j,\quad
F=\sum_j w_j(C_j-r_j).
$$

C_f는 배송 f 완료 tick, C_c 코플로 마지막 배송 완료, C_j 작업의 실제 종료, r_j 공개 tick, w_j≥0 무차원 가중치. 가중 평균의 분모 Σw_j; 무가중 평균은 작업 N. 완료하지 않은 작업에 임의 종료시간을 만들어 주지 않는다.

비선점 투어 h_b는 주행·빈 이동·도크·상하차·법정 휴식·기존 복귀의 중복 없는 차량점유 truck-tick. 여러 자원이 독립이면 h_b^T(tractor-tick), h_b^R(trailer-tick), h_b^D(driver-tick), h_b^dock(dock-tick)을 분리한다. cargo는 kg 또는 부품단위 재고 상태이지 truck-time이 아니다. 모든 배차는 기존 feasible 후보에서만 선택한다.

남은 트럭 시간 W_j는 DAG의 미실행·필수 투어 점유시간을 중복 없이 합산한 커버 근사다. 후보 투어가 알려진 단순 경우 W_j=Σ_b h_b. 미확정 후속 투어는 보수적 추정 또는 unknown으로 둔다. 물량과 후보가 겹치면 합이 상계·하계 어느 쪽인지 별도 표시한다.

$$
L_j(t)=\max_{\pi\in paths(G_j)}\sum_{v\in\pi} \hat p_v(t)
$$

L_j는 알려진 남은 운송/생산 노드 시간으로 계산한 critical-path 하한 후보[tick]. 아직 가능한 시작시각과 자원 충돌을 무시하므로 실제 종료 약속이 아니다.

[유도] 두 독립 비선점 작업이 같은 단일 차량을 점유하고 모두 공개되어 있다면 a→b vs b→a에서 ΣwC의 차는 w_b h_a − w_a h_b다. 따라서 h_a/w_a≤h_b/w_b인 순서가 두 작업에 유리하다(w>0). DAG의 중첩·복수 차량·도크·release·생산 지연이 들어오면 보장 없음. Smith, W.E. (1956), Naval Research Logistics Quarterly 3(1–2), 59–66, https://doi.org/10.1002/nav.3800030106 . 제안하는 비학습 팔은 w_j/(W_j+ε) 최대, ready 노드의 downstream tail L 최대, LAS 최소 등을 서로 분리한다.

$$
A_j(t)=\sum_{\text{완료된 귀속 투어 }b}h_{bj},\quad
PAS_j(t)=A_j(t)/\max(1,Z_j(t)).
$$

A_j의 단위는 truck-tick, Z_j는 완료한 논리 배송 묶음 수. 완료한 투어만 서비스로 기록하는 것은 비선점 축소 어댑터 선택이다. 혼적의 h_bj 배분은 합계≤h_b가 되도록 고정한다. 원 Parrot PAS=전송 bytes/완료 coflows이며 Z=0의 초기화 및 service 단위 변환은 본 제안과 구별한다. LAS/PAS는 잔여시간의 보장이 아니고 반복·heavy-tail 조건에서의 추론이다. 출처 https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; https://www.usenix.org/conference/nsdi19/presentation/gu . 외부 코드의 GPU-time을 차량 점유시간으로 단위 변경할 때 해당 변환을 명시한다.

기존 kit 점수 K와 upstream 점수 U는 실제 엔진의 규칙을 그대로 두고, 새 D는 위 후보에 대한 순위만 바꾸는 별도 팔이다. 논문에서 bytes를 동시에 여러 흐름에 분배하는 b_f(t)≥0, Σ_out b_f≤capacity 및 Σ_in b_f≤capacity와 달리 차량 선택 x_b∈{0,1}이다. 각 자원의 중복 점유 금지 조건:

$$
\sum_{b:\, t\in[S_b,E_b),\;b\text{ uses }r} x_b\le K_r(t),\qquad E_b=S_b+h_b.
$$

r은 해당 tractor/trailer/driver/dock ID 또는 자원 풀, K_r는 가용 자원 수. 단일 ID라면 최대 1. 투어 진행 중 재배차 없음. 이동이나 생산의 중첩을 허용하되 동일 자원 중복은 금지. 네트워크 근사 증명은 이러한 정수 스케줄에 옮겨지지 않는다. 근거 https://www.cs.cornell.edu/~ragarwal/pubs/sincronia.pdf ; https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf .

### 5.3 적재 오라클: 정차 내 모든 행동에 대한 검산

정차 k, 화물 l의 상태 z_lk∈{0,1}, 하차 u_lk 및 상차 p_lk∈{0,1}이면 z_l,k+1=z_lk−u_lk+p_lk. u_lk≤z_lk이며 pickup 선행과 중복 상차 금지. 정차 안에서 두 작업의 실제 순서에 맞추어 매번 검사한다. 물품 좌표가 x,y,z[m], 방향별 치수가 L,W,H[m]이면 컨테이너 내부 bounds, pairwise box non-overlap, 하역 접근성, fragility 및 적층 강도 등 **지원되는** 조건을 확인한다. 논리 수량 보존만으로 적재 형상이 보장되지 않는다. 출처: https://doi.org/10.1016/j.ejor.2017.05.034 ; https://doi.org/10.24352/UB.OVGU-2020-139 .

다음은 정적 힘·모멘트 평형으로 직접 유도한 단순 2지지 모델이다. 트레일러 kingpin 원점, trailer axle group 거리 L_R[m], tare m_R[kg] 중심 x_R[m], 화물 m_l[kg] 중심 x_l[m]이면 kg-equivalent 반력:

$$
A_R=\frac{m_Rx_R+\sum_l z_{lk}m_l x_l}{L_R},\qquad
P=m_R+\sum_l z_{lk}m_l-A_R.
$$

트랙터 전축 원점, 휠베이스 L_T, tare m_T 중심 x_T, pin 위치 x_P에 대해

$$
A_{rear}=\frac{m_Tx_T+P x_P}{L_T},\quad
A_{front}=m_T+P-A_{rear}.
$$

모두 kg-equivalent, N 변환은 ×g[m/s²]. gross m_T+m_R+Σz_lk m_l과 A_R+A_rear+A_front가 일치해야 한다. 각 축군 한도와 조향 최소 하중 등은 실제 차량·경로·판의 기존 검증 값으로 검사한다. 동적 제동/곡선/서스펜션·각 개별 축 분배까지 인증하는 식은 아니다. 데이터/정적 모델 출처: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.24352/UB.OVGU-2021-023 .

[독립 Python 실행] 합성 축하중 반례: m_T=6000 kg, x_T=2 m, L_T=4 m, x_P=3.5 m, m_R=2000 kg, x_R=3 m, L_R=6 m; 4000 kg 화물 2개 x=-1 m와 x=7 m. 앞 화물은 kingpin보다 앞에 있을 수 있도록 가정한 축소 형상이다. 합성 최대 trailer axle=5500 kg-equivalent, gross 한도=18000 kg, 다른 조건은 이 사례에서 가용으로 두었다. 법적 실제 한도가 아니다.

| 정차 상태 | gross kg | trailer axle kg-eq | pin kg-eq | tractor front / rear kg-eq | trailer axle 검증 |
|---|---:|---:|---:|---:|---|
| 출발(두 화물) | 16000 | 5000.000 | 5000.000 | 3625.000 / 7375.000 | 통과 |
| 앞 화물 4000 kg 하차 | 12000 | 5666.667 | 333.333 | 3041.667 / 3291.667 | 실패 |

하차 후 gross는 줄었는데 트레일러 축반력이 666.667 kg-eq 증가한다. 음의 모멘트 항이 제거되기 때문이다. 이 계산은 실측차량이 아니라 본 보고서의 새 fixture이다. 축반력 검사기가 출발만 확인하거나 gross만 확인하면 false accept한다. 수식 기반 재현값은 Python으로 계산했다. 실제 geometry, 하중 제한, 안전 검증은 대학 인스턴스와 현 차량 제약에서 읽어야 한다.

검증기 metric: false accept = #(oracle infeasible, engine feasible)/#oracle infeasible, false reject = #(oracle feasible, engine infeasible)/#oracle feasible. 분모가 0이면 N/A. 항목별 판정과 정차 번호, 실패한 최소 제약을 기록한다. 배차 순위가 좋다는 이유로 이 기준을 완화하지 않는다.

## 6. 원 출처 성능과 재현성: 수치의 적용 범위를 제한

사용자 seed URL 3건을 직접 열었으며 HKUST timeout, Elsevier 403, IEEE 418이 발생했다. 대체 기관·저자 원문을 열어 확인했다. Parrot 및 Sincronia 첫 페이지 screenshot은 성공; POCO 및 Renault PDF screenshot은 cache miss로 원문 텍스트 확인 범위에 한정했다. 원 보고서의 수치 전체를 복사하지 않고 새로운 자산의 재현 목표와 비교 대상만 제시한다.

| 원 연구 (저자·연도·venue) | 보고한 성능 / 런타임 | 이번 재현 상태 및 URL |
|---|---|---|
| Li et al., 2022, IEEE TCC, Parrot | Aalo 대비 총 JCT 최대 58.4% 감소. 실제 추론 wall-clock/전체 코드 not found. | 60-job 입력 후보와 workload 생성 조건 확인; 완전 replay 미확보. https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; https://github.com/SymbioticLab/Tiresias/blob/master/simulator/60_job.csv |
| Agarwal et al., 2018, SIGCOMM, Sincronia | 최대 약 8배 성능 개선 보고, 모형 아래 4-근사; 독립 동일 장비 wall-clock 수치 not found. | 생성기·시뮬레이터·실제 구현 확보, 미빌드. https://www.cs.cornell.edu/~ragarwal/pubs/sincronia.pdf ; https://github.com/sincronia-coflow |
| Gu et al., 2019, USENIX NSDI, Tiresias | YARN 기반 자원관리 대비 평균 JCT 최대 5.5배 개선 보고. CPU 시간 비교 not found. | 60-job CSV 확인, GPU 자원 scheduler 실험이지 coflow 전용 순위 결과 아님. https://www.usenix.org/conference/nsdi19/presentation/gu ; https://github.com/SymbioticLab/Tiresias |
| Tian, B.; Tian, C.; Dai, H.; Wang, B. (2018), IEEE INFOCOM MCS | 일반 보고서가 원문에서 확인한 Aalo 대비 평균 JCT 최대 33.48% 감소, LP-OV-LS 대비 가중 JCT 최대 83.31% 감소, 실행시간 20배 이상 빠름. 그러나 Aalo보다 MCS 실행은 느렸다고 보고됨. | 공개 Facebook trace에 synthetic DAG/weights를 부여한 조건. 원 MCS 코드·seed·생성 파일은 not found. 이전 보고서의 검증값으로 명시하고 본 보고서의 독립 실측으로 주장하지 않음. https://dawww.nju.edu.cn/__local/A/CE/CE/2C1F221E0869EA9B788E85C2BBE_96336194_571FA.pdf?e=.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md |
| Xin Wang, Hong Shen (2023), Future Generation Computer Systems 146, 195–206 | 가중 JCT 최대 33.88% 감소 보고, policy network 규모 O(dn)→O(d). 이는 모델 파라미터 규모 비교이지 wall-clock 보장 아님. | 출판사 전체 접근 실패, 저자 기관 초록 확인. 실제 데이터 세트 버전, 학습/평가 split·코드/라이선스/실행시간·가중치 not found. https://www.sciencedirect.com/science/article/abs/pii/S0167739X23001541 ; https://doi.org/10.1016/j.future.2023.04.020 ; https://research.mpu.edu.mo/en/publications/online-scheduling-of-coflows-by-attention-empowered-scalable-deep/ |
| Penghao Sun et al. (2020), IJCAI, DeepWeave | 일반 보고서에서 보고한 비교 대상 대비 JCT 최소 1.7배 speedup. | 공식 코드·checkpoint·실험 trace bundle 및 licence not found, 기존 보고서 값 재인용. https://doi.org/10.24963/ijcai.2020/458 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X001/webgpt.md |
| Luo, Fan, Xing, Yu (2023), IEEE/ACM ToN, POCO | 허용 누락 아래 deadline과 completeness 조절; 5종 전부 요구하는 제조 개선율 not found. | 직접 이식 금지, 논문만 확인. https://ieeexplore.ieee.org/abstract/document/9826834 ; https://shouxi.name/publications/ton22-poco.pdf |

정량 비교 정의: speedup = JCT_base/JCT_new; 감소율 = (JCT_base−JCT_new)/JCT_base×100%. 분모는 기준의 양수 지표이며, 동일 job cohort·가중치·지평 조건에서만 비교한다. 실제 wall-clock은 스케줄러 계산시간[ms]이고 JCT는 모델 내부 완료시간[tick 또는 s]이다. 평가 목적·하드웨어·전체 workload가 다른 논문 간 런타임 값을 직접 비교하지 않는다. 위 논문 수치를 합치거나 평균내어 예상 TAKT 개선율로 제시하지 않는다.

추가 발견한 논문과 자료 중 공식 공개 Parrot 구현, 원 MCS/G-DM 학습/비학습 전체 재현 패키지, DeepWeave 및 Wang/Shen 공식 실행 파일·가중치, 실제 coflow scheduling 경진대회에서 동일 DAG와 트럭 constraint를 적용한 공개 세트: not found. 이름이 유사한 LLM ParrotServe는 대상이 아니다. 이 영역에서 확인된 공개 대회는 적재/경로 검증용 ROADEF와 VeRoLog이며, coflow 자체의 competition 결과로 오인하지 않는다.

## 7. 새 독립 synthetic replay: 원 일반 보고서에 없던 네 입력의 실제 배송 묶음 + 외생 작업

일반 보고서의 3투어/4종 시작 재고 사례를 그대로 복사하지 않는다. 여기서는 A 공장에 직접 배송 네 품목의 투어 d를 추가해 다섯 입력 모두 실제 배송을 통해 준비하도록 했다. B는 다른 독립 작지로 4품목 기존 재고가 있고 다섯 번째를 b로 배송한다. 정차별 축하중 검산은 §5.3에서 별도로 시험했다. 아래 값은 새로 설정한 합성 가정이며 원 실제 baseline의 단가·거리·정확한 mode 1/2 구현이 아니다.

### 7.1 입력 및 판별 기대값

모든 작업은 0틱에 공개, A/B 납기 H=13틱, 수량 1, 동일 가중치 1. 조립 1틱. 트럭 1대, 운전자·트랙터·트레일러 각 1, 투어 비선점, 상류 생산은 차량과 병행. 동일 후보·외생 작업·재료량·시간을 한 인스턴스 내 모든 팔에서 고정한다. h에는 축소 모형에서 일정하다고 가정한 투어 전체 점유가 포함되고, 하차 완료와 다음 차량 가용시각을 동일하게 간주한다. 실제 복귀/휴식/도크·질량·공간 검증은 이 시간 모형에서 따로 계산하지 않으며, §5의 오라클과 실판 엔진으로 검사해야 한다.

| 투어 | 점유 tick | 선행/도착 | 효과 |
|---|---:|---|---|
| u | 2 | 0부터 ready | 상류 U 원료 1, 하차 뒤 3틱 생산 |
| a | 2 | u 완료+3부터 ready | A의 5번째 입력 |
| d | 2 | 0부터 ready | A의 나머지 4개 입력 각 1 |
| b | 6 또는 1(서로 다른 합성 인스턴스) | 0부터 ready | B의 5번째 입력 |
| x | 1(별도 외생 수요 포함 인스턴스) | 0부터 ready | 독립 상류 X 원료, 생산 1틱, X 납기 3 |

A: C_A=max(C_a,C_d)+1. B: C_B=C_b+1. X가 있으면 C_X=C_x+1. 외생 x 포함 여부는 별도 실험 인스턴스이며 한 인스턴스에서 정책에 따라 제거하지 않는다. 모든 수치·tie-break는 본 보고서에서 결정한 fixture 값이다.

팔: K는 현재 직접 배송으로 한 배치가 즉시 완성되는지를 먼저 보는 next-kit proxy, U는 후속 배송 시간이 확정되지 않았을 때 원 FIFO/release tie order로 돌아가는 upstream proxy, D는 ready 노드의 downstream tail(고정 추정 u=8,d/a=3,b=h_b+1,x=2) 최대, LAS는 작업에 귀속 완료된 truck-time 최소, G는 X가 ready일 때 X 먼저 보호하는 별도 guard 실험. K/U는 실제 mode 1/2와 동일 구현이 아니며, 그 약점을 축소 모델에 명시적으로 반영한 proxy이다. 기본 동률 ID b,u,d,a,x. guard의 강제 보호는 검증 목적의 가정이고 현 제품 채택 아님.

### 7.2 실행 코드(표를 생성한 재현 코드)

~~~python
from collections import defaultdict

def replay(bdur, policy, external=False, H=13):
    dur = {'u':2,'d':2,'a':2,'b':bdur,'x':1}
    base = {v:k for k,v in enumerate('budax')}
    todo = set('udab' + ('x' if external else ''))
    t = 0
    release_a = None
    arrivals, log = {}, []
    svc = defaultdict(int)
    while todo:
        ready = [v for v in todo if v != 'a' or
                 (release_a is not None and release_a <= t)]
        if not ready:
            t = release_a
            continue
        def rank(v):
            job = 'A' if v in 'uda' else ('B' if v=='b' else 'X')
            kit = (v=='b' or v=='a' and 'd' in arrivals
                   or v=='d' and 'a' in arrivals)
            tail = {'u':8,'d':3,'a':3,'b':bdur+1,'x':2}[v]
            if policy=='K': return (-int(kit),base[v])
            if policy=='U': return (base[v],)
            if policy=='D': return (-tail,base[v])
            if policy=='LAS': return (svc[job],base[v])
            if policy=='G': return (-(v=='x'),-tail,base[v])
        v = min(ready,key=rank)
        start = t
        t += dur[v]
        todo.remove(v)
        arrivals[v] = t
        log.append((v,start,t))
        svc['A' if v in 'uda' else ('B' if v=='b' else 'X')] += dur[v]
        if v=='u': release_a = t+3
    close = {'A':max(arrivals['a'],arrivals['d'])+1,
             'B':arrivals['b']+1}
    if external: close['X'] = arrivals['x']+1
    upstream = min(H,arrivals['u']) + (
        min(H,arrivals['x']) if external else 0)
    assembly = sum(min(H,close[j]-1) for j in 'AB')
    busy = sum(max(0,min(H,e)-s) for _,s,e in log)
    ontime = sum(close[j] <= (3 if j=='X' else H) for j in close)
    return (log, close, sum(close.values()),
            sum(close[j]<=H for j in 'AB'), ontime,
            upstream, assembly, busy)

for b,e in [(6,False),(1,False),(6,True)]:
    for p in ('K','U','D','LAS','G'):
        print(b,e,p,replay(b,p,e))
~~~

이 코드를 현재 채팅 Python 환경에서 실행하여 3×5=15개 조합의 수치를 얻었다. 종료까지의 합은 진단값으로 지평 이후를 포함하지만, 완료/정시/정지/점유는 H에서 판단한다. 지평 이후의 tick에 기존 장부 비용을 부과한다는 뜻이 아니다. 모든 작업이 실제로 공개된 경우만 다루므로 미래 미공개 job을 미리 넣지 않는다. 정지 tick은 시작부터 재료 미준비라는 합성 조건에서 각 공장의 대기를 H로 절단해 합산했다.

### 7.3 실행 결과

| 인스턴스 | 정책 | 실행 순서 (각 구간 상세 아래) | C_A/C_B/C_X | 끝까지 ΣJCT | H 내 A/B 완료 | 납기 충족 전체 | 상류 대기 tick | 조립 대기 tick | H 내 truck-tick |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| b=6, X 없음 | K | b,u,d,a | 14/7/– | 21 | 1/2 | 1/2 | 8 | 19 | 12 |
| 같은 | U | b,u,d,a | 14/7/– | 21 | 1/2 | 1/2 | 8 | 19 | 12 |
| 같은 | D | u,b,d,a | 13/9/– | 22 | 2/2 | 2/2 | 2 | 20 | 12 |
| 같은 | LAS | b,u,d,a | 14/7/– | 21 | 1/2 | 1/2 | 8 | 19 | 12 |
| 같은 | G | u,b,d,a | 13/9/– | 22 | 2/2 | 2/2 | 2 | 20 | 12 |
| b=1, X 없음 | K | b,u,d,a | 9/2/– | 11 | 2/2 | 2/2 | 3 | 9 | 7 |
| 같은 | U | b,u,d,a | 9/2/– | 11 | 2/2 | 2/2 | 3 | 9 | 7 |
| 같은 | D | u,d,b,a | 8/6/– | 14 | 2/2 | 2/2 | 2 | 12 | 7 |
| 같은 | LAS | b,u,d,a | 9/2/– | 11 | 2/2 | 2/2 | 3 | 9 | 7 |
| 같은 | G | u,d,b,a | 8/6/– | 14 | 2/2 | 2/2 | 2 | 12 | 7 |
| b=6, X 있음 | K | b,u,d,x,a | 14/7/12 | 33 | 1/2 | 1/3 | 19 | 19 | 13 |
| 같은 | U | b,u,d,x,a | 14/7/12 | 33 | 1/2 | 1/3 | 19 | 19 | 13 |
| 같은 | D | u,b,d,a,x | 13/9/14 | 36 | 2/2 | 2/3 | 15 | 20 | 13 |
| 같은 | LAS | b,u,x,d,a | 14/7/10 | 31 | 1/2 | 1/3 | 17 | 19 | 13 |
| 같은 | G | x,u,b,d,a | 14/10/2 | 26 | 1/2 | 2/3 | 4 | 22 | 13 |

대표 시간선:
- b=6 K/U/LAS: b[0,6), u[6,8), d[8,10), U 생산[8,11), a[11,13).
- b=6 D/G: u[0,2), U 생산[2,5), b[2,8), d[8,10), a[10,12).
- b=1 K/U/LAS: b[0,1), u[1,3), d[3,5), U 생산[3,6), a[6,8).
- b=1 D/G: u[0,2), d[2,4), b[4,5), U 생산[2,5), a[5,7).
- b=6 X 포함 K/U: b[0,6), u[6,8), d[8,10), x[10,11), a[11,13).
- X 포함 D: u[0,2), b[2,8), d[8,10), a[10,12), x[12,13).
- X 포함 LAS: b[0,6), u[6,8), x[8,9), d[9,11), a[11,13).
- X 포함 G: x[0,1), u[1,3), b[3,9), d[9,11), a[11,13).

[실행 해석] 기본 D는 A/B 완료 1→2건, 전체 재료 대기 27→22tick, 같은 점유 12truck-tick이나 끝까지 ΣJCT 21→22 (4.76% 증가)다. 지평 내 완료와 끝까지 JCT 최소화는 달라진다. 짧은 b 사례 D는 완료 2→2로 이득 없고 ΣJCT 11→14 (27.27% 증가). X 포함에서 D는 조립 완료 1→2로 늘리지만 X 종료 12→14로 지평 밖으로 밀어내 새 미결을 만든다. X의 재료 대기 11→13이다. 상류 합계는 U의 개선 덕분에 19→15로 줄어도 외생 상류 개별 작업의 악화는 숨겨진다. 즉, aggregate upstream idle만 봐서는 starvation migration을 못 잡을 수 있다. 별도 G는 X 납기를 보호하지만 A를 완료하지 못해 조립 완료 이득을 상쇄한다.

[반증] 'DAG CP가 항상 더 좋은 완료시간·완료작지·모든 상류 수요를 가져온다'는 보편 명제는 이 합성 사례에서 거짓이다. 이 반례는 실제 Leipzig 효과의 방향을 결정하지 않는다. 기존 장부 단가와 엔진 로직을 알지 못하여 가상의 비용 절감액은 산출하지 않았다. LAS/D/guard 이외 PAS 전체 Parrot 재현은 not found.

## 8. Leipzig 29대 짝 replay의 재현 패키지 및 현재 blocker

[내부] 현 판의 5입력과 29대·허브 복귀·24,780틱·30초 단위는 프로젝트 Q108 문서에 있다. Q108은 기존 kit mode1의 상류 하차 감소와 mode2의 대부분 폴백을 보고한다. 출처 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md . 이전 측정은 신규 DAG 정책의 결과가 아니다.

이번에 GitHub master 루트와 context/files를 직접 조회했다. https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents?ref=master ; https://api.github.com/repos/moobaek/Testing_AI_agents_for_public_use/contents/platform_all?ref=master ; https://github.com/moobaek/Testing_AI_agents_for_public_use/tree/master/research-loop/context/files . platform_all은 gitlink(조회 SHA 575435617666f31971ed5068d7a68c403b0191ef, submodule_git_url=null)로 나타났다. 현재 실행 환경에는 프로젝트 요약 3개만 있고 TS 실행 체크아웃·기존 per-seed 원시 로그·DAG 구현·정확한 실행 명령이 없다. 내부 checklist는 원시가 SSD에 있고 계측과 기존 checkpoint 기능을 검수 중임을 설명한다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md . 이를 접근할 수 있는 원 엔진의 실행 증거로 잘못 읽지 않았다.

따라서 **29대 실제 15짝 DAG replay는 실행하지 못했다: not found.** 별도로 신규 15개 합성 시드에 29대라고 이름만 붙여 대체하지 않는다. 원 seed 목록은 기존 kit 시험과 정확히 일치하는 자료를 먼저 확보해야 한다. 이전 복귀 선택 실험 문서에 적힌 9256–9270을 발견해도 같은 kit 시험의 명단/파일 SHA임을 확인하기 전 임의 고정하지 않는다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 8.1 원 입력 봉인 계약(제안)

manifest는 simulator_commit, board_hash, seed_list, initial_state_hash, order_release_stream_hash, production_rng_stream_hash, travel_rng_stream_hash, ledger_version, legal_checker_version, candidate_generator_hash, return_mode, fleet=29, horizon_ticks=24780, tick_seconds=30, policy_hash, wall_clock_budget, tie_break, artifact_sha256를 포함한다. 기존 후보 생성·차량 수·복귀·물리 검증·수요·장부를 고정하고 계측 sidecar를 원 판 해시에서 분리한다. 분기별 동일 seed라도 호출 순서가 변하면 외생 난수가 달라질 수 있으므로 독립 event-keyed streams 또는 사전 고정된 외생 입력으로 검증한다. 이는 재현 설계 제안이다.

팔 B0=기존 release/distance, B1=unchanged kit score, B2=unchanged upstream-value score, D1=CP, D2=weighted remaining truck-time, D3=LAS/PAS, D4=guard. B1/B2를 약화시키지 않는다. B2의 미확정 후속 운송 폴백을 그대로 기록한다. DAG 계측만 켠 B0의 행동/원 장부 해시가 동일한지 먼저 시험한다. 새 guard·복귀 설정·장부 변경은 각각 별도 비교다. 출처(내부 행동/계측 계약) https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md .

### 8.2 측정 및 결과 파일

| 표/파일(이 보고서에서 제안) | 필수 열 및 단위 |
|---|---|
| order_events | seed, arm, order ID, plant, external/internal, release/due/close tick, qty, status at H, blocked reason |
| batch_barrier_events | 5개 필요량, 배분량, 각 실입고 tick, C_mat, line_free, start, end, unmet items |
| tour_events | 자원 ID, stop sequence, 출발·도착·종료, 실제 pickup/drop, feasible, axle/volume/legal rejection, h breakdown |
| decision_log | 후보 집합 hash, 기존 K/U score, DAG features, 선택, unknown/fallback, 계산 wall-clock ms |
| per_seed_ledger | 원 장부 총합 및 항별 값, 조립/상류 정지, OTIF 분자/분모, 미결 지각 진단, 외부수요 미결, 신규 법 위반/막힘 |
| paired_diff | 기준과 새 팔의 seed 일치, 각 지표 차이, 95% interval, seed별 승/무/패 |

지평 H=24,780틱은 8.6041667일(24,780×30/86,400의 직접 변환), 총 최대 보유 차량시간 29×24,780=718,620 truck-tick이다. actual busy fraction=Σ 실제 점유 truck-tick/(29H), 자원 ID별 점유 합은 용량 이하여야 한다. trailer-only waiting은 tractor busy와 분리. 실제 material starvation tick은 기존 engine 분류로 측정하며, 비교 분모를 demand-eligible plant-tick 또는 전체 plant-tick 중 어느 것으로 했는지 고정한다. 상류 독립 external 주문별 완료 및 미결 나이, 새 막힘 ID를 집계하여 합산 정지 감소가 특정 작지의 악화를 숨기지 못하게 한다.

기존 장부의 close-only 지각 비용은 바꾸지 않는다:

$$
L^{old}=\sum_{j:C_j\le H}\lambda_jQ_j\max(0,C_j-due_j).
$$

lambda 단위 [통화/(품목단위·tick)], Q_j 작지량, due_j 납기 tick. 진단 지표만 별도 계산한다.

$$
U_H=\sum_{j:r_j\le H,\, C_j>H}Q_j\max(0,H-due_j)
$$

U_H의 단위는 미결 지각 unit-tick, 비용에 합산하지 않는다. C_j 미완료는 +∞ 기호로 처리하며 지각비가 없어 미결을 경제적 이득으로 오해하지 않는다. OTIF = #due in run and closed≤due / #due in run, 동일 cohort, 미결은 실패. 기존 장부 정의/의심 한계는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

짝 비교 seed s의 Delta_s=Y_{D,s}−Y_{B,s}. 평균 ΣDelta_s/n, SE=sd(Delta)/sqrt(n), 기존 paired bootstrap 방식에 맞추어 seed index 복원 추출의 2.5/97.5 분위수를 보고한다. 난수와 횟수는 사전 고정. 15짝만으로 비용의 작은 효과를 판별하기 어려울 수 있다는 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md . 데이터 누락 seed를 임의 제외하지 않는다.

### 8.3 현 결과표

| 기존 29대 동일 seed 대상 | B0 | B1 kit | B2 upstream | D1 CP | D2 W | D3 LAS/PAS | D4 guard |
|---|---|---|---|---|---|---|---|
| 신규 원시 실행 결과 | not found | not found | not found | not found | not found | not found | not found |
| 원 장부 비용/OTIF/완료 작지 | not found | not found | not found | not found | not found | not found | not found |
| 상류 외생 작지/새 막힘 | not found | not found | not found | not found | not found | not found | not found |
| 정책 wall-clock 및 폴백율 | not found | not found | not found | not found | not found | not found | not found |
| 법규·정차 적재 재검사 | not found | not found | not found | not found | not found | not found | not found |

[반증 계약] B1과 B2 각각 대비 전체 완료작지가 증가하지 않거나, 조립 이득이 독립 상류 수요의 악화/새 막힘으로 상쇄되면 DAG 개선 가설을 채택하지 않는다. 구간이 불확실하면 증거 부족으로 판단한다. 기존 비용 bound와 OTIF margin, 법 위반 0, 새 막힘 없음은 원 판정 계약을 유지한다. 계약의 정확한 수치·현재 실행 CLI·per-seed 원시 파일은 not found. 실행 없이 효과가 좋다거나 기각됐다고 결론 내리지 않는다.

## 9. 확보 순서와 재현성 패키지 제안

원 일반 보고서에서는 정책 수학에 초점을 맞췄다. 이번 시각은 도입 판단 전에 무엇을 검증할지 계층화한다.

| 층 / 확보 순서 | 입력 / 검증기 | 통과 조건 | 하지 못하는 검증 |
|---|---|---|---|
| L0 schema/권리 | 파일 hash, LICENSE, unit, source URL, upstream generator commit | 동일 입력 재읽기, 검증된 사용권 | 실제 물리 및 성능 |
| L1 flow 단위 | Facebook 526 + Tiresias 60 | 데이터 parser 및 순위 모듈의 형식 보존 | DAG/실제 차 |
| L2 DAG 단위 | WfInstances 및 작은 Alibaba DAG | topological order, AND barrier, release masking, 수량 no double count | 실제 BOM/트럭 거리 |
| L3 정차 적재 | Krebs 2021/2020, Li & Lim, Renault checker toy | 매 stop 및 동작 뒤 적재/축반력/시간창 검증, 독립 오라클 일치 | 전체 생산 성능 |
| L4 자원 구성 | VeRoLog swap-body, 축소 trailer fixture | 연결/분리·위치·중복 점유 검증 | 실도로 모든 규정 |
| L5 정책 비교 | 본 보고서 §7 Python 및 확장 생성기 | 장점·반례 모두 재현, 기준 B1/B2를 유지, 수요 고정 | 실판 통계 |
| L6 실제 Leipzig | 봉인된 TS 엔진 및 29대 동일 seed | 기존 장부/OTIF/상류/신규 막힘/법규/시간 계약 | 타 공장으로 일반화는 추가 실험 필요 |

표에 언급한 자료의 다운로드·권리 출처는 §1–4에 기재했다. L0–L6은 제안한 순서이며 어떤 층의 통과가 다음 층의 성능 보장을 뜻하지 않는다.

생성기용 축소 매개변수로 상류 깊이, fan-in 5, 재고부족량, committed 비율, 동시 공개 주문 수, 직접 투어와 상류 생산시간 비율, 외생 상류 주문 비율, 차량/트레일러/도크 수, 중간 하역으로 인한 축위반 등을 독립 변화시킨다. 합성 실험에서는 별도 instance로 부하를 바꾸되 실제 Leipzig 비교에서 수요를 삭제하거나 수정하지 않는다. 파일별 source_url, data_kind(measured/sanitized/derived/synthetic), license, download timestamp, file_sha256, units, schema_version, generator_seed, split, intended_validation, known_defects를 저장한다. 기하·법규 범위의 가짜 값은 fixture 전용으로 태깅한다.

재현 코드/데이터 재사용 우선순위: 권리가 명확한 Sincronia Apache-2.0 코드 및 Tiresias Apache-2.0 소스의 아이디어, Magdeburg CC BY 4.0 데이터, WfCommons LGPL-3.0 schema/도구. CC BY-SA 데이터의 파생 배포 의무를 따로 검토한다. no-license Facebook/CoflowSim·대회 데이터는 취득과 재배포를 구분한다. 새 실판 구현에는 네트워크 코드 전체를 가져오기보다 독립 함수와 합성 검사기로 시작한다. 사용허가 조항 원문: https://www.apache.org/licenses/LICENSE-2.0 ; https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-sa/4.0/ ; https://www.gnu.org/licenses/lgpl-3.0.html .

## 10. 한계 및 최종 추천 대응

- 직접 검산은 Facebook/Tiresias 파서, Sincronia 인자 및 라이선스, 합성 정책 15회, 정적 하중 2상태에 한정된다. 대용량 trace 및 ZIP 파일 전체를 다운로드하여 원 저자 솔버나 checker를 실행한 것은 아니다.
- 정확한 Parrot 전용 flow matrix·seed, 공식 구현, 알고리즘별 동일 환경 runtime: not found. 60-job CSV가 논문의 실제 복사본인지를 hash로 확정할 수 없지만, 참고문헌·작업 수·필드가 맞는 강한 후보라는 점이 새 성과다.
- 공개된 자동차 인바운드 benchmark와 데이터센터 DAG 자료의 교차 결합은 합성이다. 현실의 Leipzig 실제 물품·차종·도크·공정·수요 분포를 측정한 것이 아니다.
- 일부 GitHub 공개 페이지·PDF 그림 접근은 실패했으며 연결의 직접 파일/라이선스 조회 및 기관/저자 대체 원문으로 확인 범위를 제한했다. 외부 source의 최신 build, 오류 이슈 전체, 재배포 허가의 법률 검토는 not found.
- 실제 29대 replay는 엔진·시드 원장·실행 인터페이스가 접근 가능한 형태로 없어서 not found. 기존 Q108 결과를 새로운 DAG 결과로 채우지 않았다.
- 합성 가정(H=13, b=1 또는 6, 1대, 상류 3틱, X 납기 3, 단순 순위와 하중 가정)은 사용자 승인 없이 독자적으로 정한 시험 fixture다. 실제 채택된 레버나 비용 변경이 아니다.

### 최종 추천: 이 시각이 바꾸는 것 → 근거 URL

| 우리 사례에서 바꿀 사항 | 재사용 근거 URL | 판정 |
|---|---|---|
| Parrot는 정확 원 코드 대신 실제 인용 입력 후보 60-job CSV부터 봉인 | https://cic.tju.edu.cn/faculty/liwenxin/pdf/efficient_online_tcc20.pdf ; https://github.com/SymbioticLab/Tiresias/blob/master/simulator/60_job.csv ; https://www.usenix.org/conference/nsdi19/presentation/gu | 입력 확인, 정확 재현 보류 |
| 비학습 ordering과 allocation을 독립 검증하고 generator seed/CLI 오류를 통제 | https://github.com/sincronia-coflow/workload-generator/blob/master/trace_producer.py ; https://github.com/sincronia-coflow/simulator ; https://www.cs.cornell.edu/~ragarwal/pubs/sincronia.pdf | 우선 시험 |
| Facebook 단일 trace와 실 DAG 자료를 별도 계층에서 사용 | https://github.com/coflow/coflow-benchmark ; https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/trace_2018.md ; https://wfcommons.org/instances | DAG 구조와 배송량을 구별 |
| 정차마다 축하중·3D 적재 재검사, tractor/trailer/cargo 독립 회귀시험 | https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://benchmark.gent.cs.kuleuven.be/sbvrp/en/problem/ | 안전·가능성의 선행 관문 |
| 자동차 적재 checker/공개 best-known 결과를 외부 적재 검증에 이용, 대회 목적을 원 장부와 분리 | https://roadef.org/challenge/2022/en/instances.php ; https://github.com/renault-iaa/challenge-roadef-2022 ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ | 다운로드 확인, 실행 미확인 |
| 완료율, JCT, 독립 외생 상류의 새 미결을 동시에 검증; 고정 CP 순위가 항상 유리하다는 가설 폐기 | 본 보고서 §7 실행 코드 및 결과 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/queue/Q108-kit-score-starves-upstream.md | 합성 반례 확인 |
| 29대 Leipzig 동일 시드, unchanged kit/upstream 대조군, 기존 물리·법규·장부 및 수요 봉인 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md | 실제 실행 not found, 정책 채택 보류 |
