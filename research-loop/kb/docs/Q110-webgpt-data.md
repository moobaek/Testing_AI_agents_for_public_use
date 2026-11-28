---
id: Q110-webgpt-data
question_id: Q110
domain: logistics
source: webgpt-data
title: 트럭 시간 · 단계별 재고의 쌍대가격(유량 LP)으로 배차 점수 만들기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q110 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q110 연구 보고서 — 트럭시간·다단계 재고의 그림자가격을 검증할 수 있는 공개 재현 자원

조사일: 2026-11-29  
대상: TAKT 자동차 인바운드 물류 이산사건 시뮬레이션  
시각: 공개 데이터, 벤치마크, 재현 패키지, 오픈소스 및 경진대회  
방법: 일반 채팅의 웹 검색, 원저자·공식 배포처 확인, 작은 합성 LP 직접 실행. 전체 TAKT 시뮬레이션 실행은 포함하지 않음.

## 0. 결론과 기존 보고서 대비 추가 발견

기존 일반 조사 파일 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q110/webgpt.md 를 GitHub 플러그인으로 열어 확인했다(blob SHA a2b36b182676072a6fe273808282ab50f133132d). 기존 보고서는 LP 쌍대성, 동적 차량 배분, ATO, IRP, SciPy/HiGHS, Stockpyl, Coelho의 다품목 및 2단계 IRP 인스턴스, DIMACS IRP 등을 다룬다. 본 보고서는 이론 및 해당 자원의 소개를 반복하지 않고 새로운 독립 재현 근거를 우선한다.

**가장 중요한 추가 발견은 실제 자동차 생산망에서 나온 다단계 BOM과 운송·생산 용량을 함께 제공하는 CC BY 4.0 데이터가 있다는 것이다.** Moetz, Quetschlich & Otto의 Mendeley Data V1에는 28,049개 제품 구조, 12개 노드, 11개 arc, 초기·최대 재고, 기간별 용량, 초기 흐름 및 14일 자동차 수요가 명시되어 있다. 관련 연구는 Quetschlich, Moetz & Otto (2021), European Journal of Operational Research 290(1), 144–158이다. 기존 보고서의 일반적인 '실제 자동차 자료 not found'를 좁혀 해석해야 한다. 자동차 생산·운송·재고의 구조적 데이터는 발견했다. 하지만 실제 개별 트럭의 가용시간·도크 상태·작지별 납기·정지 장부·dual과 반사실 결과까지 결합한 원자료는 여전히 not found다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005

**두 번째 발견은 상보 부품의 말단 재고 가치에 관한 저자 공개 ATO 코드다.** Gioia, Fadda & Brandimarte (2024), International Journal of Production Research 62(14), 5108–5126은 롤링 호라이즌에서 구간별 선형 말단 가치와 여러 시나리오 트리를 비교했다. MIT 라이선스 코드가 제공되지만, 저자는 공개 버전이 연속 문제만 다루며 논문의 정수 버전과 동일하지 않다고 명시한다. 또한 현재 솔버는 Gurobi에 의존한다. 출처: https://doi.org/10.1080/00207543.2023.2283570 ; https://github.com/DanieleGioia/ATO ; https://arxiv.org/pdf/2210.00491

세 번째 발견은 ROADEF/EURO 2016 Air Liquide 경진대회의 운송·재고·운전자 제약, 독립 checker와 당시 미공개 X 인스턴스, 그리고 EURO Meets NeurIPS 2022의 온라인 정보 경계 및 시간 제한 controller다. 둘은 실제 산업 데이터 기반 문제의 실행 가능성과 온라인 테스트를 분리하는 방법을 제공한다. 출처: https://roadef.org/challenge/2016/en/instances.php ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html

| 우선순위 | 재현 자원 | 가장 직접적으로 검증할 것 | 검증하지 못하는 것 |
|---|---|---|---|
| P0 | 자동차 생산망 XLSB, Moetz et al. | 다단계 BOM·재고·수송 용량 연결 | 현장 트럭시간 가격과 작지 정시율 |
| P0 | Gioia et al. ATO + FOSVA | 부품 공동 가용성 및 말단 재고 가치 | 개별 차량과 도크·운전자 제약 |
| P0 | 이 보고서의 합성 LP와 정수 대조 | dual 부호·단위·병목 이동 및 정수화 | 현장 성능 |
| P1 | Air Liquide ROADEF/EURO 2016 | 차량·운전자·재고 실행 가능성 | 조립 BOM |
| P1 | StanfordASL/RL4AMOD | 위치·시각별 차량 공급 및 재배치, oracle 분리 | 부품·작지 |
| P1 | Willems 38개 공급망 | 다단계 그래프 변형·규모 스트레스 | 실제 원가 및 BOM 계수 |
| P1 | EURO Meets NeurIPS 2022 | 정보 공개 경계·실행시간·독립 채점 | 공장 재고·트럭 시간의 한계비용 |
| P2 | Amazon Last Mile Challenge | 이동시간·서비스시간의 규모와 시간 데이터 처리 | 자동차 도크·공장간 운송의 실측 |
| P2 | Microsoft MARO | 이산사건 자원 이동·재배치 구조 | 이 연구의 LP 가격 검증 자체 |

표의 우선순위는 본 연구의 판단이다. 출처는 각 자원의 아래 상세 절 및 마지막 대응표에 기록한다. 외부 자원 각각의 검증은 서로 다른 주장에 대한 독립 시험이다. 여러 자원을 통과했다고 해서 전체 자동차 실증을 통과한 것은 아니다.

## 1. (a) 재현 가능한 의사결정의 정의 및 데이터 경계

[과제 조건] 공급사→부품공장→조립공장의 여러 계층, 공유 트럭, 모든 필수 부품이 함께 있어야 시작 가능한 배치, 30초 틱, 약 8.6일 평가창이다. 평가 장부는 정지, 작지 완료 시 지각, 임금·연료·감가 및 재고 보유비를 포함한다. 현장 모사판 이름은 실제 현장 원시 데이터 사용을 뜻하지 않는다.

[제안] 외부 자료의 정보 단위를 그대로 TAKT의 물리 단위라고 가정하지 말고 다음 세 가지 산출물을 구분한다.

- **입력 원장:** 결정 시점에 공개된 데이터, 그 시점 이후 공개될 정보의 구분, 네트워크 버전, 시간·수량·비용 단위.
- **LP 증거 원장:** 변수/행 ID, primal·dual 해, 목적값, RHS, slack, 허용오차, 솔버 버전 및 해당 행을 변경한 재최적화 결과.
- **실행 증거 원장:** 실제 실행 가능한 행동, 운송·생산·소비 이벤트, 정지·지각·직접비, 실행 시간 및 공통 외생 사건 키.

이 분리는 ATO 논문의 out-of-sample 실험과 NeurIPS 경진대회의 controller/solver 격리, ROADEF checker 방식에서 차용한 TAKT 검증 설계다. 출처: https://doi.org/10.1080/00207543.2023.2283570 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://roadef.org/challenge/2016/en/instances.php

| 필요 필드 | 단위 | 공개 자원으로 채울 수 있는 범위 | 주의점 |
|---|---|---|---|
| 공급사·공장·운송 arc | ID, 방향 | 자동차 데이터, Willems | Willems의 stage는 공장 하나와 동일하지 않음 |
| BOM 소비·생산 계수 | 부품 개/제품 개 또는 배치 | 자동차 데이터, ATO Gozinto 행렬 | 단위와 수율·반제품 중복 표현 검사 |
| 초기 가용 재고·최대 재고 | SKU별 개 또는 명시된 원단위 | 자동차 데이터 | 운송 중·예약 수량과 실물 분리 |
| 기간별 운송·생산 용량 | 원단위/기간 | 자동차 데이터 | 물량 용량을 truck-hour로 임의 환산 금지 |
| 차량별 위치·도착·가용 시간 | 노드, 시각, h | Air Liquide, AMoD | 두 자원 모두 자동차 부품 수송 자체는 아님 |
| 작업별 공개 시각과 납기 | tick, timestamp | NeurIPS 동적 요청의 공개 경계 참고 | 주문 운송 시간창과 제조 작지 납기는 다른 개념 |
| 정지 비용 및 지각 비용 | CU/tick, CU/(개·tick) | 과제의 장부 | 독립 실측 단가 not found |
| 정답 dual 및 해당 상태의 실행 반사실 비용 | CU/h, CU/part | 자체 생성·실행 필요 | 통합 외부 데이터 not found |

근거(필드 출처): https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf ; https://github.com/DanieleGioia/ATO ; https://roadef.org/challenge/2016/en/sujet.php ; https://github.com/StanfordASL/RL4AMOD ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart

정의는 최소한 다음처럼 저장한다. 결정 시점 t의 가용 정보 집합을 $\mathcal F_t$라고 한다. 예측 $\widehat D_{t+\ell|t}$는 $\mathcal F_t$만을 함수의 입력으로 삼으며, 실현 $D_{t+\ell}$는 미래에 공개되기 전에는 사용할 수 없다. 데이터 파일에 14일 수요가 모두 있다고 해도 rolling solver가 전부 알아서는 안 된다. 이미 계약상 확정되어 운영자에게 공개된 미래 발주만 예외로 별도 표시한다. 이는 NeurIPS controller가 reset/step을 통해 노출한 정보만 사용하도록 요구하는 방식에서 착안한 것이다. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart

## 2. (d) 자원 상세 조사 — 실제 다단계 자동차 및 조립 데이터

### D1. 자동차 생산 네트워크: Moetz–Quetschlich–Otto, 최우선

**서지 및 취득:** André Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data, V1, 2020-05-09. DOI 10.17632/pr3sdy5vp3.1. https://data.mendeley.com/datasets/pr3sdy5vp3/1 에서 Download All 또는 파일 다운로드. 파일명 2020_dataset_OfAutomotiveProductionNetwork.xlsb, 배포처 표시 크기 1.01 MB. 데이터 CC BY 4.0. 귀속 및 변경 사항을 표기해야 한다(라이선스 원문 https://creativecommons.org/licenses/by/4.0/).

관련 논문: Mathias Quetschlich, André Moetz, Boris Otto (2021), “Optimisation model for multi-item multi-echelon supply chains with nested multi-level products”, European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005 ; https://www.sciencedirect.com/science/article/pii/S0377221720306950

| 배포처가 명시한 범위 | 재현용 변환 |
|---|---|
| OEM 1, 1차 공급사 4, 2차 공급사 2; 전체 12 노드 | 기업 수와 물리/논리 노드 수를 구분 |
| 제품 구조 28,049개 | 원본 제품 ID 유지, BOM 경로·깊이 분석 |
| arc 11개 | 원본 이동 리드타임과 방향, 기간별 용량을 보존 |
| 각 노드의 초기·최대 재고 및 할당 제품 | SKU×노드 상태와 상한을 구축 |
| arc별 초기 흐름과 기간별 수송·생산 용량 | 확정 pipeline 및 용량 행의 입력 |
| BOM, 14일 자동차 수요 | 조립 동시 필요조건과 다기간 평가 입력 |

출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 . 논문 설명에 따르면 생산·재고·운송을 전술 수준에서 통합하고 운송 장비까지 네트워크의 이동 대상으로 표현한다. 수렴형·발산형·혼합형 제품 구조에 적용하는 모델이며 실제 자동차 생산망 적용 사례를 제시한다. 출처: https://doi.org/10.1016/j.ejor.2020.08.005

[확립된 배포 사실] 데이터의 종류와 크기, CC 라이선스. [미확인] XLSB 내부 시트·열·셀을 이번 조사에서 바이너리로 내려받아 검사하지 않았다. 출판사 본문 재열람은 403이었다. 공개 초록 및 저자 데이터 설명을 근거로 하며 논문 모델 전체나 원본 해를 재현했다고 주장하지 않는다. 최적 솔루션 파일, raw dual, 차량별 시간 예산, 도크 대기 실현값, 비용계수의 세부 정의, 작지 릴리스·납기·완료 기록, 해당 공장의 실제 이름, XLSB 셀의 결측·오류 감사: not found. 알려진 배포 결함에 대한 별도 errata: not found.

**TAKT 적용 제안:** 원자료의 구조를 바꾸지 않은 14일 원형 실험과, 8.6일에 맞춘 잘린 변형을 별도 인스턴스로 만든다. 잘린 판은 이전 재고/이미 진행 중인 흐름과 이후 예정 수요의 공개 조건을 명시한다. 28,049개 제품 구조 전량을 곧바로 30초 시간격자로 전개하기 전에 한 완제품의 조상 BOM 폐쇄 집합부터 시작한다. 잘라낸 외부 수요·자원 경쟁을 잃지 않도록 원래 사용처가 제거될 경우 외생 예약 또는 full-instance 비교를 기록한다. 노드·arc·BOM 변환 전후 다음 불변량을 검증한다.

$$
\forall i,k,t:\quad I_{ik,t+1}-I_{ik,t}
=A_{ik,t}+P_{ik,t}-D_{ik,t}-S_{ik,t}.
$$

$I$는 가용 재고 [개], $A$는 도착 수량, $P$는 생산 완료 수량, $D$는 현지 소비, $S$는 출발 수량 [각 구간 개수]이다. 생산 recipe별 입력은 $D_{ik,t}=\sum_r a_{kr}z_{ir,t}$로 계산하며 $a_{kr}$는 배치당 소비량, $z$는 배치량이다. 단위가 개가 아니라 중량·포장 수량인 원자료는 변환 계수를 명시한다. 이는 본 연구의 수지 검사 제안이다(입력 구조 근거 https://data.mendeley.com/datasets/pr3sdy5vp3/1).

이 자료를 통과하면 '실제 사례에서 유래한 다단계 구조를 읽어 보존하고 가격을 계산할 수 있음'이라는 주장을 강화한다. '실제 공장의 트럭 한 시간의 기회비용을 측정했다'는 주장은 여전히 불가하다. 원본 arc 용량을 $Q$ [개/기간]로 완화한 dual과 $B$ [truck-hour/기간]로 완화한 dual은 다르다.

### D2. ATO 롤링 호라이즌 및 FOSVA: 저자 공개 재현 패키지

**서지:** Daniele Giovanni Gioia, Edoardo Fadda, Paolo Brandimarte (2024), “Rolling horizon policies for multi-stage stochastic assemble-to-order problems”, International Journal of Production Research 62(14), 5108–5126, 온라인 2023-11-21. https://doi.org/10.1080/00207543.2023.2283570 ; 저자 원고 https://arxiv.org/pdf/2210.00491

**취득 및 권리:** https://github.com/DanieleGioia/ATO 에서 git clone 또는 Download ZIP. 저장소 MIT 라이선스 https://github.com/DanieleGioia/ATO/blob/main/LICENSE . 논문은 이 코드의 공개를 재현성 수단으로 명시한다. 데이터는 저자 생성기 기반이며 별도 실제 공장 자료가 아니다. Git commit 및 requirements를 고정할 것. Gurobi 솔버에 대한 별도 라이선스/실행권 필요(https://www.gurobi.com/). 전체 인스턴스 파일 수, ZIP 바이트 수, 제3자 검증 결과: not found.

저자 README에 공개된 구성은 다음과 같다. 출처: https://github.com/DanieleGioia/ATO

| 경로·구성 | 시험 목적 |
|---|---|
| instances/InstanceRandom.py 및 InstanceRead.py, etc/instance_Params.json | BOM 생성과 실제 입력 연결의 분리 |
| sampler, scenarioReducer, scenarioTree | 상관·계절성·혼합 수요와 비선견성 비교 |
| FOSVA/ | 부품별 구간 선형 말단 재고 가치 |
| agents/twoStageAgent.py, multiStageAgent.py | 정책 분리 |
| main_multistage.py | 롤링 호라이즌 진입점 |
| main_risk_measures.py | 별도 위험 척도 예시 |
| solver/solverGurobi | 모형 생성 및 솔버 종속성 |
| envs/simplePlant.py 및 results/ | 공장 환경 및 비교 산출물 |

알려진 제한: README는 공개 코드의 모든 문제가 연속이라고 명시하고, 논문에는 계산시간이 더 긴 정수 버전도 존재한다고 설명한다. 따라서 repo 출력과 논문의 정수 실험 수치가 그대로 일치할 것으로 간주하면 안 된다. 설치·실행 및 소스 전 파일의 감사는 하지 못했다. FOSVA 하위 소스 직접 웹 열람 시 cache miss가 있었다. 논문의 공개 원고 식과 README로만 구성 확인했다. 개별 버그·수정 PR의 체계적인 현황: not found.

[논문 수치/실험 설계] 저자 원고 §4 Table 1 및 Eq. 24에는 완제품 35개, 부품 60개, 설비 5개, 제품군 5개 및 군 밖 제품 5개가 기재되어 있다. 용량 tightness $\gamma$는 1.0, 1.1, 1.2, 1.3이다. 설비 m의 생산 용량은

$$
L_m=\gamma\sum_i T_{im}\sum_j G_{ij}\bar d_j
$$

로 설정한다. $T_{im}$은 부품 i 단위당 설비 m의 소요 시간, $G_{ij}$는 완제품 j 한 단위당 부품 i 소요량, $\bar d_j$는 기간당 평균 수요, $L_m$은 기간당 설비 가용시간이다. 저자는 평균 수요를 5,000개 수요 시나리오로 추정한다. 이는 설비 용량의 상대적인 시험축이지 실제 트럭 용량 범위가 아니다. 출처: https://arxiv.org/pdf/2210.00491 (Table 1, Eq. 24).

[직접 관련 방법] 논문의 FOSVA(First Order Stock Value Approximation)는 단순히 한 최적해의 dual을 복사하지 않는다. 현재 재고 벡터 $\widehat I$ 주변에서 2단계 이익 최대화 모형 $W(I)$를 좌우 교란한다(저자 원고 Eq. 18).

$$
g_i^+(\widehat I)=\frac{W(\widehat I+\epsilon e_i)-W(\widehat I)}{\epsilon},\qquad
g_i^-(\widehat I)=\frac{W(\widehat I)-W(\widehat I-\epsilon e_i)}{\epsilon}.
$$

$W$는 미래 기대 이익 [통화], $e_i$는 부품 i 단위벡터, $\epsilon$은 재고 변화량 [개], $g_i^\pm$은 이익 증가 [통화/개]. 비용 최소화 $V=-W$로 바꾸면 절감 가격은 $[V(I)-V(I+\epsilon e_i)]/\epsilon$이다. 좌우 기울기를 평활화하고 비증가 기울기 제약을 맞춰 오목한 재고가치를 구성한다. 구간별 길이 $u_{i,k}-u_{i,k-1}$에 대해 $0\le m_{ik}\le u_{i,k}-u_{i,k-1}$, $\sum_k m_{ik}=I_i$를 두고, 이익 최대화 모델에서는 $\widehat W(I)=\sum_{i,k}g_{ik}m_{ik}$ 형태로 넣을 수 있다. 위 마지막 식은 오목한 separable 말단 이익 가치의 구현 표기이며 원문의 목적식 부호와 혼동하지 않는다. 학습 계산량은 저자 원고에 3×K×I개의 2단계 문제 풀이로 서술된다. 출처: https://arxiv.org/pdf/2210.00491 (Eq. 17–22, Algorithm 1).

**이 연구의 장점은 공개 코드로 '말단가치 없는 롤링'과 '말단가치 있는 롤링'을 대조할 수 있다는 것이다.** 실제 TAKT에는 FOSVA를 먼저 구현할 필요는 없다. 오히려 부품별로 separable한 값만 학습하면 A와 B가 동시에 부족한 상태에서 공동 가치가 소실될 수 있다. 다음 교차 차분을 추가하여 별도 시험한다.

$$
J_{AB}(I)=W(I+\epsilon_A e_A+\epsilon_B e_B)
-W(I+\epsilon_Ae_A)-W(I+\epsilon_Be_B)+W(I).
$$

$J_{AB}$ [CU]는 두 부품을 함께 늘릴 때의 추가 상호작용이다. $J_{AB}>0$이면 이 교란 범위에서 공동 가치가 독립 증가의 합보다 크다. 값이 0이라고 모든 상태의 separability가 증명되는 것은 아니다. 이 식은 저자 FOSVA의 단일부품 교란을 TAKT에서 공동부품 교란으로 확장한 제안이다. 출처: https://arxiv.org/pdf/2210.00491

### D3. 실제 공급망 38개: Willems 자료 — 구조 일반화에 유용, 가격 보정에는 부적합

**서지:** Sean P. Willems (2008; 온라인 2007-12-11), “Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization”, Manufacturing & Service Operations Management 10(1), 19–23. https://doi.org/10.1287/msom.1070.0176 . 저자 온라인 부록: https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf

**취득·권리·크기:** 저널 페이지의 Supplemental Material에서 Excel/Access/XML 데이터 원본을 찾는다. 이번에는 부록과 저널 페이지를 확인했으며 원본 파일 바이너리 다운로드 및 크기 검증은 하지 않았다. 저자 부록은 출처를 인용하는 조건으로 연구자에게 자료를 공개한다고 설명한다. 명시적 CC/MIT 등의 표준 라이선스 및 상업적 재배포권: not found. 따라서 TAKT 공개 배포물에는 원본을 묶지 말고 출처와 추출 절차만 기록한다. 공급망 38개, Table 3의 마지막 chain은 2,025 stage와 16,225 routings를 보고한다. 이 수는 물리 트럭 대수가 아니다.

**알려진 데이터 변형:** 저자 부록 Table 4 이후 설명은 arc multiplier를 전부 1로 바꾸고 수요 평균·표준편차를 조정했으며 비용·시간·수요 필드를 단계별로 ±20% 무작위 교란했다고 밝힌다. 원자료의 민감한 운영값을 보호하는 조치다. 이 자료의 '실제 공급망'이라는 표현은 구조의 근거를 의미하며 원 단가 및 실제 BOM 투입 계수를 제공한다는 뜻이 아니다. 시간은 영업일 기반, 연간 260영업일. 그림 배치 좌표는 픽셀이지 지리 좌표나 km가 아니다. 출처: 위 저자 부록(§2, Tables 3–4).

[제안] D3의 공급망 구조를 무작위로 선택하여 수렴·분기·공용 상류를 갖는 stress graph를 구성한다. D1의 실제 제품 단위 BOM을 별도 붙이거나, 그럴 수 없다면 synthetic BOM임을 명시한다. D3을 이용해 stage별 가치가 서로 다르게 전달되는지, stage를 재배열해도 같은 결과가 나오는지, 공유 자원을 끊었을 때 가격 전파가 사라지는지 검증한다. 20% 변형된 수치로 실제 현장 단가를 보정하지 않는다. D3는 그래프 모델 구조 시험에 한정한다.

## 3. (d) 차량시간과 실시간 의사결정의 독립 벤치마크

### D4. ROADEF/EURO 2016 — Air Liquide Inventory Routing

주최: ROADEF, EURO, Air Liquide; 규칙 문서 작성자 Eric Bourreau, Vincent Jost, Safia Kedad-Sidhoum, David Savourey (2015), 2016 경진대회. 공식 인스턴스 https://roadef.org/challenge/2016/en/instances.php , 문제 정의 https://roadef.org/challenge/2016/en/sujet.php , 버전 2.2 명세 https://roadef.org/challenge/2016/files/IRP_AL_Model%20Description%20for%20EURO-ROADEF%20Challenge%20Version%202.2.pdf , 규칙 https://roadef.org/challenge/2016/files/Challenge_ROADEF_EURO_AL_2016_rules_120715.pdf .

**취득:** 공식 페이지에서 set A(v2.1), B(v2.5), 당시 hidden X, checker(v2.2)를 내려받는다. V1.1 자료와 checker도 별도로 제공된다. 공식 결과에는 qualification A의 11개 인스턴스, final B+X의 20개 인스턴스 결과가 있다. 버전별 동일 ID의 변화나 파일 수·ZIP 크기를 직접 점검한 것은 아니다. 데이터 및 checker의 명시적 OSI/CC 재배포 라이선스: not found. 규칙 §4는 참가자 프로그램의 지적재산권이 참가자에게 있고 작성팀 동의 없이는 프로그램 사용 불가하다고 규정한다. 대회 사이트에서 다운로드 가능하다는 이유로 우승팀 소프트웨어를 자유 이용하면 안 된다. 출처: https://roadef.org/challenge/2016/en/QualifResult.php ; https://roadef.org/challenge/2016/en/finalResults.php ; 위 규칙 PDF.

[배포 명세] V2 명세는 단일 벌크 가스 제품, 복수 공급원, 고객 시간창, 운전자·트레일러, 최소 배달량, 숙박을 포함하는 근무 계획을 설명한다. 범위는 1–8 trailers/drivers, 50–300 고객, 1주–1개월이다(명세의 전형적 범위이며 각 파일의 관측 min/max는 아님). V1은 더 제한적이다. 이는 8.6일 운송 기간과 규모 일부가 가깝지만 자동차의 모든 조립 부품이 동시에 필요하다는 문제와는 다르다. 출처: 위 V2.2 명세 §2–3.

목적함수는 단순 운송비 합이 아닌 logistic ratio이다(명세 §4.3.1).

$$
LR=\frac{\sum_{s\in SHIFTS}Cost(s)}{Q_{\mathrm{delivered}}}.
$$

$Cost(s)$는 shift s의 시간·거리 및 해당 비용 [통화], $Q_{\mathrm{delivered}}$는 전체 배달량 [kg], $LR$는 [통화/kg]이다. 명세 앞쪽의 단위 표기와 §4.3.1의 분모 설명이 혼동될 수 있으므로 실제 식과 kg 수량 정의를 기준으로 한다. 동일한 numerator의 비용 절감과 ratio 개선을 섞지 않는다. $Q>0$이 필요하다. Ratio의 변화는

$$
\frac{d(C/Q)}{dB}=\frac{Q(dC/dB)-C(dQ/dB)}{Q^2}
$$

이다. $B$를 시간 예산 [h]이라 할 때 단위는 통화/(kg·h)이며, TAKT의 총비용 dual [CU/h]과 직접 비교할 수 없다. 이는 공식 ratio 식에서 직접 미분한 것이다. 출처: 위 명세 §4.3.1.

**공식 결과:** B+X의 20개 표에 기재된 최고 해의 ratio는 0.010024–0.034971(원문 최솟값·최댓값, 30분 제한)이다. 최고 팀 S17은 Ahmed Kheiri이다. 이는 차량시간 한계가치도, TAKT의 CU/시간도, 수학적 최적성 인증도 아니다. A 결과에서는 30분보다 오래 허용한 sprint에서 더 좋은 값을 얻은 인스턴스도 별표로 표시한다. 출처: https://roadef.org/challenge/2016/en/finalResults.php ; https://roadef.org/challenge/2016/en/QualifResult.php

[제안] 첫 단계에서는 원 목적 및 checker로 동일 실행가능성 규칙을 검증한다. 그다음 원본 인스턴스 복사본에서 운전자·트레일러의 합법 가용시간을 교란하여 reference 비용차를 구한다. original ratio 문제와 fixed-Q 또는 총비용 최소화의 개조 문제는 다른 문제 ID를 부여한다. 원 checker로 검증되지 않은 새 제약·장부를 공식 순위표에 비교하지 않는다. 파일 자체의 오류 목록·최신 실행 환경 호환성·checker의 모든 edge case는 not found. 알려진 버전 차이는 명시적이며 현재는 X도 공개되었으므로 X는 과거 hidden set이지 오늘날 진정한 미공개 시험은 아니다.

### D5. RL4AMOD — 차량의 위치·시간 가치와 oracle 통제를 위한 공개 연구 환경

**서지:** Gioele Zardini, Daniele Gammelli, Luigi Tresca, Carolin Schmidt, James Harrison, Filipe Rodrigues, Maximilian Schiffer, Marco Pavone 등(튜토리얼 주최진), IEEE ITSC 2024, “Data-driven Methods for Network-level Coordination of Autonomous Mobility-on-Demand Systems Across Scales”. https://rl4amod-itsc24.github.io/ . 이는 해당 튜토리얼 및 연구 코드이며 독립적으로 심사된 새 자동차 논문으로 간주하지 않는다.

**취득·라이선스:** https://github.com/StanfordASL/RL4AMOD 에서 clone, README에 MIT 명시. 매크로 환경 및 SUMO 기반 환경, 설정, 데이터 경로, 평가 코드, CPLEX 모형이 존재한다. 세부 원천 교통 데이터와 외부 지도/시나리오의 재배포권은 각자 확인한다. 전체 시나리오 원시 레코드 개수·배포 크기·raw dual 정답 파일: not found. 독립 재실행은 하지 않았다.

문서상 기본값 예시: 매크로 시간격자 3분, 예측 horizon 6(문서상 변수 값이며 물리 시간 환산은 실제 설정 확인), 에피소드 20 step; SUMO 환경 에피소드 2시간, 매칭 1분, 재배치 3분, SUMO step 1초, 공간 구역 8, 구역당 초기 택시 90. 이들은 기본 설정이지 실제 물류 보정치가 아니다. CPLEX 설치 경로를 받으며 matching, rebalancing, MPC 모형이 별도 구성된다. 출처: https://github.com/StanfordASL/RL4AMOD

재현 진입점은 저자 README의 다음 세 비교다.

~~~sh
python testing.py simulator.name=macro model.name=equal_distribution simulator.city=nyc_brooklyn
python testing.py simulator=sumo simulator.time_horizon=120 model.oracle=True model=mpc
python testing.py simulator=sumo simulator.time_horizon=10 model.oracle=False model=mpc
~~~

첫 줄은 매크로 균등 분배, 뒤 둘은 서로 다른 horizon을 예시로 사용한 MPC 설정이다. 이를 바로 동일 조건 성능 비교로 삼으면 안 된다. TAKT의 ablation에서는 horizon을 동일하게 두고 미래 관측 여부만 바꾸거나, horizon 변경을 별도 팔로 처리한다. 상용 CPLEX 실행권과 SUMO 의존성 및 데이터 다운로드를 확인해야 한다. 출처: https://github.com/StanfordASL/RL4AMOD

[제안] 재사용 차량의 도착지와 가용시각을 상태로 표현하는 시공간 차량 흐름을 독립 시험한다. 예를 들어 임의의 노드 $n=(i,\tau,\mathrm{state})$에서 차량 공급 $b_n^V$를 1대 늘려 얻는 값과 별도 운전 가능시간 상한 $B$를 1시간 늘린 값을 분리한다. 여객 운송용 모형에서 직접 부품 가치 또는 운전자 법규를 전이하지 않는다. 알고리즘별 raw dual 노출 여부는 not found이며, 가격 추출이 필요하면 CPLEX 모형의 연속 완화에 명시적으로 추가해야 한다. 승객 수요를 공장 작지로 단순 치환해 성능을 주장하지 않는다.

### D6. EURO Meets NeurIPS 2022 Vehicle Routing Competition — 온라인 벤치마크 프로토콜

**서지:** Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220, 35–49. https://proceedings.mlr.press/v220/kool23a.html ; https://euro-neurips-vrp-2022.challenges.ortec.com/

**취득·권리:** https://github.com/ortec/euro-neurips-vrp-2022-quickstart 에서 코드, instances, baselines, controller.py, environment.py, tools.py, papers, results를 얻는다. 코드는 MIT, 인스턴스는 CC BY-NC 4.0이라고 README가 명시한다. 인스턴스 비상업 제한 때문에 상업적 TAKT 배포물에 데이터 번들링하지 않는다. 코드의 의존 라이선스도 별도 확인한다. 경진대회에는 50팀 이상이 참여했고 13주 제출 기간이었다(논문). README의 실행 예시는 ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt 파일을 지정한다. 공개 전체 파일 개수와 ZIP 크기, hidden 원본의 현시점 완전 공개 여부: not found. 출처: https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart

공식 quickstart의 실행 예시:

~~~sh
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart
cd euro-neurips-vrp-2022-quickstart
# Python 3.8+, C++ compiler와 make, 가상환경을 준비한 후
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
~~~

동적 요청은 하루의 여러 epoch에서 공개되며, static은 한 epoch다. 공식 코드는 예시에서 epoch당 5초로 실행하고 환경의 reset/step이 반환한 정보 외에 접근하지 말도록 한다. 비교 기준 HGS-VRPTW 및 동적 전략을 제공한다. 저자 문서 자체가 환경이 느리다는 언급을 포함하지만 정량 latency 보증은 없다. 현재 실행 호환성 또는 독립 재현 결과: not found. 출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart

[TAKT 적용] 경진대회의 가장 중요한 재사용 대상은 라우팅 모델 전체가 아니라 시험 harness다. solver를 외부 프로세스처럼 취급해 허용 snapshot만 보내고, wall-clock timeout을 동일하게 적용하고, 반환 행동을 독립 checker에 전달한다. 숨겨진 미래 요청에 sentinel을 넣어 결과가 바뀌는지 시험한다. 미래 전체 수요를 읽은 oracle은 별도의 사후 상한 진단이며 경쟁 팔이 아니다. 차량별 작업시간이 제한되어도 이 대회가 검증하는 것은 VRPTW 요청 경로이지 BOM·조립 정지의 실제 가격이 아니다.

### D7. Amazon Last Mile Challenge — 이동·서비스 시간 자료의 제한적 활용

**서지:** Daniel Merchán, Jatin Arora, Julian Pachon, Karthik Konduri, Matthias Winkenbach, Steven Parks, Joseph Noszek (2022 온라인), Transportation Science, “2021 Amazon Last Mile Routing Research Challenge: Data Set”. https://doi.org/10.1287/trsc.2022.1173 ; https://www.amazon.science/publications/2021-amazon-last-mile-routing-research-challenge-data-set

**접근:** https://registry.opendata.aws/amazon-last-mile-challenges/ 에서 AWS 계정 없이 아래 명령으로 목록을 확인한다.

~~~sh
aws s3 ls --no-sign-request s3://amazon-last-mile-challenges/
~~~

AWS 레지스트리가 명시하는 권리는 CC BY-NC 4.0(https://creativecommons.org/licenses/by-nc/4.0/legalcode.txt). 원자료는 2018년 미국 5개 대도시에서 실제 운행한 9,184개 route, 학습 6,112개, 평가 3,072개이다. 익명화된 route/stop/package, 이동시간 행렬, 계획된 서비스시간, 배송 시간창 등이 제공된다. 전체 byte 크기와 배포 파일의 손상 여부는 not found. 자료 형식: https://github.com/MIT-CAVE/rc-cli/blob/main/templates/data_structures.md . 출처: AWS 레지스트리 및 논문.

논문의 학습 route 6,112개 Table 2를 참고하면 route별 P10–P90 전체 시간이 7.1–9.1h, 이동시간 2.6–4.6h, 서비스시간 3.4–5.6h, 평균 stop 수 148이다. 분위수는 route 단위의 분포이며 P10끼리 더하거나 P90끼리 더해 전체시간의 분위수를 만들지 않는다. 데이터는 고객 소포 배송이므로 이를 실제 공장 도크 시간의 분포 또는 화물 트럭 법규 기준으로 가져오면 안 된다. 출처: https://pubsonline.informs.org/doi/10.1287/trsc.2022.1173 (Table 2).

[알려진 변형/한계] 논문은 개인정보 보호를 위해 위치를 교란하고 ID를 재생성했다고 명시한다. transit time은 행렬의 추정치, service time은 planned 값이라는 필드 정의를 확인해야 한다. 이동시간 추정과 GPS 궤적의 실제 관측은 다르다. 업데이트 없음. 상업적 이용 조건 및 공장 간 장거리 트럭 이동시간으로의 전이성에 유의한다. 공급망 BOM, 생산설비 수지, 운전자의 교대 가용량, 원래 공장 정지·작지 가격: not found. [제안] 상용 운영 데이터가 부족하더라도 시간 파싱 및 이동/서비스 분리 테스트를 위한 보조 연구 자료로만 사용한다.

### D8. Microsoft MARO — 자원 이동 DES와 시뮬레이션 계측의 보조 코드

**취득:** https://github.com/microsoft/maro , https://maro.readthedocs.io/en/latest/ . Microsoft, MIT. README는 container inventory management, Citi Bike 등 자원 재배치 시나리오, 시뮬레이션 및 학습 toolkit을 제공한다고 설명한다. 관련 연구: Xihan Li, Jia Zhang, Jiang Bian, Yunhai Tong, Tie-Yan Liu (2019), “A Cooperative Multi-Agent Reinforcement Learning Framework for Resource Balancing in Complex Logistics Network”, AAMAS 2019(저장소 서지). 독립적인 논문 원문과 전체 실험 크기는 이번 조회에서 확인하지 못했다. 코드/예제와 외부 실제 데이터의 권리 범위를 분리한다.

README의 실행 예시는 CIM 환경에서 topology='toy.5p_ssddd_l0.0', durations=100으로 환경을 초기화하고 step으로 실행하며 metrics를 받는다. snapshot dump를 선택적으로 활성화할 수 있다. 이는 예제 파라미터이지 실제 항만 데이터 기간 또는 TAKT 30초 시간 단위가 아니다. ZIP 바이트 및 모든 topology 개수, LP row dual 정답, 실제 자동차 비용 장부, 검증된 고장 목록: not found. README상 PyPI 버전에는 CLI/시각화 기능이 없어 소스 설치가 필요하다. 출처: https://github.com/microsoft/maro

[제안] 차량과 컨테이너처럼 이동 후 위치가 바뀌는 재사용 자원의 상태 저장, decision event, metric의 코드 구조만 참고한다. 바로 RL로 넘어갈 필요가 없으며 MARO를 Q110 정책 성능의 증거로 채택하지 않는다.

## 4. (b) 공개 재현 근거에 맞춘 가격 정의와 독립 계산 계약

일반 이론 설명은 기존 Q110을 참조한다. 본 절은 어떤 숫자를 외부 자원으로 실제 확인할지에 한정한다.

### 4.1 서로 다른 용량의 가격을 혼합하지 않기

최소 비용의 LP를 $V(B,Q,I)$로 표기한다. $B$는 실제 이용 가능한 차량시간 [truck-h], $Q$는 수송 물량 상한 [개/기간], $I$는 특정 단계/품목에서 외생적으로 이용 가능한 재고 [개]. 개입의 의미가 정확히 동일할 때 절감 가격을 아래처럼 기록한다.

$$
\lambda_B=-\frac{\partial V}{\partial B},\qquad
\lambda_Q=-\frac{\partial V}{\partial Q},\qquad
\pi_{ik}=-\frac{\partial V}{\partial I_{ik}}.
$$

단위는 각각 CU/truck-h, 해당 물량 단위당 CU, CU/개이다. 연속 LP의 RHS 민감도와 원래 행의 정의에 근거한다. 출처: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html ; 대체 모델링 인터페이스 Pyomo의 dual suffix https://pyomo.readthedocs.io/en/6.8.0/pyomo_modeling_components/Suffixes.html .

D1은 주로 $Q,I$를 제공하고, D4는 보다 직접적인 차량·운전자 가용량을 제공하며, D5는 차량 상태별 공급을 테스트한다. $Q=\alpha B$라는 선형 근사가 독립 측정으로 유효하다면 $\lambda_B=\alpha\lambda_Q$라는 연쇄법칙을 적용할 수 있다. $\alpha$의 단위는 개/truck-h이며 이는 해당 시간·용량·차종·경로에서 일정하다는 가정이다. 실제 $\alpha$를 D1에서 찾지 못했으므로 변환계수 not found. 하나의 투어에 여러 SKU가 함께 실리고 왕복·대기가 있으면 단일 $\alpha$를 강제하지 않는다.

[제안] 30초 tick에서 B를 tick 단위로 구현하면 120 tick=1h로, 동일 행의 $\lambda_{\rm h}=120\lambda_{\rm tick}$이다. 행을 $s$배한 경우 RHS 자체를 새 단위로 측정하는지 확인한다. 솔버 dual에 단위 변환 없이 회계 비용을 합산하지 않는다. 실제 장부는 원래 정지·지각·직접 비용이며 가격은 정책 계산용 계측이다.

### 4.2 독립 도구와 수치 검증

기존 보고서의 SciPy/HiGHS를 신규 자료인 D1과 연결하되 기존 예제와 다른 최소 모델을 만들었다. Pyomo는 다중 인덱스 모델의 대안으로 공식 문서에 dual suffix import가 설명되어 있으며, 솔버가 dual을 제공하는 경우에만 읽을 수 있다. 값이 없으면 0으로 치환하지 말고 missing으로 남긴다. https://pyomo.readthedocs.io/en/6.8.0/pyomo_modeling_components/Suffixes.html ; https://github.com/Pyomo/pyomo . Pyomo 및 사용하는 별도 솔버의 버전별 라이선스를 고정 시 확인한다. 이번 검증에는 Pyomo를 실행하지 않았다.

[검증 제안] 각 외부 데이터 변환 후 동일 LP를 두 방식으로 풀고 다음을 비교한다.

$$
e_p=\max_j\max(0,(Ax-b)_j),\qquad
e_{\rm gap}=|c^\top x-V_{\rm dual}|.
$$

위 $e_p$는 $Ax\le b$로 표현한 행의 위반량이고 행마다 단위가 다르므로 단일 max 외에 행별 잔차와 scale-normalized 잔차도 저장한다. 등식은 절대잔차, 변수 bound는 별도 검사한다. $V_{\rm dual}$에는 등식·부등식·변수 bounds의 기여를 모두 포함해야 한다. 원본과 다른 row scaling, presolve, solver tolerances, 동일해의 여러 dual 분배가 있다는 점을 기록한다. 최적화 구현의 일치 검증이지 실제 생산 모형의 정확도 검증은 아니다.

### 4.3 이번 조사에서 직접 실행한 독립 합성 LP: 병목이 트럭에서 상류로 이동할 때

아래 수치는 외부 실측이 아니라 검증 목적으로 설계한 합성값이다. 공급 노드 S에 A와 B가 있고 조립 노드 P로 한 구간 뒤 도착한다. P의 완제품 z 한 개는 A, B 각 한 개가 필요하며, 최대 수요는 3개. 출발량 $x_A,x_B$의 단위는 개, 가용 트럭시간 $H$는 truck-h, 공급 상한 $s_A,s_B$ 및 P의 초기 재고 $i_A,i_B$는 개. A 운송의 직접비 2 CU/개 및 시간 1h/개, B는 3 CU/개 및 2h/개, 미생산 손실 30 CU/개를 설정한다. 단순화된 1기간 배송 이후 조립이며 실제 트럭 한 대의 정수 운행, 정지/지각 장부와 동일하지 않다.

$$
V=\min_{x_A,x_B,z\ge0} 2x_A+3x_B+30(3-z)
$$
$$
x_A\le s_A,\quad x_B\le s_B,\quad x_A+2x_B\le H,
$$
$$
z-x_A\le i_A,\quad z-x_B\le i_B,\quad z\le3.
$$

아래 코드는 본 조사 중 SciPy 1.17.0의 linprog(method='highs')로 실행했다. 모든 수치는 합성 입력에서 나온 계산이며 실제 공장 가격을 뜻하지 않는다. 인터페이스 근거: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html .

~~~python
import scipy
import numpy as np
from scipy.optimize import linprog

M = [[1,0,0],[0,1,0],[1,2,0],[-1,0,1],[0,-1,1],[0,0,1]]
c = [2,3,-30]

def run(b):
    r = linprog(c, A_ub=M, b_ub=b, bounds=(0,None), method="highs")
    assert r.success
    return r.fun+90, r.x, -r.ineqlin.marginals

# b = [s_A,s_B,H,i_A,i_B,demand]
a = [4,4,3,1,0,3]
b = [.5,4,8,1,0,3]
for rhs in (a,b,[4,4,3.5,1,0,3],
            [4,4,3,1.1,0,3],[4,4,3,1,.1,3]):
    print(rhs, run(rhs))
# 아래 assert는 기대 결과 확인에 사용할 재현 규칙
va, xa, pa = run(a)
vb, xb, pb = run(b)
assert np.allclose(pa,[0,0,25/3,31/3,59/3,0])
assert np.allclose(pb,[25,0,0,27,3,0])
assert np.isclose((va-run([4,4,3.5,1,0,3])[0])/.5,pa[2])
assert np.isclose((va-run([4,4,3,1.1,0,3])[0])/.1,pa[3])
assert np.isclose((va-run([4,4,3,1,.1,3])[0])/.1,pa[4])
~~~

실제 실행의 출력값(반올림, 위의 다섯 solve를 실행했으며 아래 assert는 출력값에 맞춘 재현 계약):

| 입력 | V (CU) | z (개) | 상류 A 가격 CU/개 | 차량시간 CU/h | 조립 A 가격 CU/개 | 조립 B 가격 CU/개 |
|---|---:|---:|---:|---:|---:|---:|
| sA=4, sB=4, H=3, iA=1, iB=0 | 54.666667 | 1.333333 | 0 | 8.333333 | 10.333333 | 19.666667 |
| sA=0.5, sB=4, H=8, iA=1, iB=0 | 50.500000 | 1.500000 | 25 | 0 | 27 | 3 |
| 첫 행에서 H+0.5 | 50.500000 | 1.500000 | 0 | 8.333333 | 10.333333 | 19.666667 |
| 첫 행에서 iA+0.1 | 53.633333 | 1.366667 | 0 | 8.333333 | 10.333333 | 19.666667 |
| 첫 행에서 iB+0.1 | 52.700000 | 1.400000 | 0 | 8.333333 | 10.333333 | 19.666667 |

위 숫자는 실행 로그 및 수식에 따른 독립 합성 실험. 예를 들어 첫 행의 차량시간 유한차분은 $(54.666667-50.5)/0.5=8.333334$ CU/h로 반올림 오차 내에서 가격과 일치한다. 상류 A 제약이 binding인 두 번째 행에서는 차량시간 여유 4.5h이고 가격은 0인 반면 상류 A 가격은 25 CU/개이다. 상류와 하류의 같은 A라도 다른 값이 나온다. 이 결과는 전역 한 시간 단일 가격을 사용하면 놓칠 수 있는 상태 변화의 구체적인 검증 예다.

정수 대조: 첫 행에서 $z,x_A,x_B$를 정수로 제한하면 $z=1,x_A=0,x_B=1$이 최적이고 $V_{\rm int}=63$ CU이다. $z=2$라면 최소 A 1개·B 2개 운송으로 5h가 필요해 H=3에서 불가능하다. H=3.5에서도 정수 최적값은 63이며 연속 LP의 한계값 8.333 CU/h는 실제 정수 개선값 0과 다르다. H=5에서는 $z=2$가 가능하고 비용 38 CU이다. 이는 완전 열거에 의한 합성 계산이며 MILP 솔버 실행 결과는 아니다. 실제 트럭시간 정책은 차량과 배치의 정수 제약을 추가해 이 차이를 재현해야 한다. 일반 MIP dual의 한계: https://support.gurobi.com/hc/en-us/articles/360034305272-How-do-I-retrieve-the-dual-Pi-values-for-a-MIP-problem

이 테스트의 의도는 기존 Q110의 단순 A/B 동시 부족 단위시험에 상류와 하류의 서로 다른 재고가격, 용량 병목 전환, 정수 불연속을 추가하는 것이다. 외부 D1 데이터로 확대할 때도 동일한 행 이름과 단위를 유지한다.

## 5. (c) 보고된 수치 및 전이 조건

| 출처·보고량 | 확인한 수치 | 분모·조건 | 적용 가능 범위 |
|---|---|---|---|
| Moetz et al. 데이터 V1 | 28,049 제품 구조, 12노드, 11arc, 14일 | 1개 공개 데이터 세트 | 다단계·BOM·시간축 규모. 가격 범위 아님. https://data.mendeley.com/datasets/pr3sdy5vp3/1 |
| Gioia et al. (2024) 저자 원고 Table 1 | 35 완제품, 60 부품, 5 설비, $\gamma$ 1.0–1.3 | 생성형 ATO; 평균 수요 대비 설비 용량 | 용량 스트레스의 상대 축. 실제 트럭시간 배율의 근거 아님. https://arxiv.org/pdf/2210.00491 |
| 같은 논문 Table 5 | FOSVA 42.9–51.0%, TS 16.5–18.0%, MP_3 41.2–52.5% | 3/5/10년 관측 및 4개 $\gamma$ 조합, 각 24개월 out-of-sample 10회; perfect-information 이익을 분모로 한 저자 평균 비율의 표 최소–최대 | FOSVA가 두 단계 TS보다 나은 해당 사례, 더 긴 MP가 일부 설정에서 더 나음. TAKT 비용 절감률 아님. https://arxiv.org/pdf/2210.00491 |
| 같은 논문 §5.1 | 대체로 풀이 시간 1분 이하라고 설명 | 작게 구성한 시나리오 트리; 상세 시간표 미보고 | 실시간 TAKT의 p95나 허용시간 근거로 사용 불가. https://arxiv.org/pdf/2210.00491 |
| Willems (2008) 부록 | 38 공급망, 비용·시간·수요 ±20% 변형, 연 260영업일 | 기업 비밀 보호용 의도적 변형 | 구조 다양성 테스트. 실제 가격 보정 불가. https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf |
| ROADEF final 2016 | ratio 0.010024–0.034971 | B+X 20개 결과표의 30분 최고 해 범위; 배달량 분모 | 결과 checker와 비교. truck-hour 단가 아님. https://roadef.org/challenge/2016/en/finalResults.php |
| Amazon Table 2 | 전체 route 시간 P10–P90 7.1–9.1h, 이동 2.6–4.6h, 서비스 3.4–5.6h | 학습 6,112 route | 시간 데이터 처리 stress; 공장 도크 보정 아님. https://doi.org/10.1287/trsc.2022.1173 |
| 본 조사 합성 LP | 차량시간 0 또는 8.3333 CU/h, 상류 A 0 또는 25 CU/개 | 명시한 두 합성 상태, 같은 목적식·단위 | LP row 부호·단위 및 병목 이동 시험에만 사용. §4.3 코드 |

논문 성능의 다른 중요한 조건: Gioia 등의 Table 5에서 학습 10년, $\gamma=1.0$에서는 FOSVA 51.0%, MP_3 52.5%이다. 따라서 FOSVA가 모든 방법·조건에서 최고라는 결론은 부당하다. 저자는 공개 코드가 논문 정수 버전과 다른 연속 모델이라고 설명한다. 재현 결과는 정수/연속, 원고 버전, 입력 생성 시드를 명시해야 한다. 출처: https://arxiv.org/pdf/2210.00491 ; https://github.com/DanieleGioia/ATO

| 요청한 절대값 | 조사 결과 | 왜 별도 계측이 필요한가 |
|---|---|---|
| 실제 자동차 공장의 €/truck-h 그림자가격 범위 | not found | 차량시간의 정의·직접비·추가 용량이 다름 |
| 실제 단계별 €/part dual, 공용부품의 가격 분포 | not found | BOM과 비용만으로는 동시 가용량 및 상태별 가격을 실측할 수 없음 |
| 다단계 자동차 데이터 원본의 raw dual, 최적 primal 및 do/hold 비용쌍 | not found | 입력 구조 공개와 해의 공개는 별개 |
| TAKT 적정 계획창 길이·격자·재계획 주기·timeout | not found | 제품별 이벤트와 실행 환경의 시험 필요 |
| 외부 자원의 라이선스가 모두 상용 재배포 가능함 | 아님 | NC 및 연구 인용 조건과 미확인 라이선스가 존재 |
| 통합 실증 데이터: 30초 단위 실제 작지·BOM·트럭 위치/시간·도크·정지·지각·정답 dual | not found | 각 자료는 통합 문제의 부분만 제공 |
| 공개 대회/연구에서 TAKT 장부에 대한 정책 개선율 | not found | 별개 문제의 성능 수치를 이식할 수 없음 |

[확립] 연속 LP의 민감도 해석과 각 공개 데이터의 명시적 필드/권리. [보고] 원저자의 위 수치. [방법] 독립 checker, out-of-sample, 정보 공개 제한. [논쟁/미검증] 이 방법이 단순 고정가격보다 실제 자동차 운송 정책에 항상 우수하다는 주장, separable한 말단 가치가 상보성에 충분하다는 주장, 수송 물량 cap을 truck-hour 가치로 자동 환산하는 주장. 직접 근거 not found.

## 6. (e) 재현 및 반증 프로토콜 — 외부 벤치마크부터 우리 판까지

### 6.1 변경 불가능한 입력 manifest

[제안] 각 데이터 다운로드를 한 번 고정하고 아래 항목을 저장한다. 이는 현재 저장소에 다른 파일을 생성하라는 지시가 아니라 향후 실험 패키지 명세이다.

~~~yaml
experiment_id: Q110-data-replay-v1
source_url: https://data.mendeley.com/datasets/pr3sdy5vp3/1
source_version: "1"
source_license: CC-BY-4.0
download_sha256: not found # 실제 다운로드 후 계산
source_files: [2020_dataset_OfAutomotiveProductionNetwork.xlsb]
parser_commit: not found
source_time_unit: not found # 실제 파일에서 확인
converted_time_unit: tick-30s
quantity_unit_by_sku: not found
solver_version: pinned-at-run
board_hash: pinned-at-run
policy_hash: pinned-at-run
forecast_as_of_rule: public_at_or_before_decision
split_id: pinned-before-tuning
ledger_version: pinned-at-run
~~~

원본의 단위가 아직 확인되지 않은 항목은 not found로 둔다. 각 source file의 SHA-256, 파일 수, parser 실행 로그, 소실·중복·변환 row 수 및 처리 시간을 기록한다. 독립 checker는 정책의 내부 LP 결과를 신뢰하지 않고 실물 이벤트에서 물량·차량 상태·실행 가능성을 재구축해야 한다. 출처/설계 근거: https://roadef.org/challenge/2016/en/instances.php ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### 6.2 외부 자료 검증 사다리

| 시험 ID | 입력·기준 비교 | 고정할 내용 | 실패 시 판정 |
|---|---|---|---|
| T0 | §4.3 합성 LP와 수기 해/정수 열거 | 계수, 행 이름, solver 허용오차, 단위 | 부호·가격·물량 수지 불일치면 구현 기각 |
| T1 | D1 자동차 14일 원형 및 부분 BOM | 원본 버전, BOM 폐쇄 및 외부 수요 예약 규칙 | 무수송인데 하류 부품 증가, 도착 전 소비, BOM 동시조건 위반이면 파서·모형 기각 |
| T2 | D2 ATO TS 대 FOSVA 대 perfect information | 동일 demand traces, 연속 또는 정수 모형 명시, Gurobi 버전/대체 솔버 | 말단 가치 효과가 out-of-sample에서 사라지거나 미래정보 사용하면 해당 학습 변형 기각 |
| T3 | D4 원 checker + B/X 대조 | 원 버전 checker, 원래 ratio, 시간·시드 | 원 실행 가능성 위반이면 운송 생성기 기각 |
| T4 | D5 위치별 차량 가용량, oracle=false/true 및 고정 가격 | 같은 horizon/시드/공간, CPLEX 등 실행 버전 | 가격을 무작위 재배열해도 동일하거나 미래 데이터 누출이면 위치·시간 가치 효과 미입증 |
| T5 | D3 graph stress 및 D1 별도 BOM | 그래프 ID, 숨겨진 test split, 계수 생성 규칙 | stage 순서 변경에 따라 목적값이 비정상 변하거나 상류 공급 효과가 하류에 도달하지 않으면 모형 기각 |
| T6 | D6 controller를 참고한 외부 프로세스 시험 | 정보 공개 시점, wall-clock, 반환 검증기 | timeout·불가능 행동·미공개 데이터 참조면 채택 기각 |

출처: T1 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; T2 https://github.com/DanieleGioia/ATO ; T3 https://roadef.org/challenge/2016/en/instances.php ; T4 https://github.com/StanfordASL/RL4AMOD ; T5 https://doi.org/10.1287/msom.1070.0176 ; T6 https://github.com/ortec/euro-neurips-vrp-2022-quickstart . T0 및 추가 판정 조건은 이 보고서의 제안이다.

T1의 실제 optimal objective나 solution 파일은 확보하지 못했으므로 원본 논문 수치를 통과 기준으로 선언하지 않는다. 초기에는 서로 독립적으로 작성한 수지 계산, 작은 문제의 정수 열거, 원본 데이터의 한계값 교란으로 대조한다. T2의 논문 결과 재현은 동일 모델과 코드 버전을 확보했을 때만 별도의 판정을 내린다. 외부 벤치마크는 개발단에서 이미 공개된 데이터이므로 사전에 고정한 미사용 인스턴스/시드와 실제 내부 신규 판을 구분한다.

### 6.3 TAKT 비교팔: 가격이 정말 필요한지 확인하는 음성 대조

기존 Q110의 B0/D1/D2/do-hold 비교를 대체하지 않고 추가로 세 팔을 넣는 제안이다. 정책 비교의 직접 비용, 후보 생성, 법규 checker, 예측 API 및 시간 제한은 가능한 한 동일하게 유지한다.

| 팔 | 변경 | 질문 |
|---|---|---|
| B0 | 현재 실제로 켜진 배차 정책 그대로 | 채택의 진짜 기준 |
| F0 | 현 상태에서 훈련한 고정 평균 자원가격, 개발 이후 동결 | 위치·시간별 동적 가격이 필요한가 |
| L1 | rolling LP의 행별 실제 가격 사용 | 상태별 가격의 효과 |
| N1 | 같은 L1 가격들의 위치 라벨을 시드에 따라 섞음(단위/시점/자원 유형은 유지) | 가격 수치 분포가 아니라 올바른 위치·품목 연결이 중요한가 |
| L2 | L1 + 상보성 높은 후보 묶음 강제 LP 재평가 | 공동 결핍에 대한 한계가격 실패를 보완하는가 |
| V1 | L2 + D2 방식 말단 재고 가치 | 짧은 horizon 때문에 생긴 편향을 줄이는가 |
| O1 | 작은 상태에서 정수 열거 또는 합법 do/hold 실제 재생 | 사후 reference; 정책에 미래 실현값을 노출하지 않음 |

N1은 일부러 가격의 맵핑을 파괴하는 음성 대조군이다. 품목별 수량 단위 및 차량/재고 가격을 섞지 않으며 행동은 여전히 실행 가능해야 한다. D5와 D6의 fleet/online baseline 및 D2의 말단가치 대조에서 착안한 제안이다. 출처: https://github.com/StanfordASL/RL4AMOD ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.1080/00207543.2023.2283570

[제안] 개발판은 Leipzig/Regensburg 모사판, 외부 고정 검증은 D1의 14일 원형, 지리적 held-out은 기존 일반 조사에 맞춰 Asan 모사판 또는 아직 사용하지 않은 판으로 둔다. 기존 일반 보고서의 seed split 및 사전등록 계약이 존재한다면 그것을 우선하며 새로운 시드를 덮어쓰지 않는다. 공개 D1에 맞춘 구조·가격 계수를 Asan 결과를 보고 재조정하지 않는다. held-out의 미래를 아는 사후 재생은 참값 평가에만 사용한다. 본 조사에서 기존 실행 seed 사용 여부와 공식 판정 margin은 not found.

### 6.4 직접 민감도와 경제 판정: 단위·분모 고정

[제안] 각 스냅샷에서 합법적인 1 truck-hour 추가와 각 단계 1포장 추가 공급을 서로 다른 개입으로 실행한다. 포장이 $q$개이면 원래 가격 단위 CU/개와 비교할 때 $q$로 나눈다. 개입이 물리적으로 불가능하면 결측이 아니라 infeasible로 분리한다. 예를 들어 운전자 법규상 1시간 연장할 수 없을 때 불법 운전으로 교란하지 않는다. 비용 증가를 초래하는 추가 서비스를 사용한다면 그 증가 직접비를 포함한 순가치와 회피 손실만의 총가치를 나란히 기록한다.

$$
\lambda^{\mathrm{sim}}_B
=\frac{C^{\mathrm{sim}}(s,\omega;B)-C^{\mathrm{sim}}(s,\omega;B+\delta B)}{\delta B},
\quad \delta B>0.
$$

$s$는 동일 상태, $\omega$는 공통 외생 사건열, $C^{\rm sim}$은 동일한 평가 끝점까지의 발생 비용 [CU], $\delta B$는 합법적인 시간의 추가량 [truck-h]. 부품 추가도 동일 구조에서 분모만 실제 개수로 바꾼다. 실제 상태 저장이 정확한지 restore→동일 정책→동일 외생 사건열의 결과 일치로 먼저 확인한다.

비용과 정시율은 과제에서 정의한 동일 장부로 평가하되 종료까지 미결인 작지의 누적 지각을 보조 장부에 넣는다. 평가창을 0에서 T라고 하고 작지 o의 릴리스 $r_o$, 납기 $d_o$, 완료 $c_o$ (미결이면 $+\infty$), 수량 $q_o$, 단가 $\kappa_o$ [CU/(개·tick)]일 때, 모든 릴리스가 창 내부인 경우 누적 지각은 다음과 같다.

$$
C_{\mathrm{late,accrued}}(T)
=\sum_{o:r_o\le T}\kappa_o q_o
\left[\min(c_o,T)-\max(d_o,r_o,0)\right]_+.
$$

정상적으로 $d_o\ge r_o\ge0$인 작지에는 완료 청구의 원래 식을 그대로 재현하고, 미결 작업도 T까지 발생한 지각을 기록한다. 창 시작 이전에 열린 작업은 기초 누적액을 분리하고, 부분 완료를 별도로 비용화하는 다른 장부가 있다면 본 식이 아닌 그 정의를 따라야 한다. 이는 사용자 제공 지각 계산 방식의 직접 확장 제안이지 외부 자료의 실측 장부는 아니다.

$$
OTIF_T=\frac{\sum_{o\in\mathcal O_T}\mathbf1(c_o\le d_o)}{|\mathcal O_T|},
\quad \mathcal O_T=\{o:0\le d_o\le T\}.
$$

공통 외생 due cohort를 분모로 사용하고, 분모가 0인 판은 NA. 실제 완료 작업만 분모로 쓰지 않는다. 각 독립 시드 짝에서 $\Delta_s=C^{L2}_s-C^{B0}_s$를 비교하고 원 장부 및 발생 장부 모두 보고한다. 비용의 상대차는 $100\Delta_s/C^{B0}_s$이며 $C^{B0}_s>0$일 때만 정의한다. 서비스는 OTIF 차이를 pp로 기록한다. 그림자가격 자체는 장부에 더하지 않는다.

공통 난수로 경로별 대조하는 근거는 기존 Q110의 Glasserman & Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 이며, 본 보고서는 추가 공개 벤치마크의 held-out 및 독립 checker 설계를 결합한다. 출처: https://roadef.org/challenge/2016/en/instances.php ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### 6.5 무효화 기준

다음은 사전등록 후보이지 이미 승인된 TAKT 공식 판정 계약이 아니다. 공식 비용·OTIF 허용 margin 및 wall-clock 예산은 not found이며 실제 연구 원장의 계약을 우선한다.

| 관찰된 결과 | 무효화되는 주장 |
|---|---|
| 동일한 연속 LP 안에서 적절한 작은 교란에도 유한차분과 dual의 의미가 불일치 | 가격 구현이 정확하다는 주장 |
| 두 부품 동시 결핍에서 단일품목 교란이 모두 0이고 큰 공동 가치가 반복되지만 후보가 누락 | 개별 가격만으로 배차 순위를 정해도 된다는 주장 |
| F0나 N1이 L1과 같은 수준 또는 더 좋고, L1 개선의 불확실성도 큼 | 동적 위치별 가격이 추가적인 이점을 준다는 주장(미입증) |
| 실제 합법적 시간/재고 증가의 참조 손익 방향이 held-out에서 반복적으로 뒤집힘 | 가격을 단독으로 실제 제어에 쓸 수 있다는 주장 |
| 원 장부만 개선하고 누적 지각이 악화하거나 미결 작업이 증가 | 경제적 우월성 주장 |
| 합법성 checker 위반, 물량 생성, 미공개 수요 접근 | 실험 자체 무효, 정책 기각 |
| 개발판에서만 좋고 잠금 held-out 판에서 비용 또는 정시율이 명확히 악화 | 공장망 일반화 주장 |
| LP 시간 예산을 지키지 못하거나 fallback으로 거의 모든 행동이 B0와 같아짐 | 운영 배포 효용 주장 |
| NC/미확인 라이선스 데이터가 상용 번들에 포함됨 | 배포 가능하다는 주장 |

정책 우월성을 입증하지 못한 경우와 통계적으로 악화된 경우를 구분한다. 가격의 수학적 유효성과 그 가격이 실제 이산 행동을 잘 고른다는 주장은 별개다.

## 7. 접근 제한, 라이선스 및 남은 공개 증거 공백

이번 조사는 일반 채팅+웹 검색으로 수행했고 Deep Research를 사용하지 않았다. 일반 보고서와 신규 자료의 중복을 줄이기 위해 기존 Q110 본문 및 출처 목록을 먼저 읽었다. 신규 자료는 저자 데이터 배포 페이지, 논문 초록/저자 공개 원고, 경진대회 명세 및 결과, 공식 저장소 README를 확인했다. Quetschlich 논문 출판사 본문은 403, 일부 GitHub 소스 및 PDF screenshot은 cache miss였다. Willems 부록 첫 페이지의 이미지와 추출 텍스트를 확인했으며 ATO 및 ROADEF PDF는 screenshot 실패로 해당 수치·식은 추출 텍스트 기반이다. 원본 바이너리의 SHA·크기(배포처 표시값 제외), 전체 코드 실행, 독립 공장 실측 및 전체 TAKT 성능 비교는 하지 않았다. §4.3 합성 LP의 다섯 경우는 실제로 SciPy 1.17.0에서 실행했다. 나머지 실험은 구현·실행할 수 있는 계획이며 결과가 아니다.

데이터와 코드 라이선스, 논문 열람권을 분리해야 한다. 우선 CC BY 4.0 D1과 MIT D2 코드를 받아 권리를 기록하되 D2의 Gurobi 실행권은 별개다. D4와 D3은 별도 명시적인 재배포 허가 확인 전 원본 파일을 공개 저장소에 넣지 않는다. D6 및 D7의 인스턴스는 CC BY-NC 4.0으로 제한된다. D5와 D8의 코드 MIT가 포함된 제3자 교통/지도/실제 수요 데이터까지 자동으로 허용한다는 뜻은 아니다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://github.com/DanieleGioia/ATO ; https://roadef.org/challenge/2016/en/rules.php ; https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://github.com/StanfordASL/RL4AMOD ; https://github.com/microsoft/maro .

최종적으로 산업별 트럭시간 단가 또는 단계별 재고 가격의 보편적 범위를 못 찾았다는 것은, **수치가 0이라는 의미가 아니라 공개 증거가 부족하다는 의미**다. D1이 구조적 공백을 메웠고 D2가 말단재고 가치의 재현 구현을 제공하지만, 우리에게 필요한 것은 동일 스냅샷의 실제 합법적 개입 전후 비용을 결합한 새로운 데이터다. 기존 원장에 단순히 참고문헌이나 가격 하나를 추가하는 것으로는 부족하다.

## 8. 이 시각이 우리 사례에서 바꾸는 것 → 근거

| 우리 사례에 대한 권고 | 직접 뒷받침하는 출처 URL |
|---|---|
| 기존 '실제 자동차 공개 데이터 없음' 판정을 정정·세분화하고, 14일 다단계 자동차 BOM/재고/용량을 외부 구조 검증에 우선 사용 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 실제 트럭시간 행과 수송물량 행의 dual을 구분하고, 합성 LP의 병목 이동 및 정수 차이를 회귀시험에 추가 | https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html ; https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; §4.3 직접 실행 |
| 말단 재고 가치 없는 정책과 FOSVA 방식 대조, 상보부품 공동 교란 추가 | https://github.com/DanieleGioia/ATO ; https://doi.org/10.1080/00207543.2023.2283570 ; https://arxiv.org/pdf/2210.00491 |
| 실제 운송 제약 검증은 원 checker로 하고 목적·단위가 다른 ratio를 총비용 가격과 혼용하지 않기 | https://roadef.org/challenge/2016/en/instances.php ; https://roadef.org/challenge/2016/en/sujet.php |
| 위치별·시간별 가격과 고정 평균 가격, oracle과 forecast를 분리 시험 | https://github.com/StanfordASL/RL4AMOD ; https://rl4amod-itsc24.github.io/ |
| 외부 다단계 그래프 stress에 Willems 자료 사용, 변형 단가로 현장 보정 금지 | https://doi.org/10.1287/msom.1070.0176 ; https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf |
| 공개 정보·시간 제한·독립 checker를 하나의 실험 harness로 분리 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html |
| 시간 자료는 소포 route와 공장 트럭의 차이를 표시하고 NC 원데이터는 상업 배포에서 제외 | https://registry.opendata.aws/amazon-last-mile-challenges/ ; https://doi.org/10.1287/trsc.2022.1173 |
| 외부 벤치마크를 부분 검증으로만 채택하고 실제 판에서 짝 시드·누적 지각·held-out을 확인 | https://doi.org/10.1287/msom.1070.0176 ; https://doi.org/10.1080/00207543.2023.2283570 ; https://doi.org/10.1287/mnsc.38.6.884 |
