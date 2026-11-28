---
id: X054-webgpt-critic
question_id: X054
domain: environment-energy
source: webgpt-critic
title: 시간별 전력 탄소계수의 선택
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #31 — 전기료 절감과 탄소 배출 감소를 같은 효과로 오인하지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X054 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X054 비판 연구보고서 — 비용 절감 스케줄의 탄소 절감 주장을 어디까지 믿을 수 있는가

- 조사일: 2026-11-29
- 대상: 제조 공장의 생산 순서·시각 및 공용 유틸리티 운전 변경에 따른 구매전력 비용과 배출량의 판정.
- 선행 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X054/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob 2f76b452d1bb1b6bd1be0d390b5456e54a0b32e7). 총론의 Fleschutz(2021), Gagnon·Cole(2022), Sukprasert 등 e-Energy(2024), 국내 제조 EMS 연구(2026)의 결과는 반복 집계하지 않는다. 이번에는 별도 문헌의 반례, 모델 검증 실패, 실시간 계수의 한계, 유연성 부족 및 공유 자원 포화를 중심으로 검토한다.
- 근거 등급: **확립** = 정의·회계 규칙·수학적 도출; **관행** = 실제 데이터 제공 또는 방법 사용; **조건부** = 특정 데이터·모형·조건에서 얻은 결과; **논쟁** = 인과 추정과 모델 선택에 의존; **제안** = TAKT용 반증 실험 설계; **not found** = 이번 조사에서 확보하지 못한 증거. 부정 결과의 존재는 해당 기술이 항상 실패한다는 증거가 아니다.
- 가정: 단일 공장의 동일 제품 믹스, 양품 수량, 납기, 공정 환경 서비스 및 초기·종료 상태를 비교한다. 실제 TAKT 시설의 위치, 계약 요금, 공용 유틸리티 부하, 전력 계량 시계열과 계수 예보 아카이브는 미제공이다. 제조업 전체 배출이 아니라 구매전력의 운영 영향이 주제이며 직접 연료·공정가스·구매열·냉매·설비 내재배출은 별도 장부로 유지한다. Scope 2의 경계 근거: https://ghgprotocol.org/scope-2-guidance .

## 1. 반대 심사 결론

**비용 최적화가 탄소 최적화라는 보편 주장은 기각한다. 그러나 한계배출계수를 넣으면 자동으로 문제가 해결된다는 주장도 기각한다.**

신규 근거의 핵심은 다음 네 가지다.

1. 한계계수 산출법 자체가 다르다. Elenes 등(2022)은 통제된 급전모형을 기준으로 비교했을 때 시간별 수요 회귀형 한계계수도 정확도가 낮은 경우를 확인했다. 따라서 'marginal'이라는 이름과 높은 시간 해상도만으로 정확성을 판정할 수 없다. https://doi.org/10.1021/acs.est.2c02344
2. 계통 운영자가 제시한 marginal rate조차 실제 발전기 실시간 배출 계측이나 미래 급전 보장이 아니다. PJM은 발전기의 연평균 배출률을 이용하고, 기동·출력 수준의 차이나 수입 전력원의 일부 정보를 반영하지 못한다고 명시한다. https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf
3. 가격차를 이용한 저장 운전은 배출 증가를 유발할 수 있다. 반대로 잉여 재생에너지의 출력제한을 줄이는 경우에는 동일한 저장 기술이라도 배출 감소가 가능하다. https://doi.org/10.1021/es505027p ; https://doi.org/10.1016/j.apenergy.2020.116199
4. 탄소 목적 스케줄 자체도 예측 순위 오류, 이동 가능한 시간 부족 및 동시 부하 집중 때문에 절감하지 못하거나 오히려 증가할 수 있다. https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf ; https://doi.org/10.1145/3627703.3650079 ; https://doi.org/10.1109/TC.2026.3667610

**권고 판정(제안):** 계수 선택을 일괄 확정하지 말고 목적에 맞는 계수와 방법별 불확실성을 기록한다. 탄소 개선을 주장하려면 동결된 동일 부하에 대한 교차 채점, 사후정보 차단, 독립 기간 및 시설 서비스 동등성 검사를 통과하도록 한다. 조건에 따라 방향이 바뀌는 경우에는 조건부 판정을 반환한다. 현실 계통의 반사실 배출량을 직접 재현한 것처럼 표시하지 않는다.

## 2. 새로운 반례 문헌과 검증 수준

아래의 수치는 각 논문의 모의 결과 또는 계수 분석이다. 서로 다른 연구의 분모를 합쳐 평균하거나 현재 모든 지역의 추천값으로 바꾸지 않는다. 특히 실제 발전·가격·부하 기록이 연구 입력에 사용되었다는 것과, 해당 개입의 실제 인과적 배출 효과를 관측했다는 것은 다르다.

