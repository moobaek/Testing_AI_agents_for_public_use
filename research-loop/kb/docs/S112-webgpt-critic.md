---
id: S112-webgpt-critic
question_id: S112
domain: semiconductor-processes
source: webgpt-critic
title: 뒷면 연삭의 두께 편차와 냉각수 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_BACKGRIND 행의 공정 모델·실측 연결 한계
---
# S112 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 백그라인딩 최종 두께 편차 축약 모델 — 반증 중심 검토

조사일: 2026-11-29. 대상: 제조 시뮬레이터 및 공통 물리 엔진의 독립 검증 라이브러리.

## 0. 판정 요약: 예측 모델은 반증 가능하게 만들되, 아직 정확도 승인은 하지 않는다

기존 일반 조사 S112/webgpt.md의 기하학적 포락면 + 탄성 지연 + 스파크아웃 + 별도 SSD 상태 구성은 출발점으로 타당하다. 이번 보고서는 그 내용을 반복하지 않고 그 구성으로는 설명하지 못하거나 잘못 판단할 수 있는 결과를 집중적으로 검토한다. 기존 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S112/webgpt.md (master에서 GitHub 플러그인으로 읽음).

| 검증할 가정 | 반대 증거 또는 반례 | 변경 판정 |
|---|---|---|
| 실제 연삭면은 기하학 포락면만으로 결정된다 | 연삭흔 사이 잔류 높이로 특히 외곽에서 기하 예측 편차 발생. https://doi.org/10.1016/j.jmatprotec.2021.117390 | 기하 이외의 잔류 높이 및 독립 외주 오차를 검사 |
| 한 번 정한 강성/제거율로 전 공정을 설명한다 | 접촉 강성과 절삭 경로 밀도를 생략한 기하 모델의 한계. https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; 같은 조건에서 힘이 누적 상승 후 급감하는 실험. https://doi.org/10.1016/S0890-6955(00)00101-2 | 휠 상태·지지 조건 및 접촉 범위를 바꾸는 외삽 금지 |
| 이송을 낮추고 힘을 낮추면 품질이 언제나 좋아진다 | 1999년 요인실험에서 회전수/이송의 SSD 유의 효과 미검출; 2020년 동일 입자 절삭 깊이 실험에서 힘-건전성 단순 양의 상관 부정; 2025년 국내 실험에서는 500 µm 조건에서 높은 feed가 표면 품질에 유리. https://doi.org/10.1016/S0890-6955(98)00079-0 ; https://doi.org/10.1007/s40436-020-00291-5 ; https://doi.org/10.9725/kts.2025.41.6.288 | 전역 단조 관계 삭제. 모드별 인과 시험 |
| 스파크아웃이 길면 손상이 반드시 줄어든다 | 같은 SSD 깊이에서 거칠기만 달라지는 스파크아웃 비교. https://doi.org/10.1016/j.mssp.2022.106570 | 두께/거칠기/균열·전위/비정질층을 따로 평가 |
| 형상이 잘 맞는다고 1 µm 이내 정확도를 인정한다 | 외주 링 보존 연삭의 공개 상대 두께 형상 실험 최대 오차 4 µm, 대부분 2 µm 미만이라고 저자가 보고. https://doi.org/10.1177/16878140211050488 | 제품 용도에 따른 오차 계약으로 재판정 |
| 양품 TTV이면 파손도 적다 | 칩핑은 임계 두께, 입도, 이송, 모드에 따라 나타나며 파손으로 이어짐. https://doi.org/10.1016/j.ijmachtools.2012.08.002 | 온전한 웨이퍼의 TTV만 집계하면 실패를 숨김. 파손 별도 상태 |

**결론:** 독립 보존 관계와 수치 재현성은 지금 구현할 수 있다. 그러나 실제 장비의 절대 두께, TTV, 손상에 대한 독립 계수, 입력 전 이력, 결과 맵, 불확도, 블라인드 판정이 일치하는 공개 데이터는 이번 조사에서도 not found이다. 축약 모델은 검증 후보로 채택하되, 물리 정확도 승인 및 실제 레시피 추천은 보류한다. 오차가 큰 상태를 그럴듯한 추가 계수로 가려서는 안 된다.

### 0.1 근거 수준·조사 방법·가정

- [확립/조건부 실증]: 해당 실험에서 관찰된 결과 또는 수학적 정의. 다른 장비까지 입증됐다는 의미가 아니다.
- [무효 결과]: 해당 시험의 검정력·범위 안에서 차이 미검출 또는 영향이 작음. 동등성을 입증한 것은 아니다.
- [논쟁/제한]: 관측과 설명이 일치하지 않거나 다른 조건에서 방향이 달라짐. 저자의 기전 해석과 실험값을 구별한다.
- [관행/제안]: 계측/데이터 계약, 수정 모델, 판단 방식은 본 보고서의 공학적 제안이다. 아래 모든 유도식은 명시된 전제를 갖는다.
- not found: 이번 검색 및 직접 열람 범위에서 찾거나 확인하지 못했다는 뜻이다. 논문의 부재나 수치 0을 뜻하지 않는다.

검색은 일반 웹 검색으로 직접 진행했다. 영문 및 국내 자료, 출판사 공개 본문, 대학 공개 저자 PDF, 학회 색인, 제조사 센서 사양을 비교했다. 기존 보고서의 인용 문헌은 필요한 기준식의 비교나 표준에만 재사용했고, 신규 근거를 우선했다. 검색어: wafer grinding residual height model discrepancy; wafer grinding null results factorial crack depth; wafer grinding coolant nozzle wheel force self dressing; wafer shape stiffness cutting path density; BGWOR thickness model error; silicon grinding speed same grain depth of cut; ultra-thin wafer grinding feed rate damage; polarized laser scattering detection sensitivity; edge chipping critical thickness. 일부 Elsevier/IOP 전문 열람은 403/429/robots 차단, Pei(1999)의 전사본 직접 열기는 cache miss였다. 이 경우 출판사 색인·공개 검색 결과의 원문 발췌만 활용하고 그 한계를 표시했다. Yin(2022) 대학 PDF는 본문 텍스트가 열렸지만 페이지 이미지 요청은 cache miss였다. 따라서 이미지의 정밀 좌표 digitization은 수행하지 않았다. 유료 표준 전문 및 실험실 원시 CSV는 구입/요청하지 않았다.

가정: 평면 단결정 Si 웨이퍼의 회전 인피드 백그라인딩을 기본 대상으로 한다. 척/테이프/캐리어/외주 링 유무는 모델 경계에 기록한다. 가공 후 건조·안정화 및 지정 지지 상태에서 Si 자체 두께를 비교한다. SOI, 범프, TSV, 링 유지, 후속 CMP·식각은 별도의 적용 영역이다. 특정 장비의 안전한 속도·유량·하중·최종 두께가 주어지지 않았으므로 본 보고서 실험 설계는 장비 승인 창 안에서만 실행할 제안이다.

## 1. (a) 공정 경계에서 숨겨지는 상태: 입력 로그가 곧 실제 물리량인가?

### 1.1 숫돌의 이력을 빼면 동일 레시피가 다른 공정이다

Z. J. Pei, A. Strasbaugh (2001), International Journal of Machine Tools and Manufacture 41(5), 659–672, Fine grinding of silicon wafers. https://doi.org/10.1016/S0890-6955(00)00101-2 ; https://www.sciencedirect.com/science/article/pii/S0890695500001012/pdf .

[조건부 실증] 논문 Fig. 6의 높은 휠/척 회전수 조건에서 웨이퍼를 연속 가공할수록 정상 연삭력이 점차 증가하고 약 140–180 N의 최고값에 도달한 뒤 낮아지는 주기가 반복된다. 동일 휠도 공정 조건에 따라 적합성 자체가 달라진다. 같은 논문 Fig. 8은 노즐 위치를 두 가지로 변경하고 유량 영향도 시험한다. 결합재·경도 등은 자체 드레싱에 관여한다. 확인된 것은 해당 fine-grinding 시험에서의 힘 거동이지 최종 BG 제품의 TTV 개선량이 아니다. 해당 수치의 측정 불확도 및 Fig. 6의 전체 원시 힘 시계열은 not found. 출판사 원문 PDF 직접 요청은 403으로 차단돼 색인된 섹션을 읽었다.

[반증] 누적 제거 부피가 증가하면 숫돌 상태가 단조 악화하고 항상 힘이 늘어난다고 가정한 모델은 위 주기적 관찰을 표현하지 못한다. 반대로 마모 길이만 감소량으로 저장하면 입자 파쇄 및 자체 드레싱 상태의 변화를 놓칠 수 있다. 일정 누적 부피에서 휠의 현재 힘이 같다고 가정해서도 안 된다.

Pei와 Strasbaugh(2002), International Journal of Machine Tools and Manufacture 42(3), 395–404, Fine grinding of silicon wafers: designed experiments. https://doi.org/10.1016/S0890-6955(01)00123-7 ; https://www.sciencedirect.com/science/article/pii/S0890695501001237 . 이 연구는 회전수 두 종류와 이송의 3요인 2수준 완전요인 설계로 힘, 모터 전류, 시간, 거칠기, 연삭흔 및 상호작용을 조사했다. [제안] 한 요인씩 바꿔 단조 회귀하는 것보다 최소한 상호작용을 식별할 수 있도록 교정한다. 전체 ANOVA와 수치별 효과는 이번 출판사 직접 접근 차단으로 확인하지 못함(not found).

