---
id: Q115-webgpt
question_id: Q115
domain: simulation-evaluation
source: webgpt
title: 정책이 사건 순서를 바꿀 때의 공통 난수 맞추기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q115 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q115 연구보고서: 이벤트 순서·개수가 달라지는 정책 비교에서 공통난수(CRN) 동기화와 짝지은 분산 감소의 유지

- 조사일: 2026-11-28 (KST)
- 범위: 유한기간 이산사건/틱 기반 시뮬레이션, 공장 물류 정책, 제조 고장 대응 정책, 시나리오·시드·원인별 평가.
- 조사 방법: 일반 웹 검색, 원 논문·저자 공개 원고·공식 기술 문서·공개 코드 저장소 열람. Deep Research 미사용. 검색어: common random numbers synchronization, event-indexed random draws, entity streams, inverse transform, counter-based random number generators, discrete-event simulation variance reduction, call center, manufacturing/cross-docking, agent-based models, stratified sampling, shared baseline.
- 증거 표시: **[확립]** 수학적 결과 또는 조건이 명확한 정리; **[관행]** 문헌에 구현된 방법(보편 최적성 아님); **[실증]** 특정 실험에서 관측된 결과; **[조건부/논쟁]** 일반화가 보장되지 않거나 반례가 있는 주장; **[제안]** 본 연구의 TAKT 적용 설계/판정 기준(외부에서 검증된 수치 아님); **not found** 이번 조사에서 해당 증거를 확인하지 못함.
- 내부 맥락: 제공된 00-PROJECT-BRIEF.md, 01-FACTORY-SIM-BRIEF.md, 02-COMMON-ENGINE-BRIEF.md는 프로젝트 AI가 정리한 잠정 내부 기록이다. 공개 URL: not found. 내부 실측치를 외부 연구로 인용하지 않는다. 실제 TAKT 소스의 RNG 호출 지점, 원시 짝별 결과 및 배포 모집단 가중치는 이번 조사에서 직접 계측하지 않았다. 아래의 내부 시험은 실행 제안이지 이미 수행한 시험이 아니다.

## 0. 결론 및 판정

**같은 시드를 지정하는 것과 같은 확률 사건에 같은 난수를 배정하는 것은 다르다.** 정책 변경으로 배차 순서, 재시도, 정비, 주문 처리 순서, 이벤트 수가 달라지면 전역 순차 RNG의 동일 시드는 사건별 동일 난수를 보장하지 않는다. 가장 먼저 난수를 확률적 의미에 따라 분리하고, 이후 동일 개체·동일 사건의 의미 주소로 조회하는 구조를 권한다. 단, 사건의 물리적 의미가 달라졌는데 강제로 같은 난수를 부여하면 잘못된 결합(coupling)이 된다. 순서 변경에 대한 조건부 CRN 정리: Glasserman & Yao (1992), https://doi.org/10.1287/mnsc.38.6.884 ; 실제 순서 어긋남의 사례: L'Ecuyer & Buist (2006), https://www.informs-sim.org/wsc06papers/075.pdf .

**[확립]** 두 정책 출력의 주변분포를 보존하는 CRN은 평균 차이의 목표값을 변경하지 않는다. 분산 감소가 발생하는지는 출력의 공분산에 달려 있다. 사건 주소를 완벽하게 동기화해도 평균 차이의 분산이 반드시 작아지는 것은 아니다. Wright & Ramsay의 재고 실험은 음의 상관으로 분산이 증가할 수 있음을 보고했다. https://doi.org/10.1287/mnsc.25.7.649 .

**[실증]** L'Ecuyer & Buist의 콜센터 DES에서 서비스시간을 0.1% 줄이는 두 정책의 일별 출력 차이 분산은 독립난수 157,745, 미동기화 동일 시드 1,979, 모든 고객의 서비스·인내 난수를 사전 배정한 CRN 5였다(논문 Table 4의 표시 정밀도). 즉 미동기화 방식도 효과가 남지만, 완전 동기화에 비해 차이의 분산이 약 396배 더 크다. 동일 실험의 10% 변경에서는 11,036 대 9,307로 격차가 작다. 이 수치는 콜센터의 결과이지 TAKT의 예상 실측치가 아니다. https://www.informs-sim.org/wsc06papers/075.pdf .

**[제안]** TAKT 평가 원장은 다음 네 층을 분리한다. (1) 외생 시나리오/난수 원장, (2) 정책이 실제로 본 상태와 선택, (3) 전체 실행별 결과와 짝 차이, (4) 배포 모집단에 가중한 개선과 신뢰구간. 개발용 판·시드와 봉인된 검증용 판·시드를 나누고, 독립난수(IRN), 현재 동일 시드, 발생원별 스트림, 의미 주소형 CRN을 같은 계산량 조건에서 비교한다. 문헌 근거: https://doi.org/10.1287/opre.50.6.1073.358 ; https://www.informs-sim.org/wsc21papers/110.pdf ; https://doi.org/10.1287/ijoc.2023.1273 .

직접 적용 가능한 고정 분산 감소율, 자동차 인바운드 물류에서 위 네 방법을 동일 조건으로 비교한 공개 원시 짝별 데이터, TAKT 자체의 분산 감소율: **not found**. 채택은 아래 실험의 결과에 따라야 한다.

## 1. (a) 평가 대상의 조작적 정의와 의사결정 시점의 정보

### 1.1 정책, 시나리오, 난수 세계

[제안/정의] 시나리오를 $s$ (판, 수요 체계, 고장 종류, 초기조건 등), 정책을 $\pi$, 독립 반복 번호를 $r$, 시간 범위를 $[0,H]$, 외생 확률 세계를 $W_{sr}$라 한다. 정책 출력은

$$Y_{\pi,sr}=g_s(\pi,W_{sr};H).$$

정책은 상태를 관찰해 배차, 정비, 생산순서 등을 선택하는 규칙이다. $Y$는 사전 고정한 단일 실행 KPI(비용, 정시율, 해결률 등)이다. 외생 세계에는 수요 도착, 공급자별 품질 잠재값, 날씨/교통 충격, 고장 위험에 사용될 잠재 난수가 포함될 수 있다. 초기 스냅샷이 불확실하면 $W$에 포함한다. CRN은 두 실행을 결합하는 계산 실험이며 실제 운영 데이터를 자동으로 대표하지 않는다. 정책별 주변분포를 보존한 결합의 목적: https://doi.org/10.1287/mnsc.38.6.884 .

비용은 낮을수록 좋다고 정의하고 기준 정책 B와 후보 A의 개선을 $D_{sr}=Y_{B,sr}-Y_{A,sr}$로 둔다. 높은 값이 좋은 KPI에는 $D_{sr}=Y_{A,sr}-Y_{B,sr}$를 사용한다. 항상 양수가 개선이다.

$$\Delta_s=E[D_{sr}\mid s],\qquad \Delta_{\mathrm{deploy}}=\sum_{s=1}^{L}p_s\Delta_s,\quad \sum_s p_s=1.$$

$p_s$는 목표 배포 모집단에서의 판/운영 조건/외생 고장 층의 확률 또는 명시한 가중치이다. $L$은 서로 배타적이고 전체를 포괄하는 층 수. 실험에서 각 층을 동일 수로 실행해도 배포 가중치가 동일하다고 가정할 수 없다. 모집단 가중치 추정 원리: Penn State STAT 506, https://online.stat.psu.edu/stat506/Lesson06 .

### 1.2 정보 제약: 난수 세계를 공유하되 미래를 보여주지 않는다

[제안] 정책 $\pi$의 행동 $a_t=\pi(\mathcal I_t)$에서 $\mathcal I_t$는 시점 $t$까지 실제 관측 가능한 상태, 예측 정보, 이전 행동, 승인된 작업 지시이다. 실행 엔진이 내부적으로 미래 난수를 주소로 조회 가능하더라도 의사결정 모듈은 보지 못하도록 별도 인터페이스를 둔다. 미래 실제 주문/고장/교통 실현값, 상대 정책의 미래 결과, 주입된 정답 원인은 정책의 입력에서 제외한다. 예정 주문 등 실운영 시 이미 공개된 정보만 예외로 한다.

what-if 평가에 현재 상태부터 미래를 샘플링하는 것은 가능하되, 실행 세계와 분리한 planning namespace와 계획용 시드를 사용한다. 최종 평가의 숨은 미래를 후보 탐색에 소비하지 않는다. 정책 내부 무작위 tie-break도 외생 교통/고장 RNG와 분리한다. 이는 본 연구의 비선견(nonanticipation) 설계이며, 최적화와 최종 독립 사후평가를 구분하는 SimOpt의 실험 설계를 참고한다. Eckman, Henderson & Shashaani (2023), https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt .

### 1.3 KPI와 분모의 사전 고정

[제안] 내부 물류 brief는 Leipzig 판에서 1틱=30초, H=24,780틱(약 8.6일), 기준판과 후보를 동일 시드로 비교한다고 명시한다. 공장 brief는 주입된 고장 순간과 평가 사건을 별도로 집계한다. 이 내부 사양의 공개 출처는 not found. 다음은 기존 정의를 재현하고 모호성을 드러내기 위한 평가 계약이다.

| KPI | 정의 및 단위 | 분모/주의 |
|---|---|---|
| 총비용 | $C_\pi=C_{\rm stop}+C_{\rm late}+C_{\rm truck}+C_{\rm inventory}+\cdots$ [비용 단위/실행] | 모든 팔 동일 H, 동일 장부 버전 |
| 라인 정지 비용 | $\sum_{t=0}^{H-1}\sum_e c_e I_{e,t}$; $I_{e,t}=1$이면 수요가 있고 필요한 조건 중 자재 부족으로 배치 시작 불가, $c_e$는 비용/틱 | 설비/공장 $e$ 및 틱; 라인이 다른 이유로 정지한 경우 분류 규칙 고정 |
| 정시율 | $100\sum_{j\in J}1\{T_j\le d_j\}/|J|$ [%] | $J$는 기간 내 납기인 공통 외생 작지 집합, $T_j$ 완료틱, $d_j$ 납기틱. 미완료는 실패. $|J|=0$은 NA로 기록 |
| 고장 해결률 | $100\sum_{j\in F}1\{\text{해결 기준 충족}\}/|F|$ [%] | $F$는 사전 지정한 평가 가능 외생 고장 기회; 탐지 성공 건만 분모로 삼지 않는다 |
| 상대 비용 개선 | $100(E[C_B]-E[C_A])/E[C_B]$ [%] | $E[C_B]>0$일 때 정의; 실행별 백분율 평균과 다른 추정 대상. 짝 bootstrap에서 분자·분모를 함께 재계산 |
| 짝 차이 | $D_{sr}$ [비용 단위 또는 %p] | 한 시드 세계에서 두 정책 결과의 차이; 비용은 B-A, 정시율/해결률은 A-B |

장부에 종료시 미완료 작지의 지각 비용 누락이 있다면 CRN으로 해결되지 않는다. 동일 비교에서 기존 장부와 별도 누적 지각 민감도 장부를 미리 고정할 것을 제안한다. 예: $C_{\rm late}^{\rm accrued}=\sum_j k_j q_j[\min(T_j,H)-d_j]_+$, 미완료이면 $T_j=\infty$, $k_j$ 비용/(수량·틱), $q_j$ 수량, $[x]_+=\max(x,0)$; 해당 기간 내 관측 지각만 포함하고 H 이후 실제 완결 비용은 모른다. 정책이 작지 자체를 생성하는 경우에는 외생 수요 기회 정의와 비용 정책을 별도로 확정한다. 이는 프로젝트 brief에 적힌 잠정 장부 결함에 대한 제안이며, 해당 장부의 외부 검증 문헌 및 실제 수정 결과는 not found. CRN이 바꾸는 것은 결합/추정의 정밀도라는 근거: https://doi.org/10.1287/mnsc.38.6.884 .

