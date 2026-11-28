---
id: X008-webgpt-adjacent
question_id: X008
domain: logistics
source: webgpt-adjacent
title: 자가차량과 긴급 외부차량 혼합
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #8 — 상시 증차보다 부족 순간에만 외부 운송력을 구매하는 것이 경제적인지 비교할 필요가 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X008 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X008 보충 연구 보고서 — 위기 시 호출할 수 있는 운송 용량: 전력 예비력, 클라우드 스폿, 의료 인력, 동적 조달 및 의사결정 학습의 교훈

- 조사일: 2026-11-28
- 범위: 이웃 분야 · 최근 동향(2021–2026). 이전 연구의 반복이 아니라 모형의 약점을 다른 산업의 경험으로 검증하고 새로 필요한 레버와 검증법을 도출한다.
- 기존 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md 를 기준으로 삼았다. 읽은 blob SHA: 13bd7cb47028da8c126065d465d6d350cfbcc0d6.
- 연구 방식: GitHub 플러그인으로 총론 읽기 → 일반 웹 검색 및 출판사, 저자 공개본, 공식기관 문서, 공개 코드 확인 → 이 보고서 작성. Deep Research 미사용.
- 판정: **조건부 경제성 가설 유지; 시장실측과 비교 실행 전에는 채택 보류.**
- 증거 표시: [실증] 실제 관측, [계산] 문헌의 계산실험, [이론] 명시된 가정 아래의 정리, [공식] 기관/사업자의 제도·서비스 설명, [내부] 사용자 및 프로젝트 자료, [제안] 우리 사례에 맞춘 새로운 유도·설계, [not found] 이번 조사에서 확인 못한 항목. 서로 다른 증거 등급을 혼동하지 않는다. 아래 수식 중 따로 표시하지 않은 구현 모형과 예제는 모두 본 보고서의 제안 또는 명시된 가정에서의 대수적 유도이다.

## 0. 기존 총론에서 더 나아간 결론

총론의 핵심인 상시 증차와 스폿의 혼합, 유한 용량, 운송 실패 회계, 공통 시드 비교는 유지한다. 이번 관점이 추가하는 핵심은 **명목 차량 대수가 아니라 위기 때 필요한 시각까지 실현되는, 위치·품목·제약별 유효 용량을 산정한다**는 것이다. 다음 근거는 기존 총론의 출처와 되도록 겹치지 않게 선정했다.

1. 전력계통은 높은 위험 시간대에 실질적으로 기여하는 용량에 더 높은 가치를 부여한다. PJM은 2025/26 공급연도부터 모든 자원의 한계 ELCC 방식을 적용한다. 발전기 명목용량이나 평균 가동률을 비상시에 바로 이용 가능한 용량으로 취급하지 않는다. [공식] https://www.pjm.com/planning/resource-adequacy-planning/effective-load-carrying-capability.aspx ; https://learn.pjm.com/-/media/DotCom/about-pjm/newsroom/fact-sheets/elcc-measures-capacity-contribution-of-renewable-and-storage-resources.ashx
2. 의료 인력의 임시 조달은 운영능력 유지에 기여했지만 위기가 공동으로 발생하면 외주 인력 비용도 급증할 수 있었다. [실증·제한] 미국 GAO 2024년 조사 https://www.gao.gov/products/gao-24-106447
3. 클라우드 스폿은 값싼 미사용 자원이지만 즉시 확보와 중단 없는 사용이 보장되지 않는다. 제공자의 가용성 점수를 실측 성공확률로 간주해서도 안 된다. [공식] https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-sps-works.html
4. 최신 운송시장 연구는 계약 차량의 희소성을 반영한 그림자가격과 스폿 가격의 공동 결정을 제안한다. 2026년 Kaminsky 등은 반합성 데이터에서 기존 휴리스틱 대비 3.5–9.6% 조달비 개선을 보고했다. 그러나 대체 가능한 운송 조합이 거의 없는 사례에서는 열등해질 수 있으며, 연구의 대시장·독립성 가정을 우리 29대의 소규모 결합공정에 가져오면 안 된다. [계산·preprint] https://arxiv.org/abs/2603.24574
5. 최근 동적 라우팅과 의사결정 학습 연구는 전체 미래를 미리 알아야 하는 최적화 대신, 현재 정보로 실행할 정책과 물리적으로 실현 가능한 조합 최적화를 결합한다. [계산] Baty 등(2024) https://doi.org/10.1287/trsc.2023.0107 ; Elmachtoub & Grigas(2022) https://doi.org/10.1287/mnsc.2020.3922

따라서 단순한 '29대+콜아웃 최대 K대' 기능을 권고하는 데 그치지 않는다. 공급이 부족할 때의 유효용량 인증, 예약권과 실시간 구매권의 분리, 위기 조건부 가용성·가격의 결합 추정, 물류뿐 아니라 생산의 제약을 반영한 그림자가격, 관측된 실패를 포함한 검증, 최악 국면의 스트레스가 추가되어야 한다.

공장별 실제 즉시 호출 가능 대수, 분 단위 수락/픽업/입고 분포, 취소·노쇼 및 가격 결합자료와 TAKT 신규 짝 실험 결과: **not found**. 다른 산업의 수치는 우리 공장의 추정값이 아니다.

## 1. 비교 범위와 동형성: 어느 부분을 가져올 수 있는가

[내부] Leipzig 기준 24,780틱, 틱당 30초(약 8.604일), 보유 차량 29대. 공장 네트워크의 조립 배치는 모든 필요 자재가 동시에 있어야 시작한다. 정지비는 자재 부족 상태 틱마다, 지각비는 작지 마감 시에만 부과된다. 내부 요약상 29→40대의 평균 차량 시간 가치는 2.16 비용단위/트럭·틱이나 순절감 구간은 0을 포함한다. 이 값은 호출권의 한계가치가 아니다. 출처: 사용자 문제 정의 및 내부 00-PROJECT-BRIEF.md(2026-11-28, 공개 URL 없음), 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md . 내부 원시 결과는 재계산하지 않았다.

| 분야 | 우리 문제와 동형인 구조 | 새로 가져올 개념 | 가져오면 안 되는 가정/수치 |
|---|---|---|---|
| 전력계통 | 기본 발전자원+예비자원, 공동 피크 | 위기 가중 유효용량, 이행 실패, 물리적인 deliverability | MW와 차량 대수의 직접 환산, 부하 차단을 기본 허용 | 
| 병원 | 정규 인력+외부 임시 인력, 서비스 유지 | 위기시 공급 경쟁, 비용 프리미엄과 실제 운영능력의 분리 | 간호사 시간당 급여를 트럭 운임으로 환산 |
| 클라우드 | 기본/예약 컴퓨팅+스폿의 가용성 | 예약 비용, 중단 및 실패 상태, 공급 점수 검증, 가용 풀 공유 | 즉시 기동·선점·재개를 물리 트럭에 복사 |
| 공급망 다중 조달 | 기본계약+옵션+스폿 | 예약료와 행사료의 분리, 조건부 위험과 정보가치 | 무제한 스폿, 완전 신뢰 백업 |
| 도시 배송·플랫폼 | 전문 차량+확률적인 임시 공급 | 동적 재최적화, 가격·유효기간, 대체 조합의 희소성 | 일반 시민 차량을 자동차 FTL로 인정, 화물 폐기/무한 대체 |
| 통계·ML·제어 | 예측 오류가 의사결정 비용에 전파 | 시간에 따라 갱신되는 예측, 비용 기반 평가, 제한된 정보집합 | 단일 평균 정확도로 안전성 보장, 미래정보 노출 |

근거: 전력 PJM 위 공식 ELCC 자료; 의료 GAO https://www.gao.gov/products/gao-24-106447 ; 클라우드 AWS https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html ; 공급망 Merzifonluoglu https://doi.org/10.1007/s10479-024-05918-5 ; 배송 Torres 등 https://doi.org/10.1287/trsc.2021.1101 ; 플랫폼 Kaminsky 등 https://arxiv.org/abs/2603.24574 ; 통계 Gibbs & Candès https://www.jmlr.org/beta/papers/v25/22-1218.html ; ML Elmachtoub & Grigas https://doi.org/10.1287/mnsc.2020.3922 . 표의 적용/불적용 항목은 본 연구의 전이 판단이다.

## 2. 전력계통: 평균 수락률을 위기 시 유효용량으로 바꾸기

### 2.1 실제 비상시 명목 공급이 실패한 사례

PJM(2023), *Winter Storm Elliott Event Analysis and Recommendation Report*, 2023-07-17. 2022-12-23~25의 혹한을 분석한 계통운영자의 사건보고서다. 공식 보고서는 한때 강제 정지 발전용량 약 47,000 MW, 발전기 고장 통보 중 92%가 1시간 이하의 사전 통보였다고 보고한다. 12월 23·24일 예측 피크는 실제 피크보다 약 8% 낮았다. 다만 PJM은 비상 절차와 수요 절약 호소 등을 통해 관할 지역의 전력 공급 중단을 피했다고 설명했다. 따라서 발전기 일부의 실패를 전체 시스템 정전으로 과장하지 않는다. [실증·공식] https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf ; https://insidelines.pjm.com/pjm-releases-winter-storm-elliott-report/ .

중요한 것은 계약의 존재가 실시간 이행을 보장하지 않았다는 점이다. 보고서 발표 당시 용량 이행 규칙에 따른 미이행 부과금 추정액은 약 18억 USD였다. 이후 FERC 승인 합의가 있었으므로 이 금액을 최종 정산액이라고 단정하지 않는다. [공식] https://www.pjm.com/markets-and-operations/winter-storm-elliott ; https://www.pjm.com/-/media/DotCom/documents/ferc/orders/2023/20231219-er23-2975-000.ashx .

우리에게 전이되는 것은 공동 수요 급증·공급차질, 사전 통보 불충분, 계약 미이행, 복수의 보완 레버라는 구조이지 위 숫자 자체가 아니다.

### 2.2 ELCC의 아이디어와 트럭 적용

PJM(2026-04-20), *Effective Load Carrying Capability Measures*, 공식 설명에서는 높은 위험 시간대의 공급 기여와 동시 가용성, 자원 조합 효과를 평가하며, 2024년 FERC 승인 이후 2025/26 공급연도부터 전 자원에 적용한 한계 ELCC 방식을 설명한다. https://learn.pjm.com/-/media/DotCom/about-pjm/newsroom/fact-sheets/elcc-measures-capacity-contribution-of-renewable-and-storage-resources.ashx ; 공식 연구자료 목록 https://www.pjm.com/planning/resource-adequacy-planning/effective-load-carrying-capability.aspx .

[제안] 전력 ELCC 자체를 재현하는 대신, TAKT의 호출권을 다음과 같이 비교하는 **위기 조건부 보유대수 등가치**를 새로 정의한다.

외생 경로 ω, 판 b, 위기 판정 지표 W_t(요청 당시 관측 가능하며 사전 고정), 정책 π, 실제 생산중단 지표 I_pt를 사용한다. C_stop은 기존 장부의 정지비. 위험 함수 R은 정지틱 기대값, 기존 정지비 또는 기한초과 미완료량 등 하나를 사전 고정한다.

$$
R_b(N,M,\pi)=E_\omega[R(\text{run}(b,N,M,\pi,\omega))].
$$

N은 보유 대수, M은 예약 슬롯 수 또는 호출 정책의 유한 공급 조건을 나타낸다. 비교하는 모든 N에서 동일한 합법 물리 제약과 동일한 정책 튜닝 조건을 사용한다.

$$
k_{\rm eq}=\max\{k\in\{0,\ldots,11\}: R_b(29,M,\pi_M)\le R_b(29+k,0,\pi_k)\}.
$$

이 집합이 비면 등가치 없음, 비단조이면 교차집합 전체를 공개한다. 값은 비용 우위나 안전 인증 그 자체가 아니며, OTIF·총비용은 별도로 비교한다. 위험 함수 선택에 따라 값이 달라진다. k_eq의 실측값: not found.

또한 각 외부 차량 요청 r의 유효성을 다음 사건으로 표시한다.

$$
A_r(d)=1\{\text{수락, 취소되지 않음, 실제 하역검수 완료시각}\le d,\ \text{합법, 화물 보존}\}.
$$

수락만 했으면 A_r=0일 수 있다. d는 사후 임의 수정하지 않은 예측 필요시각 또는 작지 납기에서 역산한 허용 도착시각(틱). 예측 필요시각과 사후 실제 부족시각은 별도로 기록한다. 동일 위기 관측에서 성공한 고유 차량 또는 운송 슬롯의 개수를 S_t라고 하며, 동시에 여러 대가 필요할 때에는 다음을 직접 산출한다.

$$
p_j(x,d)=P(S_t(d)\ge j\mid X_t=x,W_t=1),
\quad j=1,\ldots,K.
$$

평균 S_t만으로 j대 동시 성공을 예측하지 않는다. 동일 차종·운송사·지역의 상관과 중복 차량을 포함한다. 보유 차량도 쉬는 시간·정비·위치·도크 점유를 반영하여 동등한 방식으로 측정한다. 출처는 PJM의 위험시간 기여 개념(상기 URL); 식은 TAKT 맞춤 제안이다.

### 2.3 평균 수락률이 같아도 공동위기 결과가 달라지는 반례

[제안·가상 수학 예] 차량 두 대가 필요한 위기에 외부 요청 두 건의 조건부 성공확률이 각각 0.8이라고 가정한다. 이 0.8은 시장 관측치가 아니다.

| 결합 구조 | 두 대 성공 확률 | 한 대 이상 성공 확률 | 0대 확률 |
|---|---:|---:|---:|
| 독립 | 0.64 | 0.96 | 0.04 |
| 완전 양의 상관(둘 다 성공 또는 둘 다 실패) | 0.80 | 0.80 | 0.20 |
| 주변 확률만 알려진 경우 | 0.60–0.80 | 0.80–1.00 | 0–0.20 |

독립 가정에서는 P(0)=0.2², P(2)=0.8². 주변 확률만 있으면 교집합의 하한은 max(0,0.8+0.8-1), 상한은 min(0.8,0.8). 완전 상관일 때 반드시 모든 지표가 나빠지는 것은 아니다. 이 예에서 두 대를 반드시 모두 얻어야 하는 경우 오히려 P(2)가 커지지만, 한 대도 없는 실패가 크게 늘어난다. 조립이 실제로 어떤 차량 조합을 요구하는지가 중요하다.

시뮬레이터는 위기 빈도뿐 아니라 필요한 조합의 결합 성공률 및 성공의 조건부 장부가치를 계산해야 한다. 출처: 가상 계산 자체; 적용 동기는 위 PJM 보고서와 ELCC 자료.

## 3. 클라우드 스폿: 용량을 사는 것, 가격을 보는 것, 일의 완료는 별개

### 3.1 가격 계약과 가용성 계약을 분리

AWS, *Best practices for Amazon EC2 Spot* 및 *Capacity Reservation pricing and billing*, 공식 제품 문서(수시 갱신, 2026-11-28 확인). Spot은 미사용 자원을 이용하며 공급·요구 변화로 중단될 수 있다. 문서의 최대 90% 할인 표현은 AWS On-Demand 가격 대비 사업자의 상품 설명이고, 즉시 기동·충분한 수량·지속 사용 보장은 없다고 명시한다. Capacity Reservation은 사용하지 않은 예약량에도 On-Demand에 해당하는 비용이 발생한다. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-best-practices.html ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-pricing-billing.html . AWS의 2024-10-14 공지는 공유 예약의 미사용 비용 부담 계정도 지정할 수 있음을 설명한다. https://aws.amazon.com/about-aws/whats-new/2024/10/assign-billing-shared-amazon-ec2-on-demand-capacity-reservations/ .

[제안] 운송 조달에서도 구매 계약을 가격표와 물리적 확보권으로 분리하고, 미사용 슬롯의 비용을 어느 비용센터가 부담하는지 명시한다.

| 타입 | 물리적 확보권 | 비용 구조 | 요청 순간의 정보 |
|---|---|---|---|
| OWN | 보유 차량과 실제 기사 근무·위치 상태 | 고정비 F_H+운행비 | 자기 차량 상태; 미래 고장은 미지 |
| DEDICATED | 기간·지역·장비·기사 교대가 지정된 전용 용차 | 기간 기본료·최소 보장·추가비 | 보장된 계약 조항과 현재 가동 상태 |
| OPTION | 지정된 시간창·지역에서 일정 수를 행사할 권리 | 예약료 G+행사료 e+미이행/취소 조항 | 계약 가격·보장 조건; 실제 이행은 나중에 관측 |
| SPOT | 개별 요청 후에만 확정 가능 | 견적/확정운임+부대료·취소료 | 요청 가격 또는 유효 견적, 만료시각; 미래 수락/배차/입고는 미지 |
| 일반 노선 계약 | 운임 합의, 물량/수락 보장 여부는 개별 계약 | 운임과 보장 조항 | 계약가격, 가능한 수락 정보; 차량 자동 생성 금지 |

이 구분의 운송 근거: Acocella & Caplice(2023), Journal of Business Logistics, https://doi.org/10.1111/jbl.12333 ; 기존 총론 §2. AWS와 운송 상품이 계약상 동일하다는 주장이 아니라, 가격과 확보권을 분리하는 모형 설계다.

### 3.2 가용성 점수를 실제 성공확률로 교정하라

AWS의 Spot Placement Score는 1–10의 시점별 권고이며 점수 10도 공급을 보장하지 않는다. 점수는 지정한 요청 수량, 인스턴스 구성, 시점 등에 따라 달라진다. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-sps-works.html . 2026-01-05 AWS는 구역·계정별 스폿 중단 횟수와 중단률을 보는 Capacity Manager 지표를 추가했다고 공지했다. https://aws.amazon.com/about-aws/whats-new/2026/01/ec2-capacity-manager-spot-interruption-metrics/ .

Kim & Lee(2024), *Making Cloud Spot Instance Interruption Events Visible*, ACM Web Conference 2024, https://doi.org/10.1145/3589334.3645548 ; 공식 proceedings https://www.sigweb.hosting.acm.org/toc/www24.html . 연구자는 AWS·Azure·Google Cloud의 스폿 자료와 실제 중단 실험을 비교했다. 단순 가격이 아니라 공급자의 가용 정보와 실제 실행 결과를 대조한 접근 자체가 중요하다. 세 제공자의 특정 중단률을 트럭 취소율에 직접 쓰지 않는다.

Hwang, Kim & Lee의 *Cross-Vendor Multi-Node Spot Instance Dynamics: A Public Cloud Data Archive Service and Analysis*는 2026년 8월 7일 공개 재현 자료를 등록했다. 저널 페이지는 Future Generation Computer Systems의 2027년 3월 권호로 표시하므로 이를 2026년 정식 권호 논문이라고 쓰지 않는다. 공개된 2026 자료와 DOI가 있는 온라인 논문이라는 구분이다. 21.5만 건 이상의 실제 프로비저닝 시도에서 제공자별 다중 인스턴스 가용성 저하와 점수 의미가 다름을 보고한다. 자료 아카이브, 코드와 원시 시도 로그의 공개가 특히 유용한 사례다. https://doi.org/10.1016/j.future.2026.108827 ; https://zenodo.org/records/20351146 ; https://spotlake.ddps.cloud/ ; https://github.com/ddps-lab/spotlake . [출판사 검색 초록·연구자 자료 등록정보; 원시 아카이브 다운로드 및 실행은 하지 않음.]

[제안] 운송에서도 업체 A의 '당일 가능', 업체 B의 '확정 예정' 같은 점수를 p=1로 처리하지 않고 다음 교정표를 수집한다.

| 구간 | 요청 대수 | 실제 유효 기한 내 배차 대수 | 실제 기한 내 사용 가능 입고 대수 | 공급자 확정 후 실패 | 견적-청구 차이 |
|---|---:|---:|---:|---:|---:|
| 공급자×지역×차종×위기 상태×시간창 | 기록 | 기록 | 기록 | 기록 | 기록 |

결과는 호출 요청 단위 및 공동 위기 단위로 따로 집계한다. 하나의 업체가 여러 플랫폼에 올린 같은 차량은 중복 가용 슬롯으로 세지 않는다. 보유 차량의 출발/정비/기사 이력도 같은 규칙으로 산정한다.

전이 금지: 클라우드 인스턴스는 중단 후 체크포인트로 재개할 수 있으나 부품이 실린 차량을 다른 차로 즉시 복제·이동할 수 없다. 중단 후 재배차는 실제 상하차·운송·검수·운전자 규칙을 거쳐야 한다. 이 제약은 AWS 문서에서 나오는 것이 아니라 TAKT 물리 요건이다.

## 4. 병원 임시 인력: 위기 수요가 공동으로 급증하면 외부 가격도 악화

U.S. Government Accountability Office(2024-08-01), *Hospitals: Expanded Use of Supplemental Nurses during the COVID-19 Pandemic*, GAO-24-106447, https://www.gao.gov/products/gao-24-106447 .

[실증·표본 한계] 11개 선정 병원 중 2019–2022년 완전 자료를 제출한 6곳의 보충 RN 시간 또는 FTE 비율과 비용에 대한 공식 조사다. 5/6에서 임시 RN 비중이 2배 이상 증가했다. 아래 숫자는 병원별 또는 구간 자료이지 전체 미국 병원의 평균이 아니다.

| 결과 | 수치 | 분모·해석 |
|---|---:|---|
| 2022년 임시 RN 사용 | 2–28% | 6개 병원의 RN 시간 또는 FTE 중 비중 범위 |
| 정규 RN 평균 시간비용 증가 | 14–45% | 각 병원의 2019년 해당 평균 시간비용 대비 |
| 임시 RN 평균 시간비용 증가 | 53–266% | 각 병원의 2019년 해당 평균 시간비용 대비 |
| 운영능력 축소를 피했다고 응답 | 9/11 | 인터뷰 대상 병원 |
| 그중 임시 간호 인력 증가를 기여 요인으로 언급 | 7/9 | 앞의 9개 병원 중, 응답 기반 |
| 병상 감소 또는 단위 폐쇄 등 변경 | 2/11 | 인터뷰 대상 병원 |

출처: 위 GAO 공식 결과 표 및 Highlights. 비용 증가율은 임시 RN과 정규 RN의 같은 시점 가격비가 아니며, 외주가 독립적으로 운영을 유지시켰다는 인과추정도 아니다. 노동시장의 수치를 유럽 트럭 요금으로 옮기는 것은 부적절하다.

[제안] TAKT 위기에서 가격 상승과 공급확률 감소를 같은 시장 상태로 구동한다. 예를 들어 잠재 상태 Z_t가 정상/경색일 때, 지역별 요청 견적 P와 가용 슬롯 K 및 취소·도착 지연 L의 결합조건부 분포를 다음처럼 표현한다.

$$
(P_t,K_t,L_t,E_t)\sim {\cal P}(\cdot\mid Z_t,X_t,b,a_t).
$$

E_t는 취소·실패 상태, X_t는 차량·노선·시간창·요청량 등의 관측변수, a_t는 실제 요청가격 및 서비스 선택. 공통 수요충격 D_t 역시 Z_t와 연동할 수 있으나 원판의 외생 수요는 바꾸지 않고 관측된 충격 경로에 조건부 시장 공급을 붙인다. 별도 공동 경색 스트레스만 명시적으로 생성한다.

현실 분포·전이행렬·병원과 물류 간 상관계수: not found. 데이터 없이는 정상/경색 구분도 가정이다. 병원 조사에서 옮기는 것은 **공동 위기에서는 외부 옵션이 자동으로 독립적인 보험이 되지 않는다**는 검증 과제다.

## 5. 2021–2026 공급망·OR의 진전: 옵션과 대체 가능성

### 5.1 다중 소싱에서 옵션의 정보가치

Yasemin Merzifonluoglu(온라인 2024-03-20, 정식 권호 2026), *Procurement portfolio management for resilient supply chains: value of information for risk averse decision making*, Annals of Operations Research 356, 1059–1088. https://doi.org/10.1007/s10479-024-05918-5 ; https://link.springer.com/article/10.1007/s10479-024-05918-5 .

[이론·계산] 정규 공급 계약, 예약·행사형 옵션, 스폿을 묶어 공급망 차질과 차질에 연동된 스폿 가격을 다단계 확률계획 및 CVaR로 분석한다. 논문은 신뢰 가능한 백업과 무한 스폿을 가정한다. 예를 들어 특정 모형에서 예약의 한계 이득 p(μ_s^1-e)가 단위 예약료 h보다 크면 백업 옵션이 유리할 수 있다. p는 주 공급 차질확률, μ_s^1은 차질시 스폿 단가의 평균, e는 옵션 행사 단가, h는 예약 단가. 이 결과는 논문 가정에서의 조건이지 실제 운송 계약의 만능식이 아니다.

[제안] TAKT는 위 조건에서 무한 스폿과 백업 완전 신뢰를 제거한다. 위기 r의 옵션이 실제로 제공하는 조건부 대체 가치 V_r, 옵션 행사비 e_r, 실제 성공 A_r, 실패 후 추가 부담 B_r, 예약 수수료 G를 정의한다. 별도의 무예약 정책과 예약 정책을 동일 충격으로 비교한 비용 차이를 ΔQ로 두면 예약료 손익분기는 다음과 같다.

$$
G^*(M)=E_\omega[Q(29,0;\omega)-Q(29,M;\omega)].
$$

여기서 Q는 예약료를 제외한 기존 전체 장부와 실제 외부 운송비를 합한 최적 또는 동등 튜닝된 정책의 운영비다. 옵션 G(M)<G*(M)이 필요하지만 기존 서비스 및 법규 판정도 별도 필요하다. M개의 슬롯을 독립적 옵션 M개로 단순 합산하지 않고 차분 G*(M+1)-G*(M)으로 다음 슬롯의 가치를 추정한다.

Sidharath Joshi & Huynh Trung Luong(온라인 2023, 권호 2024), *A two-stage capacity reservation contract model with backup sourcing considering supply side disruptions*, Journal of Industrial and Production Engineering 41(1), 60–80. https://doi.org/10.1080/21681015.2023.2264288 . [출판사 초록 확인, 직접 본문 접근 403] 신뢰 가능한 백업을 둔 용량예약 모형이므로 우리의 공급실패 검증을 대체하지 못한다. 세부 수치: not found.

### 5.2 확률적 도시 배송의 계산실험: 비용 절감은 조건부이고 잘못된 자율 선택은 비용 증가

Fabian Torres, Michel Gendreau, Walter Rei(온라인 2021, 권호 2022), *Vehicle Routing with Stochastic Supply of Crowd Vehicles and Time Windows*, Transportation Science 56(3), 631–653. https://doi.org/10.1287/trsc.2021.1101 .

[계산] 수정 Solomon 문제와 100대 crowd 차량 풀, 2단계 확률계획, branch-and-price 및 column-generation 휴리스틱을 사용한다. 출판사 최종 초록의 결과:

| 항목 | 논문 수치 | 비교/제약 |
|---|---:|---|
| 확률해의 가치 | 최대 18% | 결정론적 단순화 해와 비교 |
| crowd 운송 추가 비용 절감 | 최대 28% | 저보상 또는 높은 용량의 실험 사례 |
| 무작위 경로 선택의 비용 증가 | 일부 사례 최대 4.2% | 운전자가 선택권을 행사하는 실험 |
| 정확해법 규모 | 최대 100고객 | 해당 수정 벤치마크 |

출처: 위 DOI. 2020년 저자 보고서 https://www.cirrelt.ca/documentstravail/cirrelt-2020-05.pdf 에서는 17%, 35% 등 서로 다른 결과가 서술되어 있어 최종 논문의 수치와 혼합하지 않았다. 실험상의 원인별 구체적 데이터·재현 스크립트 및 벤치마크 전부의 공개 다운로드 검증: not found. 개인 배송기사의 차량은 전문 자동차 부품 FTL과 다른 장비·면허·시간 제약을 가지므로 보상액과 성공률을 이식하지 않는다.

[제안] 확률적 공급을 모델링한 정책 자체가 유익한지 분리하기 위해, 동일한 확률 시장에서 실제 공급을 평균 K로 가정해 정책을 만든 팔과, 분포 및 공동 실패를 포함하여 만든 팔을 모두 평가한다. 평가 환경은 실제로 확률적이어야 한다. 결정론적 팔의 평균 가용성은 실제 운송을 보장하지 않는다.

$$
VSS_{\rm TAKT}=E[C_{\rm deterministic\ policy}]-E[C_{\rm stochastic\ policy}].
$$

이것은 별도 평가 지표이며 기존 총비용 정의를 바꾸지 않는다. 정시율/미완료/법규가 악화되면 VSS만으로 채택하지 않는다. 출처: Torres 등의 확률해 가치 개념(위 DOI); 수식은 고정 정책의 짝 평가에 맞춘 정의.

### 5.3 2026년 핵심 신규 출처: 계약과 스폿 가격의 공동 최적화

Philip Kaminsky, Rachitesh Kumar, Roger Lederman(2026-03-25), *Coordinating Spot and Contract Supply in Freight Marketplaces*, arXiv:2603.24574, **preprint**. https://arxiv.org/abs/2603.24574 . 동료심사 확정 여부: not found.

