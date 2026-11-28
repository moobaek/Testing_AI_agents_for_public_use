---
id: H1-webgpt-data
question_id: H1
domain: logistics
source: webgpt-data
title: 지각 비용 가설 · 연구자료 — 지평 끝 효과 · 미완료 작업의 지각 정의 · 기간 누적 비용 · 우측 절단
origin: tools/claude-dev/v1309-late-cost-censoring-research (무백 11-28 08:41)
---
# H1 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 유한 물류 시뮬레이션의 지각 장부 왜곡을 검증할 수 있는 공개 데이터·벤치마크·오픈소스

조사 기준일: 2026-11-28. 연구 질문 H1의 재사용 가능한 증거 관점에 한정한다.

## 0. 요약 및 기존 조사와의 관계

기존 일반 조사 파일을 GitHub master에서 직접 읽었다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/H1/webgpt.md (읽은 blob SHA: fee0f35fb75b1330a449f45e9f9e786185d980b7). 기존 보고서의 end effect, terminal value, weighted tardiness, right censoring, clean-out, CRN 이론을 다시 나열하지 않고, 이번에는 그 개념을 **실제로 시험할 수 있는 입력 자료·실행 코드·평가 프로토콜·독립 정답**을 수집했다.

핵심 발견은 세 가지다.

1. **직접 검증 가능:** Ciw는 미완료 기록을 기본적으로 누락하는 API와 이를 명시적으로 포함하는 API를 모두 공개하며, 미완료 고객이 있는 결정론적 예제까지 제공한다. Stockpyl은 매 기간 음수 재고에 대한 비용과 별도의 종료 상태 비용을 코드/API로 분리한다. 이 둘은 우리 장부의 문제를 재현하고 수정 검증하기에 가장 가깝다. 출처: https://ciw.readthedocs.io/en/latest/Guides/Simulation/results.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html
2. **벤치마크 관행 확인 가능:** OR-Library의 가중 지각 인스턴스는 전체 작업 집합의 완결된 지각을 채점한다. Marques 등의 동적 job-shop 공개 패키지는 일정 수의 처리 작업과 warm-up을 사용한다. EURO–NeurIPS 동적 차량경로 대회는 마지막 epoch에서 미처리 요청을 모두 must-go로 만드는 명시적 종료 계약을 제공한다. 단, 이들은 서로 다른 목적함수이며 모두가 같은 경제적 비용을 뜻하지 않는다. 출처: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://github.com/nuno-a-marques/drss ; https://ortec.github.io/euro-neurips-vrp-2022/
3. **실제 산업 구조까지의 확장 가능:** 자동차 제조사의 14일 다계층 생산망 입력 데이터(28,049 제품, 12 노드, 11 연결)와 독일 운송업체의 31,352 운송 레코드를 확보할 수 있는 공개 원천을 발견했다. 그러나 자동차 작지의 release/due/actual completion/미완료 상태/수량/손해 단가/동일 시드 두 정책을 모두 갖춘 정답 데이터는 **not found**다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 ; https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657

따라서 이 관점에서의 표준 수정 판정은 다음처럼 제한적으로 내린다. **현재 비용이 선형 시간 손해를 뜻한다면, H까지 기간별로 지각 미완료 수량에 비용을 누적하는 것을 주 평가 장부의 기본 구현으로 권고한다.** 미완료 상태를 기록하는 것과, 종료 이후 실제 완료까지 기다리는 별도 실험은 각각 다른 목적을 갖는다. 미래 비용은 별도의 terminal value 추정으로 구분한다. 이 정확한 TAKT 사례에 대해 통일된 산업 벤치마크나 국제 표준의 특정 공식을 찾았다는 뜻은 아니다. 아래에는 문헌/공개 코드가 확립한 사항과 이 보고서의 응용 제안을 구분한다.

### 조사 범위와 증거 등급

일반 웹 검색으로 공식 벤치마크 사이트, 저자 공개 저장소, 출판사 논문 페이지, 데이터 아카이브, 패키지 설명서를 교차 확인했다. 검색 축은 finite horizon inventory terminal cost, incomplete simulation records, dynamic job-shop dispatching benchmark, weighted tardiness instances, dynamic VRPTW competition, automotive multi-echelon network, freight trip data, survival RMST, common random numbers reproducibility였다. Deep Research는 사용하지 않았다.

- A: 원저자 또는 공식 유지보수자가 제공한 데이터/소스/실행 설명/검증 기준이 확인된 자료.
- B: 공개 산업 자료 또는 벤치마크로서 문제의 일부만 직접 검증할 수 있는 자료.
- C: 사용 가능한 통계/실험 도구이며, 우리 문제의 타당성은 별도 입력과 실험 설계에 의존하는 자료.
- not found: 조사한 원천에서 확인하지 못한 항목. 존재하지 않는다는 전칭 판단은 아니다.

확인 수준은 공개 문서와 데이터 등록정보, 일부 API/README까지다. ZIP, XLSB, CSV 전체를 이 채팅에서 다운로드·파싱하거나 외부 프로그램 전체를 설치·실행한 것은 아니다. 따라서 파일 크기는 등록정보에 나온 값만, 인스턴스 수는 저자 명시값 또는 명시된 조합의 산술 결과만 제시한다. 전체 버그 목록이나 최신 버전의 완전성은 보증하지 않는다. 아래의 회귀시험은 새로 설계한 사례이지 이미 출판된 관측 자료가 아니다.

## 1. 검증 대상과 정확한 정답 계약

### 1.1 세 종류의 비용을 섞지 않는다

문제 입력에 따르면 Leipzig 판은 30초/tick, 24,780 tick(약 8.6일)이고, 작지에는 release, due, quantity가 있다. 프로젝트 내부 설명 및 이번 요청에 따른 값이며 공개 산업 실측치로 취급하지 않는다. 15쌍의 빈 복귀 제거 실험에서 정시율 +3.06%p, 평균 지각 비용 증가(구간은 0을 포함)라는 정보는 사용자 제공 잠정 결과다. 원시 15쌍의 작지 로그와 실제 비용 수치는 이 조사에 제공되지 않았다.

기호: $H$는 관찰 종료 경계(tick), $a_j$는 작지 release tick, $d_j$는 고정 due tick, $C_j$는 완전 종료 tick(미관측이면 unknown), $q_j$는 주문 수량(unit), $r_j$는 단가(cost/unit/tick), $w_j=q_jr_j$, $x^+=\max(x,0)$. 비교 cohort $J$는 두 팔에서 사전에 같은 기준으로 정한다. 우선 모든 작지가 release 이후에 완료되고, $0\le a_j\le d_j$, 수량 및 단가가 일정하며, 부분 완료로 벌금이 감소하지 않는 경우를 가정한다. 기존 시작 미납과 부분 출하 예외는 뒤에서 다룬다.

현재 장부와 수정 장부의 독립 계산 정답은 다음과 같다.

$$
L_{\mathrm{close}}(H)=\sum_{j\in J:C_j\le H}w_j(C_j-d_j)^+.
$$

$$
L_{\mathrm{open}}(H)=\sum_{j\in J:C_j>H}w_j(H-d_j)^+,
\quad
L_{\mathrm{accrued}}(H)=L_{\mathrm{close}}(H)+L_{\mathrm{open}}(H).
$$

여기서 미완료는 $C_j>H$라는 사실만 사용한다. 실제 $C_j$를 임의로 H 또는 H+1로 대체하여 최종 지각을 계산하는 것이 아니다. $[t,t+1)$ 단위 틱의 상태를 사용하고 완료 tick C에서는 더 이상 비용을 누적하지 않는다는 경계 규칙을 선언하면,

$$
L_{\mathrm{accrued}}(H)=
\sum_{t=0}^{H-1}\sum_{j\in J}w_j I(d_j\le t<C_j,\ a_j\le t).
$$

이것은 유한 합의 순서 교환으로 성립하는 항등식이다. $C_j$가 unknown이면 t<H에서는 해당 주문이 여전히 open인지 상태 로그로 확인하면 된다. 전체 완료 후에는 다음 표준 벤치마크의 목적식과 정확히 대응한다.

$$
L_{\mathrm{eventual}}=\sum_{j\in J}w_j(C_j-d_j)^+.
$$

근거가 되는 공개 구현의 정의: OR-Library의 전체 가중 지각 식 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; Stockpyl의 기간별 stockout 비용 https://stockpyl.readthedocs.io/en/latest/api/datatypes/supply_chain_node.html . 위 식 자체는 그 자료를 우리 비용 정의에 대응시켜 도출한 식이며 논문의 직접 인용이 아니다.

종료 이후 예측 비용은 $V_H(X_H)$로 따로 둔다. 예를 들어 $L_{\mathrm{accrued}}(H)+V_H(X_H)$의 두 번째 항은 미완료 작지의 미래 지각과 현재 재고·운송 상태의 미래 영향을 추정하는 값이다. 이미 누적한 손해를 두 번 더하지 않는다. Stockpyl의 terminal stockout cost는 이 구분을 코드 수준에서 확인할 수 있는 비교 대상이지 우리 계수의 정답이 아니다. https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html

### 1.2 재현 가능한 최소 반례 (신규 합성 데이터; 공개 외부 관측치 아님)

