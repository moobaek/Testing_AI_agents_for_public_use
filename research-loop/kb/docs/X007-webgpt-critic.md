---
id: X007-webgpt-critic
question_id: X007
domain: logistics
source: webgpt-critic
title: 공용·전용·혼합 차량군
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #7 — 증차 전에 상류와 조립이 차량을 완전히 공유하는 구조 자체가 서비스 악화를 일으키는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X007 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X007 반증 연구 — 29대 전용·공유 차량군은 언제 실패하는가?

조사일: 2026-11-28. Deep Research를 사용하지 않았다. 기존 일반 조사 X007/webgpt.md를 GitHub에서 먼저 읽었다(읽은 blob SHA: 179b2509f06f8efe3d38921bfd276f094d84ebe4, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md). 그 보고서의 일반적인 Erlang C, M-model, 문헌 정리 및 합성 DES를 반복하는 대신, 결론을 뒤집거나 과대해석을 차단하는 증거와 검증식을 추가한다. 실제 TAKT 엔진을 이번 조사에서 실행하지 않았다.

## 0. 요약 및 반대편의 판정

**전용화 도입 보류. 풀 제한을 해제해도 동일한 배차를 재현할 수 있는지부터 확인할 것.**

전용+소규모 공유군은 현재 공용 배차 규칙을 이길 수 있지만, 최적으로 제어되는 공용 자격 그 자체를 이긴다는 주장은 성립하지 않는다. 반대로 공용 FCFS가 항상 우월하다는 주장도 거짓이다. 서로 다른 작업시간 분포의 혼합, 비선점 긴 투어, 미래의 긴급 운송과 위치 불일치가 있으면 평균 대기 또는 특정 서비스 목표가 악화될 수 있다. 아래 두 부류의 실패를 반드시 구분한다.

- **풀링 실패:** 공용 자격이 문제인 것이 아니라 공용 FCFS, 짧은 큐 우선, 작업시간을 무시하는 휴리스틱, 미래 수요를 반영하지 않는 즉시 배차가 문제일 수 있다. van Dijk & van der Sluis (2008/2009), Whitt (1999), Cao et al. (2021) 참조.
- **전용화 실패:** 부하 예측 오류, 동시 피크, 클래스 경계를 넘는 투어, 공간적 불균형, 유효 공유차 부족, 임계값 때문에 반대 큐를 보고도 기다리는 시간. 이 경우 총 29대가 충분해도 특정 클래스는 제시간에 공급하지 못한다. Chen & Dong (2024) Lemma 3 및 §4의 자체 반례 참조.
- **잘못된 승리:** 소수 클래스의 납기 악화, 미완료 작지 지각비용 누락, 서로 다른 수요·초기상태, 인위적 전환비용, 공용군의 약한 비교 정책, 사람의 행동 효과를 트럭에 부여하는 경우. 이런 결과로는 운영 변경을 채택할 수 없다.

가장 중요한 새 반대 증거: van Dijk & van der Sluis의 2005 공개 기술보고서/2009 EJOR 후속 논문은 단방향 overflow가 평균 대기를 낮추더라도 긴 작업의 대기를 크게 늘리고, 모든 유형에서 공용보다 우월한 임계값 조합이 존재하지 않는 모형도 명시한다. Whitt (1999)는 같은 39대의 비교에서도 서로 다른 서비스시간의 혼합 때문에 평균 대기와 짧은 작업의 목표 위반이 나빠지는 근사 반례를 제시한다. Song et al. (2022 working paper)은 인간적 연결이 약한 조건에서는 유의한 차이가 없었다고 보고한다. 반대 방향의 현장 사례로 Pillutla et al. (2026)은 가까운 운송 거점의 경계를 허물었을 때 효율 개선을 보고한다.

출처: https://pure.uva.nl/ws/files/3821611/95002_338fulltext.pdf ; https://doi.org/10.1016/j.ejor.2008.06.014 ; https://www.columbia.edu/~ww2040/Partition99.pdf ; https://flora.insead.edu/fichiersti_wp/inseadwp2022/2022-55.pdf ; https://doi.org/10.1287/inte.2025.0279 ; https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf .

**다섯 자동차 판에서 동일한 29대, 법규, 수요, 실제 장부를 유지한 부분 전용군의 서비스·비용 동시 개선 실증: not found.** 특정 분할을 최적이라고 주장할 수 없다. 본 보고서 §4에는 29대의 정확한 합성 반례를 제시하지만 실제 판 결과는 아니다.

## 1. 근거 수준과 조사 경계

- [정리] 명시한 조건 아래의 수학적 명제 또는 자체 증명.
- [논문-계산] 저자의 분석, 근사 또는 모의실험. 실제 자동차 판의 계측이 아님.
- [현장/행동] 특정 환경의 실증 또는 실험. 인과 범위를 해당 설계 밖으로 일반화하지 않음.
- [내부] 사용자가 제공한 00-PROJECT-BRIEF.md 및 기존 X007. 내부 잠정 수치. 브리프의 공개 URL: not found.
- [제안] 본 조사자가 추가하는 진단, 반증 사례 또는 실험. 문헌이 같은 29대 설정을 검증했다는 뜻이 아님.
- [not found] 요청한 증거를 이번 검색으로 확보하지 못함. 부존재의 증명이 아님.

검색 범위: pooling not always beneficial, mix factor, queue partitioning, threshold overflow counterexample, heterogeneous servers, asymmetric demand, sparse flexibility graph counterexamples, queue length awareness replication, cross-site vehicle pooling, CRN negative correlation, public DES resource selection. 학술 출판사, 대학 원문 저장소, 공식 구현 문서 우선. 기존 X007에 없는 Whitt 1999, van Dijk & van der Sluis 2005/2008/2009, Désir et al. 2016, Song et al. 2022/2024, Wang & Zhou 2018, Hindy Ling et al. 2024, Pillutla et al. 2026, Wright & Ramsay 1979, Glasserman & Yao 1992, simmer를 중점 확인했다.

### 1.1 출발 문헌 재확인 — 결과보다 전제를 읽을 것

| 사용자 지정 문헌 | 원문 확인 | 반증 관점 |
|---|---|---|
| Ping Cao, Shuangchi He, Junfei Huang, Yunan Liu (2021, Operations Research 69(6), 1866–1885; online 2020) | https://pubsonline.informs.org/doi/10.1287/opre.2019.1976 직접 열기 시간 초과. 저자 게시 PDF https://yunanliu.wordpress.ncsu.edu/files/2020/12/opre.2019.1976.pdf 서론·모형 확인 | dedicated는 서버별 큐+JSQ. 상류/조립 클래스 전용과 동일하지 않음. 중간 과부하·이탈·대규모·짧은 대기 목표를 포함. |
| Jinsheng Chen, Jing Dong (2024, Queueing Systems 108, 415–474) | https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; https://doi.org/10.1007/s11134-024-09926-x 원문 §1, §3.1–3.2, Lemma 3 확인 | 더 비싼 유연 서버 또는 더 느린 서버라는 가정. 비용·처리율 차이가 없으면 완전 공용을 지지하는 정리도 있음. |
| Benjamin Legros, Oualid Jouini, Yves Dallery (2015, International Journal of Production Economics 159, 192–207) | https://www.sciencedirect.com/science/article/pii/S092552731400303X 직접 열기 403. 출판사 검색 노출 초록 https://doi.org/10.1016/j.ijpe.2014.09.025 ; 서지·초록 대조 https://ideas.repec.org/a/eee/proeco/v159y2015icp192-207.html | 비대칭에 따른 chaining 실패 및 single pooling 비교. 다수 스킬·이탈·교차훈련 비용에 관한 결과이며 29대 M-model의 실증 아님. 본문 세부 표와 영역 경계: not found. |

PDF의 페이지 이미지 확인도 시도했으나 Chen–Dong, Cao, Whitt, van Dijk 및 Song working paper는 스크린샷 cache miss였다. 따라서 PDF 텍스트에 명시된 수치와 조건만 인용하고 그래프에서 수치를 눈대중으로 추출하지 않았다. Glasserman–Yao PDF 첫 페이지 이미지는 확인했다. 동료심사 논문과 working paper의 수치 및 실험 수를 섞지 않는다.

## 2. 공용화를 의심하게 하는 수치 — 동시에 전용화의 약점

### 2.1 가장 직접적인 새로운 근거: 같은 서버 수, 다른 서비스시간, 방향별 overflow

Nico M. van Dijk, Erik van der Sluis (2008), To Pool or Not to Pool in Call Centers, Production and Operations Management 17(3), 296–305. https://doi.org/10.3401/poms.1080.0029 ; 출판사 초록 https://journals.sagepub.com/doi/10.3401/poms.1080.0029 . 저자들의 후속 연구 Pooling is not the answer (2009), European Journal of Operational Research 197(1), 415–421, https://doi.org/10.1016/j.ejor.2008.06.014 ; 출판사 초록 https://www.sciencedirect.com/science/article/abs/pii/S0377221708004761 . 정량 인용은 공개된 2005년 기술보고서 AE 5/2005, University of Amsterdam, §2–3의 값이다. https://pure.uva.nl/ws/files/3821611/95002_338fulltext.pdf . 2009 최종판 전체 표를 확인한 것은 아니므로 2005 값으로 표시한다.

[논문-계산] 두 종류의 작업 평균시간이 1분과 10분이고 짧은 작업 도착률이 긴 작업의 10배라면 두 클래스 offered load는 동일하지만 짧은 작업이 전체 건수 대부분이다. 2005 보고서 Table 1의 예는 양쪽 각 s대, 총 2s대, 부하 0.9, mix ratio 10, 결정적 클래스별 서비스시간이다. 다음은 반증에 필요한 일부 행이다(대기시간 분).

| 총 서버 | 공용 평균 | 전용 평균 | 단방향 overflow 평균 | 단방향 긴 작업 대기 | overflow 보고 비율 |
|---:|---:|---:|---:|---:|---:|
| 10 (s=5) | 1.76 | 1.41 | 1.20 | 7.75 | 4.9% |
| 20 (s=10) | 0.71 | 0.63 | 0.52 | 3.66 | 4.5% |
| 30 (s=15) | 0.40 | 0.38 | 0.31 | 2.26 | 4.2% |
| 120 (s=60) | 0.03 | 0.05 | 0.04 | 0.33 | 2.6% |

출처: 2005 기술보고서 Table 1, https://pure.uva.nl/ws/files/3821611/95002_338fulltext.pdf . overflow 비율은 저자 보고값이며 이를 공유 차량 비율로 해석하지 않는다. 30대 행은 29대와 가까운 크기일 뿐, 실제 29대의 값이나 자동차 운송의 실측은 아니다.

[반대 해석] 20대 행의 단방향 overflow는 평균 대기를 공용 0.71→0.52로 낮추지만 긴 작업은 공용 0.71→3.66으로 늦어진다. 짧은 작업 수가 훨씬 많다는 사실이 평균 개선을 만든다. 120대 행에서는 공용 평균이 더 작다. 따라서 일부 대기 개선을 모든 부하·규모·목표의 정리로 확대하지 못한다.

[논문-계산] 같은 공개 원문의 §3.2 및 Table 2는 양쪽 클래스 대기 평균이 모두 공용보다 작은 임계값 조합을 찾지만, mix ratio 10, 각 그룹 s=2에서는 그런 조합이 존재하지 않는 예를 명시한다. 찾은 조합의 개선도 수% 수준인 경우가 있다. 전환 임계값을 추가하면 반드시 승리한다는 주장의 직접 반례다. 전체 최적정책의 비존재가 아니라 저자가 조사한 threshold family에서의 결과임에 주의한다. https://pure.uva.nl/ws/files/3821611/95002_338fulltext.pdf .

[제안] U 또는 A 중 긴 작업을 맡는 클래스가 무엇인지 미리 가정하지 않는다. 단방향 overflow(U 전용의 남는 차량만 A에 투입 또는 반대 방향), 양방향 overflow, 완전 공용 비선점 우선순위의 세 대조가 필요하다. 요청 건수 가중 평균뿐 아니라 클래스별 정시율·정지틱·긴 작업 꼬리 지연을 보고한다. 원래 작지 분모를 서비스 요청 수로 바꾸지 않는다.

### 2.2 Whitt (1999): 대기 확률 개선과 심한 지연의 악화는 함께 일어날 수 있다

Ward Whitt (1999), Partitioning Customers into Service Groups, Management Science 45(11), 1579–1592. https://doi.org/10.1287/mnsc.45.11.1579 ; 저자 공개 저널 PDF §2 Table 1, https://www.columbia.edu/~ww2040/Partition99.pdf .

[논문-계산] 독립 Poisson, FCFS, 무한 대기공간, 클래스별 지수 서비스시간인 예. 도착률 10, 1, 0.1(건/시간단위), 서비스 평균 1, 10, 100(시간단위)으로 각각 offered load가 10. 각각 13대 또는 총 39대 합산 비교. 혼합 서비스시간의 SCV가 26.4. 논문의 M/G/s 근사 결과:

| 지표 | 세 전용군(13+13+13) | 39대 공용 |
|---|---:|---:|
| 전체 평균 대기 | 0.29 | 0.51 |
| 짧은 클래스 평균 대기 | 0.108 | 0.51 |
| 짧은 클래스 P(W>1) | 0.016 | 0.098 |
| 짧은 클래스 P(W>0) | 0.324 | 0.124 |

논문은 짧은 클래스의 대기가 1시간단위를 넘는 확률을 0.02 이하로 하려면 해당 합산 모형에서 46대가 필요하다고 계산한다. 동일 평균으로 M/M/s를 가정하면 37대로 잘못 추정한다. 이러한 수치는 모형 근사이지 현장 계측 또는 29대 실험 결과가 아니다. https://www.columbia.edu/~ww2040/Partition99.pdf (Table 1 및 이어지는 본문).

[자체 유도] 클래스 i 도착률 λ_i [건/틱], 서비스시간 S_i [틱], π_i=λ_i/(λ_U+λ_A), m_i=E[S_i], v_i=Var(S_i). 혼합 평균 m=Σπ_i m_i.

$$
\operatorname{Var}(S)
=\sum_i\pi_i v_i+\pi_U\pi_A(m_U-m_A)^2 .
$$

$$
c_s^2=\operatorname{Var}(S)/m^2.
$$

두 번째 항은 클래스 평균 차이 때문에 생기는 혼합 분산이다. 따라서 각각의 작업시간이 일정해도 전체가 일정하지는 않다. 평균이 같아도 꼬리·분산 차이는 남는다. 이 식은 총분산 공식의 두 클래스 특수형으로 직접 유도했다. Whitt의 모형은 이질 서비스의 분류 가능한 경우를 분석한다. 두 클래스의 분포가 크게 겹치거나 U/A와 작업시간이 무관하면 이 근거로 전용화할 수 없다. 공용 EDF/비선점 우선순위로도 짧은 작업을 보호할 수 있다는 비교를 추가해야 한다. 출처: https://doi.org/10.1287/mnsc.45.11.1579 .

### 2.3 Chen–Dong 자신이 제시한 반대 정리 및 routing 역전

[정리-논문] Chen & Dong (2024), Managing Flexibility: Optimal Sizing and Scheduling of Flexible Servers, Queueing Systems, §3.2 Lemma 3. μ=μ_F≥θ (전용 및 유연 서버 처리율 동일, 고객 이탈률 θ가 처리율 이하) 조건에서 정상상태 총 평균 대기열 길이:

$$
E[Q_\Sigma(\infty;n_U,n_A,n_F)]\ge
E[Q_\Sigma(\infty;0,0,n_U+n_A+n_F)] .
$$

이는 논문의 해당 모형 및 정책 비교 결과다. 유연성이 별도 비용이나 처리율 저하를 가져오지 않으면 작은 공유군의 경제적 근거가 사라진다. n_F=O(√λ)는 비용이 있는 유연 서버를 대규모 수요에서 공동 staffing·scheduling하는 점근 결과이며 n_F=√29라는 처방이 아니다. 원래 목적함수는 인력, 대기, 이탈 비용이다. 우리 장부에는 동일한 형태의 고객 이탈 항이 없다. 출처: https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; https://doi.org/10.1007/s11134-024-09926-x .

[논문-계산/정리] §3.1 Remark 2는 서로 같은 서비스율과 이탈률 및 같은 square-root buffer를 풀면 longest-queue-first가 최선이 아닐 수 있음을 Appendix A에 연결한다. 또한 이탈률이 유연 서버 처리율보다 큰 조건에서는 (μ_F=μ인 특수 경우) 오히려 shorter-queue-first의 최적성이 Appendix C.3 Theorem 12에서 논의된다. 기다리게 하면 이탈로 큐가 없어지는 가정이 결론을 바꾸는 이유다. TAKT 작지의 취소·소멸로 이 결과를 인위적으로 재현하는 것은 금지. 출처: 같은 원문 §3.1, https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf .

[제안] 29대 중 F에만 임의로 느린 서비스율·별도 임금을 부여하면 연구 질문 자체가 변한다. 전용·공용 트럭이 물리적으로 같은 차량이면 같은 경로 및 상태에서 같은 물리비용을 내야 한다. 전환은 풀 라벨이 아니라 위치, 빈 이동, 도크, 휴식 및 기존 예약이 실제로 변경될 때만 발생시킨다.

### 2.4 비대칭 납기 목표: Cao의 역설을 작지 OTIF로 옮길 수 없는 이유

[논문-계산] Cao et al. (2021) Table 1의 100대, λ=60건/분, 평균 서비스 2분, 평균 인내 4분, 부하 1.2의 과부하·이탈 모형에서 20초 이내 대기 서비스 수준은 PQ 37.0%, DQ–JSQ 55.4%. 출처: https://yunanliu.wordpress.ncsu.edu/files/2020/12/opre.2019.1976.pdf ; https://doi.org/10.1287/opre.2019.1976 .

[비판] 도착 요청을 서버별 큐에 JSQ로 배정하는 설계이지 U/A의 물리적 전용 트럭을 나누는 설계가 아니다. 대기시간 목표는 완료시각 목표와 다르고 이탈하는 고객을 허용한다. 실제 작지는 유한 H까지 미완료라 해도 원래 납기 cohort에 남는다. 평균 대기 감소, 대기 목표 개선, 완납 OTIF 개선, 비용 감소는 각각 별도 가설이다. 서버 100대의 규모 효과를 29대·법적 휴식·도크·재고 의존성에 대해 검증한 문헌: not found.

[정의] 운송 요청 j의 배차시각 B_j, 출시시각 r_j, 실제 운송 완료시각 T_j, 작지 k의 생산 완료시각 C_k, 납기 d_k. 운송 대기 W_j=B_j-r_j. T_j-r_j는 운송 체류시간이다. W_j≤τ_i와 C_k≤d_k는 정의상 동치가 아니다. BOM의 마지막 부족 자재가 없으면 다른 부품의 배송 성공은 생산 완료를 보장하지 않는다(내부 브리프; 공개 URL not found). 이 차이를 유지한다.

### 2.5 희소 자격 그래프의 연결성은 만능이 아니다

[논문-정리] Antoine Désir, Vineet Goyal, Yehua Wei, Jiawei Zhang (2016), Sparse Process Flexibility Designs: Is the Long Chain Really Optimal?, Operations Research 64(2), 416–431, https://doi.org/10.1287/opre.2016.1482 . n개 공급·n개 수요 노드, 최대 2n 간선의 유연성 설계에서 특정 i.i.d. 수요분포에 대해 분리된 네트워크가 long chain보다 나은 반례가 있다. 반대로 교환가능 수요분포에서 연결된 2n 이하 간선 설계군에서는 long chain 최적성을 증명한다. 수치상 long chain이 거의 최적인 경우도 보고한다. 확인 범위는 출판사 초록: https://pubsonline.informs.org/doi/10.1287/opre.2016.1482 .

[논문-정리] Mabel C. Chou, Geoffrey A. Chua, Chung-Piaw Teo, Huan Zheng (2010; online 2009), Design for Process Flexibility: Efficiency of the Long Chain and Sparse Structure, Operations Research 58(1), 43–58, https://doi.org/10.1287/opre.1080.0664 . 대칭·균형 모형과 일반 모형에서 특정 조건의 희소 그래프 근사 성질을 분석한다. 무조건 적은 간선이면 충분하다는 정리는 아니다.

[비판] 두 연구는 생산용량의 정적 수요 충족(운송의 동적 큐, 도크, 휴식, 납기와 다름)이다. U–F–A가 연결되어 있다는 사실만으로 충분한 경로, 시간창, 차량-틱 용량이 확보됐다고 주장하지 않는다. Legros et al. (2015)의 비대칭에서 chaining이 약한 결론도 그래프 종류와 수요·스킬 가정에 국한된다. https://doi.org/10.1016/j.ijpe.2014.09.025 .

### 2.6 반대편의 반대 증거: 공용이 이기는 조건과 실제 물류

[논문-계산] Hila Hindy Ling, Ran Etgar, Hillel Bar-Gera (2024), Server pooling models for separate and bounded queues, Heliyon 10(5), e25344. https://doi.org/10.1016/j.heliyon.2024.e25344 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10907676/ . 별도 유한 대기공간, 동일 지수 서비스율 및 서로 다른 도착률을 가진 시스템에 대해 QBD 모델을 구성한다. 대기공간을 통합하지 않고 서버만 공유해도 이점을 얻고, 비대칭 도착률에서 이득이 더 커질 수 있다고 보고한다. 대기공간 초과 도착의 서비스 거절이 있는 모델이므로 TAKT에 그대로 이식하지 않는다. 출판사/PMC 검색 노출 본문과 Appendix B 식을 확인했으며 PMC 직접 접근은 CAPTCHA였다. 실제 작지 폐기 없는 29대 결과: not found.

[현장/실무] Hemachandra Pillutla, Seongbae Kim, Chao Zhou, Heesu Hwang, Sergiy Savchenko, Stuart Greene, Marcel Dalby (2026), Dynamic Route Optimization and Automation of Industrial Routes at WM, INFORMS Journal on Applied Analytics 56(1), 95–112. https://doi.org/10.1287/inte.2025.0279 ; 본문 Cross-Site Optimization 및 Benefits. 인접 폐기물 수거 거점의 차량/운전자/수요를 합쳐 최적화한 3개 거점 pilot에서 2–3% 효율 개선, 자산 이용 및 이월 서비스 개선을 보고한다. 반면 문제 크기가 커지는 부담도 언급한다. 전체 사업 절감치를 풀링만의 효과로 분리할 수 없으며, pilot의 짝 실험 CI, 29대 고정 여부 및 TAKT 비용 정의와 같은 총비용: not found.

[제안] 이 사례는 지역적으로 가까운 거점에서 기존 경계가 인위적이면 전용 풀을 유지할 이유가 약해짐을 시사한다. 위치 차이가 작고 서로의 작업을 합법적으로 수행할 수 있는 차량은 하드 제한 없이 동일 목표로 통합 최적화한 팔을 반드시 비교한다. WM 결과를 자동차 공장의 2–3% 절감 보장으로 읽지 않는다.

## 3. 전략적 인간 서버의 결과: 재현과 null, 그리고 자동 트럭의 경계

| 연구 및 원문 | 관측 및 반증 | 우리 시스템에서 금지할 해석 |
|---|---|---|
| Hummy Song, Anita L. Tucker, Karen L. Murrell (2015), Management Science 61(12), 3032–3053, https://doi.org/10.1287/mnsc.2014.2118 (기존 일반 보고서 인용) | 응급실의 전용 큐 전환·차분의 차분. 공정성 제약 및 사람의 흐름관리 효과. | 의료진과 자동 배차가 같다고 가정 |
| Jingqi Wang, Yong-Pin Zhou (2018), Management Science 64(7), 3055–3075, https://doi.org/10.1287/mnsc.2017.2781 ; https://hub.hku.hk/handle/10722/243219 | 슈퍼마켓 자연실험. 큐 길이 통제 후 전용 계산원의 처리 속도가 약 10.7% 빠르고, 공용의 종합 서비스시간은 6.86% 증가. | 트럭의 주행·상하차 시간을 동일 비율로 인위적으로 변경 |
| Hummy Song, Mor Armony, Guillaume Roels (2022), INSEAD/Wharton Working Paper 2022/55/TOM/ACGRE, https://flora.insead.edu/fichiersti_wp/inseadwp2022/2022-55.pdf ; https://www.insead.edu/faculty-research/publications/working-papers/queue-configurations-and-operational-performance | 세 실험으로 보고한 초기 버전. 인간적 연결을 형성하기 어려운 조건에서 차이 없음(null). 사람의 관계가 형성되기 쉬운 조건에서 전용 처리속도 개선. | 모든 시스템의 전용화 효과가 동일하다고 해석. null은 등가성 증명이 아님. |
| 같은 저자 (2024), Manufacturing & Service Operations Management 26(6), 2284–2304, https://doi.org/10.1287/msom.2023.0202 ; https://www.insead.edu/faculty-research/publications/journal-articles/queue-configurations-and-operational-performance | 최종판 초록은 두 온라인 의료 맥락 실험으로 재현을 보고. 큐 길이 인지가 속도 개선에 기여하지만 대기 고객의 소유감은 오히려 주의를 분산시키는 방향. 전용→공용 전환 후 인지/속도 개선의 잔류도 보고. | 소유감이 항상 생산성을 높이거나 초기 연구의 세 실험이 모두 최종판에 그대로 실렸다고 주장. |

[근거 수준] 최종 2024 출판사 초록 및 대학 초록, 2022 working paper의 초록/공개 PDF를 읽었다. 2022 null이 2024 최종판의 동일 표·추정값으로 유지되었는지: not found. 독립 연구팀에 의한 실패한 재현, 자동차 자동 배차를 대상으로 한 정확한 직접 재현, 효과 크기·CI를 제공하는 29대 데이터: not found. 재현 연구의 부재를 논문 반증으로 간주하지 않는다. 상기 슈퍼마켓 수치는 출판사 및 대학 서지 초록의 보고값이다.

[제안] TAKT의 트럭이 정해진 물리 모델과 법적 시간에 따라 움직이면 서비스율에 노력 변수 e_v를 별도로 넣지 않는다. 실제 사람이 관리하는 현장의 실증을 추후 모델링한다면 e_v에 따른 처리시간, 서비스 품질, 안전 준수를 독립적으로 계측하는 명시적 대안 모델로 분리한다. 현재는 정보 표시 및 의사결정 규칙만 변경하고 트럭의 물리 시간과 수요를 보존한다.

## 4. 고정 29대: 반증 가능한 용량·시간 모형

### 4.1 자격과 능력은 이름표가 아니다

[제안/정의] U=상류 부품공장을 향하거나 그 사이의 운송, A=조립공장을 공급하는 운송. 목적지·BOM 단계로 분류하되 하나의 합법적인 혼합 투어가 두 종류의 정차를 포함한다면 하나의 투어로 취급하고 양 자격을 요구하거나 별도 공통 후보로 기록한다. 차량군 D_U,D_A,F는 차량 ID 기준으로 서로소. n_U+n_A+n_F=29. 차량 물리 자격 E_vj(t)∈{0,1}은 위치, 품목/적재, 차종, 도크, 운전자 상태, 이미 확정된 투어와 법적 가능성으로 정하며 정책 게이트 P_vj(t)와 분리한다. 각 트럭은 한 번에 하나의 투어만 점유한다. 기존 혼합 투어 생성 규칙을 자격 분할과 함께 수정하면 효과가 섞인다.

[내부] 기존 Leipzig 판 H=24,780틱, 한 틱 30초. 원래 운전/휴식 제약과 다른 국가 판의 기존 규칙은 불변. EU의 561/2006 법령 출처: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 실제 구현이 법령의 모든 예외를 충족하는지: not found. 이번 연구는 법규 모델의 수정이 아니다.

차량의 배차가능 상태까지 점유시간 S_vj(t) [틱]을 다음과 같이 분해한다.

$$
S_{vj}=\left|\mathcal T_{empty}\cup\mathcal T_{load}\cup\mathcal T_{drive}
\cup\mathcal T_{dock}\cup\mathcal T_{unavailable}\right|.
$$

각 집합은 해당 투어/배차가 실제 차량의 재사용을 막은 틱 집합이다. 합집합의 크기로 겹치는 대기·휴식을 중복 계산하지 않는다. 다른 법적 비가용 상태는 투어 외 별도 가용시간 제한에도 이중 반영하지 않는다. 출처: 내부 브리프; 위치·시간 차량 자원 모델의 참고 Powell (1986, Transportation Science 20(2), 117–129), https://doi.org/10.1287/trsc.20.2.117 . 위 식은 자체 계측 정의.

### 4.2 공용 최적화가 부분 전용화를 포함한다는 반증 정리

[정리-자체 증명] 상태 x_t는 차량 위치·부하·재고·작지·도크·운전시간 등, 외생 입력 ξ_t는 동일 추적이다. 상태전이 x_{t+1}=f(x_t,a_t,ξ_t). 공용 물리 가능 행동집합 A_F(x), 부분 전용 A_M(x)⊆A_F(x). 법규·물리·수요·정보·초기상태·시간 비용이 동일하고 공용이 의도적 예약 및 유휴를 선택할 수 있다고 가정한다. 모든 부분 전용 정책 π_M에 대해 공용에서 동일한 행동을 선택하는 π_F^{copy}를 구성하면 귀납적으로 매 틱 상태와 원장, OTIF가 동일하다. 따라서 임의의 OTIF 하한 o에 대해

$$
\inf_{\pi\in\Pi_F:\,E[OTIF_\pi]\ge o}E[C_\pi]
\le
\inf_{\pi\in\Pi_M:\,E[OTIF_\pi]\ge o}E[C_\pi].
$$

동일한 가드레일을 양쪽에 둔다. 각 기대값 정의가 가능한 유한 판에서 성립한다. 이 포함관계는 실제 위치에 따른 전환 비용이 0이어야만 성립하는 것이 아니다. **같은 행동 경로에서 같은 전환비용을 내면** 전환 비용이 있어도 성립한다. 반대로 별도의 스킬·차종·훈련비·물리적 이동 또는 의사결정 계산시간이 정책군을 바꾼다면 동치가 깨진다. 단, 공용을 강제 work-conserving 또는 FCFS로 정의하여 일부 행동을 금지하면 위 정리는 그 제한된 정책집합에 적용되지 않는다.

[제안] 반증 대조 P-copy: 공용 자격 유지, M의 모든 의도적 예약과 차량 ID 배차를 복사한 replay. 같은 상태 hash와 결과가 나와야 한다. 나오지 않으면 전용 여부 외에 비용·물리·난수·후보 생성 등 다른 규칙이 달라진 것이다. P-soft: 클래스별 home과 예약을 허용하되 보호 해제를 합법적으로 선택하는 공용 정책. 부분 전용 M이 기존 P0만 이기고 P-copy와 동률, P-soft에 지면 하드 전용화 필요성은 입증되지 않는다. 근거: 자체 증명; 기존 보고서 §0 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md ; Chen–Dong Lemma 3 https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf .

### 4.3 병렬서버 용량 절단과 동시 피크

[정리-자체 유도] 동질적 서비스, 시간 손실 없는 병렬서버의 유체 근사에서 기준 서비스 요구량 a_i=λ_i E[S_i] [평균 차량 수]. 전용을 다 써도 남는 요구량을 공유가 받으므로 다음이 필요하다.

$$
(a_U-n_U)^++(a_A-n_A)^+\le n_F,\qquad (x)^+=\max(x,0).
$$

동치인 절단: a_U≤n_U+n_F, a_A≤n_A+n_F, a_U+a_A≤29. 정상상태 안정 여유를 원하면 해당 자원 절단에 엄격한 여유를 요구한다. 공유 n_F를 양쪽에 동시에 더해 29+n_F로 세는 오류는 금지. 호환 서비스율 μ_ig [건/(차량·틱)]가 서로 다르면 x_ig [평균 차량 수]를 두고 Σ_g μ_ig x_ig≥λ_i, Σ_i x_ig≤n_g, x_ig=0(자격 없음). 실제 시간창과 비선점에는 이것만으로 충분하지 않다. 참고: Chen & Dong (2024), https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf ; Harrison & López (1999, Queueing Systems 33,339–368), https://web.mit.edu/6.454/www/www_fall_2004/elif/HarrisonLopez99.pdf (기존 보고서의 기초 모델).

[자체 유도] 길이 L틱의 한 납기 구간 I에 들어와 그 안에 끝내야 하는 작업의 요구 차량-틱 A_i(I)와 실제 이용 가능한 dedicated 용량 B_i(I), flexible B_F(I)를 둔다. B_g=Σ_{v∈g}Σ_{t∈I}1{해당 틱에 그 종류 작업에 투입 가능한 차량 용량}. 현재 투어, 외부 예약, 법적 비가용 및 이동 제약을 고려하여 B를 상한으로 잡는다. 모든 필요한 작업이 해당 구간에서 수행되어야 한다면

$$
L_{\rm cap}(I)=
\left[(A_U-B_U)^++(A_A-B_A)^+-B_F\right]^+
$$

는 마감까지 처리하지 못할 차량-틱의 하한(완료 건수나 비용은 아님). A_i는 구간 밖 처리 가능 작업을 제외하고 합법적인 혼합 투어가 겹치지 않도록 정의한다. 다른 차량에 분할할 수 없는 작업, 도크, 시간창 때문에 실제 부족은 더 클 수 있다. 평균 a_i만 충족하는 분할도 시간 구간별 절단을 실패할 수 있다. 동일 공장의 선후행 피크가 겹치는 경우 특히 검사한다.

[자체 유도] 초과수요 X_U,X_A의 분산은 Var(X_U+X_A)=σ_U²+σ_A²+2ρσ_Uσ_A. 따라서 평균 수요 구성만으로 F 규모를 정할 수 없다. 양의 상관은 상쇄의 여지를 줄일 수 있지만 상관계수만으로 꼬리 동시 발생 확률은 결정되지 않는다. 제안: 같은 marginal 분포에서 시간상 동시 피크와 교차 피크를 비교하고 원래 수요 추적과 별도 명명한다. 실제 상관·시간대별 수요·분산: not found. 참고: Chen & Dong (2024) stochastic demand 분석, https://doi.org/10.1007/s11134-024-09926-x .

### 4.4 29대의 정확한 부정적 합성 예 — 비대칭 workload 및 분할 오류

[정리-자체 계산] 실제 판이 아니라 수학적 단위검증용 1회 wave. 29대가 같은 위치에 있고 모든 차량이 합법적으로 동일 길이 L틱의 작업 하나를 처리할 수 있다. 전환비용 0, 선점 없음, 작업은 시각 0에 26건 도착하며 모두 납기 L, 수량 1이다. 한 작업은 차량 한 대를 L틱 독점하고 각 클래스 작업시간이 같으므로 건수 비율=작업량 비율. 수요 혼합을 5/21,9/17,13/13,17/9,21/5로 사전 지정했다. 기존 보고서의 20/35/50/65/80%에 가까운 정수 버전(19.23/34.62/50/65.38/80.77%). 실제 공장 mix의 추정값은 아니다.

최대 정시 처리 건수:

$$
M(u,a;n_U,n_A,n_F)
=\min(u,n_U)+\min(a,n_A)
+\min(n_F,(u-n_U)^++(a-n_A)^+).
$$

미충족 M_late=26−M, 정시 비율 M/26. 증명: 우선 전용을 최대한 쓰고 남는 요청에 공유를 한 대당 하나씩 배정하면 달성되며 그 이상의 배정은 자격 절단을 위반한다. 공유 대수는 한 번만 계산한다.

| 도착 U/A | 완전 공용 0/0/29: 정시/26 | 고정 전용 14/15/0: 정시/26 | 고정 부분전용 13/13/3: 정시/26 | 수요별 사전 전용 분할: 정시/26 | 수요별 사전 부분전용 분할: 정시/26 |
|---|---:|---:|---:|---|---|
| 5/21 | 26 | 20 | 21 | 6/23/0: 26 | 5/21/3: 26 |
| 9/17 | 26 | 24 | 25 | 10/19/0: 26 | 9/17/3: 26 |
| 13/13 | 26 | 26 | 26 | 15/14/0: 26 | 13/13/3: 26 |
| 17/9 | 26 | 23 | 25 | 19/10/0: 26 | 17/9/3: 26 |
| 21/5 | 26 | 19 | 21 | 23/6/0: 26 | 21/5/3: 26 |

정시율: 예를 들어 고정 M은 21/26=80.77% 또는 25/26=96.15% 또는 100%. 극단의 D(21/5)는 19/26=73.08%. 이는 완료가 아닌 운송 단위의 합성 정시율. 실제 작지 OTIF와 같지 않다. 어느 수요별 적응 분할도 공용 100%보다 높아질 수 없다.

이 두 극단 wave를 분할 하나로 모두 100% 처리하려면 n_U+n_F≥21, n_A+n_F≥21. 두 조건을 합치면 29+n_F≥42, 즉 **n_F≥13**. 8/8/13에서 실제 달성 가능하므로 이 합성 문제의 최소 robust 공유 대수는 정확히 13대이다. 더욱 극단적으로 26/0와 0/26이 번갈아 가능한 wave라면 n_F≥23이고 3/3/23이 달성한다. 따라서 공유 3대, 심지어 6대까지 조사했는데 성공했다고 해도, 예측 오류가 있으면 충분하지 않다. 반대로 양쪽 분할을 정확히 예측하여 조정할 수 있다면 전용 0대 공유도 이 예의 목표를 충족한다. 분할 변경에 걸리는 시간 및 법적 가용성은 별도 검사한다.

재현식(표를 직접 재계산하기 위한 Python, 외부 라이브러리 불필요; 별도 프로그램 실행을 주장하지 않음):

~~~python
def ontime(u, a, nU, nA, nF):
    assert nU+nA+nF == 29
    return min(u,nU)+min(a,nA)+min(nF,max(0,u-nU)+max(0,a-nA))
mixes = [(5,21),(9,17),(13,13),(17,9),(21,5)]
ded = [(6,23,0),(10,19,0),(15,14,0),(19,10,0),(23,6,0)]
mix = [(5,21,3),(9,17,3),(13,13,3),(17,9,3),(21,5,3)]
for (u,a),d,m in zip(mixes,ded,mix):
    print(u,a,[ontime(u,a,*s) for s in [(0,0,29),(14,15,0),(13,13,3),d,m]])
assert min(f for f in range(30) for u in range(30-f)
           if all(ontime(x,y,u,29-f-u,f)==26
                  for x,y in [mixes[0],mixes[-1]])) == 13
~~~

[비용 반증 조건] 동일한 합성 작업을 각각 독립적인 생산 작지와 일대일 대응하는 별도 특수 환경을 가정하고 H≥2L로 연장하여 첫 wave에서 못 끝낸 작업을 모두 두 번째 wave에서 완료시킨다면, 기존 형식의 지각 항 차이는 q c_late L M_late (q=1, 동일 요율 c_late). 원래 정지 항은 실제 부족 조건이 발생할 때만 추가되며 트럭·재고·기타 항의 차이는 별도다. 비용 항들을 실제로 계산할 생산/재고 상태와 요율은 없으므로 총비용의 절대 수치: not found. 모든 다른 비용 차이가 0 또는 전용화에 불리하고 c_late>0이면 공용의 비용·서비스 동시 우월이 성립한다. 다른 비용 절감이 있다면 원래 장부에서 검증해야 한다. 원래 장부를 대용치로 대체하지 않는다.

### 4.5 반대 방향의 합성 예 — 즉시 배차 강제가 만든 긴급 요청 지연

[정리-자체 반례] 같은 29대 중 27대는 이미 확정된 다른 합법 투어에 묶여 있어 시각 6까지 사용 불가. 남은 2대 동일 위치, 전환비용 0. U 요청 두 건이 시각 0에 도착, 각각 4틱 점유·납기 6. A 요청 한 건은 시각 1 도착, 1틱 점유·납기 2. 단순 work-conserving 공용 FCFS는 0에 U 두 건을 시작하여 A를 4에 시작, 5에 완료(3틱 지각). 한 대를 A에 예약하면 U 한 건은 0~4, A는 1~2, 나머지 U는 2~6에 완료하여 세 건 모두 정시다. 미래 A 도착을 알고 예약했다는 예측 가정이 필요하다. A가 오지 않거나 U 두 건의 납기가 4라면 예약은 손해 또는 불필요하다.

이것은 전용 자격의 우월성이 아니라 공용 즉시 배차 강제의 반례다. 공용이 A 예약을 모방하면 동일 결과. 실제 TAKT의 일정 예측 정밀도와 A 도착 조건부 분포: not found. 비용은 3틱 지각분, 정지·재고 등 원래 항목의 변화로 판단하고 A 운송 한 건을 실제 작지 한 건으로 자동 변환하지 않는다.

## 5. 임계값 overflow: 재현 가능하더라도 보장되지 않는 것

### 5.1 문헌의 threshold와 차량의 threshold를 구분

[논문-정리] S. L. Bell, R. J. Williams (2001), Dynamic Scheduling of a System with Two Parallel Servers in Heavy Traffic with Complete Resource Pooling: Asymptotic Optimality of a Continuous Review Threshold Policy, Annals of Applied Probability 11, 608–649. 저자 페이지 https://mathweb.ucsd.edu/~williams/dyn/twoserv.html (검색 노출 초록 확인, 직접 열기 시간 초과). 두 서버 중 하나만 유연한 모형, 무한 버퍼, heavy traffic, complete resource pooling 조건, 선형 대기 비용의 할인 누적 목적에서 점근 최적성이다. 29대, 유한 H, 닫힐 때만 지각비용을 내는 작지, 이동·법적 휴식·도크에 대한 최적성은 not found.

[제안] 공유차 f의 정보 I(t)는 현재 관측할 수 있는 가용예정시각, 위치·운전자 제약, 합법 투어 후보, 대기·재고·납기 및 부족 예측만 포함한다. 미래 실현 난수를 읽지 않는다. E_fj(t)=1인 후보 j마다 예상 완료시각 \hat C_{fj}, 기준 원장상의 향후 부족 위험 감소 추정 \hat B_{fj}, 실제 증분 운송비 \hat K_{fj}, 다른 클래스가 잃을 기회비용 \hat R_{fj}를 계산한다. 모두 비용단위 또는 틱 단위를 명시한다.

$$
G_{fj}=\hat B_{fj}-\hat K_{fj}-\hat R_{fj},\qquad
\ell_j=d_j-\hat C_{fj}.
$$

여기서 d_j는 운송 요청의 계획상 마감(작지 납기가 아닌 경우 별도로 명명). \hat B는 원래 장부상의 예상 정지/지각 위험 변화이며 실현 비용이 아니다. 보호해야 할 클래스의 긴급 적격 수요가 있거나 그 예상 여유가 짧을 경우 반대 클래스의 overflow를 제한한다. 예시 후보 규칙:

$$
P_{fj}(t)=1\{E_{fj}=1\}
\,1\{B_i^{backlog}(t)>b_i\ \text{or}\ \ell_j<h_i\}
\,1\{G_{fj}>g_i\}\,1\{\text{예약 가드 통과}\}.
$$

B_i^{backlog}는 미배차 준비 운송의 필요 차량-틱, b_i [차량-틱], h_i [틱], g_i [비용단위]. 선택은 동일 틱에 중앙에서 최대 한 번 원자 할당. 두 클래스 모두 조건을 만족하면 G와 사전에 정의한 동률 규칙으로 결정. 공유가 이미 배차되었으면 회수하지 않는다. 예약 가드는 예측 구간의 합법 가용 용량을 실제로 보존할 수 있는 경우만 허용. 빈 이동·복귀·휴식의 물리 동작을 바꾸지 않는다. 이 식은 설계 예시이며 Bell–Williams 등의 증명된 원래 threshold가 아니다.

### 5.2 실패 조건을 측정할 수 있게 정의

| 실패 | 판정 가능한 관측 | 반대 대조 |
|---|---|---|
| 늦은 spillover | 처음 긴급해진 틱과 합법적인 공유 배차시각의 차이, 납기 여유가 0 이하가 된 시점 | threshold 0; 공용 예약 없음 |
| 유령 유연성 | F가 비어 있어도 E=0(휴식, 위치, 적재, 도크 등) | 원인별 비가용 기록; 법규 완화 금지 |
| 큐 길이 오판 | 짧은 요청 여러 건이 필수 부품 한 건보다 항상 우선 | 시간·BOM·원래 비용 기반 점수와 비교 |
| 소수 클래스 기아 | U/A 각각의 미완료 및 연체 작지, 정지틱 | 비선점 우선순위, 단방향 overflow 및 예약 없음 |
| 예약 과다 | 공유 대기 차량-틱 및 제때 갈 수 있었던 다른 요청 수 | 예약 해제만 한 짝 arm |
| 상태 정보 노후 | 관측 틱과 배차 틱의 지연, 예측 오차, 실현 상태 E | 최신 상태로 같은 정책 재실행하는 정보 민감도 팔 |
| 풀 분할 때문에 투어 묶음 파괴 | mixed 투어 감소·거리/도크 방문 증가 | 기존 후보 생성 동일, 혼합 투어 유지 |

근거: 위 자체 설계, https://pure.uva.nl/ws/files/3821611/95002_338fulltext.pdf (threshold 결과의 조건 의존성); https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf (서버 할당·유연성 전제); https://doi.org/10.1287/inte.2025.0279 (실무의 위치 및 차량 초기 상태). 각 임계값의 최적 수치와 실제 가용 정보 지연 분포: not found.

## 6. 기존 X007 수치의 반증적 재분석 — 새로 실행한 값이 아니다

출처: 기존 보고서 §6.2–6.5, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md .

기존 합성 DES는 20개 시드, H=24,780틱, 29대, gamma 서비스시간(평균 U=120틱, A=240틱, shape 4), 전환 0 또는 60틱, 총 명목 부하 23.2, 실제 생산/도크/법규/재고 없는 독립 큐였다. M은 미래 수요비율 p에 맞게 26대를 미리 분할하고 F=3으로 두었다. 실제 수요 비율을 사전에 정확히 아는 강한 가정이다.

| 기존 결과의 재해석 | p=.20 | p=.50 | p=.80 |
|---|---:|---:|---:|
| 전환 0: F 대비 M 정시율 차이(%p) | -0.96 | -1.01 | -0.49 |
| 전환 0: F 대비 M 대기/비용대용치 변화(틱/건) | +3.58 | +4.03 | +2.33 |
| 전환 60: 위치 우선 공용 FL 대비 M 정시율 차이(%p) | +1.21 | +1.46 | +0.58 |
| 전환 60: FL 대비 M 평균 대기 증가(틱/건) | +1.19 | +0.90 | +1.05 |

각 수치는 기존 표의 반올림 값 차분이다. 가령 전환 0에서 p=.50의 M은 공용 F보다 정시율 및 대기가 모두 불리하다. p=.80, 60틱의 0.58%p는 실제 효과를 보장하지 않으며 짝별 CI가 없으므로 유의성 미확인. 전환 60틱은 30분의 일률적 가상 penalty이며 실제 빈 거리/이동시간으로 계측한 값이 아니다. 0과 60의 결과가 다르다는 것만으로 실측 손익분기 시간을 선형 보간하면 안 된다.

기존 대용치 J=wW+xR'에서 R'=전환 차량-틱/출시 요청 수 [틱/건], w,x는 대용 비용/(틱). 당시 w=x=1. 기존 표에서 R'=J−W를 추출하면 M이 FL을 이기는 대용비용 조건:

$$
x/w > (W_M-W_{FL})/(R'_{FL}-R'_M),\quad w>0.
$$

| p | W_M−W_FL | R'_FL−R'_M | x/w 경계(반올림된 표에서 재계산) |
|---:|---:|---:|---:|
| .20 | 1.19 | 5.51 | 약 0.216 |
| .50 | 0.90 | 6.53 | 약 0.138 |
| .80 | 1.05 | 3.38 | 약 0.311 |

이 경계는 **합성 대용 장부의 사후 민감도**일 뿐 실제 차량 전환시간, 실제 운송비/정지비 비율, 실제 원래 장부에서의 임계값을 의미하지 않는다. x/w가 0이면 대기비용으로는 FL이 우세하다. 경계의 계산은 기존 표에 대한 자체 산술이며 새로운 실험이나 신뢰구간이 아니다.

실제 원래 장부는 대기 요청 하나의 시간에 일정하게 비용을 부과하지 않고 공장의 동시 부품 부족과 작지 완료 시점에 따라 달라진다. 또한 기존 가상 전환 페널티는 클래스 라벨만 바뀌면 시간 추가라는 설계로, 실제 같은 위치에서 다른 클래스 운송이 무료인 경우나 같은 클래스에서도 멀리 공차 이동하는 경우를 표현하지 못한다. 측정 전에 60틱을 현실 계수로 승인하면 안 된다. 출처: 기존 X007 및 내부 브리프(공개 URL not found).

## 7. 공용 큐/부분 유연 구현에서의 재현 실패를 예방하는 벤치마크

### 7.1 새 공개 자료와 확인 범위

| 자료 | 사용할 수 있는 검증 | 적용 한계 |
|---|---|---|
| van Dijk & van der Sluis (2005) AE 5/2005, Table 1/2 https://pure.uva.nl/ws/files/3821611/95002_338fulltext.pdf | 짧고 긴 작업·단방향/양방향 overflow·threshold 수치 재현 대상 | 코드 공개 위치 및 원래 실험의 전체 RNG/초기조건: not found |
| Whitt (1999) Management Science §2/4 https://www.columbia.edu/~ww2040/Partition99.pdf | 혼합분산을 반영한 M/G/s와 동종 M/M/s 오용을 검증 | 근사값을 exact oracle로 쓰지 않음 |
| Hindy Ling et al. (2024) Heliyon, Appendix B 및 QBD https://pmc.ncbi.nlm.nih.gov/articles/PMC10907676/ ; https://doi.org/10.1016/j.heliyon.2024.e25344 | 대기공간 분리·서버 공용·유한 큐의 특수 Markov 분석 | 서비스 거절을 허용하는 대안 벤치마크만. TAKT 외생 수요 삭제 금지 |
| Iñaki Ucar, Bart Smeets, Arturo Azcorra (2019), Journal of Statistical Software 90(2),1–30, simmer https://www.jstatsoft.org/article/view/v090i02 ; https://doi.org/10.18637/jss.v090.i02 ; https://github.com/r-simmer/simmer | 독립 DES 엔진, 학술 페이지에 R 및 R/Julia 재현 코드 링크가 있음 | 이 코드가 X007의 M-model 완성본이라는 증거는 not found; 실제 실행 미수행 |
| simmer 공식 API https://r-simmer.org/reference/add_resource ; https://r-simmer.org/reference/select.html | resource 용량·무한/유한 큐·선점 여부·선택 규칙 검사 | available의 의미는 capacity>0이며 반드시 현재 빈 서버라는 뜻이 아님. finite queue에서 거절 발생 가능. 중앙 원자적 공유차 관리가 별도로 필요 |
| 본 보고서 §4.4–4.5 | 계산 오차가 없는 29대·두 클래스·한정 horizon의 exact unit test | 실제 자동차 비용 모델의 검증은 아님 |

### 7.2 정확한 소형 확률 모형으로 구현 버그를 먼저 배제

[제안/자체 유도] 1/1/1의 소형 M-model에서 지수 도착 λ_i, 지수 완료율 μ_ig, 두 클래스별 제한된 대기공간 K_i의 검증용 CTMC를 구성한다. 상태 x=(q_U,q_A,b_UU,b_AA,b_UF,b_AF)와 필요한 큐 순서 정보. 각 b는 현재 점유 대수, b_UF+b_AF≤1. 도착/완료 후 동일한 비선점 결정 규칙으로 상태를 갱신한다. 유한 큐 초과 도착은 거절 카운터로 기록하는 **별도 벤치마크 가정**. 실제 TAKT에서는 거절 없이 적재/대기를 보존한다. λ 및 μ의 단위는 각각 건/틱 및 완료/틱. 가능한 사건 x→y의 rate를 더해 생성행렬 Q_xy를 구성하고 Q_xx=−Σ_{y≠x}Q_xy. 초기확률 행벡터 p(0)에서

$$
p(t)=p(0)e^{Qt},\quad
E[q_i(t)]=\sum_x p_x(t)q_i(x).
$$

정상상태가 존재하는 작은 검증 모델은 πQ=0, Σπ=1. 확률합, 비음수, 각 상태의 차량 ID 보존을 검증. 유한 상태의 전이행렬을 직접 구성하는 절차는 표준 CTMC 평형/시간 방정식의 적용이며 참고할 공개 분석 예는 Hindy Ling et al. (2024) Appendix B https://pmc.ncbi.nlm.nih.gov/articles/PMC10907676/ . 그 논문이 이 1/1/1 전체 상태를 실행해 주는 코드를 공개했다는 뜻이 아님. exact 수치가 명시된 같은 파라미터의 공개 29대 CTMC: not found.

고정 H 및 빈 시스템의 transient 결과와 steady-state 결과를 혼용하지 않는다. 원래 30초 정수 틱 시뮬레이터가 지수 시간을 올림한다면 rate λ와 μ를 가진 연속시간 모델과 완전히 동일하지 않으므로 동일 이산 시간 규칙으로 비교하거나 discretization 차이를 별도 계측한다. 실제 판에서 임의 warm-up 구간을 버리면 시작 재고·작지·휴식의 의미가 사라진다(실험 정의의 문제). 출처: 기존 일반 조사 §5–7, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md .

## 8. TAKT의 장부와 실험: 거짓 승리를 가려내는 판정 계약

### 8.1 원래 총비용과 정시율은 보존

[내부/정의] 원래 장부(종료 경계 포함 여부는 코드의 실제 정의 유지):

$$
C_{\rm orig}=\sum_{t,p}c_p^{stop}I_p^{short}(t)
+\sum_{k:\mathrm{closed\ in\ run}}q_k c_k^{late}(C_k-d_k)^+
+C_{\rm truck}+C_{\rm inventory}+C_{\rm other}.
$$

c_stop [비용/틱], I_short [0/1]은 원래 생산 부족 비용 조건, q_k [작지 수량], c_late [비용/(수량·틱)], C_k,d_k [틱], 트럭/재고/기타 항 [비용]. 어떤 팔도 기존 요율·범위·조건을 조정하지 않는다. OTIF는 판 안에 납기가 든 작지 수 N_due를 분모로 하여 납기 이전 또는 당일 완료한 작지 수를 나눈 비율. 운송 요청, 수량, 완료 건만의 분모로 바꾸지 않는다. 클래스별 OTIF는 목적 생산공장의 작지로 분리하여 동일 분모 규칙 유지.

[정리-자체 반례] 동일한 연체 작지 한 건을 판 내에 완료하는 정책은 양의 지각비용을 내지만 다른 정책이 그 주문을 판 끝까지 미완료 상태로 두면 해당 항은 0. 나머지 모든 항이 동일하면 기존 비용상 미완료 정책이 이길 수 있다. 전체 정시율에 이미 연체한 한 건을 완료하는지 여부는 직접 영향을 주지 않으며, 여러 작지의 정시 개선과 연체 청산이 같이 일어날 때 비용과 OTIF가 반대로 움직일 수 있다. 원래 장부를 고치지 않고 보조 진단만 계산:

$$
C_{\rm open}(H)=\sum_{k:\mathrm{open\ at}\ H}
q_k c_k^{late}(H-d_k)^+,\qquad
C_{\rm sensitivity}=C_{\rm orig}+C_{\rm open}(H).
$$

보조 장부는 종료까지 누적된 미완료 작지 지각을 계측하는 대안이지 미래 완료비용 예측이 아니다. 원래 원장과 결과가 역전되면 장부 의존적 결론으로 표시하고 운영 채택 보류. 기존 원장을 몰래 대체하지 않는다. 출처: 00-PROJECT-BRIEF.md §Findings, 공개 URL not found; 기존 X007 §7 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md .

### 8.2 교차 풀 유휴: 잘못된 계산은 제한 정책을 과도하게 비난하거나 보호한다

[제안] 틱 t에 합법적 빈 차량과 시작 가능한 투어를 대상으로 0/1 변수 z_vj(t)를 둔다. 기존 E_vj(t)=1이면서 하드 풀 또는 임계값 때문에 P_vj(t)=0인 간선에만 z를 허용한다. 한 차량 최대 1, 각 운송 요청은 여러 투어 후보에 들어 있어도 최대 한 번, 도크·운전자·적재·예약의 공동 제한을 준수한다. 단순한 이분 매칭은 후보가 서로 독립일 때만 정확하고, 공유 정차·요청·도크의 동시 사용 제약이 있으면 집합 패킹 제약을 추가한다.

$$
m(t)=\max \sum_{v,j} z_{vj}(t),\quad
\sum_j z_{vj}\le1,\quad
\sum_{v,j:r\in j}z_{vj}\le1\quad(\forall r).
$$

자기 풀에서 실제로 배차할 수 있는 일은 배제하거나 동일 시각의 공동 대조에 함께 넣는다. X=Σ_t m(t)/(29H) [무차원]은 가능한 제한 해제 배차 기회의 순간 상한을 누적한 진단이다. 같은 미래 작업이 여러 틱에 등장할 수 있으므로 이것을 실제 잃은 완료 건수, 절감 차량 수, 화폐 비용으로 해석하지 않는다. 필요하면 유휴 합법 차량-틱을 분모로 한 지표도 병기(분모 0이면 NA). 같은 순간에서 풀 게이트만 해제한 단기 반사실 및 전체 판 짝 비교로 실제 정지·지각 영향을 검증한다. 차종/도크/운전자 자원 제약과 정보 지연을 유지한다.

원래 장부의 직접 항별 비용 차이:

$$
\Delta C=\Delta C_{\rm stop}+\Delta C_{\rm late}
+\Delta C_{\rm truck}+\Delta C_{\rm inventory}+\Delta C_{\rm other}.
$$

차량-틱 X에 29→40대의 평균 2.16 비용단위/차량-틱을 곱해 이 식에 추가하지 않는다. 내부의 증차 평균은 개별 위치·시각의 기회비용과 동일하지 않으며 이미 비용 항에 반영된 손실을 이중 계상할 위험이 있다. 같은 시간 snapshot에서 실제 배차로 인한 비용 차이를 측정하고 여러 게이트가 상호작용하면 잔차를 명시한다. 반대 게이트만 해제해 얻는 서비스 증가 및 원래 비용 절감이 전용의 절약을 압도한다면 해당 split은 기각. 출처: 내부 브리프(공개 URL not found); 기존 X007 §7.5 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md ; 운송 자원 관점 Powell (1986) https://doi.org/10.1287/trsc.20.2.117 .

### 8.3 동일 29대의 사전 등록 비교 — 합성 판과 실측 판의 분리

기존 연구의 후보를 살리되 다음 음성 대조를 추가한다. 모든 실제 팔에서 동일 29대 차량 ID, 출발 위치·운전자 상태·초기 재고·작지·외부 수요 hash·법적 제약·투어 후보 생성·도크·장부·H를 봉인한다. 클래스 전환 시 운전시간 리셋 금지. 임금/감가/연료/재고 등 실제 장부 적용. 기존 판에서 빈 복귀 정책이 켜져 있으면 전용화 실험만으로 바꾸지 않는다.

| 비교 팔 | n_U/n_A/n_F | 반증 대상 |
|---|---|---|
| P0 실제 봉인 기준 | 0/0/29 | 현 공용 배차보다 우월? |
| P1 강한 공용 | 0/0/29 | 위치·도크·납기·BOM·서비스시간 고려 시 이득이 남는가? |
| P-copy/P-soft | 0/0/29 | 하드 풀 자격의 필요성, 예약 정책 복제·해제 |
| D | n_U+n_A=29, F=0 | 공유가 없어도 충분한가? |
| M0 | F=1..6, 합계29 | 즉시 overflow, threshold 불필요? |
| M1 | 같은 분할 | threshold 및 예약이 추가 이득을 주는가? |
| M-direction | 기본 전용군의 단방향 또는 양방향 합법 spillover; 29대 한 번만 계산 | 양방향이 반드시 좋은가? 별도 F가 필수인가? |
| M-wide | F=7..28 및 가능한 극단 | 작은 공유가 부하 예측 오류에서 붕괴하는가? |
| M-wrong | 13/13/3 | 고정 분할을 틀린 수요 구성에 사용했을 때 |

[제안] p=20,35,50,65,80%는 기존 X007과 일치하는 사전 stress 목표이며 실제 수요값이 아니다. p는 baseline offered workload 기준으로 측정하며 팔별 완료 건 비율이 아니다. 원본 판의 외부 주문을 고정한 주 실험과 다섯 믹스가 실제로 재현되지 않을 때의 명시적 합성 스트레스는 분리한다. 모든 스트레스 팔 내부의 외부 추적은 동일. 예측 p_hat은 학습용 과거 판에서만 산출하고 검증 판의 실제 미래 p를 읽지 않는다. 균형 p_hat으로 극단 p, 극단 p_hat으로 반대 극단 p, U/A 교차 피크·동시 피크·도크 막힘·운전자 휴식 동시 발생을 교차 시험한다. 같은 부하에서도 장거리 분포, 작업시간 CV, 납기 여유, 혼합 투어 비중이 다르면 따로 보고한다. 실제 값은 계측 전 not found.

기존 브리프의 빈 복귀 제거 실험은 29대·15짝에서 정시율 +3.06%p [2.07,4.11], 비용 +3.27% [-2.31,8.82], 도크 대기 약 1.7배를 보고했다. 이것은 전용화 효과나 비용 증가의 확정값이 아니다. 물류 경로 변경 하나로도 원래 비용과 서비스 방향이 달라질 수 있다는 내부 예로만 사용한다. 출처: 00-PROJECT-BRIEF.md (공개 URL not found).

### 8.4 공통 시드도 실패한다 — 실제 부정 연구

[논문-계산] R. D. Wright, T. E. Ramsay Jr. (1979), On the Effectiveness of Common Random Numbers, Management Science 25(7), 649–656, https://doi.org/10.1287/mnsc.25.7.649 . 재고 모의실험에서 CRN이 음의 반응 상관을 만들고 오히려 분산을 늘린 경우를 보고. 출판사 초록 확인. 공통 난수로 얻는 분산 감소가 자동 보장되지 않는다.

[논문-정리] Paul Glasserman, David D. Yao (1992), Some Guidelines and Guarantees for Common Random Numbers, Management Science 38(6), 884–908, 저자 원문 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . 사건시간의 단조성·연속성 등 특정 조건을 검토한다. 직접 확인한 첫 페이지의 식:

$$
\operatorname{Var}(Y_M-Y_P)=
\operatorname{Var}(Y_M)+\operatorname{Var}(Y_P)
-2\operatorname{Cov}(Y_M,Y_P).
$$

같은 시드라도 정책에 따라 이벤트 순서가 달라지면 외생 주문이나 장애 난수가 다르게 배정될 수 있다. 공통 입력의 동일성은 외생 추적 hash와 이벤트 ID 기반 난수 매핑으로 확인한다. 실제 paired 출력의 공분산, 상관, 차이 분산을 보고한다. 공분산이 음수이면 같은 표본수에서 분산 감소 효과는 역전될 수 있다. 이는 공통 외생 수요를 바꾸라는 뜻이 아니며 비교의 정밀도와 표본수 계획을 재검토할 근거다. 실제 TAKT paired 상관: not found.

### 8.5 반증·채택·판정 보류를 분리

각 독립 시드 s에서 원래 비용 C_{P,s}>0이면 D_s^C=(C_{M,s}−C_{P,s})/C_{P,s}, D_s^O=OTIF_{M,s}−OTIF_{P,s}; 비용 기준 0이면 사전 정한 절대차. 기준 정책과 강한 공용 각각 비교. 평균의 짝별 신뢰구간은 표본 독립과 적절한 분포 근사에서

$$
\bar D\pm t_{1-\alpha/2,n-1}s_D/\sqrt n .
$$

비용 상대차의 평균과 평균 비용의 상대차는 서로 다른 추정량이므로 사전에 선택한다. OTIF는 시드별 비율 차이이며 개별 작지를 독립 표본으로 취급하지 않는다. 자세한 terminating simulation 분석: Averill M. Law (2015, Winter Simulation Conference), https://informs-sim.org/wsc15papers/188.pdf (기존 일반 보고서 근거). 분석용 시드·검증용 시드 분리, 다중 후보/비교에는 사전에 정한 조정 및 독립 검증 사용. 15짝이면 충분하다는 근거: not found.

- 동시 개선의 엄격 기준: 검증 짝 신뢰영역에서 ΔC의 상한<0, ΔOTIF의 하한>0 (또는 사용자가 봉인한 실무 최소 중요차를 적용), U/A 각각의 보호 조건, 새 법 위반 없음, 새 blocked work order 없음, 외생 추적 동일.
- 비용과 서비스가 반대 방향인 경우 joint improvement가 아니며 trade-off로 별도 표시. 실제 판정 계약의 상대 비용 마진/정시율 숫자는 제공되지 않아 not found; 임의 설정하지 않는다.
- 모든 후보가 실제로 유효하고 비용·서비스 중 하나의 개선 불가능을 공동 신뢰영역으로 뒷받침하면 사전 정의한 후보군의 가설을 반증. 어떤 split도 검증 기준을 통과하지 못했지만 구간이 넓으면 운영 채택은 기각하고 지식 판정은 inconclusive. null 결과를 동등성 또는 부존재의 증명으로 읽지 않는다.
- 29대의 3군 비음수 정수 분할은 (31 choose 2)=465개. 좁은 1..6 공유 탐색의 실패로 전체 465개 및 모든 동적 임계값 정책의 실패를 주장하지 않는다. 정적 절단 불가능성을 입증한 후보는 제외 가능. 다른 후보의 실패 범위를 기록한다.
- 교차 유휴/실제 가능한 게이트 해제의 손실이 전용화에 의한 거리·도크·정지·지각 절감을 넘고 OTIF도 개선하지 못하면 해당 분할의 경제 메커니즘 반증. X 자체만 크다는 이유로 무조건 기각하지 않고 원래 장부와 반사실 결과를 대조한다.
- 공용 P-copy 동치 테스트가 실패하거나 입력 hash가 다르면 설계/구현 실패로 분류. P-soft가 같은 서비스·비용 또는 더 좋은 결과이면 하드 전용 필요성 미입증. 종료 지각 보조 장부가 원래 원장과 방향을 바꾸면 별도 장부 문제를 판정 대기로 남긴다.

## 9. 조사에서 확보하지 못한 것, 결정한 것

| 요구 증거 | 상태 |
|---|---|
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 실제 운영의 29대 U/A/F 최적 split·반례 | not found |
| 동일 TAKT 엔진·장부·법적 제약·외생 수요의 실제 29대 paired run | not found. 실제 엔진 실행하지 않음 |
| 29대에서 공유 3대가 충분하다는 정리 또는 실증 | not found; 자체 §4.4에서는 13대가 필요한 반례 |
| 차량 위치별 전환 시간·공차 거리·실제 비용, 도크 상태 및 U/A 수요 피크 상관 | not found |
| Legros 2015 최종판의 세부 수치표, van Dijk 2009 최종판 전체 수치표 | not found. van Dijk는 공개 2005 기술보고서 수치만 사용 |
| Song 2022의 null이 2024 최종 논문에서 동일 표·추정치로 유지된지 | not found; 버전을 구분 |
| 별도 연구팀의 자동 트럭 대상 실패한 재현/부정 현장연구 | not found; 인력 행동/콜센터 분석으로 대신 실증했다고 주장하지 않음 |
| 공개 exact two-class 29-truck M-model 실행 코드 및 법정 휴식·작지 장부 benchmark | not found; 공개 큐/엔진과 자체 작은 반례만 확인 |
| 동일 29대 합성 비용대용치의 원래 시드별 표 및 CI | 기존 보고서 평균만 읽음; 이번에 재실행하지 않음 |
| 출처 접근 | 일부 출판사 403/timeout, PMC CAPTCHA 및 다수 PDF screenshot cache miss. 검색 노출 초록·저자 공개 PDF 텍스트와 확인 가능 범위의 수치만 사용 |

연구자가 별도 승인 없이 설정한 것은 합성 26건 wave, 5/21 등 정수 수요 혼합, 14/15/0 및 13/13/3 비교, 1/1/1 CTMC 검증 설계, P-copy/P-soft, 단방향 팔, 7..28 공유 탐색, 임계값 변수 및 추가 반증 계측이다. 모두 검증 설계 또는 자체 수학적 예이고 실제 운영 정책의 변경이 아니다. 실험 계산은 정확한 산술 및 기존 표 차분이며 새 실제 엔진 실행이나 독립 문헌 재현을 주장하지 않는다. 다른 연구 파일·코드·장부를 수정하지 않는다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 반증 시각의 권고 | 지원 출처 |
|---|---|
| 하드 전용화 전에 공용의 전용 정책 복사·소프트 예약을 대조 | 자체 정책집합 증명 §4.2; Chen & Dong 2024 Lemma 3 https://www.columbia.edu/~jd2736/publication/Flexibility_queues.pdf |
| 평균 개선에도 소수 클래스 지각·대기·정지 악화 검사; 단방향 overflow도 별도 팔 | van Dijk & van der Sluis 2005 Table 1/2 https://pure.uva.nl/ws/files/3821611/95002_338fulltext.pdf ; 2009 https://doi.org/10.1016/j.ejor.2008.06.014 |
| 클래스별 서비스시간 평균뿐 아니라 분산·꼬리와 납기목표를 검사 | Whitt 1999 https://www.columbia.edu/~ww2040/Partition99.pdf ; Cao et al. 2021 https://doi.org/10.1287/opre.2019.1976 |
| 공유 3대 고정 금지; 동시 피크·예측 실패·용량 절단 및 더 큰 공유 검토 | 자체 29대 반례 §4.4; Chen & Dong 2024 https://doi.org/10.1007/s11134-024-09926-x ; Désir et al. 2016 https://doi.org/10.1287/opre.2016.1482 |
| 사람의 노력·고객 소유 효과를 자동 트럭 처리율에 넣지 않음 | Song et al. 2022 null https://flora.insead.edu/fichiersti_wp/inseadwp2022/2022-55.pdf ; 최종판 2024 https://doi.org/10.1287/msom.2023.0202 ; Wang & Zhou 2018 https://doi.org/10.1287/mnsc.2017.2781 |
| 실제 가까운 거점에서 경계 제거의 이득도 검증; 인위적 전환 페널티 금지 | Pillutla et al. 2026 https://doi.org/10.1287/inte.2025.0279 ; Powell 1986 https://doi.org/10.1287/trsc.20.2.117 |
| 유한 큐 거절·선점·이중 공유차를 코드 단위검증으로 탐지 | Hindy Ling et al. 2024 https://doi.org/10.1016/j.heliyon.2024.e25344 ; Ucar et al. 2019 https://www.jstatsoft.org/article/view/v090i02 ; https://r-simmer.org/reference/add_resource |
| 원래 장부·외부 수요·법규 고정, 종료 미완료는 보조 계측; 같은 시드의 출력 상관도 확인 | 기존 X007 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X007/webgpt.md ; EU https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; Wright & Ramsay 1979 https://doi.org/10.1287/mnsc.25.7.649 ; Glasserman & Yao 1992 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf |
