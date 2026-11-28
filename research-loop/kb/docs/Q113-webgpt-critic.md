---
id: Q113-webgpt-critic
question_id: Q113
domain: logistics
source: webgpt-critic
title: 유한 지평 시뮬레이션의 끝 효과 — 열린 주문 · 재공 · 기말 재고를 장부에 넣는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q113 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한기간 장부의 종료효과 교정이 실패하는 조건: 반증, 재현 연구 및 적대적 검증 계약

조사일: 2026-11-29. 딥리서치 미사용. 기존 일반 조사 Q113을 GitHub에서 직접 읽고, 그 보고서가 권고한 방법의 성립 조건과 실패 증거를 따로 조사했다. 기준 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md (열람한 blob SHA: 4e45a22bbb6251abdcff0b8f77bd96b738b752b2). 일반적인 방법 설명은 반복하지 않고, 기존 문헌은 반대 결과를 직접 확인할 필요가 있는 경우에만 재사용했다.

## 0. 요약: 누락을 고치는 것과 새로운 목적함수를 만드는 것은 다르다

**결론: 현행 완료 시점 지각비의 누락은 수학적으로 교정 가능하다. 그러나 그 교정 뒤에 얹는 기말 가치, 추가 실행, 예열 삭제, 미완료 패널티의 정당성은 별개의 가설이다.** 미완료라는 이유로 이미 발생한 지각 비용을 소멸시키면 안 되지만, 기말에 미완료라는 사실만으로 모든 작업의 즉시 완료나 모든 부품의 재고 보충을 강제하는 것도 옳지 않다.

| 근거 등급 | 반대 증거 / 실패 조건 | TAKT에 대한 판정 |
|---|---|---|
| 확립된 항등식 | 동일한 미래 의무가 남아 있는데 기존 장부는 늦게 완료한 주문보다 아예 완료하지 않은 주문의 지각비를 작게 계산할 수 있다. 반대로 H까지 지각 발생액만으로 H 이후 손실까지 알 수는 없다. | 발생분 교정은 필수; 미래 비용 추정은 별도 승인 |
| 직접적인 후속 재현·비판 | 기말재고 가치평가(EIV)가 다른 로트 크기 계획법보다 우수하다는 주장은 정보 비대칭을 통제하면 약해지고 일부 수요 조건에서 역전된다. van den Heuvel & Wagelmans (2005), Operations Research Letters, https://doi.org/10.1016/j.orl.2004.10.001 | 동일 예측 정보의 단순 기준법 없이는 종료모형 우수성 인정 금지 |
| 조건부 수치 결과 | 길어진 계획기간이 제한된 계산시간 안에서 오히려 성능을 낮출 수 있다. Ben Ahmed 외 (2022), ITOR, https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 | 계산 예산 고정 시험과 장기 평가 시험 분리 |
| 직접적인 방법 실패 | 자동 예열 추정은 강한 자기상관, 짧은 기록, 특정 초기 과도형태에서 실패한다. Hoad, Robinson & Davies (2008), WSC, https://informs-sim.org/wsc08papers/063.pdf | 8.6일 기록에서 자동 삭제 금지; 초기 상태별 별도 시험 |
| 타 분야의 직접적인 실패 구조 | 인위적 절단과 실제 종결을 동일하게 처리하면 목적함수와 상태 정보가 혼동된다. Pardo 외 (2018), ICML, https://proceedings.mlr.press/v80/pardo18a.html | 평가 종료와 물리적 영업 종료를 분리 |
| 프로젝트용 수학적 반례 | 선형 재고 크레딧, 잘못된 공통 후속 정책, 중복 패널티, 강제 drain, 납기 이전 주문 패널티가 순위를 뒤집을 수 있다. | 아래 합성 반례를 단위·통합시험으로 등록 |
| 미확인 | 실제 여섯 자동차 지역에 대해 어떤 종료보정이 현장 실비용 순위를 보존하는지 비교한 독립 반복 연구, 원시 데이터, 보편 단가 | not found |

프로젝트 전제: 사용자 요청 및 00-PROJECT-BRIEF.md(2026-11-28, 내부 AI 작성 요약; 외부 공개 URL: not found). Leipzig 판은 24,780틱(틱당 30초), 약 8.604일이다. 내부 요약의 빈 복귀 제거 시험은 29대·15짝에서 OTIF +3.06%p [2.07, 4.11], 총비용 +3.27% [-2.31, 8.82]로 보고되었다. 이는 잠정 내부 측정이며, 정책의 순위가 종료장부 교정으로 실제 역전된다는 증거가 아니다. 실제 코드, 작지 원장 및 실차 자료는 이번 조사에서 열람하지 않았다.

검색 범위: ending inventory valuation replication, rolling horizon counterexample, terminal reward truncation, Little's law finite-time edge effects, warm-up estimation failure, salvage value bias, forecast model misspecification, common random numbers guarantees, optimizer's curse, open benchmark implementation. 학술 논문 및 원문 코드 우선. 체계적 문헌고찰이나 메타분석은 아니며, 검색된 반례가 업계 전체 발생 빈도를 나타내지 않는다. 이하 계산 예제는 명시적으로 합성한 반례이며 출판된 자동차 공장 측정치가 아니다.

## 1. (a) 반증할 대상: 실제 종결, 관측 절단, 의사결정 예측기간의 혼동

### 1.1 세 가지 서로 다른 목적

Pardo, F., Tavakoli, A., Levdik, V., Kormushev, P. (2018), “Time Limits in Reinforcement Learning”, Proceedings of the 35th International Conference on Machine Learning, PMLR 80:4045–4054. §2–3, 특히 §2.1의 Last Moment 문제와 §3의 partial-episode bootstrapping. 원문 HTML: https://proceedings.mlr.press/v80/pardo18a.html ; PDF: https://proceedings.mlr.press/v80/pardo18a/pardo18a.pdf .

이 논문은 시간 제한이 과제 본체에 포함되는지, 계속되는 과제를 실험상 잘라낸 것인지를 구분하지 않을 때 잘못된 가치 추정 및 정책 학습이 생기는 구조를 보인다. 실제 유한 과제에서는 남은 시간이 상태 정보이며, 인위적 절단에서는 이후 상태의 가치를 0으로 지우는 것이 오류다. 두 경우는 반대 처리가 필요하다. RL 제어 사례의 근거이며, TAKT의 배차정책이 RL이어야 한다는 뜻은 아니다.

TAKT에서 검정할 대상(제안):

| 기호 / 평가 목적 | 실제 정보와 경계 | 잘못된 해석 |
|---|---|---|
| H: 실험 관측 경계(틱) | 계속 운영 중의 외생적 채점 종료 | H 이후 비용과 작업이 물리적으로 없어짐 |
| L: 배차 결정의 예측기간(틱) | 시점 t까지 공개된 예측·주문 정보만 사용 | 미래 실제 주문, 교통, 난수 실현값을 미리 알고 최적화 |
| K: 종료 상태 평가 추가 기간(틱) | 관측된 H 상태에서 이후 운영을 별도 평가 | K를 정답 길이로 가정하고 H+K에서 같은 누락을 반복 |
| 실제 폐쇄 T | 예정된 계약 종료·영업 중단, 남은 시간과 처분 의무를 모델링 | 계속 운영 가치를 무조건 부과 |

기본 가정은 H가 인위적인 관측 절단이라는 것이다. 8.6일이 실제 고객 계약 만료나 폐쇄라면 결론이 달라진다. H 이후 납품 의무도 없고 정산할 폐기·취소·약정 비용도 정말 없다면 0인 종료비용은 정당할 수 있다. 반대로 폐쇄하더라도 남은 계약상 의무는 별도 비용이다. 특정 OEM 계약상 종료 조건: not found. 위 구분의 방법론 근거: https://proceedings.mlr.press/v80/pardo18a.html .

### 1.2 정보 제약이 없으면 종료 보정의 효과가 과대평가된다

시점 t의 실제 사용 가능 정보 집합을 \(\mathcal F_t\)라 한다. 정책은 \(a_t=\pi_t(\mathcal F_t)\)이고, 외생 미래 실현값 \(\xi_{t+1:H+K}\)은 평가자만 사후 관측한다. 미래 주문 계획이 실제로 공개되어 있으면 그 계획은 \(\mathcal F_t\)에 포함되지만, 공개 계획과 실제 확정 수요가 일치한다는 보장은 별도로 검증한다.

반증 실험의 네 팔은 미래 정보의 사용 권한을 다음과 같이 엄격히 분리한다.

- A0: 발생주의 장부 + 현재 공개 정보만 사용하는 기존 배차.
- A1: A0와 동일한 정보 + 단순 수요 연장/단순 종료근사.
- A2: A0와 동일한 정보 + 학습한 복잡 종료근사.
- X: 미래 실제 난수를 미리 쓰는 완전정보 상한/진단 팔. 실제 정책 후보로 채택하지 않는다.

이 설계의 직접 근거는 정보의 비대칭을 통제한 van den Heuvel & Wagelmans (2005) 재현 연구다. https://doi.org/10.1016/j.orl.2004.10.001 . 미래가 같다는 것과 미래가 정책에 관측된다는 것은 다르다.

## 2. (b) 미완료 작지 교정의 한계: 언제 반대 결론이 성립하는가

### 2.1 발생액은 식별되지만 미래 지각은 식별되지 않는다

작지 i의 불변 납기 \(d_i\)(틱), 완전 완료시각 \(C_i\)(틱), 수량 \(q_i\)(개), 지각단가 \(p_i\)(비용단위/개/틱), 가중치 \(w_i=q_ip_i\)(비용단위/틱), \(x^+=\max(x,0)\). 현재 프로젝트와 같은 전량완료 계약에서 이미 발생한 기간 내 지각비는 다음과 같다.

$$
A_i(a,b)=w_i[(\min(C_i,b)-d_i)^+-(\min(C_i,a)-d_i)^+].
$$

미완료이면 계산상 \(\min(C_i,b)=b\)로 둔다. 이는 완료 기반 가중 지각 정의의 구간 차분 항등식이다. 전량 납품 전 부분 수량을 지각 가중치에서 빼는 것은 다른 계약이며 이 조사에서 임의로 변경하지 않는다. 정의 및 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md ; J. E. Beasley, OR-Library, https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

H까지 같은 관측 경로를 갖고 \(C_i=H+1\) 또는 \(C_i=H+10^6\)인 두 가능한 미래를 생각한다. 두 경로의 H까지 비용은 동일하지만 \(d_i\le H\), \(w_i>0\)이면 미래 지각비 차이는 \(999999w_i\)이다. 그러므로 H 시점까지의 작지 상태를 똑같이 관측했다고 하더라도, 이후 서비스 과정 또는 비용 상한에 관한 가정 없이는 미래 생애 지각 비용을 정확히 식별하거나 유한한 상한을 보증할 수 없다. 이것은 본 보고서의 구성적 반례다. 우측 검열의 정의 참고: https://itl.nist.gov/div898/handbook/apr/section1/apr131.htm .

특히 \(d_i>H\)인 미완료 주문에 일괄 벌금을 부과하면 미래에 정상적으로 제시간에 납품할 주문도 벌한다. 반대로 \(d_i=H\)이며 H 경계에 완료되지 않은 건은 발생 지각 시간이 0이더라도 사용자가 정한 OTIF에서는 이미 미정시다. 비용과 서비스 지표는 서로 다른 수학적 객체다.

### 2.2 지각 교정 후에도 연기하는 것이 경제적으로 정당한 경우

합성 사례. 비용단위, H=100, 납기 d=105, w=2. 나머지 의무는 같다. 조기 직송의 증분비 80, 다음날 통합 운송의 증분비 10이라고 설정한다.

| 팔 | 완료 틱 | 운송 증분비 | 생애 지각비 | 합계 |
|---|---:|---:|---:|---:|
| A 즉시 직송 | 100 | 80 | 0 | 80 |
| B 정상 통합 | 104 | 10 | 0 | 10 |
| C 늦은 통합 | 110 | 10 | 10 | 20 |

B는 아무런 납기 위반 없이 70을 절약한다. 일괄 기말 미완료 벌금 M=100을 붙이면 B와 C를 과잉 처벌해 A를 인위적으로 선택할 수 있다. C의 서비스 계약이 허용된다면 비용만으로는 역시 A보다 싸다. 그러나 C는 납기 실패이므로 해당 서비스 제약이 별도로 판정해야 한다. 모든 수치는 위 정의로 계산한 합성 반례이며 외부 측정값이 아니다. 참조 정의: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html .

**따라서 반증 대상은 연기 자체가 아니다.** 같은 의무·서비스 조건·미래비용을 유지한 상태에서 지출이 단지 H 바깥으로 밀려났다는 이유로 이익처럼 보이는 경우다. 이를 검정하기 위해 합법적 통합 운송 팔도 포함해야 한다. 모든 미완료를 더 강하게 벌하는 방법이 이 팔에서 실패하면 반려한다.

### 2.3 OTIF 개선이 지각비 개선을 함의하지 않는다

고정 외생 납기 코호트 \(\mathcal D_H=\{i:0<d_i\le H\}\), \(OTIF=\sum_{i\in\mathcal D_H}1(C_i\le d_i)/|\mathcal D_H|\). 프로젝트 내부 정의(실제 OEM의 단일 표준이라는 증거: not found).

합성 사례: 두 작지의 납기가 10, 가중치가 각각 1과 100, H=30.

| 정책 | C1 | C2 | OTIF | 완전 지각비 |
|---|---:|---:|---:|---:|
| A | 11 | 11 | 0% | 101 |
| B | 10 | 20 | 50% | 1,000 |

모든 작지가 H 이전에 완료되어 검열이 전혀 없다. 그런데 B가 정시율은 높고 가중 지각비는 크다. 이는 장부 결함의 증거가 아니라 가중치와 지각 길이의 차이다. Q113 일반 조사에서 제기한 기존 빈 복귀 제거의 결과도 미완료 누락분을 확인하기 전에는 동일 구조를 배제할 수 없다.

초기 미납의 구간 경계를 맞추었다고 할 때 짝 j에서 비용 차이를 \(D_j=J^B_j-J^A_j\)로 두면

$$
D_j^{accrued}=D_j^{old}+O^B_j-O^A_j,\qquad
O^\pi_j=\sum_{i:C_i^\pi>H}w_i(H-d_i)^+ .
$$

위 식은 일반 조사의 항등식을 사용한 진단이다. \(O^B_j>O^A_j\)일 수도 있으므로 후보 정책의 평가가 교정으로 더 나빠질 수 있다. 원시 O, 공분산, 수량·납기·가중치의 교차표: not found. 내부 15짝에서 이 항을 먼저 추출하기 전에는 방향을 주장하지 않는다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md .

### 2.4 평균 WIP/처리율로 생애 지각을 대신 추정하는 오류

Kim, S.-H. & Whitt, W. (2013), “Statistical Analysis with Little’s Law”, Operations Research 61(4):1030–1045, §2 및 §3.4. DOI https://doi.org/10.1287/opre.2013.1193 ; 저자 제공 원문 https://www.columbia.edu/~ww2040/4615S15/Kim_W_LL_OR.pdf .

이 연구는 관측창 시작과 끝이 비어 있지 않을 때 통상적인 유한기간 재공·도착률·완료시간 평균 사이에 경계 오차가 생김을 보인다. 콜센터 사례 Table 3에서 관측 간격 3, 30, 300분에 따른 두 대기시간 추정량의 평균 상대오차 크기가 각각 약 20.3%, 5.6%, 0.5%로 보고되었다(원문 텍스트 추출상 소수점 표기가 일부 깨져 있어 본문의 서술과 함께 판독; PDF 화면 캡처는 캐시 실패). 평균 체류시간은 약 3.4분인 해당 사례에 한한다. 자동차 물류의 경계 오차 범위로 해석하지 않는다.

다음은 동일한 면적 논리를 TAKT용으로 도출한 식이다. \(N(t)\): 시점 t 시스템 내 작지 수, \(r_i\): 발행시각, \(C_i\): 완료시각. \(\int_0^H N(t)dt\) 단위는 작지·틱이다.

$$
\int_0^H N(t)\,dt=\sum_i[\min(C_i,H)-\max(r_i,0)]^+.
$$

합은 관측창에 체류한 모든 작지의 기여를 포함한다. 완료된 작지의 평균 생애시간만 따로 구한 값이나, H의 재공수 하나를 H까지의 완료율로 나눈 값은 일반적으로 이 면적과 동일하지 않다.

합성 사례: H=10, 작지 2건 모두 r=0. 한 건 C=1, 다른 건 C=20. 완료건 평균 체류시간은 1틱, 기간 내 체류 면적은 11 작지·틱이다. 2건 기준 제한 체류시간 평균은 5.5틱, 최종 생애 평균은 10.5틱. 세 통계량은 서로 다르다. 종료 보정에서 단순 평균 리드타임으로 미완료를 무차별 대체하면 이 구조를 숨긴다.

후속 연구 Kim & Whitt (2013), “Estimating Waiting Times with the Time-Varying Little’s Law”, Probability in the Engineering and Informational Sciences 27:471–506, https://doi.org/10.1017/S0269964813000223 , 시간 변동 도착률 및 긴 서비스시간에서 단순 비율 추정의 편향을 분석했다. 프로젝트의 교대·납기 집중·운전 휴식 때문에 평균률 하나로 미래 완료를 추정하는 것은 검증할 가설이지, 표준식의 자동 적용이 아니다.

## 3. (b,c) 기말 재고가치와 예측: 실제 재현 연구가 부정한 주장

### 3.1 EIV의 우수성은 정보가 같을 때도 유지되는가?

**가장 직접적인 반대 문헌.** Wilco van den Heuvel, Albert P. M. Wagelmans (2002), “A Note on Ending Inventory Valuation in Multiperiod Production Scheduling”, Tinbergen Institute Discussion Paper 02-067/4. 공개 전문: https://www.econstor.eu/bitstream/10419/85985/1/02067.pdf . 후속 게재 논문 (2005), “A comparison of methods for lot-sizing in a rolling horizon environment”, Operations Research Letters 33(5):486–496, https://doi.org/10.1016/j.orl.2004.10.001 ; 기관 저장소 https://repub.eur.nl/pub/14395 .

