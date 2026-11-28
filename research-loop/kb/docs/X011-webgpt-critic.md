---
id: X011-webgpt-critic
question_id: X011
domain: logistics
source: webgpt-critic
title: 생산 소로트와 이송 배치 분리
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #11 — 상류 부품을 더 빨리 공급하려면 배차 점수만 바꾸지 말고 생산 완료분의 출고 단위도 검토해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X011 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X011 비판적 연구 보고서 — 소로트가 먼저 도착해도 조립은 더 늦어질 수 있다

조사일: 2026-11-28 KST. 범위: 유한 트럭·다품종 BOM·유한 지평의 자동차 인바운드 물류. Deep Research 미사용. 기존 총론을 GitHub master에서 열어 확인했다(당시 blob b9a5cb1787981ade6389773d052959dbf5137316). 총론의 일반적 설명과 합성 스윕을 되풀이하지 않고, 반례·숨은 가정·재현 가능성·기각 조건에 집중한다. 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X011/webgpt.md

## 0. 판정

**소로트 출고 허용은 검토할 가치가 있으나, 분할 출고를 운송 정책으로 무조건 채택할 근거는 없다.** 특히 차량 경쟁 때문에 다른 조립처의 정지가 증가하면, 대상 조립처의 첫 착수는 빨라지고 대상 정지까지 줄어도 전역 장부는 악화한다. 이는 유한 운송을 포함한 문헌의 제한 조건과 본 보고서 §5의 직접 계산으로 지지된다. https://doi.org/10.1016/j.cie.2024.110790 ; https://doi.org/10.1016/j.simpat.2008.10.002

다만 다음 둘을 혼동하면 반대 주장 자체도 틀린다.

- 단순히 출고 후보를 일찍 공개하고, 물리적 추가 비용 없이 이전의 모든 운송계획을 여전히 선택할 수 있다면, 같은 목적의 **전역 최적값**은 악화할 수 없다(§2.5의 가능집합 포함 증명). 실제 휴리스틱이 더 나빠지는 것과 다른 명제이다.
- 소로트마다 독립 투어를 강제하거나 추가 검사·셋업·도크 작업을 발생시키는 경우에는 기존 계획이 불가능해지거나 비용이 변하므로 최적값 악화도 가능하다.

| 근거 등급 | 이번 판정 |
|---|---|
| 확립(정의·수학적 귀결) | 고정된 총수량에서 추가 작업 점유, 차량 회전 및 BOM의 AND 조건이 가용화 이득을 상쇄하는 반례를 구성할 수 있다. |
| 문헌에서 직접 보고된 조건부 반례 | Wang et al.의 제한 운송 그림; 확률 환경에서 세밀한 분할방식의 우월성이 사라진 Smunt et al.; 자동차 운송 주기 변경 시 비동기화와 운송 개념의 지리적 제한. |
| 본 연구의 직접 계산(합성) | 1대·2조립처와 29대·40조립처에서 자원 경쟁, 운송 창의 불연속, BOM 지연, 미종료 지각비 누락을 확인했다. |
| 독립 실차 실험, 동일 논문 데이터·코드의 재현 실패, 실제 TAKT 29대 paired 효과 | not found. 실패를 입증한 현장 RCT나 저자 결과를 재현하지 못했다는 논문을 발견한 것이 아니다. |
| 채택 판정 | 실제 판의 생산·품질·포장·차량·도크 규격을 계측하기 전까지 기본 정책 변경 보류. |

### 0.1 내부 맥락 — 외부 문헌과 분리

프로젝트 문서에 따르면 EU-LEIPZIG는 H=24,780틱(1틱=30초), 차량 29대, 조립에 필수 5종 자재가 동시에 필요하다. 한 측정의 정지비 약 53.7%, 지각비 32.3%, 단가 각각 100 G/(공장·틱), 5 G/(개·틱)이다. 같은 문서는 차량 가용 0대인 틱 약 90.8%, 가용 트럭-틱 7.7%라는 관측과 정지 점수 레버의 악화 사례를 보고한다. 이는 내부 잠정 수치이고 본 연구에서 원시 판을 다시 돌린 값이 아니다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md

복귀 강제를 없앤 내부 실험도 총비용 방향이 확정되지 않았으며, 도크 대기가 증가하고 정시율과 장부가 엇갈렸다. 이는 소로트의 직접 효과가 아니라, 여유를 만들면 다른 업무에 소진될 수 있다는 **프로젝트 내부의 유사 반례**이다. 미종료 작지의 지각비 누락 및 품목별 단일 재고도 보고되어 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

원자료는 맥 SSD에 있는 것으로 체크리스트에 기록되어 있다. 저장소 루트와 context/files를 조회하고 networkHubSim.ts를 코드 검색했으나 이번 연결에서 실행 가능한 판, 고정 입력, 원시 시드, 품목별 허용 소로트 목록, 정확한 판정 계약 전문은 확보하지 못했다. 연결된 다른 저장소 전체에 존재하지 않는다고 단정하지 않는다. 실제 판 실행: not found. 아래 합성 계산은 연구자가 정한 별도 모형이며 그 결과를 실제 판의 효과 추정치로 제시하지 않는다.

## 1. 반례 중심 문헌 검증

검색어: lot streaming finite transportation resources / transportation queue disciplines / stochastic lot splitting / due-date performance constant utilization / bottleneck batch size / automotive milk-run transport concept selection / synchronization instability / FJSP transportation benchmark / common random numbers guarantees. 기존 총론에 없는 확률적·물류 실측 문헌을 우선했다. 체계적 문헌고찰의 완전한 검색 및 독립 재현 메타분석은 아니다. 세 지정 ScienceDirect URL에 직접 접근했으나 모두 HTTP 403; 출판사 검색 색인의 제목·초록·본문 발췌를 대조했다. 공개 원표를 확인하지 못한 수치는 인용하지 않았다. 다른 출판사·저자 자료도 원문 열기가 실패한 경우 초록/공개 발췌 수준임을 표시한다.

### 1.1 지정 문헌: 긍정 결과를 뒤집을 수 있는 조건만 발췌

| 연구 | 확인된 제한·반례 | 확인하지 못한 것 |
|---|---|---|
| Hao Wang, Tao Peng, Xinyu Li, Junke He, Weipeng Liu, Renzhong Tang (2025; DOI 2024), Computers & Industrial Engineering, 110790, An integrated simulation–optimization method for flexible assembly job shop scheduling with lot streaming and finite transport resources. https://doi.org/10.1016/j.cie.2024.110790 ; https://www.sciencedirect.com/science/article/abs/pii/S0360835224009124 | 출판사 공개 서론의 Fig.1 설명은 A/B 작업이 세 기계를 거쳐 조립되는 예에서 분할의 공기 단축이 운송시간·유한 자원·잘못된 배정으로 약해지거나 없어짐을 명시한다. 기계 전환 셋업, 차량의 용량·수·속도·경로, 네 층의 의사결정을 고려한다. 이는 세 지정 논문 중 직접적인 반대 조건이다. | 그림의 개별 Gantt 수치, 운송 용량별 정확한 손익분기, 동일 인스턴스의 독립 재현·코드: not found. 작업장 이송을 공장 간 도로 운송과 동일시할 수 없다. |
| Lixin Cheng, Qiuhua Tang, Liping Zhang (2024), Engineering Applications of Artificial Intelligence 130, 107729. https://doi.org/10.1016/j.engappai.2023.107729 ; https://www.sciencedirect.com/science/article/pii/S0952197623019139 | 서론은 소량 이송으로 대기시간을 줄이는 대신 셋업이 늘 수 있고, 운송 생략 모형은 현실과 불일치하거나 실행 불가능할 수 있다고 설명한다. 이 때문에 배치 운송으로 여러 제품 부품을 합치는 문제가 별도로 필요하다. | 즉시 독립 출차 대 full-lot 운송의 자동차 원표, 29대 제한에서 효과가 뒤집히는 수치: not found. 저자의 다목적 최적화 결과를 강제 소로트 발차 효과로 해석하면 안 된다. |
| Mohammad Rohaninejad, Zdeněk Hanzálek (2023), International Journal of Production Economics 263, 108958. https://doi.org/10.1016/j.ijpe.2023.108958 ; https://www.sciencedirect.com/science/article/pii/S0925527323001901 | 다계층 물질수지를 작은 시간구간마다 모델링하면 계산 부담이 크다. 논문은 순서 의존 셋업과 유한 기계 용량을 고려한 큰 시간구간 정식화를 제안한다. 이 결과는 기계계획 문제의 증거이다. | 공차 복귀·기사 휴식·공유 도크·29대 경합을 그대로 모델링했다는 근거 및 실제 조립 정지비/OTIF 효과: not found. 30초 틱마다 양품 승인·입고가 선행하는지는 별도 검증 필요. |

### 1.2 새로 찾은 반대·무효·조건부 결과 (기존 총론과 중복 최소화)

| 논문(저자·연도·학술지) | 공개 자료에서 확인된 결과 | 회의적 해석 및 한계 |
|---|---|---|
| Rahime Sancar Edis, Arslan Ornek (2009), Simulation Modelling Practice and Theory 17(2), 442–453, Simulation analysis of lot streaming in job shops with transportation queue disciplines. https://doi.org/10.1016/j.simpat.2008.10.002 ; https://www.sciencedirect.com/science/article/abs/pii/S1569190X08001950 | 확률적 다품종 job shop에서 균등 정수 소로트, 분할 수 1~10, 운송 대기열 우선규칙과 성과 지표 간 상호작용을 비교. 가공·셋업·운송 적하차/주행·주별 수요·경로가 확률 요소다. 저자명은 공개 논문 사본 색인과 대조했다: https://www.academia.edu/812917/Simulation_analysis_of_lot_streaming_in_job_shops_with_transportation_queue_disciplines | 모든 KPI에 공통인 최적 분할 수·배차법을 보장하지 않는다. 정확한 ANOVA 표와 역전 효과량: not found(출판사 403, 사본 직접 열기 robots 거절). |
| Timothy L. Smunt, Arnold H. Buss, Dean H. Kropp (1996), Decision Sciences 27(2), 215–238, Lot Splitting in Stochastic Flow Shop and Job Shop Environments. https://doi.org/10.1111/j.1540-5915.1996.tb00851.x | 확률 동적 job shop에서 분할 방식 자체보다 분할 수가 중요했다. 작은 선발 소로트(flag)가 효과적인 상황은 일부였다. 결정론적 정적 flow shop의 복잡한 크기 최적화 우월성을 확률 환경 전체로 옮길 근거가 약하다. | 로트 스트리밍 일반의 무효 결과는 아니다. 평균/표준편차 flow time 지표로 차량 장부 개선을 보장하지 않는다. 원표 직접 열기 실패; 전체 수치와 유한 도로 운송 조건: not found. |
| Bret J. Wagner, Gary L. Ragatz (1994), Journal of Operations Management 12(1), 13–25, The impact of lot splitting on due date performance. https://doi.org/10.1016/0272-6963(94)90003-5 ; https://www.sciencedirect.com/science/article/pii/0272696394900035 | 5기계 open job shop 시뮬레이션에서 평균 지각 최대 39% 감소를 보고했다. 단, 셋업 크기와 무관한 개선이라는 결론에는 총 이용률(가공+셋업/가용시간)을 일정하게 둔 조건이 붙는다. | 총 이용률을 고정한 결과를 분할 때문에 능력·점유율이 바뀌는 우리 판에 적용하는 것은 가정 위반이다. 39%는 최대 사례, 우리 장부 단가의 예상 절감률이 아니다. |
| Joel Litchfield, Ram Narasimhan (2000), Production and Operations Management 9(4), 336–348, Improving job shop performance through process queue management under transfer batching. https://doi.org/10.1111/j.1937-5956.2000.tb00462.x | 소로트 처리의 연속성을 보호하는 수정 SPT의 이점이 관측된 조건은 많은 이송 배치, 낮은 셋업/처리시간 비율, 작업장 사이 큰 가공시간 변동이었다. 수정 규칙의 성과에 shop loading이 유의한 요인이라는 결과는 얻지 못했다. | 이는 수정 SPT에 대한 조건부/무효 결과이지 차량 혼잡이 중요하지 않다는 증거가 아니다. 원표와 정확한 효과크기: not found. |
| Pyung-Hoi Koo, Robert Bulfin, Shie-Gheun Koh (2007), International Journal of Production Research 45(5), 1215–1231. https://doi.org/10.1080/00207540600675793 | 생산 병목의 셋업 손실을 줄이기 위한 배치 크기와 처리율 최적화를 함께 다뤘다. | 물리적 공정 로트까지 축소하는 정책을 이송 허용과 혼합할 경우 상류 병목 능력 저하를 놓칠 수 있다. 자동차용 셋업 실측치: not found. |
| Anne Meyer, Boris Amberg (2018), Transportation Research Part E 113, 147–169. https://doi.org/10.1016/j.tre.2017.07.004 ; https://www.sciencedirect.com/science/article/pii/S136655451631002X | 독일 Bosch Homburg 실제 공급망 사례와 혼합 운송 방식. 저자들은 유럽의 공급자 분산 거리에서 일본처럼 하루 여러 차례의 소형차 milk-run을 경제적으로 구성하기 어렵다고 설명한다. 고정 투어는 수요 감소 시 적재율 저하, 증가 시 추가 area forwarding을 유발한다. 또한 적재율 50% 미만이어도 다른 운송 방식에 비해 경제적인 사례가 있었다. | 자동차 분야에서 중요한 반대 증거. 그러나 특정 실제 29대 판의 적정 적재율이나 수치 손익분기는 아니다. 적재율 하나로 실패/성공을 판정하는 방법도 틀릴 수 있다. |
| Florian Klug (2023; online 2022), Naval Research Logistics 70(2), 165–183. https://doi.org/10.1002/nav.22089 ; https://onlinelibrary.wiley.com/doi/full/10.1002/nav.22089 | 독일 자동차 제조사 문제에 근거한 실측·모형 연구에서 운송 주기와 지연 변화가 milk-run의 갑작스러운 탈동기화를 만들 수 있음을 보였다. 지역 공급자 4곳의 계획 회전주기 7.85h, 관측 평균 7.81h, 표준편차 0.80h(논문 §4). | 평균 운송시간만으로 분할 정책을 평가하면 주기·변동의 임계점을 놓칠 수 있다. 여기서는 현장 운송 관측과 모형의 동기화 결과를 분리한다. 7.81h는 우리 판 편도시간이 아니며 소로트의 직접 효과량도 아니다. |
| Julian Baals, Simon Emde, Ola Jabali (2026), Transportation Science 60(4), 652–674. https://doi.org/10.1287/trsc.2025.0189 | 고정 milk-run에서 조립 순서가 당일 변경되어 화물 납기가 달라지는 문제를 확률계획으로 다뤘다. 지연·조기 도착·별도 급행 운송 고정비를 명시한다. 계산문제 70개 중 62개를 최적 해결했다고 보고한다. | 완전한 미래 납기/생산순서를 알고 소로트를 예약하는 비교는 정보 우위이다. 급행 차량을 새로 허용하는 것은 29대 폐쇄계와 별도 팔. 62/70은 해법 최적성이지 납기 성공률이 아니다. |

이들 자료는 대부분 모형 실험 또는 특정 사례이며, 자동차 공급망에서 소로트 정책이 일관되게 실패한다는 메타분석이 아니다. 논문별 평균·최대 결과가 다르다는 사실만으로 재현 실패라고 부르지 않는다. 원본 코드·시드로 재현한 반증 논문, 발표된 부정적 실차 실험의 효과 추정/신뢰구간, BMW Leipzig/Regensburg·Škoda Mladá Boleslav·Toyota Mikawa·Hyundai Asan·BMW Spartanburg의 해당 공정별 허용 수량·트럭 제약별 실험: not found.

## 2. 숨은 가정을 드러내는 최소 정식화

아래 수식은 프로젝트에 맞춰 직접 유도한 것이다. 문헌의 수식을 그대로 재인쇄한 것이 아니다. 기반 모델의 출처: Trietsch & Baker (1993), Operations Research 41(6), 1065–1076, https://doi.org/10.1287/opre.41.6.1065 ; Wang et al. (2025), https://doi.org/10.1016/j.cie.2024.110790 ; Cheng et al. (2024), https://doi.org/10.1016/j.engappai.2023.107729 .

### 2.1 출고 단위가 생산능력을 암묵적으로 바꾸지 않도록 한다

| 기호 | 정의·단위 | 실패 모드 |
|---|---|---|
| Q_j, r_j, d_j | 부모 작지 요구 [개], 외생 공개틱, 납기틱 | 소로트별 새 작지를 만들어 OTIF 분모 또는 지각비를 바꿈 |
| Q, q_k | 한 생산 캠페인의 생산 로트, 부분 이송 가능 수량 [개] | 한 트럭 적재 배치와 동일시 |
| s, h, p | 최초 셋업 [틱], 추가 소로트별 설비 점유 [틱], 단위 가공시간 [틱/개] | 추가 셋업을 0으로 선언하거나 생산 가동률 분모를 조정 |
| C_k, G_k, P_k, R_k | 물리 완료, 검사 합격, 포장 승인, 실제 출고 가능 시각 [틱] | WIP 예상량을 승인 양품 재고로 사용 |
| L_k, U_k, e_v | 적재 시작, 입고 승인, 차량 재가용 시각 [틱] | 이동만 계산하고 상하차·빈 복귀·휴게 누락 |
| W_v,V_v,P_v | 차량 허용 kg, m³, 슬롯 | 단순 개수 용량으로 법적 적재량 대체 |
| A_i(t) | 배차에 보이는 승인 미예약·미적재 수량 [개] | 재고에 생산 완료와 release를 각각 더함 |

공정 로트를 그대로 유지하면서 q만 바꿀 때에도 실제 검사·포장 자원 부하를 측정한다. 양품 승인과 가공 완료가 독립적이지 않거나 로트 전체 검사 이후에만 출고할 수 있으면 부분의 실제 R은 부모 완료보다 앞설 수 없다. 자동차 포장 단위의 근거: VDA KLT 표준 안내 https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system . 해당 OEM/품목의 부분 승인 허용 범위는 not found.

$$
\sum_k q_k=Q,\quad q_k\in\mathbb{Z}_{>0},\quad R_k=\max(C_k,G_k,P_k).
$$

$$
A_i(t)=\sum_{k:R_k\le t}q^{good}_k-Q^{reserved,\ not\ loaded}_i(t)-Q^{loaded,cum}_i(t)-Q^{other\ withdrawal,cum}_i(t).
$$

누적항은 같은 공장·품목·생산 범위로 집계하고 반품·취소는 대응 복원 사건으로 계산한다. A_i≥0. 실제 생산 양품, 물리 재고, 출고 후보 공개, 예약, 상차, 입고를 독립 사건으로 둔다. 출고 가능 정보에 미래 생산 예측을 혼합하지 않는다. 내부 재고의 lot ID 부재는 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md 에서 확인했다.

### 2.2 전역 차량이 아닌 국소 차량시간이 한계가 되는 이유

동일 캠페인 내 순차 생산의 단순 모델(올림, 고장, 정지 별도):

$$
C_k=s+p\sum_{a\le k}q_a+(k-1)h,\quad T_{up}(n)=s+pQ+(n-1)h,\quad \mu(n)=Q/T_{up}(n).
$$

$$
\frac{\mu(n)}{\mu(1)}=\frac{s+pQ}{s+pQ+(n-1)h}.
$$

따라서 h>0이고 처리율에 여유가 없다면 더 작은 생산 소로트는 생산능력의 손실이다. 엄격한 비열등 요구에서는 h>0인 경우 이 모형상 명목 능력 저하만으로 기각한다. 실제 추가 작업이 병렬 포장설비에서 이루어지고 생산기계 점유가 없다면 h=0일 수 있으나 별도 포장 자원 제약을 적용해야 한다. Koo et al. https://doi.org/10.1080/00207540600675793 ; 본 식 자체는 직접 유도.

운송 k의 적재부터 차량 재가용까지(모든 시간 틱):

$$
L_k\ge R_k,\quad U_k=L_k+\ell_{load,k}+\tau_{loaded,k}+w_{dock,k}+\ell_{unload,k},\quad
L_{k+1,v}\ge U_{k,v}+\tau_{empty,k,k+1,v}+b_{legal,k,v}.
$$

휴식이 운송 도중 끼면 활동 구간으로 펼친다. 이미 다른 항에 들어간 휴식과 대기는 중복 합산하지 않는다. 각 차량·운전자·도크 점유의 NoOverlap/Cumulative와 구간별 적재량을 검사한다.

$$
\sum_i w_i x_{vei}\le W_v,\quad\sum_i u_i x_{vei}\le V_v,\quad\sum_i a_i x_{vei}\le P_v.
$$

w_i [kg/개], u_i [m³/개], a_i [슬롯/개, 또는 실제 용기별 슬롯]. 축중·총중량·포장·차량 호환·공차·허가·시간창 등은 기존 엔진의 법/물리 게이트를 그대로 적용한다. 기반: Bilge & Ulusoy (1995), Operations Research 43(6), 1058–1070, https://doi.org/10.1287/opre.43.6.1058 ; EU 법 https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng .

첫 하차 시각의 차이는 직전 release의 차이만이 아니다. 동일한 상하차와 편도 이동을 가정하면

$$
U^F_1-U^I_1=(R^F-R^I_1)-(w^I_1-w^F_1).
$$

w는 출고 가능부터 차량 적재 시작까지의 대기. 모든 하차 전 시간이 달라지면 그 차이를 더한다. 추가 대기가 release 앞당김 이상이면 첫 하차조차 빨라지지 않는다. 첫 하차가 빨라졌더라도 후속 차량 경합으로 끝 하차는 늦을 수 있다.

고정 회전 τ, 한 적재당 q, 목표 수요 흐름 D [개/틱]이면 운송에 필요한 차량시간률은 적어도 Dτ/q [트럭-틱/틱]이다. 공유 차량 m의 해당 수송 가용시간 비율 a(0~1), 다른 업무의 차량시간률 b [트럭-틱/틱]에 대해 다음은 필요한 조건이다.

$$
D\tau/q+b\le ma,\qquad q\ge D\tau/(ma-b)\quad(ma>b).
$$

혼재·다중 하차·부분 적재·잔량이 있을 때는 개별 운송 구간의 정확한 횟수와 점유시간으로 바꾼다. 여기서 q는 강제 독립 적재량이지 출고 후보 수량이 아니다. 창, 지역, 기사, 도크가 분리되어 있으면 전역 mH의 합이 만족되어도 각 국소 창에서는 불가능할 수 있다. 이 식은 확률 queueing 정리나 충분조건이 아니며 단순 작업량 보존에서 유도했다. 운송 자원 유한성 및 큐 우선규칙의 근거: https://doi.org/10.1016/j.cie.2024.110790 ; https://doi.org/10.1016/j.simpat.2008.10.002 .

### 2.3 조립 starvation의 정확한 반례

조립 a가 batch b를 시작하려면 수요, 비점유 기계 및 다음 조건을 모두 만족해야 한다.

$$
K_a(t)=\min_{i:\beta_{ai}>0}\lfloor I_{ai}^{usable}(t)/\beta_{ai}\rfloor\ge b.
$$

beta는 완제품 한 개당 필요한 부품 수. 부분 배송으로 A의 재고를 늘려도 다른 필수 B가 0이면 K는 0이다. 해당 A의 조기 도착 이득이 완전히 0인 구간이다. 다음 배치가 물질수지상 언제 시작되는지 관찰해야 하며, 첫 입고 시각/평균 입고 건수의 개선으로 대체하지 않는다. 프로젝트 조건: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

재고는 양품 생산+승인 입고−상차−BOM 소비−폐기이며 품목별 음수 금지. 출고 가능 이벤트 자체는 이미 재고에 등록한 물량을 다시 생산하지 않는다. 실제 5품목 및 상류 원재료 부족으로 전파되는 경우를 반드시 계측한다. 다계층 물질수지 근거: https://doi.org/10.1016/j.ijpe.2023.108958 .

### 2.4 비용: 국소 개선, 전역 손해

기존 장부를 그대로 둔다.

$$
J=\sum_{p,t<H}c_{stop,p}\mathbf{1}[\text{기존 자재 부족 정지 조건}_{pt}]
+\sum_{j:C_j\le H}c_{late,j}Q_j(C_j-d_j)^+
+J_{truck}+J_{hold}+J_{other}.
$$

$J_{truck}$은 임금·감가·연료·마모·자본 등 기존 항, $J_{other}$는 통행료 등 기존 나머지 항이다. 셋업의 직접비가 기존 장부에 없다면 임의 항을 추가하지 않고 점유·생산량으로 판정하며 별도 민감도 분석에서만 추가한다. OTIF는 $|\{j:d_j\in[0,H],C_j\le d_j\}|/|\{j:d_j\in[0,H]\}|$, 닫히지 않은 주문도 분모에 유지. 실제 경계 사건 우선순위는 엔진 것을 사용. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

A=기준, I=분할 정책. 대상 조립처 정지비 절감 S_T, 그 밖의 공장 정지비 증가 D_O로 두면

$$
\Delta J=J_I-J_A=-S_T+D_O+\Delta J_{late}+\Delta J_{truck}+\Delta J_{hold}+\Delta J_{other}.
$$

$\Delta J<0$은 모든 항의 순합이 음수일 때만 성립한다. 추가 차량시간에 그림자가격을 적용할 때는 다른 화물의 손실 D_O 및 지각 증가가 실제 장부에서 이미 포착되면 이중 차감 금지. 국소 후보 점수의 근삿값으로만 사용할 것. 내부 2.16 G/트럭틱은 29→40대 구간 평균 추정, 국소 기회비용으로 확정할 수 없다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

지평 말 누락 비용의 진단 하한(원 장부에 반영하지 않음):

$$
J_{open}^{LB}(H)=\sum_{j:C_j>H \text{ 또는 미종료}}c_{late,j}Q_j(H-d_j)^+ .
$$

취소 불가, 이후 반드시 같은 단가로 부모 주문이 닫힌다는 가정에서 누적 가능한 지각비의 하한이다. 전체 미래 비용 하한은 아니다. 별도 진단 J+J_open^LB와 미완료 수량·건수를 같이 본다. H가 끝나는 순간 미완료를 지우는 방법으로 장부를 개선하면 실패이다. 내부 의심 장부: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 2.5 반대로 반드시 비열등인 조건 (가능집합 정리)

기준의 모든 실행 가능 계획을 F, 더 이른 공개 후 가능한 계획을 I라 하자. (i) 총수량·품질·물리 완료·비용·법 규칙 불변, (ii) 소로트 운송이 선택사항이고 이전 운송을 그대로 재현 가능, (iii) 미래 정보와 목적함수 동일, (iv) 정확한 전역 최소화라면 F⊆I이다. 따라서

$$
\min_{x\in I}J(x)\le\min_{x\in F}J(x).
$$

직접 증명: 기준 최적 계획 x*는 I에서도 가능하며, I의 최적값은 J(x*) 이하이다. 동시에 OTIF 등 기준의 제약도 그대로 유지하면 동일 논리 적용. 별도 생산 셋업이 추가되거나 모든 공개분을 바로 차량에 할당하거나, 기준과 다른 목적/제약을 사용하면 포함 관계가 깨진다. 실제 배차 휴리스틱은 최적화 보장이 없다. 따라서 실패 시 먼저 기준 행동을 그대로 선택할 수 있는지와 기준 replay를 확인하라. 소로트 공개 자체를 이론적으로 해롭다고 일반화하지 말 것.

## 3. 수치 손익분기 및 실차 적용 한계

### 3.1 문헌 보고치와 직접 계산을 구분

| 종류 | 확인된 값/조건 | 해석 |
|---|---|---|
| 유한 운송 makespan 반례 (문헌) | Wang et al. Fig.1의 질적 역전; 시간 수치 not found. https://doi.org/10.1016/j.cie.2024.110790 | 숫자를 그림 추측으로 채우지 않음. |
| 셋업 효과 (문헌) | Wagner & Ragatz의 평균 지각 최대 39% 감소, 총 이용률 고정. https://doi.org/10.1016/0272-6963(94)90003-5 | 생산능력이 달라지는 상황의 보장 아님. |
| 자동차 운송 구조 (문헌) | 독일 사례: 적재율 50% 미만이어도 대안보다 경제적일 수 있음. https://doi.org/10.1016/j.tre.2017.07.004 | 적재율 최저 컷을 성공조건으로 일반화 금지. |
| 자동차 실제 운송시간 (문헌) | Klug: 회전주기 7.81±0.80h(평균±표준편차). https://doi.org/10.1002/nav.22089 | 약 937.2±96틱의 회전주기로 환산되나 특정 사례의 관측이고 본 판의 편도값 아님. |
| 발표된 자동차 batch 크기별·유한 트럭수별 정지비 손익분기 | not found | §5 직접 수치로 대체하되 출처/지위를 혼합하지 않음. |

### 3.2 명목 상류 능력의 임계 (직접 계산)

Q=120, s=10, p=2, 한 캠페인 250틱이라고 **가정**한다. 다음 값은 OEM 측정치가 아닌 가정의 산술 결과다.

| q [개] | 분할 n | h=0일 때 점유 [틱] | h=4 | h=12 | h=12 능력 감소율 |
|---:|---:|---:|---:|---:|---:|
| 120 | 1 | 250 | 250 | 250 | 0% |
| 60 | 2 | 250 | 254 | 262 | 4.58% |
| 40 | 3 | 250 | 258 | 274 | 8.76% |
| 20 | 6 | 250 | 270 | 310 | 19.35% |

처리율 감소율 $1-250/T_{up}$. 실험 지평에 처리량이 우연히 같아도 능력이 떨어진 사실이 사라지지 않는다. 실제로 수요가 충분히 낮으면 손실이 표면화되지 않을 수 있기 때문에 busy time과 다음 캠페인 지연, 포장/검사 자원의 병목도 관측한다.

### 3.3 차량시간 손익분기 (직접 계산, §5의 독립 운송 팔)

29대·20 분할대상+20 기존 유지 조립처가 하루 각각 120개를 필요로 한다. q=120/60/40/20이면 하루 필요한 차량 회전 수는 각각 40/60/80/140. 각 회전 τ=2L+8틱. 차량이 작업 가능한 두 창을 420틱 및 450틱으로 고정하면 차량당 최대 정수 회전은 $\lfloor420/\tau\rfloor+\lfloor450/\tau\rfloor$이다(릴리스·큐를 무시한 낙관적 상한).

| 편도 L [틱] | 회전 τ [틱] | 29대 하루 최대 회전 | 140회(q20) | 80회(q40) | 60회(q60) |
|---:|---:|---:|---|---|---|
| 20 | 48 | 493 | 상한 이내 | 상한 이내 | 상한 이내 |
| 60 | 128 | 174 | 상한 이내 | 상한 이내 | 상한 이내 |
| 90 | 188 | 116 | 초과 | 상한 이내 | 상한 이내 |
| 120 | 248 | 58 | 초과 | 초과 | 초과 |

이는 매일 필요한 전량을 그날 이송하기 위한 필요조건이다. 기한이 충분하고 다음 날 여유가 있으면 이월이 가능하지만 반복되는 고정 수요에서 누적 경합을 없애지는 못한다. L=120의 q60도 작업량만 보면 부족하다. 상한을 충족한다고 정시 보장은 아니며 §5에서 L=60, q60도 비용 악화가 실제 발생했다.

### 3.4 자동차 적용의 물리적 제한

- 생산 소로트 분리 가능 집합과 포장/검사/출고 단위의 교집합을 품목·공정별로 승인받는다. 금형·일괄 공정의 사이클 중 임의 배출과 실제 양품 승인 이전 출하는 실험에서 허용하지 않는다. 실제 허용집합 not found. VDA 포장 체계 https://www.vda.de/en/news/publications/publication/small-load-carrier--klt--system .
- 실제 운송은 거리를 비롯해 순회/허브 복귀, 도크 창, 수요 변동이 함께 결정한다. 일본의 지역 순환 패턴을 유럽 장거리 판에 그대로 강제하지 않는다. Meyer & Amberg https://doi.org/10.1016/j.tre.2017.07.004 ; Klug https://doi.org/10.1002/nav.22089 .
- 합성 계산의 차량 120개 용량은 가정이다. 실제 kg/m³/슬롯/축중·완충포장·온도/위험물 등 품목 적합성은 not found. 법 운전·휴식 규칙을 완화해서 효과를 만들어내지 않는다. EU 공식 https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng . 주간·연속 2주 운전 및 근무시간도 실제 적용 규칙을 별도로 검증하며 다른 나라의 법은 해당 판 원래 제약을 사용한다.

## 4. 공개 벤치마크 — 무엇을 검증하지 못하는가

| 자료 | 접근·내용 | 반증 시험에서의 활용과 경계 |
|---|---|---|
| Reijnen, Smit, H. Zhang, Wu, Bukhsh, Y. Zhang (2026), Annals of Mathematics and Artificial Intelligence. https://doi.org/10.1007/s10472-026-10007-3 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances | Springer 공개 논문과 저장소 README 직접 열기 성공. FAJSP, 셋업 변형, 동적 문제 및 MILP/CP-SAT 등 해법의 공동 벤치마크. | 조립 DAG 선행, 작업량·선행 위반 검증. 도로 운송·법적 휴식·기존 장부가 모두 포함된 인스턴스는 not found. |
| Lucas Berterottière, Stéphane Dauzère-Pérès, Claude Yugma (2024), European Journal of Operational Research 312(3), 890–909, Flexible job-shop scheduling with transportation resources. https://doi.org/10.1016/j.ejor.2023.07.036 ; https://github.com/lucasberter/FJSPT | 저장소 README/디렉터리 공개 확인. FJSPT 인스턴스·결과와 travel times 자료, 여러 계열을 제공. HAL https://hal.science/emse-04408332v1 직접 열기는 접근 거절. | 공차 이동 및 차량 중복 점유·유한 수송 모형의 시험 입력. 논문 전용 실행 코드 및 TAKT의 조립·법·장부 통합 사례 not found. |
| Birgin et al. (2014), Optimization Letters 8, 1417–1431. https://doi.org/10.1007/s11590-013-0669-7 ; https://github.com/ScheduleOpt/benchmarks/blob/main/flexible-jobshop/README.md | 기존 총론 자료. README에는 YFJS 20, DAFJS 30개 및 개별 해/하한 목록. 다수 open으로 표기되어 있다(조회 시점). | 하한과 타당해를 구분하고 최적성 미입증 해를 정답으로 삼지 않는다. 원작의 선행·시간 모델과 확장 모델을 분리한다. |
| 공개 FJSP 모음 https://github.com/SchedulingLab/fjsp-instances/blob/main/README.md | 자료 정확성에 관한 유지관리자 경고와 원 논문 참조 지시. | 같은 파일명·인스턴스라도 원문 대조, index·시간단위·머신 후보의 체크섬 검사. 원본 변환 오류 자체를 방법의 실패로 보고하지 않는다. |

벤치마크의 해법 평균 개선율은 물류 정책의 효과가 아니다. 별도 유한 차량 모형·조립 모형을 각각 통과해도 결합 모델이 올바르다는 보장은 없다. 임의로 교차 결합한 인스턴스는 새 합성 데이터로 명시하고 원래 공개 최적값을 정답으로 재사용하지 않는다. 실제 논문 알고리즘의 독립 재현/실패에 대한 판정은 not found. 지정 3논문의 독립 공개 실행본도 이번 조사에서 not found. 위 저장소의 다운로드/빌드/solver 실행은 이번 연구에서 수행하지 않았다.

## 5. 직접 실행한 반증 스윕 — 같은 차량을 빼앗기는 다른 조립처

### 5.1 설계(모든 수치는 별도 합성 가정)

총론의 실험과 달리 **분할 대상 외의 기존 업무를 고정**하고, 대상의 개선이 다른 곳으로 정지를 이전하는지를 검증했다. Python 표준 라이브러리 사건 모형을 직접 실행했다. 1대·2조립처 소형망과 29대·40조립처 합성판은 실제 지도나 물류 엔진이 아니다. 통계적 반복이 아닌 결정론적 비교다. 외생 수요와 법 준수를 위한 합성 roster를 팔 간 고정했다.

| 항목 | 소형망 | 29대 합성판 |
|---|---:|---:|
| 차량, 기사 | 1, 1 | 29, 29 |
| 조립처·독립 상류 A공급 라인 | 대상 1+기존 1 | 대상 20+기존 20 |
| 지평 H | 1,440틱 | 24,780틱 |
| 작지 공개일(0부터) | 0 | 0,1,2,3,4,7,8 |
| 외부 작지 수·총 완제품 수량 | 2건·240개 | 280건·33,600개 |
| 수량 | 각 작지 Q=120개, 조립 batch=20개; 각 완제품 A 및 B 1개 소비 | 동일 |
| A 생산 | 대상 s=10, p=2; 비대상 s=30, p=1; 상류 원료 충분, 하루 캠페인 1회 | 동일 |
| q 후보 | 120,60,40,20개(합성 포장 20개 단위, 최대 payload 120개) | 동일 |
| h 후보 | 0,4,12틱/추가 소로트(생산기계 점유) | 동일 |
| 편도 L | 20,60,90,120틱 | 동일 |
| 조립시간, 납기 | batch당 30틱; 대상 공개+700틱, 비대상 공개+500틱 | 동일 |
| B | 초기 재고로 전 지평 수요 전량 보유; 별도 스트레스에서 각 작지 공개+400틱까지 사용 불가 | 동일 |
| 투어 | 공동 허브에 위치한 각 독립 A 생산원에서 한 목적지로, 상차4+편도L+하차4+빈 복귀L. 1차량 1회전 1출고 요청. FIFO 공개순, 동시 공개시 비대상 우선·라인 번호 순 | 동일 |

A의 물리 생산 완료를 20개 단위로 모두 계측하되 공개는 q마다 한다. 기준도 같은 물리 완료 시점을 갖는다(h=0에서 동일), 단 Q 전체 완료 뒤 한 운송을 공개. 대상만 q를 변경한다. B는 이미 확보된 부품으로 수송 경쟁을 단순화한 것이고 B가 다른 트럭으로 도착하는 실제 BOM의 일반 모형은 아니다. 스트레스 B gate는 사전에 같은 조건을 모든 비교 팔에 적용하고 수요를 변경하지 않는다.

**법적 제약의 합성 roster:** 하루 2,880틱; 근무가능 [0,420), [510,960), 그 사이 90틱(45분) 휴게. 한 회전은 한 구간 안에 완전히 들어가야 한다. 두 구간 모두 540 연속운전틱 미만, 하루 최대 운전은 870틱 이하, 최소 일일 휴식 1,920틱. 주 5일 근무 뒤 2일 비근무; 0일의 시작을 새 근무주로 두고 이전 2주 운전이 없는 상태로 가정. 주간 근무 40h 이하, 주간 운전 56h·2주 90h 한도 이내. 고정 roster는 법적 최소보다 보수적인 **합성 운영 제약**, 실제 판 운행표나 EU 법 전체를 재현한 것이 아니다. 운전자/차량별 예외·근무 규정·이전 주기 등의 실제 판 구현은 not found. EU 기준 출처: https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng ; 도로 운송 근무시간 https://eur-lex.europa.eu/eli/dir/2002/15/oj/eng .

**장부:** 원 구조 그대로 정지 100G/틱, 지각 5G/(개·틱), 부모 종료시에만 지각 부과; fixed 차량시간 비용 0.5G/대·지평틱, 주행비 0.5G/주행틱, 회전당 기타 직접비 2G, 물리 재고 보관 0.02G/(개·틱). 앞 두 값만 내부 잠정 단가에 맞추었고, 나머지는 연구 가정. 임금/감가의 개별 원가를 독립 추정하지 않고 fixed 합산으로 단순화, 추가 통행료·숙박·도로창 비용은 합성 망에 없다고 가정한다. 수송 중 재고 보관비는 미부과. 설비비 직접 부과 없음, h는 점유로 판정. 실제 모든 장부율·실제 도크·다품목 합적·상류 입력부족은 이 합성 모델에 없음. 내부 단가 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

### 5.2 스윕 전체 요약 — ΔJ, G (반올림)

동일 L, q120 h0을 기준으로 비교. 각 칸은 q60 / q40 / q20의 ΔJ(양수=악화). h별로 3개 후보, 4개 L, 양쪽 망 각각 36개 변화 비교 + 4개 기준. 생산 h>0인 팔은 비용이 내려도 상류 명목 능력 저하 때문에 별도 기각된다.

| 소형망 L | h=0 | h=4 | h=12 |
|---:|---|---|---|
| 20 | -6,548 / -11,770 / -2,108 | -6,143 / -11,780 / -2,132 | -5,333 / -10,174 / -6,336 |
| 60 | +29,166 / +71,209 / +382,084 | +29,161 / +71,199 / +382,060 | +29,152 / +71,180 / +291,900 |
| 90 | +278,543 / +229,743 / +147,811 | +278,538 / +229,734 / +147,787 | +278,529 / +229,714 / +369,535 |
| 120 | +229,802 / +233,685 / +127,152 | +229,797 / +233,675 / +127,128 | +229,787 / +233,656 / +127,080 |

| 29대 합성판 L | h=0 | h=4 | h=12 |
|---:|---|---|---|
| 20 | -1,101,531 / -1,701,885 / -1,679,787 | -1,044,859 / -1,651,619 / -1,485,915 | -931,515 / -1,425,917 / -1,347,651 |
| 60 | +205,867 / +2,372,989 / +46,316,480 | +205,195 / +2,371,645 / +46,313,523 | +229,656 / +2,368,957 / +22,794,162 |
| 90 | +9,245,533 / +23,401,683 / +635,758,283 | +9,244,861 / +23,400,339 / +635,754,952 | +9,243,517 / +23,397,651 / +600,978,882 |
| 120 | +128,127,058 / +655,255,910 / +611,193,209 | +128,126,386 / +655,254,566 / +611,189,878 | +128,125,042 / +655,251,878 / +559,290,751 |

출처: 본 보고서 §7 Python 직접 실행. 큰 값은 고정 FIFO/제한 운송창과 미처리의 연쇄적 이월이 있는 합성 스트레스 결과이지 현장 예측치가 아니다. h가 커지면 일부 비용이 낮아지는 경우가 있는 이유는 공개 순서가 바뀌어 공유 차량을 덜 가로채거나 미종료 비용 누락이 달라지기 때문이다. 이를 셋업 추가의 유리함으로 해석하지 않는다.

### 5.3 h=0의 상세 결과 — 생산능력이 같아도 실패

| 판/편도 L | q | 대상/기존 정지틱 | 닫힌 작지 / 정시 작지 | 회전 수 | 총 장부 G |
|---|---:|---|---|---:|---:|
| 소형 20 |120|278 / 178|2 / 2|2|48,557.6|
| 소형 20 |40|166 / 178|2 / 2|4|36,787.2|
| 소형 60 |120|346 / 218|2 / 2|2|59,764.0|
| 소형 60 |60|488 / 326|2 / 1|3|88,930.0|
| 소형 90 |120|608 / 248|2 / 1|2|143,081.6|
| 소형 90 |20|1,350 / 1,440|0 / 0|3|290,892.8|
| 29대 20 |120|38,920 / 24,920|280 / 280|280|13,968,574.0|
| 29대 20 |60|26,320 / 27,076|280 / 280|420|12,867,042.8|
| 29대 20 |40|22,736 / 24,920|280 / 280|560|12,266,689.2|
| 29대 20 |20|20,678 / 27,188|280 / 280|980|12,288,786.8|
| 29대 60 |120|46,676 / 30,520|280 / 280|280|15,352,602.8|
| 29대 60 |60|37,828 / 38,836|280 / 203|420|15,558,470.0|
| 29대 60 |40|64,960 / 35,756|280 / 280|560|17,725,591.6|
| 29대 60 |20|96,600 / 80,920|280 / 0|980|61,669,082.8|
| 29대 90 |120|85,120 / 34,720|280 / 140|280|27,201,934.0|
| 29대 90 |60|75,152 / 62,440|280 / 189|420|36,447,466.8|
| 29대 90 |40|95,480 / 62,440|280 / 63|560|50,603,617.2|
| 29대 90 |20|475,710 / 430,208|220 / 0|783|662,960,217.2|
| 29대 120 |120|89,320 / 38,920|280 / 140|280|30,590,494.0|
| 29대 120 |60|240,132 / 80,320|266 / 25|406|158,717,552.4|
| 29대 120 |40|477,240 / 400,128|200 / 9|406|685,846,403.6|
| 29대 120 |20|485,220 / 484,800|106 / 0|406|641,783,702.8|

출처: §7 직접 실행. 모든 팔에서 외부 주문량과 법적 합성 창 동일, h=0의 대상 캠페인 250틱 동일. 완료 없는 팔의 makespan은 not found/미정이지 0이 아니다. 첫 착수 평균은 착수한 주문에 한정되어 선택 편향 가능; 위 표에서는 닫힘과 정시율 분모가 전체 수요이다.

**결정적인 국소 이득·전역 손해 반례:** 29대 L=60, q60. 대상 첫 조립 착수 평균 333.4→198.0틱으로 빨라지고 대상 정지 8,848틱 감소. 그러나 비대상 정지 8,316틱 증가, 비대상 정시 140→63건. 총 OTIF 100%→203/280=72.5%. 추가 140회전. 다음은 모든 항의 손익분기 산술:

| 기존 원 장부 변화 | 값 G |
|---|---:|
| 대상 정지 감소 | -884,800 |
| 기존 업무 정지 증가 | +831,600 |
| 전체 지각 증가 | +277,200 |
| 직접 차량비 증가 | +8,680 |
| 재고비 감소 | -26,812.8 |
| 합계 | +205,867.2 |

총 정지비가 53,200G 줄더라도 차량과 지각의 손해가 더 크다. 다른 비용과 정지틱이 불변이라는 가상의 국소 민감도에서 지각 증가가 71,332.8G를 초과하면 이 정책은 손해다(53,200+26,812.8−8,680). 관측된 합성 증가액 277,200G는 이를 초과한다. 이 임계는 해당 한 비교의 산술이고 다른 q 또는 실제 판의 손익분기 추정이 아니다.

**지표 방향이 반대인 반례:** L=90, q60은 전체 OTIF 50%→67.5%(189/280)로 오르지만 장부 +9,245,533G, 정지 총량도 증가한다. 평균 납기지표와 지각량 가중합, 배치 시작 불능 기간이 각각 다르기 때문이다. 양쪽 280건 모두 닫힌 사례이므로 미종료 누락으로만 설명할 수 없다. §7 직접 계산.

### 5.4 BOM 비병목인 품목의 선발송: 정확히 0의 정지 개선

B 사용가능 시각을 각 주문 공개+400틱으로 고정하는 별도 스트레스 팔. L=20, h=0; 모든 비교 팔에서 같은 B 조건. 29대 합성판 q120/q60/q20의 대상·비대상 정지 각 56,000틱, 정시 140/280, 280건 완료, 재고 면적 372,513,600 개·틱으로 동일. 총 장부 25,735,742 / 25,738,822 / 25,751,142G. 소형망 동일 조건은 각각 132,608.8 / 132,630.8 / 132,718.8G, 두 라인 정지 각 400틱, 정시 1/2 동일. 이때 선발송의 조립효과는 **정확히 0**이고 추가 차량비만 발생한다. 수량 보존·기존 비용 구조 아래서도 AND 조건만으로 무효 반례를 만든다. §7 직접 실행.

### 5.5 유한 지평의 장부 착시

29대 L=120 h=0 q40→q20으로 더 잘게 쪼개면 원 장부는 685,846,403.6→641,783,702.8G(44,062,700.8G 감소)처럼 보인다. 하지만 닫힌 주문은 200→106건, 정시는 9→0, H 말 A 미소비 수량은 9,360→19,480개, 미종료 주문 지각 하한은 123,840,000→954,528,000G이다. 별도 J+J_open^LB 비교는 오히려 809,686,403.6→1,596,311,702.8G(+786,625,299.2G). 원 장부는 바꾸지 않았다. 둘 다 기준보다 악화하고 미완료도 증가하므로 기각이다. 작은 q가 큰 q보다 더 나쁜 정도가 원 장부에서는 역순으로 보이는 반례이다. §7 직접 계산.

### 5.6 같은 생산·같은 실제 운송횟수에서 공개시각만 변경

h=12, L=60, q40. 추가 생산 점유를 두 팔 모두 274틱으로 동일하게 두고, 한 팔은 모든 소로트를 부모 완료에 동시 공개하되 각각 운송, 다른 팔은 부분 완료에 공개한다. 합적은 양쪽 금지.

| 판 | full gate(부분별 운송) | immediate | 관찰 |
|---|---:|---:|---|
| 소형 | 124,118.4G | 130,944.0G | 대상 첫 착수 346→158, 대상 총 정지 586 동일, 비대상 정지 218→286. 공개만으로도 FIFO 경합 악화. |
| 29대 | 20,094,324.4G | 17,721,559.6G | 전역 장부는 개선하지만 비대상 정지 30,520→35,756; 양쪽 h>0, 명목 상류 능력 8.76% 감소. |

이는 full-gate 내부에 강제 분할 출차를 둔 기전 대조이며 실제 q120 기준과 다른 팔이다. 두 모형에서 반대 부호가 나왔다. 단순히 공개를 늦추면 항상 낫다는 주장도 성립하지 않는다. §7 직접 실행.

## 6. 실제 29대 판에서의 반증 계약

### 6.1 실험 실행 전에 요구할 증거

프로젝트 저장소에서 확인된 현재 내부 사실과 작업계획: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md . 다음은 제안이며 실제 판 실행 결과가 아니다.

기준 엔진 commit, board hash, 부모 작지 목록/납기/수량 hash, 초기 상태, 씨드 쌍, 원 법 제약, 원 장부, 판정 계약 v2 전문을 고정한다. 비용률과 법 규칙의 수정이 보류된 상태라면 수정하지 않는다. 작지 수량·외부 수요·작지 분모를 바꾸지 않는다. 실제 SKU별 생산 캠페인, 검사/포장 승인 및 부분 출고 가능 집합을 계측한다. 계측만 켠 replay는 물리 동작과 기존 장부가 기준과 정확히 같아야 한다(새 이벤트 로그와 기준 해시가 충돌한다는 내부 기록에 따라 별도 진단 출력).

| 팔 | 목적/고정조건 |
|---|---|
| F | 실제 현행 생산·출고·투어·복귀·법·장부 그대로. |
| P | 부분 완료·양품을 관측만 하되 출고 gate는 그대로. F와 동작 동일 검증. |
| G | 허용된 물리 소로트(추가 작업 실측 포함), 부모 완료까지 공개 보류. |
| I | G와 물리 완료는 동일, 공개만 빠름. 현 배차/합적은 그대로. |
| D (부정 대조) | I와 동일 물리 생산, 소로트별 독립 운송 요청. 여유 없는 차를 새로 생성하지 않음. |
| O (별도 최적화) | I에서 출발 보류 및 허용 합적 선택. 기존 F의 계획 replay 가능성 검증. |
| S (분리 가설) | 생산 캠페인 자체/순서/배정 변경 또는 새 급행 서비스. 앞선 정책과 혼합 금지. |

기전은 G→I, 강제 출차 효과 I→D, 정책의 실질 효과 F→I/O. q 후보는 실제 허용집합(승인 용기 정수배, 양품검사, 차량 적재가능, 합계 부모 Q)을 전부 열거하거나 사전등록된 부분집합을 사용. 수치가 없는 것은 not found로 보류. h=실측 또는 관측 범위, L/도크/교통은 외생 변동 시나리오를 모든 팔에 동일하게 입력하되 실제 법·노선 제약을 완화하지 않는다. 계측 없는 h=0 단정 금지. 용기 분할 불가 품목은 F만 유지. 운송 스트레스의 시간 배율은 별도 가설이고 실제 운송시간이 아니다.

### 6.2 평가 지표와 반증

정지 절감은 대상/나머지 공장 및 SKU별로 분해한다. 첫 입고, **BOM 마지막 부족품 충족**, 첫 조립 착수, 마지막 배치 완료, 부모 주문 닫힘을 연결한다. q마다 생산 총량·기계 셋업·설비점유·출고 승인 지연·도크 대기·빈 복귀·적재량·기사 휴게·법 위반·상류 원재료 부족·미완료/blocked 및 미소비 재고량을 수집한다.

반증 조건: (i) 수량/법/품질/재고 보존 위반 또는 신규 blocked 발생 → 무효/기각. (ii) 상류 명목 능력 또는 실효 처리량 감소(본 질문의 엄격 조건) → 기각. (iii) 조립 정지의 전역 감소가 없거나 추가 트럭 비용과 다른 공장의 지각·정지 증가를 상쇄하지 못함 → 기각. (iv) 기준 판정 계약의 비용/OTIF 신뢰구간 조건을 통과하지 않거나 미종료에 의한 착시 → 보류 또는 기각. 원 계약 전문과 실제 비열등 margin: not found. 기존 계약을 대체하는 임의 수치 없음.

**같은 시드의 함정:** Glasserman & Yao (1992), Management Science 38(6), 884–908, Some Guidelines and Guarantees for Common Random Numbers, https://doi.org/10.1287/mnsc.38.6.884 ; 저자 소속 대학 자료 https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers . CRN의 이득에는 사건 시간의 단조성·연속성 등 조건이 중요하며 항상 분산 감소를 보장하지 않는다. 직접 분산 항등식:

$$
\operatorname{Var}(D)=\operatorname{Var}(J_I)+\operatorname{Var}(J_F)-2\operatorname{Cov}(J_I,J_F),\quad D=J_I-J_F.
$$

q 때문에 RNG 호출 횟수가 달라지면 같은 seed 문자열만으로 같은 외생 사건을 보장할 수 없다. 외생 수요/고장/통행을 독립 스트림 또는 고정 사건 키로 대응시키고, 결과 쌍의 실제 공분산과 이상치를 검사한다. 기준 계획과 q 후보를 같은 15쌍에서 탐색하고 동일 샘플에 대한 최소값을 최종 개선량으로 발표하지 않는다. 후보 고정 뒤 별도 검증 seed 및 판정 계약을 사용한다. paired 평균 및 표준오차는 $ \bar D=\sum_s D_s/N$, $SE=s_D/\sqrt N$; 독립 seed 쌍이라는 전제에서 계약이 정한 CI 사용. 이 연구의 결정론적 모형에는 CI를 붙이지 않는다. 실제 시드별 분산·필요 표본수: not found.

**최소 기각 시험 세트:** (1) A만 먼저 도착하고 BOM의 B~E가 늦는 5종 조립, (2) 상류 투입 원료를 운반하던 차량의 뺏김, (3) 도크 병목/동일 시간창, (4) 차량 휴식 경계 직전, (5) 품질 release가 부모 완료에 묶임, (6) 지평 H 직전 미종료 증가, (7) 모든 기존 투어가 보존 가능한 optional release replay. 실제 29대 판에서는 이 작은 시험을 먼저 통과한 후 기존 판 전체를 동일 시드로 재실행한다. 상태 save/restore 국소 반사실은 전역 간섭이 적은 경우만 후보 점검에 사용하며 채택 판정은 전체 판에서 한다. 내부 상태기능과 전역 변경의 한계: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 7. 재현 부록 — 합성 사건 스윕 Python

다음은 실제 실행한 알고리즘을 결과 출력 부분만 간결하게 정리한 표준 라이브러리 코드다. 레포의 다른 파일을 생성하지 않고 보고서 안에 보존한다. 하루 고정 법적 창은 입력 가정이다. 기계 상류 원료·도크 자원 무한, 차량 kg/축중 대신 합성 개수 단위, 같은 허브에 상류 원점, B는 초기 재고, 동일 FIFO 정책의 제한이 있다. 원래 판의 동작을 재현했다고 주장하지 않는다. 비용 소수는 부동소수점 계산 후 소수 둘째 자리 표시.

~~~python
from collections import defaultdict
from math import inf

Q, B, P, H = 120, 20, 30, 24780
DAYS = [0, 1, 2, 3, 4, 7, 8]
DAY = 2880
WINDOWS = ((0, 420), (510, 960))

def run(m, n, days, H, q, h, L, gate=False, bhold=0):
    # n target + n protected assembly lanes; each has dedicated A source
    # at common depot. B is stocked initially and may have a release gate.
    req = []
    prod, orders = defaultdict(list), defaultdict(list)
    for d in days:
        r = d * DAY
        for j in range(2*n):
            target = j < n
            size = q if target else Q
            extra = h if target else 0
            s, p = (10, 2) if target else (30, 1)
            due = r + (700 if target else 500)
            orders[j].append((r, due))
            for k in range(1, Q//B + 1):
                z = k*B
                c = r+s+p*z+((z-1)//size)*extra
                prod[j].append((c, B))
            for k in range(1, Q//size + 1):
                c = r+s+p*(k*size)+(k-1)*extra
                if gate:
                    c = r+s+p*Q+(Q//size-1)*extra
                req.append((c, int(target), j, k, size))
    req.sort()

    end = [0]*m
    arr, pick = defaultdict(list), defaultdict(list)
    trips = []
    dur = 2*L+8
    def slot(ready):
        for d in days:
            for a,b in WINDOWS:
                x = max(ready, d*DAY+a)
                if x+dur <= min(H, d*DAY+b):
                    return x
        return inf

    for r,_,j,k,z in req:
        a,v = min((slot(max(r,e)),v) for v,e in enumerate(end))
        if a == inf:
            break
        assert z <= Q and a >= r and a >= end[v]
        end[v] = a+dur
        pick[j].append((a+4,z))
        arr[j].append((a+L+8,z))
        trips.append((a,j,z,v))

    idle, done, on, late = [0,0],[0,0],[0,0],[0,0]
    openlate = remaining = area = endprod = 0
    first, firstC = [[],[]],[[],[]]
    for j,js in orders.items():
        g = int(j>=n)
        A, ptr, cursor = 0,0,0
        cons = []
        for r,due in js:
            t,k,ff = max(cursor,r),0,None
            while k<Q and t<H:
                while ptr<len(arr[j]) and arr[j][ptr][0]<=t:
                    A += arr[j][ptr][1]
                    ptr += 1
                if A>=B and t>=r+bhold:
                    if ff is None:
                        ff = t-r
                    A -= B
                    cons.append((t,B))
                    t += P
                    k += B
                else:
                    nxt = min(H, arr[j][ptr][0] if ptr<len(arr[j]) else H,
                              r+bhold if t<r+bhold else H)
                    assert nxt>t
                    idle[g] += nxt-t
                    t = nxt
            cursor = t
            if ff is not None:
                first[g].append(ff)
            if k==Q and t<=H:
                done[g] += 1
                on[g] += int(t<=due)
                late[g] += max(0,t-due)*Q*5
                firstC[g].append(t-r)
            else:
                openlate += max(0,H-due)*Q*5
        ar = lambda xs: sum(z*max(0,H-t) for t,z in xs)
        a0 = ar(prod[j])-ar(pick[j])
        a1 = ar(arr[j])-ar(cons)
        b1 = len(js)*Q*H-ar(cons)
        assert min(a0,a1,b1)>=0
        for t,z in pick[j]:
            assert sum(a for u,a in prod[j] if u<=t)>=sum(a for u,a in pick[j] if u<=t)
        area += a0+a1+b1
        produced = sum(z for t,z in prod[j] if t<=H)
        used = sum(z for t,z in cons if t<H)
        assert produced>=used
        remaining += produced-used
        endprod += produced
    own = .5*m*H+(L+2)*len(trips)
    total = 100*sum(idle)+sum(late)+own+.02*area
    return dict(idle=idle,done=done,on=on,late=sum(late),
                openlate=openlate,trips=len(trips),busy=len(trips)*dur,
                hold=area,total=round(total,2),remaining=remaining,
                first=[round(sum(x)/len(x),1) if x else None for x in first],
                C=[round(sum(x)/len(x),1) if x else None for x in firstC],
                up=250+(Q//q-1)*h,prod=endprod)

for tag,m,n,days,T in [('small',1,1,[0],1440),('29',29,20,DAYS,H)]:
    print(tag)
    for L in (20,60,90,120):
        base = run(m,n,days,T,120,0,L)
        print('base',L,base)
        for h in (0,4,12):
            for q in (60,40,20):
                v = run(m,n,days,T,q,h,L)
                print('sweep',L,h,q,round(v['total']-base['total']),v)
    for L in (20,90,120):
        for q in (120,60,20):
            print('bhold',L,q,run(m,n,days,T,q,0,L,bhold=400))
    print('gate',run(m,n,days,T,40,12,60,gate=True),
          run(m,n,days,T,40,12,60))
~~~

주의: 생산 microbatch의 물리 수량을 상류 재고에 등록하지만 h가 추가되어야 하는 첫 작업 직전부터 그 지연을 반영한다. 모든 차량 회전의 종료까지 지평/근무창 안에 넣는 조건 때문에 실제 판에서 지평 끝 수송 중일 수 있는 차량보다 보수적이다. 일별 FIFO 요청을 미리 작성하는 결정론적 구현은 release가 지난 요청만 적재하며, 미래 계획을 보고 최적화하지 않는다. 실제 엔진의 RNG·법·시간우선순위·기계 모형을 실행한 결과는 not found. 코드에서 검증한 것은 예약량 이하 상차, 물리 재고 및 차량 비중복, 고정 운행창이고, 실제 현장 법적 인증 또는 실측 보정은 아니다.

## 8. 최종 판단과 증거의 빈자리

- 유한 운송으로 makespan 이득이 사라지는 공개 문헌 사례는 확인했지만 정확한 그림 수치와 독립 재현 결과는 not found.
- 자동차 인바운드 운송 개념 선택·주기 동기화 관련 실제 연구는 확인했지만, 특정 5개 지역 OEM에서 같은 소로트/29대 고정 실험을 실행한 공개 원자료 및 비교 결과는 not found.
- 분할 방식의 우월성에 대한 무효·조건부 확률 결과를 찾았지만 로트 스트리밍 일반의 전면 부정은 아님.
- 직접 계산으로는 생산 능력을 그대로 둔 상황에서도 FIFO 운송 경합 때문에 다른 업무 지각과 총비용이 증가하거나 BOM 제약 때문에 이득이 0인 경우를 확인했다. 비용이 악화하는 h=0 사례뿐 아니라 실제 명목 능력이 낮아지는 h>0의 결과도 분리했다.
- 실제 판에 대한 수치·정시율·실증된 최적 q·판정 계약 전문·품목별 물리 허용집합 not found. 합성 수치로 기본 레버를 변경하지 않는다. 선택적인 release, 기준 재현 가능성, 기존 장부와 법을 함께 검증할 때에만 검토할 것.

## 9. 이 시각이 우리 판에서 바꾸는 것 → 근거

| 권고/반증 조건 | 지지 근거 URL |
|---|---|
| 기본 정책은 보류. 차량 경합을 전역으로 측정하고 강제 소로트 독립 출차를 부정 대조로 둔다. | https://doi.org/10.1016/j.cie.2024.110790 ; https://doi.org/10.1016/j.simpat.2008.10.002 ; 본 보고서 §5.3 |
| 출고 허용과 실제 발차 선택을 분리하고 기존 계획 replay 가능성부터 검사한다. | https://doi.org/10.1016/j.engappai.2023.107729 ; 본 보고서 §2.5 가능집합 증명 |
| 상류 명목/실효 능력 및 셋업 이용률을 별도 비열등 관문으로 고정한다. | https://doi.org/10.1016/0272-6963(94)90003-5 ; https://doi.org/10.1080/00207540600675793 ; 본 보고서 §3.2 |
| 첫 도착이 아닌 전체 BOM의 부족 해소·다른 공장의 손실을 측정한다. | https://doi.org/10.1016/j.ijpe.2023.108958 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 본 보고서 §5.4 |
| 일본식 고빈도 운송, 임의 고정 적재율 및 평균 주행시간만의 결론을 유럽 판에 강제하지 않는다. | https://doi.org/10.1016/j.tre.2017.07.004 ; https://doi.org/10.1002/nav.22089 ; https://doi.org/10.1287/trsc.2025.0189 |
| 공개 선행·운송 벤치마크를 각각 검증하고 통합 확장을 독립 시험한다. | https://doi.org/10.1007/s10472-026-10007-3 ; https://github.com/ai-for-decision-making-tue/Job_Shop_Scheduling_Benchmark_Environments_and_Instances ; https://doi.org/10.1016/j.ejor.2023.07.036 ; https://github.com/lucasberter/FJSPT |
| 실제 29대 판에서 동일 외생 사건·현 장부·법·수요·부모 작지로 비교, 미종료 하한은 별도 진단; 독립 검증 시드 사용. | https://doi.org/10.1287/mnsc.38.6.884 ; https://eur-lex.europa.eu/eli/reg/2006/561/oj/eng ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; 본 보고서 §5.5–6 |
