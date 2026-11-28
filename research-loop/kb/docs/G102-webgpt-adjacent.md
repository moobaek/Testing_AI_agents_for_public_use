---
id: G102-webgpt-adjacent
question_id: G102
domain: game-design
source: webgpt-adjacent
title: 경제 제재가 플레이를 막는 임계점
origin: platform_all/factory_automation_mvp_web/claude/world-map-game-loop-20261102.md — 계약 실패 처벌 세기와 평판 단계 제안값
---
# G102 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# G102 연구보고서 — 실패 후에도 위험을 유지하는 계약 경제: 운전자본, 시장 접근, 복구 제어와 위험 검증

조사일: 2026-11-29. 범위: 공장·물류 시뮬레이션 게임 TAKT에서 실제 손실은 보존하면서 실패 후 경제 활동의 선택지가 사라지는 현상을 줄이는 방법. **이웃 분야 · 최근 동향**에 한정한 보완 보고서. Deep Research 미사용.

## 0. 결론과 기존 조사와의 차이

기존 일반 조사 원문을 GitHub 플러그인으로 읽었다. 파일: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md (읽은 blob SHA b1d3dd4eff28932fd2fc3e7d79c8168bdf29c007). 기존 조사에서는 실패의 시간 비용, 게임 경험, 현금 징수 상한 및 미수 페널티, 베타 평판, 계약 접근 집합, 확률적 회복 가능성, CRN, 생존분석, 복구 계약의 가상 실험을 다뤘다. 본 보고서는 그 결과를 반복 추정하거나 합쳐서 독립 증거 수를 부풀리지 않는다. 새로운 질문은 **벌금을 줄이지 않고도 계약의 결제 구조, 규모, 참여 조건, 정보 제공 방식 및 위험 예산을 바꿔 실제 회복 경로를 남길 수 있는가**이다.

주요 판정:

- **경제학 — 자본 부족이 기회 부족으로 이어지는 구조가 실재할 수 있다.** Balboni 등(2022, QJE)의 자산 이전 실험은 특정 환경의 자산 문턱을 뒷받침한다. 이를 보편적인 빈곤/게임 임계치로 해석하지 않는다. https://doi.org/10.1093/qje/qjab045
- **운전자본 — 계약의 명목 이익과 지급받는 시점을 분리한다.** EU Payment Observatory 2025 보고서에서 공급자 응답 기준 B2B·G2B의 평균 지급기간이 모두 60일을 초과한다. 정산 시점 자체가 중요하다는 현실 근거이지 게임에서 60일을 사용하라는 근거가 아니다. https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en
- **조달 — 작은 계약 단위와 계약 규모에 비례한 진입조건, 실제 재발 방지의 증거를 사용한다.** 영국 Procurement Act 2023과 2026년 갱신 지침에 그러한 제도 설계 사례가 있다. 실제 배제와 안전·법적 제약을 무시하는 제도가 아니다. https://www.legislation.gov.uk/ukpga/2023/54/section/22 ; https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-lots-html ; https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-debarment-html
- **제어·ML — 보상 최대화와 위험 경계 판정을 분리한다.** Recovery RL(2021), chance-constrained MPC(2022), DSRL(2024), CVaR-CPO(2025), conformal risk control(2024)은 각각 위험을 별도로 계측·검증하는 설계의 참고점이다. 로봇의 안전 보장이나 분류기의 통계적 보장이 플레이어의 경제적 회복을 보장하는 것은 아니다. https://doi.org/10.1109/LRA.2021.3070252 ; https://proceedings.mlr.press/v168/pfrommer22a.html ; https://arxiv.org/abs/2306.09303 ; https://doi.org/10.1109/TNNLS.2023.3331304 ; https://arxiv.org/html/2208.02814
- **반대 효과도 측정한다.** Engelmann 등(2023, RAND Journal of Economics)은 불이행과 재제안이 있는 경매에서 불이행 성향이 상대의 입찰을 바꿔 일부 조건에서 불이행자에게 이익을 줄 수 있음을 이론으로 보이고 실험에서는 높은 불이행 확률의 효과가 더 뚜렷했다. 복구를 지원하는 정책의 전략적 악용을 검증할 이유다. https://doi.org/10.1111/1756-2171.12448

본 조사에서 직접적인 공장·물류 계약 게임의 동일 실패 후 현금·평판·접근·회복시간을 모두 포함하는 공개 플레이테스트: **not found**. 최적 벌금률, 최적 계약 축소율, 조기 정산의 최적 기간, 절대 허용 전멸률도 **not found**. 따라서 권고는 검증할 기제이지 도메인 보정값이 아니다.

이 보고서의 추가 합성 실험에서는 최초 벌금액을 모든 팔에서 똑같이 두고 정산 지연과 계약 분할만 바꿨다. 개발 D에서 조기 정산 단독은 제한 평균 미회복시간을 8.31525일에서 7.087일로 낮췄지만 영구 잠김은 변하지 않았다. 개발 E에서 소액 계약 단독은 영구 잠김을 약 33.2892%에서 9.5928%로 낮췄다. 그러나 별도 가혹 사례 X에서 결합안은 12일 내 회복률 0%, 영구 잠김 약 93.2130%였다. 모두 §6의 가상값과 실행 코드에 근거한 결과이며 외부 실측치가 아니다. 결합안을 제품 기본값으로 채택할 근거는 없다.

### 0.1. 조사 방법과 증거 등급

검색 범위: 2021–2026년 논문·공식 조달 지침·기관 자료·공개 데이터 문서. 검색어: asset threshold poverty trap randomized transfer; small business liquidity shock subsidy survival; supplier payment times supply chain finance; second chance offers auction default reputation; UK procurement lots proportionate conditions self-cleaning; recovery RL chance-constrained MPC CVaR; conformal risk control; offline safe RL data; StarCraft human economic trajectory replay dataset; matched game failure recovery playtest.

열람: 공식 영국 지침, EU 관측소 및 연구기관 설명, QJE 출판사 초록과 저자 보관본 안내, Recovery RL arXiv 원문, PMLR 논문 설명, ICLR 및 arXiv CRC 본문, RAND 논문 기관 저장소 원문 텍스트, DSRL 데이터 설명·저장소, Scientific Data 원문 및 Zenodo 데이터 설명. 출판사의 접근 제한, 로봇 차단, 일부 저장소 오류가 있어 일부는 검색으로 제공된 초록/발췌에 한정했다. RAND PDF의 페이지 이미지 확인도 시도했으나 캐시 오류로 실패했다. 원자료 다운로드 또는 재분석을 수행했다고 주장하지 않는다. 논문의 정식 출판연도와 조사 시점을 구분했다. 2026년까지의 모든 연구를 망라했다고 주장하지 않는다.

| 등급 | 이 보고서에서의 사용 |
|---|---|
| 확립(수학·제도) | 명시된 가정의 수학적 결과, 특정 관할·시점의 공식 규정. 게임 전체의 효과를 뜻하지 않는다. |
| 실증(조건부) | 해당 자료·실험의 표본과 처치 내에서 관찰된 결과. 인과추정은 설계에 따라 한정한다. |
| 관행/사례 | 조달 제도, 공개 벤치마크 및 구현 사례. 산업 전체의 보편적 관행이나 최적성 주장이 아니다. |
| 논쟁/미확정 | 결과의 외적 타당성, 관찰연구의 교란, 다른 영역으로의 전이, 전략적 반응. |
| 제안/합성 | 본 보고서의 모델·지표·실험값; 실측이나 채택된 기본 설정이 아니다. |
| not found | 이번 검색에서 요청 조건에 맞는 직접 증거·자료를 찾지 못함. 부존재 증명 아님. |

가정: 단일 플레이어의 경영 게임, 게임 화폐 CU, 시뮬레이션 일과 실제 플레이 분의 별도 기록, 실패가 끝난 순간의 상태 복제가 가능하다고 가정한다. 원 프로젝트의 실제 실패 페널티 설정, NPC 그래프, 가격·정산 기한, 플레이 로그, 난이도 설정 및 복구 계약 공급은 제공되지 않았다: not found. 실제 산업 모드의 안전, 납기·품질·법적 적격성과 계약 책임은 절대로 완화하지 않는다는 가정을 채택한다. 원 프로젝트 배경은 사용자 질문과 기존 원문이며, 제품 구현 사실을 독립 확인한 것이 아니다.

## 1. (a) 관측량과 의사결정 정보 — 총 벌금이 아닌 회복 경로의 구조

### 1.1. 관측 단위

| 관측 대상 | 조작적 정의와 단위 | 근거/지위 |
|---|---|---|
| 실패 충격 e | 완료 실패, 취소 또는 품질·납기 위반 한 건에 대한 사전 고정 원인과 심각도, 물리 실손실 L [CU], 추가 페널티 F [CU] | 제안; 기존 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md |
| 의사결정 단위 | 계약 제안 1건 또는 입찰/수락·대기·수리·협상·자금조달 선택 1회, 시점 t [틱 또는 일] | 제안; 조달 참가조건과 선정조건의 구별 https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-conditions-of-participation-html |
| 회복 사건의 단위 | 동일 사전 실패 스냅숏 × 맵/버전 × 외생 시드 × 정책; 사람은 무작위 배정된 플레이어 × 실패 에피소드 | 제안; 유사한 조건의 반복 비교 https://doi.org/10.1111/1756-2171.12448 |
| 계약 유동성 부담 K_j | 계약 j를 수락해 첫 정산을 받을 때까지 필요한 최대 순현금 지출 [CU], 단순 원가/보상과 다름 | 제안; 지급 지연의 근거 https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en |
| 계약 접근 | 기술적으로 수행·금융상 착수·납기/안전/품질 준수·NPC 참가조건 충족하는 실제 제안 수 [건/결정 기회] | 제안; 영국 조달 참가조건 https://www.legislation.gov.uk/ukpga/2023/54/section/22 |
| 잠김 | 현재 수행 가능한 모든 계약이 없는 사건; 미래 확정 수입이나 재진입 행동이 없어서 회복할 수 없는 흡수 상태는 별도 기록 | 제안; 위험구역 및 복구 정책의 참조 https://arxiv.org/abs/2010.15920 |
| 회복 | 현금, 지급 의무, 정상 계약 접근, 수행 능력이 사전 고정 기준을 다시 충족하는 첫 시각 | 제안; 자본과 직업 기회의 동학 참조 https://doi.org/10.1093/qje/qjab045 |

