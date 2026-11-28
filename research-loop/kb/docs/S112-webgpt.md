---
id: S112-webgpt
question_id: S112
domain: semiconductor-processes
source: webgpt
title: 뒷면 연삭의 두께 편차와 냉각수 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_BACKGRIND 행의 공정 모델·실측 연결 한계
---
# S112 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S112 연구 보고서 — 웨이퍼 백그라인딩 후 최종 두께 편차를 예측하는 축약 물리 모델

조사일: 2026-11-28. 대상: 이산시간 제조 시뮬레이터의 단위 공정 물리 모델 및 독립 실험 검증 라이브러리.

## 0. 결론 및 채택 판정

**추천 모델은 회전 인피드 연삭의 기하학적 가공 한계면(envelope)과 정상 연삭력에 의한 탄성 처짐, 스파크아웃(spark-out)의 1차 지연을 결합한 반경별 두께 상태 모델이다.** 물질 제거량은 각 반경 구간의 면적과 실제 두께 감소량으로 보존하고, 척 형상·축 기울기·숫돌 마모·열 및 계측 오프셋을 명시적으로 분리한다. 표면 아래 손상(subsurface damage, SSD)은 별개의 관측량과 상태로 관리한다. 이것은 본 보고서가 제안하는 구성이지, 모든 웨이퍼 장비에서 독립 검증된 하나의 문헌 모델은 아니다.

직접 근거: Liu, Tao, Zhao, Lu(2022)의 웨이퍼 두께 형상 및 기울기 실험 https://doi.org/10.3390/ma15124230 ; Lu 등(2020)의 웨이퍼 회전 인피드 제거 기하 https://doi.org/10.1299/jamdsm.2020jamdsm0095 ; Yin 등(2018)의 웨이퍼 스파크아웃 및 탄성 회복 관찰 https://doi.org/10.1016/j.npe.2018.09.003 ; Hashimoto(2020), Hashimoto와 Iwashita(2020)의 다른 연삭 형상에 대한 동적 모델 https://doi.org/10.3390/inventions5030046 및 https://doi.org/10.3390/inventions5040062 .

| 판정 대상 | 현재 판단 |
|---|---|
| 반경별 두께, 제거 부피, TTV 계산 | 채택 권고. 기하·수치 검증 가능 |
| 척/스핀들 자세로 인한 반경 형상 | 채택 권고. 공개 웨이퍼 실험 있음: https://doi.org/10.3390/ma15124230 |
| 탄성 지연 + 스파크아웃 | 조건부 채택. 웨이퍼의 탄성 회복 관찰은 있으나 대상 장비의 계수는 별도 측정: https://doi.org/10.1016/j.npe.2018.09.003 ; https://doi.org/10.3390/inventions5040062 |
| 마모/냉각수의 정량 반영 | 계측·교정 전까지 미검증. 특정 휠의 마모 실험은 존재: https://patents.google.com/patent/US6394888B1 |
| SSD 절대 깊이 예측 | 보조 모델로만 조건부 채택. 절삭 깊이·결정방향·손상 정의에 의존: https://doi.org/10.1016/j.cap.2019.02.015 |
| 실제 장비에서 최종 두께 및 TTV 정확도 승인 | 보류. 완전한 공개 입력 이력·동일 웨이퍼 전후 맵·추적 가능한 불확도를 함께 제공한 블라인드 데이터 세트: not found |

### 0.1 범위, 조사 방법, 근거 등급

일반 웹 검색을 사용했다. 영문 및 중국어 저널, 일본 J-STAGE, SEMI 공식 페이지, 계측 제조사, 공인 계측 가이드, 학술 원문 및 특허를 검색했다. 검색어 예: wafer backside grinding TTV radial thickness; rotary in-feed grinding material removal; grinding time constant spark-out compliance; subsurface crack radial distribution; wafer grinding stiffness; SEMI MF1530/MF533; 工件旋转法磨削硅片 磨粒切削深度. 공개 HTML, PDF 및 출판사 본문 색인을 읽었다. 일부 출판사 직접 열람은 403/429 또는 캡차로 차단되었으며, 해당 경우 검색에 제공된 본문/초록과 대체 공개 원문만 사용했다. Liu(2022) 및 Yin(2019)의 PDF 그림 스크린샷 요청은 캐시 오류였으므로 도표 좌표의 정밀 판독을 주장하지 않는다. KLA 계측 데이터시트의 표는 PDF 페이지 이미지까지 확인했다. SEMI 최신판 유료 전문은 구매하지 않았다. 체계적 문헌고찰 전체를 완료했다는 뜻은 아니다.

- **[확립]**: 정의, 보존 관계, 해당 논문 실험이 직접 관찰한 조건별 결과. 실험이 확인한 사실을 다른 장비의 보편 법칙으로 확대하지 않는다.
- **[관행]**: 장비 업체 운용 지침, 일반적으로 사용되는 절차·계측 방식. 제조사 권고는 독립 시험의 대체물이 아니다.
- **[논쟁/제한]**: 문헌 간 결과 또는 해석 차이, 센서 편향, 비선형성, 전이 가능성의 불확실성.
- **[제안]**: 이산시간 구현, 실험 설계, 판단 계약 등 본 보고서가 도출한 사항. 식의 물리적 근거 URL을 제공하되 문헌에 동일 구현이 실려 있다는 의미는 아니다.
- **not found**: 이번 조사에서 요청된 근거를 찾지 못했거나 전문에서 직접 확인하지 못했다는 표시. 0, 불가능 또는 존재하지 않음을 뜻하지 않는다.

가정: 원형 단결정 Si 웨이퍼의 전면이 진공 척 또는 보호 테이프로 지지되는 평면 백그라인딩을 우선한다. 고정 좌표의 면내 반경을 사용하고, 웨이퍼 전면부터 후면까지의 Si 자체 두께를 대상으로 한다. SOI, 금속 범프, TSV, 캐리어 접합, 외주 링 보존 방식 및 후속 CMP/식각은 기본 모델과 별개로 다룬다. 장비별 레시피·휠·테이프·제품 사양이 제공되지 않았으므로 범용 합격 수치를 가정하지 않는다. 내부 계산 예는 모두 연구용 제안이다.

## 1. (a) 공정 경계 및 계측

### 1.1 공정의 물리 경계

[확립/관행] 회전 인피드 방식은 웨이퍼를 진공 척에 지지하고, 오프셋 배치된 컵형 다이아몬드 숫돌과 웨이퍼를 회전시키면서 숫돌을 축 방향으로 이송해 Si를 제거한다. Liu 등(2022) §2.1, Fig. 1 및 Lu 등(2020) §2~3을 참조한다. 두 단계 이상으로 거친 연삭과 정밀 연삭을 구분할 수 있다. Yin 등(2018) §2는 정지 이송 상태의 스파크아웃을 별도로 시험한다. 보호 테이프가 손상과 형상에 영향을 줄 수 있다는 실험은 Dong 등(2021)에 있다. 출처: https://doi.org/10.3390/ma15124230 ; https://doi.org/10.1299/jamdsm.2020jamdsm0095 ; https://doi.org/10.1016/j.npe.2018.09.003 ; https://doi.org/10.1007/s11465-020-0624-0 .

[제안] 경계의 시작은 전 공정에서 넘겨받은 웨이퍼의 실제 초기 두께 맵, 전면 구조 및 테이프/캐리어, 숫돌 상태, 척 형상, 레시피가 확정된 시점이다. 접촉 전 영점 설정과 접근, 거친 연삭, 정밀 연삭, 스파크아웃, 상승·분리, 세정·건조·온도 안정, 지정된 테이프 상태의 오프라인 계측까지 추적한다. CMP/화학적 스트레스 제거 또는 다이싱은 다음 공정이다. 테이프 제거 전후는 각각 별도 관측 조건으로 저장한다. 이 경계는 위 논문과 SEMI MF1530의 청정·건조 조건을 반영한 설계 제안이다. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning .

### 1.2 입력·센서·추적 기록

아래는 모델에 필요한 계측 계약이다. 측정기 선택·로그 방식은 제안이며 특정 제조사의 장비 전체가 해당 센서를 기본 제공한다는 주장이 아니다.

| 입력/상태 | 단위 | 측정 및 기록 방식 | 근거 및 빈칸 |
|---|---|---|---|
| 웨이퍼 ID, 반경 R, 결정면/방향 | mm, 분류 | 초기 두께를 좌표별로 계측하고 노치 기준 각도와 위치를 등록 | SEMI MF1530은 M20 좌표 표준을 참조: https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; 결정방향: https://doi.org/10.1016/j.npe.2018.09.003 |
| 축 이송 명령 z_cmd(t), 실제 축 위치 z_enc(t), 이송속도 f | µm, µm/s | NC/엔코더 실제 위치의 시간차로 f를 구하고 영점·접촉 시각·축 방향을 기록. 명령과 실제 제거율을 분리 | https://doi.org/10.3390/inventions5030046 ; https://doi.org/10.3390/ma15124230 |
| 숫돌 스핀들 n_s(t), 척 n_w(t), 방향 | rpm | 회전 엔코더 또는 속도계. 명령값과 측정값, 회전방향, 휠 외경/유효 지름 기록 | https://doi.org/10.1299/jamdsm.2020jamdsm0095 ; https://doi.org/10.1016/j.npe.2018.09.003 |
| 숫돌 상태 W | µm, 분류, mm³, 무차원 | 숫돌 ID, mesh/실제 입경 분포, 결합재, 기공, 누적 제거 부피, 드레싱 이력, 축방향 마모, 런아웃 기록. 별도 시험으로 마모 부피 및 연삭비 G 확인 | https://patents.google.com/patent/US6394888B1 ; https://www.sciencedirect.com/science/article/pii/S0890695506000538 ; 장비 공통 마모 임계치 not found |
| 냉각수 유량 q(t), 온도 T_c(t), 수질 | L/min, °C | 가공 노즐 상류에 교정된 유량계, 입구 온도계. 연삭수와 베어링 냉각수 분리. 실제 토출량 및 유량 경보 기록 | DISCO 운용 지침: https://www.disco.co.jp/eg/support/machine_trouble/ ; 유량 실험 조건 https://doi.org/10.1007/s11465-020-0624-0 ; 최적 보편 유량 not found |
| 정상력 F_n, 접선력 F_t, 순수 연삭동력 P_g | N, W | 정적 교정된 힘 센서/동력계로 기준 시험; 스핀들 전류/전력은 별도 영부하 기준과 변환 교정 | Qin 등(2021), 4개 박막센서: https://doi.org/10.1016/j.ymssp.2020.107550 ; Tao 등(2023), 3축 힘: https://doi.org/10.1016/j.ijmecsci.2023.108530 |
| 척·스핀들 기하와 강성 | µm, rad, N/µm | 척 반경 형상, 축 자세, 정적 하중-변위 곡선, 테이프 포함/미포함 조건별 측정 | https://doi.org/10.3390/ma15124230 ; https://doi.org/10.2493/jjspe.59.1985 ; https://doi.org/10.1007/s11465-020-0624-0 |
| 초기/중간/최종 두께 h(r,θ,t) | µm | 인라인 두께계로 시간 이력, 오프라인 양면 또는 적절한 광학 두께계로 전후 공간 맵. Si와 테이프/캐리어 층 두께를 구분 | https://doi.org/10.1115/1.4044417 ; https://doi.org/10.3390/ma15124230 ; https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50 |
| 손상/응력 | µm, MPa, 분류 | 단면 현미경·TEM, 방향과 채취 위치 지정. 균열 깊이, 비정질 층, 전위, 응력을 혼합하지 않음 | https://doi.org/10.1016/j.npe.2018.09.003 ; https://www.jos.ac.cn/en/article/id/4ae13734-cbeb-478e-b918-acc98263b8e7 ; https://doi.org/10.1115/1.4044417 |

[제안] 수집 데이터의 최소 행은 wafer_id, machine_id, wheel_id, tape_id, stage, time_s, z_cmd_um, z_enc_um, spindle_rpm, chuck_rpm_signed, normal_force_N, tangential_force_N, power_W, idle_power_W, coolant_L_min, coolant_C, chuck_vacuum, alpha_rad, beta_rad, wheel_wear_um, gauge_um, sensor_id, calibration_id, validity_flag이다. 두께 맵은 wafer_id, time_s, r_mm, theta_rad, h_um, support_condition, temperature_C, u_um, gauge_id로 별도 저장한다. 모든 원시 기록의 시간 동기를 검증하고 단위 변환 전 원본도 보존한다. 로깅 주기·센서 정확도의 장비 공통 최소값은 not found. 이 계약은 위 계측 문헌과 JCGM 100 계측 불확도 지침에 기반한 제안이다. https://www.iso.org/sites/JCGM/GUM-introduction.htm .

냉각수 사용량의 정의(단위 환산, 제안):

$$
V_{\mathrm{water}}=\sum_k q_k\frac{\Delta t_k}{60}\quad[\mathrm{L/wafer}].
$$

여기서 $q_k$는 L/min, $\Delta t_k$는 s. 대상 웨이퍼에 실제 분배된 노즐의 공급량만 합산한다. 다중 장비 공유 유량을 전체 웨이퍼에 중복 부과하지 않는다. 재순환이면 노즐 통과량과 신수 사용량을 별도 관리한다. 근거: 장비 공급수의 적정 유량이 공정별로 다르다는 DISCO 지침 https://www.disco.co.jp/eg/support/machine_trouble/ . 식은 유량 적분 정의다.

## 2. (b) 표준, 출력 정의, 지배식

### 2.1 두께·평탄도 표준 및 관측량

| 표준/가이드 | 확인된 범위 | 적용 판단 |
|---|---|---|
| SEMI MF1530-0707 (Reapproved 0824), 2024 재승인 | 자동 비접촉 주사, 청정 건조 상태, 지름 ≥50 mm, 두께 약 ≥100 µm. 자유 상태의 형상을 직접 재는 표준은 아님 | 100 µm 미만에 적용한다고 자동 주장하지 말고 검증된 대체 계측·사양을 마련. 전문 세부 정밀도·절차 not found. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning |
| SEMI MF533-0310 (Reapproved 1023), 2023 재승인 | 플랫 웨이퍼(≤200 mm) 5점, 노치 웨이퍼(≥200 mm) 5점 또는 9점 패턴. 접촉/비접촉 계측 | 희소점 두께 편차와 전체 맵 TTV를 같은 지표로 혼용하지 않는다. https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers |
| SEMI M1, M20, M59, MF1390 | MF1530 공식 페이지에서 각각 연마 Si 웨이퍼 규격, 좌표계, 용어, warp 계측을 참조 | 최신 전문 조항·초박막 후공정 일괄 합격치 not found. https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning |
| JCGM 100:2008, JCGM 106:2012 | 측정 불확도 표현 및 불확도를 고려한 적합성 판단 | 모델 검증과 제품 합격 판정의 불확도 계약에 활용. https://www.iso.org/sites/JCGM/GUM-introduction.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

[확립/정의] 좌표가 대응되는 Si 전면과 후면 간 국소 두께 $h_j$ [µm]를 사용한다. 영역 $\Omega$는 측정 위치 집합, 엣지 제외 폭, 노치 처리, 지지 상태가 정해진 영역이다. 다음은 시뮬레이터에서 선언할 metric 정의이며 SEMI 최신 유료 전문을 그대로 인용한 것이 아니다.

$$
\mathrm{TTV}_{\Omega}=\max_{j\in\Omega}h_j-\min_{j\in\Omega}h_j,\qquad
\bar h_A=\frac{\sum_i A_i h_i}{\sum_i A_i},\qquad
e_{\mathrm{target}}=\bar h_A-h_{\mathrm{target}}.
$$

$A_i$는 mm²의 면적 가중치, TTV와 평균·목표 오차는 µm. 면적 평균 분모는 유효 계측 영역의 총면적이다. 이산화된 5점/9점이라면 산출물 이름에 sampled TTV 또는 5-point variation을 표시한다. 표준 근거: 위 MF1530/MF533 URL; 실험 적용 https://doi.org/10.3390/ma15124230 .

[제안] 반경 평균 $\bar h(r_i)=(1/M_i)\sum_{j=1}^{M_i}h(r_i,\theta_j)$에서 $M_i$는 해당 반경의 유효 각도 표본 수이고, 각도가 등간격이 아니면 각도 가중평균을 쓴다. $\mathrm{TTV}_{r}=\max_i\bar h(r_i)-\min_i\bar h(r_i)$는 반경 평균 형상의 범위이다. 같은 측정 집합이라면 전체 맵 TTV 이하이며, 방위각 요동을 숨길 수 있다. 논문에서 반경별 평균을 실제 사용한 예: Liu 등(2022) §4.3 Fig. 17 https://doi.org/10.3390/ma15124230 . 단일 표면 높이 PV, 거칠기 Ra, bow/warp, 두께 TTV는 다른 관측량으로 관리한다. Dong 등(2021)의 PV 데이터를 그대로 Si TTV로 해석하지 않는다. https://doi.org/10.1007/s11465-020-0624-0 .

반경 형상 성분의 제안 정의:

$$
\delta_1=\bar h(0)-\bar h(R_e),\quad
L(r)=\bar h(0)+\frac{r}{R_e}\{\bar h(R_e)-\bar h(0)\},\quad
\delta_2=\max_{0\le r\le R_e}|\bar h(r)-L(r)|.
$$

$R_e$는 유효 측정 반경 [mm], $\delta_1$은 부호 있는 센터-엣지 두께차, $\delta_2$는 직선 성분 제거 후 최대 절대 수직 잔차 [µm]이다. Liu 등(2022) Fig. 2의 중심-외주 차와 선분 이격 거리 개념을 계산 편의를 위해 수직 잔차로 구현한 것이다. 논문 자체는 선분까지의 거리라는 표현을 사용하므로 엄밀 비교 시 단위가 통일된 좌표에서 수직/수선거리 정의를 확인해야 한다. https://doi.org/10.3390/ma15124230 .

### 2.2 물질 제거의 보존식 및 기하학적 한계면

[제안/보존 관계] 유효 웨이퍼를 동심원 구간으로 나눈다. $r_{i-1},r_i$ [mm]는 구간 경계, $A_i=\pi(r_i^2-r_{i-1}^2)$ [mm²], $h_{i,k}$ [µm]는 구간 평균 Si 두께, $v_{i,k}$ [µm/s]는 실제 국소 제거속도다. 시간간격 $\Delta t$ [s]마다

$$
h_{i,k+1}=h_{i,k}-\Delta a_{i,k},\qquad
\Delta a_{i,k}=\int_{t_k}^{t_{k+1}}v_i(t)\,dt\ge0.
$$

$$
\Delta V_{\mathrm{Si},k}=10^{-3}\sum_i A_i\Delta a_{i,k}\quad[\mathrm{mm^3}],\qquad
Q_{\mathrm{Si},k}=\frac{\Delta V_{\mathrm{Si},k}}{\Delta t}\quad[\mathrm{mm^3/s}].
$$

$10^{-3}$은 µm→mm의 환산. 원형 전면이 균일하게 실제 속도 $v$로 얇아지는 경우 $Q=10^{-3}\pi R^2 v$; 편차·부분접촉 시 구간식을 써야 한다. 밀도 $\rho$ [kg/mm³]가 확인된 경우 $\Delta m=\rho\Delta V$; 실제 질량 검증에는 테이프·수분·오염을 제거하거나 따로 측정한다. 기하학적 뒷받침: Lu 등(2020), 웨이퍼 인피드 연삭에서 칩 형상이 반경에 따라 달라지는 분석 https://doi.org/10.1299/jamdsm.2020jamdsm0095 . 보존식 자체는 본 보고서의 단위·기하 유도다.

[확립된 기하/제안 구현] 무부하 가공 한계 두께 $g_i(t)$ [µm]를 정의한다. $g_i$는 숫돌의 절삭면과 지지된 웨이퍼 전면의 간격을 뜻하며, 아래 식은 축 방향 양의 이송이 두께를 줄이는 부호 convention이다.

$$
g_i(t)=g_{0}-z_{\mathrm{feed}}(t)+b_{\mathrm{chuck},i}+b_{\mathrm{tilt},i}(\alpha,\beta)+w_z(t)+b_{\mathrm{thermal},i}(t).
$$

$z_{\mathrm{feed}}$ [µm]는 기준 접촉점으로부터의 실제 축 인피드(아래 방향 양수), $g_0$ [µm]는 기준면 간격, $b_{\mathrm{chuck},i}$는 척·테이프 형상에 따른 부호 있는 두께 오프셋, $b_{\mathrm{tilt},i}$는 축 자세 효과, $w_z$는 축방향 숫돌 마모로 증가하는 간격, $b_{\mathrm{thermal},i}$는 열변형에 따른 간격이다. 각 항 µm. 보정 방향은 장비 좌표에서 측정한다. 숫돌 접촉면의 위치를 직접 측정한 입력이라면 동일 마모·열 오프셋을 다시 더하지 않는다.

Liu 등(2022) §2.2~3.3은 숫돌 끝단의 원호를 동차좌표 변환하여 웨이퍼 프로파일을 계산한다. 좌표 원호 $\mathbf p_0=(x_0,y_0,z_0,1)^T$에 대해

$$
\mathbf p=T_\alpha T_\beta T_{\mathrm{xy}}\mathbf p_0,\quad
r=\sqrt{x^2+y^2}.
$$

여기서 $T_\alpha,T_\beta$는 각각 x축 및 y축 회전행렬, $T_{\mathrm{xy}}$는 위치 이동행렬; 길이 좌표 mm, 삼각함수 입력 rad. 변환된 절삭 원호의 z를 반경별 회전 포락면으로 평가해 척 지지면과의 간격을 얻는다. 논문 Fig. 3~4 및 식 (1)~(7)의 원호·배치 정의를 그대로 적용하거나 CAD에서 실제 접촉 경로를 계산한다. 완전히 다른 오프셋 또는 외주 링 보존 공정은 원호 모델을 재구성해야 한다. 출처: https://doi.org/10.3390/ma15124230 ; https://doi.org/10.1016/j.mssp.2021.106344 .

더 작은 실행 모델을 위한 근사(본 보고서의 제안):

$$
b_{\mathrm{tilt},i}=a_\alpha\alpha\,x_i+
(c_\alpha\alpha+c_\beta\beta)\psi(x_i),\qquad x_i=r_i^\ast/R_e,\quad \psi(x)=4x(1-x).
$$

$r_i^\ast$는 구간 대표 반경 [mm], $a_\alpha,c_\alpha,c_\beta$는 µm/rad, $\psi$는 무차원이며 중심/엣지에서 0, 중간에서 최대 1. 여기서는 절대 오프셋을 중심에 따로 저장한다. 이 포물선은 저차 근사이며 Liu 논문의 정확한 원호 형상이라고 주장하지 않는다. 형상 계수는 척/휠 기하로부터 산출하거나 별도 기울기 실험에서 결정한다. 서로 다른 $\alpha,\beta$를 별도로 바꾼 후 결합 실험으로 교차 성분을 검증한다. Liu 등(2022) Fig. 6~10은 $\delta_2$에 대한 자세 성분의 결합을 보고한다. https://doi.org/10.3390/ma15124230 .

### 2.3 탄성 지연과 스파크아웃: 권장 동역학

[확립/전용 조건부] 인피드 연삭에서 실제 제거는 기계 및 휠의 탄성 처짐으로 지령 이송보다 늦어질 수 있다. Hashimoto(2020)와 Hashimoto & Iwashita(2020)는 원통/센터리스 플런지 연삭에서 1차 지연 및 힘·처짐의 스파크아웃 응답을 전개하고 시험했다. Yin 등(2018)은 회전 웨이퍼 연삭의 스파크아웃에서 탄성 복원에 의한 추가 가공을 설명했다. 두 형상 간 시정수의 수치적 전용은 검증되지 않았다. https://doi.org/10.3390/inventions5030046 ; https://doi.org/10.3390/inventions5040062 ; https://doi.org/10.1016/j.npe.2018.09.003 .

[제안] 최소 상태 모델은 두께 $h_i$와 숫돌 축방향 마모 $w_z$를 보유한다. 접촉 중 남은 간극/처짐을 $d_i=[h_i-g_i]_+$로 둔다. $[x]_+=\max(0,x)$. 정상력의 국소 선형화와 유효 강성의 정의:

$$
F_{n,i}=B_i v_i,\qquad d_i=C_iF_{n,i},\qquad
K_i=1/C_i,\qquad \tau_i=B_i C_i=\frac{B_i}{K_i}.
$$

$F_{n,i}$ [N]는 해당 구간에 할당된 정상 연삭력, $B_i$ [N·s/µm]은 제거속도당 힘의 유효 계수, $C_i$ [µm/N]는 유효 컴플라이언스, $K_i$ [N/µm]는 유효 강성, $\tau_i$ [s]는 시정수다. $B_i,K_i>0$이어야 한다. 이것은 작동점 주위의 선형 근사이지 보편 실리콘 재료 물성이 아니다. 따라서

$$
\frac{dh_i}{dt}=-v_i=-\frac{[h_i-g_i]_+}{\tau_i}.
$$

같은 장비 전역 힘을 각 구간의 힘으로 중복 넣으면 안 된다. 독립 구간 $K_i$는 공간축약된 유효 계수이므로 측정/모델에 부합할 때만 사용한다. 보다 물리적인 확장은 공통 기계 처짐 $C_m\sum_jF_{n,j}$와 국소 접촉 처짐 $C_{c,i}F_{n,i}$를 함께 사용한다.

$$
h_i-g_i=C_m\sum_{j\in\mathrm{contact}}F_{n,j}+C_{c,i}F_{n,i}
$$

접촉 구간에서만 등식을 적용하고, 비접촉 구간은 $v_i=F_{n,i}=0$으로 둔 뒤 비음수 제약을 만족하는 활성집합을 계산한다. 공통 힘의 합은 센서 전체 힘과 비교한다. 단일 접촉 경로에서는 $C_{\mathrm{eq}}=1/K_m+1/K_c$ (필요시 테이프의 별도 컴플라이언스 추가). Hashimoto & Iwashita(2020) 식 (34),(35)의 $T=(F_n/f_i)(1/k_m+1/k_c)$를 웨이퍼 이산화에 대응시킨 설계다. https://doi.org/10.3390/inventions5040062 . 다중 반경 결합행렬의 웨이퍼별 독립 실측 범위: not found.

**정확한 시간 업데이트(국소 상수 계수, 일정 이송).** 한 구간에서 $g(t)=g_k-f_{\mathrm{eff}}(t-t_k)$, $f_{\mathrm{eff}}\ge0$, 접촉이 지속된다면 $d=h-g$이고 $\dot d=f_{\mathrm{eff}}-d/\tau$이다. 이를 적분하면

$$
d_{k+1}=f_{\mathrm{eff}}\tau+(d_k-f_{\mathrm{eff}}\tau)e^{-\Delta t/\tau},
\qquad h_{k+1}=g_{k+1}+d_{k+1}.
$$

$g_{k+1}=g_k-f_{\mathrm{eff}}\Delta t$. 실제 제거량은 $h_k-h_{k+1}$. 이송 명령 $f$와 유효 한계면 이동 $f_{\mathrm{eff}}=-\dot g$는 숫돌 마모·열·기하 변화 때문에 다를 수 있다. 시작이 비접촉이면 접촉 시각 $t_c=(g_k-h_k)/f_{\mathrm{eff}}$가 스텝 내부일 때만 그 이후를 적분한다. 후퇴로 접촉이 끊기거나 숫돌이 상승하면 제거를 정지한다. 불연속 레시피, 급격한 마모 또는 $\tau$ 변화에서는 이벤트 경계에서 스텝을 분할하고 재계산한다. 제안식은 Hashimoto(2020)의 램프/스텝 해를 축 방향 두께 문제로 유도했다. https://doi.org/10.3390/inventions5030046 .

스파크아웃($f_{\mathrm{eff}}=0$, 휠이 접촉 방향에서 그대로 회전, 다른 오프셋 일정):

$$
d(t_s)=d(0)e^{-t_s/\tau},\qquad
h(t_s)-g=d(t_s),\qquad
\Delta a_{\mathrm{spark}}=d(0)(1-e^{-t_s/\tau}).
$$

$t_s$는 유지 시간 [s]. 모델상 $t_s=3\tau$에서 약 95% 감소하는 것은 지수식의 계산값이지 실제 웨이퍼 품질 보장이 아니다. 휠 접촉 강성이 낮은 하중에서 변한다면 $\tau(F)$로 전환하고 단일 지수 근사를 강제하지 않는다. https://doi.org/10.3390/inventions5040062 .

목표 두께 근처에서 목표값을 강제로 대입하는 방식($h\leftarrow h_{\mathrm{target}}$)은 금지한다. 스파크아웃 종료 후 $h-g$가 남을 수 있고, 상대 자세·마모 때문에 $g$ 자체가 목표와 다를 수 있다. 인라인 게이지가 종료를 결정하면 제어기 지연, 샘플 시각, 종료점 및 오프라인 계측과의 차이를 로그로 구분한다. 검증 근거: https://doi.org/10.3390/inventions5030046 ; https://doi.org/10.3390/ma15124230 .

### 2.4 힘, 회전수, 냉각수, 마모의 연결

[제안] 휠 유효 지름 $D_s$ [mm], 스핀들 속도 $n_s$ [rpm]에서 원주속도는

$$
v_s=\frac{\pi(D_s/1000)n_s}{60}\quad[\mathrm{m/s}].
$$

스핀들 순수 연삭동력이 알려져 있다면 $P_g=P_{\mathrm{loaded}}-P_{\mathrm{idle}}$ [W] (모터 효율, 부하별 손실이 필요하면 교정), 유효 접선력 $F_t\approx P_g/v_s$ [N], 실제 제거율 $Q_{\mathrm{Si}}>0$에서 비연삭 에너지

$$
u=\frac{P_g}{Q_{\mathrm{Si}}}\quad[\mathrm{J/mm^3}].
$$

정상/접선력비 $\eta=F_n/F_t$ (무차원)를 독립 힘 센서로 교정한 경우 $F_n\approx\eta u Q_{\mathrm{Si}}/v_s$. 균일 제거속도 $v$에서 $B\approx\eta u\,10^{-3}\pi R^2/v_s$ [N·s/µm]. 이 관계는 에너지 정의와 힘-동력 관계에서 유도한 축약식이다. 플런지 연삭의 에너지/힘/시정수 근거: https://doi.org/10.3390/inventions5040062 ; 웨이퍼 힘의 직접 측정 및 비연삭 에너지 최적화: https://doi.org/10.1016/j.ymssp.2020.107550 . 컵 숫돌의 정확한 국소 상대속도는 웨이퍼 회전, 접촉 원호, 회전 방향의 함수이므로 단일 원주속도를 쓰는 식은 총동력 기반 1차 추정에 한정한다. https://doi.org/10.1299/jamdsm.2020jamdsm0095 .

$B_i=B_i(n_s,n_w,W,q,T_c,\mathrm{stage})$ 또는 $u,\eta$를 운전점별 표나 저차 회귀로 추정한다. 유량, 휠 사용량, 속도에 임의의 선형 배수를 넣지 않는다. $Q\rightarrow0$이면 에너지율의 분모가 작아져 계산을 중지하거나 저하중 전용 모델을 사용한다. 웨이퍼 힘의 절삭/미끄럼 및 마모 영향에 대한 직접 연구: Sun 등(2016) https://doi.org/10.1016/j.ijmachtools.2016.07.009 ; Tao 등(2023) https://doi.org/10.1016/j.ijmecsci.2023.108530 .

마모의 제안식:

$$
G=\frac{\Delta V_{\mathrm{Si}}}{\Delta V_{\mathrm{wheel}}},\qquad
\Delta w_z=\frac{1000\,\Delta V_{\mathrm{Si}}}{G A_{\mathrm{wheel,wear}}}.
$$

$G$는 동일 관측기간의 무차원 연삭비, $A_{\mathrm{wheel,wear}}$는 마모가 균일하다고 가정한 숫돌 세그먼트 유효 단면적 [mm²], $\Delta w_z$ [µm]. 외주 마모, 비균일 마모, 드레싱은 별도 측정한다. 휠의 퇴화는 단순 길이 손실 외에도 결합재·입자 파쇄·둔화와 관련 있으므로 $G$만으로 날카로움을 예측하지 않는다. 특허 실험의 $G$ 및 마모 예: https://patents.google.com/patent/US6394888B1 ; 리뷰: https://www.sciencedirect.com/science/article/pii/S0890695506000538 . 냉각수 부족시 burn/제거력 변화의 보편 수치 모델: not found. 업체는 공정에 맞춰 연삭수 유량과 온도를 관리하도록 권고한다: https://www.disco.co.jp/eg/support/machine_trouble/ .

### 2.5 별도 손상 모델

[확립/제한] Si 손상에는 균열, 전위, 잔류응력, 비정질화 등 상이한 종류가 포함된다. 휠 입도·결정방향·가공조건에 따른 손상 차이가 관찰되었다. Yin 등(2018), Zhang 등(2019), Zhang Yinxia 등(2008): https://doi.org/10.1016/j.npe.2018.09.003 ; https://doi.org/10.1016/j.cap.2019.02.015 ; https://www.jos.ac.cn/en/article/id/4ae13734-cbeb-478e-b918-acc98263b8e7 .

[제안] 각 구간의 특정 손상 정의 $D_i$ [µm]에 대해 최대 잔류 손상 깊이를 다음과 같이 추적하는 것을 초기 후보로 삼는다.

$$
D_{i,k+1}=\max\bigl(0,D_{i,k}-\Delta a_{i,k},D_{\mathrm{new},i,k}\bigr).
$$

$D_{\mathrm{new},i,k}$는 새 가공면 아래의 새 손상 깊이 [µm], $\Delta a$는 제거량 [µm]. 동일 위치의 이전 손상 일부가 새 제거면 아래 남는 경우를 보존하는 기하적 장부이며, 실제 균열 전파·중첩·치유를 완전하게 모델링하지 않는다. $D_{\mathrm{new}}$는 가공 접촉 시만 발생하도록 하고, 초깃값과 방향별 최대/평균 정의를 고정한다. 결함 성장 또는 비균일 손상이 중요한 경우 이 식은 실패한다. 힘-균열 깊이 연결 근거: https://doi.org/10.1016/j.ijmachtools.2016.07.009 ; 절삭 깊이·결정 방향 모델: https://doi.org/10.1016/j.cap.2019.02.015 . 독립 실측으로 재현 가능한 보편 손상식 계수: not found. 따라서 SSD 정량 모델은 TTV 모델의 승인과 분리한다.

## 3. (c) 공개 수치, 계수 측정 조건, 작동 범위 및 외삽 금지

### 3.1 공개 실측/보고값과 수치적 의미

아래는 단일 연구 조건에서 보고된 수치다. 교정 없이 모델의 기본 상수로 채택하지 않는다. 범위 표기의 양 끝은 동일 조건 또는 자료에서 관찰한 값이지 장비 전체의 허용 범위가 아니다.

| 물리량/지표 | 값 | 측정 조건 및 근거 등급 | 출처 |
|---|---:|---|---|
| 연삭축–회전 테이블 루프 강성 | 150 N/µm (단일 보고값) | Abe 등 1993, 초정밀 연성모드 연삭기. 10 nm 휠헤드 인칭 분해능, 보고 TTV 0.55 µm, 전위층 약 0.5 µm. 접촉 포함 동적 유효 강성과는 구별; 하중별 원시 곡선·불확도 not found | https://doi.org/10.2493/jjspe.59.1985 |
| 웨이퍼용 공기정압 스핀들 축/반경 강성 설계값 | 축 800–1000, 반경 90–110 N/µm | Xu, Kang, Zhu, Dong, Li(2025), 로터 모델에 따른 설계 기준. 전체 루프의 독립 실측 범위가 아님. 설계 조건 및 근거 공개 초록 | https://doi.org/10.3901/JME.2025.05.108 |
| 원통 플런지 연삭 시정수 | 8.2–17 s | Hashimoto & Iwashita 2020 §4.1 Fig. 21, 폭당 제거율 2.0→0.25 mm³/(mm·s)에서 동력 응답. 보고 추정 정상력/폭 0.46–2.36 N/mm. 원통 시험이며 웨이퍼 상수 아님 | https://doi.org/10.3390/inventions5040062 |
| 센터리스 유리 연삭 시정수 | 약 4–28 s | 같은 논문 §4.2 Fig. 22–23, 부하 0.06–0.7 N/mm, 폭당 제거율 >0.03 및 0.002 mm³/(mm·s). 낮은 힘에서 접촉 컴플라이언스 효과. 웨이퍼 상수 아님 | https://doi.org/10.3390/inventions5040062 |
| 스파크아웃 예 | 0 또는 10 s | Yin 등 2018 Table 1, 8인치 (100) Si, #400 또는 #600, 2399/120 rpm, 90 µm/min. 유지 시간과 시정수는 별개 | https://doi.org/10.1016/j.npe.2018.09.003 |
| 12인치 연삭 입력 | 휠 3000 rpm, 척 280 rpm, 최종 f=0.3 µm/s | Liu 등 2022 Table 1, #325 입경 40–45 µm 및 #2000 입경 4–5 µm(수지결합), DI수 20±0.5 °C, 775→약 100 µm. 전체 단계별 이력·유량·스파크아웃 시간 not found | https://doi.org/10.3390/ma15124230 |
| 냉각수 유량 및 유지 | 7.5 L/min, 5 s | Dong 등 2021 Table 2, #600/#2000 수지 다이아몬드, 2399/120 rpm. 출판사 웹 표에서 feed 및 tape 단위의 µ 기호가 깨져 보이므로 해당 값의 단위 검증 전 사용 금지. 유량 독립 효과는 not found | https://doi.org/10.1007/s11465-020-0624-0 |
| 다른 미세 연삭 조건 | 3 µm/min (#20000), 90 µm/min (#400/#600), 10 s 유지 | Yin, Bai, Zhang(2019) Table 1, 8인치 (100) Si, 2399/120 rpm, DI수. 실제 유량 not found | https://doi.org/10.1115/1.4044417 ; https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022121414181650.pdf |
| 축방향 숫돌 마모, 연삭비 | 0.38–0.60 µm/wafer; G=261–380 | US6394888B1(2002), Table 1, 6인치 Si, 20 µm 미세 제거, 정상상태까지 다수 웨이퍼를 연삭, 마모는 25장 가공 후 측정 평균. 개발 휠 및 상용 비교품. 특허 자체 보고이며 불확도·독립 재현 not found | https://patents.google.com/patent/US6394888B1/en |
| 직접 힘 시험 | 5개 파라미터군, 4개 박막 힘 센서 | Qin 등 2021, 장치가 BG 테이프 대신 삽입되어 실제 테이프 강성 조건과 구별해야 함. 원시 힘 시계열·교정 불확도·본 보고서 B 계수 범위 not found | https://doi.org/10.1016/j.ymssp.2020.107550 |
| 형상 민감도(기하 시뮬레이션에서 유도) | 약 2.61×10³ µm/deg 또는 1.49×10⁵ µm/rad | Liu 등 2022 Fig. 8 및 §3.2: β=0, α 변화 절대값 0.018°에서 센터-엣지 성분 약 46.9 µm. 46.9/0.018로 계산. 이는 150 mm급 형상 기하의 예이지 별도 실측 B 또는 K가 아님 | https://doi.org/10.3390/ma15124230 |

**핵심 부족:** 동일 실리콘 백그라인딩 장비에서 실제 제거율-힘 계수 $B$ [N·s/µm], 숫돌/웨이퍼 접촉 강성 $K_c$ [N/µm], 조립체 전체 강성 $K_{\mathrm{eq}}$ [N/µm], 스파크아웃 시정수 $\tau$ [s], $u$ [J/mm³], $\eta$ [무차원]를 동일 휠·테이프·유량별로 독립 계측하고, 전후 TTV 맵까지 공개한 계수 범위는 not found. 문헌의 원통 연삭 수치와 웨이퍼 스핀들 설계값을 곱해 가상의 시정수를 만드는 것은 근거가 없다. 공개 수치는 비교용/시험 계획용으로만 저장한다.

### 3.2 필요한 독립 교정 시험

[제안] 계수의 식별은 최종 TTV 한 값에 맞추는 피팅보다 먼저 진행한다. 교정 웨이퍼와 최종 검증 웨이퍼는 다른 ID 및 가능하면 다른 로트를 사용한다.

| 계수 | 독립 측정법 및 정의 | 반드시 남길 조건 | 원리의 근거 |
|---|---|---|---|
| $K_m,C_m$ | 비가공 정적 축 하중 증가/감소에서 기준면 사이 변위 d 측정. $K_m=\Delta F/\Delta d$; 히스테리시스 기록 | 하중 범위, 방향, 온도, 베어링 상태, 변위계 교정 | https://doi.org/10.2493/jjspe.59.1985 ; https://doi.org/10.3390/inventions5040062 |
| $K_c(F)$ 및 테이프 기여 | 기준 블록/더미웨이퍼에 휠 접촉 하중을 변화시켜 전체 처짐을 잰 후 기계 처짐을 제거. 테이프 부착 전후를 별도 측정. 역강성 차의 불확도 확인 | 숫돌 ID, 결합재, 표면 상태, 진공, 테이프 두께 및 점탄성, 접촉면 형상 | https://doi.org/10.3390/inventions5040062 ; https://doi.org/10.1007/s11465-020-0624-0 |
| $B=F_n/v$ 또는 선형화 $\partial F_n/\partial v$ | 일정 실제 제거속도의 여러 수준에서 힘과 인라인 두께의 시간미분을 동시 계측. 절편이 큰 경우 $F_n=F_0+Bv$ 등 별도 모델 검증 | f, n_s, n_w, q, T_c, wheel state, 실제 제거 속도, 방향 | https://doi.org/10.1016/j.ymssp.2020.107550 ; https://doi.org/10.1016/j.ijmecsci.2023.108530 |
| $\tau$ | 일정 휠 상태에서 f→0 유지 시험, 정상력 또는 실제 제거율의 과도 응답을 맞춤. 기준 오프셋 제거 후 $\ln d(t)=\ln d(0)-t/\tau$. 독립 $B/K$와 비교 | 충분한 센서 샘플링 및 유지 시간, 낮은 하중의 비선형성, 온도 및 무부하 오프셋 | https://doi.org/10.3390/inventions5030046 ; https://doi.org/10.3390/inventions5040062 |
| $\eta,u$ | 정상력/접선력을 독립 측정하고 전력·실제 제거 부피를 동시 기록. $\eta=F_n/F_t$, $u=P_g/Q$ | 영부하 전력, 휠 유효 속도, 손실 보정 및 분모가 0 아닌 구간 | https://doi.org/10.1016/j.ymssp.2020.107550 ; https://doi.org/10.3390/inventions5040062 |
| $G$와 wear state | 실제 Si 제거 부피와 숫돌 마모 부피를 동일 기간 측정하고, 드레싱 제거량은 별도 기록 | 마모 위치, 공정 횟수, mesh, 결합재, 드레싱, 가공수 | https://patents.google.com/patent/US6394888B1/en |
| $a_\alpha,c_\alpha,c_\beta$ | 척 높이 지도 및 축 각도 별도 계측. 작은 α,β 변화에 대한 반경 형상의 차를 구하고 결합 시험은 검증용으로 보류 | 축 배치, 유효 반경, 좌표/각도 부호, 척 드레싱 | https://doi.org/10.3390/ma15124230 |
| 냉각수 영향 | 승인 범위 내의 유량·온도만 변화시킨 별도 요인실험으로 힘·열오프셋·마모의 교정표 작성 | 실제 노즐 유량, 온도, 수질, 휠별 조건; 센서 불확도 | https://www.disco.co.jp/eg/support/machine_trouble/ ; https://doi.org/10.1007/s11465-020-0624-0 |

식별 가능성: 최종 두께 맵 하나에는 기하 오프셋, 마모, 탄성 잔차가 동시에 포함된다. $d=f\tau$인 정상상태만 가지고는 $B$와 $K$를 분리할 수 없다. 이 사실은 2.3의 식으로부터 직접 유도된다. 서로 다른 하중과 이송에서 독립 측정한 계수의 공동 불확도/상관관계를 저장한다. 적정 불확도 표현 근거: https://www.iso.org/sites/JCGM/GUM-introduction.htm .

### 3.3 적용 가능 영역과 모델 실패 조건

| 상황 | 근거 수준 및 한계 | 엔진 처리 권고 |
|---|---|---|
| 단결정 Si, 평면, 컵 휠, 연속 회전/인피드, 지정된 진공/테이프 | 실제 공개 실험은 위 특정 조건의 조합만 지원: https://doi.org/10.3390/ma15124230 ; https://doi.org/10.1016/j.npe.2018.09.003 | 독립 교정된 조건의 내부에서만 수치 예측 |
| 매우 작은 부하, 종료 근처, 유리 접촉 또는 새 휠 | 연삭 접촉강성이 부하에 따라 비선형인 타 형상 실험: https://doi.org/10.3390/inventions5040062 | $\tau$ 상수 가정을 잔차로 검사하고 필요시 부하별 모델. 웨이퍼 전이 경계 not found |
| 휠 마모, loading, 드레싱 직후 | 숫돌 상태와 force/burn을 연결한 실험 및 업체 관리: https://patents.google.com/patent/US6394888B1 ; https://www.disco.co.jp/eg/support/machine_trouble/ | 계수 validity를 휠 상태별로 관리; 교정 밖은 경고 |
| TTV가 1 µm 아래로 접근 | Liu 등(2022) §4.3은 척 청정도, 열, 냉각수, 초기 평탄화, 기계 강성 등의 효과가 중요해짐을 명시: https://doi.org/10.3390/ma15124230 | 형상 기하만으로 합격 선언 금지; 불확도 예산 필요 |
| 보호 테이프, 접합 캐리어, 범프, TSV, 이종 적층 | 테이프에 따른 PV/SSD 변화 및 박막 웨이퍼 warpage 관련 연구: https://doi.org/10.1007/s11465-020-0624-0 ; https://doi.org/10.1093/jom/ufad018 | 별도 지지체/열기계 모델. 교정하지 않은 이종 구조는 out-of-domain |
| 원주 방향 연삭흔, 런아웃, 채터, 편심 | 원주 방향 비균일 가공 및 회전비 효과: https://doi.org/10.1016/j.ijmachtools.2012.11.006 | 반경 모델만으로 전맵 TTV 보장 금지. 필요시 r-θ 구간 또는 조화 성분 추가 |
| 극박 웨이퍼 (<약 100 µm) | MF1530 공식 범위 밖일 수 있음. 광학 장치의 범위/재료별 보정이 별도로 필요: https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50 | 지지·계측 계약 변경. 파손 임계 두께의 보편 수치 not found |
| 건식, 유량 부족, 열손상, 급격한 균열 또는 파손 | 업체는 정상 유량/온도/드레싱을 요구: https://www.disco.co.jp/eg/support/machine_trouble/ ; 균열의 방향·가공 조건 효과: https://doi.org/10.1016/j.npe.2018.09.003 | 정상 축약 모델을 중지하거나 이상 상태로 전환. 임계온도·최소 유량·힘의 보편값 not found |
| 외주 링 보존 BGWOR | 서로 다른 기하 모델 연구: https://doi.org/10.1016/j.mssp.2021.106344 | 일반 원판 모델을 그대로 사용하지 않음 |

[논쟁/제한] Liu 등(2022) §3.2는 이전 문헌의 두 자세 성분 완전 독립 가정과 달리 $\alpha$도 $\delta_2$에 영향을 준다는 계산을 보고했다. Yin 등(2018) §3의 무스파크아웃 웨이퍼 A에 대한 반경 균열 추세 서술은 같은 문단의 절삭깊이 기반 설명과 방향이 일치하지 않는다. Gao 등(2016)은 반경이 커질 때 손상 깊이가 커지는 결과를 초록에서 보고했다. 스파크아웃은 손상 형상을 균일하게 할 수 있으나 그 효과량과 반경 추세는 조건 및 손상 정의에 따라 검증해야 한다. 방향을 임의로 통일하거나 영구적인 반경 단조성으로 하드코딩하지 않는다. https://doi.org/10.3390/ma15124230 ; https://doi.org/10.1016/j.npe.2018.09.003 ; https://doi.org/10.3901/JME.2016.17.086 .

## 4. (d) 공개 반경별 두께 및 표면 아래 손상 측정 자료

### 4.1 TTV-1: Liu 등(2022) — 우선 확보할 두께 데이터

Yuanhang Liu, Hongfei Tao, Dewen Zhao, Xinchun Lu (2022), “An Investigation on the Total Thickness Variation Control and Optimization in the Wafer Backside Grinding Process”, Materials 15(12), 4230. DOI https://doi.org/10.3390/ma15124230 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC9229612/ ; 출판사 PDF https://www.mdpi.com/1996-1944/15/12/4230/pdf?version=1655274373 .

| 항목 | 공개 확인 내용 및 정확한 위치 |
|---|---|
| 장비/조건 | §4.1, Fig. 12, Table 1. Versatile-GP300, 12인치, #325(40–45 µm)와 #2000(4–5 µm), 휠 3000 rpm, 척 280 rpm, 최종 이송 0.3 µm/s, DI수 20±0.5 °C |
| 척 형상 계측 | Fig. 13, 반경 0,25,50,75,100,125,150 mm 위치, 1 µm 미만 평탄도의 화강암 기준판 사용. Fig. 15의 척 높이 비교에서 각 점 SD 및 시뮬레이션 오차가 1 µm 미만이라고 보고. 이것은 웨이퍼 두께계 불확도가 아님 |
| 웨이퍼 초기/최종 | §4.3, 775 µm에서 약 100 µm로 연삭. 최초 웨이퍼의 TTV=3.19 µm, $\delta_1=2.85$ µm, $\delta_2=0.21$ µm |
| 반경 위치 | §4.3의 0,21,42,63,84,105,125,147 mm에서 같은 반경의 값들을 평균 |
| 변화시킨 입력 | 이후 5장에 대해 기준 대비 $\Delta\alpha=-0.0002,-0.0004,-0.0006,-0.0008,-0.001$° |
| 측정 결과 위치 | Fig. 16(a–f) 두께 contour, Fig. 17(a) 반경별 평균 두께 형상, Fig. 17(b) $\delta_1,\delta_2$ 및 시뮬레이션 비교. 결론 보고 최저 사례 TTV=0.86 µm |
| 데이터 접근 | 본문과 그림 공개. Data Availability Statement는 이메일 요청을 명시. 다운로드 가능한 원시 좌표-두께 CSV 및 동일 ID의 초기/최종 맵: not found |
| 계측기 | §4.1 Fig. 14, Filmetrics F50 적외선 간섭 방식. 논문은 Si 7–1000 µm 범위, 정확도 0.4% full scale로 기재. 장치 모델 세부 형식·교정 성적서·점별 공분산 및 웨이퍼 두께 반복 측정 원시값 not found |

위 표 전체 출처: https://doi.org/10.3390/ma15124230 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9229612/ .

**불확도 주의:** 논문이 서술한 full scale 0.4%를 1000 µm에 단순 적용하면 4 µm이다(산술 예시). 한편 KLA F50 데이터시트 p.2에는 F50-sX 계열의 정확도 사양이 50 nm와 0.4% 중 큰 값으로 적혀 있다. 명목 100 µm의 0.4%는 0.4 µm이나, 해당 논문의 정확한 장치 설정과 %의 기준이 일치하는지 확인되지 않았다. 제조사 p.2의 5 nm precision 및 5 nm stability는 주석에서 특정 SiO₂-on-Si 반복 시험을 명시하며 실제 거친 Si 웨이퍼 TTV 불확도에 대입할 수 없다. 정확도, 반복도, 공간상관 오차, 확장 불확도는 서로 다르다. 공통 오프셋은 차분 TTV에서 상쇄될 수도 있으므로 4 µm를 TTV 오차라고 단정해서도 안 된다. 논문의 0.86 µm는 저자 보고값이지 계측 불확도가 입증된 보편적 합격 기준은 아니다. 출처: https://doi.org/10.3390/ma15124230 ; KLA 데이터시트 https://www.kla.com/wp-content/uploads/F50.pdf ; 제품 모델 범위 https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50 ; JCGM https://www.iso.org/sites/JCGM/GUM-introduction.htm .

Fig. 17(a) 그래프의 y축은 기준점 상대 두께를 나타내는 것으로 취급한다. 절대 두께 100 µm에서 그래프를 임의 역변환하지 않는다. PDF의 자동 그림 텍스트가 본문 반경 좌표와 다르게 제시되는 부분이 있었고 직접 스크린샷이 실패했으므로 숫자를 새로 만들어 표로 옮기지 않았다. 독립 데이터 담당자가 원본 그림에서 digitize하거나 저자 원시값을 요청해야 한다. 원시 표 not found. 각 점에 source_figure, digitization_method, pixel_uncertainty_um, radius_mm, wafer_id, profile_reference를 부여한다.

### 4.2 SSD-1: Yin 등(2018) — 스파크아웃의 쌍 비교

Jingfei Yin, Qian Bai, Yinnan Li, Bi Zhang (2018), “Formation of subsurface cracks in silicon wafers by grinding”, Nanotechnology and Precision Engineering 1(3), 172–179. DOI https://doi.org/10.1016/j.npe.2018.09.003 ; 출판사 본문 https://www.sciencedirect.com/science/article/pii/S2589554018300059 .

저자 Table 1의 실험 입력을 다음과 같이 재기록한다. 8인치 (100) Si, Okamoto VG401 MKII. #400은 vitrified bond, #600은 resin bond. 따라서 B/C 비교는 입도와 결합재가 동시에 달라 단일 요인효과가 아니다.

| Wafer ID | wheel | n_s (rpm) | n_w (rpm) | f (µm/min) | f 환산 (µm/s) | spark-out (s) |
|---|---|---:|---:|---:|---:|---:|
| A | #400 | 2399 | 120 | 90 | 1.5 | 0 |
| B | #400 | 2399 | 120 | 90 | 1.5 | 10 |
| C | #600 | 2399 | 120 | 90 | 1.5 | 10 |

위 표의 환산만 본 보고서 계산이며 조건 원문은 https://doi.org/10.1016/j.npe.2018.09.003 .

측정 방법: §2 및 Fig. 2–3의 단면 현미경법. 반경 방향 20 mm 간격으로 시편을 채취하고 <100>, <110> 방향을 구분한다. 표면형상은 Zygo New View 5022 프로파일러. §3 Fig. 5(d)는 A/B의 균열 깊이 >10 µm, C는 약 5 µm라는 크기 차이를 보고하며 Fig. 6에서 반경별 깊이를 비교할 수 있다. A/B는 유지 시간 효과의 준쌍 비교이지만 초기 같은 웨이퍼를 전후 파괴계측한 진정한 paired sample이 아니다. Fig. 9의 95% CI는 균열 기울기 분포에 관한 것이며 깊이 측정기의 정확도가 아니다. 저자들은 단면 식각이 균열 깊이를 증가시킬 가능성을 설명하므로 검출 깊이를 실제 가공 직후의 참값과 동일시하지 않는다. Si에 대한 그 보정 계수, 현미경 확대 교정값, 픽셀 분해능, 채취별 원시 깊이 CSV, 냉각수 유량 및 완전한 제거 이력: not found. https://doi.org/10.1016/j.npe.2018.09.003 .

### 4.3 SSD-2: Yin, Bai, Zhang(2019) — 반경별 손상 및 비파괴 측정의 교란

Jingfei Yin, Qian Bai, Bi Zhang (2019), “Subsurface Damage Detection on Ground Silicon Wafers Using Polarized Laser Scattering”, Journal of Manufacturing Science and Engineering 141(10), 101012. DOI https://doi.org/10.1115/1.4044417 ; 저자 소속 대학 공개 PDF https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022121414181650.pdf .

Table 1의 8인치 (100) Si 연삭 조건은 아래와 같다. 휠/척 2399/120 rpm 및 유지 10 s, 냉각수는 DI수. #400, #600은 90 µm/min, #20000은 3 µm/min. Fig. 3은 인프로세스 두께 계측기와 노즐을 보여 준다. Fig. 9는 반경별 편광 산란 신호, Fig. 10은 #400/#600의 A–D 시편별 반경 손상 깊이, Fig. 11은 반경별 산란 편차를 제공한다. 저자들은 균열뿐 아니라 잔류응력에 의한 복굴절성 신호가 섞이는 문제를 분석했다. 따라서 mV 단위의 산란 신호를 µm 균열 깊이로 직접 대입하지 않는다. 전후 원시 두께 이력 및 독립 균열 계측 불확도: not found. 출처: https://doi.org/10.1115/1.4044417 ; https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022121414181650.pdf .

이 논문 Fig. 10에 네 시편과 두 결정방향의 깊이 비교 그래프/오차막대가 있지만 본 조사에서 스크린샷 캐시 오류가 발생했다. 자동 도표 설명의 소수점 값은 원시 숫자가 아니므로 확정된 실측표로 수록하지 않는다. 각 시편의 정확한 반경 좌표와 오차막대 통계 정의도 확인 후 사용해야 한다. SSD-1과 저자가 겹치고 공정 조건이 유사하므로 독립 재현이라고 이중 집계하지 않는다.

### 4.4 추가 공개 측정 및 비교 자료

| 연구 (저자·연도·venue) | 관측 및 원자료 위치 | 제한/URL |
|---|---|---|
| Zhigang Dong, Qian Zhang, Haijun Liu, Renke Kang, Shang Gao, 2021, Frontiers of Mechanical Engineering 16(3), 559–569 | Table 1–2 휠·테이프 조건; Fig. 3 손상 채취 위치; Fig. 7 PV, Fig. 8 거칠기, Fig. 9 4개 시편 평균 SSD, Fig. 10 단면. 부착 테이프의 PV/SSD 영향 | PV를 TTV로 오인 금지. 점별 두께 raw/계측 불확도 not found. 웹 표의 단위 표시 깨짐 주의. https://doi.org/10.1007/s11465-020-0624-0 ; https://academic.hep.com.cn/fme/EN/10.1007/s11465-020-0624-0 |
| Shang Gao, Ziguang Wang, Renke Kang, Zhigang Dong, Bi Zhang, 2016, Journal of Mechanical Engineering 52(17), 86–93 | 반경별 입자 절삭 깊이와 손상 분포, 공정 변수 영향의 실험 검증 | 이번 조사에서 세부 데이터 그림 및 계측 불확도 not found. https://doi.org/10.3901/JME.2016.17.086 ; https://qikan.cmes.org/jxgcxb/EN/10.3901/JME.2016.17.086 |
| Lixiang Zhang, Pei Chen, Tong An, Yanwei Dai, Fei Qin, 2019, Current Applied Physics 19(5), 570–581 | 단일 다이아몬드 스크래치로 탄성 회복 계수 추정, 9개 연삭군의 <110>/<100> SSD 비교, 저자 보고 편차 20% 미만 | 전문 수치계수·오차 분모·데이터 표를 직접 확인하지 못함: not found. 20%를 보편 허용 오차로 사용 금지. https://doi.org/10.1016/j.cap.2019.02.015 |
| Zhang Yinxia, Gao Wei, Kang Renke, Guo Dongming, 2008, Journal of Semiconductors | TEM 관찰, 비정질 층 거친/중간/정밀 연삭에서 약 0→110→30 nm 보고. 균열 깊이와 별개 | 상세 조건/원시 그림 위치 및 TEM 불확도 not found. https://www.jos.ac.cn/en/article/id/4ae13734-cbeb-478e-b918-acc98263b8e7 |
| Siyang Dai, Ping Zhou, Dongming Guo, 2022, Materials Today: Proceedings 64(3), 1170–1174 | 200 mm, 초기 750 µm, (100) Si, 반경별 단면 균열과 ball-on-ring 파괴 시험 | 전문 그림·원시 값·불확도 not found; 초록 및 공개 본문 일부만 확인. https://doi.org/10.1016/j.matpr.2022.03.409 |
| Fei Qin, Lixiang Zhang, Pei Chen, Tong An, Yanwei Dai, Yanpeng Gong, Zhongbo Yi, Haiming Wang, 2021, Mechanical Systems and Signal Processing 154, 107550 | 무선 실시간 힘, 4개 박막 센서, 5개 공정군 | 원시 이력 및 센서 교정 불확도 not found. https://doi.org/10.1016/j.ymssp.2020.107550 |
| Hongfei Tao, Yuanhang Liu, Dewen Zhao, Xinchun Lu, 2023, International Journal of Mechanical Sciences 258, 108530 | 3축 힘 계측 및 마모·입경·탄성 회복 포함 힘 모델 | 전문 정량 계수와 공개 raw 데이터 not found. https://doi.org/10.1016/j.ijmecsci.2023.108530 |

### 4.5 원시 데이터와 불확도의 요구 사항

[제안] 계측기 정밀도만으로 오차를 대표하지 않는다. 같은 좌표에서 반복측정 $m$회 평균의 A형 표준불확도 $u_A=s/\sqrt m$; 독립이라고 정당화할 수 있는 B형 항목과 합성하면 $u_c^2=u_A^2+\sum_j u_{B,j}^2$. 단위는 모두 µm, $s$는 반복측정 표준편차 [µm], $m$은 반복 횟수. 상관항이 있으면 $2\sum_{j<l}\mathrm{cov}(j,l)$을 추가한다. 확장 불확도 $U=k u_c$에서 $k$는 선택한 포함계수이며 분포·자유도에 따라 해석한다. TTV의 최대/최소 인덱스가 바뀔 수 있으므로 단순 선형 오차 전파가 부적절할 수 있다. 좌표별 보정오차와 공분산을 포함한 재표본화/몬테카를로로 TTV 불확도를 평가한다. JCGM 100 및 101의 원리: https://www.iso.org/sites/JCGM/GUM-introduction.htm .

기준 두께 시편의 추적 가능한 교정, 장비 설정, 온도, 지지 상태, 계측 좌표 오차, 표면 거칠기·광학 굴절률, 분해능·반복성·공간상관 오차, 단면 연마/식각 편향, 도표 digitization 오차를 계측 결과에 첨부한다. 공정 결과의 반복성은 계측기 반복성과 별개로 웨이퍼 간 분산으로 저장한다. 이번 문헌 세트에서 위 항목 전체를 갖춘 공개 단일 데이터 세트: not found.

## 5. (e) 홀드아웃 검증 계획과 사전 판정 계약

### 5.1 공개 형상 테스트 S112-G (부분 검증, 블라인드 아님)

Liu 등(2022)의 Fig. 15–17을 사용한다. https://doi.org/10.3390/ma15124230 .

- 입력: 실제 논문 장비/휠/척 조건, 최초 웨이퍼의 중심-외주 상대 형상과 척 드레싱 형상. α 변화량은 0, −0.0002, −0.0004, −0.0006, −0.0008, −0.001°; β 등 미공개 값은 가정으로 표시하고 필요한 경우 저자에게 요청한다.
- 교정: 기하/CAD 기반으로 자세 감도를 먼저 계산하거나 최초 및 별도로 지정한 일부 웨이퍼로만 추정. 6개 최종 맵 전체로 맞추지 않는다.
- 후보 홀드아웃: wafer 4, 6의 반경 상대 두께 8개 위치 및 $\delta_1,\delta_2$. 독립 데이터 담당자가 수치를 가리고 코드·계수·예측 CSV를 고정한 뒤 공개한다.
- 이미 본문 전체 결과와 일부 TTV 수치를 읽은 본 보고서 작성자의 입장에서는 진정한 신규 블라인드 테스트가 아니다. 기존 결과의 재현 또는 교육용 retrospective split으로만 분류한다.
- 전체 이송·유량·힘 이력이 공개되지 않았으므로 동역학 절대 두께 및 $\tau$ 검증에는 사용할 수 없다. 공개 데이터 한계는 not found 항목과 일치한다.

### 5.2 실제 입력 이력을 완결한 신규 홀드아웃 S112-H (권장)

아래는 본 보고서가 설계한 **아직 실행하지 않은 실험**이다. 300 mm, 평면 (100) Si, #2000 수지결합 휠, 휠 3000 rpm, 척 280 rpm, DI수 20±0.5 °C는 Liu 등(2022) Table 1의 유사 조건을 참고한다. 7.5 L/min은 Dong 등(2021)에서 다른 조건으로 보고된 값으로, 여기에서는 **설비 엔지니어가 적합하다고 승인할 경우에만 채택하는 제안값**이다. 10 s 유지 예는 Yin 등(2018) Table 1을 참고했다. 서로 다른 논문 조건을 합친 실제 검증되지 않은 신규 조합이므로 승인된 장비 운전 창을 먼저 확인하고, 변경이 필요하면 홀드아웃 개시 전에 새 계획 버전을 고정한다. 출처: https://doi.org/10.3390/ma15124230 ; https://doi.org/10.1007/s11465-020-0624-0 ; https://doi.org/10.1016/j.npe.2018.09.003 ; https://www.disco.co.jp/eg/support/machine_trouble/ .

최종 정밀 연삭 스테이션만 격리한다. 이미 거친 가공이 끝난 초기 평균 두께 약 110 µm인 웨이퍼를 준비한다(설계 입력이며 실제 초기 맵은 독립 계측). 초기 접촉면 위치는 계측된 전면 지지면 기준으로 설정한다. 최종 무부하 중심 간격 100 µm를 목표로 한다. 명목 10 µm의 인피드는 0.3 µm/s로 100/3 s(약 33.333 s)이다. 실제 접촉 개시점·엔코더 이력 및 초기 지지면을 입력하므로 제거량 10 µm를 결과에 강제하지 않는다.

| 시각(접촉 기준 s) | 축 이송 명령 | 휠/척 (rpm) | 냉각수/휠 | 상태 |
|---|---|---|---|---|
| −10 ≤ t < 0 | 접촉 준비, 접촉 개시 전 실제 z 로그 | 3000/280 | DI수 q0=7.5 L/min 제안, 20 °C 목표; #2000 | 정상 회전/온도 안정 및 영부하 전력 측정 |
| 0 ≤ t < 100/3 | 0.3 µm/s 일정 하강, 총 명령 10 µm | 3000/280 | 동일, 드레싱 이후 측정된 휠 상태 | 정밀 연삭 |
| 100/3 ≤ t < 130/3 | 이송 0, 해당 축 위치 유지 | 3000/280 | 동일 | 10 s spark-out |
| t ≥ 130/3 | 즉시 안전 후퇴 명령, 실제 위치 로그 및 비접촉 판정 | 승인된 장비 감속 절차 | 실제 유량 종료까지 로그 | 제거 종료, 세정·건조·계측 |

표의 10 s 준비·10 µm 인피드·시간 경계 등은 제안이며 공정 표준 수치가 아니다. 휠 직경, 결합재/lot, 진공 압력, 초기 테이프 조건, 척 높이 맵, $\alpha,\beta$, 회전 방향, 실제 유량, 열 상태와 초기 $h(r,\theta)$는 실험 전 입력 파일에 수치로 기록한다. 그 실제 수치: not found(실험 미실시). 휠이나 척을 임의 교체하지 않는다. $z_{\mathrm{enc}}(t)$, 속도, 유량, 온도는 예측에 사용할 수 있는 외부 입력으로 지정하고, 홀드아웃의 정상력·인라인 제거율·최종 두께와 손상은 결과로 보류한다. 게이지 피드백을 사용하는 폐루프 버전은 별도 시험으로 하여 결과의 누출을 막는다.

기준 실험은 같은 장비·휠 계열에서 여러 feed 및 spark-out 조건으로 $B,K,\tau$를 먼저 교정하고, 독립 홀드아웃은 새 웨이퍼 ID를 사용한다. 1차 비교는 단일 case를 정의하지만, 생산 승인에는 독립 로트와 반복을 포함하는 사전 지정 표본 설계가 필요하다. 적합한 보편 반복 횟수 not found. 사전에 원하는 판정 위험과 공정 반복성에 따라 결정한다.

### 5.3 예측량, 오차 단위, 판정

사전 지정 관측량: 최종 Si 두께 맵 $\hat h_j$ [µm], 반경 평균 형상 $\hat{\bar h}(r_i)$ [µm], 면적 평균 $\hat{\bar h}_A$ [µm], full-map TTV 및 radial TTV [µm], center-edge $\delta_1$ [µm], $\delta_2$ [µm], 유지 중 정상력 $F_n(t)$ [N]과 실제 제거량 [µm]. 별도 손상 시험에서 방향별 SSD [µm]. 동일한 좌표 마스크와 측정 조건으로 모델 관측 연산을 구현한다. 예를 들어 300 mm 원판의 검증 그리드는 Liu 논문과 동일 반경 0,21,42,63,84,105,125,147 mm를 포함하고, 각 반경의 각도 표본은 결과를 보기 전에 지정한다. https://doi.org/10.3390/ma15124230 .

점 오차 $e_j=\hat h_j-h_j^{\mathrm{obs}}$:

$$
\mathrm{MAE}=\frac{\sum_{j=1}^{N}|e_j|}{N},\qquad
\mathrm{RMSE}=\sqrt{\frac{\sum_{j=1}^{N}e_j^2}{N}},\qquad
E_{\max}=\max_j|e_j|.
$$

$N$은 미리 정의된 유효 측정점 수. 세 오차 단위 µm. 누락점의 처리 기준 및 원래 계획점 수를 공개하고, 결과가 불리한 점을 임의 삭제하지 않는다. 면적 가중치가 필요한 경우 $\mathrm{RMSE}_A=\sqrt{\sum_i A_i e_i^2/\sum_i A_i}$로 명시한다. TTV 오차 $E_{\mathrm{TTV}}=|\widehat{\mathrm{TTV}}-\mathrm{TTV}_{\mathrm{obs}}|$ [µm]. 평균 두께 오차 $E_\mu=|\hat{\bar h}_A-\bar h_A^{\mathrm{obs}}|$ [µm]. 힘 RMSE는 동일한 시간 표본 분모에 대해 N 단위, 제거량 오차는 µm, SSD RMSE도 독립 위치 표본으로 µm 단위이다. 상대 오차는 기준 TTV가 0에 접근하면 불안정하므로 절대 오차가 주 지표다. 이들 식은 본 보고서가 정의한 오차 지표이며 특정 논문의 합격 사양은 아니다.

**허용 오차를 먼저 정하는 방법(제안, 수치 예시는 가상 계약).**

1. 용도를 먼저 결정한다. 제품 목표 TTV 상한 $L_{\mathrm{TTV}}$, 평균 두께 공차, 후속 공정이 허용할 SSD를 고객/공정 사양에서 가져온다. Liu 등의 0.86 µm를 제품 사양으로 자동 채택하지 않는다.
2. 모델 오류에 할당할 허용량 $E_{\mathrm{TTV,allow}}$ 및 $E_{\mu,\mathrm{allow}}$, $E_{\max,\mathrm{allow}}$를 제품 총오차 예산과 실제 사용(레시피 선택/품질 판정)에 맞춰 결과 공개 전 정한다. 독립 계측의 확장불확도 $U_{\mathrm{diff}}$는 관측 불확도와 모델 예측 불확도의 합성으로 정하며 상관관계를 고려한다.
3. 예시로 제품 TTV 상한 1.0 µm에서 모델에 0.30 µm, 평균 두께 예측 0.50 µm, 점 최대오차 0.75 µm를 배정한다고 가정한다. 이 값들은 문헌 합격 기준이 아닌 임의 설계 예다. 해당 용도에서 계측 불확도가 TTV 차 0.10 µm 이하라고 독립 확인되었을 때, 사전 계약에 따라 $E_{\mathrm{TTV}}+U_{\mathrm{diff,TTV}}\le0.30$ µm이면 적합으로 분류한다. 이것은 실제 시험 성과가 아니다.
4. 한계 밖임을 신뢰할 수 있는 경우($E-U_{\mathrm{diff}}>E_{\mathrm{allow}}$) 실패, 두 경우 사이에서는 indeterminate(판정 보류)로 표시한다. RMSE, 최대오차, 평균 및 TTV 각각에 적용한다. 실제 제품 적합성 역시 별도 규격과 불확도 가드밴드로 판단한다. 계측기가 부족하면 모델의 합격 문턱을 느슨하게 바꾸지 말고 더 적합한 계측을 확보한다.
5. 모델 버전, 데이터 ID, 교정/검증 분할, 예측 CSV와 해시, 계측 방법, tolerance, 포함계수, 예외 처리, 결과 파일을 고정한다. 열람 후 바꾼 계수로 동일 홀드아웃의 합격을 주장하지 않는다. 새 버전은 새 독립 케이스에서 검증한다.

위 판단은 JCGM 106:2012의 불확도 및 guard-band 개념을 모델 오차 적합성에 적용한 제안이다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://www.iso.org/sites/JCGM/GUM-introduction.htm .

**결과 상태:** 공개 자료로 물리 정확도를 독립 승인한 결과 not found. 본 연구는 S112-G의 부분 공개 재현 절차와 S112-H의 사전 정의 검증 설계를 제공하며, 모델의 검증 통과를 주장하지 않는다.

## 6. 이산시간 시뮬레이터 구현 계약 및 수치 검증

[제안] 모델의 입력 상태는 공정 ID와 시간 단위, 웨이퍼 h_map, 휠 및 척 geometry/state, feed schedule, 속도, 유량·온도, 계수표 및 validity envelope, 독립 계측 조건이다. 출력은 최종 h_map, 평균 두께, TTV, 제거량, 숫돌 마모 증가, 보조 SSD, 힘/전력 예측(교정 시), validity와 불확도/근거 ID다. 동일 상태 저장·복원에서 같은 다음 상태를 재현하도록 단계 경계·접촉 여부·계수표 버전·누적량도 저장한다. 물리 시간은 s로 통일하고 공장 이벤트 시간과 별도로 내부 과도상태를 적분한다. 큰 공장 틱 안의 스파크아웃 구간을 건너뛰지 않도록 이벤트 분할한다.

의사코드(본 보고서 제안):

    initialize h_i from measured initial Si profile
    initialize g_i from chuck support, wheel geometry, axis position
    initialize wear, wheel state, stage, parameter validity
    for each internal step split at contact/feed/spark-out/lift events:
        evaluate measured or scheduled actual inputs
        check calibrated operating envelope and sensor validity
        calculate g_i(t), B_i, C_i, tau_i (or solve coupled compliance)
        if active contact:
            advance thickness with exact constant-coefficient solution
            evaluate removal volume, force and power
        else:
            no silicon removal
        advance wheel wear only with measured/qualified law
        update separate SSD observable only if calibrated
        accumulate water volume and removal volume
        retain full state for save/restore and trace
    compute the same metrology observation operator on predicted profile
    return thickness, full/radial TTV with separate labels, validity and uncertainty

단위 테스트(수치는 설계용 수학 사례): $g=100$ µm, $h_0=102$ µm, $\tau=2$ s, hold=4 s일 때 $h=100+2e^{-2}=100.27067$ µm이다. 일정 인피드 $f=0.3$ µm/s, $\tau=2$ s이면 충분한 지속 뒤 처짐 $f\tau=0.6$ µm로 수렴한다. 원래 300 mm 원판에 실제 균일 제거 0.3 µm/s라면 $Q=10^{-3}\pi(150)^2(0.3)\approx21.21$ mm³/s이다. 위 값은 2절 수식에서 유도한 코드 검증 기준일 뿐 웨이퍼 실험 계수나 장비 성능이 아니다. $\tau$는 가상값이다. 제거 부피 보존, h 비증가, 비접촉 제거 0, 면적 가중치 합, 위치 부호, 스텝 분할 불변성(상수 조건의 정확 해), 스파크아웃 지수 응답, 저장-복원 동일성을 별도 테스트한다. 반경 수 및 시간 분할을 더 세밀히 했을 때 TTV 및 평균 두께가 사전 정한 수치 오차 예산 안으로 수렴하는지 확인한다. 물리 모델의 지연 근거는 https://doi.org/10.3390/inventions5030046 및 https://doi.org/10.3390/inventions5040062 .

연삭률 단위를 µm/min에서 µm/s로 잘못 입력하는 오류, 테이프 두께를 Si 두께에 포함하는 오류, 명령 feed를 실제 제거량으로 고정하는 오류, gauge의 측정 대상이 다른데 TTV를 비교하는 오류, 휠 마모의 중복 적용, 소프트웨어 정수 틱에서 짧은 단계가 누락되는 오류를 검증 항목으로 등록한다.

[제안] 채택 순서: (1) 보존식/형상 측정 연산 및 공개 기하 재현, (2) 대상 장비의 힘·강성·마모 독립 교정, (3) 스파크아웃 포함 신규 절대 두께 홀드아웃, (4) 각도 방향 성분 및 지지체 영향 추가, (5) SSD는 별도 독립 시험을 거쳐 통합. 독립 교정이 없을 때는 결과 상태를 exploratory로 표시하고 실제 제품 판정에 사용하지 않는다.

## 7. 핵심 문헌 및 조사 한계

| ID | 저자/기관, 연도, venue, 제목 또는 자료 | URL |
|---|---|---|
| R1 | Yuanhang Liu, Hongfei Tao, Dewen Zhao, Xinchun Lu, 2022, Materials 15(12), 4230, An Investigation on the Total Thickness Variation Control and Optimization in the Wafer Backside Grinding Process | https://doi.org/10.3390/ma15124230 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9229612/ |
| R2 | Wentong Lu, Libo Zhou, Jun Shimizu, Teppei Onuki, Hirotaka Ojima, Takeyuki Yamamoto, 2020, Journal of Advanced Mechanical Design, Systems, and Manufacturing 14(6), JAMDSM0095, Material removal mechanism in rotary in-feed grinding – Modeling and analysis | https://doi.org/10.1299/jamdsm.2020jamdsm0095 |
| R3 | Fukuo Hashimoto, 2020, Inventions 5(3), 46, The Design of an Infeed Cylindrical Grinding Cycle | https://doi.org/10.3390/inventions5030046 |
| R4 | Fukuo Hashimoto, Hiroto Iwashita, 2020, Inventions 5(4), 62, The Effect of Grinding Wheel Contact Stiffness on Plunge Grinding Cycle | https://doi.org/10.3390/inventions5040062 |
| R5 | Jingfei Yin, Qian Bai, Yinnan Li, Bi Zhang, 2018, Nanotechnology and Precision Engineering 1(3), 172–179, Formation of subsurface cracks in silicon wafers by grinding | https://doi.org/10.1016/j.npe.2018.09.003 |
| R6 | Jingfei Yin, Qian Bai, Bi Zhang, 2019, Journal of Manufacturing Science and Engineering 141(10), 101012, Subsurface Damage Detection on Ground Silicon Wafers Using Polarized Laser Scattering | https://doi.org/10.1115/1.4044417 ; https://faculty.sustech.edu.cn/wp-content/uploads/2022/12/2022121414181650.pdf |
| R7 | Zhigang Dong, Qian Zhang, Haijun Liu, Renke Kang, Shang Gao, 2021, Frontiers of Mechanical Engineering 16(3), 559–569, Effects of taping on grinding quality of silicon wafers in backgrinding | https://doi.org/10.1007/s11465-020-0624-0 |
| R8 | Fei Qin, Lixiang Zhang, Pei Chen, Tong An, Yanwei Dai, Yanpeng Gong, Zhongbo Yi, Haiming Wang, 2021, Mechanical Systems and Signal Processing 154, 107550, In situ wireless measurement of grinding force in silicon wafer self-rotating grinding process | https://doi.org/10.1016/j.ymssp.2020.107550 |
| R9 | Hongfei Tao, Yuanhang Liu, Dewen Zhao, Xinchun Lu, 2023, International Journal of Mechanical Sciences 258, 108530, Prediction and measurement for grinding force in wafer self-rotational grinding | https://doi.org/10.1016/j.ijmecsci.2023.108530 |
| R10 | Kohzo Abe, Nobuo Yasunaga, Masakazu Miyashita, Jun-ichi Yoshioka, Michimasa Daito, 1993, Journal of the Japan Society for Precision Engineering 59(12), 1985–1990, Development of Ultraprecision Grinding Equipment for Ductile Mode Grinding of Brittle Materials | https://doi.org/10.2493/jjspe.59.1985 |
| R11 | Jiahui Xu, Renke Kang, Xianglong Zhu, Zhigang Dong, Meng Li, 2025, Journal of Mechanical Engineering 61(5), 108–116, Research on Dynamic Characteristics of Air Static Pressure Spindle for Silicon Wafer Grinding Machine | https://doi.org/10.3901/JME.2025.05.108 |
| R12 | Lixiang Zhang, Pei Chen, Tong An, Yanwei Dai, Fei Qin, 2019, Current Applied Physics 19(5), 570–581, Analytical prediction for depth of subsurface damage in silicon wafer due to self-rotating grinding process | https://doi.org/10.1016/j.cap.2019.02.015 |
| R13 | Shang Gao, Ziguang Wang, Renke Kang, Zhigang Dong, Bi Zhang, 2016, Journal of Mechanical Engineering 52(17), 86–93, Model of Grain Depth of Cut in Wafer Rotation Grinding Method for Silicon Wafers | https://doi.org/10.3901/JME.2016.17.086 |
| R14 | J. Sun, F. Qin, P. Chen et al., 2016, International Journal of Machine Tools and Manufacture 109, 74–86, A predictive model of grinding force in silicon wafer self-rotating grinding | https://doi.org/10.1016/j.ijmachtools.2016.07.009 ; 전체 저자명은 이번 조사에서 확인하지 못함 |
| R15 | US6394888B1, 2002, 미국 특허, Abrasive tools for grinding electronic components, Table 1 | https://patents.google.com/patent/US6394888B1/en |
| R16 | SEMI, MF1530-0707 재승인 2024 및 MF533-0310 재승인 2023, 공식 표준 개요 | https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers |
| R17 | KLA/Filmetrics, F50 제품·계측 사양서, 제조사 페이지(조사 시점 열람) | https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50 ; https://www.kla.com/wp-content/uploads/F50.pdf |
| R18 | JCGM, 2008, JCGM 100 GUM; 2012, JCGM 106, The role of measurement uncertainty in conformity assessment | https://www.iso.org/sites/JCGM/GUM-introduction.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| R19 | DISCO Corporation, 장비 문제 해결 공식 지침(게시일 not found) | https://www.disco.co.jp/eg/support/machine_trouble/ |

남은 핵심 공백은 동일 대상 장비의 독립 계수표, 전체 입력 시계열, 전후 원시 두께맵, SSD 원시 표, 센서 계측 불확도, 제품별 사전 허용 오차다. 따라서 현재 판정은 **축약 모델 설계 채택 권고 / 실제 물리 정확도 승인 보류**이다. 일부 논문 전문 접근 실패 및 PDF 그림 확인 실패를 숨기지 않았으며, 직접 검증되지 않은 숫자나 외부 원시 CSV를 꾸며 넣지 않았다.

## 8. 권고별 근거 URL 대응표 (최종)

| 권고 ID | 채택 권고 | 근거 종류/신뢰 범위 | 직접 지원 URL |
|---|---|---|---|
| S112-R01 | 평균 두께, 맵 TTV, 반경 TTV, PV 및 warp를 별도 저장 | 공식 SEMI 개요 + 웨이퍼 실험 | https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://store-us.semi.org/products/mf053300-semi-mf533-test-method-for-thickness-and-thickness-variation-of-silicon-wafers ; https://doi.org/10.3390/ma15124230 |
| S112-R02 | 반경 구간 면적과 실제 두께 감소의 부피 보존 | 기하 유도 + 웨이퍼 제거 기구 | https://doi.org/10.1299/jamdsm.2020jamdsm0095 |
| S112-R03 | 척 드레싱 형상 및 2축 tilt를 기하 한계면으로 분리 | 웨이퍼 12인치 공개 형상 실험 | https://doi.org/10.3390/ma15124230 |
| S112-R04 | 힘/강성의 1차 지연을 스파크아웃과 결합 | 타 형상 직접 검증 + Si 웨이퍼 회복 관찰, 수치 전용 금지 | https://doi.org/10.3390/inventions5030046 ; https://doi.org/10.3390/inventions5040062 ; https://doi.org/10.1016/j.npe.2018.09.003 |
| S112-R05 | 실제 연삭력과 실제 제거 이력을 따로 계측하고 B, K, τ를 독립 확인 | 웨이퍼 힘 실험, 루프 강성 및 타 형상 접촉 모델 | https://doi.org/10.1016/j.ymssp.2020.107550 ; https://doi.org/10.1016/j.ijmecsci.2023.108530 ; https://doi.org/10.2493/jjspe.59.1985 ; https://doi.org/10.3390/inventions5040062 |
| S112-R06 | 휠 마모량·연삭비·드레싱 이력과 힘을 기록 | 특허 조건별 실측 + 장비 지침 | https://patents.google.com/patent/US6394888B1/en ; https://www.disco.co.jp/eg/support/machine_trouble/ |
| S112-R07 | 냉각수 실제 유량과 온도 로그; 보편 임계값 금지 | 특정 실험 및 제조사 지침 | https://doi.org/10.1007/s11465-020-0624-0 ; https://doi.org/10.3390/ma15124230 ; https://www.disco.co.jp/eg/support/machine_trouble/ |
| S112-R08 | 반경별 두께 공개 기준 데이터의 Table 1 및 Fig. 15–17 확보 | 공개 연구, 원시 CSV not found | https://doi.org/10.3390/ma15124230 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9229612/ |
| S112-R09 | SSD를 별도 상태로 두고 방향별 단면 자료 및 spark-out 쌍 비교 | 공개 웨이퍼 실험, 파괴 검출 편향 주의 | https://doi.org/10.1016/j.npe.2018.09.003 ; https://doi.org/10.1115/1.4044417 ; https://doi.org/10.1016/j.cap.2019.02.015 ; https://doi.org/10.3901/JME.2016.17.086 |
| S112-R10 | 테이프/캐리어 및 비축대칭 현상을 독립 모델로 승격 | 웨이퍼 테이프 실험, warpage 및 연삭흔 연구 | https://doi.org/10.1007/s11465-020-0624-0 ; https://doi.org/10.1093/jom/ufad018 ; https://doi.org/10.1016/j.ijmachtools.2012.11.006 |
| S112-R11 | 100 µm 부근 및 이하에서는 계측 방식과 불확도를 우선 확인 | 공식 표준 적용 범위 + 제조사 데이터시트, 실험별 불확도 not found | https://store-us.semi.org/products/mf153000-semi-mf1530-test-method-for-measuring-flatness-thickness-and-total-thickness-variation-on-silicon-wafers-by-automated-noncontact-scanning ; https://www.kla.com/wp-content/uploads/F50.pdf ; https://www.filmetrics.com/products/instruments/thin-film-reflectometers/filmetrics-f50 |
| S112-R12 | S112-G는 부분 재현, S112-H는 신규 봉인 홀드아웃으로 분리하고 결과 전 허용 오차·guard band 확정 | 웨이퍼 조건 실험 + JCGM 계측 적합성 지침; 신규 사례·허용치는 연구 설계 제안 | https://doi.org/10.3390/ma15124230 ; https://doi.org/10.1016/j.npe.2018.09.003 ; https://doi.org/10.1007/s11465-020-0624-0 ; https://www.iso.org/sites/JCGM/GUM-introduction.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