| 문헌(저자·연도·학술지) | 무엇이 실패했는가 / 반증 결과 | 검증 수준과 전이 제한 | 출처 URL |
|---|---|---|---|
| Alejandro G. N. Elenes, Eric Williams, Eric Hittinger, Naga Srujana Goteti (2022), Environmental Science & Technology 56(20), 14701–14712 | 평균계수뿐 아니라 시간별 수요기반 한계계수도 부하 이동 효과를 잘 근사하지 못하는 경우. 증분형·열발전 기반 한계계수가 여러 시험에서 상대적으로 나았으며 일부 연평균화 방법은 세밀한 해상도와 비슷한 결과 | 경제급전 모델의 반사실을 기준으로 비교한 방법 검증; 실제 계통의 정답을 직접 측정한 것이 아님. 공개 초록·부록 안내 확인 | https://doi.org/10.1021/acs.est.2c02344 |
| Sam Koebrich, Joel Cofield, Gavin McCormick, Ishan Saraswat, Nat Steinsultz, Pierre Christian (2025), Renewable and Sustainable Energy Reviews 215, 115508 | 7개 한계계수 모델에 관측 가능한 성질을 검사하는 평가법 적용. 모의 기반 모델은 검사 위반이 더 많았고 모든 검사를 통과한 것은 WattTime 하나였다고 보고 | 직접 관측한 MEF 정답이 아니라 대리 검증. 저자 소속에 WattTime이 포함된 선행 공개 원고도 확인되므로 이해관계 및 검사 선택의 영향을 배제할 수 없음. 최종 본문의 독립 재현은 not found | https://doi.org/10.1016/j.rser.2025.115508 ; https://veraci-t.org/wp-content/uploads/2023/08/VERACI-T-paper-marginalemissionsfactorsaccuracy-WattTime-202308.pdf |
| Fritz Braeuer, Rafael Finck, Russell McKenna (2020), Journal of Cleaner Production 266, 121588 | 독일 2017년 전력 자료에 서로 다른 4개 동적 배출계수 방법을 적용. 독일 중소기업 50곳의 저장장치 모의 최적화에서 신호별 사이클 수 및 추정 절감량이 크게 달라짐 | 실측 부하·전력 자료와 모델·회귀 추정의 조합. 서로 다른 목적 신호를 최적화한 결과이지 하나의 실제 정답에 대한 실측 검증이 아님. 공개 승인 원고 표 2–3 | https://doi.org/10.1016/j.jclepro.2020.121588 ; https://backend.orbit.dtu.dk/ws/files/244695656/WorkingPaperSeries_Nr44_Braeuer_2020.pdf |
| Eric S. Hittinger, Inês M. L. Azevedo (2015), Environmental Science & Technology 49(5), 3203–3210 | 미국 eGRID 20개 하위지역에서 가격 차익 저장 운전의 추가 CO₂가 방전 공급 에너지당 104–407 kg/MWh로 추정됨 | 경제운전 모형, 당시 전력가격·계수 및 운전·효율 가정에 종속. 공장 자체의 Scope 2 강도나 최신 배터리 일반값 아님 | https://doi.org/10.1021/es505027p ; https://pubmed.ncbi.nlm.nih.gov/25629631/ |
| Andrew J. Pimm, Jan Palczewski, Edward R. Barbour, Tim T. Cockerill (2021), Applied Energy 282, 116199 | 영국 2019년: 풍력 출력제한이 거의 없는 지역에서 풍력 균형용 저장 운전은 배출 증가 경향. 출력제한될 재생전력으로 충전하고 화석전력 사용이 높은 지역의 피크를 줄이면 감소 가능. 연구의 지역·운전모드 극단값 간 차이는 방전 kWh당 741 gCO₂ | 전력 흐름 모형과 회귀 기반 지역 MEF. 특정 지역·운전 방법의 조건부 결과; 전기 저장과 공장 냉열 저장은 물리적으로 동일하지 않음 | https://doi.org/10.1016/j.apenergy.2020.116199 ; https://eprints.whiterose.ac.uk/id/eprint/167882/ |
| Louise Bardwell, Lachlan Blackhall, Marnie Shaw (2023), Energy Policy 173, 113409 | 호주 NEM의 2013–2021년 분석에서 야간에 높은 MEF, 피크 수요 시간에 낮은 MEF가 나타났으며 평균 30분 현물가격 일중 형상과 한계계수의 반대 상관을 보고 | 입찰과 한계발전원 기반 추정; 호주 당시 발전 믹스·시장조건의 결과. 각 공장의 계약 요금과 동일하지 않음 | https://doi.org/10.1016/j.enpol.2022.113409 ; https://www.sciencedirect.com/science/article/pii/S0301421522006280 |
| Amy Li, Sihang Liu, Yi Ding (2024), HotCarbon '24 (ACM), 7쪽 | 세 계통 지역의 6개월 시간 이동 모의에서 예보의 날짜 간 순위 오류 10.6–16.8%, 잘못 이동했을 때 배출 증가 4.3–6.6%를 보고. 실제 운영이 아닌 생산 데이터센터 전력 추적 기반 사례 | 논문이 명시한 개념검증. 평균 탄소집약도 시계열의 예측 오류이며 실제 계통의 SRMER 인과 검증이 아님 | https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf |
| Thanathorn Sukprasert, Abel Souza, Noman Bashir, David Irwin, Prashant Shenoy (2024), EuroSys '24, ACM | 123개 지역의 탄소집약도 기반 분석. 168시간 작업은 24시간 여유에서 중단 가능하더라도 전 세계 평균 기준 약 3% 절감에 그침. 단순 정책이 복잡한 정책의 잠재량 상당 부분을 달성 | 완전정보 등 유리한 가정을 포함한 계산 작업 분석. e-Energy 총론 논문과 다른 논문. 제조 공정에는 중단·재가동 제약을 별도 적용해야 함 | https://doi.org/10.1145/3627703.3650079 ; https://lass.cs.umass.edu/papers/pdf/eurosys24-shiftinglimitations.pdf |
| Walid A. Hanafy, Thanathorn Sukprasert, Abel Souza, David Irwin, Prashant Shenoy (2026), IEEE Transactions on Computers | 탄소 목적 시간 이동의 동시 집중으로 일부 실험에서 원래 피크 대비 최대 5배 피크 자원수요 발생. 높은 이용률에서 일부 스케일링 정책은 배출 증가 가능 | 클라우드 작업 및 용량 모의. 공장 전력 피크가 5배 된다는 증거가 아니라 공통 신호가 공동자원을 포화시키는 반례 | https://doi.org/10.1109/TC.2026.3667610 ; https://lass.cs.umass.edu/papers/pdf/toc26-untangling.pdf |
| Pau Fisco-Compte, Marc Juanpera, Bruno Domenech, Rafael Pastor, Matteo Ranaboldo, Eduard Bullich-Massagué (2025), Applied Energy 384, 125403 | 유럽 제조 사례의 공유 작업자·자원, 순서 의존 셋업을 고려하여 TOU와 RTP 및 배출권 정책을 비교. 비용·탄소·소비를 서로 별도 평가 | 제조업에 직접 관련되지만 공개 초록·저자 저장소 메타데이터만 확보. 이번 조사에서 PDF 다운로드가 제한되어 개별 요금별 부호·수치 및 데이터 재현은 not found | https://doi.org/10.1016/j.apenergy.2025.125403 ; https://zenodo.org/records/14778562 |

**증거의 구별:** 이 표에는 모델 간 불일치, 검증 실패 및 효과가 거의 없는 결과가 있다. 특정 논문이 철회되었거나 독립적인 반복 실험에서 동일한 제조 현장 효과가 재현되지 않았다는 뜻은 아니다. 같은 공장과 같은 전력망의 통제 개입을 독립 연구팀이 반복하여 부호를 반증한 정식 replication failure: **not found**. 그러므로 '논문 재현 실패'라는 제목으로 모델 간 불일치를 과장하지 않는다. Elenes 및 Koebrich 논문이 설명하는 직접 관측의 제약이 이 구별을 특히 중요하게 만든다. https://doi.org/10.1021/acs.est.2c02344 ; https://doi.org/10.1016/j.rser.2025.115508

## 3. 계수 이름보다 중요한 것: 질문의 종류와 오용

### 3.1 귀속 회계와 실제 증분 효과는 다르다

[확립] WRI/WBCSD, GHG Protocol Scope 2 Guidance(2015)의 위치기반 평균은 소비에 귀속할 배출의 회계 규칙이다. 기존 지침 §6.9–6.10은 회피배출의 별도 보고와 위치기반 평균을 사용한 계산을 구분한다. 한계계수를 곱한 회피량을 Scope 2 인벤토리에서 자동 차감하지 않는다. 2025–2026 공개 의견수렴은 개정 절차이며 확정 기준과 구별한다. 출처: https://ghgprotocol.org/scope-2-guidance ; https://ghgprotocol.org/sites/default/files/2023-03/Scope%202%20Guidance.pdf

| 지표 | 질문과 분모 | 위험한 오용 | 방지 조건 및 출처 |
|---|---|---|---|
| 연간 위치기반 AEF | 해당 지역 연간 발전 또는 규정에 맞춘 공급전력 kWh당 배출 | 연간 계수에 시간별 가격을 섞어 저가 시간대가 저탄소라고 설명 | 시간변동을 만들지 않는다. https://www.epa.gov/egrid/summary-data |
| 시간별 AEF | 시간별 발전 또는 소비 할당 kWh당 평균 배출 | 수력·원전·태양광 비중이 큰 시간에는 추가 소비 역시 무배출이라고 주장 | 한계 발전·흐름을 별도로 검증. https://doi.org/10.1021/acs.est.2c02344 |
| 단기 한계 SRMEF | 기존 자산을 고정한 상태의 수전 에너지 미소 변화 kWh당 계통 배출 변화 | 공개 운영자 계수를 측정된 인과효과 혹은 내일의 예보로 오인 | 기준 급전 및 조정량·지역·발행시각 검사. https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf |
| 장기 한계 LRMEF | 지속 부하 변화로 자산 투자·퇴출·운영까지 달라지는 추가 에너지 kWh당 배출 변화 | 모델의 미래 한 시간 값으로 당장 기계를 켤 시각 결정 | 개입 지속성, 부하 형상, 미래 시나리오의 적합성 확인. https://research-hub.nlr.gov/en/publications/cambium-2024-scenario-descriptions-and-documentation/ |
| 시장기반 Scope 2 | 적격 계약·전력 속성의 에너지 kWh에 할당 | 계약의 0 배출률이 실제 계통의 추가 부하도 0임을 증명한다고 주장 | 회계와 증분 효과를 분리. https://ghgprotocol.org/scope-2-guidance ; https://dataminer2.pjm.com/feed/hourly_marginal_emissions/definition |

[확립/정의] 각 시간 h의 수전 에너지 E_h [kWh], 전력 P_h [kW], 구간 길이 Δt_h [h], 지역 평균 a_h 및 한계 m_h [kgCO₂/kWh 또는 일관된 kgCO₂e/kWh]로 정의한다. B는 기준, S는 후보, ΔE_h=E_h^S−E_h^B, 결과 차이는 모두 후보−기준(음수 개선)이다.

$$
E_h=\int_{I_h}P_{import}(t)\,dt,\qquad
A(S)=\sum_h E_h^Sa_h,\qquad
\bar a_E(S)=\frac{\sum_h E_h^Sa_h}{\sum_h E_h^S}
$$

P_import는 비음수 수전전력이고 역송은 별도 기록한다. 분모는 공장 수전 에너지이며 0이면 가중 평균은 미정. 귀속 차이는

$$
\Delta A=\sum_h\Delta E_ha_h .
$$

단기 계통 배출 변화의 일차 근사는

$$
\widehat{\Delta M}_{SR}=\sum_h\Delta E_hm_h^{SR},\qquad
Avoided_{SR}=-\widehat{\Delta M}_{SR}.
$$

분모가 순증 전력 0인 시간 이동에서는 전체 변화량을 순증 kWh로 나누면 안 된다. 순수 이동이라면 이동량은 $x=\sum_h\max(\Delta E_h,0)=-\sum_h\min(\Delta E_h,0)$ [kWh]. 회피량/x는 kg/kWh shifted이다. CO₂와 CO₂e, 발전단·수전단 및 연소·전과정 범위를 서로 맞춘다. 정의의 출처 및 유한차분 근사의 배경: https://ghgprotocol.org/scope-2-guidance ; https://doi.org/10.1021/acs.est.2c02344 ; https://doi.org/10.1016/j.isci.2022.103915

장기 모델은 동일한 기초 수요 벡터 L와 정책에 따른 부하 변화 벡터 δ에 대해 투자·운영을 각각 최적화한 M*(L+δ)−M*(L)을 비교한다. 시간별 LRMER 내적은 이 값의 선형 근사이지 직접 비교한 결과 자체가 아니다. 지속성 없는 일회 이동의 기본 점수에는 SRMEF를 쓰고 장기계수 결과는 별도 시나리오 민감도로 둔다. '단기/장기'는 단순한 일수의 임계치가 아니라 자산 변화 허용 여부다. https://doi.org/10.1016/j.isci.2022.103915 ; https://docs.nlr.gov/docs/fy24osti/88507.pdf

### 3.2 왜 시간 해상도를 높여도 오차가 줄지 않을 수 있는가

[조건부] Braeuer 등(2020) 승인 원고 Table 2의 독일 2017년 연간 시간별 시계열 통계. 숫자는 **원문 kgCO₂/MWh**이며 1,000으로 나누면 kgCO₂/kWh. 최솟값·최댓값은 연구의 시간별 계수에서 얻은 극단값, 평균 및 표준편차는 해당 연간 시계열 통계다. 발전·잔여수요에 대한 방법별 분모가 다르므로 모두 공장 수전 기준의 정확한 SRMEF라고 부르지 않는다.

| 방법 | 최솟값 | 최댓값 | 평균 | 표준편차 | 변동계수(원문) |
|---|---:|---:|---:|---:|---:|
| AEF(평균) | 486.5 | 915.6 | 707.5 | 76.1 | 0.1 |
| MSR(계통 응답) | −679.1 | 1190.3 | 268.1 | 304.1 | 1.1 |
| MPM(한계 발전 믹스) | 114.2 | 390.1 | 224.1 | 90.4 | 0.4 |
| MPP(모형의 한계 발전소) | 0.0 | 1189.8 | 840.2 | 267.0 | 0.3 |

출처: https://backend.orbit.dtu.dk/ws/files/244695656/WorkingPaperSeries_Nr44_Braeuer_2020.pdf ; https://doi.org/10.1016/j.jclepro.2020.121588

변동계수 CV=σ/μ(무차원), μ와 σ의 단위가 동일하고 평균이 양수이고 0에 가깝지 않을 때 해석한다. 같은 독일 자료에서 가장 변동성이 높은 MSR 신호로 generic storage를 최적화하면 50개 기업의 평균 추정 CO₂ 절감은 86.25 t, 평균계수 기반은 6.81 t로 약 12.7배 차이가 난다(비율은 원문 표 값으로 계산). 이 절감량은 동일 시계열을 같은 계수로 검증한 결과가 아니라 각 신호를 최적화한 결과다. 회귀형 MPM의 범위가 좁은 것도 연구 저자는 근사상의 제약으로 지적한다. 급전 기동·정지 및 열병합 제약에 관한 추가 자료가 필요하다는 결론도 있다. 따라서 최대 절감률을 보여주는 신호를 골라 채택하는 것은 선택 편향이 된다. 출처: 동일 원고 §§4–6, Tables 2–3.

[논쟁] 수요 차분 회귀의 단순화된 식을 $\Delta M_t=\beta\Delta L_t+\gamma^\top\Delta Z_t+u_t$로 두면, $\beta$ [kg/kWh]는 부하 변화당 배출 변화의 추정 기울기이다. Z에는 날씨·재생 출력·수입·설비 가용성 등 사전에 정의한 통제변수를 둘 수 있다. 통제되지 않은 동시 변화가 u에 남으면, 단일 설명변수의 경우 도출되는 편향 항은

$$
\operatorname{plim}\widehat\beta=\beta+
\frac{\operatorname{Cov}(\Delta L,u)}{\operatorname{Var}(\Delta L)}
$$

이다(중심화, 선형 모형, 유한 분산, Var>0 가정). 이는 통계적 관계에서 도출한 식이지 특정 논문이 동일 수식을 검증했다는 뜻이 아니다. 잔여부하가 줄지만 발전기의 이전 시간 램프 때문에 배출이 늘면 회귀 및 차분형 신호가 부호를 뒤집을 수 있다. Braeuer 등의 MSR 해석과 Elenes 등의 급전모형 비교가 그 위험을 보여준다. https://doi.org/10.1016/j.jclepro.2020.121588 ; https://doi.org/10.1021/acs.est.2c02344

**부정·극단값 자동 보정 금지(제안):** 음수 MEF가 모두 오류인 것도, 모두 실제 저감 기회인 것도 아니다. PJM의 설명은 송전 혼잡에서 여러 발전기의 출력이 서로 반대 방향으로 조정되면 순증 1단위에 비해 각 발전기의 변화량이 훨씬 커질 수 있고 극단값이 생길 수 있음을 보여준다. 반면 Braeuer의 음수 MSR은 시간 사이의 램프 및 차분 가정에 의존한다. 음수 값을 일괄 0으로 치환하거나 저탄소 보너스로 지급하기 전에 데이터 출처·혼잡·수입·회귀 표본을 확인한다. https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf ; https://doi.org/10.1016/j.jclepro.2020.121588

## 4. 공개 운영자 신호의 함정과 작은 변화 가정

### 4.1 PJM의 구체적인 경고

[관행] PJM의 공개 marginal emissions primer 및 Data Miner 2 정의를 확인했다. 다음은 서로 다른 실패 원인이다.

- 발전기 배출률은 공개된 연평균 값이다. 해당 순간의 기동 배출 또는 실제 출력점별 증분 연료소비를 모두 계측한 값이 아니다.
- 시장의 LMP와 한계 발전기는 실시간 5분 급전에 따라 변한다. 앞 구간의 한계 발전기를 다음 구간 예측으로 간주할 수 없다.
- 수입전력의 발전원 상세가 없어서 primer에서는 해당 수입을 0 배출률로 취급한다고 설명한다. 이 0을 전체 계통의 무배출 측정값으로 해석하면 안 된다.
- PJM은 노드별 시간 평균 marginal rate의 정보 목적 사용을 명시하며 청정·녹색 전력 속성 주장에 의존하지 말 것을 요구한다.

원문: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf ; https://dataminer2.pjm.com/feed/hourly_marginal_emissions/definition ; https://www.pjm.com/markets-and-operations/m/emissions

이는 운영자 신호가 항상 나쁘다는 주장이 아니다. 계수 생성에 사용된 상태·시간·분모·데이터 처리 방식을 밝혀야 한다는 근거다. 시간별 조회 가능성, 실제 결정 시점의 미래 예보 가용성, 독립 인과 평가 가능성은 세 개의 다른 속성이다.

### 4.2 같은 계수를 모든 후보에게 동결하는 평가의 한계

[확립: 수학 / 제안: 스트레스 시험] 계통 전체의 배출 함수 $M(\mathbf L)$에서 유한한 부하 변화 $\boldsymbol\delta$의 정확한 증분량은

$$
\Delta M_{\mathrm{true}}=M(\mathbf L+\boldsymbol\delta)-M(\mathbf L)
=\int_0^1\nabla M(\mathbf L+s\boldsymbol\delta)^\top\boldsymbol\delta\,ds
$$

이다(해당 경로에서 충분한 미분 가능성 가정; 기동 등 불연속 모델은 직접 유한차분). $\mathbf L$과 $\boldsymbol\delta$는 시간별 지역별 kWh 벡터, M은 kgCO₂, ∇M은 kgCO₂/kWh. 고정계수는 이 경로의 시작점 기울기만 사용하는 근사다. 최적화가 많은 부하를 한 구간으로 이동시켜 새로운 한계 발전원을 동원하거나 저장·송전 상태를 바꾸면 고정 신호의 오차가 커질 수 있다. 근거: PJM primer; https://doi.org/10.1021/acs.est.2c02344

합성 반례(연구자 정의, 실측 아님): 기준 시간에서 100 kWh를 줄이면 m=0.4 kg/kWh, 새 시간은 처음 30 kWh만 0.1 kg/kWh, 그 이후는 0.9 kg/kWh를 가정한다.

- 고정 시작 기울기: 100(0.1−0.4)=−30 kg.
- 구간별 재급전 근사: 30×0.1+70×0.9−100×0.4=+26 kg.

같은 이동에서 부호가 역전한다. 위 임계량과 계수는 단위 테스트를 위해 만든 숫자로 실제 전력망이나 공장에 적용할 수 없다. 발전기가 한계에서 교체될 수 있다는 출처: https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf

[제안] 단일 일정의 고정계수 점수는 동일 부하 비교를 위한 1차 심사로 유지하되, 규모를 점차 늘리고 그때마다 재급전 모델의 증분량과 비교한다. 한 공장이라도 대규모 부하이거나 다른 사용자와 공통 시간대에 이동하면 이 심사가 필요하다. 허용 가능한 부하 MW 또는 계통 대비 비율의 보편 임계값: **not found**.

## 5. 비용과 탄소가 함께 줄어드는 조건과 반대 조건

[확립: 도출] x kWh를 시각 i에서 j로 이동하고 같은 양품 수량과 전력량을 보존하는 두 시간 모형에서

$$
\Delta C=x(p_j-p_i),\qquad
\Delta M=x(m_j-m_i).
$$

p는 실제 적용되는 종량요금(원/kWh 또는 지정 통화/kWh); m은 선택한 목적의 배출계수(kg/kWh). x>0. 가격만 낮아지면 ΔC<0이지만 m_j>m_i이면 ΔM>0. 반대로 가격과 적절한 한계계수의 순위가 같은 방향이면 두 지표가 함께 개선된다. 모든 시간의 계수가 같다면 순수 이동의 탄소 개선은 0이다. 이는 관찰 결과가 아니라 수학적 관계이며, 호주 자료가 가격과 한계 신호의 순위 불일치가 현실적인 조건임을 뒷받침한다. https://doi.org/10.1016/j.enpol.2022.113409

### 5.1 저장·예열·공조 손실: '같은 서비스'는 '같은 kWh'가 아니다

[확립: 도출] 저장 후 전달되는 유효 전기 에너지를 x [kWh], 왕복효율을 η(0<η≤1)라 하면, 충전 에너지는 x/η. 충전 시각 c와 원래 사용·방전 시각 d의 두 구간에서 다른 보조부하가 없고 처음과 마지막 저장 상태가 같다면

$$
\Delta C=x(p_c/\eta-p_d),\qquad
\Delta M=x(m_c/\eta-m_d).
$$

m_c,m_d≥0일 때 탄소 감소 조건은 $m_c<\eta m_d$. 비용 감소 조건은 $p_c<\eta p_d$. 효율 100%에서도 충전 시각의 MEF가 높으면 증가한다. 출력제한될 재생전력의 실제 단기 MEF가 0에 가깝고 대체되는 화석 전력의 MEF가 양수라면 반대 결론(감소)이 가능하다. 그 상태가 정말 존재하는지는 별도 확인한다. Hittinger·Azevedo(2015)와 Pimm 등(2021)은 저장 운전 조건별 반대 결과를 제공한다. https://doi.org/10.1021/es505027p ; https://doi.org/10.1016/j.apenergy.2020.116199

냉열 저장·공장 예열·압축공기 저장에는 전달 서비스량이 kWh_th, 표준상태 공기 부피 또는 압력·유량으로 다를 수 있으므로 위 전기 저장 효율을 그대로 이식하지 않는다. 대신 냉동기·팬·펌프·히터 및 회복에 쓰이는 추가 수전량을 합친 후 같은 서비스를 비교한다. 구체적 공장별 효율·손실 범위: **not found**. 도입할 계측 구조의 근거: https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html ; https://doi.org/10.1016/j.apenergy.2020.116199

### 5.2 복잡한 생산 일정에서는 추가 제약을 숨기지 않는다

[제안] TAKT의 공용설비 소비를 다음과 같이 모델링하고 계측으로 검증한다.

$$
P_{facility}(t)=\sum_i P_{tool,i}(t)+
\sum_j P_{util,j}\big(D_j(t),U_j(t),W(t),z_j(t)\big)+P_{other}(t).
$$

- $D_j=\sum_i d_{ij}$: j 유틸리티에 대한 공정별 동시 요청 총량(서비스별 단위, 예: kW_th, kg/s).
- U_j: 실제 전달 서비스(압력 Pa, 공급·환수 온도 K, 유량 kg/s, 구역 습도 %RH 등 각각의 단위). W: 외기 등 외생 조건. z_j: 설비 모드·저장량·열상태.
- P는 수전 경계에서 합산할 전력 kW. 장비가 소비한 전력에 이미 포함된 보조동력을 이중 계산하지 않는다.
- 냉열 전달은 예를 들어 $\dot Q=\dot m c_p(T_{return}-T_{supply})$ [kW_th], $\dot m$ [kg/s], $c_p$ [kJ/(kg K)]. 시스템 COP는 기간의 전달 냉열 kWh_th/냉동기+펌프+냉각탑의 전력량 kWh_el. 분모가 0이면 미정.

국소 측정과 시설 인입 실측을 대조한다. 공용 유틸리티 전력은 각 장비의 고정 배부량 합이 아니라 실제 공동운전 응답에서 얻는다. 도입 근거: https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html ; https://www.seai.ie/sites/default/files/plan-your-energy-journey/for-your-business/lien/Utilities-Energy-Performance-Indicators.pdf

| 누락된 모델 | 거짓 개선이 생기는 방식 | 추가 계측 및 실패 판정(제안) |
|---|---|---|
| 공조·청정도 유지 | 공정 일시정지 때 공조 전력도 0이라고 간주 | 팬·냉난방·제습 전력과 구역 서비스 실측; 공정 중단 시나리오별 잔류 전력 |
| 동시 운전 공용설비 포화 | 모든 장비를 싼/저탄소 구간에 몰아 부하가 선형 합산된다고 가정 | 유량·차압·공급 온습도·냉동기 모드·인입 피크를 동시에 기록 |
| 순서와 셋업 | 이동에 따른 재가열·퍼지·재작업 무시 | 재가동 에너지·소모·양품률·처리시간을 별도 이벤트 기록 |
| 종료 경계 | 남은 재공·압력·열·냉열 상태의 회복 에너지를 기간 밖으로 넘김 | 종료 상태 동등화 또는 공통 회복 구간까지 연장 |
| 청구 경계 | 종량 요금만 감소하고 최대수요요금이 증가 | 실제 청구 구간의 시설 피크와 계약 조건 기록 |

이 표는 프로젝트 검증 제안이다. 공정별 실측 수치가 발견된 것이 아니다. 생산 일정의 공유 자원과 순서 의존 셋업을 포함하는 실제 제조 연구는 https://doi.org/10.1016/j.apenergy.2025.125403 ; 공통 신호에 의한 집중의 계산 작업 반례는 https://doi.org/10.1109/TC.2026.3667610 .

요금의 단순한 기간 모형(제안):

$$
C(S)=\sum_h p_h E_h^S+b\max_{w\in W} \overline{P_w^S}+C_{fixed}+\cdots .
$$

b [원/kW]는 실제 계약에 있는 최대수요 요율, $\overline P_w$ [kW]는 청구용 집계창 w 평균전력, W는 계약이 정하는 집계창 집합이다. 최대수요요금이 없는 요금에서는 해당 항을 0으로 두되 계약을 확인한다. 월 전체 중 기존 다른 날의 피크를 포함해야 하므로 짧은 평가창 최대값만으로 실제 청구 차이를 확정하지 않는다. 데이터센터에서 종량과 피크요금을 함께 평가한 근거: https://lass.cs.umass.edu/papers/pdf/toc26-untangling.pdf ; 대상 공장 계약의 요율 및 시간창: **not found**.

## 6. 예보와 시간대: 미래를 이미 알고 있었던 평가의 실패

### 6.1 예보 오차의 실제 반례

Li·Liu·Ding(2024), HotCarbon '24, Table 2–3 및 Figure 7은 날짜 간 순위 오류와 그 결과를 분리했다. 논문의 Google 생산 전력 추적을 이용한 모의 사례이며, 원문에서 groundtruth라고 부른 시계열은 해당 연구의 참조 탄소집약도 값이지 계통의 인과적 한계배출 실측값이 아니다.

| 지역(원문 ID) | 잘못된 날짜 순위가 나타난 날의 비율 | 해당 잘못된 이동에서의 배출 증가(원문 보고) |
|---|---:|---:|
| CISO | 16.8% | 4.3% |
| ERCO | 10.6% | 6.6% |
| ISNE | 13.4% | 4.6% |

출처: https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf (Table 2, §4.2). 첫 열 비율의 분모는 연구에서 비교한 날짜들이고, 마지막 열은 잘못 이동한 경우의 배출 증가 비율이지 전체 기간에 배출이 증가한 날의 비율이 아니다. 논문 CISO 사례에서 2022-07-09/10의 기준일 참조량을 1.00으로 정규화했을 때 다음 날 참조량은 1.05였지만 예측은 1.13→0.96으로 반대였다. 따라서 점 예측 기준 이동은 약 5% 증가한다(Table 3). 개별 공장 및 한계계수의 실제 예보 정확도로 일반화하지 않는다.

[제안] 계수 예보의 평가 기준을 단순 MAE에서 일정 변화의 부호 오류로 확장한다. 결정시각 d에서 접근 가능한 예보 $\hat m_{h|d}$, 참조 사후계수 $m_h^{eval}$에 대해

$$
e_h=m_h^{eval}-\hat m_{h|d},\quad
\widehat D=\sum_h\Delta E_h\hat m_{h|d},\quad
D_{eval}-\widehat D=\sum_h\Delta E_he_h .
$$

$e_h$ [kg/kWh], D [kg]; 고정된 후보 부하를 조건으로 예보 오차 벡터 공분산이 Σ라면 $\mathrm{Var}(D_{eval}-\widehat D)=\boldsymbol{\Delta E}^\top\Sigma\boldsymbol{\Delta E}$ [kg²]. 독립 시간 오차를 가정하지 않는다. $|e_h|\le u_h$가 적절한 **공동** 오차 상계라면

$$
D_{eval}\le\widehat D+\sum_h|\Delta E_h|u_h.
$$

이 상계가 0 이상이면 보수적 '절감 보장'은 거부한다. 각각의 90% 시간별 구간을 동시에 성립하는 90% 범위로 오인하지 않는다. 실제 오차 벡터를 날짜 블록으로 검증하고 필요하면 동시 구간 또는 공동 시나리오를 구성한다. 근거: https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf . 모든 공장과 지역에 적용 가능한 신뢰구간 폭: **not found**.

### 6.2 시간대 오류의 검증

[관행] Cambium의 공식 2023 문서 §5.2에서 timestamp는 EST(표준시), timestamp_local은 지역 표준시이며 hour-beginning, DST 없음, 8,760시간, 1월 1일을 일요일로 배열한다고 설명한다. 2024 판본에 대해서는 선행 총론이 같은 규칙을 확인했으나 이번 조사에서 2024 PDF 원문 재열람은 타임아웃/오류였다. 따라서 2024 개별 파일 수입 시 그 파일의 metadata 및 문서 §5.2를 다시 검사한다. 출처: https://docs.nlr.gov/docs/fy24osti/88507.pdf ; https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://research-hub.nlr.gov/en/publications/cambium-2024-scenario-descriptions-and-documentation/

[제안] 실제 계측/예보 파일은 UTC 시작·종료 구간을 기본키로 두고 현지 civil time은 요금과 근무표의 적용에만 사용한다. 모델 시나리오 시간은 model_year, scenario, hour_index, model_tz와 별도로 유지한다. 2024 보고서의 시간규칙과 파일 메타데이터가 확인되기 전에는 실제 날짜에 직접 조인하지 않는다.

각 평가 파일의 필수 메타데이터: provider, release_id, source_url, sha256, metric_kind, gas_basis, numerator_boundary, denominator_boundary, region_id, interval_start_utc, interval_end_utc, timezone, interval_convention, issued_at, available_at, ingested_at, revision, scenario_id, model_year, model_hour. 예보 입력은 issued_at 및 available_at≤결정시각 d인 것만 사용한다. 사후 평가 파일의 유효시각을 발행시각으로 대체하지 않는다. WattTime의 예보 문서와 방법 평가 참고: https://legacy-docs.watttime.org/ ; https://watttime.org/data-science/methodology-validation/ . 특정 사업장에 무료로 소급 가능한 완전한 SRMEF 예보 아카이브: **not found**.

합성 검사: 두 시간의 100 kWh 이동이 실제 계수 0.6→0.2이면 −40 kg이지만, 시각을 한 시간 잘못 정렬하여 0.2→0.8에 조인하면 +60 kg이다. 이 값은 연구자 정의의 단위시험이다. DST 반복 시각, 누락 시간, UTC 오프셋, 시작/끝 라벨, 윤일 및 시차 변환을 자동 시험한다. 30초 틱과 시간계수는 실제 중첩 구간의 초 수로 에너지를 적분하고 30초 배출계수를 측정했다고 주장하지 않는다.

## 7. eGRID와 Cambium — 반대 심사 데이터 체크리스트

세 seed 주소를 이번 조사에서 직접 열었다.

| 자료 | 이번 확인 결과 | 사용 금지 / 누락 |
|---|---|---|
| EPA eGRID Summary Data: https://www.epa.gov/egrid/summary-data | 2023 data, 2025-01-15 발표 및 2025-06-12 revision 2, XLSX/PDF 요약표. 실제 과거 발전·배출자료를 통합한 연간 결과 | 시간별 단기 MEF 또는 당일 예보가 아니다. 전년도 연평균값으로 시간 순위를 만들지 않는다 |
| EPA FAQ: https://www.epa.gov/egrid/frequent-questions-about-egrid | 발전 및 배출 원자료, 지리적 집계, nonbaseload와 손실 등의 설명 | eGRID 발전 기준 계수를 수전단 계수와 무비판적으로 섞지 않는다 |
| NLR Scenario Viewer: https://scenarioviewer.nlr.gov/ | Cambium 2024 포함 프로젝트·시나리오·연도·지표·지역 조회 및 다운로드 인터페이스. 미국 본토 미래 시나리오의 시간별 자료 | 페이지의 주의사항대로 단일 모델 전망을 확정 미래로 사용하지 않는다. 실제 운영 예보, 역사적 실제값이 아니다 |
| Gagnon, Pieter (2025), Workbooks for Cambium 2024 Data: https://data.nlr.gov/submissions/289 | NLR Data Catalog, DOI 10.7799/2560791, 18개 GEA 및 2050년까지의 모델 자료 일부, 25.3 MB workbook과 지역 shapefile. 전체 자료는 Viewer 안내 | workbook은 전체 hourly raw 파일과 다르다. 파일 내 실제 수식 및 시간계수 레코드의 독립 실행 검증은 not found |
| Gagnon, Sanchez Perez, Florez, Morris, Llerena Velasquez, Eisenman (2025), NREL/TP-6A40-93005 | 2024 시나리오의 방법 정의 및 범위에 관한 공식 서지와 초록 확인 | 이번 2024 문서 PDF 전체 재열람 실패. 개별 hourly 파일 다운로드 및 그 값의 재계산은 not found |

공식 문서: https://research-hub.nlr.gov/en/publications/cambium-2024-scenario-descriptions-and-documentation/ ; https://docs.nlr.gov/docs/fy25osti/93005.pdf ; https://doi.org/10.2172/2558937

[관행/오용 시험] eGRID 2023의 예시: EPA 표의 ERCT total output CO₂e 값은 736.629 lb/MWh이고, NYLI는 1189.333 lb/MWh이다. 원문 표 확인: https://www.epa.gov/egrid/summary-data . 단위변환은 $f_{kg/kWh}=f_{lb/MWh}\times 0.45359237/1000$이다. 변환하면 각각 약 0.3341 및 0.5395 kgCO₂e/kWh(연구자 계산). 이 둘은 지역 차이의 연간 예시이지 시간별 최솟값·최댓값이 아니다. 해당 지역에 맞는 고정 연평균으로 순수 이동을 평가하면 두 일정의 차이는 반드시 0이다. 이 테스트가 실패하면 코드/경계/시간 중 적어도 하나가 잘못된 것이다.

[제안] Cambium은 2024 판본을 고정하여 공개 Viewer에서 각 시나리오·모델연도·지역 및 hourly aggregation의 export를 확보한다. 평균 발전과 평균 소비, SR/LR, 연소 CO₂/CO₂e와 upstream 포함 여부, end-use/busbar 분모, 단위를 열 이름과 데이터 사전에서 확인한다. 개별 파일 다운로드 URL·파일명·해시·최초/마지막 행·결측·시간대·열 이름은 **not found**(이번 조회에서 동적 다운로드를 수행하지 못함). 실제 레코드로 확인하기 전에는 임의의 파일명을 쓰지 않는다. 해당 자료가 모델 미래임은 공식 페이지와 보고서 초록에서 확인됐다. https://scenarioviewer.nlr.gov/ ; https://data.nlr.gov/submissions/289 ; https://research-hub.nlr.gov/en/publications/cambium-2024-scenario-descriptions-and-documentation/

[제안] 미래 파일에서 추출한 시각은 과거 실측 시각과 다른 데이터셋 namespace에 저장한다. 과거는 EPA CAMPD, EIA-930 및 적절한 지역별 추정법으로 구성한다. 이들은 관측·보고·집계 및 모델 추정의 조합이며 반사실 MEF 관측값은 아니다. https://campd.epa.gov/data/bulk-data-files ; https://www.eia.gov/electricity/930-content/about.html ; https://doi.org/10.1021/acs.est.2c02344

### 전이 가능성에 대한 부정 판정

- 미국 eGRID subregion, PJM node, Cambium GEA, 호주 NEM, 독일 및 영국 계통은 동일한 공간 집계가 아니다. 각각의 배출원·수입 및 시점이 다르므로 미국 모델을 한국·독일·체코·일본의 실제 계수로 이름만 바꾸어 사용할 수 없다. 출처: https://www.epa.gov/egrid/frequent-questions-about-egrid ; https://data.nlr.gov/submissions/289 ; https://doi.org/10.1016/j.enpol.2022.113409 ; https://doi.org/10.1016/j.apenergy.2020.116199 .
- 다른 연구에서 사용한 시간별 표준편차가 우리 판에서도 나타나야 한다는 요구는 근거가 없다. 구조가 변하면 과거의 가격 순위와 계수 순위도 재검증해야 한다. 독일 연구의 석탄 퇴출 및 발전기 must-run 가정에 관한 논의 참고: https://doi.org/10.1016/j.jclepro.2020.121588 .
- 장기 미래의 값 차이는 발전 자산·정책·연료 및 기술비용에 관한 조건부 모델 결과다. 같은 시나리오에서 배출 감소해도 모든 대안 미래에 전이되는 것이 아니다. https://scenarioviewer.nlr.gov/ ; https://doi.org/10.1016/j.isci.2022.103915 .
- 대상 공장의 실제 수전 지역과 과거·미래 계수를 정합화한 교차 검증: **not found**.

## 8. 동일 부하 시계열 고정 교차 채점 — 신규 반례 및 보류 시험

기존 총론의 4시간 합성 예제를 반복하지 않고, 여기서는 **공정만 보면 개선되지만 공용설비 때문에 전체 에너지가 달라질 수 있는** 3시간 사례를 추가한다. 모든 숫자는 아래에서 직접 정의한 합성 입력이며 관측된 eGRID 또는 Cambium 레코드가 아니다. 기초식의 근거: https://doi.org/10.1021/es505027p ; https://doi.org/10.1021/acs.est.2c02344 ; https://doi.org/10.1016/j.apenergy.2020.116199 .

### 8.1 고정 개발창: 같은 이동에서 세 가지 탄소 결론

기준 B: 첫 시간에 100 kWh. 후보 S0: 같은 작업을 두 번째 시간으로 이동, 100 kWh. 후보 S1: S0와 공정 작업은 동일하지만 세 번째 시간에 서비스 회복·보조기기 20 kWh가 추가된다. 실제 공장은 큰 기저 부하가 있을 수 있으나 양쪽에서 완전히 같은 선형 부분은 차분에서 상쇄된다는 가정이다. 최대수요요금과 직접 연료는 합성 사례에서 0으로 설정한다.

| h | B kWh | S0 kWh | S1 kWh | p 원/kWh | 시간평균 a kg/kWh | SR m kg/kWh | LR m kg/kWh |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 0 | 0 | 150 | 0.60 | 0.30 | 0.50 |
| 2 | 0 | 100 | 100 | 70 | 0.20 | 0.65 | 0.10 |
| 3 | 0 | 0 | 20 | 100 | 0.80 | 0.90 | 0.80 |

고정 연평균 a_year=0.40 kg/kWh. 모든 계수는 동일 가스·수전단 경계라고 가정한다. 계산은 $\sum_h (E_h^S-E_h^B)f_h$이다. LR은 반복 부하 구조가 적합한 경우에만 판정 대상으로 삼으며 여기서는 수학적 민감도 시험이다.

| 후보−기준 | ΔkWh | Δ비용 원 | Δ연평균 귀속 kg | Δ시간평균 귀속 kg | ΔSR kg | ΔLR kg |
|---|---:|---:|---:|---:|---:|---:|
| S0−B | 0 | −8,000 | 0 | −40 | +35 | −40 |
| S1−B | +20 | −6,000 | +8 | −24 | +53 | −24 |

검산: S1의 SR은 −100×0.30+100×0.65+20×0.90=+53 kg; 연평균은 20×0.40=+8 kg. S1의 시간평균 귀속은 −60+20+16=−24 kg. 값이 음수인 회피량과 양수인 배출 변화량의 표시를 뒤집지 않는다(이 표는 후보−기준). 비용 감소 및 시간평균 귀속 감소가 참이어도 SR 배출 증가이므로 물리적 단기 탄소 절감 주장은 기각이다. 연평균 귀속 결과가 S0의 0에서 S1의 증가로 바뀌는 것도 공용설비 누락의 반례다.

### 8.2 보류창: 후보 부하를 재최적화하지 않고 변경한 외부 환경으로 채점

아래는 독립 기간을 모사한 또 다른 합성 입력이다. B, S0, S1의 부하는 8.1과 완전히 같다. 변하는 것은 외생 가격과 계수뿐이다. 동결한 후보를 다시 최적화하면 정책 변경 효과와 계수 민감도를 분리할 수 없으므로 금지한다.

| h | B kWh | S0 kWh | S1 kWh | p 원/kWh | 시간평균 a kg/kWh | SR m kg/kWh | LR m kg/kWh |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 0 | 0 | 130 | 0.25 | 0.65 | 0.15 |
| 2 | 0 | 100 | 100 | 80 | 0.50 | 0.20 | 0.55 |
| 3 | 0 | 0 | 20 | 100 | 0.70 | 0.70 | 0.60 |

| 후보−기준 | ΔkWh | Δ비용 원 | Δ연평균 귀속 kg | Δ시간평균 귀속 kg | ΔSR kg | ΔLR kg |
|---|---:|---:|---:|---:|---:|---:|
| S0−B | 0 | −5,000 | 0 | +25 | −45 | +40 |
| S1−B | +20 | −3,000 | +8 | +39 | −31 | +52 |

검산: S1의 SR은 −65+20+14=−31 kg, LR은 −15+55+12=+52 kg. 개발창과 보류창의 가격 방향은 같으나 시간평균·SR·LR 방향은 모두 바뀐다. 보류창의 단기 관점에서는 비용·탄소 동시 개선이 가능하므로 '비용 최적화는 언제나 배출 증가'라는 반대의 보편 주장도 기각한다.

이 시험은 합성 반증 및 코드 회귀용이다. 실제 보류기간에서의 탄소 효과를 검증한 것으로 표시하지 않는다. 개발창과 보류창의 동일 시계열 비교는 환경 민감도다. 실제 정책 일반화 검증은 보류기간의 초기 상태·수요·당시 가용 예보로 정책을 다시 실행한 후 **각 기간 내 동일한 기준-후보 부하**를 모든 계수로 점수화해야 한다.

### 8.3 예측 오차 및 불확실성 스트레스

합성 입력으로 예측 m_i=0.55, m_j=0.45, x=100 kWh이면 D_hat=−10 kg. 두 시각 계수 오차의 공동 상계를 각각 0.08, 0.07 kg/kWh라고 가정하면 worst-case 상계=−10+100(0.08+0.07)=+5 kg. 이 경우 '확실한 절감'은 기각하며, 제어기는 작업을 유지하거나 제한 이동으로 전환할 수 있다. 개별 부하 변화가 추가로 있는 경우 그 구간의 계수 오차도 합산한다. 임의의 확률적 신뢰도는 부여하지 않는다. 관련 연구: https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf .

## 9. 회귀시험, 외부 재현 및 실패판정 계약

[제안] 비용 최적화의 탄소 점수뿐 아니라 기존 '탄소 최적화' 기능 자체에 반증 시험을 적용한다.

| 시험 ID | 고정하는 조건 | 교란/실패 조건 | 채점과 결과 |
|---|---|---|---|
| C01 | 동일 B/S 수전 추적·총량 | 동결 연평균 → 시간평균 → SR → LR | 총량 보존에서 연평균 차이≠0이면 구현 버그. 적합 지표가 양수이면 보편 절감 기각 |
| C02 | 동일 지역·동일 시간·동일 배출경계 | 독립 MEF 추정법(회귀/급전/운영자/재급전 모델) | 부호·크기 차이 보고. 단순히 평균·가장 낙관적인 모델을 선택하지 않음 |
| C03 | 동일 납기·공정 제약 | 예보 발행시간 cutoff, 사후정보 oracle, 지연/누락 예보 | oracle의 개선을 운영 실적으로 표시하면 실패 |
| C04 | 동일 부하와 계수 파일 | UTC 변환, DST 전환, 시작/끝 라벨, 모델 달력 | 시간 misjoin, 누락/중복에서 에너지 보존 및 정렬 실패 시 비교 무효 |
| C05 | 공정 서비스 및 생산량 | 공용 유틸리티 동시부하, 예열·회복, 보조기기, 포화 | 시설 인입 계량과 국소 에너지 수지 비교, 서비스·종료 조건 불일치 시 무효 |
| C06 | 동일 총 이동량 형상 | 이동 규모 증가, 혼잡, 저장, 발전기 한계 교체 | 고정 신호와 재급전 증분량 비교; 방향 역전이면 선형 모델 적용 범위 축소 |
| C07 | 정책·파라미터 동결 | 연속 시간 보류 블록, 지역·연도·미래 시나리오 보류 | 지표별 Δ와 역전율, 유효 수, 불확실성 보고; 적합 지표의 반대 증거는 은폐 금지 |
| C08 | 실제 작업 제약 및 동등 서비스 | 더 복잡한 최적화 vs 단순 지연·현재 정책 | 추가 절감 없음이면 복잡화 근거 부족; 장시간 작업/낮은 유연성에서 무효 결과도 기록 |
| C09 | 공유 자원 상태 | 여러 장비 및 생산라인의 동시 이동 | 피크·서비스 실패·부하 재집중 평가, 납기 또는 품질 실패를 탄소 개선과 교환하지 않음 |
| C10 | 파일 버전과 결과 코드 | 동일 원자료, 다른 구현으로 재계산 | 합계와 단위를 비교. 외부 재현 성공·실패·미실행을 분리 |

근거: C01–02 https://doi.org/10.1021/acs.est.2c02344 ; https://doi.org/10.1016/j.jclepro.2020.121588 ; C03–04 https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf ; https://docs.nlr.gov/docs/fy24osti/88507.pdf ; C05–06 https://doi.org/10.1016/j.apenergy.2020.116199 ; https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf ; C07–10 https://doi.org/10.1016/j.rser.2025.115508 ; https://doi.org/10.1145/3627703.3650079 ; https://doi.org/10.1109/TC.2026.3667610 .

### 9.1 운영 정책과 점수기의 분리

아래는 구현 명세 의사코드다. 실제 저장소 코드 실행이 아니다. 8절 합성 결과는 계산식으로 검산했다.

~~~python
for block in preregistered_heldout_blocks:
    for seed in paired_seeds:
        B = simulate(current_policy, block, seed, same_initial_state)
        for policy in frozen_policies:
            # Forecast only if issued AND available by each decision time.
            S = simulate_asof(policy, block, seed, same_initial_state)
            verify_same_output_quality_deadlines_services(B, S)
            verify_terminal_state_or_common_recovery(B, S)
            # Aggregate plant import, including all shared utilities.
            eB, eS = align_utc_hourly_import(B, S)
            verify_energy_conservation_and_no_missing_keys(eB, eS)
            delta = eS - eB
            freeze_trace_hashes(eB, eS)
            results = {}
            for f in frozen_evaluation_factors[block]:
                validate_metadata_and_units(f, delta)
                if not f.compatible:
                    record_unscorable(f, f.reason)
                    continue
                D = sum(delta * f.values)
                if f.kind in ("annual_aer", "hourly_aer"):
                    results[f.id] = {"attribution_change": D}
                else:
                    results[f.id] = {"incremental_change_estimate": D,
                                     "avoided_estimate": -D}
                # LR is scenario-only for an isolated one-time decision.
                tag_claim_scope(results[f.id], f.kind, policy)
            compare_billing_period_cost(B, S)
            compare_independent_models_and_frozen_blocks(results)
            record_all_failed_or_rejected_cases()
~~~

必要한 기록(제안): baseline/policy 버전, 생산/재공/품질/서비스·초기·종료 상태, 외기, 계량기 식별자 및 교정, 데이터 가용성, 지역 매핑, 시드, 시간·지역별 수전/역송, 원본/변환 계수 해시, 비용 분모, 계수별 결과와 모든 결측 이유. 계수 불일치 시 계산을 0으로 대신하지 않는다.

### 9.2 불확실성·null 결과

[제안] 유효한 동일 비교 짝 i에서 목적 계수 f의 점수를 $D_i^f=\sum_h\Delta E_{i,h} f_{i,h}$ [kg]라 한다. 사전등록한 실질 동등범위 ε≥0에 대해 sign_ε(D)=−1(D<−ε), 0(|D|≤ε), +1(D>ε)로 정의한다. 같은 추적을 쓴 두 적합 모델의 역전율은

$$
R_{fg}=\frac{\#\{i:\mathrm{sign}_{\epsilon}(D_i^f)
\mathrm{sign}_{\epsilon}(D_i^g)=-1\}}{N_{valid(f,g)}} .
$$

분모는 두 평가가 모두 유효한 시드×비중복 평가기간×지역의 짝 수. 동률·결측·제외 수를 별도 공개한다. 서로 다른 의미(예: AEF 인벤토리와 SR 결과)의 불일치는 '모델 정확도 오류'가 아니라 서로 다른 평가목적의 결과다. 두 종류를 구분하여 역전율을 집계한다.

표준오차는 시간별 행을 독립 표본으로 간주하지 말고 같은 시드 및 기간을 묶은 짝 단위 또는 적절한 시간 블록 재표본화로 산출한다. 예보 오차, 물리모델 오차, MEF 모델 선택, 미래 시나리오 불확실성은 별도 표로 제시한다. 예시적인 합격 규칙으로 사전 정한 상측 신뢰한계가 −ε보다 낮을 때만 개선으로 판정한다. 신뢰구간이 0을 포함하면 '감소 입증 못 함'이지 동등성이나 증가 입증은 아니다. 사전 지정 동등범위 안에 불확실성 전체가 있을 때만 실질 동등 판정을 검토한다. 사전등록한 주요 지표와 시나리오 목록에서 성과가 좋았던 것만 선택하지 않는다. 구체적 ε, 신뢰수준, 최소 시드 수, 기간 길이의 보편적인 실증 기준: **not found**. 제안의 동기: https://doi.org/10.1021/acs.est.2c02344 ; https://doi.org/10.1016/j.rser.2025.115508 ; https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf .

| 판정 사례 | 권고 문구 |
|---|---|
| Δ비용<0, 적합 SR>0 | 비용 절감; 단기 계통 배출 증가 추정; 단기 탄소 개선 기각 |
| Δ시간평균<0, 적합 SR>0 | 시간별 귀속량 감소, 증분 배출 증가 추정; 목적 간 불일치 명시 |
| 적합 SR<0, 반복 구조의 적합 LR>0 | 단기 조건부 개선, 장기 효과는 반대; 일회성 절감과 지속 정책 분리 |
| 개발창 SR<0, 보류창 SR>0 | 보류 기간 반례로 보편적인 효과 기각; 지역·시점 한정 |
| 복수 적합 SR 모델의 부호 충돌 | 방법 의존, 확정 금지; 독립 재급전/계통 검증 추가 |
| 추정치 작고 불확실성이 0 포함 | 개선 입증 부족; 효과 크기와 검증 가능한 범위 표시 |
| 생산·서비스·종료·청구 경계 미정 | 비교 무효 또는 비용/탄소 판정 보류 |
| 사후 실적·미래 모델을 운영 예보로 사용 | 운영 정책 검증 실패; oracle 또는 시나리오 연구로만 표기 |

## 10. 도입 시 반대 증거의 의미와 조사 한계

- 데이터가 없는 현재 채택 가능한 것은 **반증 계약과 분리 장부**다. 한국·유럽·미국 어느 특정 공장의 계수나 절감률을 확정하지 않는다.
- 신규 문헌을 우선하여 원 논문 공개 초록, 저자 공개 원고, 대학 저장소, 공식 계통 운영자 안내 및 기관 카탈로그를 확인했다. PDF 화면 검토를 시도했고 Li 및 Sukprasert EuroSys, Hanafy, PJM 페이지는 이미지도 확인했다. Braeuer 원고는 추출 텍스트와 표 2–3을 읽었으나 스크린샷 요청이 cache miss였다. Elsevier 일부 본문 403, Fisco-Compte 저자 공개 PDF 다운로드 429, Cambium 2024 PDF 타임아웃/502로 각각 해당 수치의 독립 재검토에 제한이 있었다. Koebrich는 최종 초록과 초기 저자 원고의 서지·소속까지 확인했으며 그 모델 순위를 독립 재현한 것으로 취급하지 않았다.
- eGRID 요약표와 NLR seed 페이지는 직접 확인했으나 Cambium 실제 hourly export와 eGRID workbook 내부, 실제 공장 계량/발행시각별 예보를 내려받아 매시간 채점하지 않았다. 실제 보류기간의 동일 공장 추적 및 모델별 인과적 배출 차이 재현: **not found**. 8절의 수치·보류창·포화 임계량·예보 오차는 본 보고서가 정의한 합성 반례로 실제 증거와 분리했다.
- 공정별 공용설비 추가에너지 계수, 계통의 선형 유효 이동량 범위, 공장별 탄소 판단 허용오차, 복수 MEF 모델의 정식 독립 실증 재현 실패: **not found**.
- 선행 총론이 제시한 기본 장부 구조와 충돌하지 않는다. 추가로 요구하는 것은 **같은 SR 지표 내에서도 방법별 부호 역전 확인**, **공동 예보 오차의 효과 검증**, **공용 자원과 계통 한계 교체의 규모 반증**, **null 결과 보존**이다.

최종 판단: 제조 시뮬레이터가 전력비용·귀속 배출·계통의 증분 배출을 서로 다른 측정 대상으로 유지하는 것은 타당하다. 그러나 어느 한 계수만 넣어 스케줄을 최적화한 결과를 탄소 감축의 증거로 승격하는 것은 부적절하다. 목적에 적합한 추정량과 실제 시설 서비스·부하·시간 경계가 확인되고, 다른 적합한 방법 및 독립 기간에서의 부호가 검토된 범위에만 감축 주장을 한정한다.

## 11. 최종 매핑 — 이 시각이 우리 사례에서 바꾸는 것

| 권고 ID | TAKT에서 달라져야 할 것 | 근거 원문 URL |
|---|---|---|
| X054-C-R01 | SR라는 이름만으로 채택하지 말고 회귀·증분·급전 방법의 독립 반증 검사를 추가 | https://doi.org/10.1021/acs.est.2c02344 ; https://doi.org/10.1016/j.rser.2025.115508 |
| X054-C-R02 | 음수·극단 계수를 무조건 보상/제거하지 않고 혼잡·수입·램프 원인을 검사 | https://doi.org/10.1016/j.jclepro.2020.121588 ; https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf |
| X054-C-R03 | 위치기반 회계, SR, LR, 계약 속성을 별도 장부로 저장 | https://ghgprotocol.org/scope-2-guidance ; https://dataminer2.pjm.com/feed/hourly_marginal_emissions/definition ; https://doi.org/10.1016/j.isci.2022.103915 |
| X054-C-R04 | 저장·예열·공조의 회복 에너지와 시설 인입 피크까지 측정, 같은 서비스 확인 | https://doi.org/10.1021/es505027p ; https://doi.org/10.1016/j.apenergy.2020.116199 ; https://www1.eere.energy.gov/manufacturing/eguide/iso_step_2_7.html |
| X054-C-R05 | 가격이 싸면 탄소도 줄어든다는 규칙과 그 반대의 보편 규칙 모두 금지 | https://doi.org/10.1016/j.enpol.2022.113409 ; https://doi.org/10.1016/j.apenergy.2020.116199 |
| X054-C-R06 | 예보 발행·가용·유효 시각을 분리하고 점 예측 대신 이동의 공동 오차 및 부호 오류 검증 | https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf ; https://legacy-docs.watttime.org/ |
| X054-C-R07 | 시간별 자료의 모델 달력과 실제 UTC 시간대를 분리; DST 및 시작/끝 라벨 반례 | https://docs.nlr.gov/docs/fy24osti/88507.pdf ; https://research-hub.nlr.gov/en/publications/cambium-2024-scenario-descriptions-and-documentation/ |
| X054-C-R08 | eGRID 역사 연평균을 시간 신호로 쓰지 않고 Cambium 미래 파일은 시나리오로 격리 | https://www.epa.gov/egrid/summary-data ; https://scenarioviewer.nlr.gov/ ; https://data.nlr.gov/submissions/289 |
| X054-C-R09 | 동일 부하 동결 교차 채점 및 보류기간에 적합 지표의 부호 역전이 있으면 보편 주장 기각 | https://doi.org/10.1021/acs.est.2c02344 ; https://doi.org/10.1016/j.jclepro.2020.121588 ; https://hotcarbon.org/assets/2024/pdf/hotcarbon24-final84.pdf |
| X054-C-R10 | 공용 자원 포화 및 계통 재급전 규모 스트레스 시험; 단순 정책과 비교하고 null 결과도 저장 | https://doi.org/10.1109/TC.2026.3667610 ; https://doi.org/10.1145/3627703.3650079 ; https://www.pjm.com/-/media/DotCom/etools/data-miner-2/marginal-emissions-primer.pdf |