[이론·계산] 디지털 화물시장이 개별 화물을 스폿에 게시하고 남은 요청을 계약 자원에 배정하는 구조에서, 계약 배정의 희소성을 내재화한 그림자가격으로 스폿 가격을 최적화하는 Dual Frank Wolfe(DFW)를 제시한다. 단순 계약-스폿 이분법의 비교 휴리스틱 LBA보다 여러 조건에서 더 낮은 조달비가 나왔다. 반합성 디지털 화물시장 왕복계약 실험(§5.2, Table 1):

| 대체 채널 프리미엄(중앙 수락 가격 대비, 가정) | DFW의 LBA 대비 비용 절감 % ± 표준오차(%p) |
|---:|---:|
| 0% | 3.5 ± 0.1 |
| 5% | 4.1 ± 0.1 |
| 10% | 4.8 ± 0.1 |
| 20% | 6.2 ± 0.1 |
| 50% | 9.6 ± 0.1 |

프리미엄의 기준은 fitted acceptance probability 0.5에 해당하는 각 화물의 가격이며 실제 모든 긴급 외부 트럭 가격의 추정치가 아니다. 각 조건은 1,000회 Monte Carlo. 저자는 그래프에서 평균 연결도가 거의 1인 취약한 왕복 조합에서 DFW가 LBA에 뒤질 수 있다고 보고한다(§5.2 Fig.4). 큰 시장에서 화물별 스폿 결과의 독립성 및 대체 채널을 갖춘 연구의 가정도 명시한다(§2). 정시 입고 실패나 공장 정지비는 직접 검증하지 않는다. 출처: https://arxiv.org/abs/2603.24574 .

[제안] TAKT에 더 중요한 것은 '약 10%'가 아니라 조합의 희소성이다. 긴급 콜아웃을 값싼 개별 노선에 무조건 쓰면 자사 차량의 왕복 또는 묶음 투어 구성을 깨고, 실제 중요한 재고·라인의 위기를 해결하지 못할 수 있다. 같은 부족 상태에서 후보 호출 r과 다른 호출 s의 결합 가치가 비가산적일 수 있음을 기록한다.

$$
V(r\mid x)=E[C_{\rm red}(\text{hold})-C_{\rm red}(\text{dispatch }r)\mid x],
$$
$$
J(r,s\mid x)=V(\{r,s\}\mid x)-V(r\mid x)-V(s\mid x).
$$

C_red는 기존 축약 장부(정지+마감 지각), 비교 가지의 실제 물리 상태를 동일 외생 난수로 진행한다. J>0이면 상호보완, J<0이면 중복 해결 또는 다른 자원 경쟁의 가능성을 뜻한다. 다른 차량·도크·BOM의 상태가 고정되지 않으면 방향은 달라질 수 있다. 한 요청의 성공이 두 작지의 같은 정지틱을 회피한 경우 중복 절감 금지.

계약 배정에서 한 단위 희소 자원 슬롯의 기회비용 λ_t(x)를, 해당 자원이 남아 있는 상태와 하나 부족한 상태의 후속 기대 비용 차이로 근사한다. 고정비 F_H는 1단계에 이미 계상하므로 2단계의 λ는 실제 지출이 아닌 **의사결정용 가치**다. 최종 장부에 λ를 추가해서는 안 된다. 이식은 개념과 비교 실험이며 DFW의 대규모 후회 한계를 29대에 보장하지 않는다.

## 6. 제어·경제학: 두 단계 투자를 다단계 비예견 제어로 실행

### 6.1 가격은 공급확률을 바꾸는 행위일 수 있다

Yufeng Cao, Anton Kleywegt, He Wang(온라인 2025-08-12, 2026 권호), *Dynamic Pricing for Two-Sided Marketplaces with Offer Expiration*, Management Science 72(4), 3081–3100. https://doi.org/10.1287/mnsc.2022.00832 . [이론·계산] 서비스 만료시각과 양측 선택행동을 포함한 장기 평균 보상 MDP, 대규모 시장의 유체 근사, 유한기간 확장을 제안한다. 데이터 파일 및 온라인 부록이 DOI를 통해 안내된다. 화주의 외부 구매에서 참고할 것은 가격을 시간과 상태에 따라 선택하는 것, 만료되면 공급/요청을 다시 판단하는 것이다. 판매자·구매자 양측 가격을 동시에 설정하는 플랫폼 모형 전체를 단일 공장 화주에 그대로 옮기지 않는다.

Yuya Hikima & Akiko Takeda(2025), *Stochastic approach for price optimization problems with decision-dependent uncertainty*, European Journal of Operational Research 322(2), 541–553. https://doi.org/10.1016/j.ejor.2024.12.023 . [이론·계산, 출판사 초록] 선택 가격에 따라 확률적 수요가 바뀌는 모형을 다룬다. TAKT에서는 가격이 운송사 선택·수락에 영향을 줄 수 있다는 가설을 세울 수 있으나 실제 효과의 방향/크기는 시장 자료로 식별해야 한다.

### 6.2 기존 장부를 그대로 둔 두 단계 모형과 유한 재조달

[제안] 총론의 모형을 재사용하되 새로 추가하는 것은 **가격과 공급의 의사결정 의존성 및 비예견 제약**이다. N=29+k (k∈{0,…,11}), M_z는 지역 z의 확정 예약 슬롯 수, F_H는 비교기간 보유 1대 고정비, G_z(M_z)는 예약료(미사용 포함). 총비용:

$$
\min_{k,M,\pi}\ (29+k)F_H+\sum_zG_z(M_z)+E_\omega[Q_H(k,M,\pi;\omega)].
$$

기존 장부 분해를 실제 코드와 대사하고 고정비를 Q_H에서 중복 제거한다.

$$
Q_H=\sum_{t=0}^{H-1}\sum_p c_p^{stop}I_{pt}
+\sum_{j:T_j\le H}w_jq_j[T_j-d_j]_+
+C_{\rm own,var}+C_{\rm inv,other}+C_{\rm buy}.
$$

각 기호: H=24,780틱(Leipzig), t 틱, p 공장, I_pt 기존 정지 판정, c_p^stop 비용/틱, j 작지, T_j 마감 틱, d_j 납기 틱, q_j 수량, w_j 비용/(단위·틱). C_buy 실제 확정 운임, 대기·취소·추가청구·지급의무; 기존 회계에 이미 있으면 항목을 재분류한다. 다른 판은 실제 H를 사용한다. 기존 OTIF:

