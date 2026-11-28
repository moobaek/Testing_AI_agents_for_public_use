---
id: H1-grok
question_id: H1
domain: logistics
source: grok
title: 지각 비용 가설 · 연구자료 — 지평 끝 효과 · 미완료 작업의 지각 정의 · 기간 누적 비용 · 우측 절단
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H1 · 그록 원문

- 질문: 지각 비용 가설 · 연구자료 — 지평 끝 효과 · 미완료 작업의 지각 정의 · 기간 누적 비용 · 우측 절단
- 그록 id: 20261127234257-xn5z
- 저장: 2026-11-28 09:13 KST

---

학술 문헌에서 이 평가 편향이 어떻게 이름 붙고 처리되는지, 1차 출처를 찾아 확인하겠습니다.핵심 문헌의 정의와 공식을 원문에서 확인하겠습니다.확인한 사실만 정리한다. 이 현상은 문헌에서 한 이름으로만 불리지는 않는다. 일정계획 시뮬레이션에서는 **end effects**, 유한·롤링 지평 계획에서는 **end-effects / end-of-horizon effect**, 통계에서는 고정 시각에 관측을 끊는 **제I형 우측 검열(right censoring)**이다.

## (a) 지평 끝 효과와 종료 조건

**확정.** 유한 지평의 최적해가 더 긴 시계의 최적과 어긋나는 것을 end-effects라 한다. 로트 사이징에서 흔한 형태는 기말 재고를 0으로 두는 것이다 (Fisher, Ramdas, Zheng, *Management Science* 47(5), 2001).

롤링 스케줄은 다기간 문제를 풀고 첫 기간만 실행한 뒤 모형을 갱신하는 절차다. 계획 구간이 길어질수록 2차 비용 모형의 비용이 단조 개선되고, **종료 조건(terminal conditions)**이 성능을 크게 바꾼다는 해석 결과가 있다 (Baker, Peterson, *Management Science* 25(4), 1979).

Stadtler (*Management Science* 46(2), 2000)는 지평 너머를 보도록 모형을 고친다. 지평 밖에 영향을 주는 고정비는 그중 일부만 목적식에 넣는다. Fisher 등(2001)은 단기 모형의 목적식에 기말 재고의 평가항 \(V(I_T)\)를 넣는다.

**여러 제안이 공존.** 지평을 늘리는 것, 기말 재고 제약, 종료 가치 \(V(I_T)\), 고정비의 일부만 인식. 하나의 공식이 표준으로 고정되어 있지는 않다. 제어 이론의 터미널 페널티 오차 한계는 이번 범위에서 확인하지 못했다.

## (b) 미완료 작업의 지체

**확정된 정의** (Conway, Maxwell, Oldziey, IFORS 제4회 회의 논문집, Wiley, 1966, “Sequencing Against Due-Dates”):

- 지연 \(L = C - d\)
- 지체 \(T = \max(0,\, C - d)\)

정적 일정계획은 모든 작업이 끝나므로 미완료가 없다. 동적 잡샵 실험에서 그들이 쓴 절차는 다음과 같다.

- 같은 job tape
- 선행 15건 적재, 처음 200건 통계 폐기
- 표본은 번호 201–2200(또는 201–6200)의 **고정 코호트**
- **그 코호트의 모든 작업이 끝날 때까지 런을 연장** (약 300건을 더 도착시켜 완료를 확보)
- 초기·말기 자료를 버려 “end effects”를 줄임
- 지각 비율 \(f_t = m/n\) (\(m\): \(T>0\)인 작업 수, \(n\): 표본 작업 수), 조건부 평균 지체, 평균 지체

즉 표준 실험 관행은 미완료를 지체 0으로 두는 것이 아니다. 코호트가 모두 완료될 때까지 돌려 검열을 없앤다. 미완료에 \(T=0\)을 부여하라는 정의는 확인되지 않았다 (**not found**).

## (c) 시간 가중 백오더와 완료 시점 지체

**확정.** 백오더 비용은 서로 다른 모형이다 (Jensen, *Inventory Analysis: Deterministic – Shortages*; Rossetti, *Analysis of Inventory Systems*, ch. 8, Zipkin 2000 ch. 6과 Hadley & Whitin 1963을 정리).

1. 건당 고정비
2. 단위당, 대기 시간과 무관 (\$/unit, “per unit short”)
3. 대기 시간에 비례. 사이클 비용은 부족량의 적분에 비례 (\$/unit-time)

Rossetti §8.2: 시간 평균 백오더에 (단위당·시간당 비용)을 곱하면 **얼마나 오래 기다렸는지**를 부과한다. §8.9.5: 단위당 일시 비용과 단위·시간당 비용은 같은 양의 두 단위가 아니라 서로 다른 주장이다. Hadley–Whitin 근사(\(Q,r\))의 고전적 형태는 단위당 부족 비용이다.

Huh, Janakiraman, Muharremoglu, Sheopuri (*Operations Research* 59(4), 2011)는 세 성분을 둔다. (i) 기간 내 백오더 수에 대한 증가 함수, (ii) 백오더가 있는 기간의 고정비, (iii) 고객이 백오더된 **기간 수**에 대한 증가 함수.

**정의에서 따라오는 등식** (별도 정리로 출판된 것은 **not found**). 납기 \(d\), 완료 \(C\le H\), 요율 \(b\), 수량 \(q\)이면

\[
\int_d^{C} b q\,dt = b q (C-d) = b q\, T.
\]

완료가 지평 안에 있으면 두 부과액은 같다. \(C>H\)이거나 미완료이면 완료 시점 일시 부과는 0이고, 적분은 \(d<H\)일 때 \(b q (H-d)\)이다.

**미완료를 공짜로 보이게 하지 않는 쪽은 시간 적분(단위·시간당)이다.** 라인 스톱 비용은 이미 이 형태다. 완료 순간에 \((\text{늦은 tick})\times(\text{수량})\times(\text{요율})\)을 한 번 부과하는 (b)만 미완료를 0으로 둔다. 그 적분은 최종 지체의 하한이지, \(H\) 이후 남은 지체까지 포함하지는 않는다.

## (d) 우측 검열, Kaplan–Meier, 제한 평균

**확정** (생존분석). 제I형 우측 검열은 정해진 시각에 관측을 멈춘다. 아직 사건이 없는 개체는 그 시각에 검열된다.

Kaplan, Meier (*JASA* 53, 1958) product-limit: 사망 시각 \(t_r\le t\)에 대해

\[
\hat P(t)=\prod_r \frac{N-r}{N-r+1}.
\]

제한 평균 생존시간 (Irwin, *Journal of Hygiene* 47, 1949; Calkins 등, *BMC Medical Research Methodology* 18:27, 2018이 정리):

\[
A(t^*)=E[\min(T,t^*)]=\int_0^{t^*} S(t)\,dt,
\]

Kaplan–Meier 계단에 대한 추정은 \(\widehat A(t)=\sum_k \hat S(t_{k-1})(t_k-t_{k-1})\). 곡선이 0까지 내려가지 않으면 제한 없는 평균은 외삽 없이 추정되지 않는다. 검열 관측을 사건 시각 0으로 두거나 평균에서 빼는 것은 이 추정량이 아니다.

**시뮬레이션 산출 분석의 표준 절차로는 not found.** Law의 종료·정상상태 산출 분석, Alexopoulos의 산출 분석 개관에서 흐름시간·지체에 Kaplan–Meier를 쓰라는 권고는 확인하지 못했다. 유한 측정 구간의 흐름 지속시간에 Kaplan–Meier를 쓴 사례는 통신 흐름이다 (Sakai, Uchida, Tsuru, Oie, *IEICE Trans. Inf. & Syst.* E92-D(10), 2009). 제조 지체에 대한 같은 적용은 **not found**.

## (e) 종료형·정상상태, 런아웃, 고정 코호트

**확정** (Law, *Simulation Modeling and Analysis*, 5판, 9장; WSC 튜토리얼 본문). 종료형 시뮬레이션은 런 길이를 정하는 자연 사건 \(E\)가 있다. \(E\)는 시스템이 비워지거나, 그 이후에는 정보가 없거나, 경영이 지정한 시각이다. 같은 초기 조건과 독립 난수로 반복하면 반복 간 통계는 i.i.d.이다. 정상상태(비종료)에는 그런 \(E\)가 없고, 초기 과도(initial transient)를 워밍업·삭제(replication/deletion)로 다룬다.

8.6일이 평가 시계 자체이면 이 런은 종료형이다. 잡샵 문헌이 평균 지체를 추정할 때 쓴 표준은 그와 다르다. 런인을 버리고, **고정 코호트를 모두 완료시키는 런아웃**이다 (위 Conway 등 1966). 워밍업 길이의 수치 공식은 없다. Welch의 그래프 절차를 보수적으로 쓰는 것이 관행이다.

## (f) 공통 난수와 검열된 지표

**확정.** 공통 난수(CRN)는 차이 \(Y_1-Y_2\)의 분산을 줄이는 기법이다.

\[
\mathrm{Var}(Y_1-Y_2)=\mathrm{Var}(Y_1)+\mathrm{Var}(Y_2)-2\mathrm{Cov}(Y_1,Y_2).
\]

공분산이 양이면 독립 실험보다 분산이 작다 (Law 5판 11.2장; Conway 1966은 같은 job tape). 두 시스템의 평균 차이에 대한 표준 구간은 짝진 차이의 paired-\(t\)이다 (Law 5판 10.2.1절). 이 구간은 **실제로 기록한 산출**의 평균 차이에 대한 것이다.

검열된 성과지표에 대한 CRN 전용 정리, 또는 CRN이 검열 편향을 제거한다는 결과는 **not found**. 정책마다 미완료 비율이 다르면, 미완료를 0으로 둔 비용의 차이는 완결 지체의 차이가 아니다. 이것은 위 정의에서 따라오며, 그 문장 자체를 적은 논문은 **not found**.

## 표준으로 보는 수정

목적이 **정상상태 평균 지체**이면 표준은 고정 코호트와 전원 완료까지의 런아웃이다. 목적이 **이 유한 지평의 비용**(이번 8.6일)이면 표준은 지평까지의 시간 가중 백오더이며, 지평 이후가 중요하면 종료 상태의 종료 가치를 더한다. 미완료 지체를 0으로 두는 처리는 어느 쪽의 표준도 아니다.

| 이번 경우의 권고 | 근거 |
| --- | --- |
| (b)를 완료 시점 일시 부과에서, 납기 이후 \(\min(C,H)\)까지의 \(b q\) 적분으로 바꿀 것. 미완료·납기 경과 주문은 \(b q(H-d)\)를 이미 발생시킨 것으로 둘 것. 라인 스톱은 이미 이 형태이므로 유지. | 시간 가중 백오더: Rossetti ch. 8 (Zipkin 2000); Jensen, Deterministic – Shortages |
| \(H\) 이후 비용이 의사결정에 들어가면, 기말의 미완료 주문·재고에 종료 가치 또는 종료 조건을 더할 것. | Baker & Peterson (1979); Fisher, Ramdas, Zheng (2001); Stadtler (2000)의 지평 너머 인식 |
| 비교 대상을 정상상태 평균 지체로 바꿀 거면, 납기가 지평 안에 있는 주문만 코호트로 고정하고 두 정책 모두 그 주문이 끝날 때까지 런아웃한 뒤 CRN 짝 비교. | Conway, Maxwell, Oldziey (1966) |
| 지금 15쌍의 paired-\(t\)는 기록된 (검열된) 비용 차이의 구간이다. 지표를 바꾼 뒤 같은 시드로 다시 짝 비교할 것. CRN은 그 분산을 줄일 뿐 검열을 고치지 않는다. | Law, *Simulation Modeling and Analysis*, 5판, 10.2.1·11.2 |

출처:
Sequencing Against Due-Dates, Conway, Maxwell, Oldziey, Proceedings of the Fourth International Conference on Operational Research, 1966 — https://archive.org/stream/in.ernet.dli.2015.140660/2015.140660.Procreedings-Of-The-Fourth-International-Conference-On-Operational--Research_djvu.txt
Deterministic – Shortages, Paul A. Jensen, Operations Management / Industrial Engineering — https://utw11041.utweb.utexas.edu/ORMM/omie/computation/unit/invent_add/det_short.html
Continuous Review Systems, Rossetti, Analysis of Inventory Systems, ch. 8 — https://rossetti.github.io/RossettiInventoryBook/08-Chapter8.html
An application of restricted mean survival time in a competing risks setting, BMC Medical Research Methodology, 2018 — https://link.springer.com/article/10.1186/s12874-018-0484-z
Simulation Modeling and Analysis, 5th ed., contents (Law) — http://www.gbv.de/dms/ilmenau/toc/78312712X.PDF
Types of simulations with regard to output analysis (Law tutorial text) — https://sci-hub.ru/storage/dace/5437/d8d31f4fb497759b917312bfeeed6696/law2015.pdf
