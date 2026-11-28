---
id: Q113-webgpt-data
question_id: Q113
domain: logistics
source: webgpt-data
title: 유한 지평 시뮬레이션의 끝 효과 — 열린 주문 · 재공 · 기말 재고를 장부에 넣는 법
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q113 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한기간 자동차 인바운드 물류 장부의 종료 효과 — 재사용 가능한 공개 근거와 독립 검증 자산

조사일: 2026-11-29. 일반 채팅의 직접 웹 검색, 공개 논문·데이터 저장소·대회 규격·소스 문서 확인. Deep Research 미사용.

## 0. 이 시각의 결론과 조사 범위

기존 일반 조사 원문을 master에서 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md (확인한 blob SHA: 4e45a22bbb6251abdcff0b8f77bd96b738b752b2). 기존 보고서의 발생주의 지각비, 종료가치, 공통 후속 정책의 이론적 정당화와 OR-Library, Stockpyl, SimPy, Archetti 계열 IRP 소개를 반복하지 않는다. 이번 조사는 그것들이 **실제로 독립 검증 가능한 자료로 뒷받침되는지**, 무엇을 내려받아 어느 시험에 투입할 수 있는지에 집중한다.

**결론: 하나의 공개 벤치마크로 전체 장부를 검증할 수 없다.** 종료 시 미완료 작지, 재공품, 기말재고, 운송 중 자재, 후속 비용 및 실제 폐쇄 시 잔존가치가 모두 포함되며 원래 OEM 작지 단가까지 공개된 데이터는 이번 검색에서 not found. 대신 아래의 서로 독립적인 검증 자산을 결합한다.

| 우선순위 | 독립 검증 자산 | 무엇을 검증하는가 | 원천 |
|---|---|---|---|
| P0 | DIMACS 제12회 VRP Challenge IRP | 기간 말 재고·운송 비용, 제약, 채점기 및 알려진 오류 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| P0 | ROADEF/EURO 2016 Air Liquide | 산업적 재고경로계획의 종료 경계, 서비스 제약 및 별도 시험 세트 | https://roadef.org/challenge/2016/en/instances.php |
| P0 | OR-Gym 재고 환경, Gymnasium 종료 의미론 | 백오더와 파이프라인 상태, 인위적 절단/실제 종료의 분리 | https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/ |
| P0 | SimOpt | 워밍업을 포함한 재고 모형, 독립 난수 흐름, 실제 폐쇄형 잔존가치의 소형 해석 기준 | https://github.com/INFORMSJoC/2022.0011 ; https://simopt.readthedocs.io/en/latest/models/sscont.html ; https://simopt.readthedocs.io/en/latest/models/cntnv.html |
| P1 | Deliktaş 외 공개 인스턴스 + PyJobShop | 공정 간 이동, 선후행·재공품 및 지각 비용의 독립 스케줄 검증 | https://data.mendeley.com/datasets/rtzby7pv7m/1 ; https://github.com/PyJobShop/PyJobShop |
| P1 | DT-DISPO, BPI Challenge 2019 | 실데이터의 시간창·절단·이벤트 재구성 검증(원가 검증은 아님) | https://zenodo.org/records/19052657 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| P2 | HGS-IRP, Amazon Last Mile, Renault 2005 | 추가 비교 알고리즘, 데이터 분할과 독립 채점, 자동차 도메인 음성 대조 | https://github.com/vidalt/HGS-IRP ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://roadef.org/challenge/2005/en/sujet.php |

근거 강도는 구분한다.

- **확립:** 공개 규격의 명시적 수식·단위·제약, 공개 코드의 실제 연산, 공개 데이터의 버전·크기·필드. 이들로부터 수학적으로 유도한 소형 시험의 정답.
- **조건부 실증:** 저자들이 자신의 인스턴스와 환경에서 보고한 수치. 새 정책의 TAKT 비용 개선을 증명하는 자료가 아니다.
- **일반적 관행/설계 제안:** 별도 채점기, 데이터 분할, 불변 외생 사건표, 인위적 경계 이동, 공통 후속 정책으로 시험하는 방식. 본 보고서의 구체적인 시험 구성은 연구자 제안이다.
- **미확인/논쟁적:** 미래 종료가치의 일반화, 어느 후속 길이가 충분한지, 부품별 실제 잔존가치·지각 단가, OEM 원가 장부의 산업 공통 계약. not found 또는 별도 실증 필요.

라이선스 원칙: 공개적으로 읽을 수 있는 코드/파일과 법적으로 재사용·수정·재배포 가능한 오픈소스/오픈데이터를 구별한다. 저장소에 라이선스가 없을 때 공개 GitHub에 있다는 이유만으로 통합·재배포 권한을 부여받았다고 간주하지 않는다. 공식 설명: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository . 아래에서 명시적 이용 허가를 확인하지 못한 경우 not found로 기록하고 사내 통합·재배포 전에 권리 확인을 요구한다. 논문 라이선스와 데이터/체커의 라이선스 역시 구별한다.

## 1. 검증 대상과 관측 경계: 공개 자료로 재현할 계약

내부 사례는 사용자 질의 및 프로젝트 첨부 00-PROJECT-BRIEF.md(외부 공개 URL: not found)를 따른다. Leipzig의 H=24,780틱, 1틱=30초, 743,400초(약 8.604일), 부품 공급사·부품공장·조립공장과 트럭 운행. 기존 강제 빈 복귀와 머무름 정책의 15짝 결과는 이미 관측한 내부 데이터로 독립 검증에 쓰지 않는다. 실제 OEM 원시 주문·차량·원가 원장은 이번에 열람하지 않았다. 내부 수치 및 정지/지각/운송 비용 정의는 위 기존 보고서에 기록되어 있다.

### 1.1 공개 자산으로 판정 가능한 층

| 층 | 입력·출력 계약 | 필요한 독립 근거 |
|---|---|---|
| L0 산술 | 외생 작지의 납기·수량·가중치, 완료 이벤트, H → 발생한 지각비 | 작은 정확 해와 스케줄 솔버 |
| L1 물리·이벤트 | 기초·기말·공정·트럭·소비/생산/폐기 상태, H 전후 이벤트 → 보존·선후행·제약 위반 | IRP 체커, 잡숍 인스턴스 |
| L2 비용 의미 | 누적 비용, 미이행 의무, 실제 처분과 계속 운영의 구별 → 평가값 | OR-Gym, SimOpt, Gymnasium |
| L3 현실 입력 | 시간창, 출발/도착/기록 시점, 주문 이벤트 및 누락 → 경험적인 입력 분포와 검열 시험 | DT-DISPO, BPI |
| L4 정책 검증 | 동일 외생 입력과 고정된 주문 의무, 끝 상태 → 기준판 대비 장기 비용/서비스 차이 | 자체 TAKT 보류판 및 시드, 산업 대회의 시험 프로토콜 |

위 층 구분은 본 연구의 검증 설계다. IRP 규격: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; 스케줄 목적함수: https://pyjobshop.org/stable/api/pyjobshop.html ; 절단 의미론: https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/ .

### 1.2 기준 식과 정보 제한

경계 규약 제안: 기간 비용은 [a,b)의 틱 간격으로 계산하고 b 경계의 완료 사건은 b 시점 서비스 상태에 반영한다. 엔진의 실제 경계 구현은 not found. 동일한 전체 작지 가중치 계약을 보존하는 독립 오라클:

$$
w_i=q_i p_i,\quad A_i(a,b)=w_i\left[(\min(C_i,b)-d_i)^+-(\min(C_i,a)-d_i)^+\right].
$$

d_i: 원래 납기(틱), C_i: 전량 완료 시각(미관측이면 무한대), q_i: 주문수량(개), p_i: 개·틱당 지각비, w_i: 틱당 비용, x^+=max(x,0). 발행시각이 납기 이전 또는 동일하고 취소가 없는 주문을 전제한다. 납기 후 발행/정책 취소/부분 인도 계약은 별도 규칙 필요. 시작 이전 미납 시간은 차감한다. 식의 기준은 전체 가중 지각의 정의(기존 조사에서 사용한 Beasley): https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; 독립 구현 비교 대상: https://pyjobshop.org/stable/api/pyjobshop.html .

정책이 보는 정보는 당시 주문 원장(이미 알려진 release/due/quantity), 당시 가용재고, WIP와 운송 중 자재, 현재 가용 자원과 공개된 계획이다. 평가기의 미래 실제 난수·실현 주문·후속 결과는 정책 입력에 제공하지 않는다. 테스트 파일에 전체 미래가 있다고 해서 솔버에 전부 노출하는 것과 동일하게 평가해서는 안 된다. 오프라인 최적해는 검증 기준이며 실행 가능 온라인 정책의 성능으로 표기하지 않는다. Gymnasium의 유한기간 남은 시간 관측 규칙과 구별: https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/ .

H에서 끝 상태를 S_H라 할 때 비교 대상은 최소 세 가지다.

