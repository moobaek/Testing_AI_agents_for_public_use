---
id: X004-webgpt-adjacent
question_id: X004
domain: dispatch-loading
source: webgpt-adjacent
title: 트럭 가용시간의 파편화 비용
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #4 — 가용 트럭이 적다는 진단과 별개로 남은 운행시간·위치·적재능력이 잘게 쪼개져 실제 투어를 만들지 못하는 문제를 찾아야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X004 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X004 연구보고서 — 단편화 기울기를 이동하는 재사용 자원의 기회 보존으로 확장하기

조사일: 2026-11-28. 조사 범위: 이웃 분야·최근 동향(2021~2026년 중심). 일반 채팅에서 직접 웹 검색, 공개 원문·출판사 초록·공식 데이터 명세·저자 아티팩트 확인. Deep Research 미사용.

## 0. 핵심 판정: GPU의 빈 칸을 모으는 문제와 트럭의 빈 시간을 남기는 문제는 같지 않다

**조건부 연구 채택. 단순 이용률보다 좋은 진단량을 얻을 가능성이 있지만, 최소 단편화가 최적 배차라는 결론은 내릴 수 없다.**

이 시각에서 총론에 추가할 것은 세 가지다.

1. **단편의 길이뿐 아니라 시공간 정렬을 측정한다.** 광통신망에서는 경로를 구성하는 모든 링크에 연속적으로 정렬된 스펙트럼이 없으면 총 유휴 대역폭이 충분해도 연결을 수락할 수 없다. 2025년 FARASP는 경로별 정렬과 점유 종료시각을 함께 고려한다. 자동차 물류에서도 견인차, 운전자, 트레일러, 도크의 가용 창이 각각 충분해도 연결 장소와 시각이 맞지 않으면 운송할 수 없다. 단, 광통신의 같은 주파수 정렬을 트럭의 동일 시각 정렬로 그대로 바꾸면 안 된다. 실제 이동시간만큼 시간축을 이동하고 정차마다 상태를 전이시켜야 한다. 근거: Barbhuiya 등(2025), Computer Networks, https://doi.org/10.1016/j.comnet.2025.111386 ; Liu 등(2022), Optical Switching and Networking, https://doi.org/10.1016/j.osn.2022.100673 .
2. **무조건 집약하지 않는다.** Soeffker·Ulmer·Mattfeld(2024, OR Spectrum)의 동적 택배 서비스 연구에서는 오히려 차량 간 초기 작업량을 균형 있게 배분하여 지역별 후속 요청을 수용할 유연성을 확보하는 것이 유리했다. 실험의 평균 목표값 개선은 10.75%였다. FGD의 빈 GPU 통합 직관과 반대 방향의 결과를 설명할 수 있는 독립적인 반례다. 근거: https://link.springer.com/article/10.1007/s00291-024-00747-1 .
3. **단편화의 목적은 낮은 F 자체가 아니라 동일 자원으로 실현한 서비스다.** 2021년 공개, 2023년 온라인 출판된 재사용 자원 온라인 매칭 연구는 배정 후 자원의 반환을 모델링하고, 단순 greedy보다 나은 시간적 동점 선택의 성능 경계를 보인다. 그러나 차량의 위치 및 법정 상태가 변하는 본 문제까지 해당 이론이 보장하지는 않는다. 2026년 승차공유 연구는 미래 수요 대비의 강도를 시점에 따라 바꾸는 접근을 제시한다. 근거: Delong 등, https://doi.org/10.1287/moor.2022.0242 ; Wang & Fielbaum(2026), https://doi.org/10.1016/j.trc.2026.105898 .

[확립] 위 논문에 명시된 모형의 정의, 이론 정리, 해당 조건에서의 보고 결과. [통상 모델링 관행] 현재 결정과 미래 상태를 구분하고, 가용 자원의 정체성을 유지하며, 비교 정책의 외생 입력을 고정하는 설계. [가설/논쟁] X004의 F, 창 정렬 지표, 희소성 점수 중 무엇이 생산 서비스 개선을 예측하는가; 집약과 분산 중 어느 쪽이 어떤 판에서 적절한가. [not found] 자동차 인바운드의 실제 운영 또는 이 게임에서 FGD 이식의 효과를 고정 fleet·고정 장부·짝지은 시드로 실증한 독립 자료.

**권장 변경:** 기존 총론의 F를 폐기하거나 장부에 단편화 비용을 더하지 않는다. F의 경쟁 지표로 (i) 시간축을 정렬한 실제 완결 가능 출발 집합, (ii) 수요별 중복 없는 서비스 가능성, (iii) 순차적 귀환 후의 조건부 기회 가치, (iv) 지역별 희소성을 추가하고, 우선 계측과 동점 해소에서 검증한다.

## 1. 기존 연구와의 경계, 가정, 검증한 자료의 수준

기존 파일을 GitHub 플러그인으로 직접 읽었다. 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X004/webgpt.md ; 읽은 blob SHA: d79c813c6e306774ecaa759bb774de9424c439bb. 기존 총론에는 Weng 등의 GPU 원 수식, EU 법정 운전시간, 축하중과 3D 적재, PDPTW, 트레일러 동기화, GPU 공개 데이터, 통제 사례 C01~C12, 공통난수 및 장부 보존이 있다. 이 문서는 해당 내용을 다시 전개하지 않고 이웃 분야에서 얻은 **추가 검증량·반례·정책 가설**을 다룬다. 사용자가 명시한 GPU 원 논문과 아티팩트만 필수 기준으로 재확인한다.

대상은 부품·공장·허브가 연결된 지역 물류 이산 사건 시뮬레이터다. 내부 프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28)의 30초/틱, Leipzig 24,780틱, 기존 배차·법규·정시율·비용 모델을 전제로 한다. 내부 문서의 외부 공개 URL: not found. 이 수치는 산업 통계가 아니다. 실제 엔진 코드와 운영 데이터에 대한 이번 작업의 독립 검증: not found.

- 견인차·운전자·트레일러·화물·정차의 ID는 서로 분리한다. 운송 규칙에 없는 환적, 교환, 화물 분할, 강제복귀 폐지는 새 정책에 몰래 도입하지 않는다.
- 후보 생성, 현재 서비스의 종류와 수량, 외부 작지, 교통 외생 변동, 초기 자원, 운전자 휴식, 비용 단가, 도크 정책, 난수 매핑을 대조팔과 실험팔 사이에서 동결한다. 관측되지 않은 미래 실제 작지를 평가 시점에 읽지 않는다.
- 작지 납기가 기존 엔진에서 소프트 비용이면 그대로 유지한다. 도크의 하드 정차창 및 법정 시간과 작지 납기를 구별한다.
- 본문에서 계산한 합성 예제의 수치와 파라미터는 연구 설계값이며 출판 논문의 결과나 실제 판 측정치가 아니다.

### 1.1 추가 출처의 지도

| ID | 저자·연도·발행처 | 관점 및 확인 수준 / URL |
|---|---|---|
| A1 | Andres Fielbaum, Maximilian Kronmueller, Javier Alonso-Mora, 2022(온라인 2021-09-17), Transportation 49, 1921–1962 | 승차공유 미래 수요 보상 및 가상 요청. 공개 본문·결과 확인. https://link.springer.com/article/10.1007/s11116-021-10232-1 |
| A2 | Ninja Soeffker, Marlin W. Ulmer, Dirk C. Mattfeld, 2024, OR Spectrum 46, 331–373 | 택배 동적 요청, 균형과 효율, 후결정 상태가치. 공개 본문 §3–6, 부록 표 확인. https://link.springer.com/article/10.1007/s00291-024-00747-1 |
| A3 | Steven Delong, Alireza Farhadi, Rad Niazadeh, Balasubramanian Sivan, Rajan Udwani, 2024, Mathematics of Operations Research 49(3), 1825–1854(온라인 2023-10-13, preprint 2021) | 재사용 자원 온라인 매칭. 출판사 초록과 공개 저자 원고의 요약 확인. https://doi.org/10.1287/moor.2022.0242 ; https://arxiv.org/abs/2110.07084 |
| A4 | Vineet Goyal, Garud Iyengar, Rajan Udwani, 2025, Operations Research 73(4), 1897–1915 | 확률적 점유시간과 대용량 재사용 자원, 최적 경쟁비. 출판사 원문 페이지 및 저자 원고 요약 확인. https://doi.org/10.1287/opre.2021.0695 ; https://arxiv.org/abs/2002.02430 |
| A5 | Huanlin Liu, Jie Ren, Yong Chen, Junling Hu, Chang Tang, Mingming Tang, 2022, Optical Switching and Networking 45, 100673 | 광망 스펙트럼 연속·연결 경로 정렬, 분할 기술. 출판사 색인 초록/본문 발췌; 직접 본문 재열기 403. https://doi.org/10.1016/j.osn.2022.100673 |
| A6 | Dilwar Hussain Barbhuiya, Sanjib K. Deka, Nityananda Sarma, Bijoy Chand Chatterjee, 2025, Computer Networks 269, 111386 | FARASP, spectrum alignment ratio와 종료시각. 출판사 초록/연구 결과 확인, 전체 본문 재열기 403. https://doi.org/10.1016/j.comnet.2025.111386 |
| A7 | Jan Evler, Martin Lindner, Hartmut Fricke, Michael Schultz, 2022(온라인 2021), Computers & Operations Research 138, 105602 | 항공기·지상조업 결합 회복, 저자 소속 대학의 공개 원문 초록 및 출판사 서지. https://doi.org/10.1016/j.cor.2021.105602 ; https://fis.tu-dresden.de/portal/de/publications/integration-of-turnaround-and-aircraft-recovery-to-mitigate-delay-propagation-in-airline-networks%28e70dde49-2311-43b1-b51c-0274e3b4719c%29.html |
| A8 | Marco Zambianco, Lorenzo Fasol, Roberto Doriguzzi-Corin, 2025-11-24, arXiv:2511.18906 v1 | MIG 유효 배치와 MFI, 공개 preprint §III–VI 및 알고리즘 2. 심사 완료 판본 not found. https://arxiv.org/abs/2511.18906 ; https://arxiv.org/html/2511.18906v1 |
| A9 | Hsu-Tzu Ting, Jerry Chou, Ming-Hung Chen, I-Hsin Chung, 2025-12-18, arXiv:2512.16099 v1 | MIG 조건부 균형·재구성·작업 종료 후 이동. 공개 preprint §IV–V. 심사 완료 판본 not found. https://arxiv.org/abs/2512.16099 ; https://arxiv.org/html/2512.16099v1 |
| A10 | Haijie Wu, Xinhua Wang, Xiaoxuan Luo, Wangbo Shen, Weiwei Lin, 2025, IEEE TPDS 36(12), 2789–2800 | MCG-Sched, 다중 클러스터 균형과 단편화. 출판사 색인 초록·저자 정보 확인, 직접 본문 재열기 오류. https://doi.org/10.1109/TPDS.2025.3626153 ; https://ieeexplore.ieee.org/document/11218789/ |
| A11 | Varun Ramesh, Jiayu Chang, Hyeonggyu Kim, Stefan Gabriel Ene, 2026 겨울학기, Stanford 공개 수업 프로젝트 보고서 | Gavel–FGD 통합과 노드 토폴로지 다양성. PDF 텍스트 확인; 페이지 이미지 재열기 캐시 실패. 동료심사 논문 아님. https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf |
| A12 | Xinyu Wang, Andres Fielbaum, 2026-11, Transportation Research Part C 192, 105898 | GNN+TD3로 anticipatory weight 조절. 출판사 색인 본문 §3–5 및 결과 확인; DOI 직접 재열기 실패. https://doi.org/10.1016/j.trc.2026.105898 ; https://www.sciencedirect.com/science/article/pii/S0968090X26003840 |
| A13 | EURO Meets NeurIPS 2022 Vehicle Routing Competition, ORTEC 및 대회 조직위, 2022 | 정적·동적 VRPTW controller, 기준 solver, OptiML 아티팩트. 공개 README 확인. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/N-Wouda/Euro-NeurIPS-2022 |
| A14 | New York City Taxi and Limousine Commission, 공개 Trip Record Data 및 NYC Open Data | 이동 수요의 공개 이벤트 자료/시간 필드. 자료 명세 확인, 행 단위 원본 다운로드 미수행. https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://data.cityofnewyork.us/Transportation/2024-High-Volume-FHV-Trip-Data/bqxa-629f |
| A15 | Qizhen Weng, Lingyun Yang, Yinghao Yu, Wei Wang, Xiaochuan Tang, Guodong Yang, Liping Zhang, 2023, USENIX ATC, 995–1008 | 필수 기준 문헌. 원문 §3–7 및 pp.1003–1004 그림/수식 이미지 확인. https://www.usenix.org/conference/atc23/presentation/weng ; https://www.usenix.org/system/files/atc23-weng.pdf |
| A16 | Alibaba, 2023, GPU-sharing trace; HKUST ADSL, Kubernetes Scheduler Simulator | 필수 기준 데이터 및 scheduler README. https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator |
| A17 | Yannick Oskar Scherr, Margaretha Gansterer, Richard F. Hartl, 2024, European Journal of Operational Research 314(2), 612–629 | 수거/배송, 운송사 협업, 예약 초과 수락. 출판사 초록 확인. https://doi.org/10.1016/j.ejor.2023.10.014 |
| A18 | Fabian Akkerman, Martijn Mes, Willem van Jaarsveld, 2025, Computers & Industrial Engineering 200, 110747 | 동적 차량 경로의 RL 설계 비교. 출판사 색인 초록 확인. https://doi.org/10.1016/j.cie.2024.110747 |