### 1.2 계측 계약에서 추가해야 할 실패 검출 항목

다음은 기존 보고서의 센서 목록에 추가하는 [제안]이다. 센서 수치의 공통 요구 해상도는 제품 공차에서 역산하며, 특정 장비가 아래 센서를 기본 제공한다는 주장이 아니다.

| 명목 입력 | 독립 실측·추가 기록 | 모델이 오인할 수 있는 상태 | 근거 |
|---|---|---|---|
| 축 feed f_cmd [µm/s] | encoder z_enc [µm], 접촉 시작, 목표/정지 명령과 실제 정지 시각, 부하 변위와 게이지 위치 | 축 하강을 Si 제거로 등치, 유지 상태의 실제 제거 누락 | https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; https://doi.org/10.1016/j.mssp.2022.106570 |
| 숫돌/척 회전수 n_s,n_w [rpm] | 실제 회전 엔코더, 방향, 상대 위상·런아웃, 휠 유효 반경 [mm], 세그먼트 측면 형상 | 동일 rpm에서 경로 밀도·외주 잔류 높이 차이 | https://doi.org/10.1016/j.jmatprotec.2021.117390 ; https://doi.org/10.1016/j.ijmachtools.2004.09.020 |
| 휠 상태 W | mesh 및 결합재, 입자 돌출 높이 분포 [µm], 휠 면 사진/프로파일, 드레싱 후 누적 Si 제거량 [mm³], 순힘/전력 이력 | 힘 주기를 단일 마모량 또는 고정 계수로 잘못 표현 | https://doi.org/10.1016/S0890-6955(00)00101-2 ; https://doi.org/10.1016/j.mssp.2022.106570 |
| DI수 q [L/min] | 실제 분기 노즐의 유량계, 노즐 위치/방향/막힘, 입구 온도 [°C], 공급 및 배수 시각 | 총 유량 동일하지만 실제 접촉면 공급 상태가 다름 | https://doi.org/10.1016/S0890-6955(00)00101-2 |
| 척/테이프 지지 | 척 높이, 진공 상태, 테이프 로트/두께 [µm], 변형 및 복원 시험, 자유/흡착 상태 식별 | 실제 두께와 눌린 단일 표면 높이, 휠/웨이퍼 컴플라이언스 혼동 | https://doi.org/10.1177/16878140211050488 ; https://doi.org/10.1007/s11465-020-0624-0 (기존 조사) |
| 최종 측정 | 양면 Si 두께와 전면 테이프 포함 높이, 각도/반경, edge exclusion, 계측 온도, 손실·파손 ID | 평균/TTV만으로 비축대칭 결함이나 파손 누락 | https://doi.org/10.1016/j.ijmachtools.2012.08.002 ; https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning |

단위·정의 [제안]:

$$
f_{enc,k}=\frac{z_{enc,k+1}-z_{enc,k}}{\Delta t_k},\quad
v_s=\frac{2\pi (R_s/1000)n_s}{60},\quad
V_{\rm coolant}=\sum_k q_k\Delta t_k/60.
$$

z [µm]는 아래 방향 양의 실제 축 좌표, 시간 [s], f [µm/s], R_s [mm], v_s [m/s], q [L/min], V [L/wafer]. 회전수의 rpm과 rev/s를 혼용하지 않고, 속도 차분은 센서 시각 동기 후 산출한다. 유량 적분은 실제 노즐을 경유한 양이고 폐쇄 순환 계통의 신규 물 소비량이 아니다. 실제 절삭 계면에 도달하는 비율은 별도 계측 없이는 not found. 휠 및 냉각수의 조건 의존성 근거는 위 Pei(2001)이다.

공정 경계에는 세정·건조 전후, 척 이탈 및 테이프 분리 시각을 포함한다. 예측의 대상이 지지 중 인라인 관측인지 냉각 후 자유 상태의 두께 맵인지 먼저 고정한다. 두 관측을 같은 참값으로 취급할 수 있는지 검증 전에는 미확인이다. 후속 연마/식각이 있는 제품에서 최종 제품 두께를 백그라인딩만의 결과로 읽지 않는다.

## 2. (b) 축약 모델을 무너뜨리는 반례와 최소 수정식

### 2.1 기하 포락면 자체가 실제 최종 면을 결정하지 못하는 경우

Weihua Yao, Renke Kang, Xiaoguang Guo, Xianglong Zhu (2022), Journal of Materials Processing Technology 299, 117390, Effect of grinding residual height on the surface shape of ground wafer. https://doi.org/10.1016/j.jmatprotec.2021.117390 ; https://www.sciencedirect.com/science/article/pii/S0924013621003502 ; https://www.sciencedirect.com/science/article/abs/pii/S0924013621003502 .

[논쟁/제한] 이 연구는 순수 운동학 형상 예측이 실제 연삭면과 특히 외주에서 어긋난다고 지적하고 Fig. 2의 연삭 경로 밀도와 남는 높이를 모델에 도입한다. 경로의 반경 간격이 중요하다는 설명과 공정 조건/축 자세 변경에 관한 시험이 있다. 공개 섹션은 시험의 변위 센서 분해능을 0.1 µm로 명시하지만, 최종 웨이퍼 TTV 실험의 전체 점별 오차와 교정 불확도는 not found이다. 출판사 전문 열람 제한으로 세부 수식의 완전한 재구성을 하지 않았다.

Li Bo Zhou, Takahito Mitsuta, Jun Shimizu, Takuji Tajima (2009), Advanced Materials Research 76–78, 445–450, Modeling and Analysis of Effects of Machine Tool Stiffness and Cutting Path Density on Infeed Surface Grinding of Silicon Wafer. https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; https://www.scientific.net/AMR.76-78.445 . [논쟁/제한] 기존 운동학 연구의 약점을 기계 및 접촉 강성, 절삭 경로 밀도의 생략으로 지목한다. 초록까지 직접 확인; 정량 계수 및 홀드아웃 오차 not found.

추가 반례: Wangping Sun, Z. J. Pei, Graham R. Fisher (2005), International Journal of Machine Tools and Manufacture 45(6), 673–686, Fine grinding of silicon wafers: effects of chuck shape on grinding marks. https://doi.org/10.1016/j.ijmachtools.2004.09.020 . [조건부 실증/저자 모델] 휠 반경 런아웃과 세그먼트 측면이 척 형상에 따라 연삭흔을 유발할 수 있다. 모델의 특정 직선 원뿔 척 조건에서는 해당 런아웃 원인의 흔적이 사라질 수 있다. 이는 런아웃 모든 영향이나 표면 거칠기·TTV가 0이라는 뜻은 아니다. 선행 Sun, Pei, Fisher (2004), International Journal of Machine Tools and Manufacture 44, 707–716, Fine grinding of silicon wafers: a mathematical model for the wafer shape. https://doi.org/10.1016/j.ijmachtools.2004.02.012 . 이상적인 자세 일치 조건은 실제 장비에서 달성하기 어렵다고 논의한다. 두 논문 모두 403/429 제한 또는 출판사 발췌 수준.

### 2.2 외주 링의 직접 반례: 같은 자세를 맞춰도 평탄해지지 않을 수 있다

Xianglong Zhu, Weihua Yao, Xiaoguang Guo, Renke Kang, Muhammad Jawad Ahmad (2021), Advances in Mechanical Engineering 13(10), The effect of the chuck shape on the wafer topography in back grinding of wafer with outer rim. https://doi.org/10.1177/16878140211050488 ; https://journals.sagepub.com/doi/full/10.1177/16878140211050488 .

[조건부 실증/모델 결과 구분] 외주 링 보존 방식에서는 척 드레싱 휠과 제품 연삭 휠의 기하 차이로 일반 전면 연삭의 이상 조건을 그대로 이식할 수 없다. Fig. 7–9는 계산 결과로, 척 드레싱 휠 반경 변화에 대해 TTV의 방향이 각도 조합별로 달라지며 단순 단조 규칙이 아님을 보인다. Fig. 13은 별도의 세 가지 척 자세에 대한 실험 형상 비교이며 최대 편차 4 µm라는 직접적인 오차 기록이 있다. 전체 원시 맵은 not found. 외주 링 방식은 일반 백그라인딩의 무조건적 실패가 아니라 서로 다른 물리 경계의 전이 실패 사례다.

### 2.3 반증 가능한 최소 모델: 잔류 높이, 공유 컴플라이언스, 상태 마스크

아래는 선행 모델의 보존 구조를 유지하면서 누락된 현상을 반증할 수 있도록 만든 [제안]이다. 특정 논문에 아래와 같은 통합식이 실려 있다는 주장은 아니다.

$h_i$ [µm]: 공간 셀 i의 실제 Si 두께(영구 제거가 반영됨), $g_i$ [µm]: 무부하 기하 간격, $p_i$ [µm]: 해당 조건에서 미제거되는 미세 요철의 유효 높이, $v_i$ [µm/s]: 실제 제거 속도, $F_i$ [N]: 셀의 유효 정상력 기여량, $K_m$ [N/µm]: 전체 장비 루프 강성, $C_{ij}$ [µm/N]: 국소 접촉/지지 컴플라이언스 행렬, $B_i$ [N·s/µm]: 힘-속도 선형화 계수.

$$
d_i=\frac{\sum_j F_j}{K_m}+\sum_j C_{ij}F_j,
\qquad
v_i=\chi_i M_i[\,h_i-g_i-p_i-d_i\,]_+,
\qquad
F_i=F_{0,i}+B_i v_i .
$$