$$
J_{\mathrm{legacy}}=J_{\mathrm{other}}+\sum_{C_i\le H}w_i(C_i-d_i)^+,
$$
$$
J_{\mathrm{accrued}}=J_{\mathrm{other}}+\sum_i A_i(0,H),
\quad J_{\mathrm{extended}}=J_{\mathrm{accrued}}+\widehat F^\rho_K(S_H).
$$

F는 같은 후속 정책 rho 아래 H 이후 K틱에 발생할 증분 비용과 명시한 잔여 의무를 평가한다. 이전 비용을 재부과하지 않는다. 이 식은 기존 보고서의 정의를 독립 시험 명세로 옮긴 것이며, 공개 자산에서 TAKT 종료가치를 추정해 주는 식이 아니다. 실제 폐쇄형이면 F를 운영 지속 비용 대신 실현 가능한 처분·잔여 계약의 정산으로 바꾼다. 폐쇄와 절단의 차이를 시험하는 공개 참조: https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/ ; https://simopt.readthedocs.io/en/latest/models/cntnv.html .

서비스율의 분모는 외생 원장에 기록된 해당 관측구간 납기 도래 원주문 수다. 미완료, 취소, 재발행, 분할에 의해 분모가 바뀌면 실패. 분모가 0이면 NA. 이것은 사용자 계약을 고정한 검증 기준이며 BPI 이벤트나 Amazon 배송 대회가 이 정의를 채택했다는 뜻이 아니다.

## 2. 재고·운송의 독립 채점 기준

### 2.1 DIMACS 12th Implementation Challenge: Inventory Routing Problem (2021–2022)

**입수:** Rutgers DIMACS 공식 문제 페이지의 small/large 데이터 압축 파일, best-known solutions 표, Stephan Beyer의 Python checker 링크를 사용한다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing . 논문의 저자 개인 사이트에서 구한 유사한 이름의 파일보다 대회 공식 버전을 우선한다. 기존 조사에서 다룬 Archetti/Coelho 계열 인스턴스를 다시 소개하는 것이 아니라 **공식 채점 규약 및 그 버전 차이와 오류**를 추가 확인한 결과다.

**크기:** 공식 페이지 기준 small 800개(3 또는 6기간), large 240개(6기간), 높은/낮은 보유비 변형. 고정 소비/생산 및 차량 용량을 갖는 합성 IRP. 정확한 압축 파일 바이트 수·독립 데이터/체커 라이선스: not found. 공개 다운로드와 사내 제품 재배포를 구별한다. 원천: 위 공식 페이지.

독립 채점식(공식 정의를 우리 표기법으로 정리):

$$
I_{it}=I_{i,t-1}+q_{it}-r_{it}\quad(i\ne0),\qquad
I_{0t}=I_{0,t-1}+r_{0t}-\sum_{i\ne0}q_{it}.
$$

i=0은 공급 거점, 나머지는 고객; t는 기간, I는 기말 재고, q는 배송량, r은 소비량(거점에서는 생산량). 고객의 재고 상한은 소비 직전에도 확인한다.

$$
I_{i,t-1}+q_{it}\le U_i,\quad I_{it}\ge L_i.
$$

$$
J_{\rm IRP}=\sum_{t=1}^{T}\sum_{(i,j)\in R_t}d_{ij}
+\sum_{t=1}^{T}\sum_i h_i I_{it},\quad
d_{ij}=\left\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\right\rfloor.
$$

R_t는 기간 t의 실제 순회 아크(중복 통과 포함), h_i는 단위 재고·기간당 보유비, 좌표 및 비용은 인스턴스 단위다. 공급점 재고, 차량 용량, 고객별 기간 내 배송 횟수, 기간 내 거점 복귀도 공식 검사 대상. 여기서 h_i I_it는 기간별 재고 비용이지 별도의 기말 매각 크레딧이 아니다. t=0 기초 보유비를 임의로 한 번 더 더하지 않는다. 출처: 공식 IRP 규격 및 다운로드 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

**알려진 결함/버전 문제(공식 페이지 명시):**

1. Sabs5n5_5_L6 및 Sabs5n5_5_H6 두 인스턴스는 infeasible이며 참가자가 feasible 출력을 낼 수 없는 사례로 명시되어 있다. 정상 해 집계에서는 분리하고 음성 대조에서 사용한다.
2. small BKS 표는 800개 전부가 아니라 600개만 포함한다. 6기간, 30노드 초과 구간이 누락되어 있어 빈칸을 0이나 최적해로 채우면 안 된다.
3. 구버전 문헌/사이트와 차량 용량의 반올림이 다를 수 있어 같은 이름의 인스턴스라도 채점값을 비교하면 안 된다. 공식 checker의 버전·파일 해시를 고정한다.
4. 웹 설명 중 q 표기의 의미와 소비 표현이 혼동될 소지가 있다. 실제 배송량의 부호 및 단위는 재고수지식과 체커로 확인한다.

Coelho, Cordeau, Laporte (2012), Transportation Research Part C 24, 270–287 계열 인스턴스와 비교할 때도 위 대회 버전 주의가 적용된다. 출처: 위 DIMACS 공식 페이지.

**TAKT에 가능한 검증:** 동일 경로·동일 배송량에 대해 독립 재고 수지와 거리/보유비 채점이 일치하는지, 경계에서 소비와 입고 순서가 위반을 숨기지 않는지, H에서 자재가 삭제되지 않는지. T=3의 해를 T=6의 최적해로 간주할 수 없다. 두 인스턴스의 공통 부분을 합성하여 연장할 경우 물리 초기 상태는 직전의 실제 상태로 이어야 한다.

**불가능:** 원래 문제는 단일 제품의 재고경로계획으로, BOM 동시 필요, 생산 배치 지각, WIP, 운전시간 법규, 라인 정지비, 지속 운영 종료가치의 실제 금액을 제공하지 않는다. infeasible을 큰 비용으로 근사하는 것과 실제 허용 백오더 계약도 다르다. TAKT의 정지비를 DIMACS의 보유비로 대체할 근거: not found.

### 2.2 ROADEF/EURO Challenge 2016: Air Liquide 산업 공급 문제

**입수 및 버전:** https://roadef.org/challenge/2016/en/instances.php 에서 A v2.1, B v2.5, X 세트, checker 2.2(A/B 2.X용이라고 표기), 구버전 인스턴스 및 checker를 확인했다. 문제 페이지 https://roadef.org/challenge/2016/en/sujet.php ; 확인 가능한 v2.1 원문 https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.1.pdf . v2.2 링크는 이번 접근에서 타임아웃되어 세부 차이 확인 not found. A/B/X의 동일 채점기 호환을 추정하지 않고 규격에 맞는 버전으로 확인해야 한다.

공식 규격의 산업적 크기: 차량/운전자 약 1–8, 고객 50–300, 계획기간 1주–1개월. 운행/작업 단위는 분, 고객 소비는 시간 단위로 주어지는 문제다. 단일 액화산소 제품, 공급원 및 고객 저장탱크, 최소 안전 재고, 차량·교대·기지 등의 제약. 버전별 정확한 원시 파일 바이트 및 라이선스: not found. 출처: 위 v2.1 문제 규격과 다운로드 페이지.

핵심은 **v2.1 §4.3.2에 계획기간 종료 직후 부족 발생 가능성과 계획기간 길이의 시험 필요성이 명시**되어 있다는 점이다. 원문 PDF 13쪽(0부터 세면 12 또는 뷰어 표기 확인 필요) 주변의 규격을 확인했다. 기간이 너무 짧으면 끝 경계 바로 뒤 서비스 실패를 간과할 수 있다는 산업적 사례다. 모든 고객의 실제 수요 예측 정확도 및 비용에 무관한 보편적 최적 기간을 주지는 않는다. https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.1.pdf .

공식 대회 목적의 개략은 logistics ratio:

$$
LR=\frac{\sum_s(c_d D_s+c_t T_s+C_{{\rm layover},s})}{\sum_i Q_i}.
$$

s는 운행 교대, D_s 거리, T_s 유급 작업시간, c_d 거리당 비용, c_t 시간당 비용, C_layover 추가 비용, Q_i 배송한 질량(kg). 통화가 유로이면 분자 유로, 분모 kg, LR 유로/kg. 규격 서술의 일부 단위 표기(€/km)와 비율의 실제 차원을 혼동하지 않는다. 배송량 0에서 LR=0으로 정의되는 특수 규칙이 있는 만큼 재고 안전 제약을 독립 판정해야 한다. TAKT는 비용 총액과 고정 주문 의무를 평가하므로 이 비율을 그대로 도입하면 안 된다. 출처: 위 v2.1 문제 규격.

**공개 결과/수치:** 공식 자격 예선 결과에는 A 인스턴스 이름 11개가 열거된다. https://roadef.org/challenge/2016/en/QualifResult.php . 공식 최종 표의 B/X 결과 중 V2.12–31 열거 항목 20개의 30분 제한 best-known LR 값 범위는 0.010024–0.034971(대회 인스턴스·규격에 한정)이다. https://roadef.org/challenge/2016/en/finalResults.php . 이 수치는 최적성 보증도 아니고 자동차 트럭 비용 단가 범위도 아니다. 더구나 ratio가 낮아도 배송량의 분모와 서비스 제약이 다르면 TAKT 총액에 대응하지 않는다.

규칙 문서: Bourreau, Jost, Kedad-Sidhoum, Savourey 등 조직 측 규칙(2015), https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf ; 참가자 프로그램의 권리는 참가자에게 있으며 제3자의 무단 이용을 정당화하지 않는다. 공개 데이터/실행 checker의 명시적 제품 재배포 라이선스: not found. 자격 시험 절차 https://roadef.org/challenge/2016/en/qualification.php . 대회에서 특정 시드/시간 제한으로 비교하는 것은 재현 프로토콜의 참조이지 확률적 정책 평가의 독립 반복을 대신하지 않는다.

**시험 설계:** A 세트로 포맷과 경계 동작을 개발하고, X 세트는 규격 호환 확인 후 모델·계수 동결 시점까지 보류한다. X는 지금 공개되어 있으므로 이 연구 내부의 hold-out일 뿐 원래 대회와 동일한 비밀 시험이 아니다. H를 옮겨도 안전재고 위반이 단순히 다음 시간으로 넘어가서 사라지지 않는지 검증한다. 가능하면 checker를 독립 실행하여 feasible과 objective를 분리한다. 원래 자료의 해를 변경하여 새 H를 만드는 경우 공식 BKS를 새 정답으로 사용할 수 없음을 manifest에 적는다.

### 2.3 HGS-IRP: 현대적인 재고경로 탐색 비교군

Zhao, Archetti, Pham, Vidal (2026), European Journal of Operational Research 332(3), 808–821. https://doi.org/10.1016/j.ejor.2025.11.021 ; 저자 사전 원고 https://arxiv.org/abs/2506.03172 ; 코드 https://github.com/vidalt/HGS-IRP ; 데이터 폴더 https://github.com/vidalt/HGS-IRP/tree/main/Data .

논문은 전통적 인스턴스 small 800개 중 183개, large 240개 중 178개, 현실 유사 Skålnes 계열 270개 중 191개에서 새 best-known 결과를 보고한다. 이는 저자 실험의 비교 성과로, 끝 상태 장부 오류가 제거되었다는 통계가 아니다. Stock-out 허용 및 벌점 확장은 유용하지만, 그것이 TAKT의 주문 전체 가중 지각비 계약과 같지 않다. 출처: 위 논문과 사전 원고.

공개 코드의 실행 예(저장소 README의 형식, 실행 자체는 이번에 하지 않음):

~~~sh
git clone https://github.com/vidalt/HGS-IRP.git
cd HGS-IRP
make
./irp Data/Small/Istanze0105h3/abs1n10_1.dat -seed 1000 -type 38 -veh 2 -stock 100
~~~

입력 데이터의 첫 줄과 차량 용량 표현은 DIMACS 버전과 같다고 가정하지 않는다. LotSizingSolver 등 재고 관련 내부 모듈은 탐색 비교와 상태 기반 재고 계산 검토에 유용하다. 전체 압축 크기 및 명시적 코드/데이터 라이선스: not found. 공개 저장소에서 LICENSE 파일을 확인하지 못했으므로 오픈소스 라이선스가 있다고 단정하지 않는다. 다른 HGS 프로젝트의 MIT 라이선스를 가져오지 않는다. 출처: 위 코드 저장소와 GitHub 공식 라이선스 설명.

기존 보고서가 다룬 Skålnes, Ben Ahmed, Hvattum, Stålhane (2024), EJOR 313(3), 992–1014의 270개, 고객 10–200, 최대 12기간, 비정상 수요 인스턴스: https://doi.org/10.1016/j.ejor.2023.08.010 . 이번에 HGS-IRP 논문이 해당 세트를 재사용한다는 새 증거는 확인했지만, 원본 270개 전부의 별도 다운로드 위치·라이선스 또는 HGS Data 폴더 내 완전한 대응 목록은 not found. 확보했다고 표시하지 않는다.

## 3. 재공품·작지·완료 비용의 독립 스케줄 검증

### 3.1 공정 간 이동과 설정시간이 있는 잡숍 데이터

Deliktaş, Özcan, Ustun, Torkul (2021), Applied Soft Computing 113(A), 107890, https://doi.org/10.1016/j.asoc.2021.107890 ; 동반 데이터 논문(2024), Data in Brief 52, 109946, https://doi.org/10.1016/j.dib.2023.109946 . 버전 1 데이터(2023), https://data.mendeley.com/datasets/rtzby7pv7m/1 ; 영구 DOI https://doi.org/10.17632/rtzby7pv7m.1 .

- 입수: Mendeley Data 페이지에서 Instances.rar(표시 크기 247 KB). 43개 인스턴스, CC BY 4.0. 저자와 DOI, 변경 여부를 고지하여 이용한다. 데이터는 소·중·대 규모의 잡숍/셀 관련 문제를 포함한다.
- 내용: 작업, 기계, 셀, 작업군, 공정 순서, 셀 간 운반·설정시간, makespan 및 total tardiness 평가값 등의 구조. 데이터 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10751839/ ; 출판사 https://www.sciencedirect.com/science/article/pii/S2352340923009770 .
- 한계/알려진 문서 불일치: 자료 설명에는 실제 문제 사례가 포함되었다고 하나 저장소는 합성 데이터 세트도 설명한다. 전체가 실공장 실측 로그라고 단정하지 않는다. 일부 문서가 Instances.zip을 언급하지만 실제 저장소는 rar로 표시한다. archive 내용 검증·각 인스턴스 최적성·파일 오류의 독립 확인은 not found. ideal/nadir 표시를 각각 증명된 개별 최적해로 간주하지 않는다. 논문 웹 원문 일부는 접근 차단되어 확인 가능한 데이터 저장소 및 색인 본문에 근거했다.

**검증 가능:** 독립 스케줄의 공정 완료 시각, 선후행 관계, 중간 재공품, 작업 전체 지각(가중치가 없는 인스턴스는 w=1로 비교). H 직전 WIP를 완료품으로 집계하는 오류, 공정 간 이동 시간을 무시하여 당겨지는 완료 오류를 검출한다.

**검증 불가:** 공장별 BOM 재고 동시 소진, 실제 트럭 운전자 법규와 시간당 운송비, 부품별 잔존가치, OEM의 작지 수량 가중 지각 단가. 해당 데이터의 작업 수를 자동차 부품 수량으로 자동 변환하지 않는다.

### 3.2 PyJobShop: 독립 계산기 및 최적성 표지

Leon Lan, Joost Berkhout (2025), 저자 사전 원고, https://arxiv.org/abs/2502.13483 . 코드 https://github.com/PyJobShop/PyJobShop , MIT 라이선스, 설치 pip install pyjobshop. 공식 API https://pyjobshop.org/stable/api/pyjobshop.html ; 문서 https://pyjobshop.org/stable/ . 논문은 9,000개 이상 스케줄링/프로젝트 스케줄링 시험을 보고한다. 이 전체가 가중 지각 문제인 것은 아니다. 패키지 아카이브 바이트·특정 종료 장부 관련 알려진 결함: not found.

CP-SAT 기반 기본 솔버와 선택적 CP Optimizer 등으로 선후행·release·due·deadline·휴지/설정 관련 제약을 표현할 수 있다. due date는 지각 목적의 기준이고 deadline은 강제 제약이므로 구별한다. 해당 목적함수는

$$
TT=\sum_j w_j\max(C_j-d_j,0).
$$

j: 작업, w_j: 인스턴스 가중치, C_j/d_j: 완료/납기(스케줄링 시간단위). 출처: 위 공식 API와 논문. CP-SAT의 정수 시간과 계수에 맞추어 단위 변환을 기록한다. 휴리스틱 feasible 결과와 최적성 증명이 있는 결과는 구분하고 objective와 solver status/bound를 함께 저장한다. 정수 tick 변환 후 값이 달라지면 원인 확인 없이 반올림 허용오차를 확대하지 않는다.

추천 사용법은 **TAKT 전체 네트워크의 대체 최적화**가 아니라 고정된 소형 스케줄을 독립적으로 계산하고, 동일 완료 시각표를 잘라 우리 장부에 주입하는 것이다. 프로젝트 엔진에서 WIP에 남은 선후행과 공정시간이 맞다면 H 이후 재실행의 완료시각이 독립 일정과 일치해야 한다. 자원경합·자재 재고는 별도 모델을 추가해야 한다. 외부 솔버가 미래의 모든 주문을 미리 아는 결과는 온라인 정책 점수와 직접 비교하지 않는다.

### 3.3 추가 재현 패키지: JIT 잡숍

