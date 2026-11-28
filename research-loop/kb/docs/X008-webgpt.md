---
id: X008-webgpt
question_id: X008
domain: logistics
source: webgpt
title: 자가차량과 긴급 외부차량 혼합
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #8 — 상시 증차보다 부족 순간에만 외부 운송력을 구매하는 것이 경제적인지 비교할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X008 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X008 연구 보고서 — 간헐적 자재 위기에 대한 보유 차량 증차와 호출형 외부 운송의 경제성 비교

- 조사일: 2026-11-28
- 대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이션
- 질문: 29대 보유 차량을 유지하면서 필요한 순간에 한정된 외부 운송 용량을 구매하는 방식이 상시 보유 차량 증차보다 경제적인가?
- 연구 판정: **조건부 가능성 있음 / TAKT에서의 실제 우월성 미검증 / 시장 실측 및 짝 비교 필요**
- 조사 방법: 일반 채팅에서 공개 웹 검색, 논문 출판사·대학 저장소·저자 공개본·법령·사업자 공식 안내·벤치마크 원자료 확인. Deep Research 미사용.
- 증거 구분: [실증] 관측 데이터 연구, [계산실험] 논문 모델의 실험, [공식] 법령·공식 기술/계약 안내, [내부] 제공된 프로젝트 자료, [제안] 본 연구에서 유도한 모델·시험계획, [not found] 공개 확인 실패. 실증의 외적 타당성은 별도로 판단한다.

## 0. 결론 및 의사결정 요약

호출형 차량을 상시 증차의 대안으로 검토할 근거는 있다. 다만 검증해야 할 대상은 '필요한 순간에 비용을 내면 차량이 즉시 나타나는 기능'이 아니라, 예약·수락·차량 도착·실제 운송·실패를 모두 포함한 **유한한 확률적 조달 옵션**이다.

1. [계산실험] Ghilas, Hedtke, Weise, Van Woensel(2022)의 DB Schenker 사례는 FCT(full charter truck)와 SM(spot market)의 혼합이 유리할 수 있음을 보여준다. 고객 2의 고수요 월에서는 전량 스폿 대비 약 9% 절감이 보고됐다. 그러나 이미 주어진 월간 화물의 입찰 지원 문제이며, 외부 공급을 이론적으로 무제한으로 취급하는 부분이 있다. 따라서 실제 당일 긴급 차량의 공급 보장이나 자동차 라인 정지 회피 효과가 입증된 것은 아니다. 출처: https://doi.org/10.1016/j.ejdp.2022.100022 ; 출판 최종본: https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf
2. [실증] 미국 TL(truckload) 계약의 가격과 실제 운송 수락은 별개다. Acocella, Caplice, Sheffi(2020) 표 3의 주 운송사 평균 주간 수락률은 공급 여유기 81.9%, 공급 부족기 68.5%였다. Scott, Parker, Craighead(2017)는 계약 운임 대비 스폿 가격이 평균 약 62% 높았다고 보고했다. 이 수치는 미국 일반 TL 관측치이지 Leipzig 긴급 출동 성공률이 아니다. 출처: https://doi.org/10.1016/j.tre.2020.102073 ; https://doi.org/10.1287/trsc.2016.0677
3. [제안] 29대 기준판에 대기·요청·수락·거절·취소·현장 도착·하역·복귀 또는 계약 종료를 갖는 외부 운송 엔티티를 추가하고, 29+k대 상시 보유와 동일 외생 수요·같은 장부·동일 제약으로 비교한다. 한 번의 견적 수락이 곧 납품 성공이 되지 않도록 한다.
4. [제안] 선택은 기대 호출 지출뿐 아니라 미도착·늦은 도착의 정지 및 지각 비용 차이, 상시 차량의 기회비용과 가동비 차이를 포함한 손익분기면으로 판단한다. 계약 옵션의 가치는 실제 수락 및 도착 자료가 있을 때만 보정할 수 있다.
5. [not found] 대상 공장별 긴급 FTL/전용 차량의 분 단위 수락확률, 실제 취소·노쇼율, 조건부 도착 분포, 요청 순간의 전체 견적과 시장 혼잡시 동시 공급대수의 공개 결합 데이터. TAKT 29대+호출 대 30~40대 상시 증차의 새 짝 비교 결과 역시 이번 조사에서 실제 실행한 것이 아니다.

**권고:** 기능은 실험용으로 설계하되 성능 우위나 구매 경제성을 채택 확정하지 않는다. 납기 실패를 숨기지 않는 조건에서 현실적인 가격·수락 영역이 없으면 해당 레버를 기각한다.

## 1. 범위와 기존 장부: 무엇을 바꾸면 안 되는가

[내부] 사용자의 질문 및 프로젝트 첨부 문서 00-PROJECT-BRIEF.md(2026-11-28, 내부 검토자료; 공개 URL 없음)에 따르면 Leipzig의 기준 실행은 24,780틱이고 한 틱은 30초다. 따라서 H=24,780, 실행 길이는 H/2,880=8.6041667일(계산)이다. 공급사·부품 공장·조립 공장 간 차량 운송, 도크, 작업 지시(작지), 재고 및 조립의 동시 자재 요구가 존재한다. 대상 판은 Leipzig/Regensburg, Mlada Boleslav, Mikawa, Asan, Spartanburg이며 실제 OEM 현장의 조달 계약을 재현했다는 의미는 아니다.

내부 요약의 잠정 계측은 Leipzig 총비용 중 정지 비용 약 54%, 지각 비용 약 32%이며, 29→40대 트럭 시간 평균 가치 2.16 비용단위/트럭·틱, 순절감의 불확실성 범위는 0을 포함한다고 한다. 29대의 강제 빈 복귀 제거도 15개 짝에서 정시율 +3.06%p [2.07,4.11], 총비용 +3.27% [-2.31,8.82]라는 서로 다른 방향의 지표를 보였다. 이 값은 내부 요약의 잠정 수치로 본 조사에서 원시 실행 자료를 재계산하지 않았다. 특히 2.16을 호출 차량 1틱의 확정 지불의사로 사용하지 않는다.

### 1.1 기존 목적함수의 명시

[제안: 사용자가 제공한 장부를 수식으로 표현] 틱 t는 0부터 H-1, 공장 p의 기존 정지 지표를 I_pt로 둔다. 정지의 판정은 기존 구현의 demand exists, line ready, material shortage 조건 및 이벤트 순서를 그대로 사용한다. 중복 집계 방지를 위해 기존 구현과 동일한 집계 단위(공장 또는 라인)를 적용한다.

$$
C_{\rm stop}=\sum_{t=0}^{H-1}\sum_p c_p^{\rm stop} I_{pt}.
$$

여기서 I_pt∈{0,1}, c_p^stop는 비용단위/틱이다. 작지 j의 수량 q_j, 납기 d_j(틱), 완료 시각 T_j(틱), 단가 w_j(비용단위/(개·틱))를 쓰면:

$$
C_{\rm late}^{\rm close}(H)=\sum_{j:T_j\le H} w_j q_j [T_j-d_j]_+,\qquad [x]_+=\max(0,x).
$$

종료 경계의 포함 여부는 기존 엔진 convention에 맞춰 고정한다. 수식은 이미 마감된 작지의 지각 비용만 기존 방식대로 집계한다. 재고 보유·차량 임금·감가·연료·마모·자본·통행료·숙박 등 기존 항목을 C_own 및 C_other로 묶으면,

$$
C_{\rm fixed\ ledger}=C_{\rm stop}+C_{\rm late}^{\rm close}+C_{\rm own}+C_{\rm other}+C_{\rm buy}.
$$

C_buy는 신규 외부 운송 지출을 동일 비용단위로 포함시키는 항목이다. 기존 계정에서 외부 운송료를 이미 계산한다면 분류만 하고 중복 추가하지 않는다. 내부 비용 계수를 재튜닝하여 호출 팔에 유리하게 만드는 행위는 금지한다.

$$
\mathcal D_H=\{j:0\le d_j\le H\},\quad
OTIF_H=\frac{\sum_{j\in\mathcal D_H}{\bf1}\{T_j\le d_j,\ j\ \mathrm{closed}\}}{|\mathcal D_H|}.
$$

여기서 OTIF는 사용자 정의인 작지 개수 기준 정시율이며, 화물 운송사의 납품 OTIF와 동일한 지표로 간주하지 않는다. 분모 0이면 NA로 표기한다. 모든 비교 팔은 동일 외생 작지 ID/수량/납기를 가져야 한다. 외부 위탁으로 작지를 없애거나 분모에서 제거해서는 안 된다.

### 1.2 말기 미완료 왜곡: 기존 장부는 유지하되 별도 공개

미완료 작지가 지각해도 비용이 0인 기존 정의는 더 많이 해결한 팔에 지각 비용을 추가할 수 있다. 따라서 다음은 판정의 누락 감시 지표(대체 장부 실험)로만 별도로 계산한다.

$$
C_{\rm open}^{\rm accrued}(H)=\sum_{j:T_j>H\ {\rm or\ open}} w_jq_j[H-d_j]_+.
$$

이는 H까지 경과한 미청구 지각 비용이며 미래의 최종 지각 전부가 아니다. 기존 장부와 합산한 별도 대안은 명시적으로 '말기 보정 장부'라고 표시하고, 고정 장부의 승패와 혼동하지 않는다. 기한 초과 미완료 수량·작지 수·잔여 자재와 WIP, 외부 운송 중 화물, 미지급 호출료, 확정 차량의 종료 후 의무도 동시에 보존한다. 출처: 사용자 장부 정의와 00-PROJECT-BRIEF.md §2, §3; 위 식은 그 정의로부터 유도한 감사용 식.

## 2. 조달 형태와 관측 정보의 구분

Acocella & Caplice(2023), Journal of Business Logistics, 「Research on truckload transportation procurement: A review, framework, and future research agenda」는 화주/운송사 관점, 자체 수행/구매, 전략/실행 단계를 교차 분류한다. 미국 TL에서는 가격 계약과 물량 보장·공급 보장이 다를 수 있다고 설명한다. 이는 미국 관행에 관한 기술이며 모든 나라 또는 모든 계약의 법적 성질을 일반화하는 것은 아니다. 원문: https://doi.org/10.1111/jbl.12333 ; MIT 공개 저자본: https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/5/2080/files/2023/04/jbl_2023_caplice_acocella_truckload_trans_procurement.pdf

| 형태 | TAKT의 운영상 정의 | 비용 및 가용성 표현 | 근거/주의 |
|---|---|---|---|
| Owned/private fleet, 보유 차량 | 장기간 자사 통제하의 차량과 배정 운전자 | 고정비+실제 가동비, 위치·정비·휴식 때문에 차량 수=즉시 가용 수가 아님 | https://doi.org/10.1111/jbl.12333 |
| Dedicated charter/FCT, 전용 장기 용차 | 운송사 차량을 특정 화주 업무에 장기간 할당하고 차량 시간/운행권 확보 | 기간 고정료·최소 보장료·초과 운행료; 계약 대수·운전자·교대의 SLA | https://doi.org/10.1016/j.ejdp.2022.100022 |
| Ordinary lane contract, 일반 계약 운송 | 특정 OD 또는 물량에 계약 운임을 정하되 화물 건별 tender | 계약 운임; 요청마다 수락/거절과 대체 조달 | https://doi.org/10.1111/jbl.12333 |
| Spot, 건별 스폿 운송 | 개별 화물에 대한 실행시 견적·구매 | 요청 가격 또는 견적 범위, 공급자 경쟁, 수락 후 배차, 유한 용량 | https://doi.org/10.1111/jbl.12333 |
| Callable reserve, 호출 가능한 예약 용량 | 일정 기간 대기권을 확보한 뒤 필요시 차량 호출 | 예약료+콜아웃료+가용 상한·응답 SLA·취소조건 | [제안] 별도 계약 옵션; https://doi.org/10.1111/jbl.12333 의 take-or-pay 및 옵션 계약 논의 참고 |
| Emergency dedicated trip, 긴급 건별 전용차 | 특정 화물을 다른 화물과 혼적하지 않고 직접 운송하는 서비스 | 건당 가격, 예상 픽업시간, 확정 여부, 실제 도착 확률 | 사업자 사례 https://danxcarousel.com/services/bydemand/ ; https://intellifreight.eu/en/road-freight/spot-express |

FCT와 긴급 건별 전용차는 동일하지 않다. 전자는 대체로 장기 자원 할당, 후자는 실행 단계의 특정 화물 서비스다. 계약운송의 대수 보장 여부는 계약 조항으로 확인해야 한다. 출처: 위 두 시드 논문.

### 2.1 시간의 정의

[제안, 실증의 tender lead time 정의는 Acocella et al. 2020 §4.3 및 Scott 2015 참조] 다음 타임스탬프를 모두 틱 또는 UTC 기반 실시간으로 기록한다.

| 기호 | 정의 | 단위 |
|---|---|---|
| t_req | 화주가 운송 요청을 발송한 순간 | tick |
| t_quote | 유효한 가격 견적이 도착한 순간 | tick |
| t_exp | 견적 만료 시점 | tick |
| t_acc | 운송사가 계약/운송을 확정 수락한 순간 | tick |
| t_pick^target | 요청서상 희망 픽업 시각 | tick |
| t_pick | 실제 차량이 픽업 도크에 도착한 순간 | tick |
| t_load | 실제 상차 완료 및 출발 | tick |
| t_arr | 납품 도크 도착 | tick |
| t_del | 하역·검수 후 실제 재고 반영 | tick |
| t_need | 생산에 필요한 자재의 마지막 유효 도착 시각(예측치) | tick |
| t_cancel | 취소/노쇼 확인 시각 | tick |

예약 리드타임 L_book=t_pick^target-t_req. 응답시간 L_resp=t_acc-t_req. 물리적 픽업 지연 L_pick=t_pick-t_acc. 실제 요청→사용 가능 자재 리드타임 L_ready=t_del-t_req. 도착 지연은 [t_del-t_need]_+로 별도 표시한다. t_need는 엔진의 미래 상태를 훔쳐보지 않고 요청 시점의 재고와 알려진 계획으로 예측하며, 사후 실제 필요 시점과 구분한다.

Acocella et al.(2020)은 예약 시각과 희망 픽업 사이의 시간(일)을 사용한다. Scott(2015)은 요청 선행 시간에 따른 가격 효과를 연구했다. 출처: https://doi.org/10.1016/j.tre.2020.102073 ; https://doi.org/10.1016/j.tre.2015.07.002

### 2.2 실제로 아는 정보 / 아직 모르는 정보

[제안] 정보 집합 F_t를 관측 가능 자료의 스냅숏으로 정의한다. 요청 시에는 출발·도착 위치, 화물의 알려진 크기·수량·준비 시각, 요구 장비와 도크 시간창, 기존 계약가격, 공시 시장지수, 직전 견적, 알려진 운송사 상태, 현재 재고/작지/차량 상태만 사용한다. 미응답 견적, 실제 수락, 미래 교통·외부 수요, 미래 배정 차량의 운전자 잔여시간은 확정값으로 사용하지 않는다.

가격 구분:

- 사전 계약가격 P_contract: 계약된 조건에 해당할 때 알려짐. 공급을 보장하지는 않는다.
- indicative quote: 유효기간·적용 조건·변동 가능성이 명시된 참고 가격. 견적이 없으면 추정분포로만 입력한다.
- firm offer P_quote: 유효기간 내 수락할 수 있는 실행 가격. 차량 배정/확정 조건을 별도로 기록한다.
- invoiced price P_final: 대기·유류할증·통행료·취소·추가 서비스 등 계약에 포함되거나 별도 청구되는 실제 지급액. 사후에 관측되며 당시 의사결정에 유출하지 않는다.

실제 유럽 도로 운송 문의 페이지 IntelliFreight의 spot/express 서비스는 문의 발송과 서면 운송 확정을 분리하고 있다(사업자 자기 설명, 보장 일반화 금지): https://intellifreight.eu/en/road-freight/spot-express . 이 페이지의 독립 실행 성공률은 not found. DANX Carousel의 긴급 서비스 안내는 15분 내 솔루션/확정, 45분부터 픽업을 광고한다. 이는 제공자의 상품 설명일 뿐 중량 FTL 전 지역에서의 최소/평균/95백분위 응답 또는 법적 도착 보장이 아니다: https://danxcarousel.com/services/bydemand/ . 두 서비스 안내는 검색 인덱스에서 내용을 확인했으나 직접 열기에는 캐시 실패가 있었다.

### 2.3 거절·취소·노쇼

[제안] 요청 전 철회, 요청 후 견적 없음, 가격 상한 초과, 운송사 거절, 타임아웃, 화주 취소, 운송사 취소/노쇼, 차량 늦은 도착, 적재 불가, 미납품을 분리한다. 거절은 계약 미성립, 운송사 취소는 수락 후 이행 실패, 화주 취소는 수락 이후 화주의 변경일 수 있다. 수락 이후 취소비는 0으로 고정하지 않는다.

[공식 사업자 사례] Uber Freight 화주 도움말은 픽업까지 24시간 초과 시 취소 무벌금, 24시간 이내이고 운송사가 배정된 경우 TONU(truck order not used) 부과라고 명시한다. 미국 서비스의 구체적 규칙이지 유럽 전체 표준은 아니다. 출처: https://help.uber.com/freight/shipper/article/using-uber-freight-shipping?nodeId=9121b6ef-79e8-4340-b3e4-0b6bbaa213c5

[not found] 다섯 판의 실제 운송 계약별 TONU 금액, 보장/위약금 수준, 견적 유효시간 분포, 수락 이후 취소율. 값이 없으면 계약별 파라미터를 비워 두고 실험 가정과 실제 값의 필드를 분리한다.

## 3. 두 단계 make-or-buy / recourse 수리모형

### 3.1 기존 연구에서의 출발점

Ghilas et al.(2022), EURO Journal on Decision Processes 10, 100022, 식 (1a)는 비위탁 차량의 거리 비용과 외부 위탁비를 최소화한다.

$$
\min_x \ \kappa\sum_{a\in A}d_ax_a+\sum_{r\in R}s_r(1-x_{o(r),d(r)}).
$$

A는 경로의 호 집합, d_a는 거리(km), x_a는 차량 호 사용 여부, R은 화물 요청 집합, s_r는 건별 외부 비용(EUR), κ는 EUR/km다. 원 논문의 최소 운행거리 μ는 장기 자원 고정비를 반영하는 제약으로 기능한다. 출처: https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf §3 식 (1a)–(1h).

Dabia, Lai & Vigo(2019), Transportation Science 53(4),986–1000은 private fleet/common carrier 문제에 고정·변동·외부 위탁비 및 시간창/수량 할인 구조를 도입한 정확해법을 제시했다. 출처: https://doi.org/10.1287/trsc.2018.0852 . Goeke, Gschwind & Schneider(2019), Discrete Applied Mathematics 264,43–61은 해당 계열 문제의 경계/정확해법·LNS를 연구했다. 출처: https://doi.org/10.1016/j.dam.2018.10.015 .

Zhang, Yao, Friesz & Sun(2015), Transportation Research Part B 78,16–31은 TL 조달 입찰에서 수요 불확실성에 대응하는 두 단계 강건 모형을 제시했다. 이는 입찰 낙찰 결정과 사후 물량 대응에 관한 연구이며 본문의 실시간 콜아웃 엔진은 아니다. 출처: https://doi.org/10.1016/j.trb.2015.03.019 ; https://pure.psu.edu/en/publications/a-tractable-two-stage-robust-winner-determination-model-for-truck/ .

### 3.2 TAKT를 위한 1단계: 자원 포트폴리오

[제안: 위 연구를 참조해 새롭게 유도한 식] 상시 소유 수 N=29+k (k는 비음 정수), 예약 전용 슬롯 M_z (지역 z의 정수), 예약료 G_z(M_z), 보유 1대의 비교기간 고정비 F_H를 결정한다. 스폿 공급의 상한 K_z(t) 자체를 구매하지 않은 경우 시장의 확률적 외생 상태로 둔다. 예약권을 구매하면 해당 계약의 고정료와 제약이 추가된다.

$$
\min_{k,M,\pi}\ (29+k)F_H+\sum_zG_z(M_z)+
\mathbb E_\omega[Q(29+k,M,\pi;\omega)].
$$

$$
F_H=F_{\rm wage,fixed}(H)+F_{\rm capital}(H)+F_{\rm depr,fixed}(H)+F_{\rm other,fixed}(H).
$$

고정비는 기존 장부 계정의 실제 정의에서 분해한다. 자본 기회비용·감가를 기존 회계가 어떻게 다루는지 확인하지 않은 채 두 번 계산하면 안 된다. 임금 중 운행 시에만 발생하는 부분은 변동비로 이동한다. 월/연간 계약료를 단기 실행에 할당할 때는 미리 고정한 운용기간에 따른 기간 귀속을 적용하고, 장기 계약의 전액 지불이나 최소 기간 제약을 별도 장기 비교에서 보존한다. 예를 들어 연간 불변 비용의 일할 할당은 회계 가정일 뿐 실구매가 아니다. 8.6일에 일회성 트럭 구입가격 전액을 청구해 스폿이 승리하도록 만들지 않는다.

ω는 외생 수요, 공급 생산 차질, 교통, 외부 차량 시장 부하, 운송사 상태 등의 공통 충격 경로다. π는 운행 중 시점별 의사결정 규칙이다. 1단계에는 미래 ω가 공개되지 않는다. 위험 중립 기대비용을 본 비교의 기본으로 삼되 CVaR 또는 최악 시나리오 최적화는 별도 위험 선호 실험으로 표기한다.

### 3.3 2단계: 실행 중 재조달

[제안] 화물 요청 r, 차량 v, 지역 z, 시점 t, 외생 경로 ω에 대해 다음을 정의한다.

- u_rt∈{0,1}: 기존 차량으로 배정 요청.
- b_rzt∈{0,1}: 외부 운송사에 견적/차량 요청.
- a_rzt∈{0,1}: 실제 수락 결과(확률 또는 외생 상태와 선택 가격의 함수).
- y_rzt∈{0,1}: 유효 견적의 수락 및 확정 배정.
- e_rzt∈{0,1}: 운송 수락 후 취소, 노쇼 또는 이행 불능.
- v_rt∈{0,1}: 외부 운송이 실제 운행 중인 상태(별도 차량 ID로 추적).
- B_rt: 화물/작지 미해결 상태. 위탁 요청만으로 0으로 바뀌지 않는다.
- P_r: 유효 견적/운임, P_r^add: 실제 부대료, P_r^can: 취소료, P_r^req: 발생하는 경우 요청 수수료. 비용단위/건.
- V_own: 기존 장부의 보유 차량 변동비. C_other: 재고 및 나머지 기존 계정.

$$
Q=\min_{\pi\ {\rm adapted\ to}\ \mathcal F_t}
\left[C_{\rm stop}+C_{\rm late}^{\rm close}+V_{\rm own}+C_{\rm other}+C_{\rm buy}\right].
$$

이 식의 Q는 의사결정 규칙 π 아래의 기대비용 평가를 의미하며, 각 시나리오의 모든 미래를 보고 사후에 최적화한 값으로 실제 정책 성능을 주장하지 않는다. 구현에서는 1단계 자원결정 뒤 온라인 시뮬레이션으로 π를 평가하거나, 제한된 예측 자료를 사용한 rolling horizon을 수행한다.

외부 비용의 한 가지 명시적 회계 표현:

$$
C_{\rm buy}=\sum_r\left[
P_r^{\rm req}n_r^{\rm req}+P_r^{\rm base}I_r^{\rm billable}
+P_r^{\rm add}+P_r^{\rm can}I_r^{\rm cancelled}
\right]-C_{\rm contract\ credits}.
$$

I^billable은 실제 계약상 운임 청구 요건의 충족 여부다. 기본료와 취소료가 대체 관계라면 둘을 동시에 청구하지 않는다. 약정 환급/위약금 C_contract credits는 확정 근거가 있을 때만 포함한다. 성공분에만 과금한다고 가정하지 않으며, 실패로 인한 정지·지각은 이미 기존 비용에 존재하므로 다시 별도 페널티로 더하지 않는다. 차량 외부 운송료에 임금·연료가 포함되면 자사 비용으로 다시 계상하지 않는다. 단 실제 운송량, 거리, 운전자 시간은 별도 물리 계측으로 남긴다.

### 3.4 제약식: 외부 공급이 유한해야 한다

[제안] 다음은 최소 제약이며 엔진의 세부 이동/도크/생산 제약을 대체하지 않는다.

$$
y_{rzt}\le b_{rzt},\qquad y_{rzt}\le a_{rzt},\qquad
\sum_{z,t}y_{rzt}\le1\quad\text{(동시에 유효한 확정 예약 기준)}.
$$

실패/취소로 계약 종료된 화물은 후속 재요청할 수 있으므로 위 마지막 식은 전체 이력 합이 아니라 시점별 활성 예약에 적용한다. 중복 견적 요청은 허용하더라도 한 화물의 중복 확정은 금지하고 취소 비용을 계상한다.

$$
\sum_{r}\mathbf1\{r\ \mathrm{holds\ an\ active\ external\ slot\ in}\ z,t\}
\le K_{zt}^{\rm avail}(\omega)+M_{zt}^{\rm usable}(\omega).
$$

K^avail은 시장에서 해당 시간·지역·차종 조건에 실제 가용한 유한 슬롯 수이며, 예약 전용 M이 K에 이미 포함된 경우 별도 더하지 않는다. 확정 예약부터 운송 종료/계약 해제까지 용량을 점유한다. 동일 운송사가 외부 여러 화주에게 약속하는 슬롯 중복도 금지한다. 지역 이동으로 공급을 재배치한다면 출발 지역 슬롯의 감소와 도착 시간 이후의 증가가 있어야 한다.

$$
t_r^{\rm del}\ge t_r^{\rm acc}+
L_r^{\rm reposition}+L_r^{\rm dock,pick}+L_r^{\rm load}
+L_r^{\rm drive/rest}+L_r^{\rm dock,del}+L_r^{\rm unload}.
$$

각 L은 틱이다. 물리적으로 준비된 화물만 적재하며 가용 재고·차량 적재량·품목/차종 적합성·주행시간·휴식·도크 운영시간·대기열·재고 흐름 제약을 동시에 적용한다.

자재 i에 대해 재고 S_{pi,t} 및 운송 중 재고 U_{ri,t}를 추적한다. 예시:

$$
S_{pi,t+1}=S_{pi,t}+Q_{pi,t}^{\rm produced}+Q_{pi,t}^{\rm received}
-Q_{pi,t}^{\rm consumed}-Q_{pi,t}^{\rm shipped}.
$$

입고 항 Q_received는 실제 하역/검수 완료 후 반영한다. 외부 운송 중인 물량은 출고 재고와 도착 재고에 동시에 존재하면 안 된다. 작지 시작은 기존 BOM 전체 충족·생산 자원 가용 조건을 만족해야 한다. 즉 외부 차량의 예약 완료만으로 조립을 시작할 수 없다.

법적 제약 [공식]: EU Regulation (EC) No 561/2006 Arts. 6–8, 통합본(2024-12-31)은 통상 4.5시간 운전 후 45분 휴게, 일 9시간(제한적 10시간 연장), 일 휴식 11시간(예외 있음), 주 56시간, 2주 90시간 등을 규정한다. 자가·유상 운송 모두 적용범위와 예외를 확인해야 한다. 현재 내부 규칙 540/1080/90/1320틱은 기본 규칙의 변환이다. 출처: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en . 실험은 기존 규칙을 완화하지 않는다. 외부 차량 도착 시 운전자 직전 근무 이력을 0으로 자동 초기화하지 않는다. 기존 엔진이 주간·2주 규칙 등을 누락했다면 별도 법규 적합성 보완으로 보고하고 호출 팔에만 적용하지 않는다. 일본·한국·미국 각 판의 구체적 현재 법령 매핑/계약 적용에 대한 별도 법률 검증은 이번 조사 범위에서 not found; 기존 판의 규칙을 동일하게 적용하고 실운영 전 관할 검증이 필요하다.

### 3.5 가격·수락·리드타임의 결합분포

[제안] 운송 요청 당시 관측한 조건 X_r(t)=(lane, distance, equipment, booking lead time, hour/day, market tightness, offered price, current dock/load condition, observed carrier history)를 사용한다.

$$
\Pr(A_r=1\mid X_r)=\operatorname{logit}^{-1}(\beta^\top X_r).
$$

$$
\operatorname{logit}^{-1}(u)=1/(1+e^{-u}).
$$

$$
\Pr(\text{useful delivery}\mid X_r)
=\Pr(A_r=1,\ E_r=0,\ t_r^{\rm del}\le t_r^{\rm need},\ {\rm feasible}\mid X_r).
$$

수락 A와 실패 E, 지연은 독립이라고 가정하지 않는다. 가격이 올라갈수록 수락이 항상 늘어난다는 강제 부호 역시 검증 전에는 금지한다(수요 충격에 따른 교란). 상기 로짓은 예시 모형이고 실측 β는 not found. 응답 및 도착시간은 검열된 관측을 포함한 경험분포/생존모형으로 적합하고, 타임아웃 후 미관측 사례를 성공 표본에서 제거하지 않는다. 모델 개발·검증 시 시장 국면과 지역을 분리하며 희소 표본이면 계층모형이나 범위 검증을 사용한다.

공통 시장 충격 W_z(t)를 두고 K_z(t), P_r, A_r, L_r가 같은 W에 의존하게 하여 생산 위기와 시장 공급 부족의 동반 발생을 시험한다. 비상 수요가 몰리는 순간 시장 공급이 오히려 넉넉하다는 편향된 가정을 기본값으로 삼지 않는다. 동기: Acocella, Caplice & Sheffi(2020)의 시장 국면별 수락 분석 https://doi.org/10.1016/j.tre.2020.102073 ; Scott(2015)의 운임-리드타임 및 시간 연관성 https://doi.org/10.1016/j.tre.2015.07.002 . 해당 논문들이 본문의 확률계수나 자동차 공장 분 단위 값을 검증한 것은 아니다.

## 4. 시드 논문 1: DB Schenker 사례의 수치와 한계

Veaceslav Ghilas, Ivo Hedtke, Joachim Weise, Tom Van Woensel (2022), Spot market versus full charter fleet: Decision support for full truck load tenders, EURO Journal on Decision Processes 10, 100022. DOI: https://doi.org/10.1016/j.ejdp.2022.100022 . 출판 최종본: https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf ; 2021 공개 프리프린트: https://arxiv.org/abs/2110.15388 . 출판사 URL https://www.sciencedirect.com/science/article/pii/S2193943822000115 은 직접 열기 403이어서 대학 저장소 출판본을 읽었다.

### 4.1 실제 사례: 표 6~9의 주요 비교

[계산실험] 두 고객의 월간 직송 FTL 화물 집합을 이용한 입찰 설계다. 다음은 표 7~9의 핵심 집계값(백만 EUR, 차량 대수, 화물 건수)을 재정리한 것으로 매출이나 공장 총비용이 아니다. 마지막 두 열의 절감률은 공개된 반올림 비용으로부터 재계산했다.

| 고객·수요월 | 화물 건수 | 전용차만 대수 | 전용차만 비용 | 전량 스폿 비용 | 혼합 비용 | 혼합 전용차 대수 / 요청 비중 | 혼합 vs 전량 스폿 | 혼합 vs 전용차만 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 고 | 12,427 | 1,172 | 14.22 | 12.43 | 12.18 | 36 / 6.9% | 2.01% | 14.35% |
| 1 저 | 11,432 | 1,095 | 13.18 | 11.40 | 11.18 | 31 / 6.2% | 1.93% | 15.17% |
| 2 고 | 2,316 | 153 | 1.57 | 1.50 | 1.36 | 14 / 41.1% | 9.33% | 13.38% |
| 2 평균 | 2,257 | 153 | 1.71 | 1.50 | 1.38 | 11 / 35.4% | 8.00% | 19.30% |
| 2 저 | 1,162 | 95 | 0.96 | 0.85 | 0.79 | 7 / 34.5% | 7.06% | 17.71% |

계산식: 절감률=100×(비교 비용−혼합 비용)/비교 비용. 원문의 서술상 고객 2 고/평균/저수요 월 절감은 각각 9%/7%/6%로 되어 있다. 평균·저수요 월의 위 표 단순 재계산(8.00%/7.06%)과 차이가 있으므로 원문의 수치를 독립적으로 정정하지 않는다. 세밀한 원자료를 통한 차이의 원인 확인은 not found. 출처: 최종본 https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf 표 6~9, §5.2.3.

### 4.2 부정적 사례와 비용 기준

원문 전량 FCT 팔의 추가 공차거리/적재거리는 고객 1 고/저 31.3%/35.1%, 고객 2 고/평균/저 35.6%/41.1%/33.8%다. 이는 총 주행거리 중 공차 비율과 분모가 다르다. 전량 FCT가 전량 스폿에 비해 더 비싼 다섯 사례가 모두 존재하며, 본문은 최대 약 16%의 불리함을 설명한다. 고객 1의 혼합 개선은 약 2% 수준에 그친다. 이러한 결과의 해석은 불균형 OD·빈차 비용이 큰 경로에서 외부 운송이 매력적일 수 있다는 것이다. 출처: 동일 논문 표 7~9, §5.2.2–5.2.3 https://doi.org/10.1016/j.ejdp.2022.100022 .

| 논문 비용 입력 | 값 | 단위/조건 |
|---|---:|---|
| FCT 주행 벤치마크 | 1.06 | EUR/km, 적재/공차 동일 |
| 기본 스폿 거리 150 km 미만 | 1.75 | EUR/km |
| 기본 스폿 150 이상 350 km 미만 | 1.40 | EUR/km |
| 기본 스폿 350 km 이상 | 1.15 | EUR/km |
| FCT 최소 거리 고객 1 / 2 | 8,000 / 5,000 | km/차량/월, 모델 제약 |
| 고객 1 실제 스폿 운임 누락 | 약 35% | 운임을 얻지 못해 거리별로 근사 |
| 고객 2 운임 확보 | 전부 | 연구 데이터 기준, 공개 원시 가격과는 다름 |

출처: 동일 논문 표 4, §5.2.1 https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf . 기본 운임은 연구 시점에 사용한 가정이고 일부 불확실성 완충도 포함된다. 2026년 Leipzig 긴급 자동차 운송료 또는 TAKT 비용단위 환산값으로 사용하지 않는다.

### 4.3 이 연구가 입증하지 않는 것

- 월간 화물 목록이 이미 주어진 영업 제안·설계 계산과 실행 시점에 새롭게 발생한 자재 위기는 서로 다르다.
- 스폿 위탁 선택 자체의 확률적 거절, 호출 응답시간, 차량 재배치 및 실제 생산라인 정지의 절감 여부는 연구의 검증 범위에 포함되지 않는다.
- FTL 직송, 간소화 운행규정과 원문의 최소거리 조건을 자동차 부품 밀크런·조립 BOM 재고 시뮬레이션의 동등한 제약으로 간주할 수 없다.
- 혼합 팔의 논문상 비용은 운송비의 비교다. TAKT의 기존 정지·지각·재고비를 포함한 총비용의 9% 절감으로 해석하면 안 된다.

근거: 출판 최종본 §5.2, §6 https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf . 특히 §5.2.2에서 외부 위탁을 이론적 무한 용량으로 설명하고 §6에서 동적 운영 지원을 후속 연구로 제안한다.

## 5. 시드 논문 2 및 트럭로드 조달 실증: 좋은 결과와 실패 위험

### 5.1 Acocella & Caplice(2023) 리뷰의 함의

[문헌 리뷰] 전략적 조달 결정으로 가격을 정하더라도 실제 개별 화물의 수락은 별개의 단계다. 장기 전용차/자가 운송, 계약, 스폿을 한 틀에서 비교하는 이유가 여기 있다. 미국 일반 TL의 수량 비구속형 계약, 1~2년 고정가격 계약이 흔한 관행, 전략 단계와 실행 단계 간 연구 공백 등을 다룬다. 리뷰는 당시 선정한 문헌 중 화주가 개별 실행 시점에 자체/외부 운송을 선택하는 문제를 다룬 동료심사 연구가 부족했다고 보고한다. 출처: Angela Acocella, Chris Caplice (2023), Journal of Business Logistics, https://doi.org/10.1111/jbl.12333 ; 공개 원문 https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/5/2080/files/2023/04/jbl_2023_caplice_acocella_truckload_trans_procurement.pdf .

### 5.2 수치의 근거와 단위

| 연구/출처 | 수치 및 분모 | 불리한 사례 / 외삽 한계 |
|---|---|---|
| Alex Scott, Chris Parker, Christopher W. Craighead(2017; 온라인 2016), Transportation Science 51(4),1086–1101. https://doi.org/10.1287/trsc.2016.0677 | 대형 미국 화주 자료에서 스폿 운임 평균 약 +62%, 계약 운임 대비 | 화물 거절이 비용을 높임; 스폿 수락률 또는 긴급 납품 성공률이 아님 |
| Angela Acocella, Chris Caplice, Yossi Sheffi(2020), Transportation Research Part E 142,102073, 표 3. https://doi.org/10.1016/j.tre.2020.102073 ; https://sheffi.mit.edu/sites/sheffi.mit.edu/files/2021-01/Acocella_Sheffi_Publication%202020.pdf | 평균 주간 PAR: 여유기 81.9%, 부족기 68.5%; 평균 주간 수락 화물당 비용 USD 1,155.9 → 1,420.7 | 부족기 가격 상승과 수락률 하락 동시 발생. 과거 호의가 미래 수락을 유지한다는 가설의 지지는 제한됨. 장거리 미국 계약에 대한 수치 |
| 같은 2020 논문 부록 C | asset-based 주간 PAR 85.9%/69.0%, non-asset 88.3%/69.9%; asset-based 평균 tender lead time 4.47/4.61일 | 시장별 평균의 집계가 다르므로 표 3과 동일한 분모로 취급하지 않는다. 분 단위 호출에 직접 적용 불가 |
| Nishitha Aemireddy, Xiyang Yuan(2019), MIT SCM 연구. https://dspace.mit.edu/entities/publication/b6dd19e8-4c22-4ae1-af35-f120c411268c ; https://hdl.handle.net/1721.1/121317 | 2015년 10월~2018년 9월 TMC 자료, 주요 운송사 거절률이 두 시장 기간 사이 거의 두 배. 백업 +9~12%, 스폿 +23~35%는 Acocella et al.(2020)에서 해당 연구 결과로 인용 | 원 학위논문 전문 접근 실패; 구체 프리미엄은 2020 논문의 인용 경유 수치임. 더 짧은 리드타임이 높은 주운송사 수락과 높은 비용에 상관된다는 이 연구의 결과를 단순한 인과법칙으로 쓰지 않는다 |
| Alex Scott(2015), Transportation Research Part E 81,203–214. https://doi.org/10.1016/j.tre.2015.07.002 ; 동 저자 학위논문(2016), Pennsylvania State University, Chapter 3 표 3-2 https://etda.libraries.psu.edu/files/final_submissions/11865 | 낙찰 견적 24,372건, 전체 입찰 117,158건. 일 단위 리드타임 0→1일의 가격 효과 −17.2%p(계약운임 대비), 다음 날 −11.2%p, 세 번째 날 −5.2%p. 평균 낙찰 스폿 가격 프리미엄은 계약 대비 +96.9% | 낙찰 견적이라는 표본 선택, 장거리와 시장 차이. 30초 틱 단위로 회귀를 외삽하지 않는다 |
| Maksat Taibek, Vikas Chandra(2022), MIT CTL capstone, Dynamic Approach to Freight Transportation Pricing. https://ctl.mit.edu/publications/dynamic-approach-freight-transportation-pricing | 모델 예측: 지수연동 계약으로 수락 2% 개선, 비용 4% 증가(원문 단위 그대로) | 실제 무작위 실험 결과가 아님. 비용이 더 올라갈 수 있다는 반례 |
| Upply, Ti, IRU(2025 Q3), 공식 시장 보고. https://www.iru.org/intelligence/strategic/documents/european-road-freight-rate-development-benchmark-q3-2025 | spot 134.3, contract 134.0 지수 포인트 | 가격수준의 직접 비율이 아니다. 유럽 지수의 유사한 수준이 개별 긴급 운송의 운임 유사성을 보장하지 않음 |
| Upply, Ti, IRU(2026 Q3, 2026-11-10 발표), https://www.iru.org/news-resources/newsroom/european-road-freight-rates-steady-record-highs | contract 148.9, spot 147.6 지수 포인트 | 분기 집계 지수. 현지 긴급 콜아웃의 가격/수락 결합분포 없음 |

PAR의 정확한 단위는 제안된 화물 수에 대한 수락된 화물 수:

$$
PAR_{ijw}^{ab}=\frac{L_{ijw,\rm accepted}^{ab}}{L_{ijw,\rm offered}^{ab}}.
$$

a=화주, b=운송사, i,j=출발·도착 지역, w=주. 수락 여부와 운송 완료 여부는 구분한다. 출처: Acocella et al.(2020) 식 (4), 위 공개 원문.

Scott의 학위논문 표 3-2 낙찰 견적 열의 리드타임 관련 회귀 부분은 (다른 설명변수 고정)

$$
\Delta(P_{\rm spot}/P_{\rm contract})=-0.202 L+0.030 L^2,\qquad L\ {\rm in\ days}.
$$

이 식은 해당 표본과 추정 범위의 차이식이지 가격 전체 예측식이 아니다. 0→3일 변화는 −0.336(계약운임의 33.6%에 해당)이다. 학위논문의 프리미엄 예시 1.969→1.797→1.685→1.633은 원문 표기대로 보존한다. 1일/시간 이하의 정확한 응급 호출 효과는 not found. 출처: https://etda.libraries.psu.edu/files/final_submissions/11865 표 3-2 및 그림 3-1.

### 5.3 정립된 부분 / 제한적 관행 / 미해결 주장

| 판정 | 내용 | 근거 |
|---|---|---|
| 정립(계약 구조 및 특정 시장 실증) | 계약 운임이 존재해도 물량과 수락이 확정되지 않을 수 있음. 시장 국면에 따라 관측 수락·운임이 변함 | https://doi.org/10.1111/jbl.12333 ; https://doi.org/10.1016/j.tre.2020.102073 |
| 특정 계산실험에서 정립 | 일부 운송 네트워크에서 자체/전용과 스폿을 혼합하는 비용 이점 | https://doi.org/10.1016/j.ejdp.2022.100022 |
| 일반 관행이나 계약별 상이 | 단계별 대체 운송사 요청, 스폿 단건 가격 협의, 취소료 | https://doi.org/10.1111/jbl.12333 ; https://help.uber.com/freight/shipper/article/using-uber-freight-shipping?nodeId=9121b6ef-79e8-4340-b3e4-0b6bbaa213c5 |
| 제한적/상충 | 계약 관계나 리드타임의 수락 효과는 표본·시장 상태에 따라 달라짐 | https://doi.org/10.1016/j.tre.2020.102073 ; https://hdl.handle.net/1721.1/121317 |
| not found | 자동차 조립 공장의 30초 틱 단위로 보정 가능한 긴급 호출 성공률·운임·동시 가용성·정지비 절감의 결합 실증 | 위 문헌의 범위 밖, 현지 조달 기록 필요 |

보유 차량 비용 자료의 대조 사례: Alex Leslie & Dan Murray, ATRI(2025), An Analysis of the Operational Costs of Trucking: 2025 Update. 2024년 미국 유상 운송사 조사 평균 USD 2.26/mile, USD 90.89/hour; 비용 항목을 조사한 자료다. 출처: TRB 공식 기록 https://trid.trb.org/View/2570650 . ATRI의 2026년 공식 발표에 따르면 2025년 평균은 USD 2.336/mile이었다. https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ . 지역·연도·비용 구조가 다른 자료이므로 TAKT 보유비를 이 값으로 덮어쓰지 않는다.

## 6. 재현 가능한 데이터·벤치마크·구현

### 6.1 DB Schenker 논문 변환 벤치마크

[계산실험] 출판본 §5.1의 변환 규칙은 다음과 같다(모델 테스트용이며 실제 수요·단가 데이터가 아님).

1. 원 VRPTW의 depot node 0 제외.
2. 원 수요/적재량/서비스 시간 데이터 제외.
3. N개 노드에 대해 n과 N/2+n을 픽업-배송 쌍으로 만든다.
4. 유클리드 거리와 픽업 시작 시간창을 6배 확대, 거리를 가장 가까운 정수로 반올림한다.
5. 장소 운영시간 06:00–18:00; 변환한 시작 시각으로 픽업 날짜를 결정하고 그날의 시간창을 적용한다. 배송 시간창은 픽업 시간창을 기준으로 구성한다.
6. FCT 1.06 EUR/km, 스폿 1.75/1.40/1.15 EUR/km의 구간별 요율, 최소거리는 픽업이 있는 계획일당 250 km로 설정한다.

출처: https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf §5.1, 표 4.

| 변환 클래스 | 전량 스폿 대비 혼합 평균 절감(논문 서술) | 자체 처리 요청 비율 |
|---|---:|---:|
| C, clustered | 0.5% | 약 5% |
| R 및 RC, random / random-clustered | 0.2% | 약 2% |

대표 행(표 5 비용, 천 EUR): C500 전량 전용 921.2, 전량 스폿 881.0, 혼합 876.0; R500 1017.9/910.9/908.4; RC500 1039.2/929.5/927.5. 큰 절감이 항상 나오는 것이 아니며 변환 벤치마크의 개선폭은 작다. 출처: 동일 논문 §5.1, 표 5.

원 논문의 실험 코드 C++11/ALNS를 설명하지만 공개된 동일 코드 및 정확한 변환 완료 파일 다운로드 URL은 이번 검색에서 not found. 원본 SINTEF 벤치마크로 변환기를 재현할 수 있으나 논문에 없는 세부 시간창 생성·인스턴스 선택·반올림 차이는 재현 보고서에 기록해야 한다. 원본 고객 200/400/600/800/1000 표기와 논문 표의 100~500 표기를 무조건 동일한 노드 수로 대응시키지 말고, 실제 변환 파일의 N/2 쌍 여부를 먼저 확인한다.

### 6.2 공개 자원과 사용 가능 범위

| 자원/원 출처 | 형태 및 접근 | X008에 사용할 내용 | 없는 정보 |
|---|---|---|---|
| Gehring & Homberger 확장 VRPTW, SINTEF TOP https://www.sintef.no/projectweb/top/vrptw/homberger-benchmark/ | 인스턴스 ZIP/기존 해 | 좌표, 시간창, 경로 회귀시험 | 실제 스폿 가격·수락·노쇼 |
| Li & Lim PDPTW, SINTEF TOP https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ | 약 100~1000개 task의 쌍 데이터, ZIP | 같은 차량의 픽업→배송 순서, 수송 제약 확인 | 자동차 BOM 및 운송 시장 동학 |
| VRP-REP https://vrp-rep.org/ | 공개 벤치마크·해·검사 코드 플랫폼 | 정적 경로 결과 비교 및 스키마 참고 | DB Schenker 원시 시장 자료는 not found |
| Kevin Leyton-Brown, Mark Pearson, Yoav Shoham(2000), ACM EC, CATS. https://www.cs.ubc.ca/~kevinlb/CATS/ ; https://github.com/kevinlb1/CATS | 공개 조합경매 인스턴스 생성 코드 | 전략 입찰의 winner determination 테스트 | 실제 화주 요청/수락/실제 배송 및 취소 이력 |
| Google OR-Tools https://github.com/google/or-tools ; https://developers.google.com/optimization/routing/pickup_delivery ; https://developers.google.com/optimization/routing | 공개 경로 최적화 구현 및 공식 예제 | 픽업/배송 같은 차량, 선후 제약, 용량·시간창 | 호출시장·자재 정지비는 별도 구현 |
| DAT iQ https://www.dat.com/company/news-events/news-releases/dat-iq-surpasses-1-trillion-in-freight-transaction-data | 사업자 시장거래 분석 자료, 2024년 발표 약 6.7억 송장 | 북미 운임 벤치마크 후보 | 개별 실패 견적·수락/거절 시각의 공개 원자료 not found |
| SONAR https://www.freightwaves.com/news/sonar-releases-new-tender-data-sonar-truckload-volume-index-stvi-and-sonar-truckload-rejection-index-stri | 운송 요청·거절 지수의 사업자 설명 | 시장 혼잡 국면의 외부 대조 지수 | 공장별 원시 요청 데이터 및 비상 출동 성공의 공개 분포 not found |
| IRU/Ti/Upply https://www.iru.org/intelligence/strategic/documents/european-road-freight-rate-development-benchmark-q3-2025 | 분기별 유럽 운임 시장 벤치마크 | 유럽 시장 국면·운임 지수 검토 | 건별 호출 가격·가용성·실제 도착 |
| TMC/CH Robinson 파트너 자료, Great Expectations, https://journals.sagepub.com/doi/full/10.1177/10591478241277463 | 논문의 데이터 방법 설명(2015~2019, 미국 250mile 초과, 68화주/395운송 공급자; 필터 후 318,466건) | tender sequence 데이터 구조의 참고 | 실제 원시 거래 다운로드 not found |

공개 조달 벤치마크와 시장 거래자료를 엄밀히 구별한다. 조합경매 인스턴스는 입찰 알고리즘 시험에 유용하지만, CATS에서 생성한 가상 가격으로 호출 성공률을 보정하는 것은 타당하지 않다. OR-Tools에서 요청을 drop하는 옵션은 테스트 편의 기능일 뿐, 위탁 성공을 뜻하지 않는다. 외부 차량도 실제 픽업/배송을 해야 한다.

보완 문헌: Goeke, Gschwind, Schneider(2019) https://doi.org/10.1016/j.dam.2018.10.015 ; Dabia, Lai, Vigo(2019) https://doi.org/10.1287/trsc.2018.0852 . 기존 VRPPC의 단건 위탁비를 참고하되, 자동으로 성공하는 외주 옵션을 그대로 옮기지 않는다.

### 6.3 데이터 계약: 필요한 최소 원시 필드

[제안] 호출 실험의 입력과 출력 스키마는 다음을 권고한다.

| 그룹 | 필드 |
|---|---|
| ID | board, scenario_id, seed, demand_id, shipment_id, work_order_id, request_id, carrier_id, quote_id, vehicle_id |
| 요청 | request_tick, target_pickup_tick, target_delivery_tick, expected_need_tick, origin, destination, weight, volume, item quantities, equipment, urgency |
| 견적 | quote_received_tick, valid_until_tick, price_currency, price_base, expected_accessorials, price_type, contractual_capacity |
| 수락·실패 | tender_status, response_tick, reject_reason, booking_tick, cancel_actor, cancel_tick, cancellation_charge, timeout, no_show, retry_parent |
| 물리 | actual_position_at_assignment, available_from_tick, driver_remaining_drive/rest, empty_distance, pickup_arrival, load_start/end, delivery_arrival, unload_end, accepted_qty |
| 시장 | region/time market state, reported available trucks, competing external demand, own and carrier committed slots |
| 비용 | paid fare, separate surcharge, toll/parking/detention, request/cancel charge, invoice ID, accounting accrual, currency conversion provenance |
| 결과 | resolved_at, original_order_due, completion_tick, stop_ticks, terminal_open_qty, terminal_in_transit_qty |

수락률은 완료한 사례가 아니라 전체 적격 요청을 분모로 한다. 시간 초과·거절·가격 초과·취소의 각각의 분모를 정의하고 로그의 누락률도 보고한다. 견적이 없거나 운송사가 거절한 사례의 실제 운임은 not found로 보존하고 성공 건의 평균을 대신 넣지 않는다.

별도 정의 예시:
- Quote coverage = 유효 견적을 받은 요청 / 전체 요청.
- Offer acceptance = 운송사 확정 수락 / 적격 tender 발송.
- Request-to-usable = 필요 시각 이전 실제 입고 건수 / 전체 유효 요청(거절, 미배정, 노쇼 포함).
- Carrier cancellation = 운송사 취소 / 확정 배정.
- Late physical delivery = 필요 시각을 넘긴 입고 / 실제 입고 건수(전체 요청 기반 성공률을 함께 제시).
- Market saturation = 외부 슬롯 수요가 실제 공급을 초과한 틱 / 관측 틱.

반복 견적의 request ID 기준과 shipment ID 기준 통계를 둘 다 낸다. 한 화물에 대한 재요청을 독립 성공 기회로 세어 가용성을 과대평가하지 않는다.

## 7. 손익분기식: 29대+콜아웃과 상시 증차의 정량 비교

### 7.1 일반식 — 실제 장부를 사용

[제안: §3 목적함수의 차이 유도] A는 29+k대 보유, B는 29대+유한 외부 호출로 둔다. 동일 실험기간 H에서 각 팔의 보유 변동비 V_A,V_B, 정지비 S_A,S_B, 기존 마감 지각비 L_A,L_B, 기타 비용 O_A,O_B를 계산한다. B의 예약료 G 및 호출 비용 U를 포함하면,

$$
\Delta C=C_B-C_A=
G+U-kF_H+
(V_B-V_A)+(S_B-S_A)+(L_B-L_A)+(O_B-O_A).
$$

따라서 외부 호출의 기대 경제성 필요충분 조건(기대비용 기준)은

$$
\mathbb E[G+U+\Delta V+\Delta S+\Delta L+\Delta O]<kF_H.
$$

이는 동일 범위와 기간의 회계에서 성립하는 항등식이다. 양의 차이는 B가 A보다 비쌈을 뜻한다. 예약료와 실패 비용을 포함한 실제 지출이 필요하다. OTIF, 법규 위반, 말기 미해결에 대한 서비스 제한을 만족하는 경우에만 경제성 판단이 유효하다.

요청 건당 통일 가격 P를 가정하여 민감도 해석을 하는 경우, A_bill은 청구 대상 호출 건수, U_other는 나머지 외부 비용이다.

$$
P_{\max}=\frac{kF_H-G-\mathbb E[U_{\rm other}+\Delta V+\Delta S+\Delta L+\Delta O]}
{\mathbb E[A_{\rm bill}]}.
$$

분모가 양수이며, 호출 횟수·장부 차이가 고정된 국소 민감도에서만 의미가 있다. 가격 변화가 수락/정책을 바꾸는 경우 각 가격마다 다시 시뮬레이션해야 한다. 가격 상한이 음수라면 그 조건에서는 양의 호출료로는 이길 수 없다. 분모 0은 호출 자체가 사용되지 않는 경우이며 가격 상한은 NA.

**현재 실제 P_max: not found.** 29대와 증차 팔의 동일 시나리오별 고정비/변동비 분해, 실제 외부 견적과 거절·지연 자료가 필요하다.

### 7.2 단일 위기/슬롯의 해석 가능한 축약 모형

[제안: 가정 명시] 확장된 보유 차량 k대가 충격을 해결하는 경우를 기준으로, H 동안 추가 처리 필요한 위기 건수 m, 건당 보유 추가 가동비 v, 호출 요청비 a, 유효 시간 내 호출 성공확률 p, 성공시 요금 s와 잔여 지연비 d, 실패 시 대체 운송비·정지/지각의 추가 비용 h를 가정한다. h는 실제 장부에서 A 대비 발생한 추가 비용이고 이미 실패 요금을 포함한다. 비교의 동일한 나머지 비용을 상쇄하면,

$$
C_A^{\rm inc}=kF_H+mv,
$$

$$
\mathbb E[C_B^{\rm inc}]=G+m[a+p(s+d)+(1-p)h].
$$

상기 단순식에서는 성공 요금과 지연이 일정하고 위기 건수/성공률이 동질적이며 상시 증차가 이 위기 서비스를 수행할 수 있다고 가정했다. 현실에는 상시 차량도 휴식 중/고장/다른 작업으로 미해결할 수 있으므로 실제 판에서는 §7.1을 사용한다. FTL 스폿 수락률과 여기서 정의한 p(필요 시각까지 성공)는 동일하지 않다.

$$
s < \frac{kF_H-G}{mp}+\frac{v-a}{p}-d-\frac{1-p}{p}h,\quad p>0.
$$

또한 h>s+d이면 수락/도착 성공률의 손익분기 조건은

$$
p>\frac{a+h-v-(kF_H-G)/m}{h-s-d}.
$$

우변이 1 이상이면 이 축약 조건에서는 달성 가능한 p가 없고, 음수면 비용만으로는 p=0도 유리할 수 있으나 서비스/말기 제한이 이를 금지할 수 있다. h=s+d이면 p에 무관하며, h<s+d이면 부등호 방향이 역전한다. p=0은 별도로 비용 G+m(a+h)와 서비스 실패를 비교한다.

유한 외부 공급 때문에 실현 가능한 성공확률에는 추가 상한이 있다. 동시에 n개의 적격 위기가 존재하고 그 기간에 사용할 수 있는 슬롯이 K개이며 슬롯당 하나의 위기만 처리 가능하다면 (해당 슬롯이 재사용될 시간이 없는 단순 경우)

$$
\frac{\#\mathrm{useful\ completions}}{n}\le\frac{\min(K,n)}{n}.
$$

수락률 100%의 가정이라도 n>K라면 전체 성공은 불가능하다. 실제로는 차량 재사용 시간, 노선별 자격, BOM 결합 및 도크를 고려해야 한다.

### 7.3 무차원 반증용 수치 예제 (시장 추정 아님)

실제 시장 자료가 없어 임의의 EUR 운임이나 호출 성공률을 추정하지 않는다. 다만 손익분기 식의 기계적 작동을 검증하기 위해 단위를 정규화한 가상 예제를 제공한다. 고정비 절약 kF_H−G를 1, m=1, v=a=d=0으로 가정하고 h를 고정비 절약의 2배, 5배, 10배로 둔다. s_max는 고정비 절약 1에 대한 성공 운임의 비율이다. 이들은 실측치가 아니라 결정경계의 단위 테스트다.

| p 가상값 | h=2: s_max | h=5: s_max | h=10: s_max |
|---:|---:|---:|---:|
| 0.50 | 0.00 | −3.00 | −8.00 |
| 0.80 | 0.75 | 0.00 | −1.25 |
| 0.95 | 0.9474 | 0.7895 | 0.5263 |
| 1.00 | 1.00 | 1.00 | 1.00 |

계산식 s_max=(1−(1−p)h)/p. 엄격 개선에는 s가 표 값보다 낮아야 한다. 실패비가 커질수록 성공률이 조금만 낮아도 가격의 허용 영역이 사라지는 모습을 보인다. 이 예시는 p나 h의 현실성에 관한 주장이 아니며 실제 29대 시뮬레이션의 성과를 대신하지 않는다.

### 7.4 호출 시점의 정책: 위기 해소의 한계가치로 결정

[제안] 현재 관측 상태에서 외부 요청을 하지 않고 기존 경로를 계속하는 정책을 hold, 외부 요청 또는 수락 후 가능한 대체 정책을 call로 둔다.

$$
B_r(t)=\mathbb E[C_{\rm fixed\ ledger}^{\rm hold}-C_{\rm fixed\ ledger}^{\rm call}\mid\mathcal F_t].
$$

B_r>0은 기대 절감을 의미한다. 구매비 포함 여부를 명시하고, 포함된 가격을 다시 차감하지 않는다. 실시간 실행은 제한된 후보 비교/사전 검증된 경량 예측으로 하고, 이미 확보된 부품만 더 운반하는 요청보다 실제 조립의 부족 BOM 전체를 해결할 수 있는 묶음을 평가한다. 하나의 작지를 두 화물이 함께 구제하는 경우 각 화물에 작지 전체의 이득을 이중 부여하지 않는다. 임의의 트럭 한 대 가치 평균(내부 2.16)을 고정 스폿가격 상한으로 치환하지 않는다.

## 8. 실행 가능한 짝 비교 실험

### 8.1 실험 팔과 동일 조건

[제안] 아래는 사전 등록할 실험 팔이며 결과가 아니다. 상시 추가 차량 수 k=1,…,11은 기준 29~40의 기존 검토 범위를 포함하도록 선정한 연구 설계다. 이 외의 대수는 결과를 확인한 뒤 유리하게 추가하지 않는다.

| 팔 | 보유 | 외부 | 목적 |
|---|---:|---|---|
| A0 | 29 | 없음 | 현재 기준판; 기존 dispatch 그대로 |
| A_k | 29+k | 없음 | k=1~11 상시 증차의 비용-서비스 곡선 |
| B_K | 29 | 스폿 유한 K | 호출 후보; 견적/실패/리드타임 모델 |
| C_M | 29 | 전용 예약 M 및 계약 내 호출 | 예약료가 있는 확보권의 가치 |
| D_kK | 29+k | 제한 호출 | 혼합의 추가 대안; 별도 비교 |
| O_K | 29 | 유한 K, 즉시/확정/무실패라는 낙관 가정 | 시장 실측 아님, 제한된 이상적 서비스 상한에 가까운 진단 |
| N | 29 | 요청 API 동작하되 공급 0 또는 전부 거절 | 실패 회계/물리 동등성 검증 |

O_K의 낙관 조건은 정책 및 비용에 따라 엄밀한 수학적 상한이 되지 않을 수 있다. 실행 제약을 완화한 진단 전용이며 채택 비교군에서 제외한다. 공급 0 팔에서 요청비/대기정책을 꺼 두면 A0과 물리 및 장부가 일치해야 한다. 요청비나 대기를 켜면 그 차이만 정확히 나타나야 한다.

공통 조건: 같은 판, 같은 H, 초기 재고/작지/차량 배치·생산능력·BOM·도크 운영·외생 수요와 공급 충격·연료비 등 동일. 신규 보유 차량의 초기 위치, 운전자 가용/근무 이력은 모든 증차 팔에 사전 등록한 합리적 규칙을 사용한다. 호출 팔에만 무료 예비 운전자, 추가 생산, 우선 도크, 순간 이동, 신규 도로 또는 기존 빈 복귀 규칙 변경을 허용하지 않는다. 기존 dispatch를 보정해야 한다면 동일한 버전을 A/B 모두에 적용하고 이전 버전과의 비교는 별도 실험으로 한다.

### 8.2 시장 파라미터와 충격 구성

| 변수 | 우선 실측 | 실측 없을 때 시험 |
|---|---|---|
| K_z(t) / M | 지역·차종별 동시 가용/예약 슬롯 | 0,1,2,4,8,11 등 유한 정수 진단격자; 현지 현실성 미확정 |
| p 및 지연 결합 | 요청-견적-수락-실제 입고 로그 | 0,0.25,0.5,0.75,0.9,1 등의 단위 민감도; 시장 관측치로 주장하지 않음 |
| 호출료 | 실제 견적/청구·유효기간·취소조건 | 기존 장부 기반 손익분기 P_max 대비 비율을 격자로 사용, EUR 시장 추정 금지 |
| 응답/이동 시간 | 공급자/차종별 실제 분포 | 즉시(진단), 예측된 필요시각 이전/동일/이후 등 상대 리드타임 스트레스 |
| 공급 충격 상관 | 같은 시장 국면의 공급/가격/수요 관측 | 독립 대 공통 혼잡, 완전 동시 공급 경색은 스트레스 대안 |
| 재요청/취소 | 실제 순차 요청과 TONU 계약 | 무료 실패와 유료 실패를 분리, 취소 조건별 실험 |

가상 격자는 스폿 시장 실측을 대신하지 않는다. §5의 미국 계약 PAR/운임 프리미엄 및 유럽 지수는 방향과 스트레스 설계의 근거이지 K,p,L의 보정값이 아니다. 실제 가격 지역(€/km 또는 건당 €)과 TAKT 비용단위의 변환 규칙은 내부 장부의 현행 정의를 이용하고 없으면 not found.

충격 구성: 평시, 단일 품목 급감, 동시 다품목 부족, 상류 생산차질, 외생 수요 급증, 도크 혼잡, 교통·시장 공동 경색. 단순 차량 증차로 풀 수 없는 순수 생산차질도 포함하여 호출이 왜 실패하는지 확인한다. 충격 발생일시/강도/기간의 실측 분포는 not found이므로 원래 판의 외생 수요 분포를 주시험에서 그대로 재생하고 별도 스트레스 시나리오만 명시적으로 변경한다. 실험 팔의 상태에 따라 외생 demand shock 자체를 다시 뽑지 않는다.

### 8.3 동등 비용 비교: 예산과 실제 장부를 동시에

1. A_k의 추가 고정비 kF_H와 실제 변동비를 산출한다.
2. B/C는 사전 확정 예약료+예상 호출료의 예산 한도를 별도 기록한다. 같은 예산 한도 비교에서 운영 중 예상 지출이 예산을 넘으면 새로운 호출을 승인하지 않고 남은 수요는 기존 차량/대기 및 기존 비용에 남긴다. 예산 초과를 숨기지 않는다.
3. 무제한 호출 예산은 별도의 unconstrained 실험으로 표시한다. 보유 증차의 비용 곡선과 실제 평균 총지출, OTIF를 비교한다.
4. 모든 정책의 총비용을 기존 장부로 계산한다. 차량 비용만 맞추었다고 전체 비용을 맞춘 것은 아니다. 호출 팔이 더 낮은 총비용·동등 이상의 서비스일 때만 우월하다고 판단한다.
5. 최적의 A_k와 최적 B_K 선정은 학습 시드에서 한다. 보지 않은 확인 시드에서 비교한다. 사후에 가장 좋은 시드/가격 조합만 선별하지 않는다.

비교 목적에 따라 총비용-OTIF의 파레토 전선, 운송 예산을 맞춘 서비스 비교, 고정 서비스 제약하의 비용 최소화 세 가지를 별도 제시할 수 있다. 주요 판정은 기존의 relative cost bound, OTIF margin, no new legal violations, no new blocked work orders 계약을 그대로 읽어 적용한다. 정확한 수치 마진의 내부 승인값은 제공되지 않아 not found; 임의로 변경하지 않는다.

### 8.4 공통 난수와 통계

Clark(1990), Proceedings of the Winter Simulation Conference, Use of Common Random Numbers in Comparing Alternatives는 유한기간 대안 비교에서 공통 난수를 사용한다. 출처: https://informs-sim.org/wsc90papers/1990_0066.pdf . Law(2004), Statistical Analysis of Simulation Output Data: The Practical State of the Art, WSC, 반복수와 시뮬레이션 출력 통계를 논의한다. https://www.informs-sim.org/wsc04papers/009.pdf .

[제안] 난수는 호출로 이벤트 소비순서가 달라져도 공통 충격이 일치하도록 스트림을 분리하고 (seed, board, exogenous event kind, entity ID, occurrence index) 등의 고정 키로 추출한다. 외부 시장 난수는 B/C/D의 공통 잠재 시장 상태로 생성하며 A에서도 비교용 외생 시장 경로를 저장할 수 있다. 단지 시드 번호가 같다고 수요가 같았다고 주장하지 말고 수요 ID/수량/납기·외생 충격 해시를 비교한다. 해당 방식은 구현 제안이다.

$$
D_i=C_{B,i}-C_{A_k,i},\quad
\bar D=n^{-1}\sum_i D_i,\quad
s_D^2=(n-1)^{-1}\sum_i(D_i-\bar D)^2.
$$

$$
CI_{1-\alpha}=\bar D\pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}.
$$

상대비용은 예를 들어 D_i/C_{A_k,i}를 정의하고 짝별 비율의 평균과 비용 합계의 비율을 혼동하지 않는다. OTIF 차이는 100×(OTIF_B−OTIF_A) %p로 별도 짝 통계를 계산한다. 위 t 구간은 독립적인 시드 짝 및 평균 차이의 근사 정규성 등 조건에서 사용한다. 분포가 비대칭/꼬리위험이 크면 시드 짝 단위 재표집 및 꼬리 통계를 병기한다. 파일럿의 15짝은 내부 기존 비교 규모를 참고할 뿐 충분한 검정력의 증명은 아니다.

허용 비용 차이 ε_C에 대한 계획 반복수는 파일럿 표준편차 s_D에 따라 대략

$$
n\gtrsim (z_{1-\alpha/2}s_D/\epsilon_C)^2
$$

로 설계하고 사전 정의한 검정력/한쪽 또는 양쪽 판정과 다중 비교 절차에 맞춰 보완한다. 많은 K,p,가격 조합을 시험하므로 탐색 결과는 확인 세트와 분리하며 최종 선택과 보류를 문서화한다. 다섯 판 간 결과를 단순히 동일 분포로 풀링하지 않고 판별·충격별 결과를 먼저 공개한다.

### 8.5 출력표 템플릿 (결과 미실행)

| 비교 | 확인 짝 수 | 총비용 짝 차이와 CI | 정시율 차이와 CI | 정지/지각 분해 | 실패/미해결 | 판정 |
|---|---|---|---|---|---|---|
| A0 vs A_k (각 k) | not found | not found | not found | not found | not found | 미실행 |
| A_k vs B_K | not found | not found | not found | not found | not found | 미실행 |
| A_k vs C_M | not found | not found | not found | not found | not found | 미실행 |
| A_k vs B_K, 공동 경색 | not found | not found | not found | not found | not found | 미실행 |

정지비/지각비/운송료를 분해하고, 고정 장부 총액, terminal accrued 지각(별도), OTIF, 새 blocked 작지 ID, 기한초과 미완료 수량, 외부 운송중 수량, 호출 실패·취소·지연, 견적·청구 차이, 공급 포화 시간, 대기 도크, 빈차거리, 운전자 위반을 출력한다. 각 팔의 동일 운송 요청에 중복 운임/누락 운임이 없는지 합계 대사한다.

## 9. 반증 규칙 및 숨은 외주 실패 탐지

가설 H_X008: 현실적인 계약·시장 데이터로 지지된 유한 외부 공급 및 호출 가격·실패/지연 영역 R_real 중, 29대+호출 정책이 상시 증차 대안보다 동일 외생 수요와 법적 제약하에서 경제적으로 우수한 조건이 존재한다.

[제안] R_real은 현지 공급자 견적, 이행 로그, 실제 시간창과 차종, 계약 유효조건, 비용 단위를 근거로 사전 고정한다. 실측 없이 임의 민감도 영역을 R_real이라고 부르지 않는다.

- **채택 후보:** 보지 않은 확인 시드에서 비용차에 대한 CI가 기존 판정 계약의 비용 경계 안에 있고, 비용 우위를 주장할 경우 0보다 충분히 낮으며, OTIF 허용 마진·새 법 위반 없음·새 blocked 작지 없음 조건을 동시에 만족하고 말기 감사에서 숨은 미해결 증가가 발견되지 않는다.
- **해당 현실 영역 내 반증:** 충분한 확인 실험에서 모든 실현 가능한 호출 정책이 비용-서비스 경계의 적격점을 만들지 못하고, 현실적 시장 범위에서 손익분기 가격이 관측 운임보다 낮거나 필요한 성공률이 관측 가능한 유효 도착률보다 높다는 근거가 확보된다. 단 단순히 유의하지 않다는 것만으로 실패가 입증되지는 않는다.
- **판정 보류:** 유의 구간이 비용/서비스 경계를 가로지르거나, 현실적 시장 영역을 보정할 데이터가 없거나, 실험이 충분하지 않다. 탐색 격자에서 승리하는 점은 가능성만 보인다.
- **즉시 무효:** 위탁 선택만으로 작지 완료, 재고 순간 생성, 외부 요청으로 demand drop, 외부 운전자 규칙 미적용, 외부 공급 무한/공짜, 비용이 종료 경계 밖으로 이동, 시드 외생 수요 불일치, 완전 미래정보 사용.

### 9.1 구현 단계의 불변조건 / 회귀 테스트

| 테스트 | 통과해야 할 조건 |
|---|---|
| no supplier | K=0 또는 거절이면 화물이 운송되지 않음; 작지 수요/납기는 유지 |
| price cap | 확정 가격이 상한 초과 또는 만료이면 배차 금지; 견적 없는 가격 0 처리 금지 |
| capacity race | 두 요청이 마지막 한 슬롯을 동시에 예약해도 하나만 확정 |
| shared market shock | 공급 부족/높은 요금/거절이 동시에 나타날 수 있고 미래 정보가 정책에 전달되지 않음 |
| post-accept cancel | 외부 취소·노쇼 이후 재요청 및 원래 수요가 남고 비용 계정이 정확 |
| shipment conservation | 출발 재고 감소 = 운송중 증가, 실제 하역 후 운송중 감소 = 입고 증가 |
| dock & legal | 외부도 같은 도크 제약 및 운전자 이력/휴식 규칙 적용 |
| termination | 미완료 작지, 미납품 화물, 호출 인보이스 의무가 H에서 사라지지 않음 |
| benchmark static | 수락확정·고정가격·유한 차량으로 축소하면 정적 VRPPC/PDPTW 검사에 부합 |
| CRN identity | 외생 수요 및 공통 충격의 정렬 확인, 추가 호출 난수로 기존 수요가 바뀌지 않음 |
| ledger reconciles | own cost + buy cost + stop + late(close) + 기타 = 기존 장부 총비용(외부 항목 포함) |

### 9.2 권고되는 구현 순서

1. 계측만: 기존 29대 및 29+k대 팔에서 장부 고정/변동비, 위기별 부족 BOM, 도크·차량 대기, 가능한 호출 필요시각, 대수별 가동률·정지비를 기록한다.
2. 외부 운송 엔티티 추가: 가격/용량/응답/물리 흐름/실패를 갖는 독립 모듈. no-supplier 회귀를 통과할 때까지 채택 비교 금지.
3. 낙관 진단과 유한 용량 스트레스: K=0, 1, 다수 및 동시 요청; 비용과 서비스의 기계적 경계 확인.
4. 실측 시장자료 수집·보정: 사업자별 quote/tender/accept/deliver 데이터, 실패 포함, 기간·지역·장비별 보정과 검증.
5. 학습 시드로 정책 및 가격 경계 탐색, 확인 시드로 A_k/B/C/D 비교.
6. 판정 계약에 따라 채택/보류/기각하고 결과·시드·해시·정확한 비용 항목을 기록한다. 공장 또는 법률 규칙의 변경은 별도 명시적 대안 실험으로 수행한다.

## 10. 조사 접근 범위, 불확실성, 참고 자료

시드 2편 모두 DOI 및 원문 텍스트 확인. DB Schenker의 출판본 PDF와 arXiv 원문을 열어 표와 모델을 확인했고, Acocella–Caplice 리뷰는 MIT PDF 및 출판사 검색 인덱스를 읽었다. PDF 페이지 이미지 요청은 일부 캐시 실패(특히 TU Eindhoven DB Schenker 최종본, Acocella et al. 2020)로 해당 표는 PDF 텍스트 추출본으로 대조했다. MIT 리뷰 페이지 이미지는 확인했다. 미국 조달 논문 일부는 출판사 초록/저자 학위논문/대학 메타데이터를 사용했다. Scott(2015)의 수치에는 접근 가능한 2016년 저자 학위논문을 병기했다. 사업자의 서비스 설명은 자체 주장이지 독립 검증된 SLA 성과가 아니다.

참고 문헌(핵심, 위 본문 각 문장·표에 URL을 함께 기재했음):

- Ghilas, V.; Hedtke, I.; Weise, J.; Van Woensel, T. (2022). Spot market versus full charter fleet: Decision support for full truck load tenders. EURO Journal on Decision Processes, 10, 100022. https://doi.org/10.1016/j.ejdp.2022.100022 ; https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf
- Acocella, A.; Caplice, C. (2023). Research on truckload transportation procurement: A review, framework, and future research agenda. Journal of Business Logistics. https://doi.org/10.1111/jbl.12333 ; https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/5/2080/files/2023/04/jbl_2023_caplice_acocella_truckload_trans_procurement.pdf
- Acocella, A.; Caplice, C.; Sheffi, Y. (2020). Elephants or goldfish?: An empirical analysis of carrier reciprocity in dynamic freight markets. Transportation Research Part E, 142, 102073. https://doi.org/10.1016/j.tre.2020.102073 ; https://sheffi.mit.edu/sites/sheffi.mit.edu/files/2021-01/Acocella_Sheffi_Publication%202020.pdf
- Scott, A.; Parker, C.; Craighead, C. W. (2017). Service Refusals in Supply Chains: Drivers and Deterrents of Freight Rejection. Transportation Science, 51(4), 1086–1101. https://doi.org/10.1287/trsc.2016.0677
- Scott, A. (2015). The value of information sharing for truckload shippers. Transportation Research Part E, 81, 203–214. https://doi.org/10.1016/j.tre.2015.07.002
- Scott, F. A. (2016). Service refusals, information sharing, and commitments: Empirical essays in for-hire trucking. PhD dissertation, Pennsylvania State University. https://etda.libraries.psu.edu/files/final_submissions/11865
- Aemireddy, N.; Yuan, X. (2019). Root Cause Analysis and Impact of Unplanned Procurement on Truckload Transportation Costs. MIT. https://hdl.handle.net/1721.1/121317
- Acocella, A.; Caplice, C.; Sheffi, Y. (2022). The End of “Set It and Forget It” Pricing? Opportunities for Market-Based Freight Contracts. MIT repository record, original article metadata/abstract accessed; further numeric coefficients not extracted. https://hdl.handle.net/1721.1/141351 ; https://dspace.mit.edu/entities/publication/282cc73c-e99f-4514-b029-9e661060de52
- Zhang, B.; Yao, T.; Friesz, T. L.; Sun, Y. (2015). A tractable two-stage robust winner determination model for truckload service procurement via combinatorial auctions. Transportation Research Part B, 78, 16–31. https://doi.org/10.1016/j.trb.2015.03.019
- Dabia, S.; Lai, D.; Vigo, D. (2019). An Exact Algorithm for a Rich Vehicle Routing Problem with Private Fleet and Common Carrier. Transportation Science, 53(4),986–1000. https://doi.org/10.1287/trsc.2018.0852
- Goeke, D.; Gschwind, T.; Schneider, M. (2019). Upper and lower bounds for the vehicle-routing problem with private fleet and common carrier. Discrete Applied Mathematics, 264,43–61. https://doi.org/10.1016/j.dam.2018.10.015
- Leyton-Brown, K.; Pearson, M.; Shoham, Y. (2000). Towards a Universal Test Suite for Combinatorial Auction Algorithms. ACM Conference on Electronic Commerce. https://www.cs.ubc.ca/~kevinlb/CATS/
- Clark, G. M. (1990). Use of Common Random Numbers in Comparing Alternatives. Winter Simulation Conference. https://informs-sim.org/wsc90papers/1990_0066.pdf
- Law, A. M. (2004). Statistical Analysis of Simulation Output Data: The Practical State of the Art. Winter Simulation Conference. https://www.informs-sim.org/wsc04papers/009.pdf
- European Parliament and Council (2006, consolidated 2024). Regulation (EC) No 561/2006. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231

핵심 결측 항목: 다섯 판의 현지 실제 콜아웃 가격/시간/수락/취소/유한 가용성 원자료, DB Schenker 원 화물 및 모든 견적과 정확한 ALNS 구현 다운로드, 변환 파일의 완전 재현용 스크립트, TAKT 신규 실행 결과, 현행 판정 계약의 수치 마진: **not found**. 공개 자료가 없다는 존재론적 단정이 아니라 이번 검색에서 확인하지 못했다는 의미다. 29대라는 기준 수와 내부 계측값은 사용자 자료에서 제공되었으며 외부 논문의 실제 차량 수로 주장하지 않는다. 본 연구가 자체 도출한 확률모형, 비용 경계, 유한 공급 가정, 실험격자와 판정 절차는 설계 제안이고 기존 정책의 변경 또는 채택 결정이 아니다.

## 11. 우리 사례의 권고 → 지지 근거

| 권고 | 지지 근거(전체 URL) |
|---|---|
| 29대+유한 호출을 검토하되 상시 증차 우월성을 미리 확정하지 않기 | https://doi.org/10.1016/j.ejdp.2022.100022 ; https://doi.org/10.1111/jbl.12333 |
| 전용 장기 용차·일반 계약·스폿·호출 예약권을 분리하고 2단계 의사결정으로 모델링 | https://doi.org/10.1111/jbl.12333 ; https://doi.org/10.1016/j.trb.2015.03.019 |
| 수락/도착을 분리하고 시장 공동 경색 및 가격의 결합분포를 실측 | https://doi.org/10.1016/j.tre.2020.102073 ; https://doi.org/10.1287/trsc.2016.0677 ; https://doi.org/10.1016/j.tre.2015.07.002 |
| 계약상 비용, 요청 실패, 취소 및 물리 이동을 모두 포함 | https://help.uber.com/freight/shipper/article/using-uber-freight-shipping?nodeId=9121b6ef-79e8-4340-b3e4-0b6bbaa213c5 ; https://doi.org/10.1287/trsc.2018.0852 |
| 외부 운송의 법규·시간창 및 재고 보존, 미납품 감사 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 ; https://developers.google.com/optimization/routing/pickup_delivery ; 사용자 기존 장부·내부 brief |
| 변환 공개 벤치마크로 물류 모델 검증, 시장 계수는 별도 현장 자료로 검증 | https://www.sintef.no/projectweb/top/vrptw/homberger-benchmark/ ; https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/ ; https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf |
| 짝 비교로 고정 장부, OTIF, 숨은 실패를 동시에 판단; 현실 영역에 개선점이 없으면 기각 | https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://www.informs-sim.org/wsc04papers/009.pdf ; 사용자 기존 판정 계약(수치 마진 not found) |