$\chi_i$는 가공 접촉 가능 영역에서만 1인 마스크, $M_i$ [1/s]는 비음수 유효 제거 응답률, $[x]_+=\max(0,x)$. $F_{0,i}$ [N]는 접촉 시에만 허용하는 미끄럼/문지름 힘(비접촉에서는 $F_i=0$). 영역 밖은 $\chi_i=0$이다. 모든 셀의 힘과 제거를 동시에 일관되게 풀어야 하며, 동일한 전체 힘을 모든 셀의 힘으로 중복 계상하지 않는다. $C$에 기계 강성분이 이미 포함됐다면 첫 항을 다시 더하지 않는다. 물리적 수동성 및 비음수 제거를 확인한다. 휠 마모/열변형을 포함한 실제 위치를 직접 계측했다면 $g_i$에 해당 항을 중복 추가하지 않는다.

$$
h_{i,k+1}=h_{i,k}-\int_{t_k}^{t_{k+1}}v_i(t)\,dt,\quad
\Delta V_{\rm Si,k}=10^{-3}\sum_i A_i(h_{i,k}-h_{i,k+1}) .
$$

$A_i$ [mm²], $\Delta V$ [mm³]. 원통 구간이라면 $A_i=\pi(r_i^2-r_{i-1}^2)$에서 반경은 mm, 각도 구간이라면 해당 각도 비율로 면적을 계산한다. 비접촉 시 제거 0, 음의 제거/두께 강제 스냅 금지, 파손/마스크 변경 시 제거 부피와 떨어져 나간 재료를 별도 기록한다. 근거: 보존식은 기하·차원 유도; 컴플라이언스/경로 밀도의 물리적 필요성 https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; 잔류 높이 https://doi.org/10.1016/j.jmatprotec.2021.117390 ; 영역 전이 https://doi.org/10.1177/16878140211050488 .

1차 근사로 $p_i$의 후보를 원호형 입자 흔적 사이의 기하학적 처짐으로 두는 방법을 검토한다. 인접한 흔적 중심 간격 $s_i$ [µm], 동일 원호 곡률반경 $\rho_i$ [µm]라면 이상화한 원호의 잔류 높이는

$$
p_i=\rho_i-\sqrt{\rho_i^2-(s_i/2)^2}\simeq\frac{s_i^2}{8\rho_i}\quad(s_i/\rho_i\ll 1).
$$

이 식은 원의 기하에서 직접 유도한 toy model로, $s_i\le 2\rho_i$일 때만 정의된다. 비동일 입자, 다중 경로, 무작위 돌출, 파쇄, 소성 pile-up 및 계측기의 공간 평균화에서는 그대로 쓸 수 없다. Yao 등(2022)의 Fig. 2가 이런 잔류 높이 누락의 문제를 뒷받침하지만 이 식의 계수를 검증하지는 않는다. $s_i,\rho_i$를 직접 흔적/휠 형상에서 측정하거나 CAD와 독립 계측에서 결정해야 하며 휠 mesh를 $\rho_i$에 무조건 대입하면 안 된다. 독립 반경별 $\rho_i,s_i$ 계수표 not found.

**식별성 반례:** 접촉이 균일한 단일 자유도, $F_0=0$, $F=Bv$, $d=F/K$, $p=0$이면

$$
v=\frac{M}{1+MB/K}[h-g]_+,\qquad
\tau_{\rm eff}=\frac1M+\frac{B}{K}\quad[\mathrm{s}].
$$

같은 최종 두께 또는 동일한 유효 시정수를 만드는 $M,B,K$의 조합은 무수히 많다. $M$이 매우 크면 기존 보고서의 $B/K$ 시정수 근사로 수렴하지만 항상 그렇지는 않다. $M$과 $B/K$를 각각 독립 계측하지 않으면 동일 홀드 구간을 맞춘 모델로 휠 교체나 feed 변경의 결과를 보장할 수 없다. 위 식은 본 보고서의 유도다. 물리적 근거는 Zhou 등(2009) 및 기존 보고서가 사용한 Hashimoto와 Iwashita(2020), Inventions 5(4), 62, 부하 의존 접촉 강성 실험(웨이퍼가 아닌 다른 연삭 형상) https://doi.org/10.3390/inventions5040062 .

### 2.4 목표 두께 근방의 실패: 스파크아웃을 무조건 지수 1개로 고정하지 않는다

[제안/유도] 고정 $g,p$, 선형 접촉, $\tau$ 일정, 실제 제거 가능한 영역에서 $x=h-g-p>0$라면 $\dot x=-x/\tau$. 그러나 접촉이 끊기거나 $M,B,K,p$가 시간에 따라 바뀌면 전제가 무너진다. 선형 모델에 대한 실험적 반증량:

$$
\widehat{\tau}_{ab}=\frac{t_b-t_a}{\ln x(t_a)-\ln x(t_b)},\quad x(t_a)>x(t_b)>0.
$$

각 구간의 $\widehat{\tau}_{ab}$ [s]가 측정불확도 범위를 넘어서 일관되지 않는다면 단일 시정수 모델을 기각한다. $x$가 센서 분해능에 접근하면 로그 변환은 매우 불안정하므로 직접 원시 변위/힘에 대한 적합과 검증을 우선한다. $p$와 $g$의 오프셋을 최종 결과로 역산하는 것은 검증 누출이다.

본 연구 제안은 구간별 양의 시정수 또는 비선형 컴플라이언스를 허용하되 모델 복잡도를 올리는 것 자체를 목표로 하지 않는다. $F_n(t)$와 $h(t)$를 동시에 예측하고 서로 다른 종료 이력에서 더 단순한 모델보다 개선됐는지 판단한다. 근거: 저부하 접촉강성 문제 https://doi.org/10.3390/inventions5040062 ; 경로 밀도와 접촉 강성 https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; 스파크아웃 중 실제 적은 제거 https://doi.org/10.1016/j.mssp.2022.106570 .

### 2.5 TTV라는 단일 요약이 숨기는 오류

표준의 공식 적용 개요: SEMI MF1530, 자동 비접촉 두께/평탄도 계측 https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; SEMI MF533, 두께 및 두께 변화 https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers . 두 표준은 기존 보고서에서도 다뤘다. 최신 전문 유료 조항은 not found. 아래 식은 시뮬레이터에서 고정할 metric이며 해당 전문의 인용이 아니다.

$$
TTV_{\Omega}=\max_{j\in\Omega}h_j-\min_{j\in\Omega}h_j,\qquad
\bar h_A=\frac{\sum_j A_jh_j}{\sum_j A_j}.
$$

$\Omega$는 미리 정한 유효 좌표 및 외주 제외 영역, $h_j$ [µm], $A_j$ [mm²]이다. 수학적 반례 (가상 입력이며 실험값 아님):

| 맵 [µm] | TTV [µm] | 동일 면적 평균 [µm] |
|---|---:|---:|
| 100, 101, 102 | 2 | 101 |
| 110, 111, 112 | 2 | 111 |
| 102, 101, 100 | 2 | 101 |

모든 맵 TTV는 같지만 절대 목표 오차와 공간 편차 부호가 다르다. 동일 맵 비교에서 $e_j=\hat h_j-h_j$라면 $|\widehat{TTV}-TTV|\le 2\max_j|e_j|$이지만 역으로 TTV 일치에서 점별 오차 상한을 추론할 수 없다(최대/최소 각각의 Lipschitz 성질). 균일 오프셋은 TTV에서 사라진다. 반경별 평균을 쓰면 $\max_i\bar h(r_i)-\min_i\bar h(r_i)\le TTV_\Omega$. 이는 수학적 부등식이다. 각도별 편차가 큰 맵을 평균내면 품질이 개선된 것처럼 보일 수 있다.

마스크가 다른 두 맵은 별도 지표다. $\Omega_1\subseteq\Omega_2$이면 $TTV_{\Omega_1}\le TTV_{\Omega_2}$이다. 따라서 외주를 결과에 맞춰 삭제하는 최적화는 TTV를 체계적으로 작게 만든다. 외주 오류가 실제로 중요한 이유는 Yao 등(2022) https://doi.org/10.1016/j.jmatprotec.2021.117390 및 Gao 등(2013) https://doi.org/10.1016/j.ijmachtools.2012.08.002 에 있다.

## 3. (c) 반대 결과·무효 결과·계수의 전이 실패

### 3.1 1999년 요인 실험: SSD에 회전수·feed의 유의 효과가 없었다

Z. J. Pei, S. R. Billingsley, S. Miura (1999), International Journal of Machine Tools and Manufacture 39(7), 1103–1116, Grinding induced subsurface cracks in silicon wafers. https://doi.org/10.1016/S0890-6955(98)00079-0 ; https://www.sciencedirect.com/science/article/pii/S0890695598000790 ; 논문 전사본의 검색 색인 https://doczz.net/doc/7925605/grinding-induced-subsurface-cracks-in-silicon-wafers ; 서지 https://cir.nii.ac.jp/crid/1363670318960200576?lang=en .

[무효 결과] Table 1–2는 위치별 균열 최대 깊이 및 대응 검정; Fig. 11은 위치 4곳에서 시편을 채취한 배치를 제시한다. Table 3–4는 회전수/이송의 요인 시험과 ANOVA이다. 검색 가능한 원문 전사본 기준으로 보고된 F 통계량은 다음과 같다. 전문 그림을 직접 판독하지 못했으므로 위치별 정확한 반경(mm)은 not found이다.

| Table 4 요인 | F 통계량(무차원) |
|---|---:|
| Wheel speed A | 3.002 |
| Chuck speed B | 0.183 |
| Feed C | 0.183 |
| A×B | 0.773 |
| A×C | 0.612 |
| B×C | 0.107 |
| A×B×C | 0.141 |

잔차 자유도 8, 잔차 평균제곱 1.800 µm²(출력 균열 깊이 µm). $F=MS_{\rm factor}/MS_{\rm residual}$, $MS=SS/df$; $SS$는 편차 제곱합 [µm²]. 회전수는 25–56.67 rev/s (1500–3400.2 rpm, 단순 단위 환산), 척 0.33–1.33 rev/s(19.8–79.8 rpm), feed 0.25–0.58 µm/s 범위의 요인실험. Table 3의 조건 및 반복은 검색 색인에서 확인되지만 원 표의 행 단위 결합을 정확히 검증하지 못해 그대로 재전사하지 않았다. Table 1은 11장×4위치의 표이며 최대 깊이, Table 2는 paired t-test라는 위치를 확보했다. 해당 논문의 범위에서 위치, 회전수 및 feed의 유의 영향이 없었다는 결론은 후속의 반경 추세·속도 효과를 보편화하는 주장에 대한 반대 증거다.

**통계 해석:** 유의하지 않은 결과는 효과가 정확히 0이라는 의미가 아니다. 등가성을 주장하려면 공학적 최소 효과 $\delta_{\rm eq}$ [µm]를 사전 지정하고 차이의 신뢰구간 전체가 $(-\delta_{\rm eq},+\delta_{\rm eq})$에 들어오는지 별도로 확인해야 한다. 논문의 원시 분산/표본 수 및 제한된 수준을 넘어서는 효과 크기·검정력은 not found. Fig. 12의 grit 크기 대비 균열 깊이 대략 절반이라는 경험적 관계도 기계·웨이퍼 지름이 다른 데이터가 포함되어 있어 보편적 계수로 등록하지 않는다. 저자가 관찰한 기전(표면이 균열 없어 보이더라도 내부 균열이 있을 수 있음)과 정량 관계의 전이 가능성을 별도로 평가한다. 위 정의 및 논문 위치는 같은 URL; 등가성 판단 방식은 본 보고서의 제안이다.

### 3.2 2020년 절삭 깊이 고정 실험: 힘-품질의 단순 연결이 실패

Ping Zhou, Zi-Guang Wang, Ying Yan, Ning Huang, Ren-Ke Kang, Dong-Ming Guo (2020), Advances in Manufacturing 8(1), 97–106, Sensitivity analysis of the surface integrity of monocrystalline silicon to grinding speed with same grain depth-of-cut. https://doi.org/10.1007/s40436-020-00291-5 ; https://www.aim.shu.edu.cn/EN/abstract/abstract17256.shtml .

[무효 결과/논쟁] 입자 절삭 깊이를 동일하게 맞춘 비교에서 연성 모드의 거칠기/SSD에 대한 절삭 속도 효과는 취성-연성 혼합 모드에서보다 덜 뚜렷했다. 저자들은 연삭력과 표면 건전성이 단순 양의 상관을 갖지 않는다고 보고한다. 이 결과는 측정된 힘을 기반으로 품질 점수를 단조 감소시키는 AMS 레버 추천의 직접적인 반례이다. 속도 수치별 효과, 오차막대, 절삭 깊이의 정확한 범위와 독립 계수는 공개 학회 초록에서 확인하지 못했다(not found). 모든 속도 효과가 없다는 뜻도 아니며 TTV 자체의 무효 결과로 읽어서는 안 된다.

### 3.3 국내 반례: 높은 feed에서 오히려 나아진 조건

김준모, 최용석, 강성민, 박경렬, 김현종, 정경은, 김운성, 이창우, 이경준 (2025), 한국트라이볼로지학회지 41(6), 288–294, 초박형 실리콘 웨이퍼 연삭에서 두께 및 Feed Rate에 따른 표면 손상 특성 분석. https://doi.org/10.9725/kts.2025.41.6.288 ; https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003295000 .

[조건부 실증/저자 해석] KCI 공식 초록에서 100 µm와 500 µm 웨이퍼를 같은 조건에서 비교했으며 얇은 쪽에서 표면 결함이 더 심하게 나타났다고 보고한다. 500 µm 웨이퍼에서 1, 3, 5 µm/s의 이송 조건을 시험했을 때 높은 feed가 표면 상태 및 평탄도 개선과 연결되었고 FEA로 저자가 제안한 접촉 안정화 설명을 뒷받침했다. 이 결과를 100 µm 웨이퍼의 최고 feed 권고로 바꾸어서는 안 된다. 전체 실험값·기계 경계·평탄도/TTV 정의·도표 및 계측 불확도는 초록 밖에서 직접 확인하지 못함(not found). 특히 평탄도라는 표현을 두께 TTV의 동일 지표로 변환하지 않았다.

[제안] 실제 얇은 웨이퍼와 같은 지지 조건에서 정상력과 실제 공간 제거율의 방향성을 검증하되, 인피드를 줄이는 방향의 단조 prior를 고정하지 않는다. 위 두 논문과 Pei(1999)는 서로 다른 반응(균열, 거칠기, 힘 등)과 조건이므로 엄밀히 같은 실험의 재현 실패라고 부를 수 없다. 방향성 차이가 확인된 이질적 증거다.

### 3.4 스파크아웃 및 손상 관측의 실패

Jingfei Yin, Qian Bai, Bi Zhang (2022), Materials Science in Semiconductor Processing 144, 106570, Sensitivity of polarized laser scattering detection to subsurface damage in ground silicon wafers. https://doi.org/10.1016/j.mssp.2022.106570 ; 대학 공개 본문 PDF https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf .

[무효 결과/조건부 실증] Fig. 5–7: #600 숫돌 스파크아웃 유무 비교에서 SSD는 약 5.5 µm로 유사했지만 거칠기는 약 30% 차이 났다. 또 약 11.3 µm와 5.5 µm SSD 시편은 유사한 거칠기였다. 즉 거칠기를 개선하는 레버와 SSD를 개선하는 레버가 반드시 같지 않다. Fig. 3–4에서 미세 연삭 손상 종류가 바뀌며 Fig. 8에서는 센서 설치 오차에 따른 스캔 신호의 감쇠가 보고됐다. 실제 절대 TTV가 감소했는지는 not found.

보조 근거: Jian Chen, Ingrid De Wolf (2003), Semiconductor Science and Technology 18(4), 261, Study of damage and stress induced by backgrinding in Si wafers. https://doi.org/10.1088/0268-1242/18/4/311 . 공식 초록에서 비정질층 30–80 nm, 아래 다결정 영역 약 0.5 µm와 변형 결정 영역을 구분하고 식각 후 응력 감소를 관찰했다. Yu Yang, Koen De Munck, Ricardo Cotrin Teixeira, Bart Swinnen, Bert Verlinden, Ingrid De Wolf (2008), Semiconductor Science and Technology 23(7), 075038, Process induced sub-surface damage in mechanically ground silicon wafers. https://doi.org/10.1088/0268-1242/23/7/075038 . 초록에서 거친 연삭과 초미세 연삭에서의 응력을 각각 수백 MPa 및 약 30 MPa로 보고하고 서로 다른 제거 기구를 논의한다. 서로 다른 연구의 응력 및 층 두께를 같은 SSD 변수로 환산할 보편 계수는 not found. IOP 전문 재접근 실패로 그림 번호/측정 불확도도 not found.

따라서 다음과 같은 관측 상태를 분리한다 [제안].

$$
\mathbf D_i=(D_{\rm crack},D_{\rm amorph},D_{\rm disloc},\sigma_1,\sigma_2,\ldots)_i .
$$

세 깊이는 각각 µm(미검출은 censoring, 0과 구분), 응력은 MPa. 손상 관측이 0 이하가 아니라 '검출한계 미만'으로 주어지면 $D<D_{\rm LOD}$로 관리한다. 표면 거칠기 Ra [µm]와 TTV [µm]는 다른 지표다. 기존 $D_{\rm remain}=\max(0,D_{\rm old}-\Delta a,D_{\rm new})$ 장부는 새로운 균열 성장, 분기, 잔류응력 재분포를 설명하지 못하므로 측정 정의가 같고 손상이 성장하지 않는 경우의 기하 장부로만 인정한다. 근거: https://doi.org/10.1016/j.mssp.2022.106570 ; https://doi.org/10.1088/0268-1242/23/7/075038 .

### 3.5 극박막의 실패와 생존자 편향

Shang Gao, Renke Kang, Zhigang Dong, Bi Zhang (2013), International Journal of Machine Tools and Manufacture 64, 31–37, Edge chipping of silicon wafers in diamond grinding. https://doi.org/10.1016/j.ijmachtools.2012.08.002 ; https://www.sciencedirect.com/science/article/abs/pii/S0890695512001587 ; 저자 기관 https://faculty.dlut.edu.cn/2014011007/zh_CN/lwcg/825470/content/52858.htm .

[조건부 실증] 150 mm (100) Si, VG401 MK II, 수지결합 #600/#2000/#3000 휠 조건에서 엣지 칩핑을 조사했다. 동일 연삭 모드에서 더 작은 입도는 칩핑의 임계 두께를 낮춘다는 보고, 결정방향에 따라 칩 형상이 다른데 크기는 방향 및 위치에 독립적이라는 보고가 있다. Fig. 5–6에 엣지 관찰 및 임계 두께의 비교가 있으나 숫자 전체와 불확도는 접근 제한으로 not found. 이 결론은 미세 균열의 결정방향 효과를 부정하는 결과가 아니다(관측량이 칩핑 크기임).