Brandimarte, Fadda (2024), Computers & Operations Research 167, 106634. https://doi.org/10.1016/j.cor.2024.106634 ; https://github.com/EdoF90/just-in-time-jss-setup-times . 공개 저장소의 데이터·결과·로그·main_exact.py·requirements가 동일 목적의 실행 비교를 지원한다. release date, sequence-dependent setup 및 earliness/tardiness/flow-time 관련 스케줄링 연구다. 조기 완료 비용을 포함할 수 있다는 점은 과도하게 일찍 생산하여 기말재고를 쌓는 정책을 시험할 별도 비교군으로 적합하다. 단 프로젝트가 실제로 조기 완료 비용을 지급한다는 증거는 아니다. 저장소의 명시적 LICENSE, 정확한 인스턴스 수/크기, 본 실행환경에서의 재현 성공 여부: not found. 이 패키지는 권리 확인 전 코드를 제품에 반입하지 않는다.

## 4. 오픈소스의 종료 의미론, 워밍업 및 잔존가치

### 4.1 OR-Gym: 기간별 백오더·재고·운송 중 상태

Hubbs, Perez, Sarwar, Sahinidis, Grossmann, Wassick (2020), OR-Gym 사전 원고, https://arxiv.org/abs/2008.06319 . MIT 코드 https://github.com/hubbs5/or-gym ; 핵심 재고 모델 원문 https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . Git clone으로 내려받고 버전/의존성을 고정한다. 현행 Gymnasium과 구 Gym API 호환은 별도 검증한다. 코드 archive 바이트: not found.

소스의 기본값 예(단위는 코드 환경의 수량/기간/비용, 자동차 단위 아님):

| 필드 | 기본값 | 의미 |
|---|---|---|
| num_periods | 30 | episode 길이 |
| I0 | 100,100,200 | 3개 재고 단계 기초량 |
| lead_time | 3,5,10 | 단계별 리드타임(기간) |
| supply_capacity | 100,90,80 | 단계별 용량 |
| demand의 mu 설정 | 20 | 수요 생성 파라미터 |
| k 계열 | 0.10,0.075,0.05,0.025 | 미충족 관련 비용 파라미터 |
| h 계열 | 0.15,0.10,0.05 | 보유 관련 비용 파라미터 |
| alpha | 0.97 | 기간 할인인자 |

각 값의 원천: https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py . 이 값들은 기본 예제 설정이지 독립 측정치나 OEM 전이 가능 범위가 아니다.

코드에서 기간별 판매/공급/미충족량 및 재고에 따라 보상이 계산되고 백오더는 다음 기간 수요로 이어진다. 단순화한 기호로 실제 reward 계산을 옮기면

