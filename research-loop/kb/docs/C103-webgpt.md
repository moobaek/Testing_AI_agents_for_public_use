---
id: C103-webgpt
question_id: C103
domain: environment-energy
source: webgpt
title: 배기 세정기의 제거율과 압력손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — EXHAUST_SCRUBBER 행의 공정 모델·실측 연결 한계
---
# C103 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# C103 연구보고서 — 습식 배기 스크러버의 오염물 제거·팬 부하 축약 물리 모델

조사일: 2026-11-28. 대상: 제조 시뮬레이터의 국소 공정 배기 및 공용 배기 처리 설비. 일반 웹 검색으로 EPA 원문, 공개 논문, 계측 자료, 설계 핸드북을 조사했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 채택 판정

**권장 모델: 기액 2막 물질전달 기반 NTU(transfer unit) 흡수 모델 + 세정액 보유량/반응용량의 시간 상태 + 충전층 수력 저항 모델 + 팬 운전점 및 전력 모델.** 제거율을 고정 상수로 두지 않고, 가스 유량·액체 순환 유량·용존 오염물·유효 젖음면적·화학 용량과 연동한다. 압력 손실과 제거율은 별도의 출력으로 계산한다. EPA의 기체 흡수 및 압력손실 설계 절차, Onda의 충전탑 물질전달 상관식, Le 등의 반도체 팹 실측이 물리적 근거다.  
출처: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf ; https://doi.org/10.1252/jcej.1.56 ; https://doi.org/10.1186/s42834-021-00094-8

이 보고서의 식을 그대로 연결하는 방식과 상태 선택은 **시뮬레이터 설계 제안**이지, 해당 조합이 독립 실험을 통과했다는 발표 결과가 아니다. 증거 등급은 다음처럼 구별한다.

- **확립:** 물질수지, 평형 구동력, 2막 저항, 압력손실에 대한 팬 유체 동력, 실험으로 확인된 해당 조건의 결과.
- **통상 설계 관행:** EPA/ASHRAE 설계 범위, 실험식, 운전 한계 확인, 제조사 곡선과 현장 계측으로 보정하는 방법. 상관식 자체를 보편적 자연법칙으로 보지 않는다.
- **조건부/논쟁 또는 미확립:** 다른 충전재로 계수 전이, 단일 압력센서로 제거율 추정, 모든 화학종의 공통 효율, 고농도·건조·침수·막힘에서의 외삽, 대규모 허니컴의 초 단위 과도응답. 이를 일반적으로 정당화할 독립 실증은 **not found**.
- **프로젝트 제안:** 아래 상태 변수, 시간 적분, 공유 팬 비용 귀속, 검증 계약 및 데이터 구조. 문헌에서 유도하지만 별도 검증이 필요하다.

범위 가정: 첫 구현은 희석된 수용성 기체(예: HF, HCl)를 처리하는 물/알칼리 세정액 기반 충전형 장치다. NH3는 산성 세정액 모델로 별도 매개변수화한다. 가스상 물질과 미스트·입자는 구분한다. 기존 장치의 정격값이나 사용자의 실제 설비 치수/곡선은 제공되지 않았으므로 현장 값은 **not found**. 밀폐된 기상 반응기, PFC 분해, 연소, 입자 포집, 화학물질 안전 인터록 인증은 이 모델의 범위가 아니다. EPA 역시 기체 흡수와 입자 스크러버를 분리하여 설명한다.  
출처: https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control ; https://www.epa.gov/sites/default/files/2020-07/documents/cs6ch2.pdf

## 1. (a) 공정 경계: 공정 수요에서 시설의 배출과 전력까지

### 1.1 세 층 경계와 신호

아래는 제안하는 소유권 경계이다. EPA의 설비 구성 및 DOE의 팬 시스템 접근을 참고했다.  
출처: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf (§1.3.1, §1.3.4); https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf

    공정 i ── 국소 포집/덕트/댐퍼 ── 헤더 ── 스크러버 ── 미스트 제거기 ── 팬/굴뚝
                                               ↑       ↓
                                     순환 펌프 ← 탱크 ← 회수액
                                               ↑       ↓
                                          보충수/약품  블로다운
    시설 전력계 ── 팬 전력 + 순환 펌프 전력 + 별도 보조 설비

실제 팬 배치는 상류 또는 하류 등 자산 구성에 따라 바뀔 수 있으므로 배관 토폴로지로 명시한다.

| 경계 | 입력 | 전달 서비스/출력 | 계측 위치 및 분모 |
|---|---|---|---|
| 국소 공정 | 공정의 요구 배기량, 화학종 발생률, 배기 온도 | 실제 포집 유량, 전달 오염물 질량/몰 유량, 포집 부족/실내 잔류 | 각 tool 분기 덕트; 실제 m³/s, mol/s 또는 kg/s |
| 스크러버 기체측 | 실제 유입 가스 유량, 화학종 농도, 온도, 압력, 수분 | 출구 기체 유량/농도, 제거된 질량, 흡수기 차압 | 유입 혼합 완료 단면 및 미스트 제거기 후 출구, 충전층 앞뒤 별도 압력탭 |
| 액체측 | 순환량, 보충수, 약품, 액체 온도, pH, 알칼리도 | 용존량, 소비량, 블로다운, 탱크 수위, 전도도 | 순환 펌프 토출·분배기 전, 회수액·탱크, 보충수·배수별 계량 |
| 시설 | 팬 속도/댐퍼 설정, 네트워크 저항 | 각 분기 전달 유량, 배기 처리 서비스, 전력/에너지 | 팬 흡입·토출 압력, 팬 전기 입력 kW, 펌프 전기 입력 kW, 시설 경계 kWh |

EPA는 가스 처리 스크러버의 주요 성능 감시값으로 차압, 세정액 유량, 세정액 출구 농도를 제시하며, 유량·중화제 주입·온도·pH·비중·보충/배출액을 보조 지표로 다룬다. 이들 대리 지표가 가스상 출구 농도의 직접 측정을 항상 대체하는 것은 아니다.  
출처: https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control

### 1.2 단위와 기체 유량, 농도

제안: 내부는 SI 및 mol을 사용하고 측정 원본의 단위/기준을 보존한다.

| 기호 | 의미 | 단위 |
|---|---|---|
| $Q_G,Q_L$ | 장치 조건 실제 기체 체적 유량, 액체 순환 체적 유량 | m³/s |
| $A,Z,V_b=AZ$ | 빈 충전탑 단면적, 충전층 깊이, 충전층 벌크 체적 | m², m, m³ |
| $u_G=Q_G/A,\ u_L=Q_L/A$ | 빈 단면 기준 겉보기 속도 | m/s |
| $p,T,B_w$ | 절대압, 절대온도, 수증기 체적분율 | Pa, K, 무차원 |
| $y_i,C_{G,i}$ | 화학종 i 몰분율, 기상 몰농도 | mol/mol, mol/m³ |
| $c_{m,i},M_i$ | 질량농도, 몰질량 | kg/m³, kg/mol |
| $\dot n_i$ | 화학종 몰 유량 | mol/s |
| $\Delta P_s$ | 스크러버 지정 탭 사이의 압력강하 | Pa |
| $R$ | 이상기체 상수 | Pa·m³/(mol·K) |

희석 이상기체 근사와 동일 기준의 변환(정의/유도식):

$$
Q_G=\int_A u_n\,dA\simeq A\bar u,\quad
\dot n_G=\frac{pQ_G}{RT},\quad
C_{G,i}=\frac{p y_i}{RT},\quad
c_{m,i}=M_i C_{G,i},\quad
\dot n_i=Q_G C_{G,i}.
$$

ppmv는 $10^6 y_i$, ppbv는 $10^9 y_i$, mg/m³는 $10^6 c_{m,i}$이다. 건가스 농도에 습가스 유량을 바로 곱하지 않는다. 수증기가 $B_w$인 경우 $y_{i,d}=y_{i,w}/(1-B_w)$, 기준 온도·압력 $(T_r,p_r)$를 명시할 때:

$$Q_{G,d,r}=Q_{G,w}(1-B_w)\frac{p}{p_r}\frac{T_r}{T}.$$

정상/표준 m³라는 표기만으로 기준 조건을 가정하지 않는다. 가스 유량은 EPA Method 1(측정 단면/트래버스), Method 2 계열(피토관 유속), Method 3(분자량), Method 4(수분)를 참조한다. 실제 유속 산출에서 피토관 계수 및 각 측정점 속도압의 제곱근을 사용한다. 단순식 $u_j=C_p\sqrt{2q_j/\rho_G}$에서 $q_j$는 피토 속도압 Pa, $\rho_G$는 기체 밀도 kg/m³, $C_p$는 교정된 무차원 계수이며 충전층 정압 차압과 다르다.  
출처: https://www.epa.gov/emc/emc-promulgated-test-methods ; https://www.epa.gov/emc/method-1-samplevelocity-traverses ; https://www.epa.gov/emc/method-4-moisture-content-0 ; https://www3.epa.gov/ttnemc01/methods/method2doc1.pdf

액체는 순환 배관의 교정된 유량계로 측정한다. 보충수 및 블로다운은 별도 적산 계량을 권장한다. Columbia University의 공개 충전탑 실습 문서는 유량계 교정, 물 마노미터로 차압 측정, 독립 추적자 시험에 의한 액체 체류량 산출을 설명한다. 이는 실습 프로토콜이지 현장 실측 데이터 세트가 아니다.  
출처: https://www.columbia.edu/itc/seas/E3810-lab/pbd.html

기체 농도 계측: HF/HCl/HBr은 EPA Method 26/26A(해당 적용 조건에 따름), 기체 혼합물의 연속/준연속 측정은 검증된 extractive FTIR(Method 320) 또는 검증된 denuder-IC를 사용한다. 산성 미스트가 있는 경우 Method 26A의 적용 범위 및 기상·액적/입자상 구분을 특히 확인한다. EPA Method 26A §13은 낮은 HCl 농도에서 음의 편향 가능성(20 ppm 미만)을 기술하며, 지정 시료 조건에서 약 0.04 ppm의 분석 검출한계 예를 제시한다. 이것은 모든 실제 측정의 불확도나 검출한계가 아니다.  
출처: https://www.epa.gov/emc/method-26-hydrogen-chloride-halides-halogen ; https://www.epa.gov/emc/method-26a-hydrogen-halide-and-halogen-isokinetic-method ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P101DWWJ.TXT ; https://www.law.cornell.edu/cfr/text/40/appendix-A-8_to_part_60 ; https://www.epa.gov/emc/method-320-vapor-phase-organic-and-inorganic-emissions-extractive-ftir

차압은 고압·저압 포트를 같은 경계에 설치하고, 영점 및 교정을 기록하며, 습식 배기에 의한 응축/막힘·측정관 문제는 계측 상태로 별도 기록한다(설계 제안). 시설 팬 총압과 충전층 정압 차이는 별개의 측정값이다. DOE는 정압 효율과 전압(total pressure) 효율을 구분한다.  
출처: https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf ; https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control

### 1.3 제거율, 가스 부하와 용수

동일 화학종의 질량/몰 기준 제거율은 다음과 같이 정의한다(분모는 동일 시간 구간 유입량).

$$
\eta_i(t)=1-\frac{Q_{G,out} C_{G,out,i}}{Q_{G,in} C_{G,in,i}},\quad
\eta_{i,W}=1-\frac{\sum_{k\in W} \dot n_{out,i,k}\Delta t_k}{\sum_{k\in W}\dot n_{in,i,k}\Delta t_k}.
$$

기체 유량이 같거나 동일한 보존 기준으로 환산할 수 있을 때만 $1-C_{out}/C_{in}$을 사용한다. 유입량이 0이면 효율은 정의 불가(NA)로 처리하고, 출구 배출량은 계속 기록한다. 희석은 제거가 아니다. 서로 다른 화학종의 통합 질량 제거율은 몰수를 단순 평균하지 않고 몰질량으로 변환해 계산한다. EPA의 규정 예시도 유입/유출 질량 유량 차이를 유입량으로 나눈다.  
출처: https://www.govinfo.gov/content/pkg/CFR-2025-title40-vol11/xhtml/CFR-2025-title40-vol11-part63-subpartU.html ; https://doi.org/10.1186/s42834-021-00094-8 (Eq. 1의 농도 기준)

$$
(L/G)_{\mathrm{vol}}=Q_L/Q_G,\quad (L/G)_{\mathrm{L/m^3}}=1000 Q_L/Q_G.
$$

순환 L/G는 보충수량과 다르다. 물 사용량은 실제 계량한 보충수 적산량 $V_{\mathrm{make}}=\sum Q_{\mathrm{make}}\Delta t$으로 정의하고, 처리량으로 나눌 때 분모는 처리 가스 실제/표준 m³ 또는 완성 웨이퍼 수를 분명히 기록한다.  
출처(순환량·보충수의 실측 구별): https://doi.org/10.1186/s42834-021-00094-8 ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016YVC.TXT

## 2. (b) 지배방정식 및 컴팩트 모델

### 2.1 흡수와 평형: 2막 저항

기체와 액체 사이의 농도 차이를 기상 기준으로 환산한다. 아래 식은 2막 이론을 SI 농도 기준으로 다시 쓴 것이다.

$$
C_{G,i}^{*}=m_{c,i}c_{L,i},\qquad
J_i=K_{c,i}(C_{G,i}-C_{G,i}^{*}),
$$

$$
\frac1{K_{c,i}}=\frac1{k_{g,i}}+\frac{m_{c,i}}{E_i k_{l,i}},\qquad r_i=K_{c,i}a_e(C_{G,i}-C_{G,i}^{*}).
$$

| 기호 | 의미 | 단위 |
|---|---|---|
| $c_{L,i}$ | 액상 기준 흡수종 농도(평형 정의와 일치) | mol/m³-liquid |
| $m_{c,i}$ | 기상 평형 몰농도/액상 몰농도 기울기 | 무차원 |
| $k_g,k_l,K_c$ | 기막·액막·총괄 농도 기준 물질전달계수 | m/s |
| $E_i$ | 액막 내 반응에 의한 전달 증진계수 | 무차원 |
| $a_e$ | 유효 기액 접촉면적/충전층 벌크 체적 | m²/m³ |
| $J_i,r_i$ | 계면 몰 플럭스, 벌크 체적당 전달률 | mol/(m²·s), mol/(m³·s) |

물리 Henry 상수는 Sander(2023), Atmospheric Chemistry and Physics 23, 10901–12440의 $H_s^{cp}=c_L/p_i$ [mol/(m³·Pa)] 표기를 권장한다. 이상기체에서 $m_c=1/(H_s^{cp}RT)$. 문헌의 휘발도형 Henry 상수와 용해도형 Henry 상수는 역수 관계 및 단위 변환을 확인해야 한다. 약산 HA의 이상 희석, 단일 해리, 고정 pH 근사에서는 총 용존량 $c_T=c_{HA}(1+K_a/[H^+])$, 따라서 $H_{\mathrm{eff}}^{cp}=H_s^{cp}(1+K_a/[H^+])$로 쓸 수 있다. $K_a$와 $[H^+]$는 같은 농도/활동도 규약을 사용한다. 강산, 다단계 해리, 고이온강도 용액은 해당 평형 계산기로 대체한다. $H_{\rm eff}$와 반응 증진계수 $E_i$에 동일 효과를 중복 넣지 않는다. 초기에는 $E_i=1$로 두고 유효 평형 또는 독립 측정된 총괄계수 하나만 선택하는 것을 제안한다.  
출처: https://doi.org/10.5194/acp-23-10901-2023 ; https://henry.mpch-mainz.gwdg.de/henry/download.html ; https://henry.mpch-mainz.gwdg.de/henry/casrn/7647-01-0 ; https://doi.org/10.1186/s42834-021-00094-8 (2막 이론, Eqs. 4–7).

### 2.2 빠른 기체 흐름: NTU 단일 구간

기체가 충전층을 지나는 동안 $Q_G,K_c,a_e,C_G^*$가 일정하고 축방향 분산·가스 저장을 무시할 수 있다고 가정한다. 미소 높이 $dz$의 수지를 적분한다.

$$
Q_G\frac{dC_G}{dz}=-A K_c a_e(C_G-C_G^*),\qquad
N_{\rm OG}=\frac{K_c a_e V_b}{Q_G},\qquad
H_{\rm OG}=\frac{u_G}{K_c a_e}.
$$

$$
C_{G,out}=C_G^*+(C_{G,in}-C_G^*)e^{-N_{\rm OG}},\qquad
Z=H_{\rm OG}N_{\rm OG}.
$$

$N_{\rm OG}$: 무차원 전달단위수; $H_{\rm OG}$: m; $K_c a_e$: s⁻¹. 깨끗한 액체·평형농도 무시 가정에서는 $\eta=1-e^{-N_{\rm OG}}$. 액상이 오염되면 $C_G^*$가 증가하여 제거가 감소할 수 있다. 평형 역전 시 순탈착이 물리적으로 허용되는 종은 음의 제거율을 보존한다. 단순 비가역 산성 가스 모델에 한해 별도 옵션으로 순흡수만 허용하고 그 가정을 기록한다.

압력 기준으로 주어진 계수 $K_p a$ [mol/(m³·s·Pa)]는 $K_c a=RT K_p a$ [s⁻¹]로 환산한다. mol/(m³·s·kPa)로 주어진 수치는 먼저 1000으로 나눈다. 몰분율 기준 계수 $K_y a$ [mol/(m³·s)]는 $K_c a=(RT/p)K_y a$. 세 계수는 같은 숫자가 아니다.

위 식은 EPA §1.3.2.4의 HTU/NTU 구조와 Le 등의 2막 접근에서 도출한 특수 경우이며, 단일 균일 평형농도는 프로젝트 근사다.  
출처: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf ; https://doi.org/10.1186/s42834-021-00094-8

### 2.3 유한 세정액 유량: 역류 탑으로 확장

순환액이 충분히 혼합되지 않거나 높이 방향으로 농도가 변하는 경우 단일 구간 모델을 그대로 사용하지 않는다. 희석, 기액 몰 유량 일정, 선형 평형 $y^*=mx$ 가정하에서 기체 몰 유량 $G_m$ [mol/s], 액체 몰 유량 $L_m$ [mol/s], 기액 몰분율 $y,x$ [mol/mol]을 사용한다. 탑 상단에서 들어오는 세정액 농도 $x_{L,in}$, 상단에서 나가는 기체 $y_{out}$으로부터 운전선은

$$
x(z)=x_{L,in}+\frac{G_m}{L_m}(y(z)-y_{out}),\qquad
AF=\frac{L_m}{mG_m}.
$$

$$
N_{\rm OG}=\int_{y_{out}}^{y_{in}}\frac{dy}{y-mx(y)},\qquad
H_{\rm OG}=\frac{G_m/A}{K_y a}.
$$

높이 $Z=H_{\rm OG}N_{\rm OG}$가 주어졌을 때 $y_{out}$을 스칼라 근 찾기로 푼다. $AF$는 무차원이며 체적 L/G와 구별한다. 평형 핀치($y-mx\to0$)에서는 더 많은 충전층이 필요하므로 제거율을 임의로 올릴 수 없다. 선택적으로 1차원 유한 체적 셀을 사용해 각 셀의 액상 농도, 온도, 화학 반응을 보존한다. 직접적인 기액 수지 및 HTU/NTU 기반; EPA §1.3.2.2 및 §1.3.2.4, Columbia 실습의 Notes on Gas Absorption 참고.  
출처: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf ; https://www.columbia.edu/itc/seas/E3810-lab/pbd.html ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P100YGBR.txt

### 2.4 충전재의 젖음 및 물질전달 상관식

