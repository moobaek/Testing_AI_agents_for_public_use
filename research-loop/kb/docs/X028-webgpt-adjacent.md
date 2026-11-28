---
id: X028-webgpt-adjacent
question_id: X028
domain: logistics
source: webgpt-adjacent
title: 긴급 외주운송의 계약과 가용성
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #4 — 트럭을 늘리는 것 외에 외주로 피크 수요를 흡수할 선택지가 실제 비용과 공급 제약을 갖도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X028 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X028 보완 연구보고서 — 비확정 외부 용량의 경제성: 제조 조달·클라우드·전력시장·제어·통계·기계학습에서의 이전 가능성 (2021–2026)

**조사 기준일:** 2026-11-28. **판정:** 구조 및 검증 방법의 채택 후보 / 실제 자동차 운임·수락확률 보정과 경제성 채택은 보류.

## 0. 결론과 기존 보고서에 대한 증분

기존 일반 보고서 [webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X028/webgpt.md)를 GitHub에서 읽었다(조회 blob SHA acde0b501091fb1246431d41061427969d454e16). 해당 보고서의 견적 상태기계, 수락·취소 조건부 기대비용, 자가차량 기회비용, USDA·ATRI의 기본 해석, 짝 시드 및 종단 지각비 진단을 전제로 한다. 동일한 개론을 재작성하지 않고 인접 산업의 추가 증거와 새로운 실험 설계에 집중한다. 시드 자료 두 개는 재확인하되, 나머지는 가능한 한 기존 보고서에 없는 출처를 선정했다.

**새로운 판단은 외부차량을 하나의 조달 수단이 아니라 ‘지금 실행’, ‘미래 행사권을 확보’, ‘정보를 더 얻되 자가 대안을 보존’하는 세 가지 성격의 의사결정으로 분리해야 한다는 것이다.** 다음 여섯 가지가 증분이다.

| 인접 분야 | 최근 근거 | TAKT에서 새롭게 바뀌는 것 |
|---|---|---|
| 제조·유통 공급망 | 2022년 불확실 납품과 백업 공급자 포트폴리오 연구 | 예약료의 가치와 행사 시점, 예약 승인 자체의 실패를 평가 |
| 클라우드 | AWS 2021 가용성 점수, 2022 가격-용량 동시 선택, 2024 미래예약, 2026 시작일 변경 | 가용성 점수의 시효·조건·용량 풀을 명시하고 가격만 싼 견적 배제 |
| 전력 예비력 | PJM 2022 Elliott 사건, 2023 분석 및 정산 | 확정 계약에도 공동 실패를 허용하고, 이행과 배상 회수를 독립 계측 |
| 경제·타 산업 물류 | 음료 제조사 2022 가격연동 연구, 해운 중개가격 2025, DAT 2026 | 지불액과 수락확률의 관계를 인과효과로 가정하지 않고, 계약 상대별·장비별 조건 반영 |
| 제어·OR·ML | 2021–2026 SPO, Wasserstein DRO, 확률 MPC, 조건부 처방 분석 | 평균가격 하나가 아닌 상태 의존적 비용분포와 거절 후 안전한 대안으로 의사결정 |
| 통계·정책평가 | 2021 적응실험, 2022 강건 이중강건 OPE, 2024/2026 conformal risk control | 거절·미요청의 관측 결손을 구분하고, 보류 주차 시험에 정책 지원범위와 위험검증 추가 |

위 표의 출처: https://doi.org/10.1016/j.ejor.2021.05.026 ; https://doi.org/10.1016/j.ejor.2022.03.036 ; https://aws.amazon.com/about-aws/whats-new/2021/10/amazon-ec2-spot-placement-score/ ; https://aws.amazon.com/blogs/compute/introducing-price-capacity-optimized-allocation-strategy-for-ec2-spot-instances/ ; https://aws.amazon.com/about-aws/whats-new/2024/11/future-dated-amazon-ec2-capacity-reservations/ ; https://aws.amazon.com/about-aws/whats-new/2026/09/ec2-fcr-postpone-start-date/ ; https://www.pjm.com/markets-and-operations/winter-storm-elliott ; https://hdl.handle.net/1721.1/142930 ; https://doi.org/10.1016/j.tranpol.2025.05.005 ; https://www.dat.com/company/news-events/news-releases/dat-january-truckload-freight-rates-show-resilience-amid-winter-disruptions ; https://doi.org/10.1287/mnsc.2020.3922 ; https://doi.org/10.1287/moor.2022.1275 ; https://arxiv.org/abs/2305.19262 ; https://doi.org/10.1287/msom.2024.0997 ; https://doi.org/10.1073/pnas.2014602118 ; https://proceedings.mlr.press/v162/kallus22a.html ; https://arxiv.org/abs/2208.02814 ; https://arxiv.org/abs/2602.20151 .

**증거 등급:** [확립] 수학적 정의·항등식 또는 직접 확인한 공개 규정/제품 동작, [실증·한정] 해당 표본·기간에 대한 관측/연구 결과, [연구] 특정 가정 하의 이론·모형 결과, [사례] 특정 제공자 구현, [제안] 우리 시뮬레이터로의 이전 또는 본 보고서의 자체 도출, [미확립/not found] 대상에 대한 직접 근거 미확보. 실증은 다른 산업의 자동차 성과 증명이 아니며 제품 문서는 독립적인 효과 검증이 아니다.

프로젝트 전제는 사용자 질문과 내부 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL 없음)이다. Leipzig는 24,780틱, 틱당 30초로 약 8.6일이며 공장 배치는 모든 필요한 부품이 있어야 시작한다. 지각비는 현행 종료 사건에서만 기장된다. 따라서 평균 트럭 원가와 견적만 비교하는 것이 아니라 현재 상태의 다른 배송에 대한 기회비용과 거절 후 생산 영향까지 평가한다. 내부 수치와 성과는 외부 실증이 아니며 아래의 모든 새 식은 별도 표기가 없으면 적용을 위한 제안이다.

## 1. 제조 조달의 포트폴리오: 백업 공급자, 행사권, 불확실한 납품

### 1.1 2022년 연구 두 편의 차이

| 저자·연도·게재처 | 원 연구의 문제·결과 | 이전 가능성과 한계 |
|---|---|---|
| Roshanak Mohammadivojdan, Yasemin Merzifonluoglu, Joseph Geunes (2022, online 2021), Procurement portfolio planning for a newsvendor with supplier delivery uncertainty, European Journal of Operational Research 297(3), 917–929. https://doi.org/10.1016/j.ejor.2021.05.026 | 수요 불확실, 정시 납품 여부가 불확실한 복수 공급자, 신뢰 가능한 예약 공급자, 가격 불확실 스팟. 두 단계 확률계획을 사용하여 가격·신뢰도·지불 방식에 따른 공급자 할당을 연구. 선택 공급자의 납품 조건부 서비스 수준과 임계비율 관계를 도출 | 자가·계약·스팟의 조합을 평가할 근거. 단, 예약 공급자가 완전히 신뢰 가능하다는 가정은 실제 확정 계약의 장애와 다름. 원문에서 자동차 견적 거절계수는 not found |
| Ioannis Papachristos, Dimitrios G. Pandelis (2022), Newsvendor models with random supply capacity and backup sourcing, European Journal of Operational Research 303(3), 1231–1243. https://doi.org/10.1016/j.ejor.2022.03.036 | 불확실한 주공급자 용량, 예약료를 내는 신뢰 가능한 백업 공급자를 고려. 주공급자의 납품 후 수요를 알기 전 또는 안 뒤 백업을 행사하는 모형을 비교, 예약·발주 최적조건 분석 | 응답을 기다리는 동안 수요 정보가 개선되는 경우를 명시. 단일 기간·상품·완전 신뢰 백업 가정이므로 트럭 이동, 다부품 보완성, 마감·도크는 별도 모델 필요 |

연구자 소속 대학의 서지 및 초록: https://research.tilburguniversity.edu/en/publications/procurement-portfolio-planning-for-a-newsvendor-with-supplier-del/ ; https://ir.lib.uth.gr/xmlui/handle/11615/77528 . 발행사 직접 열기는 403이었고 색인에 제공된 초록·본문 일부와 대학 저장소 초록을 확인했다. 따라서 아래 임계조건은 논문 전문의 특정 정리라고 주장하지 않고 독립적으로 도출한다.

### 1.2 예약료의 손익분기식: 한 단위 용량의 옵션 가치

[제안/도출] 동질적인 슬롯만 있는 간단한 단일기간 문제를 생각한다. D는 마감 전에 수송해야 하는 슬롯 수, O는 실제 사용 가능한 자가/기존 확정 슬롯 수, X=(D−O)_+는 부족량(슬롯), r은 새 백업 예약량(정수 슬롯), h는 환불 불가능한 예약료(비용단위/슬롯), k는 행사 운임, b는 미충족 슬롯에 대한 비용, 모두 같은 기간·화폐이다. 우선 k<b이고 예약이 확정적으로 이행되며 별도의 스팟이 없고 비용이 가법적이라는 제한적 상황:

$$
J(r)=hr+\mathbb E[k\min(X,r)+b(X-r)_+].
$$

따라서 다음 슬롯을 예약하는 한계조건은 정확히

$$
J(r+1)-J(r)=h-(b-k)P(X\ge r+1).
$$

$$
\text{추가 예약 유리}\quad \Longleftrightarrow\quad
P(X\ge r+1)>\frac{h}{b-k}.
$$

동률이면 해당 단위에 대해 비용 무차별이다. k≥b이면 이 단순 모형의 선택적 행사권은 행사하지 않으므로 h>0에서 예약할 이유가 없다. 이 식은 수요가 몰릴 때의 부족 꼬리확률로 예약료를 비교하게 한다. 예컨대 가상 비용 h=30, k=100, b=300이면 부족확률이 0.15보다 커야 다음 슬롯의 예약이 경제적이다. 이는 계산 확인용이며 실측 자동차 수치가 아니다. 행사 전 취소/양도/최소 사용량이 있으면 이 식은 바뀐다.

[제안] 백업 승인 후에도 필요한 시점에 실패할 수 있다. (r+1)번째 슬롯의 실제 적합한 이행 사건 A에 대해, 이전 r개가 모두 확실히 이행되고 이 추가 슬롯이 다른 이행을 방해하지 않는 단순 모형에서, 예약료를 항상 낸다면 한계편익은

$$
(b-k)P(X\ge r+1,A)-\mathbb E[\text{추가 실패·취소·대체 비용}]
$$

이다. 이전 슬롯도 불확실하면 실제 적합 이행량 Y_r에 대해 P(X>Y_r,A)로 바꾸어야 한다(추가 슬롯이 다른 이행을 바꾸지 않는 경우). P(A)와 P(X≥r+1)를 독립이라고 두지 않는다. 현실의 X와 A는 같은 시장 부족에 영향을 받을 수 있다. 예를 들어 수요 폭증시 추가 슬롯이 가장 필요하지만 그 때 승인이 가장 어려우면 무조건 평균 신뢰도를 넣은 결과가 과대평가된다. 이행 실패에도 일부 비용이 나가는 계약이면 그 분기를 별도 기장한다. 예약료를 지급하기 전 신청이 거절되는 경우, 계약 승인 확률과 승인 조건부 지급 여부 역시 분리한다.

**이식 금지:** b를 Leipzig 전체 평균 정지비로 고정하거나, 트럭 한 대가 모든 부족 슬롯의 비용을 선형적으로 없앤다고 가정하지 않는다. 조립에 부품 A와 B가 함께 필요하다면 둘 중 하나만 보낸 운송의 직접 회피 손실은 0일 수 있고, 두 운송을 함께 할 때 비선형 이득이 생길 수 있다. 실제 예약 r의 가치는 기존 보고서의 전체 네트워크 장부 차분으로 대체한다. 단순식은 단위시험과 초기 예약 후보 생성용이다.

출처(문제 구조): https://doi.org/10.1016/j.ejor.2021.05.026 ; https://doi.org/10.1016/j.ejor.2022.03.036 . 위 식·수치는 본 보고서의 명시된 가정 하 도출.

### 1.3 정보의 가치와 백업 보존의 비용

[제안/도출] 상태 s, 현재 정보 I, 가능한 실행 대안 a, 미래 신호 Y, 같은 실행 가능 집합을 가정한 총비용 C(a,ω)에서 무료 정보의 가치:

$$
EVSI=\min_a E[C(a,\omega)\mid I]-
E_Y[\min_a E[C(a,\omega)\mid I,Y]\mid I]\ge0.
$$

조건부 기대값의 반복법칙으로 얻는 부등식이다. 하지만 견적을 기다리는 행동은 무료 정보가 아니다. 경과 시간 τ로 인해 재고 소진, 도크 마감, 운전시간 여유 감소, 자가차량의 다른 배차가 발생한다. 상태전이와 선택집합도 달라진다. 따라서 EVSI≥0만으로 기다림이 유리하다고 결론내리지 못한다. 견적 조회를 하는 동안 자가차량의 대체 운행을 보류하는 옵션도 값을 매긴다. 정보 수집의 기대 편익이 (조회비 + 보류로 잃은 타 배송 가치 + 지연 손실)보다 커야 정보 수집 자체가 이득이다. 용량이 보존되지 않는 무료 조회는 다른 대안의 상실을 반영해야 한다.

제조조달 연구의 수요 확인 전/후 행사 구조가 직접적인 착안점이다: https://doi.org/10.1016/j.ejor.2022.03.036 . 현재 사용자 사례에서 실제 견적 응답 지연과 자가차량 보류 가치의 실측은 not found.

## 2. 클라우드 컴퓨팅: 2021–2026 실제 제품의 비보장·예약 시장

### 2.1 최근 제품 변화와 자동차 운송에의 대응

AWS는 실제 용량시장을 운영하는 사례로서 유용하지만 공급자 자체 문서이며 외부의 인과 실증은 아니다.

| 발표일/자료 | 확인된 동작 | TAKT로 이전할 구조 |
|---|---|---|
| AWS, 2021-10-27, Introducing Amazon EC2 Spot placement score. https://aws.amazon.com/about-aws/whats-new/2021/10/amazon-ec2-spot-placement-score/ | 희망 수량·장비 속성·지역·시각을 반영한 1~10의 가용성 추천 점수, 최고 점수도 충족 보장 없음 | 요청별 수량·차종·출발 위치·시간을 명시한 가용성 신호, 점수와 수락확률을 구분 |
| Jagdeep Phoolkumar, Peter Manastyrny, AWS Compute Blog, 2022-11-15. https://aws.amazon.com/blogs/compute/introducing-price-capacity-optimized-allocation-strategy-for-ec2-spot-instances/ | 저가만 선택하는 방식과 용량만 보는 방식에 더해 가격과 용량을 함께 선택. 예시 성과 수치는 가상이라고 명기 | 합법적으로 가능한 후보 중 가격과 가용성을 동시에 고려하되, 공장 정지 위험은 별도 평가 |
| AWS, 2024-11-25, Future-dated Capacity Reservations. https://aws.amazon.com/about-aws/whats-new/2024/11/future-dated-amazon-ec2-capacity-reservations/ | 미래 시작일·최소 사용 약정기간을 넣어 예약 신청, 승인된 예약이 예정일 활성화 | 미래 계약 요청→검토→승인→활성화의 사건 분리 |
| AWS EC2 User Guide, Capacity Reservation concepts/pricing. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-concepts.html ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-pricing-billing.html | 예약 용량 중 미사용분에도 비용, 약정기간 조기 취소의 비용 가능성 | 고정 예약료/사용료/미사용료의 배타적 기장, 실제 조기해제 가능 여부 |
| AWS, 2026-09-28, future-dated reservation start postponement. https://aws.amazon.com/about-aws/whats-new/2026/09/ec2-fcr-postpone-start-date/ | 시작일 변경 때 새 시작일·최소 약정기간을 표시하는 견적을 내고 고객 수락 시 갱신; 최대 120일 사전 예약을 설명 | 기존 예약의 일방적 시간 이동 금지, 변경 견적과 수락, 새 약정 조건 필요. 해당 발표는 검색 색인 확인, 직접 열기는 캐시 오류 |

AWS의 공식 운영 지침은 저렴한 스팟이 즉시 조달되거나 필요한 총 용량을 반드시 충족한다고 보지 않으며 중단을 견디는 유연한 작업에 적합하다고 설명한다. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html .

핵심 차이: EC2 가용성 점수 문서에 따르면 점수는 요청의 설정과 시점에 종속되며, 동일 구성 및 해당 할당방식을 사용할 때 의미가 있다. 새로운 요청마다 새로운 점수를 얻도록 권한다. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-sps-works.html . 이를 USDA 1~5 수급 등급에도 적용한다면 등급은 확률이 아니라 관측시점과 요청조건이 붙은 특징량이다. 10점=100%, 5점=50% 혹은 USDA 5점=0% 같은 매핑은 모두 금지한다.

### 2.2 서로 다른 네 개의 시계

[제안] 하나의 만료값 대신 다음을 서로 분리한다.

| 기호 | 정보/단위 | 만료 또는 변경의 효과 |
|---|---|---|
| t_signal | 수급 신호 관측시각, 틱 | 오래된 점수 재조회; 실제 보장 없음 |
| t_quote_exp | 견적 가격/조건의 만료시각, 틱 | 만료 뒤 신규 요청 금지 또는 재견적; 계약에서 이미 접수한 요청의 효력 별도 |
| t_response | 수락·거절 또는 응답 마감, 틱 | 자가 보존 여부·재탐색·timeout 사건 |
| [t_start,t_end] | 물리적 용량 약정 유효구간, 틱 | 확정 용량을 이용할 수 있는 시간대, 이후 취소/해제·변경 조건 |

변경 요청은 원 계약 ID, 변경 요청시각, 신규 견적 ID, 새 약정 유효구간, 취소/변경료, 수락 결과를 연결해 두 번 예약하지 않는다. 견적 만료와 조달 실패는 동일 사건이 아니다. 구체적인 자동차 견적 시효와 변경료는 not found. 구조의 출처: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-sps-works.html ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-concepts.html ; https://aws.amazon.com/about-aws/whats-new/2026/09/ec2-fcr-postpone-start-date/ .

[제안/도출] 과거 로그가 충분하면 응답시간과 거절을 통합한 이산 경쟁 사건 모델을 쓴다. 요청 접수 이후 u틱에 아직 미결일 조건부 수락 위험률 h_A(u), 거절 h_R(u), 기타 최종 종료 h_X(u)(각각 무차원, 합≤1)를 정의한다. 정책이 기다리기로 정한 마감 δ까지의 수락확률은

$$
S(u)=\prod_{v=1}^{u}[1-h_A(v)-h_R(v)-h_X(v)],\qquad S(0)=1,
$$

$$
p_{\rm deadline}(\delta)=\sum_{u=1}^{\delta}S(u-1)h_A(u).
$$

S(δ)는 그때까지 미응답일 확률이며 해당 정책에서는 timeout 처리한다. 이 식은 위험률의 정의에서 나오는 이산 확률 항등식이지 특정 AWS 모델이라고 주장하는 것이 아니다. 관측 시스템 오류로 로그가 끝난 요청은 자동 거절이 아니라 관측 검열로 처리하며, 실제 정책 마감과 구분한다. 마감 후 수락은 이미 취소된 요청을 재활성화하지 않도록 계약 규칙을 적용한다. 계수 및 분포의 자동차 보정값은 not found. 기초 버전에서는 응답시간과 범주별 분기 경험분포로도 구현 가능하다.

### 2.3 분산과 중복 조달

[제안] AWS의 용량 풀 다양화에서 업체 이름의 다양성이 아닌 실제 물리 용량의 다양성이라는 아이디어를 가져온다. 화주가 여러 브로커에게 조회해도 하나의 기사가 같은 트럭으로 동시에 두 배송을 할 수 없으므로, capacity_pool_id, vehicle_class, origin_zone, pickup_window, resource_id를 분리한다. 한 업체가 여러 브로커의 응답을 제공할 수 있으면 같은 용량 풀에서 하나의 확정만 허용한다.

설명용 수학 예: 동일 조건으로 두 브로커의 수락 사건 A,B, 각 확률 0.6인 가상 예에서는 P(A∪B)=1.2−P(A∩B), 따라서 가능한 범위는 [0.6,1]이고 독립인 경우에만 0.84다. 같은 차량 풀을 완전히 공유하면 0.6일 수 있다. 수락확률 합은 실제 적재 보장이 아니다. AWS의 여러 풀 다변화 원칙: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html . 가상 수치는 이산 확률의 포함배제 법칙 예시다.

**이식 금지:** 클라우드의 중단 가능한 작업을 완성된 자동차 부품 운송에 그대로 적용하지 않는다. 이미 적재된 화물은 다른 차량에 즉시 복제하거나 지역을 마음대로 옮길 수 없다. 중간 인계, 상하차, 물리적 재고 일관성, 도크·안전 제약을 별도 승인해야 한다. 클라우드 할인율, 1~10 점수의 확률, 약정기간은 자동차 파라미터가 아니다.

## 3. 전력시장: 예약이 확정되어도 실물이 없을 수 있다

[사례] PJM의 공개 정산 지침에서는 비상시 약정 자원의 기대 이행과 실제 이행을 비교하여 미이행 부담금 및 초과 이행 크레딧을 적용한다. https://www.pjm.com/markets-and-operations/billing-settlements-and-credit/guide-to-billing.aspx .

[실증·한정] PJM, Winter Storm Elliott Event Analysis and Recommendation Report (2023-07-17)는 2022-12-23~25 폭풍 중 최대 약 47,000 MW의 발전 강제정지와 발전기 정지의 92%가 1시간 이내 사전 통보였음을 보고한다. 초기 미이행 부과금 추산 약 18억 달러. 이는 특정 전력시장의 기상 공동충격 사례로서 예상 용량과 실제 용량의 차이를 보여준다. https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf .

[사례] PJM의 2023-12-20 정산 FAQ는 FERC 승인 합의로 일반적인 미이행 부과액을 31.7% 줄이고 약 12.5억 달러로 추산했으며 실제 초과 이행 크레딧은 회수에 달려 있음을 설명한다. 최초 부과액과 최종 현금 회수를 구분할 필요가 있는 실제 사례다. https://www.pjm.com/-/media/DotCom/markets-ops/winter-storm-elliott/ferc-settlement-faq.pdf ; https://www.pjm.com/markets-and-operations/winter-storm-elliott . 두 PDF는 추출 텍스트를 확인했으나 페이지 화면 캡처가 캐시 오류였다. 전력시장 전체에 일반화하지 않는다.

[제안] 자동차의 firm 계약을 평가하기 위한 별도의 측정 정의:

$$
shortfall_{\ell t}=(q^{committed,eligible}_{\ell t}-q^{performed}_{\ell t})_+,
$$

$$
C^{net}_{\rm failure}=C_{\rm paid}+C_{\rm fallback}+C_{\rm line/late}
+C_{\rm admin}-R_{\rm recovered}.
$$

q는 약정 조건에 맞는 슬롯 또는 적합 운송량(같은 단위); 면책·화주 귀책을 포함한 eligible 정의는 계약에 따른다. C는 서로 중복되지 않는 실제 비용; R_recovered는 실제 회수되거나 판정 계약에서 인정한 확정 채권만이다. penalty_assessed, penalty_disputed, penalty_collected를 구분한다. 돈을 돌려받아도 부품이 도착하거나 OTIF가 회복된 것은 아니다. 지급된 벌칙이 상대방에게도 비용이라는 이유로 공장 내부 장부를 두 번 차감하지 않는다. 계약상 취소 보상과 정지 손실 보전은 다를 수 있다. 자동차 실제 면책, 위약액, 지급·회수율: not found.

전력시장 예비력의 MW, 실시간 가격, 법정 부과 방식은 자동차 트럭 단위로 전환할 수 없다. 이전할 것은 약정의 실물 적격성 검증·공동 고장 시험·정산 차이의 계측이다. 공개 PJM 자료는 급변 스트레스 테스트의 구조를 지지할 뿐 자동차 폭풍시 거절률을 제공하지 않는다.

## 4. 타 산업 물류와 경제학: 가격이 수락률을 바꿀 수 있는가

### 4.1 음료 제조사의 가격연동 계약

[실증·한정/모형 예측] Vikas Chandra, Maksat Taibek (2022), Dynamic Approach to Freight Transportation Pricing, MIT Supply Chain Management capstone. 음료 제조사 사례의 2019–2021년 거래자료에 로지스틱 회귀로 가격연동 계약을 모사했다. 저자들은 수락률 2% 개선 예측과 비용 4% 증가를 보고했다. 공개 요약은 2%의 정확한 절대/상대 분모를 구분하지 않으므로 2%p로 변경해 인용하지 않는다. 이는 실제 무작위 계약 실험의 효과가 아닌 모형 예측이다. https://ctl.mit.edu/publications/dynamic-approach-freight-transportation-pricing ; https://hdl.handle.net/1721.1/142930 .

TAKT로의 이전은 운임 인상 자체를 절감으로 보지 말고, 인상으로 수락·납품·다른 배송이 바뀌는지를 평가하는 것이다. 스팟 시세 대비 상대 제안가 z/m, 사전 요청 여유시간, 차종, 픽업 위치, 상대 계약 이력, 해당 시각 가용량을 특징량으로 기록할 것을 제안한다. 로짓은 예시:

$$
p_\theta(A\mid x,z)=\sigma(\beta_0+\beta_1\log(z/m)+\beta^\top x),\qquad
\sigma(v)=\frac{1}{1+e^{-v}}.
$$

m은 그때 관측 가능한 비교 시장가(견적과 같은 단위, 양수), x는 가격 외 특징량(단위 변환/정규화 기록), β는 학습 계수, A는 요청 마감 내 수락. z와 m이 누락된 경우 로그 비율을 계산하지 않는다. 해당 수식은 TAKT 후보이며 MIT 연구의 실제 회귀계수를 복제하지 않았다. 견적이 제시된 뒤 화주가 가격을 선택할 권리가 없는 시장이면 z는 관측변수이지 조절 레버가 아니다. β1을 양수로 강제하거나 인과적으로 해석할 자동차 실증은 not found.

### 4.2 가격 의존 수락의 구매 상한: 기존 임계식을 일반화

[제안/도출] 기존 보고서는 특정 견적에서 성공시 편익과 성공확률이 고정일 때 구매 상한을 도출했다. 가격 조절이 가능한 시장에서는 확률도 가격에 따라 바뀔 수 있으므로 단순 상한을 전역 최적가로 쓰면 안 된다. 한 건의 단순 모형에서 g(z)=p(z)q(z)는 제안 z에서 마감 내 수락 및 적격 이행의 결합확률, B는 성공 분기의 견적 제외 장부상 편익, D는 실패 후 즉시 자가 대안 대비 추가손실, k는 공통 조회비라 하자(모두 비용단위/건, B,D 고정 가정).

$$
G(z)=g(z)(B-z)-(1-g(z))D-k
=g(z)(B+D-z)-D-k.
$$

자가 대안을 이기려면 G(z)>0. 미분 가능한 연속 제안가에서

$$
G'(z)=g'(z)(B+D-z)-g(z).
$$

내부 극대점의 필요조건은 g'(z)(B+D-z)=g(z). 따라서 더 높은 운임으로 성공 확률이 올라갈 수 있다 해도 그 한계편익이 추가 지급을 넘는 구간에서만 인상한다. g가 가격과 무관하면 G'(z)=-g(z)≤0이고 가능한 동일 서비스의 최저가가 유리하다. 실제 가격후보가 이산이면 미분 대신 후보별 G를 비교한다. D가 가격·취소료·응답시간에 의존하거나 선택지별 성공 가치가 다르면 전체 분기 기대비용식을 사용한다. g의 관측 상관을 가격의 개입 효과로 착각하면 안 된다. 도출의 착안점: https://ctl.mit.edu/publications/dynamic-approach-freight-transportation-pricing . 실제 자동차 g'(z): not found.

### 4.3 컨테이너 해운의 중개 계약과 시장 국면

[실증·한정] Pierre Cariou, Haiying Jia, François-Charles Wolff (2025), Price discrimination between freight forwarders and carriers: Evidence from the container shipping industry, Transport Policy 170, 1–11. 2018–2023년 약 150만 거래를 분석한 논문의 초록은 직접 화주 협상 대비 포워더의 단기 계약 5% 프리미엄, 장기 계약 3% 할인 및 2021–2022년 단기 프리미엄 최대 18.1%를 보고한다. 비교가능 계약 매칭으로 결과를 확인했다는 저자 보고다. 데이터는 비공개이며 해당 해운 표본의 결과다. https://doi.org/10.1016/j.tranpol.2025.05.005 ; 미국 교통연구위원회 서지/초록 https://trid.trb.org/View/2554336 . 발행사 전문 직접 열기 403.

[제안] 외부차량의 구매 인터페이스에는 direct carrier, broker, dedicated carrier, 중복 중개 풀을 구분하고 계약 기간/가격 기준/물리 서비스 조건을 기록한다. 계약 길이와 중개 여부에 따른 가격의 상호작용을 검증할 수 있으나 해운 5%·18.1%를 자동차 긴급운임 할증으로 쓰는 것은 금지한다. 포워더가 비싸다는 일반법칙으로 해석할 수 없고 원 연구도 장·단기 결과가 다르다. 2021–2026 대상 자동차 OEM별 중개 수수료, 지불의 인과적 수락 탄력성, 예약 취소 이력: not found.

## 5. 2021–2026 공개 가격·비용·가용성 증거의 추가 비교

기존 보고서의 USDA 냉장 농산물 범위와 ATRI 항목별 비용표를 재복제하지 않는다. 대신 세 시계열의 서로 다른 모집단과 데이터 생성 방식, 최신 독립 운송시장 예시를 비교한다.

### 5.1 DAT의 일반 운송 차종별 차이 — 농산물 이외의 교차 점검

[실증·한정] DAT Freight & Analytics의 공개 2026-01-14 및 2026-02-13 발표에서 얻은 미국 중심의 북미 시장 월별 평균(USD/mile). DAT는 스팟 벤치마크에 250마일 이상 운송의 송장 자료를 사용한다고 설명한다. 아래 수치의 범위는 서로 다른 차종 및 두 월 평균의 범위이지 개별 견적 분포/표준편차가 아니다.

| 기간 | van 스팟 / 계약 | reefer 스팟 / 계약 | flatbed 스팟 / 계약 |
|---|---:|---:|---:|
| 2025-12 | 2.29 / 2.46 | 2.69 / 2.79 | 2.53 / 3.05 |
| 2026-01 | 2.32 / 2.48 | 2.81 / 2.81 | 2.85 / 3.04 |

출처: https://www.dat.com/company/news-events/news-releases/dat-spot-truckload-rates-surged-in-december-despite-small-gains-in-freight-volume ; https://www.dat.com/company/news-events/news-releases/dat-january-truckload-freight-rates-show-resilience-amid-winter-disruptions .

도출 예시: 2025-12 van 스팟과 계약의 월평균 차이는 -0.17 USD/mile, 2026-01 reefer 차이는 0이다. 이는 가격 급등이 나타난 월에도 스팟이 모든 계약보다 비싸다고 단정할 수 없음을 보여준다. 두 평균의 분모가 다른 시장표본일 수 있어 동일 화물의 선택효과가 아니며, 거절된 가격은 송장 자료의 가격 통계에서 관측되지 않는다. 두 발표의 TVI 전월 수치는 개정/집계 변경 가능성이 있고 2025-12 발표 수치와 2026-01 발표의 전월비를 강제로 역산해 맞추지 않는다.

DAT Trendlines의 load-to-truck ratio 정의는 게시 화물 수 / 게시 트럭 수다. https://www.dat.com/Trendlines . 이는 시장 수급의 한 신호이지 요청 수락건수/전체 요청건수가 아니다. 같은 차량·화물이 반복 게시되는 경우와 데이터 참여 업체 범위가 중요하므로 고유 실물 차량 확정량으로 해석하지 않는다. 주별·차종별 트럭 게시 및 화물 게시 변화도 함께 보되 월평균을 30초마다 새로운 관측인 것처럼 확장하지 않는다. DAT 원시 송장·거절 데이터의 무료 전체 다운로드: not found.

### 5.2 USDA 시드의 재확인 — 무엇을 관측했는가

[확립·기관 정의] USDA AMS Agricultural Refrigerated Truck Quarterly Datasets는 신선 농산물 냉장 트럭의 주간 보고를 집계해 지역/거리별 분기 운임, 출발지-도착지 분기 운임, 품목별 주간 가용성 등을 제공한다. 수급은 1 surplus, 2 slight surplus, 3 adequate, 4 slight shortage, 5 shortage의 순서척도다. 스팟 운임은 주로 48–53피트 트레일러 단일 목적지 운송, 브로커 수수료 포함이며 추가 경유·하역 등은 별도 조건이다. https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets .

주간 자료와 분기 자료의 서로 다른 목적:
- 주간 저가/고가 및 수급: 충격 재생용 원시 관측 단위의 후보. 고가-저가를 개별 거래 분산·수락률로 해석하지 않는다.
- 분기 출발지-도착지/거리 평균: 장기 기준과 방향 교차검증용. 주간 충격을 분기 평균으로 재구성할 수 없다.
- 물량: 관측 가능한 품목 이동 집계이지 전 차량 용량이나 전체 운송 요청 수가 아니다.

공식 자료: https://www.ams.usda.gov/services/transportation-analysis/agrtq/archive (2021~2025의 분기와 2026 1분기 항목 확인); https://www.ams.usda.gov/services/transportation-analysis/agrtq (조회 색인에서 최신 표기가 2026 1분기); https://agtransport.usda.gov/Truck/Refrigerated-Truck-Rates-and-Availability-Latest-W/25pi-t6xr ; https://www.ams.usda.gov/content/new-agricultural-refrigerated-truck-quarterly-now-available . USDA 기관 페이지 직접 열기 403, 기관 검색 색인의 정의 및 기존 보고서의 확인 내용을 대조했다. 전체 xlsx/API 역사자료를 이 조사에서 다운로드·계산하지 않았다.

[제안] 동일 주차·동일 노선/품목에 실제 범위 L_w,U_w가 있는 경우 상대 관측 폭 W_w=2(U_w−L_w)/(U_w+L_w)(양수 운임에 한함), 실제 과거 중심가격 r_w가 있는 경우 훈련기간의 중앙값 대비 r_w/median_train(r) 등을 별도 저장한다. W_w는 무차원 범위 지표이며 변동계수·표준편차·분위수가 아니다. L_w,U_w 사이에 균등분포를 가정하는 것은 별도 가상 민감도 팔이지 USDA의 통계 추정이 아니다. 분모가 없거나 무효이면 NA. 이 방법으로 얻은 전 기간 실제 W_w 값과 분위수는 not found/not computed.

### 5.3 ATRI 비용의 연도 폭과 운임 비교의 함정

[실증·한정] ATRI의 2022~2026년 연차 발표에서 확인된 조사대상 운송사 평균, 명목 USD/운행 mile. 이것은 기업별 최소/최대 원가 범위도, 특정 자동차 공장의 추가 차량 단가도 아니다. 최근 5개 관측연도 평균값의 범위는 1.855–2.336 USD/mile이다.

| 원가 발생연도 | 전체 평균 USD/mile | ATRI 발표 |
|---|---:|---|
| 2021 | 1.855 | https://truckingresearch.org/2022/08/atris-newest-operational-costs-research-documents-costliest-year-ever-in-trucking/ |
| 2022 | 2.251 | https://truckingresearch.org/2023/06/atris-newest-operational-costs-research-details-spikes-in-equipment-wage-and-total-costs-in-trucking/ |
| 2023 | 2.270 | https://truckingresearch.org/2024/06/new-atri-research-industry-costs-increased-more-than-6-percent-during-freight-recession/ |
| 2024 | 2.260 | https://truckingresearch.org/2025/07/new-atri-report-shows-trucking-profitability-severly-squeezed-by-high-costs-low-rates/ |
| 2025 | 2.336 | https://truckingresearch.org/2026/07/new-atri-report-details-accelerating-costs-and-low-profitability-despite-cuts/ |

2021·2022년에 대한 추가 앵커를 넣은 이유는 최근 수년의 비용 급등과 이후 원가·운임의 다른 움직임을 분리하기 위해서다. ATRI 2026 발표에서 연료 제외 2025 평균 1.854 USD/mile도 확인했다. ATRI 공식 보고서 목록: https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ . 일부 직접 열기는 403, 발행기관 색인에 나타난 공식 발표의 수치만 사용했으며 2026 보고서 전문은 확보하지 않았다.

[제안] DAT 2.32 USD/mile(2026-01 van 운임 평균)와 ATRI 2.336 USD/mile(2025 운송사 비용 평균)의 단순 차이를 자가차량 절감이나 운송사 적자라고 계산해서는 안 된다. 운임과 비용의 분모, 유상·빈 주행, 표본, 시점, 차종, 수수료, 연료할증 처리의 차이를 통일해야 하기 때문이다. 운행 비용을 구하는 자체 장부 예시는

$$
C^{\rm own,avoidable}=c_d(d_{\rm loaded}+d_{\rm empty})+c_t t_{\rm paid,incremental}
+C_{\rm toll}+C_{\rm extra\ maintenance}.
$$

c_d는 거리별 연료·마모 중 중복 없는 비용단위/km, c_t는 실제 추가 지급 노동비/틱, d는 km, t는 틱. 이미 고정 약정된 인건비·감가는 회피된 부분만 포함한다. 외부 운임은 실제 청구된 총액에 맞추고, 별도 장부에서 예약 고정비 및 미사용·취소 비용을 대사한다. 기존 보고서의 기회비용 계산을 그대로 사용한다. ATRI 평균을 이 식의 각 계수로 분할해 넣는 것은 자료가 없으면 금지한다.

### 5.4 모집단 간 전이 금지표

| 자료 | 관측 대상 | 가능 | 불가 / not found |
|---|---|---|---|
| USDA | 냉장 농산물 spot 범위와 수급등급 | 계절·급등·부족의 결합 충격 스트레스 | 자동차 절대 운임, 실제 RFQ 수락확률 |
| DAT | 북미 일반 TL 장비별 송장 평균과 게시 수급 | 차종별 차이·월간 변동 비교 | 자동차 특정 노선의 단거리 긴급 견적·취소 위약 |
| ATRI | 미국 참여 운송사 운영비 | 회계 항목과 연도별 비용 변화의 체크 | BMW/Škoda/Toyota/Hyundai 보유차량의 실제 회피 가능한 비용 |
| MIT 음료 제조사 | 특정 화주 거래 기반 모델 | 가격연동·촉박한 요청의 효과 검증 가설 | 자동차 수락탄력성 |
| 해운 | 컨테이너 운임 계약 거래 | 중개·계약기간·시장상태 세분화 가설 | 자동차 중개 할증률 |
| AWS/PJM | 컴퓨팅 용량/전력 약정 | 예약 승인·변경·미이행·공동 장애 구조 | 자동차 서비스 수준, 수수료, 가격·거절 분포 |

출처: https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://www.dat.com/Trendlines ; https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ ; https://hdl.handle.net/1721.1/142930 ; https://doi.org/10.1016/j.tranpol.2025.05.005 ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-concepts.html ; https://www.pjm.com/markets-and-operations/winter-storm-elliott .

## 6. 제어와 강건 OR: 매 틱의 최소 기대비용이 전체 판의 최선은 아니다

### 6.1 확률 모델예측제어(MPC)와 거절 이후 실행 가능성

[연구] Maico H. W. Engelaar, Sofie Haesaert, Mircea Lazar (2023), Stochastic Model Predictive Control with Dynamic Chance Constraints, arXiv:2305.19262(확인한 판본은 프리프린트). 선형 이산시간·가산 확률 교란 시스템에서 동적 확률 제약을 다루며 재귀적 실행가능성과 폐루프 제약 만족을 보인다. https://arxiv.org/abs/2305.19262 . 자동차 네트워크 DES와 동일한 시스템이 아니므로 그 증명을 그대로 원용할 수 없다.

[제안] 현재 상태를 x_t=(재고, 작지, 자가 일정, 기사 잔여시간, 도크 예약, 외부 요청/약정, 알려진 시장상태, 잔여예산)로 정의한다. 제어 a_t=(자가 배차, 예약/견적 요청, 유지, 행사, 취소, fallback), 관측되는 사건 ξ_{t+1}, 상태전이 x_{t+1}=F(x_t,a_t,ξ_{t+1}). 판 끝 T 이전 짧은 계획창 H에서 현재의 정보 I_t를 사용해

$$
\min_{\pi\ {\rm nonanticipative}}\;
E\left[\sum_{j=t}^{\min(t+H,T)-1} c(x_j,a_j,\xi_{j+1})
+V_{\rm tail}(x_{\min(t+H,T)})\mid I_t\right].
$$

c는 사건/틱별 비용단위, V_tail은 창 이후 비용 추정 또는 봉인된 기준정책 롤아웃. 실제 행동은 지금 실행 가능한 것만 취하고, 수락·거절·도착 사건마다 재계산한다. 시간단위 H는 틱이며 운영 입력이다. 후보에 대한 짧은 재시뮬레이션과 실제 8.6일 판 검증을 구분한다. V_tail이 미래를 알아서는 안 된다.

거절 후 다른 운송 수단이 남도록 latest_safe_fallback_tick을 계산한다. 특정 배송의 마감 d, 자가 fallback의 보수적 준비·주행·하역 시간 ℓ_O(틱)를 알고 있는 단순 모형에서는 t_latest=d−ℓ_O. 차량이 현재 다른 일을 하고 미래 자가 운행이 불가능할 수 있으면 단순식 대신 실제 자원 스케줄 실행가능성을 계산한다. 응답마감 δ는 min(계약상 유효 마감, t_latest) 이내 후보로 삼되, 외주만 유일한 대안이고 자가가 이미 불가능하면 해당 예외를 명시한다. 이때 거절의 손실을 정직하게 계산한다.

서비스 위험 제약 예:

$$
P(\text{적격 부품 묶음이 생산마감까지 준비됨}\mid I_t,\pi)\ge1-\epsilon.
$$

마감은 물류 요청 납품기한과 라인 정지 위험시점을 구분하고, ε는 사전 판정 계약으로 정한다. 차량 안전·운전시간·물리 제약은 확률로 완화하지 않는다. 가정이 맞지 않는 일반 DES에서는 재귀적 안전 보장이나 최적성 주장을 하지 않고 거절·취소 모든 분기에서 fallback의 실행 가능 여부를 검사한다. 기초 MPC 연구로부터의 응용: https://arxiv.org/abs/2305.19262 .

### 6.2 분포강건 최적화(DRO): 평균 수락률의 불확실성까지 고려

[연구] Rui Gao, Anton Kleywegt, Distributionally Robust Stochastic Optimization with Wasserstein Distance, Mathematics of Operations Research 48(2), 603–655 (online 2022, issue 2023). 경험적/명목 분포 주변 분포집합의 최악 기대값, 쌍대 재구성 및 최악 분포의 구조를 분석한다. https://doi.org/10.1287/moor.2022.1275 . 2025년 Daniel Kuhn, Soroosh Shafiee, Wolfram Wiesemann, Distributionally robust optimization, Acta Numerica 34, 579–804, https://doi.org/10.1017/S0962492924000084 는 DRO의 통계·OR·제어·기계학습 연결을 정리한 후속 종합 리뷰이다(검색 색인 초록 확인, DOI 직접 접근 실패).

[제안] 가격·부족·지연·거절·취소를 묶은 시장 블록 ξ의 명목 경험분포 \hat P_N, 적절히 정규화한 거리 d, 모호성 반경 ρ를 사용한다. 표준 Wasserstein-1 정의:

$$
W_1(P,Q)=\inf_{\gamma\in\Pi(P,Q)}
\int d(\xi,\xi')\,d\gamma(\xi,\xi').
$$

Π(P,Q)는 주변분포가 P,Q인 결합분포의 집합. d의 연속 가격/시간과 범주 거절·수급에 대한 스케일을 문서화한다. 이를 사용한 후보 문제:

$$
\min_{\pi\in\mathcal F}\sup_{P:W_1(P,\hat P_N)\le\rho}
E_P[C^\pi],\qquad
\inf_{P:W_1(P,\hat P_N)\le\rho}P(G^\pi\ge G_{\min})\ge1-\epsilon.
$$

C^\pi는 종단 진단을 포함한 동일 장부 비용, G^\pi는 사전 정의한 서비스 지표, \mathcal F는 법적·물리 실행가능 정책 집합이다. 두 번째 제약은 선택 후보이며 실제 보류 시험을 대체하지 않는다. 현실 비용차이를 최악 분포에서 계산할 때는 같은 외생 시장 아래 두 정책을 비교한 차분 D^\pi=C^\pi−C^{baseline}도 사용할 수 있다. 비용의 최악 차이와 각 정책 최악 비용의 차는 일반적으로 다르므로 명시적으로 선택한다.

실용적 첫 구현은 복잡한 Wasserstein 최적화 대신 훈련/검증 주차에서 공동 가격·거절·지연 시나리오 묶음을 만들고 각 시나리오에서 후보의 손익 경계를 보고하는 것이다. 반경 ρ와 확률 경계는 훈련 자료의 지지도 및 검증에 따라 고정한다. 임의 반경을 넣고 신뢰도 95% 보장이라고 광고하면 안 된다. 자동차 ρ나 최적 분포집합은 not found. 데이터가 없는 시나리오는 스트레스 가정이라고 표시하고 실제 시장 확률이라고 주장하지 않는다.

### 6.3 2026년 조건부 처방 분석: 상태의 부가정보를 사용

[연구] Yijie Wang, Prateek R. Srivastava, Grani A. Hanasusanto, Chin Pang Ho (2026), On Data-Driven Prescriptive Analytics with Side Information: A Regularized Nadaraya–Watson Approach, Manufacturing & Service Operations Management 28(3), 841–859. 관측 공변량에 조건부인 확률 최적화에서 커널 회귀와 정규화/편차이론을 이용해 표본외 성능을 다룬다. https://doi.org/10.1287/msom.2024.0997 . 발행사 HTML 초록 확인.

[제안] x는 현재 시장, 요청 특성, 합법적 자가 여유, 도크 및 재고 관련 정보, 훈련 블록 (x_i,ξ_i)에 대해 단순 조건부 가중치 예:

$$
w_i(x)=\frac{K_h(x-x_i)}{\sum_{j=1}^{N}K_h(x-x_j)},\qquad
\hat E[C(a,\xi)\mid x]=\sum_i w_i(x)C(a,\xi_i).
$$

K_h≥0, h는 특징 스케일의 대역폭, 분모 양수 조건, 합 w_i=1. 유효 지지 표본 크기 n_eff=1/Σ w_i²(정규화된 가중치의 집중도 진단, 독립 표본수 보장 아님)를 표시한다. 분모 0, 신규 지역, 관측된 범위를 크게 벗어난 급등, 요청 유형에 대해 유효 지지가 부족하면 무리한 보간 대신 기준 정책 또는 명시된 스트레스 평가로 돌아간다. 이 식은 Nadaraya–Watson의 단순 응용으로 원 논문의 정규화 보장 전체를 복제하는 것이 아니다. 서로 다른 나라의 노선·차종·계약을 유사하다고 무조건 합치지 않는다. 자동차 실제 학습 자료가 없으므로 h, n_eff 기준은 not found/미정이다.

## 7. 기계학습: 예측 정확도가 아니라 실제 의사결정 손실

[연구] Adam N. Elmachtoub, Paul Grigas, Smart “Predict, then Optimize”, Management Science 68(1), 9–26 (online 2021, issue 2022), https://doi.org/10.1287/mnsc.2020.3922 ; Heyuan Liu, Paul Grigas (2021), Risk Bounds and Calibration for a Smart Predict-then-Optimize Method, NeurIPS 34, https://papers.neurips.cc/paper_files/paper/2021/hash/b943325cc7b7422d2871b345bf9b067f-Abstract.html . 예측오차가 아니라 예측이 유도한 최적화 결정의 손실을 사용하며, 특정 선형 목적/실행가능집합에서 SPO 및 대리손실의 위험 보장을 연구한다.

원래 선형 목적 맥락의 SPO 손실 정의를 쓰면, 비용벡터 c, 예측 \hat c, 최적해 w^*(c)∈argmin_{w∈S}c^\top w에 대해

$$
\ell_{\rm SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c)\ge0.
$$

여기서 c^\top w는 같은 비용단위의 최적화 목적이다. 이 형태는 예측이 달라도 같은 최적 결정을 내리면 손실이 0이다. 출처: https://doi.org/10.1287/mnsc.2020.3922 .

[제안] TAKT에서는 선형 비용벡터가 아니라 배차·재고·거절에 의해 바뀌는 DES를 쓰므로, 훈련 중 결정 손실의 지표는 같은 외생 시나리오의 실행 장부 차분으로 만들 수 있다. 비교 후보집합과 정보경계가 동일한 기준 정책 π_ref에 대해

$$
D_i(\theta)=C_i(\pi_\theta)-C_i(\pi_{\rm ref}).
$$

π_ref가 동일 정보로 제한된 단순 기준 정책이면 D_i는 음수일 수 있다(엄밀한 비음수 SPO regret가 아님). 실현 미래를 모두 안 최적 선택과 비교한 비음수 regret를 보고할 수도 있으나 그것은 낙관적 오라클과의 거리일 뿐 실행 정책이 아니다. 예상 편익으로 장부를 차감하지 않는다. 미완료 주문을 감추는 비용은 훈련 목적에서도 제거 또는 종단 진단한다.

기초 단계에는 복잡한 신경망보다 검증 가능한 가격/응답/수락 분포와 기준 정책 비교가 적합하다. 예측 정확도만 보는 모형, 의사결정 손실을 고려한 모형을 별도 팔로 평가한다. 높은 AUC라도 고비용 임박 화물에서 확률이 과대평가되면 정책이 나쁠 수 있다. 따라서 Brier 점수·신뢰도 표와 함께 실제 장부 차분·OTIF 차분·최악 주차를 기록한다. Brier 정의: n^{-1}Σ_i(p_i−A_i)^2, A_i∈{0,1}은 실제 요청의 마감 내 수락. 이를 주문 마감·가용량·가격 구간별로 분해한다. Brier의 기존 설명은 일반 보고서 §2.4에 있으며 추가 제안은 비용가중 검증이다. SPO/SPO+의 수학적 보장은 비선형 DES에 자동으로 적용되지 않는다. 실제 학습·성능 비교는 not run.

## 8. 통계·경제학의 오프라인 정책 평가: 거절을 안 보았다고 거절이 없었던 것은 아니다

### 8.1 관측 가능한 것과 선택편향

[연구] Nathan Kallus, Xiaojie Mao, Kaiwen Wang, Zhengyuan Zhou (2022), Doubly Robust Distributionally Robust Off-Policy Evaluation and Learning, ICML 2022, PMLR 162, 10598–10632. 관측된 정책의 로그로 새로운 정책을 평가할 때 환경 분포 이동 및 추정 성능을 다루며 KL 모호성 집합에 대한 이중강건 알고리즘을 제안한다. https://proceedings.mlr.press/v162/kallus22a.html . Vitor Hadad, David A. Hirshberg, Ruohan Zhan, Stefan Wager, Susan Athey (2021), Confidence intervals for policy evaluation in adaptive experiments, PNAS 118(15), e2014602118, https://doi.org/10.1073/pnas.2014602118 ; https://pubmed.ncbi.nlm.nih.gov/33876748/ . 적응적으로 수집한 자료에서 단순 평균과 역확률 가중 평균의 추정·추론 문제를 분석하고 가중 방법을 연구한다.

[제안] 과거 화주가 저가 견적만 골라 요청했다면 고가 견적의 수락·취소·실제 배송은 관측되지 않는다. 반대로 급한 화물만 비싸게 요청했다면 가격과 거절의 상관은 촉박함 등 혼란 요인의 영향일 수 있다. 관측 레코드를 네 종류로 구분한다.

| 관측 | 수락률 학습에서의 처리 |
|---|---|
| RFQ 요청 안 함 | 견적/수락 반사실 없음, 0으로 채우지 않음 |
| RFQ 요청, 유효 견적 없음 | 조회 성공률 분모 포함; 이후 tender 수락률 분모와 별개 |
| 유효 견적, tender 안 함 | 잠재 수락 미관측; 선택된 액션의 확률과 이유 보존 |
| tender 실행 | 요청 마감 내 수락, 거절, 무응답, 취소, 완료를 각 상태로 계측 |

요청 확률과 carrier의 수락확률은 다르다. 전자는 화주의 정책 μ(a|x), 후자는 P(A=1|x,a). 데이터에 확률적으로 결정한 액션의 선택확률이 실제 기록되어 있지 않다면 추정의 한계를 보고한다. 확률적 탐색을 실제 공장에 도입하는 것은 사전 안전·승인이 필요하며 연구의 제안이 승인된 운영행동은 아니다.

### 8.2 IPS 및 DR — 사용할 수 있는 범위

[확립/연구] 문맥적 밴딧의 1단계 로그 (x_i,a_i,y_i), μ(a|x) 기존 정책의 행동확률, π(a|x) 평가할 정책, y_i 결과(여기서는 관측 비용), \hat m(x,a) 조건부 비용 예측에 대한 기본 추정량:

$$
\hat V_{\rm IPS}(\pi)=\frac1n\sum_i\frac{\pi(a_i|x_i)}{\mu(a_i|x_i)}y_i,
$$

$$
\hat V_{\rm DR}(\pi)=\frac1n\sum_i\left[
\sum_a\pi(a|x_i)\hat m(x_i,a)+
\frac{\pi(a_i|x_i)}{\hat\mu(a_i|x_i)}(y_i-\hat m(x_i,a_i))\right].
$$

정의 및 관련 방법: https://proceedings.mlr.press/v162/kallus22a.html ; https://doi.org/10.1073/pnas.2014602118 . IPS는 평가 정책이 선택하는 행동의 기존 선택확률이 양수이고 적절한 일관성/교환가능성 및 기록 정확성 등이 성립해야 한다. DR도 지지 부족이나 관측되지 않은 혼란을 마술처럼 해결하지 않는다. 추정된 확률이나 비용 모형의 오차, 주차 분포 이동, 매우 작은 μ는 주의가 필요하다. 가중치의 최대값, 0 지지 구간, 유효 표본수 (Σ_i w_i)^2/Σ_i w_i²를 진단한다. 가중치를 자르면 분산을 줄일 수 있으나 편향을 초래하므로 절단 전후와 기준을 기록한다.

**핵심 적용 한계:** 차량 하나의 배차가 다음 요청·재고·다른 배차에 영향을 주는 TAKT는 일반적으로 문맥적 밴딧이 아니다. 한 건의 y에 전체 판 비용을 넣고 위 공식을 여러 번 합산하면 중복된다. 한 단계 견적/응답 모형의 검증 또는 적절한 의사결정 단위의 진단에만 이용한다. 전체 정책 가치는 동일 상태에서 실제 시뮬레이션 분기 및 보류 주차의 전체 판 실행으로 측정한다. 실제 RFQ 정책의 propensity 로그, 무작위 가격 실험, 비선견 반사실 배송 자료: not found. 이에 따라 오프라인 로그만으로 전체 정책의 인과적 ROI를 주장하지 않는다.

### 8.3 2024–2026 conformal risk control: 위험 기준도 검증하되 보장 범위 제한

[연구] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster (2024), Conformal Risk Control, ICLR 2024, https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 원문 https://arxiv.org/abs/2208.02814 . 교환가능한 유계 단조 손실에 대한 위험제어 방법. 손실 L_i(λ)이 λ에 대해 비증가하고 상한 B가 있을 때, n개의 교정 표본에서 \hat R_n(λ)=n^{-1}ΣL_i(λ)라 두고 다음 보수적 기준의 λ를 찾는 방식이다.

$$
\hat\lambda=\inf\left\{\lambda:
\frac{n}{n+1}\hat R_n(\lambda)+\frac{B}{n+1}\le\alpha\right\}.
$$

원 논문의 조건 하에서 새 교환가능 표본의 기대 손실 E[L_{n+1}(\hatλ)]≤α를 목표로 한다. 이는 모든 개별 화물·모든 시장 국면에서의 보장이나 고정된 교정자료 조건부 성공확률 보장이 아니다. α는 허용 위험, B는 유계 손실의 상한. 해가 없으면 안전한 보수적 대안 및 보류 규칙을 사전에 정한다.

[제안] 먼저 예측한 배송시각의 상측 안전 범위를 넓힐수록 지각 미포착 손실이 단조 감소하는 교정 문제를 고려할 수 있다. 반면 구매 임계값을 높일수록 전체 판 OTIF 손실이나 비용이 단조 감소한다는 보장은 없다. 자가 네트워크의 결합 및 외주 슬롯 소비 때문이며 2024년 식을 그대로 전체 판의 안전 보장으로 사용하지 않는다. 특히 인접 주차·급등기 데이터는 교환가능성에 의문이 있으므로 독립 블록 및 국면별 보류를 실시한다.

[최근 연구/미성숙] Anastasios N. Angelopoulos (2026), Conformal Risk Control for Non-Monotonic Losses, arXiv:2602.20151, https://arxiv.org/abs/2602.20151 . 비단조 손실·다차원 파라미터의 위험제어를 알고리즘 안정성 조건으로 확장하는 프리프린트다. 비단조에서 기존 방법이 실패할 수 있다는 한계를 직접 논의한다. 현재 프로젝트의 시뮬레이터 안정성과 교환가능성을 검증한 자료는 not found. 즉 2026년 연구는 향후 검토할 수 있는 방향이지 현재 배포 보증이 아니다.

## 9. 보류 주차 재생: 인접 분야에서 추가하는 시험과 기각 조건

### 9.1 시장자료와 실제 자동차 로그의 역할을 분리

[제안] 세 층을 구분한다. U=USDA 등 공개 시장의 실제 관측 주차; A=실제 자동차 내부 RFQ·응답·계약·정산 로그(현재 확보하지 못함); S=거절·취소·공동 충격의 합성 스트레스. DAT 월 지표는 독립 비교 및 장기 국면 교차 확인용이다. U 또는 DAT에는 가격의 거래 조건이 있고 A에는 자동차 조건부 수락/배송이 필요하다. S는 수락률 0/1 등 경계 시험을 만들 수 있으나 시장 빈도 추정에 사용할 수 없다. U/A의 동일 주간·지역·장비 시장 쌍을 관측하지 못했으면 상관계수는 추정하지 않는다.

권고 분할:
1. 훈련: 연속 주차 묶음, 시장별 가격 기준 및 수락/지연 모형 학습. 공표시각과 관측대상일 분리.
2. 검증: 이어지는 주차 블록, 예약량·거절 후 fallback 시간·정규화·DRO 반경·ML 임계값 선택.
3. 최종 보류: 미래 주차 및 다른 지역/차종의 블록, 계획 봉인 후 한 번만 평가. 2021–2022 부족과 2025–2026 변동을 각 시점에서 과거 데이터만 쓸 수 있는 rolling-origin 방식으로 검증하는 후보를 만들되 같은 주차를 학습과 최종 평가에 동시에 쓰지 않는다.
4. 스트레스: 모든 spot 거절, firm 일부 실패, 시장 여러 업체의 공동 부족, RFQ 만료, 취소·지연. 스트레스 난이도 및 발생 가정은 보류평가 전에 고정한다.

구체적인 주차 경계와 보류기간을 이번 조사에서 고정하지 않는다(자료 가용성, 현행 기준판 및 요구 검정력이 미확인). 8.6일 판은 두 개 이상의 주차를 걸칠 수 있으므로 실제 주차 경계와 공표 지연을 보존한다. 하나의 주차 관측을 24,780개 독립 관측으로 반복하지 않는다. 원리 근거: https://proceedings.mlr.press/v162/kallus22a.html ; https://doi.org/10.1073/pnas.2014602118 ; https://doi.org/10.1287/msom.2024.0997 ; USDA https://www.ams.usda.gov/services/transportation-analysis/agrtq/archive .

### 9.2 추가 실험 팔과 반증 가설

기존 일반 보고서의 B0/S0/S1/S2/S3/S4는 유지하고, 아래는 그 안에서 또는 별도 후보 팔로 추가하는 비교다. 새 팔을 동시에 채택했다고 가정하지 않는다.

| 후보 | 비교 방법 | 반증할 가설 |
|---|---|---|
| X-OPT | 같은 예산에서 사전 확정 슬롯+행사권 vs 사후 스팟만 | 예약료를 포함해도 사전 옵션이 부족 꼬리에서 가치를 만드는가 |
| X-WAIT | 외주 조회 중 자가 fallback 예약 vs 자가 즉시 출발 vs 외주만 대기 | 더 나은 정보가 대기 기회비용을 상쇄하는가 |
| X-POOL | 업체 이름으로 독립 추첨 vs 물리 용량 풀·공동 시장상태 | 기존 절감이 이중 용량 계산에 의존하는가 |
| X-PRICE | 가격만, 가격+가용성, 가격+가용성+장부 평가 | AWS식 동시 고려의 구조가 실제 공장 비용을 개선하는가 |
| X-MPC | 단일 배송 점수 vs 다부품 묶음/짧은 롤아웃+fallback 재평가 | 국소 기대비용이 네트워크 전체에서도 유리한가 |
| X-DRO | 명목 기대비용 vs 공동 부족 스트레스/강건 후보 | 평균 시장에서만 좋은 정책을 구별할 수 있는가 |
| X-LOG | 단순 로그 평균/선택된 요청의 수락률 vs 지지/선택편향 교정 진단 | 관측 누락을 0 또는 성공으로 처리할 때 결과가 뒤집히는가 |
| X-SETTLE | 배상 약정액 즉시 상계 vs 실제 회수 및 미결 채권 분리 | 실현되지 않은 보상이 절감으로 기록되는가 |

각 비교의 착안점: X-OPT/X-WAIT https://doi.org/10.1016/j.ejor.2022.03.036 ; X-POOL/X-PRICE https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html ; X-MPC https://arxiv.org/abs/2305.19262 ; X-DRO https://doi.org/10.1287/moor.2022.1275 ; X-LOG https://proceedings.mlr.press/v162/kallus22a.html ; X-SETTLE https://www.pjm.com/markets-and-operations/winter-storm-elliott .

예측과 실제 절감의 관계는 결정을 시도한 시각의 predicted_incremental_saving, 운송의 실제 outcome, 짝 판의 realized_cost_delta를 별개로 저장한다. 배송 완료한 건만 분석하지 않고 모든 요청·모든 종료 미완료도 포함한다. RFQ별 수락률과 OTIF의 분모를 분리한다. OTIF는 프로젝트의 정의 그대로 due date가 판 안인 모든 작지 중 마감까지 종료된 건 비율이며, 미완료 작지도 분모에 남고 성공은 아니다. 실제 OTIF와 공급망 전체 비용 이외에 미결 지각 장부의 영향을 진단한다.

### 9.3 짝 비교에서 확인할 장부·위험

[제안] 시장 블록 w, 공통 외생 시드 s마다 D_ws=C_candidate−C_baseline, ΔG_ws=OTIF_candidate−OTIF_baseline. 각 장부는 실현된 외주 청구, 취소료, 예약/미사용료, 정산·환불, 자가 실제 운행, 보유비, 정지, 지각 및 종단 상태를 포함한다. 분석 기간·분모·법규 동일. 주차 내 여러 시드는 같은 시장 관측의 반복이므로 w별 평균을 별도 출력하고 독립적 시장 블록 단위 통계 및 사전에 정한 비용상한/OTIF 마진을 따른다. 단순 쌍 t구간은 독립 반복짝에 해당할 때만 사용한다(기존 보고서 §7.3).

현행 지각비의 미완료 검열 진단은 판 끝 T, 작지 마감 d_j, 완료 C_j, 수량 q_j, 단위 지각비 r_j(비용/수량/틱)에 대해 같은 판정 정의에서 다음 누적 지각 노출을 기록한다.

$$
L^{\rm accrued}(T)=\sum_{j:\,d_j\le T}q_j r_j
[\min(C_j,T)-d_j]_+,\qquad C_j=\infty\ {\rm if\ still\ open}.
$$

이는 종료까지의 누적분이며 T 이후 완료까지의 전체 비용이 아니다. 종료 미완료의 양·잔여 공급·이미 약정된 외주비를 별도로 출력하고, 완전한 미래 잔여비용 대신 고정된 종단 진단/연장 실행을 비교한다. q_j가 부분완료별 과금되는 계약이라면 계약의 실제 단위로 재정의해야 하며 이 식을 무조건 쓰지 않는다. 본 식은 프로젝트 장부 조건의 수학적 보완이고 외부 제조업 표준이라고 주장하지 않는다.

추가적으로 가용성/가격 모델의 국면별 검증, 수락 보정도, 선택 지지, fallback 잔여시간, 공동 용량 실패, 회수되지 않은 금액을 공개한다. 사용자 기존 판정 계약의 수치 한도를 바꾸지 않는다. 통계적 유의성만으로 채택하지 않고 경제적 최소 개선 및 물리·법적 제약을 함께 확인한다.

### 9.4 즉시 기각·채택 보류를 명확히 한다

| ID | 기각 또는 보류 조건 | 구분 |
|---|---|---|
| A1 | 가격만 제시돼도 배차 가능, 거절/만료 뒤 트럭 생성, 동일 자원 이중 확정 | 구현 기각 |
| A2 | 가용성 점수 최고값을 확률 1, USDA 등급을 확률로 직접 매핑 | 구현/보정 기각 |
| A3 | 업체 수만큼 독립 성공을 가정, 공동 용량 스트레스에서 실현 불가 | 후보 기각 또는 미보정 상태로 보류 |
| A4 | 응답 대기 동안 자가 대안 소실·예약비·위약·정지·지각 비용 누락 | 구현 기각 |
| A5 | 판정 계약 충족이 무조건 수락 팔에만 존재하거나 합리적인 거절·가격 급등 보류 블록에서 소실 | 보장 의존 정책 기각 |
| A6 | 예상 절감/미회수 배상/회피되지 않은 고정비/종료 미완료로만 비용 감소 | 장부 기각, 종단 모형 수정 전 실증 보류 |
| A7 | 의사결정 당시 없었던 후속 정보 사용, 보류 주차 재튜닝, 실패주 제외 | 평가 무효 |
| A8 | 다른 산업의 계수를 OEM 실제 값이라고 주장 또는 지지 없는 가격 개입의 인과효과 주장 | 외적 타당성 미확립, 채택 보류 |
| A9 | 실제 보류 짝 비교에서 사전 정의된 비용·OTIF·새 차단 작지·법규 기준 실패 | 정책 기각 |

전부 거절 스트레스에서 항상 비용이 기준보다 낮아야 한다는 조건은 별도 판정 계약 없이는 추가하지 않는다. 단, 그 팔에서도 물리적 안전·장부 일관성·실행 가능한 fallback의 정직한 기록은 필수다. 보장 의존 및 공동 충격 근거: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html ; https://www.pjm.com/markets-and-operations/winter-storm-elliott . 선택편향·분포 이동 근거: https://proceedings.mlr.press/v162/kallus22a.html .

## 10. 무엇을 구현하고 무엇을 기다릴 것인가

| 우선순위(제안) | 증분 작업 | 검증 가능 결과 |
|---|---|---|
| 1 | 신호·견적·응답·예약 유효구간 네 시계, pool ID, 요청 미결, 예약 변경, 취소/회수 원장 | 신호 오래됨, 만료 전후, 중복 요청/확정, 보상 미회수, 스냅샷 복원 단위시험 |
| 2 | 예약의 행사권, 자가 fallback의 마지막 시각과 보류 기회비용, 재계획 | 단순 예약 공식 h=30,k=100,b=300 가상 테스트; 다부품 공동 필요 시 한계효과 및 전체 장부 대사 |
| 3 | 동일 주차·시드의 거절·취소·급등·공동 부족 재생 및 비용·서비스 판정 | 기준판 대비 실제 비용/OTIF, 미완료, 공동 시장 실패, 실현 절감 |
| 4 | 실제 RFQ 데이터가 확보되면 수락/응답 위험률, 상대 가격 및 로그 지지 진단 | 시간순 보류 보정, 가격별 반사실 식별 여부, 모형의 적용범위 |
| 5 | 데이터 충분 시 조건부 처방/DRO/MPC, 결정 중심 학습, 위험 교정의 비교 | 단순 모델보다 독립 보류 판에서 실질적 증분이 있는지 반증 |

이 순서는 복잡도와 현재 데이터 결손에 따른 제안이며 최적 구현 순서에 대한 실증은 not found. 모델이 복잡해져도 실제 승인 없는 용량을 만들어서는 안 된다.

### 10.1 OEM별 결손 및 적용 제한

BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 구체적 자동차 계약/실측에 대해 공개적으로 직접 보정 가능한 자료는 본 조사에서 not found: (i) 자가·전용·비확정 계약의 실제 시간대별 용량, (ii) 긴급 직송 RFQ 전체 및 유효기간·응답시간·거절, (iii) 장비·노선별 실제 스팟 견적 및 청구, (iv) 화주/운송사 취소조건·면책·위약과 회수, (v) 업체간 공통 용량 풀, (vi) 자가차량의 실제 회피 가능한 비용, (vii) 가격조정 개입의 수락·이행 효과, (viii) 보류 주차에서 짝 정책의 실현 절감과 OTIF. not found는 존재하지 않는다는 뜻이 아니라 본 공개 검색에서 직접 근거를 확보하지 못했다는 뜻이다. USDA/ATRI/다른 산업 자료를 이 결손의 보정값으로 대체하지 않는다.

### 10.2 조사 범위 및 접근 한계

Deep Research를 사용하지 않고 일반 웹 검색으로 2021–2026년 제조조달·클라우드·전력·경제·제어·ML·통계의 키워드를 검색했다. 발행기관/연구자 페이지 및 공개 초록 중심으로, AWS 제품 발표·운영 문서, PJM 기관 사건 페이지·정산 지침, PJM PDF 추출 텍스트, DAT 두 발표 원문, MIT CTL 음료 연구 공개 요약, INFORMS의 DRO·2026 처방 분석, ICML/NeurIPS/ICLR 및 arXiv 원문을 확인했다. 발행사 일부 논문(Elsevier)과 MIT 저장소, USDA·ATRI 사이트 직접 열기는 403/405였으므로 검색에 노출된 발행기관/대학 초록·공식 발표와 대체 기관 기록에 한정했다. PJM PDF 화면 캡처 및 2026 AWS 발표 직접 열기는 캐시 오류가 있어 각각 PDF 추출 텍스트 및 공식 색인에 한정했다. 이를 전문 전체를 읽은 것으로 표현하지 않는다. USDA 원자료 전량 취득, ATRI 2026 전문, DAT 원시 RFQ 데이터 및 대상 OEM 계약은 확보하지 않았다. 실제 시뮬레이터를 실행하거나 저장소 코드/장부를 변경하지 않았다.

결론적으로 예약 보험, 용량-가격 동시 조달, 순차 재계획, 분포강건성, 관측 지지·선택편향 교정은 이전 가능하다. 반면 다른 산업의 할인율·부과금·점수·탄력성·신뢰도·이론 보장을 그대로 이식하는 것은 불가능하다. 현재 실제 도입 판정은 보류한다. 승인은 **보류 시장과 동일 시드에서 거절·취소·가격 충격 및 비용 대사를 통과하는 실현 절감**에 달려 있다.

## 11. 이웃 분야 관점이 우리 경우에 바꾸는 것 → 근거

| 권고(기존 일반 보고서에 대한 증분) | 근거 URL |
|---|---|
| 사전 예약을 선택적 행사권으로 평가, 수요 정보가 들어오기 전/후의 행사와 예약 승인 실패를 분리 | https://doi.org/10.1016/j.ejor.2021.05.026 ; https://doi.org/10.1016/j.ejor.2022.03.036 |
| 신호·견적·응답·확정 용량의 네 시계와 변경 견적을 명시 | https://aws.amazon.com/about-aws/whats-new/2021/10/amazon-ec2-spot-placement-score/ ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-concepts.html ; https://aws.amazon.com/about-aws/whats-new/2026/09/ec2-fcr-postpone-start-date/ |
| 가격과 가용성을 함께 고려하고 실제 공통 용량 풀로 공동 거절을 재생 | https://aws.amazon.com/blogs/compute/introducing-price-capacity-optimized-allocation-strategy-for-ec2-spot-instances/ ; https://www.pjm.com/markets-and-operations/winter-storm-elliott |
| 확정 계약도 실물 이행을 측정하며 미회수 배상을 절감으로 넣지 않음 | https://www.pjm.com/markets-and-operations/billing-settlements-and-credit/guide-to-billing.aspx ; https://www.pjm.com/-/media/DotCom/markets-ops/winter-storm-elliott/ferc-settlement-faq.pdf |
| 가격 조정과 수락의 인과효과를 구분하고 직접/중개·차종별 시장을 따로 평가 | https://hdl.handle.net/1721.1/142930 ; https://doi.org/10.1016/j.tranpol.2025.05.005 ; https://www.dat.com/company/news-events/news-releases/dat-january-truckload-freight-rates-show-resilience-amid-winter-disruptions |
| USDA 충격·DAT 장비별 평균·ATRI 비용의 모집단 및 단위를 분리, OEM 계수는 실측 전 not found | https://www.ams.usda.gov/services/transportation-analysis/agricultural-refrigerated-truck-quarterly-datasets ; https://www.dat.com/Trendlines ; https://truckingresearch.org/about-atri/atri-research/operational-costs-of-trucking/ |
| fallback 가능 마지막 시간과 조건부 상태 재계획, 공동 충격 분포강건 후보 | https://arxiv.org/abs/2305.19262 ; https://doi.org/10.1287/moor.2022.1275 ; https://doi.org/10.1287/msom.2024.0997 |
| 예측 정확도 대신 실제 결정 손실, 로그의 선택편향·지지 진단 및 별도 위험 교정 | https://doi.org/10.1287/mnsc.2020.3922 ; https://proceedings.mlr.press/v162/kallus22a.html ; https://doi.org/10.1073/pnas.2014602118 ; https://arxiv.org/abs/2208.02814 ; https://arxiv.org/abs/2602.20151 |
| 무조건 성공 팔·미실현 절감이 아닌 실제 보류 주차의 실현 비용 및 OTIF로만 채택 | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html ; https://www.pjm.com/markets-and-operations/winter-storm-elliott ; https://proceedings.mlr.press/v162/kallus22a.html |
