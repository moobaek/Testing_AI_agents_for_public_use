---
id: Q112-webgpt-data
question_id: Q112
domain: logistics
source: webgpt-data
title: 지각 비용이 있는 확률적 차량 대수 결정과 한계 이득이 꺾이는 곳
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q112 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q112 보완 연구 — 차량 규모 결정의 재사용 가능한 검증 자료

조사 기준일: 2026-11-29. 대상: TAKT 자동차 인바운드 물류의 유한 기간 시뮬레이션에서 확보 차량 수를 정하는 문제. 이번 보고서는 수학적 일반론을 다시 정리하는 대신 공개 인스턴스, 실제 운송 기록, 대회, 독립 체커, 재현 패키지로 무엇을 입증할 수 있는지에 한정한다. Deep Research를 사용하지 않았다.

선행 보고서 research-loop/results/Q112/webgpt.md(조회한 blob SHA b9939e6a2687981ec95d43a8a1d4116c9f9a632e, 623행)를 GitHub 플러그인으로 읽었다. 기존 보고서가 다룬 MOPTA 2020, Solomon, kneed, SimOpt, PyVRP, SciPy, 한계편익·SAA·짝검정 및 현장 문헌의 수치 요약은 가능한 한 반복하지 않는다. 이번에는 기존의 단일 VRP보다 생산·재고·운송의 결합에 가까운 2단계 재고 경로 문제, 공개 체커가 있는 재고 경로 대회, 실제 독일 운송·배차 데이터, 한국 도로망 기반 자료, 동적 주문 대회 및 논문에 고정된 재현 패키지를 추가한다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md

## 0. 핵심 결론 — 정답 차량 수보다 검증 사다리가 필요하다

공개 자료 중 우리 문제에 구조적으로 가장 가까운 것은 Schenekemberg 등의 2단계 재고 경로 및 차량 관리 문제(2E-IRPFM)다. 공급자·공장·고객 사이의 재고와 운송, 차량 확보/대여를 함께 평가한다. 그러나 TAKT의 BOM 동시 충족, 30초 단위 라인 정지비, 작지 종료 시의 지각비, 실제 운전자 제약 및 동일 외생 시나리오에 대한 차량 대수별 반복 결과를 포함하는 동일 문제는 아니다. 따라서 공개 최적값/상·하한과 비교할 수 있는 축소 모형을 만들되, 완전한 TAKT의 최적 차량 수를 그 벤치마크에서 읽어서는 안 된다. 자료: https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; https://doi.org/10.1016/j.cor.2020.104944

| 검증 층 | 재사용 자료 | 판정할 수 있는 것 | 판정할 수 없는 것 |
|---|---|---|---|
| A. 수학·원장 | 자체 합성 정답 세트, 공개 IRP 체커 | 원장 보존, 인접 차분, 제약, 경계 조건 | 실제 차량 편익의 크기 |
| B. 구조적 외부 비교 | 2E-IRPFM, 다품목 IRP, 2E 생산 경로 | 재고·차량·운송의 상호작용 및 축소 모형 해의 타당성 | 실제 OEM의 최적 대수 |
| C. 입력 타당성 | DT-DISPO, DT-CARGO, 한국 도로망 데이터, BTS | 이동·배차·시간창·공간 비대칭의 현실성 일부 | 추가 차량의 인과적 편익 |
| D. 미래 정보 제한 | EURO/NeurIPS 동적 VRP, 동적 IRP, 동적 배차 논문 코드 | 시점별 공개 정보, 재계획, 미래 유출 방지 | TAKT 생산 장부의 경제성 |
| E. 선택 절차 | SimOpt 논문 고정 스냅샷, 합성 곡선 및 홀드아웃 | 확률적 최적화의 실험 설계·성능 재현 | 29대 또는 40대가 실제 최적이라는 주장 |

이 표는 본 연구의 적용 제안이다. 각각의 원 출처와 한계는 아래 절에서 확인한다. 핵심 판단: **직접 검증 가능한 공개 정답이 없는 부분은 TAKT 자체의 전 대수 짝실험과 독립 시드로 검증해야 한다.** 동일 원자료에서 서로 다른 차량 대수를 실제로 운영한 무작위 또는 준실험 자동차 인바운드 연구의 공개 마이크로데이터, 다섯 참조 OEM 지역의 실제 최적 보유 대수, 30초 틱 기준 정지·지각 비용의 보편적 한계편익 수치: **not found**. 검색 범위 내의 부재이지 공개 자료가 전혀 존재하지 않는다는 명제가 아니다.

### 0.1 근거 상태

- 확인된 것: 논문 또는 데이터 저자/기관의 원문 설명, 다운로드 링크, 데이터 구조·규모 및 명시된 사용권. 해당 자료가 기술하는 조건 안의 결과만 채택한다.
- 조건부: 다른 산업·차종·지역, 합성 인스턴스 및 대회 조건을 우리 문제에 대응시킨 설계. 직접 전이를 주장하지 않는다.
- 미검증: 아카이브 전체를 내려받아 모든 레코드 파싱, 프로그램 실행, 해 재현, 파일 라이선스 헤더 전수조사까지 한 것은 아니다. 자료별로 검증 수준을 적는다. 접근 제한 또는 미확인 값은 not found로 남긴다.
- 일반 실무와 논쟁적 사항의 분리: 공통 시나리오·홀드아웃·체커의 사용을 권장하되, 무릎점이 경제 최적이라는 주장, 차량 규모 비용 곡선의 보편적 볼록성, 고정 차량 이용률 목표는 실증하지 않은 가설이다. 근거가 없는 목표값을 주입하지 않는다.

## 1. (a) 데이터와 벤치마크에 맞춰 결정 문제를 정의한다

프로젝트 조건: BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg를 참조한 모델 판이며 실제 OEM 운행 데이터를 얻었다는 뜻은 아니다. 내부 00-PROJECT-BRIEF.md(2026-11-28, 잠정 측정)는 Leipzig H=24,780틱, 30초/틱, 기준 29대와 40대 비교, 29→40 구간 평균 2.16 비용단위/(차량·틱), 40대 순절감의 방향 불확실성을 기록한다. 외부 공개 원자료 URL: not found. 이 수치는 공개 검증 정답으로 쓰지 않는다. 기존 보고서의 자료 및 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md

| 기호 | 결정 또는 관측 | 자료 대응 |
|---|---|---|
| n | 실행 시작 전 확보한 동종 차량 대수, 정수 | 차량 관리 IRP의 확보 차량, 단순 VRP의 사용 상한과 구별 |
| pi | 고정한 배차·복귀·보충 정책 | 대회 솔버에 해당하나 우리 정책은 별도 |
| s | 외생 시나리오 ID | 독립 반복 단위; 운송 기록의 한 행이 아님 |
| H | 관측 종료 틱 | 우리 판에서는 24,780틱; 일별 IRP 기간과 다름 |
| I_t | t 시점까지 공개된 수요·재고·위치·시간 정보 | 동적 대회의 주문 공개 인터페이스 |
| q_i,d_i,c_i | 작지 수량, 납기 틱, 완료 틱 | 공개 VRP의 고객 배송수량·시간창과 일반적으로 동일하지 않음 |
| L_s(n) | 정지 및 기간 내 발생 지각비, CU/실행 | 대부분 외부 데이터에는 없음 |
| K_s(n) | 차량·운전자·연료·재고 및 기타 비용, CU/실행 | 임대비·경로비·재고비가 있는 자료와 부분 대응 |

차량 수(보유/계약), 활동 중 차량 수, 방문 수, 경로 수, 하루 배차 수, 트레일러 수는 별도 열로 유지한다. 다회전 운행이 가능한 경우 한 경로에 한 대를 대응하면 규모를 과대 계상한다. 서로 다른 교대 및 차량 유형을 동시에 변경하는 실험은 별도 팔로 둔다. 전략 차량 결정과 운영 경로 구분의 기존 출처: Fermín Cueto, Gjeroska, Solà Vilalta, Anjos (2021), Networks, 78(4), 503–522, https://doi.org/10.1002/net.22028 ; 새로운 다기간 자료는 §4.6.

시점 t의 정책은 관측 인터페이스 I_t만 읽게 하고, 전체 주문·고장 시나리오 파일은 실험 실행기가 보유한다. 완전정보 최적화는 실행 가능한 배차 정책의 성능이 아니라 조건이 맞을 때 낙관적 비교 기준으로만 사용한다. 동적 대회의 공개·비공개 주문 구조 및 논문 코드: https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/INFORMSJoC/2024.0838

## 2. (b) 외부 자료로 시험할 수 있는 방법과 독립 정답

### 2.1 한계분석: 실제 계산기와 장부의 정합성

기존 보고서의 방법을 실제 테스트 인터페이스로 표현한다. $C_s(n)=L_s(n)+K_s(n)$, 모든 비용은 동일 실행 기간의 CU. 미완료 작지의 경과 지각비를 기존 완료 시 지각비에 보조 항으로 더한다.

$$
L_s(n)=L_{\rm stop,s}(n)+L_{\rm close,s}(n)+
\sum_{i:c_i>H} w_i q_i[H-d_i]_+ .
$$

$[x]_+=\max(x,0)$, $w_i$는 CU/(수량·틱), $q_i$는 수량, $d_i$는 납기, $c_i$는 완료 틱(미완료는 무한대). 발행 시점이 납기보다 늦지 않고 시작 전 발생분이 없다는 기존 가정이다. 초기 overdue 또는 부분완료, 시간 경계의 정확한 정의가 다르면 독립 원장을 조정한다. 이는 H까지 발생한 비용 보정이지 H 이후 지각 예측이 아니다. 기존 원장과 보정 원장은 별도 열에 저장한다. 납기 코호트 $D_s=\{i:0\le d_i\le H\}$가 모든 대수에서 동일할 때 정시율은 $\sum_{i\in D_s}1(c_i\le d_i)/|D_s|$이며 분모 0은 NA다. 내부 정의상 작지 완료율이고 in-full 조건이 별도라면 추가해야 한다. 원장 유도 및 정의: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md

