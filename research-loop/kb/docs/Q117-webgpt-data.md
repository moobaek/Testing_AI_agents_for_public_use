---
id: Q117-webgpt-data
question_id: Q117
domain: logistics
source: webgpt-data
title: 자동차 조달 물류 — 순회 집하 · 직송 · 환적이 각각 이기는 조건
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q117 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 자동차 인바운드 물류의 직송·밀크런·크로스도킹 선택 — 재사용 가능한 증거와 재현 시험

- 조사일: 2026-11-29.
- 범위: TAKT 자동차 물류 시뮬레이션의 운송 방식 선택을 검증할 수 있는 공개 데이터, 인스턴스, 코드, 재현 패키지, 대회, 독립 채점기. 일반 이론 및 기존 사례 수치의 재정리는 제외한다.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q117/webgpt.md (GitHub 플러그인으로 master의 파일을 읽음; 확인한 blob SHA da9214e4f5e74b0c1c82f26a42a3e948038cd938). 선행 보고서의 DTU VRPCD·PyVRP·Bosch·Klug·Renault·Baller 사례를 반복하지 않고 새로운 자료를 우선한다.
- [공개 실자료]는 원저자가 산업 자료에 근거했다고 명시한 데이터, [공개 합성]은 인위적으로 생성한 시험 인스턴스, [재현]은 코드·결과·채점 규칙 등의 실행 가능성, [제안/도출]은 본 보고서의 TAKT 적용 방법이다. 공개 실자료도 독립 실증 검증이나 전수 원시 로그와 같지 않다.
- 조사 방법: 일반 웹 검색에서 학술 출판사·대학/데이터 저장소·대회 공식 문서·저자 코드 README를 확인하였다. GitHub 페이지 열기 실패 시 GitHub 플러그인으로 공개 README와 메타데이터를 읽었다. Deep Research 미사용. 바이너리 ZIP/XLSB/XLSX 내부 열람, 코드 빌드 및 TAKT 실행은 하지 않았으며 따라서 직접 재현 성공으로 기록하지 않는다. 다운로드 페이지의 설명과 실제 원자료 검증은 구분한다. 공개 URL마다 연결 가능한 출처를 기재하고, 불명확한 항목은 **not found**로 적었다.

## 0. 결론: 한 데이터셋으로 이 질문을 해결할 수 없다

**가장 가치가 큰 새 발견은 실산업 자료에 기반한 자동차 다단계 생산망의 공개 BOM 데이터와, 별도로 공개된 허브·경로의 재현 벤치마크를 연결해 검증할 수 있다는 점이다.** 단, 이들을 실제 같은 자동차 공장의 관측 자료처럼 합치면 안 된다.

| 우선순위 | 새 자료 | 판정 가능한 범위 | 적용 경계 |
|---|---|---|---|
| P0 | Quetschlich·Moetz·Otto 자동차 생산망 데이터 | 실제 산업 기반 BOM, 초기재고, 다단계 수송/생산 연결 | 미시적 트럭·도크·정지 로그 없음 |
| P0 | DIMACS IRP 1,040개 인스턴스와 독립 검증기 | 재고 보존, 운송비·재고비 회계, 차량 할당, 기간 경계 | 단일 depot, 일정한 수요, 정지 비용 없음 |
| P0 | Flynn SPDVRP-CD 250개 인스턴스 (CC0) | 다허브, 분할 요청, 시간창 및 경로 연결 | 실제 OEM 비교 자료 아님 |
| P0 | Yang 등 SimHGS 72개 인스턴스+원시 계산결과 (MIT) | 불확실한 도착과 도크 스케줄, 고정 정책의 독립 시나리오 평가 | 공급처 경로와 BOM 정지는 별도 |
| P1 | Melián-Bastista 등 CDSP (CC BY 4.0) | 허브 내부 흐름 밀도·도크 용량의 스트레스 설계 | 물리 시간·비용 계수의 실측치 아님 |
| P1 | EURO Meets NeurIPS VRP 대회 | 동적 정보 공개, greedy/lazy, 정적 vs hindsight 구별 | 데이터는 비상업 조건, 실제 자동차 부품 자료 아님 |
| P1 | ALNS-RFE 밀크런 패키지 | 공급처 묶기, 반복 빈도, 정수 용기, 비례 부품 | 라이선스 not found — 코드를 통합하거나 자료 재배포하지 말 것 |
| P2 | SPIDER / Valhalla / BTS 집계 자료 | 용기 회수·도로 기하·운송시간 분위수 | 공장의 생산 정지/방식별 비용을 직접 검증하지 못함 |

자료 출처(표 순서): https://doi.org/10.17632/pr3sdy5vp3.1 ; https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://doi.org/10.5258/SOTON/D2926 ; https://github.com/INFORMSJoC/2025.1515 ; https://doi.org/10.17632/jvjs9rs3t8.1 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/xyz20260707/ALNS-RFE ; https://github.com/virus251/spider-benchmark ; https://github.com/valhalla/valhalla ; https://www.bts.gov/freight-mobility-initiative .

**실증 손익분기점의 결론:** BMW Leipzig/Regensburg, Škoda Mladá Boleslav, Toyota Mikawa, Hyundai Asan, BMW Spartanburg의 직송·밀크런·크로스도킹을 동일 생산 수요, BOM, 차량 자원, 정지 비용과 함께 비교한 공개 원시자료 및 재현 가능한 실증 임계값: **not found**. 이번 조사에서 찾은 신규 자료는 구체적인 판정 기능을 검증하거나 조건 변화에 따른 전환 경계를 계산하기에는 유용하지만, 실제 공장에 공통으로 적용할 거리·적재율·시간 임계치를 제공하지 않는다.

따라서 제안하는 연구 결과의 형식은 '밀크런은 150 km 이하' 같은 보편 상수가 아니라, **입력 분포와 비용 구조를 명시한 조건별 비교 경계 및 그 신뢰구간**이다. 외부 벤치마크에서 채점기를 먼저 통과하고, 자동차 생산망과 TAKT 판에서 독립 확인을 거친 뒤에만 추천 정책으로 승격한다.

## 1. (a) 재현을 위한 의사결정의 데이터 계약

[제안] 비교 단위는 운송 요청 또는 차량 투어이며, 투어 종류와 환적 여부를 독립 축으로 둔다. D는 단일 공급처에서 목적지까지 무환적 직송, M은 복수 공급처 순회 수집, X는 중간 허브 환적, MX는 순회 수집과 환적 결합이다. 공급처 간 빈차 이동과 차량의 후속 배차는 별도 기록한다. 선행 정의 참조: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q117/webgpt.md .

### 1.1 벤치마크 공통 필드

| 입력/관측 | 정의 및 단위 | 확인된 공개 근거 또는 미확인 |
|---|---|---|
| order_id, source, destination, part, qty | 수송 요청, 노드, 부품 및 개/용기 수 | Flynn 분할 요청; ALNS-RFE 부품/용기. https://doi.org/10.5258/SOTON/D2926 ; https://github.com/xyz20260707/ALNS-RFE |
| release, known_at, due, time_window | 출고 가능·정보 공개·필요 도착·서비스 시간창, 원본 단위 보존 후 tick 변환 | 동적 요청 공개 대회; DTU 시간창. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.11583/dtu.11786763.v1 |
| BOM, node_stock, demand, arc_capacity | 부품 소요량, 초기/최대재고, 기간별 수요·용량 | 자동차 산업 생산망 자료. https://doi.org/10.17632/pr3sdy5vp3.1 |
| distance, travel_time, vehicle_capacity | km, 초 또는 원본 거리/시간 단위, kg/m³/용기별 용량 | ORTEC 행렬·ALNS-RFE·도로 엔진. https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://github.com/xyz20260707/ALNS-RFE ; https://github.com/valhalla/valhalla |
| inbound/outbound, flow_matrix, doors, arrival_dist | 허브 유입/유출 차량, 팔레트 흐름, 도크 수, 도착시각 확률분포 | https://doi.org/10.17632/jvjs9rs3t8.1 ; https://github.com/INFORMSJoC/2025.1515 |
| cost_rates, line_stop, actual_work_order_close | 운송·재고·환적·정지·작지 완료 시각 및 비용의 결합 원시 기록 | 지정된 OEM별 공개 결합 자료: not found |

전술 계획에서는 기간별 알려진 수요·생산계획과 정기 노선을 입력하고, 실행 시에는 known_at ≤ 현재 tick인 행만 공개한다. known_at와 due는 다르며 생산 작지의 완료 납기와 부품 배송 납기도 다르다. 미래에 요청이 발생한다는 사실을 이미 아는 offline oracle은 실제 온라인 기준안과 구분한다. 이 분리의 실행 가능한 외부 예시는 EURO Meets NeurIPS 대회의 controller/environment 및 hindsight oracle이다. https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