문헌별 결과는 보고된 실험 범위에 한정한다. 2026년 A11은 수업 프로젝트이며 A8/A9는 확인한 판본이 preprint다. A5/A6/A10/A12/A17/A18에서 확보하지 못한 전체 수식·세부 실험 표의 내용은 추정하지 않는다. 아티팩트의 소스 빌드·실행은 이번 조사의 범위 밖이다. 최근 동향의 전수 systematic review가 아니므로 '최초'나 '최신 최선'을 단정하지 않는다.

## 2. 2021~2026년 인접 분야에서 무엇이 달라졌는가

### 2.1 2021~2022: 승차공유 — 움직이는 자원에서 빈 차량만 봐서는 안 된다

Fielbaum, Kronmueller, Alonso-Mora(2022, Transportation)의 승차공유 연구는 현재 승객을 태운 차량의 미래 경로에도 수요 대비 보상을 넣는 접근과 가까운 미래의 가상 요청을 섞는 접근을 비교했다. Manhattan 실데이터 기반 실험에서 보상 방식은 거절률을 기준의 약 0.9배로 낮췄고, 가상 요청 방식은 승객 이동시간을 약 20% 줄였지만 거절은 증가했다. 두 방식의 차량 이동시간은 약 10% 증가했다(출판사 공개 초록 및 본문). 출처: https://link.springer.com/article/10.1007/s11116-021-10232-1 .

이 수치의 분모는 각각 기존 거절률, 기존 이용자 이동시간, 기존 차량 이동시간이다. 10% 거절률 상대 감소는 거절률 10퍼센트포인트 감소가 아니다. 본 판의 OTIF 개선율이나 비용 절감률로 바꿀 수 없다. 서로 다른 보상·가상 요청 방법이므로 세 수치를 한 정책의 동시 성과로 읽지도 않는다.

X004로 옮길 수 있는 원리: 기존 투어를 수행 중인 차량에 잔여 적재공간과 합법적 추가 정차가 있으면 그것도 미래 기회다. idle tractor만 세는 총론의 1차 F는 계산이 쉽지만 별도의 insertion F가 필요한 이유다. 특히 마지막 배송 후 차량이 어디에 있게 되는지가 중요하다. 옮길 수 없는 원리: 승차공유의 좌석 수를 부품의 kg, m³, 불가분 팔레트, 축하중, LIFO 접근 가능성으로 동일시하는 것; 고객 거절을 자동차 공장의 작지 삭제로 바꾸는 것; 승객 이동시간을 정지·지각·운송 장부 대신 쓰는 것.

### 2.2 2022: 항공 — 회복 여유는 이동체 외부의 지원 자원에 의존한다

Evler, Lindner, Fricke, Schultz(2022)는 항공기 회복 일정과 지상조업 자원제약 일정을 통합했다. Frankfurt 중심의 17개 항공기 운항 순환 사례에서 약 30분 지연 상황은 일부 지상조업 회복 수단으로 해결 가능했으며, 저자들은 해당 사례의 기존 항공기 회복 모델 대비 49% 총비용 절감, 더 큰 지연 시나리오에서 결합 전략으로 적어도 21% 추가 비용 절감을 보고했다. 출처: https://doi.org/10.1016/j.cor.2021.105602 ; https://fis.tu-dresden.de/portal/de/publications/integration-of-turnaround-and-aircraft-recovery-to-mitigate-delay-propagation-in-airline-networks%28e70dde49-2311-43b1-b51c-0274e3b4719c%29.html .

정확한 각 시나리오별 원시 비용, 분산, 운영 현장 A/B: not found(확보한 초록 범위). 해당 수치는 지연 회복 최적화 사례의 비용 결과이며 트럭 단편화 절감율이 아니다.

전이: 트럭과 트레일러가 있어도 도크·결합 작업자·취급 시간·후속 공장 연결이 맞지 않을 수 있다. 출발과 최종 도착 사이의 모든 연결 여유를 관리해야 한다. 항공에서처럼 병목 도크의 작은 변동이 차량의 후속 예약을 망칠 수 있다는 것은 본 판에서 검증할 가설이다. 적용할 수 없는 회복 수단은 자동 취소, 승객 재예약에 해당하는 작지 삭제, 승인되지 않은 트레일러 교환, 법정 휴식을 취급 작업으로 처리하는 것 등이다. 새로운 회복 레버는 별도 팔에서만 허용한다.

### 2.3 2024: 택배 — 패킹의 반대인 차량 간 여유의 분산도 가치가 있다

Soeffker, Ulmer, Mattfeld(2024)의 연구는 사전에 알려진 배송·서비스와 운영 중 도착하는 신규 요청을 결합한다. 사전 요청은 반드시 서비스하고, 신규 요청은 수락/거절하며 수락 후에는 지켜야 한다. 운전·서비스 시간은 결정론적이고 서비스 권역 및 기간 내 차량의 복귀를 가정한다. 동적 요청의 발생 시공간 분포 및 수락 가치가 주어진 문제다. 출처: https://link.springer.com/article/10.1007/s00291-024-00747-1 (§3, §5).

| 보고값 | 정확한 비교의 의미 | 근거 |
|---|---|---|
| 평균 +10.75%, 개별 비교 +3.32%~+22.73% | 제안 ASSP의 초기 균형 routing factor m=1 대 m=0의 목표값 개선; 동적 요청 비율과 특징 조합에 걸친 결과 | 같은 논문 §5.3, 부록 Table 11 https://link.springer.com/article/10.1007/s00291-024-00747-1 |
| 평균 +5.71% | 제안 VFA에서 가장 좋은 특징 선택과 가장 나쁜 선택 간 평균 개선 | §6 https://link.springer.com/article/10.1007/s00291-024-00747-1 |
| 평균 +21.70% | 제안 상태공간 분할 접근과 단순 분할 비교 | §6 https://link.springer.com/article/10.1007/s00291-024-00747-1 |
| 동적 요청 비율 0.5, 0.75, 0.9 | 해당 논문의 실험 변수; 동적 요청 건수/전체 요청 건수 | §5.1 https://link.springer.com/article/10.1007/s00291-024-00747-1 |

목표값은 논문상의 서비스 보상이며 현재 물류 장부 비용이나 OTIF가 아니다. 가동률을 낮추거나 특정 여유시간을 남기는 것이 보편적으로 10.75% 이득이라는 뜻이 아니다. 단순 상태 분할의 가치근사 성능이 myopic보다 나쁜 사례도 보고하므로, ML을 붙이면 항상 개선된다는 해석은 반대 증거를 무시한다. 해당 데이터는 저자 요청으로 제공된다고 명시한다. 무조건 다운로드 가능한 원시 인스턴스와 독립 실행 코드: not found. 출처: https://link.springer.com/article/10.1007/s00291-024-00747-1 (§5–6, Data availability).

**왜 GPU FGD와 다르게 보이는가?** (이하 X004 유도.) 고정 노드에서는 같은 종류의 자원을 모아서 큰 요청을 받아낼 수 있다. 반면 트럭의 유휴시간은 공간에 묶인다. 거점 A에 120분이 있어도 거점 B의 30분 내 집하를 수행하지 못할 수 있다. 따라서 수요가 A,B로 분산되면 두 지역에 각각 60분을 남기는 선택이 더 가치 있다. 반대로 모든 수요가 A의 연속 90분을 필요로 하면 60+60은 불리하다. **집약·분산 중 하나를 미리 우선하지 말고, 수요 유형과 경로 도달성의 상호작용을 계측해야 한다.**

### 2.4 경제학·OR: 이동 자원은 반환되지만 초기 상태로 돌아오지 않는다

Delong 등(2024, MOR, 온라인 2023)은 매칭한 자원이 정해진 기간 d 동안 사용 불가능하고 이후 재매칭 가능한 모델을 연구했다. 경쟁비는 온라인 알고리즘의 기대 보상과 전체 요청열을 아는 오프라인 최적 보상 사이의 최악 경우 비율이다. 간단히

$$
\mathrm{CR}(\pi)=\inf_{\omega:\mathrm{OPT}(\omega)>0}
\frac{\mathbb{E}_{\pi}[R(\pi,\omega)]}{\mathrm{OPT}(\omega)}.
$$

여기서 요청열 \omega, 정책 \pi, 보상 R, 오프라인 최적 OPT는 해당 논문 모델의 가중 또는 비가중 매칭 보상 단위로 동일하다. greedy의 정확한 경쟁비 0.5, 일정 주기로 자원 순위를 재추출하는 알고리즘의 0.589, 상관된 무작위 동점 선택을 이용한 다른 알고리즘의 0.505가 보고된 이론 결과다. 출처: https://doi.org/10.1287/moor.2022.0242 ; https://arxiv.org/abs/2110.07084 .

Goyal, Iyengar, Udwani(2025, Operations Research)는 자원별 사용시간이 알려진 분포에서 독립 추출되고 각 자원 종류의 시작 용량이 큰 조건에서 최적 점근 경쟁비 1−1/e(약 0.632)를 얻는다. 출처: https://doi.org/10.1287/opre.2021.0695 ; https://arxiv.org/abs/2002.02430 .

| 성립하는 것 | X004에서 깨지는 것 |
|---|---|
| 자원마다 고유 ID, 점유 후 반환, 다음 요청 도착 | 견인차는 반환될 때 다른 위치에 있고 운전시간·운전자 상태·결합 관계가 바뀜 |
| 일정 또는 자원별 독립 확률 점유시간 | 공통 교통/도크 혼잡, 화물 순서, 기존 투어와 결합된 점유시간 |
| 요청별 독립 보상 | 조립이 여러 품목을 동시에 필요로 하므로 한 건 보상과 실제 작지 완결의 관계가 비가산적일 수 있음 |
| 매칭의 수락·거절 선택 | 외부 작지는 정책에 따라 사라지지 않음; 미배정 상태와 종료 미완료가 남음 |
| 많은 교환가능 복제 자원에서의 점근 결과 | 개별 트레일러/운전자/견인차와 지역별 차량의 유효 공급은 매우 작을 수 있음 |

왼쪽 열 근거는 위 두 논문이며 오른쪽 열은 본 게임의 전이 평가다. **0.589 또는 0.632를 TAKT의 성능 보장으로 채택할 수 없다.** 이론이 알려주는 것은 재사용성 자체가 단순 패킹과 다른 정책 설계를 요구한다는 점이다. 후보 동점이 매번 같은 자원을 소모시키는 편향을 검사하고, 기존 결정 규칙과 무작위 동점 대조군을 구분할 근거도 된다. 무작위 실험의 정책 난수는 외부 수요 난수와 분리한다.

추가로 Scherr, Gansterer, Hartl(2024, EJOR)의 동적 수거·배송과 운송사 협업 연구는 요청 수락 시 지역 및 각 운송사의 거점을 고려하는 정책, 협업·overbooking의 조건부 효과를 다룬다. 출처: https://doi.org/10.1016/j.ejor.2023.10.014 . 본 판에 확률적 취소나 협력 운송사가 실제로 없다면 예약 초과 수락은 이식하지 않는다. 해당 연구의 공개 전체 수식·현장 효과: not found(초록 범위).

