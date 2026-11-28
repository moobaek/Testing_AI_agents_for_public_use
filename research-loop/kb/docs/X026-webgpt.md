---
id: X026-webgpt
question_id: X026
domain: logistics
source: webgpt
title: 도로 폐쇄와 복구의 정보 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #2 — 도로가 실제로 막힌 시각과 배차자가 그 사실을 아는 시각을 구분해야 복구 전략을 공정하게 비교할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X026 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X026 연구 보고서 — 지연된 도로 폐쇄·재개방 정보 하에서 자동차 인바운드 배차의 동적 우회 판정

- 조사일: 2026-11-28
- 대상: 자동차 부품 공급사–부품 공장–조립 공장 간 트럭 운송의 유한 기간 이산사건 시뮬레이션
- 조사 방식: 일반 웹 검색, 정부 원문·공개 명세·논문 원문 및 초록 대조. Deep Research 미사용.
- 근거 등급: **확립** = 정의·수학적 항등식·명시된 표준; **관측** = 특정 지역/기간/표본에서 보고한 실측; **실무 지침** = 기관의 권고·분류, 보편적인 실측 법칙이 아님; **설계 제안** = 본 연구에서 유도하거나 선택한 TAKT 적용안, 성능 미검증; **not found** = 요청된 종류의 수치 또는 원문을 이번 조사에서 확인하지 못함. 검색 결과 없음이 세상에 해당 자료가 존재하지 않는다는 뜻은 아니다.

## 0. 결론 및 적용 범위

**배차자는 사고가 발생한 순간도, 폐쇄 메시지를 받는 순간도 무조건 우회하는 것이 아니다. 현재 위치에서 실제로 선택 가능한 분기점에 도달하기 전, 당시까지 수신한 정보로 계산한 기존 경로의 잔여 대기·정체·납기 및 결품 위험과 우회로의 추가 비용을 비교하여 우회해야 한다.** 이미 분기점을 지나쳤거나, 대형 트럭이 합법적으로 진입할 수 없는 우회로라면 선택지에서 제외한다. 우회 대신 안전한 대기, 다음 분기점에서 재계산, 다른 트럭 재배정도 비교한다. 이는 시간의존·확률적 경로 이론에 근거한 본 보고서의 설계 제안이다. 근거: Randolph W. Hall (1986), Transportation Science 20(3), 182–188, https://doi.org/10.1287/trsc.20.3.182 ; Ariel Orda, Raphael Rom (1990), Journal of the ACM 37(3), 607–625, https://doi.org/10.1145/79147.214078 .

권장하는 최초 구현은 다음 네 층이다.

1. 물리 진실: 사고의 실제 발생, 차로별 차단, 차량 통과 가능 시각, 대기열, 정상화.
2. 관측: 생성·갱신·수신·전달 시각, 메시지 내용, 출처, 검증 여부, 신선도, 누락.
3. 의사결정: 잔여 폐쇄시간의 조건부 분포와 법적·물리적으로 가능한 경로별 예상 전체 장부 및 꼬리위험.
4. 검증: 동일 물리 사건에 대해 지연 정보와 실제 정보만 바꿔 재생하고, 예지적 정책 및 즉시 정상화 모델을 별도의 반증 대조군으로 격리.

확립된 근거: FHWA는 최초 인지, 모든 차로 개방 확인, 대응 인력 철수, 정상 교통류 회복을 구별한다. 따라서 폐쇄 종료, 종료 보고, 정상 속도 회복을 한 이벤트로 합치지 않는다. https://ops.fhwa.dot.gov/publications/fhwahop15028/step1.htm ; https://ops.fhwa.dot.gov/publications/fhwahop15007/chapter1.htm

**현 단계 판정:** 정보의 시간 인과성과 조건부 대기 모델부터 채택할 수 있으나, Leipzig·Regensburg·Mladá Boleslav·Mikawa·Asan·Spartanburg 전역에서 통용되는 사고 유형별 폐쇄 및 경보 지연 분포, 최적 우회 임계분, 우회 성공률은 **not found**. 미국 관측값을 곧바로 각 판의 보정값으로 승격하지 않는다.

### 0.1 프로젝트의 전제

사용자 제공 맥락 및 프로젝트 내부 00-PROJECT-BRIEF.md(2026-11-28, 잠정 계측)에 따른다. 외부 문헌이 검증한 수치가 아니다.

- Leipzig 판 24,780 틱 × 30초 = 743,400초 = 약 8.604일. 종료 시각을 H라 한다.
- 현재 장부는 결품에 의한 정지 비용, 작지 종료 시 한 번 발생하는 지각 비용, 트럭 임금·감가·연료 등 운행비와 재고 유지비를 포함한다.
- 정시율(프로젝트 내부 OTIF)은 판 안에 납기가 있는 작지 중 납기까지 완료한 작지의 비율이다. 미완료 작지는 분모에 남는다.
- 정책은 동일 시드의 짝 비교를 한다. 내부 유럽 운전·휴식 규칙, 도크 및 자재의 동시 충족 조건을 보존한다.
- 현재 코드·실도로 로그·비용 계수·사고 주입기 세부를 조사 대상으로 제공받지 않았으므로 실제 정책 향상이나 오류 존재 여부를 실험으로 검증한 결과는 아니다.

## 1. 실제 폐쇄와 보고 폐쇄: 시간의 의미부터 분리

### 1.1 FHWA 사고 처리 시계

FHWA, Process for Establishing, Implementing, and Institutionalizing a Traffic Incident Management Performance Measurement Program, FHWA-HOP-15-028, Step 1, 2015: https://ops.fhwa.dot.gov/publications/fhwahop15028/step1.htm ; Traffic Incident Management Gap Analysis Primer, 2015, https://ops.fhwa.dot.gov/publications/fhwahop15007/chapter1.htm .

| 시각 | 뜻 | 우리 판에서의 역할 |
|---|---|---|
| T0 | 실제 사고 발생 | 물리 엔진에 기록; 배차자가 자동으로 알지는 않음 |
| T1 | 책임 기관의 최초 기록 가능한 인지 | 탐지 과정의 종료; 배차자 수신과 다름 |
| T2 | 사고 확인 | 검증 메시지 후보 |
| T3 | 대응 인력 결정·출동 | 현재까지 실제로 수신했다면 잔여 시간 예측 입력 |
| T4 | 대응 인력 현장 도착 | 예측 갱신에 사용 가능 |
| T5 | 모든 차로가 통행 가능하다고 최초 확인 | FHWA 도로 개방 확인; 최초 일부 차로 개방과 구분 |
| T6 | 마지막 대응 인력 현장 이탈 | 사고 처리 종료 지표 |
| T7 | 정상 교통류 복귀 | 잔류 정체 종료 지표 |

확립된 지표(시각의 공통 단위는 분 또는 초):

$$
IDT=T_1-T_0,\quad IVT=T_2-T_1,\quad
RCT=T_5-T_1,\quad ICT=T_6-T_1.
$$

FHWA RCT(roadway clearance time)는 실제 폐쇄시간이 아니라 최초 기관 인지부터 모든 차로 개방의 최초 확인까지다. ICT(incident clearance time)는 대응 종료까지다. T0 자체가 불명인 사건은 IDT를 보고하기 어렵다는 FHWA의 설명도 중요하다. https://ops.fhwa.dot.gov/publications/fhwahop15007/chapter1.htm

본 연구에서는 사고 발생과 링크 폐쇄가 동시에 일어난다는 가정도 제거한다. 사고 발생 후 안전 통제를 위해 폐쇄할 수 있고, 부분 개방 후 완전 개방할 수도 있기 때문이다. 물리 진실에서 링크 e, 차종 v별로 실제 통과 불가능 시작 $b_{e,v}$, 최초 합법적 통과 가능 시각 $r_{e,v}$, 전 차로 물리 개방 시각 $r_e^{all}$, 정상화 시각 $n_e$를 별도로 정의한다. FHWA T5는 현장 실제 상태가 아니라 확인 시각일 수 있으므로 별도 열에 둔다.

### 1.2 관측 메시지는 사건이 아니다

다음은 TAKT의 권장 메시지 스키마(설계 제안). WZDx의 사건 시각·갱신 시각과 NWS의 메시지 유효 시각·사건 시작 시각 분리가 근거다. https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/RoadEventCoreDetails.md ; https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/WorkZoneRoadEvent.md ; https://vlab.noaa.gov/web/nws-common-alerting-protocol/cap-documentation

| 필드 | 의미 | 결측 처리 |
|---|---|---|
| incident_id, source_id, message_id, revision | 사건 식별자·출처·메시지·버전 | 출처별 중복 제거, 교차 출처 사건 대응 별도 |
| link_ids, direction, lane_ids, geometry | 방향별 도로 영향 범위 | 지도 대응 실패는 unknown, 반대 차로 임의 폐쇄 금지 |
| status, vehicle_restrictions | reported closed / partial / open / unknown, 차종 제한 | 단순 공사 알림을 전면 폐쇄로 치환하지 않음 |
| event_start_claim, event_end_claim | 발신자가 주장하는 사건 시작·종료(예정/확정 구별) | 알려지지 않으면 null |
| start_verified, end_verified | 발신자의 확인 여부 | 없음은 unknown이지 true가 아님 |
| source_created_at, source_updated_at | 원천 메시지 생성·갱신 시각 | 대체 추정하지 않고 null |
| published_at, received_at | 실제 게시 또는 수신 서버가 최초 관측한 시각 | 게시 불명이면 수신만 사용 |
| delivered_at | 배차 정책에서 실제 읽을 수 있는 시각 | 이 시각 이후에만 정책 노출 |
| confidence, expires_at, supersedes, raw_hash | 신뢰 정보·만료·대체 버전·원문 해시 | 만료는 재개방 확인과 다름 |
| related_detours | 출처가 제시한 대체 경로 및 적용 기간 | 해당 트럭의 실제 통과 가능 여부 재확인 |

물리 진실 로그와 메시지 저장소를 API 레벨에서 분리한다. 정책에는 물리 사건 스케줄·미래 시드·사후 수정된 파일을 제공하지 않는다. 차량이 현장에 도달해 통과가 불가능하다는 사실을 경험하는 것은 허용된 신규 관측이지만, 차량이 아직 가지 않은 도로의 미래 종료 시각까지 아는 것은 허용되지 않는다.

### 1.3 경보 지연의 측정

실제 차단 이후 기관 인지, 게시, 수신, 전달이 순서대로 일어나는 비예고 사건이라면