$$
P_n=\alpha^n\sum_m\left[p_m S_{nm}-r_m RR_{nm}-k_m U_{nm}-h_m I'_{nm}\right].
$$

m은 공급망 단계, n은 기간, S 판매/충족량, RR 실제 공급량, U 미충족량, I' 보유비 산정 재고, p 판매수입률, r 조달비율, k 미충족 요율, h 보유 요율. 실제 벡터별 인덱싱과 항은 위 소스에서 확인한다. 코드가 on-hand 및 pipeline 상태를 구분하고 기간 배열을 끝 시점까지 유지하는 것이 특히 유용하다. reward를 비용으로 이용할 경우 부호를 바꾸고 TAKT 장부의 원가 항목과 중복되지 않게 한다.

**중요한 경계 관찰:** 검토한 구현은 기간 n의 비용을 반영한 뒤 period>=num_periods로 done을 정하고, 별도 기말 잔존가치나 이후 백오더 정산의 일반 항을 추가하지 않는다. 그렇기 때문에 동일 수요에 대해 후기 주문의 조달을 미룰 유인이 남을 수 있는 **비교 기준 구현**이다. 이 자체가 원 논문 목표에서 오류라고 단정하지 않는다. TAKT의 지속 운영 목적에 그대로 적용하면 불충분할 수 있다는 의미다.

또한 U 기반 수량·기간 벌점은 부분 인도 후 남은 양이 줄어들 수 있다. TAKT 현행 전체 작지 q_i 가중치가 전량 완료까지 지속되는 의미와 같지 않다. 구 Gym의 단일 done과 전역 NumPy seed 사용도 주의점이다. 두 환경을 번갈아 실행하며 전역 난수 상태를 공유하면 단순 시드 일치가 외생 수요 일치를 보장하지 않을 수 있으므로 시험 시에는 외생 수요 배열을 명시적으로 주입하고 확인한다. 출처: 위 소스. 별도로 보고된 해당 장부 버그 이슈·실패율: not found.

### 4.2 Gymnasium: terminated와 truncated를 구별하는 실행 계약

Farama Foundation 공식 문서 https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/ ; MIT https://github.com/Farama-Foundation/Gymnasium/blob/main/LICENSE . 설치 pip install gymnasium, 공개 저장소 https://github.com/Farama-Foundation/Gymnasium . 정확한 wheel 바이트 수: not found(버전·플랫폼에 따라 달라짐).

v0.26부터 step API가 terminated/truncated를 구분한다. 실제 MDP의 유한기간 자체가 종료라면 남은 시간 관측을 포함시켜 상태의 Markov 성질을 보존한다. 외부 시간 제한은 비종료 상태에 대한 truncation일 수 있다. 공식 설명의 가치 갱신을 단순히 적으면

$$
y=r+\gamma(1-\mathbf1_{\rm terminated})V(s').
$$

r은 해당 단계 reward, gamma 무차원 할인, s' 다음 상태, V 이후 기대가치. 공식 문서가 지적하는 이전 done만 이용하는 오류는 truncation을 실제 종료처럼 취급해 bootstrap을 차단하는 것이다. https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/ .

이를 TAKT의 장부에 적용할 때 강화학습을 도입할 필요는 없다. H=인위적인 시험 cutoff에서는 물리 상태와 이후 의무가 존재하며, 실제 shutdown에서만 종료 상태의 잔존가치를 정산한 뒤 미래 운영을 끝낸다. Gymnasium이 TAKT의 정산단가를 제공하지는 않는다. API에서 terminated가 참이라는 이유만으로 당일 발생한 비용 및 폐쇄 의무가 없어지는 것도 아니다.

### 4.3 SimOpt: 재현용 난수·워밍업·백오더 예제

David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), INFORMS Journal on Computing 35(2), 495–508. https://doi.org/10.1287/ijoc.2023.1273 . 논문 스냅샷/재현 자산 https://github.com/INFORMSJoC/2022.0011 ; 영구 DOI https://doi.org/10.5281/zenodo.7468744 ; 현행 프로젝트 https://github.com/simopt-admin/simopt . MIT 라이선스. 논문 스냅샷과 최신 문서에서 같은 기본값을 사용한다고 가정하지 않는다. 압축 크기와 이번 조사에서 실제 실행 재현 여부: not found.

SimOpt의 (s,S) 재고 모델 공식 설명 https://simopt.readthedocs.io/en/latest/models/sscont.html ; API 기본값 https://simopt.readthedocs.io/en/latest/autoapi/simopt/models/sscont/index.html . exponential 수요 평균 100, Poisson 리드타임 평균 6일, n일 말 발주가 리드타임 l이면 n+l+1일 시작 입고, 미충족분 백오더. 고정 발주비 36, 단위 조달비 2, 보유비 1의 예제. API 기본 run 100일, warmup 20일. 모든 수치는 SimOpt 예제의 설정이다.

재고위치 IP의 재현 규칙은

$$
IP=I_{\rm onhand}-B+O_{\rm outstanding},\qquad
Q=\begin{cases}S-IP & IP<s,\\0&IP\ge s.\end{cases}
$$

I_onhand: 가용재고, B: 미납 수량, O_outstanding: 미도착 발주량, 모두 수량 단위. s: 발주점, S: 발주 후 목표 재고위치. 정확한 부등호와 기간 내 입고/발주 순서는 채택한 코드 버전과 대조한다. 재고위치 서술의 표현이 모호할 경우 실제 상태의 증감과 source를 우선한다. 위 모델과 API 문서가 근거다.

**검증 가능:** 워밍업 종료에서 비용 통계만 새로 시작하고 물리 재고·미납·미도착 주문을 없애지 않는지, 경계 이후 백오더가 계속 연결되는지. MRG32k3a 기반 난수 stream/substream/subsubstream 및 공통 난수 실험 관리도 별도 참조가 된다(논문 및 저장소). TAKT에서 외생 사건을 source별로 분리하는 구현의 참고로 사용한다. 라이브러리의 시드 흐름 자체를 복제할 필요는 없다.

**검증 불가:** 예제의 20일 warmup이 8.6일짜리 자동차 판에서 필요하거나 충분하다는 근거, 다단계 BOM의 지각비 또는 실제 공급사 리드타임 분포의 타당성. 정상상태 추정과 지정 초기 상태에서 8.6일 성과를 측정하는 연구는 다른 목적이다. 20일을 그대로 적용하지 않는다. 워밍업에서 진행된 주문의 납기·남은 운송 시간 등은 보존하면서 측정 시작 이전의 비용만 빼는 시험을 구성한다.

### 4.4 SimOpt continuous newsvendor: 실제 폐쇄형 잔존가치의 해석 정답

공식 모델 https://simopt.readthedocs.io/en/latest/models/cntnv.html . 위 SimOpt 오픈소스 재현 패키지에 속하는 단일 기간 모형. 기본 예제에서 조달비 c=5, 판매단가 s=9, 잔존 단가 v=1, Burr XII 수요분포 형상 alpha=2, beta=20. 문헌·모델의 예제 단가일 뿐 OEM 폐기/매각률이 아니다.

$$
\Pi(x,D)=s\min(x,D)+v(x-D)^+-cx
$$

x: 사전 발주량, D: 실현 수요량, c/s/v: 단위 수량당 비용·매출·실현 잔존 수입. 수요가 연속이고 s>c>v이면 기대이익의 1차 조건에서

$$
F_D(x^*)=\frac{s-c}{s-v},\quad
F_D(x)=1-(1+x^\alpha)^{-\beta}.
$$

위 예제에서는 critical fractile=0.5이고,

$$
x^*=(2^{1/20}-1)^{1/2}\approx0.1878.
$$

이는 모델 문서의 분포/단가로부터 독립 유도한 해다. 공식 문서는 최대 기대이익 약 0.4635를 제시한다. 문서의 global minimum 표현은 목적의 최대화 및 수식과 불일치하는 것으로 보여 목적 방향을 실제 코드와 대조해야 한다. 시작값 0과 x>0이라는 표현의 경계도 확인 대상이다. 출처: 위 공식 모델 설명. 예제의 v/c=0.2는 계산 가능한 비율일 뿐 일반 자동차 잔존가치 20%의 근거가 아니다.

이 자원으로는 **실제 폐쇄형에서만** 매각 크레딧 -vI의 부호, 한 번만 계상, 조달비와 판매/처분가의 일관성을 검증한다. 단위 재고의 회계 장부가와 실제 현금화 가능액도 별도 계약이다. TAKT의 기간 비용에 원재료 구입비가 존재하는지 not found. 조달비를 포함하지 않으면서 끝재고에 매입가 크레딧을 주면 임의의 재고 축적이 유리해질 수 있으므로 비용 원장 경계를 먼저 확인한다. 계속 운영에서는 잔존 매각 모형과 후속 운영 가치 모형을 중복 적용하지 않는다.

## 5. 현실 입력/검열 검증을 위한 공개 데이터

### 5.1 DT-DISPO: 독일 실제 화물차 운송 주문

Tom Winkler, Marcel Brödel, Laura Heindl, Niclas Klein, Anna Paper (2026), Data in Brief 67, 113019, https://doi.org/10.1016/j.dib.2026.113019 ; 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ . Winkler & Heindl 공개 데이터 https://zenodo.org/records/19052657 ; DOI https://doi.org/10.5281/zenodo.19052657 .

| 항목 | 확인 내용 |
|---|---|
| 데이터 파일 | dataset_hdv_order_data.csv, 표시 2.5 MB |
| 원본 지문 | 공개 표기 MD5 fd00233fe87b9f84cbac6245904b7bd8 (실제 다운로드 해시 재계산은 아직 안 함) |
| 규모 | 운송 주문 레코드 31,352개; 2개 차량단 37대 및 83대, 총 120대; 285개 고유 일자 |
| 도메인 | 독일 운영 중의 내연기관 heavy-duty 차량 주문 데이터 |
| 라이선스 | 데이터 레코드의 정확한 이용 조건 not found. 저장소 접근 제한으로 데이터 라이선스 확인을 못 했다. 논문 라이선스를 그대로 대입하지 않는다. |

원천: 위 DOI, 논문과 저장소의 공개 메타데이터. 실제 CSV 전체를 열어 열별 검증하지 않았으며 원자료를 다운받아 계산한 통계가 아니다.

논문에 따르면 위치나 시간창이 없는 기록은 제외되었고, 날짜·운전자/차량 식별자가 익명화되며 공간 좌표도 변환되었다. 시간창은 운송 계획의 약속/요구이지 실제 주행/도착 이벤트와 동일하지 않다. 따라서 실제 Leipzig/Regensburg 공장의 도로거리나 실제 휴식 준수, 공장 납기 이행률을 이 데이터에서 바로 읽을 수 없다. 누락 기준은 완전자료만 남기므로 대표성에 영향을 줄 수 있다. 출처: 위 데이터 논문.

**사용법(제안):** 시간창 시작과 끝, 운송 주문 ID, 자원 ID를 표준화하고 익명화된 일자·차량단 별로 분할한다. 계획 시간창이 H를 가로지르는 운송 요청과 종료 시점에 예정된 요청을 생성한다. 날짜 익명화 방식에 따라 연속 달력이라고 가정할 수 없으므로 날짜 연속성과 timezone을 먼저 검증한다. 한 운영자 데이터로 변환기를 만들고 다른 운영자 기록을 보류하는 것이 한 차량의 무작위 행 분할보다 누출 방지에 적합한 시험 설계다. 전체 주문의 완료 실제 시각, 부품 SKU/BOM, 생산 단가와 계약 지각율: not found. 가상의 완료 시각을 주입하면 합성이라고 명시한다. 이 자원은 시간창 및 주문 밀도의 현실적 입력 근거이지 종료비용 gold label이 아니다.

### 5.2 BPI Challenge 2019: 실제 구매 주문의 이벤트 기록

Boudewijn F. van Dongen (2019), 4TU.ResearchData, https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; 공식 대회 https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ ; TU/e 자료 https://research.tue.nl/nl/datasets/bpi-challenge-2019/ . 데이터 저장소 https://data.4tu.nl/articles/dataset/BPI_Challenge_2019/12715853 .

공식 공개 설명 기준 76,349 구매 문서, 251,734 품목/케이스, 1,595,923 이벤트, 42 활동, 627 사용자, CSV 약 38 MB, XES 제공. 다수 자회사를 가진 코팅/도료 계열 구매 업무이며 자동차 부품 주문은 아니다. 출처: 위 대회/저장소. 기관 미러의 README는 CC BY 4.0이라고 표시하지만 해당 설명에 데이터 명칭 불일치(loan process 문구)가 있고 공식 4TU 페이지는 이번 접근에서 403을 반환했다. 따라서 공식 데이터 라이선스 독립 확인은 not found. 미러 정보 https://frosch.cosy.sbg.ac.at/datasets/eventlogs/bpi2019/-/blob/main/README.md . 원자료와 이용 조건을 먼저 확인한다.

**유용한 검열 시험:** 전체 로그에서 외생 주문 품목 ID와 특정 종료 표지(예: 정의한 goods receipt 이벤트)를 뽑고, 인위적인 H를 둔 부분 로그와 이후 로그를 비교한다. 동일 구매 문서의 여러 품목을 하나의 주문으로 혼동하면 분모가 변한다. 실제 로그에는 여러 receipt/invoice, 사용자 값 NONE/빈값 등이 나타날 수 있으므로 하나의 invoice가 생산의 전량 완료와 동치라고 간주하지 않는다. 따옴표 안 쉼표가 있는 CSV도 정상 파서로 읽는다. 근거: 위 공식 BPI 설명과 공개 메타데이터. 정확한 OEM 납기·수량 계약 및 지각비 요율은 not found.

정의한 사건의 관측 시간만으로 검열을 재현한다. e_i가 첫 유효 완료 표지 시각이면 observed_i(H)=1{e_i<=H}, censored_i(H)=1{e_i>H 또는 미관측}. 실제 완전납품 여부가 독립적으로 확인되지 않으면 이 표지를 그저 기록상의 event로 부른다. 원본 전체에서 관측된 e_i가 H 이후인 경우에 한해 뒤의 이벤트를 검열 검증 정답으로 사용할 수 있다. 원본 마지막까지 미완료인 경우 true C_i는 여전히 미정이다. H 이후 기록을 정책에 제공하지 않는다.

### 5.3 Amazon Last Mile Challenge: train/test 및 시간창 분리 사례

Merchán, Arora, Pachon, Konduri, Winkenbach, Parks, Noszek (2022, 온라인), Transportation Science, https://doi.org/10.1287/trsc.2022.1173 . 공식 데이터 https://registry.opendata.aws/amazon-last-mile-challenges/ ; 공식 구조 문서 https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md .

AWS 공개 버킷 입수 예: aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/ . 라이선스 CC BY-NC 4.0으로 비상업적 이용 조건이므로 사내 상업적 시뮬레이션에 데이터를 사용하기 전에 별도 허가가 필요하다. 실제 데이터 archive 바이트: not found. 공식 규모는 2018년 미국 5개 도시 배송의 9,184개 경로(학습 6,112, 평가 3,072). 논문에 보고된 경로별 10–90 백분위 예는 route time 약 7.1–9.1시간, 정차 수 약 105–186, 서비스시간 약 3.4–5.6시간. 이는 마지막 마일 택배의 범위로, 자동차 중대형 화물차/부품 배송에 수치 전이하지 않는다. 출처: 위 논문 및 AWS 공개 설명.

익명화된 ID와 변환 좌표, travel time matrix가 추정값인 점을 구분한다. 실제 라스트마일 주행 시간을 모두 직접 측정한 자료 또는 실제 공장 납품 시간의 정답으로 부르지 않는다. 이번 시각에서 필요한 것은 train/test를 분리한 대회 설계, 경로와 실제/계획 정보의 구분, 알려진 시간창이 H를 넘는 사례를 만드는 구조적 참조다. OEM 작지·WIP·재고·종료가치 검증: 불가.

### 5.4 자동차라는 이유만으로 잘못 고르지 않기: Renault ROADEF 2005

공식 자동차 sequencing 문제: https://roadef.org/challenge/2005/en/sujet.php . 평가 절차 https://roadef.org/challenge/2005/en/procedure_eval.php ; 공지 https://roadef.org/challenge/2005/en/nouvelles.php . A 15, B 45, X 19 인스턴스가 평가 절차에서 구분된다. 대회 및 연구 목적으로 공개된 것으로 보며 상업적 재사용 허가: not found. 공식 공지는 checker 업데이트 및 ratio 특수값 관련 수정과 파일명/규격 변경을 기록한다. 인스턴스 바이트 수: not found.

이 대회는 자동차 생산 순서 최적화의 다목적 제약과 체커 변경 이력을 보는 데 적합하다. 실제 inbound truck, 가중 작지 지각과 백오더/재고 종료 가치를 제공하는 것이 아니다. 자동차라는 도메인 라벨만으로 이번 Q113의 정량 보정 자산으로 승격하지 않는다. 대회 목적함수의 우선순위 계수를 프로젝트 경제 단가로 가져오는 것도 금지한다.

## 6. 수치 범위의 전이 판정

| 출처 | 확인한 수치·단위 | 전이 가능 범위 | 전이 불가 |
|---|---|---|---|
| DIMACS | 800+240 인스턴스; 3/6기간; 재고 제약 | 데이터 규모, checker 검증, 기간 분리 시험 | 기간을 30초라고 간주, 라인 정지 단가 추정 | 
| Air Liquide | 고객 50–300, 차량/운전자 1–8, 1주–1개월; 최종 표의 LR 0.010024–0.034971 | 산업 재고경로 종료 경계 문제 및 수치 채점 절차 | TAKT 비용/개/틱과 LR의 혼용, 적정 K 결정 |
| OR-Gym | 30기간, lead 3/5/10, 할인 0.97 | 고정 외생 수요와 pipeline 테스트 | 실제 부품의 리드타임/할인율 추정 |
| SimOpt (s,S) | 평균 수요 100, 평균 lead 6일, 100일 run/20일 warmup | 이 예제에서 상태/비용 경계 테스트 | TAKT warmup을 20일로 정함 |
| SimOpt newsvendor | c=5,s=9,v=1, fractile 0.5 | 해당 단일기간 폐쇄형 해석 정답 | OEM 잔존가치가 구매가의 20%라는 주장 |
| DT-DISPO | 31,352 주문, 차량 120, 고유 일자 285 | 계획 시간창·운송 주문 형상 | 실제 완료·정지·지각 비용 |
| Amazon | 9,184 경로; 7.1–9.1h 등 논문 백분위 | 경로 입력 검증의 외부 비교와 분할 구조 | 자동차 부품 운행 파라미터 |

각 행 원천(순서대로):
https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ;
https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.1.pdf 및 https://roadef.org/challenge/2016/en/finalResults.php ;
https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ;
https://simopt.readthedocs.io/en/latest/models/sscont.html 및 https://simopt.readthedocs.io/en/latest/autoapi/simopt/models/sscont/index.html ;
https://simopt.readthedocs.io/en/latest/models/cntnv.html ;
https://doi.org/10.5281/zenodo.19052657 및 https://doi.org/10.1016/j.dib.2026.113019 ;
https://doi.org/10.1287/trsc.2022.1173 및 https://registry.opendata.aws/amazon-last-mile-challenges/ .

필요하지만 발견하지 못한 수치: 자동차 공장별 작지 지각 단가(통화/개/틱), 재고의 실제 처분가/기회비용, BOM WIP 잔여 완료비용, 종료 후 트럭과 운전자의 잔여 의무비, 30초 틱용 워밍업·쿨다운 보편 길이, 공장별 실제 재고부족과 라인 정지 비용을 같은 이벤트에서 연결한 공개 OEM 데이터, 정책별 종료가치 오차의 검증된 허용범위: 각각 **not found**. 예제의 기본값/대회 값으로 이 항목들을 채우지 않는다. 향후 내부 회계 원장·현장 이력·후속 실행에서 별도로 보정한다.

## 7. 재사용 자산의 입수·권한·보관 체크리스트

| 자산 | 취득 위치 | 권리 확인 | 확보 후 보존할 기준 |
|---|---|---|---|
| DIMACS | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing | 데이터/체커 라이선스 not found | small/large 원본, 체커, 버전, infeasible 목록, BKS 결측 |
| Air Liquide | https://roadef.org/challenge/2016/en/instances.php | 별도 허가 확인, not found | A/B/X 및 각 버전별 checker |
| HGS-IRP | https://github.com/vidalt/HGS-IRP | 명시적 LICENSE not found | 커밋, 명령·seed, 포맷 |
| 잡숍 데이터 | https://data.mendeley.com/datasets/rtzby7pv7m/1 | CC BY 4.0 | DOI v1, rar와 추출 파일별 해시 |
| PyJobShop | https://github.com/PyJobShop/PyJobShop | MIT | 패키지·솔버 버전·status·bound |
| JIT JSS | https://github.com/EdoF90/just-in-time-jss-setup-times | not found | 입력·출력·solver log |
| OR-Gym | https://github.com/hubbs5/or-gym | MIT | 과거 Gym API와 정확한 소스 버전 |
| Gymnasium | https://github.com/Farama-Foundation/Gymnasium | MIT | API 버전, 종료/절단 구분 |
| SimOpt | https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 | MIT | 논문 고정 스냅샷과 현재 버전 별도 |
| DT-DISPO | https://zenodo.org/records/19052657 | not found | 원본 MD5 및 자체 SHA-256, 변환 스키마 |
| BPI | https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 | 공식 확인 not found | XES/CSV, 이벤트/품목 매핑 |
| Amazon | https://registry.opendata.aws/amazon-last-mile-challenges/ | CC BY-NC 4.0 | 비상업적 권리 범위 내 train/test 분리 |
| Renault | https://roadef.org/challenge/2005/en/procedure_eval.php | 상업적 이용 not found | 세트/체커 수정 이력 |

위 표는 이번에 확인한 취득 경로이지 로컬에 모두 다운로드한 목록이 아니다. 재현 저장소에 다음 필드를 넣는 것을 제안한다. 데이터 파일 자체를 재배포하지 않고 fetch URL과 자체 checksum, 필요시 라이선스 허가를 보존하는 manifest 방식이다.

~~~yaml
artifact_id: dimacs-irp
source_url: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing
version: pending-download
download_sha256: pending-download
license: not-found
checker_version: pending-download
dataset_split: frozen-before-scoring
time_unit: native-period
quantity_unit: native-instance-unit
cost_unit: native-instance-unit
transformation: versioned-adapter
future_information: evaluator-only-unless-announced
run_id: board-policy-seed-horizon
~~~

실제 커밋 SHA·raw 해시·환경 lockfile·실행 결과는 실행 이후 기록한다. 빈 값을 임의 해시로 만들지 않는다. 원본 파일을 내려받은 경우 공식 명시적 권리 조건과 해시를 확인하고, 필요할 경우 별도 허가를 받은 뒤 제품 통합 여부를 결정한다. 코드 복사 없이 규격에서 수학적 테스트를 새로 구현하는 경로를 우선한다.

## 8. 독립 재현 시험의 실행 명세

### 8.1 Gate A — 소형 정확 해 및 종료 경계 (외부 자료의 구조를 우리 코드에 재구현)

아래 합성 테스트의 모든 수치는 이 보고서가 정한 반증 입력이며 외부 공장의 측정값이 아니다. 모델 참조는 PyJobShop 가중 지각(https://pyjobshop.org/stable/api/pyjobshop.html), OR-Gym 기간 비용 및 파이프라인(https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py), DIMACS 재고 제약(https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing), SimOpt 잔존가치(https://simopt.readthedocs.io/en/latest/models/cntnv.html)다.

| 사례 | 고정 입력 | 기대값 / 반증 기준 |
|---|---|---|
| A1 완료 직전/직후 | w=6, d=4, H=5, C=4/5/6/미관측 | 발생 지각비 각각 0/6/6/6. H=5의 미완료가 0이면 실패. 전체 C=6의 지각비 12 |
| A2 공정 WIP | 작업 2+3틱 직렬, d=4, w=6, H=4 | 첫 작업 완료, 두 번째 진행 중, 전체 C=5, H까지 지각비 0이나 후속 1틱에 6. H에서 전량 완료로 세면 실패 |
| A3 파이프라인 | 초기 0, 1기간 리드타임, 다음 기간 수요 1, 공급비 2, 미충족 1회 벌점 5, H=첫 기간 말 | A: 지금 발주, H비용 2, 전체비용 2. B: 끝 이전 발주 생략, H비용 0, 전체비용 5. 두 기간 모형에서 다음 기간의 지연 조달로 즉시 충족 불가. 이것은 lost-sale 1회 벌점 모형이며 TAKT 지각비와 동일하다고 가정하지 않음 |
| A4 BOM 동시 필요 | A,B 각각 1개로 1배치, 가용재고 상태 (2,0)와 (1,1) | 총 재고 모두 2지만 즉시 가능한 배치 0과 1. 재고 총량만 평가하면 실패 |
| A5 잔존가치 | 실제 폐쇄, x=2, 수요 D=1, c=5,s=9,v=1 | 이익 9+1−10=0; 종료 크레딧 한 번. 다음 실행의 초기 보유재고로 이어지는 계속 운영에 이 처분 크레딧을 중복 부과하면 실패 |
| A6 워밍업과 절단 | d=−2, C=3, w=6, 측정 시작 0, H=2 | 측정구간 지각비 12, 이전 미납 12는 이번 구간 재계상 금지, 다음 1틱 6, 물리 미납 상태는 계속 유지 |

A4의 즉시 생산가능 배치 수는 조립 배치 1개에 품목 k가 a_k개 필요하고 가용재고가 I_k일 때 floor(min_k I_k/a_k), 양의 a_k만 고려한다. 이는 우리 합성 예의 자재 제약으로부터 도출한 정확 해다. WIP와 이동 중 자재를 가용재고에 중복 합산하지 않는다. 공개 IRP 자체가 다품목 BOM을 제공한다는 주장은 아니다.

독립 오라클의 최소 Python 3 표준 라이브러리 예시(아직 실행한 결과가 아니라 실행할 테스트 코드):

~~~python
from fractions import Fraction
from math import floor

def late(d, c, w, a, b):
    assert a <= b and w >= 0
    end = b if c is None else min(c, b)
    start = a if c is None else min(c, a)
    return w * (max(0, end-d)-max(0, start-d))

def check_inventory(i0, receipt, consumption, lo, hi):
    assert i0 + receipt <= hi
    i1 = i0 + receipt - consumption
    assert i1 >= lo
    return i1

def batches(onhand, bom):
    return min(floor(Fraction(onhand[k], a))
               for k, a in bom.items() if a > 0)

def liquidation(x, d, c=5, s=9, v=1):
    return s*min(x,d) + v*max(x-d,0) - c*x

assert [late(4,c,6,0,5) for c in (4,5,6,None)] == [0,6,6,6]
assert late(4,5,6,0,4) == 0
assert late(4,5,6,4,5) == 6
assert late(-2,3,6,0,2) == 12
assert late(-2,3,6,2,3) == 6
assert check_inventory(2,3,4,0,5) == 1
assert batches({"A":2,"B":0},{"A":1,"B":1}) == 0
assert batches({"A":1,"B":1},{"A":1,"B":1}) == 1
assert liquidation(2,1) == 0
assert (2 > 0) and (2 < 5)  # A3: cost reversal
for d in range(-3,8):
    for c in range(0,9):
        for h in range(0,9):
            a = h // 2
            exact = 6*sum(d <= t < c for t in range(h))
            assert late(d,c,6,0,h) == exact
            assert late(d,c,6,0,a)+late(d,c,6,a,h) == exact
~~~

A3는 이 단순 비교를 실제 코드의 2기간 주문/입고/미충족 이벤트 재현으로 바꾸어야 한다. 위 assert는 산술 정답만 검사하며 물리 시뮬레이션을 이미 검증한 것이 아니다. 기준 식·미도래 납기·부분 인도·초기 미납을 TypeScript shadow ledger에서도 검사한다. 실제 H 경계 이벤트 순서를 고정하고, 관측구간이 바뀌어도 같은 전체 경로의 비용 합이 동일해야 한다.

**무효화:** 정수 오라클과 한 단위라도 다름, 상태/물량 보존 위반, 같은 로그에서 회계 수정만 했는데 이벤트 순서가 변함, 실제 폐쇄와 시간절단이 같은 상태 처리로 섞임. 부동소수점이면 시험 전에 허용오차를 정의한다. 검사 코드를 기존 장부의 함수 호출로만 작성하면 독립성이 사라지므로 별도 구현한다.

### 8.2 Gate B — 공개 인스턴스와 독립 채점기

1. DIMACS small T=3 및 일부 공통 그룹으로 포맷 개발. T=6 또는 원래 분리된 large 그룹으로 검증한다. 같은 좌표/고객 베이스의 high/low 변형을 개발과 검증에 나누어 넣지 않는다. infeasible 두 사례는 expected-invalid로 동결한다. 공식 checker와 결과가 다르면 원인을 찾고, 임의로 BKS에 맞추기 위한 비용 계수 변경은 금지한다. 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .
2. Air Liquide A에서 입출력 규격을 검증하고 X를 보류. 유효한 해가 checker에서 feasible 판정을 받고 거리·시간·숙박 비용 및 공급량을 같은 단위로 채점하는지 확인한다. H를 이동한 자체 변형에서는 기존 BKS가 아니라 수정된 독립 checker/수지식이 기준이다. 출처: https://roadef.org/challenge/2016/en/instances.php .
3. Deliktaş 인스턴스와 PyJobShop: 적어도 각 크기 그룹에서 미리 정한 인스턴스를 선택하고, 공정 종료 시각표를 export. H를 공정 중간, 납기, 완료 직후에 둔다. 전체 비용과 분할 기간 비용의 합이 같은지 비교한다. 솔버 optimum 주장은 증명이 있는 경우만. 출처: https://data.mendeley.com/datasets/rtzby7pv7m/1 ; https://pyjobshop.org/stable/api/pyjobshop.html .
4. OR-Gym의 동일 수요·리드타임 배열과 SimOpt 소형 예제에서 미납·재고·미도착 입고의 연속성을 검사한다. 실제 종료형은 newsvendor로만 분리 검증한다. 출처: https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://simopt.readthedocs.io/en/latest/models/sscont.html ; https://simopt.readthedocs.io/en/latest/models/cntnv.html .
5. 실데이터 DT-DISPO 및 BPI는 사용 권리를 확인한 뒤에만 입력/검열 어댑터를 시험한다. 실제 완료·실제 OEM 단가가 없으면 그 칸을 not found로 남긴다. 출처: https://doi.org/10.5281/zenodo.19052657 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 .

공개 인스턴스가 기존 일반 조사에서 다룬 데이터와 중복되더라도, 이번 단계의 독립 checker와 정확한 버전·음성 대조 사례가 새로 검증할 핵심이다.

**무효화:** 공식 feasible/objective 판정 불일치, 알려진 infeasible 인스턴스가 feasible로 처리됨, 결측 BKS를 최적해로 사용, 보류 데이터로 계수 조정, 비용·재고 단위 혼용, 임의의 누락값 채움. 외부 자료의 라이선스 미확인 시 해당 시험은 보류로 기록한다. 제품 전체 합격과 개별 공개시험 합격을 구별한다.

### 8.3 Gate C — TAKT의 실제 짝 비교 및 독립 보류판

기준: EU-LEIPZIG 29대 기존 정책의 봉인 기준판. 대안: 강제 빈 복귀 제거/머무름. 동일한 외생 발행 목록·작지 ID·due·quantity, 초기 재고/WIP/차량과 법규를 고정한다. 이전 15짝은 개발용으로만 사용. 내부 기준: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md ; 프로젝트 첨부 공개 원천 not found.

- C0 기존 로그에서 legacy, A(0,H), 정지비, 운송비, 보유비를 재계산. 행동이 바뀌지 않는 shadow ledger 우선. 비용차가 과거 결론을 바꿀 수 있으나 방향을 미리 확정하지 않는다.
- C1 각 팔에서 H 상태를 완전 저장. 작지 ID/due/q/remaining, 가용·예약 재고, WIP 위치/잔여 작업시간, 운송 중 적재와 입고예정, 운전·휴식의 잔여 상태를 보존. 재고가 (node,item) 수량뿐이면 가상 귀속과 실제 lot ID를 구별한다.
- C2 같은 후속 기준 정책 rho로 상태마다 연장. 코호트 drain(신규 주문 억제)과 계속 운영(동일 신규 외생 주문 유지)은 서로 다른 실험 팔로 기록한다. Drain을 계속 운영 가치라고 부르지 않는다. 1/2/4/8일 등의 길이 후보를 개발에서 검토할 수 있으나 이는 기존 보고서의 설계 격자이지 문헌 권장 길이가 아니다. 비용과 미결 상태가 안정되지 않으면 계속 미해결로 표기한다.
- C3 파라미터를 고정하고 기존에 보지 않은 Leipzig 시드 및 사전 지정 Škoda 판에서 검증. 이미 사용한 시드 범위를 조회하여 중복을 방지한다. 시드 수는 기존 승인 마진에 대한 예비 분산/검정력으로 사전등록하며 숫자만 보고 충분하다고 가정하지 않는다. 승인 비용·OTIF 마진 수치: not found. 기존 판정 계약을 재사용한다.
- C4 고정된 외생 수요에 대해서만 H 경계를 여러 위치로 이동하고 K를 증가시킨다. 의무나 경로를 바꾸지 않고 단순히 비용을 장부 밖으로 옮긴 악용 팔, H 직전 배송 생략 팔, WIP만 쌓는 팔, H 직전 트럭 출발 팔을 반례로 생성한다. 같은 H 내에서만 짝 차이 비교; 다른 H끼리는 같은 노출 기간 또는 고정 코호트로 별도 정규화.

난수의 재현 기준은 SimOpt 독립 스트림·공통 난수 관리(https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 )에서 참조한다. 외생 사건 난수는 seed/source/entity/occurrence 같은 안정적인 키에 대응시키거나 사전 생성 이벤트 테이프로 고정하고 해시를 보존한다. 분기마다 난수 호출 횟수가 달라져도 공통 외생 사건이 바뀌지 않아야 한다. 정책의 내생 결과 자체를 강제로 동일하게 만들지는 않는다.

### 8.4 장기 기준과 근사 종료가치의 차이를 측정

j번째 독립 짝에서

$$
\Delta_j^{\rm oracle} =
[J_{\rm accrued}^B(H)+F^\rho_K(S^B_{H,j})]
-[J_{\rm accrued}^A(H)+F^\rho_K(S^A_{H,j})],
$$

$$
e_j=\Delta_j^{\rm proxy}-\Delta_j^{\rm oracle},
\qquad
MAE_\Delta=m^{-1}\sum_j |e_j|.
$$

A/B는 비교 정책, m은 독립 시드 짝 수, F는 H 이후의 증분 비용(남은 의무를 제외할 수 없으면 미해결 표시 포함), e는 동일 짝의 근사와 장기 기준의 차이(비용단위). 동일 후속 정책이라도 서로 다른 상태에 대한 성능을 비교하는 것이며 절대적 최적 정책 가치는 아니다. 각각의 정책을 계속 운용하는 추가 대조도 기록한다. 근사의 목적은 절대 비용보다 **정책 차이의 크기와 방향**을 보존하는지 확인하는 것이다.

짝 차이의 평균과 신뢰구간을 기록한다. 짝 간 독립이며 통계적 근사 조건이 성립한다면,

$$
\bar\Delta=\frac1m\sum_j\Delta_j,\quad
s_\Delta^2=\frac1{m-1}\sum_j(\Delta_j-\bar\Delta)^2,\quad
CI_{95\%}=\bar\Delta\pm t_{m-1,0.975}s_\Delta/\sqrt m.
$$

통계 및 공통 난수의 근거는 기존 일반 조사 및 SimOpt 실험 프레임워크: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q113/webgpt.md ; https://doi.org/10.1287/ijoc.2023.1273 . 기말 재고/재공 근사값의 계수는 개발 데이터에서만 추정하고 고정한다. 경제 마진 delta_J, 서비스 허용 마진 delta_OTIF는 프로젝트의 기존 계약을 사용한다. 새 마진을 본 보고서가 임의로 확정하지 않는다.

**무효화 조건을 사전에 명시:**

| 대상 | 불합격 조건 |
|---|---|
| 산술 보정 | 동일 경로의 구간합≠전 기간 발생비, 초기이월 중복, 미완료 비용 누락 |
| 후기 연기 정책 | 실질적 비용 절감 없이 같은 의무를 단순 이월한 반례가 장기 기준보다 유리하게 판정됨 |
| 기말 상태 | H에서 재고/WIP/운송 중 물량 소멸, 같은 부품 중복 집계, 새 법규 위반이나 서비스 코호트 분모 변경 |
| 후속 기간 | K 증가에도 비용차·미납·물리 상태 차이가 안정되지 않음에도 충분하다고 선언함 |
| 근사 가치 | held-out에서 장기 기준이 명확히 열등하다고 판정한 정책을 경제 마진 밖에서 우월로 판정하거나 사전등록 오차 허용치 위반 |
| 자료 전이 | 공개 인스턴스에서 통과했으나 자동차 보류판에서 반례 실패; 공개 자료 성공만으로 TAKT 적합 판정 |

비용차가 허용 마진 내이거나 신뢰구간이 넓어 판단이 불가능하면 개선/악화가 아닌 보류. 위 무효화 규칙은 프로젝트에 제안하는 판정이며 해당 논문들이 이 TAKT 판정 계약을 승인했다는 의미는 아니다.

## 9. 무엇을 현재 검증했다고 말할 수 있는가

이번 연구는 GitHub 일반 조사 원문 확인, 웹 검색, 공개 규격과 코드·메타데이터를 읽고 비교하여 시험 자산과 접근 조건을 정리한 문헌/자산 조사다. 자료 전체를 내려받아 checksum을 검증하거나 외부 checker/solver를 실제 실행하거나 TAKT를 수정·실행하지 않았다. 보고한 수치에는 논문 및 공개 페이지의 보고값, 예제의 설정값, 본 보고서가 유도한 산술 해만 포함한다. 실제 TAKT 정책 비용 변화·통계적 합격 결과는 **not found**.

특히 다음 한계가 있다.

- ROADEF v2.1 본문/화면 일부는 확인했으나 현재 v2.2 규격 접근은 타임아웃, 규칙 PDF 화면 확인은 캐시 실패하여 열람 가능한 텍스트만 활용했다. 다른 버전과의 호환성은 추정하지 않았다.
- Deliktaş 및 BPI의 일부 출판사/원본 저장소 접근은 제한되었으며 메타데이터·확인 가능한 공개 설명을 이용했다. DT-DISPO/BPI 등의 라이선스 미확인은 미확인으로 유지한다.
- 자료 크기 및 라이선스가 not found인 경우가 많다. 논문·코드·데이터·체커의 권한을 개별 확인해야 한다. 상업 이용 권한이 제한되는 자산은 실제 도입 후보에서 분리한다.
- H의 경계 포함 의미, artificial truncation을 기본 가정하는 것, 개발/보류 그룹, 소형 반례, 상태 인계의 공통 정책은 사용자가 개별 승인하지 않은 연구 설계 선택이다. 실제 종료형 판이 있으면 별도의 폐쇄 목적을 사용한다.
- 현재 내부 장부에 원재료 구입비, 잔여 계약, 취소, 부분 납품 의미가 실제로 어떻게 구현되어 있는지는 코드/원시 로그를 이번에 검토하지 않아 not found. 실제 단가는 외부 공개 자산으로 검증되지 않았다.

따라서 연구 결과의 첫 구현은 알고리즘을 교체하기보다 **독립 채점 및 데이터 회귀 시험**이어야 한다. 공개 근거를 통해 장부의 오류를 판정할 수 있는 기반을 마련한 후, 종료가치의 추정과 정책 변경을 별도 실험으로 승격한다.

## 10. 이번 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 권고 | 지원하는 공개 근거 |
|---|---|
| Q113-data-1. 종료 지각비를 독립 정확 스케줄/구간합으로 검증한다. | https://pyjobshop.org/stable/api/pyjobshop.html ; https://data.mendeley.com/datasets/rtzby7pv7m/1 |
| Q113-data-2. 재고·배송·운송의 경계 수지를 독립 체커와 알려진 infeasible 사례로 검사한다. | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| Q113-data-3. 계획기간이 짧아 종료 직후 부족이 가려지는 반례와 A/X 보류 검증을 추가한다. | https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.1.pdf ; https://roadef.org/challenge/2016/en/instances.php |
| Q113-data-4. 끝 상태 백오더/파이프라인은 소멸시키지 않고 실제 종료와 절단을 분리한다. | https://github.com/hubbs5/or-gym/blob/master/or_gym/envs/supply_chain/inventory_management.py ; https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/ |
| Q113-data-5. 워밍업 후 상태 유지·공통 외생 난수·재현 버전을 독립 검증한다. | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 ; https://simopt.readthedocs.io/en/latest/models/sscont.html |
| Q113-data-6. 실제 폐쇄형의 잔존가치는 해석 정답으로 검증하되 예제 단가를 OEM에 전이하지 않는다. | https://simopt.readthedocs.io/en/latest/models/cntnv.html |
| Q113-data-7. 실제 운송 시간창과 이벤트 검열은 공개 실데이터로 시험하되 권리·누락·완료 의미를 확인한다. | https://doi.org/10.5281/zenodo.19052657 ; https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| Q113-data-8. 공개 소스의 접근 가능성과 재사용 허가, 외부 benchmark의 결과와 TAKT 장기 순위 검증을 구별한다. | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository ; https://github.com/vidalt/HGS-IRP ; https://registry.opendata.aws/amazon-last-mile-challenges/ |