### 2.5 2025: 광통신 — 총 유휴량과 경로 전체에서 정렬된 유휴량을 분리한다

탄력 광망(elastic optical networks, EON)에서는 하나의 연결이 통과하는 링크에서 공통 주파수 슬롯을 확보하고, 필요한 슬롯이 인접하며, 기존 연결과 중복되지 않아야 하는 기본 RSA 문제가 있다. Liu 등(2022)은 스펙트럼 slicer로 인접 제약을 완화하는 별도 장비 설계를 연구했다. 출처: https://doi.org/10.1016/j.osn.2022.100673 .

Barbhuiya 등(2025)의 FARASP는 정렬 지표 SAR와 예상 연결 종료시각을 사용해 경로와 슬롯을 선택한다. 논문 초록에서 요청 차단률 1% 조건의 수용 가능 트래픽이 FMM-RMSA 기준보다 Euro-28, NSFNET, NKN에서 각각 최대 44.5%, 45.3%, 47.1% 많았다고 보고한다. 출처: https://doi.org/10.1016/j.comnet.2025.111386 . 각 네트워크의 부하 단위, 정확한 SAR 공식과 모든 실험 설정은 이번 열람 범위에서 not found. 44.5%를 트럭 서비스 증가율로 바꾸거나 자체 정의 지표를 논문의 SAR 원식이라고 부르지 않는다.

기본 정렬 조건을 설명하는 본 보고서의 단순 이진식(논문 SAR 공식의 인용 아님):

$$
b_P(k)=\prod_{e\in P}b_e(k),\qquad
\mathrm{fit}(P,d)=\mathbf1\left[\exists k:\prod_{j=0}^{d-1}b_P(k+j)=1\right].
$$

P는 경로 링크 집합, k는 슬롯 인덱스, b_e(k)는 링크 e의 슬롯 k가 자유이면 1, 아니면 0, d는 필요한 연속 슬롯 개수다. fit은 0/1이다. 이 식은 각 링크의 자유 슬롯 수 합계가 아니라 겹치는 연속 슬롯을 검사한다. EON의 연속/인접/비중복 제약 자체의 근거는 https://doi.org/10.1016/j.osn.2022.100673 .

트럭의 대응 개념은 **동일 슬롯**이 아니라 **이동·취급 시간을 이동시켜 정렬한 예약 사슬**이다. §4에서 이를 직접 유도한다. 주파수 변환이나 spectrum slicing은 화물 분할/환적/트레일러 교환의 비유일 뿐 물리·법규가 허용하는 기능이 존재하는지부터 확인해야 한다. 허용하지 않는 엔진에서 분할을 켜서 단편화 감소를 얻는 것은 공정한 정책 비교가 아니다.

### 2.6 2025~2026: GPU 자체도 단편화 단독에서 유효 배치·재구성·균형으로 확대

| 연구 | 실제 공개 결과와 조건 | 전이 가능/불가능 |
|---|---|---|
| Zambianco, Fasol, Doriguzzi-Corin (2025), arXiv v1 | MIG 유효 배치 위치별 dry-run 후 최소 단편화 증가(MFI). 100 A100 GPU Monte Carlo, 균일·소형/대형 편향·이봉 요청 분포. 높은 부하에서 평균 약 10% 많은 작업 수락, GPU 사용 수는 유사. https://arxiv.org/html/2511.18906v1 | 같은 장비라도 고정 배치 프로파일이 다르면 가능성이 달라지는 점은 트레일러 호환·공간 배치와 유사. 100 GPU, 합성 점유시간 및 작업 수락 결과를 트럭에 외삽 금지. |
| Ting, Chou, Chen, Chung (2025), arXiv v1 | 조건부 부하 균형, 동적 MIG partitioning, 작업 종료 시 migration의 결합. 기준은 first-fit, 동적 분할/이동 비활성. Fig.10의 저자 정의 makespan(대기+실행 시간) 상대 개선 13~35%. https://arxiv.org/html/2512.16099v1 | 정차 후 상태 변화에도 F를 다시 검사할 이유. 하지만 새 GPU에 복제한 뒤 기존 작업을 종료하는 migration은 실물 화물의 무중단·무비용 복제/이동이 아니다. |
| Wu, Wang, Luo, Shen, Lin (2025), IEEE TPDS | 다중 클러스터의 단편화와 균형, 대기 요청의 우선순위 결합. 초록은 미할당 GPU 최대 1.45배 감소 및 작업 대기시간 40% 초과 감소라고 표현. https://doi.org/10.1109/TPDS.2025.3626153 | 지역 단위 부하 불균형을 별도 계측할 근거. 1.45배의 정확한 원시 분모/비교 설정 not found. 이를 45% 감소로 해석하지 않는다. 우선순위 변경은 핵심 동점 실험과 분리. |
| Ramesh, Chang, Kim, Ene (2026), Stanford 수업 보고서 | Gavel의 정책층과 FGD의 위치 배치층을 분리. 혼합 노드 크기에서 단편화율 30~40% 감소, 균일 노드에서는 측정 가능한 이득이 없다고 보고. https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf | 이질성 자체보다 장비 배치 토폴로지가 중요할 가능성. 동료심사 미확인 및 수업 실험이므로 탐색 가설만, 보편 정리로 채택 금지. |

A8/A9/A11의 동료심사 완료 여부 및 이번 작업에서의 실행 재현: not found. A10은 출판사 초록 확인으로 제한된다.

여기서 도출할 실험 가설은 트레일러 종류가 다양하다는 사실 자체보다, 견인차-트레일러-도크-화물의 **호환 그래프 및 지역별 정렬의 다양성**이 F의 추가 가치에 더 직접적일 수 있다는 것이다. 이를 증명한 자동차 OEM 논문: not found.

### 2.7 2026: 제어와 ML — 미래 대비의 강도도 운전 조건과 남은 기간에 따라 달라질 수 있다

Wang & Fielbaum(2026, Transportation Research Part C)은 승차공유의 미래 대비 파라미터 θ를 고정하지 않고 GNN과 actor-critic(TD3)으로 변경한다. 출판사에서 확인한 §3–5에 따르면 현재 수요/공급 상태, 고수요 지역으로 향하는 경로의 장기 보상 및 지연된 보상을 이용한다. Manhattan 및 Utrecht 데이터 기반 실험에서 고정 θ/θ=0보다 거절률 및 이용자 비용을 개선했다고 보고하며, 초기에 미래 위치를 준비하고 뒤에는 현재 서비스를 우선하는 패턴을 관찰했다. 저자는 1~2천 차량 범위와 확률 이동시간에서 재학습 없는 전이도 보고한다. 출처: https://doi.org/10.1016/j.trc.2026.105898 ; https://www.sciencedirect.com/science/article/pii/S0968090X26003840 . 데이터는 요청 시 제공된다고 명시되어 있다. 공개 학습 가중치·완전한 재현 코드 및 이번 열람 범위에서 확정 가능한 정확한 개선율: not found.

Akkerman, Mes, van Jaarsveld(2025)는 동적 차량 경로에서 가치 기반과 정책 기반 RL 및 선형/신경망 모형의 여러 설계 선택을 비교한다. 출처: https://doi.org/10.1016/j.cie.2024.110747 . 특정 모델이 X004에서 우월하다는 근거: not found.

본 판에 전이할 수 있는 원리: 초기·말기, 수요 밀도, 남은 합법 운전시간, 지역별 수요 차이, 도크의 점유 등 조건에 따라 미래 창의 한계가치를 평가해야 한다. 이식을 바로 RL 학습으로 시작하지 않는다. 제어·통계적 기초 진단과 작은 오라클의 예측력을 먼저 입증한 뒤, 고정 horizon이나 고정 가중치의 오차가 확인되면 별도 적응형 레버를 비교한다. 현 장부에 없는 보상을 실제 회계 비용으로 바꾸지 않는다.

## 3. GPU 기준 실험 재확인: 무엇을 이식하고 무엇을 이식하지 않는가

Weng 등(2023, USENIX ATC), pp. 1003–1004, 알고리즘 1, Fig. 9, §6.1–6.2를 공식 PDF에서 읽고 페이지 이미지로 재확인했다. 출처: https://www.usenix.org/system/files/atc23-weng.pdf ; https://www.usenix.org/conference/atc23/presentation/weng .

| 기준 결과 | 단위·분모·해석 |
|---|---|
| 기존 패킹 정책 대비 미할당 GPU 33~49% 상대 감소 | 기준 정책의 미할당 GPU 수가 분모 |
| 150~290개 GPU 추가 배정 | 동일 약 6,200 GPU 에뮬레이션 클러스터; 물리 GPU 증가가 아님 |
| GPU 배정률 20% 부근에서 점유 노드 55~70% 감소 | 각 비교 정책의 점유 노드 수가 분모; '덜 사용된 노드'가 항시 유리하다는 뜻 아님 |
| 누적 도착 GPU 요구량/총 용량 90%에서 단편화율 24~44% 상대 감소 | 기준 단편화율이 분모이며 단편화율 자체는 파편 GPU/미할당 GPU |
| Monte Carlo workload inflation, 반복 10회 | 트레이스 작업을 복원추출해 누적 요구량이 총 GPU 용량에 도달할 때의 미할당량 등을 평가 |
| 실험 환경 | 실제 생산 트레이스를 쓰는 에뮬레이션, 대형 실클러스터 무작위 현장 A/B 아님 |

모든 행의 출처: https://www.usenix.org/system/files/atc23-weng.pdf . 저자가 이용한 GPU 공유 배정 모델과 점유율을 실제 운송 완료 또는 GPU 연산 가동률로 오인하지 않는다.

GPU의 통계적 단편화 원리만 압축해 쓰면, GPU g의 잔여 비율 r_g [GPU 환산], 수요 유형 m의 확률 p_m, 해당 유형이 사용할 수 없는 잔여부분 f_g(m) [GPU 환산]에 대해

$$
F_G(s)=\sum_m p_m\sum_g f_g(m;s),\qquad
\Delta F_G(a)=F_G(s^a)-F_G(s).
$$

GPU 여러 장을 통합하지 못하는 장치 경계 및 CPU/GPU 호환성까지 포함한 정확한 분류는 원 논문 식(1)~(6) 및 기존 총론 §2를 참조한다. 이 표현은 그 통계적 기대값 구조만을 정리한 것이며, 단편화를 최소화하는 점수의 gradient는 실제로 이산 유한 차분이다. 출처: https://www.usenix.org/system/files/atc23-weng.pdf .

다음은 이웃 분야를 기준으로 다시 한 한계 점검이다.

| 원 가정/지표 | 모바일 불가분 자원에서의 한계 | 확인 실험 |
|---|---|---|
| 순간적 배정 및 장치 간 호환 | 경로는 시작·끝 위치 및 이후 예약 연결을 변화시킴 | 같은 용량, 서로 다른 마지막 정차 위치 |
| 다음 요청 분포로 현재 잔여 평가 | 도착과 종료, 법적 휴식, 적재/하역이 상태를 계속 바꿈 | 같은 초기 F, 다른 반환 위치·시각 |
| 패킹해 빈 노드를 보존 | 차량의 특정 거점 과집중으로 다른 거점 접근성 감소 가능 | 집약/분산의 우열이 바뀌는 수요 통제 |
| GPU 일부 공유 | 견인차·운전자는 동시간 두 투어 불가; 화물에 불가분 단위 존재 | 분할이 필요한 경우 불가능 판정 |
| 할당 가능한 장치/노드 | 도크와 트레일러 및 화물 접근성이 독립 자원, 공동 충돌 | 개별 후보 모두 가능, 동시 서비스 일부 불가능 |
| 초기 또는 한 시점 단편화 | 휴식·하역에 따른 회복, 혼잡 및 미래 수요의 불확실성 | 정차·예약 종료마다 다시 계산 |
| 미할당 GPU 상대 감소 | 정시율·정지 비용·지각 비용의 인과 개선 보장 없음 | 동일 fleet·동일 장부의 짝지은 비교 |

