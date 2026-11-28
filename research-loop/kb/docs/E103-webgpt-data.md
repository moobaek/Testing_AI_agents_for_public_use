---
id: E103-webgpt-data
question_id: E103
domain: simulation-evaluation
source: webgpt-data
title: 지배 비용 항이 다른 시나리오로 정책 효과를 일반화하는 조건
origin: platform_all/factory_automation_mvp_web/claude/backward-graph-boards-20261128.md — 판별 지배 항과 변동성이 달라 한 판의 식을 옮기기 어려움
---
# E103 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 구조가 다른 시뮬레이션 간 스케줄링 정책 전이 — 재사용 가능한 공개 근거와 검증 패키지

조사일: 2026-11-29. 관점: 공개 데이터, 벤치마크 인스턴스, 오픈소스, 재현 패키지, 대회. 기존 E103 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/E103/webgpt.md, 확인한 blob SHA 0ded2e2f8d0367e1eeadeab5aa0232d792cd3902)를 GitHub 플러그인으로 읽었다. 기존에 소개된 SMT2020, TU/e, ORTEC, CVRPLIB X, BonnTour의 단순 재열거는 하지 않는다. SMT2020은 독립 실행 구현 및 후속 실험의 분모 검산 목적으로만 다시 연결한다. Deep Research 미사용.

## 0. 결론과 근거 등급

**원천이 서로 다른 공장·운송 문제를 확보하고, 원천 계열 전체를 시험에서 분리하며, 동일한 외생 조건에서 기존 정책과 새 정책을 비교해야 한다. 같은 생성기의 난수만 바꾸는 것으로는 구조 전이를 검증할 수 없다.** 이는 이 조사에서 채택하는 시험 설계 원칙이다. 벤치마크는 그 자료에 들어 있는 구조와 제약에서의 성능만 보증할 수 있다. 코드 실행 일치, 물리적 입력 타당성, 대안 정책 효과를 서로 구별한다.

이번 조사에서 공개 JSPLIB 인스턴스 다섯 개의 원본을 직접 읽어, 별도의 소규모 이산사건 비교를 실제 계산했다. FIFO 대비 MWKR의 판 균등 상대 개선은 **+2.996%**, 최악 판 효과의 95% 동시구간은 **[-1.172%, +1.754%]**이다. 따라서 모든 판에서 개선한다고 결론 내릴 수 없다. 원천을 하나씩 제외한 효과 예측에서는 단일 구조 설명자 회귀의 MAE가 4.881 pp로 단순 평균의 2.286 pp보다 오히려 컸다. 이 수치는 아래 5절의 공개 입력+합성 변동 재현 실험 결과이며 산업 현장 측정값이 아니다.

| 증거 등급(본 보고서의 분류) | 확보되는 것 | 검증 가능한 주장 | 검증 불가능한 주장 |
|---|---|---|---|
| E0 코드·체커 | 실행기, 해 검증기, 테스트 | 제약과 결과 산출의 재현성 | 현장 데이터의 정확성 |
| E1 정적 문제 | 경로, 작업, 설비, 시간·용량 | 특정 인스턴스의 목적함수·해 타당성 | 온라인 확률적 정책의 효과 |
| E2 동적 시뮬레이터 | 상태·행동, 교란 발생기, 이벤트 | 명시한 모델 안의 정책 비교 | 실공장의 인과 효과 |
| E3 관측 운영 기록 | 실제 주문·배송·설비 관련 관측 | 입력 분포와 예측 성능, 기록의 재현 | 미실행 대안 정책의 성과 |
| E4 실제 개입 자료 | 배정·대안 정책·결과의 기록 | 식별 가정하의 대상 모집단 효과 | 다른 환경으로 무조건 전이 |

E4에 해당하는, 독립적인 자동차 부품 운송망과 반도체 공장을 아우르며 같은 스케줄링 정책의 대안별 현장 실행 결과를 제공하는 공개 자료: **not found**. 아래 자료는 E0~E3에서 사용하는 것이 타당하다. 분류 자체는 연구 루프용 제안이며, E1·E2·E3의 실제 차이는 JSPLIB https://github.com/tamy0612/JSPLIB, PySCFabSim https://informs-sim.org/wsc22papers/270.pdf, Amazon 배송 자료 https://doi.org/10.1287/trsc.2022.1173 의 원천 명세로 확인한다.

표기: [확립] 수학적 정의·명시된 자료/코드 사양, [보고] 원 저자의 실험값, [관행/제안] 우리 시스템을 위한 선택, [한계] 미확인 또는 가정에 민감한 주장. 공개 접근과 재배포 허락, 코드 라이선스와 데이터 라이선스를 분리한다. 파일 용량은 배포자가 명시한 경우만 제시하며, 다운로드하지 않은 아카이브의 실제 바이트 수는 not found로 표기한다.

## 1. (a) 관측 단위, 의사결정, 가용 정보와 성과 정의

### 1.1 정책의 계약

[관행/제안] 시나리오 s는 공정 경로, 설비와 용량, 부품 의존성, 자원·운송 네트워크, 수요 법칙, 교란 법칙, 관측 및 행동 인터페이스를 고정한 객체이다. r은 동일한 s에서 외생 확률 과정의 한 실현(seed pair)이다. t에서 가능한 행동 집합 A_s(t)와 결정 전 정보 I_s(t)를 명시한다.

$$
a_t=\pi_\theta(I_s(t)),\qquad a_t\in A_s(t).
$$

θ는 고정 정책 파라미터, t는 시뮬레이션 시간. A_s(t)는 설비·운송의 물리적 및 운영상 제약을 만족하는 행동만 포함한다. I_s(t)는 그 시점까지 실제로 공개된 주문, 작업의 진행 상태, 가용 자원, 관측된 고장, 명목 처리시간 등이다. 실제 미래 처리시간, 미래 주문·고장 시점, 정답 해를 넣지 않는다. 정적 문제에서 모든 주문이 t=0에 알려지는 것은 해당 시험의 조건이지 실제 온라인 문제의 가정이 아니다.

| 자료 유형 | 결정/관측 단위 | 결정 전 사용 정보 | 결과·분모 |
|---|---|---|---|
| JSPLIB | 가용 설비에 배정할 작업, 작업장 1개 | 원본 정적 작업 순서·명목 시간·현재 큐 | 완결 makespan, TU/인스턴스 |
| FJCS 셀 스케줄링 | 설비·셀·부품 작업 배정 | 정적 경로·대체기계·설정 및 이동 제약 | makespan과 총 지각, 시간/인스턴스 |
| PySCFabSim | lot/batch의 가용 작업 선택 | 시점별 lot, tool, release와 관측 상태 | lot 종류별 cycle time(day/lot), 정시율·비용 |
| Air Liquide IRP | 재고 보충·경로·차량 계획 | 원본 문제 명세상 알려진 수요·재고·제약 | 물류 ratio/인스턴스, 체커 통과 여부 |
| Amazon 실배송 | 관측 route, 내부 stop·package | 실제로 계획 시점에 공개 가능한 정보만 | 예측 오차, 순서 및 시간·용량 입력 적합성 |
| Flatland | 열차별 다음 이동·정지 | 현재 지도·예약·관측된 malfunction | 도착 열차 비율, 환경 step, 그룹 점수 |

각 자료 계약의 근거: https://github.com/tamy0612/JSPLIB ; https://doi.org/10.1016/j.dib.2023.109946 ; https://informs-sim.org/wsc22papers/270.pdf ; https://roadef.org/challenge/2016/en/sujet.php ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://flatland-association.github.io/flatland-book/challenges/neurips2020/envconfig.html . 마지막 표의 공통 정보 제한은 적용 설계 제안이다.

### 1.2 분모가 다르면 개선율도 다르다

[확립: 정의] 작업 j 완료시간 C_j, 납기 d_j, 주문 집합 J에 대해

$$
C_{\max}=\max_{j\in J} C_j,\qquad
T_j=\max(0,C_j-d_j),\qquad T_{\mathrm{sum}}=\sum_{j\in J}T_j.
$$

C_max는 전 작업이 끝날 때까지의 시간(TU 또는 명시 단위), T_j는 지각시간, T_sum은 작업별 지각시간 총합. 완료하지 않은 주문이 있는 유한 horizon 시험에서 C_max를 마치 모든 작업이 완료된 것처럼 계산하지 않는다. 본 프로젝트의 정시율은 horizon 내 납기 도래한 전체 대상 주문을 분모로 둔다. 권장 표기:

$$
OTIF_H=100\frac{\sum_{j\in J_H}1\{C_j\le d_j,\ q_j^{del}\ge q_j^{req}\}}{|J_H|},\quad J_H=\{j:0\le d_j\le H\}.
$$

