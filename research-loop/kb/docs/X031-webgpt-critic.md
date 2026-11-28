---
id: X031-webgpt-critic
question_id: X031
domain: dispatch-loading
source: webgpt-critic
title: 전기트럭 충전 대기와 잔량 제약
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #7 — 전기트럭을 도입했을 때 운송 능력과 전력 설비 병목을 함께 계산할 수 있어야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X031 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 전기 트럭–공유 차고지 충전 배차의 거짓 타당성: 실패, 무효과, 역전 조건과 반증 시험

조사일: 2026-11-28. Deep Research 미사용. 기존 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X031/webgpt.md 를 먼저 읽고 출처 및 목차를 대조했다(조회 당시 blob b7d3b2aacc9a4267bacb6c55e9ef3258d3a5585b). 그 문서의 기본 EVRP, 비선형 충전, FASTSim, 공유 포트와 결정적 시험 설명을 반복하지 않고, 일반 보고서에서 쓰지 않았던 현장 평가·비판적 계산 실험·공개 벤치마크를 중심으로 작성한다. 사용자가 지정한 세 NLR 시드 자료는 예외적으로 다시 확인한다.

## 0. 요약 — 무엇이 실제로 반증되었는가

**전기 트럭의 경로 타당성은 배터리가 충분한지와 충전소에 갈 수 있는지를 각각 검사해서는 인증되지 않는다. 예상 운행·충전량이 충분하더라도 실제 도착 시각, 배터리 수용전력, 충전 개시 실패, 포트/전력 공유, 교대와 중량 제약 때문에 일정이 무너질 수 있다. 반대로 여유 시간과 낮은 충전전력이 충분한 차고지에서는 복잡한 제어가 실질적인 이익을 주지 못할 수 있다.**

이 결론은 전동화 일반에 대한 부정이 아니다. 실패를 관찰한 조건에서 성공을 일반화하지 않고, 성공 사례를 실패 사례의 반례로도 인정하는 것이다.

| 구분 | 확인한 반대 증거 또는 무효과 | 적용 한계와 출처 |
|---|---|---|
| 현장 실패 보고 | 미국 캘리포니아 중량 화물 운송사: 기대 최소 150 mi에 비해 시험 최대 90–100 mi. 다른 전기 세미트럭 운송사는 공용 충전기 불능으로 간헐적 방전을 보고했다. | 운송사 관리자 인터뷰/현장 평가, 통제 시험 원시로그는 아님. Cadmus Group·CLEAResult Energetics 외, 2025, CPUC 평가보고서: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf |
| 현장 장애 보고 | 영국 Electric Freightway: 충전기 고장 외에 개시 실패, 저속 충전, 모든 포트 사용 중이 각각 보고됨. 배차 담당자의 충전 일정 방해에 대한 응답도 엇갈림. | Hitachi ZeroCarbon, 2026, Electric Freightway Report 4, Figs. 65–67; 설문 응답이지 사건 발생률 아님. https://www.hitachizerocarbon.com/wp-content/uploads/2026/03/Electric-Freightway-report-4-final-report.pdf |
| 실측 기반 계산 반례 | 기존 디젤 운행의 전동화 모델에서 차고지 기회충전까지 허용해도 전체 투어를 수행하지 못한 사례. | Tanvir et al., 2021, Transportation Research Record: https://doi.org/10.1177/0361198120957325 |
| 계산 실험 | 충전 대기시간 평균을 계획에 포함해도 무작위 대기시간 재생에서 상당한 실패가 남는다. 넓은 시간창에서는 효과가 작거나 없는 경우도 확인. | Keskin, Akhavan-Tabatabaei & Çatay, 2019, Winter Simulation Conference: https://www.informs-sim.org/wsc19papers/165.pdf |
| 반대 방향의 관측 | 일부 유럽 중량 트랙터·트레일러 사례에서는 계산 주행거리가 제조사 공시보다 길었다. 고장 없는 정상 운행에서 일률적으로 큰 에너지 안전계수를 적용하면 수행 가능한 일을 버릴 수 있다(후자는 본 보고서 추론). | Ragon, 2025, ICCT 현장자료 보고서: https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf |
| 대규모 관측 기반 결과 | 초기 중국 전기 트럭의 이용률과 디젤 대체 가능성이 낮았으나, 기술·이용패턴을 바꾼 모형에서는 개선 가능. | Zhao et al., 2024, Nature Energy 9:1427–1437: https://doi.org/10.1038/s41560-024-01602-x |
| 직접적인 독립 재현 실패 | 동일 전기 트랙터의 SOC·화물·실제 포트 장애를 사용해 기존 X031 알고리즘을 독립 재현하고 실패를 보고한 논문: not found. | 해당 자료 없음과 알고리즘이 실패했다는 증거는 구별한다. |

### 0.1 범위와 증거 등급

- 내부 가정: TAKT의 공장 간 집배송, 트랙터·트레일러·화물·정차의 분리, 30초 틱, Leipzig 24,780틱(약 8.6일), 동일 시드 짝 비교. 출처: 제공된 00-PROJECT-BRIEF.md, 2026-11-28(내부 자료, 공개 URL: not found). 다른 판의 실제 차종·운송사·기후 분포가 동일하다고 가정하지 않는다.
- 충전 가능한 구동 배터리를 탑재한 트랙터를 중심으로 한다. 기본 트레일러는 수동형이되 냉장·전동 트레일러는 별도 전원/부하일 수 있다. 공용 차고지에 있는 포트만 사용한다는 기본 가정과 외부 충전/비상 대체가 허용되는 확장 가정을 분리한다. 내부 설계 제안이지 공개 현장 관측이 아니다.
- [확립] 에너지·질량·시간 보존과 자원 용량의 산술적 필요조건, 조건이 명시된 수학적 반례. [실측] 센서/계량기 기록이나 실차 시험. [현장 보고] 관리자 인터뷰 또는 설문. [모델] 관측 입력에 전동차 모형을 적용한 결과. [관행/모형 선택] 계획 편의상 사용하는 상수·평균·대기열·시간창 등의 근사. [제안] 우리 연구 라이브러리의 검사 계약.
- [미확인/논쟁] 보편적 충전 정책의 우월성, 최적 예비 SOC, 특정 차종의 수용전력 전이, 차고지 장애 발생률 및 복구 분포. 직접적인 독립 재현, 영가설 검정의 null result와 단순 무효과 사례는 구분한다.
- 본문 수식과 합성 예제는 명시한 가정에서 직접 유도한다. 문헌과 같은 형태의 제약이더라도 본 보고서에서 만든 판정 기준·숫자를 문헌의 실제 측정치라고 쓰지 않는다. 검색 결과의 공식 원문/기관 저장소/출판사 초록을 확인했으며 파일 다운로드 및 현장 검증을 수행한 것은 아니다.

## 1. 현장에서는 무엇이 무너졌는가

### 1.1 주행거리 공시와 실제 집배송의 간극: 중량 운송

Cadmus Group, CLEAResult Energetics 등(2025), *Standard Review Projects and AB 1082/1083 Pilots: Evaluation Year 2024 (Year 4), Third-Party Evaluation Report*, CPUC 공개 평가보고서, Heavy Freight Operator Site(인쇄 p.221). URL: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf

| 현장 입력/관측 | 평가보고서 내용 | 회의적 판정 |
|---|---|---|
| 차량 | Volvo VNR 전기 Class 8 트랙터 2대, 배터리 450 kWh | 총/가용 에너지 구분 확인 필요 |
| 화물 | 유제품 액체 탱커, 결합 총중량 80,000–88,000 lb(일부 허가 초과중량) | 트랙터 공차와 트레일러·화물 기여를 합치면 재배차의 질량 변화가 누락 |
| 운행 | 1일 왕복 70–80 mi | 실제 한정된 경로에 맞춰 사용했음을 고려 |
| 시험 | 최대 거리 90–100 mi, 관리자 기대 최소 150 mi | 기대를 안전한 경로 거리로 사용하면 과대평가 |
| 충전 | 두 개의 듀얼 포트 150 kW DCFC; 초기 통신 연결 문제가 있었고 전원 재시작으로 해결했다고 보고 | 설비 정격과 충전 개시 성공 여부는 별도 |

표 전 행의 출처: 위 CPUC 원문. 이 사례의 450 kWh를 전부 소비했다고 가정하여 kWh/mi를 계산하면 안 된다. 실제 초기/종료 가용 SOC, 질량별 반복 횟수, 팩 온도, SOC별 충전곡선, 동일 트랙터의 빈 트레일러/만재 주행 쌍은 not found. 공시 주행거리 자체가 허위라는 뜻도 아니다. 150 mi는 관리자 기대치이고 해당 차량의 인증값이라고 확인되지 않았다.

[합성 산술] 거리 기대 대비 차이 지표를 $r_R=(R_{\rm tested}-R_{\rm expected})/R_{\rm expected}$로 정의하고 분모를 150 mi로 놓으면 −40%에서 −33.3%이다. 150 mi 초과 기대의 경우 이 수치와 다르다. 이 값은 해당 인터뷰 숫자의 단순 비율로 전기 트럭 전체의 거리 오차 분포가 아니다. 출처: 같은 CPUC 보고서.

### 1.2 충전소가 물리적으로 있어도 다음 운행이 성립하지 않는다

같은 CPUC 2025 보고서의 별도 Heavy Duty Freight Operator Site에는 Freightliner eCascadia 세미트럭 92대(400 kWh 배터리), 디젤 트랙터 10대가 등장한다. 운영자는 야간 교대 중 약 60%에서 운전자의 근무를 완료하도록 트럭을 바꿨고, 통상 돌아올 때 배터리의 65–70%를 사용했으나 제휴 공용 충전기의 불능으로 간헐적 에너지 고갈을 경험했다고 보고했다. 디젤 대비 적재능력 약 4,000 lb 희생 추정도 나온다. 출처: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf (차량·충전기 현장 사례).

이 사례가 특히 중요한 이유:

1. 트럭 교체를 허용하면 화물의 집배송은 이어지더라도 원래 트랙터의 가용시간은 늘어나지 않는다. 고장 없는 동일 트랙터 1대가 계획을 완료했다는 잘못된 해석을 금지한다(우리 원장 설계 제안).
2. 해당 현장의 공용 캐비닛은 원래 전력 인입 조건 때문에 1.5 MW 정격에서 각각 300 kW 낮춰 운영됐다. 네 캐비닛에 연결된 16개 듀얼 포트 디스펜서와 차량의 서로 다른 입력 전류를 활용하기 위해 직원이 충전 순환을 조정했다. 정격·디스펜서 수·차량 수만으로 처리 능력을 추정하면 부정확해진다. 출처: 같은 CPUC 보고서, Chargers and Charging Usage Patterns.
3. 충전 가능한 장소는 미래 시점에 반드시 사용 가능하다는 계약이 아니다. 공용 충전기 불능은 예비량만의 문제가 아니라 비상 운행/회복 정책의 검증 대상이다. 위 현장은 공용 충전소 사고이므로 사설 차고지 고장률로 직접 이전하지 않는다.
4. 같은 평가의 관리자 추정에는 24시간을 넘기는 비가동 사례가 전기와 디젤에서 달랐다는 보고도 있으나, 정확한 사건수·노출시간과 운행조건 보정 자료는 not found. 따라서 이를 전체 플릿의 정량 신뢰성 모수로 쓰지 않는다.

### 1.3 영국 전기 HGV: '고장률' 하나로는 표현할 수 없는 장애

Hitachi ZeroCarbon Limited(2026), *Electric Freightway Report 4 – Final Report*, UK 전기화 실증 최종보고서, Figs. 65–67. URL: https://www.hitachizerocarbon.com/wp-content/uploads/2026/03/Electric-Freightway-report-4-final-report.pdf

차고지 장애 유형에 대한 Fig. 67의 응답 집계(사건 로그나 서로 독립인 장애 발생 건수가 아니다):

| 장애 유형 | 응답 빈도 | 우리 모형에 필요한 별도 상태 |
|---|---:|---|
| 충전기 불량 | 21 | 설비 사용불가 |
| 충전 세션 개시 실패 | 20 | 연결 성공 / 전력 공급 실패 |
| 충전이 예상보다 느림 | 19 | 수용전력/실제 할당전력 저감 |
| 모든 포트 사용 중 | 14 | 작동 가능하지만 점유 |
| 그 외 | 8 | 미분류 |
| 접근 차단 | 4 | 베이 및 차량의 접근 가능성 |
| 모름 | 2 | 미확인 |
| 결제/인증 실패 | 1 | 권한 및 세션 상태 |

출처: 위 보고서 Fig. 67. 이 표의 분모를 총 충전 세션 수로 오해해서 확률로 바꾸면 안 된다. 보고서 Fig. 66은 장애를 경험하지 않았다는 응답 33%, 드물게 경험한다는 응답 29%도 보고한다. Fig. 65의 배차 담당자 설문 표기 표본은 23명이며 '충전이 계획을 방해하지 않았다'에 대한 긍정·부정·중립 의견이 혼재한다. 즉 실패의 존재가 전체 시스템의 실패를 뜻하지 않는다. 실제 포트-시간 장애율, 사건당 복구시간, 비가동의 연속상관 자료: not found.

### 1.4 실제 운행이 적은 차량을 평균에 넣으면 1:1 대체를 과대평가한다

Zhao, Pei; Zhang, Shaojun; Santi, Paolo et al.(2024), *Challenges and opportunities in truck electrification revealed by big operational data*, Nature Energy 9, 1427–1437. https://doi.org/10.1038/s41560-024-01602-x ; 출판사 https://www.nature.com/articles/s41560-024-01602-x

연구는 중국 전기 트럭 61,598대의 연간 기록을 분석했다. 해당 연구의 초기 차량군과 비교 방법에서는 전기 배달 트럭의 23%, 전기 세미트레일러 차량군의 30%가 디젤과 1:1 대체 가능했고, 수송 수요 일치에 필요한 전기 차량의 평균은 디젤 한 대당 각각 3.8대, 3.6대로 산출했다. 여기의 semi-trailer 분류는 전기 트랙터를 포함한 차량군의 표현이며 비구동 트레일러가 전기를 소비한다는 뜻이 아니다. 이는 관측 자료 기반 대체능력 계산 결과이지 같은 경로에 디젤·전기 차량을 무작위 배정한 실험이 아니다. 같은 연구에서 배터리 에너지 밀도와 운용 개선을 결합한 미래 시나리오의 세미트레일러 대체율은 85% 이상까지 높아질 수 있었다. 출처: 위 논문 초록.

이 수치를 TAKT의 차량대수 승수로 쓰지 않는다. 초기 기술세대·선택된 운행·다른 배차 방식의 효과가 포함되어 있기 때문이다. 공개 그림 자료와 비용/배출 자료는 있으나 개별 차대의 상세 자료와 코드에는 저자 요청이 필요하다. 출처: 논문 Data/Code availability 및 https://doi.org/10.6084/m9.figshare.24421210 . 원시 전기차-트랙터-화물-정차-충전 큐 결합자료: not found.

## 2. 알고리즘 반대 증거 — 평균을 쓰면 정해, 복잡하게 쓰면 만능이라는 두 오류

### 2.1 직접적인 계산 실패: 대기열의 평균을 알아도 일정 신뢰성은 보장되지 않는다

Merve Keskin, Raha Akhavan-Tabatabaei, Bülent Çatay(2019), *Electric Vehicle Routing Problem with Time Windows and Stochastic Waiting Times at Recharging Stations*, Proceedings of the 2019 Winter Simulation Conference, pp.1649–1659. DOI https://doi.org/10.1109/WSC40007.2019.9004766 ; 공개 전문 https://www.informs-sim.org/wsc19papers/165.pdf .

Table 6의 계산 실험 결과를 아래처럼 재정리했다. 수치와 분모는 논문의 모의 시나리오에서 경로해의 타당성 확률을 평가한 평균 신뢰성으로, 실제 차량 또는 충전기 사건 발생률이 아니다.

| 충전소 가정 이용률 | 대기 무시 계획의 신뢰성 | 평균 대기 반영 계획의 신뢰성 | 차이(직접 계산, pp) |
|---:|---:|---:|---:|
| 10% | 85% | 95% | +10 |
| 40% | 60% | 80% | +20 |
| 50% | 55% | 69% | +14 |
| 80% | 35% | 47% | +12 |
| 90% | 45% | 61% | +16 |

출처: https://www.informs-sim.org/wsc19papers/165.pdf (Table 6, 인쇄 p.1657). 논문의 단일 충전기, 포아송 도착, 지수 서비스시간 가정에서의 결과다. 평균을 포함한 해도 신뢰성이 100%가 아닌 사례가 존재한다. 특히 최고 이용률의 결과가 80%보다 좋게 보이는 것은 혼잡에 대한 보편적인 개선 효과가 아니다. 일부 인스턴스가 불가능하고, 가능한 해가 더 큰 차량군을 사용해 충전 방문 자체를 줄이는 조성 변화가 나타난다. Table 2, 5 및 결론에서 넓은 시간창의 일부 경우에는 대기 효과가 작거나 없었다고 설명한다(같은 출처).

따라서 서로 다른 수의 트럭, 제외된 인스턴스, 서비스하지 않은 주문을 같은 분모로 비교하는 것을 금지한다. 논문 결과를 독립 재현한 우리 시뮬레이터의 숫자: not found.

### 2.2 확률·강건 최적화도 실제 안전 증거가 아니다

- Keskin, Çatay, Laporte(2021), *A simulation-based heuristic for the electric vehicle routing problem with time windows and stochastic waiting times at recharging stations*, Computers & Operations Research 125, 105060. 예상 대기로 계획한 뒤 시뮬레이션으로 시간창 위반에 대응하는 2단계 방법. 시간 위반은 벌점으로 처리하는 설계이므로, 벌점이 작다고 모든 안전·납품 조건이 성립한다는 의미는 아니다. 출판사 초록 직접 열기 403, 대학 저장소 초록 확인. https://doi.org/10.1016/j.cor.2020.105060 ; https://wrap.warwick.ac.uk/id/eprint/168751/
- Jeong, Ghaddar, Zufferey, Nathwani(2024), *Adaptive robust electric vehicle routing under energy consumption uncertainty*, Transportation Research Part C 160, 104529. 에너지의 불확실성에 대한 2단계 강건 모형과 비용/수요 불이행 위험의 절충을 계산 실험으로 제시했다. 가정한 불확실성 집합이 현장에 충분한지와 정책이 실제 정보만 사용하는지는 별도 검증이다(우리 추론). https://doi.org/10.1016/j.trc.2024.104529 ; https://www.sciencedirect.com/science/article/pii/S0968090X24000500
- Spinelli, Bezzi, Jabali, Maggioni(2026), *A stochastic electric vehicle routing problem under uncertain energy consumption*, Transportation Research Part C 183, 105480. SOC 임계값 기반 재충전 recourse를 포함하며 자료는 요청 제공이라고 명시한다. 독립 재생 없이 임계값·시나리오 축소를 그대로 받아들이지 않는다. https://doi.org/10.1016/j.trc.2025.105480 ; https://www.sciencedirect.com/science/article/pii/S0968090X2500484X