근거: A15의 GPU 배정 모형, A1/A2의 이동체와 잔여 기회, A3/A4의 재사용성, A6의 정렬, A7의 지원자원 제약. https://www.usenix.org/system/files/atc23-weng.pdf ; https://link.springer.com/article/10.1007/s11116-021-10232-1 ; https://link.springer.com/article/10.1007/s00291-024-00747-1 ; https://doi.org/10.1287/moor.2022.0242 ; https://doi.org/10.1016/j.comnet.2025.111386 ; https://doi.org/10.1016/j.cor.2021.105602 . 우열에 관한 오른쪽 열은 신규 실험 제안이다.

## 4. 인접 분야 기반의 신규 수식: 창 길이, 정렬, 희소성, 귀환 가치

이 절의 물류 수식은 본 보고서의 제안이며 외부 논문의 원식이나 실측 모델로 제시하지 않는다. 각 수식의 설계 근거를 표기한다.

### 4.1 시간창은 하나의 숫자가 아니라 실행 가능한 상태 경로

의사결정 시각 t [틱], 평가 종료 T=min(t+H,H_run), H는 사전 고정 look-ahead [틱], H_run은 판 종료 틱이다. \mathcal M_t는 시각 t까지 알려진 미서비스 원 요청 ID 집합(현재 비교 중인 동일 요청은 제외), \mathcal A(s)는 기존 엔진의 하드 제약을 만족하는 현재 행동 집합이다. 후보 투어 ID의 개수로 수요 가중치를 부풀리지 않는다.

정차 j 직전 상태를 z_j^−, 이후를 z_j^+라 두고, 상태를 다음과 같이 표현한다.

$$
z=(u,x_v,x_h,d,v,h,L_h,q_h,\ell_d,B,\mathcal R).
$$

u는 시각[틱], x_v,x_h는 견인차/트레일러 위치[노드 또는 좌표], d,v,h는 운전자/견인차/트레일러 ID, L_h는 적재 화물 ID 및 위치 집합, q_h는 잔여 질량·부피·슬롯의 벡터[kg,m^3,개], \ell_d는 기존 법정 운전/휴식 상태, B는 확정 예약 및 약속, \mathcal R은 도크·재고 등 공유 자원 원장이다. 견인차 단독과 적재 가능한 차량을 혼동하지 않는다.

정차 j까지의 이동 및 대기·휴식 활동 a_j의 결과를 \mathcal T, 취급 작업의 결과를 \mathcal U로 나타낸다.

$$
z_j^-=\mathcal T(z_{j-1}^+,a_j),\qquad
z_j^+=\mathcal U(z_j^-,\mathrm{unload}_j,\mathrm{pickup}_j,\mathrm{couple}_j).
$$

$$
\mathrm{valid}(\pi,z_0)=
\prod_{j=1}^{n(\pi)}\mathbf1[
g_{\mathrm{law}}(z_j^-,z_j^+)
\land g_{\mathrm{load}}(z_j^-)
\land g_{\mathrm{load}}(z_j^+)
\land g_{\mathrm{dock}}(z_j^-,z_j^+)
\land g_{\mathrm{link}}(z_j^-,z_j^+)
\land g_{\mathrm{commit}}(z_j^-,z_j^+)] .
$$

g는 각각 전 구간 법규 전이, 적재량·형상·접근·축하중, 예약 및 도크, 자산 연결·위치·시간, 수거→배송 선후와 기존 확정 약속을 검증하는 불리언이다. g_law는 정차 시점 숫자만 아니라 정차 사이의 활동 전체를 검증해야 한다. 기존 엔진에 없는 측정값은 unknown으로 분리하고, 도달성 평가가 그 사실을 임의로 feasible로 판정하지 않는다.

이것은 기존 총론의 세부 제약을 교체하는 것이 아니라 각 정차에서 재검사할 상태 전이 계약이다. 기존 물리·법규 모델 근거: Krebs 등(2021), OR Spectrum https://link.springer.com/article/10.1007/s00291-021-00645-w ; EU 운전/휴식 규정 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; 동기화 Drexl(2012), Transportation Science https://doi.org/10.1287/trsc.1110.0400 . 인접 분야에서 이 상태 전이의 필요성을 강화하는 근거: https://doi.org/10.1016/j.cor.2021.105602 ; https://arxiv.org/html/2512.16099v1 . 국가별 법규 구현의 실제 완전성: not found.

### 4.2 점유·비가용·유휴·단편을 분리

[t,T)에서 각 견인차의 동일 틱을 한 번만 센다. 기존 약속을 보존한 최대 자유 구간 w=[a_w,b_w) [틱]의 길이 c_w=b_w−a_w. U(s)=Σ_w c_w [견인차·틱]. 총 가용 예정시간에서 명시적 정비 및 확정 휴식 등은 별도 비가용, 이미 예약된 이동·적하역·대기·의무 회송은 점유다. 자유시간은 곧 합법 운전시간이라는 뜻이 아니다. 각 후보의 실제 휴식 및 귀환 조건은 valid를 통해 검증한다. 고정 시간 구간의 단순 가동률은

$$
\mathrm{util}_{time}=\frac{\sum_v \mathrm{occupiedTicks}_v}{N_v(T-t)}.
$$

분자는 견인차·틱, N_v는 보유 견인차 수(관측 기간 중 고정), 분모는 명목 전체 견인차·틱. 정비 제외 가용시간 이용률을 별도로 보고한다면 분모를 명시하고 섞지 않는다.

수요가 하나도 알려지지 않으면 유휴라는 사실만 알 수 있다. 그 시간의 미래 가치는 불명이며 절대 파편이라고 판정하지 않는다. 후보가 존재하고 모든 허용 가능한 출발·투어가 불가능함을 확인한 자유창만 현재 후보 기준의 절대 파편이다. unknown을 불가능으로 바꾸지 않는다. 또한 적재 중인 투어의 kg·틱 여유와 견인차 자유시간은 서로 다른 단위로 별도 기록한다.

### 4.3 정렬된 출발 앵커 집합: 광망에서 가져올 핵심

특정 고정 순서 투어 m에 대해 출발틱 k부터 자산 a를 점유하는 상대 오프셋 집합 O_{am}(k) [틱]를 정의한다. \mathcal E_{am}은 a의 위치·호환·법정 상태를 포함한 허용 자원-시간 상태 집합이다. 간단한 결정론적 후보의 필요조건은

$$
I_{wm}^{align}(k)=
\mathbf1[k\in w]\prod_{a\in A_m}
\prod_{\delta\in O_{am}(k)}
\mathbf1[(k+\delta,x_{am}(k,\delta),\sigma_{am}(k,\delta))\in\mathcal E_{am}].
$$

A_m은 해당 후보의 자원 ID 집합(견인차, 운전자, 트레일러, 도크 등), x는 위치, σ는 상태 정보, \delta는 출발 대비 오프셋이다. 이동시간이 시각에 따라 달라지면 O도 k의 함수이다. 도크 용량이 1보다 크면 개별 슬롯을 예약하거나 실제 누적 용량을 검사한다. 독립적 마스크만으로 동시 배정의 충돌이나 상태 전이 전체를 보장하지 못하므로 최종 valid 검증을 별도로 수행한다.

수거와 배송이 다른 시각에 이루어지는 트럭에서는 \delta가 서로 다르다. 모든 자원을 같은 시각에 요구하지 않는다. 중간 휴식과 교환도 실제 허용 시각으로 넣는다. 이 식의 발상은 A5/A6의 경로 연속/정렬이지만 광망에서는 x, σ와 같은 이동체 상태 전이가 없다. https://doi.org/10.1016/j.osn.2022.100673 ; https://doi.org/10.1016/j.comnet.2025.111386 .

이제 정확한 출발 집합:

$$
K_{wm}(s)=\{k\in\mathbb Z\cap[a_w,b_w):\exists \pi\text{ beginning at }k,\;
\pi\text{ serves }m,\;\mathrm{valid}(\pi,z)=1,\;\pi\text{ preserves }B\}.
$$

\pi는 실제 자산 연결 및 정차 순서를 가진 완결 추가 투어다. 첫 구현은 하나의 자유창 안에 추가 동력이 모두 들어가는 후보에 한정한다. 여러 창과 휴식을 거치는 합법 경로는 독립 시간확장 오라클에서 비교하여 coverage 오차를 기록한다. K는 출발 앵커를 고유 틱으로 세며, 동일 출발틱에 여러 배치 방법이 있어도 한 번이다. 가능 후보 탐색 실패로 K를 정확히 알 수 없으면 unknown 범위를 기록한다.

$$
I_{wm}(s)=\mathbf1[|K_{wm}(s)|>0],\qquad
p_m=\frac{\alpha_m}{\sum_{r\in\mathcal M_t}\alpha_r}.
$$

\alpha_m은 건수(1차는 요청당 1), 또는 별도 실험에서 동결한 빈도·물량 가중치. 무차원 확률 p_m의 합은 1. \mathcal M_t 또는 분모가 0이면 지표 NA.

총론과 호환되는 기본 F:

$$
F_0(s)=\sum_w c_w\sum_m p_m(1-I_{wm}),\quad
F_{\rm abs}(s)=\sum_wc_w\mathbf1[\forall m:I_{wm}=0],\quad
\phi_0(s)=F_0(s)/U(s).
$$

F_0,F_abs는 견인차·틱, φ_0는 자유시간 대비 비율. U=0이면 F=0, φ=NA. F_abs≤F_0≤U. 여기서 하나의 후보가 창의 일부만 사용 가능해도 I=1이 되는 점이 새로운 비교 지표가 필요한 이유다.

**새 진단 F_start:** 출발을 할 수 있는 앵커의 폭을 측정한다.

$$
F_{\rm start}(s)=\sum_w\sum_m p_m[c_w-|K_{wm}(s)|].
$$

단위는 견인차·출발앵커(틱 격자로 세므로 수치상 견인차·틱과 같은 차수지만 의미는 다름). U를 분모로 하면 임의 출발 앵커와 수요 표본의 불일치 비율이다. F_start≥F_0. 60분 창에 60분 투어가 딱 맞으면 출발틱 하나만 가능하지만 그 창은 충분히 쓸 수 있다. 따라서 F_start를 물리적으로 버린 시간이라고 해석하거나 F_0 대신 무조건 최소화하지 않는다. 임박성·시작시간 여유 측정용이다.

경계효과를 분리하려면 M_{wm}(s)을 기존 확정 창 길이·서비스 길이만 고려한 가상 가능한 출발 틱의 수, 실제 K를 반드시 포함하는 상계로 정의하고

$$
G_{\rm align}(s)=\sum_{w,m}p_m[M_{wm}(s)-|K_{wm}(s)|],
\qquad
\psi=\frac{G_{\rm align}}{\sum_{w,m}p_m M_{wm}}.
$$

M은 낙관적인 출발 가능성(예: 이동·적재 등 제한 일부 제거, 최소 소요틱만 적용)이며 같은 t,T와 후보 규격을 사용한다. G_align은 추가 제약에 의한 앵커 상실, ψ는 낙관적 앵커 대비 비율이다. 분모 0이면 NA. 창 자체가 짧아 M=0인 경우는 정렬 손실이 아니라 길이 부족으로 별도 기록한다. M이 실제 K의 상계가 아닌 구현은 오류다.

이 세 수치는 서로 다른 질문에 답한다.

| 지표 | 질문 |
|---|---|
| F_0, φ_0 | 현재 분포에서 전혀 맞지 않는 창의 기대 양/비율 |
| F_start | 언제 출발할 수 있는가, 출발 유연성은 어느 정도인가 |
| G_align, ψ | 단순 길이/소요시간에 더해 위치·법규·결합·도크가 앵커를 얼마나 제거하는가 |
| U, utilization | 단순 자유시간 및 점유율 |

광망 정렬의 연구 근거 https://doi.org/10.1016/j.comnet.2025.111386 ; 원 FGD의 통계적 가중 https://www.usenix.org/system/files/atc23-weng.pdf ; 택배의 시간 여유 분포 https://link.springer.com/article/10.1007/s00291-024-00747-1 . F_start/G_align의 자동차 적용 성능은 not found.

### 4.4 희소성: 같은 F라도 동시 서비스는 다를 수 있다

B_{vm}=1 if 견인차 v에 요청 m을 완결하는 한 개 이상의 feasible 창/투어가 존재한다고 정의한다. v별 합계나 투어 후보 수를 사용하지 않고 서로 다른 자산 ID를 센다.