2002년 전문과 2005년 게재판 초록을 확인했다. 게재판 전문 다운로드는 캐시/접근 실패로 not found; 아래 세부 수치와 원문 오류 지적은 **2002년 공개 재현 원고**의 Table 1, Table 3, §2.1에서 취했다. 2005년 최종 표가 동일하다고 가정하지 않는다.

재현 대상인 Fisher, Ramdas & Zheng (2001), Management Science 47(5):679–692, https://doi.org/10.1287/mnsc.47.5.679.10485 는 EIV(ending inventory valuation)를 제안했다. 후속 연구는 EIV와 전통적 WW(Wagner–Whitin), SM(Silver–Meal)뿐 아니라 동일한 미래 기대수요를 WW에 제공한 EWW(extended Wagner–Whitin)도 비교했다. 본질적으로 미래 정보가 없는 기준법과 미래 정보가 있는 보정법의 비교가 방법 자체의 개선을 과대평가할 수 있다는 반론이다.

수치 재현의 조건: 실제 모형 기간 n=300, 단기 계획기간 T=2–20기간, 각 파라미터 설정에서 8개의 합성 인스턴스, 평균 비용의 최적해 대비 % 초과. 정규 수요의 평균 100, 표준편차 0, 10, 22, 43; 셋업비 800, 기간당 단위 보유비 1. 계절 사례의 진폭 a=20,40,60,80, 주기 12, 평균 100, 표준편차 10. 출처: 위 2002년 원문 §2 및 표.

$$
EOQ=\sqrt{2KD/h},\quad
gap=100(J-J^*)/J^*.
$$

\(K\): 셋업 비용(비용단위), \(D\): 기간당 수요(개/기간), \(h\): 단위 보유비(비용단위/개/기간), EOQ는 개, \(J^*>0\)는 전체 기간의 최적 비용, gap은 %. 위 조건에서 EOQ=400개, 평균 생산 주기는 4기간이다.

| 원문 조건 | WW gap (%) | EIV gap (%) | EWW gap (%) | 반대 결과 |
|---|---:|---:|---:|---|
| 일정 수요, T=2 | 28.57 | 0.00 | 0.00 | 정보가 같은 단순법도 EIV의 성과 재현 |
| 일정 수요, T=4 | 0.00 | 0.00 | 0.00 | 교정항의 추가 이익 없음 |
| 일정 수요, T=5 | 2.86 | 0.00 | 0.00 | T=4보다 긴 WW가 더 나쁨 |
| 일정 수요, T=6 | 4.76 | 0.00 | 0.00 | 계획기간의 단조 개선 실패 |
| 정상 수요, σ=10, T=3 | 5.30 | 15.58 | 12.24 | 두 확장법 모두 기존 WW보다 악화 |
| 계절 수요, a=80, T=3 | 14.89 | 17.99 | 4.34 | EIV 악화, EWW 크게 개선 |
| 계절 수요, a=80, T=6 | 2.92 | 2.43 | 0.88 | EWW가 EIV보다 개선 |

출처: van den Heuvel & Wagelmans (2002), Table 1, Table 3, https://www.econstor.eu/bitstream/10419/85985/1/02067.pdf . 각 수치는 원문 평균 초과 비용의 선택된 셀이다. 효과크기의 통계 신뢰구간 및 원 인스턴스 원시 파일: not found. WW의 최적해 동률 선택 규칙이 달라지면 결과가 달라질 수 있음을 저자도 지적했다. 이 표는 자동차 물류 효과크기의 범위가 아니다.

**보고된 재현 실패의 구체성.** 저자들은 원 연구가 일정 수요의 WW에 대해 T>3에서 오차가 없다고 제시한 결과를 반박한다. 4기간 주문주기의 비용은 1400/4=350이고, T=5에서 1800/5=360이 되어 초과 비용이 생긴다. T=6에서 3기간씩 계획하면 1100/3≈366.67이다. 해당 구현의 동률 선택은 첫 생산량의 기간을 가능한 짧게 선택한다. 따라서 더 긴 계획기간을 쓰고 매번 그 기간의 최적해를 구하더라도 장기 결과가 단조 개선한다는 결론은 성립하지 않는다. 원문 §2.1: https://www.econstor.eu/bitstream/10419/85985/1/02067.pdf .

TAKT 적용: 학습한 기말가치의 성능과 단순하게 다음 교대·납기별 소요량을 추가한 정책의 성능을 **동일한 공개 정보, 동일한 미래 시나리오 수, 동일한 계산 한도**에서 비교한다. 단순법과 동률이면 복잡한 보정의 추가 가치가 아직 입증되지 않은 것이다. 수요의 시점 정보를 평균으로 압축할 때 계절·교대·납기 파동이 제거되는지도 별도로 시험한다.

### 3.2 복잡한 확률 예측과 더 긴 계획기간이 오히려 손해일 수 있다

Alexandre Forel, Martin Grunow (2023; online 2022), “Dynamic stochastic lot sizing with forecast evolution in rolling-horizon planning”, Production and Operations Management 32(2):449–468. DOI https://doi.org/10.1111/poms.13881 ; 전문 https://mediatum.ub.tum.de/doc/1707579/document.pdf .

이 논문은 갱신되는 예측을 무시한 확률 모형이 단순 결정론적 기준법 대비 비용을 줄이지 못하고, 승법형 forecast evolution 모형이 오지정된 경우 결정론적 기준보다 악화될 수 있음을 보고한다. 반면 적절한 예측 갱신 모형에서는 평균 약 14% 비용 절감이 보고되었다. 이는 아무 확률 모형이나 붙인다는 것과 실제 정보를 적절히 모델링한다는 것이 다름을 보여 준다. 산업 사례는 농업용 화학제품 6개 제품군, 4년 월별 기록, 계획기간 8개월, 보유비 0.04–0.1 비용단위/제품 단위/월, backlog 단가는 보유비의 15배, 셋업비 15 비용단위로 설정된 경우다. 승법형 실패의 자동차용 정량 범위: not found. 자료: https://onlinelibrary.wiley.com/doi/10.1111/poms.13881 ; https://mediatum.ub.tum.de/doc/1707579/document.pdf .

기존 일반 조사가 인용한 Ben Ahmed, M., Okoronkwo, O. L., Okoronkwo, E. C., Hvattum, L. M. (2022), International Transactions in Operational Research 29(5):2995–3030의 **반대 결과**를 별도로 확인했다. “Long-term effects of short planning horizons for inventory routing problems”, §5.4–5.6, https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 .

| 원문 결과 | 왜 일반화가 실패하는가 |
|---|---|
| 독점 가격결정 모형에서 시뮬레이션의 50%는 개별 IRP들을 모두 30분 이내에 최적이라고 증명하지 못했고 가장 어려운 경우 평균 dual bound gap이 최대 62%에 이르렀다. | 긴 계획기간은 탐색 시간 제한과 결합되면 짧은 계획기간보다 실현 결과가 나을 보장이 없다. |
| lost sales 허용 모형이 비용 최소화 모형보다 동등 이상인 경우는 72회 중 47회였다. | 선택지를 추가하면 개별 수학모형에서는 약한 우위를 기대할 수 있지만 롤링 실행에서는 그렇지 않다. |
| 논문이 대조한 단일 계획시점 연구의 이익 개선 최대치(고객 5/10명)는 283%/96%였으나 장기 시뮬레이션에서는 더 적절한 규모로 각각 15% 미만/8% 미만을 제시했다. | 단기 계획의 계산 이득을 장기 실현 이득으로 과대 해석할 수 있다. |

위 수치는 저자의 해당 비교·정의에서의 보고값이다. dual bound gap은 최적성 증명과 관련된 지표이지 실차 비용 증가율이 아니다. 원문은 https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 . 현재 TAKT의 30초 틱 및 실제 배차 실행시간에 직접 전이하지 않는다.

장부 교정의 평가와 배차 탐색에 그 교정을 사용하는 평가를 분리해야 한다. 동일 경로의 재채점에서 종료값 계산시간이 길어지는 것은 장부 비교 비용 문제이고, 실제 배차가 그 값을 사용하는 상황에서 계산시간 때문에 조치를 늦추거나 후보를 줄이는 것은 운영정책의 비용이다. 둘을 혼동하면 장부 방법의 이익을 평가하기 어렵다. 기준: 위 ITOR 연구의 계산 예산과 계획기간 상호작용.

## 4. (b) 재고·WIP·운송·salvage 근사에 대한 구성적 반례

다음 반례는 프로젝트의 물류 제약 및 비용 정의로 직접 구성했다. 모든 숫자는 합성값이다. 실제 자동차 부품 원가, 잔존가치 및 모델 파라미터는 not found.

### 4.1 가산형 기말가치는 조립의 보완성을 표현하지 못한다

부품 A와 B 각 1개가 배치 하나에 필요하고, 다음 교대에 배치 1개만 요구된다고 하자. 다른 제약은 고정한다. 재고 상태 \((x_A,x_B)\)의 단순 가치는 \(v_Ax_A+v_Bx_B\)이고 조립 가능 배치수는 \(\min(x_A,x_B,1)\). 한 배치를 제때 생산하면 정지비 100을 회피한다고 설정했다.

| H 상태 | A | B | 단순 크레딧 (각 10) | 가능한 배치 | 후속 정지비 회피 |
|---|---:|---:|---:|---:|---:|
| S1 | 2 | 0 | 20 | 0 | 0 |
| S2 | 1 | 1 | 20 | 1 | 100 |
| S3 | 0 | 2 | 20 | 0 | 0 |