[제안] 각 wafer_id는 intact, chipped, fractured, unmeasurable, missing 등 실패 유형으로 끝까지 보존한다. 성공적으로 측정된 웨이퍼만으로 평균 TTV가 줄었다고 주장하지 않는다.

$$
Y_{\rm intact}=\frac{N_{\rm intact}}{N_{\rm started}},\qquad
Y_{\rm qualified}=\frac{N_{\rm intact\;and\;all\;specs\;pass}}{N_{\rm started}}.
$$

분모는 사전에 배정해 실제 공정을 시작한 장수, 두 비율 무차원(보고 시 %). 손상·파손 장을 분모에서 제거하지 않는다. TTV 오차는 유효 계측이 가능한 맵에만 계산하되 전체 started 대비 관측 가능 비율을 함께 공개한다. 파손 모델의 확률 및 임계 두께 전이값은 not found. 목표 두께 하회 시 임의 파손 확률을 입력하지 말고 out_of_domain 또는 미검증 상태를 반환한다.

참고 경계 사례: Parthiban Arunasalam, Matthew H. Gordon, Leonard W. Schaper (2006), Journal of Microelectronics and Electronic Packaging 3(2), A Systematic Approach to Thinning Silicon Wafers to the sub-40µm Thickness Range. https://imapsjmep.org/api/v1/articles/40163-a-systematic-approach-to-thinning-silicon-wafers-to-the-sub-40-m-thickness-range.pdf . 저자의 공정은 back-lapping과 polishing, spin-spray etch의 조합으로 40 µm 미만을 얻는 방법이다. 당시의 장비 제한을 현재의 모든 기계연삭 가능 두께 하한으로 채택할 수 없다. 여기서는 **다른 공정에서 얻은 최종 수치를 BG 단독 모델 검증값으로 쓰는 오류**에 대한 사례로만 인용한다. 공개 PDF 텍스트는 읽었으나 스크린샷은 cache miss; 세부 표 수치를 사용하지 않았다.

### 3.6 정량 계수·작동 창: 숫자가 있다고 계수 범위를 확보한 것이 아니다

| 보고된 수치/범위 | 조건 및 뜻 | 모델에 사용 가능한 범위와 공백 |
|---|---|---|
| 140–180 N | Pei & Strasbaugh(2001) Fig. 6, 연속 가공 시 힘 피크의 범위 | $B$ [N·s/µm] 또는 $K$ [N/µm] 아님. peak/정상상태 혼용 금지. 동일 시점의 실제 제거율과 부하변위 not found. https://doi.org/10.1016/S0890-6955(00)00101-2 |
| 25–56.67 rev/s, 척 0.33–1.33 rev/s, 0.25–0.58 µm/s | Pei 등(1999) Table 3 요인실험, SSD | 시험한 수준이며 중간 연속 구간과 극박막 TTV의 안전 운전 창이 아님. https://doi.org/10.1016/S0890-6955(98)00079-0 ; https://doczz.net/doc/7925605/grinding-induced-subsurface-cracks-in-silicon-wafers |
| 300 mm 척/웨이퍼, 300/145 mm 드레싱/제품 휠 직경, #200/#6000, 2400/120 rpm, 제품 20 µm/min, 척 10 µm/min, 20°C DI수, 5 s hold, 제거 100 µm | Zhu 등(2021) BGWOR 실험, 자세는 아래 §4 | 링 없는 전면 연삭의 보편 계수 아님. 힘 및 실제 제거 시계열·유량 not found. https://doi.org/10.1177/16878140211050488 |
| 1, 3, 5 µm/s | 김준모 등(2025), 500 µm 조건 feed 비교 | 100 µm 조건 또는 절대 TTV에 전이 금지. https://doi.org/10.9725/kts.2025.41.6.288 |
| 2399/120 rpm, 90·20·10·3 µm/min, 0/10 s, #400·#600·#3000·#5000·#20000 | Yin 등(2022) Table 1; 200 mm, 초기 575 µm, 50 µm 제거 | 거친/미세 연삭 손상·광학 계측 조건, 모든 조합이 실험됐다는 의미 아님. 유량 및 실제 feed 시계열 not found. https://doi.org/10.1016/j.mssp.2022.106570 |
| $y=1.86\,\delta^{0.25}$, $R^2=0.94$ | Yin 등(2022) Fig. 9의 PLS normalized signal과 SSD 깊이 관계, 해당 센서/시편에서의 피팅 | 제거율 계수 아님. 독립 홀드아웃의 오차·계수 신뢰구간 not found. 아래 §4의 역변환 민감도 참조. https://doi.org/10.1016/j.mssp.2022.106570 |
| $C=1.6\times 10^{-11}$ Pa⁻¹ | Yin 등(2022) §4 광탄성 계수 선택값 | 논문에서 채택한 값이지 이번 시험에서 독립 측정한 구간이 아님. 응력 방향/광학계가 달라지면 교정 필요. https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf |

대상 백그라인더에서 동일한 실제 접촉 하중과 변위, 실제 제거율, 동일 웨이퍼/휠/테이프 및 조건별 $B_i,K_m,C_{ij},M_i,p_i$를 독립 측정한 공개 계수 범위는 not found. 문헌에 보고된 스핀들 정적 강성을 전체 접촉 동적 강성으로 쓰거나, 원통연삭 time constant를 wafer time constant로 쓰거나, 힘 피크를 힘-속도 계수로 바꾸는 것은 단위와 경계 모두 틀릴 수 있다. 기존 비교 근거 https://doi.org/10.3390/inventions5040062 및 https://doi.org/10.2493/jjspe.59.1985 . 새 계수의 보편 상한/하한, 보편 최소 coolant, 드레싱 임계점, 칩핑 임계 하중, SSD 범용 계수: not found.

운전 창은 개별 변수 최소~최대의 직교 상자가 아니다. 확인된 조합들의 집합 $\mathcal E$를 별도로 저장하고 실제 장비에서 독립 검증된 범위에만 interpolation을 허용한다. 문헌 세 편의 최대/최소를 합쳐 만들어낸 레시피는 해당 논문들의 운전 창이 아니다. 휠/척 형상 및 지지체, edge topology가 바뀌면 새로운 범주로 취급한다.

## 4. (d) 공개 측정 자료: 데이터 위치와 불확도 반증

### 4.1 독립 추가 자료: BGWOR의 상대 방사형 두께 오차

Zhu, Yao, Guo, Kang, Ahmad(2021) 위 논문의 Experimental verification, Fig. 10–13, https://journals.sagepub.com/doi/full/10.1177/16878140211050488 .

| 항목 | 직접 확인 |
|---|---|
| 방사형 위치 | 20, 40, 60, 80, 100, 120, 140 mm, 중심 상대 높이 |
| 원시 관측 방식 | Fig. 12의 세 다리 지그 및 GT2-S5 접촉 변위계. 척과 가공면의 상대 높이를 여러 방향에서 측정하고 평균 |
| 고정 조건 | §Experimental verification: 300 mm (100) Si, 드레싱 휠 300 mm #200, BGWOR 휠 145 mm #6000, 수지 다이아몬드. 제품 휠/척 2400/120 rpm, feed 20 µm/min, 제거 100 µm, hold 5 s, DI수 20 °C, 제품 자세 αw=0.0151°, βw=0.0015° |
| 실험 척 자세 a | Fig. 13(a) αc=0.0141°, βc=0.0039° |
| 실험 척 자세 b | Fig. 13(b) αc=0.0106°, βc=−0.0015° |
| 실험 척 자세 c | Fig. 13(c) αc=0.0073°, βc=−0.0065° |
| 결과 | Fig. 13에서 비교. 저자 보고 최대 오차 4 µm, 대부분 2 µm 미만. 해당 값의 분포·점별 CSV·절대 시작 및 끝 두께 맵·완전한 입력 시계열 not found |

그림/본문이 공개이지만 상대 두께 추정치이지 양면 두께 직접 스캔이 아니다. 그림에서 좌표를 원시 표로 새로 만들어 넣지 않았다.

계측 기기 공식 사양: KEYENCE GT2-S5 https://www.keyence.com/products/sensor/positioning/gt2/models/gt2-s5/ . 명목 측정 범위 5 mm, 분해능 0.1 µm, 표시 정확도 1 µm P-P(20°C, 측정 범위 중심 근방의 주석 조건; 전체 해당 중심 구간은 2 µm), 전범위 직선성 ±0.15% F.S., 하향 측정력 대표값 1 N. 논문에서의 실제 교정/지그 오차·센서 하중에 의한 얇은 웨이퍼 처짐·각 위치 평균 반복성 및 공분산은 not found. 현재 제조사 사양이 당시 논문 개별 센서의 교정 성적서가 아니며 1 µm P-P를 그대로 표준불확도 또는 ±1 µm로 간주하면 안 된다.

[제안/유도] 상대 두께를 $H(r)=Z_W(r)-Z_C(r)$로 정의하고 중심을 같은 부호 convention으로 빼며 지그 보정도 일관되게 적용한다. 두 상대 높이의 차가 관측값이면

$$
u^2(H)=u^2(Z_W)+u^2(Z_C)-2\,\mathrm{cov}(Z_W,Z_C).
$$

