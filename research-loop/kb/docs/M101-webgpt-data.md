---
id: M101-webgpt-data
question_id: M101
domain: manufacturing-processes
source: webgpt-data
title: 차체 패널 점용접의 너깃 크기와 접합 품질
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — AUTO_BODY_JOIN 행의 공정 모델·실측 연결 한계
---
# M101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M101 보완 연구 — 차체 저항 점용접 너깃 성장의 재사용 가능 증거

조사일: 2026-11-29. 일반 채팅에서 웹 검색, 공개 논문·저장소·공식 문서 열람. Deep Research 미사용.

## 0. 결론: 하나의 데이터셋으로 전 공정을 검증하지 않는다

기존 보고서 [M101/webgpt.md](https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M101/webgpt.md)를 GitHub 플러그인으로 먼저 확인했다. 이미 제안된 R1(환형 전기저항–엔탈피 열망과 접촉면 변화)은 유지하되, 이번 보고서는 새로운 물리 모델을 다시 설계하는 대신 그 모델을 독립적으로 시험할 수 있는 자산을 찾는다. 기존 D1~D4와 표준 소개는 반복하지 않는다. D5(Mendeley 495건)는 후속 논문으로 측정 정의가 확인된 부분만 정정·보완한다.

**판정: R1의 구현 검증은 착수 가능, 실제 강판의 성장·강도 검증은 조건부 가능, 전체 물리 계수와 기기 불확도가 포함된 독립 검증 패키지는 not found.** 특히 22MnB5 중단 용접 실험, Jia 등의 중망간강 단면·전단하중 실험, SAVE의 GM 알루미늄 실험/해석 데이터, Politecnico di Torino 생산라인 신호 데이터 및 ORNL 영상 자료를 서로 다른 시험으로 분리할 가치가 있다.

| 검증 대상 | 우선 자산 | 현재 판정 |
|---|---|---|
| 반경·두께 방향 성장 및 포화, 두 펄스 | Sherepenko 등 2020 Fig.6, Table 3 | 단면 그래프 비교 가능, 원시 반복 및 기기 불확도 부족 |
| 직경과 강도/배출의 관계 | Jia 등 2018 Figs.3–4, 단면 사진 | 조건별 그래프 비교 가능, 계수 전용 불가 |
| 보정·편향·반복 산포·실패한 해석 처리 | Bayarri 등 2007, SAVE 2015 | 공개 재현 자산 있음, 알루미늄이므로 강판 성장 검증 아님 |
| 실제 차체 공정 시계열 입출력/결측/분할 | Ciravegna 등 2024 GitHub | 정규화된 신호 및 이진 라벨; SI 에너지 계산 불가 |
| 비파괴 영상 기반 관측 모듈 | ORNL 2019 데이터/2021 논문 | 영상 라벨 비교용, 열·접촉계수 독립 검증 아님 |
| 저탄소강 소형 장치의 종단 대리 관측 | Domínguez 등 2025 Mendeley v3 및 Sensors | 파단 후 직경, 하중; 단면 및 고주파 발열 이력 아님 |
| 전기·열 수치 구현의 독립 비교 | Teren 등 2022, Elmer FEM | 수치 비교 가능, 실측 정확도와 별개 |

근거 URL: https://doi.org/10.3390/met10010010 ; https://doi.org/10.3390/met8010048 ; https://doi.org/10.1198/004017007000000092 ; https://doi.org/10.18637/jss.v064.i13 ; https://github.com/smartdatapolito/resistance_spot_welding_dataset ; https://doi.org/10.13139/OLCF/1559947 ; https://doi.org/10.1016/j.rcim.2021.102183 ; https://doi.org/10.17632/rwh8kjzdch.3 ; https://doi.org/10.3390/s25061744 ; https://doi.org/10.3390/ma15186348 ; https://github.com/ElmerCSC/elmerfem

### 0.1 조사 및 판정 원칙

- [확립] 보존 법칙·계측 정의와 단위.
- [실험] 특정 시편, 측정 조건, 관측 결과.
- [관행] 표준화된 시험 및 데이터 관리 방법.
- [설정] 해석의 입력, 추정·피팅 값, 수치 실험 조건.
- [제안] 우리 엔진에 대한 설계·판정 계약.
- [제한/논쟁] 표본 정의, 계측 누락, 모델의 반례, 서로 다른 원인 설명.
- not found: 이번 조사에서 확인되지 않음. 0, 정상, 또는 자료가 존재하지 않음이라는 뜻이 아니다.

공개 논문과 재배포 가능한 원시 데이터의 구분이 중요하다. 본 보고서의 표에는 문헌을 찾은 위치와 출처가 있고, 전체 원시 데이터의 실제 다운로드·해시·행 검사·실행은 수행하지 않았다. 파일 경로 및 크기는 공개 저장소에 표시된 범위만 보고한다. 공개 접근만으로 상업 이용을 허용한다고 보지 않는다. 본문에 인용한 데이터셋 자체의 라이선스와 논문·소프트웨어의 라이선스는 별도로 확인한다.

가정: 차체의 한 점에 대한 전류 제어형 RSW, 두 장의 금속 판재, 수냉 전극, 별도 물리 적분기. 서로 다른 강종, 도금, 전극 형상, 두께, AC/MFDC, 실험실/생산라인, 측정법을 하나의 모집단으로 취급하지 않는다. 알루미늄과 배터리 탭은 검증 인프라의 확장 후보로만 사용한다.

## 1. 재사용 자료 레지스트리

등급은 본 보고서의 용도별 분류이다. E=실물 실험, S=수치 참조, O=관측 또는 진단, V=검증 절차. 같은 자료가 여러 등급에 해당할 수 있다. 자료의 크기는 논문 수가 아니라 가능한 경우 독립 용접점 또는 조건 수를 기준으로 표시한다.

| ID | 자료·저자/연도/발행처 | 취득 경로 및 규모 | 권리 및 알려진 제한 |
|---|---|---|---|
| E1 | Sherepenko, Kazemi, Rosemann, Wilke, Halle, Jüttner (2020), Metals 10(1), 10 | https://doi.org/10.3390/met10010010 ; https://d-nb.info/1231991968/34 ; 13쪽, 100 ms 간격 중단 시험 및 Fig.6, 반복 수/원시 파일 크기 not found | 공개 논문, 원시 데이터 별도 라이선스 not found; 630 ms 단면에 FE 보정 |
| E2 | Jia, Liu, Guo, Peng, Zou, Tian, Zhou (2018), Metals 8(1), 48 | https://doi.org/10.3390/met8010048 ; https://www.mdpi.com/2075-4701/8/1/48 ; 13쪽, 전류·시간 조건별 직경·인장전단 그림 | 공개 논문, 원시 CSV·정확한 반복 수 및 데이터 라이선스 not found; 배출로 인한 강도 불안정 |
| V1 | Bayarri, Berger, Paulo, Sacks, Cafeo, Cavendish, Lin, Tu (2007), Technometrics 49(2), 138–154 | https://doi.org/10.1198/004017007000000092 ; https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf ; Table 3: 52 해석 중 35 유효, Table 4: 12 조건×10 실험=120 | 저작권 논문; 원 논문의 전재 허락 및 실험 데이터 별도 라이선스 not found; 알루미늄, 17 해석 실패 |
| V2 | Palomo, Paulo, García-Donato (2015), Journal of Statistical Software 64(13), SAVE | https://www.jstatsoft.org/article/view/v064i13 ; https://rdrr.io/cran/SAVE/f/ ; spotweldfield.rda, spotweldmodel.rda, SpotweldExample.r; 설치 파일 바이트 크기 not found | GPL-2로 문서화된 패키지, 포함 데이터에 대한 별도 조건 not found; CRAN 2022-03-04 점검 문제로 보관 처리 |
| O1 | Ciravegna, Galante, Giordano, Cerquitelli, Mellia (2024), Electronics 13(18), 3693 | https://github.com/smartdatapolito/resistance_spot_welding_dataset ; https://doi.org/10.3390/electronics13183693 ; 1976 용접, 3개 신호×1000 열(패딩 포함), 4 CSV | CSV CC BY-NC 4.0, 상업 이용 별도 허락; 정규화·패딩·불균형 |
| O2 | Wang, Zhou, Chen, Feng (2019), ORNL/OLCF; Zhou, Wang, Chen, Feng, Clarson, Baselhuhn (2021), Robotics and Computer-Integrated Manufacturing 72, 102183 | https://doi.org/10.13139/OLCF/1559947 ; https://doi.ccs.ornl.gov/dataset/b072f849-9fcf-588f-a405-6c883d9d70b7 ; Globus 링크, 90 영상·7 스택 | 데이터셋 권리·압축 크기·실제 파일 목록 not found; 영상 기반 파생 라벨 |
| E3/O3 | Domínguez, Rivas-Araiza, Jáuregui-Correa, González-Córdoba, Pedraza-Ortega, Takács (2025), Data in Brief 59, 111373; 후속 Sensors 25(6), 1744 | https://data.mendeley.com/datasets/rwh8kjzdch/3 ; https://data.mendeley.com/datasets/compare/rwh8kjzdch ; Data_RSW.csv 334 KB, Images_IR, Images_RGB, 495 ID, 1485 영상 이미지 | 저장소 CC BY 4.0, Data in Brief 논문 CC BY-NC; 파단 후 캘리퍼 직경, 두께·힘 단위 불일치 주의 |
| S1 | Teren, Penter, Peukert, Ihlenfeldt (2022), Materials 15(18), 6348 | https://doi.org/10.3390/ma15186348 ; https://www.mdpi.com/1996-1944/15/18/6348 ; 1007 노드, 3 시간 조건×12 수치 변형 및 별도 파라미터 표 | 공개 논문; 실행 코드·원본 입력 deck의 공개 저장소 및 라이선스 not found; 알루미늄 수치 검증 |
| S2 | CSC Elmer FEM | https://github.com/ElmerCSC/elmerfem ; https://docs.csc.fi/apps/elmer/ ; 공식 소스, 설치본, tests; 고정 릴리스 크기/RSW 전용 사례 수 not found | GPL-2-or-later, elmersolver.lib LGPL 등 모듈별 조건; 너깃 성장 전용 재현 사례 not found |
| O4 | Xiaoye Wang, Changsheng Zhang (2022), Zenodo, RSW gun fault prediction benchmark data set | https://zenodo.org/records/7007396 ; 데모 https://zenodo.org/records/7026038 ; 전체 설명 72 train+8 test, 1 Hz×604800, 20차원; 데모 980.1 kB | 라이선스 이번 확인 범위에서 not found; 결측 및 이상치 의도적 유지, 1 Hz 건 상태 신호는 점용접 파형 아님 |

## 2. (a) 계측 경계: 데이터셋 간 공통 이름을 공통 물리량으로 오인하지 않기

### 2.1 입력 계약

[제안] 용접점 ID는 부품/차체 ID, 용접점 위치, 스택 ID, 전극 이력, 날짜 또는 시험 배치와 함께 보관한다. 압착 전부터 유지 후 분리까지를 한 사건으로 저장하고, 입력 이력은 절대 물리 시계로 표현한다. 아래 입력은 표준과 실제 데이터의 결측을 비교해 선정했다.

| 변수 | 기호·단위 | 어떻게 확보/기록할 것인가 | 근거 |
|---|---|---|---|
| 판재 | t_i [mm 또는 m], N_s [장], t_stack=Σt_i | 각 단판 두께를 교정 마이크로미터로 재고 적층 순서, 소재·도금·표면처리와 겹침/간극 기록. 단판·합계·gauge 코드를 구분 | https://www.iso.org/standard/83934.html ; https://doi.org/10.3390/s25061744 ; https://doi.org/10.1198/004017007000000092 |
| 전류 | I(t) [A] | 2차 전류 센서, AC/MFDC 및 RMS/peak, 시각과 샘플링률·오차, 통전 중단 조건 | https://www.iso.org/standard/39997.html ; https://doi.org/10.3390/met10010010 |
| 전압 | U_res(t) [V] | 전압 탭 위치, 저항성/유도 성분, 시간 동기화 | https://doi.org/10.3390/ma15186348 ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100 |
| 힘 | F(t) [N] | 교정 하중센서, 압착 안정 및 유지까지, 공급 압력 p_air [Pa]와 분리 | https://www.iso.org/standard/44795.html ; https://doi.org/10.3390/s25061744 |
| 시간 | t_sq,t_on,t_off,t_hold [s] | 전류의 실제 on/off 이벤트 및 힘 이력. AC 주기는 1/f로 환산; MFDC 인버터 주파수는 그 자체가 weld duration이 아님 | https://doi.org/10.3390/met8010048 ; https://doi.org/10.3390/met10010010 |
| 전극 | d_e [mm], 팁 형상·마모 | 초기 팁과 드레싱 후 팁 기록, 실제 접촉 반경 별도 상태 | https://doi.org/10.3390/met8010048 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127 |
| 냉각 및 기타 | q_v [m³/s], T_in/out [K], 초기 T [K] | 물 유량과 온도, 경계조건, shunt·기존 점·간극·정렬 확인. 실제 미계측이면 not found | https://doi.org/10.3390/ma15186348 ; https://doi.org/10.3390/met10010010 |

[제안] 이 계약을 충족하지 못한 데이터를 삭제하지 말고 유효 용도를 좁혀 등록한다. O1은 파형 모양/결함용, E3는 제한된 종단 관측용이다. 유량 및 수온, 센서 교정, 계면별 압력/접촉 이력, 원시 전압과 전류의 동기화가 동시에 들어 있는 강판 공개 실험 패키지: not found.

### 2.2 전기에너지와 시계열 정의

[확립/정의] 전류 제어 조건에서 다음과 같이 계산한다. 식의 경계는 전압을 측정한 탭 사이에 한정한다.

$$
I_{\mathrm{rms}}=\sqrt{\frac{1}{t_b-t_a}\int_{t_a}^{t_b} I(t)^2dt},\qquad
E_{\mathrm{tap}}=\int_{t_a}^{t_b} U_{\mathrm{res}}(t)I(t)dt,\qquad
R_{\mathrm{dyn}}(t)=\frac{U_{\mathrm{res}}(t)}{I(t)}.
$$

I는 A, U_res는 V, 시간은 s, E_tap은 J, R_dyn은 Ω. 분모가 0에 근접한 구간은 결측으로 표시한다. RMS는 휴지 포함 여부와 실제 시간창을 기록한다. 원시 전압의 유도 성분이 있으면 처리 전후를 구분한다. https://www.iso.org/standard/39997.html ; https://doi.org/10.2355/isijinternational.ISIJINT-2022-100

이산형 예시:

$$
E_{\mathrm{tap}}\simeq\sum_{k=0}^{N-1}U_{\mathrm{res},k}I_k\Delta t_k,\qquad
R_{\mathrm{eq}}=\frac{\sum_k U_{\mathrm{res},k} I_k\Delta t_k}{\sum_k I_k^2\Delta t_k}.
$$

N은 실제 시간 구간 수이지 zero-padding 열 수가 아니다. 전력 P=UI [W] 및 에너지 [J], 변환하여 kWh를 기록할 때 1 kWh=3.6×10^6 J. 설비 1차 전력, 냉각기/가압 시스템 에너지는 별도 측정하는 설계로 한다. 위 식은 전력 적분 및 저항의 정의에서 유도했다.

O1의 정규화 신호 x'에 대해 x'= (x−a)/(b−a)라는 단순 변환을 가정하더라도, a,b와 시각 간격을 모르면 물리량 x 및 적분값을 복원할 수 없다. 실제 저장소의 정규화 범위 [0,1]는 확인되었으나 변환 상수와 적용 단위는 not found. 따라서 normalized U×normalized I를 J 또는 Ω으로 표기하지 않는다. 출처 https://github.com/smartdatapolito/resistance_spot_welding_dataset

### 2.3 출력 명세

| 관측 ID | 정의 및 단위 | 검증용 자료 |
|---|---|---|
| d_FZ | 중심 단면의 용융 후 응고된 영역 폭, mm | E1 Fig.6, E2 Fig.3; https://www.iso.org/standard/81124.html |
| h_FZ | 중심 단면에서 융합 영역의 두께 방향 높이, mm; 판별 정의 기록 | E1 Fig.6; https://doi.org/10.3390/met10010010 |
| d_button | 파단 후 버튼·융합 흔적 측정치, mm | E3 후속 논문 정의; https://doi.org/10.3390/s25061744 |
| F_TS,max | ISO 14273형 겹침 인장전단 최대 하중, N 또는 kN | E2; https://doi.org/10.3390/met8010048 ; https://www.iso.org/standard/61273.html |
| F_pull,max | 명시된 pull test의 최대값, N; 시험 배치가 확인되기 전 TS와 동의어로 취급하지 않음 | E3; https://doi.org/10.3390/s25061744 |
| E_peak | 하중–변위 곡선을 최대 하중 시점까지 적분한 J | E2; https://doi.org/10.3390/met8010048 |
| defect | 배출, 계면 파괴, 부분 계면 파괴, 인발 등 구체 모드; 이진 라벨은 별도 | E2 및 O1; https://doi.org/10.3390/met8010048 ; https://doi.org/10.3390/electronics13183693 |

[제안] 각 측정치를 정의·방법·시간·단위·불확도와 함께 구조화한다. E3의 직경을 d_FZ로 병합하는 것을 금지한다. 중앙 단면과 비파괴 영상의 대응 오차를 별도로 모델링할 수 있을 때만 비교한다.

## 3. (b), (c) 재현 가능한 물리식 및 계수 범위

### 3.1 R1에 대해 시험할 보존 법칙

기존 R1 전체 모델을 재기술하지 않는다. 다음은 E1 및 S1로 확인할 최소 물리 계약이다.

$$
\nabla\cdot(\sigma_e\nabla\phi)=0,\quad
\mathbf J=-\sigma_e\nabla\phi,\quad
q'''=\sigma_e|\nabla\phi|^2,
$$

$$
\partial_t H_v=\nabla\cdot(k\nabla T)+q''',\quad
H_v=\rho_m\left[\int_{T_0}^{T}c_p(\theta)d\theta+L_f f_l(T)\right].
$$

σ_e 전기전도도 S/m, φ 전위 V, J 전류밀도 A/m², q''' W/m³, H_v 체적 엔탈피 J/m³, k W/(m·K), T K, t s, ρ_m kg/m³, c_p J/(kg·K), L_f J/kg, f_l 액상분율(0~1). 전도/줄 발열은 확립된 식이고, 유동 생략과 축대칭·밀도 일정은 모델 가정이다. https://doi.org/10.3390/ma15186348 ; https://doi.org/10.3390/ma12071108

계면에 대한 [제안] 구현 계약:

$$
A_{\mathrm{app}}=\pi a_c^2,\quad p=F/A_{\mathrm{app}},\quad
R_c=\frac{r''_c(p,T,s)}{A_{\mathrm{app}}},\quad P_c=I_c^2R_c,
$$

a_c는 겉보기 접촉 반경 m, A_app m², p Pa, r''_c 면적비저항 Ω·m², R_c Ω, I_c 해당 전기 경로 전류 A, P_c W, s는 표면 상태. 단일 직렬 경로가 아니라면 I_c를 전체 용접 전류로 치환하지 않는다. 압력·온도·표면에 대한 r''_c 측정의 근거 https://doi.org/10.1179/136217101101538631 ; https://doi.org/10.1016/j.jmatprotec.2007.04.127

접촉면 성장과 용융 성장의 관측 대상을 분리한다. 아래 상태식은 기존 R1의 후보를 시험용으로 간략히 표시한 것으로 출판 계수식이 아니다.

$$
a_{c,k+1}=a_{c,k}+[1-\exp(-\Delta t/\tau_c)](a_{c,eq}-a_{c,k}),
$$

τ_c [s]는 경험 시간상수, a_c,eq [m]는 독립 접촉 측정으로 결정할 함수, Δt [s]. a_c와 너깃 반경 r_FZ는 독립 상태다. 접촉면이 커지면 동일 면적비저항에서 R_c가 감소하지만 온도/표면에 따른 r''_c 변화와 동시에 발생한다. F 증가가 항상 최종 직경 증가를 보장한다고 해석하지 않는다.

너깃 성장 비교량은 다음과 같이 정의한다.

$$
d_{\mathrm{FZ}}(t)=2\max\{r:(r,z_f)\in\mathcal F_t\},\qquad
g_d(t_i,t_j)=\frac{d_{\mathrm{FZ}}(t_j)-d_{\mathrm{FZ}}(t_i)}{t_j-t_i}.
$$

z_f는 판재 간 계면의 축 좌표 [m], F_t는 해당 시각까지 용융 경계를 지나 응고한 영역 또는 중단 후 단면 관측에 대응시키는 영역(어느 정의인지 명시). d_FZ [m, 표 출력 mm], g_d [m/s 또는 mm/s]. 단면이 비원형이면 이 축대칭 정의를 그대로 쓰지 않는다. 액상 반경, 최대 용융 이력, 최종 응고 경계 및 배출 후 건전 영역을 분리한다. E1의 높이 감소는 고정 기하와 영구적인 OR 마스크만으로 최종 높이를 대변하기 어렵다는 반증 시험 후보이다. https://doi.org/10.3390/met10010010

### 3.2 공개 수치계수의 의미와 범위

| 자산 | 확인한 수치 및 조건 | 독립 실측인지 | 채택 여부 |
|---|---|---|---|
| S1 Teren 2022 §2.1, 2.3.3 | 구리 전극 최대 열확산율 1.01748×10^-4 m²/s; Δr=Δz=0.4 mm; 접촉층 0.01 mm, 논문 인용 범위 0.01–0.05 mm | 모델 설정/인용값. 표면 조도와 유효 전기 접촉층을 구분 | 수치 벤치마크 재현 시만 |
| S1 §3.1–3.2, Table 6 | 접촉 비저항 표기 300/400/500 µΩ·m, 반쪽 모델 전압 0.45/0.50/0.55 V, 30/40/50 ms 민감도(수렴 시험은 40/50/60 ms) | 해석 설정. Ω·m이지 계면 전체 Ω가 아님 | 별도 수치 테스트 전용 |
| V1 Bayarri Table 2–3 | 접촉저항 보정 배율 u: 1 mm 해석 1.0–7.0, 2 mm 0.8–8.0; 하중 3.8–5.5 kN의 해석 설계 | 물성 독립 측정 범위가 아니라 설계 및 보정 범위 | UQ 테스트 전용 |
| E1 Sherepenko Table 1–3 | 22MnB5 1.5 mm, Al–Si 150 g/m², 4.5 및 5.5 kA의 두 펄스, 3.5 kN; 열간성형 상태 인장강도 1457±18 MPa 및 경도 489±15 HV0.1 | 저자 보고 소재 측정 및 용접 설정; ±의 상세 불확도 의미/교정 not found | 해당 강종 및 코팅에 한정 |
| E3 Sensors Table 5 | 전류 관측 범위 639.81–5009.43 A, 시간 200–1500 ms, 공압 35–95 PSI, 두께 표기 0.61–1.057 mm | 실험 범위의 요약; 센서/집계·두께 분모 확인 필요 | 생산 강판 계수로 전용 금지 |

출처: https://www.mdpi.com/1996-1944/15/18/6348 ; https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf ; https://d-nb.info/1231991968/34 ; https://www.mdpi.com/1424-8220/25/6/1744

S1의 비저항을 단순 균일 인공층으로 해석할 경우에만 r''=ρ_e ℓ_c이며 ℓ_c=10 µm 가정에서 300–500 µΩ·m는 3–5×10^-9 Ω·m²에 해당한다(단위 계산). 이 값은 실제 강판의 측정 접촉저항 범위가 아니다. S1의 접촉층 모델에 한정하며 전기 경계 정의와 식을 다시 대조해야 한다. 출처 https://doi.org/10.3390/ma15186348

[제한] E1에 사용된 SORPAS 및 MICRESS/TCFe7의 자료는 해당 연구의 해석 입력이다. 논문은 630 ms 단면 직경으로 FE를 맞추었다. 그 직경의 일치는 독립 검증이 아니다. 논문의 온도구배 9000 K/cm는 FE에서 구한 phase-field 입력이며 실측 온도구배로 등록하지 않는다. https://doi.org/10.3390/met10010010

접촉면 성장 τ_c와 힘/경도 지수, 온도별 독립 측정 면적비저항, 계면 발열 분배율, 실험별 물측 열전달계수, 배출 후 잔존 용융 질량을 동시에 공개한 차체 강판 자료: not found. 수치 설정의 범위를 물리적 유효 범위로 승격하지 않는다. 기존 보고서의 Babu/Rogeon 물성 실험은 별도 독립 계수 확보 후보로 유지한다.

### 3.3 공정 범위 이탈을 검출하는 공개 반례

E1은 두 펄스·코팅강에서 직경 포화와 높이 변화를 보여준다. E2는 전류를 높여 직경이 커져도 배출로 하중 증가가 둔화하거나 불안정해지는 사례이다. V1은 해석 자체가 출력에 실패한 조건을 남겼다. E3는 기울어진 전극 및 배출 사례를 포함하지만 단면 직경으로 검증하지 못한다. 따라서 각 자산을 정상 성장, 포화, 배출, 계산 실패, 계측 결측의 시험으로 구별한다. 근거 https://doi.org/10.3390/met10010010 ; https://doi.org/10.3390/met8010048 ; https://doi.org/10.1198/004017007000000092 ; https://doi.org/10.3390/s25061744

## 4. (d) 공개 단면 및 인장전단 시험을 실제로 어떻게 재사용할 것인가

### E1. 22MnB5 중단 단면: 성장 경로의 가장 직접적인 신규 후보

Oleksii Sherepenko, Omid Kazemi, Paul Rosemann, Markus Wilke, Thorsten Halle, Sven Jüttner, 2020, Metals 10(1), 10 (2019-12-20 온라인). https://doi.org/10.3390/met10010010 ; 공개 기관 PDF https://d-nb.info/1231991968/34

| 기록 | 출처 위치 |
|---|---|
| 열간성형 22MnB5 단판 1.5 mm, Al–Si 코팅 150 g/m², 시험편 50×50 mm | §2.1, Tables 1–2 |
| 1000 Hz MFDC, CuCr1Zr 팁 F1–16–20–8–15–6, squeeze/hold 각각 1000 ms | §2.1 |
| 300 ms×4.5 kA, 냉각 30 ms, 300 ms×5.5 kA, 전극력 3.5 kN, 보고 최종 weld diameter 5.8 mm | Table 3, PDF 3쪽 |
| 100 ms 단계 중단 후 연마·5% nital 에칭, 단면 너깃 폭 및 높이 | §2.1, Fig.6(PDF 7쪽) |
| 전류·전압·힘·변위 계측 WeldQuas | §2.1 |
| 630 ms 단면 및 경도 | Figs.7–9; 2150개 경도 측정점은 2150개의 용접점이 아님 |
| 수치 온도 분포·구배 | §2.2, Fig.3 및 Table 4; 별도 FE 설정 |

표 전체 출처: https://d-nb.info/1231991968/34

[실험/해석 구분] Fig.6의 단면 관측과 §3.1의 기술에 따르면 두께 방향 성장과 직경 방향의 성장 속도가 다르고, 장시간 용접에서 직경 포화가 관찰되었다. 높이는 전극에 의한 냉각 및 압흔과 함께 감소할 수 있다. 논문의 시뮬레이션과 실험을 추출 시 서로 다른 시리즈로 저장해야 한다. 630 ms FE는 피팅 기준이므로 독립 비교에서 제외하거나 실측만 사용한다. https://doi.org/10.3390/met10010010

[제안] Fig.6에 대한 캘리브레이션된 그래프 추출로 중단 시간별 (t, d_FZ, h_FZ, series_type, u_digitize)를 만들고 Fig.9의 중앙 단면을 별도 이미지 근거로 보존한다. 이번 조사에서 그래프 좌표를 실제 디지털화하지 않았다. PDF 스크린샷을 요청했으나 cache miss로 반환되지 않아 추출 텍스트와 그림 설명을 사용했다. 그래프의 정확한 반복 시편 수, 수직/수평 에러바 정의, 현미경 교정 및 절단 편차, 전류·힘·전압 정확도, 냉각수 조건, 원시 파형·파일 용량, 인장전단 시험: not found.

이 자료가 검증할 수 있는 것은 조건부로 성장 경향과 두 방향의 기하 결과이다. 경도 및 탄소 농도 결과는 장시간 열 영향의 추가 시험이다. 동적 접촉면 자체와 강도를 이 자료만으로 확정할 수 없다. δ-페라이트 또는 탄소가 감소한 마르텐사이트에 따른 연화 기작의 구분도 저자들이 확정하지 못했다. https://doi.org/10.3390/met10010010

### E2. 중망간강: 같은 레시피의 단면 직경–인장전단 관계와 실패 모드

Qiang Jia, Lei Liu, Wei Guo, Yun Peng, Guisheng Zou, Zhiling Tian, Y. Norman Zhou, 2018, Metals 8(1), 48. https://doi.org/10.3390/met8010048

[실험] 소재 0.1C5Mn 중망간강 단판 1.96 mm, Cu-Cr 전극 면 8 mm 및 절두 원뿔 45°, 표면 아세톤 세척. 시험 주기 1 cycle=0.02 s. ISO 14273-2001에 따른 인장전단 시편, WDW-50 시험기, 크로스헤드 2 mm/min, 2% nital 및 광학현미경 Olympus DP72 등. 단면 및 하중은 별도 파괴 시험이므로 동일 시험편의 두 값인 것으로 간주하지 않는다. 출처 §2 및 Fig.2 https://www.mdpi.com/2075-4701/8/1/48

| 공개 위치 | 관측 및 역할 |
|---|---|
| Fig.2 | 용접 일정 및 시험편 치수, AC 주기 환산 |
| Fig.3(a) | 20 cycle(0.4 s), 4 kN, 전류 8–15 kA에서 직경 변화 |
| Fig.3(b) | 동일 조건군에서 최대 인장전단 하중 |
| Fig.3(c) | 최대 하중까지 흡수 에너지 |
| §3.1 및 이후 단면/파괴 그림 | 시간 변화, 조직 및 파괴 모드의 관계; 정확한 그래프 수치 디지털화 not found |

출처: https://doi.org/10.3390/met8010048

8–9 kA에서 불완전 융합이 보고되고, 15 kA에서 심한 배출이 보고된다. 10–15 kA의 너깃 직경 증가에도 전단하중은 12 kA를 초과하면 증가가 둔화되고 불안정해진다는 관측이 있다. 그 범위는 해당 소재·두께·전극·가압력·시간 조합의 실험 범위이지 DP600이나 다른 공장의 보편적 임계값이 아니다. https://www.mdpi.com/2075-4701/8/1/48

에너지 흡수 정의:

$$
E_{\mathrm{peak}}=\int_{0}^{x_{\mathrm{peak}}} F_{\mathrm{test}}(x)\,dx.
$$

F_test [N], x [m], x_peak [m]는 최대 하중 발생 변위, E_peak [J]. 파단까지 적분한 에너지와 구분한다. 출처 Fig.3(c), §3.1 https://doi.org/10.3390/met8010048

[제안] 두 후보 강도식을 교차 시험하는 것은 가능하다.

$$
F_{\mathrm{IF}}=\tau_{\mathrm{eff}}\pi d_{\mathrm{FZ}}^2/4,\qquad
F_{\mathrm{PO}}=\sigma_{\mathrm{eff}}\pi d_{\mathrm{FZ}}t_{\mathrm{eff}}.
$$

F [N], d 및 t_eff [mm], τ_eff, σ_eff [N/mm²=MPa]. 첫 번째는 원형 전단면, 두 번째는 원주 방향 인발 면적의 기하 이상화로서 이 보고서의 비교용 가정이다. 실제 겹침 전단의 굽힘·HAZ·응력집중·배출·파괴형태를 대체하지 않으며 Jia 논문의 피팅된 공식으로 주장하지 않는다. E2에서는 인발 파괴가 관측되지 않았으므로 그 모드를 보정할 수 없다. E2의 직경 증가에도 하중 불안정이 나타나므로 모든 용접점에 동일 τ_eff를 쓰는 기준 모델의 실패 시험으로 삼는다. 근거 https://doi.org/10.3390/met8010048

시험기 모델 및 속도와 현미경 모델은 확보했다. 로드셀 등급, 단면 크기 교정 정확도, 개별 반복값/정확한 반복 분모, 원시 힘–변위 파일, 동기화 전류/전압/힘 이력, 개별 시편 대응 ID: not found. 논문 공개 HTML의 검색 색인과 DOI를 확인했으나 직접 페이지 재열람에서 429가 발생하여 그래프 정밀 추출 및 전체 수치 표 확인은 하지 못했다. 기사 및 데이터의 재배포 라이선스 확인 전 자체 추출물의 상업 배포를 보류한다.

### E3. 기존 D5에서 새로 확인된 사실: 495건 데이터의 너깃 정의

Luis Domínguez 등 (2025), Data in Brief 59, 111373, https://doi.org/10.1016/j.dib.2025.111373 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11893339/
관련 후속 분석: Luis Alonso Domínguez-Molina 등 (2025), Sensors 25(6), 1744, https://doi.org/10.3390/s25061744 ; https://www.mdpi.com/1424-8220/25/6/1744

취득: https://data.mendeley.com/datasets/rwh8kjzdch/3 에서 v3 Download All 또는 개별 파일 선택. https://data.mendeley.com/datasets/compare/rwh8kjzdch 에 Data_RSW.csv(334 KB), Images_IR, Images_RGB가 보인다. v1/v2/v3의 DOI를 구분한다. 데이터 논문 명세에는 v2 DOI와 v3 URL이 혼재하므로 v3를 고정하고 로컬 해시를 추가한다. 데이터는 CC BY 4.0으로 표시되지만 Data in Brief 논문은 CC BY-NC이므로 문헌 이미지 전재를 동일 권리로 보지 않는다. 이미지 전체 바이트 및 개별 파일 실검사: not found.

신규 확인 사항은 다음과 같다.

| 항목 | 후속 논문의 증거 | 우리 데이터 계약 |
|---|---|---|
| 소재 | §2의 AISI 1010 저탄소강 | DP강 계수로 전용 금지 |
| 직경 측정 | §2.2에 pull test 이후 전자 버니어로 기록한 직경 | d_button/post-pull diameter로 등록, 단면 FZ와 분리 |
| 하중 | Fig.3의 Tinius/Tinus Olsen 시험기 셋업, 최대 pull force | F_pull,max; ISO 14273 동일 조건인지는 not found |
| 샘플링 | §2.2에서 전류/가압 신호 10 samples/s | 전기-열 적분에 필요한 세밀한 SI 파형으로 간주하지 않음 |
| 범위 | Tables 2,5: 200–1500 ms, 공압 35–95 PSI, 각도 0–15°, 전류 639.81–5009.43 A | 명시 범위의 종단 예측; 전류 값의 peak/RMS 및 필터 확인 필요 |
| 라벨 | Table 4: 양호 443, 불량 31, 배출 21 (총 495) | 불균형, 배출 별도; 항상 양호 기준 정확도 443/495=89.5% |
| 단위 불일치 | Table 3은 전극력, Table 5는 Electrode pressure (PSI), Table 23은 Force min/max (N) | 힘/압력에 별도 매핑, 실제 CSV 단위 검증 전 물리 입력 차단 |
| 두께 불일치 | Table 5 범위 0.61–1.057 mm, Table 23의 예시 두께 1.242–1.253 mm | 단판/합계/다른 집계인지 not found; 단위 및 분모 사전 확인 |
| 계측 비교 | Tables 8–9에서 기준 힘 및 전류와 계측값을 비교 | 장치 벤치 테스트이며 개별 용접의 종합 불확도와 동일하지 않음 |

표 출처: https://www.mdpi.com/1424-8220/25/6/1744

논문의 Table 22는 세 사례의 최대 하중과 post-pull 직경을 제시한다. 예를 들어 ID 480(불량)의 1410.3 N 및 1.90 mm, ID 474(양호)의 2902.6 N 및 3.59 mm, ID 385(배출)의 3131.7 N 및 3.47 mm이다. Table 23에는 각각의 nominal time, 각도, 전류 최대 및 힘 극값이 제공된다. 이 예들은 이미 공개되어 있어 독립 블라인드 검증에 이용하려면 목표값을 피팅 담당자로부터 격리해야 한다. https://doi.org/10.3390/s25061744

[제한] 10 Hz의 명목 간격은 0.1 s라는 계산이며, 전류의 펄스 및 순간 발열을 재구성할 수 있는 파형이 확인되지 않았다. 두께와 압력/힘 단위 문제는 자료 자체의 거짓이라는 판정이 아니라 문서 정의의 모호함이다. Data in Brief가 CSV 속성 수를 8개라고 기술하면서 Table 2에서 ID와 출력 포함 11개를 열거하는 점도 parser 검증 대상으로 삼는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC11893339/

[제안] 파일을 받은 다음 ID 유일성, 결측, 중복, RGB 앞뒤와 IR 대응, 힘 열의 스칼라/배열 구문, 시간 길이, 센서 교정 비교 및 raw/processed 여부를 확인한다. 이미지 두 장을 서로 다른 독립 용접점으로 카운트하지 않는다. 이미지 기반 분류나 post-pull 직경 대리 모델은 E3에서 수행하되 최종 FZ 단면 검증이나 접촉계수 보정으로 분류하지 않는다.

## 5. 실제 제조 데이터·관측 모델용 공개 자산

### O1. Politecnico di Torino 실제 차체 1976건

Gabriele Ciravegna, Franco Galante, Danilo Giordano, Tania Cerquitelli, Marco Mellia (2024), Electronics 13(18), 3693, https://doi.org/10.3390/electronics13183693

저장소: https://github.com/smartdatapolito/resistance_spot_welding_dataset ; README https://github.com/smartdatapolito/resistance_spot_welding_dataset/blob/main/README.md

취득은 저장소 clone 또는 ZIP 다운로드. current.csv, voltage.csv, force.csv, labels.csv. README에 명시된 1976건 중 결함 79건, 정상 1897건, 28 차체 및 158 용접점 종류, 날짜는 2023-06-13~2024-03-13이다. 신호는 [0,1] 정규화, 가변 길이를 1000 스텝으로 zero-padding하였다. CSV의 실제 바이트 및 해시, 정규화 상수, 초당 샘플 수 및 물리 스택, 각 라벨의 단면/전단 근거, 장비 계측 불확도: not found.

저장소 README 검색 색인에는 CSV의 CC BY-NC 4.0 및 별도 상업 이용 허락 필요가 명시된다. 브라우저에서 연 직접 README 캐시에는 그 이후 라이선스 절이 보이지 않았으므로 배포/사용 전에 최신 커밋에서 재확인하고 서면 허락을 확보한다. https://github.com/smartdatapolito/resistance_spot_welding_dataset/blob/main/README.md

[제안] 다음만 검증한다.

- 3개 동기 신호의 입력 파이프라인, padding 및 결측 처리, 데이터 드리프트, 실측 신호에 대한 고장 탐지/비정상 상태 플래그.
- 차체 ID 그룹, 점 위치 그룹, 시간 블록 단위의 별도 분할을 실시한다. 동일 차체의 여러 점을 양쪽에 섞으면 그룹 일반화 시험이 아님을 명시한다.
- 모든 예측을 정상으로 하는 기준 정확도는 1897/1976=96.0%(계산). 따라서 정확도만으로 좋은 결함 판정을 주장할 수 없다. 평가 지표는 결함 recall=TP/(TP+FN), precision=TP/(TP+FP), specificity=TN/(TN+FP), F1=2TP/(2TP+FP+FN). TP는 실제 결함 중 결함 예측 건수 등이며, 분모는 패딩이나 프레임이 아닌 독립 용접점 수로 계산한다.
- 불균형이 있는 O1에서는 단순 정확도 외 PR 곡선 및 결함 재현율을 제시한다. 실제 강판 너깃 크기/접촉 반경/저항 및 SI 전기에너지 예측에는 사용하지 않는다.

분모·자료 근거: https://doi.org/10.3390/electronics13183693 ; https://github.com/smartdatapolito/resistance_spot_welding_dataset

### O2. ORNL 비파괴 영상 데이터

Dali Wang, Jian Zhou, Jian Chen, Zhili Feng (2019), ORNL/OLCF 데이터, https://doi.org/10.13139/OLCF/1559947 ; 공식 기록 https://impact.ornl.gov/en/datasets/a-labelled-training-and-testing-dataset-for-autonomous-non-destru/ ; 취득 페이지 https://doi.ccs.ornl.gov/dataset/b072f849-9fcf-588f-a405-6c883d9d70b7 (Download Dataset on Globus)

연결 논문: Jian Zhou, Dali Wang, Jian Chen, Zhili Feng, Blair Clarson, Amberlee Baselhuhn (2021), Robotics and Computer-Integrated Manufacturing 72, 102183, https://doi.org/10.1016/j.rcim.2021.102183 ; https://impact.ornl.gov/en/publications/autonomous-nondestructive-evaluation-of-resistance-spot-welded-jo/

[실험/파생 라벨] 90 영상, 7 재료 스택. 라벨은 용접 후 측정치 및 영상 변환 비율을 사용하여 생성한 너깃 기준값이다. 논문은 영상 형상 예측 F1 0.84~0.92, 직경의 상대오차 관련 범위 3.16~14.3% 및 영상상 완전한 용접이 보이는 시점 T0의 오차 관련 수치 0.02 s 미만을 보고한다. 이들은 저자 영상 모델의 보고 성능이지 실제 기기 교정 불확도 또는 R1의 성장 정확도가 아니다. 출처 https://doi.org/10.1016/j.rcim.2021.102183

[제안] 영상 파일이 확보되면 source_video_id별 그룹을 만들고 프레임 단위 분할을 금지한다. 가능한 경우 stack ID 전체 홀드아웃으로 스택 전이 성능을 따로 표시한다. 픽셀→mm 환산 s_px [mm/px]가 유효할 때 원형 등가 직경은 d_eq=2s_px sqrt(A_px/π) [mm]이며 A_px는 분할 영역의 픽셀 수이다. 타원·비대칭이면 등가 직경과 최대 폭을 분리한다. 형상 IoU=|M_pred∩M_ref|/|M_pred∪M_ref|; 분모는 두 마스크의 합집합 픽셀수, 직경 오차는 mm. 영상 라벨이 실제 내부 단면과 동일한 정의인지 확인 전 d_eq를 d_FZ로 저장하지 않는다.

Globus 전송의 실제 성공, 원본 영상 크기, 파생 파일 목록, 공개 라이선스, stack별 실측 전류/힘/냉각과 센서 불확도, 동일 조건의 인장전단 값, 라벨 생성 코드 및 모델 weights 공개 경로: not found. 현재는 관측 어댑터 후보이며 물리 검증 근거로 승격하지 않는다.

### O4. 용접건 장기 상태 벤치마크

Xiaoye Wang, Changsheng Zhang (2022), Zenodo 데이터: https://zenodo.org/records/7007396 ; 데모 https://zenodo.org/records/7026038 ; 추가 데모 레코드 https://zenodo.org/records/7655193

설명상 train 72 시계열, test 8, 각 604800 시점(1 Hz이면 7일), 19개 특징+오류 코드, 결측/이상치 보존. 데모 전체 파일 980.1 kB, 전체판 바이트 합계 및 다운로드 완료 여부 not found. 데모의 설명에는 논문 심사 당시 제한 공개 및 sandbox 경로가 언급되므로 전체판의 완전성을 별도로 검증해야 한다. 오류 코드 0은 정상, E01–E04는 오류 라벨. 라이선스 확인 전 재배포하지 않는다.

이는 용접건 상태/설비 유지보수 데이터로 1 Hz와 1주 시계열의 결측·고장 이벤트 처리에 적합한 후보이다. 밀리초 단위 너깃 형성, 단면, 강도, 접촉 비저항의 검증 자료로는 사용하지 않는다. 특징 및 자료 근거 위 Zenodo 레코드. 우리 공통 엔진의 설비 고장 분석과 물리적 너깃 상태를 구별할 수 있는 좋은 음성 대조군이다.

### 5.1 대회 및 인접 자료

- 차체 점용접에서 절대 SI 입력 이력, 시간별 단면 너깃, 인장전단, 불확도를 함께 갖춘 공개 경쟁 리더보드 및 공식 train/test 패키지: not found. 일반 용접 비드 영상, 아크 용접 결함 데이터, 용접건 상태 대회를 대체 증거로 사용하지 않는다.
- 배터리 확장 후보: Galuh Renggani Wilis, Ubaidillah, Nurul Muhayat, Triyono (2026), Zenodo, Tensile Performance of Multi-Spot Resistance Spot Welded Nickel Battery Tabs, https://zenodo.org/records/21522765 ; ETASR_Article1_Dataset.xlsx 26.7 kB, 저장소 표시 MD5 3d976a6612cd87c7dd7d1d455ef902b0. 인장 시험·통계·모델 예측 자료로 설명된다. 라이선스 구체값 및 개별 행 검사 not found. 복수 점 니켈 탭이므로 강판 단일점 너깃 물리 검증에는 사용하지 않는다.
- 자동차 구조 해석의 공개 입력 예제: Abaqus Example Problems Guide, Continuum modeling of automotive spot welds, https://ceae-server.colorado.edu/v2016/books/exa/ch03s02aex102.html. BMW 제공 실험 하중–변위와 비교하는 구조 파괴 모델이지만 문서가 입력 파일의 재료값을 가상값이라고 명시한다. 상용 해석기이고 실제 너깃 생성 입력 deck이나 실측 물성/권리·용량은 not found. 용접 후 구조 커넥터 시험의 참고일 뿐이다.
- 합성 데이터 연구: Tian-Le Lv, Yu-Jun Xia, Siva Prasad Murugan, Fernando Okigami, Hassan Ghassemi-Armaki, Blair E. Carlson, Yongbing Li (2025), Journal of Manufacturing Processes, pp.709–724, https://doi.org/10.1016/j.jmapro.2025.03.024. 다물리 해석으로 신호 및 너깃 합성 데이터를 생성하는 연구의 공개 초록을 확인했다. 합성 원시 데이터, 재현 코드 및 라이선스 not found. 합성 데이터만으로 현실의 접촉/용융 계수를 검증하지 않는다.

## 6. 공개 재현 코드와 독립 수치 벤치마크

### V1/V2. GM 알루미늄 spotweld 데이터와 R SAVE

Maria J. Bayarri 등 (2007), A Framework for Validation of Computer Models, Technometrics 49(2), 138–154, https://doi.org/10.1198/004017007000000092 ; 공개 PDF https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf

Jesús Palomo, Rui Paulo, Gonzalo García-Donato (2015), SAVE: An R Package for the Statistical Analysis of Computer Models, Journal of Statistical Software 64(13), 1–23, https://doi.org/10.18637/jss.v064.i13 ; https://www.jstatsoft.org/article/view/v064i13

이 자산은 보정과 검증의 구분을 실행 가능한 형태로 시험할 수 있어 중요하다.

[실험/설정] Bayarri의 Table 3은 각 gauge별 26개 해석 설계를 제공한다. 총 52회 중 17회가 8 cycle의 의미 있는 결과를 주지 않아 제외되었다. 이전 시간대의 신뢰성 문제 때문에 초기 성장 기준도 포기했다. Table 4는 12 입력 조합 각각 10회 실험 직경을 제공한다. 알루미늄 5182-O/6111-T4 및 처리/미처리 표면의 연구 문맥이며 분석에서는 일부 변수는 고정된다. 실제 Table 4의 재료/표면 코드 매핑 및 각 실험의 계측 교정·전체 파형·전극 냉각수 조건은 이번 조사에서 not found. 현장 조건 범위는 1 mm에서 21–26 kA, 2 mm에서 24–29 kA, 힘 4.0–5.3 kN. 저자들은 이 연구 문맥에서 제어 입력의 불확도를 무시했으나 생산 검증에서는 그 가정을 재검토해야 한다. 출처 §§2–3, Tables 2–4, 위 PDF.

[제안] 해석 실패율 17/52=32.7%, 유효 출력 35/52=67.3%를 본 벤치마크의 분모에 남긴다(원문 수량으로 계산). 성공한 35회에서 작은 오차가 나더라도 전체 적용 영역의 정확도라는 결론은 금지한다. Table 4의 반복값은 실험 산포를 직접 구하는 데 사용할 수 있으나 장비 교정 불확도와 공정 변동을 자동 분리할 수는 없다.

취득 절차:
1. JSS 페이지의 R package (SAVE), R example code from the paper를 받는다. 알려진 링크 https://www.jstatsoft.org/index.php/jss/article/downloadSuppFile/v064i13/SAVE_1.0.tar.gz 및 https://www.jstatsoft.org/index.php/jss/article/downloadSuppFile/v064i13/v64i13.R
2. 패키지 소스 목록 https://rdrr.io/cran/SAVE/f/ 에서 data/spotweldfield.rda, data/spotweldmodel.rda, inst/extdata/SpotweldExample.r 경로 확인. 스크립트 https://rdrr.io/cran/SAVE/src/inst/extdata/SpotweldExample.r
3. 패키지 및 데이터 버전, 라이선스, 원본 바이트 해시를 고정한다. CRAN 공식 페이지 https://cran.r-project.org/web/packages/SAVE/index.html 는 2022-03-04 점검 문제가 해결되지 않아 보관되었다고 명시한다. 현재 R 환경 설치·실행 성공은 not found. 과거 R 환경 또는 별도 격리 실행을 권고한다. 원래 ANSYS 해석 소스 및 실행 환경 공개본도 not found.
4. 패키지 문서는 GPL-2를 표시한다: https://rdrr.io/cran/SAVE/man/SAVE-package.html . 별도 포함 데이터 이용 조건, 실제 설치본과 데이터의 바이트 크기는 not found. 공개 자료의 법적 이용권과 코드 재현성은 별도 심사한다.

[확립된 통계적 구분/제안] 실험 반복 데이터의 평균과 분산은

$$
\bar y_j=\frac{1}{n_j}\sum_{i=1}^{n_j} y_{ji},\qquad
s_j^2=\frac{1}{n_j-1}\sum_{i=1}^{n_j}(y_{ji}-\bar y_j)^2.
$$

j는 고정된 레시피 조건, n_j는 유효한 실물 용접점의 수, y_ji는 직경 mm, s_j²는 mm². 조건 평균의 표준오차는 독립 반복 가정에서 s_j/√n_j [mm]이며 개별 부품의 산포 s_j와 구별한다. 이 벤치마크는 n_j=10이다. Bayarri Table 4, https://doi.org/10.1198/004017007000000092

Bayarri 방식의 핵심 구분은

$$
y_{ji}=f(x_j,\theta)+b(x_j)+\epsilon_{ji}.
$$

x는 전류·하중·gauge 등 제어 입력, θ는 보정 변수(예: 접촉저항 배율 u), f는 코드 예측, b는 모형 편향, ε는 실험 산포/오차(여기서 모두 직경 mm). b를 자유롭게 맞추면 θ의 식별성이 약해진다. 따라서 순수 물리 예측 f와 편향 보정 f+b는 서로 다른 모델 버전으로 보고하고, 동일한 공개 실험에 맞춘 오차는 독립 검증이 아닌 보정 성능으로 등록한다. 근거 https://doi.org/10.1198/004017007000000092 ; https://doi.org/10.18637/jss.v064.i13

[제안] V1의 고정 레시피 그룹 12개에 leave-one-condition-out을 적용한다. 실험 10개 반복은 통째로 제외하고 모델 선택, θ 추정, 잔차 학습을 나머지 조건에서만 한다. gauge 전체 제외는 별도 외삽 시험으로 취급한다. 공개 해석값을 에뮬레이트하는 경우 원본 해석 학습·시험 분할도 명시한다. 실패한 17개에서 모델이 비정상적인 유효 직경을 반환하지 않는지 separately 검사한다. 결과 파일 및 코드 실행: not found/미수행.

이 시험은 공통 엔진의 데이터 분할, 보정, 편향 평가, 불확도 표시, 실패 집계의 회귀 검증에 유용하다. 알루미늄의 보정 배율과 직경 결과를 강판에 적용하거나 8 cycle 결과로 초기 성장 이력까지 검증했다고 주장해서는 안 된다.

### S1. FDM 논문에 기반한 전기·열 수치 참조

Tomas Teren, Lars Penter, Christoph Peukert, Steffen Ihlenfeldt (2022), Materials 15(18), 6348. https://doi.org/10.3390/ma15186348 ; https://www.mdpi.com/1996-1944/15/18/6348

[설정] 축대칭 및 계면 대칭의 반쪽 모델, 1007 노드, 구조화된 세 구역, Δr=Δz=0.4 mm, 초기 및 지정 경계 20 °C, 알루미늄 용융 온도 660 °C. Peaceman–Rachford와 Thomas 알고리즘을 이용한다. §2에 경계·이산화·잠열 처리가 공개된다. 소스 파일이나 완전 실행 가능한 저장소는 not found. 표와 방정식에 따른 신규 구현을 저자 코드 재현 완료로 표현하지 않는다.

Table 3–5의 40/50/60 ms에서 시간 간격과 평균 온도 수렴을 비교한다. Table 6 및 Fig.1의 기준 입력은 0.5 V, 400 µΩ·m, 40 ms이며 보고 평균 온도 310 °C, 최고 824 °C이다. 기준 전압은 반쪽 도메인의 전압이다. 해당 조건은 전류 제어 R1의 현장 강판과 다르다. 전압 제어용 어댑터를 별도로 두거나 경계 전류를 엄밀히 일치시킬 수 있을 때만 비교한다. 온도 오차는 K 차이 또는 °C 차이, 직경 오차는 mm, 에너지 오차는 J로 기록한다.

논문 §4.1에서 40 ms라고 기술한 variant 4 시간 간격은 40 ms/1000=40 µs가 되어야 하며 인접 설명에도 40 µs가 등장한다. 이 단위 혼선을 원본 표·정의와 대조하여 정정 기록을 남긴다. 논문 수렴의 기준은 고정 공간격자 내 미세 시간 간격 결과이므로 연속체 해 또는 실측 정확도가 아니다. 기계 접촉면 변화와 실험 측정 불확도는 이 사례에서 제공되지 않는다. https://doi.org/10.3390/ma15186348

### S2. Elmer FEM — 오픈소스 참조 해석기

공식 코드: https://github.com/ElmerCSC/elmerfem ; 설치 및 라이선스 https://docs.csc.fi/apps/elmer/ ; https://github.com/ElmerCSC/elmerfem/blob/devel/LICENSE.md

[확립/도구 설명] 전기/전자기, 열전달, 구조 등을 지원하는 다물리 FEM. 공식 테스트에서 전류밀도 및 Joule heating 계산을 확인했다. 예: https://github.com/ElmerCSC/elmerfem/blob/devel/fem/tests/mgdyn_harmonic_wire/case.sif (조화 전자기 사례로 직류 RSW와 동일하지 않음), https://github.com/ElmerCSC/elmerfem/blob/devel/fem/tests/mgdyn_bh/case.sif (StatCurrentSolver 사용; 해당 사례에서는 Joule Heating이 False). 전체 소스는 GPL-2-or-later, solver library 등 일부 모듈 LGPL인 정책을 확인했다. 상업적 배포 형태를 결정할 때 해당 모듈별 라이선스를 검토한다. RSW용 실제 전체 모델, 입력 deck, 라이선스가 명확한 접촉 물성 데이터, 실험값과 매칭된 공개 케이스는 not found. 기존 공식 테스트가 성공적으로 실행되었다는 주장도 하지 않는다.

[제안] 먼저 균일 전도체 저항과 발열에 대한 해석해를 독립 비교한다.

$$
R=\rho_e \ell/A,\quad I=\Delta\phi/R,\quad P=I^2R,\quad
q'''=P/(A\ell)=\rho_e(I/A)^2.
$$

ρ_e [Ω·m], ℓ [m], A [m²], I [A], P [W], q''' [W/m³]. 이는 균일 단면·비저항·전류 분포의 정확한 이상화이며 접촉이나 상변화 없음. 그 뒤 r''_c를 지정한 인공층, 열 경계, 엔탈피를 순차 추가한다. 양쪽 해석기의 물성·기하·입력과 경계가 동일해야 비교가 성립한다. 수치 예제를 실물 검증과 명확히 구분한다.

## 7. (e) 홀드아웃 검증 계약: 공개 자료로 재현 가능한 명목 이력 + 독립 신규 시험

### H-A. 22MnB5 중단 용접 이력의 홀드아웃

[제안] E1 Table 3과 Fig.6을 신규 차체 강판의 제한 검증 사례로 사용한다. 이미 공개된 목표값이므로 보고서 작성자는 블라인드가 아니다. 실제 실행 담당자에게는 검증 관측값을 제외한 manifest만 전달한다. 기존 연구의 630 ms FE 보정값은 보정/검증 모두에서 실측으로 쓰지 않는다.

| 명목 입력 | 계약 |
|---|---|
| 스택 | Al–Si 코팅 22MnB5 열간성형, 1.5+1.5 mm로 해석하는 두 장 스택, 개별 코팅 및 표면 방향 확인 |
| 전극 | CuCr1Zr, F1–16–20–8–15–6 |
| squeeze | t=−1.0~0 s, I=0 A, 종료 전 F=3500 N 도달. 실제 상승 이력 not found |
| pulse 1 | 0~0.300 s, 명목 I=4500 A, F=3500 N |
| cool | 0.300~0.330 s, I=0 A, F=3500 N 가정 |
| pulse 2 | 0.330~0.630 s, 명목 I=5500 A, F=3500 N |
| hold | 중단 시점 또는 0.630 s 이후 1.0 s, I=0, F 유지 명목 가정; 실제 force history not found |
| 전극 냉각/초기온도 | 실제 유량·수온·초기 T 및 순간 파형 not found. 입력을 새로 확인하기 전 명목 비교만 허용 |
| 보정 데이터 | 독립 소재 물성, 접촉저항/면적 계측; Fig.6 첫 펄스 일부만 사용한다면 보정으로 명시 |
| 홀드아웃 | Fig.6에서 두 번째 펄스에 속한 실측 중단 시각 전체와 최종 단면. 정확한 점 위치·시각은 파일 추출/검토 단계에서 등록 |
| 1차 관측 | 최종 및 중단 후 d_FZ [mm] |
| 2차 관측 | h_FZ [mm], 두 펄스 성장차 및 포화 추세, 배출/압흔 여부 |
| 미지원 | 인장전단, 실제 전력 적분, 정확한 온도 이력, 교정 불확도 |

입력 근거 Table 3, §2.1, Fig.6: https://d-nb.info/1231991968/34 ; https://doi.org/10.3390/met10010010 . 구체적인 I/F 시간 함수는 논문 설정을 명목 계단파로 바꾼 본 보고서의 가정이지 계측 파형이 아니다.

첫 펄스와 두 번째 펄스의 접촉 및 온도 상태를 중간 30 ms 냉각 시점에 리셋하지 않는다. 저장·복원 후 동일 입력을 연속 실행해 상태와 결과가 일치하는지 먼저 검증한다. 높이 감소/포화가 관측되면 고정 접촉 면적 혹은 항상 증가하는 단순 지름식에 대한 반례로 사용한다. 실제 단면 경계와 마스크 차이는 모델의 관측 매핑 오차로 따로 기록한다. 이 시험은 실제 1차 판정에 필요한 불확도 및 경계조건이 부족하므로 잠정 결과만 가능하다.

### H-B. 중망간강 전류 조건 홀드아웃과 적용 범위 실패 시험

[제안] E2에서 4 kN, 20 cycle=0.40 s, 1.96 mm 0.1C5Mn 및 Cu–Cr 8 mm 전극으로 동일 조건군을 만든다. 저자가 보고한 전류 8~15 kA 중 한 개 이상의 정상 융합 중간 레시피를 전부 제외하는 조건 홀드아웃을 설계한다(예: 11 kA는 해당 그래프에서 실측과 정상 여부가 확인된 경우에만 선택). 극단의 8–9 kA 및 15 kA는 각각 불완전 융합/심한 배출의 실패 경계 테스트로 분리한다. 15 kA 결과를 정상 성장 모델에 포함하여 피팅하지 않는다. 실제 AC 파형, 전류 수치의 RMS/peak 구분, squeeze/hold 상세, 반복값, 센서 및 시험기 불확도는 not found; 정확한 시간/전력 예측은 보류한다. https://doi.org/10.3390/met8010048

목표 관측은 동일 조건군의 d_FZ mm, F_TS,max kN, E_peak J. 실물 시험편 ID가 대응하지 않으면 개별 상관계수 대신 조건별 평균·산포를 비교한다. 해당 구조의 강도식 계수를 별도 보정해야 하며 온도/직경 모델에 하중 피팅을 강제하지 않는다. 출처 Fig.3, 위 논문.

### H-C. 실제 독립 계측이 필요한 항목의 사전 등록

[제안] H-A/H-B에서 모든 실측 경계가 제공되지 않으므로 새 실험을 통해 다음을 채운다. 실제 안전 승인 및 용접성 lobe를 확보한 해당 강판의 조건만 시험한다. 예시 설계의 레시피는 출판된 안전 범위나 공정 승인 조건을 뜻하지 않는다.

- 현장 장비에서 각 스택·전극 팁·냉각수 경계·공정별 I(t), U(t), F(t), 변위, squeeze/hold를 교정된 센서로 기록한다.
- 한 레시피의 실제 명목 전류 이력은 H-A의 두 펄스를 후보로 하되, 해당 스택과 설비에서 승인된 경우만 사용한다. 독립 실험 담당자가 그 조건과 하나 이상의 중간 통전 중단 시점을 선정한다.
- 동일한 스택의 별도 시편을 절단·연마·에칭하고 스케일과 중심 절단 편차를 측정한다. 각 독립 조건에서 반복 단면 및 별도 ISO 인장전단 시험을 확보한다. 반복수는 예비 산포와 필요한 평균 정밀도에 따라 목표값을 보기 전에 결정한다.
- 모든 계수를 먼저 고정하고 코드/물성 해시와 예측 결과를 봉인한다. 파형을 입력으로 사용할 수 있으나 전단 결과나 최종 직경은 입력에서 차단한다.

표준 근거: https://www.iso.org/standard/52317.html ; https://www.iso.org/standard/39997.html ; https://www.iso.org/standard/81124.html ; https://www.iso.org/standard/61273.html . 실제 시험과 독립 예측의 결과는 not found.

### 7.4 오차·불확도·사전 허용차

실물 관측 y_i, 고정된 모델의 예측 ŷ_i, 유효 독립 쌍 n에 대해

$$
e_i=\hat y_i-y_i,\quad
\mathrm{bias}=\frac{1}{n}\sum_i e_i,\quad
\mathrm{MAE}=\frac{1}{n}\sum_i |e_i|,\quad
\mathrm{RMSE}=\sqrt{\frac{1}{n}\sum_i e_i^2}.
$$

직경·높이 mm, 전단 kN, 에너지 J, 시간 ms. 성장률은 mm/s. RMSE/MAE를 임의로 백분율로 바꾸지 않는다. 시계열의 프레임 수와 독립 용접 시편 수를 분리하고 조건별 오차와 전체 매크로 평균을 함께 표시한다. 예측 불능/범위 이탈은 n_total 중 별도 수와 비율을 남기며 정상 비교의 분모도 공개한다.

[관행/제안] 그래프 추출 및 측정 불확도를 별도 성분으로 둔다.

$$
u_{\mathrm{exp}}^2=u_{\mathrm{cal}}^2+u_{\mathrm{section}}^2+u_{\mathrm{repeat}}^2+u_{\mathrm{digitize}}^2,\qquad
u_{\mathrm{cmp}}^2=u_{\mathrm{exp}}^2+u_{\mathrm{input}}^2+u_{\mathrm{num}}^2.
$$

각 항은 관측량과 동일 단위의 표준불확도. 독립 가정이 깨지면 공분산을 포함한다. u_cal은 기기 교정, u_section은 단면 선정/경계 판독, u_repeat는 해당 비교 대상(평균 또는 개별)의 산포, u_digitize는 그림 축·선폭·수치화, u_input 입력 전파, u_num 수치 이산화. 포함인자 k_cov를 정하면 U=k_cov u_cmp이다. 계측 누락을 0으로 넣지 않는다. 근거 JCGM 100:2008, https://www.bipm.org/en/doi/10.59161/jcgm100-2008e

[제안] 허용차 δ_d,δ_h,δ_F는 사용 목적(예: 품질 경계에서 구별해야 할 최소 직경 차 또는 하중 여유)과 측정 가능성에서 결과 개봉 전에 정한다. 계측/수치 불확도를 포함한 허용오차 배분을 하며 제품 품질 규격을 모델 허용오차와 혼용하지 않는다. 모델 허용차의 보편적인 mm/kN 표준값: not found.

예시: 설계팀이 구별해야 하는 최소 직경 차이를 사전에 m_d=1.0 mm로 정했다고 가정하면, 모델 및 비교 오차 여유의 합을 0.5 mm 이하로 배정하는 계약을 논의할 수 있다. 0.5 mm는 문헌이나 표준에서 취득한 수치가 아니라 의사결정 목적에서 예시로 만든 값이다. 그 후 수치 오차 예산을 δ_d의 10%로 사전에 할당한다는 추가 설계 선택도 가능하다. 실제 적용에는 담당자 승인 필요.

판정 예:
- PASS: 핵심 조건에서 |e_i|+U_i≤δ 및 사전에 정한 coverage/반복·범위 조건 충족.
- FAIL: |e_i|−U_i>δ 또는 정상/실패 경계의 사전 계약 위반.
- INCONCLUSIVE: 오차와 불확도 구간이 허용차와 겹치거나 기기 불확도/입력 이력이 확인되지 않음.
- OUT_OF_DOMAIN: 사전 스택·표면·팁·배출·모델 경계 밖, 수치 오차가 작아도 PASS 아님.

이는 GUM 자체의 합격 규칙이 아니라 우리 제안이다. 출처 GUM 및 사용목적별 모델 예측오차를 강조한 Bayarri: https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1198/004017007000000092

## 8. 공통 엔진에서 실행할 데이터 기반 시험 목록과 저장 규약

[제안] 독립 벤치마크를 엔진의 내부 회귀 시험과 별도 관리한다.

| 테스트 | 자산 | 성공 요건(시험 설계) |
|---|---|---|
| code.verify.electric | 균일 저항 해석해, S2 | 전류/전력/전기 경계 에너지 보존, 격자 수렴 |
| code.verify.thermal | S1 | 동일 전압 조건의 평균/최고 T 및 상변화 비교, 시간·공간 수렴 분리 |
| state.replay | H-A 명목 이력 | pulse 1 뒤 복원하여 cool 및 pulse 2 연속 실행 결과 재현 |
| reality.growth | E1 | 단면 d/h, 포화 및 높이 감소에 대한 홀드아웃 |
| reality.endpoint | E2 | 조건별 단면 및 전단/흡수 에너지; 불완전/배출 경계 별도 |
| calibration.discrepancy | V1/V2 | 조건 그룹 분할, 반복 산포, 순수 모델/편향 모델 구분, 17 실패 기록 |
| sensor.ingest | O1 | 3 CSV 키 연결, 실제 길이와 padding 분리, 그룹/시간 분할 |
| observation.image | O2/E3 | 영상 ID 분리, 환산, d_button vs d_FZ 분리 |
| asset.maintenance | O4 | 1 Hz 장기 설비 결측·고장 처리; 너깃 성장 시험이 아님 |

자료 근거 https://doi.org/10.3390/ma15186348 ; https://github.com/ElmerCSC/elmerfem ; https://doi.org/10.3390/met10010010 ; https://doi.org/10.3390/met8010048 ; https://doi.org/10.18637/jss.v064.i13 ; https://github.com/smartdatapolito/resistance_spot_welding_dataset ; https://doi.org/10.13139/OLCF/1559947 ; https://doi.org/10.3390/s25061744 ; https://zenodo.org/records/7007396

권고하는 원장 필드(이 보고서 설계안):

    asset_id, asset_version, source_url, source_file_path, source_sha256
    license_id, rights_checked_at, redistribution_allowed
    measurement_type, specimen_id, stack_id, electrode_id, recipe_id, batch_id
    split_role, raw_or_derived, unit, denominator, time_base
    instrument_id, calibration_ref, standard_uncertainty, uncertainty_status
    target_id, target_definition, digitization_method, figure_table_ref
    solver_version, model_parameter_version, input_manifest_hash
    validity_domain, status, failure_reason, prediction_commit_hash
    n_total, n_valid, n_failed, n_missing, n_out_of_domain, tolerance_contract

재현성 패키지에는 자료의 원본(권리 확인 시), 추출 절차, 원시/파생 테이블의 해시, 단위 매핑, 사전 분할 ID, 실행 환경, 수렴 및 실패 출력까지 포함한다. 공개 데이터 권리 미확인 또는 NC 제한이 있으면 상용 빌드에 포함하지 않고 링크·허가된 테스트 환경만 사용한다. SHA256 및 실제 파일 크기, 재현 실행 결과는 이번 조사에서 생성하지 않았다.

## 9. 조사 한계와 최종 판정

기존 일반 보고서의 GitHub 원문을 읽고 새 자료를 찾았다. 일반 검색에서 출판사, NIH 색인, ORNL 기관 저장소, Mendeley 비교 페이지, 공개 GitHub README, Zenodo, CRAN/JSS 및 독일 국립도서관 공개 PDF를 확인했다. 출판사 직접 열람 일부는 429 또는 reCAPTCHA, PDF 페이지 이미지 도구는 cache miss로 실패하여 공개 검색 색인·본문 추출 텍스트·표 및 그림 설명을 활용했다. 그래프 좌표의 실측 수치 추출, ZIP/Globus 다운로드, 라이선스 전문 검증, 데이터 파일의 해시 계산 및 실제 엔진/코드 실행은 하지 않았다. 기록에 명시되지 않은 수치, 기기별 정확도와 라이선스는 not found로 남겼다. 기존 자료를 다시 복사하기보다 E1/E2/V1/V2/O1/O2/S1/S2 중심으로 선정했으며 E3는 기존 D5의 후속 검증에만 재사용했다.

결과적으로 **R1은 아직 독립적으로 정확도가 검증된 생산 모델이 아니며, E1·E2로 제한된 비교를 구성하고 V1/V2로 검증 방법을 먼저 시험하는 것이 타당하다.** 실제 강판의 계면 저항 및 접촉면 성장, 냉각과 모든 계측 이력, 기기 불확도를 갖춘 신규 독립 블라인드 시험은 별도 확보해야 한다. 정규화 시계열과 사진, 합성 FE, 실물 절단 및 파괴 시험을 서로 바꿔 사용하지 않는다.

## 10. 이번 시각에서 달라지는 우리 사례 → 출처

| 권고/변경 | 근거 URL |
|---|---|
| M101-D01: 새 성장 benchmark는 22MnB5의 2펄스 중단 실험, d/h와 포화를 분리한다 | https://doi.org/10.3390/met10010010 ; https://d-nb.info/1231991968/34 |
| M101-D02: 직경이 커져도 배출 후 강도가 불안정해지는 조건을 필수 음성 테스트로 등록한다 | https://doi.org/10.3390/met8010048 |
| M101-D03: 120 반복 실험과 52회(17 실패 포함) 해석을 이용해 보정·검증·실패율 처리를 검증한다 | https://doi.org/10.1198/004017007000000092 ; https://www2.stat.duke.edu/courses/Spring14/sta961.01/ref/BayaBergEtal2007.pdf |
| M101-D04: GPL-2 SAVE 재현 패키지를 UQ 회귀 시험 후보로 고정하고 CRAN 보관 상태를 기록한다 | https://www.jstatsoft.org/article/view/v064i13 ; https://rdrr.io/cran/SAVE/f/ ; https://rdrr.io/cran/SAVE/man/SAVE-package.html ; https://cran.r-project.org/web/packages/SAVE/index.html |
| M101-D05: 생산라인 1976건은 신호/결함 어댑터용으로만 사용, 정규화 신호에서 J 계산 금지, NC 권리 확인 | https://github.com/smartdatapolito/resistance_spot_welding_dataset ; https://doi.org/10.3390/electronics13183693 |
| M101-D06: 영상 단위 분할 및 관측 매핑, ORNL Globus 데이터는 취득·라이선스 확인 후 등록 | https://doi.org/10.13139/OLCF/1559947 ; https://doi.ccs.ornl.gov/dataset/b072f849-9fcf-588f-a405-6c883d9d70b7 ; https://doi.org/10.1016/j.rcim.2021.102183 |
| M101-D07: 기존 495건은 post-pull 직경으로 재분류하고 힘/압력, 단판/합계 두께를 검증한다 | https://doi.org/10.3390/s25061744 ; https://doi.org/10.1016/j.dib.2025.111373 ; https://data.mendeley.com/datasets/compare/rwh8kjzdch |
| M101-D08: FDM 수렴 및 Elmer 전기·열 해석은 code verification이며 실물 정확도와 별도 관리한다 | https://doi.org/10.3390/ma15186348 ; https://github.com/ElmerCSC/elmerfem ; https://docs.csc.fi/apps/elmer/ |
| M101-D09: 용접건 1 Hz 데이터와 복수점 배터리 탭은 별도 프로파일로 유지한다 | https://zenodo.org/records/7007396 ; https://zenodo.org/records/21522765 |
| M101-D10: 물리 입력/목표 관측/오차 단위/사전 허용차/불확도 계약을 봉인하고 단면 및 전단의 신규 독립 계측을 확보한다 | https://www.iso.org/standard/52317.html ; https://www.iso.org/standard/81124.html ; https://www.iso.org/standard/61273.html ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1198/004017007000000092 |
