---
id: X024-webgpt-adjacent
question_id: X024
domain: dispatch-loading
source: webgpt-adjacent
title: 동시 배차의 군집 쏠림 억제
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #24 — 개별 점수의 문제가 아니라 여러 차량이 같은 부족 신호에 동시에 반응하는 구조가 쏠림을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X024 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X024 보완 연구 — 동시 배차 쏠림을 다른 분야는 어떻게 제어하는가 (2021–2026)

조사 기준일: 2026-11-28. 대상은 지역 자동차 제조 물류의 트럭·화물·정차점별 배차이다. 이 문서는 일반 조사와 중복되는 교과서적 설명을 최소화하고, 최근의 분산 시스템·대기행렬·제어·운영과학·행동경제·인과추론에서 가져올 추가 검증 방법에 집중한다. Deep Research는 사용하지 않았다.

**기존 보고서 확인:** GitHub 플러그인으로 master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X024/webgpt.md 를 읽었다(내용 blob SHA 1d111e1874d7497f4c8abc2de9a7ee9821edd3cc). 기존 보고서에는 TWF, LSQ, P2C, 지연 큐, TCP incast, 예약 수량, A/B/C 비교 팔, 물류 제약, LSQ 코드·클러스터 trace가 이미 포함되어 있다. 본편에서는 필요한 연결 정의만 재사용하고 LED의 후속 정리, JIQ 토큰 철회, edge schedule lag, Karmada의 2026년 사례, Kubernetes 버전 관측, 공급사슬 행동 모형 및 시장 실험 등을 보충한다.

표기: **[확립]** 특정 가정 안에서 증명된 정리 또는 해당 연구에서 관측한 결과, **[구현]** 공개 구현·제품 설계(보편적 관행이라는 뜻은 아님), **[쟁점]** 모형·조건에 따라 달라지는 주장, **[전이 가설]** TAKT에서 검증할 주장, **[제안/자체 유도]** 이 보고서가 정의하거나 계산한 내용. **not found**는 이번 조사에서 요청한 형태의 근거를 찾지 못했다는 의미이다. 문헌의 결과를 TAKT의 실측값으로 쓰지 않는다.

## 0. 결론 — 새로 바뀌는 것은 무엇인가

1. 배차자를 여러 개 쓰지 않아도 쏠림은 가능하다. **단일 순차 결정자와 물리 상태 추정기 사이의 가시성 지연**만으로 이미 소비한 여유 또는 부족량을 또 참조할 수 있다. Karmada v1.18이 2026-06-06 소개한 과잉할당 방지는 이 문제에 매우 가까운 공개 구현 사례다. 확정 작업을 물리적으로 반영하기 전에도 추정량에서 차감하는 방식이다. 단, TAKT에서 실제로 이 문제가 있다는 증거는 아니다. https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md ; https://karmada.io/blog/2026/06/06/karmada-v1.18/karmada-v1.18/
2. 정보의 나이 자체보다 **의사결정을 바꿀 만큼 상태가 틀렸는지, 자기 자신이 기록한 예약이 다시 읽히는지, 추정 오차에 대한 선택 함수의 반응 강도**를 봐야 한다. 최근 대기열 연구는 안정성·heavy-traffic 지연 최적성·진동의 조건을 구별한다. https://doi.org/10.1016/j.peva.2020.102146 ; https://doi.org/10.1287/moor.2020.1056 ; https://arxiv.org/abs/2205.00070
3. 확정 입고예정은 토큰과 유사하지만 토큰처럼 단순한 1개짜리 자원이 아니다. 유효 시한, 수량, 출고 자원, 차량, 도크, BOM을 가진 권리이다. 토큰 철회의 유무가 대기열 성능 모형 자체를 바꾼다는 2024년 연구를 참고하여 예약 전이·철회·중복 수신 시험을 추가하자. https://doi.org/10.1016/j.peva.2024.102427
4. **한 회차 안에서 조정해도 회차 간 관측 지연이 남으면 진동이 남을 수 있다.** 이번 보완 보고서에서 직접 계산한 두 목적지 합성 시험은 이 차이를 드러낸다. 조정은 모든 조건에서 초과 배송을 줄이지 않았다. 아래 §6의 결과는 엔진 실험이 아니라 명시된 장난감 모형의 결과다. 관련 문헌: https://doi.org/10.1016/j.comnet.2022.108935 ; https://arxiv.org/abs/2104.13350
5. 트럭별 랜덤 실험은 같은 물류 자원을 공유하므로 독립 단위 실험으로 보기 어렵다. 전체 판/시드 짝 비교와 복제 상태의 회차별 반사실을 우선하고, 현장 switchback의 시간 간 간섭은 별도로 다룬다. https://doi.org/10.1287/mnsc.2020.01157 ; https://doi.org/10.1287/mnsc.2022.4583

**채택 판단:** 먼저 현재 엔진의 실제 동시성·예약 가시성·재평가 순서를 확인한다. 실제로 이미 해소되어 있거나, 동일 점수에서 조정해도 중복 압력·진동을 줄이지 못하면 X024 메커니즘 또는 개선안을 기각한다. 단순 목적지 집중은 그 자체로 오류가 아니다. 현재 실제 배차 로그 및 코드의 원자성 확인: **not found**. 실제 비용·정시율 효과: **not found**.

## 1. 비교 대상과 최근 문헌 지도

### 1.1 시드 원문 확인 및 기존 일반 조사의 경계

| 시드 | 서지 및 확인 | 이번 조사에서의 사용 |
|---|---|---|
| Goren, Vargaftik, Moses | Distributed Dispatching in the Parallel Server Model, IEEE/ACM Transactions on Networking 31(4), 1521–1534, 2023(온라인 2022). https://ieeexplore.ieee.org/abstract/document/9953976 ; https://doi.org/10.1109/TNET.2022.3220931 | 출판사 초록 재확인. 정확한 공통 정보에 독립적으로 반응하면 herding/incast가 생기는 정보 역설, TWF의 동시 선택 고려. 기존 보고서의 알고리즘·실험 숫자는 반복하지 않음. |
| Vargaftik, Keslassy, Orda | LSQ: Load Balancing in Large-Scale Heterogeneous Systems With Multiple Dispatchers, IEEE/ACM Transactions on Networking 28(3), 1186–1198, 2020. https://ieeexplore.ieee.org/abstract/document/9051660 ; https://doi.org/10.1109/TNET.2020.2980061 | 출판사 초록 재확인. 국소 추정오차 기댓값 유계의 강한 안정성. 이번에는 이후 LED의 지연 최적성 보장을 분리. |
| Lipshutz | Open Problem—Load Balancing Using Delayed Information, Stochastic Systems 9(3), 305–306, 2019. https://pubsonline.informs.org/doi/10.1287/stsy.2019.0045 | 출판사 페이지 열람. 이후 2021년 추정 큐와 heavy-traffic 연구를 확인. 이 문제에 대한 모형별 진전이지 모든 형태의 분산 물류가 해결되었다는 의미는 아님. |

### 1.2 기존 보고서에 없던 주요 자료

| 연도(저널권 또는 발표) | 저자 / 발표처 | 새 관점 / 원문 URL |
|---|---|---|
| 2021 | Xingyu Zhou, Ness Shroff, Adam Wierman, Performance Evaluation, 102146 | LED: 처리량 안정성보다 강한 지연 최적성의 충분조건. https://doi.org/10.1016/j.peva.2020.102146 ; https://arxiv.org/pdf/2002.08908 |
| 2021 | Rami Atar, David Lipshutz, Mathematics of Operations Research 46(1), 268–300 | 관측된 과거 큐 대신 현재 큐 추정. https://doi.org/10.1287/moor.2020.1056 |
| 2021 | Ward Whitt, Operations Research Letters 49, 316–319 | 다수 서버 유체 극한과 선택함수의 스케일링. https://doi.org/10.1016/j.orl.2021.03.001 ; https://www.columbia.edu/~ww2040/Delayed_ORL_2021.pdf |
| 2021 | Paulo Gonçalves, Mohammad Moshtari, System Dynamics Review 37(2–3), 126–154 | beer game 패널 재분석: 재고 반응 및 수송 중 공급량 인식. https://doi.org/10.1002/sdr.1687 ; https://researchportal.tuni.fi/en/publications/the-impact-of-information-visibility-on-ordering-dynamics-in-a-su/ |
| 2021 | John Ousterhout, USENIX ATC, 99–115 | Homa/Linux: 수신자 승인으로 실제 네트워크 팬인 제어. https://www.usenix.org/conference/atc21/presentation/ousterhout |
| 2021 | Jiaoyang Li, Andrew Tinka, Scott Kiesel, Joseph W. Durham, T. K. Satish Kumar, Sven Koenig, AAAI 35(13), 11272–11281 | 창고 로봇의 rolling-horizon 충돌 해결. https://doi.org/10.1609/aaai.v35i13.17344 ; https://github.com/Jiaoyang-Li/RHCR |
| 2022 | Roberto Beraldi, Claudia Canali, Riccardo Lancellotti, Gabriele Proietti Mattia, Computer Networks 210, 108935 | 결정-실행 지연/서비스시간 비율과 랜덤 탐색의 성능 역전. https://doi.org/10.1016/j.comnet.2022.108935 ; https://raw.gpm.name/research/publications/2022BeraldiOnTheImpact.pdf |
| 2021/2022 | Philip Doldo, Jamol Pender, 공개 사전논문 및 International Journal of Bifurcation and Chaos | 주기 갱신, 선택함수, 다중서버·이탈이 진동에 주는 영향. https://arxiv.org/abs/2104.13350 ; https://arxiv.org/abs/2205.00070 ; https://arxiv.org/abs/2112.05899 |
| 2023 | Iavor Bojinov, David Simchi-Levi, Jinglong Zhao, Management Science 69(7), 3759–3777 | carryover가 존재하는 switchback 실험의 설계/추론. https://doi.org/10.1287/mnsc.2022.4583 |
| 2024 | Benny Van Houdt, Performance Evaluation 165, 102427; 선행 MASCOTS 2023 | 토큰 철회 유무에 따라 JIQ의 평균장 모형이 달라짐. https://doi.org/10.1016/j.peva.2024.102427 ; https://win.uantwerpen.be/~vanhoudt/papers/2024/JIQPEVA.pdf |
| 2024 | Peyman Ashkrof, Gonçalo H. de A. Correia, Oded Cats, Bart van Arem, Transportation Letters 16(4), 330–337 | 승차공유 운전자들의 공통 수요·가격 신호에 대한 이질적 반응. https://doi.org/10.1080/19427867.2023.2192581 |
| 2024 | ByteDance, CNCF 공개 기술 글 | Gödel: 후보 탐색과 확정 바인딩 분리, 낙관적 동시성. https://www.cncf.io/blog/2024/04/02/godel-scheduler-open-sourced-a-unified-scheduler-for-online-and-offline-workloads/ |
| 2025(온라인 2024) | David Holtz, Felipe Lobel, Ruben Lobel, Inessa Liskovich, Sinan Aral, Management Science 71(1), 390–406 | Airbnb 시장 실험의 공유 자원 간섭. https://doi.org/10.1287/mnsc.2020.01157 |
| 2025 | M. G. Konovalov, R. V. Razumchik, Informatics and Applications 19(4), 35–42 | 이동에 해당하는 첫 단계 지연과 자기 배차 이력 기반 휴리스틱. https://doi.org/10.14357/19922264250404 ; https://journals.rcsi.science/1992-2264/article/view/421793 |
| 2025 | Kubernetes 프로젝트, v1.35 기술 글 2025-12-29 | 동일 작업의 후보 평가 재사용과 gang 예약은 독립 문제. https://kubernetes.io/blog/2025/12/29/kubernetes-v1-35-introducing-workload-aware-scheduling/ |
| 2026 | Jazeem Abdul Jaleel, Mohammad Delasay, Sherwin Doroudi, Annals of Operations Research 361(2), 637–679 | 처리능력 변동에 관한 정보를 순진하게 사용하면 평균 응답시간 악화 가능. https://doi.org/10.1007/s10479-026-07217-7 ; https://researchconnect.stonybrook.edu/en/publications/scalable-load-balancing-in-interference-prone-queueing-systems/ |
| 2026 | Michael Aspinwall, Kubernetes v1.36 기술 글 2026-04-28 | 자기 기록 버전까지 캐시가 따라왔는지 확인하는 가시성 계측. https://kubernetes.io/blog/2026/04/28/kubernetes-v1-36-staleness-mitigation-for-controllers/ |
| 2026 | Karmada 프로젝트, XiShanYongYe-Chang 등, 설계안 2026-04-15 및 v1.18 릴리스 2026-06-06 | 단일 순차 스케줄러에서도 물리 상태 추정 지연으로 과잉 예약; assume-and-deduct. https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md ; https://github.com/karmada-io/karmada/blob/master/docs/CHANGELOG/CHANGELOG-1.18.md |

