---
id: X009-webgpt
question_id: X009
domain: dispatch-loading
source: webgpt
title: 응급 대응용 마지막 차량 보호
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #9 — 모든 차를 즉시 쓰는 정책보다 일부 가용성을 미래 긴급 보충에 남기는 편이 나은 조건이 있는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X009 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X009 연구 보고서 — 응급 원자재를 위한 마지막 트럭 예약과 EMS 대비도(preparedness)

- 조사 기준일: 2026-11-28
- 대상: 지역 제조 물류 시뮬레이터 TAKT, 우선 EU-LEIPZIG, 차량 29대.
- 연구 질문: 지금 실행 가능한 저위험 투어가 있는데도 마지막 호출 가능 차량을 잠시 남겨 두는 비작업보존(non-work-conserving) 정책이, 동일한 수요와 차량 수에서 임박한 고위험 원자재 부족을 막을 수 있는가?
- 판정: **연구 후보 채택 권고 / 운영 정책 채택 보류.** EMS에는 바로 이 형태의 서버 예약에 관한 직접적인 선행연구가 있다. 다만 EMS의 정량 효과를 제조 물류에 이전할 수 없으며, 현재 29대 판의 세 팔 실측 효과는 not found.
- 방법: 일반 웹 검색으로 시드 DOI/PII/PMID 역검색, 저자 원문·기관 저장소·출판사 초록 및 본문 공개 부분, 공식 데이터 포털, 공개 코드 확인. Deep Research 미사용. 내부 자료는 첨부 프로젝트 개요 및 GitHub의 원래 문서에서 읽었다. 실제 엔진 실행과 외부 코드 재실행은 하지 않았다.
- 표기: [확립]은 정의·수학적 결과 또는 명시된 연구 조건에서 확인된 결과, [관행]은 특정 기관/문헌의 운영 방식(보편적 의무가 아님), [제안]은 TAKT에 새로 제시하는 모델·시험·가정, [논쟁/미검증]은 일반화가 불가능하거나 검증되지 않은 결론. 'not found'는 이번 조사 범위에서 확인하지 못했다는 뜻이지 존재하지 않는다는 선언이 아니다.

## 0. 요약 — 지금 무엇을 해야 하는가

1. **예약은 단순 우선순위와 별개인 정책이다.** 저위험 요청이 대기 중이고 차가 있어도 고위험 미래 요청에 대비해 차를 비워 두는 cutoff/server reservation이 Iannoni, Chiyoshi & Morabito(2015)와 Yoon & Albert(2018)에 명시적으로 등장한다. DuBois & Albert(2022)는 환자 상태가 기다리면서 악화되는 혼잡 상황에서 실제로 유휴 행동을 허용하는 MDP와 정적 유휴 휴리스틱을 다뤘다. https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1007/s10729-017-9409-3 ; https://doi.org/10.1080/01605682.2021.1999181
2. **지각 비율을 개선한다는 사실만으로는 성공이 아니다.** Jagtenberg, Bhulai & van der Mei(2017)는 네덜란드 사례에서 지각 도착 비율을 상대 18% 줄이는 배차 휴리스틱이 평균 응답을 390초에서 535초로 악화시킴(+37%)을 보고했다. 이는 차량 선택 정책의 효과이며 마지막 차량 대기를 직접 입증한 결과는 아니다. https://pubmed.ncbi.nlm.nih.gov/27206518/ ; https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf
3. [제안] TAKT의 예약 대상은 번호가 지정된 트럭 1대가 아니라 **운전자·트랙터·호환 트레일러·적재·법규·시간창·출발 위치·자재 준비가 충족되어 고위험 요청에 실제로 대응할 수 있는 마지막 조합**이다. 단순 공차 수나 트럭 아이콘 수를 세지 않는다. 재고 커버리지와 지리적 대응 커버리지를 따로 계측한다.
4. [제안] 가용 조합이 하나이고, 아직 도착하지 않은 요청의 조건부 위험 기대치가 저위험 투어를 늦출 기회손실보다 크며, 유한 보류 종료 시각까지 저위험 서비스가 안전할 때만 보류한다. 알려진 고위험 요청은 즉시 경쟁 후보에 올린다. 예측 실패나 기한 도달 시 해제한다. 고위험 요청이 오지 않거나 차가 있어도 자재가 없으면 보류는 손실이다.
5. [제안] 현행 배차(A), 동수의 고위험 우선순위만 적용(P), 같은 우선순위에 마지막 차량 예약을 더함(R)을 29대로 짝비교한다. R−P가 예약의 순효과이며 R−A는 전체 변화이다. 장부, 수요, 운전자·차량 및 법 제약, 복귀 정책, 생산 로직을 고정한다. 결과 미측정값은 모두 not found. 안전선과 경제성 계약을 통과하기 전 기본 레버는 꺼 둔다.

## 1. 자료의 경계와 내부 사실

첨부 00-PROJECT-BRIEF.md(2026-11-28) 및 저장소의 내부 검수 문서는 학술 논문이 아니라 프로젝트 자체 측정 요약이다. 아래 수치는 잠정적이며 새 정책의 실측값으로 재사용하지 않는다.

| 내부 사실 | 값 및 분모 | 의미 | 원자료 URL |
|---|---|---|---|
| 판 길이 | 24,780틱, 30초/틱 = 12,390분 = 약 8.604일 | 유한 지평 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 생산 | 수요 존재, 라인 여유, 모든 BOM 재료가 있을 때 배치 착수 | 한 품목의 보충 가치만 세면 오판 가능 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 장부 비중 | Leipzig 정지 약 54%, 지각 약 32% | 두 항을 별도로 기록 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 복귀 실험 A/B | 29대 복귀 vs 29대 머무름, 동일 시드 9256–9270, 15짝 | 예약 실험 아님 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 복귀 실험 정시율 | +3.06%p [+2.07,+4.11] | 정시율 개선과 비용 개선이 동의어가 아님 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 복귀 실험 총비용 | +3.27% [−2.31,+8.82], 방향 미상 | 15짝에서 계약 미충족 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 빈 복귀 점유와 가용 0대 | 빈 복귀 24.56%→0.00028%; 가용 0대 틱 90.35%→90.16% | 시간이 풀려도 다른 병목에 흡수될 수 있음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 30대 별도 팔 | 정시율 +0.76%p [+0.37,+1.18], 총비용 +2.09% [−0.14,+4.47] | 대수 변경 효과로 예약 효과를 대체할 수 없음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| 운영 기본값 | 복귀 선택 레버 기본 0(복귀) 유지, 비용 방향 보류 | 예약 실험에 복귀 변경을 혼입하지 않는다 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| 재고 계보 | 공장 재고는 품목별 숫자이며 입고 후 물리적 로트 ID 없음 | 수량 배분 근거만 남기고 가짜 로트 계보를 만들지 않음 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 재실행 틀 | 체크포인트·가상 ABox·결정 차이 분기 존재, 전역 영향은 조기 분기 | 국소 테스트 후 최종 전체 판 확인 필요 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md |

[한계] 프로젝트 원시 기록의 일부는 SSD에 있고, 내부 검수도 원시를 직접 열지 못했다고 명시한다. 첨부 요약과 공개된 내부 보고서만으로 X009 세 정책의 실제 성능을 구할 수 없다. 같은 저장소의 X009 결과 디렉터리 조회에서 아직 해당 경로가 반환되지 않았다. 신규 결과 파일을 만드는 것 외에 엔진, 다른 보고서, 기준판은 변경하지 않는다.

## 2. 긴급도 정의 — 시간에 따른 실제 피해, 알려진 정보, 자원

### 2.1 응급 요청을 어떻게 정의하는가

[관행] EMS는 호출 접수 시 정보를 수집하고 긴급도와 필요한 대응 능력에 따라 분류한다. Andersson & Värbrand(2007, Journal of the Operational Research Society 58, 195–201)는 당시 스웨덴의 세 우선순위와 저우선 배차의 대비도 유지, 대기 중 우선순위 상향을 모델에 반영한다. 이는 국가와 시기에 따라 달라지는 정책이다. https://doi.org/10.1057/palgrave.jors.2602174 ; https://www.diva-portal.org/smash/get/diva2%3A201526/FULLTEXT01.pdf

[제안] 제조 물류에서는 '긴급'을 품목 이름, 금액, 고객 이름 또는 납기만으로 붙이지 않는다. 공장별 생산 배치가 재료 부족으로 멈추기 시작하는 예측 시각과 영향의 크기로 구분한다. 납기 지각과 생산 정지는 별개로 기록한다. 긴급 요청 ID는 배송 투어 ID와 분리한다(같은 요청이 여러 투어를 필요로 할 수 있음).

현재 시각 t, 생산처 p, 품목 k, 현재 물리 재고 I_pk(t) [개/팔레트/kg 중 품목의 기본단위], 최소 배치 요구량 b_pk [같은 단위/배치], 배치 계획에 의한 누적 소모 D_pk(t,u) [품목 단위], 현재 확정된 도착 물량 A_pk(t,u) [품목 단위]라고 하자. 현재 알려진 정보에서 가능한 시나리오 ω마다:

$$
\widehat I_{pk}(u\mid t,\omega)=I_{pk}(t)+A_{pk}(t,u,\omega)-D_{pk}(t,u,\omega).
$$

D는 부족 때문에 착수하지 못한 배치를 단순 삭제한 실제 소비가 아니라, 외부 수요와 생산능력을 놓고 해당 재료 부족의 반사실을 구성한 요구량이다. 확정 도착도 하역·검수·사용 가능 시각 이후에만 계상한다. 부품 세트가 필요하면 모든 품목에 대한 조건을 적용한다.

$$
h_j(t,\omega)=\inf\{u\ge t:\text{요구 배치 }j\text{가 해당 시각 자재 부족으로 착수 불가}\}.
$$

여기서 j는 공장·대상 배치·필수 부족 품목 세트로 정의한 피해 사건. h는 절대 틱; 이미 부족이면 h=t, 해당 예측 창 내 부족이 없으면 +∞. 계산 가능하고 단순한 일정·고정 소비율 근사에서는 부족 시각을 찾을 수 있지만, 실제 판에서는 배치 크기, 대기열, 기계 가동, 다른 품목의 결품, 상류 생산과 운송을 반영해야 한다. 따라서 위 식을 현행 엔진보다 우월한 생산 모델로 간주하지 않는다.

$$
\tau_j(t)=Q_{\beta}[h_j(t,\omega)-t\mid\mathcal F_t],\qquad
s_j(t)=\tau_j(t)-\widehat \ell_j(t).
$$

τ_j [틱]는 관측 정보에 조건부로 정한 보수적 분위수의 피해까지 시간, s_j [틱]는 잔여 여유시간, \ell_j [틱]는 현재 가능한 적합 조합의 준비부터 최종 사용가능 입고까지 소요시간. β는 미리 고정할 하위 분위수(예: 시험용 0.1, 문헌 보편 상수 아님). 이미 자재가 없거나 도착 전망 자체가 없으면 별도 상태로 표시한다. 음의 여유시간은 지금 배차해도 손실이 시작될 위험이 있다는 뜻이지 요청을 포기할 근거가 아니다.

| 제안 클래스 | 시간과 결과의 판정 | 동작 | 감사 기록 |
|---|---|---|---|
| E0 실제 정지/피해 발생 | 현재 재료 부족으로 수요 배치가 막힘; 실제 또는 예측 가능한 큰 장부 손실 | 실행 가능 완화 후보 우선 | 정지 개시, 부족 BOM, 영향을 받는 배치, 비용률 |
| E1 임박 고위험 | 아직 정지 전이나 s_j≤사전 고정 안전 여유, 예상 피해가 사전 정한 고위험 기준 이상 | 즉시 경쟁 후보, 미래 E1 신호는 예약의 근거 | 예측 버전, 시각·구간, 예정 요구, 품목·수량, 실현 가능 ETA |
| E2 시간 민감 일반 | 여유가 양수이나 보류가 누적되면 E1이 되는 요청 | 짧은 보류, aging, 재평가 | 납기, 보류 누적, 승격 사유 |
| E3 저결과 보충/일반 투어 | 보류 종료 시각까지 생산 피해 및 납기 악화 위험이 낮다는 근거 존재 | 예약 후보가 될 때만 보류 가능 | 안전한 최종 발차 시각, 영향 상한 |
| U 불명/불가 | BOM, 수량, 재고 신뢰도, ETA 등이 불명 또는 물리적으로 불가 | 무조건 저위험으로 분류 금지, 알림/기존 정책으로 안전하게 처리 | 누락 입력, 불가 원인, 재평가 시각 |

위 분류는 연구 설계이며 EMS의 환자별 생존 곡선을 차용하지 않는다. 모든 공장에 같은 분류식을 적용하되 피해의 결과는 현행 정지·지각 장부와 상류→조립 연쇄로 계산한다. 보편적으로 검증된 제조 분류 기준(분 단위 고정 임계치, 원자재 등급표, Leipzig 보정값): not found. 임계치와 피해 기준을 사전에 봉인한 민감도 시험이 필요하다. 근거 개념: https://doi.org/10.1057/palgrave.jors.2602174 ; https://doi.org/10.1080/01605682.2021.1999181 ; 내부 BOM/장부 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

### 2.2 정보 경계 — 미래를 알고 있는 것처럼 모델링하지 않는다

[확립/문헌] Guigues, Kleywegt & Nascimento(2026, Computers & Operations Research 191, 107459)는 실시간 가용 정보와 미래 요청의 확률 모델에 기반한 배차 및 재배치를 명시한다. 미래 요청의 정확한 시간·위치·유형을 미리 알려주는 방식이 아니다. https://doi.org/10.1016/j.cor.2026.107459 ; 저자 공개 원문 https://arxiv.org/html/2409.09158

[제안] \mathcal F_t는 현재 틱까지 실제로 공개된 정보의 집합이다. 아래 필드는 존재 여부와 공개시각을 검사한 후만 사용한다.

| 관측 가능한 신호 | 사용 방법 | 금지/검증 |
|---|---|---|
| 공개된 작지·BOM·생산계획·납기 | 계획 소진과 미래 부족의 후보 생성 | 아직 공개되지 않은 작업 지시 조회 금지 |
| 실재고·입고 예약·ASN·확정 출고 | 이용 가능한 수량과 ETA 갱신 | 예정=확정, 창고 예약=공장 사용가능으로 등치 금지 |
| 현재 설비·배치 진행 및 상류 완료 예상 | 상류 생산, 조립 부족의 연결 추정 | 미래 고장 정답지나 시뮬레이터의 미래 난수 미리 조회 금지 |
| 현재 차량 위치·작업 단계·운전자 휴게·트레일러·적재 | 현시각 호출 가능성 및 복귀 예상 분포 | 정차=가용, 빈 트레일러=가용 트랙터로 처리 금지 |
| 과거 요청 빈도/시간대/공장/품목별 전조 | 조건부 도착률 또는 시간-사건 모델 학습 | 실험 테스트 시드의 미래 실현값으로 모형 적합 금지 |
| 현재 도크 대기·접근 가능성·교통 정보 | 도착에서 사용가능 입고까지의 시간 예측 | 배차 후 실제 도착 시간을 사전 입력 금지 |

미래 요청은 확정된 이미 공개 요청과, 아직 공개되지 않은 확률적 요청으로 나눈다. 전자는 현재 스케줄링, 후자는 대비도에만 사용한다. 미래 확률을 평가하는 내부 rollouts는 관측 시각의 조건부 모형에서 독립 표본을 뽑으며, 실제 판을 전개하는 난수열 및 미래 사건 큐와 분리한다. 예측 근거의 실제 공개 시각이 not found이면 해당 특징은 제외한다.

### 2.3 호출 가능한 차량 — 세 개의 자원과 방문 후 재검증

[제안] 유휴차 N_idle은 UI 상태 수일 뿐이다. 호출 가능 조합 집합 \mathcal V_j(s,u)는 상태 s에서 시각 u의 요청 j에 투입할 수 있는 운전자 d, 트랙터 a, 트레일러 b(또는 일체형 차량), 기존 화물 상태 f를 식별하여 구성한다.

$$
\mathcal V_j(s,u)=\{(d,a,b,f):\exists r\in\mathcal R_j,\ \operatorname{Feasible}(d,a,b,f,r;s,u)=1\}.
$$

여기서 r은 수거/배달 순서, 각 방문의 화물 변화와 시간표가 있는 후보 운송계획. 호출 가능한 조합 수를 세려면 같은 운전자·트랙터·트레일러를 공유하는 후보를 이중계수하지 않고, 자원 분리 가능한 조합의 최대 동시 수를 구한다. 트랙터 단독 유휴, 적재 트레일러 무운전자, 휴게 중 운전자, 반환 중 차, 도크에서 작업 중 차는 서로 다른 상태다. 지금 호출 가능과 미래 시각 u까지 호출 가능 예상도 분리한다.

후보 계획의 각 방문 m 직후 화물 k의 적재량 q_{km}은

$$
q_{km}=q_{k,m-1}+P_{km}-D_{km},\qquad q_{km}\ge0,
$$

P,D는 그 방문의 적재/하차 수량(품목 기본단위). 모든 m에서

$$
\sum_k w_kq_{km}\le W_b,\qquad
\sum_k v_kq_{km}\le V_b
$$

(w_k kg/단위, v_k m³/단위, W_b kg, V_b m³)을 필요조건으로 확인하고 현행 엔진의 축하중·차종/결합·화물 혼재·공간·하역 접근·재고 예약 제약을 그대로 적용한다. 총중량·부피 조건만으로 실제 3D 적재 적합성을 입증하지 않는다. 시간은

$$
a_{m+1}\ge e_m+\ell_{m,m+1},\quad
e_m\ge\max(a_m,o_m)+\sigma_m
$$

(a,e 방문 도착/서비스 완료 [틱], o_m 방문 또는 자재의 공개·준비 가능 시각 [틱], σ_m 서비스시간 [틱], \ell 이동시간 [틱])을 따르며 도크, 운전자 휴게, 시간창 상한, 수거 후 배달의 선행관계 및 반환 의무를 적용한다. 모든 방문 전후/재배차 시점에 검증한다. 일부 제약은 게임에 실제로 존재하는지 확인할 필요가 있으며, 모델에 없는 신규 제약은 실험 중 몰래 도입하지 말고 별도 대안으로 명시한다.

세 ID와 소유권을 기록한다: tractor_id, trailer_id, driver_id, load_id, stop_id. 화물의 위치는 공급처→적재 중→트레일러→사용가능 입고로 보존하고, 트레일러 교환이나 도중 투어 중단은 현행 허용 동작일 때만 쓴다. 마지막 차량의 예약은 배차 금지 사유의 추가이지 물리 엔진 변경이 아니다.

[법규] Leipzig 내부의 540 연속운전·1,080 일일운전·90 휴게·1,320 일일휴식 틱은 각각 4.5시간·9시간·45분·11시간이다. EU Regulation (EC) No 561/2006의 일반규칙 및 예외·주간/격주 규정은 별도로 존재한다. 본 시험은 기존 판 규칙을 바꾸지 않고 8종 법규 검사와 기존 도로 감사를 적용한다. 대기 중이라는 이유만으로 자동 휴게 충족을 인정하지 않고 현행 규칙대로 판정한다. 긴급 화물에 EMS 차량 특례를 이식하지 않는다. 출처: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md

## 3. 지리적 대비도와 재료 대비도

### 3.1 EMS 원식의 의미

Andersson & Värbrand(2007)의 구역 대비도는 원문 식 (1)에서 다음과 같다.

$$
p_j=\frac{1}{c_j}\sum_{l=1}^{L_j}\frac{\gamma^l}{t_j^l},
\quad t_j^1\le\cdots\le t_j^{L_j},\quad
\gamma^1>\cdots>\gamma^{L_j}.
$$

j는 구역, c_j는 구역의 예상 수요를 반영하는 양의 가중치(호출 수 또는 인구에 비례 가능), L_j는 기여 차량 수, t_j^l은 l번째 가까운 차량의 이동시간 [분], γ^l은 순위별 감소 기여 가중치(무차원으로 두면 대비도의 단위는 1/(c_j·분)). c_j 및 γ의 정규화에 따라 수치 단위가 달라지므로 다른 판의 숫자를 그대로 비교하지 않는다. 수요가 큰 구역은 같은 차량 배치에서도 대비도가 낮다. 원문은 Stockholm에서 해당 정의를 보정한 P_min=0.923을 언급한다. 이 값은 TAKT의 임계치가 아니다. 실제 구현에서 이동시간 0, 수요 0은 별도 처리/양의 하한을 정의해야 한다. 출처(원문 §2–4): https://www.diva-portal.org/smash/get/diva2%3A201526/FULLTEXT01.pdf ; https://doi.org/10.1057/palgrave.jors.2602174

[제안] 원식을 먼저 EMS 단위시험으로 재현하고, 제조에서는 시간-피해-물량을 결합한 다른 지표로 사용한다.

### 3.2 지리적 커버리지

$$
G_j(s,u)=\mathbf1\{\min_{v\in\mathcal V^{geo}(s,u)}T_{v,j}(s,u)\le d^{geo}_j\}.
$$

T는 법적으로 이동 가능한 차량이 지정된 위치에 닿는 시간 [틱], d_geo는 위치 도달의 시간 목표 [틱], G는 무차원 0/1. 빈 집합의 최소는 +∞. j의 도착 가중치 w_j에 대한 네트워크 평균은 \sum w_jG_j/\sum w_j. 이것은 차량이 위치에 닿는다는 뜻일 뿐 물자를 조달할 수 있다는 뜻이 아니다.

### 3.3 재료 커버리지(공장·품목·배치)

$$
M_j(s,u)=\mathbf1\{\exists\ \text{자원 중복 없는 실행 가능 계획 }\mathcal P:
\ \forall k\in K_j,\ Q^{usable}_{jk}(h_j;\mathcal P)\ge B_{jk}\}.
$$

B_jk는 피해시각까지 추가로 필요한 품목별 순부족 수량, Q_usable은 계획에서 하역·검수 후 사용 가능해지는 순수량(품목별 단위), K_j는 동시에 필요한 재료 집합. 즉, 공급처에서 실제 출고 가능하고 올바른 차량과 운전자가 있으며 공장 사용 가능 시각이 피해시각보다 늦지 않아야 한다. 기존 재고·이미 확정된 입고를 먼저 뺀 B_jk를 쓰고, 한 화물을 여러 배치에 중복 계상하지 않는다. 여러 요청의 개별 M_j=1이 동시에 모두 실현 가능하다는 뜻은 아니다. 연계 계획에서 공유 자원 경합을 검증한다.

| 지리 G | 재료 M | 의미/예 |
|---:|---:|---|
| 1 | 1 | 차량 도달과 전체 필요한 물량이 제때 가능 |
| 1 | 0 | 가까운 차는 있지만 공급 재고 없음, 호환 트레일러 없음, 필요한 다른 품목 없음, 도크/시간창 실패 |
| 0 | 1 | 지리 기준이 목적지 도착의 별도 목표라면 기존 자재/확정 입고 또는 다른 계획이 피해를 막을 수 있음 |
| 0 | 0 | 위치 및 자재 위험 모두 존재 |

두 기준의 분모는 사전에 정한 평가 요청/배치 집합이다. 위치 목표와 피해 목표가 서로 다르면 G와 M의 논리적 포함 관계를 가정하지 않는다. 단순 재고 일수/수요율은 계획 수요의 근사이며, 현행 배치 단위 BOM의 동시성 및 상류 후속 생산을 보증하지 못한다. 이 식은 TAKT 제안이며 검증된 산업 표준 지표가 아니다. 참고: https://doi.org/10.1016/j.ejor.2019.11.056 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

## 4. 대비도 손실과 유한 예약 규칙의 유도

### 4.1 도착률 기반 대비도

[제안] 시각 t에서 미래 상대시간 x∈[0,H] 동안 구역/품목/긴급 클래스 j의 조건부 도착 강도를 λ_j(t+x|\mathcal F_t) [요청/틱]이라 두자. 각 미래 요청의 피해까지 여유시간 D_j [틱]와 운송 완료시간 R_j(s,a,x,ω) [틱]를 확률변수로 둔다. a는 현재 투어를 출발(D) 또는 최대 h틱 동안 보류(K)하는 행동이다. R은 요청 공개→사용가능 입고이며, 불가·미완료는 +∞로 취급한다. 준비 중인 공급품, 운전자, 상하차 등도 포함한다.

$$
C(a\mid s)=\frac{\sum_j\int_0^H\lambda_j(t+x\mid\mathcal F_t)\Pr(R_j(s,a,x)\le D_j\mid\mathcal F_t)\,dx}{\sum_j\int_0^H\lambda_j(t+x\mid\mathcal F_t)\,dx}.
$$

C는 기대 요청 건수로 가중한 무차원 정시 대응 확률. 분모가 0이면 C=NA, 예약 근거 없음. 다중 호출과 차량의 경합이 약한 단기 근사에만 개별 확률을 사용하고, 강한 상관·연쇄 결품에서는 같은 시나리오 안에서 순차로 할당해야 한다.

대비도 손실(차원 없는 커버리지 감소):

$$
\Delta C=C(K\mid s)-C(D\mid s).
$$

피해 차이를 장부 단위로 보려면 요청의 지각에 따른 추가 피해 함수 L_j(R,D) [G/요청]를 사용한다. 간단한 대리함수는 a_j·1{R>D}+b_j(R−D)_+ (a_j G, b_j G/틱)이다. R=∞이면 무한 비용으로 계산하지 말고 평가 지평까지 제한된 실제 피해와 미완료 플래그를 기록한다. a_j,b_j를 임의로 본 장부에 더하지 않는다. 가능한 경우 실제 기존 장부의 반사실 차이로 대체한다.

$$
\Delta P=\sum_j\int_0^H \lambda_j(t+x\mid\mathcal F_t)
\mathbb E[L_j(R_j^D,D_j)-L_j(R_j^K,D_j)\mid\mathcal F_t]dx.
$$

ΔP [G]는 출발 대신 보류할 때 기대하는 미래 피해 감소 근사. λ를 곱한 적분은 예상 요청 수를 만들므로 G 단위다. 같은 조립 정지가 두 요청에 공통으로 걸린 경우 각 손실을 그대로 더하면 이중계수이므로 전체 장부 반사실을 우선한다. 기대 피해와 커버리지 감소를 따로 남긴다. 출처(영감): https://doi.org/10.1057/palgrave.jors.2602174 ; https://doi.org/10.1016/j.ejor.2019.11.056 ; https://doi.org/10.1016/j.cor.2026.107459

### 4.2 장부 기반의 올바른 결정

현재 공개 저위험 계획의 지연/보류로 발생할 추가 비용을 ΔL_now [G], 별도 차량 이동·보류 때문에 발생하는 실제 추가 자원비를 ΔO [G]라 둔다. 이미 고정 지불되는 임금/감가상각은 차액에 한 번만 반영한다. 보류 트럭-틱 자체를 새 비용으로 중복 부과하지 않는다. 단기 근사에서

$$
V_{hold}=\Delta P-\Delta L_{now}-\Delta O.
$$

V_hold>θ [G]일 때만 보류 후보. θ는 계산 오차/예측 불확실성에 대한 여유이며 시험에서 별도 보정할 제안 값이다. 정확한 동시 피해는 위 항별 합 대신 현재 s에서 동일한 조건부 표본 ω로 두 행동 이후 기존 장부 전체를 비교한다.

$$
\widehat V_{hold}(s)=\frac1K\sum_{k=1}^{K}
[J_{\mathrm{ledger}}(D,\omega_k)-J_{\mathrm{ledger}}(K,\omega_k)].
$$

K는 내부 비교 표본 수, J는 G 단위 기존 장부, ω는 관측 정보에서 새로 생성한 가능한 미래. 실제 판 평가 시드의 미래 요청을 여기에 넣으면 오라클이 된다. 현재 계산이 비싸면 단기 근사로 우선 선별하고 장부 분기를 표본 검증하는 것이 제안이다. 프로젝트에는 상태 저장/복원 틀이 있지만 전역 변경 효과의 가속은 보장되지 않는다. https://doi.org/10.1016/j.cor.2026.107459 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md

### 4.3 단일 예약의 확률 임계값

한 조합만 가용, 지금 L(저위험) 투어를 시작하면 D틱 동안 재배차 불가, 유한 보류 h≤D를 가정한다. 그 동안 E(고위험) 요청이 발생하여 즉시 출발하면 피해 감소 B>0 [G/사건]가 가능하다고 하자. 도착률 일정 λ [건/틱]의 포아송 근사에서는

$$
q(h)=1-e^{-\lambda h}.
$$

이는 적어도 한 호출이 h 이내 들어올 확률이다. h 동안 E 요청이 없으면 해제하여 L을 출발시킨다. 보류로 인한 저위험 피해·실제 추가비용의 기대치 C_h [G]를 별도로 계산하면

$$
q(h)B>C_h+\theta
\iff q(h)>\frac{C_h+\theta}{B}.
$$

C_h와 θ가 고정이고 0<(C_h+θ)/B<1이면

$$
\lambda>-\frac{\log(1-(C_h+\theta)/B)}{h}.
$$

확률 q에 의한 근사는 알려지지 않은 미래 요청을 알고 있다는 뜻이 아니다. 이 식은 단일 도착, 일정 λ, 일정한 이득 B, h 동안 보류 가능, 예약 조합이 실제 대응 가능하다는 가정에 한정된다. E가 h 이후에 발생하거나 L이 피해시각에 가까워지거나 재고/도크가 준비되지 않으면 이득이 달라진다. λ가 시간 의존이면 q=1−exp(−∫λdx); 요청이 군집·상류 장애에 조건부 상관되면 이 독립 포아송 가정을 검증하고, 불충분하면 역사적 block bootstrap/조건부 시나리오를 이용한다. 제조 분야에서 이 λ,B,C_h의 공개 독립 보정값: not found. 근거는 서버 예약과 확률적 EMS 선택 모델의 원리, 식 자체는 본 보고서의 유도: https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1007/s10729-017-9409-3 ; https://doi.org/10.1016/j.cor.2026.107459

### 4.4 실제 실행 규칙(비작업보존 guard)

현재 29대 전체가 물리적으로 교환 가능하다고 가정하는 간단한 cutoff는 busy≥28일 때 신규 저위험 배차를 막는 것이다. 본 판에서는 이 조건을 클래스별로 적합한 호출 가능 조합이 마지막 1개인지로 일반화한다. 28이라는 값은 29−1의 산술이며 EMS 권장 임계치가 아니다.

1. 공개된 E0/E1의 feasible 계획이 있으면 즉시 우선순위 비교하고 기존 안전/법규를 통과하는 선택을 실행한다. 보류 때문에 현재 고위험 요청을 막지 않는다.
2. 기존 투어 후보 생성기에서 물리·시간·재고 가능 후보를 모두 만든다. P와 R은 같은 분류·정렬·tie-break·aging을 쓴다.
3. 현재 최선 후보가 저위험이고 이 출발로 미래 고위험군에 대응 가능한 마지막 조합이 사라질 때만 대비도 손실 및 V_hold를 평가한다.
4. 현재 정보의 기대 이득이 임계값을 넘고, 저위험 계획이 h 이후에도 안전하게 수행 가능하고, 남은 지평과 운전자 근무 제약을 만족하면 Hold. 보류 원인, 예상 위험, 대체 후보, 비용 차, absolute expiry를 남긴다.
5. 매 틱 또는 상태 변화 시 재검사. 고위험 실제 요청 공개, 다른 적합 조합 확보, 공급/생산 전망 변화로 위험 하락, 저위험 요청 여유시간 소진, 운전자 교대/휴게 필요, h_max 또는 누적 보류 상한 도달 시 해제. 조건 중 하나라도 깨지면 기존 우선순위 규칙으로 즉시 되돌린다.
6. 만료된 동일 요청을 매 틱 새 ID로 재등록하여 무한 보류하지 않는다. 동일 저위험 요청의 누적 보류 예산과 최대 기다림을 유지한다. 신규 예약 에피소드의 시작 조건을 별도 기록하며, 만료 후 해당 요청이 feasible이면 우선순위 대기열에 복귀시킨다. 두 저위험 요청을 교대로 보류시키는 기아 현상도 감시한다.
7. 모든 stop 이후 상태 재검증. 진행 중 투어 취소·하차지 변경·트레일러 분리·법 위반은 현행 허용이 아닌 한 금지. 실험에서 강제 선점은 별도 대안이다.

제안 민감도 그리드: h_max={0,10,30,60}틱 = {0,5,15,30}분, 예측창 H는 다음 확정 입고/대체 조합 해방을 포함하도록 후보별로 산정; 수치들은 시험 설계값이며 문헌 실측 또는 최적값이 아니다. h=0은 P와 동일한 동작을 재현해야 한다. 예측창과 실제 보류시간은 구별하며, θ 및 E1 기준은 훈련 시드에서 정한 후 평가 전에 동결한다. 문헌 근거: https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1080/01605682.2021.1999181 ; https://doi.org/10.1057/palgrave.jors.2602174

## 5. 비작업보존 정책의 반례 및 29대 소형 짝비교

[수학적 예시/가정] 다음은 실제 게임 결과가 아니라 두 개의 공개될 수 있는 미래를 동일한 정책들에 넣은 수작업 계산이다. 29대 중 28대는 120분까지 재배차 불가, 나머지 한 조합만 현재 호출 가능. 단위는 분(게임에서는 각각 2틱). t=0에 L이 공개되고, L 투어는 출발→사용가능 입고 30분, 다시 가용까지 60분. L의 작업 납기는 t=40이며 투어가 늦어도 120분까지는 공정 정지 위험이 없다고 가정. 이 차에 H가 오면 출발→사용가능 입고 10분, 재가용까지 20분, H의 피해/목표 시각은 t=35. 두 투어는 중간 선점 불가. R의 보류 종료 t=15. 현시각에는 H가 올지 알지 못하고, R은 관측 가능한 위험 신호가 두 미래에서 동일하여 모두 보류한다고 가정한다.

- 짝 1: H가 t=10에 실제 공개.
- 짝 2: H가 보류 창에 발생하지 않음.
- A=무예약 현행 점수; P=현재 공개 요청만 고위험 우선(항상 feasible한 요청을 배차); R=P+유한 마지막 예약. 각 짝에서는 실제 외부 요청 시각과 모든 자원 시간이 팔 간 동일.

| 시나리오/팔 | L 출발/입고/재가용 [분] | H 출발/입고 [분] | H 응답 [분, 공개→입고] | H 목표 초과 [분] | L 납기 지각 [분] | 의도적 대기 [트럭·분] |
|---|---|---|---:|---:|---:|---:|
| H 있음 A | 0/30/60 | 60/70 | 60 | 35 | 0 | 0 |
| H 있음 P | 0/30/60 | 60/70 | 60 | 35 | 0 | 0 |
| H 있음 R | 30/60/90 | 10/20 | 10 | 0 | 20 | 10 |
| H 없음 A | 0/30/60 | 없음 | NA | NA | 0 | 0 |
| H 없음 P | 0/30/60 | 없음 | NA | NA | 0 | 0 |
| H 없음 R | 15/45/75 | 없음 | NA | NA | 5 | 15 |

H가 있는 짝에서 H의 응답이 50분 감소하고, 목표 초과가 35분 감소한다. 그러나 L은 납기 20분 지각. H가 없는 짝에서는 L만 5분 지각하고 15트럭·분이 의도적 유휴다. 두 미래가 일어날 확률이 각각 q,1−q이면 예시의 H 목표 초과 감소 기대값은 35q분; L 추가 지각은 20q+5(1−q)=5+15q분; 추가 보류시간은 10q+15(1−q)=15−5q 트럭·분. q를 1로 고정하거나 단 두 미래를 반반으로 실제 발생률 추정하면 안 된다.

예시에서 H 목표 초과 1분당 정지 단가 c_H [G/분], L 지각 1분당 기존 quantity×rate를 환산한 c_L [G/분], 추가 실제 운영비 c_O(q) [G]라고 놓으면 R−P의 예시 비용차는

$$
E[\Delta J]=-35q c_H+(5+15q)c_L+c_O(q).
$$

이 식은 H 부족이 목표시각부터 실제로 지속하여 H 입고로 바로 해소되고 다른 사건·비용이 없다는 가정에서만 성립한다. 분을 기존 틱 단가에 넣을 때 2를 곱하고, 기존 장부에서 H 작지의 지각·기타 비용이 발생하면 반드시 추가 계산한다. H와 L 피해 단가를 바꾸는 것은 실험 팔이 아니라 설명용 계산이다.

만약 c_H=10c_L, c_O=0이라면 R이 기대비용에서 우세할 조건은 q>5/335≈0.01493이다. 반대로 c_H=c_L이면 q>5/20=0.25가 필요하다. 이 값은 이 예시의 산술이며 산업 보편 수치나 TAKT 단가가 아니다. H가 전혀 없을 때(q=0)는 R이 명백히 나쁘다. 미래를 전혀 알지 못해도 조건부 분포와 손해 차가 충분하면 유휴 행동이 합리적일 수 있음을 보였으며, **무조건 유휴가 유리하다는 명제를 동시에 반증**한다.

추가 단위시험: H와 L이 t=0에 동시에 공개되면 P와 R이 같은 H 우선 배차를 해야 한다. A의 순서는 기존 점수의 실제 선택을 따르고 L 먼저라고 강제하지 않는다. 이 시험은 priority 자체의 효과와 미래를 위한 예약 효과를 분리한다. H를 실을 트레일러가 없거나 원자재 출고 불가이면 R의 대비도 이득은 0이어야 한다. 참고 개념: https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1080/01605682.2021.1999181 ; 모든 숫자는 이 절의 명시적 가정에서 계산.

## 6. EMS 원문 검토 — 근거의 강도와 상충관계

### 6.1 시드 1 — Jagtenberg, Bhulai, van der Mei

C.J. Jagtenberg, S. Bhulai, R.D. van der Mei (2017, 온라인 2016), Dynamic ambulance dispatching: is the closest-idle policy always optimal?, Health Care Management Science 20(4), 517–531. DOI 10.1007/s10729-016-9368-0.
- 시드: https://pubmed.ncbi.nlm.nih.gov/27206518/
- 저자 원문: https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf
- 기관 저장소: https://ir.cwi.nl/pub/24632
- [확립/조건부] 원문의 MDP 및 동적 MEXCLP 계열 배차 휴리스틱은 현재 호출의 최단응답 대신 후속 지역 커버리지를 고려한다. 모델은 수요지역, 차량의 위치/가용상태, 사건 도착률 등을 취급한다.
- [정량] Utrecht 사례의 지각 도착 비율이 closest-idle 대비 상대 18% 개선, 평균 390→535초(+37%). 원문 Fig.11 및 §8–9. Fig.11의 사례는 19대, 정책당 5,000시간 시뮬레이션. 18%는 %p가 아니라 기준 지각률에 대한 비율 변화이다. 원문은 이 상충 때문에 운영상 더 우월하다고 주장하지 않는다.
- [해석] 다른 차를 배차할 수도 있는 문제이며, 저위험 대기 요청이 있음에도 마지막 차를 남기는 연구와는 다르다. TAKT에는 '기존 목표 정시율만 좋게 만들 수 있다'는 반증용 사례로 사용한다.

### 6.2 시드 2 — Carvalho, Captivo, Marques

A.S. Carvalho, M.E. Captivo, I. Marques (2020), Integrating the ambulance dispatching and relocation problems to maximize system’s preparedness, European Journal of Operational Research 283(3), 1064–1080. DOI 10.1016/j.ejor.2019.11.056.
- 시드: https://www.sciencedirect.com/science/article/pii/S0377221719309683
- DOI: https://doi.org/10.1016/j.ejor.2019.11.056
- [조건부] 리스본 자료로 배차와 기지 이동을 통합하고 시간 대비도 기반 혼합정수계획과 pilot 휴리스틱을 비교한다. 현행 비교정책은 가까운 가용차 배차 및 원 기지 복귀. 출판사 공개 Highlights는 평균 초과시간을 구급차당 2.3분 감소시켰다고 보고한다. 이 값은 평균 응답 자체의 감소량과 다르다.
- [한계] 원문 전체의 상세 시간대별 지표, 2.3분의 정확한 계산 분모 및 신뢰구간은 접근 제한으로 not found. 공개 본문 일부와 초록을 확인했다. 마지막 차량을 반드시 예약해야 한다는 결과로 읽지 않는다. TAKT에서는 복귀 선택과 예약을 동시에 바꾸지 않고 후속 별도 요인 실험으로 고려한다.

### 6.3 시드 3 — Guigues, Kleywegt, Nascimento

Vincent Guigues, Anton J. Kleywegt, Victor Hugo Nascimento (2026), New heuristics for the operation of an ambulance fleet under uncertainty, Computers & Operations Research 191, article 107459.
- 시드: https://www.sciencedirect.com/science/article/pii/S0305054826000778
- DOI: https://doi.org/10.1016/j.cor.2026.107459
- 저자 2024 공개 프리프린트: https://arxiv.org/abs/2409.09158 ; https://arxiv.org/html/2409.09158
- 소스: https://github.com/vguigues/Heuristics_Dynamic_Ambulance_Management
- [조건부] BM, NM, GHP1, GHP2 등 배차 휴리스틱과 완료 후 재할당, 미래 시나리오로 2단계 비용을 평가하는 rollout을 비교한다. 현재 대응 시간 및 차량/요청의 능력 적합성, 미래 대응 가용성을 함께 고려한다. 미래 실제 호출 시각·유형·위치를 알려주지 않는다. 공개 원문의 수치 예시(2024판 표 3, 초 단위)는 아래와 같다. 최종 2026판 표의 동일 수치 여부는 not found; 공개 저자판 수치라고 명시한다.

| Rio 기반 저자판 표 3 사례 | CA(closest available) 평균 / 90분위 / 최대 응답 [초] | NM 평균 / 90분위 / 최대 [초] |
|---|---|---|
| 10대 | 2143 / 4289 / 8581 | 1824 / 3819 / 7680 |
| 18대 | 666 / 1264 / 3555 | 610 / 1144 / 2326 |
| 30대 | 343 / 698 / 2784 | 333 / 620 / 2154 |

출처: https://arxiv.org/html/2409.09158 (표 3). 이 비교는 대응시간이며 표 2의 배정 비용과 혼동하지 않는다. 각 사례의 개선율을 Leipzig 효과로 환산하지 않는다. 논문은 rollout의 추가 성능과 수초 수준의 계산을 보고하지만, 해당 연구의 계산시간은 TAKT 엔진 전체 재실행 시간 보증이 아니다. https://doi.org/10.1016/j.cor.2026.107459
- [후속] 같은 저자들의 Policies for the operation of an ambulance fleet under uncertainty based on a new preparedness metric (2026-08-14 온라인, Journal of the Operational Research Society), DOI 10.1080/01605682.2026.2716403은 새 대비도 및 9개 기존 방법 비교를 보고한다. 데이터/코드는 GitHub와 Zenodo 공개라고 출판사에 명시된다. 이번 조사에서는 §6의 직접 Zenodo 레코드 번호 및 전체 표는 not found. https://doi.org/10.1080/01605682.2026.2716403

### 6.4 마지막 차량 보류에 직접 관련된 원문

| 문헌·연도·게재처 | 내용과 조건 | 이 연구에의 판정 | 원문/DOI |
|---|---|---|---|
| Ana Paula Iannoni, Fernando Chiyoshi, Reinaldo Morabito (2015), Transportation Research Part E: Logistics and Transportation Review, 75, A spatially distributed queuing model considering dispatching policies with server reservation | SAMU 운영에 착안한 cutoff hypercube. 고·중·저 3유형, 저유형은 busy≥N1이면 자유 서버가 있어도 대기. 예시 N=3, 수요구역 3, 대기열 한도 3. 우선순위만 있는 비교와 독립 DES 사용 | 가장 직접적. 29대 판의 cutoff와 priority-only 대비 근거. 고우선 미서비스를 별도 backup으로 보낼 수 있다는 모델 가정을 TAKT에 몰래 도입하면 안 됨. 상세 수치 표 not found | https://doi.org/10.1016/j.tre.2014.12.012 ; https://www.sciencedirect.com/science/article/pii/S136655451400218X |
| Soovin Yoon, Laura A. Albert (2018, 온라인 2017), Health Care Management Science 21(4), 517–533, An expected coverage model with a cutoff priority queue | 공간 hypercube 근사와 혼합정수계획, 고우선 서비스의 기대 커버리지 및 저우선 손실 사이 trade-off, 우선순위 상대 중요도에 따라 cutoff 선택 | 직접 근거. 저우선 요청을 지우거나 백업에 무료 이전하지 않는 별도 제약이 필요. 세부 개선율 not found | https://pubmed.ncbi.nlm.nih.gov/28721549/ ; https://doi.org/10.1007/s10729-017-9409-3 |
| Eric DuBois, Laura A. Albert (2022, 온라인 2021), Journal of the Operational Research Society 73(11), 2536–2550, Dispatching policies during prolonged mass casualty incidents | 혼잡이 장기간 이어지는 환자 도착, 대기, 상태 악화, 이탈, 두 차량 유형. MDP에서 유휴 행동 허용; 최적 정책에서 저긴급 대기 중 유휴가 나타났으며 정적 유휴 휴리스틱도 평가 | 가장 강한 비작업보존 설계의 선행. 제조의 생산 피해 및 환자 악화는 동일하지 않음. 상세 정량표·정확한 최적 cutoff not found | https://doi.org/10.1080/01605682.2021.1999181 |
| Tobias Andersson, Peter Värbrand (2007), Journal of the Operational Research Society 58(2), 195–201, Decision support tools for ambulance dispatch and relocation | 구역별 대비도, 현재 저우선 응답의 허용 시간창에서 배차 후 최저 대비도를 높이는 선택, 재배치, aging 및 상황별 재할당 | 대비도와 우선순위 승격 근거. 직접적인 마지막 차량 유휴 증거로 오용 금지 | https://doi.org/10.1057/palgrave.jors.2602174 ; https://www.diva-portal.org/smash/get/diva2%3A201526/FULLTEXT01.pdf |
| Seokcheon Lee (2017, 온라인 2015), Health Care Management Science 20(1), 105–114, A new preparedness policy for EMS logistics | centrality 기반 대비도, 가중치 튜닝, 여러 조건에서 종전 대비도 정책보다 개선 보고 | 거리 기반 단일 수치가 아니라 운영 시나리오별 보정 필요. 보편 최적 가중치는 not found | https://pubmed.ncbi.nlm.nih.gov/26373555/ ; https://doi.org/10.1007/s10729-015-9340-4 |
| Damitha Bandara, Maria E. Mayorga, Laura A. McLay (2014), Journal of the Operational Research Society 65(4), 572–587, Priority dispatching strategies for EMS systems | 호출 심각도별 차량 선택과 생존 확률 목적, nearest가 항상 최적이 아님을 시뮬레이션으로 평가 | priority-only 대조군을 반드시 둘 이유. 현장 보편 생존률 개선치나 제조 손실단가로 전용 불가 | https://doi.org/10.1057/jors.2013.95 |

### 6.5 현장 관행 및 반대 근거

- [관행] NHS England의 2024 ambulance costing standards CM33은 가용하지만 미출동하는 시간의 원가를 구분한다. 대비 상태도 비용 없이 존재하지 않는다는 회계상의 참고이며 특정 마지막 차량 예약을 지시하지 않는다. https://www.england.nhs.uk/long-read/ambulance-costing-standards-2024/
- [관행/반대] South East Coast Ambulance Service의 2023 Dispatch SOP는 환자 응답을 시스템 상태 계획(coverage)보다 우선하며, 가장 긴급한 사건에 적합 자원을 배정하고 미배정 사건을 지속 재검토한다. 모든 EMS에서 마지막 차를 무조건 남겨야 한다는 주장과 양립하지 않는다. https://www.secamb.nhs.uk/wp-content/uploads/2024/09/Dispatch-Standard-Operating-Procedures.pdf (공식 문서의 검색 공개 부분 §5, §20; 전체 부록은 not found)
- [논쟁/미검증] 급하지 않은 것으로 분류된 대상이 실제로 안전하게 기다릴 수 있다는 가정은 자동으로 성립하지 않는다. 제조에서도 예측 오류로 E3로 분류된 상류 투어가 조립 정지의 원인이 될 수 있다. 그래서 실측 피해 및 aging 상한을 요구한다. 참조: https://doi.org/10.1080/01605682.2021.1999181 ; https://doi.org/10.1057/palgrave.jors.2602174

## 7. EMS에서 트럭으로 이전할 수 있는 것과 없는 것

| 구조 | EMS | 제조 물류 | 이전 조건/위험 |
|---|---|---|---|
| 시간 민감 피해 | 호출 이후 상태 악화 또는 목표 도달 지연 | 배치 자재 부족, 공장 정지, 작지 지각 | 피해 함수는 기존 장부로 다시 계산 |
| 가용 서버 | 응급 대응 자격과 위치를 가진 구급차 | 운전자·트랙터·트레일러·적재/화물 조합 | 교환가능 동일 서버 가정 금지 |
| 응답 종료 | 연구별 현장 도달/이송 등 | 하역/검수 뒤 적정 수량이 실제 사용 가능 | 트럭 출발·공장 도착만으로 완화 판정 금지 |
| 외부 요청 | 환자 호출, 모형에서 확률도착 | 외부 주문은 고정, 내부 결품 요청은 정책 상태에 의해 내생 | 외부 수요는 동일, 내생 사건은 정책별 발생·대응 모두 기록 |
| 유휴 | 현재 저우선 요청보다 미래 요청을 우선 | 비작업보존 보류/자원 옵션 | 선점 불가, 도크 및 근무 제약 유지 |
| 백업 | 일부 연구에서 다른 서비스에 넘기는 요청 | 현행 계약된 외주차가 있을 때만 가능 | 새 차량, 외주, 미처리 삭제 금지 |
| 위치 대비도 | 구역 커버리지, 재배치 | 공급처와 목적지 모두에 대한 물자 도달 | 지리·재료 커버리지 분리 |
| 목적 | 연구별 생존률·응답시간·커버리지 | 현행 경제 장부, OTIF, 상류/조립 보호, 안전 | 평균/꼬리/전체 비용/완료를 함께 판단 |

근거 원문: https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1057/jors.2013.95 ; https://doi.org/10.1016/j.ejor.2019.11.056 ; https://doi.org/10.1016/j.cor.2026.107459 ; 제조 쪽 정의는 본 제안 및 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md

[확립/논쟁] EMS의 서버 예약 존재와 모델상의 이득은 확인. 실제 자동차 공장 물류에서 29대 중 마지막 1대를 의도적으로 유휴시킨 동일 용량 짝비교 실증, raw-material emergency의 보편 피해 시한, 제조공장 호출률/보류 시간 최적값: not found. EMS의 분 단위 대응 목표나 수치 임계값을 그대로 쓰는 것은 정당화되지 않는다.

## 8. 공개 EMS 자료와 실행 모델

| 자원 | 실제 확인된 내용 | 추천 활용 | 한계/출처 |
|---|---|---|---|
| JEMSS.jl, Samuel Ridler, Andrew J. Mason, Andrea Raith(2022), European Journal of Operational Research 298(3), 1101–1113 | Julia EMS 이산사건 시뮬레이션 및 최적화. 설정 파일로 차량·호출·기지·도로망, 배차/재배치 정책 커스터마이징. 저장소는 Auckland, Edmonton, Manhattan, Utrecht 도시형 모형 명시 | 동일 자료에서 closest idle, 우선순위, cutoff=1, 유한 보류를 테스트하는 외부 검증 | 도시 모형이 실제 도시의 정확한 복제는 아니라고 README 명시; 개인 호출 원본인지 여부는 파일별 확인 필요. 실행 재현은 not found(이번에 미실행). https://doi.org/10.1016/j.ejor.2021.07.038 ; https://github.com/uoa-ems-research/JEMSS.jl |
| Guigues 등(2026) EMS 코드 | C++/Matlab 소스, 저장소 목록에 calls.csv, bases.csv, ambulances.txt, daily_scenarios 및 calibration 등 확인 | CA/BM/NM 등 기준 규칙, 미래 시나리오와 실제 도착 스트림 분리 참고 | 각 파일의 원본/합성 구분, 전체 데이터 사전, 라이선스, 재현 여부는 not found(파일 목록까지만 확인). https://github.com/vguigues/Heuristics_Dynamic_Ambulance_Management ; https://arxiv.org/html/2409.09158 |
| Rio 시각화/데이터 사이트(저자 공개 안내) | 저자 논문에서 호출·차량 이동, 정책별 응답 분포를 볼 수 있다고 안내 | 모델과 실제 호출 입력의 대응 점검 후보 | 사이트의 개별 데이터 다운로드·동작·라이선스는 not found. http://samu.vincentgyg.com/ ; https://doi.org/10.1016/j.cor.2026.107459 |
| FDNY NYC EMS Incident Dispatch Data | 공식 CAD 사건 생성부터 종료, 초기/최종 severity, 최초 배정/activation/on-scene 시각, 유효성 플래그, 응답초, 집계 지리 | 도착 시계열 및 초기 등급별 burst, 응답시간/보류 검증. 초기 등급만 온라인 특징에 사용, 최종 등급은 사후 검증 | 정확한 개별 위치 비공개. 모든 차량의 순간 상태·대체 가능한 반사실 출동 시간은 not found. 공개 메타데이터/필드 확인, 원시 전체 미다운로드. https://data.cityofnewyork.us/Public-Safety/EMS-Incident-Dispatch-Data/76xm-jjuj ; https://data.cityofnewyork.us/Public-Safety/EMS-Incident-Dispatch-Data/76xm-jjuj/data ; https://catalog.data.gov/dataset/ems-incident-dispatch-data |
| NEMSIS Public-Release Research Dataset | 2025 공개연구 자료 63,635,893 activations, 14,801 기관, 54 states/territories(공식 사이트), 연구 데이터 요청 절차 | 심각도 및 시간분포의 추가 참고; 데이터 사전·중복 단위 검증 필요 | 기관/주 식별 등 비공개, 완전한 지역 호출-가용 차량 추적용은 아님. dataset 신청/다운로드/필드 검증 not found. https://nemsis.org/using-ems-data/request-research-data/ |
| NHSX ambulance-DES | R simmer proof-of-concept; 저장소에 반복실행과 이벤트 기록·프로세스 시각화 스크립트 | 도크 대기와 유사한 서비스 단계·반복 평가 구조 참고 | 지역 지리/트럭 물리 모델 대체 불가; 코드는 미실행. https://github.com/nhsx/ambulance-DES |
| cutoff hypercube 해석 모델 | Iannoni et al.(2015) 3서버 예제, Yoon & Albert(2018) 근사·배치 최적화 | 작은 상태공간에서 cutoff와 비예약의 일관성을 독립 검산 | 논문 전체 수치·공식 실행 코드 not found; 백업 및 손실 처리 가정을 제거하거나 별도 표시해야 함. https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1007/s10729-017-9409-3 |

### 8.1 호출 시계열의 재구성과 baseline

[제안] FDNY의 incident_datetime을 사건 도착시각으로 하고 initial_severity_level_code를 도착 당시 분류로 유지한다. dispatch_response_seconds_qy, incident_response_seconds_qy 등은 유효성 플래그를 확인한다. 동일 CAD 사건의 중복 행, 취소 및 날짜·시간대/서머타임 문제를 데이터 사전으로 검사한다. 지리 식별자가 집계 수준이므로 거리/출발 위치를 임의로 복원하지 않는다. 최종 분류 및 미래 배정시각은 예측 입력으로 쓰지 않는다. 출처: https://data.cityofnewyork.us/Public-Safety/EMS-Incident-Dispatch-Data/76xm-jjuj/data

Δ 구간별 초기 클래스별 호출 개수 n_{j,b}를 사용하면

$$
\hat\lambda_{j,b}=\frac{\sum_{d\in training}n_{j,b,d}}{N_{days}\Delta}
$$

단위는 호출/분 또는 호출/틱(Δ의 단위와 동일). 시간구간별 분산/평균비 F=Var(n)/E(n), 지연 자기상관, 높은 부하가 연속되는 길이 분포를 비교한다. 평균 0이면 F는 NA. 분포를 예측할 때 과거 날짜로 훈련, 이후 날짜로 시험한다. 이는 제안 방법이며 FDNY에서 실측한 결과가 아니다.

공개 EMS 독립 시험의 최소 규칙:
- CA: 요청 공개 시 가장 빠른 적합 자유 차량, 없으면 대기.
- P: 현재 공개된 고우선 요청 우선, 저우선도 자유 적합차가 있으면 배차. 동일 거리·순위에는 고정 tie-break.
- R: P에 last-eligible cutoff+최대 보류시간만 더함.
- EMS 비교용 대안: 대비도 감소가 작은 차량 선택, 원 기지 복귀와 동적 재배치, NM/rollout. 이 요인들을 처음 세 팔의 차이로 혼입하지 않는다.
참조: https://doi.org/10.1057/palgrave.jors.2602174 ; https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1016/j.ejor.2021.07.038 ; https://doi.org/10.1016/j.cor.2026.107459

## 9. TAKT 29대 짝비교 실험 계약 — 실제 실행팀에 넘길 명세

### 9.1 세 팔과 추가 대안

| 팔 | 차량/운전자·기타 자원 | 규칙 | 무엇을 식별하는가 |
|---|---|---|---|
| A 기존 무예약 | 29대, 동일 트랙터/트레일러/운전자 | 봉인 기준판 배차/투어/보충 순위 그대로, 신설 긴급분류는 관측만 | 현재 방식 |
| P priority-only | A와 동일 | 공개된 고위험 요청 우선, 동일 분류/aging/후보/점수 tie-break, 가능한 저위험 후보도 즉시 발차 | 우선순위 개입 효과 |
| R last-reserve | A/P와 동일 | P+마지막 적합 가용 조합에만 §4의 유한 보류 guard | 예약의 순효과 R−P |
| R0 검산 | 동일 | R의 h_max=0 또는 guard off | P와 물리 해시/선택 일치 |
| R-fixed 별도 | 동일 | 위험 예측 없이 고정 cutoff=1 및 유한 만료 | 예측 자체의 가치 측정, 본 세 팔 이후 |
| R-oracle 별도 | 동일 | 실현 미래를 아는 상한 실험 | 절대 운영 후보로 채택 금지; 공정 비교와 섞지 않음 |

A/P/R의 물리 적재 가능성, 출고·상하차·운행·납기·법규, 복귀 기본 0, 기존 주문과 생산 계획, 차량 소유 비용, 기존 장부의 모든 단가와 판 종료 H_run=24,780틱을 동일하게 고정한다. 외부 공급, 주문, 교통·고장 등 외생 난수 스트림은 같은 시드의 같은 사건 키에 대응시킨다. 정책 때문에 호출 순서가 바뀌어 RNG 소비 순서까지 달라지는 경우 동일 시드만으로는 짝 보장이 충분하지 않으므로 외생 시나리오를 사건 ID 기반으로 고정·해시 검증한다. 내생적인 재료 부족이나 설비 작업 개시를 강제로 동일하게 만들지는 않는다. 레버가 기존 복귀 선택, 대수, 도크 수, 임금, 외부 수요를 변경하면 실패로 처리한다. 내부 비교 계약 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

### 9.2 수요 급증(burst) 정의와 시드

[제안] 정책과 무관하게 미리 정한 외부 수요의 공개 이벤트 열에서 창 길이 W에 따른 원자재 요구량/작지 release 건수를 센다. 서로 다른 품목의 kg/개를 직접 합치지 말고 BOM으로 공통 배치 요구에 환산하거나 요청 건수·표준 처리 트럭시간으로 나눈다. 예:

$$
B_{j,t}(W)=\sum_{i:t\le r_i<t+W,\ z_i=j}q_i^{*}
$$

여기서 r_i는 외부 release tick, q_i*는 선언한 공통 단위(건 또는 표준 트럭시간), z_i는 사전 지정 공장/그룹. 훈련 시드에서 B의 분위수 기준을 고정하여 평가 판에서 높은 구간을 burst라고 표시한다. W={30,60,120}틱(15/30/60분)은 제안 민감도이며 실제 관측 폭이 아니다. 창 경계·중첩 제거·상류/조립 burst 분류는 평가 전에 고정한다. burst를 선택할 때 R이 성공한 사건만 고르는 것을 금지한다.

- 1차: 기존 29대 외부 수요로 전체 15짝(예비 정밀도, 가능하면 새로운 봉인 시드 사용). 세 팔×15=45실행. 기존 9256–9270은 내부 이전 실험의 기준 확인 및 디버그에 활용하되 튜닝에 썼다면 독립 확인 시드와 분리.
- 2차: 신규 시드 수를 관측된 짝 차의 분산 및 사전 정의한 최소 효과로 결정하고 고정한다. 부하가 높은 시나리오도 기존 분포에서 사전 정의한 층으로 평가한다. 실제 외부 수요에 인위적으로 burst를 삽입하는 경우 별도 스트레스 테스트로 표시하며 같은 증분 수요를 A/P/R 모두에 넣는다. 기존 수요를 바꾸는 것이 기본 실험의 일부가 되면 안 된다.
- 원시 실행 결과에 test-set 정보 접근을 통제하고 예측 성능(위험 분위수 적중, false alarm)과 정책 결과를 분리. 사용자가 승인한 판정 계약의 실제 상대비용 상한 및 OTIF 여유를 먼저 읽어 봉인한다. X009에 적용할 정확한 수치 계약은 not found; 임의 상한을 기존 계약인 것처럼 작성하지 않는다.

내부 자료는 15짝이 작은 비용차를 가르기 어려웠음을 보고한다. 복귀 실험 구간 폭을 줄이는 데 51–66짝이 거론되지만 예약 효과의 필요한 표본수는 별도이다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md

### 9.3 동일 장부 유지

현재 장부를 기호로 나타내면(단위 G):

$$
J=J_{stop}+J_{late}+J_{truck}+J_{stock}+J_{other},
$$

$$
J_{stop}=\sum_{t=0}^{H_{run}-1}\sum_p c^{stop}_p S_{p,t},
\quad S_{p,t}\in\{0,1\},
$$

S는 현행 엔진이 정지비를 부과하는 상태, c_stop는 G/(공장·틱). 정확한 장부 계측 기준은 엔진을 변경하지 않고 기록한다.

$$
J_{late}=\sum_{i:C_i\le H_{run}}q_i c_i^{late}\max(0,C_i-d_i).
$$

C_i는 작지 닫힘 틱, d_i 납기 틱, q_i 수량, c_i^late G/(수량·틱). 경계에서 H_run 포함 여부는 기존 엔진의 정확한 종료 처리에 맞춘다. J_truck에는 현행 임금·연료·감가·마모·자본 등의 비용, J_stock은 재고 유지비, J_other는 기타 통행료·숙박 등을 기존 분류대로 포함한다.

$$
OTIF=\frac{\#\{i:d_i\in[0,H_{run}), C_i\le d_i\}}{\#\{i:d_i\in[0,H_{run})\}}.
$$

공식 정의는 판 개요의 작지 정시율이며 기존 주문 단위 OTIF를 그대로 쓴다. 일반 상업적 납품 OTIF의 별도 정의로 바꾸지 않는다. 분모 0은 NA.

[알려진 위험] 기존 장부에서는 지평 끝에 미완료인 작지의 지각비가 아직 부과되지 않을 수 있다. R이 더 많은 작지를 미완료로 남겨 싸게 보일 수 있으므로 평가를 바꾸지 않은 채 진단값을 함께 기록한다.

$$
J_{open}^{diag}=\sum_{i:C_i>H_{run}\ \mathrm{or\ open}}q_i c_i^{late}\max(0,H_{run}-d_i).
$$

이는 현재까지 이미 늦어진 미완료 작지의 진단용 누적량, 공식 J에 더하지 않는다. 완료시점이 필요하면 동일 외부 release 종료와 별도 공통 후속관측/비용 정의를 둔 대안 실험으로 분리한다. 기존 지각 장부가 수정될 경우 세 팔을 동일 장부로 재실험해야 한다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

### 9.4 응급 반응 및 대비도 결과 지표

응급 요청 e의 공개 시각 r_e, 출발 d_e^{dispatch}, 첫 도착 a_e, 부족 세트를 모두 사용 가능하게 한 시각 c_e, 피해 목표 시각 h_e를 기록한다(절대 틱). 요청 전에 이미 충족된 재료나 비응급 서비스는 별도로 태깅한다.

$$
W_e=d_e^{dispatch}-r_e,\quad
R_e=c_e-r_e,\quad
T_e=\max(0,c_e-h_e).
$$

W=발차 대기, R=실효 대응, T=피해 목표 초과(틱). 분 환산은 ×0.5. 서비스 목표는 실제 피해시각과 달리 별도로 사전 고정할 수 있다. 미완료 R은 +∞(검열 표시), 무조건 제외하여 평균을 좋게 보이지 않는다. 고위험 집합 E의 외부/참조 cohort는 팔 공통으로 정의하고, 내생 고위험 발생 집합은 팔별 발생수와 결과를 별도 보고한다. H_run까지 아직 피해 목표가 오지 않은 사건은 지각률 확정 분모와 별도로 우측검열 기록, h_e≤H_run인 사건 중 미완료는 목표 미달로 센다.

$$
f_{late,E}=\frac{\#\{e\in E:h_e\le H_{run},c_e>h_e\text{ 또는 미완료}\}}{\#\{e\in E:h_e\le H_{run}\}}.
$$

평균은 동일 고정 추적창 h* 내 제한응답으로도 비교:

$$
\overline R^{lim}_E=\frac{1}{|E^*|}\sum_{e\in E^*}\min(R_e,h^*).
$$

E*는 r_e+h*≤H_run인 공통 cohort, h*는 모든 팔 동일한 사전 지정 추적길이, 미완료는 h*. 완료된 요청만 평균과 p50/p90/p95도 보이되 완료율/검열률을 병기한다. 새 외부/참조 요청을 만들 때 필요한 피해 시각은 공통 사전 정의(동일 외부 작지·고정 시험 trigger)에 기반한다. R이 부족을 막아 내생 emergency가 애초에 생성되지 않는 유익한 현상과, 발생한 사건의 응답 개선을 분리해서 기록한다.

| 지표 | 분자/분모 및 단위 | 목적 |
|---|---|---|
| E0/E1 발생률 | 공통 외부 작지 또는 공통 관측창당 발생 수(내생과 외생을 분리) | 위험 발생 자체를 줄였는지 |
| 고위험 정시 응답률 | 1−f_late,E; 목표 시각 판내에 든 모든 고위험 요청 | 미완료 누락 방지 |
| 고위험 지각 길이 | 목표 초과 틱 합/고위험 cohort 수; 미완료는 지평까지 하한과 플래그 | 심한 지각과 가벼운 지각 구분 |
| 응답시간 | 제한평균/완료자 평균/분위수, 초·분·틱 표기 및 각각 분모 | Jagtenberg 상충 검증 |
| 긴급 도달 가능성 | λ 가중 C 또는 실현 요청 전 snapshot의 도달 가능률 | 대비도 점수와 실제 성능 차이 |
| 공급부족 완화율 | 필요한 모든 품목이 피해시각까지 사용가능해진 E의 수/E 전체 | 자재 커버리지 |
| 가용 0대 | 호출 가능 조합 0인 틱/H_run, 차종·요청별 별도 | 아이콘 유휴와 구분 |
| 실제 정지 시간 | 공장별 기존 재료부족 정지 틱 합, 공장·틱 및 비용; 상류와 조립 각각 | 한 계층의 피해 전가 방지 |
| 작업 완료·OTIF·막힘 | 기존 작지 정시/완료/미완료/차단 수와 기존 분모 | 종단 편향 및 굶김 방지 |
| 적재/운송 | 출고·하차 개수와 수량, 도크 대기 트럭틱, 빈 주행 틱, 차종별 | 보류로 다른 병목에 전가되는지 |
| 비용 | 공식 J 및 모든 장부 항, G, 판 단위 | 경제성 유지 |

개념 근거: https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf ; https://doi.org/10.1016/j.ejor.2019.11.056 ; https://doi.org/10.1007/s10729-017-9409-3 ; 장부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 구체 지표는 본 연구의 제안.

### 9.5 유휴 시간의 낭비를 직접 측정

$$
I_R=\sum_t\sum_v\mathbf1\{v\text{가 실제 호출 가능이고 저위험 feasible 계획을 guard 때문에 보류}\}.
$$

I_R 단위 truck-tick이며, 대기 요청이 없거나 법적 휴게·도크·적재 준비 중인 시간은 제외한다. 동일 트랙터를 두 번 세지 않으며 차량 상태 분해를 합하면 전체 트럭-틱과 일치해야 한다.

$$
\rho_R=\frac{I_R}{29H_{run}},\quad
\eta_R=\frac{N_{\text{예약으로 실제 적시 대응된 고위험 사건}}}{I_R\Delta t}.
$$

ρ_R는 전체 차량-틱 대비 예약 유휴 비율, η_R는 트럭-시간당 적시 응답 개선 사건 수(Δt를 시간/틱으로 두면 1/120). I_R=0이면 η는 NA. 분자에서 단순히 예약차가 나중에 응급 배송했다는 사실은 충분하지 않다. 같은 시점의 P 반사실에서 더 늦거나 실패할 사건이어야 한다. 국소 체크포인트 분기로 이를 확인하고 여러 예약 에피소드가 하나의 사건을 구한 경우 중복 계수 금지.

추가 계측:
- reservation episode 수, 유휴 틱, expiry(고위험 없음), emergency consumed, alternative freed, risk dropped, low aged, legal stop, horizon end 사유;
- 실제로 요청이 왔어도 R이 P보다 빨라지지 않은 에피소드;
- 보류가 저위험의 실제 정지·지각·미완료를 늘린 에피소드;
- 전망 교정: 각 q bin에서 예측 평균과 발생 빈도, Brier score n^{-1}Σ(q_i−y_i)^2; y_i는 사전 정의한 창 안에 실제 적합한 고위험 신호/요청이 왔는지. 겹치는 창은 독립 표본이라고 가정하지 않는다.
- 예약이 영향을 준 공장 및 상류→조립의 수량 배분 연결, 기존 재고의 로트 ID 한계를 명시.

의도적 유휴가 매번 비생산적이어야만 실패라는 뜻은 아니다. 보험 성격상 미사용 에피소드가 있어도 전체 기대효과가 클 수 있다. 그러나 측정 가능한 보호 효과 없이 유휴가 지속되거나 경제성·상류/조립 보호가 악화되면 채택 실패다. 사전 등록한 최소 η/최대 유휴예산은 연구팀이 피해와 비용의 실제 단위에 맞춰 정한다. 임의 목표를 기존 계약으로 칭하지 않는다. 관련 문헌: https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1080/01605682.2021.1999181 ; https://www.england.nhs.uk/long-read/ambulance-costing-standards-2024/

### 9.6 데이터 스키마와 재현 순서

| 로그 | 필수 필드 |
|---|---|
| external_event | scenario_id, seed, event_id, release_tick, event_kind, plant_id, item_id, quantity, due_tick, immutable_input_hash |
| decision | tick, state_hash, decision_id, eligible_tractor_trailer_driver_ids, candidate_tour_ids, class, forecast_version, observation_cutoff_tick, loss_if_dispatch, loss_if_hold, selected_action, reason, expiry |
| stop | tour_id, stop_index, node_id, arrival/departure_tick, dock_wait_ticks, picked/delivered quantity, load state before/after, feasibility audit code |
| reservation | episode_id, resource_ids, start/end, cumulative_hold_ticks, forecast_probability, predicted_loss, outcome/release_reason, candidate_low_tour_id, linked_emergency_ids |
| emergency | event_id, reference_cohort_id, observed_release_tick, class_before/after, estimated_harm_tick, actual_harm_tick, plant/item_set, qty, dispatch/arrival/usable ticks, failed_feasibility |
| production | plant_id, batch/work_order_id, demand_exists, line_state, missing_BOM, inventory_delta, material_ready_tick, start/end_tick, close/due_tick, stopped_ticks, ledger components |
| audit | legal_violations_by_type, inventory conservation, incompatible asset/route, blocked_order_ids, physical_trace_hash, config_hash, run_end_tick |

[제안] 로그는 계측 전용 sidecar로 저장하고 기존 기준판 해시와 판 동작을 변경하지 않는다. 같은 입력으로 계측 on/off 물리 해시가 동일한지 먼저 확인한다. 내부 체크리스트는 기존 실행기록에 계측을 섞으면 기준판 해시가 달라지고 실제 재고에서 로트 ID 추적 불가라고 지적한다. 따라서 sidecar와 수량 배분을 사용한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md

## 10. 통계적 판정과 반증 조건

같은 시드 s의 정책 비교 Y(R,s)−Y(P,s) 또는 Y(R,s)−Y(A,s)를 기본 단위로 한다. 이벤트를 독립 표본으로 세어 수천 개의 가짜 표본수를 만들지 않는다. 총비용은 d_s=J_R,s−J_P,s [G]와 상대 차 r_s=(J_R,s−J_P,s)/J_P,s (무차원, J_P,s>0)를 병기한다. 비교 대상의 판 비용이 0이면 상대값은 NA. 평균 상대 차와 전체 비용 합계의 비율 차는 서로 다른 통계량이라 표시한다.

$$
\bar d=n^{-1}\sum_s d_s,\qquad
s_d^2=\frac{1}{n-1}\sum_s(d_s-\bar d)^2,
$$
$$
CI_{95\%}=\bar d\pm t_{0.975,n-1}\frac{s_d}{\sqrt n}.
$$

정규 근사의 전제와 이상 시드를 점검하고, n짝 단위 부트스트랩으로 비용·정시율·제한 평균을 교차 확인한다. 시드 간 독립/대표성이 가정이다. 상대 목표 최소 효과 δ와 예비 짝 표준편차 σ_d로 확인 표본수를 설계할 때 정규 근사식

$$
n\approx\left(\frac{(z_{1-\alpha/2}+z_{1-\beta})\sigma_d}{\delta}\right)^2
$$

을 예산 참고로 쓰고 올림 처리한다. α는 유의수준, 1−β는 목표 검정력, δ와 σ_d의 단위는 동일. 이는 독립 짝 평균의 정규 근사 유도이며 실제 필요 시드 수가 아니다. 단측 비열등 계약이면 해당 단측 임계값으로 바꾸고, 여러 핵심 대비에 대한 오류율 관리를 사전 등록한다. 결과를 보며 유리할 때 멈추지 않는다. 프로젝트 내부 표본 설계에서도 확인 단계의 고정 시드 수를 권고한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md

| 반증/안전 조건 | 판정 방법 | 결론 |
|---|---|---|
| 고위험 정시 개선이 없음 | R−P에서 f_late,E 및 제한평균, 미완료를 확인. 사전 최소 개선과 CI 평가 | 우선순위 대비 예약 효과 부재; 성공 주장 기각 또는 표본 부족이면 보류 |
| 대기가 낭비 | I_R>0인데 보호 이득 없음, false alarm/expiry 증가, 예약비용 대비 회피손실 미달, 사전 유휴예산 초과 | 예약 규칙 수정/폐기 |
| 경제 악화 | 공식 총비용 R−A, R−P의 상한 및 기존 계약 검사. 진단 open late도 확인 | 비용 계약 실패 시 채택 금지; 새 장부로 성공 포장 금지 |
| 상류 희생 | 상류 정지비/시간, 막힌 작지, 필요한 원자재의 적시 입고가 나빠짐 | 상류 보호 실패(조립 개선만으로 면제하지 않음) |
| 조립 희생 | 조립 정지비/시간, 전체 BOM 충족, OTIF·막힘이 나빠짐 | 원자재 보호의 목적 실패 |
| 평균과 꼬리의 상충 | 지각 비율 하락하나 제한평균 및 p90/p95·저위험 최대 대기가 악화 | 사전 계약과 안전선에 따라 불채택/보류; 숫자 하나만 보고 채택 금지 |
| 법규/물리 무결성 | 신규 법 위반, 적재/자원 이중사용, 재고 보존 실패, 기존 대비 새 막힘 | 하드 실패 |
| 오라클/비교 오염 | 미래 정답지 참조, 외부 수요 해시 불일치, 복귀/대수/단가 변경 | 해당 비교 무효 |
| 통계적 불확실 | CI가 개선과 악화를 모두 허용하거나 응급 사건이 희소 | 방향 미상/보류. 유효 효과 없다고 단정 금지 |

기존 프로젝트 계약은 상대 비용 상한, OTIF 여유, 새 법 위반·새 막힌 작지 없음 등을 확인한다. 본 표의 더 세부적인 응급·상류·조립 기준은 X009용 제안이며 정확한 수치와 비열등 여유는 시험 전 소유자가 봉인해야 한다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md

## 11. 구현 전후 시험 케이스

아래는 신규 시험 fixture 명세이고 실제 엔진 결과는 아니다. 각 케이스는 초기 상태와 외생 요청열을 고정하고 stop 후마다 잔여 일정, 화물, 트레일러, 트랙터, 운전자 제약을 다시 계산한다.

| ID | 초기 상태/사건 | 예상 불변식 또는 판정 |
|---|---|---|
| T01 | 28 busy, L만 공개, E의 조건부 확률 낮음 | A=P=R, 예약 안 함 |
| T02 | 28 busy, L과 임박 E의 관측 위험신호, 나중 E 공개 | §5 예시처럼 R 응급 대응 가능, P는 L로 마지막 차를 소진할 수 있음 |
| T03 | T02와 동일 관측, E 미도착 | expiry 해제, 누적 h 한도 지킴, 유휴를 낭비 후보로 기록 |
| T04 | L과 E 동시 공개 | P=R의 고위험 우선, 예약으로 이미 공개된 E 차단 금지 |
| T05 | 유휴 트랙터 1, 호환 트레일러 없음 또는 운전자 휴게 | 해당 고위험 호출 가능 수 0; 유휴 아이콘으로 대비도 증가 금지 |
| T06 | 방문 1에서 하차 후 빈 공간·축하중·호환성이 바뀜 | 방문 2 재수거 계획은 변경된 적재 상태 기준으로 새 검증 |
| T07 | 적재 트레일러를 두 후보가 공유 | 최대 동시 가용조합 수가 둘로 세어지지 않음 |
| T08 | E 목적지에 가까운 차, 공급처 자재 미완료/도크 폐쇄 | G=1이어도 M=0, 유익한 예약으로 계산 금지 |
| T09 | 조립은 A+B 동시 필요, A만 긴급 배송 가능 | A 도착 자체를 배치 완화라고 계수하지 않음 |
| T10 | 상류 L 보류가 downstream E를 새로 발생시킴 | 상류 및 조립 정지·미완료에 악화 계상, 반사실 가치 재평가 |
| T11 | 휴게 직전/법규 경계/반환 중 차량 | 예약이 법적 가용성을 만들지 않음, 복귀 로직 고정 |
| T12 | 판 끝 직전 보류, 늦은 미완료 작지 | 기존 J 보존 및 진단 open tardiness에 남김 |
| T13 | 두 개의 E가 동시에 마지막 조합을 요구 | 같은 자원 중복 배정 금지; 서로 경쟁하는 계획을 하나의 시나리오에서 처리 |
| T14 | h_max=0, guard off | P와 선택/물리 출력 일치 |
| T15 | 같은 시드인데 두 팔의 내부 RNG 소비 순서 다름 | 외생 사건 ID와 해시가 동일; 불일치 시 비교 무효 |
| T16 | 오라클 입력 누출 검사(공개되지 않은 작지/고장) | 의사결정 입력에서 접근 불가, observation_cutoff_tick 검사 |

근거: https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1080/01605682.2021.1999181 ; https://doi.org/10.1016/j.cor.2026.107459 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 법규 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/

## 12. 결과표 — 현재 측정 여부 및 채택 판단

| 29대 실제 Leipzig 비교 지표 | A(기준) | P(우선만) | R(예약) | R−P 및 신뢰구간 | R−A 및 신뢰구간 |
|---|---|---|---|---|---|
| 사전 봉인된 동일 burst 시드 수 | not found | not found | not found | not found | not found |
| 고위험 적시 대응률/분모 | not found | not found | not found | not found | not found |
| 고위험 제한평균 응답/꼬리 | not found | not found | not found | not found | not found |
| 실제 대비도 개선/false alarm | not found | not found | not found | not found | not found |
| 예약 유휴 truck-tick | 0(정의상 guard 없음) | 0(정의상 guard 없음) | not found | not found | not found |
| 상류 정지비·정지시간 | not found | not found | not found | not found | not found |
| 조립 정지비·정지시간 | not found | not found | not found | not found | not found |
| 공식 전체 비용 | not found | not found | not found | not found | not found |
| 지각비/open late 진단 | not found | not found | not found | not found | not found |
| OTIF/완료/새 막힘 | not found | not found | not found | not found | not found |
| 법규·물리 위반 | not found | not found | not found | not found | not found |

A와 P의 예약 유휴 0은 정책 정의의 결과이지 총 유휴가 0이라는 측정이 아니다. §5의 수작업 짝비교는 별도 단위 테스트로만 보관한다. 이전 복귀 실험의 숫자는 A/P/R 실측에 대입하지 않았다.

실험팀 전달 순서: (i) 기존 계측과 해시 검증, (ii) 소형 fixture 및 공개 EMS에서 cutoff 검산, (iii) 현행 장부/법규/수요를 봉인, (iv) 세 팔의 29대 예비 짝, (v) 훈련과 독립한 확인 짝, (vi) 기존 판정 계약 + X009 안전 지표로 채택 여부 결정. 다른 판에 일반화는 Leipzig 통과 후 같은 설계로 별도 시험한다.

## 13. 미확인·한계 및 독립적으로 내린 결정

- 세 시드 중 Jagtenberg의 저자 PDF와 Guigues의 저자 HTML 공개 원문을 읽었고 Carvalho의 출판사 공개 초록·본문 부분을 확인했다. PubMed 직접 열기에서 CAPTCHA, ScienceDirect 직접 열기에서 403이 발생한 경우 검색에 노출된 출판사 자료와 DOI, 기관 원문, 저자 공개판으로 보완했다. Andersson/Värbrand 및 Jagtenberg PDF의 웹 스크린샷 조회는 실패하여 텍스트로 읽었다. Carvalho 상세 표 및 일부 서버 예약 논문의 상세표·최종 Guigues 2026판 수치 검증: not found.
- 공개 EMS 패키지를 내려받아 돌리거나 NYC 호출 원시 데이터에서 도착률을 추정하지 않았다. 코드 저장소·원문·공식 메타데이터 확인과 실행은 구별한다. JEMSS의 모델별 원시 호출 출처/실제 사건 시각의 완전성, Rio 코드의 파일별 라이선스 및 실행 환경, 후속 논문의 정확한 Zenodo URL: not found.
- 제조 분야의 직접적인 마지막 차량 예약 효과, 실제 29대 burst A/P/R 실행 결과, 관측 가능한 요청 발생률, 위험 분류 보정값, 최소 유휴 예산, 확정 판정 계약의 수치: not found.
- E0/E1/E2/E3/U, 29대 R/P/A 팔, h 그리드, q 기반 임계식, 응급 진단 분모, 두 가상 미래의 시간/비용 비율, 하드 실패 항목은 본 보고서가 독립적으로 고안한 시험 설계이다. 프로젝트 승인 사항이나 산업 표준인 것처럼 사용하지 않는다.
- 29대 대기 가정은 특정 조합의 비선점 서비스라는 조건을 가진다. 실제 TAKT가 진행 중 빈 복귀 차량의 재배차를 지원하지 않는다는 내부 기록을 존중했고 복귀 레버는 기본 0으로 고정했다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md
- 결론은 연구의 타당성을 승인할 수 있다는 것에 국한한다. 운영 채택, 장부 변경, 차량 증차, 외부 수요 변경, 법 제약 완화, 공급망에 실제 이득이 있다는 판단은 하지 않았다.

## 14. 권고사항 ↔ 근거 URL 최종 대응표

| 권고 | 근거의 종류/해석 | 출처 URL(전부) |
|---|---|---|
| R1. 마지막 가용 적합 조합을 조건부 예약하는 비작업보존 guard 연구 | 직접 서버 예약/유휴 MDP 연구. TAKT 성능은 미검증 | https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1007/s10729-017-9409-3 ; https://doi.org/10.1080/01605682.2021.1999181 |
| R2. 시간-피해 기준 E0/E1 및 aging, 불명 상태 분리 | EMS 긴급도 및 대기 중 위험 변화 참고, 제조 분류 자체는 제안 | https://doi.org/10.1057/palgrave.jors.2602174 ; https://doi.org/10.1057/jors.2013.95 ; https://doi.org/10.1080/01605682.2021.1999181 |
| R3. 실제 호출 가능 트랙터·트레일러·운전자·화물의 결합 검증 | 이질적 차량 능력·배차 상태의 EMS 모델, 제조 물리식은 자체 명세 | https://doi.org/10.1016/j.cor.2026.107459 ; https://arxiv.org/html/2409.09158 ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| R4. 지리 대비도와 재료 커버리지 분리 | 공간 대비도에서 착안, 제조 BOM 동시 필요 반영 | https://doi.org/10.1057/palgrave.jors.2602174 ; https://doi.org/10.1016/j.ejor.2019.11.056 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| R5. 대비도 손실을 현재 및 미래의 기대 장부 차로 평가 | 확률적 rollout과 대비도; 식은 본 보고서 유도 | https://doi.org/10.1016/j.cor.2026.107459 ; https://doi.org/10.1080/01605682.2026.2716403 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/math-third-batch-review-20261128.md |
| R6. 유한 보류·해제·누적 대기 상한·무선점 기본 | cutoff 및 aging 선행, h 값은 실험 변수 | https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1057/palgrave.jors.2602174 ; https://doi.org/10.1080/01605682.2021.1999181 |
| R7. 지각률·평균·꼬리·미완료·비용 공동 측정 | 평균 악화의 직접 정량 반례와 장부의 종단 문제 | https://pubmed.ncbi.nlm.nih.gov/27206518/ ; https://www.math.vu.nl/~sbhulai/publications/hcms2016.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| R8. JEMSS/공개 Rio 코드/NYC CAD로 독립 검산 | 저자 패키지·공식 자료. 실행 재현은 별도 | https://doi.org/10.1016/j.ejor.2021.07.038 ; https://github.com/uoa-ems-research/JEMSS.jl ; https://github.com/vguigues/Heuristics_Dynamic_Ambulance_Management ; https://data.cityofnewyork.us/Public-Safety/EMS-Incident-Dispatch-Data/76xm-jjuj |
| R9. 29대 A/P/R 짝, R−P로 예약 순효과 측정 | cutoff vs 비예약 우선순위 선행과 내부 실험 절차 | https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1007/s10729-017-9409-3 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
| R10. 실제 유휴비·미사용 예약·기아를 비용 및 보호효과와 감사 | EMS 비용 관행, 서버 예약 상충 | https://www.england.nhs.uk/long-read/ambulance-costing-standards-2024/ ; https://doi.org/10.1016/j.tre.2014.12.012 ; https://doi.org/10.1080/01605682.2021.1999181 |
| R11. 기존 장부·법규·외부 수요·복귀 유지, 지각 미완료 진단만 병기 | 내부 판정 계약·기준판 및 EU 법 원문 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ |
| R12. 실제 응급 및 상류/조립 보호가 없으면 반증, 비용 악화 및 새 막힘이면 채택 금지 | 연구조건의 trade-off 및 내부 계약; 직접 제조 증거 not found | https://doi.org/10.1007/s10729-016-9368-0 ; https://doi.org/10.1007/s10729-017-9409-3 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
