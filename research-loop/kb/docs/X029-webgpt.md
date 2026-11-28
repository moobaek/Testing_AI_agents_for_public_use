---
id: X029-webgpt
question_id: X029
domain: dispatch-loading
source: webgpt
title: 혼적의 하차 접근성과 적층 강도
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #5 — 적재율과 축중만 만족하는 계획이 현장에서 재적재를 요구하거나 화물을 손상시키지 않도록 하기 위해 필요하다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X029 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X029 연구 보고서 — 3차원 적재 가능성과 다중 정차 하역·적층 안전의 분리 검증

- 조사 기준일: 2026-11-28
- 대상: 지역 제조 물류 게임의 배차·상차·하차·빈 랙 회수 모델
- 질문: 총중량과 총부피가 허용 범위이고 3차원 배치도 가능한 화물이 실제로는 하역 불가능하거나 적층 위험한 경우를 어떻게 사전에 차단할 것인가?
- 방법: 지정된 3개 출처에서 시작하여 학술 원문, 저자 배포 데이터·코드, 국제기관 지침 및 자동차 공급업체 공개 문서까지 확인. 실측·문헌 보고값, 수학적 귀결, 프로젝트용 제안 및 합성 시험을 구분했다. Deep Research는 사용하지 않았다.
- 가정: 최초 구현은 직육면체 단위 화물, 수직 상향 z축, 수평 직교 배치, 지정된 적재문, 강체·준정적 조건, 정차별 배송/회수 집합 및 취급 장비가 사전에 알려진 경우다. 기본 정책은 다른 정차의 화물을 일시 반출하거나 재배치하지 않는 것이다. 실제 차량의 적재 승인, 동적 구조 안전 인증을 대체하지 않는다.
- 미확인 사항은 'not found'라고 표시한다. 합성 시험의 치수와 강도는 문헌에서 측정한 값이 아니다. 공개 코드 및 데이터의 배포 상태는 확인했으나 다운로드한 전체 원시 데이터에 대한 실행·재현 실험은 수행하지 않았다.

## 0. 결론과 판정 계약

**권고: 배차 알고리즘에 적재 배치 생성기와 독립 실행 가능성 검사기를 분리하고, 모든 정차 및 개별 취급 동작마다 검사기의 합격 증명서를 요구한다.** 최적화 대상은 비용·정시율·적재율이지만 충돌, 하역 불가, 위험한 적층, 축하중 초과 및 출고 전 정보 누락은 비용을 지불하여 허용할 수 있는 위반이 아니다. 이것은 프로젝트용 판정 계약이다.

문헌상 3L-CVRP(3-dimensional loading capacitated vehicle routing problem)는 경로와 3차원 적재를 결합한다. Gendreau, Iori, Laporte, Martello(2006), Transportation Science 40(3), 342–350: https://doi.org/10.1287/trsc.1050.0145 . Krebs, Ehmke, Koch(2021)는 여기에 하중 전달, 접근성, 축하중을 포함하는 모델을 분석했다: https://link.springer.com/article/10.1007/s00291-021-00645-w . Krebs와 Ehmke(2023)는 독립 검증기·시각화 도구를 제시하고, 문헌의 일부 상세 해가 제약을 위반하거나 보고된 목적값과 달랐다고 밝혔다: https://link.springer.com/article/10.1007/s10479-023-05238-0 .

핵심 설계 원칙은 다음과 같다.

| 구분 | 필요한 판정 | 결론 및 근거 |
|---|---|---|
| 총량 | 총중량 및 총 외형 부피 | 빠른 필요조건이지 충분조건이 아님. https://doi.org/10.1016/j.cor.2020.105186 |
| 3D 형상 | 허용 방향, 공간 경계, 비겹침 | 정지 배치가 가능한가? https://doi.org/10.1016/j.cor.2020.105186 |
| 지지·적층 | 접촉 면적, 전체 스택 하중, 지지 다각형, 강도 | 다른 화물에 손상이나 붕괴를 유발하지 않는가? https://link.springer.com/article/10.1007/s00291-021-00645-w |
| 하역 | 지정된 문까지의 경로, 순서, 장비 접근 | 정차마다 대상 화물을 다른 고객 화물의 재배치 없이 반출할 수 있는가? https://doi.org/10.1111/j.1475-3995.2009.00714.x |
| 회수 | 회수품 삽입과 이후 정차 접근 | 배송품과 회수품의 공존을 검사해야 함. https://doi.org/10.24352/UB.OVGU-2018-559 |
| 차량 | 트레일러·견인차·화물 하중 분리, 축하중, 고정 | 적재 상태 변화 후에도 한계를 만족하는가? https://doi.org/10.1016/j.ejtl.2021.100043 ; https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx |

프로젝트 적용의 판정 결과는 PASS(제약과 동작의 증명 있음), FAIL(구체적인 위반 있음), UNKNOWN(필수 데이터 부족, 탐색 시간 초과 또는 미검증)으로 분리한다. UNKNOWN을 PASS로 승격하지 않는다. 배치 후보의 FAIL과 모든 가능한 배치에 대한 INFEASIBLE 증명도 구분한다.

## 1. 근거 분류와 조사 범위

| 분류 | 의미 | 사례 |
|---|---|---|
| 확립된 수학 및 모델 | 명시적 가정 아래 성립하는 조건이나 정역학, 문헌의 재현 가능한 정의 | 직육면체 분리 조건, 질량·모멘트 평형, 배송 우선순위의 충돌 검사 |
| 확인된 문헌 결과 | 특정 문제·제약·실험 환경에서 논문이 보고한 관찰 | 건축자재 적재 사례, 3L-VRPTW 제약 실험, BED-BPP 평가 점수 |
| 일반 지침·관행 | 공식 지침이나 특정 업체가 규정한 프로세스; 범용 수치로 해석 금지 | CTU Code의 적재 계획·고정, OEM 승인 포장과 취급 |
| 경합하는 모델 선택 | 연구마다 조건·목적·보수성이 다르고 단일 보편값은 확인되지 않음 | 면적비 안정성 대 정적 평형 대 동적 검증, LIFO 대 다문·재배치 허용 |
| 본 보고서의 제안 | TAKT의 테스트·데이터 모델·허용 오차·회귀시험 설계 | §6–9의 상태 기계와 합성 케이스 |
| not found | 검색 범위에서 필요한 정확한 수치·자료·검증을 확보하지 못함 | 실제 랙 유형별 하중 한계와 전체 실차 재현 데이터 |

문헌의 제약 분류를 정리한 Bortfeldt, Wäscher(2013), European Journal of Operational Research 229(1), 1–20: https://doi.org/10.1016/j.ejor.2012.12.006 . 여러 실무 조건을 각각 수식화하고 실험한 Nascimento, de Queiroz, Junqueira(2021), Computers & Operations Research 128, 105186: https://doi.org/10.1016/j.cor.2020.105186 . 국제 지침은 IMO·ILO·UNECE의 2014 CTU Code를 사용한다. 이는 해상·육상 화물 운송 단위에 관한 비강제적 국제 실무 지침이며, 개별 관할 법과 차량 제조사 한도를 대체하지 않는다: https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx ; https://unece.org/transport/documents/standards/ctu-code . 2025 revision이라는 작업문서도 검색되었으나 본 보고서는 그 개정의 채택 또는 법적 효력을 확인·주장하지 않는다: https://unece.org/transport/documents/2026/07/working-documents/imoilounece-code-practice-packing-cargo-transport .

## 2. 상차 전에 알아야 하는 데이터와 물리 경계

### 2.1 화물 단위와 포장 규격

운송 취급 단위(handling unit, HU)를 부품 품목이나 주문 행과 구분한다. 예를 들어 랙 안에 여러 부품이 있어도 외부 물류 동작이 랙 단위라면, 그 랙의 외형·질량·포크 접촉면이 차량 적재 모델의 입력이다. 부품 수량과 주문 연결은 별도 관계로 보존한다. 다음은 제안 스키마다. 근거: 3L-CVRP의 품목 크기·질량·제약 정의 https://link.springer.com/article/10.1007/s10479-023-05238-0 ; CTU Code chapter 9 https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23101941/9.3%2BPrinciples%2Bof%2Bpacking .

| 엔티티 | 필수 또는 조건부 입력 | 단위 및 자료의 출처 |
|---|---|---|
| CargoUnit | unit_id, SKU/part, quantity, package_type_id, full/empty/folded, pickup_stop, delivery_stop | 식별자·개수; 발주·출고 명세 및 포장 마스터 |
| PackageType | 외형 길이·폭·높이, 빈 포장 질량, 내용물 허용 질량, 허용 방향 집합, 포크 삽입면 | mm, kg, enum; 승인 도면·실측 |
| CargoUnit | 실제 총질량 m, 중심 위치 c, 실제 외형, 돌출·변형 상태 | kg, mm; 저울, 도면, 측정값 |
| StackSpec | 허용 상부하중 Fmax, 허용 압력 pmax, 적층 가능 조합, 최대 단수, 고정·맞물림 조건, 상하 접촉 패치 | N, Pa, 개수, mm; 제작사 시험 또는 승인 규격 |
| Trailer | trailer_id, 내부 자유 공간, 문·기둥·휠하우스 등 장애물, 바닥 하중 한계, 자중과 중심, 킹핀·차축 위치, 허용 하중, 고정점 | mm, kg, N, Pa; 차량 도면·명판 |
| Tractor | tractor_id, 공차 축별 질량, 휠베이스, 제5륜 위치와 허용 수직하중, 허용 축·총결합중량 | mm, kg; 실제 구성 및 규격 |
| Stop | stop_id, 선행 방문, 하역/상차 집합, 문 방향, 장비, 작업 순서, 작업 가능 시간, 재배치 허용 여부·공간 | mm, tick 또는 s, enum; 도크·운영 계약 |
| HandlingEquipment | 포크 길이·간격·접근 높이, 최소 작업 여유, 회전 및 인양 공간, 허용 하중 | mm, kg; 장비 제조사 및 현장 규칙 |
| LoadPlan | trailer_id, cargo_unit_id, 3D 좌표·방향, 접촉 관계, 고정 장치, 삽입/반출 순서, 적용 규격 버전 | mm 및 ID; 배치 생성기의 출력 |
| Evidence | source_url/document_id, 개정일, 단위, 시험 조건, 허용 불확실성, 확인 여부 | 메타데이터; 버전 고정 |

상차 전 확정해야 하는 기본 계약: 어떤 물건을 어디서 받아 어디에 내려야 하는지, 언제 사용 가능해지는지, 어느 문과 장비로 취급하는지, 랙을 어느 방향으로 적층할 수 있는지. 계획 이후 실물·규격이 바뀌면 증명서를 무효화한다(제안).

### 2.2 자동차 포장과 랙에서의 추가 정보

