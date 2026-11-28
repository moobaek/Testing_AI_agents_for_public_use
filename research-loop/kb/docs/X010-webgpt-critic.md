---
id: X010-webgpt-critic
question_id: X010
domain: simulation-evaluation
source: webgpt-critic
title: 공통 운송 충격과 양방향 파급
origin: 웹 GPT 탐색 scout/20261128-webgpt-dispatch-threads.json #10 — 평상시 배차 개선이 공용 트럭·공장에 동시에 충격이 올 때 새로운 취약성을 만드는지 확인해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X010 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 공유 트럭 결합 충격 스트레스 시험 — 반대 증거, 실패 조건과 반증 계약

조사일: 2026-11-28. 대상: TAKT 자동차 인바운드 물류. Deep Research 미사용. 일반 채팅 웹 검색, 출판사 초록·공개 본문, 연구기관 저자 원고, 공식 사고 발표, 공개 자료 문서 확인.

## 0. 반대 검토의 결론

**배차 정책의 회복탄력성은 연결성, 단일 장애 순위, 평균 비용 감소, 동일 시드 사용 중 어느 하나로 입증되지 않는다.** 연결이 많아도 충격이 전파되지 않거나 회복이 빨라질 수 있고, 우회·재배차가 단기 장애에 오히려 비효율적일 수 있다. 실제 조건에서 정책이 사용할 수 있는 대체 능력, 지속시간, 공유 차량의 점유와 법정 운행 가능 시간, 종료 시 미완료 작지를 통제한 반증 시험이 필요하다.

특히 다음은 기존 조사에서 제안한 방법을 채택하기 전 확인해야 할 반대 증거다.

| 의심할 주장 | 반대 근거 | 이번 판에서 확인할 실패 조건 |
|---|---|---|
| 연결성은 항상 위험을 키운다 | Todo et al. (2015): 거래망이 복구를 돕는 효과도 관찰 | 대체 수단이 실효 여유를 제공할 때 높은 연결성이 보호 효과를 보이는가 |
| 거래 간선이 있으면 장애가 전파된다 | Kashiwagi et al. (2021): Sandy의 국내 전파와 국외 전파의 비유의 결과 | 재고로 완충되는 짧은 장애와 전파가 없는 간선 |
| 중심성이나 물동량으로 취약도 순위를 정할 수 있다 | Brintrup et al. (2016): 연결된 자동차망에도 필요한 제품이 사라질 수 있음; Diem et al. (2022): 회사 규모와 극단적 시스템 위험 불일치 | 큰 허브보다 작은 필수 BOM 노드가 더 큰 손실을 내는 경우 |
| 장애가 생기면 우회가 유리하다 | Ledwoch et al. (2018): 특정 망에서 특히 짧은 장애에 우회 비효과; Tomlin (2006): 같은 가동률이라도 최적 전략이 바뀜 | 법정 운전시간과 대체 도크 용량을 소모해 후속 배송을 막는 우회 |
| 복수 장애의 영향은 항상 초가산 | Ghadge et al. (2022)은 결합 시나리오의 큰 영향과 지연을 보여주나 그 결과를 모든 조합에 일반화할 수 없음 | 같은 생산 손실을 두 장애가 겹쳐 유발해 추가 영향이 포화되는 경우 |
| 백업이 있으면 동시 고장 위험이 작다 | Toyota (2023): 동일 시스템의 주·백업 서버 장애 | 경로가 달라도 같은 허브·차량·운전자·부품에 의존하는 경우 |
| 주문 분산을 줄이면 실제 공급망 피해도 줄어든다 | Cachon et al. (2007): 산업별 bullwhip은 균일하지 않음 | 주문 변동은 작지만 공급 중단과 미완료 작지가 증가하는 경우 |
| 시드별 짝 비교이면 편향·불확실성 문제가 해결된다 | Glasserman & Yao (1992), Morris et al. (2019), Cawley & Talbot (2010) | 기준판 공유를 독립 반복으로 오인하거나 test 시드 재튜닝, 음의 공분산, 희귀원인 가중 오류 |

출처: https://doi.org/10.1111/jors.12119 ; https://doi.org/10.1111/roie.12541 ; https://doi.org/10.1007/s12159-015-0128-1 ; https://www.nature.com/articles/s41598-022-11522-z ; https://doi.org/10.1016/j.ijpe.2017.12.013 ; https://doi.org/10.1287/mnsc.1060.0515 ; https://doi.org/10.1080/00207543.2021.1987547 ; https://global.toyota/en/newsroom/corporate/39732568.html ; https://doi.org/10.1287/msom.1060.0149 ; https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers ; https://doi.org/10.1002/sim.8086 ; https://jmlr.org/papers/v11/cawley10a.html .

### 0.1 기존 조사와 차별점, 증거 등급

기존 일반 조사 원문을 GitHub master에서 읽었다. 확인한 blob SHA: c2a28ef9e6d8f325340ef3fff5d6e4fa02a2295f. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md . 기존의 H/R/P 8팔, DES, DBN, TTR/TTS, CRN, 가중 추론, 장부 보존 정의를 재설계하지 않는다. 여기서는 그 정의가 잘못된 결론을 낼 수 있는 반례와 추가 판정 게이트만 다룬다. 지정 시드 문헌 외에 새로운 원 연구를 우선한다.

- [확립/유도] 명시된 가정에서 성립하는 수학적 관계, 또는 실제 사건 공식 기록. 실제 TAKT에서 동일한 효과가 관측되었다는 의미가 아님.
- [실증·조건부] 연구가 조사한 모집단과 시간창에서 관찰된 결과. 인과 식별의 한계와 통계적 비유의를 구별.
- [모형·조건부] 저자 모형·실험 설정에서 나온 결과. 현장 측정값으로 쓰지 않음.
- [통상] 일반적으로 쓰이는 분석·검증 방법. 성공 보장이 아님.
- [논쟁/미검증] 보편적인 주장이나 이 판에서 아직 검증하지 않은 가설.
- [제안/반례] 이번 보고서가 구성한 실험, 계산, 수치 예제. 인용한 문헌이 그 예제를 실측했다고 하지 않음.
- not found: 이번 검색 범위에서 확인하지 못한 근거. 해당 근거의 존재 자체를 부정하지 않음.

검색 축: supply chain disruption propagation null results, input specificity, disaster resilience, network topology / contingent rerouting failures, simultaneous disruption, economic systemic risk, automotive supply network robustness, empirical bullwhip, simulation evaluation bias, common random numbers, equivalence, open disruption data. 문헌 접근 제한이 있어 일부는 초록 또는 기관 원고에서만 확인했다. 직접 재현 실패를 보고하는 독립적인 replication 연구와 29대 공유 차량을 가진 우리 판의 실측 결합 전파계수는 not found. 따라서 아래의 반증 자료는 독립적인 반대·조건부 결과와 수학적 반례이며, 지정 연구의 재현 실패라고 부풀리지 않는다.

### 0.2 고정할 우리 시스템의 경계

사용자 과제와 프로젝트 내부 00-PROJECT-BRIEF.md(2026-11-28, 내부 AI 요약, 공개 URL not found)에 따른다. 문헌을 근거로 내부 측정 수치를 확정하지 않는다. EU-LEIPZIG의 시간창은 24,780틱 × 30초 = 206.5시간 = 8.604일. 차량 29대, 기존 외부 수요 및 작지의 release/due/quantity, BOM, 초기 재고, 가용 경로, 도크 및 운전자 제약을 동일하게 유지한다. 현재 적용되는 배차 P0, 기존 총비용 장부, OTIF, 비용 상한/정시율 마진/새 법규 위반 및 blocked 작지 금지 계약을 변경하지 않는다. 다른 판의 운행 제약은 해당 판 기준을 유지한다. 유럽 법 원문: https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 실제 엔진의 법적 완전성은 독립 검증 not found.

내부 요약의 빈 복귀 제거 실험(29대, 15짝) 정시율 +3.06%p, 총비용 +3.27%(방향 미결), 도크 대기 약 1.7배는 평시 정책 비교의 잠정 결과다. 충격 완화 성능의 근거가 아니다. 실제 시드와 원천 로그, 적용 판정 마진, 장애 주입 API의 확인: not found. 아래 29대 충격 실험은 실행 계약이며 이미 실행했다고 주장하지 않는다.

## 1. 핵심 반대 증거: 연결이 늘면 위험이 늘어난다는 명제

### 1.1 실제 지진 자료: 연결성의 두 가지 효과

[실증·조건부] Yasuyuki Todo, Kentaro Nakajima, Petr Matous (2015), “How Do Supply Chain Networks Affect the Resilience of Firms to Natural Disasters? Evidence from the Great East Japan Earthquake”, Journal of Regional Science 55(2), 209–229. 출판본: https://doi.org/10.1111/jors.12119 ; 연구기관 공개 저자 원고(2013, RIETI DP 13-E-028): https://www.rieti.go.jp/jp/publications/dp/13e028.pdf ; 기관 요약: https://www.rieti.go.jp/en/publications/summary/13040007.html .

저자들은 동일본 지진 후 기업의 생산 재개까지 기간과 중기 매출 회복을 구별했다. 더 넓은 망은 교란에 노출될 기회를 늘리지만 대체 거래 상대와 지원을 제공하기도 한다. 피해 지역 바깥의 거래 관계는 더 빠른 생산 재개와, 지역 내부의 거래 관계는 중기 매출 회복과 관련되었다. 이는 “고차수 = 취약”이라는 단일 방향 가설에 반하는 실증 결과다.

공개 2013 원고의 기술통계 설명 및 Table 3 관련 수치(최종 출판판과 동일한지 완전 대조 not found):

| 기간 지표 | 보고된 값 | 분모와 한계 |
|---|---:|---|
| 생산 재개까지 일수의 평균 | 14.9일 | 조사 응답 기업의 생산 재개 관련 일수, 미중단 기업 포함 |
| 중앙값 | 5일 | 생산 재개, 정상 생산량이나 납기 서비스의 완전 복구가 아님 |
| 중단 없이 생산한 비중 | 약 30% | 회복 일수가 0인 기업 비중 |
| 관측 최대치 | 330일 | 조사 시점까지 재개하지 못한 경우를 포함하는 관측 경계 |
| 30일 미만 | 약 90% | 원고 설명에 따른 생산 재개 시간 분포 |