### 1.2 단위 변환과 자료 계층

[제안/도출] 원본 자료의 시간 단위를 임의로 30초라 가정하지 않는다. 실제 초 단위임이 확인된 경우만 보수적 격자화를 적용한다.

- 소요시간과 시작 가능 시각: ceil(seconds / 30), 종료 마감: floor(seconds / 30). 부등호 포함 경계는 엔진과 맞춘다. 원본의 정수 시간과 단위 없는 시간창은 별도 모드로 채점한다.
- 원본 유클리드 거리·인공 도크 거리의 단위는 실제 km가 아닐 수 있다. 임의 길이 변환으로 얻은 승패를 실증 임계치라 부르지 않는다.
- 자료 출처별 단위/비용/시간기간/재고 계상시점/반올림 규칙을 manifest에 고정한다. 원본 기준 점수와 TAKT 점수는 분리한다.

공식 IRP 채점 규칙의 구체적인 예: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

## 2. (d) 공개 실자료 및 자동차에 가까운 재현 후보

### 2.1 자동차 다단계 생산망 — 가장 먼저 채택할 실자료

**논문** Mathias Quetschlich, André Moetz, Boris Otto (2021), “Optimisation model for multi-item multi-echelon supply chains with nested multi-level products”, European Journal of Operational Research 290(1), 144–158. https://doi.org/10.1016/j.ejor.2020.08.005 .

**자료** André Moetz, Mathias Quetschlich, Boris Otto (2020), Mendeley Data V1. https://doi.org/10.17632/pr3sdy5vp3.1 ; 다운로드 https://data.mendeley.com/datasets/pr3sdy5vp3/1 .

| 항목 | 저장소에서 확인된 내용 |
|---|---|
| 접근 | 공개 다운로드; 2020_dataset_OfAutomotiveProductionNetwork.xlsb |
| 용량 | 1.01 MB (카탈로그 표시) |
| 이용조건 | CC BY 4.0, 출처표시 및 변경 명시 |
| 네트워크 | OEM 1, 1차 공급사 4, 2차 공급사 2; 모델의 노드 12 및 연결 11 |
| 자료 규모 | 제품 구조 28,049개 제품; 자동차별 수요 14일 |
| 변수 | 제품/BOM, 노드별 제품과 초기·최대재고, 수송/생산 연결 및 기간별 용량, 초기 흐름, 수요 |
| 원본 코드/실제 트럭 로그/도크 로그/라인 정지 | not found |

원저자 논문은 실제 자동차 생산망의 계획 문제에 산업 자료를 이용했다고 밝힌다. 다만 공개 파일이 어느 OEM인지, 모든 수치가 원측정 그대로인지, 가명화/변환의 구체적 범위는 이 조사에서 확인하지 못했다. 근거: https://www.sciencedirect.com/science/article/pii/S0377221720306950 ; https://data.mendeley.com/datasets/pr3sdy5vp3/1 .

**검증 가능:** 다중 계층 연결, 필수 부품 공동 도착 조건, 제품 구조에 따른 상류→하류 재고/생산 영향, 초기재고 및 수요와 생산/수송 능력의 연결을 실제 산업 구조에 가까운 외부 입력으로 확인.

**검증 불가:** 공급처별 도로 운행 경로, 운전자 휴식, 트럭의 실제 도착·대기, D/M/X 별 실정지 위험, 정지 단가, 실제 현장 효율. 해당 데이터의 arc lead time을 개별 트럭 왕복시간이나 30초별 확률분포로 해석하지 않는다.

**알려진 결함/제약:** 파일 내용의 오류·중복·누락에 대한 공식 errata: not found. binary spreadsheet이므로 이번 조사에서는 파일 내부 구조 및 수치의 완전성을 검증하지 못했다. [제안] XLSB 원본 해시 고정 → 읽기 전용 파서 버전 고정 → 제품/노드/연결/재고/수요 테이블 변환 → 참조무결성/수량 단위/제품 구조 순환 여부/초기 흐름 보존 점검 → 미해석 필드는 명시적으로 NA. 실제 자료 열 확인 후 필요한 전체 BOM을 보존하고 차량 경로를 부가한 버전은 별도의 합성 확장판으로 식별한다.

### 2.2 자동차 밀크런 ALNS-RFE — 공개 코드는 라이선스부터 확인

저자 저장소 제목: “Milk run planning for automotive manufacturing with proportional part coordination and container unit pickup”. 공개 코드 https://github.com/xyz20260707/ALNS-RFE ; README https://github.com/xyz20260707/ALNS-RFE/blob/main/README.md ; 인스턴스 폴더 https://github.com/xyz20260707/ALNS-RFE/tree/main/Instances ; 저장소 메타데이터 https://api.github.com/repos/xyz20260707/ALNS-RFE .

[공개 후보/재현 미확인] 직접 README와 GitHub API 메타데이터를 읽었다. 저자 이름·출판연도·정식 학술지·DOI는 독립 서지 확인 **not found**. 계정명으로 저자를 추정하지 않는다. 메타데이터의 license는 null이며 README에서 명시적 배포 허락을 찾지 못했다. 공개 열람 가능하지만 오픈소스 라이선스가 있는 자료로 분류하지 않는다. 소스 및 xlsx의 통합·변형·재배포는 권리자 허락을 확인할 때까지 보류한다.

| 공개 파일 | GitHub 메타데이터 표시 크기 [byte] |
|---|---:|
| Benchmark_Distances.xlsx | 2,807,497 |
| Benchmark_Metadata.xlsx | 23,931 |
| Benchmark_Parts.xlsx | 4,372,269 |
| Real_World_Case.xlsx | 23,538 |

인스턴스 수·실제 공급사 수 및 실측 원천: not found. Real_World_Case라는 파일명만으로 실측, OEM의 신원, 표본 적합성을 확정하지 않는다. 저장소는 소스·config·Experiment_Results도 제공한다.

README가 밝힌 입력은 공급처별 부품 수요, 용기당 정수 품목 수, 용기 체적, 비례 매칭 계수, 거리·시간 행렬, 서비스시간, 차량 용적, 공장 재고 상한, 1회 최대 운행시간, 반복 빈도 조건이다. ALNS가 공급처의 경로 배정과 순서를 찾고, 결정론적 평가기가 빈도·적재·재고·비례 부품 잉여를 산출한다. C++17, CMake ≥3.16, 상용 솔버 불필요라는 문서 설명이다. 출처: https://github.com/xyz20260707/ALNS-RFE/blob/main/README.md .

[도출] 코드 README의 비용 계수를 이용한 비교용 개념식(저자 구현의 정확한 목적식 전체를 인용한 것이 아님):

$$ J_{M}=\alpha\sum_r f_r D_r+\gamma\sum_r f_r+\beta I_{\mathrm{score}}+\delta E_{\mathrm{prop}}. $$

여기서 f_r은 계획 기간 투어 r의 실행 횟수 [회], D_r은 원본 거리 [원본 단위], I_score는 저자 재고 평가량, E_prop는 비례 부품 초과량, α·γ·β·δ는 각각 대응 비용 단가. I_score 및 E_prop의 정확한 시간 집계 단위는 구현 검증 전 not found. 기본값 1.0인 목적 계수는 실제 요율이 아니다.

[제안] 공식 사용 허락을 받으면 단일 공급처 직송(1-stop tour)과 반복 밀크런의 전술 목적식·정수 용기 처리 검증에 이용한다. 현재 파일에는 XLSX, CLI는 JSON을 요구한다. 원본 인스턴스→JSON 변환 스크립트/매핑의 완전한 공개 여부는 not found. README에는 다음 실행 방식이 명시돼 있으나 본 조사는 실행하지 않았다.

```sh
cmake -S . -B build
cmake --build build --config Release
# 생성한 JSON과 실행 파일 위치를 확인한 뒤:
milkrun_cpp --mode solve_alns --instance instance.json --out result.json --solver-config config/default_solver_config.json
```

실행 파일의 경로는 빌드 시스템에 따라 다르다. 기본 60초 제한 및 빈도 조합 200,000개 제한은 알고리즘 설정이지 거리·적재율 손익분기점이 아니다. 단일 base-part 공급사 및 start/end 번호 제약이 있어 임의 TAKT BOM/다허브를 그대로 입력할 수 있다고 보지 않는다. 소스의 독립적 결함 목록: not found. 라이선스 불명확성과 변환 부재는 현재 재현의 실제 장애다.

### 2.3 불확실한 납기와 밀크런 할당 — 공개 부록 후보이나 데이터 확보 미확인

Julian Baals, Simon Emde, Ola Jabali (2026), “Optimal Assignment of Shipments to Milk Runs for Just-in-Time Part Supply Under Uncertain Due Dates”, Transportation Science 60(4), 652–674. https://doi.org/10.1287/trsc.2025.0189 ; 대학 저자 소속기관 공지 https://www.wiwi.uni-jena.de/28358/optimal-assignment-of-shipments-to-milk-runs-for-just-in-time-part-supply-under-uncertain-due-dates .

[모형] 확정된 반복 노선에 요청을 사전 배정하고 생산 순서 변화가 공개된 후 도착 및 특송을 조절하는 이단계 확률계획이다. 저자 계산실험에서 70개 현실적 시험 인스턴스 중 62개를 최적성 입증했다. 공개 출판사 페이지에는 online appendix가 있다고 명시돼 있으나, 70개 입력 원본·실행 코드·부록 파일의 직접 다운로드 및 별도 이용조건은 not found. 따라서 P0 공개 데이터에 포함하지 않는다.

검증 목표: 요청의 납기 변경이 공개되는 시점의 모델링, 정기 밀크런/긴급 직송/겹치는 정기 노선 후보의 비교. 한계: 지각/조기 도착과 특송 비용의 계획 문제이며, 모든 실제 부품의 정지 비용 포함 비교 자료가 아니다. 62/70은 계산 최적성 달성 건수이고 비용 절감률·정시율이 아니다. 사례의 특송 손익분기 단가: not found.

## 3. (d) 경로·재고·환적의 공개 시험 인스턴스

### 3.1 DIMACS Inventory Routing Problem (IRP) — 회계와 보존 법칙에 최적

주관: Rutgers DIMACS 12th Implementation Challenge (2020–2022), IRP track lead Claudia Archetti. 공식 다운로드·형식·채점 규칙·해 검증기: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; 대회 개요 https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing . 기반 인스턴스/연구자 다운로드 https://or-brescia.unibs.it/instances ; https://www.leandro-coelho.com/instances/inventory-routing/ .

- 크기: 소형 800개, 대형 240개; 소형 기간 3 또는 6, 대형 6. 재고비 고/저 조건.
- 접근: 공식 페이지의 small/large ZIP, Python feasibility checker와 BKS 자료. 명시적인 데이터·checker 라이선스는 not found; 공개 대회 목적의 읽기와 검증을 넘는 코드 통합/재배포는 별도 확인. 다운로드 바이트 수: not found.
- 입력: depot 및 고객 초기재고, 좌표, 최소/최대재고, 생산·소비, 재고 단가, 기간, 차량 수 및 용량.
- 채점: 원본 유클리드 거리의 반올림, 각 기간 말 재고비, 차량 경로. 자세한 식은 4절.
- **공식적으로 알려진 함정:** Sabs5n5_5_L6 및 Sabs5n5_5_H6 두 인스턴스는 infeasible. BKS 표는 대형 전체와 소형 600개만 포함한다. 대회 차량 용량 반올림이 관련 논문의 인스턴스와 달라 목적값도 다를 수 있다고 주관자가 경고한다. 대회 이름→Brescia 이름 변환도 공식 규칙에 따라야 한다. https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

별도 연구: Claudia Archetti, Natashia Boland, M. Grazia Speranza (2017), INFORMS Journal on Computing 29(3), 377–387, https://doi.org/10.1287/ijoc.2016.0737 . 저자 비교는 소형 640, 대형 240(최대 고객 200)이며 대회의 소형 800과 동일 집합으로 취급하지 않는다. 최적해가 알려진 소형 402 중 192에서 matheuristic이 최적해를 얻었다고 보고한다. 이 수치는 실제 OEM의 효과가 아니라 특정 알고리즘의 결과다.

**검증 가능:** 단일 depot 및 단일 제품 축약판에서 배송 수량·차량용량·재고 상하한·목적값 독립 검산. 배송 모드 비교의 기초 회계. **검증 불가:** 수집형 밀크런의 방향과 다단계 BOM은 별도 어댑터가 필요하다. 시간대별 트럭·허브/공장 정지·작지·법정 운행시간은 포함하지 않는다. 출처: 위 공식 규칙.

### 3.2 다허브 및 분할 배송 — Flynn SPDVRP-CD (CC0)

Michael Kevin Flynn (2024), University of Southampton, doctoral thesis supporting dataset “Split pick-up and delivery vehicle routing problem with cross-docks”. DOI https://doi.org/10.5258/SOTON/D2926 ; 공식 파일 목록 https://eprints.soton.ac.uk/487169/ .

| 항목 | 내용 |
|---|---|
| 다운로드 | SPDVRP_CDzip, thesis readme, 별도 LICENSE |
| 라이선스 | CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/ |
| 규모 | 250개 예시 인스턴스, ZIP 448 kB, 최소 4개 주문부터 최대 1,500개 주문·200개 공급사·20개 cross-docks |
| 시간창 | 넓은/좁은 시간창 인스턴스 |
| 주의 | 저장소 초록의 배송지 수 표기가 “8- delivery points”로 불명확함. 정확한 최대 배송지 수는 not found(추정 금지) |
| 해답/실행 코드 | 공개 파일 목록에는 해당 ZIP 및 readme가 보이며, 독립 채점기/최적해 보장/코드 라이선스는 not found |

[제안] 이 자료는 기존 DTU 단일 cross-dock 벤치마크 이후의 확장 검증에 우선 사용한다. 작은 인스턴스의 분할 요청 총량 보존, 허브 간 연결의 선후행, 미배정/중복 수량, 동일 차량의 경로 충돌을 자체 검증기로 시험한다. 큰 인스턴스는 확장성·메모리·시간예산 시험용이다. 데이터가 CC0라 해도 별도의 논문이나 솔버 코드가 CC0라는 뜻은 아니다. 특정 허브 운영비나 실제 도크 시간의 물리적 측정은 not found. 실제 공장 정지의 직접 검증은 불가하다.

### 3.3 도크 할당·처리용량 — 2024/2025 CDSP 계열

- Belen Melián-Bastista(저장소 2024 표기), Francisco Ángel-Bello, J. Marcos Moreno Vega (2024), Mendeley Data V1, https://doi.org/10.17632/xv55vgdh79.1 ; https://data.mendeley.com/datasets/xv55vgdh79/1 .
- Belen Melian-Batista, J. Marcos Moreno Vega, Francisco Ángel-Bello, Juan Aday Siverio-González (2025), Mendeley Data V1, https://doi.org/10.17632/jvjs9rs3t8.1 ; https://data.mendeley.com/datasets/jvjs9rs3t8/1 .

두 버전의 공식 메타데이터에서 CC BY 4.0 확인. Download All을 통해 획득. 전체 파일 수·압축 크기·채점 코드 및 명시된 최적해 파일 수: not found. 두 데이터셋의 조건 목록이 유사하므로 독립 실험으로 단순 합산하지 않고, 2025 door-capacities 버전을 기준으로 버전 중복 여부부터 조사한다.

[공개 합성] 생성 설계(2025 설명 기준):

| 변수 | 원본 인스턴스 수준 | 해석 |
|---|---|---|
| 유입 및 유출 트럭 수 (각 방향) | 8, 9, 10, 11, 12, 15, 20, 50 | 실제 공장 차량 가용 대수는 아님 |
| 도크 수 (각 방향) | 4, 5, 6, 7, 10, 30 | 가능한 테스트 수준; 전 조합 존재 가정 금지 |
| 흐름 행렬 밀도 | 25%, 35%, 50%, 75% | 0이 아닌 공급처-수신처 팔레트 흐름의 비율 |
| 도크 용량 여유 | 5%, 10%, 15%, 20%, 30% | 총량/도크 수에 부가한 용량 여유 |
| 비영 흐름 생성 | U[1,5] | 합성 팔레트 수 생성 조건 |
| 도크 간 거리 | 인접 거리 1, 간접 도크까지 순차 증가 | 실제 m 단위라고 가정 불가 |

출처: https://data.mendeley.com/datasets/jvjs9rs3t8/1 .

[도출] 유입 I대, 유출 O대, 각 팔레트 수 F_ij이면 흐름 밀도 및 평균 기반 도크 용량은 다음과 같이 검사할 수 있다(원본 반올림은 파일 확인 필요).

$$ \rho_F=\frac{\sum_{i=1}^{I}\sum_{j=1}^{O}\mathbf1(F_{ij}>0)}{IO},\qquad K=(1+s)\frac{\sum_{i,j}F_{ij}}{D_{in}}. $$

K는 원본 팔레트 처리 용량, s는 무차원 여유, D_in은 입고 도크 수. 출고 도크 수가 다르면 별도 분모가 필요하다. 이 식은 기간당 용량이지 초당 서비스율의 실측치가 아니다.

**검증 가능:** 허브 작업의 밀도와 도크 수/용량을 변화시키면서 도크 할당·공간 내 이동·제약 위반 여부 비교. **한계/결함:** 모든 행·열에 적어도 하나의 흐름을 강제한 합성 행렬이므로 실제 공급사·품목 상관구조, 파손·오배송, 도착 지연 분포를 대표하지 않는다. 별도 오류 목록: not found. 실제 처리비·시간을 임의 도출하지 않는다.

### 3.4 경로와 도크 스케줄 통합 문제 — 원자료 미확보 후보

Vitor A. A. Souza, Rafael A. Melo, Geraldo R. Mateus (2024), Applied Soft Computing, article 111744, “The Vehicle Routing Problem with Cross-Docking and Scheduling at the Docking Station: Compact formulation and a General Variable Neighborhood Search metaheuristic”. https://doi.org/10.1016/j.asoc.2024.111744 ; 출판사 https://www.sciencedirect.com/science/article/pii/S1568494624005180 .

[모형] 픽업/배송 경로와 허브 하역/재적재 스케줄을 함께 푸는 MIP·GVNS; 최대 401 정점 인스턴스를 소개하고, MIP는 최대 31 노드(15 요청)까지 최적성을 입증했다고 저자가 보고한다. 저자는 벤치마크 공개를 밝히지만 이번 조사에서 직접 원본 파일 URL, 실제 파일 개수/크기, 별도 라이선스 및 실행 코드: not found. 출판사 세부 열람 요청은 429 오류. 확보 전까지 실행 가능한 자료 수에 포함하지 않는다. 15 요청은 그 계산 환경의 결과이지 TAKT의 실시간 한계가 아니다.

### 3.5 빈 용기 회수와 공간 배치 — SPIDER

Muhammad Nauman Irshad, Muhammad Akhtar, Qasem Kharma, Saad Alaklabi (2026), Scientific Data, “A Benchmark Dataset of Simultaneous Pickup-Delivery Instances for Demand-controlled and Emission-aware Routing”, https://doi.org/10.1038/s41597-026-08343-4 ; https://www.nature.com/articles/s41597-026-08343-4 . 생성 코드 https://github.com/virus251/spider-benchmark ; 저자 README의 데이터 DOI https://doi.org/10.5281/zenodo.20750078 .

[공개 합성] 1,152개 = 6 고객 규모(50, 100, 200, 400, 600, 1,000) × 3 공간 배치(무작위/군집/혼합) × 4 회수/배송량 비율 수준 × 4 용량 수준 × 4 시간창 수준. 정수 200×200 격자에서 유클리드 거리, 적재와 회수 수요, 서비스시간, 시간창 및 선택적 적재 의존 배출 계수. 저자 README는 코드 MIT, 데이터 CC BY 4.0이라고 밝힌다. Zenodo DOI 직접 열람은 실패하여 데이터 라이선스는 README 근거로만 잠정 확인; ZIP 크기는 not found. 논문은 2026-09-25 공개된 accepted research 단계라고 표시돼 있으므로 최종 버전과 데이터 DOI의 변경 여부를 재확인할 것.

재현 명령(저자 README, Python 3.13 권장):

```sh
git clone https://github.com/virus251/spider-benchmark.git
cd spider-benchmark
pip install -r requirements.txt
python generate_spider.py
python precompute_distances.py
```

[제안/도출] 동시 회수/배송 차량의 구간 적재량 L_k [원본 적재 단위]는 방문 직전 L_{k-1}, 배송량 d_k, 회수량 p_k에 대해 L_k=L_{k-1}-d_k+p_k. 각 구간에 0≤L_k≤Q를 강제하고, 방문 내 서비스 순서(하역 먼저인지)도 별도 정의한다. 검증 목적은 TAKT의 빈 용기와 부품의 동시 운송, 실제 구간별 중량/부피 포화, 공간 군집에 따른 합배송의 이득이다. 4수준의 구체적인 수치 경계는 이번 열람에서 not found. 빈 용기 회수형은 여러 공급사에서 최종 OEM으로 모으는 forward milk-run과 동일 문제가 아니다. 자동차 JIS/실제 정지 비용 검증 불가. 공개 errata: not found.

## 4. (b) 외부 채점기와 목적식의 정합성

### 4.1 DIMACS 점수는 원본 정의로 먼저 검증

[확립된 대회 채점 규칙] 원본 좌표 (x_i,y_i), d_ij는 다음 정수 반올림 거리이다.

$$ d_{ij}=\left\lfloor\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}+0.5\right\rfloor. $$

t=1,…,T; 고객 i의 배송량 q_it [원본 수량], 소비량 r_it, 기초 재고 I_i,t-1이면

$$ I_{it}=I_{i,t-1}+q_{it}-r_{it}, \qquad I_{it}\ge L_i,\qquad I_{i,t-1}+q_{it}\le U_i. $$

depot 0에는 생산량 r_0t를 더하고 고객 배송합을 뺀다. 배송은 소비보다 먼저 이루어진다는 규칙이다. 대회 설명 페이지의 q_it 설명에는 소비라는 표현도 보이지만, 재고식과 배송 후 소비 순서 및 출력 형식에 맞춰 위처럼 배송량으로 명확히 정의했다.

$$ J_{IRP}=\sum_{t=1}^{T}\sum_{v=1}^{M}\sum_{(i,j)\in R_{vt}}d_{ij}
+\sum_{t=1}^{T}\sum_{i=0}^{n}h_i I_{it}. $$

R_vt는 차량 v의 기간 t 순서 경로, h_i는 단위기간 단위재고당 비용, M은 차량 수, n은 고객 수. 기초 t=0의 재고 비용은 제외. 차원은 원본 문제의 비용 척도이며 TAKT의 CU와 다르다. 공식 출처: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing .

[제안] 엔진에서 도로시간·연료·감가·정지·지각 및 다른 비용을 끈 IRP 호환 모드를 만든 뒤, 같은 경로 출력으로 독립 채점기와 비용/제약을 비교한다. 불가능 인스턴스 2개를 예외 처리하지 않고 부정시험으로 활용한다. 동일 BKS라고 주장하기 전 원본 인스턴스의 반올림·용량·이름·기말 계산 규칙 일치 확인. best-known은 최적 인증이 없으면 상계에 불과하다.

공개 최적값 J_opt가 존재하는 최소화 문제에서, 검증된 feasible 해 J는 다음 gap을 이용한다.

$$ g_{opt}=100\frac{J-J_{opt}}{|J_{opt}|}\,[\%]. $$

J_opt=0이면 절대차 사용. BKS만 있는 경우 g_BKS로 별도 명명, 음수면 새로운 상계 후보이지 자동 최적성 증명이 아니다. [정의/도출]

### 4.2 BOM에 대한 독립 보존과 정지 원인

[제안] Quetschlich 데이터의 기간별 재고 및 제품 구조로 생산·운송 보존 검사를 별도 구현한다. p 노드, i 품목, t 시점, b 배치; 단위가 호환되는 품목별로

$$ I_{p,i,t+1}=I_{p,i,t}+A_{p,i,t}-O_{p,i,t}+Y_{p,i,t}-\sum_b B_{b,i}N_{p,b,t}. $$

A/O는 수송 입고·출고 [개/tick], Y는 해당 틱 생산 완료량 [개/tick], B_bi는 배치당 부품 소요량 [개/배치], N은 시작 배치수 [배치/tick]. 폐기/손실이 있는 모델은 별도 항으로 기록한다. 재고가 모두 충족하고 설비·수요·작지 조건까지 충족할 때만 배치를 시작한다. WIP 및 in-transit·허브 재고도 포함한 상태 검산이 필요하다. 관련 공개 데이터 https://doi.org/10.17632/pr3sdy5vp3.1 ; 생산·운송 통합 논문 https://doi.org/10.1016/j.ejor.2020.08.005 .

이는 원논문을 그대로 옮긴 식이 아닌 TAKT 어댑터 검증식이다. 한 가지 BOM 부품에 대해 재고가 충분해졌더라도 다른 필수 부품이 부족하면 정지 감소로 계산하지 않는다. 공개 자료가 생산 미시 스케줄을 제공하지 않으면 합성 스케줄을 별도 라벨로 부여한다.

### 4.3 세 방식 선택의 측정 가능한 경계

[도출] 동일 상태 s_t, 같은 외생 시나리오 ω에서 방식 a의 전체 추가비용을

$$ J_a(\omega)=C_{drive,a}+C_{wait,a}+C_{transfer,a}+C_{inventory,a}+C_{stop,a}+C_{late,a}+C_{other,a} $$

로 기록한다(항목 간 중복 제외, 모든 값 CU). 비교 방식 b에 대해

$$ \Delta_{a,b}(x)=E[J_a-J_b\mid x],\qquad
x=(\rho_F,s,u,\ell,v,Q,\ldots). $$

ρ_F는 허브 흐름 밀도, s는 도크 용량 여유, u는 적재율, ℓ은 부품 소진까지의 시간 여유 [tick], v는 운송/도착 변동성 지표, Q는 차량/도크/허브 용량의 명시된 벡터. Δ<0이면 조건 x에서 a가 비용 우위; 서비스 제약도 만족해야 한다. ρ_F와 s의 원본 합성 조건은 CDSP https://doi.org/10.17632/jvjs9rs3t8.1 , 적재/시간창·군집의 분리 수준은 SPIDER https://doi.org/10.1038/s41597-026-08343-4 , 불확실 도착 재현 설계는 SimHGS https://github.com/INFORMSJoC/2025.1515 에서 얻는다.

특정 축 z에서 다른 x를 고정하여 Δ=0이 되는 구간을 전환 경계로 기록한다. 여러 번 교차하거나 단조성이 성립하지 않으면 단일 임계값을 선언하지 않는다. 범위 밖 외삽 금지. Δ의 표본 평균과 신뢰구간이 0을 걸치면 '불확정'. 이는 합성/시뮬레이션에서 도출하는 조건부 전환값이지 실증 임계값은 아니다.

## 5. (d) 확률적 도착·동적 의사결정 재현 패키지와 대회

### 5.1 SimHGS — 허브 불확실성 재현의 최우선 후보

Wei Yang, Yang Wang, Jin-Kao Hao, Ada Che, Abraham P. Punnen (2026, 저자 코드 인용 기준), INFORMS Journal on Computing, “A Simheuristic for the Cross-Docking Scheduling Problem under Uncertain Truck Arrival Times”. 논문 https://doi.org/10.1287/ijoc.2025.1515 ; 아카이브 DOI https://doi.org/10.1287/ijoc.2025.1515.cd ; 저장소 https://github.com/INFORMSJoC/2025.1515 ; README https://github.com/INFORMSJoC/2025.1515/blob/main/README.md ; 개발판 https://github.com/yangwei-nwpu/SCDSP .

GitHub 플러그인으로 아카이브 README 전문을 확인했다.

| 항목 | 내용 |
|---|---|
| 접근/권리 | git clone 또는 ZIP; MIT, HGS의 기존 MIT 저작권 고지 보존 |
| 규모 | 72개, 세 집합마다 24 규모. 압축 총크기 not found |
| A/M | 흐름 밀도 0.3 |
| B/MD | 흐름 밀도 1.0 |
| C/X | 높은 흐름 밀도 및 더 집중된 차량 도착 |
| 내용 | C++14 solver, instances, 비교군 원시 결과, 분석 notebook, 수정 전후 provenance, 문서/부록 |
| 실행환경 | GCC 10.2.0 -O3, 논문 단일 Xeon Gold 6226R core, Linux; 분석 Python/Jupyter 및 R |
| 반복 | 방법×인스턴스 10 독립 실행; 후보 재평가 1,000 시나리오; 최종 표본외 평가 20,000 시나리오 |

출처: https://github.com/INFORMSJoC/2025.1515/blob/main/README.md . 위 수는 저자 계산실험 설계로, 실제 공장 운영 시드 수/변동성의 보편 기준이 아니다.

저자 제공 실행 예(미실행):

```sh
git clone https://github.com/INFORMSJoC/2025.1515.git
cd 2025.1515
g++ -O3 -std=c++14 src/*.cpp -o simhgs
mkdir -p Instances/SCDSP result/SimHGS result/DetHGS
cp instances/*.txt Instances/SCDSP/
./simhgs -Ins TDSP10_3_10_3_M -t 1800 -seed 1
```

**재현성의 함정:** 기본 실행 1,800초는 TAKT 실시간 제약의 증거가 아니다. README에 일부 비교군/민감도 실험은 main.cpp에서 호출을 선택하여 다시 컴파일해야 한다고 명시한다. CPLEX 22.1.0은 별도의 결정론적 MILP 비교군에 사용되었으나 SimHGS 자체의 C++ 컴파일에는 필요 없다. 실행 경로가 코드에 설정되어 있으므로 아카이브의 대소문자/폴더 경로를 보존한다. 원본 도착분포 수치와 목적식의 정확한 단위는 instances/README와 부록을 읽고 확인해야 한다; 이번 조사에서 세부 계수/공식 errata는 not found. 독립 재빌드/재현 성공 여부도 not found.

**검증 가능:** 집하와 출고의 동기화, 도착 불확실성 하의 고정 스케줄, 평균 성능과 표본외 성능의 차이, 후보 비교와 시나리오 평가의 분리. **검증 불가:** 공장 전체 정지 위험·운송 비용·차량 법규·다계층 BOM은 별도. SimHGS의 저자 벤치마크 목적값을 TAKT의 정지 포함 총비용으로 간주하지 않는다.

### 5.2 EURO Meets NeurIPS 2022 VRP — 정보 누수 검사

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220:35–49. https://proceedings.mlr.press/v220/kool23a.html ; 주관 페이지 https://euro-neurips-vrp-2022.challenges.ortec.com/ ; 실행 저장소 https://github.com/ortec/euro-neurips-vrp-2022-quickstart .

[실제 기반 벤치마크/재현] ORTEC 제공 경로 데이터로 정적 VRPTW 및 당일 순차 공개되는 동적 주문을 풀게 했다. 50팀 이상이 13주간 참가했다. 공식 코드에는 controller.py, environment.py, HGS-VRPTW baseline, 정적·동적 평가 및 대회 결과가 있다.

- 라이선스: 코드 MIT, **인스턴스 CC BY-NC 4.0**, 상업적 이용 제한. https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/LICENSE ; 데이터 상업 이용 허락 없이는 상업용 TAKT의 데이터 자산으로 편입하지 않는다.
- 획득: 위 저장소를 clone하고 instances/ 확인. README 예시 파일 ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt. 전체 공개 파일 수와 ZIP 바이트 크기: not found.
- 알려진 기준안: greedy(현재 알려진 요청 모두 배차), lazy(지금 보내야 할 요청만), random(필수는 보내고 나머지는 확률적으로 선택). hindsight oracle은 미래를 알고 푸는 비교 참고이지 합법적인 동적 정책이 아니라고 주관자가 경고한다.

공식 실행 예(README 확인, 실행하지 않음):

```sh
git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
cd euro-neurips-vrp-2022-quickstart
# Python 3.8+ 가상환경과 C++ 컴파일러 준비 후
./install.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh
python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 --static -- ./run.sh
```

코드의 오래된 의존성 및 호환성은 설치 전 확인 필요; 실제 빌드 결함/공식 errata not found. 평가 기준과 대회 시간예산은 당시 규칙으로 고정한다. 검증 가능: 미래 요청 은폐, 정보 공개와 차량 출발의 관계, 온라인/오프라인 해 분리, 공통 채점과 시간예산. 불가: 실제 자동차 inbound 부품별 BOM·허브 환적·생산 정지 단가. 배송 데이터의 방향을 뒤집는 것만으로 실제 OEM 수집 자료가 되지는 않는다.

### 5.3 경로 거리 및 시간의 외부 계산 도구 — Valhalla

Valhalla 프로젝트, 오픈소스 라우팅 엔진 https://github.com/valhalla/valhalla ; truck costing 공식 문서 https://github.com/valhalla/valhalla/blob/master/docs/docs/api/route/api-reference.md ; OpenStreetMap 권리 https://www.openstreetmap.org/copyright .

- 코드 MIT; 도로 데이터는 OSM ODbL. 라이선스 및 출처 표시·파생 DB 공유 조건은 별도 확인. 프로젝트 전체 바이너리/지도 크기는 지역과 스냅샷별로 다르며 고정값 not found.
- 접근: GitHub 소스 및 공식 빌드 안내, 버전 지정 OSM 추출본을 확보하여 도로 타일 생성. 차량 제한을 입력하는 truck costing에는 높이·폭·축하중·중량·HGV 접근 등의 조건이 문서화되어 있다.
- 검증 가능: 판의 도로 거리·우회·대칭성 가정과 도로 접근 제약을 실제 지리 자료 기반으로 비교. 모티프 공장의 정확한 물류 출입구 좌표·내부 사유 도로는 따로 확인해야 한다.
- 한계: OSM에 없거나 잘못된 제한을 보완하지 못하며 실제 도로 혼잡 및 주차/도크 대기·운전자의 누적 노동시간의 관측치가 아니다. 문서에는 truck route 선호가 지정 경로 포함을 보장하지 않으며 HGV 접근 페널티 조정에 따라 금지 도로가 후보가 될 수 있다고 명시된다. 기본값을 법규 준수 보장으로 해석하지 않는다.
- [제안] 모든 제한을 같은 값으로 둔 차량 유형별 행렬을 해시 고정하고, 도로 비용/ETA와 실제 운송 지연은 다른 모델로 처리한다. 실제 경로 검증이 없는 현재 결함 건수: not found.

### 5.4 실제 배송 문제의 재현형 비교 — Routific (보조/비상업)

공식 프로젝트 https://github.com/routific/route-quality-benchmark . [업체 자체 공개] README는 비식별 실제 배송 문제, 고정된 OSRM 여행시간 행렬, Docker 기반 공개 솔버 runner 및 재계산 가능한 평가 규칙을 제공한다고 설명한다. 데이터 CC BY-NC 4.0, 코드 Apache-2.0, OSM 기여 표시 필요. 전체 인스턴스 수·파일 크기·독립 학술 평가: not found. 위치는 geomasking으로 실제 위치가 아니고 주소 제거. 업체 자체 v3 엔진은 저장소에서 실행 불가능하고 게시된 결과를 그대로 사용하게 되므로 모든 팔을 완전히 독립 재현할 수 없다는 명시적 한계가 있다. TAKT에는 동일 행렬을 모든 후보에 제공하고 채점기를 별도화하는 구조만 참고한다. 차량/공장 부품의 실측 자료로 사용하지 않으며 데이터 상업 편입 금지.

## 6. (c) 실제 교통·물동량 자료로 보완하되 임계치로 오용하지 않기

### 6.1 미국 BTS Freight Mobility Initiative: 집계 분위수

미국 교통부 Bureau of Transportation Statistics, FMI, https://www.bts.gov/freight-mobility-initiative ; 최초 2025 발표 https://www.bts.gov/newsroom/bts-unveils-new-statistical-program-trucking-and-freight-mobility .

[공개 관측 집계] 2026-11-19 공식 설명 기준, 원시 기반은 2018년 이후 약 30만 고유 tractor, 5천억 행 이상 GPS 처리자료이며 raw ping 접근은 미국 연방기관 직원 및 지정 계약자 등으로 제한된다. 무료 공개되는 것은 비식별 승인 집계 제품이다. 2018–2025 county pair 이동시간 집계 다운로드, 2023년 364만 pair, 2025년 335만 pair(공식 표). 첫 공개 지표는 county 간 이동시간 Q25/median/Q75와 관측 횟수 구간이다. 공개 제품의 별도 SPDX/CC 라이선스: not found, 해당 페이지의 공개 이용 및 재배포 조건 확인 필요. 원자료는 ATRI/공급자 권리로 보호되며 공개 자료인 양 복제해서는 안 된다.

**공식 한계:** 연결 횟수 100 미만 pair 제외, 횟수는 큰 구간으로 비식별화; 장거리 대형 fleet truck 과대표집, 단거리 drayage 과소대표집. GPS 시각도 대부분 1–5분 간격이라는 설명이며 개별 30초 트럭 이벤트는 공개되어 있지 않다. 출처: https://www.bts.gov/freight-mobility-initiative .

[제안] Spartanburg 모티프 판에서 장거리 county pair의 중위수와 사분위 범위를 느슨한 외부 확인으로 사용할 수 있다. 동일 원인/조건의 표본에 대해 IQR=Q75−Q25 [원본 시간 단위], IQR/median은 무차원 분산 대용 지표다. 세 분위수만으로 CV, Q95, 꼬리 확률, 교통과 도크 지연의 분리, 동일 차량의 연속 구간 상관을 확정하지 않는다. 실제 적재 차량의 물류 경로, OEM 출입구별 정체, 타 국가 판의 지연 분포: not found.

### 6.2 미국 FAF6: 물동량 구조 확인

BTS/FHWA Freight Analysis Framework, FAF6 (2022 기준, 2026 공개), https://www.bts.gov/faf ; https://ops.fhwa.dot.gov/freight/freight_analysis/faf/index.htm .

[공개 추정 집계] 지역 O-D×품목군×수송수단별 중량·가치 추정치. 42개 품목군, 2022년 기준, 중량 천 ton 및 가치 2022년 불변가격 백만 USD. 지역 데이터 CSV 20 MB, MS Access 34 MB; 주 단위 CSV 7 MB, Access 11 MB(공식 표시). 접근 무료 다운로드/공식 tabulation tool. 파일별 명시적 라이선스: not found. 모형 추정치이며 주문 원장/공급사 물류 실측이 아니다. 사용자가 지정한 Spartanburg 공장의 부품 단위 물동량 및 차량 적재량으로 환산할 계수는 not found. 지역 구조가 극단적으로 비현실적인지 확인하는 용도에 제한한다.

### 6.3 숫자의 지위: 실증·모형·생성 설정 구분

| 이번에 새로 확인된 수치 | 성격 | 직접 이전 가능 범위 | 출처 |
|---|---|---|---|
| 자동차 생산망 12 노드, 11 연결, 28,049 제품, 14일 | 산업 사례 공개 계획 입력 | 원본 구조 재현, TAKT 모형 어댑터 | https://doi.org/10.17632/pr3sdy5vp3.1 |
| 25/35/50/75% 밀도, 5–30% 도크 용량 여유 | CDSP 합성 설계 | 허브 스트레스 축, 실측 임계값 아님 | https://doi.org/10.17632/jvjs9rs3t8.1 |
| 0.3/1.0 흐름 밀도, 집중 도착 | SimHGS 합성 설계 | 고정 스케줄의 변동성 민감도 | https://github.com/INFORMSJoC/2025.1515 |
| 62/70 최적성 | Baals 등의 계산 결과 | 알고리즘 비교, 특송 채택 비율 아님 | https://doi.org/10.1287/trsc.2025.0189 |
| 최대 15 요청 최적성 / 401 정점 | Souza 등의 계산 환경 | 작은 exact test 및 큰 성능 시험 동기 | https://doi.org/10.1016/j.asoc.2024.111744 |
| county pair별 Q25/Q50/Q75 | 실제 GPS 기반 비식별 집계 | 조건부 장거리 시간 보정 | https://www.bts.gov/freight-mobility-initiative |
| 세 방식의 보편적 비용/정지 손익분기 거리, 빈도, 적재율 | not found | 직접 이전 금지 | 기존 보고서와 본 조사 |

**확립된 사실:** 외부 자료의 범위와 라이선스가 확인되면 해당 범위의 재현 검증에 이용할 수 있다. 자료가 합성일 경우 알고리즘/회계 검증이지 현장 검증이 아니다. **관행/제안:** 외부 원본과 TAKT 확장을 분리하고 독립 채점기를 두는 구조. **미확립:** 특정 방식의 현장 비용·정지 위험 우위와 수치 임계치. 기존 보고서의 사례별 임계치는 원자료 재현 패키지를 확보하지 못한 한 현장 사례값으로만 유지한다.

## 7. (e) TAKT 재현 시험 — 공개 인스턴스부터 독립 확인판까지

### 7.1 4단계 계층적 검증

[제안] 기존 Q117의 혼합 정책 및 시드 짝 비교를 반복 제안하는 대신, 어떤 외부 증거로 어떤 코드를 반증할 수 있는지 명시한다.

| 단계 | 고정 입력 | 비교 기준/대안 | 합격 기준 | 반증 |
|---|---|---|---|---|
| L0 데이터 무결성 | 버전 고정 원본, SHA-256 | 원본 파서/독립 요약 및 변환 결과 | 필드/단위/키/수량/결측 명세 일치 | 원본 임의 보간, 누락, 단위 혼동 |
| L1 운송·재고 | DIMACS 소형의 공개 feasible/infeasible, Flynn 4주문 소형, 기존 DTU | 원본 checker/작은 exact enumeration vs 엔진 호환 모드 | 같은 경로·재고 점수, 동일 제약, 불가능 판은 불가능 | 목적값 불일치, 유령화물, 중복, infeasible 통과 |
| L2 허브·온라인 | CDSP/SimHGS 및 허락된 동적 인스턴스 | fixed schedule / greedy·lazy vs 후보 방식 | 동일 입력·시간예산·시나리오·정보 공개, 원본 단위 채점 | 미래 누수, 도크 용량 위반, 잘못된 환적 |
| L3 생산·정지 | Quetschlich 실산업 구조 + 별도 합성 수송 확장; TAKT 판 | 봉인 현행 vs D/M/X/MX 선택 후보 | BOM·재고·작지·법규·정지 비용 등 판정 계약 충족 | 비용이 미완료 은닉·무료 환적·재고 고갈로만 감소 |

근거: https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing ; https://doi.org/10.5258/SOTON/D2926 ; https://doi.org/10.11583/dtu.11786763.v1 ; https://doi.org/10.17632/jvjs9rs3t8.1 ; https://github.com/INFORMSJoC/2025.1515 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://doi.org/10.17632/pr3sdy5vp3.1 .

L1 exact enumeration은 작은 후보공간에서만 최적 인증한다. 외부 BKS를 이겼다는 이유로 원본 규칙 위반을 허용하지 않는다. L2 공개 데이터가 비상업/권리 불명인 경우 별도 허락된 연구 환경 또는 같은 규칙을 독립 생성한 synthetic fixture로 대체한다.

### 7.2 원본 보존·분할·기준안

권고하는 데이터 분할(사전등록 전 제안):

- DIMACS: 소형 3기간 feasible로 개발, 6기간 소형 및 240개 대형으로 별도 확인, 명시된 infeasible 2개는 항상 부정시험. 유사 인스턴스 파생본은 함께 묶어 train/test 중복 여부를 기록한다. 독립 시험 목록 확정 전 개발자에게 답안을 노출하지 않는다.
- Flynn: 소형의 넓은 시간창으로 개발, 좁은 시간창 및 다허브/대규모로 확인. 파일명/해시를 실제 원본을 읽은 뒤 고정한다. 원본 내 정확한 그룹별 개수는 not found.
- SimHGS: A 집합 개발, B 및 C를 보지 않고 설정 고정 후 검증. A와 B/C의 규모를 매칭해 규모 효과와 도착·흐름 효과를 분리한다. 동일 시나리오 재평가와 독립 out-of-sample을 구분한다.
- 자동차 공개 생산망: 이 자료 자체는 단 하나의 망이다. 원본으로 구조 검증만 하고 임의로 분할한 일자를 독립 OEM으로 부르지 않는다.
- TAKT: Leipzig/Regensburg·Škoda 개발, Toyota Mikawa·BMW Spartanburg 확인, Hyundai Asan 추가 확인. 기존 보고서와 동일한 분할 제안이나, 본 연구의 차이는 외부 benchmark를 선행 gate로 추가한다는 것이다. 실제로 이 판들이 이전에 튜닝에 쓰였는지 not found. 이미 사용한 판/시드는 held-out이라 부르지 말고 새로운 외생 사건·미사용 구간 또는 새 판을 사전 확정한다.

원본의 실제 instance 이름/해시를 본 조사에서 다운로드해 생성하지 않았으므로 not found. 이 계획은 수행 결과가 아니다.

TAKT 정책 비교 팔: B0 현행 봉인 baseline, B1 직송, B2 정기 밀크런, B3 크로스도킹, B4 혼합(예측 도착 여유와 비용, 도크 한도 기반), B5 혼합에서 정지 위험 항을 제외한 ablation. 공통 차량·초기재고·수요·허브 존재·생산능력·긴급 구제 비용을 고정. B1–B3의 구조상 불가 요청은 미처리량으로 집계, 공짜 대체 금지. 허브가 없는 기존 판은 X를 N/A 또는 공통 허브 합성 실험으로 분리한다. 기존 Q117의 판정 계약이 우선이며 비용/OTIF/정지 허용 마진의 구체 값은 not found.

### 7.3 외부 데이터 조합은 synthetic composite로만

예: 자동차 BOM 구조·수요는 Quetschlich V1, 도로 행렬은 Valhalla, 도크 흐름 밀도와 여유 축은 CDSP, 확률 도착 평가는 SimHGS의 방법을 빌린다. 각 값은 별개 자료 원천이므로 동일 OEM·동일 날짜에서 측정됐다는 주장 금지. 원래 자료에 없는 허브 배치, 도착분포, 작지 발행 규칙, 운행 요율, 가공 시간은 반드시 "assumed/synthetic"으로 표기한다.

[제안] source_kind={observed_aggregate, industry_case, synthetic, estimated, assumption, internal}와 field_source_url 및 원본 sheet/row/id를 함께 저장한다. 도로 행렬과 합성 속도/지연의 원천도 분리한다. 실측 계수가 없는 구간을 0으로 넣는 것은 결측치 처리로 인정하지 않는다.

### 7.4 비용·라인 정지 위험·기말 편향

프로젝트 내부 브리프에 따르면 Leipzig H=24,780 tick, tick=30초(약 8.6일). 정지·지각 비용 비중은 내부 잠정값이며 외부 산업 비율로 쓰지 않는다. 내부 브리프 공개 URL: not found. 기존 보고서 참조 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q117/webgpt.md .

[도출] 수요가 있고 자재 부족으로 배치 시작 불가한 조건을 기존 구현과 합의된 관측 정의대로 z_pt∈{0,1}로 계측한다. 지각 비용은 완료 시 한 번 청구하는 원장과, H까지 누적 지각의 독립 원장을 같이 확인한다. 원장을 조용히 바꾸지 않는다.

$$ C_{stop}=\sum_{t=0}^{H-1}\sum_p g_pz_{pt},\qquad S=\sum_{t=0}^{H-1}\sum_p z_{pt}. $$

g_p [CU/tick], S [plant-ticks]. stop risk는 독립 시드에서 S>0 발생 비율, 정지 시간·최악 사례와 별도 보고한다.

$$ C_{late,close}=\sum_{j:c_j\le H}q_j\rho_j[c_j-d_j]_+,\qquad
C_{late,accr}=\sum_{j:r_j\le H}q_j\rho_j[\min(c_j,H)-d_j]_+. $$

c_j=∞ (미완료), release r_j, due d_j, q_j [개], ρ_j [CU/(개·tick)], [x]_+=max(0,x); 초기 연체 이월은 공통 시작 시점 누적분을 별도 처리. H까지 발생한 지각량만 계상하고 미래 완료 손실은 추정하지 않는다. 기존 비용에서 close 항을 빼고 accr 항으로 대체한 보조 총비용 J*를 산출한다. 이 수식은 사용자 장부 정의 및 기존 보고서의 도출을 이용한 회계 검사이며 공개 VRP 데이터에서 검증된 정지 비용 계수가 아니다.

$$ OTIF_H=\frac{\sum_{j:0\le d_j<H}\mathbf1(c_j\le d_j)}{\#\{j:0\le d_j<H\}}. $$

분모 0이면 NA. 사용자의 작지 정시 완료율이지 배송 주문 OTIF와 동일하지 않다. 외생 작지 코호트 및 경계 규칙을 팔 간 통일. 미완료 작업과 재고·차량 내 재료·허브 내 잔량은 별도 관측한다. 원본 IRP와의 차이: 원본 IRP는 재고 하한 위반 자체를 infeasible로 다룬다. TAKT는 자재 부족 시 정지 비용 및 작업 지연이 발생할 수 있다. 그러므로 호환 모드와 생산 확장 모드의 목적값을 섞지 않는다.

### 7.5 독립 시나리오 및 전환 경계 반증

[제안] SimHGS의 후보 비교와 별도 out-of-sample 구조를 가져오되 1,000/20,000 시나리오를 그대로 요구하지 않는다. TAKT 비용으로 필요한 수를 개발 분산과 사전 판정 계약으로 산정한다.

동일 seed pair에서도 정책에 따라 난수 호출 횟수가 달라질 수 있다. 독립 외생 이벤트 tape 또는 사건 종류/개체/시간 키를 고정하고, 정책 난수는 별도. 시드 s에서 B4와 B0 차이를 D_s=J*_{B4,s}−J*_{B0,s} [CU]로 기록한다.

$$ \bar D=\frac1n\sum_sD_s,\quad SE=\sqrt{\frac{\sum_s(D_s-\bar D)^2}{n(n-1)}},\quad CI=\bar D\pm t_{0.975,n-1}SE. $$

독립 시드 쌍과 적절한 평균차 분포 근사 전제. 조건별 평균차 신뢰구간과 정시율 percentage point 차이, S 차이를 함께 기록. 틱을 독립 표본으로 세지 않는다. 공통난수 방법론 원출처 Paul Glasserman, David D. Yao (1992), Management Science 38(6), 884–908, https://doi.org/10.1287/mnsc.38.6.884 (선행 보고서에서 사용한 방법). 외부 재현의 설계 출처: https://github.com/INFORMSJoC/2025.1515 .

임계치 연구의 절차:

1. CDSP 밀도·여유, Flynn 넓은/좁은 시간창, SPIDER 군집·용량 수준, SimHGS 도착 집중 조건에서 일부 조합을 사전 지정.
2. 각 축의 원본 단위 그대로 L1/L2 검증; TAKT로 옮길 때 단위/환경 mapping 별도 문서화.
3. 같은 외생 테이프에서 D/M/X/MX 차이를 쌍으로 평가.
4. 우위 영역을 비용 차이와 정지·OTIF 마진으로 분류하고 held-out에서 재확인. 복수 비교는 사전 지정한 주 비교와 탐색 결과를 분리.
5. 후보 간 부호 전환이 명료하면 인접 시험 수준으로 bracket 표시; 그 사이 단일 수치는 추가 검증 전 not found. 표본 수를 늘려 경계 불확실성을 줄이되 확인 자료에서 임계값을 재학습하면 새 확인 세트를 준비한다.

반증 조건: (i) 원본 checker와 불일치, (ii) 시간창·환적 인과·BOM 보존 위반, (iii) 정보 공개 이전의 주문 이용, (iv) 외부 도크 벤치마크에서 혼잡이 사라지는 구현 오류, (v) held-out의 비용 악화 또는 판정 계약 위반, (vi) 절감 효과가 미완료 지각 누락이나 공짜 허브에서만 발생, (vii) B4가 B5/현행보다 실용적으로 우세하다는 근거가 없어 복잡도 증가를 정당화하지 못함. 우위 신뢰구간이 0을 걸칠 경우는 불확정이지 반증 확정은 아니다. 합성 데이터에서의 실패가 원 연구의 실제 사례를 반증하는 것은 아니다.

### 7.6 재현 저장 형식 및 수용 시험

[제안] 연구 라이브러리에 아래 논리적 파일을 두되, 이 보고서에서는 실제 코드 또는 다른 파일을 생성하지 않는다.

| 논리 산출물 | 필드/내용 |
|---|---|
| evidence manifest | dataset_id, DOI, URL, version, retrieved_at, SHA-256, file size, license, citation, known defects, source_kind, access restrictions |
| mapping manifest | source column/row/units, target field/units, conversion, rounding, missing handling, assumption, original ID |
| benchmark run | instance hash, solver commit, compiler/Python version, CPU/thread limit, wall/iteration limit, seeds, policy and revealed state |
| independent checker | route feasibility, pickup/delivery precedence, door intervals, quantity conservation, inventory and native objective, violations |
| TAKT event tape | known_at, order release, demand, travel/dock shock, event stream hash; policy-specific events separate |
| paired result | seed, source case, baseline/candidate, native score (if defined), C_stop, C_late_close/accr, J*, OTIF numerator/denominator, S, terminal backlog, violations |
| transfer verdict | verified layer, unverified layer, failed instances, confidence interval, acceptance/hold/reject, reasons |

최소 부정시험의 설계(수치는 합성 fixture, 실측치 아님):

- IRP 공식 불가능 인스턴스를 성공으로 반환하면 실패.
- 두 주문이 6개/4개로 분할되었는데 총 11개가 배송되면 실패. 허브에 남은 물량과 운송 중 물량까지 보존해야 한다.
- 하역 완료보다 출고 적재가 먼저 시작하거나, 같은 도크의 동시 서비스가 한도를 초과하면 실패.
- 같은 현재 상태에 미공개 미래 주문만 바꿨을 때 지금 배차가 달라지면 정보 누수로 실패(정책 내부 난수 고정).
- 모든 부품이 필요한 배치에서 부품 A만 공급하고 B가 부족한데 정지 제거 이득을 기록하면 실패.
- q=5, due=90, H=100, ρ=2인 완료/미완료 작지의 H까지 누적 지각 비용은 동일 100 CU여야 한다. 단위·경계가 같을 때의 독립 계산값.
- 원본 평가에서 비용값이 같더라도 TAKT 확장 평가에서 운송비와 정지가 다른 경우 이를 분리 기록한다. 외부 점수 동등이 전체 물류 정책 우위로 자동 승격되면 실패.

## 8. 미확인 항목 및 조사 한계

| 필요 증거 | 결과 |
|---|---|
| 지정 5개 지역 OEM의 D/M/X별 실제 주문·차량·부품·생산 정지 사건 결합 원장 | not found |
| 공통 정지단가/환적 단가/실제 공급처별 적재·거리 전환 임계치 | not found |
| 국내·일본·유럽의 지정 공장별 공개 원시 truck dwell 및 30초 시간 분포 | not found |
| ALNS-RFE 저자/정식 논문 서지, 명시적 라이선스, XLSX→JSON 완전 재현 경로 | not found |
| Baals 70개 인스턴스의 원본 파일 다운로드 및 코드 권리 | not found |
| Souza VRPCDSD 공개 주장에 대응하는 직접 다운로드·라이선스 | not found |
| SPIDER Zenodo 원본 파일의 직접 열람과 바이트 수 | not found; 코드 README의 라이선스 확인까지만 |
| Flynn 배송지 수 표기의 정확한 숫자, 독립 checker 및 최적해 목록 | not found |
| DIMACS 데이터와 checker 재배포 라이선스, BKS 누락 부분의 정답 | not found |
| 다단계 자동차 XLSB 바이너리 내용, CDSP/SimHGS 파일 자체의 전체 오류 목록 | not found; 공식 메타데이터·README 열람에 한정 |
| TAKT의 미사용 시드 및 실제 판정 계약 마진, 외부 자료 통합 실험 결과 | not found; 본 보고서의 설정은 제안 |

본 보고서는 외부 자료의 공개 페이지 및 코드 설명을 확인한 조사다. DOI 또는 출판사 원문 접근이 막힌 일부 항목은 출판사 초록/기관 서지와 저자 README를 이용했다. ZIP 및 스프레드시트 바이너리를 내려받아 검사하지 않았고, 외부 solver와 TAKT를 빌드/실행하지 않았다. 명시적 오픈 라이선스가 없는 파일을 오픈소스로 판정하지 않았으며, 확인되지 않은 원자료의 숫자를 추정하지 않았다. 벤치마크 우선순위 및 합성 변환/분할/평가 계약은 사용자 확정 없이 설정한 연구 설계 선택이다. 기존 Q117 일반 조사 보고서와 본 추가 보고서를 함께 읽되, 서로 다른 자료의 수치를 합산하거나 한 연구의 동일 관측으로 해석하지 않는다.

## 9. 이 시각에서 TAKT의 결정이 달라지는 점 → 지원 근거

| TAKT의 결정 또는 변경 | 지원 출처 URL |
|---|---|
| 자동차 현실성을 주장하기 전 다단계 BOM·재고·수송 어댑터를 실제 산업 사례 공개 자료로 검증 | https://doi.org/10.17632/pr3sdy5vp3.1 ; https://doi.org/10.1016/j.ejor.2020.08.005 |
| 운송/재고 목적값의 외부 checker gate 추가; 알려진 불가능 사례와 반올림 불일치를 먼저 확인 | https://dimacs.rutgers.edu/programs/implementation-challenges/vehicle-routing/implementation-challenge-vehicle-routing/inventory-routing |
| 다허브·분할 배송에 대한 수량/시간창 검증을 CC0 250개 자료로 확장 | https://doi.org/10.5258/SOTON/D2926 |
| 도크 밀도·용량 여유 및 도착 집중도를 독립 시험축으로 사용하고 실측 임계치와 구별 | https://doi.org/10.17632/jvjs9rs3t8.1 ; https://github.com/INFORMSJoC/2025.1515 |
| 미래 주문 은폐 및 동적 baseline·oracle 분리를 실행 계약에 추가; 비상업 데이터는 별도 관리 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://proceedings.mlr.press/v220/kool23a.html |
| 정기 밀크런의 정수 용기·반복 빈도·비례 부품을 추가 검증하되 라이선스 허가 전 ALNS-RFE 코드/자료 통합 보류 | https://github.com/xyz20260707/ALNS-RFE ; https://doi.org/10.1287/trsc.2025.0189 |
| 빈 용기 회수 및 군집/용량의 제어 실험; 원본 데이터 권리 재확인 | https://github.com/virus251/spider-benchmark ; https://doi.org/10.1038/s41597-026-08343-4 |
| 실제 지리와 장거리 이동시간 집계를 보조 교정에만 사용; OEM 라인 정지 증거로 오인 금지 | https://github.com/valhalla/valhalla ; https://www.bts.gov/freight-mobility-initiative ; https://www.bts.gov/faf |
| 최종 방식 선택은 동일 자원·종료 편향 보정·외생 사건 쌍·독립 확인판의 조건부 전환 경계로 판정 | https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q117/webgpt.md ; https://doi.org/10.1287/mnsc.38.6.884 ; https://github.com/INFORMSJoC/2025.1515 |
