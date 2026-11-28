---
id: X007-webgpt-adjacent
question_id: X007
domain: logistics
source: webgpt-adjacent
title: 공용·전용·혼합 차량군
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #7 — 증차 전에 상류와 조립이 차량을 완전히 공유하는 구조 자체가 서비스 악화를 일으키는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X007 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X007 보완 연구 — 이웃 분야에서 검증된 제한적 유연성, 자원 예약, 시공간 제어와 2021~2026년 연구 동향

조사 기준일: 2026-11-28. Deep Research 미사용. 일반 채팅 웹 검색으로 출판사·대학 원문, 공식 문서 및 공개 저장소를 조사했다.

## 0. 결론: 차량을 나누기 전에 보호할 용량과 전환 비용을 구별하라

**판정: 부분 전용화의 검증 실험은 채택 권고, 실제 운영 채택은 보류.** 이번 시각에서 가장 중요한 추가 결론은 다음 다섯 가지다.

1. **인간의 전략적 행동이나 물리적 전환비용이 전혀 없어도, 고정된 배차 규칙 아래에서는 유연성 간선 하나를 추가하는 것이 평균 대기를 악화시킬 수 있다.** Hillas, Caldentey & Gupta (2024, Queueing Systems) §5.1의 두 클래스 반례가 이를 보여준다. 단, 최적화 가능한 완전 공용 제어에 대한 불가능성 정리가 아니다. https://doi.org/10.1007/s11134-024-09903-4
2. **전용 차량군과 서비스 용량 예약은 다른 레버다.** Baron, Lu & Wang (2025, Manufacturing & Service Operations Management; MSOM)의 비선점 용량 제한(capacity rationing, CR)은 공용 서버 중 일부를 긴급 클래스의 잠재적 수요에 대비해 남겨 둔다. 따라서 물리적 3풀을 고정하기 전에 공용 29대에서 예약 한도만 조절하는 대조군을 반드시 둔다. https://doi.org/10.1287/msom.2021.0106
3. **병원 병상 연구는 제한된 교차 자격의 효용과 예약의 부작용을 동시에 보여준다.** Shakeri, Haji & Farrokhvar (2023, Computers & Industrial Engineering) Table 15에서 전용·완전 유연·순환형 부분 유연의 평균 입원 대기는 각각 11.499, 0.117, 0.410시간이다. 예약을 추가한 정책은 기본 조건에서 오히려 평균 대기가 증가한다. https://doi.org/10.1016/j.cie.2022.108810
4. **유연 자원이 멀리 있으면 지금 쓸 수 있는 자원이 아니다.** 차량 재배치 제어의 발전은 상위의 수요 예측/용량 배분과 하위의 차량 단위 실행을 분리하는 방향을 제공한다. Beojone et al. (2024, Transportation Research Part C) https://doi.org/10.1016/j.trc.2024.104717
5. **고정 분할의 승자 하나를 고르기보다 조건부 승자를 검증한다.** 다목적 시뮬레이션 선택 및 입력 불확실성 연구는 비용과 정시율을 하나의 임의 가중치로 축약할 필요가 없음을 보여주는 방법론을 제공한다. Andradóttir & Lee (2021, European Journal of Operational Research; EJOR) https://doi.org/10.1016/j.ejor.2020.10.021 ; Wu, Wang & Zhou (2024, Operations Research) https://doi.org/10.1287/opre.2022.2375 ; Keslin et al. (2025, Operations Research) https://doi.org/10.1287/opre.2023.0378

**실제 29대의 최적 U/A/F 분할과 비용·정시율 동시 개선폭: not found.** 이번 보고서는 기존 보고서의 일반 대기행렬 정리와 합성 DES를 다시 작성하지 않는다. 추가 논문과 자체 수학적 반례 계산, 29대 고정의 유체 용량 스크리닝, 새 실험 팔을 제공한다. 실제 TAKT 엔진은 실행하지 않았다. 따라서 운영 권고와 검증된 성과를 구분한다.

### 근거 분류

- [정리] 해당 모델 가정 안에서 성립하는 분석 결과.
- [수치] 논문 내 수치 실험 또는 관측 결과. 다른 산업에 그대로 이식 금지.
- [구현] 공개 시스템·코드·공식 문서에서 확인한 기능.
- [내부] 사용자 제공 맥락, 프로젝트 브리프 및 기존 X007 보고서. 실제 공장 실측을 의미하지 않는다.
- [유도/제안] 이 보고서에서 새로 유도한 식, 계산, 가설 또는 실험 계약. 함께 적은 문헌은 발상의 근거이며 해당 문헌이 TAKT 결과를 발표했다는 뜻은 아니다.
- [not found] 필요한 원자료, 정확한 조건, 실행 코드 또는 결과를 확인하지 못했다는 뜻. 부존재의 증명은 아니다.

## 1. 기존 보고서와의 경계, 검색·원문 검증

GitHub 플러그인으로 master의 기존 파일을 읽었다. 확인한 blob SHA: 179b2509f06f8efe3d38921bfd276f094d84ebe4. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md

기존 보고서 §2~7은 U/A 자격, M/M/c·Erlang C, M-model 정적 LP, 고전적 제한 유연성, Cao–Chen–Legros의 결과, 사람의 노력 선택, 29대 합성 실험, 원장 보존 및 paired 비교를 이미 다룬다. 해당 출처와 표는 가능한 한 반복하지 않는다. 이 보고서의 질문은 “그 다음에 무엇을 더 알아야 하는가?”이다.

검색 축: bipartite matching/Braess paradox, nonpreemptive capacity rationing, inpatient clustered overflow, ambulance relocation, hierarchical MPC, cloud quota and reservation, reinforcement learning for queueing networks, multiobjective ranking and selection, contextual selection, fleet simulation. 영어 논문 및 공개 기관 자료를 우선했고, 2021~2026년 출판 또는 online-first 상태를 확인했다. 체계적 문헌고찰의 완전성은 주장하지 않는다.

| 출발 자료(기존 조사와 공통) | 재확인 결과와 이번 사용 범위 |
|---|---|
| Cao, He, Huang, Liu (2021, Operations Research 69(6), 1866–1885), To Pool or Not to Pool: Queueing Design for Large-Scale Service Systems | DOI https://pubsonline.informs.org/doi/10.1287/opre.2019.1976 ; 저자 공개 원문 https://yunanliu.wordpress.ncsu.edu/files/2020/12/opre.2019.1976.pdf 확인. 기존 분석을 반복하지 않고 지표/가정 비교의 출발점으로만 사용. |
| Chen & Dong (2024, Queueing Systems 108, 415–474), Managing Flexibility: Optimal Sizing and Scheduling of Flexible Servers | Columbia 공개 원문 https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; DOI https://doi.org/10.1007/s11134-024-09926-x . 서론 및 M-model 가정 재확인. 유연 서버의 추가 인건비 또는 느린 서비스, 확정/불확정 도착률, 이탈 비용이 있는 모형임. |
| Legros, Jouini & Dallery (2015, International Journal of Production Economics 159, 192–207), A flexible architecture for call centers with skill-based routing | https://www.sciencedirect.com/science/article/pii/S092552731400303X 직접 열기 403. 출판사 초록 https://www.sciencedirect.com/science/article/abs/pii/S092552731400303X ; DOI https://doi.org/10.1016/j.ijpe.2014.09.025 . 비대칭 서비스 요구와 제한 유연성의 관계 재확인. 전문·정확한 경계표는 not found. |

신규 근거 중 Hillas et al.의 Springer HTML 원문(§2, §5.1)과 Shakeri et al.의 공개 PDF(§3, §6, Tables 5, 14–20, 26–29)를 열람했다. Cao·Chen 및 Shakeri PDF의 페이지 이미지 확인도 시도했으나 cache miss가 발생했다. 표와 식은 검색 서비스에서 제공한 PDF 추출 텍스트에 근거한다. 일부 Elsevier 논문은 원문 직접 열기가 403이어서 출판사 검색 색인에 제공된 초록·본문 일부만 사용한다. 전문을 보지 못한 논문의 결과 범위/숫자는 임의 보완하지 않는다.

## 2. 이웃 분야의 문제를 같은 좌표계에 놓기

[내부] 우리 판은 허브/상류 부품공장/조립공장의 투어 단위 배차, 차량 29대, 30초/틱, Leipzig 24,780틱(206.5시간, 약 8.604일), 재료 부족 정지 및 완료 시 지각 비용을 포함한 원장이다. 원래 프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28, 공개 URL not found), 기존 X007 §2, §7 참조. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md

| 분야 | 서버와 작업 | 유연성의 가치 | 유연성의 대가 / 이식 제한 |
|---|---|---|---|
| 병원 병상 | 병상·전문 병동, 환자 | 정규 병동 포화 시 다른 병동 활용 | 전문 인력·치료 효율·의료 질. 의료 효과 자체는 차량 모델과 무관. Shakeri et al. 2023 https://doi.org/10.1016/j.cie.2022.108810 |
| 병원 병상 클러스터 | 부서별 전용 병상과 클러스터 공유 병상 | 클러스터 내 초과수요 흡수 | 간호·거절·부서 구성 비용을 동시에 최적화. 우리 주문은 거절하지 않음. Gong et al. 2022 https://doi.org/10.1016/j.cor.2022.106021 |
| 응급차 | 구급차, 공간상의 긴급 호출 | 남은 지역 커버리지 유지 | 이동 중에는 다른 지역 호출에 즉시 대응 불가. 생존율 목적은 우리 원장으로 대체할 수 없음. Ridler et al. 2022 https://doi.org/10.1016/j.ejor.2021.07.038 |
| 승차 호출 | 차량, 시공간 OD 수요 | 위치 불균형 해소와 미래 요청 대응 | 승객 이탈·요금·도시 혼잡은 별도 모델. 여기서 pooling은 승객 합승이 아니라 배차 자원 공유를 의미. Beojone et al. 2024 https://doi.org/10.1016/j.trc.2024.104717 |
| 클라우드 | CPU·메모리 등 제한 자원, 작업 | 기본 quota와 잉여 quota 차용 | 작업 선점·자동증설·거절 기능을 트럭에 이식 금지. Kubernetes Kueue https://kueue.sigs.k8s.io/docs/concepts/cohort/ |
| 대기행렬 제어 | 서버, 고객, 호환 간선 | 수요 불확실성 대응 및 매칭 보상 | 규칙에 따른 경합·대기 악화, 서비스시간과 목표 이질성. Hillas et al. 2024 https://doi.org/10.1007/s11134-024-09903-4 |
| 통계·시뮬레이션 선택 | 설계 대안, 반복 실험 | 제한 실험 예산으로 좋은 대안 식별 | 입력 분포와 시드 오차를 구분해야 함. Andradóttir & Lee 2021 https://doi.org/10.1016/j.ejor.2020.10.021 |

[유도/제안] U는 부품 생산을 위한 상류 목적지, A는 조립 목적지, mixed는 합법적으로 생성된 혼합 투어다. E_vj(t)는 물리·법적 자격, P_vj(t)는 정책상 허용 자격이다. mixed의 분류, 후보 투어 묶음과 법적 상태는 모든 팔에서 동일하게 유지한다. 트럭의 다음 투어 수락 가능 시점, 출발 위치, 도크 시간창, 적재·예약·휴식 상태는 실시간 가용성의 핵심 상태로 둔다. 위 매핑은 프로젝트에 대한 제안이며 의료/컴퓨팅의 공식 분류가 아니다.

핵심 구별:

- 자격(eligibility): 어떤 일을 할 수 있는가.
- 전용(home/dedication): 어떤 수요군을 기본 담당하는가.
- 보호(reservation/rationing): 다른 수요가 생기기 전에 얼마나 용량을 남기는가.
- 위치(locality): 실제로 도착하여 서비스할 수 있는가.
- 배차(dispatch): 현재 가능한 선택 중 누구에게 무엇을 맡기는가.

실행 가능한 풀의 간선은 $E_{vj}(t)P_{vj}(t)=1$인 경우다. 하나의 차량은 하나의 상태, 하나의 투어에만 속한다. 전용화가 비용을 절약하는 것인지, 예약이 긴급 서비스 목표를 지키는 것인지, 지역 홈이 빈 이동을 줄이는 것인지 별개의 요인으로 검증한다. 이 설계는 다음 신규 논문의 역할을 구별해 응용한 것이다: https://doi.org/10.1287/opre.2020.2027 ; https://doi.org/10.1287/msom.2021.0106 ; https://doi.org/10.1016/j.trc.2024.104717 .

## 3. OR 및 경제학: 2021~2024년 매칭 그래프 연구에서 얻은 강한 반례

### 3.1 매칭 보상과 대기시간의 Pareto 관계

Philipp Afèche, René Caldentey, Varun Gupta (2022; online 2021), On the Optimal Design of a Bipartite Matching Queueing System, Operations Research 70(1), 363–401. https://doi.org/10.1287/opre.2020.2027 ; 출판사 https://pubsonline.informs.org/doi/10.1287/opre.2020.2027 .

[정리/수치] FCFS-ALIS(호환 작업 중 가장 오래 기다린 작업, 여러 유휴 호환 서버 중 가장 오래 유휴였던 서버)를 고정하고 서비스 호환 구조를 설계한다. 고객 대기와 고객–서버 매칭 보상의 두 목적을 함께 본다. 중부하에서 CRP(complete resource pooling) 부분계와 이들을 잇는 DAG로 구조를 분석하고, 매칭 보상을 위한 QP 근사를 사용한다. 출판사 초록의 수치 실험에서는 98% 초과의 인스턴스에서 정확 보상과 QP 근사의 상대 오차가 2% 미만이라고 보고한다. 그 값은 이 논문의 생성 인스턴스에 한정된다. 모든 경우의 오차 상계, 차량 운송 원장에 대한 오차 상계는 not found.

[유도/제안] 차량 $v$가 요청 $j$를 수행할 때의 실제 장부 절감 추정 $r_{vj}$를 매칭 가치로 두고, 정적 그래프마다 다음 벡터를 비교할 수 있다.

$$
(\mathbb E[W_U],\mathbb E[W_A],\mathbb E[C_{\mathrm{orig}}],- \mathbb E[O]).
$$

$W_i$: 운송 요청 대기[틱], $C_{\mathrm{orig}}$: 원래 장부 비용[비용단위], $O$: 작지 정시율[비율]. 논문의 매칭 보상은 TAKT의 비선형 BOM/후속 작지 비용과 동일하지 않다. 단일 투어 보상의 단순 합이 전체 판 비용 절감이라고 가정하지 말고 최종 비용은 전체 paired 실행으로 재평가한다.

### 3.2 새로 확인한 부정적 풀링 결과: 전략적 인간이 없어도 성립

Lisa Aoki Hillas, René Caldentey, Varun Gupta (2024), Heavy traffic analysis of multi-class bipartite queueing systems under FCFS, Queueing Systems 106, 239–284. 공개 원문 https://link.springer.com/article/10.1007/s11134-024-09903-4 ; https://doi.org/10.1007/s11134-024-09903-4 .

[정리] 이 논문은 클래스별 독립 Poisson 도착, 서버에 따라 달라지는 지수 서비스율(고객 클래스 자체에는 의존하지 않음), 고정 FCFS-ALIS, 정상상태 conventional heavy traffic(서버 수 고정, 부하가 1에 접근)에서 성과를 분석한다. 도착 벡터가 중부하 한계에 접근하는 방향이 달라질 때 매칭 확률의 극한은 같을 수 있지만 대기시간의 극한이 달라진다. §5.1, Fig. 6, 식 (15)에서 간선 추가가 대기를 증가시키는 Braess 유사 반례를 직접 제공한다.

두 클래스, 두 서버의 한계 도착률 및 서비스율 $\Lambda=\mu=(1,1)$, 여유 방향 $\gamma=(\gamma_1,\gamma_2)>0$. D는 각각 하나의 전용 서버, N은 서버 1이 클래스 1만, 서버 2가 두 클래스 모두 서비스한다. 논문의 중부하 스케일 평균 대기는

$$
\overline W^{D}=\frac12\left(\frac1{\gamma_1}+\frac1{\gamma_2}\right),\qquad
\overline W^{N}=\frac1{\gamma_1+\gamma_2}+\frac1{2\gamma_2}.
$$

따라서

$$
\overline W^{D}-\overline W^{N}=\frac{\gamma_2-\gamma_1}{2\gamma_1(\gamma_1+\gamma_2)}.
$$

$\gamma_i$는 도착률이 한계에 접근하는 방향의 여유 계수이며, 값은 논문 스케일의 정규화된 대기 단위다. 실제 트럭-틱과 같지 않다. 다음은 위 논문 식에 숫자를 대입한 자체 계산이며 논문의 실측값이 아니다.

| $\gamma_1,\gamma_2$ (가정) | D 스케일 평균 대기 | N 스케일 평균 대기 | N의 D 대비 변화 |
|---|---:|---:|---:|
| 1, 2 | 0.7500 | 0.5833 | -22.22% |
| 1, 1 | 1.0000 | 1.0000 | 0% |
| 2, 1 | 0.7500 | 0.8333 | +11.11% |
| 4, 1 | 0.6250 | 0.7000 | +12.00% |

이 반례는 고객과 서버의 전략적 행동이 없다는 점에서 자동 배차 트럭에 특히 중요한 **구조적 주의사항**이다. 다만 N은 단방향 추가 간선이지 29대 완전 공용과 동일하지 않다. 논문 자체도 제약 없이 메뉴를 설계할 수 있고 단일 CRP를 유도하면 중부하 평균 대기 최소화가 가능함을 밝힌다. 따라서 “풀링은 항상 나쁘다”라는 결론 역시 틀리다. 실제 29대에서 같은 % 악화: not found. 출처는 모두 위 §5.1 식 (15) 및 §7이다.

[제안] 기존 full pool P0의 배차 함수를 그대로 둔 채 간선을 하나씩 열고 닫는 graph ablation을 시행하자. 예: 양방향 공유 M, U→A만 허용하는 N_UA, A→U만 허용하는 N_AU, 완전 전용 D, 완전 공용 F. 두 클래스의 offered workload와 유효 서비스 여유의 방향을 함께 기록하면 “공유 허용 횟수 증가” 자체가 개선이라는 오판을 피할 수 있다.

### 3.3 연결을 덜어도 공용에 근접하는 조건과 그 한계

Daan Rutten, Debankur Mukherjee (2023; online 2022), Load Balancing Under Strict Compatibility Constraints, Mathematics of Operations Research 48(1), 227–256. https://doi.org/10.1287/moor.2022.1258 .

[정리] 고정 이분 호환 그래프 위에서 도착 작업이 무작위 적격 서버 d개(d≥2)를 뽑아 가장 짧은 큐를 선택하는 모형이다. 저자들의 proportional sparsity 조건에서 희소 그래프도 완전 연결 시스템과 같은 평균장 성능에 점근적으로 접근할 수 있다. 특정 무작위 그래프는 완전 이분 그래프 대비 차수를 거의 $N/\ln N$ 배 줄이는 구성을 제공한다(출판사 초록).

이 조건은 많은 큐·서버의 점근 성질이다. 29대 중 공유 3대 또는 5대를 보증하는 계산식이 아니다. 특히 트럭은 대기열이 서버별로 존재한다는 가정부터 다르다. 이전 조사에서 다룬 고전적 expander 결과를 반복하지 않고, 이번에는 **희소 간선과 실제 선택 규칙을 한꺼번에 평가할 것**만 차용한다.

### 3.4 경제학·행동 모형과 자동 트럭의 구별

기존 조사에는 전략적 서버의 노력 선택(Armony, Roels & Song, 2021, Operations Research) https://doi.org/10.1287/opre.2020.2004 과 전략적 고객의 참여/이탈(Sunar, Tu & Ziya, 2021, Management Science) https://doi.org/10.1287/mnsc.2020.3663 이 포함돼 있다. 이번 조사에서는 이 효과 크기를 재인용하지 않는다.

새로운 인사이트는 두 가지다. 첫째, §3.2의 반례는 전략적 행동을 필요로 하지 않는다. 둘째, 선택권을 가진 승객과 외생 수요가 고정된 공장 주문은 다르다. 예를 들어 Haiyuan Chen, Xinyang Wang, Ruijie Li, Yuanyuan Li, Xiaobo Liu (2026, Transportation Research Part E 215, 105087), Joint dispatching and relocating for dual-service autonomous ride-hailing fleets with rational passenger choice, https://doi.org/10.1016/j.tre.2026.105087 의 출판사 초록은 Express/Premium 두 차량 유형과 합리적 승객 선택을 함께 모델링하고 차량 구성에 따라 이윤이 비단조적일 수 있다고 보고한다. 그 이윤은 선택·거절·가격이 없는 우리 시스템과 다르며 최적 구성 수치 및 전문은 not found.

우리 차량은 자동 규칙이 배차하므로 사람의 소유감, 노력 변화, 임금 인센티브 또는 주문 이탈을 기본 모형에 도입할 이유가 없다. 실제 사람이 운전하더라도 사용자가 정의한 운행/휴식 시간과 실제 작업에 따라야 한다. 별도 행동 모형을 검증한다면 X007의 고정 외생 수요 실험과 분리한다.

## 4. 병원과 비선점 예약: 전용성보다 예약을 직접 제어한다

### 4.1 신규 실증적 입력 기반 연구: 병상 클러스터

Xuran Gong, Xiuxian Wang, Liping Zhou, Na Geng (2022), Managing hospital inpatient beds under clustered overflow configuration, Computers & Operations Research 148, 106021. https://doi.org/10.1016/j.cor.2022.106021 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0305054822002519 .

[논문/초록] 전용과 완전 공유의 중간 구조인 클러스터 초과수요 배치를 제안한다. 각 부서 전용 병상 및 클러스터 내부 공유 병상을 두고 부서의 그룹화와 병상 배분을 혼합정수 확률 계획으로 최적화한다. 거절, 대기, 간호, 클러스터 구성 비용을 포함하고 실제 Shanghai 공공병원 자료에 기반한 사례 연구를 수행한다. 후보를 고르는 방법은 niching genetic algorithm, adaptive hyperbox local search 및 순차 시뮬레이션 예산 배분을 결합한다. 자세한 비용 개선율·병상 수·실행 코드·원자료: not found(직접 전문 403, 출판사 초록 및 section snippets 확인).

[제안] 상류/조립 2클래스 안에 지역/도크/투어 호환성이 크게 다르면 소규모 클러스터를 후속 대안으로 둘 수 있다. 하지만 우선 X007의 U/A 두 클래스 정의와 29대를 고정하고, 클러스터 추가는 별도 실험으로 한다. 의료 환자 거절 비용을 주문 삭제 방식으로 모방하지 않는다.

### 4.2 수치와 정확해를 함께 제공한 병원 연구

Mahdi Shakeri, Babak Haji, Leily Farrokhvar (2023; online 2022-11-15), A partially flexible routing strategy for assigning emergency department patients to inpatient wards, Computers & Industrial Engineering 176, 108810. DOI https://doi.org/10.1016/j.cie.2022.108810 ; 공개 PDF https://www.sciencedirect.com/science/article/pii/S0360835222007987/pdf .

[정리/수치] §3의 기본 모델은 두 환자 클래스와 두 병상군, 도착률 $\lambda_i$, 기본 서비스율 $\mu_i$, 타 병동 처리율 $\alpha\mu_i$($0\le\alpha\le1$)이다. 정상 병동이 모두 점유되고 다른 허용 병동에 유휴 병상이 있을 때만 overflow한다. Matrix Analytic 및 PGF 접근으로 분석하고, 이를 여러 병동 간 제한 순환형 연결 설계(TSP-based)로 확장한다. 이 연구의 두 병동 단방향 overflow 기본형과 두 전용+공유 트럭군 M-model은 별개의 그래프다.

§6.2의 시뮬레이션 기본값(Table 14): 병상 45, 30, 44, 42, 24개(합계 185), 일일 도착률 6.9, 6.5, 7.0, 7.2, 6.0; 평균 서비스 기간 6.0, 3.9, 4.9, 5.1, 3.7일. 기본 지수 서비스 및 $\alpha_{ij}=0.95$, 600일 실행과 30일 warm-up을 명시한다. 연구 목적은 정상상태 boarding time(BT), 입원 결정부터 ED에서 병동으로 물리적으로 이동할 때까지 걸린 시간이다. 다음은 PDF Tables 15, 20의 일부 수치를 시간 단위로 정리한 것이다.

| 정책 | 기준 수요 전체 BT [h] | 수요 +10% 전체 BT [h] |
|---|---:|---:|
| 전용 | 11.499 | 18.600 |
| 완전 유연 | 0.117 | 5.341 |
| 제한 순환(TSP) | 0.410 | 7.125 |
| TSP + CR(+1) | 1.105 | 8.742 |
| TSP + CR(+2) | 1.440 | 9.383 |
| TSP + CR(+3) | 2.502 | 11.527 |
| 병상 10% 증설 | 2.382 | 10.519 |

[유도] 전용에서 완전 유연으로 얻을 수 있는 BT 감소 중 제한 유연이 얻은 비율:

$$
\eta=\frac{BT_D-BT_M}{BT_D-BT_F}.
$$

기준 조건 $\eta=(11.499-0.410)/(11.499-0.117)\approx97.43\%$; 수요 +10% 조건 $\eta=(18.600-7.125)/(18.600-5.341)\approx86.55\%$. 분모는 전용 대비 완전 유연의 BT 절감[h]; 값은 위 표 자체 계산이다. 97.4% 효용을 얻었다고 해서 완전 유연보다 절대 대기가 낮은 것은 아니다. 기준에서 부분 유연 BT는 0.410h, 완전 유연은 0.117h다. 특히 포화도가 상승할 때 그 차이는 커질 수 있다.

[논문 수치/부정 결과] 저자들은 $\alpha=0.95$ 기본 조건에서는 예약 병상을 늘리면 오히려 BT가 증가한다고 보고한다. 반면 타 병동 서비스 저하가 충분히 커진 실험($\alpha\le0.80$)에서는 일부 예약이 도움이 될 수 있다고 §6.2.2에서 논의한다. 이것은 특정 시뮬레이션 조건의 전환점이지 차량의 0.80 임계값이 아니다. 실제 병상/운송 공통 비용 개선폭: not found. 원문: https://www.sciencedirect.com/science/article/pii/S0360835222007987/pdf .

### 4.3 2025년 용량 제한(CR) 이론: 비선점 작업의 긴급 용량 보호

Opher Baron, Tianshu Lu, Jianfu Wang (2025), Capacity Rationing in Multiserver, Nonpreemptive Priority Queues, MSOM 27(4), 1107–1125. https://doi.org/10.1287/msom.2021.0106 ; 기관 공개 레코드 https://scholars.cityu.edu.hk/en/publications/capacity-rationing-in-multiserver-nonpreemptive-priority-queues/ .

[정리/논문 수치 결과의 범위] 두 클래스 비선점 M/M/c에서 낮은 우선순위 고객은 유휴 서버 수가 CR 수준 $k$를 초과할 때만 직접 서비스 시작 가능하다. 같은 서비스시간에서는 비퇴화 CR 수준이 큰 서버 수에서 $O(\sqrt c)$를 넘지 않는다는 점근 결과를 제시한다. 클래스별 서비스율이 다른 경우 Markov chain 분해의 정확해를 제시하고, 적절한 CR이 높은 우선순위 대기를 크게 줄이면서 낮은 우선순위 대기에 미치는 영향을 제한할 수 있음을 논의한다. 출판사 초록 및 기관 레코드 확인; 수치표별 정확한 대기시간과 29대 최적 k: not found.

[유도/제안] 트럭 수 $c=29$에서 $\sqrt{29}\approx5.385$는 오직 실험 범위 아이디어다. 점근 차수는 상수나 최적 정수 k를 주지 않는다. 특히 차량의 물리 자격, 위치와 일정에 따라 즉시 도착 가능 대수가 달라지므로 단순히 5대를 놀게 하라는 권고가 아니다.

실험 팔 V(k): 모든 물리적으로 적격인 트럭은 공용 풀에 남긴다. $b_A(t)$는 향후 $\tau_A$틱 이내 조립 긴급 투어에 투입 가능한, 유일한 트럭 ID의 수이다. U의 정상 투어 후보 j가 시작할 경우의 예상 값 $b_A^{(-j)}(t)$를 계산해 다음 조건을 검사한다.

$$
P_{vj}^{V(k)}(t)=
\mathbf1\{b_A^{(-j)}(t)\ge k_A(t)\}
$$

단, 긴급 조립 수요가 확정되지 않아도 보호 비용을 기록하고, U의 재료 부족이 downstream A의 정지를 유발하는 경우 긴급도를 다시 평가한다. 반대 방향 V_U(k)도 시험한다. 이 식은 제안이며 논문에서 제시한 규칙의 직접 최적성은 주장하지 않는다.

권장 비교: k=0,1,2,3,4,5,6을 탐색 가정으로 둔다. 공유군 0~6대의 후보와는 다른 차원이다. 동시에 여러 예약을 가동하면 동일 차량을 양쪽에 이중 보장할 수 없도록 아래의 합계 조건을 적용한다. 두 클래스의 지연 목표를 별도로 검증한다.

### 4.4 2026년 예약 서버+온디맨드 서버 연구: 채택할 것과 채택하지 않을 것

Zhichao Feng, Milind Dawande, Ganesh Janakiraman, Anyan Qi (2026-09-21 online), Service Systems with On-Demand and Reserved Servers, MSOM, articles in advance. https://doi.org/10.1287/msom.2024.1504 ; 장문 working paper 레코드 https://papers.ssrn.com/sol3/Delivery.cfm/4735928.pdf?abstractid=4735928&mirid=1 .

[정리의 범위] 출판사 초록은 사전 예약 서버 수와 실시간 온디맨드 서버 수의 비용·대기 최적화에 임계값 bang-bang 제어를 제시하며, 고정 전환 비용 및 준비 지연이 있는 확장에는 periodic tracking 정책의 점근 최적성을 보고한다. 세부 정리의 정확한 조건·비선점 확장 수치: not found. 2025년 저자 발표는 비선점과 선점 모드의 다른 정책을 설명하므로 두 모드의 최적성 주장을 혼합하지 않는다: https://www.bschool.cuhk.edu.hk/events/service-systems-with-on-demand-and-reserved-servers/ .

[제안] TAKT에서는 “온디맨드”가 외부 차량 추가를 의미하지 않는다. 이미 있는 29대 안에서의 F 사용 허가만 의미한다. 일정 기간 제어를 갱신하거나 전환 지연을 고려한다는 아이디어만 차용한다. 대기열이 크면 외부 서버를 고용해서 전부 해소하는 bang-bang 규칙을 적용하면 29대 고정 조건을 깨뜨린다. 장부에 가상 고용비를 추가하는 것도 금지한다.

## 5. 클라우드·분산 컴퓨팅: quota와 차용을 데이터 구조로 구현하기

### 5.1 Kubernetes Kueue의 공식 구성

[구현] Kubernetes SIG Scheduling의 Kueue 공식 문서(조사일 기준 확인, 동적 문서): ClusterQueue의 nominalQuota, borrowingLimit, lendingLimit와 공유 Cohort를 사용해 물리적으로 한정된 자원에 예약·차용·대여 한도를 둔다. https://kueue.sigs.k8s.io/docs/concepts/cohort/ ; https://kueue.sigs.k8s.io/docs/tasks/manage/administer_cluster_quotas/ ; API https://kueue.sigs.k8s.io/v0.20/docs/reference/kueue.v1beta2/ ; 공개 소스 https://github.com/kubernetes-sigs/kueue .

공식 문서의 CPU 예시는 두 ClusterQueue에 nominalQuota 9 및 12, 전자의 borrowingLimit 6을 설정한다. 총 nominal quota가 21인 조건에서 첫 번째의 차용 한도는 최대 6이지만, 두 번째에 실제 미사용 자원이 있어야 한다. 9+12+6=27 CPU가 되는 것이 아니다. 이는 제품 문서에 나온 예이지 비용/지연 연구의 실측값은 아니다.

[유도/제안] 차량용 구현의 최소 구조:

$$
n_U+n_A+n_F=29,\qquad x_U(t)+x_A(t)+x_F^{idle}(t)=n_F
$$

위 식은 F 차량 전부가 각각 U/A 점유 또는 미점유 상태로 분류되는 경우의 회계 불변식이다. 미점유는 반드시 가용을 의미하지 않는다. 별도 $x_F^{unavailable}$를 두면

$$
x_U+x_A+x_F^{available}+x_F^{unavailable}=n_F.
$$

여기서 점유 차량은 진행 중 투어에 배정된 ID의 수이며 unavailable은 투어 점유와 중복되지 않는 휴식/고장/기타 불가 상태다. 각 ID가 하나의 분류에만 들어가도록 이벤트 전이 우선순위를 명시한다.

공용 29대 위 가상 quota 모델은 $q_U+q_A+q_F=29$의 명목 슬롯을 두고 다음의 차용 제한으로 실현할 수 있다.

$$
0\le y_{i\leftarrow j}(t)\le\min\{L_j(t),B_i(t),[q_j-z_j(t)]^+\}
$$

$i,j\in\{U,A,F\}$, $z_j$: j의 현재 점유 슬롯 수, $L_j$: j의 대여 한도, $B_i$: i의 차용 한도. $[x]^+=\max(x,0)$. 여러 수취 클래스에 대해 $\sum_i y_{i\leftarrow j}\le[q_j-z_j]^+$, 여러 제공 클래스에 대해 $\sum_j y_{i\leftarrow j}\le B_i$를 별도 적용한다. 실제 차량 할당은 이 가상 quota와 E 자격 제약을 모두 통과한 ID 단위 원자 거래로 한다.

이것은 실시간 제어와 회계의 이식이지 Kubernetes 실행 코드를 물류 엔진에 넣는다는 뜻은 아니다. Kueue의 CPU 메모리·선점/회수·자동 확장 기능과 트럭의 물리적 비선점 제약은 다르다. quota 회수는 진행 중 투어를 취소하는 것이 아니라 다음 합법적 배차 가능 시점에만 발생해야 한다. 부품 미배송이나 법적 휴식을 비용 절감 수단으로 삼지 않는다.

### 5.2 자동 확장 연구는 왜 그대로 이식할 수 없는가

Konstantinos Psychas, Javad Ghaderi (2022), A Theory of Auto-Scaling for Resource Reservation in Cloud Services, Stochastic Systems 12(3), 227–252. https://doi.org/10.1287/stsy.2021.0091 .

[정리] 다수 서버와 작업 유형별 CPU·메모리 자원 예약/배치를 다루며, 요청의 승인·거절을 허용하는 대규모 loss model에서 제안 예약 정책의 점근 보상 보장(최적의 적어도 1/2, 특정 단조 조건 아래 적어도 $1-1/e$)을 보고한다(출판사 초록). 이는 지각을 허용하면서 모든 외생 주문을 보존하는 29대 물류의 보장과 무관하다. 클라우드 자원 자격을 추적하는 방식과 수요에 따라 사전 슬롯을 조정하는 발상만 적용한다.

## 6. 공간 제어: 공유 차량을 어디에 둘 것인가

### 6.1 EMS: 지역 커버리지와 실시간 재배치

Samuel Ridler, Andrew J. Mason, Andrea Raith (2022), A simulation and optimisation package for emergency medical services, EJOR 298(3), 1101–1113. https://doi.org/10.1016/j.ejor.2021.07.038 . 공개 Julia 코드 https://github.com/uoa-ems-research/JEMSS.jl .

[구현] JEMSS의 README에는 Auckland 예제, 차량·호출·기지·도로망 입력, 구성 XML, 통계 출력과 애니메이션이 설명돼 있다. 공개 벤치마크를 이용해 운영 정책을 비교할 수 있다. 실제 실행은 하지 않았다. 29대 U/A/M 구조와 원래 비용 장부를 지원하는 예제: not found.

[제안] 우리 실시간 상태에서 서비스 목표를 다음과 같이 커버리지로 바꿔 계측한다.

$$
a_{vi}(t,\tau)=\mathbf1\{\text{차량 }v\text{가 합법적으로 }\tau\text{틱 이내 클래스 }i\text{의 대표 긴급 후보에 도착 가능}\}.
$$

이는 요청별 대표 목적지가 있는 진단이며 실제 배차 자격은 E로 다시 검사한다. $b_i=\sum_v a_{vi}$를 각각 구할 수 있지만 $b_U+b_A$는 실제 가용 차량 수가 아니다. 동일 차량이 양쪽에서 가능할 수 있기 때문이다. 실제 보호 가능한 수를 동시에 계산하려면

$$
z_{vi}\in\{0,1\},\quad z_{vi}\le a_{vi},\quad \sum_i z_{vi}\le1,\quad \sum_v z_{vi}\ge k_i
$$

의 feasibility를 검사한다. 요청별 적격 행렬과 도크 동시 처리 제약을 넣으면 더 강한 최대 매칭 검사가 된다. $k_i$는 보호 수[대], $\tau$는 도달 시간 목표[틱]. 두 클래스 보호를 동시에 달성할 수 없는 경우, quota 숫자만 충족된 것으로 보지 않는다.

응급차 분야의 서비스 커버리지 목표, 병원 이동·환자 우선순위·생존함수를 그대로 넣지 않는다. 배차 후 공장 재고와 작지 납기 영향은 기존 모델을 사용한다.

### 6.2 2024년 차량 제어: 상위 MPC와 하위 실행을 분리

Caio Vitor Beojone, Pengbo Zhu, Isik Ilber Sirmatel, Nikolas Geroliminis (2024), A hierarchical control framework for vehicle repositioning in ride-hailing systems, Transportation Research Part C 168, 104717. https://doi.org/10.1016/j.trc.2024.104717 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0968090X24002389 .

[논문/수치] 상위는 집계 교통 모델과 model predictive control(MPC)로 지역 간 재배치량을 산출하고, 중간 계층은 차량 단위 할당, 하위는 지역 내 커버리지 최적화다. Shenzhen Futian/Luohu의 1,858 교차로·2,013 도로 구간을 3지역으로 구분한 agent-based case study를 제시한다. 출판사에 노출된 §4 및 Fig. 12 설명에서 전체 제어의 승객 탑승 주행거리 비중 70%, 무제어 55%를 보고한다. 해당 지표 비교는 지역 내부 재배치 VKT를 별도로 제외한다는 점에 유의한다. 전용/공용 29대 비교가 아니며 우리 빈 복귀 시간 비중과 분모도 다르다. 전체 원문 직접 열기 403; 위 내용은 출판사 검색 색인의 §3, §4 본문 발췌 및 저자 기관 서지에서 확인했다. 기타 수치 및 정확한 재현 코드 not found. https://research.unsw.edu.au/people/dr-caio-vitor-beojone/publications

[유도/제안] 29대 규모에서는 복잡한 도시 MFD를 먼저 도입할 필요는 없다. 다음처럼 2계층부터 구현 가능하다.

- 상위: 시각 t에서 향후 h틱의 상류/조립 투입 필요량, 다음 가용 차량, 도크 정체, 예상 라인 정지를 예측하여 보호량과 F 이동 명령을 결정.
- 하위: 실제 차량별 E, 투어·적재·법적 상태를 이용해 실행 가능한 배차만 선택. 예측과 실제 불일치는 다음 재계획에서 보정.

상위의 예시 제약:

$$
f_i(t+h)=f_i(t)+\sum_{j\ne i}r_{ji}^{arr}(t,t+h)-\sum_{j\ne i}r_{ij}^{dep}(t,t+h)+u_i(t,t+h)-d_i(t,t+h).
$$

$f_i$: i 지역의 즉시 가용 차량 수, $r^{arr},r^{dep}$: 재배치 도착/출발 수, $u_i,d_i$: 배차 완료 후 가용 전환/새 투어 점유 수. 이동 중 차량은 별도 상태 $f_{transit}$에 기록한다. 차량 회계의 가용·투어·재배치·휴식·고장 등 서로 배타적 상태의 총합은 29여야 한다. U/A가 지역이 아닌 작업 클래스이므로 실제 위치를 먼저 매핑하거나 도크 그룹을 별도 상태로 둔다.

실시간 후보 점수는 “현재 요청이 급하다”와 “다음 요청에 이 차량이 필요하다”를 분리한다. 아래 $J^{hold}-J^{send}$는 동일 원장을 쓰는 예측 절감의 정의일 뿐, 실제 절감과 같다는 보장이 없다.

$$
G(v,j)=\widehat J_{\text{hold}}(x_t)-\widehat J_{\text{send}(v,j)}(x_t)
$$

단위는 비용단위. 대기 차원과 비용 차원을 혼합하지 않는다. 원래 운송 비용이 $\widehat J$에 이미 들어 있다면 추가 재배치 비용을 재차 빼지 않는다. 위치 보호를 점수에 넣고도 선택된 정책의 실제 성과는 동일 원장으로 평가한다.

### 6.3 최신 복합 제어 연구의 전환 마찰

Yu Bo, Zhanyou Ma, A phase-aware scheduling heuristic for sparse multi-queue multi-server service networks with switching frictions, Computers & Operations Research 196, 107711 (2026년 12월 권호 표기). https://doi.org/10.1016/j.cor.2026.107711 ; 출판사 검색 색인 https://www.sciencedirect.com/science/article/pii/S0305054826003291 .

[시점 주의] 조사일 2026-11-28에 공개 검색 색인의 초록·본문 일부를 확인했으나 권호는 2026-12이고 정확한 online-first 공개일은 not found. 따라서 이 논문은 “2026년 말 확인된 참고 후보”로만 표기하고, 조사일까지 출판이 확정된 근거 목록의 필수 전제로 삼지 않는다.

[초록/본문 발췌] MMPP(도착률이 상태에 따라 변하는 Markov-modulated Poisson process), 희소 호환 그래프, 간선별 서비스율, 재구성 비용·지연을 합친 gPAH 휴리스틱이다. 큐, 짧은 예측, 희소성, 서비스율 및 전환 비용을 점수에 넣고 극단적인 전환 마찰/약한 예측성에서 더 단순한 정책이 나은 경우도 보고한다. 보편 최적성·무한 버퍼 안정성을 주장하지 않는다. 수치표와 코드 not found. 이 자료 없이도 위 MPC와 CR의 제안은 독립적으로 성립한다.

## 7. ML 및 통계: 정책을 더 복잡하게 만들기 전에 실패 모드를 검증

### 7.1 강화학습의 실질적 이전 범위

J. G. Dai, Mark Gluzman (2022; online 2021-12-03), Queueing Network Controls via Deep Reinforcement Learning, Stochastic Systems 12(1), 30–67. https://doi.org/10.1287/stsy.2021.0081 ; 저자 공개본 https://arxiv.org/abs/2008.01644 .

[논문] 무한 상태, 비유계 비용, 장기 평균 비용을 가진 대기행렬 MDP에 PPO를 적용하는 이론과 분산 감소 추정법을 제시하며 병렬 서버와 다중 클래스 네트워크에서 휴리스틱과 비교한다. 출판사 초록에서 시험 범위의 성과 개선과 계산 가능한 최적해에 대한 근접성을 보고한다. 실제 TAKT 유한시간 원장, 차량 법적 제약 또는 29대 결과: not found.

Bai Liu, Qiaomin Xie, Eytan Modiano (2022), RL-QN: A Reinforcement Learning Framework for Optimal Control of Queueing Systems, ACM Transactions on Modeling and Performance Evaluation of Computing Systems 7(1), 2:1–2:35. https://doi.org/10.1145/3529375 ; MIT 저자 기관 레코드 https://hdl.handle.net/1721.1/145441.2 ; 공개본 https://arxiv.org/abs/2011.07401 .

[정리의 범위] 유한 부분 상태 공간에서 model-based RL, 그 밖의 상태에서는 기존 안정화 정책을 사용하는 구조를 제시한다. 해당 가정과 적절한 부분 공간 아래 평균 backlog를 최적값에 가깝게 할 수 있음을 분석한다. 우리 시스템의 안정화 보장이나 OTIF 최적성은 not found.

[제안] RL은 초기 구현 필수가 아니다. 향후 도입한다면 다음처럼 먼저 action mask 및 fallback이 있는 제한 정책을 실험한다.

$$
a_t=
\begin{cases}
\pi_\theta(x_t), &x_t\in\mathcal X_{\mathrm{covered}}\ \land\ \pi_\theta(x_t)\in\mathcal A_{\mathrm{legal}}(x_t),\\
\pi_{\mathrm{safe}}(x_t), &\text{otherwise}.
\end{cases}
$$

$\mathcal X_{\mathrm{covered}}$: 학습/검증 상태 범위, $\mathcal A_{\mathrm{legal}}$: 기존 물리·법적 제약을 모두 만족하는 행동 집합. $\pi_{\mathrm{safe}}$: 검증된 기본 배차. 단, 기본 배차의 안정성이 증명된 것은 아니므로 이름이 safe라고 안전 보장을 주장하지 않는다. 원래 비용 및 정시율을 평가하고 정책마다 계산 시간 예산을 동일하게 둔다. 미래 외생 난수를 학습 특성으로 노출하지 않는다. 평균 backlog를 낮췄다는 이유만으로 작지 정시율 개선이라고 판정하지 않는다.

### 7.2 다목적 순위·선택: 우수 후보를 과적합 없이 선별

Sigrún Andradóttir, Judy S. Lee (2021), Pareto set estimation with guaranteed probability of correct selection, EJOR 292(1), 286–298. https://doi.org/10.1016/j.ejor.2020.10.021 .

[정리/초록] 여러 목적의 유한 후보 집합에 대해 indifference-zone을 사용하는 PSSP(Pareto Set Selection Procedure)를 제시한다. 좋은 후보 보존 및 나쁜 후보 제거에 관한 세 가지 판정 형태, 독립 및 CRN으로 인한 상관 관측의 경우를 다루며, 해당 조건에서 올바른 선택의 사전 확률 보장을 제시한다. 실제 표본수·모형별 경계값은 전문 접근 403으로 not found.

Hui Xiao, Minhao Cao, Lu Zhen, Xiaofan Wang (2024), Optimal computing budget allocation for selecting the optimal subset of multi-objective simulation optimization problems, Automatica, article 111829. https://doi.org/10.1016/j.automatica.2024.111829 . [초록] 고정 계산 예산에서 Pareto rank 기반 후보 부분집합의 잘못된 선택 확률을 줄이는 예산 배분 절차를 연구한다. 우리 판의 실행 예산 절감률은 not found.

Di Wu, Yuhao Wang, Enlu Zhou (2024; online 2022), Data-Driven Ranking and Selection Under Input Uncertainty, Operations Research 72(2), 781–795. https://doi.org/10.1287/opre.2022.2375 . [논문] 새로 수집된 입력 데이터로 입력분포가 변하는 상황에서 이동평균 추정 및 순차 제거 방식을 제시한다. 서로 다른 입력분포의 결과를 무조건 같은 시뮬레이션 반복으로 합치지 않는다는 점을 차용한다.

Gregory Keslin, Barry L. Nelson, Bernardo Pagnoncelli, Matthew Plumlee, Hamed Rahimian (2025; online 2024-10-03), Ranking and Contextual Selection, Operations Research 73(5), 2695–2707. https://doi.org/10.1287/opre.2023.0378 . [논문] 공변량에 따라 좋은 시스템을 선택하는 문제, 조건부 선택의 확률 보장과 optimality gap 평가를 연구한다. 출판사에 코드/데이터 보충자료가 명시돼 있다. 우리 판에서 해당 코드가 직접 작동하는지는 not found.

[제안] 판정 대상은 전체 평균 승자뿐 아니라 context별로 분리한다. $z$는 판, 사전 측정 workload 비율, 부하, 잔차 피크 상관, 전환 비용 수준이다.

$$
\mathcal P(z)=\{k:\ \nexists \ell\text{ with }C_\ell(z)\le C_k(z),\
O_\ell(z)\ge O_k(z)\text{ and at least one strict}\}.
$$

$\mathcal P$는 비용 최소·정시율 최대의 Pareto 집합. 이는 추정 불확실성이 없는 모수의 정의다. 실제 시뮬레이션 표본에 적용할 때는 공동 불확실성 및 검증 시드 분리를 사용한다. 단일 종합 점수로 비용과 정시율 사이의 교환관계를 숨기지 않는다. 입력 불확실성(미래 수요 구성 오차)과 반복 난수 오차를 별도 기록한다.

## 8. 29대 고정: 이웃 분야에서 가져온 새로운 분석 벤치마크

기존 X007 §6에 합성 DES가 이미 있으므로 여기서는 새로운 **고정 분할의 부하 허용 경계와 동시성**, 그리고 비용 손익분기의 해석을 제공한다. 이 계산은 실제 공장 성과가 아니라 정적/시간창 유체 스크리닝이다. 근거 구조: https://doi.org/10.1007/s11134-024-09903-4 ; https://doi.org/10.1016/j.cie.2022.108810 ; https://doi.org/10.1287/msom.2021.0106 .

### 8.1 평균 차량 대수 대신 유효 차량-틱으로 LP를 확장

기존 보고서의 M-model LP를 시간창별로 일반화한다. $h$는 창 길이[틱], $a_g$는 창 내 실제 가용한 총 차량-틱을 $h$로 나눈 유효 용량[대 상당], $w_i$는 창 내 요구 작업량[차량-틱]을 $h$로 나눈 값[대 상당], $x_{ig}$는 창 내 그룹 g에서 i로 배분한 차량-틱/h[대 상당]. $\alpha_{ig}\in(0,1]$는 기준 생산적인 차량시간 대비 유효 작업 효율로 두고, 자격이 없는 간선은 x=0으로 막는다.

$$
\begin{aligned}
\min &\quad \sum_i \omega_i u_i\\
\mathrm{s.t.}&\quad \sum_g \alpha_{ig}x_{ig}+u_i\ge w_i,\\
&\quad \sum_i x_{ig}\le a_g,\quad 0\le a_g\le n_g,\\
&\quad n_U+n_A+n_F=29,\quad x_{ig},u_i\ge0 .
\end{aligned}
$$

$u_i$는 창의 미충족 작업량[대 상당], $\omega_i$는 이 분석의 미충족 작업량 가중치. 실험에서는 우선 $\omega_U=\omega_A=1$로 하여 순수 물리 결손을 본다. 이는 총비용 원장도 OTIF도 아니다. 실제 작업이 비선점이고 도크 및 BOM 제약이 존재하므로 이 유체 계산의 최적 서비스량은 실제 가능한 서비스량의 낙관적 상한이다(입력 $a_g,\alpha$가 해당 창의 상한을 표현하는 경우). $\alpha$에 도크 대기/휴식을 포함했다면 $a_g$에서 중복 감액하지 않는다.

동종 효율 및 명목 전용군이 모두 가용하다는 단순화 아래, M의 F 효율이 공통 $\alpha$이면 미충족량은 다음과 같다.

$$
u_M=\left[(w_U-n_U)^++(w_A-n_A)^+-\alpha n_F\right]^+ .
$$

이는 전용에 먼저 할당 후 남은 작업에 공유를 배분하는 정적 최적해다. 완전 공용의 무마찰 상한 $u_P=(w_U+w_A-29)^+$, 완전 전용 $u_D=(w_U-n_U)^++(w_A-n_A)^+$.

### 8.2 비대칭 수요 믹스: 동일 분할을 유지해야 실패를 볼 수 있다

[가정/자체 계산] 한 시간창 총 요구량 26대 상당(29대 명목 대비 26/29), $p=w_U/26$을 0.20, 0.35, 0.50, 0.65, 0.80으로 사전 지정한다. 실제 Leipzig 비율이나 가용성은 아니다. 공용 P=0/0/29, 전용 D=15/14/0, 부분 M=13/13/3. D와 M 모두 합계 29이며 시나리오별로 분할을 미리 알맞게 바꾸지 않는다. 무마찰 M($\alpha=1$)과 공유 전환/효율저하 M($\alpha=0.8$)는 별도 스트레스 가정이다. 0.8은 병원 연구에서 관찰된 조건을 검증값으로 전용하는 것이 아니라 자체 가정이다.

| U workload 비율 p | w_U / w_A | 공용 P 결손 | D 결손 | M, alpha=1 결손 | M, alpha=0.8 결손 |
|---:|---:|---:|---:|---:|---:|
| 0.20 | 5.2 / 20.8 | 0 | 6.8 | 4.8 | 5.4 |
| 0.35 | 9.1 / 16.9 | 0 | 2.9 | 0.9 | 1.5 |
| 0.50 | 13 / 13 | 0 | 0 | 0 | 0 |
| 0.65 | 16.9 / 9.1 | 0 | 1.9 | 0.9 | 1.5 |
| 0.80 | 20.8 / 5.2 | 0 | 5.8 | 4.8 | 5.4 |

표 단위는 모두 대 상당. 수치의 근거는 바로 위 자체 유도식이며 공장 실측 URL not found. 공용 P는 물리 전환 무마찰 상한이므로 M과 전환 비용이 다르다는 사실만으로 P의 현실 우월성/열등성을 결론 내리지 않는다. 실제 공용에서 발생하는 위치 이동, 장기 점유 및 법적 가용성 저하를 별도 계측한다. 이 표는 고정 분할이 수요 구성의 작은 오차에도 취약할 수 있다는 명시적 음성 시험이다.

일반적으로 $w_U+w_A=W$를 고정하고 $\alpha$가 동일한 M에서 결손 없는 필요충분 조건은 아래의 정적 조건들이다.

$$
w_U\le n_U+\alpha n_F,\quad w_A\le n_A+\alpha n_F,\quad
W\le n_U+n_A+\alpha n_F.
$$

따라서 p에 대한 허용 구간은

$$
\max(0,1-(n_A+\alpha n_F)/W)\le p\le \min(1,(n_U+\alpha n_F)/W)
$$

이고 마지막 총량 조건을 함께 충족해야 한다. 위 가정에서 M(13/13/3)은 $\alpha=1$일 때 p 약 0.3846~0.6154, $\alpha=0.8$일 때 약 0.4077~0.5923이다. 전용 D(15/14)는 p 약 0.4615~0.5769. 수치로 보듯 공유는 전용의 수요 구성 오차 허용 구간을 넓힐 수 있지만 물리 전환 저하는 이를 다시 좁힌다.

### 8.3 같은 평균 수요 비중, 다른 피크 동시성

[가정/자체 계산] 두 동일 길이 시간창을 생각한다. 각 창의 미충족량은 그 창의 서비스목표를 넘은 양으로 집계하고, 다음 창으로 이월할 작업의 추가 비용은 이 분석에서 모델링하지 않는다. 이는 단기 기한 workload 진단이지 DES가 아니다. 두 패턴은 두 창 총량, 각 클래스 총량 및 평균 p=0.5가 동일하다.

| 패턴 | 창1 U/A | 창2 U/A | P 결손 합 | D 결손 합 | M(alpha=1) 결손 합 | M(alpha=.8) 결손 합 |
|---|---|---|---:|---:|---:|---:|
| 교차 피크 | 16/10 | 10/16 | 0 | 3 | 0 | 1.2 |
| 동시 피크 | 16/16 | 10/10 | 3 | 3 | 3 | 3.6 |

동시 피크에서는 공유의 양쪽 초과수요가 동시에 발생한다. 예를 들어 M의 첫 창에서 각각 전용을 넘는 3+3=6을 하나의 공유 3대로 처리하므로 3대 상당이 남는다. $\alpha=.8$이면 공유 유효 용량은 2.4대 상당으로 결손 3.6. 교차 피크에서 F의 효율저하 결손은 각 0.6으로 합계 1.2다. 평균 부하 비율만으로 공유 대수를 선정할 수 없는 이유다. 실제 데이터의 피크 상관계수는 not found.

계측 시 동일 창 크기 h에 대해

$$
e_i(t)=[w_i(t)-a_i(t)]^+,\qquad
\mathrm{jointOverflow}(h)=\frac{\sum_t\mathbf1\{e_U(t)>0,e_A(t)>0\}}{\#\text{관측 창}}
$$

을 구하고, 창별 잔차의 Pearson 상관과 함께 보고한다. Pearson은 한쪽 잔차 분산이 0이면 정의하지 않는다. 동일 p에서도 교차/동시 피크 및 burst 지속시간을 분리한다. 근거는 Chen–Dong의 확정 도착률과 수요 불확실성 차용(https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf) 및 위 유체 유도다.

재현용 최소 Python(외부 패키지 불필요; 수식 검산용, 실제 엔진 아님):

~~~python
def unmet(u, a, nu, na, nf, alpha=1.):
    assert nu + na + nf == 29
    return max(0., max(0., u-nu)+max(0., a-na)-alpha*nf)

arms = [(0,0,29,1.), (15,14,0,1.), (13,13,3,1.), (13,13,3,.8)]
for p in [.20,.35,.50,.65,.80]:
    print(p, [round(unmet(26*p,26*(1-p),*a), 4) for a in arms])
for windows in [[(16,10),(10,16)],[(16,16),(10,10)]]:
    print([round(sum(unmet(u,v,*a) for u,v in windows),4) for a in arms])
~~~

### 8.4 경제적 손익분기의 해석과 정책집합 포함관계

[유도] 동일 상태, 물리 제약, 정보, 외생 입력, 원장 아래 부분 전용의 각 행동을 공용 제어가 선택할 수 있다면 $\Pi_D,\Pi_M\subseteq\Pi_P$다. 따라서 비용 최소화만 보면

$$
\inf_{\pi\in\Pi_P}E[C^\pi_{\mathrm{orig}}]\le \inf_{\pi\in\Pi_M}E[C^\pi_{\mathrm{orig}}].
$$

서비스 가드레일을 같은 방식으로 추가해도 집합 포함이 유지된다. 이 논리는 고정 FCFS 등 주어진 정책의 성과가 악화될 수 있다는 §3.2와 양립한다. 부분 전용화가 현재 구현 P0보다 좋다는 것과 가능한 모든 공용 정책보다 좋다는 것은 다른 주장이다.

paired 결과에서 실제 순차 전환 및 정지·지각 등 비용 차이를 분해한다.

$$
\Delta C=C_M-C_P=\Delta C_{\mathrm{stop}}+\Delta C_{\mathrm{late}}+
\Delta C_{\mathrm{truck}}+\Delta C_{\mathrm{inventory}}+\Delta C_{\mathrm{other}}.
$$

추가 지표로 전환 절감 $B_{\mathrm{switch}}$와 풀 제약으로 인한 손실 $L_{\mathrm{cross}}$를 법적으로 가능한 국소 반사실에서 추정하되 원장 항목에 새로 합산하지 않는다. 비용 판정식의 근거는 기존 프로젝트 원장 정의(공개 URL not found). 문헌의 구조적 근거 https://doi.org/10.1016/j.trc.2024.104717 ; https://doi.org/10.1007/s11134-024-09903-4 .

실제 M이 공용보다 나으려면 원래 원장상의 추가 비용과 절감 비용 합이 음수이고 정시율 변화가 양수이어야 한다. 이 조건의 분기점(예: 1회 전환 비용이나 교차 유휴 차량-틱 임계값)은 원장 계측과 실제 paired 실행 없이 숫자로 확정할 수 없다: not found.

## 9. 공개 검증 자료: 기존 Ciw/SimPy 목록에 추가할 항목

| 자료 | 저자·연도·출처 URL | 바로 검증할 대상 / 한계 |
|---|---|---|
| 이분 매칭의 두 클래스 D/N 분석 | Hillas, Caldentey & Gupta (2024), Queueing Systems, https://link.springer.com/article/10.1007/s11134-024-09903-4 | §5.1 식 (15)에서 부호 반전. 중부하 스케일이라 29대 유한판의 정확값이 아님. 논문 재현 코드 not found. |
| 두 병동 분석 및 수치표 | Shakeri, Haji & Farrokhvar (2023), Computers & Industrial Engineering, https://www.sciencedirect.com/science/article/pii/S0360835222007987/pdf | §3 Matrix Analytic, §4 PGF, Table 5: $\rho_1=\rho_2=0.1$에서 $\pi_{00}$ exact/approx 0.81/0.81(표의 반올림 값); Tables 14–20. 본문 SSJ(Java) 사용 확인. 동일 연구 소스코드 not found. |
| 비선점 CR 정확해 | Baron, Lu & Wang (2025), MSOM, https://doi.org/10.1287/msom.2021.0106 | 두 클래스 M/M/c Markov chain 분해. 상세 표·재현 코드 not found. |
| JEMSS | Ridler, Mason & Raith (2022), EJOR, https://doi.org/10.1016/j.ejor.2021.07.038 ; https://github.com/uoa-ems-research/JEMSS.jl | Auckland 예제와 입력 XML, 정책 비교/재배치. 공장 차종·BOM·휴식 제약을 추가해야 함. |
| FleetPy | Roman Engelhardt, Florian Dandl, Arslan-Ali Syed, Yunfei Zhang, Fabian Fehn, Fynn Wolf, Klaus Bogenberger (2022), arXiv preprint, https://arxiv.org/abs/2207.14246 ; MIT 라이선스 공개 코드 https://github.com/TUM-VT/FleetPy | 차량 경로, 할당, 재배치의 모듈 구조 참고. README에 Manhattan/Chicago/Munich 공개 입력과 사례 설정. |
| FleetPy 입력 | https://doi.org/10.5281/zenodo.15187906 ; https://doi.org/10.5281/zenodo.15189440 ; https://doi.org/10.5281/zenodo.15195726 | 위 도시 벤치마크. 실제 자동차 부품 수요가 아니며 데이터 자체의 다운로드/실행은 미수행. |
| Kueue | Kubernetes SIG Scheduling 공식 문서, https://kueue.sigs.k8s.io/docs/tasks/manage/administer_cluster_quotas/ ; https://github.com/kubernetes-sigs/kueue | quota/borrowing/lending/ID 회계와 정책 한도. 트럭 DES는 아님. |
| Contextual R&S | Keslin et al. (2025), Operations Research, https://doi.org/10.1287/opre.2023.0378 | 출판사 보충 코드와 데이터. 실제 사용/다운로드는 미수행. |

코드를 재실행하지 않은 상태에서 성능이나 호환성을 인증하지 않는다. 실제 엔진의 단위 검증 순서는 기존 보고서 §5의 Erlang C → 두 전용군 → M-model에 추가로 D/N 반례, CR의 경계 k=0 및 k=c, quota 회계, 위치/법적 자격을 넣는 방향이 적절하다. 유한시간 TAKT 실행에는 별도 warm-up 삭제를 하지 않는다.

## 10. 실제 TAKT 실험의 추가 팔과 사전 반증 규약

### 10.1 무엇을 그대로 둘 것인가

[내부/제안] 원장, 생산 규칙, 외생 주문, 29대, 시드, 초기 위치·재고, 도크 수, 차량/운전자 특성, 합법 운행·휴식 제약, 투어 묶음 생성, 실행 길이·종료 경계, 난수 대응을 기존 기준판과 동일하게 보존한다. EU 운행·휴식 규정의 원문 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . EU 외 판은 기존 지역 법규 구현을 사용한다. 모든 지역의 완전 법적 구현 인증: not found. 외부 차량 고용, 주문 거절, 작업 선점 및 원장 요율 변경을 함께 실험하지 않는다.

기존 X007의 P0/P1/D/M은 유지하고 아래를 추가한다. F가 물리적으로 한 차량인데 두 클래스를 동시에 처리하는 경우는 금지한다.

| 실험 팔 | 29대의 구조 | 추가 요인 | 확인하고자 하는 원인 |
|---|---|---|---|
| P0 | 완전 공용 | 기존 배차 그대로 | 봉인 기준 |
| P1 | 완전 공용 | 기존 물리 자격+위치/미래 부족 고려 점수 | 전용화 없이 제어 개선 가능한가 |
| V(k) | 완전 공용 | 비선점 가상 예약, k=0..6 | 긴급 서비스 보호 자체의 효과 |
| D | n_U+n_A=29 | 교차 금지 | 교차 유휴 음성 대조 |
| M | n_U+n_A+n_F=29 | 공유 1..6대 후보, 기존 점수 및 V와 동일한 점수 각각 | 작은 F 자체와 예약 효과 분리 |
| N_UA, N_AU | 동일 대수 | 한 방향 교차만 허용 | 비대칭 그래프 반례 |
| Q | 완전 공용 | 고정 nominal quota+상태별 차용 한도 | 하드 전용 대신 quota의 효과 |
| R | P1/V/M 각각 | 상위 갱신 주기와 재배치 비용/지연 고려 | 위치 정책과 풀 구분 분리 |
| F* | 완전 공용 | M의 행동을 소프트 홈·예약으로 모방 가능 | 하드 분할 필수성의 반증 |

근거: V의 발상 https://doi.org/10.1287/msom.2021.0106 ; N https://doi.org/10.1007/s11134-024-09903-4 ; Q https://kueue.sigs.k8s.io/docs/concepts/cohort/ ; R https://doi.org/10.1016/j.trc.2024.104717 . 실험 팔 자체는 제안이고 어느 팔도 실제 검증 결과가 아니다.

비대칭 시나리오 p=.20,.35,.50,.65,.80을 기존 조사와 동일하게 사용한다. 주 실험의 원본 외생 주문은 절대 변경하지 않으며, 해당 비율은 실제 자연 발생 trace에서 찾거나 별도로 이름 붙인 스트레스 시나리오에서만 생성한다. 스트레스 내에서 모든 정책에 같은 외생 입력을 제공한다. U/A offered workload 기준의 분모를 사전에 고정하고 결과적으로 생성된 내부 요청을 강제로 같게 하지 않는다. 위치·예측 오차·서비스목표·피크 상관은 추가 층화한다. 예측은 t 이전에 알려진 정보만 사용한다.

### 10.2 종료 원장 및 서비스 지표의 엄격한 구분

기존 원장 정의:

$$
C_{\mathrm{orig}}=
\sum_{t,p}c_p^{stop}\mathbf1\{\text{재료 부족으로 해당 기존 정지 비용 조건 성립}\}
+\sum_{j:\mathrm{closed\ in\ ledger}}q_j c_j^{late}(C_j-d_j)^+
+C_{\mathrm{truck}}+C_{\mathrm{inventory}}+C_{\mathrm{other}}.
$$

$C_j,d_j$는 실제 완료/납기[틱], $q_j$는 작지 수량, $c^{late}$는 단위 수량 및 틱당 비용, $c^{stop}$은 틱당 비용이다. 원장에 포함되는 경계 조건은 기존 구현 그대로다.

$$
O=\frac{\#\{j:d_j\text{가 판 내},\,C_j\le d_j\}}
{\#\{j:d_j\text{가 판 내}\}}.
$$

미완료는 정시 완료가 아니다. 분모가 0이면 NA. 이 OTIF는 프로젝트 정의이며 운송 요청 대기 서비스율과 다르다. 클래스별 진단은 동일한 cohort의 목적 공장 U/A를 기준으로 보고한다. 병원의 BT와 평균 대기 목표가 다름을 §4에서 보았듯 다음 지표를 각각 보존한다.

- 작지 OTIF(전체·U/A), 비용(전체·항목), 정지틱, 지각 완료·미완료 및 종료 연체 수량.
- 요청 대기시간의 분포/목표 충족률, 투어 점유시간, 도크 대기, 빈 이동, 예약 때문에 시작하지 못한 요청.
- 합법 자격 E와 정책 자격 P 차이에 따른 교차 유휴 매칭, 보호 quota의 실제 도달 가능성, 시도/허용/거절된 overflow 횟수.

종료시 미완료 지각액은 기존 원장에 없을 수 있다는 잠정 내부 발견을 확인한다. 진단 $C_{\mathrm{open}}=\sum_{j:\mathrm{open}}q_jc_j^{late}(H-d_j)^+$를 별도로 기록하되 C_orig를 몰래 수정하지 않는다. $C_{\mathrm{orig}}+C_{\mathrm{open}}$는 별도 대안 원장의 민감도 분석으로만 보고한다. 실제 원장 결함의 코드 검증 및 수량: not found. 기존 X007 §7.3과 내부 브리프의 지표 정의에 근거한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md

### 10.3 paired 선택과 반증

[제안] 독립 시드 짝마다 외생 입력 hash를 봉인하고 두 차이

$$
D_s^C=(C_{M,s}-C_{P,s})/C_{P,s},\qquad D_s^O=O_{M,s}-O_{P,s}
$$

를 계산한다(기준 비용이 0 이하이면 사전 정의한 절대차 보고). 기초 판정은 사용자가 제공한 기존 계약을 우선한다. 추가로 질문의 strict joint improvement를 검증할 때에는 비용차 상측 신뢰한계가 0보다 작고 정시율차 하측 신뢰한계가 0보다 큰 경우만 통과한다. 실무 중요차가 사전에 결정됐다면 각각 $-\epsilon_C,+\epsilon_O$를 사용한다. 실제 마진 수치: not found. 가드레일: 새 법적 위반·새 blocked work order가 없어야 하고 클래스별 치명적 서비스 저하가 없는지 기존 계약과 함께 판정한다.

탐색·검증 시드를 분리하고 최종 다중 후보 비교에서 신뢰한계 조정을 사전 등록한다. 평균 차가 양/음으로 나왔다는 것만으로 확정하지 않는다. PSSP 또는 다른 R&S 알고리즘의 보장 조건을 실제 모델이 만족하는지 확인하지 않았다면 해당 확률 보장을 주장하지 않는다. 관련 출처 https://doi.org/10.1016/j.ejor.2020.10.021 ; https://doi.org/10.1287/opre.2022.2375 .

[제안] 반증을 다음처럼 분해한다.

| 가설 | 반증 또는 보류 조건 |
|---|---|
| 부분 전용이 실제 장부·서비스를 동시에 개선 | 독립 검증에서 양 지표와 가드레일을 통과하는 실행 가능 split이 없으면 운영 변경 기각. CI가 넓어 불확실하면 근거 부족으로 기록. |
| 작은 공유가 고정 전용의 수요 오차를 흡수 | workload envelope 밖에서 F를 다 써도 결손 누적 또는 두 클래스 피크가 동시 발생하고 F가 양쪽을 보호 못 하면 해당 split 기각. |
| 고정 전용이 반드시 필요 | V/Q/F*가 동등하거나 더 나은 원장·정시율을 달성하며 교차 유휴를 줄이면 하드 분할 필요성 기각. |
| 교차 전환 절감이 풀 분할의 이득 | 실제 전환 절감보다 교차 풀 유휴에 따른 반사실 손실이 크고 원장·서비스 동시 개선도 없으면 해당 메커니즘 기각. |
| 예측 제어가 추가 효과를 제공 | 동일 입력에서 R이 P1/V/M 대비 독립 검증 이득이 없거나 약한 예측에서 잦은 재배치만 늘리면 해당 예측/갱신 설정 기각. |
| 전체 분할에서 우월성 부존재 | 미검증 분할·임계값이 남으면 전체 부존재라고 주장 금지. 정해진 유한 후보 전체에서 동시 보정한 검증 또는 불가능성 증명 필요. |

교차 풀 유휴는 기존 X007 최대 매칭 지표를 유지하되 예약/위치/비가용 이유를 분리한다. 추가로 quota를 풀기 전에 $b_i(t)$ 보호의 동시 feasibility를 계산한다. 차량을 29대 이상 센 경우, 혼합 투어를 임의로 나눠 유리하게 만든 경우, 장부 변경 또는 입력 trace 변경으로 이득을 낸 경우 비교 자체를 무효화한다.

## 11. 2021~2026년 연구 흐름과 최종 근거의 강도

| 시기 | 이전 일반 조사에 없었던 주요 근거 | 이번 사례에 주는 변화 |
|---|---|---|
| 2021 | Andradóttir & Lee (EJOR) https://doi.org/10.1016/j.ejor.2020.10.021 | 다목적·상관 관측의 선택 방법 |
| 2022 | Afèche et al. (Operations Research) https://doi.org/10.1287/opre.2020.2027 ; Gong et al. (Computers & Operations Research) https://doi.org/10.1016/j.cor.2022.106021 ; Ridler et al. (EJOR) https://doi.org/10.1016/j.ejor.2021.07.038 | 그래프 설계-매칭 보상, 클러스터 공유, 공개 공간 DES |
| 2023 | Rutten & Mukherjee (Mathematics of Operations Research) https://doi.org/10.1287/moor.2022.1258 ; Shakeri et al. (Computers & Industrial Engineering) https://doi.org/10.1016/j.cie.2022.108810 | 희소 그래프의 조건부 효용, 타 클래스 효율/예약의 부정 결과 |
| 2024 | Hillas et al. (Queueing Systems) https://doi.org/10.1007/s11134-024-09903-4 ; Beojone et al. (Transportation Research Part C) https://doi.org/10.1016/j.trc.2024.104717 ; Wu et al. (Operations Research) https://doi.org/10.1287/opre.2022.2375 | 인간 행동이 없는 Braess 반례, 계층 공간 제어, 입력 불확실성 |
| 2025 | Baron et al. (MSOM) https://doi.org/10.1287/msom.2021.0106 ; Keslin et al. (Operations Research) https://doi.org/10.1287/opre.2023.0378 | 비선점 예약의 명시적 레버, context별 후보 선택 |
| 2026 | Feng et al. (MSOM, 9월 online-first) https://doi.org/10.1287/msom.2024.1504 ; Chen et al. (Transportation Research Part E) https://doi.org/10.1016/j.tre.2026.105087 | 준비 지연·전환비용 포함한 자원 예약, 구성과 이윤의 비단조성; 외부 증차·수요 선택 가정은 제외 |

이 연대표는 확인된 선택 문헌이지 전체 분야의 발전 순서 또는 보편적 합의를 나타내지 않는다.

| 확인된 사실과 남은 불확실성 | 판정 |
|---|---|
| 고정 FCFS-ALIS의 2클래스 간선 추가 반례 | [정리] 해당 정상상태 중부하 가정에서 확립. |
| 제한 유연이 병원 대기를 크게 줄이면서 완전 유연보다 덜 개선하고, 예약이 오히려 악화하는 조건 | [수치] Shakeri 논문의 모의 조건에서 확인. 실제 차량 비율·동시 비용 개선은 not found. |
| 희소 그래프가 완전 공용에 가까워지는 조건 | [정리] 점근 조건에서만; 29대 적용 보장은 not found. |
| 예약·가상 quota를 두는 실제 컴퓨팅 인터페이스 | [구현] 공식 문서에서 확인. 운송 경제성의 실증 근거 아님. |
| 29대 고정 각 판의 실측 workload·상관·서비스율·전환 마찰 | not found. |
| 실제 29대 공용/전용/공유/가상예약의 원장과 OTIF paired 결과 | not found. 실제 엔진 실행하지 않음. |
| 병원 및 queueing 논문의 전체 재현 코드 | 일부 공개 시뮬레이터는 확인했으나 해당 논문 수치 재현 코드는 not found. |
| 일부 논문 표 및 정확한 공개일 | 위 각 절에 접근 제한 명시. PDF 화면 확인 실패. |

[자체 결정 공개] 26대 상당의 workload, p grid, 15/14/0 및 13/13/3의 고정 분할, 공유 효율 .8, 두 창 피크 패턴, k=0..6, 그래프 ablation 및 context별 검증은 연구자가 지정한 가정이다. 사용자 승인된 운영값이나 논문에서 발표된 최적 대수가 아니다. 원래 원장과 법적 제약·외생 수요를 보존하는 실제 엔진 비교를 설계했을 뿐 결과를 만들지 않았다. 특히 29대에서 근사 용량 부족만으로 총비용/OTIF를 추정하지 않는다.

## 12. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 / 이전 일반 보고서에 추가할 변경 | 지지 출처 |
|---|---|
| 고정 배차 하에서 간선별 ablation과 N의 두 방향 비교를 추가한다. 인간 행동 없어도 부정적 풀링 가능. | Hillas, Caldentey & Gupta (2024), https://doi.org/10.1007/s11134-024-09903-4 |
| 하드 분할과 공용의 가상 예약 V(k)를 별개 레버로 비교한다. 과잉 예약의 음성 시험도 포함. | Baron, Lu & Wang (2025), https://doi.org/10.1287/msom.2021.0106 ; Shakeri et al. (2023), https://doi.org/10.1016/j.cie.2022.108810 |
| nominal quota·차용·대여 한도와 원자 ID 할당을 기록하며 공유를 한 번만 센다. | Kueue 공식 문서 https://kueue.sigs.k8s.io/docs/concepts/cohort/ ; https://kueue.sigs.k8s.io/docs/tasks/manage/administer_cluster_quotas/ |
| 타 클래스 유효 서비스율과 동시 초과수요를 독립적으로 계측해 분할의 허용 구간을 계산한다. | Shakeri et al. (2023), https://doi.org/10.1016/j.cie.2022.108810 ; Chen & Dong (2024), https://doi.org/10.1007/s11134-024-09926-x ; 본 보고서 §8 유도 |
| 상위 보호/재배치 결정과 하위 합법적 차량 배차를 분리한다. | Beojone et al. (2024), https://doi.org/10.1016/j.trc.2024.104717 ; Feng et al. (2026), https://doi.org/10.1287/msom.2024.1504 |
| 공간/호환/비선점 단위 검증에 공개 벤치마크를 추가한다. | Ridler et al. (2022), https://doi.org/10.1016/j.ejor.2021.07.038 ; https://github.com/uoa-ems-research/JEMSS.jl ; https://github.com/TUM-VT/FleetPy |
| RL을 후순위로 두고 실제 자격 마스크와 fallback, 동일 원장으로 평가한다. | Liu, Xie & Modiano (2022), https://doi.org/10.1145/3529375 ; Dai & Gluzman (2022), https://doi.org/10.1287/stsy.2021.0081 |
| 29대·외생 입력·원래 장부를 고정하고, context별 Pareto 후보를 독립 시드에서 검증한다. 둘 다 개선하지 않으면 운영 변경 기각. | Andradóttir & Lee (2021), https://doi.org/10.1016/j.ejor.2020.10.021 ; Wu et al. (2024), https://doi.org/10.1287/opre.2022.2375 ; Keslin et al. (2025), https://doi.org/10.1287/opre.2023.0378 ; 내부 기존 X007 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md |
