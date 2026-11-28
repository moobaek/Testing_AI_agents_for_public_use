---
id: Q108-webgpt-data
question_id: Q108
domain: logistics
source: webgpt-data
title: 세트 완성 점수를 켰더니 쏠림은 풀리는데 조립 정지 총량이 안 주는 까닭과 다음 처방
origin: platform_all/factory_automation_mvp_web/claude/leipzig-kit-completion-score-20261128.md — 무백 15:45 "지피티에 이거 왜일어났고 어케해야하는지 써봐"
---
# Q108 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# EU-LEIPZIG 배차 점수: 공개 재현 자산을 이용한 독립 검증 계획

- 조사일: 2026-11-29 (한국 시간)
- 조사 범위: Q108의 동일 질문을 **공개 데이터·벤치마크 인스턴스·실행 코드·재현 패키지·대회**의 관점에서만 재검토.
- 기존 일반 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q108/webgpt.md (GitHub 플러그인으로 master의 원문 열람, blob d281d461dd3df16638963760c01b5b7c3bf91237). 기존 보고서의 ATO·제약이론·다단계 재고·동적 자원배분에 관한 일반 문헌 설명은 반복하지 않고, 외부에서 입력과 기대 결과를 얻을 수 있는 자산을 우선한다.
- 내부 관측의 출처: 사용자 제공 Q108 실험 요약과 프로젝트 문서 00-PROJECT-BRIEF.md. 개별 시드 로그, 엔진 커밋, 실제 공장의 동등 데이터 공개 URL은 not found. 내부 수치는 외부 공개 자료의 결과가 아니다.
- 확인 수준: 공개 저장소 README, 라이선스, 논문 초록·공개 저자 원고의 해당 부분, 데이터 게시기관 메타데이터, 대회 규칙 및 인스턴스 목록을 웹 검색과 열람으로 확인했다. 바이너리 데이터 전체의 다운로드·무결성 검사, 의존성 설치, 코드 실행, 원논문 수치 재현은 이번 조사에서 수행하지 않았다. 일부 사이트 직접 열람 실패는 항목별로 표시한다. 공개 접근 가능하다는 사실과 상용 재배포 가능 여부는 구분한다.
- 판정 표기: **[확립]** 정의·계산 또는 확인된 자산의 명세; **[보고]** 저자/기관이 보고한 실험 결과; **[가설]** 내부 관측에 대한 가능한 설명; **[제안]** 이번 보고서의 독립 검증 설계. 불명 사항은 not found. 데이터가 지원하지 않는 결론을 추정하지 않는다.

## 0. 핵심 결론 — 외부 정답지를 하나가 아니라 여섯 층으로 구성한다

이번 관점에서 가장 중요한 발견은 실제 자동차 다단계 생산망의 BOM·재고·운송/생산능력을 공개한 Quetschlich–Moetz–Otto 데이터와, 다기간 ATO의 기말 재고가치를 계산하는 Gioia–Fadda–Brandimarte 공개 코드를 서로 연결할 수 있다는 점이다. 전자는 현실적인 네트워크 구조를, 후자는 다음 한 배치만 보는 점수의 근시안성에 대한 독립 비교군을 제공한다. 다만 둘을 조합해도 Leipzig의 실제 29대 트럭·도크·작지 장부를 그대로 재현하지는 못한다. 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 ; https://github.com/DanieleGioia/ATO ; https://doi.org/10.1080/00207543.2023.2283570

| 검증층 | 우선 재사용 자산 | 얻을 수 있는 정답 또는 대조 | Leipzig에서 추가해야 하는 것 |
|---|---|---|---|
| L1 BOM·생산·다단계 유량 | 자동차 생산망 공개 데이터; ATO 생성기 | 네트워크, BOM, 생산량 상한, 재고가치 실험 | A/B, C/D/E/F 실제 링크와 공용 차량 |
| L2 단계별 완충재고 | Stockpyl; Willems 38개 실제망; GSTI 재현 패키지 | 재고수지, base-stock 및 안전재고 비용 비교 | 시간 변동 리드타임, 공유 차량·도크 |
| L3 운송/재고 공동계획 | DIMACS IRP; 2-echelon PRP | 가능성 검사, 해/경계값 비교, 차량·재고 제약 | 다품목 BOM, 배치, 지각/정지 장부 |
| L4 동적 배차 | EURO–NeurIPS 2022 quickstart; DT-DISPO | 정보 공개 시점, 미래 비가시성, 실제 독일 운송 요청 구조 | 법정 휴식, 조립 보완성, 공동 차량과 도크 |
| L5 채찍효과와 기아 | DeepBeerInventory-RL; SupplyNetPy | 주문/재고 변동과 흐름 관측, 독립 DES 상태 비교 | 주문·배차·하역을 구분한 내부 로그 |
| L6 안전/교착 | MCC의 FMS/Kanban, LoLA; 작은 자체 유한 모델 | 도달성, 반례, 교착 검사기의 적합성 | 실제 엔진의 가용 트럭·도크·예약·미래 이벤트 모델 |

자산별 직접 URL과 제한은 2~6절에 기록했다. **우선순위는 새 학습 모델을 도입하는 것보다 정확 시각이 없는 상태에서도 항상 정의되는 upstream 대리가치를 먼저 검증하는 것**이다. 기존 mode 1의 관측된 산출 개선을 유지하되, 부족 원인의 이동과 기말 재고 고갈을 독립 시험으로 잡아내고, 신규 blocked를 승격 차단조건으로 둔다. (제안의 자산 근거: https://github.com/DanieleGioia/ATO ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://mcc.lip6.fr/2026/models.php)

## 1. 내부 관측을 외부 검증 문제로 바꾸기

### 1.1 무엇이 측정되었고 어떤 증거가 아직 없는가

사용자 제공 Q108 수치를 독립 검증의 목표로 정리한다. 24,780틱 × 30초 = 206.5시간. 29대의 명목 차량시간은 5,988.5 차량·시간이다(차량의 실제 운전/휴식/대기/가용시간은 구분해야 한다). 아래 표는 내부 요약에서의 관측 또는 산술 유도이며 외부 추정치가 아니다.

| 관측 | 외부 재현에서 확인할 가설 | 현재 미확인 |
|---|---|---|
| 자유 트럭 0인 시간 90.35%→90.38%, 증차 29→36→40의 비용 개선 | 물류 용량 및 공차로 인한 실효 제약 | 도크·휴식·차량·출고준비 각각의 한계가치; 증차 후 산출 |
| B의 최대 부족품목 비중 83.1→48.0%, 조립 산출 +11.9 | 보완 부품 공급 순서 개선 | 공동 부족 집합, 기말 잔여 키트, 배치 시점 효과 |
| 조립 기아 −501 [−1653,+520] 공장·틱 | 기아 원인 이동 및 생산 시점 재배치 | 통계적 동등성은 확인되지 않음 |
| 상류 하역 163.5→108.3회, 조립 하역 +28.8회 | 상류 재보충 외부효과 누락, 일시적 상류 재고 소비 | 하역 물량, 원자재→부품→조립의 실제 변환량 |
| A의 배터리 부족 −8,076틱, 나머지 4품목 합 +7,821틱 | 부족 원인 이동 | 동시 부족을 단일 원인으로 집계했는지 |
| mode 2 212/213회 폴백 | 미래 자원예약의 정확시각에 대한 불필요한 의존 | 폴백의 원인 코드별 분해와 정상 계산시간 |
| 6/15 시드 신규 blocked 작지 | 정책 우선순위 기아 또는 물량/자원 교착 또는 관측 종료 | 개별 작지의 시점, 대기 사유, 자원 점유/해제 이벤트 |
| accrued 비용 −650,449, close-only 비용 +142,831 | 관측 종료 시 미완료 지각의 미계상 | 원시 장부 항등식 재현 |

출처: 내부 Q108. 동일 외부 데이터에서 29대가 병목이고 mode 1이 산출을 2.4% 높인다는 결과: not found. 따라서 외부 테스트는 메커니즘의 가능성과 코드의 적합성을 검증하되 내부 인과를 대신하지 않는다.

### 1.2 정답지의 구분

[제안] 정답지를 네 종류로 저장한다. (1) 불변량: 물질 보존, 장부 항등식, 자원 배타 점유. (2) 작은 문제의 완전열거 또는 정수최적화 정답. (3) 공개 벤치마크의 알려진 가능해/최적값/하한·상한. (4) 내부 시뮬레이터의 정책 차이와 신뢰구간. (1)~(3)을 통과했다고 (4)의 정책 우수성이 보장되지는 않는다. DIMACS의 가능성·목적값 계약 및 MCC의 도달성 비교는 이런 분리의 참고 구현이다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://mcc.lip6.fr/2026/models.php

## 2. 가장 직접적인 자산: 자동차 공급망과 ATO의 재현 패키지

### 2.1 D01 — 다품목·다단계 실제 자동차 생산망 (최우선, CC BY)

**출처와 취득:** Mathias Quetschlich, André Moetz, Boris Otto (2021), “Optimisation model for multi-item multi-echelon supply chains with nested multi-level products”, European Journal of Operational Research 290(1), 144–158, https://doi.org/10.1016/j.ejor.2020.08.005 ; 출판사 https://www.sciencedirect.com/science/article/pii/S0377221720306950 . 데이터: André Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data V1, https://doi.org/10.17632/pr3sdy5vp3.1 ; 직접 다운로드 페이지 https://data.mendeley.com/datasets/pr3sdy5vp3/1 .

| 항목 | 확인 내용 |
|---|---|
| 데이터 크기 | XLSB 1개, 1.01 MB; 제품 구조 28,049개 제품; 12개 노드, 11개 아크, 14일 수요 계획 |
| 구조 | OEM 1, 1차 협력사 4, 2차 협력사 2를 표현하며 생산/재고 등 노드가 분리됨 |
| 변수 | BOM, 초기·최대 재고, 품목-노드 관계, 기간별 운송/생산능력, 리드타임, 초기 유량, 최종 제품 수요 |
| 라이선스 | CC BY 4.0 (데이터 게시 페이지에 명시); 소스코드 공개 및 라이선스: not found |
| 증거 성격 | 실제 산업 데이터를 사용한 전술계획 모형의 입력 자료. 개별 차량 이벤트 로그가 아님 |

위 표 출처: https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 . 정확한 공장 식별 정보, 실제 30초 하역·차량점유·고장 시각, 해당 판과 동일한 비용률, 완전한 해 파일: not found. 논문 원문은 출판사 접근 제약이 있어 확인한 초록과 데이터 설명 범위만 주장한다.

**무엇을 검증하는가 [제안].** 현 모델의 공장-부품-원자재 ID를 (node, product), 변환을 (operation, BOM input/output), 이동을 (arc, product, lead time)으로 매핑한다. XLSB는 원본을 보존한 뒤 정규화된 CSV 또는 JSON으로 변환하여 노드·아크·품목 개수, 양수 수량, 참조 무결성, 물질수지를 먼저 검사한다. 실제 데이터를 소형 부분망과 전체망 두 층으로 나눈다. 부분망은 완전열거와 정수계획 비교용, 전체망은 유량 완화와 시간예산 비교용이다. 14일 데이터를 8.604일의 물리적 복제라고 간주하지 않는다. 단위, 기간 크기, 차량 생산요소의 의미를 명시하여 변환한다. 이 계획은 데이터의 구조적 특징을 이용한 자체 제안이며 수행 결과는 not found.

### 2.2 D02 — ATO rolling-horizon/FOSVA의 소스와 인스턴스 생성기

**출처:** Daniele Giovanni Gioia, Edoardo Fadda, Paolo Brandimarte (2024), “Rolling horizon policies for multi-stage stochastic assemble-to-order problems”, International Journal of Production Research 62(14), 5108–5126, https://doi.org/10.1080/00207543.2023.2283570 ; 저자 공개 원고 https://arxiv.org/abs/2210.00491 ; 코드 https://github.com/DanieleGioia/ATO . 동 저장소가 인용하는 two-stage 위험회피 연구: Fadda, Gioia, Brandimarte (2023), Risk-averse Approaches for a Two-Stage Assembly-to-Order Problem, AIRO Springer Series, 147–156, https://doi.org/10.1007/978-3-031-28863-0_13 .

| 항목 | 확인 내용 |
|---|---|
| 취득 | git clone https://github.com/DanieleGioia/ATO ; README의 requirements, etc/instance_Params.json, main_multistage.py, FOSVA, instances, sampler, solver, results를 확인 |
| 라이선스 | 저장소 MIT; Gurobi 별도 라이선스 필요. 의존 라이선스와 산출물의 재배포 권리는 각각 확인 |
| 규모 | 논문 실험 예: 완제품 35, 부품 60, 설비 5; 제품군 5 및 별도 제품 5; 24개월 out-of-sample, 10회 반복; 생성기에서 크기 조절 가능. 저장소 전체 바이트/동결 인스턴스 수 not found |
| 독립 대조 | deterministic, two-stage, multi-stage, perfect-information, FOSVA(기말 재고가치 근사), 시나리오 샘플러 |
| 명시된 결함/범위 | README에서 현재 공개 구현은 연속 변수만 사용한다고 경고(논문은 정수판도 고려); 모든 솔버가 Gurobi 사용; 수요의 불확실성 중심이고 트럭·도크의 공동 예약은 제공되지 않음 |

출처: https://github.com/DanieleGioia/ATO ; https://arxiv.org/abs/2210.00491 (4~5절). 공개 코드의 실제 실행 가능 여부, 버전별 논문 결과 일치 여부: not found.

**검증에 직접 활용할 식.** 논문 §4의 설비 여유도 설계식은

$$L_m=\gamma\sum_i T_{im}\sum_j G_{ij}\bar d_j.$$

$L_m$: 설비 m의 기간당 가용시간, $T_{im}$: 부품 i 단위당 설비시간, $G_{ij}$: 제품 j당 부품 i 필요수량, $\bar d_j$: 제품 j 기간 평균수요, $\gamma$: 무차원 용량 여유도. 저자 실험에서 $\gamma=1.0,1.1,1.2,1.3$을 비교했다. 원 식은 설비 제약이지 차량 제약이 아니다. 트럭시간으로 유추하는 것은 Leipzig의 별도 모델이다. https://arxiv.org/abs/2210.00491

FOSVA의 핵심을 자체 표기로 표현하면 기말 재고 벡터 $I$에 대해

$$\widehat V(I)=\sum_i\sum_k v_{ik} \min\{[I_i-u_{i,k-1}]_+,u_{ik}-u_{i,k-1}\},$$

여기서 $u_{ik}$는 i 품목의 재고 구간 경계(수량), $v_{ik}$는 단위 재고의 이익 기여(CU/수량), $[z]_+=\max(z,0)$. 마지막 구간 너머 값은 포화 또는 별도의 구간으로 선언한다. 이것은 FOSVA의 구간선형 재고가치를 비용부호에 맞춰 사용할 수 있도록 재표기한 것이며 저자 코드를 그대로 옮긴 식이 아니다. 저자 원고의 (21), 관련 부등식 및 README의 compute_gradient, run_multifosva_ato가 근거다. https://arxiv.org/abs/2210.00491 ; https://github.com/DanieleGioia/ATO

[보고] 원고에서는 사전에 기말 가치를 학습해 단기 최적화의 근시안성을 줄이는 방안을 시나리오 트리와 비교했다. 그러나 표본 수요는 생성 분포에서 나온 것이고, 논문 스스로 모든 제품의 매 기간 이봉 수요가 현실적인지는 의문이라고 밝힌다. 따라서 코드의 정책 우열 및 실제 수요분포를 Leipzig에 직접 전이할 수 없다. https://arxiv.org/abs/2210.00491

**우리의 독립 테스트:** 동일 생성 BOM과 수요에서 ① 다음 기간만 보는 계획, ② 여러 기간의 결정론적 LP, ③ 기말 가치가 있는 계획, ④ 완전정보 상한을 구분한다. 현재 알려진 수요만 의사결정에 전달한다. 작은 5입력 문제는 정수로 완전열거한다. FOSVA가 기말 이후 재고를 보호하는지 확인하고, 이후에만 상류 원자재 가치 추정의 학습 방법으로 사용한다. 차량시간/도크/작지 지각은 자체 adapter가 필요하다.

## 3. 재고망·커버리지의 검증 자료

### 3.1 D03 — Willems 38개 실제 공급망과 GSTI 해 파일

Sean P. Willems (2008, online 2007), “Data Set—Real-World Multiechelon Supply Chains Used for Inventory Optimization”, Manufacturing & Service Operations Management 10(1), 19–23, https://doi.org/10.1287/msom.1070.0176 . 출판사 supplemental material에서 원 데이터를 받는 경로가 제공된다. 원 데이터 형식은 Excel/Access/XML이고 온라인 부록은 연구자의 인용을 조건으로 공개 연구 이용을 설명한다. https://seanwillems.com/wp-content/uploads/2020/11/Willems_MSOM_v10n1_Winter2008_Online_Appendix.pdf (검색 인덱스에서 부록 설명 확인; 별도 PDF 파일 분석은 수행하지 않음). 원본 Excel의 다운로드 성공 여부와 현대 SPDX/CC 라이선스, 원본 바이트 수: not found. 실제망의 토폴로지·리드타임 구조와 변형된 값이므로 익명화된 값을 실제 공장 원가로 간주하지 않는다.

**추가 재현 패키지:** Luis A. Moncayo-Martínez (2026), “Dataset on the solution to the guaranteed-service time inventory model across 38 real-world supply chains with normally distributed demand”, Data in Brief 67, 112991, https://doi.org/10.1016/j.dib.2026.112991 ; 데이터 설명 https://pmc.ncbi.nlm.nih.gov/articles/PMC13320427/ ; 연결 연구 Moncayo-Martínez, Mastrocinque (2025), Journal of Engineering Research 13(3), 2559–2571, https://doi.org/10.1016/j.jer.2024.05.014 . 코드/해 https://github.com/LuisMoncayo/GuaranteedServiceTimeInventoryModel (논문에 기재된 이전 경로가 이 주소로 이동).

- 38개 망의 연속해, 정수해, 목적값, solver log 및 구조를 CSV 등으로 제공한다고 보고한다. 최대 문제는 4,050 변수와 18,890 제약.
- 주의: 논문 초록은 4개 문제에 약 25% 최적성 격차가 남는다고 밝힌다. 해 파일의 최선해를 모두 정답(optimum)으로 등록하지 않는다. 원시 log의 하한·상한·종료 상태를 확인해야 한다.
- 취득: GitHub의 Data_In_Brief, supply_chains_data, init_sol_pyomo, sol_gurobi, objective_function_summary.xlsx. 논문에서 Pyomo/IPOpt 초기 연속해와 Gurobi 정수해를 사용했다고 설명한다. 저장소 라이선스 파일은 열람한 목록에서 확인되지 않았다: **not found**. 논문의 Creative Commons 공개 여부가 소스 전체의 재배포 허가를 의미하지 않는다. 관련 Zenodo DOI https://doi.org/10.5281/zenodo.8209331 직접 열람은 실패. 원본 용량 not found.
- 검증 가능: 재고 완충 목표의 계산·네트워크 깊이와 비용 간 차이, 최적성 gap 보고. 검증 불가: 공유 차량을 언제 배정하고 어느 부품을 먼저 배송할지, 30초 기아율, Leipzig 원가율.

출처: https://doi.org/10.1016/j.dib.2026.112991 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13320427/ ; https://github.com/LuisMoncayo/GuaranteedServiceTimeInventoryModel . PMC 직접 열람은 일부 접근 제한으로 검색 결과에 노출된 데이터 설명과 출판사 초록을 이용했다.

### 3.2 D04 — Stockpyl (MIT): 재고수지와 단계별 정책의 실행 비교

Lawrence V. Snyder (2023), “Stockpyl: A Python Package for Inventory Optimization and Simulation”, INFORMS TutORials in Operations Research, 156–197, https://doi.org/10.1287/educ.2023.0256 . 공식 저장소 https://github.com/LarrySnyder/stockpyl ; 패키지 https://pypi.org/project/stockpyl/ ; 설치 pip install stockpyl. MIT.

[확립: 코드 문서] 내장 인스턴스는 load_instance(name)으로 로딩한다. 재고 정책과 확률 수요, 다품목 BOM, 공급 중단, 재고/백오더 기록을 기간별로 시뮬레이션하고 CSV 출력이 가능하다. 보장서비스 tree, 확률서비스 다단계 등의 알고리즘이 분리되어 있다. 문서에 예시 example_3_1, example_6_5 및 다단계 예제가 있다. 정확한 총 인스턴스 수·바이트: not found. https://stockpyl.readthedocs.io/en/latest/api/other/instances.html ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html

**교차 시험:** 독립 비교에서는 같은 기간의 주문·수취·생산·수요 처리 순서를 맞춘다. 시간대가 틱과 다르므로 같은 난수 시드 숫자를 넣는 것만으로 동일 이벤트가 되지 않는다. 결정론적 수요와 리드타임부터 맞춰서 초기 재고, 출고, 백오더, 보유 비용을 비교한다. 매 주기마다 주문하는 대조 정책과 부족 시 주문하는 정책을 분리한다. 문서의 초기 재고 미지정 시 base-stock 등으로 초기화되는 규칙은 Leipzig 고정 초기상태와 다를 수 있으므로 반드시 명시한다. https://stockpyl.readthedocs.io/en/latest/api/simulation/sim.html

**알려진 제한/결함:** GSM tree 루틴은 트리 구조에 특화되고, 소스에 비정상적인 반복을 검출하는 추가 확인이 필요하다는 TODO가 있다. 순환·혼합 그래프를 검증 없이 넘기지 않는다. 이는 소스상 잠재 문제의 표시이며 재현된 버그는 not found. https://stockpyl.readthedocs.io/en/stable/_modules/stockpyl/gsm_tree.html . 개별 알고리즘 가정(보장서비스, lead-time, 비용 정의)을 넘어서면 base-stock 결과가 교통 혼잡을 포함한 실제 적정량이라는 보장은 없다.

### 3.3 D05 — 대규모 토폴로지 스트레스용 공개 생성망

Bernardo Puente-Mejia, Joachim Arts, Steffen Klosterhalfen (2024), “Supplementary material for publication Multi-Echelon Inventory Optimization in Supply Chain Networks: Exploring Network Structures and Predictive Modeling”, Zenodo V1, https://doi.org/10.5281/zenodo.13151489 ; 직접 https://zenodo.org/records/13151489 . CC BY 4.0. 80,000개 인공 생성망(직렬·합류·분기·일반 각각 20,000개), Excel ZIP 4개 합계 3.1 GB. 각 압축 파일에 MD5를 제공한다. 합류형 874.4 MB, 분기형 872.0 MB, 일반형 830.4 MB, 직렬형 523.0 MB. 최종 논문의 발표처 및 모든 인스턴스별 최적값 포함 여부: not found.

[제안] 먼저 합류형과 일반형을 일부 고정 추출해 importer와 BOM/망 유량 계산의 부하 시험에 사용하고, 이후 전체망을 확대한다. 샘플 추출 ID와 난수 시드를 기록하며 테스트 분할을 토폴로지별로 만든다. 자원 경쟁은 자체 주입한다. 인공 데이터이므로 실물 자동차 공장의 시간분포 또는 실제 장부 추정을 하지 않는다. 결함 공개 목록과 전체 아카이브 무결성 실측: not found. 출처: https://zenodo.org/records/13151489

## 4. 운송·생산·재고 통합 최적화 인스턴스

### 4.1 D06 — DIMACS 12th VRP Implementation Challenge, IRP track

공식 페이지 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing . 소형/대형 ZIP 및 인스턴스 설명 제공. 저자 저장소에서 Archetti 계열 인스턴스와 해 다운로드 가능: https://www.leandro-coelho.com/instances/inventory-routing/ . 초기 원천은 해당 페이지에서 Archetti et al. (2007, 2012)로 표기한다. 개별 원 논문의 전체 저자·서지는 이번 인스턴스 페이지에서 완전 확인하지 못한 부분이 있어 not found로 남긴다.

| 항목 | 확인 |
|---|---|
| 수량 | 소형 800, 대형 240, 합 1,040; 소형 3/6기간, 대형 6기간 |
| 입력 | depot 및 customer 좌표, 차량 수 M, 차량 용량 Q, 초기 재고, 최소/최대 재고, 생산/소비량, 재고 비용 |
| 목적 | 유클리드 이동거리 비용과 기간별 재고 비용의 합을 최소화 |
| 모델 제한 | 단일 상품·단일 depot, 차량 복귀, 공개 인스턴스에서 기간별 생산/소비량 일정; 동적 도크·BOM·라인정지 없음 |
| 알려진 결함이 아니라 의도된 예외 | Sabs5n5_5_L6, Sabs5n5_5_H6의 두 소형 인스턴스는 공식적으로 infeasible |
| 권리 | 명시적인 데이터 재배포 라이선스 not found; 출처를 남기고 내부 시험에 사용하는 권한도 필요에 따라 확인. 원본 크기 not found |

출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/instances/inventory-routing/ . 공식 검색 결과에 상세 설명이 표시되었으나 직접 open은 cache miss. 따라서 실제 ZIP 취득 성공은 확인하지 못했다.

[제안] DIMACS의 기본 수지를 period t, 고객 i의 입고 $q_{it}$, 소비 $r_{it}$, 기말 재고 $I_{it}$, 최소/최대 $L_i,U_i$로 표기한다.

$$I_{it}=I_{i,t-1}+q_{it}-r_{it},\quad L_i\le I_{it}\le U_i.$$

차량 v의 해당 기간 배송량 $\sum_i q_{ivt}\le Q$와 최대 M대 등 경로 제약을 함께 만족해야 한다. 거리비용과 보유비용 목적의 개략은

$$\min\sum_{t,v,(i,j)}c_{ij}x_{ijvt}+\sum_{t,i}h_i I_{it},$$

$x$는 경로 사용 이진 변수, $c$는 이동당 비용(대회는 거리 기반), $h$는 수량·기간당 비용. depot 재고 수지도 포함해야 하고 실제 파일의 방문 순서/재고 평가 시점은 대회 명세에 맞춘다. 위 식은 명세의 핵심을 표현한 간략형이며 경로 연결·부분순회 제거까지 완전한 MILP는 아니다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing

**이용 방법:** known infeasible 2건이 false success가 되는지부터 확인한다. 작은 가능해의 원 목적값을 동일 단위로 재계산한다. 원래 IRP에서는 최소재고 위반이 불가능 조건인데 Leipzig는 일부 부족을 비용으로 허용하므로 같은 물량에 대해 hard feasibility와 soft starvation을 별도 비교한다. 차량수 M만 변경할 때 차량 용량을 고정하는 실험과 총 적재 용량을 일정하게 분할하는 실험을 구분한다. Coelho의 인스턴스 설명에는 기존 차량 용량을 차량수로 나누어 multi-vehicle로 만든 경우가 명시되어 있어, 이를 그대로 증차 효과라고 읽으면 안 된다. https://www.leandro-coelho.com/instances/inventory-routing/

### 4.2 D07 — 2단계 production-routing의 저자 인스턴스와 해

Cleder M. Schenekemberg, Cassius T. Scarpin, José E. Pécora Jr., Thiago A. Guimarães, Leandro C. Coelho (2021), “The two-echelon production-routing problem”, European Journal of Operational Research 288(2), 436–449. 저자 직접 다운로드 https://www.leandro-coelho.com/two-echelon-production-routing-problem/ . 페이지에 해당 연구가 도입한 인스턴스 및 결과 파일, multi-vehicle PRP 50/100 customer 결과 및 다른 비교 결과가 제공된다. 전체 인스턴스 수, 원 인스턴스 크기 범위·압축 용량, 명시적 라이선스, 소스코드 공개 여부, 별도 오류 목록: not found. 위 50/100은 비교 결과의 크기이며 모든 2단계 인스턴스의 크기라고 추정하지 않는다.

[제안] IRP에 생산 변수를 추가하는 과정과 상류에서 물량이 지연되었을 때 하류 배송계획이 바뀌어야 하는지를 검증한다. 공개 최적해/최선해를 판별하여 가능성 및 목적값을 비교한다. A/B의 5부품 동시 조건, 상류 raw-to-component 변환, 차량 휴식 및 동적 도크를 추가하면 저자 원 문제와 다른 새 벤치마크다. https://www.leandro-coelho.com/two-echelon-production-routing-problem/

### 4.3 D08 — IRP 비정상 수요 및 온라인 대조(조건부 도입)

Jørgen Skålnes, Mohamed Ben Ahmed, Lars Magnus Hvattum, Magnus Stålhane (2024), “New benchmark instances for the inventory routing problem”, European Journal of Operational Research 313(3), 992–1014, https://doi.org/10.1016/j.ejor.2023.08.010 . 저자들은 기존 인스턴스의 현실성 한계를 보완하는 270개 인공 인스턴스(고객 10–200, 최대 12기간) 및 알고리즘으로 구한 하한·상한을 보고한다. 비정상 수요, 다양한 차량용량·지리 등을 포함한다. 직접 원 데이터 파일의 링크·라이선스·바이트 수는 확인되지 않아 **not found**. DOI 원문 접근 및 데이터 가용성 확인 후 채택한다.

추가로 Coelho의 공식 페이지에 Luca Bertazzi, Guilherme O. Chagas, Leandro C. Coelho, Demetrio Laganà, Francesca Vocaturo의 “Online algorithms for the multi-vehicle inventory-routing problem with real-time demands”의 Archetti/Skalnes 인스턴스 결과가 링크되어 있다. https://www.leandro-coelho.com/online-irp-algorithms/ . 그 페이지의 전체 서지 연도/발표처, 소스 및 라이선스, 결과 파일 수는 not found. 원 데이터와 동일 라이선스라고 보지 않는다.

검증 용도: 수요 시점 변화가 심한 경우에도 정적 수요에 맞춘 minimum cover/LP 정책이 성립하는지, 순서·여유도에 강건한지 확인할 대조. 이 자료는 다운로드 확인된 D06의 대체가 아니라 후속 확장 후보이며 실제 결과는 아직 없다.

## 5. 동적 배차·실제 트럭 운행 요청 데이터

### 5.1 D09 — EURO Meets NeurIPS 2022 Vehicle Routing Competition

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220, 35–49, https://proceedings.mlr.press/v220/kool23a.html . 공식 대회 https://ortec.github.io/euro-neurips-vrp-2022/ ; 재현 패키지 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

| 항목 | 확인 내용 |
|---|---|
| 입력 | ORTEC 제공 도로 이동시간 행렬, 고객별 수요/좌표/서비스시간/시간창; 공식 설명 고객 수 200–1,000 |
| 도구 | controller.py, environment.py, solver.py, baselines, instances, results, final_results.ipynb, install.sh; 정적 및 시간대별 요청 공개의 동적 변형 |
| 취득 | git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; Python 가상환경 및 C++ 빌드, install.sh 실행. README의 controller.py 예시로 static/dynamic 비교 |
| 라이선스 (중요) | **코드 MIT, instances CC BY-NC 4.0**. 상업적 제품 배포용 훈련/테스트 데이터로 자동 편입하지 말고 적절한 권리를 별도 확인. https://raw.githubusercontent.com/ortec/euro-neurips-vrp-2022-quickstart/main/LICENSE |
| 규모 | 고객 수 범위는 위와 같음. 공개 인스턴스 총 파일 수·크기, 대회 비공개 평가 전체 파일의 공개 여부 not found |
| 명시된 검증범위 | 시간창과 차량적재 제약, 온라인 요청의 의사결정; 평가기는 생산망·공장 재고·작지 지각을 다루지 않음 |

출처: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://proceedings.mlr.press/v220/kool23a.html ; https://raw.githubusercontent.com/ortec/euro-neurips-vrp-2022-quickstart/main/LICENSE .

**왜 중요?** 미래 요청을 실제로 숨긴 상태에서도 controller가 평가를 계속할 수 있다는 점이 mode 2의 정확한 후속 트럭 시각 의존을 제거할 구체적인 소프트웨어 참고 사례다. 대회는 정적 해법과 동적 의사결정의 조합을 비교한다. 2위 팀의 공개 구현 https://github.com/N-Wouda/Euro-NeurIPS-2022 에서는 미래 요청을 시나리오별로 생성하여 일부 요청의 발송 보류 여부를 결정하는 방식이 설명되어 있다. 해당 팀 코드의 라이선스/크기/실행 재현 및 논문 서지는 이번에 확인하지 않아 not found; 구현 아이디어 확인용으로만 사용한다.

우리의 정보계약은 snapshot에서 현재 상태와 확정 수취/예약만 제공하고 미래 무작위 사건은 scorer에 전달하지 않는 것이다. 미래 실현 경로를 일부러 바꿔도 동일한 관측 상태와 모델이면 점수가 같아야 한다. perfect-info oracle은 오프라인 경계 확인용으로 분리한다. 대회 목적값을 Leipzig의 지각비용으로 치환하지 않는다. 알려진 대회 인스턴스 결함은 not found; 데이터 이용 제한 및 원래 문제범위가 중요한 제한이다.

### 5.2 D10 — DT-DISPO: 실제 독일 화물차 배차 자료

Tom Winkler, Marcel Brödel, Laura Heindl, Niclas Klein, Anna Paper (2026), “Heavy commercial vehicles’ disposition: Anonymized dataset of German truck freight transport order trips (DT-DISPO)”, Data in Brief 67, 113019, https://doi.org/10.1016/j.dib.2026.113019 ; 데이터 논문 공개 정보 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ . 데이터: Winkler, Heindl (2026), TUMFTM/heavy-duty-vehicle-order-dataset, Zenodo, https://doi.org/10.5281/zenodo.19052657 ; 직접 https://zenodo.org/records/19052657 .

| 항목 | 확인 내용 |
|---|---|
| 크기 | 31,352 운송 배정 기록, 120대, 285 고유 일자, 독일 화물운송사 2개; CSV 2.5 MB, md5 fd00233fe87b9f84cbac6245904b7bd8 |
| 범위 | 차량군 37대/83대; 논문 초록에 각각 2024년 5개월/10개월이라고 적혀 있음. 전체 operational period 16개월 표기와 단순 합은 같지 않으므로 관측구간을 원 데이터로 확인 |
| 필드 | 출발/도착 좌표, 예정 시간창, 운행거리, 배정 차량·운전자 등의 운송 요청/배정 기록 |
| 결함·한계 | 위치·시간·ID의 익명화, 시작/종료 위치·시간창 결측 기록 제거. 원래 거리와 익명 좌표를 조합한 경로 재현은 검증 필요 |
| 라이선스 | 논문은 Creative Commons OA; Zenodo 레코드의 구체적인 데이터 라이선스는 직접 접속 429로 **not found**. 권리 확인 전 원본 재배포 금지 |
| 부재 | 부품 종류와 BOM, 물량 단위의 모든 정보, 실제 공장 도크 대기, 재고, 법정 휴식 이벤트 및 실제 Leipzig 배차 대응: not found |

출처: https://doi.org/10.1016/j.dib.2026.113019 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://zenodo.org/records/19052657 . 일부 직접 열람 실패로 논문 검색 인덱스의 명세와 Zenodo 메타데이터를 활용했다.

**적용 [제안]:** 실제 독일 화물의 공간 규모와 요청 집중도를 보조 검증하기 위해, 권리가 확인되면 차량별/일자별 요청수, 거리의 분위수, 시간창 길이, 위치 간 연속 운행 요청 연결 가능성을 집계한다. 원래 사건의 실제 완료시각이 아니면 대기시간으로 변환하지 않는다. 데이터의 예정 시간창으로 도크의 대기분포를 맞추거나 빈 복귀율을 추정하는 것은 금지한다. 날짜 익명화와 집단 간 구성 차이를 감안하여 운송사별로 비교한다. 거리·리드타임의 실제 Leipzig 보정 계수는 not found.

## 6. 채찍효과, 독립 DES, 교착검증용 오픈소스

### 6.1 D11 — DeepBeerInventory-RL: 채찍효과/지연의 대조군

Afshin Oroojlooyjadid, MohammadReza Nazari, Lawrence V. Snyder, Martin Takáč (2022 호수, online 2021), “A Deep Q-Network for the Beer Game: Deep Reinforcement Learning for Inventory Optimization”, Manufacturing & Service Operations Management 24(1), 285–304, https://doi.org/10.1287/msom.2020.0939 ; 코드 https://github.com/OptMLGroup/DeepBeerInventory-RL ; BSD-3-Clause. 저장소의 data.zip에는 기본·문헌·basket·forecasting 훈련 데이터와 createDemand.py가 있다고 설명한다. 네 단계 직렬망에서 주문/배송 지연과 재고정책(예: base stock)을 조절할 수 있고 여러 케이스 생성이 가능하다. 원본 ZIP 크기/개별 데이터 권리/현재 라이브러리와의 실행 호환성/버그 목록: not found. 논문 결과를 재현했다고 주장하지 않는다.

[제안] 수요 충격·보충 지연만 있는 직렬 대조군에서 재고·backlog·주문 변동성 계측을 먼저 확인한다. 채찍효과에 대해 아래 통계량을 정의한다.

$$BW_e=\frac{\operatorname{Var}(O_{e,t})}{\operatorname{Var}(D_{e,t})}.$$

$O_{e,t}$: e 단계가 같은 품목/단위로 상류에 발행한 기간 주문량, $D_{e,t}$: e 단계의 들어온 하류 주문량 또는 일관되게 정의한 외생 수요. 분모가 0이면 NA. 동일 기간 길이, 관측구간, 정상/충격 구분, 품목 단위를 고정한다. 집계기간이나 수요 추세에 따라 결과가 달라지므로 30초 주문 이벤트의 대부분이 0이라는 사실을 증폭으로 해석하지 않는다. 이 비율은 본 보고서의 계측 정의이고 저장소의 원 지표와 동일하다고 주장하지 않는다. 코드의 직렬 주문·배송 지연 구조는 https://github.com/OptMLGroup/DeepBeerInventory-RL 로 확인한다.

Leipzig에서 배송순서만 바뀌고 상류 주문의 변동성이 커지지 않았다면 관측을 bullwhip이라 부르지 않고 자원배분에 의한 기아 이동으로 분류한다. 같은 공급망에서 공유 차량 경쟁을 주입한 별도 시험은 자체 구현이다.

### 6.2 D12 — SupplyNetPy: 독립 이산사건 흐름 대조

SupplyChainSimulation/SupplyNetPy, https://github.com/supplychainsimulation/SupplyNetPy ; MIT; pip install supplynetpy. 문서 https://supplychainsimulation.github.io/SupplyNetPy/changelog/ . 공급자, 제조, 재고 노드, 수요 노드, 링크 및 재보충정책이 공개 구현되어 있다. changelog에는 2026-10-16의 0.4.0에서 링크별 주문, 수취, 부족, 백오더, 대기, 리드타임 통계가 추가되었다고 적혀 있다. 공개 라이브러리 용량·인스턴스 수·동일 트럭 자원모델과 도크 제약 지원 여부·독립 학술 검증 서지 및 오류 목록: not found. 문서 페이지 직접 열람 cache miss가 있어 검색 결과와 저장소 명세로 확인한 범위만 사용한다.

[제안] 30초 단위 engine과 별도의 이벤트 중심 모형에서 고정된 입력/리드타임 및 단일 제품부터 비교한다. 수취 수량, 생산 변환, 부족, 백오더, 배송의 지연 이벤트를 비교하여 계측의 누락을 찾는다. BOM이 복잡하고 자원 공유가 실제로 지원되지 않으면 작은 custom adapter를 사용한다. 두 코드가 같은 오류를 공유할 수 있으므로 수작업 정답과도 비교한다. 이 라이브러리를 바로 Leipzig 대체 엔진으로 선정하지 않는다.

### 6.3 D13 — Model Checking Contest (MCC) FMS/Kanban과 LoLA

MCC 2026, 16th edition (Hamburg, 2026-06-23), 공식 홈 https://mcc.lip6.fr/ ; 모델 및 아카이브 https://mcc.lip6.fr/2026/models.php . 2011년에 Lom Messan Hillah가 제안한 SMART benchmark 유래의 FMS (place 22, transition 20, arc 50), Kanban (place 16, transition 16, arc 40)은 크기 매개변수가 존재하는 P/T net으로 목록에 수록된다. 2026 Call for Models 당시 137개 모델군: https://mcc.lip6.fr/2026/cfm.php . 전체 모델군 수와 실제 scale별 인스턴스 수는 다르다. 파일 취득: 모델 페이지의 archive with formulas; PNML과 검증식. 모델별 라이선스는 개별 확인(경진대회는 공개 배포 가능한 모델만 받는다는 규칙이나 모두 같은 SPDX라고 할 수 없음); https://mcc.lip6.fr/2026/pdf/rules.pdf (검색 결과에 노출된 규정). 전체 ZIP 용량 not found.

LoLA: University of Rostock의 Petri net 분석기 https://theo.informatik.uni-rostock.de/en/theo-forschung/tools/lola/ . 사이트의 다운로드 및 매뉴얼 경로 이용. 도달성/교착 자유 등 분석 및 일부 반례 경로 출력 가능. 구체 버전의 라이선스와 실행 크기·설치 검증 not found. 입력은 LoLA의 ASCII 표현이므로 PNML 변환/지원 검증을 수행해야 한다.

**확인된 대회 차원의 결함:** MCC 홈은 2026년 LastZero colored 버전에서 뒤늦게 문제를 발견해 결과를 다시 계산했다고 명시한다. FMS/Kanban 자체 결함이라는 뜻은 아니다. 결과 아카이브 버전과 참조식을 함께 고정해야 한다. https://mcc.lip6.fr/ . 일부 모델은 검증 도구들이 처리하지 못하는 경우가 있다고 공식 설명한다. https://mcc.lip6.fr/nupn.php . 따라서 시간 초과를 교착 부재라고 기록해서는 안 된다.

**우리에게 필요한 형식 검증:** place는 가용/운행/휴식 차량, 가용/예약 도크, 원자재·부품 재고, 미처리/진행 작업, 향후 수취 이벤트로 구성한다. transition a의 입력/출력 행렬 $Pre,Post$와 마킹 $m$에서

$$m\ge Pre_{\cdot a}\quad\Longrightarrow\quad m'=m-Pre_{\cdot a}+Post_{\cdot a}.$$

이는 P/T net의 상태 전이를 표현하는 식으로 자체 추상 모델에 사용한다. 전체 물량을 토큰화하기보다 작은 정수 상태로 제한한다. $G$를 정상 완료 상태로 두면, 미완료 수요가 있는 상태에서 deadlock 검사식의 자체 정의는

$$Dead(m)=(m\notin G)\land\bigwedge_a\neg Enabled_a(m).$$

단, 타이머·휴식 종료·공급 준비의 미래 이벤트가 활성화 가능하면 포함해야 한다. 단순히 현재 순간 출발 후보가 없다는 사실만으로 deadlock을 선언하지 않는다. 불공정한 무한 반복으로 인한 개별 작업 기아는 전역 무전이 deadlock과 다르다. bounded waiting이나 특정 작업의 eventual service 검사는 별도 속성이다. 근거 도구/시험 형식: https://mcc.lip6.fr/2026/models.php ; https://theo.informatik.uni-rostock.de/en/theo-forschung/tools/lola/

## 7. 즉시 구현할 수 있는 희소 자원·상류 가격의 독립 계산기

### 7.1 T01 — HiGHS/SciPy (LP 오라클) 및 작은 MILP 대조

HiGHS: Huangfu, Galabova, Feldmeier, Hall 등, https://highs.dev/ ; 공식 문서 https://ergo-code.github.io/HiGHS/stable/ ; 코드 https://github.com/ERGO-Code/HiGHS ; MIT. LP/MILP를 풀고 MPS/LP 입력을 사용할 수 있다. Huangfu, Hall (2018), “Parallelizing the dual revised simplex method”, Mathematical Programming Computation 10(1), 119–142, https://doi.org/10.1007/s12532-017-0130-5 . Python은 highspy 또는 scipy.optimize.linprog(method='highs-ds')를 이용한다. SciPy API의 marginals는 목적함수의 RHS 감도이고, 다른 비선형 솔버의 multiplier 부호 규약과 다를 수 있다고 공식 문서에 명시한다. https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs-ds.html . 엔진과 버전별 실행 성능, 특정 공급망에서의 최대 규모는 not found; 작은 모형부터 측정한다.

**[제안] 시간 버킷별 독립 유량 오라클.** 현재 틱 t에서 $\ell=0,\dots,H-1$ 버킷, $i$는 위치-품목, $k$는 생산 변환, $r$는 운송 후보/대표 아크로 둔다. $I_{i,\ell}$: 수량, $x_{k,\ell}$: 변환 배치, $a_{ik},b_{ik}$: 배치당 투입/산출 계수, $f_{r,\ell}$: 운송 수량(대표 아크를 사용할 경우), $z_{r,\ell}$: 투어 자원 사용량(연속 LP에서는 분수 허용), $s_{r,i}$와 $d_{r,i}$: 품목의 출발/도착 맵, $\delta_k,\ell_r$: 생산/운송 리드타임 버킷, $R_{i,\ell}$: 확정 수취·외생 공급. 버킷 경계의 수취/소비 순서를 계약으로 고정한다.

$$I_{i,\ell+1}=I_{i,\ell}+R_{i,\ell}+
\sum_k b_{ik}x_{k,\ell-\delta_k}-\sum_k a_{ik}x_{k,\ell}
+\sum_r d_{r,i}f_{r,\ell-\ell_r}-\sum_r s_{r,i}f_{r,\ell}.$$

이미 발송한 양은 $R$ 또는 별도 초기 pipeline 상태로 한 번만 반영하고, 음수 시점 신규 변수는 0으로 처리한다. $I\ge0$, $f_{r,\ell}\le Q_r z_{r,\ell}$ 및 생산/차량/도크 용량 제약을 둔다. 리드타임 불확실성은 과거 상태별 추정치 또는 여러 시나리오로 표현하며 실제 미래 트럭 ID/도크 시각을 요구하지 않는다.

$$\sum_{r,u} h^{truck}_{r,u,\ell}z_{r,u}\le A^{truck}_{\ell},\qquad
\sum_{r,u} h^{dock}_{r,u,\ell}z_{r,u}\le A^{dock}_{\ell}.$$

$h^{truck},h^{dock}$: 출발 버킷 u의 한 투어가 버킷 $\ell$에 소비하는 각각 차량·시간/도크·시간, $A$: 그 버킷의 남은 총 자원시간. 공유하는 수취·생산·이동의 원천 수지를 맞춘다. 자원 제약을 단순화할 경우 완화 모델이어서 분수 투어와 비현실적인 동시 배송이 가능해질 수 있다. 이를 정수 계획의 실제 가능해라고 기록하지 않는다. 원래 장부의 정지와 작지 지각을 정확하게 근사할 수 있는 작은 경우는 별도 MILP를 둔다. 이 유량식은 D01의 구조 및 D02의 다기간 최적화를 참조한 본 연구의 구성이지 원논문 식의 인용이 아니다. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://github.com/DanieleGioia/ATO ; https://ergo-code.github.io/HiGHS/stable/

최종 비용을 직접 완화한 모델을 $\min C^*(s)$라고 하자. 후보 b를 지금 보내는 상태 변화와 hold 상태의 차분으로

$$Score_{\rm LP}(b)=C^*(s_{\rm hold})-C^*(s_{\rm send(b)}).$$

단위는 CU. 두 모델에서 동일한 전망과 외생 수요를 사용한다. hold는 영원히 배송하지 않음이 아니라 다음 합법적 기회에 후보를 선택할 수 있는 상태다. 후보를 send로 고정하면 원천 물량, 차량 잔여시간, 확정 도착을 같이 변경한다. 운송비가 이미 최적화 목적에 포함되어 있으면 비용을 다시 차감하지 않는다.

LP에서 최소화 RHS를 늘리면 완화된 제약으로 비용이 감소할 수 있다. 예를 들어 차량시간 제약 $\sum h z\le A$의 SciPy marginal $m_A=\partial C^*/\partial A$를 얻으면 비용 절감의 한계가격 $\lambda_A=-m_A$ (CU/차량·시간)로 저장한다. 초기 재고 RHS의 감도 또한 부호를 동일하게 정의하되 물질수지 행의 부호가 뒤집히면 달라지므로 유한차분으로 확인한다. 참고: https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs-ds.html

**정답값 확인 예(자체 생성, 공개 측정값 아님):** $\min -10x$, $0\le x\le A$, $x\le2$. A=1이면 C*=-10, A=1.01이면 -10.1; A=3이면 -20. 따라서 차량 용량에 대한 절감 단가가 10에서 0으로 이동하는 테스트가 가능하다. 이 숫자를 Leipzig에 적용하지 않는다. LP dual은 국소 가격이어서 29→36대 평균 절감액과 같지 않다.

**실패 모드/방어:** 다중 최적해, 퇴화, 양의 여유인데 단가가 0인 경우, 큰 후보가 여러 제약을 넘는 경우, 동시에 부족한 두 품목의 보완성, 정수 배치와 반올림, 리드타임 추정오차를 점검한다. 값의 부호와 실제 한계값은 $\epsilon$ perturbation 또는 후보별 재최적화와 비교한다. status가 optimal이 아니면 dual을 맹신하지 않는다. LP timeout은 별도 사유로 기록하고 보수적 cover 대리값을 이용한다. 실제 런타임·성능은 not found.

### 7.2 ATO의 보완성을 잃지 않는 최소 정답지 (작은 완전열거)

[제안] 모든 테스트를 정수 수량으로 먼저 계산한다. 다섯 부품을 각 1개 요구하는 단일 배치에서 현재 사용 가능 재고 $(0,0,1,1,1)$이면 한 부품만 공급한 두 후보의 즉시 키트 수는 각각 0이고 두 부품을 동시에 공급한 후보는 1이다. 현재 사용 가능 재고 $(0,1,1,1,1)$에 첫 부품 공급은 1이다. 일반화:

$$K_p(I)=\min_{i:a_{pi}>0}\left\lfloor I_{pi}/a_{pi}\right\rfloor.$$

$a_{pi}$는 배치당 품목 필요량, $I_{pi}$는 예약 차감된 현재 수량. 서로 재고를 공유하는 제품에 대해 독립 $K_p$를 더하면 중복 할당이 되므로 공동 최적화하거나 예약한다. D02의 Gozinto 행렬/용량 사례, D01의 실제 BOM에서 사례를 생성한다. https://github.com/DanieleGioia/ATO ; https://data.mendeley.com/datasets/pr3sdy5vp3/1

작은 자체 사례의 시험 격자를 다음과 같이 동결한다. (숫자는 내부/외부 실측값이 아니라 재현용 설계 입력.)

| ID | 입력/교란 | 기대 판정 |
|---|---|---|
| M01 | 다른 모든 품목 충분, 마지막 부족품 도착 | 즉시 키트 증가 |
| M02 | 두 품목이 함께 부족, 각각/동시 배송 비교 | 단독 marginal=0인 경우에도 결합 가치는 양수 가능 |
| M03 | 조립 재고 충분하나 상류 raw 고갈, 후속 배치 요구 | 다음 배치 점수 0일 수 있고 다기간 모델은 조건에 따라 양수 |
| M04 | 하류 수요 종료 또는 저장공간 없음 | 상류 추가 배송 가치 0 또는 비용 때문에 음수 가능 |
| M05 | 같은 배송량·목적지, 소요 차량시간 다른 두 투어 | 자원시간 가격 양수일 때 덜 점유하는 후보 우대 |
| M06 | 차량 2대가 서로 다른 후보에 필요, 도크 1개 | 동시 도크 사용 불허, 기다리는 시간 포함 |
| M07 | 현재 가용 트럭 0, 휴식 종료가 미래에 있음 | deadlock으로 오분류 금지 |
| M08 | 한 품목이 영원히 오지 않아 우선순위 규칙으로 회복 불가 | 구조적 불능과 정책 기아 분리 |
| M09 | 기말 직전 미완료 작지 | close-only와 accrued 차이 항등식 충족 |
| M10 | 미래 실제 난수 경로만 변경 | scorer가 모르는 미래 정보에 의존하지 않음 |
| M11 | stage 공급 쿼터가 물리적으로 불가능 | 허위 출발·법규 위반 없이 infeasible guard 기록 |

이 표의 정답은 작은 모형의 가정 내 결과이며 실제 Leipzig에서 달성된 결과는 not found. 참고: D01 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; D02 https://github.com/DanieleGioia/ATO ; D06 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; D09 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; D13 https://mcc.lip6.fr/2026/models.php .

### 7.3 최소 upstream cover 대리값 — LP 실패시에도 계산

[제안] 위치-품목 i에 대해 현재 가용 $I_i$, 보호기간 $L_i$ 동안 도착이 이미 확정된 수량 $P_i(L_i)$, 그 기간의 BOM 폭발 필요량 추정 $D_i(L_i)$, 안전재고 $SS_i$를 정의한다.

$$G_i=[D_i(L_i)+SS_i-I_i-P_i(L_i)]_+.$$

$G_i$는 결손 수량. 후보의 유효 수취량 $q_i^{eff}$를 반영할 때 결손 감소는 $G_i-G_i^{send}$이고, $\pi_i$ (CU/수량)는 D02 방식의 재고가치 또는 별도 LP 유한차분을 이용해 추정한다.

$$V_{up}(b)=\sum_{i\in upstream}\pi_i(G_i-G_i^{send}).$$

고정 임계값을 모든 공장에 동일하게 적용하지 않는다. $\pi_i$가 모두 0이더라도 guard는 대기 위험을 별도 검사한다. $q_i^{eff}$는 보호기간 이내에 도착하는 물량 또는 조건부 도착 확률을 반영한 양이며 기대값만 쓰는 경우 공동 결핍 확률을 충분히 표현하지 못한다. 보호기간, 안전재고, 가격의 보정값은 외부 데이터로 Leipzig에 맞췄다고 주장하지 않는다: not found. D02, D03, D04에서 독립 가격/커버리지 방향을 테스트한다. https://github.com/DanieleGioia/ATO ; https://doi.org/10.1287/msom.1070.0176 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html

구현팔 A는 mode 1의 단기 정지·지각 회피값과 $V_{up}$을 더하되 단기 평가구간 이후의 재고가치만 반영하여 중복을 제거한다. 구현팔 B는 전체 LP 차분으로 대체한다. 둘의 평가를 혼합하여 같은 조립 완료 이득을 두 번 세지 않는다. 결과가 불명확하면 계산된 대리값의 분해·폴백 사유를 로그에 남긴다.

## 8. 키트/차량시간 목적과 원 장부의 재현

[제안] 계획기간 내 실제 완료 키트(배치) 수 $Y$, 모든 배차로 소비한 희소 차량시간 $H_{used}>0$일 때 효율

$$E=Y/H_{used}\quad [\mathrm{kit}/\mathrm{truck\!-\!hour}].$$

배치 크기가 다르면 완료 배치와 완제품 단위를 별도 보고하며, 분모는 운행만이 아니라 적재·공차·도크 대기 등 예약에서 해제까지 점유 시간을 포함하도록 계약한다. 강제 휴식 처리도 상태별 구분한다. 모든 29대의 명목 관측시간으로 나누는 보조 KPI와 혼용하지 않는다. 현재 mode 1의 차량시간 분해 및 kit/truck-hour 실측: not found.

분수 목적을 시험할 때는 가능한 계획 집합 $\mathcal X$에서 $\max_{x\in\mathcal X}Y(x)/H(x)$, $H(x)>0$이고 서비스 수준과 guard를 포함한 제약을 유지한다. 고정 $\theta$에 대한 $\max (Y(x)-\theta H(x))$를 작은 MILP/완전열거로 계산하여 후보 순위와 비교할 수 있다. 이 등가 판정은 최적 비율 $\theta^*$에서 최대 차이가 0이라는 분수 정의에서 직접 유도된다. HiGHS는 선형화된 경우의 계산기이고 IRP 자원 제약은 https://ergo-code.github.io/HiGHS/stable/ ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing 를 참고한다. 이 목적은 사용자 장부의 비용 및 due-date 위험과 같지 않다. 따라서 kit/hour 개선만으로 승격하지 않는다.

**장부 오라클 [내부 정의로부터 유도]:**

$$L_{\rm accr}(T)=\sum_i w_iq_i[\min(C_i,T)-d_i]_+,$$

$$L_{\rm close}(T)=\sum_{i:C_i\le T}w_iq_i[C_i-d_i]_+.$$

$w_i$는 단위·틱당 지각 비용, $q_i$는 작지 수량, $C_i$는 종료틱(미종료 +∞), $d_i$는 납기, $T$는 관측 종료. 납기 이전에 생성된 작지를 가정했으며 release 이후만 부과하는 계약이면 시작점 수정 필요. 두 값의 차는 미완료 작지의 기말 누적 지각. 주어진 내부 측정의 두 정책 차이 −650,449−142,831=−793,280 CU는 비지각 항 동일 조건에서 기말 미완료 지각 부담의 차이다. 원시 장부 URL·독립 재계산 결과는 not found. 장부 회계는 외부 benchmark 목적과 별도로 엔진의 정확한 정답지를 만들 수 있다.

## 9. 추가 계측 — 메커니즘을 실제 로그에서 구분하는 방법

아래 식과 컬럼은 자체 제안이다. 데이터 패키지가 제공하는 측정 구조와 우리 데이터의 부족을 연결했다.

| 메커니즘 | 추가 필드·수량 정의 | 지지하는 결과 / 반증 방향 | 참고 자산 |
|---|---|---|---|
| 실효 차량능력 | vehicle_id, state, event_start/end, legal_available, payload, empty_return, dock_wait, ready-but-unassigned 수량 및 시간 | 실제 트럭 제약의 완화에 완료량/서비스 민감; 도크 대기만 커지면 차량 단독 병목 가설 약화 | https://zenodo.org/records/19052657 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 근시안성 | decision_id별 on_hand, committed_arrival, next k 배치, candidate rank, score_now, score_future, 실제 이후 부족/산출 | k=1에서 0점인 배송이 장기 재생에서 이득이면 지지; 장기 차분도 0이면 원인 재검토 | https://github.com/DanieleGioia/ATO |
| 상류 기아 | raw inventory, requested/dispatched/received/consumed quantity, component WIP/outflow, age, stage cover, downstream deliveries | 상류 수취→생산→출하→조립 공급의 감소·시차 확인; 하역만 감소하고 물량은 같다면 다른 해석 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html |
| 부족 품목 이동 | 모든 필수 품목의 동시 부족집합, BOM 수량, 예약제외 재고, kit capacity, machine free, demand | 주 원인만 바뀌고 전체 부족집합/기간·후기 생산 불변이면 이동에 부합 | https://github.com/DanieleGioia/ATO |
| 채찍효과 | 각 단계 발주량 O와 들어온 수요 D, 같은 기간/품목의 분산과 BW | 변동 증폭이 관측될 때만 bullwhip로 부름; 하역·배송만 재배분되면 기아 이동 | https://github.com/OptMLGroup/DeepBeerInventory-RL |
| 교착·기아·검열 | wait_reason, resource_held, release event, feasible candidate skips, next event, terminal censor, work_order_id | 예약 순환/회복 불능·기회가 있어도 지속 배제·기말 종료를 각각 분류 | https://mcc.lip6.fr/2026/models.php ; https://theo.informatik.uni-rostock.de/en/theo-forschung/tools/lola/ |

추가 정의: $S_p(t)$는 수요가 있고 설비가 착수 가능하나 필요한 재고가 하나 이상 모자라는 공장 상태의 지시값; $J_p(t)$는 동시에 모자라는 품목의 집합. 단일 최초 원인 코드와 $J$를 따로 저장한다. 전체 기아는 $\sum_{p,t}S_p(t)$ 공장·틱, 품목 j의 다중 부족 노출량은 $\sum_t\mathbf1(j\in J_p(t))$ 틱이다. 후자의 합은 동시 부족에서 전자보다 클 수 있다. 단일 원인에 의한 상위 비중의 하락만으로 전체 기아 개선을 주장하지 않는다.

자유 트럭 0 비율은 $P_0=T^{-1}\sum_t\mathbf1(F_t=0)$, 모든 차량 평균의 상태별 시간 비중은 $U_s=(NT)^{-1}\sum_{v,t}\mathbf1(state_{vt}=s)$ (N 일정일 때). U의 합은 상태가 상호배타·완전하면 1. P0와 U는 다른 지표다. 차량-hour 가격은 여유도 민감도 시험에서만 산정한다. 신규 막힘 6개 시드에서는 각 작지의 첫 가능 출발 이후 놓친 후보 횟수와 대기 지속시간, 최종 미처리 이유를 별도 저장한다. 현재 정보로 원인을 확정할 수 없다: not found.

## 10. 실험 순위와 반증 계약 (외부 정답지 → Leipzig)

| 순위 | 팔 / 독립 검증 | 기대 방향(가설) | 확인 지표 | 반증/승격 보류 |
|---:|---|---|---|---|
| 0 | 계측/장부 only + M01–M11, 기존 15쌍 재현; D06 두 불능 사례, D13의 작은 net | 정책 효과 자체 불변, 검증 정확도↑ | 물질수지, 장부, 법적 가용성, 상태·시드 일치 | 계측 추가가 선택/난수/결과를 바꾸면 중단 |
| 1 | 29대 허브 복귀 고정: mode 1 vs mode 2R-cover vs mode 2R-LP; D01/D02/HiGHS에서 사전 검증 | 미래 정확시각 폴백↓, 상류 가격 적용↑; 후기 기아↓ 기대, 총비용/OTIF 부호 미확정 | 상류 후보 평가 성공률, 순위변경, 물량, cover, 생산→출하→조립 연결, held-out 비용 | 폴백 감소만 있고 상류 서비스/후기 산출 개선 없음; 근사로 잘못된 후보만 선택; 신규 blocked |
| 2 | mode 1과 mode 2R 각각 upstream minimum-cover/대기 guard on/off; D03/D04/D13 | 회피 가능한 장기 대기↓, upstream cover 결손↓, 단기 조립 산출·비용 부호 ? | 6개 문제 시드에서 동일 작지 ID 또는 외생 수요 코호트의 회복, 실제 infeasible guard 횟수 | 합법적 기회가 있는데도 신규 막힘, 물리 불능을 숨김, 조립/경제 계약 위반 |
| 3 | 기준/kit/mode 2R × 허브 복귀/머무름, 동일 29대; D06/D09 및 작은 자체 경로 사례 | 공차 복귀↓; 효율↑ 기대, 도크·비용·전체 기아 부호 ? | 점유 차량-hour, 재배치 공차, 도크 대기, 완성 kit/hour, 누적 장부와 정시율 | 재배치·도크가 절약 시간 상쇄, 결합 효과가 별개 효과를 잠식, 신규 막힘 |
| 4 | 40→44→48대, 차량 대수 외 고정; 기준 및 mode 2R+guard; D06 차량수와 용량 분리, D02 용량여유 격자 | ready-but-unassigned↓ 및 실효 공급↑ 예상; 총비용은 차량 자체 비용 때문에 ? | 추가 차량시간의 순효과, LP $\lambda$, output/기아, 도크 병목 전이 | 비용 개선 없음, 완료량 정체, 도크 등 다른 자원에 대기 이동, 안전계약 위반 |
| 5 | 시나리오/기말 재고가치 학습; D02 FOSVA, D09 미래 시나리오 비교군 | oracle 대비 regret↓ 기대; 온라인 계산시간 불확실 | unseen seeds, rank 정확도·차분 오차, 비용과 p95 score latency | 학습 시드만 개선, 미래정보 누출, 시간예산 초과 |

근거 URL: 순위 0 https://mcc.lip6.fr/2026/models.php ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; 순위 1 https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://github.com/DanieleGioia/ATO ; https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs-ds.html ; 순위 2 https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://doi.org/10.1287/msom.1070.0176 ; https://theo.informatik.uni-rostock.de/en/theo-forschung/tools/lola/ ; 순위 3–4 https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://www.leandro-coelho.com/instances/inventory-routing/ ; https://arxiv.org/abs/2210.00491 ; 순위 5 https://github.com/DanieleGioia/ATO ; https://github.com/N-Wouda/Euro-NeurIPS-2022 . 모든 기대 방향은 아직 내부 미실험인 가설이다. 실제 44/48대 결과 및 최적 대수: not found. 기존 15쌍에서 이미 효과가 좋은 정책만 선별하면 편향되므로 조정 시드와 최종 판정 시드를 분리한다.

상호작용은 같은 시드에서 $Y_{11}-Y_{10}-Y_{01}+Y_{00}$으로 계산한다. 비용은 낮을수록 좋으므로 음수는 조건부 추가 절감 방향. 각 팔의 평균을 독립 효과로 단순 합하지 않는다. 부트스트랩의 표본 단위는 시드 쌍이다. 신뢰구간에 0이 포함된 것을 효과가 없다는 확정으로 읽지 않는다. 기존 판정 계약의 비용/OTIF 마진과 법규·신규 blocked 제약은 유지하며 상세 수치는 not found. 주 대조와 exploratory 대조를 사전 등록한다.

## 11. 재현 패키지 계약 및 이용권한

[제안] 앞으로의 benchmark manifest는 자산 ID, 원 URL, DOI, 확인 시각, 공개 버전/commit, 데이터·코드·의존성별 license, 원본 SHA-256, 크기, 변환 버전, 수량/시간 단위, 초기/종료 상태, 목적함수, 허용 오차, 해의 종류(optimal/feasible/lower bound/upper bound/infeasible/timeout), 난수 흐름의 ID, 결과 파일을 필수로 한다. 공개 자산의 원본 해와 Leipzig adapter 결과를 분리한다. 평가기는 solver와 다른 모듈에서 수지·목적·제약을 독립 재계산한다. 두 번째 계산기는 HiGHS, 작은 정수 완전열거, Stockpyl 등의 적절한 독립 도구를 활용한다. 근거가 되는 기존 공개 구조: https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://mcc.lip6.fr/2026/models.php ; https://stockpyl.readthedocs.io/en/latest/api/other/instances.html ; https://github.com/LuisMoncayo/GuaranteedServiceTimeInventoryModel .

| 자산 | 권리 기준 및 도입 방법 |
|---|---|
| D01, D05 | CC BY 4.0 데이터; 출처, 변경사항 및 원본 버전 표시. https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://zenodo.org/records/13151489 |
| D02, D04, D12, T01 | MIT 코드; 저작권·라이선스 고지 보존, 외부 솔버/데이터는 별개. https://github.com/DanieleGioia/ATO ; https://github.com/LarrySnyder/stockpyl ; https://github.com/supplychainsimulation/SupplyNetPy ; https://ergo-code.github.io/HiGHS/stable/ |
| D11 | BSD-3-Clause 코드; 재배포 조건 및 ZIP 내부 데이터 출처 별도 확인. https://github.com/OptMLGroup/DeepBeerInventory-RL |
| D09 | 코드 MIT, 원 instances CC BY-NC 4.0; 상업적 데이터 재사용 여부를 권리자 조건에 따라 확인. https://raw.githubusercontent.com/ortec/euro-neurips-vrp-2022-quickstart/main/LICENSE |
| D03, D06, D07, D08, D10, D13 | 공개 다운로드/인용·대회 참여 규칙과 재배포 라이선스는 다르다. 미확인 권리의 데이터/코드를 제품 또는 공개 저장소에 복제하지 않고 링크·실행권한·별도 승인 관리. https://doi.org/10.1287/msom.1070.0176 ; https://www.leandro-coelho.com/instances/inventory-routing/ ; https://www.leandro-coelho.com/two-echelon-production-routing-problem/ ; https://doi.org/10.1016/j.ejor.2023.08.010 ; https://zenodo.org/records/19052657 ; https://mcc.lip6.fr/2026/models.php |

이 보고서에는 외부 바이너리/코드 복제본을 넣지 않는다. 자산의 실제 재현 성공, 원본 데이터 SHA-256, 수치 오차, 엔진 성능 비교는 not found. 이번에 확인되지 않은 파일 크기 및 라이선스를 자의적으로 채우지 않는다.

## 12. 이 관점의 결론과 남은 한계

**확립된 부분:** 재사용 가능한 자동차 다단계 BOM 데이터(D01), 다기간 ATO 코드(D02), 공개 재고망/해(D03–D05), IRP/동적 배차 대회 패키지(D06/D09), 실제 독일 배차 요청 데이터(D10), 직렬 재고·DES 코드(D11/D12), 공식 유한 상태 검증 벤치마크(D13), LP 솔버(T01)가 존재한다. 각 항목의 출처와 재사용 범위는 앞 절의 원 URL 참조.

**아직 가설인 부분:** Leipzig에서 차량시간 부족이 유일한 처리량 제약인지, 상류 원자재 수취 감소가 실제 부품 산출을 줄였는지, 6개 시드에 진짜 교착이 있는지, mode 2R의 경제·안전·정시율 성능이 더 좋은지는 공개 자료가 직접 답하지 못한다. 원시 시드별 로그와 동일 엔진의 대조가 필수다. 현 공개 데이터에 BMW Leipzig/Regensburg, Škoda, Mikawa, Asan, Spartanburg의 동일 BOM·작지·트럭·도크·정지 장부를 함께 재현하는 자료: **not found**. 정확한 DBR의 독립 벤치마크와 이 문제에 맞는 max-min fair 배송 경쟁용 공개 정답지: **not found**. 대신 작은 자원·공동 부품 정수모형에 보호 제약을 명시하여 참조해를 만든다. 실제 공장 비용률 및 리드타임 보정값: not found.

검증 자산의 우선 선택, 자체 시험 입력 M01–M11, 단계별 adapter, 실험팔 순서는 이 관점에서 제안한 설계이며 사용자의 이미 확정된 정책이 아니다. 데이터를 직접 다운로드하여 실행하지 못했으므로 사용 전에 파일·라이선스·버전·재현 여부를 확인해야 한다.

## 13. 우리 사례에서 바뀌는 결정 → 공개 출처

| 바뀌는 결정 | 지원하는 공개 출처 URL |
|---|---|
| mode 2 수정에 앞서 실제 다단계 자동차 BOM과 작은 정수 정답지를 확보한다 | https://data.mendeley.com/datasets/pr3sdy5vp3/1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 미래 트럭·도크 정확시각 대신 다기간 LP 감도/차분 또는 기말 재고가치로 가격을 매긴다 | https://github.com/DanieleGioia/ATO ; https://arxiv.org/abs/2210.00491 ; https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs-ds.html |
| upstream cover와 재고수지를 별도 비교하며, 미완료 최적화는 해의 gap과 구분한다 | https://stockpyl.readthedocs.io/en/latest/tutorial/tutorial_sim.html ; https://doi.org/10.1016/j.dib.2026.112991 ; https://zenodo.org/records/13151489 |
| kit/hour·차량 제약의 가능성 검사를 IRP 정답과 교차 검증한다 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://www.leandro-coelho.com/two-echelon-production-routing-problem/ |
| 미래정보 비가시성을 evaluator에서 강제하고 머무름×kit의 상호작용을 시험한다 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html |
| 독일 화물차 데이터는 운송요청 구조의 보조 보정으로만 사용하고 도크·공장 장부를 추정하지 않는다 | https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657 |
| 주문변동 증폭을 확인한 경우에만 채찍효과라고 부른다 | https://github.com/OptMLGroup/DeepBeerInventory-RL ; https://github.com/supplychainsimulation/SupplyNetPy |
| 6개 시드의 blocked를 정책 기아·실제 교착·기말 검열로 분리하고 반례를 회귀시험화한다 | https://mcc.lip6.fr/2026/models.php ; https://theo.informatik.uni-rostock.de/en/theo-forschung/tools/lola/ |
| 44/48대, 최소 cover, 결합정책의 순효과는 동일 내부 시드와 고정 장부에서만 승격 판정한다 | https://www.leandro-coelho.com/instances/inventory-routing/ ; https://github.com/DanieleGioia/ATO ; 내부 Q108 (공개 원시 로그: not found) |
