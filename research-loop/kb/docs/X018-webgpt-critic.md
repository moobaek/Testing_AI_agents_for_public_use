---
id: X018-webgpt-critic
question_id: X018
domain: dispatch-loading
source: webgpt-critic
title: 최악 지연 보장과 서비스 곡선
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #18 — 경험적으로 정한 최대대기 규칙이 아니라 보장 가능한 최소 운송 서비스와 불가능한 조건을 구분해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X018 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X018 비판 연구보고서 — 결정론적 네트워크 계산법(DNC)이 상류 운송 보증에 실패하는 조건

작성일: 2026-11-28 (KST). Deep Research 미사용. GitHub 플러그인으로 master의 기존 종합편을 읽고, 일반 웹 검색, 원문 확인, 독립 정수 전수시험을 수행했다.

## 0. 결론: 최대 대기 가드 대체는 현재 기각

DNC 자체의 정리가 틀렸다는 결론이 아니다. 정리가 전제하는 서버와 흐름을 실제 운송에서 구현했다는 증거가 부족하다. 특히 최대 대기 가드는 오래 대기한 화물을 *선택하는 정책*이고 DNC는 어떤 정책이 실제로 제공하는 *최소 서비스의 명제*이다. 같은 물리 자원·외부 수요에서 가드를 제거하면 오히려 곡선의 전제인 공정성/최소 서비스가 사라질 수 있다. 이 명제는 본 연구의 정책적 해석이다. 수학적 근거: Le Boudec & Thiran (2001), Springer LNCS 2050, https://leboudec.github.io/netcal/ .

이번 비판편은 기존 보고서에서 수행한 정상/장기 휴식 및 LIFO 기아 예제를 복사하지 않는다. 새로 확인한 실패는 다음과 같다.

| 반대 증거 | 증거 성격 | 판정 |
|---|---|---|
| 틱 안의 서비스와 도착 사건 순서를 잘못 정의 | 본 연구 전수시험 | 정상 894개 중 543개, 단일 누락 4,470개 중 1,279개가 잘못된 계약의 복합 검사 실패 |
| 순서를 보정한 정수 계단형 모델 | 본 연구 전수시험 및 유도 | 위 총 5,364개 모두 통과; 그러나 단일 누락에 대한 120분 SLA는 실제 반례로 불가능 |
| 개별 짧은 장애만 제한 | 구성적 반례 | 모든 인도 슬롯을 장애가 덮으면 양의 장기 서비스 보장 불가 |
| 동일 트랙터의 두 단계 예약을 중복 계산 | 본 연구 추적 | 정상 120분 상한을 실제 135분 지연이 초과; 외견상 별도 트레일러가 있어도 해결되지 않음 |
| 학술 정적 우선순위 잔여 서비스 정리의 가정 오류 | 확립된 문헌 반례 | Roux, Quinton & Boyer (2022), ECRTS, §10.2, https://doi.org/10.4230/LIPIcs.ECRTS.2022.5 |
| 비FIFO 조절기, 비이상적 시계, 순환 의존 | 문헌상 조건부 불안정 정리 | https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1145/3392145 ; https://doi.org/10.1137/S0097539703426805 |
| 실제 자동차 밀크런의 시간 변동 및 동기화 붕괴 | 실측 기반 모형 연구, DNC 직접 반증은 아님 | https://doi.org/10.1002/nav.22089 |
| TAKT 실제 판의 DNC 계약 및 경제적 효과 | not found | 공개 재현 가능한 결과 없음 |

결정: 인증층의 소규모 오프라인 연구는 허용하되 현재 기존 가드 삭제, 양의 서비스율 강제 설정, 평균값의 하드 상한 전환은 승인하지 않는다. 실제 운송에 대한 일반적인 반증 실험이나 DNC 채택 후 비용 악화의 공개 대조시험은 not found.

## 1. 중복 회피와 검증 범위

기존 종합편: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X018/webgpt.md (읽은 blob SHA b98d04e4ed309c24c8108cf865671544b67475e3). 이 편에서 이미 정리한 교과서, 규제, IR Spring, DiscoDNC/Nancy 및 예제는 여기서는 실패의 경계에 필요한 만큼만 언급한다.

새 근거의 중심은 ECRTS 2022의 실제 정리 오류 발견, 2020 시계 불안정, 2022/2023 물류 실측 기반 동기화 연구, 2026 납기 불확실성 연구, 독립 계산기 비교, FIFO 정확 최악값의 복잡도, PANCO 및 NetCalBounds이다. 검색어: network calculus formal link RTA errors static priority, nonideal clocks regulators, FIFO instability adversarial queuing, exact worst-case FIFO tandems, trade-off accuracy tractability, network calculus tools pessimism, automotive transport synchronization instability, milk run uncertain due dates, PANCO, NetCalBounds.

지정 시드 원전 확인:
- https://leboudec.github.io/netcal/ : 저자 공개 교과서 안내 페이지 확인.
- https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/html/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.html : 직접 HTML 열기는 cache miss, 검색 색인 확인 후 출판사 상세 페이지 https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECRTS.2026.6 및 PDF https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.pdf 를 직접 열어 §6.2 및 표 2 확인.
- https://arxiv.org/abs/2305.18036 : 저자 원고 초록 직접 열기 확인, 최종 출판 초록 https://doi.org/10.1016/j.peva.2024.102443 대조. 기존 편의 Spring 상세 증명을 다시 옮기지 않는다.

원문 확인 제한: ECRTS 2022/2026, Zhou 등 IEEE 저자본, Klug의 공개 PDF는 텍스트 본문을 열고 관련 부분을 찾았으나 페이지 이미지 요청은 cache miss였다. Klug의 Wiley 직접 열기도 실패하여 EconStor 저자 논문 공개본으로 보완했다. 일부 ACM/IEEE/Elsevier 자료는 초록/색인과 저자 공개 문서 범위만 확인했다. 원문 전체를 확보하지 못한 자료의 세부 수치 또는 실제 코드 재빌드는 not found로 남긴다. 본 조사에서 실제 엔진의 소스 수정·정책 실행은 하지 않았다. 형식 검증 논문의 artifact도 실행하지 않았다.

증거 구분:
- 확립: 명시된 가정을 만족할 때 증명된 명제, 특정 반례 또는 공식 법문.
- 관측: 논문의 해당 사례·비교 실험, 외삽 금지.
- 설계 가정/자체 실험: 이번 연구에서 만든 값과 모형. 출처는 본 파일 §6의 수식/코드이며 외부 실측 수치가 아니다.
- 논쟁/미검증: 실제 물류의 일반성, 경제적 유용성, 증명 가능한 자원 계약. 불확실한 값을 정답으로 등록하지 않는다.

프로젝트 내부 근거: 00-PROJECT-BRIEF.md, 2026-11-28, 잠정 내부 수치; 공개 URL not found. 한 틱 30초, Leipzig 24,780틱; 기존 장부, 작지, 정시율 분모, 법 준수 판정, 같은 시드의 비교 계약은 모두 보존한다. 다른 판까지 같은 운전 법제를 일반화하지 않는다.

## 2. 첫 번째 실패군 — 관측량과 보장량이 서로 다른 문제

### 2.1 도착량과 완료량을 바꾸면 계약이 좋아지는 착시

최소 정의(Le Boudec & Thiran, 2001, https://leboudec.github.io/netcal/ ; Roux et al., 2022, https://doi.org/10.4230/LIPIcs.ECRTS.2022.5 ):

$$A_f(t)=\sum_{j\in f:a_j\le t}q_j,\quad D_f(t)=\sum_{j\in f:c_j\le t}q_j.$$

f는 품목/자격/목적지/경로가 명확한 흐름, a_j는 원래 외부 운송요청 공개시각, c_j는 해당 단계 인도 완료시각, q_j는 동질적인 운송단위 U. t는 틱 또는 분, 모든 수식에서 동일 시간 단위를 사용한다. D는 출발량·이동거리·예약량이 아니다. 단계 1 인도량이 다음 단계의 동일 화물 도착량일 때에만 직렬 연산의 동일 U로 이어진다. 생산 투입품과 산출품, 품목 A와 B를 암묵적으로 합산하면 안 된다.

$$A(t)-A(s)\le\alpha(t-s),\quad \alpha(0)=0,\ \alpha(u)=b+ru\ (u>0).$$

b[U]는 버스트, r[U/시간]은 지속 요청률 상한이다. 반대 사례: 외부 A에서 burst 10 U가 발생했는데 출고 가능 2 U만 큐에 등록해 내부 A'의 b=2라고 하면 실제 고객의 8 U 대기는 분석에서 사라진다. 10과 2는 본 연구 가상 반례 값이다. A'의 계약이 맞더라도 A에서 c까지의 보증은 아니다. 수요를 선행 조절하는 팔을 추가하려면 그 조절기에서 발생한 대기까지 포함해야 한다. 외부 수요를 강제로 줄이는 것은 본 비교에서 금지한다.

초기 Q0가 있는데 A(0)=D(0)=0으로 새로 설정하면 미결량이 삭제된다. 초기 화물의 원래 a_j, 나이, 위치를 보존하고 경계에서 Q0를 초기 작업량으로 넣어야 한다. 관측 이력에서 얻은 최대창 $\widehat\alpha(u)=\max_{s:s+u\le H}(A(s+u)-A(s))$는 그 이력에만 유효하다. 미래 수요 규칙 또는 별도로 입증된 최대 허용 변동 없이는 하드 포락선이라고 부를 수 없다. 외부 주문의 하드 상한/초기 상태 자료: not found.

### 2.2 총량이 맞아도 조립 결품은 지속될 수 있다

자체 반례: 필요한 부품 X,Y가 각각 1개인 조립 주문이 있다. 운송 큐의 X,Y가 각각 1개이고 총량은 2 U. 매 기회에 다른 X 주문을 보내면 누적 D_total이 늘어도 Y는 입고하지 않을 수 있다. 조립 가능 배치수의 필요조건은

$$n_{\rm batch}(t)\le \min_{i:m_i>0}\left\lfloor I_i(t)/m_i\right\rfloor,$$

I_i는 가용 재고 [품목 i의 수량], m_i는 1 배치당 필요 수량 [품목 i 수량/배치]. 설비 자유, demand, 품질 등 다른 조건도 필요하다. 이 식은 정의에서 유도한 필요조건이다(내부 00-PROJECT-BRIEF.md, 공개 URL not found). 총량 서비스의 수평거리로 작지 완성 지연을 보장할 수 없다. DNC의 동질 흐름 가정과 FIFO 의미는 https://doi.org/10.4230/LIPIcs.ECRTS.2022.5 에서 확인한다.

차량-시간을 서비스 U로 쓰는 것도 같은 문제를 가진다. 빈 회송, 법정 휴식, 연결 대기, 부분 적재가 포함되면 그 시간이 실제 어느 품목의 가용 재고 증가를 보장하는지는 별도 증명 대상이다. 실제 품목별 완료 변환계수: not found.

### 2.3 정차 이후 적재가 다시 불가능해지는 반례

모델 제안: 트랙터 = 견인·이동 및 자체 축하중; 트레일러 = 적재 공간·킹핀/축 반력·연결 상태; 화물 = 치수·질량·무게중심·순서·품목; 기사 = 운전·휴식 상태; 정차 = 집배송, 접근성, 도크 예약 및 가용성. 구별하지 않고 트럭 수 × 적재량을 계산하면 트랙터가 분리된 적재 트레일러 또는 하역 불가능한 화물까지 용량에 포함할 수 있다.

EU Directive 2014/47/EU Annex III, 2014, OJ L127, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0047 는 최대 허용 축하중과 필요한 최소 축하중을 함께 고려하도록 명시한다. 본 연구 단순 반력 예: 트레일러 킹핀 x=0, 축군 x=10 m, 공차 4 t의 중심 x=5, 전방 화물 4 t at x=0, 후방 화물 6 t at x=10이라고 가정한다. 정적 모멘트 평형에서 질량 상당 반력은

$$K=\sum_j m_j(1-x_j/l),\quad F=\sum_j m_j x_j/l,\quad K+F=\sum_j m_j.$$

l[m]은 지지점 거리, m_j[t]는 공차 또는 화물 질량, K,F[t 상당]은 킹핀·트레일러 축군 반력. 처음 K=6,F=8, 총 14 t. 앞 화물을 내리면 K=2,F=8, 총 10 t. 예시 계약의 최소 킹핀 반력 3 t가 있다면 총량이 줄었어도 다음 주행 불가. 3 t는 법적 한계가 아닌 가상 차량의 설계 제약이다. 실제 차량은 트랙터 차축까지 반력 전달 및 법제/제조사 제원을 확인해야 한다. 실제 판의 축하중·트레일러 위치 제원: not found.

정차마다 집하/하차 순서, 재적재 허용 여부, 축하중, 화물 고정, 연결·기사·시간창·경로 검증을 통과한 다음 구간만 서비스 기회로 센다. 단순 필요조건 $\sum q_j\le C$는 충분하지 않다. 복잡 적재 제약의 기존 연구: Pollaris et al. (2015), OR Spectrum 37, 297–330, https://doi.org/10.1007/s00291-014-0386-3 (기존 편과 중복되는 필수 근거). DNC가 실제 적재 가능성을 자동 판정한다는 근거: not found.

## 3. 두 번째 실패군 — 존재하지 않는 서비스를 곡선으로 만드는 문제

### 3.1 필요한 정리와 조건

일반 서비스 곡선 $\beta_i$의 계약은

$$D_i(t)\ge(A_i\otimes\beta_i)(t),\quad(f\otimes g)(t)=\inf_{0\le s\le t}\{f(s)+g(t-s)\}.$$

strict curve는 연속 backlog 구간의 최소 서비스 증가량을 직접 제한한다. 일반 curve와 동일한 조건이 아니다. 연속시간 정리를 이산 사건으로 옮길 때 구간 열림/닫힘 및 작업 완료의 관측시점을 먼저 정의한다(§6). 순차적·무손실 동일 흐름에서 A_{i+1}=D_i이고 각 서비스 계약이 실제로 성립하면 단조성 및 결합법칙으로

$$D_2\ge D_1\otimes\beta_2\ge A\otimes(\beta_1\otimes\beta_2).$$

$\beta_i(u)=R_i[u-T_i]_+$, R_i[U/시간]>0, T_i[시간]>=0인 경우

$$\beta_{12}(u)=\min(R_1,R_2)[u-T_1-T_2]_+.$$

유도: u>T1+T2이면 남은 시간 x=u-T1-T2를 두 선형 부분에 배분하는 infimum은 더 작은 기울기에 전부 할당할 때 얻어진다. u<=T1+T2이면 두 항을 모두 0으로 만들 수 있다. B와 가상 지연 W는 각각 수직 및 수평 거리:

$$B_{\max}=\sup_{u\ge0}[\alpha(u)-\beta(u)],\quad W_{\max}=\sup_{u\ge0}\inf\{w\ge0:\alpha(u)\le\beta(u+w)\}.$$

R=min R_i, T=sum T_i, r<=R이면 B<=b+rT, W<=T+b/R; r>R이면 무한 시간축에서 둘 다 발산한다(유한 실행은 별도). r=R도 총량 상한이 가능하나 회복 여유는 없다. FIFO/개별 ID 보장 없이 W를 개별 운송 지연으로 해석하지 않는다. 근거: Le Boudec & Thiran (2001), Springer LNCS 2050, https://leboudec.github.io/netcal/ ; Roux et al. (2022), ECRTS §10, https://doi.org/10.4230/LIPIcs.ECRTS.2022.5 .

### 3.2 공유 자원: 잔여 서비스가 0일 수 있다

엄격한 전체 서버의 하한이 R[u-T]_+, 경쟁 흐름 X가 같은 U의 b_X+r_X u 도착 상한을 갖는 단순 blind multiplexing에서 보수적인 잔여 하한은

$$\beta_f(u)=[R[u-T]_+-b_X-r_Xu]_+.$$

R>r_X이면 후보 잔여 곡선 $\beta_f(u)=(R-r_X)[u-(RT+b_X)/(R-r_X)]_+$; R<=r_X이면 위 추정에서 양의 장기율을 얻지 못한다. b_X는 경쟁 버스트, r_X는 경쟁률. 이 유도는 blind 잔여 서비스 정리의 해당 전제, 동일 작업량, 해당 서버 입력의 경쟁 포락선이 맞다는 조건에 한한다. 경쟁의 이미 쌓인 backlog, 서비스 종류, nonpreemptive blocking이 별도라면 정리를 다시 적용해야 한다. 근거: Le Boudec & Thiran, 2001, https://leboudec.github.io/netcal/ .

가상 값 R=6 U/h, T=1h, r_X=5 U/h, b_X=3 U이면 잔여 R'=1 U/h,T'=9h. 관심 흐름 b=2 U,r=0.5 U/h의 지연 상한 11h. X의 r_X=6이면 이 방식은 양의 하한을 제공하지 않는다. 작은 r_f가 곧 서비스 보장을 뜻하지 않는다. 유효한 예약이나 경쟁 상한을 늘려야 개선될 수 있다.

또 다른 오류는 교차 수요가 같은 차량에서 반복 경쟁하는데 각 단계에 같은 예약 시간을 독립적으로 부여하는 것이다. 트랙터 v의 시간 구간 I에 대해 예약들의 실제 점유시간 합이 $|I|$를 넘으면 안 된다. 각 시점의 배정 지시자 $z_{iv}(t)\in\{0,1\}$는 $\sum_i z_{iv}(t)\le1$이다. 차량 외에도 기사·트레일러·도크의 각각의 자원 충돌을 체크한다. 공유 관계와 동시 예약 증명이 없다면 min-plus 자체는 맞더라도 그 입력은 허구이다. PMOO/SFA 등 교차 흐름 계산은 실제 예약 feasibility를 대체하지 못한다.

### 3.3 장애 시간 상한과 장애 빈도 상한은 다른 명제

계획 단계: 공표된 교대, 예약 도크, 법적 누적 운전/휴식의 초기 조건, 확정된 중단, 계약상 복구·대체 자원 및 상한만 사용한다. 배차 단계: 관측된 위치, 실제 연결, 남은 작업의 보수적 상한, 도크/기사 상태, 현재 공개된 수요를 갱신한다. 사후 복구시각을 배차에 누출하지 않는다.

연속 작업의 설명용 조건: 모든 backlogged 구간 길이 u에서 물리적으로 서비스 가능한 시간이 $[u-U(u)-p]_+$ 이상이라고 증명되었다면, $U(u)\le L+\rho u$ (L,p[시간], 0<=rho<1)일 때

$$\beta_{\rm work}(u)=C[(1-\rho)u-L-p]_+,$$

C[작업 U/시간]은 실제 제공 가능한 최소 작업률, p[시간]은 해당 계약에 포함되지 않은 비선점 초기 잔여 작업 상한. 즉 R=C(1-rho),T=(L+p)/(1-rho). 이미 장애에 포함된 p를 중복 차감하지 않는다. 이는 연속 작업량 모델의 대수적 유도이며, 팔레트 인도 완료는 정수화·운행·하역을 반영한 추가 증명 대상이다. p_max가 개별 운행의 최악 소요라고 해서 정차 후마다 발생하는 모든 손실을 한 번의 p로 처리할 수 없다.

반례: 45분마다 예정 인도 이벤트가 있는데 각 이벤트를 15분짜리 도크 중단이 정확히 덮는다. 개별 장애 최대 15분, 시간 비가동률 1/3이라는 가정 아래서도 모든 인도 기회를 놓치고 D=0이다. 15/45분은 자체 구성 값이다. 빈 시간에서 작업을 유체처럼 계속 진행할 수 없으므로 위 식을 인도량에 적용할 수 없다. 슬롯을 놓친 후 다음 기회까지 기다리는 고정 달력 모형이 필요하다. 비선점으로 끊긴 운행이 매번 재시작되는 경우도 같은 위험이다. 유효 계약은 장애 빈도·동시성·회복 기회 또는 보장 완료 간격까지 포함해야 한다.

법정 최대 운전시간은 최소 운행시간이 아니다. EU Regulation (EC) 561/2006 Art.6–8 (법문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng ; EU 공식 설명 https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ). 기존 판의 540/1080/90/1320틱은 내부 설정 그대로 유지. 법문 예외 및 주간 누적 검사는 기존 법 모듈에 맡긴다. 이번 직접 EUR-Lex 접속은 JS 확인 페이지에 막혔으므로 기존 편에 이미 확인된 조문 이상으로 법 해석을 확장하지 않는다. 법에 맞는 조합이 하나도 없으면 R>0을 임의로 넣지 않고 NOT_CERTIFIED를 반환한다. 실제 장애 빈도/상한·최악 교통시간: not found.

## 4. 제3의 실패군 — 수학 문헌에서 확인된 반대 증거

### 4.1 출판된 우선순위 정리도 경계 가정이 잘못될 수 있다 (핵심 신규 근거)

Pierre Roux, Sophie Quinton, Marc Boyer (2022), A Formal Link Between Response Time Analysis and Network Calculus, ECRTS, LIPIcs 231, 5:1–5:22, https://doi.org/10.4230/LIPIcs.ECRTS.2022.5 . 원문 §10.2와 각주 11: https://drops.dagstuhl.de/storage/00lipics/lipics-vol231-ecrts2022/LIPIcs.ECRTS.2022.5/LIPIcs.ECRTS.2022.5.pdf . 저자들은 NC와 RTA의 정의를 Coq로 연결하는 과정에서 2018 교과서의 정적 우선순위 관련 정리 7.6이 잘못되었다고 보고했다.

반례 구조를 재서술한다. 계단 $s_d(t)=\mathbf1\{t\ge d\}$, 흐름 1이 흐름 2보다 높은 우선순위일 때 $A_1=s_2,A_2=s_1,D_1=s_4,D_2=s_2$, aggregate strict service $\beta=s_2$를 사용한다(논문의 각주). 즉 같은 시점에 낮은 우선순위 완료와 높은 우선순위 도착이 일어나면서 구간 경계의 뜻이 중요해진다. 시간 및 작업량은 정규화된 모형 단위이다. 처음에는 가정의 구간 [s,t]를 (s,t]로 강화했으나, 그것도 RTA의 우선순위 정의와 동치가 아니게 되었다. 최종적으로 aggregate service curve의 추가 성질(그 논문의 cumulative curve 집합 C)을 요구하는 방식으로 NCCoq 정리를 수정했다. 모든 NC 정리가 틀렸다는 주장이 아니며, 이 특정 정리와 정의에서 발생한 오류다.

같은 논문 §10.1은 NC의 흐름 간 FIFO 정의에서 개별 task 내부 순서를 직접 볼 수 없다는 점을 명시한다. 작업 ID와 시각을 추적하지 않는 총량 로그만으로 개별 작업 FIFO를 증명할 수 없다는 직접 경고다. 증명 재현 artifact: https://doi.org/10.4230/DARTS.8.1.3 . 이번 실행 not found(실행하지 않음).

우리 적용: 도착/완료가 같은 tick인 경우, 도크 인도/작지 release/기사 휴식 시작의 동시 사건 우선순위를 명시한 기준 테스트가 없으면 상한을 배포하지 않는다. §6은 이 문헌의 특정 반례를 복제한 것이 아니라 자체 tick 경계 반례이다.

### 4.2 비FIFO와 조절기 — 작은 상류 지연이 후단 무한 대기로 바뀔 수 있다

Ludovic Thomas & Jean-Yves Le Boudec (2023 preprint/ITC, 2024), Network-Calculus Service Curves of the Interleaved Regulator, Performance Evaluation 166, 102443, https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1016/j.peva.2024.102443 . 지정 원전의 음성 결과: aggregate FIFO가 깨진 선행 시스템 뒤에 IR을 두면 shaping-for-free 조건을 이용할 수 없으며 지연이 무한히 커질 수 있다. 동일 계약 r인 흐름이 적어도 네 개일 때 일반적인 IR 서비스 곡선의 장기율 상한은 3r에 묶인다는 원고의 결과도 있다. 전체 입력의 허용 장기율은 nr(n>=4)>3r일 수 있으므로 모든 허용 입력에 유효한 유한 지연을 확보할 만큼 높은 곡선을 얻지 못한다. 이는 그 IR 구조의 수학적 제한이다. 3r, 4개는 원문의 조건이며 트럭 수의 임계값이 아니다.

대안의 반대 조건: aggregate FIFO, 원래 계약으로 재조절, 논문에 명시한 조건이 갖춰지면 shaping-for-free가 성립한다. 그러나 원래 order가 다품목이고 화물이 아직 준비되지 않아 head-of-line을 막는 운송 큐는 IR과 동일하다고 단정할 수 없다. 물류에 동일한 Spring이 재현됐다는 자료: not found.

Ehsan Mohammadpour & Jean-Yves Le Boudec (2022, online 2021), On Packet Reordering in Time-Sensitive Networks, IEEE/ACM Transactions on Networking 30(3), 1045–1057, https://doi.org/10.1109/TNET.2021.3129590 ; 공개 원고 https://arxiv.org/abs/2008.03075 . 무손실 네트워크에서는 적절한 재정렬 버퍼가 최악 지연/지터를 늘리지 않는 조건이 있지만, 손실이 있으면 timeout만큼 악화할 수 있다. RTO는 추월당한 패킷이 자신보다 늦게 발행된 패킷보다 늦게 도착한 시간차의 최댓값[시간], RBO는 추월된 데이터의 양[byte]을 나타내는 지표다(정밀 정의 원문 §III–IV). 기존 순서로 재정렬할 수 있다는 사실만으로 분실·미집하 화물의 지연을 0으로 만들 수 없다. TAKT에서는 timeout을 이유로 미결 수요를 삭제하지 않는다. 화물 재정렬에 대한 공개 실험: not found.

### 4.3 시계·경계 및 순환 의존

Ludovic Thomas & Jean-Yves Le Boudec (2020), On Time Synchronization Issues in Time-Sensitive Networks with Regulators and Nonideal Clocks, Proceedings of ACM Measurement and Analysis of Computing Systems 4(2), art.27, https://doi.org/10.1145/3392145 ; https://arxiv.org/abs/2002.04269 . 저자들은 비동기 시계에서 오차를 무시한 per-flow/IR 조절기가 불안정해질 수 있음을 보였다. 동기화 상황에서도 IR에 대한 불안정 예를 제시했다. 단일 가상 시계를 쓰는 TAKT 내부에는 하드웨어 시계 오차를 무조건 추가할 이유가 없다. 그러나 외부 도크 예약·운전자 기록·실측의 시간 단위와 반올림이 서로 다르면 같은 종류의 시간 가정 위험을 검사해야 한다. 실제 시계 오차/동기화 상태 not found. 이번 틱 오류는 clock drift 실험이 아니라 이벤트 경계 실험이다.

Ludovic Thomas, Jean-Yves Le Boudec, Ahlem Mifdaoui (2019), On Cyclic Dependencies and Regulators in Time-Sensitive Networks, IEEE RTSS, pp.299–311, 저자 공개본 https://ludoinspace.github.io/files/2020-04-02-on-cyclic-dependencies.pdf (초록 및 검색 색인 확인). 순환 의존은 지연 상한을 크게 키우거나 전역 안정성 검증을 어렵게 한다. 공급망에서는 같은 트랙터 복귀, 빈 용기 반환, 공유 도크, 다운스트림 결품이 다음 상류의 자원 이용 가능성을 결정할 수 있다. 이 관계는 단순 직렬 흐름 합성만으로 제거되지 않는다.

Rajat Bhattacharjee, Ashish Goel, Zvi Lotker (2005), Instability of FIFO at Arbitrarily Low Rates in the Adversarial Queueing Model, SIAM Journal on Computing 34(2), 318–332, https://doi.org/10.1137/S0097539703426805 . 적대적 큐잉 모형에서 임의로 낮은 주입률에서도 FIFO 불안정 네트워크가 존재한다. 이 모형의 주입률은 링크 용량 대비 적대적 트래픽 제한이고 네트워크 크기와 함께 해석한다. 실제 트럭 이용률에 숫자를 그대로 전이하지 않는다. 반대 방향 조건도 있다: Zvi Lotker, Boaz Patt-Shamir, Adi Rosén (2004), New Stability Results for Adversarial Queuing, SIAM Journal on Computing, https://doi.org/10.1137/S0097539702413306 에서 최대 경로 길이 d에 대해 주입률이 1/d 미만이면 FIFO 안정성에 대한 충분조건을 보인다. 이것은 그 모형의 정리이지 모든 물류판 안정성 조건이 아니다.

따라서 판 전체에서 r<R, FIFO라고만 표시한 뒤 안정성을 결론내지 않는다. 순환 의존을 자원 예약으로 절단하거나, 별도의 전역 안정성/고정점 증명을 확보한다. 모든 물류판에 적용 가능한 최악 지연 고정점과 실제 수치: not found.

## 5. 계산 복잡도·보수성과 확률적 운송 연구의 반대 증거

### 5.1 정확한 상한과 실용적인 상한은 다르다

| 문헌 | 부정적 결과 또는 한계 | 적용 범위·URL |
|---|---|---|
| Anne Bouillard, Giovanni Stea (2012), ValueTools, Exact Worst-case Delay for FIFO-multiplexing Tandems | 정확한 최악값은 복수 LP 최대화로 계산 가능하지만 LP의 수와 크기가 tandem 길이에 따라 지수 증가 | FIFO, 오목 구간선형 arrival/볼록 구간선형 service. https://eudl.eu/doi/10.4108/valuetools.2012.250090 |
| L. Bisti, L. Lenzini, E. Mingozzi, G. Stea (2012), Real-Time Systems, Numerical analysis of worst-case end-to-end delay bounds in FIFO tandem networks | LUDB도 실제 최악값보다 클 수 있어 별도 하한 계산으로 간격 확인; 정확/근사 알고리즘 지수적 | https://doi.org/10.1007/s11241-012-9153-1 ; https://arpi.unipi.it/handle/11568/189754 |
| Anne Bouillard (2022), Performance Evaluation 153, 102250 | 다항시간 LP 절충은 더 큰 망에 적용할 수 있지만 지수 LP와 같은 정밀도는 아님 | https://doi.org/10.1016/j.peva.2021.102250 ; https://arxiv.org/abs/2010.09263 |
| Boyang Zhou, Isaac Howenstine, Siraphob Limprapaipong, Liang Cheng (2020), IEEE Access, A Survey on Network Calculus Tools for Network Infrastructure in Real-Time Systems | 5개 공개 도구 비교와 OMNeT++ 실험. 큰 tandem에서 해석과 관측 최대 사이 차이 증가; 모의실험 최대는 실제 최악값의 증명이 아님 | https://doi.org/10.1109/ACCESS.2020.3043600 ; https://ieeexplore.ieee.org/ielaam/6287639/8948470/9293318-aam.pdf |
| Wlad Pesotsky, Eric Hermsen, Steffen Bondorf (2026), ECRTS 38th, 6:1–6:19 | 정교한 곡선으로 더 타이트한 값을 얻는 대신 계산 시간 증가. 표 2의 평균 실행시간만으로 실시간 deadline을 확정할 수 없음 | https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol375-ecrts2026/LIPIcs.ECRTS.2026.6/LIPIcs.ECRTS.2026.6.pdf |

Zhou 등의 §V에서는 10 스위치의 분석 13.7ms와 모의실험 10.2ms를 서술한다. PDF 자동 추출 그림 설명과 본문 수치가 일치하지 않아 그림의 수치는 독립 확인하지 못했다(페이지 이미지 cache miss). 따라서 본문 수치만 명시하고 보편적인 보수성 비율을 산출하지 않는다. 또한 모의실험이 극단적인 추적을 놓쳤을 수 있으므로 두 수치의 차이는 상한 오류의 증거가 아니다. 같은 글의 실제 비교는 같은 입력 모델을 사용한 네트워크 시험이지 제조 운송 시험이 아니다.

ECRTS 2026 표 2에서 8개 망의 평균 실행시간 범위(각 망 평균값의 최소~최대, ms):
- DiscoDNC TFA: 0.1273–0.7304; NCorgDNC TFA: 0.4851–3.8973.
- DiscoDNC SFA: 0.2317–10.0847; NCorgDNC SFA: 1.9350–24.2629.
- 논문 §6.2에서 평균 실행시간 증가 7.8190배 및 더 정교한 곡선으로 지연 상한 평균 47.5% 감소를 보고한다. 이는 각 도구 시험의 결과이지 TAKT의 계산 예산·보장률이 아니다. PMOO/TMA/LUDB의 해당 비교에서는 affine 입력 제한이 있어 같은 일반곡선 실험을 수행하지 않았다.
- 근거: 위 PDF p.6:14, 표 2, §6.2. 저자 공개 코드/원자료 링크 https://github.com/wlad-p/ECRTS2026-NCorgDNC-v3 . 우리 환경에서 재실행, p95/p99/max, 대형 실제 물류판 런타임: not found.

비판적인 방법 선택: 실제 최대값 W*는 알려지지 않을 수 있다. 실행 가능한 반례의 최대 지연 L<=W*, 증명된 상한 U>=W*라면 차이는 U-L이고, 상대 간격은 (U-L)/L(L>0)이다. 단순히 관측 최대가 상한보다 낮다고 정리를 검증했다고 하지 않는다. 반대로 실행 가능한 추적의 L이 업무 SLA를 넘으면 해당 허용집합을 포함하는 모든 안전 상한은 SLA를 넘는다. 실제 정책 선택에서 U가 쓸모없는 경우에는 보다 정밀한 계단/LP 또는 정확한 자원 예약으로 후보를 재평가한다.

### 5.2 자동차 운송의 실측 기반 반대 근거 (기존 편에 없던 두 자료)

Florian Klug (2023 권호, online 2022-11-24), Synchronization and stability in automotive transportation networks, Naval Research Logistics 70(2), 165–183, https://doi.org/10.1002/nav.22089 ; 원문 공개본 https://www.econstor.eu/bitstream/10419/287872/1/NAV_NAV22089.pdf . 독일 자동차 제조사의 바이에른 12개 밀크런 검토 후 한 노선 상세 분석, 차량 도착/출발의 약 1년 자료 및 별도 12개 JIS 공급사의 약 1개월 자료. §4.1 표 2와 동기화 모형 결과는 다음을 보여 준다(실측 통계와 모형 결과 구분).

| 항목 | 값/조건 | 해석 |
|---|---|---|
| OEM 계획 주기 | 7.85h | 고정 계획값이 실현 최대 간격은 아님 |
| 지역 밀크런 공급사 4곳 | 평균 7.81h, 표준편차 0.80h | 실측 기반 기간 통계, 최대/최소 보장 아님 |
| 지역/국내/국제 C 공급사 | 각각 67.2±18.0h, 153.6±85.0h, 204.0±177.0h | 해당 그룹의 평균±표준편차; 상류의 이질성 |
| 동기화 변동 조건 | 9% 사례에서 동기화 유지, 12% 사례에서 일부 위상 분리 | 모형 민감도 사례, DNC의 일반 임계값 아님 |

위 모든 값은 해당 원문 표 2 및 §4.1.2. 표의 ±는 표준편차이지 신뢰구간 또는 하드 범위가 아니다. 저자의 확률변수 모델은 절단 정규분포였으며, 그 자체가 실제 자연에서 무조건 같은 최대치를 가진다는 보장은 아니다. 핵심 반대 증거는 고정된 수송계획과 평균 주기만으로 시간창 준수를 보장할 수 없다는 것이다. 실제 원시 추적 데이터 및 해당 노선의 하드 최대 운행 간격: not found. 12% 수치를 TAKT의 장애 상한으로 설정하지 않는다.

Julian Baals, Simon Emde, Ola Jabali (2026), Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates, Transportation Science 60(4), 652–674, https://doi.org/10.1287/trsc.2025.0189 ; 출판사 페이지 https://pubsonline.informs.org/doi/10.1287/trsc.2025.0189 . 실제적 시험 데이터의 확률적 2단계 계획에서 납기가 생산 순서 변경 후 공개되고, express delivery와 겹치는 milk-run 경로가 불확실성 완화 수단이다. 제안 알고리즘은 70개 계산 사례 중 62개를 최적으로 풀었다(분모는 시험 인스턴스 수, 지연 무위반 비율 아님). 초록 직접 확인; 전체 원자료·DNC 교차 결과 not found. 이 논문은 물류에서 계획 시점 확정 경로와 당일 불확실 납기라는 서로 다른 정보 집합을 갖는다는 구체적 근거이며 DNC의 정리를 직접 반증하는 연구는 아니다.

### 5.3 구별해야 할 확률 명제

차량대수 N에서 $P(W_N>SLA)\le\epsilon$을 요구하는 확률적 설계와 $\sup_{\omega\in\Omega}W_N(\omega)\le SLA$인 결정론적 설계는 다르다. W_N[시간]는 지연, epsilon은 허용 위반 확률, Omega는 계약상 허용되는 모든 상태/추적. 첫 번째가 성립해도 두 번째가 성립하는 것은 아니다. 확률 계획은 비용과 위험을 관리하지만 희귀 장애까지 양의 서비스가 보장된다는 명제를 제공하지 않는다. Baals et al. 2026의 2단계 확률계획과 DNC 정의의 비교에서 유도한 논리이다(https://doi.org/10.1287/trsc.2025.0189 ; https://leboudec.github.io/netcal/ ). 평균 가동률, P95, 15개 seed의 최대는 deterministic envelope가 아니다.

실제 자동차 상류 운송에서 DNC를 사용한 직접적인 독립 재현 실패, 음성/무효 경제 효과 시험, 통계적 fleet sizing과 동일 원장으로 통제한 무작위 비교, 실제 SLA 보증된 공개 데이터: not found. 발견한 것은 관련 모형의 실패 조건이지 그 증거를 과장하지 않는다.

## 6. 독립 2단계 작은 판 — 틱 경계·단일 손실·반복 손실의 전수 반증

### 6.1 사전 정의

모든 수치는 설명용 가상 계약이다. 실제 엔진에 사용하지 않는다. U=동질적인 소형 표준 적재단위 한 개, 1 슬롯=15분=30 게임 틱. 빈 초기 상태, 외부 요청 A는 k=1..8에만 발생(120분), 이후 k=40(600분)까지 배출 추적. 원래 분석 요청 구간은 바꾸지 않고 미결 여부를 명시한다. 두 FIFO 단계: S1 상류 집하-중간 인도, S2 중간 집하-최종 인도. 각 슬롯에 최대 1U의 완료 기회; S1 주기 2슬롯, S2 주기 3슬롯. 서로 다른 트랙터·트레일러·기사·도크의 물리적으로 합법적인 기회를 갖는다는 가정이다. 실제 여행 경로·위치·축중·운전시간 상태는 시험에서 구현하지 않았으므로 법 준수/차량 전체 feasibility의 독립 검증이라고 주장하지 않는다.

사건 순서: k에서 S2 완료 -> S1 완료 -> 외부 도착 등록. S1의 k 완료물은 S2의 다음 기회에 이용 가능하다. A(k),D_i(k)는 모든 k 사건 이후의 누계이며 A(0)=D_i(0)=0.

$$\alpha(0)=0,\quad\alpha(u)=\lfloor(8+u)/4\rfloor,\quad u\in\mathbb Z_{>0}.$$

즉 b=2 U, r=1/4 U/슬롯. a[k]는 0,1,2 U 중 하나; $4(A(t)-A(s))\le8+t-s$인 모든 창을 검사한다. 정상은 두 단계 각각 모든 위상(2×3=6개), 단일 누락은 S2의 처음 5개 완료 기회 중 정확히 하나 취소, 나머지는 복구한다. m=0 또는 1은 시험 전체에서 허용된 S2 누락 횟수. 단일 누락 예시는 고장/합법 휴식/도크 폐쇄 등으로 슬롯을 잃는 추상 사건이고 실제 법정 휴식 전체를 15분으로 가정한 것이 아니다.

### 6.2 틀린 후보와 수정된 후보

유혹적인 모델 $\beta_1^o(u)=\lfloor u/2\rfloor$, $\beta_2^o(u)=\max(0,\lfloor u/3\rfloor-m)$는 완전히 backlogged 된 정수 구간에서 기회 수를 세는 데 적합할 수 있다. 그러나 지금의 A와 D 관측 규약에서 일반 convolution 계약으로 곧바로 사용하는 것은 틀렸다. 마지막 빈 큐 시점 s 뒤 s+1에서 새 요청이 서비스 후에 들어오므로 그 첫 슬롯 기회를 보장에 넣을 수 없다.

수정된 일반 서비스 곡선:
$$\beta_1(u)=[\lfloor(u-1)/2\rfloor]_+,\quad
\beta_2(u)=[\lfloor(u-1)/3\rfloor-m]_+.$$

증명: 현재 t에 backlog가 없으면 s=t를 선택하면 convolution 하한을 만족한다. 그렇지 않으면 마지막 빈 큐 시점 s를 선택한다. s+1의 서비스 시점에는 아직 신규 작업이 없을 수 있다. s+2부터 t까지 큐가 비지 않아 모든 기회가 완료량에 반영된다. 길이 u-1개의 정수 슬롯에 최소 floor((u-1)/g)개가 있고, 허용 손실 m을 빼서 0 아래는 자른다. 따라서 D(t)>=A(s)+beta(t-s), 나아가 infimum 하한이 성립한다. 각 단계 동일 논리. 이산 경계가 중요한 이유: Roux et al. (2022) ECRTS §6–10, https://doi.org/10.4230/LIPIcs.ECRTS.2022.5 .

정수 min-plus 합성:
$$\beta_{12}^o(u)=[\lfloor(u-1)/3\rfloor-m]_+,\quad
\beta_{12}(u)=[\lfloor(u-3)/3\rfloor-m]_+.$$

수정 곡선 유도: u>=2에서 분할 v=2는 beta1(v)=0이므로 우변을 달성한다. v<=2이면 beta2(u-v)>=beta2(u-2); v>2이면 floor((v-1)/2)>=ceil((v-2)/3)이어서 v를 증가시켜 얻을 수 있는 S2 감소량보다 S1 증가량이 작지 않다. u<2는 둘 다 0. 잘못된 곡선은 같은 논리를 v=1, floor(v/2)>=ceil((v-1)/3)에 적용하여 얻는다.

수정 곡선에서 정수 수평 상한 8+3m 슬롯, 수직 상한 3+m U. 예: u=1에서 alpha=2, beta12(u+w)>=2가 되려면 u+w>=9+3m, 즉 w>=8+3m. u=4에서도 alpha=3, 같은 w가 필요하다. 모든 u에서 이 w가 충분함은 alpha와 beta의 바닥함수 비교 및 u를 12 늘릴 때 alpha는 3, 비포화 beta는 4 증가한다는 점으로 확인된다. 수직 상한 역시 초반 plateau 뒤 12슬롯당 차이가 1 감소한다. m=0에서 u=4일 때 B=3, m=1에서 u=8일 때 B=4. 잘못된 곡선은 w=6+3m, B=2+m U로 계산된다.

보수적 affine 후보도 가능하다. 정수 u에서 beta1(u)>=[u-2]_+/2, beta2(u)>=[u-3-3m]_+/3이므로 R=1/3 U/슬롯, T=5+3m 슬롯. b=2,r=1/4를 쓰면 W=11+3m, B=2+(5+3m)/4 U(실제 정수 backlog는 내림 가능). 120분을 업무상 한계로 *가정*하면 정상에서 affine은 165분이라 실패지만 정교한 계단형 120분은 통과한다. 누락 시 정확 반례가 165분이므로 어떤 안전 상한도 이 가정 SLA를 만족할 수 없다. SLA 120분은 사용자의 실제 SLA가 아니며 진짜 임계값은 not found.

### 6.3 실제 실행 결과

Python으로 3^8=6,561개 도착열을 전부 만들고 모든 창을 검사하니 149개가 허용되었다. 이들과 위상·누락 조합을 곱하여 전수 시험했다. 완료 지연은 모든 화물 c_j-a_j의 최대, backlog는 모든 k의 A-D2 최대. 분모는 추적 수이며, 실패는 하나라도 path convolution·max delay·max backlog·배출 완료 조건을 위반한 추적 수다. 이 값들은 아래 코드 실제 실행 결과다.

| 모드 | 추적 수 | 잘못된 상한 W/B | 잘못된 복합계약 실패 | 수정 상한 W/B | 수정 실패 | 관측 최대 W/B |
|---|---:|---|---:|---|---:|---|
| 정상 | 894 | 6슬롯/2U | 543 | 8슬롯/3U | 0 | 8슬롯/3U |
| S2 단일 누락 | 4,470 | 9슬롯/3U | 1,279 | 11슬롯/4U | 0 | 11슬롯/4U |

최대 지연 witness: p1=p2=1, a=(0,0,0,0,1,0,0,2). 정상 8슬롯, 단일 누락은 k=10을 빼면 11슬롯. 둘 다 외부 포락선에 맞는다. 이는 수정된 두 상한의 유용성 및 한계를 보여 준다. 예컨대 정상에서 단일 도착 a=(0,0,0,0,0,1,0,0)은 최종 k=10 완료인데 잘못된 convolution은 k=9에서 양의 인도를 요구한다. 실제 개별 지연은 4슬롯이어서 지연 상한 자체는 넘지 않아도 서비스 계약은 깨진다. 모든 실패를 개별 지연 초과로 잘못 해석하지 않는다.

반복 장애와 공유 트랙터 반례: a=(2,0,0,0,0,0,0,0), p1=p2=1. S1은 k=3,5에 완료한다.
- 반복 장애: S2의 매 기회를 1슬롯 장애로 놓친다. k=40까지 D2=0, 미결 2U. 단일 누락 가정 m<=1을 위반하지만 장애 개별 길이<=15분 가정은 만족한다. 이 환경에서 양의 서비스율을 주장하면 반증된다.
- 공유 트랙터: S1에 겹치는 S2 기회를 모두 S1에 예약 우선 배정(예약은 비어도 다른 단계에 양도하지 않는 계약). S2 실제 기회 k=4,10,16,...로 줄어들며 두 화물 최종 지연 3,9슬롯(45,135분). 원래 정상 8슬롯 상한 초과. 이 경우 S2의 실제 장기율은 1/6 U/슬롯으로 내려가 원래 r=1/4보다 작다. 계속 들어오는 허용 수요에 대한 무한시간 유한 상한이 없다. 이 추적은 독립 예약의 서비스 계약을 위반하므로 수정 정리를 반증하는 것이 아니라 잘못된 자원 모델을 반증한다. 추가 차량이 해결한다면 그것은 다른 비용 실험 팔이다.

### 6.4 재현 코드

Python 표준 라이브러리. 외부 설치 필요 없음. 아래는 실제 실행한 전수검사와 반복/공유 반례를 한 블록으로 정리한 것이다. beta는 정수 닫힌식으로 계산하되 convolution을 전체 시험 길이에서 대조한다. 실행 시간은 특정 머신에서 측정하지 않았다(not found).

~~~python
from itertools import product, accumulate
from collections import deque
H, N = 8, 40
seq = []
for a in product(range(3), repeat=H):
    A = [0] + list(accumulate(a))
    if all(4*(A[t]-A[s]) <= 8+t-s
           for t in range(1,H+1) for s in range(t)):
        seq.append(a)
print("admissible", len(seq))

def run(a, o1, o2):
    q1, q2 = deque(), deque()
    A,D1,D2 = [0],[0],[0]
    delays = []
    for t in range(1,N+1):
        x = y = 0
        if t in o2 and q2:
            delays.append(t-q2.popleft()); y=1
        if t in o1 and q1:
            q2.append(q1.popleft()); x=1
        n = a[t-1] if t<=H else 0
        q1.extend([t]*n)
        A.append(A[-1]+n)
        D1.append(D1[-1]+x)
        D2.append(D2[-1]+y)
    return A,D1,D2,delays,len(q1)+len(q2)

def bp(u,m):
    return min(max(0,(v-1)//2)+max(0,(u-v-1)//3-m)
               for v in range(u+1))

def experiment(m):
    count=badold=badnew=md=mb=0
    witness=None
    new=[bp(u,m) for u in range(N+1)]
    assert new == [max(0,(u-3)//3-m) for u in range(N+1)]
    old=[max(0,(u-1)//3-m) for u in range(N+1)]
    for p1,p2 in product(range(1,3),range(1,4)):
        o1=set(range(p1,N+1,2))
        base=set(range(p2,N+1,3))
        for skip in ([None] if not m else sorted(base)[:5]):
            o2=base-{skip}
            for a in seq:
                A,D1,D2,d,open_n=run(a,o1,o2)
                count+=1
                b=max(x-y for x,y in zip(A,D2))
                dd=max(d,default=0)
                oldok=(not open_n and dd<=6+3*m and b<=2+m
                       and all(D2[t]>=min(A[s]+old[t-s]
                                          for s in range(t+1))
                               for t in range(N+1)))
                newok=(not open_n and dd<=8+3*m and b<=3+m
                       and all(D2[t]>=min(A[s]+new[t-s]
                                          for s in range(t+1))
                               for t in range(N+1)))
                badold+=not oldok
                badnew+=not newok
                if dd>md:
                    md=dd; witness=(p1,p2,skip,a)
                mb=max(mb,b)
    return count,badold,badnew,md,mb,witness

for m in (0,1):
    print(m,experiment(m))
a=(2,0,0,0,0,0,0,0)
o1=set(range(1,N+1,2))
base=set(range(1,N+1,3))
for name,o2 in [("repeated",set()),("shared",base-o1)]:
    A,D1,D2,d,open_n=run(a,o1,o2)
    print(name,d,open_n)
~~~

실행 출력(동일 알고리즘의 실행 결과 정리):
~~~text
admissible 149
0 (894, 543, 0, 8, 3, (1, 1, None, (0, 0, 0, 0, 1, 0, 0, 2)))
1 (4470, 1279, 0, 11, 4, (1, 1, 10, (0, 0, 0, 0, 1, 0, 0, 2)))
repeated [] 2
shared [3, 9] 0
~~~

주의: 이 전수성은 8개 슬롯 도착열, 6개 위상, 단일 장애의 선택집합 안에 한정된다. 모든 미래 추적 전수 시험을 의미하지 않는다. 수정 곡선의 그 밖의 시간 범위는 위 유도와 가정으로 보증한다. 여러 품목·교대·출발/도착의 실제 시간·허브 복귀·운행 중 중단·재시작·서버별 FIFO 증명을 포함한 실제 판 실험 not found. 현재 게임의 스케줄링 순서와 동일하다고 가정하지 않는다.

## 7. 추가 공개 계산기: 실패를 탐지하는 검산용

기존 편의 NCorgDNC/Nancy를 다시 나열하기보다 서로 다른 수학 방법을 사용하는 공개 도구를 조사했다.

| 도구 | 확인한 기능과 독립 검산 용도 | 한계와 URL |
|---|---|---|
| Anne Bouillard의 NetCalBounds | OCaml로 FIFO 최악값의 LP, 하한/상한, blind multiplexing tandem LP 생성, network.txt·one-server.txt 등 입력 예 | 모델은 통신 tandem, lp_solve 의존, GPL-3.0 표기 확인. 현재 빌드 검증 not found. https://github.com/annebouillard/NetCalBounds |
| Anne Bouillard의 PANCO | Python, FIFO TFA/SFA 및 지수/다항 LP 선택, tree 및 cyclic 모델 분석 | NumPy, lp_solve 및 선택 CPLEX 필요. 특정 FIFO 가정을 물류 정책에 대조해야 함. https://github.com/anne-bou/panco ; https://www.di.ens.fr/~bouillard/Panco/html/fifo.html |
| RTA–NC Coq artifact | 동일 개념의 독립 명세 연결, 경계·FIFO·정리 수정 검증 | 실제 차량 상태를 형식 검증하는 도구 아님. https://doi.org/10.4230/DARTS.8.1.3 |
| Saihu TSN Analysis Tool Integration | 여러 도구의 공통 인터페이스 후보, LP/곡선 비교용 | 실제 빌드/결과 not found; 같은 잘못된 입력을 공유하면 독립 검증이 아님. https://github.com/adfeel220/Saihu-TSN-Analysis-Tool-Integration |
| 본 보고서 §6 코드 | 정수 전수 추적, 사건 경계 오류 반증, 실제 허용 witness 출력 | 자원 물리 미구현, 소형 판 한정. 외부 URL 없음; 이 파일의 재현 코드가 출처 |

공개 코드/문서 접근성을 확인했지만 제3자 도구를 직접 설치하지 않았다. 실제 계산기에서 같은 α/β 입력과 결과가 일치하는지 not found. 검증 시 다음을 고정한다: 도구 버전, 모델의 시간 단위와 경계, 유리수/부동소수 표현, FIFO/엄격 서비스 여부, LP solver 버전 및 feasibility tolerance, 수요의 모든 창과 재귀 서비스 의존. 계산 상한보다 큰 실행 가능한 witness가 나오면 모델/도구 중 어느 쪽이 잘못되었는지 분리한다. 가장 작은 계산값을 고를 때도 모든 후보가 동일한 실제 허용집합에 대한 증명된 상한인지 확인해야 한다.

이산 배열 직접 convolution은 N+1 길이에서 삼각형의 (N+1)(N+2)/2개 항을 검사하므로 시간 O(N^2), 출력 배열 O(N) 메모리(직접 계산식에서 유도). Leipzig 24,780틱 전체의 직접 단일 convolution은 307,061,371개 항(248? 아닌 정확한 곱: 24,781×24,782/2=307,061,371). 호출마다 이 연산을 반복하거나 모든 자원·화물에 실행하는 것은 실측 예산 확인 없이 채택하지 않는다. 작은 닫힌형식 곡선은 O(1) 파라미터 연산으로 다룰 수 있고, 정교한 계단/LP는 오프라인 검산 후보로 둔다. 실제 온라인 계산 제한과 계산 비용 측정 not found.

## 8. TAKT에서 반증 가능한 실험 계약

### 8.1 기존 장부를 고정

내부 제공 00-PROJECT-BRIEF.md(외부 URL not found)의 정의를 유지한다.

$$C_{\rm orig}=C_{\rm idle}+C_{\rm late}+C_{\rm truck}+C_{\rm holding}+C_{\rm other}.$$
$$C_{\rm late}=\sum_{j:c_j^{WO}\le H}\lambda_jq_j^{WO}[c_j^{WO}-e_j^{WO}]_+.$$
$$OTIF=\frac{\#\{j:e_j^{WO}\in run,\ c_j^{WO}\le e_j^{WO}\}}{\#\{j:e_j^{WO}\in run\}}.$$

c_j^{WO} 작지 종료 틱, e_j^{WO} 납기 틱, q_j^{WO} 작지 수량, lambda 비용/(틱·수량), H 실행 마지막 틱. C_idle은 기존 정지 판정과 요율, truck은 기존 임금·연료·감가 등, holding과 기타 비용도 유지한다. WO 종료와 화물 인도를 구분한다. 분모 0은 NA로 사전 등록. 종료까지 미결인 작지의 지각 비용이 기본 장부에 부과되지 않는 문제는 별도로 기록하고 여기서는 수식을 변경하지 않는다. 추가 진단: 미결 수량/개수 및 미결의 현재 age, 납기 초과량, 원래 작지 분모. 종료 시각 H에서 추적을 삭제하는 실험 금지. 보조 지표는 새 장부로 사용하지 않는다.

A 팔: 현행 maximum-wait guard와 배차. B 팔: A에 인증·위반 계측만 추가(행동 및 원장 동일성 검사). C 팔: 보증된 흐름에서만 DNC 정보로 배차 의사결정하되 미인증은 가드 유지. D 팔(별도 대안): 가드 완전 제거; 또는 새 예비자원·admission 등 구조 변경은 각각 별도 팔. 동일 외부 수요, 차량/기사/트레일러, 초기재고, 도크와 법제, 시드, 기존 판정 계약을 사용한다. 예비자원 추가의 비용은 기존 장부로 평가한다. 각 seed i에 대해 ΔC_i=C_C,i−C_A,i, ΔOTIF_i=OTIF_C,i−OTIF_A,i; 기존 판정 계약을 통과해야 채택 가능. 실제 판정의 수치 임계값 not found.

### 8.2 인증 실패를 먼저 수집

각 결정에서 flow/item id, A 원래 요청시각, q, 적재 상태, D 실제 인도시각, tractor/trailer/driver/dock ID 및 점유구간, stop 전후 검사 결과, 법적 상태, 후보 계약의 α/β와 종류, 사건 순서 버전, 장애 횟수와 동시성, 계약 유효 기간, 최악 witness 및 비용 연계를 기록한다. 경유점 검사 실패로 인한 D 누락은 무조건 미인증, 단순 서비스율 감소로 덮지 않는다. 계획 시각의 데이터 버전을 보존해 사후 자료 누출 여부를 확인한다.

| 시험 | 반증 조건 | 처리 |
|---|---|---|
| 경계 사건 동시 발생 | 유효 도착·서비스 전제를 충족한 추적에서 상한 위반 또는 일반/strict 혼동 | 해당 곡선/코드 폐기 |
| 트랙터/트레일러·기사·도크 공유 | 동시 예약, 정차 후 적재 실패, 실제 기회 누락 | 예약 인증 무효 |
| 장애 | 허용 집합 내 반복·동시 장애가 β를 위반 | 장애 계약/서비스 곡선 폐기 |
| 품목별 공정성 | 총량은 통과하나 관심 화물 age가 한계를 초과 | 개별 지연 보증 폐기, 가드 유지 |
| 실용성 | 허용 witness L>SLA, 또는 모든 증명 상한 U>SLA | 전자는 불가능 증명, 후자는 현재 방법으로 인증 불가(더 정밀한 상한 가능) |
| 비교 정책 | 원래 장부 악화·정시율 조건·법 준수 판정 위반 | 기존 채택 계약에 따라 기각 |

유효추적에서 한 번이라도 위반이면 해당 모델/해석 반증. 0회는 테스트 통과이지 보편 증명 아님. 수학 보증과 실제 정책 효과는 따로 보고한다.

권장 지표: 인증커버리지 = CERTIFIED 결정 수/전체 대상 결정 수; 기한충족 인증률 = 유효 상한이 업무 SLA 이내인 결정 수/전체 대상 결정 수; 상한위반율 = 유효 계약 추적의 위반 수/유효 계약 추적 수; 미완료 수와 age는 별도; 계산 초과율 = 호출 시간 예산 초과 호출 수/전체 호출 수, p50/p95/max [ms]. 계약 위반으로 제외된 추적 수를 따로 보고하고 미인증을 성공에서 빼야 한다. 분모 0은 NA. 위 지표는 본 연구 제안이며 실제 분포 및 SLA는 not found.

## 9. 최종 권고–출처 대응표

| 이 시각이 우리 판에서 바꾸는 것 | 근거 URL 및 증거 종류 |
|---|---|
| C01. 기존 가드 삭제 보류. 서비스가 존재할 때만 인증하며 평균 운송주기/가동률을 보장으로 사용 금지 | 확립 이론 https://leboudec.github.io/netcal/ ; 자동차 실측 기반 연구 https://doi.org/10.1002/nav.22089 |
| C02. 같은 틱 사건 순서, 단위, 일반/strict 정의를 명세하고 경계 반례를 필수 회귀시험화 | 형식 정리 오류 https://doi.org/10.4230/LIPIcs.ECRTS.2022.5 ; artifact https://doi.org/10.4230/DARTS.8.1.3 ; 자체 §6 |
| C03. 트랙터·트레일러·기사·도크 중복 예약 금지와 정차별 feasibility로 서비스 기회 인증 | 공식 제약 https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0047 ; 적재 연구 https://doi.org/10.1007/s00291-014-0386-3 ; 자체 §2, §6 |
| C04. 비선점/법적 중단 횟수·동시성·복구 및 실제 완료 간격을 증명, 불가하면 양의 R 금지 | https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng ; https://leboudec.github.io/netcal/ ; 자체 반복 장애 반례 §6 |
| C05. 총량 가상 지연과 품목/개별 지연 분리; 조절기/재정렬·순환을 별도 검증 | https://arxiv.org/abs/2305.18036 ; https://doi.org/10.1109/TNET.2021.3129590 ; https://doi.org/10.1137/S0097539703426805 |
| C06. 상한과 실행가능 하한을 함께 저장하고 단순 affine이 SLA에 실패하면 정밀 계단 또는 LP 검산 | https://eudl.eu/doi/10.4108/valuetools.2012.250090 ; https://doi.org/10.1016/j.peva.2021.102250 ; https://doi.org/10.4230/LIPIcs.ECRTS.2026.6 ; 자체 §6 |
| C07. 계산기 교차 검산과 증명 artifact, 경계별 동일 입력/버전 관리 | https://github.com/annebouillard/NetCalBounds ; https://github.com/anne-bou/panco ; https://doi.org/10.1109/ACCESS.2020.3043600 |
| C08. 확률적 차량/경로 계획과 결정론적 보장을 분리하고, 당일 납기 변경을 원래 외부 수요로 보존 | https://doi.org/10.1287/trsc.2025.0189 ; https://doi.org/10.1002/nav.22089 |
| C09. 원래 장부·법·외부 수요·seed 고정, 미결은 보조 계측, 실제 경제성 및 SLA 별도 반증 | 내부 00-PROJECT-BRIEF.md(공개 URL not found); https://leboudec.github.io/netcal/ ; 자체 §8 |