## 2. (b) 표준 방법과 수식

### 2.1 공통난수의 수학적 본질

[확립] 같은 시나리오에서 $X=Y_B$, $Z=Y_A$를 비용으로 놓으면

$$E[X-Z]=E[X]-E[Z],$$

$$V_{\rm CRN}=\operatorname{Var}(X-Z)=\sigma_X^2+\sigma_Z^2-2\rho\sigma_X\sigma_Z,$$

$$V_{\rm IRN}=\sigma_X^2+\sigma_Z^2,$$

여기서 $\sigma_X,\sigma_Z$는 각각 실행 출력의 표준편차(비용 또는 KPI 단위), $\rho=\operatorname{Corr}(X,Z)$는 무차원 상관계수, $V$의 단위는 출력 단위의 제곱이다. 기대값의 동일성은 주변분포가 동일하게 유지될 때 성립한다. 독립난수에서는 공분산이 0이고, CRN에서 양이면 개선, 음이면 악화된다. Glasserman & Yao (1992), Management Science 38(6), 884–908, §1–2: https://doi.org/10.1287/mnsc.38.6.884 ; 저자 공개 PDF https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

분산비와 분산 감소율을 서로 구별한다.

$$R=\frac{V_{\rm CRN}}{V_{\rm IRN}},\quad \mathrm{VRR}=1-R,\quad \mathrm{VRF}=1/R.$$

$\mathrm{VRR}$은 분산 감소의 비율(100을 곱하면 %), $\mathrm{VRF}$는 동일 짝 수에서 독립 대비 분산의 역비, 또는 큰 표본 근사에서 동일 표준오차에 필요한 짝 수의 배수이다. 독립 짝 $n$개이면 $\operatorname{Var}(\bar D)=V/n$, 따라서 동일 $n$에서 $\mathrm{SE}_{\rm CRN}/\mathrm{SE}_{\rm IRN}=\sqrt R$. 출력 분산이 같으면 $R=1-\rho$. 위 식을 대입하면 $\sigma_X=\sigma_Z$일 때 다음 예시가 나온다. 수치는 외부 실측이 아니라 수학적 예시이다. 근거: 위 Glasserman & Yao 분산 항등식.

| 출력 상관 $\rho$ | 잔여 분산 R | 감소율 VRR | VRF | SE 비율 |
|---:|---:|---:|---:|---:|
| -0.5 | 1.5 | -50% | 0.667 | 1.225 |
| 0 | 1 | 0% | 1 | 1 |
| 0.25 | 0.75 | 25% | 1.333 | 0.866 |
| 0.5 | 0.5 | 50% | 2 | 0.707 |
| 0.9 | 0.1 | 90% | 10 | 0.316 |
| 0.99 | 0.01 | 99% | 100 | 0.1 |

출력 분산이 다르면 $R\ge (\sigma_X-\sigma_Z)^2/(\sigma_X^2+\sigma_Z^2)$라는 하한이 있다($\rho\le1$에서 직접 도출). 따라서 완전한 출력 상관조차 서로 다른 출력 분산을 없애지 못한다. $V_{\rm IRN}=0$이면 R/VRF는 정의되지 않으므로 NA, $V_{\rm CRN}=0<V_{\rm IRN}$이면 이론적 VRF는 무한대이되 유한 표본에서 0을 관측했다고 실제 무한대라 결론 내리지 않는다.

### 2.2 보장되는 조건과 반례

[확립/조건부] Glasserman & Yao는 분포 비교, 구조 비교, 민감도 분석을 구분한다. 독립 균등난수 좌표에 두 출력이 같은 방향으로 단조적이면 양의 공분산을 기대할 수 있으며, 논문은 특히 사건 발생시각의 단조성·연속성과 순서 교환이 미치는 조건을 통해 특정 DES 계열에서 이를 보장한다. 모든 DES가 해당하지는 않는다. 스케줄 변경, 자원 경쟁, 우선순위 역전, 버퍼 막힘, 규칙의 임계값, 수송·정비의 되먹임이 있는 TAKT에서는 조건을 별도로 검증해야 한다. https://doi.org/10.1287/mnsc.38.6.884 .

직접 구성한 반례: $U\sim U(0,1)$, $X=U$, $Z=1-U$. 두 출력 주변분포는 동일하지만 $\operatorname{Cov}(X,Z)=-1/12$, 차이 분산은 $1/3$이고 독립 대비 $1/6$의 두 배이다. [확립/직접 도출] 같은 U 공유만으로 성과 보장이 불가능함을 보여준다. 실제 재고 모형 반례: Wright, R. D. & Ramsay, T. E. Jr. (1979), Management Science 25(7), 649–656, https://doi.org/10.1287/mnsc.25.7.649 . 공개 초록을 확인했으며 이 논문의 정확한 음의 상관/분산 증가 수치 표 원문은 not found.

### 2.3 방법 I — 발생원별 스트림과 독립 반복 서브스트림

[관행] L'Ecuyer, Simard, Chen & Kelton (2002), Operations Research 50(6), 1073–1075, https://doi.org/10.1287/opre.50.6.1073.358 ; 공개 원고 https://www.iro.umontreal.ca/~lecuyer/myftp/streams00/opres-streams-2002.pdf . 여러 스트림과 서로 겹치지 않는 긴 서브스트림을 운용하고 반복마다 다른 서브스트림을 할당한다. MRG32k3a의 전체 주기는 약 $2^{191}$이며 이는 RNG의 구조적 특성이지 정책 비교의 VRF가 아니다. 추가 정리: L'Ecuyer, Nadeau-Chamard, Chen & Lebar (2021), Winter Simulation Conference, https://www.informs-sim.org/wsc21papers/110.pdf .

[제안] 발생원 $m$별 스트림 $S_m$을 두고 반복 $r$마다 서브스트림 $S_{m,r}$을 사용한다. 정책 B/A에서는 각각 같은 $S_{m,r}$의 시작 상태로 리셋한다. 예: 수요, 도로 외생 충격, 처리시간, 품질, 고장 위험, 수리시간, 정책 내부 난수. 한 스트림에서 난수 소비 수가 달라져도 다른 발생원의 순서에는 영향이 없다. 그러나 같은 스트림 내부에서 주문 B가 생략되면 이후 주문 C의 난수가 밀린다. 따라서 이것만으로 완전 동기화라고 부르지 않는다.

예시(난수값은 설명용 기호):

| 순차 소비 | 기준 B | 후보 A | 문제 |
|---|---|---|---|
| 전역 첫 호출 | 주문 X의 수요 $u_1$ | 주문 X의 수요 $u_1$ | 일치 |
| 전역 두 번째 | 트럭 T1의 처리 $u_2$ | 트럭 T2의 처리 $u_2$ | 다른 개체 |
| 전역 세 번째 | 트럭 T2의 처리 $u_3$ | 주문 Y의 수요 $u_3$ | 다른 발생원 |
| 발생원별 처리 스트림 | T1: $v_1$, T2: $v_2$ | T2: $v_1$ | 여전히 같은 발생원 내 어긋남 |

공식 DES 사례: OMNeT++ Simulation Manual §7.3, https://doc.omnetpp.org/manual/ch-sim-lib ; ns-3의 random variables manual, https://gitlab.com/nsnam/ns-3-dev/-/blob/3f03c91a77ad98d7480670459fc80b647c8f5045/doc/manual/source/random-variables.rst . 단순한 호출 순번이나 객체 생성 순번을 스트림 번호로 자동 배정하는 것을 피하고 안정적 매핑을 명시한다.

### 2.4 방법 II — 개체별 스트림 및 잠재 난수의 사전 배정

[관행] 확률적 개체의 고정 ID별로 난수 스트림을 만들거나 개체가 처음 등장할 때 필요한 잠재 난수를 모두 사전 배정한다. 개체가 처리되지 않거나 중간에 탈락해도 다른 개체의 난수는 이동하지 않는다. 단, 개체 자체의 분기에서 호출 수가 달라지는 경우 다시 문제가 생기므로 개체+발생원+기회 번호의 결합이 필요하다. Stout & Goldie (2008), Health Care Management Science 11, 399–406, https://doi.org/10.1007/s10729-008-9067-6 ; 공개 저자 원고 https://pmc.ncbi.nlm.nih.gov/articles/PMC2761656/ . L'Ecuyer & Buist (2006), WSC, §4: https://www.informs-sim.org/wsc06papers/075.pdf .

[제안] 작지나 부품의 잠재 품질/처리 요구량이 외생적으로 존재하면 작지 ID에 귀속한다. 반대로 설비 자체의 다음 실제 고장 임계값이라면 설비 ID 및 정비 후 수명 주기 ID에 귀속한다. 물류의 현재 재고는 (공장, 품목)별 단일 수량이라는 내부 제약이 있으므로 입고 이후 존재하지 않는 물리 lot ID를 꾸며내어 난수를 붙이지 않는다. 공급 배치 ID는 공급 경계에서만 사용하고 재고 수량 모델의 의미를 별도로 설계한다(내부 brief, 공개 URL not found).

### 2.5 방법 III — 역변환(inverse transform)과 조건부 분포

[확립] 누적분포함수(CDF) $F_\theta(x)$와 $U\sim U(0,1)$에 대해

$$X_\theta=F_\theta^{-1}(U),\qquad F^{-1}(u)=\inf\{x:F(x)\ge u\}.$$

CDF는 무차원 누적확률, $x$는 변수의 물리 단위, $\theta$는 분포 모수이다. 같은 U를 다른 정책 조건 $\theta_B,\theta_A$에 적용하면 정책별 정확한 주변분포(이상적 RNG와 정확한 역함수 가정)를 유지하면서 동일 분위수를 공유한다. 일변량의 단조 분위수 결합은 주어진 주변분포에서 공분산을 최대화하지만 전체 네트워크 출력에 대한 최적성은 별도 문제이다. 출처: Glasserman & Yao §2, https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; L'Ecuyer et al. (2021), §1, https://www.informs-sim.org/wsc21papers/110.pdf .

| 확률 변수 | 같은 U에 대한 변환(직접 도출 예시) | 단위/조건 |
|---|---|---|
| 지수 처리시간 | $T=-\ln(1-U)/\lambda$ | $\lambda>0$ [1/시간], T [시간] |
| Weibull 수명 | $T=\eta[-\ln(1-U)]^{1/k}$ | $\eta>0$ [시간/사용량], $k>0$ 무차원 |
| Bernoulli 고장/합격 | $B=1\{U<p\}$ | $p$는 조건부 확률, B는 0/1 |
| 이산 품목/고장 종류 | $J=\min\{j:\sum_{\ell\le j}p_\ell\ge U\}$ | $p_\ell\ge0,\sum p_\ell=1$; 범주 순서를 의미에 따라 고정 |

출처/유도 원리: https://www.informs-sim.org/wsc21papers/110.pdf ; OMNeT++ 공식 분포 설명 https://docs.omnetpp.org/manual/index . 0/1 끝점의 로그 오류를 피하도록 열린 구간 변환을 고정한다.

[관행/조건부] 거절 샘플링·재시도는 소비하는 균등난수 개수가 달라질 수 있다. 공통 순차 스트림에 직접 실행하면 다음 사건이 밀릴 수 있으므로 (i) 역 CDF, (ii) 사건 전용 서브스트림, (iii) 같은 분포 모양의 잠재변량을 공통으로 샘플하고 스케일만 변경하는 방식, (iv) 사건 주소 안의 재시도 번호로 제한하는 방식을 고려한다. L'Ecuyer & Buist §4에서는 gamma 모양은 고정이고 스케일만 변할 때 거절 알고리즘도 동기화가 유지되어 역변환과 유의한 차이를 관찰하지 않았다. 역변환이 항상 필수라는 주장은 틀리다. https://www.informs-sim.org/wsc06papers/075.pdf .

고장 위험이 정책 때문에 변할 수 있는 경우 공통 고장 시각을 강제로 고정하면 개입 효과 자체를 없앨 수 있다. [제안/직접 도출] 설비 수명 주기 $c$마다 $E_{e,c}=-\ln U_{e,c}$의 단위 없는 누적위험 임계값을 공유하고, 각 팔에서 $A_\pi(t)=\int_0^t h_\pi(u)du$를 누적해 $T_\pi=\inf\{t:A_\pi(t)\ge E_{e,c}\}$로 실패 시점을 정한다. $h$는 순간 위험률 [1/시간], $A$는 무차원, $T$는 시간이다. 연속 위험모형에서 생존함수는 $P(T>t)=e^{-A_\pi(t)}$ (고정된 위험경로의 경우). 정비 후 어떤 수명 주기가 새로 시작되는지 모형 명세 필요. 틱 모델에서는 $\Delta A=h(t)\Delta t$ 등 사전 정의한 적분을 사용한다. 이 설계는 역변환의 생존분포 적용이며 TAKT 고장 법칙의 적합성은 미검증. 근거: https://www.informs-sim.org/wsc21papers/110.pdf .

### 2.6 방법 IV — 의미 주소형(event-indexed) 난수와 counter-based PRNG

[확립/구현] Salmon, Moraes, Dror & Shaw (2011), Proceedings of SC11, ACM, “Parallel Random Numbers: As Easy as 1, 2, 3”, https://doi.org/10.1145/2063384.2063405 ; 원문 https://random123.com/papers/random123sc11.pdf . 순차 상태 업데이트 대신 키 $K$와 카운터 $C$에 대해 출력 블록 $B=G_K(C)$를 얻는 방식이다. Random123(Philox, Threefry 등)은 논문에서 BigCrush 등을 통과했다고 보고한다. 그 사실은 실수형 변환, 키 설계, 사건 결합 전체의 통계적 타당성을 자동 보장하지 않는다. 공식 코드: https://github.com/DEShawResearch/random123 ; 현대 RNG 방식 비교: https://www.informs-sim.org/wsc21papers/110.pdf .

[제안] 의미 주소를 다음과 같이 고정한다.

$$a=(\text{schemaVersion},s,r,m,e,o,j),\qquad U_a=\operatorname{UniformOpen}(G_{K(s,r,m)}(C(e,o,j))).$$

- $s$: 비교되는 외생 시나리오의 ID. 같은 판/외생 조건을 공유하는 팔에서는 동일. 시나리오 간 독립을 원하면 다르게 설정.
- $r$: 독립 반복 ID. 기존 시드 문자열과 별도 고유 반복 번호 가능.
- $m$: 발생원 또는 의미 도메인(수요, 교통, 수리 등).
- $e$: 안정적 개체 ID 또는 방향을 가진 개체 쌍(예: 작지, 설비, 도로 구간).
- $o$: 물리적 기회 ID(외생 시간 슬롯, 작지의 고유 공정 단계, 정비 주기 및 정해진 기회).
- $j$: 한 사건 안의 난수 종류/성분/재시도 번호. 서로 독립이어야 할 여러 변량의 주소는 달라야 한다.
- $K,C$: 지정 PRNG의 키/카운터 크기에 맞춘 충돌 없는 배정 또는 검증된 키 유도. 실제 충돌과 범위 초과를 계측한다. 비공유 난수에는 별도 팔 네임스페이스. 위 식은 구현 설계로서 특정 공식 표준의 강제 포맷은 아니다.

주의: 이벤트 큐의 pop 순번, 현재 배열 인덱스, 실행 중 증가하는 전역 이벤트 번호, 호출 스택 위치, 병렬 작업자 번호는 정책 변경으로 이동할 수 있어 공통 의미 주소로 부적합하다. 동일 대상의 같은 주소를 읽는 것은 허용하되 독립이어야 할 사건에 주소가 재사용되면 오류다. 전역 event index가 아니라 **semantic event index**가 핵심이다. Random123 원 논문은 계산 자원 번호 대신 애플리케이션 개체 ID 등으로 난수를 주소화하는 설계를 설명한다. https://random123.com/papers/random123sc11.pdf .

| 확률 발생원 | 권장 주소 의미 [제안] | 공유 조건 |
|---|---|---|
| 외생 작지 도착 | (수요 발생원, 외생 도착 ordinal) | 정책과 무관하게 같은 수요 과정인 경우 |
| 작지별 잠재 가공 요구량 | (작지 ID, 고정 공정 단계, 변량 종류) | 같은 물리적 작업의 요구량; 조건이 바뀌면 F만 변경 |
| 도로 외생 혼잡 | (도로 구간, 절대 시간 슬롯, 충격 성분) | 같은 시간·장소의 날씨/혼잡; 차량 자체 지연과 분리 |
| 설비 고장 | (설비 ID, 수명 주기, 누적 위험 임계값) | 같은 초기 설비와 대응되는 수명 주기; 다른 실제 시각 허용 |
| 소비품 수명 | (실제 대응되는 공급/교체 개체, 수명 변량) | 다른 교체품이 물리적으로 동일하다는 가정이 없으면 억지 매칭 금지 |
| 공장 도크 서비스 | (작지/물리 방문 ID, 도크 작업 성분) 또는 서버별 실제 서비스 순번 | 어느 결합이 물리 모형과 일치하는지 사전 선언하고 시험 |
| 사람/사고/차량 | (외생 환경 사건 ID, 위치/시간, 종류) | 외생이면 공통; 정책이 발생위험을 바꾸면 조건부 샘플링 |
| 정책 내부 탐색/타이브레이크 | (policy namespace, 결정 ID, candidate, local index) | 기본적으로 외생 RNG와 독립; 동일 알고리즘 비교일 때만 사전 명시해 공유 |

같은 틱을 주소로 써도 위험의 의미는 다를 수 있다. 예를 들어 절대시간 교통장은 같은 시각·구간에 공통인 것이 의미 있지만, 동일 작지가 더 늦게 도크에 도착했다고 도크 처리 난수를 그 절대틱에 묶으면 같은 작지 요구량이 달라진다. 여러 대상이 같은 시간 슬롯에 독립적으로 샘플되어야 하는 경우 대상 ID도 반드시 포함한다. 정책별로 다른 확률적 선택 집합에서 순차 인덱스로 동일 U를 배정하면 각 후보의 의미가 달라진다. 후보별 keyed score를 부여하는 방식은 모형이 그 방식의 선택 분포를 정당화할 때만 사용한다.

### 2.7 상호작용·개체 생성/삭제·공통 환경의 주의점

[관행/실증] Klein, Abeysuriya, Stuart & Kerr (2024), arXiv:2409.02086 v2, preprint, https://arxiv.org/html/2409.02086v2 . Starsim에서는 확률적 결정별 PRNG, 시간별 점프, 개체별 안정 슬롯, 쌍별 난수를 결합하였다. 새 개체가 생기거나 사라지면 순차 UID만으로 대응시키지 않는다. 논문은 슬롯 충돌 가능성과 계산량의 절충도 설명한다. 현재 공식 문서는 큰 정책변경/긴 기간에서 결과의 상관이 약해질 수 있다고 명시한다. https://starsim.org/v4/user_guide/architecture_randomness.html .

[제안] 공장 모델에서 정책 때문에 새 배치가 생길 때는 외생 작지의 하위 분할 ID 또는 명확한 부모/기회 ID로 이름을 정한다. 매칭 불가능한 개체는 미매칭으로 기록하고 독립 namespace를 할당한다. 두 개체의 상호작용이면 방향이 중요한 경우 (sourceID,targetID), 대칭이면 정렬한 쌍을 사용하고 동일한 사건의 재시도는 별도 j로 정의한다. 여러 차량이 같은 혼잡을 경험하는 공통 원인이 필요한 경우 공통 환경장 + 개체별 잔차를 별도로 생성한다. 모든 차량에 하나의 U를 주는 방식은 독립 잔차를 손상한다.

일반적으로 공동분포(공장간 수요 상관, 도로 구간간 혼잡 상관 등)가 원 모형의 일부이면 독립 키를 무조건 적용하는 것도 잘못이다. 먼저 공통 잠재요인과 조건부 독립 잡음을 명시하고, 그 잠재요인 자체를 공유한다. 올바른 분포와 결합의 구분: https://doi.org/10.1287/mnsc.38.6.884 .

### 2.8 이산사건 모형에 대한 한 단계 더: 위험시간/공통 반응 기회

[제안] 상태 종속 강도에 따라 발생하는 사건에서는 외생 사건 목록을 모든 팔에 동일하게 고정하는 대신 공통 단위 지수 임계값 또는 지배 강도의 후보 기회(모형에 맞는 경우)를 이용해 각 팔의 실제 위험에 따라 사건을 발생시킨다. 예를 들어 일정한 상한 강도 $\Lambda$가 있고 각 팔의 강도 $\lambda_\pi(t)\le\Lambda$라면 공통 후보 Poisson 과정과 공통 $U_i$에 대해 $U_i\le \lambda_\pi(t_i)/\Lambda$일 때 채택한다. $\Lambda,\lambda$ 단위는 1/시간, $t_i$는 후보 시각. 정확성은 상한, 조건부 강도, 적합한 독립 난수라는 가정 아래의 thinning 성질에 따른다. Lewis & Shedler의 고전 논문 “Simulation of nonhomogeneous Poisson processes by thinning”, Naval Research Logistics Quarterly (1979), DOI https://doi.org/10.1002/nav.3800260304 는 참고 문헌 식별자이며 이번 조사에서 본문은 not found; 따라서 TAKT 채택의 검증 완료 근거로 사용하지 않는다. 일반 역변환/CRN 배경: https://www.informs-sim.org/wsc21papers/110.pdf . 이 방법은 모델이 Poisson/조건부 강도 표현을 실제로 충족할 때만 시험한다.

## 3. (c) 보고된 수치와 분산 감소의 유지율

### 3.1 직접 비교하기 가장 적합한 원 논문: 콜센터 DES

L'Ecuyer, P. & Buist, E. (2006), “Variance Reduction in the Simulation of Call Centers”, Proceedings of the 2006 Winter Simulation Conference, pp. 604–613, §4 및 Table 4, https://www.informs-sim.org/wsc06papers/075.pdf .

[실증] 일별 특정 서비스시간 이내에 응답받는 호출 수의 차이를 비교한다. 서비스 평균 시간을 $\delta$만큼 줄이며 독립 일별 짝 $n=10^4$로 평가했다. 발생원은 일별 부하 요인, 도착 간격, 서비스 시간, 인내 시간이다. 사전 배정과 실제 사용시 배정이 순서 변화에 미치는 영향을 직접 비교하였다.

- a: 응답되지 않는 호출도 서비스 시간 생성; b: 응답된 호출만 서비스 시간 생성.
- c: 도착한 모든 호출에 인내 시간 생성; d: 바로 처리되지 않는 호출만 인내 시간 생성.
- IRN은 독립 난수, no sync는 전역 단일 스트림 + 필요한 시점에만 생성, CRN(a+c) 등은 발생원 분리 및 위 규칙.

다음은 원표의 차이 분산을 선별하여 비교용으로 재정리하고 아래 비율을 계산한 것이다. 분산 단위는 (호출 수)^2/일별 짝의 출력 차이이며, 평균의 분산을 구할 때에는 $10^4$로 나눈다. 논문 표의 정수 반올림으로 인해 가장 작은 분산의 비율은 근사값이다. 출처: https://www.informs-sim.org/wsc06papers/075.pdf (Table 4).

| 방식 | 10% 변경 | 1% 변경 | 0.1% 변경 |
|---|---:|---:|---:|
| IRN (a+c) | 192680 | 160486 | 157745 |
| 동일 시드 미동기화 (b+d) | 11036 | 2417 | 1979 |
| 동기화 (a+c) | 9307 | 122 | 5 |
| 동기화 (a+d) | 9502 | 389 | 197 |
| 동기화 (b+c) | 9714 | 237 | 21 |
| 발생원 분리 후 필요시 소비 (b+d) | 9646 | 312 | 81 |

공통 IRN(a+c)을 분모로 삼은 계산:

| 파생 지표 | 10% 변경 | 1% 변경 | 0.1% 변경 |
|---|---:|---:|---:|
| 미동기화 VRR | 94.27% | 98.49% | 98.75% |
| 완전 동기화(a+c) VRR | 95.17% | 99.924% | 99.9968% |
| 미동기화 VRF | 약 17.46 | 약 66.40 | 약 79.71 |
| 완전 동기화 VRF | 약 20.70 | 약 1315.46 | 약 31549 |
| 미동기화 잔여 분산 / 완전 동기화 잔여 분산 | 약 1.19 | 약 19.81 | 약 395.8 |
| 발생원 분리(b+d) 잔여 분산 / 완전 동기화 잔여 분산 | 약 1.04 | 약 2.56 | 약 16.2 |

이 표는 동일 시드가 무효라고만 말할 수 없다는 반례인 동시에, 작은 정책 차이를 측정하는 데 동기화가 결정적으로 중요할 수 있다는 실증이다. 특히 98.75%와 99.9968%는 백분율상 가까워 보이나 남은 잡음은 약 396배 다르다. 큰 개선/작은 개선을 섞지 말고 절대 잔여 분산과 VRF를 병기해야 한다.

논문은 a+c가 해당 모형에서 가장 좋았지만 다른 모형에서 b+d가 더 좋을 수 있다고 명시한다. §4.2는 이 모형에서 작은 $\delta$에 대해 $\operatorname{Var}(\Delta_i)=O(\delta^{1-\epsilon})$ ($\epsilon>0$)라는 조건부 상한을 보인다. 일반 DES에서 이 수렴률을 보장하지 않는다. $O(1)$인 IRN과 달리 작은 섭동에서 차이가 생기는 확률이 줄어드는 구조에 의존한다. 원문 §4.2: https://www.informs-sim.org/wsc06papers/075.pdf .

### 3.2 다른 분야의 수치 — 동일 분모가 아님을 명시

다음 표는 서로 다른 대상, 기간, 결합과 비교군의 발표값이다. 의료 결과를 자동차 물류의 직접 보정값으로 쓰지 않는다.

| 연구(저자/연도/학술지 또는 발표처) | 비교 조건 | 발표 결과 | 이전 가능성/한계 | 원문 URL |
|---|---|---|---|---|
| Stout & Goldie (2008), Health Care Management Science 11:399–406 | 유방암 개별 모형, 동기화 적용/미적용, Figure 2 | 차이 분산 82% 감소, 표본 10배 증가는 별도 비교에서 71% 감소 | 개체별 확률 사건의 분리가 유사하나 공장 출력과 다름 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2761656/ ; https://doi.org/10.1007/s10729-008-9067-6 |
| Murphy, R.W. Klein, Smolen, T.M. Klein & Roberts (2013), Health Services Research 48(4):1508–1525, Table 1 | 골다공증 치료 미시 모형, 환자 1,024,000명; 독립/초기 특성만 공통/완전 CRN | 비용 차이 분산 감소 부분 5.55%, 완전 93.58%; CI 반폭 감소 2.81%, 74.67% | 초기조건만 공유하면 후속 경로에서 이득을 잃을 수 있음 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3725537/ ; https://doi.org/10.1111/1475-6773.12044 |
| Klein, Abeysuriya, Stuart & Kerr (2024), arXiv preprint v2, PPH | 100,000 초기 합성 개체, 250 반복, 10%/90% 개입, 전역 동일 시드 대비 | 모성 사망 수의 SE 감소 배수 6.2/1.75, 필요 반복 약 38/3배; 출생 수는 약 14,000/1,800배 | 상호작용 없는 인구 모형의 일부 출력; 큰 값은 매우 작은 차이 분산의 결과 | https://arxiv.org/html/2409.02086v2 |
| 동일 Klein et al., SIR | 닫힌 인구·정적 네트워크, 5% 또는 90% 백신 범위 | 5%에서 10배 이상, 작은 인구에서 거의 30배의 반복 감소; 90%에서는 약 20% 절감 | 약한 개입에서 비교 정밀도 이득이 더 클 수 있음 | https://arxiv.org/html/2409.02086v2 |
| 동일 Klein et al., HIV/VMMC | 초기 10,000명, 500 반복, 동적 인구/네트워크 | 5/20/50년 시점 감염 예방 수 VRF 24/2.3/1.4, 사망 예방 수 95/5.7/1.6 (같은 SE 기준, 전역 동일 시드 대비) | 시간이 지나 정책 궤적이 구조적으로 갈라지면 이득이 크게 줄 수 있음 | https://arxiv.org/html/2409.02086v2 |
| Wright & Ramsay (1979), Management Science 25:649–656 | 재고 모형의 정책 비교 | 음의 상관과 분산 증가 보고; 정확한 숫자 not found | 물류와 관련된 반례. 전체 스트림 공유를 기본적으로 최적이라 할 수 없음 | https://doi.org/10.1287/mnsc.25.7.649 |
| Adewunmi & Aickelin (2012), Springer, Use Cases of Discrete Event Simulation, Ch. 1; 공개 원고 2013 | 제조·콜센터·cross-docking의 VRT 비교 | CRN이 모든 도메인에서 최상은 아님; 비교 대상 단일 출력 SD와 짝 차이 분산이 혼재해 TAKT식 VRR로 환산할 값 not found | 가까운 산업 분야의 조건부 사례; 특히 짝 차이 분산과 주변 출력 분산을 구별해야 함 | https://doi.org/10.1007/978-3-642-28777-0_1 ; https://arxiv.org/pdf/1305.7424 |

Klein 등의 수치는 **동일 시드인 중앙집중 RNG를 기준**으로 하므로 독립난수 IRN 대비 감소율로 재표기하지 않는다. 이 연구는 preprint로 확인되었으며 심사 통과된 최종 저널 버전은 이번 조사에서 not found. 해당 버전의 제목에 포함된 “noise-free”는 동기화 불일치로 인한 잡음을 제거한다는 제한된 의미로 이해해야 하며 정책 효과의 세계별 변동, 모든 확률적 잡음 또는 모든 출력에 대한 분산 감소 보장을 의미하지 않는다. 코드 및 제한 설명: https://github.com/starsimhub/crn_paper ; https://starsim.org/v4/user_guide/architecture_randomness.html .

### 3.3 '얼마나 살아남나'를 TAKT에서 정량화하는 방법

[제안/정의] $V_0$을 IRN 기준 차이 분산, $V_{\rm seed}$를 현재 전역 동일 시드, $V_{\rm src}$를 발생원별 CRN, $V_{\rm key}$를 의미 주소형 CRN 차이 분산으로 정한다. 같은 목표 주변분포를 확인하고 비교한다.

$$\mathrm{survival}_{\rm seed}=\frac{V_0-V_{\rm seed}}{V_0-V_{\rm key}},$$

$$\mathrm{residual}_{\rm seed}=\frac{V_{\rm seed}}{V_{\rm key}},\qquad \mathrm{gain}_{\rm key/seed}=\frac{V_{\rm seed}-V_{\rm key}}{V_{\rm seed}}.$$

첫 지표는 주소형의 IRN 대비 절감량 중 동일 시드가 얻은 몫이며 $V_0>V_{\rm key}$에서만 의미 있다. 음수나 1 초과도 가능하며 0~1로 잘라내지 않는다. 두 번째는 남은 분산의 배수로 $V_{\rm key}>0$일 때 정의한다. 마지막은 현재 방식에서 새 방식으로 변경하여 추가 제거한 분산 비율이다. 특히 VRR이 100% 가까울 때는 residual을 같이 해석한다. 식은 Glasserman & Yao의 항등식으로부터 이 보고서가 정의한 비교 지표이다. https://doi.org/10.1287/mnsc.38.6.884 .

시간에 따라 유지되는 효과는 각 정책의 누적 KPI $Y_\pi(t)$에 대해 $R(t)$, $\rho(t)$, $D(t)$를 동일한 시간 경계(예: H/4,H/2,3H/4,H)에서 평가한다. 시간 점들은 한 실행 내에서 종속되므로 독립 표본 수로 세지 않는다. 전체 기간의 원인·판별 효과를 하나의 상관으로 합치면 시나리오간 평균 차이로 상관이 커질 수 있으니 우선 층 내부 상관을 계산한다. 예시 근거: Klein et al., Fig. 1–3, https://arxiv.org/html/2409.02086v2 .

### 3.4 동기화 성공과 통계적 효율은 별개의 지표

[제안] 팔별 의미 주소 집합 $A_B,A_A$에 대해 $M=|A_B\cap A_A|$, $J=M/|A_B\cup A_A|$를 계산한다. 또한

$$q_{\rm equal}=\frac{\#\{a\in A_B\cap A_A:U_B(a)=U_A(a)\}}{M},$$

$$q_{\rm common}=\frac{2M}{|A_B|+|A_A|}.$$

주소 집합은 고유한 확률 사건/변량 키 기준이며 의도적 재조회는 중복 카운트하지 않는다. 실제로 대응해야 하는 외생 난수 집합을 별도 태그로 두고 그 부분의 주소 일치율·비트 일치율을 검사한다. 공통 대상이 0개이면 q_equal은 NA. 낮은 공통 커버리지는 정책이 다른 기회를 발생시킨 실제 차이일 수 있고, q_equal=1이라도 전체 KPI 상관은 낮을 수 있다. 높은 J를 맞추려고 의미 없는 사건을 강제로 생성하지 않는다. 이러한 계측 지표는 본 연구의 제안이며 발표된 산업 표준 임계치는 not found. 설계 근거: https://random123.com/papers/random123sc11.pdf ; https://arxiv.org/html/2409.02086v2 .

## 4. 배포 모집단, 독립 반복 단위, 공통 기준판 및 희귀 원인

### 4.1 독립 반복 단위

[확립/제안] 조건부 독립인 서로 다른 확률 세계 $r$이 짝 분석의 기본 단위이다. 한 세계에서 발생한 수천 건의 배송·작지·고장/틱은 네트워크와 정책을 공유하므로 독립이라고 가정하지 않는다. 예를 들어 15개의 독립 짝에 각 100건의 이벤트가 있더라도 실행 전체 KPI에 대한 기본 짝 수는 15이지 1,500이 아니다. 이는 가상 계산 예시다. 서로 다른 원인 주입 사례가 동일 초기 시드/스냅샷에서 파생되면 그 공통 원천을 클러스터 ID로 기록한다. NIST paired observations, https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; 반복 스트림 근거: https://doi.org/10.1287/opre.50.6.1073.358 .

동일 층에서 $n_s$개의 독립 짝 차이로

$$\bar D_s=\frac{1}{n_s}\sum_{r=1}^{n_s}D_{sr},\quad
s_{D,s}^2=\frac{1}{n_s-1}\sum_r(D_{sr}-\bar D_s)^2,$$

$$SE_s=\frac{s_{D,s}}{\sqrt{n_s}},\quad
CI_{1-\alpha}=\bar D_s\pm t_{1-\alpha/2,n_s-1}SE_s.$$

$t$는 Student t 분위수, $\alpha$는 사전 유의수준, $n_s$는 독립 짝 수. 정확한 t 구간은 정규 차이·독립 가정에 의존하고 충분한 반복이 있는 경우 근사 적용할 수 있다. 비대칭·희귀 극단값이 큰 비용은 짝/클러스터 bootstrap과 함께 확인한다. 0을 포함한다고 두 정책의 동등성이 입증된 것은 아니다. NIST 공식 짝 분석: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm .

비율 KPI는 두 대상이 다르다. 실행별 정시율의 평균 차이는 평균적인 실행에 대한 효과이고, 모든 작지를 합쳐 분모를 가중한 정시율은 평균 작지에 대한 효과이다. 후자를 목표로 할 때에도 짝 전체 원시 분자/분모를 보관하여 클러스터 단위 bootstrap에서 비율을 다시 계산한다. 분모 0·누락 규칙을 기록하고 임의로 불리한 짝을 제외하지 않는다. 이는 평가 정의에 따른 수학적 구분 및 구현 제안이다.

### 4.2 공통 기준판 재사용

[확립/직접 도출] 여러 후보 $A_i$와 같은 기준판 B의 비용 개선을 $D_i=B-A_i$로 계산하면

$$\operatorname{Cov}(D_i,D_j)=\operatorname{Var}(B)-\operatorname{Cov}(B,A_j)-\operatorname{Cov}(A_i,B)+\operatorname{Cov}(A_i,A_j).$$

후보들이 독립이라고 가정한 특별한 경우에도 공통 B 때문에 차이 추정치는 상관될 수 있다. 여러 후보를 같은 시드 블록에서 실행한 경우는 해당 블록의 전체 후보 벡터를 함께 재표본화한다. 후보끼리 직접 비교할 때 $D_i-D_j=A_j-A_i$를 사용하므로 B가 대수적으로 소거된다. 공통 비교군의 다중 비교에 대한 고전적 출처: Dunnett (1955), Journal of the American Statistical Association 50(272), 1096–1121, https://doi.org/10.1080/01621459.1955.10501294 . 전통 Dunnett 검정의 독립 집단 등 가정을 CRN 반복 블록에 자동 적용하지 않는다. [제안] 블록 차이의 신뢰구간에 Bonferroni/Holm 또는 동시 bootstrap을 사전 정의하여 가족단위 오류를 관리한다. 위 공분산 식은 분산 항등식의 직접 확장: https://doi.org/10.1287/mnsc.38.6.884 .

봉인 기준판의 정확한 재사용 조건: model version, board config, 초기 상태, 시드/RNG 알고리즘, 난수 주소 스키마, KPI 장부, horizon이 모두 호환되어야 한다. 시드만 같고 RNG 구조가 달라진다면 기존 기준판은 새 후보의 keyed CRN 기준판이 아니다. RNG별로 기준 정책을 다시 실행하여 동일한 팔 내 계약을 유지한다. 이전 기준판을 여러 논문에 재사용하더라도 독립 반복 수가 증가하는 것은 아니다.

### 4.3 희귀 고장 원인 과표집과 층별 가중

[확립/직접 도출] 사전에 정한 서로 배타적인 층 $h$별로 독립 시드 짝을 뽑고 목표 배포 비중 $p_h$가 고정되어 있다면

$$\hat\Delta=\sum_h p_h\bar D_h,\quad
\widehat{\operatorname{Var}}(\hat\Delta)=\sum_h p_h^2s_{D,h}^2/n_h.$$

여기서 $h$는 시나리오/외생 고장 종류 층, $n_h$ 독립 짝 수이다. 유한 모집단에서의 비복원 추출이 아니라 조건부 독립 시뮬레이션 반복을 가정해 유한모집단 보정은 하지 않는다. 층 간 동일 시드/외생 세계를 재사용하여 종속되면 층별 평균의 공분산항 $2\sum_{h<k}p_hp_k\operatorname{Cov}(\bar D_h,\bar D_k)$를 추가하거나 전체 클러스터를 함께 bootstrap한다. 출처: Penn State STAT 506 stratified sampling, https://online.stat.psu.edu/stat506/Lesson06 ; CRN과 층화를 함께 다룬 L'Ecuyer & Buist (2006) §4, https://www.informs-sim.org/wsc06papers/075.pdf .

예시(직접 계산, 실측 아님): 일상 운영 95%, 희귀 원인 5%, 각 층 개선 2와 20 비용단위라면 배포 평균 개선은 $0.95\times2+0.05\times20=2.9$이고, 두 층을 같은 수로 과표집한 단순 평균은 11이다. 둘을 같은 개선이라고 발표하면 안 된다.

원인이 정책 때문에 실제 발생하거나 예방되는 경우 실현된 고장 종류에 조건을 걸어 모집단을 바꾸지 않는다. 고장 없는 세계 또는 외생 고장 기회와 실제 발생을 분리하며, 자연 발생 평가와 강제 주입 조건부 스트레스 평가를 별개 표로 제시한다. $p_h$가 알려지지 않은 경우 실제 배포 평균은 **not found**; 가정한 균등/대안 가중치의 민감도 결과와 층별 개선만 표시한다. 고장 유형별 표본 분포가 실제 운영 분포라는 외부 증거는 not found.

### 4.4 지식베이스에 저장할 평가 카드

[제안] 각 개선 주장마다 다음 필드를 보관한다. 근거가 되는 실험 후처리 설계: https://doi.org/10.1287/ijoc.2023.1273 ; 짝 분석: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; 층화: https://online.stat.psu.edu/stat506/Lesson06 .

| 필드 | 저장할 내용 |
|---|---|
| estimand_id | 차이의 부호, KPI, 단위, 분모, 평균/비율, 기간 |
| population_id | 대상 판·부하·고장 분포, p_h의 출처/버전, 모르는 가중치 |
| independent_unit | world/seed/initialSnapshot/cluster ID, n_h, 공통 baseline ID |
| arms | 기준판 해시, 후보판 해시, 모델·정책·장부 버전 |
| coupling | IRN/seed-only/source/entity/event-keyed, RNG 버전, 의미 주소 schema, 공유·독립 도메인 목록 |
| sampling | 개발/검증 분리, 층화/과표집, 실패/누락 처리, 중단규칙 |
| results | 각 팔 평균과 SD, 공분산·상관, 짝 차이 및 CI, VRR/VRF 및 CI, 계산 시간, 안전 제약 |
| diagnostics | 공통 난수 주소 일치율, 미매칭 사유, 충돌, 주변분포 시험, replay hash |
| provenance | 계획서/실행 로그/결과 원장 URL 또는 내부 해시, 코드 commit, 데이터 접근 조건 |
| verdict | 채택/기각/불확실, 판정자와 사전 계약, 외삽 제한 |

## 5. (d) 공개 데이터, 코드와 벤치마크

[관행/공개 자료 확인] 아래는 공개 연구·공식 코드의 접근 조건이다. 코드 라이선스와 논문/외부 입력 데이터의 재배포 권한은 별개이다. 실제 실행은 이번 조사에서 하지 않았다.

| 자원 | 범위 및 사용할 기능 | 접근 조건/제약 | URL |
|---|---|---|---|
| Random123, D. E. Shaw Research | Philox/Threefry C/C++/CUDA 헤더, 테스트. 의미 주소형 RNG의 구현 참조, bit-level known-answer test | BSD 3-clause 형태의 허용적 라이선스(저작권·고지 보존, 무단 보증 금지). 보안용 RNG가 아님 | https://github.com/DEShawResearch/random123 ; https://github.com/DEShawResearch/random123/blob/main/LICENSE ; https://random123.com/ |
| MRG32k3a/RngStreams, L'Ecuyer et al. (2002) | 독립 스트림·서브스트림, 재현 가능한 반복 | 논문 및 보충자료로 C/C++/Java 구현. 원 논문의 공개 원고 접근 가능; 해당 옛 코드 배포물의 정확한 라이선스는 not found | https://doi.org/10.1287/opre.50.6.1073.358 ; https://www.iro.umontreal.ca/~lecuyer/myftp/streams00/opres-streams-2002.pdf |
| SimOpt, Eckman et al. (2023), INFORMS Journal on Computing 35(2), 495–508 | 독립·CRN 사후평가, MRG32k3a, solver 비교, bootstrap; M/M/1 예제 | GitHub MIT 라이선스, 논문 artifact도 제공. 현재 저장소와 논문 재현 버전을 구분 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt ; https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 |
| SimOpt M/M/1 | 기본 도착률 1.5, 서비스율 3.0, warmup 50, 수집 고객 200; 대기시간/체류시간/대기 비율 | 공개 모델 명세, 모형 시간단위 일관화 필요; 제조 실측 데이터가 아님 | https://simopt.readthedocs.io/en/stable/models/mm1queue.html |
| Starsim | 결정별·개체 슬롯·시간별 RNG 접근의 구현 예, 동적 개체/네트워크 | 공개 MIT, 최신 버전과 논문 v1.0.1을 혼용하지 않음 | https://github.com/starsimhub/starsim ; https://docs.starsim.org/user_guide/advanced_random.html ; https://starsim.org/v4/user_guide/architecture_randomness.html |
| Klein et al. CRN paper reproduction | PPH/SIR/VMMC의 run_PPH.py, run_SIR.py, run_VMMC.py, pairwise_bias.py, net_perf.py, data 디렉터리 | MIT 공개 코드, as-is. 외부 인구 데이터 등 개별 데이터 권한은 별도 확인; 논문 그림 재생성 목적 | https://github.com/starsimhub/crn_paper ; https://arxiv.org/html/2409.02086v2 |
| ns-3 / OMNeT++ 공식 매뉴얼 | RNG 분리 및 stream 관리 사례 | 매뉴얼 공개. 본 보고서에서는 소프트웨어 배포 라이선스의 해당 버전별 정확한 조건 not found; 직접 복사 전에 별도 확인 | https://gitlab.com/nsnam/ns-3-dev/-/blob/3f03c91a77ad98d7480670459fc80b647c8f5045/doc/manual/source/random-variables.rst ; https://doc.omnetpp.org/manual/ch-sim-lib |
| L'Ecuyer & Buist 콜센터 | Table 4: 직접적인 동기화 비교 수치 및 절차 | 학회 원문 공개 열람. 논문 실행의 원시 일별 paired CSV 및 정확한 artifact URL/배포 라이선스 not found | https://www.informs-sim.org/wsc06papers/075.pdf |
| 제조·물류 동기화 벤치마크 | 실제 자동차 inbound/공장 사건로그와 정책별 난수 주소/짝별 비용 데이터 | 공개 라이선스로 동일 과제를 직접 재현할 원시자료 not found | 가까운 제조 DES 문헌: https://arxiv.org/pdf/1305.7424 |

[제안] 도입 우선순위는 (1) Random123로 stateless 핵심을 검증, (2) SimOpt로 CRN 실험 및 반복 관리의 설계 비교, (3) Starsim 논문 재현 스크립트에서 개체 생성·삭제와 상호작용 사례 추출, (4) 실제 TAKT synthetic fault/transport trace에서 별도 비교이다. TypeScript용 공식 Random123 참조 구현 또는 TAKT에 바로 삽입 가능한 동일 semantics의 유지보수된 공식 라이브러리는 이번 조사에서 not found. JS Number 비트연산의 암묵적 폭에 맡기지 말고 BigInt/명시적 uint32 연산 혹은 검증된 WASM을 사용해 참조 벡터와 일치시키는 것을 제안한다(구현 방식은 미결정).

## 6. (e) TAKT용 재현 시험

### 6.1 시험 목적과 비교군

[제안] 목적은 '신규 배차/정비 정책이 더 낫다'와 '새 난수 결합이 그 차이를 더 정밀하게 측정한다'를 분리하는 것이다. 다음 팔을 동결해 같은 기준 정책 및 후보 정책의 비교를 각각 시행한다.

| RNG 설계 | 기준 B/후보 A | 실험 목적 |
|---|---|---|
| M0 IRN | 서로 독립 난수 세계, 같은 조건부 분포 | 분산 기준 |
| M1 seed-only | 현재 RNG, 같은 시드 | 기존 방법의 분산 유지 효과 |
| M2 source-stream | 발생원별 스트림, 같은 반복 서브스트림 | 발생원간 미동기화 제거 |
| M3 entity-source | 개체×발생원별 스트림/사전 배정 | 개체 순서 및 건수 변화의 영향 감소 |
| M4 semantic-keyed | 안정적 사건 주소 + Philox 등, 역변환/전용 subdraw | 호출 순서 독립, 상태 변경/새 사건 처리 |

M0도 M4와 같은 PRNG/변환을 사용하되 팔 네임스페이스만 다르게 한 버전(M0-keyed)을 추가하여 결합 효과와 RNG 구현 변경 효과를 분리한다. M1은 현재 알고리즘을 그대로 둔 역사적 비교군이므로 주변분포와 코드 변경 차이를 별도 기록한다. M0와 M4의 한 짝당 실행 횟수는 동일하게 2회로 한다. M1~M3와 M4는 동일 세계 ID를 사용하더라도 알고리즘이 다른 경우 동일 비트 세계로 해석하지 않는다. 출처/설계 근거: https://www.informs-sim.org/wsc06papers/075.pdf ; https://www.informs-sim.org/wsc21papers/110.pdf ; https://doi.org/10.1287/ijoc.2023.1273 .

### 6.2 데이터 분리와 사전등록

[제안] 다음 숫자와 판 선정은 프로젝트 소유자가 명시하지 않아 본 보고서가 재현 가능한 시작 계약으로 제안한 값이다. 현재 판별 표본 수·실행시간으로 조정할 수 있지만 검증 결과를 열기 전에 동결한다.

| 구분 | 판/사례 | 시드/세계 | 사용 목적 |
|---|---|---|---|
| 단위 테스트 | 작은 synthetic 큐/작지/고장 | 고정 test vectors | 정확한 재현 및 주소 불변성 |
| 개발/파일럿 | EU-LEIPZIG, 기본 수요 및 작은/큰 정책 변형 | pilot 100개 독립 짝/층 (제안) | 주소 명세 작성, 분산 및 비용 추정 |
| 내부 확인 | EU-LEIPZIG, 동일 분포의 새로운 세계 | holdout-L 200개 독립 짝/층 (제안) | 시드 외삽 확인 |
| 외부 판 검증 | US-SPARTANBURG 해당 판(실제 내부 ID를 확인 후 동결), 또는 미사용 공장 판 | holdout-S 200개 독립 짝/층 (제안) | 새 네트워크/혼잡/순서 변화 |
| 고장 홀드아웃 | AMS의 미사용 원인·스냅샷 집합(예: 소비품 수명, 사람/사고/차량; 미사용 여부 확인 필요) | 원인 층별 별도 pilot/holdout 세계 | 희귀 사건의 가중·고장 개입 피드백 |

물류 기준 B는 현재 켜져 있는 정책(빈 복귀 포함 여부를 실제 버전으로 봉인), 후보 A는 빈 복귀 강제를 제거하는 변형을 우선 제안한다. 내부 brief에는 15짝의 잠정 결과와 글로벌 결합 변경의 초기 분기 현상이 있지만 기존 15짝을 검증에 재사용하지 않는다. 추가 작은 변형은 동일 정책의 배차 순위 계수에 미세 변화를 주는 방식으로 정의하며 수치는 파일럿 전 고정한다. 공장 B는 실제 사용 중 AMS 추천·제어, A는 미리 정한 대안(고장 원인 정답으로 유지보수하는 oracle은 별도의 sanity arm). 고장 정답은 정책에 노출하지 않는다. 위 판/사례는 내부 제공 파일에서 제안한 맥락이며 공개 URL not found. 최적화와 후검증 분리의 근거: https://doi.org/10.1287/ijoc.2023.1273 .

시드 세계 생성 제안: master entropy/seed manifest를 해시와 함께 고정, rng namespace에 pilot/holdout/scenario/replicate를 지정하고 서로 겹치지 않는 서브스트림 또는 검증된 독립 키를 할당한다. 예를 들어 파일럿 r=0..99, holdout r=0..199를 쓰더라도 split 이름이 다르면 별도 키를 사용한다. 단순히 임의 숫자 범위가 겹치지 않는다고 RNG 스트림의 독립이 수학적으로 보장되는 것은 아니다. 시드 값·키·반복의 매핑 알고리즘을 저장한다. 근거: https://doi.org/10.1287/opre.50.6.1073.358 ; https://www.informs-sim.org/wsc21papers/110.pdf .

### 6.3 단위·통합 시험: 난수 정렬과 모델 정확성

[제안] 먼저 동기화가 잘못된 모형을 더 정밀하게 평가하는 일을 막는다.

| Test ID | 시험 | 반드시 기대하는 결과 |
|---|---|---|
| T01 replay | 정책 B 동일 seed/key를 2회 실행, 실행 순서/worker 배치를 변경 | 사건·KPI·난수 로그 hash가 동일(병렬 부동소수점 차이는 별도 사전 허용오차) |
| T02 permutation | 세 작지 A/B/C의 이벤트 처리 순서 변경, B 사건 생략 | M4에서 공통 A/C 의미 주소의 raw bits 완전 동일; M1은 의도한 실패를 재현 |
| T03 rejection isolation | 특정 이벤트에서 거절 샘플의 반복 횟수 변화 | 다음 독립 사건의 주소/비트 불변 |
| T04 dynamic entity | 중간에 생성·취소·분할되는 작지, 설비 교체, 트럭 추가 | 외생 공통 객체의 주소 불변, 새 개체 ID 충돌 없음 |
| T05 interaction | 트럭-도크/설비-작지/개체쌍 순서 역전 | 방향성 또는 대칭성이 명세대로 유지 |
| T06 distribution | 독립 M0-keyed와 CRN M4의 각 팔 주변분포 검사 | 비용·정시율 및 기초 난수/분포의 사전 동등성 허용구간 만족, 충돌 없음 |
| T07 resume | 중간 snapshot 저장/복구, 분기 후 계속 실행 | 동일 정책이면 복구 전후 경로·난수 결과 동일 |
| T08 nonanticipation | 정책 API에서 평가 RNG·미래 외생 목록·주입 원인 접근 시도 | 접근 거부; planning RNG 호출 수 변화가 실제 RNG 비트에 무영향 |
| T09 identical arms | B 대 B를 M4로 비교 | 모든 짝 $D=0$; 다르면 결합/상태/정책의 비결정성 원인 조사 |
| T10 counterexample | $X=U,Z=1-U$ | M4이어도 분산이 IRN보다 증가하는 사례 재현; 채택판정이 음의 이득을 표시 |

T06에서는 평균 차이가 유의하지 않다는 이유만으로 분포를 동일하다고 하지 않는다. 우선 이론상 정확한 주변분포와 raw RNG reference vectors를 검증한 후 실험적 진단을 한다. 예시 수용 허용범위는 현업이 정해야 하므로 파일럿 전에 절대 오차/동등성 마진을 계약한다. 출처/설계 근거: https://random123.com/papers/random123sc11.pdf ; https://github.com/DEShawResearch/random123 ; https://doi.org/10.1287/mnsc.38.6.884 .

### 6.4 실행 가능한 소형 재현 벤치마크 명세

[제안] 아래 Python 의사실행 코드는 M1과 M4의 의미 주소 차이를 확인하고 고의적인 음의 상관을 검사할 수 있는 독립 synthetic fixture이다. NumPy Philox를 event별 SeedSequence 초기화에 사용하여 독립적인 주소 조회를 시연한다. 생산용 Random123의 동일 카운터 비트 구현을 재현하는 코드가 아니고 속도 비교에도 부적합하다. Python·NumPy 버전과 raw vector를 고정한 뒤 실행한다. NumPy 구현과 키/카운터 방식의 근거: https://numpy.org/doc/stable/reference/random/bit_generators/philox.html ; https://random123.com/papers/random123sc11.pdf . 이번 보고서에서 코드는 미실행이다.

~~~python
import hashlib
import json
import math
import numpy as np

# 고정 숫자 ID를 의미 ID로 사용; Python hash() 사용 금지.
def words(*parts):
    # 실제 운영에서는 정규 직렬화/스키마 및 키 충돌 검사 필요.
    raw = json.dumps(parts, ensure_ascii=False,
                     separators=(",", ":")).encode("utf-8")
    b = hashlib.sha256(raw).digest()
    return [int.from_bytes(b[i:i+4], "little") for i in range(0, 32, 4)]

def keyed_u(rep, domain, entity, opportunity=0, subdraw=0, arm="shared"):
    seed = np.random.SeedSequence(words(
        "q115-fixture-v1", rep, domain, entity,
        opportunity, subdraw, arm))
    raw = int(np.random.Philox(seed).random_raw())
    # 상위 52비트로 열린 구간의 중점 균등값
    return ((raw >> 12) + 0.5) / (2**52)

def draw_sequence(rep, ids):
    rng = np.random.Generator(np.random.Philox(rep))
    return {e: float(rng.random()) for e in ids}

b = [101, 102, 103]
a = [103, 101]              # 순서 역전 + 중간 사건 삭제
u_b = draw_sequence(123, b)
u_a = draw_sequence(123, a)
assert u_b[103] != u_a[103]  # 의도된 seed-only misalignment
k_b = {e: keyed_u(123, "service", e) for e in b}
k_a = {e: keyed_u(123, "service", e) for e in a}
assert all(k_b[e] == k_a[e] for e in a)
assert keyed_u(123, "repair", 101) != k_b[101]

def one(rep, mode):
    # 작은 수요/작업 후보 3개, 정책 A에서는 한 사건을 생략하고
    # 103을 앞당긴다. 결과는 가상의 처리시간 합(시간 단위).
    def value(ids, arm):
        if mode == "key":
            u = {e: keyed_u(rep, "service", e) for e in ids}
        elif mode == "irn":
            u = {e: keyed_u(rep, "service", e, arm=arm) for e in ids}
        elif mode == "seed":
            u = draw_sequence(rep, ids)
        else:
            raise ValueError(mode)
        return sum(-math.log1p(-u[e]) for e in ids)
    return value(b, "B"), value(a, "A")

def stats(xy):
    x, y = np.asarray(xy).T
    d = x-y
    return {
        "mean_difference": float(d.mean()),
        "var_difference": float(d.var(ddof=1)),
        "var_baseline": float(x.var(ddof=1)),
        "var_candidate": float(y.var(ddof=1)),
        "cov": float(np.cov(x, y, ddof=1)[0,1]),
        "rho": float(np.corrcoef(x, y)[0,1]),
    }

# fixture: 1000 独立 worlds as a demonstration, not a power calculation.
out = {m: stats([one(r, m) for r in range(1000)])
       for m in ("irn", "seed", "key")}
v0 = out["irn"]["var_difference"]
for m in out:
    v = out[m]["var_difference"]
    out[m]["R"] = v / v0
    out[m]["VRR"] = 1 - v / v0
    out[m]["VRF"] = v0 / v if v > 0 else None
print(json.dumps(out, indent=2))
~~~

소형 시험의 중요한 반전: 위 toy KPI는 처리시간의 단순 합이므로 순서가 무의미하다. 순차 시드 방식도 B의 처음 두 난수를 A가 사용하여 이 특정 합의 차이 분산을 keyed와 비슷하게 만들 수 있다. 따라서 **주소 동기화 검증과 분산의 개선을 독립적으로 검사**한다. 정책별 기대 처리시간 합은 3과 2, 개선 기대값은 1이다(각 지수 평균 1인 설정). 의미 주소형에서는 공통 두 작업이 정확히 소거되어 차이는 삭제된 작업의 지수 변량 하나이므로 차이 분산은 1이고 IRN 차이 분산은 5, 이론 VRR 80%, VRF 5이다. 이 수치는 코드 실행 결과가 아니라 독립 지수변량의 분산 합에서 직접 도출했다. 시험에 개체별 다른 계수, 대기열, 우선순위, 임계치 또는 마감 위반을 추가하면 의미 매칭의 효과가 달라지므로 별도 시험한다. 수학 근거: https://doi.org/10.1287/mnsc.38.6.884 ; 역변환 근거 https://www.informs-sim.org/wsc21papers/110.pdf .

### 6.5 전체 엔진의 계측 및 통계 재현

[제안] 시험 manifest 및 로그의 최소 열은 다음과 같다.

~~~text
experimentId, split, scenarioId, scenarioWeight, faultStratum,
worldId, independentClusterId, rngMode, rngVersion, rngSchema,
baselineRunId, arm, policyCommit, engineCommit, configHash,
initialStateHash, ledgerVersion, H, tickSeconds,
eventTime, eventType, source, stableEntityId, opportunityId,
subdrawId, keyDigest, rawBitsHex, sharedFlag, transformVersion,
decisionId, observedStateHash, action, kpiCost, dueCount,
onTimeCount, faultOpportunityCount, resolvedCount, wallSeconds,
terminalStatus, failureReason
~~~

전수 raw 로그가 부담되면 단위/파일럿에서 전수, 검증에서 고정 샘플링 규칙 + 공통 도메인 rolling digest를 사용한다. 샘플링이 누락률을 감추지 않게 모집단 분모를 보관한다. 월등한 정밀도라는 주장에 필요한 원시 파일은 seed/cluster 단위 결과 테이블과 전체 paired metrics, strata manifest, runtime, 비트 정렬 진단이다.

[제안] 통계 산출 순서:

1. 무효 실행·안전 위반을 사전 규칙대로 판정. 시스템 불안정이 정책 성과이면 누락이 아니라 실패/비용에 반영. 모든 팔에 공통으로 제외할 사유(예: 실행기 장애)를 별도 기록한다.
2. 각 층·RNG 모드에 대해 B/A 평균, 분산, covariance, rho, D 평균·표준편차·CI, IRN 대비 VRR/VRF를 산출한다.
3. 동일 $n$과 동일 KPI에 대한 표본 분산 추정량을 사용한다. CRN 팔 자체에서 $\hat V_0=s_B^2+s_A^2$를 계산하는 진단도 가능하지만 별도 IRN 팔의 실제 차이 분산과 비교하여 주변분포 변경을 확인한다.
4. Bootstrap은 세계/클러스터 벡터를 재표본화한다. 예시 사전규칙: 10,000번 반복(제안), 별도의 bootstrap 시드, 층 내 재표본, 공통 기준판 및 후보 전체를 같이 재추출. 서로 독립인 RNG 모드 자료는 각각 독립 재표본; 공통 시드 블록을 의도적으로 재사용했으면 모드까지 함께 재추출한다. 각 반복에서 분산비·상대비용·층화 평균을 다시 계산한다. 분모가 0이면 NA 처리 및 빈도 보고. percentile 95% 구간을 탐색적 근사로 사용하고 작은 n/극단값에서 불안정하면 추가 반복 또는 대체 분석 계획을 사용한다.
5. 계산 효율을 함께 비교. $c_m$은 해당 RNG 방법의 평균 짝당 wall time [초], $\mathrm{Eff}_{m}=(V_0c_0)/(V_mc_m)$를 정의한다. 1보다 크면 같은 계산시간에서 해당 비교의 분산이 줄어든다는 큰 표본 근사. 예: VRF=2지만 비용이 3배면 Eff=2/3. 파생 지표는 $\operatorname{Var}(\bar D)=V/n$, $n\approx\mathrm{budget}/c$에서 도출한다.

짝 통계 근거 https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; CRN 이론 https://doi.org/10.1287/mnsc.38.6.884 ; bootstrap/실험 평가 참고 https://doi.org/10.1287/ijoc.2023.1273 .

파일럿의 $s_D$로 필요한 짝 수를 계획한다. 목표 95% 반폭 $w$이면 정규 근사에서 $n\gtrsim(1.96s_D/w)^2$이며 $w$와 $s_D$는 같은 KPI 단위이다. 실제 작은 n에서는 t 분위수로 반복 계산한다. 이는 t 신뢰구간의 직접 변형이고, 제안한 100/200 짝은 검정력이 보장되는 표준값이 아니다. 여러 층과 안전 제약의 목표 오차를 사전 결정한다. 결과를 보고 반복 수를 무제한 늘려 유의한 결과만 선택하지 않는다. 신뢰구간 공식: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm .

### 6.6 사전 채택 기준 및 반증 조건

[제안] 엔진의 물리적 정확성·정책 개선·통계 효율을 서로 다른 판정으로 저장한다. 다음 문턱은 이번 보고서의 잠정 제안이며 외부 표준에서 요구한 수치가 아니다.

| 판정 항목 | 채택/통과 | 기각/무효화 조건 |
|---|---|---|
| 정렬 정확성 | T01~T05, T07~T09 통과, 공유되어야 하는 주소의 raw bits 불일치 0, 의도하지 않은 키 충돌 0 | 공통 의미 주소 불일치 1건 이상, replay 불일치, 미래 정보 누출, 독립 변량의 키 재사용 |
| 주변분포 보존 | 기준/후보 각각의 목표 분포를 이론·단위 테스트 및 사전 동등성 마진 내에서 확인 | RNG 변경 때문에 주변분포·의존 구조·정책의 정보집합이 변함. 분산 감소가 있어도 무효 |
| paired variance 효과 | holdout의 주 KPI에서 M4의 VRF>1, 95% CI 하한>1 | VRF CI 상한<1이면 해당 층의 분산 감소 주장은 반증. CI가 1 포함이면 미확정 |
| 현재 방식 대비 추가 이득 | holdout 주 KPI에서 $V_{\rm seed}/V_{\rm key}$ 하한>1 | 같거나 나쁘면 keyed 방식의 추가 정밀도 주장은 채택하지 않음; 정확한 동기화의 디버깅 가치는 별도 |
| 계산비용 | Eff의 신뢰구간 하한>1 또는 사전에 정한 재현성 가치로 채택 | Eff<1이면 같은 시간 예산에서 분산 감소 수단이라는 이유만으로 채택하지 않음 |
| 배포 정책 개선 | 별도 비용 개선 하한, 정시율/해결률 비열등 마진, 안전/법적 제약 및 미완료 처리 계약 충족 | 분산이 줄었다는 이유로 정책 개선을 선언하지 않음; 제약 위반 또는 개선 미확정시 기존 정책 유지 |
| 외부 홀드아웃 | 독립 세계 및 미사용 판/고장 층에서도 사전 정의한 결과 충족 | 개발 판에서만 개선되고 외부 판에서 사라지면 해당 범위 외삽 금지 |

정책 효과에 대해 하나의 부호가 있는 비용 개선 하한 및 정시율 비열등 상한/하한의 실제 수치는 기존 판정 계약을 사용하거나 담당자가 확정하도록 남겨둔다. 현재 사용자 요청에서 그 수치가 주어지지 않았으므로 **not found**. 모든 시드에서 경제적 손실이 없어야 하는 등의 프로젝트 요구가 있으면 평균 CI와 별개의 계약으로 판정한다. 공유 baseline 후보군 다중 비교에서는 동시 불확실성을 관리한다. 문헌의 범용 보장 한계 및 반례: https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1287/mnsc.25.7.649 .

### 6.7 결과표 템플릿 (미실행)

| split/층 | RNG | n 독립 짝 | mean B/A | mean D [CI] | s_D² | rho | VRF [CI] | Eff | 정렬 불일치 | 판정 |
|---|---|---:|---|---|---|---|---|---|---|---|
| pilot/Leipzig | M0–M4 | 계획 100 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |
| holdout-L | M0–M4 | 계획 200 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |
| holdout-S | M0–M4 | 계획 200 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |
| holdout fault | M0–M4 | 층별 사전 확정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | 미측정 | pending |

실제 성과 숫자를 문헌의 수치로 채우지 않는다. 주변분포·출력 분산·짝 차이 분산·SE·runtime을 별도로 기록해야 한다. 근거: https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1287/ijoc.2023.1273 .

## 7. 확립된 사실, 관행, 논쟁, 미발견 항목 요약

| 구분 | 내용 | 근거 |
|---|---|---|
| 확립 | 결합의 주변분포가 동일하면 평균 차이는 같고 공분산이 분산을 결정 | https://doi.org/10.1287/mnsc.38.6.884 |
| 확립 | 역 CDF로 동일 U를 공유하면 일변량의 분위수가 대응됨. 일반 네트워크 출력 최적성은 조건부 | https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf |
| 관행 | 발생원별 스트림, 반복 서브스트림, 개체별 잠재변량, 고정 의미 키 | https://doi.org/10.1287/opre.50.6.1073.358 ; https://www.informs-sim.org/wsc06papers/075.pdf ; https://random123.com/papers/random123sc11.pdf |
| 실증 | 콜센터의 동기화 비교 Table 4; 치료 미시 모형의 부분/완전 CRN 큰 차이 | https://www.informs-sim.org/wsc06papers/075.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3725537/ |
| 조건부 | 강한 개입·긴 기간·복잡한 정책 순서 변화에서 이득의 유지가 감소할 수 있음 | https://arxiv.org/html/2409.02086v2 |
| 반례 | CRN의 음의 상관으로 분산 증가 가능, 모든 발생원 공유가 항상 최적이 아님 | https://doi.org/10.1287/mnsc.25.7.649 |
| 논쟁/미확정 | 동적 ABM에서 'noise-free' 일반화; peer-reviewed 확정 판본 not found | https://arxiv.org/html/2409.02086v2 ; https://starsim.org/v4/user_guide/architecture_randomness.html |
| not found | 모든 DES 및 공장 물류에 통하는 단일 분산 감소율, 공통 주소 CRN의 무조건적 최적성, TAKT의 현행 RNG 주소 로그와 원시 paired variance | 이번 조사에서 미발견. 외삽 금지 |
| not found | 실제 공장별·고장별 배포 모집단 가중치, TAKT의 CRN 효과와 계산비용, 실제 홀드아웃 결과 | 내부 기록 또는 향후 실험 필요 |

## 8. 원 논문·권위 자료 목록 및 조사 한계

- Glasserman, Paul; Yao, David D. (1992). Some Guidelines and Guarantees for Common Random Numbers. Management Science 38(6):884–908. https://doi.org/10.1287/mnsc.38.6.884 . 공개 본문 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .
- Wright, R. D.; Ramsay, T. E. Jr. (1979). On the Effectiveness of Common Random Numbers. Management Science 25(7):649–656. https://doi.org/10.1287/mnsc.25.7.649 . 확인 범위는 발행자 초록이며 정량 표 not found.
- L'Ecuyer, Pierre; Simard, Richard; Chen, E. Jack; Kelton, W. David (2002). An Object-Oriented Random-Number Package with Many Long Streams and Substreams. Operations Research 50(6):1073–1075. https://doi.org/10.1287/opre.50.6.1073.358 ; https://www.iro.umontreal.ca/~lecuyer/myftp/streams00/opres-streams-2002.pdf .
- L'Ecuyer, Pierre; Buist, Eric (2006). Variance Reduction in the Simulation of Call Centers. Proceedings of the Winter Simulation Conference. https://www.informs-sim.org/wsc06papers/075.pdf . 특히 §4, Table 4, Proposition 1을 확인.
- L'Ecuyer, Pierre; Nadeau-Chamard, Olivier; Chen, Yi-Fan; Lebar, Justin (2021). Multiple Streams with Recurrence-Based, Counter-Based, and Splittable Random Number Generators. Proceedings of the Winter Simulation Conference. https://www.informs-sim.org/wsc21papers/110.pdf .
- Salmon, John K.; Moraes, Mark A.; Dror, Ron O.; Shaw, David E. (2011). Parallel Random Numbers: As Easy as 1, 2, 3. SC11, ACM. https://doi.org/10.1145/2063384.2063405 ; https://random123.com/papers/random123sc11.pdf .
- Stout, Natasha K.; Goldie, Sue J. (2008). Keeping the Noise Down: Common Random Numbers for Disease Simulation Modeling. Health Care Management Science 11(4):399–406. https://doi.org/10.1007/s10729-008-9067-6 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2761656/ . PMC 직접 열기 시 일부 접근 확인 화면이 있었으나 검색으로 반환된 원문 텍스트와 PubMed 기록을 확인.
- Murphy, Daniel R.; Klein, Robert W.; Smolen, Lee J.; Klein, Timothy M.; Roberts, Stephen D. (2013). Using Common Random Numbers in Health Care Cost-Effectiveness Simulation Modeling. Health Services Research 48(4):1508–1525. https://doi.org/10.1111/1475-6773.12044 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3725537/ .
- Klein, Daniel J.; Abeysuriya, Romesh G.; Stuart, Robyn M.; Kerr, Cliff C. (2024). Noise-free comparison of stochastic agent-based simulations using common random numbers. arXiv:2409.02086 v2, preprint. https://arxiv.org/html/2409.02086v2 ; https://arxiv.org/abs/2409.02086 ; https://github.com/starsimhub/crn_paper .
- Adewunmi, Adrian; Aickelin, Uwe (2012). Investigating the Effectiveness of Variance Reduction Techniques in Manufacturing, Call Center and Cross-Docking Discrete Event Simulation Models. Springer, Use Cases of Discrete Event Simulation, Ch. 1. https://doi.org/10.1007/978-3-642-28777-0_1 ; 2013 공개 원고 https://arxiv.org/abs/1305.7424 ; https://arxiv.org/pdf/1305.7424 .
- Eckman, David J.; Henderson, Shane G.; Shashaani, Sara (2023). SimOpt: A Testbed for Simulation-Optimization Experiments. INFORMS Journal on Computing 35(2):495–508. https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt .
- Dunnett, Charles W. (1955). A Multiple Comparison Procedure for Comparing Several Treatments with a Control. Journal of the American Statistical Association 50(272):1096–1121. https://doi.org/10.1080/01621459.1955.10501294 .
- NIST/SEMATECH e-Handbook of Statistical Methods, paired observations and confidence intervals. https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm .
- Penn State, STAT 506 Sampling Theory and Methods, Stratified Sampling. https://online.stat.psu.edu/stat506/Lesson06 .
- Lewis, P. A. W.; Shedler, G. S. (1979). Simulation of Nonhomogeneous Poisson Processes by Thinning. Naval Research Logistics Quarterly. https://doi.org/10.1002/nav.3800260304 . 추가 방법의 참고 식별자이며 이번 조사에서 본문 직접 열람 not found.

조사 한계: 전수 체계적 문헌고찰이나 메타분석이 아니다. 원 논문의 공개 본문/텍스트를 확인했으나 일부 PDF 페이지 렌더링 및 원문 사이트 접근은 실패하였다. 콜센터 Table 4는 원문 텍스트에서 확인했다. 일부 출처는 초록/저장소 문서의 범위에 한정했다. raw paired data와 TAKT 엔진의 현행 코드·실행 결과를 검증하지 않았고, 제안한 synthetic fixture도 이번 조사에서 실행하지 않았다. 테스트 판·시드 수·판정 문턱·주소 설계는 사용자가 확정한 값이 아니라 본 보고서에서 정한 재현 가능한 초안이다. 실제 도입 전에 내부 의사결정자가 이를 검토해야 한다.

## 9. 최종 권고 — 권고별 출처 매핑표

| ID | 권고 | 채택 근거/판정 | 근거 원문 URL |
|---|---|---|---|
| Q115-R01 | CRN을 동일 시드가 아니라 주변분포를 보존하는 의미 결합으로 정의 | 확립; 평균 보존과 공분산 항등식 | https://doi.org/10.1287/mnsc.38.6.884 |
| Q115-R02 | 발생원별 독립 스트림 및 반복별 독립 서브스트림 먼저 구축 | 관행; 기본 격리 및 반복 관리 | https://doi.org/10.1287/opre.50.6.1073.358 ; https://www.informs-sim.org/wsc21papers/110.pdf |
| Q115-R03 | 외생 작지/개체별 잠재변량을 사전 배정하고 불필요 시 미사용 | 조건부; 순서 변화에 유리, 모든 구조에서 최적은 아님 | https://www.informs-sim.org/wsc06papers/075.pdf ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2761656/ |
| Q115-R04 | 조건부 분포에 공통 U 및 역변환, 재시도는 사건 내부로 제한 | 확립+관행; 스케일 변화에서는 거절 샘플도 조건부 가능 | https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; https://www.informs-sim.org/wsc06papers/075.pdf |
| Q115-R05 | 순서 기반 event 번호를 버리고 안정적 개체·기회·변량의 의미 주소 사용 | 제안; counter-based 구현 근거 | https://random123.com/papers/random123sc11.pdf ; https://github.com/DEShawResearch/random123 |
| Q115-R06 | 신규 개체·쌍 상호작용·공통 환경장을 따로 설계하고 충돌/미매칭을 계측 | 조건부; 동적 ABM 참고, 독립성/분포 보존 시험 | https://arxiv.org/html/2409.02086v2 ; https://starsim.org/v4/user_guide/architecture_randomness.html |
| Q115-R07 | VRR/VRF/SE/잔여 분산비, 시간별 rho, raw-bit 정렬을 모두 보고 | 제안; 동일 시드 대비 및 IRN 대비 분모 명시 | https://www.informs-sim.org/wsc06papers/075.pdf ; https://doi.org/10.1287/mnsc.38.6.884 ; https://arxiv.org/html/2409.02086v2 |
| Q115-R08 | IRN·seed-only·발생원·개체·keyed 비교, M0-keyed 대조, 주변분포 테스트 | 제안; 무조건적 분산 감소 주장 반증 가능 | https://doi.org/10.1287/mnsc.25.7.649 ; https://www.informs-sim.org/wsc06papers/075.pdf |
| Q115-R09 | 독립 단위는 시드 세계/공통 스냅샷 클러스터, 짝 차이 CI 사용 | 확립+제안; 사건/틱을 독립 반복으로 세지 않음 | https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://doi.org/10.1287/opre.50.6.1073.358 |
| Q115-R10 | 공통 기준판 재사용 시 모든 후보 차이 벡터의 종속성 유지, 다중 비교 관리 | 공분산 직접 도출+관행 | https://doi.org/10.1287/mnsc.38.6.884 ; https://doi.org/10.1080/01621459.1955.10501294 |
| Q115-R11 | 희귀 원인 층별 과표집은 배포 가중치로 복원; 모르면 층별 조건부만 보고 | 확립+제안; 모집단, 분모, 독립성 명세 | https://online.stat.psu.edu/stat506/Lesson06 ; https://www.informs-sim.org/wsc06papers/075.pdf |
| Q115-R12 | 파일럿/홀드아웃 시드·판·고장 분리, 미래 평가 난수 접근 차단, baseline/KPI 계약 고정 | 제안; 독립 사후평가의 실험 설계 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/simopt-admin/simopt |
| Q115-R13 | 공개 참조 구현·벤치마크의 버전/라이선스 고정, 실제 TAKT 검증 없이는 배포 보류 | 관행+제안 | https://github.com/DEShawResearch/random123/blob/main/LICENSE ; https://github.com/starsimhub/crn_paper ; https://github.com/simopt-admin/simopt |
| Q115-R14 | CRN이 분산을 증가시키거나 계산시간 효율이 나빠지는 층은 별도 판정, 채택 보류 | 확립+제안; 반례와 조건부 실증 | https://doi.org/10.1287/mnsc.25.7.649 ; https://doi.org/10.1287/mnsc.38.6.884 ; https://arxiv.org/html/2409.02086v2 |
| Q115-R15 | 원시 paired ledger·독립 단위·가중치·불확실성·RNG schema를 지식베이스 주장마다 저장 | 제안; 재현 실험의 증거 계약 | https://doi.org/10.1287/ijoc.2023.1273 ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://online.stat.psu.edu/stat506/Lesson06 |