q_j는 주문 수량, H는 horizon, C_j는 완료 시점(미완료는 +∞ 처리), 단위는 %. 분모 0이면 NA. 물류 프로젝트 기존 작지 정시율과 위 수량 조건까지 포함한 지표가 동일한지 계약에서 별도 확인한다. 기존 장부의 미완료 지각비 누락 가능성은 정적 benchmark의 makespan으로 해결되지 않는다. 종단 잔존 WIP, 납기 도래 미완료, 종료 비용 처리 규칙을 함께 보고한다. 지속 생산에서 미완료 lot을 고려한 목적함수의 외부 사례는 Tassel et al., WSC 2023 https://informs-sim.org/wsc23papers/160.pdf .

[확립: 정의] Y가 작을수록 좋은 성과라면

$$
D_{sr}=Y_{sr}(B)-Y_{sr}(A),\qquad
d_{sr}=100\frac{Y_{sr}(B)-Y_{sr}(A)}{Y_{sr}(B)} .
$$

B는 기존 정책, A는 후보 정책; Y는 비용, makespan 등 해당 단위. D는 원단위 개선, d는 기준값이 양수일 때 상대 개선 %. 같은 시드의 B와 A를 짝으로 묶는다. 평균 상대 개선 E[d]와 평균 비용 차이의 비율 100(E[Y_B]-E[Y_A])/E[Y_B]는 다른 estimand이다. 정시율 차이는 상대 %와 pp를 구분한다. 공개 대회 점수와 우리 장부의 비용 절감율을 동일시하지 않는다.

## 2. (d) 제조업 공개 재사용 자산

### 2.1 FJCS-SDFSTs-ITTs: 유연 작업장 셀, 이동, 순서의존 setup

**Deliktaş, Özcan, Ustun, Torkul (2024), Data in Brief 52, 109946.** 논문 https://doi.org/10.1016/j.dib.2023.109946 ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10751839/ ; 선행 방법 논문 Applied Soft Computing 113 (2021), 107890 https://doi.org/10.1016/j.asoc.2021.107890 .

- 데이터: https://data.mendeley.com/datasets/rtzby7pv7m/1 ; DOI https://doi.org/10.17632/rtzby7pv7m.1 (v1, 2023). 페이지의 Download All에서 원본 취득.
- 라이선스: CC BY 4.0, 출처표기 조건 https://creativecommons.org/licenses/by/4.0/ . 별도 실행 코드 라이선스·아카이브 정확한 바이트 수: not found.
- 규모: 43개 인스턴스와 해 자료. 그중 하나는 튀르키예의 기관차·객차 제조 환경에 기반한다. 다른 인스턴스를 모두 독립 실측 공장으로 세면 안 된다.
- 구조: 셀 간 운송 시간, 대체 설비, 제품군 순서의존 setup, 예외 부품과 재진입을 고려하며 makespan 및 총 지각을 다룬다. 근거: 위 논문 및 데이터 설명.
- 활용: 우리 공장의 다단계 이동·setup 제약을 입력 스키마 및 체커 수준에서 독립 검증한다. setup 없는 JSSP에서 얻은 정책이 셀 간 이송과 setup을 고려해도 유효한지 별도 홀드아웃한다.
- 한계: 정적 스케줄링 인스턴스이며, 고장 및 미래 수요·실제 재계획의 확률 법칙이나 정책 A/B 현장 측정이 자동으로 제공되는 것은 아니다. 해가 모든 목적의 인증된 최적해인지, 산업 사례의 관측 오류나 버그 이력이 공개되었는지: not found. PDF/PMC 일부 재열람 접근 제한이 있어 배포 설명 및 원문 색인으로 교차 확인했다. 실제 아카이브 실행 미수행.

### 2.2 Flexible packaging: ERP 기반 생산 주문과 기계·공정·규격

**Masmur Tarigan, Mendeley Data v1 (2025)** https://doi.org/10.17632/h66hb89k6z.1 ; 다운로드 https://data.mendeley.com/datasets/h66hb89k6z/1 . 관련 논문 Tarigan, Gaol, Gunawan, Budiharto (2025), IEEE Access 13, 193020–193031, https://doi.org/10.1109/ACCESS.2025.3630184 ; https://ieeexplore.ieee.org/document/11231322/ .

| 항목 | 확인 내용 |
|---|---|
| 접근 | Mendeley Download All / 개별 XLSX |
| 권리 | CC BY 4.0 |
| 크기 | 6개 XLSX: machine, process, routing, width, product type, data order. 배포 페이지 표시 개별 파일 약 9.23–18.9 KB |
| 출처 | 논문이 ERP와 산업 검토를 사용한 포장 제조 환경을 보고 |
| 실제 행 수·고장 계층별 수 | not found |
| 코드 및 실행환경 | not found |
| 알려진 개별 결함 | not found; 이번 조사에서 실제 XLSX 파싱·검산 미실시 |

[보고] 해당 논문은 기존 GA/dispatch 방법에 대한 새 접근의 total penalty 18.7%, makespan 24.3%, workload imbalance 21.5% 감소를 보고한다. 각 감소율은 논문 비교 대상·목적함수에서의 수치이다. 원 비교 분모의 절대량, 동일 seed별 차이, 외부 공장별 신뢰구간: not found. 출처 위 IEEE 논문. 이 값은 E103 전이율의 사전 효과 크기로 채택하지 않는다.

[제안] 이 자료를 별도 제조 family로 지정하고 폭/제품규격/설비 적합성 등을 변환한 후, 우리 공정 경로 중심 정책이 새로운 제조 제약에서도 타당한 행동을 하는지 시험한다. 같은 ERP 원천에서 나온 주문을 행 단위로 무작위 분할한 것은 새 공장 전이가 아니다.

### 2.3 PySCFabSim: 반도체 DES 실행·재현 패키지

**Kovács, Tassel, Gebser, Seidel (2022), Winter Simulation Conference, 2663–2674.** https://doi.org/10.1109/WSC57314.2022.10015524 ; 저자 공개 논문 https://informs-sim.org/wsc22papers/270.pdf .
코드 https://github.com/prosysscience/PySCFabSim-release ; 소개 https://prosysscience.github.io/PySCFabSim-release/ .

- GitHub에서 LICENSE 직접 확인: MIT, Research Group Production Systems, blob 54131b91f2acd415b6c2f6e0382f156efab538f8. https://github.com/prosysscience/PySCFabSim-release/blob/master/LICENSE .
- README 직접 확인: blob 2d864c5980c5710bb8361b5504ded6b2b92adc78. https://github.com/prosysscience/PySCFabSim-release/blob/master/README.md .
- 취득·실행 경로:

~~~bash
git clone https://github.com/prosysscience/PySCFabSim-release.git
cd PySCFabSim-release
pip install -r requirements.txt
./reproduce_dispatcher_experiments.sh
~~~

원천이 명시한 FIFO/CR 재현 스크립트이다. 본 조사에서는 스크립트 자체를 실행하지 않았다. 데이터 디렉터리 https://github.com/prosysscience/PySCFabSim-release/tree/master/datasets 에 SMT2020_HVLM 및 SMT2020_LVHM 두 폴더가 확인된다. 소개 사이트의 bundled dataset 수와 현재 공개 트리의 동일성, 모든 아카이브 크기, 제3자 데이터 재배포 라이선스는 not found. 코드 MIT로 데이터 권리를 추론하지 않는다.

[확립: 구현 사양] 이 환경은 wafer lot, 설비, batch와 작업 순서, 재작업·검사 및 설비 중단이 있는 동적 시뮬레이션을 기술하며, 결정 시점에서 선택할 lot/lot type/dispatch strategy를 환경 인터페이스에 연결할 수 있다. 출처 2022 논문. 이 구현을 별도 실행 엔진으로 확보하면 TAKT 공정·queue 모델의 교차검산에 쓸 수 있다. 다만 데이터는 기존 E103이 이미 소개한 SMT2020과 같은 원천이므로 독립적인 두 번째 현장 데이터로 세지 않는다.

#### 2.3.1 재현 패키지로 검산할 수 있는 후속 수치

**Tassel, Kovács, Gebser, Schekotihin, Stöckermann, Seidel (2023), Winter Simulation Conference, Semiconductor Fab Scheduling with Self-Supervised and Reinforcement Learning.** https://informs-sim.org/wsc23papers/160.pdf , §5, Table 1. 저자는 각 생산 시나리오에서 학습한 agent와 FIFO·CR을 각각 6개월 horizon, 100개의 random seed로 비교한다.

| 시나리오 | regular lot 정시율: 학습 / CR / FIFO (%) | cycle time: 학습 / CR / FIFO (day/lot) |
|---|---|---|
| HV/LM | 44.91 / 0.00 / 0.00 | 52.24 / 70.80 / 72.57 |
| LV/HM | 56.47 / 0.00 / 0.06 | 44.15 / 52.25 / 52.38 |

| 시나리오 | 학습 정책 cost | CR cost | FIFO cost | FIFO 대비 계산 감소 | CR 대비 계산 감소 |
|---|---:|---:|---:|---:|---:|
| HV/LM | 33171.37 | 39813.37 | 38013.67 | 12.74% | 16.68% |
| LV/HM | 94349.38 | 108855.67 | 102170.71 | 7.66% | 13.32% |

원 표의 비용 목적함수 스케일 그대로이며 원/달러가 아니다. 마지막 두 열은 (baseline−learned)/baseline×100을 표 값으로 재계산했다. HV/LM에서 원문의 best-performing heuristic 대비 16.68% 표현은 표의 낮은 비용 기준인 FIFO를 분모로 할 때 12.74%가 되는 점을 주의한다. 별도 정정 자료: not found. LV/HM hot lot 정시율에서도 학습 96.03%, CR 96.34%로 모든 부분 지표가 동시에 우월하지는 않다. 원문의 표와 정의를 검산 대상으로 삼으며, 표의 screenshot 호출은 캐시 오류로 실패하여 PDF 텍스트로 확인했다.

[한계] 각 시나리오에서 학습한 정책의 비교이며, 한 곳에서 고정된 θ를 다른 곳에 변경 없이 옮긴 실험이 아니다. raw paired seed별 값과 독립적인 전이 효과 CI, 실공장 개입 효과: not found. 많은 seed는 각 model 조건에서의 반복이지 독립 fab 수가 아니다.

### 2.4 JSPLIB: 서로 다른 문헌 원천의 고전 JSSP

https://github.com/tamy0612/JSPLIB , 인스턴스별 optimum/bound 목록 https://github.com/tamy0612/JSPLIB/blob/master/instances.json . README의 인스턴스 계열 수를 합산하면 162개(ABZ 5, FT 3, LA 40, ORB 10, SWV 20, YN 4, TA 80)이다. 파일은 첫 행 jobs/machines, 이어 job별 기계·시간 쌍을 담는다. 최적값 또는 bound가 있는 정적 문제이다.

| 원천 계열 | 원 논문·보고서 | 원천과 별개 취급 원칙 |
|---|---|---|
| FT | Fisher & Thompson, Industrial Scheduling, Muth & Thompson 편, Prentice-Hall, 1963 | 별도 고전 원천 |
| LA | Lawrence, Carnegie Mellon 기술 보고서의 인스턴스, 1984 | 동일 LA 계열은 하나의 family |
| ORB | Applegate & Cook, ORSA Journal on Computing 3(2), 149–156, 1991 | 독립 출처 |
| ABZ | Adams, Balas & Zawack, Management Science 34(3), 391–401, 1988 | 독립 출처 |
| SWV | Storer, Wu & Vaccari, Management Science 38(10), 1495–1509, 1992 | 독립 출처 |
| TA | Taillard 계열 | 계열 단위로 분리 |

원천 서지의 확인 경로는 위 저장소 README와 인스턴스 파일이다. 취득: git clone https://github.com/tamy0612/JSPLIB.git . 코드/데이터 포괄 라이선스 및 재배포·상용 허락: not found (공개 열람 가능하다는 것만 확인). 정확한 전체 바이트·알려진 오류 일람: not found. 이에 원본 데이터 자체는 이번 연구 저장소에 복제하지 않고 URL·blob SHA·파생 계산 결과만 기재한다.

[활용] 다른 문헌 원천의 구조·크기·기계별 작업량을 고정한 작은 교차 검증을 만들기 좋다. 이번 보고서에서 실제 실행한 비교는 5절 참조. 단, 고전 직사각형 정적 작업장은 우리 자동차 다공장 공급망/반도체의 조립, 물류, 재진입, 고장, 동적 주문까지 포함하지 않는다.

### 2.5 산업형 비정형 및 대규모 job shop 확장

| 자료 | 접근·규모 | 검증할 수 있는 것 | 한계·권리 |
|---|---|---|---|
| Da Col & Teppan, 2021, Large-Scale Benchmarks for the Job Shop Scheduling Problem | https://arxiv.org/abs/2102.08778 ; 최대 100만 operations를 다루는 합성 대규모 벤치마크 | 크기 확장과 계산 제약 | 실제 공장 개입 데이터 아님; 정확한 파일 크기·재배포 권리 not found |
| Boveroux, Ernst & Louveaux, 2025, EURO Journal on Computational Optimization 13, 100118 | https://doi.org/10.1016/j.ejco.2025.100118 ; 기관 자료 https://orbi.uliege.be/handle/2268/324786 | 제조 특성을 반영한 비정형·재진입, weighted completion time | 산업 유래 구조와 실제 현장 정책 결과 구분; 원본 라이선스 not found |
| ScheduleOpt 수집 인덱스 | https://github.com/ScheduleOpt/benchmarks/blob/main/jobshop/README.md ; DCT 산업형 24개, BEL 산업형 20개, bel01 627×52 및 bel07 968×55 jobs×machines 예 | 정형 가정이 깨진 경우 파서/정책 확장 | 수집본의 makespan 목적과 원 논문의 weighted completion 목적을 혼용하면 안 됨; 변환 동일성/라이선스/파일 결함 not found |

추가 직접 관련 정책 연구: Tassel, Gebser & Schekotihin (2023), ICAPS, https://arxiv.org/abs/2306.05747 ; https://ojs.aaai.org/index.php/ICAPS/article/download/27243/27016/31312 . 여러 문헌 원천(7개 JSSP 데이터셋)과 규모 간 일반화 시험을 사용하는 예이다. 관련 코드 https://github.com/ingambe/End2End-Job-Shop-Scheduling-CP 는 검토 후보이며 이번 조사에서 실제 실행/라이선스 확인은 not found. 일반 조사에 나온 합성 크기 확장 시험과 별도로 원천별 분할을 고려할 근거이나, 정적 JSSP를 넘는 전이를 직접 입증하지 않는다.

## 3. (d) 화물 운송·재고·교란의 공개 근거

### 3.1 ROADEF/EURO Challenge 2016 — Air Liquide Inventory Routing

공식 문제 https://roadef.org/challenge/2016/en/sujet.php ; 인스턴스와 체커 https://roadef.org/challenge/2016/en/instances.php ; 조직자 Bourreau, Jost, Kedad-Sidhoum, Savourey 및 Air Liquide R&D (2015), 대회 규칙 https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf .

[확립: 대회 사양] 재고와 배송 경로를 결합한 산업 문제이다. 대회는 qualification의 scope/version과 final의 확장 scope를 구분하고, 공개 인스턴스와 당시 숨겨진 X로 평가했다. X는 현재 공개되므로 이제 새로 봉인한 판이 필요하다. 최종 자료 페이지에서 version 2의 A/B 인스턴스 및 X, checker 2.2 등 버전별 자료를 취득할 수 있다. 공급망 동작을 우리와 다른 연구 주체가 정의했다는 점에서 유용하다.

| 항목 | 확인한 근거 |
|---|---|
| 공개 크기 | 예선 결과표 11개 인스턴스, 최종 결과표 20개 인스턴스. 전체 압축 바이트 not found |
| 다운로드 | 공식 instances 페이지의 archive/checker |
| 권리 | 규칙 §4에 참가 코드의 IP는 참가자에게 있으며 무단 사용 불가. 데이터·체커의 명시적 재배포/상업 라이선스 not found |
| 계산 | 예선 실행 CLI는 30분 한도, 한 seed의 실행에 대한 결과. CPU 및 wall time 기록 구분 필요 |
| 평가 | feasibility checker와 물류 ratio, 실패 처리 |
| 결함/버전 | 규칙 §7에 subject, instances, checker 질의 및 변경 관리. 개별 버그 이력과 영향 크기 not found |

결과 URL https://roadef.org/challenge/2016/en/QualifResult.php ; https://roadef.org/challenge/2016/en/finalResults.php ; 예선 규칙 https://roadef.org/challenge/2016/en/qualification.php . 규칙 PDF screenshot은 캐시 오류, 원문 텍스트의 §4·5·7을 확인했다.

예선 순위 산식은 다음과 같이 명시된다.

$$
n_{i,T}=1-\exp((b_i-c_{i,T})/b_i),\qquad score_T=\sum_i n_{i,T}.
$$

i는 instance, T는 팀, b_i는 해당 instance에서 비교된 최선의 logistics ratio, c_iT는 팀의 ratio이다. n은 무차원 정규화 손실이며 작은 쪽이 유리하다. infeasible 예선 점수는 1. 최종 규칙의 실패 처리는 빈 해의 점수를 이용하므로 예선 산식을 최종에 무조건 적용하지 않는다. 위 qualification 페이지와 규칙 §5 근거.

[보고] 공식 final 결과표에서 기록된 최선 ratio의 범위는 0.010024–0.034971이다(20개 행의 best 수치 범위). ratio 자체의 정확한 물리 단위·분모는 version 2.2 명세 URL https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf 재열람 timeout 때문에 확인하지 못했다: **not found**. 따라서 1~3.5% 비용 절감이나 운송원가 단위로 바꾸지 않는다. 단일 대회 실행의 순위는 seed별 불확실성을 제공하지 않는다.

[제안] 우리 물류 엔진의 재고·차량·배송 coupling을 외부 체커와 교차검산한다. 이후 새로운 수요 과정과 조립부품 BOM, 도크 및 운전자 규칙을 추가할 때는 기존 공개 목적함수와 TAKT 목적함수를 따로 보고한다. 공개 자료에 없는 동적 고장·조립 의존관계·운전자 규정을 넣으면 그 자체가 새 합성 시나리오임을 표시한다.

### 3.2 Amazon Last Mile Routing Research Challenge — 실제 배송 운영 기록

**Merchán, Arora, Pachon, Konduri, Winkenbach, Parks, Noszek (2022 온라인), Transportation Science.** https://doi.org/10.1287/trsc.2022.1173 ; https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 . AWS Open Data Registry https://registry.opendata.aws/amazon-last-mile-challenges/ .

| 항목 | 확인 내용 |
|---|---|
| 자료 크기 | 2018년 미국 5개 대도시의 9,184 routes; 학습 6,112, 평가 3,072 |
| 지리 원천 | Seattle, Los Angeles, Austin, Chicago, Boston |
| 관측 단위 | route, stop, package, 이동시간 행렬, 배송 순서·시간창·포장 속성 |
| 접근 | 공개 S3, 인증 없이 다운로드 가능 |
| 데이터 라이선스 | CC BY-NC 4.0 — 비상업적 이용, 출처표기. https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt |
| 코드 | https://github.com/MIT-CAVE/rc-cli ; 별도 코드 라이선스·버전 실행 검증 not found |
| 결함/제한 | 익명화된 위치/ID, 이미 관측한 경로와 이동시간의 사후 정보 위험 |
| 실제 아카이브 용량 | not found; 이번 조사에서 전체 미다운로드 |

공식 자료 설명 및 schema https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md ; 다운로드 예 https://www.math.uwaterloo.ca/tsp/amz/data.html .

~~~bash
aws s3 sync --no-sign-request s3://amazon-last-mile-challenges/almrrc2021/ ./almrrc2021/
~~~

[제안] 도시를 그룹으로 묶고 route 단위에서 시간·정차·수요 입력 예측을 평가한다. 한 route의 stop/package를 각각 독립 정책 효과 샘플로 세지 않는다. 기존 운행 순서나 실제 실현 이동시간을 미래를 알 수 없는 온라인 정책에 입력하는 일은 금지한다. 상용 프로젝트에 반입하거나 파생물을 배포하기 전에 NC 조건과 권리를 검토한다.

[한계] 이 자료는 실제 배송의 관측이라는 강점을 지니지만 대체 알고리즘이 같은 날 같은 route에서 실제 운행했을 때의 반사실 결과는 제공하지 않는다. 자동차 inbound의 공장 간 JIT/JIS·조립 부족 비용을 측정하지 않는다. 원위치 복원, 정책별 실제 비용/정시율, 대안 운행의 현장 실험: not found. 따라서 입력 모형 보정 E3로 분류하고 정책 효과 E4로 올리지 않는다.

### 3.3 Flatland — 구조·교란 변화가 있는 공개 대회 환경

**Laurent et al. (2021), NeurIPS 2020 Competition and Demonstration Track, PMLR 133, 275–301.** https://proceedings.mlr.press/v133/laurent21a.html .
공식 코드 https://github.com/flatland-association/flatland-rl ; benchmark 배포 https://github.com/flatland-association/flatland-benchmarks/releases ; 대회 설정 https://flatland-association.github.io/flatland-book/challenges/neurips2020/envconfig.html .

- 코드 MIT. GitHub 직접 확인 LICENSE blob 71c9cbb42e95985dc7927602d0017479eb75dfc7, https://github.com/flatland-association/flatland-rl/blob/main/LICENSE .
- 설치 예: pip install flatland-rl. 반드시 해당 연도의 release/tag, generator, 설정과 결과 채점 코드를 봉인한다. 최신 설치가 과거 대회와 같다고 간주하지 않는다.
- 공개 Round 1 설정: 14개 test groups, 5~400 agents, 2~37 cities, 예시 지도 25×25~150×150, 그룹별 10~50 episodes, malfunction 길이 20~50 step(일부 무고장 그룹). 수치는 설정표 기준이고 실철도의 분 또는 시가 아니다.
- 대회 결과의 aggregate는 그룹별 평균을 균등 결합하는 형태이다. 그룹별 독립 효과, seed CI, 실제 철도 운영 가중치와 별개이다. 상위 방법들에서 운영연구적 조정 방법이 효과적인 사례가 있으며, 이는 모든 제조·운송에 대한 방법 우위를 뜻하지 않는다. 출처 위 대회 논문.
- 고장은 일정한 교란 과정과 자동 복구 설정을 사용할 수 있으며 유지보수 행동 효과는 별도 모델링해야 한다. 구 대회 FAQ https://flatlandrl-docs.aicrowd.com/09_faq.html .
- 알려진 기술 한계: README의 플랫폼별 설치/WSL 렌더링 주의 https://github.com/flatland-association/flatland-rl/blob/main/README.md . 환경의 다른 연도 간 동작 호환성, 과거 대회 전체 테스트 archive의 정확한 바이트 및 미공개 시험판: not found.

[제안] 정차·충돌·교란·토폴로지 변화의 재계획 스트레스 시험으로 쓴다. 예를 들어 도착 지표는

$$
P_{arr}=100N_{arr}/N_{agents}
$$

N_arr는 horizon까지 도착한 열차 수, N_agents는 전체 열차 수, 단위 %. 끝까지 도착하지 못한 열차를 분모에서 빼지 않는다. 이 식은 우리 교차 환경용 정의이며 공식 대회 점수와 동일하다고 주장하지 않는다. 교통 시스템에 특화된 환경이므로 화물량·재고비·부품 공급 제약의 직접 타당성은 확보하지 못한다.

## 4. (b) 평가 프로토콜과 재현성 도구

### 4.1 SimOpt: 실행 계층과 난수 stream을 제공하는 실험 도구

**Eckman, Henderson & Shashaani (2023), INFORMS Journal on Computing.** https://doi.org/10.1287/ijoc.2023.1273 ; 논문 재현 패키지 https://github.com/INFORMSJoC/2022.0011 ; 보존본 https://doi.org/10.5281/zenodo.7468744 ; 유지 코드 https://github.com/simopt-admin/simopt .

라이선스 MIT, 직접 확인한 LICENSE blob c928e0551a7e2893086319aa08a88e992c375967, https://github.com/simopt-admin/simopt/blob/master/LICENSE . 모델 목록 https://simopt.readthedocs.io/en/latest/models.html 에 (s,S) inventory, dual sourcing, iron ore 생산 및 stochastic activity network 등의 예가 있다. 코드 취득은 논문 패키지와 유지 저장소를 구분해 clone, 해당 README 설치 지침을 적용한다. 총 아카이브 크기 및 모든 예제 데이터 권리: not found. 개발 branch의 안정성 및 구 MATLAB 구현 지원 제한은 저장소 README 참조. 개별 미수정 버그의 정확한 현재 목록은 not found.

[확립: 패키지 기능] macroreplication(최적화 알고리즘의 독립 반복), postreplication(선택된 해의 별도 성능 평가), stream/substream/subsubstream 관리, common random numbers 및 bootstrap·data farming 도구를 갖는다. 공통 난수는 동일 외생 주문 및 작업량의 실현을 양쪽 정책에서 공유하게 하는 데 쓴다. 정책에 따른 난수 호출 횟수 변화 때문에 다른 사건에 같은 난수가 붙지 않도록, 사건 종류와 객체 ID별 스트림을 분리한다. 이는 우리 구현을 위한 제안이다. SimOpt의 예제 결과를 실제 제조·운송 전이 증거로 사용하지 않는다.

### 4.2 rliable: 성과 분포와 불확실성의 계산 검산

**Agarwal, Schwarzer, Castro, Courville & Bellemare (2021), NeurIPS 34, Deep Reinforcement Learning at the Edge of the Statistical Precipice.** https://arxiv.org/abs/2108.13264 ; 재현 https://agarwl.github.io/rliable/ ; https://github.com/google-research/rliable .
코드 Apache-2.0 https://github.com/google-research/rliable/blob/master/LICENSE ; pip install rliable. 실행별 공개 RL 자료 https://console.cloud.google.com/storage/browser/rl-benchmark-data . 데이터 전체 용량·별도 데이터 권리는 not found. GitHub는 2025-10-15 archive 상태를 표시하므로 현대 Python 의존성 호환성 및 보안·유지보수는 별도 확인한다.

[확립: 방법] stratified bootstrap, IQM, performance profile을 구현한다. 여기서 원래 평가 결과를 제조·물류에 전용하지 않고 계산 방식을 검산한다. 예를 들어 균등 판 가중의 개선 임계값 profile:

$$
\widehat P(d>h)=\frac1K\sum_{s=1}^K\frac1{n_s}\sum_{r=1}^{n_s}1\{d_{sr}>h\}.
$$

K는 판 수, n_s는 해당 판의 paired seed 수, h는 요구 개선 %이다. 0≤P≤1. 이 확률의 모집단은 명시한 판·seed 혼합에 한정한다. 중앙 50%의 평균인 IQM은 분포 F의 분위수 함수 Q_F에 대해

$$
IQM(F)=2\int_{0.25}^{0.75}Q_F(u)\,du.
$$

단위는 입력 지표와 동일하다. 꼬리 관측에 덜 민감하므로 오히려 최악 판 실패를 숨길 수 있다. rliable의 기본 task-run matrix를 그대로 사용해 공유 baseline을 독립적으로 다시 추출하지 않는다. pair vector나 이미 계산한 차이를 유지하도록 wrapper를 작성한다. 판 평균, 개별 판 CI, 동시 최악 구간을 별도로 산출한다. 논문 및 저장소 근거 위 URL.

### 4.3 원천 family 단위 분할

scikit-learn LeaveOneGroupOut: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.LeaveOneGroupOut.html ; cross-validation 가이드 https://scikit-learn.org/stable/modules/cross_validation.html . 라이브러리 https://github.com/scikit-learn/scikit-learn ; BSD-3-Clause 코드 라이선스 https://github.com/scikit-learn/scikit-learn/blob/main/COPYING ; 일반 설치 pip install scikit-learn. 고정된 제조 데이터는 없고 프로그램 용량·의존성은 버전별로 다르다. 특정 버전의 버그와 정확한 설치 용량: not found.

[제안] group=원천 공장·기관·문헌 계열·도시·생성기 family로 정한다. 모델 튜닝, feature scaling, 결측 처리, 정책 선택 모두 학습 fold 안에서만 한다. 공개 시험판을 반복 열람하고 선택한 결과는 최종 봉인 성능으로 올리지 않는다. 유사한 분포 변화의 다른 분야 선례: Koh et al. (2021), ICML, PMLR 139, 5637–5664, WILDS https://proceedings.mlr.press/v139/koh21a.html (10개 자연적 분포 이동 데이터셋). 스케줄링 자체의 근거는 아니므로 보조 방법론으로만 쓴다.

### 4.4 구조 설명자 및 효과 수정의 실험 계약

아래는 공개 자료에서 추출할 수 있는 후보로, 사전 결정한 정의이다.

| 설명자 x | 단위·정의 | 예상 효과 수정 가설 | 자료 근거 |
|---|---|---|---|
| 규모 | jobs, machines, operations 수 | 큐 및 계산 시간의 차이 | https://github.com/tamy0612/JSPLIB |
| 설비 작업량 불균형 | max_m L_m / mean_m L_m, 무차원 | 특정 priority rule의 상대 이득 변화 | 동일 원본에서 계산 |
| 대체 설비 수 | operation별 eligible machine 수 | routing 선택권 변화 | https://doi.org/10.1016/j.dib.2023.109946 |
| setup·셀 이동 부담 | 명목 시간 합계/작업 수, TU/job; 실제 발생량은 사후 결과로 분리 | 빈번한 전환을 피하는 정책이 유리할 수 있음 | 동일 FJCS 자료 |
| 배치 및 재진입 | route의 재방문 수, 배치 조건 | 국소 최적화와 전체 흐름의 간극 | https://informs-sim.org/wsc22papers/270.pdf |
| 배송 토폴로지·수요 밀도 | stop/route, 거리·시간 분포, 도시 ID | route bundling의 상대 이득 변화 | https://doi.org/10.1287/trsc.2022.1173 |
| 재고·공급 제약 | 명시한 용량/수요 단위 | 부족 위험과 운송 목적의 상호작용 | https://roadef.org/challenge/2016/en/sujet.php |
| 교란 강도 | fault probability 또는 intensity, 지속시간 step | 재계획 정책의 상대 이득 변화 | https://flatland-association.github.io/flatland-book/challenges/neurips2020/envconfig.html |

실제 이용률, 완료된 주문 수, 사고 이후 관측된 손실 등 정책 적용 후 변수를 배포 전 설명자로 잘못 쓰지 않는다.

[확립: 통계 모형의 형식; 적용은 제안] 판별 추정치는

$$
\bar d_s=\frac1{n_s}\sum_r d_{sr},\quad
v_s=\frac{1}{n_s(n_s-1)}\sum_r(d_{sr}-\bar d_s)^2.
$$

효과 수정 모형의 예:

$$
\bar d_s=\alpha+\beta^\top x_s+u_s+e_s,\quad
E[u_s|x_s]=0,\quad Var(u_s|x_s)=\tau^2,\quad Var(e_s|x_s)=v_s.
$$

α는 절편(pp 또는 원 지표 단위), β는 설명자 한 단위당 효과 변화, u_s는 설명자로 설명하지 못한 판 효과, e_s는 seed 샘플링 오차, τ²는 판간 이질성 분산(pp²), v_s는 판 평균 효과 추정분산(pp²). 모형과 독립성, 모집단 가정을 검증해야 한다. 평균의 CI를 새 판의 prediction interval로 쓰지 않는다. 참고: Higgins, Thompson & Spiegelhalter (2009), JRSS A, https://doi.org/10.1111/j.1467-985X.2008.00552.x .

LOSO에서 s 또는 같은 family의 모든 판을 빼고, 나머지 자료에서 학습한 모형의 \hat d_{-s}를 비교한다. 보고 지표 예:

$$
MAE_{\rm LOSO}=\frac1K\sum_s|\hat d_{-s}-\bar d_s|.
$$

단위 pp. 새 family의 x가 학습 support 밖인지 함께 표시하고, 표본이 작은 경우 적합된 회귀의 기울기와 적합 R²를 효과 수정의 확증으로 해석하지 않는다. 별도 최종 held-out family를 유지한다.

### 4.5 deployment population, 희귀 원인 과표집 및 공통 baseline

사용자 질문에 주어진 희귀 고장 과표집과 baseline 재사용을 명시적으로 반영한다. z=(시나리오 family, fault type, 강도, 관측 조건) 층의 배포 확률 p_z와 시험 샘플링 확률 q_z를 구별한다.

$$
\Delta_{\rm dep}=\sum_zp_z\mu_z,\quad
\sum_zp_z=1,\quad w_z=p_z/q_z \ (q_z>0).
$$

μ_z는 해당 층의 진짜 평균 paired 효과(원단위 또는 상대 %), p와 q는 무차원 확률. 대상 모집단에서 p_z>0인데 시험에서 q_z=0이면 일반적인 재가중으로 복구할 수 없다. 실제 p가 not found이면 스트레스 시험 균등 평균을 그대로 배포 평균이라고 하지 않는다. 운송과 제조의 horizon·KPI가 다르면 동일한 손실 단위로 정의하거나 나누어 보고한다. 다른 모집단으로의 효과 운반 조건 참고: Dahabreh et al. (2020), Epidemiology, https://doi.org/10.1097/EDE.0000000000001177 .

공유 B에 대한 두 후보 A,C의 개선 D_A=B-A, D_C=B-C에서

$$
Cov(D_A,D_C)=Var(B)-Cov(B,C)-Cov(A,B)+Cov(A,C).
$$

이는 공분산 항등식이다. 같은 B를 두 번 기록했다고 독립 표본 2개가 되지 않는다. 동일 외생 seed 또는 run_id 전체를 블록으로 bootstrap하며, family 수준의 모집단 효과를 주장할 때는 독립 family 수가 핵심이다. SimOpt 재현 도구와 rliable 보조 계산의 적용 계약: https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/google-research/rliable .

## 5. (c,e) 실제 공개 입력으로 수행한 짝 비교 및 LOSO 재현

### 5.1 자료·고정 계약·출처

GitHub 플러그인으로 JSPLIB의 원본 5개 파일을 직접 취득해 내용 및 Git blob SHA를 확인하고, 해당 텍스트에 대해 아래 DES 코어를 실행했다. 이는 기존 E103의 합성 JSSP 예제를 단순 복제한 것이 아니다. **단, 실제 원본은 정적 문제이며 각 seed의 처리시간 변동은 본 조사에서 합성했다.** 서로 다른 문헌 계열은 산업체별 실측 표본을 뜻하지 않는다.

| 인스턴스/family | jobs×machines | operations | 불균형 x | 원본 blob SHA |
|---|---:|---:|---:|---|
| ft06 / FT | 6×6 | 36 | 1.309645 | 24430d17a2d6d6021c7c147419e123536098051f |
| la01 / LA | 10×5 | 50 | 1.168831 | de4b9841eb38c18e3f65287fdf73ebccd75a99f9 |
| orb01 / ORB | 10×10 | 100 | 1.188759 | 1a6bf1842875aa6a81224464880f558313e6181e |
| abz5 / ABZ | 10×10 | 100 | 1.116686 | 69e23de7b76ed63adc4ea0bc8ac142e79b17a098 |
| swv01 / SWV | 20×10 | 200 | 1.251669 | 03df8c77d9b41f9a17101d43f2dc29d5dd57de01 |

원본 파일 각각:
https://github.com/tamy0612/JSPLIB/blob/master/instances/ft06
https://github.com/tamy0612/JSPLIB/blob/master/instances/la01
https://github.com/tamy0612/JSPLIB/blob/master/instances/orb01
https://github.com/tamy0612/JSPLIB/blob/master/instances/abz5
https://github.com/tamy0612/JSPLIB/blob/master/instances/swv01

선택 및 결정 계약(본 보고서의 가정):

- 모든 작업 release=t0, 설비 하나는 한번에 작업 하나, 비선점, 무한 중간 버퍼, setup·운반·고장·추가 주문 없음. 정수 시간 단위 TU(원본의 실제 물리 단위 not found).
- 기준 B: FIFO, 준비시점 빠른 순, 동률은 job ID. 후보 A: MWKR(Most Work Remaining), 잔여 명목 처리량 큰 순, 동률 FIFO/job ID. 미실현 실제 처리시간은 알려주지 않는다.
- 명목 처리시간 p_{jk}에 합성 변동을 곱한다. 실제 시간 p'_{jkr}=p_{jk}U_{jkr}/100, U는 80~120 정수 중 균등 추출(41개 값). 이 ±20%는 실측 범위가 아니라 교육용 설정이다. 양 정책에 같은 operation-index별 배열을 공급한다.
- s=0..4, r=1..40; seed=100000(s+1)+r. 총 200짝, 400 runs, 판별 40짝. 최초 단순 LCG의 인접 seed 첫 출력 근접 문제를 피하려 Mulberry32 형태 혼합 PRNG로 변경해 다시 계산했다. 별도의 통계적 PRNG 독립성 검정은 하지 않았다.
- Y=C_max, d=100(B−A)/B, 각 판의 paired ratio 평균. 미리 계산할 x=max L/mean L, L_m=해당 machine에 배정된 모든 명목 operation 시간의 합.
- 앞 네 family 개발, swv01은 최종 held-out 역할. 실제로 이 보고서의 저자가 공개 파일을 모두 조회했으므로 사전 등록된 독립 봉인은 아니다. 개발 자료에서만 효과 예측 모델을 적합했다. 정책 A/B 자체는 학습하지 않는 고정 규칙이다.
- 결과 보고 전의 공식 blind preregistration, 현장 데이터, 외부 최적해 체커에 의한 DES 증명은 없다. 설비와 precedence는 미니 엔진에서 동시 처리 금지/순차 완료로 구현하였다.

### 5.2 판별 결과: 평균만으로 전이 보장 금지

[직접 계산] 아래 값은 5.1 원본과 5.6 코드에서 산출하였다. 표의 상대 평균은 paired ratio 40개의 평균이며, 앞의 B·A 절대평균으로 나눈 비율과 정확히 같을 필요는 없다.

| 판 | FIFO 평균(TU) | MWKR 평균(TU) | 개선 평균(%) | SE(pp) | 동시 하한(%) | 동시 상한(%) |
|---|---:|---:|---:|---:|---:|---:|
| ft06 | 61.782 | 60.846 | 1.328 | 0.768 | -0.752 | 3.408 |
| la01 | 779.838 | 736.603 | 5.318 | 0.766 | 3.244 | 7.391 |
| orb01 | 1384.420 | 1339.239 | 3.160 | 0.645 | 1.414 | 4.907 |
| abz5 | 1416.175 | 1410.803 | 0.291 | 0.540 | -1.172 | 1.754 |
| swv01 | 2083.735 | 1979.862 | 4.884 | 0.524 | 3.465 | 6.304 |

동시구간: K=5, α=.05, df=39, t_{1-α/(2K),39}=2.707913183517662(SciPy t 분위수 계산).

$$
[L_s,U_s]=\bar d_s\pm t_{1-\alpha/(2K),n_s-1}\sqrt{v_s}.
$$

Bonferroni 구간은 각 marginal 구간이 타당할 때 동시 coverage를 최소 1−α로 제어한다. 판간 독립을 요구하지 않으나 각 판 내부 평균의 t 근사는 조건부이다. 표본 수 40에서 분포가 강하게 비대칭이면 paired bootstrap 또는 충분한 재실행을 비교해야 한다. 출처 NIST Engineering Statistics Handbook https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

[확립: 계산식; 모집단 해석은 조건부] 판 간 이질성의 단순 기술 추정:

$$
\hat\mu=K^{-1}\sum_s\bar d_s,\quad
S^2=(K-1)^{-1}\sum_s(\bar d_s-\hat\mu)^2,\quad
\hat\tau^2=\max(0,S^2-K^{-1}\sum_sv_s).
$$

μ는 균등 판 평균 효과 %, S는 판 평균의 표준편차(pp), τ는 판 내 추정오차 차감 후의 이질성(pp). 독립인 교환 가능 판, 공통 중심 등 모형 조건에서만 모집단 τ로 해석한다. 여기서는 의도적으로 선택한 5개 판의 기술적 비교로 사용하고 새 공장의 확률 보장을 주장하지 않는다.

| 요약 | 개발 4판 | 전체 5판 |
|---|---:|---:|
| 균등 평균 개선 (%) | 2.524 | 2.996 |
| 판 평균 표준편차 (pp) | 2.208 | 2.184 |
| 차감 이질성 τ (pp) | 2.099 | 2.083 |
| 최악 판 동시 하한 (%) | -1.172 | -1.172 |
| 최악 판 동시 상한 (%) | 1.754 | 1.754 |

최악 효과 W=min_s μ_s에 대한 동시구간은 [min_s L_s,min_s U_s]이다. 모든 개별 μ_s가 각 구간 안에 있으면 그 최솟값도 위 구간 안에 있다는 직접 귀결이다. 개발판 표도 비교 편의를 위해 전체 K=5의 동시 보정값을 사용했다. 향후 배포 모집단에서 보지 못한 최악 판의 범위와는 다르다.

판정: 고정 MWKR 후보는 5개 판의 평균에서 개선했지만 abz5, ft06의 동시구간이 0을 포함한다. **모든 판에서 우월하다는 주장은 입증하지 못했다.** 또한 손실이 입증된 것도 아니다. 원천별 구조 차이와 평가 단위를 저장해야 하는 실용적 예이다.

### 5.3 LOSO 및 SWV held-out 효과 예측

단일 x의 모형 2개를 비교했다. M0은 학습판의 상대 효과 평균, M1은 학습판에 OLS로 적합한 dbar=α+βx이다. 각 개발 판은 자기 family를 빼고 나머지 세 판으로 예측한다. swv01의 두 모형은 개발 4판에서 적합한다. 판별 추정 분산 차이를 OLS에 반영하지 않은 단순한 반증 시험이다.

| 제외한 판 | 관측 효과 (%) | M0 예측 (%) | M1 예측 (%) |
|---|---:|---:|---:|
| ft06 | 1.328 | 2.923 | 10.690 |
| la01 | 5.318 | 1.593 | 1.475 |
| orb01 | 3.160 | 2.312 | 2.328 |
| abz5 | 0.291 | 3.269 | 5.776 |
| swv01 (held-out 역할) | 4.884 | 2.524 | 2.415 |

개발 LOSO MAE: M0 **2.286 pp**, M1 **4.881 pp**. 최종 swv01에서 절대 예측오차는 각각 약 2.360 pp, 2.470 pp이다. 구조 설명자를 넣는다는 사실만으로 예측이 개선되지 않는다. 특히 ft06은 개발 fold의 x support 밖에서 외삽하기 때문에 회귀가 불안정하다. 이 결과는 해당 자료·설명자·모형에 한정하며 모든 설명자 모형이 실패한다고 주장하지 않는다.

### 5.4 어떤 결과가 제안한 방법을 반증하는가

| 사전 판정 계약(제안) | 실패 조건 | 조치 |
|---|---|---|
| 모든 시험판에서 우월 | min L≤0 | 우월 주장을 보류, 피해가 입증된 것과 구별 |
| 허용 손실 δ 이하 방지 | 특정 판 U<−δ | 그 판에서 명시한 비열등성의 반증; 배포 제한 |
| 모델 수정자 유용성 | LOSO MAE가 단순 평균보다 나쁘거나 신규 판 오차 한도 초과 | 해당 설명자 모형 기각/수정, 새 판에서 재시험 |
| 공정/운송 제약 | 독립 checker 실패, 안전 위반, 미완료 잔량 증가 | 평균 이득과 별개 hard gate 실패 |
| 입력 타당성 | 공개 기록으로 확인한 범위에서 물리 입력 불일치 | 정책 성과를 추정하기 전에 모델 수정 |
| 대상 모집단 지원 | p>0인데 q=0 | 그 층의 전이 주장 불가 |

δ, 신규 판 오차 한도, hard gate는 운영 책임자가 배포 비용과 품질에 맞춰 사전 고정해야 한다. 특정 δ를 문헌의 보편적인 산업 기준으로 찾았는가: not found. 이번 5개 판에서 M1의 유용성 주장과 모든 판 우월성 주장은 충족하지 못했다.

### 5.5 실제 수행한 부분과 미수행

직접 수행: 5개 원본 텍스트 확보 및 blob SHA 확인, 원천별 파싱, seed별 FIFO/MWKR event simulation, 효과·SE·동시구간·이질성·LOSO 계산. 아래 파일 입력 및 SHA guard를 포함한 Node CLI 자체를 별도 설치 환경에서 재실행한 것은 아니고, GitHub에서 읽은 동일 입력에 대해 JS 계산 코어를 실행했다.

미수행: 전체 JSPLIB, FJCS/Tarigan/PySCFabSim/Air Liquide/Amazon/Flatland의 설치·전체 archive 다운로드·실행; 외부 best-known solution/constraint checker, 자체 DES 엔진의 완전 V&V, 현장 실험; 엄밀한 PRNG 독립성 검정; 사전등록 독립 blind test. 다른 benchmark 숫자는 원 저자 보고 또는 공식 표에서 직접 계산한 값으로만 표시했다.

### 5.6 재현 코드 전체

다음은 입력 원천을 복제하지 않고 재현하는 최소 코드이다. JSPLIB 데이터 권리를 확인하고 연구 목적에 맞게 취득한다. UTF-8 원본 Git blob bytes가 달라지면 guard가 중단하도록 한다.

~~~bash
git clone https://github.com/tamy0612/JSPLIB.git
# 아래 코드를 e103-data-replay.mjs로 저장한 뒤
node e103-data-replay.mjs ./JSPLIB/instances
~~~

~~~javascript
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {join} from "node:path";

const dir=process.argv[2]||"./JSPLIB/instances";
const names=["ft06","la01","orb01","abz5","swv01"];
const sha=[
  "24430d17a2d6d6021c7c147419e123536098051f",
  "de4b9841eb38c18e3f65287fdf73ebccd75a99f9",
  "1a6bf1842875aa6a81224464880f558313e6181e",
  "69e23de7b76ed63adc4ea0bc8ac142e79b17a098",
  "03df8c77d9b41f9a17101d43f2dc29d5dd57de01"
];
const avg=a=>a.reduce((s,x)=>s+x,0)/a.length;
const variance=a=>a.reduce((s,x)=>s+(x-avg(a))**2,0)/(a.length-1);
function rng(seed){
  let x=seed>>>0;
  return ()=>{
    x=(x+0x6D2B79F5)>>>0;
    let z=x;
    z=Math.imul(z^(z>>>15),z|1);
    z^=z+Math.imul(z^(z>>>7),z|61);
    return ((z^(z>>>14))>>>0)/4294967296;
  };
}
function parse(txt){
  const a=txt.split(/\r?\n/).map(l=>l.trim())
    .filter(l=>l&&!l.startsWith("#")).map(l=>l.split(/\s+/).map(Number));
  const [n,m]=a.shift();
  if(a.length!==n||a.some(r=>r.length!==2*m))throw Error("parse");
  return {m,jobs:a.map(r=>Array.from({length:m},(_,k)=>[r[2*k],r[2*k+1]]))};
}
function run(jobs,m,actual,policy){
  const n=jobs.length,idx=Array(n).fill(0),ready=Array(n).fill(0),
    end=Array(m).fill(Infinity),busy=Array(m).fill(-1),done=Array(n).fill(0);
  let t=0,completed=0;
  const rem=jobs.map(j=>j.map((_,k)=>j.slice(k).reduce((s,o)=>s+o[1],0)));
  while(completed<n){
    for(let z=0;z<m;z++)if(end[z]===t){
      const j=busy[z];idx[j]++;ready[j]=t;busy[z]=-1;end[z]=Infinity;
      if(idx[j]===jobs[j].length){completed++;done[j]=t;}
    }
    for(let z=0;z<m;z++)if(busy[z]===-1){
      const a=[];
      for(let j=0;j<n;j++)
        if(idx[j]<jobs[j].length&&ready[j]<=t&&jobs[j][idx[j]][0]===z&&!busy.includes(j))a.push(j);
      a.sort((j,k)=>(policy==="MWKR"?rem[k][idx[k]]-rem[j][idx[j]]:0)||ready[j]-ready[k]||j-k);
      if(a.length){
        const j=a[0];busy[z]=j;end[z]=t+actual[j][idx[j]];
      }
    }
    if(completed<n){
      t=Math.min(...end);if(!Number.isFinite(t))throw Error("deadlock");
    }
  }
  return Math.max(...done)/100;
}
let rows=[];
for(let s=0;s<names.length;s++){
  const bytes=readFileSync(join(dir,names[s]));
  const hash=createHash("sha1").update("blob "+bytes.length+"\0").update(bytes).digest("hex");
  if(hash!==sha[s])throw Error("Input changed: "+names[s]);
  const {m,jobs}=parse(bytes.toString("utf8")),loads=Array(m).fill(0);
  jobs.flat().forEach(([z,p])=>loads[z]+=p);
  const x=Math.max(...loads)/avg(loads);
  let bs=[],ps=[],ds=[];
  for(let r=1;r<=40;r++){
    const rand=rng(100000*(s+1)+r);
    const actual=jobs.map(j=>j.map(([z,p])=>p*(80+Math.floor(41*rand()))));
    const b=run(jobs,m,actual,"FIFO"),p=run(jobs,m,actual,"MWKR");
    bs.push(b);ps.push(p);ds.push(100*(b-p)/b);
  }
  const mean=avg(ds),v=variance(ds)/40,se=Math.sqrt(v);
  rows.push({name:names[s],n:jobs.length,m,x,b:avg(bs),p:avg(ps),mean,v,se,
    L:mean-2.707913183517662*se,U:mean+2.707913183517662*se});
}
console.table(rows);
for(const rs of [rows.slice(0,4),rows]){
  const y=rs.map(r=>r.mean),v=rs.map(r=>r.v);
  console.log({K:rs.length,mu:avg(y),sd:Math.sqrt(variance(y)),
    tau:Math.sqrt(Math.max(0,variance(y)-avg(v))),
    minL:Math.min(...rs.map(r=>r.L)),minU:Math.min(...rs.map(r=>r.U))});
}
function fit(rs,x){
  const X=rs.map(r=>r.x),Y=rs.map(r=>r.mean),xm=avg(X),ym=avg(Y);
  const b=rs.reduce((s,r)=>s+(r.x-xm)*(r.mean-ym),0)/X.reduce((s,z)=>s+(z-xm)**2,0);
  return ym+b*(x-xm);
}
const dev=rows.slice(0,4);
const pred=rows.map(r=>{
  const tr=dev.filter(q=>q!==r);
  return {name:r.name,constant:avg(tr.map(r=>r.mean)),descriptor:fit(tr,r.x),actual:r.mean};
});
console.table(pred);
console.log({maeConstant:avg(pred.slice(0,4).map(r=>Math.abs(r.constant-r.actual))),
  maeDescriptor:avg(pred.slice(0,4).map(r=>Math.abs(r.descriptor-r.actual)))});
~~~

## 6. 연구 루프의 수용 절차와 데이터 계약

[제안] 공개 자산은 바로 정책 성능 주장을 만드는 도구가 아니라 시험을 독립화하기 위한 자산이다. 다음 순서로 수용한다.

1. 원천 카드: URL, 저자·연도·venue, 자료 유형, license 및 권리 불명확 항목, 원본 버전·해시, 파일 수와 크기, 출처 계보를 등록한다. 코드와 데이터의 권리 각각을 기록한다.
2. adapter 검산: 원본 인스턴스를 가져왔을 때 작업·설비·경로·시간·용량·수량·납기의 합계 및 알려진 해/제약 검사 결과가 맞는지 먼저 확인한다. 해의 목적함수 단위가 바뀌면 원본 결과와 나란히 기록한다.
3. 사건·정보 계약: 결정 시점, action mask, 관측 가능한 값, horizon·warm-up·terminal 처리, 계산시간 제한을 봉인한다. 정책이 실제 미래 정보를 쓰지 않는지 검토한다.
4. 독립 반복: (scenario_family, scenario, external_process_seed)로 run을 묶고 baseline 공유를 표시한다. 최적화 과정과 최종 성능 추정의 seed를 분리한다.
5. 구조 전이: 원천 family 전체를 LOSO로 제외, development에서만 선택, 별도 최종 봉인판에서 동결 정책·동결 adapter를 평가한다.
6. 배포 모집단: 공장 구조 및 fault type·강도·시기·트럭 규칙의 실제 p_z와 시험 q_z를 등록한다. 희귀 사례 과표집은 stress score와 배포 가중 score로 구분한다.
7. 판단: raw paired difference, absolute/relative effect, n_s/K, SE/CI, between-scenario heterogeneity, worst-scenario bound, 실패 판과 hard gate를 기록한다. 실제 운영 효과는 독립적인 현장 자료 없이 E4로 승격하지 않는다.

구현 근거: 원천 데이터 https://doi.org/10.1016/j.dib.2023.109946 ; 독립 DES https://informs-sim.org/wsc22papers/270.pdf ; 외부 checker https://roadef.org/challenge/2016/en/instances.php ; 실제 운영 로그 https://registry.opendata.aws/amazon-last-mile-challenges/ ; 반복 https://doi.org/10.1287/ijoc.2023.1273 ; 그룹 분할 https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.LeaveOneGroupOut.html ; 동시 구간 https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm .

### 6.1 지식베이스 필수 필드 제안

| 분류 | 필드(예시) | 의미 |
|---|---|---|
| 원천 계보 | source_url, source_family_id, source_version, content_hash, evidence_grade | 같은 생성기/자료의 파생본을 독립 현장으로 중복 산입 금지 |
| 법적 접근 | code_license, data_license, redistribution_allowed, access_date | 라이선스 불명확은 unknown |
| 시나리오 | scenario_id, graph_version, resource_config, demand_law, disruption_law, descriptor_version | 구조·확률법칙과 seed 구분 |
| 결정 | policy_hash, adapter_hash, decision_event, information_cutoff, action_mask, compute_budget | 정보·행동 호환성 |
| 관측 | unit_id, baseline_run_id, pair_id, rng_stream, horizon, fault_stratum | 공유 baseline 및 독립 단위 추적 |
| 성과 | metric_id, numerator, denominator, unit, terminal_rule, infeasibility_count | 비용/%/pp/시간, 미완료 포함 규칙 |
| 모집단 | target_population, p_z, q_z, weight_source, support_flag | stress와 실제 배포 구분 |
| 평가 | fold_id, role, sealed_at, K, n_pairs, estimate, SE, CI_method, worst_bound, failure_rule | 불확실성과 holdout |
| 실행 증거 | run_hash, code_version, input_hash, result_artifact, checker_log, actual_execution | 실행한 자료와 문헌 값 분리 |

### 6.2 TAKT에 대한 단계별 재현 시험

- 1차: JSPLIB와 FJCS로 공정 경로·설비 선택·setup·이송 제약 adapter 검산. 기존 FIFO/CR 등 기준과 동결 후보 비교. 원천별 family holdout.
- 2차: PySCFabSim의 HV/LM·LV/HM으로 별도 DES 구현의 결과를 교차확인. 동일 SMT2020 원천 family라는 표기 유지. 단순 생산량/lot 지표와 AMS 원인·레버·경제성 지표 구분.
- 3차: 포장 ERP 자료를 제3 제조 family로 삼고, 비정형 JSSP로 재진입·규모 확장. 단일 설명자 모형부터 상수 baseline에 대해 외부 검증.
- 4차: Air Liquide의 정적 재고·경로 문제와 checker로 배송·재고 결합 로직 검산, Amazon의 실제 route 자료는 별도 시간·수요 입력 calibration 및 지역별 이동 검증(라이선스 확인 후).
- 5차: Flatland의 고장과 지도 구조 변화는 재계획 및 충돌 회피의 별도 E2 stress test로 사용. 사람·소모품·공정 고장 등에 대한 실제 물리적 원인 해소를 증명하는 자료로 사용하지 않는다.
- 6차: 독립적으로 수집/모델링한 새 자동차 inbound 구조, 특히 부품 부족의 전파·도크·운전자 법규·실제 납기 분모를 포함하는 판에서 최종 봉인. 현재 공개 자료만으로 이 단계의 모집단 대표성 및 현장 효과를 대체할 수 없다.

위는 실행 완료 목록이 아니라 우선순위 제안이다. 각 자료의 출처와 한계는 2~4절 및 아래 최종 표에 연결했다.

## 7. 확립/관행/논쟁과 not found 정리

| 항목 | 판정 |
|---|---|
| 공개 benchmark 원본, 명시 라이선스, checker 계약, 위 정의식 | 확립 또는 문서 확인 |
| 동일 seed 짝 비교·독립 family 분할·held-out·동시구간 | 평가 원리로 확립, 구체적인 표본설계/허용 손실은 사전 선택 |
| 새로운 문제에서 학습 정책이 우월하다는 논문 결과 | 해당 벤치마크 조건부 보고; 전이의 범위는 시험 설계에 따라 다름 |
| 구조 설명자 하나가 항상 전이 효과를 예측 | 확립되지 않음; 이번 실제 계산에서는 반대 결과 |
| 실제 배포 전체의 worst-case 보장 | not found |
| 물류/제조 공통의 실제 대안 정책 개입 결과와 원시 paired logs | not found |
| 차량 법규, 공장 BOM, line-stoppage, 납기, 재고비가 모두 포함된 독립 공개 운영 자료 | not found |
| 희귀 고장 원인의 실제 배포 가중치 | not found |
| 정적 JSSP의 ±20% 합성 변동을 실제 운송/가공시간 변동으로 전이 | 근거 not found |
| 모든 데이터의 전체 용량, 버그 수정 이력, 라이선스 권리 | 자료별로 not found; 공개 열람과 상업 사용 허락 구분 |
| 실제 신규 family의 prediction interval을 보장하는 최소 K, 판별 최소 seed | 보편 수치 not found; 요구 precision, 이질성, 비용 및 모집단에 따라 계획 |
| 5절의 independent blind 사전등록, 외부 checker, 실공장 재현 | 미수행, 후속 검증 조건 |

본 조사에서는 공개 원천의 URL을 확보하고, 일부 논문의 원문 및 PDF 텍스트, 배포 설명, GitHub 라이선스·README·실제 인스턴스 파일을 검토했다. 일부 출판사/PMC 접근 제한과 PDF screenshot 캐시 오류 때문에 확인하지 못한 항목은 명시했다. 원본 데이터를 새 연구 파일에 복제하지 않았다. 편의 선택한 고전 5판, 합성 변동, 소표본 구조 회귀, 간단한 미니 엔진은 예시이며 운영 판정용 독립 검증을 대신하지 않는다.

## 8. 이 관점에서 우리 사례가 바뀌는 점 → 출처

| 변경 권고 | 직접 근거 URL |
|---|---|
| 원천 계열을 그룹으로 봉인하고 같은 자료 파생판을 독립 원천으로 중복 계수하지 않음 | https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.LeaveOneGroupOut.html ; https://github.com/tamy0612/JSPLIB |
| 셀 이동·대체 설비·순서의존 setup이 있는 외부 제조 시험 추가 | https://doi.org/10.1016/j.dib.2023.109946 ; https://data.mendeley.com/datasets/rtzby7pv7m/1 |
| ERP 유래 포장 제조를 독립 family로 검토, 정적 입력과 현장 효과 구분 | https://doi.org/10.17632/h66hb89k6z.1 ; https://doi.org/10.1109/ACCESS.2025.3630184 |
| SMT2020 결과는 독립 DES 교차검산으로 활용하고 자료 family를 중복하지 않음 | https://github.com/prosysscience/PySCFabSim-release ; https://informs-sim.org/wsc22papers/270.pdf ; https://informs-sim.org/wsc23papers/160.pdf |
| 산업형 비정형·재진입·대규모 문제를 별도 stress family로 편입 | https://arxiv.org/abs/2102.08778 ; https://doi.org/10.1016/j.ejco.2025.100118 ; https://github.com/ScheduleOpt/benchmarks/blob/main/jobshop/README.md |
| 운송·재고 coupling 및 외부 체커를 도입, 정적 계획/실제 온라인 규칙 분리 | https://roadef.org/challenge/2016/en/sujet.php ; https://roadef.org/challenge/2016/en/instances.php |
| 실배송 기록은 입력 검증과 도시 holdout으로 사용하되 대안 정책 인과 효과로 해석 금지, NC 권리 검토 | https://doi.org/10.1287/trsc.2022.1173 ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
| 고장·토폴로지 변동에 대한 별도 재계획 stress test | https://proceedings.mlr.press/v133/laurent21a.html ; https://flatland-association.github.io/flatland-book/challenges/neurips2020/envconfig.html |
| 난수 stream, macro/postreplication, 공유 baseline run_id와 pair vector 기록 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt |
| 중앙 성능과 performance profile은 보조 지표로 두고 worst-scenario 동시구간 유지 | https://arxiv.org/abs/2108.13264 ; https://github.com/google-research/rliable ; https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
| 설명자 회귀는 상수 기준 대비 LOSO와 held-out 성능이 좋아야 채택 | https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.LeaveOneGroupOut.html ; 5절 원천 https://github.com/tamy0612/JSPLIB |
| 판 사이 이질성, 목표 모집단 p와 시험 q, 희귀 원인 stress를 별도 기록 | https://doi.org/10.1111/j.1467-985X.2008.00552.x ; https://doi.org/10.1097/EDE.0000000000001177 |
| 평균 +2.996%라도 최악 구간이 0을 포함하면 전체 판 우월 판정 보류 | 본 보고서 5절 직접 재현; 원본 https://github.com/tamy0612/JSPLIB ; 구간 https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm |
