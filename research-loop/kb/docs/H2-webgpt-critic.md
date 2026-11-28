---
id: H2-webgpt-critic
question_id: H2
domain: logistics
source: webgpt-critic
title: 지각 비용 가설 · 실제 — 라인 정지 청구 · 지연 위약금 · 납품 지표의 기말 미납 처리 · 계획 소프트웨어 벌점
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H2 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류의 지연·미완료 비용 — 반대 증거, 실패 사례 및 성립 조건

조사일: 2026-11-28. 관점: 회의적 검증(critic). 대상: TAKT의 유한시계 자동차 물류 판. 이 보고서는 일반 조사인 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H2/webgpt.md 를 읽은 뒤 작성한 후속 보고서다. 일반 보고서가 제시한 Navistar 요율, Odette LK03, Oracle 계획 수식, 기본 누적 지각 비용 등의 재설명은 최소화하고, 다른 근거 및 그 적용을 반증할 조건을 우선했다. Deep Research를 사용하지 않았다.

## 0. 판정 요약

**기존 장부의 결함은 수학적으로 확정할 수 있지만, 신규 복귀 규칙이 경제적으로 우월하다는 결론이나 현실의 모든 지연이 계속 유료라는 명제는 확정할 수 없다.** 완료 여부가 과거 지연비용의 존재 자체를 결정하게 해서는 안 된다. 단, 계약상 면책, 취소, 손해배상 상한, 손해경감, 공급 포기의 경제적 타당성까지 없애는 보정은 또 다른 오류다.

가장 직접적인 새 근거는 영국 대법원 Triple Point 사건이다. 2019년 항소법원은 완료된 부분에만 약정 지연손해액을 인정했으나, 2021년 대법원은 그 해석이 심하게 지연된 계약자에게 오히려 일을 완료하지 않을 유인을 준다고 지적했다. 이것은 우리 장부의 역유인과 구조적으로 같다. 다만 자동차 계약 판례가 아니라 소프트웨어 납품 계약에 관한 영국법 판례이며, 다른 계약의 문언을 무효화하는 보편 규칙은 아니다. [UK Supreme Court, 2021, [2021] UKSC 29, §§23–24, 35–41, 79–95] https://supremecourt.uk/uploads/uksc_2019_0074_judgment_b7f082b297.pdf

반대 방향의 강한 실무 근거는 SAP의 공식 지원 사례다. 실제 공급 가능 용량이 남아 있어도 늦은 공급을 하지 않는 현상이 공식 지식베이스에 기록돼 있다. 또한 미납 비용이 있는 최적화 모델도 미납을 합법적인 연성제약 위반으로 선택할 수 있다. 이는 반드시 프로그램의 결함은 아니다. [SAP KBA 3349848] https://userapps.support.sap.com/sap/support/knowledge/en/3349848 ; [SAP SCM, Explanation of the Optimization Results] https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/ab3fc95360267614e10000000a174cb4.html?locale=en-US

본 보고서의 분류: **확립** = 해당 법문·판결·공식 산식 또는 수학적 항등식으로 확인; **사례** = 특정 회사·계약·프로그램에 대한 문서화된 사실이며 산업 전체로 일반화 금지; **제안/반례** = 우리 모델에 대한 독자적 도출 또는 합성 예제; **not found** = 공개 자료에서 필요한 수준의 증거를 확인하지 못함. 아래의 모형 예제 숫자는 산업 요율 추정치가 아니다.

## 1. 어떤 가설을 반증해야 하는가

프로젝트 입력(사용자 제공 및 프로젝트 내부 브리프, 잠정치): Leipzig 판은 24,780틱, 1틱 30초, 약 8.6일. 29대 트럭, 15개 시드 짝에서 강제 빈 복귀 제거 정책의 정시율 변화 +3.06%p, 내부 브리프의 구간 [+2.07, +4.11]%p; 총비용 변화 +3.27%, 내부 구간 [-2.31, +8.82]%. 지각 비용 평균 증가의 구간도 0을 포함한다고 사용자 설명. 총비용 변화와 지각 비용 변화는 다른 통계량이다. 원시 시드별 주문 및 원장 데이터는 이번에 읽지 못했으므로 수치는 재산출 결과가 아니다. 일반 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H2/webgpt.md

| 검증 대상 | 반대 가능성 / 실패 조건 | 현재 판정 |
|---|---|---|
| 완료 시에만 지각 비용 인식 | 종료 직후로 완료를 미루면 이미 생긴 비용이 사라진다 | 확립: 현 산식의 구조적 결함 |
| 미납 비용을 추가하면 모든 문제가 해결 | 종료 이후 재고·트럭·잔여 공정 가치, 상쇄 손실, 취소, 우선순위는 여전히 누락 가능 | 반증 가능 |
| OTIF 증가 = 지각 비용 감소 | 주문별 수량·단가·늦은 시간의 분포가 다르면 정반대도 가능 | 수학적 반례 있음 |
| 기존 15쌍 결과가 장부 오류의 인과 증거 | 신규 규칙으로 실제 대기가 늘거나 주문 구성·수량 가중치가 달라졌을 수 있음 | 미확립 |
| 실제 OEM은 항상 미납에 시간당 배상 청구 | 실제 손해와 귀책, 상한, 면책, 계약 해지, 분쟁·청구 제한 존재 | 반증됨(아래 법문 및 계약 사례) |
| 공급을 하지 않는 정책은 항상 경제적으로 나쁨 | 잔여 수요의 가치보다 추가 공급비가 크거나 수요가 합법적으로 취소됨 | 반증됨(아래 SAP 사례와 산식) |

### 1.1 종료 경계의 불연속: 가장 작은 재현 반례

정의: $H$는 종료틱, $d_j$는 약속 납기틱, $C_j$는 전량 완료틱(미완료는 $+\infty$로 표현), $q_j$는 작지 수량[개], $r_j\ge0$는 지각 단가[비용단위/(개·틱)], $x^+=\max(x,0)$.

$$
L_{\mathrm{old},j}=r_jq_j(C_j-d_j)^+\mathbf{1}_{C_j\le H}
$$

미완료는 위 식의 곱셈을 실제로 무한대×0으로 구현하지 말고 분기로 0 처리하는 원래의 규칙을 뜻한다. 합성 예제: $H=100$, $d=80$, $q=10$, $r=1$. A는 99틱에 완료, B는 101틱에 완료하거나 열린 채로 종료한다.

| 정책 | 기존 지각 장부 | 종료까지 누적 장부 | 정시 성공 |
|---|---:|---:|---:|
| A: 99틱 완료 | 190 | 190 | 0 |
| B: 100틱에 미완료 | 0 | 200 | 0 |

B는 실제로 더 오래 지연됐는데도 기존 지각 장부는 190만큼 저렴하다고 평가한다. 이는 통계적 우연이 아니다. 통계학에서 완료시각은 우측 검열된 관측이지만, **이번의 직접 원인은 검열 자체가 아니라 관측되지 않은 종료 이후 상태의 비용을 없애고 이미 관측한 지연 시간까지 0으로 만드는 목적함수**다. 완료시각의 생존분석이나 결측치 대체를 하지 않아도 종료까지 비용은 계산할 수 있다.

유한시계 말단에서 상태 가치를 잘못 주는 문제의 독립된 제조 연구: Fisher, Ramdas & Zheng (2001), *Management Science* 47(5), 679–692, *Ending Inventory Valuation in Multiperiod Production Scheduling*. 기말 재고를 0으로 만드는 로트 크기 최적화는 이후 결품·과도한 셋업을 유발할 수 있었고, 기말 가치의 도입이 여러 수요 패턴에서 비교 알고리즘보다 대체로 좋았으나 예외도 있었다. 평균수요와 각 기간 수요가 동일하다는 이론적 충분조건도 명시한다. 이 논문은 재고 말단 효과이지 TAKT 지각 원장의 직접 재현은 아니다. https://doi.org/10.1287/mnsc.47.5.679.10485

## 2. (a) OEM 라인정지 비용: 공장이 멈춘 손해와 누구에게 청구할 수 있는지를 혼동하면 실패한다

### 2.1 공개 요율 및 그 한계

| 자료(연도·적용 대상) | 공개 수치 | 반대 증거 / 제한 |
|---|---:|---|
| ArtiFlex Supplier Quality Manual, ISP.00.01 Rev. J (2024-01-25), §7.2, p.14 | 라인 interruption USD 1,000/시간; OEM incident USD 1,000 최소액 | 프레스·조립에서 셋업/철거 시간을 초과하는 생산손실 항목 및 별도 OEM 사건 항목. 품질 불량 관련 debit 표로서 OEM의 순수 납기 지연 보편 요율이 아님. https://artiflexmfg.com/wp-content/uploads/sites/381/2024/02/ISP.00.01-Supplier-Quality-Manual-20240125.pdf |
| Kongsberg Automotive General Purchasing Conditions (2023-10), §5.2 | 10일 초과 지연이 아니면 구매자의 이익 상실에 대해 공급자는 책임지지 않음 | 다른 손해 및 구제수단까지 모두 10일 면제라는 뜻은 아님. https://www.kongsbergautomotive.com/globalassets/for-suppliers/documents-for-suppliers/purchasing-conditions--manuals---direct/general_purchasing_conditions_october_2023.pdf |
| 국제 도로운송 CMR (1956), Art. 23(5), 26, 29 | 지연 손해에 대한 기본 책임 상한 = 해당 운송료 | 국제 도로운송 계약에 적용되는 조건에서만; 특별 인도이익 신고와 고의 등 예외. https://www.unidroit.org/instruments/transport/cmr-1956/ |
| Navistar Supplier Guidelines v1.7 (2025), 기존 보고서 비교용 | USD 325 또는 1,000/분 | 공장별 공표표; ArtiFlex의 시간당 숫자와 표의 손해 정의가 다르므로 통계적 업계 범위로 합치면 안 됨. https://navistarsupplier.com/Documents/Supplier%20Guidelines/NavistarSupplierGuidelines_V1.7_January_2025_rev1.7.pdf |

공개된 **실제 계약상 표준청구액**과 **실제 지급·확정된 순손해액**은 다르다. BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 공급사별 확정 line-down chargeback 요율, 실제 지급 분포, 취소·감면율 및 일반화 가능한 산업 평균: **not found**. 위 요율은 그 공장들의 실측치가 아니다.

우리의 30초 틱으로 USD 1,000/h를 기계적으로 환산하면 USD 8.333…/tick, USD 1,000/min이면 USD 500/tick이다. 이 차이는 두 문서가 같은 손해와 같은 계약을 규정하지 않는다는 점을 보이기 위한 단위 환산일 뿐, TAKT의 단가 권고가 아니다(출처: 위 두 회사 문서). 시간당 요율을 틱당 요율처럼 그대로 쓰면 120배 오류가 난다.

### 2.2 실제 자동차 분쟁: 정해진 분당 비용만으로 문제를 해결할 수 없다

Sogefi USA, Inc. v. Interplex Sunbelt, Inc., 535 F. Supp. 3d 548 (S.D.W. Va. 2021), 임시금지명령 단계에서 공급 차질이 Sogefi와 고객의 JIT 생산을 멈추고 사업 관계에 회복하기 어려운 손해를 줄 수 있다는 판단이 나왔다. 법원이 문제 삼은 것은 단지 금전적 지각 비용이 아니라 사업 관계와 지속 공급이었다. 이는 실제 산업에서 금전 페널티만으로 공급 의무를 완전히 대체할 수 없음을 보여준다. 그러나 명령 단계의 사실·주장을 최종 확정 손해액으로 인용해서는 안 된다. https://law.justia.com/cases/federal/district-courts/west-virginia/wvsdce/3%3A2021cv00262/231715/9/

JD Norman Industries, Inc. v. Metaldyne, LLC (E.D. Mich. 2016, No. 15-13863, Document 27)에서는 공급사가 Chrysler의 line-down penalty가 파산을 초래할 수 있다고 주장한 반면, 상대방은 이중 공급원이 있으므로 Chrysler 생산 차질을 막을 수 있다고 반박했다. 법원은 임시금지명령에서 위험을 고려했으나, 이 판결을 특정 분당 청구액 지급의 실증으로 볼 수 없다. 중요한 반대 가설은 대체 공급원 또는 다른 조립 순서가 작동하면 동일한 납기 실패라도 최종 OEM 정지가 다를 수 있다는 것이다. https://law.justia.com/cases/federal/district-courts/michigan/miedce/2%3A2015cv13863/305783/27/

Autoliv의 2024 회계연도 Form 10-K(2025년 제출), 공급망 중단 위험 항목: 자사 지연이면 추격 생산·운송비 및 고객의 생산중단 손해 청구 위험이 생기며, 다른 공급자 때문에 고객 생산이 멈췄을 경우 자사는 충분히 보상받지 못하거나 전혀 못 받을 수도 있다고 공시한다. 실제 피해자와 최종 지급자가 불일치하는 공개 기업 사례다. https://www.sec.gov/Archives/edgar/data/1034670/000095017025023852/alv-20241231.htm

### 2.3 법적 상한과 시스템 전체 경제비용의 경계

CMR Art. 19는 합의한 운송시간을 넘겼거나 합의가 없다면 합리적으로 요구되는 운송시간을 초과한 경우의 지연을 다룬다. Art. 23(5)는 지연으로 인한 손해 입증을 요구하고 운송료를 기본 상한으로 둔다. Art. 26의 특별 인도이익 및 Art. 29의 고의·이에 준하는 과실 등 예외가 있으며 Art. 30(3)의 지연 청구는 물품 인도 가능 시점부터 21일 이내 서면 유보를 요구한다. CMR 적용은 국가 간 도로운송 등 Art. 1 조건이 전제다. Leipzig 판의 모든 운송이 자동으로 CMR 대상인 것은 아니다. https://www.unidroit.org/instruments/transport/cmr-1956/

미국에서도 49 USC §14706(a),(c)는 해당 운송의 물품 실제 손해 책임 및 일정한 책임한도 약정을 규정한다. 이것만으로 carrier가 OEM의 모든 생산중단 간접손실을 무제한 지급한다고 결론낼 수 없다. 개별 계약 및 적용 법률 검토가 필요하다. https://uscode.house.gov/us/usc/119-120/t49/s14706/

**모델 제안:** $S_p(t)$는 공장 $p$에서 생산이 예정되고 설비 및 작업자가 가용하지만 부족 부품 때문에 실제 잃은 생산능력이 있는 경우 1, 아니면 0인 지시변수, $a_p$는 순손해 추정치[비용단위/틱]. 다음 식은 법적 약정 산식이 아니라 운영 손실의 proxy이다.

$$
K_{\rm idle}=\sum_{p,t}a_pS_p(t), \qquad
K_{\rm charge}=\min\{M,\,\text{계약상 허용된 귀책 손해}\}.
$$

$M$은 사건 또는 계약별 책임 상한[비용단위]. 법적 장부를 만든다면 실제 귀책기간, 면책, 손해 입증 및 배상금 상계를 별도 상태로 관리한다. 단순히 동일 공장에 부족 자재가 3종 있다는 이유로 1틱의 공장정지를 3번 손실로 기록하면 중복이다. 또 한 틱의 생산 지연이 이후 잔업으로 회복됐을 때 손해는 영구 미생산의 공헌이익 전액과 같지 않다(모형상의 반례). 근거: CMR 위 조문, Kongsberg §5, Autoliv 10-K. 합산 범위가 네트워크 전체라면 OEM의 청구액은 공급사의 지급액과 대응되는 내부 이전이므로 순실물손해와 함께 더하지 않는다. 범위 밖 당사자와의 금전 이전을 비용으로 넣는 것과 구별한다.

## 3. (b) Premium freight: 비용이 큰 정책이 반드시 실패한 것은 아니며, 비용이 없는 것도 성공을 뜻하지 않는다

### 3.1 회수와 총원가가 다르다는 실적 근거

Methode Electronics, Form 10-Q, 2022-01-29 종료 분기. 공급망 혼란으로 인한 재료 및 기타 비용 증가가 있었고 USD 2.9 million의 premium-freight 비용 회수로 일부 상쇄됐다고 gross margin 설명에 기재했다. 당시 분기 매출총이익률은 23.7%, 전년 동기 24.6%였다. USD 2.9m은 회수액이지 총 긴급운송비나 OEM 공통 보상률이 아니다. https://www.sec.gov/Archives/edgar/data/65270/000156459022008408/mei-10q_20220129.htm

Autoliv의 2024 Form 10-K는 지연 추격 비용(초과근무·premium freight)과 고객의 손해배상 요구가 동시에 생길 수 있음을 설명한다. 따라서 한 항목의 비용 회수와 실물자원의 소비를 합쳐서 하나의 절감으로 해석하면 곤란하다. https://www.sec.gov/Archives/edgar/data/1034670/000095017025023852/alv-20241231.htm

**모형 제안(단위 모두 동일 통화 또는 비용단위):**

$$
F_{\rm gross}=\sum_v F^{\rm actual}_v,\quad
F_{\rm premium}=\sum_{v\in E}(F^{\rm actual}_v-F^{\rm comparable\ standard}_v),\quad
F_{\rm net,party}=F_{\rm gross}-R_{\rm recovered}.
$$

$v$는 운송편, $E$는 긴급 운송편 집합, $R$은 당사자에게 실제 회수 또는 인식된 금액이다. 비교 기준 정상 운송비는 같은 거리·수량·시점·서비스를 비교할 수 있을 때만 쓰고, 기준 운송이 없으면 premium 증분 추정치를 별도로 표시한다. gross에 이미 실제 긴급운송 요금 전체를 넣었다면 증분을 다시 더하지 않는다. 실제 비용, 회수, 발생 횟수는 서로 다른 필드다.

실패 예(합성): 정상 경로 비용 100, 지연을 막는 긴급 운송 비용 1,000, 피할 수 있는 정지·지연 비용 300이라면 긴급 운송은 정시율을 높여도 이 두 종류의 비용 합계는 600 증가한다. 이것은 정당한 경제적 trade-off이지 종료 검열 오류가 아니다. 반대로 비용이 0인 것은 긴급운송이 필요 없었다는 뜻일 수도, 불필요하게 공급 포기를 했다는 뜻일 수도 있다. 대조 근거: SAP 공식 연성 제약 설명 https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/ab3fc95360267614e10000000a174cb4.html?locale=en-US

공개 OEM별 항공·전세트럭 긴급운송 단가, 발생 비용의 정확한 회수율 분포, premium freight를 동일한 회계계정에 넣어야 한다는 자동차 공통 회계규칙: **not found**.

## 4. (c) Liquidated damages: 우리 장부와 거의 동일한 논리 오류가 실제 판결에서 나타났다

### 4.1 Triple Point v PTT: 완료 조건이 만들어 낸 역유인

영국 대법원(2021-07-16), [2021] UKSC 29, 판결 §§23–24, 79–95. 2013년 소프트웨어 개발·공급 계약은 납기 미준수이면서 고객 PTT가 야기하지 않은 지연에 대해 미납 작업 가치의 0.1%/일을 규정했다. 항소심(2019)은 인수된 완료 작업에만 이 규정을 적용했다. 대법원은 미완료 작업의 해지 전 지연을 포함해야 한다고 해석했다. 특히 §81은 심각하게 지연한 계약자가 약정손해액을 피하려고 일을 끝내지 않을 유인을 비판한다. https://www.supremecourt.uk/cases/uksc-2019-0074 ; 판결 원문 https://supremecourt.uk/uploads/uksc_2019_0074_judgment_b7f082b297.pdf

| 구분 | 금액·기간 |
|---|---:|
| 완료된 초기 단계 지연 | 149일 |
| 미완료 단계를 포함한 계약 해지 전 지연(단계 합산) | 3,220일 |
| 항소심 해석에 따른 LD | USD 154,662 |
| 미완료분 포함 약정손해액 산정 | USD 3,459,278.40 |

수치는 대법원 §88, §95의 산정 비교이며 책임 상한 조항 쟁점이 별도로 있었다. 3,220일은 단계별 누적 지연기간으로 한 개 프로젝트의 연속 달력일수가 아니다. 실제 현금 회수액으로 해석하지 않는다. 판결 원문은 특히 §§85–94(인쇄 p.36–38) 참조: https://supremecourt.uk/uploads/uksc_2019_0074_judgment_b7f082b297.pdf

**동시에 이 판결은 무조건적인 누적도 반박한다.** §86의 기본 해석은 명확한 반대 약정이 없는 한 LD가 계약 해지일까지 적용되고 그 이후에는 적용되지 않는다는 것. §90은 고객 때문에 발생한 인수 지연을 공급자에게 전가하지 않는다. 따라서 미완료로 끝나더라도 이미 발생한 LD는 보존하지만, 종료 이후 무한히 책임을 늘리는 것은 적절하지 않을 수 있다. 시뮬레이션 종료 $H$는 법적 계약 해지일이 아니라 평가 관측의 절단이므로 둘을 구별해야 한다.

### 4.2 자동차 계약의 예외와 다른 법률

Kongsberg Automotive 2023 General Purchasing Conditions §5.1–5.3: 이른 납품, 늦은 납품, 초과 납품을 반환하거나 거절할 수 있고, 늦어서 더 이상 필요 없어진 물품의 구매 중단이나 대체구매가 허용된다. 이익 상실 배상에는 위의 10일 조건이 있다. §5.3은 합리적 통제 밖이고 예측할 수 없었으며 과실 없는 사건 등으로 인한 이행중단 조건을 둔다. §20.7은 종료 전에 성립한 권리를 보호한다. 즉 배송하지 않아도 되는 상태와 배송하지 않았는데 책임을 진 상태를 분리하는 실제 부품 계약이다. https://www.kongsbergautomotive.com/globalassets/for-suppliers/documents-for-suppliers/purchasing-conditions--manuals---direct/general_purchasing_conditions_october_2023.pdf

국제 물품매매 CISG(1980) Art. 74의 손해는 위반이 초래하고 계약 체결 당시 예견 가능했던 손실(이익 상실 포함), Art. 77은 합리적인 손해경감 조치 미실시로 피할 수 있었던 손해의 감액, Art. 79는 요건을 충족하는 장애에 대한 면책, Art. 80은 상대방이 일으킨 불이행에 의존할 수 없다는 원칙을 다룬다. 모든 자동차 공급 계약에 적용되는 것은 아니며 Art. 6의 계약에 의한 적용 배제 등을 확인해야 한다. https://uncitral.un.org/sites/default/files/media-documents/uncitral/en/v1056997-cisg-e-book.pdf

미국 UCC 모델법 §2-718(1)은 예상·실제 손해, 손해 입증의 어려움 등을 고려해 합리적인 약정손해액은 허용하지만 과도한 약정액을 벌칙으로 무효화한다. 해당 주 채택법·계약·판례가 별도로 적용된다. https://www.law.cornell.edu/ucc/2/2-718

**일반화된 계약 장부의 예시(자체 제안, 특정 법률의 공식이 아님):**

$$
D_j(H)=\min\left(M_j,\int_{d_j+g_j}^{\min(C_j,X_j,H)}
 \ell_j(t)\,I_{\mathrm{liable},j}(t)\,dt\right).
$$

- 적분 상한이 하한 이하이면 0.
- $g_j$는 약정 유예시간[tick], $X_j$는 계약 의무가 유효하게 종료된 시각(계속이면 무한대), $M_j$는 상한[비용단위], $\ell_j$는 약정 대상 금액 기준 rate[비용단위/tick], $I_{\rm liable}$은 귀책·면책 조건을 통과한 시각의 지시변수.
- 실제 계약이 일 또는 주 단위 올림, 특정 사건당 고정액, 전체 계약가격 기준이면 해당 함수로 바꿔야 한다. 지연손해 발생, 청구서 발행, 지급, 재무회계 인식 날짜는 별도 기록한다.
- 근거는 위 Triple Point, Kongsberg, CISG, UCC이며 우리 $r_jq_j$와 계약 rate가 동일하다는 증거는 아니다.

자동차 OEM의 계약에서 납품 완료에만 LD를 조건부 발생시키는 실제 계약 문언 및 그 최종 집행 판례: **not found**. Triple Point는 실제로 그 해석이 법정에서 주장되고 항소심에서 채택되었다는 강한 반례이지 자동차 업종에서 같은 계약이 흔하다는 증거는 아니다.

## 5. (d) OTIF/OTD: 좋은 점수의 분모가 반드시 안전하지는 않다

### 5.1 납품 중심 지표가 미납을 분모에서 누락할 가능성

| 출처 | 문서 정의 / 측정 단위 | 위험 및 해석 |
|---|---|---|
| Kongsberg Automotive Supplier Logistics Manual (2015-02), §10 p.8 | 납품마다 납기 일치 0.5점, 수량 일치 0.5점; 합계를 전체 납품 건수로 나눔 | 공개 산식에 아직 발생하지 않은 납품을 분모에 추가하는 규칙은 보이지 않는다. 최신 스케줄 release와 비교하므로 기준 갱신도 주의. 회사가 실제로 모든 미납을 은폐했다는 증거는 아님. https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_february_2015.pdf |
| SAP Supply Network Collaboration, On-Time Delivery | OTD=정시수량/(조기+초과+정시+지연 납품수량), overdue는 별도 비율 | 납품된 수량에 대한 OTD만 발췌하면 열린 미납의 위험을 놓칠 수 있다. 시스템 전체가 미납을 무시한다는 주장은 아님. https://help.sap.com/docs/SAP_SUPPLY_NETWORK_COLLABORATION/5217586808064011af1167fefdc21919/140c6b729067427fb33f161b5fbdfa0a.html |
| Oracle Purchasing, Supplier Service Performance Analysis Report | 주문수량 대비 open current, open past due, received on time, late, early를 구별; days variance의 분모는 보정된 수령수량 합 | 주문 미납 비율은 별도로 보이지만 수령 건의 평균 지연만 쓰면 미수령 미납이 가려질 수 있다. https://docs.oracle.com/cd/A60725_05/html/comnls/us/po/supths04.htm |
| LISI Automotive Logistics Manual (2020), §8.2 | 기간 내 전량 납품된 line 수 / 기간에 납품 예정인 line 수 | due-in-period 방식의 대조 사례. premium freight와 생산 차질도 별도 측정한다. https://www.lisi-automotive.com/wp-content/uploads/2020/11/LISI-AUTOMOTIVE-Logistic-Manual-10-2020_EN.pdf |
| Odette/AIAG LK03 v2.01 (2020) | 일반 보고서에서 설명한 기간 또는 특정 release 기준의 delivery accuracy | 특정 reference의 미완료는 past due로 지속; 그 규칙이 모든 제조사 지표의 분모와 동일하지 않음. https://www.odette.org/uploads/resources/document/LK03_v2.01-KPIs-for-Automotive-SCM.pdf |

Oracle Purchasing의 공개 설명에서 수령량 가중 편차는 $\sum_k(d_k-t_k)q_k/\sum_k q_k$로 표현할 수 있다. $d_k$는 promise date, $t_k$는 거래일, $q_k$는 정정이 반영된 수령량[개]. 문서의 날짜 차이는 promise date에서 transaction date를 빼는 방향으로 읽히므로 지연을 양수로 표시하는 우리 tardiness와 부호가 반대다. 단위는 일이며 이 지표 자체는 open quantity의 평균 연령이 아니다. https://docs.oracle.com/cd/A60725_05/html/comnls/us/po/supths04.htm

**합성 반례:** 납기 도래 주문 10개, 모두 같은 수량. A는 정시 6건·지각 4건을 완료하여 납품 기준 OTD 60%. B는 같은 정시 6건만 완료하고 나머지 4건은 미납으로 남겨 납품 기준 OTD 100%. due-cohort OTIF는 양쪽 모두 60%다. 또 다른 예: 수량 100 주문과 수량 1 주문 중 한 건만 제때 이행하면 건수 OTIF는 모두 50%지만 수량 기준은 각각 100/101 또는 1/101이다. 어느 분모를 택하는지는 경제적 질문에 따라 결정해야 한다. 이 계산은 위 Kongsberg/SAP 산식에서 도출한 모형 반례이지 회사 실적이 아니다.

### 5.2 IATF, MMOG/LE, VDA, OEM scorecard: 규격과 구현을 구별

IATF Global Oversight의 OEM Quick Reference Guides 목록에는 BMW(2016-01), Ford(2025-06), GM(2025-10), VW(2019-05) 등 서로 다른 문서가 존재한다. https://www.iatfglobaloversight.org/oem-requirements/quick-reference-guides/ . IATF의 supplier monitoring 항목이 있다는 사실은 고객별 산식·마감처리를 인증한 것과 다르다(기존 조사에서 확인한 SI: https://www.iatfglobaloversight.org/wp/wp-content/uploads/2020/08/IATF-16949-SIs-Aug-2020.pdf ).

Ford Otosan SIM 안내는 표시된 rating의 상세 계산은 SPOD에서 확인해야 하고 SIM은 월 1회 갱신돼 수정 점수가 다음 갱신에 반영된다고 설명한다. 이는 동일 월의 두 화면에서도 시점 차이로 점수가 달라질 수 있는 예다. 문서에는 과거 Q1 요건이 혼재하므로 최신 Ford 글로벌 공급사 점수 산식으로 일반화하지 않는다. https://fosnapp40.ford.com.tr/SIMWebApp/RatingGuidelines.htm

Odette는 LK03을 Global MMOG/LE 보완 자료였던 공통 지표 추천으로 소개한다. https://www.odette.org/resources/planning-and-performance . VDA 독립 공개 규격의 period-end open-order 정확한 분모, MMOG/LE 평가표의 별도 세부 산식, 위 5개 판의 각 OEM 계약상 미납 마감 처리 원장·SQL, Toyota/Hyundai의 실제 공개 차감 예제: **not found**. 따라서 이 보고서는 VDA·MMOG/LE·IATF가 동일한 OTIF 식을 의무화한다고 주장하지 않는다.

### 5.3 소매 Walmart와 설문: OTIF가 더 강해지면 낭비도 커질 수 있다

Trading Partner Alliance 및 McKinsey (2019-06-13), *Defining ‘on-time, in-full’ in the consumer sector* (조사기관의 원문, 학술 저널 아님). 북미 소매·소비재 제조사 24개 대상 설문에서 92%가 공통 지표의 가치를 인정했다. 허용 납품 시간창에는 합의가 없었으며, 해당 보고서는 배송 약 25%가 예약보다 두 시간 이상 빨리 도착한다는 자료와 조기 도착·대기의 비효율을 지적했다. 정책상 벌점을 피하려고 앞당기는 행동이 시스템 비용을 높일 수 있다는 관찰이지 무작위 실험으로 입증한 인과 효과가 아니다. https://www.mckinsey.com/capabilities/operations/our-insights/defining-on-time-in-full-in-the-consumer-sector

해당 보고서의 제안은 최초 요청납기(소매업체 귀책 예약 지연 보정) 기준으로 도착한 정확한 case 수 / 주문 case 수, 과납 제외다. 공장 작지 전량완료 건수와 직접 비교하면 안 된다. 같은 출처.

Walmart 관련 Ryan Petty (2024-02-05), SPS Commerce / SupplyPike의 업계 서비스 제공자 자료는 당시 미국 매장 공급에서 prepaid on-time 목표 90%, collect-ready 98%, in-full 95%로 변경됐다고 보도했다. 배송 미예약 시 서류 처리일이 도착 준수 날짜로 쓰일 수 있다는 설명 및 주문 유형에 따라 최초/조정 수량을 기준으로 부족을 판정한다는 설명도 있다. Walmart 자체의 공개 원문이 아니므로 참고 증거일 뿐이다. https://www.spscommerce.com/community/articles/walmart-otif-metrics . 2026-11-28 현재 Walmart 자체 공식 원문으로 검증된 최신 목표, 월말까지 전혀 납품되지 않은 PO의 구체적 분모 및 차감률: **not found**. 2024 값의 현재 적용을 가정하지 않는다.

**우리 모델의 구별:** 실제 납품/입고, 도크 도착, 물리적 생산 완료, ERP close는 다른 사건이다. 작지 완료 KPI를 부품 납품 OTIF와 같은 이름으로 통칭할 수는 있어도 외부 벤치마크와 대조할 때 경계를 명시해야 한다. 최초 due tick과 공식 수정 due tick을 모두 보존하고, 두 정의의 점수 차이를 별도로 보여주며 정책이 납기를 자체 수정해 실패를 없애지 못하게 한다(제안; 위 소매 설문 및 공급자 매뉴얼 근거).

## 6. (e) 계획 최적화에서 미납 페널티가 실패하거나 의도적으로 공급을 포기하는 경우

### 6.1 SAP가 직접 기록한 반례

| SAP 공식 자료 | 문서화된 현상 | TAKT에 대한 반증 |
|---|---|---|
| KBA 3349848 | 6개 후기 납품 기간이 허용되며 재고·용량이 있는데도 2~3개 기간 이후에는 납품하지 않는 예 | late window가 존재한다고 해서 late demand를 모두 처리하는 것은 아님. https://userapps.support.sap.com/sap/support/knowledge/en/3349848 |
| KBA 3334628 | fair-share 4구간; 수요 CAT1/CAT2 각각 500; 비납품 비용 값 80,000/82,000; 공급 700; 실제 분배 250/450 | 비납품 단가가 높은 수요의 500을 모두 우선 채울 것이라는 예상이 깨짐. 값의 단위·실제 고객 사례 여부 미공개. https://userapps.support.sap.com/sap/support/knowledge/en/3334628 |
| SCM SNP/Deployment, Explanation of the Optimization Results | non-delivery 비용이 너무 낮으면 미납이 더 저렴한 최적해일 수 있음 | 양의 미납 비용만 넣으면 완납을 보장한다는 명제 반증. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/ab3fc95360267614e10000000a174cb4.html?locale=en-US |
| IBP Help v2605, Late Delivery | 기본 시계열 계획에서 공급되지 않은 수량을 다음 기간에 자동 이월하지 않고 lost sales로 다룸; 늦은 납품에는 설정 필요 | 미납을 전부 backorder로 보존하는 것이 모든 소프트웨어의 기본 규칙이라는 주장 반증. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/feae3cea3cc549aaa9d9de7d363a83e6/65934c564a9ff81ae10000000a441470.html |
| IBP Help v2608, Generated Costs in Optimization | 수요 발생기간에 따라 비용 할인: 마지막 기간 10% 할인, 원 비용의 90% 적용, 중간 선형 보간 | 계획 말기 가중치를 의도적으로 낮추는 제어용 비용이 존재; 보편적인 실물손해와 동일하지 않음. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/1d2a25023e954409b0b5624bcafdba95.html?q=service+level+prediction |
| IBP Help, Optimizer Parameters | 모든 수요를 채우기 위해 설정한 2,000,000 같은 큰 non-delivery cost에서 수치 문제 가능성 경고 | 페널티 무한대에 가깝게 올리기가 만능 해법은 아님. 예시값은 추정 실물손해가 아님. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/93c6a8b1eecd4a158bf1df718efb06aa.html |

KBA 3349848/3334628은 로그인 없이 증상 부분까지만 읽을 수 있었으므로 원인·수정 버전·재현 환경의 나머지는 **not found**. 이 결과를 버그가 확인되었다고 부르지 않는다. 일부 SAP Help는 원문 검색 색인에 본문이 있지만 동적 페이지 재열람에서 본문을 반환하지 않았다. 해당 문서에 대해서는 보이는 색인 문구 범위만 인용한다.

SAP S/4HANA On-Premise API Product Master, Demand Penalty, 2025 FPS01(2026-02)은 DelayPenaltyAmount를 기본 수량단위당 하루 지연 rate로 두고, MaximumDelayInDays를 지나면 지연 페널티 계산을 멈춘 뒤 NonDeliveryPenaltyAmount를 산정하는 구조다. 무한 시간 선형 누적과는 다르다. https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/18fe3fab96864826bfa0be0de4f65b85/4134fedb1f7f4c82b0c91afe4bcb3966.html

### 6.2 목적함수의 포기 경계: 양의 단가가 있어도 실제로 포기가 더 싸다

자체 도출. 한 주문의 잔여량 $b$ [개], 공급 선택 시 추가 순운영비 $\Delta K$ [비용단위], 완납에 필요한 추가시간 $\tau$ [틱], backlog rate $r$ [비용단위/(개·틱)], non-delivery penalty $p$ [비용단위/개]. 양쪽에서 이미 발생한 비용이 동일하다고 하자. 다른 미래 손해가 없다는 가정 아래 다음이면 공급하지 않는 것이 최적이다.

$$
p b < \Delta K+r b\tau .
$$

이때 $p>0$이어도 충분하지 않다. 합성 예: $b=1,\Delta K=100,r\tau=20,p=50$. 포기 비용 50, 공급 비용 120이다. 이는 SAP 연성 제약과 Google OR-Tools의 선택적 방문 모델에서 공식적으로 허용하는 trade-off다. https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/5632d7cbffa04b21be22106e9a212038/ab3fc95360267614e10000000a174cb4.html?locale=en-US ; https://developers.google.com/optimization/routing/penalties

OR-Tools 공식 예제는 차량용량 50에 총 수요 60인 경우 방문 일부를 생략하고, 작은 drop penalty면 가능했던 방문도 더 생략할 수 있다고 설명한다. 다른 예제에서 이동거리 5,936m에 노드 2개를 제외하고 각각 1,000의 penalty를 추가해 objective 7,936을 보고한다. 이 값은 거리 스케일의 모델 점수이지 실제 달러가 아니다. 방문 여부의 penalty가 주문 단위 수량, 실제 대기시간, 미완료 작지 가치로 자동 환산되는 것이 아니다. https://developers.google.com/optimization/routing/penalties

정책에서 정말 공급이 필수라면, 무한 페널티 대신 서비스 가능성·물리 제약을 분리한 후 사전 선언한 OTIF/미완료 상한 또는 사전식 최적화(예: 먼저 중요 미납량 최소화, 다음 총비용)를 고려한다. 단, 실행가능하지 않은 판에 완납 강제제약을 넣으면 해가 없을 수 있으므로 infeasible 자체를 보고해야 한다. 이 권고는 위 OR-Tools/SAP의 연성제약 반례에서 도출했다.

### 6.3 lost sales와 backorders를 바꿔 쓰면 또 다른 모형 실패

Zipkin, Paul (2008), *Operations Research* 56(5), 1256–1263, *Old and New Methods for Lost-Sales Inventory Systems*. 확률수요·고정 리드타임의 lost-sales 재고 모형에서 backlog 모형의 최적정책에 대응하는 표준 base-stock 정책이 성능이 좋지 않았다고 보고한다. 몇 가지 다른 휴리스틱은 대체로 양호했으나 완벽한 정책은 아니었다. 이 결과는 TAKT에서 취소를 넣으라는 직접 근거가 아니라, 미충족 수요의 의미를 바꾸면 기존 정책 성능도 달라질 수 있다는 독립적 부정 결과다. https://doi.org/10.1287/opre.1070.0471

우리 판의 미완료 작지가 실제로 이후에도 반드시 생산할 수요인지, 취소 가능한 수요인지, 이미 생산 기회를 놓친 lost production인지 분류부터 해야 한다. 물리적 수요가 아직 있는데 매 시계 절단에서 lost sales로 리셋하면 backlog 누락을 반복한다. 반대로 취소된 작지를 계속 backlog로 유지하면 유령 수요를 강제하는 오류다.

Kinaxis, Blue Yonder, o9의 특정 제품·버전에서 종단 미납 penalty를 과소·과대 설정했을 때 실제 생산 실적이 악화된 재현 연구, 내부 objective의 완전한 식·미납 이월 기본값, 외부의 독립 재현 실패 보고: **not found**. 일반 보고서의 업체 자료를 다시 모아 제품 간 성능 순위로 만들지 않는다. SAP KBA와 Zipkin 연구에서 도출한 실패 조건을 다른 제품의 입증된 버그로 일반화하지 않는다.

## 7. (f) 기말 회계: open backlog에 무조건 비용을 넣는 것도 회계상 오류가 될 수 있다

### 7.1 자동차 업종의 backlog 자체가 확정 채무라는 가정에 대한 실제 반례

Stoneridge가 SEC에 제출한 2019년 회신: 자동차 생산계약의 향후 수량을 고객이 확약하지 않고 주문 취소나 release 수정이 가능하다는 이유로, firm order가 없다고 판단한다고 설명했다. 공시 backlog는 고객 예상량과 수주 생산협약을 바탕으로 한 추정 미래 매출이었다. 이 사례의 공시상 backlog와 현재 기한이 지난 확정 작업지시는 같은 객체가 아니다. https://www.sec.gov/Archives/edgar/data/1043337/000114420419042091/filename1.htm

SEC 원문 검색 색인에서 이 본문을 확인했으나 해당 페이지 재열람은 cache miss였다. 확정 계약 전량과 예측 volume을 구분해야 한다는 점에 한하여 사용한다. Stoneridge의 최신 정책 또는 타 OEM의 실제 회계처리를 추정하지 않는다.

### 7.2 LD가 무조건 IAS 37 충당부채인가? 아니다

IFRS Interpretations Committee, *IFRIC Update September 2019*, Compensation for Delays or Cancellations (IFRS 15). 항공 운송 계약의 지연·취소 배상 사례에서 IFRS 15의 변동대가에 해당한다고 결정했다. 상품·서비스의 인도 지연에 대한 변동대가 예시인 IFRS 15 Illustrative Example 20도 언급한다. 반면 제품이 초래한 손해에 대한 별도 배상 의무는 IFRS 15 B33에서 IAS 37을 참조한다. 배상액으로 매출이 0 이하가 될 수 있는지에 대해서는 위원회가 판단하지 않았다고 명시한다. https://www.ifrs.org/news-and-events/updates/ifric/2019/ifric-update-september-2019/ ; 프로젝트 최종 상태 https://www.ifrs.org/projects/completed-projects/2019/compensation-for-delays-or-cancellations-ifrs-15/

이는 항공 서비스 특정 사실관계에 대한 최종 agenda decision이며 모든 자동차 공급 지연 배상을 매출 차감 처리하라는 규칙이 아니다. 그러나 일반 보고서의 IAS 37 인식 요건만으로 모든 지연 손해를 분류하려는 해석에 대한 중요한 제한이다.

| 기말 상태 | 현실에서 구별할 항목 | 우리 모형에 대한 의미 |
|---|---|---|
| 약속이 취소 가능한 미래 수량 | 미확정 예측/수주 잔액, 확정채무와 다름 | 수요 시나리오와 firm work order 분리 |
| 이미 발생한 약정지연 | 거래가격 변동대가인지 별도 의무인지 판단 | 시뮬레이션에 발생 exposure를 남기되 실제 회계과목과 동일시 금지 |
| 별도 제품 손해 배상 | 적용되는 회계 기준 및 의무의 발생 가능성·추정 가능성 확인 | 배상 원장과 실물손실 원장 분리 |
| 청구서가 아직 발행되지 않은 긴급운송 | 경제적으로 실제 자원소비가 발생했는지와 청구·회수 시점 구별 | invoice date가 아니라 물리 사건 및 비용 경계로 성과 집계 |

근거: 위 Stoneridge SEC 회신 및 IFRIC 2019 결정; 보조적으로 IAS 37 https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2022/issued/part-a/ias-37-provisions-contingent-liabilities-and-contingent-assets.pdf . 공개 자료에서 자동차 OEM별 기말 debit note 이전의 확정 provision, 실제 회수, 미납 작지당 회계 손실의 매칭 데이터: **not found**.

## 8. 보정 모델 자체의 반례와 검증 조건

### 8.1 누적 지각 비용이 보장하는 것과 보장하지 못하는 것

원래 작지가 전량완료 시 종료되고 중간 완료가 없다면, 정책 실행 결과를 바꾸지 않는 최소 평가 보정은 다음과 같다.

$$
L^H_j=r_jq_j[\min(C_j,H)-d_j]^+.
$$

같은 주문, 동일 수량·납기·단가, $d_j\le C_1\le H<C_2$이면

$$
L^H_j(C_2)-L^H_j(C_1)=r_jq_j(H-C_1)\ge0.
$$

따라서 **이미 발생한 지각만을 이유로 미완료가 완료보다 싸지는 현상**은 제거된다. 하지만 $C_1=H$이면 차이가 0이다. $C_1,C_2>H$이면 둘 다 같은 값을 갖는다. 이 식은 진짜 최종 지각 비용의 하한이며 최종 완료를 추정하지 않는다. $d_j=H$인 주문이 종료 순간 미완료이면 누적시간은 0이므로 별도 미완료 KPI 또는 미래 가치가 필요하다. 이 결론은 수학적 도출이며 Triple Point의 발생권리 보존과 Fisher et al.의 말단 가치 문제를 참고한 것이다. https://supremecourt.uk/uploads/uksc_2019_0074_judgment_b7f082b297.pdf ; https://doi.org/10.1287/mnsc.47.5.679.10485

부분 완료를 모델이 인정할 경우, $f_j(t)$를 승인된 누적 완성수량, $b_j(t)=q_j-f_j(t)$를 미완성 잔여량[개]이라 두고 다음 대안을 계산한다(실제 취소는 아래 분리).

$$
L_{\mathrm{area}}^H=\sum_j r_j\sum_{t=d_j}^{H-1} b_j(t).
$$

$t$ 시점 사건 처리 후 $[t,t+1)$ 동안의 잔여량을 사용하는 반열린 구간이다. 단가가 시간당이라면 각 틱에 $1/120$시간을 곱한다. 작지가 전량완료 때만 수량이 줄면 위 최소 보정식과 같다. **입고 부품의 수량을 최종 작지 완성량으로 오인하면 안 된다.** 공장 간 부품 배송은 생산에 필요한 조건이며 부품 입고 자체가 최종 제품의 납품 또는 작지 완료라는 근거는 없다(프로젝트 모델에서 도출한 경계 문제).

우리 판은 품목 재고에 lot ID가 없다는 내부 브리프의 제약이 있으므로, 물리적 lot 추적을 가장하지 않고 실제 작업완료 이벤트와 회계상 수량배분을 구분한다. 부분 수량 배분을 신뢰할 수 없다면 전량 기준 보정부터 시행한다.

### 8.2 OTIF가 늘고 누적 지각도 늘어나는 경우는 보정 후에도 존재한다

합성 예: 모든 주문의 수량 1, 단가 1, 납기 0, 종료 100. A의 두 완료시각은 1, 1로 정시율 0%, 누적 지각 2. B의 완료시각은 0, 10으로 정시율 50%, 누적 지각 10. 모든 주문이 완료되어 검열은 전혀 없다. 따라서 정시율 상승과 지각비용 상승만으로 장부 오류를 증명할 수 없다.

수량 가중치나 중요도까지 다르면 더 쉽게 발생한다. 전체 최적화에서 다른 주문·공장·트럭의 상태를 바꾸는 정책의 총비용을 동일한 한 주문의 단조성으로부터 추론할 수 없다. 이 예는 직접 계산한 반례이며 상용 모형이 다양한 비용을 교환하는 구조와 합치한다: https://learning.sap.com/courses/mastering-sap-ibp-for-response-and-supply-order-based-planning/overview-of-order-based-supply-optimizer_f58c618f-93a8-4bed-98ef-e6a80d894334

### 8.3 terminal penalty의 함정: 더 큰 값이 항상 더 정확하지 않다

$$
J_H=K_{\mathrm{running}}+L^H+V(S_H).
$$

$V(S_H)$에 남은 수요의 추가 지연, 아직 필요할 자원, 후속 공장손실, 트럭 및 재고 위치의 경제 가치를 반영할 수 있으나, 그 전체가 현재 $L^H$를 다시 포함하면 중복이다. $V(S_H)=p\sum_j b_j(H)$와 같이 단일 단가로 근사하면 작은 미래 손실과 큰 미래 손실의 구별이 사라진다. Fisher et al. (2001)의 제조 로트 연구도 모든 조건에서 가치 근사의 우월성을 보장한 것은 아니다. https://doi.org/10.1287/mnsc.47.5.679.10485 . SAP의 큰 비용에 대한 수치 경고도 참고한다. https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/93c6a8b1eecd4a158bf1df718efb06aa.html

실패할 수 있는 세 가지 종료 처리:

| 방식 | 실패 조건 | 검증 제안 |
|---|---|---|
| backlog area만 반영 | 막바지에 due가 된 주문과 아직 먼 납기 주문은 이미 발생한 비용이 작아 미래 차이가 사라짐 | 동일 원장 + 종료 잔여량·재고·트럭 상태 별도 보고 |
| 일정한 미납 terminal penalty | 비용이 실제 복구 손해보다 너무 높거나 낮음, 과거 지각을 중복 반영, 합법적 취소를 벌점으로 오인 | 단가 0부터 사전에 설정한 합리적 범위의 민감도, 순위 전환 지점 보고 |
| 신규 수요 차단 후 flush | 미래에도 계속 들어올 주문 경쟁과 교대·도크 제약이 달라져 평시 운영비를 과소/과대 추정; 불가능 주문이면 종료하지 않을 수 있음 | 평가 대상 cohort 고정, 정상 도착을 유지하는 continuation과 별도의 drain 테스트 비교; 연장 상한 및 미해결량 공개 |

이는 본 보고서의 설계 제안이며 이 세 방식의 TAKT 실험 결과는 **not found**. 특히 자동차 물류 분야에서 flush 보정 후 같은 15개 시드에 대해 기존 정책의 우열이 뒤집혔다는 직접 재현 논문은 **not found**.

### 8.4 취소를 완료로 위장하지 못하게 하는 보존식

고정된 due-cohort에 대해 $q_j=f_j(H)+b_j(H)+z_j(H)$로 관리한다. $f_j$는 전량 또는 부분 완성량, $b_j$는 유효한 미완성량, $z_j$는 정당한 취소·소멸량이다. 세 항목 모두 개 단위이고 상호 배타적이어야 한다. 다음 기간으로 넘길 주문에는 최초 due를 그대로 유지한다. 취소의 권한, 이유 및 대체구매 여부를 기록하고, 정책 자체가 임의로 취소하도록 허용하지 않는다. 취소 이전 누적된 지각은 지우지 않고 종료 이후에는 별도 계약/수요 규칙을 따른다. 근거: Kongsberg §5.2–5.3 및 Triple Point §86–91, Zipkin의 backorder/lost-sales 차이. https://www.kongsbergautomotive.com/globalassets/for-suppliers/documents-for-suppliers/purchasing-conditions--manuals---direct/general_purchasing_conditions_october_2023.pdf ; https://supremecourt.uk/uploads/uksc_2019_0074_judgment_b7f082b297.pdf ; https://doi.org/10.1287/opre.1070.0471

## 9. 기존 15쌍 실험으로 무엇을 반증할 수 있는가

### 9.1 행동을 바꾸지 않고 오류의 크기만 식별

기준 정책을 A, 빈 복귀 제거를 B, 시드를 $s$로 두고 기존 종료 스냅샷에서 $U_s^k=\sum_{j:C_{js}^k>H}r_jq_j(H-d_j)^+$를 재산정한다($k=A,B$). 완성 시 전체 수량을 인식하는 기존 규칙을 전제로 한다. 동일 이벤트 이력, 동일 다른 장부 항목이면 다음은 정확한 항등식이다.

$$
D_s^{\rm corrected}=D_s^{\rm old}+U_s^B-U_s^A,\qquad
D_s^{\rm old}=J_s^{B,\rm old}-J_s^{A,\rm old}.
$$

분모에 따라 % 변화는 보정된 기준 장부를 사용해 다시 구한다. 기존 % 수치에 미납 비용의 %를 기계적으로 더하면 안 된다.

| 관측되는 결과 | 판정 |
|---|---|
| $U^B-U^A$가 충분히 음수이고 평균 순위가 반전 | 동일 실행에 대해 기존 미납 누락이 신규 정책의 비용 우위 판단을 왜곡했음을 지지 |
| $U^B-U^A$가 거의 0 | 이번 비교의 평균 차이를 설명하는 주요 원인이 아닐 가능성; 구조적 결함은 여전히 존재 |
| $U^B-U^A$가 양수 | 누락으로 신규 정책이 오히려 유리했을 수 있음 |
| 보정 후에도 B 비용 증가 | 실제 trade-off 가능성; 장부 오류 수정과 복귀 정책 채택은 별도 판정 |
| 지각·총비용 짝별 구간이 여전히 0 포함 | 방향 불확실; 효과 0이라는 결론이 아님 |

위 표는 기존 paired comparison의 검증 설계이지 관측된 결과가 아니다. $U_s^k$의 실제 값, 수정된 평균·구간, largest-cost 씨드의 주문별 기여량: **not found**(원자료 미제공). 초기 overdue 주문이 있다면 관측창 이전 지각액과 관측창 내 증가액을 구별한다. 같은 원장 재채점과 수정 원장으로 행동을 다시 최적화한 실험은 별개로 시행해야 한다.

### 9.2 같은 seed라고 해서 항상 분산감소가 보장되지 않는다

Glasserman, Paul & Yao, David D. (1992), *Management Science* 38(6), 884–908, *Some Guidelines and Guarantees for Common Random Numbers*. 공통 난수(CRN)의 이점이 성립하는 조건으로 사건시간의 단조성·연속성 등을 분석했다. CRN의 모든 비교에서 효과가 보장된다는 주장을 뒷받침하지 않는다. https://doi.org/10.1287/mnsc.38.6.884

분산 항등식(자체 도출):

$$
\operatorname{Var}(J_B-J_A)=\operatorname{Var}(J_B)+\operatorname{Var}(J_A)-2\operatorname{Cov}(J_A,J_B).
$$

공분산이 음수라면 분산은 오히려 증가한다. 트럭 복귀 제거로 사건 순서가 달라지고 전역 난수 호출 순서가 달라졌다면 같은 seed를 넣었다고 주문별 수요·고장·이동 변동이 정확히 같은 상황은 아닐 수 있다. 이는 우리 모형에 대한 위험 가설이며 실제 난수 구현을 확인한 것은 아니다. 사전에 고정한 외생 이벤트 파일 또는 이벤트 종류와 ID별 난수 스트림을 권고한다.

Law, Averill M. (2023), *Design and Analysis of Simulation Experiments Using Three Simple Statistical Formulas*, Proceedings of the 2023 Winter Simulation Conference: 적절한 독립 반복 실험과 출력 분석을 강조한다. https://www.informs-sim.org/wsc23papers/124.pdf . 15개 독립 시드 짝의 차이 $D_s$가 대략 정규이고 짝 간 독립이라는 가정 아래 평균 차이의 95% t 구간은

$$
\bar D \pm t_{0.975,14}\frac{s_D}{\sqrt{15}},\quad
s_D^2=\frac{1}{14}\sum_{s=1}^{15}(D_s-\bar D)^2.
$$

$D_s$의 단위는 비용단위 또는 %p 등 해당 metric의 단위이며 틱별 데이터를 독립 반복으로 세면 안 된다. 신뢰구간이 0을 포함해도 동등성은 입증하지 않는다. 경제적 허용 한계는 실험 전에 정하고, 기존 15쌍은 진단용으로 유지하며 보정된 평가와 정책 선택은 새로운 미사용 시드로 확인하는 것을 제안한다. OTIF 증가와 비용 증가가 한 시드에서 역상관했다는 사용자 설명은 원자료 없이는 상관계수·불확실성·원인 모두 판단할 수 없다.

### 9.3 재현 가능한 최소 acceptance test

아래는 자료를 얻어 검증해야 하는 테스트 제안이며 실행 완료했다고 주장하지 않는다.

| ID | 합성 입력 / 고정 조건 | 요구 결과 |
|---|---|---|
| T1 | $H=100,d=80,q=10,r=1$, 완료 99 또는 101 | old 190/0, corrected 190/200 |
| T2 | 납기 전 완료, 납기와 동일 시각 완료, 종료와 동일 시각 완료 | 첫 두 경우 0; 종료 완료/미완료의 이미 경과한 지각 값 동일 |
| T3 | 100개 overdue, 1일 후 40개 완료, 추가 하루 동안 잔여 60 | 부분인식 방식 160개·일; 전량 기준 방식과 다름을 명시 |
| T4 | valid cancellation, supplier-caused cancellation, due 수정 | 상태 구분, 기발생 지각 보존, 최초 due 기준 서비스 실패 추적 |
| T5 | 같은 공장에 동시에 부족 품목 2종 | 물리적 정지 1틱 중복 없음; 귀책 원장 별도 |
| T6 | 예정 생산 없음/대체 생산 가능 | 부품 미납 KPI는 남고 실제 정지 손실은 0일 수 있음 |
| T7 | 종료 직전 트럭 출발, 다음 틱에 입고 | 실행 중 운송비와 terminal 상태 구분; 다음 판에서 동일 지각 재계상 금지 |
| T8 | 기존 15개 각 시드 A/B의 스냅샷으로 재채점 | 위 항등식 일치, 기존 trajectory·정시율 불변, 원장 차이의 원인 추적 |
| T9 | 동일 cohort 여러 평가 종료 H 및 별도 continuation | 순위 전환점 공개, 단순 horizon 증가로 승자 선택 금지 |
| T10 | 큰 terminal rate 및 강제 완납이 물리적으로 불가 | 수치·실행가능성 경고, 미납 상태와 금액 공개, 가짜 완료 금지 |

출처 및 설계 근거: Triple Point 판결, SAP KBA/Optimizer Parameters, CMR, Fisher et al., Glasserman & Yao. 각각 위 URL을 참조한다. T1–T3은 자체 수학 예제다.

## 10. 조사에서 확인하지 못한 것, 적용 한계, 결론

- 자동차 OEM별 실제 line-down invoice와 실제 지급액, 면제·협상·청구 취소의 실측 분포, 계약당 정확한 USD/min·EUR/h·KRW/h의 산업 대표값: **not found**.
- 우리 5개 판에 해당하는 OEM/공장별 latest scorecard의 데이터 extract, VDA/MMOG/LE의 무료 공개 원문에서 정확한 cut-off denominator, Walmart의 현행 공식 원문 및 미수령 PO 처리: **not found**.
- SAP KBA의 로그인 뒤 원인과 해결절차, Kinaxis/Blue Yonder/o9의 독립 재현 실패와 완전한 비용·미납 종단 수식: **not found**.
- 이와 동일한 자동차 물류 시뮬레이터에서 완료-시점 지각 비용을 사용한 논문의 명시적 재현 실패 및 수정 전후 paired estimate: **not found**. 근접한 제조 말단 효과, lost-sales 정책의 부정 결과 및 실제 계약 해석 분쟁을 확인했다.
- 일부 PDF는 텍스트를 열어 확인했으나 페이지 이미지 재조회가 cache miss였고, 일부 동적 SAP Help 및 SEC 페이지는 검색 색인의 본문을 이용했다. 대법원 판결 해당 페이지는 이미지와 텍스트 모두 확인했다. 논문 Fisher/Zipkin은 출판사 초록 및 메타데이터 범위에 한해 결론을 인용했다. 체계적 문헌고찰이나 유료 원문 전수검색을 수행한 것은 아니다.
- 이 보고서는 개별 계약의 법률 의견이나 공장별 회계 감사가 아니다. 의사결정용 장부, 실제 회계, 법적 책임은 별도 계층으로 가정했다. 사내 코드를 읽어 동작을 재현한 것이 아니며 신규 정책 채택, 단가 확정, 판정 계약 변경은 하지 않았다.

**최종 비판 판정:** 미완료를 0으로 만드는 기존 산식은 잘못된 경제적 유인을 가진다는 결론이 유지된다. 다만 고쳐야 하는 것은 이미 생긴 지각을 숨기는 행위이지, 모든 주문에 무조건 실제 USD 손실을 발생시키거나 비용이 얼마든지 공급하게 만드는 것이 아니다. 실물 피해의 계측, 계약상 청구 가능성, 서비스 실패, 이미 경과한 지각, 미래 상태가치를 분리한 후 기존 정책과 신규 정책을 독립된 판정 절차로 비교해야 한다.

## 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 우리 사례에 대한 권고 | 지지 또는 반증 근거(URL) |
|---|---|
| 기존 실행 이력을 고정하고 열린 작지의 기발생 지각을 재채점한다. 완료하지 않았다는 이유로 이미 발생한 비용을 지우지 않는다. | Triple Point (2021) §81, §§86–95: https://supremecourt.uk/uploads/uksc_2019_0074_judgment_b7f082b297.pdf |
| 실제 라인 정지·귀책·법적 배상 상한·네트워크 내부 이전을 분리한다. 공장별 검증 없는 요율 이식 금지. | ArtiFlex (2024): https://artiflexmfg.com/wp-content/uploads/sites/381/2024/02/ISP.00.01-Supplier-Quality-Manual-20240125.pdf ; CMR (1956): https://www.unidroit.org/instruments/transport/cmr-1956/ |
| 긴급운송 총액/증분/회수 및 횟수를 따로 기록한다. 정시율 개선을 경제적 개선으로 자동 판정하지 않는다. | Methode 10-Q (2022): https://www.sec.gov/Archives/edgar/data/65270/000156459022008408/mei-10q_20220129.htm ; Autoliv 10-K (2024): https://www.sec.gov/Archives/edgar/data/1034670/000095017025023852/alv-20241231.htm |
| due cohort 분모를 고정하고 받은 것만의 OTD와 과거 미납량·수량가중 성과를 따로 보고한다. | Kongsberg (2015): https://www.kongsbergautomotive.com/globalassets/productsservices/for-suppliers/supplier_logistics_manual_february_2015.pdf ; Oracle: https://docs.oracle.com/cd/A60725_05/html/comnls/us/po/supths04.htm ; TPA/McKinsey (2019): https://www.mckinsey.com/capabilities/operations/our-insights/defining-on-time-in-full-in-the-consumer-sector |
| 단일 거대 미납 penalty를 바로 채택하지 않는다. 서비스 필수 조건과 연성 비용, 시간창, 우선순위 및 실행가능성을 분리한다. | SAP KBA: https://userapps.support.sap.com/sap/support/knowledge/en/3349848 ; https://userapps.support.sap.com/sap/support/knowledge/en/3334628 ; https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/c1fb60cb1e9c49d99ada277ae57e9e6c/93c6a8b1eecd4a158bf1df718efb06aa.html ; Google: https://developers.google.com/optimization/routing/penalties |
| 누적비용과 미래 상태가치를 분리하고 취소·lost sales·backorder의 의미를 먼저 확정한다. | Fisher, Ramdas & Zheng (2001): https://doi.org/10.1287/mnsc.47.5.679.10485 ; Zipkin (2008): https://doi.org/10.1287/opre.1070.0471 ; Kongsberg (2023): https://www.kongsbergautomotive.com/globalassets/for-suppliers/documents-for-suppliers/purchasing-conditions--manuals---direct/general_purchasing_conditions_october_2023.pdf |
| 회계와 최적화 원장을 같다고 보지 않는다. 손해의 법적 성격 및 실제 회수를 별도 검토한다. | IFRIC (2019): https://www.ifrs.org/news-and-events/updates/ifric/2019/ifric-update-september-2019/ ; Stoneridge (2019): https://www.sec.gov/Archives/edgar/data/1043337/000114420419042091/filename1.htm |
| 신규 복귀 정책 판정은 수정 원장으로 독립된 seed 검증 후 결정한다. 기존 15쌍은 원인 진단에 우선 사용한다. | Glasserman & Yao (1992): https://doi.org/10.1287/mnsc.38.6.884 ; Law (2023): https://www.informs-sim.org/wsc23papers/124.pdf |

