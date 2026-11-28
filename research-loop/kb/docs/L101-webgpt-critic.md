---
id: L101-webgpt-critic
question_id: L101
domain: dispatch-loading
source: webgpt-critic
title: 부분 하차 뒤 축중이 바뀌는 적재 계획
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 축중·총중량·치수 및 적재 레버
---
# L101 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 하차 정차점별 축중 타당성: 정역학이 맞아도 판정이 틀리는 조건

조사일: 2026-11-29. 관점: 반대 증거, 실패 사례, 무효 결과, 과도한 일반화 및 검증의 공백.

## 0. 판정 요약 및 기존 조사와의 차이

선행 문서 [L101 일반 조사](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L101/webgpt.md)를 master에서 직접 읽었다. 그 문서는 정적 모멘트 평형, CTU Code, 축군/축 구분, 공개 WIM 자료의 한계, 부분 하역 전후의 직접 검증자료 부족을 정리한다. 이 보고서는 그 결론을 반복하기보다 **그 식을 구현한 뒤에도 어떤 경우에 출발 허가가 잘못되는가**에 집중한다.

- **확립된 결과:** 고정된 두 지지점 사이에 놓인 고정 화물만 제거하면, 그 화물이 두 지지점에 주던 비음수 반력도 감소한다. 따라서 “하차하면 축중이 증가한다”는 보편 명제는 거짓이다. 지지점 밖의 오버행, 재배치, 연동된 다른 지지부의 반력, 서스펜션 상태 변경 등을 고려해야 한다. 아래 §2의 평형식에서 직접 유도된다. 관련 정역학 모델: Krebs & Ehmke (2021), https://doi.org/10.1016/j.ejtl.2021.100043 .
- **계산 반례:** 출발 시 축중이 모두 허용 범위였던 적재 배치가 중간 하역 뒤 전축 과부하를 일으키는 공개 계산 사례가 있다. 이것은 배차 모델에 대한 반증이지 실측 모델 검증은 아니다. https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf .
- **실차 반대 증거:** 차량이 더 가벼워져도 동적 안전성이 개선된다고 단정할 수 없다. Ervin 등 (1983)의 실제 부분 하역 제동시험, Chuang (2018)의 구동축군 분담 변화, Cebon & Winkler (1991)의 정적 계량 오차가 각각 다른 한계를 드러낸다. https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/57db4e4e-8822-403b-bb0d-b61c645f175c/content ; https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf ; https://onlinepubs.trb.org/onlinepubs/shrp/shrp-91-518.pdf .
- **공개 직접 검증:** 기존 조사에는 없던 부분 하역 실차 시험 자체를 찾았다. 그러나 같은 세미트레일러의 모든 개별 축에 대해 하역 전후 계량 원값, 제거 화물의 독립 측정된 질량·위치, 차량 지지기하, 계량 조건을 모두 만족하는 공개 재현 자료는 이번 조사에서도 **not found**이다. 1983년 자료는 부분 하역 시험의 존재를 확증하지만, 추출된 축군 표의 불일치 때문에 수치 채택을 보류한다.
- **실행 권고:** TAKT는 출발 판정 상태를 축군까지 계산하는 단계와 개별 축의 분담을 보장하는 단계로 나누고, 불명확하면 PASS를 주지 않는다. 다만 기하와 단조성 조건을 입증할 수 있는 제한적 경우에는 중간 상한 재검사 생략 또는 O(1) 상태 갱신이 가능하다. 경제성·정시율 실험과 물리 검증은 분리한다.

근거 분류: **[확립]** 수학적 결과·직접 확인된 규정/측정, **[관측]** 특정 조건의 실차 결과, **[계산]** 연구자의 모형/수치 실험, **[실무]** 기관 지침, **[미확정]** 일반화·전이·원자료 불충분, **[제안]** 우리 시스템의 설계·시험 계약. 서로 바꾸어 쓰지 않는다.

가정: 대상은 지역 자동차 부품 운송의 고정 팔레트/랙, 주로 수평 노면의 정차 후 출발 상태이며 tractor, trailer, freight는 별도 객체이다. 동적 제동·전복 및 비정상 지지 상태를 정적 축중의 검증 범위와 동일시하지 않는다. 수치 예제의 임의 치수와 한도는 실제 차량 또는 법정 한도가 아니다. 프로젝트 내부의 판 구조와 실제 차량별 치수·계량 원장은 별도로 확인하지 않았으므로 본 보고서로 코드 동작을 증명하지 않는다.

## 1. 실패가 발생하는 판정 단위와 정보 경계 (a)

### 1.1 출발 전에 알 수 있는 것과 실제로 관측해야 하는 것

[제안] 기본 평가 단위는 (차량조합 ID, 운행 ID, 정차점 방문 ID, 출발 이벤트 ID, 축 또는 축군 ID). 동일 차량이 같은 공장을 재방문해도 다른 관측이다. 법규는 다음 주행 구간의 버전/관할/허가를 사용한다. 예측에 사용 가능한 정보는 판정 시점까지 확정된 적재 위치, 질량, 차량·트레일러 결합 및 조정 상태이다. 실제 이후 계량 결과나 이후 하차 위치를 소급 입력하면 미래정보 누출이다.

| 관측/입력 | 빠졌을 때 잘못되는 판정 | 처리 |
|---|---|---|
| 실제 제거·추가·재배치된 화물 ID 및 질량 [kg] | 주문 수량만 줄었을 뿐 실제 위치 변화 모름 | 계획 상태와 실행 상태를 분리 |
| 화물 CoM의 차량 국소 좌표 [m] 및 오차 범위 | 잔여 중량은 맞지만 모멘트가 틀림 | 모멘트 구간 또는 UNKNOWN |
| 트랙터 자체 축중, 트레일러 자체 킹핀 및 축군 질량 [kg] | 트레일러 전체 질량을 트랙터에 중복 귀속 | tare 성분 별도 저장 |
| 실제 fifth-wheel, 슬라이딩 bogie, lift axle, suspension 상태 | 동일 화물에 서로 다른 지지 조건 적용 | 구성 버전과 상태 갱신 |
| 계량기 ID, 교정, 평탄도, 정지 절차, 측정 시점 | 측정오차를 모델오차로 착각 | 측정 레코드와 예측 레코드 별도 보존 |
| 하역 접근·지게차·재고정·서비스 시간 | 물리적으로 가능한 재배치가 실제 정차 시간에는 불가능 | 시간/시설 제약을 별도 검사 |

근거: [실무] DVSA의 적재 지침은 경로 중 제거/픽업이 개별 축 및 고정 상태에 미치는 영향을 별도로 검토하도록 요구한다. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics . [관측] HSE RR1088은 하차 순서만 따르는 적재 계획, 화물 제거 후 빈틈과 고정 상실, 책임 전달 문제가 관측되었음을 보고한다. https://thecpi.org.uk/library/PDF/Public/health-safety/transport/03%20Health%20and%20Safety%20Laboratory%20Research%20Report%201088%20-%20Multi%20drop%20loads.pdf .

### 1.2 과부하만 없으면 운행 가능하다는 또 다른 오류

[확립: 적용 규정의 예] EU Directive 96/53/EC의 2019-08-14 통합본 Annex I §4.1은 국제운송에서 구동축(들)이 부담하는 질량의 합이 적재된 전체 차량/조합 질량의 25% 이상일 것을 요구한다. 이는 해당 규정 적용 조건의 예이지 전 세계 모든 차량의 공통 최소치가 아니다. https://eur-lex.europa.eu/eli/dir/1996/53/2019-08-14/eng .