위 두 Transportation Research C 논문은 출판사 검색 색인의 저자·초록·데이터 문구까지 확인했으나 직접 페이지는 403이었다. 원문 전체를 읽었다고 하지 않는다. 구체 성능률, 현장 적용 성공률, 독립적인 통계적 null 결과: not found.

### 2.3 차고지 충전 가능성이 곧 전체 투어의 가능성이라는 가정의 실패

Tanvir, Noor, Boriboonsomsin, Gao(2021), *Feasibility of Operating a Heavy-Duty Battery Electric Truck Fleet for Drayage Applications*, Transportation Research Record 2675(1), 258–268. https://doi.org/10.1177/0361198120957325 ; 저자 소속 기관 초록 https://www.ornl.gov/publication/feasibility-operating-heavy-duty-battery-electric-truck-fleet-drayage-application

남부 캘리포니아 디젤 드레이지 20대의 초 단위 운행 자료를 바탕으로 전기차 소비전력과 SOC를 모의한 결과, 투어 사이 차고지 기회충전을 허용하는 시나리오에서도 서비스 가능한 투어는 85%였다. 나머지 15%는 해당 모델·시나리오에서 서비스할 수 없었다는 산술적 여집합이다. 이 수치는 실제 EV의 실패율이 아니다. 충전기 대기·고장 등 미포함 요인의 정확한 가정은 전문 접근 제한으로 확인하지 못했다. 위 출처.

Kotz, Fakhimi, Ledna, Lustbader(2024), NREL/FS-5400-91369, *Estimating Electrification Potential for Class 8 Regional-Haul Trucks*. https://research-hub.nlr.gov/en/publications/estimating-electrification-potential-for-class-8-regional-haul-tr/ ; https://www.osti.gov/biblio/2478235 . 기존 운행을 고정한 Tesla 세미트럭 모형(평균 1.78 kWh/mi)은 당시 배터리·충전 조건에서 완전한 운행 범위 충족에 어려움이 있었다. 충전이 어디서나 가능하다는 극단 조건에서는 해당 사이클 전부의 수행이 가능했다는 모형 결과가 보고됐다. Fact sheet 원문 PDF 직접 열기는 실패했으므로 상세 비율은 not found.

Paper, Balke, Rosborough, Brödel, Klein, Winkler, Lienkamp(2026), *Assessing battery electric truck feasibility in heavy-duty logistics fleets: Insights from GPS-based energy simulations and charging load profiles*, eTransportation 29, 100616. https://doi.org/10.1016/j.etran.2026.100616 ; 공개 코드 https://github.com/TUMFTM/truck_fleet_electrification .

| 연구에서 보고한 수치 | 의미/반대 해석 |
|---|---|
| 독일 6개 업체, 디젤 N3 차량 150대, 215만 km | 관측 GPS 입력이지 EV SOC 실측이 아님 |
| 투어 길이 중앙값 80 km | 길이가 짧아도 충전창은 별도 |
| 차고지 고출력 충전만으로 최대 88% 투어 가능 | 낙관적 상한 모형에서도 잔여 투어가 존재 |
| 큰 배터리 조건에서 89% 가능 | 이 비교의 정확한 설정/동일 분모는 전문 접근 제한으로 not found |
| 350 kW 충전 시 차고지 피크 2,450 kW까지 | 차량당 고출력이 항상 공급된다고 볼 수 없음 |

출처: 위 논문의 출판사 검색 초록(직접 열기 403). 결과는 상한 시나리오이며 공유 큐와 고장까지 검증한 실차 결과가 아니다. 이 자료를 쓰는 목적은 지역 운행을 모형에 입력한 뒤 상한과 실제 자원 제약 결과의 차이를 시험하기 위함이다.

## 3. 관측값의 전이와 반대 방향의 증거

### 3.1 유럽 중량 트랙터·트레일러 실차에서 관찰된 넓은 소비율과 충전창

Pierre-Louis Ragon(2025), *Real-world use cases for zero-emission trucks: Heavy tractor-trailers for goods transport in the European Union*, ICCT. 전문 https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; 공식 소개 https://theicct.org/publication/rw-use-cases-for-zet-heavy-tractor-trailers-for-goods-transport-in-the-eu-aug25/ .

대상은 30 t를 넘는 중량 트랙터·트레일러 91대의 사례이며, 소비전력 자료를 얻은 하위 표본은 일부 차종/기간에 한정된다. 본문에서 확인한 값:

| 항목 | 값 | 분모·전이 금지 |
|---|---:|---|
| 세 운송 유형 평균 소비율 | 116 / 110 / 107 kWh/100 km | 유형별 관측자료, 세 개의 독립 동일표본 실험 아님 |
| 관측 최소·최대 범위 | 92–150 kWh/100 km (0.92–1.50 kWh/km) | 개별 시계열의 안전 경계가 아님 |
| 충전 소프트웨어 자료 | use case 1 차고지 세션 1,200건 초과 | 운행일·트랙터 수를 분모로 바꾸지 않음 |
| 충전 시작 | 10–17시 80%, 12–15시 50% | 해당 세션 집계, 야간만 충전하는 모형의 반례 |
| 세션 지속 | 3시간 미만 45%, 8시간 초과 24% | 차량 체류시간, 유효 전력공급시간, 순 대기시간과 다름 |
| 평균 충전전력 | 43 kW | AC/DC 혼합, 평균 방식의 세부 가중은 not found; 350 kW 정격과 비교 시 경계 주의 |
| 제조사 명목 거리와 비교 | 유형별 평균 +11%, +15%, +19% | 소비율·용량·30% SOC 여유 가정에 기반한 계산 거리, 고갈까지 실주행한 관측 아님 |

전 행 출처: ICCT 전문 pp.6–10, Figs. 6, 8–10. 공식 소개 웹페이지의 소비율 단위 표기는 본문 그래프의 kWh/100 km와 일치하지 않아 본문 단위를 채택한다. 원시 payload와 개별 정차별 적재 정보는 보고서에서 확보하지 못했다고 명시한다. Fig. 10의 시작/종료 SOC 분포 표본은 1,645 세션으로 별도 표기되므로 위 1,200건 초과 집계와 강제로 합치지 않는다. 충전 중 BMS의 순간 곡선과 세션의 연결/무전력 구간은 원시자료 없이는 식별 불가.

[반대 결론] 실제 경로가 공시 시험보다 유리한 조건에서는 보수적 단일 소비율이 불필요한 충전·차량 수 증가를 낳을 수 있다. 그러므로 무조건 큰 계수로 대체하지 말고, 과대/과소 예측을 각각 기록한다. 계산 거리의 일반화도 금지한다.

### 3.2 기후·적재를 단일 배율로 이전하는 오류

Gwangryeol Lee, Jinhee Lee, Hyung Jun Kim, Suhan Park(2026), *Comprehensive analysis of energy consumption and driving range in small electric freight vehicles under diverse thermal and loading conditions*, Applied Thermal Engineering 295, 130648. https://doi.org/10.1016/j.applthermaleng.2026.130648 ; 저자 기관 초록 https://pure.konkuk.ac.kr/en/publications/comprehensive-analysis-of-energy-consumption-and-driving-range-in/

소형 화물 EV의 SAE J1634 시험(16시간 온도 침지, 초기 SOC 100%, 최대 객실 HVAC)에서 25°C 공차 기준 거리 283.9 km, 1,000 kg 적재 시 14.9% 거리 감소, −7°C에서는 49.7% 감소가 보고됐다. 냉동 부하를 구동 배터리가 맡는 가상 구성에서는 별도의 거리 저하도 계산했다. 실차 도로 시험은 열적 경향을 확인했다. 이 자료는 **소형 화물차**의 실험이고 Class 8/N3 트랙터의 추운 날 소비전력 배율로 사용할 수 없다. 또한 거리 감소율과 kWh/km 증가율은 동일하지 않다.

[유도] 동일 가용 에너지 $B$[kWh]일 때 $R=B/c$[km], $c$[kWh/km]이다. 거리 감소율 $r$이면 $c_1/c_0=1/(1-r)$; 예를 들어 14.9%의 거리 감소는 동일 $B$라는 가정에서 약 17.5%의 소비율 증가에 해당한다. 실제 $B$가 온도에 따라 변하면 이 환산도 성립하지 않는다. 위 연구의 거리 감소를 이용한 산술 예제일 뿐 실제 팩 가용량 변화를 식별한 값이 아니다.

기존 X031이 인용한 독일 ELV-LIVE 연구는 차량 19대의 eActros 표본에 한정된다. 연구의 별도 EVS38 문헌에 따르면 상세 속도·지형·외기 온도가 텔레매틱스에 없고 일부 변수는 외부 자료로 보완했다. 출처: https://www.oeko.de/fileadmin/oekodoc/Real-world-data-analysis-of-battery-electric-trucks-operating-in-Germany.pdf . 이는 실제 측정이 없다는 뜻이 아니라, 개별 변수의 효과를 정확히 분리하는 데 필요한 입력이 불충분하다는 뜻이다.

### 3.3 이전 금지 계약: 차종, 기후, 배터리, 형상과 시간의 범위

아래는 설계 권고이며 숫자 계수의 보편적 추정치가 아니다.

| 전이하려는 정보 | 필요한 동일성/보정 | 없을 때의 처리 |
|---|---|---|
| 소형 배송차 → N3/Class 8 | 구동계, 총중량, 공력, 보조부하 | 순위 비교 스트레스만; 수치 이전 금지 |
| 동일 차종 다른 트레일러 | 공차중량, 결합형상, 냉장전원, 화물 분포 | 차이의 방향도 검증, 차종 단일 평균으로 대체 금지 |
| 여름 → 겨울 | 외기/팩 온도, HVAC, 예열, 도로·풍속 | 기후 out-of-domain; 보수적 경계 또는 미검증 |
| 팩 A → 팩 B | 화학계·셀 구성·전압/전류·SOH·BMS·사용 가능 에너지 좌표 | 충전곡선 불명으로 처리 |
| 일회 운행 → 교대/연속 운행 | 실제 체류·도착 오차·예약·운전자 교체·도크 자원 | 운행일 연속 replay |
| 지역 → 지역 | 법정 적재/노선, 운송 패턴, 기후, 인프라 | Leipzig·Regensburg·Mladá Boleslav·Mikawa·Asan·Spartanburg 별도 인증 |

근거 방향: 소형차 시험 https://doi.org/10.1016/j.applthermaleng.2026.130648 ; 중량 차량 현장 https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; 중량 현장 실패 https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf . 실제 판별 차종 팩의 전체 충전곡선·저온 가용량·SOH별 파라미터·배터리 전이 검증: not found.

## 4. 반증을 가능하게 하는 최소 수학 — 평균 모델이 통과한 해를 어떻게 기각할 것인가

기본 EVRP 수식은 기존 X031에 있으므로, 여기서는 틀렸을 때의 검출 조건과 상한·하한을 정의한다. 다음 수식은 본 보고서의 보존식/필요조건 및 제안이다. 불확실성의 연구적 동기: https://doi.org/10.1016/j.trc.2024.104529 ; https://www.informs-sim.org/wsc19papers/165.pdf .

### 4.1 SOC 좌표 불일치와 주행 세그먼트의 최저점

가용 에너지 기준 $E_v(t)$[kWh], 가용 용량 $B_v$[kWh], $s_v=E_v/B_v$[-], 운행 예비량 $R_v$[kWh]로 두고, 제조사 BMS 값 $z$는 실제 가용 에너지 매핑 $E=f_v(z,T,SOH)$을 거쳐 사용한다. $T$는 팩 온도, SOH는 정의된 건강상태. 아래는 짧은 계산 구간에 $B_v$가 일정하다는 가정이며 실제 용량의 온도 의존성을 에너지 생성으로 바꾸지 않는다.

$$
E_{j+1}=E_j-e_j+q_j,\quad
e_j=e^{\rm traction}_j+e^{\rm aux}_j+e^{\rm reefer,tractor}_j-e^{\rm regen,accepted}_j
$$

$e_j$: 배터리측 구간 순소비량[kWh], $q_j$: 실제 저장 충전량[kWh]. 각 항의 계측 경계와 부호를 명시한다. 독립 트레일러 전원을 트랙터 배터리 원장에 포함하지 않는다. 포트 사용 불가/대기 시 $q=0$이며 대기 보조소비가 있을 수 있다.

$$
M_v=\min_{t\in[0,H]}(E_v(t)-R_v(t))
$$

$M_v$[kWh]가 음수이면 해당 실행은 불가능. 종점 $E_{\rm end}$가 충분해도 도중에 예비량 위반을 숨길 수 있다. 30초 틱 내부의 최대 방전·회생 구간을 분리하거나 보수적인 최소 경계를 저장한다. 재생기가 위반을 단순히 0 또는 reserve에서 clamp하여 정상 종료하면 위반 자체를 지운 것이다. 실제 SOC 지도·허용 오차: not found.

[기각 지표] $\delta_j=e_j^{\rm obs}-\hat e_j$[kWh]. 양수는 소비 과소예측이다. 순 에너지 오차 평균이 0이어도 연속 양의 오차가 누적될 수 있다. 최대 누적 오차 $\max_k\sum_{j\le k}\delta_j$[kWh]를 별도로 저장하고 도중 reserve와 비교한다. 회생 구간 앞에서 최저점이 생기는 경우 최종오차가 작다는 이유로 통과시키지 않는다.

### 4.2 적재 상태는 구간마다 바뀌고 에너지 기여는 완전히 분리되지 않는다

정차 전후 화물 집합 $L_i^-,L_i^+$, 인수/인도 집합 $U_i,D_i$를 사용한다.

$$
L_i^+=(L_i^-\setminus D_i)\cup U_i,\qquad
m_i=m_{v}+m_{r(i)}+\sum_{\ell\in L_i^+}m_\ell
$$

질량 kg, $v$는 트랙터, $r(i)$는 현재 결합 트레일러. 공차 정의에 포함되지 않은 운전자·별도 장치 질량은 추가한다. 정차 내 하역/적재 실제 작업 순서별로 축하중·적재 공간·선행조건까지 판정한다. 트랙터가 바뀌면 다음 구간의 SOC는 새 트랙터 팩을 사용한다.

동일 속도·기후·경사 조건 $w$에서 모델 에너지 $F(v,r,L;w)$를 kWh로 정의하면 다음 차이로 귀속할 수 있다.

$$
\Delta E_r=F(v,r,0;w)-F(v,0,0;w),\quad
\Delta E_L=F(v,r,L;w)-F(v,r,0;w)
$$

이는 순서 의존적인 반사실적 분해다. 하중이 바뀌면 구동계 효율이나 회생 한계도 바뀔 수 있으므로 물리적으로 독립인 항의 실측 분리로 승격시키지 않는다. 동일 차종·동일 노선의 트레일러/화물 대조 로그가 없으면 부분 식별만 가능하다. 현장 적재 제약 동기: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf ; https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf .

### 4.3 충전곡선과 정격: 일정의 낙관 하한, 보수 상한을 구분

충전 시작 $a$, 출발 한계 $d$[h], 도착 에너지 $E_a$, 필요 에너지 $E_*$[kWh]. 순저장 전력을 $p(E,t)$[kW]라고 한다. 이는 배터리 수용, 포트, 공유전력, 케이블 전류/전압, 손실, 보조부하, 고장 상태를 모두 반영한 값이다.

$$
E(t)=E_a+\int_a^t p(E(u),u)\,du
$$

독립적인 포트와 정상 환경에서 $p(E)>0$이고 SOC에만 의존하면,

$$
T_{\rm charge}=\int_{E_a}^{E_*}\frac{dE}{p(E)}\quad [h].
$$

$p_{\max}$가 전체 구간의 순저장 전력 상한이고 $p_{\min}>0$이 검증된 하한이라면

$$
\frac{\Delta E}{p_{\max}}\le T_{\rm charge}\le\frac{\Delta E}{p_{\min}},
\qquad \Delta E=E_*-E_a>0.
$$

따라서 피크 충전율로 계산한 시간은 낙관적 하한이지 보장이 아니다. 이 하한조차 마감까지 남은 시간을 넘으면 즉시 기각할 수 있다. 반대로 보장된 하한전력과 최대 대기시간을 포함해도 마감 여유가 충분하면 굳이 모든 후보에 정밀한 충전곡선을 풀 필요는 없다. 단, 고장 중 $p=0$인 경우 양의 하한은 존재하지 않으며 사용 불가 시간의 독립적인 경계가 필요하다.

SOC 변화 구간별 전력 $p_k$, 저장량 $\Delta E_k$의 실제 등가 전력은

$$
p_{\rm eq}=\frac{\sum_k\Delta E_k}{\sum_k\Delta E_k/p_k}.
$$

단위 kW. 에너지 구간으로 가중한 조화형 평균이다. 피크값 또는 무가중 산술평균과 다르다. 등가 전력도 특정 SOC 범위·차종·조건·무고장 가정에서만 유효하다. 서로 다른 SOC 창, 충전 중단, 고장 복구 조건으로 전용하지 않는다. 현장 동기: https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://www.hitachizerocarbon.com/wp-content/uploads/2026/03/Electric-Freightway-report-4-final-report.pdf .

### 4.4 공유 충전기와 전력 인입: 대기시간 평균도, 하루 총 kWh도 부족하다

단일 호환 플러그를 쓰는 기본 모형에서는 차량 $v$가 포트 $c$를 점유하면 $x_{vc}(t)=1$이다. 사용 가능 여부 $u_c(t)\in\{0,1\}$, DC 전달전력 $P_{vc}$[kW].

$$
\sum_v x_{vc}(t)\le1,\quad
0\le P_{vc}(t)\le x_{vc}(t)u_c(t)\min(P^{\rm port}_c,A_v(s,T,SOH),P^{\rm alloc}_{vc}).
$$

$A_v$: DC 입력 수용전력[kW]. 공용 전력 모듈의 DC 상한과 사이트 AC 인입 상한을 각각 적용한다.

$$
\sum_{v,c\in g}P_{vc}(t)\le P^{\rm DC}_{g}(t),\qquad
\sum_{v,c}P_{vc}(t)/\eta_{vc}(t)+P^{\rm other}(t)\le P^{\rm AC}_{\rm site}(t)
$$

$\eta_{vc}$: AC에서 해당 DC 전달까지의 변환 효율[-]; $P^{\rm other}$: 동시 건물 및 별도 보조부하[kW]. 내부 저장효율이 추가되면 중복 차감하지 않는다. 실제 듀얼 입력 트랙터는 복수 커넥터를 지원하는 별도 차량 규칙이 필요하다. 그때 $\sum_c x_{vc}\le1$을 기계적으로 적용하면 실제로 가능한 경우를 기각한다. 사례: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf .

전력 자원만을 대상으로 한 강력한 불가능성 필요조건: 충전 작업 $i$의 가능한 전체 서비스 창이 $[a_i,d_i]$이고, 필요한 배터리 순충전 에너지가 $Q_i$[kWh], 해당 시스템의 배터리측 순저장 공급 상한이 $\bar P(t)$[kW]라면, 어떤 시간 구간 $I$에서도

$$
\sum_{i:[a_i,d_i]\subseteq I} Q_i\le\int_I\bar P(t)\,dt.
$$

포트 전용 호환 집합에도 같은 검사를 한다. 충분조건이 아니다(개별 포트 충전 곡선, 순차 서비스, 접근, 운전자 제한 등은 별도). 하루 에너지 수요가 공급 이하라고 교대 직전 피크도 성립하는 것이 아니다. 이 검사는 계산량이 큰 스케줄 탐색 전의 기각용이다.

### 4.5 대기 분포의 오류: M/M/1과 정기 회차 도착

[확립, 조건부 수학] M/M/1에서는 포아송 도착률 $\lambda$[vehicle/h], 지수 서비스율 $\mu$[vehicle/h], 이용률 $\rho=\lambda/\mu<1$일 때 평균 큐 대기시간은

$$
\mathrm{E}[W_q]=\frac{\rho}{\mu-\lambda}.
$$

이 식을 적용한 연구: https://www.informs-sim.org/wsc19papers/165.pdf . 우리 시스템의 트럭은 미리 계획된 회차, 도크 마감, 교대로 동시에 들어올 수 있고 서비스시간은 SOC와 배터리 수용전력에 따라 다르게 계산된다(설계 가정). 따라서 위 확률 모형은 민감도 대조군일 뿐 자동 적용할 현장 분포가 아니다.

예를 들어 단일 포트에 4대가 동시에 도착하여 각각 0.5h 점유하는 합성 시험에서 평균 대기는 $(0+0.5+1+1.5)/4=0.75$ h, 최장 대기는 1.5h이다. 모든 차량에 0.75h만 더해 동일 시각 출발을 예측하면 개별 큐를 재현하지 못한다. 하루 총 에너지·포트 점유시간이 같더라도 도착을 흩뜨리면 다른 마감 결과가 나온다.

### 4.6 도착정보의 미래 누수와 강건/확률 판정의 조건

예측 도착 $\hat a_i(t)$, 실제 도착 $a_i$, 결정시점까지 관측된 정보 집합 $\mathcal F_t$를 별도로 저장한다. 배차/예약/충전 정책 $\pi_t$는 $\mathcal F_t$의 함수여야 한다.

$$
u_t=\pi_t(\mathcal F_t),\qquad
\hat a_i(t)\ne a_i\ \text{일 수 있음}.
$$

미래의 실제 도착과 고장 복구 시각을 사전 입력하면 완전정보 oracle일 뿐 배치 가능한 정책이 아니다. 같은 외생 시나리오에 대해 실제 알고 있는 정보만 주는 causal arm과 미래 사건을 아는 oracle arm을 나란히 비교한다. 계산 실험의 연구 동기: https://wrap.warwick.ac.uk/id/eprint/168751/ ; https://doi.org/10.1016/j.trc.2025.105480 .

강건 판정과 확률 판정의 정의(제안):

$$
\min_{\omega\in\mathcal U}M_v(\omega)\ge0,\quad
\Pr_{\omega\sim\mathcal P}\left[\forall v,t:\ E_v(t,\omega)\ge R_v(t,\omega),\ \text{hard constraints}\right]\ge1-\epsilon.
$$

$\omega$는 교통·도크·기후·고장·수용전력을 함께 포함한 시나리오, $\mathcal U$는 사전 선언된 불확실성 집합, $\mathcal P$는 그 결합분포, $\epsilon$은 전체 스케줄의 허용 실패확률. 집합 바깥이나 분포 변화에는 보장이 없다. $\mathrm{E}[M_v]\ge0$도 개별 시나리오 안전을 보장하지 않는다. 경로별 실패확률을 단순 합치거나 서로 독립으로 곱하지 않는다. 허용 $\epsilon$의 보편적 값: not found. 안전 제약을 비용 가중치로 교환하지 않는다.

## 5. 자료 라이브러리: 다운로드 가능과 검증 가능을 구분한다

### 5.1 세 시드 URL을 다시 확인한 결과

| 자료 | 확인 내용 | 적합한 검증 / 오용 |
|---|---|---|
| Fleet DNA, NLR | https://www.nlr.gov/transportation/fleettest-fleet-dna — 미국 상용차의 차급·업종별 운행 통계/시각화. 사이트에 공개되는 것은 자료의 일부. | 업종별 거리/시간 prior. 전 차대 원시 SOC·충전곡선·포트 대기를 얻었다고 주장하면 안 됨. |
| DriveCAT, NLR | https://www.nlr.gov/transportation/drive-cycle-tool — 인증 및 실제 운행 기반 고해상도 주행 사이클. | 속도 입력/회생/저속 운행 검증. 반복 붙이기만으로 실제 차고지 큐·화물·온도 연동을 만들 수 없음. |
| #231, Bruchon et al., 2024, NLR Data Catalog | https://data.nlr.gov/submissions/231 — 전국 집계 일일거리·차고지 체류·가능 충전부하 형태. | 운영일 조건부 통계. 실제 EV 포트별 기록 아님. 개별 차고지 ETA·SOC·고장과 조인 불가. |
| #162, Borlaug et al., 2021, NLR Data Catalog | https://data.nlr.gov/submissions/162 — 합성 15분 평균 부하 및 전력망 분석 결과. | 전력망 비교용, 30초 피크/포트 점유를 복원할 수 없음. 원래 비즈니스 민감 운행경로는 공개되지 않음: https://www.nature.com/articles/s41560-021-00855-0 |

#231 상세 설명에서 전체 운영일이 아닌 개별 업종의 **운영하는 날**에 대한 분포라는 점을 명시한다. 출처: Bruchon et al.(2024), *Depot-Based Vehicle Data for National Analysis of Medium- and Heavy-Duty Electric Vehicle Charging*, NREL/TP-5400-88241, https://www.nrel.gov/docs/fy24osti/88241.pdf (Section 4.1 검색 색인 확인; 이번 조사의 XLSX 원시 읽기 not found). 작업일 거리/체류의 주변분포를 독립적으로 샘플링하면 실제 거리–도착–체류 결합분포가 보존된다는 보장이 없다(수학적 추론).

DriveCAT의 예를 들어 California Port Drayage Creep Queue Cycle은 22.18분, 0.26 mi, 최대속도 12.46 mph라는 속도 사이클이다. 출처: https://www.nlr.gov/transportation/drive-cycle-tool . 이를 전부 '차고지 충전 가능 시간'으로 바꿀 수는 없다. 화물차가 줄을 서서 움직이는 시간과 충전기에 정차한 시간을 분리할 필요가 있다.

### 5.2 신규 공개 자료 — 반대 증거 검증용으로 우선 활용

| 자료·버전/기관 | 열어 확인한 제공 범위 | 제한 및 적합성 |
|---|---|---|
| Balke, Adenaw, Paper(2025), *Dataset of Trucks' Anonymized Recorded Driving and Operation*, Zenodo | https://zenodo.org/records/16411298 ; https://doi.org/10.5281/zenodo.16411298 ; https://github.com/TUMFTM/dt-cargo . 메타데이터 검색 색인에는 독일 N3 54대, 4개 플릿, 12개월, 126만 km 및 고해상도 속도 자료, 9.7 GB 압축 파일이 표시됨. | 논문 전체 표본 150대와 이 공개 레코드 54대는 같은 수가 아님. 최신 확장 자료 범위와 원시파일 스키마 검증: not found. 디젤 기반 입력을 전기차 실측으로 간주 금지. 직접 열기 429, 데이터 파일 미다운로드. |
| Paper et al.(2026), 공개 코드 | https://github.com/TUMFTM/truck_fleet_electrification — README의 main_data_analysis.ipynb, main_energy_sim.ipynb, 입력/출력·환경 파일 안내 확인. | 독립 실행 및 논문 수치 재현: not found. 코드 공개가 외부 실차 검증을 대신하지 않음. |
| Ahmad Bassaleh(2026), *The Electric Truck and Trailer Routing Problem with Time Windows*, Zenodo v1 | https://zenodo.org/records/20623639 ; https://doi.org/10.5281/zenodo.20623639 . 트럭/트레일러 적재용량, 시간창, 위치 타입, 배터리와 고정 거리당 소비·시간당 충전 계수의 벤치마크. | 적재·연결·경로 판정의 비교 자료. 상수 충전/고정 속도/유클리드 거리 가정이므로 실제 충전곡선 및 공유 포트의 타당성을 검증하지 못함. |
| Winkler, Atalık(2026), TUMFTM 기술 사양 데이터 | https://zenodo.org/records/20718063 — 사양 및 출처·유도 매핑 CSV 메타데이터. | 차량 사양 탐색용. 발표된 사양도 포함하므로 실측 kWh 및 연속 충전곡선으로 승격 금지. 파일 내용 미확인. |
| Caltech ACN-Data | https://ev.caltech.edu/dataset — 충전 세션 API/JSON, 과거 웹 인터페이스의 시간대 오류 공지(2019-10-10 이전 다운로드 시 7–8시간 오프셋 가능). | 충전 세션 로거 시간대·점유 데이터 처리의 부정 시험 후보. 중량 트럭 실제 수용곡선·고장율 검증용으로 쓰지 않음. |
| Zhao et al.(2024), Nature Energy 그림 데이터 및 Figshare | https://www.nature.com/articles/s41560-024-01602-x ; https://doi.org/10.6084/m9.figshare.24421210 | 이용률·대체 모형 비교. 원시 개별 운행·충전 기록과 코드의 무조건 공개: not found. |
| Ragon(2025), ICCT 세션 분포 | https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf | 실측 요약을 분포 점검에 사용. 차대별 원시 세션/SOC/화물 조인 테이블 공개: not found. |

접근 가능성은 조회일 기준이다. 공개 자료를 확보한 것과 열어서 내용을 확인한 것, 실행해서 재현한 것을 따로 저장해야 한다. 모든 현지 판에 사용할 동일 차대의 주행 전·후 SOC, 팩 온도, 연결 트레일러/화물, 실제 차고지 도착/출차, 요청/실제 전력, 장애/복구 및 예정 작업을 결합한 공개 데이터: **not found**.

### 5.3 관측되지 않은 세션과 잘린 운행일의 처리

[권고] 정상 완료된 세션만으로 충전 가능성을 평가하면 미개시, 중단, 대기하다 취소한 요청이 사라진다. 차고지 위치 기반 방문과 충전 세션은 별개의 레코드이며 예정된 운행과 실제 출발도 별개다. 현장 장애 증거: https://www.hitachizerocarbon.com/wp-content/uploads/2026/03/Electric-Freightway-report-4-final-report.pdf .

다음 세 개의 분포를 각각 만들되 공동 ID가 없으면 실제 결합분포라고 선언하지 않는다.

$$
D_{\rm dwell}=t_{\rm depot,out}-t_{\rm depot,in},\quad
D_{\rm plug}=t_{\rm unplug}-t_{\rm plug},\quad
D_{\rm queue}=t_{\rm plug}-t_{\rm request}.
$$

단위 h. 별도로 $D_{\rm energized}=\int \mathbf{1}[P_{\rm DC}(t)>0]\,dt$[h]. 예정 충전창, 실제 체류창, 실제 점유와 전력공급창의 분모를 각각 depot visit, session, request 및 port-hour로 명시한다. 마지막 관측일에서 아직 떠나지 않은 차량의 dwell은 우측 검열로 표시하고 0시간 또는 완료로 넣지 않는다. 충전 종료를 도크 서비스 완료와 동일시하지 않는다. 예를 들어 무전력 접속시간은 포트 점유시간에는 포함하지만 에너지 공급시간에는 포함하지 않는다.

## 6. 기존 일반 보고서에 없던 결정적 반증 정답지

이 절의 모든 숫자는 **합성 시험 상수**이며 관측 평균·권장 SOC·실차 운용 조건이 아니다. 시간 단위 h, 에너지 kWh, 1h=120틱이라는 내부 가정. 현장 동기: CPUC 장애·중량 https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf ; 큐의 계산 실패 https://www.informs-sim.org/wsc19papers/165.pdf ; 벤치마크 상수 가정 https://zenodo.org/records/20623639 .

### C01. 미래 예약을 알고도 실제 늦은 도착에 적응하지 못하는 경우

A와 B는 한 포트, 순충전전력 60 kW, 필요량 각각 30 kWh. A의 예상 도착 0h, 실제 0.4h, 출발마감 0.6h. B는 실제 0.1h 도착, 출발마감 0.7h. 연결 전후 시간 0. A가 실제 도착 후 즉시 충전해도 완료 0.9h > 0.6h로 불가능하다. B를 먼저 충전하면 0.1–0.6h로 B는 가능하다. 빈 포트에서 A의 늦은 도착을 무조건 기다리는 계획은 B까지 실패시킬 수 있다.

정답: A를 예정대로 완료했다는 로그는 기각. 실제 A 도착이 확인되기 전까지 미래를 알고 B를 배정한 정책은 oracle 라벨. 합리적인 causal 정책의 성능은 A의 ETA 갱신 시각/예약 해제 규칙에 따라 달라진다.

### C02. 같은 평균 에너지, 다른 연속 오차

가용 초기 에너지 100, reserve 20. 네 구간 예상 소비는 [20,20,20,20]. 실제 경로 X는 [30,30,30,−10], Y는 [10,20,20,30]. 두 경로 총소비 80, 최종 에너지 20. X의 중간 에너지는 70,40,10,20으로 reserve 위반. Y는 90,70,50,20으로 가능. 음수 구간의 회생 수용 및 주행 전력 조건이 가능하다는 시험 가정.

정답: 최종 에너지/총 오차만 비교하는 모형은 X를 거짓 통과시킨다. X에서 최대 누적 소비오차는 30 kWh. Y와 X의 구간 순서를 독립 무작위화하면 사건의 시간적 구조가 사라진다.

### C03. 하루 전력량은 충분한데 교대가 불가능

포트 2개, 순저장 공유 전력 상한 100 kW, A와 B는 둘 다 0.5–1h에만 접속 가능하고 각각 40 kWh 요구. 하루 공급량을 100×24=2,400 kWh로 표시할 수 있지만 실제 공통창의 상한은 50 kWh, 필요량 80 kWh. 어떤 제어도 이 조건에서 둘을 모두 완료할 수 없다.

정답: 시간창 기반 공급 필요조건에서 30 kWh 부족. 대체 트랙터나 다음 작업 변경이 없으면 불가능. 하루 총 kWh 및 포트 개수만 검사하는 모형 기각.

### C04. 정격과 사용가능률을 고정해도 고장 위치가 결과를 뒤집는다

포트 1, 순전력 100 kW, 50 kWh 필요, 차량 도착 0.5h, 출발마감 1.25h, 평가기간 2h. 두 장애 경우 모두 0.5h 동안 고장(기간 uptime 75%). 경우 L: 0–0.5h 고장, 도착 후 정상 → 완료 1.0h. 경우 P: 0.75–1.25h 고장, 0.25h 충전 후 중단, 재개 후 완료 1.5h → 마감 위반.

정답: 동일 uptime을 곱한 일정은 두 경우를 구별할 수 없다. 실제 가용구간과 포트 점유·복구 상태를 기록. 장기 평균 75%를 실제 차고지 고장률이라고 채택하지 않는다.

### C05. 독립 포트 장애와 공통 전원 장애를 혼동한 경우

두 포트, 차량 두 대가 동시에 각각 50 kWh 요구, 포트당 100 kW, 정상 사이트 순전력 200 kW. 공통으로 [0,0.5]h 전원 불능, 0.75h 마감. 정상 동시 충전 완료 0.5h이지만 공통 장애에서는 둘 다 1h에 완료. 포트 하나만 고장이라면 나머지 포트의 한 대는 0.5h 완료 가능하다. 두 포트 각각의 장기 주변 uptime이 같도록 다른 시간에 발생하는 독립적 장애와, 같은 시각에 집중되는 공통 장애를 추가로 비교한다.

정답: 공용 모듈·사이트·포트 고장 ID를 분리하고 공통 원인 사건을 복제하지 않는다. 보편적인 상관계수 및 실제 복구시간 분포: not found.

### C06. 과도한 정밀 모델이 오히려 안전한 배차를 제거하는 경우

차량은 100 kWh가 필요하고 도착 후 출발까지 3h. 정격 150 kW이나 해당 SOC 창에서 보장된 순전력 하한 50 kW, 최대 연결/큐 지연 0.5h라고 시험에서 지정한다. 보수 완료 상한 2.5h < 3h. 따라서 상수 **피크** 대신 검증된 하한의 스크리너는 이 경우 타당성을 안전하게 인증할 수 있다(나머지 적재·시간·에너지 제약 충족 가정).

반대 경우: 최대 대기 경계가 없거나 충전이 중간에 불능일 수 있으면 같은 인증은 불가능. 정답: 상세 최적화의 무조건적 필수성을 가정하지 않는다. 빠른 인증/기각/정밀검사 3분류로 구현한다.

### C07. 순서별 적재와 차대 전환

총 허용질량 36,000 kg, 트랙터 10,000, 트레일러 7,000, 화물 18,000. 처음 35,000 kg. 다음 정차에서 3,000 kg 인수 후 별도 정차에서 4,000 kg 인도하면 38,000 kg 구간이 생겨 기각. 반대로 4,000 kg을 먼저 인도하고 3,000 kg을 인수할 수 있다면 34,000 kg이지만 해당 시간창·선행·축하중·공간을 확인하기 전에는 타당성 미확정.

별도 시험: 트랙터 A에서 동일 화물 트레일러를 배터리 에너지 160 kWh인 B로 바꾼다. A의 에너지 40 kWh를 B로 복사하거나, 트레일러에 120 kWh가 더 생겼다고 기록하면 보존 위반. 두 트랙터의 이용 불가·연결시간을 합이 아닌 독립 원장으로 추적한다.

### C08. 고속 충전기가 일정에 해를 준다는 잘못된 일반화

기존 50 kW 공급을 100 kW까지 허용하고 동일 차량/포트/시간창, 동일 효율·충전곡선, 전력 제어에서 기존 50 kW를 그대로 선택할 수 있다는 합성 가정. 가능 해 집합은 줄어들 수 없다. 고출력 팔의 실제 성과가 더 나쁘다면 정책이 고출력만 강제했거나 전력 배분·온도·비용 등의 추가 변경이 있었는지 분리해야 한다.

정답: 순수 상한 확대의 최적 feasibility는 단조 비감소해야 한다. 정책별 성과는 별개이며 현장의 전력 계통 공사나 열관리까지 동일하다고 가정한 결론은 아니다.

## 7. Held-out 운행일과 고장 재생 — 검증기가 평가 대상과 같은 실수를 하지 않도록

### 7.1 실험의 3개 층

1. **결정적 정답지**: 기존 X031 시험과 이 보고서 C01–C08을 독립 검사기에서 실행한다. 실패 사례를 분명히 기각하는지, 양성 대조도 통과하는지 확인한다. 소프트웨어 검증이지 실차 모델 검증이 아니다.
2. **관측 입력 기반 반사실 재생**: Fleet DNA/DriveCAT와 TUM 공개 GPS 및 차고지 시간표를 사용하고 에너지·충전은 별도 모델로 계산한다. 측정된 운행 패턴에 대한 시뮬레이션이며 EV의 실측 SOC 검증이 아니다. https://www.nlr.gov/transportation/drive-cycle-tool ; https://zenodo.org/records/16411298 ; https://data.nlr.gov/submissions/162
3. **실측 전기차 재생**: 실제 차량별 화물·트레일러·SOC/배터리측 전력·충전기 전력·실제 도착·출발·고장·미수행 작업을 결합하여 freeze 후 예측한다. 현장 보고서의 요약 분포를 외부 경계로 삼는다. 이 수준의 공개 통합 로그: not found. https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf

훈련/시험을 무작위 틱으로 나누지 말고 차량·차고지·운행일/연속 교대·계절을 그룹으로 분리한다. 같은 30초 자료의 이웃 틱을 양쪽에 넣으면 독립 검증이 아니다. 시간 순서와 배터리·충전기 상태를 유지한다. 고장 주입의 실제 확률과 복구시간 분포는 not found이므로 극단 상황은 합성 민감도 분석으로만 표시한다. 현장 자료에 적합한 여러 차종의 held-out 재생 결과는 본 보고서에서 실행하지 않았다.

### 7.2 비교 팔과 공정성

| 팔 | 모델 | 실패 가설 |
|---|---|---|
| A | 정격 상수, 평균 소비, 정상 충전 | 낙관 음성대조 |
| B | 검증 하한/상한의 안전 스크리너, 단순 예약 | 단순 모형을 무조건 버리는 판단 반증 |
| C | SOC 곡선과 공유 포트/전력, 평균 ETA | 큐/늦은 도착/고장에 취약 |
| D | C + 실제 관측정보 기반 재배차 + 확률/강건 구간 | 개선 가능성과 과잉 보수성 모두 평가 |
| O | 미래의 실제 ETA·장애·복구를 미리 아는 완전정보 상한 | 배치 가능한 정책과 구별 |

동일 계획 수요·자원·초기 SOC·차량일·외생 사건을 사용한다. 정책 호출순서가 달라도 기후/도크/고장 사건 ID를 고정한다. 필요하면 차량 수 변경 팔은 별도로 비교하고, 기존 차량 수 고정 팔과 합치지 않는다. 차고지 장애 시뮬레이션은 정상, 개시 실패, 출력 저감, 포트 불능, 공용 모듈 불능, 마감 직전 집중, 길게 연속되는 장애, 늦은 도착과 장애의 결합으로 구분한다. 위 팔은 제안이며 비교 수치는 not found.

독립 검증기는 실행 기록에서 에너지·점유·적재·시간을 다시 계산해야 한다. 최적화기가 반환한 feasible boolean을 검증기의 정답으로 사용하지 않는다. 구간별 에너지 테이블과 같은 근사 모델로만 다시 계산하면 구현의 일관성은 볼 수 있어도 물리 오차는 발견하지 못한다. 별도 실측/상세 모델과 대조한다.

### 7.3 판정 지표: 평균이 아니라 거짓 타당성, 차량시간, 실패 유형

아래 식은 우리 연구 라이브러리용 판정 제안. 계산 실험의 동기: https://www.informs-sim.org/wsc19papers/165.pdf ; 현장 서비스 장애 https://www.hitachizerocarbon.com/wp-content/uploads/2026/03/Electric-Freightway-report-4-final-report.pdf .

| 지표 | 정의(분모) | 기각 또는 보고 |
|---|---|---|
| False feasible rate | 계획상 가능이지만 실제 hard 위반 후보 수 / 계획상 가능 후보 수 | 분모 0은 NA. 결정적 합성에서 0 요구. |
| False infeasible rate | 계획상 불가능이나 독립 참조에서 실제 가능한 후보 수 / 독립 참조에서 가능한 후보 수 | 과잉 보수성; 동일 정보/자원 또는 별도 oracle 기준 표시 |
| Reserve violation | reserve 미달 차량-운행일 수 / 사전에 예정된 전체 차량-운행일 수 | 취소한 차량일 별도, 실제 실행 위반은 해당 계획 기각 |
| 최저 SOC 마진 | $\min(E-R)$ [kWh] 및 가용용량 기준 pp | 도중 최저점; 보정 오차 허용치는 사전 선언 |
| 평균 에너지 오차 | $\sum_j(\hat e_j-e_j)/n$ [kWh/구간] | 음수면 평균 소비 과소추정; MAE 및 최대 누적 오차 병기 |
| 기한 미충족 | 기한 초과 또는 미출발 작업 수 / 예정 출발 작업 전체 수 | 미시작·취소 포함 |
| 미개시/충전실패 | 실패 요청 수 / 충전이 필요하여 생성된 요청 전체 수 | 성공 세션만으로 분모 구성 금지 |
| 포트 중복·전력 초과 | 초과 점유 port-h, 초과 전력 적분 kWh | 각각 0, 실제 로그 기반 |
| 포트 uptime | 가동 가능 port-h / 관측 예정 port-h | 고장 제외 규칙 사전 선언; 접속 성공률과 별개 |
| 회복시간 | 실제 장애 시작→복구/유효 공급 재개 시간 [h] | 미복구는 검열 표시 |
| 물류 KPI | 기간 내 due인 작업 중 정시 마감 / 기간 내 due인 작업 전체 | 내부 정시율, 미완료 포함 |

트럭시간은 다음처럼 세 가지를 구별한다. $H$ 평가시간[h], $N$ 고정 트랙터 수. $I_v^{\rm idle}$은 다른 작업/정비/충전에 묶이지 않고 대기 중인 상태. $I_v^{\rm ready}(t,J)$는 사전에 고정한 다음 작업 집합 또는 동일 우선순위의 작업 $J$에 지금 출발 가능하고 reserve·물리 적재·운전자·시간창을 충족할 수 있는 상태. $I_v^{\rm productive}$는 실제 주행 또는 정의한 생산적 서비스 상태. 단위는 모두 truck-h:

$$
H_{\rm ready}(J)=\sum_v\int_0^H I_v^{\rm ready}(t,J)\,dt,\qquad
H_{\rm productive}=\sum_v\int_0^H I_v^{\rm productive}(t)\,dt
$$

$$
\Delta H=\hat H_{\rm ready}(J)-H_{\rm ready}^{\rm replay}(J),\qquad
b_H=\frac{\Delta H}{H_{\rm ready}^{\rm replay}(J)},\qquad
f_H=H_{\rm ready}(J)/(NH).
$$

$\Delta H$[truck-h]가 양이면 모델의 가용시간 과대예측. $b_H$[-] 분모 0이면 NA 및 절대치 보고. 충전 완료시간을 horizon 뒤에서 당겨 계산하지 않는다. 배터리가 충분해도 연결할 트레일러가 없거나 운전자가 법적으로 사용 불가하면 해당 작업의 ready가 아니다. 매우 짧은 가상 작업 하나를 택해 모든 차량이 ready라고 주장하지 않는다. $J$ 정의·차량 수·생산적 시간 정의를 비교 팔마다 바꾸지 않는다. 별도 비구동 트레일러의 사용시간은 trailer-h로 기록한다.

[가용시간의 오류를 상쇄하지 않는 지표] 각 차량의 과대예측만 모은 $\sum_v\max(0,\hat H_v-H_v^{\rm replay})$[truck-h] 및 과소예측을 별도로 제시한다. 총량 오차 0이 개별 차량의 타당성을 뜻하지 않는다.

### 7.4 표본 부족과 판정 계약

실패율이 0이라는 관측과 안전이 입증됐다는 결론을 구별한다. 독립적이고 동일 실패확률 $p$를 갖는 베르누이 시험 $n$건에서 실패가 0건인 경우 $\Pr(0)=(1-p)^n$이다. 이를 $\alpha$에 맞춰 역산하면 단측 상한

$$
p_U=1-\alpha^{1/n}.
$$

이는 수학적 직접 유도이며 관측 사례나 외부 성능 기준이 아니다. 예를 들어 $\alpha=0.05$라는 가상의 계약에서 독립 시험 15건 무실패라도 $p_U\approx0.181$이다. 공통 차고지 고장/같은 차량의 연속 틱은 독립 15건이 아닐 수 있으므로 이 식을 틱 수에 적용하지 않는다. 차량일·사이트일 또는 독립 사건 블록 기준으로 시험 단위를 미리 선언한다. 허용 실패확률과 트럭시간 오차 허용량 $\delta_H$의 현장 기준은 not found.

짝 비교는 독립 시드/일 블록 $r$별 $D_r=\hat H_r-H^{\rm replay}_r$[truck-h]를 보고하고 단측 구간을 계산한다. 사전 지정한 $\delta_H$를 상한이 넘으면 과대예측 방지가 인증되지 않은 상태다. 하한이 $\delta_H$보다 크면 허용량을 넘는 과대예측의 증거로 판정한다. 신뢰구간이 허용치와 겹치면 실패가 확정됐다고 말하지 말고 증거 부족으로 둔다. 개별 hard 위반 사례는 평균/신뢰구간과 무관하게 기각한다.

## 8. 반대 결론이 성립하는 조건과 채택 보류 목록

### 8.1 정밀한 모형이 필요 없는 경우도 정식으로 인정

| 조건(가정) | 단순화가 가능한 이유 | 반증해야 할 조건 |
|---|---|---|
| 검증된 좁은 SOC 창, 항상 포트가 느린 쪽으로 제한, 충분한 시간 여유 | 수용곡선이 바뀌어도 하한전력 충전으로 마감을 보장할 수 있음(§4.3 유도) | 온도/전류/고장에 따라 양의 하한이 깨짐 |
| 차량별 확정 전용 포트와 실제 전력 인입 보장 | 공유 큐가 없음 | 공통 모듈/사이트 outage, 실제 전용 포트 접근 실패 |
| 넓은 시간창, 충전 방문 없는 경로 | 큐 모델이 결과에 영향을 주지 않을 수 있음 | Keskin et al.의 일부 무효과가 좁은 시간창에서도 성립하는지: https://www.informs-sim.org/wsc19papers/165.pdf |
| 예비 트랙터/운전자·연결시간이 충분 | 화물 일정은 유지될 수 있음 | 가용 트랙터·비용·예비량 장부를 함께 계산 |
| 실차 소비가 공시보다 작음 | 보수 일률 배율이 기회를 제거 | 유럽 관측의 차종/조건 전이 금지: https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf |

단순화의 조건이 깨지면 정밀 모형으로 승격한다. 조건 확인 전의 고정 충전율, 평균 대기, 평균 km당 에너지의 일괄 사용은 인증 대상으로 채택하지 않는다. 무효과 사례는 별도의 통계적 유의성 검정을 수행한 null result와 다르다.

### 8.2 아직 검증되지 않은 것

| 요청 증거 | 상태 |
|---|---|
| 동일 차량·같은 화물·차고지에 대한 기존 X031의 독립 복제 실패 | not found |
| 충전곡선·포트 공유·도착 정보까지 통제한 무작위 현장 비교, 통계적 null 결과 | not found |
| 지역별 실제 차대의 SOC/화물/팩 온도/실제 전력/충전 개시 실패/포트 장애 결합 공개 로그 | not found |
| 현지 팩의 BMS SOC–저장 kWh 지도, SOH/기후별 수용전력, reserve 정책 실측 | not found |
| 사설 차고지의 장애 발생·복구시간·공통 원인 확률 분포 | not found |
| 실제 게임의 실행 코드, 30초 내부 서브스텝 오차, held-out 모델 MAE, ready-hour 개선률 | 이번 조사에서 실행하지 않음; not found |
| 공개 자료의 전체 파일을 받아 독립 실행한 결과 | not found. TUM 메타데이터 접근 429, 코드 README 확인; #231 XLSX 직접 검사 미실행 |
| 사용자 승인된 수치 기준/차종별 안전 여유/허용 확률 | not found. 본문 합성 값과 수학 예시는 임시 테스트용 |

문헌 접근 기록: WSC 2019 공개 전문과 Table 2,5,6; CPUC 2025 PDF 관련 사례; ICCT 2025 PDF 및 Figs. 6,8,9,10의 본문 추출; Electric Freightway 2026 PDF Figs.65–67 텍스트를 확인했다. 해당 PDF의 페이지 이미지 렌더 요청은 캐시/403으로 실패하여 스크린샷 대조는 완료하지 못했다. Nature Energy 2024, ORNL/출판사 2021, NLR fact sheet는 기관·출판사 초록을 확인했다. 일부 Elsevier 논문은 검색 색인의 초록을 확인했으나 직접 페이지 접근 403으로 전문 검증되지 않았다. 실제 원시 운행자료를 다운로드해 replay하거나 다른 연구의 계산 결과를 재현했다고 주장하지 않는다.

출처 중 자료 제공 기관이 발표한 성공 사례와 저자들의 낙관적 모형 결과는 반대 증거와 같은 등급의 실측으로 간주하지 않았다. 관측–모형–합성의 구분은 이 조사에서 선택한 분류이며, 프로젝트의 실제 채택 판정은 아직 수행하지 않았다.

## 9. 최종 권고–출처 매핑: 이번 시각이 TAKT에 추가하는 것

| ID | 이번 반대 증거 관점이 우리 사례에서 바꾸는 것 | 출처 URL(전문) |
|---|---|---|
| X031-C01 | 제조사 거리와 소비율을 보장값으로 쓰지 않고 실제 적재·기후·가용 SOC를 검증한다. | https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf ; https://doi.org/10.1016/j.applthermaleng.2026.130648 |
| X031-C02 | 차고지 정상/점유/접근불가/개시실패/저속충전/고장을 분리하고 회복시간을 재생한다. | https://www.hitachizerocarbon.com/wp-content/uploads/2026/03/Electric-Freightway-report-4-final-report.pdf |
| X031-C03 | 대기 평균만 포함한 해를 안전하다고 보지 않고 동시 도착·좁은 시간창에서 반증한다. | https://www.informs-sim.org/wsc19papers/165.pdf ; https://wrap.warwick.ac.uk/id/eprint/168751/ |
| X031-C04 | 충전 수용곡선의 피크 하한과 검증된 순전력의 보수 상한을 분리하며, 공유 모듈·AC 사이트 한도와 실제 듀얼 입력을 검사한다. | https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/sb-350-te/srp-ab10821083-2024-evaluation-report092025.pdf |
| X031-C05 | 예비 트랙터·트레일러·화물·운전자 원장을 분리하고 1:1 대체와 동일 차량수 서비스 능력을 구별한다. | https://doi.org/10.1038/s41560-024-01602-x ; https://doi.org/10.1177/0361198120957325 |
| X031-C06 | 소비율/충전창의 관측 분포를 차종·기간에 귀속하고 세션 누락과 운영일 조건부 분모를 공개한다. | https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://data.nlr.gov/submissions/231 ; https://www.nlr.gov/docs/fy24osti/88241.pdf |
| X031-C07 | 공개 데이터는 GPS/거리/시간/합성부하/실측 세션/사양별로 검증 역할을 구분하고 벤치마크 상수 가정에 별도 반례를 붙인다. | https://www.nlr.gov/transportation/fleettest-fleet-dna ; https://www.nlr.gov/transportation/drive-cycle-tool ; https://zenodo.org/records/16411298 ; https://github.com/TUMFTM/truck_fleet_electrification ; https://zenodo.org/records/20623639 |
| X031-C08 | 미래 ETA·장애 정보 누수를 막고 causal policy와 oracle, 안전한 단순 스크리너와 정밀 정책을 비교한다. | https://doi.org/10.1016/j.trc.2024.104529 ; https://doi.org/10.1016/j.trc.2025.105480 ; https://www.informs-sim.org/wsc19papers/165.pdf |
| X031-C09 | held-out 재생에서 도중 reserve, 거짓 타당성, 미출발 및 가용 truck-h의 과대/과소예측을 따로 기각/계측한다. | https://doi.org/10.1016/j.etran.2026.100616 ; https://www.hitachizerocarbon.com/wp-content/uploads/2026/03/Electric-Freightway-report-4-final-report.pdf |
| X031-C10 | 실차 결과가 유리하거나 대기 효과가 없는 조건도 인정한다. 보편적인 복잡성·보수계수·충전정책 채택은 보류한다. | https://theicct.org/wp-content/uploads/2025/08/ID-359-%E2%80%93-EU-goods-transport_report_final.pdf ; https://www.informs-sim.org/wsc19papers/165.pdf ; https://research-hub.nlr.gov/en/publications/estimating-electrification-potential-for-class-8-regional-haul-tr/ |