문헌 접근 수준: LED, Beraldi, Van Houdt는 저자 공개 PDF의 본문·정리·실험 텍스트를 열었다. 해당 PDF 화면 조회도 시도했으나 캐시 오류로 실패했다. Doldo/Pender는 arXiv 본문, Karmada는 공개 설계안/릴리스 변경 기록, Kubernetes·CNCF는 공식 기술 페이지, Airbnb/switchback은 출판사 공개 페이지를 읽었다. 기타 일부는 출판사/기관의 공개 초록과 서지 확인 수준이다(특히 2025 tandem 및 2026 interference 연구의 상세 표는 not found). IEEE 시드 본문에 대해서는 기존 보고서의 열람 기록을 참조하며 이번에는 초록 중심으로 재확인했다. 최신 연도 문헌이 존재한다고 곧바로 산업에서 검증되었다고 해석하지 않는다.

## 2. 분산 시스템의 직접적 유사 사례: 단일 스케줄러도 자신의 결정을 못 볼 수 있다

### 2.1 Karmada 2026 — 가장 직접적으로 전이할 사례

[구현] Karmada 설계안에서 스케줄러는 단일 worker가 작업을 순차 처리한다. 그러나 estimator가 이미 노드에 결합된 Pod를 기준으로 여유 용량을 계산하므로 첫 작업의 할당 직후 다음 작업을 평가하면 전 작업의 자원 소비를 누락할 수 있다. 설계안의 예시는 빈 용량 10에 10개를 할당하고, 실제 상태가 바뀌기 전에 같은 빈 용량 10을 다시 읽는 경우이다. 이것은 두 worker의 데이터 경쟁과 다른 **read-your-writes 부재**이다. 새 기능은 확정 할당을 메모리에 기록하고 다음 estimator 요청에서 이를 차감한다. v1.18에서는 alpha, 기본 비활성이고 적용할 복제 배분 전략도 제한되어 있다. 공개 문서가 밝힌 재시작 시 메모리 가정 소실 및 TTL/health 판단의 한계도 있다. https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md ; https://github.com/karmada-io/karmada/blob/master/docs/CHANGELOG/CHANGELOG-1.18.md ; https://karmada.io/blog/2026/06/06/karmada-v1.18/karmada-v1.18/

[제안] TAKT에서 equivalent 상태를 세 가지로 나누자.

| 클라우드 상태 | 물류로의 대응 | 주의 |
|---|---|---|
| binding 선택, 아직 Pod 생성 안 됨 | 운송 결정 확정, 적재 전 | 차량·화물·도크의 예약과 목적지 입고예정은 서로 다른 방향의 효과 |
| Pod가 실제 노드에 결합 | 실제 입고/하역 완료 | 예정분이 실제 재고로 이전, 총량 중복 금지 |
| estimator의 assume-and-deduct | 확정됐지만 관측에 누락된 입고량을 가상 부족에서 차감; 출고/도크 여유도 차감 | 실재고를 미리 올리지 않음 |
| health/TTL 기반 가정 철회 | 출하 취소, 적재 실패, ETA 갱신, 도착 정산 | TTL 자동 만료만으로 실물 운송의 권리를 해제해서는 안 됨 |

이 대응은 Karmada의 예약 메커니즘에서 착안한 자체 설계이며 Karmada의 용량 모델을 자동차 BOM으로 그대로 대체할 수 없다. 특히 화물은 재고를 채우는 방향이고 도크·트랙터는 자원을 소비하는 방향이다. 출처: 위 설계안 및 TAKT 프로젝트 브리프 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 2.2 Kubernetes 2026 — 스냅샷 나이 대신 버전 장벽을 계측

[구현] Kubernetes v1.36의 캐시 정합성 개선은 컨트롤러가 기록한 자원 버전보다 캐시가 뒤처진 경우 특정 컨트롤러의 재조정을 건너뛰도록 한다. 공식 문서에는 stale_sync_skips_total과 store_resource_version 등 관측 항목이 제시되어 있다. 이는 모든 경쟁을 막는 전역 트랜잭션이 아니라 자기 기록의 가시성을 개선하는 장치이다. https://kubernetes.io/blog/2026/04/28/kubernetes-v1-36-staleness-mitigation-for-controllers/

[제안] 스냅샷의 시계 나이 A=e-u와 버전 불일치를 분리한다. u는 읽은 상태가 생성된 시점, e는 점수 평가 시점(tick). 또한 c=커밋 시점, b=배차자에 공표된 시점으로 정의한다.

$$A=e-u,\quad L_{\rm publish}=b-c,\quad L_{\rm act}=\eta-c,\quad \Delta r_j=r_j^{\rm latest}-r_{mj}^{\rm read}.$$

여기서 $\eta$는 인도 완료 예정 tick, $r$은 TAKT 내부의 단조 정수 버전이라는 가정(일반적인 외부 resourceVersion 문자열을 숫자로 빼라는 뜻은 아님). 같은 tick의 차이는 event_seq로 측정한다. 차량별 물리 재고/예약/도크의 의존성 키에 대해 read-set과 write-set을 기록한다. 자기 커밋 직후 다음 점수 평가가 이를 포함하는지 검증한다.

$$\mathrm{ReadOwnWriteViolation}=\frac{\sum_{i=1}^{N}\mathbf1\{\exists j\in W_i\cap R_{i+1}:r_{i+1,j}^{read}<r_{i,j}^{commit}\}}{N_{\rm eligible}}.$$

N_eligible은 직전 자기 커밋이 다음 결정의 의존 자원에 포함되는 전이 수; 분자는 그중 위반한 전이 수. 합도 해당 전이들에 대해서만 취한다. 예약 공유가 비동기인 여러 배차자에는 같은 정의를 공통 write-set으로 확장한다. 단순히 score에 키를 읽었다는 로그만으로 충분하지 않다. 그 값이 예측 잔량이나 후보별 한계 가치 계산에 실제 사용되었는지 기록한다.

| 시계 나이 | 예약 누락 | 해석 |
|---|---|---|
| 0 | 있음 | 동일 tick/스냅샷의 동시 선택, 또는 캐시/파생상태 갱신 순서 문제 |
| 큼 | 없음 | 상태가 불변이거나 누락분을 이력으로 복원; stale이라는 이유만으로 부정확하다고 단정 불가 |
| 0 또는 큼 | 있음, 점수 순위 변화 없음 | 가시성 결함 가능하지만 이번 목적지 쏠림의 인과 증거 아님 |
| 큼 | 있음, 실제 순위 변화 | 동시성 또는 상태 나이의 영향 후보 |

이 표와 식은 자체 계측 제안. 참고 출처: 위 Kubernetes 기술 글 및 https://doi.org/10.1287/moor.2020.1056 .

### 2.3 Gödel/Kubernetes gang — 후보 계산의 병렬성과 커밋의 병렬성은 별개

[구현] ByteDance의 2024년 Gödel 공개 설명은 dispatcher, 여러 scheduler shard, binder를 분리하고 낙관적 동시성으로 filtering/scoring을 병렬화한다. Kubernetes v1.35의 별도 workload-aware scheduling 초기 구현은 gang의 최소 집합을 함께 예약하고 실패 시 해제한다. 동일 요구 조건의 후보 가능성 평가를 재사용하는 opportunistic batching과도 구별된다. https://www.cncf.io/blog/2024/04/02/godel-scheduler-open-sourced-a-unified-scheduler-for-online-and-offline-workloads/ ; https://kubernetes.io/blog/2025/12/29/kubernetes-v1-35-introducing-workload-aware-scheduling/

[제안] TAKT에서 경로 생성·정적 적재 검사는 병렬로 유지해도 된다. 가변 재고/예정량/도크/키트의 점수와 커밋은 별도의 일관된 조정 단계에 둔다. 후보의 read-set 중 한 키라도 달라졌다면 해당 점수나 feasibility를 재검증하고, 실패 시 재시도 또는 기존 대기 규칙을 적용한다. 동일한 truck type이라고 전체 후보 점수가 같지는 않다(ETA·운전 잔여시간·이미 실은 화물이 다를 수 있다는 본 연구의 모델 가정). 보완품이 함께 도착해야 하는 kit는 gang의 유사체이지만 실제 이동 중 일부 배송만 실행되고 회수할 수 없는 상태가 있으므로 all-or-nothing 물리 실행을 강제하지 않는다. 공동 계획의 성공과 물리적 완료를 구분한다.

실제 엔진이 단일 worker이고, 매 차량 평가 때 최신 확정 입고예정과 앞선 잠정 선택이 사용되며, 동일한 공유 자원에 대한 선택과 예약이 원자적으로 기록된다면 위와 같은 중복 상태 가설은 구조적으로 성립하지 않는다. 스케줄러 수 자체를 지표로 사용하지 않는다. 참고: https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md .

## 3. 대기열·클라우드 연구의 최근 진전

### 3.1 LED: 처리량 안정성과 지연 최적성은 다른 보장

[확립, 모형 한정] Zhou, Shroff, Wierman (2021, Performance Evaluation) 논문의 슬롯 기반 병렬 서버에서 배차자 m은 서버 n의 국소 큐 추정 $\hat Q_{mn}$을 관리한다. 도착률과 서버 처리능력 합 사이의 여유를 $\epsilon=\sum_n\mu_n-\lambda>0$로 두고, 업데이트 사건 $I_{mn}(t)\in\{0,1\}$을 둔다. 공개본 정리 1은 선택이 tilted이고 모든 상태에서 각 추정이 실제 값으로 갱신될 조건부 확률에 양의 하한 p가 있을 때 처리량 최적성(해당 연쇄의 양의 재귀성 및 모멘트 유계)을 보인다. 정리 2는 더 강한 $\delta$-tilted 선택과, heavy traffic의 $\epsilon$에 독립적인 양의 $\delta,p$ 하한으로 지연 최적성을 보인다. Tilted는 서비스율 가중 기준 랜덤보다 짧은 추정 큐 쪽으로 배정확률을 기울이는 논문상의 조건이다. $\delta$는 그 기울기의 강한 하한(세부 정의는 공개본 §3). https://arxiv.org/pdf/2002.08908 ; https://doi.org/10.1016/j.peva.2020.102146

$$\mathbb E[I_{mn}(t)\mid Z(t)=Z]\ge p>0.$$

$I$는 무차원 지시변수, p는 확률, Z는 실제 큐와 국소 추정을 포함한 상태. $\lambda,\mu_n,\epsilon$은 평균 작업/슬롯이다. 이 정리는 독립적 외생 도착·처리 등 저자 모형의 가정하에 성립하며, TAKT의 물리 제약이 있는 다품종 네트워크에 대한 정리는 아니다. 기존 LSQ의 유계오차 조건과도 서로 다른 충분조건이다. 동일 tick에서 서로 다른 배차자의 행동을 정확히 예측하지 못하더라도 **제어된 국소 오차가 있는 정책이 안정적이고 효과적일 수 있다**는 점을 얻는다. 모든 통신을 동기화해야 한다는 주장도, 안정적이면 OTIF가 개선된다는 주장도 성립하지 않는다. 원문: 위 LED 및 https://doi.org/10.1109/TNET.2020.2980061 .

### 3.2 Lipshutz의 열린 문제 이후 — 예측 관측값으로 선택

[확립, 모형 한정] Atar와 Lipshutz (2021, Mathematics of Operations Research)는 지연 관측 큐를 현재 큐로 추정한 뒤 join-the-shortest-estimated-queue 정책에 사용한다. heavy traffic에서 추정 큐의 상태공간 축소를 통해 확산 극한을 얻으며, 몇몇 경우 반사 항에도 지연이 있는 확률 지연 방정식이 된다. 출판사 초록 및 기관 서지에서 확인. https://pubsonline.informs.org/doi/abs/10.1287/moor.2020.1056 ; https://doi.org/10.1287/moor.2020.1056

Whitt (2021, Operations Research Letters)는 다른 논문의 유체 극한을 many-server scaling으로 해석할 때 확률적 라우팅 함수도 함께 스케일해야 함을 설명한다. 따라서 트럭 몇 대의 선택에서 얻은 감도와 다수 서버 극한의 파라미터는 같은 의미가 아니다. https://doi.org/10.1016/j.orl.2021.03.001 ; https://www.columbia.edu/~ww2040/Delayed_ORL_2021.pdf

[제안] 예측에 사용되는 물리 관측과 확정 계획의 원장을 분리한다. $j=(공장,품목)$, $h$는 예측 시한(tick), $I_j(u)$는 관측 재고(품목수량), $\widehat C_j(u,t+h)$는 중복을 제거한 누적 소비·출고 예측량, $\widehat G_j$는 운송 외 입고, $D_j^{\rm recv}(u,t+h)$는 관측 이후 이미 실입고한 수량 및 추정 대상의 예정 입고이다. 구체적으로 관측 이후 실제 인도 완료분과 아직 미인도 확정분을 서로소로 집계한다.

$$\hat Z_j(t,h)=I_j(u)+\hat G_j(u,t+h)+\hat D_j^{\rm recv}(u,t+h)-\hat C_j(u,t+h).$$

$$\hat D_j^{\rm recv}=\sum_{\ell\in{\cal A}(u,t)}q_{\ell j}+\sum_{\ell\in{\cal R}(t)}q_{\ell j}\,\mathbf1\{\eta_{\ell j}\le t+h\}.$$

$\mathcal A$는 관측 이후 현재까지 실제 인도한 출하 집합, $\mathcal R$은 현재 확정·미인도 집합, $q$는 품목 수량, $\eta$는 하역 완료 예정 tick. 이미 $I(u)$에 있는 인도분은 첫 집합에서 제외한다. $\hat G$도 관측 이후 실현 및 이후 계획을 중복 없이 포함한다. 이는 실제 관측이 완전히 멈춰 있어도 모든 실제 사건을 알 수 있다는 전제가 아니다. 원장의 가시 범위가 제한된 팔에서는 가시 범위의 사건만 사용한다. 반사실 진단에서만 전체 로그를 사용한다. 후보의 가상 입고 $P_j$는 이 둘에 별도 추가하고 물리 장부에는 쓰지 않는다.

오차량 $E_{mj}(t,h)=\hat Z_{mj}-Z_j^{\rm reference}$를 기록하고, 현재 기준 상태로 다시 점수를 평가했을 때 순위가 얼마나 바뀌는지 다음 식을 사용한다.

$$\mathrm{Regret}^{\rm info}_v=\max_{r\in F_v}V(v,r;X_{\rm current})-V(v,r_{\rm observed};X_{\rm current}).$$

$F_v$는 동일한 실제 실행 가능 후보 집합, V는 고정 점수, regret 단위는 V 단위이다. 후보가 실제로 불가능해졌으면 별도의 feasibility mismatch로 집계하고 regret 비교의 분모를 보고한다. 이는 실현 비용이 아니라 **동일 점수 기준의 상태 오차로 인한 선택 손실**이다. 점수 1위가 같을 수도 있으므로 A만 보는 것보다 직접적인 진단이다. 이 식은 추정 큐 연구에 기반한 자체 제안이며 실제 V의 Lipschitz 상수나 오차 분포는 not found. https://doi.org/10.1287/moor.2020.1056 ; https://arxiv.org/pdf/2002.08908 .

### 3.3 2022 edge computing — 중요한 것은 상대 지연

[확립, 해당 모델 결과] Beraldi 등 (2022)은 결정을 계산하고 전달/이동시켜 실행하는 시간과 서비스 시간의 비율을 schedule lag $\eta=T_A/T_C$로 정규화하고 랜덤 탐색의 신선도가 떨어질 때 단순 전달 방식에 비해 성능이 역전되는 조건을 이론과 시뮬레이션으로 연구했다. 저자 공개본 §4.4 Table 2의 임계 schedule lag 사례는 다음과 같다(원문의 수치, 작업 거부율 교차 기준, M=1; 모델 파라미터 K는 큐 용량, 행은 부하).

| 부하 | K=6 | K=8 | K=10 |
|---:|---:|---:|---:|
| 0.90 | 1.90 | 3.4 | 4.9 |
| 0.95 | 0.69 | 2.0 | 3.5 |
| 0.98 | 0.13 | 0.54 | 1.8 |

출처: https://raw.gpm.name/research/publications/2022BeraldiOnTheImpact.pdf ; https://doi.org/10.1016/j.comnet.2022.108935 . Table 2 텍스트에서 추출했으며 PDF 화면 조회는 실패했다. 이 값은 자동차 물류의 임계값이 아니다. Figure 2의 $\eta\sim1$ 직관을 범용 임계값으로 오인하면 안 된다. 부하와 용량이 달라지면 교차점도 크게 달라지고, 거부율과 응답시간의 판정도 같지 않을 수 있다.

[전이 가설/제안] TAKT에서 지연 d를 tick만으로 표현하지 말고 세 가지 무차원 비율을 동시에 산출한다.

$$\eta_{\rm decision}=A/T_{\rm change},\quad
\eta_{\rm visibility}=L_{\rm publish}/T_{\rm decision},\quad
\eta_{\rm travel}=L_{\rm act}/T_{\rm depletion}.$$

$T_{\rm change}$는 해당 품목 부족·입고예정 또는 점수 1위가 의미 있게 바뀌는 관측 시간 간격, $T_{\rm decision}$은 관련 배차 간격, $T_{\rm depletion}$은 기존 소비 예측으로 남은 재고가 소진될 때까지의 시간, 모두 tick이다. 0 또는 미정이면 NA/별도 즉시부족 그룹으로 기록한다. 세 비율의 분포를 구분해야 1틱 지연이 결정에 중요하지 않은 경우와 이미 수십 차량이 동일한 부족을 읽는 경우를 나눌 수 있다. 실제 TAKT 임계 비율 및 분포: not found. 참고: 위 Beraldi 논문.

### 3.4 2024 JIQ — 토큰의 신선도, 철회와 규모 효과