동일 시나리오 s의 인접 대수별 독립 비교량:

$$
B_s(n)=L_s(n)-L_s(n+1),\quad
M_s(n)=K_s(n+1)-K_s(n),\quad
G_s(n)=C_s(n)-C_s(n+1)=B_s(n)-M_s(n).
$$

모두 CU/실행이며 차량 한 대 차이에 해당한다. $R$개 독립 시나리오에서 $\bar G(n)=R^{-1}\sum_sG_s(n)$, $SE(\bar G)=s_G/\sqrt R$. 시드가 정확히 짝지어졌을 때 양의 공분산이 분산을 줄인다. 단순 동일 숫자 seed가 사건 동기화를 보장하지 않는다. Glasserman, Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 ; NIST 짝비교 https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm . 이 두 출처는 기존 보고서와 공통이며 공식의 출처를 유지하기 위해서만 사용한다.

새로운 외부 시험: 2E-IRPFM의 임대비 또는 가용량, DIMACS의 고정 차량 대수를 바꾼 파생 인스턴스에서 같은 비용 차분을 생성한다. 기본 인스턴스와 파생 인스턴스는 구분하며 원 출처의 BKS(best known solution)를 파생 인스턴스의 정답으로 재사용하지 않는다. 정지·지각이 없는 문제에서는 공개 재고·운송 비용만 비교한다. 후술하는 체커로 적재·재고·경로를 독립 재계산한 뒤 차분을 비교한다. 출처: https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

정수 후보 $n\in[a,b]$에서 경제적 결정은 가능 후보의 표본평균 최소값이다. 모든 팔의 완전한 데이터 행렬을 보유하면 인접 합은 정확히 끝점 차이와 같아야 한다.

$$
\sum_{n=a}^{b-1}G_s(n)=C_s(a)-C_s(b).
$$

이는 자체 산술 항등식이며 공개 실측값이 아니다. 차이가 발생하면 단위·누락·반올림·시드 정렬 또는 원장 재합산 오류를 찾아야 한다. $\bar B(n)$ 감소만으로 $\bar G(n)$ 감소는 보장되지 않는다. 체감수익으로 조기 종료하는 솔버는 전체 열거라는 독립 대조군으로 검증한다.

### 2.2 무릎점 검출기에는 인위적이지만 정답이 있는 데이터가 필요하다

기존 보고서가 Kneedle 구현을 이미 조사했다. 이번에는 Kneedle을 채택할지 말지를 판정할 수 있는 독립 정답을 만든다. 감소하는 손실 $\bar L(n)$의 양 끝이 서로 다를 때 정규화된 현거리 잔차를 다음과 같이 정의한다.

$$
u_n=(n-a)/(b-a),\quad
v_n=(\bar L(n)-\bar L(b))/(\bar L(a)-\bar L(b)),
\quad h_n=(1-u_n)-v_n.
$$

$u,v,h$는 무차원. $a<n<b$ 중 사전에 정한 허용 잔차보다 큰 양의 최대값을 후보로 한다. 평탄(분모 0), 선형(잔차 0), 비단조, 복수 후보, 양 끝 경계 등의 상태를 구분한다. 이 현거리 방식은 보고서의 단순 독립 대조 알고리즘이지 Kneedle과 동일한 구현이 아니다. Kneedle의 원문 Satopää, Albrecht, Irwin, Raghavan (2011), IEEE ICDCS Workshops, https://www.ecs.umass.edu/irwin/simplex.pdf ; 구현 https://github.com/arvkevi/kneed . 보유 차량 수 범위와 손실 정규화가 바뀌면 기하학적 후보도 바뀔 수 있으므로 양 끝 범위와 매개변수를 함께 저장한다.

**정답이 명시된 합성 자료 K-01.** 아래는 문헌 수치가 아니라 본 보고서에서 계산한 테스트 픽스처다. 고정 증분비 $f$ CU/(대·실행), $C(n)=L(n)+fn$. 비용 단위는 실제 프로젝트 단가가 아니다.

| n | L | 다음 한 대의 편익 B | C, f=4 | C, f=12 | C, f=25 |
|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 48 | 104 | 112 | 125 |
| 2 | 52 | 18 | 60 | 76 | 102 |
| 3 | 34 | 9 | 46 | 70 | 109 |
| 4 | 25 | 5 | 41 | 73 | 125 |
| 5 | 20 | — | 40 | 80 | 145 |

현거리 잔차는 n=2에서 0.35, n=3에서 0.325, n=4에서 0.1875이므로 위 정의의 후보는 2대다. 경제 최적값은 f=4에서 5대, f=12에서 3대, f=25에서 2대다. 같은 손실 곡선인데도 비용이 달라지면 경제적 선택이 달라진다. 무릎점이 언제나 경제 최적이라는 구현은 이 반례 하나로 기각할 수 있다.

추가 픽스처(자체 설계):

| ID | 입력 | 기대 판정 |
|---|---|---|
| K-02 | 손실 100,80,60,40,20 | 현거리 잔차 0: 내재적 굴곡 없음 |
| K-03 | 손실 20,20,20,20,20 | 정규화 분모 0: 무릎점 없음 |
| K-04 | 손실 100,60,58,30,28, f=10 | C=110,80,88,70,78; 첫 비용 증가에서 중지하면 n=2, 전역 최소 n=4를 놓침 |
| K-05 | 동일한 시드 행을 모든 대수에 적용한 잡음 행렬 | 행 단위 재표집은 짝 유지; 대수 열을 따로 섞으면 짝 깨짐 |
| K-06 | 두 대의 고정 서비스가 시간상 완전히 겹침 | 1대 배치 불가; 2대 필요. 비용이 아니라 물리 제약의 정답 |

K-02~04에서 곡선 자체가 확률적 추정치가 아니라 고정 입력이므로 검출기 오류를 통계적 변동과 구별할 수 있다. 실제 데이터의 무릎 안정성은 각 시드의 대수 전체 벡터를 한 블록으로 부트스트랩하여 구한다. 무릎이 없다고 판정한 비율, 대수별 선택 비율, 끝점 변경 및 평활화 변경에 대한 민감도를 보고한다. 이는 본 보고서의 검증 제안이며 보편적 합격 빈도는 not found. 짝 부트스트랩 API: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html

### 2.3 확률적 규모: 표본평균과 독립 검증을 실행 가능한 형태로 나눈다

$$
\hat n_{\rm train}=\arg\min_{n\in\mathcal N_{\rm feas}} R_{\rm train}^{-1}\sum_{s\in S_{\rm train}}C_s(n)
$$

$\mathcal N_{\rm feas}$는 사전에 정의한 법규·예산·서비스 제약을 만족하는 정수 후보. 선택에 사용하지 않은 $S_{\rm test}$에서 동일한 결정 규칙을 평가한다. 하나의 인스턴스 안에서 인접 후보의 난수를 묶고, 서로 다른 반복은 독립으로 관리한다. 확률적 최적화 반복 및 솔버를 평가하는 기존 이론과 새 재현 패키지를 연결하는 출처: Kleywegt, Shapiro, Homem-de-Mello (2001), SIAM Journal on Optimization, https://doi.org/10.1137/S1052623499363220 ; Eckman, Henderson, Shashaani (2023), INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 .

실제 차량 수가 부족하면 외부 조달을 허용하는 2단계 확장의 테스트 식은 다음과 같다(본 프로젝트용 정의).

$$
\min_{n\in\mathbb Z_+}F(n)+E_s[Q(n,s)],\qquad
Q(n,s)=\min_{y\in Y(n,s)}\{C_{\rm operations}(y,s)+C_{\rm rental}(y,s)+L(y,s)\}.
$$

$n$은 사전 보유 차량, $y$는 시나리오별 운영/임대 조치, $F$는 보유 비용, $Y$는 물리 및 법규 제약이다. $Q$의 완전정보 형태는 미래를 미리 알지 못하는 실제 정책에 대한 낙관적 벤치마크가 될 수 있지만, 현실적 운영의 두 번째 단계는 해당 시점까지 공개된 정보만 사용해야 한다. 다음의 2E-IRPFM은 동일한 확률 문제는 아니며 임대 및 재고 운송의 결정론적 축소 검증에 적합하다. https://doi.org/10.1016/j.cor.2020.104944 . 확률적 배차 데이터와 비교할 때는 동적 대회의 정보 경계를 그대로 유지한다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart

## 3. (d) 최우선 — 차량·재고·생산 결합 문제의 공개 벤치마크

### 3.1 2E-IRPFM: Two-echelon inventory-routing problem with fleet management

Schenekemberg, Scarpin, Pécora Jr., Guimarães, Coelho (2020), Computers & Operations Research 121, 104944. DOI https://doi.org/10.1016/j.cor.2020.104944 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0305054820300617 ; 저자 데이터 페이지 https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; 공개 작업논문 CIRRELT-2019-36 https://www.cirrelt.ca/documentstravail/cirrelt-2019-36.pdf .