$$
D_c^{obs}=t_{c,delivered}-b_{e,v}
=(T_1-b_{e,v})+(t_{c,published}-T_1)
+(t_{c,received}-t_{c,published})+(t_{c,delivered}-t_{c,received}).
$$

재개방 알림 지연은

$$
D_r^{obs}=t_{r,delivered}-r_{e,v}.
$$

단위는 초(내부 저장), 보고 시 분. 위 식은 본 연구의 분해 항등식이다. 기관 최초 인지가 실제 차단보다 앞설 수도 있는 계획 공사, 예보형 사건은 별도 모델로 두어 음수 선행시간을 허용한다. 재개방 '예정'은 확정 재개방 메시지의 지연 측정에 섞지 않는다. 원천 시계 불일치도 구분한다.

피드를 주기 P로 폴링한다면, 게시 직후 다음 폴링까지 발생하는 추가 관측 대기는 이상적인 성공 폴링에서 $0\le D_{poll}<P$다. 게시 시각이 폴링 주기와 독립이고 균일 위상을 가질 때에만 $E[D_{poll}]=P/2$이다(본 연구의 수학적 가정). 네트워크 실패, 원천 생성 지연, 누락, 운영자 수동 갱신은 이 식의 범위 밖이다.

모든 수신 시각은 UTC로 보존하고 판의 초 단위 시간축으로 매핑한다. 의사결정 틱은 $k_{deliver}=\lceil(t_{delivered}-t_{origin})/30s\rceil$로 하여 실제보다 앞선 틱에 공개하지 않는다. 물리 폐쇄는 경계 내 사건 순서를 보존하거나, 한 틱의 구간 안에서 실제 사건이 일어난 시간을 사용해 진입 가능 여부를 검증한다. 단순 올림·내림으로 30초 미만 차단이 통째로 사라지는지 시험한다.

정보집합은

$$
\mathcal I_k=\sigma\{m:t_{delivered}(m)\le t_k;\ \text{자차 관측, 공개 지도, 당시 재고와 작지 상태}\}.
$$

배차 정책 $\pi_k$는 $\mathcal I_k$에 대해서만 결정 가능해야 한다. 같은 관측·내부 상태·정책 난수 접두부를 가진 두 물리 시나리오의 미래가 다르더라도, 해당 결정까지 행동은 동일해야 한다. 이 조건은 미래정보 누수의 정확한 반증 규칙으로 사용한다. Hall의 적응형 경로 선택 논리와 부합하는 설계다. https://doi.org/10.1287/trsc.20.3.182

## 2. 시간의존 네트워크 및 재개방 위험도

### 2.1 시간의존 통행시간

방향 그래프 $G=(V,E)$에서 링크 $e=(i,j)$, 길이 $l_e$ [km], 진입 시간 $t$ [min], 차량 유형 $v$, 물리 상태 $\omega$를 정의한다. 통행시간 $\tau_e(t,v,\omega)$ [min]는 진입 시각과 혼잡·차단 상태에 의존한다.

$$
A_e(t)=t+\tau_e(t), \qquad
t_{j+1}=A_{e_j}(t_j),\qquad
T_P(t_0)=t_m-t_0.
$$

이는 고정 경로 $P=(e_0,\dots,e_{m-1})$의 도착시각 재귀다. 모든 링크를 출발 순간의 비용으로 더하는 방식과 다르다. Orda와 Rom(1990), JACM, 시간에 따라 변하는 링크 비용 및 대기 허용 조건별 알고리즘, 원문 https://sites.cs.ucsb.edu/~suri/cs231/Rlist/ordaRom.pdf ; DOI https://doi.org/10.1145/79147.214078 .

FIFO 조건은 $t_1\le t_2\Rightarrow A_e(t_1)\le A_e(t_2)$이다. 즉 같은 링크에서 같은 클래스의 늦은 진입이 앞선 진입보다 먼저 도착하지 않는다는 모델 조건이다. FIFO가 성립하는 결정론적 시간의존 최단경로에는 도착시각 기준 탐색을 적용할 수 있지만, 임의 대기·차량 상태·미래 불확실성이 포함되면 고정 가중 Dijkstra 한 번으로 최적 적응 정책을 보장하지 못한다. Hall(1986), https://doi.org/10.1287/trsc.20.3.182 ; Orda & Rom(1990), https://doi.org/10.1145/79147.214078 .

완전 폐쇄를 표현하는 방법은 두 가지를 구별한다.

- 진입 금지 모델: 폐쇄 기간 동안 해당 링크의 즉시 진입 행동을 제거한다.
- 안전 대기 허용 모델: 폐쇄 도로로 진입하는 대신 진입 전 안전 장소에서 기다리는 행동을 추가한다. 기다릴 수 없는 지점에서는 금지한다.

예를 들어 트럭의 병목 도착 $u$와 실제 차종별 개방 $r$가 주어졌을 때, 단순한 대기 모형의 대기시간은 $(r-u)^+$이다. 여기서 $x^+=\max(x,0)$. 이는 사후 진실 재생기에서 계산하거나 예측 분포의 표본으로만 사용한다. 정책이 실제 $r$을 읽어서는 안 된다.

### 2.2 폐쇄 종료와 대기열 해소의 분리

링크 병목을 간단히 표현하려면 점 대기열부터 도입할 수 있다(설계 제안). $Q_k$는 병목 앞 대기 차량 수 [대 또는 일관되게 환산한 승용차 단위], $a_k$는 도착 유량, $\mu_k$는 통과 서비스 용량 [대/분], $\Delta=0.5$분이다.

$$
s_k=\min(Q_k+a_k\Delta,\mu_k\Delta),\qquad
Q_{k+1}=Q_k+a_k\Delta-s_k.
$$

완전 차단이면 해당 차량군의 $\mu_k=0$; 부분 개방이면 관측으로 보정한 $\mu_k$; 정상화 때에는 정상 용량으로 수렴시킨다. 통과한 양은 실제 네트워크의 다음 링크로 전달한다. $Q$의 단위와 유량 단위가 동일해야 하며, 분수 차량을 사용하는 축약 모델은 별도 명시한다. 순수 트럭 판에서 외부 교통을 함께 재현하지 못하면 배경 교통 지연을 주어진 링크 비용으로 넣되, 외부 대기열 비용과 중복 합산하지 않는다. 점 대기열은 상류 교차로까지의 공간적 역류를 표현하지 못한다. 역류로 우회 분기점이 막히는 경우 공간 용량·셀 모델 또는 명시적 차단 링크가 필요하다.

개방 뒤 일정 도착량 $a$와 정상 서비스량 $\mu>a$가 유지된다는 단순 가정 아래,

$$
t_{drain}=\frac{Q(r)}{\mu-a}.
$$

$\mu\le a$이면 이 가정에서 대기열은 유한 시간 안에 해소되지 않는다. 이것은 유량 보존식의 결과이지 경험 상수가 아니다. FHWA도 도로 개방 뒤 잔류 대기열 해소를 별도 단계로 취급한다. FHWA Information Sharing for Traffic Incident Management의 '차로 폐쇄 1분당 회복 4분'은 실무적 예시/추정이지 TAKT의 보편 계수로 채택하지 않는다. https://ops.fhwa.dot.gov/publications/fhwahop08059/30.htm ; FHWA 모델 보정 지침 https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

### 2.3 잔여 폐쇄시간의 조건부 생존함수

사고 유형 $z$와 당시 알 수 있는 공변량 $x$에 대해 실제 차종별 폐쇄 지속시간 $D=r-b$ [min]의 생존함수, 밀도, 위험률을

$$
S_z(d\mid x)=P(D>d\mid z,x),\quad
f_z(d\mid x)=-\frac{\partial S_z}{\partial d},\quad
h_z(d\mid x)=\frac{f_z(d\mid x)}{S_z(d\mid x)}
$$

로 둔다. $h$의 단위는 1/min이며, 폐쇄 상태가 종료되는 순간의 조건부 전이율이다. $S(d)=\exp[-\int_0^d h(s)ds]$. 확립된 통계 정의: NIST/SEMATECH e-Handbook, Failure (or hazard) rate, https://www.itl.nist.gov/div898/handbook/apr/section1/apr123.htm .

시각 $t$에 실제 시작 $b$와 여전히 폐쇄 중이라는 사실을 확실히 관측했다면 경과시간 $a=t-b$에 대해 잔여시간 $R=D-a$는

$$
P(R>u\mid D>a,z,x)=\frac{S_z(a+u\mid x)}{S_z(a\mid x)},\qquad
E[R\mid D>a,z,x]=\int_0^\infty \frac{S_z(a+u\mid x)}{S_z(a\mid x)}du.
$$

30초 간격의 재개방 확률은

$$
p_{open}(a,\Delta)=1-\frac{S_z(a+\Delta)}{S_z(a)}
=1-\exp[-\int_a^{a+\Delta}h_z(s)ds].
$$

$\Delta=0.5$분이다. 수치적으로는 잔여 생존곡선 면적을 구하거나 틱별 이산 합으로 기대 대기시간을 구한다. $S(a)=0$인 구간은 훈련 분포의 범위 밖이므로 외삽을 숨기지 않는다.

고정 지수분포에서는 무기억성 때문에 경과시간과 관계없이 평균 잔여시간이 일정하다. Weibull의 경우 척도 $\lambda$ [min], 형상 $\kappa>0$ [무차원]에 대해

$$
S(d)=e^{-(d/\lambda)^\kappa},\quad
h(d)=\frac{\kappa}{\lambda}(d/\lambda)^{\kappa-1}.
$$

$\kappa>1$이면 증가 위험률, $\kappa<1$이면 감소 위험률, $\kappa=1$이면 일정 위험률이다. 이 식은 후보 모형의 수학적 정의이며, 해당 사고에 적합하다는 의미가 아니다.

관측 근거: Doohee Nam, Fred Mannering (2000), “An exploratory hazard-based analysis of highway incident duration,” Transportation Research Part A: Policy and Practice 34(2), 85–102. 워싱턴주의 1994·1995 사고 대응 자료로 탐지/보고, 대응, 제거 기간을 모형화했다. 단계마다 다른 분포 가정이 유효할 수 있고 지역·시기에 따라 계수 안정성 문제가 있다. https://doi.org/10.1016/S0965-8564(98)00065-2 ; 공개 초록/결론 발췌 확인: https://www.sciencedirect.com/science/article/pii/S0965856498000652 . 특정 판에 바로 적용할 계수의 원문 수치: not found.

### 2.4 낡은 폐쇄 메시지: 이미 열렸을 가능성도 조건부 확률에 포함

마지막 폐쇄 보고가 시각 $s<t$에 관측된 뒤 재개방 메시지가 없다면, 현재 여전히 닫혔다는 사실은 확정이 아니다. 예고 없는 단일 폐쇄의 시작 $b$를 안다고 가정하고 $D$를 실제 지속시간, $L_r\ge0$를 재개방 메시지 전달 지연으로 둔다. 미수신 관측 $M_t=1$은 $b+D+L_r>t$로 표현할 수 있다. 영구 누락은 $L_r=\infty$에 확률질량을 둘 수 있다. 독립이라는 가정은 하지 않는다.

$$
P(r>t\mid\mathcal I_t)=P(D>t-b\mid M_t,\mathcal I_t^{other}).
$$

구체적으로 시작 시각과 기타 정보가 고정되고 위 미수신 조건만 추가되었을 때, $a=t-b$라 하면,

$$
P(D>a\mid D+L_r>a)=\frac{S_D(a)}{P(D+L_r>a)}.
$$

분모에는 실제로 이미 개방했으나 늦게 알려지는 사건도 포함한다. 조건부 잔여 지연은 $\max(0,r-u)$와 같은 형태로 계산하고, $r\le u$인 표본도 포함해야 한다. 단, 개방 추정 확률이 높다고 실제 차단을 무시하고 진입하지는 않는다. 현장 표지·통제 및 차종별 제한을 반드시 물리 엔진에서 확인한다.

실무적으로는 입자/시나리오 필터를 먼저 구현한다. 각 표본은 실제 개방 예정의 가설, 폐쇄 시작시각의 불확실성, 후속 통제 상태, 보고 지연 및 대체 경로 상태를 가진다. 새 메시지의 내용·시각으로 재가중한다. 현재까지 들어오지 않은 메시지를 사후에 채워 넣지 않는다. 단순한 '보고 폐쇄 후 경과시간'을 실제 폐쇄 경과시간으로 그대로 사용하는 정책은 대조군으로만 남긴다.

### 2.5 추정 방법과 검열

처음에는 사건 유형·차단 정도·도로 등급별 비모수 생존곡선을 적합한다. 실제 종료가 알려진 시점 $d_j$, 그 직전 위험집단 $n_j$, 해당 시각 종료건수 $m_j$에 대해 Kaplan–Meier 추정량은

$$
\widehat S(d)=\prod_{d_j\le d}\left(1-\frac{m_j}{n_j}\right).
$$

E. L. Kaplan, Paul Meier (1958), “Nonparametric Estimation from Incomplete Observations,” Journal of the American Statistical Association 53(282), 457–481, https://doi.org/10.1080/01621459.1958.10501452 ; https://www.jstor.org/stable/2281868 . 이 추정은 검열이 정보 비의존적이라는 등의 가정이 필요하다.

사건이 판 종료/수집 종료 후에도 계속되면 우측 검열, 폴링 두 시각 사이에 실제 개방된 사실만 알면 구간 검열이다. 시작이 수집 전에 일어난 사건은 좌측 절단을 고려한다. 정확한 시작과 종료가 없는 피드에서는 '최종 보고 갱신'과 '물리 개방'을 별도 잠재 변수로 두거나 보고기간만 추정한다. 누락이 심각도·지역·시간대와 관련될 수 있으므로 일반 KM을 아무 검토 없이 적용하지 않는다. 장기 꼬리에 사건 수가 부족하면 p99와 평균 외삽을 not found로 기록한다. 대형 재난의 사건 간 상관은 하나의 episode로 묶고 표본 분할 및 불확실성 산출 시 함께 처리한다.

보정 우선순위: (1) 실제 시작–개방 로그, (2) 메시지 버전–수신 로그, (3) 개방 뒤 속도·통과량, (4) 사건별 우회 도로의 제한/혼잡. 검증 구간은 사건 또는 지역 단위로 훈련과 분리한다. FHWA Traffic Analysis Toolbox Volume III(2019)는 시간별 통행시간과 병목 동태를 현장 데이터로 함께 보정하도록 권고한다. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter2.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

## 3. 언제 우회할 것인가: 대기와 우회 후회의 수식

### 3.1 단일 병목의 간단한 판정

현재 의사결정 시각 $t$, 기존 경로의 병목까지 시간 $a_0$, 해당 병목 이후의 정상 도착시간까지 포함한 기존 경로의 기준 소요시간 $B$ [min], 우회 경로 추가 소요시간 $\delta\ge0$ [min], 재경로 실행 시간 $s$ [min]을 둔다. $R_u=(r-(t+a_0))^+$ [min], $Q_u$ [min]는 실제 통과를 기다린 뒤 겪는 잔류 정체 등 추가 지연이다. $W=R_u+Q_u$라 두면, 단순 시간 모형은

$$
T_{stay}=B+W,\qquad T_{detour}=B+\delta+s.
$$

기존 경로가 안전하고 대기가 가능하며, 우회로 역시 확실히 통과 가능하고 $\delta+s$가 고정이라면 위험중립 최적 결정은

$$
\text{우회}\quad\Longleftrightarrow\quad
E[W\mid\mathcal I_t]>\delta+s.
$$

여기서 $\delta+s$를 $K$라 두면, 두 행동만 허용하고 사후 최선 행동과의 손실 차이를 후회(regret)라 정의할 때,

$$
\mathcal R_{detour}=E[(K-W)^+\mid\mathcal I_t],\qquad
\mathcal R_{stay}=E[(W-K)^+\mid\mathcal I_t].
$$

$$
\mathcal R_{stay}-\mathcal R_{detour}=E[W\mid\mathcal I_t]-K.
$$

이것은 $(x)^+-(-x)^+=x$에서 유도한 본 보고서의 항등식이다. $P(W>K)$가 높다는 것만으로 기대 후회가 더 낮다고 단정할 수 없다. 꼬리 크기가 다를 수 있기 때문이다. $\delta$가 변동하거나 우회로가 재난과 함께 막히면 $(W-K)$를 공동분포로 샘플링한다. 사후 최소값은 행동 간 후회를 평가할 때만 사용하는 오라클이며 실제 입력이 아니다. 적응형 확률 경로 이론의 근거: Hall(1986), https://doi.org/10.1287/trsc.20.3.182 .

**합성 계산 예(실측 아님):** 현재 기준 추가 우회시간 12분, 기존 경로 추가 대기시간이 5분일 확률 0.7, 40분일 확률 0.3이라고 임의로 설정하면 $E[W]=15.5$분. 단순 위험중립 기준 우회가 평균 3.5분 유리하다. 우회의 기대 후회 $0.7(12-5)=4.9$분, 유지 기대 후회 $0.3(40-12)=8.4$분이다. '70%의 경우 유지가 더 빠르다'와 '평균 시간은 우회가 더 작다'가 동시에 가능하다. 이 수치는 테스트 픽스처로만 쓴다.

### 3.2 정지·지각·운행비가 있는 공장 판

사용자 장부에서 순수 시간 최소화는 목적함수와 동일하지 않다. 부품 A를 빨리 납품하더라도 함께 필요한 부품 B가 없으면 생산 배치 시작 시각이 같을 수 있다. 이는 프로젝트의 배치 재고 규칙에서 직접 도출되는 논리다. 따라서 가능한 행동 집합 $\mathcal A(\mathcal I_k)$에는 기존 경로, 우회, 안전 대기, 다음 분기까지 진행, 적법한 재배차가 포함된다. 전체 상태 $S_k$는 위치·운전자 잔여 시간·적재품·재고·작지·도크·정보집합을 포함한다.

현재 장부의 재현식(단위는 프로젝트 비용 단위 CU):

$$
C_{idle}=\sum_{p,k=0}^{H-1}c_{p,k}^{idle}\,\mathbf1\{\text{수요가 있고 자재 결품으로 배치 시작 불가}\},
$$

$$
C_{late}^{close}=\sum_{i:C_i\le H}q_iw_i(C_i-d_i)^+,
$$

여기서 $C_i$는 완료 틱, $d_i$는 납기 틱, $q_i$는 작지 수량, $w_i$는 CU/(개·틱). $c^{idle}$은 CU/틱이다. $C_i$ 미정은 종료되지 않은 작지를 나타낸다. $C_{truck}$ 및 $C_{inv}$는 원 장부대로 유지한다. 시뮬레이터의 경계 이벤트 포함 순서는 명시하고 두 팔에 동일하게 적용한다.

중요한 별도 평가 결함 후보: 종료 시 미완료 작지의 지각 비용이 영이다. 정책이 막힌 트럭을 끝까지 방치하면 늦게라도 완료한 정책보다 장부가 낮아 보일 수 있다. 원 장부를 없애지 말고, 다음 보조 장부를 함께 계산한다(프로젝트 입력에서 유도한 설계 제안).

$$
C_{late}^{accr}(H)=
\sum_i q_i w_i(\min(C_i,H)-d_i)^+,
$$

미완료의 $C_i=\infty$로 정의한다. 이미 판 시작 시 연체된 작지의 과거 비용을 제외할 때에는 시작 시 누적액을 차감한다. 동일 작지에서 발생한 지각 비용을 재차 더하지 않도록 이 항목은 기존 지각 항목을 **대체한 별도의 평가 장부**로 계산한다. H 이후 실제 완료까지의 추가 지각은 하한에 포함되지 않으며, 필요하면 판 종료 후 동일한 후속 규칙으로 drain 실험을 따로 수행한다. 물리적으로 완료 불가능한 작지는 우측 검열 및 blocked로 남긴다. 종료 이후의 정확한 비용은 not found.

$$
J^{accr}=C_{idle}+C_{late}^{accr}+C_{truck}+C_{inv}+\cdots.
$$

행동 $a$와 동일한 외생 사건 표본 $\omega$로 시뮬레이터 분기 예측을 하고,

$$
\Delta J(a,a_0\mid\mathcal I_k)=E[J(a_0,\omega)-J(a,\omega)\mid\mathcal I_k].
$$

여기서 $a_0$는 기존 정책 행동, 양수는 후보가 절약한 비용이다. 이미 지불한 매몰비용은 모든 행동에서 같은 부분이므로 비교에서 제거 가능하다. 비용 전체와 OTIF는 별도 보고하고, 새로운 불법 운행 및 불가능한 납품은 비용으로 상쇄하지 않는다. 우회 결정 때 당장 손에 잡히는 운행비 차이만 비교하는 것이 아니라 downstream 생산 영향까지 비교한다.

경로 정책의 일반식(설계 제안):

$$
V(s,\mathcal I)=\min_{a\in\mathcal A(s,\mathcal I)}
E[g(s,a,\omega)+V(s',\mathcal I')\mid\mathcal I],
$$

$g$는 해당 전이의 장부 증가량, $s'$는 다음 상태다. 실제 계산은 상태 저장/복원 기반 제한적 롤아웃, 공통 시나리오 표본, 또는 검증된 축약 장부를 쓸 수 있다. 최적해 보장 또는 실행 시간: not found. 근거로 쓰는 적응형 경로 이론: https://doi.org/10.1287/trsc.20.3.182 .

### 3.3 납기 및 결품 꼬리를 제어하는 기준

작지별 납기 여유 $S_i=d_i-t$는 공장 작지 완료와 트럭 도착의 차이를 고려해야 한다. 트럭의 부품 납품 후에도 다른 부품 충족, 하역, 생산 배치 시간이 남기 때문이다. 최종 완료 예측을 $C_i(a)$라고 둔다.

$$
P_{late,i}(a)=P(C_i(a)>d_i\mid\mathcal I_t),\qquad
E[L_i(a)]=E[(C_i(a)-d_i)^+\mid\mathcal I_t].
$$

신뢰도 위험을 추가할 경우, 손실 $L$의 $\alpha$ 수준 CVaR(분포에 점질량이 있어도 정의 가능)은

$$
\operatorname{CVaR}_{\alpha}(L)=
\min_{\eta\in\mathbb R}\left\{\eta+\frac{1}{1-\alpha}E[(L-\eta)^+]\right\}.
$$

R. Tyrrell Rockafellar, Stanislav Uryasev (2000), “Optimization of Conditional Value-at-Risk,” Journal of Risk 2(3), https://doi.org/10.21314/JOR.2000.038 ; 원저자 원문 https://sites.math.washington.edu/~rtr/papers/rtr179-CVaR1.pdf . 본 판에 적용할 $\alpha$ 및 위험 가중치는 미정이다. 후보 비교에서 기대 장부, OTIF, CVaR를 먼저 병렬 보고하고 임의의 비용 가중치로 하나의 점수를 만들지 않는다. 예를 들어 $\alpha=0.95$는 탐색용 지표 선택이지 업계 필수 기준이 아니다.

안전한 의사결정 규칙(설계 제안):
- 최초 경보 수신, 신뢰도/통제/예상 재개방 변경, 합법 분기 접근, 납기/자재 부족 위험 변동 때 재평가한다.
- 미래 통제 상태가 불확실하면 여러 표본에서 두 행동을 비교한다.
- 비용 절약의 기대값이 양수인 동시에 사전 판정 계약의 정시율·안전·법적 조건을 만족하는 후보 중 선택한다.
- 우회 전환 비용과 이미 실행한 우회의 되돌림 비용을 포함한다. 손실의 근소한 차이에 의한 잦은 경로 변경은 전환 비용 또는 히스테리시스로 제한하되, 임계값은 보정·검증 전 채택하지 않는다.
- 우회 선택이 늦어 분기점을 놓쳤을 때 차를 순간이동·역주행시키지 않는다. 다음 합법 분기, 안전한 대기, 재배차만 허용한다.

## 4. 실측 근거: 사건별 폐쇄 지속시간과 경보 지연

### 4.1 미국 FHWA 사고 유형 분류는 관측 분포가 아니다

FHWA, Field Operations Guide for Safety/Service Patrols and Checklists, FHWA-HOP-10-014, Incident Classification Visor Card: https://ops.fhwa.dot.gov/publications/fhwahop10014/checklists.htm .

| 실무 분류 | 예상 지속시간 | 지침의 예시 | 30초 틱 환산 |
|---|---:|---|---:|
| 경미 | 30분 미만 | 고장차, 이동 가능한 경미 충돌, 작은 잔해 | 60틱 미만 |
| 중간 | 30분~2시간 | 대형 잔해·화물 유출, 다중 차량 사고, 차량 전복 | 60~240틱 |
| 중대 | 2시간 초과 | 대형 상용차 다중 사고, 위험물, 대형 트레일러 전복, 구조물 피해, 산불 | 240틱 초과 |

이는 대응을 조직하기 위한 예상 시간 분류다. 경미 사고가 반드시 30분 내 재개방된다는 실측 확률이나 트럭 전면 폐쇄 지속시간의 상한이 아니다. 사건 발생률, 사고별 조건부 개방 위험률의 모수: not found.

### 4.2 전 차로 개방에 대한 실측 RCT 분포

Thomas H. Jacobs, Nikola Ivanov, Michael L. Pack (2011), Recommendations for Improving the use of Traffic Incident Management Performance Measures when Comparing Operations Performance Between State DOTs, NCHRP Project 20-24(37)D Final Report, University of Maryland CATT. 보고서 표지는 2011년 1월이며 연구기관 제출 미교정 보고서라는 면책 문구가 있다. 그림 12, 18, 22, 26의 본문 수치. https://onlinepubs.trb.org/onlinepubs/nchrp/docs/NCHRP20-24%2837%29D_FR.pdf

| 유형 | RCT 15분 이내 사건 비율: 기관별 | 기준/주의 |
|---|---|---|
| 사고(Accident) | A 42%, C 62%, D 11%, E 54% | 그림 12; 일반 사고, 전면폐쇄 표본에 한정되지 않음 |
| 차량 화재 | C 40%, D 19% | 그림 18 |
| 고장차 | A 86%, C 98%, D 24%, E 75% | 그림 22 |
| 도로 잔해 | C 76%, E 83% | 그림 26 |

분모는 해당 기관의 해당 유형 사건이며, RCT의 시작은 기관 인지다. 15분은 30틱이다. 동일 사건 분류 안에서도 기관별 차이가 큰 것을 알 수 있다. 하지만 기관 A~J의 기록 정책·차단 수준·도로 등급·기간이 모두 동일하다는 전제는 없다. 이 값으로 각 판의 $P(D<15)$를 그대로 대입하지 않는다. 특히 고장차·잔해가 갓길 사건을 포함하면 전면 폐쇄만을 조건으로 한 분포와 다르다. 위 네 유형의 전면 차단 표본만으로 계산한 p50/p95와 배차자 실제 수신 지연: not found.

이 보고서는 별도로 도로 개방, 사고 처리 종료, 회복시간 그래프를 제시한다. RCT와 ICT를 하나로 합치지 말아야 한다는 교차 검증에도 사용한다. 출처 동일.

### 4.3 교통관제 시스템에 기록된 사건 기간과 꼬리

Cesar Quiroga, Edgar Kraus, Robert Pina, Khaled Hamad, Eun Sug Park (2004), Incident Characteristics and Impact on Freeway Traffic, Texas Transportation Institute/Texas DOT, Report 0-4745-1, Table 24, p.70. San Antonio TransGuide의 관제 시나리오 등록 시작–취소 간 기간의 통계. https://static.tti.tamu.edu/tti.tamu.edu/documents/0-4745-1.pdf

| 사건 분류 | 건수 | 평균(분) | 중앙값(분) | 표준편차(분) | 관측 최대(분) |
|---|---:|---:|---:|---:|---:|
| Major accident | 7,135 | 23.8 | 10.1 | 38.4 | 824.7 |
| Minor accident | 4,777 | 20.9 | 10.3 | 31.9 | 575.9 |
| Stalled vehicle | 7,333 | 20.0 | 7.8 | 35.5 | 689.5 |
| Debris | 1,156 | 13.4 | 5.8 | 28.1 | 444.6 |
| 합계 | 20,401 | 21.2 | 8.8 | 35.5 | 824.7 |

각 분류별 평균과 중앙값의 차이 및 긴 관측 최대는 꼬리 검증이 필요한 근거다. **이 표는 실제 폐쇄 지속시간도 RCT도 아니다.** 보고서 저자는 관제 시나리오 취소 시각과 실제 사건 종료가 일치하지 않으며 실제 지속시간이 더 길 수 있음을 지적한다. 데이터의 사건 분류 major/minor는 §4.1의 FHWA 시간 기준과 동일한 것으로 간주할 수 없다. 최대값을 분포의 상한으로 쓰지 않는다. 보고서의 Table 24와 사건 시간 정의(p.70 등)에서 확인했다. 사고별 p95/p99 수치 및 원시 사건 버전 로그의 직접 공개 다운로드: not found.

### 4.4 정보원 간 경보 시각의 실측 차이

Yangsong Gu, Hairuilong Zhang, Candace Brakewood, Lee D. Han (2022-05-30), Waze Data Reporting, University of Tennessee/TDOT/FHWA, Research Final Report RES2019-11, §4.1.1–4.1.2. 2017년 5개월간 Tennessee I-40의 Waze와 TDOT Locate/IM 기록을 사건 단위 매칭했다. https://www.tn.gov/content/dam/tn/tdot/research/final-reports/2019-final-reports-and-summaries/res2019-11/RES2019-11%20Final%20Report.pdf

| 사건군 | Waze 최초 보고가 Locate/IM보다 앞선 평균 시간 | 분류/범위 | 틱 환산(정확한 실수값) |
|---|---:|---|---:|
| 사고 | 2.2분 | 충돌, 전복, 차량 화재 포함 | 4.4틱 |
| 정차 차량 | 7.8분 | 고장·방치 차량, 갓길/중앙분리대 포함 | 15.6틱 |

이는 **매칭된 두 보고 시각 간 평균 차이**다. Waze가 실제 사고 발생 시각을 알았다는 뜻이 아니고, TDOT→배차자의 전달시간도 아니다. 동일 사건의 모든 보고가 매칭되지 않았고, 한 정보원에만 보이는 사건도 있다. 따라서 이 두 값을 지연 분포의 평균값으로 그대로 사용하거나 정수 틱으로 반올림해 실측값이라 부르지 않는다.

Mostafa Amin-Naseri, Pranamesh Chakraborty, Anuj Sharma, Stephen B. Gilbert, Mingyi Hong (2018), “Evaluating the Reliability, Coverage, and Added Value of Crowdsourced Traffic Incident Reports from Waze,” Transportation Research Record 2672(43), 34–43. Iowa의 1년 Waze 자료와 ATMS 기록을 비교했다. Waze는 ATMS 사고·혼잡 보고의 43.2%를 포괄했고, probe 기반 비교 방식보다 평균 9.8분 일찍 보고했다. https://doi.org/10.1177/0361198118790619 ; 저자 소속 대학의 연구 레코드 https://experts.umn.edu/en/publications/evaluating-the-reliability-coverage-and-added-value-of-crowdsourc/ . 9.8분은 19.6틱의 시간 차이다. 이것 역시 실제 사고 발생→배차 경보 지연 분포가 아니다. 누락 가능성을 0으로 가정하면 안 된다는 근거로 쓴다.

### 4.5 사고별 실제 배차 경보 지연: 발견 범위와 빈칸

| 사건 | 실제 발생→기관 최초 인지 | 최초 기관 인지→배차 수신 | 실제 개방→배차 재개방 경보 | 이번 조사에서 확보한 대체 근거 |
|---|---|---|---|---|
| 일반 충돌 | not found (차단 정도별 이식 가능한 분포) | not found | not found | TDOT와 Waze 보고차 평균 2.2분 |
| 고장·정차 차량 | not found | not found | not found | TDOT와 Waze 보고차 평균 7.8분 |
| 차량 화재 | not found | not found | not found | NCHRP RCT 15분 내 기관별 비율 |
| 잔해·화물 유출 | not found | not found | not found | NCHRP RCT 및 FHWA 실무 분류 |
| 위험물·구조물 피해 | not found | not found | not found | FHWA 중대 사고 예상 2시간 초과 분류 |
| 계획 공사 | not found (피드별 실제 시각 오차) | not found | not found | WZDx 원천 생성·갱신과 예정/확정 필드 |
| 홍수·폭풍·적설 | not found (도로별·사건별 이식 분포) | not found | not found | NCEI 기상 사후 기록, NCDOT 통제 기록 및 SCDOT 갱신 주기 |

출처: https://ops.fhwa.dot.gov/publications/fhwahop15007/chapter1.htm ; https://ops.fhwa.dot.gov/publications/fhwahop10014/checklists.htm ; https://onlinepubs.trb.org/onlinepubs/nchrp/docs/NCHRP20-24%2837%29D_FR.pdf ; https://www.tn.gov/content/dam/tn/tdot/research/final-reports/2019-final-reports-and-summaries/res2019-11/RES2019-11%20Final%20Report.pdf ; https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://www.ncei.noaa.gov/access/storm-events-database/faq .

위 빈칸의 수치를 관측했다고 주장하지 않는다. 통제 시각과 배차 시스템 수신 시각을 함께 기록하는 현지 계측을 우선한다.

### 4.6 폭풍·침수·장기 폐쇄는 독립적인 사건이 아니다

Julia Cardwell, Paul L. Delamater, Charles E. Konrad (2024), “Impacts of weather-related road closures on daily habitual travel in North Carolina,” Journal of Transport Geography 121, 104043. NCDOT TIMS 기록을 분석한 연구에서 날씨 관련 도로 폐쇄 10,249건을 구성했다. TIMS는 15분을 초과하고 교통에 중대한/이례적 지연을 일으키는 사건을 기록하는 방식이라 짧거나 알려지지 않은 폐쇄가 빠질 수 있다. 이 연구의 일상 이동·자유류 경로 기반 분석은 트럭 대기열 또는 배차 정보 지연의 직접 실측이 아니다. https://doi.org/10.1016/j.jtrangeo.2024.104043 ; 원문 공개 초록 및 절 발췌 https://www.sciencedirect.com/science/article/pii/S0966692324002527 .

NCDOT의 운영 FAQ는 홍수·잔해·파손 여부, 물이 빠지는 시각, 안전 점검 등에 따라 폐쇄와 재개방이 달라진다는 설명을 제공한다. 따라서 기상 사건 종료를 도로 재개방으로 고정하면 안 된다. https://www.ncdot.gov/travel-maps/traffic-travel/severe-weather/Pages/summer-storm-faq.aspx . SCDOT KML 접근 설명의 예시에는 구조물 손상으로 전 차로 차단되고 시작 2015-12-08, 종료 표기 2017-11-30인 교량 사건도 있다. 이는 날짜가 포함된 **공개 문서의 예시**일 뿐 현재 도로 상태나 재개방 실측 확인이 아니며, 구조물 장기 통제와 일반 고장차를 별도 군으로 두어야 할 근거다. https://www.scdot.org/travel/travel-roadconditions.html .

홍수·강풍·빙설별 실제 차종별 도로 폐쇄 p50/p95, 발생→경보·재개방→경보의 분포, 이들 변수의 상관계수: not found. 본 연구에서는 여러 링크를 하나의 기상 사건에 종속시키는 합성 스트레스 실험을 제안하되 확률을 임의의 실측치로 표시하지 않는다.

## 5. 공개 데이터: WZDx, Storm Events, 지역별 공공 피드

### 5.1 WZDx 원문 검증

사용자 지정 시작 URL 확인: FHWA Work Zone Data Exchange, https://ops.fhwa.dot.gov/wz/wzdx/ . 이 페이지는 WZDx의 공개·상호운용 목적, 자발적 참여, 공사 및 우회 정보, v4.0의 제한 정보 확장을 설명한다. 다만 페이지 일부는 이전 버전의 뉴스이므로 버전 판단은 실제 feed metadata 및 공식 명세로 한다.

USDOT ITS DataHub Work Zone Data Feed Registry: https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; 카탈로그 미러(미국 정부) https://catalog.data.gov/dataset/work-zone-data-exchange-wzdx-feed-registry . 레지스트리에는 WZDx와 Connected Work Zone(CWZ) 규격 피드의 메타데이터, 원천 API, 갱신 빈도, 버전, 키 필요 여부가 포함된다. 등록된 피드라는 사실이 모든 도로·공사·비계획 사고의 완전 관측을 보장하지 않는다.

WZDx 공개 원문에서 확인할 필드(v4.2 명세 기준; 실제 피드 버전에 맞는 파서 사용):

| 객체/필드 | 의미 및 사용 | 금지할 오해 | 출처 |
|---|---|---|---|
| WorkZoneRoadEvent.start_date, end_date | UTC 기준 사건 시작/종료 표기 | 미래의 계획 종료를 실제 종료로 사용 금지 | https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/WorkZoneRoadEvent.md |
| is_start_date_verified, is_end_date_verified | 시작·종료 확인 여부, 이전 accuracy 필드와 버전 차이 고려 | 확인 없음을 false/true로 임의 단정하지 않음 | https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/WorkZoneRoadEvent.md |
| RoadEventCoreDetails.creation_date, update_date | 사건 생성, 최근 갱신 또는 최신임을 확인한 시각; 선택 필드 | 최초 실제 사고·수신 시각과 같지 않음 | https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/RoadEventCoreDetails.md |
| geometry / lanes / restriction | 도로 위치와 차로·제한 정보 | 단순 점 대응 또는 공사 존재를 전면 폐쇄로 해석하지 않음 | https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/WorkZoneRoadEvent.md |
| DetourRoadEvent / related_road_events | 관련 우회 이벤트/사건 간 연결 | 우회 정보가 없으면 우회로가 존재하지 않는다는 뜻 아님 | https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/DetourRoadEvent.md ; https://github.com/usdot-jpo-ode/wzdx/blob/develop/spec-content/objects/RoadEventCoreDetails.md |

WZDx 구현 지침은 시작과 종료를 확인한 완료 사건을 최소 한 시간 또는 한 피드 갱신 주기 중 더 긴 기간 동안 포함하는 것을 고려하라고 권고한다. 규격 지침이지 모든 실제 피드의 계약상 보증은 아니다. 필수 속성이나 차로 정보가 달라지면 사건 구간을 나누고 관련 사건으로 연결하는 규칙도 있다. https://github.com/usdot-jpo-ode/wzdx/blob/develop/Creating_a_WZDx_Feed.md .

실시간 feed에서 이벤트가 사라졌다면 '정상 개방'이 아니라 우선 '더 이상 해당 버전을 관측하지 못함'으로 기록한다. API 오류·일시적 누락·갱신 지연·식별자 재발급과 실제 종료를 구분해야 한다. 이것은 피드 원문 권고를 근거로 한 설계 제안이다.

### 5.2 WZDx의 시간 및 공간 커버리지

USDOT 등록부는 여러 원천 피드의 갱신 주기와 API 링크를 제공하고, 일부는 API 키가 필요하다고 설명한다. 또한 ITS JPO는 23개 주에 대해 2019년 10월~2024년 8월 사이 각각 피드가 운영된 일부 기간의 아카이브를 보관한다. 원시 JSON/GeoJSON 스냅샷과 사건별로 버전들을 묶은 처리본이 있고, 접근은 신청 경로를 이용한다. https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://catalog.data.gov/dataset/work-zone-data-exchange-wzdx-feed-registry .

따라서 이 아카이브가 23개 주 전체의 동일 기간 연속 관측이라는 의미도, 30초 시계열이라는 의미도 아니다. 각 피드의 샘플링 간격과 실패 구간을 먼저 측정한다. 원시 자료의 접근을 실제로 신청하거나 파일을 내려받아 통계량을 계산하지 않았다. 특정 Spartanburg 도로의 WZDx 과거 데이터 존재 여부, 사건의 실제 폐쇄/개방 정답 레이블, 정확한 수집 주기 및 누락률: not found.

추가 비계획 사건 후보로 Iowa DOT 511은 현행 교통 사건, 공사, 특별행사, 겨울 도로 상태 등의 데이터 피드를 제공한다. 사건 활성·수정·만료 때 갱신하며 일부 XML 데이터는 접근 신청이 필요하다. https://iowadot.gov/travel-tools/iowa-511/511-data-feeds . 단, Iowa는 Spartanburg의 현지 검증 자료가 아니다.

### 5.3 NOAA NCEI Storm Events Database

사용자 지정 URL https://www.ncei.noaa.gov/access/storm-events-database/?id=1000232 은 직접 열람을 시도했으나 cache miss로 상세 사건을 확인하지 못했다. 해당 ID의 유형·위치·사건기간·도로 차단 정보는 **not found**. 다른 사건으로 바꿔 해당 ID를 확인했다고 주장하지 않는다. 데이터베이스 자체의 공식 페이지 및 문서는 확인했다: https://www.ncei.noaa.gov/access/storm-events-database/?id=118317 ; https://www.ncei.noaa.gov/access/storm-events-database/faq .

NCEI의 공개 DB는 미국 및 인접 수역에서 NWS가 수집한 중요 기상 사건 기록이다. 원시 bulk 파일 경로 https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/ ; 데이터 형식 명세 https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/Storm-Data-Bulk-csv-Format.pdf .

| 필드/파일 | 활용 | 한계 |
|---|---|---|
| event_id, episode_id | 개별 사건 식별 및 하나의 폭풍에 관련된 다수 사건 연결 | 같은 episode가 여러 도로에 동일한 시각·피해를 준다는 뜻 아님 |
| begin_date_time, end_date_time, cz_timezone | 기상 사건의 기간; UTC로 변환 | 도로 폐쇄/재개방 시각이 아님; 보통 표준시(LST) 표기 주의 |
| cz_type, cz_fips, cz_name, wfo | county/parish, forecast zone, marine 등 공간 범위 | 지역/예보구역 사건이므로 모든 링크를 폐쇄할 수 없음 |
| begin/end 좌표, locations 파일 | 도로 위치와의 후보 공간 조인 | 좌표 누락·근사·사건 유형에 따른 대표점 문제 |
| source, event_narrative, episode_narrative | 도로·침수·낙목 등의 증거 탐색 | 서술 없는 경우 안전한 도로였다는 뜻이 아님 |
| event_type, magnitude 등 | 강풍·우박 등 사건 유형 및 강도 | 기상 강도와 차량 통과의 함수는 별도 현지 보정 |

NCEI FAQ는 해당 월 종료 후 보통 75~90일에 DB 갱신이 이뤄진다고 설명한다. 이 기간은 사후 수집/검증/게시의 시간이지 실시간 기상 경보 지연이 아니다. 위치는 알려진 지점의 방위·거리 또는 직접 입력한 위경도에 의해 산출되며 자료의 정밀도는 시대·출처에 따라 달라진다. https://www.ncei.noaa.gov/access/storm-events-database/faq . 기상 예보의 실시간 메시지 역사를 구축하려면 NWS CAP의 sent/effective/onset/expires 등 메시지 시계와 별도로 수신 로그를 수집한다. NWS CAP 문서는 메시지 유효 시각과 사건 시작의 구별을 설명한다. https://vlab.noaa.gov/web/nws-common-alerting-protocol/cap-documentation . 과거의 경보 버전이 전 사건에 대해 공개 보존되었다는 보증 또는 특정 ID와 원천 경보의 매칭: not found.

**결합 권장 절차:** NCEI episode와 당시 도로망의 공간·시간 후보 교집합을 만든 후 DOT/511 개별 도로 통제 로그로 확인한다. 근거가 있으면 link_id, 방향, 차단 시각 범위, 복구 시각 범위를 붙이고, 확인되지 않으면 후보 노출로만 보존한다. 동일 폭풍의 여러 링크 실패는 공유 episode 표본으로 유지한다. NOAA 종료 시각만 가지고 도로를 자동 복구하는 모형은 대조군으로 시험한다.

### 5.4 Spartanburg 및 타 국가 판의 현지 정보원

미국 수치의 이전 가능성은 사고 메커니즘·통행 제한·사고 대응 조직·관제 정보원·도로망·노출량과 정보 시계가 충분히 유사한지 확인한 뒤 판정한다. FHWA 보정 지침은 실제 대표일의 경로 통행시간과 병목 동태를 보정하도록 권한다. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

| 판 | 우선 확인한 공식/공공 출처 | 확보 가능한 정보 및 한계 |
|---|---|---|
| Spartanburg (US-SC) | SCDOT 511 FAQ https://www.511sc.org/static/faq.html ; KML https://www.scdot.org/travel/travel-roadconditions.html | 511 정보 갱신은 보고 시스템에 따라 2~5분(4~10틱). KML 도로 조건 서비스는 10분(20틱) 갱신. Interstate, US highways, 일부 state highways; 지연의 실제 분포·현지 이력은 not found. |
| Leipzig/Regensburg (DE) | 독일 연방 Fernstraßen-Bundesamt https://fba.bund.de/a-z-suche/baustellen ; BayernInfo https://www.bayerninfo.de/datenangebot/daten-iv | Mobilithek 및 Autobahn 공사/통제. Bavaria의 교통·공사 DATEX II 갱신 3분, 센서·표지/우회 관련 일부 1분. Regensburg 권역 후보이지 Leipzig의 보장 수치는 아님. |
| Mladá Boleslav (CZ) | 체코 교통부 JSDI https://md.gov.cz/Dokumenty/Silnicni-doprava/Pozemni-komunikace/Pozemni-komunikace?lang=cs-CZ | 국가 도로 교통정보의 수집·처리·배포 체계. 해당 판의 이벤트 이력 접근·공장 진입로 커버리지 및 지연 분포는 not found. |
| Mikawa (JP) | MLIT https://www.road-info-prvs.mlit.go.jp/roadinfo/pcen/pcTop_00_0.html ; JARTIC https://www.jartic.or.jp/service/ ; https://www.jartic.or.jp/service/opendata/ | MLIT 도로 규제/기상 제공 사이트 5~10분 갱신, 표시 자동 갱신 아님. JARTIC 도로 정보 5분 갱신; 공개 규제 자료는 월별 갱신. 모든 아이치 공장 연결로의 버전 이력은 not found. |
| Asan (KR) | 경찰청 UTIC https://www.utic.go.kr/guide/utisRefIncident.do ; 국토교통부 재난상황정보 https://data.molit.go.kr/data-set/search/detail/11901072 ; 교통소통정보 https://www.data.go.kr/data/15040463/openapi.do | UTIC 링크ID·위치·유형·발생/종료/갱신 시각, 통제정보를 명세; 국토부는 전면/부분통제와 재난 도로 정보 및 교통 속도 제공. 해당 키/실제 API 응답·아산 지방도 및 공장 사유도로 커버리지·실측 지연은 not found. |

갱신 주기와 실제 사건 탐지→전달의 지연을 동일시하지 않는다. 예컨대 SCDOT의 2~5분과 일본 사이트의 5~10분은 공급자의 갱신 주기일 뿐 실제 발생부터 배차자 수신까지의 총 지연이 아니다. JARTIC의 별도 교통량 공개 API는 5분 집계치가 관측 후 약 20분부터 순차 제공되고 검색 기간도 제한된다. 이것은 도로 폐쇄 경보와 별개이며 사후 병목 검증 자료 후보다. https://www.jartic-open-traffic.org/ .

미국에서 다른 판으로 **이전 가능**: 사고 시간의 정의, 정보시계 스키마, 조건부 생존함수, 유량 보존, 시간의존 경로 및 반증 방법. **조건부 이전**: 사고 유형별 시간대를 스트레스 수준 선정의 참고로만 사용하고 현지로 보정. **이전 불가/미검증**: RCT 수치 그 자체, 미국의 차량 구성·도로 법규·대체 경로 신뢰도, 국가 간 동일한 사고발생률 및 경보 지연. 대형 트럭의 통행 제한, 실제 공장 시간창, 근무·휴식 조건은 각 판의 검증된 입력에 따른다.

## 6. 재생 실험: 예지성과 즉시 회복 가정의 반증

### 6.1 먼저 정책의 미래정보 차단을 계측

사건 진실 원장, 관측 버전 원장, 결정 원장, 운송 실행 원장, 비용 원장을 append-only로 둔다. 재생 입력은 기준판의 물리적 사고 시작·개방·차로 상태와 생산 수요·외부 난수다. 정책에게 보이는 정보는 각 메시지의 delivered_at에 맞춰 이벤트 큐로 전달한다. 재생할 때 과거 피드의 최종 수정본을 과거 결정에 주입하지 않는다. 단위 검증의 원칙은 Hall(1986)의 관측 시점 적응형 결정 및 FHWA의 단계별 사고 시계에 기반한다. https://doi.org/10.1287/trsc.20.3.182 ; https://ops.fhwa.dot.gov/publications/fhwahop15028/step1.htm .

권장 결정 계측 필드: seed, board, scenario_id, incident_id, truck_id, decision_tick, info_hash, received_message_ids, latest_message_age, location/last_diversion_node, feasible_actions, predicted_arrival_quantiles, predicted_ledger_by_action, chosen_action, reason, actual_arrival, actual_queue_delay, downstream_work_order_ids, cost_delta. 가능한 행동 목록과 제거 사유는 반드시 로그에 남긴다.

### 6.2 실험 팔과 인과 비교

| 팔 | 배차 정보 | 물리 도로 | 용도 |
|---|---|---|---|
| N | 기준 정책의 정보 | 사고 없음 | 사고에 의한 순수 추가 지연의 기준 |
| B | 현재 정책/현재 정보 계약 | 동일 사건 | 실제 업그레이드 판정 기준 |
| S | 우회 없이 합법적 대기/기존 경로 | 동일 사건 | 우회의 가치를 비교할 기준 정책 |
| Z | 사고 상태가 변할 때 지연 없이 알림, 미래 종료 미공개 | 동일 사건 및 대기열 | 완전한 현재 관측의 가치를 분리 |
| O | 미래 실제 폐쇄·개방 및 우회 비용까지 아는 오라클 | 동일 사건 및 대기열 | 비실행 가능한 상계/진단, 승격 금지 |
| F | 수신 시각 기반 실제/합성 지연, 결측, 정정 | 동일 사건 및 대기열 | 실제 후보 정책 |
| R | F와 같은 관측 규칙 | 개방 즉시 잔류 정체 제거 | 즉시 회복이라는 물리 단순화의 진단 |
| L | F와 같은 지연 메시지 | 동일 물리, 단 배차 코드에 일부러 미래 정보 노출 | 누수 방지 테스트용 음성대조; 배포 금지 |

O가 정확히 최적화되지 않은 제한 후보 오라클이라면 수학적인 최적 상계가 아니라 참고 진단이다. Z는 '현재 진실'만 알아야 하며 미래 개방을 알면 O가 된다. R은 물리 모델 자체가 바뀐 실험이므로 지연 정보의 효과를 F-R 하나로 평가하지 않는다. O/Z/F/S 비교는 같은 물리 진실과 초기 상태로 하고, R/F는 정책을 우선 고정한 경로 재생 및 정책 포함 재생 두 종류로 비교한다.

### 6.3 의도적 지연 주입

다음 값은 자료에서 추정한 범위가 아니라, 30초 틱의 경계와 경보 노화의 감도를 확인하기 위한 **합성 실험 설정**이다. TDOT 보고 차 및 공식 공급자 갱신 주기는 분 단위 지연을 검토할 필요성만 뒷받침한다. https://www.tn.gov/content/dam/tn/tdot/research/final-reports/2019-final-reports-and-summaries/res2019-11/RES2019-11%20Final%20Report.pdf ; https://www.511sc.org/static/faq.html .

| 변수 | 합성 수준(분) | 틱 | 시험 목적 |
|---|---|---|---|
| 폐쇄 알림 추가 지연 | 0, 0.5, 2, 5, 10, 20, 60 | 0, 1, 4, 10, 20, 40, 120 | 분기점 도달 전후의 우회 가능성 |
| 재개방 알림 추가 지연 | 동일 수준을 독립 조작 | 동일 | 실제로 열린 도로를 계속 우회하는 손실 |
| 메시지 순서 | 정상, 지연 때문에 역전, 중복, 철회 | 사건 기반 | 오래된 폐쇄가 새 개방을 덮는 오류 검출 |
| 메시지 누락 | 폐쇄만, 개방만, 모두, 특정 출처만 누락 | 해당 시나리오 | 무응답을 정상 상태로 바꾸는 오류 검출 |
| 실제 폐쇄 시간 | 5, 15, 30, 120, 360, 1440분 | 10, 30, 60, 240, 720, 2880 | 짧은 사건부터 판의 큰 부분을 차지하는 사건 |
| 잔류 정체 | 없음, 양의 대기열 및 다양한 배경 도착률 | 물리 방정식 | 즉시 회복의 편향 |
| 우회로 | 합법·개방, 용량 감소, 동시 폐쇄, 트럭 금지 | 사건 기반 | 우회가 항상 가능하다는 가정 반증 |

추가 지연은 기존 원천 메시지의 실제 수신 시각에 더하며 원천 자체의 지연을 없애지 않는다. 합성 사건의 경우 발생/개방 진실 시각에서부터 전달 시각을 생성한다. 누락 실험은 확률을 임의 실측으로 정하지 않고 패턴별 반례를 우선 재생한다. 확률 분포가 필요해지면 실제 피드/현장 로그로 적합하고, 사건·시간대·정보원별 상관을 검사한다.

모든 조합을 그대로 곱하면 많으므로 우선 단일 병목 결정 픽스처, 이후 핵심 2요인 교차(폐쇄 지연×재개방 지연, 재개방 지연×잔류 정체, 폐쇄 시간×우회 통과 가능성), 마지막 전체 판을 실행한다. 특정 횟수 또는 임계치는 성능 근거가 아니라 사전등록 대상이다.

### 6.4 실행 순서와 반증용 최소 사례

아래 수치는 합성 단위시험을 위한 예제이며 현장 실측치가 아니다.

| ID | 주입/비교 | 기대되는 검증 조건 |
|---|---|---|
| T01 | 같은 메시지 접두부, 실제 재개방만 미래에 서로 다름 | 신규 관측 전 정책 행동/예측이 동일해야 함. 다르면 예지성 위반 |
| T02 | 실제 폐쇄 100틱, 경보 120틱, 마지막 우회 분기점 110틱 | 120틱 경보를 110틱 결정에 쓰면 실패. 현장 관측이 없었다는 전제 |
| T03 | 실제 재개방 200틱, 재개방 경보 220틱, 물리 대기열 없음 | 200~219틱 차량의 정책 정보에 자동 개방 반영 금지; 현장 통과 관측은 허용 |
| T04 | 실제 재개방 200틱, Q=10대, 유입 1대/분, 용량 2대/분 고정 | 대기열 해소에 10분(20틱)이 필요한 점 대기열 모형; 즉시 0이면 실패 |
| T05 | 수신 순서: 최신 개방 → 뒤늦은 과거 폐쇄 메시지 | 구버전이 최신 검증 상태를 덮지 못해야 함; 사건 재발은 새 이벤트로 처리 |
| T06 | 2개 우회 링크가 같은 재난에 종속, 한 링크 통제 | 다른 우회 링크의 가능 여부를 검증; 독립 성공률을 임의 곱하지 않음 |
| T07 | 트럭 제한 우회 또는 이미 지나친 분기점 | 후보 제거 이유 기록; 순간이동·불법 유턴·운전 제한 초과가 발생하면 실패 |
| T08 | 판 종료 시 지각 작지가 완료되지 않음 | 원 장부/누적 지각 보조 장부/미완료 건수 모두 출력. 미완료를 정시로 계산하면 실패 |
| T09 | 예고 공사 메시지 수신 후 나중에 실제 시작 | 예정 정보와 진실 상태가 다를 수 있어 실제 폐쇄 전에 통과 금지 여부를 일괄 단정하지 않음 |
| T10 | 폴링 실패로 피드에서 사건이 사라지고 복귀 | unknown 처리; 사건 사라짐을 개방 확인으로 사용하지 않음 |
| T11 | 메시지 늦어짐, 앞 트럭은 현장에서 폐쇄 경험 | 차량 로컬 관측과 배차자 전달 시각이 명시된 경우에만 신규 정보 반영 |
| T12 | 사고로 늦어진 부품과 다른 미도착 필수 부품 | 도착 개선이 반드시 생산 정지 감소를 만들지는 않음; 실제 배치 시작·작지 상태로 검증 |

T04는 §2.2의 보존식에서 직접 계산한다. T01~T12의 근거는 §1~§3의 정의 및 설계 계약이며 실험 통과 여부는 아직 not found.

### 6.5 같은 시드의 짝 비교와 판정 계약

외생적 수요, 발생 사건의 위치·시각·심각도, 배경 날씨, 원천 메시지 오류, 외생 차량별 난수를 시드별로 사전 생성한다. 정책이 달라질 때 난수 호출 횟수가 바뀌는 것만으로 이후 외생 사건이 달라지지 않도록 이벤트 키 기반 난수 또는 난수 스트림을 분리한다. 정책에 반응하는 정체·대기열은 내생 변수이므로 같게 고정하지 않고 동일 생성 규칙으로 다시 계산한다. 이는 본 연구의 실험 설계 제안이다.

seed $s=1,\ldots,n$에서 정책 B와 F를 각각 수행한 후

$$
\Delta_s^J=J_{F,s}-J_{B,s},\quad
\Delta_s^{OTIF}=OTIF_{F,s}-OTIF_{B,s},\quad
\overline{\Delta^J}=\frac1n\sum_s\Delta_s^J.
$$

시드별 차이 또는 시드 블록 재표집을 사용한다. 작은 표본에서 정규 근사를 적용할 경우 가정을 확인하고, 부트스트랩도 판/시드 의존성을 지키도록 블록으로 한다. 반복 트럭·작지를 독립 시드처럼 세지 않는다. 동일 사고로 영향을 받은 관측은 한 군집으로 다룬다. 무사고 팔 N은 사고 영향 측정용이고 현재 정책 B를 대체하지 않는다. B에 현행 우회가 없더라도 B와 S의 정의를 명시해 혼동하지 않는다.

기존 판정 계약(사용자 내부 프로젝트 기준)의 상대 비용 허용 한계, 정시율 마진, 새 법 위반 없음, 새 blocked 작지 없음은 동일하게 적용한다. 실제 허용 한계와 실험 시드 수는 제공되지 않아 not found이며, 본 연구에서 확정하지 않았다. 사전 고정 후 홀드아웃에서 판정한다. 여러 레버를 탐색했다면 탐색용 데이터와 최종 판정용 데이터를 분리한다. 음의 정보 지연이 불가능한 합성 비예고 사고에 대한 음수·미래 참조는 강제 실패로 한다.

## 7. 늦은 도착 꼬리를 이용한 반증

### 7.1 평균 외에 무엇을 기록하는가

FHWA, Travel Time Reliability: Making It There On Time, All The Time은 95백분위 통행시간과 버퍼 지수, 계획시간 지수를 제시한다. https://ops.fhwa.dot.gov/publications/tt_reliability/ttr_report.htm ; https://ops.fhwa.dot.gov/publications/fhwahop19062/whatis.htm .

각 OD, 사건 유형, 차단 정도, 정보 팔에 대해 출발 예정 시각 $d_j^{dep}$, 실제 도착 $A_j$, 실제 납품/하역 완료, 기준 도착 $A_j^{base}$, 도착 약속시각 $d_j^{arr}$를 따로 기록한다.

$$
T_j=A_j-d_j^{dep},\quad
E_j=A_j-A_j^{base},\quad
L_j^{arr}=(A_j-d_j^{arr})^+.
$$

실제 출발 시각부터의 순수 운행시간도 별도 기록한다. 출발을 미루는 정책이 총 납품 시간을 숨기지 않게 하기 위함이다. $A_j^{base}$는 사전 정의한 동일 OD/외생 조건의 기준이며 정책별 사후 선택으로 바꾸지 않는다.

$$
BI=\frac{Q_{0.95}(T)-E[T]}{E[T]},\qquad
PTI=\frac{Q_{0.95}(T)}{T_{freeflow}}.
$$

BI는 비율 또는 100을 곱한 %이고 PTI는 무차원이다. 서로 다른 OD의 PTI를 한 값으로 합치려면 가중 규칙을 명시한다. 우리 판은 실제 출발/계획 출발 기준을 명시하고 FHWA 정의와 동일한 구간·출발 조건의 이동시간 지표를 별도 계산한다.

권장 측정표(설계 제안):

| 범주 | 지표와 분모 |
|---|---|
| 사건/도로 | T0, b, r, T5, T6, T7, 개방 뒤 Q, 용량 회복 시간. 실제 값과 보고 값을 나란히 |
| 경보 | 폐쇄/개방 각각 총 지연 p50/p90/p95/p99, 누락률 = 수신하지 못한 대상 사건 수 / 검증된 해당 사건 수 |
| 분기 | 경보 전에 마지막 분기점을 지난 수 / 해당 사건에 노출된 트럭 수; 실제 선택 가능한 우회 비율 |
| 운송 | T 및 E의 p50/p90/p95/p99, ECDF, 도착 지각률, 지각 초과 평균 및 CVaR, 미도착 수 |
| 생산 | 정지 틱, 부품별 부족 위험, 납기 도래 작지 정시율, 늦은 완료·열린 연체·새 blocked 작지 수 |
| 비용 | 원 장부와 누적 지각 보조 장부, 사건당 장부 차이, 시드별 차이 |
| 정책 | 불법 경로·폐쇄 링크 진입 시도, 불필요 우회, 우회 기회 상실, 반복 전환, 불확실성 및 후보 제거 사유 |

미도착 트럭은 완료 표본에서 삭제하지 않는다. 판 종료 시점까지 미도착이라는 우측 검열 정보와 이미 지났다면 최소 연체시간을 별도 계산한다. 종료에 가까운 사건은 판 내부 결과와 후속 drain 결과를 구별한다. 충분한 관측 및 검열 범위 밖의 p99는 not found로 둔다.

작지 OTIF의 정확한 정의(내부 사용자 제공 규칙):

$$
OTIF(H)=\frac{\sum_{i:d_i\in[0,H]}\mathbf1\{C_i\le d_i\}}{\#\{i:d_i\in[0,H]\}}.
$$

완료되지 않은 작지는 $C_i=\infty$이다. 분모가 0인 판은 undefined이며 임의의 100%나 0%로 계산하지 않는다. 지표는 작지 수 기준이며 수량가중 정시율과 다르다. 프로젝트의 OTIF라는 이름을 보존하되 일반 산업 표준의 in-full 수량 정의와 자동으로 동일시하지 않는다.

### 7.2 반증의 방향

| 가설 | 반증 관측 | 판정 |
|---|---|---|
| H1: 현재 정책은 미래 정보를 보지 않는다 | 동일 관측 접두부에서 미래 폐쇄·개방만 바꾸었더니 현재 결정이 변함 | 논리적 반증; 성능 점수와 무관하게 실패 |
| H2: 실제 개방 즉시 정상 속도로 복귀해도 된다 | 독립 속도/통과량 로그에서 개방 후 대기열 지속 및 관측 p95/p99가 즉시 회복 모델과 불일치 | 물리 모형 불충분; Q/용량 회복 보정 |
| H3: 폐쇄·개방 알림을 동시 사건으로 처리해도 된다 | 알려진 실제/보고 차이, 경보 전 분기 상실, 열린 도로를 피한 우회에서 체계적 오차 | 관측 모형 불충분 |
| H4: 미국 공통 평균만으로 모든 판에 충분하다 | 지역별 홀드아웃의 조건부 생존곡선·속도·도착 꼬리·경보 분포 불일치 | 지역 보정 필요 |
| H5: 항상 우회가 우수하다 | 합법 우회가 길고 빠른 재개방이 발생한 합성 반례 또는 우회도 통제된 사례 | 일반 명제 반증 |
| H6: 기존 장부만으로 우회 효과 판단 가능 | 미완료 증가로 기존 지각 비용은 낮고 누적 지각 하한·미완료·OTIF는 악화 | 장부 편향 가능성 확인, 별도 판정 |

H1과 H5는 구성된 반례만으로 논리적 명제를 검증할 수 있다. H2~H4의 현지 실제 반증은 독립 관측 자료 및 사전 결정된 오차 허용 범위가 필요하며, 합성 주입만으로 현실의 통계적 유의성을 주장하지 않는다. H6도 현재 코드 및 판 출력으로 검사하기 전까지 결함 후보이다.

### 7.3 판정 전 보정·검증 분리

FHWA Traffic Analysis Toolbox Volume III(2019)는 현장과 대응되는 대표일·병목 지속시간·경로 시간의 변동을 보정 기준으로 쓰도록 제안한다. 평균만 맞춘 합성 대표일은 시간별 병목을 흐리게 할 수 있다. https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm .

TAKT 권장 절차: 동일한 이벤트 로그로 추정한 hazard와 보고 지연을 학습한 뒤, 다른 사건 episode 및 지역을 검증에 사용한다. 예측 잔여 폐쇄시간의 50/90/95% 구간 포괄률, 이진 개방 확률의 Brier score(본 연구의 지표 선택, $n^{-1}\sum_j(p_j-y_j)^2$, $p_j$는 해당 예측 구간 개방확률, $y_j$는 실제 개방 0/1), 경로별 도착시간 분포를 평가한다. 실제 개방 미확정 사건의 Brier score는 확인된 지표와 검열 보정 지표를 구분한다. 모형 적합이 부족하면 단순 '확률 없음' 또는 넓은 불확실성으로 표현한다. 검증 데이터 없이 최적 우회 규칙이라고 판정하지 않는다.

## 8. 구현 우선순위 및 완료 조건

| 단계 | 구현 범위 | 완료 조건(제안) |
|---|---|---|
| P0 | 실제 사고/폐쇄, 원천 갱신, 수신, 정책 전달, 실제 개방, 정상화 분리 및 로그 | T01·T02·T03·T05·T10·T11 인과성 테스트 통과 |
| P1 | 방향·차종별 링크 가용성과 안전 대기, 다음 합법 분기, 잔류 정체 | T04·T06·T07·T09 통과; 보존식 및 30초 경계 검사 |
| P2 | 확률적 재개방/정보 지연의 조건부 모델, 불확실성·검열, 간단 후회 비교 | 합성 해석해와 일치, 미래 실제 종료 참조 없음 |
| P3 | 물류/작지 장부를 포함한 적응형 재경로·대기·재배차 | T08·T12 통과, 원 장부와 누적 지각 보조 장부 병렬 출력 |
| P4 | 지역별 피드·현장 로그 수집과 지도 대응, 사건 분류별 보정 | 외부 독립 사건과 통행 시간·병목 검증, 미확인 파라미터 표기 |
| P5 | 지연 주입의 시드 짝 비교 및 기존 판정 계약 | 기존 정책 대비 비용/OTIF/법적·blocked 제약, 꼬리와 표본 수 공개 |

P0~P3은 합성 픽스처와 프로젝트 기존 엔진만으로 진행 가능한 설계안이다. P4는 실제 데이터 및 이용권한이 전제이고, P5는 현행 코드/실험 환경이 필요하다. 본 문서의 제안은 구현·측정 결과가 아니다.

권장 산출물(이름 예시, 현재 저장소의 기존 파일을 수정하라는 지시가 아님): incident_truth, incident_message_history, route_decision_trace, incident_fit_manifest, disruption_replay_manifest, paired_policy_results. 각 로그는 source/version/timezone/ingestion_time/hash를 포함하고 시드·판·실험 팔과 조인 가능하게 한다. 버전 명세와 원천 파일은 immutable로 보존한다.

## 9. 문헌 확인 한계, 남은 질문 및 결정 공개

- Seed FHWA WZDx 페이지와 공식 규격은 확인했다. Seed NOAA ID=1000232의 정확한 페이지는 직접 열리지 않았다. 해당 사건 상세는 not found로 유지했다.
- NCHRP, Texas TTI, TDOT 보고서는 원문 PDF의 본문·표/그림 설명에서 수치를 확인했다. 웹 PDF 페이지 이미지 조회는 이 세 보고서에서 cache miss가 발생하여 스크린샷 대조에는 실패했다. 따라서 텍스트에서 명확히 확인한 수치만 썼으며 그래프 픽셀에서 추가 수치를 추정하지 않았다. Orda–Rom 원문 표지와 NOAA CSV 형식 명세는 페이지 이미지도 확인했다.
- Hall(1986), Nam–Mannering(2000), Cardwell 외(2024), Amin-Naseri 외(2018) 등 일부 학술 출판사 페이지는 접근 제한 또는 재열람 오류가 있어 공개 저자·초록·본문 발췌 범위만 인용했다. 보지 못한 상세 계수나 표를 읽었다고 주장하지 않는다.
- 원시 사고 자료·과거 피드 아카이브·운송 로그를 내려받아 분포를 적합하거나 실제 TAKT 판을 실행하지 않았다. 전면 차단 조건의 지역별 지속시간/경보 지연/실측 회복곡선, 최적 우회 시점, 기대 절약액: not found.
- 모델 선택 중 별도 지정이 없었던 부분(단일 병목 후회식, 점 대기열, 조건부 생존모형, 늦은 장부의 보조식, 실험 팔·합성 분/틱 수준, 우선순위)은 본 보고서의 제안이다. 실측 채택값으로 승격하지 않았다. CVaR 등 위험 선호·판정 한계는 사전에 승인할 항목이다.
- 결론은 특정 상용 배차 시스템의 성능 보증이나 각 자동차 공장 실제 운송 운영의 진술이 아니다.

## 10. 최종 권고 → 지지 근거 URL

| TAKT 권고 | 지지 근거(전체 URL) |
|---|---|
| 실제 발생·기관 인지·개방 확인·정상화와 배차 수신을 분리 | https://ops.fhwa.dot.gov/publications/fhwahop15007/chapter1.htm ; https://ops.fhwa.dot.gov/publications/fhwahop15028/step1.htm |
| 현재 수신 정보만으로 시간의존 적응형 경로를 결정 | https://doi.org/10.1287/trsc.20.3.182 ; https://doi.org/10.1145/79147.214078 |
| 잔여 폐쇄시간의 조건부 위험률, 검열을 모델링 | https://doi.org/10.1016/S0965-8564(98)00065-2 ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr123.htm ; https://doi.org/10.1080/01621459.1958.10501452 |
| 차종별 우회 가능성 및 개방 후 대기열을 별도 계산 | https://ops.fhwa.dot.gov/publications/fhwahop08059/30.htm ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm |
| 미국의 관측 유형별 시간은 직접 이식하지 않고 시나리오·현지 보정 후보로 사용 | https://onlinepubs.trb.org/onlinepubs/nchrp/docs/NCHRP20-24%2837%29D_FR.pdf ; https://static.tti.tamu.edu/tti.tamu.edu/documents/0-4745-1.pdf |
| 폐쇄와 개방 경보의 독립 지연·누락·순서 역전을 시험 | https://www.tn.gov/content/dam/tn/tdot/research/final-reports/2019-final-reports-and-summaries/res2019-11/RES2019-11%20Final%20Report.pdf ; https://doi.org/10.1177/0361198118790619 |
| WZDx 버전별 원문 및 수신 시각의 이력을 저장하고 검증 여부를 존중 | https://ops.fhwa.dot.gov/wz/wzdx/ ; https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui ; https://github.com/usdot-jpo-ode/wzdx/blob/develop/Creating_a_WZDx_Feed.md |
| NOAA는 재난 노출 시나리오의 출처이지 도로 상태 정답이나 실시간 경보가 아님 | https://www.ncei.noaa.gov/access/storm-events-database/faq ; https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/Storm-Data-Bulk-csv-Format.pdf ; https://doi.org/10.1016/j.jtrangeo.2024.104043 |
| 지역별 정보 수집 및 갱신 주기와 실제 지연의 구분 | https://www.511sc.org/static/faq.html ; https://www.bayerninfo.de/datenangebot/daten-iv ; https://md.gov.cz/Dokumenty/Silnicni-doprava/Pozemni-komunikace/Pozemni-komunikace?lang=cs-CZ ; https://www.road-info-prvs.mlit.go.jp/roadinfo/pcen/pcTop_00_0.html ; https://www.utic.go.kr/guide/utisRefIncident.do |
| 평균 외 p95, 지각 꼬리, CVaR, 미완료를 보고하고 예지성/즉시 회복을 반증 | https://ops.fhwa.dot.gov/publications/tt_reliability/ttr_report.htm ; https://doi.org/10.21314/JOR.2000.038 ; https://ops.fhwa.dot.gov/publications/fhwahop18036/chapter5.htm |
| 정지·지각·운행비로 우회와 대기를 비교하고 원 장부와 미완료 누적 장부를 병렬 판정 | 프로젝트 제공 00-PROJECT-BRIEF.md 및 사용자 장부 정의에서 직접 유도(외부 URL not found); 경로 의사결정 이론 https://doi.org/10.1287/trsc.20.3.182 |

