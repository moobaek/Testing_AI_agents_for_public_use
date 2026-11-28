---
id: X029-webgpt-data
question_id: X029
domain: dispatch-loading
source: webgpt-data
title: 혼적의 하차 접근성과 적층 강도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #5 — 적재율과 축중만 만족하는 계획이 현장에서 재적재를 요구하거나 화물을 손상시키지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X029 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X029 추가 연구 — 공개 검증 자산으로 만드는 다중 정차 적재·하역 판정지

- 조사 기준일: 2026-11-28.
- 기존 총론: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X029/webgpt.md (master에서 GitHub 플러그인으로 읽음, 확인한 blob SHA: 2a68f36cbd4613ecc525250b1905f411b7967c90).
- 범위: 공개 데이터, 다운로드 가능한 인스턴스, 검증기, 솔버, 재현 패키지, 산업 대회 및 이 자료로부터 만들 수 있는 재현 시험. 기존 총론의 일반 물리·법규·알고리즘 설명은 필요한 검증 계약만 남기고 반복하지 않는다.
- 방법: 사용자 지정 3개 출처, 저자와 기관의 원본 데이터 설명, 저장소 README와 LICENSE, 학술 논문 및 공식 대회 규칙을 일반 웹 검색으로 교차 확인했다. Deep Research는 사용하지 않았다.
- 가정: 프로젝트의 HU(handling unit, 개별 취급 단위), 트레일러, 견인차, 정차를 분리한다. 기본 시험 프로파일은 직교 강체 외형, 후면 단일문, 지정 방향의 직선 반출, 다른 정차 물품의 임시 반출·재배치 금지, 알려진 정차별 상·하차 목록이다. 물리 단위는 m·kg·N·Pa 또는 정수 mm로 명시한다. 시뮬레이터 내부 공장 및 차량 제원으로 외삽하지 않는다.
- 확인 수준: 웹에서 배포 페이지, 일부 원문과 코드 설명을 확인했다. 원시 압축파일 전체 다운로드·SHA256 계산·솔버 설치 및 실행·현장 랙 시험은 미수행이다. 미확인 값과 권한은 “not found”로 표시했다. 아래 합성 판정지 수치는 의도적으로 만든 시험 입력이며 실측값이 아니다.

## 0. 이 시각이 바꾸는 결론

**자동차 인바운드 물류의 재사용 기준 자료는 Q4RealBPP/BED-BPP 단독이 아니라 Renault ROADEF/EURO 2022 + 3L 계열의 검증 가능한 상세 해 + 자체 정차 반례여야 한다.** 가장 먼저 검증할 것은 적재율이 아니라 동일 화물의 정차별 실행 가능성이다.

| 우선순위 | 자료 | 우리 판에서 주로 검증할 것 | 배포처 |
|---|---|---|---|
| A | Renault ROADEF/EURO 2022 | 제조 포장, 스택 호환·중첩, 공급자/도크 순서, 차량 축하중, 입고 시간창 | https://roadef.org/challenge/2022/en/instances.php |
| A | Tamke 등 3L-CVRP 재현 패키지 | 지지 제약 유무에 따른 해의 변화, 정확 판정과 상세 해·로그, 잘못된 불가능 캐시 | https://github.com/felicze/3l-cvrp |
| A | PackingSolver boxstacks | 동일 밑면 스택·최대 상부질량·하역 그룹·축하중을 다룰 후보 생성기 | https://github.com/fontanf/packingsolver ; https://fontanf.github.io/packingsolver/boxstacks.html |
| A | Krebs 등 3L-VRPTW 및 SolutionValidator | 독립 판정과 정차별 검사, 축하중과 하중 전달 | https://doi.org/10.24352/UB.OVGU-2020-139 ; https://github.com/CorinnaKrebs/SolutionValidator |
| A/B | 3L-PDP, 3L-SPVRP-TW | 혼재 픽업/배송, 연속 상태 배치 불변성, 시간창·접근성 | https://doi.org/10.1016/j.ejor.2017.05.034 ; https://data.mendeley.com/datasets/pt8dydr77x/1 |
| B | Q4RealBPP | 작은 3D 기본 제약 및 제약 토글 회귀시험 | https://data.mendeley.com/datasets/y258s6d939/3 |
| B | BED-BPP | 상차 순서의 정보량, 팔레트 안정성 점수 및 공개 입력 포맷 | https://floriankagerer.github.io/dataset/ |
| 필수 자체 | 자동차 랙 정차별 양·음성 쌍 | 랙 포스트 하중, 접힘·맞물림, 하역 경로, 트레일러와 견인차 분리 | 아래 §7의 합성 설계; 공개 완전 실측 세트 not found |

등급은 프로젝트 우선순위 제안이지 외부 인증 점수가 아니다. 공개 논문에서 계산한 최적해와 실제 장비·운송 안전 인증은 별개다.

## 1. 증거의 등급과 사용 범위

| 구분 | 판정 기준 | 예 |
|---|---|---|
| 확립 | 가정이 고정된 수학적 판정 또는 원본에서 명시한 데이터/코드 특성 | 비겹침, 스택 높이, 정역학, 공개 LICENSE |
| 특정 모델에서 확인 | 논문·대회·저자 예제의 실제 정의 및 보고 결과 | 대회 축하중 검사 시점, PackingSolver의 88.3%/90.7% |
| 관행 | 특정 산업 대회 또는 저자 솔버가 채택한 구현 | 동일 밑면 스택, LIFO, 사전 계획 트럭 |
| 경합/조건부 | 선택된 제약의 보수성·타당성에 따라 결과가 달라짐 | 모든 밑면 지지 vs 모서리 지지, 단순 LIFO vs 장비 이동 경로, 상대 무게 vs 압축시험 |
| 제안 | 이 게임에서 새로 채택할 검증 계약과 합성 입력 | 정차 원자 동작 및 잔여 경로 검사, 불합격률 지표 |
| not found | 이번에 검색한 자료에서 해당 자료나 검증 결과를 확인하지 못함 | 지정 공장의 실제 랙 허용하중, 코드 라이선스 예외, 원시 파일 해시 |

공개 접근, 재실행 가능, 오픈소스, 상용 코드에 병합 가능은 다른 상태로 기록한다. 코드 LICENSE가 MIT라고 해서 별도로 배포하는 데이터나 독점 솔버까지 MIT라는 뜻은 아니다. 데이터와 소프트웨어를 독립된 자산으로 등록하고, 명시적 허가가 없는 것은 소스 이식·재배포하지 않는다는 프로젝트 정책을 권고한다. GPLv3 원문 https://www.gnu.org/licenses/gpl-3.0.html ; MIT 라이선스 설명 https://opensource.org/license/mit ; CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ .

## 2. 자동차 산업 대회 — Renault ROADEF/EURO 2022

### 2.1 이 자료를 첫 번째 산업 벤치마크로 올리는 이유

Alain Nguyen, Mohamed-Amine Khatouf, Christian Serrano (2022-08-29), Challenge EURO/ROADEF 2022: Truck loading, Version 1.6, 산업 대회 공식 문제 정의서. https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf . 주관자 페이지 https://roadef.org/challenge/2022/en/index.php . 공식 문제는 Renault 공급자의 자동차 부품 포장을 스택과 트럭에 배정하는 것이다. 문제 정의서의 큰 인스턴스 규모는 최대 물품 260,000개, 계획 트럭 5,000대, 7주 기간이다. 물품 입고 허용 시간창은 1–5일로 설명한다(§1, p.2). 이 숫자는 대회 설명에 있는 규모이지 현재 Renault 운영 현황 또는 TAKT 판의 입력 분포가 아니다.

| 자산 | 확보 방법 | 규모/내용 | 사용 권한·제약 |
|---|---|---|---|
| A, B, C1–C3, X1–X5 | 공식 인스턴스 페이지에서 압축파일 다운로드 | 10개 배포 그룹; 정확한 전체 개별 인스턴스 수·압축 해제 크기 not found | 데이터에 대한 명시적 재배포 라이선스 not found; 대회 참여 공개와 상용 사용 구분 |
| checker | 공식 페이지 및 Renault 저장소의 checker.zip/checker.tar.gz | Java 실행 환경, checker.sh 또는 checker.bat, instances.csv로 대상 경로 지정 | 공개 실행 도구; checker 내부 소스·라이선스 not found |
| visualizer | visualizer.zip 및 사용 설명서 | Windows 전용 실행 안내, 예제 입력과 예제 해 | 라이선스 not found |
| 성능 결과 | qualification/final/postchallenge | 집계 목적값과 순위, 제출된 상세 해 전체 공개 여부 not found | 목적값은 동일 버전 입력에만 비교 |
| 참가자 후속 논문 | Schulte & Wetzel (2025), EJOR 322(1), 105–120 | 할당과 적재를 분리한 2단계 matheuristic | 논문 공개, 해당 전체 솔버 코드·라이선스 not found |

출처: https://roadef.org/challenge/2022/en/instances.php ; https://github.com/renault-iaa/challenge-roadef-2022 ; https://roadef.org/challenge/2022/en/qualifresult.php ; https://roadef.org/challenge/2022/en/postchallenge.php ; https://doi.org/10.1016/j.ejor.2024.10.020 .

대회 정식 검증에는 입력 parameters/items/trucks와 출력 items/stacks/trucks의 경로를 인수로 전달하는 run.sh 인터페이스가 쓰인다. 예선의 실행 환경은 8 CPU, 32 GB RAM, CentOS 7이며 인스턴스별 제한시간에 중단한다. 따라서 과거 순위와 현재 PC의 실행 속도를 비교할 때 실행환경 차이를 명시해야 한다. 출처: https://roadef.org/challenge/2022/en/qualification.php . 2022–2024년 진행 일정은 https://roadef.org/challenge/2022/en/calendrier.php .

### 2.2 상차 전에 필요한 필드 — 실제 대회 스키마에서 추출할 최소 요구

아래 필드명과 제약은 공식 정의서 §2–3 기반으로 프로젝트에서 번역한 것이다. 실제 CSV 헤더 및 각 원시 단위는 압축파일을 받으면 다시 고정한다.

| 데이터 | 대회에 있는 정보 | 우리 HU/Trailer/Tractor/Stop에 적용 | 부족한 정보 |
|---|---|---|---|
| item | 외형 L,W,H, 질량, 품목, stackability code, 최대 적층 개수, 강제 방향, nesting height | PackageType 및 CargoUnit; 실물 자중·내용물 질량 별도 보존 | 포스트별 접촉강도·마찰·변형 데이터 |
| item의 출입고 | 공급자·공급자 도크·공장·공장 도크·입고 시간창 | pickup/delivery ID, 시간창, 하역 그룹 | 실제 도크별 장비와 이동경로 |
| truck | 내부 크기, 적재량, 비용, 계획 도착 시각, 취급 가능한 공급자·제품·도크 | TripTemplate과 Trailer를 별도 레코드로 분리 | 모든 정차 사이의 자유로운 경로·실시간 새 작업 |
| stacking | 동일 stackability code, 동일 공급자·공장·공급자 도크, 조건부 공장 도크 혼합, 최대 상부하중·밀도 | 랙 조합 허용표, 스택별 무게·외형·허용 단수 | 국소 하중·실제 재료 시험 |
| axle model | 견인차 자중·축 위치·결합 위치, 트레일러 자중·중심·차축·킹핀 | Tractor/Trailer 물리 ID와 coupling; HU는 별개 | 현장 실제 제원·국가별 인증 |
| solution | item→stack→truck 및 배치 좌표 | 상세 인증서와 해 대조 | 모든 개별 하역 동작의 swept geometry |

출처: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf (§2.1–2.3, §3.1, §3.3.4).

**重要한 모델 범위:** 트럭마다 하나의 목적 공장이 정해진 문제이고 공급자 및 공장 도크의 배치 순서가 입력된다. 자유로운 공장 간 순환 수거·배송 경로 자체를 최적화하는 완전한 3L-PDP와는 다르다. 규칙에는 공급자 도크나 일부 공장 도크의 순서 정보가 미지정될 수 있는 예외가 있다. 또한 축하중 W2는 도로 주행 구간마다 검사하지만, 동일 공장 내부의 도크 간 이동은 도로로 간주하지 않는다고 명시한다. 우리 판에서 공장 간 정차 후 재출발 검사와 도크 작업 안전의 별도 모델을 구현해야 한다. 출처: 같은 공식 정의서 §2.2, §3.3.3 P4, §3.3.4 W2: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf .

### 2.3 이 자료에서 가져올 식과 대조 항목

스택 s의 취급 단위 집합 I_s, 최하단 b_s, 물품 i의 외형 높이 h_i(m), 위에 올릴 때 줄어드는 중첩 높이 n_i(m), 질량 m_i(kg), 동일 밑면 A_s(m²)를 사용한다. 아래는 대회 §2.3의 관계를 단위를 명시하여 재표기한 것이다.

$$
H_s=\sum_{i\in I_s}h_i-\sum_{i\in I_s\setminus\{b_s\}}n_i,\qquad M_s=\sum_{i\in I_s}m_i,\qquad \rho_s=M_s/A_s.
$$

H_s는 실제 스택 높이(m), M_s는 총질량(kg), rho_s는 바닥면적당 질량(kg/m²)이다. rho_s와 압력(Pa)은 다른 단위이며 정적으로 변환하려면 g를 곱한다. 허용 높이 H_t, 밀도 한도 rho_t^max, 상부질량 한도 U_b(kg)를 선언하면 최소 검사식은

$$
H_s\le H_t,\quad \rho_s\le \rho_t^{max},\quad M_s-m_{b_s}\le U_{b_s}.
$$

이 마지막 식은 대회에서 최하단 품목에 주어진 상부 한도를 표현한다. TAKT는 각 HU와 접촉 패치에 대한 누적하중 한도를 별도로 검사할 수 있도록 일반화한다. 대회의 코드 조합 규칙과 최대 단수도 함께 적용해야 한다. 실제 빈 랙 nesting을 외형 AABB가 겹친다는 이유로 자동 불합격시키지 않으려면 승인된 포장 쌍·상대 위치에 대한 맞물림 모델이 필요하다. 반대로 승인 없는 겹침은 금지한다(제안). 근거: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf (§2.1, §2.3, §3.3.2).

대회 목적함수는 (공식 §3.2를 재기호화)

$$
\min Z=\alpha_T\sum_{t\in T_{\rm used}} c_t+
\alpha_I\sum_i c_i^{I}(d_i-a_i),\qquad e_i\le a_i\le d_i.
$$

t는 사용 트럭, c_t는 고정 운송비, c_i^I는 물품 i의 일당 조기 입고 비용, a_i는 도착일, e_i/d_i는 earliest/latest 일자, alpha_T/alpha_I는 목적 가중치. 초과 지연 비용을 상쇄하는 식이 아니라 허용 시간창 내의 조기 입고 비용이다. TAKT의 정지/지각 장부와 별개로 이 목적값을 외부 재현하는 어댑터를 둔다. 출처: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf .

### 2.4 견인차·트레일러·화물의 분리 및 단계별 검증

공식 문제 정의 W2를 독립 정역학 시험으로 활용한다. 트레일러 킹핀을 원점, 뒤쪽을 +xi, 뒤 차축 중심까지 거리 D(m), 트레일러 공차 질량 M_T(kg), 그 중심 xi_T(m), 각 HU의 중심 xi_i(m), 도로 구간 k에 적재 중인 집합 S_k라 한다. 수평면·준정적 조건의 질량 상당 반력은

$$
A_k={M_T\xi_T+\sum_{i\in S_k}m_i\xi_i\over D},\qquad
K_k=M_T+\sum_{i\in S_k}m_i-A_k .
$$

A_k는 트레일러 후축군, K_k는 킹핀의 질량 상당 반력(kg); 힘 N은 각각 g를 곱한다. 견인차 질량 M_C, 앞축부터 중심까지 c, 킹핀까지 f, 축간거리 B(모두 m)일 때

$$
R_k={M_C c+K_k f\over B},\qquad F_k=M_C+K_k-R_k.
$$

R_k는 견인차 구동축군, F_k는 앞축군의 질량 상당 반력(kg). 검사는 공차·개별 축 허용치·결합 허용치와 해당 모델에 맞는 하한 및 상한을 별도 입력한다. 빈 적재일 때 무게중심을 0으로 나누지 않고 위 모멘트 합 형태를 그대로 계산한다. 대회는 중간 및 뒤 축의 상한을 검사하므로, 앞축과 제5륜 한도, 실제 다축 분배 및 법규 전체를 다루는 검증 자료로 간주하지 않는다. 근거: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf §3.3.4, W1/W2; https://doi.org/10.1016/j.ejtl.2021.100043 (Krebs & Ehmke, 2021, EURO Journal on Transportation and Logistics 10, 100043).

따라서 어댑터의 출력은 차량 전체 적재중량 한 숫자가 아니라 (freight mass & moment, trailer tare & moment, coupling reaction, tractor tare & moment, axle reactions)로 분리한다. 축중량 정상이라고 랙의 지지나 하역이 정상인 것은 아니다.

### 2.5 알려진 범위 및 결함 기록

- 공식 문서 버전 1.6과 저장소의 PDF 및 checker 갱신본을 섞지 않고 해시를 고정해야 한다. 홈페이지가 최신 버전의 checker를 배포한다는 사실은 확인했으나 각 갱신의 수정 항목과 체크 프로그램 결함 목록은 not found. https://roadef.org/challenge/2022/en/instances.php ; https://github.com/renault-iaa/challenge-roadef-2022
- 규칙의 수식에는 PDF 텍스트 추출에서 스택 질량과 높이의 기호가 섞여 보이는 부분이 있었다. 공식 PDF p.4 페이지 이미지에서 질량은 질량의 합, 높이는 최하단을 제외한 중첩 높이를 빼는 식임을 대조했다. 이는 추출 오류이지 공식 규칙 오류라는 주장이 아니다. https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf
- 실제 랙 포스트별 힘·압축 파괴·동적 적재 시험, 개별 도크 취급 장비 경로·상하차 동영상, 지정 자동차 공장들의 동일 모델 대응 자료: not found. 대회 데이터의 industrial provenance가 각 레코드의 실측 물성을 보증하지 않는다.
- 대회 참가자의 보고값을 예로 들면 B 예선 AS의 최선 목적값은 912146, RT는 43500으로 게시되었다. 동일 B 인스턴스에 대한 외부 대조값이지 유로 단위, 적재율, 실제 운송비 절감률이라고 볼 수 없다. https://roadef.org/challenge/2022/en/qualifresult.php . Schulte & Wetzel의 2025 EJOR 후속 논문은 더 좋은 일부 해와 하한을 보고한다. 기존 순위와 최적성 증명은 별개다. https://doi.org/10.1016/j.ejor.2024.10.020 .

## 3. 실행 가능한 검증기 및 정확 해 재현 패키지

### 3.1 Tamke 등 — 2026년 저널과 공개 정확 판정 자료 (새 출처)

Felix Tamke, Florian Linß, Leopold Kuttner, Udo Buscher, “A branch-and-cut algorithm for vehicle routing problems with three-dimensional loading constraints,” European Journal of Operational Research 331(3), 790–808, 2026-06-16 (DOI는 2025년 부여). https://doi.org/10.1016/j.ejor.2025.10.010 ; https://arxiv.org/abs/2402.14868 ; https://github.com/felicze/3l-cvrp .

논문 계산 실험: Gendreau의 기존 인스턴스 앞 19개 × 적재 제약 5종 = 95개 조건, 최대 고객 50명, 최대 물품 99개. 저자 실험에서 최적성이 증명된 해와 개선된 기준 해가 다수 보고되었다. 정확한 조건별 최적 해결 수의 원문 표 대조는 not found. 소규모 정확 비교용으로 중요하지만 자동차 공장 운행 분포 자체는 아니다. 출처: https://doi.org/10.1016/j.ejor.2025.10.010 .

| 변형 | 비겹침 | 회전 조건 | 지지 | 취약품 | LIFO |
|---|---|---|---|---|---|
| all-constraints | O | O | O | O | O |
| no-fragility | O | O | O | - | O |
| no-lifo | O | O | O | O | - |
| no-support | O | O | - | O | O |
| loading-only | O | O | - | - | - |

출처: https://github.com/felicze/3l-cvrp (Solutions 표). 이는 이 논문의 명시된 모형 변형이며 우리 랙 인증의 제약 전체가 아니다. 이 동일 입력 변형을 우리 알고리즘의 ablation 데이터로 사용한다.

**재현 방법과 자산**

- 저장소 MIT 라이선스: https://github.com/felicze/3l-cvrp/blob/main/LICENSE . git clone https://github.com/felicze/3l-cvrp.git 후 커밋을 고정.
- data/input/3l-cvrp/의 JSON 및 parameters와 data/output/3l-cvrp/ 하위 variant별 상세 해, solver statistics JSON, Gurobi LOG, SolutionValidator 입력용 변환 텍스트가 제공된다. 전체 다운로드 바이트 및 해시 not found. https://github.com/felicze/3l-cvrp
- C++ 빌드는 CMake 3.18 이상, Gurobi 12.0.1 이상, OR-Tools 9.8 이상, Boost 1.79 이상을 요구하는 것으로 README에 명시된다. C++ 소스 공개와 Gurobi 자체 사용 권한은 별개다. 논문 실험 조건과 저장소 설치 조건의 버전 차이를 구분한다.
- README의 실행 예: build/Release/bin/3L-VehicleRoutingApplication -i data/input/3l-cvrp/ -f E023-03g.json -o data/output/3l-cvrp/test/ -p data/input/3l-cvrp/parameters/BenchmarkParameters_AllConstraints.json
- python/의 Streamlit 시각화는 해와 통계를 보는 도구이며 자체 실행 가능성 검사기는 아니다. 출처: https://github.com/felicze/3l-cvrp .

**저자가 직접 공개한 제약 불일치·재현 결손:**

1. 정확 CP-SAT 적재 판정 코드는 공개되었으나 논문에서 사용한 extreme-point packing 휴리스틱의 원본은 공개 소스에 포함되지 않는다. 따라서 논문의 실행시간 전체를 저장소 그대로 재현한다고 주장하면 안 된다.
2. no-support 및 loading-only 해에서 지지가 0인 부유 물품이 나올 수 있다. 외부 Krebs/Ehmke 검증기는 이를 금지하므로 해당 해 일부는 외부 검증에서 불합격할 수 있다. README는 loading-only에서는 밑으로 내릴 수 있는 경우를 설명하지만, 취약품 조건이 남은 no-support에서는 이를 보장하지 않는다. 이는 공개된 명시적 제약 불일치이며 데이터를 버그로 일괄 폐기하기보다 profile mismatch 시험으로 보존한다.
3. 지지 제약이 있을 때 적재물 추가가 불가능한 상태를 가능하게 만들 수 있다(incremental feasibility). 따라서 이전에 불가능한 화물 집합이 포함되어 있다는 이유만으로 새 집합을 일괄 불가능 캐시에서 제거하면 안 된다. 논문의 관찰은 해당 제약에 대한 것이며 같은 경로에 어떤 화물이 추가되어도 항상 개선된다는 뜻은 아니다.

출처: https://github.com/felicze/3l-cvrp (Branch-and-cut/Visualizer의 Note); https://arxiv.org/abs/2402.14868 ; https://doi.org/10.1016/j.ejor.2025.10.010 .

### 3.2 Krebs 계열 — 배포 용량·라이선스·대조 파일 확인

Corinna Krebs, Jan Fabian Ehmke, Henriette Koch(2020), Otto-von-Guericke-Universität Magdeburg, “Instances for combined 3D Loading and Vehicle Routing Problems”, 데이터 DOI https://doi.org/10.24352/UB.OVGU-2020-139 . 기관 다운로드 https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0 . 관련 논문 Krebs, Ehmke, Koch(2021), OR Spectrum 43, 835–875, https://doi.org/10.1007/s00291-021-00645-w .

기관 페이지에는 Overview.zip 1.51 MB, 고객 수 20/60/100, 물품 수 200/400, 물품 종류 3/10/100이 명시된다. 논문은 600개 인스턴스와 여러 제약 변형 실험을 보고한다. 기관 배포본의 라이선스 표시와 전체 파일 수는 not found; 명시적 권리 확인 전 복제 배포 금지 정책을 둔다.

Krebs & Ehmke (2023), Annals of Operations Research 326, 561–579, “Solution validator and visualizer for (combined) vehicle routing and container loading problems”, https://doi.org/10.1007/s10479-023-05238-0 .

| 자산 | 다운로드 | 라이선스/크기 | 검증 활용 |
|---|---|---|---|
| SolutionValidator | git clone https://github.com/CorinnaKrebs/SolutionValidator.git | GPL-3.0, 전체 파일 바이트 not found | 외부 독립 검사기, C++11/Java 11 |
| Instances | https://github.com/CorinnaKrebs/Instances | 명시적 LICENSE not found | 원래 3L 및 2L 계열 자료; 데이터 출처별 권한 별도 확인 |
| Results | https://github.com/CorinnaKrebs/Results | 라이선스와 전체 크기 not found | 논문의 상세 해 |
| BestKnownResults | https://github.com/CorinnaKrebs/BestKnownResults | 라이선스와 전체 크기 not found | 기준 해 대조 |
| Visualizer | https://github.com/CorinnaKrebs/Visualizer | 이번 조사에서 개별 LICENSE·크기 not found | 실패 배치 시각화용 후보 |

출처: https://github.com/CorinnaKrebs/SolutionValidator ; https://link.springer.com/article/10.1007/s10479-023-05238-0 ; https://github.com/CorinnaKrebs/Instances . Validator README의 예는 Instance(001_n020_m200_bt3.txt), ConstraintSet(P1.txt), Solution(001_n020_m200_bt3_P1_1.txt)을 각각 입력한다. 이를 우리 시스템에서도 데이터와 제약 프로파일과 상세 해의 세 파일로 분리하는 기준으로 채택한다. GPL 코드를 상용 본체에 복사하거나 라이브러리로 묶기 전 라이선스 검토가 필요하다. 연구 검증용 별도 실행을 우선 제안하지만 별도 실행이라는 사실만으로 모든 라이선스 의무가 자동 해소되는 것은 아니다.

검증기의 기본 모형은 단일 depot, 동질 차량, 분할 배송 없는 3L-CVRP/VRPTW이며 적재 및 경로 제약을 각 투어 단계에서 검사한다. 사용자 임의 순환 상·하차·교체·랙 포스트 모델의 지원은 not found. 공개 상세 해 일부의 제약 위반과 목적값 차이가 보고되었다는 점은 기존 총론에 이미 있다. 이번 추가 연구의 핵심은 **같은 Instance + ConstraintSet + Solution을 Tamke 패키지와 상호 대조할 수 있다는 점**이다. 출처: https://link.springer.com/article/10.1007/s10479-023-05238-0 ; https://github.com/felicze/3l-cvrp .

### 3.3 PackingSolver — 자동차 랙에 가까운 제한적 스택 후보 생성기 (새 출처)

Florian Fontan, PackingSolver 프로젝트. 개발자 공식 문서 https://fontanf.github.io/packingsolver/boxstacks.html ; 소스 https://github.com/fontanf/packingsolver . 코드 MIT 라이선스(저장소 LICENSE 표시), CMake 빌드 및 CSV 예제; 전체 소스/데이터 크기 및 버전별 실제 실행시간 not found. 소프트웨어 문서·공개 코드이지 이 문서 자체가 동료심사 실차 안전 시험은 아니다.

box와 boxstacks를 구분한다. boxstacks는 동일한 밑면 치수와 적층 호환 식별자가 있는 수직 열을 만들고, 방향, GROUP_ID, WEIGHT, MAXIMUM_WEIGHT_ABOVE, nesting height, 최대 단수, 밀도, 차량 축하중 조건을 제공한다. 자유 배치 box 솔버와 다르다. 재사용 후보로 추천하는 것은 **승인된 동일 규격 랙 열**의 빠른 후보 생성이며 일반 불규칙 형상에 대한 판정기가 아니다.

| 설정 | 공식 문서상 기본값 또는 특징 | TAKT 어댑터의 대응 |
|---|---|---|
| WEIGHT | 미지정 0 | 입력 누락을 0으로 보내지 말고 UNKNOWN |
| MAXIMUM_WEIGHT_ABOVE | 제한 없음 | 승인 값 없으면 승인 불가 |
| MAXIMUM_STACK_DENSITY | 제한 없음 | 제원 없는 경우 제한 없음으로 자동 간주 금지 |
| GROUP_ID | 0 | 배송 정차·순서에서 명시 생성 |
| unloading-constraint | none | 후면 전용이면 only-x-movements 등 적절한 방향 고정 |
| 축하중 한도 | 제한 없음 | 트레일러 및 견인차별 제원 필수 |

출처: https://fontanf.github.io/packingsolver/boxstacks.html (Maximum weight above an item, Maximum stack density, Unloading constraints, Maximum weight on the middle and rear axles). 이 기본값은 편리한 라이브러리 동작이지 안전한 기본 정책이 아니다. 알려진 위험은 누락값이 솔버에서 제한 없음으로 해석될 수 있다는 점이다. 또한 해당 솔버의 +X 반출 예제를 그대로 후면 x=0인 우리 좌표에 넣으면 방향이 뒤집힐 수 있다. 변환 좌표는 x_new=L-(x_old+l), 길이 단위와 그룹 순서를 일치시킨다(제안).

**작은 공식 재현 사례.** 저자 문서가 제공하는 7500×2400×3000 크기의 동일 용기, 세 종류 밑면의 12개 열과 위의 작은 상자들을 비교한 예에서 boxstacks 적재율 88.3%, box 적재율 90.7%로 보고한다. 차이는 2.4 percentage points이며 동일 밑면 제한 모델의 결과다. 자유 배치 결과가 자동차 랙에서 허용된다는 뜻은 아니다. 원본 CSV 행과 certificate 옵션까지 문서에서 얻을 수 있다: https://fontanf.github.io/packingsolver/boxstacks.html#box-vs-box-stacks .

별도 공식 예제는 7500×2400×3000 용기에 (3000,1400,1000), (3000,2400,1000), (2500,1000,1000) 물품 3개, 그룹 0/1/2를 사용한다. 저자 문서는 하역 제약이 없으면 1개 용기, only-x-movements를 켜면 2개 용기가 필요하다고 보고한다. 이 보고값은 해당 솔버 모델·예제에 한정되며 다른 회전/장비를 허용한 경우의 수학적 불가능 증명은 아니다. https://fontanf.github.io/packingsolver/boxstacks.html#unloading-constraints . 요구 외형 부피비를 이 보고서에서 직접 계산하면 (4.2+7.2+2.5)/54=0.257407...=25.74% (동일 길이 단위 환산). 즉 이 예는 용적이 낮아도 하역 조건이 추가될 수 있음을 시험한다. 원래 문서의 코드와 동일 버전으로 실행하여 1/2 결과를 직접 대조하는 것을 제안한다.

별도의 적층 예제는 3000×2400의 동일 밑면에서 높이 1500, 무게 40의 물품 2개와 높이 1000, 무게 20의 물품 3개를 7500×2400×3000 용기에 적재한다. 상부질량 제한을 1500높이 물품에 30으로 설정하면 40짜리끼리 적층할 수 없으며 두 번째 bin이 필요한 예를 문서가 제공한다. 단위가 지정되지 않은 문서 예시를 실측 kg로 간주하지 않는다. 출처: https://fontanf.github.io/packingsolver/boxstacks.html#maximum-weight-above-an-item .

취득 후 재현 명령 예(문서):

~~~sh
git clone https://github.com/fontanf/packingsolver.git
cd packingsolver
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --parallel
# 문서 예제의 CSV를 준비한 다음 빌드된 실행파일 경로를 지정
packingsolver_boxstacks --items items.csv --bins bins.csv --parameters parameters.csv --certificate solution.csv
~~~

원본 README와 문서의 배포 시점이 다를 수 있으므로 실제 사용할 커밋에서 옵션을 재확인한다. 포크 여유, 포스트별 하중, 트레일러 교환, 혼재 픽업 및 배송에 대한 연속 상태 증명, 실제 파손을 독립 시험한 데이터는 not found.

## 4. 픽업과 배송을 함께 검증하는 재현 자산

### 4.1 Männel & Bortfeldt — 연속 배치 불변성

Dirk Männel, Andreas Bortfeldt(2016), European Journal of Operational Research 254(3), 840–858, https://doi.org/10.1016/j.ejor.2016.04.016 . 후속 Männel & Bortfeldt(2018), European Journal of Operational Research 264(1), 119–137, https://doi.org/10.1016/j.ejor.2017.05.034 . 대학 작업논문 https://doi.org/10.24352/UB.OVGU-2018-544 ; https://doi.org/10.24352/UB.OVGU-2018-545 . 두 논문은 54개 3L-PDP 벤치마크를 사용하며, 후속 연구에서는 남아 있는 동일 박스의 위치를 다른 packing plan에서도 유지하는 reloading ban을 명시한다. 단일 정차의 독립 적재 결과를 이어 붙인 것으로는 충분하지 않음을 검사할 수 있는 모델이다.

별도 공개 재현 후보 https://github.com/celiomesquita/3L_PDP_public . 검색에 노출된 저장소 README에는 54 M&B 인스턴스, 54 Hetero-Olist 인스턴스 및 ECT uniform/permuted 대조 패널, Julia 환경 Project.toml/Manifest.toml, 코드·실행 및 분석 스크립트가 있다고 명시한다. Julia 1.12 이상, 일부 실행기에 PowerShell을 요구하며, 생성 결과 파일 전체를 동봉하지 않는다고 설명한다. 직접 저장소 열기는 이번 조사에서 cache miss였으므로 검색 노출 설명까지만 확인했다. 저자 정식 원본과 정확히 일치하는지, 학술 출판 여부, 라이선스, 전체 크기, 원본 해시·실행 결과: not found. 따라서 후보 등급으로만 유지하고 직접 취득·검증 뒤 정식 채택한다.

핵심 계약의 수학적 재표기(프로젝트 제안):

$$
S_k^+=(S_k^-\setminus D_k)\cup P_k,\quad
\forall i\in S_k^-\cap S_k^+:\ (\mathbf p_{i,k}^+,r_{i,k}^+)=(\mathbf p_{i,k}^-,r_{i,k}^-).
$$

S_k^-/S_k^+는 k 정차 전후 HU ID 집합, D_k/P_k는 인도/수거 집합, p는 좌표(m), r은 방향 코드다. no-rehandling 프로파일에서 잔존 HU의 위치·방향은 변하지 않는다. 허용 재배치 프로파일이면 명시 동작, 임시 공간, 시간, 비용, 안전 조건을 출력에 포함한다. 출처의 reloading ban 개념: https://doi.org/10.1016/j.ejor.2017.05.034 . 이것은 §7의 좌표 순간이동 음성 시험의 근거다.

### 4.2 Leloup 등의 실무형 픽업 데이터 2024 및 코드·해 패키지 2026 (새 출처)

Emeline Leloup, Célia Paquay, Thierry Pironet, José Fernando Oliveira(2025), “A three-phase algorithm for the three-dimensional loading vehicle routing problem with split pickups and time windows,” EJOR 323(1), 45–61. https://doi.org/10.1016/j.ejor.2024.12.005 ; 저자기관 원고(721.46 kB) https://orbi.uliege.be/handle/2268/325668 .

| 배포 | 크기/내용 | 얻는 법 | 권한과 한계 |
|---|---|---|---|
| 2024-11-29 v1 | 240 practical instances, Krebs 기반 및 해당 결과 | https://data.mendeley.com/datasets/y9rf4nj7rd/1 ; https://doi.org/10.17632/y9rf4nj7rd.1 | 이번 검색 노출에는 정확한 라이선스 표시 not found, 실제 전체 파일·바이트 not found |
| 2026-08-28 v1 | Code, Instances, Results, Solutions, MILP와 I&F 설정별 XLSX, routes/loading/schedule | https://data.mendeley.com/datasets/pt8dydr77x/1 ; https://doi.org/10.17632/pt8dydr77x.1 | 페이지 검색 노출에 CC BY 4.0 명시, 실제 전체 코드 언어·런타임·개별 파일 예외·전체 크기 not found |

두 배포의 원시 파일 페이지 직접 열기는 cache miss였지만 검색에 노출된 Mendeley의 데이터 설명과 ORBi 기관 페이지를 대조했다. 2026 배포본의 CC BY 4.0은 데이터 저장소에 표시된 권한이며, 의존하는 솔버나 별도 구성요소 라이선스를 대체하지 않는다.

후속 논문 Leloup, Paquay, Pironet(2026-09-23 Early View), International Transactions in Operational Research, https://doi.org/10.1111/itor.70264 ; https://orbi.uliege.be/handle/2268/349421 . 이 연구는 모서리별 최소 접촉 면적과 운전자 팔의 도달 범위를 이용하는 reachability를 포함한 MILP/I&F를 제안한다. 논문 기관 원고는 2027-09-23까지 embargo라고 표시된다. 공개 초록과 데이터 설명에 의하면 코드/해 패키지에는 with/without split, stability, reachability 변형이 있으며 정확한 모서리 면적 기준 수치는 not found. 이 데이터는 벨기에 물류 서비스 업체 조사를 토대로 한 택배·반품 수거 문제이지 자동차 랙 실측 데이터가 아니다.

우리 판에서 얻을 것: 시간창·서비스시간·동일 정차 분할 작업·순차 수거의 좌표와 일정 대조; 접촉 모서리별 제약 토글의 양·음성 후보. 잃는 것: 실제 자동차 지게차와 포크 길이/통로, 승인된 랙 규격, 견인차-트레일러 교환. 2024 데이터를 가져와 2026 결과의 동일한 입력 ID인지 해시와 README로 연결한 후에만 알고리즘 수치 비교를 한다.

## 5. 지정 시드 자료 — Q4RealBPP 및 BED-BPP의 재사용 감사

### 5.1 Q4RealBPP v3 — 소규모 제약 토글, 양자 하이브리드와 데이터 생성기는 별개

Eneko Osaba, Esther Villar-Rodriguez, Sebastián V. Romero(2023), Data in Brief 49, 109309, https://doi.org/10.1016/j.dib.2023.109309 ; 사용자 시드 https://pmc.ncbi.nlm.nih.gov/articles/PMC10300079/ ; 저자 기관 https://dsp.tecnalia.com/items/679780b1-6f21-41e5-a461-7e5f4fdfd5fc ; https://arxiv.org/abs/2304.14712 .

| 구분 | 확인된 값과 확보 경로 | 평가 |
|---|---|---|
| 데이터 v2 | 2023-05-11, https://doi.org/10.17632/y258s6d939.2 | 데이터 논문의 직접 식별자 |
| 데이터 v3 | 2024-04-29, https://data.mendeley.com/datasets/y258s6d939/3 ; https://doi.org/10.17632/y258s6d939.3 | 버전 비교 페이지에서 GPLv3 확인 |
| 크기 | 12 인스턴스, 설명상 물품 38–53개 | 원시 파일 크기, 실제 레코드 개수, v2→v3 변경 내역과 SHA256 not found |
| generator | Q4RealBPP-DataGen Python 스크립트 | 데이터 생성기이지 원 논문 솔버가 아님 |
| 솔버 | D-Wave LeapCQMHybrid를 사용한 논문 | 결과 공개, 전체 원본 솔버 공개 저장소·라이선스 not found; 기존 총론은 합리적 요청 시 저자 코드 제공을 확인함 |
| 제한 | 기하, 질량, affinity, 상대 배치 선호, load balancing | 압축 시험, 지지 면적과 모멘트, 정차 하역 및 차량 축 반력을 검증하지 못함 |

출처: https://data.mendeley.com/datasets/compare/y258s6d939 ; https://pubmed.ncbi.nlm.nih.gov/37388322/ ; https://www.nature.com/articles/s41598-023-39013-9 . 지정 PMC 직접 접근은 브라우저 확인 페이지가 나타났고, v3 직접 페이지는 타임아웃이었다. 검색 노출과 공식 비교 페이지 및 출판사, 기관 원문을 이용했다. 총론이 지적한 논문 표 간 물품 개수 불일치(일부 53/54, 51/47)를 원시 v3에서 해소하지 못했다. 원본 데이터 수치의 실제 길이/질량 단위와 파일별 변경 사항 not found. 입수 시 개수·단위·ID·중복 검사를 수행해야 한다.

Sebastián V. Romero, Eneko Osaba, Esther Villar-Rodriguez, Izaskun Oregi, Yue Ban(2023), Scientific Reports 13, 11777, https://doi.org/10.1038/s41598-023-39013-9 . 이 논문의 상대적 높이 제약은 질량과 취약성의 관련성을 가정하여 두 물품의 질량비가 임계값 eta를 넘으면 무거운 물품이 위에 오지 않도록 한다. 이는 물리적 강도계수가 아니다. 같은 질량의 상자와 허용 상부하중이 서로 다른 랙을 구분하지 못한다. 논문 보고 30초, 최대 QPU 접근시간 0.032초/실행은 당시 D-Wave 환경의 수치이고 외부 솔버 내부 알고리즘은 독점이다. 이 자료의 고전 솔버 대비 보편 우위, 자동차 랙 파손률과의 연관, 독립 재현 결과는 not found.

사용 절차(제안): v2를 논문 결과 대조용, v3를 신규 생성·회귀용으로 분리하고 원본 보존. GPLv3 생성기를 별도 연구 실행 환경에서 사용하고 라이선스 검토 없이 게임 본체에 이식하지 않는다. 기본 기하·질량·호환성·중심 계산만 활성화하는 제약별 매핑을 저장한다. 지지/하역의 미지원 항목은 PASS가 아닌 NOT_APPLICABLE로 표시하고, 전체 차량 운송 승인에는 해당 항목을 UNKNOWN으로 남긴다.

### 5.2 BED-BPP — 평가 환경 버전과 라이선스를 구별

Florian Kagerer, Maximilian Beinhofer, Stefan Stricker, Andreas Nüchter(2023), The International Journal of Robotics Research 42(11), 1007–1014, https://doi.org/10.1177/02783649231193048 ; https://floriankagerer.github.io/dataset/ .

| 자산 | 취득 방법 | 크기/조건 | 권한과 재현 위험 |
|---|---|---|---|
| 전체 JSON | 저자 Dataset의 Download BED-BPP | 약 78.3 MB, 10,003 주문, 2,621 article, 974 치수 조합, 주문당 43±14 물품(평균±표준편차) | 별도로 배포된 데이터 전체의 명시적 재사용 라이선스 not found |
| 논문 당시 환경 | git clone 후 paper-implementation 브랜치 | 코드/예제, README상 Python 3.9 예시, Blender, requirements.txt | 저장소 MIT; 예제와 외부 데이터·솔버 권한은 각각 확인 |
| 현재 main | https://github.com/floriankagerer/bed-bpp-env | README는 Python 3.12, Poetry, Blender 4.5 LTS 안내 | LICENSE MIT; main과 논문 당시 구현을 동일하지 않게 관리 |
| 리더보드 | https://floriankagerer.github.io/leaderboard/ | 정보 가용성별 과제, 좌표·방향·물품 action JSON | 제출된 모든 상세 해의 공개·재배포 권한 not found |

출처: https://floriankagerer.github.io/dataset/ ; https://github.com/floriankagerer/bed-bpp-env/tree/paper-implementation ; https://github.com/floriankagerer/bed-bpp-env/blob/main/LICENSE ; https://github.com/floriankagerer/bed-bpp-env . MIT 코드와 별도 전체 JSON의 라이선스를 동일시하지 않는다. 논문 결과 재현 시 branch/commit, Python/Blender 버전, evaluator의 물리 설정 및 원시 데이터 해시를 고정해야 한다. 실제 전체 라이선스 감사 및 빌드 성공은 not found.

재현 가치: 오프라인은 전량 알려진 상태, 온라인은 정해진 도착 순서, O3DBP-p-s는 다음 p개를 보며 그중 앞 s개에서 선택(정수 p>=s). 동일 주문을 정보 가용성만 바꿔 비교할 수 있다. 물품의 길이/폭/높이는 mm, 질량 kg, item ID·sequence 및 order target이 제공된다. https://floriankagerer.github.io/dataset/ ; https://floriankagerer.github.io/leaderboard/ . 포장 승인 회전, 포크 접근, 포스트별 하중, 정차/차량 ID는 확인한 스키마에 없다. 자동차 랙의 실측 압축 및 하역 자료: not found.

리더보드의 평가 설명은 10초간 높이 이동이 0.01 m 미만인지 검사하고, 안정 합격 스택에서 2 m 높이 아래의 물품을 점수에 반영한다. xflp의 한 공개 영상 예에서는 안정 검사 불합격이고 해당 계획 점수 기여는 0이다. 동일 오프라인 과제의 표시 점수 sisyphus 0.724553 vs xflp 0.010930은 유용한 외부 비교값이지만, 물품 부피율도 주문 불합격 비율도 아니다. 온라인 PCT 0.197204와 오프라인 수치는 정보 조건이 달라 직접 비교하지 않는다. 출처: https://floriankagerer.github.io/leaderboard/ .

평가의 총점은 논문의 정의와 버전 고정된 평가 코드로 재현한다. 프로젝트 보고용으로 다음 지표를 별도 계산할 수 있다.

$$
S_{\rm item}={\sum_o q_o n_{o,\mathrm{below}}\over \sum_o N_o},
\quad S_{\rm order}={\sum_o q_o\over |O|}.
$$

o는 주문, O는 전체 평가 주문 집합, q_o는 안정 판정(0/1), n_o,below는 높이 한도 이하에 포함된 물품 수, N_o는 원래 요구 물품 수. 첫째는 물품 가중 비율, 둘째는 주문 가중 안정 통과율이며 서로 다르다. 이 식은 TAKT의 별도 집계 정의이며 리더보드 구현의 정확한 aggregation을 실행 확인한 것은 아니다. 분모 0은 N/A. 근거가 되는 외부 평가 조건: https://floriankagerer.github.io/leaderboard/ .

## 6. 공통 비교 계약: 실무 조건과 수식이 데이터로 증명할 수 있는 범위

### 6.1 제약별 최소 검증식

기존 총론의 일반식을 그대로 되풀이하지 않고 외부 데이터 어댑터에 필요한 계산식을 하나의 계약으로 정리한다.

직육면체 i의 위치 p_i=(x_i,y_i,z_i), 회전 후 크기 (l_i,w_i,h_i)(m), 허용 회전 집합 R_i, 질량 m_i(kg), 차량 자유공간 L,W,H(m)를 정의한다. 각 좌표가 0 이상이고 x_i+l_i<=L, y_i+w_i<=W, z_i+h_i<=H이며 r_i∈R_i이어야 한다. 두 물품 i,j의 직교 비겹침은

$$
(x_i+l_i\le x_j)\lor(x_j+l_j\le x_i)\lor
(y_i+w_i\le y_j)\lor(y_j+w_j\le y_i)\lor
(z_i+h_i\le z_j)\lor(z_j+h_j\le z_i).
$$

기하 검증의 근거: https://doi.org/10.1016/j.dib.2023.109309 ; https://doi.org/10.1016/j.ejor.2025.10.010 . 승인된 nesting/맞물림이 있는 경우에만 형상 교차 모델을 별도로 사용한다. 서로 다른 랙의 외형이 겹친다는 이유만으로 허용하지 않는다.

접촉 패치 P_ij는 화물 i 밑면과 바로 아래 j 윗면의 실제 겹치는 영역(m²), J_i는 직접 지지체 집합. 평평한 박스에서 지지 면적비는

$$
s_i={|\bigcup_{j\in J_i}P_{ij}|\over l_iw_i}\ge\alpha_i .
$$

alpha_i는 무차원 최소비율. 공중에 뜬 화물은 지지 0으로 기록하며 바닥은 별도 접촉체로 취급한다. 랙은 밑면 전체 분모 대신 승인된 접촉 패치별 조건을 요구한다. 예를 들어 필수 포스트 집합 K_i와 각 포스트 a의 설계 접촉 면적 A^req_ia, 실제 접촉면적 A^actual_ia를 두고 각 a에 대해 A^actual_ia/A^req_ia>=beta_ia를 검사할 수 있다. beta는 랙 제조사/시험 또는 합성 프로파일 값이며 보편 기준 not found. 출처: https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1111/itor.70264 . 지지면적만으로 정역학적 안정성과 압축강도를 보장하지 않는다.

수직 접촉점 r에 작용하는 압축력 f_ijr>=0(N), 위치 q_ijr(m), 화물 중심 c_i(m), 중력 g(m/s²), 허용 상부 힘 U_i(N)을 정의한다. 점접촉 LP 검증기에서는

$$
\sum_{j,r} f_{ijr}-\sum_{k,r} f_{kir}=m_i g,\qquad
\sum_{j,r} \mathbf q_{ijr,xy} f_{ijr}-\sum_{k,r}\mathbf q_{kir,xy} f_{kir}=m_i g\,\mathbf c_{i,xy},
$$
$$
\sum_{k,r} f_{kir}\le U_i,\quad 0\le f_{ijr}\le F_{ijr}^{max}.
$$

두 번째는 수평 위치에 관한 수직력의 1차 모멘트 평형(N·m), F^max는 실제 포스트/패치 한도(N). 승인된 패치가 없다면 f를 임의로 설정하지 않는다. 일반화된 식은 정역학적 프로젝트 검증 계약이며 실제 강체 변형·운송 동역학까지 확립되었다는 주장이 아니다. 외부 하중 전달 원리: https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.cor.2010.07.017 .

후면 문 x=0으로 방향을 유지해 수평 직선으로 반출하는 프로파일에서 i의 필요 공간은

$$
C_i=[0,x_i+l_i]\times[y_i,y_i+w_i]\times[z_i,z_i+h_i].
$$

i 이외에 남아 있는 j의 내부 공간 int(B_j)와 int(C_i)가 겹치지 않아야 한다(면 접촉 허용 이상화). 포크·작업 여유·인양 높이·문 자체 폭/높이는 별도 envelope를 계산하여 더한다. i 제거 후 S\{i}에서 모든 지지·강도 제약을 재검사한다. 방향만 다른 솔버는 축 변환을 먼저 한다. 실제 도크 장비의 swept envelope 자료는 not found. 근거: https://fontanf.github.io/packingsolver/boxstacks.html ; https://doi.org/10.1016/j.ejor.2017.05.034 .

도착 시간 a_k, 시작 시간 b_k, 종료 e_k, 시간창 [E_k,L_k], 작업시간 tau_k, 이동시간 t_k를 동일 단위(우리 판 tick 또는 초)로 두면 b_k=max(a_k,E_k), e_k=b_k+tau_k, a_(k+1)>=e_k+t_k. 시작 제한이면 b_k<=L_k, 종료 제한이면 e_k<=L_k. 정보 시점 이전에 상차 가능한지와 인도/수거 순서를 별도 검사한다. 출처: https://doi.org/10.1016/j.ejor.2024.12.005 ; https://doi.org/10.24352/UB.OVGU-2020-139 . 해당 논문의 모형을 게임의 모든 운영 계약으로 일반화하지 않는다.

### 6.2 비교할 분모와 실무 제약 효과

$$
U_V(S)={\sum_{i\in S}l_iw_ih_i\over LWH},\quad
U_M(S)={\sum_{i\in S}m_i\over M_{\rm allowed}},\quad
R_N={N_{\rm loaded}\over N_{\rm requested}}.
$$

U_V는 해당 상태의 외형 부피/고정 적재공간, U_M은 질량/유효 payload, R_N은 요구 대비 적재 HU 수. 모두 무차원이며 100을 곱하면 %. 승인 중첩이 있는 포장에서는 외형 부피의 단순 합과 실제 차지한 공간이 다르므로 U_V와 스택의 외형 부피 합/적재공간 비율을 각각 별도 기록한다(제안). 스택 유효 높이의 근거 https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf . 분모 0 N/A. 제약 위반을 비용으로 상쇄하지 않는다.

| 외부 재현 비교 | 보고된 결과 | 정당한 해석 | 근거 |
|---|---|---|---|
| PackingSolver box vs boxstacks | 90.7% vs 88.3% | 동일 밑면 열 제한의 예제 효과, 2.4%p | https://fontanf.github.io/packingsolver/boxstacks.html |
| PackingSolver 하역 토글 | 1 vs 2 bins | 낮은 용적 요구에도 해당 하역 조건의 차이 | https://fontanf.github.io/packingsolver/boxstacks.html#unloading-constraints |
| PackingSolver 상부 무게 토글 | 1 vs 2 bins 예제 | 누적 상부 무게 제한을 넣으면 다른 패턴 필요 | https://fontanf.github.io/packingsolver/boxstacks.html#maximum-weight-above-an-item |
| Tamke 논문 5변형 | 95 인스턴스-조건, 최적성 증명과 기준 해 개선 | 토글된 제약별 동일 입력 대조 가능; 정확 해결 수 이번에 not found | https://doi.org/10.1016/j.ejor.2025.10.010 |
| BED 오프라인 리더보드 | 0.724553 vs 0.010930 | 안정성 및 높이 조건 반영 점수; 적재율/불합격률로 환산 금지 | https://floriankagerer.github.io/leaderboard/ |
| 지정 자동차 랙 동일 현장 조건 | not found | 외부 수치 이전 금지 | 위 자료의 범위; 실제 독립 실차 시험 자료 필요 |

특히 휴리스틱의 해 미발견, 타임아웃, 명시 제약에서의 infeasible 증명, 제출된 배치가 틀린 경우를 분리한다. 모든 경우를 "불가능률"로 합치지 않는다. 근거: 정확 판정과 휴리스틱을 분리하는 Tamke 등(2026) https://doi.org/10.1016/j.ejor.2025.10.010 ; 독립 SolutionValidator https://doi.org/10.1007/s10479-023-05238-0 .

## 7. 공개 증거를 보완하는 자체 합성 다중 정차 판정지 X029-D

아래는 실제 코드 실행 결과가 아닌 손계산 가능한 신규 fixture 설계다. 기존 총론의 단순 앞뒤·누적하중 반례를 반복하는 대신 중첩, 위치 불변성, 지지의 비단조성, 모서리별 강도, 견인차 교환을 추가한다. 모든 숫자는 시험용 가정이며 원리의 출처를 각 쌍에 붙인다.

공통: 후면 x=0, z 위쪽, 직교 회전 고정, 물품 간 면 접촉 허용, 추가 여유 0인 이상화, 정차 외 재배치 금지. 별도 지정 없는 강도/차축 등은 해당 테스트에서 충분한 승인 값을 부여했다고 가정한다. 실제 차량에 그대로 적용하지 않는다. 양성 (+)과 음성 (-)은 동일한 HU ID와 질량·외형, 정차 집합 및 시간창을 유지하고 배치 또는 허용 동작만 바꾼다.

### D01. 통로 겹침이 다른 두 배치 (측면 회피)

트레일러 4×2×1 m, A/B 각 1×1×1 m 및 100 kg. S1에서 A, S2에서 B 배송. A=(2,0,0), B의 위치만 변한다.

| 팔 | B 좌표 m | A의 직선 반출 통로 C_A | 초기 기하 | 기대 |
|---|---|---|---|---|
| D01+ | (0,1,0) | y=[0,1]에서 B와 내부 비겹침 | PASS | S1 PASS, S2 PASS |
| D01- | (0,0,0) | y=[0,1]에서 B와 1 m³ 내부 겹침 | PASS | S1 FAIL UNLOAD_BLOCKED |

두 팔 모두 200 kg, 외형 부피 2 m³, 용적비 25%. 단순 x좌표의 전역 LIFO만 사용하면 D01+를 잘못 거부할 수 있다. C_A=[0,3]×[0,1]×[0,1]. 문·작업 여유가 0인 이상화에서만 이 판정이 성립한다. 출처의 축방향 이동 조건: https://fontanf.github.io/packingsolver/boxstacks.html#unloading-constraints .

### D02. 같은 랙 부피와 질량, 중첩 허용 조합 차이

트레일러 2×1×1.8 m. R1/R2 각각 1×1×1 m, 50 kg. 동일 모델 ID, 승인된 중첩 깊이 0.3 m 및 방향 한 종류. 양팔 모두 같은 S1에 배송하고, S2에는 별도의 계획 작업이 있다. 물품을 하나씩 반출 가능한 인양 장비를 선언한다.

| 팔 | R1 좌표 | R2 좌표 | 중첩 | 기대 |
|---|---|---|---|---|
| D02+ | (0,0,0) | (0,0,0.7) | 승인된 조합·방향·정렬, 실제 높이 1.7 | STACK_PROFILE PASS; 순서 R2→R1 |
| D02- | (0,0,0) | (0.2,0,0.7) | 겹침은 있지만 승인된 정렬 아님 | FAIL UNAUTHORIZED_INTERLOCK |

동일 외형 합 2 m³, 100 kg. 단순 외형 비겹침 검사기는 양성을 불합격시킬 수 있고 nesting 허용을 전역으로 적용하면 음성을 통과시킬 수 있다. 이 fixture는 승인된 interlock 형상만 예외로 받는 별도 프로파일이다. 실제 0.3 m 값은 합성. 출처: 공식 중첩 높이 정의 https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; PackingSolver nesting https://fontanf.github.io/packingsolver/boxstacks.html .

### D03. 개별 정차는 들어맞으나 동일 화물의 순간이동이 필요

트레일러 3×1×1 m, A/B/P 각각 1 m³, 100 kg. 초기 A=(0,0,0) S1 배송, B=(1,0,0) S2 배송, P는 S1 수거 S3 배송. S1에서 A를 반출한 뒤 아래 두 계획을 비교한다.

| 팔 | S1 후 B | S1 후 P | 기대 |
|---|---|---|---|
| D03+ | (1,0,0) 유지 | (2,0,0) | 후면 직선 삽입이 B를 통과해야 하므로 이 후보 역시 FAIL INSERT_BLOCKED |
| D03- | (2,0,0)으로 무단 이동 | (0,0,0) | FAIL REHANDLING_UNDECLARED; 또한 S2에서 P 차단 |
| D03+control | 초기 B=(2,0,0), A=(0,0,0); S1 후 B 유지 | (1,0,0) | S2에서 P가 B를 차단, FAIL FUTURE_UNLOAD_BLOCKED |

이 세 가지는 모두 음성 후보이며 실제 양성 대조는 아래와 같이 별도 프로파일을 제공한다. 같은 화물·공간·정차이고 2 m³/200 kg인 각 완성 상태의 AABB는 모두 들어맞는다. 그러나 삽입 경로와 다음 하역을 동시에 만족하지 못한다. S1에 P가 들어갈 수 있는 옆 통로가 없다는 물리 가정이다. 3L-PDP reloading ban의 근거: https://doi.org/10.1016/j.ejor.2017.05.034 . 위 팔 이름의 +는 단순 무재배치/국소 기하 후보일 뿐, 실제 PASS 라벨이 아님에 유의한다.

**동일 제원 양·음성 대조 D03b:** 트레일러를 3×2×1 m로 넓힌 별도의 고정 입력 세트. 초기 A=(0,0,0), B=(2,0,0). S1 후 P=(0,1,0), B 유지이면 PASS (A 제거, P 삽입, S2에서 B 반출, S3에서 P 반출). P=(0,0,0)만으로 바꾸면 초기 상차 및 S1 작업은 가능하나 S2 차단으로 FAIL. 두 팔의 초기/최종 총량은 같다. 이 대조는 현재 상태만 검증하는 검사기를 기각한다.

### D04. 지지 제약의 비단조성 — 추가하면 통과, 제거하면 실패

트레일러 3×1×2 m. 아래 A/B는 각각 1×1×1 m, 100 kg, 위 C는 2×1×1 m, 100 kg. A=(0,0,0), B=(1,0,0), C=(0,0,1), 균일 중심, C 최소 지지 100%, 각 A/B 상부 하중은 충분. S1에 A를 인도하고 S2에 C 및 B를 인도하는 계획은 A 제거 뒤 C 지지 비율이 0.5가 되므로 FAIL. 동일한 출발 화물과 배치에서 S1에 C를 먼저 인도할 수 있는 승인된 인양 경로를 두고 S2에 A/B를 인도하면 PASS. 이 두 순서는 정차별 목적지 라벨을 바꾼 별도 변형이므로 동일 배송 계약의 배치 비교와 혼동하지 않는다.

별도 동일 라벨 양·음성 대조: S1에서 A, S2에서 B/C 인도. 공간을 4×1×2 m로 설정. 양성은 A=(0,0,0), B=(1,0,0), C=(2,0,0)로 모든 HU 바닥에 두고, S2에서 B→C 순서. 음성은 A=(0,0,0), B=(1,0,0), C=(0,0,1)로 두어 A를 조기에 빼면 지지 50%로 실패(반출 시 장비가 C를 들고 있는 경우는 허용하지 않음). 동일 300 kg, 4 m³. 음성은 출발 시 지지 비율 1.0, A 제거 시 0.5. 반대로 C가 고정 z=1에 있고 A만 있을 때 B를 추가하면 지지 비율 0.5→1.0. 실패 캐시 키는 단순 HU 부분집합이 아니라 상태·제약·기하·정차 접미 경로를 포함한다. 근거: https://arxiv.org/abs/2402.14868 ; https://doi.org/10.1016/j.ejor.2025.10.010 .

### D05. 지지면 전체가 같아도 포스트별 힘이 다름

트레일러 2×1×2 m. 하부 랙 A와 상부 랙 B 각 1×1×1 m, 100 kg, 동일 승인 방향, A의 4개 지지 포스트는 평면 (0,0),(0,1),(1,0),(1,1) m에 위치하고 모두 접촉. 시험용 각 포스트 허용 상부 힘 300 N, g=9.81 m/s². B는 S1, A는 S2에서 인양 후 반출한다고 가정한다. 외형/질량/배치 중심 좌표는 동일하되 B 내부 화물 무게중심이 다르다.

| 팔 | B의 내부 수평 중심 | 전체 상부 힘 | 필요한 오른쪽 두 포스트 힘의 합 | 기대 |
|---|---|---:|---:|---|
| D05+ | (0.5,0.5) | 981 N | 490.5 N | 각 245.25 N의 대칭 해, PASS |
| D05- | (0.9,0.5) | 981 N | 882.9 N | 두 포스트 합 한도 600 N 초과, FAIL POST_LOAD |

두 팔 외형 합 2 m³, 200 kg. 중심의 x 모멘트는 981×x_c; 좌측 x=0, 우측 x=1이므로 우측 반력 합은 981 x_c N. A 자신의 무게가 아니라 B로 인한 상부 힘 한도를 비교한다. 이 fixture는 균등분배로 모두 245.25 N이라 계산하는 위험한 검사기를 기각한다. 이 쌍은 동일 화물 외형·질량이지만 내부 중심 데이터가 다른 물성 변이 시험이다. 모든 랙의 실제 허용 포스트 하중을 300 N으로 설정하라는 권고는 아니다. 외부 지지·하중 전달 개념: https://doi.org/10.1007/s00291-021-00645-w ; 접촉 모서리 제약 https://doi.org/10.1111/itor.70264 .

### D06. 트레일러는 같은데 견인차 교환으로 불합격

정역학 단독 fixture. Trailer T, M_T=2000 kg, D=4 m, xi_T=2 m, 단일 화물 X=2000 kg, xi_X=1 m. 따라서 A=(4000+2000)/4=1500 kg, K=2500 kg. S1은 견인차 교환 정차, S2는 X 인도. 두 팔은 동일 T, X 및 좌표·무게·부피이고 견인차만 다르다. 각 견인차 M_C=4000 kg, 축간거리 B=4 m, 중심 c=1.5 m, 구동축군 시험 상한 3600 kg.

| 팔 | 킹핀 위치 f (m) | R=(6000+2500f)/4 (kg) | F=6500-R (kg) | 기대 |
|---|---:|---:|---:|---|
| D06+ | 3 | 3375 | 3125 | PASS |
| D06- | 4 | 4000 | 2500 | FAIL TRACTOR_DRIVE_AXLE |

트레일러 반력·적재 좌표는 견인차 교환 뒤에도 같다고 두되 결합 기하/높이 및 실제 호환 조건이 충족된다는 합성 가정이다. 반력의 합 3375+3125=6500 및 4000+2500=6500. 이는 Truck 총량/Trailer만의 캐시를 재사용하여 견인차 조건을 누락하는 구현을 검출한다. 공식 분리 모델 근거: https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf §3.3.4 .

### D07. 동일 질량에서 축하중 단계만 변화

정역학 분리 fixture. T의 M_T=2000 kg, D=4 m, xi_T=2 m. HU A=1000 kg, B=1000 kg, 각 같은 외형. S1에서 A 하차, S2에서 B 하차. 뒤축군 허용 1600 kg. 장비가 모든 반출을 독립적으로 허용하는 별도 프로파일이며 x는 킹핀 기준 중심 좌표이지 후면 문 기준이 아니다.

| 팔 | xi_A / xi_B (m) | 최초 A_k (kg) | S1 후 A_k (kg) | 판정 |
|---|---|---:|---:|---|
| D07+ | 3 / -1 | 1500 | 750 | PASS |
| D07- | -1 / 3 | 1500 | 1750 | FAIL POST_STOP_AXLE |

두 팔 최초 화물 2000 kg, S1 후 1000 kg. 최초 반력은 (4000+3000-1000)/4=1500. S1 후 750 vs 1750. 화물 합계가 같고 출발 축하중까지 같아도 실제 정차 이후 다른 판정이 필요하다. 외부 근거: Renault의 구간별 W2 https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; https://doi.org/10.1016/j.ejtl.2021.100043 .

### D08. 제약 버전 불일치에 대한 양·음성 oracle

Tamke 데이터에서 no-support 또는 loading-only의 부유 물품이 포함된 상세 해를 찾아 원시 상태 그대로 저장한다. 정확한 파일명·부유 물품 ID는 전체 다운로드가 미수행이므로 not found. 저자 README에 발생 가능성이 명시되어 있다. https://github.com/felicze/3l-cvrp .

재현 패널:
- 원본 해를 논문과 동일 제약 프로파일로 평가: 그 프로파일에서 지지 위반을 강제하지 않음. 다른 위반은 별도 판정.
- 동일 원본을 안전 프로파일로 평가: 부유 HU가 있다면 반드시 FAIL SUPPORT_ZERO.
- 실제 fixture로 1×1×1 m 화물 하나(100 kg)를 2×1×2 m 용기에서 z=0 vs z=0.5로 설정. 동일 총량, 아래 접촉 없으므로 전자는 PASS, 후자는 FAIL. 허용 장비에 의해 지지 중인 작업 중간 상태는 별도 모델이며 여기서는 도로 운송 상태.
- 검증기가 두 프로파일을 구분하지 못하면 논문 해 대조와 운송 승인 둘 다 실패할 수 있다.

### 7.1 기각 기준 및 판정지의 형태

| ID | 양성 | 음성 | 기각해야 할 알고리즘 |
|---|---|---|---|
| D01 | 통로 옆 B | 통로 안 B | 두 배치를 같은 실행 가능성으로 판정 |
| D02 | 승인된 nesting | 허용되지 않은 위치의 겹침 | 모든 겹침 거부 또는 모든 nesting 예외 |
| D03/D03b | D03b 옆 통로 | D03의 국소 후보 및 D03b 앞 차단 | 잔존 HU 순간이동 또는 미래 차단 허용 |
| D04 | 바닥 배치 | 선행 배송품을 지지체로 사용 | 지지체 제거 뒤 검사를 누락 |
| D05 | 중심 대칭 | 중심 편향 | 전체 하중 또는 면적만 검사 |
| D06 | 견인차 1 | 견인차 2 | 적재 상태 캐시로 견인차 교환 후 승인 |
| D07 | S1 후 750 kg | S1 후 1750 kg | 출발 또는 총량만 확인 |
| D08 | 바닥 지지 | 공중 부유 | 지지 없는 안전 해 승인 |

예시 인증서(합성 기대값; 실제 엔진 결과 아님):

~~~json
{
  "case": "X029-D07-minus",
  "sourceProfile": "synthetic-static-axle-v1",
  "stopId": "S1",
  "state": "post-delivery-before-road",
  "trailerId": "T",
  "tractorId": "C",
  "removed": ["A"],
  "remaining": ["B"],
  "cargoMassKg": 1000,
  "trailerTareKg": 2000,
  "rearAxleMassEquivalentKg": 1750,
  "rearAxleLimitKg": 1600,
  "expected": "FAIL",
  "reason": "POST_STOP_AXLE"
}
~~~

합성 양·음성 쌍의 평가는 사전에 판정표를 고정한다. 제약을 하나라도 위반한 계획은 적재율이나 OTIF가 개선되더라도 실행 가능으로 승인하면 안 된다. 모델 내 불가능과 실차 안전의 절대적 보증은 구별한다.

## 8. 재현 실행과 등록 방식

### 8.1 다운로드 이후 보존해야 할 자산

아래는 프로젝트 권고 스키마이며 기존 구현 완료 주장이 아니다.

| 층 | 레코드 | 보존 항목 |
|---|---|---|
| SourceAsset | 데이터·코드·논문·체커 분리 | DOI, full URL, 날짜, branch/tag/commit, 파일 SHA256, byte count, 라이선스/예외 |
| Instance | 원시 파일+정규화 결과 | 원시 단위, coordinate convention, HU/stack/stop/vehicle ID, 회전 및 제약 토글 |
| ConstraintProfile | 문제 정의 버전 | no-overlap, support, load-bearing, fragility, access, rehandling, nesting, axle, time; 각 한도와 검사 시점 |
| SolutionCertificate | 후보 배치와 실행 증거 | 원본 솔버 버전, 좌표, 방향, 정차 순서, 동작, 전후 상태, 접촉 및 축하중 |
| OracleVerdict | 외부/자체 독립 결과 | PASS/FAIL/UNKNOWN, 이유, 실패 정차/동작, 증거 좌표·힘 |
| Experiment | 짝 실험 | 입력 해시, 시드, 시간 제한, 계산환경, 목적값과 분모, 재현 로그 |

자료의 구체적 계기가 되는 공개 구조: https://github.com/felicze/3l-cvrp (instances, parameter files, detailed solutions and logs); https://github.com/CorinnaKrebs/SolutionValidator (Instance, ConstraintSet, Solution); https://github.com/renault-iaa/challenge-roadef-2022 (inputs, outputs, checker).

외부 checker가 받지 않는 랙 제약은 not applicable로 표시하여 해당 자료가 검증할 수 있는 부분만 일치 여부를 집계한다. 프로젝트 전체 승인에서는 필요한 값이 없으면 UNKNOWN. 독립 검증기의 입력 변환도 시험해야 한다. 예: mm→m→mm round trip, +X/-X 축 뒤집기, 방향 코드 mapping, 정차 ID→group 변환, 장부 질량과 HU 질량의 합 일치, nesting 실제 높이 및 중복 ID 검사.

### 8.2 배포 단계별 판정

| 단계 | 입력 | 통과 기준(제안) |
|---|---|---|
| S0 취득 | 각 공개 원본과 라이선스 | 해시·버전·크기·권한 미확인 자산은 candidate |
| S1 작은 판정지 | D01–D08 및 PackingSolver 문서 예제 | 모든 선언된 양성 PASS, 음성 FAIL; 필수 입력 누락 UNKNOWN |
| S2 기하/정보 | Q4RealBPP, BED-BPP 샘플 | 모형별 공개 결과와 별도 대조; 실제 강도/하역 미지원 항목 기록 |
| S3 상세 해 | Tamke 95조건 및 Krebs 자료 | 동일 제약 프로파일로 독립 checker 결과, 불일치 원인 기록 |
| S4 자동차 규모 | Renault A→B→C/X | 공식 checker에 제출 가능한 동일 형식, W2 구간 검증; 성능과 목적값 보고 |
| S5 회수/시간창 | 3L-PDP 및 2024/2026 Leloup 패키지 | 연속 적재 위치 불변성, 수거·배송·시간창, 반출 및 삽입 증거 |
| S6 현장 보정 | 실제 랙 도면·강도·도크·차량 | 승인 데이터·실측 없이 안전 인증 완료 선언 금지 |

각 단계의 원시 데이터를 게임 저장소에 통째로 복제하기 전에 권한을 확인한다. 이 연구 커밋은 보고서만 포함하며 데이터나 코드를 복제하지 않는다.

### 8.3 정량 평가

N_bad는 oracle FAIL 사례 수, N_good은 oracle PASS 사례 수, N_all은 평가 전체 계획 수, N_accept는 알고리즘 PASS 계획 수. 각각 무차원 비율을

$$
FAR={\#(\mathrm{oracle\ FAIL}\wedge\mathrm{algorithm\ PASS})\over N_{\rm bad}},
\quad
FRR={\#(\mathrm{oracle\ PASS}\wedge\mathrm{algorithm\ FAIL})\over N_{\rm good}},
$$
$$
UR={N_{\rm UNKNOWN}\over N_{\rm all}},\qquad
UnsafeAccept={\#(\mathrm{accepted\ plan\ with\ any\ hard\ violation})\over N_{\rm accept}}.
$$

정차 단위는 N_stop을 실제 검사한 정차 수, N_action을 실제 검사한 취급 동작 수로 따로 정의해 위반 건수를 각 분모로 나눈다. 한 계획 내 여러 위반의 중복 카운트와 계획당 최소 한 번 위반을 구분한다. 빈 분모는 N/A. 알려지지 않은 결과는 PASS/FAIL 이진 비율에 몰아넣지 않는다. 안전 합격 게이트는 합성 음성 오승인 0건과 필수 양성 모두 통과, 미확인 필수 항목 승인 금지. 유한 테스트 0건은 일반적 사고 가능성 0의 증명은 아니다.

외부 대조에서, 최소화 문제의 공인된 하한 LB 및 실행 가능 상한 UB를 모두 확보한 경우에만

$$
\mathrm{gap}=100\,{UB-LB\over \max(|UB|,\epsilon)}
$$

을 별도 보고한다. epsilon은 0 분모 방지용 사전에 명시한 양의 목적단위 값; 원 저자의 gap 정의와 다를 수 있으므로 출처 보고값과 구별한다. exact oracle가 판정하지 못했을 때 NO_WITNESS/UNKNOWN을 반환한다. 출처의 정확 해 및 로그·하한 활용 근거: https://doi.org/10.1016/j.ejor.2025.10.010 ; https://doi.org/10.1016/j.ejor.2024.10.020 . 안전 게이트 이후에만 동일 시드·동일 주문·동일 정보에서 OTIF, 정지/지각 비용, 트럭 비용, 평균 및 최저 정차별 이용률을 비교한다.

## 9. 증거의 빈칸과 조사 한계

| 미확인 증거 | 판정 | 확보 방법/관련 배포 |
|---|---|---|
| 지정 BMW·Škoda·Toyota·Hyundai 공장별 실제 랙 접촉 패치와 포스트별 승인 힘 | not found | 승인 규격·실측 필요; Renault 자료는 별도 업체 모델 https://roadef.org/challenge/2022/en/instances.php |
| 해당 랙의 충격·진동·피로와 물품별 파괴 강도 실험 데이터 | not found | 별도 실차 또는 포장 시험 |
| 실제 공장 간 혼재 회수·배송 좌표/하역 동작/시간·축하중 전체를 함께 기록한 공개 자료 | not found | 3L-PDP는 계산 인스턴스, https://doi.org/10.1016/j.ejor.2017.05.034 |
| Q4RealBPP v3 원시 파일 해시·개별 개수·단위 | not found | https://data.mendeley.com/datasets/y258s6d939/3 직접 접근 타임아웃, 비교 페이지 확인 |
| Q4RealBPP 완전 공개 원본 솔버 | not found | https://doi.org/10.1038/s41598-023-39013-9 ; 독점 혼합 솔버 |
| BED 전체 JSON의 별도 라이선스 및 논문 점수의 독립 재현 | not found | https://floriankagerer.github.io/dataset/ ; 코드 MIT와 구분 |
| Renault 데이터·checker 재배포 권한, 전체 파일 크기 및 checker 결함 이력 | not found | https://github.com/renault-iaa/challenge-roadef-2022 ; 공식 사이트/저작권자 확인 |
| 3L-PDP 후보 저장소 정식 릴리스·라이선스·논문과 일치 여부 | not found | https://github.com/celiomesquita/3L_PDP_public ; 검색 노출만 확인 |
| Leloup 2024 라이선스 및 2026 패키지 전체 코드의 실행 의존성·파일 해시 | not found | https://doi.org/10.17632/y9rf4nj7rd.1 ; https://doi.org/10.17632/pt8dydr77x.1 ; 직접 페이지 cache miss |
| Tamke 논문 extreme point 휴리스틱 원본 | 공개 저장소에 포함되지 않음 | https://github.com/felicze/3l-cvrp |
| 본 보고서의 솔버 실행 결과 및 실제 엔진 통합 | 미수행 | §7 합성 판정지 및 §8 재현 순서 제안 |

확인 과정의 구체적인 접근 제한: 기존 총론은 GitHub에서 읽었으며 공개 씨앗 3개는 각각 열기를 시도했다. PMC는 브라우저 확인, Mendeley v3와 일부 후속 데이터는 타임아웃/cache miss여서 기관 원문, 검색에 노출된 저자 메타데이터 및 공식 비교 페이지로 보완했다. Renault 공식 PDF의 p.2와 p.4 이미지 및 텍스트를 확인했으나 p.8/9의 이미지 요청은 실패하여 해당 축하중 부분은 PDF 텍스트와 공식 문서 기호를 이용했다. 모든 라이선스가 확인된 것은 아니며 원시 파일 전수조사나 실제 코드 실행 결과는 제공하지 않는다. D03의 실패 후보, D04의 목적지 변경 변형, D05의 물성 변이는 단순 동일 배치 양·음성 비교와 구별해 명시했다. 선택한 제약 프로파일·시험 수치·우선순위는 사용자 제공 실제 제원이 아니라 이 연구의 명시적 설계 결정이다.

## 10. 최종 권고: 공개 증거 시각이 우리 판에서 바꾸는 것

| 바꾸는 것 | 근거 URL |
|---|---|
| 자동차 랙/포장·도크·축하중의 1차 공개 기준을 Renault 대회로 추가 | https://roadef.org/challenge/2022/en/instances.php ; https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf |
| 후보 생성기로 MIT PackingSolver boxstacks 검토, 제한 없음 기본값을 승인 데이터로 대체 | https://github.com/fontanf/packingsolver ; https://fontanf.github.io/packingsolver/boxstacks.html |
| 동일 입력의 5가지 제약 변형 및 상세 해를 정확 판정용으로 추가, 제약 불일치 보존 | https://github.com/felicze/3l-cvrp ; https://doi.org/10.1016/j.ejor.2025.10.010 |
| 자체 검사기와 GPLv3 외부 SolutionValidator 교차 비교, 프로파일과 해를 분리 | https://doi.org/10.1007/s10479-023-05238-0 ; https://github.com/CorinnaKrebs/SolutionValidator ; https://doi.org/10.24352/UB.OVGU-2020-139 |
| 하역 후 상태 및 수거 삽입 이후 미래 정차의 위치 불변·접근성 검증 | https://doi.org/10.1016/j.ejor.2017.05.034 ; https://doi.org/10.17632/y9rf4nj7rd.1 ; https://doi.org/10.17632/pt8dydr77x.1 |
| 견인차/트레일러/화물의 질량과 모멘트를 분리하고 주행 구간마다 재검사 | https://www.euro-online.org/media_site/reports/challenge_ROADEF_2022_Version_1.6.pdf ; https://doi.org/10.1016/j.ejtl.2021.100043 |
| Q4RealBPP는 작은 제약별 합성 데이터, BED-BPP는 순서·안정성 비교에 한정 | https://data.mendeley.com/datasets/compare/y258s6d939 ; https://floriankagerer.github.io/dataset/ ; https://github.com/floriankagerer/bed-bpp-env/tree/paper-implementation |
| 지지 비단조성·승인 nesting·포스트 힘·교환·하역 차단의 자체 음성 시험에서 하나라도 승인 시 기각 | https://doi.org/10.1016/j.ejor.2025.10.010 ; https://fontanf.github.io/packingsolver/boxstacks.html ; https://doi.org/10.1111/itor.70264 ; §7 자체 합성 판정지 |
| 외부 수치를 랙 실측 안전 계수로 옮기지 않고 원본 해시·권한·결함·적용 범위를 별도 등록 | https://doi.org/10.1016/j.dib.2023.109309 ; https://doi.org/10.1177/02783649231193048 ; https://github.com/felicze/3l-cvrp |