[확립/쟁점] Van Houdt (2024, Performance Evaluation) 공개본에서는 idle 서버가 dispatcher의 I-queue에 자기 식별 토큰을 둔다. 다른 dispatcher가 fallback으로 그 서버에 일을 배정하면 원래 토큰이 더는 idle을 뜻하지 않는다. 토큰을 철회하는 방식과 철회하지 않는 방식이 구별된다. 서버 n이 늘 때 dispatcher m은 고정인지 또는 $r=n/m$ 고정으로 함께 증가하는지에 따라 대규모 대기 성능 주장이 달라진다. 저자는 종전 평균장 모형이 두 변종의 동역학을 혼합함을 보이고, 철회가 있는 PH 서비스시간 모형에서 M/PH/1 응답시간과의 관계를 도출했다. 새 평균장 고정점의 대규모 정확성은 시뮬레이션이 지지한 결과이며 모든 물류의 정리는 아니다. https://win.uantwerpen.be/~vanhoudt/papers/2024/JIQPEVA.pdf ; https://doi.org/10.1016/j.peva.2024.102427

[제안] 예약 토큰을 $T=(shipmentID,p,k,q,\eta,source,tractorID,trailerID,stopID,version,status)$로 두고 동일 토큰을 여러 번 소비하지 못하게 한다. 수량 q 및 ETA는 일부 변경이 가능한 데이터이고, stop/route/도크의 권리는 원자 재조정이 필요하다. 적재·실입고·취소 때 버전이 이전보다 오래된 메시지는 무시하고, 이미 적용된 메시지는 idempotent하게 무효 처리한다. TTL은 재조사를 촉발하는 타이머로 쓰되 적재된 실물의 출고·도착 권리를 무조건 해제하지 않는다. 적용 검증: 회차 안에서의 예약 소비 뿐 아니라 이후 도착/취소/재경로에 의한 철회, 뒤늦은 이벤트 재수신을 시험한다. 참조: 위 JIQ 논문 및 Karmada 설계안 https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md .

### 3.5 최신 2025–2026: 이동 지연, 가변 처리능력

- [확립, 초록 수준] Konovalov/Razumchik (2025)는 첫 번째 무한서버 단계가 개별 고객 지연을, 두 번째가 실제 병렬 단일서버 큐를 나타내는 tandem에서 배차 결정 이력과 지연 정보를 결합한 휴리스틱을 제시하고 수치 비교를 보고한다. 물류에서는 첫 단계가 운송 중, 둘째가 도크 등과 유사하다. 하지만 첫 단계의 무한 용량, 동질적 서버 가정은 물류에서 성립하지 않을 수 있다. 세부 파라미터별 성능 수치·코드: not found. https://journals.rcsi.science/1992-2264/article/view/421793 ; https://doi.org/10.14357/19922264250404
- [확립, 초록 수준] Abdul Jaleel/Delasay/Doroudi (2026)는 VM이 빠른/느린 처리 상태를 오가는 모형에서 power-of-d 표본의 상태 정보를 활용하는 여러 정책을 연구한다. 처리능력 저하 정보의 순진한 사용이 비용을 초래할 수 있다는 결과를 보고한다. 물류에서 도크 처리속도·설비 가동 변동을 같은 재고 부족과 혼합하지 말라는 간접적 근거다. 해당 논문의 정확한 수치 비교 및 TAKT식 지연 커밋 실험: not found. https://doi.org/10.1007/s10479-026-07217-7 ; https://researchconnect.stonybrook.edu/en/publications/scalable-load-balancing-in-interference-prone-queueing-systems/

### 3.6 물리 incast — 네트워크의 수신자 제어

[구현/실험] Ousterhout (2021, USENIX ATC)의 Homa/Linux는 초기 소량 전송 이후 수신자의 승인에 따라 데이터 전송을 스케줄하는 Homa 구현이다. 저자 보고의 40노드 벤치마크에서 짧은 메시지 p99 지연이 TCP/DCTCP 대비 7–83배 낮았다. 이는 해당 네트워크 실험의 지연 비교이지 도크 효과 크기가 아니다. 소프트웨어 처리 및 코어 부하 문제가 여전히 제한 요인으로 보고되었다. https://www.usenix.org/conference/atc21/presentation/ousterhout ; https://www.usenix.org/system/files/atc21-ousterhout.pdf

[전이 가설] 목적지 공장 또는 중앙 예약자가 시간대별 수취 권리(grant)를 발급하고 이미 확정된 입고·하역 부하를 고려할 수 있다. 그러나 네트워크 메시지의 일부 전송과 자동차 화물의 재적재·회송은 물리적으로 다르다. 추가 grant 방식은 도크 슬롯·기존 출발 제한을 바꾸는 대안 팔 D_grant로 분리하고, 기본 A/B/C의 기존 feasible set에는 새 제약을 넣지 않는다. 같은 품목 목적지 선택이 많다는 논리적 incast와 실제 도크 하역량·대기열이 몰리는 물리적 incast는 서로 다른 결과 변수다. Homa 근거: 위 USENIX 자료. 자동차 도크에 Homa 승인 절차를 직접 적용한 연구: not found.

## 4. 다른 산업의 조정 방식과 전이 한계

### 4.1 공급사슬·행동경제 — supply line을 보여주고 실제 수요를 그대로 유지

[확립, 데이터 재분석] Gonçalves/Moshtari (2021)는 이전 beer game 실험 두 개의 자료를 패널로 구성해 고정효과 분석을 수행했다. 추가 공급사슬 정보가 주어졌을 때 자기 재고 변화에 과도하게 반응하는 정도가 낮아지고 이미 발주한 공급 라인에 더 주목하는 결과를 보고했다. 상류 참가자에서 더 두드러졌다. 인간 참가자의 행동 결과이며 자동 배차의 증명은 아니다. https://doi.org/10.1002/sdr.1687 ; https://researchportal.tuni.fi/en/publications/the-impact-of-information-visibility-on-ordering-dynamics-in-a-su/

[제안] 기존 비용과 외생 주문량은 그대로 두고, 추가 계측으로 파이프라인 누락 정도 및 주문/배차 증폭을 기록한다. $D_j(w)$=시간창 w의 외생 계획 소비량, $Y_j(w)$=같은 품목 목적지에 확정한 배송 수량. 단위는 동일 품목수량/시간창. $B_j=\mathrm{Var}_w(Y_j)/\mathrm{Var}_w(D_j)$를 참고 지표로 쓰되 분모 0이면 NA. 실제로 외생 수요가 상수인 경우 쏠림이 있어도 분산 비율은 계산할 수 없으므로 §5의 배정 진동 지표가 필요하다. 다품종 단순 합산은 단위가 다르면 금지하고, 품목별 분산 또는 공통 정규화된 수량을 사용한다. 이는 공급사슬의 주문 증폭 관점에서 가져온 정의이지 똑같은 bullwhip 현상이라고 선언하는 것이 아니다. 출처: 위 System Dynamics Review 논문.

### 4.2 승차공유·OR — 독립 재배치와 중앙 매칭의 차이

[확립, 조사 한정] Ashkrof, Correia, Cats, van Arem (2024, Transportation Letters)는 미국 Uber/Lyft 운전자 응답 576건의 stated-choice 조사로 가격·수요 신호와 이동거리의 영향 및 운전자별 차이를 추정했다. 높은 가격 신호는 해당 지역으로 이동할 동기를 높이며 거리가 멀면 권고에 대한 응답은 약해지는 방향이었다. 실제 동시 쏠림의 발생률을 측정한 실험으로 확대 해석하지 않는다. https://doi.org/10.1080/19427867.2023.2192581

[확립, 실제 경로 자료] Millard-Ball, Liu, Hansen, Cooper, Castiglione (2023, Transportation 50, 1959–1981; 온라인 2022)는 샌프란시스코 530만 건 trip 자료에서 유휴 검색시간을 분류했다. 짧은 trip 제외 시 재배치 63%, cruising 23%, parking 14%의 시간 분해를 보고했고 운전 의도 자체는 관측할 수 없다는 한계도 명시한다. https://doi.org/10.1007/s11116-022-10298-5

[구현] 공개 AMoD2 시뮬레이터는 순차 greedy insertion, 단일 주문 batch 매칭, 다중 주문 batch 매칭을 포함한다. 프로젝트 README에서 동일 지도·수요 입력에 여러 배정 방식을 바꾸는 예를 제공한다. https://github.com/Leot6/AMoD2

[제안] 승객 요청 1개당 1회 서비스를 할당하는 매칭의 직접 대응은 화물 수량 1개가 아니라 shipment의 예약 권리이다. TAKT는 주문의 분할 운송, 트랙터/트레일러 분리, BOM 동시성 때문에 단순 이분 그래프 매칭으로 모두 표현하기 어렵다. 그래도 동일한 후보 리스트를 고정하고 배정 단계만 바꾸는 실험 구조, 도착 예정시간을 가진 진행 중 차량 상태를 관리하는 구조는 전이한다. 실제 운전자의 전략적 가격 반응·수요 거절은 외생 수요/비용을 바꾸는 별도 문제이므로 이번 3팔에는 넣지 않는다.

### 4.3 창고 로봇·다중 에이전트 계획

[확립, 모형/실험 한정] Li 등 (2021, AAAI)의 RHCR은 장기간 계속 새 목표가 들어오는 로봇 계획을 유한 충돌 해결창을 가진 MAPF 문제로 나눈다. 시뮬레이션 창고에서 최대 1,000 agents(해당 지도 빈 셀의 38.9%)에 대한 실험을 보고했다. 공개 구현도 있다. https://doi.org/10.1609/aaai.v35i13.17344 ; https://github.com/Jiaoyang-Li/RHCR

[제안] 시간창 안의 도크/차량/화물 자원 충돌을 명시적으로 예약하고 정차점마다 재검증하는 방식으로 전이할 수 있다. MAPF의 격자에서 cell/edge 충돌이 없다고 도로의 축중, 적재 배치, 운전·휴게 규칙이 충족되는 것은 아니다. 따라서 기존 물리 실행 검사는 어느 팔에서도 제거하지 않는다. time window 밖의 충돌을 풀지 않는 RHCR의 전략은 물류에서 장거리 운송 후 법규 위반을 뒤늦게 발견하는 근거가 될 수 없으므로 기존 계획 feasibility의 검증 범위는 유지한다.

## 5. 수학적 조정: 점수 오류와 선택의 상호작용을 분리

### 5.1 잠정 예정량, 원자 갱신

[제안, 기존 보고서와 호환] 부족 $D_j(h)=[-\hat Z_j(t,h)]_+$, 후보 r의 유효한 입고 벡터 $a_{vrj}(h)=q_{vrj}\mathbf1\{\eta_{vrj}\le t+h\}$로 둔다. $[x]_+=\max(0,x)$; 모든 수량은 품목별 고유 단위, 시간은 tick이다. 현재 회차의 이미 선택된 후보의 집합 S를 사용한다.

$$P_j(h;S)=\sum_{(v,r)\in S} a_{vrj}(h),\qquad
D_j(h;S)=[-\hat Z_j(t,h)-P_j(h;S)]_+.$$

동일 점수 V를 $X\oplus S$라는 잠정 예약 포함 상태에서 평가한다. $\oplus$는 물리 입고가 아니라 예정량·출고예약·차량·도크 예약 등 점수에 영향을 미치는 기존 상태 전이의 가상 반영이다. 반사실 재평가와 실제 원장의 업데이트를 분리한다.

$$r_v^*(S)=\arg\max_{r\in F_v(S)}V(v,r;X\oplus S),\quad
S\leftarrow S\cup\{(v,r_v^*)\}.$$

$F_v(S)$는 기존 물리 규칙을 만족하는 후보 집합, 대기 후보 포함. 선택 후 실제 commit에서 최신 hard feasibility 확인, 변경이 있으면 기존 재시도 정책 적용. 동시에 후보를 만든 것과 동시에 확정한 것을 따로 기록한다. 시한을 넘긴 배송은 앞선 시한의 필요량을 해소하지 못한다. 참조: https://doi.org/10.1109/TNET.2022.3220931 ; https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md .

### 5.2 Water-filling과 OR 공동 할당 — BOM은 일반적 오목성이 없다

[제안/유도] 동일 품목의 부족량을 분할 가능한 단위로 채우는 단순화에서는 $x_j$를 예정 입고량, $d_j$를 부족량, $Q$를 총 공급량, $w_j>0$를 부족 가중치라 하여

$$\min_{0\le x_j\le d_j,\;\sum x_j\le Q}\sum_j\tfrac12 w_j(d_j-x_j)^2.$$

서로 같은 정규화 단위로 비교할 때 $w_j$의 단위는 목적함수 단위/(품목수량)$^2$이다. 내부해에서 $w_j(d_j-x_j)=\nu$, 즉 $x_j=(d_j-\nu/w_j)_+$, 상한은 $d_j$, $\nu$는 총량 조건을 만족하도록 정한다(자체 KKT 유도). 이는 가중 water-filling의 예이고 현행 비용 장부나 kit score가 아니다. 현실 차량은 정수이고 여러 품목을 싣는다. 기존 score를 고정한 A/B/C에는 이 목적을 대체 삽입하지 않는다. 물류로 전이할 개념은 공동 부족에 대한 잠정 갱신이다. 근거: TWF https://doi.org/10.1109/TNET.2022.3220931 ; 공동 배정 예시 https://github.com/Leot6/AMoD2 .

BOM 보완성 때문에 단일 후보의 가치만 합산하는 OR 모델도 틀릴 수 있다. 예를 들어 자체 합성 예에서 A 공장은 부품 a 1개와 b 1개가 있어야 kit 하나를 완성하고, 현재 둘 다 0이다. B 공장은 부품 c 한 개면 kit 하나를 완성하며 현재 0이다. 두 트럭이 각각 a와 b를 배송할 수 있고 각자 대안으로 B의 c를 배송할 수 있다고 하자. A의 완성 가치 10, B의 가치 4, 두 차량 시간과 비용은 같다는 가정. A의 단독 한계가치는 각각 0, B의 단독 가치는 4. 순차 marginal greedy는 B 1대 후 두 번째가 동점 처리에 따라 A 또는 무배정으로 갈 수 있어 총 가치 4; A의 보완품을 함께 선택한 공동 계획은 10. 동시에 같은 부족을 과대평가하는 문제와 반대로, **상호 보완 후보를 과소평가하는 문제**가 존재한다. 일반적으로 원자 갱신은 전자의 특정 가설을 차단하지만 후자를 해결하지 않는다. 이 숫자는 직접 만든 반례로 실측이 아니다. BOM 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 공동 작업 묶음 유추: https://kubernetes.io/blog/2025/12/29/kubernetes-v1-35-introducing-workload-aware-scheduling/ .

별도 대안 C_joint의 작은 검증용 정수계획: 각 차량 v 후보 r의 이진 선택 $x_{vr}$, 정차 이후 시한 h에 완료할 키트 수 $y_{ph}$, BOM 계수 $b_{pk}$=부품수량/kit.

$$\sum_r x_{vr}\le1,\qquad
b_{pk}y_{ph}\le I_{pk}+\hat G_{pk}+\hat R_{pk}+\sum_{vr}a_{vr,pk}(h)x_{vr}-\hat C_{pk}^{other}(h)$$

모든 필요 부품 k에 제약을 둔다. $y$는 정수 kit 수이고 다른 소비 $\hat C^{other}$는 같은 kit 소비와 중복하지 않는다. 단일 시한 단순 모형; 여러 시한이면 누적 완료수량의 단조성 및 재고/공정 흐름 보존을 추가한다. 출고가능량·도크·트랙터/트레일러 시간 겹침도 제한하고 후보의 각 정차점 타당성은 기존 엔진으로 검사한다. 이러한 공동 목적/제약의 추가는 V를 고정한 C와 구분한다. 단순 max weight matching이 현행 ledger와 동일하다고 주장하지 않는다. 이 수식은 보완성 확인용 자체 제안이다.

### 5.3 P2C와 정보 역설의 조합론

[자체 유도] 동일한 M개의 적격 목적지에 독립적으로 랜덤 2개(비복원)를 표본으로 뽑고, 하나의 새 임계 목적지 j*가 다른 후보보다 항상 우선이라고 가정한다. dispatcher마다 그 목적지에 배정할 확률은 $p=2/M$ (M≥2). n개의 동시 차량이 동일한 방식으로 독립 표본을 뽑는다면 $N_* \sim Binomial(n,p)$이다.

$$\mathbb E N_*=np,\quad
\Pr(N_*\ge2)=1-(1-p)^n-np(1-p)^{n-1},\quad
\mathbb E\binom{N_*}{2}=\binom{n}{2}p^2.$$

전수 탐색에서 모두 j*를 고르면 p=1이고, P2C는 우연한 동시 선택을 줄일 수 있으나 예약 충돌을 구조적으로 막지는 못한다. M=2이면 p=1로 차이가 없다. M=10,n=4이면 p=0.2, 기대 0.8대, 2대 이상 확률 0.1808이다(자체 산술). 이는 목적지 후보의 동질성과 독립 표본 가정 하의 계산이며 실제 차량별 공급 경로가 다르거나 공동 RNG를 쓰면 달라진다. 정당하게 긴급한 목적지를 후보에서 놓칠 위험도 있으므로 차량별 실제 feasible set에서만 표본을 선택하고 별도 정책 팔 D로 평가한다. P2C 문헌 연결: https://doi.org/10.1109/TNET.2022.3220931 ; edge 지연 조건 https://doi.org/10.1016/j.comnet.2022.108935 .

### 5.4 제어 관점 — 상태 변화와 반응강도, 주기 갱신

[확립, 모형 한정] Doldo/Pender의 주기 업데이트 연구(사전논문 2021, 저널 2022)는 가장 최근 갱신 시점의 큐를 보는 시스템의 진동 진폭을 고정점 식과 근사로 분석한다. 다른 2022년 논문은 선택 함수의 형태에 따라 임계 지연이 변함을 분석한다. 2021년 mean-field 사전논문은 여러 서버 및 고객 이탈과 평균장 지연을 포함하고, 그 특정 모형의 임계 지연이 큐 개수와 독립적이라는 결과를 제시한다. 반대로 주기 갱신 모델의 조건은 큐 개수에 영향을 받는다. **큐 개수에 비례하거나 1틱 이상이면 언제나 진동한다는 식의 보편 규칙은 없다.** https://arxiv.org/abs/2104.13350 ; https://arxiv.org/abs/2205.00070 ; https://arxiv.org/abs/2112.05899

[자체 유도, 국소 근사] 두 목적지의 정규화한 부족 차이를 $z_k$라 하고, 실제 배차를 통한 보정이 과거 차이에 의존한다고 단순화한다.

$$z_{k+1}=a z_k-b z_{k-d}+\xi_k.$$

k는 결정 회차(고정 간격이면 tick로 변환), d는 회차 단위 지연, a는 자연 지속성, b는 보정 감도, 둘 다 무차원, $\xi$는 외생 부족차 변동과 모델오차(정규화 부족 단위). a,b는 추정할 값이지 문헌에서 물류에 추천한 상수가 아니다. $\xi=0$에서 특성 다항식은 $r^{d+1}-a r^d+b=0$. 모든 근의 절댓값이 1 미만이면 이 선형 근사의 국소 안정. d=0이면 $|a-b|<1$, d=1이면 $r^2-ar+b=0$의 Schur 조건 $1-a+b>0,\;1+a+b>0,\;1-b>0$이다. 예를 들어 a=0.8,b=1.1이면 d=0의 근 -0.3은 안정, d=1의 복소근 모듈 $\sqrt{1.1}>1$은 불안정이다(자체 계산). 포화/정수 선택, 시간변동 경로, 실제 BOM에는 이 선형 보장이 직접 적용되지 않는다.

주기 관측은 $u(k)=m\lfloor k/m\rfloor$로 기록하고 일정 지연은 $u(k)=k-d$로 기록한다. 같은 평균 나이라도 관측의 동기성과 상관구조가 다르므로 별도 팔로 시험한다. m은 갱신 간격(회차). 무작위 교란/제동은 신선한 정보의 가치를 떨어뜨릴 수 있으므로 지연과 반응강도를 실제 추정하기 전에는 적용하지 않는다. 참고: 위 Doldo/Pender 연구; https://doi.org/10.1016/j.orl.2021.03.001 .

### 5.5 집중·중복·진동 계측의 보완

[제안] 각 회차 k에서 품목 j의 배정 수량 $Y_{kj}$, 동일 시한까지 아직 부족한 양 $D^0_{kj}$, 활성 후보 집합 $\mathcal F_k$를 사용한다.

$$E_k=\sum_j [Y_{kj}-D^0_{kj}]_+,\qquad
H_k=\sum_j (Y_{kj}/\sum_iY_{ki})^2.$$

$E$는 동일 단위 품목군에서만 합산하거나 품목별로 보고, H는 수량 비교 가능 단위 또는 차량 방문 건수로 계산한다(분모 0이면 NA). 동일 부족량을 새로 메우려는 대상에 한정하여 E를 진단하고 안전재고/다른 시한/복수 품목에 대한 정당한 선제배송은 별도 분류한다. 단순 HHI는 공급처가 하나뿐이거나 실제 부족이 집중된 경우 높아도 정상이다.

$g_k=z_{k,A}-z_{k,B}$를 두 지정 목적지의 실제 혹은 기준 예측 부족차(정규화 수량), $y_k$를 배정차라 두고 다음을 추가한다.

$$M_g=\tfrac1K\sum_k|g_k|,\quad P_g=\max_k|g_k|,\quad
TV_y=\tfrac1{K-1}\sum_{k=1}^{K-1}|y_k-y_{k-1}|.$$

$$C_\ell=\frac{\sum_{k=\ell}^{K-1}(g_k-\bar g)(g_{k-\ell}-\bar g)}{\sum_{k=0}^{K-1}(g_k-\bar g)^2}.$$

$M_g,P_g$는 부족차의 크기, TV는 배정차 변화/회차, $C_\ell$은 고정 window의 표본 자기상관(분산 0이면 NA). 양/음 부호 반전 횟수만 세면 긴 지연에서 오히려 느리게 큰 폭으로 진동하는 경우를 놓친다. y=0인 중립 회차를 어떻게 취급할지(엄격한 인접 반전과 중립 제외 반전을 별도) 고정한다. 외생 수요나 교대 주기와의 공통 주기, 도착/하역 압력, 회차 간 시차를 함께 기록한다. 참고: https://arxiv.org/abs/2104.13350 ; https://doi.org/10.1016/j.comnet.2022.108935 .

## 6. 재현 가능한 추가 계산 — 동일 회차 조정과 회차 간 지연을 분리

### 6.1 직접 계산한 합성 시험(실제 엔진 아님)

[제안/직접 계산] 두 목적지 A,B에 같은 한 품목을 보낸다. 각 회차 외생 수요 1단위씩, 트럭에 해당하는 신규 배정 기회 2개(각 1단위), 배송 완료까지 2회차, 초기 미충족 순수요 b=(2,0), 공급 무제한으로 둔다. b는 실제 재고가 아니라 부호 있는 순수요로 음수는 재고 잉여를 뜻한다. 기존 프로젝트의 트럭 풀·도크·BOM·법규는 이 축약 모형에 들어있지 않으므로 TAKT의 실제 팔로 이 숫자를 사용하지 않는다. 이 시험에서 수요와 차량 기회, 이동 지연은 모든 팔 동일이다. 관측 지연 d는 회차 수이며, 회차를 1 tick으로 정하면 0,1,2,4 tick=0,30,60,120초라는 환산이 가능하지만 실제 엔진 배차 간격은 미확인이다.

회차 t에 수요를 더하고 도착분을 차감한다. 이미 진행 중이고 t+2까지 도착하는 예약량 R을 제외하며 향후 2회차의 수요를 더해 순부족 지표 $z_j=b_j-R_j+2$를 만든다. score는 **모든 팔 동일하게 z가 큰 목적지를 우선**하고 동점은 A이다. 원자 순차 A0는 최신 상태에서 1대마다 선택 후 z를 1 감소시키며, A_d는 d만큼 오래된 물리/회차 간 예약 관측에 자기 회차의 예약만 즉시 반영하는 대조이다. stale batch B_d는 2개 배정을 같은 관측에 독립적으로 정하고, C_d는 동일 관측을 쓰지만 회차 안에 잠정량을 차감한다. 이 단일 품목 예제에서는 A_d와 C_d가 수학적으로 동일하다(다른 사건이 사이에 끼지 않음). 실제 full coordinated batch의 전역 목적함수는 도입하지 않는다.

40회차 직접 실행 결과(아래 Python 재현기와 동일 절차를 JavaScript로 실행):

| 관측 지연 d (회차) | 정책 | 1:1 배정 회차/40 | 엄격 인접 방향 반전/39 | 실제 기준 부족차 평균 절댓값(수량) | 최대 절댓값(수량) | 초과압력 합 E(수량) |
|---:|---|---:|---:|---:|---:|---:|
| 0 | A0=C0 | 39 | 0 | 0.05 | 2 | 0 |
| 0 | B0 | 0 | 38 | 1.00 | 2 | 0 |
| 1 | A1=C1 | 13 | 0 | 1.35 | 2 | 0 |
| 1 | B1 | 0 | 13 | 1.70 | 4 | 0 |
| 2 | A2=C2 | 8 | 0 | 2.40 | 4 | 0 |
| 2 | B2 | 0 | 8 | 2.60 | 6 | 0 |
| 4 | A4=C4 | 4 | 0 | 4.20 | 8 | 8 |
| 4 | B4 | 0 | 4 | 4.30 | 10 | 8 |

초과압력은 $\sum_{t,j}[Y_{tj}-[z_j(t)]_+]_+$로 정의. 완료 ETA 및 평가 horizon은 이 예에서 일치한다. 반전은 인접 $y_t y_{t-1}<0$만 센다. 따라서 A_d=C_d의 반전 0이 진동 부재를 뜻하지 않는다. 예를 들어 d=1에서 배정차 +2,0,-2가 반복되어 실제 부족차가 흔들린다. 부족차는 배정 전 최신 기준 z의 A−B. 이는 고정 초기조건·무작위성 없는 1회 합성 궤적이고 CI 또는 실제 비용은 계산하지 않았다.

재현기(표준 Python, 별도 파일을 커밋하지 않음):

    def run(mode, d, T=40, L=2):
        b = [2, 0]
        pending, hist = [], []
        split = flips = excess = 0
        total_gap = max_gap = 0
        prev = None
        trace = []
        for t in range(T):
            b = [v+1 for v in b]
            for j, eta in pending:
                if eta == t:
                    b[j] -= 1
            pending = [(j, eta) for j, eta in pending if eta > t]
            R = [sum(jj == j for jj, _ in pending) for j in range(2)]
            z = [b[j]-R[j]+L for j in range(2)]
            hist.append(z[:])
            view = hist[max(0, t-d)][:]
            y = [0, 0]
            for v in range(2):
                j = 0 if view[0] >= view[1] else 1
                y[j] += 1
                if mode != "B":
                    view[j] -= 1
            for j in range(2):
                pending.extend([(j,t+L)] * y[j])
            diff = y[0]-y[1]
            split += (diff == 0)
            flips += (prev is not None and diff*prev < 0)
            prev = diff
            gap = abs(z[0]-z[1])
            total_gap += gap
            max_gap = max(max_gap, gap)
            excess += sum(max(0,y[j]-max(z[j],0)) for j in range(2))
            trace.append((t, tuple(z), tuple(hist[max(0,t-d)]), tuple(y)))
        return split, flips, total_gap/T, max_gap, excess, trace

    for d in (0,1,2,4):
        for mode in ("A","B","C"):
            print(d, mode, run(mode,d)[:5])

**해석:** 0지연의 B에서도 회차 내 비가시성 때문에 배정 방향이 번갈아 바뀐다. d=4에서는 회차 내 조정만으로 초과압력 합이 줄지 않았다(둘 다 8). 반전 횟수가 감소하는 것만 보면 B4가 B0보다 안정적으로 보이지만 실제 부족차 크기는 증가했다. 따라서 관측 지연과 회차 내 예약 누락을 독립 인자로 시험하고, 여러 메커니즘 지표를 함께 평가해야 한다. 실제 비용, 법규, 정시율에 대한 결론은 전혀 아니다. 원문 참고: https://arxiv.org/abs/2104.13350 ; https://doi.org/10.1016/j.comnet.2022.108935 ; https://doi.org/10.1109/TNET.2022.3220931 .

### 6.2 공개 알고리즘/벤치마크/trace 자원 — 추가 목록

| 공개 자원 | 재현 가능한 것 | 직접 사용하면 안 되는 부분 | URL |
|---|---|---|---|
| LED 저자 공개본 §3–4 | 슬롯 기반 독립 도착, 국소 추정, 갱신 확률, 이질 서비스율을 이용한 합성 큐 | 독립 서버의 안정성 보장을 물류판에 이식 | https://arxiv.org/pdf/2002.08908 |
| Van Houdt 2024 공개본 §4–7 | JIQ 토큰 철회/미철회 수치 모델, Algorithm 1 및 시뮬레이션 비교. 논문 §5는 n=50,500,5000, m=n/r, 평균 서비스시간 1, 실행길이 10^7/m 시간단위, warm-up 33%를 보고. 사례 Fig.4는 λ=.8,d=2,r=5, SCV=10,f=.5(2상 hyperexponential 분포의 평균 기여 비율) | 극한의 평균 응답을 소형 트럭판의 평균 정시율로 환산 | https://win.uantwerpen.be/~vanhoudt/papers/2024/JIQPEVA.pdf |
| Beraldi 2022 공개본 | §4 모델, §5 OMNeT++ 비교, 부하·큐용량·지연 정규화 | 임계 schedule lag의 자동차 고정 임계값 채택 | https://raw.gpm.name/research/publications/2022BeraldiOnTheImpact.pdf |
| RHCR 공개 저장소 | 유한창 다중 로봇 충돌 계획, 실행 후 새 목표 반복 | 도로/법규/차량 적재 자체 모델 | https://github.com/Jiaoyang-Li/RHCR |
| AMoD2 공개 저장소 | Manhattan 지도/택시 기반 시뮬레이터, 순차 및 배치 매칭의 비교 틀 | 실제 제조 화물이나 다중 배차 스냅샷 충돌 trace | https://github.com/Leot6/AMoD2 |
| Karmada 공개 설계 및 릴리스 | 단일 worker의 중복 할당 회귀 시험의 원형, 가정 철회와 재시작 위험 | 자동차 수량·시간·BOM의 정확성 보장 | https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md ; https://github.com/karmada-io/karmada/blob/master/docs/CHANGELOG/CHANGELOG-1.18.md |
| §6.1 자체 생성기 | 2목적지, 동시 회차, 동일 점수, 명시된 지연의 결정별 trace | 실제 엔진 재현, 비용/정시율 추정 | 참고 https://doi.org/10.1016/j.comnet.2022.108935 ; 이 문서 자체 계산 |

Van Houdt 수치는 논문 텍스트에서 확인했다. 실제 원시 실행 로그나 저자 시뮬레이터 저장소: not found. Beraldi의 공개 raw multi-dispatcher trace/원시 CSV: not found. RHCR/AMoD2는 공개 README 수준 확인, 설치나 실행은 하지 않았다. 공급업체-부품공장-조립공장별로 실제 동시 후보 점수, 읽은 버전, 예약, ETA, 차량·트레일러·정차점을 함께 포함한 자동차 inbound 공개 trace: **not found**. 기존 보고서의 LSQ 공개 코드와 Google/Alibaba trace는 중복 설명하지 않는다.

## 7. 실제 엔진 반증 계획 — 간섭과 시간 지연을 별도 제어

### 7.1 통계·경제학에서 가져올 실험 단위

[확립, 해당 실험] Holtz, Lobel, Lobel, Liskovich, Aral (2025 저널권, 2024 온라인, Management Science) Airbnb 가격 meta-experiment는 개인 수준 무작위화에서 얻은 해당 수수료 변경 효과 추정치 중 적어도 20%가 간섭 편향에 기인하며 cluster randomization으로 제거됐다고 보고한다. 그 20%는 연구 대상의 추정 효과 비중이지 모든 온라인 시장 또는 물류에서 발생하는 보편적인 편향률이 아니다. https://doi.org/10.1287/mnsc.2020.01157

[확립, 설계 이론] Bojinov, Simchi-Levi, Zhao (2023, Management Science)는 처치가 이후 여러 시간 구간에도 영향을 주는 carryover 길이 가정 하에서 switchback 실험 설계와 randomization 기반/보수적 추론을 다룬다. https://doi.org/10.1287/mnsc.2022.4583

[제안] TAKT의 결과는 모든 트럭이 공유하는 공장 재고·도크·차량 대기에 의해 연결된다. 트럭별로 A/B/C를 무작위 할당하면 다른 차량의 선택을 통해 상대군이 영향을 받으므로 그 결과를 독립 표본으로 해석할 수 없다. 시뮬레이터에서는 상태 복제가 가능하다는 브리프에 근거해 동일 시드에서 판 전체를 복제하고 동일 외생 사건을 재생한다. switchback은 복제가 불가능한 현장 비교의 보조 설계일 뿐이며, 이동 중인 예약의 잔여 영향보다 짧은 스위칭은 피한다. 실제 carryover 길이와 적정 washout은 not found. 내부 브리프: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

기호로 회차 i의 잠재 결과 $Y_i(\boldsymbol a)$는 전체 배차자 처치 벡터 $\boldsymbol a$에 의존한다. 관심 효과는 개별 배차자의 독립 처치 효과가 아니라

$$\tau_{CB}=\mathbb E_s[Y_s(\mathbf C)-Y_s(\mathbf B)]$$

(동일 판 조건에서 독립 시드 s의 전체 C−전체 B 차이)이다. 전체 판 단위 짝의 분산/CI를 산출하고, 회차-level 결과는 시드 안에서 요약하거나 미리 정한 cluster bootstrap을 사용한다. 시드가 독립이라는 실험 가정과 외생 사건 stream의 동일성 확인이 필요하다. 해당 연구의 인과추론 원리를 참고한 자체 설계: 위 두 Management Science 논문.

### 7.2 비교 팔과 요인 설계

기존 일반 보고서의 A/B/C 구조는 유지하고, 2026 Karmada 사례를 반영한 단일 worker의 stale estimator 및 자체 예약 가시성을 독립 요인으로 추가한다. 아래는 제안이지 실제 엔진 결과가 아니다.

| 팔 | 물리 관측 | 회차 내 신규 예약 | 평가 및 커밋 | 역할 |
|---|---|---|---|---|
| E0 | 현행 그대로 | 현행 그대로 | 로그만 | 실제 가설의 관문 |
| A0 | 최신 | 매 선택 반영 | 기존 점수 재평가 후 원자 예약 | 정확 기준 |
| A_d | d tick 과거 | 자기 기록 및 앞선 선택 반영(정해진 overlay) | 동일 score 순차 | 물리 관측 지연만 |
| B0 | 최신 공통 상태 | 모두 평가할 때 누락 | 의도 먼저, 물리 확정은 안전하게 | age=0 동시성 양성대조 |
| B_d | d tick 과거 | 누락 | 같은 B0 실행 검증 | 결합 스트레스 |
| C_d | B_d와 동일 | 공동 P overlay | 병렬 후보 생성 뒤 동일 score 조정, 원자 검증 | 예약 공유의 효과 |
| S_stale | 단일 worker, 별도 estimator | 자기 이전 기록이 estimator에 안 보임 | 순차 결정/안전 commit | Karmada형 read-your-writes 대조 |
| S_overlay | S_stale과 같은 실제 관측 나이 | estimator에 자기 기록을 복원 | 동일 점수·동일 순서 | 가시성 복구 효과 |
| D | C_d 또는 B_d 관측에 P2C 등 다른 탐색/제어 추가 | 정의에 따름 | 별도 정책 | 대안 알고리즘, A/B/C 효과와 혼합 금지 |

비교는 한 회차 또는 체크포인트의 동일 후보 set을 먼저 재생하고, 이후 전체 판 실행으로 확장한다. 관측/점수 계산 때 stale batch가 모든 공유 자원을 오래된 상태로 보더라도 실제 차량·물리 출고·도크·운행 법규를 검증하는 commit은 최신 상태에서 수행한다. B가 실제 hard constraint를 깨는 것으로 성능 차이를 만들지 않는다. 거부/대기/재시도 규칙을 모든 팔에서 맞춘다. commit 시 전체 점수를 다시 계산하면 B의 최종 행동이 A가 될 수 있으므로 의도와 확정 양쪽을 비교한다. 물리 상황 변화가 다른 후보를 생성하게 하는 전체 판 비교에서는 후보 함수/설정 동일성을 보존하되 후보 결과가 실제로 달라지는 것은 허용하고 기록한다.

제안 지연 인자: 관측 지연 d∈{0,1,2,4,8} tick, 공표 지연 l∈{0,1,2,4} tick, 활성 차량 수 B∈{1,2,4,실제 수}, 주기 갱신 m∈{1,2,4,8} tick. 실제 이동시간은 변경하지 않는다. 이 값은 30초 단위의 스트레스 설계이며 문헌에서 차량 물류 임계값으로 검증한 값이 아니다. 전체 격자를 바로 실행하지 않고 E0→B=1 음성대조→B0의 동일 rev 양성대조→B/C 지연 차이→자기 쓰기 overlay→확증 다판 순으로 한다. 고정 d와 주기 m은 다른 인자다. 계산 wall-clock 및 메시지 비용은 별도 지표로 기록하고 기존 truck cost를 인위적으로 바꾸지 않는다. 근거: https://doi.org/10.1016/j.comnet.2022.108935 ; https://arxiv.org/abs/2104.13350 ; https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md .

### 7.3 물리적 타당성 — 예약과 실현의 분리, 정차점 회귀 시험

프로젝트 조건은 1 tick=30초, EU-LEIPZIG 24,780 tick(약 8.6일), 작지 및 BOM, 운전·휴게 규칙, 수량 단위 재고, 기존 장부 및 CRN 짝 비교이다. 내부 설명은 잠정이며 실제 엔진의 모든 구현이 확인된 것은 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[제안] 아래의 케이스는 수량별 재고를 로트별 재고로 바꾸는 요청이 아니다. 출하와 예약에는 거래 ID를 두고, 실입고 후 재고는 기존 집계 방식을 사용한다.

$$L_{v,k,s}=L_{v,k,s-1}+P_{v,k,s}^{pickup}-D_{v,k,s}^{delivery},\quad L_{v,k,s}\ge0.$$

L은 정차 직후 차량 적재 품목 수량, P와 D는 해당 정차의 집하·인도 수량. 적재 중량은 각 품목 단위 질량과 L의 곱을 합산한 kg, 부피는 각 품목 단위 부피와 L의 곱을 합한 m³이며, 기존 적재 및 축중 검사에 넘긴다. 트랙터와 트레일러의 ID 및 각각의 가용/결합 구간, 적재 화물이 남아 있는 트레일러 상태, 집하가 인도보다 앞서야 하는 조건, 창고/도크 시간, 운전·휴게 조건을 기존 validator에 따라 매 정차 재검사한다. 기존 제약에 구체적으로 어떤 축중/법규가 구현되어 있는지는 not found. 이를 임의로 새 법규 숫자로 대체하지 않는다.

| 합성 회귀 케이스 | 기대하는 결과 |
|---|---|
| 두 차량의 동일 부족 참조, 물리 화물은 충분 | 중복 의도/확정 압력만 감지, 불법 적재는 발생시키지 않음 |
| 동일 트레일러 또는 트랙터를 겹치는 시한에 예약 | 실제 두 번째 commit 거절 또는 재평가, 중복 권리 없음 |
| 다른 트레일러로 교환, 이전 트레일러에 화물 잔존 | 화물은 적재된 자산에 남고 새 트랙터 가용성과 혼동하지 않음 |
| 중간 정차에서 인도 후 새 화물 집하 | 각 stop 후 적재/시한/운전 잔여시간 검사, 재계획 시 ETA 갱신 |
| 이전 예약 메시지 재수신, 철회 메시지 지연 | 이벤트 재적용 방지; 실제 미인도 확정량과 추정량의 차이 기록 |
| 공동 부족 10 중 10단위가 이미 확정, 아직 적재 전 | 다음 평가에서 확정 예정분 반영; 물리 실재고는 아직 증가하지 않음 |
| 같은 목적지에 서로 다른 kit 보완품 인도 | 필요하면 정당한 집중으로 판정, 단순 HHI로 억제 금지 |
| ETA가 임계 시한을 지나도록 지연 | 이전 시한의 부족량을 미리 해소 처리하지 않음 |

이 회귀 케이스는 RHCR의 시간 자원 충돌과 Karmada/JIQ의 예약 유추를 조합한 제안이며 외부 검증된 트레일러 벤치마크가 아니다. https://doi.org/10.1609/aaai.v35i13.17344 ; https://doi.org/10.1016/j.peva.2024.102427 ; https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md .

### 7.4 기존 평가 장부 불변 및 사전 등록

비용 $J=J_{idle}+J_{late}+J_{truck}+J_{inventory}+J_{other}$, 기존 정지 틱 조건 및 비용/틱, 작지 닫힐 때의 $J_{late}=\sum_{o\ closed}q_o r_o[C_o-d_o]_+$를 바꾸지 않는다. q_o는 작지 수량, r_o는 비용/(수량·tick), C_o는 종료 tick, d_o는 납기 tick. 현재 정의의 OTIF는 런 안에 납기가 속한 작지 중 납기 내 종료한 비율이다. 실제 기간 경계와 작지 완료 조건은 기존 엔진 코드가 우선한다. 분모 0은 NA. 런 종료 미완료 작지의 현재 지각 비용 누락 의심은 알고 있지만 X024의 평가 장부를 수정하지 않고, 미완료·이미 늦은 미완료 작지 수 및 누적 지각량만 별도 보고한다. 출처: 내부 브리프 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

CRN은 동일 외생 도착, 생산 수요, 도로·고장·교대 사건을 사건 ID 기반 별도 스트림에서 일치시키고 정책 난수는 분리한다(제안). 모든 팔에서 법규 위반 및 새 blocked 작지 없음이라는 기존 계약을 적용한다. 실제 승인된 비용 비열등 한계, OTIF margin, 엔진 PRNG 분리 구현: not found. 임의 숫자로 바꾸지 않는다.

시드 s마다 $\Delta J_s=100(J_{C,s}-J_{B,s})/J_{B,s}$ (분모 양수) 및 $\Delta OTIF_s=100(OTIF_{C,s}-OTIF_{B,s})$ %p, $\Delta E_s$와 $\Delta M_{g,s}$를 산출한다. 분석 단위는 시드 짝이다. $\bar\Delta\pm t_{n-1,0.975}s_\Delta/\sqrt n$를 독립 짝 차이의 통상적 t 구간으로 사용하고, 작은 표본의 분포와 비정규성에 대해 사전 지정한 seed-level 재표집 분석을 보조로 쓴다. n은 시드 짝 수; s_Δ는 표본 표준편차. 여러 d를 탐색 후 발견된 효과를 같은 자료로 확증하지 말고, 사전 지정한 주 대조와 별도 확인 시드 사용을 고려한다. 실험 단위 선택의 근거: https://doi.org/10.1287/mnsc.2020.01157 ; https://doi.org/10.1287/mnsc.2022.4583 ; 프로젝트 내부 기준 위 URL.

### 7.5 명시적 반증 조건

| 결과 | 판정 |
|---|---|
| E0에서 배차자 수가 1이고 자기 쓰기 및 공유 예정량을 매 결정마다 일관되게 읽고 있음 | 이번 상태 비가시성 가설 반증. 분산 조정 불필요 |
| E0에서 stale age만 크고 유효 부족/순위/예약 변화 없음 | age 자체를 원인으로 삼는 가설 반증 |
| 같은 rev에서 독립 후보가 있어도 실제 의도/확정의 중복 압력이 없음 | 해당 조건의 쏠림 가설 기각 |
| stale 의도는 중복되지만 최신 commit이 완전히 차단 | 실제 물리 incast 가설 기각; 계산 재시도 문제만 따로 검토 |
| 인위적인 B에서만 압력이 발생, E0는 정상 | 예방 회귀 시험의 성공이지 현행 엔진 결함 발견 아님 |
| B_d 대비 C_d에서 실제 중복/진동이 줄지 않음 | 조정 개선 가설 기각 또는 검정력 부족으로 보류; 강제 채택 금지 |
| C_d에서 회차 내부 중복 감소, 장기 진동·정시율 개선 없음 | 회차 간 stale 정보, 여행 지연, BOM 등 다른 가설 분리 |
| HHI가 줄어들었으나 부족량, 정지, 지각, OTIF, 기존 비용계약이 악화 | 정책 채택 기각; 정당한 집중을 깨뜨린 가능성 |
| C_joint만 성능 개선 | 보완 후보 공동 최적화라는 별도 메커니즘, X024 동시성 해결로 혼동 금지 |

이는 반증 가능한 자체 판정 계약이다. 근거가 되는 조건부 메커니즘: https://doi.org/10.1109/TNET.2022.3220931 ; https://doi.org/10.1287/moor.2020.1056 ; https://doi.org/10.1016/j.comnet.2022.108935 ; https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md .

## 8. 적용 범위와 미확인 사항

- not found: TAKT의 실제 배차 함수 실행 경계, 같은 tick에서의 후보 집합·버전 로그, 읽기 이후 커밋의 원자성, 실제 조정 모드 실험 결과.
- not found: 자동차 제조 inbound에서 임계 부품의 중복 부족 점수를 직접 계측한 공개 다중 배차 원시 자료(의도/확정/실물 인도 및 tractor/trailer 구분 포함).
- not found: 해당 판의 갱신 지연, 의도 동기성, 실제 도크 압력의 분포 및 이들 사이의 인과 효과 크기.
- not found: 차량 물류의 보편적 임계 지연, P2C의 최적 d, 가중 water-filling의 최적 가중치, 관측 stale의 보편 허용 상한. 문헌마다 조건이 다르고 차량의 BOM/정수/시간창/법규 제약이 다르다.
- not found: LED/JIQ/edge 최신 자료에서 TAKT에 바로 연결되는 완전한 원시 멀티 dispatcher trace와 차량 비용 효과. 공개 논문과 알고리즘을 이용해 합성 재현 가능하다는 것과 데이터가 공개됐다는 것은 별개다.
- not found: 2026 Karmada의 assume-and-deduct를 자동차 inbound에 사용한 산업 실측 및 보편 효과. v1.18 당시 alpha임을 명시했고, 최신 릴리스의 모든 기능 상태를 전수 조사하지 않았다.
- 일부 원문 접근 실패: ScienceDirect와 Wiley 등의 본문 접근 오류, PDF screenshot 캐시 오류. 핵심 LED/JIQ/edge는 저자 공개 텍스트를 사용했고, Atar·행동경제·2025 tandem·2026 interference는 공개 초록/기관 서지 수준의 결과만 사용했다. 실제 엔진 코드나 해당 외부 저장소는 실행하지 않았다.
- 자체 선택: 비교 팔 S_stale/S_overlay, §6 합성 모형의 값, 상대 지연 비율, 반응강도 국소 모형, 추가 P2C·BOM 반례, 트랜잭션 버전 계측과 철회 케이스. 모두 연구 제안/예제이며 승인된 엔진 규격이 아니다. §6만 별도 축약 모형을 직접 계산했고 실제 판 실험은 하지 않았다. 기존 장부, 외생 수요, 법규는 바꾸지 않았으며 해당 비교의 실제 성능은 미판정이다.

## 9. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 우선 | 이번에 추가 또는 변경할 것 | 근거 URL(전체) |
|---|---|---|
| P0 | 여러 worker 여부와 별도로 단일 배차자의 자기 예약이 추정기에 보이는지 시험 | https://github.com/karmada-io/karmada/blob/master/docs/proposals/scheduling/estimator-reservation/README.md ; https://github.com/karmada-io/karmada/blob/master/docs/CHANGELOG/CHANGELOG-1.18.md |
| P0 | 스냅샷 시계 나이+자기 기록 버전/누락된 read-set을 별도로 계측 | https://kubernetes.io/blog/2026/04/28/kubernetes-v1-36-staleness-mitigation-for-controllers/ |
| P0 | 예약의 유효기간·철회·실입고·뒤늦은 메시지에 대한 수량 보존 회귀 시험 | https://doi.org/10.1016/j.peva.2024.102427 ; https://win.uantwerpen.be/~vanhoudt/papers/2024/JIQPEVA.pdf |
| P1 | 물리 관측 d와 회차 내 P를 분리, 현재 상태 예측 및 점수 순위 손실 계측 | https://doi.org/10.1287/moor.2020.1056 ; https://doi.org/10.1016/j.peva.2020.102146 |
| P1 | 틱뿐 아니라 결정/실행 지연 대 상태 변화·소진시간의 비율 보고 | https://doi.org/10.1016/j.comnet.2022.108935 ; https://raw.gpm.name/research/publications/2022BeraldiOnTheImpact.pdf |
| P1 | 주기 갱신과 고정 지연을 분리하고 반전 수만 아닌 진폭·자기상관·부족차 측정 | https://arxiv.org/abs/2104.13350 ; https://arxiv.org/abs/2205.00070 ; https://doi.org/10.1016/j.orl.2021.03.001 |
| P1 | 공급 중인 물량을 예측에 반영, 실제 수요는 고정, 주문/배차 증폭은 보조 지표 | https://doi.org/10.1002/sdr.1687 |
| P1 | 트럭 단위가 아니라 판·시드 짝을 인과 실험 단위로, 현장 적용 시 carryover 검토 | https://doi.org/10.1287/mnsc.2020.01157 ; https://doi.org/10.1287/mnsc.2022.4583 |
| P1 | 정차점별 물리/법규 검증은 기존 그대로, 시간 자원 충돌과 예약 해제의 새 fixture 추가 | https://doi.org/10.1609/aaai.v35i13.17344 ; https://github.com/Jiaoyang-Li/RHCR ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| P2 | 후보 계산 병렬화와 공동 확정 분리; kit 공동 최적화는 별도 대안 | https://www.cncf.io/blog/2024/04/02/godel-scheduler-open-sourced-a-unified-scheduler-for-online-and-offline-workloads/ ; https://kubernetes.io/blog/2025/12/29/kubernetes-v1-35-introducing-workload-aware-scheduling/ |
| P2 | P2C/도크 grant는 보조 정책 팔, 기존 점수의 상태 가시성 인과효과와 혼합 금지 | https://doi.org/10.1109/TNET.2022.3220931 ; https://www.usenix.org/conference/atc21/presentation/ousterhout |
| P2 | 새로운 공개 회귀 벤치마크(토큰 철회, 순차/배치 매칭, 2목적지 지연 생성기) | https://win.uantwerpen.be/~vanhoudt/papers/2024/JIQPEVA.pdf ; https://github.com/Leot6/AMoD2 ; https://doi.org/10.1016/j.comnet.2022.108935 |

**최종 판단:** 동시 배차의 집중은 가능한 가설이다. 최신 분야 사례는 스레드 수가 하나여도 예약과 물리 상태 추정의 지연이 분리되면 문제가 발생할 수 있음을 보여준다. 그러나 실제 TAKT에서는 먼저 현재 점수의 예정량 read-set과 예약 전이를 증명해야 한다. 정보가 더 정확하면 무조건 좋은 것도, 덜 정확하면 무조건 분산되어 좋은 것도 아니다. 동시 회차 조정과 회차 간 상태 신선도는 서로 다른 문제이다. E0에서 가설이 반증되거나 C가 B보다 중복·진동을 줄이지 못하면 해당 개선을 채택하지 않는다. 장부와 외생 조건은 그대로 두고 검증한다.