| 항목 | 원자료 확인 내용 |
|---|---|
| 얻는 법 | 저자 페이지의 인스턴스 ZIP과 결과 XLS 링크. 2E-IRPFM, 비교용 2E-MDIRP 및 알고리즘 구성별 결과를 구분 |
| 규모 | 작업논문 §7.1에서 2E-IRPFM 256개 설계 인스턴스, 고객 5~50, 기간 3 또는 6, 공급자·공장 수 조합 (1,1), (2,2), (2,3), (3,2) |
| 차량 조건 | 공장마다 대여 가능한 차량 3대인 설정을 포함; 저·고 재고비, 세척비, 임대비 시나리오 |
| 재현 환경 | 공개 작업논문의 계산 조건은 C++/Gurobi 8.1.0, 6 스레드, 7,200초 한도; 당시 결과의 비교 기준이지 동일 시간 보장 아님 |
| 라이선스 | 다운로드 공개. 데이터 및 별도 구현 전체의 명시적 재배포 라이선스: not found. Gurobi 실행 환경은 별도 라이선스 조건 |
| 알려진 결함·제약 | 저자 페이지 또는 원문에서 재현을 중단시키는 구체 파일 오류는 not found. 최적성 미입증 해는 BKS/상한으로 취급. 공개 소스와 ZIP의 바이트 크기: not found |
| 확인 수준 | 원문 텍스트 및 저자 페이지 확인; ZIP 전수 파싱 및 솔버 실행은 하지 않음 |

이 데이터는 차량을 단순 경로 수가 아니라 계획 기간에 관리할 비용 요소로 취급하는 점에서 매우 유용하다. 그러나 임대·세척 비용은 우리 생산라인 정지·작지 지각비와 다르다. 실제 OEM 공급망의 데이터가 아니며, 우리 배차 정책, BOM, 도크, 30초 시간 단위, 불확실성 발생 과정에 대한 정답은 제공하지 않는다. 위 출처에서 확인한 해당 문제의 경계 안에서만 구조적 교차검증에 쓴다.

권장 시험: 작은 인스턴스 하나를 선택해 원래의 기간 및 비용으로 독립 구현한다. 재고 수지와 차량 가용량을 재계산하고 저자 결과의 해 상태(최적/상한/하한)를 기록한다. 비용이 해당 문제의 검증된 하한보다 낮으면 모델/체커 오류, 알려진 상한보다 높으면 새 휴리스틱 성능 부족일 수 있다. 상한을 개선했다고 주장하려면 독립 제약 검증이 필요하다. 그다음 동일 인스턴스에서 차량 가용량만 변경하고 새 해의 비용 차분을 계산한다. 변경 문제의 기존 최적값은 not found이므로 소규모에서는 독립 완전열거 또는 MIP로 다시 인증한다. 이 시험은 제안이다.

### 3.2 2단계 생산 경로 문제: 생산 결정을 포함한 확장

Schenekemberg, Scarpin, Pécora Jr., Guimarães, Coelho (2021), European Journal of Operational Research 288(2), 436–449, https://doi.org/10.1016/j.ejor.2020.05.054 ; 저자 데이터 및 결과 https://www.leandro-coelho.com/two-echelon-production-routing-problem/ .

공개 페이지는 2단계 생산 경로 문제의 인스턴스 및 결과 외에 관련 비교 문제를 제공한다. 주의: 저자가 별도로 올린 기존 2E-MDIRP 512개, 작은/중간 MV-PRP 336개라는 규모를 새로운 2E-PRP 본 인스턴스의 개수로 합산하면 안 된다. 신규 2E-PRP 전체 개수·압축 크기 및 독립 파일 오류 목록은 이번 조사에서 확정하지 못했다(not found). 관련 비교 문제의 범위 및 자료 구분은 저자 페이지에 따른다.

생산과 재고, 계층적 운송의 의사결정을 결합한 석유화학 관련 문제로, 차량 부족 시 생산·수송의 병목이 어떻게 결합하는지 작은 구조적 실험을 만드는 데 쓴다. 실제 자동차 다품목 동시 투입에 따른 틱별 정지 비용은 별도 모델이다. 다운로드는 저자 페이지를 이용한다. 자료의 명시적 재배포 라이선스 및 전체 솔버 코드: not found. 상업적 배포에 기본 허용된 자료라고 간주하지 않는다. 출처는 위 DOI 및 저자 페이지.

### 3.3 다품목·다차량 IRP: 차량 용량과 재고 계측 독립 검증

Coelho, Laporte (2013), International Journal of Production Research 51(23–24), 7156–7169, https://doi.org/10.1080/00207543.2012.757668 ; 저자 자료 https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; 작업논문 https://www.cirrelt.ca/documentstravail/cirrelt-2012-53.pdf .

| 속성 | 확인한 범위 및 한계 |
|---|---|
| 형식/접근 | 저자 페이지 인스턴스, 결과, XLS, README, C++ 로더 |
| 규모 | 고객 10~50, 품목 1/3/5종, 차량 1/3/5대, 기간 3/5/7 |
| 수요 | 작업논문의 합성 수요 설정은 정수 균등분포 [10,100] |
| 원 문제 | 기간별 차량 경로와 공유 적재용량, 알려진 수요 및 재고 부족 금지 |
| 변종 | 공급자 무제한 재고와 공급자 보유비 없음 등을 구분하는 별도 데이터가 있으므로 결과를 혼용하지 않는다 |
| 사용권 | 공개 다운로드; 인스턴스·로더별 명시적 라이선스 not found |
| 누락/결함 | 전체 파일 수, 바이트 수, 개별 오류 목록 not found; 데이터와 체커 실행 미실시 |

이 자료는 서로 다른 품목이 동일한 차량 용량을 공유하고 재고가 여러 기간에 걸쳐 변하는 경우에 특히 유용하다. 합성 [10,100] 수요를 실제 자동차 부품 소요량 범위로 전이하지 않는다. 또한 재고 부족을 불허하는 원 문제와 정지·지각비로 결품을 평가하는 우리 문제를 동일한 최적값으로 비교하지 않는다. 공개 자료의 원래 제약을 모두 충족하는 축소 모드가 먼저다. 출처: 위 작업논문과 저자 데이터 페이지.

### 3.4 DIMACS 제12회 구현 챌린지: 독립 체커가 있는 대조군

DIMACS, 12th Implementation Challenge, Vehicle Routing, Inventory Routing Problem 트랙. 공식 규격 및 데이터/결과: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; 대회 홈 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing .

이 자료의 강점은 단순 다운로드를 넘어 입출력 규격, 독립 해 검증기(공식 페이지가 Stephan Beyer의 Python checker를 안내), 데이터의 알려진 예외 및 결과 비교 기준을 함께 얻을 수 있다는 것이다.

| 항목 | 확인 내용 |
|---|---|
| 크기 | small 800개, large 240개; 그중 주최 측이 두 불능 인스턴스를 명시하므로 의도된 실행가능 사례는 1,038개 |
| 기간 | 3 또는 6기간의 설계군; 해당 트랙의 원 문제는 결정론적 수요 및 고정 차량 수 |
| 입수 | 공식 페이지의 인스턴스 아카이브, checker, BKS 스프레드시트 |
| 주요 제약 | 재고 부족 불허, 고객 기간당 한 번 이하 방문, 차량 용량, 거점에서 출발/복귀하는 경로 |
| 객관 비용 | 경로 거리 비용 및 기간말 재고비; 초기 t=0 재고에 기간말 보유비를 다시 매기지 않음 |
| 사용권 | 공개 접근. 다운로드 아카이브 및 checker의 재배포 라이선스: not found |
| 압축 바이트 | not found |
| 실행 여부 | 웹 규격·링크 확인. 체커 실행 및 데이터 전수검증은 아직 하지 않음 |

독립 수지 검사(기호는 본 연구에서 통일; DIMACS 규격에 맞춘 축소 문제):

$$
I_{i,t}=I_{i,t-1}+q_{i,t}-r_i,\quad
0\le I_{i,t},\quad I_{i,t-1}+q_{i,t}\le U_i .
$$

$I_{i,t}$는 고객 i의 기간말 재고, $q_{i,t}$는 배송 수량, $r_i$는 기간 소비량, $U_i$는 고객 보관 상한, 모두 동일 품목 수량 단위. 차량 k 경로 $R_{k,t}$의 배송 합 $\sum_{i\in R_{k,t}}q_{i,t}\le Q_k$, $Q_k$는 적재용량이다. 공급자 재고는 별도 수지로 계산한다. 비용은 DIMACS의 기간말 보유비와 지정 거리 반올림을 재현한다. 초기 재고 이후의 비용 부과 및 배송 직후 재고 상한 검사 순서를 바꾸면 서로 다른 문제를 풀게 된다. 공식 규격 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

**주최 측이 공개한 실제 예외와 비교 함정**

1. Sabs5n5_5_L6와 Sabs5n5_5_H6은 주어진 조건에서 불능인 사례로 명시된다. 이를 성공률의 일반 실행가능 분모에 포함하거나 낮은 비용의 유효한 해를 내면 오판이다. 오히려 불능 판정 회귀시험으로 보관한다.
2. 기존 문헌과 차량 용량 및 거리 반올림 관례가 다를 수 있다. 공식 거리 정의는 $d_{ij}=\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\rfloor$ 형태다. 동일한 원 좌표라도 비용이 달라질 수 있다.
3. 공식 BKS 표는 small 전부가 아니라 600/800개, large 240개를 포괄하며 일부 6기간 대형 small 사례는 빠져 있다. BKS가 없는 사례를 최적성 인증으로 처리하지 않는다.
4. 공식 자료가 안내하는 기존 파일명 매핑을 적용한다. 데이터 파일 이름만으로 결과를 조인하지 않고 원 인스턴스의 조건과 해의 목적함수를 확인한다.

모두 공식 대회 페이지에 근거한다: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

TAKT에서는 이 네 가지를 파서·체커의 초기 실패 픽스처로 사용한다. 원 문제의 불능을 우리 정지비 기반 문제에서 불능이라고 주장하지 않으며, 축소 모드의 재고 부족 금지 제약일 때만 같은 정답이 성립한다. 실제 차량 수 최적화는 각 고정 n에 대해 인스턴스를 변환한 뒤 별도 해를 구해야 한다.

### 3.5 확률·동적 재고 경로 및 규모가 큰 새 IRP

Coelho, Cordeau, Laporte (2014), Computers & Operations Research 52, Part A, 55–67, https://doi.org/10.1016/j.cor.2014.07.001 ; 저자 인스턴스·해 다운로드 https://www.leandro-coelho.com/instances/stochastic-and-dynamic-inventory-routing/ . 원 자료는 단일 차량·단일 품목 구조이므로 확률적 수요의 공개 순서 및 재고 보충 재계획을 시험하기 좋지만 차량 수 결정의 직접 벤치마크는 아니다. 전체 인스턴스 개수, 파일 크기, 명시적 배포 라이선스, 알려진 파일 오류 및 실제 소스 실행 성공 여부는 not found. 이 자료는 난수·정보 경계를 검증하는 별도 소형 어댑터로 쓰고 2E의 차량 확보 데이터와 동일시하지 않는다.

Skålnes, Ben Ahmed, Hvattum, Stålhane (2024), European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 . 현실적인 비용과 지리 및 비정상 수요 구조를 반영한 270개 시험 사례, 10~200 고객, 최대 12기간이라는 논문의 보고 규모를 확인했다. 규모 확대 및 하한·상한의 비교에 유망하다. 다만 이 조사에서는 논문에 대응하는 원 아카이브의 직접 접근·파일별 라이선스·바이트 크기·파일 결함을 확정하지 못했으므로 not found로 남긴다. 즉시 내려받아 사용 가능한 것으로 분류하지 않는다. 인스턴스 규모는 연구 조건이지 TAKT 실제 자동차 공장 수를 정하는 자료가 아니다.

## 4. (c),(d) 실측 운송·배차 자료: 전이할 것은 입력 분포이지 최적 대수가 아니다

### 4.1 독일 DT-DISPO — 현업 운송 주문·차량 배차

Winkler, Brödel, Heindl, Klein, Paper (2026), Data in Brief 67, 113019, https://doi.org/10.1016/j.dib.2026.113019 ; 공개 데이터 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; Zenodo 다운로드 https://zenodo.org/records/19052657 .

| 항목 | 확인 내용 |
|---|---|
| 데이터 크기 | 31,352개 기록, 약 2.5 MB CSV |
| 실측 맥락 | 독일 두 화물 운송업체의 운송 배차, 각각 37대 및 83대 HCV, 2024년 기록을 다루며 업체별 관측 기간이 다름 |
| 자료 필드 | 익명화한 위치, 시간창, 거리, 배정 차량/운전자 등 배차 정보 및 여러 날에 걸친 운송 구분 |
| 획득 | Zenodo 레코드의 CSV 및 논문 데이터 사전, 원 레코드의 버전·파일 체크섬을 취득 시 고정 |
| 접근 조건 | 공개 레코드. 데이터의 구체적인 재배포 라이선스 표기를 이번 조회에서 확정하지 못함: not found. 논문과 데이터의 라이선스를 동일하다고 가정하지 않음 |
| 추가 결함 | 논문이 공개한 익명화 오차 외의 확정 파일 오류 목록 not found; CSV 전수 파싱하지 않음 |

논문이 제시한 위치 익명화 관련 거리 오차의 중앙값은 업체별 6.1 km, 5.8 km(사분위 범위 2.4~11.8 km, 3.1~9.4 km), 경로 계산 시간의 관련 오차는 각각 8분 미만, 7분 미만 수준으로 보고된다. 우리 30초 단위로 환산하면 16틱, 14틱 미만에 해당하되 개별 모든 운송의 절대 오차 한계라는 뜻이 아니다. 경로 계산 시간은 실제 현장 주행시간 센서 관측과 다르다. 저자의 분포 비교 검정 결과는 익명화 영향을 평가한 것이지 원 좌표와 시간창의 동등성 보장이 아니다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ .

사용 방법: 업체별로 주문 시간창 폭과 거리의 경험적 분포, 시간대별 배차 시작, 차량별 하루 작업 횟수, 여러 날 작업 비중을 별도로 산출한다. 서로 다른 업체를 혼합하여 하나의 IID 자료로 취급하지 않는다. 차량·날짜를 단위로 블록을 만들고 순서·경계 작업을 보존한다. 배정 이력이 있는 주문은 운영 결과이지 수요 예측 또는 미배정 전체 수요가 아니다. 운행 위치가 가려졌으므로 실제 Leipzig 공급자 좌표와 결합하지 않는다. 배차되지 않은 주문, 실제 공장 BOM, 하역 큐, 생산 지연, 주문별 페널티 및 모든 후보 차량 대수에서의 반복 결과: not found. 37대나 83대를 BMW의 최적 차량 수로 쓰지 않는다. 자료에 근거한 본 프로젝트의 활용 제안이다.

### 4.2 독일 DT-CARGO — 실제 대형 트럭 운행 시계열

Balke, Adenaw (2023), Data in Brief 48, 109246, https://doi.org/10.1016/j.dib.2023.109246 ; 논문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; 원 데이터 https://zenodo.org/records/7599687 ; 별도 최신 레코드 https://zenodo.org/records/16411298 ; 자료 활용 코드 https://github.com/TUMFTM/dt-cargo .

| 항목 | 원 논문 및 저장소 설명 |
|---|---|
| 관측 | 4개 차량군, N3 대형 차량 54대에 계측, 2021년 9월~2022년 4월의 약 7개월, 약 126만 km |
| 해상도 | 10 Hz |
| 트랙 수 | 논문 101,826개 트랙; 1 km 이하 82,024개를 일부 요약 그림에서 제외 |
| 원 파일 | Zenodo 7599687, 5.7 GB로 표기; 파일 MD5 6d04f09dd018e802b85f04e1b324959b |
| 다른 레코드 | Zenodo 16411298, 9.7 GB로 표기; 파일 MD5 bc8899b026b2e2e427abbd635c4b173f |
| 코드 | 저자 GitHub에 환경 파일 및 운행 시계열 활용 예제 |
| 라이선스 | 논문 CC BY 4.0. 데이터 레코드와 코드의 정확한 별도 라이선스는 이번 조회에서 확정하지 못함: not found |
| 명시된 제약 | 좌표 삭제 및 차량 데이터 인식/계측 장치 관련 누락 가능성, 버전별 기록 기간 메타데이터 차이; 실제 공장 OD 경로의 완전한 정답 없음 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://zenodo.org/records/7599687 ; https://zenodo.org/records/16411298 ; https://github.com/TUMFTM/dt-cargo . 기록 기간은 논문과 저장소 메타데이터의 표현이 일치하지 않는 부분이 있으므로 분석할 파일의 날짜 범위를 직접 확인하기 전에는 두 레코드를 병합하거나 7개월/12개월 관측을 동일시하지 않는다. 알려진 추가 파일 오류: not found. 압축 파일의 MD5는 레코드가 표시한 값이며 본 조사에서 바이트를 내려받아 해시를 다시 계산한 결과가 아니다.

논문이 보고한 운행 시간의 일부 차량군 중앙값 범위는 약 0.51~1.31시간이다. 1 km 초과 트랙 가운데 5시간을 넘는 경우가 약 0.6%이고, 보고 자료에서는 400 km 초과 트랙이 관측되지 않았다는 요약은 해당 트랙 정의와 필터에 한정한다. 실제 법정 휴식 한도·전체 주행거리의 물리적 최대값으로 해석하지 않는다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ .

TAKT 변환 제안: 10 Hz의 완전한 30초 구간에는 300 표본이 들어간다. 속도 $v_j$가 m/s, 표본 간격 $\Delta t=0.1$ s이면 구간 거리 근사는 $\sum_j v_j\Delta t$ m이다. 시각을 실제 경과 시간에 맞춰 적분하고 누락 구간을 별도 플래그 처리한다. 독립 트랙을 단순 연결하거나 각 조각을 올림하여 시간을 늘리지 않는다. 차량 운행·정차·가속의 분포 및 시뮬레이터 주행시간 근사 검증에는 유용하지만 적재 중량, 운전자 법정 근무 전체, 부품 운반량 및 차량을 추가했을 때의 생산 편익 자료는 확인되지 않았다(not found). 실제 운행 자료를 생성한 과정을 고려해 차량/날짜 블록으로 평가한다. 위 계산은 단위 변환 및 제안이다.

### 4.3 한국 도로망 기반 CVRP — Asan 판의 비대칭 거리·시간 검증

Lee, Chae, Cha, Song (2023), Mendeley Data, V3, https://doi.org/10.17632/5db8mtw4wg.3 ; 데이터 페이지 https://data.mendeley.com/datasets/5db8mtw4wg/3 .

- 접근: 데이터 페이지 V3 다운로드(약 19 MB), CC BY 4.0. 출처·버전·변경 사실을 표시하는 조건에서 활용할 수 있다.
- 규모: 저자 설명의 54개 기본 데이터셋, 각각 12개 조합, 총 648개 인스턴스. 거리/시간 행렬, 1톤/2.5톤 차량 용량 설정, 3개 수요 조합이라는 설계 조건이다.
- 정보: 좌표 및 한국 T-map 기반 도로 거리/시간 행렬, 기준 해 및 반복 계산 결과. 저자가 제공한 해는 알려진 해와 휴리스틱 결과를 구분하며, 최적 인증 여부를 개별 결과에서 확인해야 한다.
- 검증 가능: 방향별 도로 시간·거리, 행렬의 인덱스 정합성, 적재용량, 경로 목적값 합산 및 도로망 대 유클리드 거리 차이.
- 검증 불가: Asan 실제 완성차 공장의 대형 인바운드 트럭 수, 도크·휴식·적재 제약 및 시간대별 교통 충격 분포, 비용 장부.
- 알려진 추가 결함: not found. 데이터 설명 및 파일 이름만으로 알고리즘·해 상태를 단정하지 않는다. 원 파일 전수 계산은 하지 않았다.

