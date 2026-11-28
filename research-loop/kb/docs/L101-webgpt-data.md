---
id: L101-webgpt-data
question_id: L101
domain: dispatch-loading
source: webgpt-data
title: 부분 하차 뒤 축중이 바뀌는 적재 계획
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 축중·총중량·치수 및 적재 레버
---
# L101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 정차점별 축하중 타당성: 공개 자료와 재현 가능한 검증 자산

조사일: 2026-11-29. 범위: 공개 데이터, 벤치마크, 공개 코드, 재현 패키지, 대회 및 공개 계측표. Deep Research를 사용하지 않았다. 기존 L101 일반 조사 원문(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L101/webgpt.md)을 master에서 읽고, 그 자료의 법규·일반 역학·WIM 문헌 검토는 되풀이하지 않고 새로운 재사용 자산을 우선 조사했다. 기존 보고서의 직접 계측 자료 공백은 새로 확인한 실험 자료로 범위를 좁혀 다시 판정한다.

## 1. 결론과 증거의 등급

**결론: 정차점별 축하중 계산의 구현 검증에 쓸 공개 인스턴스와 검증기는 이미 있다. 특히 자동차 부품 운송이라는 동일한 산업 맥락의 Renault ROADEF/EURO 2022와 학술용 3L-CVRP/3L-VRPTW 자료를 함께 쓰는 것이 유망하다. 그러나 계산된 정답과 실제 계량된 정답은 다르다.**

- [확립/공개 사실] Krebs·Ehmke의 2021년 축하중 특화 자료는 세미트레일러용 80개 인스턴스와 기존 Gendreau 계열을 확장한 자료를 제공한다. https://doi.org/10.24352/UB.OVGU-2021-023 ; https://doi.org/10.1016/j.ejtl.2021.100043
- [확립/공개 사실] Çalık 등은 다중 하역 및 축하중 제약을 함께 다루는 팔레트 입력 데이터를 CC BY 4.0으로 제공한다. https://doi.org/10.17632/4zhjc3sj8d.1
- [확립/공개 사실] Krebs·Ehmke의 공개 검증기와 시각화기는 경로·적재 해를 별도로 검사할 수 있다. https://doi.org/10.1007/s10479-023-05238-0 ; https://github.com/CorinnaKrebs/SolutionValidator
- [확립/공개 사실] Renault 대회는 자동차 산업의 적재·공급 일정 문제에 대한 실제 산업 사례 기반 인스턴스와 공식 checker를 공개했다. https://roadef.org/challenge/2022/en/ ; https://roadef.org/challenge/2022/en/instances.php
- [확립/공개 사실] Synák·Smolková·Žúžiová(2023)는 동일 차량의 공차와 서로 다른 화물 위치의 축별 정지 계량값을 논문 표로 공개했다. 일반 조사에 없었던 제한적 실측 검증 자산이다. https://doi.org/10.1038/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/
- [근거 공백] 동일 트랙터-세미트레일러 조합에 대해 두 개 이상의 배송 정차점에서 **부분 하역 직전/직후 개별 축의 계량값, 제거 팔레트 질량과 독립 측정된 위치, 트랙터/트레일러 공차 및 지지점 기하**가 모두 연결된 공개 원자료: **not found**. 아래 논문과 공개 패키지에서 이 조건을 확인하지 못했다. 이 결과는 공개 자료가 절대로 존재하지 않는다는 뜻은 아니다.
- [설계 권고] TAKT의 시험을 (V) 수식/상태 갱신 검증, (B) 외부 벤치마크 해와 비교, (M) 독립 실측 타당화로 나누고 합격 표시도 분리한다. V와 B가 통과해도 M을 통과한 것으로 처리하지 않는다.

## 2. 무엇을 관측하고 어떤 시점에 판정하는가

가정: 평탄하고 정지한 차량, 고정된 지지점과 수직 하중, 강체의 종방향 정적 평형을 기본 모델로 한다. 일반 화물의 무게중심이 알려져 있거나 위치 추정의 불확도가 기록된 경우만 결정적 예측으로 인정한다. 급제동, 액체 출렁임, 횡전복, 노면 단차, 적재 고박, 차체 탄성은 별도 시험이다. 정적 축하중과 동적 WIM을 구분하는 계량 근거: https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf. 적재 중량, 위치 및 차량 기하를 이용하는 공개 계산 방법: https://doi.org/10.1016/j.ejtl.2021.100043.

우리 연구의 관측 단위(설계 제안)는 (차량 조합 ID, 여행 ID, 정차점 순번, 도착/출발 상태, 축 또는 축군 ID)이다. 출발 시점 판정이 기본이지만 도착 직전과 상·하역 직후의 중간 상태도 기록해야 한 정차점의 변화량을 검증할 수 있다. 노선의 시간 제약은 물리 제약과 별개로 함께 검사한다. 학술 모델의 배송·적재 결합 근거: https://doi.org/10.1007/s13676-014-0064-2 ; https://doi.org/10.1016/j.ejor.2022.08.031 ; https://doi.org/10.1007/s00291-021-00645-w.

| 데이터 레코드 | 최소 입력(권고) | 이용 시점 / 결측 처리 |
|---|---|---|
| Tractor | tractor_id, 공차 kg, 공차 앞/뒤 지지 질량 kg, 축간 거리 m, fifth-wheel 위치 m, 축/축군 허용 kg | 실제로 연결할 차량 결정 시; 공차와 축간 거리 미확인 시 unknown |
| Trailer | trailer_id, 공차 kg, 공차 kingpin 및 축군 지지 질량 kg, kingpin–축군 거리 m, 개별 축 간격, lift 상태, 적재 공간 기준점 | 배차·연결·슬라이더 변경 시 |
| Freight | unit_id, SKU, 질량 kg, 길이/폭/높이 m, 실물 CoG 위치 또는 중심 추정, 목적지, 고박 여부 | 계획 시에는 예측, 적재 후 확정 위치; SKU 총량만으로 위치를 단정하지 않음 |
| StopEvent | stop_id, 도착/출발 시각, unload/load/move 목록, 이전/이후 위치, 트랙터 교체 여부, 다음 구간 한도 버전 | 각 이벤트 직후 갱신; 앞으로 내려놓을 화물을 미리 제거하지 않음 |
| AxleMeasurement | scale_id, 측정법, 유효 교정일, axle/group_id, kg, 반복 측정, 높이차·브레이크·서스펜션 상태 | 실측 검증 전용; 예측 모델 입력에 출발 후 정답이 유입되지 않게 분리 |

공개 적재 벤치마크가 제공하는 차량·화물·경로의 정보와 제안 스키마를 대응시키되 부족한 필드는 null로 남긴다. 공개 입력 구조 근거: https://github.com/CorinnaKrebs/Instances ; https://data.mendeley.com/datasets/4zhjc3sj8d/1 ; https://github.com/renault-iaa/challenge-roadef-2022. 계량 방법 참고: https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf.

시간의 경우 각 정차점의 출발시간 d_s [s 또는 tick], 이동시간 t_s, 서비스시간 h_s, 다음 정차점 서비스 시작 b_(s+1), 허용 시작 구간 [E_(s+1), L_(s+1)]에 대해 b_(s+1)=max(E_(s+1),d_s+t_s), d_(s+1)=b_(s+1)+h_(s+1), b_(s+1)≤L_(s+1)로 정의한다(시작 시각 제한이라는 본 보고서 가정). 도착·출발·완료 중 어떤 시각을 제한하는지는 원자료별 정의를 따른다. 시간창을 포함한 공개 문제 근거: https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.1007/s00291-021-00645-w. TAKT 틱으로 변환할 때 원본 단위를 보존하고 반올림 정책을 명시한다.

## 3. 재현 구현에 필요한 최소 수식: 물리량을 분리하는 방식

기존 보고서의 정역학을 반복 설명하기보다 공개 검증기와의 대조, 화물별 기여량 저장, 부분 하역 단위시험을 위한 형태로 정리한다. 근거: Krebs & Ehmke(2021), EURO Journal on Transportation and Logistics 10, 100043, https://doi.org/10.1016/j.ejtl.2021.100043 ; 공개 C++ 구현 https://raw.githubusercontent.com/CorinnaKrebs/SolutionValidator/master/cpp/Validator/ConstraintsLoading.cpp ; CoG 계산 참고 https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102061/Appendix%2B4.%2BSpecific%2Bpacking%2Band%2Bsecuring%2Bcalculations.

질량 등가 반력으로 계산한다. 힘이 필요하면 R=gq [N], q는 kg, g는 m/s²이다. 트레일러 킹핀을 x=0으로, 트레일러 축군 합력점을 x=L_T>0으로 놓는다. 트랙터 조향축을 X=0으로, 구동축군 합력점을 X=L_R>0으로 놓고 fifth-wheel 위치를 X=f로 놓는다. 정차점 s에 남은 화물 집합 I_s, 각 화물 질량 m_i [kg], 해당 화물의 킹핀 기준 CoG x_i [m], 공차 트레일러 질량 T [kg] 및 CoG x_T [m], 공차 트랙터 조향축 S_0 및 구동축군 D_0 [kg]를 정의한다.

$$A_0=T x_T/L_T,\quad K_0=T-A_0.$$
$$M_s=\sum_{i\in I_s}m_i,\quad J_s=\sum_{i\in I_s}m_ix_i\ [\mathrm{kg\,m}].$$
$$A_s=A_0+J_s/L_T,\qquad K_s=K_0+M_s-J_s/L_T.$$
$$D_s=D_0+fK_s/L_R,\qquad S_s=S_0+(1-f/L_R)K_s.$$
$$S_s+D_s+A_s=S_0+D_0+T+M_s.$$

A_s는 트레일러 축군, K_s는 킹핀 수직 지지 질량 등가값, D_s는 구동축군, S_s는 조향축의 kg이다. 킹핀은 조합 내부의 힘이므로 전체 지지 질량 합에 중복 포함하지 않는다. CoG는 M_s>0일 때 x_C=J_s/M_s; 공차에서 화물 CoG는 정의하지 않는다.

이 표현을 활용하면 팔레트 i의 기여량 벡터를 다음처럼 독립적으로 기록할 수 있다. 순서는 조향, 구동, 트레일러 축군이다.

$$b_i=m_i\begin{bmatrix}(1-f/L_R)(1-x_i/L_T)\\(f/L_R)(1-x_i/L_T)\\x_i/L_T\end{bmatrix}.$$

공차 조합 벡터 b_0=[S_0+(1-f/L_R)K_0, D_0+(f/L_R)K_0,A_0]^T에 화물 기여량을 더한 것이 q_s=b_0+Σ b_i이다. 트랙터 자체, 트레일러 자체, 적재 화물의 기여량을 별도 원장에 저장한다. 이는 위 공개 정역학으로부터의 본 보고서 유도식이며 관측된 회귀 계수가 아니다.

하역 집합 U_s, 픽업 집합 P_s, 재배치 집합 V_s에 대해

$$\Delta M_s=\sum_{P_s}m_i-\sum_{U_s}m_i,$$
$$\Delta J_s=\sum_{P_s}m_ix_i^{new}-\sum_{U_s}m_ix_i^{old}+\sum_{V_s}m_i(x_i^{new}-x_i^{old}).$$

M,J 두 상태량으로 O(변경 화물 수)의 증분 갱신을 할 수 있다는 것은 식에서의 계산량 분석이다. 단, 차량 연결, 지지 위치 또는 축군 상태가 변하면 새 기하와 공차로 재계산한다. 주기적인 전체 합산과 증분 결과를 비교하는 회귀 시험을 추가한다.

**중요한 반례(유도):** 위치 x_i<0인 화물을 제거하면 ΔA=-m_i x_i/L_T>0이다. x_i>L_T인 화물을 제거하면 ΔK=-m_i(1-x_i/L_T)>0이다. 반면 0≤x_i≤L_T 및 0≤f≤L_R에서 위치·기하 고정, 양의 질량의 순수 하역만 있다면 각 지지점 반력은 감소 또는 불변이다. 그러므로 모든 부분 하역이 축하중을 증가시키는 것은 아니다. 오버행, 픽업, 재배치, fifth-wheel 또는 축군 변화가 포함되어야 특정 축의 증가 반례를 구성할 수 있다. 제약의 구체적 좌표·부호는 원본 자료와 일치시킨다. 영국 실무 권고의 부분 하역 재분배 필요성: https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics.

축군 내부에서 q_a=α_a Q_G, Σ_(a∈G)α_a=1, α_a≥0으로 분담한다. Q_G는 축군 합력 등가 질량, α_a는 무차원 분담 비율이다. 균등 분담은 가정이지 개별 축 실측 사실이 아니다. 공기식·기계식 bogie에 따라 분담이 달라질 수 있다. https://trid.trb.org/View/353629. 개별 축 분담 및 축군 합력 위치가 변하면 α와 유효 지지점 기하도 함께 보정해야 한다. 차량별 공개 α 실측 데이터와 검증된 보편 계수: **not found**.

상한은 C_a=min(기술 허용량, 다음 구간 법정 한도), 축군 상한 C_G, 전체 상한 C_total, kingpin 허용 하중을 별도로 저장한다. 예측 축질량 q_a≤C_a, Σ_G q_a≤C_G, 총합≤C_total이며 필요한 최소 조향/구동 접지 하중과 지지 반력 하한도 검사한다. 구체적 한도와 축간 거리 관계를 엔진 상수로 두지 않는다. 기존 보고서의 규정 참조: https://eur-lex.europa.eu/eli/reg_impl/2021/535/2024-04-11/eng ; https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01996L0053-20190710.

## 4. 다운로드 가능한 벤치마크: 우선순위 및 재사용성

아래의 크기는 저장소에 표시된 압축 파일 크기 또는 논문이 명시한 인스턴스 규모이다. 공개된 다운로드 링크/문서/코드와 라이선스를 조사했다. ZIP 실제 압축 해제·전 파일 수 확인 및 외부 프로그램 실행은 이번 채팅에서 수행하지 않았다. 'not found'는 확인된 공개 자료에서 해당 필드를 찾지 못했다는 뜻이다.

### B1. 세미트레일러 축하중 벤치마크 — 가장 먼저 도입

Krebs, Corinna; Ehmke, Jan Fabian (2021). Axle Weights in combined Vehicle Routing and Container Loading Problems. EURO Journal on Transportation and Logistics 10, 100043.
논문: https://doi.org/10.1016/j.ejtl.2021.100043
데이터: https://doi.org/10.24352/UB.OVGU-2021-023
다운로드: https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474
권리 메타데이터: https://open-science.ub.ovgu.de/items/b1fd0fee-00a5-4503-ab24-716262048474/full

| 항목 | 확인 내용 |
|---|---|
| 접근 | 대학 리포지터리에서 Semi-Truck_Trailer_2021.zip(241.33 KB), Gendreau_et_al_2006.zip(65.26 KB) |
| 라이선스 | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ |
| 크기 | 논문 표 4: 신규 80개, 고객 30/60/90/120, 품목 200/400, 품목 유형 10/100; 확장 Gendreau 27개, 고객 15–100 |
| 입력 | 기존 3L-CVRP에 축하중 계산에 필요한 실제 차량 데이터 기반 정보를 보강하고 새 세미트레일러 사례 생성 |
| 검증 | 차량 분리 기하, 화물 위치로부터 축군 하중, 경로 중 하역 순서, 적재 가능성의 제약 확인 |
| 불가능 | 실차 측정 오차, 독립 서스펜션 분담, 계량표 pre/post, 실제 고장·교통·생산 일정 |
| 알려진 제한 | Gendreau 원본에는 축하중에 필요한 정보가 없으므로 원본 자체와 확장판을 혼용하지 말 것. 확장 입력의 실제 차량 데이터가 실제 운행·계량 기록이라는 의미는 아님. |

인스턴스 수 근거(원 논문 표 4): https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf. 추천: 원본 ZIP과 메타데이터를 보존하고, 동일 경로의 팔레트별 위치를 읽어 방문별 잔여 화물 집합으로 재구성한다. 용량 단독 모델과 정역학 모델의 동일 해 검증 결과를 비교하고, 이후에만 배차 최적화의 비용 차이를 평가한다. 원 논문을 직접 웹에서 열 때 출판사 403이 발생하여 공개 검색 추출문 및 대학 데이터 기록으로 확인된 범위만 기술했다.

### B2. 시간창을 함께 포함하는 600개 시험

Krebs, C.; Ehmke, J. F.; Koch, H. (2021). Advanced loading constraints for 3D vehicle routing problems. OR Spectrum 43, 835–875. https://doi.org/10.1007/s00291-021-00645-w
데이터(2020): https://doi.org/10.24352/UB.OVGU-2020-139
다운로드: https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0
권리: https://open-science.ub.ovgu.de/items/227c71ae-9306-4e6d-adc3-ab7db75189a0/full

| 항목 | 확인 내용 |
|---|---|
| 접근·규모 | Overview.zip 1.51 MB; 600 인스턴스, 고객 20/60/100, 물품 200/400, 유형 3/10/100 |
| 라이선스 | 데이터 CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ ; 원 논문의 이용 조건과 데이터 이용 조건을 분리 |
| 자료 내용 | 시간창, 용량, 축하중, 파손 민감성, 하중지지 강도. 논문은 질량 생성에 스웨덴 가구업체 제품 12,000개 분석을 활용했다고 설명 |
| 재현 | 논문은 600×10 제약 집합×5 반복 = 30,000개 결과를 보고하며 경로와 적재 위치 등 상세 결과의 온라인 공개를 명시 |
| 검증 가능 | 시간·적재 제약의 동시 판정, 제약 활성화의 차이, 물품 다양성에 대한 실행 성능 |
| 불가능 | 시간창의 준수율이 공장 생산 OTIF를 보증하지 않음. 실차 부분 하역 계량·혼합 픽업/배송 상태 전체 검증은 별도 |
| 제한 | 모의 인스턴스이며 실제 자동차 부품의 밀도·하역 방식·도크 시간을 직접 추정할 자료가 아니다. 공개 결과와 코드 버전, 활성 constraint set 일치 확인 필요. |

출처: https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://github.com/CorinnaKrebs/Instances. 30,000은 고유 운송 사례 수가 아니라 계산 결과 수라는 점이 중요하다.

### B3. 소형 팔레트 단위 다중 하역·고박 자료 — 디버깅에 유리

Çalık, Hatice; Juwet, Marc; Yaman, Hande; Vanden Berghe, Greet (2023), Cargo securing under multi-drop and axle weight constraints. European Journal of Operational Research 307(1), 157–176.
논문: https://doi.org/10.1016/j.ejor.2022.08.031
데이터(2022-07-05, V1): https://doi.org/10.17632/4zhjc3sj8d.1 ; https://data.mendeley.com/datasets/4zhjc3sj8d/1
라이선스: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/.

공개 페이지의 Download All 및 개별 TXT로 취득 가능. 확인된 파일 표시는 20개 파일명(전체 파일 수 확정: not found), 표시 파일 크기 122–390 B. 파일 첫 행은 고객/그룹 수와 팔레트 수, 이후 각 행은 item_id, group_id, 긴 변 cm, 짧은 변 cm, 질량 kg이다. 예시 NII-P7C3M에는 7개 팔레트와 고객 3곳이 있다. 공개 예시의 규격·질량으로 그룹을 요약하면 다음과 같다.

| 고객 | 수량 | 개당 크기 (cm) | 개당 질량 (kg) | 합계 질량 (kg) |
|---|---:|---|---:|---:|
| 1 | 2 | 120×80 | 500 | 1,000 |
| 2 | 3 | 120×80 | 1,500 | 4,500 |
| 3 | 2 | 120×100 | 2,400 | 4,800 |
| 합계 | 7 | — | — | 10,300 |

출처: https://data.mendeley.com/datasets/4zhjc3sj8d/1. 합계는 원자료 예시로부터 산출했다. 이 예시는 초기 10,300 kg, 고객 1→2→3 방문을 가정한 잔여 화물량 9,300→4,800→0 kg의 검증에 쓸 수 있다. 이것은 질량 갱신 테스트이지 축중 정답이 아니다. 실제 위치·차량 모델·허용량은 별도 입력해야 한다. 논문은 고박 공간 및 각 방문 시 축하중 제약을 명시하지만 실험 차량 모델은 두 축 차량으로 설명한다. 따라서 세미트레일러 관절 모델을 직접 타당화하지 않는다. 논문에 기술된 알고리즘은 Java 및 IBM ILOG CPLEX 12.8을 사용했으며, 공개 실행 코드 및 솔버 없이 재현 가능한 전체 최적해 패키지: not found. 논문 검색 추출문: https://www.sciencedirect.com/science/article/pii/S0377221722006749 (원 페이지 열기는 403). 데이터는 접근 가능했다.

### B4. Pollaris의 2D 순서 기반 적재 사례 — 소형 기준선

Pollaris, H.; Braekers, K.; Caris, A.; Janssens, G. K.; Limbourg, S. (2016). Capacitated vehicle routing problem with sequence-based pallet loading and axle weight constraints. EURO Journal on Transportation and Logistics 5(2), 231–255. https://doi.org/10.1007/s13676-014-0064-2
같은 저자들(2017), Iterated local search for the capacitated vehicle routing problem with sequence-based pallet loading and axle weight constraints. Networks 69, 304–316. https://doi.org/10.1002/net.21738
공개 변환 인스턴스: https://github.com/CorinnaKrebs/Instances (Pollaris_et_al_2016, Pollaris_et_al_2017).

2021년 비교 논문 표 4에 따르면 각각 128개(고객 10/15/20/25), 96개(50/75/100)이다. 출처: https://www.sciencedirect.com/science/article/pii/S2192437621000157/pdf. 변환 저장소는 2D 팔레트가 쌓이지 않도록 차량 높이를 각 팔레트 높이로 설정했다. 이는 물리적으로 실제 높이를 관측했다는 뜻이 아니라 3D 형식으로 변환하기 위한 모델링이다. 출처: https://github.com/CorinnaKrebs/Instances. 저장소 전체에 적용되는 별도 명시 라이선스: not found. 각 원본 데이터의 권리 확인 없이 변환본을 제품에 재배포하지 않는 것이 좋다. 크기(바이트): not found. 활용: 고정 경로에서 적재 순서의 변화, 축하중 제약 on/off, 실측 없이도 만들어지는 경로 불가능 반례. 제한: 2D 비적층 조건, 세미트레일러 개별 축/동시 계량 자료 아님.

### B5. 산업 경쟁: Renault ROADEF/EURO 2022

공식 대회: https://roadef.org/challenge/2022/en/
공식 문제 정의: https://roadef.org/challenge/2022/en/sujet.php
다운로드·검증기: https://roadef.org/challenge/2022/en/instances.php
공개 저장소: https://github.com/renault-iaa/challenge-roadef-2022
공식 예선 결과: https://roadef.org/challenge/2022/en/qualifresult.php
참가 연구기관 결과: https://www.ciirc.cvut.cz/en/roadef-challenge-2022/
후속 논문: Schulte, Jakob; Wetzel, Daniel (2025), Two-phase matheuristic for assignment and truck loading problems, European Journal of Operational Research 322(1), 105–120. https://doi.org/10.1016/j.ejor.2024.10.020.

| 항목 | 확인 내용 |
|---|---|
| 취득 | 공식 A/B/C1–C3/X1–X5 ZIP, checker.zip, visualizer.zip, 문제·규칙 문서; visualizer 자료 안에 toy instance와 대응 해 제공 |
| 크기 | 참가 대학 보고: 최대 규모 사례가 200,000개 초과 화물, 60,000개 클래스, 6,000대 초과 트럭 수준. 전체 ZIP 용량 및 각 묶음의 인스턴스 수: not found |
| 라이선스 | 공개 열람/대회 참여 가능. 저장소·공식 안내에서 데이터와 checker의 명시적 재배포/변경 라이선스: not found. 공개 접근과 오픈소스를 동일시하지 않음 |
| 의미 | 자동차 부품 공급자에서 공장으로 적시에 운송하는 문제; 배차·3D 적재·축하중·적재 순서 등 공존 |
| 검증 | toy → A → B를 개발/회귀, C 또는 X를 동결 hold-out으로 사용(분할은 제안); 공식 checker의 합격과 원본 목적값 비교 가능 |
| 제한 | 산업 계획 입력 및 계산된 해이지 계량된 모든 축의 실측값은 아님. 공급자 픽업 순서, 공장 도크 및 하역 조건을 TAKT의 임의 multi-stop 배송과 동일시하지 않음. 정차점마다 실제 물리 반력을 checker가 검사하는 정확한 범위는 문제 명세/실행으로 확인 필요 |
| 결함·주의 | 버전 변경 사항이 공식 GitHub에 기록되어 있으므로 데이터와 checker를 같은 릴리스로 고정. 알려진 checker의 특정 수치 오류를 이번 조사에서 재현: not found. |

이 대회는 현재 질문의 자동차 산업 이전 가능성을 평가하는 데 특별히 유용하다. 다만 대회 점수는 그 대회 목적함수이며 TAKT의 라인 정지 비용·지각 비용 장부와 같다고 주장할 수 없다. 공식 결과표의 수치는 재현 확인용으로만 저장한다. 예를 들어 B 세트 AS의 공개 best objective는 912146이며, 이는 공식 예선 표의 값이지 물리 축하중 오차가 아니다. https://roadef.org/challenge/2022/en/qualifresult.php.

### B6. 픽업·배송 및 시간창의 보완 데이터

Flynn, Michael Kevin (2024), Dataset in support of the University of Southampton Doctoral Thesis 'Split pick-up and delivery vehicle routing problem with cross-docks', University of Southampton, https://doi.org/10.5258/SOTON/D2926 ; https://eprints.soton.ac.uk/487169/.
다운로드 SPDVRP_CDzip 448 kB, 250개, 4 주문부터 대형 사례 200 공급자·20 cross-dock·1,500 주문까지, 넓고 좁은 시간창 포함. CC0 1.0(https://creativecommons.org/publicdomain/zero/1.0/). 학술 기관 페이지에서 확인한 값이다. 이 자료는 배송보다 앞서 화물이 실리고 cross-dock을 거치는 순서 및 시간 상태 갱신 시험에 사용 가능하다. 독립 차량 지지점과 팔레트별 위치, 측정 축중이 있는지는 not found이므로 자체 축하중 정답으로 사용할 수 없다. B1 또는 B3의 기하를 별도로 결합한다면 파생 합성 데이터라는 라벨을 붙인다.

추가 참고: Giménez-Palacios, I.; Alonso, M. T.; Alvarez-Valdes, R.; Parreño, F. (2023), Multi-container loading problems with multidrop and split delivery conditions, Computers & Industrial Engineering 175, 108844, https://doi.org/10.1016/j.cie.2022.108844. 논문은 고객별 팔레트 분할 배송과 모든 정차점에서 축하중·안정성을 제약으로 고려하는 신규 벤치마크를 보고한다. 공개 초록상 경로 자체의 최적화는 범위 밖이다. 직접 다운로드 가능한 해당 논문의 전체 인스턴스 패키지, 정확한 파일 수·데이터 라이선스 및 실행 코드: not found. 다른 논문의 데이터셋을 이 논문의 자료로 오인하지 않는다.

## 5. 공개 코드·독립 해 검증기

### T1. SolutionValidator와 Visualizer

Krebs, Corinna; Ehmke, Jan Fabian (2023). Solution validator and visualizer for (combined) vehicle routing and container loading problems. Annals of Operations Research 326, 561–579. https://doi.org/10.1007/s10479-023-05238-0

- https://github.com/CorinnaKrebs/SolutionValidator : GPL-3.0, C++11 및 Java 11 이상 구현, Instance / ConstraintSet / Solution의 입력 형식과 예시 제공. 공식 README에 포함된 예시 경로는 Input/Instances/Krebs_Ehmke_Koch_2020/001_n020_m200_bt3.txt, Input/Constraint_Sets/P1.txt, Input/PackPlan/001_n020_m200_bt3_P1_1.txt이다(실제 체크아웃 후 경로 재확인 필요). 저장소 전체 파일 크기: not found. 코드 라이선스와 논문 CC BY 4.0은 별개이다.
- https://github.com/CorinnaKrebs/Visualizer : Java 11 이상, JavaFX, Maven 등. 경로·시간표와 적재 위치의 시각화, 검증기 연동. 저장소 크기·이 조사에서 독립 확인한 코드 라이선스 종류: not found (LICENSE 파일 확인 후 재사용). README에서 라이브 데모 미제공이라고 표시된 상태였으므로 로컬 빌드를 우선한다.
- https://github.com/CorinnaKrebs/Instances : 원본 문헌 인스턴스의 변환본. 데이터 라이선스는 해당 DOI 원출처와 대조한다.

C++ 소스의 실제 확인: https://raw.githubusercontent.com/CorinnaKrebs/SolutionValidator/master/cpp/Validator/ConstraintsLoading.cpp. checkAxleWeights는 품목의 질량과 x 방향 중앙 위치로 힘·모멘트를 누적하고, 트레일러 존재 여부에 따라 킹핀 및 앞/뒤/트레일러 축 하중을 계산한다. 최대 하중을 비교하여 boolean 결과를 반환한다. 이를 TAKT 계산과 대조할 수 있다.

**코드 검토로 찾은 주의점/결함 후보(직접 실행 재현 전):**
1. C++ 구현은 축하중 누적 힘/모멘트와 결과에 정수 long을 사용한다. 연속값을 정수로 변환할 때 양자화가 생기며 단위·정수 범위 및 허용오차를 맞추지 않으면 경계값 비교가 어긋날 수 있다. 1 kg 미만 오차를 보장하는 자료는 not found.
2. 누적 상태(sum_F, sum_T)를 수정하면서 순회한다. 확인한 함수에 나타나는 순서는 item_ids 순서이며, 이것이 항상 하역 순서의 역순으로 재구성되어 있는지는 별도 입력 검증이 필요하다. 임의 순서·혼합 픽업/배송에서는 정차점 잔여 집합을 직접 재구성하고, 같은 해를 두 번 호출해 누적 상태가 초기화되는지 확인한다. 전체 프로그램의 실제 반복 호출 결함 여부는 not found.
3. 해당 함수는 앞/뒤/트레일러 지지 하중 상한을 확인한다. tandem/tridem 내부의 각 물리 축의 독립 현가 계측 정답을 제공하지 않는다. 실제 축군 한도 및 하한, 최소 조향 하중 등은 엔진에서 별도 확인한다.
4. 같은 공개 C++ 파일의 checkFlyingItem은 지지하는 물품이 없어도 마지막에 true를 반환하는 경로가 관찰된다. 특정 후속 안정성 검사와 조합하면 실제 부적합 해가 허용되는지 여부는 재현 시험이 필요하다. 축하중 기능 자체가 틀렸다는 결론은 아니다. 즉 외부 검증기 역시 독립 시험 대상이지 무조건적인 정답지가 아니다.

위 네 항목의 근거는 동일 공개 소스이며, 전체 실행을 확인하지 않았으므로 결함 후보와 확립된 기능을 구분한다. GPL 코드의 직접 편입 대신 라이선스 적합성을 확인한 별도 검증 프로그램으로 사용하고 TAKT의 소형 정역학은 독립 구현하는 방식을 권고한다.

실행 준비 예시(본 조사에서 미실행):
```sh
git clone https://github.com/CorinnaKrebs/SolutionValidator.git
git clone https://github.com/CorinnaKrebs/Visualizer.git
git clone https://github.com/CorinnaKrebs/Instances.git
# 각 저장소의 실제 HEAD SHA 및 LICENSE를 기록하고 README의 빌드 방법에 따름
# Instance, ConstraintSet, Solution을 동일 버전으로 구성하여 검사
```

### T2. 공식 대회 checker 및 별도 공개 계산 도구

Renault의 checker와 visualizer는 https://github.com/renault-iaa/challenge-roadef-2022 에서 취득한다. toy 해를 먼저 돌리고 checker의 판정과 우리 stop replay의 차이를 기록한다. ZIP 내 정확한 빌드/실행 요건과 소스 라이선스, 프로그램 바이트 크기: not found. 소스 제공을 검증하지 않았으므로 오픈소스라는 표현은 쓰지 않는다.

보조 수동 대조: Loadsense의 웹 계산기(https://loadsensescales.com/axle-weight-calculator/)는 트럭·트랙터·트레일러, 무적재 축하중, 적재 위치, 사용자 설정 한도로 축하중을 계산하는 화면을 제공한다. 공개 웹 접근 가능, 코드/계산 버전/자동화 API/라이선스/회귀 데이터 크기: not found. 수기 계산 대조용으로는 유용하나 내부 물리 알고리즘을 독립 검증한 근거는 아니다. TruckScience의 2017년 세미트레일러 기능 소개(https://truckscience.com/en-us/calculate-axle-weights-semi-trailer/) 역시 상용 기능 소개이며 공개 코드나 실측 원자료로 세지 않는다.

## 6. 공개 실측 검증 자산: 부분 하역 계량에 얼마나 가까운가

### M1. Synák 등(2023) — 측정된 위치 변화 사례와 표 재현

František Synák, Alexandra Smolková, Klára Žúžiová (2023), Consequences of load distribution in selected vehicles in the context of changing the position of the vehicle’s centre of gravity, Scientific Reports 13, 21072. https://doi.org/10.1038/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/.

취득: 원문 Table 3, 9, 10 및 방법 설명. 논문의 데이터 가용성은 생성/분석 데이터가 논문에 포함되었다고 명시한다. 별도 원시 측정 파일(각 반복, 장비 로그, 차량/화물 좌표의 기계판독 가능 데이터): not found. 논문 CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. 공개 표는 전사 시 출처, 열 단위, measured/simulated 상태를 기록할 수 있다.

승용차, 밴, MAN 18.224 LLC 트럭 3종을 시험했다. MAN은 휠베이스 3.88 m, 기술표의 전축 최대 7,100 kg, 후축 최대 11,500 kg이며 측정은 Tenzováhy PW-10 휴대식 계량기를 사용했다. 제조사 제시 편차 50 kg/축, 눈금 20 kg, 최대 20,000 kg/축이다. 공차 및 2,000 kg 화물을 앞/중앙/뒤에 놓은 상태의 축별 계량 결과가 공개된다. 출처: 위 논문 Methods와 Tables 3, 9. 다음은 실측 행 중 수평 적재함 조건만 발췌한 수치다(표의 총합과 차이는 본 보고서 계산으로 재확인).

| MAN 상태 | 전축 관측 kg | 후축 관측 kg | 측정 합 kg | 명목 합 kg | 측정 합−명목 kg |
|---|---:|---:|---:|---:|---:|
| 공차(운전자 포함 조건) | 4,000 | 3,840 | 7,840 | 7,840 | 0 |
| 앞 2,000 kg | 5,400 | 4,440 | 9,840 | 9,840 | 0 |
| 중앙 2,000 kg | 4,500 | 5,360 | 9,860 | 9,840 | +20 |
| 뒤 2,000 kg | 3,640 | 6,140 | 9,780 | 9,840 | −60 |

출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ ; https://www.nature.com/articles/s41598-023-48083-8. 제조사 기술표 kerb mass와 실험 공차의 차이를 임의 보정하지 말고 실제 공차 계량값으로 시작한다. 앞→뒤 변화에서 전축은 1,760 kg 감소, 후축은 1,700 kg 증가한다(같은 명목 화물 2,000 kg, 본 보고서 차분). 후축이 실제로 증가하고 전축이 줄어드는 관측치를 이용해 위치를 바꿔도 총질량만 사용하는 모델을 반증할 수 있다. 그러나 4,000/6,000 kg의 행은 논문 설명상 시뮬레이션이며 독립 계량값으로 사용하지 않는다. Table 9의 중복 4,000 kg 표기와 본문의 6,000 kg 계산 설명 간 불일치도 원문 확인 대상으로 남긴다(임의 정정 금지).

한계: 동일 rigid truck의 공차·적재 위치 변화 자료이지 관절 세미트레일러의 다중 부분 하역 계량 이력은 아니다. 모든 상태가 같은 운행의 연속 pre/post 배송 쌍이라는 기록은 not found. 위치는 앞/중앙/뒤로 보고되므로 독립 CoG의 세밀한 좌표를 입력할 수 있는 원자료는 not found. 아래 비교는 중간 위치 보간을 보정하여 사용하는 제한적 실측 검증이다. 측정 합 오차를 무시하거나 실측 총합을 모델에 정답으로 주입하지 않는다.

### M2. Jančár 등(2025) — 세미트레일러 팔레트 실측, 원문 접근 제한

Arnold Jančár, Ján Ondruš, Jakub Csenkey (2025). Assessment of the axle loads on the semi-trailer: case study. Transportation Research Procedia 87, 205–216. https://doi.org/10.1016/j.trpro.2025.04.124 ; https://www.sciencedirect.com/science/article/pii/S2352146525003710.
저자·접근 정보: https://www.researchgate.net/publication/391885730_Assessment_of_the_axle_loads_on_the_semi-trailer_case_study.

출판사 초록에서 팔레트 화물의 세미트레일러 축중 분포를 차량 내장 축하중 표시기와 휴대식 계량기로 측정하고 Truck-Stow 계산 결과와 비교했다는 점을 확인했다. 저자들은 관측 한도를 준수하고 모델과 측정 결과가 잘 맞았다고 보고한다. 논문 공개 표시 및 ResearchGate 서지의 CC BY-NC-ND 4.0 표기(https://creativecommons.org/licenses/by-nc-nd/4.0/)가 있지만, 직접 원문 열기는 403, ResearchGate에는 전체 원문 없음으로 표시됐다. 따라서 라이선스의 최종 출판사 확인, 축별 수치, 샘플 수, 측정기의 불확도, 공차·좌표·부분 하역 여부, 원시 파일 및 별도 데이터 라이선스: **not found**. 이는 특히 유망한 후속 확보 후보이지 직접 검증 완료 자료가 아니다. 별도 데이터 다운로드가 가능한지는 확인하지 못했다. 저자 또는 기관을 통해 원문과 익명 측정표를 요청하는 것을 권고한다.

### M3. 다른 실측 연구 및 한계: 분포의 대조만 가능

Trzciński 등의 Total Weight and Axle Loads of Truck Units in the Transport of Timber Depending on the Timber Cargo, Forests(2018) 9(4), 164. 논문 및 공개 집계표: https://www.mdpi.com/1999-4907/9/4/164 ; https://doi.org/10.3390/f9040164. 저자 전체 이름·행별 파일·파일 라이선스/크기: 이번 확인 범위에서 not found. Table 6의 5축 세미트레일러 개별 축 평균은 각각 80.77, 111.02, 106.54, 107.60, 104.02 kN이며, 각 축의 전체 관측 범위를 합쳐 보면 13.50–170.00 kN이다(여러 축의 최소·최대 중 전체 최솟값과 최댓값). 목재 운송 및 이 차량군의 분포이며 자동차 팔레트 반력 모델의 보편 계수가 아니다. 9.81 m/s²를 가정하면 170 kN은 질량 등가 약 17.33 t라는 단위 변환이다. 원문 공개 표를 분포 sanity check로 활용하되 하역 전후 자료로 쓰지 않는다.

기존 일반 보고서가 찾은 2022년 sawmill 부산물 실측(https://www.mdpi.com/1999-4907/13/12/1992), 이탈리아 A3 WIM(https://www.nature.com/articles/s41597-023-02212-0), NYC WIM(https://catalog.data.gov/dataset/weigh-in-motion-historical)은 이번 조사에서 새로운 직접 정답지로 채택하지 않았다. 이유는 기존 문헌의 결론과 같다: 통과 기록 또는 집계표에는 해당 배송·제거 위치를 연결하는 직접 측정 쌍이 없다. WIM의 표본 수가 아무리 커도 질문에 필요한 식별 변수의 부재를 보완하지 못한다.

### 직접 조건 충족 여부 표

| 자료 | 동일 차량 여러 하중 상태 | 실제 개별 축 측정 | 화물 위치 정보 | 부분 하역 정차점 연속 쌍 | 관절 기하/실측 |
|---|---|---|---|---|---|
| M1 Synák 2023 MAN | 예 | 예 | 앞/중앙/뒤 | not found | rigid truck만 |
| M2 Jančár 2025 | 초록에서 세미트레일러 계측 확인 | 휴대식 계량 사용 확인, 개별 수치 not found | 팔레트 적재 모델 비교, 좌표 not found | not found | 세미트레일러, 기하 not found |
| M3 목재 연구 | 집계, 연결 쌍 not found | 집계 축값 | 개별 위치 not found | not found | 차량군 구분 |
| B1/B2/B3/Renault | 계산 입력으로 재구성 가능 | 아니오(계산값) | 입력·해의 좌표 | 계산상 가능/명세 확인 필요 | 일부 차량 입력 |
| 요구된 완전한 공개 계량 자료 | not found | not found | not found | not found | not found |

출처: M1 https://doi.org/10.1038/s41598-023-48083-8 ; M2 https://doi.org/10.1016/j.trpro.2025.04.124 ; M3 https://doi.org/10.3390/f9040164 ; B1 https://doi.org/10.24352/UB.OVGU-2021-023 ; B2 https://doi.org/10.24352/UB.OVGU-2020-139 ; B3 https://doi.org/10.17632/4zhjc3sj8d.1 ; Renault https://roadef.org/challenge/2022/en/instances.php.

## 7. 재현 가능한 검증 설계 및 계산 예시

### 7.1 시험 층위 및 데이터 분할

다음은 본 보고서의 시험 설계이며 합격 기준을 정한 국제 표준이 아니다.
V: 위 정역학에서 유도한 해석적 정답으로 독립 코드 구현을 확인. B: B1~B5의 고정 경로와 적재 해를 외부 검증기와 비교. M: 공개 표와 신규 독립 정지 계량의 잔차를 확인. V와 B가 성공해도 실측 정확도를 주장하지 않는다.

- B3의 짧은 사례로 읽기·단위·그룹 제거 테스트; B1의 기하 및 순서를 검증; B2의 시간창까지 검사; Renault toy를 checker로 확인한 뒤 실제 산업 규모를 비교한다.
- split은 여행 ID/트랙터-트레일러 조합/차종 단위로 한다. 인스턴스 내부 정차점을 무작위 섞는 대신 케이스 ID 전체를 고정 hold-out으로 사용한다.
- 알고리즘 비교는 동일 경로·화물·적재 좌표에서 물리 판단 차이를 먼저 확인하고, 그 다음에 최적화 후보 자체가 다른 비교를 시행한다. 출발 시점에 알 수 없는 미래 측정치를 입력하지 않는다.
- 각 데이터 버전/DOI, 원본 파일 SHA-256, 변환기 commit, 원 단위·좌표 원점·축 정의, 모델 버전, 한도 버전, checker 버전, 제약 활성 여부, 해 생성 난수 시드, 실패 이유를 저장한다.
- 원본 권리 정보와 파생 데이터의 권리 정보는 별도 저장한다. CC BY와 CC BY-SA 및 GPL의 서로 다른 요건을 준수하고 라이선스 미확인 자료는 공개 재배포하지 않는다. 라이선스 원문: https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-sa/4.0/ ; https://www.gnu.org/licenses/gpl-3.0.html.

### 7.2 해석적 held-out 세미트레일러 사례 (V 전용; 실측 아님)

다음 모든 수치는 본 보고서가 만든 합성 fixture이다. 법정 한도나 실차 제원을 주장하지 않는다. 수식 근거: https://doi.org/10.1016/j.ejtl.2021.100043. 트랙터 공차 7,000 kg(S_0=4,500, D_0=2,500), L_R=4 m, f=3.6 m. 트레일러 공차 6,000 kg, A_0=3,500, K_0=2,500 kg, L_T=8 m. 트레일러 두 축의 균등 분담 α=0.5를 **가정**한다. 합성 상한: steer=6,000, drive=11,500, trailer 각 축=7,000, 축군=14,000 kg, 총합=40,000 kg. 이 값은 차종·관할과 무관한 시험 상수다.

| 화물 | 질량 kg | kingpin 기준 x m | 하역 순번 |
|---|---:|---:|---:|
| F (앞 오버행) | 5,000 | −1.5 | 1 |
| M | 8,000 | 6.5 | 3 |
| R (뒤 오버행) | 4,000 | 9 | 2 |

세 화물의 구체적인 크기·적재 바닥 제약은 별도; 이 fixture는 축하중만 시험한다. 지지점 밖의 음수/양수 모멘트가 잘리는 버그를 찾는 것이 목적이다. 선형 정역학의 독립 참조값:

| 상태 | 총질량 kg | K kg (내부) | 조향 kg | 구동 kg | 트레일러 축1 kg | 트레일러 축2 kg | 축 상한 위반 수 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 출발 s0 | 30,000 | 9,437.50 | 5,443.75 | 10,993.75 | 6,781.25 | 6,781.25 | 0 |
| F 제거 s1 | 25,000 | 3,500 | 4,850 | 5,650 | 7,250 | 7,250 | 2 |
| R 제거 s2 | 21,000 | 4,000 | 4,900 | 6,100 | 5,000 | 5,000 | 0 |
| M 제거 s3 | 13,000 | 2,500 | 4,750 | 4,750 | 1,750 | 1,750 | 0 |

s0→s1에서 총질량은 5,000 kg 감소했으나 트레일러 축군은 937.50 kg 증가하고, s1→s2에서 총질량은 4,000 kg 감소했으나 킹핀 500 kg 증가, 구동축 450 kg 증가한다. 출발만 검사하는 정책은 이 반례의 중간 축 과부하를 놓친다.

아래 독립 참조 Python(외부 패키지 없음)은 표의 값을 재생성하는 제안 코드이다. 실제 TAKT 또는 외부 검증기 실행 결과가 아니다.
```python
from fractions import Fraction as F
loads = {"front": (5000, F(-3, 2)),
         "middle": (8000, F(13, 2)),
         "rear": (4000, F(9))}
cap = (6000, 11500, 7000, 7000)
def exact(remaining):
    mass = sum(m for m, x in remaining.values())
    moment = sum(m*x for m, x in remaining.values())
    A = 3500 + F(moment, 8)
    K = 2500 + mass - F(moment, 8)
    S = 4500 + K*F(1, 10)
    D = 2500 + K*F(9, 10)
    q = (S, D, A/2, A/2)
    assert sum(q) == 13000 + mass
    return q, K

def flags(q):
    return [int(v > c) for v,c in zip(q,cap)]

state = dict(loads)
ref = []
baseline = []
for remove in [None, "front", "rear", "middle"]:
    if remove is not None:
        del state[remove]
    q, K = exact(state)
    mass = sum(q)
    ref.append(q)
    baseline.append((mass/4,)*4)
    print(float(mass), float(K), tuple(map(float,q)), flags(q))
assert [sum(flags(q)) for q in ref] == [0,2,0,0]
truth = [v for q in ref for v in flags(q)]
pred = [v for q in baseline for v in flags(q)]
n = len(truth)
fn = sum(t == 1 and p == 0 for t,p in zip(truth,pred))
fp = sum(t == 0 and p == 1 for t,p in zip(truth,pred))
mae = sum(abs(p-t) for b,r in zip(baseline,ref)
          for p,t in zip(b,r))/n
print(sum(truth)/n, sum(pred)/n, fn/sum(truth),
      fp/(n-sum(truth)), float(mae))
```

이 코드의 분수 연산은 참조 계산에서 반올림 차이를 피하려는 선택이다. 위 수치에 대해 손으로 계산한 비교(실행 검증 미수행):

| V 비교 | 전체 균등 기준선(M/4) | 정역학 참조 |
|---|---:|---:|
| 축별 과부하율(축×출발 상태 16개) | 4/16=25% | 2/16=12.5% |
| 축 과부하 FNR(정답 과부하 2개) | 2/2=100% | 0/2 |
| 축 과부하 FPR(정답 비과부하 14개) | 4/14=28.57% | 0/14 |
| 축별 MAE(kg) | 1,167.96875 | 0(같은 식에 대한 분석 정답) |

주의: 정역학 참조가 자기 자신과 일치한다는 결과는 실차의 정확도를 뜻하지 않는다. 기준선도 s1에서 조향축 과부하를 잘못 예측하므로 전체 차량을 unsafe로 판정할 수 있지만 실제 위반한 트레일러 두 축을 모두 놓친다. 따라서 stop-level unsafe 여부만 보고 모델을 평가해서는 안 된다. 축군 과부하율은 축별 분모와 별도로 보고한다.

### 7.3 공개 실측 held-out 계산(M1 제한적 보간)

목적: 최소한 한 개 공개 실측 상태를 미리 정한 작은 보정/검증 분할로 비교할 수 있음을 보여 준다. M1 Table 9의 공차 및 2,000 kg 앞/뒤 상태를 보정, 중앙 상태를 held-out이라고 선언한다. 독립 CoG 좌표가 없어 앞/뒤 위치의 중점이 중앙 위치라는 가정을 사용한다(엄격한 독립 기하 검증 아님). 원본 상태를 보정과 시험으로 선택한 것은 본 보고서의 설계 결정이며 동일 차량의 작은 표를 조사 과정에서 읽었기 때문에 사전등록된 블라인드 평가가 아니다. 출처: https://doi.org/10.1038/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/.

공차 후축 3,840 kg, 앞 위치의 후축 증가 600 kg, 뒤 위치의 후축 증가 2,300 kg이다. 2지점 모델의 후축 증분 m x/L을 이용해 유효 위치를 보정하면 L=3.88 m, 앞 x≈1.164 m, 뒤 x≈4.462 m. 중앙 x=(1.164+4.462)/2=2.813 m라고 가정. 중앙 후축 예측=3,840+(600+2,300)/2=5,290 kg, 앞축 예측=7,840+2,000−5,290=4,550 kg이다. 이 위치 추정은 계량 반력에서 역산했으므로 독립 측정된 위치가 아니다.

| 모델 | 중앙 전축 예측 kg | 중앙 후축 예측 kg | 전축 잔차 kg | 후축 잔차 kg | MAE kg/축 |
|---|---:|---:|---:|---:|---:|
| 총합 균등(9,840/2) | 4,920 | 4,920 | +420 | −440 | 430 |
| 공차+균등 화물(각 축 +1,000) | 5,000 | 4,840 | +500 | −520 | 510 |
| 위치 보간 정역학 | 4,550 | 5,290 | +50 | −70 | 60 |
| 관측 | 4,500 | 5,360 | — | — | — |

계산은 논문 표로부터의 산술 도출이다. 관측 총합은 9,860 kg으로 명목 입력보다 20 kg 큰데 예측 총량을 그 값에 맞추지 않았다. 과부하율은 표의 기술 한도(7,100/11,500 kg) 기준 관측 0/2, 세 모델 예측 모두 0/2. 실제 과부하 분모가 0이므로 FNR=not applicable(과부하 검출 성능 증거 없음). 이 60 kg/축 결과는 단 하나의 상태, 축 2개에 대한 보간 결과이다. 제조사 계량기 편차 50 kg/축을 고려하고 과장하지 않는다. 측정 오차와 모델 오차를 분리할 반복 원자료: not found. 세미트레일러나 실제 부분 하역에 일반화할 수 없다.

### 7.4 평가 지표와 분모 (V/B/M 공통 정의)

관측값 또는 분석 참조값을 q^*_a,s, 예측을 qhat_a,s, 상한을 C_a,s(모두 kg)라 한다. 축군은 다른 ID로 저장한다. 데이터가 missing인 행은 분모에서 제외하되 총 예정 관측수와 누락률을 같이 보고한다. 독립 계량의 불확도 참고: https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf.

$$e_{a,s}=\hat q_{a,s}-q^*_{a,s};\quad MAE=\frac{\sum |e_{a,s}|}{N};\quad RMSE=\sqrt{\frac{\sum e_{a,s}^2}{N}}.$$
$$Bias=\frac{\sum e_{a,s}}{N};\quad E^{max}_s=\max_a |e_{a,s}|.$$
$$\Delta e_{a,s}=(\hat q^+_{a,s}-\hat q^-_{a,s})-(q^{*,+}_{a,s}-q^{*,-}_{a,s}).$$

N은 유효 axle-state 쌍 수. Δe는 동일 축의 하역 직후/직전 변화량 잔차 kg이고 그 MAE 분모는 실제 짝이 있는 축 쌍 수 N_pair이다. Δe는 공차 상수 오차를 일부 상쇄하여 하역 갱신을 시험한다. Δe=0이어도 공차 오차가 존재할 수 있으므로 절대 잔차와 함께 평가한다.

$$y=\mathbf 1(q^*>C),\quad \hat y=\mathbf 1(\hat q>C),\quad O_{obs}=\frac{\sum y}{N},\quad O_{pred}=\frac{\sum\hat y}{N}.$$
$$FNR=\frac{FN}{TP+FN},\qquad FPR=\frac{FP}{TN+FP},\qquad X=\sum_{a,s}\max(0,\hat q_{a,s}-C_{a,s}).$$

O는 축별 과부하율(무차원 또는 %), FNR 분모는 실제 과부하 축 관측, FPR 분모는 실제 정상 축 관측. X는 관측 상태별 초과 질량의 합(kg·축상태를 합산한 지표; 운송한 실제 초과 화물량 아님)이며, 비교 시 N으로 나눈 평균 또는 정차점 수를 함께 제시한다. 0분모는 N/A, 0으로 처리하지 않는다. stop-level 위험 누락은 실측상 하나 이상 위반한 출발 정차점 중 모델이 모두 정상으로 판정한 비율; 각 축의 누락율을 별도로 보고한다.

불확도 u [kg]가 기록된 실측에서는 관측값−u>C일 때 명백한 과부하, 관측값+u≤C일 때 명백한 정상, 나머지는 경계 불확정으로 분류한다(제안 판정 방식). 예측 불확도도 따로 기록한다. 불확정 행은 별도 집계한다. 그룹 한도와 개별 축 한도를 합쳐 하나의 과부하 분모에 넣지 않는다. 여행별 관측 수가 다를 때 전체 micro 평균과 여행별 macro 평균을 같이 기록한다. 무작위 시드를 동일하게 둔 정책 비교는 여행/운행 단위로 짝을 만들고, 축 상태들을 독립 표본처럼 취급하지 않는다.

## 8. 반증 계약 및 새로 확보할 직접 실측 자료

현재 공개 근거의 적용 범위를 다음과 같이 구분한다.
- [확립] 정적 힘·모멘트 평형, 알려진 기하에서 각 지지점에 전달되는 질량의 계산. https://doi.org/10.1016/j.ejtl.2021.100043
- [일반적 실무] 적재 위치와 다중 하역 제약을 함께 검사하고 계량을 활용. https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics ; https://doi.org/10.1016/j.ejor.2022.08.031
- [불확정/모델링 선택] 균등 축군 분담, 어떤 개별 축 오차를 허용할지, 관절형 차량의 suspension-specific 계수. https://trid.trb.org/View/353629. 모든 차량에 적용되는 실측 허용 모델 오차: not found.
- [논쟁/확장 위험] WIM의 대규모 통과 기록이나 계산된 벤치마크만으로 배송 직후 정적 계량의 정확도를 입증할 수 있다는 주장에는 근거가 부족하다. https://www.nature.com/articles/s41597-023-02212-0 ; https://doi.org/10.24352/UB.OVGU-2021-023.

새 계측은 연구용 폐쇄된 계량 장소에서 안전한 하중 범위 내에서 수행한다. 상한 위반을 검증하려고 실제 도로에서 과적 운행하지 않는다. 방법 참고: OIML https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf ; Synák 실험 https://doi.org/10.1038/s41598-023-48083-8 ; 영국 계량 절차 https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles.

제안하는 파일(우리 연구의 신규 자산 설계):
- vehicles.csv: tractor_id,trailer_id,uncoupled_tare,empty_axle_mass,kingpin_geometry,fifthwheel_geometry,axle_spacing,suspension_type,scale_calibration_id.
- cargo.csv: cargo_id,mass_kg,dimensions_m,cog_x_m,cog_measurement_method,cog_uncertainty_m.
- stop_events.csv: trip_id,stop_id,event_seq,phase,load_id,operation,position_before_m,position_after_m,configuration_id,time_s.
- axle_measurements.csv: trip_id,stop_id,phase,axle_id,group_id,measurement_kg,repeat_no,scale_id,uncertainty_kg,temperature/level/condition notes.
- README: 측정기와 교정, 도로/시설 조건, 공차와 운전자/연료 조건, 독립 참조 계량, 스키마, 누락 표식, 익명화 및 CC BY 또는 CC0 공개 허가. 차량 운전자 개인 식별 정보는 제외.

최소 절차(제안): 공차 트랙터 단독·트레일러 지지 분포 및 연결 공차 → 모든 팔레트 질량/위치 측정 → 적재 정지 계량 → 정차점 A 일부 하역·재계량 → B 일부 하역·재계량 → 완전 하역 계량. 앞/뒤 오버행 및 중앙 적재, 서로 다른 차량 기하와 분담 특성을 별도 사례로 둔다. 계량 위치에 따라 현가의 반력이 변할 가능성을 줄이도록 수준·승인 장비·반복을 기록한다. 각 축과 축군을 동시 또는 승인된 절차로 계량하고 독립 총중량과 합산 차이를 비교한다. 법정 허용 오차를 임의 모델 오차 기준으로 전용하지 않는다. OIML 및 계량 지침 근거는 위 URL 참조. 권고 규모는 최소 1개의 완전한 hold-out 차량 조합부터 시작하되, 모집단 일반화 및 안전 FNR을 평가하려면 더 많은 독립 조합·위험 경계 사례가 필요하다. 특정 보편 필요 표본 수: not found.

**사전등록 반증 기준(설계 제안):**
1. V에서 총질량/모멘트 보존, 오버행 하역 반례, 공차 복귀, 화물 순서/축군/트랙터 교체의 정확한 정답을 못 맞추면 구현 실패.
2. B에서 같은 버전·제약·단위와 좌표로 고정된 적재 해를 넣고 외부 checker와 불일치하면 차이 원인이 해명될 때까지 검증 실패/미판정. 외부 checker도 자체 결함 가능성이 있으므로 참조 수식을 통해 양측을 판정한다.
3. M에서 사전 동결한 차량/여행 hold-out의 MAE 및 ΔMAE가 적어도 총질량 균등·공차 균등의 강한 기준선을 개선하지 못하면 복잡 모델 우월성 주장을 기각한다. 위험 허용치보다 큰 과소예측이 있거나 과부하 FNR이 악화하면 안전 판정 방법을 채택하지 않는다. 0건의 과부하 관측으로 FNR=0이라 하지 않는다.
4. 공차 계측과 차량 형상만으로 예측 가능한 것인지, 보정값이 동일 케이스 정답에서 역산된 것인지 분리한다. 보정에 사용한 축 관측은 독립 정확도 평가에서 제외한다.
5. 예측 오차가 지속적으로 장비 불확도와 사용 목적에 정해 둔 한계를 초과할 경우, 축군 분담 모형을 바꾸거나 개별 축 예측을 unknown으로 내린다. 아직 측정되지 않은 보편 MAE 50/100 kg 또는 특정 FNR 합격률을 과학적 기준이라고 주장할 출처: not found.

## 9. 획득·라이선스·한계 최종 체크표

| 자산 | 가져오는 곳 | 사용 권리 | 직접 계측 타당화 | 도입 우선 |
|---|---|---|---|---|
| B1 80개 세미트레일러 + Gendreau 확장 | https://doi.org/10.24352/UB.OVGU-2021-023 | CC BY 4.0 | 불가 | P0 |
| B2 600개 시간창 | https://doi.org/10.24352/UB.OVGU-2020-139 | CC BY-SA 4.0 | 불가 | P1 |
| B3 multi-drop 팔레트 | https://doi.org/10.17632/4zhjc3sj8d.1 | CC BY 4.0 | 불가 | P0 |
| B4 Pollaris 변환 | https://github.com/CorinnaKrebs/Instances | 저장소 명시 라이선스 not found | 불가 | P1/권리 확인 |
| B5 Renault 대회 | https://roadef.org/challenge/2022/en/instances.php | 명시 데이터/코드 재배포 라이선스 not found | 불가 | P1/권리 확인 |
| B6 cross-dock 250개 | https://doi.org/10.5258/SOTON/D2926 | CC0 | 불가 | P2 |
| T1 SolutionValidator | https://github.com/CorinnaKrebs/SolutionValidator | GPL-3.0 | 계산 정답만 | P0 |
| T1 Visualizer | https://github.com/CorinnaKrebs/Visualizer | 종류 독립 확인 not found | 불가 | P2 |
| M1 Synák 실측 표 | https://doi.org/10.1038/s41598-023-48083-8 | 논문 CC BY 4.0 | rigid truck 제한적 가능 | P0 |
| M2 Jančár 세미트레일러 | https://doi.org/10.1016/j.trpro.2025.04.124 | 원문 최종 확인 not found; 서지 CC BY-NC-ND 4.0 | 원문/자료 확보 후 판단 | P0 후속 |
| 완전한 다중 부분 하역 실측 | not found | not found | 아직 없음 | P0 신규 계측 |

우선순위는 본 보고서의 판단이다. 한계: ZIP 및 checker 실행은 미수행, 논문 일부는 출판사 403, Scientific Reports PDF의 웹 스크린샷은 cache miss로 실패했으나 HTML 및 PMC의 원문 표 추출로 수치를 확인했다. 원본 표·공개 소스 코드·메타데이터를 읽어 확인한 내용과 합성 예시를 구분하였다. GitHub에는 이 조사 파일만 커밋하며 외부 코드나 데이터는 복제하지 않는다.

## 10. 이번 관점이 TAKT에 바꾸는 것 → 출처

| 우리 사례에 바뀌는 결정 | 지원 출처 URL |
|---|---|
| 정차점별 잔여 팔레트의 질량과 1차 모멘트를 저장하고 트랙터/트레일러 공차 기여량을 분리; 단일 총량 모델에서 벗어남 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.24352/UB.OVGU-2021-023 |
| 다중 하역의 작은 회귀 세트를 확보하여 출발 이후 반례를 검사 | https://doi.org/10.17632/4zhjc3sj8d.1 ; https://doi.org/10.1016/j.ejor.2022.08.031 |
| 축하중과 시간창을 같은 해에서 각각 판정 | https://doi.org/10.24352/UB.OVGU-2020-139 ; https://doi.org/10.1007/s00291-021-00645-w |
| 외부 GPL 검증기를 독립 검사기로 사용하되 정수 변환·누적 상태·개별 축 분담을 별도 시험 | https://github.com/CorinnaKrebs/SolutionValidator ; https://raw.githubusercontent.com/CorinnaKrebs/SolutionValidator/master/cpp/Validator/ConstraintsLoading.cpp ; https://doi.org/10.1007/s10479-023-05238-0 |
| 자동차 공급망 대규모 적재/일정 비교에는 Renault 공식 사례와 checker를 도입 | https://roadef.org/challenge/2022/en/instances.php ; https://github.com/renault-iaa/challenge-roadef-2022 ; https://doi.org/10.1016/j.ejor.2024.10.020 |
| 픽업/배송·cross-dock 순서 검증을 별도 공개 시간창 자료로 보강 | https://doi.org/10.5258/SOTON/D2926 |
| 실제 축하중 잔차의 최초 smoke test로 MAN의 공차/앞/중앙/뒤 실측표 이용, 모의 4,000/6,000 kg 사례와 분리 | https://doi.org/10.1038/s41598-023-48083-8 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10686979/ |
| 세미트레일러 실측 후속 원문 확보, 완전한 부분 하역 pre/post 공개 자료 공백을 새 계측으로 보완 | https://doi.org/10.1016/j.trpro.2025.04.124 ; https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf ; 완전 충족 공개 자료: not found |
| 축별 과부하율·FNR·잔차·차분 잔차를 별도로 기록하고 실측/계산 합격 표시를 분리 | https://doi.org/10.1038/s41598-023-48083-8 ; https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf ; 지표와 반증 계약은 본 보고서 설계 제안 |
