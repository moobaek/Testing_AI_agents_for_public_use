---
id: X023-webgpt
question_id: X023
domain: logistics
source: webgpt
title: 부족 작지 건너뛰기와 재삽입
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #23 — 배차가 모든 부족을 해결할 수 없을 때 생산 순서 자체를 제한적으로 바꾸는 것이 유효한지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X023 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X023 연구 보고서 — 결품으로 막힌 조립 작지의 제한적 순서 변경과 재삽입

조사일: 2026-11-28 KST. 연구 대상: 자동차 인바운드 물류 이산사건 시뮬레이션 TAKT, 특히 EU-LEIPZIG 29대 기준판.

## 0. 결론과 증거의 범위

**판정: 조건부 실험 가치 있음. 기본값 채택은 보류.** 현재 순서의 첫 작지가 결품 때문에 시작할 수 없지만 이미 공개된 뒤 작지는 다른 BOM으로 완전한 자재 세트를 확보하고 있다면, 해당 뒤 작지를 앞당겨 실제 생산을 계속할 수 있다. 그러나 이 방법은 자재나 운송 능력을 창조하지 않는다. 공용 부품을 선점하거나 원래 JIS 공급 순서를 무너뜨리거나, 밀린 작지를 끝내 재삽입하지 못하면 다른 공장·다른 고객·지평 이후로 손실을 이전할 수 있다. 따라서 우리 판에서 검증할 가설은 단순한 조립 정지 감소가 아니라 **29대·동일 외부 수요·동일 기존 비용 장부에서의 전 공장 정지 감소, 원래 납기 준수, 미완료 증가 없음, 물류 및 법 제약 보존**이다.

문헌 근거는 강하되 지표 전용은 불가하다. Hottenrott, Waidner & Grunow(2021)는 유럽 자동차 제조사의 실제 데이터에 기초한 시뮬레이션에서 기대 작업 과부하를 기존 산업 해법 대비 72%, 실패를 고려하지 않는 문헌 해법 대비 80% 줄였다고 보고했다. Yilmazlar, Kurz & Rahimian(2024)의 두 논문은 실패 확률을 고려한 순서 및 재삽입을 공동 설계할 때 작업 과부하가 약 20% 이상 또는 약 20% 감소할 가능성을 각각 보고했다. 이 수치들은 **작업 과부하(work overload)**이지 우리 장부의 자재 부족 정지틱이나 총비용 절감률이 아니다. 근거: https://doi.org/10.1016/j.ejor.2020.10.004 ; https://portal.fis.tum.de/en/publications/robust-car-sequencing-for-automotive-assembly/ ; https://doi.org/10.1016/j.ejor.2024.06.019 ; https://doi.org/10.1080/00207543.2024.2343819 .

동일한 BOM·배치 필요량·자재 접근 조건인 모든 대기 작지는 동일한 결품을 겪으므로 순서를 바꾸어도 해당 순간에 시작할 배치가 새로 생기지 않는다. 이는 이 연구에서 유도한 음성 대조의 수학적 성질이며, 특정 자동차 회사의 실측 수치가 아니다. 단순히 같은 제품군 이름을 가진 것만으로는 이 조건을 충족하지 않는다.

### 0.1 근거 구분 및 조사 방법

- [확립] 문헌의 명시적 모형, 공개 데이터 사양, 법령의 내용 또는 아래에서 가정을 명시한 수학적 귀결.
- [사례] 논문 저자가 보고한 실험/시뮬레이션 수치. 적용 대상과 비교 상대를 함께 표기한다. 실제 공장 도입 전후의 인과 효과로 해석하지 않는다.
- [관행] 문헌이 서술한 JIS·동결 구간·실시간 재삽입 등의 산업 실무. 개별 공장의 계약으로 일반화하지 않는다.
- [제안] TAKT에 이식하기 위해 새로 유도한 상태, 제약, 실험 팔, 판정 지표. 계수 또는 경계가 실측에서 얻어지지 않았으면 임의의 공장 실측값으로 제시하지 않는다.
- [내부] 프로젝트 자체 기록. 외부 검증된 산업 연구와 분리한다.
- not found: 확인 가능한 공개 자료에서 요청한 수치·코드·실행 결과를 찾지 못했거나 원문 접근이 제한된 경우. 존재하지 않는다는 주장과는 구별한다.

조사 절차: 사용자가 제시한 세 출판사 페이지를 직접 열고 제목·저자·연도·권호·결과를 교차 검색했다. 출판사 직접 열기 일부는 403 또는 접근 오류였으므로 검색에서 확인된 초록/서론, 저자 공개 사전논문 2편의 본문·식·표, TUM 기관 연구기록 및 저자 박사학위논문 제4장으로 보완했다. 동적 재삽입, JIS 복원, 부품 공급 제한, 공개 car-sequencing 벤치마크, 공통난수, EU 법규를 추가 검색했다. 실제 엔진 실행은 하지 않았다. 사전논문과 정식 게재판의 수치를 구별했다.

## 1. 연구 문제의 정확한 정의

### 1.1 현재 판과 실험 경계

[내부] 1틱은 30초, Leipzig 한 판은 24,780틱(8.6041667일)이다. 공장은 배치 단위로 생산하고 필요한 자재 모두가 존재할 때만 착수한다. 작지에는 공개 틱, 수량, 납기 틱이 있다. 공장 재고는 (공장, 품목)별 총수량으로 관리되며 입고 이후 물리적 로트 ID가 유지되지 않는다고 보고돼 있다. 29대 기준판에서 정지·지각 비용의 합은 지배 항이다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

[내부] 2026-11-27 거꾸로 그래프 검토에는 생산 착수 정책이 EDD(earliest due date)로 기록돼 있다. 시드 9201의 사례에서 정지 3,793,900 G(53.7%), 지각 2,285,820 G(32.3%)이며 단가는 각각 100 G/공장·틱, 5 G/수량·지각틱으로 기록되어 있다. 이는 해당 기준판 사례이지 모든 판에 적용할 공통 산업 단가가 아니다. EDD가 맨 앞의 미준비 작지를 만나면 반드시 정지하는지, 이미 준비된 다른 작지를 탐색하는지, 동률 처리와 부분 배치 정책이 무엇인지는 현재 실행 코드에서 별도 확인 필요(not found). 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

따라서 엄격한 고정 순서(Frozen)와 실제 제품의 현재 동작(Current)을 구분한다. Current가 이미 제한적인 건너뛰기를 수행한다면 Frozen과 Current를 동일하다고 가정해서는 안 된다. Frozen은 기전 설명의 대조군, Current는 제품 개선 여부 판정의 대조군이다.

[내부] 앞선 29대 복귀 정책 실험은 본 연구의 효과가 아니다. 당시 정시율 +3.06%p, 비용 +3.27%의 점추정과 구간이 보고됐고 기존 판정 계약 v2는 미충족이었다. 복귀 레버 기본값은 0 유지로 기록됐다. 원시 기록이 별도 SSD에 있다는 내부 메모도 확인했다. 그러므로 이 연구에서 배차·복귀 레버와 비용을 동시에 수정하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

### 1.2 작지·BOM·재삽입·설비 준비의 의미

다음은 [제안] 데이터 계약이다. 문헌의 차량 단위 모델을 그대로 우리 작지 단위로 읽지 않고 배치 물리와 고객 주문을 분리한다. 개념 근거: Boysen, Fliedner & Scholl(2009), European Journal of Operational Research 192(2), 349–373, https://doi.org/10.1016/j.ejor.2007.09.013 ; Yilmazlar et al.(2024), https://doi.org/10.1080/00207543.2024.2343819 ; 내부 판 구조 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

| 항목 | 정의 / 단위 / 보존 조건 |
|---|---|
| 외부 작지 i | 고유 ID, 고객 또는 목적지, 생산 공장 p(i), 제품 m(i), 원래 수량 q_i, 원래 공개 틱 r_i, 원래 납기 d_i. 정책에서 수정·취소·복제 금지 |
| 공개(released) | r_i ≤ t 이고 원래 주문이 미완료. 공개 전 주문의 수량이나 미래 결품을 이용해 착수하지 않음 |
| 배치 b | 작지 i에 속하는 실제 착수 가능한 생산 단위. 수량 q_ib, 부품 k의 총 필요량 a_ibk; Σ_b q_ib = q_i. 기존 배치 크기·분할 가능성 유지 |
| BOM | 단위제품의 품목별 소요량 β_mk. 수율·스크랩·포장단위 등 기존 규칙 포함 시 a_ibk는 해당 기존 규칙의 결과 사용. 단순 모델이라면 a_ibk=q_ib β_mk |
| 이종 작지 | 실제 배치 필요량 벡터 a_ib가 다르거나 준비 시간·예약·공정이 다름. 결품 회피의 직접 기전은 실제 사용 가능한 자재 요구의 차이 |
| 동종 작지 | 음성 대조에서는 모든 대기 배치의 필요량 벡터·처리시간·셋업·자재 예약/접근·생산 라인이 같음 |
| 막힘(blocked) | 수요가 있고 라인이 물리적으로 비어 있으나 원래 선택 작지의 완전한 필요량을 확보할 수 없는 상태. 설비 고장, 휴식, 셋업, 품질 보류는 별도 원인 |
| 재순서화(resequencing) | 공개·미착수 배치의 실행 순서를 허용 범위 안에서만 변경. 이미 가공 중인 배치를 중단하거나 완성품을 고객 ID만 바꿔 출하하지 않음 |
| 재삽입(reinsertion) | 일시 건너뛴 작지를 동일 ID·원래 납기·잔여 수량으로 다시 후보열에 넣어 착수 및 완료. 사실상 삭제하거나 새 주문으로 재발행하지 않음 |
| 셋업 | 제품 전환에 필요한 실제 시간 σ_mn 및 공구/자격/설비 조건. 현재 엔진에 없다면 0은 명시된 단순화이며 실제 공장의 무셋업이라는 주장이 아님 |
| JIS 약속 | 전달받은/전달한 공급 순서, 수량, 납품창, 키트 또는 제품 대응, 동결·수정 가능 범위. 고객 납기와 별도 필드 |
| 자재 준비 관측 | 현재 물리적 입고·품질 승인·미예약 가용 수량. 확정 출하 정보와 ETA는 예측일 뿐 현재 재고가 아님 |

[관행] 혼류 조립에서는 모델별 작업시간과 소요 부품, 셋업이 다를 수 있으며 순서 결정은 부하 평준화와 자재 사용 평준화에 영향을 준다. JIS는 단순히 납품 시각만 맞추는 것과 달리 사용 순서도 맞추는 방식이다. 차량 순서는 사전에 공급사에 전달되지만 결품 및 품질 이상으로 바뀔 수 있다. 출처: Boysen, Fliedner & Scholl(2009), https://doi.org/10.1016/j.ejor.2007.09.013 ; Meissner(2010), Logistics Research 2, 45–56, https://doi.org/10.1007/s12159-010-0026-5 ; Hottenrott et al.(2021), https://doi.org/10.1016/j.ejor.2020.10.004 ; Gujjula & Günther(2009), International Conference on Computers & Industrial Engineering, 668–673, https://doi.org/10.1109/ICCIE.2009.5223797 .

### 1.3 재순서화와 버퍼를 구분하는 이유

| 개입 | 무엇을 바꾸는가 | 이번 29대 주 실험 |
|---|---|---|
| 공개 작지 순서 변경 | 같은 자재·설비에서 착수 순서만 변경 | 허용, 제약하에서 |
| 재삽입 | 막힌 미착수 작지의 후속 착수 보장 | 허용, 반드시 추적 |
| 라인사이드 자재 버퍼 | 조립 직전 부품의 보유량·용량·재고정책 변경 | 금지; 별도 대안 팔 |
| 차체/완성품 재순서화 버퍼 | 차체/완성 모듈을 물리적으로 저장·선별·반출 | 신규 용량 금지; 기존에 실재하고 계측될 때만 사용 |
| 가상 순서 변경 | 물리적으로 호환되는 차체에 고객 주문 할당을 변경 | 이번 실험 금지; 별도 추적·호환성·계약 검증 |
| 미완성 생산 후 재작업 | 부족 자재 없이 착수한 뒤 나중에 설치 | 금지; 원래 all-BOM 착수 조건 위반 |
| 신규 대체 부품, 긴급차, 추가 근무 | 자재·운송·능력·비용을 바꿈 | 금지; 독립 대안 |

물리 버퍼와 가상 재할당 구분: Boysen, Scholl & Wopperer(2012), European Journal of Operational Research 216(3), 594–604, https://doi.org/10.1016/j.ejor.2011.08.009 ; Inman & Schmeling(2003), International Journal of Production Research 41(16), 3831–3848, https://doi.org/10.1080/00207540310001595792 ; Taube & Minner(2018), Omega 78, 99–111, https://doi.org/10.1016/j.omega.2017.11.006 . 부품 공급 결품과 재작업 용량의 관련성: Wohlleber & Grunow(2024), OR2024 발표 초록, https://or2024.de/wp-content/uploads/2024/08/OR2024-Scientific-Program.pdf .

특히 공장별 품목 합계만으로는 차량 지정 JIS 키트가 실제 어느 차량에 할당되었는지 증명할 수 없다. 따라서 JIS가 없는 일반 재고 부품의 작지 순서 변경은 현 모델에서 실험할 수 있지만, 특정 차량/키트 순서가 잠긴 부품까지 허용하려면 원래 할당과 호출·확정·입고의 연결 정보가 필요하다. 자료가 없으면 해당 주문은 잠그거나 별도의 비현실적 상한 실험으로 분리한다. 프로젝트의 실제 JIS 동결 기간·공급사 승인 허용폭·라인사이드 용량: not found. 내부 재고 자료: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 2. 수학 모델 — 확률적 혼류 순서 및 재삽입

이 절은 출판된 모형과 그로부터 별도로 설계한 네트워크 제약을 구분한다. 기호는 논문 기호와 프로젝트 기호의 혼동을 피하기 위해 재정의한다.

### 2.1 출판 모형: 작업 과부하와 2단계 확률 계획

Yilmazlar, Kurz & Rahimian(2024), EJOR 319(1), 206–221, https://doi.org/10.1016/j.ejor.2024.06.019 . 공개 사전논문(2023) 식 (1)–(2), https://arxiv.org/pdf/2306.12618 .

차량 집합 V, 순서 위치 j, 작업 스테이션 k, 실패 시나리오 ω, 그 확률 p_ω, 차량 i의 스테이션 작업시간 τ_ki, 공통 사이클 시간 c, 스테이션 길이를 작업시간으로 환산한 L_k(논문 단위 TU), 순서 결정 x_ij∈{0,1}라 두면 기본 배치 제약은 다음과 같다.

$$
\sum_i x_{ij}=1,\quad\sum_j x_{ij}=1 .
$$

실패 차량을 제거해 실제로 수행하는 순서에 대해 b_kj^ω를 해당 스테이션 작업시간, z_kj^ω를 작업자의 시작 위치(시간 환산), w_kj^ω를 과부하시간으로 둔다. 논문의 side-by-side 보조 작업자 정책에 해당하는 식을 정리하면 다음과 같다.

$$
\begin{aligned}
z_{kj}^{\omega}-z_{k,j+1}^{\omega}-w_{kj}^{\omega}
 &\le c-b_{kj}^{\omega},\\
z_{kj}^{\omega}-w_{kj}^{\omega}&\le L_k-b_{kj}^{\omega},\\
z_{kj}^{\omega},w_{kj}^{\omega}&\ge0.
\end{aligned}
$$

초기 및 종료 경계는 논문의 설정에 따르며, 목표는 기대 과부하 총량 최소화이다.

$$
\min_x \sum_{\omega}p_{\omega}Q(x,\omega),
\quad Q(x,\omega)=\min_{z,w}\sum_{k,j}w_{kj}^{\omega}.
$$

동일한 시간 환산, L_k≥c, 보조 작업자가 경계에서 잔여 작업을 인계하는 가정이라면 순서를 빠르게 평가하는 형태는 다음과 같다.

$$
w_{kj}=[z_{kj}+b_{kj}-L_k]_+,\quad
z_{k,j+1}=[z_{kj}+b_{kj}-w_{kj}-c]_+ .
$$

여기서 [x]_+=max(0,x). 이 w는 부족한 자재 수량도 아니고 정지 장부의 틱도 아니다. 프로젝트에 보조 작업자나 스테이션 경계가 모델링되어 있지 않다면 새 비용으로 넣지 말고 별도 안전 제약 또는 진단 지표로만 쓴다. 관련 출판 원문 및 사전논문: https://doi.org/10.1016/j.ejor.2024.06.019 ; https://arxiv.org/pdf/2306.12618 .

독립 실패를 가정하는 모델에서는 차량 i의 실패 확률 f_i, 시나리오에 차량이 존재할 때 e_iω=1로 두고

$$
p_\omega=\prod_{i\in V} (1-f_i)^{e_{i\omega}}f_i^{1-e_{i\omega}}
$$

로 평가할 수 있다. 공유 트럭·도크·공급사 결품은 동시 실패를 유발할 수 있으므로 우리 판에서는 독립 베르누이로 대체하지 말고 시드별 상관 구조와 실제 물류 사건을 유지한다. 독립 가정의 출처: https://arxiv.org/pdf/2307.11869 ; 네트워크 구조의 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 2.2 출판 모형: 재삽입을 포함하는 확률 계획

Yilmazlar, Kurz & Rahimian(2024), International Journal of Production Research 62(23), 8485–8504, https://doi.org/10.1080/00207543.2024.2343819 . 수학 세부 및 아래 표의 공개 사전논문은 Yilmazlar & Kurz(2023), arXiv:2307.11869v1, https://arxiv.org/pdf/2307.11869 (공개판 저자 표기와 게재판의 차이를 명시).

[확립: 논문 모형] 사전논문 3.1–3.2절은 초기 순서, 실패 후 복구 준비 시점, 재삽입 간격, 미삽입 수 상한과 최종 착수 가능일을 모델링한다. 준비 완료된 차량만 재삽입하며, 미삽입 차량이 누적될 때의 손실을 별도 목표로 둔다. 저자들의 두 목적은 총 작업 과부하와 재삽입하지 못한 차량의 대기일 제곱합을 줄이는 것이다. 이해를 위해 논문 목적의 구조를 단순 표기하면

$$
\min \left(
E_\omega[\sum_{k,j}w_{kj}^{\omega}],
E_\omega[\sum_{i\in F_\omega}(1-y_i^\omega)g_i^2]
\right),
$$

y_iω는 실패 차량이 해당 계획기간에 재삽입되었는지 나타내고 g_i는 대기일 기반 가중치이다. 이 식은 구조 요약이며 원문 식의 모든 경계와 시간 인덱스를 옮긴 것은 아니다. 원문에는 재삽입하지 않는 차량을 더미 위치로 보내는 표현이 있다. 우리 판에서는 더미 위치가 물리적으로 완료되었거나 장부가 닫혔다는 뜻이 되어서는 안 된다. 출처: https://arxiv.org/pdf/2307.11869 .

### 2.3 TAKT 착수 조건과 자재 보존

[제안/유도] 공장 p, 품목 k, 시간 t, 배치 b, 시나리오 ω. I_pkt는 입고 및 품질 승인 반영 후의 실제 재고(개, kg 등 품목 단위), R_pkt는 다른 확정 예약을 위해 남겨야 하는 수량, a_bk는 배치 필요량, A_pkt는 다음 경계까지 실제 도착한 양, G_pkt는 상류 생산으로 완료되어 증가한 양, O_pkt는 출하량, X_bt∈{0,1}는 착수 사건, P(b)는 생산 공장이다. 원래 엔진의 사건 순서를 사용해야 하므로 같은 틱 도착·착수의 우선순위를 두 팔에서 동일하게 고정한다. 그 사건 순서에 일관되게 장부 경계를 잡으면

$$
I_{pk,t+1}=I_{pkt}+A_{pkt}+G_{pkt}-O_{pkt}
-\sum_{b:P(b)=p}a_{bk}X_{bt},
\quad I_{pk,t+1}\ge0.
$$

재고 총량과 자유 재고를 구분한다. 후보 b에 귀속된 확정 예약은 자기 예약으로 사용 가능하지만, 타 작지 예약은 제외한다. 후보 b의 가용수량을 V_bkt라고 하면

$$
Ready_b(t)=\mathbf1\{\forall k:\ V_{bkt}\ge a_{bk}\}.
$$

단순 예약 없는 경우 V_bkt=I_P(b),k,t. 복수 라인이 같은 재고를 사용하면 개별 Ready가 동시에 참이어도 합산 착수량은 자유재고 이하이어야 한다. 배치 시작과 차감은 원자적이어야 한다.

$$
\sum_b a_{bk}X_{bt}\le I_{pkt}^{\mathrm{available}}
\quad(\text{같은 공장 및 같은 재고 풀의 동시 배치}).
$$

추가 착수 제약:

$$
X_{bt}\le\mathbf1(t\ge r_i),\quad
\sum_t X_{bt}\le1,\quad X_{bt}\le Ready_b(t).
$$

라인별 단일 용량이면 처리 구간 [S_b,C_b)에 동시 배치가 겹치지 않아야 하며, 전환시간이 존재하면 연속 배치 a,b에 대해 S_b≥C_a+σ_m(a),m(b). 배치 종료 C_b는 기존 엔진의 생산 속도, 고장, 셋업 및 기존 시간 규칙으로 결정한다. 작지 완료 C_i=max_b C_b는 모든 잔여 수량이 완성된 후에만 정의한다. 폐기·부분 완료·품질 처리 역시 기존 계약을 그대로 따른다.

이 보존식과 Ready 조건은 프로젝트의 전부품 착수 규칙에서 유도한 것이며, 외부 논문의 식을 그대로 복사한 것이 아니다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 혼류 작업시간과 순서 모형 근거 https://doi.org/10.1016/j.ejor.2007.09.013 .

### 2.4 Lookahead, displacement, 동결, 재삽입 제약

[제안] 각 공장에 원래 EDD/계획 순위 j_b^0를 보존하고, 원래 공개된 미착수열의 첫 W개를 후보로 삼는다. W=1은 엄격 고정열이다. W는 탐색 폭이지 건너뛴 주문을 삭제하는 개수가 아니다. W∈{1,2,4,8}은 작은 탐색을 위한 제안 수준으로서 실제 OEM의 허용값이나 추천 최적값은 아니다. W와 별도로 다음을 둔다.

- Δ^-_b, Δ^+_b: 원래 계획 위치보다 최대 몇 배치 앞당기고 늦출 수 있는지(개수).
- n_b(t): b가 준비열에 존재하는 동안 원래 b 뒤였던 배치가 앞서 착수한 누적 횟수(단위: 배치). 같은 순서 창을 반복적으로 적용해 무한 이동시키는 일을 막는다.
- H_b^skip: 최초 실제 건너뛰기부터 경과한 틱의 상한.
- B_p^max: 공장별 보류 배치 수 상한. 기존 물리 버퍼가 필요하면 그 용량과 점유도 별도로 제한한다.
- JIS-lock_b: 확정 호출 또는 키트·차체 위치 제약 때문에 변경 불가능한지.
- ρ_b(t): 재삽입 우선순위/재삽입 준비 상태. 재고가 회복되지 않았으면 강제 생산 금지.

완료 순서 전체에 대해서는 위치 변위를 아래처럼 제한한다. 지평 내 미착수 작지는 임의의 가짜 완료 위치를 부여하지 않고 별도로 남긴다.

$$
-\Delta_b^-\le j_b-j_b^0\le \Delta_b^+,\quad
n_b(t)\le K_b,\quad |Deferred_p(t)|\le B_p^{\max}.
$$

각 선택 시 건너뛰는 모든 앞선 배치의 n_b를 1씩 증가시킨다. n_b=K_b 또는 보류 경과 H_b^skip에 도달한 배치가 있으면 더 뒤의 새로운 배치 시작을 막고, 준비 완료된 가장 긴급한 보류 배치부터 재삽입한다. 아직 준비가 안 됐다면 정지/예외를 그대로 기록하고 물리적으로 가능한 보충을 기다린다. W=2여도 상한이 없으면 가장 오래된 배치를 무한히 미룰 수 있으므로 별도의 누적 변위·시간·보류량이 필수다.

원래 확정 JIS 순서의 선행관계 집합 E^lock에 대해서는 j_a<j_b, (a,b)∈E^lock를 유지한다. 확정 납품창과 키트 접근 순서도 지켜야 한다. 단, 승인된 변경이 가능한 항목은 승인된 범위만 별도 기록하며 이번 1차 실험에는 신규 승인으로 범위를 넓히지 않는다. 재삽입이 기존 납기 내 가능한 경우에는 예상 완료가 납기보다 늦어지는 선택을 금지한다. 구체적 slack 기반 검사는 2.6절.

관련 근거: 실제 동적 막힘 정보·납기 조건을 함께 다룬 Franz, Koberstein & Suhl(2015), IJPR 53(11), 3433–3447, https://doi.org/10.1080/00207543.2014.993046 ; JIS 하의 제한된 재순서화 Gujjula & Günther(2009), https://doi.org/10.1109/ICCIE.2009.5223797 ; 재삽입 한도 및 준비 시점 https://arxiv.org/pdf/2307.11869 ; limited lookahead 및 OEM 순서 복원 Taube & Minner(2018), https://doi.org/10.1016/j.omega.2017.11.006 .

### 2.5 과부하 제약: 전통 car-sequencing과 실제 작업시간

[확립] 옵션 o를 설치해야 하는 배치/차량의 이진 표시 h_bo, 연속 N_o개 중 허용 최대 H_o개인 옵션 제약은 다음 형태이다.

$$
\sum_{j=s}^{s+N_o-1}\sum_b h_{bo}x_{bj}\le H_o
\quad \forall o,s.
$$

이미 생산한 앞부분과 후보 순서의 경계를 포함해 계산한다. 예를 들어 1/2 규칙은 이 옵션을 필요로 하는 차량을 연속 두 대 생산하는 것을 금지한다. 소프트 규칙이라면 초과 v_os≥0을 우변에 추가하고 기존 운영규칙의 허용 한도 안에서 관리할 수 있다. 이는 CSPLib 001의 표준 제약에 해당한다. 출처: https://www.csplib.org/Problems/prob001/ ; Prandtstetter & Raidl(2008), EJOR 191(3), 1004–1022, https://www.sciencedirect.com/science/article/abs/pii/S0377221707004535 .

[제안] TAKT 배치가 여러 대를 포함한다면 차량 단위 H/N 규칙을 배치 슬롯에 그대로 적용할 수 없다. 배치 내부의 확정 차량 순서를 펼치거나, 실제 배치별 작업량과 용량 제약으로 변환해야 한다. 옵션·스테이션 데이터가 없는 현재 판에서는 문헌상의 작업 과부하 절감량을 더하지 않는다. 실제 차체 접근 가능성과 공정 셋업 시간은 not found이므로, 물리 제약을 확인할 수 없는 재순서화는 단순 집계판 상한으로 표시한다.

### 2.6 납기 및 무한 건너뛰기 방지

[제안] 원래 납기 d_i는 절대 변경하지 않는다. 현재 시점의 예측 자재 준비, 셋업, 남은 처리, 확정 순서와 선행 작업을 고려한 가장 빠른 가능 완료 E_i(t)를 계산하면 여유는

$$
slack_i(t)=d_i-E_i(t).
$$

E_i(t)는 낙관적 하한과 실제 실행 가능한 후보 계획의 완료 예측을 구분해야 한다. 하한이 d_i 이하라는 사실만으로 납기가 보장되지는 않는다. 확정된 공급·설비 제약으로 실행 가능한 계획이 존재할 때 새로 납기 위반을 만드는 변경은 금지한다. 이미 결품으로 원래 납기가 물리적으로 불가능하면 해당 납기를 늦추지 말고 불가피 지각으로 보고하며, 준비되는 즉시 안전한 가장 빠른 위치로 복구하는 규칙을 둔다. 단지 모든 주문의 납기를 hard constraint로 만들면 기준판 자체가 infeasible일 수 있다.

시나리오 집합 Ω에서 서비스 위험을 별도 안전조건으로 둘 경우

$$
\sum_{\omega}p_\omega\mathbf1\{C_i^\omega\le d_i\}\ge 1-\epsilon_i
$$

를 사용 가능하다. 단, ε_i는 고객 허용 위험 또는 사전 등록 계약에 근거해야 하며 임의 설정으로 원래 납기 위반을 정당화하지 않는다. 재삽입에 성공한 비율과 정시 완료 비율은 별개다. 실제 보장에는 원래 확정 JIS 호출과 출하창도 보존해야 한다. 프로젝트에 해당 계약값이 있는지: not found. 출처: 동적 납기 모형 https://doi.org/10.1080/00207543.2014.993046 ; 실패 복구의 최종 착수 가능일 https://arxiv.org/pdf/2307.11869 .

### 2.7 공급 보충과 다른 공장의 결품 이전 방지

[제안/유도] 고정 순서 F와 후보 순서 R의 시간별 누적 부품 소비량을 각각

$$
D_{pk}^{P}(t)=\sum_{\tau\le t}\sum_{b:P(b)=p}a_{bk}X_{b\tau}^{P},
\quad P\in\{F,R\}
$$

로 둔다. ΔD_pk(t)=D_pk^R(t)-D_pk^F(t)는 수요 총량 변경이 아니라 당겨지거나 밀린 소비량이다. 같은 작업 집합이 모두 완료되면 해당 집합의 총 BOM 소비량은 동일하다(기존 스크랩·수율 등의 변화가 없다면). 그러나 중간 시점 ΔD가 양수이면 공용 부품을 더 일찍 소모하고 발주/보충 시각, 트럭의 목적지 경쟁, 상류 생산 및 다른 공장의 준비율이 달라질 수 있다. 따라서 순서 변경이 물류 독립 개입이라는 가정은 성립하지 않는다.

예측 구간 h에서

$$
\widehat I_{pk}(t+h)=I_{pkt}+
\sum_{u=t}^{t+h}\left(\widehat A_{pku}+\widehat G_{pku}-\widehat O_{pku}-\widehat D^{step}_{pku}\right).
$$

예약된 타 작지나 타 공장행 확정 화물은 현재 후보를 위해 재할당하지 않는다. 예상 도착은 이미 확정된 물량·ETA의 예측으로만 쓰고 착수 준비는 실제 도착으로 확인한다. 향후 공유 공급 부족이 예상되면 후보를 거절하거나 원래의 합법적 배차 규칙 아래 네트워크 반사실 분기를 비교한다. 계측만 하는 1단계에서는 예측 개선이나 배차 점수 변경을 같이 넣지 않는다.

공장 p의 실제 자재 정지틱 S_p^P, 원래 납기 내 완료해야 하는 미완료 수 U_p^P에 대해 강한 무이전 조건은 다음이다.

$$
S_p^R-S_p^F\le0\quad(\forall p\ne p_{\rm target}),\quad
U_p^R-U_p^F\le0.
$$

우선 조립 A/B와 상류 C/D/F 등 모든 공장을 별개로 보고, 합계 개선이 개별 악화를 가리는지 검사한다. 엄격한 per-seed 무악화 판정이 너무 강해서 보류되는 경우에만 실험 전에 허용 마진을 합의하는 별도 대안을 둘 수 있다. 새로 늦거나 새로 미완료된 주문의 ID 집합도 비교한다. 단순한 OTIF 상승은 개별 고객 약속 보존의 증거가 아니다.

이 물류 결합 제약은 우리 모델을 위해 유도했다. JIS 재배열 제약에 대한 문헌 근거: https://doi.org/10.1016/j.omega.2017.11.006 ; https://or2024.de/wp-content/uploads/2024/08/OR2024-Scientific-Program.pdf ; 프로젝트의 동시 부품 필요성과 상류 효과: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

### 2.8 통합 확률적 실행 모형

[제안] 시나리오 ξ=(외부 주문, 합법적 운행, 도크 대기, 생산 소요, 공급 지연 등 기존 확률 사건), 시점 t까지 관측한 정보 F_t, 정책 π(F_t)를 둔다. 지금 실행할 결정은 관측 가능한 것만 이용해야 한다. 같은 관측 이력의 시나리오들은 같은 첫 결정을 사용한다(nonanticipativity). 실시간 재삽입은 2단계 모형의 완전한 사후정보 가정과 다르다.

$$
\min_{\pi\in\Pi_{\rm feasible}}
E_\xi[J_{\rm existing}(\pi,\xi)]
$$

제약은 공개, 배치량 보존, 모든 BOM 확보, 설비·셋업, 동결/JIS, 누적 변위, 재삽입 상한, 고객 약속, 29대, 원래 합법적 운행, 네트워크 물류 균형이다. 추가 목적(과부하, 변위, 미완료 대기)은 우선 진단 또는 안전 제약으로 사용하고 기존 평가 장부에 몰래 합산하지 않는다. 샘플평균근사(SAA)는 학습/후보 선정용 시나리오와 평가용 시드를 분리해 적용할 수 있다. 문헌의 2단계 및 SAA 근거: https://doi.org/10.1016/j.ejor.2024.06.019 ; https://doi.org/10.1080/00207543.2024.2343819 .

## 3. 자동차 사례에서 보고된 효과 및 실패 양상

### 3.1 지정 논문과 추가 사례 비교

| 출처 (저자·연도·게재처) | 데이터 / 비교 | 보고된 결과 및 한계 |
|---|---|---|
| Hottenrott, Waidner & Grunow(2021), Robust car sequencing for automotive assembly, EJOR 291(3), 983–994. https://doi.org/10.1016/j.ejor.2020.10.004 ; https://www.sciencedirect.com/science/article/pii/S0377221720308638 ; 저자 학위논문 제4장 https://mediatum.ub.tum.de/doc/1580091/document.pdf | 유럽 OEM 실제 데이터, 51교대·17일·교대당 300대. 실패를 고려한 사전 강건 순서 | 기대 작업 과부하 72% 감소(산업 해법), 80% 감소(실패 무시 문헌 해법). 실시간 재삽입 자체는 연구 범위 밖이며 자재 정지 감소율은 not found |
| Yilmazlar, Kurz & Rahimian(2024), Mixed-model sequencing with stochastic failures: A case study for automobile industry, EJOR 319(1), 206–221. https://doi.org/10.1016/j.ejor.2024.06.019 ; https://www.sciencedirect.com/science/article/pii/S0377221724004673 ; https://arxiv.org/pdf/2306.12618 | 제조사 파트너에서 영감을 얻은 인스턴스, 실패 반영 사전 순서와 실패를 고려하지 않은 순서 | 기대 작업 과부하 20% 이상 감소. 차량 제거 후 후속 차량 당김을 가정. 임의의 재순서화 허용 연구가 아니므로 29대 정책의 비용 절감률은 not found |
| Yilmazlar, Kurz & Rahimian(2024), Mixed-model sequencing with reinsertion of failed vehicles: a case study for automobile industry, IJPR 62(23), 8485–8504. https://doi.org/10.1080/00207543.2024.2343819 ; 공개 2023 사전논문 https://arxiv.org/pdf/2307.11869 | 실패와 재삽입을 공동 고려한 2목적 확률계획, 산업형 인스턴스의 동적 재삽입 모의실험 | 과부하 약 20% 감소와 대기 감소. 게재판 데이터 제공은 저자 요청 방식. 원자료 공개 다운로드 및 29대 인바운드 비용·OTIF 수치는 not found |
| Franz, Koberstein & Suhl(2015), Dynamic resequencing at mixed-model assembly lines, IJPR 53(11), 3433–3447. https://doi.org/10.1080/00207543.2014.993046 ; https://ideas.repec.org/a/taf/tprsxx/v53y2015i11p3433-3447.html | 산업 시험자료; 차단 해제 즉시 삽입 vs 적합 위치 대기, 납기 제약 | 두 방법 모두 실무 기반 단순법보다 개선, 재계획은 추가 개선. 본문 접근 제한으로 정확한 개선률 not found |
| Taube & Minner(2018), Resequencing mixed-model assembly lines with restoration to customer orders, Omega 78, 99–111. https://doi.org/10.1016/j.omega.2017.11.006 ; https://www.sciencedirect.com/science/article/pii/S0305048316309124 | 모듈 공급사의 순서 변경과 FIFO mix bank에 의한 OEM 주문 순서 복원; 통제된 시험 데이터 | 그대로 생산할 때 대비 모형 목적값 평균 50% 초과 절감 보고. 부하/자재 사용 평준화/색상 묶음의 목적값이며 실제 전 공장 물류 총비용 절감률은 not found |
| Gunay & Kula(2017), A stochastic programming model for resequencing buffer content optimisation in mixed-model assembly lines, IJPR 55(10), 2897–2912. https://doi.org/10.1080/00207543.2016.1227101 | 도장 실패 뒤 AS/RS에 예비 차량을 두는 별도 물리 버퍼 모형 | 확률 모형이 결정론적 모형을 능가한다고 보고. 정확한 개선률 not found. 버퍼를 추가하지 않는 주 실험과 구별 |
| Wohlleber & Grunow(2024), A part-supply-oriented resequencing approach for automotive assembly, OR2024 발표 프로그램 p.19. https://or2024.de/wp-content/uploads/2024/08/OR2024-Scientific-Program.pdf ; TUM 연구자 페이지 https://www.ot.mgt.tum.de/en/scm/staff/external-doctoral-candidates/timur-wohlleber/ | 실제 차량 순서·부족 부품·부품 공급 로트 크기 데이터, 개별 대신 구간 단위 순서 변경 및 재작업 고려 | 직접적으로 가까운 연구 주제이나 확인한 자료는 발표 초록. 공장 정지시간 감소율, 비교군 상세 결과, 공개 원자료·코드 not found |

분모는 각 연구의 비교 해법에 대한 해당 목적값이다. 예를 들어 감소율=(비교 목적값−새 목적값)/비교 목적값×100%. 연구마다 overload 시간/위반의 정의 및 비교군이 다르므로 위 개선률을 평균하거나 TAKT 정지 장부에 곱하면 안 된다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg 각각에서 동일 조건으로 측정한 재삽입 전후 정지·OTIF·인바운드 총비용의 짝지은 공개 실측: not found.

### 3.2 재삽입 실패 및 과부하-대기 상충의 실제 수치

[사례: 공개 사전논문] Yilmazlar & Kurz(2023), https://arxiv.org/pdf/2307.11869 , 제5절 표 5. 90개 인스턴스, 30회 실행, 해법 시간 한도 600초, 확률 문제 표본수 100, 별도 시험용 시나리오 1,000개를 사용한다. 동적 재삽입을 위해 허용되는 추가 과부하 수준을 바꿔 세 해법을 비교한다. 다음은 표의 대표 행을 발췌한 수치이며, **정식 게재판 표의 세부 수치 동일 여부는 not found**. WO는 작업 과부하 목적값(논문의 시간단위), RE는 미재삽입 차량 대기일 제곱 기반 목적값(낮을수록 좋음)이다. RE를 차량 수, 평균 대기 시간 또는 실제 지각률로 읽으면 안 된다.

| 재삽입 WO 허용 수준(TU) | 단일 시나리오 WO / RE | 실패만 고려 FF WO / RE | 실패+재삽입 FFR WO / RE |
|---:|---:|---:|---:|
| 0 | 214.96 / 113.96 | 178.94 / 133.15 | 187.18 / 107.15 |
| 5 | 232.55 / 81.91 | 191.75 / 97.16 | 195.65 / 73.51 |
| 10 | 255.43 / 50.51 | 212.27 / 60.87 | 200.48 / 41.36 |
| 30 | 317.15 / 1.84 | 276.34 / 1.82 | 238.15 / 1.52 |

예를 들어 허용 수준 10에서 FFR의 WO 감소는 (255.43−200.48)/255.43≈21.51%이고, RE 감소는 (50.51−41.36)/50.51≈18.11%이다. 반대로 허용 수준 0에서는 FF의 WO 178.94가 FFR의 187.18보다 낮지만 RE는 더 나쁘다. 즉 재삽입을 고려하는 것이 모든 지표에서 항상 우월하지 않다. 허용 수준을 늘리면 RE는 내려가나 WO가 높아질 수 있다. 수치 원천: https://arxiv.org/pdf/2307.11869 .

논문 사전판 3.1절 및 6.1절은 보류 차량 누적 상한에 닿으면 정상 생산 대신 누적 차량만 처리하게 되는 산업 상황을 기술한다. 적절한 위치가 없을 때 재삽입 지연 또는 부하 희생이 발생한다. 이것이 무한 건너뛰기 정책의 반례다. 출처: https://arxiv.org/pdf/2307.11869 ; 게재판 https://doi.org/10.1080/00207543.2024.2343819 .

### 3.3 실패 유형과 TAKT에서의 검출

| 실패 유형 | 검출 및 반증 조건 | 근거 |
|---|---|---|
| 적합한 재삽입 슬롯 부족 | 누적 보류량·최장 대기·강제 복귀 정지 증가 | https://arxiv.org/pdf/2307.11869 |
| JIS 키트 및 물리 저장 불일치 | 확정 호출의 순서/시각 위반, 실제 접근 불가, 버퍼 초과 | https://doi.org/10.1109/ICCIE.2009.5223797 ; https://doi.org/10.1016/j.omega.2017.11.006 |
| 후속 차량이 고부하 차량 연속을 유발 | H/N 위반 및 작업 과부하 증가 | https://www.csplib.org/Problems/prob001/ ; https://doi.org/10.1016/j.ejor.2024.06.019 |
| 셋업 및 물류 소요가 절감한 정지를 초과 | 셋업틱, 추가 취급, 도크 대기 및 기존 총비용 비교 | https://doi.org/10.1016/j.omega.2017.11.006 |
| 다른 공장에 결품 이전 | 상류/다른 조립 공장의 정지·미완료·원래 납기 위반 증가 | 프로젝트 적용 가설; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md |
| 지평 말의 미완료 숨김 | 미완료 지각 누적, 새로 미완료된 원래 작지 ID, 잔량 증가 | 내부 장부 가설; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| 재작업으로 결품 우회 | all-BOM 시작 제약 위반(주 실험에서 금지) | https://or2024.de/wp-content/uploads/2024/08/OR2024-Scientific-Program.pdf ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |

### 3.4 동종 BOM 음성 대조 — 왜 효과가 없어야 하는가

[유도] 같은 공장·라인에서 모든 공개 대기 배치가 동일한 a_k를 필요로 하고 사용할 수 있는 자재 I_k가 같다고 하자. 그러면 모든 배치 b에 대해

$$
Ready_b(t)=\prod_k\mathbf1\{I_k(t)\ge a_k\}=Ready(t).
$$

따라서

$$
Ready_{\rm head}(t)=0\implies
\max_{b\in Window_W(t)}Ready_b(t)=0.
$$

이 때 W를 아무리 늘려도 막힌 순간에 다른 배치를 착수할 수 없다. 처리 시간·셋업·배치량·예약·품질·물리 접근도 동일하고, 실제로 같은 시점에 한 배치씩 시작하며, 같은 재고 소비를 본 물류 정책과 난수 사건이 동일하게 결합되어 있다면 귀납적으로 물리적 재고와 시작·정지 시계열이 동일하다. ID 순서를 바꾸면 납기 지표는 달라질 수 있으나 그것은 결품 회피가 아니다. 원래 맨 앞이 준비되면 반드시 원래 순서를 따르는 본 연구의 R 규칙에서는 동종 음성 대조가 동일 순서까지 재현해야 한다.

반대로 단위 BOM이 같더라도 큰 배치와 작은 배치의 필요량이 다르면 준비 여부가 달라질 수 있다. 예약 키트, 선행 공정, 설비 제약이나 물리적 접근이 다르면 역시 음성 대조 가정이 깨진다. 그 경우 효과가 있을 수 있지만 이종 배치/제약의 효과로 이름 붙인다. 실제 논문에서 동일 BOM·동일 필요량의 자동차 인바운드 29대 음성 대조를 실시한 공개 사례: not found. 위 증명은 프로젝트의 all-BOM 조건(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md)에서 직접 유도한 것이다.

### 3.5 손으로 재현할 수 있는 최소 예제 (실측 아님)

[유도] 단일 조립 라인, 배치 처리 1틱, 두 작지 모두 틱 0 공개, A의 원래 납기 3, B의 원래 납기 4. A는 a 한 개, B는 b 한 개가 필요하다. b는 틱 0 재고, a는 틱 2에 도착한다. 같은 틱 도착 후 착수, 시작 시 차감, 시작 후 1틱 뒤 닫힘으로 정의한다. 셋업·JIS 잠금 없음.

| 정책 | 틱 0 | 틱 1 | 틱 2 | 틱 3 | 정지틱 | 완료(A,B) | OTIF |
|---|---|---|---|---|---:|---|---:|
| Frozen A→B | 정지 | 정지 | A | B | 2 | (3,4) | 2/2 |
| W=2 재삽입 | B | 정지 | A | 수요 없음 | 1 | (3,1) | 2/2 |

두 경우 물량과 납기가 동일하고 지각은 0이다. 다른 물류 사건이 없고 holding은 비증가라면 정지비는 1틱만큼 감소한다. 이는 조건부 가능성의 증명이며 29대 실측이나 절감률 예측이 아니다.

동종 대조: A와 B 모두 a 한 개 필요, 틱 0 가용 a=0이면 틱 0에서 둘 다 시작 불가이다. a가 틱 2에 2개 도착하도록 동일한 동종 입력을 두 팔에 제공하면 고정열과 R 모두 틱 2,3 착수, 정지 2틱이다. 고객 ID와 납기는 유지한다.

결품 이전 반례: 위 B가 추가 공용 부품 c를 필요로 하고, 같은 공장의 더 긴급한 C도 c를 필요로 하며 현재 c가 1개라 하자. B를 먼저 시작하면 C가 막힐 수 있다. 다른 공장의 확정행 c를 빼앗는 경우에도 동일한 문제가 발생한다. 그러므로 후보 B의 Ready만으로 충분하지 않고 원래 예약, 새 미완료 주문 ID 및 네트워크 정지를 검사해야 한다. 두 반례는 프로젝트 착수 규칙에 기반한 구성 예이지 공개된 공장 데이터가 아니다. 근거 규칙: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

## 4. 공개 벤치마크·모형·코드

| 자료 | 확인된 공개 범위 | X023에서 사용 가능 / 한계 |
|---|---|---|
| CSPLib Problem 001: Car Sequencing, Barbara Smith 제안. https://www.csplib.org/Problems/prob001/ ; 데이터 https://www.csplib.org/Problems/prob001/data/ ; 결과 및 모형 링크는 문제 페이지 참조 | 차량 수, 옵션 수, 클래스 수, H/N 옵션 규칙, 클래스별 수량·옵션 이진 벡터; 10대·5옵션·6클래스 예제 및 정답 | 순서 검사, 배치/옵션 변화, 윈도 경계, 동종 퇴화 단위 테스트. 실제 트럭/재고/납기/실패 복구 데이터는 아님 |
| Renault ROADEF Challenge 2005. https://roadef.org/challenge/2005/en/sujet.php | 예시와 A/B/X 인스턴스, 문제 정의, 검사기 다운로드 링크. Renault가 대회 및 연구 목적 제공 | 실산업 규모 car sequencing, 조립 옵션/도장 제약 검사. 상업적 재배포 허용으로 간주하지 말 것. 결품·재삽입·차량 29대 데이터는 not found |
| Solnon 등(2008), The car sequencing problem: Overview of state-of-the-art methods and industrial case-study of the ROADEF’2005 challenge problem, EJOR, https://www.sciencedirect.com/science/article/pii/S0377221707004468 | Renault 문제의 모델 및 대회 평가 개요 | 산업 제약의 목적 구분, 해법 비교. 부품 결품 정지와 다른 문제 |
| MiniZinc 공식 벤치마크 저장소의 carseq.mzn, Nina Narodytska(2007) 파일 표기. https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn | 공개 제약모형 코드(문제 001 기반) | 옵션 창 제약 회귀시험. 자체 런타임 실행/라이선스 검토는 별도 |
| Brammer, Lutz & Neumann(2020), Data for: Solving the mixed model sequencing problem with reinforcement learning and metaheuristics, Mendeley Data v1. https://doi.org/10.17632/zkn62szg9k.1 ; https://data.mendeley.com/datasets/zkn62szg9k/1 | CC BY 4.0, 본 데이터 2,160 인스턴스: 작업시간·사이클 시간·스테이션 길이·수요 계획; 별도 수요 변동 및 추가 기계 자료 | 과부하 재현에 직접 유용. 원래 납기·부품 도착·차량 물류를 별도 합성해야 하며 합성값은 실측으로 보고하지 말 것 |
| Prandtstetter & Raidl(2008), EJOR 191(3), 1004–1022. https://www.sciencedirect.com/science/article/abs/pii/S0377221707004535 | ILP 및 하이브리드 VNS 모형과 벤치마크 결과 | 작은 문제의 정답 검증/큰 문제 비교. 저자 공식 구현 저장소 not found |
| Yilmazlar 등 두 공개 사전논문. https://arxiv.org/pdf/2306.12618 ; https://arxiv.org/pdf/2307.11869 | 확률 모형, 해법 알고리즘, 결과표 | 강건 순서 및 재삽입 설계 참조. 공식 실행 코드·전체 자동차 제조사 인스턴스 공개 다운로드 not found(재삽입 게재판은 저자에게 데이터 요청) |
| Hottenrott et al.(2021) 및 학위논문. https://doi.org/10.1016/j.ejor.2020.10.004 ; https://mediatum.ub.tum.de/doc/1580091/document.pdf | 알고리즘, 산업형 시뮬레이션, 적응형 ALNS | 확률적 H/N 위반 계산. OEM 원시 차종·실패·JIS 호출 자료와 공식 구현 공개 링크 not found |

권장 검증 순서: (i) 공개 CSPLib의 해를 H/N 검사기로 재검증, (ii) Renault 데이터 형식과 검사기에서 순서 해법 검증, (iii) Brammer 데이터에서 작업 과부하 계산 검증, (iv) TAKT 소규모 합성 결품과 동종 음성 대조, (v) 실제 29대 판의 paired run. 벤치마크 사양 페이지와 모형 파일은 확인했지만 아카이브 다운로드 후 실제 solver 실행 및 검사기 실행은 하지 않았다. 29대 자동차 물류와 원래 납기를 동시에 포함한 바로 실행 가능한 공개 벤치마크: not found.

## 5. 29대 재현 실험 — 기존 장부·법·외부 수요 보존

### 5.1 실험군과 입력 봉인

[제안] 첫 대상은 EU-LEIPZIG이다. 해당 판은 24,780틱, 29대. 0번 레버(기존 투어 후 복귀)와 현 배차 규칙을 봉인한다. 스코다·미카와·아산·스파턴은 이후 별도 판으로 재검증한다. 29대라는 수치는 프로젝트의 요청/기준이며 공개 논문 최적값이 아니다.

| 팔 | BOM 조건 | 정책 | 용도 |
|---|---|---|---|
| H-C | 실제 이종 주문 | 현재 엔진 생산 착수 규칙 그대로 | 제품 기준 |
| H-F | 동일 이종 주문 | 엄격 고정 원래 순서(공개 시점과 납기 유지) | 순서 막힘 기전 |
| H-R | 동일 이종 주문 | W=2,4,8 후보 중 사전 선택된 폭의 안전한 건너뛰기/재삽입 | 개선 검증 |
| N-F | 합성 동종 대조 | 고정 순서 | 음성 대조 |
| N-R | N-F와 완전히 동일한 동종 입력 | 동일 R 정책 | 결품 회피 효과 0 검증 |
| H-X(선택, 채택용 아님) | 동일 이종 주문 | 재삽입 상한을 뺀 단순 건너뛰기 | 무한 미루기 위험 반증용 |
| H-O(선택, 채택용 아님) | 동일 이종 주문 | 실현된 미래 자재를 미리 안다는 oracle | 정보 한계 상한; 실제 정책 아님 |

각 팔 29대, 같은 시작재고·기존 생산능력·동일 난수 원천·외부 주문 ID/공개/납기/수량·동일 공급사 외생 고장·법 제약·비용 단가·평가 종료·같은 실제 도착 및 사건 처리 규칙을 유지한다. 물류 배송 결과와 소비에 따른 보충은 내생적으로 달라질 수 있어 인위적으로 동일하게 강제하지 않는다. H-F와 H-C가 실제 동일하면 중복을 제거할 수 있으나 재현 로그로 먼저 입증한다.

동종 대조는 별도의 합성 입력 변경으로 명시한다. 이종 입력을 동일 BOM으로 만들 때 총 부품수요 벡터까지 일치할 수 있는지는 정수 수량과 실제 BOM에 따라 달라진다. 불가능하다면 H와 N의 절대 총비용을 비교하지 않는다. N-F/N-R 쌍 내부에서 동일 외부 주문 수량·공개·납기·초기 재고·입고·BOM을 사용하고 같은 배치 크기 및 처리시간을 보장한다. 이는 음성 대조의 기전만 검증하려는 의도적 대안이지 원래 고객 주문을 바꾸어 개선 효과를 주장하는 것이 아니다.

내부 기준과 계약: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; 대응 연구의 제한적 재삽입: https://doi.org/10.1080/00207543.2024.2343819 .

### 5.2 실제 정책 — 보수적 W 창

[제안] 라인이 빈 상태이고 공개 수요가 있는 사건에서만 실행한다. 정지 감소를 위해 원래 head가 준비되어 있는데 굳이 앞당기는 것은 금지한다(초기 실험). 준비되지 않은 head를 건너뛸 후보가 하나도 없으면 기준판과 같은 자재 정지다.

    choose(t, plant):
        queue = original_order_of_released_unstarted_batches(plant, t)
        if queue is empty: return NO_DEMAND
        if physical_line_is_busy_or_unavailable: return UNAVAILABLE
        if mandatory_deferred_order_exists:
            if ready_and_all_constraints_hold(mandatory_order):
                return START(mandatory_order)
            return WAIT_WITH_ORIGINAL_DEMAND_AND_EXPLICIT_REASON
        head = queue[0]
        if ready_and_all_constraints_hold(head):
            return START(head)
        if head not material_blocked:
            return ORIGINAL_ENGINE_ACTION
        candidates = first_W_released_batches(queue)
        filter actual material readiness, atomic reservation,
               setup and line feasibility, physical accessibility,
               all crossed JIS locks, cumulative skip/displacement caps,
               due-date feasibility and other plants' commitments
        if candidates is empty:
            return MATERIAL_STARVED
        b = earliest_original_priority_among_safe_candidates
        if no admissible reinsertion plan or protected inventory would be taken:
            return MATERIAL_STARVED
        record bypass for every crossed batch
        return START(b)

정책의 모든 보류 작지는 원래 수요에 포함되며 정지 비용 이벤트를 유지한다. R이 선택한 배치가 이미 시작 가능했다면 그 틱은 실제 생산으로 처리하고, R의 안전 제약 때문에 시작 가능한 뒤 배치를 거절했다면 원래 장부가 정하는 행동/정지 기록을 보존하면서 원인 태그를 별도로 추가한다. 새 정지 분류가 비용을 회피하는 수단이 되면 안 된다. 재삽입 직전에 실제 재고를 다시 확인한다. 예측이 불확실하면 후보의 앞당김을 줄이고 원래 순서로 되돌아간다. K_b, H_b^skip, B_p^max, 동결 범위의 실제 공장 값은 not found. 예비 안전 테스트에서 W=2, K=1 등 작은 수준부터 시작할 수 있으나 이들은 제안 실험 인자다.

복잡한 분기 선택을 시험하는 경우에만 같은 상태에서 기존 착수/보류와 후보 착수를 공통 미래 시나리오로 비교한다. 내부에 상태 저장/복원 및 결정 차이 갈래가 있다는 보고를 활용하되, 전역 결합 변화가 조기에 발산하면 국소 결과를 전체 효과로 간주하지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://doi.org/10.1080/00207543.2014.993046 ; https://doi.org/10.1016/j.omega.2017.11.006 .

### 5.3 장부 정의와 지평 말 감사

[내부 정의] T는 기존 종료 경계, t는 기존 유효 틱 집합. σ_pt는 기존 엔진이 자재 정지 비용을 청구하는 사건 표시, c_p^stop은 G/(공장·틱). C_i는 실제 닫힘 틱, q_i는 원래 주문 수량, c_i^late는 G/(수량·틱). 기존 장부:

$$
J_{\rm stop}=\sum_{p,t<T} c_p^{stop}\sigma_{pt},
$$
$$
J_{\rm late,closed}=\sum_{i:C_i\le T}c_i^{late}q_i[C_i-d_i]_+,
$$
$$
J_{\rm existing}=J_{\rm stop}+J_{\rm late,closed}
+J_{\rm truck}+J_{\rm inventory}+J_{\rm other}.
$$

truck과 other는 원래 엔진의 임금·연료·감가·마모·자본·통행료·숙박·화물 시간창 등 모든 기존 항이다. 실제 엔진에서 종료 틱 포함 여부가 다르면 두 팔에서 동일한 원래 경계를 사용한다. 단가 및 비용 계산을 고치지 않는다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md .

원래 기한 코호트 D_T={i: 원래 납기 d_i가 판 내부에 있음}를 봉인한다. 지평 내 닫힘 및 정시 조건의 분자는

$$
OTIF=\frac{\sum_{i\in D_T}\mathbf1(C_i\le d_i\ \wedge\ C_i\le T)}{|D_T|}.
$$

미완료 주문은 분모에서 빼지 않고 분자 0. 분모 0인 판은 NA로 별도 보고. 수량 가중 서비스율은 별도 진단값이지 이 OTIF를 대체하지 않는다.

[내부 가설과 유도] 닫힐 때만 지각을 청구한다면 종료 전에 지각한 미완료는 0으로 청구된다. 이를 악용하지 않기 위해 다음 진단을 함께 산출하되 기존 장부와 혼합하지 않는다.

$$
U_T=\sum_{i\in D_T}\mathbf1(C_i>T\ \text{or not closed}),
$$

$$
L_{\rm open,LB}(T)=\sum_{i:r_i\le T,\ i\ {\rm open\ at}\ T}
c_i^{late}q_i[T-d_i]_+.
$$

이는 기존 주문 전체 수량 기준 최종 지각 비용식에 대해 이미 경과한 지각의 하한이다(미래 완료 지각이나 잔여 수량 비용의 예측값이 아님). 원래 주문의 부분 완료가 있다면 잔여 수량도 독립 지표로 보존한다.

$$
J_{\rm diagnostic}=J_{\rm existing}+L_{\rm open,LB}(T).
$$

J_diagnostic은 별도 대안 장부로 명시하며 주 실험 채택은 기존 장부와 함께 두 지표 모두로 감사한다. 미완료의 전체 지각을 실제로 확인하려면 동일 외생 수요를 T에서 차단하거나 T 이후 같은 후속 수요를 제공하는 별도 drain 실험을 정의한다. 이는 평가 지평 변경이므로 기존 주 실험 결과에 섞지 않는다. 원래 장부 문제의 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md .

### 5.4 운송과 계약의 보존

[확립: 법령] EU Regulation (EC) No 561/2006 Art. 6–8의 일반 규칙: 일일 운전 9시간, 조건부 주 2회 10시간 연장, 주간 56시간, 연속 2주 90시간, 4.5시간 운전 후 45분 휴식, 일반 일일 휴식 11시간 및 별도 주간 휴식 규정. 원문 https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; 최신 안내 https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en .

[내부] 현재 판의 540/1080/90/1320틱은 각각 4.5시간/9시간/45분/11시간에 해당한다. 이 네 수만으로 실제 EU 전체 준수 여부가 입증되지 않으므로 기존 법 감사 코드·위반 종류·운행·휴식·도크 시간 규칙을 그대로 유지하고 실제 해당 규정의 전체 구현 여부를 별도 감사한다. 새 위반은 0이어야 한다. 지평 8.6일이므로 주간 경계와 시작 이전 운전 이력이 법 준수 검사에 영향을 줄 수 있다. 구현 완전성 not found. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en .

다른 국가 판에는 해당 지역의 기존 법 모델을 유지한다. 이 보고서에서는 일본·한국·미국의 법령 전체 구현을 검증하지 않았다. JIS 순서/시각 계약 또한 원래 약속 그대로 평가하고 변경 가능 범위를 자료 없이 확대하지 않는다.

### 5.5 계측과 시드 짝

[제안] 기존 해시와 행위에 영향을 주지 않는 외부 trace에 다음 필드를 남긴다.

| 계측 단위 | 필수 필드 |
|---|---|
| 원래 작지 | order_id, plant, released_tick, due_tick, quantity, BOM 버전, 원래 순위, 완료 틱/미완료, 잔량 |
| 배치 | batch_id, order_id, start/end, 요구 벡터, 실제 차감, 셋업, 이전 제품, line_id |
| 정지틱/구간 | 수요 있음 여부, 라인 가능, head ID, 부족 품목과 수량, 후보 Ready 수, 기존 정지 비용 발생, 거절 원인 |
| 재삽입 | 처음 건너뛴 틱, 누적 추월 수, 원래/실행 위치, 복구 준비 시점, 삽입 시각, 보류량, 만료 또는 강제 대기 |
| JIS | 확정 호출 ID, 원래 납품 순서/창, 잠금, 실제 입고/키트 접근, 위반 및 승인 여부 |
| 물류 | 공장별 품목 입출고, 운송 ID, 도착과 상하차 시간, 도크 대기, 합법 운행/휴식, 기존 배차·보충 결정 |
| 비용 | 기존 장부 모든 항, 정시 코호트 ID, 미완료 지각 하한, 기존 법 감사 결과 |

현재 로트 ID가 없으므로 수량 배분은 귀속 회계이지 실제 로트 추적이 아님을 기록한다. 원래 엔진과 계측 켠 W=1에서 동작/물리 해시를 먼저 일치시킨다. 프로젝트 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md .

공통난수(CRN)는 난수 번호만 동일하게 설정한다고 자동으로 보장되는 것이 아니다. 재순서화가 사건 소비 순서를 바꾸므로 외부 주문, 공급사/차량/공정별 외생 충격을 가능하면 안정적 개체·사건 키 또는 별도 스트림에 결합한다. 내생 경로는 바뀌도록 두고 실제 외생 입력이 같은지 해시를 감사한다. Glasserman & Yao(1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers . CRN의 기본 분산식:

$$
Var(Y_R-Y_F)=Var(Y_R)+Var(Y_F)-2Cov(Y_R,Y_F).
$$

각 시드 s에서 같은 팔의 차이를 δ_s=Y_R,s−Y_F,s로 정의한다. 독립 시드 짝 n에 대해

$$
\bar\delta=\frac1n\sum_s\delta_s,\quad
s_\delta^2=\frac1{n-1}\sum_s(\delta_s-\bar\delta)^2,
$$

$$
CI_{95\%}=\bar\delta\pm t_{n-1,0.975}s_\delta/\sqrt n.
$$

분포가 치우치면 사전 등록한 seed-pair bootstrap으로 보완한다(개별 팔을 따로 섞지 않는다). 상대 비용은 각 시드의 100(J_R−J_F)/J_F 및 기준 대비 총합/평균 비율을 구분하고 기존 계약의 방식을 따른다. OTIF 차이는 percentage points이다.

시드 수는 15짝을 초기 기전/잡음 추정용으로 제안한다. 원하는 절대 신뢰구간 반폭 h에 대한 계획식 n≈(1.96 s_δ/h)^2는 초기 분산을 사용한 근사이며 실제 효과나 표본수를 보장하지 않는다. 제품 채택에 필요한 표본은 초기 실험을 본 후 선택한 정책과 분리된 확인 시드에서 사전 등록한다. 이전 복귀 실험의 51–66짝 논의는 해당 레버의 분산에 의한 것이므로 X023에 그대로 이식하지 않는다. 내부 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

### 5.6 비교 지표 및 반증 계약

같은 시드에서 아래 값들을 H-R−H-F 및 H-R−H-C로 각각 보고한다. N-R−N-F는 기전의 음성 대조다. 기존 판정 계약 v2의 정확한 허용 상대비용 및 OTIF 마진 숫자는 확인한 문서에 명시되지 않아 not found; 운영 계약을 새 숫자로 대체하지 않는다. 내부 판정 근거: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md .

| 판정 항목 | 측정 / 반증 |
|---|---|
| 1차: 네트워크 정지 | Σ_p S_p 감소의 짝 신뢰구간. 목표 공장 정지가 줄어도 전 공장 합계가 감소하지 않으면 가설 지지 안 됨 |
| 다른 공장 | 공장별 S_p·원래 납기 내 미완료·새 막힘 ID. 다른 공장 악화/새 막힘이 생기면 강한 무이전 계약 실패 |
| 원래 고객 약속 | 원래 D_T의 OTIF; 원래 정시에 맞춘 고객을 새로 놓친 ID 집합, 최대 지각, JIS 위반. 원래 납기를 재작성하지 않음 |
| 동일 총비용 | 기존 전체 J의 차이 및 신뢰구간. 엄격 동등/비증가 검증에서는 ΔJ의 상측 한계≤0을 요구. 기존 계약이 다른 비열등 마진을 가진 경우 그대로 별도 판정 |
| 종료 미완료 | U_T, 잔여 수량, L_open,LB, J_diagnostic, 가장 오래된 보류, 새 미완료 ID. 기존 J가 낮아도 미완료로 전가되면 실패 |
| 변위·재삽입 | 실제 추월 횟수 상한, 최초 보류부터 완료까지 시간, 마감 내 재삽입, 지평 내 미재삽입 수, 모든 원래 공개 수요 ID의 상태 일치 |
| 과부하·셋업 | 기존 물리/작업 규칙 위반 0, 과부하 진단과 셋업틱, 신규 보조 작업자/버퍼 없음 |
| 법/운송 | 기존 감사 위반 0 및 새 위반 0, 차량 29대, 배송·도크·대기·재고·트럭 직접비 보고 |
| 동종 음성 대조 | Ready 기회 0, 물리 시작·정지 동일. 차이가 발생하면 배치량/예약/ETA/난수/정지 분류 등 가정 및 구현을 점검. 납기만 바뀌면 별도 효과 |

정지·비용은 동시에 판정한다. 동일 비용이라는 말은 점추정이 우연히 같다는 뜻이 아니다. 비용 예산 B를 사전 고정하고 J≤B를 만족하는 후보들 중 정지·서비스를 비교하는 방법도 가능하다. 그러나 이 경우에도 사후에 유리한 팔만 뽑는 일이 없도록 tuning과 확인 시드를 분리한다.

**기각/보류 규칙:** (a) 개선이 무제한 건너뛰기 H-X에서만 나오는 경우 기각, (b) 다른 공장으로 결품이 이전되는 경우 강한 가설 기각, (c) 원래 납기·JIS·법 위반을 늘리거나 새 주문이 막힌 경우 채택 실패, (d) 총비용 동일 또는 비증가 조건을 만족하는 정책에서 정지 개선이 없으면 채택하지 않음, (e) 비용/정지 방향의 신뢰구간이 불분명하면 보류, (f) 동종 대조에 설명할 수 없는 물리적 개선이 있으면 모델 검증 실패. 단 통계 검정의 비유의성이 정확한 무효과를 입증하는 것은 아니다. 이 판정안은 이 프로젝트 요구를 엄격화한 제안이며 실제 기존 v2 계약의 대체가 아니다. 근거: 프로젝트 계약 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; CRN https://doi.org/10.1287/mnsc.38.6.884 ; 재삽입 목적 상충 https://arxiv.org/pdf/2307.11869 .

### 5.7 29대 결과표 — 실제 실행 여부의 명시

| 비교 | 실측 시드 수 | 정지틱 차이 | OTIF 차이 | 총비용 차이 | 다른 공장 무악화 / 법 | 판정 |
|---|---:|---|---|---|---|---|
| H-F vs H-R, 29대 | 0 | not found | not found | not found | not found | 미실행 |
| H-C vs H-R, 29대 | 0 | not found | not found | not found | not found | 미실행 |
| N-F vs N-R, 29대 | 0 | not found | not found | not found | not found | 미실행; 동종 가정 아래 정지 동일이라는 이론적 예측만 있음 |

이번 작업은 일반 채팅 웹 연구 및 설계이다. 실제 시뮬레이터 실행 환경·봉인된 29대 기준판 설정·동종/이종 원시 작지·시드별 사건 로그를 모두 확보하지 못했다. GitHub의 내부 요약 문서는 읽었으나 해당 엔진의 정확한 실행 버전과 원시 데이터는 직접 검증하지 않았다. 숫자를 추정하거나 복귀 정책의 기존 실험 수치를 X023 실험 결과로 전용하지 않는다.

## 6. 결론, 채택 범위, 남은 증거

- 확립: 실패 위험 및 복구 기회를 순서 계획에 반영할 수 있으며 일부 산업형 연구에서는 작업 과부하 목적값을 개선했다. https://doi.org/10.1016/j.ejor.2020.10.004 ; https://doi.org/10.1016/j.ejor.2024.06.019 ; https://doi.org/10.1080/00207543.2024.2343819 .
- 조건부로 확립: 동일한 배치 자재 필요량·자재 가용성인 경우 단순 순서 변경은 결품으로 막힌 현재 순간을 해소할 수 없다(3.4절의 직접 유도; 내부 all-BOM 조건 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md).
- 산업 관행: JIS 순서의 안정성, 보류 차량의 재삽입 필요, 물리 버퍼와 순서 복원 능력은 제약이다. 실제 특정 공장의 허용 재순서화 크기·셋업·JIS 수정창은 not found. https://doi.org/10.1109/ICCIE.2009.5223797 ; https://doi.org/10.1016/j.omega.2017.11.006 ; https://arxiv.org/pdf/2307.11869 .
- 미확립: 원래 고객 납기를 유지하면서 다른 공장 결품을 이전하지 않고 29대 총비용에서 얻을 실제 효과는 not found. 문헌의 20%, 72%, 80%를 적용하지 않는다.
- 의사결정: 우선 계측에서 “맨 앞 배치 결품, 같은 틱 뒤 배치 준비”의 횟수와 절감 가능한 정지틱의 후보를 센다. 이 빈도가 0이면 제한 재순서화의 직접 효과도 0이며, 이종성/동시 도착/상류 보충을 먼저 다룬다. 빈도가 양수이면 W=2의 안전한 실험부터 수행한다. 무한 건너뛰기, 미완료 장부 회피, 가짜 완성, 새로운 버퍼·트럭으로 인한 개선은 채택하지 않는다.

### 6.1 접근 한계 및 독립 검증 목록

| 요청 증거 | 확인 상태 |
|---|---|
| 지정 3편의 서지·보고 개선률 | 확인(출판사 메타데이터/초록 및 기관·저자 자료) |
| 상세 모형·재삽입 상충 수치 | 저자 공개 사전논문 2편에서 본문 확인, 일부 표/식은 PDF 화면 요청이 실패하여 추출 텍스트로 대조. 정식 판본의 표 전체 일치 여부 not found |
| 실제 유럽 OEM 강건 순서 실험 설계 | TUM 기관 기록과 Hottenrott 학위논문 제4장에서 확인 |
| 특정 OEM의 납기 수정·JIS 잠금·부품 준비 실제 운영 수치 | not found |
| 공개 car-sequencing 및 MMS 인스턴스/제약 코드 | 공개 사양/다운로드 페이지/모형 코드 확인, 실제 solver 실행은 미수행 |
| 지정 논문의 원시 자동차 인스턴스와 공식 실행 코드 | not found |
| 29대 H-F/H-R 및 N-F/N-R의 실험 결과 | not found / 미실행 |
| 동일 비용·다른 공장 무악화·원래 고객 약속의 동시 달성 | not found / 확인 실험 필요 |

## 7. 우리 경우의 권고 → 근거 URL

| 권고 | 지지 근거 URL |
|---|---|
| 실제 Current와 Frozen을 분리하고 29대·원래 장부·수요를 봉인 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-backward-graph-20261127.md ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md |
| 맨 앞 결품일 때만 공개·준비된 이종 배치로 제한적 W 탐색 | https://doi.org/10.1080/00207543.2014.993046 ; https://doi.org/10.1016/j.omega.2017.11.006 |
| 누적 변위·보류량·최종 재삽입 가능 시점에 상한; 원래 납기 보존 | https://doi.org/10.1080/00207543.2024.2343819 ; https://arxiv.org/pdf/2307.11869 |
| JIS 확정 순서·실제 키트 접근·보충과 도크 제약 확인; 버퍼 추가는 독립 팔 | https://doi.org/10.1109/ICCIE.2009.5223797 ; https://doi.org/10.1016/j.omega.2017.11.006 ; https://or2024.de/wp-content/uploads/2024/08/OR2024-Scientific-Program.pdf |
| 모델별 과부하/옵션 제약 별도 검증 | https://doi.org/10.1016/j.ejor.2020.10.004 ; https://doi.org/10.1016/j.ejor.2024.06.019 ; https://www.csplib.org/Problems/prob001/ |
| 동종 필요량 음성 대조 및 외부 수요·BOM 수량 보존 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/00-PROJECT-BRIEF.md ; 3.4절 직접 유도 |
| 공개 검증 데이터로 H/N·과부하 해법 검증 | https://roadef.org/challenge/2005/en/sujet.php ; https://github.com/MiniZinc/minizinc-benchmarks/blob/master/carseq/carseq.mzn ; https://data.mendeley.com/datasets/zkn62szg9k/1 |
| 같은 시드의 외생 사건 결합 및 짝 차이 구간, 미완료와 다른 공장까지 감사 | https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/logistics-next-checklist-20261128.md |
| 운송 법규 변경 금지, 기존 장부 비용과 서비스 판정 유지 | https://eur-lex.europa.eu/eli/reg/2006/561/oj?locale=en ; https://transport.ec.europa.eu/transport-modes/road/social-provisions/driving-time-and-rest-periods_en ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/context/files/leipzig-return-choice-result-20261128.md |