출처: https://www.rieti.go.jp/jp/publications/dp/13e028.pdf (PDF p.9 부근의 기술통계와 중기 회복 논의). 생산 재개 일수는 품목별 고객 출하 복구일이 아니다. 설문 응답과 거래망 자료에서 관측된 관계를 직접 배차의 무작위 인과효과로 해석하지 않는다. 특히 5일 중앙값이 우리 8.6일 판보다 작다는 이유로 8.6일 이내 모두 회복한다고 할 수 없다.

[반증 제안] 충격의 크기와 표적을 고정하고, 기존 허용 대체 공급·배송 후보를 사용할 수 있는 경우와 실질적으로 사용할 수 없는 경우를 구별해 평가한다. 연결 추가 자체의 효과를 주장하려면 별도 topology 실험으로 분리한다. 공식 배차 비교에서는 기존 네트워크를 그대로 둔다.

### 1.2 실제 허리케인 자료: 전파의 비유의 결과

[실증·조건부] Yuzuka Kashiwagi, Yasuyuki Todo, Petr Matous (2021), “Propagation of economic shocks through global supply chains—Evidence from Hurricane Sandy”, Review of International Economics 29(5), 1186–1220. https://doi.org/10.1111/roie.12541 ; 저자 연구기관의 2018 working paper 18-E-041 및 요약: https://www.rieti.go.jp/en/publications/summary/18060008.html .

Sandy 피해 기업과 거래하는 미국 기업의 매출 영향은 음이고 유의했지만 미국 밖 거래 상대에 대한 영향은 통계적으로 유의하지 않았다는 결과가 보고된다. 저자들은 국제화된 기업의 대체 거래 상대 활용 가능성을 설명으로 검토한다. [논쟁] 이 결과는 국외 전파가 정확히 0임을 보이지 않는다. 매출 집계의 시간척도, 표본·추정오차, 입력 대체 가능성이 자동차 단일 품목 JIT 공급과 다르다. 직접 운송 차량 경로별 손실이나 동시 충격 시 국외 효과의 등가성 검정: not found. 최종 출판 본문 접근은 403, 기관 저자 요약과 출판사 검색 초록을 확인했다.

[실증·조건부] Jean-Noël Barrot, Julien Sauvagnat (2016), “Input Specificity and the Propagation of Idiosyncratic Shocks in Production Networks”, Quarterly Journal of Economics 131(3), 1543–1592. https://doi.org/10.1093/qje/qjw018 ; MIT 저자 최종 원고: https://dspace.mit.edu/entities/publication/63f3398c-f351-4c90-9ad3-71bf214c9ab2 . 자연재해를 이용한 연구에서 특히 특수한 투입재 공급업체가 피해를 입을 때 고객의 산출 손실이 크게 나타났다. 이는 모든 물자 간선에 동일 전파 확률을 주는 가정에 반대되는 이질성 근거다. 정확한 TAKT BOM별 대체 탄력성: not found.

[제안/유도] 공장 i, 필수 품목 k의 초기 재고 I_ik[개], 충격 기간 동안 실제 소비율 c_ik[개/시간], 보충 도착률 r_ik[개/시간]가 일정한 소형 사례의 고갈 예상 시간은

$$b_{ik}=\begin{cases}I_{ik}/(c_{ik}-r_{ik}),&c_{ik}>r_{ik}\\+\infty,&c_{ik}\le r_{ik}.\end{cases}$$

D 시간의 공급 차단이 있어도 D≤b이고 다음 도착이 고갈 전에 이루어지면 그 품목의 부족으로 인한 배치 중단은 없을 수 있다. 실제 여러 품목·가변 도착·배치 크기에서는 이 시간은 근사이며 DES가 정답이다. c=0인 품목에서 “커버리지 무한=완전 안전”이라고 주장하지 않는다(향후 수요가 바뀔 수 있음).

음성 대조: toy에서 10개/시간 소비, 보충 0, 재고 30개, 2시간 공급 중단. 그 시간 안에 해당 재고는 10개 남으므로 연속 소비 가정상 재료 부족에 의한 정지는 0이어야 한다. 이 2시간은 연구 설계 수치이지 실제 자동차 안전재고 추정값이 아니다. 이 예에서 DBN이 인접 노드라는 이유로 즉시 생산 정지를 생성하면 모델 구조가 잘못된 것이다.

### 1.3 자동차 네트워크에서의 구조 척도 실패

[실증 구조/조건부] Alexandra Brintrup, Anna Ledwoch, Jose Barros (2016), “Topological robustness of the global automotive industry”, Logistics Research 9, article 1. https://doi.org/10.1007/s12159-015-0128-1 ; Cambridge 공개 출판판: https://www.repository.cam.ac.uk/items/7f95b4ee-ea1c-4fd1-999c-1c7ecccd74e3 . §4.1–4.2에서 자동차 네트워크의 그래프 연결이 유지되더라도 조립에 필수인 제품이 사라질 수 있음을 지적한다. 자료는 단면이며 원자재 계층 누락, 오래된 관계가 남을 가능성, 차종별 기어박스를 같은 범주로 묶는 제품 집계 한계가 있다. 상세한 BOM과 물류 흐름을 대체하는 도구가 아니라 보완적인 구조 진단으로 제시되었다.

[비판적 리뷰] Brintrup & Ledwoch (2018), “Supply network science: Emergence of a new perspective on a classical field”, Chaos 28(3), 033120. https://doi.org/10.1063/1.5010766 ; https://pubmed.ncbi.nlm.nih.gov/29604624/ . 저자들은 실증 자료가 이론적 망의 성질을 항상 지지하지 않으며, 산업별 차이, 다층 간선 해석, null model과 동적 모델 부족을 지적한다. 따라서 스케일프리·랜덤 등 그래프 분류만으로 29대 배차의 정답을 정하지 않는다.

[모형·조건부] Christian Diem, András Borsos, Tobias Reisch, János Kertész, Stefan Thurner (2022), “Quantifying firm-level economic systemic risk from nation-wide supply networks”, Scientific Reports 12, 7719. https://www.nature.com/articles/s41598-022-11522-z . 헝가리 VAT 기반 2017년 기업망 91,595개 노드에 적용한 모형 결과:

| 비교 | 모형 보고 수치 / 분모 | 회의적 해석 |
|---|---|---|
| 필수·비필수 투입을 구별한 GL 설정 | 32개 기업이 각각 약 0.23의 ESRI plateau | 32개 중 하나의 생산·수요가 대체되지 않을 때 모델이 추정한 네트워크 생산 손실 비율; 실제 23% 생산 중단 관측 아님 |
| 모두 Leontief인 한계 설정 | 66개 기업 약 0.42 plateau | 같은 자료에 다른 생산함수; 효과 크기가 모델 가정에 민감 |
| 모두 선형인 한계 설정 | 위 plateau가 나타나지 않음 | 과도한 투입재 대체 가능성도 위험을 과소평가할 수 있음 |
| 규모와 위험 | bulk의 log-log 회귀 R²=0.90, 개별 위험의 산포는 최대 약 4자릿수 규모 차이 | 높은 회귀 적합도조차 극단적으로 위험한 기업의 정확한 식별을 보장하지 않음 |
| 연도 간 | 두 해 공통 68,254개 기업에서 ESRI 상관 0.78; 2016 고위험 plateau 중 20/32가 2017에도 잔류 | 순위가 시간에 따라 바뀔 수 있음. 우리 판에 해당 비율을 옮기지 않음 |

출처: https://www.nature.com/articles/s41598-022-11522-z (Fig.3–5 및 Discussion). 저자 모형은 정적 거래망, 산업 분류 기반 생산함수, 추상 시간 스텝, 수입·수출 및 경쟁에 따른 망 재구성의 생략을 한계로 명시한다. 실제 30초 전파 계수·공장별 위험시간이 아니다.

[제안/반례] 자동차 조립품 1개에 부품 A와 B 각 1개가 필수라고 하자. A는 간선·공급자가 많아도 실제 가용 수량 0, B는 공급 간선 하나뿐이나 재고 10개라면 조립 가능량은 min(0,10)=0이다. 반대로 A 재고 100, B 재고 0이면 B가 병목이다. 같은 그래프에서 재고만으로 순위가 뒤집힌다. 실제 정책의 예측 목표는 노드 연결 수가 아니라 특정 기간의 전체 장부/서비스 손실이다.

## 2. 공통원인 장애와 전파 모형의 실패 조건

### 2.1 사건의 정의를 잘못 잡으면 독립성 가정부터 깨진다

[제안] 공통원인 장애는 하나의 외생 기작이 여러 자원에 직접 영향을 주는 사건으로 분류한다. 우연히 동시 발생한 독립 사건, 공통원인의 직접 피해, 그 피해에서 출발한 내생적인 연쇄 장애를 별개로 기록한다. 기존 X010 일반 조사 §2와 일치한다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md ; 개념 원형 NRC Administrative Letter 98-04, 1998: https://www.nrc.gov/documents-reports/generic-communications/administrative-letters/1998/al98004 ).

[실제 실패] Toyota Motor Corporation, 2023-08-29 및 2023-09-06 공식 발표. 생산 주문 시스템 오류로 8월 29일 저녁 교대부터 일본 국내 14개 공장 28개 라인이 멈췄다. 같은 시스템에서 돌아가던 백업도 유사한 오류로 전환할 수 없었다. 디스크 용량 부족과 유지보수 절차에 관련된 시스템 장애였고, 8월 29일 더 큰 용량의 서버로 데이터를 옮겨 복구, 다음 날 공장 운영이 재개되었다. 출처: https://global.toyota/en/newsroom/corporate/39708309.html ; https://global.toyota/en/newsroom/corporate/39732568.html . 주·백업의 개수만 늘리는 방식이 공통의존성에 무력한 실제 사례다. 정보 시스템 장애가 우리 H/R/P 물리 용량 충격과 동일한 것은 아니며, 도로 폐쇄·차량 고장 확률의 근거가 아니다.

[확립/수학적 반례] 동일 관측 창에서 두 대체 경로의 불가 사건 A,B 각각의 확률 p_A,p_B가 알려져도 결합 위험은 다음 경계 안에만 있다.

$$\max(0,p_A+p_B-1)\le P(A\cap B)\le\min(p_A,p_B).$$

독립이면 P(A∩B)=p_A p_B. 완전히 동일한 원인으로 A=B이면 p_A=p_B=p일 때 P(A∩B)=p. 예시 p=0.1이면 두 경로 동시 불가가 독립 가정에서는 0.01, 완전 결합에서는 0.1이다. 이 수치는 설명용 확률, 실측값 아님. 기간은 동일한 한 평가창이며 순간·연간 확률을 섞지 않는다. 같은 위험률의 개별 경로 두 개만 가지고 공동 이용불가율을 추정할 수 없다.

공통 의존 자원 예: 허브 도크를 같이 쓰는 두 경로, 교대 후 같은 차량과 운전시간 풀을 쓰는 두 배송, 동일 부품 공장의 서로 다른 출하 간선. 위험 집합 ID는 실제 자원 표에서 지정한다. 관계 ID가 다르다는 이유로 고장이 독립이라는 가정을 넣지 않는다.

### 2.2 생산/운송/공유 자원 간선과 전·후 방향의 혼동

[제안] 생산 간선 E^P는 품목·BOM의 공급자→소비자; 운송 간선 E^T는 물리 경로와 서비스·이동; 공유 자원 E^R은 복수 투어와 차량/운전자/도크의 점유 의존성; 정보 간선 E^I는 요청·통지·관측의 이동이다. 출처와 연결 개념은 기존 X010 §2, 신규 반대 근거는 Brintrup et al. (2016) https://doi.org/10.1007/s12159-015-0128-1 .

전방: 공급 부족→조립 재고 고갈→배치 불가. 후방: 하류 인수 불가 또는 내부 요청 감소→상류 출하 적체/생산 제약. 측방: 경로·도크에 차량이 묶여 다른 배송이 지연. 반대로 후방 전파가 항상 발생하는 것은 아니다. 상류에 무제한 저장이 가능하고 작지가 계속 유효한 toy에서는 출하가 막혀도 상류 생산을 곧바로 정지시킬 물리 제약이 없을 수 있다. 하류의 외부 주문을 줄여 해결하는 시험은 기존 계약 위반이며, 내생 보충 요청의 변경과 외부 수요의 취소를 구분한다.

[수학적 반례] 단일 틱 t의 차량 활동 지시자 z_vj(t)∈{0,1}, j=차량 투어 또는 활동, a_v(t)∈{0,1}=운전자 법정 이용 가능 상태(해당 활동을 할 수 있는가)라 하면

$$\sum_j z_{vj}(t)\le1,\qquad z_{vj}(t)\le a_v(t)\ \text{for driving activities}.$$

$$\sum_{v=1}^{29}\sum_j z_{vj}(t)\le29.$$

실제 휴식, 적하역 등 비운전 활동은 기존 엔진 제약을 그대로 적용한다. 운송 간선의 독립 명목용량을 각각 29대라고 둘 수 없다. 두 경로가 각각 20대의 배타적 차량을 필요로 한다면 한 경로씩은 가능해도 동시에 40대는 불가능(29<40). 명목 경로용량의 합은 실제 공유 차량의 가용 용량이 아니다. 20대 예시는 가상 반례다.

### 2.3 발생·통지·정상화는 다른 시간이다

[제안] 직접 피해 사건 g의 시작 t_g, 물리 지속 d_g(틱), 통지 t_notice,g, 직접 용량 정상화 t_end,g=t_g+d_g, 서비스 정상화 t_svc를 기록한다. 시작 전 정책은 이미 공개된 작업·BOM·재고·도로 상태·차량 시계만 사용한다. 시작 후에도 실제 통지 시점과 관측 가능한 증상만 사용한다. 정확한 종료 시각이나 실제 공통원인 라벨은 통지되지 않았다면 평가기 전용이다.

$$A_t=\pi(\mathcal F_t),\qquad\mathcal F_t=\sigma(O_{0:t},A_{0:t-1},\text{공개 계획 및 정적 자료}).$$