$$\frac{\sum_{a\in D}m_a}{M}\ge 0.25.$$

여기서 D는 구동축 집합, m_a는 축 질량 [kg], M은 차량 조합 총질량 [kg]이다. m_a가 각각 상한 미만이라고 해도 이 비율은 미달할 수 있다. 각 판의 법규 적용일·운행 유형·예외는 별도 검토해야 한다.

[확립: 다른 관할의 반례] FHWA의 Federal Bridge Formula Weights 안내서는 총중량과 단축 및 tandem 한도에 합격한 조합도 연속 축의 부분 집합 한도에서 실패할 수 있음을 수치 예제로 설명한다. 미국 Interstate의 일반 규칙에 관한 설명이며 예외/허가는 법령 우선이다. https://ops.fhwa.dot.gov/freight/publications/brdg_frm_wghts/ ; https://ops.fhwa.dot.gov/Freight/publications/brdg_frm_wghts/index.htm .

$$W_{\max}=500\left(\frac{LN}{N-1}+12N+36\right).$$

W_max는 연속 N개 축의 허용 합계 [lb, 규정의 500 lb 단위 적용], L은 최외곽 축간거리 [ft], N≥2는 해당 집합의 축 개수다. FHWA 예에서 80,000 lb 조합의 개별 축중은 12,000 및 네 개의 17,000 lb이고, 전체와 1–3축 검사는 통과하지만 2–5축 간격 35 ft의 합 68,000 lb가 표 한도 65,500 lb를 초과한다. 따라서 미국 판은 단순 steer/drive/trailer 3개 값만 가지고 일부 연속 축군 법규를 인증할 수 없다. 위 두 규정은 기준일 스냅샷의 구조적 반례이며 2026년 모든 지역별 시행 법령·특례를 전수 조사한 결과가 아니다.

[제안] 물리, 법규, 적재 접근성·고정, 서비스 시간 판정은 서로 다른 이유 코드로 저장한다. 어느 하나가 UNKNOWN이면 실차 승인용의 최종 PASS가 아니다.

## 2. 반력 계산의 성립 조건과 반증 (b)

### 2.1 무게가 줄어도 반력이 늘어나는 정확한 조건

[확립/유도] 수평 정지 강체에서 두 지지점 A, B의 종방향 거리 L>0 [m], 화물 i의 질량 m_i≥0 [kg], 좌표 x_i [m]를 A 기준으로 둔다. 힘을 g [m/s²]로 나눈 질량 등가량 q_A, q_B [kg]를 쓰면, 각 화물의 기여는

$$q_{A,i}=m_i(1-x_i/L),\qquad q_{B,i}=m_i x_i/L.$$

자체 질량에 따른 반력 q_A0, q_B0를 별도로 더한다. 화물 i만 제거한 뒤 다른 위치, 지지, 자체 질량이 변하지 않는다면

$$\Delta q_A=-m_i(1-x_i/L),\qquad \Delta q_B=-m_i x_i/L.$$

따라서 다음 표는 수학적으로 확정된다. 출처인 정적 모델의 식에 대한 본 보고서의 직접 유도: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf .

| 제거 대상 CoM 위치 | A 반력 변화 | B 반력 변화 |
|---|---|---|
| 0≤x_i≤L | 감소 또는 불변 | 감소 또는 불변 |
| x_i>L | 증가 | 감소 |
| x_i<0 | 감소 | 증가 |

중요한 반대 조건: 모든 제거 대상의 기여가 비음수이고, 다른 화물이 이동하지 않으며, 지지 상태 및 한도가 고정되고, 오직 상한만 비교한다면 출발 때의 합격이 이후 상한 합격을 함의한다. 이 경우에 한해 매 정차점 전수 재검사는 수학적으로 중복일 수 있다. 단, 후술하는 최소 구동축 비율, 축별 분담, 도로 한도 변경, 픽업 및 실제 적재 접근성에는 이 결론이 성립하지 않는다.

### 2.2 세미트레일러와 트랙터의 반력 귀속 및 부호

[확립/유도] 킹핀을 원점으로 하는 트레일러 좌표에서 L_T는 킹핀–트레일러 축군 합력 위치 [m], E_T는 트레일러 자체 질량 [kg], X_T는 자체 질량중심 [m]이다. 축군 지지 질량 A와 킹핀 전달 질량 K [kg]는

$$A=\frac{E_TX_T+\sum_i m_ix_i}{L_T},\quad K=E_T+\sum_i m_i-A.$$

트랙터 조향축 원점 기준 구동축군 거리 L_R, fifth-wheel 위치 F, 자체 CoM X_R [m], 자체 질량 E_R [kg]라 하면

$$D=\frac{E_RX_R+KF}{L_R},\quad S=E_R+K-D.$$

D, S는 구동축군, 조향축의 질량 등가량 [kg]. 조합 총질량 보존식은 S+D+A=E_R+E_T+Σm_i. K는 내부 전달력의 질량 등가이므로 조합 총질량에 다시 합산하지 않는다.

화물만의 한계 기여 벡터를 직접 전개하면

$$\mathbf b_i=m_i\begin{bmatrix}(1-F/L_R)(1-x_i/L_T)\\(F/L_R)(1-x_i/L_T)\\x_i/L_T\end{bmatrix},\qquad \Delta\mathbf q=-\mathbf b_i.$$

벡터 성분 순서 S,D,A. 트레일러 자체와 트랙터 자체의 기여는 동일 식의 별도 항으로 저장한다. 지지기하 고정 가정하에서 제거 전후 변화는 선형이다. 물리적 총반력이 음수가 아닌 상태라도, 화물 하나의 **한계 기여**는 음수일 수 있다. 음수 기여를 0으로 clamp 하면 질량·모멘트가 동시에 깨질 수 있다. 음수의 실제 접지 반력이나 킹핀 인장 상태는 지원 모델/결합 장치의 허용 범위에 따라 별도 판정해야 한다.

참조: Krebs & Ehmke (2021), EURO Journal on Transportation and Logistics 10, 100043, 정역학 기반 트럭 및 트레일러 식: https://doi.org/10.1016/j.ejtl.2021.100043 ; Pollaris, Braekers, Caris, Janssens & Limbourg (2016), EURO Journal on Transportation and Logistics 5, 231–255, 결합부와 트레일러 축군의 적재 제약: https://doi.org/10.1007/s13676-014-0064-2 .

[제안] 이동하는 물건은 제거 후 같은 질량의 신규 위치에 추가하는 방식으로 갱신한다. 재배치된 물건 j의 모멘트 차는 m_j(x'_j-x_j) [kg·m]이며 트레일러 축군에 ΔA=m_j(x'_j-x_j)/L_T가 반영된다. 화물 제거/추가, 위치 이동, 결합부 이동을 서로 다른 이벤트로 기록한다. 지지기하가 바뀌면 예전 기여 벡터 전체를 무효화해야 한다.

### 2.3 축군 합력을 맞추고 개별 축을 틀리는 정역학적 비식별성

[확립/유도] 두 지지점 모형은 합력을 제공할 뿐, 다축 서스펜션에는 별도 자유도가 있다. 예를 들어 세 축의 수직반력 q_1,q_2,q_3에 대해 강체의 수직력 및 종방향 모멘트만 있으면 두 식으로 세 미지수를 결정할 수 없다. 균등 분담은 추가 가정이다. 축군 G에서 개별 축 질량을

$$q_k=\alpha_k Q_G,\quad \sum_{k\in G}\alpha_k=1,\quad \alpha_k\ge0$$

로 쓰더라도 α_k가 축별 위치·서스펜션·제어·하중 상태에 따라 달라지면 유효 지지점도

$$x_{\rm eff}=\sum_{k\in G}\alpha_k x_k$$

로 변한다. 따라서 고정 bogie 중심 가정 자체가 틀릴 수 있다. Q_G는 그룹 전체 질량 [kg], α는 무차원, x_k는 지지축 위치 [m]. 가능한 한 단순한 준정적 확장으로 각 축의 유효 수직 강성 k_k [N/m], 차체 처짐 z [m], pitch θ [rad], 지면 높이 h_k [m], 초기 압축 δ_k0 [m]를 두고

$$R_k=\max(0,k_k(z+\theta x_k-h_k+\delta_{k0}))$$

와 전체 힘·모멘트 평형을 연립하는 방식을 고려할 수 있다. 이 식은 본 보고서의 **선형화 가설**로 독립 서스펜션을 가정한다. 기계식 equalizer, 공압 제어, 마찰·히스테리시스, 좌우 roll 또는 lift 제어를 재현한다는 근거는 없으며, 범용 k_k 및 α_k 값은 **not found**이다. 차종별 측정 없이는 정확도 주장 불가.

실제 측정에서의 반례: Chuang (2018), NRC/Transport Canada, AST-GV-TR-0063, Table 3 및 §4.1, https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf . Cebon & Winkler (1991), SHRP-ID/UFR-91-518, §3, https://onlinepubs.trb.org/onlinepubs/shrp/shrp-91-518.pdf .

### 2.4 해를 빠르게 구하는 것과 적재 가능성을 증명하는 것의 차이

[실무·관측] HSE RR1088 (2017)은 적재 순서가 배송 순서를 따른다고 해서 잔여 화물이 고정되거나 하차 작업이 안전해지는 것은 아니라고 보고한다. 화물 사이 공간 및 재고정 능력을 무시한 경로는 축중 합격과 별개로 실패할 수 있다. https://thecpi.org.uk/library/PDF/Public/health-safety/transport/03%20Health%20and%20Safety%20Laboratory%20Research%20Report%201088%20-%20Multi%20drop%20loads.pdf .

[제안] 출발 이벤트에서만 법규상 주행 반력을 평가하되, 하역 도중 지게차 하중·아웃리거/랜딩기어·트레일러 분리 상태는 별도 도크 안전 제약으로 구분한다. 역순 적재 알고리즘의 모든 중간 prefix가 실제 운행 상태라는 가정은 LIFO 배송 순서 및 도중 픽업 없는 경우에만 성립한다. 실제 운행하지 않는 작업 중간 상태의 도로 상한 때문에 유효 계획을 배제하거나, 반대로 도크 지지 실패를 놓치면 안 된다. 정적 식을 3D 고정/전복의 전부로 사용하는 것은 부적절하다.

## 3. 공개된 실패 사례와 전이 범위 (c)

### 3.1 단순 차량의 전축 과부하: 출발 합격이 거짓 안전감을 주는 실제 문헌 반례

[계산] Krebs & Ehmke (2021), *Axle Weights in combined Vehicle Routing and Container Loading Problems*, EURO Journal on Transportation and Logistics 10, 100043, §4.3 및 Fig. 5–7, Table 1–2. DOI https://doi.org/10.1016/j.ejtl.2021.100043 ; 공개 본문 https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf .

논문의 IVECO ML150E28FP 예는 wheelbase 4.455 m, 허용 payload 10,100 kg을 두고 4,100/3,000/1,000/2,000 kg의 화물을 배치한다. Table 1의 계산된 화물 기여 힘 및 Table 2의 개선 배치에 대해, 힘 N을 그대로 사용하여 비교하면 다음과 같다. 원문 표의 수치에서 가져온 것이며 정차점 계량값이 아니다. 전축 비교값 51,993 N, 후축 104,967 N이다. 자체 중량이 별도로 합산된 실차 총 축중으로 오인하지 말 것(두 축의 합은 각 시점의 남은 화물 중력과 일치한다).

| 배송 후 상태 | 잔량 kg | 초기 배치 전축 N | 초기 배치 후축 N | 개선 배치 전축 N | 개선 배치 후축 N |
|---|---:|---:|---:|---:|---:|
| 출발 | 10,100 | 49,844 | 49,237 | 43,238 | 55,843 |
| 1번 하차 | 8,100 | 54,886 | 24,575 | 48,280 | 31,181 |
| 2번 하차 | 7,100 | 52,453 | 17,198 | 45,847 | 23,804 |
| 3번 하차 | 4,100 | 30,290 | 9,931 | 30,290 | 9,931 |

본 보고서의 계산: 첫 하차에서 전축 +5,042 N, 한도 초과 2,893 N(한도 대비 5.56%), 두 번째 하차에서는 460 N(0.88%) 초과. 세 하차 후 상태만 분모로 하면 초기 배치는 전축 2/3, 모든 축-정차 관측 2/6=33.33% 과부하; 개선 배치는 0/6. 완전 적재 상태도 포함한다면 초기 배치 2/8=25%이며 분모가 바뀐다. 이는 문헌 수치의 재산출로 현장 유병률이 아니다.

왜 이런 일이 가능한가: 최초 하역 대상의 종방향 위치가 후축보다 뒤에 있어 전축에 음수 기여를 하던 화물이 제거되기 때문이다. 이 예에서 반대 배치도 존재하므로 과부하를 피하기 위해 반드시 주문을 줄이거나 트럭을 추가해야 한다는 결론도 거짓이다. 단, 재배치 접근성과 시간은 별개 조건이다.

### 3.2 조합 차량: 적재 용량에 여유가 있어도 결합부가 실패하며, 최적화 비용은 항상 작지 않다

[계산] Pollaris, Braekers, Caris, Janssens & Limbourg (2016), *Capacitated vehicle routing problem with sequence-based pallet loading and axle weight constraints*, EURO Journal on Transportation and Logistics 5(2), 231–255 (2014 온라인 출판), §2 및 Tables 5–8. DOI https://doi.org/10.1007/s13676-014-0064-2 ; 저자본 https://orbi.uliege.be/bitstream/2268/172904/1/Pollaris%20et%20al%202014.pdf?locale=en .

4고객 예에서 총 화물 28 t는 payload 한도 32.2 t보다 낮다. 그런데 축중 무시 최단 경로의 첫 고객 출발 후 결합부 한도 11.6 t에 대한 초과가 18%로 커졌다. 결합부 제약을 넣고 방문 순서를 바꾸자 거리 12.8에서 14로 증가했다(논문 표현 약 9%). 이는 결합부의 계산값이며, 개별 tractor axle 계량값이 아니다.

논문의 계산 실험에는 결합부 한도 위반은 있으나 trailer 축군 한도 위반은 없었다. 이를 “트레일러 검사는 불필요”로 해석해서는 안 된다. 이 인스턴스의 결합부와 트레일러 허용값 차이, 화물 분포 때문이다. 일부 문제에서는 제약을 넣어도 목적값 차이가 0이었고, 반대로 최대 비용 증가 10고객 17.77%, 15고객 21.63%, 20고객 6.41%가 보고되었다. 2시간 제한에서 제약 모형의 해 확보는 15고객 29/32, 20고객 22/32였으며 25고객 인스턴스는 양쪽 모형 모두 해를 찾지 못했다. 이 결과는 해당 하드웨어·수리모형·중량 생성 규칙의 계산 결과이고, infeasible 증명이나 현재 TAKT 런타임 예측이 아니다. 비용은 논문의 routing objective이며 공장 정지·작지 지각 장부가 아니다.

[반대 조건] 동일한 목적값의 합격 경로가 존재할 수 있으므로 축중 제약은 언제나 비용을 늘린다는 주장도 지지되지 않는다. 반면 제한시간에서의 무해답을 물리 불가능으로 바꾸면 거짓 거절이 된다. 출처 동일.

### 3.3 정적 축군의 균등 가정 실패: 제어형 6×2 및 부하 상태 변화

[관측] David Chuang (2018), *Class 8 Heavy-Duty 6x2 Drive Technology*, National Research Council Canada, Transport Canada 위탁 기술보고서 AST-GV-TR-0063, Version 4.0, Table 3, §4.1. https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf .

트랙터 6종의 시험에서 wheel force transducer의 좌우 수직 성분 합으로 개별 트랙터 축의 정적 부하를 얻었다. 표의 일부 행을 kg 단위로 사용한다. 목표 100%/70%/50%는 축당 10,000/7,000/5,000 kg의 명목 상태이지 전체 차량 적재율이 아니다.

| 조합 코드 | 목표 | 중간축 kg | 후축 kg | 중간축 분담 α (계산) |
|---|---:|---:|---:|---:|
| KB | 100% | 7,371 | 11,330 | 39.41% |
| KB | 70% | 6,588 | 6,593 | 49.98% |
| FB | 70% | 7,138 | 6,862 | 50.99% |
| FB | 50% | 6,234 | 3,370 | 64.91% |

α=중간축/(중간축+후축). 특히 FB의 두 축 합은 14,000→9,604 kg으로 줄어들지만 분담 비율은 약 14 퍼센트포인트 변한다. KB와 FB는 구동/비구동 축이 있는 시험 차량이며 모든 차량이 이런 크기로 변한다는 의미는 아니다. 이 결과는 α=1/2를 물리 상수로 사용하는 것과, 한 상태에서 보정한 α가 다른 하중에서 그대로 통한다는 가정을 반증한다.

시험은 ballast를 변경한 뒤 서스펜션 마찰 영향을 줄이기 위해 약 10 m씩 후진/전진하고 중립으로 정지시키는 절차를 사용했다. 이는 정차 직후 즉시 읽은 공기압 또는 축중과 안정화 뒤 읽은 축중의 동일성도 별도로 검증해야 함을 시사한다. 원자료는 도로 위 weighbridge 부분 하역 전후가 아니라 시험 차량의 정적 wheel-force 측정 결과다. 본 보고서의 예측 비교는 §5.3에 별도로 제시한다.

### 3.4 계량값 자체가 틀릴 수 있다

[관측] David Cebon & Christopher B. Winkler (1991), *A Study of Road Damage Due to Dynamic Wheel Loads Using a Load Measuring Mat*, Strategic Highway Research Program, National Research Council, SHRP-ID/UFR-91-518, §2.3 및 §3(pp.19–20). https://onlinepubs.trb.org/onlinepubs/shrp/shrp-91-518.pdf .

6개 관절차량 조합 시험에서 약 15 m 전체 차량 weighbridge에 축을 순차적으로 올리고 내리면서 차분으로 축하중을 구했다. 연구자는 총중량은 잘 계량할 수 있었지만 특히 4-spring tandem의 개별 축 계량이 노면 높이 및 마찰 이력의 영향을 받았다고 밝혔다. S1의 축 5에서는 기준 계량이 약 7–9% 낮았던 것으로 분석되었다. 또한 일부 차량의 좌우 하중 차이 및 방향별 오차가 관측되었다. 수치는 해당 절차와 차량에 관한 결과이며 현대식 동시 다판 계량기나 TAKT의 일반 허용오차가 아니다.

[부정/무효 결과] 같은 보고서는 그 실험 범위에서는 주행 속도 때문에 관절차량의 전후 하중 이동이 발생한다는 증거를 관측하지 못했다고 보고했다. 센서·노면·속도 범위가 정해진 부정 결과이지, 모든 동적 하중 이동이 0이라는 뜻은 아니다. 출처 동일.

[제안] 계량 원장에는 측정방법을 기록하고, 가능하면 동시 계량·평탄 보조판·반복 측정 및 독립 교정으로 참값의 불확도를 산정한다. 분해능, 교정 허용오차, 반복성, 절차 오차는 서로 다른 양이다. WIM 통과값을 정적 축중의 무오차 참값으로 삼지 않는다.

### 3.5 실차 위치 시험: 총중량·적재율 중심 기준의 실패와 과장된 인용의 위험

[관측+계산 혼합] František Synák, Alexandra Smolková, Klára Žúžiová (2023), *Consequences of load distribution in selected vehicles in the context of changing the position of the vehicle’s centre of gravity*, Scientific Reports 13, 21072. https://www.nature.com/articles/s41598-023-48083-8 ; 공개 본문 표 https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ .

MAN 18.224 LLC의 2,000 kg 적재 위치 변경 시험(Table 9)의 수평 상태 실측을 선별하면 다음과 같다.

| 상태 | 앞축 kg | 뒤축 kg | 합 kg |
|---|---:|---:|---:|
| 공차(운전자 포함) | 4,000 | 3,840 | 7,840 |
| 앞쪽 적재 | 5,400 | 4,440 | 9,840 |
| 뒤쪽 적재 | 3,640 | 6,140 | 9,780 |

동일 명목 화물량에서도 앞축 차이는 1,760 kg이다(본 보고서 산출). 뒤쪽 적재 행의 총질량은 명목값보다 60 kg 작다. 원문은 4,000/6,000 kg 조건에 대해서는 수학적 시뮬레이션을 수행했다. 따라서 논문의 6,000 kg 적재(적재능력 약 58%)에서 전축 24% 과부하라는 서술을 **실차 6,000 kg 계량 결과로 인용하면 안 된다**. 전후 비교에서 CoM을 축중으로부터 역산했다면 동일 축중을 재현하는 것은 독립 검증도 아니다. 이 연구는 위치 민감도와 정적 계량 오차를 평가하는 보조 자료이며, 2축 단일 트럭이고 다중 부분 하역 또는 관절 조합 검증은 아니다.

### 3.6 위험을 항상 증가시킨다는 주장 역시 불충분하다

[관측/범위 제한] Health and Safety Executive (2017; prepared 2016), *Multi-site delivery issues for heavy goods vehicles*, RR1088, 영국·아일랜드의 6일 도로 점검에서 총 57대를 조사했다. 연구는 다중 배송에서 고정·노출 문제를 확인했지만, 다중 배송 자체가 업계 기존 위험과 다른 새로운 위험 유형을 항상 만든다는 결론은 내리지 않았다. 사고 보고에서 다중 배송 여부를 따로 식별할 수도 없었다. 이 자료를 다중 배송의 축중 위반 발생률이나 인과 효과로 변환할 수 없다. https://www.hse.gov.uk/research/rrhtm/1001-1100.htm ; https://thecpi.org.uk/library/PDF/Public/health-safety/transport/03%20Health%20and%20Safety%20Laboratory%20Research%20Report%201088%20-%20Multi%20drop%20loads.pdf .

[미확정] 자동차 부품 밀크런의 현장 하역별 과부하율, 같은 차량군에서 정적 모멘트 기반 모델의 독립 반복 연구 실패율, 동일 보정 모델의 외부 공장 재현 실패율: **not found**. 계산 반례, 계량 연구 및 실차 동역학 시험을 이러한 수치의 대체물로 사용하지 않는다.

## 4. 공개 실측 검증 후보의 감사 (d)

핵심 요청은 동일 조합 차량의 부분 하역 직전/직후 **개별 축**의 계량값을, 독립적으로 확보한 화물 질량·제거 위치 및 지지기하와 연결하는 것이다. 일반 공개 논문의 접근 가능 여부, 수치 재사용 조건, 데이터셋 존재 여부를 구분한다.

### 4.1 새로운 실제 부분 하역 시험 발견: 1983년 FHWA 보고서

[관측] R.D. Ervin, R.L. Nisonger, M. Sayers, T.D. Gillespie, P.S. Fancher (1983), *Influence of Size and Weight Variables on the Stability and Control Properties of Heavy Trucks*, Vol. II, University of Michigan Transportation Research Institute, FHWA/RD-83/030, UMTRI-83-10/2. §2.1.1, Table 1 및 §2.2.2.3, Fig. 21. 공개 PDF: https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/57db4e4e-8822-403b-bb0d-b61c645f175c/content .

T7-TR6-C1/C2는 5축 트랙터-세미트레일러의 완전 적재와 뒤쪽 절반 화물 제거 조건이다. 세미트레일러 길이는 45 ft(약 13.7 m). 연구는 부분 하역으로 뒤축 부하가 줄어 제동 중 해당 축 바퀴가 먼저 잠길 수 있고, 시험에서는 정지거리가 늘어났다고 보고했다. 저자도 개별 차량의 제동토크 분포에 따라 효과 크기가 크게 달라질 수 있음을 명시했다. 이는 “가벼운 조합은 언제나 안전하다”의 실차 반대 사례이나 법정 과부하율의 관측이 아니다.

**자료 무결성 문제:** 공개 PDF의 텍스트 추출상 C1의 지지별 명목 값은 12/34/34 (단위 1,000 lb)이고 GVW는 80으로 일치한다. C2는 추출상 12/30/30과 GVW 58이 함께 나타나 합 72와 불일치한다. PDF 페이지 이미지 확인을 시도했으나 도구의 cache miss로 읽지 못했다. 원문 오류인지 표 구조 추출 오류인지 판정하지 못했으므로 C2의 축군 값 전체를 정답으로 채택하지 않는다. 질량 보존에 맞추려고 임의 수정하거나 58−12−30을 계량값으로 만들어 내지 않는다. 표는 tandem 내부 개별 축도 구분하지 못한다. 제거된 후방 화물의 정확한 독립 CoM, 전후 weighbridge 원표 및 기기 교정: **not found**. 공개 열람은 가능하지만 보고서 및 원자료의 명시적 재사용 라이선스: **not found**. 결론은 검증 후보 승격 보류.

### 4.2 접근/계량 방법 및 증거 수준 비교

| 자료 (저자/연도/발행처) | 실제 전후 상태 또는 계량 단위 | 접근 조건과 한계 | 검증 등급 / URL |
|---|---|---|---|
| Ervin 등 1983, FHWA/UMTRI Vol. II | 동일 조합의 실제 부분 하역 시험, 명목 축군 표 | 공개 PDF, 원자료 라이선스 미확인; C2 추출값 불일치, 개별 축·독립 위치·weighbridge 쌍 미확인 | 부분 하역 동역학 보조; 직접 정적 검증 보류. https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/57db4e4e-8822-403b-bb0d-b61c645f175c/content |
| Chuang 2018, NRC/Transport Canada | 6×2/6×4 차량의 부하 변경, WFT 정적 트랙터 개별 축 | 공개 PDF, Crown copyright, unlimited/unclassified 표기; 열린 데이터 라이선스 및 전체 운행 원자료 not found | 축군 분담 반증·조건부 비교. https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf |
| Synák 등 2023, Scientific Reports | 동일 단일 트럭의 공차/적재 위치 변경, 휴대식 PW-10 계량 | 논문 CC BY 4.0; 표 공개. 부분 하역 조합 차량 아님, 큰 화물량은 계산 조건 | 위치 민감도/계량 보조. https://www.nature.com/articles/s41598-023-48083-8 ; https://creativecommons.org/licenses/by/4.0/ |
| Cebon & Winkler 1991, SHRP | 조합 차량 정적 weighbridge 차분과 동적 wheel force | 공개 PDF, 정적 계량 오차 자체가 연구 결과; 배송 부분 하역 상태 쌍 not found; 열린 원자료 라이선스 not found | 계량 오차 스트레스 사례. https://onlinepubs.trb.org/onlinepubs/shrp/shrp-91-518.pdf |
| Jančár, Ondruš, Csenkey 2025, Transportation Research Procedia 87, 205–216, *Assessment of the axle loads on the semi-trailer: case study* | 초록상 팔레트 세미트레일러, 차량 내 표시 장치와 휴대식 저울, Truck-Stow 비교 | 공개 논문 표기, CC BY-NC-ND 4.0 표기; 원문 PDF 도구 접근 실패. 각 정차점 부분 하역 쌍·원자료·오차 분모 not found | 유망 후보이나 직접 검증으로 채택하지 않음. https://doi.org/10.1016/j.trpro.2025.04.124 ; https://www.sciencedirect.com/science/article/pii/S2352146525003710 ; https://www.researchgate.net/publication/391885730_Assessment_of_the_axle_loads_on_the_semi-trailer_case_study |
| Krebs & Ehmke 2021, EJTL | 계산된 하차 후 반력, 배치 비교 | 공개 본문 CC BY-NC-ND 4.0; 실측이 아님. 출처와 라이선스 준수, 논문의 수정 재배포와 독립 계산 구분 | 수식 및 논리 검증. https://doi.org/10.1016/j.ejtl.2021.100043 ; https://creativecommons.org/licenses/by-nc-nd/4.0/ |
| HSE 2017 RR1088 | 도로 검사·현장 관찰, 정차점 축중쌍 없음 | Open Government Licence, 로고/일부 제3자 그림 예외 | 외적 현장 위험 정성 자료. https://thecpi.org.uk/library/PDF/Public/health-safety/transport/03%20Health%20and%20Safety%20Laboratory%20Research%20Report%201088%20-%20Multi%20drop%20loads.pdf ; https://www.nationalarchives.gov.uk/doc/open-government-licence/ |

[미확정] 요구 수준을 충족하는 공개 정적 weighbridge 부분 하역 전후 개별 축 데이터셋, 명확한 데이터 라이선스, 외부 독립 replication 결과: **not found**. 선행 보고서의 목재운송·WIM 자료 또한 목적 불일치라는 판단을 유지한다. 이 검색 결과는 존재하지 않는다는 증명이 아니고 현재 확인한 범위의 공백이다. 검색은 영문 키워드 partial unloading, multi-drop/diminishing load, axle load static measurement, axle load sharing, weighbridge, axle weights routing, palletized semitrailer 등을 사용했다. 일부 PDF의 이미지 스크린샷은 제공 도구 cache miss로 실패하여 텍스트 추출과 표가 일관된 범위만 활용했다. 특정 논문을 원문으로 재현하지 못한 경우에는 위 표에서 명시했다.

## 5. 실제로 실패할 수 있는 재현 시험 계약 (e)

### 5.1 기준선과 비교 모델

[제안] 아래 모델은 입력과 평가 수준을 고정하고 비교한다. 약한 기준선 하나만 이기는 것으로 성능을 선언하지 않는다.

| 모델 | 예측식/입력 | 목표 |
|---|---|---|
| B0 총중량 기준 | 총질량 M만 payload/GVW 상한과 비교; 개별 축 예측 없음 | 기존 배차 허용 여부; 축중 잔차는 NA |
| B1 고정 분담 | q_hat,k(s)=M_s p_k0; p_k0는 사전 보정된 초기 축/축군 비중, Σp=1 | 위치 무시 기준선. 첫 정차점 계량 입력을 허용하는 보수적 비교 |
| M1 정적 관절 모형 | §2.2, 차량·트레일러 tare와 화물 위치·킹핀·지지점 | 축군 반력, 정적 모멘트 보존 |
| M2 축별 분담 확장 | M1+독립 보정된 α_k 또는 검증된 suspension 모형 | 개별 축 예측; 미확인 상태는 UNKNOWN |

B0의 축중 예측은 정의하지 않는다. 무작정 M/N을 대입해 MAE를 비교하면 총중량 정책이 실제로 출력하지 않는 가상의 예측을 평가하게 된다. 원한다면 동일 정보 조건에서 고정 균등 분담을 B1의 별도 하위모델로 둔다. M1의 축군 출력은 M2의 개별 축 실측과 비교하지 않는다.

### 5.2 재현 가능한 합성 관절차 반례: 출발·빈 차는 합격, 첫 정차점은 실패

[제안/합성] 모든 수치는 시험용 가정, 실제 차종과 법정 한도 아님. g로 나눈 반력 t 단위를 사용한다. 트랙터 tare E_R=8 t, X_R=2 m, L_R=4 m, F=3.5 m. 트레일러 tare E_T=6 t, X_T=4 m, L_T=8 m. 화물 P=12 t, x_P=2 m; 화물 Q=4 t, x_Q=10 m. Q는 trailer bogie 뒤에 있다. 그룹 한도 (S,D,A)=(7,14,16) t, 가상의 GVW 상한 32 t. 실제 축 개수·기술 한도·주행 안정성·3D 적재는 판정하지 않는다.

$$\mathbf q_{\text{tractor tare}}=(4,4,0),\quad \mathbf q_{\text{trailer tare}}=(0.375,2.625,3).$$

$$\mathbf b_P=(1.125,7.875,3),\quad \mathbf b_Q=(-0.125,-0.875,5).$$

| 상태 | 남은 화물 t | K t | S t | D t | A t | 총질량 t | 그룹 상한 판정 |
|---|---:|---:|---:|---:|---:|---:|---|
| 출발 P+Q | 16 | 11 | 5.375 | 13.625 | 11 | 30 | PASS |
| Q 하차 | 12 | 12 | 5.500 | 14.500 | 6 | 26 | FAIL: D +0.500 t |
| P도 하차 | 0 | 3 | 4.375 | 6.625 | 3 | 14 | PASS |
| 대안: P를 먼저 하차 | 4 | 2 | 4.250 | 5.750 | 8 | 18 | PASS |

첫 하차 시 차량 총질량 −4 t이지만 D는 +0.875 t, S는 +0.125 t이다. 반대로 P부터 제거하면 중간 상태도 상한 합격이다. 대안 순서의 배송시간, LIFO 접근, 고정 및 최소 구동 조건은 별도라서 실제 경로 합격을 주장하지 않는다. 이 반례는 tractor tare/trailer tare/freight의 중복 없는 귀속과 오버행의 음수 한계 기여를 함께 확인한다. 정역학 방법의 출처: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1007/s13676-014-0064-2 .

비교: B1은 출발 (5.375,13.625,11)/30 비율을 고정한다. Q 하차 후 26 t에 대한 B1은 (4.6583,11.8083,9.5333) t, 참조식은 (5.5,14.5,6) t. 잔차는 각각 −0.8417, −2.6917, +3.5333 t, MAE 약 2.3556 t/group. B1은 실제 합성 정답의 1/3 그룹 과부하를 전부 놓친다. M1은 식 자체를 정답으로 했으므로 잔차 0, 과부하 1/3을 찾는다. 이는 **구현 정확성(unit test)만** 의미하며 M1의 실측 성능 향상을 보여주지 않는다. B0는 GVW 합격으로 출발을 허가한다.

재현 절차(독립 입력, 수동 기대값, 그룹 단위):

~~~python
from math import isclose

def moments(items):
    # kg, m; positions relative to kingpin
    t_tare, xt, lt = 6000., 4., 8.
    r_tare, xr, lr, f = 8000., 2., 4., 3.5
    mass_t = t_tare + sum(m for m, x in items)
    a = (t_tare*xt + sum(m*x for m,x in items))/lt
    k = mass_t - a
    d = (r_tare*xr+k*f)/lr
    s = r_tare+k-d
    assert isclose(s+d+a, r_tare+mass_t, abs_tol=1e-8)
    return (s,d,a)

P, Q = (12000.,2.), (4000.,10.)
limits = (7000.,14000.,16000.)
expected = [
    ([P,Q], (5375.,13625.,11000.)),
    ([P],   (5500.,14500.,6000.)),
    ([],    (4375.,6625.,3000.)),
    ([Q],   (4250.,5750.,8000.)),
]
for items, ref in expected:
    pred = moments(items)
    assert all(isclose(a,b,abs_tol=1e-8) for a,b in zip(pred,ref))
    print(pred, [a > b for a,b in zip(pred,limits)])
initial = moments([P,Q])
reference = moments([P])
b1 = tuple(x * 26000./30000. for x in initial)
print("B1 residual kg", tuple(x-y for x,y in zip(b1,reference)))
~~~

위 코드는 재현 명세로 제시하며 이 저장소 코드에 넣거나 그 저장소의 CI를 실행하지 않았다. 그룹 외삽 금지.

### 5.3 실제 표의 held-out 조건으로 축군 분담 가정을 공격

[관측 기반 조건부 계산] NRC Chuang (2018) Table 3의 FB 차량만 대상으로 명목 70% 상태에서 고정 분담을 보정하고 50% 상태를 held-out으로 둔다. 원자료 표: https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf .

70% 상태 중간축과 후축 = (7,138, 6,862) kg. 고정 α0=7138/14000=0.5098571429. held-out 50%의 실측 두 축 합 9,604 kg을 두 모델에게 동일하게 제공한다. 즉 축군 합력을 이미 안다는 **oracle 조건**에서 개별 축 분담만 검증한다. 실제 하역 전 예측이나 트랙터·트레일러 전부의 검증이 아니다.

| 비교 | 중간축 예측 kg | 후축 예측 kg | 중간축 잔차 kg | 후축 잔차 kg | MAE kg/축 |
|---|---:|---:|---:|---:|---:|
| held-out 실측 | 6,234 | 3,370 | — | — | — |
| 균등 분담 기준선 | 4,802 | 4,802 | −1,432 | +1,432 | 1,432 |
| 70% 고정 α0 | 4,896.67 | 4,707.33 | −1,337.33 | +1,337.33 | 1,337.33 |

MAE 약 6.61% 개선되지만, 고정 분담 가정은 중간축을 1.34 t 이상 과소평가한다. 합계 잔차는 두 모델 모두 0으로, 그룹 합계 일치만 검사할 때 실패가 완전히 감춰진다. 예를 들어 **실험 목적으로만** 각 축 상한 6,000 kg을 사전 정의하면, 실측상 과부하율 1/2=50%에 대해 두 모델의 예측 과부하율은 0/2=0%, FNR 1/1=100%이다. 이 상한은 캐나다의 실제 법정/기술 허용치라는 주장이 아니다. 자료의 직접 법정 위반율은 **not found**.

다음 계산으로 표를 재현한다.

~~~python
cal = (7138., 6862.)
held = (6234., 3370.)
total = sum(held)  # deliberately oracle: group-only diagnostic
alpha = cal[0]/sum(cal)
limit = 6000.     # artificial threshold, NOT a legal limit
for name, weights in [
    ("equal", (0.5,0.5)),
    ("fixed_share", (alpha,1-alpha)),
]:
    pred = tuple(total*w for w in weights)
    residual = tuple(p-y for p,y in zip(pred,held))
    mae = sum(map(abs,residual))/len(held)
    obs_positive = sum(y>limit for y in held)
    fn = sum(y>limit and p<=limit for p,y in zip(pred,held))
    print(name,pred,residual,mae,fn/obs_positive)
~~~

이는 해당 차량에서 정적 균등/고정 분담의 반증을 직접 계산한 것이다. 70%와 50%를 사후적으로 선택했으므로 전향적으로 독립된 held-out 시험이라고 과장하지 않는다. 실제 전체 조합의 out-of-sample 성능, 현대 자동차 부품 팔레트 하역에 대한 일반화 성능은 **not found**. 다양한 부하·차종의 전체 Table 3을 재사용할 때도 먼저 보정/검증 상태를 동결하고 그 뒤 결과를 열어야 한다.

### 5.4 독립 실측 재현 실험 설계

[제안] 새 데이터를 확보할 때 실제 차량의 제조사 및 축간격, 타이어·서스펜션 타입, lift 상태, fifth-wheel과 bogie 위치, 연료·운전자 등 tare 조건을 고정 또는 측정한다. 트랙터 단독, 트레일러의 자체 질량 및 킹핀/축군 tare 분배를 독립 측정한다. 화물은 각 질량과 종·횡방향 좌표를 축중 측정과 독립적으로 기록한다. 균일 적재·전방·후방·오버행·부분 하역 후 재배치·픽업·결합 변경 중 실제 구성에서 가능한 조건을 설계한다.

관측 순서: 계획 및 모델 예측 고정 → 동일 조합의 A 상태 계량 → 일부 화물 하역/실제 남은 위치 기록 → B 상태 예측 고정(이때 B 계량값 사용 금지) → B 상태 계량 → 반복·불확도 산정. 같은 운행의 인접 정차점을 랜덤 행 단위로 분리하지 말고 차량/운행/구성 단위로 보정과 held-out을 분리한다. 실제 작업에서 모든 화물의 이동이 가능하다고 가정하지 않고 필요한 시설·시간·재고정 조치를 기록한다.

구체적 측정 사유: NRC의 ballast 변경 후 settling 절차 및 Cebon & Winkler의 정적 축 계량 오류가 독립 계측 통제 필요성을 뒷받침한다. https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf ; https://onlinepubs.trb.org/onlinepubs/shrp/shrp-91-518.pdf .

권장 스키마: experiment_id, run_id, tractor_id, trailer_id, stop_id, event_time, axle_id, axle_group_id, legal_config_version, scale_id, measured_kg, scale_uncertainty_kg, predicted_kg, payload_id, mass_kg, x_m, y_m, z_m, payload_action, fifth_wheel_x_m, bogie_x_m, lift_state, suspension_mode, settling_procedure, prediction_frozen_at. 차량 식별정보를 가명화하고 실험 데이터 배포 권한을 사전에 합의한다.

### 5.5 잔차·과부하·불확도 및 반증 지표

[제안] s는 출발 상태, a는 실제 개별 축, L_as [kg]는 그 상태에 적용되는 상한, m_as [kg]는 독립 계량, m_hat,as [kg]는 사전 예측, N은 유효한 개별 축-출발 상태 쌍의 수이다. 법정 축군 및 연속 축군의 결과는 별도 분모로 보고한다.

$$e_{as}=\hat m_{as}-m_{as},\quad
MAE=\frac1N\sum|e_{as}|,\quad Bias=\frac1N\sum e_{as},\quad
RMSE=\sqrt{\frac1N\sum e_{as}^2}.$$

모두 kg/축(절대/제곱근 지표 포함). 양의 잔차는 과대, 음은 과소. 아래는 같은 차량의 pre/post 변화 예측을 위한 차분 잔차이며 단위 kg:

$$e^\Delta_{as}=(\hat m^+_{as}-\hat m^-_{as})-(m^+_{as}-m^-_{as}).$$

차분 잔차만 낮으면 고정 tare 오차를 숨길 수 있으므로 절대 잔차와 함께 보고한다. 전체 질량 보존 및 트레일러·트랙터 각각의 모멘트 보존 검사도 별도로 수행한다. 계산 질량 총합이 맞아도 개별 축 합격은 함의하지 않는다(§5.3).

$$y_{as}=I(m_{as}>L_{as}),\quad \hat y_{as}=I(\hat m_{as}>L_{as}),$$

$$OR_{\rm obs}=\frac{\sum y_{as}}{N},\quad OR_{\rm pred}=\frac{\sum\hat y_{as}}{N},\quad
FNR=\frac{\sum I(y_{as}=1,\hat y_{as}=0)}{\sum y_{as}},\quad
FPR=\frac{\sum I(y_{as}=0,\hat y_{as}=1)}{\sum(1-y_{as})}.$$

OR은 per-axle overload rate, FNR은 실측 과부하 중 놓친 비율, FPR은 실측 비과부하 중 잘못 차단한 비율. 분모가 0이면 0%가 아니라 NA. 초과 크기 max(0,m_as−L_as) [kg]도 집계한다. 각 정차점에 실제 위반 하나라도 있는데 출발을 허가한 수를 실제 위반 정차점 수로 나눈 stop miss rate를 별도 계산한다. 단순한 전체 운행 성공률과 섞지 않는다.

계량 확장불확도 U_as [kg]가 있는 경우, 측정값 m±U가 상한의 어느 쪽에 확실히 위치하는지 판정한다. U가 표준편차인지 확장불확도인지 명시하고 보장 수준을 보고한다. 하한 m−U>L이면 확실 위반, 상한 m+U≤L이면 확실 합격, 나머지는 애매함. 애매한 관측을 조용히 버리지 말고 ambiguous_count/N으로 공개한다.

모델의 화물 위치 범위 x_i∈[x_i^−,x_i^+]가 있을 때 (기하 및 질량 고정) 트레일러 축군의 구간 폭은

$$A^+-A^-=\sum_i m_i(x_i^+-x_i^-)/L_T$$

이다(독립 구간으로 외접한 보수적 폭이며 실제 상관이나 적재 공간의 배타 제약을 사용하면 좁아질 수 있다). 위치오차, 기하오차, tare오차, α 불확도가 모두 있으면 가능한 상태 집합에서 각 제약의 최소·최대값을 직접 구한다. 예측 상한 ≤법정 상한일 때만 그 상한에 대해 robust PASS, 예측 하한>법정 상한이면 FAIL, 그 사이 UNKNOWN. 최소 구동축 비율 등은 방향을 반대로 하고 joint constraint를 확인한다. 임의의 전역 5% buffer는 검증 근거가 아니다. 모든 차량에 공통으로 타당한 오차 한도/α 범위/안전 여유: **not found**.

### 5.6 우리 모델을 채택하지 않을 조건과 경제성

[제안] 시험 계약을 사전 등록한다.

1. 결정론적 §5.2 및 §3.1의 문헌 계산 회귀 시험에서 질량 보존, 모멘트 및 과부하 여부가 일치하지 않으면 즉시 코드 모델 FAIL. 문헌의 화물 기여량과 실차 tare 포함 반력을 혼동해 일치시킨 결과도 FAIL.
2. held-out 실측에서 M1의 축군 MAE/변화 잔차가 B1보다 개선되지 않으면 해당 범위의 추가 기하 모델 편익은 미입증. M2가 개별 축 기준선보다 안전상 개선을 보이지 않거나 계량오차를 넘어선 과소예측이 반복되면 해당 분담 모형 미채택. 고정 α의 §5.3 결과는 이 실패 유형의 실측 예시이다.
3. 확실 과부하 상태를 PASS 한 경우에는 실차 승인용 채택을 보류한다. 과부하가 한 건도 없는 평가 세트로 FNR=0을 주장하지 않는다. 허용오차 ε와 최소 성능 개선 폭은 의도된 용도 및 계량기의 검증 불확도에 맞춰 사전 확정한다. 범용 기준값 not found.
4. 출발 모델의 UNKNOWN 비율과 거짓 거절도 같은 시험표에 기록한다. 항상 UNKNOWN/FAIL을 출력하면 놓친 과부하가 없을 수 있으나 운송 계획에 유용하지 않다. 기준선과 비교할 때 동일 차량·화물·시점·입력 가용성·법규 버전을 유지한다.
5. 실제 TAKT의 운송 정책에는 동일 시드로 축중 없는 정책, 총중량 검사, 정적 축군 검사, 개별 축 확장/보수 구간 검사를 짝지어 평가한다. 경로 후보 수, 해 없음과 계산시간 초과, 법규 위반, 정시율, 공장 정지 비용, 재배치 서비스 시간 및 전체 비용을 각기 기록한다. 안전 실패를 경제적 이익으로 상쇄하지 않는다. 물리 모델 검증과 정책 최적화의 KPI를 분리한다.

출처의 역할: 최적화의 비용과 해 탐색 한계는 Pollaris 등 (2016) https://doi.org/10.1007/s13676-014-0064-2 , 측정 오류는 Cebon & Winkler (1991) https://onlinepubs.trb.org/onlinepubs/shrp/shrp-91-518.pdf , 고정 분담 실패는 Chuang (2018) https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf . 판정 계약 및 지표의 채택 기준은 문헌이 규정한 보편적 합격선이 아닌 본 보고서의 제안이다.

## 6. 결론: 무엇을 승인하고 무엇을 보류할 것인가

[확립] 두 지지점의 정적 모멘트 해는 고정 기하에서 빠른 축군 예측에 적합하다. 그러나 적재량 단조 감소가 개별 축중의 단조 감소를 의미하지 않고, 개별 축중 상한 충족이 결합·연속 축군·최소 구동·하역 안정성의 충족을 의미하지 않는다. 근거: https://doi.org/10.1016/j.ejtl.2021.100043 ; https://ops.fhwa.dot.gov/Freight/publications/brdg_frm_wghts/index.htm ; https://eur-lex.europa.eu/eli/dir/1996/53/2019-08-14/eng .

[보류] 개별 축 서스펜션 모형을 일반 자동차 부품 운송의 인증 수준 예측기로 채택할 근거는 부족하다. 한 종류의 축군 계산 및 특정 부하에서의 α 보정을 성공했다고 개별 축 허용을 보장하지 않는다. 부분 하역 실제 시험은 찾았으나 완전한 공개 paired weighbridge 검증 자료는 not found. 기존 배차/시간 제약과 결합한 공장 수준 효과도 이번 연구에서 실험하지 않았다. 수치 반례 및 보고서 표에서 재계산한 비교는 그 범위 안에서만 활용한다.

[제안] 우선 M1을 축군 및 킹핀의 조건부 예측 모형으로 채택하고, 개별 축 및 법규 적용범위가 미확인인 경우에는 UNKNOWN 또는 보수적 거절로 처리한다. 실차 전체 수준의 검증 단계는 독립 계량이 확보되기 전까지 보류한다.

## 7. 이 관점이 우리 사례에 바꾸는 것 → 근거

| 바꿀 것 | 근거 URL |
|---|---|
| 출발/빈 차만 합격하는 경로를 채택하지 말고 오버행 하역·재배치 회귀 시험을 넣는다. | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.1007/s13676-014-0064-2 |
| 모든 한계 기여가 비음수이고 상태/상한이 고정된 경우만 단조성 최적화 허용. 트랙터·트레일러·화물 기여를 각각 계산한다. | https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf |
| 축군 PASS를 개별 축 PASS로 승격하지 않는다. 고정 α의 held-out 부하 반례를 사용한다. | https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf |
| WIM/차분 계량을 무오차 정답으로 간주하지 않고 교정·평탄도·settling 및 불확도를 저장한다. | https://onlinepubs.trb.org/onlinepubs/shrp/shrp-91-518.pdf ; https://www.nature.com/articles/s41598-023-48083-8 |
| 정차점 상한뿐 아니라 최소 구동축 비율·연속 축군을 관할별로 판정한다. | https://eur-lex.europa.eu/eli/dir/1996/53/2019-08-14/eng ; https://ops.fhwa.dot.gov/Freight/publications/brdg_frm_wghts/index.htm |
| 화물 제거 뒤 고정과 접근성 및 재배치 가능 시간도 독립 검사한다. | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://thecpi.org.uk/library/PDF/Public/health-safety/transport/03%20Health%20and%20Safety%20Laboratory%20Research%20Report%201088%20-%20Multi%20drop%20loads.pdf |
| 실제 부분 하역 시험 후보를 라이브러리에 남기되 추출 표 불일치와 개별 축 원자료 공백 때문에 채택 보류. 자체 paired weighbridge 확보가 필요하다. | https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/57db4e4e-8822-403b-bb0d-b61c645f175c/content ; 요구 충족 공개 원자료: not found |
| 실제 운송의 축별 MAE·차분 잔차·FNR·UNKNOWN 및 해 탐색 실패를 분리한다. 비용 개선을 물리 검증으로 간주하지 않는다. | https://comt.ca/english/programs/trucking/2020/6x2%20Drive%20Technology%20-%20Sept%202018.pdf ; https://doi.org/10.1007/s13676-014-0064-2 |