자동차 업계의 특정 실무 사례로 STEYR Automotive의 Supply Chain and Logistics Guideline은 합의된 포장과 반납용 용기 취급, 적층 높이 한도 및 빈 접이식 용기 취급을 요구한다. 해당 업체의 지침일 뿐 다른 업체의 한도로 일반화하지 않는다: https://steyr-automotive.com/fileadmin/user_upload/Downloads/AN_15_01_20_en_Supply_Chain-_and_Logistics_Guideline_V1.0.pdf . BMW의 International Purchasing Conditions(2018) 4.1은 BMW 포장 매뉴얼에 맞는 포장과 필요한 포장 데이터의 제공을 요구하고, 관련 매뉴얼의 B2B 경로를 명시한다: https://b2b.bmw.com/documents/14402/%207501963/180331_IPC%2B2018_EN_clean_v2.pdf/150a812c-228b-7ffc-323e-f576133c39ae . Autoneum의 공급업체 물류 매뉴얼도 표준 외형, 반복 사용 포장 및 적층성을 명시한다: https://www.autoneum.com/wp-content/uploads/2025/04/BGEU_Supplier-Logistics-Manual-SLM_V7.pdf .

랙에 대해서는 다음을 별도 규격으로 요구한다(제안). 프레임의 외형면과 실제 하중 전달 면은 다를 수 있으므로 바닥 전체가 지지된다고 자동 가정하지 않는다. 네 모서리 포스트 또는 맞물림부별 하중 한계, 잠금 상태, 상부 돌출, 변형 및 파손 검사, 랙 모델 간 조합, 접힌 빈 랙과 적재 랙 간 조합, 지게차 접근 여유를 입력한다. 실제 접촉 면적을 쓰는 정역학 모델의 근거: https://link.springer.com/article/10.1007/s00291-021-00645-w ; 포장별 취급·안전 지침 근거: https://unece.org/transport/documents/standards/ctu-code .

- 지정 자동차 공장별 실제 랙 카탈로그 전체, 포스트별 허용하중, 동적 시험 성적서, 정확한 현장 하역 여유·방향 분포: not found.
- BMW·Škoda·Toyota·Hyundai 각각의 실제 다중 정차 좌표·화물 스택·축하중 이력을 동시에 공개한 검증용 데이터: not found.
- 랙별 강도가 없는 경우 임의로 택배 상자의 평균 강도를 부여하지 않는다. 바닥 단층 적재 등 승인된 제한 프로파일이 존재할 때만 별도 평가하고, 그렇지 않으면 UNKNOWN으로 출고를 보류한다(제안).

### 2.3 오프라인 정보와 온라인 정보

BED-BPP의 오프라인 과제는 모든 물품을 알고 순서를 바꿀 수 있지만, 온라인 과제는 도착 순서가 고정된다. 일부 미리보기와 제한 선택이 허용되는 과제도 있다: https://floriankagerer.github.io/leaderboard/ . 실제 게임에서는 배차 시점에 존재하는 주문·회수 예고만 알고, 이후 생성되는 요청을 미리 사용하지 않도록 정보 시점을 분리한다(제안). 상차 직전에 계근·손상 상태를 갱신하고, 예고되지 않은 회수 발생 시 증분 재계획을 요구한다.

## 3. 실행 가능성 제약의 수식

이 절의 식은 출처의 직교 적재·정역학 개념을 TAKT 검증기용으로 통일하여 재정의한 것이다. 문헌 식 번호를 그대로 복제한 것이 아니며, 특정 실차 승인 공식으로 제시하지 않는다.

### 3.1 좌표, 회전 및 경계

트레일러 내부를 \([0,L]\times[0,W]\times[0,H]\)로 두고, 후면 문은 x=0, 안쪽으로 +x, 폭 +y, 위 +z로 정의한다. 길이 단위는 계산 전 m 또는 정수 mm 하나로 통일한다. 아래 식에서 m를 기본으로, 질량 kg, 힘 N, 압력 Pa를 쓴다.

화물 i의 원래 치수 \((a_i,b_i,c_i)\), 방향 \(r_i\in R_i\), 회전 후 길이·폭·높이 \((l_i,w_i,h_i)=\pi_{r_i}(a_i,b_i,c_i)\), 최소 좌표 \((x_i,y_i,z_i)\), 질량 \(m_i\)를 정의한다. \(R_i\)는 승인된 직교 방향 집합이다. 예를 들어 수직 방향 유지가 요구되면 수평 회전만 고려하는 모델을 선택할 수 있다. 랙의 포크 접근 방향은 동일 외형을 가진 회전이라도 구분한다.

$$
0\le x_i\le L-l_i,\quad
0\le y_i\le W-w_i,\quad
0\le z_i\le H-h_i.
$$

문틀이나 고정 기둥 등 내부 장애물도 금지 부피로 모델링한다. 외형 경계와 충돌 모델 근거: https://doi.org/10.1016/j.cor.2020.105186 ; https://doi.org/10.1038/s41598-023-39013-9 ; https://link.springer.com/article/10.1007/s10479-023-05238-0 .

### 3.2 3D 비겹침

동시에 적재된 서로 다른 i,j에 대해 다음 여섯 조건 중 하나 이상이 성립해야 한다.

$$
\begin{aligned}
x_i+l_i&\le x_j\ \lor\ x_j+l_j\le x_i\\
\lor\ y_i+w_i&\le y_j\ \lor\ y_j+w_j\le y_i\\
\lor\ z_i+h_i&\le z_j\ \lor\ z_j+h_j\le z_i .
\end{aligned}
$$

직교 직육면체에서 이는 내부 부피가 겹치지 않을 필요충분조건이다. 면 접촉은 허용되지만 실제 장비 여유가 필요할 경우 이동 경로의 물체에 적절한 여유를 적용한다. 적층 접촉까지 전부 벌리는 식으로 일괄 여유를 적용해서는 안 된다. MIP 구현은 여섯 분리 방향 이진 변수의 합을 1 이상으로 제한하고 각 방향의 부등식을 지시 제약으로 적용할 수 있다. CP-SAT에서는 방향별 불리언과 논리합으로 구현하는 것을 권고한다. 출처: https://doi.org/10.1016/j.cor.2020.105186 ; https://doi.org/10.1038/s41598-023-39013-9 .

정차 상태 S에서 적재된 HU 집합 \(I(S)\), 순수 화물과 포장을 포함한 질량 \(M(S)\), 외형 부피 \(V(S)\):

$$
M(S)=\sum_{i\in I(S)}m_i,\quad
V(S)=\sum_{i\in I(S)}l_iw_ih_i,\quad
M(S)\le M_{\rm payload},\quad V(S)\le LWH.
$$

\(M_{\rm payload}\)는 해당 차량 조합과 운행 조건의 유효 적재 한계(kg)다. 두 합계는 형상 판정의 빠른 사전 필터다. 근거: https://doi.org/10.1016/j.cor.2020.105186 .

### 3.3 직접 지지 면적

\(B_i=[x_i,x_i+l_i]\times[y_i,y_i+w_i]\)를 밑면 투영으로 정의한다. 지지 접촉의 높이가 허용 오차 \(\epsilon_z\) 안에서 일치해야 한다. 아래 식은 단순한 평평한 상하 직육면체 접촉이다.

$$
A_{ij}=
\begin{cases}
[\min(x_i+l_i,x_j+l_j)-\max(x_i,x_j)]_+
[\min(y_i+w_i,y_j+w_j)-\max(y_i,y_j)]_+,
& |z_i-z_j-h_j|\le\epsilon_z,\\
0,& \text{otherwise}.
\end{cases}
$$

\([u]_+=\max(0,u)\), \(A_{ij}\)는 i가 아래 j로부터 받는 접촉 면적(m²)이다. 바닥 z=0은 별도 가상 지지체 0으로 등록하고, 바닥 지지 가능 패치를 적용한다.

\(P_{ij}\)를 실제 접촉 패치(면의 교집합), \(S_i=\bigcup_{j\in J_i}P_{ij}\)를 지지 패치의 합집합, \(J_i\)를 직접 지지체 집합으로 정의한다.

$$
s_i=\frac{|S_i|}{l_iw_i},\quad 0\le s_i\le 1,\qquad s_i\ge \alpha_i.
$$

\(s_i\)와 \(\alpha_i\)는 무차원이다. 겹치는 접촉 면적을 중복 합산하지 않는다. 포스트형 랙은 전체 외형 밑면을 분모로 하는 택배 상자 면적 기준과 다른 기하 조건을 사용해야 한다. 실제 발판·모서리 잠금 지지 패치를 모두 검사한다. 100% 지지 정책은 평평한 상자용 보수적 프로파일의 예이지 모든 랙의 표준이 아니다.

지지 면적과 강도 제약 문헌: Krebs, Ehmke, Koch(2021), OR Spectrum 43, 835–875, https://link.springer.com/article/10.1007/s00291-021-00645-w ; Nascimento 등(2021), https://doi.org/10.1016/j.cor.2020.105186 ; Junqueira 등의 연구, Computers & Operations Research 39(1), 74–85 (2012), https://doi.org/10.1016/j.cor.2010.07.017 .

**면적비의 한계(수학적 귀결):** 같은 면적비라도 지지가 한쪽 모서리에 집중되면 중심이 지지 영역 밖에 있을 수 있다. 이상적인 강체에 수직 중력만 작용하고 접촉이 압축력만 전달한다는 조건에서는 하중 합력의 수평 작용점이 지지 패치의 볼록껍질 안에 있어야 한다. 무게중심 대신 상부에서 전달된 하중까지 포함한 합력 작용점을 사용한다. 마찰·동적 가속·변형은 별개다. 실제 모든 랙에 적용 가능한 보편 \(\alpha\) 실측 범위: not found.

### 3.4 상부하중 전달 및 하중 지지 강도

직접 위에 놓인 한 상자의 질량만 비교하는 방식은 다층 적재의 누적 하중을 누락한다. 위에서 아래로 전달되는 힘을 계산하는 근사 또는 힘·모멘트 평형 검사를 사용한다. Krebs 등(2021), §4.3, 식 (1)–(3)의 면적 비례 하중 전달 근거: https://link.springer.com/article/10.1007/s00291-021-00645-w .

중력가속도 \(g=9.81\ {\rm m/s^2}\)를 모델 상수로 둔다. 아래 식에서 \(T_i\)는 i의 자체 무게와 상부 하중의 합(N), \(f_{ij}\)는 i가 아래 j에 전달하는 압축력(N)이다.

$$
T_i=m_ig+\sum_{k:i\in J_k}f_{ki},\qquad
f_{ij}=T_i\frac{A_{ij}}{\sum_{u\in J_i} A_{iu}}.
$$

분모가 0이고 \(T_i>0\)이면 실패한다(공중에 떠 있는 화물). i가 받는 상부하중:

$$
F_i^{\rm above}=\sum_{k:i\in J_k}f_{ki}\le F_i^{\max}.
$$

접촉면을 패치 \(P_{ki}\)로 두고 균등 압력을 가정한 간단한 근사:

$$
p_i(u,v)=\sum_{k:i\in J_k}
\frac{f_{ki}}{A_{ki}}\,\mathbf 1_{(u,v)\in P_{ki}},
\qquad \max_{(u,v)}p_i(u,v)\le p_i^{\max}.
$$

\(p_i\)와 \(p_i^{\max}\)는 N/m²=Pa. 상부하중 Fmax가 kg 상당량으로 제공되면 \(F_i^{\max}=g\,m_i^{\rm above,max}\)로 변환하며 자중을 상부하중에 중복 포함하지 않는다. 전체 스택은 z가 높은 것부터 계산하는 방향성 비순환 접촉 그래프를 사용한다.

면적 비례는 힘 보존 근사이고 접촉 모멘트 평형을 보장하지 않는다. 따라서 위험 판정에는 다음 대안이 더 적합하다(본 보고서의 정역학 검증기 제안). 각 접촉 패치를 유한한 위치 \(q_{ijr}=(q_x,q_y)\)의 점으로 대표하고 미지 압축력 \(f_{ijr}\ge 0\)를 둔다. 각 화물 i에 대해:

$$
\sum_{j,r}f_{ijr}-\sum_{k,r}f_{kir}=m_ig,
$$

$$
\sum_{j,r}q_{ijr,x}f_{ijr}-\sum_{k,r}q_{kir,x}f_{kir}=m_ig\,c_{i,x},
$$

$$
\sum_{j,r}q_{ijr,y}f_{ijr}-\sum_{k,r}q_{kir,y}f_{kir}=m_ig\,c_{i,y}.
$$

\(c_i\)는 적재 좌표에서 실제 무게중심(m)이다. 각 포스트·패치의 승인 힘 한계 및 전체 상부하중 제한을 동시에 넣고 LP 실행 가능성 여부를 구한다. 연속 패치를 유한 점으로 근사하는 방법과 허용 힘 배분은 별도 검증한다. 이 방식은 접촉 부재·모멘트·총 힘을 함께 고려하지만 탄성·소성·마찰·체결부 파손을 완전히 계산하는 모델은 아니다. 자료 근거: https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.cor.2010.07.017 .

강도 증거의 요구 조건: 적재 방향, 접촉 위치, 온습도나 열화 등 시험 환경, 사용 주기, 시험 하중과 허용 사용 하중의 구분, 파손·변형 기준 및 안전계수. 특정 강도의 문헌 예시는 건축자재 사례의 서로 다른 LBS(kg/cm²로 표기)이며 자동차 랙의 값이 아니다: Christensen & Rousøe(2007), 표 6, https://www2.imm.dtu.dk/pubdb/edoc/imm5342.pdf . 자동차 랙의 보편 pmax·Fmax·안전계수 또는 이를 동일한 조건에서 측정한 공개 표: not found.

### 3.5 하역 가능성: 출구까지 쓸린 공간

후면 x=0 문을 향해 -x 방향으로 직선 이동시키는 기본 모델이다. i의 상하·좌우 방향이 고정되고 z 높이가 유지되는 반출이며, 별도 인양이 필요하면 이를 동작 계획에 추가한다. i가 완전히 문 밖으로 나갈 때까지 트레일러 내부에 남는 이동 부피는

$$
E_i=[0,x_i+l_i]\times[y_i,y_i+w_i]\times[z_i,z_i+h_i].
$$

\(Q_j\)를 j의 실제 점유 직육면체, \({\rm int}\)를 내부라 두면, 다른 남아 있는 화물 j에 대해

$$
{\rm int}(E_i)\cap{\rm int}(Q_j)=\varnothing
\quad\forall j\in I(S)\setminus\{i\}.
$$

문틀 유효 폭·높이, 장애물, 포크·장비의 쓸린 공간도 별도로 같은 방식으로 검사한다. 이동 시작의 정상 접촉은 허용하되, 접촉에서 벗어나기 위한 상승·이격이 필요한 경우 동작을 생략하지 않는다. 상부 화물 j가 i를 지지체로 사용한다면 i 반출 전 j를 안전하게 제거하거나 승인된 별도 지지 방식을 입증해야 한다. 단순 프로파일은 상부에 직접 의존하는 화물이 남아 있으면 반출을 금지한다.

이를 선행 그래프로 표현한다. i의 반출을 막는 j에 간선 \(j\rightarrow i\)를 추가한다. 기하 차단, 상부 지지 의존, 고정장치·작업 순서가 간선의 원인이다. 배송 정차 번호 \(d_i\)가 작을수록 먼저 배송되므로 재배치가 금지된 기본 프로파일에서는

$$
j\rightarrow i \ \Longrightarrow\ d_j\le d_i.
$$

같은 정차 안에서는 간선의 위상정렬 또는 실제 동작 탐색을 수행한다. 정적 간선만으로 통과시키지 말고 매 반출 후 접촉 관계와 경로를 갱신한다. 직선 경로+상부 의존성의 근거: https://doi.org/10.1287/trsc.1050.0145 ; https://doi.org/10.1111/j.1475-3995.2009.00714.x ; https://link.springer.com/article/10.1007/s10479-023-05238-0 .

여러 문이나 재배치를 허용할 경우 경로 \(\gamma_i(t)\)와 물체/장비 변환 \(T_i(t)\)를 명시한다. \(\bigcup_t T_i(t)Q_i\)와 남은 물체 및 장애물의 내부가 교차하지 않아야 하고, 이동 중 지지 및 인양 조건을 만족해야 한다. 재배치는 허용 정차·임시 보관 면적·추가 작업 시간을 소모하는 명시적 이벤트로만 처리한다. 다중 문과 회수 분리의 문헌 근거: https://doi.org/10.24352/UB.OVGU-2018-559 .

### 3.6 중심, 트레일러와 견인차, 축하중의 분리

단순 총하중 한도만으로 축별 제한을 판정하지 않는다. Krebs & Ehmke(2021), EURO Journal on Transportation and Logistics 10, 100043은 트레일러가 있는 차량과 없는 차량의 축하중을 정역학으로 다루고, 개별 화물 배치마다 검사할 필요를 제시한다: https://doi.org/10.1016/j.ejtl.2021.100043 ; 저자 working paper https://doi.org/10.24352/UB.OVGU-2020-140 .

본 보고서의 간단한 세미트레일러 2지점 모델: 킹핀을 \(\xi=0\), 트레일러 축군을 \(\xi=D>0\)로 둔다. \(\xi\)는 §3.1 적재 좌표에서 차량 기준으로 변환한 종방향 위치(m)다. 트레일러 자체 질량 \(m_T\), 그 무게중심 \(\xi_T\), 화물 i의 중심 \(\xi_i\)를 사용한다. 식의 결과 \(K\)와 \(A_T\)는 수직 반력(N)이다.

$$
A_T=\frac{g(m_T\xi_T+\sum_i m_i\xi_i)}{D},
\quad K=g(m_T+\sum_i m_i)-A_T.
$$

견인차 자체 질량 및 축별 공차 반력을 따로 저장한다. 전축과 후축 간 거리 \(B\), 전축 기준 제5륜 위치 \(f\)를 사용할 때:

$$
A_F=A_{F,0}+K(1-f/B),\qquad
A_R=A_{R,0}+Kf/B.
$$

\(A_{F,0},A_{R,0}\)는 견인차 공차 반력(N). \(A_F+A_R+A_T=g(m_{\rm tractor}+m_T+\sum_i m_i)\)를 수치 검산한다. \(K\)는 내부 연결 반력이므로 결합 차량 총질량에서 중복 합산하지 않는다. 제5륜·축군 한도와 차량 총중량 및 최소 조향 하중 등의 승인 조건을 검사한다. 축군 내 실제 여러 축의 분담은 현가장치·설계 규격 없이는 단정하지 않는다. 해당 세미트레일러 상세 모델·축 한도는 차량별로 필요하다. 특정 지역 법적 축중량 수치의 통합 검증표: not found(이번 조사 범위 아님).

화물 자체 중심:

$$
\mathbf c_{\rm cargo}(S)=\frac{\sum_i m_i\mathbf c_i}{\sum_i m_i}
$$

분모는 현재 적재 HU 총질량, 빈 차량에서는 cargo CoG를 정의하지 않는다. 차량 자체 중심과 적재 화물 중심은 별도 지표다. CTU의 하중 분포·집중하중·고정 관련 지침: https://unece.org/transport/documents/standards/ctu-code ; https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx .

### 3.7 동적 안전과 정역학 모델의 경계

국제 CTU Code는 상·하차 중 적층의 자체 안정성과 운송 중 가속으로 인한 미끄럼·전도를 따로 다룬다: https://wiki.unece.org/pages/viewpage.action?navigatingVersions=true&pageId=23759896 . 준정적 검증기를 통과해도 제동, 코너링, 노면 진동과 고정 실패는 검증되지 않는다. 동적 검토의 단순 출발식은 \(F_{\rm inertia}=m a\) (N), 마찰력의 최대치 \(F_{\rm friction}\le\mu N\) (N), 전도는 복원 모멘트와 전도 모멘트를 비교하는 것이다. 여기서 a는 가속도(m/s²), \(\mu\)는 마찰계수, N은 수직 반력이다. 실제 계산은 방향별 규격의 하중 조건, 래싱 강도·각도, 블로킹, 체결 및 차체의 승인 규격을 필요로 한다.

CTU Code 2014 chapter 9 및 annex 7의 적재 계획·안전 고정 범위를 적용한다. 프로젝트 기본 모형이 정적이라면 STATIC_PASS와 TRANSPORT_SECUREMENT_PASS를 별도 표시한다. 실제 승인된 동적 조건·고정 계획이 없을 때는 실차 안전 인증 상태 UNKNOWN이다. 문헌의 박스 접촉비나 Blender 안정성 평가를 실차 인증으로 대체하지 않는다.

## 4. 문헌에서 보고된 적재율 및 실무 제약의 영향

### 4.1 지표의 분모

본 보고서에서 쓰는 고정 차량 공간 이용률, 요구량 대비 실제 적재률은 각각 다음과 같다.

$$
U_V=100\,\frac{\sum_{i\in I_{\rm loaded}}l_iw_ih_i}{LWH},
\quad
R_V=100\,\frac{\sum_{i\in I_{\rm requested}}l_iw_ih_i}{LWH},
\quad
U_N=100\,\frac{|I_{\rm loaded}|}{|I_{\rm requested}|}.
$$

\(U_V\)는 차량의 고정 내적 공간 대비 적재 외형 부피, \(R_V\)는 요구 전체의 동일 차량 대비 부피이며 100%를 초과할 수 있다. \(U_N\)은 HU 개수 비율이다. 요구 전체 적재 여부를 \(U_V\)만으로 판단하지 않는다. 연구의 용적 최대화 목적 및 실차 사례의 두 지표 구분 근거: https://doi.org/10.1016/j.cor.2020.105186 ; https://www2.imm.dtu.dk/pubdb/edoc/imm5342.pdf .

### 4.2 다중 정차와 하중 지지가 실제 적재를 제한하는 사례

Christensen & Rousøe, 2007, DTU IMM Technical Report 2007-15; 후속 저널 논문 2009, International Transactions in Operational Research 16(6), 727–743. 원문: https://www2.imm.dtu.dk/pubdb/edoc/imm5342.pdf ; https://doi.org/10.1111/j.1475-3995.2009.00714.x .

아래는 기술보고서 표 2·5의 보고값으로, 건축자재 실제 주문과 생성된 주문을 분리했다. 원문은 일부 차량에서 후면뿐 아니라 양측 반출을 허용하므로 후면 전용 랙 차량과 동일 조건이 아니다.

| 사례 | 고객 수 | 요청 HU | 요구 부피비 % | 실제 적재 공간 이용률 % | 미적재 HU |
|---|---:|---:|---:|---:|---:|
| OR-Library BR1–7, 단일 고객 | 1 | — | — | 평균 90.48 | — |
| 실제 건축자재 #8 | 6 | 19 | 71.21 | 71.21 | 0 |
| 생성 #9 | 4 | 25 | 39.17 | 35.23 | 1 |
| 생성 #10 | 4 | 31 | 83.68 | 61.97 | 16 |
| 생성 #14 | 5 | 20 | 31.54 | 31.54 | 0 |
| 생성 #17 | 4 | 17 | 28.10 | 24.16 | 1 |

출처: https://www2.imm.dtu.dk/pubdb/edoc/imm5342.pdf (표 2와 5). 실제 8건은 전량 적재, 그 데이터를 기반으로 생성한 9건 가운데 1건만 전량 적재를 찾았다. 나머지 8/9=88.9%는 해당 휴리스틱의 전량 적재 미발견 비율이지 전체 가능한 배치의 불가능성 증명이 아니다. 원문의 생성 문제는 일부 이례적인 치수·강도·배송 조합을 포함한다. 약 28%만 요구되어도 모두 싣지 못한 예가 존재한다는 관찰은 총량 필터의 한계를 설명하지만 랙 업계의 불가능 비율은 아니다.

### 4.3 제약별 영향을 분리한 정확 알고리즘 실험

Nascimento, de Queiroz, Junqueira(2021), Computers & Operations Research 128, 105186. https://doi.org/10.1016/j.cor.2020.105186 . 표 4–5는 80개 기존 인스턴스를 실무 조건별로 변형하여 비교하고, 인스턴스마다 3,600초 제한을 둔다. 아래는 최적해를 얻은 인스턴스의 해당 클래스 평균 적재율(OPT 열) 및 그 클래스 내 최적 해결 비율이다. 미해결은 UB 등 다른 통계로 보고되므로 OPT 평균의 분모가 달라질 수 있다. 동일한 100% 해결 사례인 Class 5를 직접 비교한다.

| 시나리오 | Class 2 OPT 적재율 % | Class 2 최적 해결 % | Class 5 OPT 적재율 % | Class 5 최적 해결 % |
|---|---:|---:|---:|---:|
| 실무 조건 미적용 | 78.54 | 100 | 68.24 | 100 |
| 상부 하중/면적 압력 한계 | 71.32 | 70 | 64.06 | 100 |
| 다중 정차 | 76.93 | 90 | 65.61 | 100 |

출처: https://doi.org/10.1016/j.cor.2020.105186 (표 4–5, scenarios 1, 9, 10). Class 5에서 압력 한계 적용은 4.18%p, 다중 정차 적용은 2.63%p 감소(위 표 차이로 계산). Class 2의 최적해 표본 집합이 달라 단순 차를 동일 인스턴스의 효과로 해석하지 않는다. 이 연구의 전체 최적해 해결률은 저자 보고 기준 70% 초과이며, 미해결이 곧 불가능이라는 뜻은 아니다. 이 표는 일부 제약 개별 적용이지 모든 제약을 결합한 랙 실험이 아니다.

### 4.4 경로 비용 및 실제 접근 제약

Krebs, Ehmke, Koch(2021), OR Spectrum 43, 835–875, §6.4.2. https://link.springer.com/article/10.1007/s00291-021-00645-w . 신규 인스턴스 600개, 제약 집합 10개, 각 5회 실행으로 총 30,000개 계산 결과를 비교했다. 기본 제약 P1 대비 접근성 제약 P7의 평균 차량 수 증가 4.06%, 총주행거리 증가 2.80%를 보고한다. 수치의 분모는 기본 제약의 해당 목적값이며, 실물 랙 시험의 백분율이 아니다. 하중 전달 완전 모델의 추가 계산 부담도 보고되며, 저자들은 물리적으로 현실적인 완전 전달 변형을 추천했다.

일반화 가능성: 접근성 조건이 더 엄격해질수록 동일 모델 안에서는 실행 가능 해의 집합이 작아지거나 동일하다. 하지만 휴리스틱 성능이나 계산 시간은 단조적일 필요가 없다. 비용·적재율의 보편적 감소 계수, 실제 자동차 랙의 분포별 제약 위반률, 실차 파손률과 모델 합격률의 상관: not found.

### 4.5 독립 검증의 실제 필요성

Krebs & Ehmke(2023), Annals of Operations Research 326, 561–579: https://link.springer.com/article/10.1007/s10479-023-05238-0 . 저자들은 상세 배치가 없는 기존 연구의 해는 검증할 수 없고 일부 공개된 해에는 불일치가 있었다고 보고했다. Tarantilis 등 인스턴스 #34의 검토에서는 실행 가능한 해를 찾지 못했다고 명시한다. 따라서 비용과 차량 수만 제출받는 것이 아니라 좌표, 방향, 방문 순서와 검증 조건까지 보존해야 한다. #34가 모든 조건에서 수학적으로 불가능하다는 증명으로는 해석하지 않는다.

## 5. 공개 데이터와 솔버·검증기 접근성

### 5.1 Q4RealBPP: 제약별 합성 3D 적재 벤치마크

Eneko Osaba, Esther Villar-Rodriguez, Sebastián V. Romero(2023), Data in Brief 49, 109309. DOI: https://doi.org/10.1016/j.dib.2023.109309 ; PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC10300079/ ; PubMed: https://pubmed.ncbi.nlm.nih.gov/37388322/ ; 저자 원고: https://arxiv.org/pdf/2304.14712 .

데이터 논문은 12개의 합성 인스턴스를 설명하며 초록의 물품 개수 범위는 38–53개다. 공개 원고 표 1과 표 2는 일부 개수가 서로 다르게 표기된다(예: 5·6번의 53 대 54, 10번의 51 대 47). 그러므로 버전 고정 후 원시 레코드를 직접 세는 것이 필요하다. 본 조사에서 v3 원시 데이터의 실제 개수 대조 결과: not found. 원고는 물리 단위를 특정하지 않았으므로 원본 숫자를 mm 또는 kg라고 임의 해석하지 않는다. 위 출처의 표 1–2 및 상대 배치 설명을 확인했다.

| 인스턴스 ID | 검증할 특징(원고 설명 기준) | 프로젝트 사용법 |
|---|---|---|
| 1, 3, 5, 7 | 기본 기하 적재 | 비겹침·경계·허용 방향의 기본 시험 |
| 2 | 중량 제한 | 질량 합계와 bin 용량 |
| 4 | 무거운 물품의 상대적 하부 배치 | 우선순위 규칙, 실제 지지 강도로 해석하지 않음 |
| 6 | 상호 비호환 | 같은 bin에 적재할 수 없는 조합 |
| 8 | 호환·비호환 조합 | 묶음과 분리 |
| 9, 10 | 중심 위치 목표 | 무게중심 계산; 목표점이 축하중 판정은 아님 |
| 11, 12 | 여러 조건 결합 | 복합 제약 회귀시험; 자동차 안전 보증은 아님 |

출처: https://arxiv.org/pdf/2304.14712 (표 1–2), https://doi.org/10.1016/j.dib.2023.109309 . 원고의 상대 위치 제약은 질량 비율 등으로 하부/상부 선호를 설정할 수 있으나, 실제 재료의 압축강도·모서리 접촉·중력 모멘트·하역 경로 전체를 보장하지 않는다.

저장소: https://data.mendeley.com/datasets/y258s6d939/1 ; https://data.mendeley.com/datasets/y258s6d939/2 ; https://data.mendeley.com/datasets/y258s6d939/3 ; 버전 비교 https://data.mendeley.com/datasets/compare/y258s6d939 . v3는 2024-04-29 공개, DOI https://doi.org/10.17632/y258s6d939.3 , 비교 페이지의 라이선스는 GPLv3. 직접 v3 주소는 반복 접근에서 타임아웃이 발생했으나 공식 버전 비교 페이지로 v3 메타데이터를 확인했다. 원시 파일별 구성 및 해시, 라이선스의 개별 파일 예외: not found(실제 파일 다운로드 전 추가 확인 필요).

별도 솔버 논문: Sebastián V. Romero, Eneko Osaba, Esther Villar-Rodriguez, Izaskun Oregi, Yue Ban(2023), Scientific Reports 13, 11777, https://doi.org/10.1038/s41598-023-39013-9 . Q4RealBPP는 12개 사례에 대해 D-Wave의 양자·고전 혼합 CQM 접근을 보고했다. 저자 보고 실행시간은 30초, 최대 QPU 접근시간 0.032초/실행이며, 별도 5·10·30·60초 설정을 각 인스턴스에서 10회 반복했다. 데이터·DataGen·결과는 공개이지만 저자 솔버 원문에는 교신저자에게 합리적 요청 시 코드를 받을 수 있다고 명시되어 있으며, 혼합 솔버의 내부는 독점 구현이다. 완전한 Q4RealBPP 원본 실행 코드의 공개 저장소: not found. 고전 알고리즘에 대한 우월성 및 랙 하역·압력·동적 안전 검증 결과: not found. 저자 스스로 고전 알고리즘과의 직접 비교를 향후 과제로 제시했다.

### 5.2 BED-BPP: 실제형 로봇 팔레트 적재 데이터

Florian Kagerer, Maximilian Beinhofer, Stefan Stricker, Andreas Nüchter(2023), The International Journal of Robotics Research 42(11), 1007–1014. https://doi.org/10.1177/02783649231193048 . 저자 데이터 사이트 https://floriankagerer.github.io/dataset/ ; 저자 코드 https://github.com/floriankagerer/bed-bpp-env/ ; 평가 사이트 https://floriankagerer.github.io/leaderboard/ .

| 특성 | 원자료의 보고값 |
|---|---:|
| 주문 수 | 10,003 |
| 서로 다른 article 수 | 2,621 |
| 서로 다른 치수 조합 | 974 |
| 주문별 물품 수(평균 ± 표준편차) | 43 ± 14 |
| 주문별 서로 다른 치수 수(평균 ± 표준편차) | 22 ± 8 |
| 최장 n-gram 길이(평균 ± 표준편차) | 8 ± 3 |
| JSON 크기(저자 사이트 표기) | 약 78.3 MB |

출처: https://floriankagerer.github.io/dataset/ . 스키마는 item_sequence 및 properties를 포함하며 개별 물품의 article, id, product_group, length/mm, width/mm, height/mm, weight/kg, sequence와 주문의 목적 팔레트 등을 기록한다. 오프라인/온라인 및 제한 미리보기 과제를 구분하여 정보 가용성 시험에 사용한다. 원시 데이터에 자동차 랙 포스트별 강도·허용 접촉·다중 정차 목적지·트레일러 축하중이 있다는 증거: not found.

저자 평가기는 Blender 기반 안정성 및 높이 제한 평가를 제공한다. 리더보드의 설명은 10초간 높이 방향 이동이 0.01 m 미만인 조건을 안정성 기준으로 소개하며, 2 m 높이 안에 완전히 포함된 물품을 점수에 반영한다. 실패한 스택의 해당 주문 기여는 0이다. 계산 개념을 전체 데이터 분모에 맞춰 재정의하면

$$
S_{\rm BED}=\frac{\sum_o s_o n_{o,\le2{\rm m}}}{\sum_o N_o},
$$

여기서 o는 주문, \(s_o\in\{0,1\}\)는 해당 적재의 안정성 합격 여부, \(N_o\)는 원래 주문의 물품 개수, \(n_{o,\le2{\rm m}}\)는 높이 조건을 만족해 적재한 물품 수다. 데이터 전체 분모와 주문별 안정성 조건의 근거: https://doi.org/10.1177/02783649231193048 ; https://floriankagerer.github.io/leaderboard/ . 저자 평가 스코어는 용적 이용률이나 실차 하역 합격률이 아니며, 정확한 실행 재현에서는 저자 코드의 구현을 고정해야 한다.

| 저자 리더보드 표시 알고리즘 | 과제 | 점수(0–1) | 제출일 |
|---|---|---:|---|
| sisyphus | Offline 3DBP | 0.724553 | 2022-12-05 |
| Online-3D-BPP-PCT | O3DBP | 0.197204 | 2022-11-25 |
| heuristic O3DBP-3-2 | O3DBP-3-2 | 0.020356 | 2023-02-19 |
| xflp | Offline 3DBP | 0.010930 | 2022-12-04 |

출처: https://floriankagerer.github.io/leaderboard/ . 같은 리더보드는 주문 00100408에서 xflp의 안정성 검사 실패를 예시한다. 다른 과제·정보 조건 점수를 한 줄로 서열화하여 일반적 성능으로 해석하지 않는다. 각 점수로부터 전체 주문의 실패율을 역산할 수도 없다(높이 초과, 미적재 등도 반영). 자동차 랙의 해당 알고리즘별 동일 조건 안정성 실패율: not found.

### 5.3 공개 코드의 역할과 사용 권고

| 자료 | 실제 공개 범위 | TAKT 권고 | URL |
|---|---|---|---|
| Q4RealBPP-DataGen | 저자 합성 데이터 및 생성기, 결과 자료 | 기하·중량·호환성의 테스트 입력 | https://data.mendeley.com/datasets/compare/y258s6d939 |
| Q4RealBPP solver | 논문상 저자 요청 시 제공; D-Wave 혼합 솔버 내부 비공개 | 필수 의존성으로 삼지 않음 | https://doi.org/10.1038/s41598-023-39013-9 |
| BED-BPP | 데이터, Gym 환경, 평가·시각화 스크립트, 솔버 연동 | 적재 좌표 검증, 물품 수 점수, 안정성 실험 | https://github.com/floriankagerer/bed-bpp-env/ |
| sisyphus | BED-BPP 환경의 연동 목록에 있음 | 후보 배치 생성기 | https://github.com/alexfrom0815/sisyphus |
| heuristic_O3DBP-3-2 | 저자 환경에 연동 목록 | 미리보기·순차 상차 시험 | https://github.com/floriankagerer/heuristic_O3DBP-3-2 |
| xflp | 저자 환경에 연동 목록 | 비교용 후보 생성기 | https://github.com/hschneid/xflp |
| SolutionValidator | Krebs & Ehmke의 Java/C++ 검증기 | 3L-CVRP/VRPTW 외부 교차 검증 | https://github.com/CorinnaKrebs/SolutionValidator |
| Visualizer | 저자 시각화 코드 | 위반 재현·배치 좌표 검토 | https://github.com/CorinnaKrebs/Visualizer |
| Instances | 문헌 인스턴스 | 차량 경로+적재 제약 검증 | https://github.com/CorinnaKrebs/Instances |
| Results / BestKnownResults | 상세 결과 및 기준 해 | 독립 판정 및 해 비교 | https://github.com/CorinnaKrebs/Results ; https://github.com/CorinnaKrebs/BestKnownResults |

코드 공개·연동 확인 근거: https://link.springer.com/article/10.1007/s10479-023-05238-0 ; https://github.com/floriankagerer/bed-bpp-env/ . 각 솔버의 최신 커밋, 개별 라이선스, 실제 실행 의존성 설치와 결과 재현은 이번에 확인하지 않았다. 개별 라이선스가 확인되기 전에는 소스 복사·배포하지 않는다. 공개 검증기 자체도 프로젝트의 임의 다중 픽업, 랙 포스트, 견인차 교환, 동적 고정을 모두 지원한다고 가정하지 않는다.

### 5.4 택배·식료품에서 자동차 랙으로 이전 가능한 범위

| 이전 가능 | 그대로 이전하면 안 되는 것 |
|---|---|
| AABB 공간 충돌, 경계와 배치 좌표 규약 | 외형 밑면을 랙 전체 지지면으로 가정 |
| 온라인/오프라인 정보 차이 | 식료품 물품 도착 분포를 자동차 JIT/JIS 분포로 취급 |
| 부피·개수·질량 이용률 지표 | BED-BPP 안정성 점수 또는 BR 적재율을 공장 적재율 목표로 설정 |
| 독립 검증기 및 시각화 구조 | 무거운 박스 아래 배치 규칙을 랙 적층 인증으로 대체 |
| 문헌의 LIFO/접근성 테스트 | 실제 하역 장비의 포크·인양·회전·고정 해제 공간 생략 |
| 3L-VRPTW 정차·시간창 모델 | 공장별 도크 운영·빈 랙 회수 규칙을 전부 동일시 |

근거는 데이터의 목적과 필드 차이: https://floriankagerer.github.io/dataset/ ; https://doi.org/10.1016/j.dib.2023.109309 ; https://link.springer.com/article/10.1007/s00291-021-00645-w ; BMW 포장 데이터 요구: https://b2b.bmw.com/documents/14402/%207501963/180331_IPC%2B2018_EN_clean_v2.pdf/150a812c-228b-7ffc-323e-f576133c39ae .

## 6. 정차별 상태 전이와 시간 제약

### 6.1 상태의 소유권

다음은 프로젝트용 구현 설계이며 실제 현재 코드가 이 스키마를 구현한다고 주장하지 않는다.

- CargoUnit은 고유 화물·포장 단위다. 재고 수량에서 출고할 때 물리 HU를 생성하거나 실제 ID를 연결한다. 회수용 빈 랙은 내용물 0일 때도 외형과 자중을 갖는 독립 HU다.
- Trailer는 실제 적재 공간 및 HU 배치·고정 상태의 소유자다.
- Tractor는 견인과 축하중·결합 호환 조건을 가진다. 트레일러가 교체되지 않는 견인차 교환 시 화물 좌표는 그대로 유지한다.
- Stop은 실제 배송·회수 이벤트, 취급 장비 및 시간창의 소유자다.
- TripPlan은 방문 순서, 배치와 취급 동작, 시각, 견인차-트레일러 결합의 증명서를 갖는다.

모델 원리 근거: https://link.springer.com/article/10.1007/s10479-023-05238-0 ; https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.24352/UB.OVGU-2018-559 .

### 6.2 화물 집합·순서·시간창

\(I_k^-\), \(I_k^+\)는 k번째 정차의 도착 직전과 작업 종료 후 적재 HU 집합. \(D_k\)는 배송·하차 집합, \(P_k\)는 신규 상차·회수 집합. 기본적으로 하차 후 상차한다.

$$
D_k\subseteq I_k^-,\quad P_k\cap(I_k^-\setminus D_k)=\varnothing,
\qquad I_k^+=(I_k^-\setminus D_k)\cup P_k.
$$

모든 HU는 지정 수거 정차 \(p_i\) 이후에 배송 정차 \(d_i\)에서 하차한다. 서로 다른 정차라면 \(p_i<d_i\). 미수거·중복 배송·중복 적재를 금지한다.

시간창과 정차 순서의 정의(본 프로젝트 적용식): 도착 시각 \(a_k\), 서비스 시작 \(b_k\), 출발 \(e_k\), 방문 가능 시간창 \([E_k,L_k]\), 작업시간 \(\tau_k\), 이동시간 \(t_{k,k+1}\), 단위 tick 또는 s.

$$
b_k=\max(a_k,E_k),\quad
E_k\le b_k\le L_k,\quad e_k=b_k+\tau_k,\quad
a_{k+1}\ge e_k+t_{k,k+1}.
$$

여기서는 Lk를 서비스 시작의 최후 시각으로 정의한다. 실제 도크 계약이 작업 완료 시간 제한이면 \(e_k\le L_k\)를 별도로 적용한다. \(\tau_k\)에는 고정 해제, 하차, 상차, 승인된 재배치, 재고정 등 모델이 선언한 이벤트를 포함한다. 각 상차 화물의 release time \(\rho_i\le\) 실제 상차 시간이고, 배송 마감이 하드인지 비용 평가용 소프트인지 구분한다. 시간창 정의 문헌: https://link.springer.com/article/10.1007/s10479-023-05238-0 ; 픽업·배송 동시 문제: Koch, Bortfeldt, Wäscher(2018), OR Spectrum 40, 1029–1075, https://doi.org/10.1007/s00291-018-0506-6 .

### 6.3 알고리즘

~~~text
validateTrip(plan, initialState):
    validate required inputs and declared constraint profile
    verify loading operations from actual initial state
    validate state, coupling, support, force, axle limits and securement
    for stop in planned route:
        verify arrival time and equipment; create transactional work state
        for operation in ordered handling actions:
            check target is present/available and allowed at this stop
            verify door/tool swept path and dependency preconditions
            apply removal/insertion/reposition to work state
            check collision, support graph, load bearing and moment balance
            check relevant vehicle/handling limits for this intermediate state
            if any hard check fails: return FAIL with witness; rollback
        verify exact deliveries and pickups; check time and resecuring
        verify axle/road limits for next travel segment
        if required evidence absent: return UNKNOWN; no dispatch approval
        commit work state and record before/after hashes
    verify complete service, no missing or duplicated HU
    return PASS with ordered operations, certificate and constraint version
~~~

모든 정차에서 미래 남은 하역을 검증하려면 현재 배치에 대해 전체 남은 정차의 동작을 사전 시뮬레이션한다. 배차 경로·정차 순서·픽업 화물·문·장비·차량이 변경되면 기존 계획의 suffix 인증을 무효화한다. 현재 정차에서 공간이 충분하다는 사실만으로 다음 정차 출고를 승인하지 않는다. 신규 주문이 발생할 때 미래 계획은 당시 알려진 정보만 사용한다.

일시적으로 장비가 화물을 지지하는 상태와 차량 주행 상태를 구분한다. 도크에서 장비가 지지하는 화물은 허용된 장비 반력 및 경로를 포함한 모델로 검사해야 하며, 동작 중 일시적인 부양을 무조건 오류라고 볼 수는 없다. 기본 강체 직선 모델에는 이 동작을 추가 구현할 때만 허용한다.

외부 참조 근거: 정차 단계 검증 도구 https://link.springer.com/article/10.1007/s10479-023-05238-0 ; 개별 적재 단계 축하중 검사 https://doi.org/10.24352/UB.OVGU-2020-140 ; 회수품과 배송품 혼합 처리 https://doi.org/10.24352/UB.OVGU-2018-559 .

## 7. 합성 회귀시험: 동일 중량·부피, 다른 배치

다음 사례는 본 보고서에서 구성한 해석적 단위시험이다. 각 수치 및 예상 결과는 아래 명시한 합성 입력에서 유도되며 외부 차량/랙의 실측값이 아니다. 원리 출처: https://doi.org/10.1016/j.cor.2020.105186 ; https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://doi.org/10.1111/j.1475-3995.2009.00714.x ; https://doi.org/10.24352/UB.OVGU-2018-559 .

공통 가정: 좌표와 치수 m, 질량 kg, 좌표는 최소 모서리 (x,y,z), 후문 x=0, 고정 방향, 이상적 직선 반출, 시험상 여유 0(경계 접촉 허용), 바닥 완전 지지, 안전 고정과 장비 한도는 이 시험의 다른 제약을 방해하지 않는 승인 조건으로 모의한다. 실차는 양의 장비 여유와 실제 고정 계획을 반드시 따로 검증한다. 양/음성 쌍의 주문, 질량, 치수, 차량, 정차 순서는 동일하며 지정 좌표 또는 같은 픽업 이후 배치만 바꾼다. 별도 명시 없으면 회전과 다른 고객 화물 임시 반출 금지. 합성 강도값은 허용 상부하중의 kg 상당량을 뜻한다.

### T01: 한 줄 후문 하역 차단

트레일러 L=4, W=1, H=1, payload=1,000. A는 S1 배송, B는 S2 배송. 둘 다 1×1×1, 각각 100 kg. 출발 질량 200 kg, 부피 2 m³, \(U_V=50\%\).

| 배치 | A 좌표 | B 좌표 | 출발 기하 | S1 A 하차 | 판정 |
|---|---|---|---|---|---|
| T01+ | (0,0,0) | (1,0,0) | PASS | PASS | PASS |
| T01− | (1,0,0) | (0,0,0) | PASS | B가 차단 | FAIL UNLOAD_BLOCKED |

T01+에서 A의 반출 영역은 x∈[0,1], B와 내부 부피가 만나지 않는다. T01−에서 A의 반출 영역 x∈[0,2]는 B 내부를 포함한다. B를 미리 내릴 수 없고 통로도 없으므로 지정 배치에서는 S1 하역이 불가능하다. 두 경우 부피·중량만 사용하는 알고리즘은 동일 판정을 내리므로 결함이다. T01− 입력 전체가 불가능하다는 말이 아니라 T01− 배치 증명서가 불가능하다는 말이다.

### T02: 전체 지지 면적을 만족해도 압축 하중 초과

트레일러 2×1×2, payload=1,000. 세 HU는 모두 1×1×1. C는 50 kg, S1 배송, 적층 없음. A는 100 kg, S2 배송, 상부하중 한도 50 kg 상당(490.5 N). B는 200 kg, S2 배송, 상부하중 한도 150 kg 상당(1,471.5 N). 출발 질량 350 kg, 부피 3 m³, 이용률 75%.

| 배치 | C | A | B | 지지비 | 상부하중 검사 | 판정 |
|---|---|---|---|---|---|---|
| T02+ | (0,0,0) | (1,0,1) | (1,0,0) | 모두 1 | B에 981 N ≤ 1471.5 | PASS |
| T02− | (0,0,0) | (1,0,0) | (1,0,1) | 모두 1 | A에 1962 N > 490.5 | FAIL STACK_LOAD |

S1에서는 C만 내리고, S2에서는 가장 위의 HU부터 내리면 지정 접근성 모델 아래 통과한다. T02−는 접근성 때문에 거부하는 것이 아니라 출발 압축 하중 때문에 거부해야 한다. 순서를 바꿔도 압축 초과인 상태로 출발하면 FAIL이다.

### T03: 한 지지체를 먼저 배송하는 교량 적층

트레일러 2×1×2. A와 B는 바닥의 1×1×1 큐브(각 100 kg); A는 S1, B는 S2. C는 1×1×1, 100 kg, S2 배송. A=(0,0,0), B=(1,0,0), 모두 충분한 승인 강도가 있다고 가정한다. C의 최소 지지비 \(\alpha_C=0.8\)(시험값). 총 300 kg, 3 m³, 75%.

| 배치 | C 좌표 | 출발 C 지지비 | A 제거 후 C 지지비 | 예상 결과 |
|---|---|---:|---:|---|
| T03+ | (1,0,1) | 1.0 | 1.0 | PASS |
| T03− | (0.5,0,1) | 1.0 | 0.5 | FAIL SUPPORT_DEPENDENCY |

T03−의 C는 A와 B에서 각각 0.5 m² 지지받는다. A를 반출하면 C의 지지가 50%로 떨어진다. 따라서 A의 반출 동작 자체가 금지되며, 만약 상태 전이가 강제로 일어났다면 다음 상태의 검사에서도 FAIL이어야 한다. 이 시험은 최초 적재만 검증하는 시스템을 식별한다.

### T04: 회수품 상차로 미래 배송 차단

트레일러 3×2×1, payload=1,000. HU A,B,P는 모두 1×1×1, 100 kg. 최초 A=(0,0,0), B=(1,0,0). A는 S1 배송, B는 S2 배송, P는 S1에서 수거하고 S3에서 하차. P는 예를 들어 빈 랙 회수 HU로 가정한다. S1 출발 시 총 200 kg, 2 m³, \(U_V=33.333\ldots\%\)로 양쪽 동일.

| 배치 | S1 하역 후 P의 위치 | P의 삽입 자체 | S2 B 반출 | 예상 판정 |
|---|---|---|---|---|
| T04+ | (0,1,0) | PASS | 별도 y 구획으로 PASS | PASS |
| T04− | (0,0,0) | PASS | P가 차단 | FAIL FUTURE_UNLOAD_BLOCKED |

S1에서 P의 위치를 확정하기 전에 잔여 정차를 검증한다. T04−는 S1 현재 상태의 기하와 지지·총량은 모두 정상이나 S2가 실패한다. 별도 좌측 구획으로 반출할 수 있는 정책이나 다른 문을 허용할 때는 테스트 계약 자체를 변경한다.

### T05: 누적 하중 전파

트레일러 2×1×3. S2 배송의 세 큐브 A/B/C(모두 1×1×1, 각 100 kg)는 x=1 위치에 3단 적층. S1 배송 D는 (0,0,0), 100 kg. 모든 부피 4 m³, 이용률 66.667%, 질량 400 kg. A의 상부하중 한도 150 kg 상당, B는 250 kg 상당, C는 250 kg 상당. 모든 접촉 면적 1 m², 바닥·장비 한도 충분.

| 배치 | 하단→상단 | A에 작용하는 누적 상부하중 | 판정 |
|---|---|---:|---|
| T05+ | B, A, C | 100 kg 상당 | PASS |
| T05− | A, B, C | 200 kg 상당 | FAIL STACK_PROPAGATED_LOAD |

직접 위에 있는 B의 질량 100 kg만 검사하면 T05−를 통과시킬 수 있으나 실제 단순 정적 전달에서는 C의 무게도 누적된다.

### T06: 지지 면적만으로는 안정성을 보장하지 못함

트레일러 3×2×2. S2 배송 상자 A의 외형 1×1×1, 100 kg, 균일 중심. 아래 지지용 B 1×1×1, 100 kg, S2 배송, 충분한 강도. S1 배송 D 1×1×1, 100 kg, (0,1,0). B=(1,0,0). 시험용 \(\alpha_A=0.4\).

| 배치 | A | A의 지지 면적비 | A의 x 중심 | x 방향 지지 범위 | 판정 |
|---|---|---:|---:|---|---|
| T06+ | (1,0,1) | 1.0 | 1.5 | [1,2] | PASS |
| T06− | (1.6,0,1) | 0.4 | 2.1 | [1.6,2.0] | FAIL MOMENT_BALANCE |

T06−는 면적 조건을 경계값에서 통과해도 중력 합력의 작용점이 지지면 밖이다. 정역학 검증기의 압축력 조건으로 거부한다. 수치 구현에서는 소수점 비교 오차를 별도 설정한다.

### T07: 정차 후 질량이 줄었어도 특정 축 반력 증가

이 사례는 직선 하역 사례와 분리된 차량 정역학 서브모델 시험이며, 아래 값은 실제 차량 제원이 아니다. 트레일러 D=4 m, 자중 2,000 kg, 자중 중심 \(\xi_T=2\) m. F는 1,000 kg이고 킹핀보다 앞의 \(\xi_F=-1\) m에 위치, S1 하차. R은 1,000 kg이고 \(\xi_R=3\) m에 위치, S2 하차. 예시 축군 허용 질량 상당 1,600 kg. 해당 하차가 다른 모든 제약을 만족한다고 모의한다.

| 상태 | 화물 질량 kg | 트레일러+화물 질량 kg | 트레일러 축군 A_T/g kg | 킹핀 K/g kg | 축군 결과 |
|---|---:|---:|---:|---:|---|
| S1 도착 | 2,000 | 4,000 | 1,500 | 2,500 | PASS |
| F 하차 후 | 1,000 | 3,000 | 1,750 | 1,250 | FAIL AXLE_LOAD |

출발 축군: \((2000\times2+1000\times(-1)+1000\times3)/4=1500\). F 제거 후: \((2000\times2+1000\times3)/4=1750\). 정차 이후 총질량 감소와 축군 반력 증가가 동시에 일어난다. 트레일러 교환이나 견인차 교환 시 §3.6도 다시 계산한다. 원리 근거: https://doi.org/10.1016/j.ejtl.2021.100043 .

### T08: 공간이 맞지만 도크 또는 시간 계약이 맞지 않음

합성 확장 시험: T01+의 실제 배치와 질량은 유지한다. S1 작업 시작 가능 구간 [10,20] tick, 예상 도착 18 tick, 작업 3 tick. 서비스 시작 제한 모델이면 18≤20이므로 시간창 통과, 작업 완료 제한이라면 21>20이므로 실패한다. 같은 입력이라도 시간창의 의미가 다르므로 프로파일 명세를 고정한다. 또 다른 변형에서 A의 외형과 트레일러 내측은 그대로 두고 문 유효 폭만 A 폭보다 작게 설정하면 하역 불가로 판정해야 한다. 외형이 들어가는 배치와 실물 동작 가능성은 별개다. 시간창 문헌 근거: https://link.springer.com/article/10.1007/s10479-023-05238-0 .

### 7.1 시험의 요약 판정지

| ID | 고정 입력 비교 | 검출 대상 | 실패가 확인되어야 하는 단계 |
|---|---|---|---|
| T01± | 동일 200 kg / 2 m³ | 다른 정차 차단 | 최초 계획, S1 |
| T02± | 동일 350 kg / 3 m³ | 상부 압축 하중 | 출발 |
| T03± | 동일 300 kg / 3 m³ | 지지체의 조기 하차 | 최초 계획 및 S1 중간 상태 |
| T04± | 동일 200 kg / 2 m³ (S1 이후) | 회수품에 의한 차단 | S1 계획 갱신 및 S2 |
| T05± | 동일 400 kg / 4 m³ | 누적 힘 전달 | 출발 |
| T06± | 동일 300 kg / 3 m³ | 모멘트 평형 | 출발 |
| T07 | 정차 이후 화물 감소 | 축 반력 증가 | S1 이후 출발 전 |
| T08 | 동일 화물·배치 | 시간창 의미 및 문 치수 | 해당 정차, 출발 전 |

아래와 같은 로그 구조를 권고한다. 이는 기대 데이터 형식이지 실행 결과가 아니다.

~~~json
{
  "case": "T04-minus",
  "expected": "FAIL",
  "reason": "FUTURE_UNLOAD_BLOCKED",
  "evaluatedAt": "S1-after-pickup",
  "failureStop": "S2",
  "targetUnit": "B",
  "blockingUnit": "P",
  "profile": "rear-straight-no-rehandling",
  "massKg": 200,
  "externalVolumeM3": 2,
  "sweptRegion": [[0,0,0],[2,1,1]]
}
~~~

## 8. 알고리즘 비교·실험 설계

### 8.1 분리된 비교 팔

| 팔 | 배치 생성 방식 | 판정기 | 역할 |
|---|---|---|---|
| A0 | 질량·부피만 | 총량 검사 | 결함 검출용 음성 대조군; 실제 출고 승인 금지 |
| A1 | 직교 3D, 예: deepest-bottom-left-fill | 3D만 | 지지·하역 누락 비교용 |
| A2 | 3D + 순서 + 최소 지지면 + 스택 한도 | 독립 정적 검증 | 최소 출고 후보 |
| A3 | A2 + 전체 힘 전달·모멘트 + 매 정차 재검증 | 독립 정적·정차 검증 | 추천 정적 모델 |
| A4 | A3 + 장비 동작·차량 축하중·승인 고정 프로파일 | 선언된 모든 조건의 독립 검증 | 확장된 운송 승인 후보 |

문헌의 계산적 출발점: Gendreau 등(2006)의 경로/적재 분리 https://doi.org/10.1287/trsc.1050.0145 ; Krebs 등(2021)의 DBLF 및 ALNS https://link.springer.com/article/10.1007/s00291-021-00645-w ; Nascimento 등(2021)의 ILP/CP 결합 https://doi.org/10.1016/j.cor.2020.105186 .

AABB 정수 좌표, 접촉 그래프, 그래프 하역 선행관계는 작은 정적 적재판에서 독립적으로 검증하기 쉽다. 프로젝트 제안은 먼저 후면 단일문, 직선 동작, 정해진 표준 랙 방향, 제조사 적층 승인표로 작은 결정론적 해를 만들고, 이후 다문과 재배치를 단계적으로 추가하는 것이다. CP-SAT, MILP, 탐색·휴리스틱 중 어떤 방식을 써도 제출된 해에는 동일 검증기를 적용한다. 휴리스틱이 제한 시간에 해를 찾지 못하면 UNKNOWN/NO_WITNESS이지 곧바로 INFEASIBLE이 아니다. 작은 사례의 모든 후보 배치를 완전 탐색하거나 정확 솔버가 증명한 경우에만 불가능 판정을 확정한다.

### 8.2 필수 회귀검증 지표 및 게이트

\(N_-\)는 정답이 FAIL인 합성·검증 사례 수, \(N_+\)는 PASS 사례 수, \(N_{\rm attempts}\)는 평가한 계획 수, \(N_{\rm accepted}\)는 알고리즘이 실행 가능으로 선언한 계획 수다.

$$
\mathrm{FAR}=\frac{\#(\text{oracle FAIL, algorithm PASS})}{N_-},\qquad
\mathrm{FRR}=\frac{\#(\text{oracle PASS, algorithm FAIL})}{N_+}.
$$

$$
\mathrm{UnsafeAccept}=\frac{\#(\text{accepted with any hard violation})}{N_{\rm accepted}},
\quad
\mathrm{UnknownRate}=\frac{\#(\text{algorithm UNKNOWN})}{N_{\rm attempts}}.
$$

분모가 0이면 해당 비율은 0이 아닌 N/A. 계획 단위와 정차 단위의 위반 수를 따로 기록한다. 시간창의 분모도 방문 정차인지 계획인지 표시한다.

$$
U_M=100\,M/M_{\rm payload},\qquad
\mathrm{Rehandling}=\sum_k n_k^{\rm extra},
$$

\(U_M\)은 해당 상태에서 유효 적재량 대비 질량(%), \(n_k^{\rm extra}\)는 k정차에서 정규 인도·회수 외 추가 HU 취급 동작 수. 작업 지연은 tick 또는 초로 별도 기록한다.

**판정 계약(제안):** T01−부터 T06− 및 T07·T08의 위반 변형을 하나라도 PASS하면 구현을 기각한다. 완전한 양성 사례는 모두 PASS해야 하며 UNKNOWN은 안전상 FAIL과 구별하지만 출시 합격으로 처리하지 않는다. 배차 계획은 다른 정차의 화물을 이동시켜야만 하역할 수 있는데 그 동작이 계획에 없다면 무조건 거부한다. FAR 및 UnsafeAccept는 합격 시험 집합에서 0이어야 한다. 유한 테스트에서 0건이 나왔다고 일반적 위험이 0이라는 뜻은 아니다.

작은 시험을 통과한 후에만 Q4RealBPP, BED-BPP, 3L-CVRPTW 및 자체 자동차 랙 시험에서 적재율·정시율·차량 수·비용·계산 시간을 비교한다. 제약 위반을 비용으로 상쇄하지 않는다. 같은 주문, 시드, 차량과 정보 시점으로 비교하고, 소프트 비용의 비교는 안전 게이트 통과 정책에 한정한다. 논문 근거: 독립 검증 및 전체 해 공개 https://link.springer.com/article/10.1007/s10479-023-05238-0 .

### 8.3 재현 및 증분 검증

제안하는 테스트 추가 절차:

1. 각 데이터의 버전·해시, 원본 단위 및 어댑터 변환, 적용된 제약 ID, 솔버 버전·시드·제한 시간을 기록한다.
2. 공개 인스턴스의 실제 좌표/물품 개수와 출처의 문서 표기를 교차 확인한다. 원문 값이 불일치하는 경우 원시 파일을 우선하되 정정 근거를 남긴다.
3. 양·음성 쌍을 각각 원본, 번역 좌표, HU 입력 순서 셔플, 전체 방향 변환(문도 함께 변환하는 경우)으로 반복한다.
4. 스택의 중간 지지체 삭제, 회수품 추가, door profile 변경, 트레일러 및 견인차 교체, 정차 순서 변경의 변이 시험을 추가한다.
5. 최적화기 자체의 성공 플래그가 아닌 별도 검증기가 좌표·실행 순서·하중 증거를 확인한다. 잘못된 배치가 목적값을 개선해도 버린다.
6. 정차 뒤 상태 해시, 적재 HU 목록, 배치 좌표, 접촉 하중, 위반 이유, 시각을 저장한다. 동일 이전 상태와 동일 동작으로 같은 결과가 재생되는지 확인한다.

실행 코드 시험 결과, 해당 저장소의 실제 배차 코드 통합, 공개 데이터 전체 재현: not found/미수행. 이 보고서는 검증 계약과 시험 입력 설계이며 구현 완료 판정이 아니다.

## 9. 구현 우선순위 및 확인되지 않은 범위

### 9.1 제안 단계

| 단계 | 산출물 | 완료 판정 |
|---|---|---|
| P0 | HU/Trailer/Tractor/Stop 식별 및 단위 규약 | 총량 동일 쌍의 배치를 따로 저장 가능 |
| P1 | AABB 경계·회전·비겹침 및 후면 직선 이동 검증 | T01±, T08 문 변형을 구분 |
| P2 | 지지 그래프, 누적 하중, 정적 평형 및 승인된 적층 조합 | T02±, T03±, T05±, T06± 구분 |
| P3 | 배송·픽업 원자적 이벤트, 잔여 정차 재검증, 시간창 | T04±, T08 시간 변형 구분 |
| P4 | 트레일러/견인차 하중 분해 및 정차 후 축 검사 | T07 및 차량 교환 시험 통과 |
| P5 | 실제 문/장비 경로·고정 규격, 외부 교차 검증, 현장 자료 | 승인 프로파일 적용과 실물 검증 증거 확보 |
| P6 | 비용·적재율·정시율 성능 실험 | 모든 하드 제약 합격 후 동일 시드 비교 |

이 단계 순서는 본 보고서가 제안한 우선순위다. 기존 TAKT 내부 구현을 직접 확인한 결과가 아니다.

### 9.2 연구 빈칸과 조사 한계

| 미확인 항목 | 상태 | 필요한 추가 근거 |
|---|---|---|
| 실제 자동차 랙 모델별 압축·포스트·체결 허용 하중 | not found | 제조사 승인 도면과 동일 조건 시험 |
| 랙 변형·피로·마찰의 확률 분포 | not found | 반복 물류 사이클 시험 |
| 자동차 다중 정차 실차의 좌표+상차/하차 영상+축하중 로그 전체 | not found | 공장 협력 또는 공개 재현 세트 |
| 특정 OEM 표준 랙에 대한 적재율/하역 실패율의 공개 비교 | not found | 동일 운송 조건 paired dataset |
| Q4RealBPP 공개 원본 솔버 전체 | not found | 교신저자 확인 또는 정확한 공개 코드 URL |
| Q4RealBPP v3 개별 파일의 치수·개수·해시 | not found | 다운로드 및 원시 파일 비교; 직접 페이지 타임아웃 |
| BED-BPP 전체 실행 재현 및 코드별 라이선스 점검 | 미수행 | 데이터·버전 고정과 독립 검증 실행 |
| 논문별 고정·충격·진동의 통합 랙 인증 | not found | 실제 차량/랙 승인 조건과 안전 시험 |
| 단일 지지 면적비·질량 비율의 보편적 안전 기준 | not found | 품목 및 방향별 검증 |
| 이번 합성 시험의 실제 엔진 실행 결과 | 미수행 | 구현 후 테스트 로그와 실패 증거 보존 |

지정 PMC 주소의 직접 열기에서 브라우저 확인 화면이 나타났으므로 PubMed, 출판사 검색 결과 및 저자 arXiv 원고를 교차 확인했다. v3의 직접 주소는 타임아웃이었으므로 공식 버전 비교 페이지로 메타데이터를 대조했다. DTU 기술보고서의 표는 공개 PDF 텍스트에서 확인했지만 페이지 이미지 요청이 실패했다. BED-BPP 출판사 페이지의 상세 접근 제한은 저자 대학의 공개 원고 텍스트와 저자 사이트·리더보드로 보완했으며 해당 PDF 페이지 이미지 요청도 실패했다. Nascimento 등의 출판사 직접 열기 제한은 검색에 노출된 원문 본문과 표를 이용했다. 자동차 지침은 공식 사이트에 공개된 문서의 검색 노출 조항을 확인했지만 전체 매뉴얼 원문·비공개 BMW 포장 마스터는 확보하지 못했다. 위 제한 때문에 현장 계수, 정확한 v3 개별 파일, 전체 코드 실행을 검증 완료로 주장하지 않는다.

## 10. 핵심 참고문헌 및 최종 권고-근거 매핑

### 10.1 핵심 참고문헌

- Gendreau M., Iori M., Laporte G., Martello S. (2006). A Tabu Search Algorithm for a Routing and Container Loading Problem. Transportation Science 40(3), 342–350. https://doi.org/10.1287/trsc.1050.0145
- Christensen S. G., Rousøe D. M. (2007). Container loading with multi-drop constraints. DTU IMM Technical Report 2007-15. https://www2.imm.dtu.dk/pubdb/edoc/imm5342.pdf ; (2009) International Transactions in Operational Research 16(6), 727–743. https://doi.org/10.1111/j.1475-3995.2009.00714.x
- Bortfeldt A., Wäscher G. (2013). Constraints in container loading – A state-of-the-art review. European Journal of Operational Research 229(1), 1–20. https://doi.org/10.1016/j.ejor.2012.12.006
- Nascimento O. X., de Queiroz T. A., Junqueira L. (2021). Practical constraints in the container loading problem: Comprehensive formulations and exact algorithm. Computers & Operations Research 128, 105186. https://doi.org/10.1016/j.cor.2020.105186
- Krebs C., Ehmke J. F., Koch H. (2021). Advanced loading constraints for 3D vehicle routing problems. OR Spectrum 43, 835–875. https://doi.org/10.1007/s00291-021-00645-w
- Krebs C., Ehmke J. F. (2021). Axle weights in combined vehicle routing and container loading problems. EURO Journal on Transportation and Logistics 10, 100043. https://doi.org/10.1016/j.ejtl.2021.100043
- Koch H., Bortfeldt A., Wäscher G. (2018). A hybrid algorithm for the vehicle routing problem with backhauls, time windows and three-dimensional loading constraints. OR Spectrum 40, 1029–1075. https://doi.org/10.1007/s00291-018-0506-6
- Krebs C., Ehmke J. F. (2023). Solution validator and visualizer for (combined) vehicle routing and container loading problems. Annals of Operations Research 326, 561–579. https://doi.org/10.1007/s10479-023-05238-0
- Osaba E., Villar-Rodriguez E., Romero S. V. (2023). Benchmark dataset and instance generator for real-world three-dimensional bin packing problems. Data in Brief 49, 109309. https://doi.org/10.1016/j.dib.2023.109309
- Romero S. V., Osaba E., Villar-Rodriguez E., Oregi I., Ban Y. (2023). Hybrid approach for solving real-world bin packing problem instances using quantum annealers. Scientific Reports 13, 11777. https://doi.org/10.1038/s41598-023-39013-9
- Kagerer F., Beinhofer M., Stricker S., Nüchter A. (2023). BED-BPP: Benchmarking dataset for robotic bin packing problems. International Journal of Robotics Research 42(11), 1007–1014. https://doi.org/10.1177/02783649231193048
- IMO, ILO, UNECE (2014). Code of Practice for Packing of Cargo Transport Units. https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx ; https://unece.org/transport/documents/standards/ctu-code

### 10.2 최종 권고 매핑표

| 권고 ID | 실행 권고 | 근거 URL(원리·공개 자료) | 적용 한계 및 판정 |
|---|---|---|---|
| R01 | 질량·외형 부피 합계는 필요조건으로만 사용 | https://doi.org/10.1016/j.cor.2020.105186 ; https://www2.imm.dtu.dk/pubdb/edoc/imm5342.pdf | 단독 PASS 금지 |
| R02 | HU·포장·부품·정차를 분리하고 허용 방향과 승인 규격을 출고 전에 확정 | https://link.springer.com/article/10.1007/s10479-023-05238-0 ; https://b2b.bmw.com/documents/14402/%207501963/180331_IPC%2B2018_EN_clean_v2.pdf/150a812c-228b-7ffc-323e-f576133c39ae | 실제 규격 없으면 UNKNOWN |
| R03 | 6방향 분리 및 공간 경계 검사 | https://doi.org/10.1016/j.cor.2020.105186 ; https://doi.org/10.1038/s41598-023-39013-9 | T01± 기하 통과, 하역은 별도 |
| R04 | 지지 패치 합집합, 승인된 적층 조합 및 지지 면적 검증 | https://link.springer.com/article/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.cor.2010.07.017 | T03− 거부; 랙 포스트 별도 |
| R05 | 전체 스택 힘 전달·압력·모멘트 검증 | https://doi.org/10.1007/s00291-021-00645-w ; https://doi.org/10.1016/j.cor.2010.07.017 | T02−, T05−, T06− 거부 |
| R06 | 지정 문까지 쓸린 공간 및 상부 의존성 기반 반출 선행관계 | https://doi.org/10.1111/j.1475-3995.2009.00714.x ; https://doi.org/10.1287/trsc.1050.0145 | T01− 및 T03− 거부 |
| R07 | 하차 후 회수품 배치, 삽입 동작과 미래 하역을 함께 검증 | https://doi.org/10.24352/UB.OVGU-2018-559 ; https://doi.org/10.1007/s00291-018-0506-6 | T04− 거부 |
| R08 | 도크 시간창·작업시간·수거/배송 선행조건 명시 | https://link.springer.com/article/10.1007/s10479-023-05238-0 | T08의 두 시간창 의미 구별 |
| R09 | 견인차, 트레일러, HU의 질량·반력 분리, 개별 상태 이후 축중량 재검사 | https://doi.org/10.1016/j.ejtl.2021.100043 ; https://doi.org/10.24352/UB.OVGU-2020-140 | T07 검출; 실차 한도는 별도 입력 |
| R10 | 동적 고정·접촉 장비·실차 안전을 정적 적층과 별도 승인 | https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx ; https://wiki.unece.org/pages/viewpage.action?navigatingVersions=true&pageId=23759896 | CTU Code는 비강제 지침; 실차 인증 대체 금지 |
| R11 | Q4RealBPP 인스턴스와 생성기로 기하·중량·호환성 시험 | https://doi.org/10.1016/j.dib.2023.109309 ; https://data.mendeley.com/datasets/compare/y258s6d939 ; https://arxiv.org/pdf/2304.14712 | 원시 v3 계수·단위 확인; 자동차 강도로 이전 금지 |
| R12 | BED-BPP의 정보 가용성, 데이터 스키마와 별도 평가기를 재사용 | https://floriankagerer.github.io/dataset/ ; https://floriankagerer.github.io/leaderboard/ ; https://github.com/floriankagerer/bed-bpp-env/ | 점수와 용적 이용률 구별; 실차 안전 미보증 |
| R13 | 독립 검증기 및 상세 배치·정차·제약 버전 증명서 저장 | https://doi.org/10.1007/s10479-023-05238-0 ; https://github.com/CorinnaKrebs/SolutionValidator ; https://github.com/CorinnaKrebs/BestKnownResults | 공개 검증기 범위 외 제약 추가 구현 |
| R14 | 동일 총량의 양·음성 쌍을 회귀시험 게이트로 사용하고 모든 위반 승인 알고리즘 기각 | https://doi.org/10.1016/j.cor.2020.105186 ; https://doi.org/10.1111/j.1475-3995.2009.00714.x ; https://doi.org/10.1007/s00291-021-00645-w | §7 합성 입력은 본 보고서 설계; 실제 실행은 미수행 |
| R15 | 안전 게이트 이후 비용·정시율·적재율 비교, 미발견과 불가능 증명 구분 | https://doi.org/10.1016/j.cor.2020.105186 ; https://doi.org/10.1007/s10479-023-05238-0 | UNKNOWN은 승인하지 않되 알고리즘 실패와 물리 불가능을 구별 |
| R16 | 자동차 랙·빈 랙에 관한 실제 승인 포장 자료를 독립적으로 수집 | https://steyr-automotive.com/fileadmin/user_upload/Downloads/AN_15_01_20_en_Supply_Chain-_and_Logistics_Guideline_V1.0.pdf ; https://www.autoneum.com/wp-content/uploads/2025/04/BGEU_Supplier-Logistics-Manual-SLM_V7.pdf | 지정 공장의 실제 강도·동적 시험 자료 not found |