H=10 tick, 모든 작지 release=0, q=1, r=1이라고 놓는다. 같은 세 주문을 두 정책에 입력한다.

| 작지 | due tick | 기준 A 완료 | 신규 B 완료 | A 기존 지각비 | B 기존 지각비 | A H까지 누적 | B H까지 누적 |
|---|---:|---|---|---:|---:|---:|---:|
| J1 | 5 | 4 | 4 | 0 | 0 | 0 | 0 |
| J2 | 6 | open | 7 | 0 | 1 | 4 | 1 |
| J3 | 8 | open | 8 | 0 | 0 | 2 | 0 |
| 합계 | | | | 0 | 1 | 6 | 1 |

정시율은 A=1/3, B=2/3. 기존 지각비의 차이 B−A=+1인데 수정된 차이는 −5다. 이 반례는 지각 장부만으로 정책 방향이 반전할 수 있음을 보인다. 실제 15쌍이 반드시 반전된다는 증거는 아니다. 독립 계산 근거: 위의 유한합과 OR-Library의 완료 지각 정의, Stockpyl의 기간별 비용 정의(각각 https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://stockpyl.readthedocs.io/en/latest/api/datatypes/supply_chain_node.html ).

OTIF는 사용자의 주문 단위 정의에 맞춰 다음처럼 고정한다. 실제 수량을 모두 채워야 완료로 인정한다고 가정한다.

$$
J_H=\{j:0\le d_j\le H\},\quad
OTIF_H=\frac{\sum_{j\in J_H} I(C_j\le d_j)}{|J_H|}.
$$

분모가 0이면 NA로 기록한다. 두 팔의 동일한 주문 cohort가 존재하도록 외생 수요를 고정한다. due 이전에 조기 종료된 관찰에서는 이 binary 값조차 아직 확정되지 않을 수 있으나, due가 H 이하인 집합에서는 H에 확정된다. H에서 due=H, open인 작지는 on-time 실패이나 누적 지각 시간은 아직 0이다. 이것은 경계상 정상이다. 실제 OTIF의 공급 계약별 정의 및 완결 수량은 프로젝트가 명시해야 한다.

## 2. (b) 가중 지각 및 동적 배차 규칙: 공개 인스턴스와 실행 패키지

### D1. OR-Library single-machine total weighted tardiness (A)

**원천:** J. E. Beasley (1990), “OR-Library: Distributing Test Problems by Electronic Mail”, Journal of the Operational Research Society, 41(11), 1069–1072. https://doi.org/10.1057/jors.1990.166 . 해당 가중 지각 자료의 공식 명세: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html . H. A. J. Crauwels, C. N. Potts, L. N. Van Wassenhove (1998), “Local Search Heuristics for the Single Machine Total Weighted Tardiness Scheduling Problem”, INFORMS Journal on Computing 10, 341–350 (공식 인스턴스 설명에 원 논문 서지 명시).

**획득 및 권리:** 위 wtinfo 페이지 하단의 파일 링크에서 wt40, wt50, wt100 및 wtopt40, wtopt50, wtbest100a, wtbest100b를 받는다. OR-Library의 법적 안내는 제공 자료를 MIT 조건으로 자유 이용할 수 있다고 명시한다. https://people.brunel.ac.uk/~mastjjb/jeb/orlib/legal.html . 저작권·허가문을 함께 보존한다.

**규모와 포맷:** 40/50/100 작업 규모별 125개, 총 375개 인스턴스. 각 인스턴스에서 n개의 처리시간, n개의 양수 가중치, n개의 납기 순으로 정수가 들어 있다. 처리시간 1–100, 가중치 1–10의 이산 균등 생성; 납기 범위 및 tardiness factor는 각각 0.2, 0.4, 0.6, 0.8, 1.0의 조합으로 생성한다. 원천 설명상 최대 파일 wt100은 약 230 KB. 모두 저자 명시값이다. https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html

**정확한 채점:** 모든 작업은 시간 0부터 가능하며 한 기계에서 중단 없이 처리한다. 순열 $\sigma$에 대해

$$
C_{\sigma(k)}=\sum_{\ell=1}^k p_{\sigma(\ell)},
\quad
Z(\sigma)=\sum_{j=1}^n w_j\max(0,C_j-d_j).
$$

$p_j$는 처리시간, $w_j$는 시간당 지각 가중치, $d_j$는 납기. 목적은 전체 n 작업에 대한 최소 Z다. 미완료 작업을 삭제하여 채점하는 규칙이 아니다. 위 공식 데이터 명세가 직접 근거다.

**재사용 실험:** 공개 순열 인스턴스를 우리 독립 장부 테스트에 사용한다. 순열을 FIFO, SPT 등으로 정하고 (1) 전체 완료 채점, (2) 임의의 H에서 잘린 현재 장부, (3) H에서 미완료 보정 장부, (4) H까지 tick별 누적을 네 방식으로 계산한다. 후자의 두 방식은 모든 순열과 H에서 같아야 한다. H가 전체 완료시각을 넘으면 세 장부가 모두 같아야 한다. 이 실험은 공개 입력에 새 관찰 절단을 추가한 것이다.

**검증 가능/불가능/결함:** 비용 계산의 수학적 정확성, 파서, 완료 집합 보존, H 민감도에는 적합하다. 공장 간 운송, BOM 결품, 동적 arrivals, dock, 운전자 규정, 실제 자동차 벌금률은 포함하지 않는다. 저자 웹페이지는 40 작업 중 124개 및 50 작업 중 115개 최적값을 제공한다고 명시하며, 나머지와 100 작업 파일에는 당시 best-known 값도 포함된다. best-known을 증명된 최적값으로 다루면 안 된다. 후속 연구로 갱신된 모든 최적값을 이번 조사에서 재확인한 결과는 not found. https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html

### D2. Marques–Figueira–Guimarães dynamic dispatching rule selection systems (A, 라이선스 주의)

**원천:** Nuno Marques, Gonçalo Figueira, Luis Guimarães (2025), “Dynamic dispatching rule selection for the job shop scheduling problem”, Computers & Industrial Engineering, 210, 111471. https://doi.org/10.1016/j.cie.2025.111471 . 공개 실험 저장소: https://github.com/nuno-a-marques/drss . 이 논문의 Data availability가 해당 저장소를 지목한다.

**획득:** README의 drss-prs.zip, drss-rtrs.zip(Java source), prs-runs-processor.py, 실행 설명과 reference score 표를 사용한다. javac/java로 컴파일·실행하며 README에는 Linux/Windows 명령 예제가 있다. PRS는 일정 시간마다 규칙을 고르고 RTRS는 기계 유휴 이벤트에서 고르는 비교 구조다. testMode=validation/test, instanceToTest, episodes, windowInterval 등을 변경할 수 있다. 출처: https://github.com/nuno-a-marques/drss

**라이선스:** 저장소 최상위 목록에서 LICENSE 파일이 확인되지 않았다. 코드 및 데이터의 명시적 재배포·상업 이용 허가: not found. 논문 공개 열람과 코드 재사용 권한은 별개이므로 출처를 참고해 독자적으로 구현하거나 저자 허락을 확인한다. 압축 내부 라이선스는 직접 열지 않았으며 not found로 처리한다.

**규모:** 저자 README에서 validation/test 공통 20 machines, 2,500 processed jobs/episode, 작업당 2–14 operation. 최대 처리시간 ptMax는 validation 50/100, test 50/100/200. 부하 u는 validation 0.83/0.87/0.93/0.96, test 0.80/0.85/0.90/0.95/0.97; 납기 allowance factor는 validation 2.5/3.5/5/7, test 2/3/4/6/8. 조합당 100 replications. 따라서 전체 조합을 모두 실행하면 validation 4×4×2×100=3,200 episode, test 5×5×3×100=7,500 episode이다(README 값의 산술). 압축 파일 크기: not found. https://github.com/nuno-a-marques/drss

**종료·채점:** README는 2,500 jobs 처리 완료에서 episode 종료, 최초 500 jobs warm-up 제외를 명시한다. 나머지 2,000 jobs를 이용해 지각 성능을 평가하는 방식이다. 각 조건의 성능 평균을 제공 reference로 정규화하고 기하평균을 내는 평가도 명시되어 있다. 즉 달력 시각 H만 고정해 그 이전에 닫힌 비용을 합산하는 우리 방식과 다르다. 단, '최초 500'과 '2,500 processed'가 정확히 release 순서 고정 ID인지 또는 completion 순서인지, 압축 속 Java 구현의 세부 기록까지 확인하지 못했다. 따라서 이 자료 자체가 fixed release cohort를 보장한다고 단정하지 않는다. https://github.com/nuno-a-marques/drss

**활용:** 같은 scenario/seed에서 우리 배차 규칙의 우선순위 모델을 단순 job-shop으로 축소 비교할 수 있다. 공개 reference score는 재현 점검에 유용하나, 해당 점수를 TAKT 비용과 같다고 볼 수 없다. 부하와 납기 허용도의 조합은 H artifact가 고부하에서 확대되는지 조사할 스트레스 설계에 사용한다. 정확히 두 팔이 동일 ID를 처리한 집합을 비교하도록 우리 테스트에는 사전 release cohort를 추가한다.

**검증 한계:** 차량, BOM, 실제 업체 손해 단가, 상이한 품목의 q×r이 포함된 우리 장부 검증은 별도다. 동일 완료 수로 종료하더라도 정책마다 처리된 ID 구성과 종료시각이 달라질 수 있다. 코드 버그의 독립 재현 또는 검증된 공개 defect 목록: not found. 이 보고서는 벤치마크 README의 평가 규칙과 사용 가능성을 확인한 것이며 논문 결과의 독립 재실행은 아니다.

## 3. (a), (c) 종료조건과 기간 누적 비용의 실행 가능한 참조: Stockpyl

### D3. Stockpyl finite_horizon_dp 및 multi-echelon simulation (A)

**원천:** Lawrence V. Snyder (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation”, INFORMS TutORials in Operations Research, pp. 156–197. https://doi.org/10.1287/educ.2023.0256 . 관련 교재 Snyder & Shen (2019), Fundamentals of Supply Chain Theory, 2nd ed., Wiley (패키지 문서의 절 번호 기준). 공식 코드: https://github.com/LarrySnyder/stockpyl ; 공식 문서: https://stockpyl.readthedocs.io/en/latest/ ; 설치: https://pypi.org/project/stockpyl/ .

**획득과 라이선스:** pip install stockpyl, 또는 GitHub clone 후 tests, datasets, notebooks, src/stockpyl을 확인한다. MIT. 저자 튜토리얼에서 사용한 notebook 및 예제 인스턴스가 공개되어 있다. 문서와 설치된 패키지 버전이 같도록 고정한다. 총 고정 벤치마크 수 및 코드 전체 크기: not found. 데이터 파일이 별도 원저자 자료를 재배포하는 경우는 별도 라이선스 확인이 필요하다. https://github.com/LarrySnyder/stockpyl ; https://pypi.org/project/stockpyl/

**A. finite-horizon 종료 상태를 실제 코드에서 확인.** single-echelon stochastic inventory DP API는 num_periods, holding_cost, stockout_cost, terminal_holding_cost, terminal_stockout_cost, purchase_cost, fixed_cost 등의 인수를 구별한다. 공식 종료 비용은

$$
\theta_{T+1}(x)=h_T x^+ + p_T x^-,
\quad x^-=\max(-x,0).
$$

$x$는 순재고(unit), $h_T,p_T$는 종료 양수재고/음수재고에 대한 단위당 비용. 이 terminal cost와 각 기간 비용은 별개 인수다. 설정한 demand 분포와 비용에 대한 최적 기대 할인비용, cost matrix, order-up-to 등의 결과를 반환한다. https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html

**재현 제안:** 짧은 T, 긴 T, terminal_stockout_cost=0 및 양수 조건을 같은 수요 모델로 비교한다. 어떤 상태와 행동이 종료 계수에 민감한지 기록한다. 저자가 쓰는 terminal coefficient를 자동차 지각 단가라고 간주하지 않는다. 0/양수 비교의 근거는 공개 API이며 결과는 이 보고서에서 계산하지 않았다. 이는 rolling horizon end effect의 감도를 시험하는 소형 대리 실험이다. 미래 상태 가치의 실제 정확성은 더 긴 run 및 외부 손해 자료로만 확인한다.

**B. multi-echelon 비용 장부.** 공식 시뮬레이터는 단계별 다품목, BOM, 수요, 보충 정책, 공급 중단을 모델링하며 기간별·노드별 state variables를 표/CSV로 출력한다. stockout_cost는 backorder 조건에서 unit/period 비용이다. 관측 종료 시에도 미납은 재고 상태에서 사라지지 않는다. 선형 비용의 형태는

$$
b_t=p_t(-IL_t)^+,
\quad G_T=\sum_{t=1}^{T}[h_t(IL_t)^+ +p_t(-IL_t)^+],
$$

여기서 $IL_t$는 해당 단계/품목의 기말 순재고, $h_t,p_t$는 cost/unit/period. 다른 in-transit 등의 비용은 별도 항이다. 관련 API/상태 변수: https://stockpyl.readthedocs.io/en/latest/api/datatypes/supply_chain_node.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html . 다단계에서 동일 재고·백로그를 두 단계에서 중복 청구할지는 경제적 정의에 달려 있다.

공식 출력의 IL, BO, HC, SC, TC 및 DMFS/FR을 비교한다. BO는 상대 단계에 미납한 수량, SC는 해당 기간 비용, FR은 해당 도구의 재고 즉시 충족률이다. FR을 우리 주문 단위 OTIF로 이름만 바꿔서는 안 된다. 관측값의 물리량·분모가 다르다. https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

**실행 가능한 실험 설계(신규):** 1단계 단일 품목, deterministic demand, 정해진 initial inventory와 replenishment lead time으로 부족 기간을 의도적으로 만든다. 매 기간 SC와 BO를 출력하여 BO×단가의 수작업 정답과 대조하고, 마지막 기간 부족분의 SC가 실제 기록되는지 확인한다. 그 다음 2–3단계 BOM 네트워크의 동일한 수요 테이프에 대해 보충 정책만 바꾼다. 반드시 원천의 sequence-of-events(주문, 출고, 수신, 비용 계산 순서)를 맞춘다. 이산 1 period를 1 tick으로 대응시키는 것은 우리 시험의 단위 선택이며 실제 Stockpyl 물류 모형의 기본 시간척도라고 단정하지 않는다.

**한계 및 알려진 제약:** simulation() API는 directed cycle이 포함된 네트워크에서 오류를 발생시킨다고 문서화한다. 일부 purchase_cost/revenue 등은 시뮬레이션 데이터 타입 문서상 미지원이다. 따라서 차량이 순환하는 유향 그래프 전체를 그대로 교체할 수 없다. 단순 순재고 기반 모델은 개별 작지별 due date, 부분 완료, 서로 다른 단가를 자동으로 분해하지 않는다. 일반 BO는 도착 즉시 미충족된 수량이며 우리 late BO는 납기 이후 미완료 수량이다. 두 상태를 같게 설정한 소형 테스트만 정확히 동치다. 재고 순서/리드타임에 대한 공식 구현 및 제약: https://stockpyl.readthedocs.io/en/stable/api/simulation/sim.html ; https://stockpyl.readthedocs.io/en/latest/api/datatypes/supply_chain_product.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html .

**등가성의 검증 기준:** 단가가 선형이며 주문 전체가 끝날 때까지 원수량을 적용하는 계약에서

$$
\sum_{t=0}^{H-1}\sum_j r_jq_j I(d_j\le t<C_j)
=\sum_j r_jq_j[\min(C_j,H)-d_j]^+.
$$

만약 경제 계약이 미납 잔량에 비용을 매긴다면 $q_j$ 대신 실제 remaining quantity $Q_j(t)$를 사용한다. 단위 u별 완료시각 $C_{ju}$가 관측되면 전체 기간에서 $\sum_u r_j(C_{ju}-d_j)^+$와 동일하다. 이는 기존 '전체 작지 완료일 × 최초 수량'과 일반적으로 다르므로 정책을 조용히 변경해서는 안 된다. 결품 정지비와 지각비의 독립적 경제 손해 여부도 별도 검토 대상이다. 실제 계약의 손해 계수 및 중복 여부에 관한 공개 자료: not found.

## 4. (d), (e) 종료 시 미완료 기록 및 관찰 cohort: Ciw

### D4. Ciw 공개 DES 라이브러리 (A)

**원천:** Geraint I. Palmer, Vincent A. Knight, Paul R. Harper, Asyl L. Hawa (2019; online 2018), “Ciw: An open-source discrete event simulation library”, Journal of Simulation 13(1), 68–82. https://doi.org/10.1080/17477778.2018.1473909 . 코드 https://github.com/CiwPython/Ciw ; 공식 결과 수집 문서 https://ciw.readthedocs.io/en/latest/Guides/Simulation/results.html ; simulation practice https://ciw.readthedocs.io/en/stable/Background/simulationpractice.html .

**획득:** pip install ciw==3.2.7 (이번 보고서가 확인한 문서 버전). 소스 코드는 MIT. 논문은 별도 라이선스를 따른다. 고정 데이터 세트가 아니라 queue generator와 문서의 실행 예제, tests를 사용한다. 총 인스턴스 수와 소스 전체 파일 크기: not found.

**이 조사의 가장 직접적인 외부 재현 사례.** 공식 문서는 deterministic arrival 간격 5, service time 4, server 1, 종료 11의 D/D/1 예를 제공한다. 첫 고객은 5에 도착해 9에 종료한다. 둘째 고객은 10에 도착해 H=11 시 서비스 중이다. 기본 get_all_records()는 완료된 한 기록만, get_all_records(include_incomplete=True)는 두 기록을 반환하며 둘째 고객의 실제 완료 관련 값은 None으로 유지한다. 이 사례는 정확히 ‘완료 기록만 읽으면 미완료가 사라지는’ 데이터 추출 위험을 보여준다. https://ciw.readthedocs.io/en/latest/Guides/Simulation/results.html

공식 예제의 구조를 짧게 다시 작성하면:

    import ciw
    ciw.seed(0)
    net = ciw.create_network(
        arrival_distributions=[ciw.dists.Deterministic(value=5)],
        service_distributions=[ciw.dists.Deterministic(value=4)],
        number_of_servers=[1],
    )
    sim = ciw.Simulation(net)
    sim.simulate_until_max_time(11)
    assert len(sim.get_all_records()) == 1
    records = sim.get_all_records(include_incomplete=True)
    assert len(records) == 2
    assert sum(x.exit_date is None for x in records) == 1

이는 문서에 기재된 기대 출력을 assertion으로 표현한 것이며 실제 실행 인증은 아니다. 위 URL의 D/D/1 예제에서 검증할 수 있다. 주문 납기를 각각 8, 10으로 정하고 q×r=2,3을 붙이면 (새로 설계한 외부 API 위의 시험 데이터), 첫 주문 완료 지각비 2, 둘째 주문 H까지 누적 지각비 3, 현재 장부 합계 2, 수정 장부 합계 5가 된다. Ciw 자체는 이 납기와 단가의 자동차 작지 장부를 제공하지 않는다.

**공개적으로 확인된 버전 한계:** changelog는 3.2.6(2025-06-13)에 include_incomplete 인수가 추가되었다고 명시한다. 그 전 API에서 같은 옵션을 가정하면 안 된다. 3.2.4(2024-12-04)에는 종료 기준 Complete와 Finish를 구별하도록 기능이 추가되었다. 탈락·포기한 고객이 exit에 도달하는 것과 실제 서비스 완료를 구별하는 것은 작지 취소·폐기 상태를 closed로 세는 오류에 대응한다. 별도 알려진 bug로 3.2.5에서 특정 PoissonIntervals 주기 처리가 수정되었다. https://ciw.readthedocs.io/en/latest/Reference/changelog.html

**(e) cool-down/terminating 설계:** Ciw의 simulation practice는 여러 독립 반복, 필요 시 warm-up, 관찰 기간을 넘어 실행하고 관찰 기간에 속하는 기록만 추출하는 cool-down을 명시적으로 설명한다. https://ciw.readthedocs.io/en/stable/Background/simulationpractice.html . 우리 설계에서는 종료 방식 세 가지를 구분한다.

| 실행 방식 | 사전 고정 cohort | 결과로 채점할 것 | 주의 |
|---|---|---|---|
| 고정 H, 종료 상태 보존 | H까지 유효한 공통 작지 | H까지 누적 비용, due≤H 정시율 | 종료 이후 완료시각은 unknown |
| arrivals 유지 + 관찰 cohort 후속 추적 | release≤A 또는 due≤H | 동일 운영 부하에서 기존 cohort의 eventual tardiness | H 이후 신규 주문 자체는 이 cohort 점수에 포함하지 않음 |
| arrivals 중단 + clean-out | 중단점 이전 release cohort | 유입을 멈추는 계약의 완결 비용 | 정상부하 계속 운영과 다른 estimand |

두 번째/세 번째는 이 보고서가 Ciw 관행을 TAKT에 맞춰 구체화한 제안이다. 단지 먼저 완료한 N개만 뽑거나 '양쪽에서 완료한 주문의 교집합'만 고르는 방식은 느린 정책/느린 주문을 선택적으로 배제할 수 있으므로, 사전 cohort ID를 정하고 추적해야 한다. 실행 길이 제한을 둔 경우 여전히 미완료면 그대로 검열 표기하고, deadlock/불가능 작업을 성공 완료로 처리하지 않는다. 정상상태 성능 측정에서는 시작 상태 영향을 별도로 검토하고, 실제 유한 8.6일 계약에서는 임의 warm-up 제거를 하지 않는다. 이 구분은 Ciw 문서의 관찰기간/초기화 설명과 기존 H1 보고서의 Law(2023) WSC 자료(https://www.informs-sim.org/wsc23papers/124.pdf)를 보완한다.

**검증 한계:** Ciw의 incomplete record는 node/service 방문 단위일 수 있으므로, 전체 공장 작지의 최종 완료와 동일하지 않다. 고객 ID와 노드 기록을 잘못 결합하면 여러 번 청구할 수 있다. 출고 수량, batch 동시 자재 충족, 실제 도크/운전자 규정을 이 예제가 검증하지는 않는다. 원래 현장에 대한 적합성 검증은 별도다.

## 5. (a), (b), (e) 동적 차량경로 대회의 종료 계약

### D5. EURO Meets NeurIPS 2022 Vehicle Routing Competition (A/B)

**원천:** Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49, https://proceedings.mlr.press/v220/kool23a.html . 공식 설명 https://ortec.github.io/euro-neurips-vrp-2022/ ; 실행 패키지 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

**획득:** quickstart 저장소에 instances, baselines, environment.py, controller.py, tools.py, solver.py, results, papers 등이 있다. Python 평가 환경과 C++ HGS-VRPTW baseline을 제공한다. README의 설치 및 controller 명령을 사용한다. 예를 들어 공개 ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt를 동적 환경에 넣을 수 있다. 동적 실행의 instance_seed를 지정하는 옵션이 README에 있다. 공식 저장소의 LICENSE 안내는 **코드 MIT, 인스턴스 데이터 CC BY-NC 4.0**으로 구별한다. 따라서 회사/상용 게임에 데이터 번들링은 별도 허가 여부를 검토한다. 코드의 허용적 라이선스를 데이터에 확대 적용하지 않는다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart

**규모:** 실제 ORTEC 도로 이동시간 행렬을 바탕으로 한 고객 200–1,000 규모의 instance. 동적 요청은 1시간 epoch에 걸쳐 들어온다. 공식 논문은 50개 넘는 팀과 13주 제출 기간을 보고한다. 이번 조사에서 공개 파일 전수 개수 및 정확한 전체 파일 용량: not found. https://ortec.github.io/euro-neurips-vrp-2022/ ; https://proceedings.mlr.press/v220/kool23a.html

**정의와 종료조건:** hard time windows 내에서 서비스 시작, 차량 용량 제한, 각 고객을 정확히 한 번 방문, depot에서 출발·복귀하는 실행가능한 경로가 대상이다. 목적은 순수 주행시간의 합을 최소화하는 것으로 대기시간 자체와 차량 수는 목적에 포함하지 않는다. 동적 환경에서는 현재 또는 미래 epoch로 출발을 미룰 수 있지만 이후 실행이 불가능해지는 요청은 현재 must-go가 된다. 마지막 epoch에서는 모든 요청이 must-go. 공식 규칙에 따른 목적과 제약을 단순화해 쓰면

$$
\min \sum_{k}\sum_{(u,v)\in R_k} D_{uv},
\quad e_i\le s_i\le l_i,\quad
\sum_{i\in R_k}q_i\le Q,
$$

모든 요청 i가 정확히 한 경로에 속해야 한다. $D_{uv}$는 주행시간, $s_i$는 서비스 시작시각, $[e_i,l_i]$는 시간창, $Q$는 차량 적재 한도. 출처: https://ortec.github.io/euro-neurips-vrp-2022/

**우리 사례에 적용하는 범위:** score만 공개하고 미처리 요청을 무시하는 평가 대신, 채점기가 end state 및 처리되지 않은 ID를 검증하게 만든다는 점이 중요하다. 이 대회의 마지막 epoch 규칙은 종료 때 요청을 공짜로 버리지 않도록 하는 **hard terminal feasibility**의 실제 사례다. 같은 공개 입력·seed·controller로 정책의 채점 규칙 위반을 검출할 수 있다. 시간창 자체가 달라진 인스턴스에서 비교하지 않도록 fixture를 고정한다.

**한계:** 이 대회는 납기 초과가 가능한 soft tardiness 문제의 직접 정답이 아니다. 무제한 차량을 허용하고 depot 출발/복귀를 전제로 하므로, 고정 29대 fleet에서 강제 빈 복귀를 없애는 우리 정책의 효과를 검증하지 못한다. 차량·정지·지각비 통합 손해도 없다. 대회의 종료 제약을 우리 엔진에 그대로 이식하면 물리적으로 불가능한 주문까지 완결 강제하는 다른 문제가 생길 수 있다. 개별 소프트웨어 bug의 독립 검증: not found. 이 자료는 마지막 미처리 요청 처리의 설계와 평가 프로토콜을 참고하는 자료이지 자동차 비용률 calibration 자료가 아니다.

## 6. 공개 산업 데이터: 실제 자동차·운송·구매 주문의 보완 시험

### D6. 자동차 다품목·다계층 생산망 (B, 구조 검증 최우선)

**원천:** Mathias Quetschlich, André Moetz, Boris Otto (2021), “Optimisation model for multi-item multi-echelon supply chains with nested multi-level products”, European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005 . 데이터: André Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data v1, https://doi.org/10.17632/pr3sdy5vp3.1 ; 다운로드 https://data.mendeley.com/datasets/pr3sdy5vp3/1 .

**획득·규모·권리:** 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 등록 페이지 표시 1.01 MB, CC BY 4.0. 1 OEM, 4 first-tier, 2 second-tier 공급사에 걸친 생산망이며 공개 데이터 설명상 12 nodes, 11 arcs, 28,049 products, 14일 차량 고객수요, BOM, 초기/최대 재고, 연결별 생산·운송 용량과 초기 흐름, 리드타임 정보를 제공한다. 논문은 다단계 자동차 제조망의 실제 산업 데이터를 이용해 전술 생산·운송·재고 계획 모형을 적용했다고 밝힌다. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005

**검증 가능한 것:** 데이터 파서를 만들고 다품목 BOM 네트워크를 가져올 수 있는지, 초기재고와 생산/운송 리드타임, 복수 부품이 모두 필요한 주문의 충족, 일 단위 주문 수요와 잔류 backlog 상태 등을 입력 제약하에서 시험할 수 있다. 14일 원본에서 8.6일을 관찰창으로 잘라보고 전체 14일과 비교하는 것은 제안이다. 단, 일 단위 수요를 30초 작지 이벤트로 분해하는 규칙은 새로 만들어야 하므로 원본 데이터와 분리해 기록한다. 누적 비용 정답은 별도의 H1 식으로 생성한다. 자료 등록정보를 보고 정한 적용 범위이지 원본 전체 행을 검사한 결과가 아니다.

**검증 불가능/결함:** 공개 설명에 실제 개별 작지 완료 timestamp, 미완료 플래그, 차량별 이동 및 빈 복귀 이력, 정지비·지각비 단가, 동일한 주문 집합에 대한 두 정책의 대응 관측은 명시되지 않는다. 해당 필드의 존재 및 정답 로그는 not found. XLSB 자체는 확인한 등록정보상 입력 데이터이며 최적 결과/실행 가능한 원 저자 solver 소스의 명시적 다운로드: not found. 실제 BMW Leipzig/Regensburg, Skoda, Mikawa, Asan, Spartanburg 중 특정 판과 동일하다는 근거: not found. 전술 계획 입력을 미시 DES의 실측 validation과 혼동하지 않는다.

### D7. DT-DISPO 독일 대형화물차 배차 데이터 (B)

**원천:** Tom Winkler, Marcel Brödel, Laura Heindl, Niclas Klein, Anna Paper (2026), “Heavy commercial vehicles’ disposition: Anonymized dataset of German truck freight transport order trips (DT-DISPO)”, Data in Brief 67, 113019. https://doi.org/10.1016/j.dib.2026.113019 ; 공개 본문/제약 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ . 데이터 Winkler & Heindl, Zenodo, https://doi.org/10.5281/zenodo.19052657 ; https://zenodo.org/records/19052657 .

**획득·규모·권리:** Zenodo에서 dataset_hdv_order_data.csv (2.5 MB) 다운로드. 31,352 trip records, 2개 독일 운송회사, 120 차량, 285 unique operational days는 논문 보고값이다. 공개 파일 MD5: fd00233fe87b9f84cbac6245904b7bd8 (아카이브 표시). 논문은 open access이나 이번 검색에서 Zenodo 레코드의 데이터 이용 라이선스 필드가 확인되지 않았다(재접근 429). CSV의 구체적 재사용 라이선스: not found. 회사 환경에서 재배포 전에 원 레코드를 확인한다.

**활용:** 차량 수, trip 간 이동 거리, 일정 시간창, day/vehicle ID의 경험적 분포를 비교하고 8.6일 입력 스트레스 시나리오를 생성하는 데 이용할 수 있다. 이 자료를 실제 운송 수요 패턴을 참고하는 데만 쓰고, 모델의 late order ground truth라고 부르지 않는다.

**저자 명시 결함과 제한:** 좌표를 익명화하여 위치가 이동되었고, 거리 중앙 오차는 약 6 km이다. 5 km 미만 이동을 제외하였으며 운송사 2의 시작 창은 자정으로 설정된 값이고 driver 정보가 없다. 원래 일자 대신 상대 day index를 사용한다. 적재 중량·품목·상하차 활동 및 세부 stop 활동은 제공하지 않는다. 즉 실제 pick-up/departure/completion timestamp와 schedule window의 차이를 무조건 지각으로 계산하면 안 된다. 두 회사만 포함하며 원문 초록의 전체 기간과 회사별 기간을 단순 합산하여 연속 달력일로 재구성하지 않는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/

**우리 문제에 대한 결론:** 짧은 yard 이동과 빈 복귀 구간을 포함한 운송·공장 경계의 정확한 실증은 이 자료만으로 불가능하다. 특히 trip-window end는 배송 납기/계획창이고 작지의 실제 완료가 아니다. 실제 cargo와 assembly work order를 잇는 키 및 관측된 지각 비용은 not found. 자료는 fleet/demand realism 보조용이다.

### D8. BPI Challenge 2019: 실제 구매 주문 이벤트 로그 (B)

**원천:** Boudewijn van Dongen (2019), BPI Challenge 2019, v1, 4TU.ResearchData, https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 . 공식 대회 설명: https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/

**획득 및 권리:** 4TU DOI를 통해 원 이벤트 로그를 다운로드. CC BY 4.0. 2018년에 제출된 구매 주문에 관한 150만 건 이상의 event를 포함하며 네덜란드계 도료·코팅 회사 약 60개 자회사의 구매-지급 프로세스다. 정확한 원파일 크기는 이번 원천 확인에서 not found. 물류 작지 자체가 아니라 실제 PO line item 흐름이라는 점을 명확히 한다. https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/

**활용:** 원시 event log를 이용해 case ID, event timestamp, 상태 변경, 다중 goods receipt, 취소/반품과 invoice 과정의 차이를 보존하는 추출 테스트를 만든다. 관찰 기간을 앞당긴 후 원래 로그에 남아 있는 이후 이벤트를 숨기고, 더 늦은 관찰창에서 동일 ID를 다시 연결할 수 있다. 이렇게 완결 로그의 artificial administrative censoring을 주입하면 추출기에서 미완료 건이 사라지는지 시험할 수 있다.

**결함과 한계:** 4TU 설명은 goods receipt가 없는 프로세스, 지급·invoice 매칭 및 consignment를 구분하고, 하나의 구매 항목에 여러 goods receipt가 있을 수 있다고 설명한다. 공개 대회 설명에 따르면 승인 workflow는 포함되지 않으며 금액은 일관성을 보존하도록 익명화 변환되었다. 따라서 마지막 이벤트가 작지 완료라고 일괄 가정하거나 지급 날짜를 배송 완료로 대체하면 안 된다. due date와 실제 생산 완료, unit/tick 벌금, 해당 로그 밖에서 실제 완료했는지에 대한 정답: not found. 오래 관찰한 로그도 전체 eventual completion을 보증하지 않는다. 실제 현장의 배송 OTIF 수치·지각비 추정용이 아니라 event extraction과 검열 상태의 regression용으로 한정한다.

## 7. (d) 검열을 유지하고 restricted mean을 계산하는 공개 통계 구현

### D9. R survival + survRM2 (C)

**원천/획득:** R survival, Terry M. Therneau 및 contributors, 공식 CRAN https://cran.r-project.org/package=survival ; API https://cran.r-project.org/web/packages/survival/refman/survival.html ; 코드 https://github.com/therneau/survival ; 라이선스 LGPL(>=2). Hajime Uno, Lu Tian, Miki Horiguchi, Angel Cronin, Chakib Battioui, James Bell (2022, 확인한 1.0-4 아카이브), survRM2: Comparing Restricted Mean Survival Time, CRAN software, GPL-2. https://cran.r-project.org/package=survRM2 ; https://doi.org/10.32614/CRAN.package.survRM2 . install.packages(c("survival","survRM2"))로 설치 가능. CRAN은 이전 릴리스 아카이브도 제공한다. 버전별 문서/메타데이터를 함께 고정한다. 전체 패키지 크기/공개 logistics benchmark 수: not found. 동작 확인용 내장 예제 및 reference manual은 공개되어 있다.

**정확한 데이터 계약:** $F_j=C_j-a_j$를 실제 완료까지 걸린 flow time(tick), $U_j=H-a_j$를 관찰가능 시간으로 놓는다. 입력은 $(Y_j,\delta_j)=(\min(F_j,U_j),I(C_j\le H))$. 여기서 완료를 나타내는 event=1, right-censor=0이다. 취소/폐기/거부가 서비스 성공이 아니라면 별도 상태로 보존해야 한다. 하나의 정책 및 분석 cohort에서 위험집합 $n_\ell$, 완료 이벤트 수 $e_\ell$, 완료 시각 $t_\ell$을 쓰는 KM은

$$
\widehat S(t)=\prod_{t_\ell\le t}\left(1-\frac{e_\ell}{n_\ell}\right),
\qquad
\widehat \mu(\tau)=\int_0^\tau\widehat S(t)\,dt.
$$

$\tau$는 미리 정한 공통 restricted horizon(tick). $\widehat\mu$는 제한 평균 완료 소요시간(tick)이다. 완료 누적분포는 $1-\widehat S$. 이는 survival의 Surv와 survfit, survRM2의 rmst2에서 계산 가능한 지표다. 원 이론 출처 Kaplan–Meier(1958) JASA는 기존 H1 보고서에 이미 있으므로 여기서는 공개 구현으로 검증한다: https://cran.r-project.org/web/packages/survival/refman/survival.html ; https://cran.r-project.org/package=survRM2 .

**독립 정답 예제(신규):** Y=(2,3,4,5), event=(1,0,1,0). t=2에서 n=4/e=1, t=4에서 n=2/e=1이므로 survival은 각각 0.75, 0.375. $\tau=5$이면 RMST=2+2×0.75+1×0.375=3.875 tick. 이를 R과 독립 구현으로 비교한다. 모든 행이 들어간 관측 데이터는 다음과 같다.

    y <- c(2,3,4,5)
    event <- c(1,0,1,0)
    fit <- survival::survfit(survival::Surv(y,event) ~ 1)
    print(fit)
    # 독립 계산 결과: S(2)=0.75, S(4)=0.375, RMST(5)=3.875

실행 결과를 이번 채팅에서 실제로 얻은 것은 아니며, 수작업 기대값과 확인 절차를 제공한다.

**중요한 한계:** 이 도구로 미래 완료시각을 알 수 있는 것이 아니다. 검열 메커니즘의 조건 및 관찰 가능 범위 내 $\tau$를 명시하고, release 시기/부하/품목별 이질성이 크면 단순 pooled KM에 의존하지 않는다. 정확한 시점까지 전 주문의 min(F,τ)가 관찰되는 공통 follow-up 설계라면 RMST 자체는 검열 모델 없이 평균낼 수 있다. RMST나 KM에서 마지막 관측 이후 tail을 임의로 연장하여 지각 비용을 만들지 않는다. H까지의 선형 누적 지각은 이미 관찰된 상태로 정확히 계산 가능하므로 통계 추정이 필요한 대상이 아니다.

**paired 의존성:** survRM2의 공식 기능은 두 표본 RMST 차이/비/제한 평균 시간 손실 비와 공변량 조정이다. 우리의 동일 시드-두 팔·동일 작지의 매칭과 seed 내 주문 상관을 기본 rmst2가 자동으로 모두 반영한다는 명세는 not found. 점추정 교차검증은 가능하지만 CI는 별도로 짝/cluster를 보존한다. 정확한 paired censored estimator의 학술 배경은 기존 H1 보고서가 인용한 Su et al.(2010), Computational Statistics & Data Analysis, https://doi.org/10.1016/j.csda.2010.10.001 을 참조한다. 그 논문의 방법을 그대로 구현한 공개 재현 패키지(자동차 DES/CRN 전용): not found. 위 공개 통계 패키지에 알려진 전체 결함 목록 및 우리 환경의 직접 테스트 결과 역시 not found.

## 8. (f) CRN과 짝 비교의 공개 실험·재현성 패키지

### D10. SimOpt + RngStreams + R boot (A/C)

**원천:** David J. Eckman, Shane G. Henderson, Sara Shashaani (2023), “SimOpt: A Testbed for Simulation-Optimization Experiments”, INFORMS Journal on Computing 35(2), 495–508. https://doi.org/10.1287/ijoc.2023.1273 . 논문과 연결된 보존 artifact: https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 ; software DOI https://doi.org/10.1287/ijoc.2023.1273.cd . 개발판 https://github.com/simopt-admin/simopt ; 문서 https://simopt.readthedocs.io/en/latest/ .

**획득·권리·규모:** INFORMSJoC snapshot은 MIT, 소프트웨어 및 데이터·실험/결과·스크립트 보존본이다. README에 Python 패키지 simoptlib 설치 및 10 macroreplications/200 postreplications의 실행 예, model/problem/solver/experiment 및 data farming 예제가 있다. 예제 반복 수를 우리 15쌍의 통계적 충분성 근거로 삼지 않는다. 정확한 snapshot 전체 용량 및 포함 모델/solver 수는 not found. 공개 재현본과 최신 개발판을 섞지 말고 논문 재현 시 보존본을 고정한다. https://github.com/INFORMSJoC/2022.0011

**확립된 기능:** 논문은 Python 구조, MRG32k3a의 streams/substreams/subsubstreams, 자동 CRN, bootstrap error estimates, data farming 등을 명시한다. 즉 seed를 실험 반복과 확률 과정에 맞춰 관리하는 실사용 공개 참조다. https://doi.org/10.1287/ijoc.2023.1273

추가 RNG 참조는 Pierre L'Ecuyer (1999), Operations Research 47(1), 159–164, 및 L'Ecuyer, R. Simard, E. J. Chen, W. D. Kelton (2002), Operations Research 50(6), 1073–1075의 구현인 RngStreams이다. 공식 C++ 저장소 https://github.com/umontreal-simul/RngStreams (Apache-2.0), Python 구현 https://github.com/simopt-admin/mrg32k3a (획득: pip install mrg32k3a; 이 개별 패키지의 명시적 라이선스는 이번 확인에서 not found). 후자의 공개 README는 3단계 RNG stream index와 reset/advance API를 제공한다. 전체 코드 용량은 not found. 이 원천을 통해 확률 입력 동기화 방식을 독립 설계할 수 있다.

**알려진 소프트웨어 제약:** SimOpt 개발판 release notes의 v1.2 계열에서는 Python 3.11 이상으로 최소 버전 변경, Pydantic 설정/API 전환, 이전 버전 버그 수정이 명시되어 있다. 예전 논문 코드와 최신 API를 바로 호환된다고 가정하지 않는다. https://github.com/simopt-admin/simopt/releases . CRN이 비용 검열 편향을 자동으로 고치거나 동일 주문에 자동 매칭된다는 보장은 없다. 구현의 RNG 선택과 호출순서는 모델이 책임진다.

**우리 시드 짝 검증안:** 외생 demand/order release/due/q를 별도 stream 또는 order_id 기반 난수로, 교통/설비 상태는 별도 stream으로, policy 내부 무작위 선택은 또 다른 stream으로 구분한다. RNG index, 초기 상태 hash, 입력 이벤트 테이프 hash를 저장한다. 양쪽에서 분기한 이벤트 호출 개수가 달라도 같은 외생 주문 ID에 동일한 값이 할당되어야 한다. 단순 동일 초기 seed로 실행하더라도 소비 순서가 바뀌면 동일 외생 입력이 아닐 수 있다는 구현상의 위험을 이 테스트로 검사한다. 이 구조는 SimOpt/RngStreams에서 지원하는 substream 기법에 기반한 우리 실험 계약이다.

15개 독립 seed pair i에 대해 공통 cohort의 교정된 비용 또는 OTIF를 $Y_{i,A},Y_{i,B}$로 두면,

$$
D_i=Y_{i,B}-Y_{i,A},\quad
\bar D=\frac{1}{n}\sum_iD_i,\quad
s_D^2=\frac{\sum_i(D_i-\bar D)^2}{n-1}.
$$

$$
CI_{1-\alpha}=\bar D\pm t_{1-\alpha/2,n-1}\frac{s_D}{\sqrt n}.
$$

여기서 n=15, 단위는 비용 또는 정시율 %p이다. 독립 반복과 차이 분포에 대한 t-interval 가정하에서 사용한다. 비용 대비 비율을 보고할 때 기준비용 0 처리와 각 seed 비율의 평균인지, 비용 합계의 비율인지 사전에 구별한다. 구현 근거: R stats t.test(...,paired=TRUE), https://stat.ethz.ch/R-manual/R-devel/library/stats/html/t.test.html . 해당 문서는 결측값이 쌍째로 조용히 제거되는 동작도 명시한다. 따라서 eventual completion unknown을 단순 NA로 넣는 paired t-test는 이 문제의 교정 수단이 아니다.

**비모수 감도:** R boot, Angelo Canty, Brian Ripley, Alessandra R. Brazzale, 확인한 1.3-32(2025), 라이선스 CRAN 표기 Unlimited. https://cran.r-project.org/web/packages/boot/ ; 공식 매뉴얼 https://cran.r-project.org/web/packages/boot/refman/boot.html . Davison & Hinkley (1997), Bootstrap Methods and Their Application, Cambridge University Press의 구현/데이터가 포함되어 있다. boot 및 censboot가 있으며 패키지 크기와 우리 물류용 benchmark 수는 not found.

다음은 두 팔을 그대로 함께 재표집하는 분석 스켈레톤이다.

    # d = 15개의 완전히 관측된 seed-level 교정비용 차이
    stopifnot(length(d)==15, all(is.finite(d)))
    t.test(d, mu=0, conf.level=.95)
    set.seed(20261128)
    b <- boot::boot(d, function(x,i) mean(x[i]), R=9999)
    boot::boot.ci(b, type="perc")

여기서 9,999회는 새로 정한 분석 예시이지 출판된 필수 반복수나 통계적 충분성 보증이 아니다. seed 쌍 내 모든 주문·두 팔을 묶어서 bootstrap하고, 주문별 독립 재표집은 하지 않는다. censored RMST 차이의 경우 각 seed cluster에 두 팔을 함께 포함해 표집하고 사전 정의한 estimator를 매번 다시 적합하도록 별도 코드를 작성해야 한다. boot::censboot가 우리 CRN 계층 구조를 자동 처리한다는 근거는 not found. 15 독립 cluster는 불확실성 평가가 불안정할 수 있으므로 paired scatter 및 leave-one-seed-out 감도를 병기하고, 필요한 경우 추가 seed 실험을 사전 계획한다. 원시 15쌍이 없으므로 이번 조사에서 실제 CI를 재계산하지 않았다.

## 9. 증거 비교표 및 알려진 미검증 범위

다음 표의 A/B/C 등급은 이 보고서의 재사용 목적 분류이며, 논문 질 평가 점수는 아니다.

| ID | 자원 | 입수/라이선스 | 규모 | 직접 검증할 수 있는 것 | 알려진 결함/검증 불가 | 공식 URL |
|---|---|---|---|---|---|---|
| D1 A | OR-Library weighted tardiness | 텍스트, MIT | 375 instance | 전체 가중 지각, 독립 정답 계산 | 정적 단일 기계, 일부 best-known | https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html ; https://people.brunel.ac.uk/~mastjjb/jeb/orlib/legal.html |
| D2 A | DRSS Java package | ZIP, license not found | 20 machines, 2500 jobs, 조건당 100 episode | 동적 dispatch rule, warm-up/종료 계약 | cohort ID 순서 미확인; 차량 없음 | https://github.com/nuno-a-marques/drss ; https://doi.org/10.1016/j.cie.2025.111471 |
| D3 A | Stockpyl | pip/repo, MIT | 다단계 생성형; 전체 수 not found | period stockout, terminal cost, BOM | directed cycle 미지원; 작지별 납기 별도 | https://github.com/LarrySnyder/stockpyl ; https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html |
| D4 A | Ciw | pip/repo, MIT | D/D/1 공식 예제 + 생성형 | 미완료 보존, cool-down | 3.2.6 전 API 차이; 방문 기록≠작지 | https://ciw.readthedocs.io/en/latest/Guides/Simulation/results.html ; https://ciw.readthedocs.io/en/latest/Reference/changelog.html |
| D5 A/B | EURO–NeurIPS VRP | 코드 MIT, 데이터 CC BY-NC 4.0 | 고객 200–1000 | 최종 must-go, controller, 동적 reveal | hard time windows, 무제한 차량, depot 복귀 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ |
| D6 B | 자동차 다계층 생산망 | XLSB, CC BY 4.0 | 1.01 MB, 14일, 28,049 제품 | BOM, 네트워크, 기간별 수요/용량 | 작지별 실제 지각 ground truth not found | https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| D7 B | DT-DISPO | CSV, 라이선스 not found | 2.5 MB, 31,352 trips | 운송 수요 패턴, 시간창, fleet | 단거리 제거, 익명화, 실완료·cargo 미확인 | https://zenodo.org/records/19052657 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ |
| D8 B | BPI Challenge 2019 | XES 이벤트 로그, CC BY 4.0 | 150만+ 이벤트 | 관찰 절단, case 상태 보존 | 배송·생산 완료와 지급 이벤트 불일치 | https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 ; https://icpmconference.org/2019/icpm-2019/contests-challenges/bpi-challenge-2019/ |
| D9 C | survival / survRM2 | CRAN, LGPL≥2 / GPL-2 | 도구/예제; 물류 표본 not found | KM, RMST 점추정 | tail 불확정, CRN cluster CI 별도 | https://cran.r-project.org/package=survival ; https://cran.r-project.org/package=survRM2 |
| D10 A/C | SimOpt / RngStreams / boot | MIT / Apache-2.0 / CRAN Unlimited | 보존 artifact/생성형, 전체 크기 not found | CRN, seed-pair bootstrap | censored pair 자동교정 없음, 버전 호환 | https://github.com/INFORMSJoC/2022.0011 ; https://github.com/umontreal-simul/RngStreams ; https://cran.r-project.org/web/packages/boot/ |

추가 관련 후보: Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), “New benchmark instances for the inventory routing problem”, European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 . 270개의 10–200 고객 인스턴스, 최대 12기간, 수요 비정상성과 실제적인 차량/재고비 구조를 제공한다고 논문에서 확인했다. 다만 이번 조사에서 저자 데이터의 정확한 다운로드 링크와 라이선스를 확인하지 못해(not found) 즉시 재사용 가능한 주 목록에는 넣지 않았다. IRP의 운송·보충 통합은 외부 검증 후보이지 아직 우리 지각 장부 검증 완료의 근거가 아니다.

## 10. 우리의 15쌍 실험을 어떤 순서로 재검증할 것인가

이 절은 공개 데이터와 코드에서 관찰한 검증 원리를 바탕으로 설계한 **새로운 프로젝트 권고**다. 외부 논문이 15쌍의 결과를 재현했다고 주장하지 않는다.

### 10.1 계측부터 하고 배차 정책은 그대로 둔다

1. 각 seed/arm에서 주문 ID 전체를 출발 시점부터 보존한다. release tick, due tick, original quantity, completion tick(nullable), observation end H, completion event, cancellation/blocked reason, partial completion history(가능한 경우), cost rate 및 cost contract version을 기록한다. Ciw의 incomplete 기록 보존 원칙: https://ciw.readthedocs.io/en/latest/Guides/Simulation/results.html
2. 같은 seed의 외생 주문 테이프 및 cohort hash를 비교한다. 동일 주문이 양팔에 존재하지 않으면 비용/OTIF 비교의 분모 변경을 기록한다. SimOpt의 CRN 실험 구조: https://doi.org/10.1287/ijoc.2023.1273
3. 마지막 tick 완료 이벤트와 horizon snapshot 순서를 고정한다. 동일 H의 상태를 읽고 완료 H는 완료, H 이후 또는 nullable은 open으로 분류한다. 전체 비용을 다시 인식하지 않고 현재 장부에 open accrued를 추가하는 shadow ledger를 계산한다.
4. H 이후 run-out 및 terminal policy 비교는 주 8.6일 결과와 별도의 실험군으로 보존한다. Ciw cool-down: https://ciw.readthedocs.io/en/stable/Background/simulationpractice.html ; Stockpyl terminal parameter: https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html

초기 미납이 있을 수 있는 경우에는 경계 이전에 발생한 과거 지각을 H 구간의 신규 비용으로 전부 재인식하지 않도록 다음 식을 사용한다. $a_j,d_j$는 0보다 작을 수 있다. H 이전에 취소 없이 살아 있고 초기 미납/신규 유입이 모두 로그에 들어 있으며 원수량 가정인 경우,

$$
L_{[0,H)}=\sum_j w_j[\min(C_j,H)-\max(0,a_j,d_j)]^+.
$$

원래 장부가 완료된 초기 backlog의 기간 전 지각을 모두 과금하는 회계라면 이 식과 차이가 날 수 있다. opening accrued balance를 별도 저장하여 평가기간 내 손해와 총 채무를 구별한다. 초기 조건은 Ciw의 초기화/관찰기간 문서 및 Stockpyl의 initial inventory API와 맞춰 검증한다: https://ciw.readthedocs.io/en/stable/Background/simulationpractice.html ; https://stockpyl.readthedocs.io/en/stable/api/simulation/sim.html .

### 10.2 최소 독립 회귀 시험 표

정답은 1절의 식에서 직접 도출한다. 외부 패키지와의 대조 근거는 표의 URL이다. 모든 작지가 동일 단가, 시간 경계는 선언된 규칙을 따른다.

| 시험 ID | 입력/상태 | 반드시 만족할 정답/성질 | 외부 비교 |
|---|---|---|---|
| T01 | $C=d$ | 지각 0 | https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html |
| T02 | $d=3,C=5,H=10,q=2,r=3$ | 기존=누적=12 | 동일 |
| T03 | $d=3,C=unknown,H=10,q=2,r=3$ | 기존=0, 수정=42 | https://ciw.readthedocs.io/en/latest/Guides/Simulation/results.html ; https://stockpyl.readthedocs.io/en/latest/api/datatypes/supply_chain_node.html |
| T04 | $d=H,C=unknown$ | 누적 0, on-time 실패 | 위 정의와 직접 도출 |
| T05 | $d>H$ | 해당 주문 due cohort 미포함, 현재 누적 0 | 위 정의와 직접 도출 |
| T06 | 전체 주문 완료까지 실행 | completion-based와 tick-area가 일치 | https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html |
| T07 | 같은 상태에서 H를 1씩 증가 | 동일 trajectory의 누적 지각은 감소하지 않음(비음수 rate) | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| T08 | 취소, 부분완료, 폐기 | 완료와 구별; 사전 계약에 맞춰 charge | https://ciw.readthedocs.io/en/latest/Reference/changelog.html |
| T09 | A/B 분기 후 같은 외생 ID | release/due/q 값 및 외생 입력 hash 유지 | https://github.com/INFORMSJoC/2022.0011 |
| T10 | 1절 3개 주문 반례 | OTIF 증가, 기존 지각 +1, 교정 −5 | T01–T07의 조합(새 합성 fixture) |
| T11 | 4개 관측 y/event | KM 0.75, 0.375; RMST 3.875 | https://cran.r-project.org/package=survival |
| T12 | 초기 미납 $a=-5,d=-2,C=3,H=10,q=r=1$ | 이번 기간 누적 3, 개시 이전 누적 2를 분리 | https://stockpyl.readthedocs.io/en/stable/api/simulation/sim.html |

독립 계산기의 최소 형태(신규 제안; 운영 엔진에서 코드 복사 금지, 별개 테스트 oracle로 작성):

    def ledger(rows, horizon):
        closed = opened = accrued = 0
        for j in rows:
            c = j["completion_tick"]  # None = right-censored
            d, q, r = j["due_tick"], j["quantity"], j["rate"]
            w = q*r
            done = c is not None and c <= horizon
            if done:
                closed += w*max(0, c-d)
            else:
                opened += w*max(0, horizon-d)
            end = c if done else horizon
            accrued += w*max(0, end-d)
        assert accrued == closed + opened
        return closed, opened, accrued

이 최소 코드는 d≥release≥0, 정수 tick/수량/단가, 취소·부분완료 없는 계약에 한정한다. 실제 부동소수 단가라면 명시된 tolerance를 사용한다. H 이후 완료 tick을 제공한 테스트에서는 이를 H의 관측 완료로 세지 않는다. tick-by-tick 별도 집계와 이 O(N) snapshot 계산이 일치해야 한다. 보존 테스트가 끝나기 전에는 엔진의 실제 비용 방식을 바꾸지 않는다.

### 10.3 결과 분석: 왜곡 크기를 식으로 직접 분해한다

두 팔에 대해 $O_A,O_B$를 기존 completion charge, $U_A,U_B$를 open accrued charge라 놓는다.

$$
\Delta_{\mathrm{accrued}}=\Delta_{\mathrm{old}}+(U_B-U_A).
$$

이 등식은 seed마다 성립하므로 전체 15쌍에서도 평균 차이의 분해가 가능하다. 새 정책이 late open을 많이 해소했다면 $U_B-U_A<0$일 수 있지만, 실제 여부는 로그로 측정해야 한다. 원래 비용과 정시율 간의 seed-level 상관은 다음을 나눠 다시 산출한다: OTIF gain과 old late delta, OTIF gain과 open accrued delta, OTIF gain과 corrected late delta. 작은 표본에서 상관 하나로 인과를 판정하지 않는다. CRN은 짝 차이 추정의 분산 관리 방법이지 이 회계 차이를 제거하는 방법이 아니다. 근거가 되는 실험 도구: https://doi.org/10.1287/ijoc.2023.1273 ; paired API https://stat.ethz.ch/R-manual/R-devel/library/stats/html/t.test.html . 산출되는 새로운 15쌍 차이와 CI: not found(원시 로그 미제공).

권장 출력은 seed/arm 단위로 한 행씩 raw costs, open overdue count/qty/age, accrued closed/open, due-cohort count, on-time count, OTIF, line stoppage, truck/inventory, total corrected cost, blocked/cancelled counts를 남기는 것이다. 해당 비용 계정별 delta가 합계 delta와 일치하도록 한다. OTIF 개선과 보정 비용 악화가 동시에 나타날 수도 있다. 그 경우 회계 오류와 실제 운송/재고/납기 trade-off가 서로 분리되어야 한다.

### 10.4 평가기간을 연장하는 별도의 민감도 시험

기존 H와 몇 개의 추가 H를 정하고 동일한 seed trajectory를 사용한다. 늘린 기간에서 신규 도착을 유지하는 운영비 실험과 기존 cohort만 추적하는 run-out을 구별한다. 임의의 길이 수치를 산업 표준으로 제시하지 않는다. 최종 비용 차이가 H에 민감한지, open charge가 감소하는지, blocked 상태가 남는지를 표로 기록한다. 14일 자동차 데이터는 외부 구조 fixture로 활용하되 8.6일 판과 똑같은 실측 궤적으로 취급하지 않는다. 참고: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://ciw.readthedocs.io/en/stable/Background/simulationpractice.html ; https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html

### 10.5 재현 묶음에 남길 파일(이번 보고서에서는 제안만; 저장소의 다른 파일 변경 없음)

- manifest: benchmark 원 URL, 다운로드 버전/파일 hash, 라이선스, 접근 날짜, 사용 제약.
- scenario: 공통 주문 ID, due, quantity, time units, horizon, fixed cohort, 초기 미납 계약, 정책 및 비용 버전.
- trace: seed, arm, event tick, order ID, 완료/미완료/취소 및 상태 변경, RNG 입력 hash.
- oracle: OR-Library parser, 독립 completion/area/snapshot 함수, Ciw incomplete fixture, Stockpyl period cost fixture, R KM/RMST 및 paired 분석 스크립트.
- results: 모든 seed 원시 값, 차이, CI, 미완료 사유, 실패한 검증 목록; 비용의 측정값/추정값/가정값을 구별.

이 구성의 근거는 SimOpt가 보존된 code+data+experiments+results artifact를 제공하는 관행과, OR-Library가 입력 및 reference values를 함께 배포하는 관행이다. https://github.com/INFORMSJoC/2022.0011 ; https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html

## 11. 무엇이 확립됐고 무엇이 남는가

| 판정 | 이 관점에서 확인한 것 | 확인하지 못한 것 |
|---|---|---|
| 확립된 구현 및 정의 | OR-Library 전체 작업 가중 지각, Stockpyl per-period/terminal 비용 구분, Ciw incomplete record와 cool-down, SimOpt CRN | 정확한 TAKT 구현의 검증 통과 여부 |
| 확립된 수학(이 보고서의 독립 전개) | 고정 q,r 선형 계약의 완료+미완료 누적=H까지 tick 적분; 최종 전체 완료 시 완결 지각과 동치 | 부분 출하, 실제 계약의 불연속/상한/할인에 대한 동일성 |
| 벤치마크에서 확인되는 관행 | 일정 처리 개수, warm-up, hard final must-go, 명시된 controller | 서로 다른 종료 관행이 단일 universal standard라는 근거 |
| 조건부 응용 | 동일 release cohort run-out, 더 긴 horizon/terminal 추정, 생존분석, seed-cluster bootstrap | 특정 $\tau$, terminal coefficient, 필요한 seed 수, 실제 비용 방향 |
| 공개 실제 산업 자료 | 자동차 네트워크 입력, 독일 운송 시간창/거리, 구매 이벤트 흐름 | 동일 공장·동일 작지·두 정책의 paired censored ground truth; 자동차 지각/정지 비용률: not found |

확립된 외부 구현의 출처는 2–8절의 공식 URL이다. 위 표의 프로젝트 판단은 그 정의를 우리 계약에 적용한 것이며 새로운 경험적 결과가 아니다.

**표준 수정의 결론:** 우리 장부의 비용이 unit×tick 선형 누적 손해라면 기간별 late backlog accrual 또는 정확히 동치인 H 종료 snapshot 보정을 적용하는 것이 가장 직접적인 수정이다. 후자는 장부를 매 tick 갱신하지 않고도 동일 결과를 만들 수 있으므로 우선 shadow metric으로 구현할 수 있다. Stockpyl/Ciw/OR-Library가 각각 비용 상태, 미완료 기록, 완결 정답의 독립 비교 축을 제공한다. 실제 계약이 완료시점 현금 지급만 의미한다면 cash ledger는 보존하되 경제 평가 ledger를 따로 정해야 한다. 최종 완료지각은 고정 cohort의 추적 관찰 또는 clean-out 별도 KPI로, 지속운영의 미래비용은 terminal value 별도 KPI로, 검열된 flow-time 분포는 survival 분석으로 다룬다. 15쌍 실험은 교정 이전과 이후의 원시 로그를 같은 seed 조건으로 비교한다.

## 12. 우리 사례에서 이 관점이 바꾸는 것 → 근거

| 권고 | 지지하는 공개 데이터·코드·프로토콜 |
|---|---|
| 즉시 shadow ledger에 H의 late open 비용을 더하고 tick별 누적과 대조 | Stockpyl 기간 비용: https://stockpyl.readthedocs.io/en/latest/api/datatypes/supply_chain_node.html ; OR-Library 정답: https://people.brunel.ac.uk/~mastjjb/jeb/orlib/wtinfo.html |
| 주문 전체와 nullable 완료시각을 기록; incomplete 누락을 회귀시험 | Ciw 공식 결정론 예제: https://ciw.readthedocs.io/en/latest/Guides/Simulation/results.html |
| fixed cohort 추적과 run-out을 별도 KPI로 설정하고 완료 집합을 확인 | Ciw cool-down: https://ciw.readthedocs.io/en/stable/Background/simulationpractice.html ; DRSS: https://github.com/nuno-a-marques/drss |
| H 이후 가치와 관찰 내 비용을 분리; 미처리 요청을 채점기가 검증 | Stockpyl terminal API: https://stockpyl.readthedocs.io/en/latest/api/seio/finite_horizon.html ; 대회 final must-go: https://ortec.github.io/euro-neurips-vrp-2022/ |
| 산업 구조 검증은 BOM/수요/용량과 운송 입력으로 한정; 실제 지각 ground truth는 별도 확보 | 자동차 생산망: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; DT-DISPO: https://zenodo.org/records/19052657 |
| 주문·이벤트 검열 추출을 실제 로그에서 검증하되 마지막 이벤트를 무조건 완료로 간주하지 않음 | BPI Challenge: https://doi.org/10.4121/uuid:d06aff4b-79f0-45e6-8ec8-e19730c248f1 |
| 완료 소요시간 분포는 검열 상태를 보존해 KM/RMST 점검, 독립 두 표본 CI를 그대로 쓰지 않음 | https://cran.r-project.org/package=survival ; https://cran.r-project.org/package=survRM2 |
| 같은 15 seed의 외생 입력 hash와 pair를 보존; 교정 비용의 paired CI 및 bootstrap 감도 보고 | SimOpt 보존 패키지: https://github.com/INFORMSJoC/2022.0011 ; RNG: https://github.com/umontreal-simul/RngStreams ; https://stat.ethz.ch/R-manual/R-devel/library/stats/html/t.test.html ; https://cran.r-project.org/web/packages/boot/ |