Onda, Takeuchi, Okumoto (1968), Journal of Chemical Engineering of Japan 1(1), 56–62, Eqs. (1)–(3)는 랜덤 충전층에 대해 젖음면적 및 개별 계수를 제안하였다. 다음은 동일 상관식을 일관된 SI 단위와 농도 기준 계수로 변환한 형태다.

$$
a_e/a_t=1-\exp[-1.45(\sigma_c/\sigma_L)^{0.75}Re_L^{0.1}Fr_L^{-0.05}We_L^{0.2}],
$$
$$
Re_L=L_s/(a_t\mu_L),\quad Fr_L=L_s^2 a_t/(\rho_L^2g),\quad We_L=L_s^2/(\rho_L\sigma_L a_t),
$$
$$
k_l(\rho_L/(\mu_Lg))^{1/3}=0.0051
(L_s/(a_e\mu_L))^{2/3}Sc_L^{-1/2}(a_t d_p)^{0.4},
$$
$$
k_g/(a_tD_G)=C_{\rm Onda}Re_G^{0.7}Sc_G^{1/3}(a_t d_p)^{-2},
\quad Re_G=G_s/(a_t\mu_G).
$$

여기서 $G_s=\rho_Gu_G,L_s=\rho_Lu_L$ [kg/(m²·s)], $a_t$는 명목 비표면적 [m⁻¹], $d_p$는 명목 충전재 크기 [m], $\mu$는 동점도가 아닌 동적 점도 [Pa·s], $\rho$는 밀도 [kg/m³], $D_G,D_L$은 확산계수 [m²/s], $Sc=\mu/(\rho D)$, $g$는 중력 가속도 [m/s²], $\sigma_c,\sigma_L$은 임계 표면장력/액체 표면장력 [N/m]이다. $C_{\rm Onda}=5.23$은 원문의 높은 데이터 그룹, 15 mm 미만 Raschig ring 및 Berl saddle의 낮은 그룹에는 2.00을 사용한다. 원문은 압력 구동력형 기막계수에 $RT$를 곱한 형태이며, 위 $k_g$는 m/s이다. $Q_L=0$에서 식을 특이점에 대입하지 않고 세정 불능/잔류 젖음 모델로 분기한다. 허니컴에는 이 무작위 충전재 상관식을 직접 전이하지 않는다.  
출처(원문 PDF pp. 56–58, 61–62): https://www.jstage.jst.go.jp/article/jcej1968/1/1/1_1_56/_pdf ; https://doi.org/10.1252/jcej.1.56

EPA Eq. 1.80은 최소 젖음 유량을 제시한다.

$$
u_{L,\min}=MWR\ a_t,\qquad Q_{L,\min}=A\,MWR\,a_t .
$$

$MWR$는 최소 젖음률 [m²/s]. 문헌 수치를 적용할 때는 충전재 유형과 단위가 일치해야 한다. 실제 분배기의 일부 막힘/채널링에는 평균 유량만으로 충분하지 않을 수 있으므로 유효 젖음 면적 계수 $f_{\rm dist}\in[0,1]$를 추가하고 별도 실험으로 식별하는 것이 제안이다.  
출처: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf (§1.3.2.3, Eq. 1.80)

### 2.5 액체 가용성·반응 용량·시간 상태

세정액을 무한 용량으로 가정하면 약품 공급 실패 시에도 높은 제거율이 영구 유지되는 오류가 발생한다. 아래는 수지 기반 프로젝트 모델이다. EPA가 권장하는 액체 유량, 중화제, pH, 보충/배출액 감시와 Le 등의 장기 실험을 물리 근거로 삼는다.  
출처: https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control ; https://doi.org/10.1186/s42834-021-00094-8

탱크 상태는 $V_L$ [m³], $N_{L,i}$ [mol], $B$ [mol-equivalent]로 둔다. $B$는 산성 오염물 중화를 위한 가용 알칼리 당량(산성 세정액이면 대응하는 가용 산 당량으로 별도 정의)이다. 순환은 내부 유량이므로 시설 경계를 통과하는 보충량에 더하지 않는다.

$$
\frac{dV_L}{dt}=Q_{\rm make}+Q_{\rm dose}-Q_{\rm blow}-Q_{\rm evap}-Q_{\rm drift},
$$
$$
\frac{dN_{L,i}}{dt}=\dot n_{abs,i}+Q_{\rm make}c_{{\rm make},i}
 -(Q_{\rm blow}+Q_{\rm drift})\frac{N_{L,i}}{V_L}-\dot n_{{\rm other},i},
$$
$$
\frac{dB}{dt}=\dot B_{\rm dose}+\dot B_{\rm make}-\sum_i\nu_i\dot n_{{\rm neut},i}
 -(Q_{\rm blow}+Q_{\rm drift})\frac{B}{V_L}.
$$

$Q$는 m³/s, $\dot n$은 mol/s, $\dot B$는 mol-eq/s, $\nu_i$는 해당 반응의 mol-eq/mol, $c_{\rm make}$는 mol/m³, $Q_{\rm drift}$는 유출 액적, $\dot n_{\rm other}$는 명시적인 제거/침전/화학종 변환 항이다. 원소/보존성 총량을 상태로 선택하면 내부 중화반응은 총량을 없애지 않는다. 물 증발은 비휘발성 용질의 직접 제거로 세지 않는다. 중화·물리 흡수는 다르므로 $\dot n_{\rm neut}$를 무조건 $\dot n_{\rm abs}$와 같게 두지 않는다. pH는 $-\log_{10}a_{H^+}$이고 당량 $B$와 일반적으로 선형 관계가 아니다. 전기중성 및 산염기 평형 또는 실측 적정 곡선으로 구한다.

한 틱 $\Delta t$ 동안 순흡수량 제안:

$$
n_{{\rm mt},i}=\Delta t\,Q_G(C_{G,in,i}-C_{G,out,i}^{\rm NTU}).
$$

비가역 흡수만을 허용하는 단순 모드의 추가 상한은

$$
0\le n_{{\rm cap},i}\le
\min\big[n_{{\rm mt},i}^{+},\,\dot n_{in,i}\Delta t,\,n_{{\rm avail},i}\big].
$$

여기서 $n_{\rm avail}$은 반응 가능한 당량 및 액상의 남은 용해/보유 용량을 해당 종의 mol로 환산한 값이다. 화학 반응만이 흡수 경로라고 가정한 모드에서는 $\sum_i\nu_i n_{{\rm neut},i}\le B+\Delta t(\dot B_{\rm dose}+\dot B_{\rm make})$이다. 실제 물리 흡수까지 전부 이 제약으로 차단하면 틀릴 수 있으므로 평형 모델과 반응 모델을 구분한다. 혼합 가스에 대해서는 같은 B를 각 가스에 중복 할당하지 않고 동시 수지 또는 제약 배분을 사용한다. 순환 액체 자체는 재사용되지만 국소 액막 공급과 탱크 화학 용량은 서로 다른 제한이다. 출구는 최종 실현된 순흡수량으로 다시 계산해 질량수지를 닫는다.

젖음/홀드업의 과도응답이 필요할 경우 $a_e$에 대해

$$
a_{e,k+1}=a_{e,ss}+(a_{e,k}-a_{e,ss})e^{-\Delta t/\tau_w}
$$

를 제안한다. $\tau_w$ [s]는 추적자, 유량 step 및 젖음 관측으로 독립 식별할 시간상수이다. 팹 허니컴에 대한 공개 과도 계수는 **not found**. 추적자 계측법 참고: https://www.columbia.edu/itc/seas/E3810-lab/pbd.html

기체 체류가 틱에 비해 무시할 수 없다면 기체 셀의 저장도 적분한다.

$$
V_g \frac{dC_{G,i}}{dt}=Q_G(C_{in,i}-C_{G,i})-V_bK_ca_e(C_{G,i}-C_G^*).
$$

$V_g$는 가스 유효 보유 체적 [m³]. 이 식은 CSTR 근사이며 플러그흐름 NTU와 같은 정상 제거율을 보장하지 않는다. 다단 셀 수렴 시험으로 체류시간 분포를 재현한다. 문헌의 단일 탑 정상 모델을 동적 검증 결과로 오인하지 않는다.

### 2.6 압력손실과 팬 부하

정상 충전층에서 별도로 수력 손실 곡선을 사용한다. EPA §1.3.2.5 Eq. 1.91은 Leva 경험식이다.

$$
\Delta P_{\rm per\,ft}=c\,10^{j L_{\rm US}/3600}\frac{G_{\rm US}^{2}}{\rho_{\rm US}} .
$$

원문 계산은 $L_{\rm US}$ [lb/(hr·ft²)], $G_{\rm US}=fG_{\rm flood}$ [lb/(s·ft²)], $\rho_{\rm US}$ [lb/ft³], 결과 [inH2O/ft packing]이다. 실제 운전 유량을 넣을 경우 $G_{\rm US}$는 실제 질량 플럭스이고 flooding fraction $f$를 다시 곱하지 않는다. $j$는 지수가 무차원이 되도록 역 질량플럭스 규약, $c$는 표의 US 단위 경험계수로 저장한다. 공기-물 기반이므로 다른 액체는 EPA의 밀도 보정 적용 여부와 물성 범위를 점검한다.  
출처: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf (Eq. 1.91, Appendix B Table B-4).

프로젝트용 SI 축약식은 정상 비침수 범위에서 직접 식별한다.

$$
\Delta P_{\rm bed}=Z\,\rho_G u_G^2 b_0\exp(b_Lu_L) f_{\rm foul},\qquad
\Delta P_{\rm scrub}=\Delta P_{\rm bed}+\Delta P_{\rm distributor}+\Delta P_{\rm mist}.
$$

$b_0$ [m⁻¹], $b_L$ [s/m], $f_{\rm foul}$ [무차원]이다. 필요시 $\mu_G u_G b_vZ$의 선형 점성 항($b_v$ [m⁻²]) 또는 측정 압력손실 맵을 사용한다. Leva와 유사한 함수형일 뿐 위 계수는 모든 패킹에 대한 출판된 상수가 아니다. 독립적 건식/습식 압력강하 시험으로 먼저 맞춘다. 막힘 증가나 젖음 감소를 오염물 제거계수와 같은 파라미터로 억지 결합하지 않는다. 증거: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf ; https://www.columbia.edu/itc/seas/E3810-lab/pbd.html