근거: https://data.mendeley.com/datasets/5db8mtw4wg/3 . 이 자료는 우리 아산 판의 독립 외부 도로망 검증 자료로만 활용한다. 행렬 $T_{ij}$를 읽을 때 $T_{ij}=T_{ji}$를 강제하지 말고 원 값을 사용한다. 경로 $p_0,\ldots,p_m$의 정적 주행 시간은 $\sum_{k=0}^{m-1}T_{p_k,p_{k+1}}$이며 단위가 초라면 전체 합을 30으로 나눈 후 이벤트 경계의 틱 관례를 적용한다. 경로 수 및 실제 차량 수는 별도다. 위 계산은 데이터 인터페이스 설계다.

### 4.4 미국 BTS Freight Mobility Initiative — 지역 간 운행시간의 외부 스트레스 범위

미국 Bureau of Transportation Statistics, Freight Mobility Initiative, county-to-county truck travel time 데이터(2025 공개 자료). 기관 소개 https://www.bts.gov/freight-mobility-initiative ; 데이터 카탈로그 https://data.bts.gov/Trucking-and-Motorcoaches/BTS-Freight-Mobility-Initiative-County-to-county-t/77a8-zryr/about_data .

기관 자료는 약 30만 트랙터 표본에 기반한 지역 간 트럭 이동시간 및 25/50/75분위 요약을 제공하는 실험적 통계다. 다운로드는 데이터 포털의 내보내기 기능/카탈로그를 이용하며, 전체 행 수·다운로드 바이트·이 레코드의 명시적 재사용 조건은 not found. 실제 개별 차량의 GPS 원자료를 얻었다는 뜻이 아니다. 여행시간은 출발·도착 기준 관측 경과시간이므로 순수 주행시간과 동일하다고 볼 수 없고, 표본 편향과 지역 집계 및 희소 지역 쌍의 영향이 있을 수 있다. 위 기관 페이지 근거. 추가 확정 결함 목록: not found.

BMW Spartanburg를 참조한 판의 스트레스 테스트에서는 대상 지역 쌍의 공개 분위수가 실제로 존재하는지 먼저 확인한다. 공통 거리 범위에서 정상/지연 조건의 경과시간 분포가 비현실적으로 좁은지를 진단하는 데는 도움이 된다. 25/50/75분위 세 개로 꼬리분포를 임의 복원하여 실제 95/99분위라고 보고하거나 모든 30초 틱의 이동을 독립 표본으로 생성하지 않는다. 실제 Spartanburg의 노선별 수치, 공장별 OD와 비교해 일치하는지의 결과는 not found. 이는 적용 제안이지 기관이 제공하는 차량 규모 처방이 아니다.

### 4.5 실제 배차 동적 대회 — EURO Meets NeurIPS 2022 VRP

Kool, Bliek, Numeroso, Zhang, Catshoek, Tierney, Vidal, Gromicho (2022 대회, 2023 논문), The EURO Meets NeurIPS 2022 Vehicle Routing Competition, Proceedings of Machine Learning Research 220, 35–49. https://proceedings.mlr.press/v220/kool23a.html ; 대회 https://ortec.github.io/euro-neurips-vrp-2022/ ; 재현 시작 코드 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

| 속성 | 확인 내용 |
|---|---|
| 범위 | ORTEC 도로 기반 정적/동적 차량 경로, 200~1,000 고객 규모, 시간창 및 적재 제약 |
| 동적 공개 | 1시간 단위 epoch(우리 시간으로 120틱); 이후 주문에 대한 사전 정보 제한 |
| 입수 | 공식 문제 설명 및 데이터 링크, quickstart repository |
| 코드 | controller.py, environment.py, tools.py, solver.py와 HGS 기반 예제 등. 코드 MIT |
| 데이터 권리 | CC BY-NC 4.0; 상업적 제품에 데이터 그대로 넣지 않고 별도 권한 확인 |
| 목적 | 주행시간 중심의 대회 평가, 기다림/생산 정지의 원장과 다름. 실제 고정 보유 대수의 경제적 선택을 그대로 풀지 않음 |
| 개수/크기 | 모든 다운로드 인스턴스의 정확한 개수 및 바이트 not found |
| 결함 | 공개 설명에서 확정한 추가 파일 오류 not found. 코드·숨은 평가 문제를 실행하지 않음 |

대회 규격과 구현은 주문 공개 전의 미래 정보 유출을 막는 회귀시험에 활용한다. 원래 공개 인터페이스를 유지한 정적/동적 모드 비교, 제약 검사, 거절/미방문 오류 처리, 운행계획 변경 범위를 기록한다. 당시 대회에서 숨겼던 평가 사례가 현재도 비공개라는 보장은 없으므로 우리 연구용 독립 홀드아웃은 별도로 봉인한다. 당시 성적을 우리 장부의 CU 절감률로 환산하지 않는다. 출처: https://proceedings.mlr.press/v220/kool23a.html ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### 4.6 다기간·다일 여행: 하루 경로 수를 보유 차량 수로 잘못 세는 문제

Izadkhah, Wang, Lainez-Aguirre, Pinto, Gounaris (2026), Transportation Research Part E: Logistics and Transportation Review 206, 104582, https://doi.org/10.1016/j.tre.2025.104582 ; 연구실 자료 안내 https://gounaris.cheme.cmu.edu/datasets/pvrpmdt .

Periodic Vehicle Routing Problem with Multi-Day Trips(PVRPMDT)는 여러 날 이어지는 운행을 포함하는 경로 문제다. 논문의 실험 인스턴스는 파생 사례 240개, 고객 12~32, 계획 기간 4 또는 6일, 최대 3일 여행 설정을 포함한다. 산업용 가스 물류 사례이며, 파생 자료의 거점·비용 구성은 원 자료를 변환한 것이다. 논문의 해법 결과를 자동차 물류의 보편적 차량 규모 또는 운전자 근무 규정으로 전이하지 않는다. 출처: 위 DOI.

연구실 데이터 페이지는 이번 조회에서 안정적으로 열리지 않아 실제 다운로드·ZIP 크기·라이선스·체커·알려진 개별 오류를 검증하지 못했다(not found). 원문에서 확인한 연구 후보로만 남기고 즉시 사용 가능한 자료로 과장하지 않는다. 차량이 날을 넘겨 운행할 수 있는 경우, 달력일 별 경로 수의 최대치만으로 차량 수를 구하면 부족할 수 있는지 검사하는 구조적 동기가 된다.

독립 소형 정답 제안: 출발·종료와 주행/서비스 시간까지 고정한 여행 구간 집합에서 위치 이동과 휴식 제약이 없다면 $n_{\min}=\max_t \sum_j 1(a_j\le t<b_j)$는 최소 동시 수행 자원 수다. 여기서 $a_j,b_j$는 여행 j의 시작/끝 시각. 동일 차량에 배정되는 여행 사이에 이동·휴식·위치 제약이 있다면 이는 하한이지 반드시 실현 가능한 대수가 아니다. 이 식은 고정 구간 겹침으로부터 자체 유도한 테스트 정답이다. 구간의 종료와 다음 시작이 같을 때 시간 경계 규칙도 검사한다. PVRPMDT는 고정 차량 수 조건의 다기간 경로 시험에 활용하고, 위 단순 하한을 원 논문의 전체 모델로 오인하지 않는다.

## 5. (d) 재현 패키지 및 오픈소스 — 기존 보고서와의 차이

### 5.1 논문에 고정된 SimOpt 재현 패키지

Eckman, Henderson, Shashaani (2023), INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2023.1273 . 기존 보고서의 현재 개발 SimOpt 저장소 대신 논문 시점에 고정된 아카이브를 추가한다. https://github.com/INFORMSJoC/2022.0011 ; https://doi.org/10.5281/zenodo.7468744 .

| 항목 | 내용 |
|---|---|
| 입수 | INFORMSJoC 논문 스냅샷 및 Zenodo 고정 레코드, README/예제 |
| 권리 | 저장소 MIT. 동봉된 별도 자료가 있으면 각각의 조건을 확인 |
| 내용 | 문제·모형·솔버 실험을 분리, 난수 스트림 및 반복, 후속 평가, 성능 비교 실험 |
| 예시 예산 | 논문 코드의 예시에서 10 macroreplications 및 200 postreplications 사용 사례. 모든 문제에서 충분한 반복 수라는 뜻은 아님 |
| 구현 규모 | 전체 바이트와 정확한 시험 문제 수는 버전 및 포함 범위를 확정하지 못해 not found |
| 결함 | 공개 패키지의 TAKT 어댑터 및 해당 프로젝트에서의 실행 결과 not found; 알려진 모든 버그를 조사한 것은 아님 |

이 스냅샷은 확률적 최적화 솔버의 선택 성능과 시드 관리, 선택 후 평가를 다시 확인하는 기준이다. 우리 규모 n은 1차원 정수이고 전체 열거가 가능한 범위라면 무거운 메타휴리스틱을 도입할 필요가 있는지부터 평가한다. 논문 예시의 반복 수를 그대로 가져오지 않고, 우리 비용 분산과 허용 오차에서 반복 수를 결정한다. 출처: https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 .

### 5.2 동적 배차 논문 재현: 미래 유출 및 대조군

Kullman, Dudorov, Cousineau, Mendoza, Goodson (2025 온라인 공개), INFORMS Journal on Computing, https://doi.org/10.1287/ijoc.2024.0838 ; 코드·데이터 https://doi.org/10.1287/ijoc.2024.0838.cd ; https://github.com/INFORMSJoC/2024.0838 .

- 입수/권리: 논문 고정 스냅샷, MIT 저장소. README·환경·학습 및 시험 설정을 보존한다.
- 내용: 동적 라우팅 관련 비교 및 평가 코드, 완전정보 비교, 재최적화, 최근접 기반 대조군 등의 구현. 설정 예시의 n_runs=250은 그 연구의 평가 설정이지 TAKT 추천 반복 수가 아니다.
- 검증 가능: 미래정보를 이용한 비교와 실시간 정책의 구별, 정책별 공정한 실행 및 독립 반복의 구조.
- 검증 불가: 다단계 생산 BOM 비용 및 트럭 규모의 경제 최적, 실제 OEM 원자료.
- 전체 데이터 바이트, 정확한 인스턴스 수, 독립 실행 결과 및 추가 파일 결함: not found. 여기서 프로그램을 돌리지는 않았다.