단위는 높이와 표준불확도 µm, 공분산 µm². 중심을 매번 재설정한다면 공통 기준점 오차를 고려한다. 센서 표시 범위를 차로 계산한다고 불확도가 반드시 두 배 또는 0이 되는 것이 아니다. 정확한 값 not found. 저자의 4 µm 최대오차가 제품의 오차 예산보다 크더라도 계측 불확도까지 모르면 불확도 포함한 기각/합격을 완결할 수 없다. 참고 불확도 가이드 https://www.iso.org/sites/JCGM/GUM-introduction.htm .

### 4.2 1999년 원시 수치표가 있는 SSD 자료

Pei, Billingsley, Miura(1999), https://doi.org/10.1016/S0890-6955(98)00079-0 ; 전사본 색인 https://doczz.net/doc/7925605/grinding-induced-subsurface-cracks-in-silicon-wafers .

| 위치 | 내용 | 비판적 사용법 |
|---|---|---|
| Fig. 6 | 균열 형태의 단면 현미경 사진 | 단일 깊이로 모든 형태를 대체하지 않음. 논문은 관측 단면법으로 특정 radial crack 형태가 보이지 않는다는 점을 지적 |
| Fig. 11, Table 1 | 11장 웨이퍼, 4위치의 각 단면에서 최대 깊이 [µm] | 반경별 평균 깊이와 최대 깊이를 혼용 금지. 정확한 반경 위치 및 계측 불확도 not found |
| Table 2 | 위치별 paired t-test | 위치 영향의 무효 결과 재검토; 단면 반복과 웨이퍼 반복 분리 |
| Table 3–4 | 요인 조건별 2장씩의 SSD 깊이, ANOVA | 검정력 및 효과 크기 확인. 독립 검증용 휠/로트가 아님 |
| Fig. 12 | grit size와 균열 최대 깊이 | 장비/지름이 다른 조건 간 경험 관계. 절대 보편 계수 아님 |

위 논문의 전문 원본을 열지 못해 전사본의 표 색인만 읽었다. Fig. 11 좌표 및 원문 그림의 시각 판독, 현미경 교정, 단면 준비에 따른 편향, 원시 CSV not found. 이 표는 자료 확보 우선순위에 올릴 수 있으나 아직 검증 라이브러리의 승인된 raw dataset은 아니다.

### 4.3 2022년 PLS: 검출 해상도를 깊이 불확도로 바꾸면 안 된다

Yin, Bai, Zhang(2022) 위 논문, 대학 공개 PDF https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf ; https://doi.org/10.1016/j.mssp.2022.106570 .

| PDF 인쇄 페이지 / 그림 | 자료 종류 |
|---|---|
| p.3 Table 1, Fig. 1–2 | 입력 조건 및 광학 배치 |
| p.4 Fig. 3–4 | TEM과 SSD 깊이 분포; #400/#600는 약 10/5 µm, #3000/#5000/#20000은 1 µm 미만으로 서술 |
| p.5 Fig. 5–6 및 p.6 Fig. 7 | 동일 SSD-서로 다른 거칠기, 서로 다른 SSD-유사 거칠기 비교 |
| p.6 Fig. 8 | 정규화 PLS 신호와 스캔 위치; 기계 정렬에 따른 감쇠 |
| Fig. 9 | $y=1.86\,\delta^{0.25}$ 피팅 및 $R^2=0.94$ |

본문 텍스트에서 위치와 수치를 확인했다. 페이지 이미지 요청은 실패했으므로 plot에서 읽은 추가 좌표는 제공하지 않는다. 원시 SSD 깊이 배열, 샘플별 계측 불확도, 라디얼 전체 웨이퍼 맵, 독립적인 현미경 참값 교정 성적서: not found. 스캔 거리의 국소 위치를 전체 웨이퍼의 반경 좌표로 바꾸지 않는다.

[계측 반례/유도] 저자가 보고한 약 0.1 µm는 검출할 수 있는 최소 SSD 깊이이지 0.1 µm의 절대 정확도나 확장불확도가 아니다. 피팅식을 단위가 명확하게 쓰면

$$
y=a\left(\frac{\delta}{1\,\mu{\rm m}}\right)^b,\quad a=1.86,\ b=0.25,\quad
\delta=1\,\mu{\rm m}\left(\frac{y}{a}\right)^{1/b}.
$$

$y$는 기준 연마 웨이퍼에 정규화한 무차원 신호, $\delta$ [µm], $a,b$ 무차원. 작은 신호 상대 오차에 대한 1차 유도는 $\mathrm d\delta/\delta=(1/b)\mathrm dy/y=4\,\mathrm dy/y$ (a,b가 정확히 알려졌다고 가정). 따라서 순수 산술 예로 5% 신호 증가를 실제 SSD 증가로 오해하면 $(1.05)^4-1\approx21.55\%$ 깊이 차이를 만들 수 있다. $a,b$의 공분산까지 있으면 그 항을 추가해야 한다. 수치 예는 논문 오차 측정값이 아니라 피팅 함수의 민감도 예다. $R^2$는 SSD 예측의 µm 오차 및 검출 한계와 별개의 적합 통계다.

논문 §4의 광탄성 위상 지연 관계 $\phi=2\pi C d(\sigma_1-\sigma_2)/\lambda$에서 $C$ [Pa⁻¹], $d$ [m]는 응력층 두께, $\sigma_1-\sigma_2$ [Pa], $\lambda$ [m], $\phi$ [rad]. 응력층과 주응력 차가 동시에 바뀔 수 있으므로 신호 하나가 SSD의 유일한 물리 역함수라고 가정하지 않는다. 해당 연구의 정렬 감쇠 관찰을 이용해 계측 nuisance 변수를 별도 모델링하거나 품질 판정을 보류할 수 있다. 위 논문은 특정 계측 조건에서 유용한 방법을 보고했으나 독립 연구팀의 검증된 보편 역변환 계수는 not found.

### 4.4 표준의 측정 범위 및 공개 데이터 수준

기존 조사에서 사용한 Liu, Tao, Zhao, Lu(2022), Materials 15(12), 4230, Fig. 16–17은 300 mm 일반 BG 반경별 데이터의 공개 사례지만 원시 CSV와 불확도가 없는 문제가 이미 기록되어 있다. https://doi.org/10.3390/ma15124230 . 이번 보고서는 이를 추가 실험처럼 중복 계수하지 않았다. SEMI MF1530 공개 설명의 두께 적용 범위는 약 100 µm 이상이다. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning . 범위 밖에서 그대로 같은 계측 불확도와 적합성 판정을 쓸 수 있다는 증거 not found.

| 자료 수준 | 필요한 조건 | 현재 확인 |
|---|---|---|
| L1 논문 도표 | 조건, 출력, 단위, 그림 번호 | 있음: Zhu(2021), Yin(2022), Pei(1999) 색인 |
| L2 추출 가능한 원시 수치 | 행별 좌표, 시편 ID, 원시 측정값, 방법 | Pei 표의 일부 색인; 원본·완전한 좌표/CSV not found |
| L3 추적 가능 불확도 | 측정기 교정, 반복, 공분산, 검출 한계, 가공 상태 | 제조사 사양 및 검출한계 일부 있음; 대상 실험 전체 불확도 not found |
| L4 독립 검증 입력 | 시계열, 시작 두께 맵, 휠·척·유량·계수, 결과 봉인 | 동일 데이터 세트에서 완비된 사례 not found |

L1은 현상 설명 및 코드 점검용이다. L2가 있어도 L3와 L4를 충족하지 않으면 실제 물리 정확도 승인으로 넘어갈 수 없다. 이 등급은 본 보고서의 라이브러리 분류 제안이다. 근거 URL은 위 각 자료 및 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

## 5. (e) 정답을 보기 전에 정의할 반증 시험

### 5.1 공개 상대 형상 재현: S112-C-G (진정한 블라인드 아님)

Zhu 등(2021) Fig. 13 세 자세를 사용한다. https://doi.org/10.1177/16878140211050488 .

- 기존 일반 BG 기하 모델을 무비판적으로 전이하는 G0과 실제 BGWOR 휠/척/접촉 마스크를 가진 G1을 비교한다.
- 입력: §4.1의 공개 입력과 드레싱 자세 a/b/c, 반경 20–140 mm. 절대 초기 두께, 실제 자세 변동, 유량, 시간별 힘이 미공개이므로 상대 형상만 비교. 결과는 저자와 동일한 상대 중심 기준으로 관측 연산자를 구현한다.
- 예측 대상: $\widehat{H}(r)-\widehat{H}(0)$ [µm]. a 또는 별도 독립 척 형상으로만 교정하고 b/c 결과의 점별 값을 가린 뒤 코드·계수·좌표를 고정한다. 결과를 본 현재 작성자에게는 진정한 blind가 아니다.
- 오류: 같은 반경의 상대 두께 signed error, RMSE [µm], max abs error [µm]. 7개 좌표가 모두 확보되면 분모 7; 없으면 실제 확보 및 누락 위치/이유를 함께 공개한다.
- 4 µm라는 이미 알려진 오류 상한을 합격 허용치로 그대로 채택하면 순환이다. 허용값은 §5.3의 용도별 오차 예산으로 사전 고정한다. Fig. 13 좌표 CSV와 불확도 확보 전에는 재현 결과 not found, 상태 partial/retrospective only.

### 5.2 신규 홀드아웃 S112-C-H: 동일 이송량·시간이 다른 순서를 견디는가?

기존 보고서 S112-H의 고정 feed 단일 검증과 구분하는 [신규 제안]이다. 두 history의 총 명령 제거량, 종료점, 전체 시간과 스파크아웃을 같게 만들되 이송의 시간 순서를 역전시킨다. 상수 시간 평균만 보는 모델, feed 독립 기하 모델, 상태 의존 모델을 구분하기 위한 시험이다. 휠·지지체가 바뀌는 독립 반복을 별도 봉인한다. 아래 수치는 실험 계획 예이며 문헌의 안전한 조합 또는 이미 수행한 검증이 아니다. 근거: 이송-회전수 상호작용 https://doi.org/10.1016/S0890-6955(01)00123-7 ; 상태/경로 밀도 https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; 휠 거동 https://doi.org/10.1016/S0890-6955(00)00101-2 ; 기하 외주 잔류 높이 https://doi.org/10.1016/j.jmatprotec.2021.117390 .

대상은 장비가 승인한 단일 평면 Si 제품 및 미세 숫돌. 지름 300 mm 및 초기 두께 명목 110 µm, 최종 무부하 중심 간격 100 µm를 **계획 예**로 채택하되 초기 맵과 접촉점은 실측한다. 휠/척 명목 3000/280 rpm과 DI수 20°C는 기존 Liu 등의 사례 https://doi.org/10.3390/ma15124230 에서 참고하되 변경된 feed와 결합한 운전 창이 검증된 것은 아니다. 실제 q0 [L/min]는 그 장비/노즐의 승인값과 교정 기록을 확보해 숫자로 봉인하고, q0의 값은 현재 not found. 동일 휠/척 상태, 테이프, 초기 두께 분포를 측정한다.

| 시간 (s), 접촉 t=0 | H-A 축 feed [µm/s] | H-B 축 feed [µm/s] | 조건 |
|---|---:|---:|---|
| −10~0 | 준비/비접촉 | 준비/비접촉 | 실제 엔코더, 회전수, q, 온도, 무부하 전력 |
| 0~20 | 0.2 | 0.3 | 동일 휠/척/노즐/온도, 제어기 실측 |
| 20~40 | 0.3 | 0.2 | 동일, 단계 경계 기록 |
| 40~45 | 0 | 0 | spark-out 5 s, 실제 접촉 유지 여부 계측 |
| 45 이후 | 안전 후퇴 | 안전 후퇴 | 동일 승인 후퇴·세정·계측 절차 |

40 s 동안 명령 축 이동량은 각각 $20(0.2+0.3)=10$ µm; 양쪽 모두 5 s hold. 이 값은 시간표의 산술이고 실제 제거량은 보장하지 않는다. 대상 장비의 0.2/0.3 µm/s 및 위 결합 운전 조건이 승인되지 않으면 실험 시작 전에 허용 창 안의 두 값으로 재설계해 동일 총 이송량 관계를 보존한다. 절대 안전 범위 not found. 시간표 자체는 검증용 입력이며 현장 운전 지시가 아니다.

기존 모델의 식으로부터 다음 반증 가능한 정량 예측을 만든다. 단일 $\tau>0$, 초기 잔차 x(0)=0, 고정 p/지지체/휠/온도, 일정 feed 구간에서 $\dot x=f-x/\tau$라면 $a=e^{-20/\tau}$, hold 후

$$
x_A=(1-a)\tau(0.3+0.2a)e^{-5/\tau},\quad
x_B=(1-a)\tau(0.2+0.3a)e^{-5/\tau},
$$

$$
x_A-x_B=0.1\,\tau(1-a)^2e^{-5/\tau}>0\quad[\mu{\rm m}].
$$

f 단위 µm/s, $\tau$ [s], x [µm]. 이는 지연 모델의 수학적 예측이지 관측 결과가 아니다. 동일 축 이동량이 같다는 이유로 동일 두께를 예측하는 모델에는 없는 순서 효과다. H-A의 마지막 이송이 더 크므로 모형은 H-A가 더 두껍게 남을 것으로 예측한다. 충분히 긴 hold에서는 차이가 작아져 계측으로 구별하기 어려울 수 있다. 휠 자체 드레싱, 비선형 접촉, 서로 다른 초기 맵이나 열 변형으로 관측 차이의 방향이 바뀌면 가정의 위반을 확인하는 것이지 관측을 강제 수정하지 않는다. $\tau$ 자체는 독립 교정 시험에서 고정할 것. 신규 데이터는 not found(실험 미수행).

실험 A/B는 연속되는 같은 숫돌 상태가 완전히 동일할 수 없으므로 순서를 무작위화/블록화하고 독립 로트, 휠 상태 측정을 기록한다. 같은 wafer를 연속적으로 깎아 서로 다른 초기 두께를 동일 반복으로 간주하지 않는다. 독립 웨이퍼 쌍으로 설계하되 초기 맵과 기계/휠 로트의 차이를 기록한다. 결과 입력 누출을 막기 위해 인라인 최종 두께 및 force trace는 검증 관측으로 봉인하고, 실제 encoder/회전수/유량/온도 및 초기 맵만 예측에 사용한다. 생산 폐루프가 두께계로 정지하는 방식은 별도 시험으로 두어 control-assisted prediction과 open-loop forecast를 구분한다.

추가 반증 팔: 안전 승인된 별도 실험에서 드레싱 직후와 일정 누적 제거 뒤 휠 조건을 교차시키며 기하/하중/시간에 따른 상태 의존성을 확인한다. 두께가 매우 얇아지는 별도 팔에서 지지 및 칩핑이 발생하면 intact-only TTV 모델 적용 불가를 기록한다. SSD 시험에서는 여러 위치의 단면을 희생 웨이퍼에서 사전 지정하고 Ra와 균열/응력/비정질층을 별개로 계측한다. 관련 근거 https://doi.org/10.1016/j.ijmachtools.2012.08.002 ; https://doi.org/10.1016/j.mssp.2022.106570 .

### 5.3 오류 단위, 사전 공차, 무효·기각·판정 보류

[제안/정의] 최종 맵 관측치 $h_{ij}$ [µm], 예측 $\hat h_{ij}$, 오차 $e_{ij}=\hat h_{ij}-h_{ij}$, 미리 정한 동일 위치 격자 $\Omega$. N은 유효하게 비교된 좌표 수이며 계획 좌표 수도 같이 기록한다.

$$
E_{\rm mean}=|\hat{\bar h}_A-\bar h_A|,\quad
RMSE_A=\sqrt{\frac{\sum_{ij} A_{ij}e_{ij}^2}{\sum_{ij}A_{ij}}},\quad
E_{\rm max}=\max_{ij\in\Omega}|e_{ij}|,\quad
E_{\rm TTV}=|\widehat{TTV_\Omega}-TTV_\Omega|.
$$

모든 지표 µm, A [mm²]. 외주 부분의 면적 가중 RMSE는 별도로 선언한 $\Omega_{\rm edge}$에서 동일 식 적용, 사후 제외 금지. H-A/H-B 순서 효과의 쌍별 오차는

$$
E_{\rm pair}=\big|(\widehat{\bar h}_A^{(H-A)}-\widehat{\bar h}_A^{(H-B)})
-(\bar h_A^{(H-A)}-\bar h_A^{(H-B)})\big|\quad[\mu{\rm m}].
$$

두 평균의 차를 직접 비교하며 첨자 A는 면적 평균을 뜻한다. $F_n(t)$ [N]는 시간표의 사전 지정 샘플에 대해 RMSE [N], 실제 제거량 [µm] 및 물질 제거 부피 [mm³]를 별도 기록한다. SSD는 균열 정의별 깊이 오차 µm 및 검출한계 미만 분류를 평가한다. 칩핑/파손은 분모가 시작 웨이퍼 수인 수율로 기록한다.

판정 계약은 다음 순서로 봉인한다.

1. 실제 제품 요구($L_{\rm TTV}$, 목표 평균 두께 공차, SSD/파손 사양)에서 모델 오차 예산 $\epsilon_m$ [µm]을 할당한다. 장비 규격 및 사용자가 요구한 손실/판정 비용에 따라 다르며 보편 합격 수치 not found. 가상 예: 제품 TTV 상한 1 µm, 모델 TTV 오차 예산 0.3 µm, 공간 최대 오차 예산 0.5 µm, 쌍 비교 허용 0.2 µm. 이는 명시적 연구 설계 예일 뿐 출판 논문의 표준 사양이 아니다.
2. 독립 계측 담당자가 calibration certificate, 반복성, 위치 공분산, 지원 조건, 지그/온도, 광학/단면 오차를 포함한 확장불확도 $U_m$ [µm]를 평가한다. 실제 모델의 차이 불확도에 예측 파라미터 불확도를 포함할 경우 상관을 고려하고 어떤 항을 포함했는지 고정한다. https://www.iso.org/sites/JCGM/GUM-introduction.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .
3. 사전 guard-band 제안: $E_m+U_m\le\epsilon_m$이면 해당 지표 적합, $E_m-U_m>\epsilon_m$이면 실패, 그 사이이면 indeterminate. 예: 공차 0.3 µm에 계측 불확도 0.4 µm이면 관측 오차가 0이어도 이 규칙의 적합 판정 불가(산술 예). 불확도가 큰 계측기를 이유로 공차를 완화하지 않는다.
4. 방향성의 무효 결과를 검정할 때는 쌍별 실제 차이의 신뢰구간을 사용한다. 차이가 0과 양립하면 효과 미검출이고, 사전 등가 구간 안에 신뢰구간 전체가 포함될 때만 등가성을 지지한다. 웨이퍼 내부 위치 N개를 N개의 독립 웨이퍼 반복으로 세지 않는다. 제품/로트 수준 재현성은 독립 반복 수를 분모로 한다. 효과 크기 및 변동성으로 표본 계획을 사전 결정하며 최소 보편 반복수 not found.
5. 기존 기준 모델 M0(기하+선형 지연)과 추가 모델 M1(잔류 높이+상태 의존/공유 컴플라이언스)을 동일 홀드아웃에 대해 비교하고, M1의 개선 최소량을 별도 사전 선언한다. M1만 통과하면 해당 조건에서 개선 근거, 둘 다 통과하면 단순 모델 유지 가능, 둘 다 실패하면 동역학/계측/경계 재검토. 복잡한 모델이 calibration 오차만 줄였을 때 채택하지 않는다. 어떤 경우든 파손이 누락되면 전체 합격을 주장하지 않는다.
6. 코드·계수·원시 입력·측정 절차·마스크·tolerance·모델 prediction CSV·해시를 봉인한다. 결과 공개 후 계수/마스크/기준을 바꾼 모델은 새 버전의 새 홀드아웃에서 평가한다. 검증 수치와 승인 범위가 없다면 exploratory로 표시한다.

## 6. 수치 및 구현 테스트에서 잡아야 할 실패

본 절은 실험 문헌의 성과가 아니라 구현의 반례 설계이다.

| 반례 테스트 | 기대해야 할 결과 | 연결 근거 |
|---|---|---|
| 동일 TTV, 절대 두께 10 µm 차이(§2.5 가상 맵) | TTV 동일이지만 mean error 및 점 오차 검출 | TTV 정의, https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers |
| 반경별 평균은 같으나 θ별 편차 존재 | full-map TTV를 별도로 산출하고 축대칭 예측은 미검증 표시 | https://doi.org/10.1016/j.ijmachtools.2004.09.020 |
| 동일 전체 feed/시간이지만 순서 반전 | 가정된 단일 시정수에서도 차이 예측, 실제 시험으로 부호 반증 | §5.2 유도; https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 |
| 휠 누적 가공 후 힘 상승과 자체 드레싱 하락 | 휠 상태 저장/복원; 힘 상태와 단순 길이 마모 분리 | https://doi.org/10.1016/S0890-6955(00)00101-2 |
| 외주 링 보존으로 geometry mask 변경 | 링 두께 유지, inner ROI와 전체 맵 TTV 분리; 미교정 조건 경고 | https://doi.org/10.1177/16878140211050488 |
| 접촉 종료 후 스파크아웃 시간 증가 | 접촉 중인 동안만 Si 비증가, 완전 이탈 이후 제거 0 | https://doi.org/10.1016/j.mssp.2022.106570 |
| 거칠기 감소, 같은 SSD | 상태 간 자동 동시 개선 금지 | https://doi.org/10.1016/j.mssp.2022.106570 |
| 칩핑으로 맵이 결측 | out_of_domain/파손 상태, 전체 분모 보존, 결측값 0 채우기 금지 | https://doi.org/10.1016/j.ijmachtools.2012.08.002 |
| 계측 분해능 0.1 µm이지만 더 큰 표시 오차 | 해상도를 불확도에 그대로 사용하지 않고 판정 보류 가능 | https://www.keyence.com/products/sensor/positioning/gt2/models/gt2-s5/ |

수치 해상도와 실제 물리 정확도는 별도 등급이다. 공장 이벤트 틱이 실제 hold보다 길다면 내부 적분을 사건 경계로 분할한다. 일정 계수의 정확해 또는 수렴 검증된 양의 스텝을 사용한다. $h_i\ge0$, $\Delta V\ge0$, 상태 저장/복원 전후 동일 히스토리, 스텝 분할 수렴, 면적/마스크 불변성은 수학·소프트웨어 검증이지 외부 실험 승인과 동일하지 않다. [제안] engine 상태에는 geometry/mask, 실제 두께, 휠 상태/드레싱 이력, 유효 컴플라이언스, 접촉·스파크아웃 상태, 계측 관측 연산자, 계수 버전/불확도, 데이터 출처 및 validity를 포함한다. 검증 불가 상태에서 레시피 최적화가 무리한 feed/유량/두께를 선택하지 못하도록 차단한다.

## 7. 증거의 해석과 남은 실패 사례

- **확립된 조건부 반증:** 연삭력의 이력 효과, 외주 링에서 기하 관계 전이 한계, 특정 SSD 시험에서 feed/속도 효과 미검출, 거칠기 변화와 SSD 변화의 분리, 계측 신호의 설치 편향, 칩핑 위험. 각 문헌 및 조건은 §1–4 참조.
- **논쟁/이질적 결과:** 속도·feed와 건전성 관계는 절삭 모드, 두께 및 관측 정의가 다르면 방향과 검출성이 달라질 수 있다. 하나의 원인과 하나의 전역 단조 계수로 압축하지 않는다. https://doi.org/10.1007/s40436-020-00291-5 ; https://doi.org/10.9725/kts.2025.41.6.288 ; https://doi.org/10.1016/S0890-6955(98)00079-0 .
- **독립 재현 실패 논문:** 기존 S112 통합식과 정확히 동일한 모델, 동일 장비·조건을 독립 연구팀이 사전에 봉인하여 재현을 시도하고 실패한 정식 replication 논문은 not found. 본 보고서의 사례는 조건부 무효 결과, 다른 경계의 모델 한계, 관측 편향이지 그런 재현 실패의 증거라고 과장하지 않는다.
- **알려진 오용의 실제 보급률:** TTV와 PV 혼용, 마모/힘 전이, PLS 해상도를 불확도로 쓰는 오용이 실제 업계에서 얼마나 발생하는지 집계한 연구 not found. 이 보고서는 수학적으로 드러나는 위험과 문헌의 측정 한계에 기반한 금지 조건을 제안한다.
- **계수와 데이터 공백:** 독립적으로 측정된 BG 웨이퍼 $B,K,C,M,p$의 범위, 휠-테이프-냉각수의 상호작용 계수, 완전한 paired radial map 및 SSD와 센서 불확도가 함께 공개된 데이터, 사전 합격치로 통과한 신규 홀드아웃 결과 not found. 일부 논문 원문/그림 접근 제한 때문에 확인하지 못한 수치는 넣지 않았다.
- **결정:** TAKT의 공통 물리 엔진에 '후보'로 등록할 최소 모델 및 검증 계약은 제시했다. 실제 장비 운전 범위는 사용자의 설비 데이터가 없으므로 지정하지 않았고, 제안 시험의 속도 및 공차는 실제 승인 사양으로 사용할 수 없다.

## 8. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| 변경 권고 | 직접 지원 출처 |
|---|---|
| S112-C01. 기하 단독 모델의 외주 잔류 높이 오차를 별도 지표로 반증 | https://doi.org/10.1016/j.jmatprotec.2021.117390 ; https://doi.org/10.1016/j.ijmachtools.2004.09.020 |
| S112-C02. 휠 상태와 노즐 실제 공급을 기록하고 고정/단조 계수의 전역 적용을 금지 | https://doi.org/10.1016/S0890-6955(00)00101-2 ; https://doi.org/10.1016/S0890-6955(01)00123-7 |
| S112-C03. 공유 컴플라이언스·실제 제거율 독립 측정, 식별 불가 계수를 표시 | https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; https://doi.org/10.3390/inventions5040062 |
| S112-C04. feed·rpm·힘의 단조 품질 레버 및 무효 결과의 효과 0 단정을 금지 | https://doi.org/10.1016/S0890-6955(98)00079-0 ; https://doi.org/10.1007/s40436-020-00291-5 ; https://doi.org/10.9725/kts.2025.41.6.288 |
| S112-C05. SSD, 거칠기, 응력, 균열 미검출을 별도 상태·검증으로 분리 | https://doi.org/10.1016/j.mssp.2022.106570 ; https://doi.org/10.1088/0268-1242/18/4/311 ; https://doi.org/10.1088/0268-1242/23/7/075038 |
| S112-C06. 외주 링/지지체 별도 적용 영역, Fig. 13 최대오차와 측정 불확도를 실제 사용 예산에 대조 | https://doi.org/10.1177/16878140211050488 ; https://www.keyence.com/products/sensor/positioning/gt2/models/gt2-s5/ |
| S112-C07. 파손/칩핑을 started 분모에 보존하고 TTV 생존자 편향 차단 | https://doi.org/10.1016/j.ijmachtools.2012.08.002 |
| S112-C08. PLS 역변환은 장비 조건별 검증, 0.1 µm 검출한계를 오차 허용치로 사용 금지 | https://doi.org/10.1016/j.mssp.2022.106570 ; https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022120615105283.pdf |
| S112-C09. 전체 맵/반경 평균/절대 두께/외주 편차에 서로 다른 판정 항목 부여 | https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://doi.org/10.1016/j.jmatprotec.2021.117390 |
| S112-C10. 순서 반전 홀드아웃을 추가하고 계측 불확도·판정 위험·공차를 결과 전에 확정, 기존 공개 사례는 재현으로만 집계 | https://doi.org/10.4028/www.scientific.net/AMR.76-78.445 ; https://doi.org/10.1177/16878140211050488 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.iso.org/sites/JCGM/GUM-introduction.htm |