공용 시설의 팬 운전점은 각 분기 압력 손실, 헤더 및 스크러버의 손실을 포함하는 네트워크로 계산한다.

$$
Q_{\rm fan}=\sum_j Q_{G,j}\quad(\text{같은 실제 상태에서}),\quad
\Delta P_{\rm fan,curve}(Q_{\rm fan},s,\rho_G)=\Delta P_{\rm sys}(Q_{\rm fan},\{Q_j\}).
$$

$s$는 회전속도 또는 정규화된 속도. 병렬 가지는 노드 압력차를 공유하고 유량이 더해지며, 직렬 손실은 더해진다. 상태가 다르면 먼저 질량/몰 유량을 보존하여 혼합한다. 실제 fan curve로 교차점을 풀고 전압(total pressure) 효율과 정압 효율을 혼용하지 않는다. DOE의 팬 곡선·BEP 설명 및 EPA fan cost equation의 SI 변환:

$$
P_{\rm air}=Q_{\rm fan}\Delta P_{\rm fan},\qquad
P_{\rm elec,fan}=\frac{Q_{\rm fan}\Delta P_{\rm fan}}
{\eta_{\rm fan}\eta_{\rm motor}\eta_{\rm drive}},\qquad
E_{\rm fan,kWh}=\frac{\sum_kP_{\rm elec,fan,k}\Delta t_k}{3.6\times10^6}.
$$

$\Delta P$ Pa, $Q$ m³/s, $P$ W, $\Delta t$ s, 효율은 무차원. 전력량은 에너지이며 kW와 kWh를 구분한다. 동일한 팬 형상·밀도·유사 운전점 가정에서 affinity law는 $Q\propto s,\Delta P\propto s^2,P\propto s^3$이다. 이 관계는 댐퍼 변경, 팬 stall, 효율 변동, 기체 밀도 변화 또는 여러 팬의 병렬 제어를 무조건 대체하지 않는다.  
출처: https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf ; https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf (Eq. 1.104); https://publications.gc.ca/collections/collection_2018/rncan-nrcan/M144-101-2008-eng.pdf

순환펌프 전력의 별도 계산:

$$
P_{\rm pump}=\frac{Q_L\Delta P_{\rm liquid}}{\eta_{\rm pump}\eta_{\rm motor,p}\eta_{\rm drive,p}},
\quad \Delta P_{\rm liquid}=\rho_LgH_{\rm pump}.
$$

$H_{\rm pump}$ [m-liquid]는 해당 운전점의 양정이다. 세정액을 더 공급하여 제거율을 높이는 정책이 팬 차압과 펌프 전력을 동시에 바꿀 수 있다. 보조 설비를 포함한 $E_{\rm facility}=E_{\rm fan}+E_{\rm pump}+E_{\rm auxiliaries}$를 한 번만 적산한다. EPA §1.3.4.1 Eqs. 1.104–1.105 참고.  
출처: https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf

**공정별 비용 귀속은 별도 회계 정책(제안)**: 공용 팬의 전체 전력에 각 공정의 실제 유량 비율을 곱하여 $\sum_jP_j=P_{\rm fan}$을 만족시키는 평균 배분은 가능하지만, 이는 공정 중단 시의 한계 절전량과 다르다. 한계 절전량은 동일 조건의 with/without 운전점 차분으로 계산한다. 스크러버 차압만으로 산출한 $Q\Delta P_{\rm scrub}$은 국소 유체 손실이지 공용 팬의 계측 전력 전체가 아니다.

## 3. (c) 출판 계수·실험 조건·운전 범위

### 3.1 실제 출판된 계수의 예시

ASHRAE Handbook—HVAC Systems and Equipment (2020), Ch. 30, Tables 9–10은 특정 패킹/조건의 총괄 압력 구동력 계수를 제공한다. 아래 값은 해당 표의 공개 검색 색인에서 확인한 값이다. 전체 페이지 직접 열기는 cache miss여서 표의 개별 실험 원자료와 불확도는 **not found**. 50 mm plastic scalloped saddle, 온도 16–24 °C, 겉보기 액체 속도 0.0068 m/s, 기체 속도 1.1 m/s의 조건이며 다른 패킹/화학 조건에 대한 범용값이 아니다.  
출처: https://handbook.ashrae.org/handbooks/S20/SI/S20_Ch30/S20_ch30_si.aspx ; https://handbook.ashrae.org/handbooks/S20/SI/s20_ch30/s20_ch30_si.aspx

| 화학종 | 세정액 | $K_p a$ [mol/(s·m³·kPa)] | 표/저항 구분 |
|---|---|---:|---|
| HCl | 물 | 0.82 | 10, 기막 지배 |
| HF | 물 | 0.35 | 10 |
| NH3 | 물 | 0.76 | 10 |
| HBr | 물 | 0.26 | 10 |
| SO2 | 11 wt% Na2CO3 | 0.52 | 10 |
| CO2 | 4 wt% NaOH | 0.088 | 9, 액막 지배 |
| SO2 | 물 | 0.13 | 9 |
| H2S | 4 wt% NaOH | 0.26 | 9 |
| HCN | 물 | 0.26 | 9 |
| Cl2 | 물 | 0.20 | 9 |

선정한 표 항목의 수치 범위는 0.088–0.82이고, 이는 여러 화학종과 용액을 합친 참조 범위일 뿐 한 화학종의 신뢰구간이 아니다. 출처: 위 ASHRAE Tables 9–10.

| 출판값 또는 범위 | 측정/적용 조건과 판정 | 출처 URL |
|---|---|---|
| Onda 젖음 면적 오차 약 ±20%; 액막계수 약 ±20%; 기막 상관식의 기화 적용 약 ±30% | Raschig ring, Berl saddle, 구/rod 등; 액막계수에 대한 물 계열 표면장력 약 50 dyn/cm 이상(0.05 N/m). 원문 p.61의 적용오차는 계측기 불확도나 모든 사례의 확률 신뢰구간이 아니다. 유기 용매 CO2 흡수: 6·12 cm ID, 10–25 mm 충전재, 20–30 cm 층. 물 기화: 15 cm ID, 10·15·20 cm 충전 높이, 약 25°C. | https://www.jstage.jst.go.jp/article/jcej1968/1/1/1_1_56/_pdf |
| Onda $C_{\rm Onda}$ 2.00 또는 5.23, 젖음 계수 1.45, 액막 계수 0.0051 | 원문 랜덤 패킹의 차원 없는 상관식 계수. 서로 다른 데이터군에 맞춘 값. 기막 데이터 Fig.3, 액막 Fig.1–2. | https://doi.org/10.1252/jcej.1.56 |
| $MWR$ 0.85 ft²/hr(약 2.19×10⁻⁵ m²/s), 1.3 ft²/hr(약 3.35×10⁻⁵ m²/s) | 전자는 3 in 초과 ring 및 structured grid, 후자는 그 외 패킹에 대한 EPA 설계 권고. 실제 최소 젖음의 실측 아님. | https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |
| Leva $c=3.1, j=0.41$ (1/2 in); $c=0.97,j=0.25$ (1 in); $c=0.24,j=0.17$ (2 in) | ceramic Raschig rings, EPA Table B-4의 원문 US 단위 계수. 공기-물 기반; 각각 한 쌍으로 사용. 범위 0.24–3.1 및 0.17–0.41은 이 선정된 3종의 차이이지 허용 오차가 아니다. 독립 시험 조건/원시 실험 오차는 not found. | https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |
| 충전층 차압 0.5–1.0 inH2O/ft(약 409–817 Pa/m) | EPA 통상 범위. 특정 허니컴 차압에 강제하지 않는다. | https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |
| flooding 속도의 60–70% 일반 운전, 설계 예의 $f=0.60–0.75$ | EPA §1.3.1 및 Eq. 1.77. 패킹 제조사와 장치 시험으로 실제 flooding curve를 정한다. | https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |
| 팬·모터 합산 효율 0.4–0.7 | EPA Eq. 1.104의 비용 추정 범위; 실제 특정 팬의 성능곡선/계측 불확도는 not found. | https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |

추가 교차 근거(다른 장치이므로 전이 금지): Hadlocon, Zhao, Wyslouzil, Zhu (2015), Biosystems Engineering 136, 14–24, DOI 10.1016/j.biosystemseng.2015.05.002. 산성 분무형 NH3 흡수 모델의 논문 공개 초록/section snippet에서 1% 황산 세정액, 0.62 MPa 노즐 조건의 $K_y a$가 PJ20 75.66±11.51, PJ24 63.34±0.00, PJ40 109.84±11.73 mol/(m³·s·몰분율차)로 제시된다(Fig.4). 이는 충전탑 계수가 아니고, ± 값의 정확한 통계적 정의는 전문 접근 제한 때문에 **not found**. 논문의 후속 corrigendum이 있으므로 수치 채택 전에 정오표를 대조해야 한다.  
출처: https://www.sciencedirect.com/science/article/abs/pii/S1537511015000847 ; https://doi.org/10.1016/j.biosystemseng.2015.05.002 ; https://hero.epa.gov/reference/3070846/

### 3.2 운전 영역과 실패 판정

| 실패/경계 | 물리·계측 근거 | 시뮬레이터 판정(제안) |
|---|---|---|
| 액체 부족, 분배 불량 | EPA 최소 젖음 및 감시 기준, Onda 젖음 상관식 | min wetting 미달이면 OUT_OF_DOMAIN 또는 독립 시험된 dryout 모델, 고정 효율 사용 금지 |
| flooding/loading | 액체 배출 저해로 압력 증가, EPA §1.3.1.2 | 실제 $u_G/u_{\rm flood}(u_L)$ 계산; 설계 범위 밖 flag, 침수 시 정상식 결과에 검증 표식 부여 금지 |
| 용액 포화, 중화제 부족 | 평형 구동력 감소 및 흡수제 농도·pH 의존 | 화학 용량 상태 소진, 별도 평형 계산, 중화제 고갈과 장치 정지는 다르게 처리 |
| 침전·fouling·mist carryover | EPA 운전 문제 및 Le 현장 관측 | 차압 증가와 젖음면적 저하를 독립 식별; 재비산/미스트 관측 없으면 not found |
| 다른 패킹, 온도·점도·표면장력 변화 | Onda의 한계, ASHRAE air-water 압력 상관식 제한 | 정확한 기하와 물성의 유효영역 확인; 미등록 재료의 계수와 오차는 not found |
| 입자·미스트, 불용성 가스, PFC | 기체 흡수와 입자 포집의 메커니즘 구별 | 별도 species/phase adapter, 가스 흡수식만으로 제거율 산출 금지 |
| 팬 stall, 역류, fan off | DOE 운전점 및 성능 곡선 | 교점 안정성 확인 및 실측 운전영역, 유량 부족 flag; 차압 공식만으로 운전 가능 판단 금지 |

근거 URL: https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control ; https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf ; https://doi.org/10.1252/jcej.1.56 ; https://doi.org/10.1186/s42834-021-00094-8 ; https://handbook.ashrae.org/Handbooks/S20/IP/s20_ch30/s20_ch30_ip.aspx ; https://www.epa.gov/sites/default/files/2020-07/documents/cs6ch2.pdf ; https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf

특히 압력손실이 크면 제거율이 반드시 높다는 명제는 성립한다고 볼 수 없다. Le 등은 현장 허니컴에서 일부 산성 가스의 제거율과 차압 간 음의 관계를 보고했다. 이는 fouling 등과 연관된 해당 장치의 관측이며 인과관계를 완전히 식별한 실험은 아니다. 따라서 차압 기반 고장 판별과 농도 모델을 분리한다.  
출처: https://doi.org/10.1186/s42834-021-00094-8 (Fig.4)

## 4. (d) 공개 실측 데이터 및 계측 불확도

### D1. 최우선: 반도체 팹 허니컴 습식 스크러버 장기 운전

Thi-Cuc Le, Gung-Hwa Hong, Guan-Yu Lin, Ziyi Li, David Y. H. Pui, Yi-Ling Liou, Bing-Tsai Wang, Chuen-Jinn Tsai (2021), *Honeycomb wet scrubber for acidic gas control: modeling and long-term test results*, Sustainable Environment Research 31, article 21.  
논문 전문: https://link.springer.com/article/10.1186/s42834-021-00094-8  
DOI: https://doi.org/10.1186/s42834-021-00094-8

| 측정/운전 항목 | 값 | 원문 위치/해석 |
|---|---|---|
| 실제 팹 규모 | 100 m³/min 기체 설계 유량, 약 2600 L/min 순환액, 26 L/m³ L/G | Methods, Table 1, Fig.1. 틱별 실측 유량은 not found |
| 허니컴 | 약 480 m²/m³ 명목 면적, 0.3 m 모듈 깊이, 0.4 m/s face velocity, 0.5 s 보고 체류시간 | Methods, Table 1; 기하 면적/유효 개방면적 및 체류시간 정의 차이 확인 필요. 단순 0.3/0.4를 보고 체류시간과 강제 동일시하지 않는다 |
| 화학 | NaOH 세정액, Methods의 운전 pH 7.5–8 | 실제 전 기간 pH 원자료 not found; 2020년 마지막 시험 전 pH 계측 이상을 별도 표기 |
| 보충수/전도도 | 4 t/day, 0.3–0.5 mS/cm | Methods의 보고값. 순환량과 다른 경계 |
| 실제 차압 | 49.0–78.4 Pa | Table 1, Fig.4, Supplementary Fig.S3; 모델 계산값 59.8 Pa는 실측 아님 |
| 시험 시점 | 2016-08-11 ~ 2020-03-19; 농도 제거율 시험 Methods 13회, 차압 5회 | Methods; Conclusions는 12회라고 서술한다. 이 불일치를 데이터 품질 주석으로 유지 |
| 가스 계측 | 입·출구 동시 PDS 2 L/min, 20–60 min 채취, Metrohm 883 IC 정량 | Methods. 채취시간 동안의 평균 농도; 초 단위 로그 아님 |
| 관리 이력 | 2017년 7월, 2018년 4월, 2019년 7월 세 차례 세척 | Results; 유지보수 입력 |
| 농도 계측 불확도, 유량계 교정, 차압계 기종/정확도, 검출한계/개별 검량 정보 | not found | 위 논문 본문에서 확인하지 못함 |

모든 수치 출처: https://doi.org/10.1186/s42834-021-00094-8 (Table 1, Methods 및 Results).

| 기체상 종 | 유입 농도 범위 [ppbv] | 보고 제거율 범위 [%] | 자료 위치 |
|---|---:|---:|---|
| HF | 31,874–180,700 | 96–98 | Conclusions, Figs.2–3 |
| HCl | 1,384–15,200 | 96–99 | 동일 |
| HNO3 | 1,234–12,390 | 95–99 | 동일 |
| HNO2 | 201–6,017 | 95–98 | 동일 |
| H2SO4 | 240–1,583 | 95–98 | 동일, 해당 논문의 gas phase 정의 |
| CH3COOH | 원문 표기 12,550–72,5800 (자리 표기가 비정상; 확정 상한 not found) | 95–98 | 동일 |

출처: https://link.springer.com/article/10.1186/s42834-021-00094-8

Fig.2는 시간별 제거율, Fig.3은 유입 농도 대비 제거율, Fig.4는 차압 대비 제거율, Fig.S3은 장기 차압 자료 위치이다. 해당 그림의 개별 원시 숫자 표/CSV 다운로드 및 모든 유입·유출·차압·유량의 공통 타임스탬프 배열은 이번 접근에서 **not found**. 그림에서 같은 점의 $C_{in}$과 $\eta$를 판독하면 $C_{out}=C_{in}(1-\eta)$로 복원할 수 있으나 이는 원래 IC 측정값의 재현이 아니라 반올림·디지타이징을 포함한 파생값이다. 서로 다른 시험의 범위 끝값을 짝지어 실제 관측값인 것처럼 쓰지 않는다.

원문에서 직접 보고한 예로 첫날/마지막날 HCl 제거율은 각각 98%, 98%, HF는 98%, 97%다. 이 두 날짜의 차압은 전체 기간의 처음·마지막 보고값 49.0 및 78.4 Pa와 연결되는 장기 변화로 볼 수 있지만, 정확한 각 종 유입·유출 농도 조합의 숫자 원자료는 **not found**.  
출처: https://doi.org/10.1186/s42834-021-00094-8 (Results § 장기 성능, Figs.2–4).

파생 계산(실측 계수와 구분): $C_G^*\simeq0$ 가정에서 95–99% 효율은 $N_{\rm OG}=-\ln(1-\eta)\simeq2.996–4.605$; 보고 체류 0.5 s를 사용한 관측 유효 제거율 상수 $k_{\rm app}=N/\tau$는 약 5.99–9.21 s⁻¹이다. 이는 위 효율에서 역산한 apparent rate이며, $a_e,K_c$를 따로 측정한 독립 계수가 아니다. 가스 홀드업/빈 층 체적 기준 차이를 무시하고 그대로 $K_ca_e$로 등록해서는 안 된다. $Q=100/60$ m³/s와 관측 차압 49–78.4 Pa로 계산한 스크러버 경계의 유체 동력은 약 82–131 W. EPA 합산 효율 0.4–0.7을 가정한 순수 차압 대응 전력의 범위 예시는 약 117–327 W이며, 팬 실측 전력, 전체 팬 전력 또는 실측 펌프 전력이 아니다.  
출처(입력 근거): https://doi.org/10.1186/s42834-021-00094-8 ; https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf

D1의 근접 연구: Chih-Liang Chien, Aditya Prana Iswara, Yi-Ling Liou, Bing-Tsai Wang, Jui-Chiao Chang, Yi-Hung Hung, Chuen-Jinn Tsai (2015), Separation and Purification Technology 154, 137–148. PPWD-IC와 수동 PDS 비교에서 $R^2>0.93$, 20분 시간 해상도, 파일럿 허니컴에서 18.5 L/m³ 조건의 기체 농도와 제거율을 제시한다. 이는 계측 검증의 참고자료이지 $R^2$ 자체가 ppm 단위 기기 정확도는 아니다. 현장 시계열의 전체 원자료/차압 동시 로그는 **not found**.  
출처: https://doi.org/10.1016/j.seppur.2015.09.033 ; https://www.sciencedirect.com/science/article/pii/S1383586615302100

### D2. 반도체 제조시설의 별도 공개 시험 요약

Wally Sanford (1998-07-29), *Draft Site Survey at Motorola McDowell Road Facility*, EPA rulemaking docket A-97-15, II-B-2, pp.4–5. 1996년 5월 NH3 배출 시험 요약에 유입 24.5 ppm, 유출 1.69 ppm, 유입 4,229 dry standard cfm, 보고 질량 제거율 93.3%가 있다. 단순 농도비 계산은 약 93.10%로 보고 제거율과 약간 다르므로 유량 보정/반올림 등 원인에 대한 원시 보고서는 **not found**. NH3 시험의 동시 차압, 개별 유량·농도, 기기 불확도 **not found**. 같은 보고서의 Table 1은 다른 산성 fume cross-flow packed scrubber의 운전 조건: 순환 ≥300 gpm, 차압 ≤5.0 inH2O, pH 5–10. 이 조건들은 NH3 시험의 실제 차압이나 유량이 아니다.  
출처: https://downloads.regulations.gov/EPA-HQ-OAR-2002-0086-0107/content.pdf

### D3. 실제 농도·차압의 같은 시험 행: SO2 습식 FGD (다른 산업·장치)

Bernard A. Laseke, Jr. (1978), *Survey of Flue Gas Desulfurization Systems: Will County Station, Commonwealth Edison Co.*, EPA-600/7-78-048D(표지/본문 OCR의 보고서 번호 표기가 일부 다름), March 1978. Table 11, 인쇄 p.23, 1972-08-08~12 A-side scrubbing train. 아래 7개 행은 보고된 초기 시험의 측정값이다. 벤투리와 흡수기 등을 포함하는 전체 train이므로 D1 충전층에 직접 계수를 적용하지 않는다.

| 시험 | 일자(1972) | 기체 유량 [m³/s, actual] | 시스템 차압 [kPa] | SO2 유입 [ppm] | SO2 유출 [ppm] | 보고 제거율 [%] | 흡수기 pH |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 08-08 | 76 | 6.6 | 2400 | 300 | 87.6 | 5.7 |
| 2 | 08-08 | 170 | 6.5 | 2860 | 960 | 66.4 | 5.9 |
| 3 | 08-09 | 107 | 5.2 | 2720 | 495 | 81.8 | 4.9 |
| 4 | 08-09 | 167 | 7.2 | 2680 | 800 | 70.0 | 5.0 |
| 5 | 08-10 | 170 | 7.0 | 2700 | 185 | 93.2 | 5.5 |
| 6 | 08-10 | 167 | 6.7 | 1065 | 63 | 94.1 | 6.6 |
| 7 | 08-11 | 163 | 6.5 | 1600 | 280 | 82.5 | 6.4 |

출처(표 원문, NEPIS HTML OCR): https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100BJXU.TXT

원문 p.10에는 흡수기 순환 약 649 L/s, 벤투리 약 366 L/s라는 설비 수준 설명이 있다. 이는 Table 11 각 시험의 실제 순환 유량을 의미하지 않는다. 개별 시험의 세정액 유량, 성분·알칼리도, 해당 압력/농도/유량 측정기 교정 및 불확도는 **not found**. 구간 내 초 단위 입력 이력도 **not found**. 이 표는 다양한 제거율과 차압의 관계를 보는 비교용으로는 적합하나 반도체 스크러버의 동적 검증 합격 근거는 아니다.

### D4. 농도 원자료와 분석 불확도가 있는 공개 시험: HCl

Eastern Research Group/US EPA (2000-03), *Final Report of Lime Manufacturing Industry Fourier Transform Infrared Spectroscopy, National Lime and Stone Company, Carey, Ohio*, EPA-454/R-00-009. 실제 1998-09-02 시험, Table 2-2 인쇄 p.2-3.  
원문: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000ETX8.txt

| 위치 | 평균 HCl [ppmv] | 시계열 SD [ppmv] | 최솟값–최댓값 [ppmv] | 측정 평균 수 |
|---|---:|---:|---:|---:|
| 입구 | 56.19 | 7.13 | 45.43–65.54 | 50 |
| 출구 | 4.43 | 0.22 | 4.03–5.16 | 47 |

- 논문/보고서가 계산한 제거율 92.1%. 12:50–17:10 시험 구간이며, 입·출구를 번갈아 계측했다. 동시 계측이 아니므로 시간별 두 시계열을 무작정 짝짓지 않는다.
- 원자료 위치: Appendix C의 1분 평균 농도, Figs.2-1 및 2-2의 시간 이력, Table 2-2의 요약.
- 분석 검출한계 0.11–0.18 ppmv(§2.2.2.1). Appendix F Table 1의 선택된 개별 FTIR spectrum의 CLS 95% 분석 신뢰구간: 출구 농도 4.5 ppm에 오차 0.12 ppm(FMU 0.027), 입구 농도 63.0 ppm에 오차 0.25 ppm(FMU 0.0039). 이 값은 개별 spectrum 분석 불확도로, 모든 측정의 전체 계측 불확도나 시간 변화 SD와 같지 않다.
- 같은 시각의 실제 기체 유량·순환액·스크러버 차압·팬 kW 데이터 및 이들 기기의 불확도는 **not found**.

모든 항목 출처: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000ETX8.txt (Table 2-2, Appendix C, Appendix F).

### 4.5 데이터 가용성 판정

| 자료 | 실측 입/출구 농도 | 동시 차압 | 계수 식별 조건 | 계측 불확도/원자료 |
|---|---|---|---|---|
| D1 Le 팹 HWS | PDS 동시 채취; 공개 그림/효율 및 유입 범위 | 일부 시험, Fig.4/S3 | 설계 유량/면적/pH, 과도 이력 not found | 개별 숫자 CSV 및 완전 불확도 not found |
| D2 Motorola | NH3 시험 평균 | 같은 NH3 시험 not found | 유입 표준 유량, 기타 부족 | not found |
| D3 Will County | Table 11 행별 SO2 | 같은 행 train 차압 | 기체 유량/pH; 개별 액체 조건 부족 | 정확도·과도 로그 not found |
| D4 National Lime | 교대 측정 1분 로그 | not found | 입/출구 평균, 시간 로그 | 일부 FTIR 분석 오차·검출한계 있음 |
| 완전한 반도체 동적 검증용 paired raw dataset | 모든 값 동시 측정 | 필요 | 실제 유량, pH/용량, 기하, fan curve 필요 | **not found** |

출처: D1 https://doi.org/10.1186/s42834-021-00094-8 ; D2 https://downloads.regulations.gov/EPA-HQ-OAR-2002-0086-0107/content.pdf ; D3 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100BJXU.TXT ; D4 https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000ETX8.txt

## 5. (e) 사전에 판정 계약을 고정하는 held-out 검증

### 5.1 검증과 보정의 분리

ASME V&V 20-2009 (R2021)은 특정 검증 지점과 변수에서 실험과 계산을 비교하고 양쪽의 오차 및 불확도를 고려하도록 한다. R. G. Hills (2010), Sandia National Laboratories, SAND2010-1461C의 공개 설명도 동일한 적용범위를 명시한다. NIST TN 1297 Appendix A는 측정량의 불확도 전파를 설명한다. 아래 판정 계약은 이를 참고한 프로젝트 제안이며 ASME가 특정 허용오차 숫자를 규정했다는 뜻은 아니다.  
출처: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.sandia.gov/research/publications/details/overview-of-asme-vv-20-2009-standard-for-verification-and-validation-in-com-2010-03-01/ ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

보정 순서 제안:
1. 무오염 기체·액체로 팬 곡선, 건식/습식 저항, 유량을 독립 식별한다.
2. 접촉면적과 재료를 CAD/제조사 값으로 고정하고, 추적자 체류시간/액체 홀드업을 별도 측정한다.
3. 낮은 부하 및 여러 유량에서 화학종별 $K_ca_e$를 측정한다. 출구 농도 하나로 $k_g,k_l,a_e$를 동시에 맞추지 않는다.
4. 적정 곡선과 실제 약품량으로 용량/pH 관계를 보정한다.
5. 보정하지 않은 연속 시나리오 전체를 hold-out으로 잠근다. 동일한 시계열의 임의 행을 쪼개어 시간상관된 자료를 학습·검증 양쪽에 넣지 않는다.

### 5.2 공개 자료를 활용한 후향 후보 H-PUBLIC

D1의 2019-01-31 시험은 농도 및 차압을 모두 조사한 날짜에 해당한다. 이를 후향 hold-out 후보로 선택할 수 있다. 나머지 초기 날짜만으로 해당 HWS를 보정하고 마지막 기간 데이터는 잠근다는 계약을 제안한다. 입력은 해당 시점의 실제 $Q_G(t),Q_L(t),C_{in,i}(t),T(t),pH(t)$ 및 이전 세척/오염 상태이다. 출력은 ppbv의 $C_{out,i}$, Pa의 $\Delta P_{\rm scrub}$, 제거율 percentage point. Fig.3, Fig.4, Supplementary Fig.S3의 동일 날짜 매칭이 필요하다.  
출처: https://doi.org/10.1186/s42834-021-00094-8

다만 이번 조사에서 해당 날짜의 실제 모든 입력/출력 배열 및 불확도를 확보하지 못했다(**not found**). 논문의 전 기간 성능 요약도 이미 읽었으므로 이것을 완전한 블라인드 검증으로 주장할 수 없다. **H-PUBLIC의 판정: 준비 자료 부족/실행하지 않음.**

D3 Table 11의 시험 1–4를 참고하고 5–7을 통째로 hold-out 하는 단순 SO2 train 벤치마크도 가능하나, 그 시험의 per-run 액체 입력과 초기 화학 상태가 없다. 장치 형상이 다르고 유량/차압이 같은 날에 여러 번 변하므로 이를 HWS 계수의 독립 검증으로 채택하지 않는다. D4의 FTIR 로그는 농도 관측 연산자 및 교대 샘플링 오류 처리에 쓰며 차압 모델 검증에는 쓰지 않는다.

### 5.3 전향적 held-out 사례 H-DYN-01 (정량적 사전 등록안)

아래 수치는 **실험을 설계하기 위한 가정/예시**이며, 공개 측정값이나 안전 운전 권고가 아니다. 실제 시험은 설비 승인된 영역 내의 데이터 재생 또는 자격을 갖춘 시설 담당자가 승인한 조건에서만 시행한다. 기준 장치 프로파일은 D1의 정격 규모 $Q_{G,0}=100$ m³/min, $Q_{L,0}=2600$ L/min이고, 기준 농도 5000 ppbv HCl은 보고된 D1 유입 범위 안에서 선택한 예시다. 실제 장치 허용영역은 제조사/현장 검증이 필요하다.  
기준값 근거: https://doi.org/10.1186/s42834-021-00094-8

가정한 시뮬레이터 틱은 30 s(프로젝트 제안; 실제 연속 로그는 더 짧게 기록하여 관측 연산자로 평균한다). 각 구간의 실제 측정 입력을 공개하되 출력 측정값은 모델 고정 전 접근하지 않는다. 가스 부하 변동과 액체 공급 변동을 분리했다.

| 경과 시간 [min] | $Q_G/Q_{G,0}$ | $Q_L/Q_{L,0}$ | $C_{in}$ 목표 [ppbv] | 액체 상태 |
|---|---:|---:|---:|---|
| 0–10 | 1.0 | 1.0 | 5000 | 승인된 pH 제어, 초기 탱크 성분 측정 |
| 10–20 | 1.0 | 1.0 | 7500 | 동일, 실제 약품 공급 이력 기록 |
| 20–30 | 0.9 | 1.0 | 7500 | 동일 |
| 30–40 | 0.9 | 0.9 | 7500 | 최소 젖음 등 승인 범위 내일 때만 |
| 40–50 | 1.0 | 1.0 | 5000 | 기준 상태 복귀 |
| 50–60 | 1.0 | 1.0 | 5000 | 회복 이력 관측 |

제안 구간과 목표값은 문헌에서 검증한 동적 입력 이력이 아니다. 입력은 목표가 아니라 실제 시간 기록된 유량, 유입 농도, 온도, 절대압, 수분, 액체 pH/적정 알칼리도, 액체 및 약품 흐름, 탱크 초기 상태, 장치 기하/세척 상태 및 팬 속도, 댐퍼, 관련 분기 설정이다. 네트워크까지 검증할 때는 유량을 관측값으로 강제하지 않고 팬 속도·경계압으로 예측한 유량과 측정 유량을 비교하는 두 번째 시험을 분리한다. 실제 동적 데이터 **not found**; 위 스케줄은 검증 설계이지 실행 결과가 아니다.

공개 농도 계측법의 D1 PDS는 20–60분 통합 시료여서 이 10분 step의 개별 과도응답 검증에는 부적합할 수 있다. 이 경우 충분한 시간 해상도의 독립 검증된 FTIR/분석계로 측정하거나 각 plateau를 실제 계측 창보다 길게 재설계하고 **사전에** 고정한다. 센서의 응답 시간, 시료 운송 지연, LOD와 수분 간섭을 입력 메타데이터에 저장한다.  
출처: https://doi.org/10.1186/s42834-021-00094-8 ; https://www.epa.gov/emc/method-320-vapor-phase-organic-and-inorganic-emissions-extractive-ftir

### 5.4 예측 관측량, 오차 단위와 분모

시뮬레이션의 순간값을 센서 관측 창에 맞춘다. 일정 시료유량의 농도계에 대해서는 시간 가중 평균 $\bar C_W=\sum_{k\in W} C_k\Delta t_k/\sum_{k\in W}\Delta t_k$를 예시로 사용하며, 가변 시료유량이면 샘플 유량으로 가중한다. 센서 응답시간이 알려져 있으면 센서 전달함수까지 동일하게 적용한다. 질량 배출량은 공정 배기 유량으로 별도 적산한다.

$$
e_{z,j}=\hat z_j-z_j,\qquad
\mathrm{MAE}_z=\frac1n\sum_{j=1}^{n}|e_{z,j}|,\qquad
\mathrm{RMSE}_z=\sqrt{\frac1n\sum_{j=1}^{n}e_{z,j}^2}.
$$

$n$은 사전 등록한 유효 관측 창 수, $\hat z$는 모델 예측, $z$는 측정. 오류값은 농도 ppbv(또는 mg/기준 m³), 차압 Pa, 유량 m³/s, 팬 평균 입력 kW 및 적산 kWh, 제거율 percentage points, 오염물 누적 배출 mol 또는 kg로 각각 보고한다. 기준 농도 미만 또는 ND(검출되지 않음)는 0으로 대입하지 않고 LOD 기반 구간 검열 또는 상한 비교를 사용하며, 사용할 방식은 미리 고정한다. 상대오차를 쓸 때는 0 근처에서 발산하므로 분모의 최소 조건을 사전 정의한다. 총 제거율은 앞 절의 유입량 가중 식으로 따로 산출한다.

| 관측량 | 주 판정 단위 | 유용한 목적 |
|---|---|---|
| 출구 HCl 농도 | ppbv | 배출 추정 및 희석 오류 검출 |
| $\Delta P_{\rm scrub}$ | Pa | 막힘·팬 부하 분리 |
| $Q_{\rm fan}$ 및 각 공정 유량 | m³/s | 실제 배기 서비스 충족 |
| 팬 전력·누적량 | kW, kWh | 시설 경계 전력 및 정책 평가 |
| 액체 pH, 알칼리도·약품 | pH, mol-eq/m³, mol-eq | 제거율 저하 원인 판별 |
| 통합 제거율·배출량 | pp, mol 또는 kg | 공정/시설 결과 검증 |

### 5.5 불확도와 사전 허용오차 계약

NIST TN 1297의 1차 전파식을 사용한다.

$$
u_c^2(z)=\sum_i\left(\frac{\partial z}{\partial x_i}\right)^2u_i^2
+2\sum_{i<j}\frac{\partial z}{\partial x_i}\frac{\partial z}{\partial x_j}\operatorname{cov}(x_i,x_j).
$$

예를 들어 유량이 같다는 가정에서 $\eta=1-C_o/C_i$, 독립 농도 불확도일 때:

$$
u_\eta^2=(u_o/C_i)^2+(C_o u_i/C_i^2)^2.
$$

100을 곱하면 percentage point 불확도이다. 유량이 다르면 $Q_i,Q_o$와 공분산 항도 추가한다. 전력과 차압도 같은 원리로 전파한다. SD, 표준불확도, 확장불확도, LOD를 구분하며 신뢰수준/포함인자를 명시한다.  
출처: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

판정 계약 제안은 두 층이다. 첫째, 대상 사용처에서 허용 가능한 오차 $\delta_z$를 먼저 정한다. 둘째, 실험·입력·수치 오차의 합성 표준불확도 $u_{\rm val}$를 구해 확장불확도 $U_{\rm val}=k_{\rm cov}u_{\rm val}$를 계산한다. 독립 가정 아래 $u_{\rm val}^2=u_{\rm exp}^2+u_{\rm inp}^2+u_{\rm num}^2$; 상관 시 공분산을 포함한다. $k_{\rm cov}$는 합의한 포함 확률과 자유도에 근거해 선택한다. 모델 오차를 이 예산에 숨기지 않는다. 관측점별 보수적 수용 규칙 예시:

$$
|e_z|+U_{\rm val}\le\delta_z\Rightarrow {\rm PASS},\quad
|e_z|-U_{\rm val}>\delta_z\Rightarrow {\rm FAIL},
$$

그 외 INCONCLUSIVE. 이는 이 보고서의 제안 규칙이며 ASME 표준이 강제하는 단일 합격식은 아니다. 불확도 자체가 허용오차보다 크면 장치나 측정법 개선을 요구한다.  
출처(원칙): https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty

예시 계약(사용자 승인 전의 가정): 시뮬레이터 정책 비교에서 차이를 구별해야 하는 최소 크기에 따라 농도 100 ppbv, 차압 10 Pa, 유량 정격의 5%, 에너지 10%, 제거율 2 pp를 가정한 검증 초안을 만들 수 있다. 이 숫자는 문헌 허용오차/실측 불확도가 아니다. 실제 허용치는 배출 규제/공정 요구 안전 여유, 비용 의사결정 최소 차이, 센서 불확도와 수치 수렴 시험을 바탕으로 결과 열람 전에 책임자가 고정해야 한다. 근거가 없는 현재 제품 요구치 및 정확도 허용 범위는 **not found**. 기준 위반 농도·배기량의 오탐/미탐에 대한 단측 판정도 별도 등록한다.

시험 자료 manifest에 model version/hash, coefficient source, calibration split hash, validation input/output hash(출력은 독립 보관), dt, observation windows, inclusion rules, metrics, tolerance contract 및 결과 열람 일시를 기록한다. 실패 후 계수를 바꾸면 기존 hold-out은 보정 자료로 승격하고 새로운 독립 시험을 확보한다.

**검증 결과:** 본 연구에서 실험·수치 시뮬레이션 자체를 실행하지 않았다. 실제 RMSE, 최대오차, 독립 검증 PASS, 실측 팬 부하 오차는 모두 **not found**. 공개 자료 확보와 검증 설계 완료만 인정한다.

## 6. 공통 물리 엔진 구현 제안 및 테스트

### 6.1 모델 등록 계약

제안하는 인터페이스는 다음과 같다. 수지/네트워크 구조의 물리 근거는 §§1–2의 EPA/Onda/Le/DOE 자료이며 필드명은 프로젝트 선택이다.

| 범주 | 필드 |
|---|---|
| geometry | packing_type, bed_area_m2, bed_depth_m, nominal_area_m2_m3, void_fraction, distributor_type, mist_eliminator, pressure_tap_ids |
| boundary | time_s, tool_demands, gas_flow_actual_m3_s, pressure_Pa, temperature_K, humidity, species_mol_m3, liquid_recirculation_m3_s, makeup, blowdown, dosing, fan_speed, duct_node_pressures |
| state | tank_volume_m3, species_mol, neutralization_capacity_mol_eq, wetting_fraction, fouling_state, controller_state, gas_holdup_if_dynamic |
| independently calibrated parameters | Henry convention/source, Kca or film model, packing wettability, pressure_drop_curve, pump/fan maps, instrument uncertainty and delay |
| results | gas_delivery, outlet_concentration, pollutant_capture_mol, emission_mol, dp_bed_Pa, dp_scrubber_Pa, dp_fan_Pa, power_W, energy_J, pump_power_W, water_makeup_m3, reagent_usage, status |
| provenance | measurement_method, sampling_window, reference conditions, uncertainty, range and exclusions, source_URL, source_location, parameter_version, calibration/test_split |

시설 네트워크와 물리 모델은 같은 틱의 유량 및 압력 경계로 결합한다. 예: 팬 속도/압력 제어와 각 가지 저항으로 유량을 풀고, 기액 모델에 전달하며, 차압을 다시 네트워크에 반환한다. 결합이 강하면 반복해 수렴시킨다. 팬·펌프의 시설 소유 상태는 개별 공정 객체에 복제하지 않는다. 공통 엔진에서 저장/복원할 때 탱크·젖음·오염도·제어 상태와 누적 적산량을 함께 저장한다. 어떤 수치가 독립 실측인지, 문헌 상관식인지, 임의 가정인지 필수 태그로 남긴다.

### 6.2 틱 처리 순서(제안)

    1. Aggregate tool demands and pollutant molar streams by gas network.
    2. Solve fan/network operating point; flag unmet extraction demand.
    3. Determine actual gas/liquid flows and current tank state.
    4. Check wetting, hydraulic envelope, chemical availability.
    5. Evaluate equilibrium and Kca; compute NTU/segmented absorption.
    6. Constrain by mass and shared chemical capacity; compute outlet mass.
    7. Advance liquid inventory, wetting/fouling and control states.
    8. Compute scrubber/other losses and integrate fan/pump energy once.
    9. Return local service, facility totals, domain flags and provenance.

입력 고정 상태에서 해석적 NTU와 직접 비교하고, 상태 저장식을 비음수 보존적으로 적분한다. explicit step에서 음의 용량/농도 발생 시 단순 clip으로 오염물 질량을 사라지게 하지 말고 작은 하위 step/정확해 또는 제한된 플럭스 수지로 처리한다. 시간 간격 수렴은 동일 입력에서 $\Delta t,\Delta t/2,\Delta t/4$ 등으로 확인하고, 실제 사용 틱은 허용 수치오차에 따라 선택한다. 계산 구현은 문헌의 실험과 별도로 검증한다.

### 6.3 필수 회귀 및 실패 테스트

| 테스트 | 기대 조건(구현 검증, 실험 검증 아님) |
|---|---|
| 순수 플러그흐름 | $C^*=0$, 고정 Kca에서 $C_o/C_i=e^{-NTU}$ |
| no gas | 유량 0에서 나누기 방지, gas emission flux 0(보유기체 방출 모델 제외) |
| no liquid | 잔류 젖음 모델 없는 경우 steady absorption 꺼짐, 마른 층 차압은 별도 계산 |
| 높은 액상 농도 | 평형 접근/순탈착 분기가 올바르게 작동 |
| 약품 공급 중단 | 상태에 저장된 용량에 따라 변함; 무한 공급 불가 |
| 질량 보존 | 유입 = 기상 유출 + 액상 증가 + 블로다운/미스트 등 외부 출구 |
| 혼합 가스 | 하나의 탱크 용량에 대한 소비가 중복되지 않음 |
| flooding | 영역 초과 시 not validated, 정격 정상 성능 표시 금지 |
| 팬만 변경 | 실제 유량/동력 일관성; 부하에 따라 제거율 재계산 |
| 2개 공정 공유 팬 | 시설 전력 중복 없음, 국소 수요와 서비스 구별 |
| save/restore | 동일 입력/상태/solver에서 예측 및 적산 재현 |
| observation replay | 실제 계측 시간 창, 지연, dry/wet 기준과 동등하게 비교 |

### 6.4 연구 라이브러리 채택 수준

- 채택 가능: 수지, 2막/NTU, 팬 유체 동력, 체적/질량 기준 구분, 화학 용량 상태, 독립 수력 저항 모듈.
- 조건부 채택: 특정 패킹의 Onda/Leva 및 ASHRAE 계수, D1 허니컴 정상상태 참조. 적용 범위와 출처 등록을 전제로 한다.
- 채택 보류: 제조 공정별 실제 배기 수요/포집 전달량, 시설 팬·펌프 실측 전력 맵, 허니컴의 동적 계수와 화학 소모, 정밀 동시 원자료/오차. 해당 현장 독립 근거 **not found**.
- 금지: 제거율 고정값을 모든 레시피에 공유, 차압 단독으로 ppm 예측, 문헌 평균 제거율을 개별 측정값으로 오인, 미계측 팬 효율을 실측값으로 등록, 추정 전력을 실제 kWh로 표기.

### 6.5 조사상 한계·명시적 선택

웹 검색 범위: EPA gaseous/PM scrubber monitoring 및 cost manual; EPA test methods와 NEPIS emissions/FGD 현장 기록; J-STAGE 원논문; Springer 반도체 장기 실증; ASHRAE 핸드북, DOE 팬 시스템 자료; NIST/ASME 측정 및 검증. Onda 원문 및 EPA cost manual은 PDF 해당 페이지를 확인했고, EPA Motorola PDF의 스크린샷 요청은 cache miss로 본문 추출값을 사용했다. Springer 본문을 열어 읽었으나 개별 그림/보충자료의 숫자 원파일 열기는 실패했다. ASHRAE 표는 검색 색인의 표 내용만 확인했으며 Hadlocon 논문은 초록/공개 snippet만 확인했다. 일부 전문 접근 실패를 숨기지 않았다. 이 보고서는 조사 대상 장치가 미지정된 상황에서 수용성 가스 처리 충전형 장치를 우선으로 선택했다. 실제 반도체 시설별 계수, 파형, 계측 정확도, 팬 전력 직접 측정에 대한 완전한 독립 데이터는 확보하지 못했다. 따라서 모델 제안과 데이터 후보를 채택할 수 있지만 정확도 검증 완료 판정은 할 수 없다.

## 7. 권고–출처 대응표 (최종)

| ID | 권고/판정 | 근거 및 원문 위치 | 출처 URL |
|---|---|---|---|
| R01 | local demand/delivered flow와 facility treatment/energy 경계를 분리 | EPA control system, DOE fan system | https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf ; https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf |
| R02 | 동시 입·출구 농도와 유량, wet/dry basis를 기록 | EPA mass reduction 및 Methods 1–4, 26A | https://www.govinfo.gov/content/pkg/CFR-2025-title40-vol11/xhtml/CFR-2025-title40-vol11-part63-subpartU.html ; https://www.epa.gov/emc/emc-promulgated-test-methods ; https://www.epa.gov/emc/method-26a-hydrogen-halide-and-halogen-isokinetic-method |
| R03 | 기상 오염물 제거는 2막/NTU + 평형으로 계산 | Onda 1968, Le 2021 Eqs.4–7, EPA §1.3.2 | https://doi.org/10.1252/jcej.1.56 ; https://doi.org/10.1186/s42834-021-00094-8 ; https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |
| R04 | 종별 Henry 규약/온도/해리 상태 구분 | Sander 2023, Le 2021 | https://doi.org/10.5194/acp-23-10901-2023 ; https://henry.mpch-mainz.gwdg.de/henry/download.html ; https://doi.org/10.1186/s42834-021-00094-8 |
| R05 | 세정액 저장량·중화 용량·보충/블로다운 상태 보존 | EPA monitoring, D1 Methods | https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control ; https://doi.org/10.1186/s42834-021-00094-8 |
| R06 | 패킹별 젖음/전달 상관식을 적용하고 최소 젖음 검증 | Onda Eq.1–3, EPA Eq.1.80 | https://www.jstage.jst.go.jp/article/jcej1968/1/1/1_1_56/_pdf ; https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |
| R07 | 압력손실 독립 보정, flooding·막힘 flag | EPA Eq.1.91/B-4, Columbia lab, Le Fig.4 | https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf ; https://www.columbia.edu/itc/seas/E3810-lab/pbd.html ; https://doi.org/10.1186/s42834-021-00094-8 |
| R08 | 팬 운전점 + $Q\Delta P/\eta$; 펌프 별도 및 중복 적산 금지 | DOE fan curves, EPA Eqs.1.104–105 | https://www1.eere.energy.gov/manufacturing/tech_assistance/pdfs/fan_sourcebook.pdf ; https://www.epa.gov/sites/default/files/2021-05/documents/wet_and_dry_scrubbers_section_5_chapter_1_control_cost_manual_7th_edition.pdf |
| R09 | 종/액체/패킹 조건이 맞는 계수만 prior로 사용 | ASHRAE 2020 Tables 9–10; Onda 원문 | https://handbook.ashrae.org/handbooks/S20/SI/S20_Ch30/S20_ch30_si.aspx ; https://doi.org/10.1252/jcej.1.56 |
| R10 | 반도체 HWS를 정상 참조 후보로 등록하되 완전 원자료 및 불확도 not found | D1 Figs.2–4, Table 1, SM Fig.S3 | https://doi.org/10.1186/s42834-021-00094-8 |
| R11 | FTIR·PDS 계측 창 및 분석 불확도, LOD를 별도 처리 | Chien 2015; EPA Method 320; D4 Table 2-2, Appendix C/F | https://doi.org/10.1016/j.seppur.2015.09.033 ; https://www.epa.gov/emc/method-320-vapor-phase-organic-and-inorganic-emissions-extractive-ftir ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000ETX8.txt |
| R12 | 다른 산업의 농도·차압 짝 자료는 별도 장치 프로파일로 분리 | D3 Table 11; D2 p.5의 NH3 자료는 동시 차압 not found | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100BJXU.TXT ; https://downloads.regulations.gov/EPA-HQ-OAR-2002-0086-0107/content.pdf |
| R13 | 독립 추적자, dry/wet 압력 맵, 적정과 전달시험으로 계수 식별 | Columbia packed bed lab, EPA monitoring | https://www.columbia.edu/itc/seas/E3810-lab/pbd.html ; https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control |
| R14 | H-DYN-01의 입력/출력·불확도·판정 계약 사전 고정 | ASME V&V20, NIST TN1297; 스케줄 자체는 제안 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
| R15 | 가스 흡수와 미스트/입자 제거 모델 분리 | EPA gas monitoring, PM scrubber manual, Method 26A | https://www.epa.gov/air-emissions-monitoring-knowledge-base/monitoring-control-technique-wet-scrubber-gaseous-control ; https://www.epa.gov/sites/default/files/2020-07/documents/cs6ch2.pdf ; https://www.epa.gov/emc/method-26a-hydrogen-halide-and-halogen-isokinetic-method |