$$
k_m=\sum_v B_{vm},\quad
R_0(s)=\sum_m p_m\mathbf1[k_m=0],\quad
R_1(s)=\sum_m p_m\mathbf1[k_m=1].
$$

R_0은 현재 요청 분포에서 배정 가능한 견인차가 없는 비중, R_1은 유일 견인차에 의존하는 비중, 무차원이며 0~1. 별도 후보기회 지표로 희소성에 큰 값을 주는

$$
L_{\rm scarce}(s)=\sum_m p_m\frac{1}{1+k_m}
$$

를 정의한다. k_m=0에서 1, 큰 k에서 작아진다. 이는 새롭게 제안한 단조 함수이며 어떤 최적성 보장도 없다. k=1인 상황의 두 요청이 같은 도크·견인차에 의존하면 여전히 중복된다. trailer_id와 driver_id 별 유일 자산 의존도도 따로 산출한다. 합쳐서 전체 자원이 독립인 것처럼 처리하지 않는다.

독립 매칭 오라클의 가장 작은 판은 각 자유창이 한 요청만 처리 가능하고 다른 자원 충돌이 없다는 제한 하에

$$
V_{\rm match}=\max\sum_{w,m}u_m x_{wm},
\quad\sum_m x_{wm}\le1,\quad\sum_w x_{wm}\le1,\quad
0\le x_{wm}\le I_{wm},\quad x_{wm}\in\{0,1\}.
$$

u_m은 서비스 건별 가중치(1차는 1), V_match 단위는 가중 건수. 일반 경로에서는 하나의 창에 여러 요청이 들어갈 수 있고 자산 간 충돌과 상태 연쇄가 있으므로, 실제 판의 V는 총론의 time-expanded duty set-packing/정확한 제약 오라클을 사용한다. 정수계획의 후보 열거가 완전하지 않으면 하한이며 최적값이라고 표시하지 않는다.

예를 들어 모든 가중치 1일 때 요청 집합 Q의 인접 창 수 |N(Q)|가 |Q|보다 적으면 그 제한 매칭 문제에서는 동시에 전부 서비스할 수 없다(필요조건의 직접 유도: 창마다 최대 하나만 배정 가능). 따라서 하나씩 가능한 요청의 수만 세는 F와 R도 공동충돌을 놓친다. 배정 가능한 완결 수 V와의 비교가 반드시 필요하다. 설계 근거: 재사용 매칭 https://doi.org/10.1287/moor.2022.0242 ; 대용량 및 점유 반환 https://doi.org/10.1287/opre.2021.0695 ; 광망 경로 공유 https://doi.org/10.1016/j.comnet.2025.111386 .

### 4.5 귀환과 미래 가치: 후결정 상태로 모델링

경제학의 기회비용과 제어의 후결정 상태 가치를 결합하는 X004 제안이다. 현재 행동 a에 대해 s^a=commitShadow(s,a)는 시각 t를 진행하지 않고 예약만 반영한 상태다. 실제 미래 외생 요청 W가 공개되면 s'=T(s^a,W). 원래 가치 단위의 즉시 보상 r(s,a)를 쓴 이상적인 최대화 목적은

$$
V_t(s)=\max_{a\in\mathcal A(s)}\{r(s,a)+\mathbb E[V_{t+1}(T(s^a,W))\mid \mathcal I_t]\}.
$$

\mathcal I_t는 t까지 알려진 정보, V는 고정된 보상 단위의 기대 누적 가치, t+1은 다음 의사결정 단계(꼭 1틱이 아님). 이 식은 구조적 비교식이며 A2와 A12의 특정 원 수식이 아니다. 근거: https://link.springer.com/article/10.1007/s00291-024-00747-1 ; https://doi.org/10.1016/j.trc.2026.105898 .

장부를 그대로 쓰는 별도 후보 진단에서는 r를 기존 비용의 음수로 정할 수 있으나, 기존 배차 점수 S_0와 단위가 다를 수 있으므로 두 값을 바로 합산하지 않는다. 본 실험의 배차 점수 S_0는 그대로다.

점유 후 복귀 상태 차이를 보기 위한 제안:

$$
P^{ret}_m(a)=\Pr[
\exists\text{후속 완결 가능한 투어 }m\mid
s^a,\mathcal I_t],\quad
R_{\rm ret}(a)=\sum_m p_m(1-P^{ret}_m(a)).
$$

P^ret은 무차원 확률, m은 현재 보이는 잔여 요청 또는 별도 시나리오에서 훈련한 수요 유형, R_ret은 해당 수요 분포의 예상 후속 배정 불가능 비중이다. 현재 후보를 다 알면 결정론적 0/1로 평가할 수 있다. 외생 불확실성은 동일한 샘플 시나리오를 모든 후보에 공유한다. 확률적 모델의 보정 데이터가 없으면 not found/NA. 후보마다 다른 미래를 샘플링하여 우연한 F 개선을 만들지 않는다.

강건 진단으로 M개 공통 미래 시나리오 \omega_b에 대해

$$
\overline{F}(s)=\frac1M\sum_{b=1}^M F(s;\omega_b),\quad
\overline{\Delta F}_a=\frac1M\sum_b
[F(s^a;\omega_b)-F(s;\omega_b)].
$$

단위는 F의 단위 그대로, M은 시나리오 수, \omega는 예측 입력이며 실제 미래 사건열이 아니다. 가장 큰 위험을 숨기지 않도록 V의 최악값/하위 분위수 및 기존 약속의 위반 위험도 별도 진단한다. 기존 정책의 결정 예산과 동일한 가용 시간 내에서만 계산하며 시간 초과는 unknown/fallback. M·horizon·확률 오차의 적절한 운영값은 not found.

### 4.6 기울기 및 기존 점수와의 비교

동일 시점, 같은 요청, 동일한 t,T, 동일 p 및 동일 상태전이 규칙에서

$$
\Delta F_a=F_0(s^a)-F_0(s),\quad
A=U-F_0,\quad
\Delta F_a=\Delta U_a-\Delta A_a.
$$

F를 낮추기 위해 쓸모 있는 빈 시간을 소모하는 위험이 있다. 예를 들어 U가 120에서 60으로 줄고 A가 60에서 30으로 줄면 F도 60에서 30으로 줄지만, 유효 시간 A는 오히려 30 감소했다. 단순 ΔF 최소화가 서비스 증가를 보장하지 않는 대수적 반례(본 보고서 유도)다. U, A, 공동 V를 함께 기록하고, 길이 및 현재 서비스가 같은 통제쌍에서 효과를 먼저 본다.

| 경쟁 점수 | 수식/단위(제안 정의) | 구별하는 현상 |
|---|---|---|
| 거리 | \Delta D_a [km], 작을수록 좋음 | 실제 이동 차이 |
| 점유 견인차시간 | \Delta B_a [견인차·틱], 작을수록 좋음 | 법정 휴식·대기 등 포함 일정 사용량; 분류는 동결 |
| 순수 packing | Σ_r β_r residual_r/C_r, β 합=1, 무차원, 작을수록 best-fit | kg/부피/슬롯의 물리 경계는 별도 필터 |
| 원 F tie | \Delta F_a [견인차·틱], 작을수록 좋음 | 현재 수요와 창의 불일치 |
| 정렬 tie | \Delta G_align [앵커], 작을수록 좋음 | 시공간 및 법정·도크 정렬의 손실 |
| 희소성 tie | \Delta L_scarce, 무차원, 작을수록 좋음 | 드물게 호환되는 견인차의 유일성 |
| 오라클 | \Delta V [가중 건수], 클수록 좋음 | 공동 서비스 가능량 |
| 상태가치 | \hat V(s^a) [사전 선언한 가치단위], 클수록 좋음 | 후속 결과를 학습/rollout한 근사 |

각 점수를 임의로 합쳐 금액으로 해석하지 않는다. 거리·시간·적재가 동일한 조건에서 F/정렬/희소성이 더 나은 배정을 고르는지 비교한다. S_0의 동점 집합 \mathcal T_0 안의 원래 선택과 F tie 선택을 대조한다. 최초 팔은 진짜 동점에만 적용하고 현재 서비스까지 동일한 후보에 한정한다. 모든 타 지표는 별도 팔 또는 오프라인 진단이다. 출처(설계 발상): https://www.usenix.org/system/files/atc23-weng.pdf ; https://doi.org/10.1287/moor.2022.0242 ; https://link.springer.com/article/10.1007/s00291-024-00747-1 ; https://doi.org/10.1016/j.comnet.2025.111386 .

## 5. 기존 C01~C12에 추가할 반례 중심 연구 라이브러리

아래 사례의 숫자는 모두 직접 설계한 합성 정답이다. 산업 운영 수치가 아니다. 1분=2틱(30초/틱). 거리·점유·용량 및 외부 요청을 바꾸지 않는 통제 상태 비교를 우선한다. feasibility 검사기는 F와 독립적이어야 한다. 예제에서는 언급하지 않은 법적·적재·도크 제약이 충족되는 것으로 설정하되 실제 테스트에서는 assertion으로 명시한다.

### 5.1 A-C13: 집약이 유리한가, 분산이 유리한가

두 견인차 v1,v2, 각각 가능한 명목 시간 120분. 평가 기간 내 자유시간 총합 120분(240틱), 다른 예약 점유 120분, 전체 적재 여유 합·차량/운전자/트레일러 수 동일. 상태 C에서는 거점 X에 120분 자유창, Y에 0. 상태 D에서는 X와 Y에 각각 60분. X↔Y의 이동이 해당 마감 내 불가능한 예제다.

| 요청 구성 | C: X=120,Y=0 | D: X=60,Y=60 | F_0(C), F_0(D) [견인차·분] | 공동 V |
|---|---|---|---|---|
| m1 X에서 60분, m2 Y에서 60분, p=(0.5,0.5) | X 요청만 가능 | 두 지역 모두 가능 | 60, 60 | C=1, D=2 |
| m1 X에서 90분, p=1 | 가능 | 두 창 모두 부족 | 0, 120 | C=1, D=0 |

첫 행은 F_0도 같으므로 F_0 단독이 서비스 차이를 놓치는 반례다. R_0(C)=0.5, R_0(D)=0이므로 요청 단위 커버리지에 추가 가치가 있다. 둘째 행은 오히려 집약이 유리하다. **따라서 균형 또는 패킹 중 하나가 보편 최적이라는 주장을 반증한다.** Soeffker 등의 택배 균형 연구와 Weng 등의 패킹 연구의 방향 차이를 실제 판에 연결하는 합성 테스트. https://link.springer.com/article/10.1007/s00291-024-00747-1 ; https://www.usenix.org/system/files/atc23-weng.pdf .

### 5.2 A-C14: 도크·트레일러의 창 정렬과 오프셋

동일 견인차 자유창 [0,120)틱, 픽업 도크와 트레일러 연결이 출발 때부터 10틱 필요, 이동 60틱, 배송 도크에서 10틱 필요. 총 추가 활동 80틱. 출발 후보는 0~40틱.

| 조건 | A | B |
|---|---|---|
| 픽업/연결 자원 가용 | [0,10) | [0,10) |
| 배송 도크 가용 | [70,80) | [0,10) |
| 자원별 총 가용 시간 | 동일 | 동일 |
| 가능한 출발 | {0} | 공집합 |
| F_0, p=1 | 0 | 120 |
| G_align, M=41 | 40 | 41 |

둘의 도크 가용시간 합계는 같으나 이동 오프셋이 맞지 않는다. B는 두 도크가 동시에 자유라는 이유로 가능 판정을 내려서는 안 된다. A도 창 전체를 자유롭게 시작할 수 있는 것이 아니다. 필요 정차시간을 이동시간에 중복 넣지 않는 것을 검증한다. 근거: 광망 정렬과 항공 지상조업 https://doi.org/10.1016/j.comnet.2025.111386 ; https://doi.org/10.1016/j.cor.2021.105602 .

### 5.3 A-C15: 개별 가능하지만 두 요청을 함께 수행할 수 없다

각 견인차의 자유창 60분, 요청 두 개가 각각 60분을 필요로 한다. 같은 요청 가중치 p=0.5. 다른 자원 충돌은 없다.