$$
OTIF=\frac{\#\{j:d_j\in[0,H],\ T_j\le d_j,\ \text{마감}\}}{\#\{j:d_j\in[0,H]\}}.
$$

분모·말기 경계는 현행 엔진과 일치시키며 분모가 0이면 NA. 미완료 작지의 기한 초과 누적 비용은 별도 감사 지표로만 병기한다(§9). 출처: 사용자 장부 및 총론, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md .

실행 단계에서 시장상태와 요청의 정보를 X_t, 관측한 정보집합 F_t로 두고, 다음 행위를 유한하게 선택한다.

$$
a_t=\pi_t(X_t),\quad a_t\text{ is }{\cal F}_t\text{-measurable}.
$$

요청가격 p_r, 응답 대기, 예약 행사, 확정 견적 승인, 취소, 재요청, 기존 차량 재배정이 행위에 포함된다. 보유 및 예약 투자만 1단계에 있고 실제 요청마다 상태를 관찰하는 다단계 재조달은 2단계 recourse를 실행하는 방식이다. 전체 시나리오를 미리 보게 한 2단계 완전정보 실행은 oracle 진단일 뿐 실사용 정책이 아니다.

유한 공급을 강제할 최소 제약:

$$
\sum_r y^{busy}_{rzt}\le K^{spot}_{zt}(\omega),\quad
\sum_r y^{reserve}_{rzt}\le M_z^{available}(t,\omega)\le M_z.
$$

busy는 확정 이후부터 운행 및 차량 자원 해제까지 포함하는 상태(견적 단계의 홀드도 필요시 슬롯을 점유). 운송사 ID가 아니라 실제 공유 차량/공급 풀 수준에서 중복 제약을 둔다. 두 계약이 같은 차량을 배정할 수 없고 합법 운전, 기사 잔여시간, 적재, 도크, 화물 준비와 이동, 하역 검수가 필요하다. 지연·거절·취소가 있으면 요청만 없애지 않고 수요 및 물리 상태에 남긴다. 기존 EU 적용 규칙 및 각 판의 원래 현지 규칙을 유지한다. EU 법령 공식 원문: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02006R0561-20241231 . 다른 판의 새로운 법적 수치나 규칙을 조사 범위 밖에서 임의 지정하지 않는다.

### 6.3 마감까지 남은 시간과 확정 가격: 순차 정책의 가치

[제안] 호출 요청 당시 예상 필요시점 d*, 현재 t, 준비와 물리 이동의 합법 하한 L_min으로 슬랙 σ=d*-t-L_min을 정의한다. σ<0이면 정시 입고는 물리적으로 불가능하나 늦게라도 정지/지각비를 줄이는지 판단할 수 있다. L_book=희망 픽업−요청시각, L_resp=수락−요청시각, L_ready=실제 입고−요청시각으로 분리한다.

행사 가격 P가 유효하고 실제 수락 가능 확률 a(P,x), 수락시 실효 기대 절감 V_s(P,x), 실패시(거절·노쇼·기다린 시간·다른 후보 포기 포함) 순추가 부담 V_f(P,x), 요청 비용 f(x)를 놓는다. 수락시 P가 청구된다는 단순한 계약의 경우 호출의 기대 순효과:

$$
B(P,x)=a(P,x)[V_s(P,x)-P]-(1-a(P,x))V_f(P,x)-f(x).
$$

수락 후 노쇼를 V_s 내부 조건부 기대에 넣거나 별도 사건으로 분해하며 같은 실패 비용을 중복 포함하지 않는다. P는 비용단위/운송 건, V도 동일 단위. 일시점의 선택에서는 B>0인 적격 후보를 검토하되 여러 호출은 공동 가치와 실제 예산으로 결정한다. 미수락에도 청구되는 비용, 환불·취소료가 있는 계약이면 위 식을 사건별 지출 합으로 바꾼다.

가격이 수락에 영향을 준다고 해서 최대 허용 가격을 항상 제시하지 않는다. a가 P에 의존하므로 이익은 비선형이며, 가격이 지나치게 낮으면 적격 요청이 실패할 수 있고 너무 높으면 절감액을 잠식한다. 동일 시장과 동일 슬랙의 조건부 수락곡선을 측정하지 않은 경우 최적 P: not found. 근거 개념: Cao 등(위 DOI), Hikima & Takeda(위 DOI), Kaminsky 등 https://arxiv.org/abs/2603.24574 .

[제안] 이동평균 재최적화(rolling horizon): 매 틱 무거운 최적화를 하는 대신 위기 상태 변경, 견적 도착, 수락·거절·취소, 도크 및 차량 가용 변경 사건에서 다시 계산한다. 상태 스냅숏을 이용해 가까운 시점의 적격 후보를 비교하고 첫 실행 행동만 확정한다. 이후 관측 정보로 재계산한다. 롤아웃 길이의 효과, 계산 예산과 실제 실행시간을 보고한다. 긴 평가가 미래 상태를 몰래 참조하거나 시간 경과 동안의 주문을 정지시키면 무효다.

Baty, Jungel, Klein, Parmentier, Schiffer(2024), *Combinatorial Optimization-Enriched Machine Learning to Solve the Dynamic Vehicle Routing Problem with Time Windows*, Transportation Science 58(4), 708–725. https://doi.org/10.1287/trsc.2023.0107 . [계산] 동적 VRPTW의 dispatching waves에서 ML과 조합 최적화 층을 결합해 2022 EURO Meets NeurIPS 대회 동적 문제 1위를 기록했다. 우리의 외부 공급 실패·조립 BOM은 대회 문제에 포함되지 않는다. 따라서 예측 후보 생성과 합법·물리 검증을 분리하는 구조를 이식할 뿐이다. 코드 https://github.com/tumBAIS/euro-meets-neurips-2022 .

## 7. 통계·기계학습: 수락 자료가 없는 상태를 수락 0 또는 성공 1로 덮지 않기

### 7.1 전체 요청의 시간-사건 모형

[제안·이산시간 확률의 유도] 과거 실제 납품된 건만 사용하면 거절, 타임아웃, 취소, 미완료가 사라진다. 요청시점부터 상태 전이를 기록한다.

request → quote/no quote → accepted/rejected/expired → allocated/cancelled → pickup → transit → dock → received.

요청 후 u틱째의 최초 응답을 수락 A, 거절 R, 철회 C, 만료 E로 분류하는 경쟁 사건 위험도를 h_j(u|x,a)로 정의한다. 서로 배타적인 사건으로 매 틱의 합은 1 이하다.

$$
S(u\mid x,a)=\prod_{v=1}^{u}(1-\sum_{j\in\{A,R,C,E\}}h_j(v\mid x,a)),
$$
$$
F_A(u\mid x,a)=\sum_{v=1}^{u}S(v-1\mid x,a)h_A(v\mid x,a).
$$

S(u)는 최초 응답이 u틱까지 없는 확률, F_A(u)는 거절·철회·만료라는 경쟁 사건을 포함했을 때 u틱까지 수락될 누적확률. 수락 후 상태는 별도의 취소 및 이동 분포와 연결한다. 기간 종료 때문에 아직 결과가 없는 건 right-censored로 기록한다. 이미 거절됐거나 만료된 건을 단순 검열로 처리하면 안 된다. censoring이 관측조건부로 독립이라는 가정이 의심되면 결과를 경계 또는 스트레스 범위로 표시한다. 식은 확률 곱·합 법칙으로 자체 유도했으며, 현장 hazard 계수와 분포: not found.

클라우드의 중단 사건 실측과 제공자 점수 교정은 유사한 로그 설계의 근거다. Kim & Lee 2024 https://doi.org/10.1145/3589334.3645548 ; Hwang 등 2026 공개자료 https://zenodo.org/records/20351146 . 클라우드 계수는 사용하지 않는다.

### 7.2 분포 변화와 위험 조건부 정확도

Isaac Gibbs & Emmanuel Candès(2021), *Adaptive Conformal Inference Under Distribution Shift*, NeurIPS 34, https://arxiv.org/abs/2106.00170 ; (2024), *Conformal Inference for Online Prediction with Arbitrary Distribution Shifts*, Journal of Machine Learning Research 25(162), 1–36, https://www.jmlr.org/beta/papers/v25/22-1218.html .

[이론·계산] 시간 변화에 따라 예측집합을 보정하고, 2024년 후속 연구는 국소 구간에 대한 후회 및 갱신 속도 적응 문제를 다룬다. 2021년의 장기 coverage 보장은 매 위기·차종별 조건부 보장이 아니다.

[제안] 요청의 성공/실패 및 리드타임을 일반 상태와 위기 상태, 판별·차종별, 예측 슬랙별로 검증한다. 실제 수락 여부 y_i∈{0,1}, 당시 예측 확률 p_i로 Brier 점수:

$$
BS=\frac{1}{n}\sum_{i=1}^n(p_i-y_i)^2.
$$

단위 없는 평균 제곱 확률 오차. 여기에 위기 그룹별 예측확률/실제 유효도착률의 calibration, 공동 요청의 p_j, 가격 예측 구간 및 완료시각 예측 구간 coverage를 병기한다. 성공 건만 ETA 평가 시 실패율을 별도 보고하고, 성공 조건부 ETA와 전체 요청의 기한 내 성공률을 분리한다. 예측 구간 [l_i,u_i]에서 관측 가능한 결과 T_i의 coverage는 n^{-1}Σ1{l_i≤T_i≤u_i}; 검열 건은 무조건 실패/성공으로 채우지 않고 정의·분모를 표시한다.

신규 위기 자료가 너무 적으면 과거 시장 전체를 재학습한 모델을 안전한 조건부 보장으로 포장하지 않는다. 적격 견적에 대한 예측 확률과 입고 시각의 보수적 하한/상한을 사용할 수 있으나, 신뢰구간이 넓으면 구매 선택을 보류한다. Conformal의 성능을 전체 장부 개선과 혼동하지 않는다.

### 7.3 선택 편향과 가격 로그: 정책 비교에는 어떤 자료가 필요한가

Saito, Aihara, Matsutani, Narita(2021), *Open Bandit Dataset and Pipeline: Towards Realistic and Reproducible Off-Policy Evaluation*, NeurIPS Datasets and Benchmarks 2021. https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html .

[실증·방법] 일본 ZOZOTOWN 전자상거래에서 여러 행동정책의 로그와 평가 Python 도구를 공개하여 가상 정책을 과거 로그로 비교할 수 있게 했다. 그 데이터는 트럭 공급자의 실측 자료가 아니다.

[제안] 운송 가격 실험 로그에서 X(요청 전 상태), A(실제로 제안/선택한 가격·서비스·운송사), b(A|X)(선택확률을 알 수 있는 경우), Y(실제 정산/성공/입고), 종료 및 취소 원인을 기록한다. 단일 결정의 역확률 가중 평가(이산 행동, 비용 Y):

$$
\widehat V_{\rm IPS}(\pi)=\frac{1}{n}\sum_{i=1}^n
\frac{\pi(A_i\mid X_i)}{b(A_i\mid X_i)}Y_i.
$$

정책 π가 양의 확률로 선택하는 행동에 b>0이라는 overlap, 적절한 조건부 교환가능성, 행동확률의 정확성, 일관성 등의 조건이 필요하다. 이 식은 단일 행동 모형의 확률 가중 추정이며 공동 공급과 전체 시뮬레이터의 장기 정책 가치를 곧바로 식별하지 못한다. 시계열 상호작용은 짝 시뮬레이션을 우선한다. 실물 운송 중 위험한 임의 가격 실험을 권고하지 않으며 적격 견적·비위험 요청에서 합법적으로 기록된 자료 또는 합의된 파일럿을 사용한다.

특히 높은 가격이 종종 긴급·혼잡 운송에만 제시되면 관측된 가격-수락 상관은 인과적 가격 탄력성이 아니다. 외부 시장 상태가 공통 교란이고, 보지 못한 가격 구간의 탄력성은 not found로 유지한다. 가짜 개별 반사실을 만들지 않는다.

### 7.4 예측오차가 아니라 의사결정 손실을 검증

Adam N. Elmachtoub & Paul Grigas(온라인 2021, 권호 2022), *Smart “Predict, then Optimize”*, Management Science 68(1), 9–26. https://doi.org/10.1287/mnsc.2020.3922 . [이론·계산] 비용벡터를 예측해 최적화하는 문제에서 예측 오차가 실제 최적화 해의 손실로 이어지는 정도를 학습에 사용한다. 선형 비용 문제의 SPO 손실을 다음과 같이 표현할 수 있다.

$$
w^*(c)\in\arg\min_{w\in S}c^\top w,\quad
\ell_{\rm SPO}(\hat c,c)=c^\top w^*(\hat c)-c^\top w^*(c).
$$

S는 실현가능 결정집합, c 실제 비용계수, ĉ 예측 비용계수, w 선택 결정. 우리 비선형 이산사건 장부 및 확률적 공급에 논문의 선형 비용 이론이 직접 성립한다고 주장하지 않는다.

[제안] 동일한 적격 후보군과 동일한 시뮬레이터 상태에서 가격/ETA/수락 모델 A와 B로 정책을 실행한 후, 실제 축약 장부 및 전체 장부의 짝 차이를 측정한다. 예측 MAE가 개선되어도 정지/지각/OTIF 또는 합법성 판정이 악화되면 채택하지 않는다. 완전미래 최적해와의 차이는 진단 상한일 뿐 실시간 정책의 실측 성능이 아니다.

## 8. 시드 논문을 이웃 분야의 눈으로 다시 읽기 — 수치와 전이 경계

이미 총론 §4–6에 자세한 숫자와 원문 표가 있으므로 전부 재인용하지 않는다. 지정된 두 시드를 다시 확인했다. 출판사 원 URL은 둘 다 직접 열 때 403; DB Schenker의 TU/e 최종본과 arXiv, TL 리뷰의 MIT 공개본으로 확인했다.

Ghilas, Hedtke, Weise, Van Woensel(2022), *Spot market versus full charter fleet: Decision support for full truck load tenders*, EURO Journal on Decision Processes 10, 100022. https://doi.org/10.1016/j.ejdp.2022.100022 ; https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf ; 원 시드 https://www.sciencedirect.com/science/article/pii/S2193943822000115 .

Acocella & Caplice(2023), *Research on truckload transportation procurement: A review, framework, and future research agenda*, Journal of Business Logistics. https://doi.org/10.1111/jbl.12333 ; https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/5/2080/files/2023/04/jbl_2023_caplice_acocella_truckload_trans_procurement.pdf ; 원 시드 https://onlinelibrary.wiley.com/doi/10.1111/jbl.12333 .

| 시드/기존 총론의 대표 수치 | 이번 해석 |
|---|---|
| DB Schenker 고객 2 고수요 월: 전량 스폿 €1.50M, 혼합 €1.36M(약 9% 절감, 표 9) | 스폿·전용의 대체 가능성은 비용 절감에 기여. 하지만 주어진 월간 수요에서 운송비 최적화이며 확률적인 즉시 배차 보장이 아니다. |
| DB Schenker 고객 1 고수요 월: 전량 스폿 €12.43M, 혼합 €12.18M(약 2% 절감) | 혼합이라는 전략 자체의 개선폭은 지역 OD 및 대체 조합에 따라 작을 수 있다. |
| DB Schenker 전량 FCT는 5사례 모두 전량 스폿보다 비쌈, 저자가 약 최대 16% 비용 불리함을 보고 | 무제한 외부 용량 가정으로 인한 유리함을 제거해야 한다. 전용 차량은 긴급 정지 회피에 유리할 가능성이 남는다. |
| Acocella, Caplice, Sheffi(2020), 공급 여유기/부족기 주 운송사 평균 주간 수락률 81.9%/68.5% | 계약 운임과 수락은 별개. 기한 내 유효 입고율은 더 세부적인 지표다. |
| Scott, Parker, Craighead(2017), 계약 대비 스폿 평균 약 62% 프리미엄 | 계약 가격이 낮아도 대체 시장 조달이 비쌀 수 있다. 시장·분모가 다르므로 이를 TAKT 입력으로 고정하지 않는다. |
| 2026 DFW: 3.5–9.6% (별도 반합성 계산), 희소 연결에서는 열등 가능 | 새 목표는 호출을 무조건 늘리는 것이 아니라 보유/예약/스폿의 대체 조합을 함께 평가하는 것. |

앞의 DB Schenker 3행: 최종본 §5.2, Tables 8–9, 상기 TU/e URL. Acocella 등(2020) Transportation Research Part E 142, 102073: https://doi.org/10.1016/j.tre.2020.102073 ; Scott 등(2017) Transportation Science 51(4), 1086–1101: https://doi.org/10.1287/trsc.2016.0677 ; 두 행의 수치 자체는 기존 총론 §5에서 원 논문과 함께 확인한 내용을 최소한으로 인용한 것이며 이번 편에서 해당 논문 원시 자료를 재분석하지 않았다. DFW: https://arxiv.org/abs/2603.24574 .

이들 출처에서 자동차 공장의 30초 틱·수시간 이하의 긴급 운송에 대해 동일 지역과 차종으로 검증된 수락, 취소, 기한 내 입고, 청구 가격의 완전한 결합 분포: **not found**.

## 9. 벤치마크: 정적 경로 → 동적 정보 → 확률 스트레스 → 실측 조달의 층별 검증

기존 총론에서 SINTEF Homberger/Li-Lim, CATS, VRP-REP, OR-Tools 및 DB Schenker의 변환 규칙을 제시했으므로 이번에는 다른 공개 연구자 자료와 대회에 집중한다.

| 자료·연도 | 확인한 공개 자원 / 범위 | 우리 적용 | 부족한 것 |
|---|---|---|---|
| Torres 등 2022 | 수정 Solomon 기반 확률 공급 문제, 전문·crowd 차량 https://doi.org/10.1287/trsc.2021.1101 | 고정/가변 공급, 단일 차고에서 유한 공급의 소형 정확해 기준 | 수정 완료 파일·동일 소스 실행 검증 not found |
| DB Schenker 2022 | 최종본 변환·표·월간 사례 https://research.tue.nl/files/209017621/1_s2.0_S2193943822000115_main.pdf | FTL pickup/delivery 및 위탁 선택의 정적 회귀 | 원시 화물·실제 전량 견적 및 공개 변환 파일 not found |
| EURO Meets NeurIPS 2022 | quickstart의 instances, controller.py, environment.py, solver baseline https://github.com/ortec/euro-neurips-vrp-2022-quickstart | 요청이 시간에 따라 공개되는 재계획·정보 누출 검증 | 실제 외부 수락·취소·가격, BOM 없음 |
| Baty 등 2024 | 논문 및 연구자 코드 https://doi.org/10.1287/trsc.2023.0107 ; https://github.com/tumBAIS/euro-meets-neurips-2022 | ML 후보 및 조합 최적화 기준 | 계약·물류시장 이행 로그 없음 |
| Heakl, Shaaban, Lahlou, Takac, Iklassov 2025, SVRPBench | NeurIPS 2025 Datasets and Benchmarks Track, 500개 초과 도시 문제·최대 1000고객; 저장소 https://github.com/yehias21/svrpbench ; 논문 https://proceedings.nips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html | 교통 지연, 시간창, 다중 차고, 분포 변화 스트레스 | 차량 입찰·공장 재고·차량 공급 실패·자동차 지역별 보정 없음 |
| Saito 등 2021 | Open Bandit Dataset/Pipeline https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html | 행동·선택확률·결과 기록 및 OPE 실험 방법 | 화물 데이터가 아님 |
| Hwang 등 2026 | SpotLake 및 Zenodo 재현자료 https://zenodo.org/records/20351146 ; https://github.com/ddps-lab/spotlake | 공급 규모별 요청/결과 검증 로그, 시장 자료 계측 방법 | 트럭 조달 성공률·가격이 아님 |

[계산] SVRPBench 공식 초록은 분포 변화시 AM/POMO 같은 RL 해법의 성능 저하가 20% 이상인 비교가 있음을 보고한다. 정확한 세부 분모·실험 설정을 본문에서 확인하지 못해 다른 알고리즘의 모든 상황에서 열등하다고 주장하지 않는다. 공개 README에 데이터 생성 및 평가 코드가 설명되어 있다. https://github.com/yehias21/svrpbench/blob/main/README.md . 실행·라이선스 적합성에 관한 독립 검증은 수행하지 않았다.

### 9.1 변환 설계

[제안] 각 공개 문제를 다음 중 하나의 계층에서 검증하고 합쳐진 원시 시장 실증 자료로 간주하지 않는다.

- L0(정적): pickup-delivery 선후·시간창·차량 적재 및 비용 산술. DB Schenker 방식의 FTL 변환 또는 기존 Li-Lim.
- L1(동적): 공개 시간(epoch)까지 알 수 있는 주문만 정책에 전달. EURO-NeurIPS의 controller 역할을 TAKT 환경에 맞춰 구현. 동일 주문 순서·ID 확인.
- L2(공급): 요청·견적·만료·수락·취소·유한 동시 슬롯·가용 공유 풀 추가. Torres 유형의 확률 가용성, 정상/경색의 조건부 상태. 모든 계수는 합성 표시.
- L3(교통): SVRPBench 유형의 이동지연을 해당 공개 문제에만 추가하고, 원래 자동차 판의 교통 법칙은 별도 실험으로 유지.
- L4(실제 시장): 현지 제공자와 계약별 자료를 합법적으로 확보하여, 가격·수락·기한 내 입고의 결합분포와 장부 환산을 검증.
- L5(TAKT): 원래 생산 레시피, 작지, 재고, 교대, 법규, 장부와 통합한 짝 실험.

원자료의 ID를 유지하고 생성 규칙·난수 키·물리 단위·변환 버전·라이선스를 기록한다. 변환된 FTL 파일을 이번 조사에서 생성하거나 커밋하지 않았다. 현재 지시가 보고서 한 파일만 작성하라는 것이기 때문이다.

### 9.2 반드시 추가할 시장 로그

| 로그 | 필수 필드 | 분모 / 사용 |
|---|---|---|
| 요청 | request_id, timestamp, 관측 상태 버전, 지역, OD, 차종, 수량, 준비·희망·필요시각, 요청 서비스/가격 | 시도한 모든 고유 요청 |
| 견적 | provider 및 실제 pool ID, quote_id, 제시 시각, 유효기간, 확정/예상 구분, 전체 가격 구성 | 요청 중 견적 획득 및 미획득 |
| 수락 | accept/reject/timeout/withdraw, event time, 요청 시점의 선택 확률(가능할 때) | 모든 요청과 유효 견적 각각의 수락률 |
| 이행 | 차량·기사·배정·실제 출발·픽업·하역·검수, 실패/취소/노쇼, 원인 | 수락한 건 및 전체 요청의 기한 내 입고율 |
| 공급 상한 | 동시 요청 수, 고유 가용 차량 수 또는 상한, 예약 점유·해제, 중복 플랫폼 ID | 지역×시간×차종별 동시 성공률 |
| 비용 | 견적/인보이스/부대료/환불/취소료/미지급 의무 | 요청/성공/실패 각각의 실제 지출 |
| 생산 | 공장·품목·BOM·작지 ID·정지틱, 실제 물량·미완료·운송중 | 실제 정지 및 작지 장부, 기존 OTIF 분모 |

실패를 선택적으로 기록하지 않는다. 외부 업체가 제공하지 못하는 가격, 차량 잔여 근무시간, 지리적으로 중복된 차량의 ID 등은 누락 플래그로 남기고 보수적으로 상한을 둔다.

DB Schenker 원 자료, 2026 DFW 상업 데이터의 전체 공개 원시 거래 로그, 다섯 판별 실제 요청·실패·가격·용량 자료: not found. 공개 코드 저장소를 찾았다는 사실과 해당 코드가 상용 계약 데이터를 포함한다는 사실을 구분한다.

## 10. 29대+호출을 증차와 비교하는 추가 실험 — 등가 예산 및 강건성

### 10.1 실행 팔과 실험 목적

[제안] 총론의 팔을 상속하되 세 가지 신규 비교(유효용량 인증, 시장상관, 조합 가치)를 추가한다. 원래 외생 수요, 공급·교통 충격, 장부, 법규, 재고 및 도크 제약을 바꾸지 않는다. 각 판의 초기 위치·차량·기사 이력의 증차 규칙도 사전에 고정한다.

| 팔 | 보유 | 외부 | 비교 목적 |
|---|---:|---|---|
| A0 | 29 | 없음 | 기준판 |
| A_k | 29+k, k=1…11 | 없음 | 영구 증차 전체 비용-서비스 전선 |
| B_K | 29 | 유한 스폿 K, 실측 또는 명시적 시나리오 | 콜아웃 경제성 |
| C_M | 29 | 기간 예약 M, 유한 공급 및 이행 실패 | 예약권의 가치 |
| D | 29+k | 유한 예약/스폿 | 혼합 대안, 별도 비교 |
| B_ind / B_joint | 29 | 같은 단변량 주변분포, 독립/공동 상태 | 상관의 영향 및 과대평가 탐지 |
| B_det / B_stoch | 29 | 같은 확률 환경, 평균공급 정책/확률 정책 | 실제 VSS |
| B_item / B_combo | 29 | 동일 외부 조건, 개별 호출/조합 가치 정책 | BOM 및 투어 결합 이득 |
| O_K | 29 | 확정·즉시의 유한 용량 | 낙관 진단, 실제 채택 근거 아님 |
| Z | 29 | K=0 또는 모든 요청 거절 | 실패 회계와 물리 동등성 회귀 |

K,M,k 격자는 탐색용으로 사전 정의하며 시장 현실성은 별도로 입증한다. 예를 들어 K∈{0,1,2,4,8,11}, k∈{1,…,11}은 구조 시험이지 실제 Leipzig 공급대수가 아니다. C_M에서 외부 이행을 확정으로 설정할 경우 계약 증거가 없으면 O_K류 낙관 대안으로 표시한다.

각 증차 팔과 호출 팔의 평균 전체 운송 지출(고정 및 변동, 예약·실패 포함), 전체 장부, OTIF 및 생산 상태의 파레토 전선을 그린다. 먼저 사전 운영 예산을 동일한 기간 기준으로 맞춘 비교, 다음으로 서비스 동일 조건에서 총비용 비교, 마지막으로 제한 없는 비용-서비스 전선을 별도로 보고한다. 기간 예약/보유비는 실제 장부의 귀속 규칙을 사용하고 한 팔에만 전체 구매금액을 부과하지 않는다. 일반 시장 비용 단위를 TAKT 비용단위로 바꿀 환산 기준은 현행 장부 자료에서 확인, 없으면 not found.

### 10.2 기대 비용의 경계와 공동 시장 충격

[제안] 같은 증차 팔 A_k와 29대+콜아웃 B의 비용을 다음처럼 정리한다.

$$
\Delta=E[C_B-C_{A_k}]
=G-kF_H+E[C_{\rm buy}^B+C_{\rm own,var}^B-C_{\rm own,var}^{A_k}
+C_{\rm stop}^B-C_{\rm stop}^{A_k}
+C_{\rm late}^B-C_{\rm late}^{A_k}
+C_{\rm other}^B-C_{\rm other}^{A_k}].
$$

고정 장부상 경제성에 필요한 조건은 Δ<0이고 OTIF, 법 위반, 미해결 감사에 관한 판정 계약도 통과해야 한다. 위험 조정된 CVaR는 기본 장부를 바꾸지 않고 보조 지표로만 둔다.

$$
CVaR_\alpha(D)=\min_{\eta\in\mathbb R}\{\eta+(1-\alpha)^{-1}E[(D-\eta)_+]\},
\quad D=C_B-C_{A_k},\quad 0<\alpha<1.
$$

위 식은 손실 분포 상위 꼬리의 위험을 평가하는 형태다(다단계 조달에서 CVaR 사용: Merzifonluoglu https://doi.org/10.1007/s10479-024-05918-5 ). α는 사전에 선언한 분석용 신뢰수준이고 실제 시장 계수가 아니다. 확인 짝 수가 작으면 꼬리 추정이 불안정하므로 CVaR 수치의 과도한 정밀도 표현 금지.

다음은 하나의 추가 상시 차량과 한 위기에 대한 단순화된 해석 모형이다. 기간 고정비 F, m번의 독립적으로 비용을 합할 수 있는 위기, 성공시에만 지급하는 스폿가 P, 성공률 p, 성공시의 증차 대비 잔여 지연비 차이 d_s, 실패시의 증차 대비 비용 차이 d_f, 예약료 G와 요청당 비용 f를 가정한다. 증차와 호출의 그 밖의 비용은 같다고 놓는다.

$$
\Delta=G-F+m[f+p(P+d_s)+(1-p)d_f].
$$

따라서 p>0, m>0일 때,

$$
P< P^*=\frac{(F-G)/m-f-(1-p)d_f}{p}-d_s.
$$

p=0이면 가격으로 해결할 수 없고 G-F+m(f+d_f)<0만 계산된다. 이는 '위기에 대응하지 않아도 된다'가 아니라 비용 산술에 한정되며 서비스 조항을 통과해야 한다. 성공시 가격과 실패가 상관되어 있거나 비용 중복 또는 조합 효과가 있는 현실에서는 이 단순식을 사용하지 말고 위의 전체 장부 차이를 계산한다.

**가상 반례 표** (F=100, G=f=d_s=0, m=2, d_f=80; 비용단위 임의, 현지 추정 아님):

| p | P* (건당 비용단위) | 해석 |
|---:|---:|---|
| 1.0 | 50 | 완전 성공이어도 건당 50 미만이어야 단순 비용 우위 |
| 0.8 | 42.5 | 실패 노출 때문에 가격 상한 하락 |
| 0.5 | 20 | 가격이 낮아도 절감 여유 감소 |
| 0.375 | 0 | 무료 운송에서도 비용 우위 없음(경계) |
| 0.2 | -70 | 비음 가격에서는 개선 불가 |

계산은 (50−80(1−p))/p. 실패 비용이 상시 고정비 절감액을 넘는 영역은 가격 경쟁만으로 해결할 수 없다. m=위기 수가 많은 경우도 손익분기 상한이 낮아진다. 이 예제는 총론의 손익분기 구조를 공동위기에서 추정해야 하는 p와 d_f에 연결하기 위한 별도 가상 계산이며 실제 TAKT 측정값이 아니다.

### 10.3 공통 수요 충격 및 말기 감사

짝 시드 i에서 D_i=C_B,i−C_A,i로 정의한다. 원래 수요 ID, 수량, 납기, 외생 생산 충격과 시장 상태의 시간경로를 고정 키로 저장한다. 새 요청으로 이벤트 큐 순서가 달라져도 기존 난수 스트림을 소비해 원래 외생 수요가 바뀌지 않도록 스트림 분리/키 기반 추출을 사용한다. 공동 시장 상태는 양쪽 팔에 같은 잠재 경로를 부여한다. 정책에 공개되지 않은 미래 시장 상태는 테스트 기록에만 저장한다.

$$
\bar D=n^{-1}\sum_iD_i,\qquad
CI=\bar D\pm t_{1-\alpha/2,n-1}s_D/\sqrt n.
$$

독립 시드 짝, 평균 차이의 적절한 근사 가정 하에서 사용하는 기존 총론의 짝 평균 구간이다. 탐색 시드와 확인 시드를 분리하고, 가격·성공률·상관·리드타임을 탐색한 후 후보를 고정한다. 다중 비교 및 최소 검정력, 상대비용 마진의 승인된 수치는 기존 판정 계약을 우선하며 이번 조사에서 not found인 수치를 임의 지정하지 않는다. 비용과 OTIF의 짝 구간, 꼬리·최악 시드 및 위기 상태별 결과도 보고한다. 기존 통계 근거: Clark(1990), Winter Simulation Conference https://informs-sim.org/wsc90papers/1990_0066.pdf ; Law(2004), Winter Simulation Conference https://www.informs-sim.org/wsc04papers/009.pdf ; 기존 총론 §8.

종료 경계에서 아직 마감되지 않은 작지의 지각 비용이 0인 현행 장부를 그대로 유지하되 다음을 별도 감시:

$$
C_{\rm late,open}^{audit}(H)=\sum_{j:open\ at\ H}w_jq_j[H-d_j]_+.
$$

이는 경과한 미청구 비용의 진단이고, 현행 장부 총액을 임의 변경하지 않는다. 미완료 작지, 기한초과 물량, 재고·WIP, 외부 차량 운송중 물량, 미지급·환불 의무, 늦은 입고, 실패·취소/노쇼 비용을 동시에 표시한다. 외주로 미완료를 종료 경계 바깥으로 떠넘긴 팔이 장부만 개선하면 채택 불가. 원래 외생 수요를 취소·누락하지 않는다.

### 10.4 결과를 어떻게 반증할 것인가

현실 자료로 보정된 결합 파라미터 집합 R_real을 계약·시각·지역·장비·공급상한·가격 정보에 따라 사전 정의한다. 가상 격자 R_synth와 혼동하지 않는다.

- **채택 후보**: R_real 안에서 충분한 확인 시드의 동일 충격·동일 장부 비교 결과, 적격 증차 팔 대비 경제적 개선을 주장할 수 있는 비용 구간과 기존 OTIF/법규/blocked 작지 조건을 만족하고 외부 이행 실패/말기 감사에서도 숨은 손해 없음.
- **반증**: 측정된 R_real 안의 모든 적격 호출·예약 정책(또는 증명된 상한으로 포괄된 정책 영역)이 증차 전선을 넘지 못함. 관측 시장가가 손익분기 상한보다 높거나 필요한 공동·조건부 성공률이 실제 가능 범위 밖임을 불확실성까지 고려하여 보임. 유한 격자만 실행하고 연속 현실영역 전체를 반증했다고 주장하지 않는다.
- **보류**: 실측 R_real이 없거나 비용/서비스 구간이 경계를 교차하거나, 유효용량·외주 미이행 자료가 부족함. 가상 시장에서의 개선이나 유의하지 않은 결과만으로 채택/기각하지 않는다.
- **즉시 무효**: 미확정 외부 트럭을 생성, 운송 요청을 입고로 처리, 물량 누락, 수락·실패 비용 미계상, 위탁 차량 법규 면제, 상시와 호출의 초기 조건 비대칭, 미래정보 유출, 동일 시드인데 외생 수요 경로가 다름.

| 판/대안 | 실제 확인 짝 수 | 장부 차이/CI | OTIF 차이/CI | 위기 유효용량 | 실제 관측 가격·실패 | 결론 |
|---|---|---|---|---|---|---|
| Leipzig A_k vs B_K/C_M | not found | not found | not found | not found | not found | 미실행 |
| Regensburg/Skoda/Mikawa/Asan/Spartanburg의 각 실제 판 | not found | not found | not found | not found | not found | 미실행 |
| 공동 시장 경색 | not found | not found | not found | not found | not found | 미실행 |

Leipzig/Regensburg가 별도 판인지 하나의 모델링 지역인지 내부 정확한 판 ID를 따른다. 다른 지역을 잘못된 하나의 동일 분포로 풀링하지 않는다. 실험 결과가 없으므로 현 단계의 판정은 보류다.

## 11. 구현 순서, 근거의 한계 및 2021–2026 변화 지도

[제안] 우선순위는 ① 기존 29대·증차의 위기별 유효 용량 계측, ② 유한 외부 운송과 예약·가격·이행 상태 구현 및 회귀 검증, ③ 공급 상관과 대체 조합 진단, ④ 현지 로그 확보 및 보정, ⑤ 동일 비용-서비스의 확인 짝 평가, ⑥ 판정 계약에 따른 채택/보류/기각이다. 공급 시장이 실측되지 않은 상태에서 정교한 DFW·RL을 먼저 개발하지 않는다. 모델을 복잡하게 만드는 것 자체가 새 레버의 유익함을 입증하지 못한다.

| 기간 | 확인한 변화 | 새로운 방법 |
|---|---|---|
| 2021–2022 | 확률적 crowd 공급, 의사결정 기반 손실, OPE 및 분포 변화 대응 | https://doi.org/10.1287/trsc.2021.1101 ; https://doi.org/10.1287/mnsc.2020.3922 ; https://arxiv.org/abs/2106.00170 ; https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html |
| 2023–2024 | 공동위기 발전기 미이행, 의료 임시인력 비용, 클라우드 중단 실험, 동적 경로 ML+최적화 | https://www.pjm.com/markets-and-operations/winter-storm-elliott ; https://www.gao.gov/products/gao-24-106447 ; https://doi.org/10.1145/3589334.3645548 ; https://doi.org/10.1287/trsc.2023.0107 |
| 2025–2026 | 모든 전력 자원의 한계 ELCC, 가격 의존 불확실성, 확률 라우팅 벤치마크, 계약·스폿 공동 최적화와 스폿 실측 아카이브 | https://www.pjm.com/planning/resource-adequacy-planning/effective-load-carrying-capability.aspx ; https://doi.org/10.1016/j.ejor.2024.12.023 ; https://proceedings.neurips.cc/paper_files/paper/2025/hash/ad0e5a0e026f1b0ff259140564d18680-Abstract-Datasets_and_Benchmarks_Track.html ; https://arxiv.org/abs/2603.24574 ; https://zenodo.org/records/20351146 |

정립됨/제한/미검증 구분:

- [정립 또는 공식] 계약이나 표시된 공급용량이 실제 위기 이행과 같지 않음을 전력 사건과 클라우드 서비스 문서가 보여준다. 제도 및 해당 서비스의 성질이다. 모든 자동차 공급자의 계약 성질이라고 일반화하지 않는다.
- [실증 제한] GAO의 병원 표본과 클라우드의 프로비저닝 기록은 서로 다른 산업의 실제 사례다. 상관, 표본 선택, 기간 및 상품 차이 때문에 수치를 TAKT에 직접 전달할 수 없다.
- [계산·이론 제한] Torres, Merzifonluoglu, Baty, Cao 등의 결과는 각 모델 가정·벤치마크에 국한. 2026 Kaminsky 등은 preprint이며 대규모 시장에서의 결과다. 현지 계약의 이행 능력을 확정하지 않는다.
- [제안] 유효 보유대수 등가치, 위기 p_j, 가격·슬랙 공동 정책, 상태 전이 hazard, 조합 가치 J, 공동충격 팔, 가상 손익분기 표는 이번 보고서의 설계 선택이다. 기존 장부, 법규, 외생 수요와 실제 구매 결정을 변경하지 않았다.

조사 한계: 일반 웹 검색으로 찾은 대표적인 2021–2026 원출처를 우선했고 체계적 문헌고찰의 전수성은 주장하지 않는다. DB Schenker와 Acocella–Caplice의 지정 출판사 URL은 403으로 공개 대학 PDF를 사용했다. DB Schenker PDF 표 9, MIT 리뷰 표지 및 PJM 보고서 페이지의 이미지 요청은 캐시 실패하여 텍스트 추출/공식 HTML로 대조했다. SVRPBench 공식 proceedings 직접 열기도 캐시 실패하여 공개 초록 검색 결과 및 연구자 README로 확인했다. Hikima & Takeda, Joshi & Luong 등의 세부 수리 증명이나 전체 계산 자료는 열람하지 못해 초록 범위 밖의 수치를 인용하지 않았다. SpotLake 5.4GB 아카이브는 등록정보를 확인했을 뿐 내려받아 실행하지 않았다. 코드와 데이터는 링크와 공개 설명을 확인했으며 실제 설치·실행하지 않았다. 2026년 새 논문의 동료심사 상태 및 대상 지역별 실제 시장의 최신 수락·가격 자료는 not found. 실제 TAKT 엔진 및 원시 장부를 실행하거나 수정하지 않았다. 29대+호출 우월성의 실증 판정은 따라서 보류한다.

## 12. 이 관점이 우리 사례에서 바꾸는 것 → 출처

| 권고(이웃 분야·최근 연구의 추가 변화) | 지지 근거 URL |
|---|---|
| 평균 차량 대수 대신 공동위기와 도착 마감 조건부 유효 용량, 보유대수 등가치 계산 | https://www.pjm.com/planning/resource-adequacy-planning/effective-load-carrying-capability.aspx ; https://www.pjm.com/markets-and-operations/winter-storm-elliott |
| 외부 예약료·행사료·실제 확보·미이행을 분리하고 공급자 점수와 실제 이행을 대조 | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-pricing-billing.html ; https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-sps-works.html ; https://zenodo.org/records/20351146 |
| 공동 수요·공급 경색 및 가격·실패의 결합분포를 검증하고 무한 스폿·완전 신뢰 백업을 제거 | https://www.gao.gov/products/gao-24-106447 ; https://doi.org/10.1007/s10479-024-05918-5 |
| 보유·예약·스폿을 함께 결정하고, 적격 운송 묶음과 BOM 조합의 희소성을 반영 | https://arxiv.org/abs/2603.24574 ; https://doi.org/10.1287/trsc.2021.1101 |
| 유효기간·슬랙·관측 상태별 가격과 호출 제어; 예측 후보를 물리 최적화로 검증 | https://doi.org/10.1287/mnsc.2022.00832 ; https://doi.org/10.1016/j.ejor.2024.12.023 ; https://doi.org/10.1287/trsc.2023.0107 |
| 실패를 포함한 전체 요청 로그, 분포 변화·선택 편향 검증, 예측 정확도보다 장부상의 결정 성능 검증 | https://www.jmlr.org/beta/papers/v25/22-1218.html ; https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/33e75ff09dd601bbe69f351039152189-Abstract-round2.html ; https://doi.org/10.1287/mnsc.2020.3922 |
| 공개 동적/확률 문제로 회귀 검증하되 시장 실측으로 오인하지 않기 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/tumBAIS/euro-meets-neurips-2022 ; https://github.com/yehias21/svrpbench |
| 29대+유한 호출과 증차의 전체 비용·서비스 짝 평가, 현실 영역 개선 불가 시 기각, 끝점 미완료 감사 | https://doi.org/10.1016/j.ejdp.2022.100022 ; https://doi.org/10.1111/jbl.12333 ; https://informs-sim.org/wsc90papers/1990_0066.pdf ; https://www.informs-sim.org/wsc04papers/009.pdf ; 기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X008/webgpt.md |