이 패키지에서 딥러닝 정책을 그대로 채택할 필요는 없다. 선택 정책을 바꾸기 전에 미래 유출 방지 테스트와 기초 대조군을 재사용하는 것이 이번 연구의 목표다. 근거는 위 DOI와 저장소.

### 5.3 OR-Tools — 도크 및 운송 제약의 독립 구현

Google OR-Tools 공식 저장소 https://github.com/google/or-tools (Apache-2.0), 차량 경로 https://developers.google.com/optimization/routing , 도크 자원 제약 예제 https://developers.google.com/optimization/routing/cvrptw_resources , 방문 누락 페널티 https://developers.google.com/optimization/routing/penalties .

공식 도크 예제는 차량 4대, 거점의 동시 자원 용량 2, 적재/하역 5분이라는 합성 설정을 제시한다. 우리 단위로 5분=10틱이다. 이는 실제 공장 도크 용량 범위가 아니다. 누적 자원 제약의 독립 구현으로 시간 겹침을 검사할 수 있다.

$$
\sum_j 1(a_j\le t<b_j)\le d_{\rm dock}
$$

$a_j,b_j$는 도크 점유 시작 및 종료, $d_{\rm dock}$는 동시 점유 가능 도크 수. 시간 경계 규칙은 TAKT 이벤트 우선순위에 맞춘다. 식은 도크 자원 예제에 대응하는 자체 표현이다. 차량 추가의 손실 체감이 실제로는 도크 병목 때문에 생기는지, 도크 용량 위반으로 생긴 가짜 개선이 아닌지 소형 시나리오에서 독립 검사한다. 경로 해법의 일반 목적값을 최적 인증으로 해석하지 않으며, 별도의 하한이나 정확한 탐색이 필요하다. 공식 방문 누락 페널티는 방문을 생략하는 결정에 대한 일회성 비용으로, 시간에 비례하는 우리 작지 지각비를 곧바로 대체하지 못한다. 출처: 위 Google 문서.

설치: 별도 고정 환경에 ortools 패키지를 설치하고 버전과 의존성을 기록한다. 전체 파일 크기 및 이번 연구에서의 실행 성공 여부: not found. 공개 예제의 알려진 개별 코드 오류는 확인되지 않았으며, 이것을 오류가 없다는 인증으로 보지 않는다.

### 5.4 코드 재사용 우선순위와 사용권

| 구성요소 | 재사용 방식 | 조건 |
|---|---|---|
| 2E-IRPFM, 다품목 IRP | 연구용 파일 확보 후 데이터 어댑터 작성 | 명시 라이선스 not found, 원 데이터 재배포·제품 번들 금지 우선 |
| DIMACS 체커 | 외부 독립 검사 실행 또는 규격에 맞춘 별도 체커 | 코드 및 데이터 사용권 미확인, 공개 열람과 코드 재배포 권한은 다름 |
| EURO/NeurIPS | 환경 정보 공개 및 제약 검사 패턴 | 코드 MIT, 자료 CC BY-NC 4.0 |
| SimOpt 논문 스냅샷 | 반복/선택/후속 평가 구조 재현 | MIT, 원문 및 동봉 파일 조건 확인 |
| OR-Tools | 축소 검증기, 도크 자원 및 경로 제약 | Apache-2.0, NOTICE 등 해당 의무 유지 |
| 한국 CVRP V3 | 거리/시간 파서 검증 | CC BY 4.0, 출처·변경 표시 |
| 독일 운송 원자료 | 연구용 분포 추정 | 레코드별 권리 확인 전 제품 포함/재배포 보류 |

출처: https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/INFORMSJoC/2022.0011 ; https://github.com/google/or-tools ; https://data.mendeley.com/datasets/5db8mtw4wg/3 ; https://zenodo.org/records/19052657 ; https://zenodo.org/records/7599687 .

이 표는 사용권 보수적 판정이다. 공개 열람, 무료 다운로드, 오픈소스, 개작·상업 이용·재배포를 각각 구별한다. 별도의 라이선스가 확인되지 않은 데이터/코드는 이 저장소에 복제하지 않는다. 권리 표기는 취득 시 라이선스 파일과 데이터 레코드를 다시 확인한다. CC BY-NC 데이터는 상업적 TAKT에 그대로 사용할 수 있다는 결론을 내리지 않는다. CC 공식 문서 https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc/4.0/ ; Apache 공식 https://www.apache.org/licenses/LICENSE-2.0 .

## 6. (c) 공개 수치의 적용 범위 및 발견하지 못한 수치

수치가 같은 단위를 가졌더라도 관측 단위와 제약이 다르면 합치거나 평균하지 않는다.

| 자료 | 공개 수치/범위 | 이전할 수 있는 조건 | 이전하면 안 되는 값 |
|---|---|---|---|
| 2E-IRPFM | 256개; 고객 5~50; 기간 3/6; 공급자·공장 조합 4종 | 원 문제의 기간·재고·임대 조건을 재현한 경우 | 공장별 실제 차량 대수 및 CU/틱 |
| 다품목 IRP | 품목 1/3/5, 고객 10~50, 차량 1/3/5 | 품목 공유 적재 및 재고 수지 | BOM 정지 및 실제 부품 수요 |
| DIMACS | 800+240, 불능 2개 | 규격과 반올림 및 원 제약 동일 | 전체 TAKT 비용·정시율 최적 |
| DT-DISPO | 31,352 기록; 37/83 HCV; 익명화 거리 오차 중앙값 약 6 km | 독일 업체별 유사 운송 업무와 시간창 비교 | BMW 차량 최적값, 실제 좌표 |
| DT-CARGO | 54 계측 차량; 4개 군; 10 Hz; 약 126만 km | 비슷한 N3 운행의 시간/속도 분포 | 보유 대수 편익 및 도크 시간 |
| 한국 CVRP | 54×12=648; 1/2.5톤 | 동일한 행렬/용량/경로 목적을 비교 | Asan의 실제 HCV 운행·교통 시간 분포 |
| BTS | 약 30만 트랙터 표본, 25/50/75분위 | 지역 간 경과시간의 비교 | 95/99분위·개별 OD 및 대수 |
| EURO/NeurIPS | 200~1,000 고객; 1시간 epoch | 공개 정보와 제약 및 대회 목표 동일 | 생산 라인 정지 비용 |
| PVRPMDT | 240개 파생 사례; 고객 12~32; 4/6일; 최대 3일 여행 | 다일 운행의 구조 비교 | 동일 OEM 근무·비용 및 차량 대수 |
| SimOpt 스냅샷 | 10 macroreplications, 200 postreplications 예시 | 동일 문제·솔버·예산에서 재현 | TAKT 통계적 충분 반복 수 |
| OR-Tools 도크 예제 | 4대, 2자원, 5분 서비스 | 소형 제약 단위시험 | 자동차 실제 도크 설계 |

수치 원 출처(행 순서): https://www.cirrelt.ca/documentstravail/cirrelt-2019-36.pdf ; https://www.cirrelt.ca/documentstravail/cirrelt-2012-53.pdf ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://data.mendeley.com/datasets/5db8mtw4wg/3 ; https://www.bts.gov/freight-mobility-initiative ; https://proceedings.mlr.press/v220/kool23a.html ; https://doi.org/10.1016/j.tre.2025.104582 ; https://github.com/INFORMSJoC/2022.0011 ; https://developers.google.com/optimization/routing/cvrptw_resources .

| 요청할 직접 근거 | 조사 결과 |
|---|---|
| BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg에서 동일 수요·동일 정책에 대해 모든 대수의 정지·지각·자체 운송비가 있는 공개 데이터 | not found |
| 일본 Mikawa/Škoda 등 해당 OEM 공장별 완전한 공급망 BOM·도크·작지·차량·운전자 결합 원자료 | not found |
| 실제 트럭 한 대 추가당 정지·지각 비용 절감의 일반적 범위(30초 단위, 동일 비용 정의) | not found |
| 무릎점 이후 가장 경제적인 차량 수라는 공개 반복 연구의 보편적 결과 | not found |
| 공개 자료에서 TAKT의 29→40 인접 팔 시드별 원장 및 최적 대수 | not found |
| 실제 공장별 서비스 목표, 운영 위험 한도, 원가 계수의 채택 값 | not found |
| 현재 코드에 적용했을 때 공개 벤치마크 통과율 및 외부 데이터 적합도 실측 | not found: 이번 조사는 실행하지 않았음 |

따라서 문헌에서 보고한 인스턴스 크기와 차량군 규모, 도로 오차 범위를 실증 차량 규모 최적화 결과라고 부르지 않는다. 일반 조사에 이미 수록된 개별 공장 내 밀크런 논문의 결과를 재인용해 누락된 공개 원자료를 대체하지 않는다.

## 7. (e) 재현 가능한 TAKT 시험 — 데이터 층, 기준판, 홀드아웃 및 무효화 계약

이 절은 실제 실행 결과가 아닌 제안이다. 사전 선택에 사용한 대수와 시드 수는 기존 보고서와 연결해 비교 비용을 줄이기 위한 선택이다. 원 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q112/webgpt.md . 새로운 자료의 역할은 기존 계획에 외부 검증을 추가하는 것이다.

### 7.1 입력 데이터 원장

외부 데이터나 연구 코드 다운로드 시 다음 항목을 기록한다. 현재 파일에는 실제 ZIP을 복사하지 않는다.

    asset_id, title, authors, year, venue, doi, landing_url,
    download_url, retrieved_at_utc, dataset_version, git_sha,
    upstream_checksum, local_sha256, file_bytes, licence_id,
    licence_scope, licence_evidence_url, attribution_text,
    allowed_use, redistribution_allowed, source_is_synthetic,
    source_timezone, time_unit, quantity_unit, distance_unit,
    scenario_family, raw_row_count, parsed_row_count,
    missing_count, rejected_count, duplicate_count, parser_version,
    known_issue_ids, split_id, transformation_manifest_sha

원문 데이터가 없는 경우 원문만 존재함을 표시한다. 파일명·버전·라이선스를 추측하지 않는다. 공개 결과에 BKS라고 쓰여 있으면 optimal과 구분하고 하한/상한/갭 및 목적의 단위를 저장한다. 공식 규격의 반올림 및 불능 사례를 기록하는 직접적 근거: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

정확한 해가 알려진 축소 문제에서 최소화 목적의 하한 $LB$와 검증된 가능 해 비용 $UB$는 $LB\le J^*\le UB$를 만족한다. 분모가 0이 아닐 때 보고용 상대 갭을 $(UB-LB)/|UB|$로 정의할 수 있지만 해당 솔버가 보고하는 갭의 분모 관례도 별도로 저장한다. 원 자료와 다른 목적값을 섞으면 이 관계를 검증할 수 없다. 위 부등식은 하한/상한의 정의에 의한 것이며 실제 우리 결과가 아니다.

### 7.2 단계별 외부 기준과 봉인할 자료

| 단계 | 개발/기준 | 독립 검증 또는 봉인 자료 | 통과할 증거 |
|---|---|---|---|
| V0 원장 | K-01~04의 수작업 정답, 기존 비용 원장 | K-05/06 및 추가 비단조·경계 픽스처 | 원장/차분/정시율/자원 정답과 일치 |
| V1 단일 계층 | DIMACS small 일부 3기간군 | 미사용 6기간군과 주최 측의 불능 2개 | 원 규격 및 checker 합격, 불능 올바른 표시 |
| V2 다품목·다계층 | 다품목 IRP 및 2E-IRPFM의 작은 구조 | 공급자·공장 조합 또는 비용 조건 하나를 전부 보류 | 같은 비용·제약의 하한/상한과 비교, 수지 일치 |
| V3 입력 현실성 | DT-CARGO 일부 차량 및 DT-DISPO 일부 날짜/업체 | 다른 차량/날짜 블록 또는 업체 | 사전에 정한 물리량/분포 비교, 메타데이터 일치 |
| V4 동적 정보 | EURO/NeurIPS 공개 개발 사례 | 따로 봉인한 시나리오 및 반례 | 미래 주문이 앞선 행동을 바꾸지 않음 |
| V5 지역 전이 | Leipzig의 기존 도로와 개발 자료 | 한국 CVRP V3에서 별도 보류한 인스턴스 및 Asan 판 | 비대칭 시간/거리, 도크·정지 및 장부 평가 |
| V6 차량 규모 | 기존 Leipzig 29대 | 독립 시드의 모든 후보 대수 | 비용·정시율·법규·blocked 판정, 경제 후회 |
| V7 외부 판 | Leipzig에서 동결한 방법 | Asan 독립 탐색 및 테스트 시드(진정 미사용일 경우) | 현지 경제적 후회 및 서비스 계약 |

이 분할은 제안이며 원 데이터 확보 후 정확한 ID 목록을 정한다. 이미 개발에 사용한 Asan을 홀드아웃으로 부르면 안 된다. 그러한 경우 실제 미사용 판을 고른다. 가족 관계가 있는 파생 인스턴스는 같은 그룹으로 분할하여 원 인스턴스가 학습/시험 양쪽에 들어가지 않도록 한다. 데이터의 시간순 홀드아웃이 목적이면 날짜·차량 그룹의 상관구조를 보존한다. 정적/동적 대회의 평가 구조 참고: https://ortec.github.io/euro-neurips-vrp-2022/ ; 확률적 최적화 평가 구조: https://github.com/INFORMSJoC/2022.0011 .

### 7.3 실행 기준판 및 비교군

기준판: EU-LEIPZIG, 29대, 현재 승인된 정책. 초기 상태, 설비·BOM·수요, 차량/운전자 배치 규칙, 비용, 법규, 도크 및 종료 틱을 동결한다. 24~40대 정수(17개 팔)는 기존 보고서의 제안 범위를 사용한다. 실제 허용 범위가 다르면 시드 실행 전에 확정한다. 차량 대수 범위의 최솟값/최댓값에서 최적이 나오고 바깥 방향으로 개선 가능하면 경계 결과로 표시하거나 사전 규칙대로 범위를 확장한다. 기존 내부 29→40에 대한 과거 짝 데이터는 탐색 참고이고 독립 본시험으로 재활용하지 않는다.

| 비교군 | 선택 방법 | 역할 |
|---|---|---|
| A | 29대 고정 | 기준판 |
| B | 개발 시드에서 모든 정수 대수의 표본평균 비용 최소, 가능 제약 적용 | 경제적 기준 알고리즘 |
| C | 인접 편익과 증분비용의 첫 교차점 | 체감 및 단조 가정 검증 |
| D | 고정된 현거리 또는 Kneedle 무릎점 | 기하학적 진단 대조군 |
| E | 서비스 제약만 충족하는 최소 대수 | 비용 최소와 서비스 최소의 차이 |
| F | 독립 시험 시드에서 모든 후보를 평가 | 선택 절차의 후회 비교용; 이를 실제 정책의 미래정보로 사용하지 않음 |

권장 파일럿: 신규 15 시드 × 17팔 = 255 실행. 15는 기존 보고서의 파일럿 규모를 이어받은 제안이며 반복 충분성을 보장하지 않는다. 독립 본시험 시드 수는 파일럿의 짝차이 표준편차, 원하는 신뢰구간 반폭, 서비스 위험 기준 및 다중 비교 설계로 정한다. 확정 반폭, 실제 분산, 총 실행 시간: not found. 해당 설계 참고: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://github.com/INFORMSJoC/2022.0011 .

정책 비교 전에 지각비 보정·원장 계측은 행동 변경과 분리한다. 차량 수와 빈 복귀 정책 또는 운전자 규정 변경을 동시에 수행하지 않는다. 공개 데이터의 목적값에 맞춘 축소 검증 모드와 실제 평가 장부 모드를 구별한다.

### 7.4 공통 난수, 원장 및 독립 해 검증

실행기만 시나리오 파일을 읽는다. 주문 ID, 발생 틱, 납기, 품목·수량과 외생 공장/교통 충격을 대수 팔 사이에 고정하고 SHA를 저장한다. 개체 또는 행위별 난수 소모 횟수에 따라 외생 주문이 달라지지 않는지 검사한다. 운행이 존재하지 않는 팔에 해당 운행 난수 이벤트를 임의로 강제하지 않는다. 공통 외생 충격의 시공간적 의미를 보존하는 결합을 사전에 정의한다. 출처: Glasserman & Yao (1992), https://doi.org/10.1287/mnsc.38.6.884 ; 동적 공개 인터페이스 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

실행 결과 최소 원장(기존 보고서 원장에 외부 검증을 위한 열 추가):

    board_id, code_sha, config_sha, ledger_version,
    scenario_id, exogenous_hash, seed, random_stream_version,
    candidate_n, driver_n, policy_id, split_id, H_ticks,
    stop_cost, close_late_cost, open_accrued_late_cost,
    own_fixed_cost, own_variable_cost, inventory_cost, other_cost,
    legacy_total, corrected_total, due_order_ids_hash,
    due_orders, ontime_orders, open_overdue_orders, open_overdue_qty,
    drive_ticks, loaded_ticks, dock_wait_ticks, rest_ticks,
    legal_violations, new_blocked_ids, checker_status,
    run_status, terminal_state_hash, event_log_sha,
    benchmark_asset_id, parser_version, comparator_objective

독립 checker는 해당 실행에서 이벤트로부터 재고 수지, 도크 겹침, 차량 적재량, 비용, 작지 코호트를 다시 계산한다. 원래 시뮬레이터가 스스로 출력한 total과 stop/late만 비교해 독립 검증이라고 부르지 않는다. 공개 IRP 원 문제에서 재고가 음수가 되면 실패이고 우리 완전 모드에서 정지가 비용으로 나타나는 경우와 구별한다.

합성 원장 픽스처 T-01: H=100, 납기=80, 수량=5, 단가=2. 완료=90이면 100 CU, 미완료면 200 CU, 정시 완료면 0. 이는 자체 계산이다. 기존 완료 시 과금에서 미완료가 0이 되는 현상을 검출한다. 종료 H 직전과 정확히 H에 완료되는 경계 및 초기에 이미 납기를 지난 작지도 별도 테스트한다. 정시율 분모는 모든 대수 팔에서 고정한다.

T-02: 두 정책이 같은 외생 사건을 받되 차량 추가가 배차 횟수와 내부 난수 소비 수를 바꾸도록 설정한다. 주문 해시가 달라지면 짝비교 무효. T-03: 이후에 공개할 주문 하나를 변경하되 공개 시각 이전에 정책이 다른 조치를 내리면 미래 유출을 기각한다. T-04: OR-Tools 도크 예제와 동형의 동시 점유 사례에서 물리적으로 동시에 들어갈 수 없는 해를 만들고 체커가 거부하는지 확인한다. 출처: https://developers.google.com/optimization/routing/cvrptw_resources ; https://ortec.github.io/euro-neurips-vrp-2022/ . 테스트 입력 자체는 제안이다.

### 7.5 계산 및 판정 코드의 최소 구조