| I 행렬(행=창, 열=요청) | F_0 [견인차·분] | R_0 | R_1 | V_match |
|---|---:|---:|---:|---:|
| A: ((1,0),(0,1)) | 60 | 0 | 1 | 2 |
| B: ((1,1),(0,0)) | 60 | 0 | 1 | 1 |

F_0, R_0, R_1뿐 아니라 L_scarce도 두 상태에서 동일(각 요청 k=1)하다. 차이는 B의 동일 창 경쟁이다. 단편화 지표를 증분해도 공통 제약을 가진 공동 오라클이 없으면 구조적 비식별성이 남는다. 이 반례를 통과하려면 V_match나 완결 duty 오라클이 필요하다. 출처(발상): https://doi.org/10.1287/moor.2022.0242 .

### 5.4 A-C16: 출발 폭과 실제 운송 가능한 양은 다르다

같은 U=120틱인 창, 120틱 필요 요청이 딱 맞는 상태 A, 40틱 필요 요청이 맞는 별도 demand-stratum B(수요 자체가 다르므로 정책 인과 비교가 아니라 지표 의미 검사)에서 가능한 정수 출발 수는 각각 1,81이다. F_0는 모두 0, F_start는 119와 39다. G_align은 낙관적 길이 외 추가 제약이 없으면 둘 다 0. 따라서 F_start의 값이 119라고 해서 A의 사용 가능 시간 중 119틱이 폐기된다는 뜻이 아니다. 동일 요청을 비교하는 본 실험에서는 p와 필요 소요를 바꾸지 않는다. 발상: https://doi.org/10.1016/j.osn.2022.100673 .

### 5.5 A-C17: 반환 위치, 합법 휴식 및 트레일러 재결합

현재 X 요청은 A, B 후보 모두 동일 거리·점유시간으로 완료한다고 가정하고, 마지막 정차 위치만 다르게 만든다. A의 차량은 다음 알려진 요청 Y의 집하 노드와 맞고, B는 동일한 자유틱과 적재량을 갖지만 다른 노드에서 돌아와야 한다. 두 상태 모두 현재 시각의 남은 운전 누계는 같다. 이후 귀환 시점에는 누계 및 휴식 상태가 실제 전이된 값이어야 한다.

변형 1: 반환 후 법정 휴식을 끝내면 Y를 수행할 수 있는 A와 마감 후에 끝나는 B. 변형 2: 트레일러를 같은 노드에서 합법적으로 연결할 수 있는 A와 결합 불가 B. 변형 3: 동일 적재 kg이지만 첫 정차에서 하역한 뒤 실제 뒤축 또는 접근 조건이 깨지는 B. 이전 정차에서 feasible이었다는 캐시를 그대로 재사용해서는 안 된다. 예상 정답은 A만 Y 가능하도록 엔진 fixture를 구성한다. 법적 규칙·3D/축하중 수치는 기존 검증기의 실제 제원을 사용하며 그 데이터가 없는 경우 not found, 합성 하중 테스트로만 구분한다. 근거: https://doi.org/10.1287/moor.2022.0242 ; https://arxiv.org/html/2512.16099v1 ; https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ .

### 5.6 A-C18: 스케줄 복구가 파편화 감소와 같지 않다

이미 확정된 투어의 트레일러 교환을 허용하면 F가 줄어드는 합성 상태를 구성하되, 현재 baseline이 교환을 금지한다면 기본 실험에서 해당 행동은 불가능이어야 한다. 별도 회복 팔에서만 교환 허용, 결합/분리/이동/추가 취급 시간과 비용을 기존 장부 기준에 따라 반영한다. 광망의 reroute나 MIG migration처럼 기존 작업을 새로운 자원으로 옮기는 개념과 동일한 실물 무비용 이사는 아니다. https://doi.org/10.1016/j.osn.2022.100673 ; https://arxiv.org/html/2512.16099v1 .

### 5.7 A-C19: 단편화가 효과를 낼 곳과 내지 못할 곳

호환 그래프와 지역별 수요가 균일하며 모든 창이 충분히 길어 모든 현재 요청에 맞는 통제군과, 같은 자원 수·잔여량·요청 수이지만 호환 연결이 드문 통제군을 만든다. 첫 군에서 효과가 없다고 해서 실패가 아니며, 첫 군에서 F가 불필요한 운행을 유도하면 문제다. 두 번째 군에서 커버리지 및 실제 서비스가 개선될 가능성을 검증한다. 호환 다양성은 다음과 같은 단순 지표로 계측한다.

$$
\rho_B=\frac{\sum_{v,m}B_{vm}}{|\mathcal V||\mathcal M_t|},\qquad
\mathrm{Var}_v(k_v)=\frac1{|\mathcal V|}\sum_v(k_v-\overline k)^2,
\quad k_v=\sum_m B_{vm}.
$$

ρ_B는 이진 호환/실행가능 간선 밀도, Var는 요청 수 제곱 단위이며 상관·위치·시간 분포도 별도로 보관한다. 빈 집합은 NA. 혼합 노드·균일 노드의 2026 수업 실험은 이러한 층화 가설의 약한 근거이지 자동차 성과 증거가 아니다. https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf .

## 6. 공개 trace와 scheduler를 이용한 비교 가능한 실험의 재현 구조

### 6.1 GPU 원 아티팩트(필수 확인)

Alibaba의 cluster-trace-gpu-v2023 README에는 전체 노드 1,523개(모든 노드와 GPU 노드 부분집합), 작업 8,152개, CPU milli, memory MiB, GPU 개수/비율/종류, 작업 생성·배정·삭제 시각(초) 및 GPU 종류 제약 변형이 명시된다. 출처: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md . 원 논문에 사용된 약 6,200 GPU는 노드 수 1,523 또는 작업 수 8,152와 다른 분모다.

Kubernetes Scheduler Simulator는 FGD와 비교 정책을 제공하고, CSV로부터 YAML 입력 생성 및 에뮬레이션을 지원한다고 안내한다. 공개 README와 실험 안내: https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator/blob/main/experiments/README.md . 원시 trace 행 재계산, 코드 빌드, Docker 이미지 digest 검증 및 논문 33~49%의 독립 재현: not found(미수행).

원 데이터의 생성/스케줄/삭제를 요청 공개/운송예약/서비스 완료에 대응하는 것은 로그 구조 참고일 뿐이다. GPU trace에는 위치가 변하는 견인차, 법정 휴식, 실물 축하중, 수거배송 순서, 공장 비용 연계가 없다. 원 GPU job을 트럭 주문으로 자동 변환하여 실측이라고 부르지 않는다.

### 6.2 기존 총론에는 없던 공개 동적 routing 벤치마크

EURO Meets NeurIPS 2022 Vehicle Routing Competition의 quickstart는 정적 VRPTW 및 하루 중 epoch마다 주문이 드러나는 동적 문제, baseline HGS-VRPTW와 controller를 제공한다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart . OptiML 참가팀 저장소는 미래 epoch의 요청을 여러 시나리오로 모의하고, 반드시 지금 보내야 하는 주문과 함께 배차될 빈도에 따라 주문을 연기하는 전략을 설명한다. https://github.com/N-Wouda/Euro-NeurIPS-2022 .

이 자료에서 가져올 것은 데이터 모델이 아니라 **공개/비공개 상태의 인터페이스와 재현 가능한 평가 controller**다. 정확한 대회 공식 점수를 우리의 장부로 쓰지 않는다. 단위 적재·PD 선후·트레일러/운전자 법규가 갖춰진 완전한 OEM 판 데이터가 아니다. 실제 대회 코드 실행 및 라이선스 세부 검토: not found(README 확인까지). 운송 정책을 실행하기 전에 데이터 버전·사용권을 확인한다.

NYC TLC는 택시/승차공유의 출발·도착 시간, 지역 및 거리 등 이벤트 자료를 공개한다. 특히 2024 High Volume FHV에는 request_datetime, pickup_datetime, dropoff_datetime, 지역 ID, trip_miles, trip_time(초) 등의 필드가 있다. TLC 자체는 보고 데이터 정확성을 보증하지 않는다. 출처: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://data.cityofnewyork.us/Transportation/2024-High-Volume-FHV-Trip-Data/bqxa-629f . 이 데이터로 시간대별 출발 지역과 반환 지역의 변화, 요청-집하-완료 시간 구조를 시험할 수 있다. 그러나 관측된 운행만으로 거절된 모든 수요, 개별 트럭 법적 상태, 미서비스 차량의 전체 가용창을 재구성할 수 없다. 해당 정보의 공개 여부: not found. 자동차 물류의 수요 강도, 주행시간 분포 또는 적재 크기의 보정 자료로 쓰지 않는다.

### 6.3 truck-window equivalent의 추가 테이블

총론의 tractors/trailers/driver_events/loads/stops/windows/candidates/fragmentation/realized CSV에 다음 열과 테이블을 추가하는 제안이다. 모두 제안 스키마이며 현재 존재한다고 주장하지 않는다.

| 파일/키 | 추가 필드·단위 | 독립 검사 |
|---|---|---|
| request_visibility.csv: request_id, public_tick | 공개틱, release_tick, 하드 정차창, soft_due_tick, 외부 demand stream ID, 불가분 수량·단위 | 의사결정 시점 미래 정보 차단 |
| state_transition.csv: seed, arm, decision_id, tour_id, stop_seq, phase | pre/post_tick, tractor_id, driver_id, trailer_id, node_id, load_ids, kg, m³, slot, axle state, law_state, reservation hash | 정차 전후 유효성 및 상태연쇄 |
| asset_interval.csv: asset_kind, asset_id, start_tick, end_tick | start/end node, 활동 분류, capacity, compatible profile, 확정 약속, availability reason | 동일 ID 시간 중복 금지; 시간의 점유/비가용/자유 분리 |
| alignment.csv: decision_id, candidate_id, request_id, window_id | exact K의 run-length encoding, optimistic M, start_node, return_node, 각 점유 자산의 상대 오프셋, unknown count, reason mask | 정렬 및 길이 구분 |
| coverage_graph.csv: decision_id, request_id, asset_id | asset_kind, compatible, reachable, legal, load_fit, complete_path_fit, known_status | 단순 호환/완결 가능성 구분, 희소성 |
| return_projection.csv: decision_id, candidate_id, scenario_id | return_tick, end_node, driver_state, trailer_id, load_state, next_commitments, predicted feasible service | 반환 상태 변화 및 미래 예측 |
| comparison.csv: seed, arm, decision_id, candidate_id | base_score, tie_group_id, baseline_rank, F_0,U,A,F_start,G_align,M_sum,R_0,R_1,L_scarce,V_LB,V_UB, Δ값, distance_km, occupied_ticks, packing, runtime_ms | 같은 후보 집합과 점수 비교, 분모 명시 |
| test_manifest.json | board, input SHA, RNG stream spec, policy/version, legal config, ledger version, horizon, demand weight version, solver budget, fixture expected | 리플레이, 버전 고정 |

법규 상태가 없는 trace를 법적으로 자유로운 것으로 가정하지 않는다. 질량/부피/슬롯/축 반력의 독립 측정이 없으면 해당 필드는 unknown. 공개 자료의 연결키는 익명화하되 같은 자산과 요청이 시간 경과에 따라 추적 가능해야 한다. 실제 재현용 파일의 전체 바이트와 실제 game snapshot: not found.

기존 GPU trace의 시각 필드에서 얻은 이벤트 구조 근거: https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; 동적 공개 시점 controller: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; 이동 시작·끝 시각 필드: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page .

## 7. 짝지은 시드 실험 — 최근 연구를 그대로 적용하지 않고 판별한다

### 7.1 사전등록할 팔과 비교 단위

기존 총론 A0, A1, B1과 거리/시간/패킹 비교 팔을 계승한다. 새로운 시각은 경쟁 지표와 기전 분석에 집중한다. 하나의 결정에서 서로 다른 팔의 후보를 바꾸지 않는다.

| 팔 | 동일한 S_0 및 하드 필터 이후의 처리 | 판단 |
|---|---|---|
| A0 기준 | 기존 동점 해소 | 원 정책 |
| A1 계측 | A0와 동일, F 및 창/그래프 로그만 추가 | 동작 무변경(장부 및 외생 로그 해시) |
| B1 핵심 | 진정한 동점 및 동일 서비스 안에서 ΔF_0 최소 | 질문의 직접 실험 |
| B2 정렬 | 같은 동점에서 ΔG_align 최소 | 광통신 이식의 추가 가치 |
| B3 희소성 | 같은 동점에서 ΔL_scarce 최소 | 재사용 매칭의 대안 |
| B4 단순 커버리지 | 같은 동점에서 ΔR_0 최소 | 복잡한 F가 단순 지표보다 나은가 |
| B5 무작위 | 같은 동점에서 별도 정책 난수로 무작위 선택 | 기존 자산 순서 편향 대조 |
| C1~C3 | 거리, 점유시간, 순수 패킹 각각 최소 | 단순 총량 기준 비교 |
| O | 같은 동점의 작은 정확 오라클로 ΔV 최대 | 가능성 및 랭킹 진단, 운영 실험 성과와 분리 |
| E | horizon 또는 미래 예측 θ/시나리오 적응, 혹은 트레일러 재배치/회복 허용 | 각각 개별 대안. 기본 비교에 섞지 않음 |

B2~B5는 B1에 여러 레버를 한꺼번에 붙인 것이 아니다. 첫 확증 비교는 A0 대 B1로 한정하며 나머지는 기전 진단과 후속 별도 등록. no-tie 또는 계산 unknown 시 모든 팔은 A0 규칙을 따른다. ε>0 근접 동점은 별도 E 실험으로 처리한다. 엄격 동점의 정의는 기존 엔진의 점수 동등성 규칙을 그대로 사용한다.

실제 운송 가능 후보 \mathcal A의 모든 팔에서 현재 서비스의 수량 및 납품 대상이 같도록 검증한다. 결정마다 동일한 기존 후보 생성기 및 정보 접근, 외부 사건 입력, 시간 예산을 유지한다. 확정 운송을 평가하면서 실제 시간은 진행하지 않고 shadow 예약으로 비교한 뒤 선택된 행동만 실행한다. 동점 집합이 없으면 정책 효과의 무노출로 보고한다. 동점을 만들려고 점수 양자화를 몰래 변경하지 않는다.

### 7.2 먼저 메커니즘을 반증하라: 동일 용량, 독립 오라클, 홀드아웃

합성 C01~C12에 A-C13~A-C19를 추가한다. state snapshot의 동등성을 U, 총 적재 여유(kg/m³/슬롯별), 자산 수, 외부 요청 집합, 현재 서비스 완료량으로 확인한다. 시간창·위치·호환 그래프·공유 도크의 정렬 중 한 축만 바꾼 사례를 우선한다. 특히 A-C13과 A-C15는 원 F에 값이 같아도 독립 V가 달라짐을 확인하는 의도적인 negative case다. 이는 F가 모든 현상을 포착한다는 강한 주장을 반증하지만, 다른 상태에서 이용률 대비 예측력 향상이 존재할 가능성은 남긴다.

별도 상태-수요 진단에서 F와 같은 candidate filter를 정답으로 그대로 재사용하지 않는다. 소규모 독립 완전 열거, 제약 solver 또는 검증된 정차 전이 모델로 실제 완결 가능량 및 후보 충돌을 판정한다. 탐색 한계로 참값이 범위 [V_L,V_U]이면 그 범위를 기록한다.

$$
\mathrm{pairAcc}=\frac{\sum_{i=1}^{N}
\mathbf1[\operatorname{sign}(\widehat V_i^{(1)}-\widehat V_i^{(2)})
=\operatorname{sign}(V_i^{(1)}-V_i^{(2)})]}{N}.
$$

N은 독립된 비교 상태쌍 수, \widehat V는 학습 또는 사전 고정 지표의 예측 값/순위, V는 독립 오라클. V가 동등한 쌍은 별도 집계하고, unknown 정답은 분모에서 제외하는 대신 coverage=N_scored/N_all을 병기한다. F가 작은 것을 예측 가치가 높은 것으로 쓸 때 \widehat V=-F이다. 동등 총량에서 V가 달라진 쌍을 주요 진단층으로 사전 선언한다.

확률 예측의 Brier:

$$
BS=\frac1n\sum_{j=1}^n(\hat p_j-y_j)^2 .
$$

\hat p_j는 홀드아웃 요청의 완결 가능성 예측 확률, y_j는 독립 판정 0/1. 값이 작을수록 좋고 n은 판정 가능한 요청 수. 확률로 보정하지 않은 F를 \hat p로 억지 사용하지 않는다. 이용률·거리·점유·패킹 기반 예측과 F, 정렬 및 희소성을 추가한 예측을 같은 데이터 분할 및 같은 모델 용량/학습 예산으로 비교한다. 이 metric 정의와 설계는 본 연구의 제안이다. ML 설계 선택 비교 및 특징 집합의 근거: https://doi.org/10.1016/j.cie.2024.110747 ; https://link.springer.com/article/10.1007/s00291-024-00747-1 .

동일 seed/board의 유사 snapshot들이 train/test 양쪽에 들어가지 않도록 판 또는 시드 단위로 분리한다. 학습에는 정책 시각 t까지 공개된 데이터만 사용하고, test의 실제 미래 요청은 정답 검증에만 사용한다. 2026 적응형 예측의 성공을 근거로 고정 F가 실패했을 때 무조건 RL을 채택하지 않는다. https://doi.org/10.1016/j.trc.2026.105898 .

### 7.3 기전 층화: 수요가 필요한 곳에 여유가 남는가

다음 상태의 교호작용을 사전에 정의한다. 실제 판에서는 demand, 차량 수를 바꾸지 않고 기존 상태 중 해당하는 관측 구간을 분류한다. 별도 합성 stress test에서는 외부 요청 패턴을 바꿀 수 있지만 같은 패턴의 A/B끼리만 짝지어 비교한다.

| 분류 축 | 정의 |
|---|---|
| 동적 수요 비중 | 결정 시점 이후 새로 공개된 요청 수/전체 평가 요청 수(사후 평가용) |
| 지역 불균형 | 지역별 고유 요청 수와 그 지역에 도달 가능한 자원 수를 각각 계산; 초기 실험은 순위 또는 벡터로 유지 |
| 자원 호환 밀도 | §5.7의 ρ_B, 희소자원 비중 R_1 |
| 시간 포화 | 점유 견인차·틱/명목 전체 틱; 법적 비가용은 따로 |
| 공동 도크 경쟁 | 후보의 자원-틱 예약이 중첩되는 요청쌍 수/전체 요청쌍 수, 분모 0이면 NA |
| 남은 기간 | H_run−t [틱], look-ahead와 판 종료 경계 구분 |
| 정차 후 회복 | 하역·휴식·반환 후 새롭게 생긴 feasible K의 크기 또는 R_0 개선 |

분류 임계값은 pilot에서 정하고 확증 시드에서 다시 조정하지 않는다. Soeffker 등의 동적 요청 비율 실험, A6 정렬, A11 토폴로지와 A12 시간에 따른 대비 강도는 층화 설계의 근거이다. https://link.springer.com/article/10.1007/s00291-024-00747-1 ; https://doi.org/10.1016/j.comnet.2025.111386 ; https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf ; https://doi.org/10.1016/j.trc.2026.105898 .

### 7.4 기존 장부와 서비스 정의를 보존

내부 브리프의 정지비용, 작지 종료시 지각비용, 차량비·연료·감가·재고비·기타 비용을 그대로 유지한다. 공개 외부 근거 URL: not found(프로젝트 자체 정의). F, G_align, 희소성 등의 물리/통계 지표를 새 비용 항목으로 추가하지 않는다.

$$
C_{\rm stop}=\sum_{p,t}c_p^{stop}I_p(t),\quad
C_{\rm late}=\sum_{i:\mathrm{closed\ in\ run}} r_iq_i\max(0,c_i-d_i).
$$

p는 공장, I_p(t)는 기존 엔진이 정지비를 기록하는 표시, c_p^stop [비용단위/틱], c_i,d_i는 작지 완료·납기틱, q_i는 수량, r_i는 비용단위/(수량·틱).

$$
C_{\rm total}=C_{\rm stop}+C_{\rm late}+C_{\rm wage}+C_{\rm fuel}
+C_{\rm depr}+C_{\rm holding}+C_{\rm other}.
$$

$$
OTIF=\frac{\sum_{i\in D}\mathbf1[\mathrm{closed}_i\land c_i\le d_i]}{|D|},\quad
D=\{i:d_i\text{가 판 평가 기간 안에 있음}\}.
$$

종료 경계 포함 여부는 기존 구현을 양팔에서 동일하게 적용. D=0이면 NA. 이는 일반 업계 OTIF 표준을 새로 주장하는 것이 아니라 사용자가 제공한 게임의 지표다.

닫히지 않은 늦은 작지가 종료 시 지각비용을 남기지 않는 알려진 내부 의심을 이번 정책 연구에서 수정하지 않는다. 다만 그 정책이 미완료를 늘려 비용만 낮출 위험을 감시한다.

$$
L_{\rm open}=\sum_{i:\neg\mathrm{closed}_i}q_i\max(0,H_{\rm run}-d_i)
$$

[수량·틱] 단위의 진단, 현재 비용 아님. 종료 미완료 작지 수, 신규 차단 작지, 납품 완료 건수 및 품목별 물량, 기존 판의 정지틱, 법규/적재 위반 건수, 총비용, 정시율을 같이 평가한다. 승차공유의 거절률이나 GPU 할당률을 본 판의 OTIF로 바꾸지 않는다.

### 7.5 동일 fleet, paired seeds, 불확실성 판정

1차 비교판은 EU-LEIPZIG, 후속 전이판은 프로젝트에서 선언한 다른 판들. 외부 수요 입력과 교통 등의 외생 난수 스트림을 사건 ID로 연결해 A0/B1에 동일하게 공급한다. 정책이 바꾼 도크 대기·재고·작지 완료는 내생 결과이므로 인위적으로 동일하게 맞추지 않는다. A1이 A0의 기존 행위 해시와 장부를 변경하면 먼저 계측 버그를 해결한다. 이 원칙은 기존 총론의 공통난수와 일치한다. 근거: Glasserman & Yao(1992), Management Science https://doi.org/10.1287/mnsc.38.6.884 . 새로운 비교는 짝별 노출과 지역/시간 층을 추가하는 것이다.

시드 i의 서비스, 비용 등 지표 Y_i에 대해 D_i=Y_{B1,i}−Y_{A0,i}. 정시율은 퍼센트포인트 차이, 비용은 기준 비용이 양수일 때 시드별 (C_B−C_A)/C_A를 별도로 기록한다.

$$
\overline D=\frac{1}{n}\sum_{i=1}^nD_i,\quad
s_D^2=\frac{1}{n-1}\sum_i(D_i-\overline D)^2,\quad
CI=\overline D\pm t_{n-1,1-\alpha/2}\frac{s_D}{\sqrt n}.
$$

n은 독립 시드 짝 수, s_D는 짝차이 표준편차(원 지표 단위), CI는 짝평균 신뢰구간. 시드 짝 독립성 및 평균 추론 조건이 성립해야 한다. 시뮬레이터의 수많은 결정 이벤트를 독립 표본 n으로 계산하지 않는다. 신뢰구간의 타당성 및 시드 짝 전체를 보존하는 재표본화를 사전 지정한다. 1차 설계는 15쌍 pilot를 고려할 수 있으나 이는 총론과의 호환을 위한 제안일 뿐 충분 표본 수의 근거가 아니다. pilot 짝차이 분산과 운영자가 정한 최소 개선 \delta를 사용해 최종 시드 수를 사전 확정한다. 보편 적정 표본수와 최소 개선값: not found.

노출률을 다음과 같이 명시한다.

$$
E_{\rm tie}=\frac{\#\{\text{eligible decision with }|\mathcal T_0|>1\}}{\#\{\text{eligible decision}\}},
\quad E_{\rm changed}=\frac{\#\{\text{changed choice}\}}{\#\{\text{eligible decision}\}}.
$$

분모는 사전 정의된 배차 결정 수, 각각 무차원. 전체 판의 의사결정 수와 동일서비스 진정한 동점 수를 별도로 표시. B1이 실제로 선택한 후보와 A0의 같은 상태에서 선택할 후보를 shadow로 로그하되, 이후 판 상태가 달라졌을 때 서로 다른 시각의 후보를 동일 decision으로 무리하게 짝맞추지 않는다. 기본 평가는 시드 단위의 전체 정책 효과다. 결정 변화 이후의 한계효과는 상태를 고정한 별도 counterfactual 분석이다.

### 7.6 반증 조건: 연구 기각과 무노출을 구별한다

| 가설 | 기각/보류 기준 | 판정 |
|---|---|---|
| H1 F_0는 활용률 이상의 정보를 제공 | 동일 총량·독립 오라클 검증에서 사전 최소 예측 개선에 못 미치는 정밀 결과, 또는 잘못된 방향 | F_0 단독 채택 기각; 정렬·희소성 별도 연구 |
| H2 F_0는 공동 기회를 보존 | ΔF 감소인데 ΔV가 지속적으로 악화, 또는 A-C15 같은 공동충돌을 구별한다고 주장 | 강한 일반성 가설 기각; V 오라클 필수 |
| H3 공간 균형/시간 정렬이 의미 있다 | 동일 fleet·수요, 충분한 조건 차이에서도 정렬/희소성 추가가 서비스 예측에 무가치 | 해당 추가 지표 기각 |
| H4 창 보존은 실현 서비스에 이득 | 충분한 노출에서 실제 완료 납품 또는 기존 정시율이 사전 실질 최소 개선에 못 미친다는 정밀한 구간 | 정책 이식 기각. F만 줄었다면 성공 아님 |
| H5 기존 계약 보존 | 비용 마진 초과, OTIF 마진 위반, 새 차단 작지 또는 새 법적/물리 위반 | 채택 금지 |
| H6 계산 실용성 | 동일 결정 예산에서 커버리지 낮음, timeout·fallback으로 효과 판정 불가 | 무노출/보류, 계측 개선 후 재등록 |
| H7 모델 전이 | 특정 한 판/특정 기간에서만 효과 있고 동결 모델이 다른 판에서 실패 | 일반 정책 채택 보류, 적용 조건을 명시 |
| H8 미래 정보 누설 없음 | 정책이 미래 실제 작지/난수열을 사용하거나 현재 외부수요를 삭제·연기하는 방식으로 비교 입력을 바꿈 | 실험 무효 |

사용자의 판정 계약에 맞춰 서비스 효과의 CI 하한, 상대 비용 증가 CI 상한, OTIF 마진 및 새 위반 0을 함께 확인한다. 정확한 수치 마진은 기존 계약 또는 사용자 승인값으로만 설정한다. 예를 들어 실질 최소 서비스 개선이 δ이면 CI 상한이 δ 이하인 정밀 결과는 실용 가설 기각 근거다. 구간이 넓거나 동점 노출이 낮으면 유의하지 않다는 이유만으로 효과가 0이라고 단정하지 않는다. 계약의 정확한 숫자: not found(이 문서에서 임의 결정하지 않음).

## 8. 구현 순서와 이웃 분야의 전이 우선순위

먼저 읽기 전용 계측 및 independent validation을 구현하는 것이 적절하다. 전체 전역 경로 탐색을 모든 결정에 붙이기보다, 현재 알려진 후보에 대해 안전한 하한 필터와 앵커 집합을 저장하는 방식부터 검증한다.

    s = snapshot_at_decision()
    actions = frozen_existing_candidate_filter(s)
    ties = frozen_existing_exact_ties_same_service(actions)
    baseline = existing_tie_break(ties)
    probes = freeze_visible_residual_request_ids(s, ties)
    if len(ties) <= 1 or not probes:
        return baseline
    for a in ties:
        post = reserve_without_time_advance(s, a)
        independently_validate_stop_transitions(post)
        K, unknown = enumerate_complete_start_anchors(post, probes)
        measure_F_U_A_alignment_scarcity(post, K, unknown)
        record_joint_oracle_bounds_if_small(post)
    return minimum_delta_F_or_baseline_on_uncertainty()

위는 B1의 개념 pseudocode이며 실제 코드 또는 완료된 구현이 아니다. B2/B3에서는 최종 선택 지표만 교체한다. 기존 적재/법규 검증기를 통과시키지 못한 행동을 지표가 좋은 이유로 실행하지 않는다.

후보 수 K_a, 창 수 W, 수요 수 M, 출발 후보 수 J, 개별 경로 검증 시간 C_valid라면 naive 평가의 연산 상계는 O(K_a W M J C_valid). 여러 자산이 공유되므로 캐시 무효화는 변경 자산뿐 아니라 해당 도크·트레일러·화물 예약 및 시간/위치 상태에 의존한다. A9의 MIG 프로파일 수가 하드웨어 고정 상수라는 이유로 물류 경로 열거도 선형이라고 주장할 수 없다. https://arxiv.org/html/2512.16099v1 (§IV-E). 실제 이 게임의 C_valid, 시간 예산에서 달성 가능한 앵커 coverage, 메모리 소비: not found. 계측에서 먼저 기록한다.

| 우선순위 | 이웃 분야 아이디어 | 전이 판정 |
|---|---|---|
| P0 | 정차 후 상태 전이, 이동 오프셋 정렬, 공개 후보 동결 | 직접 전이 가능한 설계 원리. 실행 검증 우선 |
| P0 | F와 독립 V, R_0 및 utilization 동시 계측 | 직접 전이 가능한 연구 방법. 정책 효과 미검증 |
| P1 | 같은 점수 내 희소성/창 보존, 지역 분산과 집약의 교호작용 | 합성·paired 비교로만 채택 판단 |
| P2 | 반환 상태 기반 가치, 공통 시나리오 후속 기회 | 비용·시간 예산 검토 후 별도 대안 |
| P3 | 2026 적응형 θ 및 GNN/RL, 데이터 기반 수요 변화 | 간단한 경쟁 지표의 실패/한계가 입증될 때만 |
| 금지(기본 비교) | 분할/환적 허용 확대, 법규 완화, 수요 삭제, 새 비용, fleet 증가 | 비교 질문 자체를 바꾸므로 별도 대안 외 사용 금지 |

문헌 근거: P0 https://doi.org/10.1016/j.comnet.2025.111386 ; https://doi.org/10.1287/moor.2022.0242 ; P1 https://link.springer.com/article/10.1007/s00291-024-00747-1 ; P2 https://github.com/N-Wouda/Euro-NeurIPS-2022 ; https://doi.org/10.1287/opre.2021.0695 ; P3 https://doi.org/10.1016/j.trc.2026.105898 . 금지 항목은 사용자 지정 실험 경계다.

## 9. 근거의 한계 및 최종 판단

확립된 연구 결과는 GPU 원 논문의 조건부 패킹 성과, 광망의 연속성과 정렬 제약, 재사용 자원 온라인 매칭의 제한된 이론적 결과, 택배와 승차공유 및 항공 사례의 해당 모형에 관한 실험 결과이다. 일반적 적용 관행은 자산별 시간·장소·상태 보존, 후결정 상태 기반 평가, 독립 오라클 및 외생 입력 통제다. 연구상 논쟁 또는 불확실성은 그 방법의 효과 크기, 복잡한 예측기의 우월성, 미래 창 확보와 현재 서비스 사이의 가중치 및 균형/집약 선택이다.

not found 목록: (1) 본 프로젝트의 독립 정차별 실행가능성 API 및 실제 물류 trace; (2) 실차 축하중·적재 위치와 법적 운전시간을 모두 연결한 공개 자동차 OEM trace; (3) 해당 FGD의 실물 트럭 적용 peer-reviewed 짝지은 현장 실험; (4) 보편 최적 H, 수요 가중치 p, 정렬 손실의 최적 가중치 및 채택 마진; (5) A5/A6의 전체 공식 및 모든 실험 원시값, A10의 1.45배 표현의 세부 분모; (6) A8/A9의 동료심사 완료 판본 및 A11의 독립 심사·재현; (7) 원 GPU 및 동적 VRP 코드의 실제 실행 재현 수치; (8) 실제 게임의 비용·OTIF·물류 서비스 개선율, 계산시간, 통계적 유의성. 일부 출판사 웹페이지의 직접 재열기 오류는 §1.1에 표시했다.

이 문서는 실험을 실행한 결과가 아니라 최근 문헌을 근거로 도출한 실험 설계 및 계산 가능한 합성 정답이다. 2023 GPU 원 아티팩트 확인은 기존 총론의 필수 근거 재검증이며 대부분의 추가 연구는 총론에 없던 출처다. 보고서 자체의 신규 지표 F_start, G_align, R_0, L_scarce는 출발 유연성과 부족, 경쟁 관계를 구분하는 제안이며 출판 결과가 아니다. 특히 A-C13/A-C15는 F가 같은 상태에서 실현 가능한 서비스가 다를 수 있음을 수학적으로 보인다. 따라서 **기본 F는 연구 계측 후보로 유지하되, 단편화 단독으로 서비스 가능성을 완전히 대표한다는 주장과 GPU 성과의 물류 외삽은 기각한다. 기존 점수의 동점 실험이 실현 서비스 및 기존 계약을 통과해야만 정책 채택을 검토한다.**

## 10. 최종 권고 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 이웃 분야·최근 동향이 바꾸는 것 | 우리 판에서의 판단/검증 | 근거 URL |
|---|---|---|
| 빈 용량의 집약을 무조건 우선하지 않음 | 수요 지역별로 균형/집약 우열이 바뀌는 C13; 동일 U에서 V 검증 | https://link.springer.com/article/10.1007/s00291-024-00747-1 ; https://www.usenix.org/system/files/atc23-weng.pdf |
| 자유창을 단순 길이 대신 위치·오프셋 정렬과 실제 출발 집합 K로 표현 | C14, G_align과 F_start 보조계측; 모든 정차 이후 valid | https://doi.org/10.1016/j.osn.2022.100673 ; https://doi.org/10.1016/j.comnet.2025.111386 |
| 견인차·운전자·트레일러·도크의 결합 및 반환 상태를 분리 | C17, 승인된 상태 전이와 기존 법규·물리 검증 유지 | https://doi.org/10.1016/j.cor.2021.105602 ; https://arxiv.org/html/2512.16099v1 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| 요청별 희소성과 공동 충돌 오라클을 추가 | C15; 같은 F라도 V가 다르면 단독 지표 일반성 기각 | https://doi.org/10.1287/moor.2022.0242 ; https://doi.org/10.1287/opre.2021.0695 |
| 미래 위치 및 반환 시점의 가치, 현재 서비스와의 분리 | 먼저 동점·공통 시나리오 후결정 상태 비교, 미래 실제 입력 누설 금지 | https://link.springer.com/article/10.1007/s11116-021-10232-1 ; https://link.springer.com/article/10.1007/s00291-024-00747-1 |
| GPU 최신 연구의 균형·유효 배치·동적 재구성에서 원리만 수용 | C18/19; 동일 자산·정책, 새 회복 수단은 별도 팔 | https://arxiv.org/html/2511.18906v1 ; https://arxiv.org/html/2512.16099v1 ; https://doi.org/10.1109/TPDS.2025.3626153 ; https://www.scs.stanford.edu/26wi-cs244c/proj/pack_smart.pdf |
| GPU 성과의 분모 및 시뮬레이션 범위를 유지 | 33~49% 상대 미할당 GPU 감소는 물류 개선 수치가 아님 | https://www.usenix.org/system/files/atc23-weng.pdf |
| 시간공개 controller와 이벤트 trace를 분리해 재현 가능하게 만듦 | 기존 총론 데이터에 alignment/visibility/return/coverage/transition을 추가 | https://github.com/alibaba/clusterdata/blob/master/cluster-trace-gpu-v2023/README.md ; https://github.com/hkust-adsl/kubernetes-scheduler-simulator ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page |
| 적응형 미래 대비와 ML은 다음 단계 대안으로 격리 | 고정 F·단순 경쟁 지표 검증 이후 별도 E 팔; 효과 미검증 | https://doi.org/10.1016/j.trc.2026.105898 ; https://doi.org/10.1016/j.cie.2024.110747 |
| 엄격 동점의 paired 비교, 실제 서비스·장부·법적 보호조건으로 반증 | A0/B1 핵심 비교, 동일 fleet·동일 외부수요·동일 ledger, 충분 노출에서 실질 서비스 개선 실패 시 기각 | https://doi.org/10.1287/moor.2022.0242 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://www.usenix.org/system/files/atc23-weng.pdf |