이 표는 내부 BOM 배치 규칙(내부 00-PROJECT-BRIEF.md, 공개 URL not found)에서 도출했다. \((0,0),(1,0),(0,1),(1,1)\)의 값을 가산형 \(f(x_A)+g(x_B)\)로 모두 정확히 표현할 수 없음은 다음 교차차분으로 확인된다.

$$
V(1,1)-V(1,0)-V(0,1)+V(0,0)=100\ne 0.
$$

가산형에서는 항상 0이다. 즉 좋은 회귀 MAE만으로 구조적 오류가 해결되지 않는다. 다음 교대의 조립 가능성·동시 도착·공용 부품 경합이 반드시 시험 대상이어야 한다. 기존 일반 조사 §3.4도 BOM 상호작용을 경고했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md . 이 보고서는 위 교차차분을 **가산 근사의 기각 테스트**로 추가한다.

WIP·운송에도 동일한 문제가 있다. 같은 수량이어도 A는 완제품이면서 현장에 있고 B는 다음 납기 이후에야 도착한다면 즉시 가치는 다르다. 단지 잔존 WIP의 완료율 80% 같은 숫자가 같아도 잔여 공정 능력, 재작업, 차량 휴식 및 하역 대기에 따라 실제 완료 가능성이 달라진다. 이 반례는 프로젝트의 시간·장소·자원 제약을 따른 것이며 해당 상태별 실측 계수: not found.

### 4.2 선형 salvage 크레딧은 재고 쌓기 전략에 악용된다

종료 상태 재고 \(I_H\)(개), 종료 단위 크레딧 \(s\)(비용단위/개), 장부에 포함된 증분 입고·운송·보유 원가 \(c\)(비용단위/개)를 생각하자. 필요량을 초과해 H 직전에 \(x\)개를 쌓을 때 다른 미래 효과가 0이면, 선형 종료 크레딧 적용 후 비용 차이는

$$
\Delta J=(c-s)x.
$$

\(s>c\)일 때 재고를 더 쌓을수록 성과가 좋아진다. 무제한 구매·적치가 허용된 단순 모형에서는 하방 무한대까지 가능하고, 용량 제한이 있으면 상한까지 쌓는 동기가 생긴다. 실제 미래 수요가 0이면 본래의 경제적 절감이 아니다. 특히 물류 장부에서 구매원가를 계상하지 않으면서 구매원가 수준의 크레딧을 차감할 때 이 문제가 생길 수 있다. 순수 대수 반례이며, 기존 장부에 구매원가가 없다는 코드 확인은 not found.

또한 실제 처분 상황에서도 수량 전체에 동일 단가가 항상 타당하지는 않다. 예시: 처분 가능한 첫 10개는 개당 5, 나머지는 폐기비 개당 2. 총 순처분 가치

$$
S(x)=5\min(x,10)-2(x-10)^+.
$$

x=20에서 실제 순처분 가치 30이지만, 선형 크레딧 5x는 100으로 평가한다. 크레딧 차이 70은 합성 계산이다. 이 문제와 관련된 이론적 반대 증거로 Wager, S. & de Treville, S. (2013), “Constant Salvage Value Models: A Source of Systematic Bias in Predicting the Value of Lead-Time Reduction”, SSRN working paper, https://ssrn.com/abstract=2202422 가 있다. 초록은 초과재고량에 따라 처분가치가 달라질 수 있는데 상수로 고정하면 리드타임 단축 가치를 과소평가하는 결과를 주장한다. 동료심사 최종 판본 및 자동차 인바운드 실증: not found. 이를 본 프로젝트에 대한 검증된 효과크기로 인용하지 않는다.

2026년 관련 후속 working paper: Lauri Saarinen, Hao-Chun Chuang, Bo Li, Suzanne de Treville (2026), “Misvaluing Time: Salvage Modeling and Lead-Time Decisions”, SSRN, https://ssrn.com/abstract=6830899 . 역시 초과재고량 의존 잔존가치 문제를 제기한다. 두 원고의 독립적인 재현 여부·최종 심사 결과: not found. 초록만 확인했으며, 근거 등급은 동료심사 연구보다 낮다.

**실제 폐쇄에서의 예외:** 확정 구매계약, 처분 시장, 판매 용량, 가격, 폐기비 및 자산 인식 범위가 실제로 주어져 있다면 선형 또는 구간별 처분가치는 정당할 수 있다. 단순 비용 계정에 실제로 없는 현금 유입을 만들어서는 안 된다. 재무회계 NRV와 운영의 증분가치를 구분해야 한다는 기존 조사의 근거: IFRS IAS 2, https://www.ifrs.org/issued-standards/list-of-standards/ias-2-inventories/ .

### 4.3 종료 상태 제약은 경우에 따라 불가능하거나 바람직한 재고 감소를 벌한다

고정 목표 \(I_{nk}(H)\ge I^*_{nk}\)를 강제하면 목표가 미래 필요량보다 큰 경우 정상적인 소진까지 손해가 된다. 합성 반례: H 이후 품목 A에 대한 모든 발주가 외생적으로 종료되고 이미 보유한 A의 처분은 비용을 발생시킨다. A를 H 이전 정상 조립에 사용한 팔은 재고 0, 쓰지 않은 팔은 재고 10이다. 재고 10 복원 요구는 전자를 벌한다. 반대로 H 이후 확정 수요가 존재하고 공급이 막힌 경우는 기준 재고의 정당성이 강하다.

또 다른 합성 예: H 이전 남은 자재 수송 가능량이 2개인데 불가피한 확정 수요가 3개, 기말 하한이 1개라면 초기 재고가 0인 한 세 조건을 동시에 만족할 수 없다. 실제 수요 불이행/제약 위반과 단순 종료근사 위반을 분리하고, 불가능한 목표를 강제한 결과를 정책 실패로 전가하지 말아야 한다. 비용이 아니라 절대 물리·안전 조건인 경우에는 별도 실행가능성 제약으로 유지한다.

근거의 범위: Charles 외 (2022), EJOR 302(1):203–220, 용량·셋업·기말 상하한 모형 https://doi.org/10.1016/j.ejor.2021.12.017 . 위 두 반례는 프로젝트용 논리 시험이며, 저자들이 이 특정 자동차 사례를 시험했다는 뜻이 아니다.

## 5. (b) 후속 실행(cool-down, drain, rollout)이 정답이라는 가설의 반례

### 5.1 공통 후속 정책은 인계 가치이지 각 정책의 계속 운영 가치가 아니다

H까지 비용을 \(J_H^\pi\), H 상태를 \(s_H^\pi\), H 이후 K틱 동안 \(\rho\)를 적용한 비용의 조건부 기댓값을 \(F_K^\rho(s)\)라고 하자(모두 비용단위). 비교 대상은

$$
D_\rho = J_H^B-J_H^A+F_K^\rho(s_H^B)-F_K^\rho(s_H^A).
$$

각자의 정책을 유지한 경우의 차이는

$$
D_{self} = J_H^B-J_H^A+F_K^B(s_H^B)-F_K^A(s_H^A).
$$

두 수식이 같아야 할 이유는 없다. 기존 일반 조사가 권고한 공통 후속 정책은 첫 번째 질문에 적합하다. 반례(합성 비용):

| H 이전 정책 | H 비용 | 공통 기준 정책 rho 후속 비용 | 자신의 정책 지속 후속 비용 | 공통 인계 총계 | 자기 지속 총계 |
|---|---:|---:|---:|---:|---:|
| A | 100 | 20 | 20 | 120 | 120 |
| B | 90 | 60 | 5 | 150 | 95 |

공통 정책을 쓰면 A 우세, 정책 자체를 계속하면 B 우세다. B가 자신의 후속 경로·트럭 위치·보충 계획을 활용할 수 있는 상태를 남겼는데, rho가 그것을 활용하지 못하는 경우를 추상화했다. 반대로 B가 만든 상태가 기준 운영팀으로 인계할 때 실제로 불리하다면 공통 정책의 결과가 목적에 맞다.

근거: 일반 유한기간 가치함수의 정의 및 실제 시간 제한과 인위적 절단 구분, https://proceedings.mlr.press/v80/pardo18a.html ; 기존 Q113의 공통 정책 정의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md . 이 수치 예는 직접 구성했다. 동일 OEM 판에서 공통 인계 비용과 정책 지속 비용의 실증 차이: not found.

후속 정책 두 개 이상으로 교차 평가하는 행렬을 저장하라. 기준 배차, 후보 배차, 단순 재고 기준법 중 적법하게 적용 가능한 정책을 H 이후 양쪽 상태에 동일하게 적용한다. 공통 후속 정책을 후보 결과가 좋게 나올 때까지 바꿔서는 안 된다.

### 5.2 고정 K의 순위가 안정해 보여도 충분하다는 보장이 없다

종료 후 동일한 기간 K를 실행하더라도 먼 미래의 납기·공급 중단·정비 의무가 K 바깥에 있으면 오류가 남는다. 합성 반례: \(K=10,20,40\)에서 B의 누적 이익이 모두 5이며, K=41에 B가 남긴 부족 부품 때문에 100의 정지 비용이 발생한다. 이후 이익은 -95가 된다. 세 길이에서 순위가 같았다는 것이 증명은 아니다.

보수적인 비교(본 연구 제안): \(R_A,R_B\)를 후속 평가 끝에 남은 추가 비용이라고 하고, 각 정책에 독립적으로 유효한 구간 \([l_A,u_A],[l_B,u_B]\)가 있다면

$$
D_{final}\in[D_K+l_B-u_A,\ D_K+u_B-l_A].
$$

\(D_K\)는 H+K까지 비용 차이, 모든 항의 단위는 비용단위. 이 구간이 0 또는 기존 경제 승인 마진의 양쪽을 포함하면 결정 보류. 예를 들어 관측 비용 차이 -10, A 잔여 [0,3], B 잔여 [0,20]이면 최종 차이는 [-13,10]이므로 승자가 확정되지 않는다. 이 구간식은 가정한 상하한의 산술 결과이며, 실제 유효한 상한이 존재함을 가정하지 않는다. 무한 지속 backlog에 대한 유한 상한: not found.

후속 비용은 음수가 될 수도 있다(실제 매각 크레딧, 비용 회피 기준의 차감 등). 따라서 비음수 조건을 검증하지 않고 H+K의 비용이 항상 전체 비용의 하한이라고 해석하지 않는다. 평균 차이의 안정성과 상태 의무의 해소는 각각 다른 검사다.

### 5.3 drain은 수요를 멈추므로 실제 다음 교대의 혼잡을 없앨 수 있다

고정 대상 코호트 \(\mathcal C\)를 모두 완료할 때까지 신규 외생 주문을 받지 않는 drain을 생각하자. 이 방식은 폐쇄된 유한 주문집합의 생애 완료 비용을 묻는다면 적절하다. 그러나 계속 운영 평가에서 새로 들어오는 고정 주문의 경쟁을 제거하면 재고·도크·차량의 미래 가치를 바꾼다. 이 차이는 기존 일반 보고서도 지적했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md .

본 연구의 추가 반례:

- 같은 납기 2개와 같은 트럭 한 대. A는 기존 주문을 H 이전 완료하고 다음 교대 수요에 맞는 부품을 남긴다. B는 기존 주문이 미완료이고 미래 재고도 없다. H 이후 신규 수요를 0으로 만드는 drain에서는 B가 남은 주문만 한 번에 처리할 수 있다. 실제 수요가 계속되면 그 운송과 새 수요가 경합한다. 따라서 drain은 미래 부족 비용의 상한도 하한도 일반적으로 보장하지 않는다.
- 공장·차량의 고정 시간비 \(f=10\) 비용단위/틱, A drain 길이 1틱, B 2틱, 실제 계속운영 평가에서는 둘 다 2틱 운영. 변동비가 동일하다고 하면 drain 총액은 A=10, B=20이고 계속운영 고정비는 A=B=20이다. 차이 10은 코호트 drain 회계 범위에서만 정당하며 계속운영의 증분 절감으로 해석하면 안 된다.
- H에 남은 대상 주문이 영구 교착에 빠지면 drain 종료시각은 유한하지 않다. 계산 시간 상한에 도달한 실행을 버리면 성공한 반복만 평가하는 선택 문제가 생긴다. 미해결 건과 실행 실패를 분모에서 빼지 않고 별도 기각 상태로 기록한다.

방법론 비교 근거: Pardo 외 (2018), 실제 종료와 인위적 시간 제한의 구분 https://proceedings.mlr.press/v80/pardo18a.html ; Kim & Whitt (2013), 유한 관측창 경계에서 달라지는 체류시간 지표 https://doi.org/10.1287/opre.2013.1193 . 위 세 예의 비용과 사건은 합성 시험 설계다.

## 6. (b,c) warm-up을 길게 하면 정확해진다는 통념의 반례

### 6.1 평균이 안정될 때까지 기다리는 것과 추정오차 최소화는 다르다

Winfried Grassmann (2011), “Rethinking the Initialization Bias Problem in Steady-State Discrete Event Simulation”, Proceedings of the 2011 Winter Simulation Conference, pp.593–601, https://www.informs-sim.org/wsc11papers/053.pdf .

동 논문은 연속시간 마르코프 대기행렬의 결정적 수치계산으로 초기화 편향과 분산을 함께 비교했다. M/M/1/10, 도착률 0.8, 서비스율 1, 총 관측 길이 T=1000이라는 원문 예에서 과도 평균이 평형값의 90%/95%에 이르는 시각은 각각 23.6/31.9다. 그러나 예열 0에서 MSE는 0.171, 예열 25에서는 0.177로 오히려 나빠졌다. §2, Fig.1 및 본문. 원문 시간은 해당 모형의 시간 단위이며 TAKT 틱으로 환산할 근거는 없다.

$$
\widehat m_b={1\over T-b}\int_b^T R(t)\,dt,\quad
MSE(b)=(E[\widehat m_b]-m)^2+Var(\widehat m_b).
$$

\(R(t)\): 대기행렬 내 개수, \(m\): 정상상태 기대개수, \(b\): 삭제할 예열 길이, \(T\): 전체 실행 길이. MSE는 개수의 제곱 단위다. 데이터 일부를 버리면 편향 감소와 표본 정보 감소가 상충할 수 있다. 위 사례는 0이 최적인 조건도 있음을 보여주며, 초기화가 항상 불필요하다는 뜻은 아니다.

TAKT는 실제로 8.6일 성과를 평가하는 실험인지, 정상상태 평균을 추정하는 실험인지 먼저 구분한다. 시작 상황 자체가 평가 대상인 공급 차질 복구판에서 초기 비용을 삭제하면 estimand(추정 대상)를 바꾼다.

### 6.2 자동 예열 선정도 실패할 수 있다

Kathryn Hoad, Stewart Robinson, Ruth Davies (2008), “Automating Warm-up Length Estimation”, Proceedings of the 2008 Winter Simulation Conference, https://informs-sim.org/wsc08papers/063.pdf . 후속 학술지판 (2010), Journal of the Operational Research Society 61:1389–1403, https://doi.org/10.1057/jors.2009.87 .

2008 원문에서 초기 구간 추정 자동화 후보를 비교한 결과, 일부 방법은 절단점을 지속적으로 과소 추정했으며 Euclidean distance 방법은 다수의 경우 결과를 내지 못해 제외했다. MSER-5는 전체적으로 유망했지만, 201,600회 중 7.4%가 저자의 실패 기준 \(\widehat L>n/2\)를 충족했고, 그 실패의 88% 이상이 높은 자기상관의 ARMA(5,5) 자료에서 나왔다. 원문 §5–6. 여기서 n은 데이터 길이, \(\widehat L\)은 추정 절단 위치. 이 값은 실제 공장의 실패율이 아니라 연구의 합성 시계열·실패 정의 하의 결과다. 원문 https://informs-sim.org/wsc08papers/063.pdf .

MSER 계열의 목적을 본 보고서 표기로 쓰면, \(Z_j\)를 연속 관측 다섯 개의 배치 평균, m을 완전 배치 수, k를 제거할 선행 배치 수라 하여

$$
\widehat k=\arg\min_{0\le k<m}
{1\over(m-k)^2}\sum_{j=k+1}^m(Z_j-\bar Z_k)^2,\qquad
\bar Z_k={1\over m-k}\sum_{j=k+1}^m Z_j.
$$

실제 구현은 마지막 극소수 배치가 선택되지 않도록 검색 범위를 제한해야 한다. \(k\)는 배치 수, 원시 데이터 절단은 대략 5k 관측에 대응, 위 목적값 단위는 Z의 제곱. 이 식은 개념상의 MSER-5이며 논문 구현 전체를 복제한 것이 아니다. 원문 위 URL. 정확한 알고리즘과 데이터의 재현 코드를 실행한 것은 아니다.

자동 선정의 반증 시험: 트럭의 휴식·교대 주기, 지각 주문의 장기 체류, 도크 포화 등에서 비용 신호 자기상관이 높은 판과 실제 수요 이동이 있는 판을 포함한다. 평탄해 보이는 신호의 평균만으로 삭제 길이를 고정하지 않는다. 정상상태가 아닌 실제 운영전환을 단지 예열로 간주해 제거하는 것은 별도의 오류다.

### 6.3 동일 초기 스냅샷과 정책별 예열도 서로 다른 평가다

동일 시작 상태에서 A→B로 바꾸는 비용의 차이가 관심사라면 같은 스냅샷에서 분기하고 전환 비용을 채점한다. 각 정책의 장기 운용 상태가 관심사라면 정책별로 안정화한 초기 상태의 분포가 다를 수 있다.

합성 예: 처음 한 기간에 B가 새 운용을 위해 100의 위치 재편성 비용을 지불하고 이후 매 기간 10을 절약, A는 이 비용과 절감이 없다. 5기간 전환 평가에서는 B가 50 더 비싸다. 하지만 전환 직후 비용을 제거한 이후의 반복운영 평균에서는 B가 기간당 10 더 싸다. 두 결론은 모순이 아니다. 어느 시작 상태와 비용 범위를 평가하는지를 바꾸었기 때문이다.

예열 시각을 정책별로 자동 결정하고 유리한 기간만 비교하면 외생 수요 및 초기 의무의 비교 범위까지 달라질 수 있다. 예열 때문에 발생한 과거의 지각비는 비용 계정에서만 분리할 수 있으며, 미완료 주문·운송 중 화물·휴식 의무까지 초기화하면 다른 물리 실험이 된다. 방법론 근거: Hoad 외 (2008) 첫 페이지의 초기 WIP 사례와 Grassmann (2011)의 정상상태 추정 조건, https://informs-sim.org/wsc08papers/063.pdf ; https://www.informs-sim.org/wsc11papers/053.pdf . 이 사례의 수치는 가상이다.

## 7. (b,c) 비교 통계가 보정 실패를 가릴 수 있는 조건

### 7.1 공통난수는 공정성의 충분조건도 분산 감소의 보증도 아니다

Paul Glasserman, David D. Yao (1992), “Some Guidelines and Guarantees for Common Random Numbers”, Management Science 38(6):884–908. 원문 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

CRN의 이점은 비용 사이에 만들어진 양의 의존성 및 사건 시각의 단조성·연속성과 같은 조건과 관련되며, 모든 모형에서 자동으로 분산 감소를 보증하지 않는다. 두 팔의 \(X,Y\)를 비용으로 두면

$$
Var(X-Y)=Var(X)+Var(Y)-2Cov(X,Y).
$$

합성 반례: 외생 사건 U가 0/1 동일 확률. A 비용 X=100U, B 비용 Y=100(1-U). 각 비용 평균 50, 분산 2500, 공분산 -2500. 공통난수로 짝 차이를 계산하면 분산 10000, 독립 비교에서는 5000이다. 평균 차이는 두 방식 모두 0이다. 공통난수가 분산을 2배로 늘린 경우다. 이는 식의 계산 예이며 실제 TAKT 공분산: not found.

동일 시드에서 같은 난수값을 다른 사건에 사용하면 의미 있는 짝 대응이 깨질 수 있다. 외생 주문·수요·교통 등 사건별 공통 입력을 고정하되 정책이 만들어낸 내생 사건의 개수 차이는 보존하고, 난수 스트림의 키 및 주변분포를 검증한다. 비용 짝 차이의 표본 분산과 비공유 난수 진단 실험을 비교한다. 분산이 감소하지 않는다는 이유만으로 짝 차이 평균이 편향되었다고 결론 내리지는 않는다.

### 7.2 종단계수 탐색과 동일 시드 반복의 선택 편향

James E. Smith, Robert L. Winkler (2006), “The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis”, Management Science 52(3):311–322, https://doi.org/10.1287/mnsc.1050.0451 . 이 논문의 핵심은 개별 가치 추정치가 편향되지 않았더라도 그 중 최선의 추정치를 선택하는 과정 자체가 사후 기대성과를 과대평가할 수 있다는 것이다.

합성 사례: 실제 비용이 동일한 두 종료가치 후보의 추정 오차가 독립적으로 ±10, 각각 확률 1/2. 추정 비용이 낮은 것을 채택하면 선택된 오차의 기대값은

$$
E[\min(e_1,e_2)]=(-10)(3/4)+10(1/4)=-5.
$$

개별 후보의 평균 오차는 0이지만 최선이라고 고른 결과는 평균 5 비용단위만큼 과도하게 낙관적이다. 따라서 여러 terminal multiplier, K, 예열 길이, 후속 정책을 동일 시드로 탐색한 뒤 가장 좋은 결과를 같은 시드에서 재보고하는 것은 독립 검증이 아니다. 계산 예는 본 연구의 도출이다.

기존 15짝 결과의 원시 데이터로 종료 보정값을 보정할 수 있으나, 채택 검증에는 재사용하지 않는다. 종료모형 평가용 마진·비용/OTIF 판정 계약의 구체 수치: not found(내부 실제 계약 확인 필요). 개발에 사용한 모든 시드·판·변형을 기록해야 한다.

## 8. (c,d) 근거 수치의 전이 한계 및 공개 반증 자료

### 8.1 수치의 해석

| 출판 결과 / 실험 범위 | 직접 전이하지 못하는 이유 | URL |
|---|---|---|
| EIV 재현: T=2–20, n=300, 8인스턴스/설정, 정상 수요 σ=0–43, 계절 진폭 20–80; 일부 조건 EIV의 gap 17.99%, EWW 4.34% | 단순 생산계획의 수요와 비용 구조, 완전정보가 아닌 기대수요의 이용 조건. 트럭 법규/복수 공장/BOM 없음 | https://www.econstor.eu/bitstream/10419/85985/1/02067.pdf |
| 예측 진화 연구: 비용 절감 평균 약 14%라는 결과와 예측 무시 확률모형의 무효 결과 및 오지정 승법형의 악화 | 월별 화학제품 계획과 30초 자동차 물류의 시간척도 및 물리 과정이 다름 | https://doi.org/10.1111/poms.13881 |
| IRP 제한시간: 30분, 최적성 미증명 50%의 시뮬레이션, 최대 평균 gap 62% | 최적성 gap은 비용 개선율이 아니고 가격설정 문제가 포함된 모형 | https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 |
| Little's Law: 간격 3/30/300분에 약 20.3/5.6/0.5% 평균 상대오차 | 콜센터 체류시간 분포와 경계 구조에 의존 | https://www.columbia.edu/~ww2040/4615S15/Kim_W_LL_OR.pdf |
| MSER-5: 7.4%/201,600회, 실패 중 88% 이상이 강한 자기상관 자료 | 실패 기준이 데이터의 절반 이상 삭제; 합성 데이터 실험이며 실제 예열 길이 표준 아님 | https://informs-sim.org/wsc08papers/063.pdf |
| M/M/1/10: 예열 0의 MSE 0.171 대 예열 25의 0.177, T=1000 | 정상상태 기대값 추정; 8.6일 전환 성과와 다른 문제 | https://www.informs-sim.org/wsc11papers/053.pdf |
| 해당 여섯 자동차 지역의 종료비용 계수·살베지율·적정 후속 길이·예열 길이·미납 처리 계약의 실증 범위 | not found | 내부 운영/계약/실험 로그 필요 |

### 8.2 기존 일반 조사에 없는 공개 재현 자원

| 자료 | 재현 목적 | 접근·라이선스 및 제한 |
|---|---|---|
| van den Heuvel & Wagelmans (2002) 재현 원고 | 표의 WW/EIV/EWW 조건과 동률 선택 반례 재구현 | 공개 열람, EconStor 이용 고지상 개인·학술 용도 저장/복사 허용, 별도 공개/상업 재배포 허가는 확인 필요. 원본 생성 코드 및 인스턴스 파일: not found. https://www.econstor.eu/bitstream/10419/85985/1/02067.pdf |
| DynMMFE, Forel & Grunow | 예측 오지정 및 합성 실험 재현. Julia 1.6.0; run_repeated_simulations_synthetic_data.jl, 용량/상관 민감도 스크립트 | 공개 코드, LICENSE.md를 직접 확인한 결과 CC BY-NC-SA 4.0. 상업 프로젝트로 직접 통합하기 전에 별도 허가 검토. 산업 원시 기록의 공개 다운로드: not found. https://github.com/alexforel/DynMMFE ; https://github.com/alexforel/DynMMFE/blob/main/LICENSE.md ; https://creativecommons.org/licenses/by-nc-sa/4.0/ |
| Gymnasium의 시간 제한 가이드 (v0.26.3) | termination/truncation을 동일 done으로 처리하는 잘못된 구현의 최소 대조 | 공개 코드 MIT, 저작권·허가 고지 유지. https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ ; https://github.com/Farama-Foundation/Gymnasium/blob/main/LICENSE |
| OR-Gym, Hubbs, Perez, Sarwar, Sahinidis, Grossmann & Wassick (2020), arXiv:2008.06319 (preprint) | backlog와 lost sales의 다른 계약, pipeline 상태가 있는 다단계 단일품목 모형의 경계 시험 | 공개 저장소 MIT 표기. 실제 OEM 데이터 아님, 구형 Gym API의 의존성 확인 필요. https://arxiv.org/abs/2008.06319 ; https://github.com/hubbs5/or-gym ; https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py |
| Hoad 외 (2008) 및 Grassmann (2011) | 명시된 합성 시계열과 대기행렬 예의 예열 실패 재현 | WSC 공개 전문 열람. 원본 난수·모든 합성 데이터·재배포 가능한 코드 라이선스: not found. https://informs-sim.org/wsc08papers/063.pdf ; https://www.informs-sim.org/wsc11papers/053.pdf |

OR-Gym 소스 감사에서 확인한 점: 단일품목 다단계 환경의 재고 I, 운송 중 T, 미충족 주문 B/LS를 별도로 저장하고, 기간별 이익 P 계산 후 period >= num_periods 조건으로 done을 반환한다. 이 종료 경로에서 별도의 미래 상태가치 정산은 확인하지 못했다. 기간별 미충족 수량 비용이 있으므로 TAKT의 완료시점 부과 버그와 같지는 않다. 코드의 유한기간 계약에 맞다면 종료는 의도된 구현이고, 계속 운영 비용의 검증된 해답으로 그대로 옮기면 안 된다. 원문 코드: https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . 이 오픈소스를 실제 실행하거나 수치 벤치마크를 재현하지는 않았다.

Gymnasium의 경우 공식 문서는 과거의 단일 done 플래그가 서로 다른 종료를 구분하지 못하므로, 실제 종결 여부로 다음 상태 가치의 사용 여부를 판단하도록 설명한다. TAKT가 RL 환경을 도입할 필요는 없지만 ended_by=observation_cutoff | physical_shutdown | completed_cohort | failure 같은 명시적 종료 사유와 미결 상태를 보존하는 테스트에 활용할 수 있다. https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ .

## 9. (e) 기존 일반 조사를 보강하는 재현 가능한 반증 시험

### 9.1 실험 계약: 기존 기준판 유지, 실패할 수 있는 조건 명시

다음은 연구자가 제안하는 검증 설계이며 실제 TAKT 실행 결과가 아니다.

- 기준판 A: EU-LEIPZIG, 기존 강제 빈 복귀 기준 배차, 29대, 24,780틱, 기존 물리/법규/교대/주문 정의 유지.
- 후보판 B: 빈 복귀 제거/머무름 정책. 기존 15짝은 개발·재채점으로 분류.
- 기존 일반 조사에 지정된 새 Leipzig 개발 시드 10001–10030, 독립 평가 20001–20030, Škoda 판 외 검증 30001–30030을 우선 그대로 사용한다. 과거 실행으로 노출되었다면 실제 평가 전에 미사용 범위를 새로 봉인한다. Mikawa 또는 Asan의 부품 보완성·수요 변경 판은 추가 검증 대상으로만 지정한다. 30은 제안된 반복 수이지 충분한 검정력 보증이 아니다.
- 모든 팔은 기존 비용율과 고정 외생 원장, 원래 due·수량·취소사유·난수 키, 차량/도크/부품 예약의 시작 상태를 사용한다. 평가장부 수정으로 정책의 행동이 바뀌면 안 되는 1단계는 shadow scoring으로 실행한다.
- 종료 경계는 H 시각의 완료 사건을 포함하고 비용 간격 [0,H)를 집계하는 방식으로 우선 제안한다. 실제 엔진 규약이 다르면 먼저 수정 없이 경계 규약을 기록한다. 평가 목적에 따라 장부 버전을 분리한다.
- 경제적 허용 마진 \(\epsilon\), OTIF 한계, 법규·교착 기준은 기존 판정 계약에서 가져온다. 사용자 미승인 새 단가나 정답 문턱을 만들지 않는다. 마진 수치 및 사용 시드 이력: not found.

이 기준판 및 시드의 선택은 내부 브리프와 기존 Q113의 제안을 이어받았다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md . 추가로 아래에서는 보정이 지나쳐 좋은 정책을 탈락시키는 경우도 반증한다.

### 9.2 독립적인 합성 반례 스크립트

다음 Python 3 표준 라이브러리 코드의 값은 앞 절의 합성 반례와 동일한 대수 계산이다. 이 스크립트는 엔진이나 비용율을 변경하지 않으며, 실제 프로젝트 테스트에 대응하는 최소 검증 계약이다. source: 본 연구의 반례 도출, 가중지각 정의 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; 정보 및 절단의 구분 https://proceedings.mlr.press/v80/pardo18a.html .

~~~python
def late(d, c, w):
    return w * max(c - d, 0)

def accrued(d, c, w, H):
    return w * max(min(c, H) - d, 0)

# A. 절단에 가려진 미래 비용의 비식별성
H, d, w = 100, 80, 20
assert accrued(d, 101, w, H) == accrued(d, 120, w, H) == 400
assert late(d, 101, w) == 420
assert late(d, 120, w) == 800

# B. 정상적인 통합 운송을 벌하면 안 된다
early = 80 + late(105, 100, 2)
consolidated = 10 + late(105, 104, 2)
assert consolidated < early
assert consolidated + 100 > early  # 무차별 종료 패널티는 역전

# C. 모든 주문을 완료해도 OTIF와 가중 지각은 반대 방향
A, B = (11, 11), (10, 20)
weights = (1, 100)
def total_late(cs):
    return sum(late(10, c, w) for c, w in zip(cs, weights))
def otif(cs):
    return sum(c <= 10 for c in cs) / len(cs)
assert otif(B) > otif(A)
assert total_late(B) == 1000 > total_late(A) == 101

# D. BOM 보완성: 가산형 근사 불가능
def value(a, b):
    return 100 * min(a, b, 1)
assert value(2, 0) == 0
assert value(1, 1) == 100
assert value(1, 1) - value(1, 0) - value(0, 1) + value(0, 0) == 100

# E. 선형 salvage 악용 및 과잉 가치
def actual_salvage(x):
    return 5 * min(x, 10) - 2 * max(x - 10, 0)
assert actual_salvage(20) == 30
assert 5 * 20 - actual_salvage(20) == 70
assert (2 - 5) * 20 == -60  # 수요 없는 재고 쌓기가 이익처럼 보임

# F. 공통 인계 정책에 따른 순위 역전
assert 90 + 60 > 100 + 20
assert 90 + 5 < 100 + 20

# G. 잔여 비용이 남아 있으므로 최종 순위 불확정
D, lA, uA, lB, uB = -10, 0, 3, 0, 20
assert (D + lB - uA, D + uB - lA) == (-13, 10)

# H. 동일 시드의 음의 공분산 진단
X, Y = (0, 100), (100, 0)
var_crn = sum((x-y)**2 for x,y in zip(X,Y)) / 2
var_independent = sum((x-y)**2 for x in X for y in Y) / 4
assert var_crn == 10000 and var_independent == 5000

# I. 선택 편향
assert sum(min(x,y) for x in (-10,10) for y in (-10,10))/4 == -5
~~~

이 코드는 외부 의존성이 없는 합성 산술 검증 코드다. 이번 조사에서 실제 실행 및 엔진에 연결한 테스트는 수행하지 않았다. TypeScript 판에 이식할 때 실제 사건 우선순위·부동소수 오차·부분 인도·취소 계약을 별도 검사한다.

### 9.3 단계별 기각 기준: 나쁜 정책뿐 아니라 좋은 정책도 보호

| 검증 ID | 대조 조건 | 관측할 결과 | 실패/무효화 판정 |
|---|---|---|---|
| C1 | 동일 이벤트 로그, legacy 대 accrued | 작지별 H까지 발생액, 완료 여부, 초기 이월 | 동일 경로에 대한 항등식 불일치 또는 발생비 이중 부과 |
| C2 | H 직전에 완료를 1틱 미루는 팔 및 더 늦게 미루는 팔 | 과거 비용, 미래 비용, 동일 서비스 조건 | 경제적으로 불리한 단순 연기 팔을 이익으로 평가하면 실패 |
| C3 | 납기 이후가 아닌 정상 통합 운송 팔 | 원래 due 보존, 전체 비용과 OTIF | 실제 비용 절감·서비스 준수 팔이 미완료 벌금 때문에 탈락하면 종료 근사 실패 |
| C4 | 재고 \((2,0),(1,1),(0,2)\), 동일 수량·비용, 미래 BOM 수요 | 가능한 배치, 납기 전 가용성, 후속 정지비 | 필요 부품의 보완성이 반영되지 않는데 값 근사를 일반화하면 실패 |
| C5 | 미래 수요 0, 한계 크레딧 증분비보다 큰 상태 | 말기 보충량, 한계비용, 순처분/보유 범위 | 불필요한 적치를 성과로 인정하면 실패 |
| C6 | 후속 정책 rho를 A/B 각각으로 교차 적용, 그리고 각자 지속 | 공통 인계 차이와 계속 운영 차이 | 실험 목적을 명시하지 않고 어느 결과만 선택해 결론 내리면 무효 |
| C7 | 다음 교대 수요 계속 vs drain; 장기 교착·고정비 포함 | 신규 수요 경합, 잔여 의무, 고정비, 실패율 | drain 완료 사례만 남겨 비교하거나 계속운영 비용과 동일시하면 실패 |
| C8 | 동일 스냅샷 전환 vs 정책별 예열·대표상태, 비용 삭제 전후 | 초기 전환 비용, 미납/화물 이월, 교대별 KPI | 시작 과도응답이 평가 목표인데 삭제하거나 물리 상태를 리셋하면 무효 |
| C9 | A0/A1/A2에 동일 시점별 미래 예측, 계산 예산 동일 | 평가 비용 및 결정 소요시간, 실제 주문 정보 사용 이력 | 미래 실현값 접근, 다른 계산예산, 동률 기준 미고정 시 비교 무효 |
| C10 | 미사용 시드·판, 외생 사건 해시 동일 | 절대 비용 짝 차이, OTIF 및 잔여 의무, 추정 오차 구간 | 보류판에서 명백한 순위 역전, 마진 초과, 미해결/법규 위반 증가 |

이 표는 위 반례를 엔진 실험으로 번역한 제안이다. 문헌 근거: EIV 후속 재현 https://doi.org/10.1016/j.orl.2004.10.001 ; 초기화 반례 https://www.informs-sim.org/wsc11papers/053.pdf ; 종료 구분 https://proceedings.mlr.press/v80/pardo18a.html ; 공통난수 https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf .

### 9.4 공통 정보·계산 예산을 갖춘 종료모형 검증

개발 시드에서만 종료 함수 \(\widehat\Phi\)를 보정한다. 단순법 후보(예: 다음 교대에 확정 공개된 수요만 고려)와 복잡법 후보를 같은 상태에서 비교한다. 기준 비교 방법은 일정 K의 후속 실행이며, 그 방법도 §5의 반증 대상임을 잊지 않는다.

K는 기존 Q113의 0, 1, 2, 4, 8, 16일 격자를 우선 사용한다. H 이동 및 더 긴 평가기간도 같은 외생 주문 흐름으로 실행한다. 값들은 실험 설계값으로 제안되었으며 문헌상의 권장 일수가 아니다. K 마지막에도 해결되지 않은 경우 미확정/미해결 상태로 표시하고 단지 마지막 K에서 끝났다고 정상 채택하지 않는다.

각 짝 j에서

$$
\Delta_j^{proxy}=J^B_{H,j}-J^A_{H,j}+
\widehat\Phi(s^B_{H,j})-\widehat\Phi(s^A_{H,j}),\qquad
e_j=\Delta_j^{proxy}-\Delta_j^{ref}.
$$

\(J_H\)는 발생주의 기간비용, \(\Delta_j^{ref}\)는 사전 고정한 동일 기간의 후속 평가 기준(비용단위), \(e_j\)는 차이의 오류(비용단위). 기준이 물리적으로 실제 종결되지 않은 경우에는 잔여의무 구간과 한계를 보고한다.

평균 오차·MAE 외에 **부호 및 승인 마진을 잘못 판정한 횟수**를 직접 집계한다.

$$
FP={\sum_j1(\Delta_j^{proxy}<-\epsilon,\ \Delta_j^{ref}>\epsilon)\over m},
\qquad
FN={\sum_j1(\Delta_j^{proxy}>\epsilon,\ \Delta_j^{ref}<-\epsilon)\over m}.
$$

\(\epsilon\ge0\): 사전 승인 마진(절대 비용단위), m: 전체 평가 짝 수. FP는 명백히 열등한 후보를 우수하다고 보는 비율, FN은 반대 비율. 참조값이 불확실하면 확정 오류로 세지 않고 미판정 비율을 별도 보고한다. 단일 짝의 부호는 확률적 평균의 우월성 증명이 아니다. 이 지표들은 본 연구가 제안한 진단으로, 통계적 승인 판정은 별도의 짝 평균·신뢰구간 및 기존 서비스 마진을 사용한다.

**무효화 조건:** ① 대수적 필수 시험 C1 실패는 즉시 반려, ② 참조의 차이가 명백한 합성 시험에서 C2–C5 순위 역전은 해당 근사 반려, ③ C6–C9의 정보·목적·계산예산 통제 실패는 비교 실험 무효, ④ 보류판에서 기준의 우열이 기존 경제 마진을 넘는데 근사가 반대로 판정하면 일반화 반려. 성능 차이를 검출하지 못했으면 동등성이 증명되었다고 표시하지 않고 미판정한다. 경제 마진이 없는 경우 실험 결과는 기술 보고만 하고 승인하지 않는다.

### 9.5 필수 기록과 산출물

| 데이터군 | 기록할 필드 |
|---|---|
| 목적 | estimand_id, stop_reason, physical_shutdown, evaluation_cutoff, plan_horizon, tail_horizon, cohort_rule |
| 정보 누출 | forecast_version_at_decision, released_orders_hash, policy_input_hash, future_actual_access_flag |
| 상태 | order_id, original_due, q, remaining, completed_tick, WIP stage, remaining_process, reservations, truck_location, cargo, drive/rest clock, dock_queue |
| 가치 평가 | accrued_late, open_late_adjustment, actual_tail_cost, residual_lower/upper, salvage_credit, salvage_basis, proxy_version, tail_policy_version |
| 선택 편향 | train_seed_manifest, holdout_seed_manifest, all_candidate_versions, compute_budget, tie_break_rule, frozen_timestamp |
| 반증 결과 | C1–C10 outcome, paired absolute difference, OTIF percentage-point difference, proxy_error, unresolved_count, violation_count, FP/FN/undecided |

원장 필드 중 실제 현재 엔진에 존재하는 항목과 새로 필요한 항목의 정확한 목록: not found. 제안은 원시 이벤트 로그와 상태 스냅샷으로 구현할 수 있도록 명시한 것이다.

## 10. 제한 사항 및 미확인 근거

- 직접적인 재현 실패에 대한 핵심 문헌은 van den Heuvel & Wagelmans (2002/2005)다. 2002 공개 전문을 읽었으나 2005 최종판 전문은 접근 실패했으므로 최종판의 세부 수치를 추정하지 않았다. 기존 일반 보고서의 Fisher (2001) 원 표 자체도 직접 재실행하지 않았다.
- WSC 예열 논문, Kim & Whitt 및 EconStor, TUM PDF의 화면 캡처 시도 중 일부는 캐시 실패했다. 열람 가능한 추출 본문으로 확인했으며 소수점 인코딩이 일부 깨진 Kim & Whitt의 숫자는 서술과 표를 대조한 판독값이다. Pardo, Glasserman & Yao PDF 화면은 확인했다. Forel & Grunow의 출판사 웹 본문 직접 열기에서는 403이 발생했지만 TUM 원문과 출판사 검색 노출 내용을 대조했다.
- 출처 논문의 자동차 실차·해당 판에 대한 직접 재현, OEM별 계약 및 처분 단가, 검증된 종료 근사 오차 상한, 최적의 K·예열 길이, 실제 원시 작지별 미납가중치, 실제 종료효과의 개선율: not found.
- 합성 반례는 구조적 실패 가능성의 증명 또는 검정 설계이지 그 실패가 실제 TAKT에서 이미 관측되었다는 주장이 아니다. 기존 15짝 결과, 새 독립 시드 및 판 외 시험을 직접 실행하지 않았다.
- 시간 제한을 물리 종료와 분리하는 기본 가정, 기준 후속정책 및 별도 합법적 연기 팔, 재고 보완성 반례, 시드 범위 재사용, 0/1/2/4/8/16일 검증 격자는 연구자가 제안했다. 프로젝트 오너가 아직 승인하지 않았다. 실제 법규·비용/서비스 판정 계약을 유지하고 정량 마진의 값을 임의 추정하지 않는다.
- 이 관점은 기존 보고서의 발생주의 지각 교정을 반대하는 것이 아니다. 반대하는 것은 **교정에 추가한 미래 가치를 검증 없이 정답이라고 간주하거나, 실제로 정당한 작업 이월을 무조건 실패라고 판정하는 것**이다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL

| 우리 사례 변경 권고 | 지지 출처 |
|---|---|
| Q113-C1. 발생한 지각비와 아직 관측되지 않은 미래 비용의 계정을 분리하고, 미완료의 미래비용을 확정값처럼 보고하지 않는다. | https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://doi.org/10.1287/opre.2013.1193 |
| Q113-C2. 실제 폐쇄와 채점 절단을 별도 종료 사유로 저장한다. | Pardo 외 (2018), https://proceedings.mlr.press/v80/pardo18a.html ; https://gymnasium.farama.org/v0.26.3/tutorials/handling_time_limits/ |
| Q113-C3. 기말재고 가치의 성능을 동일 미래 정보의 단순 기준과 비교하고 미래 실현값 누출을 차단한다. | van den Heuvel & Wagelmans (2002/2005), https://www.econstor.eu/bitstream/10419/85985/1/02067.pdf ; https://doi.org/10.1016/j.orl.2004.10.001 |
| Q113-C4. 계수·예측 오지정·계산 예산에 대한 판 외 검증을 의무화하며 긴 계획기간의 우위를 가정하지 않는다. | Forel & Grunow (2023), https://doi.org/10.1111/poms.13881 ; Ben Ahmed 외 (2022), https://onlinelibrary.wiley.com/doi/full/10.1111/itor.12998 |
| Q113-C5. 과잉재고 크레딧, BOM 보완성, WIP·운송의 도착 시점 차이 및 정상적 주문 이월을 공격하는 반례를 추가한다. | 본 연구 §2, §4의 합성 반례; 관련 근거 https://doi.org/10.1016/j.ejor.2021.12.017 ; https://ssrn.com/abstract=2202422 (working paper) |
| Q113-C6. 공통 인계, 각자 정책 지속, 고정 코호트 drain을 다른 목적함수로 평가하고 잔여의무가 있으면 순위를 미확정으로 처리한다. | https://proceedings.mlr.press/v80/pardo18a.html ; https://doi.org/10.1111/itor.12998 ; 본 연구 §5 반례 |
| Q113-C7. 실제 전환 비용을 예열로 삭제하지 않으며 정상상태 예열법도 별도로 기각 시험한다. | Grassmann (2011), https://www.informs-sim.org/wsc11papers/053.pdf ; Hoad 외 (2008), https://informs-sim.org/wsc08papers/063.pdf |
| Q113-C8. 공통난수의 사건 대응·공분산과 종료모형 탐색의 선택 편향을 점검하고, 미사용 시드와 판에서 승인한다. | Glasserman & Yao (1992), https://business.columbia.edu/sites/default/files-efs/pubfiles/4261/glasserman_yao_guidelines.pdf ; Smith & Winkler (2006), https://doi.org/10.1287/mnsc.1050.0451 |