언어 독립 의사코드(실제 저장소 코드에 통합한 것이 아니다):

    freeze(code, board, ledger, policy, candidate_n, splits, tolerance_contract)
    run_exact_synthetic_fixtures()
    verify_external_benchmark_parsers_and_checkers()
    for s in train_seeds:
        exogenous = freeze_scenario(board, s)
        for n in candidate_n:
            row, events = simulate_fixed_policy(n, exogenous)
            require(row.exogenous_hash == exogenous.hash)
            independently_reconcile(events, row)
            write_row(row)
    assert_unique_complete_pairs_and_fixed_cohorts()
    compute_paired_adjacent_benefits_costs_and_net()
    choose_SAA_candidate_on_train()
    choose_first_crossing_on_train()
    choose_knee_on_train_or_explicit_none()
    choose_min_service_candidate_on_train()
    freeze_choices_and_multiplicity_plan()
    for s in test_seeds:
        exogenous = freeze_scenario(board, s)
        evaluate_all_n_for_independent_reference(exogenous)
    compare_fixed_candidates_with_baseline_and_all_feasible_n()
    repeat_frozen_selection_rule_on_true_heldout_board()
    publish_confidence_intervals_unresolved_cases_and_failures()

독립 시드의 대수별 표본평균 최소값 자체도 확률적 추정치이므로 전역 참 최적의 정답으로 취급하지 않는다. 대신 동시 신뢰구간을 이용해 지정 후보 범위에 대한 후회 한계를 추정한다. 비용 허용률 $\gamma_C$, 정시율 허용 열화 $\gamma_O$, 경제적 후회 허용액 $\delta_R$는 책임자가 사전에 확정한다. 확정값은 not found. 실험이 실패했을 때 기준을 사후 조정하지 않는다.

후보 $n_c$와 기준 $n_0$의 시드별 차이는
$$
Z^C_s=C_s(n_c)-(1+\gamma_C)C_s(n_0),\quad
Z^O_s=OTIF_s(n_c)-OTIF_s(n_0).
$$
평균 $Z^C$의 사전 지정 신뢰상한이 0 이하, 평균 $Z^O$의 하한이 $-\gamma_O$ 이상이면 상대 비용 및 정시율 비열등성의 해당 절을 만족한다(기준 평균 비용 양수, 신뢰수준 및 다중 비교는 사전 정의). 각 실행 가능 비교 대수 $m$에 대한 $C_s(n_c)-C_s(m)$의 동시 상한이 모두 $\delta_R$ 이하라면 검사한 후보 집합에 한해 허용 후회 내라고 주장한다. 반대로 어떤 독립 확인된 실행가능 m에 대한 동시 하한이 $\delta_R$를 초과하면 선택 방법을 기각한다. 신뢰구간이 넓거나 제약 상태가 미확정인 경우는 증거 보류다. 짝 추정과 선택 후 평가 근거: https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm ; https://doi.org/10.1287/opre.51.5.814.16751 ; 재현 패키지 https://github.com/INFORMSJoC/2022.0011 .

법규 위반 및 신규 blocked 작지 기준은 기존 프로젝트 판정 계약에 따라 독립적으로 판정한다. 표본에서 위반 0건이 곧 실제 확률 0이라는 보장은 없으며, 규칙 차원의 안전 검사를 함께 둔다. EU 법규 원문 https://eur-lex.europa.eu/eli/reg/2006/561/2024-12-31/eng/ . 국내외 판마다 적용 법규를 구분하고 이번 연구에서 새로운 법적 수치를 주입하지 않는다.

### 7.6 기각 조건 — 방법이 실패했음을 어떻게 증명할 것인가

| 관측 | 무엇을 무효화하는가 | 조치 |
|---|---|---|
| 공개 체커가 거부하거나 자체 재합산과 불일치 | 파서/비용·제약 구현 | 해당 외부 결과 모두 보류 |
| DIMACS의 불능 2개에 가능 해라고 판정 | 축소 IRP 제약 구현 | 원 제약 재검토 |
| 동일 시드 외생 해시 또는 납기 코호트가 달라짐 | 차량 추가의 짝 비교 | 난수 스트림·수요 정의 수정 및 재실행 |
| 장부상 열린 overdue 작지가 무과금이라 경제 순위 반전 | 기존 원장으로 선택한 대수 | 보정 장부 별도 산출, 원인 검증 |
| K-04에서 첫 교차 방식이 n=2에서 멈추고 n=4를 놓침 | 일반 단조 조기 종료 주장 | 전 구간 정수 열거 또는 구조 조건 검증 |
| K-01에서 세 f에 무조건 같은 경제 대수 출력 | 무릎=경제 최적이라는 주장 | 비용 기반 결정과 무릎 진단 분리 |
| 선형/평탄 데이터에서 무릎가 확정이라고 출력 | 기하학적 검출 및 실패 상태 처리 | 명시적 없음/불확실 상태 추가 |
| 미래 주문만 바꿨는데 공개 이전 정책이 변경 | 실제 실행 가능한 정책이라는 주장 | 정보 인터페이스 격리 |
| 선택 대수가 독립 시드에서 비용/OTIF 계약 위반 또는 허용 후회 초과 | 선택 절차 채택 | 기각. CI가 불충분하면 보류 |
| 미사용 판에서 고정 절차가 독립 대수 비교에 실패 | 판 간 전이 가설 | 판별 교정·적용 범위 제한 |
| 공개 도로/시간 자료의 조건과 판 모델이 현저하게 다름 | 해당 입력분포의 전이 가정 | 차종·지역별 분리 및 재교정 |

표의 합격·기각 방식은 본 연구의 사전 등록안이다. 외부 검사 근거: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://github.com/INFORMSJoC/2022.0011 ; https://data.mendeley.com/datasets/5db8mtw4wg/3 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ . 비용/무릎 반례는 본 보고서 §2의 자체 유도다. 외부 입력 분포 검정은 표본 선택·익명화·측정 오차도 고려한다. 모든 분포의 차이가 곧 시뮬레이터 오류라는 식으로 해석하지 않는다.

## 8. 조사 제약과 채택하지 않은 결정

- 공개 웹에서 논문 원문/텍스트, 저자·대회·기관·저장소 페이지를 중심으로 확인했다. 일부 페이지는 캐시 미스 또는 접근 제한이 있었으며 CIRRELT-2019-36 및 CIRRELT-2012-53의 PDF 페이지 이미지 확인을 시도했으나 실패했다. 해당 수치는 접근 가능한 원문 텍스트에 의존한다.
- 자료별 명시 라이선스 및 알려진 추가 결함을 확인하지 못한 경우 not found로 적었다. 특히 공개 다운로드가 허용된다고 보이더라도 재배포/상업적 이용권을 가정하지 않았다. 여러 자료는 저자 웹페이지까지는 확인했지만 ZIP의 실제 내부 파일 목록, 바이트 및 해를 전수 검증하지 않았다.
- 실제 외부 벤치마크 파일의 다운로드·파싱·체커·솔버 실행, TAKT 코드 수정, 새 시드별 측정은 이 문헌 조사에 포함되지 않았다. 공개 외부 검증을 통과했다는 결과가 아니라 실행 가능한 검증 설계다.
- 후보 24~40대, 파일럿 15시드, Asan 홀드아웃은 기존 일반 보고서의 제안을 이어받은 선택이며 사용자 승인 결과가 아니다. 파일럿/검증 데이터의 실제 분산과 테스트 사용 이력에 따라 사전 확정해야 한다.
- 완전한 OEM 자료 및 최적 대수, 비용 단가, 판정 계약의 확정 기준은 not found. 인스턴스의 규모나 단순 도로 수치로 이를 메우지 않는다. 공개 자료의 타 산업 및 합성 설정은 조건을 고정한 축소 모형의 검증에 사용한다.
- 기존 일반 보고서의 MOPTA, Solomon, Kneedle, SimOpt 살아 있는 저장소 및 통계 수식은 교차참조와 대조군 구성에 필요한 범위만 활용했다. 이번에 추가한 핵심은 데이터 층별 독립 검증과 알려진 결함, 논문 고정 재현 패키지다.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 우리 사례에 대한 권고 | 재사용 가능한 근거 URL |
|---|---|
| 먼저 2단계 재고·운송·임대를 축소 문제로 만들어 외부 상·하한과 비교 | https://www.leandro-coelho.com/two-echelon-inventory-routing-problem-with-fleet-management/ ; https://doi.org/10.1016/j.cor.2020.104944 |
| 원장·재고·용량·거리 계산을 독립 체커로 검사하고 불능/반올림 예외를 회귀시험 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/instances/multi-product-multi-vehicle-inventory-routing-problem/ |
| 독일 실제 배차·운행으로 입력 분포만 보정하고 최적 차량 수로 직접 전이하지 않음 | https://zenodo.org/records/19052657 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://zenodo.org/records/7599687 |
| Asan 도로망의 방향별 시간·거리 검사, Spartanburg 지역 간 경과시간 스트레스 검토 | https://data.mendeley.com/datasets/5db8mtw4wg/3 ; https://www.bts.gov/freight-mobility-initiative |
| 미래 주문의 사전 유출 금지 및 동적 배차의 독립 대조군 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/INFORMSJoC/2024.0838 |
| 도크 자원 및 다일 운행 제약이 가짜 차량 편익을 만들지 않는지 검사 | https://developers.google.com/optimization/routing/cvrptw_resources ; https://doi.org/10.1016/j.tre.2025.104582 |
| 무릎점은 합성 반례로 검사하고 경제 최적은 완전 열거/짝차분으로 판정 | 본 보고서 §2 자체 정답; https://www.ecs.umass.edu/irwin/simplex.pdf ; https://github.com/INFORMSJoC/2022.0011 |
| 확률적 선택은 논문 고정 스냅샷의 재현 구조를 참고하고 신규 시드·미사용 판에서 후회 검증 | https://doi.org/10.1287/ijoc.2023.1273 ; https://github.com/INFORMSJoC/2022.0011 ; https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm |
