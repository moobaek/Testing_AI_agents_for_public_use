---
id: Q114-webgpt-data
question_id: Q114
domain: logistics
source: webgpt-data
title: 빈 차 재배치 — 머무름 · 차고 복귀 · 미리 옮기기
origin: 무백 2026-11-28 17:18 "문서함 다양한 시각 연구 조사로 꽉 채울거야" · "더 찾을꺼 해서 웹지피티로 조사해" — 세트 완성 점수 측정 뒤 열린 문제에서 뽑음
---
# Q114 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# Q114 보완 연구 — 공차의 머무름·허브 복귀·예측 재배치를 검증할 재사용 가능한 근거

조사 기준일: 2026-11-29. 범위: 공개 데이터, 벤치마크 인스턴스, 공개 구현, 재현 패키지, 경진대회 및 그 자료에 연결된 비교 결과만. Deep Research 미사용.

## 0. 결론: 공개 근거로 무엇을 검증할 수 있는가

기존 일반 조사인 research-loop/results/Q114/webgpt.md를 GitHub master에서 읽었다(읽은 파일의 blob SHA: 84bdf9cd19b6788343eaa2e731f5c8818bffb176, https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q114/webgpt.md ). 일반 보고서의 Powell 차량 배분 이론, 고전 대기 전략, 자동차 운송 연구, Huawei DPDP, RinSim, dvrpsim, Jeong–Chae 자료의 소개는 반복하지 않는다. 이번에는 특히 일반 보고서에 없었던 다음 근거를 추가한다.

- **실물 화물 운송의 외부 표본: DT-DISPO.** 독일 운송사 두 곳의 TMS 운송 기록 31,352건을 CSV 2.5 MB로 공개했다. 화물 OD 불균형, 시간창, 차량별 업무 연결을 검증할 유력한 자료이다. 다만 주문 공개 시각과 적재량, 생산 결과는 확인되지 않으며 위치와 날짜가 익명화되어 있다. 따라서 과거 실적을 미래에 알고 있는 정책이나 공차 정답지로 쓰면 안 된다. Winkler et al. (2026), Data in Brief 67, 113019: https://doi.org/10.1016/j.dib.2026.113019 ; 데이터: https://zenodo.org/records/19052657 .
- **실물 트럭의 주행·정차 측정: DT-CARGO.** N3 트럭 54대, 약 126만 km의 기록. 속도 및 주행 구간의 물리적 분포, 차고지 종료 여부, 기록 누락 등을 검산할 수 있다. 운송 주문과 직접 연결된 공차 여부의 정답은 없다. Balke & Adenaw (2023), Data in Brief 48, 109246: https://doi.org/10.1016/j.dib.2023.109246 ; https://github.com/TUMFTM/dt-cargo ; https://zenodo.org/records/16411298 .
- **재배치 정책 자체의 공개 구현: FleetPy.** 머무름(재배치 없음)과 여러 예측/반응형 재배치의 비교 연구가 있으며, 실제 소스 트리에 재배치 전용 모듈이 존재한다. Chicago, Manhattan, Munich용 벤치마크와 연구 패키지 제공. 승객 운송을 대상으로 하므로 생산 정지비는 검증하지 못한다. Engelhardt, Mahmassani & Bogenberger (2023), arXiv:2308.05507, https://arxiv.org/abs/2308.05507 ; Engelhardt et al. (2026), European Transport Research Review 18, 52, https://doi.org/10.1186/s12544-026-00823-3 ; https://github.com/TUM-VT/FleetPy .
- **엄격한 온라인 평가의 재현 사례: EURO Meets NeurIPS 2022.** 요청을 시간별로 공개하는 별도 환경, 제어기, 기준 솔버와 비공개 평가 사례를 사용했다. 다만 차량 수 제한 없는 depot-route 문제여서 고정 차량 공차 재배치의 직접 벤치마크는 아니다. Kool et al. (2022), NeurIPS Competitions Track, PMLR 220, 35–49: https://proceedings.mlr.press/v220/kool23a.html ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart .
- **추가 공개 구현: SUMO의 정차/대기장/이동 제어, Gammelli 등의 그래프 기반 재배치.** 전자는 이동 중 방향 전환과 물리적 대기를 검산할 도구, 후자는 수요-공급 배분 및 외부 네트워크 홀드아웃의 재현 사례이다. https://eclipse.dev/sumo/docs/Simulation/Taxi.html ; https://github.com/DanieleGammelli/gnn-rl-for-amod .

**핵심 판정:** 공개 자료로 외부 검산 가능한 것은 (1) 운송 수요와 접근·대기·주행 물리의 현실성, (2) 미래 정보 누설 없이 세 팔을 실행하는 알고리즘의 동작, (3) 일부 대체 도메인의 서비스 및 공차비 상충관계이다. 지정 자동차 공장에서 생산 BOM과 운송을 동시에 기록하고 세 정책을 비교한 공개 원시 데이터, 정확한 라인 정지·작지 수량 가중 지각 비용을 포함한 공개 정답지, 그리고 이에 대응하는 재현 가능한 실측 인과 효과는 **not found**. 이 결론은 공개 자료를 검산한 범위에 한하며 존재하지 않는다는 증명은 아니다.

따라서 Huawei는 공장 간 운송 구조의 외부 기준으로 유지하고, DT-DISPO/DT-CARGO를 입력 현실성 검증에, FleetPy를 독립 재배치 기준 구현에, EURO 대회를 평가 격리에 사용한다. 생산 결과의 최종 채택은 TAKT 자체 보류판에서만 판정한다. 이 우선순위는 조사자의 제안이지 외부 기관의 권고가 아니다.

### 0.1 조사 과정과 근거의 등급

검색어: dynamic pickup delivery freight public dataset transport management system; truck empty repositioning benchmark; heavy duty truck GPS anonymized data; idle vehicle rebalancing reproducible simulator; vehicle routing dynamic competition held-out; FleetPy predictive repositioning; open source taxi idle behavior. 논문·데이터 저장소 메타데이터·공식 대회 규칙·원 코드/README를 대조했다. 공개 구현은 실제 실행과 구별한다. 외부 패키지를 다운로드/설치하여 실행하거나 전체 CSV의 행별 검증을 수행하지 않았다. 논문과 저장소에 실린 규모, 비교 결과를 보고한다. ZIP 실제 체크섬 계산 및 코드 테스트: not found(이번 조사에서 미실행).

Zenodo 일부 페이지 직접 열기에서 HTTP 429가 발생했고 API/DataCite의 직접 열기도 성공하지 못했다. 검색에 노출된 공식 레코드의 파일명·크기·MD5를 이용하되, 명시적 라이선스명이 보이지 않은 것은 not found로 기록한다. DT-DISPO는 출판사 및 PMC의 원문 검색 텍스트와 공식 레코드를 교차 확인했다. 일부 PMC 직접 열기도 실패했다. FleetPy 재배치 모듈 및 DT-CARGO LICENSE는 GitHub 플러그인으로 원 파일을 확인했다. PDF 도표를 추정하지 않고 HTML 원문에 서술된 수치를 사용했다.

| 등급 | 정의 | 이번 자료의 예 |
|---|---|---|
| E1 실제 측정/관측 | 실제 운송기록 또는 센서 기록이 공개되며 측정·처리 방법이 밝혀짐 | DT-DISPO, DT-CARGO |
| E2 공개 모사/벤치마크 | 동일 입력과 정책을 독립 실행할 수 있는 환경 및 코드가 제공됨 | FleetPy, Huawei, EURO |
| E3 논문 비교만 | 비교 수치가 존재하지만 코드나 정확한 원시 입력의 공개가 확인되지 않음 | Pouls et al.의 FDR 연구 |
| E4 검증 제안 | 이번 보고서가 정한 데이터 가공, 지표, 시험 또는 판정 계약 | 아래 TAKT 계획 |

E1이 항상 E2보다 정책 비교의 증거력이 강하다는 의미가 아니다. E1은 실제 관측의 외부 타당성을, E2는 고정 조건의 반사실적 비교 가능성을 뒷받침한다. E3를 완전 재현 가능하다고 부르지 않는다. E4는 새로운 실험 가설로만 등록한다.

## 1. (a) 데이터가 관측해야 하는 의사결정

일반 보고서의 RETURN, STAY, STATIC, PROACTIVE 정의를 그대로 유지한다. 이번 시각의 추가 사항은 데이터로 확인할 수 있는 필드를 엄격히 분리하는 것이다.

| 필드 | 단위/의미 | 외부 자료에서 확인되는 것과 한계 |
|---|---|---|
| request_id, origin, destination | 운송요청 식별자, 픽업/인도 노드 | DT-DISPO의 운송구간 OD·운송계획. 차량의 실제 적재/하역 이벤트와 같은 것은 아님. https://doi.org/10.1016/j.dib.2026.113019 |
| release_at, known_at | 요청 공개/예고 정보가 가용해진 시각 | Huawei 및 EURO의 환경이 공개하는 정보. DT-DISPO의 계획 시간창을 주문 생성 시각으로 해석할 근거 not found. https://arxiv.org/abs/2202.01256 ; https://ortec.github.io/euro-neurips-vrp-2022/ |
| vehicle_id, available_at, position | 개별 차량·가용 시각·실제 위치 | DT-DISPO의 차량 배정은 관측된 운영의 결과이고, DT-CARGO의 위치는 의미분류/클러스터 및 구간 정보로 익명화되어 있다. https://github.com/TUMFTM/dt-cargo ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ |
| load_qty, commitments | 차량 적재량(개·팔레트·kg 등 원 단위), 확정 업무 | DT-DISPO 적재량 없음. Huawei에는 용량과 주문/경로 정보가 있지만 생산 BOM은 없음. https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://arxiv.org/abs/2202.01256 |
| empty_action, target, planned_at | 공차가 새 요청 없이 대기/복귀/예측 이동하는 행동과 결정 시각 | FleetPy의 별도 repositioning 모듈과 SUMO의 idle 제어를 참조. 실제 화물 TMS 기록에서 행동 이유 라벨은 not found. https://github.com/TUM-VT/FleetPy/tree/main/src/fleetctrl/repositioning ; https://eclipse.dev/sumo/docs/Simulation/Taxi.html |
| parking_cap, dock_cap, service_end | 대기장·도크 상한(대), 서비스 종료 시각 | Huawei에 도크 제약; SUMO에는 parkingArea. 두 자료의 시설 대기가 동일한 것은 아님. https://arxiv.org/abs/2202.01256 ; https://eclipse.dev/sumo/docs/Simulation/Taxi.html |
| production_stock, BOM, work_order, due | 재고, 동시 필요 품목, 작지, 납기 | 지정 자동차 공장에 대한 연결 공개 자료 not found. TAKT에서만 별도 계측. |

정책 정보집합을 $\mathcal F_t$라 하면, 데이터 수입기는 물리적으로 파일을 먼저 읽더라도 정책에 전달할 때에는 release_at 또는 사전 예고 known_at이 $t$ 이하인 레코드만 반환해야 한다. 이는 이 보고서의 검증 계약이다. 원래 데이터의 계획상 시작시각을 $r$로 두고 공개 시각이 없다면 $a=r-L$ ($L$은 별도로 생성한 사전예고 틱)로 정의한 합성 버전을 만들 수 있다. $L$ 분포의 관측 근거가 없으면 not found로 두고 합성 실험 조건임을 명시한다. 모든 팔에서 같은 합성 공개 시각을 사용한다. 실제 도착/완료 기록, 기존 배정 차량 ID는 정책에 입력하지 않고 관측 결과 대조에만 사용한다. source: EURO의 온라인 정보 공개 규칙 https://ortec.github.io/euro-neurips-vrp-2022/ ; DT-DISPO의 TMS 필드 정의 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ .

공차 정의는 적재량 0인 주행이다. 위치 이동 원인을 (R) 투어 후 강제 허브 복귀, (P) 미래 수요를 위한 사전 이동, (A) 이미 확정된 픽업으로의 접근, (M) 정비·교대 등 의무 이동으로 상호 배타적으로 분류한다. 화물 여부 및 빈 회수용기 운송의 정의는 우리 엔진 원장 계약에 따른다. 승객 운송에서도 재배치와 픽업 접근을 함께 empty VKM으로 집계하는 예가 있다(Engelhardt et al. 2023, §6: https://arxiv.org/abs/2308.05507 ). 정책 구분의 관측 단위는 투어 종료 이벤트이지 단순히 차량이 차고지에서 멈춘 횟수가 아니다.

## 2. (d-1) 새로 찾은 실물 화물 데이터

### 2.1 DT-DISPO — 독일 도로 화물 운송 TMS 기록

**문헌:** Tom Winkler, Marcel Brödel, Laura Heindl, Niclas Klein, Anna Paper (2026), Heavy commercial vehicles’ disposition: Anonymized dataset of German truck freight transport order trips (DT-DISPO), Data in Brief 67, 113019. 2026-06-23 온라인 공개, 8월 권호. https://doi.org/10.1016/j.dib.2026.113019 ; 출판사 https://www.sciencedirect.com/science/article/pii/S2352340926005573 ; PMC 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ .

**입수:** Winkler & Heindl, TUM, Zenodo https://zenodo.org/records/19052657 ; 영구 DOI https://doi.org/10.5281/zenodo.19052657 . Download에서 dataset_hdv_order_data.csv 1개를 받는다. 레코드 메타데이터상 2.5 MB, MD5 fd00233fe87b9f84cbac6245904b7bd8. 다운로드 후 이 값과 일치하는지 검사하고 자체 SHA-256도 기록한다. 이번에 실제 바이트를 다운로드하지는 않았다.

**이용 조건:** 논문은 오픈 액세스이나 별도의 데이터 레코드의 Rights/License 문자열은 이번 열람에서 not found(429 및 API 접근 불가). 논문 라이선스를 CSV에 자동 상속시키지 않는다. 원천 회사 데이터 재배포, 상용 제품 번들링, 파생 데이터 공개는 데이터 레코드 조건을 확인하고 필요시 저자 허가를 받은 후 수행한다. Zenodo 공식 이용 안내 https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record .

**규모 및 특징:** 원 자료는 독일 포워더 2곳의 TMS에서 추출되었으며 31,352개 구간 기록, 285개 고유 일자, 120대 고유 차량으로 보고된다. 두 차량군은 37대와 83대, 각각 연속 5개월 및 10개월의 2024년 자료이다. 논문 초록에는 총 운영기간 16개월이라는 표현도 있어 5+10개월과 산술적으로 불일치한다. 16개월을 연속된 단일 관측기간이나 285일의 역산값으로 쓰지 말고 실제 파일을 기준으로 각각 검증한다. 트럭은 N3, 내연기관. 출발/도착 좌표, 계획 시간창, 거리, 배정 차량·운전자 ID를 포함한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://pubmed.ncbi.nlm.nih.gov/42404145/ .

| 재사용 목적 | 구체적 검증 대상 | 한계/알려진 결함 |
|---|---|---|
| 운송 수요 공간 불균형 | 시간대별 출발·도착량, 지역별 출고 집중도, 운송 연쇄의 방향 | 실제 지리 좌표가 이동됨. 원래 BMW/Skoda/Toyota/Hyundai 공장 주소로 역매핑 금지 |
| 시간창·거리 분포 | 거리별 수요량, 계획 시간창의 폭, 장거리/단거리 혼합 | 원래 달력/계절의 정합성이 익명화로 가려짐. 실제 운송 소요시간/실시간 요청 공개시각으로 단정 금지 |
| 차량별 운송 연결 | 차량별 과거 업무 순서, 주어진 자료에 존재하는 차량 수·경로 | 적재량 없음. 용량 및 공차 플래그를 복원할 수 없음. 기존 차량 배정 자체가 과거 정책의 결과 |
| 예측 모델 평가 | 과거 날짜만으로 다음 구간의 출발 수요 빈도 예측, 다른 운송사에서 전이 검증 | 관측된 운송 건은 체결/배정된 운송의 표본일 수 있다. 미체결·미처리 요청의 완전성 not found |
| 원 데이터의 결함 검사 | 필수 필드 누락, 중복, 음수 거리, 비정상 구간, 일자 및 차량 연속성 | 저자가 출발·도착·시간창 누락 기록을 제거했으므로 원래 누락률 및 제거된 주문의 특성 not found |

출처: 논문 Data Description, anonymization 절 및 Table 2, https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ . 저자들은 위치 익명화(클러스터 등거리 변환과 이동 방식)를 사용하며, Table 2에 거리의 중앙 오차로 6.1/5.8 km를 보고한다. 이 값은 두 자료의 익명화 오차에 관한 것이지 트럭 운행 오차 허용 기준이 아니다. 원래 특정 공장 입구나 도크에 도착해야 하는 km 단위 이하 근거리 문제에는 특히 부적합하다. 실제 원 좌표, 원 달력, 적재량, 진짜 의사결정 시점, 실제 적재 여부, 정비·휴식 원인, 생산 중단비: not found.

#### 2.1.1 TAKT용 가공 실험(제안)

운송 데이터를 $r=(o_r,d_r,b_r,e_r,v_r,k_r)$로 정규화한다. $o_r,d_r$는 익명 공간 클러스터, $b_r,e_r$는 해당 기록에 명시된 계획 시간창의 경계(초 또는 틱), $v_r$는 관측된 차량 ID, $k_r$는 보고 거리(km). 정확한 필드명과 계획상 출발·도착 시간창의 차이는 다운로드 후 Table 1과 검증한다. 혼동을 막기 위해 이 기호는 가공 계약이지 CSV의 실제 헤더명이 아니다.

1. 운송사 별로 독립 ID 공간을 유지한다. 동일 차량 ID라도 다른 운송사의 기록과 합치지 않는다.
2. 원본 거리 필드를 보존한다. 익명 좌표를 기반으로 새로 거리행렬을 만들었을 때 원래 기록 거리와 대조한다. 특정 원래 도로망을 복구했다고 주장하지 않는다.
3. 시계열의 앞 구간으로만 출발지·시간대 빈도를 학습하고 뒤 구간으로 시험한다. 익명화 후 상대적 일자 순서를 보존한다는 저자의 조건은 사용하되 실제 주말/교대/계절명은 복구하지 않는다.
4. 첫 운송사 학습 → 두 번째 운송사 홀드아웃을 별도 시험으로 추가한다. 두 운송사 자료의 합산 통계로 모델이나 공간 클러스터를 먼저 맞추지 않는다.
5. 과거 배정 차량·결과·미래 OD를 숨기고 합성 공개 시각을 생성한다. 적재량의 실제 분포를 알 수 없으므로 초기 시험은 '요청 한 건=한 대의 운송 작업'이라는 별도 합성 가정 또는 단순 차량 할당 문제로 한정한다. 원본에서 얻은 적재량이라고 표시하지 않는다.
6. 동적 수요로 시험한 결과는 real-OD / synthetic-release / synthetic-load로 구분하여 저장한다. BMW 비용 효과나 해당 운송사의 실측 정책 효과라고 표현하지 않는다.

### 2.2 DT-CARGO — 독일 대형 트럭 GNSS 및 구간별 운행

**문헌:** Georg Balke, Lennart Adenaw (2023), Heavy commercial vehicles' mobility: Dataset of trucks' anonymized recorded driving and operation (DT-CARGO), Data in Brief 48, 109246. https://doi.org/10.1016/j.dib.2023.109246 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ .

**데이터 및 접근:** 원 버전 https://zenodo.org/records/7599687 (2023-02-02, dt_cargo.zip 5.7 GB, MD5 6d04f09dd018e802b85f04e1b324959b). 별도 2025 버전 https://zenodo.org/records/16411298 (dt-cargo.zip 9.7 GB, MD5 bc8899b026b2e2e427abbd635c4b173f). 서로 다른 버전의 파일 구조/행 수가 동일하다고 가정하지 않는다. 메타데이터, 시각화 노트북 및 작은 예시는 https://github.com/TUMFTM/dt-cargo 에서 받는다. 환경 파일과 main.ipynb가 있으며 README에서 conda env create -f environment.yml, conda activate dt_cargo, Jupyter kernel 등록을 설명한다. 전체 속도 기록은 저장소가 아니라 Zenodo에 있다.

**이용 조건:** GitHub LICENSE 원문을 플러그인으로 확인했다(blob SHA e6e27e4e6a4414bb94df240f952c71f7e3ed21f2). ODC ODbL(Open Database License) 텍스트이다. 데이터베이스의 이용·변경·공유 조건, 공개 파생 DB의 동일조건 및 표시 의무를 검토해야 한다. 해당 라이선스 §2.3은 소프트웨어 프로그램에 대한 권리를 부여하지 않는다고 명시한다. 따라서 이 저장소의 분석 코드에 MIT/Apache가 적용된다고 판단할 수 없으며 독립 소프트웨어 라이선스는 not found. 두 Zenodo 버전 각각의 별도 권리 표시는 이번 열람에서 not found. https://github.com/TUMFTM/dt-cargo/blob/main/LICENSE ; https://opendatacommons.org/licenses/odbl/1-0/ .

**규모:** N3 트럭 54대, 독일의 4개 운송 차량군, 약 1.26 million km, 측정 주파수 10 Hz. 출판 논문은 약 7개월의 기록으로 서술하고 공식 Zenodo 설명은 12개월이라고 적고 있어 기간 불일치가 있다. 기간은 원본의 min/max timestamp, 차량별 관측 기간, 데이터 공백률로 검증할 항목으로 남긴다. 표본은 센서 위치·속도를 수집한 뒤 위치 좌표를 제거하고 구간별 통계와 위치 의미 분류를 제공한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC10293978/ ; https://zenodo.org/records/7599687 .

| 공개 테이블 또는 필드 | 단위/의미(README) | 우리 검산 |
|---|---|---|
| fleet.csv, vehicle_id, fleet_test_id | 개별 트럭, 차량군 | 차량 단위 집계 및 군별 분리 |
| total_mass_with_trailer | kg, 총 조합 중량 등급(GCW rating) | 실제 화물 중량이 아님. 적재/공차 분류에 사용 금지 |
| tracks.csv: track_id, tour_id, start_time, stop_time | 구간·투어 ID, 시각 | 주행 구간 순서, 지속시간, 구간 간 공백 |
| distance, track_gap | m | 실제 구간 거리와 기록 공백의 분리. track_gap을 공차거리로 대체하지 않음 |
| avg_speed, max_speed | m/s | 평균·최대 속도, 단위 변환 시험 |
| n_signal_loss, d_signal_loss, r_signal_loss, avg_hdop | 신호 누락 횟수, m, 비율, m(README 단위) | 품질 필터와 누락 감도 |
| home_base, industrial_area, rest_area, service_area_fuel, long_haul, cid | 구간 종료 의미 분류 및 클러스터 | 차고지·산업지·휴게지 종료 빈도와 정차/이동 가설 |
| speed.csv / speed/{vehicle_id}/{track_id}.csv | 10 Hz 속도, 시각 및 정밀도 | 거리-시간 적분, 30초 단위 집계의 손실 확인 |

필드 원문: https://github.com/TUMFTM/dt-cargo/blob/main/README.md . README에는 원 Zenodo 링크가 TODO로 남아 있어 논문/레코드 DOI를 별도로 저장해야 한다. README에서 epoch는 초, 속도는 m/s로 표시되므로 실제 10 Hz 표본 간격과 timestamp 정밀도·중복을 직접 확인할 것을 권고한다. 신호 누락과 위치 익명화는 저자가 명시한 자료 특성이며 소프트웨어의 발견된 버그를 뜻하지 않는다.

#### 2.2.1 30초 틱 검산 방법(제안)

측정 속도 $u_k$ (m/s), 관측시각 $s_k$ (초)로부터 신호가 유효한 인접 표본 사이에 대해 사다리꼴 적분을 한다.

$$d_{\rm obs}=\sum_{k\in \mathcal V}(u_k+u_{k+1})(s_{k+1}-s_k)/2 \quad [m].$$

$\mathcal V$는 유효 간격 집합이다. 신호 공백을 임의로 0 m/s 또는 앞 속도로 장시간 채우지 않는다. 누락시간 및 원본 구간 거리와의 차이를 따로 보고한다.

$$R_{\rm gap}=\frac{\sum_{k\notin\mathcal V}(s_{k+1}-s_k)}{s_{\rm last}-s_{\rm first}}.$$

틱 $t$에 대한 거리 $d_t$는 표본 간 선형 보간 또는 명시적 적분으로 구간 $[30t,30(t+1))$에 포함된 거리이다. $u_t=d_t/30$ (m/s). km는 $d_t/1000$. 이벤트 시각을 각각 올림할 때의 경로 누적 반올림 편향도 별도 확인한다. 엔진이 시간 단계를 기준으로 실제 이동거리와 서비스 시간을 구별하도록 한다. 이러한 식은 측정량의 단위 및 시간 보존을 위해 자체 제안한 수치적 검산이며 논문이 TAKT의 30초 해상도를 검증했다는 주장이 아니다. 입력 필드 근거: https://github.com/TUMFTM/dt-cargo .

차고지 종료율은 유효한 분류가 있는 구간에서만 $\sum \mathbf1(home\_base)/N_{\rm classifiable}$로 산출할 수 있다. 분모는 차량 수나 주문 수가 아니라 구간 수이다. 이것을 빈 복귀율이나 실제 투어마다 허브로 돌아오는 확률로 읽지 않는다. 연속 운행 시간은 트랙 분할 및 신호 공백의 영향을 받으므로 법규 준수의 정답으로 사용하지 않는다. 실제 적재량, 빈 복귀의 의도, 주문·생산 연계: not found.

**판정:** DT-DISPO는 계획/업무의 외부 입력 타당성, DT-CARGO는 주행/정차의 물리 타당성을 각각 검증한다. 두 자료의 트럭 ID와 투어가 연결되어 있다는 근거는 not found. 다른 데이터셋을 ID 유사성만으로 조인하면 안 된다.

## 3. (b,c,d-2) 재배치 직접 비교 및 공개 소스: FleetPy

### 3.1 실행 환경과 소스 확인

**프레임워크 문헌:** Roman Engelhardt, Florian Dandl, Arslan Ali Syed, Chenhao Ding, Santiago Alvarez-Ossorio Martinez, Yunfei Zhang, Hoda Hamdy, Joel Brodersen, Zhipu Chen, Klaus Bogenberger (2026), FleetPy: an open source simulator for reproducible research on mobility-on-demand services, European Transport Research Review 18, 52, https://doi.org/10.1186/s12544-026-00823-3 ; HTML https://link.springer.com/article/10.1186/s12544-026-00823-3 . 최초 공개 설명 Engelhardt et al. (2022), arXiv:2207.14246, https://arxiv.org/abs/2207.14246 .

**소스·라이선스:** https://github.com/TUM-VT/FleetPy , MIT. 소스 다운로드 또는 git clone; conda 환경, 선택적 C++ 경로 계산, 예제 실행 스크립트. 상업용 파생 코드에서도 MIT의 고지 조건을 보존하고 데이터 및 Gurobi 등 외부 솔버 조건은 별도로 검토한다. 공개 코드의 크기(바이트) 및 정확한 2023 논문 커밋: not found. 예제의 규모는 아래 표 참조.

    git clone https://github.com/TUM-VT/FleetPy.git
    cd FleetPy
    conda env create -f environment.yml
    conda activate fleetpy
    python studies/example_study/run_examples.py

위 명령은 현재 README의 예이며 실제 실행은 이번 조사 범위 밖이다. 2026 논문은 FleetPy 1.0.2를 사용했다고 쓰는 한편 재현 안내는 1.0.1 태그 경로 https://github.com/TUM-VT/FleetPy/tree/1.0.1/studies/paper_2025_applications 를 링크한다. 버전 불일치는 잠재적 재현 문제이므로 정확한 SHA 및 라이브러리·솔버 버전을 고정할 것. 논문 §5의 패키지 DOI http://doi.org/10.14459/2026mp1846790 , 연구 ZIP의 내용 및 크기, 별도 라이선스는 직접 확인되지 않아 not found. 논문은 설정·입력·평가 코드·소스·선택적 결과를 함께 패키징하는 방식을 제시한다. https://link.springer.com/article/10.1186/s12544-026-00823-3 ; https://github.com/TUM-VT/FleetPy .

실제 소스 트리 https://github.com/TUM-VT/FleetPy/tree/main/src/fleetctrl/repositioning 에는 다음 모듈이 존재한다.

| 모듈/설정 | 용도 | 검산 범위 |
|---|---|---|
| RepositioningBase.py | 공통 재배치 인터페이스 | 새 레버를 기존 배차와 분리 |
| AlonsoMoraRepositioning.py | 반응형 재배치 계열 | 미래 예측 없이 직전 수요 부족에 반응하는 비교 팔 |
| FullSamplingRidePoolingRebalancingMultiStage.py | 수요 표본과 미래 차량 상태 기반 다단계 배분 | 조건부 예측 재배치의 후보 생성 방식 |
| FullSamplingRidePoolingRebalancingMultiStageReservation.py | 예약을 포함하는 확장형 | 공개 예고와 미공개 요청의 구별 |
| LinearHailingRebalancing.py, PavoneContinuous.py, PavoneHailingFC.py, FrontiersDensityBasedRepositioning.py | 다른 재배치 기준 구현 | 공간 수급 균형의 단순/대체 해법 비교 |
| op_repo_method, op_repo_timestep, op_repo_lock, op_repo_horizons, op_fc_type, op_rp_rebal_n_samples | 메서드, 재배치 주기, 경로 잠금, 예측 구간, 예측 유형, 표본 수 | 우리 실험에서 이동 취소 가능 여부, 재판정 주기 및 예측 정보 효과의 분리 |

모듈명과 설정 문서: https://github.com/TUM-VT/FleetPy/blob/main/Input_Parameters.md . 샘플링 클래스 원문 상단을 GitHub로 확인했다(파일 blob SHA efa25f3177e3c296dc293662ecfae9a7251e26e8). 미래 요청 표본을 만들고 미래 상태를 시뮬레이션하여 공급 부족을 메운다는 구현 설명, OPT_TIME_LIMIT=120, GUROBI_MIPGAP=10^-8 등의 상수가 존재한다. https://github.com/TUM-VT/FleetPy/blob/main/src/fleetctrl/repositioning/FullSamplingRidePoolingRebalancingMultiStage.py . 이 상수는 소스 설정으로서 실측 실행시간이나 우리 판의 최적값이 아니다. 전체 파일의 수학적 정확성 및 최신 코드와 2023 논문 구현의 정확한 동일성은 미검증이다.

### 3.2 공개 입력 자료

| 자료(2025, Zenodo) | 공개 크기 및 식별값 | 실제/합성, 이용 방법 및 한계 |
|---|---|---|
| Manhattan, Engelhardt & Dandl | FleetPy_Manhattan.zip 408.9 MB; MD5 8b11882ae9c6d87f666bf6e006806744 | NYC TLC 2018-11-11~18 기록 중 Manhattan OD, OSM 네트워크. 원본 요청 생성시각과 실제 픽업시각 동일성 not found. https://zenodo.org/records/15187906 ; https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page |
| Chicago, Dandl & Engelhardt | FleetPy_Chicago.zip 344.4 MB; MD5 ab03f64c88dc4f1dba4f84e286e7e520 | Chicago TNC 2022-06-06~12. 논문 필터 후 1,055,772 trips; 12,585 nodes, 27,446 edges, 4,000 access nodes. https://zenodo.org/records/15189440 ; https://link.springer.com/article/10.1186/s12544-026-00823-3 |
| Munich, Engelhardt & Dandl | FleetPy_Munich.zip 144.8 MB; MD5 cf70c1631a8faad46ba4e2f2d7d7f71a | 미시교통모형의 2016 평일 OD 기반 Poisson 합성 수요. 15% 샘플링에서 약 104,000 요청, 5개 시드 및 1/2/5/10/15% 규모 옵션. https://zenodo.org/records/15195726 ; https://link.springer.com/article/10.1186/s12544-026-00823-3 |

입수: 각각 ZIP을 내려받아 FleetPy/data에 풀고 scenario config에서 데이터 경로를 지정한다. ZIP별 독립 라이선스 문자열은 검색 레코드에서 확인되지 않아 not found. 각 원 데이터·네트워크·재가공 ZIP 권리를 확인한다. OSM 데이터는 ODbL 조건을 확인(https://www.openstreetmap.org/copyright); MIT 코드라는 이유로 도시 네트워크·승객 수요가 MIT라고 가정하지 않는다.

논문 2026년 예제는 Manhattan 2018-11-12의 10% 샘플, 21,400건, 180대, 정원 4명, 시뮬레이션/재최적화 60초, 최대 대기 480초, 승하차 30초다. 이는 2026년 예제의 **배차 알고리즘 비교**이며 재배치 효과라고 인용하면 안 된다. 같은 논문은 공개 예제의 승객 탑승이 없는 차량 상태를 idle, 접근, 재배치로 구분한다. 우리 이벤트 상태 분리에 활용할 수 있다. https://link.springer.com/article/10.1186/s12544-026-00823-3 .

### 3.3 재배치 비교의 직접 연결: Engelhardt, Mahmassani & Bogenberger (2023)

Roman Engelhardt, Hani S. Mahmassani, Klaus Bogenberger (2023), Predictive Vehicle Repositioning for On-Demand Ride-Pooling Services, arXiv:2308.05507 (프리프린트), https://arxiv.org/abs/2308.05507 . 논문 §3은 FleetPy를 사용했다고 밝힌다. 현재 공개 구현이 같은 계열의 알고리즘이라는 점은 §3.1에서 확인했으나 당시 exact config와 전체 재현 번들·seed별 원시 결과는 not found. Chicago 2025 ZIP의 날짜 구간과 2023 연구의 §5 날짜는 다르므로 2025 ZIP을 내려받아 동일 논문 결과를 재현했다고 주장할 수 없다.

원 연구의 방법은 구역별 OD 수요 예측으로 인공 요청을 표본추출하고, 실제 운영 배차를 빠르게 근사하여 미래의 미충족 수요를 계산한 뒤 여러 표본에 공통으로 이득인 현재 재배치를 배정하는 방식이다. 다음 표는 원문의 입력과 비교 결과를 요약한 것으로 다른 연구 수치와 합산하지 않았다.

| 항목 | 보고된 조건 또는 결과 |
|---|---|
| 수요 전처리 | Chicago TNC, §5에 06/07/2023으로 표기, 필터 후 127,528 trips, 그중 20% 샘플; OD 구역 내 접근점 및 15분 구간 내 요청시각 샘플 |
| 차량 및 제약 | 250/300/350대 등, 정원 4명, 최대 대기 6분, 우회 허용 40%, 재배치 구역 48개 |
| 기본 재배치 설정 | 900초마다 결정, 2,700초 예측, 3개 표본, 미래 이동 가중치 0.5, 표본 내부 상태 진행 60초 |
| 무재배치와 비교 | 350대에서 무재배치 약 50% 서비스, 재배치 약 93%; 300대 재배치 약 88% 서비스 |
| 자원 이용 | 재배치 조건의 수익 발생 차량시간 14.5시간 이상, 무재배치 조건 11시간 미만으로 서술 |
| 예측 민감도 | 단기 과거 기반 myopic 예측으로 바꿀 때 공차 VKM 지표 약 1~2% 증가라고 서술. 상대 %와 pp 구분 및 정확한 분모 재현 로그는 not found |
| 불리한 조건 | 250대 및 myopic 예측에서는 Hor가 제안 방법보다 조금 더 많은 고객을 서비스. Hor의 공차 이동 지표는 큼 |
| 계산비용 | 예측 60분, 표본 5개 설정에서 평균 최대 약 170초/재배치 단계. 상용 Gurobi 사용; 비교의 간단한 집계형 방법은 몇 초 |
| 원문 출처 | https://arxiv.org/abs/2308.05507 §4–6, 그림에 대한 원문 본문 서술 |

수치의 분모는 승객 서비스 요청이며 생산 작지·OTIF와 다르다. 350대 50%와 93%는 무재배치 대비 약 43pp 차이(반올림 값에서 직접 빼기)라는 대체 도메인 결과이지 자동차 현장 기대값은 아니다. 더구나 운행 중 취소/배차/승객 거절 등의 모사 조건이 있다. 원문은 perfect forecast를 미래 입력 집계로부터 Poisson rate를 만드는 진단 조건으로 정의한다. 실시간 정책이 사용할 수 없는 정보를 포함하며, 최적화 자체의 증명된 성능 한계가 아니다. 900/2700초를 TAKT의 단위로 변환하면 각각 30/90틱이지만 기본값으로 채택하지 않는다. 170초 wall-clock은 170초 simulated time과 다르다.

#### 3.3.1 공개 코드에서 재사용할 수 있는 방법의 수식(독립 구현 제안)

원 논문의 샘플링 구조와 공차 이동의 제약을 보존하되 기존 TAKT 배차를 교체하지 않는 축약 재배치기:

$$N_{ijb}^{(s)}\sim\operatorname{Poisson}(\hat\lambda_{ijb}),\qquad s=1,\ldots,S.$$

$i,j$는 출발/도착 구역, $b$는 미래 시간 구간, $\hat\lambda_{ijb}$는 해당 구간의 예상 요청 수(건/구간), $S$는 독립 수요 표본 수. 이는 원 연구의 구역 OD Poisson 표본 방식에 기반한다. https://arxiv.org/abs/2308.05507 §4–5. 실제 화물 운송의 요청 수가 Poisson이라는 실측 근거는 not found. 생산 일정에서 유래하는 동시 도착이나 일괄 공개는 실제 정보 또는 별도의 합성 burst stress로 비교한다.

가용 차량 $v$가 허용 대기점 $j$에 재배치될 경우 $z_{vj}=1$, 아니면 0. $z_{vi}=1$은 현재 위치 유지, 허브도 후보 중 하나로 둔다. $c_{vj}$는 이동 증분 비용(비용 단위), $F^{(s)}(z)$는 표본 $s$에서 발생하는 미래 비용(이동 증분의 중복 계상 제외), $\mathcal Z_t$는 차량 한 대 한 위치, 주차, 도크, 운전자 및 실제 현재 상태를 만족하는 실행가능 집합.

$$\min_{z\in\mathcal Z_t} \sum_{v,j}c_{vj}z_{vj}+\frac{1}{S}\sum_{s=1}^{S}F^{(s)}(z),\quad \sum_jz_{vj}=1.$$

원 연구가 미래 부족을 표본별로 추정하고 현재 공통 재배치를 선택하는 구조를 차용했다. 식 자체는 TAKT 시험 제안이며 원 논문의 승객 수익 목적함수와 같지 않다. F가 단순 미충족 주문 벌점이면 생산 비용 검증에는 부족하다. 원장 전체를 평가할 수 있을 때 정지와 누적 지각을 포함한다. 유한 계산예산에서는 현재의 STAY를 함께 평가해 후보 실패 시 fallback하도록 한다.

**원 논문 검산할 수 있는 KPI:**

$$SD=1-\frac{d_{\rm fleet}}{\sum_{r\in R_{\rm served}}d_r}.$$

원문의 Eq. (29). $d_{\rm fleet}$는 전체 차량 이동거리(km), $d_r$는 서비스한 승객 요청 $r$의 직접 OD 거리(km), $R_{\rm served}$는 서비스 요청 집합. 분모가 0이면 NA. https://arxiv.org/abs/2308.05507 . 이 지표의 의미는 승차 공유로 개별 이동을 대체할 때의 거리 절감이다. TAKT의 부품별 다품목 적재와 단가 구조가 다르므로 원장의 비용 대체 지표로 채택하지 않는다. 공개 연구의 효용은 공차 이동 증가와 서비스 개선을 동시에 계측하는 실험 구조에 있다.

### 3.4 공개 코드 없는 비교 연구를 재현 가능하다고 분류하지 않기

Martin Pouls, Nitin Ahuja, Katharina Glock, Anne Meyer (2022 온라인; 2025 권호), Adaptive forecast-driven repositioning for dynamic ride-sharing, Annals of Operations Research 350, 235–268, https://doi.org/10.1007/s10479-022-04560-3 ; https://link.springer.com/article/10.1007/s10479-022-04560-3 .

Hamburg, NYC, Manhattan, Chengdu의 관측 OD를 이용하고 NONE/REACT/FDR을 비교했다. Table 10 관련 본문에서 FDR의 평균 거절률은 REACT보다 약 3.5pp 낮았고, NONE은 높은 거절률을 보인다고 보고한다. FDR 30초 재배치 주기 실험에서 평균 한 번 약 80ms로 서술된다. 차량 공급과 예측 수요를 고려하는 MIP의 결과이며 차량 배정·도로·승객 시간창의 조건에 종속된다. 소스·시드별 원시 출력의 공개는 not found; 저자는 코드 비공개 및 데이터 일부 공개라고 직접 명시한다. 논문은 CC BY 4.0, 코드 라이선스 해당 없음, 데이터별 재사용은 해당 원천 규정을 따른다. 전체 정확한 재현 입력 용량: not found.

이 연구는 FleetPy의 소스 존재가 모든 유사 FDR 알고리즘의 구현 공개를 뜻하지 않는다는 음성 사례이다. 원 논문 모형을 독립 작성할 수는 있어도 원 구현 검증과 구분한다.

## 4. (d-3) 추가 소스·경진대회: 서로 다른 검증 층

### 4.1 EURO Meets NeurIPS 2022 — 온라인 컨트롤러와 홀드아웃

Wouter Kool, Laurens Bliek, Danilo Numeroso, Yingqian Zhang, Tom Catshoek, Kevin Tierney, Thibaut Vidal, Joaquim Gromicho (2022), The EURO Meets NeurIPS 2022 Vehicle Routing Competition, Proceedings of the NeurIPS 2022 Competitions Track, PMLR 220, 35–49, https://proceedings.mlr.press/v220/kool23a.html .

**획득:** https://github.com/ortec/euro-neurips-vrp-2022-quickstart , 공식 문제 https://ortec.github.io/euro-neurips-vrp-2022/ , 최종 결과 https://euro-neurips-vrp-2022.challenges.ortec.com/ . 공개 Python 환경, C++ HGS-VRPTW 기준 솔버, instances 폴더, controller.py, environment.py, solver.py, 검증 도구. 인스턴스별 고객 200~1,000개. 출판 요약은 13주 동안 50개 넘는 팀의 참여를 보고한다. 전체 공개 ZIP 크기 및 공개 인스턴스 총수, 결선 hidden case 원본 접근: not found.

**라이선스:** 인스턴스 CC BY-NC 4.0, 코드 MIT(공식 README에 명시). https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://creativecommons.org/licenses/by-nc/4.0/ . 상용 TAKT 제품 또는 영리 목적 데이터셋 번들링에 자동 허용되는 것으로 간주하지 않는다. 라이선스 분리의 가장 명확한 사례이다.

    git clone https://github.com/ortec/euro-neurips-vrp-2022-quickstart.git
    cd euro-neurips-vrp-2022-quickstart
    virtualenv -p python3.8 env
    source env/bin/activate
    ./install.sh
    python controller.py --instance instances/ORTEC-VRPTW-ASYM-0bdff870-d1-n458-k35.txt --epoch_tlim 5 -- ./run.sh

공식 README의 예시다. 현재 환경에서 컴파일/실행 성공은 미검증. 대회가 종료되었으므로 공식 숨은 채점 서버가 현재 이용 가능하다고 약속하지 않는다.

문제 구조: 실제 도로 주행시간을 나타내는 비유클리드 행렬, 고객 위치/수요/서비스시간/시간창, 1시간마다 요청 공개, 시간창을 놓치면 해당 epoch에 반드시 출발하는 must-go 요청. 현재 출발 여부를 선택해 이후 요청과 묶는 것이 문제의 중심이다. 차량 수에 실질적인 상한이 없고 목적은 주행시간(대기 제외) 최소화다. 시간창 이후 서비스 불가, 각 epoch에 제출되는 depot 출발 경로라는 구조 때문에 **고정 29대가 마지막 공장에 남아 다음 운송을 기다리는 문제와 동등하지 않다.** 표준 비용 함수는 다음처럼 표현할 수 있다.

$$C_{\rm route}=\sum_{\text{routes }p}\sum_{(i,j)\in p}\tau_{ij}.$$

$\tau_{ij}$는 순수 주행 duration matrix 값(데이터 단위 사용)이며 대기/생산 정지비/우리 지각비는 아니다. 출처: https://ortec.github.io/euro-neurips-vrp-2022/ . 솔버 코드 https://github.com/ortec/euro-neurips-vrp-2022-quickstart/blob/main/solver.py 에서 instance_seed와 solver_seed 분리, 현재 epoch_instance, must_dispatch, oracle의 사후 정보 사용 및 cost 재검산을 확인할 수 있다. 코드 주석도 휴리스틱 oracle이 증명된 하한은 아니라고 명시한다.

공식 결선 결과에서 Kleopatra 동적 비용 348,831.56, OptiML 359,270.1, Team_sb 358,161.4(대회 비용, 돈 단위 아님). 두 번째와 세 번째의 종합 순위는 정적·동적 양쪽 순위를 평균한 결과이므로 동적 비용 순위와 다르다. https://euro-neurips-vrp-2022.challenges.ortec.com/ . 이 수치는 머무름·복귀·재배치 차이로 인용하지 않는다. OptiML의 소스 https://github.com/N-Wouda/Euro-NeurIPS-2022 는 미래 시나리오를 반복 풀어 출발/연기 여부를 결정하는 비교 구현을 제공한다. 독립 코드 라이선스 및 정확한 데이터 포함 용량은 not found; 해당 repo의 조건을 확인하고 사용한다.

**가져올 것:** 제어기와 정책 분리, 엄격한 시간 제한, 외부 검증기, 시드의 명시적 분리, 공개 훈련과 비공개 최종 시험. **가져오지 않을 것:** 무제한 차량 사용, depot-route 가정, 목적함수 절감률, 모든 요청이 그날 완결되는 조건.

### 4.2 GNN-RL for AMoD — 정책 이식과 비용/서비스의 반례

Daniele Gammelli, Kaidi Yang, James Harrison, Filipe Rodrigues, Francisco C. Pereira, Marco Pavone (2021), Graph Neural Network Reinforcement Learning for Autonomous Mobility-on-Demand Systems, arXiv:2104.11434, https://arxiv.org/abs/2104.11434 . 이번에 확인한 프리프린트의 표 I–IV를 사용한다.

**공개 구현:** https://github.com/DanieleGammelli/gnn-rl-for-amod , MIT, Python/PyTorch, NYC용 JSON 데이터, AMoD 환경, CPLEX 기반 matching 및 rebalancing flow solver. README의 pip install -r requirements.txt, python main.py, python main.py --test=True 참조. IBM CPLEX 설치 및 이용권 필요; MIT 저장소가 CPLEX 사용권을 부여하지 않는다. Chengdu 원 Didi 자료의 재배포 허가, 정확한 전처리 버전·학습 가중치 재현 일치 및 ZIP 크기: not found. 논문은 NYC TLC 2013년 3월 및 Didi 2016년 11월 기록에서 OD 수요율 등을 구축했다고 명시한다. https://github.com/DanieleGammelli/gnn-rl-for-amod ; https://arxiv.org/abs/2104.11434 .

**정책 구조:** GNN으로 목표 가용 차량 분포를 정하고 정수 또는 네트워크 흐름 최적화로 실제 재배치를 만드는 계층 분리. 우리 판에서는 GNN 학습부터 착수할 필요는 없다. 단순 목표 분포를 먼저 만들고 별도 제약 검증기로 실행 가능성을 확인한다.

원 연구 표 I–II(4×4 구역, 통근 수요, 15분 집계 Poisson 수요, 16,000 학습 에피소드, 60 step)는 다음을 보고한다.

| 지역 및 방식 | Reward(원 표) | 서비스 건수(원 표) | 재배치 비용($, 원 표) |
|---|---:|---:|---:|
| Chengdu ED | 12,538 | 41,189 | 3,397 |
| Chengdu A2C-GNN | 15,167 | 40,578 | 1,063 |
| Chengdu zero-shot | 14,791 | 40,646 | 1,467 |
| New York ED | 30,746 | 8,770 | 7,990 |
| New York A2C-GNN | 33,886 | 8,772 | 5,038 |
| New York zero-shot | 33,397 | 8,628 | 4,743 |

출처: https://arxiv.org/abs/2104.11434 §IV-A/B. ED는 균등 분포 재배치 기준이며 무재배치가 아니다. 같은 자료의 성과도 보상과 서비스 건수의 순위가 다르다. 예컨대 Chengdu에서 A2C-GNN의 reward와 재배치 비용은 ED보다 유리하지만 서비스 건수는 적다. 이는 우리 생산 비용과 OTIF를 분리 판정해야 한다는 구조적 사례이며 동일한 수치의 자동차 전이는 금지한다. 표의 reward는 택시 서비스 보상이지 우리 비용 원장과 부호·단위가 다르다. 논문은 NYC↔Chengdu zero-shot 이식 및 4×4→8×8 확대도 시험한다. 우리도 보드 전이를 하되 재학습 여부를 구분하자는 제안의 근거이다.

관련 별도 소스: Gammelli 등의 Graph Reinforcement Learning for Network Control via Bi-Level Optimization (ICML 2023), https://proceedings.mlr.press/v202/gammelli23a.html ; https://github.com/DanieleGammelli/graph-rl-for-network-optimization (MIT). supplychain 및 mobility 디렉터리는 서로 다른 실험이다. 두 모듈이 결합된 자동차 생산 물류 엔진이라는 근거는 not found. CPLEX 의존 및 데이터 라이선스, 파일별 규모는 독립 확인 필요. 단순한 위치 배분의 참조로만 사용한다.

### 4.3 SUMO — 공차 상태 전환과 실제 이동의 독립 검산

Eclipse SUMO 프로젝트 공식 문서 https://eclipse.dev/sumo/docs/Simulation/Taxi.html ; C++ 구현 https://sumo.dlr.de/doxygen/da/dc5/_m_s_device___taxi_8cpp_source.html ; 배포 https://github.com/eclipse-sumo/sumo , https://github.com/eclipse-sumo/sumo/blob/main/LICENSE . 라이선스 EPL-2.0, GPL v2 이상을 secondary license 옵션으로 제공하는 코드이며 외부 라이브러리/자료는 별도. https://github.com/eclipse-sumo/sumo/blob/main/docs/web/docs/Downloads.md . 특정 버전 패키지 크기 및 우리 세 팔에 맞는 예제 인스턴스 총수: not found.

공식 taxi idle 동작은 stop(기본), randomCircling, taxistand를 제공한다. taxistand는 parkingArea 및 rerouter 정의가 필요하며 기본 선택은 첫 항목, 설정에 따라 가까운 대기장 선택도 가능하다. 단일 허브를 유일한 대기장으로 지정하면 복귀 행동의 일부를 검산할 수 있다. 미래 수요 기반 이동은 TraCI 외부 제어로 별도 구현해야 한다. 기본 stop으로 멈춘 차량의 새로운 이동에는 경로 연장, 정차 해제, 새 정차 설정의 순서가 필요하다. randomCircling은 막다른 도로에 갇힐 수 있다는 문서 경고와 기본 8시간 후 종료 설정이 있어 8.6일 시험에 그대로 사용해서는 안 된다. https://eclipse.dev/sumo/docs/Simulation/Taxi.html .

| 독립 시험 | SUMO로 확인할 부분 | 검증할 수 없는 부분 |
|---|---|---|
| 하차 직후 현재 위치 대기 | 네트워크상 차량이 사라지지 않고 대기 | 공장의 자재 부족·생산 |
| 허브 복귀 | 명시한 대기장까지 실제 이동, 공간·주행 시간 | 생산 목적의 복귀 타당성 |
| 재배치 중 새 요청 | 기존 경로 수정 및 이동 중 현재 위치 보존 | 제안 정책의 경제 최적성 |
| 주차장 포화 | 대기장 선택 및 수용량 설정의 영향 | 실제 자동차 공장 도크 처리의 정답 |

occupiedDistance(m)와 occupiedTime(s) 출력이 문서에 있다. 전체 거리에서 적재(여기서는 승객 탑승) 거리만 빼면 일반적 공차거리를 얻을 수 있으나, 세부 이동 이유는 사용자 이벤트 로그로 분해해야 한다. SUMO taxi 승객 상태와 트럭의 품목 적재 상태를 동일시하지 않는다. 설치 및 3팔 비교를 이번에 실행하지 않았고 공개된 직접 자동차 제조 비용 실험의 결과: not found.

## 5. 기존 보고서 자산과의 관계 및 수집 우선순위

다음 표는 일반 보고서 자산을 재조사한 목록이 아니라 새 자산과 연결할 경계만 표시한다. 이전 보고서가 확인한 정보 및 원 URL을 유지한다. 이 문서에서 미실행/미확인한 라이선스는 재확인 대상이다.

| 기존 자료 | 기존 조사에 따른 접근/규모·권리 | 새 자산과 연결하는 목적 및 제약 |
|---|---|---|
| Huawei ICAPS 2021 DPDP | 64 사례, 50~4,000 주문, 5~100대, 코드 MIT 표기, 데이터 별도 라이선스 not found. https://github.com/huawei-noah/xingtian/tree/master/simulator/dpdp_competition ; https://arxiv.org/abs/2202.01256 ; https://doi.org/10.1016/j.multra.2025.100194 | 실제 공장 간 주문·도크가 있는 구조 시험. DT-DISPO보다 공장 관련성이 높지만 생산 BOM/우리 유한종료 장부 없음 |
| van Lon 계열 및 RinSim | 재현 코드 Apache-2.0; https://github.com/rinde/vanLon16-EJOR-code ; https://github.com/rinde/RinSim ; https://doi.org/10.1016/j.ejor.2016.03.021 | 공개시점, 긴급성, 규모 등의 합성 제어. FleetPy의 승객 자료와 별개의 통제 실험 |
| Jeong & Chae (2024), Mendeley Data | 복제당 360 요청, CC BY 4.0; https://data.mendeley.com/datasets/5h526jk8j9/1 | currOrder만 읽는 새 정책 replay. 원 데이터의 vehicleScheduleList/vehicleLocation은 기존 정책 결과이므로 새 정책 상태로 재생 금지 |
| dvrpsim | MIT; https://github.com/sztaki-hu/dvrpsim ; https://pypi.org/project/dvrpsim/ | 독립 DES 어댑터 후보. 동일 공차 정책이 구현되어 있는지는 not found |
| SOMOS | 기존 보고서의 생산-OHT 사례, 라이선스·실행 확인 not found; https://github.com/Jungwu9/Scheduler-and-OHT-allocation-MOnitoring-Simulator-SOMOS- ; https://doi.org/10.3390/systems14111336 | 도로 운송이 아닌 생산연계 구조. 공개 접근 실패 시 데이터 사용을 전제로 계획하지 않음 |

출처: 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q114/webgpt.md §4. 위 자산의 과거 일반 보고서 수치를 새 조사에서 모두 재검산한 것은 아니다.

새 자료 중 수집 순서는 다음과 같이 제안한다.

| 우선순위 | 수집 자산 | 이유 | 라이선스/재현 게이트 |
|---|---|---|---|
| 1 | DT-DISPO 2.5 MB CSV | 실제 화물 OD와 시간창, 보류 회사 비교 | 명시적 데이터 권리 확인, 원본 체크섬 및 데이터 결함 검사 |
| 2 | FleetPy 코드+Chicago 데이터 | 직접 재배치 비교, 외부 독립 기준 | MIT 코드와 ZIP/OSM 권리 분리, 버전/솔버 고정 |
| 3 | DT-CARGO 메타데이터 및 필요한 속도표본 | 30초 틱 주행 물리 검산 | ODbL 조건 및 Zenodo 버전별 권리 확인, 표본 필터 |
| 4 | EURO quickstart | 온라인 누설 방지와 숨은 평가판 | CC BY-NC 인스턴스, MIT 코드; 비용 정의 분리 |
| 5 | SUMO 작은 자체 네트워크 | 이동 중 경로 취소/대기 물리 검산 | EPL/GPL 및 의존성, 직접 만든 합성 입력 사용 |
| 6 | GNN-RL 자료 및 코드 | 목표 분포와 실제 배정 분리, 전이 도전 | MIT, 데이터·CPLEX 별도 권리, 단순 기준 팔 이후에만 |

자료 규모가 큰 것이 더 강한 인과 근거라는 의미는 아니다. 직접 공개 적재·하역·생산 연결 데이터는 not found이므로 자산마다 하나의 검증 역할만 주는 것이 안전하다.

## 6. (e) 재현 시험의 상세 계약 — 공개 자료에서 내부 판까지

### 6.1 공통 데이터 계약 및 변환 시험

아래는 실제로 실행할 시험의 제안이다. 실행 결과가 아니다. 외부 자료의 필드와 원장 차이 때문에 원본을 그대로 TAKT 판이라고 부르지 않는다.

| 층 | 입력 | 출력·검산 | 승인하는 주장 |
|---|---|---|---|
| L0 수집 | 원본 URL, 버전, 파일, 라이선스, 체크섬 | 원본 무변경, 파일/필드/결측/단위 보고 | 자료 확보 |
| L1 이동 | DT-CARGO 구간 또는 작은 SUMO 네트워크 | 거리 적분, 위치 연속성, 주행·대기 시간 | 이동/정차 모델 구현의 정확성 |
| L2 수요 | DT-DISPO OD·계획 시간창, 합성 공개시각 | 시간·공간 수요 분포, 차량 수·거리 보존 | 외부 관측에 대한 입력 현실성 |
| L3 정책 | Huawei, FleetPy 또는 자체 변환 benchmark | 같은 공개 수요로 RETURN/STAY/PROACTIVE 실행, 서비스·공차비 | 특정 모사 조건의 정책 비교 |
| L4 생산 | TAKT 동결 보드·원장·시드 | 생산 정지, 누적 지각비, OTIF, 전체 비용 및 법규 | 우리 판에서의 정책 채택 여부 |

L1~L3에서 이긴 정책이 L4에서 이긴다고 보장할 수 없고, L4에서의 보류판 성공 역시 실제 공장 실측 인과효과는 아니다. 근거: 위 자료의 공개 범위 및 목적함수(https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://arxiv.org/abs/2202.01256 ; https://arxiv.org/abs/2308.05507 ).

정규화 스키마(제안):

    dataset_id, dataset_version, source_url, raw_sha256, rights_status
    scenario_id, observation_id, input_kind, anonymized
    request_id, origin_id, destination_id, known_at_s, release_at_s
    pickup_earliest_s, pickup_latest_s, delivery_due_s
    quantity, quantity_unit, quantity_is_synthetic
    distance_m, travel_time_s, travel_time_kind
    vehicle_id_observed, vehicle_class
    dock_capacity, parking_capacity, constraints_are_synthetic
    field_provenance, conversion_version, source_record_id

input_kind는 observed, synthetic 또는 derived. travel_time_kind는 observed, planned, estimated 중 하나. 원자료에 없는 항목은 null로 저장한 뒤 별도 합성 설정을 적용한다. 차량 ID를 학습 특징으로 쓰는 경우에도 미래 배정 ID는 금지한다. 생산 작지 및 BOM이 없는데 0으로 채우면 생산 비용이 0이라고 잘못 판단하게 되므로 not_applicable/not_found 상태를 유지한다.

틱 변환: 시간축 원점 $t_0$ 및 단위(UTC 또는 명시 시간대)를 고정한다. 공개 틱은 $a_r=\lceil(s^{release}_r-t_0)/30\rceil$로, 즉 실제 공개 이전에 정책이 보지 않도록 한다. 완료 가능 여부를 안전하게 검사할 때 deadline tick을 내림할 수 있다. 기존 엔진의 원래 포함/배타 경계를 우선한다. 출발·도착 양 끝을 무조건 독립 올림해 시간창을 바꾸는 대신 정확한 초와 변환된 틱을 모두 저장한다. 이 정의는 조사자 제안이며 30초가 외부 자료에서 검증된 최적 해상도라는 주장이 아니다.

### 6.2 예측 입력의 품질 지표

DT-DISPO 또는 FleetPy 수요 자료에서 같은 구역 분할·같은 시간 bin으로 예측과 실현 수를 비교한다. 구역 $i$, 시간 구간 $b$에서 $n_{ib}$는 관측 또는 미리 생성한 외생 픽업 요청 수, $\hat n_{ib}$는 결정 시점에 생성한 기대 건수, $B$는 평가할 구역×시간 bin의 수.

$$MAE=\frac{1}{B}\sum_{i,b}|n_{ib}-\hat n_{ib}|,\qquad WAPE=\frac{\sum_{i,b}|n_{ib}-\hat n_{ib}|}{\sum_{i,b}n_{ib}}.$$

단위는 각각 요청 건/bin, 무차원 비율. 후자의 분모가 0이면 NA이다. 방향 불균형은

$$I_{ib}=\frac{O_{ib}-D_{ib}}{O_{ib}+D_{ib}},\quad O_{ib}+D_{ib}>0$$

로 기록할 수 있다. $O,D$는 출발/도착 요청의 건수(실제 OD 구간 또는 합성 공개 정의를 명시). $I>0$인 곳은 출발 요청이 더 많지만 실제 차량 부족의 증명은 아니다. 도착 차량의 가용시각, 작업 묶음, 휴식, 도크가 영향을 준다. MAE/WAPE 및 I는 이 보고서에서 정한 가공 지표이며 실제 자동차 현장 표준 임계값은 not found. 입력 근거 https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; 구역 수요율의 활용 근거 https://arxiv.org/abs/2308.05507 .

검증: 예측 평가에서 이기고도 비용 평가에서 실패할 수 있다. 반대로 공간 수급 균형만으로 개선하면 정교한 예측의 추가 가치가 없을 수 있다. 사전에 훈련한 시간대 평균(STATIC), 과거만 사용(PROACTIVE), 구역을 섞은 예측(SHUFFLED), 미래 실현값을 사용하는 별도 진단(ORACLE)을 분리한다. ORACLE의 입력은 production 정책 API에 도달할 수 없게 한다.

### 6.3 최소 정답지 — 세 팔 모두 이길 수 있는 다른 조건

공개 자료에 우리 장부의 정답이 없으므로 다음 세 개의 합성 인스턴스를 먼저 만든다. 외부 데이터 기반 수치가 아닌, 손계산 가능한 자체 회귀 시험이다. 단일 트럭이 $t=0$에 L에서 하역 완료, 다른 확정 업무 없음. H=허브, P=상류 대기점, 거리와 시간은 다음과 같다. 1틱=30초, 이동 1틱당 가상의 비용 1, 도크·휴식·서비스시간 0, 방향전환은 이번 fixture에서 금지. 모든 노드 이동 가능, 대기 비용은 모든 팔 동일한 것으로 제거. 아래 표의 대칭 이동시간은 삼각부등식을 만족한다.

| 쌍 | 이동시간(틱) |
|---|---:|
| L–H | 4 |
| L–P | 3 |
| H–P | 5 |

RETURN은 t=0 H 출발, STAY는 L 대기, PROACTIVE는 t=0 P 출발로 고정한다(알고리즘이 P를 선택해야 한다는 뜻이 아니라 행동별 재생 정답). 새로운 요청은 $t=10$에 하나만 공개되며 픽업 완료 이후의 공통 운송 시간·비용은 모든 팔에서 동일하도록 구성한다. 가상의 픽업 반응시간 벌점 단가 $\beta=3$/틱, 후보 점수 $J=c_{\rm empty}+\beta W$를 비교한다.

| fixture | RETURN 이동틱 / W / J | STAY 이동틱 / W / J | PROACTIVE 이동틱 / W / J | 기대 승자 |
|---|---|---|---|---|
| 수요가 P에 등장 | 9 / 5 / 24 | 3 / 3 / 12 | 3 / 0 / 3 | PROACTIVE |
| 수요가 L에 등장 | 8 / 4 / 20 | 0 / 0 / 0 | 6 / 3 / 15 | STAY |
| 수요가 H에 등장 | 4 / 0 / 4 | 4 / 4 / 16 | 8 / 5 / 23 | RETURN |

$W$는 공개부터 픽업까지의 틱 수, 이동틱은 공개 전 공차와 픽업 접근을 모두 합산한다. 값은 직접 산술 계산한 합성 정답이며 실제 운송비가 아니다. 추가로 t=2의 요청 공개, 주차장 포화, 휴식 중 차량, 다차량이 동일 P로 향하는 조건을 만들고 작은 정수 문제를 완전탐색하여 정답을 만든다. 실제 진행 중 위치를 무시하고 목적지에서 출발시키는 구현은 불합격. 0이 아닌 신호가 없는데 무조건 P로 향하는 구현, 허브를 후보에서 제외한 구현도 해당 반례를 통해 식별한다.

이 작은 시험에서 통과하지 못하면 외부 대규모 벤치마크나 BMW 판 비용 비교를 수행하기 전에 구현을 수정한다. 참조 가능한 외부 이동/정차 API: https://eclipse.dev/sumo/docs/Simulation/Taxi.html ; 수요·공급 배분 구현: https://github.com/TUM-VT/FleetPy/tree/main/src/fleetctrl/repositioning .

### 6.4 외부 교차 검증 실행 순서

| 시험 | 기준 및 후보 | 홀드아웃/보류 | 무효화 조건 |
|---|---|---|---|
| X1 DT-DISPO | STAY/RETURN/STATIC/PROACTIVE, 관측 OD 및 합성 release/quantity 공유 | 각 회사의 마지막 연속 일자 블록, 별도 회사 전체 | 미래 배정 ID 사용, 공개 시각 역전, 원본 좌표 복구 주장, 수요 예측의 시간 분할 실패 |
| X2 Huawei | 기존 동일 배차+도크 시뮬레이터, 빈차 정책 모듈만 변경 | 공개 사례 중 규모별 봉인 그룹; 구체 파일/목록은 다운로드 후 등록 | 같은 상태에서 불법 적재·도크·선후 위반, 차량 수 보존 위반, 대회 비용의 독립 재계산 불일치 |
| X3 FleetPy | 무재배치/반응형/단순 예측/샘플링 | Chicago 주간 입력 중 마지막 날, 별도 Munich 또는 Manhattan | 미래 실제 수요 사용, 설정/샘플/솔버 바뀜, 원문의 서비스율 및 공차 정의 불일치 |
| X4 SUMO | 자체 L/H/P 네트워크의 세 팔 | 재배치 중 요청 공개·주차 포화, 다른 시점 | 순간이동, 도중 이동 거리 누락, 의도치 않은 차량 제거 |
| X5 TAKT | 현행 기준 A, STAY B, STATIC C, PROACTIVE D, 진단 ORACLE E | Leipzig의 미사용 시드, 별도 Mikawa 또는 미사용 보드 | 아래 생산 비용·OTIF·법규 및 무결성 계약 실패 |

X1의 구체적인 날짜 블록 경계는 파일을 확보한 후 원본 기준으로 고정해야 한다. X2의 숨은 인스턴스 ID, X3 원 논문의 정확한 입력 날짜·seed, TAKT 현재 보류판 목록은 not found. 이 표는 데이터 확보 후 실행하도록 구체적인 절차를 정한 제안이다. X2의 공식 종료가 모든 주문 완료까지라는 기존 보고서의 조건과 우리 유한 운영기간을 구별한다. 출처: https://arxiv.org/abs/2202.01256 ; https://github.com/TUM-VT/FleetPy ; https://arxiv.org/abs/2308.05507 ; https://ortec.github.io/euro-neurips-vrp-2022/ .

### 6.5 내부 판의 paired test: 공개 벤치마크를 넘어 생산을 검증

프로젝트 브리프(00-PROJECT-BRIEF.md, 2026-11-28)의 사용자/내부 조건: Leipzig 24,780틱, 30초/틱, 약 8.6일, 현행 29대 비교. A/B 이전 15쌍에서 빈 복귀 제거 후 OTIF +3.06pp, 보고 구간 [+2.07,+4.11], 비용 +3.27%, 보고 구간 [-2.31,+8.82], 도크 대기 약 1.7배. 이는 내부 잠정 측정으로 실제 BMW 데이터가 아니다. 외부 원시자료 URL: not found. 원래 실험의 개별 시드와 구간 계산 방법 미확인. 기존 일반 보고서 §5.7에도 같은 내부 수치가 기록되어 있다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/Q114/webgpt.md .

**실험 계획(조사자 제안):** 기존 Leipzig 15짝은 A/B의 회귀 재현에만 사용한다. 신규 독립 시드의 Leipzig를 주 시험, Mikawa(과거 튜닝에 사용했다면 미사용 다른 보드로 바꾸되 시험 전 확정)를 외부형태 홀드아웃으로 한다. 필요 표본 수는 파일럿의 짝별 차이 표준편차 및 승인 마진에 따라 산정한다. 기존 15쌍은 최소한의 회귀 확인이지 검정력 보장 표본 수가 아니다. 현재 계약의 정확한 상대 비용·OTIF 마진 및 승인된 시드 목록 not found. 모든 팔에서 동일 차량 수, 생산/배차/원장 단가, 주문 공개, 시드, 시간 경계와 법규 모델을 유지한다. 실험 정책의 난수는 외생 사건과 분리한다. 적재·재고·생산 변화로 생긴 내생 사건은 같은 시드라 해도 같은 시점으로 강제하지 않는다.

동일 입력 해시의 기준판 B=STAY, 후보 D=PROACTIVE에서 차이:

$$d^C_s=100(C_{D,s}-C_{B,s})/C_{B,s},\qquad d^O_s=100(O_{D,s}-O_{B,s}).$$

비용차이는 %, 정시율 차이는 pp. $C_{B,s}=0$이면 절대차이를 사용. 여러 시드를 독립 짝으로 계산하고 차량/틱을 반복 표본으로 세지 않는다. 표본 수 $n$, 평균 $\bar d$, 표준편차 $s_d$의 짝별 신뢰구간은

$$\bar d\ \pm t_{1-\alpha/2,n-1}\frac{s_d}{\sqrt n}.$$

NIST/SEMATECH e-Handbook, paired observations: https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm . 외부 대회는 비공개 새 사례와 별도 환경을 사용한다(https://ortec.github.io/euro-neurips-vrp-2022/). 우리 실험의 주 비교는 D vs B로 두고, A vs B는 강제 복귀 자체, C vs D는 예측의 추가 가치, A vs D는 배포 대안을 비교한다. 비용 또는 OTIF 하나만 고르는 사후 판정을 금지한다.

**원장 무결성:** 종료 경계 $T$에서 닫힌 작업만 비용을 매기는 기존 원장은 그대로 별도 보존한다. 공개자료는 이 원장에 맞춘 생산 지각비를 제공하지 않으므로 내부 정의에서 다음 독립 검산식을 유도한다.

$$C_{\rm late,accrued}(T)=\sum_{o:a_o\le T}\gamma_o q_o[\min(C_o,T)-d_o]_+,$$

$$C_{\rm late,close}(T)=\sum_{o:C_o\le T}\gamma_o q_o[C_o-d_o]_+.$$

$a_o$는 공개 틱, $C_o$는 완료 틱(미완 $+\infty$), $d_o$는 납기 틱, $q_o$는 작지 전체 수량(개), $\gamma_o$는 비용 단위/(개·틱). $[x]_+=\max(x,0)$. 따라서 두 장부 차이는 종료까지 미완이면서 이미 늦은 작업의 누적 지각비다. 실제 부분완료 단가가 있으면 별도의 수량 규칙이 필요하다. 납기가 $T$ 이후인 미완작지의 미래 손실은 이 식에 포함되지 않으므로 미래 종단가치와 다르다. 자체 유도이며 외부 동일 생산비 데이터 not found. 모든 팔을 동일 식으로 재계산한다.

$$C_{\rm stop}=\sum_{t<T,p}\alpha_p\mathbf1\{\text{수요 존재, 자재 부족으로 시작 불가}\},\qquad O=OTIF=\frac{\#\{o:d_o\in[0,T],C_o\le d_o\}}{\#\{o:d_o\in[0,T]\}}.$$

$\alpha_p$는 공장별 비용 단위/틱. 사용자의 원장 정의에 따르며 외부 출처에 없는 프로젝트 수치이다. 납기 분모에 미완을 포함하고 분모 0은 NA. 기한이나 작업 생성이 정책에 의해 달라지는 경우 외생 수요 cohort와 정책별 분모를 같이 보존한다. 이 연구의 목적상 장부 변경 자체와 재배치 레버 변경은 별도의 실험으로 분리한다.

**공차와 접근:** 차량별/구간별 거리 원장에서

$$D_{\rm empty}=D_R+D_P+D_A+D_M,\qquad E_{\rm dist}=D_{\rm empty}/D_{\rm all}.$$

단위 km, 거리 0이면 NA. 각 구성 항목의 정의는 §1. 정차 차량틱을 포함한 전체 차량틱 분모 비율과 혼용하지 않는다. 접근 반응 시간은 공개→픽업 서비스 시작, 배정→픽업 도착으로 구별한다. 미완 요청을 제외한 평균과 미완 건수·종료 시 누적 대기를 같이 보고한다. 근거가 되는 공개 연구의 공차 VKM 정의: https://arxiv.org/abs/2308.05507 ; SUMO 출력: https://eclipse.dev/sumo/docs/Simulation/Taxi.html .

**무효화 판정:** 기존 프로젝트의 승인된 상대 비용 bound, OTIF margin, 법규 및 blocked work order 계약을 먼저 적용한다. 기존 마진 숫자가 제공되지 않아 여기서는 엄격한 별도 제안으로 비용 우월 및 OTIF 비열등을 주 조건으로 둔다. 예를 들어 사전 승인 $\epsilon_O$에 대해 비용 차이 신뢰구간 상한이 0 미만이며 OTIF 차이 하한이 $-\epsilon_O$ 이상이면 주 조건 통과. 비용 증가를 허용하는 별도 계약이면 사전 승인 $\epsilon_C$를 사용한다. 마진은 이 조사에서 정답으로 결정하지 않는다. 다음 중 하나라도 발생하면 원인에 따라 구현 또는 범용 정책 주장을 기각한다.

- 미래 실현 주문이 policy observation에 섞이거나 같은 외생 이벤트 키의 해시가 팔 간 불일치.
- 불법 운행/적재·주차/도크 용량·재고/차량 보존 위반, 새 blocked order, 사전 정한 제약 실패.
- D가 B보다 유의하게 비용을 악화시키거나 승인한 OTIF 비열등 마진을 위반하는 결과.
- 훈련판에서만 통과하고 홀드아웃에서 실패: 범용 적용 주장 기각. 조건부 보드별 레버는 별도 가설.
- D의 추가 효과가 STATIC 또는 SHUFFLED와 구별되지 않음: 예측 정보의 추가 이득 미확정. 단순 공간 균형의 효과와 분리.
- 공차 거리나 픽업 시간만 개선하고 누적 생산 비용/OTIF 계약 실패: 운영 후보로 부적합.
- 신뢰구간이 개선 및 허용한 악화를 모두 포함: 미확정, 통계적 동등성 또는 성공으로 판정하지 않음.

이 판정은 외부 벤치마크 순위가 아니라 내부 정책 시험의 사전 계약이다. 외부 근거는 정보 공개 및 홀드아웃(https://ortec.github.io/euro-neurips-vrp-2022/), 서비스와 비용의 상충(https://arxiv.org/abs/2104.11434 ; https://arxiv.org/abs/2308.05507 ), 짝 비교(https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm )이다.

### 6.6 제3자가 재실행할 증거 꾸러미

FleetPy의 study 디렉터리 및 ZIP 재현 패키지 방식을 차용한다. https://link.springer.com/article/10.1186/s12544-026-00823-3 §5 ; https://github.com/TUM-VT/FleetPy . TAKT에서는 다음 파일 명세를 제안한다(이번 조사에서는 생성/커밋하지 않음).

| 기록 | 필수 항목 |
|---|---|
| manifest.json | dataset DOI/URL, version, raw SHA256, 이용권리 상태, 어댑터/엔진 Git SHA, 환경/솔버 버전, 설정 hash |
| splits.json | 훈련/파일럿/평가 구간, 보류 운송사와 사례 ID, seed 목록, 홀드아웃 봉인 시각 |
| requests.jsonl | 외생 요청 키, 공개 시각, OD, 수량 및 원천 provenance, 합성 여부 |
| observations.jsonl | 결정 시점에 실제 보여준 필드만, 데이터 해시, 미래 정보 접근 거부 시험 |
| actions.jsonl | 차량 ID/현재 위치·가용 상태, feasible 후보, 결정·목표, 이동 원인, 예측 버전, fallback, wall-clock |
| events.jsonl | 실제 이동 거리/시간, 재지시, 도크 대기·서비스, 생산 시작·완료, 외생 이벤트 키, 종단 미완 |
| ledger.csv | 항목별 비용, old/accrued 두 장부, due-in-horizon 분모, 생산량, 공차 분해 |
| paired.csv | 보드×seed×arm, 비용/OTIF 및 비교 차이, 제약 위반, 실제 분모 |
| decision.md | 가설, 계약, 허용 오차·마진, 주 비교, 판단, 실패 사례·미확인 목록 |

라이선스 확인되지 않은 원본 또는 NC 원본을 공용 Git 저장소에 무단 첨부하지 않는다. 적법한 다운로드 링크와 가공 코드, 검증 해시를 대신 보관하고 원자료를 독립 수급하도록 한다. ODbL 데이터의 파생 데이터/출력에는 해당 권리 조건을 검토한다(https://github.com/TUMFTM/dt-cargo/blob/main/LICENSE). 재현 여부는 "코드 공개", "입력 확보", "동일 SHA/설정 재실행", "원 결과 재현", "독립 환경에서 결과 확인"의 각 단계로 나눈다.

## 7. 확립, 조건부, 미확인 판정

| 주장 | 판정 | 근거와 조건 |
|---|---|---|
| 실물 독일 트럭 OD 및 운행기록이 공개되어 외부 입력/물리 검산을 할 수 있다 | 확립(공개 메타데이터와 논문) | https://doi.org/10.1016/j.dib.2026.113019 ; https://doi.org/10.1016/j.dib.2023.109246 |
| 현 위치 무재배치보다 예측 재배치가 대규모 동적 승객 운송에서 서비스를 높일 수 있다 | 조건부 모사 결과 | https://arxiv.org/abs/2308.05507 . 특정 Chicago 조건, 우리 공장 비용의 우월성 아님 |
| 더 큰 보상 또는 낮은 공차 비용이 항상 더 높은 서비스와 같다 | 반례 있음 | https://arxiv.org/abs/2104.11434 표 I, Chengdu |
| 공개 코드를 쓰면 원 연구의 결과를 그대로 재현할 수 있다 | 미확인, 버전/입력/의존성 필요 | https://github.com/TUM-VT/FleetPy ; https://link.springer.com/article/10.1186/s12544-026-00823-3 ; https://doi.org/10.1007/s10479-022-04560-3 |
| 화물 데이터의 과거 배정·차고지 종료 여부가 공차 재배치 의사결정의 정답 라벨이다 | 지지 근거 없음 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ ; https://github.com/TUMFTM/dt-cargo |
| 특정 자동차 공장의 세 정책 비교 효과(정지비, 작지 지각비, OTIF, 공차비) | not found | 기존 일반 보고서와 이번 데이터 조사 모두 해당 공개 통합 원자료 미확인 |
| DT-DISPO/DT-CARGO Zenodo 각 버전의 명시적 데이터 라이선스, FleetPy 도시 ZIP 별도 이용권 | not found | 공식 레코드 재열람 및 저자 확인 필요; 공개 표시와 권리 허가의 구분 https://support.zenodo.org/help/en-gb/2-content/21-can-i-get-permission-to-use-a-specific-record |
| 실제 새 TAKT 팔의 평가 결과, 데이터 패키지 실행 성공 및 독립 복제 결과 | not found(미실행) | 본 보고서 §6의 사전등록 제안으로 남김 |

이번 조사의 독립적 가치는 더 많은 방법 이름을 제시하는 것이 아니라, 원래 질문을 **데이터가 존재하는 검증 문제와 아직 외부 데이터로 입증할 수 없는 생산 비용 문제로 분해**한 점이다. 특히 2026년 DT-DISPO와 FleetPy의 공개 자료는 기존 일반 보고서에 없던 자산이다. 지정 자동차 공장을 정확히 재현하는 데이터라는 주장은 하지 않는다. 실제 자료 수집과 실행, 라이선스 승인, 최종 판정 계약 및 홀드아웃 지정은 별도 작업으로 남는다. 이번 보고서는 파일만 추가하며 엔진 또는 실험 코드를 변경하지 않는다.

## 8. 이 시각이 우리 경우에 바꾸는 것 → 근거 URL

| 우리 경우에 바꾸는 것 | 지원 근거(원문/공식 자산) |
|---|---|
| 독일 실측 화물 OD·시간창을 입력 타당성용 별도 시험으로 사용; 미공개 시각과 수량은 합성 표시 | https://doi.org/10.1016/j.dib.2026.113019 ; https://zenodo.org/records/19052657 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13329511/ |
| 트럭 구간별 이동/정차 분포와 기록 누락을 30초 틱에서 검산하고 차고지 종료를 공차 의도로 해석하지 않음 | https://doi.org/10.1016/j.dib.2023.109246 ; https://github.com/TUMFTM/dt-cargo ; https://zenodo.org/records/16411298 |
| 공차 정책 모듈을 배차와 분리하고 FleetPy의 무재배치/반응형/샘플링 비교 구조를 독립 검산에 도입 | https://arxiv.org/abs/2308.05507 ; https://github.com/TUM-VT/FleetPy/tree/main/src/fleetctrl/repositioning ; https://zenodo.org/records/15189440 |
| 공개/비공개 정보와 이동 취소·주차 동작을 컨트롤러 및 외부 이동 구현으로 검산 | https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://ortec.github.io/euro-neurips-vrp-2022/ ; https://eclipse.dev/sumo/docs/Simulation/Taxi.html |
| 공차비·서비스를 따로 판정하고 다른 보드로의 zero-shot 전이를 시험; GNN은 단순 기준 통과 후에만 | https://arxiv.org/abs/2104.11434 ; https://github.com/DanieleGammelli/gnn-rl-for-amod |
| 생산 장부는 외부 운송 벤치마크와 분리하고 종료 미완 지각·OTIF 분모를 내부에서 독립 검산 | https://arxiv.org/abs/2202.01256 ; https://arxiv.org/abs/2308.05507 ; 내부 원장 및 §6.5 자체 유도, 동일 공개 생산 장부 not found |
| 코드와 데이터를 분리한 라이선스/버전/해시, 시드 짝 및 봉인 평가, 실패 사례까지 담은 재현 꾸러미를 채택 | https://link.springer.com/article/10.1186/s12544-026-00823-3 ; https://github.com/ortec/euro-neurips-vrp-2022-quickstart ; https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm |
