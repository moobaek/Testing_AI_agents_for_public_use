---
id: C104-webgpt-critic
question_id: C104
domain: environment-energy
source: webgpt-critic
title: 청정실 평균값을 국소 온습도 대신 쓸 수 있는 조건
origin: platform_all/factory_automation_mvp_web/claude/jena-laya-integration-20261010.md — 같은 시점의 실제 국소 관측만 공정에 연결
---
# C104 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C104 · 반대 증거 · 실패 사례 — 클린룸 온습도 센서의 공간 대표성

조사일: 2026-11-29. 대상: TAKT 제조 시뮬레이터, AMS 환경 이상 진단, 공통 물리 엔진. Deep Research는 사용하지 않았다.

## 0. 판정과 조사 범위

**판정: 공간 보정 모델을 일반적으로 승인하지 않는다. 센서 교정, 공간 대표성, 동적 검출, 시설 서비스 계량을 각각 독립 검증하기 전에는 장비 환경을 정상으로 확정할 수 없다. 반대로 공간 보정의 추가 복잡성이 반드시 이득이라는 명제도 기각한다.**

기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/C104/webgpt.md (blob 0ace95faedee9e2d1486192737be5d2c890819af)를 GitHub 플러그인으로 읽었다. 기존 보고서의 ISO/IEST, Lin 등의 클린룸 실험, CIPM 포화압 식, 데이터 목록, 합성 발열 모델, 시설 수지를 반복하지 않는다. 이번 보고서는 기존 조사에서 다루지 않은 센서 방사 편향의 독립 실험, 비동기 T/RH 센서의 오류, 보정의 외삽 실패, 검증 논문의 적용범위 과대해석, 공개 비클린룸 원시 데이터의 실제 보류 비교에 집중한다.

이번 추가 조사의 핵심은 다음 네 가지이다.

| 반증 명제 | 근거 | 결론 |
|---|---|---|
| 같은 장소에서 교정된 센서를 놓으면 동일한 공기온도를 읽는다 | Shinoda 등(2021), 상용 센서 비교에서 공위치 간 차이 최대 1.8 K. https://doi.org/10.1016/j.enbuild.2020.110630 | 측정량 자체가 다를 수 있다. |
| T와 RH를 동시에 수신해 습도비를 계산하면 수분 상태가 정확하다 | Chen & Teng(2021), 밀폐 챔버의 비동기 응답 실험. https://doi.org/10.1016/j.buildenv.2020.107555 | 시각 일치만으로 물리적 응답이 일치하지 않는다. |
| 평균 오차 개선은 경보 시각 개선을 보장한다 | 이번 직접 분석: 공개 실내 센서 CSV의 보류 회차에서 고정 편향 보정이 두 변수의 MAE를 크게 줄였으나 참조 상향 교차의 60초 이내 대응은 모두 실패. https://github.com/IoTsec/Room-Climate-Datasets | 평균 오차와 사건 성공을 별도 판정한다. |
| CFD 검증 논문의 정확도는 공정 위치 T/RH 검증으로 이전할 수 있다 | Yarahmadi 등(2026)의 검증 대상은 주로 기류·압력·필터 관련 변수이며 자료는 요청 제공. https://doi.org/10.1007/s44408-026-00101-w | 검증된 물리량·위치·상태만 승인한다. |

### 0.1 근거의 성격

- [확립/실측] 물리적 보존식 또는 논문이 특정 실험에서 보고한 결과. 외삽을 보증하지 않는다.
- [관행] 표준, 계측 및 검증 가이드의 권고. 제품별 공정 한계와 다르다.
- [반증/직접 분석] 이번 채팅에서 공개 원시값으로 재계산한 결과 또는 명시적으로 가정한 수학적 반례. 별도로 표시한다.
- [불확실/논쟁적] 적은 센서로 항상 충분하다는 주장, 보정 모델 또는 CFD가 언제나 더 낫다는 주장, 다른 시설에 계수를 그대로 이전한다는 주장. 현장 독립 시험이 없으면 어느 쪽도 일반화하지 않는다.
- not found는 조사에서 해당 조건의 근거를 확보하지 못했다는 뜻이지 자료가 존재하지 않는다는 뜻이 아니다.

전제: 실내 공기의 온도(°C)와 RH(%RH), 비응축 및 대기압 부근을 기본 대상으로 한다. RH 차이는 퍼센트포인트(pp), 온도 차이는 K로 표기한다. 공정의 실제 제어 목표, 장비 위치, 열 배출 분율, 위험 허용 범위는 제시되지 않았으므로 수치 합격 한계를 임의로 산업 표준처럼 정하지 않는다. 밀폐 공정 챔버, 웨이퍼 자체의 온도, 국소 표면 수막은 다른 측정 대상이다.

검색 경로: cleanroom thermal gradients process tools, minienvironment, sensor radiation influence, commercial room temperature sensors, transient humidity measurements, asynchronous humidity ratio error, cleanroom CFD validation, temperature mapping, public multizone HVAC datasets, room climate sensor networks. 출판사·대학 저장소·데이터 저장소를 열람했다. 일부 출판사 페이지는 403 또는 캐시 오류로 전문 접근이 안 되어 초록·검색으로 제공된 원문 발췌·기관 서지에 근거했다. 아래 수치 중 외부 문헌에서 인용한 값과 우리 분석 값을 구별한다. 공개 CSV는 실제로 GitHub에서 읽어 계산했다. 현장 클린룸 데이터는 직접 확보하지 못했다.

## 1. (a) 무엇을 반증하는가 — 측정량, 관측 단위와 정보 경계

### 1.1 같은 센서값이 같은 결정을 의미하지 않는다

[제안] 대표성은 평균 공간 상태의 성질이 아니라 **측정값을 특정 결정에 사용할 수 있는가**에 관한 조건부 판정으로 정의한다. 다음 세 결정을 구별한다.

| 결정 | 대상량 | 참조 관측 단위 | 실패 |
|---|---|---|---|
| 시설 공조 제어 | 구역 또는 환기계통의 지정 제어값 | 구역·서비스 경계·시각 | 제어 불안정 또는 서비스 부족 |
| 공정 노출 판정 | 장비 흡입구, 작업점, 제품 취급점의 실제 공기 T/RH | 장비·좌표·높이·공정 상태·시각 | 국소 정상/이상 오분류 |
| 원인 및 레버 추천 | 국소 열·수분 발생, 공급 유량, 센서 이상 | 열원/서비스 경계·사건·시각 | 원인과 조치의 잘못된 연결 |

ISO 14644-3의 설치 성능 시험과 공정 측정의 구분은 기존 보고서와 동일한 범위 제한이다(공식 표준 소개 https://www.iso.org/standard/14644-3). ISO 7726:2025의 계측기와 인간 열환경 관련 범위도 제조 공정 합격 계약과 별개이다(https://www.iso.org/standard/78238.html). 여기의 결정 단위와 실패 정의는 프로젝트 제안이다.

관측 식을 다음과 같이 분해한다.

$$y_r(t)-X_i(t)=[X_r(t)-X_i(t)]+[y_r(t)-X_r(t)].$$

- $X_i$ : 장비 목표 위치의 실제 상태(T 또는 RH).
- $X_r$ : 기준 공간 센서 위치의 실제 상태.
- $y_r$ : 설치 센서 출력.
- 모든 항은 온도에 대해 K, RH에 대해 pp로 동일 단위를 사용한다.

첫 항은 공간 차이, 둘째 항은 계측 오차이다. 독립 참조 $z_i$도 오차를 갖는다. 따라서 실측 비교 $y_r-z_i$에는 참조 오차도 포함된다. 같은 장소 두 센서가 다르다는 사실만으로 공간 구배의 크기를 추정할 수 없고, 같은 값을 읽는다고 두 센서가 정확한 것도 아니다. 근거: Lundström & Mattsson의 공위치 방사오차 계측 https://doi.org/10.1016/j.expthermflusci.2020.110082 ; Shinoda 등 https://doi.org/10.1016/j.enbuild.2020.110630 . 위 분해는 정의에 따른 항등식이다.

### 1.2 정보의 시간 경계와 잘못된 정답지

추론의 입력은 결정 시각 $t$ 이전에 실제로 도착한 센서값, 공급 서비스 측정, 장비 상태 및 이용 가능한 설정만이다. 장비의 실제 열원, 독립 국소 기준계, 사후 발견된 fault_id는 평가용일 수 있으며 운영 입력인 경우에만 허용한다. 측정 시각(sample), 수신 시각(receive), 센서 내부 응답, 시설 제어기 집계 시각을 구분한다.

[제안] 관측 행에는 room_id, tool_id, point_role, x/y/z_m, sensor_id, sensor_type, calibration_id, reference_id, sample_at, received_at, load_state, supply_state, quality_flag를 기록한다. 기준점의 정답을 얻기 위해 사후 측정값을 채우는 보간은 평가용 처리와 추론용 처리를 분리한다. 현재 질문에 대응하는 장비 공정별 실제 허용오차와 허용 지연: not found.

주의: 공간 센서가 시설 제어루프의 피드백 입력이면 그 값 자체가 설정값 가까이 유지되는 상황은 제어루프의 결과일 수 있다. 이 값으로 동일 제어기의 결과를 다시 검증하면 독립성이 부족하다. 이는 논리적 검증 설계 반례이며 현장 빈도에 대한 수치는 not found. 상용 thermostat의 제어값과 참조 공기온도 차이에 대한 실험 근거: https://doi.org/10.1016/j.enbuild.2020.110630 .

## 2. (b) 공간 오차처럼 보이지만 실제는 계측 오차인 실패

### 2.1 센서 외피의 방사열 — 교정 후에도 발생하는 측정량 혼동

[확립/실측] Hans Lundström, Magnus Mattsson (2020), Experimental Thermal and Fluid Science 115, 110082, Radiation influence on indoor air temperature sensors. https://doi.org/10.1016/j.expthermflusci.2020.110082 ; 공개 기관 원문 https://hig.diva-portal.org/smash/get/diva2%3A1412981/FULLTEXT01.pdf . 출판사 본문 발췌의 실험 및 식, 기관 원문 검색 결과 확인.

센서는 공기의 온도를 직접 읽는 이상적인 수학적 점이 아니라 자기 자신의 온도에 반응한다. 열원의 복사, 케이싱, 대류 및 리드선의 열전달에 영향을 받는다. 이 연구는 풍동과 제어된 복사환경에서 열전대와 서미스터를 비교했다. 작은 온도 차이로 센서 공기온도가 교정되는 상황이더라도 설치 후 열원 근처에서 편향이 발생할 수 있음을 보여준다. 위 논문.

센서 열수지의 단순화(원문 Eq. 1–7을 바탕으로 한 확장):

$$C_s {dT_s\over dt}=h_c A(T_a-T_s)+\epsilon\sigma A(T_{rad}^4-T_s^4)+P_{self}+G_{lead}(T_{lead}-T_s).$$

$T_s,T_a,T_{rad},T_{lead}$ [K]: 센서, 공기, 등가 복사환경, 리드선 기준온도. $C_s$ [J/K]: 센서 열용량. $A$ [m²]: 유효 열교환 면적. $h_c$ [W/(m² K)]: 대류 열전달계수. $\epsilon$ [-]: 유효 방사율, $\sigma=5.67\times10^{-8}$ [W/(m² K⁴)], $P_{self}$ [W]: 센서 자기발열, $G_{lead}$ [W/K]: 리드선 유효 열전도. 실제 면적·형상계수는 조건에 따라 달라진다.

정상 상태에서 자기발열과 리드선 효과를 무시하고 복사를 선형화하면, $h_r$ [W/(m² K)]와 $RSF=h_r/h_c$ [-]에 대해:

$$T_s-T_a={RSF\over1+RSF}(T_{rad}-T_a).$$

이 식은 해당 논문의 방사 민감도 정의에서 직접 정리했다. 같은 공기온도라도 복사환경과 기류가 달라지면 센서 읽음이 달라질 수 있다. 반대로 복사환경과 공기온도가 같고 자기발열·리드선 오차도 충분히 작다면 방사 편향은 사라진다. 이것이 반대 결론이 성립하는 조건이다. RSF를 센서 모델별로 계측하지 않고 일정한 공장 공통 상수로 쓰면 검증되지 않은 가정이 된다. 출처: https://doi.org/10.1016/j.expthermflusci.2020.110082 .

원문에는 풍동 0.05–1.0 m/s, 상부 복사표면 약 30/40/50°C, 공기 약 20°C 조건이 제시되어 있다. 낮은 유속에서 주변 표면과 센서의 온도차 5 K일 때 대표 센서에서 약 1 K 규모의 오차가 가능하다고 기술한다. 특정 센서 개조로 방사 민감도를 원래의 약 20–40%로 낮추었다. 이 값은 클린룸 장비 위치의 공간 편차가 아니라 시험된 기기의 복사 영향이다. 해당 범위에서의 센서별 RSF는 원문 Figure 5를 참조하며, 다른 케이스·기류에 적용할 범용 계수는 not found. 출처: https://doi.org/10.1016/j.expthermflusci.2020.110082 .

### 2.2 실제 센서 간 비교 — 더 많은 센서가 더 정확하다는 명제의 제한

[실측] Jun Shinoda, Angelos Mylonas, Ongun B. Kazanci, Shin-ichi Tanabe, Bjarne W. Olesen (2021), Energy and Buildings 231, 110630. https://doi.org/10.1016/j.enbuild.2020.110630 ; https://www.sciencedirect.com/science/article/abs/pii/S0378778820334162 . 출판사 초록 및 소개 열람.

사무실을 모사한 기후 챔버에서 무선 9종, 유선 2종 센서를 공기온도 및 흑구온도 참조 센서와 비교하였다. 33 및 61 W/m²의 냉방부하, 전공기식과 복사 냉방식(환기 포함), 위치 및 높이를 바꾸어 시험했다. 같은 위치의 기기간 차이는 최대 1.8 K였다. 일반적인 유선 센서가 오히려 흑구 측정에 가까운 경향을 보였고, 높은 부하에서는 복사 냉방 조건의 참조값 편차가 더 작았다. 특정 기후챔버 결과로, 전자산업 클린룸의 대표성 오차 분포는 아니다. 출처: 위 논문.

[반증/제안] 센서 여러 개의 평균은 독립 무편향 잡음의 일부를 줄일 수 있지만, 공통된 방사 영향·설치 높이·측정량 혼동은 제거하지 않는다. 센서 $n$개의 평균 오차가 $e_j=b+\eta_j$이고 $\eta_j$가 독립이고 분산 $\sigma_\eta^2$ [K² 또는 pp²]이면 평균의 MSE는 $b^2+\sigma_\eta^2/n$이다. $b$는 공통 편향이다. 따라서 동일 케이싱을 가진 센서를 더 놓는 것만으로 $b$가 사라지지 않는다. 이는 수학적 반례이며 독립성은 가정이다. 실제 센서 간 차이 근거: https://doi.org/10.1016/j.enbuild.2020.110630 .

### 2.3 공간 위치와 높이: 평균값을 맞추면서 위험점을 놓칠 수 있다

[실측/인접 영역] M. Arnesano, G. M. Revel, F. Seri (2016), Automation in Construction 68, 223–234, A tool for the optimal sensor placement to optimize temperature monitoring in large sports spaces. https://doi.org/10.1016/j.autcon.2016.05.012 ; https://www.sciencedirect.com/science/article/pii/S0926580516300929 . 초록 확인.

실내 수영장 적용에서 기존 온도조절기의 위치에 기인한 오차가 센서 명세 ±0.5°C보다 컸던 기간 비율이 42%였고, 최적 위치 적용 후 1.5%로 줄었다고 보고한다. 분모는 연구에서 고려한 전체 기간이다. 이 값은 측정 위치가 중요한 실제 인접 분야의 사례이며, 클린룸에서의 개선 비율·허용 오차·센서 수에 그대로 대입할 수 없다. 수평 온도장 최적화가 공정 높이 또는 잠깐의 열원 켜짐 상태까지 대표한다는 증거: not found.

[제안] 동일 x,y에서 실제 공정 높이 $z_i$와 설치 높이 $z_r$를 비교한다. 국소 선형구배 가정에서

$$\delta T_z\simeq g_z (z_r-z_i),\quad g_z={T(z_2)-T(z_1)\over z_2-z_1}.$$

$g_z$ [K/m], 높이 [m], $\delta T_z$ [K]. RH도 pp/m로 유사한 차분이 가능하다. 비선형 층상화, 장애물 뒤의 급변, 벽면/장비 내부로 넘어가는 불연속에서는 단일 기울기를 적용하지 않는다. 여러 점의 측정은 **같은 시간의** 공간 변화와 시간 변화를 구별하기 위해 필요하다. 공정에 필요한 높이·간격의 보편적 수치: not found. 위 식은 차분의 정의이며, 공간 위치 의존 실험의 근거는 Shinoda 등 https://doi.org/10.1016/j.enbuild.2020.110630 ; Arnesano 등 https://doi.org/10.1016/j.autcon.2016.05.012 이다.

## 3. (b,c) 동적 센서가 가짜 습도 이상을 만드는 실패

### 3.1 온도와 습도의 시정수 불일치

[실측] Wei-Jen Chen, Tun-Ping Teng (2021), Building and Environment 190, 107555. https://doi.org/10.1016/j.buildenv.2020.107555 ; 기관 초록 https://scholar.lib.ntnu.edu.tw/en/publications/a-compensation-algorithm-to-reduce-humidity-ratio-error-due-to-as-2/ . 출판사 전문 직접 열람은 403이므로 저자 기관의 원문 초록으로 확인했다.

T/RH 센서 쌍의 시간상수 차이가 7 s인 밀폐 챔버에서 +10°C/min으로 25°C에서 35°C까지 가열하는 실험. 실제 습도비가 18.0 g/kg(dry air 기준)로 일정해야 하지만 센서에서 계산한 습도비는 최대 28.2 g/kg까지 증가했다. 기준 18.0 대비 약 57%의 상대오차이다. 저자 보정 알고리즘 적용 최대값은 19.2 g/kg이었고, 최대 오차 감소율은 논문 보고 88.9%이다. 이 실험은 비동기 시정수가 수분 생성처럼 보이는 현상을 직접 확인한 것이다. 온도 변화율 및 절대 습도 상태가 다른 클린룸에서 동일 오차율이나 감소율을 기대할 수 없다. 위 출처.

RH의 물리적 계산은 기존 보고서의 ASHRAE 심리공기식(https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx)에 따르되, 이번에는 관측값의 동적 불일치를 명시한다.

$$\tau_T {dy_T\over dt}=T-y_T,\qquad \tau_H {dy_H\over dt}=RH-y_H.$$
$$\hat p_v={y_H\over100}\,p_{ws}(y_T),\qquad \hat w=0.62198{\hat p_v\over p-\hat p_v}.$$

$y_T$ [°C], $y_H$ [%RH], $\tau_T,\tau_H$ [s], $p,p_v,p_{ws}$ [Pa], $w$ [kg_water/kg_dry_air]. 압력이 일정하고 센서가 동일 위치의 공기를 본다는 가정이다. 같은 시각에 기록한 $y_T,y_H$가 서로 다른 과거의 물리 상태를 반영하면 $\hat w$는 같은 시각의 참 $w$가 아니다. 식은 1차 응답의 예시이며 해당 연구의 보정 알고리즘을 그대로 복제한 것은 아니다.

일정 수증기 부분압과 작고 일정한 온도 상승률을 가정하면, 초기 과도구간 이후 $y_T\simeq T-\tau_T\dot T$, $y_H\simeq RH-\tau_H\dot{RH}$이고 $\dot{RH}/RH\simeq-\gamma \dot T$, $\gamma=d\ln p_{ws}/dT$ [1/K]이다. 따라서

$$ {\hat p_v-p_v\over p_v}\simeq \gamma(\tau_H-\tau_T)\dot T.$$

$\dot T$ [K/s]. 가열할 때 RH 응답이 T보다 느리면 수증기압을 과대 추정할 수 있고 냉각 시 부호는 반대가 될 수 있다. 센서 시정수 동일·온도 변화 충분히 느림·공위치와 수분 상태 안정이라는 조건에서는 이 1차 비동기 항이 작아진다. 큰 온도 변화, 두 개 이상의 시정수, 히스테리시스, 센서 자체 온도 오차, 결로에는 이 근사를 그대로 적용하지 않는다. 유도는 본 보고서의 1차 선형화이며 실험 근거는 Chen & Teng https://doi.org/10.1016/j.buildenv.2020.107555 이다.

### 3.2 단일 시정수의 외삽 실패

[실측] Yiheng (Ian) Wang, Carey J. Simonson, Robert W. Besant, Shang (2007), IEEE Transactions on Instrumentation and Measurement 56(3), 1074–1079, Transient Humidity Measurements—Part I: Sensor Calibration and Characteristics. https://doi.org/10.1109/TIM.2007.894881 ; 공개 저자 원고 발췌 https://www.researchgate.net/publication/3091772_Transient_Humidity_Measurements-Part_I_Sensor_Calibration_and_Characteristics . 공개 서지의 Shang 영문 이름 표기가 서로 달라 성만 확정하여 표기한다.

해당 고분자 정전용량 센서의 계단응답을 두 개의 지수 시간상수로 설명했다. 등온 실험 주요 시정수 약 3 s, 온도와 습도가 함께 변하는 실험에서 약 한 자릿수 규모 증가(약 10배). 이를 모든 센서의 3–30 s 일반 범위로 사용하면 안 된다. 공조의 전달 지연과 센서의 응답 지연을 나누지 않으면 실제 장비 환경이 늦게 변하는 것으로 잘못 해석할 수 있다. 출처: 위 논문.

Part II: Wang, Simonson, Besant, Shang (2007), IEEE Transactions on Instrumentation and Measurement 56(3), 1080–1086, https://doi.org/10.1109/TIM.2007.894882 . 제습 로터 하류의 계측기 출력은 장치와 계측기의 복합 응답이다(초록 확인). 장비의 습기 제거 반응을 센서 시정수와 별도 식별해야 한다는 직접적인 인접 사례다.

두 1차 모드의 간단한 계단응답을 다음과 같이 표현할 수 있다.

$$y(t)=X_\infty+(X_0-X_\infty)\left[a e^{-t/\tau_1}+(1-a)e^{-t/\tau_2}\right],\quad 0\le a\le 1.$$

$y,X_0,X_\infty$는 동일 측정 단위, $t,\tau_1,\tau_2$ [s], $a$ [-]. 이는 두 지수 모드의 일반형이며 논문 센서의 특정 추정 계수는 아니다. 우리 공장 설치 상태에 맞는 $a,\tau_1,\tau_2$와 유속·온습도에 따른 변화: not found.

[실측/인접 분야] Rocha, Martins, Martins, Ferreira Tinôco, Saraz, Lacerda Filho, Fernandes (2014), PLOS ONE 9(5):e95874. https://doi.org/10.1371/journal.pone.0095874 . PVC 보호 케이스 유무를 비교한 풍동 실험·수치 연구에서 케이싱과 경계층 유동을 고려해야 한다고 보고한다. 같은 센서 소자라도 실제 조립 상태가 시험 조건과 다를 수 있다는 근거다. 이 연구는 농업 공정 측정을 대상으로 하므로 특정 클린룸 센서의 설치 시정수 자료는 아니다.

### 3.3 짧은 사건은 물리적으로 보이지 않을 수 있다

[수학적 반례, 가상 입력] 기준 온도에서 $A$ [K]만큼 상승하는 지속시간 $D$ [s]의 사각 펄스를 1차 센서($\tau$ [s])로 관측하면 최대 응답은 $A(1-e^{-D/\tau})$이다. 경보에 필요한 상승량 $H$ [K]가 최대 응답보다 크면 센서가 연속 측정되어도 경보는 발생하지 않는다.

$$D_{\min}=-\tau\ln(1-H/A),\qquad 0<H<A.$$

예시: $A=1.0$ K, $H=0.5$ K, $\tau=30$ s라고 임의 가정하면 $D_{\min}=20.79$ s. 실제 10 s 펄스의 최대 응답은 0.283 K이다. 이는 실측 범위가 아니라 지수 응답에서 계산한 반례이며, Wang 등 https://doi.org/10.1109/TIM.2007.894881 에서 보고한 센서 동특성 때문에 이 문제를 검토할 필요가 있다.

센서 역보정 $\hat X=y+\tau\dot y$는 1차 모델이 정확할 때의 형식적 역식이다. 차분 $\dot y\approx(y_k-y_{k-1})/\Delta t$를 쓰면, 독립 잡음의 표준편차 $\sigma$에 대해 차분항 $\tau\dot y$의 잡음 표준편차는 $\sqrt2\tau\sigma/\Delta t$이다. 따라서 급격한 응답을 복원하려는 보정이 잡음 또는 오경보를 키울 수 있다. 이것도 가정에 따른 유도이지 클린룸 실측 결과가 아니다. 센서의 비선형·복합 응답과 비교할 근거: https://doi.org/10.1109/TIM.2007.894881 ; https://doi.org/10.1016/j.buildenv.2020.107555 .

[제안] 사건의 실제 지속시간 분포, 설치 상태 시정수, 샘플 간격과 집계 방식을 독립 시험한다. 경보 누락률을 정상 데이터의 평균 오차로 대신하지 않는다. 순수 이론상 샘플 사이에서 발생하고 끝나는 사건도 관측되지 않을 수 있으므로 서브스텝 계측 또는 검출불가 상태를 지원해야 한다.

## 4. (b,c) 모델과 표준을 잘못 적용하는 실패

### 4.1 높은 환기횟수 또는 적격성 합격이 국소 온습도 보증인가?

아니다. 적격성의 대상량과 시험 상태를 먼저 확인해야 한다. 기존 C104가 사용한 직접 전자산업 사례 Lin, Tung, Hu, Chen(2011), Building and Environment 46(6), 1235–1242, https://doi.org/10.1016/j.buildenv.2010.10.028 에서는 장비 발열 플룸과 급기·환기 방식 차이가 중요했다. 기존 논문을 재인용하는 이유는 다음의 비교 교란 때문이다. 공개 원문 발췌 https://www.sciencedirect.com/science/article/pii/S0360132310003203 에서 두 환기 방식의 공급 상태가 동일하지 않다: wall-return 0.36 m/s, 23.1°C, 120 ACH; FDCU-return 0.38 m/s, 22.6°C, 130 ACH. 환기 방식 차이 하나의 인과효과로 결과 전체를 분리할 수 있는 교차 실험을 이번 조사에서 확인하지 못했다. 따라서 해당 개선 수치를 임의의 설비/풍량에 보편 적용하지 않는다.

[실측/반대 방향] Yarahmadi, Damiri, Darvishi, Alipoor, Pourbabaki, Moridi, Sharifi, Borhani Jebeli (2026), Aerosol and Air Quality Research 26, 25. https://doi.org/10.1007/s44408-026-00101-w ; 공개 본문 https://link.springer.com/article/10.1007/s44408-026-00101-w . 세 Grade B 제약 클린룸의 환경 시험에서 저자가 제시한 온도·RH 범위(22±2°C, 45±15%RH) 안에 들었고, 환기횟수 82–86 h⁻¹을 보고했다. 저자들이 시행한 CFD 검증의 상관지표는 품질계수·압력·속도에 관한 것이며, 작업점과 룸 동시 T/RH 시계열의 추정·지연 검증과 다르다. 본문 §4.1과 데이터 이용 조항에 따르면 데이터는 교신저자에게 합리적인 요청을 해야 얻을 수 있다. 이 사례의 온습도 범위는 반도체 공정 허용값이 아니고, 해당 연구의 공간 적격성이 개별 공정 위치의 동적 대표성을 증명하지 않는다. 논문에서 여러 시설 운영 변수의 유의차를 찾지 못한 결과 역시 장비 위치 온습도의 동등성 검정은 아니다. 위 출처.

[관행] ISPE의 Controlled Temperature Chamber Mapping, Pharmaceutical Engineering (2012년경 공개 자료, 정확 발행일 not found)는 제품이 노출되는 극값 위치, 정상 이용 방식, 작업시간, 적재·하역, 고장 조건을 고려하여 영구 센서 위치를 선정하고 독립 모니터링을 사용하는 접근을 설명한다. https://ispe.org/pharmaceutical-engineering/white-papers/controlled-temperature-chamber-mapping . 이는 제약 저장 챔버 지침이며 제조 클린룸의 고정 센서 수 또는 반도체 공정의 규제 조항은 아니다. 공정의 위험점이 적격성 조사 표본에 포함되어야 한다는 설계 참고로만 사용한다.

### 4.2 평균 공기교환율로 국소 시정수의 상한을 만들면 안 된다

[제안/유도] 완전 혼합, 일정 유량, 유입 농도 고정, 추가 열·수분원이 없다는 제한에서 구역 수송의 특성시간은 $\tau_{mix}=V/\dot V=3600/ACH$ [s]이다. $V$ [m³], $\dot V$ [m³/s], $ACH$ [h⁻¹]. 단순 혼합식의 해이며 실제 장비 주변 최대 도달시간은 아니다. Lin 등의 사례와 2025년 클린룸 CFD 리뷰는 기류·장애물·반환 경로의 영향을 보여준다. https://doi.org/10.1016/j.buildenv.2010.10.028 ; https://doi.org/10.1155/ina/4302921 .

예시로 전체 체적의 대부분을 잘 통과하는 주류와 약하게 연결된 국소 포켓의 체적 $V_i$ [m³]를 분리한다. 국소 교환량 $\dot V_i$ [m³/s]가 작다면 $\tau_i=V_i/\dot V_i$는 전체 $\tau_{mix}$보다 커질 수 있다. 극한 $\dot V_i\to0$이면 전체 환기량을 유지하면서도 국소 전달 시간이 제한 없이 커지는 수학적 반례가 된다. 이는 실제 클린룸에서 무한한 시정수가 측정되었다는 뜻이 아니다.

[제안] 소구역 모델의 열수지에서 $Q_{air}$ [W]가 국소 공기에 실제 전달되는 현열이고, 유효 공기 열전달률 $K$ [W/K]이면 정상상태 $\Delta T=Q_{air}/K$이고 열용량 $C$ [J/K]에 대해 $\tau=C/K$이다. 정상상태 온도차만으로는 $Q_{air}$와 $K$를 각각 식별할 수 없다. 장비 전력 $P_{tool}$ [W] 중 공기로 방출되는 분율 $f$ [-]을 모른다면 $Q_{air}=fP_{tool}$로 두어도 식별되지 않는다. 예를 들어 모든 $(Q,K,C)$를 양수 $\lambda$배 한 모델은 동일 $\Delta T$와 $\tau$를 가진다. 즉 국소 T 시계열이 맞더라도 절대 열부하·시설 에너지가 맞는다는 보장이 없다. 이는 수지식으로부터의 식별성 반례이다. 열원과 반환 방식 실측 근거 https://doi.org/10.1016/j.buildenv.2010.10.028 ; 시설/공조 물리량 측정 비교용 데이터 https://doi.org/10.1038/s41597-022-01858-6 .

### 4.3 CFD 색상 그림과 높은 상관계수의 함정

[관행/문헌 감사] D. N. Sørensen, P. V. Nielsen (2003), Indoor Air 13(1), 2–17, Quality control of computational fluid dynamics in indoor environments. https://doi.org/10.1111/j.1600-0668.2003.00170.x ; https://pubmed.ncbi.nlm.nih.gov/12608921/ . 저자는 난류·경계조건 모델링 및 수치 격자·차분의 오류를 다루고 결과의 검증 가능성을 높이는 정보 공개를 권고한다.

2025년 Indoor Air, article 4302921, Considerations for Computational Fluid Dynamics Studies of Cleanrooms Exceeding Classical Indoor Air Simulations: A Systematic Review. https://doi.org/10.1155/ina/4302921 . 저자 이름은 이번 접근 경로에서 독립적으로 확인하지 못해 not found로 남긴다. 검색으로 반환된 원문 §5–7 및 문헌 조사 방법 발췌는 확인했으나 직접 열기는 403이었다. 리뷰에 포함된 103편 중 검증 방법별 집계에서 실규모/현장 측정 49%, 기존 외부 연구 자료 15%, 검증 정보 미기재 30%로 보고하였다. 검증 정보 누락은 검증 미수행과 동일하지 않다. 전체 514 검색 결과 중 중복 및 접근 불가 문헌이 있었고, 리뷰는 열 효과를 다룬 연구가 상대적으로 적다고 설명한다. 이 비율들은 리뷰 표본의 방법 분포이지 T/RH 모델의 성공률이 아니다. 보조자료(문헌 행렬 및 CFD 사례)는 논문의 Supporting Information에 있고 LES 바닥 유동 예제는 https://doi.org/10.3217/8qzf0-2sx40 에 연결된다. 이 자료를 실제 공정 T/RH 동시 기준계 데이터로 해석하지 않는다.

CFD의 실패를 분리하는 방법 [제안]:

| 시험 | 비교량 | 통과해도 아직 미확정인 것 |
|---|---|---|
| 격자·시간간격 민감도 | 동일 위치의 T/RH·속도·교차시각 | 실제 경계조건의 정확성 |
| 유량·압력 검증 | m³/s·Pa, 독립 기준계 | 온도 및 수분 수송 |
| 에너지 수지 검증 | W, 습기 kg/s | 국소 센서 복사 편향 |
| 국소 T/RH 맵 검증 | K·pp, 독립 위치 및 높이 | 과도 응답과 사건 검출 |
| 독립 과도 상태 검증 | 누락·오경보·지연 | 다른 장비·다른 시설 외삽 |

표는 본 프로젝트의 검증 단계이며 근거는 위 두 CFD 문헌 및 Yarahmadi 등 https://doi.org/10.1007/s44408-026-00101-w 이다. 난류 모델을 더 정교하게 선택한다고 잘못 설정된 경계조건·센서 측정량이 자동으로 교정되지는 않는다. 장비별 T/RH 공간 모델의 재현 실패율 또는 논문 간 독립 복제 시험: not found. 위 리뷰의 검증 보고 부족을 재현 실패로 부풀리지 않는다.

### 4.4 어느 때는 단일 센서가 더 낫다

[반증/수학적 조건] 보정 모델이 $\hat X=X_r+\hat d$이고 실제 위치차가 $d=X_i-X_r$라 하자. 기준판의 제곱 오차 $d^2$, 보정 모델의 제곱 오차 $(\hat d-d)^2$의 차이는 $\hat d^2-2\hat d d$이다. 보정으로 개선되는 조건은

$$2\hat d d>\hat d^2.$$

동일 단위(K 또는 pp)에서 부호가 맞고 크기가 적절해야 한다. 실제 차이가 0이거나 방향이 바뀌면 정적 보정은 더 나쁠 수 있다. 예를 들어 훈련 상태의 $d=+1$ K에서 $\hat d=+1$ K를 고정했는데 보류 상태에서 $d=-0.2$ K라면 기준판 절대오차 0.2 K, 후보 1.2 K가 된다. 숫자는 본 보고서의 가상 반례이다.

실측으로 전자산업 모든 장비에서 이러한 순위 역전이 발생하는 비율: not found. 그러나 부하 및 냉방 방식에 따라 상용 센서의 참조 편차가 달라졌다는 Shinoda 등의 결과는 조건부 보정을 별도 검증할 이유가 된다. https://doi.org/10.1016/j.enbuild.2020.110630 .

따라서 현장 보류 시험에서 기준판이 절대 계약을 만족하고 복잡한 모델의 이득이 불명확하다면 기준판을 유지한다. 별도 공간 보정을 도입하는 데는 실측 필요성이 전제되어야 한다.

## 5. (c) 숫자와 이전 제한 — 새로 확인한 수치의 감사표

| 연구(저자, 연도, 학술지) | 보고 수치와 분모/조건 | 오해하면 안 되는 점 | 원문 |
|---|---|---|---|
| Shinoda 등, 2021, Energy and Buildings | 11종 비교(무선 9, 유선 2), 33/61 W/m², 공위치 센서 차이 최대 1.8 K | 센서 간 차이이지 클린룸 공간 구배가 아니다. | https://doi.org/10.1016/j.enbuild.2020.110630 |
| Lundström & Mattsson, 2020, Experimental Thermal and Fluid Science | 풍동 0.05–1.0 m/s, 약 20°C 공기, 상부 30–50°C; 낮은 유속에서 표면-센서 차 5 K일 때 약 1 K 규모 오차 가능; 개조 후 원 민감도의 20–40% | 특정 형상·방사·풍동 조건이다. | https://doi.org/10.1016/j.expthermflusci.2020.110082 |
| Chen & Teng, 2021, Building and Environment | 시정수 차 7 s, 가열 10 K/min, 25→35°C, 18.0→최대 28.2 g/kg; 오차 약 57%(18.0 기준); 보정 최대 19.2 g/kg | 높은 변화율의 밀폐 챔버 사례, 공장 전체의 상시 오차 아님. | https://doi.org/10.1016/j.buildenv.2020.107555 |
| Wang 등, 2007, IEEE TIM | 등온 주요 시정수 약 3 s, 비등온·습도 동시 변화에서 약 10배 증가 | 소자·케이싱·교정 조건 별도로 필요. | https://doi.org/10.1109/TIM.2007.894881 |
| Arnesano 등, 2016, Automation in Construction | ±0.5°C 명세보다 큰 위치오차의 기간비율 42%→1.5% | 수영장 조건이며 클린룸 레이아웃 최적 센서 수 아님. | https://doi.org/10.1016/j.autcon.2016.05.012 |
| Yarahmadi 등, 2026, Aerosol and Air Quality Research | 3개 Grade B 룸; 82–86 h⁻¹; 저자 제시 범위 22±2°C, 45±15%RH | 정적 합격이지 동시 참조 시계열·반도체 기준 아님. | https://doi.org/10.1007/s44408-026-00101-w |

장비별 운전/정지에 따른 국소 T 편향의 통합 분포, 높이별 RH 구배 분포, FFU 변화 이후 공정 위치의 수송 지연 상위분위수, 공장 공통 RSF, 경보 허용 지연과 불량률의 대응 관계, 여러 팹의 독립 재현 시험: **not found**. 표의 개별 조건을 섞어 하나의 확률분포를 만드는 것은 금지한다.

## 6. (d) 공개 검증 자료의 적격성 감사

이번에 찾은 새 자료는 다음과 같다. 기존 OSF/Botero-Valencia 데이터는 일반 보고서에서 이미 검토했으므로 목록을 반복하지 않는다.

| 자료 및 출처 | 이용 조건 및 포함 내용 | 무엇을 검증할 수 없는가 |
|---|---|---|
| Morgner, Müller, Ring, Eskofier, Riess, Armknecht, Benenson (2017), ESORICS, 324–343. https://doi.org/10.1007/978-3-319-66399-9_18 ; https://cris.fau.de/publications/124052984/ ; 데이터 https://github.com/IoTsec/Room-Climate-Datasets | 공개 저장소, README에 연구 인용 요청. 3개 장소, 위치별 3–5 노드, 온도/RH/시각·활동·문창문 라벨, 평면도. 저장소 루트에 별도 라이선스 파일을 찾지 못했다. 원자료 재배포나 상업 활용 허가를 임의로 주장하지 않고 이번에는 원시값의 통계만 산출한다. | 클린룸 아님. 독립 추적성 있는 공기 참조계, 장비 공정 노출, 실측 열수요 및 공조 전력 동시 연결: not found. groundtruth는 사람 활동 라벨이지 온습도의 물리 정답이 아니다. |
| Yoon, Jung, Im, Gehl (2022), Scientific Data 9, 775. https://doi.org/10.1038/s41597-022-01858-6 ; 데이터 https://doi.org/10.6084/m9.figshare.20520438.v3 | ORNL의 비점유 다구역 사무실, 난방 4·냉방 3 시험, 공개 데이터 설명상 1분 간격, 구역 T/RH와 급·환기, HVAC 구성요소 전력 및 유량, 500개 이상 설치 센서. 논문은 CC BY 4.0; 데이터 별도 라이선스 확인은 Figshare 직접 접근 실패로 not found. | 시험에서 장비·조명·인원 내부 발열을 배제하고 문·창문을 닫음. 공정 열 플룸 및 습식 장비 재현 자료가 아니다. 1분 집계는 더 짧은 사건의 검출을 입증하지 않는다. |
| Yarahmadi 등(2026) https://doi.org/10.1007/s44408-026-00101-w | 논문 공개, 원 데이터는 저자에게 합리적 요청 시 제공. | 공개 원시 동시 시계열 확인 실패. 제약 시설이고 반도체 장비와 다름. |
| Indoor Air(2025), 4302921 https://doi.org/10.1155/ina/4302921 ; https://doi.org/10.3217/8qzf0-2sx40 | 논문 보조자료 및 CFD 사례 공개 안내. | 문헌 매트릭스/수치 케이스는 공정 위치의 독립 물리 참조계가 아니다. |

Morgner 자료를 실제 분석했고, ORNL·Yarahmadi 원시 파일은 실행하지 않았다. ORNL 논문은 시설 서비스·에너지 측정의 인접 벤치마크로 가치가 있으나 실제 내부 열원 없는 시험이라는 제한 때문에 국소 장비 대표성을 입증하지 못한다. 반도체 제조 장비 센서 데이터처럼 보이는 자료도 존재한다(https://data.europa.eu/data/datasets/oai-zenodo-org-4282611). 하지만 이 카탈로그의 설비 센서 소개만으로 룸 및 독립 국소 T/RH 쌍의 존재를 확인할 수 없으므로 포함 근거로 삼지 않았다.

**요청한 정확한 자료:** 가동 반도체 클린룸, 실제 방 기준점과 장비 흡입구/작업점의 동시 추적성 있는 T 및 RH, 좌표·높이, 센서 응답·교정 불확도, 공정 열·수분 입력, 급기·배기 흐름, 시설 전력까지 공개적으로 접근할 수 있는 자료: **not found**. 공개 부족은 정확성의 반증 자체가 아니라 실증 주장에 대한 제약이다. 공개된 인접 자료가 많다는 이유로 부족한 열원·교정·정답지 열을 임의 합성하지 않는다.

## 7. (e) 실제 공개 원시 데이터의 독립 회차 비교 — 평균오차 개선이 사건을 구하지 못하는 사례

### 7.1 실험 계약과 재현 자료

이 절은 기존 보고서의 합성 발열 예제와 달리 **실제 센서 원시 CSV를 직접 읽어** 계산하였다. 외부 논문의 결과를 복제한 것이 아니라 이번 조사에서 새로 구성한 2회차 탐색적 반증 시험이다. 비클린룸, 센서 간 비교, 실제 장비 대신 의사 기준 노드라는 한계를 유지한다.

출처: Morgner 등(2017) https://doi.org/10.1007/978-3-319-66399-9_18 ; 데이터 설명 https://github.com/IoTsec/Room-Climate-Datasets/blob/master/README.md .

| 역할 | 파일 및 고정 blob SHA |
|---|---|
| 훈련 | https://github.com/IoTsec/Room-Climate-Datasets/blob/master/datasets-location_A/room_climate-location_A-measurement03.csv ; 65a24eedf569c44dce33a660ac661ddd81492e76 |
| 보류 | https://github.com/IoTsec/Room-Climate-Datasets/blob/master/datasets-location_A/room_climate-location_A-measurement04.csv ; 2c09aa45529ddf9539a61af841e24ee2d96a2b5e |

동일 location A의 독립 측정 회차 두 개를 파일 번호로 선택했다. 노드 2를 입력 센서, 노드 1을 보류 평가용 의사 기준점으로 두었다. 두 노드 선택은 배치 최적화가 아니며 실제 룸/장비 역할이나 높이를 확인한 것이 아니다. 훈련과 보류 데이터를 모두 가져와 계산했으나 후보 계수 및 임계값은 훈련 회차만으로 산출했다. 시험 설계는 정식 사전등록이 아니므로 확증적 추론이 아닌 탐색적 사례다.

- 입력: 해당 시각까지 수신되었다고 가정한 노드 2의 마지막 관측. 실제 통신 수신 로그는 없다.
- 노드 1 시각(평가 시계)에서 노드 2의 과거 최신값이 0–8 s 이내일 때만 대응. 미래값은 입력하지 않는다.
- B0: 노드 2 원값. B1: 훈련에서 추정한 노드 1−2 평균편향을 노드 2에 더한 값. B1은 고정 공간/센서 편향 가설을 검증하는 단순 후보이다.
- 임계값: 훈련 노드 1 대응값의 경험적 75% 분위수(정렬한 인덱스 floor(0.75*(N−1))). 엄격한 > 비교. 실제 공정 한계가 아니다.
- 사건: 연속 유효 행의 False→True, 초기 상태 True는 이미 진행 중인 사건이라 신규 교차에서 제외한다. 정답 사건을 시간 순서대로, 사용하지 않은 가장 가까운 후보 교차와 ±60 s 이내에서 1:1 대응시킨다. 60 s는 임의의 분석 허용창이지 공정 요건이 아니다. 동일 거리면 시간상 앞선 후보를 먼저 선택한다. 대응 없으면 지연은 NA, 누락 사건으로 남긴다.
- 센서 응답·공간 수송을 분리하는 계단시험이 없으므로 이 시험의 차이는 합성된 관측 불일치이며 어느 물리 원인인지 확정하지 않는다.

데이터 처리 결과:

| 항목 | 훈련 03 | 보류 04 |
|---|---:|---:|
| 전체 CSV 행(노드 1/2/3/4) | 2230 (557/558/557/558) | 4357 (1087/1094/1089/1087) |
| 유효한 노드1-노드2 쌍 | 557 | 1064 |
| 참조 행 중 대응 제외 | 0/557 | 23/1087 |
| 파일 시간 범위 [s] | 2230.791 | 4344.326 |
| 대응 노드 2 관측의 평균 나이 [s] | 1.592 | 1.709 |
| 보류 최대 나이 [s] | — | 7.862 |

보류 유효 쌍 사이 최대 간격은 16.318 s였다. 자료의 시각·행 정의는 위 README에 근거하고, 모든 수치는 이번 직접 계산이다. 23개 제외 구간을 정상으로 간주하지 않는다. 완전한 시간 가중 초과시간 대신 **대응된 관측 행의 비율**을 사용한다.

### 7.2 평가식

$$b={1\over N}\sum_{k=1}^N(\hat X_k-z_k),\quad
MAE={1\over N}\sum|\hat X_k-z_k|,\quad
RMSE=\sqrt{{1\over N}\sum(\hat X_k-z_k)^2}.$$

$N$은 유효 대응 행수, $z_k$는 의사 기준값, $\hat X_k$는 후보 또는 기준판 값. 모두 T이면 K, RH이면 pp. 동일 시각 물리 참값에 대한 절대 정확도는 아니다.

$A_k=\mathbf1[z_k>H]$, $B_k=\mathbf1[\hat X_k>H]$, $H$는 훈련 고정 임계값이다.

$$FNR={FN\over TP+FN},\quad FPR={FP\over TN+FP},\quad E_{thr}={FP+FN\over N}.$$

TP/TN/FP/FN은 각각 기준 및 예측의 초과 상태 조합의 유효 행수. 분모 0이면 NA. 사건 시각 오차 $\ell_j=t_{pred,j}-t_{ref,j}$ [s], 양수는 늦음. 사건 누락률 $E_{miss}=(J-M)/J$에서 $J$는 참조 신규 교차수, $M$은 대응된 교차수. $J=0$이면 NA. 지연값은 대응된 사건에 대해서만 존재한다. 경보가 초기부터 계속 켜진 후보는 실제 신규 교차를 탐지한 것으로 세지 않는다. 이 정의는 C104 반증 목적의 분석 규칙이지 ISO의 판정 기준은 아니다.

### 7.3 실행 결과

훈련에서 얻은 고정 오프셋(T −0.371149 K, RH +1.652702 pp), 임계값(T 21.02°C, RH 46.301%RH)은 보류 회차에서 변경하지 않았다.

| 변수 | 모델 | Bias | MAE | RMSE | TP | TN | FN | FP | 행수 오분류 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T [K] | B0 | +0.311617 | 0.311617 | 0.316077 | 588 | 0 | 0 | 476 | 476/1064 = 44.74% |
| T [K] | B1 | −0.059532 | 0.060734 | 0.079650 | 484 | 476 | 104 | 0 | 104/1064 = 9.77% |
| RH [pp] | B0 | −1.618630 | 1.618630 | 1.640461 | 0 | 579 | 485 | 0 | 485/1064 = 45.58% |
| RH [pp] | B1 | +0.034072 | 0.190545 | 0.268906 | 479 | 528 | 6 | 51 | 57/1064 = 5.36% |

| 변수·모델 | FNR (참조 초과 분모) | FPR (참조 비초과 분모) | 신규 참조 교차 / 후보 교차 / 60 s 대응 | 사건 누락 | 대응 지연 |
|---|---:|---:|---:|---:|---|
| T B0 | 0/588 | 476/476 | 7 / 0 / 0 | 7/7 | NA |
| T B1 | 104/588 | 0/476 | 7 / 4 / 0 | 7/7 | NA |
| RH B0 | 485/485 | 0/579 | 7 / 0 / 0 | 7/7 | NA |
| RH B1 | 6/485 | 51/579 | 7 / 3 / 0 | 7/7 | NA |

출처(원자료와 계산): https://github.com/IoTsec/Room-Climate-Datasets/blob/master/datasets-location_A/room_climate-location_A-measurement03.csv ; https://github.com/IoTsec/Room-Climate-Datasets/blob/master/datasets-location_A/room_climate-location_A-measurement04.csv .

관찰: T에서 고정 보정으로 MAE가 약 80.5% 감소했지만, B0에서 없었던 참조 초과 행 누락이 104개 생겼다. B0은 초기부터 모든 행을 초과라고 판정하여 FNR이 0이었을 뿐이다. RH에서 MAE가 약 88.2% 감소했고 참조 초과 행 대부분을 포착했지만, 신규 상향 교차 7개는 ±60 s 조건에서 모두 대응에 실패했다. 즉 점별 분류가 개선되어도 사건 시작을 제때 검출했다는 결론은 성립하지 않는다.

교차 시각은 보류 파일 첫 행 시각 기준 초로 아래와 같다(이번 계산).

| 변수 | 참조 교차시각 [s] | B1 후보 교차시각 [s] |
|---|---|---|
| T | 1405.326, 1417.777, 3745.826, 3753.431, 3774.100, 3785.310, 3809.230 | 1629.918, 1649.867, 1670.537, 3661.193 |
| RH | 1685.122, 1897.399, 2289.702, 2329.560, 2352.979, 2429.402, 2470.540 | 2121.780, 2141.729, 2161.182 |

두 변수의 모든 사건 지연을 0이나 60 s로 채워 평균내지 않는다. 대응된 사건이 없으므로 실제 지연 추정은 NA이다. 여러 교차가 가까운 시각에 있는 것은 임계 주변 흔들림의 영향일 수 있다. 히스테리시스와 지속시간 기준을 사전 합의하고 다른 데이터에서 추가 민감도 분석해야 한다. 이 분석에서는 그 후처리를 추가 실행하지 않았다. 센서 반응 차이인지 실제 공간 차이인지도 독립 참조계 없이 구분할 수 없다. 이 사례는 한 장소의 두 회차이며 모든 보정 모델 또는 모든 클린룸의 실패율을 뜻하지 않는다.

### 7.4 재현 코드

아래 Python 표준 라이브러리 코드는 직접 실행한 JS 계산을 동등한 절차로 표현한 것이다. 이번 실행은 GitHub 플러그인으로 원본 UTF-8 CSV를 읽고 JS로 계산했으며, 아래 Python 코드 자체를 별도로 실행한 것은 아니다. 원본 파일의 UTF-8 바이트와 Git blob SHA를 확인한다. 공개 저장소의 이용 조건을 확인한 뒤 해당 파일을 로컬로 확보하고 실행한다. 다른 분기/버전이면 중단한다.

~~~python
import csv
import hashlib
import io
import math
from pathlib import Path

prefix = "room_climate-location_A-measurement"
hashes = {
    "03": "65a24eedf569c44dce33a660ac661ddd81492e76",
    "04": "2c09aa45529ddf9539a61af841e24ee2d96a2b5e",
}

def load(case):
    data = Path(prefix + case + ".csv").read_bytes()
    header = ("blob %d" % len(data)).encode() + bytes([0])
    assert hashlib.sha1(header + data).hexdigest() == hashes[case]
    rows = [
        list(map(float, row))
        for row in csv.reader(io.StringIO(data.decode("utf-8")))
        if row
    ]
    last = {}
    pairs = []
    for r in rows:
        assert len(r) == 12 and all(map(math.isfinite, r))
        last[int(r[3])] = r
        if int(r[3]) != 1 or 2 not in last:
            continue
        x = last[2]
        age = (r[1] - x[1])/1000
        if 0 <= age <= 8:
            pairs.append(((r[1] - rows[0][1])/1000,
                          r[4:6], x[4:6], age))
    return pairs

def mean(x):
    return sum(x)/len(x)

a, b = load("03"), load("04")
print("N", len(a), len(b))

def starts(t, state):
    return [t[k] for k in range(1, len(t))
            if state[k] and not state[k-1]]

def evaluate(j, correction):
    # tuple: time, reference T/RH, predictor T/RH, age
    h = sorted(r[1][j] for r in a)[math.floor(.75*(len(a)-1))]
    c = mean([r[1][j]-r[2][j] for r in a]) if correction else 0.
    t = [r[0] for r in b]
    z = [r[1][j] for r in b]
    y = [r[2][j]+c for r in b]
    e = [p-q for p,q in zip(y,z)]
    aa, bb = [v>h for v in z], [v>h for v in y]
    tp = sum(x and y for x,y in zip(aa,bb))
    tn = sum(not x and not y for x,y in zip(aa,bb))
    fn = sum(x and not y for x,y in zip(aa,bb))
    fp = sum(not x and y for x,y in zip(aa,bb))
    sy, sx = starts(t,aa), starts(t,bb)
    used, lag = set(), []
    for ref in sy:
        choices = [(abs(p-ref),i) for i,p in enumerate(sx)
                   if i not in used and abs(p-ref)<=60]
        if choices:
            _, i = min(choices)
            used.add(i)
            lag.append(sx[i]-ref)
    print(dict(variable=j, corrected=correction,
               offset=c, threshold=h, n=len(b), bias=mean(e),
               mae=mean(list(map(abs,e))),
               rmse=math.sqrt(mean([v*v for v in e])),
               tp=tp,tn=tn,fn=fn,fp=fp,
               ref_starts=sy,pred_starts=sx,
               matched=len(lag),missed=len(sy)-len(lag),
               lag=lag if lag else None))

for j in (0,1):
    for correction in (False, True):
        evaluate(j,correction)
~~~

추가 검증 권고: 같은 장소의 나머지 회차, 완전히 다른 장소 B/C, 계절·부하·문창문 상태, 다른 센서 입력을 모두 별도 보류한다. 단순 시간점 부트스트랩을 독립 사건 신뢰구간으로 해석하지 않는다. 이번 시험은 2회차뿐이고 시계열 내부 의존성이 있으므로 1064행을 1064개 독립 실험으로 주장하지 않는다. 실제 반도체 현장의 동일 비교 수치 및 독립 재현 성공률: not found.

## 8. 시설 공유 유틸리티와 원인 추정의 반증 계약

[제안] 국소 온습도와 시설 에너지의 검증을 합쳐 하나의 적합도 점수로 만들지 않는다. 시설 전력과 장비별 공정 열요구는 별개의 경계이다. 위 §4.2에서 온도 시계열이 동일해도 열용량/전달률/열원 스케일이 식별되지 않음을 보였다. 국소 센서값의 개선만으로 시설 전력 절감 또는 개별 장비의 정확한 에너지 배부를 선언하는 것은 부당하다.

다음 수지 정의는 기존 C104의 시설 경계식을 반증 목적으로 사용한다.

$$Q_{del}=\dot m_{da}(h_{in}-h_{out}),\qquad
E_{facility}=\sum_k P_k\Delta t_k/(3.6\times10^6).$$

$Q_{del}$ [W]는 공기에서 제거된 열이 양수인 공급 서비스, $\dot m_{da}$ [kg_dry_air/s], $h$ [J/kg_dry_air], $P$ [W], $\Delta t$ [s], $E$ [kWh]. 공조에 전달된 열은 전기에너지와 구별한다. 공유 공조 전력의 장비별 배분은 배분 가중치 $\alpha_i\ge0$, $\sum_i\alpha_i=1$에 대해 $E_i=\alpha_iE_{facility}$라는 회계적 정의를 사용할 수 있지만, 이것만으로 $\alpha_i$의 물리적 정당성이 입증되지는 않는다. 근거: ASHRAE 습공기식 https://handbook.ashrae.org/Handbooks/F25/SI/f25_ch01/f25_ch01_si.aspx ; 시설 실측 변수와 전력의 인접 공개 자료 Yoon 등 https://doi.org/10.1038/s41597-022-01858-6 .

센서 T/RH의 시정수 불일치는 엔탈피 계산에도 들어간다. Chen & Teng의 비동기 실험을 고려하면 서비스 열량 추정에 쓰는 T/RH 센서의 동적 적격성을 별도 검증할 이유가 있다. https://doi.org/10.1016/j.buildenv.2020.107555 .

우리 사례의 측정 계약: 장비 공기열 W, 냉각수열 W, 배기 경계, 수분발생 kg/s, 공급서비스 열 W, 전력 W/kWh를 각각 연결한다. 공정 및 냉각 서비스가 하나의 계측으로 이미 반영되어 있으면 중복 계상하지 않는다. 열부하가 바뀌었는데 시설 제어기가 보상해 실내 온도가 일정해지는 경우, 실내 온도만으로 추가 에너지 요구를 추정할 수 없다는 반례도 포함한다. 실제 배부계수, 인과효과 및 완전한 현장 시계열: not found.

## 9. TAKT/AMS의 승인·기각 규칙

[제안] 기존 일반 조사에서 제시한 모델의 후보를 유지하되, 검증 결과와 이용 권한을 분리한다.

1. 공위치 시험에서 방사·케이싱·응답·교정 오차를 분리한다. 참조계가 공기온도인지 흑구·표면온도인지 확인한다.
2. 동일 x,y의 서로 다른 z와 장비 흡입/작업/배출점에서 독립 동시 센서를 비교한다. 단순 수평 격자와 장비 위험점의 결과를 모두 남긴다.
3. 정상가동과 비가동뿐 아니라 실제 부하 전환, 공급 변경, 습식 작업 및 장비별 열원 방향이 달라지는 보류 조건을 지정한다. 보류 조건에서 후보 계수 재튜닝을 금지한다.
4. 기준판 B0(룸 원값), 공위치 교정 후 원값, 정적 보정 B1, 공간/동적 후보를 분리한다. 어떤 모델이든 **실제 공정 결정 시점에서 이용 가능한 정보**만 공급한다.
5. 각 모델에 대해 T/RH의 국소 편향, 오차 분위수, 임계 상태 오류, 사건 누락, 시작/해제 지연 및 불확도를 따로 보고한다. 사건이 없으면 분모를 명시하고 NA 처리한다.
6. 평균오차가 개선되더라도 누락·지연 계약을 하나라도 위반하면 해당 결정 용도의 채택을 기각한다. 기준판이 계약을 만족하고 복잡 모델 이득이 불명확하다면 기준판을 유지한다.
7. 현장 데이터가 없는 합성 시험, 비클린룸 공개자료 시험, 공위치 계측, 실제 장비 동시 참조 검증을 별도 상태로 기록한다. 외삽 시 unknown 또는 OOD로 반환한다.
8. AMS의 대표 센서 선택 및 원인 추론에서 방사 오차, 느린 응답, 실제 공간 구배를 서로 다른 가설로 두고 독립 기준계와 서비스 계측 없이는 자동으로 공조 레버를 확정하지 않는다.

정식 채택 기준으로 $B_{max}$ [K 또는 pp], $E_{max}$ [K 또는 pp], $\ell_{max}$ [s], $FNR_{max},FPR_{max},E_{miss,max}$ [-]를 사용하되 숫자는 공정 소유자가 사전 봉인한다. 장비 공정별 수치: not found. 측정 불확도는 NIST TN 1297 https://www.nist.gov/pml/nist-technical-note-1297 을 참고하되 공간 오차를 교정불확도와 같은 것으로 취급하지 않는다. 검증은 상대 기준판과 절대 공정 계약을 동시에 충족해야 한다.

구체적 반증 조건:

| 주장 | 기각 조건 | 재설계 방향 |
|---|---|---|
| 룸 센서가 모든 공정 위치 대표 | 특정 보류 위치/상태에서 절대 편향·경보 계약 위반 | 해당 위치의 국소 모델 또는 직접 계측 |
| 고정 보정이 항상 유효 | 보류 시 부호 반전, 기준판보다 큰 오차 또는 사건 오류 | 상태 조건부 보정, 검증되지 않으면 원값 |
| 응답이 빠른 센서로 충분 | 실장 상태/동시 T,RH 과도 시험에서 누락·가짜 수분 이상 | 센서별 동특성, 빠른 독립 기준계 |
| CFD로 배치 적격성 대체 | 독립 T/RH 검증 부족 또는 임계 시각 오류 | 실측 맵으로 검증, CFD 보조 역할 |
| 국소 추정 개선이 시설 에너지 절감 | 독립 시설 서비스 및 전력의 실제 측정이 없음 | 서비스·에너지 계량 별도 |
| 보류 합격을 모든 환경에 이전 | 새로운 장비/높이/부하/공급 조건에서 허용범위 벗어남 | 조건 범위를 재등록, OOD 처리 |

정식 재현 실패 논문 또는 공정별 모델의 장기 독립 다기관 검증: not found. 반대로 모든 클린룸에서 공간 보정이 불필요하다는 증거도 not found. 이 보고서가 제시한 직접 반증은 측정량 혼동, 응답시간 차이, 그리고 공개 실내 원시 데이터에서의 지표 간 순위 불일치이다. 그것을 실제 공정의 인과적 불량률 또는 에너지 절감 효과로 일반화하지 않는다.

## 10. 이번 보고서의 한계와 남은 의사결정

- 기존 일반 조사 읽기 완료. 그 조사와 겹치는 표준/물리식/기존 전자산업 사례는 반증을 설명하는 데 필요한 곳에만 사용했다.
- 일부 논문의 전문은 직접 접근 제한이 있었다. 해당 결과는 확인된 초록/발췌 수준으로 사용했다. 2025 CFD 리뷰 저자명 및 ORNL 데이터 파일 자체의 별도 이용 조건 확인: not found.
- 공개 비클린룸 실제 데이터 2회차의 분석은 성공했지만 공정 위치의 참조 센서가 아니다. 노드 2→1, 파일 03→04, 최신값 8 s, 훈련 75% 분위수, 60 s 매칭은 프로젝트 공식 계약이 아니라 이번 탐색적 시험에서 선택한 값이다. 실제 수신시각·설치 높이·열원 파워는 확인하지 못했다. 별도의 히스테리시스 민감도 분석과 교차 장소 시험은 미수행이다.
- 보류 사례에서 B1이 B0보다 작은 MAE/RMSE를 보였으나 신규 교차 대응은 실패했다. 실제 공간 보정의 통계적 우월성·열수송 모델 실패를 주장하지 않는다. 보류 회차가 하나이므로 신뢰구간이나 일반화 실패율을 추정하지 않았다.
- 공정별 독립 참조 동시 측정 및 시설 전력 통합 공개 자료: not found. 따라서 C104의 상태는 실측 검증 완료가 아니라 **반증 시험 구축 및 인접 자료에서의 경보 실패 확인, 현장 검증 미완료**이다.

## 11. 최종 대응표 — 반대 증거 관점이 우리 사례에서 바꾸는 것

| 권고 ID | 우리 사례에서 바꾸는 것 | 출처 URL |
|---|---|---|
| C104-C01 | 공간 차이와 센서 방사·외피 오차를 독립 객체/시험으로 분리 | https://doi.org/10.1016/j.expthermflusci.2020.110082 ; https://doi.org/10.1016/j.enbuild.2020.110630 |
| C104-C02 | 공정 작업 높이 및 국소 위험점을 검증, 단순 센서 수·공간 평균으로 대체 금지 | https://doi.org/10.1016/j.autcon.2016.05.012 ; https://doi.org/10.1016/j.enbuild.2020.110630 ; https://ispe.org/pharmaceutical-engineering/white-papers/controlled-temperature-chamber-mapping |
| C104-C03 | T/RH의 설치 상태별 응답, 비동기 습도비 오류, 센서와 장치 동특성을 분리 | https://doi.org/10.1016/j.buildenv.2020.107555 ; https://doi.org/10.1109/TIM.2007.894881 ; https://doi.org/10.1109/TIM.2007.894882 ; https://doi.org/10.1371/journal.pone.0095874 |
| C104-C04 | CFD 검증은 해당 물리량에 한정, 정적 적격성/공정 동적 대표성 분리 | https://www.iso.org/standard/14644-3 ; https://doi.org/10.1111/j.1600-0668.2003.00170.x ; https://doi.org/10.1155/ina/4302921 ; https://doi.org/10.1007/s44408-026-00101-w |
| C104-C05 | MAE 개선만으로 레버 추천 승인 금지, 누락·오경보·사건 교차 지연 별도 계약 | 직접 재계산 원자료 https://github.com/IoTsec/Room-Climate-Datasets/blob/master/datasets-location_A/room_climate-location_A-measurement03.csv ; https://github.com/IoTsec/Room-Climate-Datasets/blob/master/datasets-location_A/room_climate-location_A-measurement04.csv |
| C104-C06 | 실제 센서 보정이 악화될 조건을 기준판과 동일 보류 세트에서 비교, 필요 없으면 단순 기준판 유지 | https://doi.org/10.1016/j.enbuild.2020.110630 ; https://doi.org/10.1016/j.autcon.2016.05.012 ; 수학적 반례 §4.4 |
| C104-C07 | 국소 환경 적합과 시설 서비스/전력의 측정 검증 분리, 열원·유량·에너지 별도 계량 | https://doi.org/10.1038/s41597-022-01858-6 ; https://doi.org/10.6084/m9.figshare.20520438.v3 ; https://doi.org/10.1016/j.buildenv.2020.107555 |
| C104-C08 | 현장 독립 자료 미확보 시 unknown; 공개 인접 자료는 검증 범위 표시 및 원문 버전 고정 | https://github.com/IoTsec/Room-Climate-Datasets ; https://doi.org/10.1007/978-3-319-66399-9_18 ; https://doi.org/10.1007/s44408-026-00101-w ; https://www.nist.gov/pml/nist-technical-note-1297 |