정보 집합 I_t는 결정 직전 공개된 현금, 만기별 채권·채무와 청구 승인 상태, 가용 자산·장비, 재고·수리 일정, 공개 NPC 평가 이유 및 유효 기간, 계약별 물량·원가 추정·선급·검수·지급 기한·위약금·자격·입찰 조건, 공개 시장 상태를 포함한다. 미래 외생 충격·숨겨진 NPC의 난수·미래 실현 대금은 제외한다. 재계약을 위한 허용 수리, 검증, 공탁, 일시적인 신용 한도 등이 있다면 UI에 명시하고 로그로 남긴다. 완전정보 오라클은 플레이어 행동 모델과 분리한다. 이 정보 설계는 신규 제안이며 실제 UI 제공 여부 not found.

### 1.2. 상태와 실패 후 순환

상태 s_t=(C_t,A_t,D_t,x_t,r_t,O_t,z_t). C: 가용 현금 [CU]; A: 만기별 매출채권 벡터 [CU]; D: 만기별 채무 [CU]; x: 설비·재고·생산/운송 능력 [물리 단위별]; r: NPC별 성과 이력·교정 상태 [무차원/건]; O: 표시된 제안 집합; z: 맵과 외생 수요/시장 상태. 모두 결정 시점의 상태이며 미래는 조건부 분포로 표현한다.

가설적 악순환은 실패 → 현금 및 평판 하락 → 착수 가능한 계약 크기/수 감소 → 순현금 유입·성과 증명 기회 감소 → 추가 잠김이다. 경제적 기회의 자본 의존성은 아래 자산 문턱 연구에서 구체적으로 다뤄지지만, TAKT에서 이 고리가 얼마나 강한지는 not found. https://doi.org/10.1093/qje/qjab045

반대로 페널티가 지나치게 약해지거나 구조적으로 실패해야만 유리한 계약을 제공하면 전략적 불이행이 유리할 수 있다. 경매의 다른 역할에서 관찰/모델링한 유사 기제: https://doi.org/10.1111/1756-2171.12448 . 따라서 실패 이후 지급 조건을 바꿀 때는 정상 상태의 같은 규모·위험에 대한 계약 접근에도 동일한 자격을 적용하는 대조 정책이 필요하다.

## 2. (b,c) 경제학·기업 재무·조달에서의 증거와 전이 한계

### 2.1. 자산 문턱과 경로 의존성 — 빈곤 함정 연구

Clare A. Balboni, Oriana Bandiera, Robin Burgess, Maitreesh Ghatak, Anton Heil (2022), Why Do People Stay Poor?, Quarterly Journal of Economics 137(2), 785–844. DOI https://doi.org/10.1093/qje/qjab045 ; 2021 working paper https://www.nber.org/papers/w29340 ; 저자 최종 원고 안내 https://hdl.handle.net/1721.1/144447 .

연구는 방글라데시의 매우 가난한 약 6,000가구를 11년간 관찰하고 무작위 자산 이전을 활용했다. 연구 조건에서 자산 문턱을 넘어선 가구가 더 높은 수익 기회로 이동하는 반면 문턱 아래에서는 자산이 감소하는 동학의 근거를 얻었다. 이는 특정 환경·노동시장·자산에 대한 실증이며 모든 가난이 단일 문턱에 의해 발생한다는 정리는 아니다. 다른 문헌에서 문턱 효과가 나타나지 않은 경우도 저자들이 설명한다. https://cepr.org/voxeu/columns/why-people-stay-poor

우리에게 필요한 것은 가구의 통화액을 복제하는 것이 아니라 선택지의 계단을 검출하는 것이다. 다음은 우리 모델의 진단식이며 논문 추정식의 인용이 아니다.

$$
g(c,r,x)=E[C_{t+1}-C_t\mid C_t=c,r_t=r,x_t=x,I_t].
$$

g [CU/결정 간격]는 현금 순변화의 조건부 평균이다. 관측된 현금 구간별 g와 계약 접근 확률을 그린다. 예시로 c*의 아래에서 g<0, 위에서 g>0인 상태를 찾아도 이것만으로 인과적 함정을 증명하지 못한다. 플레이어 숙련, 맵 수요, 보유 자산의 교란을 통제하고 같은 상태에서 현금·정산 조건만 무작위로 바꿔 검증한다. g의 평균이 양수라도 중간 현금 부족으로 계약을 착수하지 못하면 실패할 수 있다. 절대 자본 문턱 CU와 게임별 문턱의 존재: not found.

### 2.2. 일시적 유동성 지원이 해결하는 것과 해결하지 못하는 것

| 문헌 | 정량 결과/대상 | 적용 조건과 한계 |
|---|---|---|
| Kohei Kawaguchi, Naomi Kodama, Mari Tanaka (2021), Journal of the Japanese and International Economies 61, 101138 | 일본 소기업 관리자 설문, 자격기준의 불연속을 활용. 신속한 일시 보조금으로 생존 전망 +19%p, 영업중지 요청으로 매출 변화 추가 −10%p(기본 감소 9%p에 더함) | 생존은 관리자 전망이지 실제 장기 기업 생존의 직접 관측이 아님. 보조금과 게임 내 벌금 유예는 다른 처치. https://doi.org/10.1016/j.jjie.2021.101138 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9759107/ |
| JPMorganChase Institute, Small businesses in times of distress: lessons learned from the pandemic (2025 기관 보고서) | 기관의 기존 연구를 인용한 소기업 중위 유동성은 유입 완전 중단 시 평균 유출 약 2주분. 팬데믹 지원 종료와 2022년 폐업 증가가 함께 관찰됨 | 기업 은행 거래 기반의 맥락 의존 사례. 지원이 폐업을 지연했을 수 있다는 해석이며 지원 종료의 인과 효과를 여기서 단정하지 않는다. https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/small-businesses-in-times-of-distress |
| Anthony Flynn, Qian Li (2023), Journal of Purchasing and Supply Management 29(4), 100850 | 영국 기업의 지급기간 연구: 팬데믹 동안 지급 코드와 더 짧은 지급기간의 연관, 공급망 금융과 더 긴 지급기간의 연관, 전자 청구서의 뚜렷한 효과 없음 | 관찰연구, 표본과 제도에 따라 전이 제한. 금융 도입만으로 유동성이 개선된다는 가정은 위험. 원문 열기 제한으로 출판사 초록/발췌만 활용, 세부 회귀계수 not found. https://doi.org/10.1016/j.pursup.2023.100850 |
| Pozo 등, EU Payment Observatory Annual Report 2025 (유럽위원회, CEPS 연구팀, 2025-12-15 공개) | 2024년 공급자 응답 기준 B2B 및 G2B 평균 지급기간 모두 60일 초과, 절반 넘는 기업이 지연 지급 관련 어려움을 보고. 공식 요약은 지급조건과 지급기간이 함께 길어지는 경향을 보고 | 거래 유형·국가·조사 응답이 서로 다름. 실제 정산 지연을 별도 변수로 둘 근거이지 게임의 최적 대기시간 아님. https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en ; https://www.ceps.eu/ceps-publications/eu-payment-observatory-annual-report-2025/ |
| European Commission, EU Payment Observatory, Leveraging educational initiatives to reduce late payments in the EU (2026-07-08) | 정보·계약·청구 및 현금흐름 관리 교육 사례를 정리 | 최근 정책 사례이며 게임 UI 효과를 직접 식별하지 않음. 공장 게임의 정보 제공 효과 크기 not found. https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en |

결론: 유동성 지원의 크기뿐 아니라 만기 구조 및 진짜 수익성 회복을 검사한다. 지원을 종료한 뒤 다시 잠기는 경로를 따로 집계한다. 현실 보고서의 2주와 60일 이상은 서로 다른 분모(일반 지출을 견디는 기간 vs 청구 지급기간)로 비교·합산하지 않는다. 게임에서 동일한 일 단위를 쓰더라도 달력·물리·계약의 시간이 압축되면 실측치의 단순 비례 변환은 타당하지 않다. 실측 계약 결제 관행을 쓰는 산업 모드에서는 지역·거래군·계약별 자료를 별도 보정한다.

### 2.3. 운전자본 경로: 지급일이 다른 계약의 현금 소요량

다음은 본 연구의 이산시간 현금흐름 제안식이다. 지급 시점의 중요성에 대한 위 연구와 기존 원문의 회계 분리를 전제로 한다. https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md

계약 j의 예상 기간 h_j [일], 각 일 u의 실제 지출 o_{ju} [CU], 승인되어 지급될 입금 b_{ju} [CU], 기존 필수 현금흐름 m_u [CU, 유출 양수], 선급금 a_j [CU]라고 두자. 계약 간 현금흐름을 중복 배정하지 않는다는 조건 아래, 결정 전 예측 시나리오 w에서 최소 착수 유동성은

$$
K_j(w)=\max\left(0,\max_{0\le v\le h_j}\left[\sum_{u=0}^{v}(o_{ju}(w)+m_u(w)-b_{ju}(w))-a_j\right]\right).
$$

a_j는 b와 중복하지 않는다. m_u에는 기존 계약의 확정 현금유출에서 확정 입금을 뺀 순유출을 넣고 동일 항목을 두 계약에 중복 배정하지 않는다. K_j는 CU이며 현금흐름이 실현된 후의 사후 최대값을 의사결정 당시 정답으로 사용하지 않는다. 복수 계약에서는 합계 현금흐름의 최대 누적 부족분 K_portfolio를 재계산한다.

$$
q_j(\theta)=\inf\{k:P(K_j\le k\mid I_t)\ge \theta\},\quad
\ell_j=P(K_j>C_t+L_t\mid I_t).
$$

q_j [CU]는 K_j의 조건부 θ 분위수, θ∈(0,1); L_t [CU]는 이미 승인된 미사용 신용, ℓ_j∈[0,1]는 예상 현금부족 확률이다. α·θ 및 대출 조건의 최적 게임값 not found. 재무 위험 경계의 수학적 형식은 chance-constrained MPC를 참조한 제안이다. https://proceedings.mlr.press/v168/pfrommer22a.html

예시(합성, 출처: 이 식에 직접 대입): 원가 20 CU를 오늘, 보상 32 CU를 제3일에 받고 일 고정비 2 CU가 0~3일 매일 나간다고 하자. 첫 정산 직전까지 필요한 현금은 지급·비용의 일내 순서에 따라 달라진다. 하루 순합으로 계산하면 v=2에서 26 CU이고, 제3일 비용이 지급보다 먼저라면 중간 최저 현금 기준 28 CU가 된다. 즉 마진 12 CU를 보고 20 CU 잔액이면 가능하다고 판정하는 것은 오류다. 엔진이 tick 단위로 거래를 처리한다면 날짜 집계가 숨긴 중간 잔액도 검사한다. 이 값은 실험 예시이지 산업 범위가 아니다.

분할지급은 보상을 높이지 않고 시간구조를 조절한다. 조기 정산 수수료 f_j [CU], 지급 앞당김 d_j [일]은 별도 레버다. 조기지급으로 단지 현금이 일찍 들어온다면 전체 계약 지급액을 다시 추가하지 않는다. 계약 취소·검수 실패시의 선급금 반환 책임을 포함한다. NPC가 먼저 지급하면 NPC 측 현금·신용 위험도 생긴다는 점은 우리 양면시장 모형의 회계적 귀결이다. NPC 예산 제약을 생략하면 공짜 유동성을 도입하는 것과 같다. 구체적인 게임 수수료율, 선급금 비율, 정산 시점 최적값: not found.

### 2.4. 조달과 시장 접근: 참가조건, 소액 lots, 시정조치

영국 Procurement Act 2023 section 22 및 Cabinet Office의 2026년 갱신 조건 지침은 참가조건을 계약 수행에 필요한 재정·법적·기술 역량에 비례하게 설계하도록 한다. 계약 선정조건과 공급자의 참가조건을 구별한다. 특히 일부 감사보고서나 계약 체결 전 보험 요구 제한은 신규 진입 장벽을 줄이려는 제도의 예다. https://www.legislation.gov.uk/ukpga/2023/54/section/22 ; https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-conditions-of-participation-html

2026년 갱신 Lots 지침은 큰 조달을 여러 계약으로 쪼갤 수 있고, 공급자 다양성·공급망 위험 및 중소기업 참가에 이점이 있을 수 있다고 설명한다. 이는 제도적 목적이며 모든 분할이 효율을 높인다는 인과증거는 아니다. https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-lots-html

2026년 갱신 Debarment 지침에서는 배제 사유가 지속되거나 재발 가능성이 있는지, 피해 보상이나 재발 방지 조치 등 self-cleaning의 증거를 고려한다. 관련 배제 사유에 따라 실제 배제가 가능하며 일반적으로 최대 5년의 적용기간에 대한 설명이 있다. 이것은 특정 영국 공공조달의 제도 기간으로, 게임의 평판 지속시간이나 NPC 신뢰 계수로 전환하면 안 된다. https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-debarment-html

제안하는 계약 모델:

$$
O_t^{elig}=\{j\in O_t : q_j(\theta)\le C_t+L_t,\ x_t\in X_j,\ r_{g(j),t}\in R_j,\ z_t\in Z_j\}.
$$

O_t^{elig}는 실제 적격 제안 집합 [건]; X_j는 물리·품질·납기·안전 능력 조건; R_j는 관련 계약군 g(j)의 참가조건; Z_j는 법적·기타 필수 조건. 위험 검증을 위한 별도 모델 집합과 법적/물리적 hard gate를 혼합하지 않는다. j별 물량 n_j [개/톤 등], 가용 현금 CU, 납기 [틱], 자원별 용량 [동일 물리 단위]를 저장한다.

복수 lot의 분할이 적절한지는 수량이 실제로 나뉘는지, 최소 생산 배치 b_min [개], 고정 준비비 f [CU/배치], 검사·운송비, 합납 필요, 분할 손해를 확인한다. 예를 들어 단위 변동비 v [CU/개], 보상 가격 p [CU/개], 한 lot 크기 n [개]에서

$$
m(n)=(p-v)n-f,\quad
n_{\min}^{profit}=\left\lfloor f/(p-v)\right\rfloor+1 \quad(p>v).
$$

m은 고정비 포함 단순 기여이익 [CU/lot]. 엄격히 양의 마진을 요구하는 정수 수량의 대수적 결과이며 실측 공정 제약이 추가된다. 너무 잘게 분할하면 이익이 0 이하가 되므로 회복 경로로 보이기만 할 수 있다. 소액 계약을 양산하지 말고 최소 기술적 배치와 실수익을 검사한다. 제품별 f, v, p, 배치 크기 및 최적 분할률: not found.

### 2.5. 평판을 점수 대신 검증 가능한 약속 이력으로

과거 실패를 지우지 말고 원인, 영향을 받은 NPC/계약군, 피해 배상 여부, 원인 수정 여부, 동일 유형의 재실패 여부, 검증 계약의 성공·실패를 분리한다. UK self-cleaning은 설계의 제도적 유추이지 자동 재진입 규칙은 아니다. https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-debarment-html

기존 원문은 할인 베타 평판을 제안했다. 본 보고서에서는 이와 중복되지 않는 별도 상태형 대안을 시험한다: G_{g,t}∈{normal, probation, suspended}를 계약군 g의 상태로 두고, 실패의 종류 및 재발 방지 증거 E_t와 해당 군의 시정조치 확인으로 전이한다. 상태전이는 과거 실패 이력을 삭제하지 않는다. 한 군의 정상 상태 복귀가 다른 안전 중요 군으로 자동 전파되지 않게 한다.

$$
P(G_{g,t+1}=\text{normal}\mid G_{g,t}=\text{probation},E_t,I_t)=h_g(E_t,I_t).
$$

h_g는 실제 재인증/재접근 확률 [0,1]을 위한 추정 대상. 데이터가 없으면 임의 확률을 보정값으로 선언하지 않는다. 실험에서는 명시된 결정론적 규칙도 가능하다(예: 연속 성공 n회 및 검사 통과; n은 게임 설계값). 적격성의 이유와 다음 검증 행위를 플레이어에게 표시한다. 시정조치·안전·법적 재자격 기준은 산업 모드에서는 실제 규정으로 따로 관리한다.

### 2.6. 시장 반응과 도덕적 해이: 실패 지원이 보상으로 변할 수 있는 사례

Dirk Engelmann, Jeff Frank, Alexander K. Koch, Marieta Valente (2023), Second-chance offers and buyer reputation systems: theory and evidence on auctions with default, RAND Journal of Economics 54(3), 484–511. https://doi.org/10.1111/1756-2171.12448 ; 기관 공개 논문 https://pure.au.dk/portal/files/412746890/The_RAND_J_of_Economics_-_2023_-_Engelmann_-_Second_chance_offers_and_buyer_reputation_systems_theory_and_evidence_on.pdf .

두 입찰자 실험에서 학생 144명, 12세션, 참가자별 100번 경매, 처치당 48명. 기본 불이행 확률 25%에서 후반 50라운드는 10% 또는 60%; 별도의 불이행 0% 비교 처치. 확률은 당첨 시 외생적으로 불이행할 조건부 확률이지 시장 전체 거래의 불이행률이 아니다. 높은 불이행 위험에서 일반 입찰자의 입찰가 하락이 뚜렷하지만 낮은 위험의 차이는 뚜렷하지 않았다. 이론적 분석은 조건에 따라 불이행자로 알려지는 것이 유리할 수 있음을 보인다. 실험에서 자신의 불이행 확률을 전략적으로 선택하게 한 것은 아니므로 고의 실패의 실측 증가율을 이 논문으로 추정하지 않는다. 위 원문 §§3–5.

전이: NPC가 납품 불이행 후 다른 공급자로 넘기는 계약, 플레이어가 실패해야 얻는 특혜, 저평판 플레이어를 대상으로 하는 거래 가격, 경쟁자의 반응을 따로 검증한다. 전이 금지: 입찰가의 움직임을 그대로 공장 공급자 평판, 10~60%를 게임의 최적 실패율이나 벌금 계수로 대입. 이 경매는 구매자 불이행, TAKT는 주로 공급·납기 수행 실패라는 차이가 있다.

악용 점검의 제안식:

$$
\Delta V_{\mathrm{exploit}}(s)
=E[V_H\mid s,\pi_{\mathrm{deliberate\ failure}}]
 -E[V_H\mid s,\pi_{\mathrm{honest}}].
$$

V_H [CU]는 H일 후 순자산(부채와 미결제 계약 책임 포함) 및 사전 고정한 미래 기회 평가를 반영한 값. 동일 사전 상태와 외생 난수에서 고의 실패 전략이 우월한지 검사한다. 별도로 실제 성과(정시 납품/품질, 성장 해금 속도)도 보고하여 화폐 단일 지표로 악용을 숨기지 않는다. 같은 유동성·능력·시정 상태라면 실패했는지 자체보다 그 상태가 복구 계약/정산조건의 근거가 되도록 설계하는 후보를 비교한다. 모든 가능한 전략에 대해 ΔV≤0임을 이 작은 실험이 보장할 수는 없다. 직접 게임 악용률 not found.

## 3. (b,c) 제어·ML·통계에서 가져올 방법: 위험 제한을 독립된 평가 기준으로

### 3.1. 정상 정책과 복구 정책의 분리

Thananjeyan, Brijen; Balakrishna, Ashwin; Nair, Suraj; Luo, Michael; Srinivasan, Krishnan; Hwang, Minho; Gonzalez, Joseph E.; Ibarz, Julian; Finn, Chelsea; Goldberg, Ken (2021), Recovery RL: Safe Reinforcement Learning With Learned Recovery Zones, IEEE Robotics and Automation Letters 6(3), 4915–4922. https://doi.org/10.1109/LRA.2021.3070252 ; 전체 원문 https://arxiv.org/abs/2010.15920 .

논문은 오프라인 데이터에서 위험구역을 추정하고 성과 추구 정책과 복구 정책을 분리한다. 저자 비교 결과 6개 모의 환경과 실제 로봇 실험에서 다음 비교법 대비 위반-성공 절충 효율이 모의 환경 2–20배, 실제 3배라고 보고한다. 이는 해당 로봇 과제의 절충 평가이지 위험률의 보편적 배수 감소가 아니며 게임 기대 수익이나 회복시간 배수로 옮기지 않는다.

논문의 terminal 위반 가정에 대응하는 안전 비평가 Bellman 식(논문 IV.1을 재표기):

$$
Q^\pi_{\mathrm{risk}}(s,a)=c(s)+(1-c(s))\gamma_{\mathrm{risk}}E[Q^\pi_{\mathrm{risk}}(s',a')\mid s,a].
$$

c(s)∈{0,1}는 제약 위반 상태 지시변수; γ_risk∈[0,1]는 위험 할인계수; s'는 다음 상태, a'~π는 다음 행동. 단위는 무차원. 위반에서 에피소드를 종료시키는 정의가 중요하다. 반복 위반의 누적 합을 첫 위반 확률로 부르면 안 된다. 위험 할인계수는 게임 보상 할인과 독립적이다.

우리의 제안은 플레이어의 버튼을 자동으로 바꾸는 로봇 컨트롤러가 아니다. 엔진은 계약 제안·경제 파라미터를 설정할 때 위험 지도를 계산하고, 플레이어에게 현재 위험과 가능한 복구 행동을 공개한다. 생산/운송 안전 hard gate는 유지하고 게임의 οικονομ적 위험은 경험의 일부로 남긴다. 이때 위험 제한의 대상은 정상적인 실패 자체가 아니라 복구 경로의 구조적 소멸이다.

### 3.2. 유한 예측창과 꼬리 위험

Pfrommer, Samuel; Gautam, Tanmay; Zhou, Alec; Sojoudi, Somayeh (2022), Safe Reinforcement Learning with Chance-constrained Model Predictive Control, L4DC, PMLR 168, 291–303. https://proceedings.mlr.press/v168/pfrommer22a.html . 선형 연속행동 및 확률제약 MPC 안전 가이드에 대한 이론과 선형화 쿼드로터 모의실험. 본 게임은 이산·불연속 계약 집합이고 외생 충격과 모델오차가 있으므로 이 논문의 보장 조건을 충족한다고 할 수 없다.

Qiyuan Zhang, Shu Leng, Xiaoteng Ma, Qihan Liu, Xueqian Wang, Bin Liang, Yu Liu, Jun Yang (2025 정식 권호), CVaR-Constrained Policy Optimization for Safe Reinforcement Learning, IEEE Transactions on Neural Networks and Learning Systems 36(1), 830–841. https://doi.org/10.1109/TNNLS.2023.3331304 ; https://pubmed.ncbi.nlm.nih.gov/38393836/ . 기대값 제약의 한계에 대응하여 누적 제약비용의 상위 꼬리 CVaR를 제약하는 알고리즘을 제안하고 제어 과제에서 시험했다. 열람 가능한 초록에 근거한다. 실제 게임 위험 수치 및 논문의 세부 과제별 계수 not found.

본 프로젝트에 옮길 수 있는 계산 방식(제안):

$$
\max_\phi E[J_\phi] \quad \mathrm{s.t.}\quad
P_\phi(T_{\rm trap}\le H,\ T_{\rm trap}<T_R)\le\alpha,\qquad
\operatorname{CVaR}_{\beta}(Z_\phi)\le B.
$$

φ는 게임 정책/설계 레버 벡터(분할·정산·재검증 조건); J는 사전 정의한 설계 효용(예: 회복과 정상 계약 복귀의 조합, 무차원); α는 허용 구조적 잠김 확률 [0,1]; H [일]은 관측창; T_R 및 T_trap [일]은 회복·구조적 잠김 첫 도달시각. Z [CU]는 회복 기간 동안 발생한 최대 유동성 부족량, B [CU]는 꼬리 위험 예산; β∈(0,1)는 꼬리 분위수. α와 β 및 B를 실측 산업값으로 주장하지 않는다.

$$
Z=\max_{0\le t\le H}(K_{t}^{\min}-C_t-L_t)_+,\quad
\operatorname{CVaR}_\beta(Z)=\min_{\eta\in\mathbb{R}}\left[\eta+
\frac{E[(Z-\eta)_+]}{1-\beta}\right].
$$

K_t^{min}는 물리·평판·법적 적격성 조건을 통과하는 제안 가운데 필요한 최소 착수현금 [CU]; 그런 제안 자체가 없는 경우는 별도 원인 상태로 집계하며 K_min에 임의의 큰 숫자를 넣고 현금 위험으로 오인하지 않는다. η [CU]는 보조 임계값, (u)_+=max(u,0). CVaR는 상위 꼬리 평균에 해당하는 최적화 표현이며 단위 CU. β=0.9를 예시로 쓰면 상위 10% 꼬리를 의미하되 최적 β는 not found. 근거: 위 CVaR-CPO 연구의 위험제약 접근, 아래 표준 참고 Rockafellar & Uryasev(2000), Optimization of Conditional Value-at-Risk, Journal of Risk 2(3), 21–41, https://doi.org/10.21314/JOR.2000.038 . 고전 문헌은 최근 연구의 수학적 기초로만 포함했다.

왜 별도 두 지표가 필요한가: 평균 현금 이익이 높더라도 일부 경로에 큰 부족분이 집중될 수 있고, 반대로 모든 계약을 닫으면 현금 부족을 거의 만들지 않더라도 플레이할 수 없다. 이는 정의에서 나오는 반례다. 위험 제약은 수익/진행/도전감과 별도로 검증한다. α를 0으로 만들기 위해 모든 위험 계약을 삭제하는 후보는 목적에 어긋난다.

### 3.3. 통계적 위험 보정 — Conformal Risk Control(2024)

Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster (2024), Conformal Risk Control, ICLR. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; 원문 https://arxiv.org/html/2208.02814 .

교환가능한 손실 함수 L_i(λ)와 λ에 대해 비증가하는 유계 손실의 조건 하에서, 저자들이 제안한 위험 보정식(논문 식 4)은

$$
\widehat R_n(\lambda)=\frac1n\sum_{i=1}^{n}L_i(\lambda),\quad
\widehat\lambda=\inf\left\{\lambda:\frac{n\widehat R_n(\lambda)+B_L}{n+1}\le\alpha\right\}.
$$

여기서 n은 독립 단위 또는 교환가능한 보정 사례 수 [건], B_L은 손실의 상계 [손실 단위], λ는 조절 강도, α는 목표 기대손실 상한, L_i는 사례 i의 손실. 정리의 조건(단조성, 교환가능성, 최대 보호 수준의 가능성 등)을 충족하면 새 사례의 기대손실을 제한하는 보장이다. 이는 각 맵/플레이어에 대한 조건부 확률 상한이나 모든 개별 경로의 안전 보장이 아니다. 비단조 위험에는 기본 알고리즘 보장을 그대로 적용할 수 없음을 논문이 명시한다.

우리 적용 예: λ를 복구 제안의 보수적 위험 표시 집합을 확대하는 값으로 놓고, 실제 잠김을 위험으로 표시하지 못한 경우를 L_i=1, 아니면 0으로 정의해 B_L=1로 둔다. 위험 표시가 집합 포함관계에 따라 커지면 false negative 지시변수의 비증가성을 확보할 수 있다. 이 경우에도 분모는 전체 보정 에피소드이며 실제 잠김 에피소드만 분모로 삼는 조건부 false-negative rate와 다르다. 같은 정책으로 생성한 고정 검증 로그를 사용해야 한다. λ를 벌금률·분할률·조기 정산일로 직접 두면 행동과 계약 수요가 바뀌고 위험이 단조가 아닐 수 있다. 따라서 우리 게임에 기본 CRC 정리를 무조건 적용하지 않는다. §6에서 결합안의 회복시간이 단일안보다 길어지는 것이 그 가능성을 보여주는 합성 예시다.

맵 편집, 유저 숙련, 시장 공급 변화는 교환가능성을 위협한다. 동일 플레이어의 여러 틱을 n으로 세지 않는다. 훈련·보정·최종 평가 맵을 분리하고 맵별 실패 모드에서 보정 결과를 별도 보고한다. 게임에서 CRC로 검증된 실제 위험 표시 오차 또는 α의 최적값 not found.

### 3.4. 최근 벤치마크 관행: 성과와 비용을 동시에 비교

Jiaming Ji 등(2023), Safety Gymnasium: A Unified Safe Reinforcement Learning Benchmark, NeurIPS 36 Datasets and Benchmarks. https://papers.nips.cc/paper/2023/hash/3c557a3d6a48cc99444f85e924c66753-Abstract-Datasets_and_Benchmarks.html . 안전 제약 과제 환경과 알고리즘 비교 라이브러리를 제공한다.

Zuxin Liu, Zijian Guo, Haohong Lin, Yihang Yao, Jiacheng Zhu, Zhepeng Cen, Hanjiang Hu, Wenhao Yu, Tingnan Zhang, Jie Tan, Ding Zhao (2024), Datasets and Benchmarks for Offline Safe Reinforcement Learning, Data-centric Machine Learning Research 1(12), 1–29. https://data.mlr.press/volumes/01 ; https://arxiv.org/abs/2306.09303 ; https://www.offline-saferl.org/ . 38개 안전 RL 과제의 다양한 궤적 생성·비교와 환경별 보상 및 비용 척도를 제공한다. 이는 사람 플레이테스트가 아니라 제어 에이전트 데이터이다.

전이할 부분은 벤치마크 구조다. 각 맵 m에서 baseline과 후보의 목표 성과 J 및 잠김 비용 Q를 동시에 기록한다. Q_norm=Q/Q_target(단, Q_target>0)는 목표 위험 예산 대비 비율, 무차원; Q는 예를 들어 H일 동안 구조적 잠김 지시변수의 에피소드 평균이다. Q_target을 0으로 정하면 정규화가 불가능하므로 절대 사건수와 확률을 쓴다. 목표 예산은 맵에서 실제로 합의할 플레이 설계값이다. 맵별 normalization을 임의로 바꿔 전멸률이 낮아진 것처럼 표현하지 않는다. DSRL 프로젝트의 비용 정규화 설명: https://www.offline-saferl.org/ ; https://github.com/liuzuxin/DSRL .

## 4. (c) 보고된 수치와 적용 금지선

아래는 관찰 수치, 실험 설정, 제도 기간, 모형 결과를 서로 구분한 표이다. 수치마다 분모/조건을 명시했다. 서로 다른 분모와 목적의 숫자를 통합 평균하지 않는다.

| 출처와 기간 | 확인된 수치 및 분모/단위 | 전이 여부 |
|---|---|---|
| Balboni 등, 2022 QJE | 약 6,000가구, 11년 패널 | 동일 플레이어/기업의 상태 경로라는 관점만 전이; 자산 문턱의 금액은 전이 금지. https://doi.org/10.1093/qje/qjab045 |
| Kawaguchi 등, 2021 | 생존 전망 +19%p(자격 불연속의 추정 효과); 추가 매출 변화 −10%p | 실제 폐업 확률·게임 회복 확률 아님. https://doi.org/10.1016/j.jjie.2021.101138 |
| JPMorganChase Institute, 2025 | 중위 소기업 현금 완충 약 2주(유입 중단/평균 지출 기준, 기존 연구 인용) | 현금 소진일이라는 단위만 전이; 게임 임계치 not found. https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/small-businesses-in-times-of-distress |
| EU Payment Observatory 2025, 2024 관측 | B2B, G2B 평균 지급기간 각각 60일 초과(공급자 응답) | 실제 계약의 지급 시점 측정 필요성만 전이; 보편 평균/게임 지급일 아님. https://www.ceps.eu/ceps-publications/eu-payment-observatory-annual-report-2025/ |
| Engelmann 등, 2023 | 144명, 각 100경매, 48명/처치(2인 설계); 당첨 조건부 불이행 0%, 10%, 25%, 60% | 전략 반응의 조건부 성질; 공급 계약 불이행률로 전이 금지. https://doi.org/10.1111/1756-2171.12448 |
| 영국 Debarment 지침, 2026 갱신 | 보통 최대 5년의 배제 기간(관련 사유/인지 시점의 제도 조건) | 시정조치 고려 구조만 전이; 기간은 관할 공공조달 조건이며 게임 기본값 아님. https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-debarment-html |
| Thananjeyan 등, 2021 | 로봇 모의 환경에서 성과-위반 절충 효율 2–20배, 실제 로봇 실험 3배(저자 비교법 기준) | 알고리즘 구조만 전이; 게임 회복 시간/잠김 개선 배수 아님. https://doi.org/10.1109/LRA.2021.3070252 |
| Liu 등, 2024 | 38개 안전 RL 과제 | 복수 과제·비용/성과 측정 방식만 전이. https://arxiv.org/abs/2306.09303 |
| 최적 게임 벌금률, 평판 변화, 정상 복귀까지 필요한 성공 횟수, 조기 정산 수수료, 분할률, 회복시간과 허용 전멸률 | **not found** | 전부 플레이 설계값으로 실험; 산업 계수 등록 금지. 직접 검증 부족은 기존 조사도 확인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md |

## 5. (d) 공개 검증자료: 궤적과 이용 조건

직접 검증의 요건: 동일 실패 전 상태 또는 무작위 매칭된 실패 충격, 실제 사람의 선택 시각과 결과, 현금·채권·채무·NPC별 평판, 전체 계약 제안과 적격성, 이후 재시도/포기/회복을 동시에 기록해야 한다. 해당 조건을 전부 만족하는 공장·물류 경영 게임 공개 원자료는 **not found**. 아래는 새로 확인한 이웃 분야 자료다. 기존 조사에서 이미 제시된 게임 경험 자료를 이 목록에 중복시키지 않는다.

| 자료/원문 | 공개 내용 및 접근/사용 조건 | 우리 연구에서 가능한 검증과 한계 |
|---|---|---|
| Białecki, Andrzej; Jakubowska, Natalia; Dobrowolski, Paweł; Białecki, Piotr; Krupiński, Leszek; Szczap, Andrzej; Białecki, Robert; Gajewski, Jan (2023), SC2EGSet, Scientific Data 10, 600. https://doi.org/10.1038/s41597-023-02510-7 ; https://zenodo.org/records/8003469 | 스타크래프트 II 실제 대회 리플레이와 가공 상태 데이터, 2016–2022. 초록은 55 리플레이팩, 17,930파일을 보고; 본문에는 처리 결과의 다른 집계 수(17,895)가 있어 분석 시 버전·필터와 실제 파일 목록을 우선 확인할 것. 가공 v1.0.2 CC BY 4.0, 이전 v1.0.0은 CC BY-NC 4.0으로 표시. https://zenodo.org/records/6629349 ; 원 리플레이는 Blizzard EULA 및 해당 AI/ML 라이선스 조건. https://zenodo.org/records/5575797 | 인간의 자원 손실 뒤 자원·생산 회복 궤적 추출 가능성, 이벤트/시간 로그 파서의 검증. 대회 숙련 편향, 게임 버전 차이, 불완전/중단 리플레이, 적수의 전략이라는 교란. 같은 실패를 무작위 배정한 처치 비교 아님; NPC 계약 평판·청구 지급 로그 및 매칭된 실패 not found. |
| Liu 등, 2024 DSRL. https://arxiv.org/abs/2306.09303 ; https://github.com/liuzuxin/DSRL ; https://www.offline-saferl.org/ | 안전/위험을 달리하는 에이전트 상태-행동 궤적, 보상/비용, 환경 래퍼. 저장소 README에서 데이터 CC BY 4.0, 코드 Apache-2.0 명시 | 최초 위반 검출, 비용과 보상 분리, 여러 위험 수준/난이도의 데이터 구조 비교. 인간 플레이·현금·NPC 거래 및 동일 실패 이후 처치 데이터 아님. |
| Engelmann 등, 2023 반복 경매 실험. https://doi.org/10.1111/1756-2171.12448 ; https://pure.au.dk/portal/files/412746890/The_RAND_J_of_Economics_-_2023_-_Engelmann_-_Second_chance_offers_and_buyer_reputation_systems_theory_and_evidence_on.pdf | 공개 논문 텍스트, 처치·매칭·회귀 결과와 실험 방법. 피험자 라운드별 원자료를 이번 검색에서 직접 내려받을 수 있는 URL 및 데이터 라이선스: not found | 실패확률과 경쟁자 반응을 분리하는 실험 프로토콜 참조. 외생 불이행, 현금/평판 회복과 무관; 개별 궤적 재현은 자료 확보 전 불가. |
| Balboni 등, 2022 QJE. https://hdl.handle.net/1721.1/144447 ; https://www.nber.org/papers/w29340 | 저자 원고 안내 및 작업논문/데이터 부록 안내. MIT 원고 CC BY-NC-SA 조건 안내와 데이터 라이선스는 서로 다르므로 분리. 개별 가구 패널 전체의 이용 권한·재배포 조건은 이번 검색에서 not found | 자산 문턱·경로 의존 연구 방법 참고. 사람의 실제 생활자료는 게임 실패 에피소드가 아님; 게임 내 유동성 계수 직접 보정 금지. |
| EU Payment Observatory 2025 보고서/팩트시트 및 자료 목록. https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en | 공개 집계 보고서 및 자료 설명. 모든 거래의 개별 연결 궤적·동일 실패 후 매칭 자료와 일괄 라이선스는 not found | 지급 지연 시나리오를 구상하고 산업 모드의 수치 출처를 구별. 동일 기업의 인과적 생존/회복 및 NPC 평판을 재현할 수 없음. |

공개 데이터는 다음 순서로 사용한다. 먼저 리플레이 파서 또는 DSRL 예제에서 시간순 정렬, 종료 원인, 비용·보상 분리, 복구 구간 계산을 테스트한다. 두 번째로 실제 경영 게임 로그와 동일 스키마의 이벤트 추출기를 만들고 재현성을 확인한다. 세 번째로 무작위 플레이테스트에서 인과효과를 추정한다. 앞의 두 자료에 적용할 수 있다고 해서 마지막 직접 검증에 성공했다는 뜻은 아니다. 원자료 실제 다운로드·모델 학습·재분석은 이번 조사에서 하지 않았다.

## 6. (e) 재현 비교 — 벌금 고정, 지급일과 계약 규모만 조절

### 6.1. 비교 질문과 지표

기존 G102 일반조사의 주된 모형은 벌금 즉시 징수 상한 및 복구 계약 존재를 바꿨다. 이번에는 동일한 최초 실패, 실손실과 벌금을 유지한 뒤 **기존 복구 계약의 금융·규모 구조만 변경**한다. 가설은 두 가지: (i) 작은 계약 단위는 자본 문턱을 낮추지만 마진을 낮춰 회복 지연을 초래할 수 있다; (ii) 지급 시점 단축은 지급 대기 동안의 잠김을 줄일 수 있지만 지속 손실·낮은 성공확률 자체는 해결하지 못한다. 참조: 영국 Lots 지침 https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-lots-html ; EU 관측소 https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en .

지표의 수학적 정의(본 연구):

$$
T_R=\inf\{t\ge0:s_t\in\mathcal R\},\qquad
T_0=\inf\{t\ge0:|O_t^{elig}|=0\},
$$
$$
T_A=\inf\{t\ge0:s_t\in\mathcal A\},\qquad
\bar T_H=E[\min(T_R,H)].
$$

R은 목표 현금, 정상 접근, 채무/기타 의무와 수행능력이 회복한 집합; A는 계약 이외의 허용 행동까지 고려하여 미래 회복 경로가 영구히 사라진 집합. T는 실패 직후부터의 경과 [시뮬레이션 일], 실제 플레이 경과 [분]는 별도. 도달하지 않으면 ∞. 제한 평균 미회복시간 Tbar_H는 H에서 잘린 회복 시간의 평균이며 미회복/잠김/포기 경로를 임의로 제외하지 않는다. 모형에서 A가 확실한 흡수 집합이면 T_A≥T_0. 실제 제품에서 A의 판정은 해석기와 사전 등록된 행동 범위 및 시나리오에 의존한다; 단순히 몇 날 계약이 없다는 이유로 영구적 흡수 상태로 분류하지 않는다.

$$
\widehat p_{zero}=\frac{\sum_i1\{T_{0,i}<\min(T_{R,i},H)\}}{N},\quad
\widehat p_{trap}=\frac{\sum_i1\{T_{A,i}<\min(T_{R,i},H)\}}{N},\quad
\widehat p_R=\frac{\sum_i1\{T_{R,i}\le H\}}{N}.
$$

분모 N=실패 후 비교에 배정된 전체 에피소드 수, 회복한 사람 수가 아님. 관측창 H의 마지막 결정 기회는 H 직전까지이며 H에서의 정산·회복 체크는 포함한다. N과 실제 관측 기간, 재시작·이탈·누락도 별도 보고한다. p_zero는 잠깐 비어도 포함하므로 p_trap과 다르다. 본문과 코드의 계산 정의는 여기에 맞춘다.

### 6.2. 모형 입력 (모든 숫자는 합성; 외부 계수 not found)

한 단계=1 시뮬레이션 일, H=12일, 각 일 최대 계약 1건 수행. 계약 보상은 성공했을 때만 일정 일수 후 입금. 실패 시 그날의 비용은 잃고 평판 연속 성공 수가 0으로 돌아감. 모든 팔 동일한 최초 벌금, 실손실 및 평판 강등; 추가 실패의 비용은 각 계약의 선지출에 포함하며 추가 벌금을 별도 부과하지 않는다. 물리적 생산과 실패 심각도는 단순화했다.

| 입력 | 개발 D | 개발 E | 별도 가혹 사례 X |
|---|---:|---:|---:|
| 최초 실패 전 목표 현금 C0 [CU] | 55 | 65 | 55 |
| 최초 실손실 [CU] | 10 | 10 | 12 |
| 최초 추가 벌금 [CU] | 20 | 20 | 20 |
| 실패 직후 현금 [CU] | 25 | 35 | 23 |
| 정상 정산 지연 [일] | 2 | 2 | 3 |
| 계약별 성공확률 [성공/수락 계약] | .85 | .85 | .65 |
| 고정비 [CU/일] | 2 | 2 | 4 |

공통: 정상 계약은 2회 연속 성공 증거 및 현금 24 CU 필요, 성공 지급 42 CU. 복구/검증 계약은 평판 조건이 없고 기본 선지출 20 CU, 성공 지급 32 CU. 소액 lot은 선지출 8 CU, 성공 지급 13 CU. 선지출은 성공·실패 모두 즉시 지불한다. 지급을 받기 전에는 현금으로 사용할 수 없다. 성공한 날 증거가 즉시 기록되지만 지급은 별도 지연된다. 정상 우선의 동일한 단순 행동 정책(현금이 부족하면 가능한 복구 계약, 둘 다 안 되면 기다림). 정상·복구 계약은 항시 공급되며 외부 대출/매각 및 신규 수입원 없음. 회복은 결정일의 정산 직후 현금 C0 이상 및 연속 성공 2회 충족; 별도 채무 없음. 그날 고정비는 회복 판정 뒤에 부과한다. 따라서 더 엄격한 현금 조건(고정비 지불 후 정상 계약 착수)과 지속 회복은 제품 검증에서 별도 확인해야 한다.

| 비교 팔 | 복구 계약 선지출·성공 보상 [CU] | 복구 정산 지연 | 변화 |
|---|---|---|---|
| B0 base (가상 기준) | 20, 32 | 정상 지연과 동일 | 없음 |
| B1 fast | 20, 32 | 1일 | 지급 시점만 앞당김 |
| B2 split | 8, 13 | 정상 지연과 동일 | 작은 lot만 |
| B3 both | 8, 13 | 1일 | 결합 |

정상 계약 조건·최초 벌금·실손실·성공확률·일 고정비는 같은 사례 내 모든 팔에 동일. 분할은 비용과 지급액을 함께 낮추며 정확히 동일한 단위마진을 보장하지 않는다(기본 성공 시 순마진 12 CU, 분할 5 CU, 실패 시 각각 −20 및 −8 CU; 공통 고정비 제외). 따라서 분할효과는 계약 규모와 마진을 함께 바꾼 효과로 해석한다. 별도 순수 규모 효과를 확인하려면 보상 비율과 비용을 고정한 추가 팔을 만들 것. 조기 정산은 수수료·NPC 예산 비용이 0이라는 모형 가정이고, 이 가정은 실제 거래에 옮기지 않는다.

### 6.3. 실행한 합성 결과

각 시점 성공·실패 가지를 전부 조건부 확률로 열거해 계산했다(독립 성공확률 가정; 외생 공통 난수로도 재현 가능). 아래 확률은 모든 가상 경로 확률 질량에 대한 비율, 소수점 반올림. 영구 잠김은 아직 받을 확정 채권도 없고 어떤 계약도 착수 불가인 상태. 대기 중에는 고정비가 계속 나가며 음수 현금을 허용하는 것은 고정비 미지급 잔액을 즉시 순현금에 반영하는 단순화다. 실제 게임의 채무 규칙과는 별도.

| 사례/팔 | 12일 내 회복 % | 회복 전 계약 전멸 경험 % | 회복 전 영구 잠김 % | 제한 평균 미회복시간 [일] |
|---|---:|---:|---:|---:|
| D B0 | 61.4125 | 100.0000 | 38.5875 | 8.315250 |
| D B1 | 61.4125 | 100.0000 | 38.5875 | 7.087000 |
| D B2 | 24.7077 | 46.4716 | 19.3205 | 11.606251 |
| D B3 | 64.3455 | 99.2643 | 25.6035 | 8.816828 |
| E B0 | 48.7508 | 100.0000 | 33.2892 | 10.450528 |
| E B1 | 70.6688 | 34.5023 | 25.3623 | 8.410511 |
| E B2 | 49.8546 | 23.4170 | 9.5928 | 10.268567 |
| E B3 | 59.0377 | 39.8510 | 12.0903 | 9.869076 |
| X B0 | 0 | 100.0000 | 100.0000 | 12.000000 |
| X B1 | 0 | 100.0000 | 100.0000 | 12.000000 |
| X B2 | 0 | 100.0000 | 100.0000 | 12.000000 |
| X B3 | 0 | 98.1152 | 93.2130 | 12.000000 |

출처: 본문 §6.2 입력과 아래 실행 코드. 외부 실증 데이터가 아니며 신뢰구간은 표본오차로부터 나온 것이 아니다. D의 작은 계약만으로는 마진 부족 때문에 회복률이 크게 떨어지는 대신 영구 잠김이 감소한다. D의 결합은 B0 대비 영구 잠김 감소, 회복률 증가를 보이지만 평균 회복 시간은 오히려 길다. E에서는 B1이 더 빠르고 B2가 영구 잠김을 더 낮춘다. 두 조치가 단조적·가산적으로 항상 개선을 일으키지 않는다는 합성 반례다. X는 0% 회복이라는 명백한 미달 사례로, 복구 계약을 단순히 작게 하고 결제 속도를 높이는 것만으로는 충분하지 않다. X는 개발과 다른 입력을 가진 별도 스트레스 사례이지만 외부 연구자가 사전 봉인한 실제 held-out는 아니다. 독립 held-out 인체/플레이 데이터 not found.

### 6.4. 재현 코드

Python 3 표준 라이브러리만 사용. 본 채팅에서 실행한 코드. 출력 순서: 회복 확률, 회복 전 한 번 이상 계약 전멸 확률, 구조적 잠김 확률, 제한 평균 미회복 일수. 계약 선택 규칙과 상태 업데이트 순서를 포함한다.

```python
from functools import lru_cache

def run(case, arm, H=12):
    c0, loss, fee, lag, p, overhead = case
    k, rw = (8,13) if arm in ('split','both') else (20,32)
    d = 1 if arm in ('fast','both') else lag

    @lru_cache(None)
    def go(t, c, r, pipe, seen):
        # Receive previously earned invoices at start of day.
        c += pipe[0]
        pipe = pipe[1:] + (0,)
        # Recovery is checked before today's overhead.
        if c >= c0 and r == 2:
            return (1., float(seen), 0., float(t))
        if t == H:
            return (0., float(seen), 0., float(H))
        c -= overhead
        normal = r == 2 and c >= 24
        probation = c >= k
        if not (normal or probation):
            if not any(pipe):
                return (0., 1., 1., float(H))
            # Temporary lack of feasible contracts, but a receipt remains.
            return go(t+1,c,r,pipe,True)

        cost,pay,delay = (24,42,lag) if normal else (k,rw,d)
        q = list(pipe)
        q[delay-1] += pay
        # Both success and failure pay the input cost.
        a = go(t+1,c-cost,min(2,r+1),tuple(q),seen)
        b = go(t+1,c-cost,0,pipe,seen)
        return tuple(p*x+(1-p)*y for x,y in zip(a,b))

    return go(0,c0-loss-fee,0,(0,)*lag,False)

cases = {
    'D': (55,10,20,2,.85,2),
    'E': (65,10,20,2,.85,2),
    'X': (55,12,20,3,.65,4),
}
for key,case in cases.items():
    for arm in ('base','fast','split','both'):
        print(key,arm,[round(x,6) for x in run(case,arm)])
```

확률 열거는 t 증가로 종료하는 DAG이며 메모이제이션은 동일 상태의 후속 계산을 재사용한다. 실제 시뮬레이션과의 비교에서는 외생 시드별로 공통 U_t를 고정하여 성공 조건 U_t<p를 쓰되, 정책에 따라 계약이 달라지는 경우에는 계약/충격 ID 기준으로 난수 스트림을 분리한다. 실제 NPC 경쟁, 현금 대출, 계약별 p, 정산 불이행, 고장 반복, 소액 계약 수요 부족, 결합 고장, 실패한 뒤 고의로 구제를 반복하는 행동은 이 코드에서 빠졌다. 결과는 그런 조건으로 일반화하지 않는다.

### 6.5. 제품의 진짜 held-out, 플레이테스트와 통계 판정

기존 원문의 기준판/CRN 설계를 유지하되 이번에는 정산·규모·평판 복귀 메커니즘을 변경하는 실험을 추가한다. 비교 기준의 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md . 행동·시장 반응을 식별하기 위해 계약의 기회 구조와 참가자 노출 조건을 고정하는 방법의 참조: https://doi.org/10.1111/1756-2171.12448 ; 자산 문턱의 인과 식별 참고 https://doi.org/10.1093/qje/qjab045 .

1. 기준판 봉인: 맵/자산·계약·평판·선수금 및 정산 스케줄, 실패 직전 상태 hash, 실제 정책 코드 및 가용 정보 I_t를 봉인한다. baseline은 현행 제품에서 추출한 규칙이어야 한다. §6.2의 B0는 가상의 기준이며 현재 TAKT 기본값이라는 뜻은 아니다.
2. 모든 팔에서 실제 실손실과 평가된 페널티 총액, 물리적 실패, 계약 수요의 외생 원본을 유지한다. B0/B1/B2/B3에 추가하여 NPC별 복귀 조건 상태형/기존 점수형 비교, 수수료 포함 조기 정산, 지급불이행, 대기 선택 및 대출 가능 여부를 별도 실험한다. 여러 기제를 동시에 바꾸지 않고 제거 팔을 둔다.
3. 모델 개발 맵과 calibration 맵 및 최종 검증 맵 전체를 분리한다. 실제 별도 검증 맵은 튜닝 전에 소유자가 지정하고 해시를 고정한다. 새 산업, 계약 크기, 결제 지연, NPC 수·네트워크, 고정비 및 연쇄 고장 종류가 다른 맵을 포함한다. 시드만 새롭고 동일 맵이면 맵 일반화 검증이 아니다. 위 X는 이 절차의 외부 검증을 대체하지 않는다.
4. 시뮬레이터 정책은 수익 우선, 단순 정상 우선, 위험 예산, 숙련 플레이어의 기록된 정책, 자금/계약 정보 일부를 놓치는 초보 정책, 고의 실패 정책을 별도 적용한다. 위험 정책이 복구 선택을 만들더라도 사람이 찾을 수 있는지는 별도의 질문이다.
5. 인간 플레이테스트는 공통 훈련 후 동일 실패 직전/처리 전에 무작위 배정한다. 반복 실패의 자연스러운 선택을 관찰하되 팔별 UI 정보 노출을 기록한다. 실패 후 동일 시나리오를 동일인이 재플레이하면 학습과 기억이 생길 수 있으므로 첫 에피소드를 1차 분석으로 사용하고, 교차설계는 별도 탐색 실험으로 둔다. 참여자의 이해도 및 정보 이용, 실제 시간·포기·재시작·전략 변경을 기록한다. 로그와 설문이 모두 필요하며 회복률의 증가가 도전감 감소의 대용 지표가 될 수 없다.
6. 시뮬레이션의 H는 해당 계약군의 지급 주기 및 성장 단계에 맞춰 사전 지정한다. 실제 플레이 분의 관측창도 별도 지정한다. H 이후 늦은 지급과 지연된 잠김을 별도 추적하고 조기 지원 종료 스트레스도 검사한다. 최적 창 길이 not found.
7. 로그 스키마 최소 항목: map_version, policy_version, snapshot_hash, seed, participant_id, episode_id, failure_id, sim_tick, wall_minutes, real_loss_CU, assessed_penalty_CU, paid_penalty_CU, cash_CU, payable_schedule, receivable_schedule, credit_limit, invoice_id, invoice_status, due_tick, actual_payment_tick, npc_id, related_contract_group, reputation_state, corrective_evidence, offer_id, lot_quantity/unit, upfront_requirement_CU, q_K_CU, eligible_physical, eligible_legal, eligible_financial, eligible_reputation, eligible_positive_margin, visible, decision, zero_offer_reason, waiting_for_payment, reset, quit, recovered, terminal_trap. 실제 개인정보는 익명 식별자로 처리한다.

비교 통계(제안): 시드 i의 동일 실패 쌍에 대해 D_i=Y_{i,Bk}−Y_{i,B0}; Y는 Tbar_H를 구성하는 각 경로의 제한 시간 [일] 또는 전멸 지시변수 0/1. Δ=ΣD_i/N [일 또는 확률 차이]와 쌍 단위 재표집 신뢰구간, 이항 불일치 쌍 수를 보고한다. 인간의 사람 간 무작위 배정은 팔별 전체 배정 N을 사용하고 맵/참여자 군집, 이탈 및 비관측 시간을 고려한다. 실제 게임 이탈은 회복의 경쟁 사건으로 분석하고 단순히 회복자의 평균만 발표하지 않는다. 기존 원문에서 인용한 대응 실험 및 경쟁위험 분석 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/G102/webgpt.md .

위험이 유지되는지 확인하는 추가 지표: 첫 실패에서 발생한 실손실/벌금 합 CU, 실패하지 않은 짝 대비 순자산·정상 계약 접근의 손실, 복구와 정상 계약의 실현 마진, 반복 구제 계약의 비중, 고의 실패 전략의 ΔV_exploit, 정상 플레이에서의 도전감·자율성·재시도 행동. 각 성과 지표는 원 분모와 누락 수를 병기한다. 실패의 실제 비용을 없애고 회복을 빠르게 하는 안은 본 연구의 목표가 아니다.

판정 계약 예시(연구자가 제안한 가상 조건, 산업/게임 표준 not found): Bk가 held-out에서 p_trap 절대 차이를 개선하고 p_zero의 일시적 정체 시간도 악화시키지 않으며, 제한 평균 미회복시간의 허용 악화 한계 δ_T [일] 이내에 있어야 한다. 절대 위험 상한 α, 회복시간 비열등성 δ_T, 도전감 마진은 소유자와 플레이어 대상 시험 전에 고정한다. 예컨대 α=0.05는 검토 후보일 뿐 실제 검증값은 아니다. 저자 판단: X B3의 0% 회복과 약 93% 잠김은 어떠한 완화된 실용적 복구 가설에도 중요한 반례이며 일괄 채택 보류 사유다. 설계 전반의 효과 보장은 실제 로그 없이는 not found.

무효화 조건:
- 조기 정산/분할 정책이 비교군보다 영구 잠김을 줄이지 못하거나, 회복시간을 사전 허용한 δ_T보다 늘림. 단순 평균 개선뿐 아니라 저자본·저숙련·희소계약 층에서 검사.
- 일시적 대기나 H 이후의 잠김으로 전멸을 밀어내기만 함.
- 작은 계약이 고정비·최소 공정배치·물류 동시성 때문에 실제 음의 마진이거나 수행 불가능함.
- 조기 지급이 NPC의 현금 부족·공급망 실패를 늘리거나 이중 지급을 일으킴.
- 시정 증거 없이 정상 계약을 얻거나 고의 실패 전략이 정상 수행보다 유리해짐. 경매의 전략 반응 근거 https://doi.org/10.1111/1756-2171.12448 .
- 위험 표시의 통계 보정이 맵 변경 후 실패하거나, λ에 대해 단조가 아님에도 CRC 보장을 주장함. https://arxiv.org/html/2208.02814 .
- 플레이어가 위험을 이해하거나 복구 선택을 발견하지 못함, 또는 반복 구조 때문에 도전·성장 의미가 사라짐. 인간 행동의 직접 검증 not found.
- 안전·품질·법적 hard gate의 완화, 비용 이중계상/누락으로만 개선됨. 이런 경우 본 연구의 적용 범위를 벗어남.

## 7. 2021–2026 흐름 정리와 적용 우선순위

| 기간 | 새로 확인한 이웃 분야 진전 | 이번 질문에 추가되는 변경 |
|---|---|---|
| 2021 | 일본 기업의 일시 지원 연구; Recovery RL의 복구 정책 분리 | 생존 전망과 실제 생존 구별, 정상/복구 평가 분리. https://doi.org/10.1016/j.jjie.2021.101138 ; https://doi.org/10.1109/LRA.2021.3070252 |
| 2022 | 자산 문턱 실증과 확률제약 MPC | 자본 문턱의 존재 자체를 실험, 유동성 경로에 확률 제약. https://doi.org/10.1093/qje/qjab045 ; https://proceedings.mlr.press/v168/pfrommer22a.html |
| 2023 | 영국 지급기간 실증, 경매 재제안 실험, SC2EGSet·Safety Gymnasium | 정산 시점 및 전략적 악용, 궤적과 독립 비용 지표. https://doi.org/10.1016/j.pursup.2023.100850 ; https://doi.org/10.1111/1756-2171.12448 ; https://doi.org/10.1038/s41597-023-02510-7 ; https://papers.nips.cc/paper/2023/hash/3c557a3d6a48cc99444f85e924c66753-Abstract-Datasets_and_Benchmarks.html |
| 2024 | DSRL의 데이터 및 비용-보상 벤치마크, conformal risk control | 여러 시나리오에 같은 로그 구조 적용, 위험 누락 보정의 조건 명시. https://arxiv.org/abs/2306.09303 ; https://arxiv.org/html/2208.02814 |
| 2025 | EU 결제 관측 연차보고서, CVaR-CPO 정식 권호, 소기업 위기 연구 | 평균 외 지급지연·꼬리 위험·지원 종료 이후를 검사. https://www.ceps.eu/ceps-publications/eu-payment-observatory-annual-report-2025/ ; https://doi.org/10.1109/TNNLS.2023.3331304 ; https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/small-businesses-in-times-of-distress |
| 2026 | 영국 조달 참가조건·분할·배제 지침 갱신, EU 지급 교육 보고서 | 관련성·비례성·재검증 증거와 지급 정보의 설명 가능성. 실제 인간 게임 효과는 not found. https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-conditions-of-participation-html ; https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-lots-html ; https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-debarment-html ; https://single-market-economy.ec.europa.eu/smes/challenges-and-resilience/late-payment/eu-payment-observatory/observatory-analysis_en |

구현 우선순위(제안): (1) 계약별 최대 누적 현금 소요량과 지급 스케줄 로그; (2) 잠김 원인을 현금·평판·물리·계약 공급·법적 제한·대금 대기로 분리; (3) 분할 및 조기 정산을 서로 독립된 레버로 추가; (4) NPC별 시정 증거 기반 참가조건을 시험; (5) 위험 비평가와 꼬리 위험 검증 및 악용 스트레스. 처음부터 학습 기반 복잡한 RL을 도입할 필요는 없으며 축약 상태열과 정확 열거, 이후 충분한 로그가 확보되면 오프라인 위험 모델을 평가하는 방향을 권고한다. 이는 연구자가 정한 구현 순서이지 사용자 승인이나 실제 엔진 구조의 확인이 아니다.

라이브러리의 값 분류:
- domain-calibrated: 물리 비용, 실제 공정 최소 배치, 연료·임금 등. 원문·관측단위·지역·시점 및 실측 검증 필요.
- contractual: 실제 계약에 근거한 청구·지급조건, 손해배상 및 적격성. 관할/계약군과 조항을 명시.
- play-design: 추가 벌금, 게임 계약 규모, 조기 정산 가격·속도, 평판 복귀 횟수, α와 시간 마진. 직접 플레이 실험 근거 필요.
- synthetic-test: §6의 가상 모든 숫자와 코드. 실제 계수 아님.
- unverified: 이웃 분야에서만 확인된 기제를 게임에 옮긴 상태. 직접 검증 not found.

제약과 미확인: 이번 작업은 일반 웹 검색이며, 일부 원문은 접근 차단되어 초록/검색 발췌 또는 저자 보관본 텍스트를 사용했다. 일부 데이터의 실제 파일 및 재배포 조건은 미확인. 직접 게임 데이터, 실제 코드/기본값, 독립 봉인 held-out, 게임 최적 페널티·정산·평판 계수는 not found. §6은 실행했지만 생산·품질·물류·다중 NPC·동시 계약이 축약되었고 성공확률 동일, 공급 항상 존재, 무수수료 빠른 정산, 한 번의 추가 벌금, 일 단위 처리, 정상 우선 행동을 연구자가 선택했다. 회복 판정도 그날 고정비 전 시점을 사용했다. 가혹 사례에서 실패한 후보를 채택 근거로 제시하지 않는다. 위 외부 논문들에서 공장·물류 게임의 정책 조합 자체가 검증됐다는 주장은 하지 않는다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 ↔ 출처

| ID | 무엇을 바꿀 것인가 | 근거/출처 URL |
|---|---|---|
| G102-A01 | 현금 부족을 능력 부족과 구별하고, 자본 문턱/기회 계단을 동일 실패 상태에서 실험 | 경제 실증(특정 환경) https://doi.org/10.1093/qje/qjab045 |
| G102-A02 | 벌금 총액을 유지한 팔에서도 지급 시점, 미수채권, 최대 누적 지출을 별도 계측 | 지급 실증·기관 보고 https://doi.org/10.1016/j.pursup.2023.100850 ; https://www.ceps.eu/ceps-publications/eu-payment-observatory-annual-report-2025/ |
| G102-A03 | 지원 종료 이후 지연된 잠김까지 추적; 기대 생존과 실제 회복 구별 | https://doi.org/10.1016/j.jjie.2021.101138 ; https://www.jpmorganchase.com/institute/all-topics/business-growth-and-entrepreneurship/small-businesses-in-times-of-distress |
| G102-A04 | 실제 분할 가능한 계약만 작게 제공하고 계약 규모에 비례한 참가조건으로 변경 시험 | 조달 사례 https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-lots-html ; https://www.legislation.gov.uk/ukpga/2023/54/section/22 |
| G102-A05 | NPC별 시정 증거·검증 수행에 따른 단계적 복귀, 안전·법적 배제 유지 | https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-debarment-html |
| G102-A06 | 실패할수록 유리해지는 경로, 경쟁자/NPC의 전략적 반응을 별도 악용 시험 | 이론 및 반복 경매 실험 https://doi.org/10.1111/1756-2171.12448 |
| G102-A07 | 정상 보상 추구와 잠김 위험 경계를 분리; 플레이어의 선택권 유지 | 제어 연구 https://doi.org/10.1109/LRA.2021.3070252 ; https://proceedings.mlr.press/v168/pfrommer22a.html |
| G102-A08 | 기대 이익 외 잠김 확률과 유동성 부족의 꼬리 CVaR를 별도 보고 | https://doi.org/10.1109/TNNLS.2023.3331304 ; https://doi.org/10.21314/JOR.2000.038 |
| G102-A09 | 위험 표시의 통계적 보정은 단조·교환가능성 조건부터 확인; 새 맵에서 재검증 | https://arxiv.org/html/2208.02814 |
| G102-A10 | 공개 데이터로 로그 파서·위험 계측을 검증하되 동일 실패 인간 궤적은 새로 수집 | https://doi.org/10.1038/s41597-023-02510-7 ; https://zenodo.org/records/8003469 ; https://github.com/liuzuxin/DSRL ; https://arxiv.org/abs/2306.09303 |
| G102-A11 | 정산·분할의 단일 팔과 결합 팔, 별도 가혹 맵을 비교하고 회복시간·전멸·영구 잠김을 구별. X 반례 때문에 채택 보류 | 본 보고서 §6 입력·실행 코드(합성); 실제 독립 held-out not found. 연구 설계 근거 https://doi.org/10.1111/1756-2171.12448 ; https://www.offline-saferl.org/ |
