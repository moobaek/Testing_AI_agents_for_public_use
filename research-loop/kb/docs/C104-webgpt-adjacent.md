---
id: C104-webgpt-adjacent
question_id: C104
domain: environment-energy
source: webgpt-adjacent
title: 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건
origin: platform_all/factory_automation_mvp_web/claude/jena-laya-integration-20261010.md — 같은 시점의 실제 국소 관측만 공정에 연결
---
# C104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C104 — 클린룸 온습도 공간 대표성 검증: 이웃 분야의 방법과 2021–2026년 진전

- 조사 기준일: 2026-11-29
- 대상: TAKT 제조 시뮬레이터, AMS 환경 이상 분석, 공통 물리 엔진의 관측·시설 서비스 경계.
- 방식: 일반 채팅에서 GitHub 원문 확인, 직접 웹 검색, 원문 및 공개 데이터 레코드 열람. Deep Research 미사용.
- 판정: **공간 전체의 평균 정확도에서 장비별 의사결정 보존으로 목표를 전환한다. 데이터센터와 온실의 교차산업 실측 검증을 우선 재사용하되, 반도체 공정의 실측 적격성 검증으로 승격하지 않는다.**

## 1. 기존 보고서와 다른 질문

먼저 master의 기존 보고서 전체를 GitHub 플러그인으로 읽었다. 기준 문서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C104/webgpt.md (조회 당시 blob SHA: 0ace95faedee9e2d1486192737be5d2c890819af).

기존 보고서는 ISO 14644-3/IEST/ASHRAE, 클린룸 열원과 기류, 습공기 열역학, 소구역 수지, 계측기 응답, 위치별 편향 및 경보 누락, OSF 실내 자료, 가상 열원 시험을 다루었다. 그 일반론은 반복하지 않는다. 이 문서는 **다른 산업이 국소 상태를 시설의 제어값으로 대체할 수 있는지 실제로 어떻게 검증하는가**, 그리고 최근 연구가 검증 단위·센서 배치·모델 적용 범위·에너지 계량을 어떻게 바꾸는가에 집중한다.

### 1.1 핵심 발견

| 이웃 분야 | 최근 근거 | C104에서 바꿀 점 |
|---|---|---|
| 제약 콜드체인 | WHO의 2022년 매핑 도구 지침과 기존 EU GDP | 먼저 다점 매핑으로 극단 위치를 찾고, 영구 센서를 결정하며, 변경 후 재매핑한다. https://www.who.int/publications/i/item/9789240042773 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52013XC1123%2801%29 |
| 데이터센터 | 2025년 두 센터의 CFD–실측 비교, 2026년 고해상도 공개 기록 | 장비 흡입구·공급/반환·전력의 동시 계측, 운전 부하·배치별 보류 검증을 도입한다. https://doi.org/10.1038/s41598-025-11048-0 ; https://doi.org/10.5281/zenodo.21262042 |
| 정밀농업 | 2023년 남아공 온실의 세 위치 T/RH 및 제어 상태 공개 자료 | 중앙 제어 센서가 양 끝의 실제 관측과 같은 판정을 하는지 직접 비교한다. https://doi.org/10.1016/j.dib.2023.109633 ; https://doi.org/10.17632/54htxm94bv.1 |
| 희소 계측·위험 판정 | 2026년 중국 온실의 whole-sensor holdout 및 임계값 보존 시험 | 센서 개수뿐 아니라 높이/구역별 분산, 고장 시 판정 보존, 보류/기권 조건을 시험한다. https://doi.org/10.3390/s26206391 |
| 건물 제어·축약 모델 | 2022–2025년 POD/GP 기반 센서 배치와 장 복원 | 밀집 계측은 오프라인으로, 실제 운전은 희소 센서 기반 축약 복원으로 분리한다. https://doi.org/10.1016/j.measurement.2021.110370 ; https://doi.org/10.1016/j.enbuild.2023.113493 ; https://doi.org/10.1016/j.enbuild.2024.115078 |
| 기상 계측 | 2025년 통제된 풍속별 온도계 동특성 시험 | 센서 지연을 고정 제품 사양으로 가정하지 않고 설치 풍속의 함수로 시험한다. https://doi.org/10.1002/qj.4996 |
| 공간통계 | 2021년 AOA와 지도 정확도 추정의 방법론 논쟁 | 신규 환경 외삽 성능과 현재 공간의 모집단 정확도를 서로 다른 시험으로 분리한다. https://doi.org/10.1111/2041-210X.13650 ; https://doi.org/10.1016/j.ecolmodel.2021.109692 |
| 시설 에너지 계량 | EU 2024/1364 데이터센터 경계별 계량 규정 | 국소 서비스 만족과 총 시설 에너지의 서로 다른 분모·계측 경계를 명시한다. https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj |

**근거 등급:** [확립] 수학적 정의·물리적으로 성립하는 관계 또는 공식 문서의 적용 범위; [실측] 해당 논문에서 관찰된 조건부 결과; [관행] 해당 산업의 지침·규정·시험 설계; [제안] 우리 시스템에 맞춰 새로 정의한 모델과 시험; [논쟁/미확인] 근거가 충돌하거나 외삽이 아직 입증되지 않은 것. not found는 이번 조사에서 확인하지 못했다는 뜻이지, 부존재 증명은 아니다.

가정: 대상은 공정에 접하는 실내 공기와 장비 흡입/작업 위치이다. 밀폐 공정실, 웨이퍼 표면, 제품 내부 수분 및 입자는 별도의 측정 대상이다. 제조 레시피의 실제 허용 폭과 지연 계약은 제공되지 않았다. 인접 산업의 온도·습도 허용값을 반도체 공정 기준으로 복사하지 않는다. 수치 예제의 합격 조건과 관측 간격은 연구용 제안이다.

## 2. (a) 무엇의 대표성을 검증하는가 — 지도 정확도와 판정 정확도

### 2.1 대상·시점·관측 단위

[제안] 다음 네 질문을 별도 검증한다.

| 검증 질문 | 모집단 또는 관측 단위 | 의사결정 시점에 이용 가능한 정보 | 평가에서만 이용하는 정보 |
|---|---|---|---|
| 설치 룸 센서가 현재 장비를 대표하는가? | 장비 작업점/흡입구 × 시각 × 운전상태 | 룸 센서, 장비 배치·운전 상태, 공급 경계, 해당 시점까지 수신된 신호 | 장비 위치 독립 기준계 |
| 센서가 고장나도 공정 경보를 유지하는가? | 보류 센서 × 전체 보류 기간 × 사건 | 살아 있는 센서와 이미 등록한 배치 | 해당 고장 센서의 동시 T/RH (시험 시 별도 보존) |
| 새 장비·높이·배치에서 예측 가능한가? | 미계측 장비 또는 기류 구역 × 신규 조건 | CAD 위치, 사전 측정된 열원·급배기 조건 및 학습 자료 | 신규 구역 전체의 독립 매핑 |
| 에너지 최적화 후에도 국소 조건이 안전한가? | 시설 운전구간 × 동일한 공정 수요 및 서비스 | 계측 전력·풍량·열량, 운전 설정, 예측 분포 | 보류 실험의 국소 위반과 실제 시설 에너지 |

위 구분은 온실 연구의 전체 센서 보류, 데이터센터의 장비 흡입구 검증, 지도 모집단 정확도 논쟁에서 착안했다. https://doi.org/10.3390/s26206391 ; https://doi.org/10.1038/s41598-025-11048-0 ; https://doi.org/10.1016/j.ecolmodel.2021.109692

[제안] 위치 i의 시간 t에서 기준값 $X_i(t)$, 모델의 인과적 추정값 $\hat X_i(t\mid\mathcal I_t)$를 정의한다. $X$는 T [°C] 또는 RH [%RH], 차이는 K 또는 %RH의 퍼센트포인트(pp). $\mathcal I_t$는 t까지 실제로 수신된 신호·알려진 위치/상태·봉인된 계수의 집합이다. 수집 시각과 수신 시각은 다르며, 미래 값의 중심 이동평균이나 검증 대상의 동시간값을 입력하지 않는다.

노출 계약이 구간 $[a_i,b_i)$, 상한 $U_i$, 하한 $L_i$라면 다음은 물리 상태가 아니라 **판정용 정의**다.

$$A_i(t)=\mathbf 1[X_i(t)<L_i\ \lor\ X_i(t)>U_i],\quad \hat A_i(t)=\mathbf1[\hat X_i(t)<L_i\ \lor\ \hat X_i(t)>U_i].$$

$$M_i=\int_{a_i}^{b_i} A_i(t)(1-\hat A_i(t))dt,\quad R_{\rm miss}=\frac{\sum_i M_i}{\sum_i\int_{a_i}^{b_i}A_i(t)dt}.$$

$M_i$는 누락 노출 [s], $R_{\rm miss}$는 참 위반 노출시간을 분모로 한 누락률 [무차원]. 같은 장비에 복수 온습도 조건을 적용할 때 조건별 지표와 OR 결합 지표를 구분한다. 분모 0은 NA이며 누락률 0이 아니다. 이 정의를 택한 근거는 위험별 판정과 누락 노출을 따로 평가한 Shi 등의 2026년 온실 연구다. https://doi.org/10.3390/s26206391

### 2.2 데이터센터: 평균 정상과 장비별 정상의 분리

[관행] 미국 DOE의 Data Center Air-Management Tool Engineering Reference v2.1 (LBNL/ANCIS, 2021-12-03)은 장비 흡입온도가 권장범위를 벗어난 정도를 별도 지표로 평가한다. 문서 p.13–15의 Rack Cooling Index(RCI, Herrlin의 방법)는 고온과 저온을 별도로 정규화한다. 예를 들어 문서의 ASHRAE 2021 A1 클래스 사례는 권장 18–27°C, 허용 15–32°C다. 이는 IT 장비의 사례이며 제조공정 한계가 아니다. 출처: https://datacenters.lbl.gov/sites/default/files/DOE%20AM%20Tool--Eng%20Reference%20v2.1%20%2812-3-2021%29.pdf

우리의 제안 지표는 상·하한이 서로 다른 장비에도 적용될 수 있도록 다음처럼 변형한다.

$$V^+(t)=\frac{\sum_{i=1}^N w_i[X_i(t)-U_i^{rec}]_+}{\sum_{i=1}^Nw_i(U_i^{all}-U_i^{rec})},\quad
V^-(t)=\frac{\sum_i w_i[L_i^{rec}-X_i(t)]_+}{\sum_iw_i(L_i^{rec}-L_i^{all})}.$$

$[x]_+=\max(x,0)$, $w_i$는 사전에 정한 무차원 가중치(기본 1), $N$은 실제 평가한 위치 수, rec/all은 권장/허용 한계다. 분자와 분모의 단위는 같은 K 또는 pp이므로 무차원; 한계 차가 양수가 아닌 항목에는 사용하지 않는다. 단일 한계만 있으면 초과량과 초과율을 그대로 제시한다. 이 지표는 우리 응용식이며 DOE의 원래 RCI 공식이나 그 합격 분류를 그대로 적용하는 것이 아니다. 원래 RCI를 참고한 이유는 국소 초과를 평균온도와 분리하기 위해서다. https://datacenters.lbl.gov/sites/default/files/DOE%20AM%20Tool--Eng%20Reference%20v2.1%20%2812-3-2021%29.pdf

동시에 $V_{\max}=\max_i[X_i-U_i^{all}]_+$ [K 또는 pp]와 허용 한계 초과 장비 수를 반드시 유지한다. 평균 위반량이 낮아도 한 장비의 심각한 위반을 무시하지 않는 방식이다. 시설 평균 점수 개선은 개별 공정의 적격성을 대체하지 않는다. [제안; 근거: 위 DOE 지표와 https://doi.org/10.3390/s26206391]

## 3. (b)(c) 이웃 산업의 계측 설계와 보고된 수치

### 3.1 제약·백신 보관: 상시 센서는 매핑 이후에 선택한다

[관행] European Commission, Guidelines of 5 November 2013 on Good Distribution Practice of medicinal products for human use, Official Journal C343, §3.2.1은 대표 조건에서 초기 온도 매핑을 하고 변동 극단을 고려해 모니터 위치를 정하며, 위험평가 또는 주요 시설/제어 장비 변경에 따라 재매핑하도록 제시한다. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52013XC1123%2801%29

최근 도구 진전: WHO, *How to temperature map cold chain equipment and storage areas*, 2nd ed., 2022, ISBN 978-92-4-004277-3은 2021-11-22 공개된 매핑 도구 v7에 대한 지침이다. Excel 기반 로거 분석 방법을 제공한다. 공식 페이지와 이용조건: https://www.who.int/publications/i/item/9789240042773 ; https://www.who.int/publications/b/61953 (CC BY-NC-SA 3.0 IGO, 상업적 이용은 허가 필요). 이전 기술 지침 WHO TRS 961 Annex 9 Supplement 8 (2015)는 저장 구역의 고온·저온 지점 및 높은 적재 공간의 수직 매핑을 다룬다. https://www.who.int/docs/default-source/medicines/norms-and-standards/guidelines/distribution/trs961-annex9-supp8.pdf

[제안] TAKT에서 CAD의 공간 격자만으로 센서 위치를 자동 확정하지 않는다. 초기 밀집 매핑 → 열원/공기 경로/작업 높이별 극단 확인 → 유지할 제어 센서 선정 → 별도 기준계로 재검증. 장비 이동, FFU/환류 경로 변경, 열/습기원 증설을 적용 영역 변경 사건으로 등록한다. 콜드체인에서 사용하는 저장 제품 한계·로거 간격 및 장기 평균은 클린룸의 짧은 공정 노출 한계로 이전하지 않는다. 직접 이용할 수 있는 제약 창고의 독립 실측 온도·RH와 개별 제품 위치 원시 자료: not found. (위 공식 지침은 방법이지 원시 검증 데이터가 아니다.)

### 3.2 데이터센터: 전력·기류·온도·높이를 함께 계측

[실측/모델 구분] Sarikaya, Kuzay, Demirel, Melgaard, Nielsen, Jensen, Oleksiak, Szeliga (2025), *Energy efficiency enhancement in two European data centers through CFD modeling*, Scientific Reports 15:24952. 본문 Methodology, Results의 Fig. 3, Fig. 7 및 Data availability를 열람했다. https://doi.org/10.1038/s41598-025-11048-0 ; https://www.nature.com/articles/s41598-025-11048-0

| 논문의 계측·비교 | 수치 및 조건 | 이전 가능한 범위 |
|---|---|---|
| Aalborg University(AAU) | 6개 랙, 21개 가동 서버; 교정 PT100, 온도 측정계 불확도 0.21°C; 16개 풍속계의 범위 0–5 m/s, 보고 불확도 ±5% | 작업점과 주변 공간을 동시에 계측하는 설계 |
| Poznan PSNC | 2개 랙, 9개 가동 서버; 내부 IPMI는 2일간 10분 간격; 외부 서버 T 계측 불확도 0.35°C, 공조 측정 0.52°C | 내장 센서와 외부 기준계의 다른 역할 |
| AAU 수직 단면 | 랙 6을 기준으로 전방 0.7 m의 풍속, 후방 0.7 m의 온도 프로파일 | 높이·거리·흡입/배기 방향을 좌표로 명시 |
| Fig. 7 평균 서버 흡입온도 비교 | 실측–CFD 평균 절대 차 PSNC 1.3°C, AAU 1.6°C | 특정 실험의 모델 오차이며 룸 센서 편향, 공정 허용 오차, RH 오차와 다름 |

모든 수치 출처: 위 논문 https://doi.org/10.1038/s41598-025-11048-0 . AAU 개별 서버 전력은 랙 단위 전력을 균등 분배해 추정한 값이라는 제한이 있다. 장비별 직접 전력계와 혼동하면 안 된다. 저자들은 냉각 장치 배치·기류 차단 변경의 여러 KPI 개선을 수치해석으로 평가했다. 최대 75%라는 결과는 특정 KPI의 모델 개선이며 시설 전력 절감률로 해석하지 않는다. 특이한 방향으로 공기를 흘리는 서버 주변에서 CFD 차이가 더 컸다는 관찰은 장비 토폴로지와 기류 방향의 중요성을 보여준다. 원 논문의 전체 데이터는 논문 내 자료 또는 요청 제공 조건이다.

[제안] 반도체에서는 장비 전력 전부가 국소 공기의 열원이 된다는 데이터센터식 가정을 사용하지 않는다. 흡입/배기·냉각수 경계를 따로 측정하고, 장비가 공기보다 물이나 배기를 통해 열을 제거하는 경우를 구분한다. 룸 평균/공조 리턴 온도, 장비 intake, 장비 exhaust를 별개의 계측점으로 두고, 장비의 좌표와 높이, 가동률, 실제 냉각 방식별로 비교한다. 근거: https://doi.org/10.1038/s41598-025-11048-0 ; 액냉과 공냉 비교 데이터 https://doi.org/10.5281/zenodo.23237930 .

### 3.3 온실: 온도와 습도가 함께 움직이는 공간에서 제어 센서의 대표성을 시험

[실측] Hull, Mabitsela, Phiri, Booysen (2023), *Dataset of temperature, humidity, and actuator states of an east-facing South African Greenhouse Tunnel*, Data in Brief 51:109633. https://doi.org/10.1016/j.dib.2023.109633 ; 공개 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10577051/

| 항목 | 저자 보고 | 의미 |
|---|---|---|
| 센서 위치 | 팬 부근(front), 중앙(middle), 증발 냉각벽 부근(back); 약 12 m 간격, 지상 약 1.5 m | 동일 높이에서 서로 다른 열·습기 경계 |
| 센서 종류와 사양 | DHT22, 저자 인용 온도 최대 오차 ±0.5°C, RH 정확도 ±2% | 기기 사양; 독립 추적성 검증은 아님 |
| 기록 | 162일, 5분 집계; 중앙 센서는 제어용으로 10초 측정 및 1분 중앙값 | 데이터 기록과 제어 신호의 시간 해상도 차이 |
| 중앙 제어 | 온도 30°C에서 팬/냉각벽 on, 22°C에서 off | 제어 임계값과 개별 위치의 임계 통과를 별도 평가 |

출처: https://doi.org/10.1016/j.dib.2023.109633 ; 데이터 v1 https://doi.org/10.17632/54htxm94bv.1 ; v2 https://doi.org/10.17632/54htxm94bv.2 . 논문과 데이터 설명에는 터널 길이(논문 28 m, 저장소 설명 29 m) 및 종료일 표기 차이가 있어, 시간열·좌표 분석 시 버전과 파일 실제 범위를 확인해야 한다. 저자가 지적한 재배 장치의 국소 영향도 독립적으로 정량화되지 않았다.

[제안] 이 자료를 C104의 알고리즘 벤치마크로 권한다. 중앙을 룸 제어 센서, 양 끝을 장비 위치의 대리 기준으로 본다. 그러나 태양열·증발 냉각·작물 증산이 있는 온실의 실제 보정계수나 구배를 FFU 기반 클린룸에 이전하지 않는다. 5분 집계로 수십 초 사건을 검증하지 못한다. 논문이 사용한 30°C/22°C 히스테리시스는 농업 제어의 예시일 뿐 공정 기준이 아니다.

### 3.4 2026년 핵심 최신 연구: 센서 개수보다 판정 보존과 균형 배치

[실측 기반 분석] Shi, Li, Wei, Zhang, Ma, Yang, Fan (2026-10-09), *Longitudinally and Vertically Balanced Sparse Indoor Temperature–Humidity Sensing Preserves Threshold-Defined Risk Inference in a Chinese Solar Greenhouse*, Sensors 26(20):6391. https://doi.org/10.3390/s26206391 ; https://www.mdpi.com/1424-8220/26/20/6391 ; https://pubmed.ncbi.nlm.nih.gov/42944254/ .

저자들의 초록, 연구 방법·Table 1 및 결과의 공개 색인 발췌에 의하면 한 온실의 24개 설치 T/RH 쌍 중 유효한 22개를 대상으로, 대상 센서 하나 전체를 입력에서 제외했다. 설치 높이 0.7/1.2/1.7 m, 길이 방향 네 구역(10/20/30/40 m)을 이용했다. 입력 센서 수 K를 줄인 실험에서 입력 배치와 추정기를 최종 시험 전 고정했고, 보류 시험은 서로 분리된 네 개 7일 블록, 28일이었다. 농업 위험 여섯 종류(저온·고온·고습·결로 근접·낮은/높은 수증기압 부족량)를 별도로 판단하고, 임계값 변형 26종으로 시험했다.

| 보고된 비교 | 수치 (K=6 vs K=20) | 읽는 법 |
|---|---|---|
| 온도 MAE 변화 | +0.014°C | 절대 MAE가 아닌 증가량 |
| RH MAE 변화 | +0.027 pp | 절대 RH 정확도 아님 |
| macro-recall 변화 | −0.001 | 위험 종류별 recall의 평균 |
| support-aware macro-F1 변화 | −0.004 | 논문의 지원 표본 정의를 따르는 집계 |
| 누락 노출 중앙값 | 두 조건 모두 0.083 h/day | 일별 누락 시간 중앙값; 완전 무누락 아님 |
| 집중 배치 vs 균형 배치 | 탐색적 검증에서 T 오차 증가 +0.080°C (95% 블록 부트스트랩 +0.058~+0.104°C), RH 오차 +0.099 pp | 같은 6개라도 공간 배치가 중요하다는 보조 비교 |

수치 출처: https://doi.org/10.3390/s26206391 ; https://pubmed.ncbi.nlm.nih.gov/42944254/ ; 공개 원문 색인 https://pmc.ncbi.nlm.nih.gov/articles/PMC13708978/ .

제한: 단일 온실, 동일 센서 모델·제조사 사양에 의존하며 설치 전 독립 공위치 교정은 없었다. 상대 비교가 매우 작아도 추적성 있는 절대 정확도를 입증한 것은 아니다. 원시 관측 및 상세 현장 정보는 공개하지 않았고, 집계 자료·일부 코드 등은 합리적 요청으로 제공한다고 명시했다. 수율·질병·에너지 또는 실제 폐루프 제어 성과를 검증한 연구도 아니다. 이번 검색에서 2026년 10월의 최근 직접 관련 사례로 확인했으나 독립 복제 사례: not found.

[제안] AMS에서 센서 대표성은 상관/PCA 설명분산 외에 센서 제거 전후 실제 위험 recall과 누락 노출 변화로 결정한다. 대표 센서 집합이 길이 방향·높이·열원 인접·급배기 역할 중 특정 영역을 모두 제거하지 않는지 확인하고, 전체 센서 보류와 날짜 보류를 함께 시행한다. 온실의 6개/20개 비율, 0.7/1.2/1.7 m, 농업 한계 및 결과 수치는 설계 변수나 정답으로 복사하지 않는다.

### 3.5 기상학: 센서 응답 시간은 설치 풍속에 의존한다

[실측] Burt & Baker (2025), *Improved time constant of a newly released air temperature sensor and its implications*, Quarterly Journal of the Royal Meteorological Society 151(771), e4996. https://doi.org/10.1002/qj.4996 . 저자들은 기상용 Pt 저항온도계의 통제 풍속 시험에서 특정 신규 제품의 평균 63% 응답시간을 1 m/s에서 10.7 s(표준편차 0.5 s), 0.2 m/s에서 17.1 s(표준편차 0.9 s)로 보고했다. 일반 센서는 저풍속에서 기상 가이드의 응답 요구를 만족하지 못하는 경우가 있었다. WMO의 20 s 기준은 해당 산업 목적의 기준이며 저자들은 풍속 지정과 평균 처리의 문제를 지적한다. 해당 결과는 특정 온도 센서와 시험 조건에 국한되며 RH 센서의 응답으로 이전할 수 없다.

[확립된 1차 근사] 센서 몸체 온도 $y$ [°C], 실제 공기 온도 $T$ [°C], 열저항 $R_{\rm th}$ [K/W], 열용량 $C$ [J/K], 시간상수 $\tau=R_{\rm th}C$ [s]일 때:

$$\frac{dy}{dt}=\frac{T-y}{\tau},\quad y_{k+1}=a_k y_k+(1-a_k)T_k,\quad a_k=e^{-\Delta t_k/\tau(u_k)}.$$

$u$는 센서 주변 풍속 [m/s], $\Delta t$는 물리 시간 간격 [s]; 구간 중 일정한 T와 $\tau$를 가정한 정확한 이산 업데이트다. 계단응답의 비율 $f$에 대한 시간 $t_f=-\tau\ln(1-f)$로 환산한다. 63.2%의 시간이 $\tau$, 90%의 시간은 약 $2.303\tau$다. 물리 근거 및 응답 정의 https://doi.org/10.1002/qj.4996 . $\tau(u)$의 함수형과 값은 장비별로 식별해야 한다.

[제안] 원시 응답은 로거 평균에 또 한번 필터링된다. trailing boxcar 관측을 $z_k=\frac{1}{W}\int_{t_k-W}^{t_k}y(s)\,ds$로 표현할 수 있다($W$ [s]는 평균 구간, 시각은 구간 종료). 지연 분해 시 공간 전달 지연, 센서 $\tau$, 평균창, 통신 지연을 구분한다. 계단 시작 시각·동기화 기준계 없이 두 센서의 시차만으로 각각을 식별하는 것은 불가능할 수 있다. 이 식과 분해는 C104 적용 제안, 근거: https://doi.org/10.1002/qj.4996 ; 실제 센서와 제어/기록 해상도가 다른 예 https://doi.org/10.1016/j.dib.2023.109633 .

[제안] 설치 풍속·보호캡·기판 발열 상태에서 온도와 수분을 각각 계단시험하고, 관측 모듈의 필터 상태를 저장한다. 동등한 물리상태라 해도 센서 종류와 로거 평균이 달라지면 검출 특성이 달라질 수 있으므로 검증 버전을 나눈다. 실장된 클린룸 RH 센서의 풍속별 응답 곡선 및 실제 툴 기준계의 독립 응답 분해 데이터: not found.

### 3.6 환경시험 챔버에서 가져올 경계 사례

[관행] IEC 60068-3-6:2018, *Environmental testing – Confirmation of the performance of temperature/humidity chambers*는 시험체가 없는 챔버의 성능 확인에 관한 문서이다. https://webstore.iec.ch/en/publication/29226 . 공개 조항 발췌 §4.6.3의 중심 습도 센서와 다점 온도에 의한 상대습도 환산에는 공간 절대습도가 동일하다는 가정이 있다. 발췌: https://www.iteh.fr/catalog/standards/iec/f2b4fb80-dc1c-4ba0-aee6-7c01948771c0/iec-60068-3-6-2018 . 유료 전문 미확인.

[제안] 이는 단일 수분 상태 + 다점 T가 성립할 수 있는 **조건부 반례**다. 습식 공정과 가습·배기 때문에 수증기 분포가 다를 수 있는 클린룸은 이 가정을 별도로 검증해야 한다. 예컨대 독립 이슬점 또는 습도비의 차이를 정해진 불확도·허용범위와 비교하고, 실패하면 국소 수분 상태를 활성화한다. 챔버의 센서 수나 허용 편차를 생산 설비의 공통 기준으로 적용하지 않는다.

## 4. (b) 제어·ML·운영연구에서 가져올 축약 관측 모델

### 4.1 POD와 희소 센서 복원: AMS의 PCA와 연결하되 목적을 바꾼다

최근 문헌의 경향(서지·출판사 초록/발췌 확인, 일부 전문 접근 제한):

| 연구 | 방법 및 대상 | 본 조사 판정 |
|---|---|---|
| Xu, Guo, Saleh (2022), Measurement 187:110370 | POD, GP, 다목적 조합 최적화로 센서 비용과 관측 성능의 절충 | 설치 예산 내 물리 상태 관측 가능성 평가에 이전. https://doi.org/10.1016/j.measurement.2021.110370 |
| Li, Zheng, Xue, Wang (2023), Energy and Buildings 298:113493 | POD-LSE 오프라인/온라인 복원, 16개 공조 장치가 있는 대형 식당의 실험 | 밀집 맵의 모드와 희소 실시간 계측 분리. https://doi.org/10.1016/j.enbuild.2023.113493 |
| Yuan, Geng, Lin, Tang, Yang (2024), Journal of Building Engineering, 110446 | 세 건물 운전 시나리오를 고려한 유전 알고리즘 센서 배치 | 시나리오를 함께 고려할 필요. 저자 사례의 20–30개(300–450 m²당 한 개)는 해당 대공간에 한정. https://doi.org/10.1016/j.jobe.2024.110446 |
| Wang, Cao, Liu, Wang (2025), Energy and Buildings 326:115078 | 데이터센터 온도장 gappy POD 및 유전 알고리즘으로 배치·센서 수 최적화 | 서버실 유사 열장에 적용 후보. 독립 현장 RH 검증 또는 C104 수치 이식 근거 not found. https://doi.org/10.1016/j.enbuild.2024.115078 |

[확립된 선형대수/제안 모형] 밀집 기준점 n개의 상태 벡터 $x_k\in\mathbb R^n$와 평균 $\mu$, r개 모드 $\Phi\in\mathbb R^{n\times r}$가 있을 때:

$$X_c=[x_1-\mu,\ldots,x_m-\mu]=U\Sigma V^T,\quad x_k\approx\mu+\Phi a_k,\quad \Phi=U_{:,1:r}.$$

$$y_k=H_Sx_k+\epsilon_k,\quad
\hat a_k=\arg\min_a\left\|R^{-1/2}(y_k-H_S\mu-H_S\Phi a)\right\|_2^2+\lambda\|a\|_2^2.$$

$x$는 단일 변수의 K 또는 pp(혼합 T/RH면 훈련 자료로 단위 표준화); $m$은 훈련 스냅숏 수, $r$은 유지 모드 수, $a$는 계수(원 변수를 표준화하지 않았을 때 상태와 같은 단위), $H_S$는 센서 집합 S의 위치 선택 행렬, $y$는 관측 벡터, $R$은 관측 오차 공분산 [K² 또는 pp²], $\lambda$는 정규화 강도로 계수 제곱의 역단위(표준화 시 무차원). $\hat x=\mu+\Phi\hat a$.

정규화 없는 경우 $H_S\Phi$의 rank가 r에 못 미치면 일반적으로 유일한 계수 복원이 불가능하다. full column rank일 때도 작은 최소 특이값은 노이즈 민감성을 뜻한다. 이것은 선형대수에서 따르는 조건이지 논문이 특정 반도체 공장에 대해 보증한 결과가 아니다. 참고: https://doi.org/10.1016/j.measurement.2021.110370 ; https://doi.org/10.1016/j.enbuild.2023.113493 ; https://doi.org/10.1016/j.enbuild.2024.115078 .

[제안] AMS에서 PCA 대표 센서의 목표를 설명분산만이 아니라 장비별 위험 탐지로 확장한다. 모드는 정상·기동·고부하·습식·비정상 상태의 훈련 자료를 이용하고, 검증 대상의 전체 시계열을 학습에 넣지 않는다(신규 위치 시험의 경우). 총 분산이 낮은 국소 이상은 PCA에서 버려질 수 있으므로, 이상 검출 보존을 별도 통과 조건으로 둔다. CFD 합성 모드가 실제 기준계의 편향과 지연을 대신 검증하지는 못한다. 근거: 위 POD 문헌 및 실제 조건별 위험 보존 시험 https://doi.org/10.3390/s26206391 .

### 4.2 열원 영향행렬과 관측 가능성 — 운영연구/제어

[제안] 기존 열·수분 수지에 더하여, 작은 편차의 조건별 선형 상태공간 모델로 공급 변경과 장비 열·습기원 변화를 표현한다.

$$\delta x_{k+1}=A_s\delta x_k+B_s\delta u_k+G_s\delta d_k+\eta_k,\quad y_k=H_S\delta x_k+\epsilon_k.$$

$s$는 운전 모드; $\delta x$는 국소 T [K], 습도비 [kg_water/kg_dry_air] 또는 축약 모드; $\delta u$는 시설 공급 온도·유량·수분 변화; $\delta d$는 공정 열 [W], 수분원 [kg/s] 및 배기 변화; $A_s,B_s,G_s$의 요소 단위는 대응 상태/입력 단위의 비(한 이산 스텝 기준), $\eta,\epsilon$은 과정·계측 오차. 센서 자체 지연 상태도 필요하면 x에 포함한다. 동특성의 실측 기반 모델 구조는 데이터센터와 온실의 공급/부하 시험에서 착안했다. https://doi.org/10.1038/s41598-025-11048-0 ; https://doi.org/10.1016/j.dib.2023.109633 .

한 모드에서 $A_s,H_S$ 고정이고 입력이 알려진 선형 모델이라면 관측행렬 $\mathcal O=[H_S^T,(H_SA_s)^T,\ldots,(H_SA_s^{n-1})^T]^T$의 rank가 상태 차원 n이면 이상적인 무잡음 상태 복원이 가능하다. 반면 미계측 외란까지 동시에 식별 가능하다는 보장은 없다. 센서가 동일한 공조 응답만 보는 경우 서로 다른 장비의 외란을 구별하지 못할 수 있다. [수학적 조건; POD 기반 센서 배치의 실무적 관련 근거: https://doi.org/10.1016/j.measurement.2021.110370]

[제안] 물리 모형의 파라미터 수부터 늘리지 말고 실험으로 서로 다른 열원 입력을 구분할 수 있는지 확인한다. 비슷한 동작을 하는 두 장비는 가능한 한 제어된 독립 켜짐·꺼짐 이벤트를 확보하거나 계수 식별 불능으로 표시한다. 열·습기원의 유효 전달계수 $g_{ij}$ [K/W 또는 (kg/kg)/(kg/s)]는 실제 풍량·운전 모드별로 기록하며 산업 공통값을 부여하지 않는다. 공개 클린룸의 장비별 독립 영향행렬: not found.

### 4.3 센서 위치의 다목적 최적화

[제안] 밀집 지도에서 후보 위치 S를 선택하는 문제는 다음과 같이 정의할 수 있다.

$$\min_{S}\ \left(C(S),\,\max_{s\in\mathcal S}\operatorname{MAE}_{s}(S),\,\max_{s\in\mathcal S}\operatorname{Miss}_{s}(S),\,\max_{s\in\mathcal S}D_s(S)\right)$$

제약: 비용 $C(S)=\sum_{j\in S}c_j\le B$ [통화 단위], 접근 가능 위치, 작업 높이 및 기류 구역의 최소 커버리지, 중요 장비에 대한 독립 시험점, 필요 시 단일 센서 상실 후에도 위험 지표 허용 범위 유지. $\mathcal S$는 사전에 정한 운전상태 집합, MAE는 K/pp, Miss는 참 위반 노출 기준 무차원 누락률, D는 검출 지연 [s]. 서로 다른 단위는 임의로 더하지 않고 Pareto 후보 또는 사전 계약으로 비교한다. 장비 수·센서 단가·리스크 비용은 프로젝트에서 제공한다.

근거: Xu 등의 비용–관측성 절충 https://doi.org/10.1016/j.measurement.2021.110370 ; Yuan 등의 복수 운전 시나리오 https://doi.org/10.1016/j.jobe.2024.110446 ; Shi 등의 균형 배치·고장 시험 https://doi.org/10.3390/s26206391 . 위 목적함수는 C104 제안이며 해당 문헌들이 이 식을 동일하게 실험한 것이 아니다.

## 5. 공간통계의 2021년 진전: 적용 가능 영역과 서로 다른 정확도 질문

### 5.1 적용 가능 영역(AOA)

[연구 방법] Meyer & Pebesma (2021), *Predicting into unknown space? Estimating the area of applicability of spatial prediction models*, Methods in Ecology and Evolution, DOI https://doi.org/10.1111/2041-210X.13650 . 저자들은 훈련 자료가 지지하는 예측변수 공간을 구분하는 dissimilarity index(DI)와 AOA를 제안했다. 검증 분할을 반영해 훈련점에서 가까운 다른 fold 점과의 거리를 이용하고, 시뮬레이션에서 AOA 안팎의 오차가 달라짐을 조사했다. 단순한 지리적 거리만이 아니라 변수 조합의 새로움을 측정한다.

[제안: C104 단순 구현, 원 논문 공식의 정확한 복제 아님] 특징 벡터 $f=(z,\dot V,Q_{\rm air},S_v,T_{\rm supply},w_{\rm supply},\ldots)$의 연속 변수들을 훈련 평균과 표준편차로 표준화해 $\tilde f_j$를 만든다. 훈련 중 고정한 양수 가중치 $\alpha_j$로

$$d(f,g)=\sqrt{\sum_j\alpha_j(\tilde f_j-\tilde g_j)^2},\quad DI(f)=\frac{\min_{g\in Train}d(f,g)}{\bar d_{\rm train}}.$$

$z$ [m], $\dot V$ [m³/s], $Q_{\rm air}$ [W], $S_v$ [kg/s], 공급 T [°C]와 w [kg/kg] 등은 표준화 전 단위다. $\bar d_{\rm train}>0$은 예컨대 훈련점 쌍 평균거리이며 DI는 무차원. 분모와 가중치 및 임계값은 훈련/개발자료로 봉인한다. categorical airflow regime, 밀폐 여부, 장비 역할은 숫자 거리가 아니라 별도 호환성 조건으로 둔다. 표준편차 0인 연속 변수의 새로운 값은 미지원 상태로 처리한다.

DI 기준 $d_*$는 시간·공간 보류 개발자료의 오차 및 누락과 연계해 선정한다. $DI>d_*$인 상태는 unknown, 별도 기준계 또는 재매핑 요청으로 보낸다. AOA 내에서도 신뢰구간이나 누락 위험의 보편적 보증은 아니다. 임계값과 가중치를 제조 전체에 통용할 근거: not found. 방법 근거: https://doi.org/10.1111/2041-210X.13650 .

### 5.2 공간 블록 CV vs 모집단 지도 정확도: 무엇을 추정하려는지 먼저 정해야 한다

[논쟁] Wadoux, Heuvelink, de Bruin, Brus (2021), *Spatial cross-validation is not the right way to evaluate map accuracy*, Ecological Modelling 457:109692, https://doi.org/10.1016/j.ecolmodel.2021.109692 . 저자들은 고정된 지도 모집단 정확도를 확률 표본과 설계 기반 추정으로 평가해야 한다고 주장하고, 아마존 생물량 수치 사례에서 공간 CV가 지나치게 비관적인 결과를 낼 수 있음을 보였다. 반면 Meyer & Pebesma의 AOA는 새 조건의 일반화와 검증 분할의 목적 적합성을 강조한다. https://doi.org/10.1111/2041-210X.13650 . 두 문헌은 동일한 추정 대상에 대해 같은 질문을 하는 것으로 단순화하면 안 된다.

[확립된 설계 기반 수학/제안] 고정된 후보 모델의 평가 대상 모집단 U가 N개 장비-시간 단위이고, 독립 검증 표본 V를 단위별 포함확률 $\pi_j>0$의 확률 설계로 뽑았다면, 고정 오차 $e_j=\hat X_j-X_j$에 대해

$$\widehat{\mathrm{MSE}}_{HT}=\frac{1}{N}\sum_{j\in V}\frac{e_j^2}{\pi_j},\qquad
\widehat{\mathrm{Bias}}_{HT}=\frac{1}{N}\sum_{j\in V}\frac{e_j}{\pi_j}.$$

포함확률이 정확하고 평가용 데이터가 훈련에 쓰이지 않는 조건에서 MSE와 평균편향은 설계상 불편 추정량이다. RMSE를 위해 제곱근을 취할 수 있으나 RMSE 자체의 불편성을 주장하지 않는다. $\pi_j$는 무차원, MSE는 K²/pp², 편향은 K/pp, N은 명시된 전체 모집단 수이다. 연속 공간은 평가 전에 격자/작업점과 기간으로 이산화한다. 참고: https://doi.org/10.1016/j.ecolmodel.2021.109692 .

따라서 C104에서는 (i) 현재 공장에 설치된 센서 체계의 공간 대표성: 중요 장비는 전수 검증하고 나머지는 층화 무작위 표본으로 평가, (ii) 미계측 구역 또는 새로운 운전상태로 전이: 장비·위치·날짜·상태 전체를 홀드아웃, (iii) 희소 센서 고장: 대상 센서의 모든 시점 제외, 세 결과를 분리한다. 임의 행 단위 분할을 실제 장비 외삽 검증으로 해석하지 않으며, 공간 블록 CV 하나를 현재 공간 평균 정확도의 유일한 추정치로 쓰지도 않는다. [제안; 근거: 위 두 논문과 https://doi.org/10.3390/s26206391]

## 6. (d) 공개 검증 자료 — 무엇을 실제로 내려받아 검증할 수 있는가

| 데이터 또는 논문 | 출처·접근 | 쌍의 형태·해상도 | C104 활용 및 제한 |
|---|---|---|---|
| 남아공 온실, Hull et al. (2023/2024) | v1 https://data.mendeley.com/datasets/54htxm94bv/1 ; v2 https://data.mendeley.com/datasets/54htxm94bv/2 ; CC BY 4.0 | Full Data Set.csv, 앞/중앙/뒤 T/RH, 팬·wet wall 상태, 5분 기록, 162일 | 우선순위 1: 실제 중앙–국소 대응과 경보. 독립 추적 교정·장비별 전력·고해상도 원자료는 not found. 별도의 train/test 파일은 중앙 온도 예측용으로 섞지 않는다. |
| Aalborg 서버실, Melgaard, Juul, Nielsen, Jensen (2026), Zenodo v5 | https://zenodo.org/records/21262042 ; https://doi.org/10.5281/zenodo.21262042 ; CC BY 4.0 확인 https://datasetcatalog.nlm.nih.gov/dataset?q=0003341824 | 3D 형상, 풍속·온도·서버 전력 1–10 s, 추가 계측 1–15 min; idle/25/50/75/100% 부하 자료 | 우선순위 2: 열원/풍속/온도장/배치 검증. 약 1.5 GB; 장비 온도–룸 측점 배치를 layout과 실제 열로 확인. RH의 다점 동시 관측 not found. |
| 데이터센터 KPI 현장검증 자료, Melgaard et al. (2026), Zenodo v1 | https://zenodo.org/records/22797095 ; https://doi.org/10.5281/zenodo.22797095 ; 공개 레코드, 구체 재사용 라이선스 본 조사 직접 확인 not found | AAU 4개 배치(기준/plate/wall/조합) × 4개 부하 = 16개 파일, 서버 흡입/배기와 냉각 공급/리턴 평균 및 IT/시설 전력; PSNC는 전력 자료 없음 | 우선순위 3: 부하-서비스-시설 장부와 배치 보류 시험. 장비별 원시 온도와 RH 미확인, 평균값만으로 국소 극단을 검증하지 못한다. |
| 공냉–2상 액냉 서버 실험, Ebrahimpour Ahmadi, Barestrand, Summers, Yilmaz (2026), Case Studies in Thermal Engineering 78:107650 | https://doi.org/10.1016/j.csite.2026.107650 ; https://zenodo.org/records/23237930 ; https://doi.org/10.5281/zenodo.23237930 ; 공개 레코드, 구체 라이선스 본 조사 직접 확인 not found | 9대 서버 풍동 실험; 공냉 5조건(흡입 25–45°C, 차압 2–10 kPa), 혼합 냉각 3조건(25/35/45°C); 100%→idle 부하, 5분 전력·온도·기류·압력·습도 및 액냉 자료 | 냉각 방식에 따른 열 경계 분리 검증. 풍동이지 클린룸 공간 매핑이 아니며 위치별 RH 열 존재는 파일 검사 필요. |
| 중국 온실 Shi et al. (2026), Sensors | https://doi.org/10.3390/s26206391 ; https://www.mdpi.com/1424-8220/26/20/6391 | 22개 유효 T/RH 쌍, 전체 센서 보류, 28일 보류 | 방법·공개 집계 결과 검토 가능. 원시 계측·현장 메타데이터 비공개; 요청으로 일부 자료 제공. 직접 수치 재현 not found. |
| 두 유럽 센터 논문 Sarikaya et al. (2025), Scientific Reports | https://doi.org/10.1038/s41598-025-11048-0 | 흡입구와 주변 공간의 온도/풍속, 전력 및 CFD 비교 | Fig.7 공간 검증 근거. 논문은 데이터 일부를 본문/요청 제공한다고 명시. Zenodo의 후속 기록과 동일한 모든 시험인지 확인 필요. |

라이선스 CC BY 4.0의 근거와 조건: https://creativecommons.org/licenses/by/4.0/ . 공개 논문 접근과 원시 자료의 재배포 권리를 구분한다. 이용권이 미확인된 자료는 원본을 프로젝트에 재배포하지 않는다.

위 자료 중 반도체 가동 클린룸에서 룸 센서와 독립된 장비 작업점의 동시 T/RH, 설치 높이·열원·공기유량·서비스 및 시설 전력까지 모두 연결한 공개 검증 자료: **not found**. 다점 RH의 추적성 교정, 실제 장비 작업점의 응답 시간 및 공정 허용범위와 결합한 공개 원자료도 **not found**.

이번 조사에서는 저장소 레코드와 논문의 데이터 구조를 확인했지만, 로컬 실행 환경에서 Mendeley 다운로드 API DNS 해석이 실패해 CSV를 다운로드하지 못했다. Zenodo 파일도 내려받아 검사하지 않았다. 따라서 실제 데이터 파일 해시, 유효 샘플 수, 원자료 재계산 결과 및 정확한 열 이름은 not found. 공개 자료가 존재한다는 사실과 실행 완료를 분리한다.

## 7. (e) 재현 가능한 비교 — 기준판, 보류 사례, 실패 조건

### 7.1 실데이터 비교 계획 A: 남아공 온실

다음은 C104에 추가할 실제 자료용 실험 계획으로 **미실행**이다. 출처 및 데이터 구조: Hull et al. https://doi.org/10.1016/j.dib.2023.109633 ; https://data.mendeley.com/datasets/54htxm94bv/1 .

1. 원 논문에 대응하는 v1의 Full Data Set.csv를 다운로드하고 SHA-256과 파일 크기·헤더·시간대·날짜 형식·결측·중복을 보존한다. v2를 쓰면 별 실험 ID를 부여한다.
2. 중앙 T/RH는 운영 중 입력, 앞/뒤는 숨긴 평가 관측으로 지정한다. 5분 구간의 종료 시점에 판단한다고 가정한다. fan/wet wall 상태의 정확한 타임스탬프 의미가 미확인일 경우 직전 5분 상태만 이용한다.
3. 서로 다른 전체 날짜를 시간 순으로 60/20/20% 훈련/개발/최종에 배분한다(본 제안, 저자의 train/test 분할이 아님). 최종에는 대상 관측을 입력으로 전달하지 않는다. 보정 자료를 갖고 있는 기존 장비의 시간 전이 시험과 완전 신규 장비의 whole-sensor holdout 시험을 따로 표시한다.
4. 중앙값 그대로 B0, 훈련에서 대상-중앙 차의 중앙값을 더하는 B1, 직전 상태별 편향 및 중앙의 과거 변화량으로 회귀하는 M을 같은 시간 행에서 비교한다. 개발자료에서 상태별 오류와 누락을 확인하되 최종 결과로 모델을 다시 고르지 않는다.
5. 예시 임계값은 T>30°C와 RH>80%RH(온실 제어의 온도 기준을 참고한 연구용 경계; RH 값은 이번 비교에서 임의 선택한 수치, 제조/농업 합격값 아님). 사건이 없으면 NA. B1/M이 해당 위치 사전 매핑을 이용하므로 신규 장비 무계측 성능으로 부르지 않는다.
6. 결측/불규칙 간격은 보간하지 않고 유효 N과 기간을 따로 보고한다. 원자료가 5분 집계이므로 5분 미만 지연의 식별 불가. 데이터 누락·일 경계·보류 경계에서 교차시각을 억지로 연결하지 않는다.

아래 예시 Python은 데이터의 열 이름/날짜 형식을 실제 파일로 확인한 후 CSV를 표준 9열로 정규화하여 실행하는 핵심 코드다. 원본의 서술된 열 순서를 이용하되 헤더를 확인하지 않고 임의로 덮어쓰지 않는다. 파일 형식 가정이 틀리면 중단하고 명시적으로 대응표를 만든다.

~~~python
# Python 3 + numpy + pandas. v1 원시 CSV는 수동 다운로드, 변환 로그 저장.
# Normalized.csv: timestamp, T_front, RH_front, T_mid, RH_mid,
#                 T_back, RH_back, fan, ... (timestamp는 ISO 8601)
import hashlib
import numpy as np
import pandas as pd
from pathlib import Path

p = Path("Normalized.csv")
print("sha256 normalized", hashlib.sha256(p.read_bytes()).hexdigest())
cols = ["timestamp","T_front","RH_front","T_mid","RH_mid",
        "T_back","RH_back","fan"]
d = pd.read_csv(p)
assert set(cols).issubset(d.columns)
d = d[cols].copy()
d["t"] = pd.to_datetime(d.timestamp, errors="raise")
assert not d.t.duplicated().any(), "resolve duplicates before analysis"
d = d.sort_values("t").set_index("t")
for c in cols[1:]:
    d[c] = pd.to_numeric(d[c], errors="coerce")
d.loc[~d.fan.isin([0,1]),"fan"] = np.nan
for c in ["RH_front","RH_mid","RH_back"]:
    d.loc[~d[c].between(0,100),c] = np.nan
dates = d.index.normalize().unique()
a, b = int(len(dates)*.6), int(len(dates)*.8)
assert 0 < a < b < len(dates)
d["fold"] = np.select([d.index.normalize().isin(dates[:a]),
                        d.index.normalize().isin(dates[a:b])],
                       ["train","dev"], default="test")
gap = d.index.to_series().diff() == pd.Timedelta(minutes=5)
same_fold = d.fold.eq(d.fold.shift())
ok = gap & same_fold
d["fan_prev"] = d.fan.shift().where(ok)
for v in ["T","RH"]:
    d[f"{v}_delta_mid"] = d[f"{v}_mid"].diff().where(ok)

def scores(z, y, upper):
    err = y-z
    ref, pred = z>upper, y>upper
    fn, fp = np.sum(ref & ~pred), np.sum(~ref & pred)
    return dict(N=len(z), bias=float(err.mean()),
                MAE=float(abs(err).mean()),
                FN=(int(fn),int(ref.sum())),
                FP=(int(fp),int((~ref).sum())),
                mismatch=(int((ref!=pred).sum()),len(z)))

for target in ("front","back"):
    for v, lim in [("T",30.),("RH",80.)]:
        cols2 = [f"{v}_{target}",f"{v}_mid","fan_prev",f"{v}_delta_mid"]
        use = d[cols2+["fold"]].dropna()
        tr = use[use.fold=="train"]
        assert len(tr)>3
        def design(u):
            return np.column_stack([np.ones(len(u)),u.fan_prev,
                                     u[f"{v}_delta_mid"]])
        delta = tr[cols2[0]]-tr[cols2[1]]
        off = float(delta.median())
        D = design(tr)
        if np.linalg.matrix_rank(D) < D.shape[1]:
            print(target,v,"M not identifiable; not found")
            continue
        beta = np.linalg.lstsq(D,delta,rcond=None)[0]
        for fold in ("dev","test"):
            te = use[use.fold==fold]
            if not len(te):
                print(target,v,fold,"NA")
                continue
            mid, ref = te[cols2[1]].to_numpy(),te[cols2[0]].to_numpy()
            for name,y in [("B0",mid),("B1",mid+off),
                           ("M",mid+design(te)@beta)]:
                if v=="RH":
                    y = np.clip(y,0,100)
                print(target,v,fold,name,scores(ref,y,lim))
                # onset: require a contiguous preceding normal valid sample
                # within the same held-out block. Compare one-to-one
                # matched events and keep missing events separately (§7.2).
                prev_ok = te.index.to_series().diff().eq(
                    pd.Timedelta(minutes=5)).to_numpy()
                def onset(q):
                    mask = q>lim
                    return te.index[prev_ok & mask &
                                    ~np.r_[False,mask[:-1]]]
                print("ref_onsets",onset(ref).tolist(),
                      "model_onsets",onset(y).tolist())
~~~

이 코드는 시간별 paired 지표와 교차 후보 시각을 출력한다. 최종 사건 매칭은 아래의 사전 규칙대로 수행한다. 결측으로 시작/끝을 확인할 수 없는 사건은 별도 censored 범주다. 임계값 민감도를 시험할 경우 최종 공개 전에 별도 개발 기준을 봉인한다. 결론 수치: **not found (파일 미확보)**. 코드는 실데이터 실행에 따른 스키마 수정이 필요할 수 있는 재현 절차이지 실행 완료된 결과가 아니다.

### 7.2 지표 및 사전 매칭 규칙

[제안] 예측값-참조값 순서로 $e_{ik}=\hat X_{ik}-X_{ik}$, $N_i$는 같은 시각에 양쪽이 유효한 표본 수.

$$b_i=\frac{\sum_k e_{ik}}{N_i},\quad MAE_i=\frac{\sum_k|e_{ik}|}{N_i},\quad RMSE_i=\sqrt{\frac{\sum_k e_{ik}^2}{N_i}}.$$

모두 T이면 K, RH이면 pp. lag는 사건별 $\ell_j=t^{pred}_j-t^{ref}_j$ [s], 양수이면 늦음, 음수이면 조기 경보. 같은 이벤트의 진입을 비교할 때 겹치는 위반 구간을 우선 매칭하고, 사전에 지정한 창 $W_{match}$ [s] 안에서 onset 거리가 최소인 일대일 쌍을 정한다. 동률·겹침·중복·경계 절단 처리 규칙도 봉인한다. 매칭되지 않은 참 사건은 누락, 모델 사건은 오경보로 보고하며 lag를 0으로 넣지 않는다. 평균/중앙값뿐 아니라 절대 lag 상위분위수, 늦은 진입과 이른 종료를 구분한다.

$$FNR=\frac{FN}{TP+FN},\quad FPR=\frac{FP}{TN+FP},\quad TCE=\frac{FN+FP}{TP+FN+FP+TN}.$$

TP/FN/FP/TN은 유효 동시 시간표본의 상태 판정 수, 분모는 각각 참 위반, 참 정상, 전체 동시 유효 표본. 불균일 시간일 경우 지속시간 가중치를 적용하고 사건 단위 탐지율을 따로 계산한다. 평균 MAE에 더하여 아래 합성 사례와 Shi 등의 연구가 동기를 제공하는 위험별 recall $TP/(TP+FN)$, 누락 노출 [s]을 필수 지표로 둔다. https://doi.org/10.3390/s26206391 .

### 7.3 직접 실행한 합성 보류 시험 B: 균형 센서와 지연, 그리고 관측 불능

이웃 분야의 교훈(위치 역할, 전체 이벤트, 지연 및 위험 판정)을 확인하는 새로운 작은 시험이다. 기존 보고서의 열원 RC 예제를 재사용하지 않는다. 모든 숫자는 **본 보고서에서 만든 합성 관측 입력**이며 물리계수·공정 허용 한계나 현장 분포가 아니다. RH의 변화는 T만의 함수라는 가정 없이 습기원까지 포함할 수 있는 독립 관측열로 구성했다. 이는 열수분 보존 검증이 아니라 관측 알고리즘 단위 시험이다.

조건: 룸 센서는 23°C, 45%RH 고정. 같은 높이의 근접 센서에서 관측한 편차 p를 입력으로 사용한다. 대상 장비 위치는 별도 기준 센서 z로만 평가한다. 매핑 훈련에서 T 이득 0.8, RH 이득 0.7 및 1스텝 전달 지연이 확인됐다고 가상 설정한다(계수는 훈련 추정값을 가장하지 않고 고정한 합성 가정). 보류 케이스는 별개의 10시점 사건, $\Delta t=60$ s, 임계값 T>23.7°C, RH<43%RH. 후보는 B0 룸 값, B2 룸+근접센서의 정적 보정, M 룸+1스텝 과거 근접센서 보정. 60초 해상도보다 세밀한 lag를 주장하지 않는다.

~~~python
import numpy as np
pT=np.array([0,0,.6,1.2,1.2,1,.6,.2,0,0])
zT=np.array([0,0,0,.5,1,1,.8,.5,.1,0])
pH=np.array([0,0,-1,-3,-4,-3,-2,-1,0,0])
zH=np.array([0,0,0,-1,-2.6,-3,-2.5,-1.2,-.4,0])
for v,p,z,g,limit,sign in [
    ("T",pT,zT,.8,.7,1),("RH",pH,zH,.7,-2,-1)]:
    for tag,y in [("B0",np.zeros(10)),("B2",g*p),
                  ("M",g*np.r_[0,p[:-1]])]:
        a=sign*(z-limit)>0; b=sign*(y-limit)>0
        e=y-z
        onset=lambda q: 60*np.flatnonzero(q & ~np.r_[False,q[:-1]])
        print(v,tag,round(e.mean(),3),round(abs(e).mean(),3),
              (sum(a&~b),sum(a)),(sum(~a&b),sum(~a)),
              (sum(a!=b),len(a)),onset(a),onset(b))
~~~

직접 실행 결과(본 채팅 Python, 편차 단위 T[K], RH[pp]):

| 변수 | 모델 | Bias | MAE | FN/참 위반 | FP/참 정상 | TCE | 참/예측 onset [s] | lag [s] |
|---|---|---:|---:|---:|---:|---:|---|---|
| T | B0 | −0.390 | 0.390 | 3/3 | 0/7 | 3/10 | 240/없음 | NA |
| T | B2 | −0.006 | 0.194 | 1/3 | 1/7 | 2/10 | 240/180 | −60 |
| T | M | −0.006 | 0.018 | 0/3 | 0/7 | 0/10 | 240/240 | 0 |
| RH | B0 | +1.070 | 1.070 | 3/3 | 0/7 | 3/10 | 240/없음 | NA |
| RH | B2 | +0.090 | 0.490 | 1/3 | 1/7 | 2/10 | 240/180 | −60 |
| RH | M | +0.090 | 0.190 | 0/3 | 0/7 | 0/10 | 240/240 | 0 |

가상 온도 한계와 코드의 편차 한계는 같은 뜻이다. 이 비교에서 B2와 M은 평균편향이 동일하지만 진입 시각과 누락이 다르다. 따라서 편향만 최소화하는 모델은 대표성 검증에 충분하지 않다는 구성적 예다. 실제 데이터에서 동일한 개선이 나올 것이라는 주장이 아니다. 참 사건은 변수마다 한 개뿐이고, 신뢰구간 추정은 하지 않았다.

보류 케이스 C는 관측 불능을 논리적으로 반증한다. B 케이스와 같은 T/RH 기준열을 대상 장비의 차단된 국소 열/습기원으로 발생시키되, 룸과 근접 센서 입력 p를 모두 0으로 놓는다. 그러면 위 고정 후보 M과 B2는 모두 B0와 같은 출력을 내므로 각 변수의 참 위반 3/3을 놓친다(위 식에서 직접 도출; 추가 별도 실행은 하지 않았다). 즉 두 개의 가능한 세계에서 입력이 동일하고 실제 국소 상태는 다르면, 해당 입력만으로 두 세계를 구별할 수 없다. 추가 센서, 알려진 외란 또는 신뢰할 수 있는 물리 경계가 필요하다. 이 반증은 실데이터 증거가 아니라 관측 가능성의 단순 구성 사례다.

### 7.4 실제 보류 실험과 탈락 조건

| 보류 실험 | 성공의 정의 | 무엇이 반증되는가 |
|---|---|---|
| 같은 공간, 다른 날짜의 열원 시작/정지 | 편향, MAE, onset lag, 누락 노출 및 최악 장비 한계가 절대 계약과 기준 대비 조건 만족 | 정적 보정의 운전 전이 |
| 동일 부하, 다른 높이/흡입구/장애물 | 기준계가 관측한 차이를 예측하고 심각한 국소 사건 누락 없음 | 단일 높이 대표성 또는 등방 거리 보간 |
| whole-sensor holdout | 해당 센서의 전체 관측을 추론에서 숨겨도 계약 유지, 미지원은 기권 | 센서 축소 및 장애 내성 |
| 새로운 열원·급배기 모드 | 외삽인지 판별하고 불확실하면 자동 판정 보류 | 무제한 일반화 |
| 동일 생산 수요로 시설 제어 변경 | 실제 시설 에너지 감소와 국소 서비스 유지가 동시 관측 | 에너지 절감으로 국소 정확도를 대체하는 주장 |

[제안] 절대 한계 $B_{\max},E_{\max},L_{\max},FNR_{\max},D_{\max}$ 및 기준판 대비 마진은 공정 소유자가 미리 확정한다. 하나라도 어기면 그 상태·위치의 대표성 채택을 거부한다. 기준계 불확도가 허용 폭에 비해 충분히 작지 않으면 합격이 아니라 미확정이다. 임계 초과가 전혀 없으면 위험 판정 성공의 증거가 아니다. 고장·날짜·사건 단위로 쌍을 이루어 집계하고 일별/사건별 블록 부트스트랩을 사용한다. 날짜가 매우 적거나 특정 희귀 사건을 관측하지 못했다면 수치가 좋아도 그 사건의 정확도를 주장하지 않는다. 최종 자료의 수치를 보고 마진을 바꾸지 않는다. 근거: https://doi.org/10.3390/s26206391 ; https://doi.org/10.1111/2041-210X.13650 ; https://doi.org/10.1016/j.ecolmodel.2021.109692 .

## 8. 시설 공급·국소 공정·에너지: 데이터센터의 계량 방식을 이전

[확립/관행] European Commission, Delegated Regulation (EU) 2024/1364, Annex II–III은 대상 데이터센터의 총 에너지와 IT 장비 에너지를 구분된 경계에서 측정하고 PUE를 정의한다. 시설 총 에너지 $E_{DC}$와 IT 에너지 $E_{IT}$ [kWh]에 대해

$$PUE=E_{DC}/E_{IT}.$$

분모·측정 위치·보고 기간을 함께 정의해야 하는 무차원 지표다. 규정상 공개 데이터베이스는 집계 수준의 정보 제공 구조이며, 개별 시설의 민감한 자료와 동일하지 않다. https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj . 제조공장에서는 PUE라는 명칭과 법적 의무를 그대로 도입하지 않는다.

[제안] 이웃 산업의 계량 구조를 다음의 세 경계로 일반화한다.

| 계량 경계 | 독립 실측 입력 | 지표 |
|---|---|---|
| 장비 수요/공정 | 장비 가동 상태, 전력, 실제 공기/냉각수/배기 열량 | 공정 열수요, 국소 노출, 장비별 사용량 |
| 시설이 전달한 서비스 | 공급/리턴 풍량·습공기 상태, 냉각수 유량·온도차, 응축수 | 실제 전달 냉각/제습, 장비 국소 위반 |
| 시설 에너지 | 공조 전력계 및 기타 에너지 유입, 공유 설비 경계 | 공조 kWh, 시설 kWh, 생산량 정규화 |

동일한 물리 경계·기간에서 공기 현열 전달을 근사할 때 $\dot Q=\dot m c_p(T_{\rm return}-T_{\rm supply})$ [W], $\dot m$ [kg/s], $c_p$ [J/(kg K)]. 습기 전달/제거가 유의하면 습공기 비엔탈피를 사용해 $\dot Q=\dot m_{da}(h_{\rm return}-h_{\rm supply})$ [W], $h$ [J/kg_dry_air]. 국소 물리 수지와 시설 계측을 연결하는 기초 식이며, 기존 보고서의 열·수분 수지를 참고한다. 출처: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C104/webgpt.md ; 데이터센터의 흡입/배기·공급/반환 계측 사례 https://doi.org/10.1038/s41598-025-11048-0 ; https://doi.org/10.5281/zenodo.22797095 .

$$E_{\rm HVAC}=\frac{\sum_k P_{{\rm HVAC},k}\Delta t_k}{3.6\times10^6}\quad[\mathrm{kWh}],\qquad
I_E=\frac{E_{\rm HVAC}}{N_{\rm good}}\quad[\mathrm{kWh/good\ wafer}].$$

$P$ [W], $\Delta t$ [s], $N_{\rm good}$는 동일 시간·경계에서 정의한 양품 웨이퍼 수, 0일 때는 NA. 열 서비스 kWh와 전력 kWh는 별도 계량한다. 여러 장비가 시설을 공유할 때의 장비별 배부는 추정 장부로 표시하며 직접 계측과 구별한다. 비용배부가 합산 일치해도 장비별 물리 서비스의 대표성을 입증하지 않는다. [제안; 계측 경계 근거 https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj ; 부하–공급–전력 데이터 https://doi.org/10.5281/zenodo.22797095]

[제안] 에너지 최적화는 다음처럼 공정 안전을 제약으로 둔다.

$\min_{u_{0:H-1}}\sum_{k=0}^{H-1}\frac{P_{\rm HVAC}(u_k,x_k)\Delta t_k}{3.6\times10^6}\quad[\mathrm{kWh}].$

 $H$는 예측 스텝 수, $u$는 시설 조작값, $x$는 물리 상태. 각 중요 작업점에서 $L_i\le\hat X_{ik}-q_{ik}$ 및 $\hat X_{ik}+q_{ik}\le U_i$를 제약한다. $q_{ik}$ [K 또는 pp]는 보류 자료로 교정한 오차 여유이며, 적용 가능 영역 밖에서는 자동 허용하지 않는다. 미래 공정 수요는 의사결정 시 알 수 있는 일정/시나리오를 사용한다. 후보 정책은 동일 생산 수요와 상태에서 실제 전력 및 국소 제약을 비교한다. 전역 확률 보장이나 개별 공정 안전을 이 식만으로 주장하지 않는다. 수치 최적화와 KPI 절충의 근거: https://doi.org/10.1038/s41598-025-11048-0 ; https://doi.org/10.1016/j.measurement.2021.110370 ; 적용 범위 https://doi.org/10.1111/2041-210X.13650 .

## 9. 적용 순서 — 기존 연구 라이브러리에 추가할 최소 기능

[제안] 단계 A는 기존 모델의 재현성을 확보한 다음 B–D의 증거가 있을 때만 다음 단계 검증 표지를 부여한다. 아래 상태명·순서는 이번 연구의 설계 선택이다.

| 단계 | 추가 기능 | 합격 증거 |
|---|---|---|
| A: benchmark_ready | 공개 온실 CSV용 입력 어댑터, data version/hash, 관측 지연 및 threshold scoring | 동일 입력 재실행 일치, 기본·동적 후보 결과, 시간 분할·보류 로그 |
| B: thermal_surrogate_validated | AAU 공개 온도/풍속/전력과 CAD 좌표 연결, 부하별 공간 보류, 단순 회귀/POD 비교 | 공개 서버실의 장비·룸 위치별 오차; RH는 검증 안 됨 |
| C: local_representativeness_verified | 실제 공장 동시 기준계; 센서 풍속별 응답; whole-tool/day/state holdout; 위험 기반 점 배치 | 공정 소유자 계약의 편향·누락·lag 및 기준계 불확도 만족 |
| D: facility_control_validated | 부하·전달 서비스·시설 에너지 계량, 동일 수요에서 제어 A/B | 실제 시설 에너지와 장비별 서비스의 동시 검증 |

권고의 근거: https://doi.org/10.1016/j.dib.2023.109633 ; https://doi.org/10.5281/zenodo.21262042 ; https://doi.org/10.3390/s26206391 ; https://doi.org/10.1002/qj.4996 ; https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj .

기존 센서 객체에 position_role(룸/급기/환류/장비 흡입/작업면/배기), mounting_height_m, local_air_speed, response_model_id, acquisition_window_s, event_time/receive_time, calibration_uncertainty, train_case_ids, support_domain, dropout_case, reference_pair_id를 추가할 수 있다. 예측 출력은 local_estimate와 observation, in_support, decision_validity, missed_event_metrics를 구별한다. 상태 복원 시 센서 필터 상태·시간 이력·모드·계수 버전·입력 가용성도 함께 보존한다. 이 스키마는 제안으로 표준이 아니다. 뒷받침: https://doi.org/10.1002/qj.4996 ; https://doi.org/10.1111/2041-210X.13650 ; https://doi.org/10.3390/s26206391 .

## 10. 어디까지 이전할 수 있고, 어디서 멈춰야 하는가

- [확립/관행] 인접 산업에서 장비 흡입/제품 보관 위치와 시설 제어 상태를 별도로 검증하는 방법, 위험 기반 매핑, 동일 위치의 독립 계측, 분리된 에너지 계량의 근거를 확인했다. https://doi.org/10.1038/s41598-025-11048-0 ; https://www.who.int/publications/i/item/9789240042773 ; https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj .
- [실측] 2025년 데이터센터의 공간 온도/기류 및 2025년 기상 온도계 풍속별 응답, 2026년 온실 센서 손실 분석은 각 조건에서만 유효하다. https://doi.org/10.1038/s41598-025-11048-0 ; https://doi.org/10.1002/qj.4996 ; https://doi.org/10.3390/s26206391 .
- [논쟁/미확인] 지도 모집단 정확도와 공간 외삽을 같은 CV 수치로 평가하는 방식, 보편적 최적 센서 수, 산업별 상이한 열원/습기원에도 동일 보정계수가 성립한다는 가정은 채택하지 않는다. https://doi.org/10.1016/j.ecolmodel.2021.109692 ; https://doi.org/10.1111/2041-210X.13650 .
- [not found] 실제 가동 반도체 클린룸의 공개 룸–툴 독립 쌍 T/RH + 장비 열/수분수요 + 시설 전달 서비스 + 전력 자료, 검증된 범용 보정계수, 공정별 허용 편향/lag, 실제 원자료를 본 조사에서 재계산한 수치. 2026년 온실 희소 계측 연구의 원시 공개 자료 및 독립 복제도 not found.
- 한계: 검색은 2021–2026년 연구를 우선했고 관련 표준·방법론은 이전 자료도 포함했다. 데이터센터 본문 및 Mendeley 공식 레코드·WHO 공식 페이지 등을 직접 열람했다. 일부 Wiley/Elsevier/MDPI/PMC/Zenodo의 직접 열람은 접근 제한·캐시 오류·인증 화면으로 실패해 공개 색인에서 확인된 초록·발췌만 사용했다. DOE 기술문서의 텍스트는 확인했으나 p.15 화면 캡처 요청은 실패했다. 유료 표준 전문은 읽지 못했다. CSV 다운로드 DNS 실패와 대용량 자료 미다운로드로 실측 재실행은 하지 못했다. 7.3 합성 보류 사례만 직접 실행했으며 7.1 실데이터 코드와 7.4 현장 계약은 제안이다. 임계값, 시간 분할, 합성 계수 및 모델 구조는 명시적인 가상 설계 선택이며 공정 소유자가 승인한 값이 아니다.
- 결론: **외부 산업의 자료는 관측 모듈·검증 프로토콜을 강화한다. 실제 가동 클린룸의 국소 대표성 판정은 별도 실측이 확보되기 전 pending으로 유지한다.**

## 11. 이 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | C104 변경 권고 | 출처 URL / 채택 조건 |
|---|---|---|
| C104-A01 | 고정 센서 이전에 높이·열원·기류 역할별 밀집 매핑, 시설 변경 후 재매핑 | https://www.who.int/publications/i/item/9789240042773 ; https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52013XC1123%2801%29 ; 실제 공정 노출 위치 우선 |
| C104-A02 | 공간 평균이 아니라 장비 흡입/작업점의 상·하한 위반 및 최악점도 평가 | https://datacenters.lbl.gov/sites/default/files/DOE%20AM%20Tool--Eng%20Reference%20v2.1%20%2812-3-2021%29.pdf ; https://doi.org/10.1038/s41598-025-11048-0 ; IT 한계값 복사 금지 |
| C104-A03 | 중앙–국소 T/RH와 제어 상태를 공개 온실 자료로 비교 | https://doi.org/10.1016/j.dib.2023.109633 ; https://doi.org/10.17632/54htxm94bv.1 ; 현장 검증 아닌 알고리즘 시험 |
| C104-A04 | 전체 센서 보류, 높이/방향 균형, 위험별 recall·누락 노출로 센서 축소 평가 | https://doi.org/10.3390/s26206391 ; 6개라는 숫자는 이식 금지 |
| C104-A05 | 설치 풍속별 응답, 로거 평균·공간 지연·통신 지연 분리 | https://doi.org/10.1002/qj.4996 ; 실장 상태 동특성 독립 시험 |
| C104-A06 | 센서 배치 비용–오차–누락–지연의 다목적 최적화, POD와 단순 기준판 비교 | https://doi.org/10.1016/j.measurement.2021.110370 ; https://doi.org/10.1016/j.enbuild.2023.113493 ; https://doi.org/10.1016/j.enbuild.2024.115078 ; 실제 보류 시험 |
| C104-A07 | AOA 및 미지원 조건 기권, 현재 공간 정확도와 신규 환경 일반화의 분리 | https://doi.org/10.1111/2041-210X.13650 ; https://doi.org/10.1016/j.ecolmodel.2021.109692 ; 별도 모집단과 분할 명시 |
| C104-A08 | 데이터센터 공개자료로 장비 부하–국소 온도–기류 및 시설 서비스/전력 연계 | https://doi.org/10.5281/zenodo.21262042 ; https://doi.org/10.5281/zenodo.22797095 ; 공개 파일·권리·측점·단위 확인 후 실행 |
| C104-A09 | 국소 공정 수요와 공유 유틸리티 공급/전력 별도 장부, 서비스 만족 하에서 에너지 최적화 | https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj ; https://doi.org/10.5281/zenodo.23237930 ; 공정·시설 경계와 기간 고정 |
| C104-A10 | 등수분 가정은 독립 측정으로 확인한 경우만 다점 T와 단일 수분 상태에 사용 | https://webstore.iec.ch/en/publication/29226 ; https://www.iteh.fr/catalog/standards/iec/f2b4fb80-dc1c-4ba0-aee6-7c01948771c0/iec-60068-3-6-2018 ; 국소 습기원 조건 검증 |
| C104-A11 | 독립 장비·날짜·운전상태 보류에서 bias/lag/threshold error 중 하나라도 계약 실패 시 채택 거부 | https://doi.org/10.3390/s26206391 ; https://doi.org/10.1111/2041-210X.13650 ; 가동 클린룸 자료 not found, 합성 시험은 코드 회귀용 |
