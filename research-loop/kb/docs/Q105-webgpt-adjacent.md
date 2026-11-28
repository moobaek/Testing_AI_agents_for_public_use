---
id: Q105-webgpt-adjacent
question_id: Q105
domain: logistics
source: webgpt-adjacent
title: 공용기 회수 실패와 순환 재고
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 귀로 화물과 회수 용기
---
# Q105 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 폐루프 컨테이너 필요량: 이웃 산업의 수리 가능 재고·공유 자산·확률적 제어·생존분석에서 가져올 것

조사 기준일: 2026-11-29. 연구 질문 Q105의 별도 시각 보고서.

## 0. 범위와 선행 보고서 대비 추가 결론

기존 master의 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q105/webgpt.md (읽은 blob SHA eb138c2503f94c7f16c8e9da923975379d72f141)를 확인했다. 기존 글은 Little 법칙, Lakhmi 등의 자동차 RTI 연구, Cobb의 RFID·수리·회수 추정, Na 등의 자동차 사례, Kaplan–Meier 및 Odette 표준을 이미 다룬다. 본문에서는 그 설명과 사례 수치를 반복하지 않고, 2021–2026년 중심의 다른 분야의 원 논문과 기관 자료에서 추가로 얻을 수 있는 근거를 분석한다. 오래된 문헌은 새 방법의 기초 정의에 필요한 경우만 쓴다.

**핵심 결론: 보유량은 하나의 평균 회전시간에 곱하는 수가 아니라, 관측시점에서 아직 사용할 수 없는 자산의 잔여시간 분포, 수리 처리능력, 위치별 최대 누적 부족량, 재배치 기회를 결합하여 결정하는 정수 의사결정이다.** 자산 관리 관점에서 비슷한 문제는 항공 수리품, 병원의 재사용 의료기구, 공유 자전거, 해운 컨테이너, 소비자 재사용 포장에 있다. 특히 다음 연구가 기존 Q105의 결론을 강화하거나 수정한다.

- 항공·병원: 수리/검사/세척의 **서비스 용량 자체**를 레버로 넣는다. 단순히 수리시간 분포를 외생적으로 설정하면 추가 보유량과 수리능력의 대체관계를 놓친다. 근거: Kouki et al. (2026), https://doi.org/10.1016/j.ejor.2025.10.044 ; Rickers & Sahling (2024), https://doi.org/10.1007/s10729-024-09664-9 .
- 공유자산·해운: 재고량과 반환 정책의 효과는 분리 측정하되, 실제 보유량 결정에서는 미래의 재배치 비용과 수송 제약을 함께 반영한다. 근거: Cavagnini et al. (2024), https://doi.org/10.1016/j.ejtl.2024.100140 ; Xiang et al. (2024), https://doi.org/10.1016/j.cie.2024.110032 .
- 생존분석: 영구폐기·확정손실은 단순 검열이 아니다. 가용 복귀와 경쟁하는 종점이므로 실제 복귀 확률은 cumulative incidence로 구한다. 근거: Putter et al. (2007), https://doi.org/10.1002/sim.2712 ; Therneau et al. (2024), https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html .
- 공개 검증자료: 자동차 물류 전용 개별 컨테이너 원시 로그를 확보했다는 주장은 할 수 없다. 그러나 TfL의 개별 자전거 번호가 있는 출발·반납 이력과 2026년 재사용 식기 현장 연구의 OSF 자료라는 별도의 검증 후보를 찾았다. 단, 식기 자료는 사용자 단위의 루프이고 자산 ID 원시 열 확인은 not found. 자전거 자료는 실제 서비스 회수·수리·빈 컨테이너 km의 정답지가 아니다. 출처: https://cycling.data.tfl.gov.uk/ ; https://alan-turing-institute.github.io/TuringDataStories/stories/2022-10-06-Boris-Bikes/2023-07-07-Boris-Bikes.html ; https://doi.org/10.1093/jcr/ucag007 .
- 재고 수준을 데이터로 직접 최적화하면 표본 외 목표 서비스율을 놓칠 수 있다. 목표 충족을 별도 홀드아웃에서 검증하는 방법을 가져온다. 근거: van der Laan et al. (2022), https://doi.org/10.1016/j.ijpe.2022.108509 .

이 결론은 실제 자동차 공장의 컨테이너 개수나 손실률을 측정한 결과가 아니다. 이하 확립된 정의/이론, 논문 내 조건부 결과, 프로젝트 설계 제안, not found를 구분한다. 문헌의 원 논문과 공식 자료를 우선 검색·열람했다. 일부 출판사 직접 열람은 403/429로 차단되어 검색에서 노출된 논문 초록/본문과 저자기관 자료까지 확인한 범위만 사용했다. OSF는 링크 존재를 확인했으나 파일 목록 및 CSV 열·라이선스의 독립 확인에는 실패했다. 실제 TAKT 엔진 실행, 데이터 다운로드 후 실측 계산 및 현장 확인은 수행하지 않았다.

## 1. (a) 이웃 분야의 의사결정 단위 및 정보 경계

### 1.1 무엇을 빌려오는가

| 이웃 분야 | 자산과 재사용 가능 상태 | 의사결정 | TAKT에 옮길 때의 차이 | 근거 |
|---|---|---|---|---|
| 항공 수리 가능 부품(rotables) | 정상 재고, 사용 중, 고장, 수리 대기·처리 | 예비품 base stock, 예방교체 시점, 수리용량 | 항공은 고장에 의해 수요가 생기나 RTI는 생산·출하 계획에 의해 투입 수요가 생김 | Kouki, Drent, Babai & Drent (2026), European Journal of Operational Research 331(3), 809–822, https://doi.org/10.1016/j.ejor.2025.10.044 |
| 병원 재사용 의료기구 | 사용 가능, 사용 후 오염, 재처리, 멸균 완료, 유효기간 만료 | 구매·재처리 로트와 설비능력 | 자동차 RTI에는 멸균 유효기간을 일반적으로 가정하지 않음. 검사/세척/수리가 실제 필요한 타입에만 적용 | Rickers & Sahling (2024), Health Care Management Science 27, 168–187, https://doi.org/10.1007/s10729-024-09664-9 |
| 공유 자전거 | 정거장별 가용, 이용 중, 반납·재배치 | 총량, 위치별 목표 재고, 재배치 | 자전거 고객은 목적지 선택 가능, RTI는 부품 호환·계약·경로에 묶임 | Liang, Silva, Aloise & Jena (2024), EURO Journal on Transportation and Logistics 13, 100147, https://doi.org/10.1016/j.ejtl.2024.100147 |
| 해운 빈 컨테이너 | 화물 충전, 운송, 반출·적출, 빈 장비 복귀 | 운항·슬롯·빈 컨테이너 재배치 | 해운 항차·TEU를 트럭 30초 틱·RTI 개수로 환산하지 않음 | Liang, Ma, Wang, Liu & Tan (2024), Transportation Research Part E 103603, https://doi.org/10.1016/j.tre.2024.103603 |
| 재사용 식기 | 대여·반납·세척·재사용 | 반환 거점, 반납 확인, 회전 | 소비자의 자발적 반납과 B2B 계약상 반환은 동기 및 책임 소재가 다름 | Hong, Dommer & Winterich (2026), Journal of Consumer Research, ucag007, https://doi.org/10.1093/jcr/ucag007 ; TOMRA 운영보고 https://www.tomra.com/reusable-takeaway-packaging/going-circular-with-reusable-packaging/creating-a-successful-citywide-reusable-takeaway-packaging-system |

### 1.2 우리 의사결정의 세 층 (프로젝트용 명시적 정의)

- 전략/전술: 동일한 호환형식 r과 풀 p의 초기 물리적 보유량 F_{pr} [개], 신규/대체구매 시점·수량 P_{pr}(t) [개/결정], 수리 용량 c_r [동시 작업 자리 수]. dedicated이면 p는 lane, shared이면 여러 lane의 공유 풀이다.
- 운영: 노드 i의 사용 가능 목표 구간 [l_{ir}(t),u_{ir}(t)] [개], 시점 t에 i에서 j로 보내는 빈 컨테이너 x_{ijr}(t) [개/출발], 수리 작업 우선순위.
- 관측: (board, pool, type, asset_id, cycle_id, event_time, record_time, location, event, condition, movement_id, reason). 물리적 컨테이너와 부품의 집계 수량을 다른 개체로 유지한다.

EPCIS 2.0 (GS1, 2022년 6월 비준)은 발생시각 eventTime과 저장소 기록시각 recordTime을 분리한다. 이로부터 의사결정 입력은 eventTime만이 아니라 실제로 시스템에 알려진 시각까지 통제하는 것이 좋다는 결론을 도출한다. 출처: https://ref.gs1.org/standards/epcis/2.0.0/ ; https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ .

$$
\mathcal I_t=\sigma\{e:\operatorname{availableTime}(e)\leq t;\ \text{그때 공개된 작지, 운행계획, 보유·수리상태}\}.
$$

availableTime은 실제 의사결정 시스템에 들어온 시각 [tick]으로, 저장소 recordTime이 그 대리값이면 이를 명시한다. 미래의 실제 도착시각, 미확정 손실, DES 내부 oracle 상태, 테스트 시드의 앞으로의 난수는 금지한다. 시뮬레이터의 참 상태는 계측·검증에만 저장한다. 계획된 반환 ETA와 실제 확인은 별도 필드다. (제안; 정보시점 분리의 근거는 위 GS1 표준과 Liang et al.의 순차적 확률적 결정, https://doi.org/10.1016/j.tre.2024.103603 .)

### 1.3 보유량과 요구량의 의미

보유량 F는 물리적 자산 수이며, 사용 가능 수량 A는 그중 현재 적합한 위치·형식·품질에서 쓸 수 있는 수량이다. 예약된 자산은 A에서 차감한다. 포장당 부품 수 k_r [부품/개]라면 작업 e의 출하량 q_e [부품]에서, 혼재 및 잔량 공유가 불가능하다는 명시적 가정 아래 컨테이너 요구량 d_e=ceil(q_e/k_r) [개]다. 실제 혼재/다중 적재가 가능하면 포장명세에 따라 재계산한다.

d_e는 **실제로 출하된 컨테이너 수가 아니라 출하를 시도할 때 필요했던 수량**이다. 재고가 없어서 출하하지 못한 요구가 로그에서 사라지면 필요한 fleet를 과소평가할 수 있다(우리 모형의 정의상 성립). 수리품·공유 자산 문헌의 stock-out 개념을 옮긴 설계이며, 자동차 lane별 표준 k_r 수치와 요구 발생 빈도는 not found이다. 참조: https://doi.org/10.1016/j.ejtl.2024.100140 ; https://doi.org/10.1016/j.ejor.2025.10.044 .

## 2. (b) 손실·수리·dwell 분포를 동시에 처리하는 방법

### 2.1 수리 가능 재고: 수리시간이 아니라 수리 대기열을 모델링

Kouki, Melvin Drent, Babai, Collin Drent의 2026년 EJOR 연구는 수리 가능 자산의 base stock, 예방적 교체 연령, 공용 수리장의 유한 용량을 결합한다. 일반적인 수명 분포를 허용하고 단일 부품을 순환 tandem queue로 분석한다. 지수 수명 근사가 비용을 키울 수 있다는 조건부 계산 결과도 제시한다. 출처: https://doi.org/10.1016/j.ejor.2025.10.044 ; 저자기관 서지 https://research.tilburguniversity.edu/en/publications/dedicated-maintenance-and-repair-shop-control-for-spare-parts-net-2/ .

Chen, Teng, Zhang & Gao (2026), Aerospace 13(7), 620, 2026-07-08는 B737 MEC의 고장자료를 선별하여 CTMC를 적용하고 무한 수리용량과 제한된 수리용량을 비교한다. 95% 서비스 수준이라는 해당 논문의 조건에서 목표 예비품이 6개에서 12개로 증가했다. 논문 내 모델 결과이지 임의 RTI의 배수 규칙이 아니다. 데이터는 China Eastern Airlines 허가를 받아야 한다. 출처: https://doi.org/10.3390/aerospace13070620 ; https://www.mdpi.com/2226-4310/13/7/620 .

우리 경우에 우선 적용할 비교용 단순 모형을 다음처럼 정의한다. 수리 유입이 포아송(률 a [개/h]), 수리시간이 지수분포(작업대 하나당 서비스율 μ [개/h]), 동일 작업대 c개, 무한 대기공간, 외생 유입이라는 가정에서 M/M/c 출생-사망 과정의 정상상태는

$$
\pi_n=\pi_0\prod_{j=1}^n\frac{a}{\min(j,c)\mu},\qquad
\pi_0^{-1}=\sum_{n=0}^\infty\prod_{j=1}^n\frac{a}{\min(j,c)\mu},\qquad
\rho=\frac{a}{c\mu}<1 .
$$

n은 수리 대기와 처리 중 수량 [개], π_n은 그 정상상태 확률이다. 빈 곱은 1이다. 단순 목표 수리 예비품 s [개]에 대해

$$
s_\beta=\min\{s\in\mathbb Z_{\ge0}:\sum_{n=0}^s\pi_n\ge\beta\},\qquad
EBO(s)=\sum_{n>s}(n-s)\pi_n .
$$

EBO는 평균 예비품 초과 수리중 자산 [개]이며, 이는 실제 생산 batch의 OTIF나 컨테이너 요구 충족률과 같은 척도가 아니다. β는 수리중 자산이 s 이내일 정상상태 확률이다. 수리공간의 작업 부하와 서비스 수준 관계를 보여주는 비교용 수식이지 논문과 동일한 폐쇄형 유한 fleet 모형을 재현한다는 뜻이 아니다. 출처/모형 근거: Chen et al. (2026), https://doi.org/10.3390/aerospace13070620 ; Kouki et al. (2026), https://doi.org/10.1016/j.ejor.2025.10.044 .

ρ가 1 이상이면 이 개방형 모형에 정상분포는 없다. 실제 TAKT의 유한 자산에서는 자산 부족으로 유입 자체가 제한되므로 단순히 발산한다고 해석해서는 안 된다. 이 조건은 병목 경보로만 쓰고 실제 DES에서 작업대·대기열·교대·수리시간 분포를 구현한다.

수리 도착량을 출하/반환과 연결한다. 반환검사 건별 파손확률 p_d(x), 수리 가능 확률 p_f(x), 수리 실 작업시간 W(x), 대기시간 Q(t)를 별도로 둔다. 단위는 확률(무차원), 시간(tick 또는 hour)이다. 수리 경로를 택한 자산의 추가 비가용시간은 Q+W이다. 총 보유량을 그대로 유지한 채 수리 c만 바꾼 팔과 c를 고정하고 F를 바꾼 팔을 비교한다. 수리 작업을 무한 병렬로 가정한 팔은 병목을 감추는 대조군이다. 수리 대기열 감소가 fleet 추가구매보다 나을지 여부는 프로젝트의 미검증 가설이다.

병원에서는 Rickers & Sahling (2024)이 복수 품목, 알려진 시간변동 수요, 구매·재처리·멸균 설비의 용량을 통합하고 FCFS와 시뮬레이션 비교했다. 이는 실제 운반자산의 세척·검사 공정에도 옮길 수 있는 제약 방식이다. 예컨대 한 시간 구간 k에 r형 n_{rk}개를 재처리할 때

$$
\sum_r w_r n_{rk}\le C_k
$$

w_r [작업분/개], C_k [가용 작업분/시간구간]이다. 처리시간이 구간을 넘으면 다음 구간에 자원점유를 계속 유지한다. 본 수식은 그 논문의 자원 용량 구조를 TAKT에 단순화한 것이며 멸균 유효기간·완전한 미래수요 가정은 옮기지 않는다. 출처: https://link.springer.com/article/10.1007/s10729-024-09664-9 .

### 2.2 영구손실과 돌아오지 않은 상태: 경쟁위험 및 다상태 분석

기존 Q105의 KM을 다음처럼 확장해야 한다. 검열은 아직 결과를 모름을 뜻한다. 실제로 폐기/분실이 확인된 자산은 기존 ID로 다시 가용해지지 않는 흡수상태다. 복귀 및 영구이탈을 함께 관측하는 최초 사건 분석에서 두 사건을 서로 검열로 놓고 1−KM을 계산하면 그 수치는 실제 관측 가능한 발생확률이 아니다. Putter, Fiocco & Geskus (2007), Statistics in Medicine 26(11), 2389–2430, https://doi.org/10.1002/sim.2712 ; Therneau, Crowson & Atkinson (2024-05-02), R survivalVignettes, https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html 는 Aalen–Johansen 및 다상태 분석의 구현 예를 제공한다.

한 순환의 출발(가용 풀을 떠난 시간)부터 다음 가용 복귀 R 또는 확정 영구이탈 L까지를 한 episode로 두면, 경과시간 u [tick]에서 위험집합 Y(u) [episode], 복귀 및 이탈 사건 수 d_R(u), d_L(u) [episode]를 정의한다. 동시에 같은 ID가 두 사건을 가질 수 없다. 우측 검열 episode는 종료 직전까지 위험집합에 기여한다.

$$
\widehat S(u)=\prod_{v\le u}\left(1-\frac{d_R(v)+d_L(v)}{Y(v)}\right)
$$
$$
\widehat F_j(u)=\sum_{v\le u}\widehat S(v^-)\frac{d_j(v)}{Y(v)},\quad j\in\{R,L\},\qquad
\widehat S(u)+\widehat F_R(u)+\widehat F_L(u)=1.
$$

F_R은 해당 출발 코호트 중 경과시간 u 이내 실제 가용 복귀할 확률, F_L은 그때까지 확정 이탈할 확률이다. 분모는 전체 출발 수가 아니라 시각별 위험집합이고, 누적확률을 코호트 기준으로 복원한다. 반복 회전은 동일 자산의 여러 episode를 만들어 상호 의존성이 있을 수 있으므로 신뢰구간용 재표본추출은 자산 단위 또는 판/기간 블록 단위로 한다(프로젝트 제안). 아직 복귀하지 않은 자산을 모두 영구 손실로 분류하지 않는다.

다상태에서는 (가용 A → 적재·운송 F → 수취처 체류 D → 반환대기 E → 빈 운송 V → 검사 I → 가용 A 또는 수리대기 Q → 수리 M → 가용 A)로 연결하며 각 상태에서 실제 확인된 폐기/분실 L로 나갈 수 있다. 상태 j에서 k로의 순간전이 위험률 α_{jk}(u|x) [1/tick]을 쓰거나 상태 체류시간 age와 이력을 보존하는 이산 준마르코프 모형을 쓴다. Aalen–Johansen의 전이행렬 표현은

$$
\widehat P(s,t)=\prod_{s<u\le t}(I+\Delta \widehat A(u)),\quad
\Delta\widehat A_{jk}(u)=d_{jk}(u)/Y_j(u),\quad
\Delta\widehat A_{jj}(u)=-\sum_{k\ne j}\Delta\widehat A_{jk}(u).
$$

여기서 Y_j는 상태 j 위험집합, d_{jk}는 관측된 상태 전이 수, I는 항등행렬이다. 상태 점유·전이 해석은 선택한 추정량의 검열 및 이력/마르코프 조건을 확인해야 한다. 정해진 시간표·작지 의존성이 강하면 노드, 교대, 품목, 물동량, 상태 age를 조건으로 둔 경험분포를 DES에 넣는다. 출처: https://doi.org/10.1002/sim.2712 ; https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html .

**식별 한계:** 8.6일 관측창에서 장기 미회수와 영구분실이 실제로 구별되지 않는 경우, 궁극적인 손실률은 not found(식별불가). 관측창 내 확인 손실과 미확인 잔존을 별도로 보고한다. 지연 탐지 때문에 상태가 늦게 확정되는 것과 실제 손실 발생은 다르므로 이벤트 발생·등록시각을 분리한다. 확정 기준 및 분실대장은 실제로 필요하다. 완결 loop만 표본으로 뽑으면 위 분포를 검증할 수 없다.

출발 후 a만큼 경과했고 아직 R,L 모두 없었던 episode에 대하여, 경과시간 추가 h 동안 복귀 확률은 같은 조건의 코호트 모형에서

$$
p_R(a,h\mid x)=\frac{F_R(a+h\mid x)-F_R(a\mid x)}{S(a\mid x)},\quad S(a\mid x)>0 .
$$

단위는 무차원. x는 그 시점까지 관측된 조건, a와 h는 tick이다. 상태 및 경로 정보가 더 있으면 그 상태로 조건화해야 한다. 이 식은 조건부 확률의 항등식이며 단순 1−KM을 영구손실까지 있는 실제 복귀율로 쓰지 않으려는 프로젝트용 적용이다. 다음 h틱에 돌아올 것으로 기대되는 수량은 대상 집합에서 Σ p_R이다. 단, 개별 확률을 독립 Bernoulli로 합산해 안전재고까지 정하는 것은 공동 트럭·반환 배치가 있는 경우 정당화되지 않는다. 관련 출처: https://doi.org/10.1002/sim.2712 ; https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html .

### 2.3 총량에 더해 경로상의 최대 누적 부족량을 계산

Cavagnini, Maggioni, Bertazzi & Hewitt (2024), EURO Journal on Transportation and Logistics 13, 100140은 공유 자전거의 사전 목표재고와 사후 재배치의 2단계 확률 계획을 결합한다. 특히 일정 기간 내 빌림·반납의 순서를 고려한다. 평균 순수요만 보고 재고를 놓으면 같은 구간에서 먼저 발생한 출고를 만족시킬 수 없다는 점이 컨테이너 lane에도 직접 적용된다. 출처: https://doi.org/10.1016/j.ejtl.2024.100140 ; https://www.sciencedirect.com/science/article/pii/S2192437624000153 .

초기 가용 재고 a_0, 순서가 확정된 외생 요구 D(t), 가용 복귀 R(t), 기타 이동 및 대체 공급 유입 U(t), 순유출 V(t)가 있다고 가정한다. 모든 수는 개수다. t는 결정순서를 보존한 event index 또는 30초 tick(동일 tick의 순서도 고정). 모든 요구를 즉시 충족시키려는 가상 재고경로는

$$
A^{virtual}(t)=a_0+\sum_{u\le t}[R(u)+U(u)-V(u)-D(u)] .
$$
$$
G_H=\max\left(0,\max_{0\le t\le H}\sum_{u\le t}[D(u)+V(u)-R(u)-U(u)]\right).
$$

이 경로에서 초기 가용량 a_0≥G_H이면 음수 재고가 없다. 고정 경로에 한한 정확한 대수적 결과이다. 총 물리 fleet F가 아니라 **초기에 가용해야 하는 수량**이라는 점에 주의한다. F와 a_0 사이에는 출발 전 수취처 체류, 이미 진행 중인 수리 등의 차이가 있다. 또한 실제 R은 기존 출고와 반환 정책·트럭 용량에 의존하므로 이 식을 내생 시스템의 최종 해라고 주장할 수 없다. 시나리오별 최대 부족량의 분위수를 후보의 출발점으로만 사용하고 DES로 폐루프를 다시 계산한다. 방법론적 근거: https://doi.org/10.1016/j.ejtl.2024.100140 .

Liang, Silva, Aloise & Jena (2024), EURO Journal on Transportation and Logistics 13, 100147은 위치별 재고 구간·목표값을 최적화 목적에 넣고 rolling reoptimization과 예측오차를 DES로 평가했다. 해당 실험에서는 기존 미충족 수요 최소화 모델 대비 미충족 수요가 최대 34% 낮았고, rolling 재최적화는 평균적으로 미충족 수요를 적어도 30% 감소시켰다고 저자들이 보고한다. 이는 자전거 이용요구와 해당 실험구성의 수치이지 자동차 부품 또는 컨테이너 shortage 개선율이 아니다. 출처: https://doi.org/10.1016/j.ejtl.2024.100147 ; https://www.sciencedirect.com/science/article/pii/S2192437624000220 .

우리 노드의 빈 재고 목표 구간을 [l,u] [개]로 두고 편차를

$$
\operatorname{dev}(A;l,u)=(l-A)^++(A-u)^+,\quad z^+=\max(z,0)
$$

로 정의한다. 구간 아래는 출하위험, 구간 위는 보관공간·유휴 자산 위험을 뜻한다. 공간 상한이 실제로 없으면 위쪽 페널티를 억지로 추가하지 않는다. 위치별 l,u는 lane별 실제 수요/가용반환 예측분포와 이동시간을 이용하여 계산하고, 전체 풀의 자산 보존·형식 호환성·동시 트럭 적재 한도를 만족시킨다. 구간은 계획적 대리 목적이지 실제 부족 척도의 대체물이 아니다.

### 2.4 해운에서 가져오는 내생적 반환 공급, 상태별 의사결정

Xiang, Liu & Jia (2024), Computers & Industrial Engineering 110032는 laden 수송 및 회전시간으로부터 빈 컨테이너 공급이 발생한다는 구조를 반영해 선박 배치와 repositioning을 함께 계획한다. 운송 선로의 통계·운용자료 기반 instance로 계산했다. Liang, Ma, Wang, Liu & Tan (2024), Transportation Research Part E 103603은 확률 수요와 실현 정보에 따른 동적 슬롯 배분을 연구한다. 출처: https://doi.org/10.1016/j.cie.2024.110032 ; https://doi.org/10.1016/j.tre.2024.103603 .

이는 빈 컨테이너 공급을 각 노드에서 매일 임의로 새로 생성하지 말라는 근거다. 출하·적출·검사·수리 이력이 동일 ID 또는 정수 코호트에 귀속되고 도착한 컨테이너가 다시 출하될 때만 다음 loop를 시작한다. 하나의 컨테이너가 두 lane에 동시 할당되면 안 된다.

프로젝트용 상태 보존식(유형 r, 풀 p, 인덱스 생략)은

$$
F_0+\sum_{u\le t}P(u)=
A(t)+Laden(t)+Dwell(t)+EmptyWait(t)+EmptyTransit(t)+Inspect(t)+RepairQueue(t)+RepairActive(t)+Lost(t)+Scrap(t).
$$

각 상태는 중복 없는 자산 수 [개], P는 실제 구매 입고 [개], Lost/Scrap은 누적 확정이탈 [개]. 풀 밖에서 대여 중인 것이 있으면 해당 상태 또는 순유입/유출을 명시한다. 태그 누락 unknown은 물리 위치의 새 재고가 아니라 관측 불확실성으로 따로 표시한다. 가용 A는 현재 위치에서 즉시 사용 가능하고 미예약 상태라는 정의를 적용하되 예약 상태가 있다면 위 우변에 Reserved를 별도 추가해야 한다. 이 식은 모델 내 보존 법칙으로 매 tick 검증한다.

해운의 Bellman 방식에서 차용할 수 있는 제어식은

$$
V_t(s)=\min_{a\in\mathcal A(s,\mathcal I_t)}
\{c_t(s,a)+E[V_{t+1}(S')\mid s,a,\mathcal I_t]\}.
$$

s: 현재 관측을 요약한 상태(필요시 belief state), a: 운송·재배치·수리 할당, c_t: 그 구간 비용, S': 다음 상태. 결정은 알려진 정보에 대해서만 가능하다. TAKT의 전체 상태·연쇄 정지·작지·운행시간 제약을 정확히 포함하면 계산부담이 커질 수 있으므로, 우선 작은 rolling horizon/후보 룩어헤드로 시험하고 강화학습을 바로 채택하지 않는다. 근거: 위 Liang et al.의 확률 동적 계획. 해당 논문의 정책 성능이 우리 판에 전이되는지 not found.

### 2.5 경제학·OR: 목표 서비스율과 표본 외 견고성

van der Laan, Teunter, Romeijnders & Kilic (2022), International Journal of Production Economics 249, 108509은 데이터 기반 newsvendor의 서비스 수준 제약에서 표본 내 과적합 문제를 지적하고 distributionally robust chance-constrained optimization을 제안한다. 시뮬레이션 및 실제 자전거 이용·날씨·계절 데이터를 포함한 계산에서 목표 서비스 수준을 맞추는 데 도움이 됐다고 보고한다. 출처: https://doi.org/10.1016/j.ijpe.2022.108509 .

우리 문제의 단일기간 단순 경제적 기준은

$$
\min_q\ E[c_o(q-D)^++c_u(D-q)^+],\qquad
q^*=\inf\{q:F_D(q)\ge c_u/(c_o+c_u)\}
$$

이다(표준 newsvendor의 연속 분포 또는 적절한 일반화 분위수, 이산 수량은 경계에서 정수해 비교). D: 단일기간 필요한 자산 수 [개], q: 보유 가능 자산 [개], c_o,c_u: 해당 기간 단위 초과/부족 비용 [비용단위/개]. 이 경제적 분위수는 반복 순환, 내생적 배송, 조립 all-or-nothing 및 공동 수리능력이 있는 실제 문제의 최적해가 아니다. 특히 현재 장부의 late 비용을 그대로 c_u로 환산하면 종료 시 미완결 주문의 비용이 누락될 수 있다. 이는 제공된 프로젝트 장부 정의에서 생기는 문제다.

따라서 F, 초기 배치 z, 사전에 정의된 정책 π의 후보군에 대한 제안은

$$
\min_{F,z,\pi,c}\ C_{\mathrm{fleet}}(F)+C_{\mathrm{repaircap}}(c)+
\sup_{P\in\mathcal P}E_P[C_{\mathrm{operate}}(F,z,\pi,c;\omega)]
$$
$$
\sup_{P\in\mathcal P}P\{S_H>0\}\le\epsilon,\qquad
\sum_i z_i+\text{초기 진행 중 자산}=F.
$$

P는 수요·반환·수리·손실의 결합 시나리오 분포, 𝒫는 학습 자료의 불확실성을 표현한 분포집합, S_H는 판 내 부족량, ε는 사전 등록할 실패 확률 허용치다. c는 작업대 수, 모든 비용은 동일 평가기간으로 정규화하고 원 장부와 추가 항목을 구분한다. 필요하면 S_H>0 대신 사전 정의한 부족량 한도 또는 event fill rate를 선택한다. 두 제약은 서로 다른 의미이며 바꿔치기 금지다. 분포집합을 만드는 방법(거리, 반경 등)은 자료가 없으므로 임의의 문헌 계수로 고정하지 않는다. 예비 구현은 다수의 경험적 블록/스트레스 시나리오에서 후보를 비교하고, 이후 데이터가 충분하면 DRO를 평가한다. 출처: https://doi.org/10.1016/j.ijpe.2022.108509 .

Cavagnini et al. (2024)의 2단계 접근으로 해석하면 F,z는 시나리오를 알기 전에 정하고, 운송/수리 대응은 실제로 관측한 정보에 따라 결정한다. 간단히

$$
\min_{F,z} C(F,z)+\sum_{\omega}p_\omega Q(F,z;\omega)
$$

로 표현할 수 있으나, Q를 전체 미래를 본 뒤 구한 최적값으로 계산하면 실운용에서는 oracle lower bound일 뿐이다. 실제 비교는 비예견 정책 π를 사용한다. 이 점에서 기존 보고서의 sizing/return routing 분리 실험은 유지하되, 최종 sizing에서는 복귀정책이 바꾸는 비용·회전시간을 무시하지 않도록 수정한다. 출처: https://doi.org/10.1016/j.ejtl.2024.100140 .

### 2.6 ML·통계: 예측정확도가 아니라 필요한 불확실성의 보정

Candès, Lei & Ren (2023; 2021년 투고), Journal of the Royal Statistical Society: Series B 85(1), 24–45, conformalized survival analysis는 검열 생존시간의 공변량별 하측 예측한계를 연구한다. 완전히 외생적인 type-I 우측검열 및 iid 조건에서 유한표본 coverage가 보장되며, 일반 조건부 독립 검열에서는 모델 추정 조건에 따른 근사적 보장이 논의된다. 출처: https://doi.org/10.1093/jrsssb/qkac004 ; https://academic.oup.com/jrsssb/article/85/1/24/7008653 .

$$
\Pr\{T_{\mathrm{new}}\ge \widehat L(X_{\mathrm{new}})\}\ge 1-\alpha
$$

T는 사건까지 시간, L은 하측 예측한계 [tick], α는 miscoverage 허용치. 논문의 해당 조건에서의 한계이지 개별 컨테이너별 조건부 보장이나 상측 복귀시간 보장이 아니다. 복귀 T가 작을수록 가용성에 좋으므로, 하측 예측한계를 반환 ETA의 보수적 상측 한계로 바꿔 쓰면 안 된다. 영구이탈이 존재할 때 T 자체를 유한한 실제 복귀시간으로 놓는 것도 잘못이다.

우리 프로젝트에서는 먼저 F_R(h|x)라는 horizon별 실제 복귀확률을 보정한다. 다음 1h/반일/1일처럼 사전에 택한 h에서 예측 구간별로 복귀 비율을 확인하고, 미확인 종료 건은 관측 가능 여부와 경쟁위험을 고려해 평가한다. 동일 트럭 운행에 속한 여러 자산과 같은 자산의 반복 episode는 iid가 아니므로 훈련·보정·검증을 시각/판/자산 블록 기준으로 나누고 해당 연구의 이론적 보장을 그대로 주장하지 않는다. 희귀한 차종 또는 신규 판에서 예측불확실성이 크면 수작업 위험구간 또는 시나리오 민감도 비교로 남긴다. 참조: 위 Candès et al. 및 https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html .

ML 채택 기준: 단순 계층별 경험적 복귀·수리 모형보다 표본 외 확률 보정 및 실제 부족/거리 Pareto가 개선되어야 한다. RMSE만 좋아지거나 평균 반환시간이 가까워지는 것만으로 채택하지 않는다. 강화학습은 정책이 자산보존·형식·운행 제약을 만족하는 검증 가능한 action mask를 구현한 뒤의 별도 후보이며, 현장 전이 효과는 not found이다.

## 3. (c) 최근 정량 근거와 적용 한계

아래 수치는 원 출처에서 보고한 값 또는 모형 조건이다. 자동차 산업용 RTI의 보편 파라미터라는 주장이 아니다. 서로 다른 분모의 퍼센트를 합산하거나 범위의 양 끝으로 혼합하지 않는다.

| 연구/운영 자료 | 보고 수치 및 분모·조건 | 전이 가능한 구조 / 전이 불가한 수치 | 출처 |
|---|---|---|---|
| Chen et al. 2026, Aerospace 13(7), 620 | 95% 서비스 목표에서 수리용량 무제한 가정 vs 유한 가정의 예비 MEC 6개 vs 12개 | 수리 병목이 재고에 미치는 영향. 2배 규칙, 항공 고장률은 RTI에 미적용 | https://doi.org/10.3390/aerospace13070620 |
| Liang et al. 2024, EURO Journal on Transportation and Logistics 13, 100147 | 비교 모형 대비 미충족 자전거 수요 최대 34% 감소, rolling의 미충족 수요 평균 적어도 30% 감소(논문 실험) | 목표 구간 및 재최적화 비교. 자동차 품절·km 개선율로 대입 금지 | https://doi.org/10.1016/j.ejtl.2024.100147 |
| Silva, Aloise & Jena 2024, Transportation Engineering 16, 100226 | 실제 자전거 운영 사례 대비 미충족 수요 25–40%, 재배치 작업 4–15% 감소(저자 보고) | 일반/전기자전거처럼 유형별 재고 구간. 작업 횟수는 container-km가 아님 | https://doi.org/10.1016/j.treng.2024.100226 |
| Cavagnini et al. 2024, EURO Journal on Transportation and Logistics 13, 100140 | San Francisco Bay Wheels 2022–2023년 5–8월 자료; 논문의 시나리오 수 민감도에서 목적함수 안정화가 관찰된 500개 시나리오 | 시나리오 수를 검증하는 과정. 500개가 우리 문제에 충분하다는 뜻은 아님 | https://doi.org/10.1016/j.ejtl.2024.100140 |
| Hong, Dommer & Winterich 2026, Journal of Consumer Research, ucag007 | 현장 데이터의 유효 checkout–return loop 22,904건, 참여자 710명. 2025년 1/27–2/23 이메일 개입, 5/9까지 관측. 5분 이하 사용 제외 및 선별된 참여자 | 반납 확인 기록·행동 피드백. 전체 출발 코호트의 손실률, 자산별 수명, 실제 운반 km를 제공한다는 증거는 없음 | https://doi.org/10.1093/jcr/ucag007 |
| TOMRA Aarhus 운영보고 (2026년 초 실적, 운영사 자료) | 회수율 1년차 87%, 2년차 89%; 누적 180만 개 이상 회수, 일부 개별 컵 40회 이상 회전 | 개별 디지털 코드와 운영개선 추적. 비반납 11–13%를 확정손실로 해석 금지. 회수율 코호트/기간 상세 정의 및 독립 재현용 원시자료 not found | https://www.tomra.com/reusable-takeaway-packaging/going-circular-with-reusable-packaging/creating-a-successful-citywide-reusable-takeaway-packaging-system |
| Microsoft MARO CIM 개발자 예제 | 1,120일(tick=일)의 toy.4p_ssdd_l0.0 시나리오: 무재배치 요구량 2,240,000개 중 부족 2,190,000개, 재배치 0개; random baseline 부족 1,497,138 ± 30,423개, 이동 재배치 수 4,185,080 ± 185,140개. ±의 통계 정의는 문서의 인용 표에서 not found | 재고 부족과 이동량 trade-off를 따로 집계. 기간·규모·거리·비용 이식 불가. 실제 태그 관측 아님 | https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst |

### 3.1 아직 근거가 없는 항목

| 요구한 수치 | 결과 | 향후 수집 방식 |
|---|---|---|
| Leipzig/Regensburg, Mladá Boleslav, Mikawa, Asan, Spartanburg의 lane별 호환 RTI fleet 수 | not found | 공급처/조립처/물류 파트너의 보유대장, 포장명세 |
| 확정손실률, 분실 대장, 손실 탐지 지연의 실측 분포 | not found | 동일 출발 코호트와 확정 처분일 연결 |
| 타입별 검사 불합격 비율 및 수리시간의 p50/p90/p95, 설비의 실작업대 수 | not found | 수리대기·실작업 시작 및 완료 타임스탬프 |
| 고객/공급사별 가용 복귀 dwell 분포와 상관·batch 크기 | not found | 동일 ID의 반복 상태전이 로그 |
| 자동차 lane의 empty-container-km 및 fleet 수의 최적값 | not found | 실제 경로별 빈 RTI 적재수 기록과 독립 검증 |

이 결과는 본 조사에서 발견하지 못했다는 의미이며 자료가 세상에 없다는 단정은 아니다. 타 분야에서 확인한 숫자들을 대입해 빈칸을 채우지 않는다. 수리병목·배치 대기·높은 손실이라는 stress 조건의 수치가 필요하면 가상 시나리오임을 명시하고 내부 관측으로 교체한다.

## 4. (d) 공개 tagged return-loop 검증 후보와 접근 조건

### 4.1 런던 Santander Cycles: 개별 자산 ID의 실측 반복 대여·반납

Transport for London이 공개하는 usage-stats 파일에는 시기별로 자전거 번호, 대여·반납 시각, 양쪽 정거장이 포함된다. Bishop, Hauru, Nanni & Rangel Smith (2023-07-07), Alan Turing Institute, Turing Data Stories는 2010년부터 2022년 1월까지의 데이터 사용과 개별 Bike Id를 포함하는 기록 예를 제시했다. 원 데이터의 실측 사례 형식은 다음과 같다(원 기관 데이터 및 Turing의 예시를 재현 목적으로 요약).

| 대여 ID | 자전거 ID | 출발 | 반납 | 대여 시간 |
|---|---|---|---|---|
| 85290142 | 7125 | 2019-03-25 13:32, 역 772 | 2019-03-25 13:37, 역 624 | 300초 |

출처: https://alan-turing-institute.github.io/TuringDataStories/stories/2022-10-06-Boris-Bikes/2023-07-07-Boris-Bikes.html ; 원 파일 목록 https://cycling.data.tfl.gov.uk/ . 이는 본 조사에서 직접 원본 CSV를 다운로드해 해시를 확인했다는 뜻이 아니다.

접근: 무료 공개 데이터 포털의 허용된 파일 다운로드 인터페이스를 사용한다. TfL Transport Data Service 조건은 OGL v2.0 기반의 TfL 고유 조항, 출처 및 지도 데이터 저작권 표시, 비보증, 특정 사이트 데이터의 자동추출 제한을 포함한다. 무조건적인 CC0가 아니다. 허용된 데이터 피드 사용 범위를 확인하고 서비스 웹사이트 스크래핑을 하지 않는다. 출처: https://tfl.gov.uk/corporate/terms-and-conditions/transport-data-service ; https://tfl.gov.uk/info-for/open-data-users .

검증에 옮길 수 있는 내용:

1. 자산 ID별 시계열을 정렬하고 한 대여의 시작과 반납을 연결한다. 이동시간, 다음 대여까지의 경과시간, 반복 회전수, 관측종료 시 이후 대여 미관측을 복원하는 계측 코드를 시험한다.
2. 같은 자전거의 직전 반납역과 다음 대여역이 다르면 중간에 **설명되지 않은 위치 변화**가 있다는 표시만 한다. 실제 재배치 시간, 수리, 교체·태그 변경, 기록누락은 알 수 없다. 이를 회수차량 주행 정답으로 분류하지 않는다.
3. 완료 대여 기록은 실제로 실패한 대여요구나 아직 기록에 없는 대여를 포함한다고 가정할 수 없다. 따라서 수요 부족률의 실측 정답도 아니며 bike trip duration과 RTI의 완전한 fill-to-available duration도 동일하지 않다.
4. 공개 자료상 자전거 번호가 물리 자산의 영구 ID로 유지되는지 기간별로 검토한다. 장기 관측되지 않는 자산을 손실로 선언하지 않는다. 실제 개별 손실/수리 및 회수 트럭 경로는 not found.

### 4.2 Washington DC Capital Bikeshare: 독립 보조 검증

공식 시스템 자료 페이지는 대여 시작/종료 및 자전거 번호를 포함하는 과거 데이터 형식을 설명한다. 다만 현재 파일의 헤더가 시기에 따라 다를 수 있어 실제 bike ID가 있는 historical extract만 사용한다. 직원 점검·정비 이동, 테스트 정거장 및 60초 미만 대여는 제거된다는 명시적 제한이 있다. 출처: https://capitalbikeshare.com/system-data ; https://s3.amazonaws.com/capitalbikeshare-data/index.html .

접근 조건은 독점적이지 않은 무상 제한 라이선스이며 단독 데이터셋 재배포, 비허용 추출, 이용자 신원 연결 등에 제한이 있다. 공개 데이터라고 원본을 GitHub에 재업로드하지 않는다. 출처: https://capitalbikeshare.com/data-license-agreement . 우리 시험은 허용 범위에서 파일을 얻고 분석 코드·집계 결과를 보존한다. 최신 파일의 개별 자산 번호 존재 및 태그의 영구성은 not found. 개별 반납과 중간 미관측 구간을 검증하는 보조자료이지 수리 이력이나 빈 컨테이너 km의 정답이 아니다.

### 4.3 식기 반환: 실제 barcode 기반 루프의 공개 연구 저장소

Hong, Dommer & Winterich (2026-03-26), Journal of Consumer Research, ucag007의 Study 7은 Penn State Dining 및 Topanga와의 현장 연구로, 체크아웃·반납시각 및 사용자 ID가 있는 loop 자료를 활용한다. 식기 반환 시 스캔하고 등록은 하루 여러 번 배치로 일어난다. 논문은 코드·데이터·연구재료를 OSF에 둔다고 명시한다.

논문 https://academic.oup.com/jcr/advance-article/doi/10.1093/jcr/ucag007/8541668 ; DOI https://doi.org/10.1093/jcr/ucag007 ; 데이터 링크 https://osf.io/mbt9q/?view_only=4d680b5e31ce4b2fade25a9ce085f274 .

접근 조건: 논문의 제공 링크는 view-only OSF 접근 형태다. 이 조사에서 OSF는 본문이 없는 페이지로 반환되어 raw loop 파일, 데이터의 구체적 공개 라이선스·재배포 권한·실물 컨테이너 ID 필드·미반납 출발 기록의 존재는 각각 not found이다. 논문이 확인한 사용자 ID와 물리 자산 ID를 혼동하지 않는다. 참여자 선정·5분 필터·반납 일괄 등록이 있으므로 실제 분실률 및 exact dwell의 독립 추정에 바로 쓰지 않는다. 접근에 성공하면 시간 차 분포와 등록 지연을 계측 검증하는 후보이며, 확정손실률의 정답지가 아니다.

TOMRA의 Aarhus 시스템은 개별 디지털 코드 활성화, 수거·세척·검사·회전수를 추적한다고 운영사가 설명한다. 집계 성과는 위 표와 같고 실제 태그 사건 파일 및 공개 원자료 라이선스는 not found. 운영보고는 동료평가된 독립 실험보다 약한 근거로 분류한다. 출처: https://www.tomra.com/reusable-takeaway-packaging/going-circular-with-reusable-packaging/creating-a-successful-citywide-reusable-takeaway-packaging-system .

### 4.4 공개 시뮬레이션 benchmark: Microsoft MARO CIM

Microsoft의 Multi-Agent Resource Optimization 저장소 중 CIM은 빈 컨테이너의 적재/하역, 노드별 부족, 이동량, 고정 및 확률적 토폴로지, toy 및 2019년 WTO 무역자료 기반의 22개 포트 토폴로지를 문서화한다. 공개 코드·문서: https://github.com/microsoft/maro ; https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst .

이는 경로를 개선해 shortage를 줄이면서 불필요한 이동을 제한하는 알고리즘 시험용으로 유용하다. no-repositioning과 random의 명시적인 baseline이 있다. 단, 해운 일별 시뮬레이션의 집계 생성 자료이지 물리 태그 실측자료가 아니고, 위 문서의 Repositioning Number는 이동 수량이지 km가 아니다. 본 보고서에서는 저장소 코드를 실행하지 않았고 구체 라이선스 파일의 확인도 수행하지 않았으므로 재사용 전 확인이 필요하다. 원시 현장 tagged loop 데이터는 not found.

### 4.5 공개 자료의 검증 등급

| 검증재료 | 실제 관측/태그 수준 | 검증할 수 있는 것 | 할 수 없는 것 |
|---|---|---|---|
| TfL, Capital Bikeshare | 실제 반복 이용, 역사적 자산 번호 | ID 연결, 사건 순서, 코호트, 체류 간격 | 실제 자동차 RTI fleet, 수리/영구손실, 운송 km |
| Topanga Study 7 | 실제 반납 barcode 사용, 논문은 사용자 ID와 시각을 확인 | 자료 접근 성공 시 반환·등록 간격 및 계측 구조 | 물리 asset ID 루프, 전체 출발 분모·손실 확인은 not found |
| TOMRA | 운영사 집계와 개별 추적 설명 | 시스템 구조/회전 KPI의 가능성 | 공개 원시 데이터 검증 |
| MARO | 생성 시나리오 | 보존 및 재배치 알고리즘 회귀시험 | 외부 실측 calibration |
| TAKT 계측 | 프로젝트 자체 생성 또는 추후 현장 입력 | 모델 내부 정합성, ground truth 복원 | 합성자료만으로 실제 공장 타당성을 입증 |

출처는 각각 4.1–4.4의 원자료 URL이다. 자동차 RTI에 대해 동일 asset ID와 시작·가용 복귀·수리·손실·실제 반환 운행거리까지 담은 공개 독립 검증 데이터는 이번 인접 분야 검색에서도 not found.

## 5. (e) 재현 가능한 비교 설계

이 절 전체는 실행 결과가 아니라 프로젝트용 사전 등록 실험설계다. 선정한 판, 시드 수, 지표 및 가상 단위 테스트 값은 외부 문헌의 사실이 아니다. 기존 프로젝트의 30초 tick, 약 8.6일, 동일 시드 짝 비교와 정지/지각 장부를 사용한다.

### 5.1 먼저 계측 및 보존 테스트

- event_id, asset_id, cycle_id, pool_id, type, board, event_time_tick, available_time_tick, event_type, from/to, state_before/after, load_state, movement_id, leg_id, distance_m, repair_resource, cause, requested_quantity, fulfilled_quantity.
- 시점별 상태 총합과 누적 구매·폐기·손실이 §2.4 보존식을 만족해야 한다. 한 asset ID는 시점 하나에 상태 하나만, 적재와 빈 운송의 중복은 금지한다. 순환 ID가 중복되지 않아야 한다.
- 요청 이벤트의 원 수량과 재시도 분리; 컨테이너 부족으로 포장이 지연되었는지, 물질 부족·라인 점유로 지연되었는지 reason code로 구분한다.
- 동일 tick에서 입고/검사 완료와 요구가 경합할 때 처리순서를 버전 고정한다.
- 미귀환의 상태·age는 실행 종료 때 그대로 남긴다. 시작 시점 이미 순환 중인 자산도 초기 snapshot을 입력하고 시작 이후 신규 출발과 구분한다.

구조 참고: GS1 EPCIS https://ref.gs1.org/standards/epcis/2.0.0/ ; 경쟁위험 처리 https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html .

### 5.2 팔과 판을 분리하여 사전 등록

| 팔 | 보유량/수리 | 빈 반환 정책 | 비교 목적 |
|---|---|---|---|
| A0 (기존 기준) | 현행 실제 F0 및 현행 수리능력 | 기존 켜진 정책 R0 | 현재 성능과의 비교 |
| A1 (단순 평균) | 기존 Q105 평균순환 기준, 동일한 초기 배치규칙 및 수리능력 | R0 | 평균 규칙 대비 정량화 |
| B1 (분포 추정만) | 경쟁위험, age, 위치 및 유한 수리용량 모델로 목표 최소 F_B 선택 | R0 | stock sizing 효과 |
| B2 (재배치만) | F0, 초기 상태, 수리능력 고정 | 예측 구간·rolling 대응 R1 | 동일 자산으로 돌리는 효율 |
| B3 (통합) | F_B 및 용량 c 후보 | R1 | 미래 재배치 기회를 고려한 총 최적화 |
| B4 (수리 레버) | F0 고정, c 또는 수리 우선순위 변경 | R0 고정 | 수리 병목 완화의 순효과 |

A0의 물리적 재고 제약이 아직 없다면 A0는 원 시스템의 제약 없는 reference로만 표기하고, 동등한 물리적 엔진을 붙인 A1과 B1/B2를 주 비교 대상으로 쓴다. F0/F_B/c의 실측값은 not found. 빈 운송 정책에서 차량 수, 허용 적재량, 부품 우선순위·안전 규칙을 동일하게 유지한다. B1이 추가 fleet로 부족을 줄였다고 곧바로 분포 모형의 우월성으로 해석하지 않고 같은 서비스 목표에서 필요한 개수와 이동량을 비교한다.

학습/검증: Leipzig에서 추정·후보 탐색; Regensburg 및 Škoda를 검증·모형 선택용으로 예시 선택; 최종 **Hyundai Asan 한 판 전체**를 hold-out으로 봉인한다. Mikawa·Spartanburg는 이후 교차 판 검증에 사용 가능하되 최초 판정 후 재튜닝하면 새 hold-out으로 분리한다. 이 판 배정은 제안이며 실제 데이터 확보 가능 여부는 not found. 홀드아웃의 알려진 초기 보유·포장 형식·주문계획 등 운영 결정에 원래 제공되는 입력은 허용한다. hold-out의 실제 미래 회수, 시드별 부족 성과, 전체 이력으로 구한 계수는 금지한다. 이 구분이 없으면 실운용 적용을 시험하는 대신 미래를 맞히는 문제가 된다.

### 5.3 목적·분모·집계 규칙

사전 공개된 동일한 외생 작업/부품 요구 일정에서 e는 유일한 최초 컨테이너 요청, d_e는 필요 개수, f_e는 요구시점에 즉시 충족된 개수다. 원래 미충족량은 나중에 출하해도 최초 품절로 남긴다.

$$
CS_{\rm event}=\sum_e\mathbf1(f_e<d_e),\qquad
CS_{\rm units}=\sum_e(d_e-f_e),\quad 0\le f_e\le d_e,
$$
$$
\mathrm{fillRate}=1-\frac{CS_{\rm units}}{\sum_e d_e}.
$$

단위: 품절 이벤트 [건/판], 미충족 수량 [개/판], 요구기준 즉시 충족율 [무차원]. 분모가 0이면 NA로 기록한다. 재시도마다 같은 부족을 새 요구로 중복 집계하지 않는다. 정책이 이전 조립지연으로 다음 생산요구를 숨길 수 있으면 공통 외생 요구와 실제 시도량을 각각 보고하고 차이를 설명한다.

$$
B_{\rm tick}=\sum_{t=0}^{H-1}\sum_{i,r}b_{ir}(t),\qquad B_{\rm hours}=B_{\rm tick}\times 30/3600 .
$$

b는 해당 위치·형식의 아직 이행하지 못한 요청 중 실제 원인이 빈 가용 컨테이너 부족인 수량 [개]이며 이미 취소·대체된 요청은 사전에 정의한 규칙대로 처리한다. 단위는 각각 개·tick, 개·h. B는 최초 미충족 수량과 별도 지표다.

$$
EKM=\sum_m d_m n_m^{empty},\qquad
LKM=\sum_m d_m n_m^{laden},\qquad
TKM=\sum_m d_m .
$$

m은 **한 차량의 물리 이동 leg**이며 d_m은 관측/시뮬레이터 실제 이동거리 [km], n_m은 그 leg에 실린 해당 물리 컨테이너 개수다. EKM 단위는 빈 컨테이너·km/판, LKM은 적재 컨테이너·km/판, TKM은 차량·km/판. 빈 RTI가 트럭의 일부만 차지해도 EKM에 포함하고, 아무 RTI도 싣지 않은 truck leg는 EKM=0이지만 TKM에는 포함한다. 접이식·겹침 적재라면 물리 개수 기반 EKM과 용적/슬롯 제약을 별개로 기록한다. 여러 품목이 섞인 leg는 빈/적재 수를 중복시키지 않는다. 여러 운송 legs에서 같은 컨테이너가 이동한 거리는 모두 합한다. 요구량당 EKM을 보고할 때는 공통 외생 요구 개수를 분모로 한다. 이동량/차량 거리와 재고 부족의 동시 고려 근거: https://doi.org/10.1016/j.ejtl.2024.100147 ; https://doi.org/10.1016/j.cie.2024.110032 ; https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst .

기존 OTIF의 분모는 판 내 due date가 있는 작지 수, 분자는 그중 제시간에 닫힌 작지 수(사용자 정의)로 그대로 유지한다. 원 장부 비용을 변경하지 않되 종료 시 지각 미완결 작지에 대한 진단 장부를 병기한다.

$$
C_{\rm accrued,open}(H)=\sum_{o:\ \mathrm{open\ at}\ H}q_o r_o (H-due_o)^+.
$$

q_o [부품], r_o [비용/(부품·tick)], due_o와 H [tick]. 원 장부에서 닫힌 작지만 지각비를 부과하기 때문에 별도의 미완결 현재누적 지각 지표를 출력한다. 원 장부를 사후 변경하거나 future lateness를 임의 추정하지 않는다. fleet 정책은 판의 종료 직전에 구매·반환·정비를 미루는 방식으로도 평가상 유리해질 수 있으므로 종료 시 가용·진행중·확정손실·신규구매 약정 및 outstanding demand를 전부 기록한다. 제안의 근거는 사용자 제공 장부와 보존식이다.

비용: 컨테이너 신규 구매/손실 대체/수리/보관 비용이 기존 물류 장부에 실제 들어있지 않다면 별도 항목으로 표시하고 double counting을 피한다. 수명에 걸친 장기 투자와 8.6일 운용비를 직접 더하지 않는다. 동일 비교기간에서 계산 가능한 소유·사용 비용 기준 또는 F 자체의 Pareto 비교를 사용한다. 단위 가격과 감가계수의 현장값 not found.

### 5.4 반복 수와 공통 난수, 통계 판정

제안: calibration seeds 1001–1060, hold-out seeds 9001–9060의 60짝을 시작점으로 사전 등록(실제 실행 전 계산비용·검정력을 확인). 모든 팔은 동일한 외생 주문, 기초 운송 지연, 기후/교대 입력을 공유한다. 동일 seed만 지정해도 정책에 따라 난수 호출 순서가 바뀔 수 있으므로 외생 사건 유형/객체/시간 등 독립 키별 RNG 또는 고정 trace를 사용한다. 수리·손실 난수의 경우 동일 물리 자산·cycle의 대응 가능한 사건은 키를 공통으로 하되 서로 다른 경로에서 생긴 사건을 인위적으로 동일화하지 않는다. 이것은 프로젝트 실험 설계 선택이다.

$$
\Delta S_s=CS_{B,s}-CS_{A,s},\qquad
\Delta K_s=EKM_{B,s}-EKM_{A,s},\qquad
\bar{\Delta S}=\frac1n\sum_s\Delta S_s .
$$

각 짝을 관측단위로 유지해 차이의 평균, 중앙값, 분포, 신뢰구간을 제시한다. paired bootstrap은 사전에 정한 반복 수와 seed로 판 단위 짝을 통째로 재표본화한다. board가 다르면 strata를 유지한다. 많은 팔과 grid를 탐색한 결과를 같은 데이터로 확증하지 않는다. 60개의 독립 hold-out 반복에서 판 전체 품절 여부를 평가하여 0실패인 경우, 독립 Bernoulli 실패확률 p에 대한 일측 95% 정확 상한은 (1-p_U)^60=0.05, 즉 p_U=1-0.05^(1/60)≈0.0487이다(이항식으로부터의 계산; 예시). 따라서 0회 품절만으로 99% 무품절을 증명할 수 없다. 실패확률 한도, 허용 거리 증가, 최소 개선폭, 서비스 목표는 실제 사업요건/기존 판정 계약으로 고정해야 한다. 95%는 예시이며 항공 논문에서 그대로 이식한 요구가 아니다. 데이터 기반 서비스율의 표본 외 평가 동기: https://doi.org/10.1016/j.ijpe.2022.108509 .

### 5.5 고정 seed 없이도 재현할 수 있는 작은 해석 검산

이 값들은 **전부 합성 단위 테스트**다. 실측이 아니다. 두 공급처 A,B와 수취처 C가 한 호환 풀을 쓰고 F=4, 처음 A=1, B=1, C=2개의 사용 가능 빈 자산을 가진다고 가정한다. 트럭은 C에서 두 개를 싣고 C→A 10km, A→B 5km를 거쳐 정해진 요청시각 전에 배달 가능하다. 다음 요청은 A=2, B=2개이고 추가 도착·손실·수리는 없다. baseline은 A에 두 개 전부 하차, 제안은 A에 한 개, B에 한 개 하차. C→A→B의 동일 차량 경로를 두 팔 모두 사용한다.

| 계산 | 기준 | 재배치 제안 |
|---|---:|---:|
| 요청 직전 A/B 가용량 | 3 / 1 | 2 / 2 |
| 즉시 미충족 컨테이너 수 | 1 | 0 |
| 요구 충족률 | 3/4=75% | 4/4=100% |
| 빈 container-km | 2×10+0×5=20 | 2×10+1×5=25 |
| truck-km | 15 | 15 |
| 충족 후 남은 가용량 A/B | 1/0 | 0/0 |

제안이 shortage를 1개 낮추지만 EKM이 5개·km 증가한다. 같은 truck-km에서도 trade-off가 실제로 발생하므로 테스트의 정답으로 유용하다. 전체 F를 4로 유지하고 충족된 자산은 laden 상태로 옮긴다. 이 예시는 비용·OTIF·실제 lane 개선을 입증하지 않고 지표 및 보존 검산만 한다.

두 번째 합성 검산: 100 episode 중 시각 1에 20개 복귀, 10개 확정손실, 시각 2에 남은 70개 중 35개 복귀하고 나머지 35개는 종료 검열. AJ로 F_R(2)=0.20+0.70×(35/70)=0.55, F_L(2)=0.10, S(2)=0.35. 원 관측 코호트와 일치한다. 경쟁손실 10개를 검열로 취급하는 단순 KM 복귀 확률과 같을 필요가 없다. 테스트는 실제 분포 추정 결과가 아니라 구현의 정확한 단위 테스트다. 근거: https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html .

### 5.6 검증 및 기각조건

첫째, 외부 자료의 한계를 구분한다. TfL 등의 역사적 ID 자료에서 ID 연결·기간별 검열·기간 외 예측을 검증한다. 실제 손실/수리/미충족 요구/운행 km는 그 자료로 확인할 수 없다. MARO 및 위 합성 경로로 보존과 shortage/이동 지표를 검산한다. 실제 RTI 현장 사건자료의 홀드아웃에서 별도로 복귀 확률 F_R(h), 수리중 수량, 확정손실 누계를 검증하기 전에는 외부 물리 타당성 승인 금지다.

둘째, 다음 조건이면 채택하지 않는다. 여기서 미충족/거리의 허용 마진은 시험 이전에 정한 계약값을 사용한다.

- 상태보존, 이중 할당, 정보 경계, 차량 법규, 기존 blocked-work-order 조건 중 하나라도 위반.
- 같은 F와 c를 쓰는 B2가 hold-out에서 A0/R0의 부족을 개선하지 않거나, 사전 한도를 넘겨 EKM·비용·OTIF를 악화시킴.
- F가 다른 B1/B3가 같은 목표 서비스 수준에서 필요한 물리 fleet 및 운송/수리 비용을 고려할 때 기준 대비 Pareto 개선 또는 사전에 인정한 trade-off를 보여주지 못함.
- 복귀·수리분포의 표본 외 보정이 사전 기준을 통과하지 못하거나, 계획상 충분하다고 예측한 보유량이 실제 hold-out에서 반복해서 서비스 목표를 미달.
- 부족 감소가 요청을 생성하지 않거나 종료 이후로 밀어낸 결과이거나, 원 지각 장부가 미완결 주문의 비용을 누락하는 효과에만 의존.
- 수리 대기 모형의 이득이 실제 수리용량과 작업대 점유 데이터를 이용한 검사에서 사라짐.

개선 방향을 확증하는 충분한 자료가 없거나 짝 차이 신뢰구간이 넓어 판단이 불확실하면 기각(명확한 역효과)과 보류(증거 불충분)를 구별한다. 한 번의 synthetic 테스트에서 통과해도 실측 validation의 대체가 아니다. 관련 근거: https://doi.org/10.1016/j.ijpe.2022.108509 ; https://doi.org/10.1016/j.ejtl.2024.100147 ; https://doi.org/10.1016/j.ejor.2025.10.044 .

## 6. 최근 동향이 바꾸는 우선순위와 한계

2021–2026의 근거를 정리하면 2022년에는 데이터 부족 상황의 서비스 제약과 EPCIS 2.0, 2023년에는 검열자료 예측 보정, 2024년에는 예측·목표재고·재배치의 통합 및 재처리 자원의 제약, 2026년에는 실제 항공 수리용량 연계·반납 확인의 현장 연구가 구체적 참고점이다. 이 연도별 흐름은 본 조사에서 확인한 대표 연구를 묶은 것이며 전체 학계의 연도별 연구량·합의 또는 최신 논문 전수조사가 아니다. 출처: https://doi.org/10.1016/j.ijpe.2022.108509 ; https://ref.gs1.org/standards/epcis/2.0.0/ ; https://doi.org/10.1093/jrsssb/qkac004 ; https://doi.org/10.1016/j.ejtl.2024.100140 ; https://doi.org/10.1007/s10729-024-09664-9 ; https://doi.org/10.3390/aerospace13070620 ; https://doi.org/10.1093/jcr/ucag007 .

확립된 것은 상태별 자산 보존, 경쟁위험에서의 누적발생확률, 명시적인 가정 아래 수리 대기열의 정상상태 계산 및 표본 외 검증의 필요성이다. 조건부 근거는 각 논문의 모델 비교 및 사례 결과다. 아직 논쟁적이거나 미확인인 것은 타 분야 수치의 RTI 직접 전이, iid 가정 아래 통계 보장을 공간·시간 상관이 큰 자동차 판에 그대로 쓰는 것, 분포를 더 복잡하게 만들거나 ML을 사용하면 반드시 물류 지표가 개선된다는 주장이다.

구현 순서 제안: (1) 계측 및 보존 테스트, (2) 경쟁위험 기반 복귀/손실 추정과 수리 자원 제약, (3) 초기 가용량 최대 부족 경로 및 위치별 목표 구간, (4) 고정 fleet로 반환정책 비교, (5) fleet와 수리/반환 정책의 통합 Pareto 비교, (6) 봉인한 자동차 판과 실제 태그 자료에 대한 검증. 공개 자동차 원시 로그가 없는 한 물리적 fleet 정답은 not found이며 본 보고서는 검증 설계와 유사 분야의 방법 근거를 제공한다.

## 7. 최종 표: 이 시각이 우리 사례에 바꾸는 것 → 출처

| 변경 권고 | 지원하는 근거 원문 |
|---|---|
| 단순 수리시간 대신 유한 수리대기열과 구매·수리능력의 대체효과를 비교 | Kouki et al. (2026) https://doi.org/10.1016/j.ejor.2025.10.044 ; Chen et al. (2026) https://doi.org/10.3390/aerospace13070620 ; Rickers & Sahling (2024) https://doi.org/10.1007/s10729-024-09664-9 |
| 확정 영구이탈과 우측검열을 구별, 실제 복귀확률과 residual dwell을 추정 | Putter et al. (2007) https://doi.org/10.1002/sim.2712 ; Therneau et al. (2024) https://cran.r-project.org/web/packages/survivalVignettes/vignettes/tutorial.html |
| 시간순 최대 부족 및 위치별 목표 구간 도입, 고정 fleet 비교 후 sizing과 routing 통합 | Cavagnini et al. (2024) https://doi.org/10.1016/j.ejtl.2024.100140 ; Liang et al. (2024) https://doi.org/10.1016/j.ejtl.2024.100147 |
| 빈 자산 공급을 과거 출하·실제 반환·회전시간과 연결하고 수송능력을 경쟁 자원으로 처리 | Xiang et al. (2024) https://doi.org/10.1016/j.cie.2024.110032 ; Liang et al. (2024) https://doi.org/10.1016/j.tre.2024.103603 |
| 서비스 목표를 표본 외에서 검증하고 ML coverage 방향·가정 확인 | van der Laan et al. (2022) https://doi.org/10.1016/j.ijpe.2022.108509 ; Candès et al. (2023) https://doi.org/10.1093/jrsssb/qkac004 |
| 발생시간·기록시간을 별개로 두고 공개 태그 유사 자료로 계측 검증 | GS1 (2022) https://ref.gs1.org/standards/epcis/2.0.0/ ; TfL https://cycling.data.tfl.gov.uk/ ; Hong et al. (2026) https://doi.org/10.1093/jcr/ucag007 |
| 부족과 빈 컨테이너-km를 별도 측정, 독립 hold-out 및 합성 정답 검사 후에만 채택 | MARO CIM https://github.com/microsoft/maro/blob/master/docs/source/scenarios/container_inventory_management.rst ; Liang et al. (2024) https://doi.org/10.1016/j.ejtl.2024.100147 ; 실제 자동차 tagged return-loop 검증 원시자료: not found |