DBN이 사후 고장 라벨로 학습하는 것은 가능하지만 test에서 그 라벨을 실시간 입력으로 쓰면 oracle 실험이다. 완전정보 arm은 정책 비교와 분리. 실제 경고·통지 지연 분포 not found. Toyota 공식 발표가 원인 분석의 완료를 9월 6일에 알렸다는 점 자체가 물리 복구와 원인 확정 시점이 다른 사례다(https://global.toyota/en/newsroom/corporate/39732568.html). 배차 담당자에게 정확히 언제 무엇이 알려졌는지는 not found.

### 2.4 noisy-OR / DTMC의 과신을 시험하는 수학적 반례

Li, Chen, Collignon, Ivanov (2021), EJOR 291(3), 1117–1131, https://doi.org/10.1016/j.ejor.2020.09.053 ; https://www.sciencedirect.com/science/article/pii/S0377221720308572 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7546950/ . Hosseini, Ivanov, Dolgui (2020; online 2019), IJPR 58(11),3284–3303, https://doi.org/10.1080/00207543.2019.1661538 ; https://aquila.usm.edu/fac_pubs/16900/ . 두 논문의 방향별 ABM 및 DTMC-DBN은 출발점이지 범용 물리 법칙이 아니다.

[확립/유도] 두 부모 장애가 i에 전달되는 사건 U,V의 주변 확률이 각각 p_u,p_v일 때 OR 실패의 정확한 식:

$$P(U\cup V\mid X)=p_u+p_v-P(U\cap V\mid X).$$

여기서 X는 현재 정보와 상태, p는 그 조건에서의 무차원 확률이다. noisy-OR의 1−(1−p_u)(1−p_v)는 조건부 독립을 추가로 가정한다. p_u=p_v=0.5이고 U=V(동일 차량의 잠식)이면 참 OR 확률은 0.5, noisy-OR는 0.75. 반대로 서로 배타적이면 참 OR는 1이다. 같은 개별 확률이어도 과대·과소 예측이 가능하다. AND 결합에서도 공동 확률을 모르면 식별되지 않는다.

[제안] 기존 DES가 실제 연쇄를 생성하고 DBN은 예측기로만 둔다. 다음과 같이 공통원인 G_t, 공유 차량 상태 W_t, 재고·대기 Q_t, 장애 경과 나이 a_t를 포함하면 누락된 부모를 명시적으로 시험할 수 있다.

$$S_{t+1}=F(S_t,A_t,D_t^{ext},Z_t,U_t),\qquad
p_\theta(X_{t+1}\mid S_t)=
\sum_g p_\theta(g\mid O_{0:t})p_\theta(X_{t+1}\mid S_t,g).$$

S는 DES 물리·운영 상태, D_ext는 외부 수요, Z는 평가기의 충격 일정, U는 공통 외생 난수, X는 예측할 후속 장애, G는 이산 공통원인 가설. 합은 미관측 g를 주변화하는 예시(연속이면 적분). S 중 정책이 관측 못 하는 값은 실시간 예측에서 직접 제공하지 않고 그 분포를 적분한다. 같은 직접 고장을 DES와 DBN에서 중복 발생시키지 않는다. DBN의 역방향 추론과 물리적인 역방향 전파는 별개다.

[제안/유도] 장애 지속시간 확률에서 나이 a에 따른 회복 위험률 h(a) [1/시간]을 두면 1틱(Δ=1/120시간) 회복 확률은

$$p_{rec}(a,\Delta)=1-\exp\left(-\int_a^{a+\Delta}h(u)\,du\right).$$

상수 h인 경우만 지수 생존/기억 없음. 예를 들어 가상 복구가 정확히 8시간 후에만 가능하면 7시간 경과 상태와 1분 경과 상태의 다음 틱 회복 확률은 일반적으로 같지 않다. 고정 장애를 매 틱 독립 회복 추첨으로 대체하면 강제 지속시간이 깨진다. Li의 무차원 전이확률 또는 Hosseini의 사례 CPT를 30초 계수로 옮길 수 있는 실증 근거: not found.

[추가 검증] 상태가 빈약한 H/D 모형 M0, 공통원인 포함 M1, 여기에 차량점유·재고·경과시간까지 포함한 M2를 동일 훈련·시험 분할에서 비교. Brier score:

$$BS=\frac1m\sum_{j=1}^m(\hat p_j-y_j)^2.$$

y_j는 사전에 지정한 시간 내 신규 장애 여부 0/1, p_hat은 그 사건 확률; m은 예측 사례 수(독립 seed 수 아님), 단위 없음, 작을수록 좋음. 희귀 원인에 항상 0을 출력하는 모델과 base-rate 모델을 이기지 못하면 복잡 DBN의 유용성을 주장하지 않는다. 실제 양성 사건 분모, 원인·기간별 reliability 표, FP/FN, Brier 차이의 블록 CI를 병기한다. 상태가 예측되는 경로라고 인과 전파가 식별된 것은 아니다.

## 3. 동시 장애는 더 클 수 있지만 항상 초가산은 아니다

### 3.1 지정 문헌의 연구 설계가 허용하는 결론만 사용

| 지정 연구 | 확인한 범위 | 그 연구로는 입증되지 않는 주장 |
|---|---|---|
| Li et al. (2021), EJOR 291(3) | 양방향 ABM, 역할에 따른 전파·완화 차이 | 동일 차량과 공통원인이 독립인 경우의 보장, 30초 현실 전이율, 항상 맞는 취약도 순위 |
| Hosseini et al. (2020), IJPR 58(11) | DTMC+DBN, 두 사례의 기대효용·서비스 평가 | 전이표가 자동차 29대에 보정되었거나 인과 계수임을 입증, 독립적인 현장 replication |
| Ghadge, Er, Ivanov, Chaudhuri (2022; online 2021), IJPR 60(20),6173–6186, “Visualisation of ripple effect in supply chains under long-term, simultaneous disruptions: a system dynamics approach” | 장기 수요·공급·물류의 단독과 동시 장애, 제조·소매의 다중 노출, 지연 효과 | H/R/P의 모든 조합을 같은 외부 수요 아래 시험한 결과, 비용 및 실제 완화 정책 우월성, 8.6일 회복 |

각각 https://www.sciencedirect.com/science/article/pii/S0377221720308572 ; https://doi.org/10.1080/00207543.2019.1661538 ; https://www.tandfonline.com/doi/full/10.1080/00207543.2021.1987547 . 이번 조사에서는 지정 출판사 링크를 직접 열 때 403, Li의 PMC에서도 접근 확인 페이지가 나왔다. 색인된 출판사 본문 및 Hosseini 저자 기관 초록은 확인했다. Ghadge의 색인된 §7.3에는 2차 자료의 한계, 일부 주관적 파라미터, 비용 및 완화활동의 제외, 시나리오별 단 한 번의 제한된 실행, 일반화 곤란이 명시되어 있다. https://www.tandfonline.com/doi/full/10.1080/00207543.2021.1987547?needAccess=true&scroll=top . 일반 보고서에 이미 기록된 원 사례 수치의 완전한 독립 대조는 not found. 같은 문헌을 새 독립 증거로 두 번 세지 않는다.

[추가 모형·조건부] Austin R. Kost, Hector A. Vergara, J. David Porter (2024), “A quantitative analysis of simultaneous supply and demand disruptions on a multi-echelon supply chain”, International Journal of Industrial and Systems Engineering 46(4),556–583, https://doi.org/10.1504/IJISE.2024.138023 ; https://www.inderscience.com/info/inarticle.php?artid=138023 . 한 회사의 4단계 공급망 및 guaranteed service inventory policy를 모형화한 ARENA DES 요인 실험. 장애 기간에는 수요 교란 강도, 장애 후에는 상류 장애 위치가 중요한 것으로 보고되며 직접 피해 노드의 추가 재고와 바로 상류의 재고 감소 가능성을 보고한다. 이는 모든 노드에 같은 위험 방향이 적용되지 않는 사례다. 단, 회사의 외부 수요 교란이 포함된 설계로 우리 공식 고정 수요 비교의 직접 근거는 아니다. 논문 원자료·효과량 CI·정확한 시간 설정은 not found(출판사 초록 확인).

### 3.2 실제 반증 가능한 부호의 예

[확립/유도] 손실 Y_z(비용, 정지시간, 또는 미처리 건수; 한 분석에서 단위를 섞지 않음), z는 H,R,P의 3비트 충격. 정책 p 및 master seed s를 고정하면

$$I_{HR\mid P=0}=Y_{110}-Y_{100}-Y_{010}+Y_{000},$$
$$I_{HR\mid P=1}=Y_{111}-Y_{101}-Y_{011}+Y_{001},$$
$$I_{HRP}=I_{HR\mid P=1}-I_{HR\mid P=0},$$
$$E_{111}=Y_{111}-Y_{100}-Y_{010}-Y_{001}+2Y_{000}.$$

원 일반 조사의 factorial 대비와 같다. E111은 세 단독 손실 합 대비 결합 효과, I_HRP는 두 요인의 상호작용이 세 번째에 의해 얼마나 바뀌는지다. 둘을 혼동하지 않는다. 모든 식은 같은 seed/정책의 Y에서 계산한다.

[제안/손계산 toy] 아래 숫자는 기존 장부 변경이나 측정치가 아니라 정지 시간 등 한 손실 척도에 대한 가상 반례(예: 시간).

| 기작 | Y000 | Y100 | Y010 | Y110 | I_HR | 기대 설명 |
|---|---:|---:|---:|---:|---:|---|
| 중복·포화 | 0 | 8 | 8 | 8 | −8 | 같은 조립 라인을 각각 같은 8시간 정지시킴; 중복 손실 |
| 독립적인 별도 피해 | 0 | 4 | 3 | 7 | 0 | 두 라인의 별도 정지시간을 합산 |
| 대체능력 동시 상실 | 0 | 0 | 0 | 8 | +8 | 단독 차단이면 대체 운송이 가능, 둘 다 차단되면 불가 |
| 서로 대기 제거 | 0 | 6 | 5 | 4 | −7 | 고장으로 한 업무가 보류되면 다른 경로의 차량 점유 경쟁이 줄어드는 가상 상황 |

마지막 행은 가능한 부호를 보여주는 인과 가설이다. 실제 발생하려면 생산/차량/출하 제약을 만족하는 경로가 있어야 하며 미실행. 단순 합계 예제의 수치가 가능한 모든 실물 지표의 값이라고 단정하지 않는다. 높은 총비용 손실의 음의 상호작용도 여전히 위험할 수 있다. 초가산이 아니라고 안전한 것은 아니다.

### 3.3 어떤 경우 완화가 실패하는가 — 동일 가동률의 함정

[모형·조건부] Brian Tomlin (2006), “On the Value of Mitigation and Contingency Strategies for Managing Supply Chain Disruption Risks”, Management Science 52(5),639–657. https://doi.org/10.1287/mnsc.1060.0515 . 신뢰할 수 있으나 비싼 공급자와 불확실한 공급자의 단일 제품 모형에서 같은 평균 가동률이라도 드물고 긴 장애와 빈번하고 짧은 장애의 최적 완화 전략이 다르다. 대체 공급자의 증산 여유가 조건이며, 재고와 공급 전환의 혼합 전략도 가정에 따라 달라진다. 이 결론은 배차만 바꾸는 우리 시스템에 재고 추가를 허용한다는 뜻이 아니다.

[모형·조건부] Anna Ledwoch, Hakan Yasarcan, Alexandra Brintrup (2018), “The moderating impact of supply network topology on the effectiveness of risk management”, International Journal of Production Economics 197,13–26. https://doi.org/10.1016/j.ijpe.2017.12.013 ; 저자 기관 원문 안내 및 초록: https://www.repository.cam.ac.uk/items/b404012a-e767-44dc-9a92-aace83697e06 . 무작위 공급자 장애에서 scale-free 모형이 random 망보다 낮은 비용, 높은 fill-rate, 적은 복구 재고를 보였다. 그러나 scale-free 망의 우회는 대안 공급자 부족으로 특히 단기 장애에 비효과적이었으며, 장애가 자주 일어나지 않으면 가장 많이 고장나는 공급자를 대상으로 한 재고 완화도 비용 효과적이지 않은 결과였다. 표적 고장이나 공유 트럭의 동시 고장에서는 동일 결론이 보장되지 않는다. 논문의 PDF 링크는 접근 실패; 대학 저장소 초록으로 결과 방향을 확인했다. 정확한 효과 크기와 검증 기간은 not found.

[제안/유도] D=장애 지속시간[시간], R=그 시점부터 실제 우회 투어 완료까지 걸리는 시간[시간], W=정상 경로 재개 후 완료까지 필요한 시간[시간], B=완충재고가 버티는 시간[시간]. D+W≤R 이고 B≥D+W 이며 별도 비용 이점도 없다면 이 작업의 즉시 우회는 대기보다 납기를 앞당기지 않는다. 같은 차량의 다른 가능한 활동을 소모하면 네트워크 기준 손해일 수 있다. 조건이 바뀌면 반대 결론도 가능하다. 실제 R, W는 법적 시계·도로·도크·트럭 위치를 포함한 DES로 추정한다. 미래 D를 안다고 가정하는 정책은 oracle이다.

[제안] 사용 가능한 두 개 대체 투어에 공통 차량이나 도크가 겹치면 우선순위 변경의 기회비용을 기록한다. 하류에 A를 운송하더라도 조립에 필요한 B가 더 오래 부족하면 A만 배송하는 한계 서비스 개선이 0일 수 있다. 정지 비용과 지각 비용을 두 번 절감한 것처럼 계산하지 않고 후보 투어를 실행한 경우와 기다린 경우의 차이를 동일 상태에서 비교한다. 실제 온라인 시간제한이 있을 경우 계산량·fallback도 동일 조건에 포함한다.

## 4. 회복기간과 서비스 지표가 만드는 거짓 양성

### 4.1 공개된 다른 실제 사건: 하나의 TTR로는 부족하다

| 사건 및 원 출처 | 관측/발표된 기간·수준 | 8.6일 판에서 무엇을 잘못 추정하는가 |
|---|---|---|
| 동일본 지진, Todo et al. (2015), JRS; 2013 RIETI 원고 | 생산 재개 중앙값 5일, 평균 14.9일, 약 30% 미중단 | 5일이 완전 출하 회복이라고 간주할 수 없음; 평균과 중앙값도 다름 |
| Toyota 주문 시스템 (2023) | 8/29 저녁 교대 14공장 28라인 중단; 8/29 시스템 복원 및 8/30 공장 운영 재개 | 정보 시스템 회복, 공장 가동 재개, 미처리 주문 해소를 서로 바꿔 쓸 수 없음 |
| Renesas Naka 300mm 라인 (2021), 회사 공식 Update 6/9/10 | 3/19 화재, 4/17 생산 재개(29일 날짜 차이), 당시 생산능력 10% 미만, 5월 말 88%, 6/24 화재 전 생산수준 100%(97일 날짜 차이). 7월 셋째 주 출하수준 정상화는 6/25 당시 전망 | 생산능력, 생산량, 품목별 출하의 정상화가 다름. 8.6일 창 밖의 회복을 8.6일에 압축하면 왜곡 |
| Baltimore 항로 (2024), USACE | 3/26 교량 붕괴, 6/10 Fort McHenry 연방 항로 원래 운용 치수 복원(76일 날짜 차이) | 항로 복원은 트럭 교량 복원이나 각 화주의 납기 회복이 아님. 단계별 항로 제한과 우회가 필요 |

출처: https://www.rieti.go.jp/jp/publications/dp/13e028.pdf ; https://doi.org/10.1111/jors.12119 ; https://global.toyota/en/newsroom/corporate/39708309.html ; https://global.toyota/en/newsroom/corporate/39732568.html ; https://www.renesas.com/en/about/press-room/update-6-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire ; https://www.renesas.com/en/about/press-room/update-9-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity ; https://www.renesas.com/en/about/press-room/update-10-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity ; https://www.nab.usace.army.mil/Media/News-Releases/Article/3802402/us-army-corps-of-engineers-announces-full-restoration-of-baltimores-fort-mchenr/ . 날짜 차이는 단순 달력 계산, 기업별 반복 표본의 평균 아님. Renesas 출하의 실제 완전 정상화 날짜와 제품별 분포는 not found. 공개 발표가 사건을 기록한다는 점과 회사의 추정이 독립 검증되었다는 점을 구별한다.

### 4.2 서비스 손실 적분의 상쇄, 가중, 검열

[제안/유도] 공식 OTIF는 판 안에 납기가 있는 작지 전체를 분모 N_due로 한다. N_due>0일 때

$$OTIF=\frac{\sum_{o:d_o<T}\mathbf1\{C_o\le d_o\}}{N_{due}},$$

여기서 납기가 판의 시작 이상이고 종료 T 미만이라는 표기는 기존 엔진 경계가 그렇게 정의된 경우에만 사용; 실제 endpoint 포함 규칙은 코드대로 유지한다. 미완료는 C_o=∞로 표시, N_due=0은 NA. 단위는 비율이며 %p와 상대 % 변화 구별. 외부 수요와 due cohort를 동일하게 봉인한다.

시간 구간 h의 서비스 q_h(기존 X010과 같은 납기 코호트 비율)와 무충격 참조 q_h^0를 비교해

$$A_+=\sum_{h\in H_{valid}}\Delta h[q_h^0-q_h^z]_+,\quad
A_{signed}=\sum_{h\in H_{valid}}\Delta h(q_h^0-q_h^z).$$

Δh는 시간[h], H_valid는 N_h>0인 구간 집합, 단위는 비율×시간. 0건 구간을 정상으로 대입하지 말고 유효 시간·건수 보고. 이 면적은 고정 창에서 정규화된 서비스 시간 손실이지 실제 미처리 작지 수의 합과 다르다. 1건 납기인 시간과 100건 납기인 시간이 같은 가중치를 갖는다는 점도 주의한다.

[반례] 두 구간의 N_h=(1,100), q0−qz=(1,0)인 경우와 (0,1)인 경우에 Δh=1시간이면 A_+=1 비율·시간으로 같다. 하지만 추가 납기 실패 건수는 각각 1과 100. 따라서 시간 손실만으로 정책의 납기 개선을 판단하지 않는다. signed 면적은 후반 성능의 초과로 앞선 손실을 상쇄할 수 있으므로 signed와 양의 부분을 둘 다 보관한다.

$$A_B=\Delta\sum_{t=t_g}^{T-1}\sum_o\mathbf1\{d_o\le t<C_o\}.$$

A_B는 납기 경과 미완료 작지·시간, Δ=1/120시간. 각 주문의 과거 지연 부담을 누적하며 수량 가중 분석은 단위를 표시해 별도 계산. 기존 공식 장부의 지각 비용이 아니다.

[제안] TTR_phys(직접 용량 회복까지), TTR_svc(사전 등록한 서비스/적체/정지 기준이 연속 충족될 때까지), TTS(서비스가 처음 악화되기까지)를 구별한다. 작업 재개 1틱을 서비스 완전 회복으로 치환하지 않는다. 공통 추적 창 τ에서

$$\tilde T_s=\min(TTR_{svc,s},\tau),\quad e_s=\mathbf1\{TTR_{svc,s}\le\tau\},$$
$$\widehat{R}(\tau)=\frac1n\sum_s e_s,\qquad
\widehat{RM}(\tau)=\frac1n\sum_s\tilde T_s.$$

모든 n개 독립 시드가 동일 τ까지 관측 가능하다는 조건에서 τ 내 회복 비율과 제한 평균 관측시간이다. 단위 비율, 시간. τ 이후 완전 회복의 평균이 아니다. 8.6일이라는 판 길이에서 발생시점이 192시간이면 14.5시간만 남고, 48시간이면 158.5시간 남는다. 발생시각별 raw 평균 TTR 비교는 추적 길이가 다르므로 공통 τ 또는 생존 분석을 사전 정의한다. τ 이후 회복분포 not found.

### 4.3 기존 장부 때문에 장애가 좋아 보일 수 있다

[내부 정의/유도] 기존 장부를 공식 판정에서 보존한다.

$$C=C_{idle}+C_{late}+C_{truck}+C_{hold}+C_{other},$$
$$C_{late}=\sum_{o:\text{closed in run}}q_or_o[C_o-d_o]_+.$$

q_o는 작지 수량, r_o는 비용/(수량·틱), C_o,d_o는 완료·납기 틱. 내부 근거: 00-PROJECT-BRIEF.md(공개 URL not found), 일반 조사 §4.3 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md .

[수학적 반례] q=10, r=1, due=100틱, 판 종료=200틱. P0가 150틱에 늦게 완료하면 지각 500비용. P1은 같은 주문을 종료까지 완료하지 못하면 공식 지각 비용 0. 다른 비용 차이를 모두 0으로 놓는 toy에서 P1의 비용이 500 낮아져도 완료 서비스는 나쁘다. 두 정책 모두 이 작지의 OTIF=0이라 OTIF만으로도 구별되지 않는다. 비용 단위는 가상 예. 이 결과는 공식 장부를 고치라는 요청이 아니라 취약도 순위와 정책 채택이 미완료로 이득을 보는지를 검사하라는 것이다.

진단 지표:

$$C_{open}^{diag}=\sum_{o:\text{open at }T}q_or_o[T-d_o]_+.$$

기존 장부에 가산하지 않고 별도 열로 둔다. 공식 결과, 미완료 건·수량, 지연 면적, 그림자 지각 진단을 한 번에 공개. 이미 폐기/취소된 작지를 어떻게 취급하는지는 원 엔진 정의로 검증. 별도 변경 실험만 C+C_open을 새로운 목적함수로 시험할 수 있다. 현 보고서에서는 장부 변경 없음.

### 4.4 ripple과 bullwhip은 같은 현상이 아니다

[실증·조건부] Gérard P. Cachon, Taylor Randall, Glen M. Schmidt (2007), “In Search of the Bullwhip Effect”, Manufacturing & Service Operations Management 9(4),457–479. https://doi.org/10.1287/msom.1060.0149 . 미국 산업 집계 자료에서 도매는 변동 증폭이 관찰되나 소매 전반 및 제조 대부분은 그렇지 않았고 제조 변동성이 소매보다 현저히 크다는 결과도 얻지 못했다. 계절성에 따라 생산 평활 효과가 달랐다. 이는 특정 품목·자동차 업체가 bullwhip을 보이지 않는다는 증명은 아니다. 연구 정의는 산업으로 들어오는 물량(생산)의 분산과 판매의 분산이며 개별 발주 메시지 분산과 정확히 같지 않다.

[제안] 같은 품목·동일 시간 구간 h=1,...,m에 발주량 O_h, 아래 단계 실제 주문 D_h, 동일 물량 단위[개/구간]를 두고

$$BW=\frac{s_O^2}{s_D^2},\qquad
s_X^2=\frac{\sum_h(X_h-\bar X)^2}{m-1}.$$

BW는 무차원, m≥2 및 분모>0에서만 정의된다. 계절·교대·충격 전후의 비정상성에 민감하므로 bin을 바꿔 사후 가장 큰 값을 선택하지 않는다. 발주·출하·소비가 무엇인지 표시한다. 외부 주문 고정으로 분모가 0이라도 서비스와 정지는 계산 가능하다.

[반례] D_h=(10,10,10,10)이고 O_h도 동일하지만 도로 폐쇄로 해당 부품 도착량이 (10,0,0,10)이고 완충재고가 없다고 하자. BW=0/0이므로 NA지만 생산 결손은 존재한다. 반대로 D=(1,2,1,2), O=(0,3,0,3)은 BW=9이나 초기 재고가 충분하고 납기 위반이 없다면 그 시간창의 ripple 서비스 손실은 0이다. 두 수열은 계산용 toy. BW<1이나 NA라는 이유로 결합 충격 안전성을 승인하지 않는다.

## 5. 공개 자료와 재현 실패의 범위

기존 일반 조사의 ProductionNetworkSimulator, DisruptSC 등은 이미 다뤄졌으므로 반복하지 않고 독립 자료 후보와 그 자료로는 할 수 없는 검증을 정리한다.

| 공개 자료 / 저자·기관 | URL | 쓸 수 있는 부분 | 반대 검토: 부족한 부분 |
|---|---|---|---|
| SupplyGraph, Azmine Toushik Wasi, MD Shafikul Islam, Adipto Raihan Akib (2024), arXiv:2401.15299 및 AAAI'24 GCLR Workshop 안내 | https://arxiv.org/abs/2401.15299 ; https://github.com/ciol-researchlab/SupplyGraph ; https://ciol-researchlab.github.io/works/SupplyGraph/ | 방글라데시 FMCG 생산계획 그래프 및 시계열. 제품 그룹·공장·저장 위치 등으로 구성된 연계의 예측 실험 | 그래프 간선이 반드시 실제 운송 또는 생산 인과 간선은 아님. 자동차 트럭 공유, 원인별 공동 물리 충격 정답·회복 로그 not found |
| US DOT Work Zone Data Feed Registry, 기관 데이터 문서 | https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui | WZDx/CWZ 규격에 따른 도로 작업 구간 피드 목록과 접근 정보. 미국 판의 도로 제한 후보 | 피드 목록은 과거 모든 실제 폐쇄 기간의 표본이 아님; 일부 API 인증; 자동차 물류와 매칭된 outage·노출 분모 not found |
| RIETI 공개 지진 및 허리케인 원고 | https://www.rieti.go.jp/jp/publications/dp/13e028.pdf ; https://www.rieti.go.jp/en/publications/summary/18060008.html | 비전파·생산 재개·대체 거래 관계에 대한 실증 sanity check | 기업별 원 거래자료와 매 30초 트럭 경로·BOM·작지 자료 not found |
| Diem et al. 2022, 공개 Scientific Reports 본문·부록 안내 | https://www.nature.com/articles/s41598-022-11522-z | 입력 대체 가정과 시스템 위험의 민감도 사례 | 개인정보·사업정보 때문에 개별 업체 이름 및 실제 매출 공개 제한. 우리 판용 완전 매칭 원망 not found |
| Toyota, Renesas 공식 발표 | https://global.toyota/en/newsroom/corporate/39732568.html ; https://www.renesas.com/en/about/press-room/update-10-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity | 공통원인과 단계별 물리/생산/출하 회복에 대한 실제 사건 확인 | 발생률·전수 표본·물류 서비스 원시 시계열 not found |
| NumPy SeedSequence, 공식 문서 | https://numpy.org/doc/stable/reference/random/parallel.html | 재현 가능한 PRNG 하위 스트림 구성의 구현 참고 | 같은 전역 seed만으로 업무별 난수 동기화가 성립하지 않음. 설치 버전/호출 의미/manifest를 봉인해야 함 |

데이터셋 실행과 코드의 모든 라이선스·버전 검증은 수행하지 않았다. 공개 URL이 원시 자료의 무제한 사용 허락을 보장하지 않는다. 정밀한 현실 보정에 필요한 5개 지역의 공통원인 사건 발생·통지·복구 시각, 도로/도크 용량, 주문·재고·차량 이력 결합 자료: not found. 해당 자료 없이 확률 분포를 임의 설정하더라도 stress distribution이라고 부른다. 현실 발생률 추정이라고 쓰지 않는다.

## 6. 기존 H/R/P 시험에 더해야 할 음성 대조와 반증 팔

### 6.1 동일 29대 시드에서의 사전 선언

[제안] 일반 조사 8팔(000,100,010,001,110,101,011,111) 및 P0/P1의 같은 시드 비교를 그대로 사용한다. H=허브, R=운송 간선, P=부품 공장. 세 단독·세 쌍·삼중이 모두 있어야 한다. 실험은 먼저 기존 15개 seed block(기존 결과에서 썼다면 pilot로만), 이후 새로 봉인한 검증 시드. 각 조건 8×2=16 실행/블록, 15블록이면 240회 실행이지만 독립 반복은 15개. 실제 seed 목록과 충격 주입 실행은 not found. 고장 표적과 코드 엔진을 이번 조사에서 실행·수정하지 않았다.

원래 일반 조사의 기본 제안 onset=48시간(5760틱), duration=8시간(960틱), severity=100%, 즉시 통지. 이 값은 관측값이 아니다. 아래 시험은 추가 제안으로 각 축의 비교 목적을 봉인한다. 요인 전체 곱을 무조건 실행하기보다 먼저 각 반례 fixture와 핵심 팔, 그 후 독립 test를 실행한다.

| ID | 반증 질문 / 비교 팔 | 변경 요인과 유지 조건 | 실패 증거 |
|---|---|---|---|
| N0 | no-op, 계측/비계측 | 000 또는 감소율 0; 29대·수요·정책 동일 | 장부, 작지 상태, 외생 난수 해시 변경 |
| N1 | 무관한 간선의 장애 | 결과를 보기 전 실제로 연결되지 않는 toy 간선, 동일 29대 중 그 간선의 차량 공유 없음. 현실 판에 그런 간선이 없으면 toy에서만 수행 | 직접/공유/정보 경로가 없는데 전파 생성 |
| N2 | 재고 완충 단일 충격 | 재고와 수요는 기존 상태, 커버리지 충분한 시점과 부족한 시점은 training 계측으로 선택 | 초기 재고가 충분한데 물리 원인 없이 즉시 강제 정지 |
| N3 | 공유 경로와 독립 경로 | 각 단일 표적의 직접 장애 지속·강도 일치, 실제 공유 자원 집합과 비공유 집합을 holdout에 포함 | 대체 경로가 공통 차량·도크를 쓰는데 독립 가용성으로 계산 |
| N4 | 동시 vs 순차/엇갈림 | 8시간 각각, H/R/P 동시 또는 상대 시작 +4h/+8h 및 역순; 단일 충격의 onset도 그 조합에 대응하도록 재실행 | 시작시각이 다른 단독 팔을 섞어 잘못된 상호작용 산출 |
| N5 | 동일 비가동 시간, 다른 지속 구조 | 예: 각 자원 8시간 연속 vs 2시간×4회, 동일 창 내 총 차단시간 8h, 시작·간격 등록 | 가동률만 같으면 손실이 같다는 예측 실패; 실제 원인은 휴식·재고·대기 차이 |
| N6 | 정보 지연 | 동일 물리 충격에서 즉시 통지/30분 지연; P0/P1 모두 동일 허용정보 | 통지 전 정확한 표적 또는 남은 기간을 사용한 후보 |
| N7 | 종료 경계 | onset 48h vs 192h, 각각 동일 8h; 각 시점별 무충격 참조, 공통 추적 창 분석 | 후기 장애에서 미완료 비용 누락으로만 정책 우위 |
| N8 | 우회/대기 | 기존 허용 경로 안에서만 우회, 대기, 현재 정책 비교; 새 차량·재고·공장 금지 | 짧은 충격 또는 공동 차단에서 우회가 비용과 OTIF를 악화 |
| N9 | rank inversion | 높은 평시 물동량 표적과 낮은 물동량 필수 BOM 표적을 training에서 고정; 다른 상태·다른 표적 test | 구조 중심성 순위와 실제 조건부 손실의 순위 역전 |
| N10 | 비활성 공통원인 라벨 | 물리 일정·통지·정책 입력 완전히 동일, 평가기 전용 cause_id만 재표기 | 결과가 달라지면 숨은 라벨 사용 또는 엔진 부작용 |

모든 시각·강도·기간은 제안. N1–N3 toy 구조 변경은 공식 배차 채택 실험이 아니다. N10에서 cause_id가 실제 공개 통지의 일부인 경우에는 동치 조건이 성립하지 않으므로 평가기 전용 라벨만 바꾼다. 원 연구 동기: Toyota 공통 백업 실패 https://global.toyota/en/newsroom/corporate/39732568.html ; Tomlin 지속시간 차이 https://doi.org/10.1287/mnsc.1060.0515 ; Ledwoch 우회 실패 https://doi.org/10.1016/j.ijpe.2017.12.013 ; Brintrup 제품·토폴로지 한계 https://doi.org/10.1007/s12159-015-0128-1 .

### 6.2 같은 주변 분포, 다른 의존성을 만드는 합성 충격

[제안/유도] 각 master seed에서 동일 세 H/R/P의 기본 주변 발생확률 p를 주되 의존성만 변경하는 toy shock generator. 독립 arm은 U_H,U_R,U_P 각각 Uniform(0,1), 공통 arm은 하나의 U를 공유한다. I_j=1(U_j<p), 공통에서는 I_j=1(U<p). 각 자원의 주변 발생확률은 p로 동일, 삼중 발생확률 독립 arm p³, 공통 arm p. p=0.1이라면 0.001 vs 0.1. 실제 분포와 무관한 민감도 계산이다. 강도와 기간도 같은 선언된 값으로 두고 실제 차단시간의 주변 평균이 같아도 공동 노출이 달라지는 효과를 측정한다. 고정 111 팔의 결과 자체가 확률적 공통원인 빈도 측정인 것은 아니다.

아래 Python은 평가기용 manifest 생성 예(실행/TAKT 연동 미검증). 외생 수요와 shock stream의 생성은 별개로 고정하고, 정책에는 manifest를 주지 않는다. 코드의 seed는 예제이며 실제 검증 seed 아님.

    import numpy as np

    def event_manifest(master, targets, mode, p=0.1, onset=5760,
                       duration=960, severity=1.0):
        assert mode in ("independent", "common")
        assert 0 <= p <= 1 and 0 <= severity <= 1
        # stable scenario namespace and separate child streams
        ss = np.random.SeedSequence([int(master), 1010, 2026])
        streams = [np.random.default_rng(x) for x in ss.spawn(4)]
        common = streams[0].random()
        independent = [g.random() for g in streams[1:]]
        shocks = []
        for j, kind in enumerate(("H", "R", "P")):
            u = common if mode == "common" else independent[j]
            if u >= p:
                continue
            shocks.append({
                "target_type": kind, "target_id": targets[kind],
                "shock_id": f"{master}:{kind}",
                "cause_id": f"{master}:common" if mode == "common"
                            else f"{master}:{kind}:independent",
                "start_tick": onset, "end_tick_exclusive": onset+duration,
                "notice_tick": onset, "capacity_fraction": 1-severity
            })
        return {"seed_block": master, "fleet": 29, "horizon_ticks": 24780,
                "mode": mode, "synthetic_p": p, "events": shocks}

RNG 하위 stream의 구현 근거: https://numpy.org/doc/stable/reference/random/parallel.html . NumPy 및 BitGenerator 버전, 안정된 target_id 매핑, seed·생성 결과 해시를 저장한다. 이 코드의 independent와 common은 서로 다른 결합 분포를 가진 sensitivity 실험이지 개별 seed에서 항상 같은 피해 대상이 나오는 정책 비교가 아니다. 각 mode에서 P0/P1은 동일 manifest를 재사용한다. 실제 29대 실험의 8개 고정 조합은 위 난수 추첨 대신 사전 지정 mask로 실행하고 그 조합의 조건부 효과를 보고한다.

### 6.3 엔진 검증과 현실 타당성을 혼동하지 않는다

Robert G. Sargent (2013), “Verification and validation of simulation models”, Journal of Simulation 7(1),12–24. https://doi.org/10.1057/jos.2012.20 . [통상] 개념모형 타당성, 프로그램 검증, 운용 타당성, 입력 자료 타당성의 구별. TAKT가 아래 검증을 통과해도 실제 BMW·Toyota의 외부 타당성을 얻었다고 주장하지 않는다.

[제안] 기존 이벤트 순서에서 차량 하나가 동시에 두 곳에 있지 않음, 재고·재공·운송 중 수량이 보존됨, 도크 대기·충격·법정 운전시간이 서로 중복 차감되지 않음, 생산 재개가 실제 BOM과 설비 용량을 만족함을 확인한다. 0.5 용량을 매 틱 floor(0.5)=0으로 처리해 영구 정지시키지 않는다. 진행 중 적하역·주행·가공의 중단/재개 규칙은 코드 기준으로 봉인한다. 장애 발생 전 같은 외생 event hash와 상태가 일치하는지, 관측이 다른 시점 이전에 정책 차이가 새로 생기지 않는지 확인한다. 대조 정책 자체가 평시 다르면 정책 간 충격 전 상태 차이는 가능하므로 각각 자기 무충격과 비교한다.

실제 시뮬레이터가 아직 검증되지 않은 장애 기작은 “구현 가정”으로 별도 표시한다. 실험 팔의 timeout, 오류, 완주 실패, 법 위반, 미처리 작지를 빼고 성공 사례만 평균하지 않는다. 누락 팔과 공통된 블록 제외의 영향을 따로 보고. 동일 결과를 여러 번 재생하는 것은 reproducibility, 다른 새 독립 seed에서 효과가 재현되는 것은 replication, 독립 현장 자료에 맞는 것은 validation이다. 이번 조사에서 세 가지의 직접 실험 결과는 not found.

## 7. 통계 설계: 독립 표본, 공동 기준, 희귀 원인의 함정

### 7.1 불확실성은 모델 오차와 Monte Carlo 오차를 분리

Tim P. Morris, Ian R. White, Michael J. Crowther (2019), “Using simulation studies to evaluate statistical methods”, Statistics in Medicine 38(11),2074–2102. https://doi.org/10.1002/sim.8086 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6492164/ . ADEMP(aims, data-generating mechanisms, estimands, methods, performance measures)로 계획하고 유한 반복의 Monte Carlo uncertainty를 보고하는 방법을 제시한다.

[제안] 하나의 독립 master seed block은 초기상태·외생 수요·충격 생성 및 나머지 외생 스트림의 독립 반복이다. 같은 seed의 16팔, 29대 차량, 여러 틱·작지·부품은 독립 표본이 아니다. 같은 지진/기상 사건을 여러 seed에서 재사용했다면 목표가 새 사건까지 일반화하는 경우 사건이 상위 cluster다. 고정된 재난 manifest 조건에서 seed 효과만 평가한다면 조건부 추정이라는 점을 명시한다.

n 독립 블록의 차이 D_s에 대해

$$\bar D=n^{-1}\sum_s D_s,\quad
MCSE(\bar D)=\sqrt{\frac{1}{n(n-1)}\sum_s(D_s-\bar D)^2}.$$

단위는 D와 동일. CI는 블록에 독립성·표본크기·분포 가정을 검사하고 짝 t 또는 블록 재표집으로 구한다. bootstrap으로 인위적으로 데이터 수를 늘려 작은 독립 n의 정보량 한계를 해소하지 못한다. 시뮬레이션 모델의 구조/입력 오류는 MCSE 감소로 없어지지 않는다. 모델 가정별 시나리오 결과와 반복 오차를 따로 표시.

### 7.2 공통 난수의 실패와 공유 기준의 가짜 정밀성

Paul Glasserman, David D. Yao (1992), “Some Guidelines and Guarantees for Common Random Numbers”, Management Science 38(6),884–908. https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers ; 저자 공개 원고 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf . CRN이 유리한 조건은 단조성·연속성 등이며 무조건 분산 감소가 보장되지 않는다.

[유도] 같은 조건의 비용 Y0,Y1에서 D=Y0−Y1이면

$$Var(D)=Var(Y0)+Var(Y1)-2Cov(Y0,Y1).$$

공분산이 음이면 독립 생성 대비 분산이 커질 수 있다. 예제 두 팔 분산이 각각 1(비용²), 상관 −0.5이면 Var(D)=3, 독립일 때 2. 동일한 seed ID라고 정책의 RNG 호출 순서·업무 대응이 같아지는 것은 아니다. 외생 수요·장애·교통·처리 시간 stream을 의미별로 분리해 결과 hash 및 실제 대응을 점검한다. 외생 스케줄 불일치면 paired comparison 무효. 공분산이 낮은 결과 자체를 삭제하지 않는다.

기준 Y0를 m개 후보가 재사용할 때 차이 D_j=Y0−Y_j라면

$$Cov(D_j,D_k)=Var(Y0)-Cov(Y0,Y_k)-Cov(Y_j,Y0)+Cov(Y_j,Y_k).$$

독립적인 세 Y0,Yj,Yk라 해도 기준 공유 때문에 Cov(D_j,D_k)=Var(Y0). m개 후보 CI를 독립으로 조합하지 않는다. seed 블록 전체(동일 기준과 모든 파생 팔)를 한꺼번에 재표집한다. 같은 기준 재사용은 실행을 아끼는 장치이지 표본을 늘리는 장치가 아니다. Charles W. Dunnett (1955), “A Multiple Comparison Procedure for Comparing Several Treatments with a Control”, JASA 50(272),1096–1121, https://doi.org/10.1080/01621459.1955.10501294 는 공통 대조군의 다중 비교 문제에 대한 고전적 방법. 우리 paired factorial에서 그대로 임계값을 가져오기보다 블록의 실제 공분산과 사전 family를 사용한다. Bonferroni는 보수적 대안(동시 포함에 대한 합집합 부등식의 유도).

### 7.3 희귀 장애 oversampling과 모집단 역전의 반례

[제안/유도] 층 h는 판×공통원인 종류×장애기간×강도×겹침 등의 사전 정의. 실제 배포확률 p_h, 시험설계 확률 q_h. 효과 θ_h=E[D_s|h], 양수는 개선. 목표와 표본을 혼동하지 않으면

$$\theta_{dep}=\sum_h p_h\theta_h,\quad\theta_{stress}=\sum_hq_h\theta_h.$$

무작위 q에서 표본을 뽑고 목표 p를 알고 있을 때 p/q를 적용할 수 있다(모든 p>0 층에 q>0, 일치하는 조건부 생성 분포 필요). 현재 p_h와 공동 장애 빈도는 not found. 따라서 스트레스 분포에서의 개선만 보고한다. 고정 격자의 equal-weight는 실제 연간 노출 확률이 아니다.

[반례] 두 층 일반/희귀에 대한 가상 개선 −2,+20 비용 단위. 희귀를 50% 시험하면 평균 +9, 실제 희귀 비중을 가상 1%로 놓으면 −1.78이다. p_rare=x이면 θ=−2+22x, 부호가 바뀌는 경계 x=2/22≈9.09%. 이 수치는 외부 모집단 추정값이 아니라 가중 역전의 산술 예제다. 가중치 불확실성이 크면 가능한 p 집합에서 min/max θ를 보고, 부호가 뒤집힐 수 있으면 “배포 개선 not found”. 가중치가 확정되지 않으면 층별 결과를 원자료와 함께 유지한다.

한 개의 고장 사건에서 여러 팔을 파생해 희귀 사건을 많이 세는 것은 사건 모집단의 독립 표본을 추가하는 것이 아니다. 표본 확장 시 사건·판·seed의 상위 구조를 함께 기록한다. ADEMP와 데이터 생성 설계 근거: https://doi.org/10.1002/sim.8086 .

### 7.4 비유의 ≠ 효과 없음, 홀드아웃 누출 ≠ 예측 성공

Daniël Lakens (2017), “Equivalence Tests: A Practical Primer for t Tests, Correlations, and Meta-Analyses”, Social Psychological and Personality Science 8(4),355–362. https://doi.org/10.1177/1948550617697177 . [통상] 무효가설을 기각하지 못하는 것이 효과가 0에 가깝다는 증거는 아니다. 의미 있는 최소효과를 정하고 등가성 검정을 수행한다.

[제안] Δ를 정책 차이 또는 특정 결합 상호작용의 평균(해당 지표 단위)으로 하고, ±ε는 실제 이해관계자가 정한 실질 허용오차. 양쪽 one-sided test를 각각 α=0.05로 수행하는 통상 TOST에서는 90% 양측 CI가 (−ε,+ε) 안에 포함되면 실질적으로 무시할 수 있는 효과의 근거로 분류한다(적절한 paired t 가정, family 조정은 별도). 단순 95% CI가 0을 포함하면 미결. ε는 원 판정 계약의 실제 값과 별도 승인을 읽어 정해야 하며 값은 not found. 등가성은 “한 번도 법규 위반 없음” 같은 비타협적 계약을 완화하는 용도로 쓰지 않는다.

Gavin C. Cawley, Nicola L. C. Talbot (2010), “On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation”, JMLR 11,2079–2107. https://jmlr.org/papers/v11/cawley10a.html . 모델 선택 자체에 발생하는 과적합 및 선택 후 편향을 보고한다. 우리 순위·레버·기간·정시율 margin을 같은 시험 seed에 계속 맞추면 그 seed는 training으로 승격되어 더 이상 독립 검증이 아니다.

[제안] (i) 기존 seed pilot, (ii) 새 seed holdout, (iii) 새 표적 및 겹침 holdout, (iv) 다른 판 holdout을 구별한다. 하나의 표적을 여러 seed로 평가해도 표적의 일반화 n은 늘어나지 않는다. 표적·기저 상태·길이의 수가 충분하지 않으면 그 제한된 목록에서만 결론. 모든 성능을 본 뒤 가장 유리한 모델/평가지표를 고르지 않고 실패한 후보도 registry에 보관한다.

## 8. 취약도 순위와 완화 정책을 실제로 기각하는 계약

[제안] 목표는 (A) 강제로 끊었을 때의 영향도, (B) 다른 장애에 노출되었을 때 자신의 장애 가능성, (C) 배차 변경 시 손실 절감이라는 서로 다른 추정량이다. 높은 자체 취약도가 높은 시스템 영향이나 큰 완화 가능성을 자동으로 뜻하지 않는다.

Y는 높을수록 나쁜 기존 비용 또는 사전 지정된 별도 서비스 손실. L_{p,z,s}=Y_{p,z,s}−Y_{p,000,s}, D_{z,s}=Y_{P0,z,s}−Y_{P1,z,s}, M_{z,s}=D_{z,s}−D_{000,s}. 이미 무충격 차이로 정의된 서비스 지표는 차이를 중복 차감하지 않는다. 양의 D는 같은 충격의 개선, 양의 M은 평시 차이 이상의 추가 내성. 예시 D000=10, D111=2이면 후보가 충격 아래 여전히 2만큼 좋지만 M111=−8로 추가 장애에는 더 취약하다. toy 수치이며 실제 결과 아님.

사전 예측기별 평가:

- B0: 조건 유형별 training 평균 또는 단순 상수.
- B1: 구조 중심성/평시 운송량.
- B2: BOM 필수성, 유효 재고 커버리지, 실제 대체 용량과 차량 점유.
- B3: 상태/경과시간 및 공동원인 포함 DBN.
- B4: 단독 손실 단순 합.
- B5: 결합 상호작용을 추가한 후보.

전부 같은 정보 시점과 계산 예산에서 비교. 구조만 필요한 전처리는 사전 선언. 예측 목표 i는 (표적 집합, 시작 상태의 공개 특성, 강도, 기간)이며 실제 대상별 평균 손실 V_i의 불확실성도 존재한다.

$$MAE=\frac1m\sum_i|\hat V_i-V_i|,\quad
\rho_s=\mathrm{Corr}(\mathrm{rank}(\hat V_i),\mathrm{rank}(V_i)).$$

m은 holdout 조건 개수, 독립 seed 수 아님. MAE는 손실과 같은 단위, 순위 상관은 무차원; 동률 평균 순위, 분산 0이면 NA. 상관만으로 손실 크기·행동 효율을 검증하지 않는다. 기준과 후보의 MAE 차이, 순위 불일치, 최대 손실 놓침, joint 조건의 과소예측을 모두 공개. 예측값과 실제 평균은 서로 다른 표적/seed 층의 블록 불확실성을 유지해 비교한다.

**예측기와 정책의 실패 판정표(문턱값은 사전 제안, 실제 기존 계약 값 아님)**

| 가설 / 위험 | 반증·보류·승인 구분 |
|---|---|
| 공통원인 부모/공유차량을 고려한 모델이 필요 | M2가 M0보다 홀드아웃 오류를 확실히 개선하지 못하면 복잡성 채택 보류. 충분한 검정력에서 동등성 범위 내라면 실질 개선 없음으로 분류 |
| 단일 순위가 결합 손실을 예측 | 결합 holdout에서 Spearman의 95% CI 상한 ≤0이면 양의 순위 예측력 가설 기각; 하한 ≤0이면 성공 미입증. m이 너무 작아 식별 불가면 not estimable |
| 복잡 순위가 기준보다 유리 | MAE_base−MAE_candidate의 상한 ≤0이면 개선 가설 기각(0 포함 시 미결). 구조 모델을 유리한 표적만 골라 평가하지 않음 |
| 결합 완화가 실제 서비스/비용에 유효 | 111에서 D와 M, 기존 비용 마진/OTIF 마진/법·blocked 계약을 모두 보고. D 또는 M의 상한 ≤0이면 해당 우월성 가설 기각. 실질효과 기준과 CI 하한을 넘어야 개선 승인 |
| 모든 결합 조건에서 강건 | 110,101,011,111 중 하나라도 기존 계약을 확실히 위반하거나 새 법위반/blocked가 발생하면 보편 강건성 기각. 평균 개선으로 상쇄하지 않음 |
| 종료 장부에 의한 거짓 우월성 | 공식 비용 감소가 미완료 작지 증가와 그림자 지각 부담 증가를 동반하면 적어도 서비스 내성 우월성 보류/반증; 원 장부는 유지 |
| 통지 정보·물리 조건 공정성 | 동일 정책 arm의 no-op 불일치, 수요 hash 불일치, oracle leakage, 차량 증차·법정 시간 리셋은 실험 무효. 성능 비교에 쓰지 않음 |

기존 계약의 정확한 cost margin, OTIF margin, blocked 정의는 not found. 새 임계값을 몰래 확정하지 않고 검증 실행 전에 원 계약을 불러와야 한다. 공동 충격 극단 손실과 비유의 개선을 함께 보고한다. 신뢰구간의 폭이 너무 크면 “실패 증거 없음”이 아니라 “미결”이다.

## 9. 지식베이스에 보존할 연구 계약, 미확인 항목

[제안] 연구 레코드는 단순 승/패 이외에 다음을 저장한다.

    claim_id, source_url, source_authors_year_venue, evidence_grade,
    source_access_level, source_population, outcome_definition,
    external_validity_limit, board_id, engine_commit, policy_commit,
    baseline_run_id, seed_block, parent_hazard_id, split_id,
    H_target, R_target, P_target, shock_mask, shock_manifest_hash,
    demand_hash, onset_tick, duration_ticks, residual_capacity, notice_tick,
    direct_outage, forward_events, backward_events, shared_vehicle_events,
    n_due, n_ontime, open_overdue, ledger_total, ledger_components,
    diagnostic_open_late, loss_area_positive, loss_area_signed,
    service_recovery_event, followup_h, physical_recovery_time,
    legal_violations_new, blocked_orders_new, run_status,
    estimand, stress_weight, deployment_weight_or_NA,
    paired_difference, CI_method, CI_bounds, multiplicity_family,
    predeclared_falsifier, verdict, failure_reason

기준판 provenance가 같은 레코드의 상관을 유지. 판, 사건, seed의 세 층을 별개 ID로 관리. 독립 표본 단위와 발생률 가중 분모를 공개. 문헌의 변수·시점·분모와 우리 지표의 변환 가능 여부를 기록. 원칙 근거 Morris et al. https://doi.org/10.1002/sim.8086 ; Sargent https://doi.org/10.1057/jos.2012.20 .

| 이번 조사에서 요구됐지만 확보되지 않은 근거 | 상태 |
|---|---|
| 지정 세 논문의 독립적인 동일 조건 재현 실패 논문 | not found; 반대 실증·조건부 모형 연구는 찾았으나 replication failure로 오인하지 않음 |
| 29대 공유 차량의 전파확률, 조건부 공동원인 CPT, 복구곡선 | not found |
| 5개 지역의 실제 공장/허브/경로 공동 장애 빈도와 정상 노출 분모 | not found |
| 자동차 물류의 실측 도크·도로·부품 생산 동시 장애 효과, 30초 계수 | not found |
| 기존 seed 목록, 실행 가능한 shock API, 동일 상태 재생 검증, 원 판정 계약 수치 | not found; 이번 조사에서는 기존 일반 보고서와 내부 브리프를 읽었고 전체 엔진 소스/원시 로그의 발굴 또는 실행은 하지 않음 |
| 결합 충격 홀드아웃 순위/정책 결과, 불확실성 CI | not found; 위 실험 계약의 실행 후에만 채울 수 있음 |
| 8.6일 초과 복구의 전체 평균 및 실제 고객 출하 회복일 | not found; 개별 사건의 단계별 공식 발표만 사용 가능 |
| 공개 코드/자료의 설치 재현과 라이선스 완전 검증 | not found; 자료 위치 확인까지만 수행 |

조사 제약과 연구자 선택: 기존 보고서의 세 시드 문헌은 방향·한계를 확인했으나 직접 링크 403 및 일부 PDF 화면 재확인 실패. 이번 조사에서는 Diem의 공개 출판 본문, Toyota/Renesas/USACE 공식 페이지, Brintrup의 공개 출판 PDF 텍스트, Todo의 RIETI 공개 원고 및 일부 화면, 기타 출판사 및 저자 기관 초록을 확인했다. 일부 자료는 검색 색인만으로 확인했으며 원문 전체·원자료 실행은 완료하지 않았다. 날짜 차이와 toy 수치는 독자적 산술 또는 실험 설계 제안이다. 원 장부·법규·외부 수요를 바꾸지 않았고, 실제 실험을 수행했다거나 후보가 성공했다고 주장하지 않는다. 별도 구조 변경 toy와 실제 배차 시험의 결과는 혼합 금지.

## 10. 이 시각이 우리 경우에 바꾸는 것 — 최종 권고-출처 대응표

| 권고 | 반대 검토로 추가할 변경 | 근거 URL |
|---|---|---|
| X010-C01 | 높은 연결성이 피해와 복구 양쪽에 기여한다는 경쟁 가설을 시험; 비전파·대체 가능성 계측 | https://doi.org/10.1111/jors.12119 ; https://doi.org/10.1111/roie.12541 ; https://doi.org/10.1093/qje/qjw018 |
| X010-C02 | 단순 연결·중심성 순위에 BOM, 재고 및 실효 대체 용량 반례를 넣고 새 표적 검증 | https://doi.org/10.1007/s12159-015-0128-1 ; https://doi.org/10.1063/1.5010766 ; https://www.nature.com/articles/s41598-022-11522-z |
| X010-C03 | 공통원인 ID, 정보·물리 분리, 백업/경로의 공유 차량·도크 점유 확인; 공동 확률을 독립 곱으로 대체 금지 | https://global.toyota/en/newsroom/corporate/39732568.html ; https://doi.org/10.1016/j.ejor.2020.09.053 ; https://doi.org/10.1080/00207543.2019.1661538 |
| X010-C04 | 8팔의 상호작용 부호를 양·0·음 모두 허용; 동시가 각 단독보다 크다는 명제와 초가산을 구별 | https://www.tandfonline.com/doi/full/10.1080/00207543.2021.1987547 ; https://doi.org/10.1504/IJISE.2024.138023 |
| X010-C05 | 짧은/긴 장애 및 동일 비가동시간의 다른 패턴, 우회/대기 반례. 재고·증차는 별도 대안 | https://doi.org/10.1287/mnsc.1060.0515 ; https://doi.org/10.1016/j.ijpe.2017.12.013 |
| X010-C06 | 물리·가동·출하·서비스 회복을 분리, 공통 추적 창과 검열; 8.6일 밖 회복을 채워 넣지 않음 | https://www.rieti.go.jp/jp/publications/dp/13e028.pdf ; https://www.renesas.com/en/about/press-room/update-10-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-production-capacity ; https://www.nab.usace.army.mil/Media/News-Releases/Article/3802402/us-army-corps-of-engineers-announces-full-restoration-of-baltimores-fort-mchenr/ |
| X010-C07 | BW와 ripple의 손실을 분리, 분모 0은 NA, 시간 면적과 작지 건수 함께 확인 | https://doi.org/10.1287/msom.1060.0149 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md |
| X010-C08 | 원 장부 보존, 미완료 지각·종료 검열의 진단 열 추가. 장부 변경은 별도 실험 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md ; 내부 00-PROJECT-BRIEF.md (공개 URL not found) |
| X010-C09 | 공개 그래프·도로 피드는 부분 검증에만 사용; 고장 발생률·공동 피해의 실제 보정은 별도 | https://arxiv.org/abs/2401.15299 ; https://github.com/ciol-researchlab/SupplyGraph ; https://data.transportation.gov/Roadways-and-Bridges/Work-Zone-Data-Feed-Registry/69qe-yiui |
| X010-C10 | 공통 RNG 부호 및 외생 stream 검사, 공유 기준을 독립 n으로 세지 않음, 희귀원인 가중 분리 | https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers ; https://doi.org/10.1080/01621459.1955.10501294 ; https://doi.org/10.1002/sim.8086 ; https://numpy.org/doc/stable/reference/random/parallel.html |
| X010-C11 | 미결과 실질 무효를 구분, 테스트 재튜닝 금지, 독립 홀드아웃 순위와 결합 완화 각각 기각 가능 | https://doi.org/10.1177/1948550617697177 ; https://jmlr.org/papers/v11/cawley10a.html |
| X010-C12 | 29대 동일 계약의 엔진 no-op 및 보존 검증, 이후 모델과 정책의 외부 타당성 별도 판정 | https://doi.org/10.1057/jos.2012.20 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X010/webgpt.md |
